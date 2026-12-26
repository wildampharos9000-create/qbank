---
type: drill-set
generated: drill_to_md
drill: ht-boiling-condensation-and-heat
area: Power and Industrial Plant Engineering (PIPE)
subject: Heat Transfer
semester: 3rd Year - 1st Semester
topic: "Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)"
companion: "[[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) - Reviewer]]"
tags:
  - drill
---
# Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) - Reviewer]].

## Formulas from memory

> [!question]- BCHXF1. Excess temperature (wall superheat) governing boiling heat flux
> $$\Delta T_e = T_s - T_{\text{sat}}$$ where $T_s$ is the heated surface temperature and $T_{\text{sat}}$ is the saturation temperature at the local system pressure ($^\circ\text{C}$ or $\text{K}$).

> [!question]- BCHXF2. Simplified horizontal-surface nucleate pool boiling coefficient for water at $1\text{ atm}$ and its pressure scaling law
> $$h_1 = 5.56\,(\Delta T_e)^3 \quad (16 < q'' < 240\text{ kW/m}^2), \qquad h_p = h_1\left(\frac{p}{p_1}\right)^{0.4}$$ with $h$ in $\text{W/m}^2\cdot{}^\circ\text{C}$, $\Delta T_e$ in $^\circ\text{C}$, and $p_1 = 0.101325\text{ MPa}$.

> [!question]- BCHXF3. Zuber critical heat flux (burnout) correlation for pool boiling on a large horizontal plate
> $$q''_{\max} = C_{cr}\,h_{fg}\left[\sigma g \rho_g^2 (\rho_f - \rho_g)\right]^{1/4}$$ with $C_{cr} = 0.131$, $h_{fg}$ in $\text{J/kg}$, $\sigma$ in $\text{N/m}$, and $q''_{\max}$ in $\text{W/m}^2$.

> [!question]- BCHXF4. Simplified local flow-boiling correlation for saturated water inside smooth tubes ($0.5$ to $14\text{ MPa}$)
> $$h = 2.54\,(\Delta T_e)^3\,e^{p / 1.551}$$ with $h$ in $\text{W/m}^2\cdot{}^\circ\text{C}$, $\Delta T_e$ in $^\circ\text{C}$, and absolute pressure $p$ in $\text{MPa}$.

> [!question]- BCHXF5. Nusselt laminar film condensation correlation for a vertical plate of height $L$
> $$\bar h_{\text{vert}} = 0.943\left[\frac{\rho_f(\rho_f - \rho_g) g h_{fg} k_f^3}{\mu_f L (T_{\text{sat}} - T_s)}\right]^{1/4}$$ for $Re_f < 1800$, with liquid properties evaluated at $T_f = (T_{\text{sat}} + T_s)/2$ and $h_{fg}$ at $T_{\text{sat}}$.

> [!question]- BCHXF6. Nusselt laminar film condensation correlation for a vertical tier of $N$ horizontal tubes of outer diameter $D$
> $$\bar h_{\text{horiz},N} = 0.729\left[\frac{\rho_f(\rho_f - \rho_g) g h_{fg} k_f^3}{\mu_f (N D) (T_{\text{sat}} - T_s)}\right]^{1/4} = \frac{\bar h_{\text{horiz},1}}{N^{1/4}}$$

> [!question]- BCHXF7. Condensate film Reynolds number $Re_f$ and wetted perimeter $P$ for a flat plate, vertical tube, and horizontal tube
> $$Re_f = \frac{4\dot m}{\mu_f P}$$ where $\dot m = \dot Q / h_{fg}$ ($\text{kg/s}$), and $P = W$ (plate of width $W$), $\pi D$ (vertical tube), or $2L$ (horizontal tube of length $L$).

> [!question]- BCHXF8. Five-resistance radial thermal network defining overall heat transfer coefficients $U_i$ and $U_o$ for a fouled cylindrical tube
> $$R_{\text{total}} = \frac{1}{U_i A_i} = \frac{1}{U_o A_o} = \frac{1}{h_i A_i} + \frac{R''_{f,i}}{A_i} + \frac{\ln(D_o/D_i)}{2\pi k L} + \frac{R''_{f,o}}{A_o} + \frac{1}{h_o A_o}$$

> [!question]- BCHXF9. Heat exchanger LMTD rate equation and the end-point differences $\Delta T_1, \Delta T_2$ for parallel flow vs. counterflow
> $$\dot Q = U A_s F \Delta T_{lm,\text{cf}}, \qquad \Delta T_{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}$$ Parallel flow: $\Delta T_1 = T_{h,i} - T_{c,i}$, $\Delta T_2 = T_{h,o} - T_{c,o}$. Counterflow: $\Delta T_1 = T_{h,i} - T_{c,o}$, $\Delta T_2 = T_{h,o} - T_{c,i}$.

> [!question]- BCHXF10. Core Effectiveness-NTU definitions: $\dot Q_{\max}$, $\varepsilon$, $\text{NTU}$, and heat capacity ratio $c$
> $$\dot Q_{\max} = C_{\min}(T_{h,i} - T_{c,i}), \quad \varepsilon = \frac{\dot Q}{\dot Q_{\max}}, \quad \text{NTU} = \frac{U A_s}{C_{\min}}, \quad c = \frac{C_{\min}}{C_{\max}}$$

> [!question]- BCHXF11. Closed-form $\varepsilon$-NTU relations for (a) any condenser or boiler ($c = 0$), (b) parallel flow, and (c) counterflow
> (a) $c = 0$: $\varepsilon = 1 - e^{-\text{NTU}}$. (b) Parallel flow: $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1+c)}}{1+c}$. (c) Counterflow: $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1-c)}}{1 - c\,e^{-\text{NTU}(1-c)}}$ (or $\dfrac{\text{NTU}}{1+\text{NTU}}$ at $c = 1$).

> [!question]- BCHXF12. Effectiveness $\varepsilon$ formula for a 1-shell-pass, $2n$-tube-pass ($2, 4, 6\dots$) shell-and-tube heat exchanger
> $$\varepsilon = 2\left[1 + c + \sqrt{1+c^2}\,\frac{1 + e^{-\text{NTU}\sqrt{1+c^2}}}{1 - e^{-\text{NTU}\sqrt{1+c^2}}}\right]^{-1}$$


## Problems with fresh numbers

### BCHXP1

Water boils at atmospheric pressure ($p_1 = 0.101325\text{ MPa}$, $T_{\text{sat}} = 100^\circ\text{C}$) on the horizontal bottom of a stainless-steel pan held at $T_s = 114.0^\circ\text{C}$. Use the simplified horizontal nucleate-boiling water correlation ($16 < q'' < 240\text{ kW/m}^2$).

> [!question]- Part 1. Find the boiling heat transfer coefficient $h_1$ (in $\text{W/m}^2\cdot{}^\circ\text{C}$) and heat flux $q''_1$ (in $\text{kW/m}^2$) at $1\text{ atm}$.
> **Hint**
>
> $\Delta T_e = T_s - T_{\text{sat}}$, $h_1 = 5.56(\Delta T_e)^3$, and $q''_1 = h_1 \Delta T_e / 1000$.
>
> **Work**
>
> $\Delta T_e = 114.0 - 100 = 14.0^\circ\text{C}$, $h_1 = 5.56(14.0)^3 = 15,256.6\text{ W/m}^2\cdot{}^\circ\text{C}$, $q''_1 = (15,256.6)(14.0)/1000 = 213.59\text{ kW/m}^2$.
>
> **Answer:** $h_1 = 15,256.6$ W/(m^2*C); $q''_1 = 213.59$ kW/m^2

> [!question]- Part 2. If the vessel is pressurized to $p_2 = 0.26\text{ MPa}$ at the same excess temperature $\Delta T_e = 14.0^\circ\text{C}$, find the new heat transfer coefficient $h_p$ (in $\text{W/m}^2\cdot{}^\circ\text{C}$) and the percentage increase in heat flux.
> **Hint**
>
> $h_p = h_1 (p_2 / p_1)^{0.4}$ and percentage increase is $[(h_p - h_1)/h_1] \times 100\%$.
>
> **Work**
>
> $h_p = (15,256.6)(0.26 / 0.101325)^{0.4} = 22,241.4\text{ W/m}^2\cdot{}^\circ\text{C}$; increase $= (22,241.4 - 15,256.6)/15,256.6 \times 100\% = 45.8\%$.
>
> **Answer:** $h_p = 22,241.4$ W/(m^2*C); $Increase = 45.78$ %

### BCHXP2

Saturated water at absolute pressure $p = 1.00\text{ MPa}$ undergoes flow boiling inside a smooth tube of inside diameter $D = 2.54\text{ cm}$ and length $L = 2.0\text{ m}$. The inner wall is maintained at an excess temperature of $\Delta T_e = 8.0^\circ\text{C}$.

> [!question]- Part 1. Calculate the local flow-boiling heat transfer coefficient $h$ (in $\text{W/m}^2\cdot{}^\circ\text{C}$) and total heat transfer rate $\dot Q$ (in $\text{kW}$).
> **Hint**
>
> Use $h = 2.54(\Delta T_e)^3 e^{p/1.551}$, $A_s = \pi D L$, and $\dot Q = h A_s \Delta T_e / 1000$.
>
> **Work**
>
> $h = 2.54(8.0)^3 e^{1.00/1.551} = 2,478.1\text{ W/m}^2\cdot{}^\circ\text{C}$; $A_s = \pi(0.0254)(2.0) = 0.1596\text{ m}^2$; $\dot Q = (2,478.1)(0.1596)(8.0)/1000 = 3.16\text{ kW}$.
>
> **Answer:** $h = 2,478.1$ W/(m^2*C); $Q = 3.164$ kW

### BCHXP3

A horizontal condenser tube bank has $6$ vertical tiers and $12$ columns ($72$ tubes total) of outer diameter $D = 1.50\text{ cm}$. Saturated steam at $1\text{ atm}$ ($T_{\text{sat}} = 100^\circ\text{C}$, $h_{fg} = 2255\text{ kJ/kg}$) condenses on the outer tube walls held at $T_s = 98.0^\circ\text{C}$. Take liquid film properties as $\rho_f = 960\text{ kg/m}^3$, $\mu_f = 2.82 \times 10^{-4}\text{ kg/(m}\cdot\text{s)}$, $k_f = 0.68\text{ W/(m}\cdot{}^\circ\text{C)}$, and neglect $\rho_g \ll \rho_f$.

> [!question]- Part 1. Find the bank-average condensation coefficient $\bar h_N$ (in $\text{W/m}^2\cdot{}^\circ\text{C}$).
> **Hint**
>
> Compute $\bar h_1 = 0.729 [\rho_f^2 g h_{fg} k_f^3 / (\mu_f D \Delta T)]^{1/4}$, then divide by $N^{1/4}$ (using vertical tiers $N$, not total tubes).
>
> **Work**
>
> $\bar h_1 = 21,508\text{ W/m}^2\cdot{}^\circ\text{C}$; $\bar h_N = 21,508 / 6^{1/4} = 13,743\text{ W/m}^2\cdot{}^\circ\text{C}$.
>
> **Answer:** $h_N = 13,743$ W/(m^2*C)

> [!question]- Part 2. Find the heat transfer rate per meter of bank length $\dot Q/L$ (in $\text{kW/m}$) and steam condensation rate per meter $\dot m/L$ (in $\text{kg/(h}\cdot\text{m)}$).
> **Hint**
>
> $A_s/L = n_{\text{total}}\pi D$, $\dot Q/L = \bar h_N (A_s/L)(T_{\text{sat}} - T_s)/1000$, and $\dot m/L = [(\dot Q/L)/h_{fg}] \times 3600$.
>
> **Work**
>
> $A_s/L = (72)\pi(0.0150) = 3.393\text{ m}^2/\text{m}$; $\dot Q/L = (13,743)(3.393)(2.0)/1000 = 93.3\text{ kW/m}$; $\dot m/L = (93.3/2255)(3600) = 148.9\text{ kg/(h}\cdot\text{m)}$.
>
> **Answer:** $Q/L = 93.25$ kW/m; $m/L = 148.9$ kg/(h*m)

### BCHXP4

A double-pipe heat exchanger uses a metal inner tube ($k = 110.0\text{ W/(m}\cdot{}^\circ\text{C)}$) with inside diameter $D_i = 2.20\text{ cm}$ and outside diameter $D_o = 2.60\text{ cm}$. Convection coefficients are $h_i = 1200\text{ W/(m}^2\cdot{}^\circ\text{C)}$ inside and $h_o = 900\text{ W/(m}^2\cdot{}^\circ\text{C)}$ outside, with fouling factors $R''_{f,i} = 0.0005\text{ m}^2\cdot{}^\circ\text{C/W}$ and $R''_{f,o} = 0.0003\text{ m}^2\cdot{}^\circ\text{C/W}$.

> [!question]- Part 1. Find the total thermal resistance per meter of tube length $R_{\text{total}}$ (in $^\circ\text{C/W}$).
> **Hint**
>
> Use $L = 1\text{ m}$, $A_i = \pi D_i$, $A_o = \pi D_o$, and sum $1/(h_i A_i) + R''_{f,i}/A_i + \ln(D_o/D_i)/(2\pi k) + R''_{f,o}/A_o + 1/(h_o A_o)$.
>
> **Work**
>
> $A_i = 0.06912\text{ m}^2$, $A_o = 0.08168\text{ m}^2$; $R_{\text{total}} = 0.01206 + 0.00723 + 0.00024 + 0.00367 + 0.01360 = 0.0368\,^\circ\text{C/W}$.
>
> **Answer:** $R_total = 0.03681$ C/W

> [!question]- Part 2. Find the overall heat transfer coefficients $U_i$ and $U_o$ (in $\text{W/(m}^2\cdot{}^\circ\text{C)}$).
> **Hint**
>
> $U_i = 1 / (R_{\text{total}} A_i)$ and $U_o = 1 / (R_{\text{total}} A_o)$.
>
> **Work**
>
> $U_i = 1/[(0.0368)(0.06912)] = 393.1\text{ W/(m}^2\cdot{}^\circ\text{C)}$; $U_o = 1/[(0.0368)(0.08168)] = 332.6\text{ W/(m}^2\cdot{}^\circ\text{C)}$.
>
> **Answer:** $U_i = 393.1$ W/(m^2*C); $U_o = 332.6$ W/(m^2*C)

### BCHXP5

Saturated steam condenses isothermally at $T_{\text{sat}} = 50^\circ\text{C}$ ($h_{fg} = 2,383\text{ kJ/kg}$) on the shell side of a power-plant condenser. Cooling water ($c_p = 4.184\text{ kJ/(kg}\cdot{}^\circ\text{C)}$) enters the tubes at $20^\circ\text{C}$ and leaves at $28^\circ\text{C}$. The condenser has surface area $A_s = 40\text{ m}^2$ and overall coefficient $U = 2600\text{ W/(m}^2\cdot{}^\circ\text{C)}$.

> [!question]- Part 1. Determine the LMTD $\Delta T_{lm}$ (in $^\circ\text{C}$) and total heat transfer rate $\dot Q$ (in $\text{kW}$).
> **Hint**
>
> For isothermal condensation, $F = 1$, $\Delta T_1 = T_{\text{sat}} - T_{c,i}$, $\Delta T_2 = T_{\text{sat}} - T_{c,o}$, and $\dot Q = U A_s \Delta T_{lm} / 1000$.
>
> **Work**
>
> $\Delta T_1 = 30^\circ\text{C}$, $\Delta T_2 = 22^\circ\text{C}$, $\Delta T_{lm} = (30 - 22)/\ln(30/22) = 25.79^\circ\text{C}$; $\dot Q = (2600)(40)(25.79)/1000 = 2,682.5\text{ kW}$.
>
> **Answer:** $Delta T_lm = 25.79$ C; $Q = 2,682.5$ kW

> [!question]- Part 2. Find the required cooling water mass flow rate $\dot m_w$ (in $\text{kg/s}$) and steam condensation rate $\dot m_s$ (in $\text{kg/s}$).
> **Hint**
>
> $\dot m_w = \dot Q / [c_p(T_{c,o} - T_{c,i})]$ and $\dot m_s = \dot Q / h_{fg}$.
>
> **Work**
>
> $\dot m_w = 2,682.5 / [4.184(8)] = 80.14\text{ kg/s}$; $\dot m_s = 2,682.5 / 2,383 = 1.126\text{ kg/s}$.
>
> **Answer:** $m_w = 80.14$ kg/s; $m_s = 1.126$ kg/s

### BCHXP6

A counterflow double-pipe heat exchanger heats cold water ($c_{pc} = 4.18\text{ kJ/(kg}\cdot{}^\circ\text{C)}$) at $0.8\text{ kg/s}$ from $15^\circ\text{C}$ to $70^\circ\text{C}$ using hot geothermal water ($c_{ph} = 4.31\text{ kJ/(kg}\cdot{}^\circ\text{C)}$) entering at $150^\circ\text{C}$ and $1.6\text{ kg/s}$. The thin-walled inner tube has diameter $D = 1.5\text{ cm}$ and overall coefficient $U = 820\text{ W/(m}^2\cdot{}^\circ\text{C)}$.

> [!question]- Part 1. Find the heat transfer rate $\dot Q$ (in $\text{kW}$) and the hot-stream outlet temperature $T_{h,o}$ (in $^\circ\text{C}$).
> **Hint**
>
> $\dot Q = \dot m_c c_{pc}(T_{c,o} - T_{c,i})$ and $T_{h,o} = T_{h,i} - \dot Q / (\dot m_h c_{ph})$.
>
> **Work**
>
> $\dot Q = (0.8)(4.18)(70 - 15) = 183.92\text{ kW}$; $T_{h,o} = 150 - 183.92/[(1.6)(4.31)] = 123.33^\circ\text{C}$.
>
> **Answer:** $Q = 183.92$ kW; $T_ho = 123.33$ C

> [!question]- Part 2. Compute the counterflow $\Delta T_{lm}$ (in $^\circ\text{C}$), required surface area $A_s$ (in $\text{m}^2$), and tube length $L$ (in $\text{m}$).
> **Hint**
>
> Counterflow pairs $\Delta T_1 = T_{h,i} - T_{c,o}$ and $\Delta T_2 = T_{h,o} - T_{c,i}$. Then $A_s = (1000\dot Q)/(U \Delta T_{lm})$ and $L = A_s/(\pi D)$.
>
> **Work**
>
> $\Delta T_1 = 80.00^\circ\text{C}$, $\Delta T_2 = 108.33^\circ\text{C}$, $\Delta T_{lm} = 93.45^\circ\text{C}$; $A_s = 2.400\text{ m}^2$; $L = 50.9\text{ m}$.
>
> **Answer:** $Delta T_lm = 93.45$ C; $A_s = 2.400$ m^2; $L = 50.93$ m

### BCHXP7

Hot oil ($c_{ph} = 2.13\text{ kJ/(kg}\cdot{}^\circ\text{C)}$) enters the shell side of a 1-shell-pass, $4$-tube-pass heat exchanger at $160^\circ\text{C}$ and $0.45\text{ kg/s}$. Cooling water ($c_{pc} = 4.18\text{ kJ/(kg}\cdot{}^\circ\text{C)}$) enters the thin-walled tubes ($D = 1.4\text{ cm}$, length $5.0\text{ m}$ per pass) at $15^\circ\text{C}$ and $0.25\text{ kg/s}$, with $U = 350\text{ W/(m}^2\cdot{}^\circ\text{C)}$.

> [!question]- Part 1. Compute $\text{NTU}$ and the exchanger effectiveness $\varepsilon$ (as a decimal).
> **Hint**
>
> Convert $C_h$ and $C_c$ to $\text{W/}^\circ\text{C}$, find $C_{\min}$, $c = C_{\min}/C_{\max}$, $A_s = N_p \pi D L_{\text{pass}}$, $\text{NTU} = U A_s / C_{\min}$, and evaluate the 1-shell, $2n$-tube $\varepsilon$ formula.
>
> **Work**
>
> $C_h = 958.5\text{ W/}^\circ\text{C}$, $C_c = 1,045.0\text{ W/}^\circ\text{C}$, $c = 0.9172$, $A_s = 0.8796\text{ m}^2$, $\text{NTU} = 0.3212$, $\varepsilon = 0.2427$.
>
> **Answer:** $NTU = 0.3212$; $epsilon = 0.2427$

> [!question]- Part 2. Find the heat transfer rate $\dot Q$ (in $\text{kW}$) and both outlet temperatures $T_{c,o}$ and $T_{h,o}$ (in $^\circ\text{C}$).
> **Hint**
>
> $\dot Q = \varepsilon C_{\min}(T_{h,i} - T_{c,i})/1000$, $T_{c,o} = T_{c,i} + 1000\dot Q / C_c$, and $T_{h,o} = T_{h,i} - 1000\dot Q / C_h$.
>
> **Work**
>
> $\dot Q_{\max} = 138.98\text{ kW}$, $\dot Q = (0.2427)(138.98) = 33.73\text{ kW}$; $T_{c,o} = 47.3^\circ\text{C}$, $T_{h,o} = 124.8^\circ\text{C}$.
>
> **Answer:** $Q = 33.73$ kW; $T_co = 47.27$ C; $T_ho = 124.8$ C


## Terms

> [!question]- BCHXT1. Subcooled (local) boiling vs. saturated (bulk) boiling
> In subcooled boiling, $T_{\text{bulk}} < T_{\text{sat}}$ so vapor bubbles collapse shortly after leaving the wall. In saturated boiling, $T_{\text{bulk}} = T_{\text{sat}}$ so bubbles rise all the way to the free surface.

> [!question]- BCHXT2. Critical Heat Flux (CHF / burnout point, Point C on Nukiyama's curve)
> The peak heat flux at the end of nucleate boiling ($\approx 1.1$ to $1.3\text{ MW/m}^2$ for water at $1\text{ atm}$), beyond which coalescing vapor blankets reduce heat flux and cause a dangerous temperature jump under heat-flux-controlled heating.

> [!question]- BCHXT3. Leidenfrost point (Point D on Nukiyama's curve)
> The minimum heat flux point ($\Delta T_e \approx 120^\circ\text{C}$, $q''_{\min} \approx 19\text{ kW/m}^2$ for water at $1\text{ atm}$) where transition boiling ends and a continuous, stable vapor film completely insulates the liquid from the heated wall.

> [!question]- BCHXT4. Dryout in flow boiling
> The point along a heated boiler tube where the thin liquid film in annular flow completely evaporates off the wall, transitioning to mist flow and causing a sharp drop in heat transfer (the flow-boiling counterpart of CHF).

> [!question]- BCHXT5. Filmwise vs. dropwise condensation
> In filmwise condensation, condensate wets the surface as a continuous insulating liquid film; in dropwise condensation, a hydrophobic surface beads condensate into droplets that roll off quickly, giving $5$ to $10$ times higher $h$.

> [!question]- BCHXT6. Recuperative vs. regenerative heat exchanger
> A recuperative exchanger transfers heat continuously between two separate streams across a solid wall without mixing; a regenerative exchanger alternates hot and cold streams through a solid thermal-storage matrix (such as a rotary air preheater).

> [!question]- BCHXT7. Compact heat exchanger
> A heat exchanger with a very high heat transfer surface-area density $\beta = A_s / V \ge 700\text{ m}^2/\text{m}^3$ (such as an automotive radiator, plate-and-frame unit, or aircraft intercooler).

> [!question]- BCHXT8. Fouling factor $R''_f$
> The added thermal resistance per unit area ($\text{m}^2\cdot{}^\circ\text{C/W}$) caused by mineral scale, rust, algae, or soot accumulating on heat exchanger walls over time.

> [!question]- BCHXT9. Temperature cross in a heat exchanger
> An operating condition where the cold fluid leaves hotter than the hot fluid leaves ($T_{c,o} > T_{h,o}$); physically achievable in counterflow (and multipass with valid $F$) but impossible in parallel flow.

> [!question]- BCHXT10. Number of Transfer Units (NTU)
> A dimensionless measure of the thermal size of a heat exchanger, defined as $\text{NTU} = U A_s / C_{\min}$.


## Theory check

> [!question]- BCHXC1. Why does an electrically heated wire burn out past CHF while a steam-jacketed kettle does not?
> An electric wire fixes heat flux $q''_s$, so pushing past CHF forces a horizontal jump across unstable transition boiling to film boiling at $\Delta T_e > 1000^\circ\text{C}$. A steam-jacketed kettle fixes wall temperature $T_s$, so entering transition boiling simply reduces $q''_s$ safely without a runaway jump.

> [!question]- BCHXC2. Why does even $1\%$ noncondensable air in steam cut the condensation coefficient by over $50\%$?
> As steam condenses at the liquid film, noncondensable air accumulates in a stagnant blanket right next to the film, forcing incoming steam to diffuse through air and lowering the steam's local partial pressure and saturation temperature.

> [!question]- BCHXC3. Why do power-plant condensers mount tubes horizontally instead of vertically?
> Horizontal mounting lets condensate drain off after traveling only $\pi D/2$ instead of thickening along the full tube length $L$. For the same tube, $\bar h_{\text{horiz},1}/\bar h_{\text{vert}} = 0.773(L/D)^{1/4}$, which is typically $2$ to $3$ times higher.

> [!question]- BCHXC4. In a gas-to-liquid heat exchanger (such as a boiler economizer), which side should receive extended fins and why?
> Put fins on the gas (low-$h$) side. Because thermal resistances add in series, the smallest film coefficient creates the largest resistance ($1/h$) and controls $U$; finning the high-$h$ liquid side barely changes $U$.

> [!question]- BCHXC5. Why do engineers route the dirtier, more fouling-prone fluid through the tube side of a shell-and-tube exchanger?
> Straight tube bores are much easier to clean mechanically with brushes, rods, or hydro-blasting than the cramped, baffled outside surfaces of a tube bundle.

> [!question]- BCHXC6. What is the value of the multipass LMTD correction factor $F$ for a condenser or boiler, and why?
> $F = 1$ exactly, regardless of shell passes, tube passes, or cross-flow layout, because one fluid changes phase isothermally ($R = 0$ or $R \to \infty$) so flow direction does not change the temperature profile.

> [!question]- BCHXC7. When should you choose the $\varepsilon$-NTU method over the LMTD method?
> Use $\varepsilon$-NTU for rating problems where $U$, $A_s$, and inlet temperatures are known but outlet temperatures are unknown, avoiding the trial-and-error iteration that LMTD would require.

> [!question]- BCHXC8. At balanced capacity rates ($c = 1$), what is the maximum possible effectiveness of parallel flow vs. counterflow as $\text{NTU} \to \infty$?
> Parallel flow asymptotes at $50\%$ ($\varepsilon \le 0.50$) because both streams converge to the midpoint temperature $(T_{h,i} + T_{c,i})/2$, whereas counterflow can approach $100\%$ effectiveness.
