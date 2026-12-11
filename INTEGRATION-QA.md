# NEETScore V1.0 — functional review integration QA

## Scope

The user requested functional integration before academic audit. The baseline is the exact approved MedSpore-derived NEETScore V0.5.1 archive, not a fresh UI redesign. All 15 original batch JSON banks (Batch 08 from its source ZIP) and 30 original demo records were read from the supplied project files. No academic question was rewritten or removed. Original MedSpore identity/database configuration was not reused.

## Bank integrity

- Production records: 50,000; retained demo records: 30; total loaded: 50,030.
- Distinct chapter IDs: 82; micro-topic IDs: 1,985.
- Base record digest (SHA-256, original pack order): `e7677c9b0ebe6899a06429507f31c98fd3575294c17376a4c3b8a433453ce4c9`.
- Original record count and stable IDs match the six subject targets; 50,030 IDs unique. Original full records are preserved inside chunk JS arrays and can be exported with tools/export-bank.py.
- 205 immutable question parts; up to 250 records each; largest part 948,727 bytes; 32 preallocated additive slots.
- 2,803 visual production questions; 2,618 distinct referenced SVG files; all visual references present; image XML parsed and prohibited script/event elements checked.
- 14 original UI CSS/icon/art files are byte-for-byte equal to the approved V0.5.1 ZIP. App changes are data loading, flexible image compatibility, count labels, progress safeguards, full mock, and the disabled auth placeholder. Added supporting static pages do not replace the existing layout.

## Automated checks

Python verifier: exact base record digest, pack file SHA-256, unique IDs, question/answer index and four distinct options, full wrong-option mapping, subject and visual references. Node loader smoke test: all 50,030 records committed, zero warnings.

### Embedded Chromium functional checks

Direct file:// and localhost/HTTP browser navigation were blocked by administrator policy in this execution environment. Actual bundled JS, CSS and image files were loaded through a Playwright read bridge in an embedded Chromium page. Browser localStorage was emulated for functional interactions. This is not a native Windows or live hosting test.

```
Embedded Chromium boot in 6.8 s (test harness, not normal load time)
PASS 50,030 runtime records
PASS 50,000 production records
PASS No loader warnings
PASS Unique IDs
PASS 2,803 visual production records
PASS BIO11 count
PASS BIO12 count
PASS PHY11 count
PASS PHY12 count
PASS CHM11 count
PASS CHM12 count
PASS Home fits 320px
PASS Home fits 390px
PASS Home fits 834px
PASS Home fits 1440px
PASS Six compact subject cards
PASS Biology 12 chapters
PASS Chapter to micro-topic navigation
PASS Micro-topic practice
PASS Question reachable NEET-BIO11-003430
PASS Four options NEET-BIO11-003430
PASS Question reachable NEET-BIO11-006855
PASS Four options NEET-BIO11-006855
PASS Question reachable NEET-BIO11-010280
PASS Four options NEET-BIO11-010280
PASS Question reachable NEET-BIO11-013705
PASS Four options NEET-BIO11-013705
PASS Question reachable NEET-BIO12-003755
PASS Four options NEET-BIO12-003755
PASS Question reachable NEET-BIO12-007505
PASS Four options NEET-BIO12-007505
PASS Question reachable NEET-BIO12-011305
PASS Four options NEET-BIO12-011305
PASS Question reachable NEET-PHY11-003130
PASS Four options NEET-PHY11-003130
PASS Question reachable NEET-PHY11-006255
PASS Four options NEET-PHY11-006255
PASS Question reachable NEET-PHY12-003130
PASS Four options NEET-PHY12-003130
PASS Question reachable NEET-PHY12-006255
PASS Four options NEET-PHY12-006255
PASS Question reachable NEET-CHM11-003005
PASS Four options NEET-CHM11-003005
PASS Question reachable NEET-CHM11-006005
PASS Four options NEET-CHM11-006005
PASS Question reachable NEET-CHM12-003255
PASS Four options NEET-CHM12-003255
PASS Question reachable NEET-CHM12-006505
PASS Four options NEET-CHM12-006505
PASS Question reachable NEET-BIO11-000006
PASS Biology full distractor text
PASS Biology takeaway
PASS Correct +4 scoring
PASS Question reachable NEET-PHY11-000706
PASS Actual diagram renders
PASS PHY11 explanation
PASS PHY11 scoring
PASS Question reachable NEET-PHY12-000056
PASS Actual diagram renders
PASS PHY12 explanation
PASS PHY12 scoring
PASS Question reachable NEET-CHM11-000882
PASS Actual diagram renders
PASS CHM11 explanation
PASS CHM11 scoring
PASS Question reachable NEET-CHM12-000226
PASS Actual diagram renders
PASS CHM12 explanation
PASS CHM12 scoring
PASS Question reachable NEET-PHY12-003131
PASS Numerical formula & solution
PASS Incorrect -1 scoring
PASS Expandable custom tree
PASS Visual filter count
PASS Custom fits 390px
PASS Custom fits 834px
PASS Custom fits 1440px
PASS Daily 10 questions
PASS Four date tabs
PASS Daily response restored
PASS Full mock configuration
PASS Timed full mock
PASS 90/45/45 blueprint
PASS Session resume
PASS Full mock result
PASS Chapter-wise insight
PASS Sign-in placeholder
PASS Pack status
PASS Search pagination
PASS Dark theme
PASS Flashcards
PASS Progress backup exports
PASS No uncaught JS errors: []
```

### Future pack add/rollback checks

Test fixtures were installed in a separate copy only. No fixture was included in the final bank.

```
PASS additive ZIP generated; pasted into test copy; original 50,030 unchanged; 1 fixture accepted; total 50,031. No core files overwritten.
PASS pack builder rejected existing question ID.
PASS missing extension data: entire extension rejected with warning; base 50,030 still available.
PASS duplicate extension ID: base unaffected; extension rejected with diagnostic.
PASS synthetic QA fixtures excluded from deliverable.
```

### SEO/configuration checks

- Actual MedSpore public publisher ID and exact ads.txt bytes were verified against the original reference archive. Standard Google script supplied but disabled. No live sign-in/AdSense/Google Search Console or consent integration tested.
- 14 HTML pages checked for local script/link targets; all draft pages default noindex. Empty sitemap is a deliberate pre-domain template. An isolated configuration test generated 12 valid absolute static URL entries using a test-only origin; the test domain is not present in the shipped files. The app remains noindex pending academic review.
- Cloudflare headers and PWA shell/cache code included; real hosting/PWA install and offline cache lifecycle not verified.

## Remaining work

Academic review, true semantic duplicate detection, rank-booster and visual quota, latest syllabus alignment, rights/permissions, and approval of each question remain outstanding. Counts alone do not prove academic quality. Current 2,803 visual MCQs out of 10,000 target; Biology images not bundled. Native Windows extraction/local navigation, persistence across actual restarts/origins, low-RAM mobile startup performance, and live Google integration must be checked by the owner. The app currently loads all records at startup; split parts make updates manageable, not guaranteed fast on every device. Keep the original website and progress backup before replacement.
