---
type: drill-set
generated: drill_to_md
drill: md2-spur-gears
area: Machine Design, Materials and Shop Practice
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 28 Spur Gears"
companion: "[[D6.12 Spur Gears]]"
board-subject: MD
tags:
  - drill
---
# Spur Gears - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[D6.12 Spur Gears]].

## Formulas from memory

> [!question]- SGF1. Module, circular pitch, diametral pitch
> $m = D/T$; $p_c = \pi D/T = \pi m$; $p_d = T/D = \pi/p_c$ so $p_c\,p_d = \pi$

> [!question]- SGF2. Centre distance and velocity ratio
> $L = m(T_1+T_2)/2 = (D_1+D_2)/2$; $V.R. = T_G/T_P = D_G/D_P$

> [!question]- SGF3. Standard 20° full depth proportions
> addendum $1m$, dedendum $1.25m$, working depth $2m$, total depth $2.25m$, clearance $0.25m$, tooth thickness $1.5708m$

> [!question]- SGF4. Stub 20° proportions
> addendum $0.8m$, dedendum $1m$, working depth $1.6m$, total depth $1.8m$, clearance $0.2m$

> [!question]- SGF5. Minimum pinion teeth to avoid interference (systems)
> 14½° composite 12; 14½° full depth 32; 20° full depth 18; 20° stub 14

> [!question]- SGF6. Teeth to avoid interference, any ratio
> $T_P = \dfrac{2A_W}{G\left[\sqrt{1 + \frac1G\left(\frac1G + 2\right)\sin^2\phi} - 1\right]}$

> [!question]- SGF7. Lewis equation
> $W_T = \sigma_w\, b\, \pi m\, y = (\sigma_o C_v)\,b\,\pi m\,y$

> [!question]- SGF8. Lewis form factor y
> 14½°: $0.124 - 0.684/T$; 20° full depth: $0.154 - 0.912/T$; 20° stub: $0.175 - 0.841/T$

> [!question]- SGF9. Barth velocity factor
> ordinary cut $C_v = 3/(3+v)$; carefully cut $4.5/(4.5+v)$; ground $6/(6+v)$; $v$ in m/s

> [!question]- SGF10. Design tangential load
> $W_T = (P/v)\,C_S$, $v = \pi D N/60$

> [!question]- SGF11. Buckingham dynamic load
> $W_D = W_T + \dfrac{21v(bC + W_T)}{21v + \sqrt{bC + W_T}}$

> [!question]- SGF12. Static (endurance) tooth load and safety rule
> $W_S = \sigma_e b \pi m y$; $W_S \ge 1.25 W_D$ steady, $1.35$ pulsating, $1.5$ shock

> [!question]- SGF13. Wear load
> $W_w = D_P\, b\, Q\, K$; $Q = 2\,V.R./(V.R.+1)$ external; $K = \dfrac{\sigma_{es}^2 \sin\phi}{1.4}\left(\dfrac1{E_P}+\dfrac1{E_G}\right)$

> [!question]- SGF14. Steel strength relations
> $\sigma_o = \sigma_u/3$; $\sigma_e = 1.75\,$BHN; $\sigma_{es} = 2.8\,$BHN $- 70$ (MPa)

> [!question]- SGF15. Shaft, arm and rim sizes
> $W_N = W_T/\cos\phi$; $W_G = 0.00118\,T_G\,b\,m^2$; $T_e = \sqrt{M^2+T^2} = \frac{\pi}{16}\tau d^3$; arms: $M = W_S D_G/2n$, $W_S = W_T/C_v$, $Z = \frac{\pi}{32}a_1^2 b_1$; rim $t_R = m\sqrt{T/n}$


## Problems with fresh numbers

### SG1

A single reduction spur drive has gear ratio 8 : 1, involute teeth of standard addendum $m$ and pressure angle 20°. The pinion transmits 300 kW at 1500 r.p.m. and has a pitch diameter of 120 mm. The permissible normal pressure between teeth is 150 N per mm of width.

> [!question]- Part 1. Find the minimum number of pinion teeth to avoid interference.
> **Hint**
>
> $T_P = 2A_W / (G[\sqrt{1+\frac1G(\frac1G+2)\sin^2\phi}-1])$, $A_W = 1$
>
> **Work**
>
> $T_P = 16.22$, so round up
>
> **Answer:** $T_P = 16.22$ teeth

> [!question]- Part 2. Find the pinion width.
> **Hint**
>
> $W_T = T/(D/2)$, $W_N = W_T/\cos\phi$, $b = W_N/q$
>
> **Work**
>
> $T = 1,910$ N·m; $W_T = 31,831$ N; $W_N = 33,874$ N; $b = 225.8$ mm
>
> **Answer:** $b = 225.8$ mm

> [!question]- Part 3. Find the radial load on the bearings.
> **Hint**
>
> $W_R = W_N\sin\phi$
>
> **Work**
>
> $W_R = 11,586$ N
>
> **Answer:** $W_R = 11,586$ N

### SG2

A pinion with 18 standard 20° full depth teeth of module 10 mm turns at 600 r.p.m. and drives a gear at ratio 4 : 1. Face width of both is 100 mm. Allowable static stress is 70 MPa for the pinion and 126 MPa for the gear. Use $C_v = 3/(3+v)$.

> [!question]- Part 1. Find the pitch line velocity and $C_v$.
> **Hint**
>
> $v = \pi D N/60$
>
> **Work**
>
> $D_P = 180$ mm; $v = 5.65$ m/s; $C_v = 0.347$
>
> **Answer:** $v = 5.655$ m/s; $C_v = 0.3466$

> [!question]- Part 2. Find $\sigma_o y$ for the pinion (the smaller product marks the weaker wheel).
> **Hint**
>
> $y = 0.154 - 0.912/T$
>
> **Work**
>
> $y_P = 0.1033$; $\sigma_{oP}y_P = 7.233$; $\sigma_{oG}y_G = 17.808$, so the pinion is weaker
>
> **Answer:** $σ_oP·y_P = 7.233$ MPa

> [!question]- Part 3. Find the power that can be transmitted.
> **Hint**
>
> $W_T = \sigma_o C_v b \pi m y$, $P = W_T v$
>
> **Work**
>
> $W_T = 7,877$ N; $P = 44.54$ kW
>
> **Answer:** $P = 44.54$ kW

### SG3

A spur pair has a 15-tooth pinion and ratio 3 : 1, 20° full depth teeth, module 8 mm and face width 14 m. It transmits 25 kW with the pinion at 300 r.p.m. (steady load, 8 to 10 h per day, so $C_S = 1$). Allowable static stresses are 120 MPa (pinion) and 100 MPa (gear). Use $C_v = 3/(3+v)$.

> [!question]- Part 1. Find the design tangential load.
> **Hint**
>
> $W_T = P/v$
>
> **Work**
>
> $v = 1.885$ m/s; $W_T = 13,263$ N
>
> **Answer:** $W_T = 13,263$ N

> [!question]- Part 2. Find the beam strength of the pinion and the ratio of strength to load.
> **Hint**
>
> $W = \sigma_o C_v b \pi m y_P$
>
> **Work**
>
> $C_v = 0.614$; $y_P = 0.0932$; $W = 19,334$ N; ratio $= 1.46$ (above 1 means the module is large enough)
>
> **Answer:** $W = 19,334$ N; $ratio = 1.458$

> [!question]- Part 3. Find the gear pitch diameter.
> **Hint**
>
> $D_G = m T_G$
>
> **Work**
>
> $D_G = 360$ mm
>
> **Answer:** $D_G = 360.0$ mm

### SG4

A cast iron pair of 20° stub teeth has module 10 mm and face width 10 m. The pinion has pitch diameter 360 mm, runs at 200 r.p.m. and transmits 22.5 kW; ratio 2 : 1. Take deformation factor $C = 100$ N/mm, wear factor $K = 1.4$ N/mm², endurance limit 84 MPa.

> [!question]- Part 1. Find the dynamic load (use $W_T = P/v$).
> **Hint**
>
> $W_D = W_T + 21v(bC+W_T)/(21v+\sqrt{bC+W_T})$
>
> **Work**
>
> $b = 100$ mm; $v = 3.77$ m/s; $W_T = 5,968$ N; $W_D = 12,119$ N
>
> **Answer:** $W_D = 12,119$ N

> [!question]- Part 2. Find the static (endurance) tooth load.
> **Hint**
>
> $y = 0.175 - 0.841/T_P$; $W_S = \sigma_e b\pi m y$
>
> **Work**
>
> $T_P = 36$; $y = 0.1516$; $W_S = 40,017$ N
>
> **Answer:** $W_S = 40,017$ N

> [!question]- Part 3. Find the limiting wear load.
> **Hint**
>
> $W_w = D_P b Q K$, $Q = 2VR/(VR+1)$
>
> **Work**
>
> $Q = 1.333$; $W_w = 67,200$ N
>
> **Answer:** $W_w = 67,200$ N

### SG5

A steel pinion ($E_P$ = 200000 N/mm²) of 18 teeth drives a cast gear ($E_G$ = 100000 N/mm²) at ratio 3 : 1; module 6 mm, width 14 m, 20° teeth, surface endurance limit 630 MPa. The pinion transmits 15 kW at 300 r.p.m.

> [!question]- Part 1. Find the load-stress factor $K$.
> **Hint**
>
> $K = \frac{\sigma_{es}^2 \sin\phi}{1.4}(1/E_P + 1/E_G)$
>
> **Work**
>
> $K = 1.454$ N/mm²
>
> **Answer:** $K = 1.454$ N/mm²

> [!question]- Part 2. Find the limiting wear load.
> **Hint**
>
> $W_w = D_P b Q K$
>
> **Work**
>
> $D_P = 108$; $b = 84$; $Q = 1.50$; $W_w = 19,792$ N
>
> **Answer:** $W_w = 19,792$ N

> [!question]- Part 3. Find the tangential load for comparison.
> **Hint**
>
> $W_T = P/v$
>
> **Work**
>
> $v = 1.696$ m/s; $W_T = 8,842$ N, below $W_w$ so the wear check passes
>
> **Answer:** $W_T = 8,842$ N

### SG6

A motor at 900 r.p.m. drives a compressor at 200 r.p.m. through spur gears on shafts 450 mm apart. The normal torque is 5000 N·m and the starting torque is 1.2 times that. The 20° stub-tooth gear (cast steel, 140 MPa) governs and the face width is 10 m. Use $C_v = 3/(3+v)$.

> [!question]- Part 1. Find the pitch diameters of pinion and gear.
> **Hint**
>
> $D_P + D_G = 2L$, $D_G = (N_1/N_2)D_P$
>
> **Work**
>
> $V.R. = 4.50$; $D_P = 163.6$ mm; $D_G = 736.4$ mm
>
> **Answer:** $D_P = 163.6$ mm; $D_G = 736.4$ mm

> [!question]- Part 2. Find the pitch line velocity and $C_v$.
> **Hint**
>
> $v = \pi D_G N_2/60$
>
> **Work**
>
> $v = 7.71$ m/s; $C_v = 0.280$
>
> **Answer:** $v = 7.711$ m/s; $C_v = 0.2801$

> [!question]- Part 3. Find the maximum tangential force on the gear.
> **Hint**
>
> $W_T = 2T_{max}/D_G$
>
> **Work**
>
> $T_{max} = 6,000,000$ N·mm; $W_T = 16,296$ N
>
> **Answer:** $W_T = 16,296$ N

### SG7

A 1500 r.p.m. motor shaft transmits 15 kW to a shaft at one third of that speed through 14½° involute spur gears; the pinion has 25 teeth, module 6 mm. Starting torque is 1.25 times running torque (design power is 1.25 P). Both wheels are steel, $\sigma_o$ = 200 MPa; shaft stress 40 MPa; overhang 100 mm; $C_v = 3/(3+v)$. Neglect the wheel weight.

> [!question]- Part 1. Find the design tangential load and the least face width.
> **Hint**
>
> $W_T = fP/v$; $y = 0.124 - 0.684/T$; $b = W_T/(\sigma_o C_v \pi m y)$
>
> **Work**
>
> $v = 11.78$; $C_v = 0.203$; $W_T = 1,592$ N; $y = 0.0966$; $b = 21.5$ mm (the book then takes 6 m for space)
>
> **Answer:** $W_T = 1,592$ N; $b = 21.52$ mm

> [!question]- Part 2. Find the pinion shaft diameter (calculated).
> **Hint**
>
> $W_N = W_T/\cos\phi$; $M = W_N x$; $T = W_T D_P/2$; $T_e = \frac{\pi}{16}\tau d^3$
>
> **Work**
>
> $W_N = 1,644$; $M = 164,391$; $T = 119,366$; $T_e = 203,157$ N·mm; $d = 29.6$ mm
>
> **Answer:** $d = 29.57$ mm

> [!question]- Part 3. Find the major axis of a four-arm gear section at the hub (ellipse, $a_1 = 2b_1$, $\sigma_b$ = 42 MPa).
> **Hint**
>
> $W_S = W_T/C_v$; $M = W_S D_G/(2n)$; $Z = 0.05a_1^3$
>
> **Work**
>
> $W_S = 7,842$ N; $M = 441,087$ N·mm; $a_1 = 59.4$ mm
>
> **Answer:** $a_1 = 59.44$ mm

### SG8

A pair of 20° full depth spur gears of module 2.5 mm has a 18-tooth pinion and a speed ratio of 4 : 1. The pinion turns at 600 r.p.m. and transmits 25 kW.

> [!question]- Part 1. Find the gear teeth and the centre distance.
> **Hint**
>
> $T_G = VR\,T_P$; $L = m(T_P+T_G)/2$
>
> **Work**
>
> $T_G = 72$; $L = 112.5$ mm
>
> **Answer:** $T_G = 72.00$; $L = 112.5$ mm

> [!question]- Part 2. Find the pinion outside diameter and the tooth thickness.
> **Hint**
>
> $D_o = m(T+2)$; $t = \pi m/2$
>
> **Work**
>
> $D_o = 50.0$ mm; $t = 3.927$ mm
>
> **Answer:** $D_o = 50.00$ mm; $t = 3.927$ mm

> [!question]- Part 3. Find the pinion base circle radius.
> **Hint**
>
> $r_b = (D/2)\cos\phi$
>
> **Work**
>
> $D_P = 45.0$; $r_b = 21.14$ mm
>
> **Answer:** $r_b = 21.14$ mm

> [!question]- Part 4. Find the tangential load on the pinion.
> **Hint**
>
> $W_T = P/v$
>
> **Work**
>
> $v = 1.414$ m/s; $W_T = 17,684$ N
>
> **Answer:** $W_T = 17,684$ N


## Terms

> [!question]- SGT1. Pitch circle
> Imaginary circle that by pure rolling would give the same motion as the gear.

> [!question]- SGT2. Pressure angle
> Angle between the common normal at the contact point and the common tangent at the pitch point; 14½° or 20°.

> [!question]- SGT3. Addendum and dedendum
> Radial distances from the pitch circle to the tooth top and to the tooth root.

> [!question]- SGT4. Clearance
> Radial gap between the top of one tooth and the root of the meshing tooth; $0.25m$ for full depth.

> [!question]- SGT5. Backlash
> Tooth space minus tooth thickness, measured on the pitch circle.

> [!question]- SGT6. Circular pitch
> Distance along the pitch circle from one tooth to the same point on the next, $p_c = \pi m$.

> [!question]- SGT7. Interference
> The tip of a tooth undercuts the root of the mating tooth because contact falls inside the base circle.

> [!question]- SGT8. Contact ratio
> Arc of contact divided by circular pitch; the average number of tooth pairs in contact, always above 1.

> [!question]- SGT9. Rack
> A gear of infinite pitch radius; its teeth are straight-sided.

> [!question]- SGT10. Law of gearing
> The common normal at the contact point must always pass through the fixed pitch point.

> [!question]- SGT11. Pitting
> Surface fatigue of the tooth from repeated Hertz contact stress.

> [!question]- SGT12. Stalling load
> Design tangential load divided by velocity factor; the zero-speed load used to size the arms.


## Theory check

> [!question]- SGQ1. Why do involute gears tolerate a change of centre distance?
> The velocity ratio depends only on the base circle radii, so it is unchanged; only the pressure angle rises.

> [!question]- SGQ2. Does the pressure angle change during mesh in involute and in cycloidal teeth?
> Constant for involute; for cycloidal it is maximum at the start, zero at the pitch point and maximum again at the end.

> [!question]- SGQ3. Why does a 20° tooth beat a 14½° tooth?
> The tooth is wider at the base, so stronger, and it needs fewer pinion teeth (18 against 32) to avoid interference.

> [!question]- SGQ4. Which wheel does the Lewis equation get applied to?
> The weaker one, the one with the smaller $\sigma y$ product (the pinion when the materials are the same).

> [!question]- SGQ5. Does the form factor y depend on module?
> No. It depends only on the number of teeth and the tooth system.

> [!question]- SGQ6. What does the velocity factor allow for?
> Dynamic effects at higher pitch line velocity, by cutting the allowable static stress.

> [!question]- SGQ7. Which load must exceed the dynamic load?
> The static (endurance) tooth load and the wear load.

> [!question]- SGQ8. Why must a pair of gears have the same module?
> So that their circular pitches match and the teeth mesh.

> [!question]- SGQ9. Where is the critical section of the Lewis beam?
> At the base where the inscribed parabola touches the tooth profile, section BC.

> [!question]- SGQ10. Which tooth system is preferred for cast teeth, and why?
> Cycloidal, because its wider flanks give more strength for the same pitch.

> [!question]- SGQ11. What is the face width range for cut teeth?
> 3 to 4 circular pitches, which is 9.5 m to 12.5 m.
