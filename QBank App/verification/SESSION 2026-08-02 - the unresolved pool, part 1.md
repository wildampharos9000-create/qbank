# Session record — 2026-08-02: the unresolved pool, part 1

Starting the 1,572 unresolved cards, one at a time. This record covers the first **161**, all
from the `IBONG PIPE` sheet, which is the largest single block (717 of the 1,572).

Backup: `QBank App/backups/master-pre-unknown-20260802-005240/`.

Counts: 6,852 → **6,966 CONFIRMED**, 139 → 186 UNCHECKED, 1,572 → **1,411 UNKNOWN**.
**81% of the bank is now fact-verified.**

Of the 161: **114 confirmed, 42 left source-only, 5 moved to a defect finding.**

## 1. What these cards actually are

Almost all 717 carry the reason *"NEEDS REVIEW (2026-07-17 audit): prior verification
undocumented"*. They are not broken — they are the legacy rows that were demoted when the bank
was made honest, because nobody could show why the answer was right. They already have answers.
The work is to **solve each problem and see whether the printed answer survives**.

It mostly does. Of the 161 worked so far, 114 recomputed exactly.

## 2. The option sets give the method away

The most useful pattern in this pool: **the distractors are frequently the intermediate steps**,
which both confirms the intended solution and shows exactly where a student goes wrong.

- **Card 23** — iron casting quenched in a lake. The entropy change of the casting is −12.65 kJ/K
  (option A), the lake gains +16.97 (option B), and the total, 4.32, is the answer (option C).
  Stopping at either step lands on a printed choice.
- **Card 36** — heat loss from a standing person. Convection is 86.4 W (option A), radiation
  81.7 W (option B), total 168.1 W (option D).
- **Card 195** — heat pump versus resistance heating. $102 is the resistance bill (option C),
  $42.50 the heat-pump bill (option A), $59.50 the saving (option B).
- **Card 44** — fan velocity. Option C prints 4.39, which is the velocity **head in metres**;
  the answer, 9.28 m/s, is one square root further on.
- **Card 119** — dual cycle maximum temperature. Option A prints the same temperature in
  **kelvin** while labelling it °C. Working in the wrong scale lands on a printed option.

## 3. Recovering the missing data from the answer

Many stems are cut off before their last datum. Where the printed answer pins that datum to a
clean round figure, the recovery is recorded with the `[one stem datum recovered - weaker]`
grade so the inference stays visible. Twenty-two cards were settled this way, including:

| Card | What the answer implies the stem said |
|---|---|
| 15 | Diffuser inlet area **0.400 m²** |
| 21 | Final temperature **320 °F** |
| 26 | Actual output **180 kW** (so 195 kW is the exergy destroyed) |
| 35 | Evaporation time **30 minutes** |
| 82 | Fuel injected for **7 % of the stroke** |
| 104 | Tank pressure **1 MPa** |
| 132 | Cold liquid flow **10.0 kg/s** |
| 161 | Temperature rise **15 °C** |
| 167 | Piston needs **500 kPa** to lift |
| 213 | Pressure **172 kPa** (25 psi) |

## 4. Findings worth studying, not just verdicts

- **Card 109** — boiling point against pressure. The source uses a **straight-line fit** through
  its two data points and gets 449.5 °F. A proper Clausius-Clapeyron fit through the same points
  gives about 282 °F. The card is testing the reviewer's interpolation method, not steam
  behaviour, and it is worth knowing which one an exam wants.
- **Card 124** — "adiabatic, therefore ΔS = 0". True only if the process is also **reversible**.
  A real adiabatic compressor raises entropy.
- **Card 166** — a fan left running in a sealed room **heats** it, by 43 °C over ten hours.
- **Card 74** — the answer only works in the **English** specific-speed convention (hp and feet).
  The metric convention gives 64 kW, which is not on the list — so the item fixes its convention
  by its answer.
- **Card 48** — the Reynolds number only comes out at the printed value if the fluid's viscosity
  is 1.05 Pa·s, which is a thousand times water's. The problem is using an invented property.

## 5. Five cards where the arithmetic contradicts the card

- **14** — force on a tank bottom. The answer is 1.06 × 10⁹ dynes. Every option carries the right
  digits but the largest exponent offered is 10⁶ — **the correct value is off the end of the
  option set**.
- **54** — two-stage compressor exponent. The data give n = 1.326, which **is printed as option
  B**; the key points at 1.288, which follows from nothing.
- **56** — compressor power. The energy balance gives 4.45 kW; the key says 62.65 kW, fourteen
  times more, and no option is near the computed value.
- **78** — mass drop in an air tank. The printed data give 77.14 %, not offered; the keyed
  78.57 % needs a final pressure of 150 kPa rather than the printed 160 kPa.
- **105** — boiler tube volume flow. The 25 mm version computes to 0.821 li/s, which is **option
  A of card 106**, the 35 mm version. The stem has been paired with the wrong option set.

## 6. Hygiene

- Backup taken before the pass; all verdicts keyed on CardID; apply script reports how many rows
  it found and fails loudly on any it cannot place.
- Lint: **0 hard violations**, 652 warnings (known debt).
- `build-data` green, 8,563 rows; `web/data` and both Android asset copies synced, one md5.
- Spot check: 12 rows re-read from the built `bank.json` covering confirmations, defect findings
  and source-only rows — all correct.
- Wrapping, widths, frozen header and filters preserved.

## 7. Continued the same day — 102 more

A second stretch took the IBONG PIPE pool from card 174 to card 351. Counts after:
**7,045 CONFIRMED / 209 UNCHECKED / 1,309 UNKNOWN — 82.3% fact-verified.**

**A correction to my own work in part 1.** I had read card 48's answer (2,847) as a Reynolds
number and concluded the fluid must have a viscosity a thousand times water's. That was wrong.
Card 293 is the same problem with a different pipe, and between them they show the convention:
**the option sets are in thousands**. With water's real kinematic viscosity the answers come out
at 2.86 × 10⁶ and 2.25 × 10⁶ — i.e. 2,857 and 2,247 thousand, against the printed 2,847 and
2,241. Card 48's basis now says so.

**Two more corrupted stems recovered by working backwards:**

- **265** — "an impulse wheel produces 125 hp under a head of **2.0 ft**". Speed goes as √H, and
  the printed 17.5 % increase requires the original head to be **210 ft**. From 2 ft the answer
  would be a 1,104 % increase.
- **282** — fish "cooled at **10 °C**" from 20 °C would need no freezing and gives nothing like
  the answer. Read as **−10 °C**, the standard fish data give 24.38 TR exactly. A lost minus sign.

**Two options with the wrong unit printed on the right number:**

- **343** — the fan's air power works out to 25.68 kW. The option prints 25.64 and labels it
  **HP**.
- **316** — the crane lifts at 1.52 m/s. The option prints 1.52 and labels it **cm/s**.

**Card 291 settles card 240.** Both ask what pressure a 150 lb cylinder exerts; 291 says the
area is 40 in² and gives 25.8 kPa, which is right. Card 240 prints 50 in², for which the answer
would be 20.7 kPa — not among its options. The area on 240 is the corruption.

Also confirmed here: 336 uses exactly the use-factor relation that settled card 3054, which is
useful corroboration of that earlier judgement.

## 8. Third stretch — through card 449

Counts after: **7,087 CONFIRMED / 233 UNCHECKED / 1,243 UNKNOWN — 82.8% fact-verified.**
**329 of the unresolved pool are now done.**

**Two cards where the option set itself is corrupted:**

- **406** — actual COP of an ammonia machine. The answer is 10(3.516)/(15 × 0.746) = **3.14**.
  The four options are 10.14, 11.14, 12.14 and 13.14 — every one is ".14" with a spurious
  leading digit. The right answer isn't on the list because the first character of each option
  was mangled.
- **365** — asks for a fuel rate in **kg/hr** and every option is a **density in kg/m³**. The
  source page carries this question twice, once with density options and once with the rate
  options (36.21 kg/hr, which is what the data give). This copy got the wrong set.

**Card 442 is a good teaching item.** A compressor's work depends entirely on which process you
assume, and the option set contains all three: isothermal gives 179.4 hp (the key), the
n = 1.32 polytropic gives 220 hp, and adiabatic gives 228.6 hp — which is printed as option D.

**Card 357 is the clearest example yet of the intermediate-step pattern.** Options B, C and D
print 0.4197, 0.2260 and 0.2404 — the final specific volume, the initial specific volume, and
the saturated value at the starting pressure. Every wrong answer is a step in the working.

**Two more right-number-wrong-unit options:** card 428 gives a mass flow of 8.06 kg/s and labels
it kg/m³; card 316 (earlier) did the same with m/s and cm/s.

**Cards where the arithmetic reproduced a lost datum exactly:** 435 (exit enthalpy 660 kJ/kg,
itself printed as an option), 424 (0.1 mm gap, 0.4 Pa·s oil), 430 (85 °C), 402 (heat rejection
factor 1.32), 400 (0.5 kg/s), 385 (the two intermediate mixing temperatures).

## 9. Fourth stretch — through card 518

Counts after: **7,122 CONFIRMED / 253 UNCHECKED / 1,188 UNKNOWN — 83.2% fact-verified.**
**384 of the unresolved pool are now done.**

**Card 518 is the nicest item in this stretch.** A geothermal flash plant passes 4,000 kg/s of
brine, but only the 20 % that flashes to vapour reaches the turbine. 80 MW over 800 kg/s gives
100 kJ/kg. Divide by the full 4,000 kg/s instead and you get 20 kJ/kg — which is the whole trap.

**Card 488 needed the source to be read correctly.** As extracted it looks like a compressor
question and gives 783 kW. The source page shows the tail: *"Det the turbine work if the
temperature of the air entering the turbine is 1000 °C"* — which gives 2,038 kW, the printed
answer. The two differ by a factor of 2.6.

**Five cards turned out to be duplicates of Elements.xlsx cards already fact-verified** (507,
509, 511, 513, 517 against 2585–2589), so they inherit a real derivation rather than needing
one built again.

**Two more digit-level corruptions:**

- **487** — the fuel heat works out to 3,210.3 kW. The keyed option prints **3,121.10**: the
  same digits with the 2 and 1 swapped. The correct value is not on the list.
- **483** — the turbine work is 181.2 kJ. The key prints **171.2** — the leading 8 read as a 7.

**Card 480 has a corrupted option set**, and card 245 is the same question with a clean one
(430.8 gpm). Here the options read "726 m /", "993 m /", "19,200 m /" — the units truncated
mid-word and no option near the real answer.

**Data recovered from answers this stretch:** card 482 (75 % load on the Willans line), 484
(65 % pump efficiency), 500 (85 % overall efficiency), 472 (35 °C cooling water inlet), 460
(10 °F cold side), 463 (415 → 22 °C), 475 (a two-hour period).

## 10. Fifth stretch — through card 633

Counts after: **7,174 CONFIRMED / 267 UNCHECKED / 1,122 UNKNOWN — 83.8% fact-verified.**
**450 of the unresolved pool are now done**, and the IBONG PIPE block is down from 717 to 253.

**This stretch is mostly the Elements.xlsx questions appearing a second time.** The IBONG PIPE
sheet carries the same items with their opening clause lost, so 29 cards were settled by
pointing at the already-verified Elements twin, which holds the full derivation — cards 520,
523, 527, 530, 532, 542, 544, 547, 561, 567, 568, 571, 581, 582, 584, 586, 587, 589, 599, 601,
605, 608, 609, 611, 613, 614, 618, 620, 623–626, 628–631, 633.

**Recomputed in full this stretch:** 585 (Carnot on helium — the isentropic leg fixes the
temperature ratio at 6.231, so η = 83.95 %), 596 (fire hose at 45°, range v²/g = 22.9 m), 607
(diesel at r = 23, r_c = 2.25 → 65.6 %), 616, 604, 576, 519, 536, 546.

**Two data recovered from the answer:** card 526's wall thickness comes out at exactly 6 inches,
and card 610's actual air-fuel ratio at exactly 19 kg/kg.

**Card 598 — the source's own answer does not survive.** A 12 m tank of 6 m diameter draining
through a 100 mm hole at C_d = 0.98, from 12 m down to 6 m:

$$t = \frac{2A_t}{C_d A_o\sqrt{2g}}\left(\sqrt{h_1}-\sqrt{h_2}\right) = 1{,}659(1.0146) = 1{,}683\ \text{s} = 28.0\ \text{min}$$

That is **option D**. The source prints 24 minutes, and nothing in the geometry or the discharge
coefficient closes the gap.

**On the lint warning count.** It rose from 661 to 710, almost all in `STEM_TRUNC_SOFT`. That is
not new damage: the check only looks at cards that display as verified, so confirming a card
brings its pre-existing stem defect into scope. Inspecting the 228 flagged stems shows the great
majority are readable sentences missing a leading article ("flow work is equal to pressure times
___"), not genuinely truncated questions. Recorded as cosmetic debt rather than treated as a
regression.

## 11. What remains

**1,122 unresolved**, distributed as: MDSP IBONG 398, IBONG PIPE 253, ALCO Problem Sets 208,
PIPE Bank 153, MD Elements 42, and a tail of smaller pools.

Then the 964 worked solutions, of which 56 are drafted.
