// Retires the old React app's service worker so returning visitors get the new static page.
// ponytail: keep this file a few months, delete once old visitors have cycled through.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', async () => {
  await self.registration.unregister();
  for (const c of await self.clients.matchAll({ type: 'window' })) c.navigate(c.url);
});
