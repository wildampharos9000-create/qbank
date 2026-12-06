---
type: drill-set
generated: drill_to_md
drill: ipe-material-handling
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE 11.5 Material Handling Systems"
companion: "[[Material Handling Systems]]"
tags:
  - drill
---
# Material Handling Systems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Material Handling Systems]].

## Formulas from memory

> [!question]- MHF1. Belt conveyor volumetric and mass capacity (TPH)
> $Q_v = 3600\,A\,v$ (m³/h) and $\dot{m} = 3.6\,\rho\,A\,v = \rho Q_v / 1000$ (metric tons/h), with $A$ in m², $v$ in m/s, $\rho$ in kg/m³

> [!question]- MHF2. Belt conveyor total effective pull $T_e$ (Labra / CEMA components)
> $T_e = P_1 + P_2 + P_3 = m_{\text{mat}} g H + f L g (m_{\text{mat}} + m_{\text{parts}})$, summing material lift, material friction, and loaded + empty conveyor-part friction

> [!question]- MHF3. Belt conveyor wrap tension ratio, tight-side tension, and drive motor power
> $T_1 / T_2 = e^{\mu\theta}$ (with $\theta$ in radians), $T_2 = T_e / (e^{\mu\theta} - 1)$, $T_1 = T_2 + T_e$, $P_{\text{shaft}} = T_e v$, $P_{\text{motor}} = P_{\text{shaft}} / \eta_{\text{drive}}$

> [!question]- MHF4. Screw (auger) conveyor volumetric capacity
> $Q_v = 60\,\dfrac{\pi}{4}(D^2 - d^2)\,p\,N\,\phi$ (m³/h), where $D$ is flight OD, $d$ is pipe OD, $p$ is pitch, $N$ is rpm, and $\phi$ is trough loading (fill) factor

> [!question]- MHF5. Bucket elevator roller-chain sprocket speed ratio and linear chain speed
> $N_1 T_1 = N_2 T_2$; linear chain speed $v = p\,T\,N / 12$ (fpm with $p$ in inches, $N$ in rpm) or $v = p\,T\,N / 60$ (m/s with $p$ in m)

> [!question]- MHF6. Crane or hoist lifting power
> $P = \dfrac{W\,h}{t} = W\,v$; divide ft·lb/s by $550$ for hp, or use $m g h / t$ in watts

> [!question]- MHF7. Elevator uniform acceleration from rest and dynamic cable tension
> $a = \dfrac{v_2^2 - v_1^2}{2S}$; accelerating upward, $F_t = \left(1 + \dfrac{a}{g}\right)(W_L + W_r) + F_b$ (or $T = m(g + a)$ neglecting rope weight and bending)

> [!question]- MHF8. Elevator rated load from net inside platform area $A$ (PSME / ASME A17.1)
> For $A \le 4.65\text{ m}^2$: $W = 35.10 A^2 + 326.224 A$ (kg). For $A > 4.65\text{ m}^2$: $W = 2.458 A^2 + 611.36 A - 621.4$ (kg).

> [!question]- MHF9. Building occupancy and minimum elevator count (PSME Code)
> Occupants $= A_F / 9.3$ ($A_F$ = floor area above 1st floor in m²); required elevators $= \lceil\text{No. of persons} / 220\rceil$

> [!question]- MHF10. Wire rope rule-of-thumb breaking strength and bending stress
> Breaking strength $\text{B.S.} \approx D_{\text{mm}}^2 / 20$ (metric tons, $D$ in mm); bending stress $\sigma_b = E_r (d_w / d_s)$ with $E_r \approx 12\times 10^6$ psi and $F_u = 76{,}000\,d_r^2$ lb


## Problems with fresh numbers

### MH1

An inclined troughed belt conveyor has horizontal length 100 m and vertical lift 15 m. The material cross-sectional area is 0.05 m², belt speed is 2.2 m/s, and bulk density is 900 kg/m³. Moving belt and idler mass is 32 kg/m and rolling friction factor is 0.025. At the head drive pulley, wrap angle is 220°, friction coefficient is 0.3, and drive efficiency is 0.88.

> [!question]- Part 1. Find the conveyor mass capacity in metric tons per hour (t/h).
> **Hint**
>
> $\dot{m} = 3.6\,\rho\,A\,v$
>
> **Work**
>
> $\dot{m} = 3.6(900)(0.05)(2.2) = 356.40$ t/h
>
> **Answer:** $Capacity = 356.40$ t/h

> [!question]- Part 2. Find the effective belt tension $T_e$ in kN.
> **Hint**
>
> $T_e = m_{\text{mat}} g H + f L g (m_{\text{mat}} + m_{\text{parts}})$, with $m_{\text{mat}} = \rho A$
>
> **Work**
>
> $m_{\text{mat}} = (900)(0.05) = 45.00$ kg/m; $T_e = (45.00)(9.81)(15) + (0.025)(100)(9.81)(45.00 + 32) = 8,510.2$ N
>
> **Answer:** $T_e = 8.510$ kN

> [!question]- Part 3. Find the tight-side tension $T_1$ (kN) and required drive motor power (kW).
> **Hint**
>
> $T_1 = T_e\dfrac{e^{\mu\theta}}{e^{\mu\theta} - 1}$ and $P_{\text{motor}} = \dfrac{T_e v}{1000\,\eta}$
>
> **Work**
>
> $e^{\mu\theta} = 3.1643$; $T_1 = 12,442.3$ N; $P_{\text{motor}} = 21.28$ kW
>
> **Answer:** $T_1 = 12.44$ kN; $P_motor = 21.28$ kW

### MH2

A roller chain and sprocket drives a vertical centrifugal-discharge bucket elevator. The chain pitch is 1.5 in. The driving sprocket has 13 teeth and turns at 140 rpm, while the driven head sprocket turns at 45 rpm.

> [!question]- Part 1. Determine the required integer number of teeth on the driven sprocket.
> **Hint**
>
> $N_1 T_1 = N_2 T_2$
>
> **Work**
>
> $T_2 = \dfrac{(13)(140)}{45} = 40.44 \approx 40$ teeth
>
> **Answer:** $T_2 = 40.00$ teeth

> [!question]- Part 2. Find the linear roller-chain speed in ft/min.
> **Hint**
>
> $v = p\,T_1\,N_1 / 12$
>
> **Work**
>
> $v = \dfrac{(1.5)(13)(140)}{12} = 227.50$ fpm
>
> **Answer:** $v = 227.50$ fpm

### MH3

A horizontal screw (auger) conveyor of length 15 m has flight diameter 0.25 m, pipe shaft diameter 0.089 m, and pitch 0.3 m. It turns at 60 rpm with a trough fill factor of 0.35 carrying grain of bulk density 700 kg/m³ (material factor $F_m = 1$).

> [!question]- Part 1. Find the mass capacity in metric tons per hour (t/h).
> **Hint**
>
> $Q_v = 60\,\frac{\pi}{4}(D^2 - d^2)p N \phi$ and $\dot{m} = \rho Q_v / 1000$
>
> **Work**
>
> $Q_v = 16.20$ m³/h; $\dot{m} = 11.34$ t/h
>
> **Answer:** $Capacity = 11.34$ t/h

> [!question]- Part 2. Find the material friction power $P_m$ in kW.
> **Hint**
>
> $P_m = \dot{m}_{\text{kg/s}}\,g\,L\,F_m / 1000$
>
> **Work**
>
> $\dot{m} = 3.151$ kg/s; $P_m = (3.151)(9.81)(15)(1)/1000 = 0.464$ kW
>
> **Answer:** $P_m = 0.4636$ kW

### MH4

A casting weighing 300 lb is lifted vertically 20 ft in 12 s by an overhead traveling bridge crane.

> [!question]- Part 1. What hoisting horsepower is developed at the hook?
> **Hint**
>
> $P = W\,h / (550\,t)$
>
> **Work**
>
> $P = \dfrac{(300)(20)}{(12)(550)} = 0.91$ hp
>
> **Answer:** $Power = 0.9091$ hp

### MH5

A construction elevator rises 366 m at an operating speed of 5 m/s and reaches full speed from rest in 12.5 m. When loaded, its total mass is 2500 kg.

> [!question]- Part 1. Determine the uniform acceleration of the elevator in m/s².
> **Hint**
>
> $a = v^2 / (2S)$
>
> **Work**
>
> $a = \dfrac{5^2}{2(12.5)} = 1.00$ m/s²
>
> **Answer:** $a = 1.000$ m/s²

> [!question]- Part 2. Find the dynamic hoisting cable tension during upward acceleration in kN (neglecting rope mass and bending).
> **Hint**
>
> $T = m(g + a)$
>
> **Work**
>
> $T = (2500)(9.81 + 1.000)/1000 = 27.02$ kN
>
> **Answer:** $T = 27.02$ kN

### MH6

Use the PSME Code elevator platform-area formulas for maximum rated load.

> [!question]- Part 1. Find the maximum rated load (kg) for a car with net inside platform area $A = 4.5$ m² ($\le 4.65$ m²).
> **Hint**
>
> $W = 35.10 A^2 + 326.224 A$
>
> **Work**
>
> $W = 35.10(4.5)^2 + 326.224(4.5) = 2,178.8$ kg
>
> **Answer:** $W_small = 2,178.8$ kg

> [!question]- Part 2. Find the maximum rated load (kg) for a freight/large car with net inside platform area $A = 15$ m² ($> 4.65$ m²).
> **Hint**
>
> $W = 2.458 A^2 + 611.36 A - 621.4$
>
> **Work**
>
> $W = 2.458(15)^2 + 611.36(15) - 621.4 = 9,102.0$ kg
>
> **Answer:** $W_large = 9,102.0$ kg

### MH7

A multi-storey building has 1280 occupants above the first floor.

> [!question]- Part 1. How many elevators are required by the PSME Code rule (220 persons per elevator, rounded up)?
> **Hint**
>
> $N_{\text{elev}} = \lceil \text{No. of persons} / 220 \rceil$
>
> **Work**
>
> $\dfrac{1280}{220} = 5.82 \rightarrow 6$ elevators
>
> **Answer:** $Elevators = 6.000$ elevators


## Terms

> [!question]- MHT1. Belt conveyor take-up (gravity vs. screw)
> Adjustable pulley assembly that maintains slack-side tension $T_2$ and absorbs belt stretch; gravity take-up holds constant tension automatically, while screw take-up is manually adjusted on short belts.

> [!question]- MHT2. Flight / scraper conveyor
> Series of metal flights attached at intervals to a chain dragging material along a trough; low first cost but high power consumption and abrasive wear.

> [!question]- MHT3. Pivoted bucket carrier
> Conveyor whose buckets are supported on rollers and stay upright until tripped, so it can both lift vertically and convey horizontally (coal, copra, grains).

> [!question]- MHT4. Dilute-phase vs. dense-phase pneumatic conveying
> Dilute phase uses high gas velocity ($15\text{--}35\text{ m/s}$) and low solids-to-air ratio ($<15$) in suspension; dense phase uses low velocity ($2\text{--}10\text{ m/s}$), high pressure, and high solids loading ($>20$) in plugs for fragile or abrasive solids.

> [!question]- MHT5. Overhead traveling (EOT) bridge crane vs. gantry crane
> An EOT crane runs on parallel elevated building runways and serves the bay between them; a gantry crane is similar except its bridge is supported on two or more movable ground legs.

> [!question]- MHT6. Jib crane vs. boom
> A jib is a horizontal swinging arm supporting a trolley hoist at fixed inclination; a boom is an inclined arm that luffs (changes its angle with the horizontal).

> [!question]- MHT7. Crawler crane vs. derrick crane
> A crawler crane is a boom-type mobile crane mounted on endless tracks or treads; a derrick crane is a stationary hoisting crane with mast and boom (ship loading, construction) without a hoistway or guided car.

> [!question]- MHT8. Buffer vs. bumper (cranes and elevators)
> A buffer is an energy-absorbing cushioning device that stops a descending car or counterweight beyond its lowest limit of travel (or cushions crane end impact); a bumper is a rigid stop at the limit of crane travel.

> [!question]- MHT9. Cab vs. cage (cranes) and trolley
> A cab houses the operator, hoisting mechanism, and controls; a cage houses the operator and controls only. A trolley is the carriage holding the hoist that travels along an overhead beam or bridge.

> [!question]- MHT10. Traction elevator vs. winding-drum elevator
> A traction elevator drives the car and counterweight by friction between parallel wire ropes and a grooved driving sheave; a drum elevator anchors the ropes directly to a grooved winding drum.


## Theory check

> [!question]- MHC1. What are the Philippine OSHS height thresholds for guarding screw conveyors?
> At 2,100 mm or less above the floor/working level, cover completely with substantial lids; at 600 mm or less above the floor (or below floor), guard with standard railings or substantial covers/gratings.

> [!question]- MHC2. What are the minimum hoisting rope count and minimum rope diameter for traction vs. drum elevators?
> Minimum 3 hoisting ropes for traction elevators and 2 for drum-type elevators; minimum diameter for hoisting and counterweight ropes is 9.5 mm (3/8 in) under ASME A17.1.

> [!question]- MHC3. What is the ASME A17.1 minimum factor of safety for passenger elevator suspension ropes at 1,500 fpm (and at 50, 350, 450 fpm)?
> 11.90 at 1,500 fpm (and 1,400+ fpm); 7.60 at 50 fpm; 9.50 at 350 fpm; 10.00 at 450 fpm.

> [!question]- MHC4. What are the building code hoistway grouping and 24-hour service rules for elevators?
> When 4 or more elevators serve the same part of a building, place them in not less than 2 hoistways with a maximum of 4 elevators per hoistway; apartments/condominiums of 5 storeys or more keep at least 1 passenger elevator on 24-hour constant service (PD 1096).

> [!question]- MHC5. What are the ASME B30.5 crane hand signals for Stop and Two-Hand Hoist?
> Stop: one arm extended, palm down, hold position rigidly. Two-hand hoist: hold both arms horizontally at sides, fully extended, and move upward and return.

> [!question]- MHC6. What must be legibly marked on every hoist load block, and how often are crane brakes inspected?
> Every hoist or load block must be legibly marked with its rated load capacity; mechanically and electrically operated brakes must be inspected periodically.

> [!question]- MHC7. What are the maximum inclination angle and maximum rated speed of an escalator?
> Maximum inclination 30° from the horizontal; maximum rated speed 38 m/min (125 fpm) measured along the inclination.

> [!question]- MHC8. Why does a centrifugal-discharge bucket elevator run faster than a continuous-discharge elevator?
> Centrifugal discharge relies on centrifugal force at the head pulley to fling material clear of spaced buckets into the chute; continuous discharge runs slowly so close-spaced triangular buckets pour gently over the back of the preceding bucket.
