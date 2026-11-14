---
name: primer-builder
description: >-
  Write a primer - a structured, self-sufficient study document (usually an
  Obsidian note tree) that makes a difficult source readable: a book chapter,
  reviewer, standard, lecture series, or taxonomy topic. Use when the user asks
  for "lecture material", a "primer", "study notes on" a named source, "make this
  book/chapter digestible", "notes like the 10 Rules of Casting vault", or
  wants reference material built for a topic before/alongside studying it. The
  output is a numbered hierarchy of linked notes with a Home page, per-folder
  index notes, jargon decoded inline, honest theory-vs-fact flags, and
  analogies - a document that teaches, not a summary that recaps.
---

# Primer Builder

A primer's job: a reader with the right prerequisites but NO exposure to the
source can read the primer FIRST and then find the source easy - or skip the
source entirely for review purposes. That goal drives every rule below. A
primer is not a summary (summaries compress for people who already read it),
not a paraphrase, and not an outline.

## Structure: numbered tree with indexes

- **Home note** at the root: what the source is, the one central idea, "how to
  read these notes", a start-here pointer, and a fully-linked table of
  contents mirroring the tree.
- **Central-concept note**: when one concept underpins everything (a theory, a
  law, a master equation), give it a standalone note at the root and link every
  mention of it there. Readers must be able to reach the load-bearing idea from
  anywhere in one click.
- **Numbered hierarchy**: `Unit N - Title/N.M Title.md`, deeper splits
  `N.M.K` in subfolders; every folder gets an `FOLDERNAME - Index.md` that says in
  plain language what its children are and how they fit together ("how the
  sections fit together" narrative, not a bare list).
- **Navigation**: every leaf ends with a Links section (previous / next /
  parent index); wiki-links use full paths where names could collide.

## Voice & content rules (what makes it a primer)

1. **Define terms on the spot.** Every term of art gets decoded at first use in
   a "Jargon decoder" box - never assume the reader will look it up.
2. **Explain, don't name-drop.** If the source cites an experiment, example, or
   case, tell the story and what it showed; a bare citation teaches nothing.
3. **Honest epistemics.** Distinguish established fact / standard practice from
   the author's framework or contested theory. Flag the latter explicitly in a
   recurring "Theory check" callout - state what is disputed and by whom. A
   primer that presents a framework as settled fact betrays the reader.
4. **One core idea per note**, stated up front in a summary callout ("The core
   idea" / "The rule in plain English") before any detail.
5. **Professor's register, not copywriter's.** Write as a professor lecturing:
   measured, direct, explaining *why* through physical or logical reasoning.
   Comparisons are welcome only when they carry real explanatory weight -
   standard textbook examples (the steering-wheel couple, the capstan), actual
   engineering practice (why compressors intercool), or the underlying
   principle restated concretely. NEVER use cutesy consumer-life metaphors,
   personification, or gimmick section headers ("the system's ID card",
   "equilibrium has flavors", "recall hooks") - shallow AI-flavored comparisons
   destroy the reader's trust faster than any error. Section headers are plain
   and descriptive.
6. **Bold the load-bearing phrases** so a re-reader can skim the bold text
   alone and recover the argument.
7. **Callouts as a working vocabulary** (Obsidian syntax): `[!summary]` core
   idea, `[!info] Jargon decoder`, `[!question] Theory check`, `[!quote]` the
   source's own words where the wording matters, `[!warning]` costly mistakes,
   `[!important]` the why behind a key move, `[!note]` asides.
8. **Keep the reader's trust**: nothing invented; where the source is silent or
   you add outside context, say so.

## Workflow

1. **Ingest & segment.** Read the source; find its real structure (argument
   structure, not necessarily chapter structure). Draft the tree: units ->
   notes -> subnotes, sized so each leaf carries ONE core idea (roughly 400-900
   words). Identify the central concept.
2. **Confirm the tree with the user** before drafting - show the numbered
   outline with one-line descriptions.
3. **Draft leaves bottom-up** following the voice rules; write the central-
   concept note early since everything links to it.
4. **Write index notes and Home last** - they narrate how the finished pieces
   fit.
5. **Link check**: no orphan notes, every wiki-link resolves, prev/next chains
   are complete, central concept reachable from every leaf.
6. **Review pass**: skim only the bold text per note - if the argument doesn't
   reconstruct, re-bold; verify each Theory check is placed where a claim is
   actually contested.

## Sizing guidance

A book chapter -> 1 unit with 4-8 leaves. A full book -> Home + central concept
+ one unit per chapter, built incrementally (deliver unit by unit; keep Home's
TOC marking what is "covered in full detail" so partial coverage is honest).
A taxonomy topic (e.g. one study-plan week) -> a mini-primer: index + 3-6
leaves along the topic's subtopics.

---

## Project profile - John's ME study system

- **Exemplar**: `Obsidian/OJT/10 RULES OF CASTING/` (Campbell's *Castings
  Practice*) - match its look and feel exactly: Home with emoji headers, the
  callout vocabulary above, Jargon decoder boxes, Theory check boxes, Links
  footer with arrows.
- **Vault**: primers for coursework live under
  `Obsidian/Mechanical Engineering/SEMESTER/COURSE/` beside that course's
  Topic List notes; standalone book primers live where their project lives
  (e.g. OJT).
- **Tie-in to the taxonomy**: when the primer covers a taxonomy node from
  `ME FILES V2/TAXONOMY.md`, name the notes after the node and link the
  course's topic note; question counts and drill references come from the
  Topic/Subtopic tags in the workbooks.
- **Voice calibration (John, 2026-07)**: he explicitly rejected shallow
  metaphor headers and consumer-life analogies ("very AI - too shallow. I need
  to read it like an actual professor"). Rule 5 above is the correction; when
  revising older primers, replace analogy callouts with physically-reasoned
  notes.
- **Study-plan use (2026 sem)**: a weekly mini-primer per study-plan topic is
  the "lecture material" John reads in the PIPE/MD daily blocks before working
  that topic's bank questions; sources are the reviewer PDFs/decks in
  `ME FILES V2/DONE/` plus standard references.

## Division of labor with article-page-creator (2026-07 update)

The in-app primer hub is now produced by the companion article-page-creator skill —
one extensive Wikipedia-style page per subject area, linter-verified. This skill
(primer-builder) remains the tool for OBSIDIAN VAULT primers: book and chapter
primers (the 10 Rules of Casting pattern), reviewer-source study trees, and any
numbered-note hierarchy meant for reading inside Obsidian. When the deliverable is
an app article page, hand off to article-page-creator; when it is a vault note
tree that digests a named source, this skill applies. The voice rules are shared
verbatim between the two — professor register, no shallow metaphors — and
article-page-creator adds a RULE ZERO (content never self-aware) that is equally
good practice here.
