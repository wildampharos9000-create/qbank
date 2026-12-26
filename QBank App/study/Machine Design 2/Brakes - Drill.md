---
type: drill-set
generated: drill_to_md
drill: md2-brakes
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 25 Brakes & Llovido Section P"
companion: "[[Brakes]]"
tags:
  - drill
---
# Brakes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Brakes]].

## Formulas from memory

> [!question]- BRF1. Energy absorbed, translation and rotation
> $E = \tfrac12 m(v_1^2 - v_2^2) + \tfrac12 I(\omega_1^2 - \omega_2^2) + mg(h_1 - h_2)$

> [!question]- BRF2. Braking force and torque from the energy
> $F_t = E/(\pi d N t)$ ($N$ mean speed, $t$ braking time); $T_B = F_t r$

> [!question]- BRF3. Heat generated and heat dissipated
> $H_g = \mu R_N v = \mu p A v$; $H_d = C(t_1 - t_2)A_r$

> [!question]- BRF4. Temperature rise of the drum
> $\Delta t = H_g/(m_b c)$

> [!question]- BRF5. Equivalent coefficient of friction, shoe angle over 60 degrees
> $\mu' = \dfrac{4\mu\sin\theta}{2\theta + \sin 2\theta}$, $2\theta$ the shoe angle

> [!question]- BRF6. Shoe bearing pressure
> $p_b = R_N/A_b$, $A_b = w(2r\sin\theta)$

> [!question]- BRF7. Single block, line of $F_t$ passes through the fulcrum
> $T_B = \mu R_N r = \mu P l r / x$

> [!question]- BRF8. Single block, $F_t$ at distance $a$ from the fulcrum
> $R_N = Pl/(x \pm \mu a)$; minus sign is self-energizing

> [!question]- BRF9. Self-locking condition for a single block brake
> $x \le \mu a$

> [!question]- BRF10. Band brake tension ratio and torque
> $T_1/T_2 = e^{\mu\theta}$; $T_B = (T_1 - T_2)r$

> [!question]- BRF11. Differential band brake, moments about the fulcrum
> $Pl = T_2 a - T_1 b$ (T_2 on the longer arm $a$, tight side on $b$) or $Pl = T_1 a - T_2 b$; self-locking when $P \le 0$

> [!question]- BRF12. Band and block brake
> $T_1/T_2 = \left(\dfrac{1 + \mu\tan\theta}{1 - \mu\tan\theta}\right)^n$, $2\theta$ the angle of one block

> [!question]- BRF13. Internal expanding shoe, torque and moments
> $T_B = \mu p_1 b r^2(\cos\theta_1 - \cos\theta_2)$; leading $F_1 l = M_N - M_F$, trailing $F_2 l = M_N + M_F$

> [!question]- BRF14. US-unit friction horsepower and cast-iron drum specific heat (Faires)
> $\text{fhp} = \dfrac{F\,v_m}{33\,000} = \dfrac{T_f\,n}{63\,000}$; cast iron $c \approx 101\ \text{ft}\cdot\text{lb}/(\text{lb}\cdot{}^\circ\text{F})$

> [!question]- BRF15. Differential band brake self-locking condition in terms of arm ratio
> $a/b \le e^{\mu\theta}$ (equivalently $P \le 0$ in the self-energizing direction)


## Problems with fresh numbers

### BR1

A vehicle of mass 1200 kg runs down a hill of slope 1 in 8 at 25 m/s and is stopped in 60 m. The tyre diameter is 600 mm. The brake drum has mass 20 kg, cast iron, $c$ = 520 J/kg°C, and takes all the heat. Weight is shared equally by the four wheels.

> [!question]- Part 1. Find the energy the brakes absorb.
> **Hint**
>
> kinetic plus potential energy
>
> **Work**
>
> $E_K = 375,000$; $E_P = 88,290$; $E = 463,290$ J
>
> **Answer:** $E = 463,290$ J

> [!question]- Part 2. Find the average braking torque.
> **Hint**
>
> $F_t = E/s$, $T_B = F_t r$
>
> **Work**
>
> $F_t = 7,721.5$ N; $T_B = 2,316.4$ N·m
>
> **Answer:** $T_B = 2,316.4$ N·m

> [!question]- Part 3. Find the drum temperature rise and the least tyre friction coefficient.
> **Hint**
>
> $\Delta t = E/(m_b c)$; $\mu = F_t/mg$
>
> **Work**
>
> $\Delta t = 44.5$ °C; $\mu = 0.66$
>
> **Answer:** $Δt = 44.55$ °C; $μ = 0.6559$

### BR2

A single block brake has a drum of 250 mm diameter and a shoe angle $2\theta$ = 90 degrees, pivoted to the lever. The force $P$ = 800 N acts 450 mm from the fulcrum; the normal force line is 200 mm from the fulcrum and the friction line 50 mm below it (self-energizing side). $\mu$ = 0.35.

> [!question]- Part 1. Find the equivalent coefficient of friction.
> **Hint**
>
> $\mu' = 4\mu\sin\theta/(2\theta + \sin2\theta)$
>
> **Work**
>
> $\mu' = 0.385$
>
> **Answer:** $μ' = 0.3851$

> [!question]- Part 2. Find the braking torque.
> **Hint**
>
> $P(450) + F_t(50) = F_t(200)/\mu'$
>
> **Work**
>
> $F_t = 767.0$ N; $T_B = F_t(0.125) = 95.87$ N·m
>
> **Answer:** $T_B = 95.87$ N·m

### BR3

A block brake on a 300 mm drum must give 360 N·m, $\mu$ = 0.3. The normal force line is 200 mm from the fulcrum, the friction force line passes 50 mm from it, and the lever force acts 800 mm from the fulcrum. Clockwise the friction helps; counterclockwise it opposes.

> [!question]- Part 1. Find the force $P$ for clockwise rotation.
> **Hint**
>
> $800P + 50F_t = 200R_N$
>
> **Work**
>
> $F_t = 2,400$; $R_N = 8,000$; $P = 1,850$ N
>
> **Answer:** $P_cw = 1,850$ N

> [!question]- Part 2. Find the force $P$ for counterclockwise rotation.
> **Hint**
>
> $800P = 50F_t + 200R_N$
>
> **Work**
>
> $P = 2,150$ N
>
> **Answer:** $P_ccw = 2,150$ N

> [!question]- Part 3. Find the distance $x$ of the fulcrum from the friction line that makes the brake self-locking (clockwise).
> **Hint**
>
> $F_t x = R_N(200)$
>
> **Work**
>
> $x = 667$ mm
>
> **Answer:** $x = 666.7$ mm

### BR4

A 650 mm rope drum of an elevator carries a 1 m brake drum with four cast iron shoes, each subtending 45°. Loaded mass 1500 kg, speed 2 m/s, stopped in 2.75 m, $\mu$ = 0.2, allowable pressure 0.3 N/mm².

> [!question]- Part 1. Find the shoe width.
> **Hint**
>
> load = $mg + ma$; torque = load × rope drum radius; $A_b = w\,2r\sin\theta$
>
> **Work**
>
> $a = 0.727$; $W = 15,806$ N; $F_t$ per shoe $= 2,568.5$; $R_N = 12,842$; $w = 111.9$ mm
>
> **Answer:** $w = 111.9$ mm

> [!question]- Part 2. Find the heat generated in stopping the elevator.
> **Hint**
>
> kinetic plus potential energy
>
> **Work**
>
> $Q = 43,466$ J
>
> **Answer:** $Q = 43,466$ J

### BR5

A double shoe brake with a 350 mm drum and shoes of 90 degrees each (layout of Khurmi Fig. 25.11: spring 450 mm, normal 200 mm, friction 135 mm from the fulcrums) must absorb 1200 N·m with $\mu$ = 0.45. Bearing pressure limit 0.3 N/mm².

> [!question]- Part 1. Find the spring force $S$.
> **Hint**
>
> $F_{t1} = 450S/(200/\mu' + 135)$, $F_{t2} = 450S/(200/\mu' - 135)$; $T = (F_{t1}+F_{t2})r$
>
> **Work**
>
> $\mu' = 0.495$; $S = 2,734$ N
>
> **Answer:** $S = 2,734$ N

> [!question]- Part 2. Find the shoe width (design for the heavier-loaded shoe).
> **Hint**
>
> $R_{N2} = F_{t2}/\mu'$
>
> **Work**
>
> $R_{N2} = 9,239$ N; $w = 124.4$ mm
>
> **Answer:** $w = 124.4$ mm

### BR6

A simple band brake on a 700 mm drum at 150 r.p.m. absorbs 35 kW. $\mu$ = 0.25, lap 240°. One end is fixed at O; the other is on the arm 125 mm from O; the arm is 750 mm long. Take the tension-arm of $T_2$ as 62.5$\sqrt2$ mm (Khurmi Fig. 25.16 layout, drum turning so that O is tight). Band 2.5 mm thick, stress 60 MPa.

> [!question]- Part 1. Find $T_1$ and $T_2$.
> **Hint**
>
> $T_B = 60P/2\pi N$; $T_1 - T_2 = T_B/r$; $T_1/T_2 = e^{\mu\theta}$
>
> **Work**
>
> $T_B = 2,228$ N·m; $T_1 - T_2 = 6,366$; $T_2 = 3,442$; $T_1 = 9,808$ N
>
> **Answer:** $T_1 = 9,808$ N; $T_2 = 3,442$ N

> [!question]- Part 2. Find the pull $P$ at the end of the arm and the band width.
> **Hint**
>
> $750P = T_2 \times 88.4$; $T_1 = \sigma w t$
>
> **Work**
>
> $P = 406$ N; $w = 65.4$ mm
>
> **Answer:** $P = 405.6$ N; $w = 65.39$ mm

### BR7

A differential band brake on a 350 mm drum sustains 300 N·m, lap 200°, $\mu$ = 0.25. The band ends are on A (150 mm from the fulcrum O) and B (35 mm from O, on the other side); the lever force acts 500 mm from O. Clockwise, A is slack.

> [!question]- Part 1. Find $T_1$ and $T_2$.
> **Hint**
>
> $T_1 - T_2 = T/r$, $T_1/T_2 = e^{\mu\theta}$
>
> **Work**
>
> $T_1 = 2,945$; $T_2 = 1,230$ N
>
> **Answer:** $T_1 = 2,945$ N; $T_2 = 1,230$ N

> [!question]- Part 2. Find $P$ clockwise and counterclockwise.
> **Hint**
>
> cw: $500P = 150T_2 - 35T_1$; ccw: $500P = 150T_1 - 35T_2$
>
> **Work**
>
> $P_{cw} = 163.0$; $P_{ccw} = 797.3$ N
>
> **Answer:** $P_cw = 163.0$ N; $P_ccw = 797.3$ N

> [!question]- Part 3. Find OA that makes the brake self-locking clockwise.
> **Hint**
>
> $T_2\,OA = T_1\,OB$
>
> **Work**
>
> $OA = 84$ mm
>
> **Answer:** $OA = 83.76$ mm

### BR8

A band and block brake has 12 blocks, each subtending 15° at the centre of a drum; drum plus blocks give an effective diameter of 1 m. It absorbs 150 kW at 200 r.p.m.; $\mu$ = 0.4. The slack end is on A (150 mm from the fulcrum), the tight end on B (30 mm on the other side); the lever force acts 500 mm from O (Khurmi Fig. 25.34).

> [!question]- Part 1. Find the tension ratio $T_1/T_2$.
> **Hint**
>
> $\left(\dfrac{1+\mu\tan\theta}{1-\mu\tan\theta}\right)^n$
>
> **Work**
>
> $T_1/T_2 = 3.543$
>
> **Answer:** $T_1/T_2 = 3.543$

> [!question]- Part 2. Find $T_1$, $T_2$ and the force $P$.
> **Hint**
>
> $T_1 - T_2 = 60P_w/(\pi D N)$; $500P = 150T_2 - 30T_1$
>
> **Work**
>
> $T_1 - T_2 = 14,324$; $T_1 = 19,956$; $T_2 = 5,632$; $P = 492.3$ N
>
> **Answer:** $T_1 = 19,956$ N; $T_2 = 5,632$ N; $P = 492.3$ N

### BR9

Two internal shoes act on a drum of 150 mm radius (Khurmi Fig. 25.37). Lining width 40 mm, pressure $p = 0.4\sin\theta$ N/mm², $\mu$ = 0.4; each shoe runs from $\theta_1$ = 25° to $\theta_2$ = 125° about its pivot, $OO_1 = 100/\cos25°$ mm, and each force acts 200 mm from its pivot.

> [!question]- Part 1. Find the total braking torque for both shoes.
> **Hint**
>
> $T = \mu p_1 b r^2(\cos\theta_1 - \cos\theta_2)$ per shoe
>
> **Work**
>
> one shoe $= 213,103$ N·mm; total $= 2\,T_1 = 426.2$ N·m
>
> **Answer:** $T_B = 426.2$ N·m

> [!question]- Part 2. Find the forces $F_1$ (leading) and $F_2$ (trailing).
> **Hint**
>
> $F_1 l = M_N - M_F$, $F_2 l = M_N + M_F$
>
> **Work**
>
> $M_N = 344,015$; $M_F = 187,025$; $F_1 = 785$; $F_2 = 2,655$ N
>
> **Answer:** $F_1 = 785.0$ N; $F_2 = 2,655$ N


## Terms

> [!question]- BRT1. Brake
> A device that applies artificial friction to a moving member to slow or stop it, absorbing kinetic or potential energy as heat.

> [!question]- BRT2. Clutch versus brake
> A clutch keeps driving and driven members moving together; a brake stops or controls the speed of a moving member.

> [!question]- BRT3. Self-energizing brake
> Friction on the shoe or band helps apply the brake, so less operating force is needed.

> [!question]- BRT4. Self-locking brake
> Friction is enough to apply the brake with no external force ($P \le 0$); used only as a back stop.

> [!question]- BRT5. Radial and axial brakes
> Radial: block (shoe) and band, external or internal. Axial: disc and cone.

> [!question]- BRT6. Pivoted shoe
> Shoe pivoted to the lever when the angle of contact exceeds 60 degrees, to give even wear; uses $\mu'$.

> [!question]- BRT7. Leading and trailing shoe
> In an internal expanding brake, the leading (primary) shoe is dragged by the drum into the lining, so friction helps apply it; the trailing (secondary) shoe is dragged away from it and needs more force.

> [!question]- BRT8. Product $p\,v$
> Pressure times rubbing speed, used in place of temperature rise; high $pv$ means fast lining wear.

> [!question]- BRT9. Fade
> Loss of braking effectiveness as the lining heats up and its friction coefficient falls.


## Theory check

> [!question]- BRQ1. Up to what shoe angle is the pressure taken as uniform?
> About 60 degrees ($2\theta \le 60°$); above that use the equivalent $\mu'$.

> [!question]- BRQ2. Why is a double block brake used on crane wheels?
> The two shoes at the ends of a diameter cancel the side load on the shaft bearings that a single block causes.

> [!question]- BRQ3. Which brake is used on railway trains and which on motor cars?
> Block (shoe) brake on trains; internal expanding brake on cars.

> [!question]- BRQ4. Should a brake be self-energizing or self-locking?
> Self-energizing, never self-locking (except a back stop); keep $x > \mu a$.

> [!question]- BRQ5. Maximum permitted lining temperatures?
> 65 to 70 °C leather, fibre, wood; 90 to 105 °C asbestos and slightly lubricated metal; 180 to 225 °C automobile asbestos blocks.

> [!question]- BRQ6. In a simple band brake with one end on the fulcrum, which end is tight?
> It depends on the rotation: the fulcrum end is tight for one direction and slack for the other, so $P$ differs between directions.

> [!question]- BRQ7. Maximum band width for a simple band brake?
> 150 mm for drums over 1 m diameter, 100 mm under 1 m; thickness about $0.005\,d$.

> [!question]- BRQ8. Condition for a differential band brake to be self-locking?
> $P \le 0$: clockwise $T_2 a \le T_1 b$ (and likewise for the other direction).

> [!question]- BRQ9. What is the shoe pressure variation in an internal expanding shoe?
> $p_N = p_1\sin\theta$, with $\theta$ measured from the pivot line.

> [!question]- BRQ10. What is the difference between brake fade and brake binding?
> Fade is a drop in friction coefficient as the lining overheats; binding is continuous dragging caused by drum expansion or insufficient shoe clearance.
