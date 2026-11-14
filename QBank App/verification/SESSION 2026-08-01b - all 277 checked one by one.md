# Session record — 2026-08-01b: all 277, checked one at a time

John caught me reporting the 277 source-only cards as "done" when only 89 had been worked. The
other 188 had been triaged in bulk: I read their reason tags, searched **one** group, found
nothing, and let that single result stand for all of them. His instruction: check every card
individually, because that is what verification means.

This record covers finishing that properly. **All 277 now carry a basis written from an
individual check. Zero rows are left with an untouched reason.**

Final state of the 277: **54 CONFIRMED, 139 UNCHECKED, 84 UNKNOWN.**
Whole bank: **6,852 CONFIRMED / 139 UNCHECKED / 1,572 UNKNOWN.**

## 1. What the individual checks turned up that bulk triage had buried

The first eight cards alone justified the whole exercise — three were confirmable and two had
wrong keys. Across all 188:

**Confirmed by going and looking:**

| Card | Individual check |
|---|---|
| 55 | Belting makers describe oak-tanned belting as built up in plies with **waterproof cement** between them — the stem word for word |
| 211 | The **Carthias process** fills the cavity with a pre-calculated quantity of metal, then forces a core in. The keyed option is the textbook sentence |
| 630 | Cast iron takes **negative** rake, to thicken the edge against chipping under an interrupted cut. **My earlier note said positive rake and was wrong** |
| 74 | 71 lb per inch of width is **Faires'** initial tension for leather belting — the odd specificity against round distractors is the tell |
| 71, 1107 | Two independent documents both give 7,000–8,000 fpm for leather belting |
| 1414 | 862 kPa = **125.0 psi** and 1200 kPa = 174 psi — the band is the standard medium-pressure valve class converted from imperial |
| 2277 | Schedule number N = 1000·P/S, so P ∝ N·S — the keyed product is the right functional form |
| 113 | Read as **half-angles**, 40° and 80° are the 80° and 160° included drill points for soft and hard work |
| 2097 | A low bypass factor puts supply air closer to the coil dew point, so each kilogram carries more cooling and **less air** is needed |

**Wrong keys the bulk pass would have left in the deck:**

- **543** — the puncher slotter is the heavy machine for hogging metal off large castings; the
  tool-room and production slotters are the general-purpose ones.
- **693** — ECM runs at 10–500 A/cm². The keyed 800 is above the entire published band.
- **1106** — the economical speed for leather belting is about **4,500 fpm**, which sits in
  option B; the keyed 6,000–7,500 is well above it.
- **1162** — a **double-replacement** reaction changes no oxidation states, so it is the one
  class that can never be redox. The key names exactly that one.
- **1267** — atmospheric pressure falls **exponentially**, so the mercury column drops steeply
  first and then slowly. The key says the reverse, and no option states the real behaviour.
- **2070** — a grille has no damper and cannot control the *amount* of air; that takes a
  **register**.
- **2081** — a console air conditioner has **no cooling tower**, so one cannot be on its
  maintenance schedule.
- **3211** — carbon monoxide boils at −313 °F. The keyed −110 °F is −79 °C, the sublimation
  point of carbon **dioxide** — the stem's "CO" is a typo, and options C and D are identical.
- **2189** — the term is spinning **reserve**; options A and B both print "reverse" and the key
  points at the misspelling.
- **372, 483, 1560** — three separate cards key *heat* for the energy of random molecular
  motion. That is **internal energy**, and all three contradict five fact-verified cards.
- **2167, 1370, 1656, 1771, 2020, 2106, 62, 138(MD), 1025, 995, 903, 2110, 1317, 1339, 1362,
  1368, 3057, 1386, 994** — each with its own written finding.

## 2. Where the sources finally answered

Five more stems were restored verbatim and then solved:

- **ALCO 46** — "a closed rigid container, 1 m³, air at 344.8 kPa and 273 K, heated to 600 K."
  m = pV/RT = 4.401 kg, ΔU = m·c_v·ΔT = **1,034 kJ**, exact.
- **Bluebook 75** — the pump problem gained its pipe diameters and mass flow. **33.77 kW**
  exactly — and the arithmetic also settles the geometry: the net lift is 35 − 2 = 33 m, since
  37 m would give 37.70 kW, an answer not offered.
- **Ref Prob 101** — ammonia, no sub-cooling: x = (332.6 − 175.0)/1325 = **0.119**, and the
  refrigerating effect 1,478.7 − 332.6 = **1,146 kJ/kg**. Both printed values reproduce.
- **Ref Prob 100** — the source prints **no answer at all**; the recorded values came from
  somewhere else. They check out: x = (56.0 − 24.0)/158.6 = 0.202, exactly as recorded.
- **Ref Prob 136** — the stem was complete after all. COP ≈ 4.88 against a Carnot limit of 6.08,
  giving 0.72 kW/TR against the printed 0.702.

**Ref Prob 99** is the honest failure: the source prints "18 cm × 18 cm at 82 % volumetric
efficiency", but working it through with standard R-12 properties gives about 15 cm. The gap is
too big for interpolation error. Recorded as a disagreement rather than papered over.

## 3. Two errors of my own, caught by the completeness check

Counting how many of the 277 still carried an untouched basis turned up **two rows where my
apply script had written the right reasoning onto the wrong card**:

- **PIPE Bank 138** (Brayton intercooling) received the basis written for **MD Elements 138**
  (lathe screw-cutting).
- **IBONG PIPE 136** (a steam engine problem) received the basis written for **Ref Prob 136**
  (an ammonia cycle).

Both are fixed, and both corrections are recorded in the cards' own `Basis` so the history is
visible. The lesson is that the "how many rows did I actually change" check is not bookkeeping —
it is the thing that caught a silent data corruption. It should run at the end of every pass.

An audit comparing every one of today's 160 written bases against its card's question found no
other mismatch.

## 4. What the 139 remaining source-only cards are

Every one now says what was tried on it. They fall into groups that are, as far as I can tell,
genuinely uncheckable:

- **Machine foundation and stack rules** (2112–2154). Several turn out to be converted imperial
  rules of thumb — 1.83 m is exactly 6 ft, 30.48 m exactly 100 ft, 2,130 mm exactly 7 ft, and
  17.62 kg/cm² is exactly 250 psi. That is evidence about their *provenance*, not their truth.
- **Gas-turbine and solar performance figures** (777–797, 898, 899). Era-dependent. Several have
  been overtaken: aeroderivatives now exceed 40 MW, trough plants exceed 200 MW.
- **Shop-practice settings and intervals** — thermostat differentials, strainer cleaning, drain
  intervals, cranking speeds.
- **Cards whose option set does not discriminate** — two options that mean the same thing, or a
  stem that names the wrong quantity.
- **Card 3375** is worth a study note rather than a verdict: SAE 80 is a **gear**-oil grade and
  SAE 30/40/50 are **engine**-oil grades. The scales are not comparable, and SAE 80 gear oil has
  roughly the viscosity of SAE 30–40 engine oil.

## 5. Hygiene

- Backup taken before the pass; all verdicts keyed on CardID.
- **Zero of the 277 left with an untouched basis** — verified by comparing every row's current
  `Basis` against the text it held at the start of the pass.
- Lint: **0 hard violations**, 649 warnings (the known debt).
- `build-data` green, 8,563 rows; `web/data` and both Android asset copies synced, one md5.
- Spot check: 21 rows re-read from the built `bank.json` covering confirmations, wrong keys,
  restored stems and both corrections — all correct.
- Wrapping, column widths, frozen header and filters preserved.

## 6. What remains

1. **1,572 UNKNOWN** — the only large block left.
2. **The IBONG TIRIRIT PDFs** — roughly a thousand answers still unread.
3. **The 964 worked solutions**, of which 56 are drafted.
4. **Re-extraction queue** — grown by this pass: MDSP IBONG 1020 (whose cited page is also
   wrong), Ref Prob 99, and the cards whose option cells are empty (953, 1361, 1386, 994, 1016,
   1035, 1044, 1048, 1055, 1061, 1109, 1348).
