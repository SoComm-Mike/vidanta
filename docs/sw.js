// Offline support. The page is always checked with the server when online (no-cache) and falls back to the saved copy offline.
// version.json is never cached, so the update check always sees the newest build.
// Other files are served from the saved copy and refreshed in the background.
const V='vidanta-v3',CORE=['./','index.html','map.jpg','manifest.webmanifest','icons/icon-180.png','icons/icon-192.png','icons/icon-512.png','icons/favicon-32.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k.startsWith('vidanta-')).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url);
 if(u.origin===location.origin&&u.pathname.endsWith('/version.json'))return;
 if(q.mode==='navigate'){e.respondWith(fetch(q.url,{cache:'no-cache',credentials:'same-origin'}).then(r=>{const c=r.clone();caches.open(V).then(x=>x.put('index.html',c));return r}).catch(()=>caches.match('index.html',{ignoreSearch:true})));return}
 const font=u.hostname==='fonts.googleapis.com'||u.hostname==='fonts.gstatic.com';
 if(u.origin!==location.origin&&!font)return;
 e.respondWith(caches.open(V).then(c=>c.match(q,{ignoreSearch:true}).then(hit=>{const net=fetch(q).then(r=>{if(r.ok||r.type==='opaque')c.put(q,r.clone());return r}).catch(()=>hit);return hit||net})))});
