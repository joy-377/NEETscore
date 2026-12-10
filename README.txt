NEETScore - MedSpore Reference v0.5.1 | Integrated review replacement build
=========================================================
QUICK START (Windows / Mac)
1. Extract this entire ZIP into a NEW folder. Do not open index.html inside the ZIP.
2. Open NEETScore/index.html in current Chrome or Edge.
3. All data and question graphics are bundled; no npm install or internet is intended for normal local use. Keep the full folder intact. For hosting, serve the folder using static HTTP(S).
4. This is a review/testing copy, NOT an academically approved public release. Keep the earlier V0.5 archive and any exported progress as backups.

CONTENT
22,555 loaded records: 22,525 production review drafts (Biology XI B01, B02, B03; Physics XI B08, B09; Chemistry XI B12, B13) and all 30 original demo records. Three Class XII subjects have five demo questions each. Biology B04 remains reserved. 952 original production visual MCQs and three original demo graphics. No NCERT academic images included. No official past NEET paper packs.

WORKFLOW
Same MedSpore-derived Home, hero image, navigation, compact subject cards, Daily, Custom, Test, Insight, Settings and profile design. New five-level subject/chapter/topic/subtopic/micro-topic navigation. Search and image library page up to 60 records at once; Browse practice up to 50, Custom up to 200. Timed mixed Mini Mock 30 and Short Mock 15, not the full 180-question NEET examination. The six subjects are shown regardless of their current content. Daily sets contain 10 unique IDs; repeat across dates possible. Correct-option explanations show the actual distractor text when available. Numerical problems show formula, worked solution and short take. Completion is based on loaded records, not the planned total. Difficulty tags remain provisional.

DATA / BACKUP
The combined data/questions.json retains stable IDs, full metadata, calculation details, and review flags. data/taxonomy.json and data/visual_manifest.json provide catalogues. questions.js initializes the offline runtime, followed by 23 local JavaScript question chunks in data/runtime/. The files are referenced directly from index.html; no fetch of local JSON or development server is required. tools/build-bank.cjs regenerates the bootstrap, chunks, index script references and cache manifest after validation (development only, requires Node.js). Original question bank files are separate deliverables. production/ contains the latest master register and source/QA files for each included batch. Never change existing IDs or promote drafts without review. The runtime and raw bank are both included intentionally; the uncompressed folder is large. No database server is required for local review. Loading at 50k scale requires more engineering and testing.

PRIVACY
The existing v0.5 test storage key is unchanged. Export progress from the previous site before replacing the extracted folder; import that backup in Settings if necessary. A ZIP replacement alone does not update a previously extracted folder or a hosted deployment. Storage migration has not been verified end-to-end. No live Firebase, advertising, or cloud sync. Use Settings > Export progress to preserve your work. Browser/private mode and file origin may affect local storage. Real device, file:// navigation, PWA install/cache, cross-device sync, and real restart persistence not verified here.

QA
See INTEGRATION-QA.md and browser-test-log.txt. REFERENCE-AND-QA.md is the historical v0.4 design/provenance record. Browser test used actual scripts/styles with image bytes inlined and simulated local storage because the environment blocked direct file navigation. This validates tested UI/data paths, not every device or full academic correctness.
