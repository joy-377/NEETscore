NEETScore - MedSpore Reference v0.5 | Integrated review build
=========================================================
QUICK START (Windows / Mac)
1. Extract this entire ZIP into a NEW folder. Do not open index.html inside the ZIP.
2. Open NEETScore/index.html in current Chrome or Edge.
3. All data and question graphics are bundled; no npm install or internet is intended for normal local use. Keep the full folder intact. For hosting, serve the folder using static HTTP(S).
4. This is a review/testing copy, NOT an academically approved public release. Keep your earlier v0.4 archive as backup.

CONTENT
13,430 loaded records: 13,400 production review drafts (Biology XI B01, B02, B03; Physics XI B08) and 30 original demo records. Four remaining class-specific subjects have five demo questions each. Biology B04 remains reserved. 349 original new physics SVGs and three original demo graphics. No NCERT academic images included. No official past NEET paper packs.

WORKFLOW
Same MedSpore-derived Home, hero image, navigation, compact subject cards, Daily, Custom, Test, Insight, Settings and profile design. New five-level subject/chapter/topic/subtopic/micro-topic navigation. Search and image library page up to 60 records at once; Browse practice up to 50, Custom up to 200. Timed mixed Mini Mock 30 and Short Mock 15, not the full 180-question NEET examination. The six subjects are shown regardless of their current content. Daily sets contain 10 unique IDs; repeat across dates possible. Correct-option explanations show the actual distractor text when available. Numerical problems show formula, worked solution and short take. Completion is based on loaded records, not the planned total. Difficulty tags remain provisional.

DATA / BACKUP
The combined data/questions.json retains stable IDs, full metadata, calculation details, and review flags. data/taxonomy.json and data/visual_manifest.json provide catalogues. questions.js is the bundled browser runtime bank. tools/build-bank.cjs regenerates questions.js after validation (development only, requires Node.js). Original question bank files are separate deliverables. production/ contains the latest master register and source/QA files for each included batch. Never change existing IDs or promote drafts without review. The runtime and raw bank are both included intentionally; the uncompressed folder is large. No database server is required for local review. Loading at 50k scale requires more engineering and testing.

PRIVACY
Progress is stored locally with a NEW v0.5 test storage key. Earlier v0.4 is not overwritten; export backup from the old version and try importing via Settings if needed. This migration has not been verified end-to-end. No live Firebase, advertising, or cloud sync. Use Settings > Export progress to preserve your work. Browser/private mode and file origin may affect local storage. Real device, file:// navigation, PWA install/cache, cross-device sync, and real restart persistence not verified here.

QA
See INTEGRATION-QA.md and browser-test-log.txt. REFERENCE-AND-QA.md is the historical v0.4 design/provenance record. Browser test used actual scripts/styles with image bytes inlined and simulated local storage because the environment blocked direct file navigation. This validates tested UI/data paths, not every device or full academic correctness.
