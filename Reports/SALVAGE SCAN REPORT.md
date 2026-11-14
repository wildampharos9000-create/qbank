# Salvage Scan Report — ME FILES + ME-MEGA merge
_Date: 2026-07-21. Method: size+name diff of all 220 merged files against V2, then stem-level comparison of every old question bank against the current 8,563-item fact-checked banks (normalized text + fuzzy match)._

## Verdict in one line
The old projects are ~90% superseded by V2's re-extraction and fact-check, but **6 genuinely valuable items** never made it into V2 — the biggest being **66 never-imported LOOKSFAM refrigeration questions** and a **90-page solutions manual with 551 worked solutions** that V2's manual does not contain.

---

## SALVAGE — recommended additions to prime

### 1. LOOKSFAM refrigeration set — 66 questions, entirely absent ★ top find
- `Question Bank (Master).xlsx` → sheet `LOOKSFAM (Refrigeration)`: all 66 stems missing from V2 (0 fuzzy matches). Multi-part computational ice-plant/Freon problems.
- Source deck also absent from V2's reviewer tree: `done/LOOKSFAM-ENGINEERS.pptx` (208 KB).
- The old solutions manual explicitly says "LOOKSFAM excluded" — so these were never solved or verified anywhere.
- **Action:** copy the pptx into `PIPE Reviewer/`; import the 66 rows into the PIPE workbook via question-extraction → answer-verification pipeline.

### 2. Old Computational Solutions Manual — 551 solutions V2 doesn't have
- Old `ME_Board_Computational_Solutions.pdf` (Jun 23, **90 pages**) is a *different manual* from V2's root PDF (Jul 11, 69 pages): it covers the June SKIP-flag pass — Math/Econ 196, Machine Design 197, Power Plant 146, Refrigeration 12 worked solutions.
- Plus `ME_Board_Computational_Solutions_ADDENDUM.pdf` (Jun 26, 1 page — IBONG rescan items).
- **Action:** copy both to `_References/`, renamed `ME_Board_Computational_Solutions (JUNE PASS, 551 items).pdf` and `... ADDENDUM (2026-06-26).pdf` so they don't collide with the current manual.

### 3. Secret.pdf — full formula compendium (MATH–ECON–ENGG SCIENCE)
- 1 MB formula sheet; V2's `_References/` has only FORMULA.pdf. **Action:** copy to `_References/`.

### 4. Industrial-Power-Plant.pdf — 20 MB textbook, not in V2
- **Action:** copy to `PIPE Reviewer/` (reference book).

### 5. Higher-resolution IBONG scans (alternate versions, not duplicates)
| Old (dash-named) | Size | V2 copy | Size |
|---|---|---|---|
| IBONG-TIRIRIT-MATH-1.pdf | 572 KB | IBONG TIRIRIT (MATH 1).pdf | 206 KB |
| IBONG-TIRIRIT-MATH-3.pdf | 194 KB | IBONG TIRIRIT (MATH 3).pdf | 69 KB |
| IBONG-TIRIRIT-MDSP-4.pdf | 397 KB | IBONG TIRIRIT (MDSP 4).pdf | 62 KB |
- Useful for the deferred source-audit of NEEDS-REVIEW/uncertain rows (better scans = readable pages). **Action:** copy into the matching `DONE/` folders with an `ALT SCAN -` prefix.

### 6. 274-341.docx — editable source of 274-341.pdf
- V2 has only the PDF. The .doc/.docx route recovers garbled text cleanly (proven on Ref Prob). **Action:** copy next to the PDF in `DONE/MD Reviewer/MCQS/`.

## Possibly salvageable — your call
- **Old Master bank "Refrigeration" sheet:** 75 of 399 stems don't exact-match V2, but sampling shows nearly all are OCR-junk variants of items V2 already has in cleaner form (page-fragment noise like "2/18"). Not recommended.
- **"Mathematics & Eng. Economics":** 23 of 283 non-matching — mostly garbled duplicates; 2–3 integral items lost their math symbols in *both* versions. Recoverable only from source PDFs, not from this sheet.
- **ME-MEGA `master_bank.xlsx` (4,868 rows):** Phase-A Excel-only extraction from Jun 20; 268 non-matching stems are extraction variants (253 PIPE, 13 MDSP, 2 MESL). Superseded by V2's source-level re-extraction. Keep archived only.

## Superseded — keep archived, do not merge
- `Question Bank (Master).xlsx` + 4 backups + CORRUPTED copy — pre-fact-check snapshots (V2 audit found prior verification unreliable anyway; these are older still).
- ME-MEGA scripts (`build_quiz/exam/anki/extract_excel`), outputs (Board_Simulator, PIPE quiz HTML, Anki txt), `.skill` files — all superseded by QBank App + the hardened skill bundle. The old Anki txt (1,067 cards) came from the unverified Phase-A bank.
- Byte-identical duplicates confirmed: `Bluer Book.pdf` = `Bluebook Problems (1).pdf`; `machine-design 2-pdf-free (1).pdf` = `MACHINE DESIGN BOOK.pdf`; `MD2 137-204.pptx` = `137-204.pptx`; `MachineDesign-Elements (1).xlsx` = `(2).xlsx`; `Test (12).pptx` = `" Test (12).pptx"`; everything else in Lectures/Questions already lives in `DONE/` or the Reviewer folders.

## Housekeeping notes
- `TUTORS/` duplicates `Tutor Project Context/` (same MATH + PIPE files byte-for-byte; TUTORS lacks MD). One of the two can go.
- `_MERGE (20260721-181758)/` staging folder and the original ME FILES / ME-MEGA folders outside V2 can be deleted once you sign off (per MERGE_REPORT.md).
- Old `_ORGANIZATION_INDEX.md` and `_EVALUATE-FIRST_listahan.md` are historical; fine to leave inside the archive folder.
