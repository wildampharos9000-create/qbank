---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Heat Transfer
topic: "Conduction"
drill: ht-conduction-convection-radiation-and
board-subject: PIPE
tags:
  - heat-transfer
  - reviewer
  - conduction
  - convection
  - radiation
  - heat-exchangers
---

# Conduction, Convection, Radiation and Heat Exchangers - Reviewer

> [!abstract] What this lesson asks for
> - Steady conduction through plane walls, composite walls with surface films, and insulated pipes.
> - Convection rate equations, stream energy balances, and the four dimensionless groups ($N_{\text{Re}}$, $N_{\text{Pr}}$, $N_{\text{Nu}}$, $N_{\text{Gr}}$).
> - Stefan-Boltzmann radiation and parallel convection plus radiation from a hot surface.
> - Heat exchanger sizing and water-flow problems using LMTD, AMTD, $Q = UA\Delta t_m$, stream energy balances, and effectiveness-NTU.

Full treatment, derivations and every worked step: [[Conduction, Convection, Radiation and Heat Exchangers]].

## 1. Terms

- **Conduction**: Heat transfer by molecular interaction through bodies in contact.
- **Thermal conductivity ($k$)**: Heat conducted per unit area and unit temperature gradient (W/m·K). Metals conduct best (copper $\approx 390$, steel $45$ to $60$), then non-metallic solids (brick $0.6$ to $1.2$, glass $\approx 1$), liquids (water $\approx 0.6$), and gases (still air $\approx 0.026$; magnesia insulation $0.03$ to $0.07$).
- **Thermal resistance ($R$)**: Ratio $\Delta t / Q$. Resistances in series add, and the largest resistance takes the largest temperature drop.
- **Overall conductance ($U$)**: Combined coefficient across wall layers and surface films in series (W/m²·K). On a pipe, always state whether $U$ uses inside area $A_i$ or outside area $A_o$.
- **Critical radius ($r_c$)**: Outer radius giving maximum heat loss from a cylinder ($r_c = k_{\text{ins}}/h_o$). For steam-pipe insulation, $r_c$ is a few millimetres, so real pipe insulation always cuts heat loss.
- **Convection**: Heat carried by fluid motion. **Free (natural)** convection is driven by density differences; **forced** convection is driven by a pump or fan.
- **Dimensionless groups**:
  - **Reynolds ($N_{\text{Re}}$)**: Inertia to viscous force; pipe flow is laminar below $2300$ and fully turbulent above $10,000$.
  - **Prandtl ($N_{\text{Pr}}$)**: Momentum diffusivity to thermal diffusivity.
  - **Nusselt ($N_{\text{Nu}}$)**: Convection to conduction across the fluid layer.
  - **Grashof ($N_{\text{Gr}}$)**: Buoyancy to viscous force; governs free convection.
- **Radiation**: Electromagnetic wave transfer needing no medium; any body above $0\ \text{K}$ radiates.
- **Radiation laws**: A **black body** absorbs all radiation ($a = 1$, $r = 0$). For any body, $a + r + t = 1$. **Kirchhoff's law**: at thermal equilibrium, emissive power divided by absorptivity is identical for all bodies at the same temperature. **Planck's law**: emitted radiation quantity and spectrum depend on absolute temperature and material.
- **Heat exchanger types**: **Condenser** (hot fluid at constant $t_{\text{sat}}$), **boiler** (cold fluid at constant $t_{\text{sat}}$), **parallel flow** (streams move the same way), **counterflow** (opposite directions; largest mean $\Delta t$, cold outlet can exceed hot outlet), and **cross-flow** (streams cross at an angle).

## 2. Formulas

### Conduction and resistance networks

$$Q = \frac{kA(t_1 - t_2)}{x} \qquad R_{\text{plane}} = \frac{x}{kA} \qquad R_{\text{film}} = \frac{1}{hA}$$

$$Q = \frac{A(t_i - t_o)}{\dfrac{1}{h_i} + \sum\dfrac{x}{k} + \dfrac{1}{h_o}} = UA(t_i - t_o) \qquad U = \frac{1}{\dfrac{1}{h_i} + \sum\dfrac{x}{k} + \dfrac{1}{h_o}}$$

![[ht-01-composite-wall-network.png|420]]
*Composite wall with two film resistances (ALCO No. 10): the gas films take most of the temperature drop.*

Cylindrical wall and composite pipe ($A_i = 2\pi r_1 L$, $A_o = 2\pi r_{\text{outer}}L$):

$$Q = \frac{2\pi kL(t_1 - t_2)}{\ln(r_2/r_1)} \qquad Q = \frac{t_i - t_o}{\dfrac{1}{A_i h_i} + \sum\dfrac{\ln(r_{j+1}/r_j)}{2\pi k_j L} + \dfrac{1}{A_o h_o}}$$

$$U_i A_i = U_o A_o \qquad r_c = \frac{k_{\text{ins}}}{h_o}$$

![[ht-02-insulated-pipe.png|420]]
*Insulated steam line (ALCO No. 20): insulation resistance and outside air film in series.*

### Convection

$$Q = hA(t_s - t_\infty) \qquad Q = \dot{m}c_p\Delta t \qquad Q = \dot{m}h_{fg}\ \text{(phase change)}$$

$$N_{\text{Re}} = \frac{VD}{\nu} = \frac{\rho VD}{\mu} \qquad N_{\text{Pr}} = \frac{\mu c_p}{k} \qquad N_{\text{Nu}} = \frac{hD}{k} \qquad N_{\text{Gr}} = \frac{D^3\rho^2\beta g\Delta t}{\mu^2}$$

Turbulent pipe flow (Dittus-Boelter, $N_{\text{Re}} > 10,000$, $0.6 < N_{\text{Pr}} < 160$):

$$N_{\text{Nu}} = 0.023 N_{\text{Re}}^{0.8} N_{\text{Pr}}^{n} \qquad (n = 0.4\ \text{heated},\ 0.3\ \text{cooled})$$

### Radiation and combined loss

$$Q_r = \varepsilon\sigma A(T_1^4 - T_2^4) \qquad \sigma = 5.67 \times 10^{-8}\ \text{W/m}^2\text{K}^4$$

Board constant: ALCO writes $Q_r = 20,408.4 \times 10^{-8} A\varepsilon(T_1^4 - T_2^4)$ in J/hr ($\sigma = 5.669 \times 10^{-8}\ \text{W/m}^2\text{K}^4$, a 0.02% difference). Always use $T$ in K.

Parallel convection and radiation ($t_\infty = t_{\text{sur}}$):

$$Q = h_c A(t_s - t_\infty) + \varepsilon\sigma A(T_s^4 - T_{\text{sur}}^4) = (h_c + h_r)A(t_s - t_\infty)$$

$$h_r = \varepsilon\sigma(T_s^2 + T_{\text{sur}}^2)(T_s + T_{\text{sur}})$$

![[ht-05-convection-radiation-parallel.png|420]]
*Bare steam pipe in room air (ALCO No. 11): convection and radiation act in parallel, so their heat flows add.*

### Heat exchangers

$$Q = UA\Delta t_m = \dot{m}_h c_{p,h}(t_{h,\text{in}} - t_{h,\text{out}}) = \dot{m}_c c_{p,c}(t_{c,\text{out}} - t_{c,\text{in}})$$

$$\text{LMTD} = \frac{\Delta t_A - \Delta t_B}{\ln(\Delta t_A/\Delta t_B)} \qquad \text{AMTD} = \frac{\Delta t_A + \Delta t_B}{2}$$

- Counterflow: $\Delta t_A = t_{h,\text{out}} - t_{c,\text{in}}$, $\Delta t_B = t_{h,\text{in}} - t_{c,\text{out}}$.
- Parallel flow: $\Delta t_A = t_{h,\text{in}} - t_{c,\text{in}}$, $\Delta t_B = t_{h,\text{out}} - t_{c,\text{out}}$.
- Condenser: $\Delta t_A = t_{\text{sat}} - t_{c,\text{in}}$, $\Delta t_B = t_{\text{sat}} - t_{c,\text{out}}$.
- Equal end differences: $\Delta t_m = \Delta t_A = \Delta t_B$.
- Refrigeration ton: $1\ \text{TR} = 3.516\ \text{kW}$.

![[ht-03-exchanger-temperature-profiles.png|420]]
*Temperature profiles for parallel flow, counterflow, and a steam condenser.*

![[ht-04-lmtd-vs-amtd.png|420]]
*Ratio LMTD/AMTD against end-difference ratio: within 4% when the ratio stays below 2.*

Effectiveness-NTU ($C = \dot{m}c_p$, $C_r = C_{\min}/C_{\max}$):

$$\varepsilon = \frac{Q}{C_{\min}(t_{h,\text{in}} - t_{c,\text{in}})} \qquad \text{NTU} = \frac{UA}{C_{\min}}$$

- Counterflow: $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1-C_r)}}{1 - C_r e^{-\text{NTU}(1-C_r)}}$, or $\dfrac{\text{NTU}}{1+\text{NTU}}$ when $C_r = 1$.
- Parallel flow: $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1+C_r)}}{1+C_r}$. Condenser/boiler ($C_r = 0$): $\varepsilon = 1 - e^{-\text{NTU}}$.

## 3. Worked answers

### 1. Maximum wall thickness (ALCO No. 10)

Given: $t_h=1145\ ^\circ\text{C}$, $t_c=45\ ^\circ\text{C}$, $t_{w,\max}=545\ ^\circ\text{C}$, $h_1=230$, $h_2=290\ \text{W/m}^2\text{K}$, $k=115\ \text{W/m}\cdot\text{K}$.

- $q = 230(1145-545) = 138,000\ \text{W/m}^2$
- $R_{\text{tot}}'' = (1145-45)/138,000 = 0.007971\ \text{m}^2\text{K/W}$
- $x/115 = 0.007971 - 1/230 - 1/290 = 0.000175\ \text{m}^2\text{K/W}$
- $x = 115(0.000175) = 0.0201\ \text{m} = \boxed{20.1\ \text{mm}}$

### 2. Furnace inner wall temperature (ALCO No. 19)

Given: $x=0.15\ \text{m}$, $k=1.2\ \text{W/m}\cdot\text{K}$, $\varepsilon=0.8$, $t_o=100\ ^\circ\text{C}$ ($373\ \text{K}$), $t_\infty=25\ ^\circ\text{C}$ ($298\ \text{K}$), $h=20\ \text{W/m}^2\text{K}$, $\sigma=5.669\times10^{-8}\ \text{W/m}^2\text{K}^4$.

- $q_c = 20(100-25) = 1500.0\ \text{W/m}^2$
- $q_r = 0.8(5.669\times10^{-8})(373^4-298^4) = 520.2\ \text{W/m}^2$
- $q = 1500.0 + 520.2 = 2020.2\ \text{W/m}^2$
- $t_i = 100 + 2020.2(0.15)/1.2 = \boxed{352.5\ ^\circ\text{C}}$

### 3. Steam quality in an insulated pipe (ALCO No. 20)

Given: $2.05\ \text{MPa}$ saturated steam ($t_{\text{sat}}=213.67\ ^\circ\text{C}$, $h_f=914.52$, $h_{fg}=1885.5$, $h_g=2800.0\ \text{kJ/kg}$), $\dot{m}=0.125\ \text{kg/s}$, $r_1=0.0505\ \text{m}$, $r_2=0.1013\ \text{m}$, $L=152\ \text{m}$, $k=0.069\ \text{W/m}\cdot\text{K}$, $t_{\text{air}}=22\ ^\circ\text{C}$, $h_o=9.36\ \text{W/m}^2\text{K}$.[^1]

- $A_o = 2\pi(0.1013)(152) = 96.75\ \text{m}^2$
- $R_{\text{ins}} = \ln(0.1013/0.0505)/[2\pi(0.069)(152)] = 0.010563\ \text{K/W}$
- $R_{\text{air}} = 1/[96.75(9.36)] = 0.001104\ \text{K/W}$
- $Q = (213.67-22)/(0.010563+0.001104) = 16,427\ \text{W} = 16.427\ \text{kW}$
- $h_2 = 2800.0 - 16.427/0.125 = 2668.6\ \text{kJ/kg}$
- $x = (2668.6-914.52)/1885.5 = \boxed{0.930\ (93.0\%)}$

### 4. Bare steam pipe heat loss per metre (ALCO No. 11)

Given: $D=0.070\ \text{m}$, $t_s=200\ ^\circ\text{C}$ ($473\ \text{K}$), $t_\infty=25\ ^\circ\text{C}$ ($298\ \text{K}$), $\varepsilon=0.80$, $h_c=15\ \text{W/m}^2\text{K}$.[^2]

- $Q_c/L = 15\pi(0.070)(175) = 577.3\ \text{W/m}$
- $Q_r/L = 0.80(5.669\times10^{-8})\pi(0.070)(473^4-298^4) = 420.6\ \text{W/m}$
- $Q/L = 577.3 + 420.6 = \boxed{997.8\ \text{W/m}}$

### 5. Counterflow oil heater area (ALCO No. 14)

Given: Oil $100\ \text{kg/min}$ ($c_p=2.5\ \text{kJ/kg}\cdot\text{K}$), $35$ to $100\ ^\circ\text{C}$; gas $250\ \text{kg/min}$ ($c_p=1.0\ \text{kJ/kg}\cdot\text{K}$) in at $200\ ^\circ\text{C}$; $U=0.075\ \text{kW/m}^2\text{K}$.

- $Q = (100/60)(2.5)(100-35) = 270.83\ \text{kW}$
- $t_{g,\text{out}} = 200 - 270.83/[(250/60)(1.0)] = 135.0\ ^\circ\text{C}$
- $\Delta t_A = 135.0-35 = 100\ ^\circ\text{C}$, $\Delta t_B = 200-100 = 100\ ^\circ\text{C} \implies \Delta t_m = 100\ ^\circ\text{C}$
- $A = 270.83/[0.075(100)] = \boxed{36.11\ \text{m}^2}$

### 6. Surface condenser LMTD and sea water flow (ALCO Nos. 15 and 16)

Given: $196,000\ \text{kg/h}$ steam at $702\ \text{mm Hg}$ vacuum, $950\ \text{Btu/lb}$ ($2209.7\ \text{kJ/kg}$); sea water ($c_p=3.894\ \text{kJ/kg}\cdot\text{K}$, $\text{SG}=1.03$) from $29.5$ to $37.5\ ^\circ\text{C}$.[^3]

- $p = 101.325 - (702/760)(101.325) = 7.733\ \text{kPa} \implies t_{\text{sat}} = 40.87\ ^\circ\text{C}$
- $\Delta t_A = 40.87-29.5 = 11.37\ ^\circ\text{C}$, $\Delta t_B = 40.87-37.5 = 3.37\ ^\circ\text{C}$
- $\text{LMTD} = (11.37-3.37)/\ln(11.37/3.37) = 6.58\ ^\circ\text{C} = 6.58(1.8) = \boxed{11.84\ ^\circ\text{F}}$
- $Q = 196,000(2209.7)/3600 = 120,306\ \text{kW}$
- $\dot{m}_{\text{sw}} = 120,306/[3.894(8.0)] = 3862\ \text{kg/s} = 13.90\times10^6\ \text{kg/h}$
- $\dot{V}_{\text{sw}} = 13.90\times10^6/1030 = \boxed{13,499\ \text{m}^3\text{/h}}$

## 4. Traps

- **Temperature difference in $^\circ\text{F}$**: Convert $\Delta t$ with $5/9$ (or $1.8$ going to $^\circ\text{F}$) only; never apply the $32$ offset to a difference.
- **Kelvin in radiation**: Conduction and convection accept $^\circ\text{C}$ differences, but $T_1^4 - T_2^4$ requires kelvin.
- **LMTD versus AMTD**: Check which mean is asked; AMTD is always equal to or larger than LMTD.[^4]
- **Wrong end pairing**: In counterflow, pair hot outlet with cold inlet and hot inlet with cold outlet.
- **Equal end differences**: When $\Delta t_A = \Delta t_B$, the log formula gives $0/0$; use $\Delta t_A$ directly.
- **Vacuum in condensers**: Convert vacuum to absolute pressure ($p = p_{\text{atm}} - p_{\text{vac}}$) before reading $t_{\text{sat}}$.
- **Per metre versus per square metre**: Pipe loss is W/m; wall heat flux is W/m².
- **Dynamic versus kinematic viscosity**: $\nu = \mu/\rho$; never swap $\mu$ (Pa·s) for $\nu$ (m²/s) in $N_{\text{Re}}$.[^5]
- **Thin resistance differences**: Subtracting nearly equal resistances (Example 1) requires at least four significant figures.
- **Mass flow units**: Convert kg/min or kg/h to kg/s before pairing with W or kW.
- **Steam quality along a pipe**: Subtract $Q/\dot{m}$ from enthalpy ($h_2 = h_g - Q/\dot{m}$), not from temperature.
- **Dropping radiation at moderate temperatures**: At $100$ to $200\ ^\circ\text{C}$ in still air, $h_r \approx 7$ to $11\ \text{W/m}^2\text{K}$, comparable to free convection.

[^1]: ALCO No. 20 prints "9.36 W/m-°K" (unit is W/m²·K) and uses $10.10\ \text{cm}$ directly as the surface diameter under the insulation, neglecting the steel wall and steam film.

[^2]: ALCO No. 11 prints choices as "w/m²"; pipe loss per metre is W/m ($997.8\ \text{W/m}$).

[^3]: ALCO No. 15 reads $t_{\text{sat}} = 40.86\ ^\circ\text{C}$ ($11.82\ ^\circ\text{F}$, choice C: $12\ ^\circ\text{F}$). ALCO No. 16's English-unit route gives $13,509\ \text{m}^3\text{/h}$ (choice D) using $62.4\ \text{lb/ft}^3$, within 0.07% of SI.

[^4]: ALCO No. 6 asks for AMTD ($62.5\ ^\circ\text{C}$, choice B), while its printed solution computes LMTD ($61.66\ ^\circ\text{C}$).

[^5]: ALCO No. 18 states water $\mu = 1.131\ \text{Pa}\cdot\text{s}$ (1000 times real water at $20\ ^\circ\text{C}$), giving $N_{\text{Re}} = 2241$; use the given data on the exam. ALCO No. 22 yields $2.16\ \text{kW}$, missing from its printed choices.
