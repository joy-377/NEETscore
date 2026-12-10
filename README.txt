NEETScore — Functional demo v0.3
================================
Extract the entire ZIP into a single folder and open index.html in Chrome,
Edge or Firefox. No install, server or internet connection is required.
For hosting, upload all files together (index.html, styles.css, questions.js,
app.js). Keep the file names and folder relationship unchanged.

30 original demo MCQs: five per each of six class-specific subjects.
Desktop top navigation; tablet reflows to two rows; mobile bottom navigation.
Home / Daily / Custom / Test / Insight and a slide-out menu.
Practice with feedback, timed tests, question palette, flags, bookmarking,
local reporting, mistake notebook, revision, session history and analytics.
Data is stored locally in the current browser; no account/backend or sync.
Private browsing or browser settings may prevent persistent local storage.
Daily uses a deterministic date-based selection from the tiny demo pool;
with restrictions, fewer than 10 can match. Repeats across dates are expected.
A mini mock uses 30 questions; the full 180-question NEET mock is not included.

Content: questions.js defines the six subjects and demo question records.
A production data pack should preserve immutable question IDs and fields:
subject, chapter, topic, micro, difficulty, text, options (4), answer (0-3),
explanation, visual (optional), status. The current demo derives visible
chapter/topic lists from loaded questions. The full official taxonomy,
figure metadata, expert review pipeline and production importer are not yet
included. The visual renderer supports three original diagrams. For Biology,
no NCERT figures are redistributed; use only rights-cleared figures later.
Demo questions are not independently expert-certified. Class 11/12 Chemistry
quotas (6000/6500) are provisional UI values; total Chemistry remains 12500.
The MedScore reference URL was unavailable in this environment, so the visual
system is based on the user's described navigation and compact card layout,
not a verified exact clone. No MedScore assets or source code were copied.
