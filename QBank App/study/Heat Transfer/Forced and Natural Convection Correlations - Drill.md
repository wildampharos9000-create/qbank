---
type: drill-set
generated: drill_to_md
drill: ht-forced-and-natural-convection
area: Power and Industrial Plant Engineering (PIPE)
subject: Heat Transfer
semester: 3rd Year - 1st Semester
topic: "Forced and Natural Convection Correlations"
companion: "[[Forced and Natural Convection Correlations - Reviewer]]"
tags:
  - drill
---
# Forced and Natural Convection Correlations - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Forced and Natural Convection Correlations - Reviewer]].

## Formulas from memory

> [!question]- FNCF1. Newton's law of cooling and the wall-conduction definition of the convection coefficient $h$
> $$\dot{Q}_{\text{conv}} = h A_s (T_s - T_\infty), \qquad h = \frac{-k_f \left.(\partial T/\partial y)\right|_{y=0}}{T_s - T_\infty}$$ with $h$ in $\text{W/(m}^2\cdot\text{K)}$, $k_f$ the fluid thermal conductivity, and $A_s$ the wetted surface area ($\text{m}^2$).

> [!question]- FNCF2. Nusselt, Reynolds (general and circular-pipe mass-flow form), and Prandtl numbers
> $$Nu = \frac{h L_c}{k_f}, \qquad Re = \frac{\rho V L_c}{\mu} = \frac{V L_c}{\nu} = \frac{4\dot{m}}{\pi D \mu}, \qquad Pr = \frac{\nu}{\alpha} = \frac{\mu c_p}{k_f}$$

> [!question]- FNCF3. Grashof number, Rayleigh number, and ideal-gas volume expansion coefficient $\beta$
> $$Gr_L = \frac{g \beta |T_s - T_\infty| L_c^3}{\nu^2}, \qquad Ra_L = Gr_L Pr, \qquad \beta_{\text{ideal gas}} = \frac{1}{T_f}$$ where $T_f = (T_s + T_\infty)/2$ must be in Kelvin.

> [!question]- FNCF4. Chilton-Colburn (modified Reynolds) analogy for flat plates and internal pipes ($0.6 < Pr < 60$)
> $$j_H = St \cdot Pr^{2/3} = \frac{C_f}{2} = \frac{f}{8}, \qquad St = \frac{Nu}{Re \cdot Pr}$$ where $f = 4 C_f$ is the Darcy friction factor.

> [!question]- FNCF5. Average Nusselt correlations for an isothermal flat plate ($T_s = \text{const}$) in laminar, fully turbulent, and mixed flow ($Re_{cr} = 5 \times 10^5$)
> Laminar ($Re_L \le 5 \times 10^5$): $Nu_L = 0.664 Re_L^{1/2} Pr^{1/3}$. Fully turbulent: $Nu_L = 0.037 Re_L^{4/5} Pr^{1/3}$. Mixed ($5 \times 10^5 < Re_L \le 10^7$): $$Nu_L = \left(0.037 Re_L^{4/5} - 871\right) Pr^{1/3}$$ with properties at $T_f$.

> [!question]- FNCF6. Altitude pressure correction for the kinematic viscosity $\nu$ of an ideal gas
> $$\nu(P) = \frac{\nu_{1\text{ atm}}}{P\text{ (in atm)}}$$ because dynamic viscosity $\mu$ is nearly independent of pressure while density $\rho \propto P$.

> [!question]- FNCF7. Churchill-Bernstein all-range correlation for a circular cylinder in crossflow ($Re_D Pr > 0.2$)
> $$Nu_D = 0.3 + \frac{0.62 Re_D^{1/2} Pr^{1/3}}{\left[1 + (0.4/Pr)^{2/3}\right]^{1/4}} \left[1 + \left(\frac{Re_D}{282{,}000}\right)^{5/8}\right]^{4/5}$$ with all properties evaluated at film temperature $T_f$.

> [!question]- FNCF8. Whitaker correlation for a sphere in crossflow and its property temperature rule
> $$Nu_D = 2 + \left(0.4 Re_D^{1/2} + 0.06 Re_D^{2/3}\right) Pr^{0.4} \left(\frac{\mu_\infty}{\mu_s}\right)^{1/4}$$ Evaluate all properties ($k, \nu, Pr, \mu_\infty$) at freestream $T_\infty$, except $\mu_s$ at surface $T_s$.

> [!question]- FNCF9. Internal pipe energy balance, isothermal-wall exit temperature $T_e$, and LMTD heat transfer equation
> $$\dot{Q} = \dot{m} c_p (T_e - T_i) = h A_s \Delta T_{\ln}, \qquad T_e = T_s - (T_s - T_i) \exp\!\left(-\frac{h A_s}{\dot{m} c_p}\right)$$ where $\Delta T_{\ln} = (\Delta T_i - \Delta T_e)/\ln(\Delta T_i / \Delta T_e)$.

> [!question]- FNCF10. Fully developed laminar circular-tube Nusselt constants and Hausen developing-flow correlation ($T_s = \text{const}$)
> Fully developed: $Nu_D = 3.66$ ($T_s = \text{const}$) and $Nu_D = 4.36$ ($q''_s = \text{const}$). Developing laminar (Hausen): $$Nu_D = 3.66 + \frac{0.065\,Gz}{1 + 0.04\,Gz^{2/3}}, \qquad Gz = \frac{D}{L} Re_D Pr$$

> [!question]- FNCF11. Turbulent internal-flow correlations: Dittus-Boelter, Sieder-Tate, and Gnielinski (with Petukhov $f$)
> Dittus-Boelter: $Nu_D = 0.023 Re_D^{0.8} Pr^n$ ($n = 0.4$ heating, $0.3$ cooling). Sieder-Tate: $Nu_D = 0.027 Re_D^{0.8} Pr^{1/3} (\mu_b/\mu_s)^{0.14}$. Gnielinski: $$Nu_D = \frac{(f/8)(Re_D - 1000) Pr}{1 + 12.7(f/8)^{1/2}(Pr^{2/3} - 1)}, \quad f = (0.790\ln Re_D - 1.64)^{-2}$$

> [!question]- FNCF12. Natural convection correlations for horizontal plates ($L_c = A_s/p$), horizontal cylinders (Churchill-Chu), and the mixed-convection criterion
> Horizontal hot-up: $Nu = 0.54 Ra_L^{1/4}$ (lam) or $0.15 Ra_L^{1/3}$ (turb); hot-down: $0.27 Ra_L^{1/4}$. Horizontal cylinder: $$Nu_D = \left\{0.60 + \frac{0.387 Ra_D^{1/6}}{\left[1 + (0.559/Pr)^{9/16}\right]^{8/27}}\right\}^2$$ Mixed regime: $0.1 \le Gr_L / Re_L^2 \le 10$.


## Problems with fresh numbers

### FNCP1

Engine oil at $T_\infty = 65^\circ\text{C}$ flows at $V = 1.2\text{ m/s}$ over an isothermal flat plate of length $L = 3.5\text{ m}$ maintained at $T_s = 15^\circ\text{C}$. At the film temperature $T_f = 40^\circ\text{C}$, oil properties are $\rho = 876\text{ kg/m}^3$, $k = 0.1444\text{ W/(m}\cdot\text{K)}$, $\nu = 2.485 \times 10^{-4}\text{ m}^2/\text{s}$, and $Pr = 2962$.

> [!question]- Part 1. Find the plate Reynolds number $Re_L$ and the drag force per unit width $F_D/w$ in $\text{N/m}$.
> **Hint**
>
> $Re_L = VL/\nu$; since $Re_L \le 5 \times 10^5$, use $C_f = 1.328 / Re_L^{1/2}$ and $F_D/w = C_f L (\rho V^2 / 2)$.
>
> **Work**
>
> $Re_L = (1.2)(3.5)/(2.485 \times 10^{-4}) = 16,901$, $C_f = 1.328/\sqrt{16,901} = 0.01021$, $F_D/w = (0.01021)(3.5)(876)(1.2)^2 / 2 = 22.5\text{ N/m}$
>
> **Answer:** $Re_L = 16,901$; $F_D/w = 22.55$ N/m

> [!question]- Part 2. Find the average convection coefficient $h$ in $\text{W/(m}^2\cdot\text{K)}$ and the heat transfer rate per unit width $\dot{Q}/w$ in $\text{kW/m}$.
> **Hint**
>
> $Nu_L = 0.664 Re_L^{1/2} Pr^{1/3}$, $h = Nu_L k / L$, and $\dot{Q}/w = h L (T_\infty - T_s)$.
>
> **Work**
>
> $Nu_L = 0.664(16,901)^{1/2}(2962)^{1/3} = 1,239.7$, $h = (1,239.7)(0.1444)/3.5 = 51.15\text{ W/(m}^2\cdot\text{K)}$, $\dot{Q}/w = (51.15)(3.5)(50)/1000 = 8.95\text{ kW/m}$
>
> **Answer:** $h = 51.15$ W/(m^2*K); $Q/w = 8.951$ kW/m

### FNCP2

At a high-altitude site where $P_{\text{atm}} = 92.0\text{ kPa}$, air at $T_\infty = 10^\circ\text{C}$ blows at $V = 10.0\text{ m/s}$ parallel to the $L = 8.0\text{ m}$ length of a $1.8\text{ m} \times 8.0\text{ m}$ hot plate at $T_s = 150^\circ\text{C}$. At $T_f = 80^\circ\text{C}$ and $1\text{ atm}$, air properties are $k = 0.02953\text{ W/(m}\cdot\text{K)}$, $Pr = 0.7154$, and $\nu_{1\text{ atm}} = 2.097 \times 10^{-5}\text{ m}^2/\text{s}$.

> [!question]- Part 1. Find the altitude-corrected kinematic viscosity $\nu$ (in $10^{-5}\text{ m}^2/\text{s}$) and the Reynolds number $Re_L$ (in $10^6$).
> **Hint**
>
> $P_{\text{atm}} = P_{\text{kPa}} / 101.325$, $\nu = \nu_{1\text{ atm}} / P_{\text{atm}}$, and $Re_L = VL/\nu$.
>
> **Work**
>
> $P = 92.0/101.325 = 0.9080\text{ atm}$, $\nu = 2.097 \times 10^{-5}/0.9080 = 2.310 \times 10^{-5}\text{ m}^2/\text{s}$, $Re_L = (10.0)(8.0)/\nu = 3,463,879$
>
> **Answer:** $nu = 2.310$ x10^-5 m^2/s; $Re_L = 3.464$ x10^6

> [!question]- Part 2. Using the mixed laminar-turbulent flat-plate correlation, find $h$ in $\text{W/(m}^2\cdot\text{K)}$ and total heat transfer rate $\dot{Q}$ in $\text{kW}$.
> **Hint**
>
> $Nu_L = (0.037 Re_L^{0.8} - 871) Pr^{1/3}$, $h = Nu_L k / L$, and $\dot{Q} = h (w L)(T_s - T_\infty)$.
>
> **Work**
>
> $Nu_L = [0.037(3,463,879)^{0.8} - 871](0.7154)^{1/3} = 4,862.2$, $h = (4,862.2)(0.02953)/8.0 = 17.95\text{ W/(m}^2\cdot\text{K)}$, $\dot{Q} = (17.95)(14.40)(140)/1000 = 36.18\text{ kW}$
>
> **Answer:** $h = 17.95$ W/(m^2*K); $Q = 36.18$ kW

### FNCP3

A long bare steam pipe of outer diameter $D = 12\text{ cm}$ and surface temperature $T_s = 90^\circ\text{C}$ is exposed to a crosswind at $T_\infty = 30^\circ\text{C}$ blowing at $V = 6.0\text{ m/s}$. At the film temperature $T_f = 60^\circ\text{C}$ and $1\text{ atm}$, air properties are $k = 0.02808\text{ W/(m}\cdot\text{K)}$, $\nu = 1.896 \times 10^{-5}\text{ m}^2/\text{s}$, and $Pr = 0.7202$.

> [!question]- Part 1. Find the Reynolds number $Re_D$ and the Churchill-Bernstein Nusselt number $Nu_D$.
> **Hint**
>
> $Re_D = VD/\nu$, then plug into $Nu_D = 0.3 + \frac{0.62 Re_D^{1/2} Pr^{1/3}}{[1+(0.4/Pr)^{2/3}]^{1/4}}[1+(Re_D/282{,}000)^{5/8}]^{4/5}$.
>
> **Work**
>
> $Re_D = (6.0)(0.12)/(1.896 \times 10^{-5}) = 37,975$, $Nu_D = 116.7$
>
> **Answer:** $Re_D = 37,975$; $Nu_D = 116.7$

> [!question]- Part 2. Find the convection coefficient $h$ in $\text{W/(m}^2\cdot\text{K)}$ and the heat loss per meter of pipe $\dot{Q}/L$ in $\text{W/m}$.
> **Hint**
>
> $h = Nu_D k / D$ and $\dot{Q}/L = h (\pi D)(T_s - T_\infty)$.
>
> **Work**
>
> $h = (116.7)(0.02808)/0.12 = 27.30\text{ W/(m}^2\cdot\text{K)}$, $\dot{Q}/L = (27.30)(\pi \cdot 0.12)(60) = 618\text{ W/m}$
>
> **Answer:** $h = 27.30$ W/(m^2*K); $Q/L = 617.6$ W/m

### FNCP4

Water ($c_p = 4{,}187\text{ J/(kg}\cdot\text{K)}$) enters a $D = 2.0\text{ cm}$ ID copper tube at $T_i = 20^\circ\text{C}$ with a mass flow rate of $\dot{m} = 0.55\text{ kg/s}$ and is heated to $T_e = 95^\circ\text{C}$ by condensing steam that keeps the tube wall isothermal at $T_s = 125^\circ\text{C}$. Take the average internal convection coefficient as $h = 900\text{ W/(m}^2\cdot\text{K)}$.

> [!question]- Part 1. Find the required heat transfer rate $\dot{Q}$ in $\text{kW}$ and the logarithmic mean temperature difference $\Delta T_{\ln}$ in $^\circ\text{C}$.
> **Hint**
>
> $\dot{Q} = \dot{m} c_p (T_e - T_i)$ and $\Delta T_{\ln} = (\Delta T_i - \Delta T_e)/\ln(\Delta T_i / \Delta T_e)$.
>
> **Work**
>
> $\dot{Q} = (0.55)(4187)(95 - 20)/1000 = 172.71\text{ kW}$, $\Delta T_i = 105^\circ\text{C}$, $\Delta T_e = 30^\circ\text{C}$, $\Delta T_{\ln} = (105 - 30)/\ln(105/30) = 59.87^\circ\text{C}$
>
> **Answer:** $Q = 172.71$ kW; $dT_ln = 59.87$ deg C

> [!question]- Part 2. Find the required tube length $L$ in $\text{m}$.
> **Hint**
>
> $A_s = \dot{Q} / (h \Delta T_{\ln})$ and $L = A_s / (\pi D)$.
>
> **Work**
>
> $A_s = (172.71 \times 10^3)/[(900)(59.87)] = 3.205\text{ m}^2$, $L = 3.205/(\pi \cdot 0.020) = 51.0\text{ m}$
>
> **Answer:** $L = 51.02$ m

### FNCP5

Water flows at $\dot{V} = 18\text{ L/min}$ through a smooth $D = 2.5\text{ cm}$ ID, $L = 7.0\text{ m}$ long tube with uniform electric heating ($q''_s = \text{const}$), entering at $T_i = 10^\circ\text{C}$ and leaving at $T_e = 70^\circ\text{C}$. At the bulk mean temperature $T_b = 40^\circ\text{C}$, water properties are $\rho = 992.1\text{ kg/m}^3$, $c_p = 4{,}179\text{ J/(kg}\cdot\text{K)}$, $k = 0.631\text{ W/(m}\cdot\text{K)}$, $\nu = 0.658 \times 10^{-6}\text{ m}^2/\text{s}$, and $Pr = 4.32$.

> [!question]- Part 1. Find the required heater power $\dot{Q}$ in $\text{kW}$ and the surface heat flux $q''_s$ in $\text{kW/m}^2$.
> **Hint**
>
> $\dot{m} = \rho \dot{V}$, $\dot{Q} = \dot{m} c_p (T_e - T_i)$, and $q''_s = \dot{Q} / (\pi D L)$.
>
> **Work**
>
> $\dot{m} = (992.1)(18/60000) = 0.2976\text{ kg/s}$, $\dot{Q} = (0.2976)(4179)(60)/1000 = 74.63\text{ kW}$, $A_s = \pi(0.025)(7.0) = 0.5498\text{ m}^2$, $q''_s = 74.63/0.5498 = 135.74\text{ kW/m}^2$
>
> **Answer:** $Q = 74.63$ kW; $q''_s = 135.74$ kW/m^2

> [!question]- Part 2. Using Dittus-Boelter for heating ($n = 0.4$), find the convection coefficient $h$ in $\text{W/(m}^2\cdot\text{K)}$ and the inner wall temperature at the exit $T_{s,\text{exit}}$ in $^\circ\text{C}$.
> **Hint**
>
> $Re_D = V_{\text{avg}} D / \nu$, $Nu_D = 0.023 Re_D^{0.8} Pr^{0.4}$, $h = Nu_D k / D$, and $T_{s,\text{exit}} = T_e + q''_s / h$.
>
> **Work**
>
> $Re_D = 23,220$, $Nu_D = 0.023(23,220)^{0.8}(4.32)^{0.4} = 128.4$, $h = (128.4)(0.631)/0.025 = 3,241\text{ W/(m}^2\cdot\text{K)}$, $T_{s,\text{exit}} = 70 + (135.74 \times 10^3)/3,241 = 111.9^\circ\text{C}$
>
> **Answer:** $h = 3,241$ W/(m^2*K); $T_{s,exit} = 111.9$ deg C

### FNCP6

Engine oil at bulk temperature $T_b = 40^\circ\text{C}$ ($k = 0.1444\text{ W/(m}\cdot\text{K)}$, $\mu = 0.2177\text{ kg/(m}\cdot\text{s)}$, $Pr = 2962$) flows at $\dot{m} = 0.04\text{ kg/s}$ through a $D = 1.9\text{ cm}$ ID, $L = 6.0\text{ m}$ long circular tube held at constant wall temperature ($T_s = \text{const}$).

> [!question]- Part 1. Find the pipe Reynolds number $Re_D$ and the Graetz number $Gz$.
> **Hint**
>
> $Re_D = 4\dot{m}/(\pi D \mu)$ and $Gz = (D/L) Re_D Pr$.
>
> **Work**
>
> $Re_D = 4(0.04)/[\pi(0.019)(0.2177)] = 12.31$, $Gz = (0.019/6.0)(12.31)(2962) = 115.5$
>
> **Answer:** $Re_D = 12.31$; $Gz = 115.5$

> [!question]- Part 2. Find the fully developed laminar coefficient $h_{\text{fd}}$ and the Hausen developing-flow coefficient $h_{\text{dev}}$, both in $\text{W/(m}^2\cdot\text{K)}$.
> **Hint**
>
> $h_{\text{fd}} = 3.66 k / D$ and $Nu_{\text{dev}} = 3.66 + \frac{0.065 Gz}{1 + 0.04 Gz^{2/3}}$.
>
> **Work**
>
> $h_{\text{fd}} = 3.66(0.1444)/0.019 = 27.8\text{ W/(m}^2\cdot\text{K)}$, $Nu_{\text{dev}} = 3.66 + 0.065(115.5)/[1 + 0.04(115.5)^{2/3}] = 7.51$, $h_{\text{dev}} = (7.51)(0.1444)/0.019 = 57.1\text{ W/(m}^2\cdot\text{K)}$
>
> **Answer:** $h_fd = 27.82$ W/(m^2*K); $h_dev = 57.09$ W/(m^2*K)

### FNCP7

A horizontal hot-water pipe of length $L = 10.0\text{ m}$, outer diameter $D = 12\text{ cm}$, surface temperature $T_s = 70^\circ\text{C}$, and emissivity $\varepsilon = 0.85$ sits in a large room whose air and walls are at $T_\infty = 20^\circ\text{C}$. At the film temperature $T_f = 45^\circ\text{C} = 318.15\text{ K}$, air properties are $k = 0.02699\text{ W/(m}\cdot\text{K)}$, $\nu = 1.749 \times 10^{-5}\text{ m}^2/\text{s}$, and $Pr = 0.7241$ (use $g = 9.81\text{ m/s}^2$, $\sigma = 5.67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$).

> [!question]- Part 1. Find the Rayleigh number $Ra_D$ (in $10^6$) and the Churchill-Chu natural convection coefficient $h$ in $\text{W/(m}^2\cdot\text{K)}$.
> **Hint**
>
> $\beta = 1/318.15\text{ K}^{-1}$, $Ra_D = [g \beta (T_s - T_\infty) D^3 / \nu^2] Pr$, and $Nu_D = \{0.60 + 0.387 Ra_D^{1/6} / [1 + (0.559/Pr)^{9/16}]^{8/27}\}^2$.
>
> **Work**
>
> $Ra_D = 6.306 \times 10^6$, $Nu_D = 24.74$, $h = (24.74)(0.02699)/0.12 = 5.56\text{ W/(m}^2\cdot\text{K)}$
>
> **Answer:** $Ra_D = 6.306$ x10^6; $h = 5.564$ W/(m^2*K)

> [!question]- Part 2. Find the natural convection heat loss $\dot{Q}_{\text{nat}}$, the radiation heat loss $\dot{Q}_{\text{rad}}$, and the total heat loss $\dot{Q}_{\text{total}}$, all in $\text{W}$.
> **Hint**
>
> $A_s = \pi D L$, $\dot{Q}_{\text{nat}} = h A_s (T_s - T_\infty)$, $\dot{Q}_{\text{rad}} = \varepsilon \sigma A_s (T_{s,\text{K}}^4 - T_{\infty,\text{K}}^4)$, and $\dot{Q}_{\text{total}} = \dot{Q}_{\text{nat}} + \dot{Q}_{\text{rad}}$.
>
> **Work**
>
> $A_s = 3.770\text{ m}^2$, $\dot{Q}_{\text{nat}} = 1,048.7\text{ W}$, $\dot{Q}_{\text{rad}} = 1,177.4\text{ W}$, $\dot{Q}_{\text{total}} = 2,226.1\text{ W}$
>
> **Answer:** $Q_nat = 1,048.7$ W; $Q_rad = 1,177.4$ W; $Q_total = 2,226.1$ W


## Terms

> [!question]- FNCT1. Convection
> Heat transfer between a solid surface and an adjacent moving liquid or gas, combining molecular conduction across the stationary wall layer with bulk fluid advection.

> [!question]- FNCT2. No-slip condition (in convection heat transfer)
> The fluid layer directly touching a solid wall has zero velocity relative to the wall, so heat must cross the wall-fluid interface strictly by pure conduction ($q''_s = -k_f \partial T/\partial y|_{y=0}$).

> [!question]- FNCT3. Convection heat transfer coefficient ($h$)
> Ratio of wall heat flux to surface-to-fluid temperature difference ($\text{W/(m}^2\cdot\text{K)}$); it is not a fluid property, because it depends on geometry, roughness, flow regime, and fluid properties.

> [!question]- FNCT4. Nusselt number ($Nu$) vs. Biot number ($Bi$)
> $Nu = h L_c / k_f$ uses the fluid thermal conductivity and compares convection to pure conduction across a fluid layer ($Nu = 1$ is pure conduction); $Bi = h L_c / k_s$ uses the solid thermal conductivity to compare internal conduction resistance to external convection resistance.

> [!question]- FNCT5. Prandtl number ($Pr$)
> Dimensionless fluid property $Pr = \nu / \alpha = \mu c_p / k_f$ measuring momentum diffusivity divided by thermal diffusivity, linking velocity and thermal boundary-layer thicknesses ($\delta / \delta_t \approx Pr^{1/3}$).

> [!question]- FNCT6. Film temperature ($T_f$) vs. bulk mean temperature ($T_b$)
> $T_f = (T_s + T_\infty)/2$ is the reference temperature for external forced and natural convection properties; $T_b = (T_i + T_e)/2$ is the reference temperature for internal pipe and duct flow.

> [!question]- FNCT7. Hydrodynamic ($L_h$) and thermal ($L_t$) entry lengths
> Distance from a pipe inlet until the velocity and dimensionless temperature profiles stop changing and $h_x$ settles to its constant fully developed value $h_{\text{fd}}$ ($L_{h,\text{turb}} \approx L_{t,\text{turb}} \approx 10D$; $L_{t,\text{lam}} \approx 0.05 Re_D Pr D$).

> [!question]- FNCT8. Boussinesq approximation
> Natural-convection simplification that treats fluid density as constant everywhere except in the gravitational buoyancy term, where $\rho_\infty - \rho = \rho \beta (T - T_\infty)$.

> [!question]- FNCT9. Volume expansion coefficient ($\beta$)
> Fluid property $\beta = -(1/\rho)(\partial \rho / \partial T)_P$ in $\text{K}^{-1}$ measuring relative density change per degree of temperature rise; for an ideal gas, $\beta = 1/T$ with $T$ in Kelvin.

> [!question]- FNCT10. Richardson number ($\text{Ri} = Gr_L / Re_L^2$)
> Ratio of buoyancy forces to inertial forces that classifies forced ($< 0.1$), mixed ($0.1\text{ to }10$), and natural ($> 10$) convection regimes.


## Theory check

> [!question]- FNCC1. If fluid viscosity increases while flow speed and geometry stay fixed, how does the convection coefficient $h$ change?
> $h$ decreases. Higher viscosity lowers $Re$ (and lowers $Gr \propto 1/\nu^2$ even more strongly), reducing $Nu$ and thickening the boundary layer.

> [!question]- FNCC2. Rank liquid sodium ($Pr \approx 0.005$), air ($Pr \approx 0.71$), and engine oil ($Pr \approx 3000$) from largest to smallest thermal-to-velocity boundary-layer ratio ($\delta_t / \delta$).
> Liquid sodium ($\delta_t \gg \delta$) $>$ air ($\delta_t \approx \delta$) $>$ engine oil ($\delta_t \ll \delta$), because $\delta_t / \delta \approx Pr^{-1/3}$.

> [!question]- FNCC3. In laminar flow over an isothermal flat plate of length $L$, how does the average convection coefficient $h_{\text{avg}}$ compare to the local value $h_L$ at the trailing edge?
> $h_{\text{avg}} = 2 h_L$, because $h_x \propto x^{-1/2}$ and integrating from $0$ to $L$ doubles the trailing-edge value.

> [!question]- FNCC4. Hot water at $90^\circ\text{C}$ flows turbulently inside a chilled condenser tube whose inner wall is at $30^\circ\text{C}$. Which Prandtl exponent $n$ applies in Dittus-Boelter, and why?
> Use $n = 0.3$, because the fluid inside the tube is being cooled ($T_s < T_b$). Use $n = 0.4$ only when the fluid is being heated ($T_s > T_b$).

> [!question]- FNCC5. In fully developed laminar flow inside an isothermal circular tube, what happens to $h$ if the tube diameter $D$ is cut in half?
> $h$ doubles. Because $Nu_D = 3.66$ is constant regardless of $Re_D$, $h = 3.66 k_f / D \propto 1/D$.

> [!question]- FNCC6. Why does a heated horizontal plate facing upward lose roughly twice as much heat by natural convection as the same plate facing downward?
> On a hot-up plate, buoyant warm plumes rise freely off the surface while cool air sweeps in from the edges; on a hot-down plate, the plate blocks rising warm fluid so it must creep horizontally to the edges before escaping.

> [!question]- FNCC7. Why is the turbulent natural convection coefficient $h$ independent of the characteristic length $L_c$?
> In turbulent natural convection, $Nu = C Ra_L^{1/3}$ where $Ra_L \propto L_c^3$, so $Nu \propto L_c$. Dividing by $L_c$ in $h = Nu\,k_f / L_c$ cancels $L_c$ completely.

> [!question]- FNCC8. Why does widening the air gap of a vertical double-pane window stop reducing heat loss beyond roughly $1.5\text{ cm}$, and why must radiation be checked in still-air natural convection?
> Widening the gap raises $Ra_L \propto L^3$ and triggers cellular convection rolls inside the cavity that raise $k_{\text{eff}} = k\,Nu$. In still room air, $h_{\text{rad}} \approx 4\text{ to }6\text{ W/(m}^2\cdot\text{K)}$ is comparable to $h_{\text{nat}}$, so omitting radiation can cut total heat loss in half.
