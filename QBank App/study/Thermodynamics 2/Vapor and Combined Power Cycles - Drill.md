---
type: drill-set
generated: drill_to_md
drill: thermo2-vapor-and-combined-power-cycles
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 2
semester: 2nd Year - 2nd Semester
topic: "Vapor and Combined Power Cycles"
companion: "[[Vapor and Combined Power Cycles - Reviewer]]"
tags:
  - drill
---
# Vapor and Combined Power Cycles - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Vapor and Combined Power Cycles - Reviewer]].

## Formulas from memory

> [!question]- VPC1F1. Quality $x$ from entropy (or enthalpy) and mixture property $\phi$ inside the vapor dome
> $$x = \frac{s - s_f}{s_{fg}} = \frac{h - h_f}{h_{fg}}, \qquad \phi = \phi_f + x\phi_{fg}$$ Applies only in the wet region ($s_f \le s \le s_g$); always check $s$ against $s_g$ first.

> [!question]- VPC1F2. Linear interpolation factor $f$ and interpolated property $\psi$ between bracketing table rows
> $$f = \frac{\phi - \phi_1}{\phi_2 - \phi_1}, \qquad \psi = \psi_1 + f(\psi_2 - \psi_1)$$ Form $f$ on the given property $\phi$ and apply the same $f$ to every other column.

> [!question]- VPC1F3. Incompressible liquid isentropic pump work $w_{P,s}$ and pump exit enthalpy $h_{\text{out}}$
> $$w_{P,s} \approx v_{\text{in}}(P_{\text{out}} - P_{\text{in}}), \qquad h_{\text{out}} = h_{\text{in}} + w_P$$ With $v_{\text{in}}$ in $\text{m}^3/\text{kg}$ and $P$ in kPa, $w_P$ is directly in kJ/kg.

> [!question]- VPC1F4. Simple ideal Rankine cycle (states 1 to 4): $Q_A$, $Q_R$, $W_T$, $W_{\text{net}}$, and $e_{th}$
> $$Q_A = h_1 - h_4, \quad Q_R = h_2 - h_3, \quad W_T = h_1 - h_2, \quad W_{\text{net}} = W_T - W_P = Q_A - Q_R, \quad e_{th} = \frac{W_{\text{net}}}{Q_A}$$ First-law check: $W_T - W_P$ must equal $Q_A - Q_R$.

> [!question]- VPC1F5. Actual turbine work $W_{T,a}$, actual exhaust enthalpy $h_{2a}$, actual pump work $W_{P,a}$, and actual pump exit $h_{4a}$
> $$W_{T,a} = e_t(h_1 - h_{2s}), \quad h_{2a} = h_1 - W_{T,a}, \quad W_{P,a} = \frac{W_{P,s}}{e_p}, \quad h_{4a} = h_3 + W_{P,a}$$ Turbine efficiency multiplies ideal work; pump efficiency divides ideal work.

> [!question]- VPC1F6. Back work ratio ($BWR$), work ratio ($WR$), steam rate ($SR$), and heat rate ($HR$)
> $$BWR = \frac{W_P}{W_T}, \quad WR = \frac{W_{\text{net}}}{W_T} = 1 - BWR, \quad SR = \frac{3600}{W_{\text{net}}}\text{ (kg/kWh)}, \quad HR = \frac{3600}{e_{th}}\text{ (kJ/kWh)}$$ In US units: $SR = 2545/W_{\text{net}}$ (lbm/(hp$\cdot$h)) and $HR = 3412/e_{th}$ (Btu/kWh).

> [!question]- VPC1F7. Rankine engine thermal efficiency ($e_e$), Carnot efficiency ($\eta_C$), and second-law efficiency ($\eta_{II}$)
> $$e_e = \frac{W_T}{h_1 - h_{f2}}, \qquad \eta_C = 1 - \frac{T_L}{T_H}, \qquad \eta_{II} = \frac{e_{th}}{\eta_C}$$ Use absolute temperatures (K) with $T_H$ equal to the highest temperature in the cycle and $T_L$ equal to condenser $T_{\text{sat}}$.

> [!question]- VPC1F8. Ideal reheat cycle (1 HP in, 2 HP out, 3 reheat out, 4 LP out, 5 cond. out, 6 pump out): $W_T$, $Q_{\text{total}}$, and $Q_R$
> $$W_T = (h_1 - h_2) + (h_3 - h_4), \quad Q_{\text{total}} = (h_1 - h_6) + (h_3 - h_2), \quad Q_R = h_4 - h_5$$ Cycle efficiency divides $W_{\text{net}} = W_T - W_P$ by $Q_{\text{total}}$ (boiler plus reheater).

> [!question]- VPC1F9. Open feedwater heater (OFWH) extraction mass fraction $y$ for a heater discharging flow $G$ (and for $G = 1$)
> $$y = \frac{G(h_{\text{out}} - h_{\text{liq,in}})}{h_{\text{bled}} - h_{\text{liq,in}}}, \qquad \text{for } G = 1:\ y = \frac{h_{\text{out}} - h_{\text{liq,in}}}{h_{\text{bled}} - h_{\text{liq,in}}}$$ Derived from the steady-flow energy balance $y h_{\text{bled}} + (G - y) h_{\text{liq,in}} = G h_{\text{out}}$.

> [!question]- VPC1F10. Two closed feedwater heaters with drains cascaded backward: $y_1$, $y_2$, and the steam-trap relation
> $$y_1 = \frac{h_8 - h_7}{h_2 - h_{11}}, \qquad y_2 = \frac{(h_7 - h_6) - y_1(h_{11} - h_9)}{h_3 - h_9}, \qquad h_{12} = h_{11}$$ Solve $y_1$ first; the subtracted term $y_1(h_{11} - h_9)$ accounts for heat supplied by the cascaded HP drain.

> [!question]- VPC1F11. Two closed feedwater heaters with drains pumped forward: $y_1$, $y_2$, and the HP mixing junction
> $$y_1 = \frac{h_9 - h_8}{(h_2 - h_{11}) + (h_9 - h_8)}, \quad y_2 = \frac{(1 - y_1)(h_7 - h_6)}{(h_3 - h_{13}) + (h_7 - h_6)}, \quad h_{10} = (1 - y_1)h_9 + y_1 h_{12}$$ The boiler inlet is the mixed state $h_{10}$, not $h_9$.

> [!question]- VPC1F12. Cogeneration utilization factor $\varepsilon_u$, HRSG energy balance, and combined-cycle efficiency upper bound $\eta_{CC}$
> $$\varepsilon_u = \frac{W_{\text{net}} + Q_p}{Q_{\text{in}}}, \quad \dot{m}_g c_p(T_{g,\text{in}} - T_{\text{stack}}) = \dot{m}_s(h_{\text{steam}} - h_{\text{feed}}), \quad \eta_{CC} = \eta_G + \eta_S - \eta_G \eta_S$$ Actual combined-cycle efficiency is $\eta_{CC} = (\dot{W}_G + \dot{W}_S)/\dot{Q}_{\text{in},G}$.


## Problems with fresh numbers

### VPC1P1

In an ideal simple Rankine cycle, steam enters the turbine at 9.5 MPa and 620 °C with $h_1 = 3,650.0\text{ kJ/kg}$ and $s_1 = 6.8900\text{ kJ/(kg}\cdot\text{K)}$, and exhausts to a condenser at $P_2 = 0.2\text{ MPa}$ ($T_{\text{sat}} = 120.21\ ^\circ\text{C}$, $v_f = 0.001061\text{ m}^3/\text{kg}$, $h_f = 504.68\text{ kJ/kg}$, $h_{fg} = 2201.56\text{ kJ/kg}$, $s_f = 1.5301\text{ kJ/(kg}\cdot\text{K)}$, $s_{fg} = 5.5968\text{ kJ/(kg}\cdot\text{K)}$).

> [!question]- Part 1. Find the turbine exhaust quality $x_2$ and exhaust enthalpy $h_2$ (kJ/kg).
> **Hint**
>
> $x_2 = (s_1 - s_f)/s_{fg}$ and $h_2 = h_f + x_2 h_{fg}$
>
> **Work**
>
> $x_2 = (6.8900 - 1.5301)/5.5968 = 0.9577$, $h_2 = 504.68 + (0.9577)(2201.56) = 2,613.1\text{ kJ/kg}$
>
> **Answer:** $x_2 = 0.9577$; $h_2 = 2,613.1$ kJ/kg

> [!question]- Part 2. Find the pump work $W_P$, turbine work $W_T$, and net work $W_{\text{net}}$ (all in kJ/kg).
> **Hint**
>
> $W_P = v_f(P_1 - P_2)$, $W_T = h_1 - h_2$, $W_{\text{net}} = W_T - W_P$
>
> **Work**
>
> $W_P = 0.001061(9.5\times 1000 - 200) = 9.87\text{ kJ/kg}$, $W_T = 3,650.0 - 2,613.1 = 1,036.9\text{ kJ/kg}$, $W_{\text{net}} = 1,036.9 - 9.87 = 1,027.1\text{ kJ/kg}$
>
> **Answer:** $W_P = 9.867$ kJ/kg; $W_T = 1,036.9$ kJ/kg; $W_{net} = 1,027.1$ kJ/kg

> [!question]- Part 3. Find the cycle thermal efficiency $e_c$, Rankine engine efficiency $e_e$, and second-law efficiency $\eta_{II}$ (all in %).
> **Hint**
>
> $e_c = W_{\text{net}}/(h_1 - h_4)$, $e_e = W_T/(h_1 - h_{f2})$, $\eta_{II} = e_c / (1 - T_L/T_H)$
>
> **Work**
>
> $h_4 = 504.68 + 9.87 = 514.55\text{ kJ/kg}$, $Q_A = 3,650.0 - 514.55 = 3,135.5\text{ kJ/kg}$, $e_c = 32.76\%$, $e_e = 32.97\%$, $\eta_{II} = 58.54\%$
>
> **Answer:** $e_c = 32.76$ %; $e_e = 32.97$ %; $\eta_{II} = 58.54$ %

### VPC1P2

An actual Rankine cycle has turbine inlet enthalpy $h_1 = 3,510.0\text{ kJ/kg}$, isentropic turbine exit enthalpy $h_{2s} = 2,650.0\text{ kJ/kg}$, condenser saturated-liquid exit $h_3 = 417.50\text{ kJ/kg}$, and isentropic pump work $W_{P,s} = 7.60\text{ kJ/kg}$. The turbine isentropic efficiency is $e_t = 0.83$ and the pump isentropic efficiency is $e_p = 0.84$.

> [!question]- Part 1. Find the actual turbine work $W_{T,a}$ and actual exhaust enthalpy $h_{2a}$ (in kJ/kg).
> **Hint**
>
> $W_{T,a} = e_t(h_1 - h_{2s})$ and $h_{2a} = h_1 - W_{T,a}$
>
> **Work**
>
> $W_{T,a} = (0.83)(3,510.0 - 2,650.0) = 713.8\text{ kJ/kg}$, $h_{2a} = 3,510.0 - 713.8 = 2,796.2\text{ kJ/kg}$
>
> **Answer:** $W_{T,a} = 713.8$ kJ/kg; $h_{2a} = 2,796.2$ kJ/kg

> [!question]- Part 2. Find the actual pump work $W_{P,a}$ and actual net cycle work $W_{\text{net}}$ (in kJ/kg).
> **Hint**
>
> $W_{P,a} = W_{P,s}/e_p$ and $W_{\text{net}} = W_{T,a} - W_{P,a}$
>
> **Work**
>
> $W_{P,a} = 7.60/0.84 = 9.05\text{ kJ/kg}$, $W_{\text{net}} = 713.8 - 9.05 = 704.8\text{ kJ/kg}$
>
> **Answer:** $W_{P,a} = 9.048$ kJ/kg; $W_{net} = 704.8$ kJ/kg

> [!question]- Part 3. Find the actual cycle thermal efficiency $e_{th}$ (%) and heat rate $HR$ (kJ/kWh).
> **Hint**
>
> $h_{4a} = h_3 + W_{P,a}$, $Q_A = h_1 - h_{4a}$, $e_{th} = W_{\text{net}}/Q_A$, $HR = 3600/e_{th}$
>
> **Work**
>
> $h_{4a} = 417.50 + 9.05 = 426.55\text{ kJ/kg}$, $Q_A = 3,083.5\text{ kJ/kg}$, $e_{th} = 22.86\%$, $HR = 15,751\text{ kJ/kWh}$
>
> **Answer:** $e_{th} = 22.86$ %; $HR = 15,751$ kJ/kWh

### VPC1P3

In an ideal reheat Rankine cycle, steam leaves the boiler at $P_1 = 9.0\text{ MPa}$ with $h_1 = 3,510.0\text{ kJ/kg}$, expands in the HP turbine to $h_2 = 2,860.0\text{ kJ/kg}$, and is reheated at constant pressure to $h_3 = 3,550.0\text{ kJ/kg}$, $s_3 = 7.6900\text{ kJ/(kg}\cdot\text{K)}$. The LP turbine expands isentropically to a $20\text{ kPa}$ condenser ($v_f = 0.001017\text{ m}^3/\text{kg}$, $h_f = 251.40\text{ kJ/kg}$, $h_{fg} = 2357.55\text{ kJ/kg}$, $s_f = 0.8320\text{ kJ/(kg}\cdot\text{K)}$, $s_{fg} = 7.0753\text{ kJ/(kg}\cdot\text{K)}$).

> [!question]- Part 1. Find the LP turbine exhaust quality $x_4$ and enthalpy $h_4$ (kJ/kg).
> **Hint**
>
> $x_4 = (s_3 - s_f)/s_{fg}$ and $h_4 = h_f + x_4 h_{fg}$
>
> **Work**
>
> $x_4 = (7.6900 - 0.8320)/7.0753 = 0.9693$, $h_4 = 251.40 + (0.9693)(2357.55) = 2,536.5\text{ kJ/kg}$
>
> **Answer:** $x_4 = 0.9693$; $h_4 = 2,536.5$ kJ/kg

> [!question]- Part 2. Find the total heat added $Q_{\text{total}}$ and total turbine work $W_T$ (in kJ/kg).
> **Hint**
>
> $W_P = v_5(P_1 - P_5)$, $h_6 = h_5 + W_P$, $Q_{\text{total}} = (h_1 - h_6) + (h_3 - h_2)$, $W_T = (h_1 - h_2) + (h_3 - h_4)$
>
> **Work**
>
> $W_P = 9.13\text{ kJ/kg}$, $h_6 = 260.53\text{ kJ/kg}$, $Q_{\text{total}} = (3,510.0 - 260.53) + (3,550.0 - 2,860.0) = 3,939.5\text{ kJ/kg}$, $W_T = 1,663.5\text{ kJ/kg}$
>
> **Answer:** $Q_{total} = 3,939.5$ kJ/kg; $W_T = 1,663.5$ kJ/kg

> [!question]- Part 3. Find the net cycle work $W_{\text{net}}$ (kJ/kg), cycle thermal efficiency $e_c$ (%), and ideal steam rate $SR$ (kg/kWh).
> **Hint**
>
> $W_{\text{net}} = W_T - W_P$, $e_c = W_{\text{net}}/Q_{\text{total}}$, $SR = 3600/W_{\text{net}}$
>
> **Work**
>
> $W_{\text{net}} = 1,663.5 - 9.13 = 1,654.3\text{ kJ/kg}$, $e_c = 41.99\%$, $SR = 3600/1,654.3 = 2.176\text{ kg/kWh}$
>
> **Answer:** $W_{net} = 1,654.3$ kJ/kg; $e_c = 41.99$ %; $SR = 2.176$ kg/kWh

### VPC1P4

An ideal regenerative Rankine cycle with one open feedwater heater operates at boiler pressure $P_1 = 11.0\text{ MPa}$, bleed pressure $P_2 = 1.2\text{ MPa}$, and condenser pressure $P_4 = 10\text{ kPa}$. Steam enters the turbine at $h_1 = 3,480.0\text{ kJ/kg}$, is bled at $h_2 = 2,840.0\text{ kJ/kg}$, and exhausts to the condenser at $h_3 = 2,070.0\text{ kJ/kg}$. Saturated-liquid properties: at $10\text{ kPa}$, $h_4 = 191.81\text{ kJ/kg}$, $v_4 = 0.001010\text{ m}^3/\text{kg}$; at $1.2\text{ MPa}$, $h_6 = 798.50\text{ kJ/kg}$, $v_6 = 0.001139\text{ m}^3/\text{kg}$.

> [!question]- Part 1. Find the bled steam mass fraction $m$ (kg per kg of throttle steam).
> **Hint**
>
> $W_{P1} = v_4(P_2 - P_4)$, $h_5 = h_4 + W_{P1}$, and $m = (h_6 - h_5)/(h_2 - h_5)$
>
> **Work**
>
> $W_{P1} = 1.20\text{ kJ/kg}$, $h_5 = 193.01\text{ kJ/kg}$, $m = (798.50 - 193.01)/(2,840.0 - 193.01) = 0.2287$
>
> **Answer:** $m = 0.2287$ kg/kg

> [!question]- Part 2. Find the turbine work $W_T$ and total pump work $W_P$ (in kJ/kg of throttle steam).
> **Hint**
>
> $W_T = (h_1 - h_2) + (1 - m)(h_2 - h_3)$ and $W_P = (1 - m)W_{P1} + W_{P2}$
>
> **Work**
>
> $W_T = (3,480.0 - 2,840.0) + (1 - 0.2287)(2,840.0 - 2,070.0) = 1,233.9\text{ kJ/kg}$, $W_{P2} = 11.16\text{ kJ/kg}$, $W_P = 12.09\text{ kJ/kg}$
>
> **Answer:** $W_T = 1,233.9$ kJ/kg; $W_P = 12.09$ kJ/kg

> [!question]- Part 3. Find the boiler heat added $Q_A$ (kJ/kg), cycle thermal efficiency $e_t$ (%), and work ratio $WR$.
> **Hint**
>
> $h_7 = h_6 + W_{P2}$, $Q_A = h_1 - h_7$, $W_{\text{net}} = W_T - W_P$, $e_t = W_{\text{net}}/Q_A$, $WR = W_{\text{net}}/W_T$
>
> **Work**
>
> $h_7 = 809.66\text{ kJ/kg}$, $Q_A = 2,670.3\text{ kJ/kg}$, $W_{\text{net}} = 1,221.8\text{ kJ/kg}$, $e_t = 45.75\%$, $WR = 0.9902$
>
> **Answer:** $Q_A = 2,670.3$ kJ/kg; $e_t = 45.75$ %; $WR = 0.9902$

### VPC1P5

In an ideal reheat-regenerative cycle with one open feedwater heater after the reheater, steam enters the HP turbine at $P_1 = 7.0\text{ MPa}$ with $h_1 = 3,110.0\text{ kJ/kg}$, expands to $h_2 = 2,820.0\text{ kJ/kg}$, and is reheated to $h_3 = 3,100.0\text{ kJ/kg}$. After expanding in the LP turbine to $P_4 = 270.26\text{ kPa}$ ($h_4 = 2,730.0\text{ kJ/kg}$), fraction $m_1$ is extracted to the open heater; the rest expands to $P_6 = 16\text{ kPa}$ ($h_5 = 2,400.0\text{ kJ/kg}$). Saturated liquid at $16\text{ kPa}$: $h_6 = 231.03\text{ kJ/kg}$, $v_6 = 0.0010146\text{ m}^3/\text{kg}$; at $270.26\text{ kPa}$: $h_8 = 546.39\text{ kJ/kg}$, $v_8 = 0.001070\text{ m}^3/\text{kg}$.

> [!question]- Part 1. Find the extraction mass fraction $m_1$ (kg per kg of throttle steam).
> **Hint**
>
> $h_7 = h_6 + v_6(P_4 - P_6)$ and $m_1 = (h_8 - h_7)/(h_4 - h_7)$
>
> **Work**
>
> $W_{P1} = 0.26\text{ kJ/kg}$, $h_7 = 231.29\text{ kJ/kg}$, $m_1 = (546.39 - 231.29)/(2,730.0 - 231.29) = 0.1261$
>
> **Answer:** $m_1 = 0.1261$ kg/kg

> [!question]- Part 2. Find the net cycle work $W_{\text{net}}$ and total heat added $Q_{\text{total}}$ (in kJ/kg).
> **Hint**
>
> Full flow passes through the reheater: $W_T = (h_1 - h_2) + (h_3 - h_4) + (1 - m_1)(h_4 - h_5)$ and $Q_{\text{total}} = (h_1 - h_9) + (h_3 - h_2)$
>
> **Work**
>
> $W_T = 948.4\text{ kJ/kg}$, $W_P = 7.43\text{ kJ/kg}$, $W_{\text{net}} = 941.0\text{ kJ/kg}$, $Q_{\text{total}} = 2,836.4\text{ kJ/kg}$
>
> **Answer:** $W_{net} = 941.0$ kJ/kg; $Q_{total} = 2,836.4$ kJ/kg

> [!question]- Part 3. Find the cycle thermal efficiency $e_c$ (%) and ideal steam rate $SR$ (kg/kWh).
> **Hint**
>
> $e_c = W_{\text{net}}/Q_{\text{total}}$ and $SR = 3600/W_{\text{net}}$
>
> **Work**
>
> $e_c = 100(941.0/2,836.4) = 33.17\%$, $SR = 3600/941.0 = 3.826\text{ kg/kWh}$
>
> **Answer:** $e_c = 33.17$ %; $SR = 3.826$ kg/kWh

### VPC1P6

A regenerative Rankine cycle uses two closed feedwater heaters with drains cascaded backward through steam traps to the condenser. Per kg of throttle steam: turbine states are $h_1 = 3,510.0$, $h_2 = 3,070.0$ (HP bleed, $y_1$), $h_3 = 2,740.0$ (LP bleed, $y_2$), and $h_4 = 2,240.0\text{ kJ/kg}$ (exhaust). Condenser exit is $h_5 = 191.81\text{ kJ/kg}$, single main feed pump work is $W_P = 10.09\text{ kJ/kg}$ ($h_6 = 201.90\text{ kJ/kg}$). Feedwater leaves the LP heater at $h_7 = 600.0\text{ kJ/kg}$ and the HP heater at $h_8 = 950.0\text{ kJ/kg}$; shell drains leave as saturated liquid at $h_9 = 588.0\text{ kJ/kg}$ (LP) and $h_{11} = 938.0\text{ kJ/kg}$ (HP, throttled at $h_{12} = h_{11}$).

> [!question]- Part 1. Find the HP extraction fraction $y_1$ and LP extraction fraction $y_2$ (in kg/kg).
> **Hint**
>
> $y_1 = (h_8 - h_7)/(h_2 - h_{11})$ and $y_2 = [(h_7 - h_6) - y_1(h_{11} - h_9)]/(h_3 - h_9)$
>
> **Work**
>
> $y_1 = (950.0 - 600.0)/(3,070.0 - 938.0) = 0.1642$, $y_2 = [(600.0 - 201.90) - 0.1642(938.0 - 588.0)]/(2,740.0 - 588.0) = 0.1583$
>
> **Answer:** $y_1 = 0.1642$ kg/kg; $y_2 = 0.1583$ kg/kg

> [!question]- Part 2. Find the turbine work $W_T$ and net cycle work $W_{\text{net}}$ (in kJ/kg).
> **Hint**
>
> $W_T = (h_1 - h_2) + (1 - y_1)(h_2 - h_3) + (1 - y_1 - y_2)(h_3 - h_4)$ and $W_{\text{net}} = W_T - W_P$
>
> **Work**
>
> $W_T = 1,054.6\text{ kJ/kg}$, $W_{\text{net}} = 1,054.6 - 10.09 = 1,044.5\text{ kJ/kg}$
>
> **Answer:** $W_T = 1,054.6$ kJ/kg; $W_{net} = 1,044.5$ kJ/kg

> [!question]- Part 3. Find the cycle thermal efficiency $e_{th}$ (%).
> **Hint**
>
> $Q_A = h_1 - h_8$ and $e_{th} = W_{\text{net}}/Q_A$
>
> **Work**
>
> $Q_A = 3,510.0 - 950.0 = 2,560.0\text{ kJ/kg}$, $e_{th} = 100(1,044.5/2,560.0) = 40.80\%$
>
> **Answer:** $e_{th} = 40.80$ %

### VPC1P7

A combined gas-vapor power plant has a gas turbine delivering $\dot{W}_G = 32\text{ MW}$ net at thermal efficiency $\eta_G = 0.32$. Its exhaust gas ($\dot{m}_g = 120\text{ kg/s}$, $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$) enters the HRSG at 520 °C and leaves the stack at 165 °C. The HRSG generates steam at $8\text{ MPa}$, $450\ ^\circ\text{C}$ ($h_1 = 3273.2\text{ kJ/kg}$, $s_1 = 6.5577\text{ kJ/(kg}\cdot\text{K)}$) for an ideal Rankine bottoming cycle exhausting to $10\text{ kPa}$ ($h_f = 191.81\text{ kJ/kg}$, $h_{fg} = 2392.07\text{ kJ/kg}$, $s_f = 0.6492\text{ kJ/(kg}\cdot\text{K)}$, $s_{fg} = 7.4997\text{ kJ/(kg}\cdot\text{K)}$, $v_f = 0.001010\text{ m}^3/\text{kg}$).

> [!question]- Part 1. Find the steam mass flow rate $\dot{m}_s$ (kg/s) generated in the HRSG.
> **Hint**
>
> $h_{\text{feed}} = h_f + v_f(P_s - P_{\text{cond}})$ and $\dot{m}_s = \dot{m}_g c_p (T_{g,\text{in}} - T_{\text{stack}})/(h_1 - h_{\text{feed}})$
>
> **Work**
>
> $W_P = 8.07\text{ kJ/kg}$, $h_{\text{feed}} = 199.88\text{ kJ/kg}$, $\dot{Q}_{\text{HRSG}} = 42,813\text{ kW}$, $\dot{m}_s = 42,813/(3273.2 - 199.88) = 13.93\text{ kg/s}$
>
> **Answer:** $\dot{m}_s = 13.93$ kg/s

> [!question]- Part 2. Find the steam-turbine net power $\dot{W}_S$ (MW).
> **Hint**
>
> Find $x_2$, $h_2$, and $w_{\text{net},s} = (h_1 - h_2) - W_P$, then $\dot{W}_S = \dot{m}_s w_{\text{net},s}/1000$
>
> **Work**
>
> $x_2 = 0.7878$, $h_2 = 2,076.4\text{ kJ/kg}$, $w_{\text{net},s} = 1,188.8\text{ kJ/kg}$, $\dot{W}_S = (13.93)(1,188.8)/1000 = 16.56\text{ MW}$
>
> **Answer:** $\dot{W}_S = 16.56$ MW

> [!question]- Part 3. Find the overall combined-cycle thermal efficiency $\eta_{CC}$ (%).
> **Hint**
>
> $\dot{Q}_{\text{in},G} = \dot{W}_G / \eta_G$ and $\eta_{CC} = (\dot{W}_G + \dot{W}_S)/\dot{Q}_{\text{in},G}$
>
> **Work**
>
> $\dot{Q}_{\text{in},G} = 32/0.32 = 100.00\text{ MW}$, $\eta_{CC} = 100(32 + 16.56)/100.00 = 48.56\%$
>
> **Answer:** $\eta_{CC} = 48.56$ %


## Terms

> [!question]- VPC1T1. Two independent properties rule
> A pure substance in a single phase has two degrees of freedom, so fixing any two independent intensive properties determines all others. Inside the vapor dome, $P$ and $T$ are not independent, so the second property must be $x$, $v$, $u$, $h$, or $s$.

> [!question]- VPC1T2. Ideal Rankine cycle
> The standard ideal vapor power cycle of four steady-flow processes: isentropic turbine expansion (1 to 2), constant-pressure condensation to saturated liquid (2 to 3), isentropic liquid pumping (3 to 4), and constant-pressure boiler heat addition (4 to 1).

> [!question]- VPC1T3. Back work ratio ($BWR$) and work ratio ($WR$)
> $BWR = W_P/W_T$ is the fraction of turbine work consumed by the feed pump (typically $1\%$ to $2\%$ in Rankine cycles). $WR = W_{\text{net}}/W_T = 1 - BWR$ is the fraction delivered as net output.

> [!question]- VPC1T4. Steam rate ($SR$) and heat rate ($HR$)
> Steam rate is the mass of steam required per kWh of net work ($3600/W_{\text{net}}$ kg/kWh). Heat rate is the heat input required per kWh of net output ($3600/e_{th}$ kJ/kWh); lower is better for both.

> [!question]- VPC1T5. Rankine engine efficiency ($e_e$) vs. prime-mover engine efficiency
> In ideal-cycle problems, Rankine engine efficiency is $W_T/(h_1 - h_{f2})$, charging the turbine alone with pump work omitted. In prime-mover testing, engine efficiency instead means actual work divided by isentropic work.

> [!question]- VPC1T6. Supercritical Rankine cycle
> A Rankine cycle operating above water's critical pressure ($22.06\text{ MPa}$). There is no boiling plateau or steam drum, so the boiler is a once-through unit with a higher average heat-addition temperature.

> [!question]- VPC1T7. Reheat cycle
> A vapor cycle in which steam is withdrawn after partial HP turbine expansion, re-superheated at constant pressure in a reheater, and returned to an LP turbine to keep exhaust moisture below $10\%$ to $12\%$.

> [!question]- VPC1T8. Regenerative cycle
> A vapor cycle that extracts (bleeds) steam from intermediate turbine stages to preheat feedwater before it enters the boiler, raising the average heat-addition temperature and thermal efficiency.

> [!question]- VPC1T9. Open feedwater heater (OFWH) and deaerator
> A direct-contact mixing chamber where bled steam and subcooled feedwater mix at one pressure and ideally leave as saturated liquid. In real plants, the deaerator is an OFWH that also strips dissolved oxygen and $\text{CO}_2$.

> [!question]- VPC1T10. Closed feedwater heater (CFWH), steam trap, and terminal temperature difference (TTD)
> A shell-and-tube exchanger keeping bled steam and high-pressure feedwater separate. Drains are either pumped forward or throttled backward through an isenthalpic steam trap ($h_{\text{in}} = h_{\text{out}}$); real CFWHs leave feedwater at $T_{\text{sat,shell}} - \text{TTD}$.

> [!question]- VPC1T11. Binary vapor cycle, cogeneration, and combined gas-vapor cycle
> A binary vapor cycle couples two Rankine fluids (such as mercury over steam) for high-temperature heat addition at moderate pressure; cogeneration produces power and process heat from one fuel source; a combined cycle uses Brayton exhaust in an HRSG to drive a Rankine bottoming cycle.


## Theory check

> [!question]- VPC1C1. State the three practical reasons the Carnot vapor cycle is not used in steam power plants.
> (1) Wet two-phase compression is impractical and causes pump damage; (2) saturated-vapor turbine inlet leads to excessive exhaust moisture that erodes blades; (3) water's critical temperature ($374\ ^\circ\text{C}$) caps isothermal boiling far below metallurgical limits.

> [!question]- VPC1C2. Why is the Rankine back work ratio about $1\%$ while a gas turbine's is $40\%$ to $60\%$?
> Because reversible steady-flow work is $\int v\,dP$, and liquid water has a specific volume roughly a thousandth that of steam or gas. Condensing to liquid before pumping makes pressurization very cheap.

> [!question]- VPC1C3. How do lowering condenser pressure, raising boiler pressure, and raising superheat temperature affect thermal efficiency and exhaust quality?
> All three raise thermal efficiency, but lowering condenser pressure and raising boiler pressure both make the exhaust wetter. Superheating is the only lever that both raises efficiency and dries the exhaust (limited to about $600$ to $620\ ^\circ\text{C}$ by metallurgy).

> [!question]- VPC1C4. What are the primary and secondary purposes of reheat, and when can reheat actually lower thermal efficiency?
> Primary: dry the turbine exhaust (keep moisture under $10\%$ to $12\%$ to prevent blade erosion). Secondary: raise net work and usually efficiency. If the reheat pressure is chosen too low, reheat adds heat at a lower average temperature and can reduce efficiency.

> [!question]- VPC1C5. Regeneration lowers net work per kilogram of boiler steam, yet it raises thermal efficiency. Why is there no contradiction?
> Bled steam does less turbine work, but the boiler no longer has to supply the low-temperature feedwater heating, so heat input $Q_A$ drops proportionally more than $W_{\text{net}}$, raising $W_{\text{net}}/Q_A$.

> [!question]- VPC1C6. Why do $n$ open feedwater heaters always require $n + 1$ pumps?
> An open heater mixes streams directly, so both streams and its saturated-liquid exit sit at one intermediate bleed pressure. A separate pump is needed after the condenser and after every open heater to reach the next higher pressure.

> [!question]- VPC1C7. In a reheat-regenerative cycle, what mass-fraction coefficient multiplies the reheater heat term when extraction $m$ is taken before vs. after the reheater?
> Before (or at) the reheater: $(1 - m)$, because the bled steam never enters the reheater (Cases 1, 2, and 4). After the reheater: $1$, because the full flow passes through the reheater before any steam is bled (Case 3).

> [!question]- VPC1C8. Between cascading closed-heater drains backward and pumping them forward, which gives higher thermal efficiency and why do plants still cascade most heaters?
> Pumping forward is better thermodynamically because it avoids throttling losses and keeps drain enthalpy out of the condenser. Plants still cascade most drains backward because small drip pumps handling near-saturated liquid are prone to cavitation and maintenance issues.

> [!question]- VPC1C9. What does a computed turbine-exit quality $x > 1$ mean, and how does real turbine irreversibility affect exhaust quality?
> $x > 1$ means $s > s_g$, so the exhaust is superheated and must be interpolated on $s$ in the superheated table. Turbine irreversibility raises exit enthalpy, leaving a real turbine exhaust drier than an ideal expansion (though with less work).
