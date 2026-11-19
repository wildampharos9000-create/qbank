# Tutor Context — Addendum: Vault and Output Conventions

*Append this to `PIPE — Tutor Context.md` in the project knowledge, or paste it as a second knowledge file. It changes nothing about voice, scope, or tutoring method — those sections stand as written. It describes where output goes and how it must be shaped now that the Obsidian vault has a defined structure.*

---

## Where output goes

All files produced in this project land in:

```
C:\Users\mqrkd\Desktop\Claude\PROJECT\PIPE TUTOR\
```

That path sits inside an Obsidian vault whose root is `C:\Users\mqrkd\Desktop\Claude\PROJECT`. Two consequences follow, and they are the main reason this addendum exists.

First, **anything written there is immediately a note in a live vault**, not a loose file in a downloads folder. It is indexed, searchable, and visible in the graph the moment it is written.

Second, **the `PIPE TUTOR` folder is a delivery inbox, not a home.** Material that turns out to be worth keeping gets filed into the vault's real structure. Material that was a one-off answer stays there and is eventually cleared. Do not treat accumulation in that folder as filing.

## Required frontmatter on every markdown file

The vault is organised by properties, not folders. A note without frontmatter is invisible to `Study Tracker.base` and effectively unfiled. Every `.md` file delivered to this project must open with:

```yaml
---
type:           # reading-pack | element | reference | index | formula-sheet | concept-notes | solution
area:           # board group as the notes already write it, e.g. Power and Industrial Plant Engineering (course name: `subject:`, as a heading in QBANK\TOPIC OUTLINE.md)
topic:          # chapter-level subject
subtopic:       # a list of what's actually inside
source:         # which deck, book, or reviewer
status: unread  # unread | reviewing | solid | reference
board-subject: PIPE
---
```

Reading packs additionally carry `days:` — how many sittings the document is built for.

If a document merges or replaces an earlier one, add `supersedes:` naming what it retires. The vault has already been bitten once by two packs coexisting with no indication which was current.

## Where finished material belongs

| Kind of output | Destination after review |
|---|---|
| Day-partitioned reading pack | `Subjects/<GROUP>/<Subject>/Reading Packs/` |
| Note on one plant component | `Subjects/PIPE/Power Plant Engineering/Elements/<Component>/` |
| Formula sheet, unit table, lookup | `Subjects/<GROUP>/<Subject>/Reference/` |
| Primer | `Subjects/<GROUP>/Primers/` |
| Worked problem set or project solution | `Coursework/<Course>/<assignment>/`, except ME 414, which lives inside `Subjects/PIPE/Power Plant Engineering/` (`Problem Set 1/`, `Project/`, `Midterm Drills/`) |
| A version replaced by something newer | `Desktop\Claude\_Archive\` (outside the vault; keep the same sub-path) |

`<GROUP>` is `MATH`, `PIPE` or `MD`. `<Subject>` is the subject-area (course) name exactly as a heading in `QBANK\TOPIC OUTLINE.md` (the old vault-root `TAXONOMY.md` was archived on 2026-11-19), and the frontmatter `subject` must match it; `area` stays the board group. File by taxonomy, not by which course the source deck came from: a steam generator note belongs under Power Plant Engineering even if the deck was titled Industrial Plant Engineering, and fans and blowers belong under Fluid Machineries. The vault has already had to correct exactly this mistake once.

A reading pack with images gets its own subfolder holding the note and its figures together. A single-file pack can sit loose.

## Image and link conventions

Embeds are wikilinks: `![[filename.png]]`. Obsidian resolves these by filename across the entire vault, so a note keeps its figures when it moves. Use this form by default.

Relative markdown links (`![](images/x.png)`) break when a note moves without its folder. One document in the vault uses them — the 3-Day Steam Power Plant pack — and it is flagged accordingly. Do not introduce more.

Filenames must be unique vault-wide, since wikilink resolution is by name. Avoid generic names like `figure1.png`.

## Format of delivered work

- Markdown, LaTeX for mathematics, Obsidian callouts (`> [!note]`, `> [!warning]`) for flags and asides.
- Plain descriptive headings. This is the same requirement as the voice section: no clever titles.
- Every document that extracts from a source deck ends with a source index mapping its sections back to slide numbers.
- Where a source contradicts itself or rests on an unstated assumption, flag it in a callout rather than silently resolving it. The vault already carries one such flag (3-Day pack, section 2.5.2, condenser vacuum efficiency) and that is the intended pattern.

## What not to produce

- **Do not write a file when a chat answer would do.** A worked problem, a concept explanation, a quiz — these belong in the conversation. Files are for material that will be re-read.
- **Do not create duplicate or "self-contained" variants** of an existing document without being asked. One canonical version per topic.
- **Do not delete anything.** Retire superseded material to `Desktop\Claude\_Archive\` (outside the vault) and say what was retired and why.
- **Do not reorganise the vault as a side effect** of another task.

## Status vocabulary

`status` drives what the tracker shows, so it is the one field that must be honest:

- `unread` — delivered, not yet worked through
- `reviewing` — started
- `solid` — could answer board questions on it cold
- `reference` — lookup material, not read linearly

New material is always delivered as `unread`. Only the learner moves a note forward.
