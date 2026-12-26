---
type: drill-set
generated: drill_to_md
drill: md2-flywheels
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 22 Flywheel & Board Conventions"
companion: "[[Flywheels]]"
tags:
  - drill
---
# Flywheels - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Flywheels]].

## Formulas from memory

> [!question]- FWF1. Coefficient of fluctuation of speed
> $C_S = (N_1 - N_2)/N = 2(N_1 - N_2)/(N_1 + N_2)$; steadiness $= 1/C_S$

> [!question]- FWF2. Maximum fluctuation of energy in terms of speed
> $\Delta E = I\omega^2 C_S = m v^2 C_S = 2E\,C_S$

> [!question]- FWF3. Work done per cycle
> $T_{mean}\theta = 60P/n$; $\theta = 2\pi$ (steam, two stroke), $4\pi$ (four stroke); $n = N/2$ for four stroke

> [!question]- FWF4. Coefficient of fluctuation of energy
> $C_E = \Delta E / W_{cycle}$

> [!question]- FWF5. Rim mass from the energy fluctuation
> $m = \Delta E/(v^2C_S)$; $m = \pi D\,b\,t\,\rho$

> [!question]- FWF6. Hoop stress in the rim
> $\sigma_t = \rho v^2$, $v = \pi DN/60$

> [!question]- FWF7. Total rim stress with arm restraint
> $\sigma = \rho v^2\left(0.75 + \frac{4.935R}{n^2t}\right)$

> [!question]- FWF8. Bending moment on one arm
> $M = \frac{T}{Rn}(R - r)$, cantilever fixed at the hub

> [!question]- FWF9. Elliptical arm section modulus
> $Z = \frac{\pi}{32}b_1a_1^2$, with $a_1 = 2b_1$, so $Z = 0.05a_1^3$

> [!question]- FWF10. Energy to punch one hole
> $\frac{1}{2}(\pi d\,t\,\tau_u)\,t$

> [!question]- FWF11. Triangular power stroke, part above the mean line
> $\Delta E = W_E\,(BG/BF)^2$, $T_{max} = 2W_E/\pi$

> [!question]- FWF12. Hub and key of a flywheel
> hub $d = 2d_1$, length $= b$; key $T_{max} = L\,w\,\tau\,d_1/2$; $T_{max} = 2T_{mean}$ if not given

> [!question]- FWF13. Rim weight in US customary units
> $W = \dfrac{g\,\Delta E}{v^2 C_S}$ with $g = 32.2$ ft/s², $\Delta E$ in ft·lb, $v$ in ft/s

> [!question]- FWF14. Conventional board rim speed limits (cast iron vs cast steel)
> Cast iron: 6000 ft/min (30.5 m/s); cast steel: 10,000 ft/min (Llovido) or 12,000 ft/min (other reviewers)

> [!question]- FWF15. Punching a non-circular hole and factor-of-safety rule on $\tau_u$
> Replace $\pi d$ by hole perimeter $P$ ($d_{eq} = P/\pi$); apply NO factor of safety to $\tau_u$ because the punch must shear the plate


## Problems with fresh numbers

### FW1

A petrol engine's turning moment diagram has 1 mm = 5 N·m and 1 mm = 1°. The largest swing between running-energy extremes is 900 mm². The rim is 400 mm in mean diameter, the engine runs at 1200 r.p.m., $C_S$ = 0.005, $\rho$ = 7250 kg/m³, and the rim width is twice the thickness.

> [!question]- Part 1. Find $\Delta E$.
> **Hint**
>
> 1 mm² = 5 × π/180 N·m
>
> **Work**
>
> $\Delta E = 900 \times 0.0873 = 78.5$ N·m
>
> **Answer:** $\Delta E = 78.54$ N·m

> [!question]- Part 2. Find the rim mass.
> **Hint**
>
> $m = \Delta E/(R^2\omega^2C_S)$
>
> **Work**
>
> $\omega = 125.7$; $m = 24.9$ kg
>
> **Answer:** $m = 24.87$ kg

> [!question]- Part 3. Find the rim thickness.
> **Hint**
>
> $m = 2t^2(2\pi R)\rho$
>
> **Work**
>
> $t = 36.9$ mm
>
> **Answer:** $t = 36.94$ mm

### FW2

A single cylinder double acting steam engine develops 150 kW at a mean 80 r.p.m. $C_E$ = 0.12; the speed fluctuates $\pm$2.5% of the mean. The rim mean diameter is 2 m, the hub and spokes provide 5% of the inertia, and $\rho$ = 7260 kg/m³.

> [!question]- Part 1. Find the work done per cycle.
> **Hint**
>
> steam engine: $W = 60P/N$
>
> **Work**
>
> $W = 112,500$ N·m
>
> **Answer:** $W = 112,500$ N·m

> [!question]- Part 2. Find the rim mass.
> **Hint**
>
> $\Delta E = C_EW$; rim share $(1 - \text{share})\Delta E$; $C_S = 2 \times$ the percentage
>
> **Work**
>
> $\Delta E_{rim} = 12,825$; $C_S = 0.050$; $m = 3,655$ kg
>
> **Answer:** $m = 3,655$ kg

> [!question]- Part 3. Find the rim cross-sectional area.
> **Hint**
>
> $A = m/(\pi D\rho)$
>
> **Work**
>
> $A = 0.0801$ m²
>
> **Answer:** $A = 0.08012$ m²

### FW3

A single cylinder, single acting, four stroke oil engine develops 15 kW at 360 r.p.m. The work done by the gases in the expansion stroke is 2.3 times the work done on the gases in compression; suction and exhaust work is negligible. Speed is kept within $\pm$1.5%.

> [!question]- Part 1. Find the work done in the expansion stroke.
> **Hint**
>
> $W_{cycle} = T_{mean}\cdot4\pi = W_E(1 - 1/k)$
>
> **Work**
>
> $T_{mean} = 397.9$; $W_{cycle} = 5,000$; $W_E = 8,846$ N·m
>
> **Answer:** $W_E = 8,846$ N·m

> [!question]- Part 2. Find $\Delta E$.
> **Hint**
>
> $T_{max} = 2W_E/\pi$; $\Delta E = W_E(BG/BF)^2$
>
> **Work**
>
> $T_{max} = 5,632$; $BG = 5,234$; $\Delta E = 7,640$ N·m
>
> **Answer:** $\Delta E = 7,640$ N·m

> [!question]- Part 3. Find the moment of inertia of the flywheel.
> **Hint**
>
> $\Delta E = I\omega^2C_S$
>
> **Work**
>
> $I = 179.2$ kg·m²
>
> **Answer:** $I = 179.2$ kg·m²

### FW4

A multi-cylinder engine runs at 720 r.p.m. The crank effort diagram has 1 mm = 250 N·m and 1 mm = 3°; the largest running-energy swing is 210 mm². Speed within $\pm$1.5%. Cast iron: $\rho$ = 7250 kg/m³, $\sigma_t$ = 6 MPa; rim breadth twice thickness; the rim provides 90% of the flywheel effect.

> [!question]- Part 1. Find the moment of inertia of the flywheel.
> **Hint**
>
> 1 mm² = 250 × π/60 N·m; $\Delta E = I\omega^2C_S$
>
> **Work**
>
> $\Delta E = 2,749$; $I = 16.1$ kg·m²
>
> **Answer:** $I = 16.12$ kg·m²

> [!question]- Part 2. Find the mean rim diameter.
> **Hint**
>
> $v = \sqrt{\sigma_t/\rho}$; $D = 60v/(\pi N)$
>
> **Work**
>
> $v = 28.77$ m/s; $D = 0.763$ m
>
> **Answer:** $D = 0.7631$ m

> [!question]- Part 3. Find the rim mass.
> **Hint**
>
> $E = \Delta E/(2C_S)$; $E_{rim} = \frac{1}{2}mv^2$
>
> **Work**
>
> $E_{rim} = 41,233$; $m = 99.6$ kg
>
> **Answer:** $m = 99.65$ kg

> [!question]- Part 4. Find the rim thickness.
> **Hint**
>
> $m = 2t^2\pi D\rho$
>
> **Work**
>
> $t = 53.5$ mm
>
> **Answer:** $t = 53.54$ mm

### FW5

A shaft at 300 r.p.m. drives a machine whose torque rises uniformly from 600 to 2800 N·m in half a revolution, stays at 2800 N·m for one revolution, falls uniformly back to 600 N·m in half a revolution and stays at 600 N·m for one revolution; the cycle repeats. Speed fluctuation $\pm$2% of the mean; rim width four times thickness; $\sigma_t$ = 6 MPa; $\rho$ = 7200 kg/m³.

> [!question]- Part 1. Find the power required.
> **Hint**
>
> mean torque = (area of cycle)/6π
>
> **Work**
>
> $T_{mean} = 1,700$ N·m; $P = 53.41$ kW
>
> **Answer:** $P = 53.41$ kW

> [!question]- Part 2. Find the rim diameter.
> **Hint**
>
> $v = \sqrt{\sigma_t/\rho}$
>
> **Work**
>
> $v = 28.87$; $D = 1.84$ m
>
> **Answer:** $D = 1.838$ m

> [!question]- Part 3. Find $\Delta E$ and the rim mass.
> **Hint**
>
> $\Delta E$ = area above $T_{mean}$
>
> **Work**
>
> $\Delta E = 8,639$ N·m; $m = 259$ kg
>
> **Answer:** $m = 259.2$ kg

> [!question]- Part 4. Find the rim thickness.
> **Hint**
>
> $m = 4t^2\pi D\rho$
>
> **Work**
>
> $t = 39.5$ mm
>
> **Answer:** $t = 39.48$ mm

### FW6

A punching machine makes 20 working strokes per minute, punching 22 mm holes in 15 mm plate with $\tau_u$ = 280 MPa. Punching takes 1/8 of a revolution of the crank shaft. Mechanical efficiency 0.9. The flywheel turns 9 times faster than the crank shaft, $C_S$ = 0.12, $D$ = 1.4 m, $\rho$ = 7250 kg/m³; hub and spokes give 5% of the inertia; rim width twice thickness.

> [!question]- Part 1. Find the energy to punch one hole.
> **Hint**
>
> $\frac{1}{2}F_s\,t_p$
>
> **Work**
>
> $F_s = 290,283$ N; $E = 2,177.1$ N·m
>
> **Answer:** $E = 2,177.1$ N·m

> [!question]- Part 2. Find the motor power.
> **Hint**
>
> $E \times n/(60\eta)$
>
> **Work**
>
> $P = 0.806$ kW
>
> **Answer:** $P = 0.8063$ kW

> [!question]- Part 3. Find the rim mass.
> **Hint**
>
> $\Delta E = (1 - 1/\text{fr})E$; rim takes 95%; $N = \text{ratio} \times n$
>
> **Work**
>
> $\Delta E_{rim} = 1,810$; $N = 180$; $m = 86.6$ kg
>
> **Answer:** $m = 86.62$ kg

> [!question]- Part 4. Find the rim thickness.
> **Hint**
>
> $m = 2t^2\pi D\rho$
>
> **Work**
>
> $t = 36.9$ mm; $\sigma_t = 1.26$ MPa
>
> **Answer:** $t = 36.85$ mm

### FW7

A four stroke engine develops 200 kW at 250 r.p.m. The work in the power stroke is one third more than the average work per cycle. The rim hoop stress is 5.5 MPa, total speed fluctuation 0.04 of the mean, $\rho$ = 7220 kg/m³, rim width twice thickness. The maximum shaft torque is twice the mean; use a shaft of 125 mm for the arm lever, six elliptical arms with $b_1 = 0.5a_1$ and $\sigma_b$ = 15 MPa.

> [!question]- Part 1. Find the maximum fluctuation of energy.
> **Hint**
>
> triangular power stroke
>
> **Work**
>
> $W = 96,000$; $W_E = 128,000$; $T_{max} = 81,487$; $\Delta E = 105,125$ N·m
>
> **Answer:** $\Delta E = 105,125$ N·m

> [!question]- Part 2. Find the rim diameter and mass.
> **Hint**
>
> $v = \sqrt{\sigma_t/\rho}$; $m = \Delta E/(R^2\omega^2C_S)$
>
> **Work**
>
> $v = 27.60$; $D = 2.109$ m; $m = 3,450$ kg
>
> **Answer:** $D = 2.109$ m; $m = 3,450$ kg

> [!question]- Part 3. Find the rim thickness.
> **Hint**
>
> $m = 2t^2\pi D\rho$
>
> **Work**
>
> $t = 0.190$ m
>
> **Answer:** $t = 0.1899$ m

> [!question]- Part 4. Find the arm major axis.
> **Hint**
>
> $M = T_{max}(R - r)/(Rn)$, $r = 0.125$ m; $Z = 0.05a_1^3$
>
> **Work**
>
> $M = 2,245$ N·m; $a_1 = 144.1$ mm
>
> **Answer:** $a_1 = 144.1$ mm

### FW8

A punching press pierces 40 holes per minute using 12000 N·m per hole. Each piercing takes 0.5 of the time of one revolution. The drive is a belt pulley 1 m in diameter at 210 r.p.m. through a gear unit; overall efficiency 0.8. The flywheel has coefficient of steadiness 5 and mean diameter 1.2 m.

> [!question]- Part 1. Find the motor power.
> **Hint**
>
> $P = E\cdot n_h/(60\eta)$
>
> **Work**
>
> $P = 10,000$ W
>
> **Answer:** $P = 10,000$ W

> [!question]- Part 2. Find the energy the flywheel supplies per hole, $\Delta E$.
> **Hint**
>
> $E_T = E/\eta$; belt supplies pull × belt travel during the cut
>
> **Work**
>
> $E_T = 15,000$; pull $= 909.5$ N; $E_B = 7,500$; $\Delta E = 7,500$ N·m
>
> **Answer:** $\Delta E = 7,500$ N·m

> [!question]- Part 3. Find the rim mass.
> **Hint**
>
> $C_S = 1/\text{steadiness}$; $R = 0.6$ m; $\omega$ from the pulley speed
>
> **Work**
>
> $C_S = 0.200$; $m = 215.4$ kg
>
> **Answer:** $m = 215.4$ kg

### FW9

A split flywheel has outside diameter 1.8 m, inside diameter 1.35 m and width 0.3 m, running at 200 r.p.m., $\rho$ = 7200 kg/m³. It has four bolts through the hub and near the rim ($\sigma$ = 35 MPa) and four shrink links on the rim ($\sigma$ = 40 MPa, width 1.25 times depth). The bolts are as strong as the rim.

> [!question]- Part 1. Find the centrifugal stress and the force on the rim.
> **Hint**
>
> $\sigma_t = \rho v^2$; force $= \sigma_tA$
>
> **Work**
>
> $v = 16.49$; $\sigma_t = 1.96$ MPa; $F = 132,207$ N
>
> **Answer:** $\sigma_t = 1.959$ MPa; $F = 132,207$ N

> [!question]- Part 2. Find the core diameter of each bolt.
> **Hint**
>
> $F = 4\cdot\frac{\pi}{4}d_c^2\sigma$
>
> **Work**
>
> $d_c = 34.7$ mm
>
> **Answer:** $d_c = 34.68$ mm

> [!question]- Part 3. Find the depth of each shrink link.
> **Hint**
>
> $2F = 4\sigma_l(1.25h^2)$
>
> **Work**
>
> $h = 36.4$ mm; $w = 45.5$ mm
>
> **Answer:** $h = 36.36$ mm

### FW10

A cast-iron flywheel on a punching press runs at 240 rpm with mean rim speed limited to 5700 ft/min. The press punches a 0.75 in. square hole in 0.375 in. thick steel plate ($\tau_u$ = 55000 psi). The flywheel supplies 85% of the punching energy with $C_S$ = 0.08, and the hub and arms add 10% to the rim weight.

> [!question]- Part 1. Find the punching energy per hole (ft·lb).
> **Hint**
>
> $F_s = 4s\,t_p\,\tau_u$; $E_{hole} = \frac{1}{2}F_s(t_p/12)$
>
> **Work**
>
> $F_s = 61,875$ lbf; $E_{hole} = 966.8$ ft·lb
>
> **Answer:** $E_{hole} = 966.8$ ft·lb

> [!question]- Part 2. Find the mean rim diameter (ft).
> **Hint**
>
> $D = v_{fpm}/(\pi N)$
>
> **Work**
>
> $D = 5700/(\pi \times 240) = 7.56$ ft
>
> **Answer:** $D = 7.560$ ft

> [!question]- Part 3. Find the total flywheel weight (lb).
> **Hint**
>
> $W_{rim} = g\Delta E/(C_S v^2)$ with $v = v_{fpm}/60$; $W_{total} = 1.10 W_{rim}$
>
> **Work**
>
> $\Delta E = 821.8$ ft·lb; $v = 95.0$ ft/s; $W_{rim} = 36.6$ lb; $W_{total} = 40.3$ lb
>
> **Answer:** $W_{total} = 40.31$ lb


## Terms

> [!question]- FWT1. Flywheel
> A rotating wheel on the shaft that stores kinetic energy when the supply exceeds the load and returns it when the load exceeds the supply.

> [!question]- FWT2. Maximum fluctuation of speed
> Difference between the maximum and minimum speeds during a cycle.

> [!question]- FWT3. Coefficient of fluctuation of speed
> Maximum fluctuation of speed divided by the mean speed.

> [!question]- FWT4. Coefficient of steadiness
> Reciprocal of the coefficient of fluctuation of speed, $m = 1/C_S$.

> [!question]- FWT5. Turning moment diagram
> Plot of crank-shaft torque against crank angle; its area is the work per cycle.

> [!question]- FWT6. Mean resisting torque
> Constant load torque line having the same area as the turning moment diagram over one cycle.

> [!question]- FWT7. Fluctuation of energy
> Energy gained or lost by the flywheel as the torque goes above or below the mean resisting torque.

> [!question]- FWT8. Coefficient of fluctuation of energy
> Maximum fluctuation of energy divided by the work done per cycle.

> [!question]- FWT9. Hoop stress
> Tensile stress in the rim from centrifugal force, $\rho v^2$.

> [!question]- FWT10. Shrinkage stress
> Stress from unequal cooling of the casting; covered by the factor of safety.

> [!question]- FWT11. Split flywheel
> Flywheel cast in two halves, used above about 2.5 m diameter, joined by hub bolts and cotters or shrink links.

> [!question]- FWT12. Shrink link
> Link fitted hot into slots across a rim joint; depth or width is 1.25 to 1.35 times its thickness.


## Theory check

> [!question]- FWQ1. Flywheel or governor: which controls the mean speed under changing load?
> The governor; the flywheel only smooths the speed variation inside each cycle.

> [!question]- FWQ2. Where is the flywheel speed greatest?
> At the end of a surplus area above the mean torque line, where the running energy is greatest.

> [!question]- FWQ3. Why does a multi-cylinder engine need a lighter flywheel?
> The resultant torque curve is flatter, so $\Delta E$ is smaller.

> [!question]- FWQ4. Four stroke engine, angle turned per cycle?
> $4\pi$ rad, with $N/2$ working strokes per minute.

> [!question]- FWQ5. What does $\pm 2\%$ speed variation mean for $C_S$?
> $C_S = 0.04$, since the total fluctuation is 4% of the mean.

> [!question]- FWQ6. Usual rim proportion and densities?
> $b/t = 2$; cast iron about 7260 kg/m³, cast steel 7800 kg/m³.

> [!question]- FWQ7. Shape of the arm section and the usual number of arms?
> Elliptical with $a_1 = 2b_1$; six arms.

> [!question]- FWQ8. Minimum factor of safety for arms, and for punching machines?
> 8; up to 15 for punching machines or severe shock.

> [!question]- FWQ9. Hub diameter and length?
> Twice the shaft diameter; length equal to the rim width.

> [!question]- FWQ10. Flywheel diameter limits for web, arm and split construction?
> Web up to about 600 mm; arms up to about 2.5 m; split above 2.5 m.

> [!question]- FWQ11. Why is a split flywheel split at the arms?
> The joint is stronger, 0.50 against 0.25 of the solid rim strength for a bolted flange between arms.

> [!question]- FWQ12. Why does a geared punching press mount its flywheel on the high-speed pinion shaft instead of the slow crankshaft?
> Because stored kinetic energy scales with $\omega^2$ ($\Delta E = mR^2\omega^2 C_S$); running the flywheel $k$ times faster cuts the required rim mass by $k^2$.
