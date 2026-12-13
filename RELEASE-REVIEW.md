CURRENT BUILD STATUS: see INTEGRATED-HINDI-STATUS.txt and production/HINDI-INTEGRATION-REPORT.json. The previous release notes below are historical.

# NeetSakha - December review release

## Implemented in this build
- PWA install buttons in the homepage hero and fourth Study Picks tile; the install action hides after installation is detected. Manual instructions on browsers without the prompt event.
- Shared globe directly switches English/Hindi; first-choice dialog remains for new visitors. Developer-only language banner removed. Expanded Hindi UI vocabulary, not complete localization.
- Class 12 subject symbols use DNA, electrical waveform and molecular structure; test subject cards reuse the corresponding home art. Distinct subject and mock test color treatments.
- Custom Practice: six visible subjects, default 20 questions and All attempts, four selectable difficulty settings, expandable marking/attempt/count/mode sections, 10/20/25/50 and custom count, show-explanations toggle. Existing selection weighting prioritizes unanswered questions when All is chosen. Daily Dose pool retained.
- Flashcards: filter by subject, chapter and topic, choose deck size, reveal with different color and text, next/previous and personal cards. Article and PYQ sections are placeholders for future content.
- Notification controls use the browser permission mechanism and local device notifications with a daily deduplication key while the site is open. Separate optional Web Push Worker scaffold for scheduled background delivery. No live notification backend is configured.
- Full 52,409 English static MCQ records and 30 legacy runtime demo records retained. English question content/answer keys, runtime pack bytes and static registry compared against previous ZIP.
- 15 bounded JSON files (including a separate demo file), 14,999,846 bytes maximum, plus manifest. Runtime continues using existing modular JS packs; no data/questions.json.
- One XML candidate sitemap of 4,277 existing URLs: 4,194 English practice pages (1,985 sets + 2,209 hubs), six subject overviews, seven root pages, 70 Hindi sets. Canonical URLs and reciprocal hreflang only for real locale pairs. Original English paths remain unchanged. Subject overview counts updated from bank. Default origin is assumed, not live verified.
- 2,484 Hindi draft MCQs: 15 Biology and 2,469 Physics, including 2,444 newly added exact-template numerical translations, preserving calculations, units, answer index and option order. Each complete set is a real independently addressable static Hindi HTML page. Other questions remain English; full Hindi translation is not complete.
- Controlled Cloudflare dist build excludes legacy monolith, checks 15,000,000 byte cap and 20,000 file limit, and omits private audit/tools/source directories. It does not change the GitHub repository.

## Verified / unverified
- Structural QA: see production/NEXT-STRUCTURAL-QA.json. See the updated structural report for the exact count of relative local references checked, zero missing. Source bank and static content unchanged.
- Prior December baseline embedded Chromium QA: see production/NEXT-BROWSER-QA.txt. 57 passing checks using the actual homepage/static pages, lightweight daily pool, and six-subject sample runtime for application interactions. Separate Node loader smoke test verified 52,439 loaded records, including 30 demo records. Actual hosted HTTP navigation blocked by environment. Installation event was simulated; real install prompt, cross-page browser navigation, Firebase live authentication, remote notification delivery and real site speed require hosted testing.
- Academic audit not complete; previous approved count was zero. Review-mode noindex is intentional until publication approval. The generated sitemap is complete but should not be submitted yet. Noindex and an advertised sitemap are deliberately not combined in review mode.
- AdSense publisher line retained; advertising remains disabled pending site approval, consent and verification. No claim of indexing, search ranking or AdSense approval. Confirm production origin and contact details.
- Background push server is optional scaffold only, needs secrets, database, hosting, rate limiting and live security/functional tests. Browser and operating system permissions can affect delivery.
- No repository modifications, deployment, or background work has been performed.

Older README/QA files included in the baseline describe earlier versions; this file, START-HERE.txt and the NEXT-* reports supersede them for this build.
