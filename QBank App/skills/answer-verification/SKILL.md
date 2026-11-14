---
name: answer-verification
description: >-
  Verify a multiple-choice question bank and flag every row by status, so it can
  be trusted for study. Use after questions are extracted into a spreadsheet, or
  when the user wants to "check the answers", "verify the answer key", "flag the
  questions", "find items with no answer", "solve the keyless ones", or clean a
  question-bank .xlsx. This HARDENED version runs a deterministic audit first,
  forbids marking anything "verified" without a written basis, gates verification
  behind stem-integrity and topic-sanity checks, and finishes with a mechanical
  linter that FAILS if any "verified" row still has an open defect. Built to run
  correctly even on a low-capability model, because the detection is done by
  scripts, not by judgement.
---

# Answer Verification (hardened)

Audit a question bank so the user can trust it. Every row ends with a `Flag`
describing its state; no answer is asserted without a basis; remaining gaps are
named honestly, never papered over. **A wrong answer silently shown as correct is
the worst outcome** - worse than an admitted "couldn't solve this one." Bias toward
marking uncertainty over guessing.

Schema (all sheets):

```
No. | Question | A | B | C | D | Answer | Answer text | Type | Flag | MY NOTES | Source | Orig Q# | Topic | Subtopic
```

## Why this version exists

An earlier pass wrote the token `FACT-CHECKED:` on ~38% of the bank **with nothing
after the colon** - a badge with no evidence. Corrupted stems (a question truncated
to "sewage is known as:") and cross-subject topic tags (a sewage item filed under
"Differential equations") sailed through wearing that badge. The lesson: *intent
isn't enough; verification has to be mechanically enforced.* This skill makes the
proof mandatory and checkable.

## THE IRON RULE

**"Verified" is a claim that requires a receipt.** A verification token is valid
only if it carries, in plain text, the basis for the claim:

- a **recomputation** (`RECOMPUTED: 4800/6400 x 360 = 270 deg`), or
- a **source** (`SOURCE-CONFIRMED: printed key p39`, `stem restored from <file> p<n>`), or
- a **cross-reference** (`CONFIRMED vs twin #722`), or
- a **stated definition/law** (`DEF: evaporator = HX where refrigerant boils`).

A bare `FACT-CHECKED:` with an empty reason is **forbidden** and is treated by the
tooling as UNVERIFIED. If you cannot write the receipt, the row is not verified.

## The workflow is tool-driven (this is what makes it model-proof)

Detection is mechanical. You (the model) only adjudicate the residue. Run the scripts
in `scripts/`; do not eyeball 8,000 rows.

**Step 0 - AUDIT FIRST. Never verify against an unaudited sheet.**
```
python3 scripts/qbank_audit.py "<workbook folder>" --out audit
```
This writes `audit/audit-findings.json` (per-row defect codes) and `audit/audit-report.md`.
Codes: `STEM_VALUE_ERR`, `STEM_TRUNC_HARD`, `STEM_TRUNC_SOFT`, `OPTION_BLEED`,
`MCQ_NO_KEY`, `FEW_OPTIONS`, `EMPTY_STAMP`, `NO_FLAG`, `TOPIC_MISSING`, `TOPIC_LEAK`,
`TOPIC_PENDING`, `DUP_CONFLICT`, `DUP`. **You may not mark any row verified until its
audit findings are resolved.** Work the findings list, not your intuition about which
rows "look fine."

**Step 1 - STEM GATE (precedes the answer, always).**
You cannot verify an answer to a question you cannot fully read.
- `STEM_VALUE_ERR` / `STEM_TRUNC_HARD` -> the stem is broken. Recover it from the
  source (`Source` column -> `pdftotext -layout -f <p> -l <p>`; rasterize with
  `pdftoppm` if the text is an image). If recovered, restore the stem and cite the
  page. If not recoverable, mark `CORRUPTED:` - **never** verify it.
- `STEM_TRUNC_SOFT` (stem starts mid-sentence: the extractor lost the opening) -> go
  to source and restore the opening. If the answer is already solved and only the
  stem is cosmetically clipped, you may keep the answer but note the stem is clipped.
  Real example: `#721 "sewage is known as:"` -> source gave `"The chemical most
  commonly used to speed sedimentation of sewage is known as:"`, key Lime confirmed.

**Step 2 - KEY GATE (the classic verification pass).**
- **Recompute every computational item from the stem.** Do not trust a keyed numeric.
  Show enough work to be auditable; write it in the token.
- **Corroborate theory items against 2-3 independent sources before CHANGING a key.**
- Correct wrong keys: update `Answer` AND `Answer text`, and record `KEY CHANGED X->Y
  - <reason>`. Solve keyless-but-solvable items: fill the answer and record
  `SOLVED -> X - <reason>`. Approximate-only -> `UNCERTAIN: <why>`. Flawed source ->
  `error`. `MCQ_NO_KEY` must end resolved, never left verified-with-no-answer.

**Step 3 - TOPIC GATE.**
`TOPIC_LEAK` (topic belongs to a different subject) and `TOPIC_MISSING` are NOT your
job to fix by hand here - hand them to the **topic-tagging** skill. But a row is not
"done" while it is mis-filed. If topic-tagging has not run, leave the flag noting the
mismatch; do not call it verified-and-classified.

**Step 4 - HONOR MY NOTES.** Treat anything in `MY NOTES` as an instruction. Resolve
it, write the outcome to `Flag` prefixed `[USER REVIEW]`, then clear the note (with
openpyxl, clear via `ws.cell(r,c).value = None`; `ws.cell(r,c,None)` does NOT clear).

**Step 5 - LINT TO CLOSE. The pass is not done until this exits 0.**
```
python3 scripts/qbank_lint.py "<workbook folder>"
```
It re-runs the audit and FAILS if any row that would display as "verified" is also a
bare stamp, a broken (hard) stem, keyless, or a conflicting-key duplicate. If it exits
non-zero, you are not finished - fix the listed rows and run again. A weak model cannot
"accidentally pass" this; the check is mechanical.

## Optional: honest bulk re-flag

To make an existing, over-stamped bank honest in one deterministic pass (downgrade
undocumented stamps to `NEEDS REVIEW`, mark corrupted stems, quarantine leaked topics
to `Unclassified (pending re-tag)`, preserve genuinely-documented flags), run:
```
python3 scripts/qbank_reflag.py "<workbook folder>" --findings audit/audit-findings.json   # add --dry-run first
```
Back up the workbooks first. This never rewrites question content or keys - only
`Flag` / `Topic` / `Subtopic` - and preserves the original topic inside the flag note.

## Flag / status vocabulary (plain ASCII only, e.g. `->` not arrows)

- `FACT-CHECKED: <receipt>` - confirmed correct, WITH a written basis (Iron Rule).
- `KEY CHANGED X->Y - <reason>` - corrected key; state old->new and why.
- `SOLVED -> X - <reason>` - keyless item solved; `SOLVED (options lost) - answer: <v>`
  for option-less items (value in `Answer text`, no letter).
- `UNCERTAIN: <reason>` - defective/ambiguous item or an approximation not fully
  trusted; keep the best answer and say why.
- `NEEDS REVIEW: <reason>` - not yet re-verified (e.g. an old undocumented stamp).
- `CORRUPTED: <reason>` - unreadable/mangled as printed; needs the original document.
  Never fake a reconstruction.

App status mapping (parser.js `statusFromFlag`, kept in sync): `corrupted` > `needs
review` / `conflicting key` > `dupe` > `uncertain` > (`fact-check`/`verified`/`solved`/
`answered`/`corrected`) = **verified** > `error` > `other`. Keep the linter's
`app_status()` identical to this so "verified" means one thing everywhere.

## Deliverables per fixed item (all of them)

1. The `Flag` receipt. 2. `Answer` AND `Answer text` (every correction and every
keyless solve - never leave a solved item blank or a correction showing the old
letter). 3. For computational items, the worked solution in the append-only companion
`ME_Board_Computational_Solutions.pdf` (build a reportlab addendum and pypdf-merge it;
never rebuild - the PDF is the only durable cumulative record).

## Systematic error patterns (check first, still verify each)

Key errors cluster and repeat. Localized bad-key ranges; digit-scramble option sets
(all four are permutations of the same digits - the bad key points at a scramble);
unit-trap twins (kW/hp, psia/psig, kW/TR, degC labeled K); psychrometric definition
trios; steam-trap / refrigerant-control definition swaps; repeating twins across
sheets with conflicting keys (fix together, cross-ref both); back-solvable truncated
stems. See `PROJECT-PROFILE.md` for the concrete ME-board specifics (formulas,
proven wrong-key patterns, source quirks).

## Operational gotchas

- openpyxl: clear a cell with `.value = None`; never write a workbook that's open in
  Excel (lock file) - write a copy, overwrite after the user confirms it's closed.
- Treat temp dirs as ephemeral; recreate apply scripts each session; have apply
  scripts SKIP rows already carrying a valid token so re-runs are harmless.
- Keep `Source` + `Orig Q#` intact - they're how a corrupted row gets fixed later.
- Spreadsheet row = item number + 1 (header row). State which you mean.

**Read `MANIFEST.md` for the literal numbered checklist to follow on every run.**
