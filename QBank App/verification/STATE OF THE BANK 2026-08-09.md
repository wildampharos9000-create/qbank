# State of the bank — 9 August 2026

The single page to read first. Everything else in this folder is a record of how it got here.

---

## Where the bank stands

| | Cards | |
|---|---:|---|
| **CONFIRMED** — the fact itself was checked | **7,938** | 92.9 % of the deck |
| **UNCHECKED** — faithful to a named source; the source is the authority | **608** | 7.1 % |
| **Deck total** | **8,546** | every one of them is dealt |
| `_QUARANTINE` sheet — cannot be studied from | 17 | not dealt, not deleted |

**Nothing in the deck is hidden any more.** Every card the app holds is either fact-verified or
faithfully copied, and the 215 whose printed key is wrong carry a warning, the corrected answer,
and the reasoning — all three shown the moment the answer is revealed.

**Every recomputed card has a written solution.** 1,608 of 1,608, each pointing at a file that
genuinely discusses it, checked by opening the file rather than by trusting the pointer.

---

## How to read a card

| Column | What it means |
|---|---|
| `Status` | The only trust field. `CONFIRMED` / `UNCHECKED`. Never inferred from prose. |
| `Basis` | Why, in one line, opening with an evidence grade in square brackets. |
| `Flag` | A warning, in the fixed form `<WARNING> - see MY NOTES`, on cards whose printed key is wrong. Empty on a card with nothing wrong with it. |
| `Correction` | The corrected answer, stated on its own line. The app renders it in a boxed warning under the answer. |
| `MY NOTES` | The reasoning: why the printed key fails and how to see it. |

The seven warnings in use: `KEY WRONG AS PRINTED`, `KEY DISPUTED`, `SOURCE DEFECTIVE`,
`STEM DAMAGED`, `STEM VALUE WRONG`, `SOURCES DISAGREE`, `DUPLICATE OPTION IN SOURCE`.

---

## The workbook

`MASTER Question Bank.xlsx` — two sheets.

- **`Questions`** — the deck. 8,546 rows, 22 columns (a `Correction` column was added 9 August).
  Edits made in the app are exported as JSON and written back here with
  `tools/apply_card_edits.py`; the app never writes the workbook itself.
- **`_QUARANTINE`** — 17 cards whose source is broken beyond repair. Each row keeps its source
  reference and a written record of what was tried.

**Any sheet whose name starts with `_` is workbook-only.** The app parser (`web/js/parser.js`) and
the audit (`tools/qbank_audit.py`) both skip it. That is the mechanism that keeps a quarantined
card out of the deck; do not rename the sheet without changing both.

---

## The closing sequence, in order

Run all six after any change to the workbook. The pass is not finished until every one passes.

```
python3 "QBank App/tools/qbank_lint.py"            # 0 hard violations, PASS
cd "QBank App" && node tools/build-data.js         # WROTE 8546 questions
cp web/data/bank.json android/app/src/main/assets/data/bank.json
cp web/data/bank.json android/app/src/main/assets/www/data/bank.json
md5sum <the three bank.json copies>                # must be one hash
node tools/test-logic.js                           # ALL TESTS PASSED
node tools/test-ui.js                              # ALL UI TESTS PASSED (needs jsdom)
```

If a solutions file was edited, run `verification/_work/repoint.py` first — it clears every
pointer and rewrites only the true ones.

---

## The tools, and what each is for

In `QBank App/tools/`:

| | |
|---|---|
| `qbank_audit.py` | the deterministic defect scan; skips `_` sheets |
| `qbank_lint.py` | the closing gate; fails on any CONFIRMED row the audit still flags hard |
| `build-data.js` | workbook → app data |
| `test-logic.js` | scheduler, search, filters, option shuffling, and the invariant that the deck holds no unknown cards |
| `test-ui.js` | the screens themselves, driven through jsdom |
| `coltext.py` | column-aware page text — the fix for the two-column trap |
| `reextract.py` | splits a column into the items the reviewer printed |
| `parse_item.py` | splits an item into stem, options and key |
| `srcmap.py` | `Source` cell → path on disk |
| `quarantine.py` | moves undealable cards out of the deck |
| `apply_card_edits.py` | writes app edits back into the workbook, with refusals and warnings |
| `outline_sync.py` | registers new topics in `TOPIC OUTLINE.md` and refreshes its counts |

In `QBank App/verification/_work/`: `repoint.py` (solution pointers), `append_pdf.py` (append to
the solutions PDF — **append only, never rebuild**), and the session's proposal and apply scripts.

---

## The solutions record

`ME_Board_Computational_Solutions.pdf` — **240 pages**. Built by appending only; the original
pages have never been rebuilt, and each append is verified by comparing the text of every prior
page against a backup.

Eleven markdown files in `verification/solutions/` are the editable source. The PDF is the durable
cumulative record.

---

## Editing a card from inside the app

Open any card and choose **Edit this card**. Every field is editable — stem, options, key,
answer text, correction, subject area, topic, subtopic, type, status, basis, flag, notes,
source. The taxonomy fields offer the legal values for the subject area you have chosen, and
saving a topic the area does not own asks first.

The workbook stays the source of truth. An edit is stored on the device as an override laid
over the bundled bank, so it takes effect immediately — the card moves in the browse outline
and turns up in search under its new text — and it can be reverted to exactly what the
workbook says. Settings lists everything edited and exports it as JSON.

To make edits permanent:

```
python3 "QBank App/tools/apply_card_edits.py" qbank-card-edits-<date>.json           # dry run
python3 "QBank App/tools/apply_card_edits.py" qbank-card-edits-<date>.json --write
python3 "QBank App/tools/outline_sync.py" --write     # only if a new topic was used
```

**A topic or subtopic you invent in the app is created under the subject area you chose** — it
does not fall back to "Other / untagged". But the outline is the closed vocabulary the topic check
reads, so a new topic has to be registered in it with `outline_sync.py`, or every card filed under
it reads as a leak. `apply_card_edits.py` says so when it sees one.

It refuses rather than guessing: an unknown card, a field that is not editable, a Status
outside the three, an Answer that is not A–D, or an edit whose recorded "was" no longer
matches the workbook — meaning the row changed underneath it. It warns about a topic that
its subject area does not own, an emptied stem, or an option set cleared while a key remains.
Then run the closing sequence.

---

## What is deliberately still open

**Two cards have no printed key and no correct option** — `PIPE Bank 3334` (diesel flash point,
ASTM D975 sets a MINIMUM of 52 °C) and `PIPE Bank 3373` (spark plug voltage, 5,000–25,000 V).
Both now carry the real figure as their answer text plus a warning and a correction, so they teach
something rather than showing a blank. No option letter is recorded, because none is right.

**The 17 quarantined cards** need the printed book in hand. Nothing else will move them.

**199 stems still start mid-sentence, and 168 of those are the reviewer's own wording.**
All 372 were re-read against their sources on 9 August: 164 had genuinely lost their opening
and it was restored verbatim, 168 are printed exactly that way by the reviewer and are
flagged `STEM AS THE SOURCE PRINTS IT`, and 40 could not be read confidently and say so in
their Basis.

**The twin disagreements are settled.** The audit had reported 25, which were 14 distinct
questions, and most were not disagreements at all — the two copies carry different option
sets, so the same answer wears a different letter. Seven cards were given a warning and a
correction; the check itself was fixed so it stops reporting the rest.

**Topic tagging is internally consistent, but not verified correct.** Every card's Topic does
belong to its Subject Area — checked directly against `TOPIC OUTLINE.md`. That is a narrower claim
than it sounds, and an earlier version of this page overstated it: it says the pair is legal, not
that the pair is right for the question. **86 cards are filed in a mathematics subject area, come
from a PIPE reviewer, and contain no mathematical language at all** — thermodynamics and chemistry
definitions sitting under "Algebra & equations" or "Differential calculus". They are listed in
`REVIEW - maths-tagged cards with no maths 2026-08-11.md` for re-filing in the app.

The audit's own topic check was separately wrong until 9 August: it compared each topic's majority
*source group* against the card's source group, which flags the bank's deliberate dual-axis design
and reported 343 false leaks. `qbank_audit.py` now takes the outline and checks topic against
subject area, and `qbank_lint.py` passes it through.

**215 cards carry a `Correction` as well as a warning.** The printed key stays as the source has
it and the corrected answer sits beside it, so the card teaches both the fact and the defect.

**Option order is shuffled at deal time.** In `PIPE Bank 1-2399`, cards 500–799 keyed A on 201 of
300 because the source printed the correct option first; after shuffling that is 88 of 300. Each
card keeps the same shuffle every time you meet it, so a review stays consistent; Settings has a
toggle and a Reshuffle button. The workbook is untouched — the shuffle is a presentation concern
and the data has to stay faithful to the source. When the answer is revealed the app names the
letter you are looking at and the letter the source printed, because the solutions refer to the
latter.
