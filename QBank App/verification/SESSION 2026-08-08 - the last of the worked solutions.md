# Session record — 8 August 2026

## What this session was for

Finishing the worked solutions. Coming in, 1,603 cards in the bank carried a `[recomputed]`
evidence grade, meaning their verification rested on arithmetic I did rather than on a citation or
a definition. Of those, 461 had no written solution a reader could check. This session wrote the
remaining 461 and repaired the pointer machinery so that every one of the 1,603 now points at a
file that actually discusses it.

**Closing state: 1,603 of 1,603 — 100 %.**

---

## Files written

| File | Pool | Cards |
|---|---|---|
| `SOLUTIONS 2026-08-07d - More Practice Solving.md` (extended) | More Practice Solving | +63, now 161 |
| `SOLUTIONS 2026-08-08 - PIPE Bank.md` | PIPE Bank 1-2399 | 114 |
| `SOLUTIONS 2026-08-08b - Machine design and the MATH tail.md` | MATH, MDSL, MDSP Practice, Pinoybix REFRI, MD Elements, IBONG PIPE | 89 |
| `SOLUTIONS 2026-08-08c - Ref Prob.md` | Ref Prob | 45 |
| `SOLUTIONS 2026-08-08d - Bluebook.md` | Bluebook | 76 |

The machine-design file crosses six sheets, so every heading in it carries the full CardID in
backticks rather than a bare number. That is the safe form and should be preferred whenever a file
is not owned by exactly one sheet.

---

## Three defects found and fixed in the pointer machinery

### 1. The 29 July file was invisible to the pointer script

`SOLUTIONS 2026-07-29.md` writes its card references as backticked CardIDs **inside body text**
(`**\`MATH|MATH|2\`** — ...`), not in headings. The repoint script only scanned headings and table
first columns, so 113 cards that already had a written solution were being counted as unwritten —
77 of them in MATH alone.

Fixed by adding a whole-file scan for backticked CardIDs. That one change moved MATH from 90
outstanding to 24 and Bluebook from 79 to 76, with no new writing.

The general lesson: the coverage map must read every form a reference can take in these files, and
the only way to know it does is to test it against a file written in a different style.

### 2. Two older pointer phrasings the cleaner did not recognise

Some rows carried `Worked solution: verification/solutions/...` and others carried a bare
`verification/solutions/...` with no label at all. The strip regex only matched `Solutions: ...`,
so those rows kept a stale pointer that survived every rebuild. Both forms are now stripped and
rewritten in the single standard form. Zero rows carry the old phrasings.

### 3. A grouped heading that lost one of its cards

`MDSL Problems` 28 and 29 are the same chain problem in two parts. The heading named 28 and
`MDSP Practice|3` but not 29, so card 29 was left uncovered. Caught by the residual count, not by
eye — which is the argument for always closing with the count rather than with a reading.

---

## Verification run at the close

A new audit was written for this session and passed:

> For every row carrying a pointer, open the named file and confirm that the card's own number
> appears there in a heading, a backticked CardID, or a duplicate table. **0 pointers could not be
> located in their file.**

This is stronger than the previous check, which only confirmed that a pointer existed. It confirms
the pointer is *true*. It should be run after any future edit to a solutions file.

Standard hygiene also passed: lint reports 0 hard violations, `build-data.js` wrote 8,563
questions, and all three `bank.json` copies share one hash.

---

## Things worth remembering from the problems themselves

**Card families that recur across sheets.** The PSME shaft constants (53.5 line, 80 main, 38
short) carry three cards. The worm-drive "problem 40" family carries eight, four in MDSL and four
in MDSP Practice, all describing the same 2.25 kW single-thread worm. The reversed-Carnot
6,000 kJ/min problem appears three times in Ref Prob with the cold side at $-24$ °C or $-25$ °C.
Recognising a family is worth more than solving any one of its members.

**Where the sources are wrong, and it is now written down.** Six PIPE Bank rows key an answer the
recomputation contradicts: the Clapeyron equation restricted to water (2351), useless superheat
credited to the wrong term (2401), mechanical steam traps described as thermostatic (2698),
hygrometer confused with hydrometer (2730), the crosshead engine given the trunk piston's side
thrust (2804), and gasoline given a higher thermal conductivity than mercury (3187). Each Basis
now says so in the same words.

**Two cards that cannot be solved as printed.** Ref Prob 2509 asks for 17.9 kg of water to
evaporate from a 10 kg sample. Bluebook 3055's stem gives one temperature for both bodies in a
radiation exchange, which would make the net zero. Both are recorded with the defect stated rather
than hidden behind a plausible number.

**The one pattern I would tell a student.** Roughly a fifth of the errors available in this sheet
are unit traps where the same numeral appears in two units and only one is right — kW against hp,
kJ/kg against Btu/lb, m² against ft², K against °C, inHg against ft of water. The second largest
group is questions that answer a *different* question than the stem asks. Neither is a
thermodynamics failure. Both are reading failures.

---

## What is still open

- Append the whole catch-up to `_References/ME_Board_Computational_Solutions*.pdf` (append only,
  never rebuild).
- The re-extraction queue that needs the printed book — cards whose source is itself broken.
- Two skill files are stale: `question-extraction` and `answer-verification` still describe three
  workbooks with a 15-column header and treat `Flag` as the trust field.
- The app suggestion from earlier: shuffle option order at deal time.
- 317 cards remain UNKNOWN. Those are not missing solutions; they are cards where no answer exists
  or a real dispute is open.
