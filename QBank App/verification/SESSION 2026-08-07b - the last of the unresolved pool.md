# Session record — 2026-08-07b: the last of the unresolved pool

Continues `SESSION 2026-08-07 - unresolved pool, part 2.md`.

Counts: 7,495 → **7,914 CONFIRMED**, 289 → 332 UNCHECKED, 779 → **317 UNKNOWN**.
**92.4 % of the bank is now fact-verified**, from 41 % on the morning of 29 July.

**Every card in the bank now carries a basis written from its own individual check.**
Zero rows are left with a short, stale or inherited reason. 563 cards were worked this
session, one at a time.

Backup: `QBank App/backups/master-post-unknown-20260807/`.
Working files (verdict scripts and the apply harness): `QBank App/verification/_work/`.

## 1. A stem restoration that had to be thrown away

The session opened by trying to restore MDSP IBONG stems verbatim from the IBONG TIRIRIT
PDFs, the same method that worked for the ALCO problem sets. It produced 47 restorations,
and **all 47 were reverted.**

The ALCO PDFs are single-column; the MDSP ones are two-column, and flattening the page text
interleaves the columns. So a "restored" stem came out as its own opening followed by a
sentence from the column beside it:

> **was:** A thin walled cylindrical pressure vessel is subjected to internal pressure which
> varies from 750 kPa to 3350 kPa continuously…
> **became:** …varies from 750 **High pressure vessels and pipes carrying high** kPa to 3550 kPa…

A first cleanliness filter caught 24 of the 47 by testing for lost numbers, spliced question
numbers and injected `Answer:` lines. Reading the surviving 23 by eye showed **that filter was
too weak — nearly all of them were bled too**, just more subtly (`A reamer is used to correct
the D. any of the above`). All 47 were reverted to the 2026-08-02 baseline.

The 49 ALCO restorations from the previous session were re-tested against the same integrity
check and came through clean, which is the difference a single-column source makes.

**Rule added:** do not restore stems from a two-column PDF using flattened page text. Read the
fragments to *solve* the card, never to write into it.

## 2. What the sources gave instead

Reading rather than writing turned out to be worth more. The IBONG TIRIRIT and ALCO PDFs print
**their own worked solutions**, and the shop-practice pages mark the correct option with an
asterisk. That made it possible to check not only the key but the reviewer's own arithmetic —
and the arithmetic is where several of them fail.

| Card | What the source's own solution shows |
|---|---|
| MDSP 40 | Its printed solution ends at 7,957.75 N, and **that value is not among its own four options** |
| MDSP 322 | Its printed solution ends at 45.93 in-lb, again not among its options |
| MDSP 252 | Its printed solution ends at N = 1.59 — while the card keys 2.34 |
| MDSP 356 | Its solution carries a decimal slip: the key length is a tenth of the real 318.3 mm |
| MDSP 93 | Its solution uses P = 7,500 lb throughout while its stem prints 75,000 lb |

## 3. The findings worth studying

**Answers that are the *ideal* value, with the friction thrown away.**
MDSP 974 asks for the torque to raise 10,000 lb on an ACME screw at f = 0.2. The key, 800 in-lb,
is almost exactly the *frictionless* torque (F·Dm/2)·tanλ = 796 in-lb. The real answer is
3,166 in-lb; 800 in-lb would mean 99 % efficiency.

**Answers that solve a different question than the stem asks.**
MDSP 317 gives a band-brake ratio of 3 and a *difference* of 5 kN. The answer 3.75 kN is what
you get from F₁ + F₂ = 5. The difference gives 7.5 kN, which is not offered.
MDSP 850 says "based on shear" and answers with the length based on *compression*.

**A stem number off by a factor of ten.** MDSP 93 (75,000 for 7,500 lb), MDSP 254 (4.83 for
48.3 kph), MDSP 987 (0.00400 for 0.0400 mm), MDSP 1037 (2,200 for 2,250 ft-lb),
IBONG PIPE 811 (every option a power of ten low on a force in dynes).

**Two cards keying the same question differently.** IBONG PIPE 1213/1324 key the belt initial
tension at 75 lb per inch of width; card 74 keys 71 and was fact-verified earlier as Faires'
figure. Both cannot be right, and the non-round 71 is the one that looks transcribed.

**ALCO 121 is worth working through.** Steam at 260 °C in a *rigid* container is heated until
it becomes saturated. The key, 828 kJ, is `ug` at the **original** 260 °C — it ignores the
constant-volume constraint. Following the constant-volume line to where it meets the saturated
vapour curve lands near 9.5 MPa, and the heat added is 779 kJ.

**ALCO 220** keys a brake mean effective pressure that, against the indicated mep the same stem
supplies, implies a mechanical efficiency of 41.7 %. Both meps are intensive, so the cylinder
count cannot rescue it. The physically coherent 667 kPa is not in the option set.

## 4. Cards that came right once the source filled a gap

Nine cards were confirmed by recovering a missing stem value from the source page rather than
fitting it to the answer — those carry `[recomputed]` in full. Where the value had to be fitted
to the answer instead, the basis says so and the grade ends `- weaker`:

- **ALCO 216** — indicated power works out at 16,124 kW; the key is exactly 80 % of it, so the
  truncated tail is a mechanical efficiency of 80 % and the question wants brake power.
- **ALCO 188** — a Prony brake reading of 6,400 lb (a round figure) reproduces the keyed 92.20 %.
- **ALCO 245** — the keyed energy is exactly 70.2 % of the water power, which is the printed
  90 % generator efficiency times a turbine efficiency of 78 %.
- **MDSP 311** — the beam length is 2 m, the only value giving both the printed static stress
  and the printed deflection.
- **MDSP 876** — the missing power is 50 kW exactly.
- **MDSP 1160** — the source page prints the cutting force (150 kg at 200 rpm) that the bank's
  stem lost, and the answer then reproduces exactly.

## 5. Two answer cells corrected

`Di ~ 12.15 in` on MDSP 1254 and 1408 was wrong, and had been written by an earlier pass of
mine. The turbine shaft's inside diameter is **9.59 in** — and the 37.3 % weight saving printed
alongside it proves the point, because that saving is measured against the *equivalent solid
shaft* (12.90 in), and 12.15 in would have given 71 %. Both cells now read
`Di = 9.59 in; %W saving = 37.3%`.

## 6. Hygiene

- Backup taken; every verdict keyed on CardID; **563 verdicts, 0 written twice**, 0 that failed
  to land exactly as written.
- **Prefix-error check run again** (the one that caught two silent corruptions on 1 August):
  every computational card's basis was tested for sharing at least one figure with its own stem.
  Fourteen were flagged and all fourteen explained — defect notices that quote no figures, and
  twin-inherited solutions that restate the data in SI (3,600 L/min written as 0.06 m³/s).
- Lint: **0 hard violations**, 847 warnings (tracked debt). Four hard violations appeared first
  and were fixed the established way — copying the **stored option verbatim** into the answer
  cell, never inventing text.
- `build-data` green, 8,563 rows; `web/data` and both Android asset copies synced, one md5.
- Spot check: 10 rows re-read from the built `bank.json` covering confirmations, wrong keys,
  corrected answer cells and open-answer cards — all correct.
- Wrapping, column widths, frozen header and filters preserved.

## 7. What remains

**317 unresolved**, every one of them now carrying a written reason. They fall into groups that
need something this bank does not contain:

1. **Needs the printed book** — stems truncated in the *source itself*, figure-dependent items
   ("the gear train shown below"), and option sets that were extracted from the wrong question.
2. **Source's own key is wrong** — recomputed and disagreed, with the disagreement named.
3. **Option set does not contain the right answer** — usually a decimal or a unit slip.

**332 source-only**, each read and left there on purpose: shop-practice intervals, era-dependent
figures, and items where two options mean the same thing.

Then the **964 worked solutions**, of which 56 are drafted.
