---
type: drill-set
generated: drill_to_md
drill: thermo2-gas-power-cycles
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 2
semester: 2nd Year - 2nd Semester
topic: "Gas Power Cycles"
companion: "[[Gas Power Cycles - Reviewer]]"
tags:
  - drill
---
# Gas Power Cycles - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Gas Power Cycles - Reviewer]].

## Formulas from memory

> [!question]- GPC1F1. Compression ratio $r_k$ in terms of cylinder volumes and in terms of percent clearance $c$
> $$r_k = \frac{V_1}{V_2} = \frac{V_D + V_c}{V_c} = 1 + \frac{1}{c}$$ Dimensionless volume ratio (for Otto, also $V_4/V_3$).

> [!question]- GPC1F2. Percent clearance $c$, displacement volume $V_D$, and mean effective pressure $P_m$ (MEP)
> $$c = \frac{V_c}{V_D} = \frac{1}{r_k - 1}, \quad V_D = V_1 - V_2 = \frac{\pi}{4}D^2 L, \quad P_m = \frac{W_{\text{net}}}{V_D} = \frac{w_{\text{net}}}{v_1 - v_2}$$ with $P_m$ in kPa when $w_{\text{net}}$ is in kJ/kg and $v$ is in $\text{m}^3/\text{kg}$.

> [!question]- GPC1F3. Cold-air-standard Otto cycle thermal efficiency $e$ and isentropic temperature ratio
> $$e = 1 - \frac{1}{r_k^{k-1}}, \qquad \frac{T_2}{T_1} = \frac{T_3}{T_4} = r_k^{k-1}$$ with $k = 1.4$ for cold air ($k - 1 = 0.4$).

> [!question]- GPC1F4. Otto cycle specific heat added $q_A$, specific heat rejected $q_R$, and net work $w_{\text{net}}$
> $$q_A = c_v(T_3 - T_2), \quad q_R = c_v(T_4 - T_1), \quad w_{\text{net}} = q_A - q_R$$ with $c_v = 0.718\ \text{kJ/(kg}\cdot\text{K)}$ and $T$ in K.

> [!question]- GPC1F5. Diesel cycle cutoff ratio $r_c$, expansion ratio $r_e$, relation to $r_k$, and $r_c$ for fuel cutoff at $p\ \%$ of stroke
> $$r_c = \frac{V_3}{V_2} = \frac{T_3}{T_2}, \quad r_e = \frac{V_4}{V_3}, \quad r_k = r_c r_e, \quad r_c = 1 + \frac{p}{100}(r_k - 1)$$

> [!question]- GPC1F6. Cold-air-standard Diesel cycle thermal efficiency $e$, heat transfers $q_A$ and $q_R$, and exhaust temperature shortcut $T_4$
> $$e = 1 - \frac{1}{r_k^{k-1}}\cdot\frac{r_c^k - 1}{k(r_c - 1)}, \quad q_A = c_p(T_3 - T_2), \quad q_R = c_v(T_4 - T_1), \quad T_4 = T_1 r_c^k$$

> [!question]- GPC1F7. Dual (limited-pressure) cycle heat added $q_A$, exhaust temperature $T_5$, and closed-form thermal efficiency $e$
> $$q_A = c_v(T_3 - T_2) + c_p(T_4 - T_3), \quad T_5 = T_1 r_p r_c^k, \quad e = 1 - \frac{1}{r_k^{k-1}}\cdot\frac{r_p r_c^k - 1}{(r_p - 1) + r_p k(r_c - 1)}$$ where $r_p = P_3/P_2$ and $r_c = V_4/V_3$.

> [!question]- GPC1F8. Cold-air-standard ideal Brayton cycle thermal efficiency $e$ and isentropic temperature ratio in terms of pressure ratio $r_p$
> $$e = 1 - \frac{1}{r_p^{(k-1)/k}} = 1 - \frac{T_1}{T_2}, \qquad \frac{T_2}{T_1} = \frac{T_3}{T_4} = r_p^{(k-1)/k}$$ where $r_p = P_2/P_1 = P_3/P_4$ and $(k - 1)/k = 0.2857$ for $k = 1.4$.

> [!question]- GPC1F9. Brayton back work ratio $BWR$ and inlet mass flow rate $\dot{m}$ from volumetric flow rate $\dot{V}_1$
> $$BWR = \frac{W_C}{W_t} = \frac{w_c}{w_t}, \qquad \dot{m} = \frac{P_1 \dot{V}_1}{R T_1}$$ with $P_1$ in kPa, $\dot{V}_1$ in $\text{m}^3/\text{s}$, $R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, and $T_1$ in K.

> [!question]- GPC1F10. Optimum pressure ratio $r_{p,\text{opt}}$ for maximum net work per kg in a cold-air-standard Brayton cycle
> $$r_{p,\text{opt}} = \left(\frac{T_3}{T_1}\right)^{k/[2(k-1)]}, \qquad T_2 = T_4 = \sqrt{T_1 T_3}$$ For $k = 1.4$, the exponent $k/[2(k-1)] = 1.75$.

> [!question]- GPC1F11. Compressor isentropic efficiency $e_c$ and turbine isentropic efficiency $e_t$ (enthalpy and constant-$c_p$ forms)
> $$e_c = \frac{h_{2s} - h_1}{h_{2a} - h_1} \approx \frac{T_{2s} - T_1}{T_{2a} - T_1}, \qquad e_t = \frac{h_3 - h_{4a}}{h_3 - h_{4s}} \approx \frac{T_3 - T_{4a}}{T_3 - T_{4s}}$$ Thus $w_{c,a} = w_{c,s}/e_c$ and $w_{t,a} = e_t w_{t,s}$.

> [!question]- GPC1F12. Regenerator effectiveness $\varepsilon$, ideal regenerative Brayton efficiency, and optimum intermediate pressure $P_x$ for two-stage intercooling
> $$\varepsilon = \frac{h_5 - h_2}{h_4 - h_2} \approx \frac{T_5 - T_2}{T_4 - T_2}, \quad e_{\text{regen,ideal}} = 1 - \frac{T_1}{T_3} r_p^{(k-1)/k}, \quad P_x = \sqrt{P_1 P_2}$$


## Problems with fresh numbers

### GPC1P1

An air-standard Otto cycle has a compression ratio of 8.5. At the start of compression, air is at 110 kPa and 300 K. Heat added during constant-volume combustion is 1000 kJ/kg. Use $c_v = 0.718\ \text{kJ/(kg}\cdot\text{K)}$, $R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, and $k = 1.4$.

> [!question]- Part 1. Find the temperature after compression $T_2$ and the peak temperature $T_3$, both in K.
> **Hint**
>
> $T_2 = T_1 r_k^{k-1}$ and $T_3 = T_2 + q_A/c_v$.
>
> **Work**
>
> $T_2 = (300)(8.5)^{0.4} = 706.1\text{ K}$; $T_3 = 706.1 + 1000/0.718 = 2,098.9\text{ K}$
>
> **Answer:** $T2 = 706.1$ K; $T3 = 2,098.9$ K

> [!question]- Part 2. Find the net work $w_{\text{net}}$ (kJ/kg) and the thermal efficiency $e$ (%).
> **Hint**
>
> $e = 1 - r_k^{1-k}$ and $w_{\text{net}} = e q_A = q_A - c_v(T_4 - T_1)$.
>
> **Work**
>
> $T_4 = 2,098.9/(8.5)^{0.4} = 891.7\text{ K}$; $q_R = 0.718(891.7 - 300) = 424.8\text{ kJ/kg}$; $w_{\text{net}} = 1000 - 424.8 = 575.2\text{ kJ/kg}$; $e = 1 - 1/(8.5)^{0.4} = 57.5\%$
>
> **Answer:** $w_net = 575.2$ kJ/kg; $e = 57.52$ %

> [!question]- Part 3. Find the mean effective pressure $P_m$ (kPa) and the percent clearance $c$ (%).
> **Hint**
>
> $v_1 = RT_1/P_1$, $v_2 = v_1/r_k$, $P_m = w_{\text{net}}/(v_1 - v_2)$, and $c = 1/(r_k - 1)$.
>
> **Work**
>
> $v_1 = (0.287)(300)/(110) = 0.7827\text{ m}^3/\text{kg}$; $v_2 = 0.0921\text{ m}^3/\text{kg}$; $P_m = 575.2/(0.7827 - 0.0921) = 832.8\text{ kPa}$; $c = 100/(8.5 - 1) = 13.3\%$
>
> **Answer:** $P_m = 832.8$ kPa; $c = 13.33$ %

### GPC1P2

An air-standard Diesel cycle has a compression ratio of 21 and a cutoff ratio of 2.3. At the beginning of compression, the air is at 100 kPa and 305 K. Use $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $c_v = 0.718\ \text{kJ/(kg}\cdot\text{K)}$, $R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, and $k = 1.4$.

> [!question]- Part 1. Find the heat added $q_A$ in kJ/kg.
> **Hint**
>
> $T_2 = T_1 r_k^{k-1}$, $T_3 = r_c T_2$, and $q_A = c_p(T_3 - T_2)$.
>
> **Work**
>
> $T_2 = (305)(21)^{0.4} = 1,030.8\text{ K}$; $T_3 = (2.3)(1,030.8) = 2,370.9\text{ K}$; $q_A = 1.005(2,370.9 - 1,030.8) = 1,346.8\text{ kJ/kg}$
>
> **Answer:** $q_A = 1,346.8$ kJ/kg

> [!question]- Part 2. Find the net work $w_{\text{net}}$ (kJ/kg) and thermal efficiency $e$ (%).
> **Hint**
>
> $T_4 = T_1 r_c^k$, $q_R = c_v(T_4 - T_1)$, $w_{\text{net}} = q_A - q_R$, and $e = w_{\text{net}}/q_A$.
>
> **Work**
>
> $T_4 = (305)(2.3)^{1.4} = 978.9\text{ K}$; $q_R = 0.718(978.9 - 305) = 483.8\text{ kJ/kg}$; $w_{\text{net}} = 1,346.8 - 483.8 = 863.0\text{ kJ/kg}$; $e = 64.1\%$
>
> **Answer:** $w_net = 863.0$ kJ/kg; $e = 64.08$ %

> [!question]- Part 3. Find the mean effective pressure $P_m$ in kPa.
> **Hint**
>
> $v_1 = RT_1/P_1$, $v_2 = v_1/r_k$, and $P_m = w_{\text{net}}/(v_1 - v_2)$.
>
> **Work**
>
> $v_1 = (0.287)(305)/(100) = 0.8753\text{ m}^3/\text{kg}$; $v_2 = 0.04168\text{ m}^3/\text{kg}$; $P_m = 863.0/(0.8753 - 0.04168) = 1,035.1\text{ kPa}$
>
> **Answer:** $P_m = 1,035.1$ kPa

### GPC1P3

An air-standard dual (limited-pressure) cycle has a compression ratio $r_k = 14$, pressure ratio $r_p = 1.3$, and cutoff ratio $r_c = 1.5$. Air enters compression at 100 kPa and 305 K. Use $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $c_v = 0.718\ \text{kJ/(kg}\cdot\text{K)}$, and $k = 1.4$.

> [!question]- Part 1. Find the end-of-constant-volume temperature $T_3$ and peak temperature $T_4$, both in K.
> **Hint**
>
> $T_2 = T_1 r_k^{k-1}$, $T_3 = r_p T_2$, and $T_4 = r_c T_3$.
>
> **Work**
>
> $T_2 = (305)(14)^{0.4} = 876.5\text{ K}$; $T_3 = (1.3)(876.5) = 1,139.4\text{ K}$; $T_4 = (1.5)(1,139.4) = 1,709.2\text{ K}$
>
> **Answer:** $T3 = 1,139.4$ K; $T4 = 1,709.2$ K

> [!question]- Part 2. Find the total heat added $q_A$ in kJ/kg.
> **Hint**
>
> $q_A = c_v(T_3 - T_2) + c_p(T_4 - T_3)$.
>
> **Work**
>
> $Q_x = 0.718(1,139.4 - 876.5) = 188.8\text{ kJ/kg}$; $Q_y = 1.005(1,709.2 - 1,139.4) = 572.6\text{ kJ/kg}$; $q_A = 761.4\text{ kJ/kg}$
>
> **Answer:** $q_A = 761.4$ kJ/kg

> [!question]- Part 3. Find the net work $w_{\text{net}}$ (kJ/kg) and thermal efficiency $e$ (%).
> **Hint**
>
> $T_5 = T_1 r_p r_c^k$, $q_R = c_v(T_5 - T_1)$, $w_{\text{net}} = q_A - q_R$, and $e = w_{\text{net}}/q_A$.
>
> **Work**
>
> $T_5 = (305)(1.3)(1.5)^{1.4} = 699.5\text{ K}$; $q_R = 0.718(699.5 - 305) = 283.2\text{ kJ/kg}$; $w_{\text{net}} = 761.4 - 283.2 = 478.1\text{ kJ/kg}$; $e = 62.8\%$
>
> **Answer:** $w_net = 478.1$ kJ/kg; $e = 62.80$ %

### GPC1P4

An ideal cold-air-standard Brayton cycle operates with a pressure ratio of 9. Air enters the compressor at 300 K and enters the turbine at 1400 K. Use $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$ and $k = 1.4$.

> [!question]- Part 1. Find the compressor exit temperature $T_2$ and turbine exit temperature $T_4$, both in K.
> **Hint**
>
> $T_2 = T_1 r_p^{(k-1)/k}$ and $T_4 = T_3 / r_p^{(k-1)/k}$.
>
> **Work**
>
> $r_p^{(k-1)/k} = (9)^{0.4/1.4} = 1.8734$; $T_2 = (300)(1.8734) = 562.0\text{ K}$; $T_4 = 1400/1.8734 = 747.3\text{ K}$
>
> **Answer:** $T2 = 562.0$ K; $T4 = 747.3$ K

> [!question]- Part 2. Find the back work ratio $BWR$ (%) and thermal efficiency $e$ (%).
> **Hint**
>
> $BWR = w_c/w_t = (T_2 - T_1)/(T_3 - T_4)$ and $e = 1 - 1/r_p^{(k-1)/k}$.
>
> **Work**
>
> $w_c = 263.3\text{ kJ/kg}$, $w_t = 656.0\text{ kJ/kg}$; $BWR = 263.3/656.0 = 40.1\%$; $e = 1 - 1/1.8734 = 46.6\%$
>
> **Answer:** $BWR = 40.15$ %; $e = 46.62$ %

> [!question]- Part 3. Find the optimum pressure ratio $r_{p,\text{opt}}$ that maximizes net work per kg for these inlet temperatures.
> **Hint**
>
> $r_{p,\text{opt}} = (T_3/T_1)^{k/[2(k-1)]}$.
>
> **Work**
>
> $r_{p,\text{opt}} = (1400/300)^{1.4/0.8} = 14.8$
>
> **Answer:** $r_p,opt = 14.82$

### GPC1P5

Air enters the compressor of an actual cold-air-standard Brayton cycle at 100 kPa and 300 K with a volumetric flow rate of 5.5 $\text{m}^3/\text{s}$. The pressure ratio is 10, the turbine inlet temperature is 1400 K, the compressor isentropic efficiency is 78 %, and the turbine isentropic efficiency is 80 %. Use $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$, $R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, and $k = 1.4$.

> [!question]- Part 1. Find the actual compressor exit temperature $T_{2a}$ and actual turbine exit temperature $T_{4a}$, both in K.
> **Hint**
>
> $T_{2a} = T_1 + (T_{2s} - T_1)/e_c$ and $T_{4a} = T_3 - e_t(T_3 - T_{4s})$.
>
> **Work**
>
> $T_{2s} = 579.2\text{ K} \Rightarrow T_{2a} = 300 + (579.2 - 300)/0.78 = 658.0\text{ K}$; $T_{4s} = 725.1\text{ K} \Rightarrow T_{4a} = 1400 - 0.80(1400 - 725.1) = 860.1\text{ K}$
>
> **Answer:** $T2a = 658.0$ K; $T4a = 860.1$ K

> [!question]- Part 2. Find the thermal efficiency $e$ (%) and back work ratio $BWR$ (%).
> **Hint**
>
> $w_c = c_p(T_{2a} - T_1)$, $w_t = c_p(T_3 - T_{4a})$, $q_A = c_p(T_3 - T_{2a})$, $e = (w_t - w_c)/q_A$, and $BWR = w_c/w_t$.
>
> **Work**
>
> $w_c = 359.8\text{ kJ/kg}$, $w_t = 542.6\text{ kJ/kg}$, $q_A = 745.7\text{ kJ/kg}$; $e = 182.8/745.7 = 24.5\%$; $BWR = 359.8/542.6 = 66.3\%$
>
> **Answer:** $e = 24.52$ %; $BWR = 66.30$ %

> [!question]- Part 3. Find the net power developed $\dot{W}_{\text{net}}$ in kW.
> **Hint**
>
> $\dot{m} = P_1 \dot{V}_1/(RT_1)$ and $\dot{W}_{\text{net}} = \dot{m}(w_t - w_c)$.
>
> **Work**
>
> $\dot{m} = (100)(5.5)/[(0.287)(300)] = 6.388\text{ kg/s}$; $\dot{W}_{\text{net}} = (6.388)(182.8) = 1,168\text{ kW}$
>
> **Answer:** $W_net = 1,168$ kW

### GPC1P6

In a variable-specific-heat Brayton cycle (air enters at 100 kPa, 300 K, $h_1 = 300.19\ \text{kJ/kg}$, volumetric flow rate 5.0 $\text{m}^3/\text{s}$), Table A-17 gives isentropic states $h_{2s} = 550\ \text{kJ/kg}$, $h_3 = 1500\ \text{kJ/kg}$, and $h_{4s} = 800\ \text{kJ/kg}$. The compressor efficiency is 82 % and the turbine efficiency is 90 %.

> [!question]- Part 1. Find the actual compressor work $w_{c,a}$ and actual turbine work $w_{t,a}$, both in kJ/kg.
> **Hint**
>
> $w_{c,a} = (h_{2s} - h_1)/e_c$ and $w_{t,a} = e_t(h_3 - h_{4s})$.
>
> **Work**
>
> $w_{c,a} = (550 - 300.19)/0.82 = 304.65\text{ kJ/kg}$; $w_{t,a} = 0.90(1500 - 800) = 630.00\text{ kJ/kg}$
>
> **Answer:** $w_c,a = 304.65$ kJ/kg; $w_t,a = 630.00$ kJ/kg

> [!question]- Part 2. Find the cycle thermal efficiency $e$ (%) and back work ratio $BWR$ (%).
> **Hint**
>
> $h_{2a} = h_1 + w_{c,a}$, $q_A = h_3 - h_{2a}$, $e = (w_{t,a} - w_{c,a})/q_A$, and $BWR = w_{c,a}/w_{t,a}$.
>
> **Work**
>
> $h_{2a} = 300.19 + 304.65 = 604.84\text{ kJ/kg}$; $q_A = 1500 - 604.84 = 895.16\text{ kJ/kg}$; $e = 325.35/895.16 = 36.3\%$; $BWR = 304.65/630.00 = 48.4\%$
>
> **Answer:** $e = 36.35$ %; $BWR = 48.36$ %

> [!question]- Part 3. Find the net power developed $\dot{W}_{\text{net}}$ in kW.
> **Hint**
>
> $\dot{m} = P_1 \dot{V}_1/(RT_1)$ with $R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, then $\dot{W}_{\text{net}} = \dot{m}(w_{t,a} - w_{c,a})$.
>
> **Work**
>
> $\dot{m} = (100)(5.0)/[(0.287)(300)] = 5.807\text{ kg/s}$; $\dot{W}_{\text{net}} = (5.807)(325.35) = 1,889\text{ kW}$
>
> **Answer:** $W_net = 1,889$ kW

### GPC1P7

A regenerator with effectiveness $\varepsilon = 70\%$ is added to an ideal cold-air-standard Brayton cycle having pressure ratio $r_p = 8$, compressor inlet temperature $T_1 = 300$ K, and turbine inlet temperature $T_3 = 1350$ K. Use $c_p = 1.005\ \text{kJ/(kg}\cdot\text{K)}$ and $k = 1.4$.

> [!question]- Part 1. Find the air temperature leaving the regenerator $T_5$ (K) and the combustor heat added $q_A$ (kJ/kg).
> **Hint**
>
> $T_2 = T_1 r_p^{(k-1)/k}$, $T_4 = T_3/r_p^{(k-1)/k}$, $T_5 = T_2 + \varepsilon(T_4 - T_2)$, and $q_A = c_p(T_3 - T_5)$.
>
> **Work**
>
> $T_2 = 543.4\text{ K}$, $T_4 = 745.3\text{ K}$; $T_5 = 543.4 + 0.70(745.3 - 543.4) = 684.7\text{ K}$; $q_A = 1.005(1350 - 684.7) = 668.6\text{ kJ/kg}$
>
> **Answer:** $T5 = 684.7$ K; $q_A = 668.6$ kJ/kg

> [!question]- Part 2. Find the thermal efficiency with this regenerator $e$ (%) and the efficiency with an ideal regenerator $e_{\text{ideal}}$ (%).
> **Hint**
>
> $w_{\text{net}} = c_p[(T_3 - T_4) - (T_2 - T_1)]$, $e = w_{\text{net}}/q_A$, and $e_{\text{ideal}} = 1 - (T_1/T_3)r_p^{(k-1)/k}$.
>
> **Work**
>
> $w_{\text{net}} = 363.1\text{ kJ/kg}$; $e = 363.1/668.6 = 54.3\%$; $e_{\text{ideal}} = 1 - (300/1350)(1.8114) = 59.7\%$
>
> **Answer:** $e = 54.31$ %; $e_ideal = 59.75$ %


## Terms

> [!question]- GPC1T1. Internal combustion (IC) engine vs. external combustion engine
> An IC engine burns fuel inside the work-producing unit so combustion products form the working fluid (gasoline, diesel, gas turbines). An external combustion engine burns fuel outside and transfers heat through a wall (Rankine steam plant).

> [!question]- GPC1T2. Air-standard assumptions (and cold-air-standard analysis)
> Air behaves as an ideal gas in an internally reversible closed loop, with combustion replaced by external heat addition and exhaust by heat rejection. Cold-air-standard adds constant room-temperature specific heats ($c_p = 1.005$, $c_v = 0.718\ \text{kJ/(kg}\cdot\text{K)}$, $k = 1.4$).

> [!question]- GPC1T3. Bore ($D$), stroke ($L$), top dead center (TDC), and bottom dead center (BDC)
> Bore is the cylinder diameter; stroke is piston travel between extreme positions. TDC is the piston position at minimum cylinder volume, and BDC is the position at maximum volume.

> [!question]- GPC1T4. Clearance volume ($V_c$) and displacement (swept) volume ($V_D$)
> Clearance volume $V_c$ is the minimum volume trapped at TDC. Displacement volume $V_D = V_{\max} - V_{\min} = \frac{\pi}{4}D^2 L$ is the volume swept by the piston per stroke.

> [!question]- GPC1T5. Compression ratio ($r_k$) and percent clearance ($c$)
> Compression ratio $r_k = V_1/V_2$ is the ratio of maximum to minimum cylinder volume (a volume ratio, not a pressure ratio). Percent clearance $c = V_c/V_D = 1/(r_k - 1)$ expresses clearance as a fraction of displacement.

> [!question]- GPC1T6. Mean effective pressure (MEP, $P_m$)
> The constant hypothetical pressure that, acting on the piston through one full stroke, would produce the same net work as the actual cycle ($P_m = W_{\text{net}}/V_D$). It allows fair comparison of engines of different sizes.

> [!question]- GPC1T7. Cutoff ratio ($r_c$) and expansion ratio ($r_e$)
> Cutoff ratio is the volume ratio across constant-pressure heat addition ($V_3/V_2$ in Diesel, $V_4/V_3$ in dual), representing fuel load. Expansion ratio is the volume ratio across isentropic expansion ($V_4/V_3$ in Diesel), with $r_k = r_c r_e$.

> [!question]- GPC1T8. Back work ratio ($BWR$)
> The fraction of turbine work consumed to drive the compressor ($W_C/W_t$). In gas turbines it is typically 40 to 60 % because the compressor handles a large-volume gas, compared with about 1 % in Rankine pumps.

> [!question]- GPC1T9. Regenerator (recuperator) and regenerator effectiveness ($\varepsilon$)
> A counter-flow heat exchanger that uses hot turbine exhaust gas to preheat compressed air before the combustor. Effectiveness $\varepsilon = (h_5 - h_2)/(h_4 - h_2)$ is the ratio of actual heat recovered to the maximum possible.

> [!question]- GPC1T10. Ericsson cycle vs. Stirling cycle
> Both use isothermal compression and isothermal expansion with ideal regeneration and reach Carnot efficiency ($1 - T_L/T_H$). Ericsson regenerates at constant pressure, while Stirling regenerates at constant volume.

> [!question]- GPC1T11. Octane number vs. cetane number
> Octane number rates spark-ignition knock resistance (% iso-octane in iso-octane/n-heptane). Cetane number rates diesel ignition quality (% n-cetane matching ignition delay); gasoline needs high octane while diesel needs high cetane.


## Theory check

> [!question]- GPC1C1. Otto efficiency depends only on $r_k$. Why can a spark-ignition engine not simply run at $r_k = 20$?
> Knock (autoignition). Because the fuel-air mixture is compressed together, high compression heats the unburned end gas until it autoignites ahead of the flame front, limiting practical spark-ignition $r_k$ to about 8 to 12.

> [!question]- GPC1C2. Rank Otto, dual, and Diesel efficiency (a) at the same compression ratio and heat input, and (b) at the same peak pressure and temperature.
> (a) Same $r_k$ and heat input: Otto > dual > Diesel. (b) Same peak $P$ and $T$: Diesel > dual > Otto.

> [!question]- GPC1C3. At the same compression ratio, Otto is more efficient than Diesel. Why are real diesel engines more efficient in practice?
> A diesel engine compresses air alone with no fuel present, so there is no knock limit and it operates at much higher compression ratios (about 14 to 22 vs. 8 to 12 for gasoline).

> [!question]- GPC1C4. What happens to Diesel thermal efficiency as the cutoff ratio $r_c$ (engine load) increases, and why?
> Efficiency decreases because the cutoff factor $B = (r_c^k - 1)/[k(r_c - 1)]$ grows with $r_c$: more fuel burns later in the power stroke, leaving less expansion to convert that heat into work.

> [!question]- GPC1C5. Why is the Brayton cycle so sensitive to compressor and turbine isentropic efficiencies compared with a Rankine cycle?
> Compressing a gas takes 40 to 60 % of turbine output ($BWR$), so net work is a small difference between two large numbers. A 20 % loss in both machines can cut net power roughly in half.

> [!question]- GPC1C6. When does a Brayton regenerator stop helping, and how does ideal regenerative Brayton efficiency change as pressure ratio $r_p$ rises?
> Regeneration helps only when $T_4 > T_2$; above $r_{p,\text{opt}}$ the exhaust is colder than the compressed air and would cool it. Ideal regenerative efficiency $1 - (T_1/T_3)r_p^{(k-1)/k}$ falls as $r_p$ rises.

> [!question]- GPC1C7. How do intercooling and reheating affect Brayton net work, back work ratio, and thermal efficiency (alone vs. with regeneration)?
> Both increase net work and lower $BWR$. Alone, either lowers thermal efficiency (more heat added at lower average temperature); paired with regeneration, both raise efficiency by recovering the hotter exhaust.

> [!question]- GPC1C8. When should you use Table A-17 relative pressure $P_r$ instead of $T_2/T_1 = r_p^{(k-1)/k}$, and how is $P_r$ applied?
> Use Table A-17 when temperatures exceed about 1000 K and $c_p$ varies noticeably. For an isentropic process, $P_{r2}/P_{r1} = P_2/P_1$: multiply $P_r$ by $r_p$ for compression (or divide for expansion) and interpolate $h$.
