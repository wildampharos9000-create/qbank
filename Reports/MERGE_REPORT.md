# Project Merge Report
_Date: 2026-07-21_

## What was merged
Three related folders were consolidated into **ME FILES V2** (the prime project). The merge was **non-destructive** — nothing was overwritten and the original source folders were left untouched.

| Source folder | Role | Files | Where it went in V2 |
|---|---|---|---|
| ME FILES V2 | **Prime / home** (unchanged) | — | stays as the root project |
| ME FILES (original) | Raw working set: lectures, source IBONG PDFs, question images, master bank + backups | 199 | `_Merged - ME FILES (original)/` |
| ME-MEGA PROJECT | Engine: extraction/quiz/anki scripts, skills, generated outputs | 21 | `_Reference - ME-MEGA PROJECT (engine)/` |

Both copies were verified with an exact file-path diff against their sources — **100% match, nothing lost**.

## Question banks — collected, NOT data-merged
Per instruction, no question data was combined. Every bank spreadsheet was copied (originals left in place) into a single labeled folder:

`_ALL QUESTION BANKS (consolidated)/`
- **PRIME - V2 (current split banks)/** — the active `MATH`, `MD`, `PIPE Question Bank.xlsx`
- **from ME FILES (original)/** — `Question Bank (Master).xlsx` + 4 dated backups + the CORRUPTED copy + Archive & Cross-Reference sheets
- **from ME-MEGA PROJECT (engine)/** — `master_bank.xlsx` (largest, 734KB) + 2 phase-A savepoints

There are **three different master-level banks** (V2 split banks, ME FILES Master, ME-MEGA master_bank) — all distinct. Decide which is authoritative when ready; nothing has been changed.

Supporting spreadsheets (Elements, listahan, MachineDesign-Elements, More Practice Solving) were already duplicated between ME FILES and V2's `DONE/` tree at identical sizes; both copies are preserved.

## Rollback
The merge only ADDED these top-level folders to V2, all `_`-prefixed:
`_Merged - ME FILES (original)/`, `_Reference - ME-MEGA PROJECT (engine)/`, `_ALL QUESTION BANKS (consolidated)/`, `_MERGE (timestamp)/`.
To undo: delete those folders. Nothing else in V2 was modified.

## Recommended cleanup (after you verify)
The original **ME FILES** and **ME-MEGA PROJECT** folders are now fully copied into V2 and can be deleted once you've confirmed everything looks right. They were kept as a safety net.
