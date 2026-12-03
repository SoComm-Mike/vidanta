// Offline support. The page is fetched fresh when online and falls back to the saved copy offline.
// Other files are served from the saved copy and refreshed in the background.
const V='vidanta-v1',CORE=['./','index.html','map.jpg','manifest.webmanifest','icons/icon-180.png','icons/icon-192.png','icons/icon-512.png','icons/favicon-32.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url);
 if(q.mode==='navigate'){e.respondWith(fetch(q).then(r=>{const c=r.clone();caches.open(V).then(x=>x.put('index.html',c));return r}).catch(()=>caches.match('index.html',{ignoreSearch:true})));return}
 const font=u.hostname==='fonts.googleapis.com'||u.hostname==='fonts.gstatic.com';
 if(u.origin!==location.origin&&!font)return;
 e.respondWith(caches.open(V).then(c=>c.match(q,{ignoreSearch:true}).then(hit=>{const net=fetch(q).then(r=>{if(r.ok||r.type==='opaque')c.put(q,r.clone());return r}).catch(()=>hit);return hit||net})))});
