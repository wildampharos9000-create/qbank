# Session record — 2026-07-29 (part 3): PIPE Bank 1-2399, first 1,404 rows

The last large theory pool. Continues `SESSION 2026-07-29b - IBONG PIPE theory.md`.
Backup: `QBank App/backups/master-pre-pipebank-20260729-153207/`.

**This pass is not finished.** 1,404 of the 2,296 UNCHECKED rows were read and judged;
**892 remain** (card numbers roughly 1571-2399 plus scattered gaps). The bank is in a
clean, verified state at this point and the remaining rows are untouched, still carrying
their honest `UNCHECKED` / "source only" status.

Counts: **4,068 → 5,373 CONFIRMED**, 2,435 → 1,113 UNCHECKED, 2,060 → 2,077 UNKNOWN.

## 1. What the pool is

All 2,296 rows come from one document, `listahan.xlsx`, and all carry A–D options. Sweep 2
had already checked the transcription against that document; what was missing — and what
this pass supplies — is whether the answers are *true*.

Of the 1,404 judged: **1,305 confirmed**, 81 left source-only with the reason written into
`Basis`, 18 moved to UNKNOWN. No re-keys: where the printed key looked wrong I left the row
UNKNOWN with the finding written out rather than changing an answer on a single reading.

## 2. The best find: a swapped pair the previous pass got backwards

Cards 463-469 are the classical IPTS fixed-point series — tin 231.9, zinc 419.505, sulfur
444.6, antimony 630.5, silver 960.8, gold 1063 °C. All six check out.

Card **469** then asks for **tungsten** and keys **1774 °C**. Tungsten melts at 3422 °C;
1774 °C is platinum. Its neighbour card **470** asks for **platinum** and keys **3370 °C** —
the tungsten figure. **The two element names are transposed between the rows.** Swap them
back and both items are correct, and card 2340 from an independent document (`Elements.xlsx`)
asks the platinum question with card 469's exact option set and the same 1774 key.

This supersedes the 2026-07-28 reading, which treated the pair as a disputed *key*
(1774 vs 3370) and concluded that listahan was simply wrong. In fact **both printed keys are
correct for the other card's element**. Both rows are now UNKNOWN with the diagnosis
recorded; repairing them means editing stem text, which is John's call.

It also nearly went the other way: a fuzzy-twin pass would have silently inherited card 469
from the verified platinum card and certified "tungsten melts at 1774 °C" as fact. That is
why the 49 near-twin matches were listed and read individually before any were used.

Sources: [tungsten melting point](https://kdmfab.com/melting-point-of-tungsten/) ·
[platinum](https://en.wikipedia.org/wiki/Platinum)

## 3. Keys that contradict the bank's own verified cards

The most reliable defect detector this pass was internal consistency — the same fact defined
twice in the same sheet with different answers.

| Card | Finding |
|---|---|
| 652 | "Pressure above zero" keyed **gauge pressure**. Cards 299 and 480, both fact-verified, define pressure above absolute zero as **absolute** pressure. |
| 1501 | Keyed **"cohesive"** for a substance that absorbs liquids or gases. Card 1553 asks the *identical* question and is keyed **absorbent**. |
| 1111, 1174 | Relative humidity's definition keyed **"humidity ratio"**; card 1022 has it right. (Found in the IBONG sheet, same lineage.) |
| 902 | Binary geothermal cycle band printed 165-200 °C — above the flash threshold this sheet's own card 901 sets at 165 °C. A binary plant exists *because* the brine is too cool to flash. |
| 770 | Gas-turbine pressure ratio printed 5-8; cards 33 and 783 both say 11-16. |
| 1362 | Transonic keyed **M = 1**, which card 1359 correctly assigns to *sonic*. |

## 4. Defects found by working the physics

- **1321** — the volumetric change of a fluid under load keyed **"adhesion"**. It is
  volumetric strain, or compressibility; adhesion is intermolecular attraction (card 647).
- **1437** — a close-coupled vertical turbine pump installed underground keyed
  **"horizontal split case pump"**. It is a **submersible**, which is offered as option B.
- **246** — "heat exchangers typically involve" keyed **"none of these"**; option A (no work
  interaction) is exactly how the standard texts introduce them.
- **804** — "reheat has no effect on" keyed **heat added**. Reheat *is* a second combustor.
  All four printed quantities are affected; the one reheat leaves alone is the compressor
  work, which is not offered. Its mirror card 805 (intercooling / turbine work) is sound.
- **802, 803** — intercooling and reheat keyed as *raising* Brayton efficiency. They raise
  net work but **lower** efficiency unless a regenerator is fitted.
- **1399** — a "which is not correct" item with **two** incorrect options: the keyed 158.4
  torr (658.4 with the leading digit lost) and also 10.721 psia, where the true figure is
  12.73.
- **1267** — barometric fall with altitude printed "first slowly and then steeply". Pressure
  falls *exponentially* — steeply first.
- **1370** — the continuity condition keyed **"steady flow"**; steady is the *time* condition.

**Non-unique option sets** (no single right answer, so UNKNOWN): 197 (temperature, enthalpy
*and* internal energy all fall in a nozzle), 206, 211, 553 (three of four are not standard
atmosphere), 644 ("vacuum" and "below atmospheric" are the same), 708 (all four cause power
loss), 1220 (options A and B byte-identical), 1383.

## 5. One correction to my own earlier reading

I first marked card **72** ("pressure loss at the condenser → compressor power per unit
mass") as not following, reasoning that a condenser pressure drop must raise the discharge
pressure. Cards **212/213/214**, read together, show the source's model is the *internal*
one: the loss is inside the condenser, so the compressor still discharges at the condenser
inlet pressure while the liquid leaves at a lower pressure and lower enthalpy. That gives
work per unit mass flat, refrigerating effect up, heat rejected up, mass flow down — all
three cards agree, and card 72 follows. It is now confirmed with that reasoning recorded.

## 6. Worth telling John: whole runs of this sheet always key A

The key distribution over the 2,296 rows is roughly even overall (A 710, B 557, C 522,
D 507) — but not evenly *spread*. Cards ~500-799 are 193 A out of 320, and cards
~2000-2199 are 68 A out of 165. Reading them confirms the answers are right; the **options
have simply been re-ordered with the correct one first**, which is how the source printed
them.

The content is fine but those cards are useless as multiple choice — the answer is always
the top one. The cheap fix is to **shuffle options at deal time in the app** rather than
touch the data. Not done here; it is an app change, not a verification one.

## 7. Hygiene

- All verdicts keyed on **CardID**.
- Applied in three checkpoints so nothing was at risk of being lost mid-pass.
- Twin-inheritance rerun: 0 new rows (the IBONG pass had already drained the exact-stem twins).
- Post-commit spot check: 14 rows re-read from the built `bank.json`, including every
  UNKNOWN finding above — all correct.
- Lint: **0 hard violations**, 436 warnings (the unchanged known debt).
- `build-data` and `test-logic` green; `test-ui` still cannot run (needs `jsdom`, no registry
  access in the sandbox). `web/data` and both Android asset copies synced, md5 identical.

## 8. What remains

1. **PIPE Bank, the other 892 rows** — same method. They are still honestly `UNCHECKED`.
2. **MD Elements & MCQ (65)**, **MDSP IBONG (23)** and a few stragglers.
3. **UNKNOWN pool (2,077)** — the 2026-07-17 legacy plus this session's findings.
4. **Re-extraction queue** — the corrupted cells from part 2 (§4 of that record) plus the
   463-470 element swap and card 314's mismatched stem/option set.
5. **App suggestion** — shuffle option order at deal time (§6).
