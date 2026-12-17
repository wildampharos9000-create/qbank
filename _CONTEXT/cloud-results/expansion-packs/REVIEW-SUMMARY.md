# Topic Web Expansion Review Summary (Waves E1 to E18)

Reviewed all drafted Topic Web expansion packs from `GEMINI-READING-PACKS-BUNDLE/05-DRAFTS/` against `reading-pack-review` (`pack_lint.py`, `declaude_lint.py`, `drill_check.js`, `TOPIC WEB.md` `needs:`, `.webp` figure checks, and required Solving Guide / Appendices A–C).

## Counts

- **Queued in `QUEUE-EXPANSION.md`:** 166 topics (79 core/bridge, 87 optional)
- **Found and reviewed in `05-DRAFTS/`:** **165 packs**, **976 `.webp` figures**, **16 `.drill.json` files**
- **Missing from `05-DRAFTS/`:** 1 topic — `#48 Matrix Algebra, Determinants, Eigenvalues, and Linear Systems` (`Advanced Mathematics for ME`; only the legacy combined `Advanced math- matrices, vectors & complex numbers` folder exists in `05-DRAFTS/`)

## Lint and Validation Results

- **148 / 165 packs:** 0 errors, 0 warnings in `pack_lint.py`, 0 missing images, all `.webp`, `needs:` matches `TOPIC WEB.md` (0 `(optional)` leaks in required topics), Solving Guide + Appendices A–C complete.
- **9 packs with 1–2 advisory section-without-figure warnings:** `#2`, `#15`, `#16`, `#24`, `#37`, `#67` (2), `#73`, `#94`.
- **8 chapter/standard-cited packs (`no slide/page citations found` in `pack_lint.py`):** `#26`, `#35`, `#37`, `#69`, `#87`, `#111`, `#118`, `#120` (all cite textbook chapters or engineering standards in Appendix C; per `HANDOFF.md` P4a decision, no synthetic page numbers were added).
- **16 / 16 `.drill.json` files:** all pass `drill_check.js` (300 draws per numeric item, 0 errors).

## Fixes Applied

1. **Drill JSON item types (`"problem"` → `"numeric"`):**
   - `ppe-boiler-water-treatment.drill.json` (`#10`)
   - `ppe-ccus.drill.json` (`#94`)
   - `md1-fea-verification.drill.json` (`#110`)
   - `md1-fracture-mechanics.drill.json` (`#111`)
2. **Heading standardization:**
   - `#2 Industrial Burners...md`: `## 8. Self-Checks` → `## 8. Self-checks`
   - `#15 Thermal Radiation...md`: `## 7. Problem-Solving Guide and Common Mistakes` → `## Board-Exam Solving Guide (Under 3 Minutes)`
   - `#21 Boiling, Condensation...md`: `## 6. Self-check problems` → `## 6. Self-checks`
   - `#36 Ferrous and Non-Ferrous Alloys...md`: `## 8. Self-check problems` → `## 8. Self-checks`
   - `#39 Pneumatic and Hydraulic Fluid Power...md`: `## 8. Quick Self-Check` → `## 8. Self-checks`
   - `#91 Pinch Analysis...md`: `## 6. Self-check problems` → `## 6. Self-checks`

## Next Steps on PC

1. Copy `_CONTEXT/cloud-results/expansion-packs/READINGS/*` into `READINGS\` and `_CONTEXT/cloud-results/expansion-packs/QBank App/study/*` into `QBank App\study\`.
2. Update each `<Course> Overview.md` pack table (and generate/review `#48 Matrix Algebra, Determinants, Eigenvalues, and Linear Systems` if needed).
3. Run `topic_web.py`, `qbank_lint.py`, `build-data.js`, `test-logic.js`, and `test-ui.js`, then update `HANDOFF.md`, `logs/study-material.md`, Notion Roadmap, and save with `git-save.ps1`.
