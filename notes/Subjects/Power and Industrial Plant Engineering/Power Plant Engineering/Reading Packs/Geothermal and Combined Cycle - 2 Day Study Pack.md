---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Geothermal and Combined Cycle Power Plants"
subtopic:
  - "Lesson 7.0 Geothermal Power Plant"
  - "Lesson 8.0 Combined Cycle Power Plant"
sources:
  - "Agulan, Lesson 7.0 Geothermal Power Plant (28 slides) and Problem Solving handout (problems 1-5)"
  - "Mallare, 07 Geothermal Power Plant (36 slides, worked solutions to problems 1-5)"
  - "Agulan, Lesson 8.0 Combined Cycle Power Plant (56 slides) and Problem Solving handout (problems 1-3)"
status: unread
board-subject: PIPE
tags:
  - ME414
  - geothermal
  - combined-cycle
  - 2-day
---
# Geothermal and Combined Cycle - 2 Day Study Pack

> [!abstract] The plan
> | Day | Lesson | Sittings | Total |
> |---|---|---|---|
> | **Day 1** | 7.0 Geothermal | 4 sittings: theory, the model, 5 worked problems, timed drill | about 3 h 30 min |
> | **Day 2** | 8.0 Combined Cycle | Warm-up on Day 1, then 4 sittings: theory, the method, 3 worked problems, timed drill | about 3 h 45 min |
>
> - Take a 10 min break between sittings.
> - Worked problems: read **Recognize** and **Plan**, cover the solution, try it, then check.
> - Drills are timed like an ME 414 test: **3 problems, 1 hour**. Answers are folded; open them only after you finish.
> - Full theory with every source note: [[9.11 Geothermal Power Plants]] and [[9.12 Combined Cycle Power Plants]].

**Property basis.** Steam values are IAPWS-IF97 at the rows of the Çengel tables, interpolated linearly. Your printed table may differ in the second decimal; your answers should land within about 0.5 % of the boxed ones.

---

# DAY 1. Geothermal Power Plant (Lesson 7.0)

## Sitting 1. The plant in words (40 min)

### 1.1 What it is (5 min)

- **Geothermal energy:** heat from the Earth's interior.
- Found mostly in regions of **active volcanism**: hot springs, geysers, boiling mud pools, **fumaroles** (vents of volcanic gas and heated groundwater).
- Useful reservoirs: hot water and steam trapped underground at **80 to 350 °C**.
- Water and steam **hotter than 180 °C** run most power plants.

**Energy chain**

| Stage | Energy form |
|---|---|
| Hot water or steam from the well | Heat |
| Steam turbine | Mechanical |
| Generator | Electrical |

### 1.2 Working principle in 5 steps (5 min)

1. Wells 1 to 2 miles deep bring hot water up **under high pressure**.
2. At the surface the **pressure drops**, so part of the water **flashes** to steam.
3. Steam spins the **turbine**, which drives the **generator**.
4. Exhaust steam is condensed; the water is cooled in a **cooling tower**.
5. Cooled water and leftover brine are **pumped back** (reinjected) into the earth.

![[9.11-01-working-principle.png|480]]

### 1.3 The 6 types (15 min)

The type depends on **what comes out of the well**.

| # | Type | Field | Key idea |
|---|---|---|---|
| A | **Dry (superheated) steam** | Vapor-dominated | Steam goes **straight to the turbine** (rock catcher only) |
| B | **Single-flash (separated steam)** | Liquid-dominated | Throttle, then a **separator**: steam to turbine, hot water reinjected |
| C | **Double-flash** | Liquid-dominated | A **flasher** on the separator's hot-water outlet makes more steam; it goes to the turbine's **low-pressure side** (about 15 to 25 % more power) |
| D | **Single-flash with pumped well** | Liquid-dominated | **Down-hole pump** in the production well for better steam recovery (keeps water from flashing and scaling in the well) |
| E | **Binary** | Liquid-dominated, moderate temperature | **Two working fluids**; a **heat exchanger serves as the boiler** of a secondary fluid (e.g. isobutane) |
| F | **Combined flash/binary** | Liquid-dominated | Heat of the separated brine, or of the back-pressure turbine exhaust, goes to a **binary fluid** |

> [!tip] Memory hook
> Dry steam: **no** separator. Flash: **separator**. Double flash: separator **plus flasher**. Binary: **heat exchanger**, the geothermal water never touches the turbine.

![[9.11-03-single-flash-plant.png|480]]

![[9.11-05-binary-plant.png|480]]

### 1.4 Components, pros and cons (10 min)

**5 essential components**

1. Well and separator
2. Heat exchanger (vaporizer)
3. Turbine
4. Condenser
5. Generator

| Advantages | Disadvantages |
|---|---|
| More environmentally friendly than fossil fuels | **Location-specific** (the biggest one) |
| Renewable | Gases released during drilling |
| Always available, unlike wind and solar | Risk of triggering earthquakes |
| Reliable, output easy to predict (base load) | Fluid must be reinjected faster than it is depleted; needs management |
| No fuel needed | |
| Much lower pollution | |

**Philippine plants (slide 21 and Mallare deck)**

| Plant | Location | Capacity in the lesson |
|---|---|---|
| Tiwi | Albay | 330 MW |
| Makiling-Banahaw (Mak-Ban) | Los Baños, Laguna | 330 MW (slide prints "3309", a misprint) |
| Tongonan | Leyte | 112.5 MW |
| Palinpinon | Negros Oriental | 112.5 MW |
| Bacon-Manito (BacMan) | Sorsogon and Albay | 140 MW (Mallare deck only) |

### 1.5 Quick check (5 min)

> [!question]- 1. Which plant type has no separator?
> Dry (superheated) steam plant. The well gives steam directly.

> [!question]- 2. Where does the steam from the flasher of a double-flash plant go?
> To the low-pressure side of the turbine.

> [!question]- 3. In a binary plant, which component acts as the boiler?
> The heat exchanger (vaporizer).

> [!question]- 4. Why use a down-hole pump?
> Better steam recovery; it keeps the water pressurized so it does not flash and scale inside the well.

> [!question]- 5. Largest single disadvantage of geothermal energy?
> It is location-specific.

---

## Sitting 2. The single-flash model (30 min)

### 2.1 State points (5 min)

![[9.11-08-single-flash-schematic-state-points.png|520]]

| State | Where | What it is |
|---|---|---|
| 1 | Production well | Pressurized hot water, flow $\dot m_g$ |
| 2 | After the throttle valve | Wet mixture at flash pressure $P_2$ |
| 3 | Turbine inlet | **Saturated vapor** at $P_2$, flow $\dot m_s$ |
| 4 | Turbine exhaust | Wet mixture at condenser pressure $P_4$ |
| 5 | Condenser exit | Saturated liquid at $P_4$ |
| 6 | Separator water outlet | Saturated liquid at $P_2$, flow $\dot m_b$, to injection well |

### 2.2 The four processes (10 min)

**1 to 2: throttling.** Enthalpy stays the same.

$h_2 = h_1$

$x_2 = (h_2 - h_{f2}) / h_{fg2}$

$\dot m_s = x_2 * \dot m_g$

$\dot m_b = (1 - x_2) * \dot m_g$

**2 to 3: separation at constant pressure.**

$P_3 = P_2$

$h_3 = h_g$ at $P_2$

$s_3 = s_g$ at $P_2$

**3 to 4: turbine expansion.** Ideal is isentropic.

$s_4 = s_3$

$x_4 = (s_3 - s_{f4}) / s_{fg4}$

$h_4 = h_{f4} + x_4 * h_{fg4}$

$W_T = \dot m_s * (h_3 - h_4)$

$W_T' = \dot m_s * (h_3 - h_4) * e_t$

$h_4' = h_3 - e_t * (h_3 - h_4)$

**4 to 5: condenser.**

$Q_R = \dot m_s * (h_4' - h_5)$

$Q_R = \dot m_w * c_{pw} * (t_{w2} - t_{w1})$

$\dot m_w = Q_R / [c_{pw} * (t_{w2} - t_{w1})]$

$\dot V_w = \dot m_w / \rho_w$

### 2.3 Power and efficiency chain (5 min)

$BP = e_m * W_T'$

$EP = e_g * BP$

$e_{th}' = W_T' / (\dot m_g * h_1)$

$e_{overall} = EP / (\dot m_g * h_1)$

> [!warning] Two rules that decide most answers
> 1. **Class method for state 1:** take the well water as saturated liquid at its temperature, $h_1 = h_f$ at $T_1$. The well pressure is not used. This is what the Mallare solutions do.
> 2. **Efficiency uses all the well water**, $\dot m_g * h_1$, not just the steam.

### 2.4 Binary plant (5 min)

Working fluid states: 1 turbine inlet, 2 turbine exit, 3 condenser exit, 4 pump exit.

$Q_{in} = \dot m_{geo} * (h_{w,in} - h_{w,out})$

$\dot m_{wf} = Q_{in} / (h_1 - h_4)$

$W_T = \dot m_{wf} * (h_1 - h_2)$

$W_P = \dot m_{wf} * (h_4 - h_3)$

$W_{net} = W_T - W_P - W_{fan}$

$e_{th} = W_{net} / Q_{in}$

### 2.5 Symbol key (5 min, keep this page open)

| Symbol | Meaning | Unit |
|---|---|---|
| $\dot m_g$ | Mass flow of groundwater (well water) | kg/s |
| $\dot m_s$ | Mass flow of steam to the turbine | kg/s |
| $\dot m_b$ | Mass flow of separated brine to the injection well | kg/s |
| $h_1$ | Enthalpy of the well water | kJ/kg |
| $h_2$ | Enthalpy after the throttle valve | kJ/kg |
| $h_{f2}$, $h_{fg2}$ | Saturated-liquid enthalpy and enthalpy of vaporization at the flash pressure | kJ/kg |
| $x_2$ | Quality after throttling = steam fraction of the well water | – |
| $h_3$, $s_3$ | Turbine-inlet enthalpy and entropy ($h_g$, $s_g$ at flash pressure) | kJ/kg, kJ/kg·K |
| $h_{f4}$, $h_{fg4}$, $s_{f4}$, $s_{fg4}$ | Saturation properties at the condenser pressure | kJ/kg, kJ/kg·K |
| $x_4$ | Quality at the end of isentropic expansion | – |
| $h_4$ | Ideal (isentropic) exhaust enthalpy | kJ/kg |
| $h_4'$ | Actual exhaust enthalpy | kJ/kg |
| $h_5$ | Condensate enthalpy at the condenser exit | kJ/kg |
| $e_t$ | Turbine efficiency | – |
| $e_m$ | Mechanical efficiency (1 minus mechanical loss) | – |
| $e_g$ | Generator efficiency | – |
| $e_{me}$ | Mechanical-electrical efficiency, $e_m * e_g$ | – |
| $W_T$ | Ideal turbine power | kW |
| $W_T'$ | Actual turbine power | kW |
| $BP$ | Brake (shaft) power | kW |
| $EP$ | Electric power (generator output) | kW |
| $Q_R$ | Heat rejected in the condenser | kW |
| $\dot m_w$ | Cooling-water mass flow | kg/s |
| $c_{pw}$ | Specific heat of water, 4.187 | kJ/kg·°C |
| $t_{w1}$, $t_{w2}$ | Cooling-water inlet and outlet temperatures | °C |
| $\dot V_w$ | Cooling-water volume flow | m³/s |
| $\rho_w$ | Density of water, 1000 | kg/m³ |
| $e_{th}'$ | Actual thermal efficiency (turbine output basis) | – |
| $e_{overall}$ | Overall plant efficiency (electric output basis) | – |
| $\dot m_{geo}$ | Geothermal water flow through the binary heat exchanger | kg/s |
| $h_{w,in}$, $h_{w,out}$ | Geothermal water enthalpy in and out of the heat exchanger ($h_f$ at each temperature) | kJ/kg |
| $\dot m_{wf}$ | Mass flow of the secondary working fluid (e.g. isobutane) | kg/s |
| $W_P$ | Pump power | kW |
| $W_{fan}$ | Fan power of an air-cooled condenser | kW |
| $Q_{in}$ | Heat input from the geothermal water | kW |

**Vacuum to absolute:** $P_{abs} = P_{atm} - P_{vac}$; $1\ \text{mmHg} = 101.325/760\ \text{kPa} = 0.13332\ \text{kPa}$.

---

## Sitting 3. The five lesson problems (60 min, about 12 min each)

> [!example] Problem 1. Maximum power and thermal efficiency
> 1,500,000 kg/h of groundwater at 17.5 MPa, 330 °C is throttled to 1.75 MPa; a separator delivers saturated steam at 1.75 MPa to the turbine. Turbine discharge 635 mmHg vacuum; turbine efficiency 75 %; mechanical loss 1.5 % of shaft power; generator efficiency 97 %; atmospheric pressure 762 mmHg abs. Find the maximum power (kW) and the thermal efficiency.

> [!tip] Recognize, then plan
> **Recognize:** full single-flash chain.
> **Plan:** $h_1$ → $x_2$ → $\dot m_s$ → $P_4$ → $h_4$ → $W_T'$ → $BP$ → $EP$ → efficiency.

**Step 1. Well water (class method)**

$h_1 = h_f$ at 330 °C

$h_1 = 1525.74\ \text{kJ/kg}$

**Step 2. Flash at 1.75 MPa** (1750 kPa row: $h_f = 878.32$, $h_{fg} = 1916.96$, $h_g = 2795.28$ kJ/kg, $s_g = 6.3878$ kJ/kg·K)

$x_2 = (h_1 - h_{f2}) / h_{fg2}$

$x_2 = (1525.74 - 878.32) / 1916.96$

$x_2 = 647.42 / 1916.96$

$x_2 = 0.3377$

**Step 3. Mass flows**

$\dot m_g = 1{,}500{,}000 / 3600$

$\dot m_g = 416.667\ \text{kg/s}$

$\dot m_s = x_2 * \dot m_g$

$\dot m_s = 0.3377 * 416.667$

$\dot m_s = 140.71\ \text{kg/s}$

**Step 4. Condenser pressure**

$P_4 = P_{atm} - P_{vac}$

$P_4 = 762 - 635 = 127\ \text{mmHg abs}$

$P_4 = 127 * (101.325 / 760)$

$P_4 = 16.932\ \text{kPa}$

**Step 5. Interpolate at 16.932 kPa**

| P (kPa) | $h_f$ | $h_{fg}$ | $s_f$ | $s_{fg}$ |
|---|---|---|---|---|
| 15 | 225.94 | 2372.37 | 0.7548 | 7.2523 |
| **16.932** | **235.78** | **2366.64** | **0.7846** | **7.1839** |
| 20 | 251.40 | 2357.55 | 0.8320 | 7.0753 |

$f = (16.932 - 15) / (20 - 15)$

$f = 0.3864$

$h_{f4} = 225.94 + 0.3864 * (251.40 - 225.94) = 235.78$

$h_{fg4} = 2372.37 + 0.3864 * (2357.55 - 2372.37) = 2366.64$

$s_{f4} = 0.7548 + 0.3864 * (0.8320 - 0.7548) = 0.7846$

$s_{fg4} = 7.2523 + 0.3864 * (7.0753 - 7.2523) = 7.1839$

**Step 6. Isentropic exhaust**

$x_4 = (s_3 - s_{f4}) / s_{fg4}$

$x_4 = (6.3878 - 0.7846) / 7.1839$

$x_4 = 5.6032 / 7.1839$

$x_4 = 0.7800$

$h_4 = h_{f4} + x_4 * h_{fg4}$

$h_4 = 235.78 + 0.7800 * 2366.64$

$h_4 = 2081.76\ \text{kJ/kg}$

**Step 7. Turbine power**

$h_3 - h_4 = 2795.28 - 2081.76 = 713.52\ \text{kJ/kg}$

$W_T' = \dot m_s * (h_3 - h_4) * e_t$

$W_T' = 140.71 * 713.52 * 0.75$

$W_T' = 75{,}299.5\ \text{kW}$

**Step 8. Brake and electric power**

$e_m = 1 - 0.015 = 0.985$

$BP = e_m * W_T'$

$BP = 0.985 * 75{,}299.5$

$BP = 74{,}170.0\ \text{kW}$

$EP = e_g * BP$

$EP = 0.97 * 74{,}170.0$

$\boxed{EP = 71{,}944.9\ \text{kW} \approx 71.9\ \text{MW}}$

**Step 9. Efficiency**

$\dot m_g * h_1 = 416.667 * 1525.74 = 635{,}725.5\ \text{kW}$

$e_{th}' = W_T' / (\dot m_g * h_1)$

$e_{th}' = 75{,}299.5 / 635{,}725.5$

$\boxed{e_{th}' = 11.84\ \%}$

$e_{overall} = EP / (\dot m_g * h_1)$

$e_{overall} = 71{,}944.9 / 635{,}725.5$

$\boxed{e_{overall} = 11.32\ \%}$

> [!note] Check against the class deck
> Mallare deck: $EP = 71{,}924$ kW, $e_{th}' = 11.84\ \%$, net 11.31 %. Same method, slightly different table values.
> Using the compressed-liquid table for $h_1$ (1515.74 kJ/kg) instead gives $EP = 70{,}848$ kW. Use the class method unless told otherwise.

---

> [!example] Problem 2. Number of wells
> Output 16,000 kW; mechanical-electrical efficiency 80 %. Groundwater at 17.0 MPa, 280 °C enters a flash chamber at 1.4 MPa; saturated vapor at 1.4 MPa enters the turbine and exhausts at 0.1 MPa. One well gives 195,000 kg/h. How many wells?

> [!tip] Recognize, then plan
> **Recognize:** no turbine efficiency, so the expansion is ideal; the 80 % covers turbine-to-terminals.
> **Plan:** $EP$ → $W_T$ → $h_4$ → $\dot m_s$ → $\dot m_g$ → wells.

**Step 1. Turbine power**

$W_T = EP / e_{me}$

$W_T = 16{,}000 / 0.80$

$W_T = 20{,}000\ \text{kW}$

**Step 2. Flash quality** ($h_1 = h_f$ at 280 °C $= 1236.67$; 1400 kPa row: $h_f = 830.13$, $h_{fg} = 1958.76$, $h_g = 2788.89$, $s_g = 6.4675$)

$x_2 = (h_1 - h_{f2}) / h_{fg2}$

$x_2 = (1236.67 - 830.13) / 1958.76$

$x_2 = 406.54 / 1958.76$

$x_2 = 0.2075$

**Step 3. Exhaust at 100 kPa** (row: $h_f = 417.44$, $h_{fg} = 2257.51$, $s_f = 1.3026$, $s_{fg} = 6.0562$)

$x_4 = (6.4675 - 1.3026) / 6.0562$

$x_4 = 0.8528$

$h_4 = 417.44 + 0.8528 * 2257.51$

$h_4 = 2342.64\ \text{kJ/kg}$

**Step 4. Steam flow**

$\dot m_s = W_T / (h_3 - h_4)$

$\dot m_s = 20{,}000 / (2788.89 - 2342.64)$

$\dot m_s = 20{,}000 / 446.25$

$\dot m_s = 44.82\ \text{kg/s}$

**Step 5. Well water and wells**

$\dot m_g = \dot m_s / x_2$

$\dot m_g = 44.82 / 0.2075$

$\dot m_g = 216.00\ \text{kg/s}$

$\dot m_{well} = 195{,}000 / 3600 = 54.167\ \text{kg/s}$

$n = \dot m_g / \dot m_{well}$

$n = 216.00 / 54.167$

$n = 3.99$

$\boxed{n = 4\ \text{wells}}$

> [!note] Check against the class deck
> Mallare: $n = 3.98$, 4 wells. With the compressed-liquid table the result is 4.03, which would need 5; the class method gives 4.

---

> [!example] Problem 3. Well-water flow for 50 MW
> Well water at 204 °C; separator at 1.04 MPa; direct-contact condenser at 0.034 MPa; turbine "polytropic" efficiency 0.75; cycle output 50 MW. Find the well-water flow (kg/s).

> [!tip] Recognize, then plan
> **Recognize:** three interpolations (204 °C, 1.04 MPa, 0.034 MPa). Treat 0.75 as the turbine efficiency.
> **Plan:** $h_1$ → $x_2$ → $h_4$ → actual work per kg → $\dot m_s$ → $\dot m_g$.

**Step 1. $h_1$ at 204 °C**

| T (°C) | $h_f$ |
|---|---|
| 200 | 852.39 |
| **204** | **870.47** |
| 205 | 874.99 |

$f = (204 - 200) / (205 - 200) = 0.8$

$h_1 = 852.39 + 0.8 * (874.99 - 852.39)$

$h_1 = 870.47\ \text{kJ/kg}$

**Step 2. Properties at 1.04 MPa**

| P (kPa) | $h_f$ | $h_{fg}$ | $h_g$ | $s_g$ |
|---|---|---|---|---|
| 1000 | 762.68 | 2014.44 | 2777.12 | 6.5850 |
| **1040** | **770.09** | **2008.45** | **2778.54** | **6.5718** |
| 1100 | 781.20 | 1999.47 | 2780.67 | 6.5520 |

$f = (1040 - 1000) / (1100 - 1000) = 0.4$

$x_2 = (870.47 - 770.09) / 2008.45$

$x_2 = 100.38 / 2008.45$

$x_2 = 0.04998$

**Step 3. Properties at 0.034 MPa**

| P (kPa) | $h_f$ | $h_{fg}$ | $s_f$ | $s_{fg}$ |
|---|---|---|---|---|
| 30 | 289.23 | 2335.32 | 0.9439 | 6.8235 |
| **34** | **300.57** | **2328.58** | **0.9767** | **6.7513** |
| 40 | 317.57 | 2318.48 | 1.0259 | 6.6431 |

$f = (34 - 30) / (40 - 30) = 0.4$

$x_4 = (6.5718 - 0.9767) / 6.7513$

$x_4 = 0.8287$

$h_4 = 300.57 + 0.8287 * 2328.58$

$h_4 = 2230.26\ \text{kJ/kg}$

**Step 4. Actual work per kg**

$h_3 - h_4 = 2778.54 - 2230.26 = 548.28\ \text{kJ/kg}$

$w_T' = e_t * (h_3 - h_4)$

$w_T' = 0.75 * 548.28$

$w_T' = 411.21\ \text{kJ/kg}$

**Step 5. Flows**

$\dot m_s = W_T' / w_T'$

$\dot m_s = 50{,}000 / 411.21$

$\dot m_s = 121.59\ \text{kg/s}$

$\dot m_g = \dot m_s / x_2$

$\dot m_g = 121.59 / 0.04998$

$\boxed{\dot m_g \approx 2433\ \text{kg/s}}$

> [!note] Check against the class deck
> Mallare: 2441 kg/s (its table gives $x_2 = 0.04993$). Small $x_2$ magnifies table differences; anything from 2430 to 2445 is the same answer.

---

> [!example] Problem 4. Cooling-water volume flow
> Turbine power 2 MW; turbine-inlet enthalpy 2500 kJ/kg; steam 2.5 kg/s; condenser-outlet enthalpy 300 kJ/kg; cooling-water rise 10 °C. Find the cooling-water volume flow.

> [!tip] Recognize, then plan
> **Recognize:** no tables needed.
> **Plan:** turbine balance → $h_4$ → $Q_R$ → $\dot m_w$ → $\dot V_w$.

**Step 1. Exhaust enthalpy**

$W_T = \dot m_s * (h_3 - h_4)$

$2000 = 2.5 * (2500 - h_4)$

$h_4 = 2500 - 800$

$h_4 = 1700\ \text{kJ/kg}$

**Step 2. Heat rejected**

$Q_R = \dot m_s * (h_4 - h_5)$

$Q_R = 2.5 * (1700 - 300)$

$Q_R = 3500\ \text{kW}$

**Step 3. Cooling water**

$\dot m_w = Q_R / (c_{pw} * \Delta t_w)$

$\dot m_w = 3500 / (4.187 * 10)$

$\dot m_w = 83.59\ \text{kg/s}$

$\dot V_w = \dot m_w / \rho_w$

$\dot V_w = 83.59 / 1000$

$\boxed{\dot V_w = 0.0836\ \text{m}^3/\text{s} = 83.6\ \text{L/s}}$

---

> [!example] Problem 5. Binary plant with isobutane
> Geothermal water at 150 °C, 150 kg/s, leaves the heat exchanger at 90 °C. Isobutane: turbine inlet 3.25 MPa, 145 °C; exit 80 °C, 400 kPa; air-cooled condenser; pump efficiency 90 %. Given $h_1 = 755.05$, $h_2 = 691.01$, $h_3 = 270.83$, $h_4 = 276.65$ kJ/kg. Find (a) isobutane flow, (b) net power if fans take 15 % of turbine output, (c) thermal efficiency.

> [!tip] Recognize, then plan
> **Recognize:** the given $h_4$ already includes the pump efficiency. Water enthalpies are $h_f$ at each temperature.
> **Plan:** heat from water → $\dot m_{iso}$ → turbine, pump, fans → $W_{net}$ → $e_{th}$.

**Step 1. Heat from the geothermal water** ($h_f$ at 150 °C $= 632.25$; at 90 °C $= 376.97$)

$Q_{in} = \dot m_{geo} * (h_{w,in} - h_{w,out})$

$Q_{in} = 150 * (632.25 - 376.97)$

$Q_{in} = 150 * 255.28$

$Q_{in} = 38{,}292.0\ \text{kW}$

**(a) Isobutane flow**

$\dot m_{iso} = Q_{in} / (h_1 - h_4)$

$\dot m_{iso} = 38{,}292.0 / (755.05 - 276.65)$

$\dot m_{iso} = 38{,}292.0 / 478.40$

$\boxed{\dot m_{iso} = 80.04\ \text{kg/s}}$

**(b) Net power**

$W_T = \dot m_{iso} * (h_1 - h_2)$

$W_T = 80.04 * (755.05 - 691.01)$

$W_T = 80.04 * 64.04 = 5125.8\ \text{kW}$

$W_P = \dot m_{iso} * (h_4 - h_3)$

$W_P = 80.04 * (276.65 - 270.83)$

$W_P = 80.04 * 5.82 = 465.8\ \text{kW}$

$W_{fan} = 0.15 * W_T$

$W_{fan} = 0.15 * 5125.8 = 768.9\ \text{kW}$

$W_{net} = W_T - W_P - W_{fan}$

$W_{net} = 5125.8 - 465.8 - 768.9$

$\boxed{W_{net} = 3891.1\ \text{kW}}$

**(c) Thermal efficiency**

$e_{th} = W_{net} / Q_{in}$

$e_{th} = 3891.1 / 38{,}292.0$

$\boxed{e_{th} = 10.16\ \%}$

> [!note] Check against the class deck
> Mallare: 80.00 kg/s, 3889.1 kW, 10.16 %.

---

## Sitting 4. Day 1 timed drill (60 min)

> [!abstract] Rules
> 3 problems, 60 min, tables and calculator only. Class method for well water ($h_1 = h_f$ at $T_1$). Open the answers only after the hour.

> [!example] Drill 1-A (20 min)
> A single-flash plant receives 150 kg/s of saturated water at 250 °C, flashed to 600 kPa. Saturated steam enters the turbine; exhaust at 10 kPa. Turbine efficiency 80 %, mechanical efficiency 98 %, generator efficiency 96 %. The surface condenser delivers saturated liquid at 10 kPa; cooling water rises 10 °C. Find (a) the steam flow and the brine flow, (b) the electric power, (c) the cooling-water flow in kg/s, (d) the overall plant efficiency.

> [!success]- Answer 1-A
> Rows: 250 °C $h_f = 1085.69$. 600 kPa: $h_f = 670.50$, $h_{fg} = 2085.64$, $h_g = 2756.14$, $s_g = 6.7592$. 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$.
>
> $x_2 = (1085.69 - 670.50) / 2085.64 = 415.19 / 2085.64 = 0.1991$
>
> $\dot m_s = 0.1991 * 150 = 29.87\ \text{kg/s}$
>
> $\dot m_b = 150 - 29.87 = 120.13\ \text{kg/s}$
>
> $x_4 = (6.7592 - 0.6492) / 7.4997 = 0.8147$
>
> $h_4 = 191.81 + 0.8147 * 2392.07 = 2140.63\ \text{kJ/kg}$
>
> $w_T' = 0.80 * (2756.14 - 2140.63) = 0.80 * 615.51 = 492.41\ \text{kJ/kg}$
>
> $h_4' = 2756.14 - 492.41 = 2263.73\ \text{kJ/kg}$
>
> $W_T' = 29.87 * 492.41 = 14{,}708.3\ \text{kW}$
>
> $BP = 0.98 * 14{,}708.3 = 14{,}414.1\ \text{kW}$
>
> $EP = 0.96 * 14{,}414.1 = 13{,}837.5\ \text{kW}$
>
> $Q_R = 29.87 * (2263.73 - 191.81) = 61{,}888.3\ \text{kW}$
>
> $\dot m_w = 61{,}888.3 / (4.187 * 10) = 1478.1\ \text{kg/s}$
>
> $e_{overall} = 13{,}837.5 / (150 * 1085.69) = 13{,}837.5 / 162{,}853.5 = 8.50\ \%$
>
> **Answers:** (a) 29.87 kg/s steam, 120.13 kg/s brine; (b) 13.84 MW; (c) 1478 kg/s; (d) 8.50 %.
>
> Trap: the condenser takes the **actual** exhaust $h_4'$, not the isentropic $h_4$.

> [!example] Drill 1-B (20 min)
> A 25 MW (electric) geothermal plant uses saturated well water at 230 °C flashed to 500 kPa. Saturated steam enters the turbine (efficiency 78 %) and exhausts at 15 kPa. Mechanical-electrical efficiency is 94 %. Each well delivers 250,000 kg/h. How many wells are needed?

> [!success]- Answer 1-B
> Rows: 230 °C $h_f = 990.21$. 500 kPa: $h_f = 640.19$, $h_{fg} = 2107.92$, $h_g = 2748.11$, $s_g = 6.8206$. 15 kPa: $h_f = 225.94$, $h_{fg} = 2372.37$, $s_f = 0.7548$, $s_{fg} = 7.2523$.
>
> $x_2 = (990.21 - 640.19) / 2107.92 = 0.1660$
>
> $x_4 = (6.8206 - 0.7548) / 7.2523 = 0.8364$
>
> $h_4 = 225.94 + 0.8364 * 2372.37 = 2210.19\ \text{kJ/kg}$
>
> $w_T' = 0.78 * (2748.11 - 2210.19) = 0.78 * 537.92 = 419.58\ \text{kJ/kg}$
>
> $W_T' = 25{,}000 / 0.94 = 26{,}595.7\ \text{kW}$
>
> $\dot m_s = 26{,}595.7 / 419.58 = 63.39\ \text{kg/s}$
>
> $\dot m_g = 63.39 / 0.1660 = 381.9\ \text{kg/s}$
>
> $\dot m_{well} = 250{,}000 / 3600 = 69.44\ \text{kg/s}$
>
> $n = 381.9 / 69.44 = 5.50$
>
> **Answer:** 6 wells (always round up; 5 wells give only 91 % of the required flow).

> [!example] Drill 1-C (20 min)
> A binary plant uses geothermal water at 160 °C, 120 kg/s, leaving the heat exchanger at 95 °C. Isobutane: turbine inlet 3.0 MPa, 140 °C; condenser at 0.45 MPa (air-cooled); fans take 12 % of the turbine output. Isobutane enthalpies: turbine inlet $h_1 = 749.17$, turbine exit (actual) $h_2 = 679.11$, condenser exit $h_3 = 280.72$, pump exit (actual) $h_4 = 286.26$ kJ/kg. Find (a) the isobutane flow, (b) the net power, (c) the thermal efficiency of the binary cycle.

> [!success]- Answer 1-C
> $h_f$ at 160 °C $= 675.57$; at 95 °C $= 398.02$ kJ/kg.
>
> $Q_{in} = 120 * (675.57 - 398.02) = 120 * 277.55 = 33{,}306.0\ \text{kW}$
>
> $\dot m_{iso} = 33{,}306.0 / (749.17 - 286.26) = 33{,}306.0 / 462.91 = 71.95\ \text{kg/s}$
>
> $W_T = 71.95 * (749.17 - 679.11) = 71.95 * 70.06 = 5040.8\ \text{kW}$
>
> $W_P = 71.95 * (286.26 - 280.72) = 71.95 * 5.54 = 398.6\ \text{kW}$
>
> $W_{fan} = 0.12 * 5040.8 = 604.9\ \text{kW}$
>
> $W_{net} = 5040.8 - 398.6 - 604.9 = 4037.3\ \text{kW}$
>
> $e_{th} = 4037.3 / 33{,}306.0 = 12.12\ \%$
>
> **Answers:** (a) 71.95 kg/s; (b) 4.04 MW; (c) 12.1 %.

## Day 1 traps (read once, 5 min)

1. Throttling keeps **$h$** constant, not $s$.
2. $x_2$ is the steam fraction of the **well water**, so $\dot m_s = x_2 * \dot m_g$.
3. Turbine inlet is **saturated vapor at the separator pressure**, not the well pressure.
4. Convert **vacuum to absolute** before using the tables.
5. Mechanical loss as % of shaft power: $e_m = 1 - \text{loss}$.
6. "Mechanical-electrical efficiency" is $e_m * e_g$; divide $EP$ by it to get turbine power.
7. **Round wells up.**
8. Condenser heat uses the **actual** exhaust enthalpy $h_4'$ when a turbine efficiency is given.
9. Efficiency is over **all** the well water, $\dot m_g * h_1$.
10. Binary: the pump-exit enthalpy given in the problem already includes the pump efficiency.

---

# DAY 2. Combined Cycle Power Plant (Lesson 8.0)

## Warm-up. Day 1 recall (10 min, no notes)

> [!question]- 1. Write the four lines that take you from $h_1$ to $\dot m_s$.
> $h_2 = h_1$
>
> $x_2 = (h_2 - h_{f2}) / h_{fg2}$
>
> $\dot m_s = x_2 * \dot m_g$
>
> $\dot m_b = (1 - x_2) * \dot m_g$

> [!question]- 2. Name the six geothermal plant types.
> Dry steam; single-flash; double-flash; single-flash with pumped well; binary; combined flash/binary.

> [!question]- 3. Plant gives $EP$, and $e_m * e_g$. How do you get the turbine power?
> $W_T' = EP / (e_m * e_g)$

---

## Sitting 1. Combined cycles in words (45 min)

### 1.1 The idea (5 min)

- **Combined cycle:** heat engines working in tandem off the same heat source; **the exhaust of one engine is the heat source of the next**.
- Goal: use the heat at every temperature level it becomes available, and reject as little as possible.
- **Why:** steam temperature is limited to about 600 °C, but the furnace is about 1300 °C. A high-temperature **topping** unit uses that gap first.

| Term | Meaning | Usual example |
|---|---|---|
| **Topping cycle** | Receives heat at the highest temperature; its rejected heat feeds the next cycle | Gas turbine (Brayton), mercury, MHD |
| **Bottoming cycle** | Takes the topping cycle's rejected heat; rejects to surroundings | Steam (Rankine) |

### 1.2 The 6 types (15 min)

| # | Type | Topping unit, one line | Number to remember |
|---|---|---|---|
| 1 | **Thermionic-steam** | Heated **emitter** releases electrons across a **vacuum gap** to a cooled **collector**; current returns through the load. Heat to electricity directly | MHD exhaust about 1900 °C can heat it; tungsten or rhenium emitters |
| 2 | **Thermoelectric-steam** | **P and N semiconductor** thermocouple; hot and cold junctions give a voltage (**Seebeck effect**) | Can sit in nuclear fuel elements, or use GT and diesel waste heat |
| 3 | **MHD-steam** | Ionized gas through a magnetic field; open or closed cycle | Gas enters about 3000 °C; MHD exhaust about 2000 °C raises steam |
| 4 | **Nuclear-steam** | **Helium** gas turbine heated by a **high-temperature gas-cooled reactor (HTGR)**; helium exhaust heats feedwater | Topping: helium GT; bottoming: Rankine; both closed |
| 5 | **Gas turbine-steam turbine (GT-ST)** | GT exhaust raises steam in a **heat recovery boiler (HRSG)**; **two generators** | About **45 %** in the lesson |
| 6 | **MHD-gas turbine** | Heat rejected by the MHD plant heats the GT air | About **70 to 72 %** in the lesson |

![[9.12-04-gas-turbine-steam-turbine-plant.png|520]]

### 1.3 Cogeneration and coal-based plants (10 min)

**Cogeneration plant:** produces **both electricity and useful heat**.

| Share of fuel energy | Value |
|---|---|
| Electricity | 33 % |
| Useful heat | 53 % |
| Waste | 14 % |

- Steam is raised in the **HRSG**.
- Used for **process heating, absorption cooling, space heating**.

**Coal can't fire a gas turbine directly (ash).** Two routes:

| Plant | How |
|---|---|
| **PFBC** (pressurized fluidized-bed combustor) | GT compressor supplies **high-pressure air** to a fluidized-bed boiler; gas is **cleaned in cyclones**, then drives the GT; steam from **tube bundles in the bed** drives the ST |
| **IGCC** (integrated gasification combined cycle) | Fuel (coal, petroleum, biomass) is **gasified into syngas**; syngas cleaned of sulfur, mercury, particulates (CO₂ can be captured); fires the GT; exhaust raises more steam for the ST |

### 1.4 Binary vapor cycle, topping and bottoming cogeneration (5 min)

- **Binary vapor cycle:** two working fluids. **Mercury** expands in the mercury turbine, then condenses in a heat exchanger that **boils the water** of the steam cycle. Steam is superheated by flue gas.
- Two weak cycles in series can give a high combined efficiency.

| Cogeneration type | Order | Note |
|---|---|---|
| **Topping** | Electricity first, then rejected heat to process | **Most used**, since process steam is needed at low temperature |
| **Bottoming** | Process heat first, then rejected heat makes power | Heat energy is produced first |

### 1.5 Advantages, comparisons, selection (8 min)

**8 advantages of combined cycles:** low environmental effect; small water need; low investment cost; higher efficiency than open-cycle GT; less smoke than steam plants; simple operation; great operating flexibility; high power-to-fuel ratio.

**Comparison tables (lesson answers).** Know these as the lesson states them; three items are disputed in [[9.12 Combined Cycle Power Plants#8. Comparison and selection of power plants|9.12, Section 8]].

| Steam plant | Hydro plant |
|---|---|
| Lower initial cost | Higher initial cost |
| Near load center, lower transmission loss | Far from load, higher transmission loss |
| Shorter construction, shorter life | Long construction, longer life |
| Higher generation cost, more pollution | Lower generation cost, no air pollution |
| Not for peak load | **Suits peak load** |

| Steam plant | Nuclear plant |
|---|---|
| Needs coal and water nearby | No such constraint |
| Large fuel storage and space | Little fuel storage, less space |
| Lower maintenance, higher operating cost | Higher maintenance, lower operating cost |
| No radioactive waste | Radioactive waste |
| Efficiency 20 to 30 % (lesson) | 30 to 32 % (lesson) |

| Diesel plant | Gas turbine plant |
|---|---|
| Efficiency 25 to 35 % | 20 to 42 % |
| Needs a particular fuel | Fuels of different quality |
| No special metals, lower cost | Special metals, higher cost |
| Limited capacity, no continuous overload | Larger capacity, can take overload |
| Higher lubrication cost, shorter life | Lower lubrication cost, longer life |

**Selection of a power plant (15 factors):** load; fuel and water; fuel storage; transport; land; environment; efficiency; capacity; distance from load center; plant life; time available for production; fuel cost; nature of losses; labor; noise and vibration.

### 1.6 Quick check (2 min)

> [!question]- 1. In a GT-ST plant, which is the topping cycle, and how many generators are there?
> Brayton (gas turbine) is topping; Rankine is bottoming; two generators.

> [!question]- 2. Cogeneration split in the lesson?
> 33 % electricity, 53 % heat, 14 % waste.

> [!question]- 3. PFBC or IGCC: which one gasifies the coal?
> IGCC.

> [!question]- 4. The Seebeck effect belongs to which combined plant?
> Thermoelectric-steam.

---

## Sitting 2. The method (25 min)

### 2.1 One idea solves every problem (5 min)

1. Work **each cycle per kg of its own fluid**.
2. **Link the cycles at the heat exchanger:** heat given by one fluid = heat taken by the other. This gives the **ratio of the mass flows**.
3. **Scale** with whatever is given (net power, a mass flow, a heat input).
4. **Combined efficiency** = total net power / heat supplied **from outside only**.

### 2.2 Formula card (10 min)

**Gas (Brayton) cycle, air table**

$P_{r2} = r_p * P_{r1}$

$h_2 = h_1 + (h_{2s} - h_1) / e_C$

$P_{r4} = P_{r3} / r_p$

$h_4 = h_3 - e_T * (h_3 - h_{4s})$

$w_C = h_2 - h_1$

$w_T = h_3 - h_4$

$w_{net,gas} = w_T - w_C$

**Gas cycle, cold-air standard** (only if the problem gives $c_p$ and $k$)

$T_{2s} = T_1 * r_p^{(k-1)/k}$

$T_{4s} = T_3 / r_p^{(k-1)/k}$

$w = c_p * \Delta T$

**Steam (Rankine) cycle**

$x_{Bs} = (s_A - s_f) / s_{fg}$

$h_{Bs} = h_f + x_{Bs} * h_{fg}$

$w_{ST} = e_{ST} * (h_A - h_{Bs})$

$w_P = v_f * (P_D - P_C) / e_P$

$h_D = h_C + w_P$

$w_{net,steam} = w_{ST} - w_P$

**Link (HRSG)**

$\dot m_a * (h_4 - h_5) = \dot m_s * (h_A - h_D)$

$\dot m_s / \dot m_a = (h_4 - h_5) / (h_A - h_D)$

**Totals**

$W_{net} = \dot m_a * w_{net,gas} + \dot m_s * w_{net,steam}$

$Q_{in} = \dot m_a * (h_3 - h_2)$

$e_{cc} = W_{net} / Q_{in}$

**Mercury-steam binary cycle** (per kg of steam)

$m = h_{fg,steam} / (h_b - h_c)$

**Two cycles in series** (all rejected heat passed on)

$e_{cc} = e_1 + e_2 - e_1 * e_2$

**Cogeneration**

$\varepsilon_u = (W_{net} + Q_p) / Q_{in}$

### 2.3 Symbol key (10 min)

| Symbol | Meaning | Unit |
|---|---|---|
| 1, 2, 3, 4, 5 | Air states: compressor inlet, compressor exit, gas-turbine inlet, gas-turbine exit, air leaving the HRSG | – |
| 2s, 4s | Ideal (isentropic) compressor and gas-turbine exit states | – |
| A, B, C, D | Steam states: steam-turbine inlet, steam-turbine exit, pump inlet (condenser exit), pump exit | – |
| Bs | Ideal (isentropic) steam-turbine exit state | – |
| $h$ | Specific enthalpy | kJ/kg |
| $s$ | Specific entropy | kJ/kg·K |
| $T$ | Absolute temperature | K |
| $P_r$ | Relative pressure of air (air table, Table A-17) | – |
| $r_p$ | Compressor pressure ratio, $P_2 / P_1$ | – |
| $e_C$ | Compressor isentropic efficiency | – |
| $e_T$ | Gas-turbine isentropic efficiency | – |
| $e_{ST}$ | Steam-turbine isentropic efficiency | – |
| $e_P$ | Pump isentropic efficiency | – |
| $c_p$ | Specific heat of air at constant pressure | kJ/kg·K |
| $k$ | Specific heat ratio of air | – |
| $w_C$, $w_T$ | Compressor work input, gas-turbine work output, per kg of air | kJ/kg |
| $w_{ST}$, $w_P$ | Steam-turbine work output, pump work input, per kg of steam | kJ/kg |
| $v_f$ | Specific volume of saturated liquid at pump inlet | m³/kg |
| $P_C$, $P_D$ | Pump inlet and outlet pressures | kPa |
| $\dot m_a$ | Air mass flow | kg/s |
| $\dot m_s$ | Steam mass flow | kg/s |
| $W_{net}$ | Total net power of the plant | kW |
| $Q_{in}$ | Heat supplied from outside (combustor, furnace, steam generator) | kW |
| $e_{cc}$ | Combined-cycle efficiency | – |
| $e_1$, $e_2$ | Efficiencies of the topping and bottoming cycles | – |
| a, b, c, d | Mercury states: turbine inlet, turbine exit, condenser exit, pump exit | – |
| $m$ | kg of mercury circulated per kg of water | kg/kg |
| $h_{fg,steam}$ | Enthalpy of vaporization of water at the steam boiler pressure | kJ/kg |
| $Q_p$ | Heat delivered to the industrial process | kW |
| $\varepsilon_u$ | Utilization factor of a cogeneration plant | – |

> [!tip] Self-test in 1 minute
> GT at 35 %, steam cycle at 33 %, all exhaust heat used:
>
> $e_{cc} = 0.35 + 0.33 - 0.35 * 0.33 = 0.5655$, so 56.6 %.

---

## Sitting 3. The three lesson problems (75 min, 25 min each)

> [!example] Problem 1. GT-ST combined cycle
> Net output 45 MW. Air enters the compressor at 100 kPa, 300 K, compressed to 1200 kPa, $e_C = 84\ \%$. Gas-turbine inlet 1200 kPa, 1400 K; $e_T = 88\ \%$; expands to 100 kPa; leaves the heat exchanger at 400 K. Steam enters the turbine at 8 MPa, 400 °C; condenser 8 kPa; saturated liquid enters the pump. $e_{ST} = 90\ \%$, $e_P = 80\ \%$. Find the air and steam flows (kg/s) and the net power of the gas turbine and the steam turbine (MW).

> [!tip] Recognize, then plan
> **Recognize:** net power given, two unknown flows. Need the HRSG ratio.
> **Plan:** gas cycle per kg air → steam cycle per kg steam → ratio $\dot m_s / \dot m_a$ → solve $\dot m_a$ from 45 MW.

**Step 1. State 1** (air table, 300 K): $h_1 = 300.19$ kJ/kg, $P_{r1} = 1.3860$

**Step 2. State 2s**

$P_{r2} = r_p * P_{r1}$

$P_{r2} = 12 * 1.3860 = 16.632$

| T (K) | h (kJ/kg) | $P_r$ |
|---|---|---|
| 600 | 607.02 | 16.28 |
| **603.5** | **610.65** | **16.632** |
| 610 | 617.53 | 17.30 |

$f = (16.632 - 16.28) / (17.30 - 16.28) = 0.3451$

$h_{2s} = 607.02 + 0.3451 * (617.53 - 607.02)$

$h_{2s} = 610.65\ \text{kJ/kg}$

**Step 3. Compressor**

$w_C = (h_{2s} - h_1) / e_C$

$w_C = (610.65 - 300.19) / 0.84$

$w_C = 369.60\ \text{kJ/kg}$

$h_2 = 300.19 + 369.60 = 669.79\ \text{kJ/kg}$

**Step 4. State 3** (1400 K): $h_3 = 1515.42$ kJ/kg, $P_{r3} = 450.5$

**Step 5. State 4s**

$P_{r4} = P_{r3} / r_p$

$P_{r4} = 450.5 / 12 = 37.542$

| T (K) | h (kJ/kg) | $P_r$ |
|---|---|---|
| 750 | 767.29 | 37.35 |
| **751.0** | **768.38** | **37.542** |
| 760 | 778.18 | 39.27 |

$f = (37.542 - 37.35) / (39.27 - 37.35) = 0.1000$

$h_{4s} = 767.29 + 0.1000 * (778.18 - 767.29)$

$h_{4s} = 768.38\ \text{kJ/kg}$

**Step 6. Gas turbine**

$w_T = e_T * (h_3 - h_{4s})$

$w_T = 0.88 * (1515.42 - 768.38)$

$w_T = 657.40\ \text{kJ/kg}$

$h_4 = 1515.42 - 657.40 = 858.02\ \text{kJ/kg}$

$w_{net,gas} = 657.40 - 369.60 = 287.80\ \text{kJ/kg air}$

**Step 7. State 5** (400 K): $h_5 = 400.98$ kJ/kg

**Step 8. Steam state A** (8 MPa, 400 °C): $h_A = 3139.31$ kJ/kg, $s_A = 6.3657$ kJ/kg·K

**Step 9. Steam state Bs at 8 kPa** (no 8 kPa row; interpolate)

| P (kPa) | $h_f$ | $h_{fg}$ | $s_f$ | $s_{fg}$ |
|---|---|---|---|---|
| 7.5 | 168.76 | 2405.30 | 0.5763 | 7.6739 |
| **8** | **173.37** | **2402.65** | **0.5909** | **7.6391** |
| 10 | 191.81 | 2392.07 | 0.6492 | 7.4997 |

$f = (8 - 7.5) / (10 - 7.5) = 0.2$

$x_{Bs} = (6.3657 - 0.5909) / 7.6391$

$x_{Bs} = 0.75595$

$h_{Bs} = 173.37 + 0.75595 * 2402.65$

$h_{Bs} = 1989.66\ \text{kJ/kg}$

**Step 10. Steam turbine and pump**

$w_{ST} = 0.90 * (3139.31 - 1989.66)$

$w_{ST} = 0.90 * 1149.65 = 1034.69\ \text{kJ/kg}$

$w_P = v_f * (P_D - P_C) / e_P$

$w_P = 0.001008 * (8000 - 8) / 0.80$

$w_P = 10.07\ \text{kJ/kg}$

$h_D = 173.37 + 10.07 = 183.44\ \text{kJ/kg}$

$w_{net,steam} = 1034.69 - 10.07 = 1024.62\ \text{kJ/kg steam}$

**Step 11. HRSG link**

$\dot m_s / \dot m_a = (h_4 - h_5) / (h_A - h_D)$

$\dot m_s / \dot m_a = (858.02 - 400.98) / (3139.31 - 183.44)$

$\dot m_s / \dot m_a = 457.04 / 2955.87$

$\dot m_s / \dot m_a = 0.15462$

**Step 12. Flows from 45 MW**

$W_{net} = \dot m_a * [w_{net,gas} + (\dot m_s / \dot m_a) * w_{net,steam}]$

$45{,}000 = \dot m_a * [287.80 + 0.15462 * 1024.62]$

$45{,}000 = \dot m_a * 446.23$

$\boxed{\dot m_a = 100.85\ \text{kg/s}}$

$\dot m_s = 0.15462 * 100.85$

$\boxed{\dot m_s = 15.59\ \text{kg/s}}$

**Step 13. Power of each**

$W_{GT} = \dot m_a * w_{net,gas} = 100.85 * 287.80$

$\boxed{W_{GT} = 29.02\ \text{MW}}$

$W_{ST} = \dot m_s * w_{net,steam} = 15.593 * 1024.62$

$\boxed{W_{ST} = 15.98\ \text{MW}}$

> [!note] Extra the test may ask
> $Q_{in} = \dot m_a * (h_3 - h_2) = 100.85 * (1515.42 - 669.79) = 85{,}278\ \text{kW}$
>
> $e_{cc} = 45{,}000 / 85{,}278 = 52.8\ \%$ (gas turbine alone: 34.0 %)
>
> If your instructor uses the cold-air standard ($c_p = 1.005$, $k = 1.4$): $\dot m_a = 115.84$ kg/s, $\dot m_s = 14.72$ kg/s, $W_{GT} = 29.92$ MW, $W_{ST} = 15.08$ MW. Use the air table unless $c_p$ and $k$ are given.

---

> [!example] Problem 2. Mercury-steam binary cycle
> Steam cycle: boiler outlet 40 bar, 400 °C; condenser 40 °C. Mercury condensing at 0.2 bar gives the **latent heat** to the water. Mercury enters its turbine as saturated vapor at 10 bar. Find (a) kg of mercury per kg of water, (b) the combined efficiency.
>
> | P (bar) | T (°C) | $h_f$ | $h_g$ | $s_f$ | $s_g$ | $v_f$ (m³/kg) |
> |---|---|---|---|---|---|---|
> | 10.0 | 515.5 | 72.23 | 363.0 | 0.1478 | 0.5167 | $80.9 * 10^{-6}$ |
> | 0.2 | 277.3 | 38.35 | 336.55 | 0.0967 | 0.6385 | $77.4 * 10^{-6}$ |

> [!tip] Recognize, then plan
> **Recognize:** ideal turbines and pumps. Mercury does **only the evaporation**; economizer and superheater heat come from the fuel.
> **Plan:** mercury cycle → steam cycle → $m$ → heat in (3 parts) → net work → $e_{cc}$.

**Step 1. Mercury turbine exit (b)**

$x_b = (s_a - s_f) / (s_g - s_f)$

$x_b = (0.5167 - 0.0967) / (0.6385 - 0.0967)$

$x_b = 0.4200 / 0.5418 = 0.7752$

$h_b = 38.35 + 0.7752 * (336.55 - 38.35)$

$h_b = 269.51\ \text{kJ/kg}$

**Step 2. Mercury pump**

$w_{P,Hg} = v_f * \Delta P = 77.4 * 10^{-6} * (1000 - 20)$

$w_{P,Hg} = 0.076\ \text{kJ/kg}$

$h_d = 38.35 + 0.076 = 38.43\ \text{kJ/kg}$

**Step 3. Steam cycle** (4 MPa, 400 °C: $h_1 = 3214.37$, $s_1 = 6.7712$; 40 °C: $h_f = 167.54$, $h_{fg} = 2406.0$, $s_f = 0.5724$, $s_{fg} = 7.6832$, $v_f = 0.001008$, $P_{sat} = 7.38$ kPa)

$x_2 = (6.7712 - 0.5724) / 7.6832 = 0.8068$

$h_2 = 167.54 + 0.8068 * 2406.0 = 2108.70\ \text{kJ/kg}$

$w_{P,w} = 0.001008 * (4000 - 7.38) = 4.02\ \text{kJ/kg}$

$h_4 = 167.54 + 4.02 = 171.56\ \text{kJ/kg}$

**Step 4. (a) Mercury per kg water** (4 MPa row: $h_f = 1087.43$, $h_{fg} = 1713.47$, $h_g = 2800.90$)

$m = h_{fg,steam} / (h_b - h_c)$

$m = 1713.47 / (269.51 - 38.35)$

$m = 1713.47 / 231.16$

$\boxed{m = 7.41\ \text{kg Hg per kg water}}$

**Step 5. Heat supplied, per kg water**

$q_{Hg} = m * (h_a - h_d) = 7.4125 * (363.0 - 38.43) = 2405.9\ \text{kJ}$

$q_{econ} = h_f - h_4 = 1087.43 - 171.56 = 915.9\ \text{kJ}$

$q_{SH} = h_1 - h_g = 3214.37 - 2800.90 = 413.5\ \text{kJ}$

$q_{in} = 2405.9 + 915.9 + 413.5 = 3735.3\ \text{kJ}$

**Step 6. Net work, per kg water**

$w_{T,Hg} = m * (h_a - h_b) = 7.4125 * 93.49 = 693.0\ \text{kJ}$

$w_{T,steam} = h_1 - h_2 = 3214.37 - 2108.70 = 1105.7\ \text{kJ}$

$w_{pumps} = 7.4125 * 0.076 + 4.02 = 4.58\ \text{kJ}$

$w_{net} = 693.0 + 1105.7 - 4.58 = 1794.1\ \text{kJ}$

**Step 7. (b) Combined efficiency**

$e_{cc} = w_{net} / q_{in} = 1794.1 / 3735.3$

$\boxed{e_{cc} = 48.0\ \%}$

> [!note] Why it matters
> Steam alone between the same limits: 36.2 %. Mercury alone: 28.8 %. Together: 48.0 %.

---

> [!example] Problem 3. Cogeneration binary cycle (steam and R-12)
> Steam 5 kg/s enters the turbine at 40 bar, 440 °C, expands isentropically to 1.5 bar. Half is extracted at 1.5 bar for process heat. The rest condenses in a heat exchanger (the R-12 boiler), leaving as saturated liquid at 1 bar, and mixes with the process return at 60 °C, 1 bar; the mixture is pumped isentropically to the steam generator. R-12: ideal Rankine, turbine inlet 16 bar, 100 °C; saturated liquid leaves the condenser at 9 bar. Find (a) heat to the steam generator, (b) net power of the binary cycle, (c) heat to the process.

> [!tip] Recognize, then plan
> **Recognize:** three loops: process branch, steam-to-R-12 exchanger, R-12 Rankine. Process return enthalpy is $h_f$ at 60 °C.
> **Plan:** steam states → $Q_p$ → $Q_{HX}$ → mixing and pump → $Q_{SG}$ → R-12 flow from $Q_{HX}$ → total net power.

**Step 1. Steam state 1 at 4 MPa, 440 °C**

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 400 | 3214.37 | 6.7712 |
| **440** | **3307.67** | **6.9049** |
| 450 | 3330.99 | 6.9383 |

$f = (440 - 400) / (450 - 400) = 0.8$

$h_1 = 3214.37 + 0.8 * (3330.99 - 3214.37) = 3307.67\ \text{kJ/kg}$

$s_1 = 6.7712 + 0.8 * (6.9383 - 6.7712) = 6.9049\ \text{kJ/kg K}$

**Step 2. State 2 at 1.5 bar** (150 kPa row: $h_f = 467.08$, $h_{fg} = 2226.03$, $s_f = 1.4335$, $s_{fg} = 5.7894$)

$x_2 = (6.9049 - 1.4335) / 5.7894 = 0.94507$

$h_2 = 467.08 + 0.94507 * 2226.03 = 2570.83\ \text{kJ/kg}$

**Step 3. (c) Process heat** ($h_p = h_f$ at 60 °C $= 251.15$)

$Q_p = \dot m_p * (h_2 - h_p)$

$Q_p = 2.5 * (2570.83 - 251.15)$

$\boxed{Q_p = 5799.2\ \text{kW}}$

**Step 4. Heat to the R-12 cycle** ($h_3 = h_f$ at 1 bar $= 417.44$)

$Q_{HX} = 2.5 * (2570.83 - 417.44)$

$Q_{HX} = 5383.5\ \text{kW}$

**Step 5. Mixing and pump**

$h_{mix} = (2.5 * 417.44 + 2.5 * 251.15) / 5$

$h_{mix} = 334.30\ \text{kJ/kg}$ ($v = 0.001029$ m³/kg)

$w_P = v * (P_4 - P_{mix}) = 0.001029 * (4000 - 100)$

$w_P = 4.01\ \text{kJ/kg}$

$h_4 = 334.30 + 4.01 = 338.31\ \text{kJ/kg}$

**Step 6. (a) Steam generator**

$Q_{SG} = \dot m * (h_1 - h_4)$

$Q_{SG} = 5 * (3307.67 - 338.31)$

$\boxed{Q_{SG} = 14{,}846.8\ \text{kW}}$

**Step 7. Steam turbine and pump**

$W_{T} = 5 * (3307.67 - 2570.83) = 3684.2\ \text{kW}$

$W_{P} = 5 * 4.01 = 20.1\ \text{kW}$

**Step 8. R-12 cycle** (R-12 tables: R1 at 16 bar, 100 °C $h = 242.37$, $s = 0.7684$; R2 at 9 bar, same $s$, $h = 230.11$; R3 saturated liquid at 9 bar $h = 72.74$, $v = 0.000791$)

$w_{P,R} = 0.000791 * (1600 - 900) = 0.554\ \text{kJ/kg}$

$h_{R4} = 72.74 + 0.554 = 73.29\ \text{kJ/kg}$

$\dot m_R = Q_{HX} / (h_{R1} - h_{R4})$

$\dot m_R = 5383.5 / (242.37 - 73.29)$

$\dot m_R = 5383.5 / 169.08 = 31.84\ \text{kg/s}$

$W_{net,R} = 31.84 * [(242.37 - 230.11) - 0.554]$

$W_{net,R} = 31.84 * 11.706 = 372.7\ \text{kW}$

**Step 9. (b) Net power of the binary cycle**

$W_{net} = 3684.2 - 20.1 + 372.7$

$\boxed{W_{net} = 4036.8\ \text{kW} \approx 4.04\ \text{MW}}$

> [!note] Extra the test may ask
> $\varepsilon_u = (4036.8 + 5799.2) / 14{,}846.8 = 66.2\ \%$

---

## Sitting 4. Day 2 timed drill (60 min)

> [!abstract] Rules
> 3 problems, 60 min. Open the answers only after the hour.

> [!example] Drill 2-A (25 min)
> A GT-ST combined plant has a net output of 60 MW. Air enters the compressor at 100 kPa, 300 K; pressure ratio 10; $e_C = 85\ \%$. Gas-turbine inlet 1300 K; $e_T = 88\ \%$. Gas leaves the HRSG at 420 K. Steam enters the turbine at 6 MPa, 450 °C; condenser 10 kPa; $e_{ST} = 88\ \%$; $e_P = 85\ \%$. Take air as $c_p = 1.005$ kJ/kg·K, $k = 1.4$. Find the air and steam flows, the power of each cycle, and the combined efficiency.

> [!success]- Answer 2-A
> $r_p^{(k-1)/k} = 10^{0.2857} = 1.9307$
>
> $T_{2s} = 300 * 1.9307 = 579.21\ \text{K}$
>
> $T_2 = 300 + (579.21 - 300) / 0.85 = 628.48\ \text{K}$
>
> $T_{4s} = 1300 / 1.9307 = 673.33\ \text{K}$
>
> $T_4 = 1300 - 0.88 * (1300 - 673.33) = 748.53\ \text{K}$
>
> $w_C = 1.005 * (628.48 - 300) = 330.12\ \text{kJ/kg}$
>
> $w_T = 1.005 * (1300 - 748.53) = 554.23\ \text{kJ/kg}$
>
> $w_{net,gas} = 554.23 - 330.12 = 224.11\ \text{kJ/kg}$
>
> Steam: $h_A = 3302.76$, $s_A = 6.7216$; 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$, $v_f = 0.00101$.
>
> $x_{Bs} = (6.7216 - 0.6492) / 7.4997 = 0.8097$
>
> $h_{Bs} = 191.81 + 0.8097 * 2392.07 = 2128.67\ \text{kJ/kg}$
>
> $w_{ST} = 0.88 * (3302.76 - 2128.67) = 1033.20\ \text{kJ/kg}$
>
> $w_P = 0.00101 * (6000 - 10) / 0.85 = 7.12\ \text{kJ/kg}$
>
> $h_D = 191.81 + 7.12 = 198.93\ \text{kJ/kg}$
>
> $w_{net,steam} = 1033.20 - 7.12 = 1026.08\ \text{kJ/kg}$
>
> $\dot m_s / \dot m_a = 1.005 * (748.53 - 420) / (3302.76 - 198.93) = 330.17 / 3103.83 = 0.10638$
>
> $60{,}000 = \dot m_a * (224.11 + 0.10638 * 1026.08) = \dot m_a * 333.26$
>
> $\dot m_a = 180.04\ \text{kg/s}$
>
> $\dot m_s = 0.10638 * 180.04 = 19.15\ \text{kg/s}$
>
> $W_{GT} = 180.04 * 224.11 = 40{,}349\ \text{kW}$
>
> $W_{ST} = 19.15 * 1026.08 = 19{,}649\ \text{kW}$
>
> $Q_{in} = 180.04 * 1.005 * (1300 - 628.48) = 121{,}505\ \text{kW}$
>
> $e_{cc} = 60{,}000 / 121{,}505 = 49.4\ \%$
>
> **Answers:** 180.0 kg/s air; 19.15 kg/s steam; 40.35 MW GT; 19.65 MW ST; 49.4 %.

> [!example] Drill 2-B (20 min)
> A mercury cycle (saturated vapor at 10 bar into the turbine, condensing at 0.2 bar; use the mercury table of Problem 2) supplies the latent heat to a steam cycle with boiler pressure 30 bar, superheat to 400 °C, condenser 10 kPa. Mercury turbine efficiency 85 %; steam turbine efficiency 85 %; pumps ideal. Find (a) kg of mercury per kg of steam, (b) the combined efficiency.

> [!success]- Answer 2-B
> $x_b = 0.4200 / 0.5418 = 0.7752$; $h_{bs} = 38.35 + 0.7752 * 298.20 = 269.51$
>
> $w_{T,Hg} = 0.85 * (363.0 - 269.51) = 79.47\ \text{kJ/kg}$
>
> $h_b = 363.0 - 79.47 = 283.53\ \text{kJ/kg}$
>
> $h_d = 38.35 + 0.076 = 38.43\ \text{kJ/kg}$
>
> Steam: 3 MPa, 400 °C $h_1 = 3231.57$, $s_1 = 6.9233$; 3 MPa row $h_f = 1008.37$, $h_{fg} = 1794.89$, $h_g = 2803.26$.
>
> $x_2 = (6.9233 - 0.6492) / 7.4997 = 0.8366$
>
> $h_{2s} = 191.81 + 0.8366 * 2392.07 = 2193.02$
>
> $w_{T,s} = 0.85 * (3231.57 - 2193.02) = 882.77\ \text{kJ/kg}$
>
> $w_{P,w} = 0.00101 * (3000 - 10) = 3.02$; $h_4 = 194.83$
>
> $m = 1794.89 / (283.53 - 38.35) = 1794.89 / 245.18 = 7.32\ \text{kg Hg/kg steam}$
>
> $q_{in} = 7.3207 * (363.0 - 38.43) + (1008.37 - 194.83) + (3231.57 - 2803.26)$
>
> $q_{in} = 2376.1 + 813.5 + 428.3 = 3617.9\ \text{kJ}$
>
> $w_{net} = 7.3207 * 79.47 + 882.77 - (7.3207 * 0.076 + 3.02)$
>
> $w_{net} = 581.8 + 882.77 - 3.58 = 1461.0\ \text{kJ}$
>
> $e_{cc} = 1461.0 / 3617.9 = 40.4\ \%$
>
> **Answers:** (a) 7.32 kg/kg; (b) 40.4 %.
>
> Trap: with a turbine efficiency, use the **actual** $h_b$ in the denominator of $m$.

> [!example] Drill 2-C (15 min)
> A cogeneration plant: 10 kg/s of steam at 6 MPa, 450 °C expands isentropically. 4 kg/s is extracted at 500 kPa for a process heater and returns as liquid at 40 °C. The rest expands to 10 kPa and leaves the condenser as saturated liquid. Both streams mix at 10 kPa and are pumped isentropically to 6 MPa. Find the heat to the steam generator, the net power, the process heat, and the utilization factor.

> [!success]- Answer 2-C
> $h_1 = 3302.76$, $s_1 = 6.7216$. 500 kPa: $h_f = 640.19$, $h_{fg} = 2107.92$, $s_f = 1.8606$, $s_{fg} = 4.9600$.
>
> $x_2 = (6.7216 - 1.8606) / 4.9600 = 0.9800$; $h_2 = 640.19 + 0.9800 * 2107.92 = 2705.95$
>
> $x_3 = (6.7216 - 0.6492) / 7.4997 = 0.8097$; $h_3 = 191.81 + 0.8097 * 2392.07 = 2128.67$
>
> $Q_p = 4 * (2705.95 - 167.54) = 10{,}153.6\ \text{kW}$
>
> $h_{mix} = (4 * 167.54 + 6 * 191.81) / 10 = 182.10$
>
> $w_P = 0.001009 * (6000 - 10) = 6.04$; $h_5 = 188.14$
>
> $W_T = 10 * (3302.76 - 2705.95) + 6 * (2705.95 - 2128.67) = 5968.1 + 3463.7 = 9431.8\ \text{kW}$
>
> $W_{net} = 9431.8 - 10 * 6.04 = 9371.4\ \text{kW}$
>
> $Q_{SG} = 10 * (3302.76 - 188.14) = 31{,}146.2\ \text{kW}$
>
> $\varepsilon_u = (9371.4 + 10{,}153.6) / 31{,}146.2 = 62.7\ \%$
>
> **Answers:** 31.15 MW; 9.37 MW; 10.15 MW; 62.7 %.

## Day 2 traps (read once, 5 min)

1. The HRSG balance gives the **ratio** of the flows, not either flow alone.
2. Heat supplied is **only from outside**; heat passed between the cycles is not added again.
3. Mercury-steam: mercury gives only the **latent heat**; economizer and superheater heat count in $q_{in}$.
4. Compressor efficiency **divides** ideal work; turbine efficiency **multiplies** it.
5. $P_r$ goes **up** by $r_p$ in the compressor, **down** by $r_p$ in the turbine.
6. Air table unless the problem gives $c_p$ and $k$.
7. No 8 kPa row in the steam table: interpolate 7.5 and 10 kPa.
8. Topping cogeneration: **electricity first**. Bottoming: **process heat first**.
9. Utilization factor counts heat and work alike; it is **not** a thermal efficiency.
10. GT-ST plant: **two generators**; lesson efficiency about 45 %.

---

## Readiness check (before the test)

| I can... | Day | Where |
|---|---|---|
| Name the 6 geothermal types and what makes each different | 1 | Sitting 1.3 |
| Run the single-flash chain from $h_1$ to $EP$ and efficiency | 1 | Problem 1, Drill 1-A |
| Find the number of wells | 1 | Problem 2, Drill 1-B |
| Size the condenser cooling water | 1 | Problem 4, Drill 1-A |
| Solve a binary geothermal plant | 1 | Problem 5, Drill 1-C |
| Name the 6 combined-cycle types and PFBC vs IGCC | 2 | Sitting 1.2, 1.3 |
| Solve a GT-ST plant with the air table or cold-air standard | 2 | Problem 1, Drill 2-A |
| Solve a mercury-steam binary cycle | 2 | Problem 2, Drill 2-B |
| Solve a cogeneration cycle and its utilization factor | 2 | Problem 3, Drill 2-C |
