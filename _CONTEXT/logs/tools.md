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

## 2026-11-14 - Folder linked to GitHub with Git; tidy-up (Claude Code on the PC)
Why: John moved the work from Cowork to Claude Code and asked for the folder to work directly with GitHub, keeping on the PC only what belongs there.
What:
- Git 2.56 installed with winget (`C:\Program Files\Git`). `QBANK` is now a checkout of `wildampharos9000-create/qbank`, branch main. Partial clone (no old file contents downloaded) and sparse checkout that leaves out `app`, `bank`, `notes`, `sync`, so those GitHub folders never appear on the PC and `publish.js` and the phone keep writing them as before.
- `.gitignore` (new, in `QBANK`) lists what stays on the PC. Not on GitHub: `publish-token.txt`, `MASTER Question Bank.xlsx` (GitHub has the `bank/` copy; the Excel file would add 5 MB per change), `backups`, `To extract`, `DONE`, `Set aside`, `_Archive`, `_References`, `buildtools`, `node_modules`, Android build output and assets, `web\data`, `web\manifest.json`, `wiki\_packimg`, `QBank.apk`, `sync`, the editor's window profile, classifier output except `keep.json` and `locked.json`, `_CONTEXT\.state`, `verification\_work\*.xlsx`.
- First version pushed: commit 24c8953, 442 files. Checked before pushing: no file with a key pattern, token file ignored.
- New `tools\git-credential-qbank.sh` (gives Git the token from `publish-token.txt`) and `tools\git-save.ps1` (add, commit, pull --rebase, push; skips a run where only `STATE.md` or `auto-changes.md` changed). `tools\sync.ps1` calls git-save last; it cannot fail the sync.
- Moved, nothing deleted: 204 backups dated before 2026-11 to `_Archive\QBank App backups before 2026-11` (26 left in `backups`); `tools\qbank_audit.py.bak` and `wiki-manifest.json` (nothing reads it) to `_Archive\QBank App loose files`.
- Not moved: the loose outline and log files in `QBANK` and `QBank App` (`TAXONOMY*.md`, `TOPIC RULES.json`, `ANSWER CONFLICTS.md`, `UNEXTRACTABLE ITEMS.md`, `topic-check.json`, `articles-manifest.json`, `CURRICULUM CROSS-REFERENCE.md`): the skills in `QBank App\skills` read them by path, so they move when those skills are rewritten (edit list, skills batch). `Set aside` also stays where it is (`intake.py` and the scripts rule point at it).
- John's updated edit list is kept as `_CONTEXT\EDITS-latest-from-John.txt`.
Checks: test-logic.js: the same 2 old failures, everything else passes. test-ui.js does not start on this PC: the copy of Node in use (v22.11.0) cannot load a part of jsdom in `node_modules` (ERR_REQUIRE_ESM); no app code was changed in this work. git-save.ps1 run by hand once (result in the next lines of this log if it failed; otherwise it worked).

## 2026-11-14 - Sure card types are applied by the sync
Why: John asked why he has to confirm the classifier himself, and agreed to let the sync write the sure card types.
What:
- `tools\sync.ps1`: before the build step, runs `classify.py --type-only --apply` when `MASTER Question Bank.xlsx` is newer than `classify\last-type-check.txt` (written after each successful check). In both the background and the manual sync. A failure (for example Excel has the workbook open) is printed and never fails the sync.
- `tools\classify.py`: with `--apply` and nothing to write, the workbook is left alone and no backup is made (before, it made a backup and re-saved the workbook even for zero changes).
- Unchanged: topic and subtopic are never written by the program; they stay suggestions in `classify\SUGGESTIONS.xlsx`. The type-only run writes `SUGGESTIONS (card type only).xlsx` and rewrites `STATUS.md` without the topic counts; a full run (CLASSIFY-CARDS.bat) brings them back.
Checks: on the real bank (20,796 cards): `--type-only` 13 s, 0 sure, 1,072 to decide; `--type-only --apply` 22 s, workbook time unchanged, no new backup. sync.ps1 parses with no errors. Not exercised: a run that really changes cards (none were due; the writing code is the same as the run of 2026-11-13), and the step inside a background sync.

## 2026-11-15 - Topic and subtopic suggestions decided by Claude
Why: John asked Claude to go through the classifier's topic and subtopic suggestions himself (tagging skill as second check) instead of John marking Y/K.
What:
- Fresh classifier run in a scratch folder (the real `classify` folder was not rerun): 1,183 topic and 1,061 subtopic suggestions. Each one read with its question and answer and decided: Y (change as suggested) 978, K (keep, locks the card) 1,109, C (both wrong, Claude picked the place from TOPIC OUTLINE.md) 157.
- Choices kept the same for similar cards. Pure torsion goes to Mechanics of Deformable Bodies > Torsion, and shaft design to Machine Design 1 > Shafts & keys. Punching force goes to Sheet-metal & press work. Off-outline names suggested by the classifier ("Solving", "Metrics and performance", "Types, components, and layout") were never used. Where the outline has two near-identical subtopics (for example "Foundation design" and "Foundation design & materials", "Nuclear power" and "Nuclear energy"), the card was kept as it was.
- Every Y and C target was checked against TOPIC OUTLINE.md before writing (subject area exists, topic belongs to it, subtopic is listed under the topic): 0 problems.
- Written with classify.py's own apply step: 1,133 cards changed, 0 skipped. Backup `backups\master-pre-classify-20261115-003042.xlsx`; undo record `classify\applied-20261115-003042.json` (CLASSIFY-CARDS.bat, type U, puts them back). `classify\keep.json` was backed up to `backups\keep-pre-decisions-20261115-003042.json` and now locks 1,109 cards (Topic or Subtopic) so the classifier will not suggest them again.
- Scripts and decision files: `Set aside (not for extraction)\Old work files\scripts-2026-11-15-topic-decisions`.
Checks: whole bank (20,796 cards) against the outline: 189 cards off the outline after, 196 before; none new, 7 fixed. The 189 are older and listed in OPEN.md. SYNC not run, so the phone app does not have the changes yet. `classify\SUGGESTIONS.xlsx` is out of date until the next full classifier run.

## 2026-11-15 - App-made topics kept and added to the outline; card types decided
Why: John said the topics flagged as "not in the outline" are ones he made in the app and must stay, since his app edits are supposed to reach the bank. He also asked Claude to decide the card-type suggestions (problem solving / MCQ).
What:
- Found that the earlier run today had moved 11 cards out of his topics (9 to "Geothermal & biomass", 2 to "Gas turbine plants > Combined cycle plants"). Put them back: 9 under Power Plant Design > Geothermal Power Plants, 2 under Combined Cycle Power Plants, and locked their topic in `classify\keep.json`. No card inside his own subtopics had been moved.
- Moved 3 cards (MD 500 Elements #15-17, magnetic permeability) from Material properties & testing to Nonmetallic & engineering materials > Insulating & special materials, where that subtopic belongs (an extraction slip of 2026-11-13, not an app edit). Backup `backups\master-pre-classify-20261115-012058.xlsx`.
- `tools\outline_sync.py`: a Subtopic like "A; B" (two subtopics, as the app allows) now counts under each part instead of being added as one name. Run with `--write`: added the topics Geothermal Power Plants and Combined Cycle Power Plants, and 8 subtopics under Gas turbine plants and Hydroelectric power plants. Outline backup `backups\outline-20261115-012124`.
- `tools\sync.ps1`: new step after the phone edits are written: `outline_sync.py --write`, so topics made in the app reach the outline on every sync (adds only; can never fail the sync). Backup `backups\sync-pre-outline-20261115.ps1`. Parses with no errors.
- `tools\classify.py`: `read_outline` now strips the `<!-- added by outline_sync -->` comment; before, every subtopic added by outline_sync read as unknown. Backup `backups\classify-pre-outline-comment-20261115.py`.
- Card types: all 1,071 suggestions read and decided: 888 Problem solving (a value is computed from given data), 176 Theory (recall, a law or code value, a formula or identity to recognise, or a question that needs its options), 7 kept as they were. 1,064 cards written (backup `backups\master-pre-classify-20261115-012335.xlsx`; undo with CLASSIFY-CARDS.bat, U). All 1,071 locked in keep.json (now 2,138 cards). Scripts and decisions saved with the morning's batch in `Set aside (not for extraction)\Old work files\scripts-2026-11-15-topic-decisions\card-types`.
- 13 cards still have no topic, only a subject area: MD|MD Elements & MCQ|1; PIPE|PIPE Bank 1-2399|285, 544, 823, 1487, 1503, 1527, 2639, 2937, 3142; PIPE|IBONG PIPE|609; PIPE|ALCO Problem Sets|86, 87. Left for John.
Checks: classifier type check: 0 sure, 0 to decide. Whole bank against the outline (splitting "A; B"): 13 off (the untagged cards above), was 189. test-logic.js: the same 2 old failures (a card counted twice in the outline tree; tree counts vs bank), everything else passes. Workbook not yet synced to the phone after these changes.

## 2026-11-15 - Skills batch E1: writing skills renamed, merged, made to declaud
Why: John's edit list (batch E1 in `_CONTEXT\EDITS-2026-11-14.md`).
What (master copies in `QBank App\skills\`, installed for Claude Code in `C:\Users\mqrkd\.claude\skills\`):
- `reading-pack-builder` rewritten: the old reading-pack-builder (lesson packs, citations, worked examples, footnoted corrections, appendices, figures) plus article-page-creator (subject page shape, coverage against TOPIC OUTLINE.md, word floor, KaTeX hazards) plus primer-builder (note tree for a book). Adds John's content standard of 2026-11-14 (quick facts in `[!tip] Quick fact` boxes in the manner of Capote and Mandawe, in-depth discussion and worked examples in the manner of Agulan, Mallare, Cengel and Boles, Khurmi and Gupta, a diagram wherever possible) and how build-data.js decides Library pack vs reviewer. Scripts: `pack_lint.py` (from the old skill text), `article_lint.py` (moved).
- `reviewer-builder` (new, replaces study-material-builder): reviewer note (Terms, Formulas, Worked answers, Traps), formula sheet, and lesson drill file in the format the app's drill engine reads. Scripts: `reviewer_lint.py` (new), `drill_check.js` (new: runs a drill file through `web\js\drill.js` 300 times per problem).
- `card-builder` (new, replaces anki-deck-builder; the app replaced Anki): writes new cards into the master workbook. Script `add_cards.py` (new): checks columns, Status, Basis grade, options and answer letter, TOPIC OUTLINE.md names, CardID uniqueness, near-duplicates; `--apply` backs up, appends and refuses if the workbook changed meanwhile.
- All three run the declauding skill on their prose before delivery.
- Old anki-deck-builder, article-page-creator, primer-builder (folders and .skill files) moved to `QBANK\_Archive\skills-before-2026-11-15`. `README-INSTALL.md` rewritten. `Desktop\Claude\CLAUDE.md` has a new Skills section.
Checks: pack_lint on `14.4 Keys and Couplings`: 0 errors. reviewer_lint on the 7 Machine Design 1 reviewers and one PIPE TUTOR formula sheet: 0 errors (1 warning: the formula sheet links its pack only in frontmatter). drill_check on all 10 drill files in the vault: all good; a deliberately broken file was caught. add_cards: check-only run on the real bank (unchanged, md5 compared) caught all 7 faults in a bad test card; `--apply` tested on a copy of the bank (1 card written, backup made, rerun flagged it as a duplicate).
Not done: the Claude app still has the old skills installed (John removes them and adds the new folders; steps in README-INSTALL.md). START-HERE is not on this PC, so it was not updated. The declauding skill was not run on the skill files themselves (they are instructions, not reading material). Batch E2 (question-extraction, answer-verification, topic-tagging) is next, in its own thread.

## 2026-11-15 - Skills batch E1: new skills on the Claude account
John removed the old writing skills from his Claude account and uploaded `card-builder.zip`, `reviewer-builder.zip` and `reading-pack-builder.zip` (from `QBank App\skills`). The first upload failed with "invalid characters": the description in each SKILL.md header was written as a YAML folded block (`description: >-`), and the uploader rejects the `>`. Fixed by writing each description as one plain line (colons turned into dashes) and replacing the degree sign and middle dot in the text; zips rebuilt with Python (forward-slash paths). Checked afterwards: all three are listed and enabled on the account. Rule for future skills: the description goes on one plain line, with no `<` or `>`. The same fix was made in the Claude Code copies in `C:\Users\mqrkd\.claude\skills`.

## 2026-11-15 - One sync launcher; background jobs split into their own scheduled tasks
John asked for one sync file and the other automatic jobs moved out of the sync.
- `SYNC.bat` is now 4 lines and runs `tools\sync.ps1`. By hand, the sync stops any running sync (and everything it started) first, then syncs. The background run (`-Auto`) never stops a running one. STOP-SYNC.bat and PUBLISH.bat (a copy of SYNC.bat) moved to `QBANK\_Archive\QBank App launchers 2026-11-15`.
- `sync.ps1` does only: phone edits, workbook, outline_sync, card types, build, publish. Reading reviewers, the work record and the Git save left it.
- New scheduled tasks (set up by `SETUP-AUTO-SYNC.bat`, one hidden starter `%LOCALAPPDATA%\QBank\run-hidden.vbs <script>`): "QBank Read Reviewers" (`read-reviewers.ps1 -Auto`, 25 min, killed at 28 min, `sync\last-read.log`) and "QBank Save Work" (new `tools\save-work.ps1 -Auto`: context.py then git-save.ps1, `sync\last-save.log`). "QBank Sync" re-registered on the same starter. The old `auto-sync.vbs` is left unused.
- Why the reader was stuck: the 1:27 sync hung on `MD Problems 2.pptx` (file 110) and the 24-minute limit is only checked between pages. Now `intake.py` counts each start on a file in `state.json`; a file whose runs were cut off twice is set aside with a note.
- Workbook and outline writes are now swapped in whole (`apply_card_edits.py`, `outline_sync.py` save to a side file then replace), so stopping a sync never leaves a half-written file.
- Checked: all four scripts parse; the starter builds the right command; "QBank Read Reviewers" started and stepped aside because the old sync's reader was still running. Not run: a full sync (asks John first) and the first "QBank Save Work" run (due 2:15).
- Backups: `QBank App\backups\workflow-pre-20261115\`.

## 2026-11-15 - Skills batch E2: the bank skills rewritten
Why: John's edit list (batch E2 in `_CONTEXT\EDITS-2026-11-14.md`): question-extraction as the second filter after the reading program, answer-verification cheaper in tokens, topic-tagging as the second filter after the classifier. The July versions still described three workbooks, the 15-column layout and the Flag column.
What (master copies in `QBank App\skills\`, copied to `C:\Users\mqrkd\.claude\skills\`, zips rebuilt for the Claude account):
- `question-extraction`: starts from the reading program's `_READ\new\<file>.new.json`. New `queue.py` writes one worksheet per source: each new question with its warnings (read from a picture, letter o inside a number, words run together, two options the same, no key) and the closest bank card with its key and filing; it also flags "SAME NUMBERS as the like card" after reading `2o0` as 200, which the reading program misses (6 of 51 in REFRESHER SET 6). Photos are labelled by file name for Orig Q#. It refuses to overwrite a worksheet that already has decisions (a rerun renumbers items). New `to_cards.py` turns a short decisions file (new / dup / skip per item; filing copied from the closest card unless given) into `cards.json` and refuses until every item is decided once; the cards are written by card-builder's `add_cards.py`. New `look.py` renders a PDF page to read by eye.
- `answer-verification`: new `pick.py` selects only the cards to check (CardID list, the "Sheet #n" form used in OPEN.md, status, sheet, area, or audit codes) into 40-card pages with up to three twins each, and a snapshot; new `apply_verdicts.py` reads short verdict blocks (status, key, grade, basis, set field, quarantine), refuses cards not picked or changed since, empty-option keys, missing grade words, too-short bases and UNCHECKED-with-wrong-key, then writes with a backup and leaves a change list. Arithmetic goes in one Python file per page; Basis one or two sentences. The July receipts, URL rule, solutions PDF and `qbank_batch.py` / `qbank_commit.py` route are retired (tools left in place, unused).
- `topic-tagging`: new `review.py` (pages of the classifier's Topic / Subtopic / card-type suggestions; pages of cards to file by hand with only the outline areas involved; whole-bank outline check) and `apply_tags.py` (generalised from the 2026-11-15 decision script: Y / K / C lines and hand-filing lines, every place checked against TOPIC OUTLINE.md, cards edited in the app refused by `classify\locked.json`, written through `classify.apply_changes`, K cards added to keep.json).
- Old versions and their scripts (duplicate copies of qbank_audit / lint / reflag, topic_vocab, topic_check, the layout scripts) moved to `QBANK\_Archive\skills-before-2026-11-15\<name>-2026-07`. README-INSTALL.md, `Desktop\Claude\CLAUDE.md` (Skills section) and DECISIONS.md updated.
Checks: all scripts run on the real bank read-only (bank md5 cc642d68e696b2c2a87e6c30674a8b57 before and after). queue.py on REFRESHER SET 6 (51 items); to_cards refused an incomplete file and a bad key, then built 2 test cards that add_cards.py passed. pick.py by status+sheet (21 cards), from OPEN.md (the 10 open cards), by audit code. apply_verdicts and apply_tags tested with --apply / --go on a copy of the bank: key changed and answer text rebuilt, a card quarantined, backups and undo record made, qbank_lint PASS on the copy, off-outline count 13 -> 12; refusals for a wrong place and for cards filed in the app worked. Test files in `Set aside (not for extraction)\Old work files\scripts-20261115-skills-e2`. Nothing written to the real bank; build and tests not needed (no app or bank change).
Found: of the 13 cards with no topic, 8 (PIPE Bank 1-2399 #285, 544, 823, 1487, 1503, 1527, 2639, 2937) were edited on the phone on 2026-11-12; noted in OPEN.md.
Not done: the E2 zips are not yet uploaded to the Claude account (John). The skills have not been used on a real batch yet.
- Test run by hand (02:51, John's OK): sync finished OK in under a minute; nothing new to upload. The old 1:27 sync had already ended, so the "stop it first" path was not exercised. The scheduled "QBank Sync" at 02:30 also finished OK with the new setup.
- `outline_sync.py` now skips the rewrite and the backup folder when the outline already holds every topic (it used to make a backup every sync).

## 2026-11-15 - Diagrams required in reading packs and reviewers
Why: John noticed the Machine Design 1 packs and reviewers (Mallare lessons) have almost no diagrams. The skills only said "a diagram wherever one is possible", nothing checked it, and the extraction recipe used poppler (`pdftoppm`, `pdfimages`), which is not installed on this PC. Result: 7 drawn charts across 7 packs, none from the slides; 14.4 Keys and 14.5 Fasteners have none; no reviewer has any.
What (master copies in `QBank App\skills\`, copied to `C:\Users\mqrkd\.claude\skills\`, zips rebuilt; old zips in `QBANK\_Archive\skill-zips-before-figures-2026-11-15`):
- `reading-pack-builder`: new `scripts\fig_extract.py` (PyMuPDF): `survey` renders every page, saves every embedded picture that is not a logo or background, and drafts a figure list; `crop` cuts a box from a page at 200 dpi; `image` saves one picture. SKILL.md: diagrams required; a figure list `_work\figures.md` (extract / redraw / skip with reason for every source diagram) shown in the plan; captions required.
- `pack_lint.py`: error when a pack has no figures (unless `figures: none`); warning per numbered section without a figure and per figure without a caption; new `--figures LIST` fails when a listed figure is not embedded or a skip has no reason.
- `reviewer-builder`: 3 to 6 key diagrams required, reused from the pack or pulled from the lesson with fig_extract; `reviewer_lint.py` errors on a reviewer with no figure (unless `figures: none`).
Checks: survey run on `04_Keys & Coupling.pptx.pdf` (54 pages: 80 pictures kept on 44 slides). Lints run on the MD1 notes: 14.4 and 14.5 fail (no figures), the other packs warn per section, all 7 reviewers fail. `--figures` tested with a made-up list (missing embed and reasonless skip both caught).
Not done: the MD1 packs and reviewers themselves have not had diagrams added yet. The two new zips are not uploaded to the Claude account (John).

## 2026-11-17 - Helpers (subagents) for the pipeline
Why: John wants long, thinking-heavy work handed to helpers so it runs faster and cheaper while he is away: Haiku for routine work, Sonnet for reasoning, coding and long writing.
What: seven helper files, master copies in `QBank App\agents\` (with a README explaining each model choice), installed in `C:\Users\mqrkd\.claude\agents\`:
- `qbank-sorter` (Haiku, low): sorts sources into review / lesson / mixed with intake.py, writes `To extract\_READ\SORT.md`.
- `qbank-runner` (Haiku, low): lint, build, tests, audits, counts; short pass/fail report.
- `qbank-mapper` (Sonnet, medium): subject-topic-subtopic map of sources; topic-tagging decisions (check only).
- `qbank-extractor` (Sonnet, high): one source file -> checked cards.json (check only).
- `qbank-checker` (Sonnet, high): one 40-card page of key checks -> verdicts.txt (check only).
- `study-writer` (Sonnet, medium): reading packs, reviewers, formula sheets, drills.
- `qbank-coder` (Sonnet, medium): app and tool code with the closing sequence.
Helpers never write the master workbook; the main session applies each result in turn (keeps one writer and the backups). Routing rules added to `Desktop\Claude\CLAUDE.md`; standing decision in DECISIONS.md. Follows Anthropic's article on when to fold subagents into the main loop: helpers only for long work, side-by-side work, or keeping big outputs out of the main session; short reports back.
Not done: no helper has been run on a real job yet.

## 2026-11-17 - Helpers, first real run (REFRESHER SET 6)
How they did:
- qbank-sorter (Haiku): sorted 1,446 waiting files into 40 rows in `To extract\_READ\SORT.md` (review 1,429, lesson 7, mixed 2, unread 6) in about 3 minutes; flagged reader misses to check by hand (3 MDSP screenshots counted 0, MD Elements 05 counted 0, MD Elements 01 shows 1,699 pages, MD Problems 2 hangs). Nothing wrong found.
- qbank-extractor (Sonnet): 100 photos in about 10 minutes; caught that the reading program's new/duplicate split was wrong in both directions; report kept to the format. Two things the main session had to fix: it missed one same-numbers duplicate (RS6-37 = AERC Day Exams 2 #187, whose bank stem prints "%" for 3/4), and it left RS6-40 UNCHECKED when a bank twin with other numbers settled it. Fixed in `agents\qbank-extractor.md` (search the bank by phrase, not only numbers; look for a twin before leaving a card UNCHECKED); copied to `.claude\agents`.
- qbank-runner (Haiku): ran lint, build, both tests in about 4 minutes and reported to the format. It found that the closing sequence written in DECISIONS.md was out of date (no `web/data/bank.json` since the build splits the bank per subject). Fixed in DECISIONS.md and `agents\qbank-runner.md`; copied to `.claude\agents`. Its one "new" screen-test failure was a timing flake (passed on a rerun).
Not yet used: qbank-checker, qbank-mapper, study-writer, qbank-coder.
