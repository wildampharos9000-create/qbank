---
type: drill-set
generated: drill_to_md
drill: ht-steady-state-conduction-and-thermal
area: Power and Industrial Plant Engineering (PIPE)
subject: Heat Transfer
semester: 3rd Year - 1st Semester
topic: "Steady-State Conduction and Thermal Resistance Networks"
companion: "[[Steady-State Conduction and Thermal Resistance Networks - Reviewer]]"
tags:
  - drill
---
# Steady-State Conduction and Thermal Resistance Networks - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Steady-State Conduction and Thermal Resistance Networks - Reviewer]].

## Formulas from memory

> [!question]- SSCF1. Fourier's law of 1-D heat conduction (heat transfer rate $\dot{Q}$ and heat flux $q''$)
> $$\dot{Q} = -kA\frac{dT}{dx}, \qquad q'' = -k\frac{dT}{dx}$$ with $k$ in $\text{W/(m}\cdot\text{K)}$, $A$ in $\text{m}^2$, and the minus sign enforcing heat flow from high to low temperature.

> [!question]- SSCF2. Steady 1-D plane-wall conduction rate with linear variable conductivity $k(T) = k_0(1 + \beta T)$
> $$\dot{Q} = k_m A\frac{T_1 - T_2}{L}, \qquad k_m = k_0\left(1 + \beta T_{\text{avg}}\right), \qquad T_{\text{avg}} = \frac{T_1 + T_2}{2}$$

> [!question]- SSCF3. Thermal resistances $R$ (in $\text{K/W}$) for a plane wall, a convection film, and a solid-solid contact interface
> $$R_{\text{wall}} = \frac{L}{kA}, \qquad R_{\text{conv}} = \frac{1}{hA}, \qquad R_c = \frac{1}{h_c A}$$

> [!question]- SSCF4. Linearized radiation heat transfer coefficient $h_{\text{rad}}$ and combined surface coefficient $h_{\text{comb}}$
> $$h_{\text{rad}} = \varepsilon\sigma\left(T_s^2 + T_{\text{surr}}^2\right)(T_s + T_{\text{surr}}), \qquad h_{\text{comb}} = h_{\text{conv}} + h_{\text{rad}}$$ where $T_s$ and $T_{\text{surr}}$ must be in kelvin and $\sigma = 5.67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$.

> [!question]- SSCF5. Overall heat transfer coefficient $U$ for a series composite plane wall
> $$\frac{1}{U} = R''_{\text{total}} = \frac{1}{h_i} + \sum_{j=1}^{n} \frac{L_j}{k_j} + \frac{1}{h_o}, \qquad \dot{Q} = UA\,\Delta T_{\text{overall}}$$

> [!question]- SSCF6. Conduction thermal resistance and temperature profile for a hollow cylinder of length $L$
> $$R_{\text{cyl}} = \frac{\ln(r_2/r_1)}{2\pi k L} = \frac{\ln(D_2/D_1)}{2\pi k L}, \qquad T(r) = T_1 - (T_1 - T_2)\frac{\ln(r/r_1)}{\ln(r_2/r_1)}$$

> [!question]- SSCF7. Conduction thermal resistance for a hollow spherical shell between radii $r_1$ and $r_2$
> $$R_{\text{sph}} = \frac{r_2 - r_1}{4\pi k r_1 r_2}, \qquad \dot{Q} = \frac{T_1 - T_2}{R_{\text{sph}}}$$

> [!question]- SSCF8. Relationship between inner and outer overall heat transfer coefficients ($U_i$ and $U_o$) on a pipe or sphere
> $$U_i A_i = U_o A_o = \frac{1}{R_{\text{total}}}$$ so $U_i / U_o = A_o / A_i = r_o / r_i$ (cylinder) or $(r_o / r_i)^2$ (sphere).

> [!question]- SSCF9. Critical radius of insulation for a cylinder and for a sphere
> $$r_{\text{cr,cyl}} = \frac{k_{\text{ins}}}{h_o}, \qquad r_{\text{cr,sph}} = \frac{2 k_{\text{ins}}}{h_o}$$

> [!question]- SSCF10. Maximum center-to-surface temperature rise $T_0 - T_s$ under uniform internal heat generation $\dot{e}_{\text{gen}}$ for a plane wall, solid cylinder, and solid sphere
> $$T_0 - T_s = \frac{\dot{e}_{\text{gen}} L^2}{2k}\text{ (plane wall, half-thickness }L\text{)}, \quad \frac{\dot{e}_{\text{gen}} r_0^2}{4k}\text{ (cylinder)}, \quad \frac{\dot{e}_{\text{gen}} r_0^2}{6k}\text{ (sphere)}$$

> [!question]- SSCF11. Outer surface temperature $T_s$ of a heat-generating solid cooled by convection ($h, T_\infty$)
> $$T_s = T_\infty + \frac{\dot{e}_{\text{gen}} V}{h A_s}$$ giving $T_\infty + \dot{e}_{\text{gen}} L / h$ (plane wall, half-thickness $L$), $T_\infty + \dot{e}_{\text{gen}} r_0 / (2h)$ (cylinder), and $T_\infty + \dot{e}_{\text{gen}} r_0 / (3h)$ (sphere).

> [!question]- SSCF12. Conduction shape factor heat rate $\dot{Q}$, thermal resistance $R_{\text{shape}}$, and simplified shape factor $S$ for a horizontally buried pipe ($L \gg D$, $z > 1.5D$)
> $$\dot{Q} = S k (T_1 - T_2), \qquad R_{\text{shape}} = \frac{1}{Sk}, \qquad S = \frac{2\pi L}{\ln(4z/D)}$$


## Problems with fresh numbers

### SSCP1

A furnace lining of thickness $L = 0.30\text{ m}$ and cross-sectional area $A = 3.5\text{ m}^2$ has a temperature-dependent thermal conductivity $k(T) = k_0(1 + \beta T)$, where $k_0 = 1.2\text{ W/(m}\cdot\text{K)}$ and $\beta = 0.0015\text{ }{}^\circ\text{C}^{-1}$ (with $T$ in ${}^\circ\text{C}$). Its inner and outer faces are held at $T_1 = 500^\circ\text{C}$ and $T_2 = 140^\circ\text{C}$.

> [!question]- Part 1. Find the mean thermal conductivity $k_m$ in $\text{W/(m}\cdot\text{K)}$.
> **Hint**
>
> Evaluate $k(T)$ at $T_{\text{avg}} = (T_1 + T_2)/2$.
>
> **Work**
>
> $T_{\text{avg}} = (500 + 140)/2 = 320.0^\circ\text{C}$; $k_m = 1.2[1 + (0.0015)(320.0)] = 1.776\text{ W/(m}\cdot\text{K)}$
>
> **Answer:** $k_m = 1.776$ W/(m*K)

> [!question]- Part 2. Find the steady heat transfer rate $\dot{Q}$ in $\text{W}$.
> **Hint**
>
> $\dot{Q} = k_m A (T_1 - T_2) / L$
>
> **Work**
>
> $\dot{Q} = (1.776)(3.5)(500 - 140)/0.30 = 7,459.2\text{ W}$
>
> **Answer:** $Qdot = 7,459.2$ W

### SSCP2

A single-pane glass window ($k = 0.78\text{ W/(m}\cdot{}^\circ\text{C)}$) is $1.5\text{ m}$ high, $1.2\text{ m}$ wide, and $8\text{ mm}$ thick. Room air is at $T_{\infty,1} = 18^\circ\text{C}$ ($h_1 = 10\text{ W/(m}^2\cdot{}^\circ\text{C)}$) and outdoor air is at $T_{\infty,2} = -12^\circ\text{C}$ ($h_2 = 40\text{ W/(m}^2\cdot{}^\circ\text{C)}$).

> [!question]- Part 1. Find the steady rate of heat loss $\dot{Q}$ through the window in $\text{W}$.
> **Hint**
>
> $R_{\text{total}} = 1/(h_1 A) + L/(kA) + 1/(h_2 A)$ with $L$ in meters, then $\dot{Q} = (T_{\infty,1} - T_{\infty,2})/R_{\text{total}}$.
>
> **Work**
>
> $A = 1.80\text{ m}^2$, $R_i = 0.05556$, $R_{\text{glass}} = 0.00570$, $R_o = 0.01389$, $R_{\text{total}} = 0.07514\text{ K/W}$, $\dot{Q} = (18 - (-12))/0.07514 = 399.2\text{ W}$
>
> **Answer:** $Qdot = 399.2$ W

> [!question]- Part 2. Find the inner glass surface temperature $T_1$ in ${}^\circ\text{C}$.
> **Hint**
>
> $T_1 = T_{\infty,1} - \dot{Q} R_i$
>
> **Work**
>
> $T_1 = 18 - (399.24)(0.05556) = -4.18^\circ\text{C}$
>
> **Answer:** $T_1 = -4.180$ degC

### SSCP3

A cold-storage wall of area $A = 75\text{ m}^2$ consists (from outside to inside) of $150\text{ mm}$ of brick ($k_1 = 1.5\text{ W/(m}\cdot\text{K)}$), $100\text{ mm}$ of fiberglass ($k_2 = 0.04\text{ W/(m}\cdot\text{K)}$), and $30\text{ mm}$ of insulating board ($k_3 = 0.06\text{ W/(m}\cdot\text{K)}$). Outside air is at $T_{\text{out}} = 27^\circ\text{C}$ ($h_o = 3.5\text{ W/(m}^2\cdot\text{K)}$) and inside air is at $T_{\text{in}} = 2^\circ\text{C}$ ($h_i = 2.8\text{ W/(m}^2\cdot\text{K)}$).

> [!question]- Part 1. Find the overall heat transfer coefficient $U$ in $\text{W/(m}^2\cdot\text{K)}$.
> **Hint**
>
> $1/U = 1/h_o + L_1/k_1 + L_2/k_2 + L_3/k_3 + 1/h_i$
>
> **Work**
>
> $R''_{\text{total}} = 0.2857 + 0.1000 + 2.5000 + 0.5000 + 0.3571 = 3.7429\text{ m}^2\cdot\text{K/W}$, $U = 1/3.7429 = 0.2672\text{ W/(m}^2\cdot\text{K)}$
>
> **Answer:** $U = 0.2672$ W/(m^2*K)

> [!question]- Part 2. Find the steady heat gain $\dot{Q}$ into the cold room in $\text{W}$.
> **Hint**
>
> $\dot{Q} = U A (T_{\text{out}} - T_{\text{in}})$
>
> **Work**
>
> $\dot{Q} = (0.2672)(75)(27 - 2) = 500.95\text{ W}$
>
> **Answer:** $Qdot = 500.95$ W

> [!question]- Part 3. Find the interface temperature between the fiberglass and insulating board in ${}^\circ\text{C}$.
> **Hint**
>
> $T_{\text{fg-board}} = T_{\text{out}} - q''(1/h_o + L_1/k_1 + L_2/k_2)$ where $q'' = \dot{Q}/A$.
>
> **Work**
>
> $q'' = 6.6794\text{ W/m}^2$; $T_{\text{fg-board}} = 27 - (6.6794)(0.2857 + 0.1000 + 2.5000) = 7.73^\circ\text{C}$
>
> **Answer:** $T_fg-board = 7.725$ degC

### SSCP4

Two $10\text{-mm}$ thick aluminum-alloy plates ($k = 237\text{ W/(m}\cdot\text{K)}$) are bolted together with air trapped at the joint, giving a thermal contact conductance of $h_c = 2500\text{ W/(m}^2\cdot\text{K)}$. A steady heat flux of $q'' = 45\text{ kW/m}^2$ crosses the assembly.

> [!question]- Part 1. Find the temperature drop across the contact interface $\Delta T_{\text{contact}}$ in ${}^\circ\text{C}$.
> **Hint**
>
> $\Delta T_{\text{contact}} = q'' / h_c$ with $q''$ in $\text{W/m}^2$.
>
> **Work**
>
> $\Delta T_{\text{contact}} = (45,000) / (2500) = 18.00^\circ\text{C}$
>
> **Answer:** $Delta T_contact = 18.00$ degC

> [!question]- Part 2. Find the equivalent thickness of solid plate material $L_{\text{eq}}$ (in $\text{mm}$) that has the same thermal resistance as the contact interface.
> **Hint**
>
> $L_{\text{eq}} / k = 1 / h_c \implies L_{\text{eq}} = k / h_c$, then convert meters to mm.
>
> **Work**
>
> $L_{\text{eq}} = (237 / 2500) \times 1000 = 94.8\text{ mm}$
>
> **Answer:** $L_eq = 94.80$ mm

### SSCP5

Steam at $T_{\infty,1} = 340^\circ\text{C}$ ($h_1 = 80\text{ W/(m}^2\cdot{}^\circ\text{C)}$) flows inside a cast-iron pipe ($k_1 = 80\text{ W/(m}\cdot{}^\circ\text{C)}$, inner diameter $D_1 = 6.0\text{ cm}$, wall thickness $0.40\text{ cm}$) wrapped with $4.0\text{ cm}$ of glass-wool insulation ($k_2 = 0.05\text{ W/(m}\cdot{}^\circ\text{C)}$). Ambient air is at $T_{\infty,2} = 30^\circ\text{C}$ ($h_2 = 12\text{ W/(m}^2\cdot{}^\circ\text{C)}$).

> [!question]- Part 1. Find the steady heat loss per meter of pipe $\dot{Q}/L$ in $\text{W/m}$.
> **Hint**
>
> Use $L = 1\text{ m}$ and sum $R_i + R_{\text{pipe}} + R_{\text{ins}} + R_o$ with $r_1 = D_1/2$, $r_2 = r_1 + t_{\text{wall}}$, $r_3 = r_2 + t_{\text{ins}}$.
>
> **Work**
>
> $r_1 = 0.0300\text{ m}$, $r_2 = 0.0340\text{ m}$, $r_3 = 0.0740\text{ m}$; $R_{\text{total}} = 0.0663 + 0.00025 + 2.4755 + 0.1792 = 2.7213\text{ K/W}$; $\dot{Q}/L = (340 - 30)/2.7213 = 113.9\text{ W/m}$
>
> **Answer:** $Qdot/L = 113.9$ W/m

> [!question]- Part 2. Find the overall heat transfer coefficient based on the inner surface area, $U_i$, in $\text{W/(m}^2\cdot\text{K)}$.
> **Hint**
>
> $U_i = 1 / (R_{\text{total}} A_1)$ where $A_1 = 2\pi r_1 (1\text{ m})$.
>
> **Work**
>
> $A_1 = 0.1885\text{ m}^2$; $U_i = 1 / [(2.7213)(0.1885)] = 1.949\text{ W/(m}^2\cdot\text{K)}$
>
> **Answer:** $U_i = 1.949$ W/(m^2*K)

### SSCP6

A $3.0\text{-mm}$ diameter, $4\text{-m}$ long electric wire is covered with a $2.0\text{-mm}$ thick plastic sheath ($k = 0.20\text{ W/(m}\cdot{}^\circ\text{C)}$). Current $I = 12\text{ A}$ passes through the wire with a voltage drop of $V = 10\text{ V}$. The insulated wire sits in air at $T_\infty = 30^\circ\text{C}$ with $h = 10\text{ W/(m}^2\cdot{}^\circ\text{C)}$.

> [!question]- Part 1. Find the critical radius of insulation $r_{\text{cr}}$ in $\text{mm}$.
> **Hint**
>
> For a cylinder, $r_{\text{cr}} = k / h$.
>
> **Work**
>
> $r_{\text{cr}} = (0.20 / 10) \times 1000 = 20.00\text{ mm}$
>
> **Answer:** $r_cr = 20.00$ mm

> [!question]- Part 2. Find the wire-plastic interface temperature $T_1$ in ${}^\circ\text{C}$.
> **Hint**
>
> $\dot{Q} = VI$ and $T_1 = T_\infty + \dot{Q}(R_{\text{ins}} + R_{\text{conv}})$.
>
> **Work**
>
> $\dot{Q} = (10)(12) = 120.0\text{ W}$; $R_{\text{ins}} = 0.1686\text{ K/W}$, $R_{\text{conv}} = 1.1368\text{ K/W}$, $R_{\text{total}} = 1.3054\text{ K/W}$; $T_1 = 30 + (120.0)(1.3054) = 186.6^\circ\text{C}$
>
> **Answer:** $T_1 = 186.6$ degC

### SSCP7

A current of $I = 180\text{ A}$ passes through a $3.5\text{-mm}$ diameter, $1\text{-m}$ long stainless-steel wire ($k = 22\text{ W/(m}\cdot{}^\circ\text{C)}$, electrical resistivity $\rho_e = 90\text{ }\mu\Omega\cdot\text{cm}$). The wire is submerged in a liquid at $T_\infty = 90^\circ\text{C}$ with convection coefficient $h = 3000\text{ W/(m}^2\cdot{}^\circ\text{C)}$.

> [!question]- Part 1. Find the outer surface temperature $T_w$ of the wire in ${}^\circ\text{C}$.
> **Hint**
>
> Convert $\rho_e$ to $\Omega\cdot\text{m}$ ($\times 10^{-8}$), compute $P = I^2 (\rho_e L / A_{\text{cs}})$, then $T_w = T_\infty + P/(h A_s)$.
>
> **Work**
>
> $R_{\text{elec}} = 0.09354\text{ }\Omega$, $P = 3,030.8\text{ W}$, $A_s = 0.010996\text{ m}^2$; $T_w = 90 + 3,030.8/[(3000)(0.010996)] = 181.9^\circ\text{C}$
>
> **Answer:** $T_w = 181.9$ degC

> [!question]- Part 2. Find the centerline temperature $T_0$ of the wire in ${}^\circ\text{C}$.
> **Hint**
>
> For a solid cylinder with uniform heat generation, $T_0 = T_w + \dot{e}_{\text{gen}} r_0^2 / (4k)$.
>
> **Work**
>
> $T_0 = 181.88 + (315,018,152)(0.0018)^2 / [4(22)] = 192.8^\circ\text{C}$
>
> **Answer:** $T_0 = 192.8$ degC

### SSCP8

A $50\text{-m}$ long hot-water pipe of outer diameter $D = 0.08\text{ m}$ is buried horizontally at a centerline depth of $z = 0.40\text{ m}$ in soil with thermal conductivity $k_{\text{soil}} = 0.9\text{ W/(m}\cdot{}^\circ\text{C)}$. The pipe outer surface is at $T_1 = 70^\circ\text{C}$ and the ground surface is at $T_2 = 20^\circ\text{C}$.

> [!question]- Part 1. Find the conduction shape factor $S$ in $\text{m}$.
> **Hint**
>
> Check $z > 1.5D$ and $L \gg D$, then use $S = 2\pi L / \ln(4z/D)$.
>
> **Work**
>
> $S = 2\pi(50) / \ln(4 \times 0.40 / 0.08) = 104.87\text{ m}$
>
> **Answer:** $S = 104.87$ m

> [!question]- Part 2. Find the steady rate of heat loss $\dot{Q}$ from the pipe in $\text{kW}$.
> **Hint**
>
> $\dot{Q} = S k_{\text{soil}} (T_1 - T_2)$ in watts, then divide by $1000$ for $\text{kW}$.
>
> **Work**
>
> $\dot{Q} = (104.87)(0.9)(70 - 20) / 1000 = 4.719\text{ kW}$
>
> **Answer:** $Qdot = 4.719$ kW


## Terms

> [!question]- SSCT1. Thermal conductivity ($k$)
> A material property (in $\text{W/(m}\cdot\text{K)}$) measuring how readily microscopic carriers (free electrons, phonons, or colliding molecules) conduct heat through a substance.

> [!question]- SSCT2. Heat flux ($q''$)
> The rate of heat transfer per unit cross-sectional area perpendicular to the direction of heat flow, $q'' = \dot{Q}/A$ (in $\text{W/m}^2$).

> [!question]- SSCT3. Thermal resistance ($R$)
> The ratio of temperature difference to steady heat transfer rate across a layer or film, $R = \Delta T / \dot{Q}$ (in $\text{K/W}$ or ${}^\circ\text{C/W}$), analogous to electrical resistance.

> [!question]- SSCT4. Overall heat transfer coefficient ($U$)
> A single coefficient (in $\text{W/(m}^2\cdot\text{K)}$) summarizing all series and parallel resistances between two fluids so that $\dot{Q} = U A \,\Delta T_{\text{overall}}$.

> [!question]- SSCT5. Thermal contact resistance ($R_c$) and contact conductance ($h_c$)
> The extra series resistance ($R_c = 1/(h_c A)$) caused by microscopic surface asperities and trapped air gaps at a solid-solid joint, producing an abrupt temperature drop $\Delta T_{\text{contact}} = q''/h_c$.

> [!question]- SSCT6. Linearized radiation heat transfer coefficient ($h_{\text{rad}}$)
> An effective surface coefficient, $h_{\text{rad}} = \varepsilon\sigma(T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})$, that writes radiative heat exchange in linear $\Delta T$ form so it can act in parallel with convection.

> [!question]- SSCT7. Critical radius of insulation ($r_{\text{cr}}$)
> The outer insulation radius ($k/h$ for a cylinder, $2k/h$ for a sphere) at which total thermal resistance reaches a minimum and radial heat loss reaches a maximum.

> [!question]- SSCT8. Volumetric heat generation rate ($\dot{e}_{\text{gen}}$)
> Thermal energy released per unit volume inside a solid (in $\text{W/m}^3$), such as from electrical resistance heating, nuclear fission, or chemical reaction.

> [!question]- SSCT9. Conduction shape factor ($S$)
> A length-dimensioned geometric factor (in $\text{m}$) that collapses 2-D or 3-D steady conduction between two isothermal surfaces into $\dot{Q} = S k (T_1 - T_2)$ and $R_{\text{shape}} = 1/(Sk)$.

> [!question]- SSCT10. Isothermal-plane assumption (in series-parallel walls)
> The 1-D network idealization assuming planes perpendicular to the main heat flow are at uniform temperature, so side-by-side materials in a mixed layer combine in parallel.


## Theory check

> [!question]- SSCC1. Why does Fourier's law include a minus sign, and why are $\text{W/(m}\cdot{}^\circ\text{C)}$ and $\text{W/(m}\cdot\text{K)}$ identical?
> Heat flows spontaneously from high to low temperature (Second Law), so when $dT/dx < 0$ the minus sign makes $\dot{Q} > 0$. Because a $1^\circ\text{C}$ interval equals a $1\text{ K}$ interval, the units are identical; convert to kelvin only when $T^4$ radiation appears.

> [!question]- SSCC2. Why do pure metals conduct heat much better than alloys like stainless steel, and why is diamond an exception among nonmetals?
> Pure metals transport heat mainly via free electrons, whereas alloying disrupts the lattice and scatters electrons (stainless steel $k \approx 15$ vs. carbon steel $54\text{ W/(m}\cdot\text{K)}$). Diamond has a highly ordered crystal lattice that transmits lattice vibrations (phonons) with almost no scattering ($k \approx 2300\text{ W/(m}\cdot\text{K)}$).

> [!question]- SSCC3. In a series composite wall, which layer produces the steepest temperature drop and controls the overall heat transfer rate?
> The layer with the largest thermal resistance produces the steepest temperature drop and governs $\dot{Q}$. Thickening a low-resistance metal or brick layer barely changes $\dot{Q}$ when an air film or insulation layer dominates.

> [!question]- SSCC4. Why is the steady radial temperature profile in a hollow cylinder logarithmic (steepest at the inner surface) rather than linear?
> Cross-sectional area $A(r) = 2\pi r L$ expands outward while $\dot{Q}$ stays constant, so heat flux $q'' = \dot{Q}/A(r)$ and slope $|dT/dr| = q''/k$ are largest at the smaller inner radius and flatten toward the outer radius.

> [!question]- SSCC5. Why can adding insulation to a thin electric wire cool the wire down, while insulating an industrial steam pipe always reduces heat loss?
> When $r_2 < r_{\text{cr}} = k/h$, expanding outer area reduces convection resistance faster than added insulation raises conduction resistance, lowering $R_{\text{total}}$. Thin wires ($r_1 \approx 1\text{ to }2\text{ mm}$) sit below $r_{\text{cr}} \approx 12\text{ to }15\text{ mm}$ for plastic, while plant pipes already exceed $r_{\text{cr}} \approx 4\text{ to }5\text{ mm}$ for fiberglass.

> [!question]- SSCC6. Why cannot the simple series resistance formula $R = L/(kA)$ be applied inside a solid with uniform internal heat generation?
> Because heat is generated continuously throughout the volume, the conductive heat rate $\dot{Q}(x)$ increases from zero at the symmetry center to its maximum at the surface instead of staying constant.

> [!question]- SSCC7. For equal $\dot{e}_{\text{gen}}$, $k$, and characteristic dimension ($L = r_0$), why does the centerline temperature rise drop from $1/2$ (slab) to $1/4$ (cylinder) to $1/6$ (sphere)?
> The volume-to-surface-area ratio shrinks from $L$ (half-slab) to $r_0/2$ (cylinder) to $r_0/3$ (sphere), so a sphere has three times as much surface area per unit volume to shed heat as a slab.

> [!question]- SSCC8. How do you include insulation around a buried pipe when using a conduction shape factor?
> Place the cylindrical insulation resistance $R_{\text{ins}} = \ln(r_o/r_i)/(2\pi k_{\text{ins}} L)$ in series with the soil resistance $R_{\text{soil}} = 1/(S_{\text{soil}} k_{\text{soil}})$, evaluating $S_{\text{soil}}$ using the outer diameter of the insulation $D_o$.
