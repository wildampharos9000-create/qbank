# PC programs log (sync, reading program, classifier, batch files, folders, this record)

Newest at the bottom. Copied on 2026-11-12 from the old project docs reading-program, app-changes-2026-11-11 (reading program part), direct-publish-and-progress, to-extract-reorganized and card-classifier.

## 2026-11-11 - Reading program (intake.py)
Why: stop spending tokens on reading reviewer pages and on questions the bank already has. A script on the PC reads the files; Claude only receives the new questions as text.
What: `QBANK\QBank App\tools\intake.py`, started by `tools\sync.ps1`. Config `QBank App\intake-config.json` (`folders`, default `QBANK\To extract`; `skip_folders`; `max_pages_per_file`). Output `<folder>\_READ\`: `STATUS.md`, `new\<file>.new.json`, `text\<file>.txt`, `cache\`, `state.json`.
1. PDF pages with a text layer (25+ words): PyMuPDF text, column-aware (gutter search in the middle third). Marks an option ` *` when bold or on a coloured highlight, if at most 40 % of the page's options are marked.
2. Scanned pages and pictures: RapidOCR (rapidocr-onnxruntime). Pictures inside .pptx slides with little text and inside mostly-picture .docx files are read too.
3. Splits into questions (`12.` / `12)` in sequence, or `PROBLEM 12`; otherwise one per page with options). Options A-D (also `a)`); key from `*`, `Ans. X`, `Answer: X`. A numbered formula sheet is not counted.
4. Compares with the workbook (word overlap 0.45+ plus the same numbers) and drops what the bank has. A file named in the Source of 5+ cards counts as extracted before. Same wording with different numbers stays new with `like: <CardID>`; a weaker match gets `near: <CardID>`. `bank_disagreements` lists bank cards whose answer differs from the file's marked answer.
5. Resumes page by page; re-compares finished files when the workbook changes.
Limits: keys shown by .pptx animation or a red box on a picture are not detected; old .doc/.ppt, videos and spreadsheets are not read; OCR errors make some bank cards look new (they carry `like:`); stems beginning on the previous picture arrive cut.
Checks: tested in the cloud (PSE 22.1 photos, SAMPLE-PROB DAY 3 docx, PtPx formula sheet, made-up two-column PDF). First run on the PC at 13:34 worked (Python 3.12, 12 files in 12 minutes). Reading time per scheduled sync raised from 12 to 24 minutes (sync.ps1 md5 38b3f3870b443b8019b9d3deeae74b36). ALL REVIEWERS now lives at `QBANK\To extract\ALL REVIEWERS`.

## 2026-11-12 - Progress bars in the batch files, READ-REVIEWERS.bat, screenshot reading
What:
- `SYNC.bat` / `PUBLISH.bat`: 4 steps, each with a bar (`[#####-----] Step 2 of 4 - ...`). Programs run through `tools\progress.js`, which prints `... still working (1 min 20 s)` after 15 quiet seconds. A manual sync no longer reads reviewer files.
- `READ-REVIEWERS.bat` -> `tools\read-reviewers.ps1` -> `intake.py --window`: reads `To extract` until done; bar per file, page bars in long PDFs. If the background sync is reading, the window shows its progress and carries on afterwards (`_READ\reading.lock`, `_READ\progress.log`).
- `BUILD-APK.bat` runs through `tools\with-progress.ps1`.
- Background sync (`sync.ps1 -Auto`): 5 steps; releases `sync\sync.lock` before step 5, so a manual SYNC.bat is not turned away while files are read.
- Unchanged: PREVIEW.bat, EDIT-BANK.bat, SETUP-AUTO-SYNC.bat, STOP-SYNC.bat, APPLY-EDITS.bat.
- Quiz-app screenshots (`ALL REVIEWERS\MDSP\2021-05-04 *-A37f.png`, 100 phone screenshots, options without letters, green tick = right): `intake.py` recognises the "N out of M" counter, writes options as A-D, takes the green tick as the key, notes cut-off options; images under 1000 px are doubled before reading; images read empty by the older version are read again (`IMG_VERSION = 2`). Four tested, all keyed, all already in the bank.
Files: sync.ps1 fcdf5a34552e38de663689f3707034b4, intake.py 6502f7410823366387f39a2d2ab2ffc6, progress.js 494431f921af8067044dbc825cf1a359.
Checks: progress.js and intake.py tested; the PowerShell could not be run in the cloud.

## 2026-11-12 - `To extract` reorganized
What: everything not needed for extraction moved to `QBANK\Set aside (not for extraction)\` (has a `WHAT IS HERE.md`). Nothing deleted.
| Now | Was |
|---|---|
| Set aside\Tips, formulas and summaries | To extract\ALL REVIEWERS\_SET ASIDE - TIPS, FORMULAS & SUMMARIES |
| Set aside\Textbooks | ..._SET ASIDE - TEXTBOOKS |
| Set aside\For reading packs | ..._SET ASIDE - READING PACKS |
| Set aside\Duplicates | ..._DUPLICATES |
| Set aside\Old work files | ..._work_tmp |
| Set aside\Reference books (from MD Reviewer) | To extract\MD Reviewer\Reference Books & Reviewers |
| Set aside\For reading packs\PIPE\From PIPE Reviewer\Lesson, PIPE ALCO, REFRI | To extract\PIPE Reviewer\Lesson, PIPE ALCO, REFRI |
| QBANK\DONE\ALL REVIEWERS | To extract\ALL REVIEWERS\DONE |
Left in `To extract`: ALL REVIEWERS\MDSP, MESL, PIPE, MIXED, LOOKSFAM (still skipped); the inventory .xlsx and move log; PIPE Reviewer\REFRI problem set (PSE 22.1 photos and solutions); PIPE Reviewer\IPE\PtPx (not opened); MD Reviewer (empty); `_READ`.
`intake.py` (md5 25b4489aabbc97e0d816bda3e363157a) now forgets files no longer in the folder (state, new list and STATUS entry removed; extracted text kept).

## 2026-11-12 - Card classifier (classify.py) and a sync fix
Why: a token-free way to fix cards under the wrong type or subject area / topic / subtopic.
What: `CLASSIFY-CARDS.bat` -> `tools\classify-cards.ps1` -> `tools\classify.py --ask` (md5 038d120a52c396683f41e1b5bf04bfea). Output `QBank App\classify\`: SUGGESTIONS.xlsx (sheets "To decide", "Sure card types"), STATUS.md, last-proposals.json, locked.json, keep.json, applied-<time>.json, changed-by-classifier.json. Libraries: openpyxl, numpy, scipy, scikit-learn; no AI service.
1. Card type by fixed rules (`card_type`): values vs words in options, two or more given values, a computed result asked, an expression; rule wording ("shall not exceed", "is usually") marks Theory. "Direct answer" left alone unless a problem.
2. Filing: text = question twice + right answer once. Linear classifier (5 folds) and the 10 most similar cards, own tag hidden; a suggestion only when both name the same other topic. Subtopic the same way inside each topic.
3. Cards filed by John on the phone are locked and weigh three times; K in SUGGESTIONS.xlsx locks too.
Measured (cloud copy): type 15,512 sure (156 Problem solving -> Theory), 1,070 to decide, about 930 undecidable; hand check of about 110 sure ones found none wrong. Topic 1,071 suggestions; of 45 strongest about 28 right, 8-9 wrong, so topic/subtopic are never written without John. Subtopic 956. Backup before writing `backups\master-pre-classify-<time>.xlsx`; U at the first question undoes the last run.
Sync fix: `tools\apply_card_edits.py` (md5 96340df80be4773977492bc7f7c6e8f4). All 106 phone edits (122 cells) were refused at every sync because two cards (PIPE|ME414 L5-L6 New Cards|22 and |23) recorded an older subtopic as "was". Now for Subject Area, Topic, Subtopic and Type the phone edit is written even when the workbook no longer matches; cells changed by classify.py are recognised through `classify\changed-by-classifier.json`. Tested on a copy: 124 cells planned, 0 refused.
Later the same day: John ran the classifier on the PC at 18:56 and applied the sure card types (15,512 cards changed; backup `master-pre-classify-20261112-185606.xlsx`). Seen in `classify\STATUS.md` while setting up the work record.

## 2026-11-12 - Work record (_CONTEXT) set up
What: new folder `QBANK\_CONTEXT` (README, STATE, OPEN, DECISIONS, logs\app, extraction, tools, study-material, auto-changes). New `tools\context.py`: at the end of every sync (manual and background) writes `STATE.md` (bank counts by group/status/type, app version, last sync, phone edits, reading program, classifier, newest backup, vault counts, md5 of every app and tool file) and appends to `logs\auto-changes.md` whatever changed since the previous run (files added/changed/removed, bank count per group, app version, vault counts). Workbook re-read only when its time changes. Never fails the sync.
Why: John wanted a self-updating record of every kind of work, especially the technical side of app development. The old project docs were folded into the logs and removed from the project; `claude/START-HERE.md` stays in the project as the summary.
Files: tools\context.py (new), tools\sync.ps1 (runs context.py last). md5 in the next entry of auto-changes.md.
Checks: context.py run twice in the cloud on a copy of the workbook and app files: first run records the baseline, second run reported a changed file correctly; counts 18,854 cards (MD 3,857, MESL 7,072, PIPE 7,925). sync.ps1 change not run (no PowerShell in the cloud).
