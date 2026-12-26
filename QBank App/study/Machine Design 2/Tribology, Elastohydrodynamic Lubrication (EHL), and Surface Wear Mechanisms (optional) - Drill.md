---
type: drill-set
generated: drill_to_md
drill: md2-tribology-ehl-wear
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Tribology, Elastohydrodynamic Lubrication (EHL), and Surface Wear Mechanisms (optional)"
companion: "[[Tribology, Elastohydrodynamic Lubrication (EHL), and Surface Wear Mechanisms (optional)]]"
tags:
  - drill
---
# Tribology, Elastohydrodynamic Lubrication (EHL), and Surface Wear Mechanisms (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Tribology, Elastohydrodynamic Lubrication (EHL), and Surface Wear Mechanisms (optional)]].

## Formulas from memory

> [!question]- TRF1. Real area of contact and Bowden-Tabor adhesive friction coefficient
> $A_r = W/H$; $\mu = \tau_i / H$

> [!question]- TRF2. Greenwood-Williamson plasticity index and elastic/plastic thresholds
> $\psi = (E^*/H)\sqrt{\sigma_s/\beta}$; elastic $\psi < 0.6$, plastic $\psi > 1.0$

> [!question]- TRF3. Reduced elastic modulus $E^*$ vs Hamrock-Dowson $E'$ and reduced radius $R_x$
> $1/E^* = (1-\nu_1^2)/E_1 + (1-\nu_2^2)/E_2$; $E' = 2E^*$; $1/R_x = 1/r_1 + 1/r_2$ (negative for concave)

> [!question]- TRF4. Hertzian line-contact half-width $b$, peak pressure $p_{\max}$, and subsurface $\tau_{\max}$ depth
> $b = \sqrt{4FR_x/(\pi L E^*)}$; $p_{\max} = 2F/(\pi b L)$; $\tau_{\max} \approx 0.30\,p_{\max}$ at $z = 0.786\,b$

> [!question]- TRF5. Barus piezoviscosity equation
> $\eta(p) = \eta_0 e^{\alpha p}$ ($\alpha \approx 15\text{--}25\ \text{GPa}^{-1}$ for mineral oil)

> [!question]- TRF6. Dowson-Higginson line-contact EHL minimum film thickness
> $H_{\min} = h_{\min}/R_x = 2.65\,U^{0.70}\,G^{0.54}\,W_L^{-0.13}$

> [!question]- TRF7. Hamrock-Dowson point-contact EHL minimum film thickness
> $H_{\min} = h_{\min}/R_x = 3.63\,U^{0.68}\,G^{0.49}\,W^{-0.073}(1 - e^{-0.68 k})$

> [!question]- TRF8. ISO 281 viscosity ratio $\kappa$ and reference viscosity $\nu_1$ ($N \ge 1000$ rpm)
> $\kappa = \nu/\nu_1$; $\nu_1 = 4500\,N^{-0.5}\,d_m^{-0.5}$ (capped at $\kappa = 4.0$)

> [!question]- TRF9. Holm-Archard adhesive wear volume and specific wear rate
> $V = K W s / H$; $k_s = V/(W s) = K/H$

> [!question]- TRF10. Bushing pressure-velocity factor $pV$ (and why diameter cancels)
> $pV = (W/(dL))(\pi d N / 60) = \pi W N / (60 L)$


## Problems with fresh numbers

### TRP1

A cylindrical steel roller of diameter 16 mm and length 16 mm presses against a convex inner raceway of diameter 60 mm under radial load 5000 N ($E = 207$ GPa, $\nu = 0.30$).

> [!question]- Part 1. Find the contact half-width $b$ (in mm) and peak Hertzian pressure $p_{\max}$ (in MPa).
> **Hint**
>
> $1/E^* = 2(1-\nu^2)/E$; $R_x = r_1 r_2/(r_1 + r_2)$; $b = \sqrt{4FR_x/(\pi L E^*)}$; $p_{\max} = 2F/(\pi b L)$.
>
> **Work**
>
> $R_x = 6.316$ mm; $b = 0.1486$ mm; $p_{\max} = 1,338.4$ MPa
>
> **Answer:** $b = 0.1486$ mm; $p_max = 1,338.4$ MPa

> [!question]- Part 2. Find the subsurface maximum shear stress $\tau_{\max}$ (MPa) and its depth $z$ ($\mu$m).
> **Hint**
>
> $\tau_{\max} = 0.30\,p_{\max}$ at $z = 0.786\,b$.
>
> **Work**
>
> $\tau_{\max} = 401.5$ MPa at $z = 116.8$ um
>
> **Answer:** $tau_max = 401.5$ MPa; $z = 116.8$ um

### TRP2

A mineral oil has atmospheric dynamic viscosity $\eta_0 = 0.025$ Pa·s and pressure-viscosity coefficient $\alpha = 20$ GPa$^{-1}$ inside a contact at $p = 1.2$ GPa.

> [!question]- Part 1. Compute the Barus exponent $\alpha p$ and the theoretical Barus viscosity $\eta(p)$ in Pa·s.
> **Hint**
>
> $\eta(p) = \eta_0 e^{\alpha p}$.
>
> **Work**
>
> $\alpha p = 24.0$; $\eta(p) = 662,228,053$ Pa·s
>
> **Answer:** $alpha*p = 24.00$

### TRP3

A rolling bearing with mean diameter $d_m = 85$ mm rotates at $N = 2400$ rpm using an oil whose kinematic viscosity at operating temperature is $\nu = 32$ cSt.

> [!question]- Part 1. Find the ISO 281 reference viscosity $\nu_1$ (cSt) and the viscosity ratio $\kappa$.
> **Hint**
>
> $\nu_1 = 4500 N^{-0.5} d_m^{-0.5}$ for $N \ge 1000$ rpm; $\kappa = \nu / \nu_1$.
>
> **Work**
>
> $\nu_1 = 9.96$ cSt; $\kappa = 3.21$
>
> **Answer:** $nu_1 = 9.963$ cSt; $kappa = 3.212$

### TRP4

In a pin-on-disc test, a brass pin ($H = 950$ MPa, $\rho = 8500$ kg/m$^3$) carries $W = 60$ N on a track diameter $D = 60$ mm at $N = 300$ rpm for 150 min, losing 0.15 g.

> [!question]- Part 1. Find the wear volume $V$ ($\text{mm}^3$) and the Archard coefficient $K$ (expressed as $K \times 10^5$).
> **Hint**
>
> $s = \pi D N t$; $V = \Delta m / \rho$; $K = V H / (W s)$.
>
> **Work**
>
> $s = 8,482.3$ m; $V = 17.65$ mm$^3$; $K = 3.29 \times 10^{-5}$
>
> **Answer:** $V = 17.65$ mm^3; $K x 10^5 = 3.294$

### TRP5

A dry PTFE-bronze sleeve bushing ($d = 40$ mm, $L = 25$ mm) carries $W = 900$ N at $N = 300$ rpm.

> [!question]- Part 1. Find the projected pressure $p$ (MPa), sliding speed $V$ (m/s), and operating $pV$ ($\text{MPa}\cdot\text{m/s}$).
> **Hint**
>
> $p = W/(dL)$, $V = \pi d N / 60$.
>
> **Work**
>
> $p = 0.90$ MPa; $V = 0.6283$ m/s; $pV = 0.565$ MPa·m/s
>
> **Answer:** $p = 0.9000$ MPa; $V = 0.6283$ m/s; $pV = 0.5655$ MPa.m/s


## Terms

> [!question]- TRT1. Real area of contact ($A_r$)
> The sum of microscopic asperity contact patches actually carrying normal load; $A_r = W/H$.

> [!question]- TRT2. Piezoviscosity
> Exponential increase of liquid lubricant viscosity under GPa-level Hertzian contact pressure.

> [!question]- TRT3. Petrusevich pressure spike
> Sharp localized pressure peak near the exit of an EHL contact just ahead of the minimum-film constriction.

> [!question]- TRT4. True brinelling vs false brinelling
> True brinelling is plastic denting from static overload (grinding marks intact); false brinelling is vibration fretting wear (grinding marks erased, red oxide debris).

> [!question]- TRT5. Electrical fluting
> Washboard corrugation across a bearing raceway caused by VFD shaft-current arcing through the EHL film.

> [!question]- TRT6. Two-body vs three-body abrasion
> Two-body abrasion is plowing by hard asperities on a mating surface; three-body abrasion is cutting by loose hard grit trapped between surfaces.


## Theory check

> [!question]- TRQ1. Why does doubling radial load on a ball bearing cut EHL $h_{\min}$ by less than 5%?
> The Hamrock-Dowson load exponent is $-0.073$; extra load widens the elastic footprint rather than squeezing out the piezoviscous oil.

> [!question]- TRQ2. Why must bearing raceway case hardening extend deeper than $0.786\,b$?
> Maximum Hertzian shear stress $\tau_{\max} \approx 0.30\,p_{\max}$ peaks at $z = 0.786\,b$; a thinner case risks subsurface core yielding and spalling.

> [!question]- TRQ3. Why does enlarging shaft diameter $d$ fail to lower a bushing's $pV$ factor?
> Because $p = W/(dL)$ drops as $1/d$ while $V = \pi d N / 60$ rises as $d$, so $d$ cancels out of $pV = \pi W N / (60 L)$.

> [!question]- TRQ4. Why does ISO 281 cap $\kappa$ at $4.0$?
> Beyond $\kappa = 4$, full-film EHL separation is already achieved and thicker oil adds churning heat without raising fatigue life.
