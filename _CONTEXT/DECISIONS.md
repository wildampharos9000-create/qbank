# Standing decisions

Changed only when a decision changes; the log entry that changed it is named in brackets.

## Where things are (John's PC)
- Base folder `C:\Users\mqrkd\Desktop\Claude\QBANK` (QBANK). Study vault `Desktop\Claude\PROJECT\Subjects`.
- Bank: `QBANK\MASTER Question Bank.xlsx`, sheet Questions, 22 columns: CardID, No., Question, A, B, C, D, Answer, Answer text, Type, Subject Area, Topic, Subtopic, Group, Sheet, Source, Orig Q#, Flag, MY NOTES, Status, Basis, Correction. Second sheet `_QUARANTINE`.
- CardID = `Group|Sheet|No.`, frozen (old MESL cards stay `MATH|MATH|n`).
- To extract: `QBANK\To extract\`. Done: `QBANK\DONE\ALL REVIEWERS\`. Not for extraction: `QBANK\Set aside (not for extraction)\`. Old scripts: `Set aside (not for extraction)\Old work files\scripts-20261011`.
- App: `QBANK\QBank App` (web/, android/, android-src/, tools/). GitHub repo `wildampharos9000-create/qbank`, private, branch main.

- Git (from 2026-11-14) [tools.md 2026-11-14]: `QBANK` is a Git checkout of the `qbank` repository. `.gitignore` lists what stays on the PC (token, master workbook, backups, source reviewers, `Set aside`, `_Archive`, `_References`, rebuildable folders). The repository folders `app`, `bank`, `notes`, `sync` are left out of the checkout (sparse checkout) and are written only by `publish.js` and the phone. `tools\git-save.ps1` commits and pushes the project files at the end of every sync; Git gets the token through `tools\git-credential-qbank.sh` (reads `publish-token.txt`, never prints it). Git itself: `C:\Program Files\Git\cmd\git.exe`.
- Work now happens in Claude Code on the PC (folder `QBANK`), not Cowork. The Cowork rules "commit under a new name / check md5" no longer apply.

## Question bank
- Extraction rules live in memory (`areas/qbank-all-reviewers.md`, `verify-every-card-individually.md`): every card checked on its own; wrong key changed and explained; no right option -> rewrite the most-wrong one; several right -> accept all; misprint -> fix text; reviewer-only facts or source conflicts -> UNCHECKED with the answer letter still filled; same question same numbers -> skip; different numbers -> new card.
- Status column has three values; trust lives there and in Basis, never in prose. Basis wording: `[checked] ...`, `[checked; key changed X -> Y] ...`, `[checked; printed text corrected] ...`, `[checked; no printed option was correct, option X rewritten] ...`, `[settled; more than one option accepted] ...`. MY NOTES = same text without the bracket.
- Group MESL replaced MATH (2026-09-29).
- Bank data for the app (`data/bank/*.json`) is built from the workbook on the PC only, never from a staged copy (it may be older than the phone's edits).

## Batch workflow
- One batch per thread (one reviewer, or one app change).
- Heavy work in files and scripts; only short summaries in chat.
- Files sent to the PC are committed under a NEW name and their md5 checked (same-name commits can arrive stale).
- Closing sequence after bank changes: `qbank_lint.py <QBANK>` -> `node tools/build-data.js` -> copy `web/data/bank.json` to `android/app/src/main/assets/www/data/bank.json` -> md5 both -> `node tools/test-logic.js`.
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
- Background sync every 30 minutes (Windows scheduled task, `sync.ps1 -Auto`): phone edits -> workbook -> build -> publish -> read reviewers (24 min) -> work record.
- For Subject Area, Topic, Subtopic and Type, a phone edit is written even when the workbook no longer matches its recorded "was" value; other fields still refuse. (tools.md 2026-11-12)
- Classifier: card type may be written by the program when sure; topic and subtopic are never written without John's Y/K in SUGGESTIONS.xlsx.
- The reading program skips `_READ`, `DONE`, `_DUPLICATES`, `LOOKSFAM`, `_work_tmp`, `_SET ASIDE - TEXTBOOKS`, `Reference Books & Reviewers` (config `intake-config.json`).

## Writing
- Chat replies: plain language, no internal shorthand. Study material: professor register, no gimmick headers; generated content is never self-aware about its sources or the project.

## Screen layout (2026-11-14, edit list batch A)
- Bottom bar: Today, Library, Review, Drill, Cards. Review holds only Reviewers and Lesson drills. Cards holds the review sets and the card browser (the outline and source trees open from there). Custom drill sets stay on Drill; lesson drills are on Review.
- Reviewers on the Review tab = reviewers in the vault plus every note in `PROJECT\PIPE TUTOR` (read by `tools\build-data.js`).
- Anything worth returning to calls `QBUI.recent({kind, title, hash})` when it is opened; Today lists the newest five.
- Long lists are grouped in blocks that fold, with a Sort control on each list.
