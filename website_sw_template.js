// Saves the whole site on the phone, so it opens without internet.
const CACHE = "notes-__VERSION__";
const FILES = [
  "./", "content.js", "manifest.json", "icon.svg",
  "https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js",
  "https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js",
  "https://cdn.jsdelivr.net/gh/highlightjs/cdn-release@11.9.0/build/highlight.min.js"
];

self.addEventListener("install", e => {
  // "reload" skips the browser's own cache, so a new version is really new
  const requests = FILES.map(f => new Request(f, { cache: "reload" }));
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(requests)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith("notes-") && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const wanted = e.request.mode === "navigate" ? "./" : e.request;
  e.respondWith(caches.match(wanted).then(hit => hit || fetch(e.request)));
});
