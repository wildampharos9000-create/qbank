---
type: drill-set
generated: drill_to_md
drill: md2-lubricants-regimes
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes"
companion: "[[Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes]]"
tags:
  - drill
---
# Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes]].

## Formulas from memory

> [!question]- LUBF1. Newton's law of viscosity for uniform film shear stress and drag power
> $\tau = \mu V/h$, $F = \tau A$, $P = F V$

> [!question]- LUBF2. Kinematic viscosity from dynamic viscosity (SI and cSt/cP forms)
> $\nu = \mu / \rho$; $Z_{\text{cP}} = SG \times \nu_{\text{cSt}}$

> [!question]- LUBF3. Saybolt Universal Seconds (S > 100 s) to kinematic viscosity (cSt) and dynamic viscosity (kg/m·s)
> $\nu_{\text{cSt}} = 0.22 S - 180/S$; $Z = SG_t(0.00022 S - 0.18/S)$

> [!question]- LUBF4. Specific gravity temperature correction for mineral oil (in °C and °F)
> $SG_t = SG_{15.5} - 0.000657(t_{^\circ\text{C}} - 15.5)$ or $SG_{60} - 0.00035(t_{^\circ\text{F}} - 60)$

> [!question]- LUBF5. Conversion between Pa·s, cP, and reyns
> $1\ \text{Pa}\cdot\text{s} = 1000\ \text{cP}$; $1\ \text{reyn} = 6894.76\ \text{Pa}\cdot\text{s} \approx 6.9 \times 10^6\ \text{cP}$

> [!question]- LUBF6. ASTM D2270 Viscosity Index formula (for VI <= 100)
> $\text{VI} = [(L - U)/(L - H)] \times 100$ (with $U, L, H$ in cSt at $40^\circ\text{C}$)

> [!question]- LUBF7. Arrhenius 10 °C oxidation oil-life rule (above ~60–65 °C)
> $L(T) = L_0 \cdot 2^{-(T - T_0)/10}$

> [!question]- LUBF8. Specific film thickness ratio (Lambda) and the three regime thresholds
> $\Lambda = h_{\min} / \sqrt{R_{q1}^2 + R_{q2}^2}$; $\Lambda < 1$ boundary, $1 \le \Lambda < 3$ mixed, $\Lambda \ge 3$ full-film

> [!question]- LUBF9. Petroff's friction coefficient and Sommerfeld number
> $f = 2\pi^2(\mu n_s / p)(r/c_r)$; $S = (r/c_r)^2(\mu n_s / p)$

> [!question]- LUBF10. McKee's friction equation (Khurmi units) and safe bearing-modulus limits
> $\mu = (33/10^8)(ZN/p)(d/c) + k$ ($k = 0.002$); $ZN/p \ge 3K$ steady, $\ge 15K$ shock


## Problems with fresh numbers

### LUBP1

A mineral oil has a Saybolt Universal viscosity of 220 SSU at 50 °C and a specific gravity of 0.885 at 15.5 °C.

> [!question]- Part 1. Find the kinematic viscosity in cSt and dynamic viscosity in cP and micro-reyns at 50 °C.
> **Hint**
>
> Correct $SG_t$ to 50 °C first, then compute $\nu = 0.22 S - 180/S$ and $Z_{\text{cP}} = SG_t \nu$.
>
> **Work**
>
> $SG_t = 0.885 - 0.000657(50 - 15.5) = 0.8623$; $\nu = 0.22(220) - 180/220 = 47.58$ cSt; $Z = 0.8623 \times 47.58 = 41.03$ cP $= 5.95\ \mu\text{reyn}$
>
> **Answer:** $nu = 47.58$ cSt; $Z = 41.03$ cP; $mu = 5.951$ u-reyn

### LUBP2

A concentric journal of diameter 60 mm and length 100 mm turns at 1200 rpm with diametral clearance 0.12 mm using oil of dynamic viscosity 0.034 Pa·s.

> [!question]- Part 1. Find the viscous shear drag force and power lost to fluid shear.
> **Hint**
>
> $V = \pi d N / 60$, $A = \pi d L$, $h = c_d / 2$, $F = (Z V / h) A$, $P = F V$.
>
> **Work**
>
> $V = 3.770$ m/s, $A = 0.01885$ m$^2$, $\tau = 2,136.3$ Pa, $F = 40.27$ N, $P = 151.8$ W
>
> **Answer:** $F = 40.27$ N; $P = 151.8$ W

### LUBP3

A lubricating oil has kinematic viscosity $U = 86$ cSt at 40 °C and $Y = 8.60$ cSt at 100 °C. ASTM D2270 reference values at $Y = 8.60$ cSt are $L = 123.3$ cSt and $H = 68.78$ cSt.

> [!question]- Part 1. Calculate the Viscosity Index (VI).
> **Hint**
>
> $\text{VI} = [(L - U)/(L - H)] \times 100$
>
> **Work**
>
> $\text{VI} = (123.3 - 86)/(123.3 - 68.78) \times 100 = 68.4$
>
> **Answer:** $VI = 68.42$

### LUBP4

A bearing analysis specifies a dynamic viscosity of 0.060 kg/m·s at 40 °C for a mineral oil with specific gravity 0.870 at 40 °C.

> [!question]- Part 1. Find the required kinematic viscosity at 40 °C in cSt (to select the ISO VG grade).
> **Hint**
>
> Convert $Z$ to cP ($\times 1000$) and divide by $SG_{40}$.
>
> **Work**
>
> $Z_{\text{cP}} = 60.0$ cP; $\nu_{40} = 60.0 / 0.870 = 69.0$ cSt
>
> **Answer:** $nu_40 = 68.97$ cSt

### LUBP5

A circulating mineral oil has a rated service life of 6000 hours at a bulk temperature of 65 °C. Fouled cooling coils raise the sump temperature to 105 °C.

> [!question]- Part 1. Estimate the reduced oil service life using the Arrhenius 10 °C oxidation rule.
> **Hint**
>
> $L(T) = L_0 \cdot 2^{-(T - T_0)/10}$
>
> **Work**
>
> $\Delta T = 40$ °C; $L = 6000 / 2^{(40/10)} = 375$ h
>
> **Answer:** $L = 375.0$ h

### LUBP6

A journal bearing ($d = 75$ mm, $l = 120$ mm, diametral clearance $c = 0.15$ mm) carries $W = 10$ kN at $N = 1200$ rpm with oil dynamic viscosity $Z = 0.034$ kg/m·s ($k = 0.002$).

> [!question]- Part 1. Find the bearing characteristic number $ZN/p$, the McKee friction coefficient $\mu$, and the Sommerfeld number $S$.
> **Hint**
>
> $p = W/(dl)$ in N/mm$^2$; $\mu = (33/10^8)(ZN/p)(d/c) + 0.002$; $S = (d/c)^2(Z n_s / p_{\text{Pa}})$.
>
> **Work**
>
> $p = 1.11$ MPa, $ZN/p = 36.72$, $\mu = 0.00806$, $S = 0.1530$
>
> **Answer:** $ZN/p = 36.72$; $mu = 0.008059$; $S = 0.1530$

### LUBP7

A journal with RMS roughness $R_{q1} = 0.40\ \mu$m runs in a bushing with $R_{q2} = 0.80\ \mu$m at minimum film thickness $h_{\min} = 1.40\ \mu$m.

> [!question]- Part 1. Find the specific film thickness ratio $\Lambda$ and the minimum film thickness required for guaranteed full-film separation ($\Lambda = 3.0$).
> **Hint**
>
> $R_q = \sqrt{R_{q1}^2 + R_{q2}^2}$; $\Lambda = h_{\min}/R_q$; $h_{\min,\text{req}} = 3.0 R_q$.
>
> **Work**
>
> $R_q = 0.8944\ \mu$m; $\Lambda = 1.57$ (mixed); $h_{\min,\text{req}} = 2.68\ \mu$m
>
> **Answer:** $Lambda = 1.565$; $h_req = 2.683$ um


## Terms

> [!question]- LUBT1. Viscosity Index (VI)
> Dimensionless number measuring how little an oil's viscosity changes with temperature (originally intended to indicate degree of refining); higher VI means less thinning when heated.

> [!question]- LUBT2. Pour point vs. cloud point
> Cloud point is where dissolved paraffin wax first clouds the oil; pour point is the lowest temperature at which the oil still flows under gravity.

> [!question]- LUBT3. Flash point vs. fire point
> Flash point is the lowest temperature where oil vapor ignites momentarily; fire point (20–30 °C higher) is where vapor sustains continuous burning.

> [!question]- LUBT4. Neutralization number (TAN and TBN)
> TAN (mg KOH/g) measures acid buildup from oxidation; TBN measures the alkaline detergent reserve left to neutralize combustion acids.

> [!question]- LUBT5. Demulsibility
> The ability of an oil to separate rapidly from entrained water, critical in steam turbines and circulating bearing sumps.

> [!question]- LUBT6. Oiliness (lubricity)
> The tendency of polar lubricant molecules to adsorb tightly onto metal surfaces, governing friction in boundary lubrication.

> [!question]- LUBT7. Detergent vs. dispersant additives
> Detergents are metallic, ash-forming additives that neutralize acids on hot surfaces; dispersants are ashless additives that keep soot and sludge suspended in bulk oil.

> [!question]- LUBT8. Rust inhibitor vs. anti-corrosion inhibitor
> Rust inhibitors protect ferrous metals (iron/steel) from moisture; anti-corrosion inhibitors passivate non-ferrous alloys (babbitt, bronze, copper) against oil acids.

> [!question]- LUBT9. NLGI consistency grade and dropping point
> NLGI (000 fluid to 6 block; NLGI 2 standard) classifies grease stiffness via ASTM D217 cone penetration; dropping point is the temperature where grease turns liquid and drips.

> [!question]- LUBT10. Bearing modulus (K)
> The value of $ZN/p$ at minimum friction on the Stribeck curve; marks the instability boundary where lower $ZN/p$ triggers thermal runaway.


## Theory check

> [!question]- LUBQ1. Why does raising temperature decrease liquid oil viscosity but increase gas viscosity?
> Heating weakens intermolecular cohesion in liquids (lowering viscosity) but speeds up random molecular collisions and momentum exchange in gases (raising viscosity).

> [!question]- LUBQ2. Two ISO VG 68 oils have VI = 95 and VI = 145. Which is thicker at 40 °C, and which is thicker at 100 °C?
> Both have the same ISO VG 68 viscosity band at 40 °C (61.2–74.8 cSt); the VI = 145 oil is thicker at 100 °C because it thins less with heat.

> [!question]- LUBQ3. Why does SAE 90 gear oil have nearly the same viscosity as SAE 40–50 engine oil?
> SAE J306 (gear oils) and SAE J300 (engine oils) use intentionally offset numbering scales so mechanics do not confuse EP gear oil with crankcase oil.

> [!question]- LUBQ4. Why should active-sulfur automotive hypoid EP oils be avoided in bronze worm gears?
> Active sulfur compounds react chemically with copper-bearing yellow metals (bronze, brass) at operating temperature, causing chemical corrosion and rapid tooth wear.

> [!question]- LUBQ5. Why does over-packing a rolling-element bearing 100% full of grease cause overheating?
> Rolling elements continuously plow through excess grease with no expansion space, generating severe churning heat that oxidizes oil and blows seals.

> [!question]- LUBQ6. Why does graphite fail in a space vacuum while MoS2 still lubricates?
> Graphite needs absorbed water vapor between carbon layers to shear easily, whereas MoS2 has weak intrinsic van der Waals bonds between sulfur layers.

> [!question]- LUBQ7. How does elastohydrodynamic (EHL) lubrication keep rolling-bearing balls separated under GPa pressures?
> Extreme Hertzian pressure elastically flattens the metal contact into a small land while spiking oil viscosity exponentially (piezoviscosity), trapping a thin film.

> [!question]- LUBQ8. Why is operating a journal bearing at minimum friction (ZN/p = K) thermally unstable?
> Any temperature rise lowers Z and pushes ZN/p left of K up the steep mixed/boundary wall, spiking friction and heat in a positive-feedback loop until seizure.
