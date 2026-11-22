# Phase 3b: card extraction batches (pipeline run 1)

One `qbank-extractor` per line. A line is one source, or one folder of small files of the same kind (counts and checks stay per file). No file is in two lines. The main session adds each result with `add_cards.py --apply` (it makes its own backup), one at a time, then moves the source to `SOURCES\DONE` (same sub-path). "New" = the reading program's count of questions not yet in the bank.

BOTH sources (handouts, day lessons, PtPx, Capote and Mandawe) stay in `To extract` after their cards are added, because the writers (3c) still need their lesson pages; they move to DONE when their pack is written. REVIEW sources move to DONE right after their cards are added.

Status marks: `[ ]` waiting, `[~]` helper running, `[c]` cards ready, `[x]` added and moved to DONE.

## Wave 1: photo sets and small problem sets (reading program output ready)
- [x] 1. Weekly Exam 2 (77 new): 81 cards added (1 UNCHECKED), 7 duplicates
- [x] 2. Weekly Exam 3 (65): 52 cards, 29 duplicates
- [x] 3. Weekly Exam 4 (60): 42 cards, 16 duplicates; item 13 cut off in the photo
- [x] 4. Weekly Exam 5 (79): 68 cards (2 UNCHECKED), 23 duplicates or repeats
- [x] 5. Weekly Exam 6 (71): 67 cards (2 UNCHECKED), 13 duplicates
- [x] 6. Weekly Exam 7 (48): 20 cards, 29 duplicates; Q41-42 not in the photos
- [x] 7. Weekly Exam 8 (59): 57 cards (1 UNCHECKED), 13 duplicates
- [x] 8. Weekly Exam 9 (60): 60 cards (3 UNCHECKED), 6 duplicates
- [x] 9. Weekly Exam 10 (30): 16 cards, 38 duplicates
- [x] 10. Refresher Set 7 (79): 76 cards (2 UNCHECKED), 24 duplicates
- [x] 11. Refresher Set 8 (87): 74 cards (1 UNCHECKED), 26 duplicates
- [x] 12. Refresher Set 9 (77): 64 cards (3 UNCHECKED), 36 duplicates
- [x] 13. Refresher Set 10 (81): 78 cards (2 UNCHECKED), 23 duplicates or repeats
- [x] 14. Refresher Set 11 (70): 50 cards, 50 duplicates; the 5 loose answer-key photos (Refresher Sets 1-5) moved to DONE
- [x] 15. Refresher Set 12 (92): 0 cards; all 100 photos repeat Weekly Exams 8-10 and older cards; the 5 loose answer-key photos in `MIXED\REFRESHERS` are read-only references for 10 to 15 (they key Refresher Sets 1 to 5, already in DONE; move them to DONE with the last set)
- [x] 16. Refrigeration problem set Module 22.1 and its solutions (105): 32 cards (2 UNCHECKED), 66 duplicates; problem 59 left out (no option fits, solution photo missing)
- [x] 17. MDSP screenshots, `ALL REVIEWERS\MDSP` photos (24): 10 cards (1 UNCHECKED), 90 duplicates; the 100 photos moved to DONE
- [x] 18. AERC Problem Sets 26 to 35 (7 files, 156): 39 cards (11 UNCHECKED), 117 duplicates; PS26-6 key changed B to D; files moved to DONE

## Wave 2: handouts, day lessons, decks (problem and example pages only for BOTH sources)
- [~] 19. AERC handouts, MESL (17 files, about 160)
- [x] 20. AERC handouts, PIPE (11 files, about 54): 11 cards, 78 duplicates; files stay for the writers
- [x] 21. AERC handouts, MDSP (7 files, about 31) and MD-INHOUSE REF: 13 cards, 41 duplicates; files stay in To extract for the writers (BOTH sources)
- [~] 22. ALCO handouts, PIPE (8 files, about 45)
- [~] 23. PIPE Reviewer day lessons 1 to 9 (example and problem pages) and the Refrigeration lecture notes
- [~] 24. PtPx 1 to 5 and the loose PtPx pages
- [~] 25. MD-ppt-for-review-1 and MD1MasteryPresentation
- [ ] 26. MD Exam 1 and MD Problems 2
- [ ] 27. MD Elements 06 (303)
- [ ] 28. MD Elements 08 (195)
- [ ] 29. MD Hard Terms 1 (128)
- [ ] 30. MD Hard Terms 2 and 3
- [ ] 31. MD Foundation 1 (65) and MD Elements 14 (23)
- [ ] 32. MD Elements 01, 02, 05, 07, 09, 11 (one question per slide; the reading program could not split them, so the helper reads the slide text by program and matches it against the bank first)
- [ ] 33. Bluebook Problems (reading program: 492 found, all already in the bank; check and move)
- [ ] 34. PIPE ALCO Book (225 pages)

## Wave 3: books (two book pages per scan for Capote and Mandawe; equal chunks for the solution books)
- [ ] 35. Capote and Mandawe, Industrial Plant Engineering (problem and solution scans)
- [ ] 36. Capote and Mandawe, Engineering Mathematics (worked examples)
- [ ] 37. Faires, Solution to Problems on Design of Machine Elements (962 pages, 8 chunks of about 120 pages)
- [ ] 38. Cengel and Boles solution manual (2,041 pages, 10 chunks of about 205 pages)

## Checkpoint 2026-11-21 18:36 (usage limit reached)
- Done and in the bank: batches 1-15 (all Weekly Exams 2-10, all Refresher Sets 7-12). Bank 20,810 -> 21,615 cards. Their folders and the 5 loose answer-key photos are in `SOURCES\DONE\ALL REVIEWERS\MIXED`.
- Marked `[~]` (16 Refrigeration Module 22.1, 17 MDSP screenshots, 18 AERC Problem Sets, 19 AERC handouts MESL, 20 AERC handouts PIPE, 21 AERC handouts MDSP + MD-INHOUSE): helpers were started; their work folders are `_Archive\Old work files\scripts-2026-11-21-<refri221 | mdsp-shots | aerc-ps26-35 | aerc-mesl | aerc-pipe | aerc-mdsp>`. Next thread: if a folder has a clean `cards.json` (run `add_cards.py` check-only), check its warnings against today's sheets, apply it with `--apply --tag <name>`, move its sources to DONE; if not, run that batch again.
- Batch 22 (ALCO handouts) waits for batch 20 (they repeat AERC Day 09-16). Then batches 23 onward.
