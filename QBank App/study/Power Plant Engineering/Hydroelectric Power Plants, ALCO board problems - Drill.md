---
type: drill-set
generated: drill_to_md
drill: ppe-hydro-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "9.10 Hydroelectric Power Plants (ALCO additions)"
companion: "[[P4C.10 Hydroelectric Power Plants]]"
board-subject: PIPE
tags:
  - drill
---
# Hydroelectric Power Plants, ALCO board problems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.10 Hydroelectric Power Plants]].

## Formulas from memory

> [!question]- HAF1. Net head from gross head with a percentage loss
> $h = h_g(1 - \%)$, $h_g = h/(1 - \%)$; head-water elevation $= $ tail-water elevation $+ h_g$

> [!question]- HAF2. Annual energy
> $E = \gamma Q h\,e_te_g \times 24 \times \text{days}$ (8760 h in a full year)

> [!question]- HAF3. Morse head loss in a penstock
> $h_L = \dfrac{2fLv^2}{gD}$ (Fanning-type coefficient), against Darcy $\dfrac{fLv^2}{2gD}$

> [!question]- HAF4. Turbine power with exit velocity and friction
> $P = \gamma Q\left(h - \dfrac{v^2}{2g}\right) - 2\pi TN$

> [!question]- HAF5. Specific speed, English units
> $N_s = N\sqrt{\text{hp}}/h_{ft}^{5/4}$; 1 hp = 0.746 kW

> [!question]- HAF6. Mechanical efficiency of a turbine
> $e_m = e_{overall}/(e_he_v)$, $e_v = 1$ if not given

> [!question]- HAF7. Pelton wheel diameter
> $D = \phi\sqrt{2gh}/(\pi N)$, $N$ in rev/s

> [!question]- HAF8. Pressure from a total head at the casing
> $p/\gamma = h - v^2/2g$; 14.7 psi = 101.325 kPa


## Problems with fresh numbers

### HAN1

A small plant must supply 52650000 kWh a year (8760 h). The flow is 1800 m³/min, the tail-water level 480 m, the turbine efficiency 0.87 and the generator efficiency 0.92. The head-works loss is 0.038 of the available (gross) head.

> [!question]- Part 1. Find the net head.
> **Hint**
>
> $P_{out} = \gamma Q h\,e_te_g$
>
> **Work**
>
> $P_{out} = 6,010.3$ kW; $Q = 30.00$ m³/s; $h = 25.52$ m
>
> **Answer:** $h = 25.52$ m

> [!question]- Part 2. Find the head-water elevation.
> **Hint**
>
> $h_g = h/(1 - \text{loss})$
>
> **Work**
>
> $h_g = 26.52$ m; elevation $= 506.5$ m
>
> **Answer:** $elev = 506.5$ m

### HAN2

At a proposed site the head-water elevation is 650 m and the tail-water elevation 450 m. The flow is that of a rectangular channel 4 m wide and 0.6 m deep at 5 m/s. The head-works loss is 0.04 of the available head; turbine 0.85, generator 0.92; the plant runs 350 days a year.

> [!question]- Part 1. Find the generator output.
> **Hint**
>
> $Q = wdv$; $h = h_g(1 - \text{loss})$
>
> **Work**
>
> $Q = 12.00$ m³/s; $h = 192.0$ m; $P = 17,675$ kW
>
> **Answer:** $P = 17,675$ kW

> [!question]- Part 2. Find the annual energy.
> **Hint**
>
> $E = P \times 24 \times \text{days}$
>
> **Work**
>
> $E = 148,469,594$ kWh
>
> **Answer:** $E = 148,469,594$ kWh

### HAN3

A Pelton turbine is installed 40 m below the head gate of its penstock. The friction head loss is 0.12 of that elevation. The penstock is 80 m long with a Morse friction coefficient of 0.00093. Take the penstock velocity as $\sqrt{2gh}$ with $h$ the net head, as the ALCO key does.

> [!question]- Part 1. Find the penstock diameter.
> **Hint**
>
> $h_L = 2fLv^2/(gD)$
>
> **Work**
>
> $h = 35.20$ m; $v = 26.28$ m/s; $D = 2.182$ m
>
> **Answer:** $D = 2.182$ m

> [!question]- Part 2. Find the power output.
> **Hint**
>
> $P = \gamma Q h$
>
> **Work**
>
> $Q = 98.31$ m³/s; $P = 33,946$ kW
>
> **Answer:** $P = 33,946$ kW

### HAN4

Water falls 60 m at 0.9 m³/s and drives a turbine coupled to a 160 rpm generator. The total friction torque is 500 N·m and the water leaves the blades at 5 m/s.

> [!question]- Part 1. Find the water power with the exit velocity taken off.
> **Hint**
>
> $h' = h - v^2/2g$
>
> **Work**
>
> $h' = 58.73$ m; $P_w = 518.5$ kW
>
> **Answer:** $P_w = 518.5$ kW

> [!question]- Part 2. Find the turbine brake power.
> **Hint**
>
> subtract $2\pi TN$
>
> **Work**
>
> $P_f = 8.38$ kW; $P_T = 510.1$ kW
>
> **Answer:** $P_T = 510.1$ kW

### HAN5

A hydroelectric turbine develops 1500 kW brake power at 400 rpm under a net head of 40 m.

> [!question]- Part 1. Find the specific speed in English units.
> **Hint**
>
> $N_s = N\sqrt{hp}/h_{ft}^{5/4}$
>
> **Work**
>
> hp $= 2,011$; $h = 131.24$ ft; $N_s = 40.38$
>
> **Answer:** $N_s = 40.38$

### HAN6

A Francis turbine has a gross head of 140 m with a friction loss of 6.5 m and a discharge of 5 m³/s at turbine efficiency 0.9. A chart gives a specific speed (English units) of 33 for this head. The generator is 60 Hz.

> [!question]- Part 1. Find the brake power in hp and the rated speed.
> **Hint**
>
> $N = N_sh_{ft}^{5/4}/\sqrt{hp}$
>
> **Work**
>
> $P = 5,893$ kW $= 7,900$ hp; $h = 438.0$ ft; $N = 744.0$ rpm
>
> **Answer:** $N = 744.0$ rpm

> [!question]- Part 2. Find the number of poles (nearest even number).
> **Hint**
>
> $P = 120f/N$
>
> **Work**
>
> $P = 9.68$, so 10 poles
>
> **Answer:** $poles = 9.678$; $poles (even) = 10.00$

### HAN7

A Francis turbine's reservoir is 60 m above the centre line of the spiral casing; the inlet velocity is 6 m/s and no head is lost to friction. The hydraulic efficiency is 0.85, the overall efficiency 0.83, and leakage is negligible.

> [!question]- Part 1. Find the gauge pressure at the inlet in psi.
> **Hint**
>
> $p/\gamma + v^2/2g = h$
>
> **Work**
>
> $p = 570.6$ kPa $= 82.78$ psi
>
> **Answer:** $p = 82.78$ psi

> [!question]- Part 2. Find the mechanical efficiency.
> **Hint**
>
> $e_m = e_o/(e_h e_v)$, $e_v = 1$
>
> **Work**
>
> $e_m = 97.65$ %
>
> **Answer:** $e_m = 97.65$ %

### HAN8

A Pelton wheel runs at 250 rpm under an effective head of 150 m with a speed ratio $\phi$ = 0.45. Separately, water flows at 2.5 m/s in a horizontal pipe 0.2 m in diameter, losing 172.4 kPa of pressure over 304.8 m.

> [!question]- Part 1. Find the wheel diameter.
> **Hint**
>
> $D = \phi\sqrt{2gh}/(\pi N)$, $N$ in rev/s
>
> **Work**
>
> $D = 1.86$ m
>
> **Answer:** $D = 1.865$ m

> [!question]- Part 2. Find the Darcy friction factor of the pipe.
> **Hint**
>
> $h_L = \Delta p/\gamma$; $f = h_L(2gD)/(Lv^2)$
>
> **Work**
>
> $h_L = 17.57$ m; $f = 0.0362$
>
> **Answer:** $f = 0.03620$


## Terms

> [!question]- HAT1. Head-works loss
> A loss in the intake works and conduit, quoted as a fraction of the gross head.

> [!question]- HAT2. Secondary energy (key's reading)
> Plant rating times overall efficiency times hours, less the energy supplied.

> [!question]- HAT3. Specific speed in the ALCO key
> $N\sqrt{hp}/h_{ft}^{5/4}$, English units; chart values may be given without being stated.

> [!question]- HAT4. Speed ratio $\phi$
> Peripheral velocity over $\sqrt{2gh}$; 0.43 to 0.47 for a Pelton wheel.

> [!question]- HAT5. Minimum flow for a stated power
> The flow at 100 % efficiency, $P/(gh)$.


## Theory check

> [!question]- HAQ1. ALCO No. 21 prints 532.40 kW. What is the corrected turbine power?
> 523.4 kW: water power 532.4 minus 9.05 kW of friction.

> [!question]- HAQ2. Why do ALCO Nos. 14 and 20 use $v = \sqrt{2gh}$ in the penstock?
> It is a board convention that closes the problem; the true pipe velocity is far lower.

> [!question]- HAQ3. A loss of 4 % of the available head: gross head from net head?
> $h_g = h/0.96$, not $h/1.04$.

> [!question]- HAQ4. Rated speed comes out as 382 rpm. What is used?
> The nearest standard synchronous speed, 400 rpm (18 poles at 60 Hz).

> [!question]- HAQ5. Which efficiency is 1 when leakage is neglected?
> The volumetric efficiency.
