---
name: topic-tagging
description: >-
  Assign or repair the Topic / Subtopic classification of a question bank against a
  fixed, authoritative taxonomy. Use when the user wants to "tag the questions by
  topic", "fix the topic column", "re-tag", "classify these questions", "why is this
  under the wrong subject", or after the audit reports TOPIC_LEAK / TOPIC_MISSING /
  TOPIC_PENDING. Works by having the model pick from a CLOSED per-subject list (never
  free text), and closes with a deterministic checker that rejects any topic that
  does not belong to the question's subject. Built to run correctly on a low
  model, because the legal choices are enumerated and the check is mechanical.
---

# Topic Tagging (closed-list, checked)

Classify each question into `Topic` (and `Subtopic`) so the app's course-outline
browse is trustworthy. The failure this prevents: a sewage question filed under
"Differential equations", or a spring factor-of-safety question under "Fire
protection". Those happen when tags are assigned as free text by content similarity
with no guardrail. The guardrail here is a **closed list per subject**.

## The rules: subject is fixed, the taxonomy is EXTENSIBLE

1. **Subject is fixed and never crossed.** A question's subject is the workbook it
   lives in (MATH / MD / PIPE). Tag it by CONTENT, but the topic you choose must
   belong to a subject — you never invent a cross-subject link. (A general-reviewer
   question about chemistry sitting in the PIPE bank is tagged `Chemistry`, which is
   a MATH-subject topic used by content — that is allowed and expected.)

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
This reads the human-authored taxonomy (GROUP I = MATH, II = PIPE, III = MD) and emits
`topic_vocab.json`: for each subject, the allowed topics and their subtopics. This is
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
  sewage are..." tests wastewater knowledge -> PIPE `Plant utilities & water systems`
  / `Sewage & waste`, regardless of the word "bacteria".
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

## Notes for this project
- MATH topic tags were ~72% scrambled by an earlier pass and were quarantined to
  `Unclassified (pending re-tag)` — MATH needs a full re-tag from the closed list.
  MATH keys/answers are fine; only the topic column is being rebuilt.
- The bank's Topic values follow `TOPIC OUTLINE.md` naming; the vocabulary builder
  uses those names so tags match the app's course-outline tree exactly.
- Re-tagging only touches `Topic` / `Subtopic`. Never change `Question`, options,
  `Answer`, or `Flag` here — that's the answer-verification skill's job.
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
