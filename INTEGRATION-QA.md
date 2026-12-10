# NEETScore v0.5 integration review

## Input and counts
- Base: NEETScore_MedSpore_Reference_v0.4.zip, extracted to separate directory; original unchanged.
- BIO11 B01/B02/B03: 3,425 each = 10,275. PHY11 B08: 3,125. Total production drafts 13,400 + 30 demo = 13,430 unique records.
- Subject counts including demos: BIO11 10,280; PHY11 3,130; BIO12, PHY12, CHM11, CHM12 five each.
- PHY11 new IDs 000006 through 003130; B04 BIO11 010281 through 013705 remains reserved. No renumbering.
- 349 new original diagrams, plus three demo graphic tokens. NCERT academic-image permission unresolved.

## Implementation
Reused original MedSpore-derived CSS and artwork. Added hierarchical subtopic level, pre-indexed question paths, bounded practice sessions, paginated search/visual library, full wrong-option explanations, numerical formula/steps/short take, mixed Daily selection, isolated storage key, source registers and updated validator.

## Verified
See browser-test-log.txt for actual browser checks. Structural bank validator checks unique IDs, valid options/answers, asset existence, metadata and distractor mappings. Tested runtime count, responsive widths, Biology/Physics practice and score, SVG decoding, Custom visual filter, Daily switching, timed Mini Mock result, chapter Insight, search pagination, theme and bookmark storage interface. No uncaught JS errors in tested flows.

## Not verified / limitations
Direct file:// navigation blocked in execution environment. Harness uses actual scripts and styles with bundled images inlined and simulated storage. True browser restart persistence, PWA lifecycle, production hosting, all device/browser combinations, actual Windows ZIP opening, and backup migration remain unverified. Not load-tested at 50k or under large attempt histories. Mini Mock is not full NEET. All production data are review candidates. Earlier Biology batches contain structured practice variants and flagged near-duplicates; B08 has 3,089 parameterised numerical items and 36 authored conceptual checks (448 families), not 3,125 independently authored concepts. Recalculation checks use the same formula expressions; do not substitute for independent subject-expert review. Difficulty calibration, improved distractors (350 fallback entries), question-level source verification and syllabus 2027 verification are pending. Some physics micro-topics do not cover all difficulty levels. No approved Biology images; no publication clearance.
