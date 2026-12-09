# Weihnachtsrätsel Mathe 8 (verdeckte Probeklausur Geometrie und Terme, nach der Checkliste zur Klausur) und Lösung.
# Erzeugt weihnachtsraetsel.tex und weihnachtsraetsel-loesung.tex. Jede Datei hat ihre eigene Präambel.
# Reihenfolge: Fehler finden, Terme, Messen und Winkelsumme, Winkel an Parallelen, Umkreis konstruieren, wahr oder falsch.
import math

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
\definecolor{ink}{HTML}{1F1D1A}
\definecolor{kopf}{HTML}{E6E6E6}
\definecolor{gitter}{HTML}{B4B4B4}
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
I = r"\textit"
# ---------------------------------------------------------------- Rätsel
r = [r"\titel{Weihnachtsrätsel}",
     r"Zu jedem Ergebnis mit Kreis wie \code{1} steht in der Codetabelle auf Seite 2 ein Buchstabe. Zusammen ergeben sie das Lösungswort.\par\vspace{3mm}"]

# 1 Emil
r.append(r"\aufgabe{1}{Kreise den Fehler von Elfe Emil ein. Rechne richtig.}")
s = [r"\node[anchor=north west,inner sep=0,font=\bfseries] at (0,0) {a)};",
     r"\node[anchor=north west,inner sep=0,font=\bfseries] at (6,0) {Emils Rechnung};",
     r"\node[anchor=north west,inner sep=0] at (6,-8) {4 · (\textit{x} + 5) = 4\textit{x} + 5};",
     r"\node[anchor=north west,inner sep=0] at (6,-22) {Richtig: 4 · (\textit{x} + 5) = 4\textit{x} + \linie{14mm}\hspace{2mm}\code{1}};",
     r"\node[anchor=north west,inner sep=0,font=\bfseries] at (96,0) {b)};"]
SX, SY = 122, -16                       # Kreuzung, f mit 60 Grad
s += [gerade(SX, SY, 0, 22, 22), gerade(SX, SY, 60, 16, 16)]
s += bogen(SX, SY, 0, 60, 6, r"60°", lr=5) + bogen(SX, SY, 60, 180, 4.5, r"β", lr=3.5)
s += [r"\node[anchor=north west,inner sep=0,font=\bfseries] at (150,0) {Emils Rechnung};",
      r"\node[anchor=north west,inner sep=0] at (150,-8) {β = 60°};",
      r"\node[anchor=north west,inner sep=0] at (150,-22) {Richtig: β = \linie{12mm}°\hspace{2mm}\code{2}};"]
r.append(bild(30, s) + r"\vspace{5mm}")

# 2 Terme
r.append(r"\aufgabe{2}{Multipliziere aus oder klammere aus.}")
r.append(r"\noindent\makebox[92mm][l]{\textbf{a)}\hspace{2mm}3 · (2\textit{x} + 5) = 6\textit{x} + \linie{14mm}\hspace{2mm}\code{3}}"
         r"\textbf{b)}\hspace{2mm}6\textit{a} + 18 = 6 · (\textit{a} + \linie{14mm})\hspace{2mm}\code{4}\par\vspace{5mm}")

# 3 Tannenbaum und Paket
r.append(r"\aufgabe{3}{Miss und berechne die Winkel.}")
s = []
# Tannenbaum: gleichschenkliges Dreieck, Basiswinkel 70 Grad, Basis 42 mm
bx0, by0, b = 8, -66, 46
h = b / 2 * math.tan(math.radians(70))
A_, B_, C_ = (bx0, by0), (bx0 + b, by0), (bx0 + b / 2, by0 + h)
s += [rf"\draw[line width=1.1pt,line join=round] ({A_[0]},{A_[1]}) -- ({B_[0]},{B_[1]}) -- ({C_[0]:.4f},{C_[1]:.4f}) -- cycle;",
      rf"\draw[line width=1pt] ({bx0+b/2-4},{by0}) rectangle ({bx0+b/2+4},{by0-6});",
      rf"\node[star,star points=5,star point ratio=2.3,draw=ink,line width=0.7pt,inner sep=0,minimum size=6mm] at ({C_[0]:.2f},{C_[1]+3.6:.2f}) {{}};"]
s += bogen(*A_, 0, 70, 7, "α") + bogen(*B_, 110, 180, 7, "β") + bogen(*C_, 250, 290, 9, "γ", lr=4)
s += [r"\node[anchor=north west,inner sep=0,align=left,text width=40mm] at (58,-2) {\textbf{a)} Miss α.\\[1mm]α = \linie{14mm}°\hspace{2mm}\code{5}};",
      r"\node[anchor=north west,inner sep=0,align=left,text width=40mm] at (58,-26) {\textbf{b)} β ist so groß wie α. Berechne γ.\\[1mm]γ = \linie{14mm}°\hspace{2mm}\code{6}};"]
# Paket: Viereck ABCD mit 80, 100, 120 und 60 Grad
def _viereck(a=40, b=25):
    """Viereck ABCD gegen den Uhrzeigersinn mit Innenwinkeln 80, 100, 120, 60 Grad. AB = a, BC = b, CD und DA so, dass es schließt."""
    v = lambda w: (math.cos(math.radians(w)), math.sin(math.radians(w)))
    r = (-(a * v(0)[0] + b * v(80)[0]), -(a * v(0)[1] + b * v(80)[1]))
    m11, m12, m21, m22 = v(140)[0], v(260)[0], v(140)[1], v(260)[1]
    det = m11 * m22 - m12 * m21
    c = (r[0] * m22 - m12 * r[1]) / det
    B = (a, 0); C = (B[0] + b * v(80)[0], B[1] + b * v(80)[1]); D = (C[0] + c * v(140)[0], C[1] + c * v(140)[1])
    return [(0, 0), B, C, D]


P = _viereck()
ox, oy = 104, -64
Q = [(ox + x, oy + y) for x, y in P]
s.append(r"\draw[line width=1.1pt,line join=round] " + " -- ".join(f"({x:.4f},{y:.4f})" for x, y in Q) + " -- cycle;")
s += bogen(*Q[0], 0, 80, 6, "80°", lr=4.6) + bogen(*Q[1], 80, 180, 6, "100°", lr=5.2)
s += bogen(*Q[2], 140, 260, 5, "120°", lr=5.6) + bogen(*Q[3], 260, 320, 7, "δ", lr=3.6)
s += [r"\node[anchor=north west,inner sep=0,align=left,text width=36mm] at (152,-14) {\textbf{c)} Berechne δ.\\[1mm]δ = \linie{14mm}°\\[1mm]\code{7}};"]
r.append(bild(73, s, top=2) + r"\vspace{4mm}")

# 4 Parallelen
r.append(r"\aufgabe{4}{\textit{g} und \textit{h} sind parallel. Berechne die Winkel.}")
s = []
S1, S2 = (58, -14), None
AB_ = 38
d = AB_ / math.tan(math.radians(50))     # Abstand g und h 38 mm, f mit 50 Grad
S2 = (S1[0] - d, S1[1] - AB_)
s += [rf"\draw[line width=1pt] (6,{S1[1]}) -- (104,{S1[1]}) node[above left,inner sep=1pt] {{$g$}};",
      rf"\draw[line width=1pt] (6,{S2[1]}) -- (104,{S2[1]}) node[above left,inner sep=1pt] {{$h$}};",
      gerade(S1[0], S1[1], 50, AB_ / math.sin(math.radians(50)) + 11, 17),
      rf"\node[anchor=west,inner sep=1.5pt] at ({S1[0]+17*math.cos(math.radians(50)):.2f},{S1[1]+17*math.sin(math.radians(50)):.2f}) {{$f$}};"]
s += bogen(*S1, 0, 50, 6, r"\idx{α}{1}", lr=4.5) + bogen(*S1, 50, 180, 4.5, r"\idx{β}{1}", lr=3.8)
s += bogen(*S2, 0, 50, 6, r"\idx{α}{2}", lr=4.5) + bogen(*S2, 230, 360, 4.5, r"\idx{δ}{2}", lr=3.8)
s += [r"\node[anchor=north west,inner sep=0,align=left] at (116,-2) {\idx{α}{1} = 50°};",
      r"\node[anchor=north west,inner sep=0,align=left] at (116,-12) {\idx{β}{1} = \linie{14mm}°\hspace{2mm}\code{8}};",
      r"\node[anchor=north west,inner sep=0,align=left] at (116,-22) {\idx{α}{2} = \linie{14mm}°\hspace{2mm}\code{9}};",
      r"\node[anchor=north west,inner sep=0,align=left] at (116,-32) {\idx{δ}{2} = \linie{14mm}°\hspace{2mm}\code{10}};"]
r.append(bild(62, s, top=2))
r.append(r"\newpage")

# 5 Schatzkarte
r.append(r"\aufgabe{5}{Konstruiere den Umkreis. Sein Mittelpunkt zeigt dir den Buchstaben.}")
E = 10                                    # 1 cm je Einheit
DORF = {"A": (1, 1), "B": (9, 1), "C": (8, 8)}
U = (5, 4)                                # Umkreismittelpunkt
_A, _B, _C = (DORF[k] for k in "ABC")
_a, _b, _c = math.dist(_B, _C), math.dist(_A, _C), math.dist(_A, _B)
IN = ((_a * _A[0] + _b * _B[0] + _c * _C[0]) / (_a + _b + _c), (_a * _A[1] + _b * _B[1] + _c * _C[1]) / (_a + _b + _c))   # Inkreismittelpunkt (für Schnelle)
# Lockbuchstaben rund um U. (6|3) liegt bei Inkreismittelpunkt und Schwerpunkt, (5|1) ist die Mitte von AB.
LOCK = {(3, 2): "R", (4, 2): "T", (5, 2): "P", (6, 2): "L", (7, 2): "K", (3, 3): "O", (4, 3): "D", (5, 3): "G", (6, 3): "B",
        (7, 3): "U", (3, 4): "Z", (4, 4): "F", (6, 4): "V", (7, 4): "J", (3, 5): "E", (4, 5): "Q", (5, 5): "X", (6, 5): "H",
        (7, 5): "W", (5, 6): "Y", (6, 6): "C", (5, 1): "S"}
LOCK[U] = "M"


def karte(sk=1.0, loesung=False):
    e = E * sk
    s = [rf"\draw[gitter,line width=0.35pt,step={e/2}] ({-0.5*e},{-1.5*e}) grid ({10.5*e},{9.5*e});",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] ({-0.5*e},0) -- ({10.6*e},0) node[below left,inner sep=1.5pt] {{\textit{{x}}}};",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] (0,{-1.5*e}) -- (0,{9.6*e}) node[below left,inner sep=1.5pt] {{\textit{{y}}}};",
         rf"\node[font=\klein,anchor=north east,inner sep=1pt] at (0,0) {{0}};"]
    for i in range(1, 11):
        s.append(rf"\draw[line width=0.7pt] ({i*e},{0.8}) -- ({i*e},{-0.8}) node[below,font=\klein,inner sep=1pt] {{{i}}};")
    for j in range(1, 10):
        s.append(rf"\draw[line width=0.7pt] (0.8,{j*e}) -- (-0.8,{j*e}) node[left,font=\klein,inner sep=1pt] {{{j}}};")
    if not loesung:
        for (x, y), b in sorted(LOCK.items()):
            s += [rf"\fill ({x*e},{y*e}) circle (0.45);",
                  rf"\node[anchor=south east,inner sep=0.6pt,font=\bfseries\fontsize{{9}}{{10}}\selectfont] at ({x*e},{y*e}) {{{b}}};"]
        s.append(rf"\node[star,star points=5,star point ratio=2.3,draw=ink,line width=0.6pt,inner sep=0,minimum size=3.2mm] at ({IN[0]*e:.2f},{IN[1]*e:.2f}) {{}};")
    A, B, C = (DORF[k] for k in "ABC")
    s.append(rf"\draw[line width=1.1pt,line join=round] ({A[0]*e},{A[1]*e}) -- ({B[0]*e},{B[1]*e}) -- ({C[0]*e},{C[1]*e}) -- cycle;")
    for k, (x, y), anc in (("A", A, "north east"), ("B", B, "north west"), ("C", C, "south")):
        s += [rf"\fill ({x*e},{y*e}) circle (0.7);", rf"\node[anchor={anc},inner sep=1.5pt,font=\bfseries] at ({x*e},{y*e}) {{{k}}};"]
    return s


s = ["\\begin{scope}[shift={(8,-98)}]"] + karte() + [r"\end{scope}"]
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
aussagen = [("a", "Scheitelwinkel sind zusammen immer 180° groß.", 12),
            ("b", "Ein Dreieck kann zwei rechte Winkel haben.", 13),
            ("c", "Für einen möglichst großen runden Tisch aus einer dreieckigen Platte braucht man den Inkreis.", 14)]
for b_, txt, k in aussagen:
    r.append(r"\noindent\begin{tabular}{@{}p{6mm}@{}p{178.6mm}@{}}\textbf{" + b_ + r")} & " + txt + r"\end{tabular}\par\vspace{0.5mm}")
    r.append(r"\noindent\hspace*{6mm}\kasten~wahr\hspace{5mm}\kasten~falsch\hspace{4mm}\code{" + str(k) + r"}\hspace{6mm}Begründung:~\rest\par\vspace{3.5mm}")

# Codetabelle: je Codekreis die möglichen Ergebnisse, darunter die Buchstaben. Richtig ergibt WEIHNACHTSMANN.
CODES = [
    (1, [("5", "R"), ("20", "W"), ("9", "K")]),
    (2, [("60", "L"), ("120", "E"), ("300", "U")]),
    (3, [("5", "D"), ("8", "O"), ("15", "I")]),
    (4, [("18", "P"), ("3", "H"), ("12", "G")]),
    (5, [("110", "R"), ("70", "N"), ("20", "Z")]),
    (6, [("40", "A"), ("110", "E"), ("50", "U")]),
    (7, [("120", "B"), ("240", "F"), ("60", "C")]),
    (8, [("50", "O"), ("230", "K"), ("130", "H")]),
    (9, [("50", "T"), ("130", "R")]),
    (10, [("50", "L"), ("130", "S")]),
    (11, None),
    (12, [("wahr", "P"), ("falsch", "A")]),
    (13, [("wahr", "E"), ("falsch", "N")]),
    (14, [("wahr", "N"), ("falsch", "D")]),
]
WORT = "WEIHNACHTSMANN"
r.append(r"\vspace{1mm}\noindent\textbf{Codetabelle}\par\vspace{2mm}")
s = []
for idx, (k, opts) in enumerate(CODES):
    col, row = idx % 5, idx // 5
    x, y = col * 37.1, -row * 11
    s.append(rf"\node[circle,draw=ink,line width=0.9pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{{10}}{{10}}\selectfont] at ({x+3},{y-5}) {{{k}}};")
    if opts is None:
        s.append(rf"\node[anchor=west,align=left,font=\klein] at ({x+7},{y-5}) {{Buchstabe von\\der Karte}};")
        continue
    ow = 11.5 if any(len(o) > 3 for o, _ in opts) else 8.5
    for j, (o, b_) in enumerate(opts):
        xx = x + 8 + (j + .5) * ow
        s.append(rf"\node[font=\klein] at ({xx},{y-2.6}) {{{o}}};")
        s.append(rf"\node[font=\bfseries\klein] at ({xx},{y-7.6}) {{{b_}}};")
    s.append(rf"\draw[gitter,line width=0.5pt] ({x+7},{y-5}) -- ({x+8+len(opts)*ow},{y-5});")
r.append(bild(32, s, top=1, opts="draw=ink") + r"\vspace{2mm}")
s, x, k = [r"\node[anchor=west,font=\bfseries] at (0,-5) {Lösungswort};"], 37, 0
for ch in WORT:
    k += 1
    s += [rf"\draw[line width=1pt] ({x},0) rectangle ({x+8},-10);",
          rf"\node[font=\fontsize{{8}}{{8}}\selectfont] at ({x+4},-12.5) {{{k}}};"]
    x += 8.6
r.append(bild(14, s, opts="draw=ink"))

open("weihnachtsraetsel.tex", "w").write(griechisch(PRE + "\n".join(r) + "\n\\end{document}\n"))


# ---------------------------------------------------------------- Lösung im Layout des Erwartungshorizonts
LP = PRE.replace(r"\renewcommand\normalsize{\fontsize{13}{19}\selectfont}", r"\renewcommand\normalsize{\fontsize{11}{15}\selectfont}")


def ct(nr, b_):
    """Codekreis mit Buchstabe im Text, ohne die Zeile zu strecken."""
    return (r"\hspace{2mm}\smash{\tikz[baseline=(c.base)]\node[circle,draw=ink,line width=0.8pt,inner sep=0,minimum size=5mm,"
            r"font=\bfseries\fontsize{9}{9}\selectfont] (c) {" + str(nr) + r"};}\,\textbf{" + b_ + "}")


def zeile(nr, inhalt):
    return rf"\rule{{0pt}}{{5mm}}{nr} & \rule{{0pt}}{{5mm}}" + inhalt + r"\\[1.5mm]\hline"


L = [r"\noindent\renewcommand\arraystretch{1.5}\begin{tabular}{|p{60mm}|>{\centering\arraybackslash}p{48mm}|>{\raggedleft\arraybackslash}p{61mm}|}\hline",
     r"Lösung Weihnachtsrätsel & \textbf{\fontsize{13}{15}\selectfont Geometrie} & Mathe, Jg. 8\\\hline\end{tabular}\par\vspace{6mm}"]
R = []
R.append(zeile("1", r"\textbf{a)} 4 · (\textit{x} + 5) = 4\textit{x} + 20. Emil hat die 5 nicht mit 4 malgenommen." + ct(1, "W") + r"\par"
               r"\textbf{b)} β = 180° − 60° = 120°. β und der Winkel mit 60° sind Nebenwinkel, zusammen also 180°." + ct(2, "E")))
R.append(zeile("2", r"\textbf{a)} 3 · (2\textit{x} + 5) = 6\textit{x} + 15" + ct(3, "I") + r"\hspace{12mm}\textbf{b)} 6\textit{a} + 18 = 6 · (\textit{a} + 3)" + ct(4, "H")))
R.append(zeile("3", r"\textbf{a)} α = 70°, gemessen" + ct(5, "N") + r"\hspace{8mm}\textbf{b)} γ = 180° − 70° − 70° = 40°" + ct(6, "A") + r"\par"
               r"\textbf{c)} δ = 360° − 80° − 100° − 120° = 60°" + ct(7, "C")))
R.append(zeile("4", r"\idx{β}{1} = 180° − 50° = 130°, Nebenwinkel zu \idx{α}{1}" + ct(8, "H") + r"\par"
               r"\idx{α}{2} = 50°, Stufenwinkel zu \idx{α}{1}" + ct(9, "T") + r"\par"
               r"\idx{δ}{2} = 180° − 50° = 130°, Nebenwinkel zu \idx{α}{2}" + ct(10, "S")))
# 5 Karte mit Mittelsenkrechten und Umkreis
SK = 0.68
e = E * SK


def lbild(h, inhalt):
    return "\n".join([r"\begin{tikzpicture}[line width=0.8pt,draw=ink,x=1mm,y=1mm,baseline=(current bounding box.north)]",
                      rf"\useasboundingbox (0,0) rectangle (166,{-h});"] + inhalt + [r"\end{tikzpicture}"])


def gerade_pq(p, q, l1, l2):
    """Gerade durch p in Richtung q, l1 und l2 in Einheiten nach hinten und vorn."""
    n = math.hypot(*q)
    ux, uy = q[0] / n, q[1] / n
    return rf"\draw[line width=1pt] ({(p[0]-l1*ux)*e:.2f},{(p[1]-l1*uy)*e:.2f}) -- ({(p[0]+l2*ux)*e:.2f},{(p[1]+l2*uy)*e:.2f});"


A, B, C = (DORF[k] for k in "ABC")
Rr = math.dist(U, A)
s = ["\\begin{scope}[shift={(5,-67.1)},font=\\fontsize{9}{10}\\selectfont]"] + [t.replace(r"\klein", r"\fontsize{9}{10}\selectfont") for t in karte(SK, loesung=True)]
s += [gerade_pq(((A[0]+B[0])/2, (A[1]+B[1])/2), (0, 1), 2.3, 5.5),
      gerade_pq(((A[0]+C[0])/2, (A[1]+C[1])/2), (C[1]-A[1], A[0]-C[0]), 4.5, 2.0),
      rf"\draw[line width=0.8pt] ({U[0]*e},{U[1]*e}) circle ({Rr*e:.2f});",
      rf"\fill ({U[0]*e},{U[1]*e}) circle (0.6);",
      rf"\node[anchor=south west,inner sep=1pt,font=\bfseries\fontsize{{9}}{{10}}\selectfont] at ({U[0]*e},{U[1]*e}) {{M}};",
      r"\end{scope}"]
s.append(r"\node[anchor=north west,inner sep=0,align=left,text width=72mm] at (94,-2) {Die Mittelsenkrechte von \textbf{AB} ist die Gerade bei \textit{x} = 5. "
         r"Die Mittelsenkrechte von \textbf{AC} geht durch die Mitte von \textbf{AC} und steht senkrecht auf \textbf{AC}.\\[2mm]"
         r"Beide schneiden sich im Umkreismittelpunkt \textbf{U}(5\,|\,4). Der Umkreis geht durch \textbf{A}, \textbf{B} und \textbf{C}, sein Radius ist 5 cm.\\[2mm]"
         r"Der Schatz liegt beim Buchstaben M." + ct(11, "M") + "};")
R.append(zeile("5", lbild(79, s)))
R.append(zeile("6", r"\textbf{a)} falsch" + ct(12, "A") + r"\hspace{2mm} Scheitelwinkel sind gleich groß. Nebenwinkel sind zusammen 180° groß.\par"
               r"\textbf{b)} falsch" + ct(13, "N") + r"\hspace{2mm} Zwei rechte Winkel sind schon 180°. Für den dritten Winkel bliebe 0°.\par"
               r"\textbf{c)} wahr" + ct(14, "N") + r"\hspace{2mm} Der Inkreis berührt alle drei Seiten. Er ist der größte Kreis, der ganz in das Dreieck passt."))
R.append(zeile("", r"Lösungswort: \textbf{WEIHNACHTSMANN}"))
# Für Schnelle: Inkreis
rin = 2 * (0.5 * abs((B[0]-A[0])*(C[1]-A[1]) - (C[0]-A[0])*(B[1]-A[1]))) / (math.dist(A, B) + math.dist(B, C) + math.dist(A, C))


def halbierende(P, Q1, Q2, l2):
    v1 = ((Q1[0]-P[0]) / math.dist(P, Q1), (Q1[1]-P[1]) / math.dist(P, Q1))
    v2 = ((Q2[0]-P[0]) / math.dist(P, Q2), (Q2[1]-P[1]) / math.dist(P, Q2))
    return gerade_pq(P, (v1[0]+v2[0], v1[1]+v2[1]), 0, l2)


s = ["\\begin{scope}[shift={(5,-67.1)},font=\\fontsize{9}{10}\\selectfont]"] + [t.replace(r"\klein", r"\fontsize{9}{10}\selectfont") for t in karte(SK, loesung=True)]
s += [halbierende(A, B, C, 7.0), halbierende(B, A, C, 5.0),
      rf"\draw[line width=0.8pt] ({IN[0]*e:.2f},{IN[1]*e:.2f}) circle ({rin*e:.2f});",
      rf"\fill ({IN[0]*e:.2f},{IN[1]*e:.2f}) circle (0.6);", r"\end{scope}"]
s.append(r"\node[anchor=north west,inner sep=0,align=left,text width=72mm] at (94,-2) {Die Winkelhalbierenden bei \textbf{A} und \textbf{B} schneiden sich im Inkreismittelpunkt, etwa bei (6,4\,|\,3,2). "
         r"Das ist der Stern auf der Karte.\\[2mm]Der Radius ist der Abstand zu einer Seite, etwa 2,2 cm.};")
R.append(zeile(r"\stern", lbild(79, s)))
KOPF = [r"\noindent\renewcommand\arraystretch{1}\begin{tabular}{|p{8mm}|p{166mm}|}\hline", r"\rule{0pt}{5mm}\textbf{Nr} & \textbf{Lösung}\\[1.5mm]\hline"]
open("weihnachtsraetsel-loesung.tex", "w").write(griechisch(LP + "\n".join(L + KOPF + R) + "\n\\end{tabular}\n\\end{document}\n"))
