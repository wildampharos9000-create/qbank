---
type: drill-set
generated: drill_to_md
drill: md1-adhesive-shrink-snapfit
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional)"
companion: "[[Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional)]]"
tags:
  - drill
---
# Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional)]].

## Formulas from memory

> [!question]- ASSF1. Nominal average shear stress in a single-lap adhesive joint
> $\tau_{\text{avg}} = \dfrac{F}{b\,L}$

> [!question]- ASSF2. Volkersen shear-lag parameter $\omega$ for a lap joint
> $\omega = \sqrt{\dfrac{G_a}{t_a}\left(\dfrac{1}{E_1 t_1} + \dfrac{1}{E_2 t_2}\right)}$

> [!question]- ASSF3. Balanced-lap peak end shear stress $\tau_{\max}$
> $\tau_{\max} = \dfrac{F\,\omega}{2\,b}\,\coth\!\left(\dfrac{\omega L}{2}\right)$

> [!question]- ASSF4. Lame contact pressure $p$ for a same-material solid shaft and hub
> $p = \dfrac{E\,\delta}{2\,d}\left(1 - \dfrac{d^2}{d_o^2}\right)$

> [!question]- ASSF5. Hub bore hoop tension $\sigma_{\theta,o}$ and radial stress $\sigma_{r,o}$
> $\sigma_{\theta,o} = p\,\dfrac{d_o^2 + d^2}{d_o^2 - d^2}, \quad \sigma_{r,o} = -p$

> [!question]- ASSF6. von Mises equivalent stress at the shrink-fit hub bore
> $\sigma'_o = \sqrt{\sigma_{\theta,o}^2 + \sigma_{\theta,o}\,p + p^2}$

> [!question]- ASSF7. Shrink-fit axial slip force $F_a$ and transmissible torque $T$
> $F_a = \mu\,p\,(\pi d L), \quad T = \dfrac{1}{2}\,\pi\,\mu\,p\,d^2\,L$

> [!question]- ASSF8. Cantilever snap-fit peak root strain (constant section vs. tapered to $h/2$)
> $\varepsilon_{\text{const}} = 1.5\,\dfrac{y\,h}{L^2}, \quad \varepsilon_{\text{taper}} = \dfrac{y\,h}{1.09\,L^2}$

> [!question]- ASSF9. Cantilever snap-fit deflection force $P$ and mating force $W$
> $P = \dfrac{E_s\,b\,h^3\,y}{4\,L^3}, \quad W = P\,\dfrac{\mu + \tan\alpha}{1 - \mu\tan\alpha}$


## Problems with fresh numbers

### ASS1

Two 3 mm thick steel plates ($E = 200$ GPa) of width 25 mm are bonded in a single-lap joint with overlap 30 mm using an epoxy ($G_a = 900$ MPa, $t_a = 0.12$ mm) under tensile load $F = 12000$ N.

> [!question]- Part 1. Find the nominal average shear stress.
> **Hint**
>
> $\tau_{\text{avg}} = F / (b\,L)$
>
> **Work**
>
> $\tau_{\text{avg}} = 12000 / (25 \times 30) = 16.00$ MPa
>
> **Answer:** $tau_avg = 16.00$ MPa

> [!question]- Part 2. Find the Volkersen peak end shear stress.
> **Hint**
>
> $\omega = \sqrt{(G_a/t_a)\,[2/(Et)]}$, $\tau_{\max} = (F\omega/(2b))\coth(\omega L/2)$
>
> **Work**
>
> $\omega = 0.1581$ mm$^{-1}$, $\tau_{\max} = 38.61$ MPa
>
> **Answer:** $tau_max = 38.61$ MPa

### ASS2

A steel hub ($d_o = 110$ mm, $L = 60$ mm) is shrink-fitted onto a solid 40 mm steel shaft ($E = 207$ GPa) with diametral interference $\delta = 0.018$ mm and friction coefficient $\mu = 0.12$.

> [!question]- Part 1. Find the contact pressure $p$ and transmissible torque $T$.
> **Hint**
>
> $p = (E\delta/(2d))(1 - d^2/d_o^2)$, $T = 0.5\pi\mu p d^2 L$
>
> **Work**
>
> $p = 40.42$ MPa; $T = 731.4$ N*m
>
> **Answer:** $p = 40.42$ MPa; $T = 731.4$ N*m

> [!question]- Part 2. Find the hub bore von Mises equivalent stress.
> **Hint**
>
> $\sigma_{\theta,o} = p(d_o^2+d^2)/(d_o^2-d^2)$, $\sigma'_o = \sqrt{\sigma_{\theta,o}^2 + \sigma_{\theta,o}p + p^2}$
>
> **Work**
>
> $\sigma_{\theta,o} = 52.73$ MPa, $\sigma'_o = 80.91$ MPa
>
> **Answer:** $sigma_vm = 80.91$ MPa

### ASS3

A steel hub ($\alpha = 12 \times 10^{-6}$ /deg C) on a 50 mm shaft has a maximum diametral interference of 0.059 mm at 20 deg C. It must be heated to provide a 0.03 mm diametral assembly clearance.

> [!question]- Part 1. Find the required hub heating temperature.
> **Hint**
>
> $\Delta T = (\delta_{\max} + c_{\text{asm}}) / (\alpha d)$
>
> **Work**
>
> $\Delta T = 148.3$ deg C, $T_{\text{heat}} = 168.3$ deg C
>
> **Answer:** $T_heat = 168.3$ deg C

### ASS4

A constant-section PC/ABS cantilever snap-fit ($E_s = 2200$ MPa, $\mu = 0.35$) has length $L = 22$ mm, thickness $h = 1.4$ mm, width $b = 8$ mm, undercut $y = 2$ mm, and lead angle $\alpha = 25$ deg.

> [!question]- Part 1. Find the peak root bending strain (%) and deflection force $P$.
> **Hint**
>
> $\varepsilon = 1.5 y h / L^2$, $P = E_s b h^3 y / (4 L^3)$
>
> **Work**
>
> $\varepsilon = 0.87$ %, $P = 2.27$ N
>
> **Answer:** $strain = 0.8678$ %; $P = 2.268$ N

> [!question]- Part 2. Find the mating insertion force $W_{\text{in}}$.
> **Hint**
>
> $W_{\text{in}} = P (\mu + \tan\alpha) / (1 - \mu\tan\alpha)$
>
> **Work**
>
> $W_{\text{in}} = 2.21$ N
>
> **Answer:** $W_in = 2.212$ N


## Terms

> [!question]- ASST1. Volkersen shear-lag effect
> Differential elastic stretching of the adherends concentrates adhesive shear stress near the ends of a lap joint over a characteristic length $1/\omega$.

> [!question]- ASST2. Anaerobic retaining compound
> A liquid methacrylate resin that cures into a hard thermoset plastic when oxygen is excluded between active metal surfaces.

> [!question]- ASST3. Diametral interference ($\delta$)
> The difference between the shaft outside diameter and the hub bore diameter before assembly: $\delta = d_{\text{shaft}} - d_{\text{hole}}$.

> [!question]- ASST4. Fretting fatigue in shrink fits
> Micro-slip and surface oxidation at the pinched hub edge under cyclic shaft bending, which lowers fatigue endurance unless relieved by hub grooves or raised seats.

> [!question]- ASST5. Snap-fit undercut ($y$)
> The transverse hook catch height that the flexible arm must deflect past during assembly before returning to zero strain.


## Theory check

> [!question]- ASSC1. Why does lengthening a long single-lap adhesive joint past $4/\omega$ add almost no strength?
> Once $\omega L/2 > 2.5$, $\coth(\omega L/2) \approx 1$ and the peak end shear stress becomes independent of $L$.

> [!question]- ASSC2. Which interference extreme governs hub yielding, and which governs minimum torque capacity?
> Maximum interference $\delta_{\max}$ governs hub yielding and heating temperature; minimum interference $\delta_{\min}$ governs guaranteed minimum torque.

> [!question]- ASSC3. Why must a cast-iron hub be checked against $S_{ut}$ using $\sigma_{\theta,o}$ rather than von Mises yield?
> Gray cast iron is brittle and weak in tension, so maximum hoop tension at the bore causes brittle fracture before shear yielding.

> [!question]- ASSC4. Why does tapering a cantilever snap-fit arm to $h/2$ at the tip increase allowable deflection?
> Tapering spreads bending curvature along the arm instead of concentrating it at the root, raising allowable deflection by about 63 %.
