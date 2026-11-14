# Topic Tagging (closed-list, checked)

Classify each question into `Topic` (and `Subtopic`) so the app's course-outline
browse is trustworthy. The failure this prevents: a sewage question filed under
"Differential equations", or a spring factor-of-safety question under "Fire
protection". Those happen when tags are assigned as free text by content similarity
with no guardrail. The guardrail here is a **closed list per subject**.

## The rules: subject is fixed, the taxonomy is EXTENSIBLE

1. **The topic must belong to the card's SUBJECT AREA — not to the document it came
   from.** These are two different axes and confusing them is the classic error here.
   A bank is normally *sourced* by document and *filed* by discipline, and a card can
   legitimately come from one reviewer while belonging to another subject: a chemistry
   question printed in a power-plant reviewer is filed under chemistry. Any check that
   compares a topic against the card's source document will flag every one of those and
   drown the real errors. **Check topic against subject area. Never against source.**

   Within that, the subject area is fixed: tag by CONTENT, but choose only from the
   topics that subject area actually owns.

2. **Prefer an existing topic/subtopic** from `topic_vocab.json`.

3. **If nothing fits, EXTEND the taxonomy — do not force-fit or dump in "General".**
   - No subtopic fits under the right topic? **Create a new, specific subtopic** under
     that topic (a short descriptive name). Never leave the subtopic blank and never
     use "General" as a dumping ground when a real subtopic is describable.
   - No topic fits under the right subject? **Create a new topic** under that subject,
     then REGISTER it: add it to `topic_vocab.json` under the correct subject so the
     checker stays authoritative. New topics should be rare; new subtopics are normal.
   - Extension only ever adds a child under an EXISTING parent in the correct subject.
     It never creates a new subject and never moves an item across subjects.

"General" is a valid bucket only for items that genuinely have no more specific
subtopic (a true catch-all definition). If you can name what the item is about, that
name is the subtopic.

## Workflow

**Step 0 - Build the controlled vocabulary (once).**
```
python3 scripts/topic_vocab.py "FOLDER-with-TAXONOMY-and-TOPIC-OUTLINE" --out topic_vocab.json
```
This reads the human-authored taxonomy (its top-level groups map to the subject areas) and
emits `topic_vocab.json`: for each subject, the allowed topics and their subtopics. This is
authoritative — it is NOT derived from the current (possibly wrong) tags, so it can't
inherit their errors. If it reports UNMAPPED courses, add them to `OVERRIDES` at the
top of the script and re-run.

**Step 1 - Find what needs tagging.**
```
python3 scripts/topic_check.py "WORKBOOK-FOLDER" --vocab topic_vocab.json
```
Writes `topic-check.json`. Verdicts per row: `OK`, `WRONG_SUBJECT` (hard error —
topic belongs to another subject), `UNKNOWN_TOPIC` (not in any list — a name variant
or off-list), `PENDING` (blank / `Unclassified (pending re-tag)`). Re-tag every row
that is not `OK`.

**Step 2 - Classify from the closed list, one subject at a time.**
For each row to fix, read the QUESTION, then choose the single best topic **from that
subject's list in `topic_vocab.json`** — you may not type a topic that is not on the
list. Then choose the best subtopic under that topic (or leave subtopic blank if none
fits). Write `Topic` and `Subtopic`. Guidance:
- Classify by what the question TESTS, not by a surface word. "Most of the bacteria in
  sewage are..." tests wastewater knowledge and belongs under the plant-utilities topic,
  regardless of the word "bacteria" pointing at biology.
- If two topics fit, pick the more specific. If genuinely none fit, use the subject's
  closest general topic and note it; do not invent a new topic name.
- Do numeric batches: pull the sheet to JSON, propose `{row: [topic, subtopic]}`, and
  apply with a script — but validate every proposed topic against the closed list
  BEFORE writing (reject anything not in the subject's list).

**Step 3 - Check to close. Not done until WRONG_SUBJECT = 0.**
```
python3 scripts/topic_check.py "WORKBOOK-FOLDER" --vocab topic_vocab.json
```
Must report `WRONG_SUBJECT: 0`. `PENDING` should trend to 0 as you tag. `UNKNOWN_TOPIC`
should be 0 (any left are name typos — fix the tag to match the vocabulary exactly).

## Make the automated check test the right thing

A deterministic audit that reports a topic "leak" is only useful if it is comparing the
topic against the subject area. If it has no authoritative subject→topic map it will fall
back to inferring where a topic "usually" lives from how it is used, and then every
legitimate cross-axis tag reads as an error.

That failure is easy to spot: the leak count is large, stable, and every example looks
*correct* when you read the card. Before re-tagging anything on the strength of such a
report, test the real property yourself:

> for each card, is `Topic` in the set of topics its `Subject Area` owns?

If that count is zero, the data is fine and **the check is what needs fixing**. Pass the
authoritative outline into the audit and have it compare against the subject area. Re-tagging
correctly-tagged cards to satisfy a broken check corrupts the taxonomy, and it is the kind of
damage nobody notices until a reader opens a wrong-shaped course.

## Notes for this project

The bank is `MASTER Question Bank.xlsx`, sheet `Questions`, 8,546 rows. Its source groups
are MATH / MD / PIPE and its 40 subject areas live in `TOPIC OUTLINE.md`; the two axes are
independent, which is exactly the distinction rule 1 is about.

- Topic and Subtopic are populated on every row and every Topic belongs to its Subject
  Area; the tagging pass is complete. Re-check with the query above before assuming a
  reported leak is real.
- The bank's Topic values follow `TOPIC OUTLINE.md` naming; the vocabulary builder
  uses those names so tags match the app's course-outline tree exactly.
- MATH tags were ~72% scrambled by an early pass and were rebuilt wholesale from the
  closed list. Keys and answers were never affected — only the topic column was.
- Re-tagging only touches `Topic` / `Subtopic`. Never change `Question`, options,
  `Answer`, `Flag`, `MY NOTES` or `Correction` here — those belong to the
  answer-verification skill, and `Flag`/`MY NOTES`/`Correction` carry the warnings that
  stand between a reader and a wrong answer.
- On 2026-08-09 the audit reported 343 TOPIC_LEAK findings and every one was false: it had
  been comparing each topic's majority SOURCE GROUP against the card's source group. The
  real property - topic within subject area - measured zero. `qbank_audit.py` now takes the
  outline and checks the right thing; `qbank_lint.py` must pass it through, or the fallback
  heuristic silently returns.
- After a re-tag, rebuild the app bundle: `node QBank App/tools/build-data.js "SOURCE-FOLDER"`.

## Authority of the subject-area list (added after the General Mathematics incident)

The vault's Master Topic Index is the single authority on WHICH subject areas exist
and which topics belong to each course. The tagging outline (TOPIC OUTLINE.md) must
mirror it, never lead it: one production incident lumped five precalculus topics
under Calculus 1 because a regenerated outline had silently diverged from the master
index's General Mathematics split, and the error surfaced only when a reader opened
the wrong-shaped course. Before any re-tag or outline regeneration, diff the
outline's course list against the master index and reconcile toward the index.
Display-only areas (supplementary articles beyond the bank) must NOT enter the
outline at all — the outline is this skill's closed vocabulary, and padding it with
question-less areas corrupts the per-subject choice lists the checker enforces.
