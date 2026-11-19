# Pipeline run 1 (started 2026-11-19): everything in SOURCES\To extract

John's canvas workflow, run from Phase 1 on all sources (including what was wrongly filed under `Reference` and the books added on 2026-11-19). One phase step per thread. Tick each step when done.

Book rule (John, 2026-11-19): published study textbooks (Cengel and Boles, Holman and the like) give lesson material and the topic structure only, no cards. Board review books (Capote, Mandawe and the like) give lesson material (mostly summarized equations) and questions.

## Phase 1: identification (done 2026-11-19, no Gemini, no Claude reading; kinds and routes below are GUESSES from names and sample pages, confirmed or corrected in Phase 2)
Program: `QBank App\tools\phase1_inventory.py` (corrections in `QBank App\phase1-overrides.json`, kept for every later run). Output: `SOURCES\To extract\_READ\PHASE1.md` (summary and one row per source), `phase1.json`, and free chapter lists in `_READ\toc\` (24 books and handouts with their own bookmarks).

What is waiting (218 units; a photo folder counts as one unit):

| Group | Units | Pages | Gemini calls | Next |
|---|---|---|---|---|
| Textbooks (Cengel and Boles x2, Cengel intro, Holman, Venkateshan, Schobeiri, Qiu, Kohler, Arora, Theraja, Faires, Sta. Maria) | 13 | 13,543 | 0 | chapter lists (free) -> topic map; pages read only when a pack needs them |
| Board review, text (MD Elements decks, MD Foundation 1, PIPE ALCO Book, ALCO and AERC text handouts, Bluebook, MD Exam 1, Machine Design Reviewer...) | about 30 | about 3,700 | 0 | reading program, then extractor batches; equations to the writer |
| Board review and handouts, scans or picture-only (AERC handouts and problem sets, LABRA PIPE and Industrial Plant, Capote and Mandawe Math and Industrial Plant, PIPE Reviewer day lessons, ME Laws, formula summaries, old .ppt once converted) | 61 | 1,414 | 78 | Gemini map-only, then the same as above |
| Photo sets (Refreshers 7-12, Weekly Exams 2-10, MDSP screenshots, REFRI Module 22.1 and solutions) | 21 | 1,318 | 0 | reading program (free), then extractor batches |
| Calculator techniques (29 files, several authors) | 29 | 1,677 | 63 | parked: one calculator-techniques pack later, low priority |
| Prime's Pocket Reference (scan) | 1 | 712 | 36 | parked: formula sheets only, low priority |
| Machine Design 1 lesson PDFs and textbook chapters (from the vault) | 14 | 619 | 0 | already used for the MD1 packs; no new job |
| Old .ppt decks (MD Elements 06, 08, Hard Terms 1-3; counted in the scans row) | 5 | ? | | convert to PDF with PowerPoint (installed) first; Gemini only if the slides are pictures |
| Duplicates inside To extract, copies already in DONE, project records, own June solution files, 5 videos | 35 | | 0 | skip; duplicates and copies move to `_Archive` in Phase 2 |

## Token plan (why this costs little)
1. Free programs do every step they can: listing, page counts, duplicate check against DONE (Phase 1), chapter lists from bookmarks, reading text PDFs and photos (`intake.py`, which also drops questions already in the bank), converting old .ppt with PowerPoint.
2. Gemini (free key, within the limits) reads only what the programs cannot: scans and picture-only slides. Map-only first (page kinds, chapters, topics): 78 calls for the 61 sources that matter, well inside one day's 200-call safety cap. Small scans in one folder are sent together.
3. The main session runs those programs itself (a command and a short summary); no helper is started just to run a program.
4. Claude reads text, not pages: helpers start from the reading program's or Gemini's text and open a page picture only to check an item or a figure.
5. Textbooks are never read whole. The mapper reads only the chapter lists (`_READ\toc`, about 90 KB in all). A writer opens only the page ranges of the lesson it is writing.
6. Batches are folders: one extractor per folder of small files (for example the 11 PIPE AERC handouts), with counts per file and the same check on every item (John's precision rule).
7. Cards already in the bank never reach Claude (the reading program's bank check), and same-numbers repeats are skipped.
8. Low-value piles are parked, not processed: calculator techniques, the pocket reference, videos.

## Phase 2: organization and confirmation (prepared 2026-11-19; run in the next thread)
Rules for this phase (John, 2026-11-19): Phase 1's kinds are guesses. Nothing goes to an extractor or writer until its kind is CONFIRMED from real content, and every source whose confirmed kind differs from the guess is listed as rerouted. Content decides: a source with a substantial share of both questions and lessons gives both. The calculator-technique files were moved out by John.

Program: `QBank App\tools\phase2.py` (every step shows its plan first; `--go` does it). Run from `QBank App\tools`:
1. `py phase2.py tidy --go`: 45 moves. Duplicates and copies of DONE files to `Desktop\Claude\_Archive\Phase 2 tidy <date>\Duplicates`, project records and the June solution files to `...\Project files`, LOOKSFAM (found again under ALL REVIEWERS) to `_Archive\LOOKSFAM`, the used Machine Design 1 files to `DONE`. Log: `_READ\phase2-moves.tsv`. Then `py phase1_inventory.py`.
2. `py phase2.py ppt --go`: PowerPoint turns the 5 old .ppt decks into PDFs (originals to the archive) and makes PDF copies of the 7 decks the reading program found few questions in (MD Elements 01, 02, 05, 07, 09, 11, MD Problems 2; originals stay). Then `py phase1_inventory.py` again.
3. `py phase2.py gemini --go` (in the background; about 20 to 40 minutes at 4 calls a minute): Gemini page maps. Full maps for files under 100 pages and for scans; a 40-page sample spread over each big text book (2 calls each, enough to tell a teaching textbook from a problem book). About 128 calls before step 2's PDFs, roughly 150 after; inside one day's 200-call safety cap (the count resets at 16:00 Philippine time). It stops before the cap and the same command carries on the next day.
4. Reading program: the background job "QBank Read Reviewers" reads photo sets, slides and Word files every 30 minutes (state in `_READ\state.json`). The 21 photo sets (1,318 photos) take several runs.
5. `py phase2.py confirm`: writes `_READ\PHASE2.md` and `phase2.json`. For each source: CONFIRMED (with its evidence), BORDERLINE (needs a look), PENDING (still waiting), PARKED; the Rerouted table (guess vs confirmed); and the Phase 3 job list, built from confirmed sources only. Run it again after the reading program finishes the photo sets.

Evidence the confirm step accepts: Gemini page maps (full or 40-page sample) and the reading program's parsed question counts. The program's own page sorter is shown only as a hint (`--hints`). It was tested against Gemini on 60 pages on 2026-11-19 and agreed on only 65% (`_READ\calibrate\RESULT.md`). Thresholds: REVIEW = question/solution pages 60%+ with lesson pages under 15%; BOTH = each 15%+; LESSON = questions under 10%; a teaching textbook gives cards only when question/solution pages are the majority (so end-of-chapter exercises stay lesson material, and a problem book like Faires' solutions gives cards).

State at the end of preparation: 140 sources to confirm (after duplicates and skips); 3 confirmed already (photo sets the reading program finished); 1 parked (Prime's pocket reference); the rest wait for Gemini (100), the reading program (24), the PDF copies (7) or the .ppt conversion (5). Gemini calls used today: 5 (3 for the 60-page test).

- [ ] 2a. Tidy (step 1)
- [ ] 2b. Conversions (step 2)
- [ ] 2c. Gemini maps (step 3)
- [ ] 2d. Reading program finishes the photo sets (step 4)
- [ ] 2e. Confirm, review the Rerouted and Borderline lists, write the Phase 3 job list (step 5)

## Phase 3 (after Phase 2)
- [ ] 3a. Pre-phase: one `qbank-mapper` job over the chapter lists and Gemini maps: which subject / topic / subtopic each source covers, and what `TOPIC OUTLINE.md` is missing. The main session adds the missing topics.
- [ ] 3b. Extraction: extractor batches by folder, review sources only.
- [ ] 3c. Writing: reading packs down `WRITING-LADDER.md`, now with textbook chapters as the theory source for each lesson.

## Answered by John (2026-11-19)
- Faires' "Solution to Problems": extract what it contains; if it holds a substantial amount of both, extract both (John saw only problem-solving items). The confirm step decides it from the Gemini sample.
- Calculator techniques: moved out of To extract by John; not part of this run.
- Guessing: Phase 1's labels stay guesses; Phase 2 confirms and reroutes (above).
