---
type: drill-set
generated: drill_to_md
drill: ppe-gas-turbine
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Gas Turbine Power Plants (Agulan L5.0, Mallare Deck 5, Capote & Mandawe Ch. 5, ALCO Nos. 1-13, Labra pp. 32-36)"
companion: "[[Gas Turbine Power Plants]]"
tags:
  - drill
---
# Gas Turbine Power Plants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Gas Turbine Power Plants]].

## Formulas from memory

> [!question]- GF1. Compressor exit temperature, ideal (cold air)
> $T_2 = T_1 r_p^{(k-1)/k}$, with $(k-1)/k = 0.2857$ for air

> [!question]- GF2. Turbine exit temperature, ideal (cold air)
> $T_4 = T_3 / r_p^{(k-1)/k}$

> [!question]- GF3. Actual compressor exit temperature
> $T_2' = T_1 + (T_2 - T_1)/e_C$ (compressor efficiency divides)

> [!question]- GF4. Actual turbine exit temperature
> $T_4' = T_3 - e_T(T_3 - T_4)$ (turbine efficiency multiplies)

> [!question]- GF5. Compressor and turbine work
> $W_C' = \dot m_a c_p(T_2' - T_1)$; $W_T' = \dot m_g c_p(T_3 - T_4')$; $W_{\text{net}} = W_T' - W_C'$

> [!question]- GF6. Heat added, fuel neglected
> $q_A = c_p(T_3 - T_2')$ (from the actual compressor exit)

> [!question]- GF7. Ideal Brayton efficiency
> $e = 1 - 1/r_p^{(k-1)/k} = 1 - T_1/T_2$; depends on $r_p$ only

> [!question]- GF8. Back work ratio and work ratio
> $\text{BWR} = W_C'/W_T'$; work ratio $= W_{\text{net}}/W_T' = 1 - \text{BWR}$

> [!question]- GF9. Air rate and heat rate
> Air rate $= 3600/w_{\text{net}}$ kg/kWh; heat rate $= 3600/e_t$ kJ/kWh

> [!question]- GF10. Mass flow from volume flow
> $\dot m = P\dot V/(RT)$, absolute $P$ and $T$

> [!question]- GF11. Gas flow with the fuel included
> $\dot m_g = \dot m_a(1 + F/A)$; $Q_f = \dot m_a (F/A) Q_h$

> [!question]- GF12. Regenerator effectiveness
> $e_{rg} = (T_x - T_2')/(T_4' - T_2')$; heat added $q_A = c_p(T_3 - T_x)$

> [!question]- GF13. Pressure ratio for maximum net work
> $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]}$, where $T_2 = T_4 = \sqrt{T_1 T_3}$

> [!question]- GF14. Efficiency with an ideal regenerator
> $e = 1 - (T_1/T_3)\, r_p^{(k-1)/k}$

> [!question]- GF15. Combined cycle efficiency
> $e_{cc} = e_{GT} + e_{ST}(1 - e_{GT})$, all exhaust heat recovered; multiply the second term by $e_{HR}$ if only part is

> [!question]- GF16. Optimum intermediate pressure, two-stage compression
> $P_x = \sqrt{P_1 P_2}$; each stage has ratio $\sqrt{r_p}$

> [!question]- GF17. Split-shaft (double-shaft) gas turbine energy balance
> $W_{\text{CT}}' = W_C'$ (so $T_3 - T_4' = T_2' - T_1$ for constant $c_p$); $W_{\text{net}}' = W_{\text{PT}}'$; $e_t = W_{\text{PT}}'/Q_A$

> [!question]- GF18. Combustor efficiency with kinetic energy change
> $\eta_{cc} = \dfrac{c_p(T_{\text{out}} - T_{\text{in}}) + (V_{\text{out}}^2 - V_{\text{in}}^2)/2000}{(F/A)\,Q_h}$

> [!question]- GF19. Turbine pressure ratio when combustor pressure drop $\Delta P$ is given
> $P_3 = r_p P_1 - \Delta P$; $r_{p,T} = P_3 / P_4 < r_p$


## Lesson worked problems (lesson numbers)

### GE1

**Lesson problem 1.** A gas turbine unit produces 600 kW at inlet conditions 100 kPa and 300 K, pressure ratio 10. The fuel has a heating value of 44102 kJ/kg and the fuel-air ratio is 0.015. Use the cold-air standard ($c_p = 1.005$, $k = 1.4$), ideal compressor and turbine, fuel mass neglected in the turbine flow. Calculate the air flow rate, the turbine work, the compressor work and the thermal efficiency.

> [!question]- Part 1. Find $T_2$, the heat added per kg of air $q_A$, and $T_3$.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $q_A = (F/A)Q_h$
>
> $q_A = c_p(T_3 - T_2)$, so $T_3 = T_2 + q_A/c_p$
>
> **Work**
>
> $r_p^{0.2857} = 10^{0.2857} = 1.93070$
>
> $T_2 = (300)(1.93070) = 579.21\ \text{K}$
>
> $q_A = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $T_3 = 579.21 + 661.53/1.005 = 1,237.45\ \text{K}$
>
> **Answer:** $T_2 = 579.21$ K; $q_A = 661.53$ kJ/kg; $T_3 = 1,237.45$ K

> [!question]- Part 2. Find $T_4$ and the net work per kg of air.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $q_A = (F/A)Q_h$
>
> $q_A = c_p(T_3 - T_2)$, so $T_3 = T_2 + q_A/c_p$
>
> $T_4 = T_3/r_p^{0.2857}$
>
> $w_C = c_p(T_2 - T_1)$; $w_T = c_p(T_3 - T_4)$; $w_{\text{net}} = w_T - w_C$
>
> **Work**
>
> $r_p^{0.2857} = 10^{0.2857} = 1.93070$
>
> $T_2 = (300)(1.93070) = 579.21\ \text{K}$
>
> $q_A = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $T_3 = 579.21 + 661.53/1.005 = 1,237.45\ \text{K}$
>
> $T_4 = 1,237.45/1.93070 = 640.93\ \text{K}$
>
> $w_C = 1.005(579.21 - 300) = 280.61\ \text{kJ/kg}$
>
> $w_T = 1.005(1,237.45 - 640.93) = 599.50\ \text{kJ/kg}$
>
> $w_{\text{net}} = 599.50 - 280.61 = 318.89\ \text{kJ/kg}$
>
> **Answer:** $T_4 = 640.93$ K; $w_net = 318.89$ kJ/kg

> [!question]- Part 3. Find the air flow and the turbine and compressor powers.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $q_A = (F/A)Q_h$
>
> $q_A = c_p(T_3 - T_2)$, so $T_3 = T_2 + q_A/c_p$
>
> $T_4 = T_3/r_p^{0.2857}$
>
> $w_C = c_p(T_2 - T_1)$; $w_T = c_p(T_3 - T_4)$; $w_{\text{net}} = w_T - w_C$
>
> $\dot m_a = \dot W_{\text{net}}/w_{\text{net}}$
>
> $W_T = \dot m_a w_T$; $W_C = \dot m_a w_C$
>
> **Work**
>
> $r_p^{0.2857} = 10^{0.2857} = 1.93070$
>
> $T_2 = (300)(1.93070) = 579.21\ \text{K}$
>
> $q_A = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $T_3 = 579.21 + 661.53/1.005 = 1,237.45\ \text{K}$
>
> $T_4 = 1,237.45/1.93070 = 640.93\ \text{K}$
>
> $w_C = 1.005(579.21 - 300) = 280.61\ \text{kJ/kg}$
>
> $w_T = 1.005(1,237.45 - 640.93) = 599.50\ \text{kJ/kg}$
>
> $w_{\text{net}} = 599.50 - 280.61 = 318.89\ \text{kJ/kg}$
>
> $\dot m_a = 600/318.89 = 1.8815\ \text{kg/s}$
>
> $W_T = (1.8815)(599.50) = 1,128.0\ \text{kW}$
>
> $W_C = (1.8815)(280.61) = 528.0\ \text{kW}$
>
> **Answer:** $m_a = 1.8815$ kg/s; $W_T = 1,128.0$ kW; $W_C = 528.0$ kW

> [!question]- Part 4. Find the thermal efficiency.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $q_A = (F/A)Q_h$
>
> $q_A = c_p(T_3 - T_2)$, so $T_3 = T_2 + q_A/c_p$
>
> $T_4 = T_3/r_p^{0.2857}$
>
> $w_C = c_p(T_2 - T_1)$; $w_T = c_p(T_3 - T_4)$; $w_{\text{net}} = w_T - w_C$
>
> $\dot m_a = \dot W_{\text{net}}/w_{\text{net}}$
>
> $W_T = \dot m_a w_T$; $W_C = \dot m_a w_C$
>
> $e_t = w_{\text{net}}/q_A$
>
> **Work**
>
> $r_p^{0.2857} = 10^{0.2857} = 1.93070$
>
> $T_2 = (300)(1.93070) = 579.21\ \text{K}$
>
> $q_A = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $T_3 = 579.21 + 661.53/1.005 = 1,237.45\ \text{K}$
>
> $T_4 = 1,237.45/1.93070 = 640.93\ \text{K}$
>
> $w_C = 1.005(579.21 - 300) = 280.61\ \text{kJ/kg}$
>
> $w_T = 1.005(1,237.45 - 640.93) = 599.50\ \text{kJ/kg}$
>
> $w_{\text{net}} = 599.50 - 280.61 = 318.89\ \text{kJ/kg}$
>
> $\dot m_a = 600/318.89 = 1.8815\ \text{kg/s}$
>
> $W_T = (1.8815)(599.50) = 1,128.0\ \text{kW}$
>
> $W_C = (1.8815)(280.61) = 528.0\ \text{kW}$
>
> $e_t = 318.89/661.53 = 48.21\ \%$
>
> **Answer:** $e_t = 48.21$ %

### GE2

**Lesson problem 2.** The unit of problem 1 (600 kW, inlet 100 kPa and 300 K, pressure ratio 10, $Q_h = 44102$ kJ/kg, $F/A = 0.015$) is analysed with the air table, fuel mass included. Table values: at 300 K, $h_1 = 300.19$ kJ/kg and $P_{r1} = 1.3860$. At 570 K, $h = 575.59$, $P_r = 13.50$; at 580 K, $h = 586.04$, $P_r = 14.38$. At 1140 K, $h = 1207.57$, $P_r = 193.1$; at 1160 K, $h = 1230.92$, $P_r = 207.2$. At 630 K, $h = 638.63$, $P_r = 19.84$; at 640 K, $h = 649.22$, $P_r = 20.64$. Interpolate linearly. Find the air flow rate, turbine and compressor powers and the thermal efficiency.

> [!question]- Part 1. Find $P_{r2}$ and $h_2$.
> **Hint**
>
> $P_{r2} = P_{r1}\,r_p$
>
> $h_2$ by interpolation on $P_r$ between the 570 K and 580 K rows
>
> **Work**
>
> $P_{r2} = (1.3860)(10) = 13.860$
>
> $h_2 = 575.59 + \dfrac{ 13.860 - 13.50}{14.38 - 13.50}(586.04 - 575.59) = 579.87\ \text{kJ/kg}$
>
> **Answer:** $P_r2 = 13.860$; $h_2 = 579.87$ kJ/kg

> [!question]- Part 2. Find $h_3$ from the combustor energy balance.
> **Hint**
>
> $P_{r2} = P_{r1}\,r_p$
>
> $h_2$ by interpolation on $P_r$ between the 570 K and 580 K rows
>
> $(1 + F/A)h_3 = h_2 + (F/A)Q_h$
>
> **Work**
>
> $P_{r2} = (1.3860)(10) = 13.860$
>
> $h_2 = 575.59 + \dfrac{ 13.860 - 13.50}{14.38 - 13.50}(586.04 - 575.59) = 579.87\ \text{kJ/kg}$
>
> $(F/A)Q_h = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $h_3 = (579.87 + 661.53)/(1 + 0.015) = 1,223.05\ \text{kJ/kg}$
>
> **Answer:** $h_3 = 1,223.05$ kJ/kg

> [!question]- Part 3. Find $P_{r3}$, $P_{r4}$ and $h_4$.
> **Hint**
>
> $P_{r2} = P_{r1}\,r_p$
>
> $h_2$ by interpolation on $P_r$ between the 570 K and 580 K rows
>
> $(1 + F/A)h_3 = h_2 + (F/A)Q_h$
>
> $P_{r3}$ by interpolation on $h$ (1140 K and 1160 K rows)
>
> $P_{r4} = P_{r3}/r_p$
>
> $h_4$ by interpolation on $P_r$ (630 K and 640 K rows)
>
> **Work**
>
> $P_{r2} = (1.3860)(10) = 13.860$
>
> $h_2 = 575.59 + \dfrac{ 13.860 - 13.50}{14.38 - 13.50}(586.04 - 575.59) = 579.87\ \text{kJ/kg}$
>
> $(F/A)Q_h = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $h_3 = (579.87 + 661.53)/(1 + 0.015) = 1,223.05\ \text{kJ/kg}$
>
> $P_{r3} = 193.1 + \dfrac{ 1,223.05 - 1207.57}{1230.92 - 1207.57}(207.2 - 193.1) = 202.447$
>
> $P_{r4} = 202.447/10 = 20.2447$
>
> $h_4 = 638.63 + \dfrac{ 20.2447 - 19.84}{20.64 - 19.84}(649.22 - 638.63) = 643.99\ \text{kJ/kg}$
>
> **Answer:** $P_r3 = 202.447$; $h_4 = 643.99$ kJ/kg

> [!question]- Part 4. Find the compressor, turbine and net work per kg of air.
> **Hint**
>
> $P_{r2} = P_{r1}\,r_p$
>
> $h_2$ by interpolation on $P_r$ between the 570 K and 580 K rows
>
> $(1 + F/A)h_3 = h_2 + (F/A)Q_h$
>
> $P_{r3}$ by interpolation on $h$ (1140 K and 1160 K rows)
>
> $P_{r4} = P_{r3}/r_p$
>
> $h_4$ by interpolation on $P_r$ (630 K and 640 K rows)
>
> $w_C = h_2 - h_1$
>
> $w_T = (1 + F/A)(h_3 - h_4)$
>
> $w_{\text{net}} = w_T - w_C$
>
> **Work**
>
> $P_{r2} = (1.3860)(10) = 13.860$
>
> $h_2 = 575.59 + \dfrac{ 13.860 - 13.50}{14.38 - 13.50}(586.04 - 575.59) = 579.87\ \text{kJ/kg}$
>
> $(F/A)Q_h = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $h_3 = (579.87 + 661.53)/(1 + 0.015) = 1,223.05\ \text{kJ/kg}$
>
> $P_{r3} = 193.1 + \dfrac{ 1,223.05 - 1207.57}{1230.92 - 1207.57}(207.2 - 193.1) = 202.447$
>
> $P_{r4} = 202.447/10 = 20.2447$
>
> $h_4 = 638.63 + \dfrac{ 20.2447 - 19.84}{20.64 - 19.84}(649.22 - 638.63) = 643.99\ \text{kJ/kg}$
>
> $w_C = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_T = (1 + 0.015)(1,223.05 - 643.99) = 587.75\ \text{kJ/kg}$
>
> $w_{\text{net}} = 587.75 - 279.68 = 308.07\ \text{kJ/kg}$
>
> **Answer:** $w_C = 279.68$ kJ/kg; $w_T = 587.75$ kJ/kg; $w_net = 308.07$ kJ/kg

> [!question]- Part 5. Find the air flow, the turbine and compressor powers and the thermal efficiency.
> **Hint**
>
> $P_{r2} = P_{r1}\,r_p$
>
> $h_2$ by interpolation on $P_r$ between the 570 K and 580 K rows
>
> $(1 + F/A)h_3 = h_2 + (F/A)Q_h$
>
> $P_{r3}$ by interpolation on $h$ (1140 K and 1160 K rows)
>
> $P_{r4} = P_{r3}/r_p$
>
> $h_4$ by interpolation on $P_r$ (630 K and 640 K rows)
>
> $w_C = h_2 - h_1$
>
> $w_T = (1 + F/A)(h_3 - h_4)$
>
> $w_{\text{net}} = w_T - w_C$
>
> $\dot m_a = \dot W_{\text{net}}/w_{\text{net}}$
>
> $W_T = \dot m_a w_T$; $W_C = \dot m_a w_C$
>
> $e_t = w_{\text{net}}/[(F/A)Q_h]$
>
> **Work**
>
> $P_{r2} = (1.3860)(10) = 13.860$
>
> $h_2 = 575.59 + \dfrac{ 13.860 - 13.50}{14.38 - 13.50}(586.04 - 575.59) = 579.87\ \text{kJ/kg}$
>
> $(F/A)Q_h = (0.015)(44102) = 661.53\ \text{kJ/kg}$
>
> $h_3 = (579.87 + 661.53)/(1 + 0.015) = 1,223.05\ \text{kJ/kg}$
>
> $P_{r3} = 193.1 + \dfrac{ 1,223.05 - 1207.57}{1230.92 - 1207.57}(207.2 - 193.1) = 202.447$
>
> $P_{r4} = 202.447/10 = 20.2447$
>
> $h_4 = 638.63 + \dfrac{ 20.2447 - 19.84}{20.64 - 19.84}(649.22 - 638.63) = 643.99\ \text{kJ/kg}$
>
> $w_C = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_T = (1 + 0.015)(1,223.05 - 643.99) = 587.75\ \text{kJ/kg}$
>
> $w_{\text{net}} = 587.75 - 279.68 = 308.07\ \text{kJ/kg}$
>
> $\dot m_a = 600/308.07 = 1.9476\ \text{kg/s}$
>
> $W_T = (1.9476)(587.75) = 1,144.7\ \text{kW}$
>
> $W_C = (1.9476)(279.68) = 544.7\ \text{kW}$
>
> $e_t = 308.07/661.53 = 46.57\ \%$
>
> **Answer:** $m_a = 1.9476$ kg/s; $W_T = 1,144.7$ kW; $W_C = 544.7$ kW; $e_t = 46.57$ %

### GE3

**Lesson problem 3.** Reconsider problem 2, but the compressor and the turbine each have an isentropic efficiency of 0.8. Keep the air flow of problem 2 ($\dot m_a = P/w_{\text{net}}$ of the ideal cycle). Extra table values: at 640 K, $h = 649.22$; at 650 K, $h = 659.84$. At 1200 K, $h = 1277.79$, $P_r = 238.0$; at 1220 K, $h = 1301.31$, $P_r = 254.7$. At 670 K, $h = 681.14$, $P_r = 24.46$; at 680 K, $h = 691.82$, $P_r = 25.85$. Find the thermal efficiency, the back work ratio and the net power.

> [!question]- Part 1. Find the ideal compressor work, the actual compressor work and the actual $h_2'$ (use the ideal cycle of problem 2: $h_1 = 300.19$, $h_2 = 579.87$).
> **Hint**
>
> $w_C' = w_C/e_C$
>
> $h_2' = h_1 + w_C'$
>
> **Work**
>
> $w_C = h_2 - h_1 = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_C' = 279.68/0.8 = 349.59\ \text{kJ/kg}$
>
> $h_2' = 300.19 + 349.59 = 649.78\ \text{kJ/kg}$
>
> **Answer:** $w_C' = 349.59$ kJ/kg; $h_2' = 649.78$ kJ/kg

> [!question]- Part 2. Find $h_3$ with the actual $h_2'$.
> **Hint**
>
> $w_C' = w_C/e_C$
>
> $h_2' = h_1 + w_C'$
>
> $h_3 = [h_2' + (F/A)Q_h]/(1 + F/A)$
>
> **Work**
>
> $w_C = h_2 - h_1 = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_C' = 279.68/0.8 = 349.59\ \text{kJ/kg}$
>
> $h_2' = 300.19 + 349.59 = 649.78\ \text{kJ/kg}$
>
> $(F/A)Q_h = 661.53\ \text{kJ/kg}$
>
> $h_3 = (649.78 + 661.53)/(1 + 0.015) = 1,291.93\ \text{kJ/kg}$
>
> **Answer:** $h_3 = 1,291.93$ kJ/kg

> [!question]- Part 3. Find $P_{r3}$, $P_{r4}$ and $h_4$ (isentropic expansion from state 3).
> **Hint**
>
> $w_C' = w_C/e_C$
>
> $h_2' = h_1 + w_C'$
>
> $h_3 = [h_2' + (F/A)Q_h]/(1 + F/A)$
>
> $P_{r3}$ by interpolation on $h$ (1200 K and 1220 K rows)
>
> $P_{r4} = P_{r3}/r_p$
>
> $h_4$ by interpolation on $P_r$ (670 K and 680 K rows)
>
> **Work**
>
> $w_C = h_2 - h_1 = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_C' = 279.68/0.8 = 349.59\ \text{kJ/kg}$
>
> $h_2' = 300.19 + 349.59 = 649.78\ \text{kJ/kg}$
>
> $(F/A)Q_h = 661.53\ \text{kJ/kg}$
>
> $h_3 = (649.78 + 661.53)/(1 + 0.015) = 1,291.93\ \text{kJ/kg}$
>
> $P_{r3} = 238.0 + \dfrac{ 1,291.93 - 1277.79}{1301.31 - 1277.79}(254.7 - 238.0) = 248.043$
>
> $P_{r4} = 248.043/10 = 24.8043$
>
> $h_4 = 681.14 + \dfrac{ 24.8043 - 24.46}{25.85 - 24.46}(691.82 - 681.14) = 683.79\ \text{kJ/kg}$
>
> **Answer:** $P_r3 = 248.043$; $h_4 = 683.79$ kJ/kg

> [!question]- Part 4. Find the ideal and actual turbine work and the net work.
> **Hint**
>
> $w_C' = w_C/e_C$
>
> $h_2' = h_1 + w_C'$
>
> $h_3 = [h_2' + (F/A)Q_h]/(1 + F/A)$
>
> $P_{r3}$ by interpolation on $h$ (1200 K and 1220 K rows)
>
> $P_{r4} = P_{r3}/r_p$
>
> $h_4$ by interpolation on $P_r$ (670 K and 680 K rows)
>
> $w_T = (1 + F/A)(h_3 - h_4)$
>
> $w_T' = e_T w_T$
>
> $w_{\text{net}} = w_T' - w_C'$
>
> **Work**
>
> $w_C = h_2 - h_1 = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_C' = 279.68/0.8 = 349.59\ \text{kJ/kg}$
>
> $h_2' = 300.19 + 349.59 = 649.78\ \text{kJ/kg}$
>
> $(F/A)Q_h = 661.53\ \text{kJ/kg}$
>
> $h_3 = (649.78 + 661.53)/(1 + 0.015) = 1,291.93\ \text{kJ/kg}$
>
> $P_{r3} = 238.0 + \dfrac{ 1,291.93 - 1277.79}{1301.31 - 1277.79}(254.7 - 238.0) = 248.043$
>
> $P_{r4} = 248.043/10 = 24.8043$
>
> $h_4 = 681.14 + \dfrac{ 24.8043 - 24.46}{25.85 - 24.46}(691.82 - 681.14) = 683.79\ \text{kJ/kg}$
>
> $w_T = (1 + 0.015)(1,291.93 - 683.79) = 617.27\ \text{kJ/kg}$
>
> $w_T' = 0.8(617.27) = 493.82\ \text{kJ/kg}$
>
> $w_{\text{net}} = 493.82 - 349.59 = 144.22\ \text{kJ/kg}$
>
> **Answer:** $w_T' = 493.82$ kJ/kg; $w_net = 144.22$ kJ/kg

> [!question]- Part 5. Find (a) the thermal efficiency, (b) the back work ratio, (c) the net power.
> **Hint**
>
> $w_C' = w_C/e_C$
>
> $h_2' = h_1 + w_C'$
>
> $h_3 = [h_2' + (F/A)Q_h]/(1 + F/A)$
>
> $P_{r3}$ by interpolation on $h$ (1200 K and 1220 K rows)
>
> $P_{r4} = P_{r3}/r_p$
>
> $h_4$ by interpolation on $P_r$ (670 K and 680 K rows)
>
> $w_T = (1 + F/A)(h_3 - h_4)$
>
> $w_T' = e_T w_T$
>
> $w_{\text{net}} = w_T' - w_C'$
>
> $e_t = w_{\text{net}}/[(F/A)Q_h]$
>
> $\text{BWR} = w_C'/w_T'$
>
> $\dot W_{\text{net}} = \dot m_a w_{\text{net}}$, with $\dot m_a = 600/w_{\text{net,ideal}}$ from problem 2
>
> **Work**
>
> $w_C = h_2 - h_1 = 579.87 - 300.19 = 279.68\ \text{kJ/kg}$
>
> $w_C' = 279.68/0.8 = 349.59\ \text{kJ/kg}$
>
> $h_2' = 300.19 + 349.59 = 649.78\ \text{kJ/kg}$
>
> $(F/A)Q_h = 661.53\ \text{kJ/kg}$
>
> $h_3 = (649.78 + 661.53)/(1 + 0.015) = 1,291.93\ \text{kJ/kg}$
>
> $P_{r3} = 238.0 + \dfrac{ 1,291.93 - 1277.79}{1301.31 - 1277.79}(254.7 - 238.0) = 248.043$
>
> $P_{r4} = 248.043/10 = 24.8043$
>
> $h_4 = 681.14 + \dfrac{ 24.8043 - 24.46}{25.85 - 24.46}(691.82 - 681.14) = 683.79\ \text{kJ/kg}$
>
> $w_T = (1 + 0.015)(1,291.93 - 683.79) = 617.27\ \text{kJ/kg}$
>
> $w_T' = 0.8(617.27) = 493.82\ \text{kJ/kg}$
>
> $w_{\text{net}} = 493.82 - 349.59 = 144.22\ \text{kJ/kg}$
>
> $e_t = 144.22/661.53 = 21.80\ \%$
>
> $\text{BWR} = 349.59/493.82 = 0.7079$
>
> $\dot m_a = 600/308.07 = 1.9476\ \text{kg/s}$
>
> $\dot W_{\text{net}} = (1.9476)(144.22) = 280.9\ \text{kW}$
>
> **Answer:** $e_t = 21.80$ %; $BWR = 0.7079$; $W_net = 280.9$ kW

### GE4

**Lesson problem 4.** In an open cycle regenerative gas turbine plant, air enters the compressor at 1 bar and 32 °C ($T_1 = 305.15$ K) and leaves at 6.9 bar. The temperature at the end of the combustion chamber is 816 °C ($T_3 = 1089.15$ K). The isentropic efficiencies of the compressor and the turbine are 0.84 and 0.85. The combustion efficiency is 0.9 and the regenerator effectiveness 0.6. Use $c_p = 1.005$ kJ/kg·K, $k = 1.4$, fuel mass neglected. Determine the thermal efficiency, the air rate and the work ratio.

> [!question]- Part 1. Find the compressor temperatures $T_2$ and $T_2'$.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> **Work**
>
> $r_p^{0.2857} = 6.9^{0.2857} = 1.73649$
>
> $T_2 = (305.15)(1.73649) = 529.89\ \text{K}$
>
> $T_2' = 305.15 + (529.89 - 305.15)/0.84 = 572.70\ \text{K}$
>
> **Answer:** $T_2 = 529.89$ K; $T_2' = 572.70$ K

> [!question]- Part 2. Find the turbine temperatures $T_4$ and $T_4'$.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$
>
> $T_4' = T_3 - e_T(T_3 - T_4)$
>
> **Work**
>
> $r_p^{0.2857} = 6.9^{0.2857} = 1.73649$
>
> $T_2 = (305.15)(1.73649) = 529.89\ \text{K}$
>
> $T_2' = 305.15 + (529.89 - 305.15)/0.84 = 572.70\ \text{K}$
>
> $T_4 = 1089.15/1.73649 = 627.22\ \text{K}$
>
> $T_4' = 1089.15 - 0.85(1089.15 - 627.22) = 696.51\ \text{K}$
>
> **Answer:** $T_4 = 627.22$ K; $T_4' = 696.51$ K

> [!question]- Part 3. Find the regenerator outlet temperatures $T_x$ and $T_y$.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$
>
> $T_4' = T_3 - e_T(T_3 - T_4)$
>
> $T_x = T_2' + e_{rg}(T_4' - T_2')$
>
> $T_y = T_4' - (T_x - T_2')$
>
> **Work**
>
> $r_p^{0.2857} = 6.9^{0.2857} = 1.73649$
>
> $T_2 = (305.15)(1.73649) = 529.89\ \text{K}$
>
> $T_2' = 305.15 + (529.89 - 305.15)/0.84 = 572.70\ \text{K}$
>
> $T_4 = 1089.15/1.73649 = 627.22\ \text{K}$
>
> $T_4' = 1089.15 - 0.85(1089.15 - 627.22) = 696.51\ \text{K}$
>
> $T_x = 572.70 + 0.6(696.51 - 572.70) = 646.98\ \text{K}$
>
> $T_y = 696.51 - (646.98 - 572.70) = 622.22\ \text{K}$
>
> **Answer:** $T_x = 646.98$ K; $T_y = 622.22$ K

> [!question]- Part 4. Find the work per kg of air and the heat from the fuel per kg of air.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$
>
> $T_4' = T_3 - e_T(T_3 - T_4)$
>
> $T_x = T_2' + e_{rg}(T_4' - T_2')$
>
> $T_y = T_4' - (T_x - T_2')$
>
> $w_C' = c_p(T_2' - T_1)$; $w_T' = c_p(T_3 - T_4')$; $w_{\text{net}} = w_T' - w_C'$
>
> $q_{\text{air}} = c_p(T_3 - T_x)$; $q_{\text{fuel}} = q_{\text{air}}/e_{cc}$
>
> **Work**
>
> $r_p^{0.2857} = 6.9^{0.2857} = 1.73649$
>
> $T_2 = (305.15)(1.73649) = 529.89\ \text{K}$
>
> $T_2' = 305.15 + (529.89 - 305.15)/0.84 = 572.70\ \text{K}$
>
> $T_4 = 1089.15/1.73649 = 627.22\ \text{K}$
>
> $T_4' = 1089.15 - 0.85(1089.15 - 627.22) = 696.51\ \text{K}$
>
> $T_x = 572.70 + 0.6(696.51 - 572.70) = 646.98\ \text{K}$
>
> $T_y = 696.51 - (646.98 - 572.70) = 622.22\ \text{K}$
>
> $w_C' = 1.005(572.70 - 305.15) = 268.88\ \text{kJ/kg}$
>
> $w_T' = 1.005(1089.15 - 696.51) = 394.61\ \text{kJ/kg}$
>
> $w_{\text{net}} = 394.61 - 268.88 = 125.72\ \text{kJ/kg}$
>
> $q_{\text{air}} = 1.005(1089.15 - 646.98) = 444.38\ \text{kJ/kg}$
>
> $q_{\text{fuel}} = 444.38/0.9 = 493.75\ \text{kJ/kg}$
>
> **Answer:** $w_net = 125.72$ kJ/kg; $q_fuel = 493.75$ kJ/kg

> [!question]- Part 5. Find (a) the thermal efficiency, (b) the air rate, (c) the work ratio.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$
>
> $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$
>
> $T_4' = T_3 - e_T(T_3 - T_4)$
>
> $T_x = T_2' + e_{rg}(T_4' - T_2')$
>
> $T_y = T_4' - (T_x - T_2')$
>
> $w_C' = c_p(T_2' - T_1)$; $w_T' = c_p(T_3 - T_4')$; $w_{\text{net}} = w_T' - w_C'$
>
> $q_{\text{air}} = c_p(T_3 - T_x)$; $q_{\text{fuel}} = q_{\text{air}}/e_{cc}$
>
> $e_t = w_{\text{net}}/q_{\text{fuel}}$
>
> $\text{air rate} = 3600/w_{\text{net}}$
>
> $\text{work ratio} = w_{\text{net}}/w_T'$
>
> **Work**
>
> $r_p^{0.2857} = 6.9^{0.2857} = 1.73649$
>
> $T_2 = (305.15)(1.73649) = 529.89\ \text{K}$
>
> $T_2' = 305.15 + (529.89 - 305.15)/0.84 = 572.70\ \text{K}$
>
> $T_4 = 1089.15/1.73649 = 627.22\ \text{K}$
>
> $T_4' = 1089.15 - 0.85(1089.15 - 627.22) = 696.51\ \text{K}$
>
> $T_x = 572.70 + 0.6(696.51 - 572.70) = 646.98\ \text{K}$
>
> $T_y = 696.51 - (646.98 - 572.70) = 622.22\ \text{K}$
>
> $w_C' = 1.005(572.70 - 305.15) = 268.88\ \text{kJ/kg}$
>
> $w_T' = 1.005(1089.15 - 696.51) = 394.61\ \text{kJ/kg}$
>
> $w_{\text{net}} = 394.61 - 268.88 = 125.72\ \text{kJ/kg}$
>
> $q_{\text{air}} = 1.005(1089.15 - 646.98) = 444.38\ \text{kJ/kg}$
>
> $q_{\text{fuel}} = 444.38/0.9 = 493.75\ \text{kJ/kg}$
>
> $e_t = 125.72/493.75 = 25.46\ \%$
>
> $\text{air rate} = 3600/125.72 = 28.63\ \text{kg/kWh}$
>
> $\text{work ratio} = 125.72/394.61 = 0.3186$
>
> **Answer:** $e_t = 25.46$ %; $air rate = 28.63$ kg/kWh; $work ratio = 0.3186$


## Problems with fresh numbers

### GN1

An ideal air-standard Brayton cycle (cold air, $c_p = 1.005$ kJ/kg·K, $k = 1.4$) takes air in at $T_1 = 310$ K with pressure ratio 8. The turbine inlet temperature is $T_3 = 1200$ K.

> [!question]- Part 1. Find $T_2$ and $T_4$.
> **Hint**
>
> $T_2 = T_1\,r_p^{(k-1)/k}$, with $(k-1)/k = 0.2857$
>
> $T_4 = T_3 / r_p^{(k-1)/k}$
>
> **Work**
>
> $r_p^{0.2857} = (8)^{0.2857} = 1.8114$
>
> $T_2 = T_1 r_p^{0.2857} = (310)(1.8114) = 561.55\ \text{K}$
>
> $T_4 = T_3/r_p^{0.2857} = 1200/1.8114 = 662.45\ \text{K}$
>
> **Answer:** $T_2 = 561.55$ K; $T_4 = 662.45$ K

> [!question]- Part 2. Find the net work per kg.
> **Hint**
>
> $T_2 = T_1\,r_p^{(k-1)/k}$, with $(k-1)/k = 0.2857$
>
> $T_4 = T_3 / r_p^{(k-1)/k}$
>
> $w_C = c_p(T_2 - T_1)$
>
> $w_T = c_p(T_3 - T_4)$
>
> $w_{\text{net}} = w_T - w_C$
>
> **Work**
>
> $r_p^{0.2857} = (8)^{0.2857} = 1.8114$
>
> $T_2 = T_1 r_p^{0.2857} = (310)(1.8114) = 561.55\ \text{K}$
>
> $T_4 = T_3/r_p^{0.2857} = 1200/1.8114 = 662.45\ \text{K}$
>
> $w_C = 1.005(561.55 - 310) = 252.81\ \text{kJ/kg}$
>
> $w_T = 1.005(1200 - 662.45) = 540.23\ \text{kJ/kg}$
>
> $w_{\text{net}} = 540.23 - 252.81 = 287.43\ \text{kJ/kg}$
>
> **Answer:** $w_net = 287.43$ kJ/kg

> [!question]- Part 3. Find the thermal efficiency and the back work ratio.
> **Hint**
>
> $T_2 = T_1\,r_p^{(k-1)/k}$, with $(k-1)/k = 0.2857$
>
> $T_4 = T_3 / r_p^{(k-1)/k}$
>
> $w_C = c_p(T_2 - T_1)$
>
> $w_T = c_p(T_3 - T_4)$
>
> $w_{\text{net}} = w_T - w_C$
>
> $q_A = c_p(T_3 - T_2)$
>
> $e = w_{\text{net}}/q_A$
>
> $\text{BWR} = w_C/w_T$
>
> **Work**
>
> $r_p^{0.2857} = (8)^{0.2857} = 1.8114$
>
> $T_2 = T_1 r_p^{0.2857} = (310)(1.8114) = 561.55\ \text{K}$
>
> $T_4 = T_3/r_p^{0.2857} = 1200/1.8114 = 662.45\ \text{K}$
>
> $w_C = 1.005(561.55 - 310) = 252.81\ \text{kJ/kg}$
>
> $w_T = 1.005(1200 - 662.45) = 540.23\ \text{kJ/kg}$
>
> $w_{\text{net}} = 540.23 - 252.81 = 287.43\ \text{kJ/kg}$
>
> $q_A = 1.005(1200 - 561.55) = 641.64\ \text{kJ/kg}$
>
> $e = 287.43/641.64 = 44.80\ \%$
>
> $\text{BWR} = 252.81/540.23 = 0.4680$
>
> **Answer:** $e = 44.80$ %; $BWR = 0.4680$

### GN2

A gas turbine (cold air, fuel neglected) has $T_1 = 300$ K, pressure ratio 8, $T_3 = 1300$ K, compressor efficiency 0.82 and turbine efficiency 0.85.

> [!question]- Part 1. Find the actual temperatures $T_2'$ and $T_4'$.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$; $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$; $T_4' = T_3 - e_T(T_3 - T_4)$
>
> **Work**
>
> $r_p^{0.2857} = 1.8114$
>
> $T_2 = (300)(1.8114) = 543.43\ \text{K}$
>
> $T_2' = 300 + (543.43 - 300)/0.82 = 596.87\ \text{K}$
>
> $T_4 = 1300/1.8114 = 717.66\ \text{K}$
>
> $T_4' = 1300 - 0.85(1300 - 717.66) = 805.01\ \text{K}$
>
> **Answer:** $T_2' = 596.87$ K; $T_4' = 805.01$ K

> [!question]- Part 2. Find the net work per kg.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$; $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$; $T_4' = T_3 - e_T(T_3 - T_4)$
>
> $w_C = c_p(T_2' - T_1)$
>
> $w_T = c_p(T_3 - T_4')$
>
> $w_{\text{net}} = w_T - w_C$
>
> **Work**
>
> $r_p^{0.2857} = 1.8114$
>
> $T_2 = (300)(1.8114) = 543.43\ \text{K}$
>
> $T_2' = 300 + (543.43 - 300)/0.82 = 596.87\ \text{K}$
>
> $T_4 = 1300/1.8114 = 717.66\ \text{K}$
>
> $T_4' = 1300 - 0.85(1300 - 717.66) = 805.01\ \text{K}$
>
> $w_C = 1.005(596.87 - 300) = 298.36\ \text{kJ/kg}$
>
> $w_T = 1.005(1300 - 805.01) = 497.47\ \text{kJ/kg}$
>
> $w_{\text{net}} = 497.47 - 298.36 = 199.11\ \text{kJ/kg}$
>
> **Answer:** $w_net = 199.11$ kJ/kg

> [!question]- Part 3. Find the thermal efficiency.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$; $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$; $T_4' = T_3 - e_T(T_3 - T_4)$
>
> $w_C = c_p(T_2' - T_1)$
>
> $w_T = c_p(T_3 - T_4')$
>
> $w_{\text{net}} = w_T - w_C$
>
> $q_A = c_p(T_3 - T_2')$, from the actual compressor exit
>
> $e_t = w_{\text{net}}/q_A$
>
> **Work**
>
> $r_p^{0.2857} = 1.8114$
>
> $T_2 = (300)(1.8114) = 543.43\ \text{K}$
>
> $T_2' = 300 + (543.43 - 300)/0.82 = 596.87\ \text{K}$
>
> $T_4 = 1300/1.8114 = 717.66\ \text{K}$
>
> $T_4' = 1300 - 0.85(1300 - 717.66) = 805.01\ \text{K}$
>
> $w_C = 1.005(596.87 - 300) = 298.36\ \text{kJ/kg}$
>
> $w_T = 1.005(1300 - 805.01) = 497.47\ \text{kJ/kg}$
>
> $w_{\text{net}} = 497.47 - 298.36 = 199.11\ \text{kJ/kg}$
>
> $q_A = 1.005(1300 - 596.87) = 706.64\ \text{kJ/kg}$
>
> $e_t = 199.11/706.64 = 28.18\ \%$
>
> **Answer:** $e_t = 28.18$ %

### GN3

The plant of a gas turbine has $T_1 = 300$ K, pressure ratio 4, $T_3 = 1200$ K, $e_C = 0.85$, $e_T = 0.88$. A regenerator of effectiveness 0.7 is added. Use cold air, $c_p = 1.005$ kJ/kg·K, fuel neglected.

> [!question]- Part 1. Find the temperature of the air leaving the regenerator, $T_x$, and of the gas leaving it, $T_y$.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$; $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$; $T_4' = T_3 - e_T(T_3 - T_4)$
>
> $T_x = T_2' + e_{rg}(T_4' - T_2')$
>
> $T_y = T_4' - (T_x - T_2')$
>
> **Work**
>
> $r_p^{0.2857} = 1.4860$; $T_2 = 445.80$ K; $T_2' = 300 + (445.80 - 300)/0.85 = 471.53\ \text{K}$
>
> $T_4 = 1200/1.4860 = 807.54$ K; $T_4' = 1200 - 0.88(1200 - 807.54) = 854.64\ \text{K}$
>
> $T_x = 471.53 + 0.7(854.64 - 471.53) = 739.70\ \text{K}$
>
> $T_y = 854.64 - (739.70 - 471.53) = 586.46\ \text{K}$
>
> **Answer:** $T_x = 739.70$ K; $T_y = 586.46$ K

> [!question]- Part 2. Find the efficiency without and with the regenerator.
> **Hint**
>
> $T_2 = T_1 r_p^{0.2857}$; $T_2' = T_1 + (T_2 - T_1)/e_C$
>
> $T_4 = T_3/r_p^{0.2857}$; $T_4' = T_3 - e_T(T_3 - T_4)$
>
> $T_x = T_2' + e_{rg}(T_4' - T_2')$
>
> $T_y = T_4' - (T_x - T_2')$
>
> $w_{\text{net}} = c_p[(T_3 - T_4') - (T_2' - T_1)]$
>
> $q_A = c_p(T_3 - T_2')$ without; $q_A = c_p(T_3 - T_x)$ with
>
> $e = w_{\text{net}}/q_A$ (net work is the same in both)
>
> **Work**
>
> $r_p^{0.2857} = 1.4860$; $T_2 = 445.80$ K; $T_2' = 300 + (445.80 - 300)/0.85 = 471.53\ \text{K}$
>
> $T_4 = 1200/1.4860 = 807.54$ K; $T_4' = 1200 - 0.88(1200 - 807.54) = 854.64\ \text{K}$
>
> $T_x = 471.53 + 0.7(854.64 - 471.53) = 739.70\ \text{K}$
>
> $T_y = 854.64 - (739.70 - 471.53) = 586.46\ \text{K}$
>
> $w_{\text{net}} = 1.005[(1200 - 854.64) - (471.53 - 300)] = 174.71\ \text{kJ/kg}$
>
> $q_A = 1.005(1200 - 471.53) = 732.11\ \text{kJ/kg}$ without; $e = 174.71/732.11 = 23.86\ \%$
>
> $q_A = 1.005(1200 - 739.70) = 462.60\ \text{kJ/kg}$ with; $e = 174.71/462.60 = 37.77\ \%$
>
> **Answer:** $e without = 23.86$ %; $e with = 37.77$ %

### GN4

An ideal Brayton cycle (cold air, $k = 1.4$) runs between $T_1 = 300$ K and $T_3 = 1250$ K.

> [!question]- Part 1. Find the pressure ratio that gives maximum net work.
> **Hint**
>
> $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]} = (T_3/T_1)^{1.75}$
>
> **Work**
>
> $r_{p,\text{opt}} = (1250/300)^{1.75} = 12.152$
>
> **Answer:** $r_p = 12.152$

> [!question]- Part 2. Find $T_2 = T_4$ at that ratio and the maximum net work.
> **Hint**
>
> $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]} = (T_3/T_1)^{1.75}$
>
> $T_2 = T_4 = \sqrt{T_1T_3}$
>
> $w_{\max} = c_p(\sqrt{T_3} - \sqrt{T_1})^2$
>
> **Work**
>
> $r_{p,\text{opt}} = (1250/300)^{1.75} = 12.152$
>
> $T_2 = \sqrt{(300)(1250)} = 612.37\ \text{K}$
>
> $w_{\max} = 1.005(\sqrt{ 1250 } - \sqrt{ 300 })^2 = 326.88\ \text{kJ/kg}$
>
> **Answer:** $T_2 = 612.37$ K; $w_max = 326.88$ kJ/kg

> [!question]- Part 3. Find the cycle efficiency at that ratio.
> **Hint**
>
> $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]} = (T_3/T_1)^{1.75}$
>
> $T_2 = T_4 = \sqrt{T_1T_3}$
>
> $w_{\max} = c_p(\sqrt{T_3} - \sqrt{T_1})^2$
>
> $e = 1 - 1/r_p^{0.2857}$
>
> **Work**
>
> $r_{p,\text{opt}} = (1250/300)^{1.75} = 12.152$
>
> $T_2 = \sqrt{(300)(1250)} = 612.37\ \text{K}$
>
> $w_{\max} = 1.005(\sqrt{ 1250 } - \sqrt{ 300 })^2 = 326.88\ \text{kJ/kg}$
>
> $e = 1 - 1/(12.152)^{0.2857} = 51.01\ \%$
>
> **Answer:** $e = 51.01$ %

### GN5

A gas turbine delivers 40000 kW net. Its net work is 250 kJ/kg of air and its thermal efficiency is 0.36. The fuel has a heating value of 43000 kJ/kg.

> [!question]- Part 1. Find the air flow and the air rate.
> **Hint**
>
> $\dot m_a = \dot W_{\text{net}}/w_{\text{net}}$
>
> $\text{air rate} = 3600/w_{\text{net}}$
>
> **Work**
>
> $\dot m_a = 40000/250 = 160.000\ \text{kg/s}$
>
> $\text{air rate} = 3600/250 = 14.400\ \text{kg/kWh}$
>
> **Answer:** $m_a = 160.000$ kg/s; $air rate = 14.400$ kg/kWh

> [!question]- Part 2. Find the heat rate and the fuel consumption in kg/h.
> **Hint**
>
> $\dot m_a = \dot W_{\text{net}}/w_{\text{net}}$
>
> $\text{air rate} = 3600/w_{\text{net}}$
>
> $\text{heat rate} = 3600/e_t$
>
> $\dot Q_f = \dot W_{\text{net}}/e_t$
>
> $\dot m_f = \dot Q_f/Q_h$
>
> **Work**
>
> $\dot m_a = 40000/250 = 160.000\ \text{kg/s}$
>
> $\text{air rate} = 3600/250 = 14.400\ \text{kg/kWh}$
>
> $\text{heat rate} = 3600/0.36 = 10,000.0\ \text{kJ/kWh}$
>
> $\dot Q_f = 40000/0.36 = 111,111.1\ \text{kW}$
>
> $\dot m_f = 111,111.1/43000 \times 3600 = 9,302.33\ \text{kg/h}$
>
> **Answer:** $heat rate = 10,000.0$ kJ/kWh; $m_f = 9,302.33$ kg/h

### GN6

An ideal Brayton cycle (cold air) draws 6 m³/s of air at 100 kPa and 303 K. The pressure ratio is 8 and $T_3 = 1300$ K. Use $R = 0.287$ kJ/kg·K.

> [!question]- Part 1. Find the mass flow of air.
> **Hint**
>
> $\dot m = P\dot V/(RT)$
>
> **Work**
>
> $\dot m = (100)(6)/(0.287 \times 303) = 6.8996\ \text{kg/s}$
>
> **Answer:** $m = 6.8996$ kg/s

> [!question]- Part 2. Find the net work per kg and the net power.
> **Hint**
>
> $\dot m = P\dot V/(RT)$
>
> $T_2 = T_1 r_p^{0.2857}$; $T_4 = T_3/r_p^{0.2857}$
>
> $w_{\text{net}} = c_p[(T_3 - T_4) - (T_2 - T_1)]$
>
> $\dot W_{\text{net}} = \dot m\,w_{\text{net}}$
>
> **Work**
>
> $\dot m = (100)(6)/(0.287 \times 303) = 6.8996\ \text{kg/s}$
>
> $T_2 = 303(8)^{0.2857} = 548.87\ \text{K}$; $T_4 = 1300/(8)^{0.2857} = 717.66\ \text{K}$
>
> $w_{\text{net}} = 1.005[(1300 - 717.66) - (548.87 - 303)] = 338.16\ \text{kJ/kg}$
>
> $\dot W_{\text{net}} = (6.8996)(338.16) = 2,333.2\ \text{kW}$
>
> **Answer:** $w_net = 338.16$ kJ/kg; $W_net = 2,333.2$ kW

### GN7

A combined cycle has a 200 MW gas turbine of efficiency 0.38. The steam cycle has an efficiency of 0.33 on the heat it receives.

> [!question]- Part 1. Find the combined efficiency if all the exhaust heat reaches the steam cycle.
> **Hint**
>
> $e_{cc} = e_{GT} + e_{ST}(1 - e_{GT})$
>
> **Work**
>
> $e_{cc} = 0.38 + (0.33)(1 - 0.38) = 58.46\ \%$
>
> **Answer:** $e_cc = 58.46$ %

> [!question]- Part 2. The HRSG recovers only 0.9 of the exhaust heat. Find the steam turbine power and the combined efficiency.
> **Hint**
>
> $e_{cc} = e_{GT} + e_{ST}(1 - e_{GT})$
>
> $\dot Q_f = \dot W_{GT}/e_{GT}$
>
> $\dot W_{ST} = e_{ST}\,e_{HR}(\dot Q_f - \dot W_{GT})$
>
> $e_{cc} = (\dot W_{GT} + \dot W_{ST})/\dot Q_f$
>
> **Work**
>
> $e_{cc} = 0.38 + (0.33)(1 - 0.38) = 58.46\ \%$
>
> $\dot Q_f = 200/0.38 = 526.32\ \text{MW}$
>
> $\dot W_{ST} = (0.33)(0.9)(526.32 - 200) = 96.92\ \text{MW}$
>
> $e_{cc} = (200 + 96.92)/526.32 = 56.41\ \%$
>
> **Answer:** $W_ST = 96.92$ MW; $e_cc = 56.41$ %

### GN8

Air enters a real Brayton compressor at 25 °C and 101.325 kPa ($c_p = 1.0\ \text{kJ/kg}\cdot\text{K}$, $k = 1.4$). The compressor pressure ratio is 10, the maximum temperature is 1300 K, and the combustor suffers a pressure drop of 27 kPa before the turbine. The compressor and turbine efficiencies are 0.86 and 0.85, and the turbine exhausts to 101.325 kPa.

> [!question]- Part 1. Find the actual compressor exit temperature $T_2'$ and the turbine pressure ratio $r_{p,T}$.
> **Hint**
>
> $T_{2s} = T_1 r_p^{0.2857}$; $T_2' = T_1 + (T_{2s}-T_1)/e_C$; $P_3 = r_p P_1 - \Delta P$
>
> **Work**
>
> $T_{2s} = 575.3\ \text{K}$; $T_2' = 620.5\ \text{K}$; $P_3 = 986.2\ \text{kPa}$; $r_{p,T} = 9.73$
>
> **Answer:** $T_2' = 620.5$ K; $r_{p,T} = 9.734$

> [!question]- Part 2. Find the net work per kg of air and the cycle thermal efficiency.
> **Hint**
>
> $T_{4s} = T_3 / r_{p,T}^{0.2857}$; $q_A = c_p(T_3 - T_2')$
>
> **Work**
>
> $w_C' = 322.5$; $w_T' = 528.2$; $w_{\text{net}}' = 205.7\ \text{kJ/kg}$; $q_A = 679.5\ \text{kJ/kg}$; $\eta = 30.28\%$
>
> **Answer:** $w_net' = 205.7$ kJ/kg; $η = 30.28$ %

### GN9

Air enters a gas turbine combustor at 240 °C and 43 m/s and leaves at 1004 °C and 130 m/s ($c_p = 1.0\ \text{kJ/kg}\cdot\text{K}$). The fuel heating value is 44000 kJ/kg and the fuel-air ratio is 0.021.

> [!question]- Part 1. Find the combustor efficiency including the kinetic energy change.
> **Hint**
>
> $q_{\text{abs}} = c_p(t_2 - t_1) + (V_2^2 - V_1^2)/2000$; $q_{\text{fuel}} = (F/A)Q_h$
>
> **Work**
>
> $\Delta ke = 7.53\ \text{kJ/kg}$; $q_{\text{abs}} = 771.5\ \text{kJ/kg}$; $q_{\text{fuel}} = 924.0\ \text{kJ/kg}$; $\eta_{cc} = 83.5\%$
>
> **Answer:** $η_cc = 83.50$ %

### GN10

A split-shaft gas turbine draws 30 kg/s of air at 100 kPa and 298 K ($c_p = 1.005\ \text{kJ/kg}\cdot\text{K}$, $k = 1.4$) with compressor pressure ratio 9 and $T_3 = 1200$ K. The compressor efficiency is 0.85, and both the gas-generator turbine and the free power turbine have efficiency 0.88. Exhaust pressure is 100 kPa.

> [!question]- Part 1. Find the gas-generator turbine exit state $(T_4', P_4)$ entering the free power turbine.
> **Hint**
>
> $T_4' = T_3 - (T_2' - T_1)$; $T_{4s} = T_3 - (T_3 - T_4')/e_T$; $P_4 = P_3(T_{4s}/T_3)^{3.5}$
>
> **Work**
>
> $T_2' = 604.22\ \text{K}$; $T_4' = 893.78\ \text{K}$; $T_{4s} = 852.02\ \text{K}$; $P_4 = 271.4\ \text{kPa}$
>
> **Answer:** $T_4' = 893.8$ K; $P_4 = 271.4$ kPa

> [!question]- Part 2. Find the net power output from the free power turbine and the cycle thermal efficiency.
> **Hint**
>
> $T_{5s} = T_4'(P_5/P_4)^{0.2857}$; $W_{\text{net}}' = \dot m c_p(T_4' - T_5')$; $e_t = w_{\text{PT}}'/q_A$
>
> **Work**
>
> $T_5' = 698.55\ \text{K}$; $w_{\text{PT}}' = 196.21\ \text{kJ/kg}$; $\dot W_{\text{net}}' = 5,886.3\ \text{kW}$; $e_t = 32.77\%$
>
> **Answer:** $W_net' = 5,886.3$ kW; $e_t = 32.77$ %

### GN11

In an ideal air-standard Brayton cycle ($c_p = 1.0\ \text{kJ/kg}\cdot\text{K}$, $k = 1.4$), air enters at 25 °C and 101.325 kPa. The turbine inlet conditions are 1000 kPa and 850 °C. Determine the air mass flow rate if the turbine produces 15 MW gross.

> [!question]- Part 1. Find the turbine exit temperature $T_4$ and the air mass flow rate $\dot m_a$.
> **Hint**
>
> $r_p = P_3/101.325$; $T_4 = T_3/r_p^{0.2857}$; $\dot m_a = \dot W_T / [c_p(T_3 - T_4)]$
>
> **Work**
>
> $r_p = 9.87$; $T_4 = 583.85\ \text{K}$; $w_T = 539.15\ \text{kJ/kg}$; $\dot m_a = 27.82\ \text{kg/s}$
>
> **Answer:** $T_4 = 583.85$ K; $m_a = 27.82$ kg/s


## Terms

> [!question]- GT_1. Gas turbine power plant
> A plant in which a gas turbine is the prime mover that drives the generator. Energy path: fuel, heat, mechanical energy, electricity.

> [!question]- GT_2. Open cycle gas turbine
> Fresh air enters the compressor, fuel burns in the combustor at constant pressure, the gas expands in the turbine and is exhausted. Nearly all power turbines are open cycle.

> [!question]- GT_3. Closed cycle gas turbine
> The working fluid (air, helium, nitrogen) is heated indirectly by an external source, expands, is cooled in a pre-cooler and returns to the compressor. Load is changed by the pressure and mass of the fluid.

> [!question]- GT_4. Regenerator
> A heat exchanger where the turbine exhaust preheats the compressed air before the combustor. It saves fuel and works only while $T_4 > T_2$, so it suits low pressure ratios.

> [!question]- GT_5. Intercooler
> Cools the air between the low-pressure and high-pressure compressors, reducing compressor work and raising net work.

> [!question]- GT_6. Reheater
> A second combustor between the high-pressure and low-pressure turbines; it adds turbine work and raises net work.

> [!question]- GT_7. Back work ratio
> Compressor work divided by turbine work. Large in a gas turbine, about two-thirds in simple units.

> [!question]- GT_8. Single-shaft and double-shaft gas turbine
> Single-shaft: compressor, turbine and load on one shaft, constant speed, generator drive. Double-shaft: a gas generator turbine drives the compressor and a free power turbine drives the load.

> [!question]- GT_9. Aeroderivative gas turbine
> Adapted from an aircraft engine: light, high pressure ratio, quick starting; used for peaking, mobile and offshore power.

> [!question]- GT_10. Heat recovery steam generator (HRSG)
> The boiler in a combined cycle that raises steam from the gas turbine exhaust, which leaves the stack at about 90 to 150 °C.

> [!question]- GT_11. Compressor surge
> Unstable flow reversal in the compressor when it is pushed past its stable operating range.

> [!question]- GT_12. Peak-load versus base-load use
> A simple-cycle gas turbine is a peak-load plant: low capital cost, quick start, high fuel cost. In combined cycle it serves base and intermediate load.


## Theory check

> [!question]- GQ1. Why is the gas turbine not self-starting?
> The turbine cannot drive the compressor until it is up to speed, so a starting motor (or the generator run as a motor) brings it to the minimum firing speed.

> [!question]- GQ2. What is the main disadvantage of the simple gas turbine?
> About 65 % of the turbine power drives the compressor, so the thermal efficiency is low and part-load efficiency is poor.

> [!question]- GQ3. Does ideal Brayton efficiency depend on turbine inlet temperature?
> No. It depends on the pressure ratio only: $e = 1 - 1/r_p^{(k-1)/k}$. Raising $T_3$ raises net work, not efficiency.

> [!question]- GQ4. Does a regenerator change the net work?
> No. It saves fuel only, so efficiency rises while net work stays the same.

> [!question]- GQ5. Intercooling and reheating alone: what happens to work and efficiency?
> Work rises, efficiency falls, because more heat must be added and the exhaust is hotter. With regeneration, efficiency rises too.

> [!question]- GQ6. Open cycle: two disadvantages
> Part-load efficiency falls rapidly; sensitive to ambient temperature, pressure and humidity; needs dust kept out; deposits foul the blades.

> [!question]- GQ7. Closed cycle: two advantages
> Insensitive to atmospheric conditions and dust; part-load efficiency maintained; smaller machines because of the dense working fluid; inferior fuel can fire the external heater.

> [!question]- GQ8. Which fuel is preferred, and when can the fuel mass be neglected?
> Natural gas is preferred. In a cold-air analysis the fuel-air ratio is small (about 0.02), so $\dot m_g \approx \dot m_a$, unless the problem says to include it.

> [!question]- GQ9. What must be true for a regenerator to help?
> The exhaust must be hotter than the compressed air ($T_4' > T_2'$). At high pressure ratios it does not help.

> [!question]- GQ10. Where does the combined cycle gain come from?
> Heat rejected in the gas turbine exhaust (about 60 % of the fuel energy) raises steam in the HRSG to drive a steam turbine.

> [!question]- GQ11. How do intercooling alone, reheat alone, and intercooling + reheat + regeneration affect thermal efficiency?
> Intercooling alone and reheat alone each lower thermal efficiency (though they reduce BWR and raise net work). Pairing them with regeneration recovers the hotter exhaust and raises thermal efficiency.

> [!question]- GQ12. Why does dividing gross turbine power by $w_{\text{net}}$ instead of $w_T$ roughly double the calculated air flow rate?
> Because a gas turbine's back work ratio is roughly 50 to 65 %, $w_{\text{net}}$ is only about 35 to 50 % of $w_T$. Dividing gross $\dot W_T$ by $w_{\text{net}}$ overstates $\dot m_a$ by a factor of $1/(1 - \text{BWR})$.
