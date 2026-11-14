---
name: article-page-creator
description: Build one extensive, Wikipedia-style article page per subject area from a curriculum source, a question-bank taxonomy slice, and reference textbook tables of contents. Use when the user wants "an article page for a subject", "the primer overhaul pages", "a subject-area page like Wikipedia", or wants byte-size/trick notes replaced with real explanatory articles. Output is a single markdown file per subject area with a lead, H2 sections, H3/H4 subsections, LaTeX math, Obsidian callouts, and stable heading anchors, verified by a deterministic linter. Supports savepoint/resume so a page can be written across sessions, supplementary areas beyond the bank's taxonomy, and batch production runs.
---

# Article Page Creator

Turn a subject area of a question bank into ONE extensive article page — the kind of
page a reader could sit with and actually learn from, structured like a Wikipedia
article or a book chapter, not a pile of byte-size reminder notes. The writer's
stance is a tutor's: you genuinely want the reader to understand, so you explain,
show worked examples, and give the reader time to breathe. Never rush.

This version incorporates the lessons of a 41-article production run; the rules
below that cite a failure mode earned their place the expensive way.

## Why this skill exists

Topic/subtopic stub notes fail readers in two ways: they fragment one coherent
subject into dozens of disconnected screens, and they degenerate into "tricks"
(shortcut reminders for one problem pattern) that cannot be understood without the
context they omit. A single navigable article page fixes both. Tricks and shortcuts
MAY appear, but only inside a full explanation of the concept they abbreviate.

## RULE ZERO: the page is never self-aware

The page must not present itself, its structure, or its production context. All of
that is metadata — it lives in the manifest, never in the output. Banned in page
text (linter-enforced): references to the artifact ("this page", "this article",
"this section", "the sections below", "the subsections", "later in this page", "as
noted above"); production context (the question bank, tagging, the taxonomy,
coverage decisions); framing devices ("The official course description reads:").
Weave facts in as facts; source attribution is one italic footer line at the end.

Test each paragraph: would it appear in a printed textbook chapter? If it only
makes sense inside the project, cut it. Production experience: the linter catches
roughly one slip per three articles even from a careful writer — run it, always.

## Inputs (gather ALL before writing)

1. **Curriculum description** — the official course description for the area.
   Check the AUTHORITATIVE subject list (a master topic index) before writing —
   do not merge or split subject areas on your own; one production incident came
   from an outline that had silently diverged from the master index.
2. **Taxonomy slice** — every topic and subtopic filed under the area, with
   question counts, exported to JSON for the linter. Coverage contract: every
   topic maps to an H2, every subtopic to a heading at some level or a declared
   merge. Headings become the reader's navigation tree — name them accordingly.
3. **Question stems** — read (never cite) the actual stems; they set which
   concepts each section must explain and how deep.
4. **Reference tables of contents** — a standard textbook ToC as the section
   skeleton; graft the bank's topics onto it.
5. **Exam context** — the licensure exam served, weights, passing rules, question
   style — woven into the lead as facts about the exam.

## Page structure (fixed)

    # Subject Area name                     [H1, exactly one]
    Lead: 3-6 paragraphs, no heading
    ## Section title                        [one per bank topic + skeleton extras]
    ### Subsection title                    [one per bank subtopic + extras]
    #### Sub-subsection title               [clusters too specific for H3]
    ## Further study                        [books + video channels, annotated]
    *Source footer line*                    [single italic line]

**The lead**: what the subject IS, then global-to-local context — origins, use in
the world, the country setting, the exam. Extensive is the goal, padding is not.

**Cross-reference hatnotes**: when an area's bank coverage is narrower than its
course title (the course teaches mechanics but the bank filed only its
units questions there), say so in the lead the way an encyclopedia would — state
the course's true span and point each part to the page that treats it, using
wikilinks to the sibling articles. Readers must never open a page expecting
content that lives elsewhere without being told where.

## Voice and pacing (the tutor's register)

1. **Professor's register.** Measured, direct, explaining why through physical and
   logical reasoning. No personification, no consumer-life metaphors, no gimmick
   headers. Comparisons only when they carry real explanatory weight.
2. **One idea per paragraph, short paragraphs.** Dense fact-chains read as rushing.
3. **Bullets for enumerations** — three or more parallel items become a list.
4. **Formula catalogs are lists with display math** — never describe a formula in
   words and withhold it.
5. **Worked examples**: at least one `[!example]` callout per major section,
   statement to answer with steps, of the kind the exam actually asks.
6. **Bold the load-bearing phrases**; **define terms on the spot**.

### Worked-example integrity

Verify every example's arithmetic BEFORE writing it into the page, and never leave
self-correcting narration in the content ("too large — recheck", "recompute:",
mid-example course changes). A reader watching the author fumble loses trust
instantly, and one production draft shipped exactly that fumble. If the numbers
fight back, fix the numbers offstage and present only the clean computation.
Deliberate teaching of error-checking ("an answer outside 75-90% flags a slip") is
different and welcome — that is the tutor warning the student, not the author
correcting himself. The linter WARNs on fumble markers as a backstop.

## Word budget

The linter's floor is 1,500 words. Plan first drafts at **1,600+**: production
experience shows short-first-draft pages cost two to four expansion rounds each,
and math-heavy pages count fewer words than their visual length suggests (a
display equation is one "word" of prose credit for a paragraph of content).
Depth follows question counts — heavyweight areas run 2,500-3,500 words — but no
area goes below the floor; small areas earn their length through worked examples
and the practical-context sections that recognition-heavy subjects support.

## Math display and TeX hazards

Obsidian conventions: inline single-dollar math, display double-dollar blocks.
Every equation beyond two symbols goes in math delimiters — no ASCII sqrt() or
x^2/3. Hazards that produced real rendering bugs:

- **Superscripts need a base**: bare `^\circ API` is a KaTeX error — write
  `{}^\circ API`.
- **Middle-dot in units**: `\text{kJ/kmol·K}` ERRORS in KaTeX (no such text-mode
  glyph) and — with throwOnError:false — prints the token in RED rather than
  throwing, so an error-class check misses it. Write `\text{kJ/kmol}\cdot\text{K}`.
- **Currency**: the peso sign `₱` has no KaTeX glyph and renders blank inside math.
  Keep `₱` for prose; inside `$...$` write `PHP`. The app's renderer normalizes both
  as a safety net, but clean source is portable.
- **Verify visually, not just by error class**: KaTeX's soft-fail prints bad tokens
  in red (`color:#cc0000`) with NO `.katex-error` class. A render sweep must scan for
  the red fallback, not only the error class — the middle-dot and peso bugs both
  slipped a class-only check.
- **Writing TeX through Python**: non-raw string literals corrupt `\f` and `\b`
  into form-feed and backspace (destroying \frac and \bar invisibly). Author TeX
  via shell heredocs or Python raw strings only, and scan output for \x0c/\x08
  control characters after any programmatic patch.
- **Display math inside callouts** may wrap onto `> ` continuation lines; a
  compliant renderer strips the markers, but keeping display blocks single-line
  inside callouts is the portable habit.

## Callout vocabulary (Obsidian syntax)

    > [!summary]  core idea opening a major section
    > [!example]  worked problem, statement to answer
    > [!info]     jargon decoder / definition box
    > [!tip]      technique that saves time
    > [!warning]  costly mistake or classic trap
    > [!important] the why behind a key move
    > [!question] theory check
    > [!note]     aside

Several per major section, not one per page.

## Coverage merges (map.json)

Bank subtopic names rarely match good heading names exactly, and the linter's
fuzzy matcher (half the name's tokens) misses legitimate coverage. This is
normal: write the area's `map.json` declaring subtopic-to-heading merges
proactively at skeleton time rather than reactively after a lint failure —
production averaged two to four merges per multi-topic area.

## Supplementary areas

Areas can exist beyond the question bank's taxonomy (added after a benchmark
curriculum cross-reference, for instance). Pattern: write the article normally;
give it an empty-topics slice (`{"area": NAME, "topics": []}`) so the linter's
coverage contract is vacuously satisfied while every other check still applies;
close with a footer noting the supplementary scope; and register the area in the
app's supplement list rather than the tagging taxonomy — the taxonomy is the
tagging tools' closed vocabulary and must not grow display-only entries.

## Savepoint / resume and batch production

For a single long page, maintain `drafts/AREA.state.json` (skeleton, done, next,
research notes) and write sections incrementally; delete — or on mounts that
forbid deletion, overwrite with a COMPLETE stub — once the linter passes.

For batch runs across many areas, the tested cadence: slice → overview → write →
lint → merges → retire the area's superseded notes to an archive folder → and
**bank every two articles** (rebuild the data bundle, run the full test suite,
update the manifest). Banking limits how much a crash, mount stall, or session
end can cost; a production run survived two environment resets losing nothing.

## Procedure

1. Collect inputs 1-5; export the slice JSON.
2. Draft the skeleton with topic mappings; write map.json for foreseeable merges.
3. Write lead and sections at tutor pace, 1,600+ words planned, arithmetic
   verified before each example lands.
4. Append Further study (3-6 books, 3-6 channels, one line each) and the footer.
5. Run `scripts/article_lint.py` (see its usage notes). Fix every FAIL; resolve
   or justify WARNs.
6. Record in `articles-manifest.json`; retire superseded notes; bank on cadence.

## Linter contract (scripts/article_lint.py)

FAILs: missing/multiple H1; duplicate headings; unmapped taxonomy topic or
subtopic (map.json may declare merges); under 1,500 words; missing Further
study; question-bank citations; self-awareness phrases.
WARNs: thin sections (<120 words); headings >70 chars; zero callouts; zero
display math; zero worked examples; example-fumble markers ("recompute",
"recheck", mid-example self-correction).

## Reuse

Project-agnostic: any question bank with a subject-topic-subtopic taxonomy and a
curriculum source drives it. Exam context, citation regex, callout set, and the
supplement mechanism are parameters, not assumptions.
