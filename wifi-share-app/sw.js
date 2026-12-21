var C='wifi-share-app-v1';
self.addEventListener('install',function(e){e.waitUntil(caches.open(C).then(function(c){return c.addAll(['./','index.html','app.js','manifest.webmanifest','icon.svg']);}));self.skipWaiting();});
self.addEventListener('activate',function(e){e.waitUntil(clients.claim());});
self.addEventListener('fetch',function(e){if(e.request.method!=='GET')return;
e.respondWith(fetch(e.request).then(function(r){var copy=r.clone();caches.open(C).then(function(c){c.put(e.request,copy);});return r;}).catch(function(){return caches.match(e.request);}));});
