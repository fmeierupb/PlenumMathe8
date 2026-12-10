// Eigener Cache-Präfix, damit andere Werkzeuge unter derselben Adresse unberührt bleiben.
const CACHE = 'plenum-f1ed396e';
// Alles, was beim ersten Aufruf in den Speicher kommt.
const FILES = [
  './',
  './ab.html',
  './ab/ab-dreiecke-zeichnen.pdf',
  './ab/ab-dreiecke-zeichnen.svg',
  './ab/ab-dreiecke-zeichnen-2.svg',
  './ab/ab-mittelsenkrechte-winkelhalbierende.pdf',
  './ab/ab-mittelsenkrechte-winkelhalbierende.svg',
  './ab/ab-stufenwinkel-wechselwinkel.pdf',
  './ab/ab-stufenwinkel-wechselwinkel.svg',
  './ab/ab-ueben-winkel.pdf',
  './ab/ab-ueben-winkel.svg',
  './ab/ab-umkreis-inkreis.pdf',
  './ab/ab-umkreis-inkreis.svg',
  './ab/ab-wiederholung.pdf',
  './ab/ab-wiederholung.svg',
  './ab/ab-winkel-geradenkreuzungen.pdf',
  './ab/ab-winkel-geradenkreuzungen.svg',
  './ab/ab-winkel-zeichnen-2.svg',
  './ab/ab-mittelsenkrechte-winkelhalbierende-2.svg',
  './ab/ab-umkreis-inkreis-2.svg',
  './ab/checkliste-vorlage.svg',
  './ab/checkliste-vorlage-2.svg',
  './ab/checkliste-vorlage.pdf',
  './ab/ab-winkel-zeichnen.pdf',
  './ab/ab-winkel-zeichnen.svg',
  './ab/ab-winkelsumme.pdf',
  './ab/ab-winkelsumme.svg',
  './ab/kaestchen.svg',
  './checkliste.html',
  './dreiecke-zeichnen.html',
  './img/schule-karte.jpg',
  './einfuehrung-winkel-kreuzungen.html',
  './icon-180.png',
  './icon-192.png',
  './icon-512.png',
  './index.html',
  './manifest.webmanifest',
  './mittelsenkrechte-winkelhalbierende.html',
  './stufenwinkel-wechselwinkel.html',
  './ueben-winkel.html',
  './umkreis-inkreis.html',
  './wiederholung.html',
  './winkel-zeichnen.html',
  './winkelsumme.html',
  './ab/weihnachtsraetsel.pdf',
  './ab/weihnachtsraetsel.svg',
  './ab/weihnachtsraetsel-2.svg',
  './ab/weihnachtsraetsel-loesung.pdf',
  './ab/weihnachtsraetsel-loesung.svg',
  './ab/checkliste-klausur.pdf',
  './ab/checkliste-klausur.svg',
  './ab/checkliste-klausur-2.svg',
  './ab/checkliste-klausur-3.svg',
  './ab/checkliste-klausur-4.svg',
  './ab/checkliste-klausur-loesungen.pdf',
  './ab/checkliste-klausur-loesungen.svg'
];

// 'reload' umgeht den Browser-Zwischenspeicher, damit wirklich die neue Fassung im Speicher landet.
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith('plenum-') && k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// Erst vom Netz laden, nach 4 Sekunden ohne Antwort die gespeicherte Fassung nehmen.
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const net = fetch(req, { cache: 'no-cache' }).then(res => {
      if (res.ok && !new URL(req.url).search) cache.put(req, res.clone());
      return res;
    });
    net.catch(() => {});
    const timeout = new Promise(r => setTimeout(r, 4000, null));
    try {
      const res = await Promise.race([net, timeout]);
      if (res) return res;
    } catch (err) {}
    const hit = await cache.match(req, { ignoreSearch: true });
    if (hit) return hit;
    // Eine Seite, die weder im Netz noch im Speicher ist, führt zur Startseite statt auf eine Fehlerseite ohne Rückweg.
    if (req.mode === 'navigate') { const start = await cache.match('./'); if (start) return start; }
    return net;
  })());
});
