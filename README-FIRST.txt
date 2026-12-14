NEET SAKHA | Version 2 | 14 December 2026
===================================================
DEPLOYMENT (existing GitHub repository / Cloudflare Pages)
1. Extract the ZIP. Its root contains index.html, app.js, assets/, css/, data/, practice/, subjects/, hi/ and other site files.
2. Back up existing repository and export your study progress (Settings) before replacing it. Keep the Git repository name NEETscore and its .git directory unchanged.
3. Replace the OLD website files with the extracted files; remove stale old data/packs, data/catalogs, data/extensions, data/json, data/i18n, old practice/ and old hi/ before copying. Do not merely merge old and new builds.
4. Commit and push to the existing deployment branch. In Cloudflare Pages use framework preset None, no build command, and the folder containing index.html as the output/root directory (normally the repository root, or '.' for the output directory). Do not upload this ZIP as one website asset.
5. Open the deployed URL in a new private window, then reload your usual browser. Old service-worker cache is versioned and invalidated on the new installation. Export progress before manually clearing site data; progress is browser-local.
For local testing: extract the entire folder, use Start-Local-Server.cmd (Python required) and open http://localhost:8000/index.html. Static practice pages also work directly from extracted files; full-bank tools use HTTP JSON fetch.

DATA
52,409 unique production MCQs, 5,212 visual questions, 1,985 micro-topic practice sets (15–44 questions per set). No production IDs removed; old 30 demonstration-only records are not counted or included. 52,009 existing Hindi records are integrated; 400 missing translations are explicitly marked and retain their full original English content. No new translations are invented. All answer indices and option order preserved. Core English/Hindi records in data/v2/*.json; English, Hindi, index and manifests split into bounded files. QUESTION-BANK-AUDIT.json contains exact missing IDs and counts. BROWSER-QA.txt documents embedded browser tests. Technical taxonomy labels without verified Hindi equivalents may remain English. Scientific notation and source references retained.

NAVIGATION
Home -> subject -> chapter -> topic -> subtopic -> micro-topic -> practice. Back takes one level. One bilingual HTML page per micro-topic, with direct links and pre-rendered questions in both available languages. The language toggle preserves the question, option order, answer and progress. The practice page does not fetch the entire bank. Daily uses a small pool; Custom/Test/Insight/library tools use versioned JSON shards on demand. Static practice records attempts, saves and reports in the same local storage as the main application. Older Hindi review URLs are redirected to the same bilingual page.

LIMITS
Original MCQs and translation drafts have been structurally checked, not independently academically/linguistically approved. Public indexing/ads remain in previous review configuration. The existing PYQ and articles placeholders, optional Firebase authentication and push-service configuration are retained; no external backend has been configured or deployed. Browser test environment prohibits real network navigation; embedded Chromium tests and full-bank simulated fetch tests were run instead. Production deployment is not performed by this package.

FUTURE UPDATES
Keep Question IDs stable. Update matching English and Hindi JSON shards and regenerate corresponding static practice pages, subject totals, registry and manifest together. Do not edit counts separately or add duplicate IDs. Keep each file below 25,000,000 bytes. Use the audit JSON to locate original questions and verify coverage. Preserve unchanged routes where possible.
