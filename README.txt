NEETScore - MedSpore Reference Demo v0.4
======================================

QUICK START (Windows / Mac)
1. Extract the entire ZIP into a new folder; do not open index.html from inside the compressed archive.
2. Open NEETScore/index.html in current Chrome, Edge or Firefox.
3. The site and 30 sample MCQs are local. No server, npm install or internet is needed for the basic demo.
4. Keep the files and folders together. For a hosted preview, serve this folder from a static HTTP(S) server. PWA install/offline caching is available only in compatible hosted contexts, not file://. Do not overwrite a production MedSpore deployment.

WHAT IS INCLUDED
- Reference-derived MedSpore V2.6 home hero artwork, original theme CSS, SVG icon vocabulary, navy/cyan responsive navigation, Daily Learning action strip, study picks, and compact horizontal NEET cards.
- Six independent class-specific subjects. 30 original demo MCQs carried forward from v0.3: 5 each. 3 academic graphics, all original Physics/Chemistry artwork. NEET Biology academic NCERT images are not included; decorative UI art is not an academic NCERT question diagram.
- Daily Dose inline question player, IST date keys, today + previous three days, ten unique questions per set (reused across dates due to demo size), frozen sets, per-date resume, and preferences prioritized when new sets are generated.
- Nested Custom tree: subject > chapter > topic > micro-topic; parent selection, partial selection, expand/collapse, difficulty/format/attempt filters, high-yield proxy (hard/rank), question count, ordering, timing, custom marking.
- Exam Centre: 30-question Mini Mock, 15-question Short Mock, six subject tests, chapter test, timed Custom, result and review; original NEET scoring +4/-1, no points for unanswered. Full NEET 180-question mocks and verified PYQ are not populated.
- Practice player: four options, explanation, flag, bookmark, palette, question notes, share text, related chapter practice, report (local), resume, timer deadline, test review.
- Insights: solved/accuracy/speed/goal metrics, seven-day activity, 28-day consistency, weak topics, subject/chapter/topic/micro-topic accuracy and completion, session history. Accuracy uses all answered attempts. Completion uses unique attempted IDs / loaded questions. Daily attempts excluded from the speed metric. No data displays as an em dash for accuracy.
- Local profile, avatar upload, target year, daily goal, theme, optional sound, in-app reminder preference, notes, flashcards, saved questions, mistake vault, revision, search, data export/import, help, notification and study-tip pages.

DATA AND FUTURE CONTENT
- data/questions.json: independent records with explicit stable IDs. This is the source of truth for the sample bank.
- questions.js: generated local-browser script. It exists so direct file opening does not require fetch or module CORS.
- To add an approved question, append a record to the JSON with a new stable ID, subject, chapter, topic, micro, difficulty, text, four options, zero-based answer, explanation, optional visual token, and status. Never renumber published IDs. Run `node tools/build-bank.cjs` (Node installed only for development); the script validates and regenerates questions.js.
- Topics/chapter selections derive from actual loaded content. Empty/full syllabus taxonomy and all 50,000 questions have not been created. Future 50k-scale loading needs pagination/lazy loading, catalog indices, durable database and validation; this demo is not a stress-tested production backend.
- The 50,000 planned target and Chemistry class split are provisional (6,000/6,500). They are not a count of available questions or an official exam quota.

PRIVACY / DEPLOYMENT
The MedSpore source used Firebase and inherited live-site details. This demo intentionally uses an independent localStorage key, with no inherited Firebase project, ads, analytics, live credentials or cloud writes. Google/email sign-in, cross-device sync, cloud moderation, background notifications, official PYQ content, production SEO/share routes and complete article bank are not connected. Local data can be exported via Settings. Browser storage can be cleared by browser settings or private browsing. Keep backups. Local report entries are not sent to an administrator. User-selected photo stays local. Do not distribute the old MedSpore archive as this NEET app.

QA
See REFERENCE-AND-QA.md for exact provenance, tested flows and unverified areas. The browser harness rendered the actual scripts/styles with assets inlined because direct browser navigation is restricted in the execution environment. Real file:// opening, service worker lifecycle, physical mobile, live hosting and browser restart persistence were not verified. Please test the ZIP on your own devices before production deployment.
