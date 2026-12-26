---
type: drill-set
generated: drill_to_md
drill: ht-conduction-convection-radiation-and
area: Power and Industrial Plant Engineering (PIPE)
subject: Heat Transfer
semester: 3rd Year - 1st Semester
topic: "Conduction, Convection, Radiation and Heat Exchangers"
companion: "[[Conduction, Convection, Radiation and Heat Exchangers - Reviewer]]"
tags:
  - drill
---
# Conduction, Convection, Radiation and Heat Exchangers - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Conduction, Convection, Radiation and Heat Exchangers - Reviewer]].

## Formulas from memory

> [!question]- HTCCRF1. Fourier's law for steady one-dimensional conduction through a homogeneous plane wall and its thermal resistance $R$
> $$Q = \frac{kA(t_1 - t_2)}{x} = \frac{t_1 - t_2}{R}, \qquad R = \frac{x}{kA}$$ with $Q$ in W, $k$ in $\text{W/(m}\cdot\text{K)}$, $A$ in $\text{m}^2$, $x$ in m, and $t_1 > t_2$.

> [!question]- HTCCRF2. Composite plane wall with inside and outside convective films: overall conductance $U$ and heat transfer rate $Q$
> $$U = \frac{1}{\dfrac{1}{h_i} + \sum\dfrac{x}{k} + \dfrac{1}{h_o}}, \qquad Q = UA(t_i - t_o) = \frac{A(t_i - t_o)}{\dfrac{1}{h_i} + \sum\dfrac{x}{k} + \dfrac{1}{h_o}}$$ with $U$ and $h$ in $\text{W/(m}^2\cdot\text{K)}$.

> [!question]- HTCCRF3. Steady radial conduction through a single cylindrical wall and a composite pipe with inside and outside films
> Single cylinder: $$Q = \frac{2\pi kL(t_1 - t_2)}{\ln(r_2/r_1)}$$ Composite pipe: $$Q = \frac{t_i - t_o}{\dfrac{1}{A_i h_i} + \sum\dfrac{\ln(r_{j+1}/r_j)}{2\pi k_j L} + \dfrac{1}{A_o h_o}}$$ where $A_i = 2\pi r_1 L$ and $A_o = 2\pi r_{\text{outer}} L$.

> [!question]- HTCCRF4. Critical radius of insulation for a cylinder and the inside/outside area-basis identity for pipe overall conductance $U$
> $$r_c = \frac{k_{\text{ins}} }{h_o}, \qquad U_i A_i = U_o A_o$$ with $k_{\text{ins}}$ in $\text{W/(m}\cdot\text{K)}$, $h_o$ in $\text{W/(m}^2\cdot\text{K)}$, and $r_c$ in m.

> [!question]- HTCCRF5. Newton's law of cooling for convection and the stream energy balance for sensible heat and phase change
> $$Q = hA(t_s - t_\infty), \qquad Q = \dot m c_p \Delta t \text{ (sensible)}, \qquad Q = \dot m h_{fg} \text{ (condensing or boiling)}$$

> [!question]- HTCCRF6. Definitions of the four convection dimensionless groups: Reynolds, Prandtl, Nusselt, and Grashof numbers
> $$N_{\text{Re}} = \frac{VD}{\nu} = \frac{\rho VD}{\mu}, \qquad N_{\text{Pr}} = \frac{\mu c_p}{k}, \qquad N_{\text{Nu}} = \frac{hD}{k}, \qquad N_{\text{Gr}} = \frac{D^3\rho^2\beta g\Delta t}{\mu^2}$$

> [!question]- HTCCRF7. Dittus-Boelter correlation for fully turbulent forced convection inside smooth pipes ($N_{\text{Re}} > 10\,000$, $0.6 < N_{\text{Pr}} < 160$)
> $$N_{\text{Nu}} = 0.023\,N_{\text{Re}}^{0.8}\,N_{\text{Pr}}^{n}$$ with $n = 0.4$ when the fluid is heated and $n = 0.3$ when the fluid is cooled.

> [!question]- HTCCRF8. Stefan-Boltzmann net radiation exchange formula and value of $\sigma$ in SI units (and ALCO J/hr form)
> $$Q_r = \varepsilon\sigma A(T_1^4 - T_2^4)$$ with $T$ in K and $\sigma = 5.67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$ (or $20\,408.4 \times 10^{-8}\text{ J/(hr}\cdot\text{m}^2\cdot\text{K}^4)$ in ALCO).

> [!question]- HTCCRF9. Combined parallel convection and radiation heat loss from a surface and the equivalent radiation coefficient $h_r$
> $$Q = h_c A(t_s - t_\infty) + \varepsilon\sigma A(T_s^4 - T_{\text{sur}}^4) = (h_c + h_r)A(t_s - t_\infty)$$ $$h_r = \varepsilon\sigma(T_s^2 + T_{\text{sur}}^2)(T_s + T_{\text{sur}})$$

> [!question]- HTCCRF10. Heat exchanger rate equation, logarithmic mean temperature difference (LMTD), and arithmetic mean temperature difference (AMTD)
> $$Q = UA\Delta t_m, \qquad \text{LMTD} = \frac{\Delta t_A - \Delta t_B}{\ln(\Delta t_A/\Delta t_B)}, \qquad \text{AMTD} = \frac{\Delta t_A + \Delta t_B}{2}$$

> [!question]- HTCCRF11. End temperature differences ($\Delta t_A$, $\Delta t_B$) for counterflow, parallel flow, and a steam condenser
> Counterflow: $\Delta t_A = t_{h,\text{out}} - t_{c,\text{in}}$, $\Delta t_B = t_{h,\text{in}} - t_{c,\text{out}}$. Parallel flow: $\Delta t_A = t_{h,\text{in}} - t_{c,\text{in}}$, $\Delta t_B = t_{h,\text{out}} - t_{c,\text{out}}$. Condenser: $\Delta t_A = t_{\text{sat}} - t_{c,\text{in}}$, $\Delta t_B = t_{\text{sat}} - t_{c,\text{out}}$.

> [!question]- HTCCRF12. Effectiveness-NTU definitions ($\varepsilon$, $\text{NTU}$, $C_r$) and effectiveness relations for counterflow, parallel flow, and condenser/boiler
> $$\varepsilon = \frac{Q}{C_{\min}(t_{h,\text{in}} - t_{c,\text{in}})}, \qquad \text{NTU} = \frac{UA}{C_{\min}}, \qquad C_r = \frac{C_{\min}}{C_{\max}}$$ Counterflow: $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1-C_r)}}{1 - C_r e^{-\text{NTU}(1-C_r)}}$ (or $\dfrac{\text{NTU}}{1+\text{NTU}}$ for $C_r = 1$). Parallel: $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1+C_r)}}{1+C_r}$. Condenser/boiler ($C_r = 0$): $\varepsilon = 1 - e^{-\text{NTU}}$.


## Problems with fresh numbers

### HTCCRP1

A heat exchanger separates hot gas at 1000 $^\circ\text{C}$ ($h_i = 250\text{ W/(m}^2\cdot\text{K)}$) from cold gas at 85 $^\circ\text{C}$ ($h_o = 320\text{ W/(m}^2\cdot\text{K)}$) using a metal wall with $k = 55\text{ W/(m}\cdot\text{K)}$. The wall temperature must not exceed 540 $^\circ\text{C}$.

> [!question]- Part 1. Find the limiting heat flux $q$ in $\text{W/m}^2$ and the cold-face wall temperature $t_{w,c}$ in $^\circ\text{C}$.
> **Hint**
>
> The hottest point is the hot face at $t_{w,\max}$, so $q = h_i(t_h - t_{w,\max})$ and $t_{w,c} = t_c + q/h_o$.
>
> **Work**
>
> $q = 250(1000 - 540) = 115,000\text{ W/m}^2$. Cold face: $t_{w,c} = 85 + 115,000/320 = 444.4\ ^\circ\text{C}$.
>
> **Answer:** $q = 115,000$ W/m^2; $t_wc = 444.4$ degC

> [!question]- Part 2. Find the maximum allowable wall thickness $x$ in mm.
> **Hint**
>
> Use $(t_h - t_c)/q = 1/h_i + x/k + 1/h_o$ and solve for $x$.
>
> **Work**
>
> $R_{\text{wall}} = \frac{ 1000 - 85 }{ 115,000 } - \frac{1}{ 250 } - \frac{1}{ 320 } = 0.000832\text{ m}^2\cdot\text{K/W}$, so $x = 55(0.000832)(1000) = 45.7\text{ mm}$.
>
> **Answer:** $x = 45.73$ mm

### HTCCRP2

A brick furnace wall 0.12 m thick ($k = 1.0\text{ W/(m}\cdot\text{K)}$, $\varepsilon = 0.70$) has an outer surface temperature of 95 $^\circ\text{C}$. The surrounding room air and walls are at 30 $^\circ\text{C}$ with a convective film coefficient $h = 14\text{ W/(m}^2\cdot\text{K)}$. Take $\sigma = 5.67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$ and $T(\text{K}) = t(^\circ\text{C}) + 273$.

> [!question]- Part 1. Find the total outer-surface heat flux $q$ (convection plus radiation) in $\text{W/m}^2$.
> **Hint**
>
> Add $q_c = h(t_o - t_\infty)$ and $q_r = \varepsilon\sigma(T_o^4 - T_\infty^4)$ with temperatures in K.
>
> **Work**
>
> $q_c = 14(95 - 30) = 910.0\text{ W/m}^2$; $q_r = 0.70(5.67\times 10^{-8})(368^4 - 303^4) = 393.4\text{ W/m}^2$; $q = 910.0 + 393.4 = 1,303.4\text{ W/m}^2$.
>
> **Answer:** $q = 1,303.4$ W/m^2

> [!question]- Part 2. Find the inner surface temperature $t_a$ of the brick wall in $^\circ\text{C}$.
> **Hint**
>
> At steady state, conduction through the brick carries the same flux: $q = k(t_a - t_o)/x$.
>
> **Work**
>
> $t_a = 95 + \frac{(1,303.4)(0.12)}{ 1.0 } = 251.4\ ^\circ\text{C}$.
>
> **Answer:** $t_a = 251.4$ degC

### HTCCRP3

Dry saturated steam at $2.05\text{ MPa}$ ($t_{\text{sat}} = 213.67\ ^\circ\text{C}$, $h_f = 914.52\text{ kJ/kg}$, $h_{fg} = 1885.5\text{ kJ/kg}$, $h_g = 2800.0\text{ kJ/kg}$) flows at 0.150 kg/s through a 16.83 cm diameter pipe of length 150 m, covered with 7.50 cm of 85% magnesia insulation ($k = 0.075\text{ W/(m}\cdot\text{K)}$). Ambient air is at 20 $^\circ\text{C}$ with $h_o = 13.5\text{ W/(m}^2\cdot\text{K)}$. Neglect pipe-wall and steam-film resistances.

> [!question]- Part 1. Find the steady heat loss $Q$ from the steam line in kW.
> **Hint**
>
> Sum the cylindrical insulation resistance $\ln(r_2/r_1)/(2\pi kL)$ and outer air film resistance $1/(2\pi r_2 L h_o)$.
>
> **Work**
>
> $r_1 = 0.0841\text{ m}$, $r_2 = 0.1591\text{ m}$, $R_{\text{ins}} = 0.009015\text{ K/W}$, $R_{\text{air}} = 0.000494\text{ K/W}$. $Q = \frac{213.67 - 20 }{(0.009015 + 0.000494)(1000)} = 20.37\text{ kW}$.
>
> **Answer:** $Q = 20.37$ kW

> [!question]- Part 2. Find the exit steam quality $x$ at the end of the line in %.
> **Hint**
>
> Subtract $Q/\dot m$ from $h_g$ to get $h_2$, then compute $x = (h_2 - h_f)/h_{fg}$.
>
> **Work**
>
> $h_2 = 2800.0 - 20.37/0.150 = 2,664.2\text{ kJ/kg}$, so $x = \frac{ 2,664.2 - 914.52}{1885.5} \times 100 = 92.8\%$.
>
> **Answer:** $x = 92.80$ %

### HTCCRP4

An uninsulated steam pipe of 140 mm outside diameter has a surface temperature of 240 $^\circ\text{C}$ and emissivity $\varepsilon = 0.70$. The surrounding room air and walls are at 30 $^\circ\text{C}$, and the free convection coefficient is $h_c = 16\text{ W/(m}^2\cdot\text{K)}$. Use $\sigma = 5.67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$ and $T(\text{K}) = t(^\circ\text{C}) + 273$.

> [!question]- Part 1. Find the total heat loss per unit length $Q/L$ in W/m.
> **Hint**
>
> Add convection $h_c \pi D(t_s - t_\infty)$ and radiation $\varepsilon\sigma \pi D(T_s^4 - T_\infty^4)$.
>
> **Work**
>
> $Q_c/L = 16\pi(0.140)(240 - 30) = 1,477.8\text{ W/m}$; $Q_r/L = 0.70(5.67\times 10^{-8})\pi(0.140)(513^4 - 303^4) = 1,061.9\text{ W/m}$; $Q/L = 2,539.7\text{ W/m}$.
>
> **Answer:** $Q/L = 2,539.7$ W/m

> [!question]- Part 2. Find the equivalent radiation heat transfer coefficient $h_r$ in $\text{W/(m}^2\cdot\text{K)}$.
> **Hint**
>
> Use $h_r = \varepsilon\sigma(T_s^2 + T_{\text{sur}}^2)(T_s + T_{\text{sur}})$ with temperatures in K.
>
> **Work**
>
> $h_r = 0.70(5.67\times 10^{-8})(513^2 + 303^2)(513 + 303) = 11.50\text{ W/(m}^2\cdot\text{K)}$.
>
> **Answer:** $h_r = 11.50$ W/(m^2*K)

### HTCCRP5

An oil heater cools a hot heating fluid from 175 $^\circ\text{C}$ to 115 $^\circ\text{C}$ while warming fuel oil from 45 $^\circ\text{C}$ to 80 $^\circ\text{C}$.

> [!question]- Part 1. For a counterflow arrangement, find both the AMTD and the LMTD in $^\circ\text{C}$.
> **Hint**
>
> In counterflow, $\Delta t_A = t_{h,\text{out}} - t_{c,\text{in}}$ and $\Delta t_B = t_{h,\text{in}} - t_{c,\text{out}}$.
>
> **Work**
>
> $\Delta t_A = 115 - 45 = 70\ ^\circ\text{C}$, $\Delta t_B = 175 - 80 = 95\ ^\circ\text{C}$. $\text{AMTD} = (70 + 95)/2 = 82.50\ ^\circ\text{C}$; $\text{LMTD} = (70 - 95)/\ln(70/95) = 81.86\ ^\circ\text{C}$.
>
> **Answer:** $AMTD_cf = 82.50$ degC; $LMTD_cf = 81.86$ degC

> [!question]- Part 2. If the same four temperatures occurred in a parallel-flow arrangement, find the parallel-flow LMTD in $^\circ\text{C}$.
> **Hint**
>
> In parallel flow, $\Delta t_A = t_{h,\text{in}} - t_{c,\text{in}}$ and $\Delta t_B = t_{h,\text{out}} - t_{c,\text{out}}$.
>
> **Work**
>
> $\Delta t_A = 175 - 45 = 130\ ^\circ\text{C}$, $\Delta t_B = 115 - 80 = 35\ ^\circ\text{C}$. $\text{LMTD}_{\text{pf}} = (130 - 35)/\ln(130/35) = 72.40\ ^\circ\text{C}$.
>
> **Answer:** $LMTD_pf = 72.40$ degC

### HTCCRP6

A 16-cylinder turbocharged diesel engine takes 2400 kg/h of air per cylinder ($c_{p,\text{air}} = 1.0\text{ kJ/(kg}\cdot\text{K)}$). A counterflow air cooler cools the air from 135 $^\circ\text{C}$ to 55 $^\circ\text{C}$ using cooling water ($c_{p,w} = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $v_f = 0.0010056\text{ m}^3\text{/kg}$) entering at 27 $^\circ\text{C}$ and leaving at 39 $^\circ\text{C}$.

> [!question]- Part 1. Find the counterflow LMTD in $^\circ\text{C}$.
> **Hint**
>
> Pair air outlet with water inlet ($\Delta t_A$) and air inlet with water outlet ($\Delta t_B$).
>
> **Work**
>
> $\Delta t_A = 55 - 27 = 28\ ^\circ\text{C}$, $\Delta t_B = 135 - 39 = 96\ ^\circ\text{C}$. $\text{LMTD} = (96 - 28)/\ln(96/28) = 55.19\ ^\circ\text{C}$.
>
> **Answer:** $LMTD = 55.19$ degC

> [!question]- Part 2. Find the required cooling water volumetric flow rate $\dot V_w$ in $\text{m}^3\text{/h}$.
> **Hint**
>
> Balance $\dot m_w c_{p,w} \Delta t_w = \dot m_{\text{air}} c_{p,\text{air}} \Delta t_{\text{air}}$, then multiply $\dot m_w$ by $v_f$.
>
> **Work**
>
> $\dot m_{\text{air}} = 16 \times 2400 = 38,400\text{ kg/h}$; $\dot m_w = \frac{ 38,400(1.0)(135 - 55)}{4.187(12)} = 61,142\text{ kg/h}$; $\dot V_w = 61,142(0.0010056) = 61.5\text{ m}^3\text{/h}$.
>
> **Answer:** $V_w = 61.48$ m^3/h

### HTCCRP7

A counterflow heater warms 110 kg/min of oil ($c_p = 2.7\text{ kJ/(kg}\cdot\text{K)}$) from 30 $^\circ\text{C}$ to 120 $^\circ\text{C}$ using 240 kg/min of exhaust gas ($c_p = 1.0\text{ kJ/(kg}\cdot\text{K)}$) entering at 270 $^\circ\text{C}$. The overall heat transfer coefficient is $U = 100\text{ W/(m}^2\cdot\text{K)}$.

> [!question]- Part 1. Find the heat duty $Q$ in kW and the exhaust gas outlet temperature $t_{g,\text{out}}$ in $^\circ\text{C}$.
> **Hint**
>
> Convert kg/min to kg/s by dividing by 60; equate gas heat loss to oil heat gain.
>
> **Work**
>
> $Q = (110/60)(2.7)(120 - 30) = 445.50\text{ kW}$; $t_{g,\text{out}} = 270 - \frac{ 445.50 }{(240/60)(1.0)} = 158.6\ ^\circ\text{C}$.
>
> **Answer:** $Q = 445.50$ kW; $t_gout = 158.6$ degC

> [!question]- Part 2. Find the required heating surface area $A$ in $\text{m}^2$.
> **Hint**
>
> Compute counterflow LMTD, convert $U$ to $\text{kW/(m}^2\cdot\text{K)}$ by dividing by 1000, and solve $A = Q/(U\cdot\text{LMTD})$.
>
> **Work**
>
> $\Delta t_A = 158.6 - 30 = 128.6\ ^\circ\text{C}$, $\Delta t_B = 270 - 120 = 150.0\ ^\circ\text{C}$, $\text{LMTD} = 139.04\ ^\circ\text{C}$. $A = \frac{ 445.50 }{(100/1000)(139.04)} = 32.04\text{ m}^2$.
>
> **Answer:** $A = 32.04$ m^2

### HTCCRP8

A steam surface condenser receives 192000 kg/h of exhaust steam condensing at $t_{\text{sat}} = 42.50\ ^\circ\text{C}$, rejecting 2,230.0 kJ per kg of steam condensed to the cooling water. Sea water ($c_p = 3.894\text{ kJ/(kg}\cdot\text{K)}$, $\text{SG} = 1.03$) enters at 25.0 $^\circ\text{C}$ and leaves at 33.0 $^\circ\text{C}$.

> [!question]- Part 1. Find the condenser LMTD in $^\circ\text{C}$ and in $^\circ\text{F}$.
> **Hint**
>
> Hot side is isothermal at $t_{\text{sat}}$. Convert a temperature difference from $^\circ\text{C}$ to $^\circ\text{F}$ by multiplying by $1.8$ (no $+32$).
>
> **Work**
>
> $\Delta t_A = 42.50 - 25.0 = 17.50\ ^\circ\text{C}$, $\Delta t_B = 42.50 - 33.0 = 9.50\ ^\circ\text{C}$. $\text{LMTD} = 13.10\ ^\circ\text{C} = 13.10 \times 1.8 = 23.57\ ^\circ\text{F}$.
>
> **Answer:** $LMTD_C = 13.10$ degC; $LMTD_F = 23.57$ degF

> [!question]- Part 2. Find the required sea water volumetric flow rate $\dot V_w$ in $\text{m}^3\text{/h}$.
> **Hint**
>
> Find $Q = \dot m_s q_{\text{rej}}/3600$ in kW, then $\dot m_w = Q/(c_p \Delta t_w)$ in kg/s, and convert to $\text{m}^3\text{/h}$ using $\rho = 1030\text{ kg/m}^3$.
>
> **Work**
>
> $Q = 192000(2,230.0)/3600 = 118,933\text{ kW}$; $\dot m_w = \frac{ 118,933 }{3.894(8.0)} = 3,817.8\text{ kg/s}$; $\dot V_w = 3,817.8(3600)/1030 = 13,344\text{ m}^3\text{/h}$.
>
> **Answer:** $V_w = 13,344$ m^3/h


## Terms

> [!question]- HTCCRT1. Define the three modes of heat transfer: conduction, convection (free vs. forced), and radiation.
> Conduction transfers heat by molecular interaction through bodies in contact; convection carries heat by fluid motion (free/natural from buoyancy density differences, forced from a pump or fan); radiation transfers energy as electromagnetic waves without needing a medium.

> [!question]- HTCCRT2. What is thermal conductivity $k$, and how do metals, non-metallic solids, liquids, and gases rank?
> Thermal conductivity $k$ (in $\text{W/(m}\cdot\text{K)}$) is the heat conducted per unit area and unit temperature gradient. Metals conduct best (copper $\approx 390$, steel $45$ to $60$), followed by non-metallic solids (brick $0.6$ to $1.2$, glass $\approx 1$), liquids (water $\approx 0.6$), and gases (still air $\approx 0.026$; magnesia insulation $0.03$ to $0.07$).

> [!question]- HTCCRT3. What is thermal resistance $R$ in a heat transfer circuit?
> Thermal resistance is the ratio $R = \Delta t / Q$ (in K/W). Resistances in series add directly, and at steady state the largest resistance takes the largest share of the total temperature drop.

> [!question]- HTCCRT4. What is overall conductance $U$, and what must always be specified when quoting $U$ for a pipe?
> Overall conductance $U$ (in $\text{W/(m}^2\cdot\text{K)}$) combines all series wall conduction layers and fluid film resistances into $Q = UA\Delta t$. On a pipe, $A_i \neq A_o$, so you must state whether $U$ is based on inside area ($U_i$) or outside area ($U_o$), related by $U_i A_i = U_o A_o$.

> [!question]- HTCCRT5. What is the critical radius of insulation $r_c$ for a cylinder?
> The critical radius $r_c = k_{\text{ins}}/h_o$ is the outer insulation radius at which heat loss from a cylinder reaches a maximum. Adding insulation increases heat loss while $r_2 < r_c$ and reduces heat loss once $r_2 > r_c$.

> [!question]- HTCCRT6. State the physical meaning of the Reynolds number ($N_{\text{Re}}$) and Prandtl number ($N_{\text{Pr}}$).
> Reynolds number ($N_{\text{Re}} = VD/\nu$) is the ratio of inertia to viscous forces, distinguishing laminar ($< 2300$) from fully turbulent ($> 10\,000$) pipe flow. Prandtl number ($N_{\text{Pr}} = \mu c_p / k$) is the ratio of momentum diffusivity to thermal diffusivity.

> [!question]- HTCCRT7. State the physical meaning of the Nusselt number ($N_{\text{Nu}}$) and Grashof number ($N_{\text{Gr}}$).
> Nusselt number ($N_{\text{Nu}} = hD/k$) is the ratio of convective to conductive heat transfer across the fluid layer. Grashof number ($N_{\text{Gr}}$) is the ratio of buoyancy to viscous forces and governs free (natural) convection.

> [!question]- HTCCRT8. Define a perfect black body and state the radiation energy balance $a + r + t = 1$.
> A perfect black body absorbs all incident radiation ($a = 1$) and reflects none ($r = 0$). For any real body, the fractions of incident radiation absorbed ($a$), reflected ($r$), and transmitted ($t$) satisfy $a + r + t = 1$.

> [!question]- HTCCRT9. State Kirchhoff's law and Planck's law of thermal radiation.
> Kirchhoff's law states that for bodies in thermal equilibrium with their surroundings, the ratio of total emissive power to absorptivity is identical for all bodies at the same temperature (a good absorber is a good emitter). Planck's law states that the quantity and wavelength distribution of emitted radiation depend on absolute temperature and material.

> [!question]- HTCCRT10. Name the five heat exchanger flow classifications in Capote and Mandawe.
> 1. Steam condenser (hot fluid at constant $t_{\text{sat}}$); 2. Steam boiler (cold fluid at constant $t_{\text{sat}}$); 3. Parallel flow (both streams move in the same direction); 4. Counterflow (streams move in opposite directions); 5. Cross-flow (one fluid crosses the other at an angle, as in a tube bank).


## Theory check

> [!question]- HTCCRC1. Why does a temperature difference in $^\circ\text{F}$ convert to $^\circ\text{C}$ by multiplying by $5/9$ without subtracting $32$, whereas radiation calculations require kelvin?
> The $+32$ offset cancels when subtracting two temperatures ($t_1 - t_2$), so $\Delta t(^\circ\text{C}) = \Delta t(\text{K}) = (5/9)\Delta t(^\circ\text{F})$. In Stefan-Boltzmann radiation, temperatures are raised to the fourth power ($T_1^4 - T_2^4$), so absolute temperatures in K are mandatory.

> [!question]- HTCCRC2. In a metal heat-exchanger wall separating two gas streams, where does most of the temperature drop occur and why?
> Almost the entire temperature drop occurs across the two gas convection films rather than the metal wall, because gas film coefficients are low ($10$ to $100\text{ W/(m}^2\cdot\text{K)}$) while metal conductivity is high, making $1/h$ much larger than $x/k$.

> [!question]- HTCCRC3. Does adding 85% magnesia insulation to an industrial steam pipe ever increase heat loss? Explain using $r_c$.
> No. For magnesia insulation ($k \approx 0.069\text{ W/(m}\cdot\text{K)}$) in air ($h_o \approx 9\text{ W/(m}^2\cdot\text{K)}$), the critical radius $r_c = k/h_o$ is only about $7\text{ mm}$, far smaller than any real steam pipe radius, so adding insulation always cuts heat loss.

> [!question]- HTCCRC4. How do convection and radiation combine on a bare hot pipe in a room, and why can radiation not be dropped at $200\ ^\circ\text{C}$?
> They act as parallel paths between the pipe surface and the room, so their heat rates add ($Q = Q_c + Q_r$). At $200\ ^\circ\text{C}$ against a $25\ ^\circ\text{C}$ room, $h_r$ is about $11\text{ W/(m}^2\cdot\text{K)}$, comparable to natural convection, accounting for roughly 40% of the total heat loss.

> [!question]- HTCCRC5. Why is counterflow favored over parallel flow for heating and cooling fluids?
> For the same four inlet and outlet temperatures, counterflow maintains a larger mean temperature difference (requiring less surface area), and it is the only arrangement where the cold stream can leave hotter than the hot stream exits.

> [!question]- HTCCRC6. How does AMTD compare to LMTD, when are they within 4%, and what happens when $\Delta t_A = \Delta t_B$?
> AMTD is always greater than or equal to LMTD. They agree within 4% when the larger end difference is less than twice the smaller ($\Delta t_{\max}/\Delta t_{\min} < 2$). When $\Delta t_A = \Delta t_B$, the log formula becomes $0/0$ and $\Delta t_m$ equals that common end difference directly.

> [!question]- HTCCRC7. How do you treat the condensing stream in a steam condenser problem, and how do you convert a condenser vacuum in mm Hg to absolute pressure in kPa?
> The condensing steam stays at constant saturation temperature $t_{\text{sat}}$ at both ends of the condenser, and its heat transfer is $Q = \dot m h_{fg}$. Convert vacuum to absolute pressure with $p_{\text{abs}} = 101.325 - (\text{vac}/760)(101.325)\text{ kPa}$ before reading $t_{\text{sat}}$.

> [!question]- HTCCRC8. When is the effectiveness-NTU method preferred over the LMTD method, and what do $C_r = 0$ and $C_r = 1$ represent?
> Effectiveness-NTU is preferred when outlet temperatures are unknown because LMTD would require iteration. $C_r = 0$ represents a phase-change stream (condenser or boiler, infinite capacity rate), while $C_r = 1$ represents balanced streams with equal $\dot m c_p$ (parallel temperature lines in counterflow).
