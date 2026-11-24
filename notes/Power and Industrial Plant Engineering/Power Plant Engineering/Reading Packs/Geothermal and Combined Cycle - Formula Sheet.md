---
type: formula-sheet
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Geothermal and Combined Cycle Power Plants"
drill: formula-sheet
companion: "Geothermal and Combined Cycle - 2 Day Study Pack"
board-subject: PIPE
tags:
  - ME414
  - geothermal
  - combined-cycle
  - formula-sheet
semester: 4th Year - 1st Semester
---
# Geothermal and Combined Cycle - Formula Sheet

> [!abstract] How to read this sheet
> - One formula per line. Multiplication is written as `*`.
> - **State numbers belong to their section.** Each section opens with its own state table, and a state number means only what that table says.
> - Every symbol is defined in the key at the end of its section.
> - Items marked **(related)** are not in the Lesson 7 or 8 handouts but come up in board problems built on these plants.
> - Follows Mallare's conventions (Deck 7).

**Contents**
1. Steam-table basics
2. Device efficiencies and the power chain
3. Geothermal: single-flash and dry-steam plants
4. Geothermal: condensers and wells
5. Geothermal: double-flash (related) and binary plants
6. Gas turbine (Brayton cycle)
7. Steam turbine (Rankine cycle)
8. Combined cycle: linking the two cycles
9. Binary vapor (mercury-steam) cycle
10. Cogeneration
11. Plant numbers to remember

---

## 1. Steam-table basics

**Wet mixture at quality $x$**

$h = h_f + x * h_{fg}$

$s = s_f + x * s_{fg}$

$v = v_f + x * v_{fg}$

**Quality from a known property**

$x = (h - h_f) / h_{fg}$

$x = (s - s_f) / s_{fg}$

**Linear interpolation between two table rows**

$f = (X - X_{lo}) / (X_{hi} - X_{lo})$

$Y = Y_{lo} + f * (Y_{hi} - Y_{lo})$

**Compressed liquid (Mallare convention)**

$h \approx h_f$ at the liquid's temperature (never at its pressure)

**Pressure conversions**

$P_{abs} = P_{atm} - P_{vac}$

$P_{abs} = P_{gauge} + P_{atm}$

$1\ \text{mmHg} = 101.325 / 760\ \text{kPa} = 0.13332\ \text{kPa}$

$1\ \text{bar} = 100\ \text{kPa}$

$1\ \text{MPa} = 1000\ \text{kPa}$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $h$, $s$, $v$ | Specific enthalpy, entropy, volume of the state | kJ/kg, kJ/kg·K, m³/kg |
| $h_f$, $s_f$, $v_f$ | Saturated-liquid values at the state's pressure or temperature | same |
| $h_g$, $s_g$ | Saturated-vapor values | kJ/kg, kJ/kg·K |
| $h_{fg}$, $s_{fg}$, $v_{fg}$ | $h_g - h_f$, $s_g - s_f$, $v_g - v_f$ | same |
| $x$ | Quality: mass fraction of vapor in a wet mixture | – |
| $X$ | Value you are looking up at (pressure or temperature) | kPa or °C |
| $X_{lo}$, $X_{hi}$ | Table rows just below and just above $X$ | kPa or °C |
| $Y_{lo}$, $Y_{hi}$ | Property values in those rows | as tabulated |
| $Y$ | Interpolated property at $X$ | as tabulated |
| $f$ | Interpolation factor | – |
| $P_{abs}$, $P_{atm}$, $P_{vac}$, $P_{gauge}$ | Absolute, atmospheric, vacuum, gauge pressure | kPa or mmHg |

---

## 2. Device efficiencies and the power chain

**Turbine (any working fluid)**

$e_t = (h_{in} - h_{out}') / (h_{in} - h_{out})$

$h_{out}' = h_{in} - e_t * (h_{in} - h_{out})$

**Compressor**

$e_C = (h_{out} - h_{in}) / (h_{out}' - h_{in})$

$h_{out}' = h_{in} + (h_{out} - h_{in}) / e_C$

**Pump**

$w_P = v_f * (P_{out} - P_{in}) / e_P$

$h_{out}' = h_{in} + w_P$

**Turbine shaft to generator terminals**

$e_m = 1 - \text{mechanical loss fraction}$

$BP = e_m * W_T'$

$EP = e_g * BP$

$e_{me} = e_m * e_g$

$EP = e_{me} * W_T'$

$W_T' = EP / e_{me}$

**Heat rate and steam rate (related)**

$HR = 3600 / e$

$SR = 3600 / w_{net}$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $h_{in}$ | Enthalpy entering the device | kJ/kg |
| $h_{out}$ | Ideal (isentropic) exit enthalpy | kJ/kg |
| $h_{out}'$ | Actual exit enthalpy | kJ/kg |
| $e_t$ | Turbine isentropic efficiency | – |
| $e_C$ | Compressor isentropic efficiency | – |
| $e_P$ | Pump isentropic efficiency | – |
| $w_P$ | Actual pump work per kg | kJ/kg |
| $v_f$ | Specific volume of the liquid entering the pump | m³/kg |
| $P_{in}$, $P_{out}$ | Pump inlet and outlet pressures | kPa |
| $W_T'$ | Actual turbine power | kW |
| $BP$ | Brake (shaft) power | kW |
| $EP$ | Electric power at the generator terminals | kW |
| $e_m$ | Mechanical efficiency | – |
| $e_g$ | Generator efficiency | – |
| $e_{me}$ | Mechanical-electrical efficiency | – |
| $HR$ | Heat rate | kJ/kW·h |
| $e$ | Efficiency of the plant or cycle, as a decimal | – |
| $SR$ | Steam rate | kg/kW·h |
| $w_{net}$ | Net work per kg of steam | kJ/kg |

---

## 3. Geothermal: single-flash and dry-steam plants

**States**

| State | Where | What it is |
|---|---|---|
| 1 | Production well | Hot water at $T_1$, flow $\dot m_g$ |
| 2 | After the throttle valve | Wet mixture at flash pressure $P_2$ |
| 3 | Turbine inlet | Saturated vapor at $P_2$, flow $\dot m_s$ |
| 4 | Turbine exit | Wet mixture at condenser pressure $P_4$ (ideal $h_4$, actual $h_4'$) |
| 5 | Condenser exit | Saturated liquid at $P_4$ |
| 6 | Separator water outlet | Saturated liquid at $P_2$, flow $\dot m_b$ |

**1. Well water (Mallare convention)**

$h_1 = h_f$ at $T_1$

**1 to 2. Throttling**

$h_2 = h_1$

$x_2 = (h_1 - h_{f2}) / h_{fg2}$

**2 to 3 and 6. Separator**

$\dot m_s = x_2 * \dot m_g$

$\dot m_b = (1 - x_2) * \dot m_g$

$\dot m_g = \dot m_s / x_2$

$h_3 = h_g$ at $P_2$

$s_3 = s_g$ at $P_2$

$h_6 = h_f$ at $P_2$

**3 to 4. Turbine**

$x_4 = (s_3 - s_{f4}) / s_{fg4}$

$h_4 = h_{f4} + x_4 * h_{fg4}$

$W_T = \dot m_s * (h_3 - h_4)$

$W_T' = \dot m_s * (h_3 - h_4) * e_t$

$h_4' = h_3 - e_t * (h_3 - h_4)$

**Efficiencies (Mallare: based on all the well water)**

$e_{th}' = W_T' / (\dot m_g * h_1)$

$e_{overall} = EP / (\dot m_g * h_1)$

**Dry-steam plant (no separator)**

$\dot m_s = \dot m_g$

$h_3 = h$ of the well steam at its $P$ and $T$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $T_1$ | Well-water temperature | °C |
| $\dot m_g$ | Mass flow of groundwater (well water) | kg/s |
| $\dot m_s$ | Mass flow of steam to the turbine | kg/s |
| $\dot m_b$ | Mass flow of separated brine to the injection well | kg/s |
| $h_1$ … $h_6$ | Enthalpy at states 1 to 6 | kJ/kg |
| $h_{f2}$, $h_{fg2}$ | $h_f$ and $h_{fg}$ at the flash pressure $P_2$ | kJ/kg |
| $x_2$ | Quality after throttling = steam fraction of the well water | – |
| $s_3$ | Turbine-inlet entropy | kJ/kg·K |
| $h_{f4}$, $h_{fg4}$, $s_{f4}$, $s_{fg4}$ | Saturation values at the condenser pressure $P_4$ | kJ/kg, kJ/kg·K |
| $x_4$ | Quality at the end of isentropic expansion | – |
| $h_4$ | Ideal (isentropic) turbine-exit enthalpy | kJ/kg |
| $h_4'$ | Actual turbine-exit enthalpy | kJ/kg |
| $W_T$ | Ideal turbine power | kW |
| $W_T'$ | Actual turbine power | kW |
| $e_t$ | Turbine efficiency | – |
| $EP$ | Electric power | kW |
| $e_{th}'$ | Thermal efficiency, turbine-output basis | – |
| $e_{overall}$ | Overall efficiency, electric-output basis | – |

---

## 4. Geothermal: condensers and wells

**Surface condenser** (states as in Section 3)

$Q_R = \dot m_s * (h_4' - h_5)$

$Q_R = \dot m_w * c_{pw} * (t_{w2} - t_{w1})$

$\dot m_w = Q_R / [c_{pw} * (t_{w2} - t_{w1})]$

$\dot V_w = \dot m_w / \rho_w$

**Direct-contact condenser (related)**

$\dot m_s * h_4' + \dot m_w * h_{w1} = (\dot m_s + \dot m_w) * h_5$

$\dot m_w = \dot m_s * (h_4' - h_5) / (h_5 - h_{w1})$

**Number of production wells** (always round up)

$\dot m_{well} = (\text{flow per well in kg/h}) / 3600$

$n = \dot m_g / \dot m_{well}$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $Q_R$ | Heat rejected in the condenser | kW |
| $h_5$ | Condensate enthalpy at the condenser exit ($h_f$ at $P_4$) | kJ/kg |
| $\dot m_w$ | Cooling-water mass flow | kg/s |
| $c_{pw}$ | Specific heat of water, 4.187 | kJ/kg·°C |
| $t_{w1}$, $t_{w2}$ | Cooling-water inlet and outlet temperatures | °C |
| $h_{w1}$ | Cooling-water inlet enthalpy ($h_f$ at $t_{w1}$) | kJ/kg |
| $\dot V_w$ | Cooling-water volume flow | m³/s |
| $\rho_w$ | Density of water, 1000 | kg/m³ |
| $\dot m_{well}$ | Flow from one well | kg/s |
| $n$ | Number of wells | – |

---

## 5. Geothermal: double-flash (related) and binary plants

**Double-flash: second flash of the separator brine (related)**

$x_{fl} = (h_6 - h_{f,fl}) / h_{fg,fl}$

$\dot m_{s2} = x_{fl} * \dot m_b$

$W_T = \dot m_s * (h_3 - h_4) + \dot m_{s2} * (h_{g,fl} - h_4)$ (ideal, both exhausting to $P_4$)

**Binary plant states** (secondary working fluid, e.g. isobutane)

| State | Where |
|---|---|
| 1 | Turbine inlet (vaporizer exit) |
| 2 | Turbine exit |
| 3 | Condenser exit (pump inlet) |
| 4 | Pump exit (vaporizer inlet) |

**Binary plant**

$Q_{in} = \dot m_{geo} * (h_{w,in} - h_{w,out})$

$h_{w,in} = h_f$ at $t_{geo,in}$

$h_{w,out} = h_f$ at $t_{geo,out}$

$\dot m_{wf} = Q_{in} / (h_1 - h_4)$

$W_T = \dot m_{wf} * (h_1 - h_2)$

$W_P = \dot m_{wf} * (h_4 - h_3)$

$W_{fan} = (\text{fan fraction}) * W_T$

$W_{net} = W_T - W_P - W_{fan}$

$e_{th} = W_{net} / Q_{in}$

$Q_{in} = \dot m_{geo} * c_{p,geo} * (t_{geo,in} - t_{geo,out})$ (alternative when $c_p$ is given)

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $x_{fl}$ | Quality after the brine is flashed in the flasher | – |
| $h_6$ | Separator brine enthalpy ($h_f$ at the first flash pressure) | kJ/kg |
| $h_{f,fl}$, $h_{fg,fl}$, $h_{g,fl}$ | Saturation values at the flasher pressure | kJ/kg |
| $\dot m_{s2}$ | Low-pressure steam from the flasher | kg/s |
| $Q_{in}$ | Heat taken from the geothermal water | kW |
| $\dot m_{geo}$ | Geothermal water flow through the vaporizer | kg/s |
| $h_{w,in}$, $h_{w,out}$ | Geothermal water enthalpy in and out | kJ/kg |
| $t_{geo,in}$, $t_{geo,out}$ | Geothermal water temperature in and out | °C |
| $c_{p,geo}$ | Specific heat of the geothermal water | kJ/kg·°C |
| $\dot m_{wf}$ | Working-fluid mass flow | kg/s |
| $h_1$ … $h_4$ | Working-fluid enthalpy at binary states 1 to 4 (given in the problem) | kJ/kg |
| $W_T$, $W_P$, $W_{fan}$ | Turbine, pump, and fan power | kW |
| $W_{net}$ | Net power | kW |
| $e_{th}$ | Thermal efficiency of the binary cycle | – |

---

## 6. Gas turbine (Brayton cycle)

**States**

| State | Where |
|---|---|
| 1 | Compressor inlet |
| 2 | Compressor exit (ideal 2s) |
| 3 | Gas-turbine inlet (combustor exit) |
| 4 | Gas-turbine exit (ideal 4s) |
| 5 | Gas leaving the HRSG (combined cycle only) |
| x | Air leaving the regenerator (regenerative cycle only) |

**Pressure ratio**

$r_p = P_2 / P_1$

$P_3 = P_2$ and $P_4 = P_1$ (no pressure losses)

**Air table (variable specific heats)**

$P_{r2s} = r_p * P_{r1}$

$P_{r4s} = P_{r3} / r_p$

$h_2 = h_1 + (h_{2s} - h_1) / e_C$

$h_4 = h_3 - e_T * (h_3 - h_{4s})$

$w_C = h_2 - h_1$

$w_T = h_3 - h_4$

$w_{net,gas} = w_T - w_C$

$q_{in} = h_3 - h_2$

**Cold-air standard (only when $c_p$ and $k$ are given)**

$T_{2s} = T_1 * r_p^{(k-1)/k}$

$T_{4s} = T_3 / r_p^{(k-1)/k}$

$T_2 = T_1 + (T_{2s} - T_1) / e_C$

$T_4 = T_3 - e_T * (T_3 - T_{4s})$

$w_C = c_p * (T_2 - T_1)$

$w_T = c_p * (T_3 - T_4)$

$q_{in} = c_p * (T_3 - T_2)$

**Cycle performance**

$e_{gas} = w_{net,gas} / q_{in}$

$e_{Brayton,ideal} = 1 - 1 / r_p^{(k-1)/k}$

$r_{bw} = w_C / w_T$

$W_{GT} = \dot m_a * w_{net,gas}$

$Q_{in} = \dot m_a * q_{in}$

**Fuel (related)**

$Q_{in} = \dot m_f * HV$

$\dot m_{gas} = \dot m_a + \dot m_f$

$A/F = \dot m_a / \dot m_f$

**Regenerator (related)**

$\varepsilon_{reg} = (h_x - h_2) / (h_4 - h_2)$

$q_{in} = h_3 - h_x$

**Maximum net work, cold-air ideal (related)**

$r_{p,opt} = (T_3 / T_1)^{k / [2 * (k-1)]}$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $P_1$ … $P_4$ | Pressure at gas states 1 to 4 | kPa |
| $r_p$ | Compressor pressure ratio | – |
| $P_{r1}$, $P_{r3}$, $P_{r2s}$, $P_{r4s}$ | Relative pressure of air at that state (air table, Table A-17) | – |
| $h_1$ … $h_5$, $h_{2s}$, $h_{4s}$, $h_x$ | Air enthalpy at gas states (air table) | kJ/kg |
| $T_1$ … $T_4$, $T_{2s}$, $T_{4s}$ | Absolute air temperature at gas states | K |
| $c_p$ | Specific heat of air at constant pressure | kJ/kg·K |
| $k$ | Specific heat ratio of air | – |
| $e_C$ | Compressor isentropic efficiency | – |
| $e_T$ | Gas-turbine isentropic efficiency | – |
| $w_C$ | Compressor work per kg of air | kJ/kg |
| $w_T$ | Gas-turbine work per kg of air | kJ/kg |
| $w_{net,gas}$ | Net gas-cycle work per kg of air | kJ/kg |
| $q_{in}$ | Heat added per kg of air | kJ/kg |
| $e_{gas}$ | Gas-cycle thermal efficiency | – |
| $e_{Brayton,ideal}$ | Ideal (cold-air) Brayton efficiency | – |
| $r_{bw}$ | Back work ratio | – |
| $\dot m_a$ | Air mass flow | kg/s |
| $W_{GT}$ | Net gas-turbine power | kW |
| $Q_{in}$ | Heat added in the combustor | kW |
| $\dot m_f$ | Fuel mass flow | kg/s |
| $HV$ | Heating value of the fuel | kJ/kg |
| $\dot m_{gas}$ | Mass flow of combustion gas | kg/s |
| $A/F$ | Air-fuel ratio | kg air/kg fuel |
| $\varepsilon_{reg}$ | Regenerator effectiveness | – |
| $r_{p,opt}$ | Pressure ratio for maximum net work | – |

---

## 7. Steam turbine (Rankine cycle)

**States**

| State | Where |
|---|---|
| A | Steam-turbine inlet (boiler or HRSG exit) |
| B | Steam-turbine exit (ideal Bs) |
| C | Condenser exit, saturated liquid (pump inlet) |
| D | Pump exit (boiler or HRSG inlet) |

**Turbine**

$x_{Bs} = (s_A - s_{f,B}) / s_{fg,B}$

$h_{Bs} = h_{f,B} + x_{Bs} * h_{fg,B}$

$w_{ST} = e_{ST} * (h_A - h_{Bs})$

$h_B = h_A - w_{ST}$

**Pump**

$h_C = h_f$ at the condenser pressure

$w_P = v_{f,C} * (P_D - P_C) / e_P$

$h_D = h_C + w_P$

**Cycle**

$w_{net,steam} = w_{ST} - w_P$

$q_{in,steam} = h_A - h_D$

$q_{out,steam} = h_B - h_C$

$e_{steam} = w_{net,steam} / q_{in,steam}$

$W_{ST} = \dot m_s * w_{net,steam}$

**Reheat (related)**

$q_{in,steam} = (h_A - h_D) + (h_F - h_E)$

$w_{ST} = (h_A - h_E) + (h_F - h_B)$

**Open feedwater heater (related)**

$y = (h_{fw,out} - h_{fw,in}) / (h_{ext} - h_{fw,in})$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $h_A$ … $h_D$, $h_{Bs}$ | Steam enthalpy at steam states | kJ/kg |
| $s_A$ | Steam-turbine inlet entropy | kJ/kg·K |
| $h_{f,B}$, $h_{fg,B}$, $s_{f,B}$, $s_{fg,B}$ | Saturation values at the condenser pressure | kJ/kg, kJ/kg·K |
| $x_{Bs}$ | Quality at the end of isentropic expansion | – |
| $e_{ST}$ | Steam-turbine isentropic efficiency | – |
| $e_P$ | Pump isentropic efficiency | – |
| $w_{ST}$ | Steam-turbine work per kg of steam | kJ/kg |
| $w_P$ | Pump work per kg of steam | kJ/kg |
| $v_{f,C}$ | Specific volume of the condensate at the pump inlet | m³/kg |
| $P_C$, $P_D$ | Pump inlet and outlet pressures | kPa |
| $w_{net,steam}$ | Net steam-cycle work per kg of steam | kJ/kg |
| $q_{in,steam}$ | Heat added per kg of steam | kJ/kg |
| $q_{out,steam}$ | Heat rejected per kg of steam | kJ/kg |
| $e_{steam}$ | Steam-cycle thermal efficiency | – |
| $\dot m_s$ | Steam mass flow | kg/s |
| $W_{ST}$ | Net steam-cycle power | kW |
| $h_E$ | High-pressure turbine exit, reheater inlet | kJ/kg |
| $h_F$ | Reheater exit, low-pressure turbine inlet | kJ/kg |
| $y$ | Fraction of steam extracted to the feedwater heater | kg/kg steam |
| $h_{ext}$ | Enthalpy of the extracted steam | kJ/kg |
| $h_{fw,in}$, $h_{fw,out}$ | Feedwater enthalpy entering and leaving the heater | kJ/kg |

---

## 8. Combined cycle: linking the two cycles

Uses the gas states of Section 6 and the steam states of Section 7.

**HRSG energy balance (the link)**

$\dot m_a * (h_4 - h_5) = \dot m_s * (h_A - h_D)$

$\dot m_s / \dot m_a = (h_4 - h_5) / (h_A - h_D)$

$\dot m_s / \dot m_a = c_p * (T_4 - T_5) / (h_A - h_D)$ (cold-air standard)

**Net power and flows**

$W_{net} = \dot m_a * w_{net,gas} + \dot m_s * w_{net,steam}$

$W_{net} = \dot m_a * [w_{net,gas} + (\dot m_s / \dot m_a) * w_{net,steam}]$

$\dot m_a = W_{net} / [w_{net,gas} + (\dot m_s / \dot m_a) * w_{net,steam}]$

**Combined efficiency** (heat from outside only)

$Q_{in} = \dot m_a * (h_3 - h_2)$

$e_{cc} = W_{net} / Q_{in}$

**Cycles in series**

$e_{cc} = e_1 + e_2 - e_1 * e_2$ (all rejected heat passed on)

$e_{cc} = e_1 + e_2 * e_{HR} * (1 - e_1)$ (only a fraction recovered)

$e_{cc} = 1 - (1 - e_1) * (1 - e_2) * (1 - e_3)$ (three cycles, all heat passed on)

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $h_4$, $h_5$ | Gas enthalpy entering and leaving the HRSG | kJ/kg |
| $T_4$, $T_5$ | Gas temperature entering and leaving the HRSG | K |
| $h_A$, $h_D$ | Steam enthalpy leaving and entering the HRSG | kJ/kg |
| $\dot m_a$, $\dot m_s$ | Air and steam mass flows | kg/s |
| $W_{net}$ | Total net power of the plant | kW |
| $Q_{in}$ | Heat added from outside (combustor) | kW |
| $e_{cc}$ | Combined-cycle efficiency | – |
| $e_1$, $e_2$, $e_3$ | Efficiencies of the first (topping), second, and third cycles | – |
| $e_{HR}$ | Fraction of the topping cycle's rejected heat that is recovered | – |

---

## 9. Binary vapor (mercury-steam) cycle

**Mercury states**

| State | Where |
|---|---|
| a | Mercury-turbine inlet (saturated vapor) |
| b | Mercury-turbine exit (ideal bs) |
| c | Mercury condenser exit, saturated liquid |
| d | Mercury pump exit |

Steam states 1 to 4 of this section: 1 steam-turbine inlet, 2 steam-turbine exit, 3 condenser exit, 4 pump exit.

**Mercury cycle**

$x_{bs} = (s_a - s_{f,b}) / (s_{g,b} - s_{f,b})$

$h_{bs} = h_{f,b} + x_{bs} * (h_{g,b} - h_{f,b})$

$h_b = h_a - e_{T,Hg} * (h_a - h_{bs})$

$h_c = h_f$ at the mercury condenser pressure

$w_{P,Hg} = v_{f,c} * (P_d - P_c)$

$h_d = h_c + w_{P,Hg}$

**Link: mercury condenser = water evaporator**

$m * (h_b - h_c) = h_{fg,steam}$

$m = h_{fg,steam} / (h_b - h_c)$

**Heat supplied per kg of water**

$q_{Hg} = m * (h_a - h_d)$

$q_{econ} = h_{f,steam} - h_4$

$q_{SH} = h_1 - h_{g,steam}$

$q_{in} = q_{Hg} + q_{econ} + q_{SH}$

**Work per kg of water**

$w_{T,Hg} = m * (h_a - h_b)$

$w_{T,steam} = h_1 - h_2$

$w_{pumps} = m * w_{P,Hg} + (h_4 - h_3)$

$w_{net} = w_{T,Hg} + w_{T,steam} - w_{pumps}$

$e_{cc} = w_{net} / q_{in}$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $h_a$, $h_b$, $h_{bs}$, $h_c$, $h_d$ | Mercury enthalpy at mercury states | kJ/kg |
| $s_a$ | Mercury-turbine inlet entropy | kJ/kg·K |
| $h_{f,b}$, $h_{g,b}$, $s_{f,b}$, $s_{g,b}$ | Mercury saturation values at the condensing pressure | kJ/kg, kJ/kg·K |
| $x_{bs}$ | Mercury quality after isentropic expansion | – |
| $e_{T,Hg}$ | Mercury-turbine efficiency (1 if ideal) | – |
| $v_{f,c}$ | Specific volume of liquid mercury at the pump inlet | m³/kg |
| $P_c$, $P_d$ | Mercury pump inlet and outlet pressures | kPa |
| $w_{P,Hg}$ | Mercury pump work per kg of mercury | kJ/kg |
| $m$ | Mass of mercury circulated per kg of water | kg/kg |
| $h_{fg,steam}$, $h_{f,steam}$, $h_{g,steam}$ | Water saturation values at the steam boiler pressure | kJ/kg |
| $h_1$ … $h_4$ | Steam enthalpy at this section's steam states | kJ/kg |
| $q_{Hg}$ | Heat to the mercury boiler, per kg of water | kJ |
| $q_{econ}$ | Economizer heat (feedwater to saturated liquid), per kg of water | kJ |
| $q_{SH}$ | Superheater heat, per kg of water | kJ |
| $q_{in}$ | Total heat supplied, per kg of water | kJ |
| $w_{T,Hg}$, $w_{T,steam}$ | Mercury and steam turbine work, per kg of water | kJ |
| $w_{pumps}$ | Total pump work, per kg of water | kJ |
| $w_{net}$ | Net work, per kg of water | kJ |
| $e_{cc}$ | Combined efficiency | – |

---

## 10. Cogeneration

**Process heat**

$Q_p = \dot m_p * (h_{ext} - h_{ret})$

**Mixing of return streams** (adiabatic mixing chamber)

$h_{mix} = (\dot m_1 * h_{m1} + \dot m_2 * h_{m2}) / (\dot m_1 + \dot m_2)$

**Turbine with extraction (ideal)**

$W_T = \dot m * (h_{in} - h_{ext}) + (\dot m - \dot m_p) * (h_{ext} - h_{exh})$

**Plant figures**

$Q_{in} = \dot m * (h_{in} - h_{fw})$

$\varepsilon_u = (W_{net} + Q_p) / Q_{in}$

$PHR = W_{net} / Q_p$ (power-to-heat ratio, related)

**Steam-to-refrigerant (R-12) binary link (Lesson 8, Problem 3)**

$Q_{HX} = \dot m_{HX} * (h_{ext} - h_{HX,out})$

$\dot m_R = Q_{HX} / (h_{R1} - h_{R4})$

$W_{net,R} = \dot m_R * [(h_{R1} - h_{R2}) - (h_{R4} - h_{R3})]$

**Key**

| Symbol | Meaning | Unit |
|---|---|---|
| $Q_p$ | Heat delivered to the process | kW |
| $\dot m_p$ | Steam flow extracted to the process | kg/s |
| $h_{ext}$ | Enthalpy of the extracted steam | kJ/kg |
| $h_{ret}$ | Enthalpy of the process return (condensate) | kJ/kg |
| $\dot m_1$, $\dot m_2$ | Mass flows of the two streams entering the mixing chamber | kg/s |
| $h_{m1}$, $h_{m2}$ | Enthalpies of those two streams | kJ/kg |
| $h_{mix}$ | Enthalpy of the mixed stream | kJ/kg |
| $\dot m$ | Total steam flow through the turbine inlet | kg/s |
| $h_{in}$ | Turbine-inlet enthalpy | kJ/kg |
| $h_{exh}$ | Turbine-exhaust enthalpy | kJ/kg |
| $h_{fw}$ | Feedwater enthalpy entering the steam generator | kJ/kg |
| $W_T$ | Turbine power | kW |
| $W_{net}$ | Net power (turbines minus pumps) | kW |
| $Q_{in}$ | Heat added in the steam generator | kW |
| $\varepsilon_u$ | Utilization factor | – |
| $PHR$ | Power-to-heat ratio | – |
| $Q_{HX}$ | Heat passed from steam to the refrigerant | kW |
| $\dot m_{HX}$ | Steam flow condensing in that heat exchanger | kg/s |
| $h_{HX,out}$ | Steam-side exit enthalpy of that heat exchanger | kJ/kg |
| $\dot m_R$ | Refrigerant mass flow | kg/s |
| $h_{R1}$ … $h_{R4}$ | Refrigerant enthalpy: turbine inlet, turbine exit, condenser exit, pump exit | kJ/kg |
| $W_{net,R}$ | Net power of the refrigerant cycle | kW |

---

## 11. Plant numbers to remember

| Item | Value |
|---|---|
| Geothermal reservoir temperature | 80 to 350 °C |
| Water or steam temperature for most power plants | above 180 °C |
| Extra power from double flash | 15 to 25 % |
| Steam temperature limit (why topping cycles exist) | about 600 °C |
| Furnace temperature | about 1300 °C |
| GT-ST combined plant efficiency (lesson) | about 45 % |
| MHD-gas turbine combined plant efficiency (lesson) | 70 to 72 % |
| MHD gas inlet and exhaust | about 3000 °C in, about 2000 °C out |
| Cogeneration split | 33 % electricity, 53 % useful heat, 14 % waste |
| Water specific heat, density | 4.187 kJ/kg·°C, 1000 kg/m³ |
| Air, cold-air standard | $c_p = 1.005$ kJ/kg·K, $k = 1.4$ |
