---
type: drill-set
generated: drill_to_md
drill: thermo2-cogeneration-binary-vapor-stirling
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 2
semester: 2nd Year - 2nd Semester
topic: "Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles"
companion: "[[Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles - Reviewer]]"
tags:
  - drill
---
# Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles - Reviewer]].

## Formulas from memory

> [!question]- CB1F1. Cogeneration utilization factor $\varepsilon_u$ (general form and adiabatic form)
> $$\varepsilon_u = \frac{\dot{W}_{\text{net}} + \dot{Q}_p}{\dot{Q}_{\text{in}}} = 1 - \frac{\dot{Q}_{\text{out}}}{\dot{Q}_{\text{in}}}\text{ (adiabatic)}$$ Dimensionless (often expressed in %).

> [!question]- CB1F2. Power-to-heat ratio ($\text{PHR}$) and heat-to-power ratio ($\text{HPR}$) in cogeneration
> $$\text{PHR} = \frac{\dot{W}_{\text{net}}}{\dot{Q}_p}, \qquad \text{HPR} = \frac{\dot{Q}_p}{\dot{W}_{\text{net}}}$$ Both are dimensionless.

> [!question]- CB1F3. Extraction-condensing turbine power $\dot{W}_T$ and process heat $\dot{Q}_p$ with an expansion bypass valve
> $$\dot{W}_T = \dot{m}_4(h_4 - h_5) + \dot{m}_6(h_5 - h_6), \qquad \dot{Q}_p = \dot{m}_3 h_3 + \dot{m}_5 h_5 - \dot{m}_7 h_7$$ with $h_3 = h_1$ (throttling) and $\dot{m}_7 = \dot{m}_3 + \dot{m}_5$, in kW.

> [!question]- CB1F4. Binary vapor cycle mass ratio $m = \dot{m}_{\text{top}}/\dot{m}_{\text{bot}}$ for Case A (latent heat only) and Case B (full bottoming heat)
> $$m_{\text{Case A}} = \frac{h_{fg,\text{bot}}}{h_b - h_c}, \qquad m_{\text{Case B}} = \frac{h_1 - h_4}{h_b - h_c}$$ Units: $\text{kg}_{\text{top}}/\text{kg}_{\text{bot}}$.

> [!question]- CB1F5. Binary vapor cycle thermal efficiency $\eta_{\text{bin}}$ (general form and Case B series identity)
> $$\eta_{\text{bin}} = \frac{w_{\text{net}}}{q_{\text{in}}}, \qquad \eta_{\text{bin,Case B}} = \eta_1 + \eta_2 - \eta_1\eta_2$$ The series identity applies only when the topping condenser supplies 100% of the bottoming heat.

> [!question]- CB1F6. Net specific work $w_{\text{net}}$ and ideal thermal efficiency of Stirling and Ericsson cycles
> $$w_{\text{net,Stirling}} = R(T_H - T_L)\ln r_v, \qquad w_{\text{net,Ericsson}} = R(T_H - T_L)\ln r_p, \qquad \eta_{\text{ideal}} = 1 - \frac{T_L}{T_H}$$ with $T_H, T_L$ in K and $w_{\text{net}}$ in kJ/kg.

> [!question]- CB1F7. Stirling cycle thermal efficiency with imperfect regenerator effectiveness $\varepsilon_R < 1$
> $$\eta_{\text{Stirling},\varepsilon} = \frac{R(T_H - T_L)\ln r_v}{R T_H \ln r_v + (1 - \varepsilon_R)c_v(T_H - T_L)}$$ Uses constant-volume specific heat $c_v$.

> [!question]- CB1F8. Ericsson cycle thermal efficiency with imperfect regenerator effectiveness $\varepsilon_R < 1$
> $$\eta_{\text{Ericsson},\varepsilon} = \frac{R(T_H - T_L)\ln r_p}{R T_H \ln r_p + (1 - \varepsilon_R)c_p(T_H - T_L)}$$ Uses constant-pressure specific heat $c_p$.

> [!question]- CB1F9. Turbojet diffuser exit temperature $T_{2a}$ and actual pressure $P_{2a}$ (with $V_2 \approx 0$ and diffuser efficiency $\eta_D$)
> $$T_{2a} = T_1 + \frac{V_1^2}{2 c_p}, \qquad P_{2a} = P_1\left(1 + \eta_D\frac{T_{2a} - T_1}{T_1}\right)^{k/(k-1)}$$ Use $c_p$ in $\text{J/(kg}\cdot\text{K)}$ ($1005\text{ J/(kg}\cdot\text{K)}$ for air).

> [!question]- CB1F10. Turbojet shaft-coupling relation ($w_T = w_C$) and actual turbine exit pressure $P_{5a}$
> $$T_{5a} = T_4 - (T_{3a} - T_{2a}), \qquad T_{5s} = T_4 - \frac{T_4 - T_{5a}}{\eta_T}, \qquad P_{5a} = P_4\left(\frac{T_{5s}}{T_4}\right)^{k/(k-1)}$$

> [!question]- CB1F11. Turbojet nozzle exit velocity $V_6$ with nozzle efficiency $\eta_N$
> $$T_{6s} = T_{5a}\left(\frac{P_1}{P_5}\right)^{(k-1)/k}, \qquad V_6 = \sqrt{2\,\eta_N\,c_p(T_{5a} - T_{6s})}$$ Use $c_p = 1005\text{ J/(kg}\cdot\text{K)}$ so $V_6$ is in m/s.

> [!question]- CB1F12. Turbojet thrust $F$, propulsive power $\dot{W}_P$, Froude efficiency $\eta_{\text{prop}}$, and overall propulsive efficiency $\eta_P$
> $$F = \dot{m}_a(V_6 - V_1), \quad \dot{W}_P = F V_1, \quad \eta_{\text{prop}} = \frac{2V_1}{V_6 + V_1}, \quad \eta_P = \frac{\dot{W}_P}{\dot{Q}_{\text{in}}} = \eta_{\text{th,jet}}\cdot\eta_{\text{prop}}$$


## Problems with fresh numbers

### CB1P1

Steam enters the main header of an ideal extraction-condensing cogeneration plant at $7\text{ MPa}$ and $500\,^\circ\text{C}$ ($h_1 = 3411.25\text{ kJ/kg}$) at $\dot{m}_1 = 21\text{ kg/s}$. Exactly 10% is throttled through an expansion valve to $500\text{ kPa}$ ($h_3 = h_1$), 60% expands through the turbine to $500\text{ kPa}$ ($h_5 = 2739.24\text{ kJ/kg}$) for the process heater, and the remaining 30% expands to the condenser at $5\text{ kPa}$ ($h_6 = 2072.90\text{ kJ/kg}$). Process condensate leaves as saturated liquid at $500\text{ kPa}$ ($h_7 = 640.19\text{ kJ/kg}$), mixes with pumped condenser condensate ($h_8 = 137.77\text{ kJ/kg}$, $v_8 = 0.001005\text{ m}^3/\text{kg}$), and is pumped to $7\text{ MPa}$ ($v_{10} = 0.001068\text{ m}^3/\text{kg}$).

> [!question]- Part 1. Find the net power output $\dot{W}_{\text{net}}$ (in MW) and process heat supplied $\dot{Q}_p$ (in MW).
> **Hint**
>
> $\dot{W}_T = \dot{m}_4(h_1 - h_5) + \dot{m}_6(h_5 - h_6)$, $\dot{W}_P = \dot{m}_6 w_{P,1} + \dot{m}_1 w_{P,2}$, and $\dot{Q}_p = \dot{m}_3 h_1 + \dot{m}_5 h_5 - \dot{m}_7 h_7$.
>
> **Work**
>
> $\dot{m}_3 = 2.10$, $\dot{m}_5 = 12.60$, $\dot{m}_6 = 6.30$, $\dot{m}_4 = 18.90$, $\dot{m}_7 = 14.70\text{ kg/s}$. $\dot{W}_T = 16,898.9\text{ kW}$, $\dot{W}_P = 148.9\text{ kW}$, so $\dot{W}_{\text{net}} = 16.75\text{ MW}$ and $\dot{Q}_p = 32.27\text{ MW}$.
>
> **Answer:** $W_net = 16.75$ MW; $Q_p = 32.27$ MW

> [!question]- Part 2. Find the utilization factor $\varepsilon_u$ (in %) and power-to-heat ratio $\text{PHR}$.
> **Hint**
>
> Find $h_{10}$ from the mixing chamber, $h_{11} = h_{10} + w_{P,2}$, $\dot{Q}_{\text{in}} = \dot{m}_1(h_1 - h_{11})$, then $\varepsilon_u = (\dot{W}_{\text{net}} + \dot{Q}_p)/\dot{Q}_{\text{in}}$.
>
> **Work**
>
> $h_{10} = 489.61\text{ kJ/kg}$, $h_{11} = 496.56\text{ kJ/kg}$, $\dot{Q}_{\text{in}} = 61.21\text{ MW}$. $\varepsilon_u = (16.75 + 32.27)/61.21 = 80.08\%$, $\text{PHR} = 16.75/32.27 = 0.519$.
>
> **Answer:** $eps_u = 80.08$ %; $PHR = 0.5191$

### CB1P2

A back-pressure cogeneration plant supplies $\dot{m} = 17\text{ kg/s}$ of steam at $4\text{ MPa}$ and $400\,^\circ\text{C}$ ($h_1 = 3214.37\text{ kJ/kg}$) to a turbine with $\eta_T = 80\%$ that exhausts to a process heater at $0.4\text{ MPa}$ ($h_{2s} = 2686.28\text{ kJ/kg}$). Condensate leaves the process heater as saturated liquid at $0.4\text{ MPa}$ ($h_3 = 604.72\text{ kJ/kg}$, $v_3 = 0.001084\text{ m}^3/\text{kg}$) and is pumped back to $4\text{ MPa}$ with $\eta_P = 85\%$. Distribution piping loses 12% of the process heat.

> [!question]- Part 1. Find the actual net power $\dot{W}_{\text{net},a}$ (in MW) and process heat available at the heater $\dot{Q}_{p,a}$ (in MW).
> **Hint**
>
> Compute $h_{2a} = h_1 - \eta_T(h_1 - h_{2s})$ and $w_{P,a} = v_3(P_1 - P_3)/\eta_P$.
>
> **Work**
>
> $h_{2a} = 2,791.90\text{ kJ/kg}$, $w_{P,a} = 4.591\text{ kJ/kg}$. $\dot{W}_{\text{net},a} = 7.10\text{ MW}$ and $\dot{Q}_{p,a} = 37.18\text{ MW}$.
>
> **Answer:** $W_net,a = 7.104$ MW; $Q_p,a = 37.18$ MW

> [!question]- Part 2. Find the thermal efficiency $\eta_{\text{th},a}$ (in %) and the actual utilization factor $\varepsilon_{u,\text{loss}}$ with piping loss (in %).
> **Hint**
>
> $\dot{Q}_{\text{in},a} = \dot{m}(h_1 - h_{4a})$, $\eta_{\text{th},a} = \dot{W}_{\text{net},a}/\dot{Q}_{\text{in},a}$, and $\dot{Q}_{p,\text{del}} = (1 - \text{loss})\dot{Q}_{p,a}$.
>
> **Work**
>
> $h_{4a} = 609.31\text{ kJ/kg}$, $\dot{Q}_{\text{in},a} = 44.29\text{ MW}$, $\eta_{\text{th},a} = 16.04\%$, $\dot{Q}_{p,\text{del}} = 32.72\text{ MW}$, $\varepsilon_{u,\text{loss}} = 89.92\%$.
>
> **Answer:** $eta_th,a = 16.04$ %; $eps_u,loss = 89.92$ %

### CB1P3

In a mercury-steam binary vapor plant (Case A: furnace-fired economizer and superheater), mercury enters its turbine at $h_a = 371.0\text{ kJ/kg}$ ($h_{bs} = 274.59\text{ kJ/kg}$, $\eta_{T,\text{Hg}} = 84\%$) and condenses to saturated liquid at $h_c = 38.35\text{ kJ/kg}$ ($w_{P,\text{Hg}} = 0.0755\text{ kJ/kg}$). The mercury condenser supplies only the latent heat of water at $4.0\text{ MPa}$ ($h_{f,4} = 1087.43\text{ kJ/kg}$, $h_{g,4} = 2800.90\text{ kJ/kg}$). Steam enters its turbine at $h_1 = 3330.99\text{ kJ/kg}$ ($h_{2s} = 2197.77\text{ kJ/kg}$, $\eta_{T,\text{st}} = 84\%$) and leaves the condenser at $h_3 = 191.81\text{ kJ/kg}$ ($w_{P,\text{st}} = 4.03\text{ kJ/kg}$).

> [!question]- Part 1. Find the mass of mercury circulated per kg of steam, $m$ (in kg Hg/kg steam).
> **Hint**
>
> Find actual mercury exit enthalpy $h_b = h_a - \eta_{T,\text{Hg}}(h_a - h_{bs})$, then $m = h_{fg,\text{steam}}/(h_b - h_c)$.
>
> **Work**
>
> $h_b = 290.02\text{ kJ/kg}$, $h_{fg,\text{steam}} = 1,713.47\text{ kJ/kg}$, so $m = 1,713.47/(290.02 - 38.35) = 6.809\text{ kg Hg/kg steam}$.
>
> **Answer:** $m = 6.809$ kg Hg/kg steam

> [!question]- Part 2. Find the net work per kg of steam $w_{\text{net}}$ (in kJ/kg) and binary thermal efficiency $\eta_{\text{bin}}$ (in %).
> **Hint**
>
> Sum $q_{\text{in}} = m(h_a - h_d) + (h_{f,4} - h_4) + (h_1 - h_{g,4})$ and $w_{\text{net}} = m(h_a - h_b) + (h_1 - h_2) - (m w_{P,\text{Hg}} + w_{P,\text{st}})$.
>
> **Work**
>
> $q_{\text{in}} = 2,264.3 + 891.6 + 530.1 = 3,686.0\text{ kJ/kg}$, $w_{\text{net}} = 551.4 + 951.9 - 4.54 = 1,498.7\text{ kJ/kg}$, $\eta_{\text{bin}} = 40.66\%$.
>
> **Answer:** $w_net = 1,498.7$ kJ/kg; $eta_bin = 40.66$ %

### CB1P4

A Stirling cycle uses air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $c_v = 0.718\text{ kJ/(kg}\cdot\text{K)}$) operating between $T_L = 300\text{ K}$ and $T_H = 900\text{ K}$ with compression ratio $r_v = 4$. At the start of isothermal compression, $P_1 = 90\text{ kPa}$. The regenerator has effectiveness $\varepsilon_R = 80\%$.

> [!question]- Part 1. Find the peak cycle pressure $P_3$ (in kPa) and the mean effective pressure $\text{MEP}$ (in kPa).
> **Hint**
>
> $P_3 = P_1 r_v (T_H/T_L)$, $w_{\text{net}} = R(T_H - T_L)\ln r_v$, and $\text{MEP} = w_{\text{net}}/(v_1 - v_2)$.
>
> **Work**
>
> $v_1 = 0.9567\text{ m}^3/\text{kg}$, $v_2 = 0.2392\text{ m}^3/\text{kg}$, $P_3 = 1,080.0\text{ kPa}$, $w_{\text{net}} = 238.72\text{ kJ/kg}$, $\text{MEP} = 332.7\text{ kPa}$.
>
> **Answer:** $P_3 = 1,080.0$ kPa; $MEP = 332.7$ kPa

> [!question]- Part 2. Find the ideal thermal efficiency ($\varepsilon_R = 100\%$) and the actual thermal efficiency at $\varepsilon_R = 80\%$ (both in %).
> **Hint**
>
> $\eta_{\text{ideal}} = 1 - T_L/T_H$; for $\varepsilon_R < 1$, add $(1 - \varepsilon_R)c_v(T_H - T_L)$ to $R T_H \ln r_v$.
>
> **Work**
>
> $\eta_{\text{ideal}} = 66.67\%$. $q_{\text{in},\varepsilon} = 358.08 + (1 - 0.80)(430.80) = 444.24\text{ kJ/kg}$, so $\eta_{\varepsilon} = 53.74\%$.
>
> **Answer:** $eta_ideal = 66.67$ %; $eta_actual = 53.74$ %

### CB1P5

An Ericsson cycle operates between $T_L = 330\text{ K}$ and $T_H = 1300\text{ K}$ with pressure ratio $r_p = 5$ and regenerator effectiveness $\varepsilon_R = 85\%$. Compare helium ($R = 2.0769\text{ kJ/(kg}\cdot\text{K)}$, $c_p = 5.1926\text{ kJ/(kg}\cdot\text{K)}$) against air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$).

> [!question]- Part 1. Find the net specific work for helium $w_{\text{net,He}}$ and for air $w_{\text{net,air}}$ (both in kJ/kg).
> **Hint**
>
> Use $w_{\text{net}} = R(T_H - T_L)\ln r_p$ for each gas.
>
> **Work**
>
> $w_{\text{net,He}} = (2.0769)(1300 - 330)\ln(5) = 3,242.4\text{ kJ/kg}$; $w_{\text{net,air}} = (0.287)(1300 - 330)\ln(5) = 448.1\text{ kJ/kg}$.
>
> **Answer:** $w_net,He = 3,242.4$ kJ/kg; $w_net,air = 448.1$ kJ/kg

> [!question]- Part 2. Find the thermal efficiency at $\varepsilon_R = 85\%$ for helium $\eta_{\text{He}}$ and for air $\eta_{\text{air}}$ (both in %).
> **Hint**
>
> $q_{\text{in},\varepsilon} = R T_H \ln r_p + (1 - \varepsilon_R)c_p(T_H - T_L)$, then $\eta = w_{\text{net}}/q_{\text{in},\varepsilon}$.
>
> **Work**
>
> $q_{\text{in,He}} = 5,101.0\text{ kJ/kg} \Rightarrow \eta_{\text{He}} = 63.56\%$; $q_{\text{in,air}} = 746.7\text{ kJ/kg} \Rightarrow \eta_{\text{air}} = 60.00\%$.
>
> **Answer:** $eta_He = 63.56$ %; $eta_air = 60.00$ %

### CB1P6

An ideal cold-air-standard turbojet ($c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.4$) cruises at $V_1 = 250\text{ m/s}$ where ambient air is at $P_1 = 40\text{ kPa}$ and $T_1 = 243\text{ K}$. The compressor pressure ratio is $r_p = 10$, turbine inlet temperature is $T_4 = 1325\text{ K}$, and air mass flow rate is $\dot{m}_a = 65\text{ kg/s}$.

> [!question]- Part 1. Find the nozzle exit velocity $V_6$ (in m/s) and the thrust $F$ (in kN).
> **Hint**
>
> Find $T_2, P_2$, then $T_3, P_3$, apply $T_5 = T_4 - (T_3 - T_2)$ to get $P_5$, expand isentropically to $P_1$ for $T_6$, and use $V_6 = \sqrt{2000\,c_p(T_5 - T_6)}$.
>
> **Work**
>
> $T_2 = 274.09\text{ K}$, $T_3 = 529.19\text{ K}$, $T_5 = 1,069.90\text{ K}$, $P_5 = 288.43\text{ kPa}$, $T_6 = 608.43\text{ K}$, $V_6 = 963.1\text{ m/s}$, $F = 65(963.1 - 250)/1000 = 46.35\text{ kN}$.
>
> **Answer:** $V_6 = 963.1$ m/s; $F = 46.35$ kN

> [!question]- Part 2. Find the Froude propulsive efficiency $\eta_{\text{prop}}$ (in %) and overall propulsive efficiency $\eta_P$ (in %).
> **Hint**
>
> $\eta_{\text{prop}} = 2V_1/(V_6 + V_1)$ and $\eta_P = \dot{W}_P/\dot{Q}_{\text{in}}$ where $\dot{W}_P = F V_1$.
>
> **Work**
>
> $\dot{W}_P = 11.59\text{ MW}$, $\dot{Q}_{\text{in}} = 51.99\text{ MW}$, $\eta_{\text{prop}} = 41.22\%$, $\eta_P = 22.29\%$.
>
> **Answer:** $eta_prop = 41.22$ %; $eta_P = 22.29$ %

### CB1P7

An actual turbojet ($c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.4$, $\text{LHV} = 43\,000\text{ kJ/kg}$) flies at $V_1 = 240\text{ m/s}$ ($P_1 = 32\text{ kPa}$, $T_1 = 233\text{ K}$) with $r_p = 8$, $T_4 = 1380\text{ K}$, and $\dot{m}_a = 50\text{ kg/s}$. Component efficiencies are $\eta_D = 90\%$, $\eta_C = 83\%$, $\eta_T = 90\%$, and $\eta_N = 92\%$. An afterburner can reheat the turbine exhaust at constant pressure $P_{5a}$ to $T_{5\text{ab}} = 1700\text{ K}$.

> [!question]- Part 1. Find the dry thrust $F_{\text{dry}}$ (in kN) and dry $\text{TSFC}_{\text{dry}}$ (in mg/(N·s)).
> **Hint**
>
> Find $T_{2a}, P_{2a}, T_{3a}$, then $T_{5a} = T_4 - (T_{3a} - T_{2a})$, back-calculate $T_{5s}$ for $P_{5a}$, and expand through the nozzle with $\eta_N$.
>
> **Work**
>
> $T_{3a} = 517.46\text{ K}$, $T_{5a} = 1,124.19\text{ K}$, $P_{5a} = 164.91\text{ kPa}$, $V_{6,\text{dry}} = 881.8\text{ m/s}$, $F_{\text{dry}} = 32.09\text{ kN}$, $\text{TSFC}_{\text{dry}} = 31.41\text{ mg/(N}\cdot\text{s)}$.
>
> **Answer:** $F_dry = 32.09$ kN; $TSFC_dry = 31.41$ mg/(N*s)

> [!question]- Part 2. With the afterburner lit to $1700\text{ K}$, find the wet thrust $F_{\text{wet}}$ (in kN) and wet $\text{TSFC}_{\text{wet}}$ (in mg/(N·s)).
> **Hint**
>
> Add $c_p(T_{5\text{ab}} - T_{5a})$ to $q_{\text{in,dry}}$, expand from $(T_{5\text{ab}}, P_{5a})$ to $P_1$ with $\eta_N$, and recompute $F$ and $\text{TSFC}$.
>
> **Work**
>
> $q_{\text{in,wet}} = 1,445.5\text{ kJ/kg}$, $V_{6,\text{wet}} = 1,084.4\text{ m/s}$, $F_{\text{wet}} = 42.22\text{ kN}$, $\text{TSFC}_{\text{wet}} = 39.81\text{ mg/(N}\cdot\text{s)}$.
>
> **Answer:** $F_wet = 42.22$ kN; $TSFC_wet = 39.81$ mg/(N*s)


## Terms

> [!question]- CB1T1. Cogeneration (CHP)
> Combined heat and power: the simultaneous production of electrical/shaft work and useful process heat from a single fuel energy input.

> [!question]- CB1T2. Topping vs. bottoming cogeneration
> Topping cogeneration generates electricity first and sends turbine exhaust heat to an industrial process; bottoming cogeneration heats a high-temperature process first and recovers its waste heat to generate power.

> [!question]- CB1T3. Back-pressure cogeneration plant
> A cogeneration plant with no condenser where all turbine exhaust steam goes directly to the process heater at intermediate pressure $P_p$; it achieves $\varepsilon_u = 100\%$ when adiabatic, but locks power and heat in a fixed ratio.

> [!question]- CB1T4. Extraction-condensing cogeneration plant
> A flexible cogeneration plant combining a pressure-reducing bypass valve, an intermediate turbine extraction port, and a low-pressure condenser so electrical power and process heat can vary independently.

> [!question]- CB1T5. Binary vapor cycle
> Two coupled Rankine cycles using different working fluids (such as a high-temperature mercury topping cycle and a bottoming steam cycle) linked through a condenser-boiler heat exchanger.

> [!question]- CB1T6. Organic Rankine Cycle (ORC)
> A low-temperature binary vapor cycle using an organic working fluid (such as isobutane, isopentane, or R-245fa) with a low boiling point and positive-slope (retrograde) saturated vapor line to recover geothermal or industrial waste heat.

> [!question]- CB1T7. Regenerator (in Stirling and Ericsson cycles)
> An internal heat-storage matrix (wire mesh in Stirling, counter-flow heat exchanger in Ericsson) that absorbs heat during constant-volume or constant-pressure cooling ($4 \to 1$) and returns it during heating ($2 \to 3$).

> [!question]- CB1T8. Froude (aerodynamic) propulsive efficiency $\eta_{\text{prop}}$
> The ratio of propulsive power $\dot{W}_P = F V_1$ to the rate of kinetic energy added to the airstream, $\eta_{\text{prop}} = 2V_1/(V_6 + V_1) = 2/(1 + V_6/V_1)$.

> [!question]- CB1T9. Afterburner (reheat in a turbojet)
> A secondary combustor placed downstream of the turbine and ahead of the nozzle that burns fuel in oxygen-rich exhaust gas to raise $T_5$ to $1700$ to $2000\text{ K}$, boosting thrust by 35 to 50% at the expense of higher TSFC.

> [!question]- CB1T10. Bypass ratio (BPR) in a turbofan
> The ratio of cold fan bypass mass flow to hot core mass flow, $\text{BPR} = \dot{m}_{\text{cold}}/\dot{m}_{\text{hot}}$ (typically 8 to 12 on modern commercial airliners).


## Theory check

> [!question]- CB1C1. In an adiabatic back-pressure cogeneration plant, if turbine efficiency drops from 100% to 80%, what happens to $\dot{W}_{\text{net}}$, $\dot{Q}_p$, $\eta_{\text{th}}$, and $\varepsilon_u$?
> $\dot{W}_{\text{net}}$ and $\eta_{\text{th}}$ both drop by 20%, $\dot{Q}_p$ increases by that exact lost shaft power (higher exhaust enthalpy), and adiabatic $\varepsilon_u$ stays at 100% because no condenser rejects heat.

> [!question]- CB1C2. Why is a high utilization factor $\varepsilon_u$ not sufficient by itself to judge cogeneration performance?
> $\varepsilon_u$ is a First-Law metric that weights high-exergy electrical work and low-exergy process heat equally. Throttling all steam through an expansion valve gives $\varepsilon_u \approx 100\%$ with zero electrical output.

> [!question]- CB1C3. Why can $\eta_{\text{bin}} = \eta_1 + \eta_2 - \eta_1\eta_2$ NOT be used on a mercury-steam plant with a furnace-fired economizer and superheater?
> That series identity assumes 100% of fuel heat enters the topping cycle and all bottoming heat comes from the topping condenser. Direct furnace heating of water bypasses the mercury turbine, so $\eta_{\text{bin}} = w_{\text{net}}/q_{\text{in}}$ must be computed directly.

> [!question]- CB1C4. Why are neither water alone nor mercury alone ideal across the full $30\,^\circ\text{C}$ to $600\,^\circ\text{C}$ range?
> Water has a low critical temperature ($373.95\,^\circ\text{C}$) requiring extreme boiler pressures at high temperature, whereas mercury at $40\,^\circ\text{C}$ has a tiny saturation pressure ($< 0.001\text{ kPa}$) and huge specific volume ($> 100\,000\text{ m}^3/\text{kg}$).

> [!question]- CB1C5. How do the Stirling and Ericsson cycles differ from the Carnot cycle, and why do both still reach Carnot efficiency with ideal regeneration?
> Stirling replaces Carnot's two isentropics with two constant-volume processes and Ericsson replaces them with two constant-pressure processes. With ideal internal regeneration ($\varepsilon_R = 1$), all external heat transfer occurs isothermally at $T_H$ and $T_L$, making the cycle totally reversible.

> [!question]- CB1C6. Why does helium outperform air in real Stirling and Ericsson engines?
> Helium has a much larger gas constant $R$ (giving over 7 times the specific work per kg) and a smaller monatomic ratio $c_p/R = 2.5$ (vs. 3.5 for air), so it suffers a smaller efficiency penalty when $\varepsilon_R < 1$.

> [!question]- CB1C7. In an actual turbojet, why must you find $T_{5a}$ before finding $T_{5s}$ and $P_{5a}$?
> The shaft balance $w_{T,a} = w_{C,a}$ directly fixes the actual turbine drop $T_4 - T_{5a} = T_{3a} - T_{2a}$. Because $P_{5a}$ is unknown beforehand, you must back-calculate $T_{5s} = T_4 - (T_4 - T_{5a})/\eta_T$ first, then apply the isentropic relation for $P_{5a}$.

> [!question]- CB1C8. Why do high-bypass turbofans dominate subsonic commercial cruise ($M_1 \approx 0.75$ to $0.90$) over pure turbojets, and why can a ramjet not take off on its own?
> Turbofans accelerate a large mass flow by a small $\Delta V$, raising Froude efficiency $\eta_{\text{prop}} = 2/(1 + V_e/V_1)$ and cutting fuel burn and noise. A ramjet has no compressor or turbine, so at zero flight speed ram pressure is zero and it produces zero static thrust.
