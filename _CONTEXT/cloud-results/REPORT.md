# Cloud results report

## Job 1: key check of flagged cards (2026-11-25)

Branch: `claude/project-thread-i1hjb0`. Folder: `_CONTEXT/cloud-results/key-check/`.

Checked 62 flagged cards plus twins: 36 verdict blocks. Keys changed 10, text corrected 16, answers corrected 3 (two-step), UNCHECKED 8 (6 new), quarantined 1, confirmed with a cleaner basis 14. Another 24 cards and the 9 repaired hole cards needed no change.

Not found: "card 1656", "+~15 more IBONG cards". Needs source: Feb 2022 Board Exam 51 (PIPE).

John to decide: the condenser-water reading (5 cards), the MDSP IBONG 1030 reversal, the superheat twins, AERC Problem Sets 305 (D only), and the misfiled AERC Day Exams 2 #107. Details in `key-check/summary.md`.

To apply on the PC: `pick.py --ids-file ids.txt`, copy `verdicts.txt` into the work folder, `apply_verdicts.py` (check), then `--apply`. Then repeat with `verdicts-step2.txt` for the three two-step cards.

## Job 2: read-only audit of the whole bank (2026-11-25)

Branch: `claude/project-thread-i1hjb0`. Folder: `_CONTEXT/cloud-results/bank-audit/` (`audit.py`, `findings.csv`, `sheet_status.csv`, `summary.md`, `make_summary.py`). Nothing in the bank was changed.

24,539 cards: 23,789 confirmed, 750 UNCHECKED, 0 UNKNOWN. 654 findings in all. Clear defects: 140 cards with two identical options, 11 cards with lost exponents ("x 106"), 14 cards with "%" for a fraction or a letter O in a number. Noisy lists (75 to 90% false positives in 20-card samples): lost degree signs 18 cards, stems ending mid-sentence 38, twins with different answers and different option sets 107. No exact twin conflicts, no missing keys, no CONFIRMED card with an empty basis. 205 cards write "oC" for °C (style only).

John to decide: whether the clear text defects go to `answer-verification` as one text-fix batch, and whether to bulk-replace "oC" with "°C".
