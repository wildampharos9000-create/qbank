---
type: formula-sheet
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Gas turbine plants; Hydroelectric power plants"
board-subject: PIPE
tags:
  - Gas-turbine-plants
  - Hydroelectric-power-plants
  - formula-sheet
---

# Gas Turbine and Hydroelectric - Formula Sheet

> [!abstract] What's here
> 1. Constants
> 2. Unit conversions (SI ↔ English)
> 3. Gas constants ($c_p$, $c_v$, $R$, $k$)
> 4. Gas turbine: states and work
> 5. Gas turbine: performance
> 6. Regenerator, staging, closed cycle, optimum $r_p$
> 7. Combined cycle
> 8. Ericsson and Stirling
> 9. Hydro: classification and turbine selection
> 10. Hydro: heads
> 11. Hydro: power chain and turbine efficiencies
> 12. Hydro: speed, peripheral coefficient, specific speed
> 13. Hydro: design chains (Pelton wheel, unit selection)
> 14. Hydro: reservoir, river, storage
> 15. Quick traps
>
> Each section ends with a **Keep in mind** box: the two or three things that cost marks.
>
> Methods: [[Gas Turbine and Hydroelectric - Solving Methods]] · Full notes: [[Gas Turbine and Hydroelectric Power Plants - 3 Day Reading Pack]] · Hydro only: [[Hydroelectric Power Plant - 3 Hour Reading Pack]]

---

## 1. Constants

| Constant | SI | English |
|---|---|---|
| Gravity $g$ | 9.81 m/s² | 32.174 ft/s² |
| $g_c$ | 1 (kg·m/N·s²) | 32.174 lbm·ft/lbf·s² |
| Water specific weight $\gamma$ | 9.81 kN/m³ | 62.4 lbf/ft³ |
| Water density $\rho$ | 1000 kg/m³ | 62.4 lbm/ft³ (1.94 slug/ft³) |
| Universal gas constant $R_u$ | 8.314 kJ/kmol·K | 1545 ft·lbf/lbmol·R = 1.986 Btu/lbmol·R |
| Air $R$ | 0.287 kJ/kg·K | 53.34 ft·lbf/lbm·R = 0.06855 Btu/lbm·R |
| Air $c_p$ | 1.005 kJ/kg·K | 0.240 Btu/lbm·R |
| Air $c_v$ | 0.718 kJ/kg·K | 0.171 Btu/lbm·R |
| Air $k$ | 1.4 | 1.4 |
| Standard atmosphere | 101.325 kPa | 14.696 psia |
| Grid frequency (Philippines) | 60 Hz | 60 Hz |

> [!note] Capote & Mandawe take air $c_p = 1.0$ kJ/kg·K. Use 1.005 unless the problem says otherwise.

> [!tip] Keep in mind
> - $\gamma$ in **kN/m³** × Q in m³/s × h in m gives **kW** directly. In N/m³ it gives W.
> - Use $g = 9.81$ unless the problem gives another value; answer keys are built on it.

---

## 2. Unit conversions

### Energy and power

| From | To |
|---|---|
| 1 kWh | 3600 kJ = 3412.14 Btu |
| 1 Btu | 1.0551 kJ = 778.17 ft·lbf |
| 1 kW | 1.341 hp = 3412.14 Btu/h = 737.56 ft·lbf/s |
| 1 hp | 0.7457 kW = 550 ft·lbf/s = 2544.4 Btu/h |
| 1 metric hp (PS) | 0.7355 kW |
| 1 ton refrigeration | 3.517 kW = 12,000 Btu/h |

### Length, area, volume, flow

| From | To |
|---|---|
| 1 ft | 0.3048 m; 1 m = 3.2808 ft |
| 1 in | 25.4 mm |
| 1 ft² | 0.092903 m² |
| 1 ft³ | 0.028317 m³; 1 m³ = 35.315 ft³ |
| 1 US gal | 3.7854 L |
| 1 ft³/s (cfs) | 0.028317 m³/s; 1 m³/s = 35.315 cfs |
| 1 m³/s | 1000 L/s = 60 m³/min |
| 1 km² | 10⁶ m² |

### Mass, pressure, temperature

| From | To |
|---|---|
| 1 lbm | 0.45359 kg; 1 kg = 2.2046 lbm |
| 1 psi | 6.8948 kPa |
| 1 bar | 100 kPa |
| 1 atm | 101.325 kPa = 14.696 psi = 760 mm Hg |
| 1 kgf/cm² | 98.07 kPa |
| 1 m of water | 9.81 kPa; 1 ft of water = 0.4335 psi |
| Absolute pressure | $P_{\text{abs}} = P_{\text{gauge}} + P_{\text{atm}}$ |
| Kelvin | K = °C + 273.15 (273 is usually fine) |
| Rankine | R = °F + 459.67 (≈ 460) |
| °F ↔ °C | °F = 1.8 °C + 32 |
| Temperature **difference** | 1 K = 1 °C = 1.8 R = 1.8 °F |

### Property units

| From | To |
|---|---|
| 1 kJ/kg | 0.42992 Btu/lbm |
| 1 kJ/kg·K | 0.23885 Btu/lbm·R |
| 1 kJ/kWh (heat rate) | 0.94782 Btu/kWh |

### Time

| From | To |
|---|---|
| 1 h | 3600 s |
| 1 day | 86,400 s |
| 30-day month | 2,592,000 s (720 h) |
| 1 year | 8760 h (8640 h if 360 days) |

> [!tip] Keep in mind
> - kWh → J is **× 3.6 × 10⁶**; km² → m² is **× 10⁶**. Both show up in the same reservoir problem.
> - A temperature **difference** converts by 1.8 only; never add 32 or 460 to a ΔT.
> - "Month" means the 30 days the problem states, not a calendar month.

---

## 3. Gas constants

| Relation | Formula |
|---|---|
| Difference | $c_p - c_v = R$ |
| Ratio | $k = c_p/c_v$ |
| From $R$ and $k$ | $c_v = R/(k - 1)$; $c_p = kR/(k - 1)$ |
| From molar mass | $R = R_u/M$ |
| Ideal-gas law | $PV = mRT$; $P = \rho RT$ |
| Mass flow from volume flow | $\dot m = P\dot V/(RT)$ |

| Gas | $M$ | $R$ (kJ/kg·K) | $c_p$ | $c_v$ | $k$ |
|---|---|---|---|---|---|
| Air | 28.97 | 0.2870 | 1.005 | 0.718 | 1.400 |
| Nitrogen | 28.01 | 0.2968 | 1.039 | 0.743 | 1.400 |
| Helium | 4.003 | 2.0769 | 5.1926 | 3.1156 | 1.667 |
| Hydrogen | 2.016 | 4.1240 | 14.307 | 10.183 | 1.405 |
| Argon | 39.95 | 0.2081 | 0.5203 | 0.3122 | 1.667 |
| CO₂ | 44.01 | 0.1889 | 0.846 | 0.657 | 1.289 |

*(Çengel Table A-2, about 300 K)*

**Where each goes**

- $k$ → isentropic exponent $(k-1)/k$
- $c_p$ → constant-pressure heat, Brayton work
- $c_v$ → constant-volume heat
- $R$ → $PV = mRT$, isothermal $mRT\ln(\cdot)$

**English units:** use $R$ in ft·lbf/lbm·R in $PV = mRT$ (P in lbf/ft² = psi × 144); divide by 778.17 to get Btu.

> [!tip] Keep in mind
> - $PV = mRT$ needs **absolute** pressure and **absolute** temperature.
> - Helium and argon have $k = 1.667$: the exponent $(k-1)/k$ becomes 0.4, not 0.2857.

---

## 4. Gas turbine: states and work

### Isentropic states

| | Cold air | Air table (A-17) |
|---|---|---|
| Compressor | $T_2 = T_1 r_p^{(k-1)/k}$ | $P_{r2} = P_{r1} r_p$ → read $h_2$ |
| Turbine | $T_4 = T_3/r_p^{(k-1)/k}$ | $P_{r4} = P_{r3}/r_p$ → read $h_4$ |
| Pressure ratio | $r_p = P_2/P_1 = P_3/P_4$ | same |

### Actual states (real machines)

| | Cold air | Air table |
|---|---|---|
| Compressor | $T_2' = T_1 + (T_2 - T_1)/e_C$ | $h_2' = h_1 + (h_2 - h_1)/e_C$ |
| Turbine | $T_4' = T_3 - e_T(T_3 - T_4)$ | $h_4' = h_3 - e_T(h_3 - h_4)$ |
| $e_C$ | $(T_2 - T_1)/(T_2' - T_1)$ | ideal ÷ actual work |
| $e_T$ | $(T_3 - T_4')/(T_3 - T_4)$ | actual ÷ ideal work |

### Works and heat

| Quantity | Formula |
|---|---|
| Compressor | $W_C' = \dot m_a c_p(T_2' - T_1) = \dot m_a(h_2' - h_1)$ |
| Turbine | $W_T' = \dot m_g c_p(T_3 - T_4') = \dot m_g(h_3 - h_4')$ |
| Gas flow | $\dot m_g = \dot m_a(1 + F/A)$ (or $\dot m_a$ if fuel neglected) |
| Heat from fuel | $Q_f = \dot m_f Q_h = \dot m_a(F/A)Q_h$ |
| Heat added, cold air (fuel neglected) | $q_A = (F/A)Q_h = c_p(T_3 - T_2')$ |
| Combustor balance, air table | $(1 + F/A)h_3 - h_2' = e_{cc}(F/A)Q_h$ |
| F/A for a given $T_3$ | $F/A = (h_3 - h_2')/(e_{cc}Q_h - h_3)$ |
| Net work | $W_{\text{net}}' = W_T' - W_C' - W_{\text{aux}}$ |

> [!tip] Keep in mind
> - Order of work: **isentropic state first, then the actual state** from the efficiency. Never put an efficiency inside the exponent.
> - Exponent is $(k-1)/k = 0.2857$ for air, not $k-1$.
> - Heat added starts from the **actual** compressor exit $T_2'$, not the ideal $T_2$.

---

## 5. Gas turbine: performance

| Quantity | SI | English |
|---|---|---|
| Thermal efficiency | $e_t = W_{\text{net}}/Q_f$ | same |
| Overall efficiency | $e_o = EP/Q_f$ | same |
| Ideal Brayton (cold air) | $e = 1 - 1/r_p^{(k-1)/k} = 1 - T_1/T_2$ | same |
| Combustor efficiency | $e_{cc} = Q_{\text{air}}/Q_{\text{fuel}}$ | same |
| Back work ratio | $\text{BWR} = W_C'/W_T'$ | same |
| Work ratio | $W_{\text{net}}/W_T' = 1 - \text{BWR}$ | same |
| Air rate | $3600/w_{\text{net}}$ kg/kWh ($w$ in kJ/kg) | $3412/w$ lbm/kWh or $2545/w$ lbm/hp·h ($w$ in Btu/lbm) |
| Heat rate | $3600/e$ kJ/kWh | $3412/e$ Btu/kWh |
| Air flow from power | $\dot m_a = \dot W_{\text{net}}/w_{\text{net}}$ | same |
| Fuel rate | $\dot m_f = \dot m_a(F/A)$ (× 3600 → kg/h) | same |
| Generator output | $EP = e_g(W_T' - W_C' - W_{\text{aux}})$ | same |

> [!tip] Keep in mind
> - Efficiency uses **net** work, not turbine work.
> - Ideal Brayton efficiency depends on $r_p$ only, not on $T_3$.
> - Gas turbine BWR is large (often 40 to 60 %); a BWR above 1 means a sign or state error.

---

## 6. Regenerator, staging, closed cycle, optimum

| Quantity | Formula |
|---|---|
| Regenerator effectiveness | $e_{rg} = (T_x - T_2')/(T_4' - T_2')$ (enthalpies on the air table) |
| Air leaving regenerator | $T_x = T_2' + e_{rg}(T_4' - T_2')$ |
| Gas leaving regenerator | $T_y = T_4' - (T_x - T_2')$ |
| Heat added with regenerator | $q_A = c_p(T_3 - T_x)$ |
| Ideal regenerator, ideal cycle | $e = 1 - (T_1/T_3)\,r_p^{(k-1)/k}$ |
| Works only if | $T_4' > T_2'$ (low pressure ratios) |
| Pressure ratio for max work | $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]}$; $T_2 = T_4 = \sqrt{T_1T_3}$ |
| Optimum intermediate pressure | $P_x = \sqrt{P_1P_2}$; stage ratio $= \sqrt{r_p}$ |
| Two stages, perfect intercooling | $w_C = 2c_p(T_2 - T_1)$ |
| Two stages, reheat to $T_3$ | $w_T = 2c_p(T_3 - T_4)$; $q_A = c_p(T_3 - T_2) + c_p(T_3 - T_4)$ |
| Closed cycle | $Q_A = \dot m c_p(T_3 - T_2')$; $Q_R = \dot m c_p(T_4' - T_1)$; $W_{\text{net}} = Q_A - Q_R$ |

> [!tip] Keep in mind
> - A regenerator saves fuel only; it does **not** change net work.
> - Gas leaving the regenerator: the drop in gas temperature equals the rise in air temperature (equal $\dot m c_p$ on both sides).
> - Intercooling and reheat raise net work; without a regenerator they can lower efficiency.

---

## 7. Combined cycle

| Quantity | Formula |
|---|---|
| Fuel heat | $\dot Q_f = \dot W_{GT}/e_{GT}$ |
| HRSG balance | $\dot m_g c_p(T_{\text{in}} - T_{\text{stack}}) = \dot m_s(h_{\text{steam}} - h_{\text{feed}})$ |
| Steam-cycle power | $\dot W_{ST} = \dot m_s[(h_{\text{steam}} - h_{\text{exit}}) - w_P]$ |
| Combined efficiency | $e_{cc} = (\dot W_{GT} + \dot W_{ST})/\dot Q_f$ |
| All rejected heat recovered | $e_{cc} = e_{GT} + e_{ST}(1 - e_{GT})$ |
| With recovery effectiveness | $e_{cc} = e_{GT} + e_{ST}\,e_{HR}(1 - e_{GT})$ |

> [!tip] Keep in mind
> - Combined efficiency divides **both** powers by the gas turbine's fuel heat only (unless there is supplementary firing).
> - $e_{GT} + e_{ST}(1 - e_{GT})$ assumes all GT exhaust heat reaches the steam cycle; with a stack loss, use the HRSG balance.

---

## 8. Ericsson and Stirling

| Quantity | Ericsson | Stirling |
|---|---|---|
| Ratio used | pressure $r_p$ | volume $r = V_{\max}/V_{\min}$ |
| Heat in | $q_H = RT_H\ln r_p$ | $q_H = RT_H\ln r$ |
| Heat out | $q_L = RT_L\ln r_p$ | $q_L = RT_L\ln r$ |
| Net work | $w = R(T_H - T_L)\ln r_p$ | $w = R(T_H - T_L)\ln r$ |
| Regenerator duty (internal) | $c_p(T_H - T_L)$ | $c_v(T_H - T_L)$ |
| Ideal regenerator | $e = 1 - T_L/T_H$ | $e = 1 - T_L/T_H$ |
| No regenerator | $e = w/[c_p(T_H - T_L) + q_H]$ | $e = w/[c_v(T_H - T_L) + q_H]$ |
| State pressures | — | $P_2 = P_1 r$; $P_3 = P_2(T_H/T_L)$; $P_4 = P_3/r$ |

**Isothermal process:** $W = Q = mRT\ln(V_2/V_1) = mRT\ln(P_1/P_2)$. On an isotherm $V_1/V_2 = P_2/P_1$.

> [!tip] Keep in mind
> - With an ideal regenerator both cycles reach **Carnot** efficiency.
> - Ericsson regenerates at constant **pressure** ($c_p$); Stirling at constant **volume** ($c_v$).
> - $\ln$, not $\log_{10}$.

---

## 9. Hydro: classification and turbine selection

### Plant classes

| By flow | By load | By head (plant) |
|---|---|---|
| Run-of-river: river flow as it comes, minimal storage | Base load: storage plants | Low: below 30 m |
| Storage (dam): reservoir evens out seasonal flow | Peak load: pumped storage; run-of-river **with pondage** | Medium: 30 to 100 m |
| Pumped storage: pumps up off-peak, generates at peak | | High: above 100 m |

### Turbine types

| | Impulse (Pelton) | Reaction (Francis, Kaplan) |
|---|---|---|
| Water arrives as | Free jets from nozzles | Runner filled completely |
| Pressure across runner | Constant (atmospheric) | Drops through runner |
| Energy used | Kinetic only | Pressure and kinetic |
| Flow direction | Tangential | Francis radial in, axial out; Kaplan axial |
| Draft tube | No | Yes |

### Turbine selection

| Head | Turbine | Specific speed | Flow |
|---|---|---|---|
| Above 300 m | Pelton | Low | Small |
| 30 to 300 m | Francis | Medium | Medium |
| Below 30 m | Kaplan / propeller | High | Large |

**Rule:** head ↓ → specific speed ↑ → Pelton → Francis → Kaplan.

> [!tip] Keep in mind
> - **Two head scales.** Plant classes break at 30 and **100** m; turbine selection breaks at 30 and **300** m. Check which one the question asks for.
> - Draft tube belongs to **reaction** turbines only.
> - Run-of-river without pondage is a **base-load** plant.

---

## 10. Hydro: heads

| Quantity | SI | English |
|---|---|---|
| Gross head | $h_g = \text{HWE} - \text{TWE} = h_w - h_z$ | same (ft) |
| Velocity in pipe | $v = Q/(\pi D^2/4)$ | same |
| Darcy loss ($f_D \approx 0.02$) | $h_f = f_D L v^2/(2gD)$ | $g = 32.174$ |
| Morse loss (Fanning $f_F = f_D/4 \approx 0.005$) | $h_f = 2f_F L v^2/(gD)$ | $g = 32.174$ |
| Net head | $h = h_g - h_f$ | same |
| Penstock efficiency | $e_p = h/h_g$ | same |
| Gate or jet velocity | $v = C_v\sqrt{2gh_{gL}}$ ($C_v$ 0.97 to 0.99; $h_{gL}$ = headwater to gate centre); $Q = Av$ | same |
| Impulse head (nozzle inlet) | $h = p/\gamma + v^2/2g$ | $p$ in lbf/ft² (psi × 144), $\gamma = 62.4$ |
| Reaction head (casing inlet) | $h = p/\gamma + z + (V_A^2 - V_B^2)/2g$ ($A$ inlet, $B$ draft-tube exit) | same |
| Utilized head | $h_u = e_h h$ | same |
| Stream velocity head (no head given) | $h = v^2/2g$ | same |

> [!tip] Keep in mind
> - Friction "as % of gross head" comes off $h_g$, never off $h_e$.
> - $z$ (gauge above tailwater) counts for **reaction** turbines only; a Pelton loses that height.
> - Velocity term is **inlet minus exit**. Mallare's slide prints it reversed; if the exit velocity is not given, take it as zero → $+v^2/2g$.
> - Heads use **gauge** pressure.
> - Penstock $L$ includes the equivalent length of fittings.

---

## 11. Hydro: power chain and turbine efficiencies

| Quantity | SI (kW) | English (hp) |
|---|---|---|
| Water power | $WP = \gamma Q h$ ($\gamma$ = 9.81 kN/m³) | $WP = \gamma Q h/550$ ($\gamma$ = 62.4) |
| Brake power | $BP = WP \times e_t$ | same |
| Electric power | $EP = BP \times e_g$ | same, or × 0.7457 → kW |
| From gross head | $EP = \gamma Q h_g\, e_p e_t e_g$ | same ÷ 550 |
| Turbine efficiency | $e_t = BP/WP$ | same |
| Generator efficiency | $e_g = EP/BP$ | same |

**Inside the turbine**

| Quantity | Formula |
|---|---|
| Hydraulic | $e_h = h_u/h = 1 - h_{gL}/h$ ($h_{gL}$ = head lost in the runner) |
| Volumetric | $e_v = (Q - Q_L)/Q$ |
| Mechanical | $e_m = BP/\text{blade power} = (\text{blade} - FP)/\text{blade}$ |
| Blade power | $\gamma(Q - Q_L)h_u$ |
| Overall turbine | $e_o = e_h e_m e_v$ |
| Mechanical from the others | $e_m = e_o/(e_h e_v)$ ($e_v = 1$ if leakage negligible) |

**Power ladder:** water power → × $e_h$ (and $e_v$) → blade power → × $e_m$ → brake power → × $e_g$ → electric power.

> [!tip] Keep in mind
> - Efficiencies **multiply**. Never subtract one from another.
> - $e_m$ is BP over **blade** power, not over water power.
> - "Turbine efficiency" in a problem means overall turbine efficiency $e_o$.
> - Use **net** head for turbine power unless the problem says gross.
> - $h_{gL}$ means gate depth in Section 10 and runner loss here. Read the context.

---

## 12. Hydro: speed, peripheral coefficient, specific speed

| Quantity | Formula |
|---|---|
| Generator speed | $N = 120f/P$ (rpm; $P$ even; $f$ = 60 Hz) |
| Poles for a speed | $P = 120f/N$ (must come out an even integer) |
| Peripheral velocity | $V_p = \pi D N$ ($N$ in rev/s = rpm/60) |
| Peripheral coefficient | $\phi = V_p/\sqrt{2gh} = \pi D N/\sqrt{2gh}$ (Pelton about 0.43 to 0.47) |
| Specific speed, English | $N_s = N\sqrt{\text{hp}}/h^{5/4}$ (rpm, hp, ft) |
| Specific speed, SI inputs → English value | $N_s = 0.2623\,N\sqrt{\text{kW}}/h^{5/4}$ (rpm, kW, m) |
| Where 0.2623 comes from | $\sqrt{1/0.7457}\,/\,3.2808^{5/4} = 1.1580/4.4146$ |
| Metric specific speed | $N\sqrt{\text{kW}}/h^{5/4} = N_s/0.2623 \approx 3.81 \times$ English value |
| Power in $N_s$ | **one unit** (per jet if asked per jet) |

**Synchronous speeds at 60 Hz**

| Poles | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 24 | 28 | 32 | 36 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rpm | 3600 | 1800 | 1200 | 900 | 720 | 600 | 514.3 | 450 | 400 | 360 | 300 | 257.1 | 225 | 200 | 180 |

**Specific speed ranges**

| Turbine | Mallare table (slide 25) | Typical metric (kW, m) |
|---|---|---|
| Pelton | 1 to 30 | 5 to 70 |
| Turgo | 20 to 70 | — |
| Cross-flow | 20 to 130 | — |
| Francis | 80 to 400 | 60 to 400 |
| Kaplan / propeller | 340 to 1000 | 300 to 1100 |

Both columns are **metric** (kW, m) values. Mallare labels the column $n_q$, but the ranges match the metric power-based $N_s$.

> [!tip] Keep in mind
> - $\phi$ uses **rev/s**. Using rpm gives a diameter 60 times too small.
> - $N_s$ and $120f/P$ use **rpm**.
> - Before comparing $N_s$ with a range, convert it to the same unit system. An English $N_s$ of 28 is a metric 107, which is Francis.
> - $N_s$ is not dimensionless; its value depends on the units.
> - A speed that needs an odd or fractional pole count (550 rpm → 13.09) is not synchronous.

---

## 13. Hydro: design chains

### Pelton wheel design (given $P$, $h$, $N$, $e_o$, $C_v$, $\phi$, $d/D$)

| Step | Formula |
|---|---|
| 1. Water required | $Q = P/(\gamma h e_o)$ |
| 2. Spouting velocity | $\sqrt{2gh}$ |
| 3. Jet velocity | $V = C_v\sqrt{2gh}$ |
| 4. Bucket velocity | $u = \phi\sqrt{2gh}$ |
| 5. Wheel diameter | $D = u/(\pi N)$, $N$ in rps (or $60u/\pi N_{\text{rpm}}$) |
| 6. Jet diameter | $d = D \times (d/D)$ |
| 7. Flow per jet | $q = (\pi/4)d^2 V$ |
| 8. Number of jets | $n = Q/q$, **round up** |

### Unit selection (given $Q$, $h$, $N$, $N_s$, $e_o$)

| Step | Formula |
|---|---|
| 1. Total power | $P_{\text{total}} = \gamma Q h e_o$ |
| 2. Power per unit | $\sqrt{P_u} = N_s h^{5/4}/(0.2623 N)$ for English $N_s$, or $N_s h^{5/4}/N$ for metric |
| 3. Number of units | $n = P_{\text{total}}/P_u$ |

> [!tip] Keep in mind
> - Jet diameter uses the **jet** velocity ($C_v$); wheel diameter uses the **bucket** velocity ($\phi$). Don't swap them.
> - Jets round **up** (the water must pass). Units: take the whole number that uses the water and check the shortfall (8.02 → 8 units).
> - If $N_s$ gives an absurd unit count (100+), you used the wrong unit system.

---

## 14. Hydro: reservoir, river, storage

| Quantity | Formula |
|---|---|
| Reservoir energy | $E = \rho g V h = \rho g A\,\Delta y\,h$ (J; ÷ 3.6 × 10⁶ → kWh) |
| Volume used | $V = E_{\text{in}}/(\rho g h)$, with $E_{\text{in}} = E_{\text{out}}/e_o$ |
| Drop in level | $\Delta y = V/A$ |
| Stream, no head | $P = \gamma Q (v^2/2g) = \tfrac12\rho A v^3$ (W); Betz limit 59.3 % |
| Monthly flow | $Q = V_{\text{month}}/2{,}592{,}000$ s |
| Mean flow | total volume ÷ total seconds |
| Power at mean flow | $P = \gamma Q_{\text{mean}} h e_o$ |
| Flow duration | rank $k$ of $n$ → equalled or exceeded $k/n \times 100\,\%$ |
| Firm power | at the lowest flow (100 % of the time) |
| Pumped storage, generating | $E = \rho g V h_{\text{gen}}\,e_{tg}$ ($h$ minus losses) |
| Pumped storage, pumping | $E = \rho g V h_{\text{pump}}/e_{pm}$ ($h$ plus losses) |
| Round trip | $E_{\text{gen}}/E_{\text{pump}}$ (about 70 to 80 %) |

> [!tip] Keep in mind
> - Energy **delivered** ÷ efficiency = energy taken from the water. Dividing, not multiplying.
> - Hold head constant when the drawdown is small compared with $h$ (1.32 m on 100 m).
> - Flow duration: tied months share the **higher** percentage (two months at the same flow, ranks 5 and 6 → both 50 %).
> - Generating: head **minus** losses, × efficiency. Pumping: head **plus** losses, ÷ efficiency.

---

## 15. Quick traps

- Gauge → absolute pressure only for the gas laws; hydro heads use **gauge** pressure.
- Temperatures in every gas formula: **K** or **R**, never °C or °F.
- Fuel mass: include it only if the problem says so ($1 + F/A$).
- Compressor efficiency **divides**; turbine efficiency **multiplies**.
- Morse ↔ Fanning, Darcy ↔ Darcy. $f = 0.005$ is Fanning.
- $\phi$ uses rev/s; $N_s$ and $120f/P$ use rpm.
- English hydro power: divide $\gamma Qh$ by **550** for hp.
- Plant head classes (30/100 m) ≠ turbine selection ranges (30/300 m).
- English $N_s$ × 3.81 = metric $N_s$. Match units before reading the range table.
- Pelton: no draft tube, no $z$ term. Reaction: draft tube, $z$ counts.
- Poles are always even.
- Pelton jets round **up**.
