const CACHE="lingua-80549d307e";
const FILES=["./","index.html","manifest.webmanifest","img/lexi.webp","img/nova.webp","img/miko.webp","img/zippy.webp","img/orion.webp","img/icon-192.png","img/icon-512.png","img/icon-maskable.png","img/icon-180.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
// prima la rete (così arrivano gli aggiornamenti), senza rete la copia salvata
self.addEventListener("fetch",e=>{
  const r=e.request;if(r.method!=="GET")return;
  e.respondWith(fetch(r).then(res=>{if(res.ok&&new URL(r.url).origin===location.origin){const c=res.clone();caches.open(CACHE).then(x=>x.put(r,c))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match("index.html"))));
});
