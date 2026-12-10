# Reference audit & adaptation notes

Reference: user-supplied `Medspore_withoutimages.zip` (MedSpore RC1, 2026-12-06). Archive inspection: 5,790 entries, approximately 161.9 MB uncompressed. Reference is not modified. The reference's README reports 19 MBBS subjects, 37,989 approved-bank records, 440 fixed mock packs, 365 daily sets and 200 existing articles; those are claims from its README, not an independent academic or licensing audit. Decorative hero images remain in `assets/ui-art` despite the archive name.

## Source-to-demo mapping

| Reference | Adaptation |
| --- | --- |
| `css/premium.css`, `css/base.css`, light/dark themes | Copied original styling files, changed theme import paths to relative paths, added NEET adapter in `css/neet.css`. |
| `assets/ui-art/medical-study.webp` and `medical-study-small.webp` | Reused the exact source hero artwork and responsive image sizes. |
| `js/core/icons.js` | Reused reference SVG icons in a classic script wrapper for file:// compatibility. |
| `js/components/home-hero.js`, `js/features/home.js`, `js/components/study-metrics.js` | Adapted hero, motivational greeting, study metrics, Daily Learning strip, Study Picks, Toolkit; new compact horizontal subject illustrations and labels. |
| `js/components/layout.js` | Adapted reference navy header and slide-out menu; user requested Home/Daily/Custom/Test/Insight at top on wide displays rather than the source desktop dropdown groups. Tablet uses compact top nav; phone uses bottom nav. |
| `js/features/qbank.js` | Rebuilt nested checkbox selection and configuration from the source layout, with NEET subject/chapter/topic/micro-topic hierarchy and count. |
| `js/features/practice.js`, `js/features/tests.js` | Adapted inline Daily Dose with four date tabs per user instruction; new NEET scoring, independent daily sessions, exam configuration, local practice player and reviews. |
| `js/features/profile.js`, `js/features/library.js` | Adapted identity, progress cards, settings, insights, saved library, mistake vault, notes, flashcards, history. Local-only guest profile. |
| Original data bank | Not copied. Kept v0.3's 30 original demo MCQs and fixed explicit IDs, 5 per class-specific subject. |

## Source findings / blockers

- The reference is a full static release candidate with root-relative URLs, ES module imports, lazy-loaded data packs, service worker and live Firebase configuration. Copying the entire original into a file:// NEET demo would import unrelated MBBS material and risks mixing live services. The demo uses the reference UI assets and design components, not a verbatim port of every source module.
- Source README/QA report itself says actual browser interaction, Firebase, mobile PWA, Cloudflare and AdSense/GSC verification were blocked or outstanding in that release. This is not proof that the live MedSpore site is broken.
- The old academic image data and medical articles, ads metadata, verification files and live Firebase config were not copied. Hero art is from the provided reference; new biology/physics/chemistry decorative subject SVGs are original. NCERT academic image permission is still outstanding.
- This is an adapted local demo, not exact feature parity: no real sign-in/cloud sync, no background notification, official past-paper catalog, social story export, fixed full-bank mock packs, complete SEO routing or full article corpus. Notes, saved library and flashcards are local implementations. Current tests are demo-sized. High-yield filtering uses hard/rank difficulty as an explicit placeholder heuristic.
- The complete syllabus tree and future question allocation have not been independently audited; only chapters represented in the 30 demo records appear. Adding approved records automatically expands the tree. No biological academic figures are bundled. Performance at 50,000 questions was not tested.

## Checks actually performed

- Node syntax checks for all JavaScript and generated bank. JSON validation, unique IDs, 4 distinct options, valid answer indices, 6 subjects with 5 questions each and planned quota total 50,000.
- Rendered the app with Chromium headless using inlined copies of the actual local CSS/scripts/artwork because direct file:// navigation returned ERR_BLOCKED_BY_ADMINISTRATOR. In-memory storage shim provided in the origin-less harness. This proves interface behavior in the harness, not the installed file:// workflow or native persistence across browser restart.
- Home screenshots at 1440, 834, 390 and 320 px widths; no document horizontal overflow at those widths. Custom 390 px also had no horizontal overflow. Reviewed Home and Custom visually.
- Tested Custom expand, select all, matching count, practice generation, answer selection, check answer feedback, bookmarking, result submission; Insight subject and chapter drill-down; four-day Daily tabs, 10-question palette, save and resume a prior date; Mini Mock 30-question palette, timer and submission; profile edit changes Home greeting; theme switch; no JS page errors in completed test harness.
- A direct local-file browser run was blocked by the execution environment. Physical phone/tablet, real browser restart persistence, PWA install/offline behavior, cloud services and production hosting remain unverified. This is not a production sign-off.
