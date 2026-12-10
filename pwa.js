// Local file mode intentionally makes no network requests. Hosted PWA mode is optional.
if('serviceWorker' in navigator && /^https?:$/.test(location.protocol)) navigator.serviceWorker.register('./sw.js').catch(console.warn);
