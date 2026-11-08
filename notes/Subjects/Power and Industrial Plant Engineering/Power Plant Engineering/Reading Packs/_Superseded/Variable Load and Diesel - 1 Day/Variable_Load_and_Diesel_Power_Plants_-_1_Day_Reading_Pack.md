---
type: reading-pack
area: Power Plant Engineering
topic: Variable Load and Diesel Power Plants
subtopic:
  - Load curves
  - Load duration curve
  - Demand and diversity factors
  - Diesel cycle
  - Engine performance
  - Altitude derating
  - Waste heat recovery
source: Agulan and Mallare, Lesson 3.0 Variable Load and Lesson 4.0 Diesel Power Plant decks
days: 1
status: unread
board-subject: PIPE
---

# Variable Load and Diesel Power Plants: A One-Day Reading Pack

> [!info] How this pack differs from the source decks
> This is a full reading-pack treatment of the Lesson 3 and Lesson 4 material, written to be read once slowly in a single day rather than skimmed. It covers `Lesson 3.0 Variable Load Problems` and its problem-solving companion, and `Lesson 4.0 Diesel Power Plant` (performance-analysis deck plus problem-solving deck), by Engr. Anthony Vic C. Agulan and Engr. Darren Efren D.C. Mallare, RMP. The key diagrams from the source decks are now embedded where they seem to help: the daily load curve and the load-duration curve, the distribution hierarchy behind the diversity factor, the diesel plant layout, the P-V and T-s Diesel cycle, the engine power-flow block, the waste-heat recovery boiler, and the heat balance. They render as Obsidian attachment embeds, so the nine image files delivered alongside this pack should sit in the vault `figures` folder (the same one the other reading packs draw from) for the pictures to appear. The surrounding prose still describes each diagram in enough detail that it can be redrawn from the words alone, since that tends to be worth more at review time than a picture only looked at.

**Sources extracted.** `Lesson_3_0_Variable_Load_Problems.pdf` (33 slides) and `Lesson_3_0_Variable_Load_Problems_Problem_Solving.pdf` (7 slides, definitions + 10 sample problems); `04_Diesel_Power_Plant_Performance_Analysis__Problems.pdf` (37 slides) and `Lesson_4_0_Diesel_Power_Plant_Problem_Solving.pdf` (10 slides, full formula sheet + 10 sample problems).

**What this document is.** Every definition, factor, formula, and worked idea from those four decks, transcribed and reorganized into a one-day sequence, with teaching notes written around them. Where a formula in the source was rendered as broken glyphs by the PDF extraction, it has been re-typeset in LaTeX. Where a number rests on an unstated assumption or a slide disagrees with itself, that is flagged in a note rather than silently corrected.

**Why one day and not more.** Neither of these lessons carries the deep state-fixing machinery that made the Rankine material a five-day job. Lesson 3 is almost entirely definitions and ratios: once you can tell the factors apart, the problems are arithmetic. Lesson 4 is a single formula sheet applied to an engine, plus one genuinely new idea (altitude derating). The two fit comfortably in one focused reading day, split into a morning half (Lesson 3) and an afternoon half (Lesson 4), with the drills interleaved.

**How to read this pack.** Three parts per half-day:

1. **What this half is for**: the specific competence being built.
2. **The teaching**: the reasoning, written to be read once slowly.
3. **Source material and worked problems**: the extracted slide content with full solutions.

---

## The one-day map

| Session | Competence being built | Source | Worked problems |
|---|---|---|---|
| Morning A | The variable-load vocabulary: load curves, the load duration curve, and what each tells you | L3 deck slides 4–12 | — |
| Morning B | The factors, told apart and applied: demand, load, diversity, capacity, use, and the rest | L3 problem deck 1–3 | P1–P5 |
| Morning C | Multi-consumer and unit-selection problems | L3 problem deck 6 | P4, P7, P8, P10 |
| Afternoon A | The diesel plant as a system, and the Diesel cycle | L4 problem deck 1–4 | — |
| Afternoon B | The engine performance sheet: fuel energy, power ladder, efficiencies, consumption | L4 perf deck 2–7; L4 problem deck 5–7 | P1, P9, P10 |
| Afternoon C | Altitude derating and waste-heat recovery | L4 perf deck 8–9; L4 problem deck 8–9 | P5, P8, P7 |

---

## Notation used throughout

| Symbol | Meaning | Usual units |
|---|---|---|
| Max. Demand | greatest load during the period | kW or MW |
| Avg. Load | energy over the period divided by its hours | kW or MW |
| Connected Load | sum of continuous ratings of all connected equipment | kW |
| $DF$ | demand factor | dimensionless, $<1$ |
| $LF$ | load factor | dimensionless, $<1$ |
| Div.F | diversity factor | dimensionless, $>1$ |
| $PCF$ | plant capacity factor | dimensionless |
| $UF$ | plant use factor (output factor) | dimensionless |
| $m_f$ | mass flow rate of fuel | kg/hr or kg/s |
| $m_a,\ m_g$ | mass flow rate of intake air, of exhaust gas | kg/s |
| $Q_h,\ GCV,\ HHV$ | higher (gross) heating value of fuel | kJ/kg |
| $NCV,\ LHV$ | net (lower) heating value of fuel | kJ/kg |
| $IP,\ BP,\ FP,\ EP$ | indicated, brake, friction, electrical power | kW |
| $V_D$ | volume displacement (swept volume per unit time) | m³/s |
| $IMEP,\ BMEP$ | indicated, brake mean effective pressure | kPa |
| $e_m,\ e_g$ | mechanical, generator efficiency | dimensionless |
| $e_{ti},\ e_{tb},\ e_{tc}$ | indicated, brake, combined thermal efficiency | dimensionless |
| $SFC$ (ISFC/BSFC/CSFC) | specific fuel consumption | kg/kW-hr |
| $HR$ (IHR/EHR/EGHR) | heat rate | kJ/kW-hr |

**Basis convention.** Lesson 3 quantities are energies (kWh) and rates (kW) over a stated period — a day, a year of 8760 hours. Lesson 4 quantities are per-unit-time rates (per hour or per second); watch which one a diesel problem uses, because fuel is often given per hour while air is given per minute or per second, and one of the two must be converted before they can be combined.

---

## Reference constants used by these decks

| Quantity | Value |
|---|---|
| Hours in a year | 8760 |
| 1 horsepower | 0.746 kW |
| 1 horsepower | 33,000 ft·lb/min |
| Latent heat of water vapor at 25 °C (for NCV) | 2442.3 kJ/kg |
| ASME heating-value constant | $Q_h = 41{,}130 + 139.6(°API)$ kJ/kg |
| Bureau of Standards heating value | $Q_h = 51{,}716 + 8793.8(SG)^2$ kJ/kg |
| Sea-level standard pressure | 29.92 inHg |
| Sea-level standard temperature | 520 °R |
| Temperature lapse (altitude derating) | 3.6 °F per 1000 ft |
| Pressure lapse (altitude derating) | 1 inHg per 1000 ft |
| 1 meter | 3.2808 ft |
| Typical diesel heat balance | 34% brake / 30% cooling / 26% exhaust / 10% friction+radiation |

---

# Morning — Lesson 3: Variable Load

## Morning A — The vocabulary of a varying load

### What this session is for

The competence here is reading a load curve for everything it tells you, and knowing the difference between the two curves that get drawn from the same data. No arithmetic yet; this is the vocabulary that every Lesson 3 problem is phrased in.

### The teaching

A power station never sees a constant load. Consumers switch things on and off at their own convenience, and those decisions do not coordinate, so the total load rises and falls through the day. That single fact — the *variable load* — is what the whole lesson is about, and it has two direct consequences the deck insists on. First, the plant needs more equipment than its average load would suggest, because it has to follow the peaks. Second, production cost rises, because a generator runs most efficiently near its rated capacity and poorly at light load, so plants install several differently-sized units to keep most of them near full load. Everything else in the lesson is machinery for describing that variation precisely enough to size and cost a plant against it.

The primary description is the **load curve**: load on the vertical axis, time on the horizontal, plotted chronologically. A *daily* load curve records the load hour by hour across 24 hours. A *monthly* curve averages the daily curves of a month and is used to set energy rates. A *yearly* curve is built from the monthly ones and is used to find the annual load factor. The daily curve is the workhorse, and it is worth memorizing exactly what can be read off it, because problems ask for these one at a time:

- the variation of load through the day (its whole point),
- the units generated that day — the **area under the curve**,
- the day's **maximum demand** — the curve's highest point,
- the **average load** — that area divided by 24 hours,
- the **load factor** — the area under the curve divided by the area of the enclosing rectangle (peak times 24 h),
- guidance on the size and number of generating units, and the basis for the operating schedule.

![[load_curve_daily.jpeg]]
*A daily load curve, load in MW plotted against the hour of the day. The area under it is that day's energy, its highest point is the maximum demand, its height averaged over 24 hours is the average load, and the ratio of the area to the enclosing peak-by-24-hour rectangle is the load factor.*

The second curve is the **load duration curve**, and the only thing that changes is the sorting. Take the same load readings and arrange them from largest to smallest instead of by clock time: highest load at the left, tailing down to the right. You have thrown away *when* each load occurred, but you have made *how long* each load level persisted jump straight off the page — the curve now reads directly as "the load equaled or exceeded this value for this many hours." Because you only reordered the readings, the area underneath is unchanged, so the load duration curve encloses exactly the same energy as the load curve it came from. Extend the horizontal axis to a full 8760 hours and you have the *annual load duration curve*, which is what you actually lay units against when deciding what runs all year (base load) and what runs only for short peaks (peak load).

![[load_vs_duration_curve.jpeg]]
*The same day's readings shown twice: as a chronological load curve (i), and re-sorted from largest to smallest as a load duration curve (ii). Since only the ordering changes, the area under the two curves, and so the energy they enclose, appears to stay the same.*

> [!tip] Why the sorting matters
> The chronological curve answers "what was the load at 3 p.m.?" The duration curve answers "how many hours all year was the load above 400 MW?" The second question is the one that sizes a base-load unit, because a unit you intend to run flat-out all year needs to sit under the part of the duration curve that is tall for many hours. This is the single reason the duration curve exists.

### Source material

From L3 deck slides 6–12 and the problem deck's definition pages: the three load-curve periods (daily/monthly/yearly), the seven readings available from a daily curve, and the load duration curve with its equal-area property and its 8760-hour annual extension.

---

## Morning B — The factors, told apart

### What this session is for

Every numerical Lesson 3 problem is a ratio of two of a small set of quantities. The competence is knowing which ratio is being asked for by name, and — the part students lose marks on — not confusing demand factor, load factor, and diversity factor with one another. Get the names straight and the arithmetic is trivial.

### The teaching

There are really only a handful of base quantities: connected load, maximum demand, average load, plant capacity, and energy generated. Every "factor" is one divided by another. Here is the full set the problem deck lists, each with the question it answers.

**Demand factor** $= \dfrac{\text{Maximum Demand}}{\text{Connected Load}}$. "Of everything plugged in, how much actually runs at the busiest moment?" Never all of it, so this is below 1. It is what you use to turn a nameplate connected load into a realistic peak.

**Average load** $= \dfrac{\text{energy in kWh}}{\text{number of hours}}$. Not a ratio of two loads, just energy spread evenly over time.

**Load factor** $= \dfrac{\text{Average Load}}{\text{Maximum Demand (Peak)}}$. "How steady is the demand?" A flat, boring profile scores near 1; a spiky one scores low. High load factor means cheaper power per unit, because it means a smaller peak for the same energy, hence a smaller and better-utilized plant.

**Diversity factor** $= \dfrac{\text{sum of individual maximum demands}}{\text{maximum simultaneous (coincident) demand}}$. "Do the customers' peaks miss each other?" They do, because people peak at different times, so the sum of the separate peaks overshoots the true combined peak and the ratio comes out **above 1**. This is the one factor greater than 1, and that sign is the fastest way to catch a setup error.

**Plant capacity factor** $= \dfrac{\text{actual energy produced}}{\text{maximum possible energy for the period}}$, and annually $= \dfrac{\text{annual kWh}}{\text{plant capacity} \times 8760}$. How much of the plant's theoretical annual output it actually delivered; a measure of reserve sitting idle.

**Plant use factor (output factor)** $= \dfrac{\text{annual kWh}}{\text{plant capacity} \times \text{hours actually operated}}$. Same numerator as capacity factor, but the denominator counts only the hours the plant was running, not all 8760. So use factor is always at least as large as capacity factor, and their ratio is exactly the fraction of the year the plant ran: $\dfrac{PCF}{UF} = \dfrac{\text{hours operated}}{8760}$.

**Utilization factor** $= \dfrac{\text{maximum demand of the system}}{\text{rated capacity of the system}}$. **Operation factor** $= \dfrac{\text{duration of actual service}}{\text{total duration considered}}$. **Plant factor** $= \dfrac{\text{average load}}{\text{rating of the equipment}}$. **Reserve over peak** $= \text{plant capacity} - \text{peak load}$ (a difference, not a ratio).

> [!tip] The one-line separator
> Demand factor and load factor are *fractions of a single system* (both below 1). Diversity factor is a *comparison across many customers* (above 1). Capacity factor and use factor share a numerator and differ only in whether the denominator counts all hours or only running hours. If you can place a problem into one of those three buckets from its wording, you have already chosen the formula.

There is also a cluster of reserve and status terms that carry no formula but get tested as definitions. Sort them by two yes/no questions — *is it running?* and *is it carrying load?* **Cold reserve** is not running (an idle spare). **Hot reserve** is running but not carrying load (warmed up, idling). **Spinning reserve** is running, synchronized to the bus, and ready to pick up load instantly. Readiness increases cold → hot → spinning. Separately: **firm power** is guaranteed even in emergencies; **dump power** is surplus hydropower from excess water; **prime power** is the maximum constantly available for conversion; **base-load plants** (steam, hydro, geothermal, nuclear, wind, solar, run-of-river) are the efficient marathoners run all day; **peak-load plants** (diesel, gas turbine, pumped storage, hydro) are the quick sprinters fired up for short spikes.

![[base_peak_load_division.jpeg]]
*One way base-load and peak-load plant might divide a load curve, here with hydro carrying the steady base and steam taking the peaks, drawn for a high-flow day and a low-flow day. The division is not fixed; it shifts as conditions change.*

### Worked problems

> [!example] P1 — Annual energy from load factor
> Maximum demand on a station is 100 MW; the annual load factor is 40%. Find the total energy generated in a year.

Load factor relates average to peak, and energy is average times hours.

$$\text{Avg. Load} = LF \times \text{Max. Demand} = 0.40 \times 100\ \text{MW} = 40\ \text{MW}$$
$$E = \text{Avg. Load} \times 8760\ \text{hr} = 40{,}000\ \text{kW} \times 8760\ \text{hr}$$

> [!success] Answer
> $$E = 3.504\times10^{8}\ \text{kWh} = 350.4\ \text{million kWh per year}$$

> [!example] P2 — Demand factor and load factor together
> Connected load 43 MW, maximum demand 20 MW, units generated $61.5\times10^{6}$ kWh per annum. Find (a) demand factor, (b) load factor.

$$DF = \frac{\text{Max. Demand}}{\text{Connected Load}} = \frac{20\ \text{MW}}{43\ \text{MW}}$$

> [!success] Answer (a)
> $$DF = 0.465$$

$$\text{Avg. Load} = \frac{61.5\times10^{6}\ \text{kWh}}{8760\ \text{hr}} = 7020.5\ \text{kW} = 7.02\ \text{MW}$$
$$LF = \frac{\text{Avg. Load}}{\text{Max. Demand}} = \frac{7.02\ \text{MW}}{20\ \text{MW}}$$

> [!success] Answer (b)
> $$LF = 0.351\ (35.1\%)$$

> [!example] P3 — Annual load factor with a shaped daily cycle and maintenance
> A 100 MW station delivers 100 MW for 2 hours, 50 MW for 6 hours, and is shut down the rest of each day. It is also shut down 45 days a year for maintenance. Find the annual load factor.

Daily energy first, then scale to operating days, then compare to the annual peak-times-8760 rectangle.

$$E_\text{day} = 100\ \text{MW}\times2\ \text{h} + 50\ \text{MW}\times6\ \text{h} = 200 + 300 = 500\ \text{MWh/day}$$
$$\text{operating days} = 365 - 45 = 320$$
$$E_\text{year} = 500\ \text{MWh}\times320 = 160{,}000\ \text{MWh}$$
$$LF = \frac{E_\text{year}}{\text{Peak}\times8760} = \frac{160{,}000\ \text{MWh}}{100\ \text{MW}\times8760\ \text{h}}$$

> [!success] Answer
> $$LF = 0.1826\ (18.26\%)$$

> [!example] P5 — Hours operated from use and capacity factors
> A plant has a use factor of 48.5% and a capacity factor of 42.4%. How many hours did it operate during the year?

The two factors share a numerator (annual kWh), so their ratio strips the plant capacity out and leaves the hours ratio.

$$\frac{PCF}{UF} = \frac{\text{annual kWh}/(\text{cap}\times8760)}{\text{annual kWh}/(\text{cap}\times\text{hours})} = \frac{\text{hours}}{8760}$$
$$\text{hours} = 8760\times\frac{0.424}{0.485}$$

> [!success] Answer
> $$\text{hours operated} = 7658\ \text{hr}$$

> [!example] P9 — Reserve capacity from load and capacity factors
> Maximum demand 15,000 kW, annual load factor 50%, plant capacity factor 40%. Find the reserve capacity of the plant.

Average load from the load factor, then plant capacity from the capacity factor (both share that average load and the same 8760 hours), then subtract the peak.

$$\text{Avg. Load} = 0.50\times15{,}000 = 7500\ \text{kW}$$
$$\text{Plant Capacity} = \frac{\text{Avg. Load}}{PCF} = \frac{7500}{0.40} = 18{,}750\ \text{kW}$$
$$\text{Reserve} = \text{Plant Capacity} - \text{Max. Demand} = 18{,}750 - 15{,}000$$

> [!success] Answer
> $$\text{Reserve capacity} = 3750\ \text{kW}$$

---

## Morning C — Many consumers and choosing units

### What this session is for

The remaining Lesson 3 problems put diversity factor to work across a group of consumers, and add the qualitative-but-tested skill of picking generating units to fit a load curve. The competence is chaining demand factor and diversity factor in the right order, and knowing the unit-selection rules.

### The teaching

For a group of dissimilar consumers, the maximum demand the *station* must meet is not the sum of everybody's connected loads. Two reductions apply in sequence. First, each consumer's own maximum demand is its connected load times its demand factor (not everything it owns runs at once). Second, those individual maxima do not all peak together, so the coincident demand on the shared equipment is the sum of individual maxima *divided* by the diversity factor between them. The deck's tabulated problem (P4) layers this: connected load and demand factor give each class's own peak, a group diversity factor reduces within a class, and a peak diversity factor reduces again at the point where classes combine. The mechanical rule to carry away: **demand factor multiplies down, diversity factor divides down**, and you apply them from the consumer end toward the station.

![[diversity_hierarchy.jpeg]]
*The feeder, distribution-transformer, and consumer hierarchy that the two reductions run along. Reading upward from consumers a, b, and c, demand factor first scales each connected load down to that consumer's own peak, and diversity factor then scales the combined peaks down again at each shared point on the way to the station.*

Unit selection is governed by five rules the deck lists, and they trade off cost against fit. Units should approximately fit the annual load curve. Prefer units of *different* capacities, because identical units are cheaper but rarely match a varying load. Total capacity should exceed maximum demand by 15–20% for future growth. Keep a spare unit for repair and overhaul. And resist the temptation to use many tiny units purely to trace the curve precisely, because cost per kW rises as unit size falls. Interconnecting stations sharpens all of this: it lets peak loads be exchanged, keeps efficient plants running continuously while inefficient ones cover only peaks, raises the system diversity factor, reduces the total reserve that must be carried, and improves reliability when one station trips.

### Worked problems

> [!example] P7 — Chaining group diversity and system diversity
> Loads: Domestic — max demand 1500 kW, group diversity 1.2, demand factor 0.8. Commercial — 2000 kW, 1.1, 0.9. Industrial — 10,000 kW, 1.25, 1.0. Overall system diversity 1.35. Find (a) the maximum demand on the station and (b) the connected load of each type.

Work each direction of the chain separately. For the station demand, reduce each class's stated max demand by its group diversity to get the class's coincident demand, sum them, then divide by the system diversity.

$$\text{Domestic coincident} = \frac{1500}{1.2} = 1250\ \text{kW}$$
$$\text{Commercial coincident} = \frac{2000}{1.1} = 1818.2\ \text{kW}$$
$$\text{Industrial coincident} = \frac{10{,}000}{1.25} = 8000\ \text{kW}$$
$$\sum = 1250 + 1818.2 + 8000 = 11{,}068.2\ \text{kW}$$
$$\text{Station Max. Demand} = \frac{11{,}068.2}{1.35}$$

> [!success] Answer (a)
> $$\text{Station Max. Demand} = 8199\ \text{kW} \approx 8.20\ \text{MW}$$

For connected load, run the other reduction: connected load = maximum demand ÷ demand factor.

$$\text{Domestic} = \frac{1500}{0.8} = 1875\ \text{kW}\qquad \text{Commercial} = \frac{2000}{0.9} = 2222.2\ \text{kW}\qquad \text{Industrial} = \frac{10{,}000}{1.0} = 10{,}000\ \text{kW}$$

> [!success] Answer (b)
> $$\text{Connected loads: Domestic } 1875\ \text{kW},\ \text{Commercial } 2222\ \text{kW},\ \text{Industrial } 10{,}000\ \text{kW}$$

> [!example] P8 — Sizing and unit count from region peaks
> A station supplies four regions with peak loads 10, 5, 8, and 7 MW. Station diversity factor 1.5, average annual load factor 60%. Find (a) the station maximum demand, (b) the annual energy supplied, (c) a suggested installed capacity and number of units.

$$\text{Station Max. Demand} = \frac{\sum \text{regional peaks}}{\text{Div.F}} = \frac{10+5+8+7}{1.5} = \frac{30}{1.5}$$

> [!success] Answer (a)
> $$\text{Station Max. Demand} = 20\ \text{MW}$$

$$\text{Avg. Load} = LF\times\text{Max. Demand} = 0.60\times20 = 12\ \text{MW}$$
$$E_\text{year} = 12\ \text{MW}\times8760\ \text{h}$$

> [!success] Answer (b)
> $$E_\text{year} = 105{,}120\ \text{MWh} = 1.0512\times10^{8}\ \text{kWh}$$

For (c), apply the 15–20% reserve rule to the 20 MW peak and pick a small set of differently-sized units. Installed capacity around $20\times1.20 = 24$ MW; a workable set is, for example, units of 10 + 8 + 5 + a small spare, or 3 × 8 MW with margin — the deck accepts any defensible set that exceeds the peak by roughly 15–20% and uses differing sizes with a spare.

> [!success] Answer (c)
> $$\text{Installed} \approx 24\ \text{MW};\ \text{e.g. }10+8+5\ \text{MW with a spare unit for overhaul}$$

> [!info] P4 and P10 in brief
> **P4** is the tabulated 13-class problem: for each class compute individual max demand = connected load × demand factor, apply the group diversity factor within the class and the peak diversity factor where classes combine, then sum. It is P7's method repeated thirteen times; no new idea. **P10** hands you a piecewise-linear daily curve of ten points and asks you to plot the chronological curve, choose up to three units from {10, 20, 30, 40, 50} MW for best efficiency and capacity factor, and find the utilization factor with the reserve equal to the longest-running unit. It is a unit-selection exercise, not a formula plug; the discipline is to read the sustained load levels off the curve and match unit sizes to the flat stretches.

---

# Afternoon — Lesson 4: Diesel Power Plant

## Afternoon A — The plant as a system, and the Diesel cycle

### What this session is for

Before any arithmetic, the competence is knowing what a diesel plant is for, what its seven support systems do, and the four strokes of the cycle it runs on. This frames every performance number that follows.

### The teaching

A diesel power plant uses a compression-ignition engine as its prime mover. It is not the choice for large-scale generation — diesel fuel is expensive and the plant tops out around 50 MW — but it is the choice wherever you need small scale, fast response, or power somewhere the grid does not reach. That is why Lesson 3 filed it under *peak-load* and *standby* plants: it starts quickly, follows load easily, needs little cooling water, and runs with a small crew, at the cost of high fuel and maintenance cost, noise, and a short service life. The energy chain is three links: fuel chemical energy → engine mechanical energy → generator electrical energy.

The cycle is the **Diesel cycle**, the constant-pressure cycle, in two- or four-stroke form. The four-stroke story is worth being able to recite because it explains where the constant-pressure combustion sits: **intake** (only air drawn in, intake valve open), **compression** (both valves shut, piston rises, air heats enormously), **power** (fuel injected near top dead center, the heat of compression ignites it without a spark, and the piston is pushed down while combustion holds pressure roughly constant), and **exhaust** (piston rises, burnt gas pushed out). On the P-V diagram this is: isentropic compression up, a short constant-pressure heat-addition to the right, isentropic expansion down, and constant-volume heat rejection closing the loop. The compression-and-power strokes with valves shut are the standard *closed-system* example from Lesson 1 — worth noticing, because it is the one place the closed-system first law ($Q - W = \Delta U$) actually applies inside a power plant.

![[diesel_cycle_pv_ts.jpeg]]
*The ideal Diesel (constant-pressure) cycle on P-V and T-s axes: isentropic compression 1 to 2, constant-pressure heat addition 2 to 3, isentropic expansion 3 to 4, and constant-volume heat rejection 4 to 1.*

Seven support systems keep it running, and each maps to an obvious need. **Starting** brings it from standstill to firing speed (compressed air, self-starter, or battery motor). **Fuel supply** runs storage tank → transfer pump → day tank → filter → injection pump → injectors. **Air intake** filters and delivers combustion air. **Exhaust** vents gas through a silencer. **Cooling** carries heat off the cylinders (air-cooled for small engines, water-cooled for large). **Lubrication** keeps friction and wear down. Read the seven as: get it started, feed it fuel, feed it air, get rid of the exhaust, keep it cool, keep it oiled.

![[diesel_plant_layout.jpeg]]
*A typical diesel plant layout, with the fuel, air-intake, exhaust, cooling, and lubrication systems arranged around the engine and the generator on the shaft. It may be worth tracing each of the seven support systems through this figure once.*

### Source material

L4 problem deck slides 1–4: working principle, the four-stroke cycle, the seven major components, and the advantages/disadvantages/applications lists. No calculation here; this is the frame.

---

## Afternoon B — The engine performance sheet

### What this session is for

This is the heart of Lesson 4: one formula sheet applied to an engine. The competence is the *power ladder* — following the energy from fuel down to the terminals — because once that ordering is in your head, every efficiency, consumption, and heat-rate formula reads off it directly instead of being memorized separately.

### The teaching

Start with the fuel. The energy chargeable to the engine is $E_c = m_f Q_h$, fuel mass flow times higher heating value. When $Q_h$ is not handed to you, three empirical correlations produce it, and you pick by what you are given: from API gravity use ASME, $Q_h = 41{,}130 + 139.6(°API)$; from specific gravity use Bureau of Standards, $Q_h = 51{,}716 + 8793.8(SG)^2$; from the chemical formula use the carbon-hydrogen split, $Q_h = 13{,}500\,C + 60{,}890\,H$ (BTU/lb). These are shortcuts, not physics you derive. The one *concept* in this group is net versus gross heating value: burning the hydrogen in the fuel makes water, and if that water leaves as vapor it carries away its latent heat for good, so $NCV = GCV - Q_L$ with $Q_L = 2442.3\,[9(0.26 - 0.15\,SG)]$. Use gross for boiler-style accounting, net when the exhaust water genuinely leaves as steam.

Now the **power ladder**, the single most useful idea in the lesson. Energy flows downhill through the engine and every quantity clips onto one rung:

$$\underbrace{m_f Q_h}_{\text{fuel energy}} \;\longrightarrow\; \underbrace{IP}_{\substack{\text{indicated}\\ \text{(inside the cylinder)}}} \;\xrightarrow{-\,FP}\; \underbrace{BP}_{\substack{\text{brake}\\ \text{(at the shaft)}}} \;\xrightarrow{\times\,e_g}\; \underbrace{EP}_{\substack{\text{electrical}\\ \text{(at the terminals)}}}$$

Indicated power is what the burning gas develops inside the cylinder, $IP = IMEP \times V_D$. Brake power is what survives friction to reach the shaft, and it has three faces depending on what you are given: $BP = BMEP \times V_D$, or $BP = 2\pi TN$ from torque and speed (in kW with $T$ in kN·m and $N$ in rev/s), or $BP = \frac{2\pi TN}{33{,}000}$ in horsepower with imperial units. Friction power is just the toll between them, $FP = IP - BP$. Electrical power is brake power after the generator, $EP = e_g \times BP$.

![[diesel_power_flow.jpeg]]
*The same ladder as the source deck draws it. Air and fuel enter the engine, indicated power forms inside the cylinder, brake power (indicated power less friction) leaves at the shaft, and the generator with its exciter carries it out to the terminals as electrical power.*

Volume displacement feeds the two mean-effective-pressure formulas and differs between stroke types because a four-stroke fires only every other revolution: $V_D = \frac{\pi}{4}D^2 L N c$ for a two-stroke and $V_D = \frac{\pi}{4}D^2 L \frac{N}{2} c$ for a four-stroke (bore $D$, stroke $L$, speed $N$, cylinders $c$). Piston speed is $PS = 2LN$. Air-fuel ratio is $A/F = m_a/m_f$ with air mass from the ideal gas law $m_a = PV/RT$.

Every efficiency is one rung of the ladder over another, so you never memorize them, you read them:

$$e_m = \frac{BP}{IP}\ \text{(shaft ÷ cylinder)}\qquad e_g = \frac{EP}{BP}\ \text{(terminals ÷ shaft)}$$
$$e_{ti} = \frac{IP}{m_f Q_h}\qquad e_{tb} = \frac{BP}{m_f Q_h}\qquad e_{tc} = \frac{EP}{m_f Q_h}$$

The three thermal efficiencies are each rung measured against the *same* fuel energy at the top of the ladder — indicated, brake, or combined, depending on which rung you stop at.

Fuel consumption and heat rate are the same idea twice: "how much fuel per unit of output." Specific fuel consumption counts fuel by *mass*; heat rate counts the identical fuel by its *energy* (the mass version times $Q_h$). Each is then divided by whichever rung you care about:

$$SFC = \frac{m_f \times 3600}{IP,\ BP,\ \text{or}\ EP}\ \left[\frac{\text{kg}}{\text{kW-hr}}\right]\qquad HR = \frac{m_f \times 3600 \times Q_h}{IP,\ BP,\ \text{or}\ EP}\ \left[\frac{\text{kJ}}{\text{kW-hr}}\right]$$

The $3600$ only converts per-second to per-hour. Lower is better for all of them. The generator's synchronous speed closes the sheet, $N = \frac{120f}{P}$ (frequency $f$, poles $P$), along with the mass balance $m_a + m_f = m_g$ and the cooling loss $= m_w C_p (t_2 - t_1)$.

> [!tip] The whole sheet in one sentence
> Fuel energy at the top; IP, BP, EP as three descending rungs; efficiencies are rung-over-rung; SFC and heat rate are fuel-per-rung (by mass or by energy). If you can draw the ladder you can reconstruct all twelve of those formulas from four ideas.

### Worked problems

> [!example] P1 — Brake thermal efficiency from a fuel test
> An engine develops 154 BHP steadily for 30 minutes, consuming 15.34 kg of fuel. The fuel tested at a 15.6 °C reference showed SG = 0.905. Find the brake thermal efficiency based on BHP and $Q_h$.

Convert power to kW, fuel to a per-hour rate, and get $Q_h$ from SG via API and the ASME formula.

$$BP = 154\ \text{hp}\times0.746\ \tfrac{\text{kW}}{\text{hp}} = 114.88\ \text{kW}$$
$$m_f = \frac{15.34\ \text{kg}}{0.5\ \text{hr}} = 30.68\ \tfrac{\text{kg}}{\text{hr}}$$
$$°API = \frac{141.5}{0.905} - 131.5 = 24.85$$
$$Q_h = 41{,}130 + 139.6(24.85) = 44{,}600\ \tfrac{\text{kJ}}{\text{kg}}$$
$$e_{tb} = \frac{BP}{m_f Q_h} = \frac{114.88\ \text{kW}}{\left(\dfrac{30.68}{3600}\ \tfrac{\text{kg}}{\text{s}}\right)\times44{,}600\ \tfrac{\text{kJ}}{\text{kg}}}$$

> [!success] Answer
> $$e_{tb} = 0.3023\ (30.23\%)$$

> [!example] P9 — Marine engine: torque, mechanical efficiency, ISFC
> A six-cylinder two-stroke marine diesel, 100 mm bore × 120 mm stroke, delivers 200 BHP at 2000 rpm and burns 100 kg fuel/hr. If IHP = 240, find (a) torque, (b) mechanical efficiency, (c) indicated specific fuel consumption.

$$BP = 200\times0.746 = 149.2\ \text{kW}\qquad N = \frac{2000}{60} = 33.33\ \tfrac{\text{rev}}{\text{s}}$$
$$T = \frac{BP}{2\pi N} = \frac{149.2}{2\pi(33.33)}$$

> [!success] Answer (a)
> $$T = 0.712\ \text{kN·m} = 712\ \text{N·m}$$

$$e_m = \frac{BP}{IP} = \frac{200}{240}$$

> [!success] Answer (b)
> $$e_m = 0.8333\ (83.33\%)$$

$$IP = 240\times0.746 = 179.04\ \text{kW}\qquad ISFC = \frac{m_f}{IP} = \frac{100\ \text{kg/hr}}{179.04\ \text{kW}}$$

> [!success] Answer (c)
> $$ISFC = 0.559\ \tfrac{\text{kg}}{\text{kW-hr}}$$

> [!example] P10 — Air-fuel ratio driving power and consumption
> A diesel engine loses 200 HP to friction and delivers 1000 BHP. Air consumption is 90 kg/min; the air-fuel ratio is 15:1. Find (a) IHP, (b) mechanical efficiency, (c) specific fuel consumption.

$$IHP = BHP + FHP = 1000 + 200$$

> [!success] Answer (a)
> $$IHP = 1200\ \text{hp}$$

$$e_m = \frac{BP}{IP} = \frac{1000}{1200}$$

> [!success] Answer (b)
> $$e_m = 0.8333\ (83.33\%)$$

$$m_f = \frac{m_a}{A/F} = \frac{90\ \text{kg/min}}{15} = 6\ \tfrac{\text{kg}}{\text{min}} = 360\ \tfrac{\text{kg}}{\text{hr}}$$
$$BP = 1000\times0.746 = 746\ \text{kW}\qquad BSFC = \frac{360\ \text{kg/hr}}{746\ \text{kW}}$$

> [!success] Answer (c)
> $$BSFC = 0.483\ \tfrac{\text{kg}}{\text{kW-hr}}$$

---

## Afternoon C — Altitude derating and waste-heat recovery

### What this session is for

Two genuinely new ideas close the lesson. First, an engine makes less power at altitude, and the deck gives a clean way to correct for it. Second, the hot exhaust can raise steam in a waste-heat boiler, which is a straight energy balance. The competence is knowing what stays constant when the engine moves uphill, and setting up the exhaust-to-steam balance.

### The teaching

An engine breathes air, and thinner air means less oxygen per stroke, so it makes less power the higher it climbs. That is the whole physics of **derating**. What is worth memorizing is what does *not* change with altitude, because that is what makes the correction tractable: friction power, fuel injected per stroke, and the *volume* of air swallowed all stay put; only the air's *density* falls, and indicated power tracks density directly, $\frac{IP_1}{IP_2} = \frac{\rho_1}{\rho_2}$. The deck then writes density two ways and lets you correct through either or both. Through pressure alone, $P_e = P_s\left(\frac{B}{29.92}\right)$ with $B = 29.92 - \frac{h}{1000}$ (pressure drops about 1 inHg per 1000 ft). Through temperature alone, $P_e = P_s\sqrt{\frac{T}{520}}$ with $T = 520 - \frac{3.6h}{1000}$ (temperature drops 3.6 °F per 1000 ft), $h$ in feet. When both matter, multiply the two factors:

$$P_e = P_s\left(\frac{B}{29.92}\right)\sqrt{\frac{T}{520}}$$

The reference numbers 29.92 inHg and 520 °R are simply sea-level standard conditions; the correction just asks how far below them you have climbed.

Waste-heat recovery is the reverse of a loss: the exhaust that Lesson 4's heat balance counts as a 26% loss can instead be fed to a boiler to raise steam. The setup is one energy balance, heat given up by the cooling gas equals heat absorbed making steam:

$$m_g C_{pg}(t_1 - t_2) = m_s (h_s - h_f)$$

with $m_g$ the exhaust flow, $C_{pg}$ its specific heat, $t_1, t_2$ the gas in and out temperatures, $m_s$ the steam raised, and $h_s, h_f$ the steam and feedwater enthalpies. Solve for whichever quantity is missing. This is the same "heat out of one stream equals heat into the other" bookkeeping as the condenser balance from Lesson 2 and the boiler direct-method check — only the streams differ.

![[diesel_hrsg.jpeg]]
*A heat-recovery steam generator sitting on the engine exhaust. The gas gives up heat as it cools from $t_1$ to $t_2$, and that heat raises steam from feedwater, which is exactly the single balance written above.*

Keep the typical diesel heat balance in view while doing these, because it says where the energy actually goes: about 34% to useful brake power, 30% to cooling, 26% to exhaust, and 10% to friction and radiation. Waste-heat recovery is an attempt to claw back part of that 26%.

![[diesel_heat_balance.jpeg]]
*Where the fuel energy tends to go in a diesel engine. One caution: the block-diagram labels in the source appear to carry a couple of typos (it prints "heat added 10%" and shows exhaust as 30%), so the table beneath it is the safer reference: 34% brake, 30% cooling, 26% exhaust, and 10% friction and radiation.*

### Worked problems

> [!example] P5 — Brake power at a lower-altitude but non-standard site
> A 500 kW diesel engine runs at 101.3 kPa and 27 °C in Manila. Operating in Baguio at 93 kPa and 23 °C, what new brake power will it develop, mechanical efficiency 85%?

Correct indicated power by the air-density ratio, then carry the same mechanical efficiency to brake power. Using the ideal-gas density $\rho = P/RT$ (with absolute temperatures 300 K and 296 K):

$$\frac{\rho_2}{\rho_1} = \frac{P_2/T_2}{P_1/T_1} = \frac{93/296}{101.3/300} = \frac{0.31419}{0.33767} = 0.9305$$

Indicated power scales with density; friction power is unchanged. Treating the 500 kW as the sea-level/Manila brake power and applying the density ratio to the indicated side, the deck's intended shortcut scales brake power by the density ratio for a first estimate:

$$BP_2 \approx BP_1\times\frac{\rho_2}{\rho_1} = 500\times0.9305$$

> [!success] Answer
> $$BP_2 \approx 465\ \text{kW}$$
> (A fuller treatment holds $FP$ fixed and scales only $IP$; with $e_m = 0.85$ giving $IP_1 = 588\ \text{kW}$ and $FP = 88\ \text{kW}$, then $IP_2 = 547\ \text{kW}$ and $BP_2 = IP_2 - FP = 459\ \text{kW}$. Either figure is defensible depending on the assumption the problem intends; state which you used.)

> [!example] P8 — Power at altitude, pressure and temperature together
> Find the power a 2.5 MW diesel engine develops at 1981.2 m, accounting for both pressure and temperature change.

Convert the elevation to feet, get the lapsed pressure and temperature, and multiply the two correction factors.

$$h = 1981.2\ \text{m}\times3.2808\ \tfrac{\text{ft}}{\text{m}} = 6500\ \text{ft}$$
$$B = 29.92 - \frac{6500}{1000} = 23.42\ \text{inHg}\qquad T = 520 - \frac{3.6(6500)}{1000} = 496.6\ °\text{R}$$
$$P_e = 2.5\left(\frac{23.42}{29.92}\right)\sqrt{\frac{496.6}{520}} = 2.5\times0.7827\times0.9773$$

> [!success] Answer
> $$P_e = 1.91\ \text{MW}$$

> [!example] P7 — Steam raised in a waste-heat boiler
> A waste-heat boiler receives 10 kg/s of exhaust at 950 °C ($C_p = 1.0$), cooling it to 250 °C. Steam is produced at 5 MPa dry saturated from 95 °C feedwater. How much steam is produced per hour?

Gas-side heat released, then divide by the steam-side enthalpy rise. At 5 MPa dry saturated, $h_s = h_g = 2794.3$ kJ/kg; feedwater at 95 °C, $h_f \approx 397.96$ kJ/kg.

$$Q = m_g C_{pg}(t_1 - t_2) = 10\ \tfrac{\text{kg}}{\text{s}}\times1.0\ \tfrac{\text{kJ}}{\text{kg·°C}}\times(950 - 250)\ °\text{C} = 7000\ \text{kW}$$
$$m_s = \frac{Q}{h_s - h_f} = \frac{7000\ \text{kJ/s}}{(2794.3 - 397.96)\ \text{kJ/kg}} = 2.921\ \tfrac{\text{kg}}{\text{s}}$$

> [!success] Answer
> $$m_s = 2.92\ \tfrac{\text{kg}}{\text{s}} = 10{,}516\ \tfrac{\text{kg}}{\text{hr}}$$

> [!info] P2, P3, P4, P6 in brief
> These four are all straight applications of the performance sheet. **P2** finds BMEP at rated load: get brake power from the generator's kVA rating, power factor, exciter draw, and generator efficiency, then $BMEP = BP/V_D$ using the four-stroke displacement. **P3** finds generator kW output: convert IMEP to indicated power via displacement, apply $e_m$ to reach brake power, then $e_g$ to reach electrical. **P4** finds BMEP from line current, voltage, and power factor of a three-phase generator: electrical power → brake power ÷ $e_g$ → $BMEP = BP/V_D$; the 30-pole/60-cycle data is a synchronous-speed check via $N = 120f/P$. **P6** finds BSFC at a new site: it is the altitude idea (P5/P8) combined with the definition of BSFC, holding fuel-per-stroke fixed while power derates.

---

## End-of-day self-check

Close the pack and answer these from memory. If any one stalls, re-read the session it points to.

1. What is the one factor that comes out greater than 1, and why? *(Morning B — diversity: peaks miss each other.)*
2. Two curves are drawn from the same day's data. What does sorting the readings buy you, and what is preserved? *(Morning A — how-long jumps out; enclosed area/energy is unchanged.)*
3. Recite the power ladder and hang one efficiency on each gap. *(Afternoon B — fuel → IP →(−FP)→ BP →(×$e_g$)→ EP; $e_m = BP/IP$, $e_g = EP/BP$.)*
4. What stays constant when a diesel engine climbs to altitude, and what falls? *(Afternoon C — friction, fuel/stroke, air volume constant; density falls, dragging IP with it.)*
5. Which Lesson 2 balance is the waste-heat-boiler equation a twin of? *(Afternoon C — the condenser heat balance; heat out of one stream = heat into the other.)*
6. Why is a diesel plant a *peak-load* plant in Lesson 3's taxonomy? *(Afternoon A / Morning B — fast start, follows load, small scale; expensive fuel rules it out for base load.)*
