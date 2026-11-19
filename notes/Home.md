---
type: index
topic: Vault Home
status: reference
---

# Home

> [!tip] Start here
> New to this setup, or forgot how it works? [[How To Use This Vault]].
> [[Study Tracker.base|Study Tracker]] is the filterable view of every note. This page is the hand-written map.
> [[Scratchpad]] is disposable working space.

## Subjects

Three folders under `Subjects/`, one per board group. Each holds its subjects and a `Primers/` folder of weekly study notes.

| Group | Folder | Entry points |
|---|---|---|
| I | `Subjects/Mathematics/` | subject folders; no index note yet |
| II | `Subjects/Power and Industrial Plant Engineering/` | [[PPE Index\|Power Plant Engineering]] |
| III | `Subjects/Machine design/` | [[MD Index\|Machine Design]] |

- [[Primers - Home]] — the weekly primers across all three groups. The Week 1 notes are outdated and are not a current entry point.
- [[ME BOARDS - Master Topic Index]] — the ladder every folder name follows

Inside a subject: `Course Overview`, `<Subject> - Topic List`, and a `Topics/` folder of question-bank cross-reference notes. Power Plant Engineering additionally has `Reading Packs/`, `Elements/` and `Reference/`. Thermodynamics 1 and 2 call their cross-reference folder `QBANK data/` rather than `Topics/`.

## Coursework

- `Coursework/` — graded deliverables and the non-board courses: labs, OJT, electives, Project Study, Methods of Research
- ME 414 is the exception and lives inside `Subjects/Power and Industrial Plant Engineering/Power Plant Engineering/` as the Case 4/8 project and midterm drills (Problem Set 1 and the printed PDFs moved to `_Archive` on 2026-11-19)

## How this vault is organised

**Subjects** hold study material built for the board exam. **Coursework** holds graded deliverables for a specific class. The same topic can appear in both: the ME 414 lecture decks produced the IPE reading packs, but the problem sets stay under Coursework.

**Frontmatter is the filing system, not folders.** Every note carries `type`, `area`, `topic`, `subtopic`, `status`, `board-subject`. Folders are for navigation; the properties are what the Study Tracker filters on. When you add a note, use a template from `_templates/` so the fields exist.

`status` values: `unread` → `reviewing` → `solid`, or `reference` for lookup material.

`board-subject` values: `MATH`, `PIPE`, `MD`. The tracker reads this first and only falls back to the folder name, so a correctly tagged note is grouped right wherever it sits.

## Utility folders

| Folder | Purpose |
|---|---|
| `_templates/` | Reading Pack, Plant Element and Subject skeletons |
| (none) | Old versions and source PDFs are kept outside the vault: `Desktop\Claude\_Archive` and `Desktop\Claude\SOURCES\Reference` |
| `PIPE TUTOR/` | Delivery inbox for the tutor project; file things out of it, don't let it accumulate |
| `TaskNotes/` | Plugin-managed; task and calendar views |
| `Personal/` | Non-engineering notes |
