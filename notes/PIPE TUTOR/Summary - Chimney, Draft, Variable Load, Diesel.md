---
type: summary
area: Industrial Plant Engineering
topic: Chimney, Draft, Variable Load, Diesel Power Plant
subtopic:
  - Chimney sizing
  - Natural draft
  - Mechanical draft
  - Fan power
  - Load factors
  - Diesel engine performance
  - Altitude derating
  - Waste heat recovery
source: Condensed from the Chimney and Draft, Fans and Blowers, and Variable Load and Diesel Power Plants reading packs
status: review
board-subject: PIPE
---

# Summary: Chimney, Draft, Variable Load, and Diesel Power Plant

Condensed from the four reading packs. Every formula introduced carries one worked sample. Concepts are stated only as far as they are needed to choose the right formula.

**Standing constants.** $R_a = R_g = 0.287$ kJ/kg·K when $R_g$ is not given. $g = 9.81$ m/s². $1$ mm water $= 1$ kg/m² $= 9.81$ Pa. $\gamma_w/\gamma_a = 833.3$ for standard air ($\rho_a = 1.2$ kg/m³). Hours per year $= 8760$. $1$ hp $= 0.746$ kW. Sea level: $29.92$ inHg, $520\ °$R.

---

# Part 1 — Chimney and Natural Draft

## Concept

A chimney is a gas passage that expels flue gas. A stack is a steel chimney. It does two jobs: disperse exhaust high enough to avoid local pollution, and produce the draft that moves the gas.

Draft is a pressure **difference**, not an absolute pressure. Natural draft comes from buoyancy alone: a hot gas column inside weighs less than an equally tall cold air column outside, and the weight difference is the driving pressure. Everything below is bookkeeping around that one line.

The calculation runs in a fixed order: densities → draft head → gas column → velocity → mass of gas → volume flow → diameter.

---

## F1. Density of air

$$\rho_a = \frac{P}{R_a T_a}$$

$P$ = barometric pressure (same for air and gas), $T_a$ absolute.

**Sample.** Air at $101.325$ kPa, $32\ °$C.

$T_a = 32 + 273.15 = 305.15$ K
$\rho_a = \dfrac{101.325}{(0.287)(305.15)} = \dfrac{101.325}{87.578}$

> [!success] Answer
> $\rho_a = 1.1570$ kg/m³

---

## F2. Density of flue gas

$$\rho_g = \frac{P}{R_g T_g}$$

Same $P$ as the air, because the draft (order 160 Pa) is negligible against 101 kPa. The densities differ essentially through temperature only.

**Sample.** Flue gas at $300\ °$C, $P = 101.325$ kPa, $R_g = 0.287$.

$T_g = 300 + 273.15 = 573.15$ K
$\rho_g = \dfrac{101.325}{(0.287)(573.15)} = \dfrac{101.325}{164.494}$

> [!success] Answer
> $\rho_g = 0.6160$ kg/m³

---

## F3. Draft head

$$h_w = (\rho_a - \rho_g)H$$

Result is in kg/m², which is **numerically equal to millimetres of water**. Do not multiply by 9.81 to "convert to mm"; that conversion gives pascals.

**Sample.** $H = 30$ m, densities from F1 and F2.

$h_w = (1.1570 - 0.6160)(30)$
$h_w = (0.5410)(30) = 16.23$ kg/m²

> [!success] Answer
> $h_w = 16.23$ mm of water $= 159.2$ Pa

---

## F4. Theoretical draft, direct form

$$Z_w = 353\,H\left(\frac{1}{T_a} - \frac{1}{T_g}\right)$$

Same quantity as F3, written so the densities never appear. The constant $353$ folds in standard air density, standard pressure, and the mm-of-water conversion. Temperatures must be absolute.

**Sample.** $H = 30$ m, $T_a = 305.15$ K, $T_g = 573.15$ K.

$Z_w = 353(30)\left(\dfrac{1}{305.15} - \dfrac{1}{573.15}\right)$
$Z_w = 10{,}590\,(0.0032771 - 0.0017448)$
$Z_w = 10{,}590\,(0.0015323)$

> [!success] Answer
> $Z_w = 16.23$ mm of water, agreeing with F3

---

## F5. Height required for a stated draft

$$H = \frac{h_w}{\rho_a - \rho_g}$$

Draft is strictly proportional to height at fixed temperatures, so the height needed grows linearly and without limit.

**Sample.** A system needs $25$ mm of water at the densities above.

$H = \dfrac{25}{1.1570 - 0.6160} = \dfrac{25}{0.5410}$

> [!success] Answer
> $H = 46.2$ m

---

## F6. Draft expressed as a gas column

$$h_g = \frac{h_w}{\rho_g} = H\left(\frac{\rho_a}{\rho_g} - 1\right)$$

The velocity equation needs the draft as a height of the gas that is actually moving, not as a height of water.

**Sample.** $h_w = 16.23$ kg/m², $\rho_g = 0.6160$ kg/m³.

$h_g = \dfrac{16.23}{0.6160}$

> [!success] Answer
> $h_g = 26.35$ m of gas

---

## F7. Theoretical velocity of flue gas

$$V_t = \sqrt{2g\left(\frac{h_w}{\rho_g}\right)}$$

Torricelli applied to the gas column of F6. It assumes the whole buoyancy head becomes kinetic energy with no losses.

**Sample.** $h_g = 26.35$ m of gas.

$V_t = \sqrt{2(9.81)(26.35)} = \sqrt{517.0}$

> [!success] Answer
> $V_t = 22.74$ m/s

---

## F8. Actual velocity of flue gas

$$V_a = (0.30\ \text{to}\ 0.50)\,V_t$$

An empirical allowance, not an efficiency. The real path loses head to friction in the furnace, tube banks, breeching, bends, and chimney wall. Since $V \propto \sqrt{h}$, a velocity fraction of $0.40$ means only $0.40^2 = 16\%$ of the draft head survives as exit velocity head.

**Sample.** $V_t = 22.74$ m/s at $40\%$.

$V_a = 0.40(22.74)$

> [!success] Answer
> $V_a = 9.09$ m/s

---

## F9. Mass of flue gas

$$m_g = m_a + m_f = m_f\!\left(\frac{A}{F} + 1\right)$$

Neither $m_f$ alone nor $m_a$ alone is correct. Ash and unburned residue are neglected.

**Sample.** $m_f = 900$ kg/h of coal, actual $A/F = 16$.

$m_g = 900(16 + 1) = 15{,}300$ kg/h
$m_g = \dfrac{15{,}300}{3600}$

> [!success] Answer
> $m_g = 4.25$ kg/s

---

## F10. Volume flow rate of flue gas

$$Q_g = \frac{m_g R_g T_g}{P} = \frac{m_g}{\rho_g}$$

Two forms of the same equation; if they disagree, a temperature or pressure was entered inconsistently. $T_g$ belongs to the section being sized.

**Sample.** $m_g = 4.25$ kg/s, $T_g = 573.15$ K, $P = 101.325$ kPa.

$Q_g = \dfrac{(4.25)(0.287)(573.15)}{101.325} = \dfrac{699.1}{101.325}$
Check: $Q_g = \dfrac{4.25}{0.6160} = 6.90$

> [!success] Answer
> $Q_g = 6.90$ m³/s

---

## F11. Chimney diameter

$$Q_g = \left(\frac{\pi D^2}{4}\right)V_a \qquad\Longrightarrow\qquad D = \sqrt{\frac{4Q_g}{\pi V_a}}$$

Uses the **actual** velocity, never the theoretical. For a tapering chimney, the equation applies at the **smallest diameter, at the top**, because the narrowest section is where velocity is highest and where the passage chokes first.

**Sample.** $Q_g = 6.90$ m³/s, $V_a = 9.09$ m/s.

$D = \sqrt{\dfrac{4(6.90)}{\pi(9.09)}} = \sqrt{\dfrac{27.60}{28.56}} = \sqrt{0.9663}$

> [!success] Answer
> $D = 0.983$ m

---

## F12. Condition for maximum discharge

$$\frac{T_g}{T_a} = \frac{2(m+1)}{m}$$

$m$ = mass of air per kg of fuel. Raising gas temperature raises draft but lowers density, so mass flow passes through a maximum. The temperature it asks for is well above what an efficient boiler would allow, so the result is mostly academic.

**Sample.** $m = 16$, $T_a = 305.15$ K.

$\dfrac{T_g}{T_a} = \dfrac{2(17)}{16} = 2.125$
$T_g = 2.125(305.15) = 648.4$ K

> [!success] Answer
> $T_g = 648.4$ K $= 375.3\ °$C

---

## F13. Chimney efficiency

$$e_{ch} = \frac{V_a^{2}/2g}{h_g}$$

Velocity head actually developed over the theoretical draft head. With $V_a$ at 30 to 50 percent of $V_t$, this lands between $0.09$ and $0.25$, which is the point: a chimney is a poor pump compared with a fan drawing a fraction of a kilowatt.

**Sample.** $V_a = 9.09$ m/s, $h_g = 26.35$ m of gas.

$e_{ch} = \dfrac{(9.09)^2/(2\times9.81)}{26.35} = \dfrac{82.63/19.62}{26.35} = \dfrac{4.211}{26.35}$

> [!success] Answer
> $e_{ch} = 0.160$, equal to $0.40^2$ as expected

---

## Chimney error register (short form)

1. Double-converting the draft. $(\rho_a - \rho_g)H$ in kg/m² **is** mm of water already.
2. Feeding a water column into $\sqrt{2gh}$. The radical takes the **gas** column $h_w/\rho_g$.
3. Celsius left in the density equations. Both $T$ are absolute.
4. Different pressures for air and gas. Both use barometric $P$.
5. $m_f$ used as $m_g$. Use $m_f(A/F + 1)$.
6. Per-hour flow left in a per-second calculation.
7. $V_t$ used for sizing instead of $V_a$.
8. Base diameter used for a tapering chimney instead of the top.

---

# Part 2 — Draft Types and Fan Power

## Concept

Draft circulates air through the furnace and removes exhaust. Four arrangements:

| Type | How it works | Furnace pressure |
|---|---|---|
| **Natural** | Chimney buoyancy alone, no fan | Below atmospheric |
| **Forced (FD)** | Blower upstream pushes combustion air in | Above atmospheric |
| **Induced (ID)** | Exhauster downstream, usually at the stack base, pulls flue gas out | Slightly below atmospheric |
| **Balanced** | FD and ID together, tuned so the furnace sits at or just below atmospheric | At or just below atmospheric |

Natural draft is limited to small boilers. Modern plants have high heat-transfer rates and high gas-side resistance, and heat recovery equipment (economizer, air preheater) both cools the gas and adds resistance, so natural draft alone cannot carry them. A problem that mentions heat-recovery equipment is usually setting up a fan calculation.

A **blower** has its resistance on the discharge side; an **exhauster** has it on the inlet side. The definition is by where the resistance sits, not by pressure rise.

---

## F14. Static head

$$h_s = \frac{\gamma_w h_w}{\gamma_a}$$

$h_w$ enters in **metres** of water. Both specific weights must be in one system: $1000/1.2$ or $9.81/0.011772$, either giving $833.3$. The mixed form $9.81/1.2 = 8.17$ is wrong by about a factor of 102.

**Sample.** Manometer reads $100$ mm of water at the fan discharge, standard air.

$h_w = 0.100$ m of water
$h_s = (833.3)(0.100)$

> [!success] Answer
> $h_s = 83.33$ m of air

---

## F15. Velocity head and total head

$$h_v = \frac{V_o^{2}}{2g} \qquad h = h_s + h_v$$

General form when the inlet is not at rest: $h = \dfrac{P_2 - P_1}{\gamma_a} + \dfrac{V_2^2 - V_1^2}{2g}$, with both pressures gauge and signs carried. A suction or below-atmospheric reading enters $P_2 - P_1$ as a negative and **increases** the head.

**Sample.** Outlet velocity $15$ m/s, $h_s = 83.33$ m of air.

$h_v = \dfrac{(15)^2}{2(9.81)} = \dfrac{225}{19.62} = 11.47$ m of air
$h = 83.33 + 11.47$

> [!success] Answer
> $h = 94.80$ m of air

---

## F16. Air power

$$P_{\text{air}} = \gamma_a Q h \qquad\text{or}\qquad P_{\text{air}} = Q\,\Delta p$$

The first needs $\gamma_a$ in kN/m³ ($0.011772$ for standard air) and $h$ in m of air. The second needs $\Delta p$ in kPa. Both give kW.

**Sample.** $Q = 3.0$ m³/s, $h = 94.80$ m of air, standard air.

$P_{\text{air}} = (0.011772)(3.0)(94.80)$

> [!success] Answer
> $P_{\text{air}} = 3.35$ kW

---

## F17. Brake power of a fan

$$P_{\text{brake}} = \frac{P_{\text{air}}}{e_m}$$

**Sample.** $P_{\text{air}} = 3.35$ kW, $e_m = 60\%$.

$P_{\text{brake}} = \dfrac{3.348}{0.60}$

> [!success] Answer
> $P_{\text{brake}} = 5.58$ kW

---

## F18. Static efficiency

$$e_s = e_m\!\left(\frac{h_s}{h}\right)$$

Always below $e_m$, since $h_s/h < 1$ for any fan actually moving gas. It credits only the pressure produced and discards the kinetic energy leaving the outlet.

**Sample.** $e_m = 0.60$, $h_s = 83.33$ m, $h = 94.80$ m.

$e_s = 0.60\left(\dfrac{83.33}{94.80}\right) = 0.60(0.8790)$

> [!success] Answer
> $e_s = 0.527$ ($52.7\%$)

---

## F19. Fan laws

$$Q \propto ND^3 \qquad \Delta p \propto \rho N^2 D^2 \qquad P \propto \rho N^3 D^5$$

Density law read carefully: at fixed speed and size a fan is a **constant-volume** machine, so $Q$ does not change with density, while pressure and power scale with it directly. This is why an ID fan on hot gas is sized on the hot density but its motor is checked at ambient density, since on a cold start it draws its full standard-air power.

**Sample.** Speed raised $10\%$, wheel replaced by one $5\%$ larger, same gas.

$\dfrac{P_2}{P_1} = (1.10)^3(1.05)^5 = (1.331)(1.2763)$

> [!success] Answer
> $P_2/P_1 = 1.70$, about $70\%$ more shaft power

---

## F20. Fan power to make up a draft deficit

$$\Delta p = 9.81\,\Delta h_w \qquad P_{\text{air}} = Q_g\,\Delta p \qquad P_{\text{brake}} = \frac{P_{\text{air}}}{e_m}$$

This is the bridge between the chimney and the fan. Whatever draft the chimney cannot supply by buoyancy is what the ID fan is sized to make up.

**Sample.** Chimney supplies $12.32$ mm of water, system needs $25$ mm. Gas flow $Q_g = 5.696$ m³/s at $200\ °$C, $e_m = 60\%$.

$\Delta h_w = 25 - 12.32 = 12.68$ mm of water
$\Delta p = (12.68)(9.81) = 124.4$ Pa $= 0.1244$ kPa
$P_{\text{air}} = (5.696)(0.1244) = 0.709$ kW
$P_{\text{brake}} = \dfrac{0.709}{0.60}$

> [!success] Answer
> $P_{\text{air}} = 0.709$ kW, $P_{\text{brake}} = 1.18$ kW

---

# Part 3 — Variable Load

## Concept

A station never sees a constant load, because consumers switch on and off without coordinating. Two consequences drive the whole lesson: the plant needs more equipment than its average load suggests, because it must follow peaks; and production cost rises, because a generator is efficient near rated capacity and poor at light load. Hence several differently sized units.

**Load curve**: load against time, chronological. From a daily curve you can read the variation, the day's energy (area under the curve), the maximum demand (highest point), the average load (area over 24 h), the load factor, and guidance on unit sizing and scheduling.

**Load duration curve**: the same readings sorted largest to smallest. You lose *when* each load occurred and gain *how long* each level persisted. Because only the ordering changed, the enclosed area, and so the energy, is unchanged. Extended to 8760 h it is what you lay units against to separate base load from peak load.

**Reserve vocabulary**, sorted by two questions, is it running and is it carrying load: **cold reserve** not running; **hot reserve** running but not loaded; **spinning reserve** running, synchronized, ready instantly. Also **firm power** (guaranteed even in emergencies), **dump power** (surplus hydro from excess water), **prime power** (maximum constantly available).

**Base-load plants**: steam, hydro, geothermal, nuclear, wind, solar, run-of-river. **Peak-load plants**: diesel, gas turbine, pumped storage, hydro.

> [!tip] The separator that saves marks
> Demand factor and load factor are fractions of a single system, both below 1. Diversity factor compares many customers, and is above 1. Capacity factor and use factor share a numerator and differ only in whether the denominator counts all 8760 hours or only running hours.

---

## F21. Energy and average load from a load curve

$$E = \sum(\text{load} \times \text{duration}) \qquad \text{Avg. Load} = \frac{E}{\text{hours}}$$

**Sample.** A daily curve: $20$ MW for 6 h, $40$ MW for 8 h, $60$ MW for 4 h, $10$ MW for 6 h.

$E = 20(6) + 40(8) + 60(4) + 10(6)$
$E = 120 + 320 + 240 + 60 = 740$ MWh
$\text{Avg. Load} = \dfrac{740}{24}$

> [!success] Answer
> $E = 740$ MWh/day, Avg. Load $= 30.83$ MW

---

## F22. Demand factor

$$DF = \frac{\text{Maximum Demand}}{\text{Connected Load}}$$

Of everything plugged in, how much actually runs at the busiest moment. Always below 1. Rearranged, connected load $=$ max demand $\div DF$.

**Sample.** Connected load $43$ MW, maximum demand $20$ MW.

$DF = \dfrac{20}{43}$

> [!success] Answer
> $DF = 0.465$

---

## F23. Load factor

$$LF = \frac{\text{Average Load}}{\text{Maximum Demand}}$$

How steady the demand is. A flat profile scores near 1. High load factor means cheaper power per unit, because it means a smaller peak for the same energy.

**Sample.** Units generated $61.5\times10^6$ kWh per annum, maximum demand $20$ MW.

$\text{Avg. Load} = \dfrac{61.5\times10^{6}}{8760} = 7020.5$ kW $= 7.02$ MW
$LF = \dfrac{7.02}{20}$

> [!success] Answer
> $LF = 0.351$ ($35.1\%$)

---

## F24. Annual energy from load factor

$$E = LF \times \text{Max. Demand} \times 8760$$

**Sample.** Maximum demand $100$ MW, annual load factor $40\%$.

$\text{Avg. Load} = 0.40(100) = 40$ MW
$E = 40{,}000\ \text{kW} \times 8760\ \text{hr}$

> [!success] Answer
> $E = 3.504\times10^{8}$ kWh per year

---

## F25. Diversity factor

$$\text{Div.F} = \frac{\sum \text{individual maximum demands}}{\text{maximum simultaneous (coincident) demand}}$$

Do the customers' peaks miss each other. They do, so the sum of separate peaks overshoots the true combined peak and the ratio comes out **above 1**. A value below 1 means the setup is wrong.

**Sample.** Four regions peak at $10$, $5$, $8$, and $7$ MW; station maximum demand is $20$ MW.

$\text{Div.F} = \dfrac{10 + 5 + 8 + 7}{20} = \dfrac{30}{20}$

> [!success] Answer
> $\text{Div.F} = 1.5$

---

## F26. Demand and diversity chained across consumer classes

$$\text{Class coincident demand} = \frac{\text{class max demand}}{\text{group Div.F}} \qquad \text{Station Max. Demand} = \frac{\sum \text{class coincident}}{\text{system Div.F}}$$

Demand factor multiplies down, diversity factor divides down, applied from the consumer end toward the station.

**Sample.** Domestic $1500$ kW with group Div.F $1.2$; commercial $2000$ kW with $1.1$; industrial $10{,}000$ kW with $1.25$. Overall system Div.F $1.35$.

$\text{Domestic} = \dfrac{1500}{1.2} = 1250$ kW
$\text{Commercial} = \dfrac{2000}{1.1} = 1818.2$ kW
$\text{Industrial} = \dfrac{10{,}000}{1.25} = 8000$ kW
$\sum = 11{,}068.2$ kW
$\text{Station Max. Demand} = \dfrac{11{,}068.2}{1.35}$

> [!success] Answer
> Station maximum demand $= 8199$ kW $\approx 8.20$ MW

---

## F27. Plant capacity factor

$$PCF = \frac{\text{annual kWh}}{\text{plant capacity} \times 8760}$$

How much of the plant's theoretical annual output it actually delivered. Low $PCF$ means reserve sitting idle.

**Sample.** Annual output $105{,}120$ MWh, installed capacity $24$ MW.

$PCF = \dfrac{105{,}120{,}000}{(24{,}000)(8760)} = \dfrac{105{,}120{,}000}{210{,}240{,}000}$

> [!success] Answer
> $PCF = 0.50$ ($50\%$)

---

## F28. Plant use factor and hours operated

$$UF = \frac{\text{annual kWh}}{\text{plant capacity} \times \text{hours actually operated}} \qquad \frac{PCF}{UF} = \frac{\text{hours operated}}{8760}$$

Same numerator as $PCF$, denominator counts only running hours, so $UF \ge PCF$ always. Their ratio strips the capacity out and leaves the hours ratio.

**Sample.** Use factor $48.5\%$, capacity factor $42.4\%$. Find hours operated.

$\text{hours} = 8760\left(\dfrac{0.424}{0.485}\right) = 8760(0.87423)$

> [!success] Answer
> hours operated $= 7658$ hr

---

## F29. Utilization, operation, and plant factors

$$\text{Utilization F} = \frac{\text{max demand}}{\text{rated capacity}} \qquad \text{Operation F} = \frac{\text{duration of service}}{\text{total duration}} \qquad \text{Plant F} = \frac{\text{average load}}{\text{rating}}$$

**Sample.** Rated capacity $24$ MW, max demand $20$ MW, average load $12$ MW, in service $7000$ h of $8760$.

$\text{Utilization F} = \dfrac{20}{24} = 0.833$
$\text{Operation F} = \dfrac{7000}{8760} = 0.799$
$\text{Plant F} = \dfrac{12}{24} = 0.500$

> [!success] Answer
> $0.833$, $0.799$, and $0.500$ respectively

---

## F30. Reserve over peak and reserve capacity

$$\text{Reserve} = \text{Plant Capacity} - \text{Maximum Demand}$$

A difference, not a ratio.

**Sample.** Maximum demand $15{,}000$ kW, annual load factor $50\%$, plant capacity factor $40\%$.

$\text{Avg. Load} = 0.50(15{,}000) = 7500$ kW
$\text{Plant Capacity} = \dfrac{7500}{0.40} = 18{,}750$ kW
$\text{Reserve} = 18{,}750 - 15{,}000$

> [!success] Answer
> Reserve capacity $= 3750$ kW

---

## Unit selection rules

1. Units should approximately fit the annual load curve.
2. Prefer units of **different** capacities; identical units are cheaper but rarely match a varying load.
3. Total capacity should exceed maximum demand by **15 to 20 percent**.
4. Keep a spare unit for repair and overhaul.
5. Resist many tiny units purely to trace the curve, since cost per kW rises as unit size falls.

Interconnecting stations lets peak loads be exchanged, keeps efficient plants running continuously while inefficient ones cover only peaks, raises system diversity factor, reduces total reserve carried, and improves reliability.

---

# Part 4 — Diesel Power Plant

## Concept

A compression-ignition engine as prime mover. Not for large-scale generation (expensive fuel, roughly 50 MW ceiling), but the choice for small scale, fast response, and off-grid sites, which is why it is filed as a peak-load and standby plant. Energy chain: fuel chemical → engine mechanical → generator electrical.

**Diesel cycle** (constant pressure), four strokes: **intake** (air only), **compression** (both valves shut, air heats enormously), **power** (fuel injected near TDC, ignites on compression heat without a spark, pressure roughly constant during combustion), **exhaust**. On P-V: isentropic compression, constant-pressure heat addition, isentropic expansion, constant-volume heat rejection.

**Seven support systems**: starting, fuel supply (storage tank → transfer pump → day tank → filter → injection pump → injectors), air intake, exhaust, cooling, lubrication. Read them as: get it started, feed it fuel, feed it air, get rid of exhaust, keep it cool, keep it oiled.

> [!tip] The power ladder, the one idea worth memorizing
> $$m_f Q_h \;\longrightarrow\; IP \;\xrightarrow{-FP}\; BP \;\xrightarrow{\times e_g}\; EP$$
> Fuel energy at the top. IP, BP, EP as three descending rungs. Every efficiency is one rung over another. SFC and heat rate are fuel-per-rung, by mass or by energy. Draw the ladder and all twelve formulas reconstruct themselves.

**Running example used below.** Six-cylinder four-stroke, bore $D = 0.20$ m, stroke $L = 0.25$ m, $N = 1200$ rpm, $IMEP = 700$ kPa, $BMEP = 600$ kPa, fuel $m_f = 70$ kg/h with $Q_h = 44{,}600$ kJ/kg, generator efficiency $92\%$, air intake $0.413$ m³/s at $101.325$ kPa and $300$ K.

---

## F31. Energy chargeable to the engine

$$E_c = m_f Q_h$$

**Sample.** $m_f = 70$ kg/h, $Q_h = 44{,}600$ kJ/kg.

$m_f = \dfrac{70}{3600} = 0.019444$ kg/s
$E_c = (0.019444)(44{,}600)$

> [!success] Answer
> $E_c = 867.2$ kW

---

## F32. Heating value from API gravity (ASME)

$$°API = \frac{141.5}{SG} - 131.5 \qquad Q_h = 41{,}130 + 139.6(°API)\ \ \text{kJ/kg}$$

An empirical correlation, not physics to derive.

**Sample.** Fuel tested at $SG = 0.905$.

$°API = \dfrac{141.5}{0.905} - 131.5 = 156.35 - 131.5 = 24.85$
$Q_h = 41{,}130 + 139.6(24.85) = 41{,}130 + 3469$

> [!success] Answer
> $Q_h = 44{,}599 \approx 44{,}600$ kJ/kg

---

## F33. Heating value from specific gravity (Bureau of Standards)

$$Q_h = 51{,}716 - 8793.8\,(SG)^2\ \ \text{kJ/kg}$$

> [!warning] Source discrepancy worth flagging
> The Lesson 4 problem deck prints this with a **plus** sign, which for $SG = 0.905$ gives $58{,}918$ kJ/kg, far above any diesel fuel and inconsistent with the ASME value for the same fuel. The minus form reproduces the ASME figure to within $0.2\%$, so it seems the deck carries a sign typo. Use the minus form and state the assumption if a problem forces the issue.

**Sample.** $SG = 0.905$.

$(SG)^2 = 0.819025$
$Q_h = 51{,}716 - 8793.8(0.819025) = 51{,}716 - 7202$

> [!success] Answer
> $Q_h = 44{,}514$ kJ/kg, agreeing with F32

---

## F34. Net versus gross heating value

$$NCV = GCV - Q_L \qquad Q_L = 2442.3\,[\,9(0.26 - 0.15\,SG)\,]$$

Burning the hydrogen in the fuel makes water. If that water leaves as vapour it carries its latent heat away for good. Use gross for boiler-style accounting, net when the exhaust water genuinely leaves as steam.

**Sample.** $SG = 0.905$, $GCV = 44{,}600$ kJ/kg.

$0.26 - 0.15(0.905) = 0.26 - 0.13575 = 0.12425$
$Q_L = 2442.3\,[9(0.12425)] = 2442.3(1.11825) = 2731$ kJ/kg
$NCV = 44{,}600 - 2731$

> [!success] Answer
> $NCV = 41{,}869$ kJ/kg

---

## F35. Volume displacement

$$V_D = \frac{\pi}{4}D^2 L\,N\,c \ \ \text{(two-stroke)} \qquad V_D = \frac{\pi}{4}D^2 L\,\frac{N}{2}\,c \ \ \text{(four-stroke)}$$

The four-stroke halves $N$ because it fires only every other revolution. $N$ in rev/s for a result in m³/s.

**Sample.** $D = 0.20$ m, $L = 0.25$ m, $N = 1200$ rpm $= 20$ rev/s, $c = 6$, four-stroke.

$\dfrac{\pi}{4}(0.20)^2 = 0.031416$ m²
$V_D = (0.031416)(0.25)\left(\dfrac{20}{2}\right)(6)$
$V_D = (0.0078540)(10)(6)$

> [!success] Answer
> $V_D = 0.4712$ m³/s

---

## F36. Indicated power

$$IP = IMEP \times V_D$$

What the burning gas develops inside the cylinder.

**Sample.** $IMEP = 700$ kPa, $V_D = 0.4712$ m³/s.

$IP = (700)(0.4712)$

> [!success] Answer
> $IP = 329.9$ kW

---

## F37. Brake power, three faces

$$BP = BMEP \times V_D \qquad BP = 2\pi T N \qquad BP_{hp} = \frac{2\pi T N}{33{,}000}$$

What survives friction to reach the shaft. The middle form gives kW with $T$ in kN·m and $N$ in rev/s; the last is the imperial version.

**Sample (a).** $BMEP = 600$ kPa, $V_D = 0.4712$ m³/s.

$BP = (600)(0.4712)$

> [!success] Answer (a)
> $BP = 282.7$ kW

**Sample (b).** Same $BP$ at $N = 20$ rev/s, find torque.

$T = \dfrac{BP}{2\pi N} = \dfrac{282.7}{2\pi(20)} = \dfrac{282.7}{125.66}$

> [!success] Answer (b)
> $T = 2.250$ kN·m $= 2250$ N·m

---

## F38. Friction power

$$FP = IP - BP$$

**Sample.** $IP = 329.9$ kW, $BP = 282.7$ kW.

$FP = 329.9 - 282.7$

> [!success] Answer
> $FP = 47.2$ kW

---

## F39. Electrical power

$$EP = e_g \times BP$$

**Sample.** $BP = 282.7$ kW, $e_g = 92\%$.

$EP = 0.92(282.7)$

> [!success] Answer
> $EP = 260.1$ kW

---

## F40. Mechanical and generator efficiency

$$e_m = \frac{BP}{IP} \qquad e_g = \frac{EP}{BP}$$

Shaft over cylinder, terminals over shaft.

**Sample.** $IP = 329.9$ kW, $BP = 282.7$ kW, $EP = 260.1$ kW.

$e_m = \dfrac{282.7}{329.9} = 0.857$
$e_g = \dfrac{260.1}{282.7} = 0.920$

> [!success] Answer
> $e_m = 85.7\%$, $e_g = 92.0\%$

---

## F41. Thermal efficiencies

$$e_{ti} = \frac{IP}{m_f Q_h} \qquad e_{tb} = \frac{BP}{m_f Q_h} \qquad e_{tc} = \frac{EP}{m_f Q_h}$$

Each rung measured against the **same** fuel energy at the top of the ladder.

**Sample.** $E_c = 867.2$ kW from F31.

$e_{ti} = \dfrac{329.9}{867.2} = 0.380$
$e_{tb} = \dfrac{282.7}{867.2} = 0.326$
$e_{tc} = \dfrac{260.1}{867.2} = 0.300$

> [!success] Answer
> $e_{ti} = 38.0\%$, $e_{tb} = 32.6\%$, $e_{tc} = 30.0\%$

---

## F42. Specific fuel consumption

$$SFC = \frac{m_f \times 3600}{IP,\ BP,\ \text{or}\ EP}\ \ \left[\frac{\text{kg}}{\text{kW-hr}}\right]$$

The $3600$ only converts per-second fuel to per-hour. If $m_f$ is already in kg/h, drop it. Lower is better.

**Sample.** $m_f = 70$ kg/h against each rung.

$ISFC = \dfrac{70}{329.9} = 0.212$
$BSFC = \dfrac{70}{282.7} = 0.248$
$CSFC = \dfrac{70}{260.1} = 0.269$

> [!success] Answer
> $ISFC = 0.212$, $BSFC = 0.248$, $CSFC = 0.269$ kg/kW-hr

---

## F43. Heat rate

$$HR = \frac{m_f \times 3600 \times Q_h}{IP,\ BP,\ \text{or}\ EP}\ \ \left[\frac{\text{kJ}}{\text{kW-hr}}\right]$$

The same fuel counted by energy instead of by mass, so $HR = SFC \times Q_h$. Cross-check: $HR = 3600/e_t$ for the matching rung.

**Sample.** $BSFC = 0.248$ kg/kW-hr, $Q_h = 44{,}600$ kJ/kg.

$BHR = (0.2476)(44{,}600) = 11{,}043$ kJ/kW-hr
Check: $\dfrac{3600}{0.3260} = 11{,}043$

> [!success] Answer
> $BHR = 11{,}043$ kJ/kW-hr

---

## F44. Air consumption and air-fuel ratio

$$m_a = \frac{PV}{RT} \qquad \frac{A}{F} = \frac{m_a}{m_f} \qquad m_a + m_f = m_g$$

**Sample.** Intake $0.413$ m³/s at $101.325$ kPa and $300$ K, $m_f = 70$ kg/h.

$m_a = \dfrac{(101.325)(0.413)}{(0.287)(300)} = \dfrac{41.85}{86.10} = 0.4861$ kg/s $= 1750$ kg/h
$\dfrac{A}{F} = \dfrac{1750}{70} = 25$
$m_g = 0.4861 + 0.019444$

> [!success] Answer
> $A/F = 25$, $m_g = 0.5056$ kg/s

---

## F45. Piston speed

$$PS = 2LN$$

**Sample.** $L = 0.25$ m, $N = 20$ rev/s.

$PS = 2(0.25)(20)$

> [!success] Answer
> $PS = 10$ m/s

---

## F46. Generator synchronous speed

$$N = \frac{120f}{P}$$

$f$ in Hz, $P$ the number of poles, $N$ in rpm. Often given as a consistency check on the stated engine speed.

**Sample.** $f = 60$ Hz, $P = 6$ poles.

$N = \dfrac{120(60)}{6} = \dfrac{7200}{6}$

> [!success] Answer
> $N = 1200$ rpm, matching the engine speed above

---

## F47. Altitude derating

$$B = 29.92 - \frac{h}{1000} \qquad T = 520 - \frac{3.6h}{1000} \qquad P_e = P_s\left(\frac{B}{29.92}\right)\sqrt{\frac{T}{520}}$$

$h$ in **feet**. Thinner air means less oxygen per stroke, so less power. What stays constant: friction power, fuel injected per stroke, and the **volume** of air swallowed. What falls: air **density**, dragging indicated power with it, since $IP_1/IP_2 = \rho_1/\rho_2$. Apply the pressure factor alone, the temperature factor alone, or both multiplied.

**Sample.** A $2.5$ MW engine at $1981.2$ m, both effects.

$h = 1981.2(3.2808) = 6500$ ft
$B = 29.92 - \dfrac{6500}{1000} = 23.42$ inHg
$T = 520 - \dfrac{3.6(6500)}{1000} = 496.6\ °$R
$P_e = 2.5\left(\dfrac{23.42}{29.92}\right)\sqrt{\dfrac{496.6}{520}} = 2.5(0.7827)(0.9773)$

> [!success] Answer
> $P_e = 1.91$ MW

---

## F48. Derating by density ratio

$$\frac{IP_2}{IP_1} = \frac{\rho_2}{\rho_1} = \frac{P_2/T_2}{P_1/T_1}$$

The SI route when the problem gives pressure and temperature directly rather than an elevation.

**Sample.** A $500$ kW engine at $101.3$ kPa and $27\ °$C moved to $93$ kPa and $23\ °$C.

$\dfrac{\rho_2}{\rho_1} = \dfrac{93/296}{101.3/300} = \dfrac{0.31419}{0.33767} = 0.9305$
$BP_2 \approx 500(0.9305)$

> [!success] Answer
> $BP_2 \approx 465$ kW
> A stricter treatment holds $FP$ fixed and scales only $IP$: with $e_m = 0.85$, $IP_1 = 588$ kW and $FP = 88$ kW, so $IP_2 = 547$ kW and $BP_2 = 459$ kW. Either is defensible; state which assumption was used.

---

## F49. Cooling water heat loss

$$Q_{\text{cool}} = m_w C_p (t_2 - t_1)$$

**Sample.** $3$ kg/s of jacket water, $C_p = 4.187$ kJ/kg·°C, rise of $20\ °$C.

$Q_{\text{cool}} = (3)(4.187)(20)$

> [!success] Answer
> $Q_{\text{cool}} = 251.2$ kW, about $29\%$ of the $867.2$ kW fuel energy

---

## F50. Waste heat recovery boiler

$$m_g C_{pg}(t_1 - t_2) = m_s (h_s - h_f)$$

One energy balance: heat given up by the cooling exhaust equals heat absorbed raising steam. The same bookkeeping as a condenser balance, only the streams differ.

**Sample.** Exhaust $10$ kg/s at $950\ °$C ($C_{pg} = 1.0$) cooled to $250\ °$C; steam at $5$ MPa dry saturated ($h_g = 2794.3$ kJ/kg) from feedwater at $95\ °$C ($h_f = 397.96$ kJ/kg).

$Q = (10)(1.0)(950 - 250) = 7000$ kW
$m_s = \dfrac{7000}{2794.3 - 397.96} = \dfrac{7000}{2396.34}$

> [!success] Answer
> $m_s = 2.92$ kg/s $= 10{,}516$ kg/hr

---

## Typical diesel heat balance

| Destination | Share of fuel energy |
|---|---|
| Brake power (useful) | $34\%$ |
| Cooling water | $30\%$ |
| Exhaust gas | $26\%$ |
| Friction and radiation | $10\%$ |

Waste heat recovery is an attempt to claw back part of the $26\%$.

---

# Formula index

| # | Formula | Part |
|---|---|---|
| F1 | $\rho_a = P/R_aT_a$ | Chimney |
| F2 | $\rho_g = P/R_gT_g$ | Chimney |
| F3 | $h_w = (\rho_a - \rho_g)H$ | Chimney |
| F4 | $Z_w = 353H(1/T_a - 1/T_g)$ | Chimney |
| F5 | $H = h_w/(\rho_a - \rho_g)$ | Chimney |
| F6 | $h_g = h_w/\rho_g$ | Chimney |
| F7 | $V_t = \sqrt{2g(h_w/\rho_g)}$ | Chimney |
| F8 | $V_a = (0.30\text{–}0.50)V_t$ | Chimney |
| F9 | $m_g = m_f(A/F + 1)$ | Chimney |
| F10 | $Q_g = m_gR_gT_g/P = m_g/\rho_g$ | Chimney |
| F11 | $D = \sqrt{4Q_g/\pi V_a}$ | Chimney |
| F12 | $T_g/T_a = 2(m+1)/m$ | Chimney |
| F13 | $e_{ch} = (V_a^2/2g)/h_g$ | Chimney |
| F14 | $h_s = \gamma_w h_w/\gamma_a$ | Draft |
| F15 | $h_v = V_o^2/2g$, $h = h_s + h_v$ | Draft |
| F16 | $P_{air} = \gamma_a Q h = Q\Delta p$ | Draft |
| F17 | $P_{brake} = P_{air}/e_m$ | Draft |
| F18 | $e_s = e_m(h_s/h)$ | Draft |
| F19 | $Q \propto ND^3$, $\Delta p \propto \rho N^2D^2$, $P \propto \rho N^3D^5$ | Draft |
| F20 | $\Delta p = 9.81\Delta h_w$, ID fan power | Draft |
| F21 | $E = \sum(\text{load}\times\text{time})$, Avg $= E/\text{hrs}$ | Variable load |
| F22 | $DF = $ MD / connected load | Variable load |
| F23 | $LF = $ avg / MD | Variable load |
| F24 | $E = LF \times MD \times 8760$ | Variable load |
| F25 | Div.F $= \sum$MD / coincident MD | Variable load |
| F26 | Chained demand and diversity | Variable load |
| F27 | $PCF = $ kWh / (cap $\times$ 8760) | Variable load |
| F28 | $UF$, $PCF/UF = $ hrs / 8760 | Variable load |
| F29 | Utilization, operation, plant factors | Variable load |
| F30 | Reserve $= $ capacity $-$ MD | Variable load |
| F31 | $E_c = m_fQ_h$ | Diesel |
| F32 | $Q_h = 41{,}130 + 139.6(°API)$ | Diesel |
| F33 | $Q_h = 51{,}716 - 8793.8(SG)^2$ | Diesel |
| F34 | $NCV = GCV - Q_L$ | Diesel |
| F35 | $V_D$, two- and four-stroke | Diesel |
| F36 | $IP = IMEP \times V_D$ | Diesel |
| F37 | $BP = BMEP \times V_D = 2\pi TN$ | Diesel |
| F38 | $FP = IP - BP$ | Diesel |
| F39 | $EP = e_g BP$ | Diesel |
| F40 | $e_m = BP/IP$, $e_g = EP/BP$ | Diesel |
| F41 | $e_{ti}$, $e_{tb}$, $e_{tc}$ | Diesel |
| F42 | $SFC = m_f \times 3600 / \text{power}$ | Diesel |
| F43 | $HR = SFC \times Q_h = 3600/e_t$ | Diesel |
| F44 | $m_a = PV/RT$, $A/F$, $m_g = m_a + m_f$ | Diesel |
| F45 | $PS = 2LN$ | Diesel |
| F46 | $N = 120f/P$ | Diesel |
| F47 | Altitude derating, $B$ and $T$ lapse | Diesel |
| F48 | $IP_2/IP_1 = \rho_2/\rho_1$ | Diesel |
| F49 | $Q_{cool} = m_wC_p\Delta t$ | Diesel |
| F50 | $m_gC_{pg}\Delta t = m_s(h_s - h_f)$ | Diesel |

---

# Six-question recall check

1. What does $(\rho_a - \rho_g)H$ come out in, and what must you **not** do to it? *(kg/m², numerically mm of water; do not multiply by 9.81 to get mm.)*
2. Which velocity sizes the chimney, and where on a tapering chimney? *(Actual velocity, at the top, smallest diameter.)*
3. Which of the load factors comes out above 1, and why? *(Diversity factor; individual peaks miss each other.)*
4. $PCF$ and $UF$ share a numerator. What does their ratio give you? *(Hours operated over 8760.)*
5. Recite the power ladder and hang one efficiency on each gap. *(Fuel $\to IP \xrightarrow{-FP} BP \xrightarrow{\times e_g} EP$; $e_m = BP/IP$, $e_g = EP/BP$.)*
6. What stays constant when a diesel engine climbs to altitude? *(Friction power, fuel per stroke, air volume; density falls and drags $IP$ with it.)*
