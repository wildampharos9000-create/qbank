# Session record — 2026-08-01: the 277 source-only cards

John's instruction: finish the cards before the solutions, and do the 277 source-only ones
before the 1,489 unresolved. This is that pass. It is also the first pass in this project that
actually **opened the original source files**, which is what step 2 of his workflow has asked
for since 31 July.

Backup: `QBank App/backups/master-pre-u277-20260801-181428/`.

Counts: 6,797 → **6,829 CONFIRMED**, 277 → **200 UNCHECKED**, 1,489 → **1,534 UNKNOWN**.

Of the 277: **32 confirmed**, **45 moved out of the study deck**, 200 left source-only.

## 1. The finding that matters most

45 cards were sitting at `UNCHECKED` **that should never have been dealt at all**.

`UNCHECKED` is supposed to mean "faithfully copied, truth not independently checked" — a card
worth studying with a caveat. But these 45 carried findings like *"the printed key does not hold
as stated"*, *"far below the published range"*, *"conflicts with the bank's own verified cards"*,
*"the stem is garbled"*. That is not an absence of evidence. That is positive evidence the card
is wrong or unreadable — and the app was still putting them in front of you.

They are now `UNKNOWN` and will not be dealt. Among them:

- **392 and 738** — both ask what a stud is, both key "none of the above", when "requires a nut"
  is offered and is true.
- **805 and 245** — stress relieving at 450–550 °F for cast steel and cast iron, against
  published ranges of 1,100–1,250 °F and 900–1,200 °F.
- **140** — the *maximum* velocity in a sewer keyed at 0.6 m/s, which is the standard *minimum*
  self-cleansing velocity.
- **88** — aluminium keyed as suitable for ammonia, against cards 952 and 1984 (both verified)
  which give iron and steel. Ammonia attacks aluminium and copper alloys.
- **802, 803, 2556, 2557** — intercooling and reheat keyed as *raising* Brayton efficiency.
- **246** — discontinuous chips keyed to copper, a ductile metal; they form on brittle materials.
- **1570** — wavelength-independent absorptivity keyed as something other than a gray body.

The lesson for the trust model: **"I could not verify this" and "I checked it and it is wrong"
are different states, and only the first is safe to study from.** The three-value model already
says so; the earlier passes were filing the second kind under the first.

## 2. Going to the sources finally paid

Every truncated stem was traced back to the document it came from. That resolved 48 cards, and
split them cleanly in two.

**Where the extraction lost the text — recovered and verified (16 cards):**

| Card | What was missing | Result |
|---|---|---|
| 59 | "...cannot be reduced to less than ___ of its maximum when the fan is operating" | ASHRAE 15 gives **one-quarter**. Key holds. |
| 89 | "...withstand a pressure at least ___ the design pressure" | ASHRAE 15 gives **3 times**. Key holds. |
| 267 | "...As a result of modification, thermal efficiency will:" | Reheat without regeneration **lowers** it. Key holds — and this is the bank's own source contradicting cards 802/803/2556/2557. |
| 110 | The whole ultimate analysis (C 69 %, H₂ 2.5 %, S 7 %) | Dulong gives O₂ = **3.5 %** exactly. |
| 117 | The whole volumetric analysis | CO₂ = **17.55 %** exactly — and the exactness proves the fourth gas is CO, not the printed "CO4". |
| 322 | "...if the pressure at the sea bed is 2,032.56 kPag" | 201.2 m = **1 furlong** exactly. |
| 540 | The entire opening sentence | Helium dropped 3000 m, ΔT = **9.44 °C**. |
| 550 | The opening and the full steam table | x = **79.45 %** exactly. |
| 617 | "A 500 kW Diesel engine operates at 101.3 kPaa and 27 °C in Calamba City" | **455.5 kW** — and the trick is that friction power does *not* derate with air density. |
| 972 | "Length of springs is 27 in." | δ = **9.95 in**. |
| 172 | "design for 18 250 hr" | **1971 mr** exactly. |
| 262 | "Determine the acceleration" | **1.17 m/s²** exactly. |

Also recovered and confirmed: 257 (specific speed 1.73 → impulse), 489 (352.7 kJ/kg), 594
(RH 94.1 %), 588 (594 °R), 559 (52.3 Hp), 3065, 3150, 3152, 3023, 3054, 3084, 2621, 2639.

**Where the source is broken too — re-extraction cannot help (12 cards):**

Cards 277, 1690, 1952, 1967, 3026, 3099, 3196, 3204, 3209, 19, 833, 445. In each case the
original spreadsheet or PDF prints exactly what the bank holds. Nothing was lost; the reviewer
never finished the sentence. Card 277 is the clearest: *"How do the following quantities change
when the simple ideal Rankine cycle is modified with?"* — the modification is missing in
listahan.xlsx itself, and it decides the answer (regeneration lowers the heat rejected, reheat
raises it). These need the printed book, not another extraction pass.

## 3. Three places the source's own answer is wrong

- **705** — "Generally steam turbines in power station operate at which of the following
  speeds?" The PDF prints its own answer as **4000 rpm**. That is not a synchronous speed at any
  standard frequency: 120f/p gives 3000 rpm at 50 Hz or 3600 at 60 Hz. The bank's key, 3000 rpm,
  is right and matches cards 831 and 2733.
- **3084** — 700 boiler hp at 34.5 lb/h gives **24,150 lb/h**, which is the bank's key. The
  source's column-F key says 21,000, which follows from nothing.
- **370** — the answer is exactly **2.000 times** what the standard method gives, because the
  source uses 0.455 m² per boiler hp here and 0.91 m² per boiler hp in the problem *directly
  above it on the same page*. One of the two is wrong. Left source-only pending the book.

## 4. Two cards where a datum had to be recovered

**3055** gives one temperature for two bodies, which would make the net radiation exchange zero.
Working back: ΔT = 665/7.0 = 95 K exactly, putting the second surface at 120 °C. **3067** says
both faces of a slab are at 150 °C, which would make it isothermal; the linear profile requires
the far face at 80 °C — a value that is itself printed as an option. Both are tagged
`[recomputed; one stem datum recovered - weaker]` so the inference stays visible. Neither
missing datum exists in Elements.xlsx, so re-extraction will not recover them.

## 5. What the 200 remaining source-only cards actually are

They are not a backlog of unchecked work — they are the residue that has no citable authority:

- **Machine foundation and stack design rules** (2112–2154): foundation depth as a multiple of
  engine stroke, bolt lengths, guy-wire angles, stack heights. One handbook table, no standard
  behind it. A web search for the stack figures returned only modern IS 6533 ratios, which do
  not address the same quantities.
- **Belt speeds and tensions** where the bank carries two reviewer lineages that disagree
  (cards 71/72 against 1106/1107/1108). Both are recorded; neither is picked.
- **Shop-practice numbers**: cutting speeds, drill point angles, colour codes for alloy bar,
  ECM current densities, service intervals.

These are safe to study with the caveat attached. They are honestly labelled, and the label is
the point.

## 6. Hygiene

- All verdicts keyed on **CardID**; applied after a fresh backup.
- **16 question stems were restored** — every one copied verbatim from the named source page,
  never reconstructed from a guess. Where the source itself is truncated, the truncation was
  preserved and recorded.
- Lint: **0 hard violations**, 646 warnings (unchanged debt).
- `build-data` green, 8,563 rows; `web/data` and both Android asset copies synced, one md5.
- Post-commit spot check: 24 rows re-read from the built `bank.json`, covering every category
  above — all correct.
- Text wrapping, column widths, frozen header and filters preserved.

## 7. What remains

1. **1,534 UNKNOWN** — now the only large block. It grew by 45 because of the reclassification
   above, which is the right direction: those cards were previously being dealt.
2. **The IBONG TIRIRIT PDFs** — around 1,000 answers still unread, `Ans. X` binding to the item
   above.
3. **The worked solutions** — 964 problems still written up only in the `Basis` column. 56 of
   the 275 Machine Design ones are drafted in
   `solutions/SOLUTIONS 2026-07-31 - MDSP IBONG.md`. **Also found: 795 rows point at
   `SOLUTIONS 2026-07-29.md` and that file contains only 113 of them** — the pointer was written
   by a template rather than by checking.
4. **Re-extraction queue for John** — the cards in §2 that need the printed book, plus the
   earlier queue.
5. **The two skill files are still stale.**
