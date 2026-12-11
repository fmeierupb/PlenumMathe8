# Weihnachtsrätsel Mathe 8 (verdeckte Probeklausur Geometrie und Terme, nach der Checkliste zur Klausur).
# Erzeugt weihnachtsraetsel.tex mit 30 verschiedenen Fassungen zu je 2 Seiten. Jede Fassung hat andere Zahlen,
# eine andere Schatzkarte, andere Aussagen und ein eigenes Lösungswort. Abschreiben ergibt falsche Buchstaben.
# Reihenfolge: Fehler finden, Terme, Messen und Winkelsumme, Winkel an Parallelen, Umkreis konstruieren, wahr oder falsch.
# Alle Winkel in Zehnerschritten. Das Skript prüft jede Fassung selbst nach (siehe pruefe).
import math
import random

PRE = r"""% !TeX program = xelatex
\documentclass{article}
\usepackage[a4paper,top=11mm,bottom=10mm,left=12.7mm,right=12.7mm]{geometry}
\usepackage{fontspec}
\usepackage{xcolor}
\usepackage{array}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,shapes.geometric}
\usepackage{ragged2e}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\hyphenpenalty=10000
\exhyphenpenalty=10000
\emergencystretch=3em
\setmainfont{SourceSans3}[Path=fonts/, Extension=.otf, UprightFont=*-Regular, BoldFont=*-Bold]
\renewcommand\normalsize{\fontsize{13}{19}\selectfont}
\newcommand\klein{\fontsize{11}{14}\selectfont}
% Nur reines Schwarz und Grau, damit Farbdrucker Schwarz nicht aus Farben mischen
\definecolor{ink}{gray}{0}
\definecolor{kopf}{gray}{0.9}
\definecolor{gitter}{gray}{0.706}
\newcommand\titel[1]{{\bfseries\fontsize{28}{30}\selectfont #1\par}\vspace{2.5mm}\hrule height 1.2pt\vspace{4mm}}
\newcommand\aufgabe[2]{\par\noindent\begin{tikzpicture}[baseline=(n.base)]
  \node[circle,fill=ink,text=white,minimum size=7mm,inner sep=0,font=\bfseries\fontsize{12}{12}\selectfont] (n) {#1};
  \end{tikzpicture}\hspace{2.5mm}\textbf{#2}\par\vspace{2.5mm}}
% Codekreis: Das Ergebnis daneben steht in der Codetabelle.
\newcommand\code[1]{\tikz[baseline=(c.base)]\node[circle,draw=ink,line width=0.9pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{10}{10}\selectfont] (c) {#1};}
\newcommand\stern{\tikz[baseline=-0.6ex]{\node[circle,fill=ink,inner sep=0pt,minimum size=7mm]{};\node[star,star points=5,star point ratio=2.3,fill=white,inner sep=0pt,minimum size=4.4mm]{};}}
\newcommand\kasten{\tikz[baseline=-0.5mm]\draw[line width=0.8pt,draw=ink] (0,-0.5mm) rectangle (3.8mm,3.3mm);}
\newcommand\linie[1]{\tikz[baseline=0pt]\draw[line width=0.8pt,draw=ink] (0,-0.9mm) -- (#1,-0.9mm);}
\newcommand\rest{\leaders\hrule height -0.62mm depth 0.9mm\hfill\null}
\newcommand\idx[2]{#1\textsubscript{#2}}
\AtBeginDocument{\normalsize\RaggedRight\color{ink}}
% Drucker sollen nicht verkleinern, damit die Kästchen 5 mm bleiben
\special{pdf:docview <</ViewerPreferences <</PrintScaling /None>> >>}
\begin{document}
"""


def bild(h, inhalt, top=0, opts="line width=1pt,draw=ink"):
    return "\n".join([rf"\noindent\begin{{tikzpicture}}[{opts},x=1mm,y=1mm]",
                      rf"\useasboundingbox (0,{top}) rectangle (184.6,{-h});"] + inhalt + [r"\end{tikzpicture}\par"])


def bogen(sx, sy, a0, a1, r, lab, lr=4.2, font=r"\klein"):
    """Winkelbogen um (sx, sy) von a0 bis a1 Grad, Radius r mm, Beschriftung in der Mitte des Winkels."""
    am = math.radians((a0 + a1) / 2)
    s = [rf"\draw[line width=0.8pt] ({sx+r*math.cos(math.radians(a0)):.4f},{sy+r*math.sin(math.radians(a0)):.4f}) arc[start angle={a0},end angle={a1},radius={r}];"]
    if lab:
        s.append(rf"\node[font={font},inner sep=0] at ({sx+(r+lr)*math.cos(am):.4f},{sy+(r+lr)*math.sin(am):.4f}) {{{lab}}};")
    return s


def gerade(sx, sy, w, l1, l2, opts="line width=1pt"):
    """Gerade durch (sx, sy) in Richtung w Grad, l1 mm nach hinten, l2 mm nach vorn."""
    c, s_ = math.cos(math.radians(w)), math.sin(math.radians(w))
    return rf"\draw[{opts}] ({sx-l1*c:.4f},{sy-l1*s_:.4f}) -- ({sx+l2*c:.4f},{sy+l2*s_:.4f});"


# Griechische Winkelnamen wie in den übrigen Blättern als Mathe-Buchstaben ($\alpha$, $\alpha_1$)
import re as _re
_GR = {"α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta"}


def griechisch(t):
    t = _re.sub(r"\\idx\{([αβγδ])\}\{(\d)\}", lambda m: "$" + _GR[m.group(1)] + "_" + m.group(2) + "$", t)
    t = _re.sub(r"\\textit\{([a-z])\}", r"$\1$", t)            # Variablen und Geradennamen ebenfalls als Mathe-Buchstaben
    return _re.sub("[αβγδ]", lambda m: "$" + _GR[m.group(0)] + "$", t)



DOT = r"\textperiodcentered"
WORTE = ["WEIHNACHTSMANN", "WEIHNACHTSBAUM", "WEIHNACHTSLIED", "WEIHNACHTSFEST", "WEIHNACHTSGANS", "WEIHNACHTSZEIT",
         "SCHLITTENFAHRT", "GESCHENKPAPIER", "KERZENSCHIMMER", "SCHNEEBALLWURF", "LEBKUCHENSTERN", "KRIPPENFIGUREN",
         "ENGELSTROMPETE", "GESCHENKETISCH", "FESTTAGSBRATEN", "KERZENLEUCHTER", "ADVENTSSONNTAG", "CHRISTKINDCHEN",
         "WEIHNACHTSPOST", "WEIHNACHTSDUFT", "WEIHNACHTSMAUS", "TANNENBAUMDUFT", "SCHNEEKRISTALL", "STERNSCHNUPPEN",
         "SCHLITTENHUNDE", "RENTIERGLOCKEN", "KAMINFEUERGLUT", "WEIHNACHTSRUHE", "ZIMTSTERNBLECH", "FAUSTHANDSCHUH"]
ABC = "ABCDEFGHIJKLMNOPRSTUVWZ"
# Aussagen für Aufgabe 6: Text und ob sie wahr ist
AUSSAGEN = [("Scheitelwinkel sind zusammen immer 180° groß.", False),
            ("Scheitelwinkel sind immer gleich groß.", True),
            ("Nebenwinkel sind zusammen immer 180° groß.", True),
            ("Nebenwinkel sind immer gleich groß.", False),
            ("Ein Dreieck kann zwei rechte Winkel haben.", False),
            ("Ein Dreieck kann einen stumpfen Winkel haben.", True),
            ("Ein Dreieck kann zwei stumpfe Winkel haben.", False),
            ("Im Viereck sind alle Winkel zusammen 360° groß.", True),
            ("Im Dreieck sind alle Winkel zusammen 360° groß.", False),
            ("An Parallelen sind Stufenwinkel gleich groß.", True),
            ("Der Umkreis geht durch alle drei Ecken des Dreiecks.", True),
            ("Der Inkreis geht durch alle drei Ecken des Dreiecks.", False),
            ("Jeder Punkt auf der Mittelsenkrechten von AB ist von A und B gleich weit entfernt.", True),
            ("Für einen möglichst großen runden Tisch aus einer dreieckigen Platte braucht man den Inkreis.", True),
            ("Für einen möglichst großen runden Tisch aus einer dreieckigen Platte braucht man den Umkreis.", False)]


def optionen(rng, richtig, falsche, b):
    """Möglichkeiten für einen Codekreis: das richtige Ergebnis bekommt den Buchstaben b, die falschen andere Buchstaben."""
    werte = [richtig] + [w for w in falsche if w != richtig]
    assert len(set(werte)) == len(werte), werte
    andere = rng.sample([c for c in ABC if c != b], len(werte) - 1)
    o = [(str(richtig), b)] + [(str(w), c) for w, c in zip(werte[1:], andere)]
    rng.shuffle(o)
    return o


def viereck(A, B, C, a, b):
    """Viereck ABCD gegen den Uhrzeigersinn mit Innenwinkeln A, B, C und D = 360 − A − B − C. AB = a, BC = b."""
    v = lambda w: (math.cos(math.radians(w)), math.sin(math.radians(w)))
    d2 = 180 - B; d3 = d2 + 180 - C; d4 = d3 + 180 - (360 - A - B - C)
    P1 = (a, 0); P2 = (a + b * v(d2)[0], b * v(d2)[1])
    # P2 + c·v(d3) + d·v(d4) = (0, 0)
    m11, m12, m21, m22 = v(d3)[0], v(d4)[0], v(d3)[1], v(d4)[1]
    det = m11 * m22 - m12 * m21
    c = (-P2[0] * m22 + m12 * P2[1]) / det
    d = (-m11 * P2[1] + m21 * P2[0]) / det
    P3 = (P2[0] + c * v(d3)[0], P2[1] + c * v(d3)[1])
    return [(0, 0), P1, P2, P3], c, d, (d2, d3, d4)


def winkel_an(P, Q, R):
    """Innenwinkel bei P zwischen den Strecken zu Q und R in Grad."""
    a = math.atan2(Q[1] - P[1], Q[0] - P[0]); b = math.atan2(R[1] - P[1], R[0] - P[0])
    d = abs(math.degrees(a - b)) % 360
    return min(d, 360 - d)


def umkreis(A, B, C):
    d = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]))
    q = lambda p: p[0] ** 2 + p[1] ** 2
    return ((q(A) * (B[1] - C[1]) + q(B) * (C[1] - A[1]) + q(C) * (A[1] - B[1])) / d,
            (q(A) * (C[0] - B[0]) + q(B) * (A[0] - C[0]) + q(C) * (B[0] - A[0])) / d)


def inkreis(A, B, C):
    a, b, c = math.dist(B, C), math.dist(A, C), math.dist(A, B)
    return ((a * A[0] + b * B[0] + c * C[0]) / (a + b + c), (a * A[1] + b * B[1] + c * C[1]) / (a + b + c))


def abstand_strecke(p, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy)))
    return math.dist(p, (a[0] + t * vx, a[1] + t * vy))


def schatzdreieck(rng):
    """Dreieck mit Ecken auf Gitterpunkten, spitzwinklig, Umkreismittelpunkt auf einem Gitterpunkt."""
    while True:
        U = (rng.randint(4, 6), rng.randint(3, 5))
        n = rng.choice([13, 17, 20, 25])
        pts = [(U[0] + i, U[1] + j) for i in range(-5, 6) for j in range(-5, 6) if i * i + j * j == n]
        pts = [p for p in pts if 1 <= p[0] <= 9 and 1 <= p[1] <= 8]
        if len(pts) < 3:
            continue
        T = rng.sample(pts, 3)
        w = [winkel_an(T[i], T[(i + 1) % 3], T[(i + 2) % 3]) for i in range(3)]
        if min(w) < 38 or max(w) > 84:
            continue
        # A unten links, B unten rechts, C oben
        T.sort(key=lambda p: p[1])
        C = T[2]; A, B = sorted(T[:2])
        if math.dist(A, B) < 5:
            continue
        return A, B, C, U


def fassung(nr, wort, rng):
    W = iter(wort)
    codes = {}
    rr = {}
    r = [r"\titel{Weihnachtsrätsel}",
         r"Zu jedem Ergebnis mit Kreis wie \code{1} steht in der Codetabelle auf Seite 2 ein Buchstabe. Zusammen ergeben sie das Lösungswort.\par\vspace{3mm}"]

    # 1 Emil: Klammer nicht ganz ausmultipliziert und Nebenwinkel mit Scheitelwinkel verwechselt
    while True:
        a, b = rng.randint(2, 6), rng.randint(2, 9)
        if len({a * b, b, a + b}) == 3:
            break
    codes[1] = optionen(rng, a * b, [b, a + b], next(W)); rr['r1'] = a * b
    w1 = rng.choice([30, 40, 50, 60, 70])
    codes[2] = optionen(rng, 180 - w1, [w1, 360 - w1], next(W)); rr['r2'] = 180 - w1
    r.append(r"\aufgabe{1}{Kreise den Fehler von Elfe Emil ein. Rechne richtig.}")
    s = [r"\node[anchor=north west,inner sep=0,font=\bfseries] at (0,0) {a)};",
         r"\node[anchor=north west,inner sep=0,font=\bfseries] at (6,0) {Emils Rechnung};",
         rf"\node[anchor=north west,inner sep=0] at (6,-8) {{{a} · (\textit{{x}} + {b}) = {a}\textit{{x}} + {b}}};",
         rf"\node[anchor=north west,inner sep=0] at (6,-22) {{Richtig: {a} · (\textit{{x}} + {b}) = {a}\textit{{x}} + \linie{{14mm}}\hspace{{2mm}}\code{{1}}}};",
         r"\node[anchor=north west,inner sep=0,font=\bfseries] at (96,0) {b)};"]
    SX, SY = 122, -16
    s += [gerade(SX, SY, 0, 22, 22), gerade(SX, SY, w1, 14 / math.sin(math.radians(w1)) if w1 < 50 else 16, 14 / math.sin(math.radians(w1)) if w1 < 50 else 16)]
    s += bogen(SX, SY, 0, w1, 6, rf"{w1}°", lr=5.5 if w1 >= 50 else 7) + bogen(SX, SY, w1, 180, 4.5, r"β", lr=3.5)
    s += [r"\node[anchor=north west,inner sep=0,font=\bfseries] at (150,0) {Emils Rechnung};",
          rf"\node[anchor=north west,inner sep=0] at (150,-8) {{β = {w1}°}};",
          r"\node[anchor=north west,inner sep=0] at (150,-22) {Richtig: β = \linie{12mm}°\hspace{2mm}\code{2}};"]
    r.append(bild(30, s) + r"\vspace{5mm}")

    # 2 Terme
    while True:
        c, d, e = rng.randint(2, 5), rng.randint(2, 4), rng.randint(2, 9)
        k, m = rng.randint(2, 8), rng.randint(2, 9)
        if len({c * e, e, c + e}) == 3 and len({m, k * m, k}) == 3:
            break
    codes[3] = optionen(rng, c * e, [e, c + e], next(W)); rr['r3'] = c * e
    codes[4] = optionen(rng, m, [k * m, k], next(W)); rr['r4'] = m
    r.append(r"\aufgabe{2}{Multipliziere aus oder klammere aus.}")
    r.append(rf"\noindent\makebox[92mm][l]{{\textbf{{a)}}\hspace{{2mm}}{c} · ({d}\textit{{x}} + {e}) = {c*d}\textit{{x}} + \linie{{14mm}}\hspace{{2mm}}\code{{3}}}}"
             rf"\textbf{{b)}}\hspace{{2mm}}{k}\textit{{a}} + {k*m} = {k} · (\textit{{a}} + \linie{{14mm}})\hspace{{2mm}}\code{{4}}\par\vspace{{5mm}}")

    # 3 Tannenbaum und Paket
    # Beide Schenkel an α mindestens 6 cm lang, damit man mit dem Geodreieck messen kann
    al = rng.choice([50, 60])
    ga = 180 - 2 * al
    codes[5] = optionen(rng, al, [180 - al, al + 10], next(W)); rr['r5'] = al
    codes[6] = optionen(rng, ga, [180 - al, 90 - al if al < 90 else 2 * al], next(W)); rr['r6'] = ga
    r.append(r"\aufgabe{3}{Miss und berechne die Winkel.}")
    s = []
    b = max(60, 120 * math.cos(math.radians(al)))
    h = b / 2 * math.tan(math.radians(al))
    bx0, by0 = 2 + (78 - b) / 2, -66
    A_, B_, C_ = (bx0, by0), (bx0 + b, by0), (bx0 + b / 2, by0 + h)
    s += [rf"\draw[line width=1.1pt,line join=round] ({A_[0]:.4f},{A_[1]}) -- ({B_[0]:.4f},{B_[1]}) -- ({C_[0]:.4f},{C_[1]:.4f}) -- cycle;",
          rf"\draw[line width=1pt] ({bx0+b/2-4:.4f},{by0}) rectangle ({bx0+b/2+4:.4f},{by0-6});",
          rf"\node[star,star points=5,star point ratio=2.3,draw=ink,line width=0.7pt,inner sep=0,minimum size=6mm] at ({C_[0]:.2f},{C_[1]+3.6:.2f}) {{}};"]
    s += bogen(*A_, 0, al, 7, "α") + bogen(*B_, 180 - al, 180, 7, "β") + bogen(*C_, 270 - ga / 2, 270 + ga / 2, 9 if ga >= 40 else 12, "γ", lr=4)
    s += [r"\node[anchor=north west,inner sep=0,align=left,text width=40mm] at (86,-2) {\textbf{a)} Miss α.\\[1mm]α = \linie{14mm}°\hspace{2mm}\code{5}};",
          r"\node[anchor=north west,inner sep=0,align=left,text width=40mm] at (86,-26) {\textbf{b)} β ist so groß wie α. Berechne γ.\\[1mm]γ = \linie{14mm}°\hspace{2mm}\code{6}};"]
    # Viereck ABCD mit gegebenen Winkeln bei A, B, C. δ bei D ist gesucht.
    lr = lambda w: 4.6 + max(0, 100 - w) * 0.03
    while True:
        wa, wb, wc = (rng.choice([60, 70, 80, 100, 110, 120, 130]) for _ in range(3))
        wd = 360 - wa - wb - wc
        if not (50 <= wd <= 140) or wd == 90:
            continue
        Pq, lc, ld, (d2, d3, d4) = viereck(wa, wb, wc, rng.uniform(34, 42), rng.uniform(22, 32))
        if lc < 14 or ld < 14:
            continue
        xs, ys = [p[0] for p in Pq], [p[1] for p in Pq]
        sk = min(46 / (max(xs) - min(xs)), 46 / (max(ys) - min(ys)))
        Pq = [(x * sk, y * sk) for x, y in Pq]
        xs, ys = [p[0] for p in Pq], [p[1] for p in Pq]
        # Bögen und Beschriftungen: (Anfang, Ende, Radius, Abstand der Beschriftung, Text)
        BG = [(0, wa, 6, lr(wa) + 0.6, f"{wa}°"), (d2, 180, 6, lr(wb) + 0.6, f"{wb}°"),
              (d3, d2 + 180, 5, lr(wc) + 1.0, f"{wc}°"), (d4, d3 + 180, 7, 3.6, "δ")]
        LP = [(p[0] + (g[2] + g[3]) * math.cos(math.radians((g[0] + g[1]) / 2)), p[1] + (g[2] + g[3]) * math.sin(math.radians((g[0] + g[1]) / 2))) for p, g in zip(Pq, BG)]
        if min(math.dist(LP[i], LP[j]) for i in range(4) for j in range(i + 1, 4)) < 12 or min(math.dist(Pq[i], Pq[(i + 1) % 4]) for i in range(4)) < 22:
            continue
        break
    codes[7] = optionen(rng, wd, [180 - wd, 360 - wd], next(W)); rr['r7'] = wd
    ox, oy = 136 + (46 - (max(xs) - min(xs))) / 2 - min(xs), -69 - min(ys)
    Q = [(ox + x, oy + y) for x, y in Pq]
    s.append(r"\draw[line width=1.1pt,line join=round] " + " -- ".join(f"({x:.4f},{y:.4f})" for x, y in Q) + " -- cycle;")
    for p, g in zip(Q, BG):
        s += bogen(*p, g[0], g[1], g[2], g[4], lr=g[3])
    s += [r"\node[anchor=north west,inner sep=0,align=left,text width=46mm] at (136,-2) {\textbf{c)} Berechne δ.\\[1mm]δ = \linie{14mm}°\hspace{2mm}\code{7}};"]
    r.append(bild(73, s, top=2) + r"\vspace{4mm}")

    # 4 Parallelen
    w4 = rng.choice([40, 50, 60, 70])
    codes[8] = optionen(rng, 180 - w4, [w4, 180 + w4], next(W)); rr['r8'] = 180 - w4
    codes[9] = optionen(rng, w4, [180 - w4], next(W)); rr['r9'] = w4
    codes[10] = optionen(rng, 180 - w4, [w4], next(W)); rr['r10'] = 180 - w4
    r.append(r"\aufgabe{4}{\textit{g} und \textit{h} sind parallel. Berechne die Winkel.}")
    AB_ = 38
    dd = AB_ / math.tan(math.radians(w4))
    S1 = (max(58, 24 + dd), -14)
    S2 = (S1[0] - dd, S1[1] - AB_)
    s = [rf"\draw[line width=1pt] (6,{S1[1]}) -- (104,{S1[1]}) node[above left,inner sep=1pt] {{$g$}};",
         rf"\draw[line width=1pt] (6,{S2[1]}) -- (104,{S2[1]}) node[above left,inner sep=1pt] {{$h$}};",
         gerade(S1[0], S1[1], w4, AB_ / math.sin(math.radians(w4)) + 11, 15),
         rf"\node[anchor=west,inner sep=1.5pt] at ({S1[0]+15*math.cos(math.radians(w4)):.2f},{S1[1]+15*math.sin(math.radians(w4)):.2f}) {{$f$}};"]
    s += bogen(*S1, 0, w4, 6, r"\idx{α}{1}", lr=4.5) + bogen(*S1, w4, 180, 4.5, r"\idx{β}{1}", lr=3.8)
    s += bogen(*S2, 0, w4, 6, r"\idx{α}{2}", lr=4.5) + bogen(*S2, 180 + w4, 360, 4.5, r"\idx{δ}{2}", lr=3.8)
    s += [rf"\node[anchor=north west,inner sep=0,align=left] at (116,-2) {{\idx{{α}}{{1}} = {w4}°}};",
          r"\node[anchor=north west,inner sep=0,align=left] at (116,-12) {\idx{β}{1} = \linie{14mm}°\hspace{2mm}\code{8}};",
          r"\node[anchor=north west,inner sep=0,align=left] at (116,-22) {\idx{α}{2} = \linie{14mm}°\hspace{2mm}\code{9}};",
          r"\node[anchor=north west,inner sep=0,align=left] at (116,-32) {\idx{δ}{2} = \linie{14mm}°\hspace{2mm}\code{10}};"]
    r.append(bild(62, s, top=2))
    r.append(r"\newpage")

    # 5 Schatzkarte
    A, B, C, U = schatzdreieck(rng)
    IN = inkreis(A, B, C)
    ziel = next(W)
    codes[11] = ziel
    LOCK = {}
    for x in range(U[0] - 2, U[0] + 3):
        for y in range(U[1] - 2, U[1] + 3):
            if (x, y) == U or math.dist((x, y), IN) < 0.5 or not (1 <= x <= 9 and 1 <= y <= 8) or min(abstand_strecke((x, y), p, q) for p, q in ((A, B), (B, C), (C, A))) < 0.3:
                continue
            LOCK[(x, y)] = rng.choice([c for c in ABC if c != ziel])
    LOCK[U] = ziel
    E = 10
    s = [rf"\draw[gitter,line width=0.35pt,step={E/2}] ({-0.5*E},{-1.5*E}) grid ({10.5*E},{9.5*E});",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] ({-0.5*E},0) -- ({10.6*E},0) node[below left,inner sep=1.5pt] {{\textit{{x}}}};",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] (0,{-1.5*E}) -- (0,{9.6*E}) node[below left,inner sep=1.5pt] {{\textit{{y}}}};",
         r"\node[font=\klein,anchor=north east,inner sep=1pt] at (0,0) {0};"]
    for i in range(1, 11):
        s.append(rf"\draw[line width=0.7pt] ({i*E},{0.8}) -- ({i*E},{-0.8}) node[below,font=\klein,inner sep=1pt] {{{i}}};")
    for j in range(1, 10):
        s.append(rf"\draw[line width=0.7pt] (0.8,{j*E}) -- (-0.8,{j*E}) node[left,font=\klein,inner sep=1pt] {{{j}}};")
    for (x, y), bb in sorted(LOCK.items()):
        s += [rf"\fill ({x*E},{y*E}) circle (0.45);",
              rf"\node[anchor=south east,inner sep=0.6pt,font=\bfseries\fontsize{{9}}{{10}}\selectfont] at ({x*E},{y*E}) {{{bb}}};"]
    s.append(rf"\node[star,star points=5,star point ratio=2.3,draw=ink,line width=0.6pt,inner sep=0,minimum size=3.2mm] at ({IN[0]*E:.2f},{IN[1]*E:.2f}) {{}};")
    s.append(rf"\draw[line width=1.1pt,line join=round] ({A[0]*E},{A[1]*E}) -- ({B[0]*E},{B[1]*E}) -- ({C[0]*E},{C[1]*E}) -- cycle;")
    M = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    for kk, (x, y) in (("A", A), ("B", B), ("C", C)):
        l = math.dist((x, y), M)
        s += [rf"\fill ({x*E},{y*E}) circle (0.7);",
              rf"\node[inner sep=0,font=\bfseries] at ({x*E+(x-M[0])/l*4.2:.2f},{y*E+(y-M[1])/l*4.2:.2f}) {{{kk}}};"]
    s = ["\\begin{scope}[shift={(8,-98)}]"] + s + [r"\end{scope}"]
    r.append(r"\aufgabe{5}{Konstruiere den Umkreis. Sein Mittelpunkt zeigt dir den Buchstaben.}")
    s += [r"\node[anchor=north west,inner sep=0,align=left,text width=58mm] at (126,-2) {Der Schatz ist von den Dörfern \textbf{A}, \textbf{B} und \textbf{C} gleich weit entfernt.\\[3mm]"
          r"\textbf{a)} Konstruiere die Mittelsenkrechten der Seiten \textbf{AB} und \textbf{AC}.\\[3mm]"
          r"\textbf{b)} Ihr Schnittpunkt ist der Mittelpunkt des Umkreises. Zeichne den Umkreis.\\[3mm]"
          r"\textbf{c)} Der Schatz liegt beim Buchstaben\\[1mm]\linie{14mm}\hspace{2mm}\code{11}};",
          r"\fill[ink] (129.5,-96.5) circle (3.5);",
          r"\node[star,star points=5,star point ratio=2.3,fill=white,inner sep=0,minimum size=4.4mm] at (129.5,-96.5) {};",
          r"\node[anchor=north west,inner sep=0,align=left,text width=48mm,font=\klein] at (135,-93.5) {\textbf{Für Schnelle:} Konstruiere auf der Karte den Inkreis. Wenn du genau arbeitest, liegt sein Mittelpunkt auf dem Stern.};"]
    r.append(bild(114, s, top=1) + r"\vspace{3mm}")

    # 6 Wahr oder falsch
    r.append(r"\aufgabe{6}{Wahr oder falsch? Kreuze an und begründe.}")
    wahl = rng.sample(AUSSAGEN, 3)
    for bb, (txt, wahr), kk in zip("abc", wahl, (12, 13, 14)):
        L = next(W)
        L2 = rng.choice([c for c in ABC if c != L])
        codes[kk] = [("wahr", L if wahr else L2), ("falsch", L2 if wahr else L)]
        codes[kk] = (codes[kk], "wahr" if wahr else "falsch")
        r.append(r"\noindent\begin{tabular}{@{}p{6mm}@{}p{178.6mm}@{}}\textbf{" + bb + r")} & " + txt + r"\end{tabular}\par\vspace{0.5mm}")
        r.append(r"\noindent\hspace*{6mm}\kasten~wahr\hspace{5mm}\kasten~falsch\hspace{4mm}\code{" + str(kk) + r"}\hspace{6mm}Begründung:~\rest\par\vspace{3.5mm}")

    # Codetabelle
    r.append(r"\vspace{1mm}\noindent\textbf{Codetabelle}\par\vspace{2mm}")
    s = []
    for idx, kk in enumerate(range(1, 15)):
        col, row = idx % 5, idx // 5
        x, y = col * 37.1, -row * 11
        s.append(rf"\node[circle,draw=ink,line width=0.9pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{{10}}{{10}}\selectfont] at ({x+3},{y-5}) {{{kk}}};")
        if kk == 11:
            s.append(rf"\node[anchor=west,align=left,font=\klein] at ({x+7},{y-5}) {{Buchstabe von\\der Karte}};")
            continue
        opts = codes[kk][0] if kk >= 12 else codes[kk]
        ow = 11.5 if any(len(o) > 3 for o, _ in opts) else 8.5
        for j, (o, b_) in enumerate(opts):
            xx = x + 8 + (j + .5) * ow
            s.append(rf"\node[font=\klein] at ({xx},{y-2.6}) {{{o}}};")
            s.append(rf"\node[font=\bfseries\klein] at ({xx},{y-7.6}) {{{b_}}};")
        s.append(rf"\draw[gitter,line width=0.5pt] ({x+7},{y-5}) -- ({x+8+len(opts)*ow},{y-5});")
    r.append(bild(32, s, top=1, opts="draw=ink") + r"\vspace{2mm}")
    s, x = [r"\node[anchor=west,font=\bfseries] at (0,-5) {Lösungswort};"], 37
    for kk in range(1, 15):
        s += [rf"\draw[line width=1pt] ({x},0) rectangle ({x+8},-10);",
              rf"\node[font=\fontsize{{8}}{{8}}\selectfont] at ({x+4},-12.5) {{{kk}}};"]
        x += 8.6
    r.append(bild(14, s, opts="draw=ink"))
    return "\n".join(r), dict(codes=codes, richtig=rr,
                              tri=(A, B, C, U), quad=(Q, (wa, wb, wc, wd)), baum=(A_, B_, C_, al, ga), LOCK=LOCK)


def pruefe(wort, info):
    """Rechnet eine Fassung nach: Die richtigen Ergebnisse ergeben genau das Lösungswort."""
    c, rr = info["codes"], info["richtig"]
    bst = []
    for k in range(1, 11):
        treffer = [b for o, b in c[k] if o == str(rr[f"r{k}"])]
        assert len(treffer) == 1, (k, c[k])
        bst.append(treffer[0])
    A, B, C, U = info["tri"]
    Um = umkreis(A, B, C)
    assert abs(Um[0] - U[0]) < 1e-9 and abs(Um[1] - U[1]) < 1e-9
    assert all(abs(math.dist(U, p) - math.dist(U, A)) < 1e-9 for p in (B, C))
    bst.append(info["LOCK"][U])
    assert list(info["LOCK"].values()).count(info["LOCK"][U]) == 1
    for k in (12, 13, 14):
        opts, ant = c[k]
        bst.append(dict(opts)[ant])
    assert "".join(bst) == wort, ("".join(bst), wort)
    Q, (wa, wb, wc, wd) = info["quad"]
    gem = [winkel_an(Q[i], Q[i - 1], Q[(i + 1) % 4]) for i in range(4)]
    assert all(abs(g - w) < 1e-6 for g, w in zip(gem, (wa, wb, wc, wd))), gem
    A_, B_, C_, al, ga = info["baum"]
    assert abs(winkel_an(A_, B_, C_) - al) < 1e-6 and abs(winkel_an(C_, A_, B_) - ga) < 1e-6


rng = random.Random(2026)
worte = WORTE[:]
rng.shuffle(worte)
teile = []
for nr, wort in enumerate(worte, 1):
    body, info = fassung(nr, wort, rng)
    pruefe(wort, info)
    teile.append(body)
open("weihnachtsraetsel.tex", "w").write(griechisch(PRE + "\n\\newpage\n".join(teile) + "\n\\end{document}\n"))
print("30 Fassungen geprüft")
