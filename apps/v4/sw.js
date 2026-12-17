/* Service Worker der UAV-Plattform v4: App-Shell offline, Leaflet und gespeicherte Kartenkacheln aus dem Cache. */
const SHELL = 'uav-v4-shell-1';
const LIB = 'uav-v4-lib';
const TILES = 'uav-tiles';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon.svg', './icon-192.png', './icon-512.png'];
let simOffline = false;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(SHELL).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => ![SHELL, LIB, TILES].includes(k)).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('message', e => {
  if (e.data && e.data.type === 'offline') simOffline = !!e.data.on;
});

async function cacheFirst(cacheName, req) {
  const hit = await caches.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res && (res.ok || res.type === 'opaque')) (await caches.open(cacheName)).put(req, res.clone());
  return res;
}
async function shellFirst(req) {
  // Netz zuerst, damit Änderungen am Prototyp ankommen; ohne Netz die gespeicherte App-Shell.
  if (!simOffline) {
    try {
      const res = await fetch(req);
      if (res.ok) (await caches.open(SHELL)).put(req, res.clone());
      return res;
    } catch (err) { /* offline: weiter mit dem Cache */ }
  }
  return (await caches.match(req, { ignoreSearch: true })) || caches.match('./index.html');
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin === self.location.origin) { e.respondWith(shellFirst(req)); return; }
  if (url.hostname === 'unpkg.com') { e.respondWith(cacheFirst(LIB, req)); return; }
  if (url.hostname === 'tile.openstreetmap.org') {
    e.respondWith(caches.match(req.url).then(hit => hit || (simOffline
      ? new Response('', { status: 504, statusText: 'offline (simuliert)' })
      : fetch(req))));
  }
  // Wetter (Bright Sky) und Geozonen (DIPUL) gehen immer live ins Netz.
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({ type: 'window' }).then(list => list[0] ? list[0].focus() : self.clients.openWindow('./index.html')));
});
