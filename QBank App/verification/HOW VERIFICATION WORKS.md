# How verification works

Replaces the daily-batch system as of 2026-07-28. Read this one page; ignore the older
run sheets, which are kept only for history.

## The three states

Every card carries a `Status` column holding exactly one word. Nothing else decides
trust, and no tool guesses trust by reading English prose any more.

| Status | Means | In the app |
|---|---|---|
| `CONFIRMED` | **The fact itself was checked.** Recomputed, cited to an external source, settled by definition, or the same question found in a second independent reviewer that agrees. | "fact verified", dealt normally |
| `UNCHECKED` | Faithfully copied from its source and traceable to a named page — but the source is the only authority behind it. The fact has not been verified. | "source only", dealt normally |
| `UNKNOWN` | No answer recorded, or an open dispute. | "no verified answer", **never dealt by default** |

The `Basis` column says in one line why the card holds its status. The old `Flag`
column is untouched and stays as history.

Current counts (2026-08-01, every card examined at least once):
**6,852 CONFIRMED, 139 UNCHECKED, 1,572 UNKNOWN** — 80% of the bank fact-verified.
There is no longer any card that nobody has looked at. The 139 still marked UNCHECKED were
each read and left there on purpose, with the reason written in `Basis`.

**Every card gets its own check.** Never sample a group and inherit the verdict across it.
On 2026-08-01, 188 cards were triaged in bulk by their reason tags with a single search
standing in for all of them; when they were then done one at a time, the first eight alone
produced three confirmations and two wrong keys. A shared tag tells you where to look. It
never tells you the answer.

**End every pass by diffing what you actually changed.** Compare each row's `Basis` against
the text it held at the start and count them. That check caught two rows where the right
reasoning had been written onto the wrong card by an apply-script prefix error — a silent
corruption nothing else would have found.

**`UNCHECKED` means "I could not verify this", never "I checked it and it is wrong."**
Those are different states and only the first is safe to deal. On 2026-08-01, 45 cards were
found sitting at UNCHECKED whose `Basis` already said the printed key was wrong or the text
unreadable — they were still being dealt. They are now UNKNOWN. Before leaving anything at
UNCHECKED, read the reason back: if it asserts a defect rather than an absence of evidence,
the card belongs in UNKNOWN.

The spreadsheet has text wrapping on for every cell, column widths set, the header row
frozen and filter arrows on. Keep all of that when writing to the file.
The computational layer is closed: every problem-solving row is fact-verified by
recomputation or carries a written reason it cannot be.

### Why CONFIRMED is a small number

It used to be 4,368. That number counted rows where the bank correctly copied its source —
which is worth knowing, but it is not the same as the answer being right. The reviewers
themselves print wrong keys 2–4% of the time, measured. So "matches the source" was quietly
being read as "is true", and that is the exact confusion this project exists to end.

`UNCHECKED` is therefore not a failure state. It means *traceable*: you can see the document
and page in one click. That is a long way from where this started, when half the bank
asserted things it could not show at all.

## Why the old system got so heavy

Trust state used to live as free English in the `Flag` column. Every tool had to guess
what a sentence meant by searching it for keywords, so a flag reading
`dupe conflict RESOLVED - verified` was read as "duplicate" and the card was dropped
from the deck. Each pass then wrote more prose to explain the last pass, and the prose
became the work. Seventeen cards were being hidden by that bug; eleven are now back.

Nothing here asks you to trust a label that has no evidence behind it. A card that has
not been checked now says so.

## The sweep method

Do not verify question by question. The bank records about 5,250 distinct source
strings, but they are only **82 real documents**, and all 82 are on disk in `DONE/`.
Verifying a document once clears every row that came from it.

    python3 "QBank App/tools/qbank_sweep.py" --plan            # what to do next
    python3 "QBank App/tools/qbank_sweep.py" --doc "<filename>"  # the rows from one document

`--plan` ranks documents by how many UNCHECKED rows a sweep would clear. The
concentration is heavy, which is what makes this finishable:

| Sweeps | UNCHECKED rows cleared |
|---|---|
| top 5 | 2,623 (62%) |
| top 10 | 3,437 (81%) |
| **top 12** | **3,637 (86%)** |
| top 20 | 4,054 (96%) |

The first five, in order: `MachineDesign-Elements (2).xlsx` (1,059), `listahan.xlsx`
(608), `IBONG TIRIRIT (PIPE 8).pdf` (433), `IBONG TIRIRIT (MDSP 3).pdf` (275),
`Elements.xlsx` (248).

## Running one sweep

1. `--doc "<filename>"` to list every row from that document.
2. Open the document itself, once.
3. Compare each row against what the document prints. This is transcription checking,
   not problem solving, so it goes fast.
4. Rows that match the printed key become `CONFIRMED`, `Basis` = the document and page.
5. Rows that disagree with the document become `UNKNOWN` with the disagreement named.
6. Rows the document has no key for stay `UNCHECKED`.

A sweep is finishable in one sitting and the whole document is settled at the end of it.
That is the difference from the daily batches, which scattered across many sources and
never closed anything out.

## Rules that do not bend

- **Never write question or option text.** If a row's options are unrecoverable, clear
  the cells. An honest blank beats a plausible invention.
- **Do not correct the source.** Typos and bad grammar stay exactly as printed.
- **No status without a basis.** `CONFIRMED` requires something checkable in `Basis`.
- **When a check trips on faithful source text, fix the check, not the data.**
- **The solution manuals are not authoritative.** Recompute first, compare second.
  Known errata are recorded in the repair report.
- **Do not trust the `Type` column to tell you what needs solving.** The IBONG PIPE pool
  carried 240 board problems under `Direct answer` / blank. Judge from the stem.
- **Run the linter and check the row count.** It now fails loudly on zero rows, but a pass
  line that does not say `8563 rows scanned` still means something is wrong.
- **A card can match its source perfectly and still be unanswerable.** Extraction sometimes
  drops the correct option, so the stored option set is missing the answer even though the
  transcription of what survived is faithful. Only a readable twin elsewhere in the bank
  catches this. Six such cards were found on 2026-07-31 (3174, 2769, 2360, 3189, 3343, 3165).
- **Spot-read your own cross-references before trusting them.** Twice now a written `Basis`
  has cited a card that does not say what the basis claims it says. A citation is only a
  receipt if the cited row was actually opened.

## Reading a `Basis` line

Every `CONFIRMED` row names its evidence in square brackets at the front, so the strength
of a claim can be seen without re-deriving it:

| Grade | Means |
|---|---|
| `[recomputed]` | worked through from the printed data |
| `[recomputed; one stem datum recovered - weaker]` | a missing stem value was fitted to the answer and came out clean — real but circumstantial |
| `[web-cited]`, `[ASHRAE ...]`, `[ASME ...]`, `[steam tables]` | checked against a named external authority |
| `[settled by definition]`, `[settled by theory]` | follows from the definition or the governing law |
| `[standard practice]`, `[shop-practice consensus (weaker)]` | professional convention, not derivable |
| anything ending `- weaker` | the claim holds but the evidence is indirect |

`UNCHECKED` and `UNKNOWN` rows carry the reason instead — what is truncated, what is
disputed, or what is corrupted and needs re-extraction from the source page.
