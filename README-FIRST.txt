NEETScore V1.0 — COMPLETE 50,000-MCQ REVIEW EDITION
===================================================
This is the complete website for functional testing BEFORE academic approval.
50,000 production draft questions + 30 retained demos = 50,030 loaded records.
All fifteen production batches are included. No academic question was rewritten in integration.

প্রথমে কী করবে
--------------
১. পুরোনো Website-এ progress থাকলে Settings > Export progress দিয়ে JSON backup রাখো।
২. নতুন ZIP-এ Right-click > Extract All করো। ZIP-এর ভিতর থেকে index.html খুলো না।
৩. Extract করা NEETScore ফোল্ডারের index.html অথবা Open-NEETScore.cmd চালাও। Chrome/Edge ব্যবহার করো।
৪. Home-এ 50,030 loaded MCQs / 50,000 production drafts দেখবে। প্রথম load-এ ২০৫টি data part পড়া হয়।
৫. পুরোনো folder-এর সঙ্গে বদলানোর আগে সেটি backup হিসাবে rename করে রাখো। নতুন folder-টি আগের একই path-এ রাখতে পারো।
৬. যদি local file loading browser-এ blocked হয় এবং Python 3 থাকে, Start-Local-Server.cmd চালাও। Browser-এ http://127.0.0.1:8765/ খুলবে। Server window বন্ধ করলে server বন্ধ হবে।
৭. Browser storage origin বদলালে পুরোনো progress স্বয়ংক্রিয়ভাবে নাও আসতে পারে; Settings > Import backup ব্যবহার করো।

FUTURE QUESTIONS — COPY / PASTE ONLY
-----------------------------------
1. Send the current full bank register or current installed website to the question-pack creator. State which of the 32 update slots are already occupied (Content Manager).
2. A new additive update ZIP will contain ONLY new data/packs/X... files, one previously unused data/extensions/slot-NNN.js and any new assets/questions images. It will have the same relative paths as this website.
3. Close the website tabs. Extract the update ZIP. Copy its CONTENTS into this existing NEETScore folder, not an extra nested NEETScore folder. Merge folders; replace only the specified EMPTY slot file. Do NOT replace any occupied slot or old question pack.
4. Reopen/refresh the app. Sidebar > Content Manager lists the new pack and increased totals. It also lists rejected/missing update packs.
5. Backup before applying. Never edit app.js, CSS, questions.js or base catalogs for an addition. Do not rename existing question IDs. If a pack is missing/corrupt, the base remains usable. Restore the complete pack or revert its slot to the original empty file.
6. The 32 slots are preinstalled. One update pack may hold thousands of questions and multiple 250-question files. Each slot takes one class-specific subject pack. When all slots are occupied, ask for a slot expansion, not a replacement of existing packs.
See UPDATE-PACKS.md for details, rollback and the optional pack creator utility.

WHAT IS INCLUDED
----------------
index.html: existing MedSpore-derived application shell. app.js: existing learning engine with loader compatibility and full practice mock.
styles.css, css/, medspore-icons.js, assets/ui-art/: approved previous design and imagery.
data/catalogs/: seven base manifests (six subject catalogs and demos).
data/packs/: 15 production packs plus original demos. Each part-NNN.js contains up to 250 original question records, including their original source/taxonomy/review metadata. pack-info.json contains counts, metadata, taxonomy and checksums.
data/extensions/: 32 reserved update slots. data/bank-loader.js validates, loads and commits pack records independently.
assets/questions/: all 2,618 distinct referenced SVG assets (2,803 production visual MCQs; 3 additional built-in demo illustrations). Future authorized PNG/JPEG/WebP and SVG assets are supported.
production/: per-batch validation reports, available source registers, master production register, master bank audit and structural integration manifest.
config/: AdSense reference, deployment configuration and placeholder authentication configuration.
about.html, privacy-policy.html, terms.html, editorial-policy.html, contact.html, study.html, subjects/: static supporting pages, not 50,000 static question pages. All default to noindex for private review.
ads.txt, robots.txt, sitemap.xml, manifest.webmanifest, sw.js, _headers: deployment foundation. See DEPLOYMENT.md. sitemap.xml has no live URLs yet because the NEETScore domain is not specified.
tools/: optional Python scripts for verification, exporting source JSON, generating additive update ZIPs, SEO setup and local server. No Python or Node installation is required to open index.html in a browser that permits local scripts.
qa-screenshots/, browser-test-log.txt, INTEGRATION-QA.md: evidence from integration testing.

IMPORTANT LIMITATIONS
---------------------
All 50,000 production records remain review drafts. Academic factual review, difficulty rebalancing, semantic duplication, latest-year syllabus verification and NCERT Biology image rights remain pending. Test scores in this build are for functionality testing only. Real PYQs are not included.
Guest mode is functional. Google Sign-in is visibly disabled until a separate NEETScore auth project is configured. No MedSpore account database, Firebase identity configuration, site-verification token or private credentials were copied.
The exact MedSpore publisher ID / ads.txt entry is retained as requested. No live ad script executes by default. Site approval and consent setup are required before enabling advertising. No final domain or publisher contact was supplied; configure them before public launch.
The browser sandbox prevented direct file:// and localhost navigation. Actual bundled code and images passed embedded Chromium functional tests using simulated resource reads/storage. Native Windows local opening, browser restart persistence, real-device performance, hosting/PWA behavior and live Google services still require owner testing. Initial loading of the full bank can be slower on older/low-memory devices.

Revision candidate: read REVIEW-START.md before using or deploying. Old documentation describes baseline.
