---
type: drill-set
generated: drill_to_md
drill: ht-thermal-radiation-blackbody-laws
area: Power and Industrial Plant Engineering (PIPE)
subject: Heat Transfer
semester: 3rd Year - 1st Semester
topic: "Thermal Radiation, Blackbody Laws, and View Factor Enclosures"
companion: "[[Thermal Radiation, Blackbody Laws, and View Factor Enclosures - Reviewer]]"
tags:
  - drill
---
# Thermal Radiation, Blackbody Laws, and View Factor Enclosures - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Thermal Radiation, Blackbody Laws, and View Factor Enclosures - Reviewer]].

## Formulas from memory

> [!question]- RADF1. Electromagnetic wave speed relation, medium refractive index speed, and photon energy
> $$c = \lambda \nu = \frac{c_0}{n}, \qquad e = h\nu = \frac{hc}{\lambda}$$ with $c_0 = 2.998 \times 10^8\text{ m/s}$ and $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$.

> [!question]- RADF2. Stefan-Boltzmann law for total blackbody emissive power $E_b$ and the value of $\sigma$ in SI and English units
> $$E_b(T) = \sigma T^4$$ with $\sigma = 5.670 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$ ($0.1714 \times 10^{-8}\text{ Btu/(h}\cdot\text{ft}^2\cdot{}^\circ\text{R}^4)$) and $T$ in absolute units (K or $^\circ\text{R}$).

> [!question]- RADF3. Planck's distribution law for spectral blackbody emissive power $E_{b\lambda}(\lambda, T)$
> $$E_{b\lambda}(\lambda, T) = \frac{C_1}{\lambda^5\left[\exp\!\left(\dfrac{C_2}{\lambda T}\right) - 1\right]}$$ with $C_1 = 3.74177 \times 10^8\text{ W}\cdot\mu\text{m}^4/\text{m}^2$, $C_2 = 1.43878 \times 10^4\ \mu\text{m}\cdot\text{K}$, $\lambda$ in $\mu\text{m}$, and $T$ in K.

> [!question]- RADF4. Wien's displacement law and the blackbody radiation band fraction $f_{\lambda_1\text{-}\lambda_2}$
> $$(\lambda T)_{\max} = 2897.8\ \mu\text{m}\cdot\text{K}, \qquad f_{\lambda_1\text{-}\lambda_2}(T) = f_\lambda(\lambda_2 T) - f_\lambda(\lambda_1 T)$$

> [!question]- RADF5. Surface irradiation energy balance, opaque-surface simplification, and Kirchhoff's law (spectral and total)
> $$\alpha + \rho + \tau = 1 \quad (\text{opaque: } \alpha + \rho = 1), \qquad \varepsilon_\lambda = \alpha_\lambda \text{ (always)}, \qquad \varepsilon = \alpha \text{ (gray)}$$

> [!question]- RADF6. View factor reciprocity, summation, and self-viewing rules for an $N$-surface enclosure
> $$A_i F_{ij} = A_j F_{ji}, \qquad \sum_{j=1}^{N} F_{ij} = 1$$ with $F_{ii} = 0$ for flat or convex surfaces and $F_{ii} > 0$ for concave surfaces.

> [!question]- RADF7. Hottel's crossed-strings formula for 2-D infinitely long geometries (general and 3-surface triangular duct)
> $$F_{1\to 2} = \frac{\sum L_{\text{crossed}} - \sum L_{\text{uncrossed}}}{2 L_1}, \qquad F_{12} = \frac{L_1 + L_2 - L_3}{2 L_1} \text{ (closed 3-side flat duct)}$$

> [!question]- RADF8. Net radiation heat transfer between surfaces $i$ and $j$ in a black enclosure
> $$\dot{Q}_{ij} = A_i F_{ij} \sigma (T_i^4 - T_j^4), \qquad \dot{Q}_i = \sum_{j=1}^{N} A_i F_{ij} \sigma (T_i^4 - T_j^4)$$ in W.

> [!question]- RADF9. Radiosity $J_i$, surface resistance $R_{si}$, space resistance $R_{ij}$, and Oppenheim node-current equations
> $$J_i = \varepsilon_i E_{bi} + (1 - \varepsilon_i)G_i, \qquad R_{si} = \frac{1 - \varepsilon_i}{\varepsilon_i A_i}, \qquad R_{ij} = \frac{1}{A_i F_{ij}}$$ with $\dot{Q}_i = (E_{bi} - J_i)/R_{si}$ and $\dot{Q}_{ij} = (J_i - J_j)/R_{ij}$.

> [!question]- RADF10. General two-surface diffuse-gray enclosure heat transfer rate $\dot{Q}_{12}$ and its four standard special cases
> $$\dot{Q}_{12} = \frac{\sigma(T_1^4 - T_2^4)}{\dfrac{1 - \varepsilon_1}{\varepsilon_1 A_1} + \dfrac{1}{A_1 F_{12}} + \dfrac{1 - \varepsilon_2}{\varepsilon_2 A_2}}$$ Reduces to: large parallel plates denominator $\frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} - 1$; concentric cylinders $\frac{1}{\varepsilon_1} + \frac{1-\varepsilon_2}{\varepsilon_2}(r_1/r_2)$; concentric spheres $\frac{1}{\varepsilon_1} + \frac{1-\varepsilon_2}{\varepsilon_2}(r_1/r_2)^2$; small convex body in large room $\dot{Q}_{12} = \varepsilon_1 A_1 \sigma(T_1^4 - T_2^4)$.

> [!question]- RADF11. Net radiation heat flux with one parallel radiation shield and the equal-emissivity $N$-shield reduction rule
> $$q''_{12,\text{1 shield}} = \frac{\sigma(T_1^4 - T_2^4)}{\dfrac{1}{\varepsilon_1} + \dfrac{1}{\varepsilon_2} + \dfrac{1}{\varepsilon_{3,1}} + \dfrac{1}{\varepsilon_{3,2}} - 2}, \qquad \frac{\dot{Q}_{12,N\text{ shields}}}{\dot{Q}_{12,\text{no shield}}} = \frac{1}{N + 1} \text{ (all } \varepsilon \text{ equal)}$$

> [!question]- RADF12. Linearized radiation heat transfer coefficient $h_{\text{rad}}$ and bare thermocouple radiation error equation
> $$h_{\text{rad}} = \varepsilon \sigma (T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}}), \qquad T_{\text{gas}} = T_{\text{tc}} + \frac{\varepsilon \sigma}{h}(T_{\text{tc}}^4 - T_{\text{wall}}^4)$$


## Problems with fresh numbers

### RADP1

A 32-cm-diameter spherical ball at $T = 1125\text{ K}$ is suspended in air and modeled as a blackbody ($\sigma = 5.67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$, $C_1 = 3.74177 \times 10^8\text{ W}\cdot\mu\text{m}^4/\text{m}^2$, $C_2 = 1.43878 \times 10^4\ \mu\text{m}\cdot\text{K}$).

> [!question]- Part 1. Find the total blackbody emissive power $E_b$ in $\text{kW/m}^2$.
> **Hint**
>
> $E_b = \sigma T^4$; divide by $1000$ to convert $\text{W/m}^2$ to $\text{kW/m}^2$.
>
> **Work**
>
> $E_b = (5.67 \times 10^{-8})(1125)^4 = 90,822.4\text{ W/m}^2 = 90.82\text{ kW/m}^2$
>
> **Answer:** $E_b = 90.82$ kW/m^2

> [!question]- Part 2. Find the total radiation energy $Q$ emitted by the ball in 9 min, in kJ.
> **Hint**
>
> Sphere area $A = \pi D^2$ with $D$ in m, then $Q = E_b A \Delta t$.
>
> **Work**
>
> $A = \pi(0.32)^2 = 0.32170\text{ m}^2$; $\dot{Q} = (90,822.4)(0.32170) = 29,217.5\text{ W}$; $Q = (29,217.5)(9 \times 60)/1000 = 15,777.4\text{ kJ}$
>
> **Answer:** $Q = 15,777.4$ kJ

> [!question]- Part 3. Find the spectral blackbody emissive power $E_{b\lambda}$ at $\lambda = 4.5\ \mu\text{m}$, in $\text{W/(m}^2\cdot\mu\text{m)}$.
> **Hint**
>
> Use Planck's distribution law $E_{b\lambda} = C_1 / [\lambda^5 (\exp(C_2/(\lambda T)) - 1)]$.
>
> **Work**
>
> $E_{b\lambda} = \dfrac{3.74177 \times 10^8}{(4.5)^5[\exp(14387.8/(4.5 \times 1125)) - 1]} = 12,555.2\text{ W/(m}^2\cdot\mu\text{m)}$
>
> **Answer:** $E_{b\lambda} = 12,555.2$ W/(m^2*um)

### RADP2

An insulated flat roof panel has solar absorptivity $\alpha_{\text{sol}} = 0.15$ and infrared emissivity $\varepsilon_{\text{IR}} = 0.90$. It receives solar irradiation $G_{\text{sol}} = 750\text{ W/m}^2$ while exchanging infrared radiation with surroundings at $T_{\text{surr}} = 295\text{ K}$. Neglect convection.

> [!question]- Part 1. Find the steady-state equilibrium temperature $T_{\text{eq}}$ of the panel in K.
> **Hint**
>
> Balance absorbed solar flux against net IR emission: $\alpha_{\text{sol}} G_{\text{sol}} = \varepsilon_{\text{IR}} \sigma (T_{\text{eq}}^4 - T_{\text{surr}}^4)$.
>
> **Work**
>
> $T_{\text{eq}} = \left[295^4 + \dfrac{(0.15)(750)}{(0.90)(5.67 \times 10^{-8})}\right]^{1/4} = 314.46\text{ K}$
>
> **Answer:** $T_{eq} = 314.46$ K

> [!question]- Part 2. Find the peak emission wavelength $\lambda_{\max}$ of the panel at $T_{\text{eq}}$, in $\mu\text{m}$.
> **Hint**
>
> Use Wien's displacement law: $\lambda_{\max} = 2897.8 / T_{\text{eq}}$.
>
> **Work**
>
> $\lambda_{\max} = \dfrac{2897.8}{314.46} = 9.22\ \mu\text{m}$
>
> **Answer:** $\lambda_{\max} = 9.215$ um

### RADP3

Two infinitely long parallel plates of widths $a = 18\text{ cm}$ (surface $1$) and $b = 8\text{ cm}$ (surface $2$) are separated by a perpendicular distance $c = 12\text{ cm}$ and aligned along their left edges.

> [!question]- Part 1. Use Hottel's crossed-strings method to find the view factor $F_{1\to 2}$.
> **Hint**
>
> Uncrossed strings are $L_3 = c$ and $L_4 = \sqrt{(a-b)^2 + c^2}$; crossed strings are $L_5 = \sqrt{b^2 + c^2}$ and $L_6 = \sqrt{a^2 + c^2}$.
>
> **Work**
>
> $L_3 = 12.00\text{ cm}$, $L_4 = 15.620\text{ cm}$, $L_5 = 14.422\text{ cm}$, $L_6 = 21.633\text{ cm}$; $F_{1\to 2} = \dfrac{(14.422 + 21.633) - (12.00 + 15.620)}{2(18)} = 0.234$
>
> **Answer:** $F_{12} = 0.2343$

> [!question]- Part 2. Find the reciprocal view factor $F_{2\to 1}$.
> **Hint**
>
> Use reciprocity per unit depth: $a F_{1\to 2} = b F_{2\to 1}$.
>
> **Work**
>
> $F_{2\to 1} = \dfrac{a}{b} F_{1\to 2} = \dfrac{18}{8}(0.234) = 0.527$
>
> **Answer:** $F_{21} = 0.5272$

### RADP4

A $7\text{ m} \times 7\text{ m} \times 7\text{ m}$ cubical furnace has black interior surfaces. The base (surface $1$) is at $T_1 = 700\text{ K}$, the top (surface $2$) is at $T_2 = 1200\text{ K}$, and all four side walls combined (surface $3$) are at $T_3 = 450\text{ K}$. Use the standard chart view factor $F_{12} = 0.20$ between opposite faces of a cube.

> [!question]- Part 1. Find the net radiation heat transfer rate $\dot{Q}_{13}$ from the base to the four side walls, in kW.
> **Hint**
>
> Base is flat ($F_{11} = 0$), so $F_{13} = 1 - F_{12} = 0.80$; $\dot{Q}_{13} = A_1 F_{13} \sigma (T_1^4 - T_3^4)$.
>
> **Work**
>
> $A_1 = 7^2 = 49\text{ m}^2$; $\dot{Q}_{13} = (49)(0.80)(5.67 \times 10^{-8})(700^4 - 450^4)/1000 = 442.5\text{ kW}$
>
> **Answer:** $\dot{Q}_{13} = 442.5$ kW

> [!question]- Part 2. Find the net radiation heat transfer rate $\dot{Q}_{12}$ from the base to the top wall, in kW (include sign).
> **Hint**
>
> $\dot{Q}_{12} = A_1 F_{12} \sigma (T_1^4 - T_2^4)$; negative means the base receives net heat from the hotter top.
>
> **Work**
>
> $\dot{Q}_{12} = (49)(0.20)(5.67 \times 10^{-8})(700^4 - 1200^4)/1000 = -1,018.8\text{ kW}$
>
> **Answer:** $\dot{Q}_{12} = -1,018.8$ kW

> [!question]- Part 3. Find the total net radiation heat transfer rate $\dot{Q}_1$ leaving the base, in kW (include sign).
> **Hint**
>
> Sum the pairwise exchanges: $\dot{Q}_1 = \dot{Q}_{12} + \dot{Q}_{13}$.
>
> **Work**
>
> $\dot{Q}_1 = -1,018.8 + 442.5 = -576.3\text{ kW}$
>
> **Answer:** $\dot{Q}_1 = -576.3$ kW

### RADP5

Two concentric diffuse-gray spheres have inner radius $r_1 = 0.10\text{ m}$ ($\varepsilon_1 = 0.85$, $T_1 = 950\text{ K}$) and outer radius $r_2 = 0.30\text{ m}$ ($\varepsilon_2 = 0.30$, $T_2 = 350\text{ K}$).

> [!question]- Part 1. Find the view factors $F_{21}$ and $F_{22}$ for the inner wall of the outer sphere.
> **Hint**
>
> $F_{12} = 1$, $F_{21} = (A_1/A_2)F_{12} = (r_1/r_2)^2$, and $F_{22} = 1 - F_{21}$.
>
> **Work**
>
> $F_{21} = (0.10/0.30)^2 = 0.1111$; $F_{22} = 1 - 0.1111 = 0.8889$
>
> **Answer:** $F_{21} = 0.1111$; $F_{22} = 0.8889$

> [!question]- Part 2. Find the net radiation heat transfer rate $\dot{Q}_{12}$ from sphere $1$ to sphere $2$, in W.
> **Hint**
>
> Use $\dot{Q}_{12} = A_1 \sigma (T_1^4 - T_2^4) / [1/\varepsilon_1 + ((1-\varepsilon_2)/\varepsilon_2)(r_1/r_2)^2]$ with $A_1 = 4\pi r_1^2$.
>
> **Work**
>
> $A_1 = 4\pi(0.10)^2 = 0.12566\text{ m}^2$; $\text{denom} = 1/0.85 + ((1-0.30)/0.30)(0.1111) = 1.4357$; $\dot{Q}_{12} = 3,967.7\text{ W}$
>
> **Answer:** $\dot{Q}_{12} = 3,967.7$ W

### RADP6

A very long furnace has an equilateral triangular cross section of side length $L = 1.8\text{ m}$. The base (surface $1$) is diffuse-gray at $T_1 = 600\text{ K}$ with $\varepsilon_1 = 0.70$. The left wall (surface $2$) is black at $T_2 = 1050\text{ K}$. The right wall (surface $3$) is well insulated (reradiating, $\dot{Q}_3 = 0$).

> [!question]- Part 1. Find the net rate of radiation heat transfer $\dot{Q}_{21}$ from surface $2$ to surface $1$ per meter of furnace length, in kW/m.
> **Hint**
>
> By symmetry $F_{12} = F_{13} = F_{23} = 0.5$, $R_{s2} = 0$, and $R_{13} + R_{23}$ is in parallel with $R_{12}$ so $R_{\text{space,eq}} = \frac{4}{3L}$.
>
> **Work**
>
> $R_{s1} = 0.2381\text{ m}^{-2}$, $R_{\text{space,eq}} = 0.7407\text{ m}^{-2}$, $R_{\text{tot}} = 0.9788\text{ m}^{-2}$; $\dot{Q}_{21}/L = (68,919.2 - 7,348.3)/(0.9788 \times 1000) = 62.90\text{ kW/m}$
>
> **Answer:** $\dot{Q}_{21}/L = 62.90$ kW/m

> [!question]- Part 2. Find the equilibrium temperature $T_3$ of the insulated reradiating wall in K.
> **Hint**
>
> Find $J_1 = E_{b1} + \dot{Q}_{21} R_{s1}$; by symmetry $E_{b3} = J_3 = (J_1 + E_{b2})/2$, then $T_3 = (E_{b3}/\sigma)^{1/4}$.
>
> **Work**
>
> $J_1 = 22,325.0\text{ W/m}^2$; $E_{b3} = (22,325.0 + 68,919.2)/2 = 45,622.1\text{ W/m}^2$; $T_3 = (45,622.1/5.67 \times 10^{-8})^{1/4} = 947.1\text{ K}$
>
> **Answer:** $T_3 = 947.1$ K

### RADP7

Two large parallel plates with emissivities $\varepsilon_1 = 0.50$ and $\varepsilon_2 = 0.45$ are maintained at $T_1 = 900\text{ K}$ and $T_2 = 400\text{ K}$. A thin radiation shield with emissivity $\varepsilon_3 = 0.06$ on both sides is placed between them.

> [!question]- Part 1. Find the percentage reduction in radiation heat transfer caused by the shield.
> **Hint**
>
> Compare dimensionless denominators: $R_{\text{no}} = 1/\varepsilon_1 + 1/\varepsilon_2 - 1$ and $R_{\text{with}} = 1/\varepsilon_1 + 1/\varepsilon_2 + 2/\varepsilon_3 - 2$.
>
> **Work**
>
> $R_{\text{no}} = 3.2222$, $R_{\text{with}} = 35.5556$; $\text{Reduction} = (1 - 3.2222/35.5556) \times 100\% = 90.9\%$
>
> **Answer:** $\text{Reduction} = 90.94$ %

> [!question]- Part 2. Find the steady-state equilibrium temperature $T_3$ of the radiation shield in K.
> **Hint**
>
> Equate flux across both gaps: $(T_1^4 - T_3^4)/R_{13} = (T_3^4 - T_2^4)/R_{32}$.
>
> **Work**
>
> $R_{13} = 17.6667$, $R_{32} = 17.8889$; $T_3 = \left(\dfrac{17.8889(900^4) + 17.6667(400^4)}{35.5556}\right)^{1/4} = 765.2\text{ K}$
>
> **Answer:** $T_3 = 765.2$ K

### RADP8

A bare horizontal steam pipe of outside diameter $D = 80\text{ mm}$ has surface temperature $T_s = 280^\circ\text{C}$ and emissivity $\varepsilon = 0.75$. It passes through a large room where both the air and walls are at $T_\infty = T_{\text{surr}} = 25^\circ\text{C}$, with outer convection coefficient $h_{\text{conv}} = 12\text{ W/(m}^2\cdot\text{K)}$.

> [!question]- Part 1. Find the convective heat loss $\dot{Q}_{\text{conv}}/L$ and radiative heat loss $\dot{Q}_{\text{rad}}/L$ per meter of pipe, in W/m.
> **Hint**
>
> Area per meter is $A = \pi D$; convert temperatures to Kelvin ($+273.15$) for the $T^4$ radiation term.
>
> **Work**
>
> $A = \pi(0.080) = 0.25133\text{ m}^2/\text{m}$; $\dot{Q}_{\text{conv}}/L = (12)(0.25133)(280 - 25) = 769.1\text{ W/m}$; $\dot{Q}_{\text{rad}}/L = (0.75)(0.25133)(5.67 \times 10^{-8})(553.15^4 - 298.15^4) = 916.1\text{ W/m}$
>
> **Answer:** $\dot{Q}_{conv}/L = 769.1$ W/m; $\dot{Q}_{rad}/L = 916.1$ W/m

> [!question]- Part 2. Find the total heat loss per meter $\dot{Q}_{\text{tot}}/L$ (W/m) and the linearized radiation coefficient $h_{\text{rad}}$ in $\text{W/(m}^2\cdot\text{K)}$.
> **Hint**
>
> $\dot{Q}_{\text{tot}}/L = \dot{Q}_{\text{conv}}/L + \dot{Q}_{\text{rad}}/L$ and $h_{\text{rad}} = (\dot{Q}_{\text{rad}}/L) / [A(T_s - T_\infty)]$.
>
> **Work**
>
> $\dot{Q}_{\text{tot}}/L = 769.1 + 916.1 = 1,685.2\text{ W/m}$; $h_{\text{rad}} = 916.1 / [(0.25133)(280 - 25)] = 14.29\text{ W/(m}^2\cdot\text{K)}$
>
> **Answer:** $\dot{Q}_{tot}/L = 1,685.2$ W/m; $h_{rad} = 14.29$ W/(m^2*K)


## Terms

> [!question]- RADT1. Thermal radiation (mechanism and wavelength band)
> Electromagnetic wave emission from matter above $0\text{ K}$ that requires no intervening medium and spans $0.1\text{ to }100\ \mu\text{m}$ (UV $0.1\text{ to }0.4$, visible $0.40\text{ to }0.76$, and IR $0.76\text{ to }100\ \mu\text{m}$).

> [!question]- RADT2. Prevost's theory of heat exchange
> Every body above $0\text{ K}$ continuously emits thermal radiation regardless of neighboring temperatures; at thermal equilibrium, emission equals absorption so net exchange is zero.

> [!question]- RADT3. Blackbody
> An idealized surface that absorbs all incident radiation at every wavelength and angle ($\alpha = 1$), emits the maximum possible energy at a given $T$ and $\lambda$ ($\varepsilon = 1$), and radiates diffusely; approximated in practice by an isothermal cavity with a small opening.

> [!question]- RADT4. Emissivity ($\varepsilon$) and gray surface
> Emissivity is the ratio of actual emissive power to blackbody emissive power at the same temperature ($0 \le \varepsilon \le 1$). A gray surface has wavelength-independent radiative properties ($\varepsilon_\lambda = \varepsilon$, $\alpha_\lambda = \alpha$).

> [!question]- RADT5. Irradiation ($G$) and the properties $\alpha, \rho, \tau$
> Irradiation $G$ ($\text{W/m}^2$) is the total radiation flux incident on a surface from all directions and wavelengths; it splits into absorbed ($\alpha G$), reflected ($\rho G$), and transmitted ($\tau G$) portions with $\alpha + \rho + \tau = 1$.

> [!question]- RADT6. Specular reflection vs. diffuse reflection
> Specular reflection is mirror-like (angle of reflection equals angle of incidence), whereas diffuse reflection scatters incoming radiation equally in all directions (typical of matte and rough surfaces).

> [!question]- RADT7. Greenhouse effect (spectral mechanism)
> Ordinary glass transmits short-wave solar radiation ($0.3\text{ to }3\ \mu\text{m}$, $\tau \approx 0.85\text{ to }0.90$) but absorbs long-wave infrared radiation ($\lambda > 3\ \mu\text{m}$, peaking near $10\ \mu\text{m}$) emitted by indoor surfaces, trapping heat inside.

> [!question]- RADT8. View factor (configuration factor) $F_{ij}$
> The purely geometric fraction of diffuse radiation leaving surface $i$ that strikes surface $j$ directly ($0 \le F_{ij} \le 1$), independent of surface temperature or emissivity.

> [!question]- RADT9. Radiosity ($J_i$)
> The total radiation flux ($\text{W/m}^2$) leaving surface $i$ per unit area, equal to its emitted flux plus the reflected portion of incoming irradiation: $J_i = \varepsilon_i E_{bi} + (1 - \varepsilon_i)G_i$.

> [!question]- RADT10. Reradiating surface and radiation shield
> A reradiating surface is an adiabatic enclosure wall ($\dot{Q}_k = 0$) where $J_k = E_{bk}$ regardless of its emissivity. A radiation shield is a thin, low-emissivity sheet placed between radiating surfaces to add two surface resistances and one space resistance in series.


## Theory check

> [!question]- RADC1. Why is thermal radiation treated as a surface phenomenon for opaque solids and liquids, even though emission originates inside the volume?
> In opaque solids and most liquids, photons emitted more than a few micrometers below the surface are reabsorbed before escaping, so only a thin skin of roughly $1\ \mu\text{m}$ communicates with the surroundings.

> [!question]- RADC2. Why does white paint stay much cooler in sunlight than polished aluminum, even though both have roughly $\alpha_{\text{sol}} \approx 0.15$?
> White paint has high infrared emissivity ($\varepsilon_{\text{IR}} \approx 0.90$) so it radiates absorbed heat away readily at room temperature, whereas polished aluminum has very low infrared emissivity ($\varepsilon_{\text{IR}} \approx 0.05$) and traps the absorbed heat.

> [!question]- RADC3. Why do only about $25\%$ of a blackbody's emitted photons lie below the Wien peak wavelength $\lambda_{\max}$?
> Planck's spectral curve is strongly skewed with a long right-hand tail at longer wavelengths, so $f_\lambda(2897.8\ \mu\text{m}\cdot\text{K}) \approx 0.25$ and roughly $75\%$ of total energy lies at wavelengths longer than $\lambda_{\max}$.

> [!question]- RADC4. Why does the wall emissivity $\varepsilon_2$ of a large room drop out when computing radiation heat loss from a small steam pipe inside it?
> Because $A_1 / A_2 \to 0$, the outer surface resistance $(1 - \varepsilon_2)/(\varepsilon_2 A_2)$ vanishes relative to $R_{s1}$ and $R_{12}$, so any large enclosure behaves like a blackbody cavity at $T_2$.

> [!question]- RADC5. Why does neither the net heat transfer $\dot{Q}_{12}$ nor the equilibrium temperature $T_3$ of an insulated reradiating wall depend on its emissivity $\varepsilon_3$?
> Because the wall is adiabatic ($\dot{Q}_3 = 0$), zero current passes through its surface resistance $R_{s3} = (1 - \varepsilon_3)/(\varepsilon_3 A_3)$, giving $J_3 = E_{b3}$ regardless of $\varepsilon_3$.

> [!question]- RADC6. When does $F_{ij} = F_{ji}$ hold, and how do $F_{21}$ formulas differ between concentric cylinders and concentric spheres?
> $F_{ij} = F_{ji}$ holds only when $A_i = A_j$. By reciprocity ($A_1 F_{12} = A_2 F_{21}$ with $F_{12} = 1$), $F_{21} = r_1/r_2$ for long concentric cylinders, whereas $F_{21} = (r_1/r_2)^2$ for concentric spheres.

> [!question]- RADC7. Why does a bare thermocouple in a hot gas duct with cooler walls read lower than the true gas temperature, and how do engineers reduce this error?
> The bead loses heat by radiation to the cooler walls, so it settles below $T_{\text{gas}}$ until convective heating from the gas balances the radiative loss. Engineers add a polished low-emissivity radiation shield or increase gas velocity over the bead (aspiration pyrometer) to raise $h$.

> [!question]- RADC8. What happens to the spectral emission curve and total emissive power of a blackbody when its absolute temperature doubles?
> Total emissive power increases by $2^4 = 16$ times ($E_b = \sigma T^4$), the curve rises at every wavelength, and the peak wavelength $\lambda_{\max} = 2897.8/T$ shifts to half its previous value (toward shorter wavelengths).
