---
type: drill-set
generated: drill_to_md
drill: md2-sliding-bearings
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 26 + AERC Day 34 + Llovido Sec. R — Sliding Contact Bearings"
companion: "[[Sliding Contact Bearings]]"
tags:
  - drill
---
# Sliding Contact Bearings - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Sliding Contact Bearings]].

## Formulas from memory

> [!question]- SBF1. Absolute viscosity from the shear test
> $Z = \tau h/V$, with $\tau = P/A$; unit kg/m·s = N·s/m² = Pa·s

> [!question]- SBF2. Absolute and kinematic viscosity
> $Z = \rho\,\nu$ ($\nu$ in m²/s)

> [!question]- SBF3. Saybolt seconds to absolute viscosity
> $Z = \rho_{sp}\,(0.000\,22\,S - 0.18/S)$ kg/m·s

> [!question]- SBF4. Clearances and eccentricity ratio
> $c = D - d$; $c_1 = c/2$; $\varepsilon = e/c_1 = 1 - h_0/c_1$; $h_0 \approx c/4$

> [!question]- SBF5. Bearing pressure and characteristic number
> $p = W/(l\,d)$; $ZN/p$ with $Z$ in kg/m·s, $N$ in r.p.m., $p$ in N/mm²

> [!question]- SBF6. Design margin on the bearing modulus
> $ZN/p \ge 3K$; use $15K$ for large fluctuations and heavy impact

> [!question]- SBF7. McKee friction coefficient
> $\mu = \dfrac{33}{10^8}\dfrac{ZN}{p}\dfrac{d}{c} + k$, $k = 0.002$ for $l/d$ from 0.75 to 2.8

> [!question]- SBF8. Critical pressure
> $p = \dfrac{ZN}{4.75\times10^6}\dfrac{d}{c}\dfrac{l}{d + l}$ N/mm²

> [!question]- SBF9. Sommerfeld number (design value)
> $\dfrac{ZN}{p}\left(\dfrac{d}{c}\right)^2 = 14.3\times10^6$

> [!question]- SBF10. Heat generated in a journal bearing
> $Q_g = \mu W V$, $V = \pi d N/60$ ($d$ in m), in W

> [!question]- SBF11. Heat dissipated and surface temperature
> $Q_d = C\,l\,d\,(t_b - t_a)$; $t_b - t_a = \tfrac{1}{2}(t_0 - t_a)$

> [!question]- SBF12. Oil needed to carry away heat
> $Q = m\,S\,\Delta t$, $S$ = 1840 to 2100 J/kg/°C

> [!question]- SBF13. Bearing cap thickness, deflection and bolts
> $t = \sqrt{3Wa/(2l\sigma_b)}$; $\delta = Wa^3/(4Elt^3)$; $\frac{\pi}{4}d_c^2\sigma_t = \frac{4W}{3n}$

> [!question]- SBF14. Torque of a counter-bored footstep or collar bearing
> $T = \frac{2}{3}\mu W\dfrac{R^3 - r^3}{R^2 - r^2}$; solid footstep $T = \frac{2}{3}\mu W R$; $p = W/[n\pi(R^2 - r^2)]$

> [!question]- SBF15. Petroff's equation for frictional torque and friction coefficient
> $T_f = \dfrac{4\pi^2 \mu r^3 L n_s}{c_r}$; $f = 2\pi^2\left(\dfrac{\mu n_s}{p}\right)\left(\dfrac{r}{c_r}\right)$ ($n_s$ in rps, $c_r$ radial clearance)

> [!question]- SBF16. Dimensionless Sommerfeld number and reyn-to-cP conversion
> $S = \dfrac{\mu n_s}{p}\left(\dfrac{r}{c_r}\right)^2 = \dfrac{\mu n_s}{p}\left(\dfrac{D}{c_d}\right)^2$; $1\ \text{reyn} = 1\ \text{lbf·s/in}^2 \approx 6.9\times10^6\ \text{cP}$


## Problems with fresh numbers

### SB1

A journal bearing for a centrifugal pump carries 15000 N at 1200 r.p.m. on a 80 mm journal with $l/d$ = 1.5. The oil has $Z$ = 0.017 kg/m·s at the operating temperature 60 °C; the air is at 15.5 °C; $C$ = 875 W/m²/°C; $c/d$ = 0.0013. Use $S$ = 1900 J/kg/°C and an oil temperature rise of 10 °C.

> [!question]- Part 1. Find the bearing pressure and $ZN/p$.
> **Hint**
>
> $p = W/ld$
>
> **Work**
>
> $l = 120$ mm; $p = 1.56$ N/mm²; $ZN/p = 13.06$
>
> **Answer:** $p = 1.562$ N/mm²; $ZN/p = 13.06$

> [!question]- Part 2. Find the friction coefficient.
> **Hint**
>
> $\mu = 33\times10^{-8}(ZN/p)(d/c) + 0.002$
>
> **Work**
>
> $\mu = 0.0053$
>
> **Answer:** $μ = 0.005314$

> [!question]- Part 3. Find the heat generated and the heat dissipated.
> **Hint**
>
> $Q_g = \mu W V$; $Q_d = C\,l\,d\,\tfrac{1}{2}(t_0 - t_a)$
>
> **Work**
>
> $V = 5.027$ m/s; $Q_g = 400.7$ W; $Q_d = 186.9$ W
>
> **Answer:** $Q_g = 400.7$ W; $Q_d = 186.9$ W

> [!question]- Part 4. Find the cooling oil needed for the excess heat.
> **Hint**
>
> $m = (Q_g - Q_d)/(S\,\Delta t)$
>
> **Work**
>
> excess $= 213.8$ W; $m = 0.675$ kg/min
>
> **Answer:** $m = 0.6751$ kg/min

### SB2

A 120 mm shaft carries 8000 N at 1200 r.p.m. in a bearing 1.5 times as long as the diameter. The diametral clearance is 0.1 mm and the oil viscosity is 0.011 kg/m·s.

> [!question]- Part 1. Find the bearing pressure.
> **Hint**
>
> $p = W/ld$
>
> **Work**
>
> $l = 180$ mm; $p = 0.370$ N/mm²
>
> **Answer:** $p = 0.3704$ N/mm²

> [!question]- Part 2. Find the friction coefficient and the power wasted in friction.
> **Hint**
>
> McKee, then $P = \mu W V$
>
> **Work**
>
> $\mu = 0.0161$; $V = 7.54$ m/s; $P = 0.97$ kW
>
> **Answer:** $μ = 0.01611$; $P = 0.9719$ kW

### SB3

A journal bearing 80 mm long supports 3000 N on a 60 mm shaft. The **radial** clearance is 0.04 mm and the oil viscosity is 0.03 kg/m·s. The bearing can dissipate 80 W.

> [!question]- Part 1. Find the diametral clearance and the bearing pressure.
> **Hint**
>
> $c = 2c_1$
>
> **Work**
>
> $c = 0.08$ mm; $p = 0.62$ N/mm²
>
> **Answer:** $c = 0.08000$ mm; $p = 0.6250$ N/mm²

> [!question]- Part 2. Find the maximum safe speed.
> **Hint**
>
> $\mu = aN + 0.002$; $Q_g = \mu W \pi d N/60 = Q_d$ is a quadratic in $N$
>
> **Work**
>
> $N = 765$ r.p.m.
>
> **Answer:** $N = 765.3$ r.p.m.

### SB4

A journal bearing 80 mm in diameter and 75 mm long runs at 450 r.p.m. The oil viscosity is 0.04 kg/m·s and the diametral clearance is 0.1 mm. Use the Sommerfeld number $= 14.3\times10^6$.

> [!question]- Part 1. Find the bearing pressure.
> **Hint**
>
> $\dfrac{ZN}{p}(d/c)^2 = 14.3\times10^6$
>
> **Work**
>
> $p = 0.806$ N/mm²
>
> **Answer:** $p = 0.8056$ N/mm²

> [!question]- Part 2. Find the safe load.
> **Hint**
>
> $W = p\,l\,d$
>
> **Work**
>
> $W = 4,834$ N
>
> **Answer:** $W = 4,834$ N

### SB5

A plummer block cap carries 12000 N through 4 bolts whose centres are 150 mm apart; bearing length 120 mm. Cast iron cap stress 15 MPa, bolt stress 35 MPa, $E$ = 110 kN/mm².

> [!question]- Part 1. Find the cap thickness (round up to a whole mm).
> **Hint**
>
> $t = \sqrt{3Wa/(2l\sigma_b)}$
>
> **Work**
>
> $t = 38.7$ mm, use 39 mm
>
> **Answer:** $t = 39.00$ mm

> [!question]- Part 2. Find the bolt core diameter.
> **Hint**
>
> $\frac{\pi}{4}d_c^2\sigma_t = \frac{4}{3}\frac{W}{n}$
>
> **Work**
>
> $d_c = 12.1$ mm
>
> **Answer:** $d_c = 12.06$ mm

> [!question]- Part 3. Find the cap deflection with the rounded thickness.
> **Hint**
>
> $\delta = Wa^3/(4Elt^3)$
>
> **Work**
>
> $\delta = 0.0129$ mm
>
> **Answer:** $δ = 0.01293$ mm

### SB6

A footstep bearing supports a 150 mm shaft counter-bored with a 50 mm hole. The bearing pressure is 0.7 N/mm², the speed 150 r.p.m., and $\mu$ = 0.015. Pressure is uniform.

> [!question]- Part 1. Find the load supported.
> **Hint**
>
> $W = p\,\pi(R^2 - r^2)$
>
> **Work**
>
> $W = 10,996$ N
>
> **Answer:** $W = 10,996$ N

> [!question]- Part 2. Find the frictional torque and the power lost.
> **Hint**
>
> $T = \frac{2}{3}\mu W(R^3 - r^3)/(R^2 - r^2)$
>
> **Work**
>
> $T = 8.93$ N·m; $P = 140.3$ W
>
> **Answer:** $T = 8.934$ N·m; $P = 140.3$ W

> [!question]- Part 3. Find the heat generated in kJ/min.
> **Hint**
>
> heat equals the power lost
>
> **Work**
>
> $H = 8.42$ kJ/min
>
> **Answer:** $H = 8.420$ kJ/min

### SB7

A propeller shaft 200 mm in diameter runs at 100 r.p.m. and its thrust of 150000 N is taken by collars integral with the shaft. Collar outer diameter is 1.6 times the shaft diameter, $\mu$ = 0.05, uniform pressure 0.3 N/mm².

> [!question]- Part 1. Find the number of collars (round up).
> **Hint**
>
> $p = W/[n\pi(R^2 - r^2)]$
>
> **Work**
>
> $n = 10.20$, so 11 collars
>
> **Answer:** $n = 11.00$

> [!question]- Part 2. Find the power lost in friction.
> **Hint**
>
> $T = \frac{2}{3}\mu W(R^3 - r^3)/(R^2 - r^2)$
>
> **Work**
>
> $T = 992$ N·m; $P = 10.39$ kW
>
> **Answer:** $P = 10.39$ kW

> [!question]- Part 3. Find the heat generated.
> **Hint**
>
> kW times 60
>
> **Work**
>
> $H = 623.5$ kJ/min
>
> **Answer:** $H = 623.5$ kJ/min

### SB8

A journal of 75 mm diameter runs in a bearing with diametral clearance 0.15 mm. The minimum oil film thickness is 0.04 mm.

> [!question]- Part 1. Find the radial clearance and the diametral clearance ratio.
> **Hint**
>
> $c_1 = c/2$; ratio $= c/d$
>
> **Work**
>
> $c_1 = 0.075$ mm; $c/d = 0.00200$
>
> **Answer:** $c_1 = 0.07500$ mm; $c/d = 0.002000$

> [!question]- Part 2. Find the eccentricity and the eccentricity ratio.
> **Hint**
>
> $e = c_1 - h_0$; $\varepsilon = e/c_1$
>
> **Work**
>
> $e = 0.035$ mm; $\varepsilon = 0.467$
>
> **Answer:** $e = 0.03500$ mm; $ε = 0.4667$

### SB9

An oil of specific gravity 0.9 has a Saybolt universal viscosity of 200 seconds.

> [!question]- Part 1. Find the absolute viscosity in kg/m·s.
> **Hint**
>
> $Z = \rho_{sp}(0.00022S - 0.18/S)$
>
> **Work**
>
> $Z = 0.0388$ kg/m·s
>
> **Answer:** $Z = 0.03879$ kg/m·s

> [!question]- Part 2. Express it in centipoise.
> **Hint**
>
> 1 kg/m·s = 1000 cP
>
> **Work**
>
> $Z = 38.8$ cP
>
> **Answer:** $Z = 38.79$ cP

### SB10

A full journal bearing has a 3 in. diameter, $L/D$ = 1.5, and radial clearance 0.0015 in. It supports 1200 lbf at 1500 r.p.m. with oil viscosity 2.5 microreyns. Use Petroff's equation.

> [!question]- Part 1. Find the bearing pressure and dimensionless Sommerfeld number.
> **Hint**
>
> $p = W/(LD)$; $S = (\mu n_s/p)(r/c_r)^2$ with $n_s = N/60$
>
> **Work**
>
> $L = 4.50$ in.; $p = 88.89$ psi; $S = 0.7031$
>
> **Answer:** $p = 88.89$ psi; $S = 0.7031$

> [!question]- Part 2. Find the frictional torque and coefficient of friction.
> **Hint**
>
> $T_f = 4\pi^2 \mu r^3 L n_s / c_r$; $f = 2\pi^2 (\mu n_s/p)(r/c_r)$
>
> **Work**
>
> $T_f = 24.98$ lbf·in.; $f = 0.01388$
>
> **Answer:** $T_f = 24.98$ lbf·in.; $f = 0.01388$

> [!question]- Part 3. Find the friction power loss in horsepower.
> **Hint**
>
> $\text{hp} = 2\pi T_f N / (12 \times 33\,000)$
>
> **Work**
>
> $\text{hp} = 0.595$ hp
>
> **Answer:** $P = 0.5946$ hp

### SB11

A journal bearing shaft turns at 400 r.p.m. under a radial load of 35 kN with friction coefficient $\mu$ = 0.14, losing 12 kW in friction. The allowable projected bearing pressure is 550 kPa.

> [!question]- Part 1. Find the journal diameter in mm.
> **Hint**
>
> $P = \mu W (\pi d N / 60)$
>
> **Work**
>
> $d = 116.93$ mm
>
> **Answer:** $d = 116.93$ mm

> [!question]- Part 2. Find the required journal length in mm.
> **Hint**
>
> $l = W / (p\,d)$ with $p$ in N/mm² ($1\ \text{MPa} = 1000\ \text{kPa}$)
>
> **Work**
>
> $l = 544.23$ mm
>
> **Answer:** $l = 544.23$ mm


## Terms

> [!question]- SBT1. Hydrodynamic bearing
> Thick film bearing: the surfaces are completely separated by oil whose pressure is built up by the journal motion.

> [!question]- SBT2. Hydrostatic bearing
> Oil is forced in under external pressure, so it carries a steady load with no relative motion.

> [!question]- SBT3. Squeeze film bearing
> A film that carries a reversing or oscillating load because the oil resists being squeezed out between approaching surfaces.

> [!question]- SBT4. Diametral clearance and clearance ratio
> $c = D - d$; ratio $c/d$. A common value is 0.025 mm per cm of journal diameter.

> [!question]- SBT5. Eccentricity ratio (attitude)
> $\varepsilon = e/c_1 = 1 - h_0/c_1$, the ratio of eccentricity to radial clearance.

> [!question]- SBT6. Bearing modulus
> The value $K$ of $ZN/p$ at the point of minimum friction; below it the film breaks.

> [!question]- SBT7. Viscosity index
> The degree of variation of viscosity with temperature; a high index means small change.

> [!question]- SBT8. Flash point and fire point
> Flash: lowest temperature for a momentary flash with a flame within 6 mm. Fire: the oil burns continuously.

> [!question]- SBT9. Pour point
> The temperature at which the oil ceases to flow when cooled.

> [!question]- SBT10. Conformability, embeddability, bondability
> Conformability: yields to accommodate shaft deflection. Embeddability: takes in dirt without scoring the journal. Bondability: strength of the bond to the steel shell.

> [!question]- SBT11. Footstep and collar bearing
> Thrust bearings: in a footstep the shaft end rests in the bearing; in a collar bearing the shaft runs through it.

> [!question]- SBT12. Pivoted-segment (tilting-pad) thrust bearing
> A thrust bearing with pivoted shoes that tilt automatically under runner motion to form a converging hydrodynamic oil wedge.


## Theory check

> [!question]- SBQ1. How many degrees of contact in full and partial journal bearings?
> Full 360°; partial 120°.

> [!question]- SBQ2. Why is the diverging film no use?
> It widens in the direction of motion, so no positive pressure builds up.

> [!question]- SBQ3. Reynolds' four conditions for a thick film?
> Continuous oil supply; relative tangential motion; one surface free to tilt slightly; resultant oil pressure in line with the load.

> [!question]- SBQ4. Which bearing material for the most fatigue-critical service?
> Silver or silver lead (aircraft engines).

> [!question]- SBQ5. Maximum film temperature for a well designed bearing?
> About 60 °C; $t_b - t_a$ is half of $t_0 - t_a$.

> [!question]- SBQ6. What is the area used for heat dissipation?
> The projected area $l\,d$ of the bearing.

> [!question]- SBQ7. How is McKee's $c$ taken when only the radial clearance is given?
> Double it: $c = 2c_1$.

> [!question]- SBQ8. Why does the footstep bearing wear most at the outer radius?
> Wear is proportional to rubbing velocity, which grows with radius.

> [!question]- SBQ9. Typical collar bearing proportions?
> Outer diameter 1.4 to 1.8 times shaft diameter; thickness $d/6$; gap $d/3$; $\mu$ 0.03 to 0.05.

> [!question]- SBQ10. Load per bolt on a bearing cap?
> $4W/3n$, taken 33% above the nominal share.

> [!question]- SBQ11. Where should axial oil grooves be cut in a journal bearing, and why?
> In the unloaded zone perpendicular to the load line, with chamfered edges; cutting in the high-pressure load zone vents the oil film and breaks load capacity.
