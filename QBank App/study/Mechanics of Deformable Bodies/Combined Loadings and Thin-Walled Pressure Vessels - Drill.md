---
type: drill-set
generated: drill_to_md
drill: def-combined-loadings-and-thin-walled
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Combined Loadings and Thin-Walled Pressure Vessels"
companion: "[[Combined Loadings and Thin-Walled Pressure Vessels - Reviewer]]"
tags:
  - drill
---
# Combined Loadings and Thin-Walled Pressure Vessels - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Combined Loadings and Thin-Walled Pressure Vessels - Reviewer]].

## Formulas from memory

> [!question]- CLF1. Hoop stress $\sigma_h$ and longitudinal stress $\sigma_L$ in a closed thin-walled cylinder, and wall stress $\sigma_{\text{sphere}}$ in a thin sphere ($r/t \ge 10$)
> $$\sigma_h = \frac{pr}{t} = \frac{pD}{2t}, \qquad \sigma_L = \frac{pr}{2t} = \frac{pD}{4t}, \qquad \sigma_{\text{sphere}} = \frac{pr}{2t} = \frac{pD}{4t}$$ where $p$ is internal gauge pressure, $r = D/2$ is inside radius, and $t$ is wall thickness.

> [!question]- CLF2. In-plane maximum shear stress $\tau_{\text{in-plane}}$ and absolute maximum shear stress $\tau_{\text{abs}}$ at the outer surface of a closed thin cylinder and a thin sphere
> Closed cylinder ($\sigma_1 = \sigma_h, \sigma_2 = \sigma_L, \sigma_3 = 0$): $$\tau_{\text{in-plane}} = \frac{\sigma_h - \sigma_L}{2} = \frac{pr}{4t}, \qquad \tau_{\text{abs}} = \frac{\sigma_h - 0}{2} = \frac{pr}{2t}$$ Thin sphere: $\tau_{\text{in-plane}} = 0$ and $\tau_{\text{abs}} = \frac{pr}{4t}$.

> [!question]- CLF3. Required wall thickness and safe working pressure for a riveted or welded cylinder with longitudinal seam efficiency $\eta_l$ and circumferential seam efficiency $\eta_c$ (and a sphere with $\eta$)
> Longitudinal seam (carries $\sigma_h$): $$t = \frac{pD}{2\sigma_{\text{all}}\eta_l}, \quad p = \frac{2t\sigma_{\text{all}}\eta_l}{D}$$ Circumferential seam (carries $\sigma_L$): $$t = \frac{pD}{4\sigma_{\text{all}}\eta_c}, \quad p = \frac{4t\sigma_{\text{all}}\eta_c}{D}$$ Sphere: $t = \frac{pD}{4\sigma_{\text{all}}\eta}$. The smaller working pressure governs.

> [!question]- CLF4. Biaxial hoop and longitudinal strains ($\varepsilon_h, \varepsilon_L$), diameter/length changes ($\delta D, \delta L$), and volumetric strain ($\delta V/V$) of a closed thin cylinder and thin sphere
> Closed cylinder: $$\varepsilon_h = \frac{\sigma_h - \nu\sigma_L}{E} = \frac{pr}{2tE}(2 - \nu), \qquad \varepsilon_L = \frac{\sigma_L - \nu\sigma_h}{E} = \frac{pr}{2tE}(1 - 2\nu)$$ $$\delta D = D\varepsilon_h, \qquad \delta L = L\varepsilon_L, \qquad \frac{\delta V}{V} = 2\varepsilon_h + \varepsilon_L = \frac{pr}{2tE}(5 - 4\nu)$$ Sphere: $\varepsilon = \frac{pr}{2tE}(1 - \nu)$, $\delta D = D\varepsilon$, and $\frac{\delta V}{V} = 3\varepsilon$.

> [!question]- CLF5. Hydrostatic gauge pressure $p$ and minimum wall thickness $t_{\min}$ for a ring at depth $h$ in an open-top vertical liquid tank of diameter $D$
> $$p = \gamma h, \qquad t_{\min} = \frac{\gamma h D}{2\sigma_{\text{all}}\eta}$$ Evaluate $h$ at the lower edge of each ring (for water, $\gamma = 9.81\text{ kN/m}^3$ or $62.4\text{ lb/ft}^3 = 0.433\text{ psi/ft}$).

> [!question]- CLF6. Lame equations for hoop stress $\sigma_h$ and radial stress $\sigma_r$ at radius $r$ in a thick-walled cylinder ($r_i, r_o$) under internal pressure $p_i$ ($p_o = 0$), plus maximum inner hoop stress
> $$\sigma_h = \frac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 + \frac{r_o^2}{r^2}\right), \qquad \sigma_r = \frac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 - \frac{r_o^2}{r^2}\right)$$ Peak hoop stress occurs at the inner surface ($r = r_i$): $\sigma_{h,\max} = p_i\frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$ and $\sigma_r = -p_i$.

> [!question]- CLF7. Combined axial and bending stress for an eccentric axial load $P$ at offset $e$ (general section, single-axis rectangle, and biaxial rectangle)
> General: $$\sigma = \frac{P}{A} \pm \frac{Pe\,c}{I} = \sigma_o \pm \sigma_b$$ Single-axis rectangle (depth $h$ in bending plane): $$\sigma = \frac{P}{A}\left(1 \pm \frac{6e}{h}\right)$$ Biaxial rectangle ($b \times h$): $$\sigma = \frac{P}{A}\left(1 \pm \frac{6e_x}{b} \pm \frac{6e_y}{h}\right)$$

> [!question]- CLF8. Kern (no-tension) limit $e_{\max}$ for a general section, rectangle, solid circle, hollow circle, and biaxial rectangle, plus neutral-axis distance $y_0$
> $$e_{\max} = \frac{Z}{A} = \frac{I}{Ac}$$ Rectangle: $e_{\max} = h/6$ (middle third). Solid circle: $e_{\max} = d/8$ (middle fourth). Hollow circle: $e_{\max} = \frac{D^2 + d^2}{8D}$. Biaxial rectangle: $\frac{6e_x}{b} + \frac{6e_y}{h} \le 1$. Neutral axis: $y_0 = \frac{I}{Ae} = \frac{r_g^2}{e}$ ($\frac{h^2}{12e}$ for a rectangle).

> [!question]- CLF9. Surface normal stress $\sigma$ and torsional shear stress $\tau$ on a solid circular shaft (diameter $d$) and hollow shaft ($d_o, d_i$) under axial load $P$, bending moment $M$, and torque $T$
> Solid shaft: $$\sigma = \frac{P}{A} \pm \frac{32M}{\pi d^3}, \qquad \tau = \frac{16T}{\pi d^3}$$ Hollow shaft ($Z = \frac{\pi(d_o^4 - d_i^4)}{32 d_o}$): $$\sigma = \frac{P}{A} \pm \frac{M}{Z}, \qquad \tau = \frac{T}{2Z}$$

> [!question]- CLF10. Principal stresses $\sigma_{1,2}$ and in-plane maximum shear stress $\tau_{\max}$ for (a) one normal stress $\sigma$ with shear $\tau$ and (b) general plane stress ($\sigma_x, \sigma_y, \tau_{xy}$)
> Single normal stress with shear: $$\sigma_{1,2} = \frac{\sigma}{2} \pm \sqrt{\left(\frac{\sigma}{2}\right)^2 + \tau^2}, \qquad \tau_{\max} = \sqrt{\left(\frac{\sigma}{2}\right)^2 + \tau^2}$$ General plane stress: $$\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

> [!question]- CLF11. Equivalent twisting moment $T_e$, equivalent bending moment $M_e$, and solid/hollow shaft diameter sizing formulas under combined bending $M$ and torque $T$
> $$T_e = \sqrt{M^2 + T^2}, \qquad M_e = \frac{1}{2}\left(M + \sqrt{M^2 + T^2}\right) = \frac{1}{2}(M + T_e)$$ Solid shaft: $d = \sqrt[3]{\frac{16T_e}{\pi\tau_{\text{all}}}}$ (shear) and $d = \sqrt[3]{\frac{32M_e}{\pi\sigma_{\text{all}}}}$ (normal). For a hollow shaft ($k = d_i/d_o$), divide inside the cube root by $(1 - k^4)$.

> [!question]- CLF12. Torsional shear stress in a thin-walled tube of mean radius $r$ and thickness $t$, and the Rankine and Tresca factors of safety from yield strength $\sigma_y$
> Thin-walled tube torsion: $$\tau = \frac{T}{2\pi r^2 t}$$ Factors of safety: $$N_{\text{Rankine}} = \frac{\sigma_y}{\sigma_1}, \qquad N_{\text{Tresca}} = \frac{\sigma_y / 2}{\tau_{\text{abs}}}$$ where $\tau_{\text{abs}} = \max\left(\frac{|\sigma_1 - \sigma_2|}{2}, \frac{|\sigma_1|}{2}, \frac{|\sigma_2|}{2}\right)$ on a free surface ($\sigma_3 = 0$).


## Problems with fresh numbers

### CLP1

A closed thin-walled steel cylindrical tank has inside diameter $D = 1200$ mm, wall thickness $t = 10$ mm, and length $L = 3.5$ m. It carries internal gauge pressure $p = 1.2$ MPa, with $E = 205$ GPa and $\nu = 0.32$.

> [!question]- Part 1. Find the hoop stress $\sigma_h$ and longitudinal stress $\sigma_L$ in MPa.
> **Hint**
>
> Use $r = D/2$, $\sigma_h = pr/t$, and $\sigma_L = pr/(2t)$.
>
> **Work**
>
> $r = 600.0\text{ mm}$, $\sigma_h = (1.2)(600.0)/10 = 72.00\text{ MPa}$, $\sigma_L = \sigma_h/2 = 36.00\text{ MPa}$.
>
> **Answer:** $sigma_h = 72.00$ MPa; $sigma_L = 36.00$ MPa

> [!question]- Part 2. Find the in-plane maximum shear stress $\tau_{\text{in-plane}}$ and absolute maximum shear stress $\tau_{\text{abs}}$ at the outer surface in MPa.
> **Hint**
>
> At the outer surface $\sigma_3 = 0$, so $\tau_{\text{in-plane}} = (\sigma_h - \sigma_L)/2$ and $\tau_{\text{abs}} = \sigma_h/2$.
>
> **Work**
>
> $\tau_{\text{in-plane}} = (72.00 - 36.00)/2 = 18.00\text{ MPa}$; $\tau_{\text{abs}} = 72.00/2 = 36.00\text{ MPa}$.
>
> **Answer:** $tau_in = 18.00$ MPa; $tau_abs = 36.00$ MPa

> [!question]- Part 3. Find the change in diameter $\delta D$ and change in length $\delta L$ in mm.
> **Hint**
>
> Use biaxial Hooke's law: $\varepsilon_h = (\sigma_h - \nu\sigma_L)/E$, $\varepsilon_L = (\sigma_L - \nu\sigma_h)/E$, $\delta D = D\varepsilon_h$, and $\delta L = L\varepsilon_L$.
>
> **Work**
>
> $\delta D = 1200\frac{ 72.00 - 0.32(36.00) }{ 205000 } = 0.354\text{ mm}$; $\delta L = 3.5(1000)\frac{ 36.00 - 0.32(72.00) }{ 205000 } = 0.221\text{ mm}$.
>
> **Answer:** $dD = 0.3540$ mm; $dL = 0.2213$ mm

### CLP2

A cylindrical boiler shell of inside diameter $D = 2.0$ m and plate thickness $t = 20$ mm has ultimate tensile strength $S_u = 400$ MPa and factor of safety $\text{FS} = 4.5$. The longitudinal seam efficiency is $\eta_l = 86\%$ and the circumferential seam efficiency is $\eta_c = 75\%$.

> [!question]- Part 1. Find the working pressure allowed by the longitudinal seam ($p_l$) and by the circumferential seam ($p_c$) in MPa.
> **Hint**
>
> $\sigma_{\text{all}} = S_u/\text{FS}$, $p_l = 2t\sigma_{\text{all}}\eta_l/D$, and $p_c = 4t\sigma_{\text{all}}\eta_c/D$.
>
> **Work**
>
> $\sigma_{\text{all}} = 400/4.5 = 88.89\text{ MPa}$; $p_l = \frac{2(20)(88.89)(86/100)}{ 2.0(1000) } = 1.53\text{ MPa}$; $p_c = \frac{4(20)(88.89)(75/100)}{ 2.0(1000) } = 2.67\text{ MPa}$.
>
> **Answer:** $p_l = 1.529$ MPa; $p_c = 2.667$ MPa

> [!question]- Part 2. What is the governing safe working pressure $p_{\text{safe}}$ in MPa?
> **Hint**
>
> Take the smaller of $p_l$ and $p_c$.
>
> **Work**
>
> $p_{\text{safe}} = \min(1.53, 2.67) = 1.53\text{ MPa}$.
>
> **Answer:** $p_safe = 1.529$ MPa

### CLP3

An open-top vertical cylindrical steel tank of diameter $D = 16$ m and total height $H = 10$ m is filled to the brim with water ($\gamma = 9.81\text{ kN/m}^3$) and built in $5$ equal-height rings. The allowable hoop stress is $\sigma_{\text{all}} = 90$ MPa and the joint efficiency is $\eta = 90\%$.

> [!question]- Part 1. Find the hydrostatic gauge pressure at the bottom of the tank ($p_{\text{bot}}$) in MPa.
> **Hint**
>
> $p = \gamma H$, with $1\text{ kPa} = 0.001\text{ MPa}$.
>
> **Work**
>
> $p_{\text{bot}} = 9.81(10)/1000 = 0.0981\text{ MPa}$.
>
> **Answer:** $p_bot = 0.09810$ MPa

> [!question]- Part 2. Find the minimum required plate thickness for the top ring ($t_{\text{top}}$) and the bottom ring ($t_{\text{bot}}$) in mm.
> **Hint**
>
> Size each ring at its lower edge: $h_{\text{top}} = H/n$, $t = pD/(2\sigma_{\text{all}}\eta)$.
>
> **Work**
>
> Top ring lower edge $h = 2.00\text{ m}$ gives $t_{\text{top}} = \frac{ 0.01962(16000) }{ 2(90)(90/100) } = 1.94\text{ mm}$; bottom ring ($h = 10\text{ m}$) gives $t_{\text{bot}} = 9.69\text{ mm}$.
>
> **Answer:** $t_top = 1.938$ mm; $t_bot = 9.689$ mm

### CLP4

A thick-walled hydraulic pipe has inner radius $r_i = 45$ mm and outer radius $r_o = 70$ mm, and carries internal gauge pressure $p_i = 25$ MPa (external pressure $p_o = 0$).

> [!question]- Part 1. Using the Lame equations, find the hoop stress at the inner surface ($\sigma_{h,\text{in}}$) and at the outer surface ($\sigma_{h,\text{out}}$) in MPa.
> **Hint**
>
> $\sigma_{h,\text{in}} = p_i(r_o^2 + r_i^2)/(r_o^2 - r_i^2)$ and $\sigma_{h,\text{out}} = 2p_i r_i^2/(r_o^2 - r_i^2)$.
>
> **Work**
>
> $\sigma_{h,\text{in}} = 25\frac{ 70^2 + 45^2 }{ 70^2 - 45^2 } = 60.22\text{ MPa}$; $\sigma_{h,\text{out}} = \frac{ 2(25)(45^2) }{ 70^2 - 45^2 } = 35.22\text{ MPa}$.
>
> **Answer:** $sigma_h_in = 60.22$ MPa; $sigma_h_out = 35.22$ MPa

> [!question]- Part 2. Find the thin-wall inside-radius estimate $\sigma_{h,\text{thin}} = p_i r_i / t$ in MPa and the percentage by which it underestimates $\sigma_{h,\text{in}}$.
> **Hint**
>
> $t = r_o - r_i$ and $\text{percent low} = (\sigma_{h,\text{in}} - \sigma_{h,\text{thin}})/\sigma_{h,\text{in}} \times 100\%$.
>
> **Work**
>
> $t = 25\text{ mm}$, $\sigma_{h,\text{thin}} = 25(45)/25 = 45.00\text{ MPa}$; error $= (60.22 - 45.00)/60.22 \times 100 = 25.3\%$.
>
> **Answer:** $sigma_thin = 45.00$ MPa; $pct_low = 25.27$ %

### CLP5

A short rectangular post of width $b = 400$ mm and depth $h = 440$ mm carries a compressive load $P = 550$ kN at eccentricity $e = 110$ mm along the $h$ direction. Take compressive stress as positive and tensile stress as negative.

> [!question]- Part 1. Find the stress at the near edge ($\sigma_{\text{near}}$) and at the far edge ($\sigma_{\text{far}}$) in MPa.
> **Hint**
>
> $\sigma_o = P/A$, $\sigma_b = Pe/Z$ with $Z = bh^2/6$, $\sigma_{\text{near}} = \sigma_o + \sigma_b$, and $\sigma_{\text{far}} = \sigma_o - \sigma_b$.
>
> **Work**
>
> $\sigma_o = 550000/(400\times440) = 3.12\text{ MPa}$; $\sigma_b = \sigma_o(6\times110/440) = 4.69\text{ MPa}$; $\sigma_{\text{near}} = 7.81\text{ MPa}$, $\sigma_{\text{far}} = -1.56\text{ MPa}$.
>
> **Answer:** $sigma_near = 7.812$ MPa; $sigma_far = -1.562$ MPa

> [!question]- Part 2. Find the maximum eccentricity that avoids tension ($e_{\max}$) and the distance of the zero-stress line from the centroid ($y_0$) in mm.
> **Hint**
>
> For a rectangle, $e_{\max} = h/6$ and $y_0 = h^2/(12e)$.
>
> **Work**
>
> $e_{\max} = 440/6 = 73.3\text{ mm}$; $y_0 = 440^2/(12\times110) = 146.7\text{ mm}$.
>
> **Answer:** $e_max = 73.33$ mm; $y0 = 146.7$ mm

### CLP6

A solid circular shaft of diameter $d = 40$ mm carries an axial tensile load $P = 11$ kN, a bending moment $M = 450$ N$\cdot$m, and a steady torque $T = 240$ N$\cdot$m. The material yield strength is $\sigma_y = 250$ MPa.

> [!question]- Part 1. At the critical tension point on the shaft surface, find the combined normal stress $\sigma$ and torsional shear stress $\tau$ in MPa.
> **Hint**
>
> $\sigma = P/A + 32M/(\pi d^3)$ and $\tau = 16T/(\pi d^3)$ (convert $P$ to N and $M, T$ to N$\cdot$mm).
>
> **Work**
>
> $\sigma_o = 8.75\text{ MPa}$, $\sigma_b = 71.62\text{ MPa}$, $\sigma = 80.37\text{ MPa}$; $\tau = 19.10\text{ MPa}$.
>
> **Answer:** $sigma = 80.37$ MPa; $tau = 19.10$ MPa

> [!question]- Part 2. Find the maximum principal stress $\sigma_1$ and maximum shear stress $\tau_{\max}$ in MPa.
> **Hint**
>
> $\tau_{\max} = \frac{1}{2}\sqrt{\sigma^2 + 4\tau^2}$ and $\sigma_1 = \sigma/2 + \tau_{\max}$.
>
> **Work**
>
> $\tau_{\max} = \frac{1}{2}\sqrt{ 80.37^2 + 4(19.10)^2 } = 44.5\text{ MPa}$; $\sigma_1 = 80.37/2 + 44.5 = 84.7\text{ MPa}$.
>
> **Answer:** $sigma_1 = 84.68$ MPa; $tau_max = 44.49$ MPa

> [!question]- Part 3. Find the factor of safety by the maximum normal stress theory ($N_{\text{Rankine}}$) and by the maximum shear stress theory ($N_{\text{Tresca}}$).
> **Hint**
>
> $N_{\text{Rankine}} = \sigma_y / \sigma_1$ and $N_{\text{Tresca}} = (\sigma_y / 2) / \tau_{\max}$.
>
> **Work**
>
> $N_{\text{Rankine}} = 250/84.7 = 2.95$; $N_{\text{Tresca}} = (250/2)/44.5 = 2.81$.
>
> **Answer:** $N_Rankine = 2.952$; $N_Tresca = 2.809$

### CLP7

A solid circular shaft carries a bending moment $M = 2.0$ kN$\cdot$m and a torque $T = 1.2$ kN$\cdot$m. The allowable stresses are $\tau_{\text{all}} = 70$ MPa in shear and $\sigma_{\text{all}} = 80$ MPa in tension.

> [!question]- Part 1. Find the equivalent twisting moment $T_e$ and equivalent bending moment $M_e$ in kN$\cdot$m.
> **Hint**
>
> $T_e = \sqrt{M^2 + T^2}$ and $M_e = \frac{1}{2}(M + T_e)$.
>
> **Work**
>
> $T_e = \sqrt{ 2.0^2 + 1.2^2 } = 2.33\text{ kN}\cdot\text{m}$; $M_e = \frac{1}{2}(2.0 + 2.33) = 2.17\text{ kN}\cdot\text{m}$.
>
> **Answer:** $T_e = 2.332$ kN*m; $M_e = 2.166$ kN*m

> [!question]- Part 2. Find the required shaft diameter by shear ($d_{\text{shear}}$), by normal stress ($d_{\text{norm}}$), and the governing minimum diameter ($d_{\text{gov}}$) in mm.
> **Hint**
>
> $d_{\text{shear}} = \sqrt[3]{16T_e/(\pi\tau_{\text{all}})}$ and $d_{\text{norm}} = \sqrt[3]{32M_e/(\pi\sigma_{\text{all}})}$, with moments in N$\cdot$mm; take the larger diameter.
>
> **Work**
>
> $d_{\text{shear}} = \sqrt[3]{\frac{16(2.33\times 10^6)}{\pi(70)}} = 55.4\text{ mm}$; $d_{\text{norm}} = \sqrt[3]{\frac{32(2.17\times 10^6)}{\pi(80)}} = 65.1\text{ mm}$; $d_{\text{gov}} = 65.1\text{ mm}$.
>
> **Answer:** $d_shear = 55.36$ mm; $d_norm = 65.09$ mm; $d_gov = 65.09$ mm

### CLP8

A closed thin-walled steel tube of mean radius $r = 95$ mm and wall thickness $t = 5.0$ mm carries internal gauge pressure $p = 3.8$ MPa and torque $T = 1.2$ kN$\cdot$m. The yield strength is $\sigma_y = 250$ MPa.

> [!question]- Part 1. Find the in-plane principal stresses $\sigma_1$ and $\sigma_2$ at the outer surface in MPa.
> **Hint**
>
> Compute $\sigma_h = pr/t$, $\sigma_L = pr/(2t)$, and $\tau = T/(2\pi r^2 t)$, then $\sigma_{1,2} = \frac{\sigma_h + \sigma_L}{2} \pm \sqrt{(\frac{\sigma_h - \sigma_L}{2})^2 + \tau^2}$.
>
> **Work**
>
> $\sigma_h = 72.20\text{ MPa}$, $\sigma_L = 36.10\text{ MPa}$, $\tau = 4.23\text{ MPa}$; $\sigma_{\text{avg}} = 54.15$, $R = 18.54$, so $\sigma_1 = 72.69\text{ MPa}$ and $\sigma_2 = 35.61\text{ MPa}$.
>
> **Answer:** $sigma_1 = 72.69$ MPa; $sigma_2 = 35.61$ MPa

> [!question]- Part 2. Find the absolute maximum shear stress $\tau_{\text{abs}}$ in MPa and the factor of safety $N_{\text{Tresca}}$ by the maximum shear stress theory.
> **Hint**
>
> Because $\sigma_1 > \sigma_2 > 0 = \sigma_3$ at the outer surface, $\tau_{\text{abs}} = (\sigma_1 - 0)/2$ and $N_{\text{Tresca}} = (\sigma_y/2)/\tau_{\text{abs}}$.
>
> **Work**
>
> $\tau_{\text{abs}} = 72.69/2 = 36.34\text{ MPa}$; $N_{\text{Tresca}} = (250/2)/36.34 = 3.44$.
>
> **Answer:** $tau_abs = 36.34$ MPa; $N_Tresca = 3.439$


## Terms

> [!question]- CLT1. Superposition (of stresses)
> For a linear elastic member undergoing small deformations, the total stress at a point equals the algebraic sum of the stresses caused by each load acting alone. Normal stresses add to normal stresses, and shear stresses add to shear stresses on the same face.

> [!question]- CLT2. Thin-walled pressure vessel
> A closed pressurized shell with $r/t \ge 10$ (inside radius $r$, wall thickness $t$). Wall stress is treated as uniform through the thickness, radial stress ($-p$ inside to $0$ outside) is neglected, and $p$ is always gauge pressure.

> [!question]- CLT3. Hoop (circumferential or tangential) stress ($\sigma_h$)
> The tensile normal stress acting around the circumference of a pressurized cylinder across a longitudinal cut, given by $\sigma_h = pr/t$. It is twice the longitudinal stress and governs wall thickness.

> [!question]- CLT4. Longitudinal (axial) stress ($\sigma_L$)
> The tensile normal stress acting along the axis of a closed pressurized cylinder across a transverse cut, given by $\sigma_L = pr/(2t)$. It is zero in open-ended vessels or base-supported liquid tanks.

> [!question]- CLT5. Joint (seam) efficiency ($\eta$)
> The ratio of the strength of a riveted or welded seam to the strength of the solid plate. Longitudinal seams carry $\sigma_h$ ($\eta_l$) while circumferential seams carry $\sigma_L$ ($\eta_c$).

> [!question]- CLT6. Thick-walled (Lame) cylinder
> A pressurized cylinder with $r/t < 10$, where stress varies through the wall thickness. Hoop stress peaks at the inner surface, radial stress is compressive ($-p_i$ inside to $0$ outside), and $\sigma_h + \sigma_r$ is constant across the wall.

> [!question]- CLT7. Eccentric axial load and eccentricity ($e$)
> An axial force $P$ parallel to a member's longitudinal axis whose line of action is offset by distance $e$ from the centroidal axis. It is statically equivalent to a centred axial load $P$ plus a bending moment $M = Pe$.

> [!question]- CLT8. Kern (core) of a cross-section
> The central zone of a cross-section ($e \le Z/A$) within which a compressive axial load produces no tensile stress anywhere in the section (a rhombus of semi-diagonals $b/6, h/6$ for a rectangle, or a circle of radius $d/8$ for a solid circle).

> [!question]- CLT9. Equivalent twisting moment ($T_e$)
> The single torque $T_e = \sqrt{M^2 + T^2}$ that alone produces the same maximum shear stress in a circular shaft as combined bending moment $M$ and torque $T$. Used with the Tresca (Guest) criterion for ductile shafts.

> [!question]- CLT10. Equivalent bending moment ($M_e$)
> The single bending moment $M_e = \frac{1}{2}(M + \sqrt{M^2 + T^2})$ that alone produces the same maximum normal stress in a circular shaft as combined bending moment $M$ and torque $T$. Used with the Rankine criterion for brittle shafts.


## Theory check

> [!question]- CLC1. Why does a closed thin cylindrical vessel fail first by splitting along a longitudinal line, and why does a sphere need half the wall thickness of a cylinder of the same radius and pressure?
> In a closed cylinder, hoop stress ($\sigma_h = pr/t$) acts across a longitudinal cut and is twice the longitudinal stress ($\sigma_L = pr/(2t)$), so the cylinder splits longitudinally first. A sphere carries $\sigma = pr/(2t)$ in every direction, half the cylinder's peak stress, so it needs half the wall thickness.

> [!question]- CLC2. Why is the longitudinal seam of a boiler shell built stronger than the circumferential seam, and how do you decide which seam governs safe working pressure?
> The longitudinal seam resists the hoop stress ($pr/t$), which is twice the longitudinal stress ($pr/(2t)$) carried by the circumferential seam. Always compute both $p_l = 2t\sigma_{\text{all}}\eta_l/D$ and $p_c = 4t\sigma_{\text{all}}\eta_c/D$, and take the smaller pressure.

> [!question]- CLC3. Why is the hoop strain in a closed thin cylinder NOT $\sigma_h/E$, and how does that shortcut affect the calculated diameter change?
> The wall is in biaxial tension, so the longitudinal stress contracts the circumference through Poisson's ratio: $\varepsilon_h = (\sigma_h - \nu\sigma_L)/E$. For $\nu = 0.3$, $\varepsilon_h = 0.85\,\sigma_h/E$, so omitting $-\nu\sigma_L/E$ overstates radial expansion by about 18%.

> [!question]- CLC4. Give two situations where the longitudinal stress $\sigma_L$ in a thin cylindrical shell is zero.
> An open-ended cylinder (or one where the end pressure force is carried externally by a piston rod or tie rods) and an open-top vertical liquid storage tank supported on its base both have $\sigma_L = 0$.

> [!question]- CLC5. Why does the thin-wall formula $pr_i/t$ become unsafe when $r/t < 10$, and where does the peak stress occur in a thick-walled cylinder?
> Below $r/t = 10$, hoop stress is no longer uniform and radial compression ($-p_i$ at the inner wall) is non-negligible. The Lame equations show that hoop stress peaks at the inner surface, and $pr_i/t$ underestimates that peak by more than 5% (up to 40% at $r_o/r_i = 2$).

> [!question]- CLC6. For a short rectangular column under an eccentric compressive load, what happens when $e > h/6$, and where does the neutral (zero-stress) axis sit?
> Once $e > h/6$ (outside the kern), bending stress exceeds direct compression and tension develops on the far edge. The zero-stress line moves inside the section at distance $y_0 = h^2/(12e)$ from the centroid on the side away from the load.

> [!question]- CLC7. Why can normal stress $\sigma$ and torsional shear stress $\tau$ on a shaft surface never be added directly, and why does transverse shear $V$ rarely govern a slender shaft?
> Normal and shear stresses are orthogonal components on a stress element and must be combined via $\tau_{\max} = \sqrt{(\sigma/2)^2 + \tau^2}$. Transverse shear $V$ peaks at the neutral axis where bending stress is zero, and is zero at the outer fibres where bending stress peaks.

> [!question]- CLC8. In a closed thin-walled tube carrying internal pressure and torque where both in-plane principal stresses are positive ($\sigma_1 > \sigma_2 > 0$), why can in-plane shear $R = (\sigma_1 - \sigma_2)/2$ underestimate the Tresca shear stress?
> At the outer surface, the radial principal stress is $\sigma_3 = 0$. Ranking all three principal stresses ($\sigma_1 > \sigma_2 > 0$) gives an absolute maximum shear stress of $\tau_{\text{abs}} = (\sigma_1 - 0)/2 = \sigma_1/2$, which is strictly larger than the in-plane value $(\sigma_1 - \sigma_2)/2$.
