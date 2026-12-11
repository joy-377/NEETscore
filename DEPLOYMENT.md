# Hosting, SEO, AdSense and sign-in — review edition

## Local test / deployment root

Open the extracted `index.html` directly, or run `Start-Local-Server.cmd` if Python 3 is available. That server binds only to the local machine (`127.0.0.1:8765`) and disables directory listing. It is not a production server. Keep the server window open while testing. On Cloudflare Pages or another static host, publish the **contents** of the NEETScore folder as the site root, so `/index.html`, `/data/`, `/assets/`, `/ads.txt`, `/robots.txt` and `/sitemap.xml` resolve together. For private testing use hosting-level access controls; noindex/robots are not access controls.

This package retains the owner's MedSpore reference design as adapted in V0.5.1. The supplied MedSpore archive has the publisher meta tag and `ads.txt` entry; no active AdSense script was found in its main HTML/JS. The exact line and tag are carried over. The standard Google script using the same public publisher ID is documented in `config/adsense-code.txt`. No account credentials, auth project, MedSpore URL, site verification token or live ad code were reused. The new site must be added and approved in the owner's AdSense account. Review actual content, rights, consent, privacy and site configuration; keep live ads out of active quizzes/exams. Do not click test ads.

- Google AdSense new-site approval: https://support.google.com/adsense/answer/12169212
- Google sitemap documentation: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap

## Configure after choosing the real domain

Edit `config/site-config.json`. `siteUrl` is deliberately empty; set it to the actual verified HTTPS origin, not the existing MedSpore domain. Add the actual publisher contact email and Search Console verification string only when supplied by the site owner. Leave `publishPublicPages`, `adsenseEnabled`, `adsenseSiteApproved`, `consentReady` false until the relevant reviews are complete. Then run `python tools/configure-site.py` (or `py -3 tools/configure-site.py`).

This writes the appropriate canonical and robots tags, `robots.txt`, `ads.txt`, `sitemap.xml` and `config/site.js`. The supplied XML is an empty review template, NOT a sitemap ready to submit. It will contain 12 actual supporting-page URLs after domain + public-page approval are set; the draft MCQ app stays noindex. Submit only valid HTTPS URLs that the site actually serves and that are indexable. Google can index only after crawling/review and does not guarantee rankings. `_headers` includes no-cache for manifests/extensions and noindex headers for question data/production directories. It is Cloudflare Pages-specific; adapt response headers if you use another host. Static subject/chapter summary pages are included, not unreviewed static solved-question pages. Generate and index the individual solved MCQ pages only after academic/rights approval.

AdSense optional configuration only injects the standard script into the static study index if **all** explicit launch flags are true. That is a hook, not a working consent manager. Confirm consent integration and actual account/site approval first; revise privacy/terms for live services. No ads run in the shipped review edition. Keep account identity and policy records separate from MedSpore.

## Google sign-in

Guest mode works normally. `config/auth-config.example.json` has empty provider fields. The Profile sign-in button is intentionally disabled. No cloud login, Firebase database or sync has been activated. Use a separate authorized NEETScore project and OAuth client configuration when ready. Do not paste private API secrets into client files. Account integration and live security rules require separate testing. No MedSpore production login or student records were copied.

## PWA and cache

`manifest.webmanifest` includes local icons. The hosted service worker caches a small shell, reads catalog/extension updates network-first, and caches immutable pack parts/assets on demand. It does not pre-cache thousands of images at install. The first hosted visit may not yet have all data offline; perform another online load after the worker controls the page. Offline availability depends on browser storage/cache quotas. If updating from an older hosted release, allow the new service worker to update, refresh, and check Content Manager totals; clear only stale app cache if necessary (export progress before clearing browser site data). Direct `file://` mode doesn't use service workers. Native browser restart, actual hosted service worker and PWA installation were not verified in this execution environment.
