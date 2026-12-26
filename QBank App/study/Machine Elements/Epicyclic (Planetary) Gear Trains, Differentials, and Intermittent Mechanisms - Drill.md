---
type: drill-set
generated: drill_to_md
drill: melem-epicyclic-planetary-gear-trains
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Elements
semester: 3rd Year - 2nd Semester
topic: "Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms"
companion: "[[Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms - Reviewer]]"
tags:
  - drill
---
# Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms - Reviewer]].

## Formulas from memory

> [!question]- EPGF1. Three geometric constraints of a simple planetary gear set with $k$ equally spaced planets and standard full-depth teeth
> Coaxial: $$N_R = N_S + 2N_P$$ Assembly: $$\frac{N_S + N_R}{k} \in \mathbb{Z}$$ Adjacency: $$(N_S + N_P)\sin\!\left(\frac{\pi}{k}\right) > N_P + 2$$

> [!question]- EPGF2. Willis equation (arm-locked train value $e$) for any epicyclic gear train from first coaxial gear $F$ to last coaxial gear $L$
> $$e = \frac{n_L - n_A}{n_F - n_A} = (-1)^q \frac{\prod N_{\text{drivers}} }{\prod N_{\text{driven}} }$$ where $q$ is the number of external gear meshes along the path from $F$ to $L$ (internal meshes add $0$ to $q$).

> [!question]- EPGF3. Fundamental speed law of a simple planetary gear set and the planet speed relation relative to the carrier
> $$N_S n_S + N_R n_R = (N_S + N_R)n_A \qquad \text{and} \qquad \frac{n_P - n_A}{n_S - n_A} = -\frac{N_S}{N_P}$$ with relative meshing pitch-line velocity $v_{\text{rel}} = r_S|\omega_S - \omega_A|$.

> [!question]- EPGF4. Output-to-input speed ratio $n_{\text{out}}/n_{\text{in}}$ for Mode 1 (ring fixed, sun input) and Mode 5 (carrier fixed, sun input) of a simple planetary set
> Mode 1 ($R$ fixed, $S \to A$): $$\frac{n_A}{n_S} = \frac{N_S}{N_S + N_R}$$ Mode 5 ($A$ fixed, $S \to R$): $$\frac{n_R}{n_S} = -\frac{N_S}{N_R}$$

> [!question]- EPGF5. Compound Fergusson epicyclic train arm-locked train value $e$ and output speed $n_D$ (fixed gear $A$, compound planets $B/C$, output gear $D$, arm speed $n_a$)
> $$e = +\frac{N_A N_C}{N_B N_D}, \qquad n_D = n_a(1 - e)$$ with coaxial center-distance check $N_A + N_B = N_D + N_C$ for equal module.

> [!question]- EPGF6. Global torque equilibrium, frictionless torque proportions $T_S : T_R : T_A$, and Mode 1 ring holding torque with efficiency $\eta$
> $$T_S + T_A + T_R = 0, \qquad T_S : T_R : T_A = N_S : N_R : -(N_S + N_R)$$ With efficiency $\eta < 1$: $$T_{A,\text{load}} = \eta T_S \frac{\omega_S}{\omega_A}, \qquad T_{R,\text{hold}} = T_{A,\text{load}} - T_S$$

> [!question]- EPGF7. Average and design tangential tooth load per planet on a $k$-planet sun gear (with mesh load-sharing factor $K_\gamma$)
> $$W_{t,\text{avg}} = \frac{T_S}{k r_S}, \qquad W_{t,\text{design}} = K_\gamma \frac{T_S}{k r_S}$$ where $r_S = m N_S/2$ (in m for $T_S$ in $\text{N}\cdot\text{m}$ and $W_t$ in N), and $K_\gamma \approx 1.10$ to $1.25$ (AGMA 6123).

> [!question]- EPGF8. Overall mechanical efficiency $\eta$ of a Mode 1 simple planetary reducer and of a compound Fergusson train ($e_0 > 1$) in terms of arm-locked efficiency $\eta_0$
> Simple Mode 1: $$\eta = 1 - (1 - \eta_0)\frac{N_R}{N_S + N_R} = \frac{N_S + N_R \eta_0}{N_S + N_R}$$ Fergusson ($e_0 > 1$): $$\eta = \frac{\eta_0(e_0 - 1)}{e_0 - \eta_0}$$ with circulating-power ratio $|P_{\text{roll},D}|/P_{\text{out}} = e_0/(e_0 - 1) = |VR| + 1$.

> [!question]- EPGF9. Open bevel differential speed law, cornering wheel speeds (turn radius $R$, track width $T$), and ideal torque split
> $$n_c = \frac{n_L + n_R}{2}, \qquad n_{\text{outer/inner}} = n_c\!\left(1 \pm \frac{T}{2R}\right), \qquad T_L = T_R = \frac{T_c}{2}$$

> [!question]- EPGF10. Split-$\mu$ total tractive axle torque for an open differential vs. a Torsen LSD (with $\text{TBR}$), and planetary AWD center differential torque split
> Split-$\mu$: $$T_{\text{tot,open}} = 2 T_{\min}, \qquad T_{\text{tot,LSD}} = (1 + \text{TBR}) T_{\min}$$ Planetary AWD center diff ($A$ input, $S$ front, $R$ rear): $$\frac{T_{\text{front}} }{T_c} = \frac{N_S}{N_S + N_R}, \qquad \frac{T_{\text{rear}} }{T_c} = \frac{N_R}{N_S + N_R}$$

> [!question]- EPGF11. External and internal Geneva drive geometry ($\lambda, a, b$), motion/dwell fractions, peak angular velocity $\omega_{2,\max}$, and entry acceleration $\alpha_{\text{entry}}$ ($n \ge 3$ slots)
> $$\lambda = \sin\!\left(\frac{\pi}{n}\right), \quad a = C\lambda, \quad b = C\cos\!\left(\frac{\pi}{n}\right), \quad \alpha_{\text{entry}} = \omega_1^2\tan\!\left(\frac{\pi}{n}\right)$$ External: motion $= \frac{1}{2} - \frac{1}{n}$, dwell $= \frac{1}{2} + \frac{1}{n}$, $\omega_{2,\max} = \omega_1\frac{\lambda}{1 - \lambda}$. Internal: motion $= \frac{1}{2} + \frac{1}{n}$, dwell $= \frac{1}{2} - \frac{1}{n}$, $\omega_{2,\max} = \omega_1\frac{\lambda}{1 + \lambda}$.

> [!question]- EPGF12. Ratchet-and-pawl friction angle $\rho$ and holding torque $T_{\text{hold}}$, plus cam indexer peak angular acceleration $\alpha_{\max}$ (cycloidal and modified-trapezoidal)
> Ratchet: $$\rho = \arctan\mu, \qquad T_{\text{hold}} = (F_p \cos\theta_{\text{in}}) R_r$$ Cam indexer: $$\alpha_{\max} = C_a \frac{\Delta\theta}{t_{\text{idx}}^2}$$ with $\Delta\theta$ in rad, $C_a = 2\pi$ (cycloidal) and $C_a = 4.8881$ (modified-trapezoidal), and $T_{\max} = I\alpha_{\max}$.


## Problems with fresh numbers

### EPGP1

A simple planetary gear set has $N_S = 18$, $N_P = 22$, $N_R = 62$, and module $m = 2.0$ mm. It runs in Mode 1 (ring $R$ fixed, sun $S$ input at $+900$ rpm, carrier $A$ output).

> [!question]- Part 1. Find the carrier output speed $n_A$ and the absolute planet speed $n_P$ (include sign) in rpm.
> **Hint**
>
> Use $N_S n_S + N_R n_R = (N_S + N_R)n_A$ with $n_R = 0$, then $(n_P - n_A)/(n_S - n_A) = -N_S/N_P$.
>
> **Work**
>
> $n_A = \frac{ 18 }{ 18 + 62 }(900) = 202.5\text{ rpm}$; $n_P = 202.5 - \frac{ 18 }{ 22 }(900 - 202.5) = -368.2\text{ rpm}$.
>
> **Answer:** $n_A = 202.5$ rpm; $n_P = -368.2$ rpm

> [!question]- Part 2. Find the true relative meshing pitch-line velocity $v_{\text{rel}}$ at the sun mesh in m/s.
> **Hint**
>
> $r_S = m N_S / 2$ (in m) and $v_{\text{rel}} = r_S \cdot 2\pi |n_S - n_A| / 60$.
>
> **Work**
>
> $r_S = 2.0(18)/2000 = 0.0180\text{ m}$; $v_{\text{rel}} = 0.0180 \cdot \frac{2\pi|900 - 202.5|}{60} = 1.315\text{ m/s}$.
>
> **Answer:** $v_rel = 1.315$ m/s

### EPGP2

In a compound Fergusson epicyclic train (all gears equal module), gear $A$ ($N_A = 80$) is fixed to the frame. Compound planets $B$ ($N_B = 22$) and $C$ ($N_C = 23$) are keyed together on the carrier pin and mesh externally with $A$ and output gear $D$ ($N_D = 79$), respectively. The carrier arm $a$ rotates at $n_a = +900$ rpm.

> [!question]- Part 1. Find the arm-locked train value $e$ and the output gear speed $n_D$ (include sign) in rpm.
> **Hint**
>
> Two external meshes give $e = +(N_A N_C)/(N_B N_D)$, and $n_D = n_a(1 - e)$.
>
> **Work**
>
> $e = +\frac{(80)(23)}{(22)(79)} = 1.0587$; $n_D = 900(1 - 1.0587) = -52.82\text{ rpm}$.
>
> **Answer:** $e = 1.0587$; $n_D = -52.82$ rpm

> [!question]- Part 2. Find the absolute speed of the compound planet $n_B = n_C$ in rpm.
> **Hint**
>
> From $(n_B - n_a)/(0 - n_a) = -N_A/N_B$, we get $n_B = n_a(1 + N_A/N_B)$.
>
> **Work**
>
> $n_B = 900\left(1 + \frac{ 80 }{ 22 }\right) = 4,172.7\text{ rpm}$.
>
> **Answer:** $n_B = 4,172.7$ rpm

### EPGP3

A two-stage coaxial planetary winch reducer has both rings fixed ($n_{R1} = n_{R2} = 0$). Stage 1 has $N_{S1} = 18$, $N_{P1} = 22$, $N_{R1} = 62$ with sun input $n_{S1} = 2250$ rpm. Carrier $A_1$ is splined directly to sun $S_2$ of Stage 2 ($N_{S2} = 20$, $N_{P2} = 18$, $N_{R2} = 56$).

> [!question]- Part 1. Find the intermediate carrier speed $n_{A1}$ and final output speed $n_{A2}$ in rpm.
> **Hint**
>
> Apply Mode 1 sequentially: $n_{A1} = \frac{N_{S1}}{N_{S1}+N_{R1}} n_{S1}$ and $n_{A2} = \frac{N_{S2}}{N_{S2}+N_{R2}} n_{A1}$.
>
> **Work**
>
> $n_{A1} = \frac{ 18 }{ 18+62 }(2250) = 506.2\text{ rpm}$; $n_{A2} = \frac{ 20 }{ 20+56 }(506.2) = 133.22\text{ rpm}$.
>
> **Answer:** $n_A1 = 506.2$ rpm; $n_A2 = 133.22$ rpm

> [!question]- Part 2. Find the overall velocity ratio $VR = n_{S1}/n_{A2}$.
> **Hint**
>
> Multiply the two stage velocity ratios or divide $n_{S1}$ by $n_{A2}$.
>
> **Work**
>
> $VR = \frac{ 2250 }{ 133.22 } = 16.89$.
>
> **Answer:** $VR = 16.89$

### EPGP4

A 4-planet simple planetary reducer ($N_S = 20$, $N_P = 16$, $N_R = 52$, module $m = 3.0$ mm) operates in Mode 1 (ring fixed, sun input, carrier output) with input power $P_{\text{in}} = 15.0$ kW at $n_S = 1800$ rpm, overall efficiency $\eta = 98\%$, and mesh load-sharing factor $K_\gamma = 1.20$.

> [!question]- Part 1. Find the input sun torque $T_S$, actual output load torque $T_{A,\text{load}}$, and ring holding torque $T_{R,\text{hold}}$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $T_S = P_{\text{in}}/\omega_S$, $T_{A,\text{load}} = \eta (\frac{N_S+N_R}{N_S}) T_S$, and $T_{R,\text{hold}} = T_{A,\text{load}} - T_S$.
>
> **Work**
>
> $\omega_S = \frac{2\pi(1800)}{60} = 188.50\text{ rad/s}$; $T_S = \frac{ 15.0\times 10^3}{ 188.50 } = 79.58\text{ N}\cdot\text{m}$; $VR = \frac{ 20+52 }{ 20 } = 3.600$; $T_{A,\text{load}} = (98/100)(3.600)(79.58) = 280.75\text{ N}\cdot\text{m}$; $T_{R,\text{hold}} = 280.75 - 79.58 = 201.17\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_S = 79.58$ N·m; $T_A,load = 280.75$ N·m; $T_R,hold = 201.17$ N·m

> [!question]- Part 2. Find the design tangential tooth load per planet $W_{t,\text{design}}$ in N.
> **Hint**
>
> $W_{t,\text{design}} = K_\gamma T_S / (k r_S)$ with $r_S = m N_S / 2$ in meters.
>
> **Work**
>
> $r_S = 3.0(20)/2000 = 0.0300\text{ m}$; $W_{t,\text{design}} = 1.20 \cdot \frac{ 79.58 }{ 4(0.0300)} = 795.8\text{ N}$.
>
> **Answer:** $W_t,design = 795.8$ N

### EPGP5

Each gear mesh in two different two-mesh epicyclic reducers has a single-pair efficiency of $\eta_{\text{pair}} = 99.0\%$ ($\eta_0 = \eta_{\text{pair}}^2$). Compare a Mode 1 simple planetary reducer ($N_S = 28$, $N_R = 90$) against a compound Fergusson reducer having reduction ratio $|VR| = 99$ ($e_0 = (|VR|+1)/|VR| > 1$).

> [!question]- Part 1. Find the overall efficiency $\eta_{\text{simple}}$ of the simple planetary reducer in percent.
> **Hint**
>
> $\eta_{\text{simple}} = 1 - (1 - \eta_0)\frac{N_R}{N_S + N_R}$.
>
> **Work**
>
> $\eta_0 = (99.0/100)^2 = 0.980100$; $\eta_{\text{simple}} = [1 - (1 - 0.980100)\frac{ 90 }{ 28+90 }]\times 100 = 98.48\%$.
>
> **Answer:** $eta_simple = 98.48$ %

> [!question]- Part 2. Find the overall efficiency $\eta_{\text{Ferg}}$ of the Fergusson compound reducer in percent.
> **Hint**
>
> With $e_0 = (|VR|+1)/|VR|$, use $\eta_{\text{Ferg}} = \frac{\eta_0(e_0 - 1)}{e_0 - \eta_0}$.
>
> **Work**
>
> $e_0 = \frac{ 99 + 1}{ 99 } = 1.01010$; $\eta_{\text{Ferg}} = \frac{ 0.980100(1.01010 - 1)}{ 1.01010 - 0.980100 }\times 100 = 33.00\%$.
>
> **Answer:** $eta_Ferg = 33.00$ %

### EPGP6

A rear-wheel-drive vehicle has final-drive bevel ratio $3.73:1$ ($\eta_{\text{fd}} = 95\%$) and track width $T = 1.52$ m. The propeller shaft delivers $T_{\text{prop}} = 340$ $\text{N}\cdot\text{m}$ at $n_{\text{prop}} = 2800$ rpm.

> [!question]- Part 1. Find the differential cage speed $n_c$, outer wheel speed $n_{\text{outer}}$, and inner wheel speed $n_{\text{inner}}$ during a steady turn of radius $R = 12$ m (in rpm).
> **Hint**
>
> $n_c = n_{\text{prop}}/i_{\text{fd}}$ and $n_{\text{outer/inner}} = n_c(1 \pm T/(2R))$.
>
> **Work**
>
> $n_c = 2800/3.73 = 750.67\text{ rpm}$; $n_{\text{outer}} = 750.67(1 + \frac{ 1.52 }{2(12)}) = 798.21\text{ rpm}$; $n_{\text{inner}} = 750.67(1 - \frac{ 1.52 }{2(12)}) = 703.13\text{ rpm}$.
>
> **Answer:** $n_c = 750.67$ rpm; $n_outer = 798.21$ rpm; $n_inner = 703.13$ rpm

> [!question]- Part 2. Find the cage torque $T_c$ and the split-$\mu$ total tractive axle torque $T_{\text{tot,LSD}}$ if the icy wheel is capped at $T_{\min} = 160$ $\text{N}\cdot\text{m}$ using a Torsen LSD with $\text{TBR} = 3.5:1$ (in $\text{N}\cdot\text{m}$).
> **Hint**
>
> $T_c = \eta_{\text{fd}} i_{\text{fd}} T_{\text{prop}}$ and $T_{\text{tot,LSD}} = (1 + \text{TBR})T_{\min}$.
>
> **Work**
>
> $T_c = (95/100)(3.73)(340) = 1,204.79\text{ N}\cdot\text{m}$; $T_{\text{tot,LSD}} = (1 + 3.5)(160) = 720.0\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_c = 1,204.79$ N·m; $T_tot,LSD = 720.0$ N·m

### EPGP7

A rotary indexing station uses a 4-slot Geneva drive with center distance $C = 110$ mm driven continuously at $N_1 = 60$ rpm.

> [!question]- Part 1. Find the crank pin radius $a$ (in mm) and the external Geneva dwell time $t_{\text{dwl,ext}}$ per cycle (in s).
> **Hint**
>
> $\lambda = \sin(\pi/n)$, $a = C\lambda$, and $t_{\text{dwl,ext}} = (\frac{1}{2} + \frac{1}{n})(60/N_1)$.
>
> **Work**
>
> $\lambda = \sin(\pi/4) = 0.7071$; $a = 110(0.7071) = 77.78\text{ mm}$; $t_{\text{dwl,ext}} = (0.5 + 1/4)(60/60) = 0.750\text{ s}$.
>
> **Answer:** $a = 77.78$ mm; $t_dwl,ext = 0.7500$ s

> [!question]- Part 2. Find the maximum wheel angular velocity for external ($\omega_{2,\max,\text{ext}}$) and internal ($\omega_{2,\max,\text{int}}$) layouts (in rad/s), and the entry acceleration $\alpha_{\text{entry}}$ (in $\text{rad/s}^2$).
> **Hint**
>
> $\omega_1 = 2\pi N_1/60$, $\omega_{2,\max} = \omega_1\lambda/(1 \mp \lambda)$, and $\alpha_{\text{entry}} = \omega_1^2\tan(\pi/n)$.
>
> **Work**
>
> $\omega_1 = 6.2832\text{ rad/s}$; $\omega_{2,\max,\text{ext}} = 6.2832\frac{ 0.7071 }{1 - 0.7071 } = 15.17\text{ rad/s}$; $\omega_{2,\max,\text{int}} = 6.2832\frac{ 0.7071 }{1 + 0.7071 } = 2.603\text{ rad/s}$; $\alpha_{\text{entry}} = (6.2832)^2\tan(\pi/4) = 39.48\text{ rad/s}^2$.
>
> **Answer:** $omega_2,max,ext = 15.17$ rad/s; $omega_2,max,int = 2.603$ rad/s; $alpha_entry = 39.48$ rad/s^2

### EPGP8

A 6-station rotary assembly table ($\Delta\theta = 2\pi/6$ rad) with mass moment of inertia $I = 0.095$ $\text{kg}\cdot\text{m}^2$ operates at $120$ cycles/min with an active index duration of $t_{\text{idx}} = 0.150$ s.

> [!question]- Part 1. Find the peak angular acceleration $\alpha_{\max,\text{cyc}}$ (in $\text{rad/s}^2$) and peak inertial torque $T_{\max,\text{cyc}}$ (in $\text{N}\cdot\text{m}$) for a cycloidal cam indexer.
> **Hint**
>
> $\alpha_{\max,\text{cyc}} = 2\pi\Delta\theta/t_{\text{idx}}^2$ and $T_{\max} = I\alpha_{\max}$.
>
> **Work**
>
> $\Delta\theta = 2\pi/6 = 1.0472\text{ rad}$; $\alpha_{\max,\text{cyc}} = \frac{2\pi(1.0472)}{(0.150)^2} = 292.43\text{ rad/s}^2$; $T_{\max,\text{cyc}} = (0.095)(292.43) = 27.78\text{ N}\cdot\text{m}$.
>
> **Answer:** $alpha_max,cyc = 292.43$ rad/s^2; $T_max,cyc = 27.78$ N·m

> [!question]- Part 2. Find the peak inertial torque $T_{\max,\text{mt}}$ (in $\text{N}\cdot\text{m}$) for a modified-trapezoidal cam indexer ($C_a = 4.8881$).
> **Hint**
>
> $\alpha_{\max,\text{mt}} = 4.8881\Delta\theta/t_{\text{idx}}^2$ and $T_{\max,\text{mt}} = I\alpha_{\max,\text{mt}}$.
>
> **Work**
>
> $\alpha_{\max,\text{mt}} = \frac{4.8881(1.0472)}{(0.150)^2} = 227.50\text{ rad/s}^2$; $T_{\max,\text{mt}} = (0.095)(227.50) = 21.61\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_max,mt = 21.61$ N·m


## Terms

> [!question]- EPGT1. Epicyclic (planetary) gear train
> A gear train in which one or more planet gears spin on pins mounted to a rotating arm (carrier) $A$ while orbiting a central axis; it has two degrees of freedom ($F = 2$) until one of its three coaxial members ($S, R, A$) is fixed.

> [!question]- EPGT2. Arm-locked train value ($e$)
> The ordinary fixed-axis speed ratio from first coaxial gear $F$ to last coaxial gear $L$ measured in a reference frame fixed to the rotating carrier ($n_A = 0$).

> [!question]- EPGT3. Fergusson's paradox
> The sensitivity of a compound epicyclic train near $e = 1$ where a one-tooth change flips output rotation direction (forward for $e < 1$, backward for $e > 1$) while producing a very high speed reduction.

> [!question]- EPGT4. Holding (fixing) torque ($T_{\text{hold}}$)
> The external reaction torque supplied by housing bolts or a brake band to keep a stationary member at $\omega = 0$; it transmits zero mechanical power yet balances $T_S + T_A + T_R = 0$.

> [!question]- EPGT5. Rolling (relative) power vs. coupling (carried) power
> Rolling power $T_i(\omega_i - \omega_A)$ crosses the meshing gear teeth in the carrier frame and suffers mesh friction loss; coupling power $T_i\omega_A$ rides straight through as rigid-body carrier rotation with zero mesh loss.

> [!question]- EPGT6. Mesh load-sharing factor ($K_\gamma$)
> A design multiplier (typically $1.10$ to $1.25$ under AGMA 6123 for a floating sun with $3$ or $4$ planets) that accounts for uneven tooth load distribution caused by carrier pin spacing and tooth thickness tolerances.

> [!question]- EPGT7. Open bevel differential
> A symmetric bevel epicyclic train ($e = -1$) whose carrier cage speed equals the arithmetic mean of the two axle speeds while frictionless spider pinions enforce a $50/50$ torque split.

> [!question]- EPGT8. Torque Bias Ratio (TBR)
> The maximum ratio of torque delivered to the high-traction wheel divided by the torque supported by the low-traction wheel in a torque-sensing limited-slip differential (typically $2.5:1$ to $4:1$).

> [!question]- EPGT9. Geneva drive (Maltese cross mechanism)
> An intermittent-motion mechanism converting continuous crank rotation into alternating index and dwell periods using a roller pin entering radial wheel slots tangentially and a circular locking disk.

> [!question]- EPGT10. Ratchet and pawl mechanism
> An asymmetric toothed wheel paired with a pivoted pawl that converts reciprocating oscillation into unidirectional intermittent rotation or serves as a one-way static backstop.

> [!question]- EPGT11. Escapement
> An oscillator-regulated mechanism (such as anchor, deadbeat, or lever) that releases a spring- or weight-driven escape wheel one tooth per cycle while delivering a small impulse to sustain the oscillator.

> [!question]- EPGT12. Cam indexer vs. star wheel
> A star wheel pairs Geneva-like entry/exit slots with partial gear teeth for an independent dwell ratio; a cam indexer uses a precision 3D cam track and preloaded followers to achieve arbitrary dwell, zero entry/exit acceleration, and finite jerk.


## Theory check

> [!question]- EPGC1. Why does passing the assembly condition $(N_S + N_R)/k \in \mathbb{Z}$ not guarantee a planetary set can be built, and why does $k = 2$ always satisfy assembly?
> Even when assembly passes, neighboring planet addendum circles collide if adjacency $(N_S + N_P)\sin(\pi/k) > N_P + 2$ fails. From $N_R = N_S + 2N_P$, $N_S$ and $N_R$ always have the same parity, so $N_S + N_R$ is always even and divisible by $k = 2$.

> [!question]- EPGC2. Why is $e_0 = -N_S/N_R$ negative for a simple planetary set, and why is the true meshing velocity $v_{\text{rel}}$ lower than the ground-frame sun velocity $v_{\text{abs}}$ in Mode 1?
> The path from sun to ring has one external mesh ($S$ to $P$, reverses direction) and one internal mesh ($P$ to $R$, preserves direction), giving $q = 1$ and $e_0 < 0$. In Mode 1, $\omega_A$ has the same sign as $\omega_S$, so $|\omega_S - \omega_A| < |\omega_S|$ and $v_{\text{rel}} < v_{\text{abs}}$.

> [!question]- EPGC3. Does internal friction increase or decrease the ring holding torque in a Mode 1 planetary reducer, and how does holding torque change when input and output rotate in opposite directions?
> Friction decreases holding torque because $\eta < 1$ lowers $T_{A,\text{load}}$ for a given $T_S$, reducing $T_{R,\text{hold}} = T_{A,\text{load}} - T_S$. When input and output rotate in opposite directions (such as Mode 5), the resisting load torque acts in the same sense as $T_{\text{in}}$, so $|T_{\text{hold}}| = |T_{\text{out}}| + |T_{\text{in}}|$.

> [!question]- EPGC4. Why is a Mode 1 simple planetary reducer more efficient than its arm-locked train ($\eta > \eta_0$), whereas a high-ratio Fergusson compound train is far less efficient ($\eta \ll \eta_0$)?
> In a simple Mode 1 reducer, part of the input power rides directly through the carrier as lossless coupling power, so less than $100\%$ crosses the teeth. In a Fergusson train near $e_0 = 1$, internal rolling power circulating across the teeth is $|VR| + 1$ times the output power, multiplying mesh losses.

> [!question]- EPGC5. Why does an open bevel differential stall on split-$\mu$ ice, and what happens to a pure Torsen LSD when one tire lifts completely off the ground?
> An open differential enforces equal torque on both axles ($T_L = T_R = T_{\min}$), capping total tractive torque at $2T_{\min}$ rather than sending all torque to the spinning wheel. Because a pure Torsen multiplies $T_{\text{low}}$ by $\text{TBR}$, an airborne wheel ($T_{\text{low}} = 0$) delivers zero torque unless brake drag or preload adds seed resistance.

> [!question]- EPGC6. If one wheel of an open bevel differential is held stationary ($n_L = 0$), how fast does the opposite wheel spin, and how does a planetary AWD center differential achieve an asymmetric torque split?
> From $n_c = (n_L + n_R)/2$, holding $n_L = 0$ makes the opposite wheel spin at $n_R = 2n_c$. A planetary AWD center differential drives the carrier and sends sun torque to the front and ring torque to the rear in the fixed ratio $N_S : N_R$.

> [!question]- EPGC7. How do external and internal Geneva drives differ in dwell fraction, rotation direction, peak angular velocity, and peak angular acceleration?
> An external Geneva has dwell $> 180^\circ$, reverses rotation, has higher peak velocity $\omega_1\lambda/(1 - \lambda)$, and reaches an interior acceleration peak higher than entry. An internal Geneva has dwell $< 180^\circ$, keeps the same rotation sense, has lower peak velocity $\omega_1\lambda/(1 + \lambda)$, and has its maximum acceleration right at entry ($\omega_1^2\tan(\pi/n)$).

> [!question]- EPGC8. Why does a Geneva drive still suffer infinite jerk at entry despite tangential pin engagement, how is a ratchet pawl kept self-locking, and when should a designer switch to a cam indexer?
> Tangency sets entry velocity $\omega_2 = 0$, but $\alpha_2$ jumps instantaneously from $0$ to $\omega_1^2\tan(\pi/n)$, creating infinite jerk. A ratchet pawl self-locks when its line of action tilts inward toward the wheel center ($\theta_{\text{in}} > 0$) or no further outward than $\rho = \arctan\mu$. Switch to a cam indexer above roughly $60$ to $120$ cycles/min with high inertia or when an arbitrary dwell fraction is needed.
