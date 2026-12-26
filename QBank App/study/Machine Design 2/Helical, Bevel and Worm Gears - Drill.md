---
type: drill-set
generated: drill_to_md
drill: md2-helical-bevel-worm
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 29-31 and Llovido Sec. M-O: Helical, Bevel and Worm Gears"
companion: "[[Helical, Bevel and Worm Gears]]"
tags:
  - drill
---
# Helical, Bevel and Worm Gears - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Helical, Bevel and Worm Gears]].

## Formulas from memory

> [!question]- HBF1. Formative number of teeth, helical and bevel
> helical $T_E = T/\cos^3\alpha$; bevel $T_E = T\sec\theta_P$

> [!question]- HBF2. Helical axial thrust and normal pitch
> $W_A = W_T\tan\alpha$; $p_N = p_c\cos\alpha$; $\tan\phi_N = \tan\phi\cos\alpha$

> [!question]- HBF3. Minimum face width of a helical gear
> $b = 1.15\pi m/\tan\alpha$; herringbone $2.3\pi m/\tan\alpha$

> [!question]- HBF4. Helical Lewis and wear load
> $W_T = (\sigma_oC_v)b\pi my'$; $W_w = D_PbQK/\cos^2\alpha$

> [!question]- HBF5. Pitch angle of a bevel pinion
> $\tan\theta_{P1} = \sin\theta_S/(V.R. + \cos\theta_S)$; at 90°, $\tan\theta_{P1} = T_P/T_G$

> [!question]- HBF6. Bevel Lewis equation
> $W_T = (\sigma_oC_v)b\pi my'(L - b)/L$

> [!question]- HBF7. Bevel cone distance and outside diameter
> $L = D_P/(2\sin\theta_{P1})$; $D_O = D_P + 2a\cos\theta_P$

> [!question]- HBF8. Bevel mean radius and force components
> $R_m = (D_P/2)(L - b/2)/L$; $W_{RH} = W_T\tan\phi\sin\theta_{P1}$; $W_{RV} = W_T\tan\phi\cos\theta_{P1}$

> [!question]- HBF9. Worm lead, lead angle, velocity ratio
> $l = p_an$; $\tan\lambda = l/\pi D_W = mn/D_W$; $V.R. = T_G/n$

> [!question]- HBF10. Worm efficiency
> $\eta = \tan\lambda(\cos\phi - \mu\tan\lambda)/(\cos\phi\tan\lambda + \mu)$; square thread $\tan\lambda/\tan(\lambda + \phi_1)$

> [!question]- HBF11. Worm forces
> $W_T = 2T/D_W$; $W_A = W_T/\tan\lambda$; $W_R = W_A\tan\phi$

> [!question]- HBF12. Worm friction coefficient
> $\mu = 0.275/v_r^{0.25}$ (12 to 180 m/min); $\mu = 0.025 + v_r/18000$ (above 180); $v_r = \pi D_WN_W/\cos\lambda$

> [!question]- HBF13. Worm wear load and heat
> $W_w = D_GbK$; $Q_g = P(1 - \eta)$; $Q_d = A\Delta t\cdot 378$; best $\lambda$: $V.R. = \cot^3\lambda$

> [!question]- HBF14. Crossed helical gear shaft angle, 90° velocity ratio and efficiency
> Same hand $\Sigma = \psi_1 + \psi_2$, opposite $\Sigma = |\psi_1 - \psi_2|$; at $90^\circ$, $m_w = D_2\tan\psi_1/D_1$ and $e = (\cos\phi_n - f\cot\psi_1)/(\cos\phi_n + f\tan\psi_1)$


## Problems with fresh numbers

### HB1

A helical gear with 24 teeth and 180 mm pitch diameter transmits 30 kW at 1500 r.p.m. The helix angle is 25°.

> [!question]- Part 1. Find the formative number of teeth.
> **Hint**
>
> $T_E = T/\cos^3\alpha$
>
> **Work**
>
> $T_E = 32.2$
>
> **Answer:** $T_E = 32.24$

> [!question]- Part 2. Find the tangential load and the end thrust.
> **Hint**
>
> $W_T = T/(D/2)$; $W_A = W_T\tan\alpha$
>
> **Work**
>
> $W_T = 2,122$ N; $W_A = 990$ N
>
> **Answer:** $W_T = 2,122$ N; $W_A = 989.5$ N

### HB2

A helical pair has a 80 mm pinion, face width 32 mm, velocity ratio 3, helix angle 45°, pressure angle 20° in the plane of rotation. Both gears are steel with E = 200 kN/mm² and surface endurance limit 550 MPa.

> [!question]- Part 1. Find the load stress factor K.
> **Hint**
>
> $K = \frac{\sigma_{es}^2\sin\phi_N}{1.4}(1/E_P + 1/E_G)$ with $\tan\phi_N = \tan\phi\cos\alpha$
>
> **Work**
>
> $K = 0.539$ N/mm²
>
> **Answer:** $K = 0.5385$ N/mm²

> [!question]- Part 2. Find the limiting wear load.
> **Hint**
>
> $W_w = D_PbQK/\cos^2\alpha$
>
> **Work**
>
> $Q = 1.50$; $W_w = 4,136$ N
>
> **Answer:** $W_w = 4,136$ N

### HB3

A helical pinion of 24 teeth, module 6 mm, helix 30°, transmits 18 kW at 1800 r.p.m. Its shaft overhangs 150 mm; allowable shear stress 50 MPa.

> [!question]- Part 1. Find the tangential load and axial load.
> **Hint**
>
> $W_T = 2T/D_P$; $W_A = W_T\tan\alpha$
>
> **Work**
>
> $W_T = 1,326$ N; $W_A = 766$ N
>
> **Answer:** $W_T = 1,326$ N; $W_A = 765.7$ N

> [!question]- Part 2. Find the shaft diameter from the equivalent twisting moment.
> **Hint**
>
> $M = \sqrt{(W_T\times oh)^2 + (W_AD_P/2)^2}$; $T_e = \sqrt{M^2 + T^2}$
>
> **Work**
>
> $M = 206,442$; $T_e = 227,458$ N·mm; $d = 28.5$ mm
>
> **Answer:** $d = 28.51$ mm

### HB4

A 90° bevel pair has a pinion of 21 teeth and a gear of 46 teeth.

> [!question]- Part 1. Find the pitch angles of the pinion and gear.
> **Hint**
>
> $\theta_{P1} = \tan^{-1}(T_P/T_G)$
>
> **Work**
>
> $\theta_{P1} = 24.54°$; $\theta_{P2} = 65.46°$
>
> **Answer:** $θ_P1 = 24.54$ °; $θ_P2 = 65.46$ °

> [!question]- Part 2. Find the formative numbers of teeth.
> **Hint**
>
> $T_E = T\sec\theta_P$
>
> **Work**
>
> $T_{EP} = 23.1$; $T_{EG} = 110.8$
>
> **Answer:** $T_EP = 23.08$; $T_EG = 110.8$

### HB5

A 90° bevel pinion has 30 teeth, module 8 mm, mating with a 46 tooth gear. Addendum = 1 m; face width = L/4.

> [!question]- Part 1. Find the slant height and face width.
> **Hint**
>
> $L = D_P/(2\sin\theta_{P1})$
>
> **Work**
>
> $L = 219.7$ mm; $b = 54.9$ mm
>
> **Answer:** $L = 219.7$ mm; $b = 54.92$ mm

> [!question]- Part 2. Find the outside diameter of the pinion.
> **Hint**
>
> $D_O = D_P + 2a\cos\theta_{P1}$
>
> **Work**
>
> $D_O = 253.4$ mm
>
> **Answer:** $D_O = 253.4$ mm

### HB6

A 90° bevel pinion of 180 mm pitch diameter, velocity ratio 3, transmits 37.5 kW at 750 r.p.m.; pressure angle 20°; face width = L/3; overhang 150 mm; allowable shear stress 45 MPa.

> [!question]- Part 1. Find the mean radius and the tangential force at the mean radius.
> **Hint**
>
> $R_m = (D_P/2)(L - b/2)/L$; $W_T = T/R_m$
>
> **Work**
>
> $L = 284.6$; $R_m = 75.0$ mm; $W_T = 6,366$ N
>
> **Answer:** $R_m = 75.00$ mm; $W_T = 6,366$ N

> [!question]- Part 2. Find the axial and radial forces on the pinion shaft.
> **Hint**
>
> $W_{RH} = W_T\tan\phi\sin\theta_{P1}$; $W_{RV} = W_T\tan\phi\cos\theta_{P1}$
>
> **Work**
>
> $W_{RH} = 733$ N; $W_{RV} = 2,198$ N
>
> **Answer:** $W_RH = 732.7$ N; $W_RV = 2,198$ N

> [!question]- Part 3. Find the pinion shaft diameter.
> **Hint**
>
> $M_1 = W_{RV}\times oh - W_{RH}R_m$; $M_2 = W_T\times oh$; $T_e = \sqrt{M^2 + T^2}$
>
> **Work**
>
> $M = 993,676$; $T_e = 1,102,436$ N·mm; $d = 50.0$ mm
>
> **Answer:** $d = 49.97$ mm

### HB7

A 2-start worm of module 8 mm and 50 mm pitch diameter drives a 40 tooth wheel with 20° teeth; $\mu$ = 0.05.

> [!question]- Part 1. Find the lead angle.
> **Hint**
>
> $\tan\lambda = mn/D_W$
>
> **Work**
>
> $\lambda = 17.7°$
>
> **Answer:** $λ = 17.74$ °

> [!question]- Part 2. Find the velocity ratio and centre distance.
> **Hint**
>
> $V.R. = T_G/n$; $x = (D_W + D_G)/2$
>
> **Work**
>
> $V.R. = 20.0$; $x = 185.0$ mm
>
> **Answer:** $V.R. = 20.00$; $x = 185.0$ mm

> [!question]- Part 3. Find the efficiency.
> **Hint**
>
> $\eta = \tan\lambda(\cos\phi - \mu\tan\lambda)/(\cos\phi\tan\lambda + \mu)$
>
> **Work**
>
> $\eta = 84.3$ %
>
> **Answer:** $η = 84.28$ %

### HB8

A 3-start worm of 60 mm pitch diameter and module 6 mm transmits 15 kW at 2000 r.p.m. Pressure angle 20°; $\mu$ = 0.1.

> [!question]- Part 1. Find the tangential force on the worm.
> **Hint**
>
> $W_T = T/(D_W/2)$
>
> **Work**
>
> $T = 71,620$ N·mm; $W_T = 2,387$ N
>
> **Answer:** $W_T = 2,387$ N

> [!question]- Part 2. Find the axial thrust and the separating force.
> **Hint**
>
> $W_A = W_T/\tan\lambda$; $W_R = W_A\tan\phi$
>
> **Work**
>
> $\lambda = 16.7°$; $W_A = 7,958$ N; $W_R = 2,896$ N
>
> **Answer:** $W_A = 7,958$ N; $W_R = 2,896$ N

> [!question]- Part 3. Find the efficiency.
> **Hint**
>
> $\eta = \tan\lambda(\cos\phi - \mu\tan\lambda)/(\cos\phi\tan\lambda + \mu)$
>
> **Work**
>
> $\eta = 71.5$ %
>
> **Answer:** $η = 71.46$ %

### HB9

A worm drive has velocity ratio 10 and centre distance 225 mm. Choose the lead angle for the smallest $x/l_N$.

> [!question]- Part 1. Find the best lead angle.
> **Hint**
>
> $V.R. = \cot^3\lambda$
>
> **Work**
>
> $\lambda = 24.9°$
>
> **Answer:** $λ = 24.90$ °

> [!question]- Part 2. Find the normal lead and the axial lead.
> **Hint**
>
> $x/l_N = \frac{1}{2\pi}(1/\sin\lambda + V.R./\cos\lambda)$; $l = l_N/\cos\lambda$
>
> **Work**
>
> $x/l_N = 2.13$; $l_N = 105.5$ mm; $l = 116.3$ mm
>
> **Answer:** $l_N = 105.5$ mm; $l = 116.3$ mm

### HB10

A worm drive transmits 8000 W with the worm at 1400 r.p.m., worm pitch diameter 73.24 mm, lead angle 23.6°, wheel pitch diameter 350 mm. Allow 25% overload.

> [!question]- Part 1. Find the rubbing speed and the efficiency from the friction angle.
> **Hint**
>
> $\mu = 0.025 + v_r/18000$; $\eta = \tan\lambda/\tan(\lambda + \phi_1)$
>
> **Work**
>
> $v_r = 351.5$ m/min; $\mu = 0.0445$; $\eta = 0.890$
>
> **Answer:** $v_r = 351.5$ m/min; $η = 0.8898$

> [!question]- Part 2. Find the temperature rise of the housing.
> **Hint**
>
> $Q_g = 1.25P(1 - \eta)$; $Q_d = A\Delta t\cdot 378$ over the projected areas of worm and wheel
>
> **Work**
>
> $Q_g = 1,102$ W; $A = 0.100$ m²; $\Delta t = 29.0$ °C
>
> **Answer:** $Δt = 29.02$ °C

### HB11

A worm drive with a 162 mm phosphor bronze wheel (face 25 mm, K = 0.55 N/mm²) is driven by a hardened steel worm at 1440 r.p.m., ratio 27; centre distance 100 mm.

> [!question]- Part 1. Find the power the wear load allows.
> **Hint**
>
> $W_w = D_GbK$; $P = W_wv$
>
> **Work**
>
> $v = 0.452$ m/s; $W_w = 2,228$ N; $P = 1.008$ kW
>
> **Answer:** $P_w = 1.008$ kW

> [!question]- Part 2. Find the AGMA heat limit on input power.
> **Hint**
>
> $P = 3650x^{1.7}/(V.R. + 5)$, x in metres
>
> **Work**
>
> $P = 2.28$ kW
>
> **Answer:** $P = 2.276$ kW

### HB12

A pair of crossed helical gears connects non-intersecting shafts at $90^\circ$. The driver has pitch diameter $D_1 = 120$ mm and helix angle $\psi_1 = 50^\circ$; the driven gear has pitch diameter $D_2 = 200$ mm. Normal pressure angle is $\phi_n = 14.5^\circ$ and coefficient of friction is $f = 0.08$.

> [!question]- Part 1. Find the velocity ratio $m_w = \omega_1/\omega_2$.
> **Hint**
>
> At $\Sigma = 90^\circ$, $m_w = D_2\tan\psi_1/D_1$
>
> **Work**
>
> $m_w = (200\tan 50^\circ)/120 = 1.99$
>
> **Answer:** $m_w = 1.986$

> [!question]- Part 2. Find the efficiency of the crossed helical drive in percent.
> **Hint**
>
> $e = (\cos\phi_n - f\cot\psi_1)/(\cos\phi_n + f\tan\psi_1)$
>
> **Work**
>
> $e = 100(\cos 14.5^\circ - 0.08/\tan 50^\circ)/(\cos 14.5^\circ + 0.08\tan 50^\circ) = 84.7\%$
>
> **Answer:** $e = 84.72$ %


## Terms

> [!question]- HBT1. Herringbone gear
> Two opposite single helical gears whose axial thrusts cancel.

> [!question]- HBT2. Helix angle (helical)
> Constant angle of the teeth with the axis; 20° to 35° single, up to 45° double.

> [!question]- HBT3. Mitre gears
> Equal bevel gears on shafts at 90°.

> [!question]- HBT4. Crown bevel gear
> Bevel gear with a pitch angle of 90°; the bevel counterpart of a rack.

> [!question]- HBT5. Cone distance
> Length of the pitch cone element, $L = D_P/(2\sin\theta_{P1})$.

> [!question]- HBT6. Face angle and root angle
> Face = pitch plus addendum angle; root = pitch minus dedendum angle.

> [!question]- HBT7. Tredgold's approximation
> Replace the bevel tooth by a spur tooth on the back cone, $T_E = T\sec\theta_P$.

> [!question]- HBT8. Lead of a worm
> Axial pitch times number of starts; the advance in one turn.

> [!question]- HBT9. Self-locking worm drive
> Efficiency below 50%, so the wheel cannot drive the worm.

> [!question]- HBT10. Concave face worm gear
> Standard form for heavy service; hobbed with a hob matching the worm diameter.

> [!question]- HBT11. Zerol bevel gear and hypoid gear
> Zerol: curved bevel teeth with zero spiral angle on intersecting shafts. Hypoid: spiral-like bevel teeth on offset, non-intersecting shafts with hyperboloid pitch surfaces.


## Theory check

> [!question]- HBQ1. Why is the pinion not always the weaker bevel wheel?
> Compare $\sigma_oy'$ for both; the smaller product governs, which can be the gear.

> [!question]- HBQ2. Which pitch does a hob set on a helical gear?
> The normal pitch (module and pressure angle in the normal plane).

> [!question]- HBQ3. Helix hand of meshing parallel helical gears?
> Opposite hands: right-hand meshes with left-hand.

> [!question]- HBQ4. Face width and ratio limits of a bevel gear?
> 6.3 m to 9.5 m, and L/b not above 3.

> [!question]- HBQ5. Bevel axial force on the pinion equals what on the gear?
> The radial force on the gear shaft, in the opposite direction.

> [!question]- HBQ6. Starts needed on a worm for V.R. of 40?
> A single start (V.R. 36 and above).

> [!question]- HBQ7. Worm axial thrust relative to the tangential force?
> $W_A = W_T/\tan\lambda$, much larger because $\tan\lambda$ is small.

> [!question]- HBQ8. Limits on worm drive temperature?
> Housing rise 27 to 38 °C; lubricant below 60 °C.

> [!question]- HBQ9. Lead angle too small, what happens?
> Below 9° the wear is rapid; 12.5° is the safe value.

> [!question]- HBQ10. Why does a worm drive pair a hardened steel worm with a phosphor-bronze wheel, and why does changing $D_W$ not change the velocity ratio?
> Hardened steel against bronze reduces sliding friction, prevents galling and confines wear to the replaceable bronze rim. $V.R. = T_G/n$ depends only on wheel teeth and worm starts, while $D_W$ changes lead angle and efficiency.
