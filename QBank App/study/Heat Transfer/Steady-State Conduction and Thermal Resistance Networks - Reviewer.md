---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Conduction"
drill: ht-steady-state-conduction-and-thermal
board-subject: PIPE
tags:
  - heat-transfer
  - conduction
  - thermal-resistance
  - pipe
  - reviewer
---

# Steady-State Conduction and Thermal Resistance Networks - Reviewer

> [!abstract] What this lesson asks for
> - Apply Fourier's law to steady 1-D plane walls (constant and variable $k(T)$) and identify typical $k$ and $h$ ranges.
> - Build series and series-parallel thermal resistance circuits, including thermal contact resistance and linearized radiation.
> - Compute radial conduction, overall coefficients ($U_i \ne U_o$), and interface temperatures in cylinders and spheres.
> - Check critical radius of insulation ($k/h$ for cylinders, $2k/h$ for spheres) to decide if insulation helps or hurts.
> - Find surface and centerline temperatures under uniform internal heat generation and heat loss via conduction shape factors.

Full treatment, derivations, tables, and all ten worked examples: [[Steady-State Conduction and Thermal Resistance Networks]].

## 1. Terms

- **Thermal conductivity ($k$):** Material property measuring heat rate conducted per unit area and unit temperature gradient ($\text{W/m}\cdot\text{K}$). Since $1^\circ\text{C} = 1\text{ K}$ for temperature differences, $\text{W/m}\cdot{}^\circ\text{C}$ and $\text{W/m}\cdot\text{K}$ are identical.
- **Material $k$ ranges (near $300\text{ K}$):** Gases $0.01$ to $0.15$ (air $\approx 0.026$, increases with $T$); insulators $0.026$ to $0.045$ (foam, fiberglass); water $0.61$; brick/concrete/glass $0.7$ to $1.5$; alloys (stainless steel $15$, carbon steel $54$, cast iron $52$ to $80$); pure metals (Al $237$, Cu $401$, Ag $429$); diamond $2300\text{ W/m}\cdot\text{K}$.
- **Thermal resistance ($R$):** Ratio $\Delta T / \dot{Q}$ ($\text{K/W}$). Resistances in series add; the largest resistance takes the largest temperature drop and governs the heat rate.
- **Overall heat transfer coefficient ($U$):** Combined conductance so $\dot{Q} = UA,\Delta T_{\text{overall}}$ ($\text{W/m}^2\cdot\text{K}$). Always state whether $U$ is based on inner area $A_i$ or outer area $A_o$ for curved walls.
- **Series-parallel bounds:** Isothermal-plane assumption combines parallel elements inside a mixed layer first (standard exam method); adiabatic-plane assumption treats each strip as an independent parallel path from $T_{\infty,1}$ to $T_{\infty,2}$.
- **Thermal contact resistance ($R_c$):** Extra series resistance at bolted or pressed solid joints caused by air trapped between surface asperities (actual solid contact is $1\%$ to $2\%$). Lowered by higher clamping pressure, polishing, or thermal grease/foil.
- **Critical radius of insulation ($r_{\text{cr}}$):** Outer radius giving minimum $R_{\text{total}}$ and maximum heat loss. If $r_2 < r_{\text{cr}}$, adding insulation increases heat loss (used to cool thin electrical wires); if $r_2 > r_{\text{cr}}$, insulation reduces heat loss.
- **Uniform internal heat generation ($\dot{e}_{\text{gen}}$):** Volumetric energy release ($\text{W/m}^3$) from electrical current, nuclear fuel, or curing concrete. Because $\dot{Q}$ grows with position, simple $L/(kA)$ resistance does not apply inside the solid.
- **Conduction shape factor ($S$):** Length-dimensioned geometry factor ($\text{m}$) reducing steady 2-D or 3-D Laplace conduction between two isothermal boundaries to $\dot{Q} = Sk(T_1 - T_2)$.

>
> [!tip] Quick fact Order-of-magnitude checks for $h$ ($\text{W/m}^2\cdot\text{K}$): free convection in gases $2$ to $25$, forced gases $25$ to $250$, forced liquids $50$ to $20{,}000$, boiling and condensation $2500$ to $100{,}000$.

## 2. Formulas

### Plane walls and thermal circuits

$$\dot{Q} = -kA\frac{dT}{dx}, \qquad q'' = -k\frac{dT}{dx}, \qquad \dot{Q}_{\text{wall}} = k_m A\frac{T_1 - T_2}{L}$$

- Variable $k(T) = k_0(1 + \beta T)$: $k_m = k(T_{\text{avg}})$ at $T_{\text{avg}} = (T_1 + T_2)/2$.
- Series resistances ($\text{K/W}$): $R_{\text{cond}} = L/(kA)$, $R_{\text{conv}} = 1/(hA)$, $R_c = 1/(h_c A)$, $R_{\text{rad}} = 1/(h_{\text{rad}} A)$.
- Unit-area resistances ($\text{m}^2\cdot\text{K/W}$): $R''_{\text{cond}} = L/k$, $R''_{\text{conv}} = 1/h$, $R''_c = 1/h_c$.
- Linearized radiation ($T_s, T_{\text{surr}}$ in **kelvin**): $h_{\text{rad}} = \varepsilon\sigma(T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})$, $\sigma = 5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$.
- Parallel convection + radiation ($T_{\text{surr}} \approx T_\infty$): $h_{\text{comb}} = h_{\text{conv}} + h_{\text{rad}}$.
- Series overall $U$ (plane wall): $1/U = R''_{\text{total}} = 1/h_i + \sum L_j/k_j + 1/h_o$.
- Node temperature stepping: $T_{\text{node } m} = T_{\infty,1} - \dot{Q}\sum_{\text{upstream}} R$.

![[ss-cond-02-plane-wall-network.webp|420]]
*Figure 1. Plane-wall temperature profile and three-resistor series thermal circuit (Reading pack Section 2).*

![[ss-cond-03-series-parallel-contact.webp|420]]
*Figure 2. Series-parallel repeating-unit circuit and microscopic contact resistance interface (Reading pack Section 3).*

### Radial conduction and critical radius

$$R_{\text{cyl}} = \frac{\ln(r_2/r_1)}{2\pi kL} = \frac{\ln(D_2/D_1)}{2\pi kL}, \qquad R_{\text{sph}} = \frac{r_2 - r_1}{4\pi k r_1 r_2}$$

$$U_i A_i = U_o A_o = \frac{1}{R_{\text{total}}}, \qquad r_{\text{cr,cyl}} = \frac{k_{\text{ins}}}{h_o}, \qquad r_{\text{cr,sph}} = \frac{2k_{\text{ins}}}{h_o}$$

- Areas: cylinder $A = 2\pi r L = \pi D L$; sphere $A = 4\pi r^2$.
- Ratio: $U_i / U_o = r_o / r_i$ (cylinder) or $(r_o / r_i)^2$ (sphere).

![[ss-cond-04-cylindrical-spherical-radial.webp|420]]
*Figure 3. Insulated steam pipe cross-section and logarithmic radial temperature profile (Reading pack Section 4).*

![[ss-cond-05-critical-radius.webp|420]]
*Figure 4. Conduction, convection, and total resistance versus outer radius showing $r_{\text{cr}} = k/h$ (Reading pack Section 5).*

### Uniform internal heat generation

- Plane wall (total thickness $2L$, half-thickness $L$): $T_0 - T_s = \dot{e}_{\text{gen}} L^2/(2k)$, $T_s = T_\infty + \dot{e}_{\text{gen}} L/h$.
- Solid cylinder (radius $r_0$): $T_0 - T_s = \dot{e}_{\text{gen}} r_0^2/(4k)$, $T_s = T_\infty + \dot{e}_{\text{gen}} r_0/(2h)$.
- Solid sphere (radius $r_0$): $T_0 - T_s = \dot{e}_{\text{gen}} r_0^2/(6k)$, $T_s = T_\infty + \dot{e}_{\text{gen}} r_0/(3h)$.
- Electrical wire: $P = I^2 R_{\text{elec}} = I^2 \rho_e L / A_{\text{cs}}$, $\dot{e}_{\text{gen}} = P/(A_{\text{cs}} L)$.

![[ss-cond-06-heat-generation-profiles.webp|420]]
*Figure 5. Dimensionless parabolic profiles for uniform heat generation: plane wall ($1/2$), cylinder ($1/4$), and sphere ($1/6$) (Reading pack Section 6).*

### Conduction shape factors

$$\dot{Q} = Sk(T_1 - T_2), \qquad R_{\text{shape}} = \frac{1}{Sk}$$

- Buried horizontal cylinder ($L \gg D$, $z > 1.5D$): $S = 2\pi L / \ln(4z/D)$; exact ($z > D/2$): $2\pi L / \cosh^{-1}(2z/D)$.
- Buried sphere ($z > D/2$): $S = 2\pi D / [1 - D/(4z)]$; infinite medium: $S = 2\pi D$.
- Wall edge ($L$ thick, $D$ long): $S = 0.54D$; three-wall corner: $S = 0.15L$.

![[ss-cond-07-shape-factor-buried-pipe.webp|420]]
*Figure 6. Two-dimensional isotherms and orthogonal heat-flow lines around a buried pipe (Reading pack Section 7).*

## 3. Worked answers

**1. Three-layer cold-room wall (PIPE Day 8, Prob. 1):** $A = 6 \times 10 = 60\text{ m}^2$, brick $110\text{ mm}$ ($k_1=1.5$), fiberglass $75\text{ mm}$ ($k_2=0.04$), board $25\text{ mm}$ ($k_3=0.06$), $T_o=27^\circ\text{C}$ ($h_o=2.5$), $T_i=10^\circ\text{C}$ ($h_i=3.1\text{ W/m}^2\cdot\text{K}$). $$R''_{\text{total}} = \frac{1}{2.5} + \frac{0.110}{1.5} + \frac{0.075}{0.04} + \frac{0.025}{0.06} + \frac{1}{3.1} = 3.08758\text{ m}^2\cdot\text{K/W}$$ $$U = \frac{1}{3.08758} = \boxed{0.3239\text{ W/m}^2\cdot\text{K}}$$ $$\dot{Q} = UA,\Delta T = (0.32388)(60.0)(27 - 10) = \boxed{330.4\text{ W}}$$ $$q'' = 330.36/60 = 5.5059\text{ W/m}^2$$ $$T_{\text{out,s}} = 27 - 5.5059(0.40000) = \boxed{24.80^\circ\text{C}}, \quad T_{\text{b-fg}} = \boxed{24.39^\circ\text{C}}, \quad T_{\text{fg-bd}} = \boxed{14.07^\circ\text{C}}, \quad T_{\text{in,s}} = \boxed{11.78^\circ\text{C}}$$ *(Printed Day 8 key reports $330.10\text{ W}$ from rounding $R''_{\text{total}}$ and $U$ to three decimals.)*

**2. Series-parallel brick-and-mortar wall (Çengel Ex. 10-6):** $15\text{ m}^2$ wall; unit $A_u = 0.25\text{ m} \times 1\text{ m} = 0.25\text{ m}^2$; $3\text{ cm}$ foam ($k=0.026$), $2\text{ cm}$ plaster each side ($k=0.22$), $16\text{ cm}$ core of $22\text{ cm}$ brick ($k=0.72$) and two $1.5\text{ cm}$ mortar strips ($k=0.22$); $T_1=20^\circ\text{C}$ ($h_1=10$), $T_2=-10^\circ\text{C}$ ($h_2=25$). $$R_{\text{series}} = \frac{1}{10(0.25)} + \frac{0.03}{0.026(0.25)} + 2\frac{0.02}{0.22(0.25)} + \frac{1}{25(0.25)} = 5.9027\text{ K/W}$$ $$R_{\text{mortar}} = \frac{0.16}{0.22(0.015)} = 48.4848\text{ K/W}, \quad R_{\text{brick}} = \frac{0.16}{0.72(0.22)} = 1.0101\text{ K/W}$$ $$R_{\text{mid}} = \left(\frac{2}{48.4848} + \frac{1}{1.0101}\right)^{-1} = 0.9697\text{ K/W}$$ $$R_{\text{total},u} = 5.9027 + 0.9697 = 6.8724\text{ K/W}, \quad \dot{Q}_u = \frac{30}{6.8724} = 4.3653\text{ W}$$ $$\dot{Q}_{\text{wall}} = \frac{15}{0.25}(4.3653) = \boxed{261.9\text{ W}}$$

**3. Insulated cast-iron steam pipe (Çengel Ex. 10-8):** $D_1=5\text{ cm}$, $D_2=5.5\text{ cm}$ ($k_1=80$), $3\text{ cm}$ insulation ($k_2=0.05$), $L=1\text{ m}$, $T_1=320^\circ\text{C}$ ($h_1=60$), $T_2=5^\circ\text{C}$ ($h_2=18$). $$r_1 = 0.025\text{ m}, \quad r_2 = 0.0275\text{ m}, \quad r_3 = 0.0575\text{ m}, \quad A_1 = 0.1571\text{ m}^2, \quad A_3 = 0.3613\text{ m}^2$$ $$R_{\text{total}} = \frac{1}{60(0.1571)} + \frac{\ln(2.75/2.50)}{2\pi(80)} + \frac{\ln(5.75/2.75)}{2\pi(0.05)} + \frac{1}{18(0.3613)} = 2.6079\text{ K/W}$$ $$\frac{\dot{Q}}{L} = \frac{320 - 5}{2.6079} = \boxed{120.8\text{ W/m}}, \quad \Delta T_{\text{pipe}} = \boxed{0.023^\circ\text{C}}, \quad \Delta T_{\text{ins}} = \boxed{283.6^\circ\text{C}}$$ $$U_i = \frac{1}{(2.6079)(0.1571)} = \boxed{2.441\text{ W/m}^2\cdot\text{K}}, \quad U_o = \frac{1}{(2.6079)(0.3613)} = \boxed{1.061\text{ W/m}^2\cdot\text{K}}$$

**4. Critical radius on electric wire (Çengel Ex. 10-9):** $r_1=1.5\text{ mm}$, $L=5\text{ m}$, $2\text{ mm}$ plastic ($k=0.15$), $I=10\text{ A}$, $V=8\text{ V}$, $T_\infty=30^\circ\text{C}$, $h=12\text{ W/m}^2\cdot\text{K}$. $$\dot{Q} = VI = 80.0\text{ W}, \quad r_{\text{cr}} = \frac{0.15}{12} = 0.0125\text{ m} = \boxed{12.5\text{ mm}}$$ $$R_{\text{total}}(r_2=3.5\text{ mm}) = \frac{\ln(3.5/1.5)}{2\pi(0.15)(5)} + \frac{1}{12(2\pi)(0.0035)(5)} = 0.9377\text{ K/W} \implies T_1 = 30 + 80(0.9377) = \boxed{105.0^\circ\text{C}}$$ $$R_{\text{total}}(r_2=5.5\text{ mm}) = 0.2757 + 0.4823 = 0.7580\text{ K/W} \implies T_{1,\text{new}} = 30 + 80(0.7580) = \boxed{90.6^\circ\text{C}}\text{ (cooler)}$$

**5. Submerged current-carrying wire (Holman Ex. 2-7):** $r_0=1.5\text{ mm}$, $L=1\text{ m}$, $k=19$, $\rho_e=70\text{ }\mu\Omega\cdot\text{cm}$, $I=200\text{ A}$, $T_\infty=110^\circ\text{C}$, $h=4000\text{ W/m}^2\cdot\text{K}$. $$A_{\text{cs}} = \pi(0.0015)^2 = 7.0686 \times 10^{-6}\text{ m}^2, \quad R_{\text{elec}} = \frac{(70\times 10^{-8})(1.0)}{7.0686\times 10^{-6}} = 0.09903\text{ }\Omega$$ $$P = (200)^2(0.09903) = 3961.2\text{ W}, \quad \dot{e}_{\text{gen}} = \frac{3961.2}{7.0686\times 10^{-6}} = 5.6039 \times 10^8\text{ W/m}^3$$ $$T_w = 110 + \frac{3961.2}{4000(2\pi)(0.0015)(1)} = \boxed{215.1^\circ\text{C}}, \quad T_0 = 215.07 + \frac{(5.6039\times 10^8)(0.0015)^2}{4(19)} = \boxed{231.7^\circ\text{C}}$$

**6. Buried district-heating pipe (Çengel Ex. 10-13):** $L=30\text{ m}$, $D=0.10\text{ m}$, $z=0.50\text{ m}$, $k_{\text{soil}}=0.9$, $T_1=80^\circ\text{C}$, $T_2=10^\circ\text{C}$. $$z/D = 5.0 > 1.5\text{ (valid)}, \quad S = \frac{2\pi(30)}{\ln(4\times 0.50/0.10)} = \boxed{62.92\text{ m}}$$ $$\dot{Q} = (62.92\text{ m})(0.9\text{ W/m}\cdot\text{K})(80 - 10)\text{ K} = \boxed{3964\text{ W}}$$

## 4. Traps

- **Length units:** Convert mm ($\div 1000$), cm ($\div 100$), and inches ($\times 0.0254$) to meters on line 1 when $k$ is in $\text{W/m}\cdot\text{K}$.
- **Half-thickness in heat generation:** The plane-wall formula $\dot{e}_{\text{gen}} L^2/(2k)$ uses the **half-thickness** $L$ of a symmetric slab. Using full thickness inflates $\Delta T$ by $4\times$.
- **Cylinder area vs. diameter:** $A = 2\pi r L = \pi D L$. Do not write $2\pi D L$. Inside $\ln(r_2/r_1) = \ln(D_2/D_1)$, the factor of $2$ cancels.
- **Setting $U_i = U_o$ on curved walls:** The plane-wall rule $1/U = \sum R''$ fails for cylinders and spheres. Find $R_{\text{total}}$ in $\text{K/W}$ first, then divide by $A_i$ or $A_o$. Always verify $U_i > U_o$.
- **Kelvin conversion on $\Delta T$:** Never add $273.15$ to a temperature difference $\Delta T$ in Fourier's law. Convert to kelvin only inside $h_{\text{rad}} = \varepsilon\sigma(T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})$.
- **Mixed area basis in series-parallel walls:** Keep every resistor in one circuit on the same frontal area (one repeating unit $A_u$), solve for $\dot{Q}_u$, then scale by $A_{\text{wall}}/A_u$.
- **Buried insulated pipe diameter:** For a buried pipe wrapped in insulation, evaluate $S_{\text{soil}} = 2\pi L/\ln(4z/D_o)$ using the **outer** diameter of the insulation and place $R_{\text{soil}} = 1/(S_{\text{soil}} k_{\text{soil}})$ in series with $R_{\text{ins}}$.
- **Intermediate rounding drift:** Keep 4 to 5 significant digits in resistances before dividing $\Delta T / R_{\text{total}}$.
