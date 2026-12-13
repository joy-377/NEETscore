# Optional daily background push service
The website already supports permission-based local OS reminders while open. This worker is NOT deployed or live-tested. To receive one push per day even when the website is closed, deploy a separately configured service. Browser/OS permission and push support remain prerequisites; delivery is never guaranteed.

1. Install Node.js and run `npm install` in this folder. Copy wrangler.toml.example to wrangler.toml. Replace site origin and contact email.
2. `npx wrangler login`, `npx wrangler d1 create neetsakha-push`; paste the database ID into wrangler.toml.
3. `npx wrangler d1 execute neetsakha-push --remote --file schema.sql`.
4. `npm run keys`; keep the private key secret. Run `npx wrangler secret put VAPID_PUBLIC_KEY` and `npx wrangler secret put VAPID_PRIVATE_KEY`, pasting the corresponding keys. NEVER commit private keys.
5. `npm run deploy`. Configure `config/push.js` in the website with the Worker HTTPS origin (no trailing slash) and public key. Rebuild and deploy. Click Enable notifications. Test subscribe, unsubscribe, and scheduled delivery in your real browser. The cron runs daily at 18:00 IST (12:30 UTC).
6. Before public deployment, add Cloudflare rate limiting/abuse controls on subscription endpoints, verify privacy disclosures and resource quotas, and test provider compatibility, D1 pagination, and cron execution limits. Origin checks alone are not authentication. This scaffold is intended for initial small-scale testing, not a production guarantee.

The D1 table stores only push subscription capability URLs, keys and language, not student names or MCQ activity. Treat endpoints as sensitive, restrict database access, and delete on unsubscribe. Endpoint host validation rejects arbitrary remote URLs. If delivery fails transiently, this starter does not retry that day (at-most-one send attempt per day).
