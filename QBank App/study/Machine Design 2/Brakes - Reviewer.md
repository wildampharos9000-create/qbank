---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Clutches & brakes"
drill: md2-brakes
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - brakes
---

# Brakes - Reviewer

> [!abstract] What this lesson asks for
> - Stopping energy (kinetic, rotational, slope potential), braking torque, and drum temperature rise.
> - Heat generated, heat dissipated, lining temperature limits, and $p,v$ service limits.
> - Single and double block brakes: lever effort, self-locking, $\mu'$ ($2\theta > 60^\circ$), and shoe width.
> - Simple, differential, and band-and-block brakes: tensions, lever pull, band width, and self-locking.
> - Internal expanding shoe brakes: torque, pivot moments $M_N$ and $M_F$, and leading vs. trailing shoe forces.

Full treatment, derivations, and every worked step: [[Brakes]].

## 1. Terms

- **Brake:** Applies frictional resistance to retard or stop a moving member, converting kinetic or potential energy into heat. A clutch joins two rotating shafts; a brake connects a rotating member to the stationary frame.
- **Brake fade:** Sharp drop in $\mu$ when overheating cooks volatile resins out of the lining.
- **Brake binding:** Continuous drag after release due to drum thermal expansion or tight clearance.
- **Hydraulic and electric brakes:** Fluid-drag or eddy-current retarders; their force drops to zero at rest, so a mechanical friction brake is needed to stop and hold a load.
- **Radial vs. axial brakes:** Radial brakes act radially on a drum (block/shoe or band, external or internal); axial brakes act along the shaft axis (disc and cone brakes).
- **Single vs. double block brake:** A single block pushes on one side and bends the shaft; a double block uses two opposing shoes (spring-applied, thrustor-released) that cancel radial shaft load and lock fail-safe on power loss.
- **Self-energizing vs. self-locking:** Self-energizing means friction aids $P$; self-locking means friction applies the brake with $P \le 0$ (back stops only, never service brakes).
- **Simple vs. differential band brake:** A simple band anchors one end at fulcrum $O$ and pins the other to the lever; a differential band pins both ends on opposite sides of $O$ ($a > b$) so the short arm aids $P$.
- **Band and block brake:** A steel band carrying $n$ bolted wooden or composite blocks for mine hoists, allowing individual block replacement.
- **Internal expanding shoe brake:** Two crescent shoes pivoted inside a drum; friction pulls the **leading (primary) shoe** into the drum and pushes the **trailing (secondary) shoe** away.

>
> [!tip] Quick fact: lining temperatures and $p,v$ limits
> 

> - Max lining temperature: **65 to 70 °C** (leather, fibre, wood), **90 to 105 °C** (asbestos, slightly lubricated metal), **180 to 225 °C** (auto asbestos blocks).
> - Recommended $p,v$ ($\text{N}\cdot\text{m/(m}^2\cdot\text{s)}$): **$0.98 \times 10^6$** (continuous, poor dissipation), **$1.93 \times 10^6$** (intermittent, poor dissipation), **$2.90 \times 10^6$** (continuous, oil bath).

## 2. Formulas

### Energy, torque, and heat

![[15.9-00a-brake-energy-and-forces.webp|420]]
*Drum rim torque ($T_B = F_t r$) and 1 in $n$ downhill slope ($h = s/n$). Based on Khurmi Ch. 25, pp. 918-921.*

$$E = \frac{1}{2}m(v_1^2 - v_2^2) + \frac{1}{2}I(\omega_1^2 - \omega_2^2) + mg(h_1 - h_2)$$

$$F_t = \frac{E}{\pi d N t}\ \text{or}\ \frac{E}{s}, \qquad T_B = F_t r = \frac{60 P_w}{2\pi N_{\text{rpm}}}, \qquad \Delta t = \frac{E}{m_b c}$$

$$H_g = \mu R_N v = \mu p A v, \qquad H_d = C(t_1 - t_2)A_r$$

- $N = (N_1 + N_2)/2$ mean speed ($\text{rev/s}$), $h = s/n$ on 1 in $n$ slope, $C \approx 29.5\text{ to }44\ \text{W/(m}^2\cdot{}^\circ\text{C)}$, cast-iron $c \approx 520\ \text{J/(kg}\cdot{}^\circ\text{C)}$.
- US-unit board forms: $U_f = \frac{W}{2g}(v_1^2 - v_2^2)$ ($\text{ft}\cdot\text{lb}$), $\text{fhp} = \frac{F v_m}{33,000} = \frac{T_f n}{63,000}$, cast-iron $c \approx 101\ \text{ft}\cdot\text{lb/(lb}\cdot{}^\circ\text{F)}$.

### Single and double block brakes

![[15.9-02-single-block-below-fulcrum.webp|420]]
*Single block brake with friction line offset $a$ below fulcrum $O$. Khurmi Fig. 25.2, p. 925.*

$$F_t = \mu R_N\ (2\theta \le 60^\circ), \qquad \mu' = \frac{4\mu\sin\theta}{2\theta + \sin 2\theta}\ (2\theta > 60^\circ,\ 2\theta\ \text{in rad})$$

$$R_N = \frac{Pl}{x \pm \mu a}, \qquad T_B = \frac{\mu Plr}{x \pm \mu a}, \qquad x \le \mu a\ \text{(self-locking)}$$

$$A_b = w(2r\sin\theta), \qquad p_b = \frac{R_N}{A_b}, \qquad T_{B,\text{double}} = (F_{t1} + F_{t2})r$$

- Minus sign in $x \pm \mu a$ when friction aids $P$; size $w$ from the self-energizing shoe (larger $R_N$).

### Simple and differential band brakes

![[15.9-06-simple-band-brake.webp|420]]
*Simple band brake: one end fixed at $O$, movable end at arm $b$. Khurmi Fig. 25.14, p. 936.*

![[15.9-08-differential-band.webp|420]]
*Differential band brake: band ends at arms $a = OA$ and $b = OB$. Khurmi Fig. 25.19, p. 942.*

$$\frac{T_1}{T_2} = e^{\mu\theta}\ (\theta\ \text{in rad}), \qquad T_B = (T_1 - T_2)r, \qquad T_1 = \sigma_t w t, \qquad t \approx 0.005,d$$

- Simple band: $Pl = T_1 b$ or $T_2 b$; max $w$: $100\ \text{mm}$ ($d < 1\ \text{m}$), $150\ \text{mm}$ ($d > 1\ \text{m}$).
- Differential band ($a > b$, downward $P$): $Pl = T_2 a - T_1 b$ (CW; self-locks if $P \le 0$ or $a/b \le e^{\mu\theta}$); $Pl = T_1 a - T_2 b$ (CCW).

### Band and block brake

![[15.9-10-band-and-block.webp|420]]
*Band and block brake and single-block equilibrium (angle $2\theta$). Khurmi Fig. 25.33, p. 952.*

$$\frac{T_1}{T_2} = \left(\frac{1 + \mu\tan\theta}{1 - \mu\tan\theta}\right)^n, \qquad D_e = d + 2t, \qquad T_B = (T_1 - T_2)\frac{D_e}{2}$$

- $n$ blocks, $\theta$ = half one block's subtended angle, $t$ block thickness.

### Internal expanding shoe brake

![[15.9-11-internal-expanding.webp|420]]
*Internal expanding shoes: leading left shoe and trailing right shoe (CCW drum). Khurmi Fig. 25.36, p. 955.*

$$p_N = p_1\sin\theta, \qquad T_B = \mu p_1 b r^2(\cos\theta_1 - \cos\theta_2)\ \text{(per shoe)}$$

$$M_N = \frac{1}{2} p_1 b r,OO_1\left[(\theta_2 - \theta_1) + \frac{1}{2}(\sin 2\theta_1 - \sin 2\theta_2)\right]$$

$$M_F = \mu p_1 b r\left[r(\cos\theta_1 - \cos\theta_2) + \frac{OO_1}{4}(\cos 2\theta_2 - \cos 2\theta_1)\right]$$

$$F_1 l = M_N - M_F\ \text{(leading)}, \qquad F_2 l = M_N + M_F\ \text{(trailing)}, \qquad M_F \ge M_N\ \text{(self-locking)}$$

## 3. Worked answers

### 1. Vehicle on a slope (Khurmi Ex. 25.1)

Given: $m = 1200\ \text{kg}$, 1 in 5 slope, $v_1 = 20\ \text{m/s}$, $s = 50\ \text{m}$, $r = 0.30\ \text{m}$, $m_b = 20\ \text{kg}$, $c = 520\ \text{J/(kg}\cdot{}^\circ\text{C)}$.

$E = \tfrac{1}{2}(1200)(20)^2 + (1200)(9.81)(50/5) = 357,720\ \text{J}$ $F_t = 357,720\ \text{J} / 50\ \text{m} = 7154.4\ \text{N}$ $T_B = (7154.4\ \text{N})(0.30\ \text{m}) = \boxed{2146.3\ \text{N}\cdot\text{m}}$ $\Delta t = 357,720 / (20 \times 520) = \boxed{34.4\ {}^\circ\text{C}}$, $\quad \mu_{\min} = 7154.4 / (1200 \times 9.81) = \boxed{0.61}$

### 2. Double shoe brake with wide shoes (Khurmi Ex. 25.6)

Given: $T_B = 1400\ \text{N}\cdot\text{m}$, $r = 175\ \text{mm}$, $2\theta = 100^\circ$ ($1.7453\ \text{rad}$), $\mu = 0.4$, $p_b = 0.3\ \text{N/mm}^2$, $l = 450\ \text{mm}$, $x = 200\ \text{mm}$, $a = 135\ \text{mm}$.

$\mu' = \dfrac{4(0.4)\sin 50^\circ}{1.7453 + \sin 100^\circ} = 0.4489$ $F_{t1} = \dfrac{450,S}{200/\mu' + 135} = 0.7752,S$, $\quad F_{t2} = \dfrac{450,S}{200/\mu' - 135} = 1.4493,S$ $S = \dfrac{1,400,000\ \text{N}\cdot\text{mm}}{(0.7752 + 1.4493)(175\ \text{mm})} = \boxed{3596\ \text{N}}$[^1] $R_{N2} = 1.4493(3596.3) / 0.4489 = 11,610\ \text{N}$ $w = \dfrac{11,610\ \text{N}}{(0.3\ \text{N/mm}^2)(2 \times 175\ \text{mm} \times \sin 50^\circ)} = \boxed{144.3\ \text{mm}}$

### 3. Differential band brake (Khurmi Ex. 25.10)

Given: $r = 0.175\ \text{m}$, $\theta = 225^\circ$ ($3.9270\ \text{rad}$), $T_B = 350\ \text{N}\cdot\text{m}$, $\mu = 0.3$, $a = 150\ \text{mm}$, $b = 35\ \text{mm}$, $l = 500\ \text{mm}$.

$T_1/T_2 = e^{0.3(3.9270)} = 3.2482$, $\quad T_1 - T_2 = 350 / 0.175 = 2000\ \text{N}$ $T_2 = 889.6\ \text{N}$, $\quad T_1 = 2889.6\ \text{N}$ $P_{\text{cw}} = [889.6(150) - 2889.6(35)] / 500 = \boxed{64.6\ \text{N}}$[^2] $P_{\text{ccw}} = [2889.6(150) - 889.6(35)] / 500 = \boxed{804.6\ \text{N}}$ $OA_{\text{lock}} = 3.2482(35\ \text{mm}) = \boxed{113.7\ \text{mm}}$

### 4. Band and block brake (Khurmi Ex. 25.14)

Given: $n = 12$, $2\theta = 15^\circ$ ($\theta = 7.5^\circ$), $d = 850\ \text{mm}$, $t = 75\ \text{mm}$, $P_w = 225\ \text{kW}$, $N = 240\ \text{rpm}$, $\mu = 0.4$, $a = 150\ \text{mm}$, $b = 30\ \text{mm}$, $l = 500\ \text{mm}$.

$D_e = 0.85 + 2(0.075) = 1.00\ \text{m}$ $T_1 - T_2 = \dfrac{60(225,000\ \text{W})}{\pi(1.00\ \text{m})(240\ \text{rpm})} = 17,904.9\ \text{N}$ $T_1/T_2 = [(1 + 0.4\tan 7.5^\circ)/(1 - 0.4\tan 7.5^\circ)]^{12} = 3.5432$ $T_2 = 7040.3\ \text{N}$, $\quad T_1 = 24,945.2\ \text{N}$ $P = [7040.3(150) - 24,945.2(30)] / 500 = \boxed{615.4\ \text{N}}$[^3]

### 5. Internal expanding shoes (Khurmi Ex. 25.15)

Given: two shoes, $r = 150\ \text{mm}$, $b = 35\ \text{mm}$, $p_1 = 0.4\ \text{N/mm}^2$, $\mu = 0.4$, $\theta_1 = 25^\circ$, $\theta_2 = 125^\circ$, $OO_1 = 110.34\ \text{mm}$, $l = 200\ \text{mm}$.

$T_B = 2(0.4)(0.4)(35)(150)^2(\cos 25^\circ - \cos 125^\circ) = \boxed{372.9\ \text{N}\cdot\text{m}}$ $M_N = \tfrac{1}{2}(0.4)(35)(150)(110.34)[(2.1817 - 0.4363) + \tfrac{1}{2}(\sin 50^\circ - \sin 250^\circ)] = 301,013\ \text{N}\cdot\text{mm}$ $M_F = (0.4)(0.4)(35)(150)[150(\cos 25^\circ - \cos 125^\circ) + \tfrac{110.34}{4}(\cos 250^\circ - \cos 50^\circ)] = 163,647\ \text{N}\cdot\text{mm}$ $F_1 = (301,013 - 163,647)/200 = \boxed{686.8\ \text{N}}$[^4], $\quad F_2 = (301,013 + 163,647)/200 = \boxed{2323.3\ \text{N}}$

## 4. Traps

- **Radians vs. degrees:** Convert $2\theta$ in $\mu'$, $\theta$ in $e^{\mu\theta}$, and $\theta_2 - \theta_1$ in $M_N$ to radians.
- **60-degree rule:** Use $\mu'$ only when $2\theta > 60^\circ$; use $\mu$ for short shoes.
- **Rotation direction:** Reversing rotation flips the sign of $F_t a$ in block brakes and swaps $T_1, T_2$ in band brakes; draw the rotation arrow first.
- **Self-locking thresholds:** $x \le \mu a$ (single block), $P \le 0$ or $a/b \le e^{\mu\theta}$ (differential band; keep a negative $P$), and $M_F \ge M_N$ (internal leading shoe).
- **Band and block geometry:** Use **half** one block's angle ($\theta$, not $2\theta$) in $\tan\theta$, and $D_e = d + 2t$.
- **Slope and mean speed:** A 1 in $n$ downhill slope adds $mg(s/n)$ to $E_K$; $N$ in $F_t = E/(\pi d N t)$ is $(N_1 + N_2)/2$ in $\text{rev/s}$.
- **Heavier-loaded shoe:** Size double-block width $w$ from the self-energizing shoe (larger $R_N$).
- **PRC board symbols:** Llovido and Faires write $f$ for $\mu$, $F_1, F_2$ for $T_1, T_2$, and $A$ for $P$.
- **Standard applications:** Block brakes on railway trains and electric cranes; internal expanding shoes on cars and light trucks.

[^1]: Khurmi rounds intermediate values ($\mu' = 0.45$, $e^{\mu\theta} = 3.25$, band ratio $3.55$), printing $3587\ \text{N}$ (Ex. 25.6), $64\ \text{N}$ (Ex. 25.10), $610.8\ \text{N}$ (Ex. 25.14), and $685\ \text{N}$ (Ex. 25.15). Values above are unrounded.

[^2]: Khurmi rounds intermediate values ($\mu' = 0.45$, $e^{\mu\theta} = 3.25$, band ratio $3.55$), printing $3587\ \text{N}$ (Ex. 25.6), $64\ \text{N}$ (Ex. 25.10), $610.8\ \text{N}$ (Ex. 25.14), and $685\ \text{N}$ (Ex. 25.15). Values above are unrounded.

[^3]: Khurmi rounds intermediate values ($\mu' = 0.45$, $e^{\mu\theta} = 3.25$, band ratio $3.55$), printing $3587\ \text{N}$ (Ex. 25.6), $64\ \text{N}$ (Ex. 25.10), $610.8\ \text{N}$ (Ex. 25.14), and $685\ \text{N}$ (Ex. 25.15). Values above are unrounded.

[^4]: Khurmi rounds intermediate values ($\mu' = 0.45$, $e^{\mu\theta} = 3.25$, band ratio $3.55$), printing $3587\ \text{N}$ (Ex. 25.6), $64\ \text{N}$ (Ex. 25.10), $610.8\ \text{N}$ (Ex. 25.14), and $685\ \text{N}$ (Ex. 25.15). Values above are unrounded.
