---
type: drill-set
generated: drill_to_md
drill: def-strain-energy-castigliano-s-theorem
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories"
companion: "[[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories - Reviewer]]"
tags:
  - drill
---
# Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories - Reviewer]].

## Formulas from memory

> [!question]- SEF1. Uniaxial elastic strain energy density $u$, pure shear strain energy density $u_{\text{shear}}$, and modulus of resilience $u_r$
> $$u = \frac{\sigma^2}{2E}, \qquad u_{\text{shear}} = \frac{\tau^2}{2G}, \qquad u_r = \frac{S_y^2}{2E}$$ With $\sigma$ and $E$ in MPa, $u$ is directly in $\text{MJ/m}^3$ ($1\text{ MJ/m}^3 = 1{,}000\text{ kJ/m}^3$).

> [!question]- SEF2. Total elastic strain energy $U$ of a member carrying axial force $N$, torque $T$, bending moment $M$, and transverse shear $V$
> $$U = \int_0^L \frac{N^2}{2AE}\,dx + \int_0^L \frac{T^2}{2GJ}\,dx + \int_0^L \frac{M^2}{2EI}\,dx + \int_0^L \frac{\kappa V^2}{2GA}\,dx$$ Valid along principal centroidal axes for linear-elastic material.

> [!question]- SEF3. 3D isotropic strain energy density $u$ and its volumetric ($u_v$) and distortional ($u_d$) split in terms of principal stresses $\sigma_1, \sigma_2, \sigma_3$
> $$u = \frac{1}{2E}\left[\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu(\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1)\right] = u_v + u_d$$ $$u_v = \frac{1 - 2\nu}{6E}(\sigma_1 + \sigma_2 + \sigma_3)^2, \qquad u_d = \frac{1 + \nu}{3E}\sigma_{\text{vm}}^2$$

> [!question]- SEF4. Castigliano's second theorem differentiated under the sum/integral sign for displacement $\Delta_i$ along load $P_i$
> $$\Delta_i = \frac{\partial U}{\partial P_i} = \sum \frac{NL}{AE}\frac{\partial N}{\partial P_i} + \int_0^L \frac{M}{EI}\frac{\partial M}{\partial P_i}\,dx + \int_0^L \frac{T}{GJ}\frac{\partial T}{\partial P_i}\,dx + \int_0^L \frac{\kappa V}{GA}\frac{\partial V}{\partial P_i}\,dx$$

> [!question]- SEF5. Castigliano's theorem of least work for an unyielding redundant support reaction $R_j$ (and modification for known settlement $\delta_s$)
> $$\frac{\partial U}{\partial R_j} = 0$$ For a known support settlement $\delta_s$, set $\partial U/\partial R_j = +\delta_s$ if the support moves in the assumed direction of $R_j$, or $-\delta_s$ if opposite.

> [!question]- SEF6. Axial deflection $\delta$ of a close-coiled helical spring from Castigliano's theorem (including direct shear correction)
> $$\delta = \frac{8 P D^3 n_c}{G d^4}\left(1 + \frac{1}{2C^2}\right)$$ where $D$ is mean coil diameter, $d$ is wire diameter, $n_c$ is active coils, and $C = D/d$ is the spring index.

> [!question]- SEF7. Unified vertical drop impact amplification factor $n$ (and the suddenly applied load limit at $h = 0$)
> $$n = \frac{\Delta_{\max}}{\Delta_{\text{st}}} = \frac{\sigma_{\max}}{\sigma_{\text{st}}} = \frac{F_{\text{dyn}}}{W} = 1 + \sqrt{1 + \frac{2h}{\Delta_{\text{st}}}}$$ For a suddenly applied load ($h = 0$), $n = 2$.

> [!question]- SEF8. Horizontal impact deflection $\Delta_{\max}$ and impact factor $n$ for a mass $m$ striking at velocity $v$
> $$\Delta_{\max} = v\sqrt{\frac{m}{k}}, \qquad n = \sqrt{\frac{v^2}{g\Delta_{\text{st}}}}$$ Derived from $\frac{1}{2}mv^2 = \frac{1}{2}k\Delta_{\max}^2$.

> [!question]- SEF9. Torsional impact energy balance for a rotating flywheel ($I_m, \omega$) suddenly stopped at the far end of a solid circular shaft
> $$\frac{1}{2}I_m\omega^2 = \frac{T_{\max}^2 L}{2GJ} = \frac{\tau_{\max}^2}{4G} V_{\text{solid}}$$ giving $T_{\max} = \sqrt{2GJ\cdot\text{KE}/L}$, $\tau_{\max} = T_{\max}r/J$, and $\phi_{\max} = T_{\max}L/(GJ)$.

> [!question]- SEF10. Maximum Shear Stress Theory (Tresca) and Distortion Energy Theory (von Mises) yield criteria for ductile metals
> Tresca (ranked $\sigma_1 \ge \sigma_2 \ge \sigma_3$): $$\sigma_1 - \sigma_3 = \frac{S_y}{N}$$ von Mises (plane stress): $$\sigma_{\text{vm}} = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2} = \frac{S_y}{N}$$

> [!question]- SEF11. Brittle Coulomb-Mohr (BCM) equation in Quadrant IV ($\sigma_A > 0 > \sigma_B$) with positive strength magnitudes $S_{ut}, S_{uc}$
> $$\frac{\sigma_A}{S_{ut}} - \frac{\sigma_B}{S_{uc}} = \frac{1}{N}$$ Because $\sigma_B < 0$, the term $-\sigma_B/S_{uc}$ is positive and adds to $\sigma_A/S_{ut}$.

> [!question]- SEF12. Modified Mohr (MM) criterion in Quadrant IV ($\sigma_A > 0 > \sigma_B$) for both slope regimes
> If $|\sigma_B/\sigma_A| \le 1$: $$\frac{\sigma_A}{S_{ut}} = \frac{1}{N}$$ If $|\sigma_B/\sigma_A| > 1$: $$\frac{S_{uc} - S_{ut}}{S_{uc}S_{ut}}\sigma_A - \frac{\sigma_B}{S_{uc}} = \frac{1}{N}$$


## Problems with fresh numbers

### SEP1

A ductile steel shaft element ($E = 210$ GPa, $\nu = 0.32$, $S_y = 340$ MPa) experiences 3D principal stresses $\sigma_1 = 140$ MPa, $\sigma_2 = 70$ MPa, and $\sigma_3 = -50$ MPa.

> [!question]- Part 1. Find the total strain energy density $u$ and the distortional strain energy density $u_d$ in $\text{kJ/m}^3$.
> **Hint**
>
> Keep $\sigma$ and $E$ in MPa so $u$ is in $\text{MJ/m}^3$, then multiply by $1000$ for $\text{kJ/m}^3$; $u_d = u - u_v$ with $\sigma_m = (\sigma_1+\sigma_2+\sigma_3)/3$.
>
> **Work**
>
> $E = 210000$ MPa; $\sigma_m = 53.33$ MPa; $u = 65.35\text{ kJ/m}^3$; $u_v = 7.31\text{ kJ/m}^3$; $u_d = u - u_v = 58.04\text{ kJ/m}^3$.
>
> **Answer:** $u = 65.35$ kJ/m^3; $u_d = 58.04$ kJ/m^3

> [!question]- Part 2. Find the von Mises equivalent stress $\sigma_{\text{vm}}$ in MPa and the yield factor of safety $N_{\text{vm}}$.
> **Hint**
>
> $\sigma_{\text{vm}} = \sqrt{\frac{1}{2}[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2]}$ and $N_{\text{vm}} = S_y/\sigma_{\text{vm}}$.
>
> **Work**
>
> $\sigma_{\text{vm}} = 166.43$ MPa; $N_{\text{vm}} = 340/166.43 = 2.04$.
>
> **Answer:** $sigma_vm = 166.4$ MPa; $N_vm = 2.043$ -

### SEP2

A solid rectangular steel cantilever beam ($b = 50$ mm, $h = 80$ mm, $L = 1.7$ m, $E = 210$ GPa, $G = 77$ GPa) carries a single downward load $P = 15$ kN at its free end. Use $\kappa = 6/5$ for transverse shear.

> [!question]- Part 1. Find the bending strain energy $U_b$ and transverse shear strain energy $U_s$ in J.
> **Hint**
>
> With $M(x) = -Px$ and $V(x) = -P$, $U_b = P^2 L^3/(6EI)$ and $U_s = \kappa P^2 L/(2GA)$.
>
> **Work**
>
> $U_b = 15000^2(1.7)^3/(6EI) = 411.24$ J; $U_s = (1.2)(15000)^2(1.7)/(2GA) = 0.745$ J.
>
> **Answer:** $U_b = 411.24$ J; $U_s = 0.7451$ J

> [!question]- Part 2. Find the total tip deflection $\delta$ in mm using $W_{\text{ext}} = U_{\text{total}}$.
> **Hint**
>
> $\frac{1}{2}P\delta = U_b + U_s \implies \delta = 2U_{\text{total}}/P$.
>
> **Work**
>
> $U_{\text{total}} = 411.990$ J; $\delta = 2(411.990)/15000 = 54.93$ mm.
>
> **Answer:** $delta = 54.93$ mm

### SEP3

A solid circular steel rod ($d = 40$ mm, $E = 200$ GPa, $G = 80$ GPa) is bent at $90^\circ$ in the horizontal plane. Segment AB ($L_1 = 0.80$ m) is fixed at A, and segment BC ($L_2 = 0.45$ m) extends perpendicular to AB. A downward force $P = 0.8$ kN acts at free end C (neglect transverse shear).

> [!question]- Part 1. Using Castigliano's second theorem, find the vertical tip deflection at C due to torsion in AB ($\delta_{AB,\text{tors}}$) and the total vertical deflection $\delta_C$ in mm.
> **Hint**
>
> $\delta_C = \frac{PL_2^3}{3EI} + \frac{PL_1^3}{3EI} + \frac{PL_2^2 L_1}{GJ}$ with $I = \pi d^4/64$ and $J = 2I$.
>
> **Work**
>
> $\delta_{\text{bend}} = 6.40$ mm; $\delta_{AB,\text{tors}} = 800(0.45)^2(0.80)/(GJ) = 6.45$ mm; $\delta_C = 12.85$ mm.
>
> **Answer:** $delta_tors = 6.446$ mm; $delta_C = 12.85$ mm

### SEP4

A uniform beam AB of length $L = 5.5$ m is fixed at A and supported by an unyielding roller at B. A downward concentrated load $P = 16$ kN acts at the midpoint C ($L/2$ from B). Neglect shear deformation.

> [!question]- Part 1. Use Castigliano's theorem of least work ($\partial U/\partial R_B = 0$) to find the upward roller reaction $R_B$ and fixed-end vertical reaction $R_A$ in kN.
> **Hint**
>
> Integrating $\int_0^L M (\partial M/\partial R_B)\,dx = 0$ gives $R_B = \frac{5}{16}P$ and $R_A = P - R_B$.
>
> **Work**
>
> $R_B = \frac{5}{16}(16) = 5.00$ kN; $R_A = 16 - 5.00 = 11.00$ kN.
>
> **Answer:** $R_B = 5.000$ kN; $R_A = 11.00$ kN

> [!question]- Part 2. Find the fixed-end hogging moment $M_A$ in $\text{kN}\cdot\text{m}$.
> **Hint**
>
> Sum moments about A: $M_A = P(L/2) - R_B L$.
>
> **Work**
>
> $M_A = (16)(5.5/2) - (5.00)(5.5) = 16.50\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_A = 16.50$ kN·m

### SEP5

Two steel rods ($E = 200$ GPa) of total length $L = 0.85$ m are each struck axially by a collar of mass $m = 34$ kg falling through $h = 140$ mm ($g = 9.81\text{ m/s}^2$). Rod A has a uniform diameter $d = 22$ mm over its full length. Rod B has an upper diameter $D = 36$ mm for $L_1 = 0.6$ m and a lower neck $d = 22$ mm for $L_2 = 0.25$ m.

> [!question]- Part 1. Find the maximum impact stress $\sigma_{\max,A}$ in uniform Rod A in MPa.
> **Hint**
>
> Compute $W = mg$, $\sigma_{\text{st}} = W/A_{\text{small}}$, $\Delta_{\text{st},A} = WL/(A_{\text{small}}E)$, and $n_A = 1 + \sqrt{1 + 2h/\Delta_{\text{st},A}}$.
>
> **Work**
>
> $W = 333.54$ N; $\sigma_{\text{st}} = 0.8774$ MPa; $n_A = 275.0$; $\sigma_{\max,A} = n_A\sigma_{\text{st}} = 241.3$ MPa.
>
> **Answer:** $sigma_max_A = 241.3$ MPa

> [!question]- Part 2. Find the maximum impact stress $\sigma_{\max,B}$ in the neck of stepped Rod B in MPa.
> **Hint**
>
> Sum static elongations in series: $\Delta_{\text{st},B} = (W/E)(L_1/A_{\text{large}} + L_2/A_{\text{small}})$, then multiply $\sigma_{\text{st,neck}}$ by $n_B$.
>
> **Work**
>
> $n_B = 367.9$; $\sigma_{\max,B} = n_B\sigma_{\text{st,neck}} = 322.8$ MPa.
>
> **Answer:** $sigma_max_B = 322.8$ MPa

### SEP6

A solid circular steel shaft ($d = 45$ mm, $L = 0.9$ m, $G = 80$ GPa) carries a flywheel of mass moment of inertia $I_m = 0.35\text{ kg}\cdot\text{m}^2$ rotating at $N = 375$ rpm. The opposite end of the shaft is locked instantaneously by a brake.

> [!question]- Part 1. Find the maximum dynamic torque $T_{\max}$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> Equate $\text{KE} = \frac{1}{2}I_m\omega^2$ to $T_{\max}^2 L/(2GJ)$ with $\omega = 2\pi N/60$.
>
> **Work**
>
> $\omega = 39.27$ rad/s; $\text{KE} = 269.87$ J; $T_{\max} = \sqrt{2GJ\cdot\text{KE}/L} = 4,394.8\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_max = 4,394.8$ N·m

> [!question]- Part 2. Find the maximum shear stress $\tau_{\max}$ in MPa and the maximum angle of twist $\phi_{\max}$ in degrees.
> **Hint**
>
> $\tau_{\max} = T_{\max}(d/2)/J$ and $\phi_{\max} = (T_{\max}L/(GJ))(180/\pi)$.
>
> **Work**
>
> $\tau_{\max} = 245.6$ MPa; $\phi_{\max} = 7.04^\circ$.
>
> **Answer:** $tau_max = 245.6$ MPa; $phi_max = 7.037$ deg

### SEP7

A steel cantilever beam ($L = 1.3$ m, $I = 6.0 \times 10^6\text{ mm}^4$, outer fiber distance $c = 60$ mm, $E = 200$ GPa) is struck at its free end by a mass $m = 20$ kg dropped from $h = 130$ mm ($g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the maximum bending stress $\sigma_{\max,a}$ at the fixed wall when the mass strikes the beam directly (in MPa).
> **Hint**
>
> $\Delta_{\text{st,beam}} = WL^3/(3EI)$, $n_a = 1 + \sqrt{1 + 2h/\Delta_{\text{st,beam}}}$, and $\sigma_{\max,a} = n_a W L c / I$.
>
> **Work**
>
> $W = 196.20$ N; $n_a = 47.61$; $\sigma_{\max,a} = 121.4$ MPa.
>
> **Answer:** $sigma_max_a = 121.4$ MPa

> [!question]- Part 2. Find the maximum bending stress $\sigma_{\max,b}$ at the fixed wall when a cushion spring of stiffness $k_s = 80$ kN/m is mounted in series at the beam tip (in MPa).
> **Hint**
>
> Add static deflections in series: $\Delta_{\text{st,total}} = \Delta_{\text{st,beam}} + W/k_s$, recompute $n_b$, and find $\sigma_{\max,b} = n_b W L c / I$.
>
> **Work**
>
> $n_b = 11.10$; $\sigma_{\max,b} = 28.3$ MPa.
>
> **Answer:** $sigma_max_b = 28.32$ MPa

### SEP8

A gray cast iron bracket ($S_{ut} = 260$ MPa, $S_{uc} = 750$ MPa) has a critical plane-stress point with $\sigma_x = 70$ MPa, $\sigma_y = -130$ MPa, and $\tau_{xy} = 90$ MPa.

> [!question]- Part 1. Find the in-plane principal stresses $\sigma_A$ (larger) and $\sigma_B$ (smaller) in MPa.
> **Hint**
>
> $\sigma_{\text{avg}} = (\sigma_x + \sigma_y)/2$, $R = \sqrt{((\sigma_x - \sigma_y)/2)^2 + \tau_{xy}^2}$, $\sigma_{A,B} = \sigma_{\text{avg}} \pm R$.
>
> **Work**
>
> $\sigma_{\text{avg}} = -30.0$ MPa; $R = 134.54$ MPa; $\sigma_A = 104.54$ MPa; $\sigma_B = -164.54$ MPa.
>
> **Answer:** $sigma_A = 104.5$ MPa; $sigma_B = -164.5$ MPa

> [!question]- Part 2. Compute the static factor of safety by Brittle Coulomb-Mohr ($N_{\text{BCM}}$) and Modified Mohr ($N_{\text{MM}}$).
> **Hint**
>
> In Quadrant IV with $|\sigma_B/\sigma_A| > 1$: $1/N_{\text{BCM}} = \sigma_A/S_{ut} - \sigma_B/S_{uc}$ and $1/N_{\text{MM}} = \frac{S_{uc}-S_{ut}}{S_{uc}S_{ut}}\sigma_A - \sigma_B/S_{uc}$.
>
> **Work**
>
> $|\sigma_B/\sigma_A| = 1.57 > 1$; $N_{\text{BCM}} = 1.61$; $N_{\text{MM}} = 2.07$.
>
> **Answer:** $N_BCM = 1.609$ -; $N_MM = 2.074$ -


## Terms

> [!question]- SET1. Elastic strain energy ($U$)
> Recoverable internal work stored in a linear-elastic body deformed slowly from zero to its final load.

> [!question]- SET2. Modulus of resilience ($u_r$) vs. modulus of toughness ($u_t$)
> Modulus of resilience $u_r = S_y^2/(2E)$ is the maximum elastic strain energy per unit volume without permanent set; modulus of toughness $u_t$ is the total strain energy per unit volume absorbed up to fracture.

> [!question]- SET3. Volumetric ($u_v$) vs. distortional ($u_d$) strain energy density
> $u_v$ is hydrostatic volume-change energy driven by mean stress $\sigma_m = \frac{1}{3}(\sigma_1+\sigma_2+\sigma_3)$; $u_d$ is deviatoric shape-change energy driven by stress differences, which governs ductile yielding.

> [!question]- SET4. Shear form factor ($\kappa$)
> Cross-section factor accounting for non-uniform transverse shear stress in $U_{\text{shear}}$: $6/5$ (solid rectangle), $10/9$ (solid circle), $2.0$ (thin-walled circular tube), and $A/A_{\text{web}}$ (wide-flange I-beam).

> [!question]- SET5. Dummy load ($Q$) or dummy couple ($M_0$)
> A fictitious symbolic force or couple placed where no real load acts so Castigliano's derivative can extract translation or slope (in radians), then set to zero immediately after differentiating.

> [!question]- SET6. Theorem of least work (Menabrea's theorem)
> For a statically indeterminate linear-elastic structure on unyielding supports, the true redundant reactions $R_j$ minimize total strain energy: $\partial U/\partial R_j = 0$.

> [!question]- SET7. Impact amplification factor ($n$)
> Dimensionless ratio of maximum dynamic deflection, stress, or force to the corresponding static value under weight $W = mg$: $n = \Delta_{\max}/\Delta_{\text{st}} = \sigma_{\max}/\sigma_{\text{st}} = F_{\text{dyn}}/W$.

> [!question]- SET8. Reduced-shank bolt principle
> Turning a shock-loaded bolt shank down to the thread root diameter equalizes stress along the entire shank, increasing the volume working at $\sigma_{\max}$ and raising impact energy capacity.

> [!question]- SET9. Rayleigh's effective-mass correction ($\eta$)
> Factor $\eta = 1/(1 + \alpha m_b/m)$ reducing striker kinetic energy when the struck member's mass $m_b$ is non-negligible ($\alpha = 1/3$ axial rod, $33/140$ cantilever tip, $17/35$ simple beam midspan).

> [!question]- SET10. Ductile vs. brittle classification for static failure theories
> Ductile metals ($\varepsilon_f \ge 5\%$) fail by shear yielding and resist hydrostatic pressure; brittle materials ($\varepsilon_f < 5\%$, such as gray cast iron) fail by fracture with $S_{uc} > S_{ut}$.


## Theory check

> [!question]- SEC1. Why can you not add the strain energies of two loads $P_1$ and $P_2$ applied separately to get $U(P_1 + P_2)$?
> Strain energy is quadratic in load ($U \propto P^2$), not linear. Applying both loads together creates a cross term $U_{12}$ equal to the work of $P_1$ riding through the deflection caused by $P_2$.

> [!question]- SEC2. Under pure hydrostatic compression $\sigma_1 = \sigma_2 = \sigma_3 = -p$, what happens to $u_v$, $u_d$, and ductile yielding?
> $u_v = \frac{3(1-2\nu)}{2E}p^2 > 0$ (for $\nu < 0.5$), while every stress difference vanishes so $u_d = 0$ and $\sigma_{\text{vm}} = 0$. Ductile metals do not yield under pure hydrostatic pressure.

> [!question]- SEC3. When using a dummy load $Q$ in Castigliano's second theorem, why must you set $Q = 0$ after differentiating rather than before?
> Setting $Q = 0$ before differentiating erases $Q$ from $M$ or $N$ so $\partial M/\partial Q$ falsely becomes zero. Differentiating first captures the unit-load influence before removing the fictitious load.

> [!question]- SEC4. Why does releasing a weight $W$ from $h = 0$ (just touching a spring) produce $\Delta_{\max} = 2\Delta_{\text{st}}$ instead of $\Delta_{\text{st}}$?
> At $\Delta_{\text{st}}$, gravity has done work $W\Delta_{\text{st}}$ while the spring has stored only $\frac{1}{2}W\Delta_{\text{st}}$. The excess kinetic energy carries the mass past equilibrium until $\frac{1}{2}k\Delta_{\max}^2 = W\Delta_{\max}$, giving $\Delta_{\max} = 2\Delta_{\text{st}}$.

> [!question]- SEC5. Why does thickening 75% of an axially struck rod while leaving a short thin neck increase the peak impact stress?
> The thicker segment stiffens the rod (reducing $\Delta_{\text{st}}$) and absorbs little energy at lower stress, forcing the small neck volume to absorb most of the shock energy and raising peak stress.

> [!question]- SEC6. How do Tresca and von Mises compare in pure shear, uniaxial tension, and equal biaxial tension?
> In pure shear, Tresca predicts $S_{sy} = 0.500 S_y$ vs. von Mises $S_{sy} = 0.577 S_y$, making Tresca up to $15.5\%$ more conservative. They agree identically at uniaxial tension and equal biaxial tension.

> [!question]- SEC7. Why do modern design codes drop Haigh (total strain energy) and St. Venant (max principal strain) for ductile metals?
> Haigh retains $u_v$ and falsely predicts yielding under pure hydrostatic compression ($\approx 0.91 S_y$ at $\nu = 0.30$); St. Venant overpredicts strength in Quadrant I biaxial tension ($S_y/(1-\nu) \approx 1.43 S_y$).

> [!question]- SEC8. In Quadrant IV ($\sigma_A > 0 > \sigma_B$) for gray cast iron, how do Rankine, Modified Mohr, and Brittle Coulomb-Mohr rank in safety factor $N$, and when do MM and Rankine agree?
> Always $N_{\text{BCM}} \le N_{\text{MM}} \le N_{\text{MNS}}$ (Rankine is unconservative; BCM is conservative; MM fits test data best). Modified Mohr matches Rankine whenever $|\sigma_B/\sigma_A| \le 1$.
