# NEETScore V0.5.1 — replacement package QA

## Inputs and counts
- Base: exact previously delivered NEETScore_Integrated_v0.5_13430_MCQs.zip. Original archive left unchanged.
- Seven production draft batches: B01/B02/B03 (3,425 each); B08/B09 (3,125 each); B12/B13 (3,000 each). Total 22,525 production records plus all 30 original demo records = 22,555 runtime records.
- Existing 13,430 records are identical in the raw bank to the prior archive. The new 9,125 records are copied from the three stored source JSON banks without rewriting stems, IDs, options, answers or explanations.
- Counts with demos: BIO11 10,280; PHY11 6,255; CHM11 6,005; BIO12, PHY12, CHM12 five each. Unique IDs: 22,555.
- All 952 production SVG visual assets included; three original demo graphic tokens preserved. No NCERT academic images included.

## Minimal implementation changes
- The original CSS, UI artwork, icons, and layout are unchanged byte-for-byte (14 design files verified). Navigation, scoring, Daily, Custom, Test, Insight and existing profile/settings code are retained; progress storage keys unchanged.
- Changes limited to bank content, visual references, data validation, count labels, a diagnostic if the complete bank cannot load, and offline runtime/cache compatibility. The runtime now loads 23 local JS chunks instead of one large script. No fetch of local JSON, server or package installation is needed for intended local use.
- All prior source/QA records are retained; new batch registers, visual manifest and master production register are bundled.

## Verification
- Validated all 22,555 question IDs, options/answer indices, wrong-option mappings and visual file references. All 952 SVG asset hashes verified against the assembled manifest.
- Executed actual HTML runtime script sequence using Node VM; compared every runtime record's ID, subject, stem, options, answer, explanation, formula, worked solution, short take and distractor explanations against the raw bank. All matched.
- Chromium test harness rendered the actual HTML, CSS and JavaScript with local image bytes inlined and simulated storage because file:// and localhost navigation were blocked by the environment. See browser-test-log.txt for actual results. Tested loaded counts, new Chemistry and Physics IDs, graphs and molecular diagrams, scoring, Daily dates, Custom visual filter, timed Mini Mock, Insight, search, theme, bookmark storage and mobile/tablet/desktop layouts. No uncaught JS errors in tested flows.
- Archive contents are verified after packaging (ZIP CRC and data/file checks).

## Limitations
- The exact cause of the user's earlier ZIP malfunction is unknown. True Windows file:// opening, browser restart persistence, PWA upgrade lifecycle and real-device/browser combinations remain unverified. Use Extract All, then open NEETScore/index.html; do not open index.html from inside the compressed archive.
- This is a testing/review edition, not an independently expert-reviewed academic release. Prior draft warnings remain applicable: structured practice variants, near-duplicates, difficulty calibration and individual source/syllabus verification are pending. B04 and all Class XII production batches are not included because they have not been generated yet. Existing Mini Mock length and other features are unchanged. No NCERT image rights secured.
