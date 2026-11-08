---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Gas turbine plants; Hydroelectric power plants"
subtopic:
  - Gas turbine plants
  - Brayton cycle
  - Hydro plant fundamentals
  - "Types & schemes"
  - "Plant components & layout"
  - "Head, flow & power"
  - Hydraulic turbines
concepts:
  - Gas turbine power plant; open and closed cycles; fuels
  - Ideal Brayton cycle; pressure ratio for maximum work; back work ratio
  - Regeneration, intercooling and reheating; regenerator effectiveness
  - Components and types of gas turbine; combined cycle gas turbine plant
  - Actual-cycle performance with the fuel included; combustor efficiency; air rate; heat rate
  - Hydroelectric plant; run-of-river, storage and pumped-storage plants
  - Site selection; reservoir to tailrace components
  - Impulse and reaction turbines; Pelton, Francis, propeller and Kaplan
  - Gross, net and utilized head; water, brake and electric power
  - Generator speed, peripheral coefficient and specific speed; hydrograph and flow duration curve
sources:
  - "Agulan, Lesson 5.0 Gas Turbine Power Plant (35 slides)"
  - "Agulan, Lesson 5.0 Gas Turbine Power Plant Problem Solving handout (12 pages, problems 1-4)"
  - "Mallare, 05 Gas Turbine Power Plant (37 slides)"
  - "Agulan, Lesson 6.0 Hydroelectric Power Plant (36 slides)"
  - "Agulan, Lesson 6.0 Hydroelectric Power Plant Problem Solving handout (9 pages, problems 1-6)"
  - "Capote & Mandawe, Power Plant Engineering Reviewer, Ch. 5 pp. 345-348 and Ch. 12 pp. 517-522"
status: unread
board-subject: PIPE
tags:
  - Gas-turbine-plants
  - Hydroelectric-power-plants
  - Hydraulic-turbines
  - reading-pack
---

# Gas Turbine and Hydroelectric Power Plants - 3 Day Reading Pack

> [!abstract] The plan
> - **Day 1:** gas turbine plant + Brayton cycle (what it is, how it is arranged, the ideal cycle)
> - **Day 2:** gas turbine numbers (performance + all four handout problems + three extra problems)
> - **Day 3:** hydroelectric plant (description, then all six handout problems)

### How this pack is laid out

- **One heading = one bite.** Each `###` chunk is a few lines long. Read one, stop, move on.
- **Every section opens with a `Key idea` box.** If you only remember one line, remember that one.
- **Every section ends with a folded `Quick check`.** Answer it in your head, then open it.
- **Each day starts with a checklist.** Tick the boxes as you finish sections.
- **Worked examples go one step per line:** equation, then numbers, then result.
- **Footnote markers** like [^pr-name] mark places where the slides had an error; the corrected version is in the text, the explanation is at the bottom.

### Sources

- **Agulan L5.0:** *Lesson 5.0 Gas Turbine Power Plant* (35 slides) and its Problem Solving handout (12 pages, problems 1 to 4), cited as Agulan L5.0 PS
- **Mallare Deck 5:** *05 Gas Turbine Power Plant* (37 slides); same four sample problems, solved in full
- **Agulan L6.0:** *Lesson 6.0 Hydroelectric Power Plant* (36 slides) and its Problem Solving handout (9 pages, problems 1 to 6), cited as Agulan L6.0 PS
- **Capote & Mandawe:** *Power Plant Engineering Reviewer*, Ch. 5 pp. 345 to 348 and Ch. 12 pp. 517 to 522
- Every slide and page is mapped to its section in **Appendix C**. Every handout problem is mapped to its worked example in **Appendix D**.

### What you should already know

- First law for steady flow; ideal-gas isentropic relations
- Reading Table A-17 (air) by $T$ and by relative pressure $P_r$
- Heating value and air-fuel ratio ([[5.1 Fuels and Their Properties]], [[5.2 Combustion and Flue Gas Analysis]])
- The Rankine cycle ([[2.3 Vapor and Combined Power Cycles]]), for the combined cycle only
- Day 3: hydrostatic pressure, the Bernoulli equation, the Darcy friction factor
- Base load vs peak load ([[9.7 Variable Load Problems]])

---

# Day 1 - The gas turbine plant and the Brayton cycle

> [!abstract] What Day 1 is for
> Two questions: **what is a gas turbine plant and how is it arranged**, and **what ideal cycle does it follow**. The description parts carry most board theory questions. The cycle parts give the temperature relations Day 2 runs on.

**Day 1 checklist**

- [ ] §1 The gas turbine plant
- [ ] §2 Open and closed cycles
- [ ] §3 The Brayton cycle
- [ ] §4.1 to 4.6 Regenerator, intercooler, reheater
- [ ] §4.7 to 4.10 Ericsson, Stirling, and the constants $c_p$, $c_v$, $R$, $k$
- [ ] §5 Components and types
- [ ] §6 Applications, advantages, disadvantages
- [ ] §7 Combined cycle
- [ ] Day 1 self-checks

---

## 1. The gas turbine power plant

> [!tldr] Key idea
> A gas turbine plant makes its own compressed air, burns fuel in it, and expands the hot gas through a turbine that drives both the compressor and the generator.

### 1.1 Definition

> [!info] Gas turbine power plant
> A power plant that uses a **gas turbine as the prime mover** to generate electricity *(Agulan L5.0 PS, p. 1)*.
>
> - Working gas: air, combustion products of natural gas or oil, or another gas
> - Cycle: the **Brayton cycle** *(Agulan L5.0, slide 4)*
>
> Example: a 100 to 300 MW heavy-duty unit burning natural gas, alone (simple cycle) or with an HRSG and steam turbine (combined cycle).

### 1.2 Size and efficiency facts

- Sizes range from **well below 10 MW** to the largest units.
- Capote & Mandawe put large units at **100 to about 230 MW** *(p. 345)*.[^capote-size]
- Simple-cycle overall efficiency is **about 35 %**, close to a conventional steam plant *(Agulan L5.0, slide 4; Agulan L5.0 PS, p. 1)*.
- Gas-fired plants make **about a quarter of the world's electricity** *(Agulan L5.0, slide 4)*.

### 1.3 Energy conversion

*(Agulan L5.0, slide 6; Agulan L5.0 PS, p. 1; Mallare Deck 5, slide 3)*

$$\text{Fuel (chemical)} \rightarrow \text{heat} \rightarrow \text{mechanical (gas turbine)} \rightarrow \text{electrical (generator)}$$

![[9.9-01-gas-turbine-cutaway.png|550]]
*Air in at the inlet → compressed by rotor and stator blades → heated by fuel in the combustor → expands through the turbine → leaves at the exhaust. Agulan L5.0, slide 5.*

### 1.4 Working principle

*(Agulan L5.0, slide 7; Agulan L5.0 PS, p. 1)*

- It is an **internal combustion engine**, like a diesel or gasoline engine.
- Same four processes: **intake, compression, combustion + expansion, exhaust**.
- Difference 1: it **rotates continuously**; a piston engine moves back and forth.
- Difference 2: the four processes happen **at the same time, each in its own component**, not one after another in one cylinder.

**The flow, step by step:**

1. Atmospheric air is compressed in the compressor.[^mixture-compressed]
2. Fuel burns continuously in the compressed air at **nearly constant pressure**.
3. The hot gas expands through the turbine and turns the shaft.
4. Part of the turbine work drives the compressor (usually the same shaft).
5. The rest drives the generator.

![[9.9-02-gas-turbine-vs-piston-engine.png|480]]
*Same four processes: in a gas turbine each has its own component; in a four-stroke engine they take turns in one cylinder. Agulan L5.0, slide 8.*

### 1.5 Fuels

*(Agulan L5.0, slides 9 and 28)*

| Fuel | Notes |
|---|---|
| **Natural gas** | The preferred fuel: clean, no ash to foul blades, no fuel preparation |
| **Fuel oils** | Distillate; heavy oil in some industrial units after treatment |
| **Synthetic fuels** | Coal gas, gasified biomass, refinery gases |

> [!question]- Quick check §1
> Name the four processes and say what makes a gas turbine different from a piston engine in how it does them.
> > [!success]- Answer
> > Intake, compression, combustion and expansion, exhaust. The gas turbine does all four **at once, in separate components**, with continuous rotation; the piston engine does them **in turn in one cylinder**, with reciprocating motion.

---

## 2. Open and closed cycle gas turbines

> [!tldr] Key idea
> **Open cycle:** fresh air in, exhaust out to the atmosphere. **Closed cycle:** the same gas circulates forever, heated and cooled through heat exchangers.

### 2.1 Open cycle: what it is

> [!info] Open cycle gas turbine
> 1. Fresh air enters the compressor at ambient temperature; pressure and temperature rise.
> 2. The air enters the combustion chamber; fuel burns at constant pressure.
> 3. The hot, high-pressure gas expands in the turbine to ambient pressure, producing work.
> 4. The gas is exhausted to the atmosphere.
>
> *(Agulan L5.0, slide 12; Agulan L5.0 PS, p. 4; Mallare Deck 5, slide 4)*
>
> Example: nearly all power-generation gas turbines are open cycle.

![[9.9-03-open-cycle-gas-turbine.png|480]]
*Open cycle: 1 atmospheric air; 2 compressed air; 3 combustion gas leaving the combustor; 4 exhaust. Agulan L5.0, slide 13.*

### 2.2 Open cycle: pros and cons

*(Agulan L5.0, slides 14 to 15; Agulan L5.0 PS, p. 4)*

| Advantages | Disadvantages |
|---|---|
| Very short warm-up time | Part-load efficiency falls fast (much of the turbine power drives the compressor) |
| Low weight and size | Sensitive to component efficiency, especially the compressor |
| Almost any hydrocarbon fuel | Sensitive to atmospheric temperature, pressure, humidity |
| Little floor space | High air rate compared with other cycles |
| Economical compared with other plants | Dust must be kept out of the compressor |
| No separate cooling medium | Carbon and ash deposits on blades cut efficiency |

### 2.3 Closed cycle: what it is

> [!info] Closed cycle gas turbine
> 1. The working fluid (air, helium, nitrogen) leaves the compressor.
> 2. It is heated at constant pressure in a **heater**, by an external source (furnace, nuclear reactor, solar receiver).
> 3. It expands through the turbine.
> 4. It is cooled back to its starting temperature in a **cooler**, by an external cooling medium.
> 5. It returns to the compressor. **Same fluid, no phase change, continuous loop.**
>
> *(Agulan L5.0, slide 16; Agulan L5.0 PS, p. 5; Mallare Deck 5, slide 5)*
>
> Example: built with coal-fired or nuclear heaters; rare in power generation.

![[9.9-04-closed-cycle-gas-turbine.png|480]]
*Closed cycle: compressor, heat exchanger adding $Q_H$, turbine, heat exchanger rejecting $Q_L$. Agulan L5.0, slide 17.*[^closed-fig]

### 2.4 Closed cycle: pros and cons

*(Agulan L5.0, slides 18 to 19; Agulan L5.0 PS, p. 5)*

**Advantages**

- Not affected by atmospheric temperature, pressure, humidity
- No blade erosion by dirty gas; no compressor fouling by dust
- No intake-air filtering
- **Good part-load efficiency:** load is changed by changing the pressure and mass of the circulating fluid, while pressure ratio, temperatures and velocities stay nearly constant
- Dense, high-pressure fluid → smaller compressor and turbine, better heat transfer
- Can burn inferior oil or solid fuel in the external furnace
- Low maintenance, high reliability, long life

**Disadvantages**

- Needs a lot of cooling water for the pre-cooler
- High internal pressure → costly design and materials
- Slower response to load changes than the open cycle
- Very large heat exchangers (indirect heating)

### 2.5 Watch the abbreviation

- Mallare calls the closed cycle gas turbine **CCGT**.
- In plant practice, and in this pack, **CCGT = combined cycle gas turbine** (§7).[^ccgt-closed]

> [!question]- Quick check §2
> Why does the closed cycle hold its efficiency at part load and the open cycle does not?
> > [!success]- Answer
> > The closed cycle lowers the **pressure level (mass)** of the gas; ratios, temperatures and velocities stay the same, so each kilogram runs the same cycle. The open cycle must lower the **turbine inlet temperature**, which drags the whole cycle off its design point.

---

## 3. The Brayton cycle

> [!tldr] Key idea
> Ideal gas turbine cycle = two isentropic processes + two constant-pressure processes. Its efficiency depends **only on the pressure ratio**.

### 3.1 Definition

> [!info] Brayton cycle
> The ideal cycle for gas-turbine engines. The fluid is treated as a closed loop: combustion and exhaust are replaced by **constant-pressure heat addition and heat rejection** *(Agulan L5.0, slide 10; Capote & Mandawe p. 345)*.

![[2.2-04-capote-brayton-plant-and-ts.png|520]]
*Air-standard plant and its T–s diagram. Capote & Mandawe p. 345.*

### 3.2 The four processes

*(Agulan L5.0, slide 11; Mallare Deck 1, slide 38)*

| Process | Device | Idealization | P–v | T–s |
|---|---|---|---|---|
| 1–2 | compressor | isentropic compression | steep curve up-left | vertical up |
| 2–3 | combustion chamber | constant-$P$ heat addition | horizontal right | curve up-right on an isobar |
| 3–4 | turbine | isentropic expansion | curve down-right | vertical down |
| 4–1 | exhaust (cooler if closed) | constant-$P$ heat rejection | horizontal left | curve down-left |

![[2.2-08-brayton-processes-ts-pv.png|480]]
*The four processes on T–s and P–v. Agulan L5.0, slide 11.*

### 3.3 Isentropic relations

*(Capote & Mandawe pp. 345 to 346)*

- Compression: $\dfrac{T_2}{T_1} = \left(\dfrac{P_2}{P_1}\right)^{(k-1)/k} = \left(\dfrac{V_1}{V_2}\right)^{k-1}$
- Expansion: $\dfrac{T_3}{T_4} = \left(\dfrac{P_3}{P_4}\right)^{(k-1)/k} = \left(\dfrac{V_4}{V_3}\right)^{k-1}$
- Pressure ratio: $r_p = \dfrac{P_2}{P_1} = \dfrac{P_3}{P_4}$

### 3.4 Work, heat, efficiency

*(Capote & Mandawe pp. 345 to 346; Capote takes $c_{pa} = 1.0$ kJ/kg·K)*

- Compressor work: $W_C = \dot m_a c_{pa}(T_2 - T_1)$
- Heat added: $Q_A = \dot m_g c_{pg}(T_3 - T_2)$
- Turbine work: $W_T = \dot m_g c_{pg}(T_3 - T_4)$
- Net work: $W_{\text{net}} = W_T - W_C$
- Efficiency: $e = W_{\text{net}}/Q_A$
- $\dot m_g$ = gas through the turbine (air + fuel); equal to $\dot m_a$ in the air-standard model.

### 3.5 The efficiency shortcut

> [!info] Ideal Brayton efficiency (cold air)
> $$e = 1 - \frac{1}{r_p^{(k-1)/k}} = 1 - \frac{T_1}{T_2}$$
>
> - Why: $T_2/T_1 = T_3/T_4 = r_p^{(k-1)/k}$, so the temperature ratios cancel.
> - **Only the pressure ratio matters.**
> - An Otto and a Brayton cycle with the same $T_2/T_1$ have the same efficiency.

### 3.6 Back work ratio

> [!info] Back work ratio
> Formula: $\text{BWR} = W_C/W_T$
>
> - Gas turbine: **40 to 60 %**, more with poor machines.
> - Rankine feed pump: **about 1 %** ([[2.3 Vapor and Combined Power Cycles]]).
> - Reason: the compressor squeezes a **gas** (large $v$); the pump squeezes a **liquid**.

### 3.7 Pressure ratio for maximum work

- Efficiency keeps rising with $r_p$. **Net work does not.**
- At $r_p = 1$: no work. When $T_2$ reaches $T_3$: no heat added, no work.
- In between, net work peaks at:

$$r_{p,\text{opt}} = \left(\frac{T_3}{T_1}\right)^{k/[2(k-1)]}, \qquad T_2 = T_4 = \sqrt{T_1T_3}$$

- Real units are designed near or a bit below this, since low work per kg means a huge (costly) air flow.

> [!example] Worked Example B1. Ideal Brayton cycle, constant specific heats
> **Given:**
>
> - ideal Brayton cycle
> - $r_p = 8$
> - $T_1 = 300$ K
> - $T_3 = 1300$ K
>
> **Find:** $T_2$, $T_4$, BWR, efficiency, $r_p$ for maximum work
>
> **Basis.** Cold-air standard, $c_p = 1.005\ \text{kJ/kg·K}$, $k = 1.4$.
>
> **States 2 and 4 (isentropic)**
>
> $r_p^{(k-1)/k} = 8^{0.2857} = 1.8114$
>
> $T_2 = T_1 r_p^{(k-1)/k} = (300\ \text{K})(1.8114) = 543.4\ \text{K}$
>
> $T_4 = \dfrac{T_3}{r_p^{(k-1)/k}} = \dfrac{1300\ \text{K}}{1.8114} = 717.7\ \text{K}$
>
> **Work and heat per kg**
>
> $w_C = c_p(T_2 - T_1) = (1.005)(543.4 - 300) = 244.7\ \text{kJ/kg}$
>
> $w_T = c_p(T_3 - T_4) = (1.005)(1300 - 717.7) = 585.3\ \text{kJ/kg}$
>
> $w_{\text{net}} = 585.3 - 244.7 = 340.6\ \text{kJ/kg}$
>
> $q_A = c_p(T_3 - T_2) = (1.005)(1300 - 543.4) = 760.3\ \text{kJ/kg}$
>
> **Back work ratio and efficiency**
>
> $\text{BWR} = \dfrac{w_C}{w_T} = \dfrac{244.7}{585.3} = 0.418$
>
> $e = \dfrac{w_{\text{net}}}{q_A} = \dfrac{340.6}{760.3} = 0.448$; check: $1 - 1/1.8114 = 0.448$
>
> **Pressure ratio for maximum work**
>
> $r_{p,\text{opt}} = \left(\dfrac{T_3}{T_1}\right)^{k/[2(k-1)]} = \left(\dfrac{1300}{300}\right)^{1.75} = 13.0$
>
> > [!success] Answer
> > $T_2 = 543.4$ K; $T_4 = 717.7$ K; BWR = 41.8 %; $e = 44.8\ \%$; $r_{p,\text{opt}} = 13.0$.
>
> *(Board-style example from [[2.2 Gas Power Cycles]], Section 5.2; reused in Worked Example B2.)*

> [!question]- Quick check §3
> An ideal Brayton cycle has $r_p = 10$. What is its cold-air efficiency, and does it change if the turbine inlet temperature is raised?
> > [!success]- Answer
> > $1 - 1/10^{0.2857} = 1 - 1/1.9307 = 48.2\ \%$. On the cold-air standard it does **not** change with turbine inlet temperature; only the work per kg rises.

---

## 4. The plant with intercooler, regenerator and reheater

> [!tldr] Key idea
> **Regenerator** saves fuel (efficiency up). **Intercooler** and **reheater** add work. Intercooling and reheating raise efficiency only **together with** a regenerator.

### 4.1 The three add-ons

*(Agulan L5.0, slides 20 to 22 and 27 to 29)*

| Add-on | What it does | Effect |
|---|---|---|
| **Regenerator** (recuperator) | Counter-flow exchanger: turbine exhaust heats the compressed air before the combustor | Less fuel, same work → higher efficiency (if exhaust is hotter than compressed air) |
| **Intercooler** | Cools the air between LP and HP compressors with water | Less compressor work → more net work |
| **Reheater** | Second combustor between HP and LP turbines | More turbine work → more net work |

![[9.9-05-gas-turbine-plant-layout.png|650]]
*Full layout: starting motor, LP compressor, intercooler, HP compressor, regenerator, combustion chambers before each turbine, HP and LP turbines, generator, chimney. Agulan L5.0, slide 22.*

### 4.2 Regeneration: the flow

*(Mallare Deck 5, slides 29 to 30; Agulan L5.0, slides 20 to 21)*

1. Compressed air leaves the compressor at **2**.
2. The regenerator preheats it to **5** using turbine exhaust **4**.
3. The exhaust leaves the regenerator at **6** for the stack.
4. The fuel now only heats the air from **5 to 3**. Same work, less fuel.

![[9.9-13-regenerative-plant-schematic-and-ts.png|620]]
*(a) Regenerative plant. (b) T–s: exhaust 4–6 heats air 2–5; 5′ is the ideal limit at $T_4$. Mallare Deck 5, slide 29.*

### 4.3 Regeneration: the equations

- Heat added in combustor: $Q_A = \dot m_a c_{pa}(T_3 - T_5)$
- Regenerator balance (equal flows and $c_p$): $T_5 - T_2 = T_4 - T_6$
- Effectiveness: $e_{rg} = \dfrac{T_5 - T_2}{T_4 - T_2}$
- With real machines use the actual $T_2'$ and $T_4'$.
- The handout calls 5 and 6 **$x$ and $y$** (§8.14, Worked Example 4).

> [!info] Ideal regenerator ($\varepsilon = 1$), cold air
> $$e = 1 - \frac{T_1}{T_3}\,r_p^{(k-1)/k}$$
>
> - Compressor and turbine work are unchanged by a regenerator; only $q_A$ drops to $h_3 - h_5$.
> - Real effectiveness rarely exceeds **about 75 %** *(Capote & Mandawe p. 348)*.

### 4.4 When regeneration works

- It needs **$T_4 > T_2$**: exhaust hotter than compressed air.
- Raising $r_p$ raises $T_2$ and lowers $T_4$.
- They meet at $r_{p,\text{opt}}$ of §3.7, where $T_2 = T_4 = \sqrt{T_1T_3}$.
- Above that, a "regenerator" would **cool** the air.
- So: **regeneration suits low pressure ratios.**[^regen-rp]
- The ideal-regenerator efficiency **falls** as $r_p$ rises (opposite of the simple cycle).

> [!example] Worked Example B2. Adding a regenerator
> **Given:**
>
> - the cycle of Worked Example B1 ($r_p = 8$, $T_1 = 300$ K, $T_3 = 1300$ K)
> - regenerator effectiveness 80 %
>
> **Find:** new efficiency; efficiency with an ideal regenerator
>
> **Basis.** Cold-air standard; from Worked Example B1, $T_2 = 543.4$ K, $T_4 = 717.7$ K, $w_{\text{net}} = 340.6$ kJ/kg, unchanged by the regenerator.
>
> **Air leaving the regenerator**
>
> $T_5 = T_2 + \varepsilon(T_4 - T_2) = 543.4 + (0.80)(717.7 - 543.4) = 682.8\ \text{K}$
>
> **Heat added in the combustor**
>
> $q_A = c_p(T_3 - T_5) = (1.005)(1300 - 682.8) = 620.3\ \text{kJ/kg}$
>
> **Efficiency**
>
> $e = \dfrac{w_{\text{net}}}{q_A} = \dfrac{340.6}{620.3} = 0.549$
>
> **Ideal regenerator**
>
> $e = 1 - \dfrac{T_1}{T_3}\,r_p^{(k-1)/k} = 1 - \dfrac{300}{1300}(1.8114) = 0.582$
>
> > [!success] Answer
> > $e = 54.9\ \%$ with $\varepsilon = 0.80$; $e = 58.2\ \%$ with an ideal regenerator; against 44.8 % without regeneration, for the same net work.
>
> *(From [[2.2 Gas Power Cycles]], Section 6.1.)*

### 4.5 Recuperator vs regenerator

- Often used as the same word. Strictly:
- **Recuperator:** surface exchanger; gas and air flow continuously on two sides of a wall. Most stationary units.
- **Regenerator (periodic):** a metal or ceramic matrix is heated by exhaust, then gives the heat to the air, by switching flows or rotating the matrix. Mostly small vehicle turbines.
- A temperature difference ΔT is needed for each transfer, so $T_5 < T_4$ and effectiveness < 1.

![[9.9-14-periodic-regenerator-temperature-profiles.png|560]]
*Periodic regenerator: exhaust heats the matrix in one half-cycle; the matrix heats the air in the next. Mallare Deck 5, slide 30.*

### 4.6 Intercooling and reheating

- Compressor work is $\int v\,dP$. **Cooling lowers $v$**, so staged compression with cooling needs less work.
- Reheating does the reverse for the turbine: more work.
- Best split for two stages (perfect intercooling or reheating): $P_x = \sqrt{P_1 P_2}$ (equal stage ratios).
- Both raise net work and lower BWR.
- **Alone, both lower efficiency:** intercooling means more combustor heat; reheating adds heat at lower temperature; the exhaust leaves hotter.
- **With regeneration**, that hot exhaust is recovered, so work and efficiency both rise.

### 4.7 Ericsson and Stirling cycles

- Many stages of intercooling + reheating + ideal regeneration → the **Ericsson cycle**.
- **Ericsson:** isothermal compression, constant-$P$ regeneration, isothermal expansion, constant-$P$ regeneration.
- **Stirling:** same, but constant-**volume** regeneration.
- With ideal regeneration both reach **Carnot efficiency**, $1 - T_L/T_H$.

*The formulas in 4.7 and 4.8 are standard ideal-gas thermodynamics (Çengel, Ch. 9 and Table A-2). They are not in the Agulan or Mallare slides.*

| | Brayton | Ericsson | Stirling |
|---|---|---|---|
| Compression | isentropic | **isothermal** at $T_L$ | **isothermal** at $T_L$ |
| Heat addition | const $P$ | isothermal at $T_H$ | isothermal at $T_H$ |
| Regeneration | optional | **const $P$** | **const $V$** |
| Ideal efficiency | $1 - 1/r_p^{(k-1)/k}$ | $1 - T_L/T_H$ | $1 - T_L/T_H$ |

### 4.8 Ericsson formulas

States: 1–2 isothermal compression at $T_L$ → 2–3 const-$P$ heating in the regenerator → 3–4 isothermal expansion at $T_H$ → 4–1 const-$P$ cooling in the regenerator.

> [!info] Ericsson cycle, per kg
> - Heat in (from outside): $q_H = RT_H \ln r_p$
> - Heat out: $q_L = RT_L \ln r_p$
> - Net work: $w = R(T_H - T_L)\ln r_p$
> - Regenerator duty (internal): $q_{\text{regen}} = c_p(T_H - T_L)$
> - Ideal regenerator: $e = 1 - T_L/T_H$
> - No regenerator: $e = \dfrac{w}{c_p(T_H - T_L) + RT_H\ln r_p}$

### 4.9 Stirling formulas

Same as Ericsson, with two swaps:

- $r_p$ → volume ratio $r = V_{\max}/V_{\min}$
- $c_p$ → $c_v$ (regeneration at constant volume)

> [!info] Stirling cycle, per kg
> - Heat in: $q_H = RT_H \ln r$
> - Heat out: $q_L = RT_L \ln r$
> - Net work: $w = R(T_H - T_L)\ln r$
> - Regenerator duty: $q_{\text{regen}} = c_v(T_H - T_L)$
> - Ideal regenerator: $e = 1 - T_L/T_H$
> - No regenerator: $e = \dfrac{w}{c_v(T_H - T_L) + RT_H\ln r}$
> - Pressures: isothermal $P_2 = P_1 r$; const volume $P_3 = P_2(T_H/T_L)$

> [!warning] Two traps
> - The regenerator heat is **internal**. It never goes into $q_H$ when the regenerator is ideal.
> - Ericsson uses $\ln$ of the **pressure** ratio; Stirling uses $\ln$ of the **volume** ratio. On an isotherm $V_1/V_2 = P_2/P_1$, so convert if needed.

> [!example] Worked Example B3. Brayton, Ericsson and Stirling between the same limits
> **Given:**
>
> - air, $R = 0.287$, $c_p = 1.005$, $c_v = 0.718$ kJ/kg·K
> - $T_L = 300$ K, $T_H = 1200$ K
> - ratio 8 ($r_p$ for Brayton and Ericsson, $r$ for Stirling)
>
> **Find:** efficiency of each, with and without regeneration
>
> **Shared term**
>
> $R\ln 8 = (0.287)(2.0794) = 0.5968$ kJ/kg·K
>
> **Ericsson**
>
> $q_H = T_H(R\ln 8) = (1200)(0.5968) = 716.16$ kJ/kg
>
> $q_L = T_L(R\ln 8) = (300)(0.5968) = 179.04$ kJ/kg
>
> $w = q_H - q_L = 716.16 - 179.04 = 537.12$ kJ/kg
>
> $e = w/q_H = 537.12/716.16 = 75.0\ \%$ (check: $1 - 300/1200 = 75\ \%$)
>
> $q_{\text{regen}} = c_p(T_H - T_L) = (1.005)(900) = 904.50$ kJ/kg
>
> No regenerator: $e = 537.12/(904.50 + 716.16) = 33.14\ \%$
>
> **Stirling**
>
> $q_H = 716.16$ kJ/kg; $w = 537.12$ kJ/kg; $e = 75.0\ \%$
>
> $q_{\text{regen}} = c_v(T_H - T_L) = (0.718)(900) = 646.20$ kJ/kg
>
> No regenerator: $e = 537.12/(646.20 + 716.16) = 39.43\ \%$
>
> **Brayton**
>
> $e = 1 - 1/8^{0.2857} = 1 - 1/1.8114 = 44.80\ \%$
>
> Ideal regenerator: $e = 1 - (300/1200)(1.8114) = 54.71\ \%$
>
> > [!success] Answer
> > Ericsson = Stirling = Carnot = **75.0 %** with ideal regeneration; Brayton **54.71 %** (ideal regenerator), **44.80 %** (none). Without regeneration: Stirling **39.43 %**, Ericsson **33.14 %**.
>
> - Stirling beats Ericsson without regeneration because $c_v < c_p$: less heat lifts the gas from $T_L$ to $T_H$.

### 4.10 Working with $c_p$, $c_v$, $R$ and $k$

> [!tldr] Key idea
> Four constants, two equations. Know any **two**, and you get the other two.

**The two relations**

- $c_p - c_v = R$
- $k = c_p/c_v$

**Solve them for whatever you're missing**

| You know | Then |
|---|---|
| $R$ and $k$ | $c_v = \dfrac{R}{k - 1}$; $c_p = \dfrac{kR}{k - 1}$ |
| $c_p$ and $k$ | $c_v = c_p/k$; $R = c_p - c_v$ |
| $c_p$ and $c_v$ | $R = c_p - c_v$; $k = c_p/c_v$ |
| Molar mass $M$ | $R = R_u/M$, $R_u = 8.314$ kJ/kmol·K |

**Which one goes where**

| Process or term | Constant |
|---|---|
| Heat at constant **pressure** (combustor, HRSG, Ericsson regenerator, Brayton work) | $c_p$ |
| Heat at constant **volume** (Stirling regenerator, closed rigid tank) | $c_v$ |
| Isentropic exponent $(k-1)/k$ | $k$ |
| Isothermal process, ideal-gas law | $R$ |

**Ideal-gas tools that use $R$**

- $PV = mRT$ (P in kPa, V in m³, m in kg → $R$ in kJ/kg·K)
- $\dot m = P\dot V/(RT)$
- Isothermal work or heat: $W = mRT\ln(V_2/V_1) = mRT\ln(P_1/P_2)$

**Common gases** *(Çengel Table A-2, about 300 K)*

| Gas | $M$ | $R$ | $c_p$ | $c_v$ | $k$ |
|---|---|---|---|---|---|
| Air | 28.97 | 0.2870 | 1.005 | 0.718 | 1.400 |
| Nitrogen | 28.01 | 0.2968 | 1.039 | 0.743 | 1.400 |
| Helium | 4.003 | 2.0769 | 5.1926 | 3.1156 | 1.667 |
| Hydrogen | 2.016 | 4.1240 | 14.307 | 10.183 | 1.405 |
| Argon | 39.95 | 0.2081 | 0.5203 | 0.3122 | 1.667 |
| Carbon dioxide | 44.01 | 0.1889 | 0.846 | 0.657 | 1.289 |

($R$, $c_p$, $c_v$ in kJ/kg·K.)

**English units (air)**

- $R = 53.34$ ft·lbf/lbm·R $= 0.06855$ Btu/lbm·R (1 Btu = 778.17 ft·lbf)
- $c_p = 0.240$, $c_v = 0.171$ Btu/lbm·R
- Temperatures in **R** ($°F + 460$)

> [!warning] Constant traps
> - A new gas changes **everything**: $k$ in the exponent, $c_p$ in the work, $R$ in the mass flow. Don't keep 1.005 and 1.4 by habit.
> - Capote & Mandawe take $c_p = 1.0$ for air; use 1.005 unless told.
> - Monatomic gases (He, Ar) have $k = 1.667$, so a small pressure ratio gives a big temperature rise.

> [!example] Worked Example B4. Helium Stirling engine
> **Given:**
>
> - helium, $M = 4.003$, $k = 1.667$
> - 0.02 kg; $T_L = 320$ K, $T_H = 900$ K; volume ratio 3
> - $P_1 = 1$ MPa at the start of compression (largest volume, $T_L$)
> - 25 cycles per second; ideal regenerator
>
> **Find:** constants; state pressures; heat in, work, efficiency, power; regenerator duty
>
> **Constants**
>
> $R = R_u/M = 8.314/4.003 = 2.0769$ kJ/kg·K
>
> $c_v = R/(k - 1) = 2.0769/0.667 = 3.1154$ kJ/kg·K
>
> $c_p = kR/(k - 1) = 5.1924$ kJ/kg·K
>
> **States**
>
> $V_1 = mRT_L/P_1 = (0.02)(2.0769)(320)/1000 = 0.013292$ m³
>
> $V_2 = V_1/3 = 0.004431$ m³
>
> $P_2 = P_1 r = (1000)(3) = 3000$ kPa
>
> $P_3 = P_2(T_H/T_L) = (3000)(900/320) = 8437.5$ kPa
>
> $P_4 = P_3/r = 2812.5$ kPa
>
> **Heat and work per cycle**
>
> $Q_H = mRT_H\ln r = (0.02)(2.0769)(900)(1.0986) = 41.07$ kJ
>
> $Q_L = mRT_L\ln r = (0.02)(2.0769)(320)(1.0986) = 14.60$ kJ
>
> $W = 41.07 - 14.60 = 26.47$ kJ
>
> $e = 26.47/41.07 = 64.44\ \%$ (check: $1 - 320/900$)
>
> **Power and regenerator**
>
> $P = (26.47)(25) = 661.7$ kW
>
> $Q_{\text{regen}} = mc_v(T_H - T_L) = (0.02)(3.1154)(580) = 36.14$ kJ per cycle
>
> > [!success] Answer
> > $R = 2.0769$, $c_v = 3.1154$, $c_p = 5.1924$ kJ/kg·K; $P_3 = 8437.5$ kPa (peak); $W = 26.47$ kJ/cycle; $e = 64.44\ \%$; power **661.7 kW**; regenerator 36.14 kJ/cycle.
>
> - Without the regenerator: $e = 26.47/(41.07 + 36.14) = 34.28\ \%$.

> [!question]- Quick check §4
> Why would a regenerator be useless on a cycle with a very high pressure ratio?
> > [!success]- Answer
> > The compressed air leaves hot and the turbine exhaust leaves cooler. When $T_2 \ge T_4$ there is no heat to pass from the exhaust to the air.

---

## 5. Components of the gas turbine plant

> [!tldr] Key idea
> Starting motor → compressors (with intercooler) → regenerator → combustor → turbines (with reheater) → generator. The compressor eats most of the turbine's work.

### 5.1 Component list

*(Agulan L5.0, slides 25 to 29; Agulan L5.0 PS, p. 3)*

| Component | Job |
|---|---|
| **Starting motor** | Gas turbines are **not self-starting**. The motor spins the unit up to the "coming-in" speed, where the turbine can drive the compressor and fire. Large units use the generator as a motor via a static frequency converter |
| **LP compressor** | Compresses filtered atmospheric air; axial or centrifugal; absorbs about two-thirds of turbine power in simple units |
| **Intercooler** | Cools air leaving the LPC with water, so the next stage needs less power |
| **HP compressor** | Compresses the cooled air further |
| **Regenerator** | Preheats HPC air with LPT exhaust, to cut fuel use |
| **Combustion chamber** | Fuel (natural gas, coal gas, kerosene, gasoline, fuel oil) burns in the air |
| **Gas turbine (HPT, LPT)** | Gas expands in HPT then LPT; part drives the compressor, the rest (about a third in simple units) drives the generator |
| **Reheating unit** | Combustor between HPT and LPT; reheats the gas for more output |
| **Generator** | Mechanical → electrical energy |

![[9.9-06-gas-turbine-plant-components.png|650]]
*Oil storage and gas line, air intake, compressor, combustion chambers, turbine, exhaust, generator, transformer. Agulan L5.0, slide 26.*

### 5.2 The compressor, up close

- Large units: multi-stage **axial**. Small units: **centrifugal**.
- Must avoid **surge**: unstable flow reversal when the pressure ratio is too high for the flow.
- Intake air is filtered.
- In hot climates (the Philippines) intake air is often cooled by evaporative coolers or fogging: **warmer air → less dense → less output**.

### 5.3 The combustor, up close

- Types: **can, can-annular, annular**.
- **Primary air** feeds the flame; **secondary (dilution) air** cools the gas to what the turbine can take.
- So the overall A/F is **50 to 80 or more**, about **3 to 5 times theoretical** ([[5.2 Combustion and Flue Gas Analysis]]).
- **Dry low-NOx** combustors burn lean premixed flames; older units inject water or steam to limit NOx.

### 5.4 The turbine, up close

- First stages see the hottest gas.
- Blades: **nickel superalloys + thermal barrier coatings + internal air cooling** (air bled from the compressor).
- This lets the gas be hotter than the blade metal's melting point.
- **Turbine inlet temperature is the most important design number** (§10.1).

### 5.5 Types of gas turbine

![[9.9-09-types-of-gas-turbine.png|620]]
*(1) turbojet, (2) turbofan, (3) single-shaft, (4) double-shaft with separate power turbine. Agulan L5.0, slide 30.*

| Type | What it is | Use |
|---|---|---|
| Turbojet | All turbine work drives the compressor; thrust from the exhaust jet | Aircraft |
| Turbofan | Turbine drives a big fan; bypass air gives most thrust | Commercial aircraft |
| Single-shaft | Compressor, turbine, load on one shaft, constant speed | Generator drive; most heavy-duty units |
| Double-shaft | Gas generator turbine drives the compressor; free power turbine drives the load | Pumps, compressors; aeroderivative sets |
| Heavy-duty | Rugged, large, single-shaft, long continuous service | Utility power, 30 to over 500 MW |
| Aeroderivative | From aircraft engines: light, high $r_p$, quick start, efficient | Peaking, mobile, offshore; up to about 100 MW |

> [!question]- Quick check §5
> Why does a gas turbine need a starting motor when a steam turbine does not?
> > [!success]- Answer
> > A steam turbine gets high-pressure steam from the boiler. A gas turbine must make its own high-pressure air with a compressor that eats most of its output. Until the shaft reaches the coming-in speed, the turbine cannot drive its own compressor.

---

## 6. Applications, advantages and disadvantages

> [!tldr] Key idea
> Cheap, compact, quick-starting, but low simple-cycle efficiency and poor part load. Simple cycle = **peak-load** plant.

### 6.1 Applications

*(Agulan L5.0, slide 31; Agulan L5.0 PS, p. 4)*

- Aircraft (jet engines)
- Trains, ships
- Electrical generators
- Standby plants for hydroelectric plants
- Pumps; gas compressors on pipelines

### 6.2 Advantages (10)

*(Agulan L5.0, slide 32; Agulan L5.0 PS, p. 3)*

1. Lower initial cost than an equivalent steam plant
2. Very high power-to-weight ratio vs reciprocating engines
3. Natural gas is ideal fuel where it is cheap
4. Small and compact vs steam plant
5. Quick start, quickly on load
6. Less water than a steam plant
7. Motion in one direction only: far less vibration
8. Fewer moving parts than a reciprocating engine
9. High running speeds[^speed-rpm]
10. Smoke-free exhaust

### 6.3 Disadvantages (5)

*(Agulan L5.0, slide 33; Agulan L5.0 PS, p. 3)*

1. About **65 %** of the power drives the compressor; low simple-cycle efficiency
2. Needs special metals: very high temperatures and speeds[^temp-2000]
3. Shorter life than a steam plant
4. Poor part-load efficiency
5. Noisy

### 6.4 Where it sits on the load curve

- **Simple cycle:** peak-load plant (low capital cost, quick start, high fuel cost) ([[9.7 Variable Load Problems]]).
- **Combined cycle:** base and intermediate load.

> [!question]- Quick check §6
> Why does open-cycle efficiency drop fast at part load?
> > [!success]- Answer
> > The single-shaft unit runs at constant speed, so the compressor takes nearly the same air and work at every load. Less fuel lowers turbine work only. Net work (a small difference) falls much faster than fuel.

---

## 7. The combined cycle gas turbine plant

> [!tldr] Key idea
> Hot gas turbine exhaust raises steam in an HRSG for a steam turbine. Gas turbine = **topping**, steam = **bottoming**. Best efficiency of any thermal plant.

### 7.1 How it works

*(Agulan L5.0, slides 23 to 24)*

- Simple-cycle exhaust leaves at **450 to 600 °C**, carrying about **60 %** of the fuel energy.
- In a **CCGT**, that exhaust goes through a **heat recovery steam generator (HRSG)**.
- The HRSG raises steam for a **steam turbine**.

![[9.9-07-combined-cycle-process.png|560]]
*Gas + filtered air → gas turbine → exhaust raises steam in the HRSG → steam turbine; both drive generators; condenser and cooling tower. Agulan L5.0, slide 23.*

![[9.9-08-combined-cycle-lng-plant.png|650]]
*LNG tanker, storage, vaporizer, gas turbine, heat recovery boiler with denitrizer, steam turbine, seawater condenser, generators, transformer. Agulan L5.0, slide 24.*

### 7.2 Combined efficiency

If all the gas turbine's rejected heat reached the steam cycle:

$$e_{cc} = e_{GT} + e_{ST}(1 - e_{GT})$$

- Example: $e_{GT} = 0.38$, $e_{ST} = 0.35$ → $e_{cc} = 0.38 + (0.35)(0.62) = 0.597$.
- Real stacks leave at **90 to 150 °C**, so actual is lower.
- Modern CCGTs still exceed **55 to 60 %**.
- With heat-recovery effectiveness $e_{HR}$: $e_{cc} = e_{GT} + e_{ST}\,e_{HR}(1 - e_{GT})$.

### 7.3 HRSG energy balance

$$\dot m_{\text{gas}}\,c_p(T_{\text{gas,in}} - T_{\text{stack}}) = \dot m_s(h_{\text{steam}} - h_{\text{feed}})$$

- Then: $e_{cc} = (\dot W_{GT} + \dot W_{ST})/\dot Q_{\text{fuel}}$.
- Used in Worked Example 7 (Day 2).
- The full combined-cycle lesson is [[9.12 Combined Cycle Power Plants]].

### 7.4 Arrangements

- **1+1:** one gas turbine, one HRSG, one steam turbine (often one shaft, one generator).
- **2+1:** two gas turbines with HRSGs feeding one steam turbine.
- HRSGs have **1, 2 or 3 pressure levels**; some have supplementary (duct) firing.

### 7.5 Philippine examples

- Batangas natural-gas CCGTs: **Ilijan** (about 1200 MW), **Santa Rita** (about 1000 MW), **San Lorenzo** (about 500 MW).
- Built for Malampaya gas; now also imported LNG ([[5.1 Fuels and Their Properties]]).
- Mallare also lists the **Malampaya Onshore Gas Plant**, Tabangao, Batangas: it **processes** the offshore gas; it is **not** a generating station *(Mallare Deck 5, slide 36)*.

> [!question]- Quick check §7
> A 36 % gas turbine feeds an HRSG that recovers 80 % of the rejected heat for a 33 % steam cycle. Combined efficiency?
> > [!success]- Answer
> > $0.36 + (0.33)(0.80)(0.64) = 0.36 + 0.169 = 52.9\ \%$.

---

## Self-checks for Day 1

> [!question]- 1. With an ideal regenerator, $e = 1 - (T_1/T_3)\,r_p^{(k-1)/k}$. For $T_1 = 300$ K and $T_3 = 1300$ K, compare it with the simple cycle at $r_p$ = 4, 8 and 13. What happens at 13?
> > [!success]- Answer
> > $r_p^{0.2857}$ = 1.4860, 1.8114, 2.0811.
> >
> > - Ideal regenerator: 65.7 %, 58.2 %, 52.0 %
> > - Simple cycle: 32.7 %, 44.8 %, 51.9 %
> > - At $r_p = 13$ (the max-work ratio of Worked Example B1) they are equal: $T_2 = T_4$, nothing to transfer. Regeneration pays at **low** pressure ratios.

> [!question]- 2. Intercooling lowers compressor work, yet alone it lowers efficiency. Why, and what fixes it?
> > [!success]- Answer
> > - Colder air leaves the compressor, so the combustor must add **more heat**, at a low temperature.
> > - Net work rises, but heat added rises more.
> > - A **regenerator** recovers the hot exhaust to preheat that air; then work and efficiency both rise.

> [!question]- 3. Why does a gas turbine compressor take 40 to 60 % of turbine work, while a Rankine feed pump takes about 1 %?
> > [!success]- Answer
> > Reversible work is $\int v\,dP$. The pump moves a **liquid** ($v$ about a thousandth of a gas's), so the same pressure rise costs about a thousandth of the work. The compressor moves a **gas**.

> [!question]- 4. Name the add-on that raises efficiency without changing net work, and the two that raise net work.
> > [!success]- Answer
> > Regenerator: same work, less fuel. Intercooler and reheater: more net work per kg.

> [!question]- 5. A Stirling engine and an Ericsson engine run between 300 K and 900 K with ideal regenerators. Which is more efficient, and what if both lose their regenerators?
> > [!success]- Answer
> > - With ideal regenerators both give Carnot: $1 - 300/900 = 66.7\ \%$.
> > - Without them, Stirling wins: its extra heat is $c_v(T_H - T_L)$, smaller than Ericsson's $c_p(T_H - T_L)$.

> [!question]- 6. You're given only $c_p = 1.039$ kJ/kg·K and $k = 1.4$ for an unknown gas. Find $c_v$, $R$ and $M$.
> > [!success]- Answer
> > - $c_v = c_p/k = 1.039/1.4 = 0.7421$ kJ/kg·K
> > - $R = c_p - c_v = 0.2969$ kJ/kg·K
> > - $M = 8.314/0.2969 = 28.0$ kg/kmol (nitrogen)

---

# Day 2 - Performance of the gas turbine plant

> [!abstract] What Day 2 is for
> Turning the Day 1 cycle into plant numbers. §8 adds what the ideal cycle ignores: the fuel's mass and heating value, real machine efficiencies, combustor efficiency, and the ratios the board asks for. §9 works the four handout problems (one unit, four ways) plus three extra problems. §10 explains the trends.

**Day 2 checklist**

- [ ] §8.1 to 8.3 Analysis with the fuel included
- [ ] §8.4 to 8.6 Cold-air vs air table
- [ ] §8.7 to 8.8 Solution procedure
- [ ] §8.9 to 8.15 The actual plant (efficiencies and ratios)
- [ ] Worked Examples 1 and 2
- [ ] Worked Examples 3 and 4
- [ ] Worked Examples 5, 6 and 7
- [ ] §10 Pressure ratio, TIT, typical figures
- [ ] Day 2 self-checks

---

## 8. Performance of the gas turbine plant

> [!tldr] Key idea
> In the real plant the fuel is part of the gas: $\dot m_g = \dot m_a(1 + F/A)$, and the heat comes from $\dot m_f Q_h$. Compressor efficiency **divides**, turbine efficiency **multiplies**.

### 8.1 The analysis with the fuel included

*(Agulan L5.0 PS, pp. 6 to 7; Mallare Deck 5, slides 6 and 9)*

- The Day 1 cycle treats the gas as pure air with heat from outside.
- In the plant, **fuel burns in the air**, so:
  - gas through the turbine: $\dot m_g = \dot m_a + \dot m_f = \dot m_a(1 + F/A)$
  - heat comes from the fuel: $Q_A = \dot m_f Q_h$

| Process | Device | Equation |
|---|---|---|
| 1–2 compression ($s = C$ ideally) | Compressor (air) | $W_C = \dot m_a(h_2 - h_1)$ |
| 2–3 heat addition ($P = C$) | Combustor (fuel side) | $Q_A = \dot m_a (F/A) Q_h$; gas takes up $e_{cc}$ of it |
| 2–3 | Combustor (air + fuel side) | $Q_A = \dot m_a[(1 + F/A)h_3 - h_2]$ |
| 3–4 expansion ($s = C$ ideally) | Turbine (gas) | $W_T = \dot m_a(1 + F/A)(h_3 - h_4)$ |
| Net | | $W_{\text{net}} = W_T - W_C$; $e_t = W_{\text{net}}/Q_A$ |

### 8.2 Isentropic states with the air table

Use the **relative pressure** $P_r$ from Table A-17:[^pr-name]

- $P_{r2} = P_{r1}\, r_p$
- $P_{r4} = P_{r3}/r_p$
- Then read $h$ at the new $P_r$.

### 8.3 The same on the cold-air standard

*(Agulan L5.0 PS, pp. 8 to 10; Capote & Mandawe pp. 345 to 346; Mallare Deck 5, slide 8)*

- $c_p = 1.005$ kJ/kg·K, $k = 1.4$
- $W_C = \dot m_a c_{pa}(T_2 - T_1)$; $\ Q_A = \dot m_a c_{pa}(T_3 - T_2)$; $\ W_T = \dot m_a c_{pa}(T_3 - T_4)$
- $T_2 = T_1 r_p^{(k-1)/k}$; $\ T_4 = T_3/r_p^{(k-1)/k}$
- Ideal efficiency: $e_t = 1 - 1/r_p^{(k-1)/k}$

### 8.4 Which basis? Read the problem's wording

*(Mallare Deck 5, slides 7 to 9)*

| | Cold-air standard | Air standard (air table) |
|---|---|---|
| Problem says | "assume **constant** specific heats" | "consider the **variation** of specific heat with temperature" |
| $c_p$, $k$ | 1.005, 1.4 for the whole cycle | vary; read from Table A-17 |
| Isentropic states | $T_2 = T_1 r_p^{(k-1)/k}$ | $P_{r2} = P_{r1} r_p$, read $h$ |
| Work, heat | $c_p\,\Delta T$ | $\Delta h$ |
| Accuracy | simplest; off at high $T$ | more accurate |

### 8.5 Why the two bases give different numbers

- $c_p$ of air rises with $T$: **1.005 at 300 K → 1.142 at 1000 K**. $k$ falls: **1.400 → 1.336**.
- **Fixed turbine inlet temperature:** hot gas gives more enthalpy per kelvin → **more work**. Smaller $k$ → exhaust relatively hotter → **lower efficiency**.
- **Fixed heat input** (F/A given, as in Worked Examples 1 and 2): the same heat raises the gas to a **lower** temperature (1153 K vs 1237 K), so **work and efficiency both drop** (308.07 vs 318.89 kJ/kg; 46.6 % vs 48.2 %).

![[9.9-12-constant-vs-variable-specific-heat.png|480]]
*Efficiency vs net work for TIT 1200, 1400, 1600 and $r_p$ 10 to 60: at the same TIT and $r_p$, variable $c_p$ gives more work and lower efficiency. Mallare Deck 5, slide 7.*

### 8.6 Closed cycle on the cold-air standard

*(Mallare Deck 5, slide 10)*

- Heat in: $Q_A = \dot m c_p(T_3 - T_2)$
- Heat out: $Q_R = \dot m c_p(T_4 - T_1)$
- Net: $W_{\text{net}} = Q_A - Q_R$
- Efficiency: $e_t = 1 - \dfrac{Q_R}{Q_A} = 1 - \dfrac{T_1}{T_2} = 1 - \dfrac{1}{r_p^{(k-1)/k}}$
- Same efficiency for the ideal **open** cycle: there the exhaust leaves and fresh air at state 1 replaces it, which closes the cycle on paper.

### 8.7 Solution procedure (six steps)

*(Mallare Deck 5, slide 11)*

1. **Data and basis:** $T_1$, $P_1$, $r_p$, $T_3$, $e_C$, $e_T$, $F/A$, $Q_h$; cold-air or air table?
2. **Sketch:** schematic + T–s; number states (1 to 4; 5 and 6 with a regenerator).
3. **Properties** at each state (8.8).
4. **Ideal** $W_C$, $W_T$, $Q_A$.
5. **Real machines:** $W_C' = W_C/e_C$; $W_T' = e_T W_T$.
6. **Performance:** $W_{\text{net}}$, $e_t$, BWR $= W_C'/W_T'$, work ratio $= W_{\text{net}}/W_T'$.

### 8.8 Properties from the air table, in order

*(Mallare Deck 5, slides 12 to 13)*

1. Read $h_1$, $P_{r1}$ at $T_1$
2. $P_{r2} = P_{r1} r_p$
3. Read $h_2$ at $P_{r2}$ (interpolate)
4. Read $h_3$, $P_{r3}$ at $T_3$. **If F/A is given instead of $T_3$:** get $h_3$ from the combustor balance, then read $T_3$ and $P_{r3}$
5. $P_{r4} = P_{r3}/r_p$
6. Read $h_4$ at $P_{r4}$
7. $W_C = \dot m_a(h_2 - h_1)$; $Q_A = \dot m_a[(1 + F/A)h_3 - h_2]$; $W_T = \dot m_a(1 + F/A)(h_3 - h_4)$

> [!note] Actual states
> - $h_2' = h_1 + (h_2 - h_1)/e_C$
> - $h_4' = h_3 - e_T(h_3 - h_4)$
> - With F/A fixed, find state 3 from the **actual** $h_2'$, then the isentropic turbine exit from that state 3 (Worked Example 3).

### 8.9 Compressor and turbine efficiency

*(Agulan L5.0 PS, pp. 10 to 12; Capote & Mandawe pp. 346 to 347; Mallare Deck 5, slides 11 and 23)*

> [!info] Machine efficiencies
> - $e_C = \dfrac{\text{ideal work}}{\text{actual work}} = \dfrac{T_2 - T_1}{T_2' - T_1} = \dfrac{h_2 - h_1}{h_2' - h_1}$
> - $e_T = \dfrac{\text{actual work}}{\text{ideal work}} = \dfrac{T_3 - T_4'}{T_3 - T_4} = \dfrac{h_3 - h_4'}{h_3 - h_4}$
> - $W_C' = W_C/e_C = \dot m_a c_{pa}(T_2' - T_1)$
> - $W_T' = e_T W_T = \dot m_a(1 + F/A)c_{pg}(T_3 - T_4')$
>
> Example: $e_C = 0.84$, $T_1 = 305.15$ K, $T_2 = 529.89$ K → $T_2' = 305.15 + 224.74/0.84 = 572.70$ K.

![[2.2-05-capote-actual-brayton-ts.png|300]]
*Actual cycle: compression ends at 2′, expansion at 4′, both right of the isentropic points. Capote & Mandawe p. 346.*

### 8.10 Heat supplied, net work, efficiencies

> [!info] Fuel heat and efficiencies
> - Fuel heat: $Q_f = \dot m_f Q_h = \dot m_a(F/A)Q_h$
> - Actual net work: $W_{\text{net}}' = W_T' - W_C' - W_{\text{aux}}$ ($W_{\text{aux}}$ = plant auxiliaries)
> - Actual thermal efficiency: $e_t' = W_{\text{net}}'/Q_f$
> - Overall efficiency: $e_o = EP/Q_f$ ($EP$ = generator output)
>
> Example: $Q_f = 100$ MW, $EP = 36$ MW → $e_o = 36\ \%$.

### 8.11 Combustor efficiency

> [!info] Combustor efficiency
> Heat taken up by the air ÷ heat supplied by the fuel *(Agulan L5.0 PS, p. 11; Capote & Mandawe p. 348)*.
>
> - $e_{cc} = Q_{\text{air}}/Q_{\text{fuel}}$
> - Modern combustors: **98 to 99.5 %**
>
> Example: 444.38 kJ/kg absorbed at 90 % → fuel energy $= 444.38/0.90 = 493.75$ kJ per kg air.

### 8.12 Back work ratio, work ratio, air rate

> [!info] The three ratios
> *(Agulan L5.0 PS, p. 11)*
>
> - **Back work ratio:** $\text{BWR} = W_C'/W_T'$ (share of turbine work eaten by the compressor)
> - **Work ratio:** $W_{\text{net}}/W_T = 1 - \text{BWR}$ (share delivered as net work)
> - **Air rate:** $3600/w_{\text{net}}$, kg/kWh, with $w_{\text{net}}$ in kJ per kg air
>
> Example: $w_{\text{net}} = 125.72$ kJ/kg → air rate $= 28.63$ kg/kWh.

### 8.13 Net plant heat rate

> [!info] Net plant heat rate
> Heat supplied per kWh of net output *(Capote & Mandawe p. 348)*.
>
> - $\text{NHR} = 3600/e_o$, kJ/kWh
>
> Example: $e_o = 36\ \%$ → NHR $= 10{,}000$ kJ/kWh.

### 8.14 Regenerator effectiveness (handout form)

> [!info] Regenerator effectiveness
> Heat actually given to the air ÷ heat that could be given if the air reached the exhaust temperature *(Agulan L5.0 PS, p. 12; Capote & Mandawe p. 348)*.
>
> - $e_{rg} = \dfrac{T_x - T_2}{T_4 - T_2}$
> - Balance: $T_x - T_2 = T_4 - T_y$
> - Combustor heat: $Q_A = \dot m_a c_{pa}(T_3 - T_x)$
> - $x$ = air leaving the regenerator; $y$ = gas leaving it; use actual $T_2'$, $T_4'$ with real machines
>
> Example: $T_2' = 572.70$ K, $T_4' = 696.51$ K, $e_{rg} = 0.60$ → $T_x = 572.70 + 0.60(123.81) = 646.98$ K.

### 8.15 Symbols across sources

- Agulan and Mallare: $e_t$ = thermal efficiency; $e_C$, $e_T$ = compressor, turbine.
- Capote & Mandawe: $e_c$ = cycle efficiency, $e_t$ = turbine efficiency.
- This pack follows Agulan.

> [!question]- Quick check §8
> A problem says "consider the variation of specific heat with temperature" and gives F/A instead of $T_3$. How do you find state 3?
> > [!success]- Answer
> > Air table basis. Combustor balance: $h_3 = [h_2 + (F/A)Q_h]/(1 + F/A)$, using the **actual** $h_2'$ if the compressor is not ideal. Then read $T_3$ and $P_{r3}$ at that $h_3$.

---

## 9. Worked examples

> [!tldr] Key idea
> Handout problems 1 to 4 are **one unit analysed four ways**: cold air → air table → real machines → separate regenerative plant. Examples 5 to 7 are extra practice.

### 9.1 Example 1: cold-air standard

> [!example] Worked Example 1. Gas turbine on the cold-air standard (Sample Problem 1)
> **Given:**
>
> - 600 kW output
> - inlet 100 kPa, 300 K
> - $r_p = 10$
> - fuel like $\text{C}_{12}\text{H}_{26}$, $Q_h = 44{,}102$ kJ/kg
> - F/A = 0.015
> - products like 400 % theoretical air
> - **constant specific heats** *(Mallare Deck 5, slide 14; Agulan L5.0 PS, p. 12, problem 1)*[^ps12-basis]
>
> **Find:** air flow, turbine work, compressor work, thermal efficiency
>
> **Basis.** Cold-air standard, $c_p = 1.005\ \text{kJ/kg·K}$ and $k = 1.4$; ideal compressor and turbine; the fuel mass is neglected in the turbine flow, and the heat added per kg of air is $(F/A)Q_h$.
>
> **State 1.** $T_1 = 300\ \text{K}$
>
> **State 2 (isentropic)**
>
> $r_p^{(k-1)/k} = 10^{0.2857} = 1.93070$
>
> $T_2 = T_1 r_p^{(k-1)/k} = (300)(1.93070) = 579.21\ \text{K}$
>
> **State 3 (heat addition at constant pressure)**
>
> $q_A = \dfrac{F}{A}Q_h = (0.015)(44{,}102) = 661.53\ \text{kJ/kg of air}$
>
> $q_A = c_p(T_3 - T_2)$
>
> $T_3 = T_2 + \dfrac{q_A}{c_p} = 579.21 + \dfrac{661.53}{1.005} = 579.21 + 658.24 = 1237.45\ \text{K}$
>
> **State 4 (isentropic)**
>
> $T_4 = \dfrac{T_3}{r_p^{(k-1)/k}} = \dfrac{1237.45}{1.93070} = 640.93\ \text{K}$
>
> **Work per kg of air**
>
> $w_C = c_p(T_2 - T_1) = (1.005)(579.21 - 300) = 280.61\ \text{kJ/kg}$
>
> $w_T = c_p(T_3 - T_4) = (1.005)(1237.45 - 640.93) = 599.50\ \text{kJ/kg}$
>
> $w_{\text{net}} = 599.50 - 280.61 = 318.89\ \text{kJ/kg of air}$
>
> **Air flow and powers**
>
> $\dot m_a = \dfrac{\dot W_{\text{net}}}{w_{\text{net}}} = \dfrac{600\ \text{kW}}{318.89\ \text{kJ/kg}} = 1.8815\ \text{kg/s}$
>
> $W_T = (1.8815)(599.50) = 1128.0\ \text{kW}$; $\quad W_C = (1.8815)(280.61) = 528.0\ \text{kW}$
>
> **Thermal efficiency**
>
> $e_t = \dfrac{w_{\text{net}}}{q_A} = \dfrac{318.89}{661.53}$
>
> > [!success] Answer
> > $\dot m_a = 1.882\ \text{kg/s}$; $W_T = 1128.0\ \text{kW}$; $W_C = 528.0\ \text{kW}$; $e_t = 48.2\ \%$.
>
> **Notes**
>
> - Efficiency = ideal Brayton value, $1 - 1/1.93070 = 48.21\ \%$. On cold air, **only $r_p$ sets efficiency**; F/A sets only TIT and work.
> - BWR $= 280.61/599.50 = 46.8\ \%$.
> - The deck carries $\dot m_a = 1.881$ kg/s and prints 1127.7 kW and 527.8 kW.

### 9.2 Example 2: air table, fuel included

> [!example] Worked Example 2. Gas turbine with the fuel included, air table (Sample Problem 2)
> **Given:**
>
> - same unit as Example 1 (600 kW; 100 kPa, 300 K; $r_p = 10$; $Q_h = 44{,}102$ kJ/kg; F/A = 0.015; 400 % theoretical air)
> - **variable specific heats** *(Mallare Deck 5, slide 18; Agulan L5.0 PS, p. 12, problems 1 and 2)*[^ps1-fuel]
>
> **Find:** air flow, turbine work, compressor work, thermal efficiency
>
> **Basis.** With 400 % theoretical air the products are mostly air, so their properties are taken from the air table (Table A-17); compressor and turbine are ideal.
>
> **State 1.** $T_1 = 300\ \text{K}$: $h_1 = 300.19\ \text{kJ/kg}$, $P_{r1} = 1.3860$
>
> **State 2 (isentropic)**
>
> $P_{r2} = P_{r1}r_p = (1.3860)(10) = 13.860$
>
> | $T$ (K) | $h$ (kJ/kg) | $P_r$ |
> |---|---|---|
> | 570 | 575.59 | 13.50 |
> | **574.1** | **579.87** | **13.86** |
> | 580 | 586.04 | 14.38 |
>
> $f = \dfrac{13.86 - 13.50}{14.38 - 13.50} = 0.4091$; $\quad h_2 = 575.59 + (0.4091)(10.45) = 579.87\ \text{kJ/kg}$
>
> **State 3, from the combustor energy balance**
>
> $\left(1 + \dfrac{F}{A}\right)h_3 = h_2 + \dfrac{F}{A}Q_h$
>
> $\dfrac{F}{A}Q_h = (0.015)(44{,}102) = 661.53\ \text{kJ/kg of air}$
>
> $h_3 = \dfrac{579.87 + 661.53}{1.015} = \dfrac{1241.40}{1.015} = 1223.05\ \text{kJ/kg}$
>
> | $T$ (K) | $h$ (kJ/kg) | $P_r$ |
> |---|---|---|
> | 1140 | 1207.57 | 193.1 |
> | **1153.3** | **1223.05** | **202.45** |
> | 1160 | 1230.92 | 207.2 |
>
> $f = \dfrac{1223.05 - 1207.57}{1230.92 - 1207.57} = 0.6629$; $\quad P_{r3} = 193.1 + (0.6629)(14.1) = 202.45$
>
> **State 4 (isentropic)**
>
> $P_{r4} = \dfrac{P_{r3}}{r_p} = \dfrac{202.45}{10} = 20.245$
>
> | $T$ (K) | $h$ (kJ/kg) | $P_r$ |
> |---|---|---|
> | 630 | 638.63 | 19.84 |
> | **635.1** | **643.99** | **20.245** |
> | 640 | 649.22 | 20.64 |
>
> $f = \dfrac{20.245 - 19.84}{20.64 - 19.84} = 0.5059$; $\quad h_4 = 638.63 + (0.5059)(10.59) = 643.99\ \text{kJ/kg}$
>
> **Work per kg of air**
>
> $w_C = h_2 - h_1 = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_T = \left(1 + \dfrac{F}{A}\right)(h_3 - h_4) = (1.015)(1223.05 - 643.99) = 587.75\ \text{kJ/kg}$
>
> $w_{\text{net}} = 587.75 - 279.68 = 308.07\ \text{kJ/kg of air}$
>
> **Air flow and powers**
>
> $\dot m_a = \dfrac{600\ \text{kW}}{308.07\ \text{kJ/kg}} = 1.9476\ \text{kg/s}$
>
> $W_T = (1.9476)(587.75) = 1144.7\ \text{kW}$; $\quad W_C = (1.9476)(279.68) = 544.7\ \text{kW}$
>
> **Thermal efficiency**
>
> $e_t = \dfrac{w_{\text{net}}}{(F/A)Q_h} = \dfrac{308.07}{661.53}$
>
> > [!success] Answer
> > $\dot m_a = 1.948\ \text{kg/s}$; $W_T = 1144.7\ \text{kW}$; $W_C = 544.7\ \text{kW}$; $e_t = 46.6\ \%$.
>
> **Notes**
>
> - TIT (1153 K) is **not given**; it comes from F/A.
> - Fuel flow $= (0.015)(1.9476) = 0.0292$ kg/s; BWR $= 279.68/587.75 = 47.6\ \%$.
> - Air-only cycle through the same states: $1 - (643.99 - 300.19)/(1223.05 - 579.87) = 46.55\ \%$. The fuel's mass adds only 0.02 points.
> - Compare Example 5 (45.7 %): same $r_p$, but TIT 1400 K. With variable $c_p$, efficiency at fixed $r_p$ falls slightly as TIT rises.
> - Vs Example 1: same fuel heats the gas to only 1153 K (not 1237 K) because hot-gas $c_p$ is larger (§8.5; Day 2 self-check 4).

### 9.3 Example 3: 80 % machines

> [!example] Worked Example 3. The same unit with real compressor and turbine (Sample Problem 3)
> **Given:**
>
> - Example 2, but compressor and turbine isentropic efficiency 80 % each *(Mallare Deck 5, slide 24; Agulan L5.0 PS, p. 12, problem 3)*
>
> **Find:** (a) thermal efficiency, (b) back work ratio, (c) net power, kW
>
> **Basis.** Air table (Table A-17); $F/A$ and $Q_h$ unchanged, so the heat supplied is again 661.53 kJ per kg of air; the air flow of Worked Example 2, 1.9476 kg/s, is kept.[^sp3-flow]
>
> **Compressor.** Ideal work from Worked Example 2: $w_C = h_2 - h_1 = 279.68\ \text{kJ/kg}$
>
> $w_C' = \dfrac{w_C}{e_C} = \dfrac{279.68}{0.80} = 349.60\ \text{kJ/kg}$
>
> $h_2' = h_1 + w_C' = 300.19 + 349.60 = 649.79\ \text{kJ/kg}$
>
> | $T$ (K) | $h$ (kJ/kg) |
> |---|---|
> | 640 | 649.22 |
> | **640.5** | **649.79** |
> | 650 | 659.84 |
>
> $f = \dfrac{649.79 - 649.22}{659.84 - 649.22} = 0.0537$; $\quad T_2' = 640 + (0.0537)(10) = 640.5\ \text{K}$
>
> **State 3, from the combustor energy balance with the actual $h_2'$**
>
> $h_3 = \dfrac{h_2' + (F/A)Q_h}{1 + F/A} = \dfrac{649.79 + 661.53}{1.015} = \dfrac{1311.32}{1.015} = 1291.94\ \text{kJ/kg}$
>
> | $T$ (K) | $h$ (kJ/kg) | $P_r$ |
> |---|---|---|
> | 1200 | 1277.79 | 238.0 |
> | **1212.0** | **1291.94** | **248.05** |
> | 1220 | 1301.31 | 254.7 |
>
> $f = \dfrac{1291.94 - 1277.79}{1301.31 - 1277.79} = 0.6016$; $\quad P_{r3} = 238.0 + (0.6016)(16.7) = 248.05$; $\quad T_3 = 1200 + (0.6016)(20) = 1212.0\ \text{K}$
>
> **State 4 (isentropic)**
>
> $P_{r4} = \dfrac{P_{r3}}{r_p} = \dfrac{248.05}{10} = 24.805$
>
> | $T$ (K) | $h$ (kJ/kg) | $P_r$ |
> |---|---|---|
> | 670 | 681.14 | 24.46 |
> | **672.5** | **683.79** | **24.805** |
> | 680 | 691.82 | 25.85 |
>
> $f = \dfrac{24.805 - 24.46}{25.85 - 24.46} = 0.2482$; $\quad h_4 = 681.14 + (0.2482)(10.68) = 683.79\ \text{kJ/kg}$
>
> **Turbine**
>
> $w_T = \left(1 + \dfrac{F}{A}\right)(h_3 - h_4) = (1.015)(1291.94 - 683.79) = 617.27\ \text{kJ/kg}$
>
> $w_T' = e_T w_T = (0.80)(617.27) = 493.82\ \text{kJ/kg}$
>
> **Net work**
>
> $w_{\text{net}} = w_T' - w_C' = 493.82 - 349.60 = 144.22\ \text{kJ/kg of air}$
>
> **(a) Thermal efficiency**
>
> $e_t = \dfrac{w_{\text{net}}}{(F/A)Q_h} = \dfrac{144.22}{661.53} = 21.80\ \%$
>
> **(b) Back work ratio**
>
> $\text{BWR} = \dfrac{w_C'}{w_T'} = \dfrac{349.60}{493.82} = 0.708$
>
> **(c) Net power**
>
> $\dot W_{\text{net}} = \dot m_a w_{\text{net}} = (1.9476)(144.22) = 280.9\ \text{kW}$
>
> > [!success] Answer
> > (a) $e_t = 21.8\ \%$; (b) BWR = 0.708; (c) $\dot W_{\text{net}} = 280.9\ \text{kW}$.
>
> **Notes**
>
> - Two 80 % machines cut net work from 308.07 to 144.22 kJ/kg (**53 % less**).
> - BWR jumps from 0.476 to 0.708. Net work is a small difference of two big works; a loss on each is a big fraction of it.
> - Actual exhaust: $h_4' = h_3 - w_T'/(1 + F/A) = 1291.94 - 486.52 = 805.42$ kJ/kg, about 785 K (Table A-17: 800.03 at 780 K, 821.95 at 800 K).
> - That is about 144 K hotter than the compressed air, so a **regenerator would help** (Day 2 self-check 5).
> - Same comparison at TIT 1400 K: Examples 5 and 6.

### 9.4 Example 4: regenerative plant

> [!example] Worked Example 4. Regenerative gas turbine plant (Sample Problem 4)
> **Given:**
>
> - open-cycle regenerative plant
> - air in at 1 bar, 32 °C
> - out at 6.9 bar
> - combustor exit 816 °C
> - $e_C = 0.84$, $e_T = 0.85$
> - combustion efficiency 90 %
> - regenerator effectiveness 60 % *(Mallare Deck 5, slide 31; Agulan L5.0 PS, p. 12)*
>
> **Find:** (a) thermal efficiency, (b) air rate, (c) work ratio
>
> **Basis.** Cold-air standard, $c_p = 1.005\ \text{kJ/kg·K}$ and $k = 1.4$ for air and gas; the fuel mass is neglected.
>
> **Given:**
>
> - $T_1 = 305.15\ \text{K}$
> - $r_p = 6.9$
> - $T_3 = 1089.15\ \text{K}$
> - $e_C = 0.84$
> - $e_T = 0.85$
> - $e_{cc} = 0.90$
> - $e_{rg} = 0.60$
>
> $r_p^{(k-1)/k} = 6.9^{0.2857} = 1.73649$[^sp4-deck]
>
> **Compressor**
>
> $T_2 = T_1 r_p^{(k-1)/k} = (305.15)(1.73649) = 529.89\ \text{K}$
>
> $T_2' = T_1 + \dfrac{T_2 - T_1}{e_C} = 305.15 + \dfrac{224.74}{0.84} = 572.70\ \text{K}$
>
> **Turbine**
>
> $T_4 = \dfrac{T_3}{r_p^{(k-1)/k}} = \dfrac{1089.15}{1.73649} = 627.22\ \text{K}$
>
> $T_4' = T_3 - e_T(T_3 - T_4) = 1089.15 - (0.85)(461.93) = 696.51\ \text{K}$
>
> **Regenerator**
>
> $T_x = T_2' + e_{rg}(T_4' - T_2') = 572.70 + (0.60)(696.51 - 572.70) = 646.98\ \text{K}$
>
> $T_y = T_4' - (T_x - T_2') = 696.51 - 74.29 = 622.22\ \text{K}$
>
> **Work and heat per kg of air**
>
> $w_C' = c_p(T_2' - T_1) = (1.005)(572.70 - 305.15) = 268.88\ \text{kJ/kg}$
>
> $w_T' = c_p(T_3 - T_4') = (1.005)(1089.15 - 696.51) = 394.61\ \text{kJ/kg}$
>
> $w_{\text{net}} = 394.61 - 268.88 = 125.72\ \text{kJ/kg}$
>
> $q_{\text{air}} = c_p(T_3 - T_x) = (1.005)(1089.15 - 646.98) = 444.38\ \text{kJ/kg}$
>
> $q_{\text{fuel}} = \dfrac{q_{\text{air}}}{e_{cc}} = \dfrac{444.38}{0.90} = 493.75\ \text{kJ/kg of air}$
>
> **(a) Thermal efficiency**
>
> $e_t = \dfrac{w_{\text{net}}}{q_{\text{fuel}}} = \dfrac{125.72}{493.75} = 25.46\ \%$
>
> **(b) Air rate**
>
> $\text{Air rate} = \dfrac{3600}{w_{\text{net}}} = \dfrac{3600}{125.72} = 28.63\ \text{kg/kWh}$
>
> **(c) Work ratio**
>
> $\text{Work ratio} = \dfrac{w_{\text{net}}}{w_T'} = \dfrac{125.72}{394.61} = 0.3186$
>
> > [!success] Answer
> > (a) $e_t = 25.5\ \%$; (b) air rate = 28.63 kg/kWh; (c) work ratio = 0.319.
>
> ![[9.9-10-regenerative-cycle-ts-worked-example.png|600]]
> *This example on T–s: actual 1–2′ and 3–4′ beside isentropic 1–2s and 3–4s; regenerator heats air 2′–x with exhaust 4′–y; fuel heats x–3.*
>
> **Notes**
>
> - Without the regenerator: $q_{\text{fuel}} = (1.005)(1089.15 - 572.70)/0.90 = 576.70$ kJ/kg → $e_t = 21.8\ \%$.
> - So the 60 % regenerator adds **3.7 points**, with the **same work**.
> - Heat rate $= 3600/0.2546 = 14{,}140$ kJ/kWh; BWR $= 1 - 0.3186 = 68.1\ \%$.

### 9.5 Examples 5 and 6: the textbook pair at 1400 K

- Handout problem 2 repeats problem 1; problem 3's wording matches a textbook pair at TIT 1400 K.[^l5-p2]
- Mallare's deck fixes the course reading (Examples 2 and 3).
- The textbook pair is kept here as practice at a higher TIT.

> [!example] Worked Example 5. Ideal Brayton cycle with the air table, 1400 K (textbook variant of problem 2)
> **Given:**
>
> - ideal air-standard Brayton
> - 100 kPa, 300 K
> - 5 m³/s inlet
> - $r_p = 10$
> - TIT 1400 K *(Agulan L5.0 PS, p. 12, problems 2 and 3, as reconstructed)*
>
> **Find:** (a) thermal efficiency, (b) BWR, (c) net power, kW
>
> **Basis.** Air standard with variable specific heats (Table A-17); ideal machines; no fuel mass.
>
> **State 1.** $T_1 = 300\ \text{K}$: $h_1 = 300.19\ \text{kJ/kg}$, $P_{r1} = 1.3860$
>
> **State 2 (isentropic).** $P_{r2} = r_p P_{r1} = (10)(1.3860) = 13.860$; from Worked Example 2, $h_2 = 579.87\ \text{kJ/kg}$ ($f = 0.4091$ between 570 and 580 K).
>
> **State 3.** Table A-17 at 1400 K: $h_3 = 1515.42\ \text{kJ/kg}$, $P_{r3} = 450.5$
>
> **State 4 (isentropic)**
>
> $P_{r4} = \dfrac{P_{r3}}{r_p} = \dfrac{450.5}{10} = 45.05$
>
> | $T$ (K) | $h$ (kJ/kg) | $P_r$ |
> |---|---|---|
> | 780 | 800.03 | 43.35 |
> | **787.7** | **808.50** | **45.05** |
> | 800 | 821.95 | 47.75 |
>
> $f = \dfrac{45.05 - 43.35}{47.75 - 43.35} = 0.3864$; $\quad h_4 = 800.03 + (0.3864)(21.92) = 808.50\ \text{kJ/kg}$
>
> **Work and heat per kg**
>
> $w_C = h_2 - h_1 = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_T = h_3 - h_4 = 1515.42 - 808.50 = 706.92\ \text{kJ/kg}$
>
> $q_A = h_3 - h_2 = 1515.42 - 579.87 = 935.55\ \text{kJ/kg}$
>
> $w_{\text{net}} = 706.92 - 279.68 = 427.24\ \text{kJ/kg}$
>
> **(a) Thermal efficiency**
>
> $e_t = \dfrac{w_{\text{net}}}{q_A} = \dfrac{427.24}{935.55} = 0.4567$
>
> **(b) Back work ratio**
>
> $\text{BWR} = \dfrac{w_C}{w_T} = \dfrac{279.68}{706.92} = 0.3956$
>
> **(c) Net power**
>
> $\dot m = \dfrac{P_1\dot V_1}{RT_1} = \dfrac{(100\ \text{kPa})(5\ \text{m}^3/\text{s})}{(0.287\ \text{kJ/kg·K})(300\ \text{K})} = 5.807\ \text{kg/s}$
>
> $\dot W_{\text{net}} = \dot m\,w_{\text{net}} = (5.807)(427.24) = 2481\ \text{kW}$
>
> > [!success] Answer
> > (a) $e_t = 45.7\ \%$; (b) BWR = 39.6 %; (c) $\dot W_{\text{net}} = 2481$ kW.
>
> - Cold-air formula would give 48.2 %; variable $c_p$ lowers it by about 2.5 points.

> [!example] Worked Example 6. The same cycle with 80 % compressor and turbine (textbook variant of problem 3)
> **Given:**
>
> - Example 5 with 80 % compressor and turbine *(Agulan L5.0 PS, p. 12, problem 3)*
>
> **Find:** (a) thermal efficiency, (b) BWR, (c) net power, kW
>
> **Basis.** As Worked Example 5; the turbine inlet temperature stays 1400 K, so state 3 does not depend on the compressor.
>
> **Compressor**
>
> $w_C' = \dfrac{w_C}{e_C} = \dfrac{279.68}{0.80} = 349.60\ \text{kJ/kg}$
>
> $h_2' = h_1 + w_C' = 300.19 + 349.60 = 649.79\ \text{kJ/kg}$ (about 640.5 K)
>
> **Turbine**
>
> $w_T' = e_T w_T = (0.80)(706.92) = 565.54\ \text{kJ/kg}$
>
> $h_4' = h_3 - w_T' = 1515.42 - 565.54 = 949.88\ \text{kJ/kg}$ (about 915 K)
>
> **Heat and net work**
>
> $q_A = h_3 - h_2' = 1515.42 - 649.79 = 865.63\ \text{kJ/kg}$
>
> $w_{\text{net}} = w_T' - w_C' = 565.54 - 349.60 = 215.94\ \text{kJ/kg}$
>
> **(a)** $e_t = \dfrac{215.94}{865.63} = 0.2495$
>
> **(b)** $\text{BWR} = \dfrac{349.60}{565.54} = 0.6182$
>
> **(c)** $\dot W_{\text{net}} = (5.807)(215.94) = 1254\ \text{kW}$
>
> > [!success] Answer
> > (a) $e_t = 24.9\ \%$; (b) BWR = 61.8 %; (c) $\dot W_{\text{net}} = 1254$ kW.
>
> **Notes**
>
> - Two 80 % machines **halve** net power; efficiency 45.7 % → 24.9 %.
> - This sensitivity is why gas turbines were impractical until machines above about 85 % existed.
> - Contrast with Example 3: there F/A was fixed, so a worse compressor **raised** TIT. Here TIT is fixed, so the fuel supplies less heat.

### 9.6 Example 7: combined cycle

> [!example] Worked Example 7. Gas turbine with an HRSG and steam bottoming cycle
> **Given:**
>
> - gas turbine 30 MW net at 32 %
> - exhaust 100 kg/s at 520 °C ($c_p = 1.005$)
> - HRSG stack 140 °C
> - steam 8 MPa, 450 °C
> - ideal Rankine, 10 kPa condenser *(board-type example on Agulan L5.0, slides 23 to 24; from [[2.3 Vapor and Combined Power Cycles]], Section 9.3)*
>
> **Find:** steam flow, steam-turbine net power, combined efficiency
>
> **Basis.** Steam tables (Çengel): at 8 MPa, 450 °C, $h = 3273.2$ kJ/kg, $s = 6.5577$ kJ/kg·K; at 10 kPa, $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$, $v_f = 0.001010$ m³/kg.
>
> **Pump and feedwater**
>
> $w_P = v_f(P_2 - P_1) = (0.001010)(8000 - 10) = 8.07\ \text{kJ/kg}$
>
> $h_{\text{feed}} = 191.81 + 8.07 = 199.88\ \text{kJ/kg}$
>
> **HRSG balance**
>
> $\dot Q_{\text{HRSG}} = \dot m_g c_p(T_{\text{in}} - T_{\text{stack}}) = (100)(1.005)(520 - 140) = 38{,}190\ \text{kW}$
>
> $\dot m_s = \dfrac{38{,}190}{3273.2 - 199.88} = 12.43\ \text{kg/s}$
>
> **Steam turbine exhaust (isentropic)**
>
> $x = \dfrac{s - s_f}{s_{fg}} = \dfrac{6.5577 - 0.6492}{7.4997} = 0.7878$
>
> $h = h_f + x h_{fg} = 191.81 + (0.7878)(2392.07) = 2076.4\ \text{kJ/kg}$
>
> **Steam cycle power**
>
> $w_{\text{net}} = (3273.2 - 2076.4) - 8.07 = 1188.7\ \text{kJ/kg}$
>
> $\dot W_S = (12.43)(1188.7) = 14{,}776\ \text{kW}$
>
> **Combined efficiency**
>
> $\dot Q_{\text{fuel}} = \dfrac{30{,}000}{0.32} = 93{,}750\ \text{kW}$
>
> $e_{cc} = \dfrac{30{,}000 + 14{,}776}{93{,}750} = 0.478$
>
> > [!success] Answer
> > $\dot m_s = 12.4$ kg/s; $\dot W_S = 14.8$ MW; $e_{cc} = 47.8\ \%$, against 32 % for the gas turbine alone.
>
> - The ideal steam turbine exhausts at $x = 0.788$, too wet for a real machine; a real plant would use reheat, lower superheat pressure, or two pressure levels.

> [!question]- Quick check §9
> In Example 4, which number changes if you remove the regenerator: net work, or heat supplied?
> > [!success]- Answer
> > Only the **heat supplied** (it rises from 493.75 to 576.70 kJ/kg). Net work stays 125.72 kJ/kg; efficiency drops from 25.5 % to 21.8 %.

---

## 10. Pressure ratio, turbine inlet temperature and typical figures

> [!tldr] Key idea
> With real machines, efficiency has a **peak** at some $r_p$. A higher **TIT** raises both work and efficiency.

### 10.1 The two design facts

![[9.9-11-efficiency-and-work-vs-pressure-ratio.png|750]]
*Efficiency and net work vs $r_p$ for three TITs, real machines; dots = maxima; dashed = ideal Brayton.*

1. **Real-machine efficiency has a maximum** at a finite $r_p$ (ideal Brayton rises forever). At high $r_p$ compressor work grows until net work shrinks to nothing.
2. **Higher TIT raises efficiency and work**, and shifts both optima to higher $r_p$. Net work per kg **doubles from 1100 K to 1500 K**, halving air flow and machine size.

### 10.2 Design pressure ratios

- Max-work $r_p$ is **lower** than max-efficiency $r_p$.
- Heavy-duty units: about **12 to 24**.
- Aeroderivatives: **25 to 40** (favour efficiency).
- Gas turbine history ≈ history of rising TIT (alloys, coatings, blade cooling).

### 10.3 Nine figures to remember

*(Capote & Mandawe p. 348. Last column: approximate ranges for F-, H- and J-class machines in service in the 2020s, for orientation only; board answers use Capote's.)*

| | Capote & Mandawe | Current heavy-duty |
|---|---|---|
| 1. Turbine inlet gas temp | 1200 to 1290 °C | 1300 to 1600 °C |
| 2. Exhaust temp | 540 to 590 °C | 550 to 650 °C |
| 3. Exhaust flow per 100 MW | 240 to 250 kg/s | 180 to 250 kg/s |
| 4. Turbine power used by compressor | 50 to 75 % | 50 to 60 % |
| 5. Temp of air entering turbine | 650 to 1000 °C; metallurgy max 1700 K[^lucky-5] | |
| 6. Simple-cycle efficiency, heavy-duty | 34 to 36 % | 38 to 44 % |
| 7. Aeroderivative efficiency | up to 42 % | up to about 45 % |
| 8. Back work ratio | 50 to 75 % | same as 4 |
| 9. Real regenerator effectiveness | rarely above 75 % | small recuperators 85 to 90 % |

### 10.4 Hot days

- Compressor draws a **fixed volume**. Hot air → less dense → less mass flow, more work per kg.
- Output drops roughly **0.5 to 1 % per °C** of intake temperature (Day 2 self-check 1).
- Ratings (ISO) are quoted at **15 °C**. Tropical plants cool their intake air.

> [!question]- Quick check §10
> Why is the max-work pressure ratio lower than the max-efficiency one, and which does a heavy-duty unit pick?
> > [!success]- Answer
> > Past the max-work point, efficiency can still climb a little while net work per kg shrinks. Heavy-duty units sit **between** the two (about 12 to 24), trading some efficiency for smaller air flow per MW.

---

## Self-checks for Day 2

> [!question]- 1. Worked Example 4's plant takes in air at 15 °C instead of 32 °C (same volume flow, same TIT). How much does output change?
> > [!success]- Answer
> > - $T_2' = 288.15 + (288.15)(0.73649)/0.84 = 540.79$ K
> > - $w_C' = (1.005)(540.79 - 288.15) = 253.90$ kJ/kg; $w_T'$ unchanged at 394.61 kJ/kg
> > - $w_{\text{net}} = 394.61 - 253.90 = 140.71$ kJ/kg
> > - Air density: $101.325/(0.287 \times 305.15) = 1.1570$ → $1.2252$ kg/m³
> > - Output ratio $= (140.71)(1.2252)/[(125.72)(1.1570)] = 1.185$
> > - **18.5 % more output** for 17 °C cooler air, about **1.1 % per °C**.

> [!question]- 2. In Worked Example 4, what efficiency would an ideal regenerator (effectiveness 1) give?
> > [!success]- Answer
> > - $T_x = T_4' = 696.51$ K
> > - $q_{\text{fuel}} = (1.005)(1089.15 - 696.51)/0.90 = 438.45$ kJ/kg
> > - $e_t = 125.72/438.45 = 28.7\ \%$
> > - Compare: 25.5 % at 60 % effectiveness; 21.8 % with none.

> [!question]- 3. A heavy-duty unit has BWR 55 % and turbine output 600 MW. Net output? What if the compressor needed 5 % more work?
> > [!success]- Answer
> > - Compressor $= (0.55)(600) = 330$ MW → net **270 MW**
> > - With 5 % more: compressor 346.5 MW → net **253.5 MW**, 6.1 % less
> > - A small compressor loss becomes a bigger net loss. That is why **compressor washing** (removing fouling) is routine maintenance.

> [!question]- 4. Worked Examples 1 and 2 burn the same fuel at the same F/A. Why is TIT about 84 K lower in Example 2, and why is its efficiency lower too?
> > [!success]- Answer
> > - The fuel gives 661.53 kJ per kg air in both.
> > - Air table: average $c_p$ from 574 K to 1153 K $= (1223.05 - 579.87)/(1153.26 - 574.09) = 1.11$ kJ/kg·K, not 1.005. Same heat → smaller temperature rise: **1153 K vs 1237 K**.
> > - $k$ is smaller when hot, so expansion through the same $r_p$ cools the gas less. The exhaust carries more heat.
> > - Efficiency: **48.2 % → 46.6 %**.

> [!question]- 5. Would a regenerator help the unit of Worked Example 3? The ideal unit of Worked Example 2?
> > [!success]- Answer
> > - **Example 3:** air leaves at 640.5 K, exhaust at about 785 K. Gap ≈ 144 K → a regenerator returns useful heat.
> > - **Example 2:** air 574.1 K, exhaust 635.1 K. Gap only 61 K → much smaller gain.
> > - Poorer machines raise exhaust temperature and lower efficiency, which makes regeneration **more** worthwhile. A higher $r_p$ does the opposite.

---

# Day 3 - The hydroelectric power plant

> [!abstract] What Day 3 is for
> All of Lesson 6.0. §11 to §16 are description: plant types, components, turbines and how to pick one. §17 is calculation. §18 works all six handout problems.
>
> Every hydro problem is the same statement, $P = \gamma Q h$, applied at a different point with a different head and a different chain of efficiencies. **First ask: which head? which efficiencies?**
>
> No property tables today. The only constant: $\gamma = 9.81\ \text{kN/m}^3 = 62.4\ \text{lb/ft}^3$.

**Day 3 checklist**

- [ ] §11 The hydro plant
- [ ] §12 Classification
- [ ] §13 Site selection
- [ ] §14 Components
- [ ] §15 Hydraulic turbines
- [ ] §16 Advantages and disadvantages
- [ ] §17.1 to 17.3 Heads and power
- [ ] §17.4 to 17.6 Efficiencies, speed, reservoir energy
- [ ] Worked Examples 8 to 10
- [ ] Worked Examples 11 to 13
- [ ] Day 3 self-checks

---

## 11. The hydroelectric power plant

> [!tldr] Key idea
> Falling water spins a water turbine, which drives a generator. No thermodynamic cycle, so **85 to 90 %** of the water's energy becomes electricity.

### 11.1 Definition

> [!info] Hydroelectric power plant
> A plant where a **water turbine is the prime mover**; falling or flowing water drives the turbine, which drives the generator *(Agulan L6.0 PS, p. 1; Agulan L6.0, slide 4)*.
>
> - Capote & Mandawe: a facility where electric energy is produced by hydroelectric generators *(p. 517)*.
> - Also called a **hydel** plant.

> [!info] Hydroelectricity
> Electricity from hydropower: the **gravitational force of falling or flowing water** *(Agulan L6.0, slide 4)*.
>
> - Most widely used renewable.
> - Once built: no direct waste; far less CO₂ than fossil plants.

### 11.2 Energy conversion

*(Agulan L6.0, slide 5; Agulan L6.0 PS, p. 1)*

$$\text{Water (potential)} \rightarrow \text{water turbine (mechanical)} \rightarrow \text{generator (electrical)}$$

### 11.3 Working principle

*(Agulan L6.0, slide 6; Agulan L6.0 PS, p. 1)*

1. Water stored high up has **potential energy**.
2. As it falls, it becomes **kinetic energy** (in the penstock, and in the jet of an impulse turbine).
3. The turbine converts it to **shaft work**.
4. The generator converts shaft work to **electricity**.

- No thermodynamic cycle in the chain → **85 to 90 %** conversion, vs about a third for fuel-fired plants ([[9.1 Introduction to Power Plants#The energy-conversion chain|9.1, energy-conversion chain]]).

![[9.10-01-hydroelectric-plant-layout.png|560]]
*Storage (dam) plant: reservoir, intake with trash rack, penstock, turbine and generator in the powerhouse, outlet. Agulan L6.0, slide 15.*

### 11.4 Philippine plants

*(Agulan L6.0, slide 14)*

| Station | Location | MW |
|---|---|---|
| Agus 1 | Marawi, Lanao del Sur | 80 |
| Agua Grande | Pagudpud, Ilocos Norte | 80 |
| Angat | Norzagaray, Bulacan | 218 |
| Magat | Ramon, Isabela | 360 |
| Agus 6 | Iligan | 200 |
| Agusan 2 | Damilag, Manolo Fortich, Bukidnon | 1.6 |
| Ambuklao | Bokod, Benguet | 105 |
| Lon-oy | San Gabriel, La Union | 3.6 |
| Talomo 2B | Mintal, Davao City | 0.3 |
| Talomo 3 | Catalunan Pequeño, Davao City | 1.92 |
| Sabangan | Sabangan, Mountain Province | 14 |
| Linao Cawayan (mini-hydro) | Oriental Mindoro | 3 |

> [!question]- Quick check §11
> Why does a hydro plant convert a much larger share of its energy source to electricity than a coal plant?
> > [!success]- Answer
> > There is no heat engine in the chain, so no Carnot-type limit. Losses are only friction in the conduit, turbine and generator.

---

## 12. Classification of hydroelectric plants

> [!tldr] Key idea
> Three ways to sort: by **flow regulation** (run-of-river, storage), by **load** (base, peak, pumped storage), by **head** (high, medium, low).

*(Agulan L6.0, slide 7; Agulan L6.0 PS, p. 2)*

### 12.1 By water-flow regulation

1. Run-of-river **without** pondage
2. Run-of-river **with** pondage
3. Plant with a **storage reservoir**

> [!info] Pondage vs storage
> - **Pondage:** water held behind the dam of a run-of-river plant; boosts stream capacity for **a day to a week**, so the plant can follow the daily load.
> - **Storage:** water in upstream reservoirs; boosts capacity over **several months**, carrying wet-season water into the dry season.
>
> *(Agulan L6.0, slides 7 and 10)*

### 12.2 Run-of-river without pondage

> [!info] Run-of-river plant without pondage
> - **Stores no water**; uses the flow as it comes.
> - No control: floods or light load → water spills and is wasted; low flow → output falls.
> - Good flow → can carry base load. Low flow → may serve peaks.
> - Headwater level moves with the flow.
> - **Firm capacity = set by the river's minimum flow.**
>
> *(Agulan L6.0, slide 8)*

### 12.3 Run-of-river with pondage

> [!info] Run-of-river plant with pondage
> - A small pond behind the dam.
> - Draws **more** than the river flow at peak hours; refills at light-load hours.
> - **Storage plants** with large reservoirs work well as both base-load and peak-load plants.
>
> *(Agulan L6.0, slide 10)*

![[9.10-03-run-of-river-plants.png|640]]
*Without pondage (left: conduit draws straight from the river) and with pondage (right: small reservoir behind a low dam). Agulan L6.0, slides 9 and 11.*

### 12.4 By load

1. **Base-load:** large storage, runs continuously.
2. **Peak-load:** run-of-river with pondage, runs at peak hours only.
3. **Pumped storage.**

### 12.5 Pumped storage

> [!info] Pumped-storage plant
> - **Head-water pond + tail-water pond**, joined by a penstock; reversible pump-turbine (or separate pump and turbine) at the bottom.
> - **Off-peak:** surplus base-load energy pumps water **up**. Energy stored as potential energy.
> - **Peak:** water runs **down** through the turbine.
>
> *(Agulan L6.0, slide 12)*
>
> - Uses more energy pumping than it returns: round trip about **70 to 80 %**.
> - Its value is **economic**: buys cheap off-peak energy, sells at the peak, and lets base-load units run steady ([[9.7 Variable Load Problems]]).
>
> Example: pump-motor 85 %, turbine-generator 88 % → round trip $(0.85)(0.88) = 74.8\ \%$.

![[9.10-04-pumped-storage-plant.png|560]]
*Head-water reservoir, penstock, reversible pump-turbine and generator-motor, tail-water pond. Agulan L6.0, slide 13.*

### 12.6 By head

*(Agulan L6.0, slide 7; Agulan L6.0 PS, p. 2)*

| Class | Head | Turbine |
|---|---|---|
| High-head | above 100 m | Pelton (impulse) |
| Medium-head | 30 to 100 m | Francis |
| Low-head | below 30 m | Kaplan and Francis |

- Boundaries are fuzzy. Capote & Mandawe: **no exact critical head**; they put impulse at **150 m and above** *(p. 522)*.
- The feet-based table is in §15.6.

> [!question]- Quick check §12
> Pondage or storage: which one carries water from August into March?
> > [!success]- Answer
> > **Storage** (months). Pondage only shifts water within a day to a week.

---

## 13. Site selection

> [!tldr] Key idea
> Enough water, a good head, a strong foundation, and a way to get machinery in.

*(Agulan L6.0, slide 16; Agulan L6.0 PS, p. 4)*

| Factor | Look for |
|---|---|
| Water availability | Run-off data over many years |
| Water storage | Storage through the whole year |
| Head | Most economical head; a dam possible to get it |
| Geology | Strong foundation; low earthquake frequency |
| Water quality | Not too corrosive to metal structures |
| Sedimentation | Low silt; silt slowly eats reservoir capacity |
| Social and environmental | Submerged land, biodiversity, cultural and historic sites |
| Access | Roads or railway for materials and heavy machinery |
| Multipurpose use | Irrigation, flood control, navigation, recreation share the civil-works cost |

> [!question]- Quick check §13
> Why does sedimentation matter for site choice?
> > [!success]- Answer
> > Silt settles in the reservoir and slowly reduces its storage capacity.

---

## 14. Components of the hydroelectric plant

> [!tldr] Key idea
> Water path: **reservoir → dam/gate → pressure tunnel → surge tank → penstock → turbine → draft tube → tailrace.**

### 14.1 The component list

- Slides list 11: reservoir, dam, spillway, gate, pressure tunnel, penstock, surge tank, water turbine, draft tube, tailrace, generator + step-up transformer *(Agulan L6.0, slide 17)*.
- Capote & Mandawe add: trash rack, silt sluice, valve *(pp. 517 to 518)*.

![[9.10-05-main-components.png|560]]
*Reservoir, dam, spillway, trash rack, valve, silt sluice, surge chamber, penstock, turbine, generator, draft tube, tailrace, tailwater. Agulan L6.0, slide 19.*

### 14.2 Upstream parts

| Component | Job |
|---|---|
| **Water reservoir** | Stores rainy-season water for the dry season; its surface = **headwater level** *(Agulan L6.0, slide 20)* |
| **Head water** | The water in the reservoir *(Capote & Mandawe p. 517)* |
| **Dam** | Raises the water level: more head, more capacity; built across a large river with an elevation drop *(Agulan L6.0, slide 20)*. Capote: the concrete structure enclosing the reservoir *(p. 518)*; dams are also earth or rockfill |
| **Spillway** | **Safety valve** of the dam: discharges overflow when full, keeps the head, prevents overtopping *(Agulan L6.0, slide 20; Capote & Mandawe p. 517)* |
| **Gate / valve** | Regulates or shuts flow from the dam to the penstock *(Agulan L6.0, slide 20; Capote & Mandawe p. 518)* |
| **Trash rack** | Screen that keeps leaves and branches out of the penstock *(Capote & Mandawe p. 518)* |
| **Silt sluice** | Chamber that collects mud and discharges it *(Capote & Mandawe p. 518)* |

### 14.3 Conveyance and downstream parts

| Component | Job |
|---|---|
| **Pressure tunnel** | Reservoir → surge tank *(Agulan L6.0, slide 20)* |
| **Penstock** | Steel or reinforced-concrete pipe, reservoir or surge tank → turbine *(Agulan L6.0, slide 20; Capote & Mandawe p. 518)* |
| **Surge tank** | Protects penstock and tunnel from **water hammer** (14.4) *(Agulan L6.0, slide 21)* |
| **Water turbine** | Water energy → shaft work *(Agulan L6.0, slide 22; Capote & Mandawe p. 518)* |
| **Draft tube** | Turbine outlet → tail water; lets the turbine sit above tailwater (14.5) *(Agulan L6.0, slide 21; Capote & Mandawe p. 518)* |
| **Tailrace** | Channel back to the river; its water = **tail water**, its surface = **tailwater level** *(Agulan L6.0, slide 21; Capote & Mandawe p. 518)* |
| **Generator + step-up transformer** | Shaft work → electricity; voltage raised for transmission *(Agulan L6.0, slide 21)* |

### 14.4 Surge tank, up close

> [!info] Surge tank
> - Vertical standpipe or chamber, **open to the air at the top**, between the pressure tunnel and the penstock.
> - **Load drops** → gates close → the long water column slams to a stop → sharp pressure rise = **water hammer**.
> - The tank lets the water **rise into it**, absorbing the surge so it does not run back up the tunnel.
> - **Load rises** suddenly → the tank **supplies water** until the tunnel flow speeds up.
>
> *(Agulan L6.0, slide 21; Capote & Mandawe p. 518)*[^surge]

### 14.5 Draft tube, up close

> [!info] Draft tube
> - Metal pipe or concrete tunnel, **gradually widening**, on the outlet of a **reaction turbine**, submerged in tail water *(Agulan L6.0, slide 21)*.
> - **Job 1:** lets the turbine sit **above tailwater** without losing that height of head. The water column holds the runner outlet below atmospheric pressure.
> - **Job 2:** the widening shape turns exit kinetic energy back into pressure, lowering back pressure further.
> - Reaction turbines sit up to about **5 m (15 ft)** above tailwater; higher invites cavitation *(Capote & Mandawe p. 522)*.
> - **Impulse turbines have no draft tube:** the jet and buckets run in open air *(Capote & Mandawe p. 522)*.

> [!question]- Quick check §14
> Spillway vs surge tank: which protects the dam, which protects the penstock?
> > [!success]- Answer
> > Spillway → dam (overtopping). Surge tank → penstock and tunnel (water hammer).

---

## 15. Hydraulic turbines

> [!tldr] Key idea
> **Impulse** (Pelton): all pressure drop in the nozzle, jet in open air, high head. **Reaction** (Francis, Kaplan): pressure drops inside a full runner, needs a draft tube, medium to low head.

### 15.1 Definition

> [!info] Hydraulic turbine
> Converts the water's pressure and kinetic energy into shaft work *(Capote & Mandawe p. 518)*. Water enters through the inlet valve, drives the runner and generator, and leaves through the draft tube *(Agulan L6.0, slide 22)*.

### 15.2 Classification

*(Agulan L6.0, slides 23 to 25; Agulan L6.0 PS, pp. 3 to 4)*

**By action on the blades**

- **Impulse:** pressure does **not** change through the runner; all the drop is in the nozzles; runner takes the jet's kinetic energy. Ex: Pelton.
- **Reaction:** pressure **does** change through the runner; velocity change and pressure drop react on the blades. Ex: Francis, Kaplan.

**By flow direction**

- **Axial:** parallel to the shaft (Kaplan, propeller).
- **Radial:** perpendicular to the shaft.
- **Mixed:** both. Modern Francis: **in radially, out axially**.

**By shaft axis**

- **Horizontal:** Pelton.
- **Vertical:** Kaplan, propeller, Francis.[^pelton-axis]

**By specific speed** (metric: rpm, kW, m; defined in §17.10)[^ns-units]

| Runner | Slow | Medium | Fast |
|---|---|---|---|
| Pelton | 5 to 15 | 16 to 30 | 31 to 70 |
| Francis | 60 to 150 | 151 to 250 | 251 to 400 |
| Kaplan | 300 to 450 | 451 to 700 | 701 to 1100 |

*(Agulan L6.0, slide 23)*

### 15.3 Pelton wheel (impulse)

> [!info] Pelton wheel
> - Also called the **tangential wheel**; water moves **tangent** to the wheel.
> - Uses the **kinetic energy of a high-speed jet**, hitting only a small part of the rim at any instant *(Agulan L6.0, slide 26; Capote & Mandawe p. 522)*.
> - Pressure → velocity in a stationary **nozzle**; the runner absorbs that kinetic energy *(Capote & Mandawe p. 520)*.
> - The jet hits a **splitter** in the middle of each bucket, splits in two, curves round, and leaves nearly backwards. That momentum change is the impulse that turns the shaft *(Agulan L6.0, slide 26)*.
> - **High head, small flow; no draft tube; efficiency 80 to 90 %** *(Capote & Mandawe p. 522)*.

![[9.10-06-pelton-wheel.png|560]]
*Pelton runner (left); installation with reservoir, penstock, surge tank and nozzle (right). Agulan L6.0, slide 27.*

### 15.4 Reaction turbines

> [!info] Reaction turbine
> - Power from **pressure and velocity together**, with water **completely filling the runner** *(Capote & Mandawe p. 522)*.
> - The "nozzles" are effectively on the moving part *(Capote & Mandawe p. 520)*.
> - Radial/mixed flow (Francis) or axial (propeller, Kaplan).
> - Needs a draft tube; efficiency about **85 to 95 %**, usually above impulse *(Capote & Mandawe p. 522)*.

> [!info] Francis turbine
> - Reaction turbine for **medium head**, after James B. Francis *(Agulan L6.0, slide 28; Capote & Mandawe p. 522)*.[^francis]
> - Usually **vertical** shaft.
> - Water enters a **spiral casing (volute)** that keeps its speed as it spreads round the runner.
> - **Guide vanes (wicket gates)** aim it onto the runner blades.
> - Pressure and angular momentum drop through the runner; the reaction drives it *(Agulan L6.0, slide 28)*.
> - Efficiency **90 to 94 %** *(Capote & Mandawe p. 522)*.

![[9.10-07-francis-turbine.png|560]]
*Francis: spiral casing and runner (left); installation with guide vanes, runner, draft tube, tailrace (right). Agulan L6.0, slide 29.*

> [!info] Propeller and Kaplan turbines
> - Axial-flow reaction turbines for **low head, large flow** *(Agulan L6.0, slide 30; Capote & Mandawe p. 522)*.
> - **Propeller:** few **fixed** blades; about **80 %** *(Capote & Mandawe p. 522)*.
> - **Kaplan:** **adjustable** blade pitch, set with the load → stays about **93 %** over a wide flow range *(Capote & Mandawe p. 522)*.
> - Guide vanes give the flow a swirl; the passage turns it from radial to axial; the swirling axial flow gives momentum to the blades *(Agulan L6.0, slide 30)*.

![[9.10-08-kaplan-turbine.png|420]]
*Kaplan in section: generator on top, vertical shaft, adjustable-blade runner below. Agulan L6.0, slide 31.*

![[9.10-02-heads-reaction-and-impulse-plants.png|520]]
*(A) Reaction plant: gross head runs to tailwater (draft tube recovers the turbine's height). (B) Impulse plant: gross head ends at the nozzle; height $z$ of the wheel above tailwater is lost. Capote & Mandawe p. 517.*

### 15.5 Impulse vs reaction, side by side

*(Agulan L6.0, slides 25 to 30; Capote & Mandawe pp. 520 to 522)*

| | Impulse (Pelton) | Reaction (Francis, propeller, Kaplan) |
|---|---|---|
| Pressure drop | Nozzle only | Guide vanes + runner |
| Runner passages | Partly full, atmospheric | Completely full, pressurized |
| Energy used | Jet kinetic energy | Pressure + kinetic |
| Flow | Tangential | Radial/mixed (Francis); axial (Kaplan) |
| Draft tube | None | Required |
| Head | High | Medium (Francis); low (Kaplan) |
| Flow rate | Small | Medium to large |
| Efficiency | 80 to 90 % | 85 to 95 % |

### 15.6 Picking a turbine by head

*(Agulan L6.0, slide 32; Agulan L6.0 PS, p. 4; Capote & Mandawe p. 521)*

| Net head | Metric | Turbine |
|---|---|---|
| up to 70 ft | up to 21 m | Propeller |
| 70 to 110 ft | 21 to 34 m | Propeller or Francis |
| 110 to 800 ft | 34 to 244 m | Francis |
| 800 to 1300 ft | 244 to 396 m | Francis or impulse |
| 1300 ft and up | 396 m and up | Impulse |

- By capacity (slides): **small → propeller; medium → Francis; high → impulse** *(Agulan L6.0, slide 32)*.
- **Why head decides:** head sets the water speed, $\sqrt{2gh}$.
  - High head → a few small jets carry the power at a sensible wheel speed.
  - Low head → only a runner passing huge axial flow can make the power at a usable speed.
- Specific speed (§17.10) puts this in one number.

> [!question]- Quick check §15
> 450 m net head, 3 m³/s. Which turbine, and why not Kaplan?
> > [!success]- Answer
> > 450 m ≈ 1476 ft > 1300 ft → **impulse (Pelton)**. $\sqrt{2gh} = 94$ m/s is far too fast for a reaction runner passing the whole flow; it would overspeed and cavitate.

---

## 16. Advantages and disadvantages

> [!tldr] Key idea
> No fuel, long life, cheap to run. But very expensive and slow to build, far from loads, and at the mercy of rainfall.

*(Agulan L6.0, slides 33 to 34; Agulan L6.0 PS, p. 5)*

### 16.1 Advantages (10)

1. **No fuel cost**: water is the cheapest energy source
2. Renewable; no pollution from the working fluid
3. **Highly reliable, long life**
4. Very low operating and maintenance charges
5. Low running cost
6. No ash, no smoke
7. Same works give flood control, irrigation, water supply
8. Built away from developed areas, so land cost is minor
9. Efficiency holds up well at variable load[^part-load]
10. Fewer supervising staff

### 16.2 Disadvantages (5)

1. **Very high initial cost**
2. **Long construction time**, especially the dam
3. Far from load centres → **long transmission lines**, cost and losses
4. Output **depends on water available**, season to season and year to year
5. Reservoir water lost to evaporation

> [!question]- Quick check §16
> Which turbine types actually keep good efficiency at part load?
> > [!success]- Answer
> > **Kaplan** (blades adjust) and **Pelton** (needle valves regulate the jets). Fixed-blade propeller units, and to a lesser degree Francis units, lose efficiency at part load.

---

## 17. Performance of the hydroelectric plant

> [!tldr] Key idea
> $P = \gamma Q h$, then multiply by efficiencies. **Gross head** minus friction = **net head**. Net head × $\gamma Q$ = water power → × $e_t$ = brake power → × $e_g$ = electric power.

### 17.1 Gross head

![[9.10-12-heads-of-a-hydroelectric-plant.png|560]]
*Headwater elevation (HWE) and tailwater elevation (TWE) above a datum; gross head $h_g$; friction loss $h_f$; net head $h_e$ at the turbine. Agulan L6.0 PS, p. 6.*

> [!info] Gross head
> Headwater elevation minus tailwater elevation (also: available head, head on site) *(Agulan L6.0 PS, p. 6; Capote & Mandawe p. 518)*.
>
> - $h_g = \text{HWE} - \text{TWE} = h_{hw} - h_{tw}$[^hw-symbol]
> - Units: m (ft)
>
> Example: HWE 420 m, TWE 305 m → $h_g = 115$ m.

### 17.2 Friction loss

> [!info] Friction head loss
> Head lost to friction between the moving water and the conduit (tunnel + penstock), and inside the water *(Capote & Mandawe p. 518)*.
>
> - Darcy: $h_f = \dfrac{fLv^2}{2gD}$
> - Morse: $h_f = \dfrac{2fLv^2}{gD}$
> - $f$ friction coefficient; $L$ penstock length incl. fittings; $v$ velocity; $D$ inside diameter
> - Often given as a **% of gross head** *(Agulan L6.0 PS, p. 6; Capote & Mandawe p. 518)*

**Darcy vs Morse: same law, different $f$**

- Darcy factor $f_D$ = 4 × Fanning factor $f_F$.
- Put $f_D = 4f_F$ into Darcy → you get Morse.
- $f = 0.005$ → Fanning → use **Morse**.
- $f = 0.02$ → Darcy → use **Darcy**.
- Fanning value in the Darcy formula → loss **4× too small**.

### 17.3 Net head and penstock efficiency

> [!info] Net (effective) head
> Gross head minus friction loss; what the turbine actually gets *(Agulan L6.0 PS, p. 7; Capote & Mandawe p. 519)*.
>
> - $h = h_e = h_g - h_f$
>
> Example: $h_g = 115$ m, loss 4 % → $h = 110.4$ m.

> [!info] Penstock efficiency
> *(Agulan L6.0 PS, p. 7; Capote & Mandawe p. 519)*
>
> - $e_p = \dfrac{\gamma Q h}{\gamma Q h_g} = \dfrac{h}{h_g}$
>
> Example: $110.4/115 = 96.0\ \%$.

### 17.4 Velocity through a gate

*(Agulan L6.0 PS, p. 7)*

- Potential energy at the gate's depth becomes jet kinetic energy: $mgh_{gL} = mv^2/2$
- $v = C_v\sqrt{2gh_{gL}}$
- $h_{gL}$ = depth from headwater surface to gate centre; $C_v$ = **0.97 to 0.99**
- Flow: $Q = A\,C_v\sqrt{2gh_{gL}}$[^cv-cd]

### 17.5 Head measured at the turbine inlet

> [!info] Head on an impulse (Pelton) turbine
> *(Agulan L6.0 PS, p. 8; Capote & Mandawe p. 520)*
>
> - $h = \dfrac{p}{\gamma} + \dfrac{v^2}{2g}$ (pressure head + velocity head at the nozzle inlet)
> - The wheel runs in air: its height above tailwater does **not** count (figure 9.10-02, B).
>
> Example: 2.5 MPa, 30 m/s → $h = 2500/9.81 + 30^2/19.62 = 254.84 + 45.87 = 300.7$ m.

> [!info] Head on a reaction (Francis, Kaplan) turbine
> *(Capote & Mandawe p. 520; Agulan L6.0 PS, p. 8)*[^vB]
>
> - $h = \dfrac{p}{\gamma} + z + \dfrac{V_A^2 - V_B^2}{2g}$
> - A = casing inlet; B = draft-tube exit; $z$ = height of A above tailwater
> - The draft tube is what makes $z$ count.
> - Exit velocity not given → take it as negligible.

### 17.6 Water power, brake power, electric power

> [!info] Water power
> Rate the water delivers energy to the turbine: weight flow × net head *(Agulan L6.0 PS, p. 7; Capote & Mandawe p. 519)*.[^wp-def]
>
> - $WP = \gamma Q h$
> - kW with $\gamma = 9.81$ kN/m³, $Q$ in m³/s, $h$ in m
> - English: $WP = \gamma Q h/550$ hp ($\gamma = 62.4$ lb/ft³, ft³/s, ft)
>
> Example: $Q = 10$ m³/s, $h = 50$ m → 4905 kW.

> [!info] Turbine and generator efficiency
> *(Capote & Mandawe p. 519)*[^et-def]
>
> - Turbine: $e_t = BP/WP$
> - Brake power: $BP = \gamma Q h\,e_t$
> - Generator output: $EP = \gamma Q h\,e_t\,e_g$
>
> Example: $WP = 4905$ kW, $e_t = 0.88$, $e_g = 0.96$ → $BP = 4316$ kW, $EP = 4144$ kW.

**The whole chain, reservoir to busbar:**

$$EP = \gamma Q h_g \times e_p \times e_t \times e_g$$

- $e_p e_t e_g$ = **overall plant efficiency** (gross head basis)
- $e_t e_g$ = **overall generation efficiency** (net head basis)
- Problems say which one; the answer depends on it.

### 17.7 The three efficiencies inside the turbine

*(Agulan L6.0 PS, p. 8; Capote & Mandawe p. 521)*

> [!info] Hydraulic efficiency
> - Utilized head ÷ net head
> - $e_h = \dfrac{h_u}{h} = 1 - \dfrac{h_{gL}}{h}$; $\ h_u = e_h h$
> - $h_{gL}$ here = runner hydraulic loss (friction, shock at entry, exit kinetic energy), not the gate depth of §17.4
>
> Example: $h = 43.82$ m, $e_h = 0.85$ → $h_u = 37.25$ m.

> [!info] Volumetric efficiency
> - Water actually through the runner ÷ water supplied; $Q_L$ leaks through clearances
> - $e_v = \dfrac{Q - Q_L}{Q} = 1 - \dfrac{Q_L}{Q}$

> [!info] Mechanical efficiency
> - Shaft power ÷ power given to the blades; the gap is bearing and seal friction[^em-def]
> - $e_m = \dfrac{BP}{\text{blade power}} = \dfrac{\text{blade power} - FP}{\text{blade power}}$

> [!info] Overall turbine efficiency
> - $e_o = e_h\,e_m\,e_v$
> - No leakage: $e_v = 1$, so $e_m = e_o/e_h$
>
> Example: $e_o = 0.82$, $e_h = 0.85$ → $e_m = 96.5\ \%$.

### 17.8 Generator speed

> [!info] Generator speed
> Synchronous machine: speed fixed by frequency and poles *(Agulan L6.0 PS, p. 7; Capote & Mandawe p. 520)*.
>
> - $N = \dfrac{120f}{P}$; $N$ rpm, $f$ Hz (**60 Hz** in the Philippines), $P$ poles (**always even**)
>
> Example: 24 poles → $N = 7200/24 = 300$ rpm.
>
> - Hydro turbines turn slowly vs steam turbines (3600 rpm, 2 poles), so hydro generators have **many poles**.

### 17.9 Peripheral coefficient

> [!info] Peripheral coefficient (speed ratio)
> Runner rim speed ÷ spouting velocity $\sqrt{2gh}$ *(Agulan L6.0 PS, p. 8; Capote & Mandawe p. 521)*.
>
> - $\phi = \dfrac{V_p}{\sqrt{2gh}} = \dfrac{\pi D N}{\sqrt{2gh}}$
> - $D$ m; $N$ in **rev/s** (with rpm: $V_p = \pi DN/60$)
> - Pelton: $\phi \approx$ **0.43 to 0.47**. Bucket speed ≈ half the jet speed, so the water leaves with least kinetic energy; bucket friction pulls the best value a bit below 0.5.

### 17.10 Specific speed

> [!info] Specific speed
> Speed of a geometrically similar runner sized to make **unit power under unit head**. One number that places a runner among the types, combining power, head and speed *(Capote & Mandawe p. 521; Agulan L6.0 PS, p. 8)*.
>
> - English: $N_s = \dfrac{N\sqrt{\text{hp}}}{h^{5/4}}$ (rpm, hp, ft)
> - SI inputs: $N_s = \dfrac{0.2623\,N\sqrt{\text{kW}}}{h^{5/4}}$ (rpm, kW, m)
> - Power = power of **one unit**
>
> Example: $N = 400$ rpm, 1986 kW, $h = 60$ m → $N_s = (0.2623)(400)(44.56)/166.99 = 28.0$.

**The 0.2623 trap**

- 0.2623 is just a unit conversion:

$$N_s = \frac{N\sqrt{\text{kW}/0.746}}{(h/0.3048)^{5/4}} = \left[\frac{0.3048^{5/4}}{\sqrt{0.746}}\right]\frac{N\sqrt{\text{kW}}}{h^{5/4}} = 0.2622\,\frac{N\sqrt{\text{kW}}}{h^{5/4}}$$

- So the SI-looking formula returns the **English** value.
- Metric $N\sqrt{\text{kW}}/h^{5/4}$ ≈ **3.81 ×** the English value. The §15.2 table is metric.[^ns-units]
- Higher $N_s$ = more flow for its size: **Pelton lowest, Kaplan highest**.

### 17.11 Energy in a reservoir

> [!info] Energy from a reservoir drawdown
> - $E = \gamma V h = \rho g A\,\Delta y\,h$
> - $V = A\,\Delta y$ (surface area × level drop)
> - J with SI units; $1$ kWh $= 3.6\times10^6$ J

### 17.12 Power of a stream with no head

> [!info] Kinetic power of a stream
> - An in-stream turbine with no dam has **no head**, only kinetic energy.
> - $P = \tfrac12 \rho A v^3$ (mass flow $\rho A v$ × $v^2/2$)
>
> Example: $A = 18$ m², $v = 2.5$ m/s → 140.6 kW (Worked Example 12).

### 17.13 Hydrograph and flow duration curve

> [!info] Hydrograph
> - River discharge vs time (daily, monthly, yearly means), **in time order**.
> - Area under it = volume that flowed.
> - **Mean flow** = total volume ÷ period.

> [!info] Flow duration curve
> - Same flows sorted **highest to lowest**, each plotted against the **% of time it is equalled or exceeded**.
> - Shows the flow available for any fraction of the year.
> - Flow available **100 % of the time** sets the **firm (primary) power** of a run-of-river plant.

> [!question]- Quick check §17
> You are given $f = 0.005$ and asked for the friction loss. Which formula?
> > [!success]- Answer
> > Morse, $h_f = 2fLv^2/(gD)$: 0.005 is a Fanning factor. (Darcy with $f = 0.02$ gives the same loss.)

---

## 18. Worked examples

> [!tldr] Key idea
> Before calculating: **which head** (gross, net, inlet) and **which efficiencies** (penstock, turbine, generator, overall)?

### 18.1 Example 8: Francis turbine heads

> [!example] Worked Example 8. Francis turbine with a vertical draft tube (Sample Problem 1)
> **Given:**
>
> - Francis turbine, vertical draft tube
> - gauge at casing inlet 372.6 kPa
> - inlet velocity 6 m/s
> - $Q = 2.5$ m³/s
> - hydraulic efficiency 85 %
> - overall 82 %
> - draft-tube top 1.5 m below casing centreline
> - tailrace 2.5 m below draft-tube top
> - no whirl
> - no leakage *(Agulan L6.0 PS, p. 9)*
>
> **Find:** (a) net head, (b) brake power, (c) plant output at generator efficiency 92 %, (d) mechanical efficiency
>
> **Basis.** The gauge is at the casing centreline (point A); the head is measured above the tailrace level; the velocity at the draft-tube exit is negligible; $\gamma = 9.81\ \text{kN/m}^3$.
>
> ![[9.10-11-problem-1-francis-heads.png|440]]
>
> **(a) Net head**
>
> $z = 1.5 + 2.5 = 4.0\ \text{m}$
>
> $\dfrac{p}{\gamma} = \dfrac{372.6\ \text{kPa}}{9.81\ \text{kN/m}^3} = 37.982\ \text{m}$
>
> $\dfrac{V_A^2}{2g} = \dfrac{(6\ \text{m/s})^2}{2(9.81\ \text{m/s}^2)} = 1.835\ \text{m}$
>
> $h = \dfrac{p}{\gamma} + z + \dfrac{V_A^2}{2g} = 37.982 + 4.0 + 1.835 = 43.817\ \text{m}$
>
> **(b) Brake power**
>
> $WP = \gamma Q h = (9.81\ \text{kN/m}^3)(2.5\ \text{m}^3/\text{s})(43.817\ \text{m}) = 1074.6\ \text{kW}$
>
> $BP = WP\,e_o = (1074.6)(0.82) = 881.2\ \text{kW}$
>
> **(c) Plant output**
>
> $EP = BP\,e_g = (881.2)(0.92) = 810.7\ \text{kW}$
>
> **(d) Mechanical efficiency** (no leakage, $e_v = 1$)
>
> $e_m = \dfrac{e_o}{e_h\,e_v} = \dfrac{0.82}{(0.85)(1)} = 0.9647$
>
> > [!success] Answer
> > (a) $h = 43.82$ m; (b) $BP = 881.2$ kW; (c) $EP = 810.7$ kW; (d) $e_m = 96.5\ \%$.
>
> **Notes**
>
> - "No whirl" = no rotation left in the exit water, so no energy leaves as swirl.
> - Utilized head $= (0.85)(43.817) = 37.24$ m; the other 6.57 m is runner loss.

### 18.2 Example 9: designing a Pelton wheel

> [!example] Worked Example 9. Design of a Pelton wheel (Sample Problem 2)
> **Given:**
>
> - 6000 kW
> - net head 300 m
> - 550 rpm
> - jet/wheel diameter 1/10
> - overall efficiency 0.85
> - $C_v = 0.98$
> - $\phi = 0.46$ *(Agulan L6.0 PS, p. 9)*
>
> **Find:** (a) water flow, (b) wheel diameter, (c) jet diameter, (d) number of jets
>
> **Basis.** The 6000 kW is the shaft power; the overall efficiency relates it to the water power; the speed ratio is referred to $\sqrt{2gh}$.
>
> **(a) Quantity of water**
>
> $Q = \dfrac{P}{\gamma h\,e_o} = \dfrac{6000\ \text{kW}}{(9.81\ \text{kN/m}^3)(300\ \text{m})(0.85)} = \dfrac{6000}{2501.55} = 2.3985\ \text{m}^3/\text{s}$
>
> **(b) Wheel diameter**
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = \sqrt{5886} = 76.720\ \text{m/s}$
>
> $V_p = \phi\sqrt{2gh} = (0.46)(76.720) = 35.291\ \text{m/s}$
>
> $D = \dfrac{V_p}{\pi N} = \dfrac{35.291\ \text{m/s}}{\pi\,(550/60\ \text{rev/s})} = \dfrac{35.291}{28.798} = 1.2255\ \text{m}$
>
> **(c) Jet diameter**
>
> $d = \dfrac{D}{10} = \dfrac{1.2255}{10} = 0.12255\ \text{m}$
>
> **(d) Number of jets**
>
> $V_j = C_v\sqrt{2gh} = (0.98)(76.720) = 75.186\ \text{m/s}$
>
> $a_j = \dfrac{\pi d^2}{4} = \dfrac{\pi(0.12255)^2}{4} = 0.011795\ \text{m}^2$
>
> $q_j = a_j V_j = (0.011795)(75.186) = 0.8868\ \text{m}^3/\text{s per jet}$
>
> $n = \dfrac{Q}{q_j} = \dfrac{2.3985}{0.8868} = 2.70 \rightarrow 3\ \text{jets}$
>
> > [!success] Answer
> > (a) $Q = 2.40\ \text{m}^3/\text{s}$; (b) $D = 1.226$ m; (c) $d = 122.6$ mm; (d) 3 jets.
>
> **Notes**
>
> - Round jets **up**: 2 jets of this size cannot pass the flow.
> - With 3 jets, each carries 0.7995 m³/s; a designer would throttle slightly or shrink $d$ to 116.4 mm.
> - 550 rpm is not synchronous at 60 Hz ($7200/550 = 13.1$ poles). A real design would take 12 poles (600 rpm) or 14 (514.3 rpm) and resize.

### 18.3 Example 10: how many Francis units

> [!example] Worked Example 10. Number of Francis units (Sample Problem 3)
> **Given:**
>
> - head 60 m
> - 33 m³/s available
> - Francis turbines of specific speed 28 at 400 rpm
> - overall efficiency 82 % *(Agulan L6.0 PS, p. 9)*
>
> **Find:** maximum power available; number of units
>
> **Basis.** The specific speed is taken in the English units of the handout's formula (with SI inputs, the 0.2623 form).[^ns-units]
>
> **Total power available**
>
> $P = \gamma Q h\,e_o = (9.81)(33)(60)(0.82) = 15{,}927.5\ \text{kW}$
>
> **Power of one unit, from the specific speed**
>
> $h^{5/4} = 60^{1.25} = 166.99$
>
> $\sqrt{P_1} = \dfrac{N_s\,h^{5/4}}{0.2623\,N} = \dfrac{(28)(166.99)}{(0.2623)(400)} = \dfrac{4675.7}{104.92} = 44.564$
>
> $P_1 = (44.564)^2 = 1986.0\ \text{kW per unit}$
>
> **Number of units**
>
> $n = \dfrac{15{,}927.5}{1986.0} = 8.02 \rightarrow 8\ \text{units}$
>
> > [!success] Answer
> > Maximum power available $= 15{,}928$ kW $\approx 15.9$ MW; **8 units** of about 1990 kW each.
>
> **Notes**
>
> - 0.02 extra is within data rounding → **8**, not 9.
> - If 28 were read as metric: 137 kW per unit, 117 units, and a metric 28 is a **Pelton**, not a Francis. That is how you know the units are English.

### 18.4 Example 11: reservoir drawdown

> [!example] Worked Example 11. Fall of the reservoir level (Sample Problem 4)
> **Given:**
>
> - reservoir area 50 km²
> - head 100 m
> - $13.5\times10^6$ kWh delivered in 5 h
> - overall generation efficiency 75 % *(Agulan L6.0 PS, p. 9)*
>
> **Find:** fall in reservoir level after 5 h
>
> **Basis.** The head stays at 100 m during the drawdown (the fall is small against 100 m); $\rho = 1000\ \text{kg/m}^3$.
>
> **Energy drawn from the water**
>
> $E_{\text{in}} = \dfrac{E_{\text{out}}}{e_o} = \dfrac{13.5\times10^6\ \text{kWh}}{0.75} = 18.0\times10^6\ \text{kWh}$
>
> $E_{\text{in}} = (18.0\times10^6\ \text{kWh})(3.6\times10^6\ \text{J/kWh}) = 6.48\times10^{13}\ \text{J}$
>
> **Volume of water**
>
> $V = \dfrac{E_{\text{in}}}{\rho g h} = \dfrac{6.48\times10^{13}\ \text{J}}{(1000\ \text{kg/m}^3)(9.81\ \text{m/s}^2)(100\ \text{m})} = 6.6055\times10^{7}\ \text{m}^3$
>
> **Fall in level**
>
> $\Delta y = \dfrac{V}{A} = \dfrac{6.6055\times10^{7}\ \text{m}^3}{50\times10^{6}\ \text{m}^2} = 1.321\ \text{m}$
>
> > [!success] Answer
> > The reservoir level falls by about **1.32 m**.
>
> - Average output $= 13.5\times10^6/5 = 2.7\times10^6$ kW: a huge plant. The 50 km² surface keeps the drop to about a metre.

### 18.5 Example 12: run-of-river stream

> [!example] Worked Example 12. Run-of-river plant on a stream (Sample Problem 5)
> **Given:**
>
> - stream area 18 m²
> - velocity 2.5 m/s
> - electrical output 61 kW *(Agulan L6.0 PS, p. 9)*
>
> **Find:** overall efficiency
>
> **Basis.** No head is given: the plant uses the kinetic energy of the stream; $\rho = 1000\ \text{kg/m}^3$.
>
> **Kinetic power of the stream**
>
> $P_{\text{kin}} = \tfrac12 \rho A v^3 = \tfrac12(1000\ \text{kg/m}^3)(18\ \text{m}^2)(2.5\ \text{m/s})^3 = 140{,}625\ \text{W} = 140.6\ \text{kW}$
>
> **Overall efficiency**
>
> $e_o = \dfrac{61}{140.6} = 0.434$
>
> > [!success] Answer
> > $e_o = 43.4\ \%$.
>
> - An open-stream machine can't take all the kinetic energy (the water must keep moving). Like a wind turbine it is capped by the **Betz limit, 59.3 %** ([[9.1 Introduction to Power Plants#4.8 Wind power plant|9.1, Section 4.8]]). So 43 % is realistic.

### 18.6 Example 13: hydrograph and flow duration

> [!example] Worked Example 13. Hydrograph, flow duration curve and power at mean flow (Sample Problem 6)
> **Given:**
>
> - monthly runoff (million m³): Jan 40, Feb 25, Mar 20, Apr 10, May 0, Jun 50, Jul 75, Aug 100, Sep 110, Oct 60, Nov 50, Dec 40
> - head 80 m
> - overall generation efficiency 85 %
> - 30-day months *(Agulan L6.0 PS, p. 9)*
>
> **Find:** (a) hydrograph and mean flow, (b) flow duration curve, (c) power in MW at mean flow
>
> **Basis.** One month $= (30)(24)(3600) = 2{,}592{,}000$ s.
>
> **Monthly flows in m³/s**
>
> $Q = \dfrac{V_{\text{month}}}{2{,}592{,}000\ \text{s}}$; for January, $Q = \dfrac{40\times10^6}{2{,}592{,}000} = 15.43\ \text{m}^3/\text{s}$
>
> | Month | Volume (10⁶ m³) | Q (m³/s) | Month | Volume (10⁶ m³) | Q (m³/s) |
> |---|---|---|---|---|---|
> | Jan | 40 | 15.43 | Jul | 75 | 28.94 |
> | Feb | 25 | 9.65 | Aug | 100 | 38.58 |
> | Mar | 20 | 7.72 | Sep | 110 | 42.44 |
> | Apr | 10 | 3.86 | Oct | 60 | 23.15 |
> | May | 0 | 0 | Nov | 50 | 19.29 |
> | Jun | 50 | 19.29 | Dec | 40 | 15.43 |
>
> **(a) Mean flow**
>
> $V_{\text{year}} = 40 + 25 + 20 + 10 + 0 + 50 + 75 + 100 + 110 + 60 + 50 + 40 = 580\times10^6\ \text{m}^3$
>
> $\bar V = \dfrac{580\times10^6}{12} = 48.333\times10^6\ \text{m}^3/\text{month}$
>
> $\bar Q = \dfrac{48.333\times10^6\ \text{m}^3}{2{,}592{,}000\ \text{s}} = 18.647\ \text{m}^3/\text{s}$
>
> ![[9.10-09-problem-6-hydrograph.png|560]]
>
> **(b) Flow duration curve.** The flows in descending order, each against the percentage of the year it is equalled or exceeded ($k/12 \times 100$):
>
> | Rank $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|
> | Q (m³/s) | 42.44 | 38.58 | 28.94 | 23.15 | 19.29 | 19.29 | 15.43 | 15.43 | 9.65 | 7.72 | 3.86 | 0 |
> | % of time | 8.3 | 16.7 | 25.0 | 33.3 | 41.7 | 50.0 | 58.3 | 66.7 | 75.0 | 83.3 | 91.7 | 100 |
>
> ![[9.10-10-problem-6-flow-duration-curve.png|560]]
>
> **(c) Power at mean flow**
>
> $P = \gamma \bar Q h\,e_o = (9.81\ \text{kN/m}^3)(18.647\ \text{m}^3/\text{s})(80\ \text{m})(0.85) = 12{,}439\ \text{kW}$
>
> > [!success] Answer
> > (a) Mean flow $= 48.33\times10^6\ \text{m}^3$ per month $= 18.65\ \text{m}^3/\text{s}$; (b) flow duration curve as plotted; (c) $P = 12.44$ MW at mean flow.
>
> **Notes**
>
> - Mean flow is equalled or exceeded only **half** the year (June to November); in May the river is dry.
> - A run-of-river plant here would have **no firm power**.
> - To give 12.4 MW steadily it needs a **storage reservoir** to carry wet-season water into the dry months.

> [!question]- Quick check §18
> In Example 8, why is the 4 m between the casing and the tailrace added to the head?
> > [!success]- Answer
> > It is a **reaction** turbine with a **draft tube**, which keeps that height usable. On a Pelton wheel it would be lost.

---

## Self-checks for Day 3

> [!question]- 1. Why does a Francis turbine need a draft tube and a Pelton wheel does not?
> > [!success]- Answer
> > - **Francis:** runner runs full, under pressure; a closed water-filled tube joins it to the tail water. The column holds the outlet below atmospheric, so the runner's height above tailwater still counts, and the widening tube recovers exit kinetic energy.
> > - **Pelton:** works in open air at atmospheric pressure. Once the jet leaves the nozzle nothing can hold a column below the wheel, so the wheel's height is simply lost. A draft tube would do nothing.

> [!question]- 2. A Francis runner has specific speed 28 in English units. Metric value? Where in the §15.2 table?
> > [!success]- Answer
> > - $N_{s,\text{metric}} = 28/0.2622 = 106.8$ → a **slow Francis** (60 to 150).
> > - The same 28 read as metric would sit in the **Pelton** range. Settle the units first.

> [!question]- 3. Load is suddenly rejected. What happens in the penstock with and without a surge tank?
> > [!success]- Answer
> > - The governor closes the wicket gates.
> > - **No surge tank:** the whole column from reservoir to turbine must be stopped by the pressure rise at the gates. Water hammer; can burst the penstock.
> > - **With a surge tank:** only the short column between tank and gates stops abruptly. The long tunnel column flows into the tank; the level rises, then oscillates down as the column slows.
> > - Pressure rise is limited to the water height in the tank.

> [!question]- 4. Gross head 115 m; friction 4 % of gross; 20 m³/s; turbine 0.90; generator 0.96. Output and overall efficiency?
> > [!success]- Answer
> > - $h = (0.96)(115) = 110.4$ m
> > - $EP = (9.81)(20)(110.4)(0.90)(0.96) = 18{,}715$ kW
> > - Overall (gross-head basis): $e_p e_t e_g = (0.96)(0.90)(0.96) = 82.9\ \%$

> [!question]- 5. How many poles for a 60 Hz generator at 200 rpm? Why would a 15 m Kaplan unit get more poles than a 150 m Francis unit of the same power?
> > [!success]- Answer
> > - $P = 120f/N = 7200/200 = $ **36 poles**
> > - At given power and specific speed, $N = N_s h^{5/4}/\sqrt{P}$: speed **rises with head**.
> > - The low-head Kaplan turns slower (despite its high $N_s$), so it needs more poles for 60 Hz.

> [!question]- 6. Why build pumped storage if it returns only about three quarters of what it takes in?
> > [!success]- Answer
> > - It takes in **cheap off-peak** energy that base-load units would otherwise waste running at poor part load.
> > - It returns energy at the **peak**, displacing expensive peaking generation.
> > - It is also fast-starting reserve.
> > - The value is in the **timing**, not the kWh.

---

# Appendix A. Consolidated formula sheet

## A.1 Gas turbine plant (Days 1 and 2)

| Quantity | Formula | Units |
|---|---|---|
| Pressure ratio | $r_p = P_2/P_1 = P_3/P_4$ | |
| Isentropic temperatures (cold air) | $T_2 = T_1 r_p^{(k-1)/k}$; $T_4 = T_3/r_p^{(k-1)/k}$ | K |
| Isentropic states (air table) | $P_{r2} = P_{r1}r_p$; $P_{r4} = P_{r3}/r_p$ | |
| Gas flow | $\dot m_g = \dot m_a + \dot m_f = \dot m_a(1 + F/A)$ | kg/s |
| Compressor work | $W_C = \dot m_a(h_2 - h_1) = \dot m_a c_{pa}(T_2 - T_1)$; actual $W_C/e_C$ | kW |
| Heat supplied by fuel | $Q_f = \dot m_f Q_h = \dot m_a (F/A) Q_h$ | kW |
| Combustor balance | $\dot m_a[(1 + F/A)h_3 - h_2] = e_{cc}\,\dot m_f Q_h$ | kW |
| Turbine work | $W_T = \dot m_g(h_3 - h_4) = \dot m_a(1 + F/A)c_{pg}(T_3 - T_4)$; actual $e_T W_T$ | kW |
| Compressor efficiency | $e_C = (T_2 - T_1)/(T_2' - T_1)$ | |
| Turbine efficiency | $e_T = (T_3 - T_4')/(T_3 - T_4)$ | |
| Net work | $W_{\text{net}}' = W_T' - W_C' - W_{\text{aux}}$ | kW |
| Thermal efficiency | $e_t' = W_{\text{net}}'/Q_f$; overall $e_o = EP/Q_f$ | |
| Ideal Brayton efficiency | $1 - 1/r_p^{(k-1)/k}$ | |
| Combustor efficiency | $e_{cc} = Q_{\text{air}}/Q_{\text{fuel}}$ | |
| Back work ratio | $\text{BWR} = W_C'/W_T'$ | |
| Work ratio | $W_{\text{net}}/W_T = 1 - \text{BWR}$ | |
| Air rate | $3600/w_{\text{net}}$ | kg/kWh |
| Net plant heat rate | $3600/e_o$ | kJ/kWh |
| Regenerator effectiveness | $e_{rg} = (T_x - T_2)/(T_4 - T_2)$; $T_x - T_2 = T_4 - T_y$ (Mallare: $x = 5$, $y = 6$) | |
| Closed cycle, cold air | $Q_A = \dot m c_p(T_3 - T_2)$; $Q_R = \dot m c_p(T_4 - T_1)$; $W_{\text{net}} = Q_A - Q_R$ | kW |
| Actual states, air table | $h_2' = h_1 + (h_2 - h_1)/e_C$; $h_4' = h_3 - e_T(h_3 - h_4)$ | kJ/kg |
| Combined cycle | $e_{cc} = e_{GT} + e_{ST}(1 - e_{GT})$ (all rejected heat recovered) | |

Constants: air $c_p = 1.005\ \text{kJ/kg·K}$, $c_v = 0.718\ \text{kJ/kg·K}$, $k = 1.4$, $R = 0.287\ \text{kJ/kg·K}$ (Capote & Mandawe take $c_p = 1.0$).

| Quantity | Formula | Units |
|---|---|---|
| Brayton work and heat (cold air) | $w_C = c_p(T_2 - T_1)$; $q_A = c_p(T_3 - T_2)$; $w_T = c_p(T_3 - T_4)$ | kJ/kg |
| Pressure ratio for maximum work | $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]}$; then $T_2 = T_4 = \sqrt{T_1T_3}$ | |
| Ideal regenerator, cold air | $e = 1 - (T_1/T_3)\,r_p^{(k-1)/k}$ | |
| Optimum intermediate pressure | $P_x = \sqrt{P_1P_2}$ (two stages, perfect intercooling or reheating) | kPa |
| Mass flow from inlet volume flow | $\dot m = P_1\dot V_1/(RT_1)$ | kg/s |
| HRSG balance | $\dot m_g c_p(T_{\text{in}} - T_{\text{stack}}) = \dot m_s(h_{\text{steam}} - h_{\text{feed}})$ | kW |
| Combined cycle with recovery effectiveness | $e_{cc} = e_{GT} + e_{ST}\,e_{HR}(1 - e_{GT})$ | |

| Quantity | Formula | Units |
|---|---|---|
| Ericsson cycle | $q_H = RT_H\ln r_p$; $q_L = RT_L\ln r_p$; $w = R(T_H - T_L)\ln r_p$; regenerator $c_p(T_H - T_L)$ | kJ/kg |
| Stirling cycle | $q_H = RT_H\ln r$; $w = R(T_H - T_L)\ln r$; regenerator $c_v(T_H - T_L)$ ($r = V_{\max}/V_{\min}$) | kJ/kg |
| Ericsson or Stirling with ideal regenerator | $e = 1 - T_L/T_H$ | |
| Gas constants | $c_p - c_v = R$; $k = c_p/c_v$; $c_v = R/(k-1)$; $c_p = kR/(k-1)$; $R = 8.314/M$ | kJ/kg·K |
| Isothermal process | $W = Q = mRT\ln(V_2/V_1) = mRT\ln(P_1/P_2)$ | kJ |

## A.2 Hydroelectric plant (Day 3)

**Heads**

| Quantity | Formula |
|---|---|
| Gross head | $h_g = \text{HWE} - \text{TWE}$ |
| Friction loss (Darcy, $f_D$) | $h_f = f_D L v^2/(2gD)$ |
| Friction loss (Morse, Fanning $f_F = f_D/4$) | $h_f = 2f_F L v^2/(gD)$ |
| Net head | $h = h_g - h_f$ |
| Penstock efficiency | $e_p = h/h_g$ |
| Velocity through a gate | $v = C_v\sqrt{2gh_{gL}}$; $Q = A v$ |
| Head on an impulse turbine | $h = p/\gamma + v^2/2g$ |
| Head on a reaction turbine | $h = p/\gamma + z + (V_A^2 - V_B^2)/2g$ |
| Utilized head | $h_u = e_h h$ |

**Power and efficiency**

| Quantity | Formula |
|---|---|
| Water power | $WP = \gamma Q h$ (kW with 9.81 kN/m³, m³/s, m); $\gamma Q h/550$ hp in English units |
| Brake power | $BP = \gamma Q h\,e_t$ |
| Generator output | $EP = \gamma Q h\,e_t e_g$ |
| Plant output from the gross head | $EP = \gamma Q h_g\,e_p e_t e_g$ |
| Hydraulic efficiency | $e_h = h_u/h = 1 - h_{gL}/h$ |
| Volumetric efficiency | $e_v = (Q - Q_L)/Q$ |
| Mechanical efficiency | $e_m = BP/\text{blade power}$ |
| Overall turbine efficiency | $e_o = e_h e_m e_v$ |
| Kinetic power of a stream | $P = \tfrac12\rho A v^3$ |
| Energy from a reservoir drawdown | $E = \rho g A\,\Delta y\,h$ |

**Speed**

| Quantity | Formula |
|---|---|
| Generator speed | $N = 120f/P$ ($P$ even) |
| Peripheral coefficient | $\phi = \pi D N/\sqrt{2gh}$ ($N$ in rev/s) |
| Specific speed, English | $N_s = N\sqrt{\text{hp}}/h^{5/4}$ (rpm, hp, ft) |
| Specific speed, SI inputs, English value | $N_s = 0.2623\,N\sqrt{\text{kW}}/h^{5/4}$ (rpm, kW, m) |
| Metric specific speed | $N\sqrt{\text{kW}}/h^{5/4} \approx 3.81 \times$ English value |

---

# Appendix B. Board traps

## B.1 Gas turbine plant

1. **The gas through the turbine includes the fuel:** $\dot m_g = \dot m_a(1 + F/A)$.
2. **Compressor efficiency divides the ideal work; turbine efficiency multiplies it.**
3. **Heat supplied is the fuel's heating value times the fuel flow;** the air receives $e_{cc}$ of it.
4. **$P_r$ is the relative pressure,** read from the air table against temperature.
5. **Back work ratio is compressor work over turbine work;** work ratio is net over turbine work; they add to 1.
6. **Air rate is kg of air per kWh of net work,** $3600/w_{\text{net}}$.
7. **Open cycle: part-load efficiency falls rapidly; closed cycle: load by pressure level, efficiency maintained.**
8. **Regeneration needs the exhaust hotter than the compressed air;** it helps low pressure ratios, not high ones.
9. **Intercooling and reheating raise the work; with regeneration they raise the efficiency.**
10. **Gas turbines are not self-starting.**
11. **With real machines, efficiency has a maximum at a finite pressure ratio;** a higher turbine inlet temperature raises both efficiency and work.
12. **Output falls on a hot day:** less dense air and more compressor work per kilogram.
13. **Combined cycle: gas turbine topping, steam bottoming, HRSG between them.**
14. **State the basis.** "Assume constant specific heats" means the cold-air standard; "consider the variation of specific heat" means the air table. The same unit gives 48.2 % and 46.6 %.
15. **With the fuel-air ratio fixed, find state 3 from the actual compressor exit $h_2'$,** not the isentropic one; a poorer compressor raises the turbine inlet temperature.
16. **CCGT** normally means combined cycle gas turbine; Mallare's deck uses it for the closed cycle.
17. **Symbols:** $e_t$ is the thermal efficiency in Agulan and Mallare; the turbine efficiency is $e_T$ in Capote & Mandawe and $\eta_t$ in Mallare.
18. **Ericsson and Stirling regenerator heat is internal;** it never counts in $q_H$. Ericsson uses $c_p$ and the pressure ratio; Stirling uses $c_v$ and the volume ratio.
19. **New gas, new constants:** recompute $k$, $c_p$ and $R$ ($c_v = R/(k-1)$, $c_p = kR/(k-1)$, $R = 8.314/M$).

## B.2 Hydroelectric plant

20. **Impulse turbine: the gross head ends at the nozzle.** The height of the wheel above the tailwater is lost; a reaction turbine with a draft tube uses it.
21. **Morse uses the Fanning factor,** one quarter of the Darcy factor.
22. **Turbine efficiency is brake power over water power;** generator efficiency is electric output over brake power.
23. **Which head:** water power on the net head gives turbine input; on the gross head it brings in the penstock efficiency.
24. **Overall generation efficiency** ($e_t e_g$) and **overall plant efficiency** ($e_p e_t e_g$) are different numbers.
25. **Specific speed:** establish the units. The 0.2623 formula takes kW and m but returns the English (hp, ft) value; metric values are about 3.8 times larger.
26. **Specific speed uses the power of one unit,** not of the whole station.
27. **Peripheral coefficient uses $N$ in rev/s;** specific speed and generator speed use rpm.
28. **Poles come in pairs;** 120f/N must be an even integer for a synchronous speed.
29. **Pelton wheel:** impulse, tangential flow, high head, low flow, no draft tube, horizontal shaft in the slides' classification.
30. **Francis:** reaction, mixed flow (radial in, axial out), medium head. **Kaplan:** reaction, axial flow, adjustable blades, low head, large flow.
31. **Pondage** smooths the daily load (days); **storage** carries water over seasons (months).
32. **Firm capacity of a run-of-river plant without pondage** is set by the minimum river flow.
33. **Surge tank** protects against water hammer on load rejection; the **spillway** protects the dam against overtopping.
34. **A stream with no head** has only kinetic power, $\tfrac12\rho A v^3$, not $\gamma Q h$.

---

# Appendix C. Source index

Every slide and page of the lesson sources, and where it is placed in this pack. Section numbers are this pack's (§1 to §7 Day 1, §8 to §10 Day 2, §11 to §18 Day 3).

**Agulan, Lesson 5.0 Gas Turbine Power Plant (35 slides)**

| Slides | Content | Placed in |
|---|---|---|
| 1 to 2 | Title; final topics | Not used (title and course outline) |
| 3 | Learning objectives | Overview |
| 4 | Gas turbine power plant | §1 |
| 5 | Gas turbine (figure) | §1 (figure 9.9-01) |
| 6 | Basic principle (energy conversion) | §1 |
| 7 | Working principle | §1; footnote mixture-compressed |
| 8 | Gas turbine and piston engine (figure) | §1 (figure 9.9-02) |
| 9 | Fuels used | §1 |
| 10 to 11 | Brayton cycle (text and figure) | §3 (figure 2.2-08), §8.1 to 8.3 |
| 12 to 15 | Open cycle gas turbine; advantages and disadvantages | §2.1 to 2.2 (figure 9.9-03); footnote closed-fig |
| 16 to 19 | Closed cycle gas turbine; advantages and disadvantages | §2.3 to 2.4 (figure 9.9-04); footnote closed-fig |
| 20 to 21 | Regeneration | §4.1; analysis in §4.2 to 4.5 |
| 22 | Layout of the gas turbine plant | §4.1 (figure 9.9-05) |
| 23 to 24 | Combined cycle gas turbine plant | §7 (figures 9.9-07, 9.9-08) |
| 25 to 29 | Main components | §5 (figure 9.9-06 from slide 26) |
| 30 | Types of gas turbine | §5.5 (figure 9.9-09) |
| 31 | Applications | §6 |
| 32 to 33 | Advantages and disadvantages | §6; footnotes speed-rpm, temp-2000 |
| 34 | Sample problems (title) | Not used; the problems are those of the handout |
| 35 | Closing slide | Not used |

**Agulan, Lesson 5.0 Problem Solving handout (12 pages)**

| Page | Content | Placed in |
|---|---|---|
| 1 | Objectives; introduction; basic and working principle | §1 |
| 2 | Typical layout; Brayton cycle | §1, §8.1 to 8.3 |
| 3 | Major components; advantages and disadvantages | §5, §6; footnotes speed-rpm, temp-2000 |
| 4 | Applications; open cycle, advantages and disadvantages | §2.1 to 2.2, §6 |
| 5 | Closed cycle, advantages and disadvantages | §2.3 to 2.4 |
| 6 to 7 | Air-standard analysis of the open cycle with the air table | §8.1 to 8.3; footnote pr-name |
| 8 to 9 | Cold-air-standard analysis | §8.1 to 8.3, §8.4 to 8.6 |
| 9 to 10 | Closed cycle analysis | §8.4 to 8.6; §3 |
| 10 to 11 | Actual cycle: compressor and turbine work, heat by fuel, net work, efficiencies, combustor efficiency, back work ratio | §8.9 to 8.14 |
| 11 to 12 | Ideal cycle with regenerator; regenerator effectiveness | §4.2 to 4.5, §8.9 to 8.14 |
| 12 | Sample problems 1 to 4 | Problems 1 and 2: Worked Examples 1 and 2 (footnotes ps12-basis, ps1-fuel); problem 3: Worked Example 3; problem 4: Worked Example 4; textbook variant of problems 2 and 3: Worked Examples 5 and 6 (footnote l5-p2) |

**Capote & Mandawe, Chapter 5 (pp. 345 to 348)**

| Page | Content | Placed in |
|---|---|---|
| 345 | Gas turbine sizes; air-standard plant and T–s diagram; isentropic relations | §1 (footnote capote-size); §3 (figure 2.2-04), §3.3 to 3.6 |
| 346 | Compressor work, heat added, turbine work, net work, cycle efficiency; actual-cycle T–s diagram | §3, §3.3 to 3.6, §8.1 to 8.3, §8.9 to 8.14 (figure 2.2-05) |
| 347 | Actual cycle: ideal and actual compressor and turbine work, heat supplied, net work, thermal and overall efficiency, compressor efficiency | §8.9 to 8.14 |
| 348 | Combustor efficiency; net plant heat rate; nine points to remember | §4.2 to 4.5 (ideal regenerator), §8.9 to 8.14, §10.3; footnote lucky-5 |

**Mallare, 05 Gas Turbine Power Plant (37 slides)**

| Slides | Content | Placed in |
|---|---|---|
| 1 | Title | Not used (title) |
| 2 | Presentation outline | Overview |
| 3 | Working principle; energy conversion; key characteristics | §1, §6 |
| 4 | Open cycle gas turbine, layout and components | §2.1 to 2.2 |
| 5 | Closed cycle gas turbine, layout and components | §2.3 to 2.4; footnote ccgt-closed |
| 6 | Brayton cycle, ideal and actual, on T–s and P–v diagrams | §8.1 to 8.3, §8.4 to 8.6; §3 |
| 7 | Analysis methods: constant and variable specific heats | §8.4 to 8.6 (figure 9.9-12) |
| 8 | Cold-air-standard equations | §8.1 to 8.3, §8.4 to 8.6 |
| 9 | Air-standard (variable specific heat) equations | §8.1 to 8.3 |
| 10 | Closed cycle analysis | §8.4 to 8.6 |
| 11 | General problem-solving framework | §8.7 to 8.8, §8.9 to 8.14 |
| 12 to 13 | Property evaluation, cold-air standard and air table | §8.7 to 8.8 |
| 14 to 17 | Sample Problem 1 and solution | Worked Example 1; footnote ps12-basis |
| 18 to 22 | Sample Problem 2 and solution | Worked Example 2 |
| 23 | Performance of the actual cycle | §8.9 to 8.14 |
| 24 to 28 | Sample Problem 3 and solution | Worked Example 3; footnote sp3-flow |
| 29 | Regeneration (recuperation) | §4.2 to 4.5 (figure 9.9-13); footnote regen-rp |
| 30 | Ideal cycle with regenerator; periodic regenerator temperature profiles | §4.2 to 4.5 (figure 9.9-14), §8.9 to 8.14 |
| 31 to 35 | Sample Problem 4 and solution | Worked Example 4; footnote sp4-deck |
| 36 | Real-life examples in the Philippines | §7 |
| 37 | Closing slide | Not used (closing slide) |

**Agulan, Lesson 6.0 Hydroelectric Power Plant (36 slides)**

| Slides | Content | Placed in |
|---|---|---|
| 1 to 2 | Title; final topics | Not used (title and course outline) |
| 3 | Learning objectives | Overview |
| 4 | Hydroelectric power plant | §11 |
| 5 | Basic principle (energy conversion) | §11 |
| 6 | Working principle | §11 |
| 7 | Classification by flow regulation, load and head | §12.1 to 12.6 |
| 8 to 9 | Run-of-river plant without pondage | §12.1 to 12.3 (figure 9.10-03) |
| 10 to 11 | Run-of-river plant with pondage; pondage and storage | §12.1 to 12.3 (figure 9.10-03) |
| 12 to 13 | Pumped-storage plant | §12.4 to 12.5 (figure 9.10-04) |
| 14 | Hydroelectric plants in the Philippines | §11 (table) |
| 15 | Layout of the hydroelectric plant | §11 (figure 9.10-01) |
| 16 | Site selection | §13 |
| 17 | Main components (list) | §14 |
| 18 | Inside a hydropower plant (figure) | §14; same components as figure 9.10-05, not reproduced |
| 19 | Main components (labelled figure) | §14 (figure 9.10-05) |
| 20 to 21 | Reservoir, dam, spillway, gate, pressure tunnel, penstock; surge tank, draft tube, tailrace, generator | §14 |
| 22 | Water turbine | §15.1 |
| 23 | Classification by shaft axis and by specific speed | §15.2; footnotes pelton-axis, ns-units |
| 24 | Classification by flow path | §15.2 |
| 25 | Impulse and reaction | §15.2, §15.5 |
| 26 to 27 | Pelton wheel | §15.3 (figure 9.10-06) |
| 28 to 29 | Francis turbine | §15.4 (figure 9.10-07); footnote francis |
| 30 to 31 | Kaplan turbine | §15.4 (figure 9.10-08) |
| 32 | Selection of turbine by head | §15.6 |
| 33 to 34 | Advantages and disadvantages | §16; footnote part-load |
| 35 | Sample problems (title) | Not used; the problems are those of the handout |
| 36 | Closing slide | Not used |

**Agulan, Lesson 6.0 Problem Solving handout (9 pages)**

| Page | Content | Placed in |
|---|---|---|
| 1 | Objectives; introduction; basic and working principle | §11 |
| 2 | Typical layout; classification of plants; reservoir, dam, spillway | §12, §14 |
| 3 | Gate to generator; classification of turbines | §14, §15.2 |
| 4 | Impulse and reaction; selection by head; site selection | §15.2, §15.6, §13 |
| 5 | Advantages and disadvantages | §16 |
| 6 | Heads diagram; gross head; friction loss (Darcy, Morse) | §17.1 to 17.4 (figure 9.10-12); footnote hw-symbol |
| 7 | Velocity at the gate; net head; penstock efficiency; flow; water power; turbine efficiency; brake and electric power; generator speed; utilized head | §17.1 to 17.4, §17.6 to 17.10; footnotes cv-cd, et-def |
| 8 | Heads on impulse and reaction turbines; peripheral coefficient; specific speed; total efficiency | §17.5, §17.7, §17.8 to 17.10; footnotes vB, em-def |
| 9 | Sample problems 1 to 6 | Worked Examples 8 to 13 |

**Capote & Mandawe, Chapter 12 Hydroelectric Power Plant (pp. 517 to 522)**

| Page | Content | Placed in |
|---|---|---|
| 517 | Definition; reaction-turbine and impulse-turbine plants; reservoir, head water, spillway | §11, §14, §15.4 (figure 9.10-02) |
| 518 | Dam to draft tube definitions; gross head; friction loss | §14 (footnote surge), §17.1 to 17.4 |
| 519 | Net head; penstock efficiency; flow; water power; turbine and generator efficiency | §17.1 to 17.4, §17.6; footnote wp-def |
| 520 | Generator speed; hydraulic efficiency; heads on impulse and reaction turbines | §17.5, §17.7, §17.8 to 17.10 |
| 521 | Peripheral coefficient; specific speed; total efficiency; selection by head | §15.6, §17.7, §17.8 to 17.10 |
| 522 | Types of hydraulic turbine: impulse, Francis, propeller, Kaplan | §15.3 to 15.5; footnote francis |

**Material returned from other vault notes**

| Vault note | What came back | Placed in |
|---|---|---|
| [[9.9 Gas Turbine Power Plants]] | All of it (Agulan L5.0, L5.0 PS, Mallare Deck 5, Capote & Mandawe Ch. 5) | Days 1 and 2 |
| [[2.2 Gas Power Cycles]], Section 5 | Brayton cycle, relations, back work ratio, pressure ratio for maximum work and its example (Agulan L5.0, slides 10 to 11) | §3, Worked Example B1 |
| [[2.2 Gas Power Cycles]], Sections 5.3 to 5.4 | Textbook pair of handout problems 2 and 3 at 1400 K; machine efficiencies in enthalpy form | Worked Examples 5 and 6; §8.9 to 8.14 |
| [[2.2 Gas Power Cycles]], Section 6 | Regeneration (Agulan L5.0, slides 20 to 21), ideal regenerator, intercooling, reheating, Ericsson and Stirling cycles | §4.2 to §4.7, Worked Example B2 |
| [[2.3 Vapor and Combined Power Cycles]], Section 9.3 | Combined gas-vapor cycle (Agulan L5.0, slides 23 to 24), HRSG balance, worked combined cycle | §7.3, Worked Example 7 |
| [[9.10 Hydroelectric Power Plants]] | All of it (Agulan L6.0, L6.0 PS, Capote & Mandawe Ch. 12) | Day 3 |

---

# Appendix D. Problem set readiness map

| Handout problem | Worked here | Method in | Key answer |
|---|---|---|---|
| L5.0 PS problem 1 | Worked Example 1 | §8.1 to 8.3, §8.7 to 8.8 | 1.882 kg/s; 48.2 % |
| L5.0 PS problem 2 | Worked Example 2; textbook variant Worked Example 5 | §8.4 to 8.6, §8.7 to 8.8 | 1.948 kg/s; 46.6 % |
| L5.0 PS problem 3 | Worked Example 3; textbook variant Worked Example 6 | §8.7 to 8.8, §8.9 to 8.14 | 21.8 %; BWR 0.708; 280.9 kW |
| L5.0 PS problem 4 | Worked Example 4 | §4.2 to 4.5, §8.9 to 8.14 | 25.5 %; 28.63 kg/kWh; 0.319 |
| L6.0 PS problem 1 | Worked Example 8 | §17.5 to 17.7 | 43.82 m; 881.2 kW; 810.7 kW; 96.5 % |
| L6.0 PS problem 2 | Worked Example 9 | §17.6, §17.8 to 17.10 | 2.40 m³/s; 1.226 m; 122.6 mm; 3 jets |
| L6.0 PS problem 3 | Worked Example 10 | §17.6, §17.8 to 17.10 | 15.9 MW; 8 units |
| L6.0 PS problem 4 | Worked Example 11 | §17.11 to 17.13 | 1.32 m |
| L6.0 PS problem 5 | Worked Example 12 | §17.11 to 17.13 | 43.4 % |
| L6.0 PS problem 6 | Worked Example 13 | §17.11 to 17.13 | 18.65 m³/s; 12.44 MW |

---

[^capote-size]: Capote & Mandawe (p. 345) describe the gas turbine as a combustion engine "in applications much above 10 MW," with large units "in 100 MW to approximately 230 MW." Gas turbines are built in all sizes, from microturbines of a few tens of kilowatts through industrial and aeroderivative units of 1 to 100 MW; the largest heavy-duty units now exceed 500 MW in simple cycle.

[^mixture-compressed]: Slide 7 says that "the air-fuel mixture is pressurized, burned, passed through a gas turbine, and discharged." Only air is compressed; the fuel is injected into the compressed air in the combustion chamber, as the rest of the slide and the handout (p. 1) describe.

[^closed-fig]: The legend of the closed-cycle figure (slide 17) describes state 3 as "Fuel + working fluid mixture at high pressure and temperature." In a closed cycle no fuel enters the working fluid: the fluid is heated indirectly in the heat exchanger, and state 3 is the working fluid alone at high pressure and temperature. Likewise, in the open-cycle figure (slide 13), state 3 is the hot combustion gas leaving the combustor rather than a "fuel air mixture after compression."

[^speed-rpm]: The slide and handout give "high operation speeds (40,000 to 100,000 rpm)." Such speeds belong to small gas turbines (microturbines and the high-pressure spools of small engines). Large generating units run at the synchronous speed of the generator, 3600 rpm on a 60 Hz system, and aeroderivative gas generators at roughly 5000 to 15,000 rpm.

[^temp-2000]: The slide gives the operating temperature as 2000 °C, and the handout (p. 3) prints "20000 °C," a misprint. Flame temperatures in the combustor reach about 2000 °C locally, but the gas entering the turbine is diluted to about 1300 to 1600 °C in current heavy-duty units, and lower in older and smaller ones. The speed of 100,000 rpm applies only to small machines, as in the note above.

[^pr-name]: The handout (p. 6) calls $P_r$ the "critical pressure." It is the **relative pressure** of Table A-17, a function of temperature only, defined so that along an isentrope $P_{r2}/P_{r1} = P_2/P_1$. The critical pressure is the pressure at the critical point of a substance (about 3.77 MPa for air) and has no part in this calculation.

[^ps1-fuel]: The handout and Mallare's deck (slides 14 and 18) print the fuel as "C₁₂H₂₈," which is not possible for a hydrocarbon: twelve carbon atoms carry at most 26 hydrogen atoms ($\text{C}_{12}\text{H}_{26}$, dodecane), and the formula is not needed in the solution. The fuel-air ratio of 0.015 also corresponds to about 446 % theoretical air for dodecane (theoretical A/F 14.94, [[5.2 Combustion and Flue Gas Analysis]], self-check 4), not exactly 400 %; the given ratio is used, and "400 % theoretical air" is taken as the statement that the products have the properties of air.

[^lucky-5]: Point 5 gives the temperature of the gas entering the turbine as 650 to 1000 °C, which contradicts point 1 (1200 to 1290 °C). The lower range is that of early and small uncooled gas turbines, such as the 816 °C of Worked Example 4; current heavy-duty units operate at about 1300 to 1600 °C. The 1700 K figure is roughly the limit of present turbine inlet temperatures achieved with blade cooling and coatings; the blade metal itself is held to about 1150 to 1250 K.

[^ccgt-closed]: Slide 5 is titled "Closed Cycle Gas Turbine (CCGT)." In power plant practice, and in Section 7 of this pack, CCGT stands for the **combined cycle gas turbine** plant; the closed cycle has no standard abbreviation. Read CCGT as combined cycle unless the context says otherwise. *(Mallare Deck 5, slide 5)*

[^regen-rp]: Slide 29 gives the condition for effective regeneration as "a high pressure ratio and a temperature difference between exhaust and compressed air." The second part is right; the first is reversed. A higher pressure ratio raises the compressor exit temperature and lowers the turbine exhaust temperature, so the temperature difference the regenerator works on shrinks, and at the pressure ratio where $T_2 = T_4$ it vanishes (Section 4.4). Regeneration is effective at **low** pressure ratios, as in Worked Example 4 ($r_p = 6.9$). *(Mallare Deck 5, slide 29)*

[^ps12-basis]: In the Lesson 5.0 handout, problems 1 and 2 are printed with the same statement and no basis. Mallare's deck, which carries the same four problems, separates them: Sample Problem 1 "assume constant specific heats," Sample Problem 2 "consider the variation of specific heat with temperature." That reading is followed here, as Worked Examples 1 and 2. *(Mallare Deck 5, slides 14 and 18; Agulan L5.0 PS, p. 12)*

[^sp3-flow]: The problem does not say whether the unit still delivers 600 kW. The deck keeps the air flow of Sample Problem 2, 1.9476 kg/s, which is the reading taken here: the same machine, with the same air flow, fitted with less efficient components. If the unit had to deliver 600 kW instead, the air flow would have to rise to $600/144.22 = 4.160\ \text{kg/s}$; the efficiency and back work ratio are the same either way. *(Mallare Deck 5, slide 28)*

[^sp4-deck]: Mallare's solution takes $6.9^{0.2857} = 1.7335$; the value is 1.73649. The slip carries through to $T_{2s} = 528.98\ \text{K}$, $T_2 = 571.61\ \text{K}$, $T_{4s} = 628.29\ \text{K}$, $T_4 = 697.42\ \text{K}$ and $T_5 = 647.10\ \text{K}$, and to printed answers of 25.51 %, 28.59 kg/kWh and 0.3198, against 25.46 %, 28.63 kg/kWh and 0.3186 here. The differences are below 0.4 %, so either set points to the same board choice. The deck names the regenerator exit states 5 (air) and 6 (gas), which are $x$ and $y$ here. *(Mallare Deck 5, slides 32 to 35)*

[^surge]: Capote & Mandawe (p. 518) define the surge chamber as "a standpipe connected to the atmosphere and attached to the penstock so that the water will be at atmospheric pressure." Only the free surface in the tank is at atmospheric pressure; the water in the penstock below it is under the full static head. The purpose of the tank is to absorb the pressure surge (water hammer) that follows a sudden closure of the turbine gates, and to supply water on a sudden load increase, as the slides describe (Agulan L6.0, slide 21).

[^pelton-axis]: The slides place the Pelton turbine among horizontal-shaft machines. Small and medium Pelton units with one or two jets are usually horizontal, but large multi-jet Pelton units (four to six jets) are commonly built with a vertical shaft. The classification is the usual one for board purposes, not a rule of design.

[^ns-units]: The specific-speed table of slide 23 (Pelton 5 to 70, Francis 60 to 400, Kaplan 300 to 1100) matches metric specific speeds, $N\sqrt{P}/h^{5/4}$ with $P$ in kW (or metric horsepower) and $h$ in m. The handout's formula $N_s = 0.2623N\sqrt{\text{kW}}/h^{5/4}$ (p. 8; Capote & Mandawe p. 521) returns instead the English value (hp, ft), about 3.8 times smaller. Sample Problem 3 gives a Francis turbine a specific speed of 28, which is a Francis value only in English units (it corresponds to about 107 in metric units), so it is solved with the 0.2623 formula. The handout's legend also reads "Ns = speed, rpm"; $N$ is the speed and $N_s$ the specific speed.

[^francis]: Capote & Mandawe (p. 522) name the developer as "James B. Francis of California." James Bicheno Francis (1815 to 1892), born in England, did his turbine work as chief engineer of the canal system at Lowell, Massachusetts, where he published his tests of the inward-flow turbine in 1855. The slide's "American scientist James Francis" (slide 28) is acceptable for an English-born American engineer.

[^part-load]: Slide 33 lists as an advantage that "variable loads do not affect the efficiency" of a hydroelectric plant. The statement holds for the Kaplan turbine, whose blades are adjusted with the load, and for the Pelton wheel, whose jets are regulated by needle valves; both keep a flat efficiency curve down to about a third of full load. The efficiency of fixed-blade propeller turbines, and to a lesser degree of Francis turbines, falls noticeably at part load. The fair statement is that hydro units follow load changes quickly and, with the right turbine, lose little efficiency doing so.

[^hw-symbol]: The handout writes the gross head as $h_g = h_w - h_z$ (p. 6), with $h_w$ the headwater elevation and $h_z$ the tailwater elevation above the datum, and later uses $h_w$ for the **utilized head** (p. 7, item K; Capote & Mandawe p. 520 also writes $h_w$ for the utilized head). This pack writes $h_{hw}$ and $h_{tw}$ for the elevations, as Capote & Mandawe do on p. 518, and $h_u$ for the utilized head, to keep the two apart.

[^cv-cd]: The handout gives "$C_v = C_d$ = 0.97 to 0.99" (p. 7). The discharge coefficient is the product of the velocity coefficient and the contraction coefficient, $C_d = C_v C_c$; the two are equal only for a well-rounded opening with no contraction of the jet. For a sharp-edged gate opening $C_c$ is about 0.6 to 0.7, and the flow must be computed with $C_d$.

[^vB]: The handout prints the head on a reaction turbine as $h = p/\gamma + z + (v_2^{\,2} - v_1^{\,1})/2g$ (p. 8). The exponent on the second velocity is a misprint for 2, and the velocities must be ordered so that the inlet velocity is added and the exit velocity subtracted: $(V_A^2 - V_B^2)/2g$ with A the casing inlet and B the draft-tube exit, as in Capote & Mandawe (p. 520).

[^wp-def]: Capote & Mandawe (p. 519) define water power as "the power generated from an elevated water supply by the use of hydraulic turbines." The quantity $\gamma Q h$ is the power delivered **to** the turbine by the water under the net head; the power the turbine generates from it is the brake power, $\gamma Q h\,e_t$.

[^et-def]: The handout gives the turbine efficiency as $e_t = EP/BP$ (p. 7, item G). That ratio is the generator efficiency. The turbine efficiency is the brake power over the water power, $e_t = BP/WP$, which is how the handout itself uses it in the next two lines, $BP = \gamma Q h\,e_t$ and $EP = \gamma Q h\,e_t e_g$.

[^em-def]: The handout writes the mechanical efficiency, "considering friction power," as $(BP - FP)/\text{blade power}$ (p. 8). The brake power is already the blade power less the friction power, so subtracting $FP$ again double-counts it. The correct forms are $e_m = BP/\text{blade power} = (\text{blade power} - FP)/\text{blade power}$.

[^l5-p2]: In the Lesson 5.0 handout, problem 2 repeats problem 1 word for word, while problem 3 asks to "reconsider sample problem no. 2 ... with the turbine and compressor each having an isentropic efficiency of 80 %" and asks for the thermal efficiency, back work ratio and net power in kW. That wording is a standard textbook pair (Moran and Shapiro, *Fundamentals of Engineering Thermodynamics*, Examples 9.4 and 9.5), whose first part is the ideal Brayton cycle of Worked Example 5. Mallare's deck, which carries the same sample problems, settles the intended course reading: problem 2 is problem 1 with the variation of specific heat taken into account, and problem 3 adds 80 % machines to it (Worked Examples 2 and 3). The textbook pair is kept as practice at a higher turbine inlet temperature. *(Agulan L5.0 PS, p. 12; Mallare Deck 5, slides 18 and 24)*
