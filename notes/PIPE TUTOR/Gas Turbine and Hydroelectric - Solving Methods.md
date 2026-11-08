---
type: method-sheet
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Gas turbine plants; Hydroelectric power plants"
status: unread
board-subject: PIPE
tags:
  - Gas-turbine-plants
  - Hydroelectric-power-plants
  - methods
---

# Gas Turbine and Hydroelectric - Solving Methods

> [!abstract] How to use this sheet
> - Find the line that matches **what the problem gives you**, then follow the arrows.
> - Each route names the worked example (WE) in [[Gas Turbine and Hydroelectric Power Plants - 3 Day Reading Pack]] that does it in full.
> - Practice: [[Gas Turbine and Hydroelectric - Drill Set]].

---

# Part 1. Gas turbine

## Step 0. Before any number

1. **Basis?** "constant specific heats" → cold air ($c_p = 1.005$, $k = 1.4$). "variation of specific heat" → air table (Table A-17).
2. **Is F/A given, or TIT ($T_3$)?** That decides how you get state 3.
3. **Fuel mass in the turbine flow?** If the problem says so, use $\dot m_g = \dot m_a(1 + F/A)$. If not, neglect it.
4. **Real machines?** If $e_C$, $e_T$ are given, every state after 1 gets a prime.
5. Sketch the T–s, number the states: 1, 2, 3, 4 (plus $x$, $y$ with a regenerator).

## Cold air, simple cycle

**Given $T_1$ and $r_p$ → find $T_2$ first.**

- $T_2 = T_1 r_p^{(k-1)/k}$
- Real compressor → $T_2' = T_1 + (T_2 - T_1)/e_C$
- Compressor work → $w_C' = c_p(T_2' - T_1)$

**Given $T_3$ (TIT) → find $T_4$.**

- $T_4 = T_3 / r_p^{(k-1)/k}$
- Real turbine → $T_4' = T_3 - e_T(T_3 - T_4)$
- Turbine work → $w_T' = c_p(T_3 - T_4')$

**Given F/A and $Q_h$ instead of $T_3$ → find $T_3$ from the heat.** *(WE1)*

- $q_A = (F/A)\,Q_h$ per kg air
- $T_3 = T_2' + q_A / c_p$ (use $T_2'$, the actual exit, when $e_C$ is given)
- Then go on to $T_4$ as above.

**Then always the same finish:**

1. $w_{\text{net}} = w_T' - w_C'$
2. $e_t = w_{\text{net}} / q_A$
3. BWR $= w_C'/w_T'$; work ratio $= 1 -$ BWR
4. Air rate $= 3600 / w_{\text{net}}$ (kg/kWh)
5. Heat rate $= 3600 / e$ (kJ/kWh)

**Given power output → find mass flow last.**

- $\dot m_a = \dot W_{\text{net}} / w_{\text{net}}$
- Fuel: $\dot m_f = \dot m_a (F/A)$ (× 3600 for kg/h)

**Given volume flow at the inlet → find mass flow first.** *(WE5)*

- $\dot m = P_1 \dot V_1 / (R T_1)$

**Ideal cycle only, and asked for efficiency → shortcut.**

- $e = 1 - 1/r_p^{(k-1)/k}$ (no temperatures needed)

## Air table, simple cycle

**Given $T_1$ → read $h_1$, $P_{r1}$. Given $r_p$ → find $P_{r2}$ first.** *(WE2)*

1. $P_{r2} = P_{r1} r_p$ → interpolate $h_2$ (show the two bracketing rows and $f$)
2. Real compressor → $h_2' = h_1 + (h_2 - h_1)/e_C$

**Given F/A → find $h_3$ from the combustor balance.** *(WE2, WE3)*

- $(1 + F/A)\,h_3 = h_2' + e_{cc}(F/A)Q_h$ (set $e_{cc} = 1$ if not given)
- Read $T_3$ and $P_{r3}$ at that $h_3$ (interpolate)

**Given TIT → read $h_3$, $P_{r3}$ directly.** *(WE5)*

**Given TIT and asked for F/A → rearrange the balance.**

- $F/A = (h_3 - h_2') / (e_{cc} Q_h - h_3)$

**Then the turbine:**

1. $P_{r4} = P_{r3}/r_p$ → interpolate $h_4$
2. Real turbine → $h_4' = h_3 - e_T(h_3 - h_4)$
3. $w_T' = (1 + F/A)(h_3 - h_4')$ if fuel included; else $h_3 - h_4'$
4. $w_C' = h_2' - h_1$
5. Finish as in the cold-air case.

> [!warning] F/A fixed and a worse compressor
> State 3 is found from the **actual** $h_2'$. A worse compressor **raises** $T_3$ (WE3). If TIT is fixed instead, it doesn't (WE6).

## Regenerator

**Given effectiveness $e_{rg}$ → find $T_x$ first.** *(WE4)*

1. Get $T_2'$ and $T_4'$ (the regenerator works between them)
2. $T_x = T_2' + e_{rg}(T_4' - T_2')$
3. $T_y = T_4' - (T_x - T_2')$
4. Heat from the fuel now starts at $x$: $q_{\text{air}} = c_p(T_3 - T_x)$
5. Combustor efficiency → $q_{\text{fuel}} = q_{\text{air}} / e_{cc}$
6. $e_t = w_{\text{net}} / q_{\text{fuel}}$ (work is **unchanged** by the regenerator)

**Air table version:** same steps with $h$; then read $T_x$, $T_y$ from $h_x$, $h_y$.

**Ideal regenerator, ideal cycle → shortcut.**

- $e = 1 - (T_1/T_3)\, r_p^{(k-1)/k}$

**Check first:** is $T_4' > T_2'$? If not, the regenerator can't help.

## Optimum pressure ratio

**Given $T_1$ and $T_3$, asked for max work → find $r_{p,\text{opt}}$.** *(WE B1)*

- $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]}$
- At that point $T_2 = T_4 = \sqrt{T_1 T_3}$

## Intercooling and reheating

**Given overall pressures → find $P_x$ first.**

- $P_x = \sqrt{P_1 P_2}$; each stage ratio $= \sqrt{r_p}$
- Perfect intercooling → each compression starts at $T_1$ again: $w_C = 2c_p(T_2 - T_1)$
- Reheat to $T_3$ → each expansion starts at $T_3$ again: $w_T = 2c_p(T_3 - T_4)$
- Heat added = combustor + reheater: $q_A = c_p(T_3 - T_2) + c_p(T_3 - T_4)$

## Closed cycle

**Same states as open cycle. Then:**

- $Q_A = \dot m c_p(T_3 - T_2')$
- $Q_R = \dot m c_p(T_4' - T_1)$
- $W_{\text{net}} = Q_A - Q_R$; $e = W_{\text{net}}/Q_A$

## Ericsson and Stirling

**Given $T_L$, $T_H$ → efficiency with ideal regenerator is Carnot.**

- $e = 1 - T_L/T_H$ (no ratios needed)

**Given a ratio → heat and work.** *(WE B3, B4)*

- Ericsson: pressure ratio $r_p$. Stirling: volume ratio $r$.
- $q_H = RT_H\ln(\text{ratio})$; $q_L = RT_L\ln(\text{ratio})$; $w = q_H - q_L$

**Asked without a regenerator → add the regenerator heat to $q_H$.**

- Ericsson: $+\,c_p(T_H - T_L)$
- Stirling: $+\,c_v(T_H - T_L)$

**Given a mass and a starting pressure (Stirling) → states.**

1. $V_1 = mRT_L/P_1$
2. $P_2 = P_1 r$ (isothermal)
3. $P_3 = P_2(T_H/T_L)$ (constant volume)
4. $P_4 = P_3/r$

## A gas that isn't air

**Given any two of $c_p$, $c_v$, $R$, $k$ → find the other two first.**

- $c_p - c_v = R$; $k = c_p/c_v$
- From $R$ and $k$: $c_v = R/(k - 1)$, $c_p = kR/(k - 1)$
- From molar mass: $R = 8.314/M$

**Then put each in its place:**

- $k$ → isentropic exponent $(k-1)/k$
- $c_p$ → constant-pressure heat and Brayton work
- $c_v$ → constant-volume heat
- $R$ → $PV = mRT$, $\dot m = P\dot V/RT$, isothermal $mRT\ln(\cdot)$

## Plant with fuel, generator and auxiliaries

**Given generator output $EP$ → work back to the shaft.**

1. Shaft net needed $= EP/e_g$
2. Add auxiliaries if they come off the shaft: $W_T' - W_C' - W_{\text{aux}} = EP/e_g$
3. $\dot m_a = (EP/e_g + W_{\text{aux}}) / w_{\text{net}}$
4. $Q_f = \dot m_f Q_h$
5. Thermal $e_t' = W_{\text{net}}'/Q_f$; overall $e_o = EP/Q_f$; NHR $= 3600/e_o$

**Given measured temperatures, asked for efficiencies → invert the definitions.**

- $e_C = (T_2 - T_1)/(T_2' - T_1)$ (find isentropic $T_2$ first)
- $e_T = (T_3 - T_4')/(T_3 - T_4)$ (find isentropic $T_4$ first)
- $e_{cc} = Q_{\text{air}}/Q_{\text{fuel}}$

## Combined cycle

**Given GT output and efficiency → find fuel heat, then the exhaust heat.** *(WE7)*

1. $\dot Q_f = \dot W_{GT}/e_{GT}$
2. HRSG: $\dot m_g c_p(T_{\text{in}} - T_{\text{stack}}) = \dot m_s(h_{\text{steam}} - h_{\text{feed}})$ → $\dot m_s$
3. Steam power $= \dot m_s[(h_{\text{steam}} - h_{\text{exit}}) - w_P]$
4. $e_{cc} = (\dot W_{GT} + \dot W_{ST})/\dot Q_f$

**Given only efficiencies → formula.**

- All rejected heat used: $e_{cc} = e_{GT} + e_{ST}(1 - e_{GT})$
- Partial recovery: $e_{cc} = e_{GT} + e_{ST}\,e_{HR}(1 - e_{GT})$

---

# Part 2. Hydroelectric

## Step 0. Before any number

1. **Which head?** Gross (elevations) → net (minus friction) → utilized (inside the runner).
2. **Which efficiencies?** Penstock $e_p$ → turbine $e_t$ → generator $e_g$. "Overall" may mean $e_t e_g$ (net-head basis) or $e_p e_t e_g$ (gross-head basis): read the problem.
3. **Units:** SI → $\gamma = 9.81$ kN/m³, power in kW. English → $\gamma = 62.4$ lb/ft³, divide by 550 for hp.

## The main chain

**Given HWE and TWE → find gross head first.**

- $h_g = \text{HWE} - \text{TWE}$

**Given friction as a % of gross → net head directly.**

- $h = h_g(1 - \%)$

**Given $f$, $L$, $D$, $Q$ → find velocity, then friction loss.** *(MH1)*

- $v = Q/(\pi D^2/4)$
- $f$ about 0.02 (Darcy) → $h_f = fLv^2/(2gD)$
- $f$ about 0.005 (Fanning) → Morse $h_f = 2fLv^2/(gD)$
- $h = h_g - h_f$; $e_p = h/h_g$

**Then power, always in this order:**

1. $WP = \gamma Q h$
2. $BP = WP \times e_t$
3. $EP = BP \times e_g$
4. From gross head in one line: $EP = \gamma Q h_g\, e_p e_t e_g$

**Given power and head, asked for flow → run the chain backwards.** *(WE9)*

- $Q = P/(\gamma h\, e)$, with $e$ the efficiency that links $P$ to the water power

## Head measured at the turbine

**Given pressure and velocity at a Pelton nozzle → impulse head.**

- $h = p/\gamma + v^2/2g$ (the wheel's height above tailwater does **not** count)

**Given pressure at a Francis/Kaplan casing, height above tailrace, velocities → reaction head.** *(WE8)*

- $h = p/\gamma + z + (V_A^2 - V_B^2)/2g$
- $V_B$ not given → take it as zero
- Diameters given instead of velocities → $V = Q/(\pi D^2/4)$ first

## Flow through a gate or nozzle

**Given depth to the gate and opening area → velocity first.**

- $v = C_v\sqrt{2gh_{gL}}$, then $Q = Av$

**Given a nozzle head → jet velocity.** *(WE9)*

- $V_j = C_v\sqrt{2gh}$; flow per jet $= (\pi d^2/4)V_j$
- Jets $= Q_{\text{total}}/q_{\text{jet}}$ → **round up**

## The three efficiencies inside the turbine

**Given hydraulic and overall efficiency, no leakage → mechanical.** *(WE8)*

- $e_m = e_o/(e_h e_v)$, with $e_v = 1$

**Given leakage $Q_L$ → volumetric first.**

- $e_v = (Q - Q_L)/Q$

**Given friction power in kW → blade power first.**

- Blade power $= \gamma (Q - Q_L) h_u$, with $h_u = e_h h$
- $BP = $ blade power $- FP$; $e_m = BP/$blade power
- Check: $e_o = e_h e_m e_v = BP/WP$

## Speed

**Given poles and frequency → speed.**

- $N = 120f/P$ (60 Hz in the Philippines; poles always even)

**Given a target speed → pick poles, then recompute speed.**

- $P = 120f/N$ → round to an **even** number → new $N$

**Given speed ratio $\phi$ and speed → wheel diameter.** *(WE9)*

- $V_p = \phi\sqrt{2gh}$
- $D = V_p/(\pi N)$ with $N$ in **rev/s** (rpm ÷ 60)

## Specific speed

**First decide the units.** *(WE10)*

- English: $N_s = N\sqrt{\text{hp}}/h^{5/4}$ (rpm, hp, ft)
- SI inputs, English value: $N_s = 0.2623\,N\sqrt{\text{kW}}/h^{5/4}$
- Metric value $\approx 3.81 \times$ English
- A Francis with $N_s = 28$? That only fits **English** units.

**Given $N_s$, $N$, $h$ and total power, asked for number of units → power per unit first.**

1. Total $P = \gamma Q h\, e_o$
2. $\sqrt{P_1} = N_s h^{5/4}/(0.2623 N)$ → $P_1$
3. Units $= P/P_1$ → round to the nearest sensible whole number
4. Always use the power of **one unit** in $N_s$

## Reservoir, river and storage

**Given energy delivered and reservoir area → drop in level.** *(WE11)*

1. Energy from water $= E_{\text{out}}/e_o$ (kWh × 3.6 × 10⁶ → J)
2. $V = E/(\rho g h)$
3. $\Delta y = V/A$

**Given a stream area and velocity, no head → kinetic power.** *(WE12)*

- $P = \tfrac12\rho A v^3$ (W); efficiency $= EP/P$; must be under 59.3 % (Betz)

**Given monthly volumes → flows, then mean flow.** *(WE13)*

1. $Q = V/(30 \times 24 \times 3600)$ for each month
2. Mean $= $ total volume / 12 months / seconds per month
3. Flow duration: sort high → low; rank $k$ is equalled or exceeded $k/12 \times 100\,\%$ of the time
4. Firm power = power at the **lowest** flow (100 % of the time)

**Given pumped storage data → generating and pumping separately.**

- Generating: $E = \rho g V h\, e_{tg}$ (head minus losses)
- Pumping: $E = \rho g V h / e_{pm}$ (head plus losses)
- Round trip $= E_{\text{gen}}/E_{\text{pump}}$ (about 70 to 80 %)
