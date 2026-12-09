// 앱개발부 게임 — 앱으로 설치했을 때 빠르게 열리고, 인터넷이 없어도 게임 목록은 보이게 하는 서비스 워커.
// 게임 자체(다른 사이트)와 플레이 시간 카운터는 건드리지 않는다.
const CACHE = 'appdev-games-v1';
const SHELL = ['./', 'index.html', 'games.json', 'manifest.webmanifest', 'app/icon.svg', 'app/icon-192.png', 'app/icon-512.png', 'icons/default.svg'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  // 페이지와 게임 목록은 항상 최신을 먼저 (새 게임이 바로 보이게), 인터넷이 없으면 저장해 둔 것
  if (req.mode === 'navigate' || url.pathname.endsWith('/games.json') || url.pathname.endsWith('/index.html')) {
    e.respondWith(fetch(req).then(res => { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res; })
      .catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('index.html'))));
    return;
  }
  // 아이콘 같은 그림은 저장해 둔 것을 먼저 보여 주고, 뒤에서 새로 받아 둔다
  if (url.pathname.includes('/icons/') || url.pathname.includes('/app/')) {
    e.respondWith(caches.match(req).then(hit => {
      const net = fetch(req).then(res => { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res; }).catch(() => hit);
      return hit || net;
    }));
  }
});
