// Najprv sieť, pri výpadku posledná uložená kópia. Nová verzia sa tak ukáže hneď po načítaní.
const CACHE = 'prvy-dotyk-v1';
const SHELL = ['./', 'manifest.webmanifest', 'icons/icon-192.png'];
const FONTS = ['https://fonts.googleapis.com', 'https://fonts.gstatic.com'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  // Doménu github.io zdieľajú aj iné projekty, maž len vlastné staré cache.
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith('prvy-dotyk-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const r = e.request, origin = new URL(r.url).origin;
  if (r.method !== 'GET' || (origin !== location.origin && !FONTS.includes(origin))) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    try {
      const res = await fetch(r);
      if (res.ok || res.type === 'opaque') e.waitUntil(cache.put(r, res.clone()));
      return res;
    } catch (err) {
      const hit = await cache.match(r) || (r.mode === 'navigate' && await cache.match('./'));
      if (hit) return hit;
      throw err;
    }
  })());
});
