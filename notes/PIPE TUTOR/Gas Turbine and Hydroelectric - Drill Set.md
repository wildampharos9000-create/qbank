---
type: drill-set
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Gas turbine plants; Hydroelectric power plants"
status: unread
board-subject: PIPE
tags:
  - Gas-turbine-plants
  - Hydroelectric-power-plants
  - drills
---

# Gas Turbine and Hydroelectric - Drill Set

> [!abstract] How this set works
> - **Part A, medium drills:** 9 gas turbine + 9 hydro word problems. Together they use **every formula in Appendix A of the reading pack at least 3 times** (map at the end).
> - **Part B, tough gas turbine:** 3 problems with the **air table (Table A-17)**.
> - **Part C, tough hydro:** 6 problems.
> - **Part D, Ericsson, Stirling and new constants:** 6 problems.
> - Answers are **folded** under each problem. Solve first, then open.
> - Methods: [[Gas Turbine and Hydroelectric - Solving Methods]] and the worked examples in [[Gas Turbine and Hydroelectric Power Plants - 3 Day Reading Pack]].
> - All plant data are invented for practice; the methods are the lessons' (Agulan L5.0, L6.0; Mallare Deck 5).

**Constants unless stated:** air $c_p = 1.005$ kJ/kg·K, $k = 1.4$, $R = 0.287$ kJ/kg·K; water $\gamma = 9.81$ kN/m³ $= 62.4$ lb/ft³, $\rho = 1000$ kg/m³; $g = 9.81$ m/s² $= 32.174$ ft/s²; 1 hp = 550 ft·lb/s.

**Checklist**

- [ ] Part A gas turbine (MG1 to MG9)
- [ ] Part A hydro (MH1 to MH9)
- [ ] Part B (TG1 to TG3)
- [ ] Part C (TH1 to TH6)
- [ ] Part D (SE1 to SE6)

---

# Part A. Medium drills: gas turbine

## MG1. Ideal Brayton from a volume flow

**Given**

- Ideal air-standard Brayton cycle, cold-air standard
- Compressor inlet: 100 kPa, 300 K, **8 m³/s**
- Compressor exit pressure: 900 kPa
- Turbine inlet: 1250 K

**Find**

- (a) pressure ratio
- (b) $T_2$ and $T_4$
- (c) $w_C$, $w_T$, $w_{\text{net}}$
- (d) $q_A$ and thermal efficiency (check with $1 - 1/r_p^{(k-1)/k}$)
- (e) back work ratio and work ratio
- (f) mass flow and net power
- (g) air rate
- (h) pressure ratio that would give maximum net work
- (i) efficiency at $r_p = 9$ with an ideal regenerator

> [!success]- Answers
> - (a) r_p: **9**
> - (b) T2: **562.03 K**
> - (b) T4: **667.22 K**
> - (c) w_C: **263.34 kJ/kg**
> - (c) w_T: **585.69 kJ/kg**
> - (c) w_net: **322.35 kJ/kg**
> - (d) q_A: **691.41 kJ/kg**
> - (d) efficiency: **46.62 %**
> - (e) BWR: **0.4496**
> - (e) work ratio: **0.5504**
> - (f) mass flow: **9.292 kg/s**
> - (f) net power: **2,995.1 kW**
> - (g) air rate: **11.168 kg/kWh**
> - (h) r_p for max work: **12.152**
> - (i) efficiency with ideal regenerator: **55.04 %**

## MG2. Closed cycle, optimum pressure ratio, regenerator

**Given**

- Closed-cycle gas turbine using air, **12 kg/s**, ideal machines
- Compressor inlet 290 K; turbine inlet 1200 K

**Find**

- (a) pressure ratio for maximum net work, and $T_2 = T_4$ there
- (b) the maximum $w_{\text{net}}$ and the efficiency at that pressure ratio
- (c) now at $r_p = 6$: $T_2$, $T_4$, $Q_A$, $Q_R$, $W_{\text{net}} = Q_A - Q_R$, efficiency
- (d) efficiency at $r_p = 6$ with an ideal regenerator
- (e) at $r_p = 6$ with a **70 %** regenerator: $T_x$, $T_y$, new $Q_A$, efficiency
- (f) if the 100 kPa to 600 kPa compression were split into two stages with perfect intercooling, the best intermediate pressure

> [!success]- Answers
> - (a) r_p for max work: **12.005**
> - (a) T2 = T4: **589.92 K**
> - (b) max w_net: **311.72 kJ/kg**
> - (b) efficiency at r_p,opt: **50.84 %**
> - (c) T2: **483.87 K**
> - (c) T4: **719.20 K**
> - (c) Q_A: **8,636.6 kW**
> - (c) Q_R: **5,176.2 kW**
> - (c) W_net: **3,460.3 kW**
> - (c) efficiency: **40.07 %**
> - (d) efficiency, ideal regenerator: **59.68 %**
> - (e) T_x: **648.60 K**
> - (e) T_y: **554.47 K**
> - (e) Q_A with regenerator: **6,649.8 kW**
> - (e) efficiency: **52.04 %**
> - (f) intermediate pressure if P1 = 100 kPa, two-stage: **244.95 kPa**

## MG3. Real machines, TIT given, plus HRSG

**Given**

- Open cycle, cold-air standard; fuel mass neglected
- Inlet 101.325 kPa, 300 K, **40 m³/s**; $r_p = 8$; TIT 1100 K
- $e_C = 0.84$, $e_T = 0.88$

**Find**

- (a) $T_2$, $T_2'$, $T_4$, $T_4'$
- (b) $w_C'$, $w_T'$, $w_{\text{net}}$
- (c) $q_A$ and thermal efficiency
- (d) BWR and work ratio
- (e) mass flow and net power
- (f) air rate and heat rate
- (g) ideal-cycle efficiency at the same $r_p$; $r_p$ for maximum work of the ideal cycle
- (h) combined efficiency if a steam cycle of 30 % receives the exhaust with $e_{HR} = 0.85$; and if all rejected heat were recovered
- (i) ideal-cycle efficiency at this $r_p$ with an ideal regenerator
- (j) HRSG heat if the exhaust is cooled from $T_4'$ to 420 K; steam flow if each kg of steam needs 2950 kJ

> [!success]- Answers
> - (a) T2 (ideal): **543.43 K**
> - (a) T2': **589.80 K**
> - (a) T4 (ideal): **607.25 K**
> - (a) T4': **666.38 K**
> - (b) w_C': **291.25 kJ/kg**
> - (b) w_T': **435.79 kJ/kg**
> - (b) w_net: **144.54 kJ/kg**
> - (c) q_A: **512.75 kJ/kg**
> - (c) efficiency: **28.19 %**
> - (d) BWR: **0.6683**
> - (d) work ratio: **0.3317**
> - (e) mass flow: **47.073 kg/s**
> - (e) net power: **6,803.8 kW**
> - (f) air rate: **24.907 kg/kWh**
> - (f) heat rate: **12,771 kJ/kWh**
> - (g) ideal-cycle efficiency at same r_p: **44.80 %**
> - (g) r_p for max work (ideal cycle): **9.716**
> - (h) combined efficiency, e_HR = 0.85, e_ST = 0.30: **46.50 %**
> - (h) if all rejected heat were recovered: **49.73 %**
> - (i) ideal cycle with ideal regenerator, same r_p: **50.60 %**
> - (j) HRSG heat, exhaust cooled to 420 K: **11,656 kW**
> - (j) steam flow (h_steam − h_feed = 2950 kJ/kg): **3.951 kg/s**

## MG4. Fuel included, air table (values given), auxiliaries

**Given**

- Air table data: $h_1 = 300.19$, $P_{r1} = 1.3860$ at 300 K; $r_p = 10$
- $e_C = 0.85$, $e_T = 0.88$
- F/A = 0.016; $Q_h$ = 44,000 kJ/kg; combustor efficiency 98 %
- Generator output 5 MW; generator efficiency 96 %; auxiliaries 150 kW (taken from the shaft net work)

**Find**

- (a) $h_2$ and $h_2'$
- (b) $h_3$ from the combustor balance; $T_3$ and $P_{r3}$
- (c) $h_4$ and $h_4'$
- (d) $w_C'$, $w_T'$ (fuel included), $w_{\text{net}}$, all per kg of air
- (e) air flow, gas flow, fuel in kg/h
- (f) $Q_f$, heat absorbed by the gas, combustor efficiency check
- (g) thermal efficiency $W_{\text{net}}'/Q_f$ and overall efficiency $EP/Q_f$
- (h) net plant heat rate and BWR

> [!success]- Answers
> **Table A-17 rows used** ($T$ K, $h$ kJ/kg, $P_r$):
>
> | $T$ | $h$ | $P_r$ |
> |---|---|---|
> | 570 | 575.59 | 13.5 |
> | 580 | 586.04 | 14.38 |
> | 670 | 681.14 | 24.46 |
> | 680 | 691.82 | 25.85 |
> | 1200 | 1277.79 | 238.0 |
> | 1220 | 1301.31 | 254.7 |
>
> - (a) h2 (isentropic): **579.87 kJ/kg**
> - (a) h2': **629.22 kJ/kg**
> - (b) h3: **1,298.4 kJ/kg**
> - (b) T3: **1,217.5 K**
> - (b) Pr3: **252.61**
> - (c) h4 (isentropic): **687.29 kJ/kg**
> - (c) h4': **760.62 kJ/kg**
> - (d) w_C': **329.03 kJ/kg air**
> - (d) w_T': **546.35 kJ/kg air**
> - (d) w_net: **217.32 kJ/kg air**
> - (e) air flow: **24.657 kg/s**
> - (e) gas flow: **25.051 kg/s**
> - (e) fuel: **1,420.2 kg/h**
> - (f) Q_f: **17,358 kW**
> - (f) heat absorbed by gas: **17,011 kW**
> - (f) combustor efficiency check: **98.00 %**
> - (g) thermal efficiency e_t' = W_net'/Q_f: **30.00 %**
> - (g) overall efficiency: **28.80 %**
> - (h) net plant heat rate: **12,498 kJ/kWh**
> - (h) BWR: **0.6022**

## MG5. Closed cycle with real machines

**Given**

- Closed cycle, air; compressor inlet **2.67 m³/s** at 500 kPa, 310 K
- Compressor exit 2 MPa; turbine inlet 1000 K
- $e_C = 0.86$, $e_T = 0.89$

**Find**

- (a) mass flow, $r_p$, $T_2'$, $T_4'$
- (b) $Q_A$, $Q_R$, $W_{\text{net}} = Q_A - Q_R$
- (c) efficiency; ideal efficiency at the same $r_p$
- (d) optimum intermediate pressure for two-stage compression; ideal compressor power single-stage vs two-stage with perfect intercooling

> [!success]- Answers
> - (a) mass flow: **15.005 kg/s**
> - (a) r_p: **4**
> - (a) T2': **485.18 K**
> - (a) T4': **708.93 K**
> - (b) Q_A: **7,763.5 kW**
> - (b) Q_R: **6,015.8 kW**
> - (b) W_net = Q_A − Q_R: **1,747.6 kW**
> - (c) efficiency: **22.51 %**
> - (c) ideal efficiency, same r_p: **32.70 %**
> - (d) P_x: **1,000.0 kPa**
> - (d) ideal single-stage compressor power: **2,271.9 kW**
> - (d) ideal two-stage power, perfect intercooling: **2,047.7 kW**

## MG6. Intercooling, reheating and regeneration

**Given**

- Ideal cycle, cold-air standard; 100 kPa, 300 K inlet; overall pressure ratio 16
- Two compression stages, perfect intercooling to 300 K
- Two expansion stages, reheat to 1300 K; turbine inlet 1300 K
- Regenerator effectiveness 80 % (air heated by the LP turbine exhaust)

**Find**

- (a) intermediate pressure and stage pressure ratio
- (b) temperature after each compression; total $w_C$
- (c) temperature after each expansion; total $w_T$; $w_{\text{net}}$
- (d) $q_A$ (combustor + reheater) and efficiency **without** regenerator
- (e) $T_x$, $q_A$ and efficiency **with** regenerator
- (f) simple cycle at $r_p = 16$, same $T_1$ and $T_3$: $w_{\text{net}}$ and efficiency
- (g) BWR of the staged cycle

> [!success]- Answers
> - (a) P_x: **400 kPa**
> - (a) stage pressure ratio: **4**
> - (b) T after each compression: **445.80 K**
> - (b) total w_C: **293.05 kJ/kg**
> - (c) T after each expansion: **874.84 K**
> - (c) total w_T: **854.58 kJ/kg**
> - (c) w_net: **561.53 kJ/kg**
> - (d) q_A without regenerator: **1,285.8 kJ/kg**
> - (d) efficiency without regenerator: **43.67 %**
> - (e) T_x: **789.03 K**
> - (e) q_A with regenerator: **940.82 kJ/kg**
> - (e) efficiency with regenerator: **59.68 %**
> - (f) simple cycle r_p=16: w_net: **350.57 kJ/kg**
> - (f) simple cycle efficiency: **54.71 %**
> - (g) BWR, staged cycle: **0.3429**

## MG7. Combined cycle

**Given**

- Gas turbine: 120 MW net at 36 %
- Exhaust 400 kg/s at 580 °C, $c_p = 1.005$; HRSG stack 120 °C
- Steam: $h_{\text{steam}} = 3448.6$, $h_{\text{feed}} = 271.9$, turbine exhaust $h = 2311.5$ kJ/kg; pump work 12.1 kJ/kg

**Find**

- (a) fuel heat; heat rejected by the gas turbine
- (b) $Q_{HRSG}$; steam flow
- (c) steam-cycle net work per kg; steam-cycle power
- (d) combined efficiency
- (e) $e_{HR}$ and $e_{ST}$; check with $e_{GT} + e_{ST}e_{HR}(1 - e_{GT})$
- (f) combined efficiency if all rejected heat reached the steam cycle
- (g) heat rate of the gas turbine alone and of the combined plant

> [!success]- Answers
> - (a) fuel heat: **333,333 kW**
> - (a) heat rejected by GT: **213,333 kW**
> - (b) Q_HRSG: **184,920 kW**
> - (b) steam flow: **58.211 kg/s**
> - (c) steam-cycle net work: **1,125.0 kJ/kg**
> - (c) steam-cycle power: **65,488 kW**
> - (d) combined efficiency: **55.65 %**
> - (e) e_HR: **0.8668**
> - (e) e_ST: **0.3541**
> - (e) formula check: **55.65 %**
> - (f) if all rejected heat recovered: **58.67 %**
> - (g) heat rate, GT alone: **10,000 kJ/kWh**
> - (g) heat rate, combined: **6,469.4 kJ/kWh**

## MG8. Regenerative plant with combustor efficiency

**Given**

- Air at 1 bar, 27 °C; $r_p = 5$; combustor exit 850 °C
- $e_C = 0.82$, $e_T = 0.86$; regenerator 65 %; combustion efficiency 95 %
- Net output 3 MW; fuel $Q_h$ = 42,000 kJ/kg; fuel mass neglected

**Find**

- (a) $T_2'$, $T_4'$
- (b) $T_x$, $T_y$
- (c) $w_{\text{net}}$; heat to air; fuel heat per kg air
- (d) thermal efficiency
- (e) air rate, work ratio, BWR
- (f) air flow; fuel in kg/h
- (g) heat rate
- (h) HRSG heat if the stack gas ($T_y$) is cooled further to 400 K
- (i) combined efficiency with a 32 % steam cycle: all rejected heat recovered; and with $e_{HR} = 0.80$

> [!success]- Answers
> - (a) T2': **513.85 K**
> - (a) T4': **767.10 K**
> - (b) T_x: **678.46 K**
> - (b) T_y: **602.49 K**
> - (c) w_net: **143.06 kJ/kg**
> - (c) heat to air: **446.91 kJ/kg**
> - (c) fuel heat: **470.43 kJ/kg air**
> - (d) efficiency: **30.41 %**
> - (e) air rate: **25.164 kg/kWh**
> - (e) work ratio: **0.3998**
> - (e) BWR: **0.6002**
> - (f) air flow: **20.970 kg/s**
> - (f) fuel: **845.57 kg/h**
> - (g) heat rate: **11,838 kJ/kWh**
> - (h) HRSG heat from stack gas cooled to 400 K: **4,267.4 kW**
> - (i) combined efficiency, all rejected heat to a 32 % steam cycle: **52.68 %**
> - (i) same with e_HR = 0.80: **48.23 %**

## MG9. Back-calculating from test data

**Given**

- Air 30 kg/s at 300 K; $r_p = 10$; measured $T_2' = 620$ K, $T_3 = 1250$ K, $T_4' = 760$ K
- Fuel 0.46 kg/s, $Q_h$ = 43,000 kJ/kg; gas $c_{pg} = 1.10$ kJ/kg·K, air $c_p = 1.005$
- Auxiliaries 120 kW; generator output 6.3 MW

**Find**

- (a) isentropic $T_2$; compressor efficiency
- (b) isentropic $T_4$; turbine efficiency
- (c) $W_C'$; gas flow; $W_T'$ (gas flow, $c_{pg}$); net power $W_T' - W_C' - W_{\text{aux}}$
- (d) $Q_f$; heat absorbed (air basis, $\dot m_a c_p(T_3 - T_2')$); combustor efficiency
- (e) thermal efficiency, generator efficiency, overall efficiency
- (f) heat rate and BWR

> [!success]- Answers
> - (a) T2 (ideal): **579.21 K**
> - (a) compressor efficiency: **87.25 %**
> - (b) T4 (ideal): **647.43 K**
> - (b) turbine efficiency: **81.32 %**
> - (c) W_C': **9,648.0 kW**
> - (c) gas flow: **30.460 kg/s**
> - (c) W_T': **16,418 kW**
> - (c) net power W_T'−W_C'−W_aux: **6,649.9 kW**
> - (d) Q_f: **19,780 kW**
> - (d) heat absorbed (air basis): **18,994 kW**
> - (d) combustor efficiency: **96.03 %**
> - (e) thermal efficiency: **33.62 %**
> - (e) generator efficiency: **94.74 %**
> - (e) overall efficiency: **31.85 %**
> - (f) heat rate: **11,303 kJ/kWh**
> - (f) BWR: **0.5876**

---

# Part A. Medium drills: hydroelectric

## MH1. Darcy penstock, full efficiency chain

**Given**

- HWE 520 m; TWE 380 m
- Penstock: $f_D = 0.02$, $L = 900$ m, $D = 2.2$ m; $Q = 18$ m³/s
- Turbine 88 %; generator 96 %

**Find**

- (a) gross head
- (b) velocity; friction loss
- (c) net head; penstock efficiency
- (d) water power, brake power, electric power
- (e) overall plant efficiency; check $EP = \gamma Q h_g e_p e_t e_g$

> [!success]- Answers
> - (a) gross head: **140 m**
> - (b) velocity: **4.735 m/s**
> - (b) friction loss (Darcy): **9.350 m**
> - (c) net head: **130.65 m**
> - (c) penstock efficiency: **93.32 %**
> - (d) water power: **23,070 kW**
> - (d) brake power: **20,302 kW**
> - (d) electric power: **19,490 kW**
> - (e) overall plant efficiency: **78.84 %**
> - (e) EP from γQh_g·e_p·e_t·e_g: **19,490 kW**

## MH2. English units with Morse

**Given**

- Headwater el. 1650 ft; tailwater el. 1180 ft
- Penstock: Fanning $f = 0.0055$, $L = 2400$ ft, $D = 5.5$ ft; $Q = 320$ ft³/s
- Turbine 86 %; speed 300 rpm (one unit)

**Find**

- (a) gross head
- (b) velocity; Morse friction loss
- (c) net head; penstock efficiency
- (d) water power and brake power, hp
- (e) specific speed (English); show the Darcy equation with $f_D = 4f_F$ gives the same loss

> [!success]- Answers
> - (a) gross head: **470 ft**
> - (b) velocity: **13.469 ft/s**
> - (b) friction loss (Morse): **27.065 ft**
> - (c) net head: **442.94 ft**
> - (c) penstock efficiency: **94.24 %**
> - (d) water power: **16,081 hp**
> - (d) brake power: **13,830 hp**
> - (e) specific speed (English): **17.362**
> - (e) same loss with Darcy f_D = 4f_F (check): **27.065 ft**

## MH3. Pelton from nozzle-inlet readings

**Given**

- Nozzle inlet: 2.9 MPa gauge, 25 m/s
- 2 jets, each 150 mm; $C_v = 0.98$
- Turbine 86 %; generator 95 %; 12-pole, 60 Hz generator; $\phi = 0.46$

**Find**

- (a) head on the turbine
- (b) jet velocity; flow per jet; total flow
- (c) water, brake and electric power
- (d) speed
- (e) wheel diameter
- (f) specific speed by the 0.2623 formula, and the metric value

> [!success]- Answers
> - (a) head: **327.47 m**
> - (b) jet velocity: **78.553 m/s**
> - (b) flow per jet: **1.388 m³/s**
> - (b) total flow (2 jets): **2.776 m³/s**
> - (c) water power: **8,918.8 kW**
> - (c) brake power: **7,670.2 kW**
> - (c) electric power: **7,286.7 kW**
> - (d) speed: **600 rpm**
> - (e) wheel diameter: **1.174 m**
> - (f) specific speed, 0.2623 formula: **9.894**
> - (f) metric specific speed: **37.721**

## MH4. Francis with draft tube: the three efficiencies

**Given**

- Casing inlet gauge 310 kPa; casing centre 3.2 m above tailrace
- $V_A = 5.5$ m/s; draft-tube exit $V_B = 1.8$ m/s
- $Q = 6.0$ m³/s; leakage 0.12 m³/s
- Hydraulic efficiency 90 %; overall turbine efficiency 85 %; generator 95 %

**Find**

- (a) net head
- (b) utilized head; runner hydraulic loss
- (c) volumetric and mechanical efficiency
- (d) water power, blade power, brake power, friction power
- (e) electric power

> [!success]- Answers
> - (a) net head: **36.177 m**
> - (b) utilized head: **32.559 m**
> - (b) hydraulic loss in runner: **3.618 m**
> - (c) volumetric efficiency: **98.00 %**
> - (c) mechanical efficiency: **96.37 %**
> - (d) water power: **2,129.4 kW**
> - (d) blade power: **1,878.1 kW**
> - (d) brake power: **1,810.0 kW**
> - (d) friction power: **68.140 kW**
> - (e) electric power: **1,719.5 kW**

## MH5. Flow through a gate

**Given**

- Gate centre 12 m below the headwater surface; opening 1.6 m²; $C_v = 0.97$
- HWE 250 m; TWE 168 m; friction loss 5 % of gross head
- Turbine 89 %; generator 96 %

**Find**

- (a) gate velocity; flow
- (b) gross head; net head; penstock efficiency
- (c) water power (net head); electric power
- (d) overall plant efficiency
- (e) energy in one day at this output

> [!success]- Answers
> - (a) gate velocity: **14.884 m/s**
> - (a) flow: **23.814 m³/s**
> - (b) gross head: **82 m**
> - (b) net head: **77.900 m**
> - (b) penstock efficiency: **95.00 %**
> - (c) water power (net head): **18,199 kW**
> - (c) electric power: **15,549 kW**
> - (d) overall plant efficiency: **81.17 %**
> - (e) daily energy: **373,173 kWh**

## MH6. Reservoir drawdown and a stream with no head

**Given**

- Reservoir 12 km², head 75 m; 850,000 kWh delivered in a day; overall efficiency 82 %
- Separately: an in-stream unit in a 25 m² channel flowing at 2.2 m/s, delivering 60 kW

**Find**

- (a) energy drawn from the water, kWh
- (b) volume used; drop in reservoir level
- (c) kinetic power of the stream; overall efficiency of the in-stream unit
- (d) power if the same flow fell through 6 m at 85 % overall

> [!success]- Answers
> - (a) energy drawn from water: **1,036,585 kWh**
> - (b) volume used: **5,071,977 m³**
> - (b) drop in level: **0.4227 m**
> - (c) kinetic power of stream: **133.10 kW**
> - (c) overall efficiency of in-stream unit: **45.08 %**
> - (d) power if same flow had a 6 m head at 85 %: **2,751.7 kW**

## MH7. Sizing units from specific speed

**Given**

- Net head 45 m; flow 60 m³/s; overall efficiency 88 %
- Francis units at 200 rpm; maximum English specific speed 40 (0.2623 formula); 60 Hz

**Find**

- (a) total power available
- (b) maximum power per unit; number of units
- (c) actual power per unit; actual specific speed (English and metric)
- (d) generator poles
- (e) runner diameter at $\phi = 0.75$

> [!success]- Answers
> - (a) total power available: **23,309 kW**
> - (b) max power per unit: **7,897.6 kW**
> - (b) units needed: **3**
> - (c) power per unit: **7,769.5 kW**
> - (c) actual specific speed (English): **39.674**
> - (c) metric specific speed: **151.31**
> - (d) poles: **36**
> - (e) runner diameter at φ = 0.75: **2.128 m**

## MH8. Monthly flows and pumped storage

**Given**

- Monthly runoff, million m³ (Jan to Dec): 30, 22, 18, 12, 8, 15, 45, 80, 95, 70, 50, 38; 30-day months
- Head 60 m; overall efficiency 85 %
- Separately: a pumped-storage plant moves 2.5 million m³ through 110 m; pump-motor 86 %, turbine-generator 89 %

**Find**

- (a) mean flow; minimum monthly flow
- (b) power at mean flow; firm power (minimum month, no storage)
- (c) flow equalled or exceeded 50 % of the time (flow duration curve, 6th of 12 ranked months)
- (d) pumping energy, generated energy, round-trip efficiency

> [!success]- Answers
> - (a) mean flow: **15.529 m³/s**
> - (a) minimum monthly flow: **3.086 m³/s**
> - (b) power at mean flow: **7,769.1 kW**
> - (b) firm power (minimum month, no storage): **1,544.2 kW**
> - (c) flow equalled or exceeded 50 % of the time: **14.660 m³/s**
> - (d) pumping energy: **871,366 kWh**
> - (d) generated energy: **666,944 kWh**
> - (d) round-trip efficiency: **76.54 %**

## MH9. Leakage, Morse loss and reaction head

**Given**

- $Q = 4.5$ m³/s; leakage 0.09 m³/s; hydraulic 91 %; mechanical 97 %; generator 95 %
- Casing inlet gauge 340 kPa; casing 2.5 m above tailrace; inlet velocity = penstock velocity; draft-tube exit 1.2 m/s
- Penstock: Fanning $f = 0.005$, $L = 320$ m, $D = 1.3$ m
- Tailrace channel: 15 m², 1.8 m/s

**Find**

- (a) volumetric efficiency; overall turbine efficiency
- (b) inlet velocity; net head; utilized head
- (c) Morse friction loss; gross head needed (take gross = net + penstock loss)
- (d) brake power; electric power
- (e) kinetic power carried by the tailrace channel

> [!success]- Answers
> - (a) volumetric efficiency: **98.00 %**
> - (a) overall turbine efficiency: **86.50 %**
> - (b) casing-inlet velocity (= penstock velocity): **3.390 m/s**
> - (b) net head: **37.671 m**
> - (b) utilized head: **34.281 m**
> - (c) penstock velocity: **3.390 m/s**
> - (c) friction loss (Morse): **2.884 m**
> - (c) gross head needed: **40.555 m**
> - (d) brake power: **1,438.6 kW**
> - (d) electric power: **1,366.6 kW**
> - (e) kinetic power of the 15 m², 1.8 m/s tailrace channel: **43.740 kW**

---

# Part B. Tough: gas turbine with the air table

> [!note] Use your Table A-17
> Interpolate linearly. The answers show the bracketing rows used, so you can check your lookups.

## TG1. Find the fuel-air ratio for a set TIT

**Given**

- Inlet 300 K; $r_p = 10$; $e_C = 0.86$; $e_T = 0.88$
- Turbine inlet 1300 K; combustor efficiency 97 %; $Q_h$ = 45,000 kJ/kg
- **Fuel included** in the turbine flow
- Generator output 25 MW, generator 97 %; auxiliaries 300 kW

**Find**

- (a) $h_2$, $h_2'$, $T_2'$
- (b) $h_3$; F/A from $(1 + F/A)h_3 - h_2' = e_{cc}(F/A)Q_h$; A/F
- (c) $h_4$, $h_4'$, $T_4'$
- (d) $w_{\text{net}}$ per kg air; BWR
- (e) air flow; fuel in kg/h
- (f) thermal efficiency, overall efficiency, heat rate
- (g) exhaust temperature available to an HRSG

> [!success]- Answers
> **Table A-17 rows used** ($T$ K, $h$ kJ/kg, $P_r$):
>
> | $T$ | $h$ | $P_r$ |
> |---|---|---|
> | 570 | 575.59 | 13.5 |
> | 580 | 586.04 | 14.38 |
> | 610 | 617.53 | 17.3 |
> | 620 | 628.07 | 18.36 |
> | 720 | 734.82 | 32.02 |
> | 730 | 745.62 | 33.72 |
> | 780 | 800.03 | 43.35 |
> | 800 | 821.95 | 47.75 |
> | 1300 | 1395.97 | 330.9 |
>
> - (a) h2: **579.87 kJ/kg**
> - (a) h2': **625.39 kJ/kg**
> - (a) T2': **617.46 K**
> - (b) h3: **1,396.0 kJ/kg**
> - (b) fuel-air ratio: **0.01824**
> - (b) air-fuel ratio: **54.834**
> - (c) h4: **741.62 kJ/kg**
> - (c) h4': **820.14 kJ/kg**
> - (c) T4': **798.35 K**
> - (d) w_net per kg air: **261.13 kJ/kg**
> - (d) BWR: **0.5546**
> - (e) air flow: **99.848 kg/s**
> - (e) fuel: **6,555.3 kg/h**
> - (f) thermal efficiency, W_net' (after aux) / Q_f: **31.45 %**
> - (f) overall efficiency: **30.51 %**
> - (f) heat rate: **11,800 kJ/kWh**
> - (g) exhaust temperature for HRSG design: **798.35 K**

## TG2. Regenerative cycle on the air table

**Given**

- Inlet 300 K; $r_p = 7$; $e_C = 0.85$; $e_T = 0.87$; TIT 1200 K
- Regenerator effectiveness 75 % (on enthalpies); combustor efficiency 98 %
- Net output 8 MW; fuel mass neglected in (a) to (f)

**Find**

- (a) $h_2$, $h_2'$, $T_2'$
- (b) $P_{r3}$, $h_4$, $h_4'$, $T_4'$
- (c) $h_x$, $T_x$, $h_y$, $T_y$
- (d) $w_{\text{net}}$; fuel heat per kg air; efficiency
- (e) efficiency without the regenerator
- (f) air flow, air rate, work ratio
- (g) F/A with fuel included ($Q_h$ = 43,000, same $e_{cc}$, heat from $h_x$ to $h_3$); fuel in kg/h

> [!success]- Answers
> **Table A-17 rows used** ($T$ K, $h$ kJ/kg, $P_r$):
>
> | $T$ | $h$ | $P_r$ |
> |---|---|---|
> | 520 | 523.63 | 9.684 |
> | 530 | 533.98 | 10.37 |
> | 550 | 554.74 | 11.86 |
> | 560 | 565.17 | 12.66 |
> | 610 | 617.53 | 17.3 |
> | 620 | 628.07 | 18.36 |
> | 730 | 745.62 | 33.72 |
> | 740 | 756.44 | 35.5 |
> | 780 | 800.03 | 43.35 |
> | 800 | 821.95 | 47.75 |
> | 1200 | 1277.79 | 238.0 |
>
> - (a) h2: **523.90 kJ/kg**
> - (a) h2': **563.38 kJ/kg**
> - (a) T2': **558.28 K**
> - (b) Pr3: **238**
> - (b) h4: **747.32 kJ/kg**
> - (b) h4': **816.28 kJ/kg**
> - (b) T4': **794.83 K**
> - (c) h_x: **753.06 kJ/kg**
> - (c) T_x: **736.87 K**
> - (c) h_y: **626.61 kJ/kg**
> - (c) T_y: **618.61 K**
> - (d) w_net: **198.32 kJ/kg**
> - (d) fuel heat per kg air: **535.44 kJ/kg**
> - (d) efficiency: **37.04 %**
> - (e) efficiency without regenerator: **27.20 %**
> - (f) air flow: **40.339 kg/s**
> - (f) air rate: **18.153 kg/kWh**
> - (f) work ratio: **0.4297**
> - (g) fuel-air ratio, fuel included, Q_h = 43,000: **0.01284**
> - (g) fuel: **1,864.9 kg/h**

## TG3. Two-stage compression and expansion on the air table

**Given**

- 100 kPa, 300 K inlet; overall pressure ratio 16
- Two compressor stages ($e_C = 0.85$ each), perfect intercooling to 300 K
- Two turbine stages ($e_T = 0.88$ each), reheat to 1400 K; TIT 1400 K
- Optional 80 % regenerator (on enthalpies)

**Find**

- (a) intermediate pressure
- (b) $h_2$, $h_2'$ per stage; total $w_C$
- (c) $h_4$, $h_4'$, $T_4'$ per stage; total $w_T$
- (d) $w_{\text{net}}$; BWR
- (e) efficiency without regenerator
- (f) efficiency with the 80 % regenerator
- (g) simple cycle at $r_p = 16$ with the same machines: $w_{\text{net}}$ and efficiency

> [!success]- Answers
> **Table A-17 rows used** ($T$ K, $h$ kJ/kg, $P_r$):
>
> | $T$ | $h$ | $P_r$ |
> |---|---|---|
> | 440 | 441.61 | 5.332 |
> | 450 | 451.80 | 5.775 |
> | 470 | 472.24 | 6.742 |
> | 480 | 482.49 | 7.268 |
> | 650 | 659.84 | 21.86 |
> | 660 | 670.47 | 23.13 |
> | 690 | 702.52 | 27.29 |
> | 700 | 713.27 | 28.8 |
> | 980 | 1023.25 | 105.2 |
> | 1000 | 1046.04 | 114.0 |
> | 1040 | 1091.85 | 133.3 |
> | 1060 | 1114.86 | 143.9 |
> | 1400 | 1515.42 | 450.5 |
>
> - (a) P_x: **400 kPa**
> - (b) h2 (isentropic, each stage): **446.49 kJ/kg**
> - (b) h2': **472.30 kJ/kg**
> - (b) total w_C: **344.23 kJ/kg**
> - (c) h4 (isentropic, each stage): **1,042.5 kJ/kg**
> - (c) h4': **1,099.2 kJ/kg**
> - (c) T4': **1,046.4 K**
> - (c) total w_T: **832.38 kJ/kg**
> - (d) w_net: **488.15 kJ/kg**
> - (d) BWR: **0.4135**
> - (e) efficiency, no regenerator: **33.45 %**
> - (f) efficiency, 80 % regenerator: **50.97 %**
> - (g) simple cycle r_p=16: w_net: **283.70 kJ/kg**
> - (g) simple cycle efficiency: **35.96 %**

---

# Part C. Tough: hydroelectric

## TH1. Design a Pelton installation from scratch

**Given**

- Headwater el. 820 m; nozzle el. 445 m; penstock loss 8 % of gross head
- Penstock length 1500 m, Fanning $f = 0.0045$ (Morse)
- Output 12 MW shaft at 85 % overall
- $C_v = 0.98$; $\phi = 0.46$; jet = wheel diameter / 12; 60 Hz; target speed about 430 rpm

**Find**

- (a) gross and net head
- (b) flow
- (c) penstock diameter; penstock velocity
- (d) poles (nearest even number to the target speed) and synchronous speed
- (e) wheel and jet diameter
- (f) number of jets (round up)
- (g) specific speed (0.2623 formula) and metric value

> [!success]- Answers
> - (a) gross head: **375 m**
> - (a) net head: **345 m**
> - (b) flow: **4.171 m³/s**
> - (c) penstock diameter: **1.053 m**
> - (c) penstock velocity: **4.791 m/s**
> - (d) poles: **16**
> - (d) synchronous speed: **450 rpm**
> - (e) wheel diameter: **1.606 m**
> - (e) jet diameter: **0.1339 m**
> - (f) jets: **4**
> - (g) specific speed (0.2623 formula): **8.696**
> - (g) metric: **33.166**

## TH2. Francis test with leakage and friction power

**Given**

- Casing inlet: gauge 265 kPa, 2.4 m above tailrace, inlet diameter 1.6 m
- Draft-tube exit diameter 2.6 m; $Q = 9.0$ m³/s
- Hydraulic efficiency 92 %; leakage 0.18 m³/s; bearing friction 95 kW; generator 96 %

**Find**

- (a) $V_A$ and $V_B$
- (b) net head
- (c) utilized head; volumetric efficiency
- (d) blade power ($\gamma (Q - Q_L) h_u$); brake power; mechanical efficiency
- (e) overall turbine efficiency $e_h e_m e_v$; check against $BP/WP$
- (f) electric power

> [!success]- Answers
> - (a) V_A: **4.476 m/s**
> - (a) V_B: **1.695 m/s**
> - (b) net head: **30.288 m**
> - (c) utilized head: **27.865 m**
> - (c) volumetric efficiency: **98.00 %**
> - (d) blade power: **2,411.0 kW**
> - (d) brake power: **2,316.0 kW**
> - (d) mechanical efficiency: **96.06 %**
> - (e) overall turbine efficiency (e_h e_m e_v): **86.61 %**
> - (e) check BP/WP: **86.61 %**
> - (f) electric power: **2,223.4 kW**

## TH3. Site study from monthly runoff

**Given**

- Monthly runoff, million m³ (Jan to Dec): 62, 48, 40, 28, 20, 35, 90, 140, 165, 120, 95, 75; 30-day months
- Head 110 m; overall 86 %; units at 360 rpm, 60 Hz; maximum metric specific speed 100

**Find**

- (a) firm flow and firm power
- (b) mean flow; power at mean flow (take as installed capacity)
- (c) maximum power per unit; number of units; actual metric and English specific speed
- (d) poles
- (e) annual energy if each month's flow is used up to the mean flow (360-day year); capacity factor
- (f) output of an in-stream unit in a 40 m² downstream channel at 1.5 m/s, 40 % overall

> [!success]- Answers
> - (a) firm flow: **7.716 m³/s**
> - (a) firm power: **7,160.7 kW**
> - (b) mean flow: **29.514 m³/s**
> - (b) power at mean flow (installed capacity): **27,390 kW**
> - (c) max power per unit at N_s = 100 (metric): **9,792.1 kW**
> - (c) units: **3**
> - (c) actual metric specific speed: **96.559**
> - (c) English value: **25.318**
> - (d) poles: **20**
> - (e) annual energy, run-of-river (flow capped at mean): **178,000,542 kWh**
> - (e) capacity factor (360-day year): **75.22 %**
> - (f) in-stream unit in 40 m² channel at 1.5 m/s, 40 % overall: **27 kW**

## TH4. Pumped storage cycle

**Given**

- Upper reservoir area 0.35 km², usable drawdown 18 m
- Gross head 320 m; penstock loss 4 % of gross (adds when pumping, subtracts when generating)
- Pump-motor 84 %; turbine-generator 88 %; pumping power 900 MW; generating period 6 h

**Find**

- (a) volume stored
- (b) generating head; energy generated, kWh
- (c) pumping head; pumping energy; pumping time
- (d) round-trip efficiency
- (e) average generating output; generating flow

> [!success]- Answers
> - (a) volume stored: **6,300,000 m³**
> - (b) generating head: **307.20 m**
> - (b) energy generated: **4,640,993 kWh**
> - (c) pumping head: **332.80 m**
> - (c) pumping energy: **6,801,600 kWh**
> - (c) pumping time at 900 MW: **7.557 h**
> - (d) round-trip efficiency: **68.23 %**
> - (e) average output over 6 h: **773,499 kW**
> - (e) generating flow: **291.67 m³/s**

## TH5. Gate, Darcy penstock, English cross-check

**Given**

- Gate centre 18 m below headwater; effective opening 2.2 m²; $C_v = 0.98$
- HWE 310 m; TWE 226 m
- Penstock $f_D = 0.018$, $L = 640$ m, $D = 2.4$ m
- Turbine 90 %; generator 97 %

**Find**

- (a) gate velocity; flow
- (b) penstock velocity; Darcy loss
- (c) net head; penstock efficiency
- (d) water power in kW and in hp (convert $Q$ and $h$ to ft units)
- (e) electric power
- (f) the Fanning factor that gives the same loss with Morse

> [!success]- Answers
> - (a) gate velocity: **18.417 m/s**
> - (a) flow: **40.517 m³/s**
> - (b) penstock velocity: **8.956 m/s**
> - (b) Darcy loss: **19.624 m**
> - (c) net head: **64.376 m**
> - (c) penstock efficiency: **76.64 %**
> - (d) water power: **25,587 kW**
> - (d) water power in hp (English units): **34,286 hp**
> - (e) electric power: **22,338 kW**
> - (f) Morse f_F that gives the same loss: **0.00450**

## TH6. Four-jet Pelton in English units

**Given**

- Nozzle inlet: 480 psi gauge, 30 ft/s
- 4 jets, each 7 in.; $C_v = 0.97$
- Turbine 88 %; 360 rpm; $\phi = 0.45$; 60 Hz

**Find**

- (a) head, ft
- (b) jet velocity; total flow, ft³/s
- (c) water power and brake power, hp
- (d) specific speed per jet (English, power per jet)
- (e) wheel diameter, ft
- (f) poles

> [!success]- Answers
> - (a) head: **1,121.7 ft**
> - (b) jet velocity: **260.60 ft/s**
> - (b) total flow: **278.58 ft³/s**
> - (c) water power: **35,453 hp**
> - (c) brake power: **31,198 hp**
> - (d) specific speed per jet (English): **4.898**
> - (e) wheel diameter: **6.414 ft**
> - (f) poles: **20**

---

# Part D. Ericsson, Stirling and new constants

> [!note] Formulas
> §4.7 to 4.10 of the reading pack. $R_u = 8.314$ kJ/kmol·K.

## SE1. Unknown gas from two constants

**Given**

- An ideal gas with $c_p = 1.039$ kJ/kg·K and $k = 1.4$

**Find**

- (a) $c_v$
- (b) $R$
- (c) molar mass, and which gas it is

> [!success]- Answers
> - (a) $c_v$: **0.7421 kJ/kg·K**
> - (b) $R$: **0.2969 kJ/kg·K**
> - (c) $M$: **28.0 kg/kmol** (nitrogen)

## SE2. Ericsson cycle with nitrogen

**Given**

- Nitrogen, $R = 0.2968$, $c_p = 1.039$ kJ/kg·K; 2 kg/s
- $T_L = 310$ K; $T_H = 1100$ K; pressure ratio 6

**Find**

- (a) heat supplied and heat rejected, kW
- (b) net power and efficiency (ideal regenerator)
- (c) regenerator duty, kW
- (d) efficiency without the regenerator

> [!success]- Answers
> - (a) $\dot Q_H$: **1,169.9 kW**; $\dot Q_L$: **329.71 kW**
> - (b) $\dot W$: **840.23 kW**; $e$: **71.82 %**
> - (c) regenerator: **1,641.6 kW**
> - (d) no regenerator: **29.88 %**

## SE3. Helium Stirling engine

**Given**

- Helium, $M = 4.003$, $k = 1.667$; 0.02 kg per cycle
- $T_L = 320$ K; $T_H = 900$ K; volume ratio 3
- $P_1 = 1$ MPa at the largest volume and $T_L$; 25 cycles/s

**Find**

- (a) $R$, $c_v$, $c_p$
- (b) $V_1$, $V_2$, $P_2$, $P_3$, $P_4$
- (c) $Q_H$, $Q_L$, $W$ per cycle; efficiency
- (d) power
- (e) regenerator heat per cycle; efficiency without it

> [!success]- Answers
> - (a) $R$: **2.0769**; $c_v$: **3.1154**; $c_p$: **5.1924 kJ/kg·K**
> - (b) $V_1$: **0.013292 m³**; $V_2$: **0.004431 m³**; $P_2$: **3000 kPa**; $P_3$: **8437.5 kPa**; $P_4$: **2812.5 kPa**
> - (c) $Q_H$: **41.07 kJ**; $Q_L$: **14.60 kJ**; $W$: **26.47 kJ**; $e$: **64.44 %**
> - (d) power: **661.7 kW**
> - (e) regenerator: **36.14 kJ**; no regenerator: **34.28 %**

## SE4. Brayton with helium vs air

**Given**

- Ideal closed Brayton cycle; $T_1 = 300$ K; $r_p = 4$; $T_3 = 1000$ K
- Run once with helium ($M = 4.003$, $k = 1.667$), once with air

**Find**

- (a) $c_p$ of helium
- (b) for each gas: $T_2$, $T_4$, $w_C$, $w_T$, $w_{\text{net}}$, efficiency

> [!success]- Answers
> - (a) helium $c_p$: **5.1924 kJ/kg·K**
> - (b) helium: $r_p^{(k-1)/k}$ = **1.7411**; $T_2$: **522.33 K**; $T_4$: **574.35 K**; $w_C$: **1,154.4**; $w_T$: **2,210.1**; $w_{\text{net}}$: **1,055.7 kJ/kg**; $e$: **42.57 %**
> - (b) air: $r_p^{(k-1)/k}$ = **1.4860**; $T_2$: **445.80 K**; $T_4$: **672.95 K**; $w_C$: **146.53**; $w_T$: **328.69**; $w_{\text{net}}$: **182.16 kJ/kg**; $e$: **32.70 %**
> - Same pressure ratio, very different answers: $k$ changes the exponent, $c_p$ changes the work per kg.

## SE5. Argon: isothermal and constant-volume processes

**Given**

- Argon, $R = 0.2081$ kJ/kg·K, $k = 1.667$; 0.5 kg at 300 K, 100 kPa

**Find**

- (a) $c_v$ and $c_p$
- (b) initial volume; volume after isothermal compression to 500 kPa
- (c) isothermal compression work
- (d) heat to raise the gas from 300 K to 600 K at constant volume, and at constant pressure

> [!success]- Answers
> - (a) $c_v$: **0.3122**; $c_p$: **0.5203 kJ/kg·K**
> - (b) $V_1$: **0.3122 m³**; $V_2$: **0.06243 m³**
> - (c) $W$: **50.24 kJ** (done on the gas)
> - (d) constant volume: **46.82 kJ**; constant pressure: **78.04 kJ**

## SE6. Stirling in English units

**Given**

- Air, $R = 53.34$ ft·lbf/lbm·R, $c_v = 0.171$ Btu/lbm·R
- $T_L = 80$ °F; $T_H = 1040$ °F; volume ratio 4

**Find**

- (a) $T_L$, $T_H$ in R
- (b) net work and heat supplied, Btu/lbm
- (c) efficiency (check with Carnot)
- (d) regenerator heat, Btu/lbm

> [!success]- Answers
> - (a) **540 R**, **1500 R**
> - (b) $w$: **91.22 Btu/lbm**; $q_H$: **142.54 Btu/lbm**
> - (c) **64.00 %** ($1 - 540/1500$)
> - (d) regenerator: **164.16 Btu/lbm**

---

# Formula coverage map

| Formula | Used in |
|---|---|
| Pressure ratio | MG1, MG2, MG5, MG6 (4) |
| Isentropic temperatures (cold air) | MG1, MG2, MG3, MG5, MG6, MG9 (6) |
| Isentropic states, air table (Pr) | MG4, TG1, TG2, TG3 (4) |
| Gas flow ṁa(1+F/A) | MG4, MG9, TG1 (3) |
| Compressor work (actual W_C/e_C) | MG1, MG3, MG4, MG5, MG9, TG1, TG2, TG3 (8) |
| Heat supplied by fuel | MG4, MG7, MG8, MG9, TG1, TG2 (6) |
| Combustor balance | MG4, TG1, TG2 (3) |
| Turbine work (actual e_T W_T) | MG1, MG3, MG4, MG9, TG1, TG2, TG3 (7) |
| Compressor efficiency | MG3, MG5, MG8, MG9, TG1, TG2, TG3 (7) |
| Turbine efficiency | MG3, MG5, MG8, MG9, TG1, TG2, TG3 (7) |
| Net work with auxiliaries | MG4, MG9, TG1 (3) |
| Thermal and overall efficiency | MG3, MG4, MG7, MG8, MG9, TG1 (6) |
| Ideal Brayton efficiency | MG1, MG2, MG3, MG5, MG6 (5) |
| Combustor efficiency | MG4, MG8, MG9, TG2 (4) |
| Back work ratio | MG1, MG3, MG4, MG6, MG8, MG9, TG1, TG3 (8) |
| Work ratio | MG1, MG3, MG8, TG2 (4) |
| Air rate | MG1, MG3, MG8, TG2 (4) |
| Net plant heat rate | MG3, MG4, MG7, MG8, MG9, TG1 (6) |
| Regenerator effectiveness | MG2, MG6, MG8, TG2, TG3 (5) |
| Closed cycle Q_A, Q_R, W_net | MG2, MG5, MG6 (3) |
| Actual states, air table | MG4, TG1, TG2, TG3 (4) |
| Combined cycle, all heat recovered | MG3, MG7, MG8 (3) |
| Brayton work and heat (cold air) | MG1, MG2, MG3, MG6 (4) |
| Pressure ratio for maximum work | MG1, MG2, MG3 (3) |
| Ideal regenerator efficiency | MG1, MG2, MG3 (3) |
| Optimum intermediate pressure | MG2, MG5, MG6, TG3 (4) |
| Mass flow from volume flow | MG1, MG3, MG5 (3) |
| HRSG balance | MG3, MG7, MG8 (3) |
| Combined cycle with e_HR | MG3, MG7, MG8 (3) |
| Gross head | MH1, MH2, MH5, TH1, TH5 (5) |
| Darcy friction loss | MH1, MH2, TH5 (3) |
| Morse friction loss | MH2, MH9, TH1, TH5 (4) |
| Net head | MH1, MH2, MH5, MH9, TH1, TH4, TH5 (7) |
| Penstock efficiency | MH1, MH2, MH5, TH5 (4) |
| Velocity through a gate / jet | MH3, MH5, TH1, TH5, TH6 (5) |
| Head on an impulse turbine | MH3, TH1, TH6 (3) |
| Head on a reaction turbine | MH4, MH9, TH2 (3) |
| Utilized head | MH4, MH9, TH2 (3) |
| Water power | MH1, MH2, MH3, MH4, MH5, MH6, MH7, MH8, TH1, TH2, TH3, TH4, TH5, TH6 (14) |
| Brake power | MH1, MH2, MH3, MH4, MH7, MH9, TH2, TH6 (8) |
| Generator output | MH1, MH3, MH4, MH5, MH8, MH9, TH2, TH3, TH4, TH5 (10) |
| Plant output from gross head | MH1, MH5, TH5 (3) |
| Hydraulic efficiency | MH4, MH9, TH2 (3) |
| Volumetric efficiency | MH4, MH9, TH2 (3) |
| Mechanical efficiency | MH4, MH9, TH2 (3) |
| Overall turbine efficiency | MH4, MH9, TH2 (3) |
| Kinetic power of a stream | MH6, MH9, TH3 (3) |
| Reservoir drawdown energy | MH6, MH8, TH4 (3) |
| Generator speed 120f/P | MH3, MH7, TH1, TH3, TH6 (5) |
| Peripheral coefficient | MH3, MH7, TH1, TH6 (4) |
| Specific speed, English | MH2, MH7, TH6 (3) |
| Specific speed, 0.2623 formula | MH3, MH7, TH1, TH3 (4) |
| Metric specific speed | MH3, MH7, TH1, TH3 (4) |
