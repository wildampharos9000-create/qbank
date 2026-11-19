# Standing decisions

Changed only when a decision changes; the log entry that changed it is named in brackets.

## Where things are (John's PC)
- Base folder `C:\Users\mqrkd\Desktop\Claude\QBANK` (QBANK). Study vault `Desktop\Claude\PROJECT\Subjects` (notes and their pictures only since W4).
- Bank: `QBANK\MASTER Question Bank.xlsx`, sheet Questions, 22 columns: CardID, No., Question, A, B, C, D, Answer, Answer text, Type, Subject Area, Topic, Subtopic, Group, Sheet, Source, Orig Q#, Flag, MY NOTES, Status, Basis, Correction. Second sheet `_QUARANTINE`.
- CardID = `Group|Sheet|No.`, frozen (old MESL cards stay `MATH|MATH|n`).
- To extract: `SOURCES\To extract\`. Done: `SOURCES\DONE\ALL REVIEWERS\`. Reference books and kept-for-reading files: `SOURCES\Reference\`. New files from the phone or Drive: `SOURCES\INBOX\`. `SOURCES` is outside `QBANK` (`Desktop\Claude\SOURCES`); John links it to Google Drive himself (W3, 2026-11-19). The old `Set aside (not for extraction)` folder no longer exists. Old scripts and work folders: `_Archive\Old work files\scripts-20261011`.
- App: `QBANK\QBank App` (web/, android/, android-src/, tools/). GitHub repo `wildampharos9000-create/qbank`, private, branch main.

- Git (from 2026-11-14) [tools.md 2026-11-14]: `QBANK` is a Git checkout of the `qbank` repository. `.gitignore` lists what stays on the PC (token, master workbook, backups, rebuildable folders; the source folders and `_Archive` now sit outside the checkout, in `Desktop\Claude\SOURCES` and `Desktop\Claude\_Archive`). The repository folders `app`, `bank`, `notes`, `sync` are left out of the checkout (sparse checkout) and are written only by `publish.js` and the phone. `tools\git-save.ps1` commits and pushes the project files every 30 minutes (scheduled task "QBank Save Work", since 2026-11-15); Git gets the token through `tools\git-credential-qbank.sh` (reads `publish-token.txt`, never prints it). Git itself: `C:\Program Files\Git\cmd\git.exe`.
- Work now happens in Claude Code on the PC (folder `QBANK`), not Cowork. The Cowork rules "commit under a new name / check md5" no longer apply.

## Question bank
- Source conflicts (John, 2026-11-15): Claude settles disputed keys from web sources itself and writes the reasoning in the card note (Basis / MY NOTES); UNCHECKED only when no source settles it. LOOKSFAM is disregarded completely.
- Extraction rules live in memory (`areas/qbank-all-reviewers.md`, `verify-every-card-individually.md`): every card checked on its own; wrong key changed and explained; no right option -> rewrite the most-wrong one; several right -> accept all; misprint -> fix text; reviewer-only facts or source conflicts -> UNCHECKED with the answer letter still filled; same question same numbers -> skip; different numbers -> new card.
- Status column has three values; trust lives there and in Basis, never in prose. Basis wording: `[checked] ...`, `[checked; key changed X -> Y] ...`, `[checked; printed text corrected] ...`, `[checked; no printed option was correct, option X rewritten] ...`, `[settled; more than one option accepted] ...`. MY NOTES = same text without the bracket.
- Group MESL replaced MATH (2026-09-29).
- Bank data for the app (`data/bank/*.json`) is built from the workbook on the PC only, never from a staged copy (it may be older than the phone's edits).

## Batch workflow
- One batch per thread (one reviewer, or one app change).
- Helpers (2026-11-17, John): long or repetitive work goes to the seven helpers in `QBank App\agents` (Haiku for sorting and running scripts; Sonnet for mapping, extracting, checking keys, writing notes and code; no Opus helper, Opus is the main session). Helpers only prepare and check; the main session does every write to the master workbook, one result at a time. Routing list in `Desktop\Claude\CLAUDE.md`.
- Heavy work in files and scripts; only short summaries in chat.
- Files sent to the PC are committed under a NEW name and their md5 checked (same-name commits can arrive stale).
- Closing sequence after bank changes: `qbank_lint.py <QBANK>` -> `node tools/build-data.js` (check the card count it prints) -> `node tools/test-logic.js` -> `buildtools\node\node.exe --experimental-require-module tools\test-ui.js`. (Changed 2026-11-17: the build now writes one file per subject to `web/data/bank/`, so there is no `web/data/bank.json` to copy; the phone gets the data by the sync's update, and `android/.../assets/www/data/bank.json` is an old leftover from 2026-11-08.)
- `build-data.js` needs `PROJECT\Subjects` reachable, otherwise it silently drops the reading packs.

## App
- Any app change is pushed straight to GitHub from the chat AND the same files are written to `QBank App\web\` on the PC (otherwise the PC's next sync undoes the publish). Method in `logs\app.md`, 2026-11-12 "Direct publishing".
- Manifest: version `YYYYMMDD-HHMMSS` Philippine time, `built` ISO time, `minShell`, `notes`, plain SHA-1 and size of every file under `app/www`. Never touch `sync/` in the repo (written by the phone).
- A new APK is needed only when the Android shell (`android-src`) changes.
- Back navigation is a stack of screens (`QBUI.go` / `swap` / `up` / `leave` / `tab`); sideways moves add no Back steps; Today sits under every tab.
- A review set is defined by its filters only; a card belongs while it matches. A set whose topics all vanished matches nothing (never widens).
- Card kind: Type matching problem/solv/comput -> problem card (options folded away) even with printed options; otherwise options -> multiple choice.
- Up to 5 subtopics per card, stored in the one Subtopic field joined with `"; "`.
- Tag renames are card edits (they sync to the workbook) plus kv `tagOverrides` replayed on the outline.
- Answer letters on screen are the app's letters; a hint line appears only when notes name a printed letter.
- Drill tab: a drill topic is one file in `QBank App\drillbank`; its formula list and problems grow by editing that file (never change existing ids). A drill set is topics + level + problems a round. Levels: Easy (one formula, rearranged or with units to fix), Average (two or three formulas chained), Difficult (board-exam problems, 2 to 3 minutes, bank problem cards included), Exam (long, several parts, university style). Easy and Average repeat missed problems; Difficult and Exam are timed. (app.md 2026-11-13)
- Tabs: Today, Browse, Review, Drill, Library; Search is the magnifier in the title bar.
- Design file in Figma: "QBank app screens" https://www.figma.com/design/r49RIQ5Y8gzLxLIqcT1Gh2 (Light mode only; Starter plan). Screens are built with use_figma; html_to_figma does not work from the sandbox.

## Sync and PC programs
- One sync launcher (John, 2026-11-15): `SYNC.bat` only. Started by hand it stops a running sync first, then syncs; STOP-SYNC.bat and PUBLISH.bat are in `_Archive`. The sync is only: phone edits -> workbook -> outline (outline_sync) -> card types -> build -> publish.
- Background jobs (all hidden, set up by SETUP-AUTO-SYNC.bat, one log each in `QBank App\sync`): "QBank Sync" (`sync.ps1 -Auto`, :00/:30, never stops a running sync), "QBank Read Reviewers" (`read-reviewers.ps1 -Auto`, :05/:35, 25 min, cut off at 28 min; a file the reader hangs on twice is set aside), "QBank Save Work" (`save-work.ps1 -Auto`, :15/:45: context.py then git-save). Anything new that should run by itself gets its own task, not a step in the sync. (tools.md 2026-11-15)
- App edits are authoritative (John, 2026-11-15): topics and subtopics John makes in the app are kept and are added to TOPIC OUTLINE.md (`outline_sync.py --write`, run by every sync since 2026-11-15). A name missing from the outline means the outline is behind; never move cards out of it. "A; B" in Subtopic = two subtopics. (tools.md 2026-11-15)
- For Subject Area, Topic, Subtopic and Type, a phone edit is written even when the workbook no longer matches its recorded "was" value; other fields still refuse. (tools.md 2026-11-12)
- Classifier: card type may be written by the program when sure; topic and subtopic are never written without a Y/K decision (John asked Claude to make these decisions, 2026-11-15). Card types: John calls them "problem solving / MCQ"; the workbook label for MCQ is still `Theory`.
- The reading program skips `_READ`, `DONE`, `_DUPLICATES`, `LOOKSFAM`, `_work_tmp`, `_SET ASIDE - TEXTBOOKS`, `Reference Books & Reviewers` (config `intake-config.json`).

## Writing
- One-night packs ("MD One Night Reading Pack", "... - 1 Night" notes): John does not need them (2026-11-15). Leave the files where they are, but skip them in pack work, checks, lints and reports, and list nothing about them as open.
- John has no background in app development or programming (2026-11-19): make the technical choices, explain results by what he will see, never ask him to pick an approach, read code or debug; when he must act, give exact copy-paste steps.
- Chat replies: plain language, no internal shorthand. Study material: professor register, no gimmick headers; generated content is never self-aware about its sources or the project.
- Skills (2026-11-15, batch E1) [tools.md 2026-11-15]: long notes = `reading-pack-builder`, reviewers / formula sheets / lesson drills = `reviewer-builder`, new bank cards = `card-builder`. anki-deck-builder, article-page-creator, primer-builder and study-material-builder are retired. Master copies in `QBank App\skills`, Claude Code copies in `C:\Users\mqrkd\.claude\skills`.
- Bank skills (2026-11-15, batch E2) [tools.md 2026-11-15]: cards from source files = `question-extraction`, run after the reading program (intake.py) on its `_READ\new` output and written through card-builder's `add_cards.py`; key checks = `answer-verification` (`pick.py` / `apply_verdicts.py`, short Basis, arithmetic in one Python file per 40-card page; the July receipts, solutions PDF and qbank_batch / qbank_commit are retired); filing and card types = `topic-tagging`, run after the classifier and written through `classify.apply_changes`. Cards filed in the app (`classify\locked.json`) are never moved.
- Every skill that writes a document runs the declauding skill on its prose (John, 2026-11-14). Existing reading packs: only Machine Design 1 and Power Plant Engineering for now.
- Reading packs and reviewers must carry the lesson's diagrams (John, 2026-11-15): every teaching diagram in the source is extracted or redrawn, recorded in a figure list; reviewers carry 3 to 6 key diagrams. The lints fail a pack or reviewer with no figures.
- Reading pack content standard (John, 2026-11-14): quick facts in callout boxes (Capote and Mandawe manner) on top of the existing callouts, plus in-depth discussion and worked examples (Agulan, Mallare, Cengel and Boles, Khurmi and Gupta), and a diagram wherever possible.

## Screen layout (2026-11-14, edit list batch A)
- Bottom bar: Today, Library, Review, Drill, Cards. Review holds only Reviewers and Lesson drills. Cards holds the review sets and the card browser (the outline and source trees open from there). Custom drill sets stay on Drill; lesson drills are on Review.
- Reviewers on the Review tab = reviewers in the vault plus every note in `PROJECT\PIPE TUTOR` (read by `tools\build-data.js`).
- Anything worth returning to calls `QBUI.recent({kind, title, hash})` when it is opened; Today lists the newest five.
- Long lists are grouped in blocks that fold, with a Sort control on each list.

## Workflow (2026-11-19, John's canvas proposal)
Full plan and batches W1 to W6: `_CONTEXT\WORKFLOW-2026-11-19.md` (canvas: `Desktop\Claude\QBANK.canvas`).
- Pipeline: source -> 1 identify (big = 100+ pages vs small) -> 2 organize (review / mixed / lesson; big files cut into equal chunks, small files of one kind and subject grouped into one batch job) -> 3 pre-phase topic map, then extraction (cards) and synthesis (notes) -> 4 delivery (app + Obsidian vault + GitHub).
- Free tools first: Gemini does the first pass on every source (page labels, question copies, first drafts of notes); the free PC programs (`intake.py`, `classify.py`) keep their jobs. Claude Sonnet: solving and checking keys, finishing Gemini's drafts, app code. Claude Haiku: only what Gemini and the programs cannot do (running scripts, counts, logs). Opus (main session): planning, disputes, workbook writes. Gemini output is a first pass only; every card is still checked on its own. Gemini command-line tool installed 2026-11-19; default model Flash-Lite, Flash for hard scans; `gemini-4-hydrogen` is also on John's key (to be tried in W2).
- Gemini limits (John, 2026-11-19): every Gemini job is planned inside the free limits (calls per minute and per day for the model used, file size per call). Check what is left before a long job, split work across days rather than switch to a paid model, and when a limit is reached stop cleanly and carry on later (`gemini_parse.py` already does this). Never go over the free tier.
- Precision across batched jobs (John, 2026-11-19): grouping small files into one job never lowers the checks. Every item is still checked on its own against its own source file, every card keeps its own source and number, the report gives counts per file, and a file that fails a check is taken out of the batch and redone alone.
- Repeated jobs become a skill or a small program instead of being redone by hand.
- Pre-phase: new sources are mapped (subject / topic / subtopic) and missing topics added to `TOPIC OUTLINE.md` before cards or notes are made from them.
- Two filing modes on one outline: board exam mode (the Group column: PIPE, MESL, MDSP) and undergrad mode (`TOPIC OUTLINE.md` is already arranged by year and semester, 1st Year 1st Semester to 4th Year 2nd Semester). Curriculum source: `Desktop\Education\PDF_BOOKS\NEUST-Revised-Mechanical-Engineering-Curriculum.pdf` (CHED CMO 97 s. 2017; the file covers years 1 and 2 only). `PROJECT\Coursework` is the curriculum part of the subject map and stays in the vault.
- Writing (John, 2026-11-19): reading packs only for now, for every lesson, because the semester has ended. Reviewers start again next semester, for that semester's current lessons. Packs feed lesson drills, practice problems (Markdown in the vault, interactive in the app's Drill tab) and formula sheets. Writing order follows the curriculum's course order.
- Old files (John, 2026-11-19): moved to `Desktop\Claude\_Archive`, never deleted by Claude; John clears it by hand. To archive: LOOKSFAM, old duplicates, one-night / x-night reading packs, problem set solutions and similar one-off study files, workbook backups beyond the newest 10. Sources go to one Google Drive-synced folder (`Desktop\Claude\SOURCES`, batch W3).
- Vault rule (W4, 2026-11-19): `PROJECT` holds notes and the pictures they show, nothing else. Superseded notes, one-night packs, problem-set solutions, printed PDFs and work files go to `Desktop\Claude\_Archive` (same sub-path, list in that batch's `MOVES.tsv`); source decks and chapter PDFs go to `SOURCES\Reference`. Reading-pack figure surveys are made outside the vault, and only embedded figures are copied into `Images\`. The build skips folders starting with `_`, so no `_Superseded` folders are kept in the vault. Taxonomy: one working pair, `TOPIC OUTLINE.md` + `TOPIC RULES.json`; course names (`subject:`) follow the outline headings, `area:` stays the board group.
- PIPE TUTOR folder (John, 2026-11-19): `PROJECT\PIPE TUTOR` is for the tutor project's context files only (`Tutor Context - Vault and Output Addendum.md`). Its outputs (reading packs, formula sheets, drill sets, solutions, DWSIM files) are moved to `_Archive` when they pile up; the app's Review tab no longer gets notes from that folder unless outputs are filed there again.
- Self-updating: every thread starts from `_CONTEXT\START-HERE.md` (one screen); `OPEN.md` keeps only live to-dos (history goes to the logs); each batch ends by updating START-HERE, OPEN.md and the skill or helper it changed.
