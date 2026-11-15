# F2 check of the Machine Design 1 and Power Plant Engineering packs (2026-11-15)

Batch F of the edit list (`EDITS-2026-11-14.md`). The packs were checked against the content standard in the reading-pack-builder skill. No pack was rewritten. This file lists what is missing so John can decide what to add.

The standard has three parts:
1. Quick facts in `> [!tip] Quick fact` boxes, in the manner of Capote and Mandawe, added on top of the callouts already there.
2. In-depth discussion and worked examples, in the manner of Agulan, Mallare, Cengel and Boles, and Khurmi and Gupta.
3. A diagram wherever one is possible. `pack_lint.py` lists every numbered section that has no figure.

Packs checked: the seven Machine Design 1 lesson packs (14.1 to 14.7), the MD One Night Reading Pack, and the fifteen Power Plant packs (9.1 to 9.15).

## Summary

- **Quick-fact boxes: missing from all 23 packs.** No pack has a single `[!tip] Quick fact` box, because the packs were written before the standard existed. The facts themselves are mostly there already, as bold one-line rules at the start of a paragraph (for example "**A rotating shaft has k_m = 1.5 even when the load is perfectly steady**" in 14.3) and in the definition boxes (`[!info]`), tables and Board traps appendices. Adding the boxes would mostly mean lifting those lines into boxes, a few per section, without writing new teaching text. Count of bold rule lines per pack, as a rough guide to how much is ready to lift: MD 14.1 16, 14.2 11, 14.3 7, 14.4 6, 14.5 11, 14.6 7, 14.7 10, One Night 21; PPE 9.1 14, 9.2 6, 9.3 4, 9.4 2, 9.5 3, 9.6 4, 9.7 4, 9.8 5, 9.9 4, 9.10 6, 9.11 6, 9.12 6, 9.13 3, 9.14 2, 9.15 4.
- **In-depth discussion and worked examples: met.** As John expected, every lesson pack explains each formula and works the lesson's or handout's problems in full, with a formula sheet, board traps and self-checks at the end. Nothing is missing here. The only gap is a source gap, listed per pack below.
- **Diagrams: mostly met.** The MD packs got 187 slide figures on 2026-11-15, and the PPE packs carry 4 to 32 figures each. The sections without a figure are listed below. Many are lists of advantages, costs or code definitions, where a picture would add little. The ones where a drawing would help are marked **(worth drawing)**.

## Machine Design 1

| Pack | Quick-fact boxes | Discussion and examples | Sections with no figure |
|---|---|---|---|
| 14.1 Introduction to Machine Design | none (16 bold rules to lift) | met; 5 worked examples | none |
| 14.2 Tolerances and Manufacturing Allowances | none (11) | met; 4 | none |
| 14.3 Shaft Design | none (7) | met; 16 | 2 Power, torque and empirical sizing; 7 Torsional rigidity **(worth drawing: angle of twist on a shaft length)**; 8 Design procedure **(worth drawing: a flow chart of the four steps)**; 9 Worked examples, pure torsion; 12 Worked examples, rigidity and hollow shaft **(worth drawing: solid and hollow cross-sections)** |
| 14.4 Keys and Couplings | none (6) | met; 6 | none |
| 14.5 Screws and Fasteners | none (11) | met; 5 | none |
| 14.6 Power Screws | none (7) | met; 3 | none |
| 14.7 Mechanical Springs | none (10) | met; 3 | 4 Deflection and stiffness **(worth drawing: load against deflection line, springs in series and parallel)**; 9 Worked examples |
| MD One Night Reading Pack | none (21) | met; 85 examples and 27 warning boxes on source misprints | **no figures at all.** It is a Khurmi and Gupta digest from 2026-09, older than the diagram rule. Most of its diagrams could be reused from the 14.x packs (stress, shafts, keys and couplings) or redrawn from Khurmi Chapters 4, 5, 6, 13 and 14. |

Source note for MD: the 14.x packs cite only Mallare's decks (14.5 and 14.7 also name Khurmi once). There are no Capote and Mandawe pages for Machine Design in the vault, so the quick-fact boxes would come from the packs' own bold rules and traps. Khurmi and Gupta could add depth to 14.3 to 14.7 (the One Night pack already covers Chapters 4, 5, 6, 13 and 14).

## Power Plant Engineering (Power Plant Design with Renewable Energy)

| Pack | Quick-fact boxes | Discussion and examples | Sections with no figure |
|---|---|---|---|
| 9.1 Introduction to Power Plants | none (14) | met; 5 | 1 What a power plant is **(worth drawing: input, plant, output block diagram)**; 2 Forms of energy; 3 Sources of energy; 5 Comparing the plant types |
| 9.2 Steam Power Plant Layout | none (6) | met; 5 | 5 Advantages and disadvantages |
| 9.3 Steam Generators (Boilers) | none (4) | met; 7 | 2 Requirements of a good boiler; 3 Definitions from the PSME Code; 6 Service life |
| 9.4 Steam Prime Movers | none (2) | met; 9 | 1 Steam prime movers |
| 9.5 Condensers, Cooling Towers and Feedwater Pumps | none (3) | met; 5 | none (one figure, near line 483, has no italic caption) |
| 9.6 Draft Systems and Chimneys | none (4) | met; 7 | 5 Draft fans **(worth drawing: forced, induced and balanced draft layouts)**; 6 The gas loop **(worth drawing: gas path from fan to chimney)** |
| 9.7 Variable Load Problems | none (4) | met; 12 | 1 Variable load **(worth drawing: a daily load curve with peak and average marked)**; 7 Interconnected grid system |
| 9.8 Diesel Power Plants | none (5) | met; 14 | 5 Fuel injection and combustion **(worth drawing: pressure against crank angle showing the ignition delay)**; 6 Advantages and disadvantages. Two figures (lines 122, 188) have no italic caption. |
| 9.9 Gas Turbine Power Plants | none (4) | met; 4 | 5 Applications, advantages and disadvantages. One figure (line 106) has no italic caption. |
| 9.10 Hydroelectric Power Plants | none (6) | met; 6 | 3 Site selection; 6 Advantages and disadvantages |
| 9.11 Geothermal Power Plants | none (6) | met; 5 | 4 Advantages and disadvantages |
| 9.12 Combined Cycle Power Plants | none (6) | met; 3 | 1 The combined cycle power plant **(worth drawing: gas turbine, heat recovery boiler and steam turbine block diagram)**; 7 Advantages; 8 Comparison and selection |
| 9.13 Non-conventional and Nuclear | none (3) | met; 9 | 1 Non-conventional (renewable) sources of energy |
| 9.14 Power Plant Economics | none (2) | met; 6 | 3 to 8 (six sections) **(worth drawing: cost against load factor, a cash-flow diagram for the time-value sections)** |
| 9.15 Machine Foundations | none (4) | met; 9 | 3 Foundation weight, 4 Foundation volume, 5 Lower width **(worth drawing, one figure for all three: foundation block with length, upper and lower width, height and depth marked)**; 7 Materials and installation |

Source notes for PPE:
- Capote and Mandawe is cited in 11 of the 15 packs. 9.1, 9.2, 9.12 and 9.14 do not cite it; check whether the reviewer has pages on those topics before writing their quick-fact boxes.
- Cengel and Boles is cited only in 9.11, 9.12 and 9.13. The cycle depth sits in the Thermodynamics 2 notes (2.2, 2.3) that the packs link to, which is enough.

## Suggested next step (John's call)

Add `[!tip] Quick fact` boxes pack by pack, lifting the bold rules and traps already there, and draw the figures marked "worth drawing". This is one batch per subject: MD (8 packs) and PPE (15 packs). The three missing figure captions in 9.5, 9.8 and 9.9 are one-line fixes that can go in the same batch.
