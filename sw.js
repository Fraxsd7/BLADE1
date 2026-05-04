// Service Worker — Blade 1
// Esto hace que la app funcione sin internet
// y se pueda instalar como app real en el celular

const CACHE_NAME = 'blade1-v1';

// Archivos que se guardan en el celular para funcionar offline
const ARCHIVOS_CACHE = [
  '/index.html',
  '/manifest.json'
];

// Cuando se instala el service worker, guarda los archivos
self.addEventListener('install', evento => {
  evento.waitUntil(
    caches.open(CACHE_NAME).then(cache => {
      return cache.addAll(ARCHIVOS_CACHE);
    })
  );
});

// Cuando la app pide un archivo, lo busca primero en cache
self.addEventListener('fetch', evento => {
  // Las llamadas a la Raspberry siempre van por red (nunca cache)
  if (evento.request.url.includes(':5000')) {
    return fetch(evento.request);
  }

  evento.respondWith(
    caches.match(evento.request).then(respuesta => {
      return respuesta || fetch(evento.request);
    })
  );
});

// Limpia caches viejos cuando hay una versión nueva
self.addEventListener('activate', evento => {
  evento.waitUntil(
    caches.keys().then(nombres => {
      return Promise.all(
        nombres
          .filter(nombre => nombre !== CACHE_NAME)
          .map(nombre => caches.delete(nombre))
      );
    })
  );
});
