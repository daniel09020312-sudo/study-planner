/* 한 입 단어: 인터넷이 없어도 열리게. 파일을 바꾸면 V를 올린다. */
var V = 'hanip-f451-1';
var FILES = ['./', 'index.html', 'app.css?v=1', 'data.js?v=1', 'app.js?v=1', 'font.woff2', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png'];
self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(V).then(function (c) { return c.addAll(FILES); }));
  self.skipWaiting();
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('hanip-f451-') === 0 && k !== V; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var r = e.request;
  if (r.method !== 'GET') return;
  var u = new URL(r.url);
  if (u.origin !== location.origin || u.pathname.indexOf('/f451/') !== 0) return;
  if (/\/(icon|apple-touch)[^/]*\.png$/.test(u.pathname)) return;
  if (r.mode === 'navigate') {
    // 화면: 인터넷에서 새 것을 먼저(3초 넘으면 저장해 둔 것), 안 되면 저장해 둔 것
    e.respondWith(caches.open(V).then(function (c) {
      var net = fetch(r).then(function (res) { if (res.ok && !res.redirected) c.put('./', res.clone()); return res; });
      var slow = new Promise(function (ok) { setTimeout(ok, 3000); }).then(function () { return c.match('./'); });
      return Promise.race([net.catch(function () { return c.match('./'); }), slow.then(function (m) { return m || net; })]);
    }));
    return;
  }
  e.respondWith(caches.match(r).then(function (m) {
    return m || fetch(r).then(function (res) {
      if (res.ok) { var cp = res.clone(); caches.open(V).then(function (c) { c.put(r, cp); }); }
      return res;
    });
  }));
});
