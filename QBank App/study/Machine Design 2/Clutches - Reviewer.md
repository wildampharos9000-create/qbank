---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Clutches & brakes"
drill: md2-clutches
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - clutches
---

# Clutches - Reviewer

> [!abstract] What this lesson asks for
> - Positive (jaw), friction, hydraulic, and electromagnetic clutches; lining $\mu$, pressure, and temperature limits.
> - Single plate torque and pressures under uniform pressure (new) and uniform wear (worn-in).
> - Multiple disc active pairs ($n=n_1+n_2-1$), actual thrust/pressures, and wear-induced spring-load loss.
> - Engagement slip time, slip revolutions, and frictional heat dissipated.
> - Cone clutch sizing, steady axial force, 25% engaging force, and free-disengagement limit ($\tan\alpha>\mu$).
> - Centrifugal clutch shoe mass, contact arc length, and face width.

Full treatment, derivations, and every worked step: [[Clutches]].

## 1. Terms

- **Clutch**: Connects a driving shaft to a driven shaft so the driven shaft starts or stops while the driving shaft keeps running.
- **Positive (jaw or claw) clutch**: Transmits torque by interlocking jaws with zero slip. One hub is locked to the driving shaft by a sunk key; the other slides on a feather key on the driven shaft.
  - **Square jaws**: Transmit power in either direction; engage at rest.
  - **Spiral jaws**: Sloped left- or right-hand teeth; drive in one direction only and can engage at low speed.
- **Friction clutch**: Picks up loads smoothly without shock via tangential friction. Split into **axial** (single plate, multiple disc, cone) and **radial** (centrifugal, expanding shoe).
- **Hydraulic and electromagnetic clutches**: Hydraulic clutches couple an impeller and runner through circulating oil; electromagnetic clutches clamp plates or couple rotors magnetically.

![[15.8-01-jaw-clutches.webp|420]]
*Fig. 24.1. Positive jaw clutches: (a) square jaws and (b) spiral jaws. (Khurmi Ch. 24, p. 886)*

- **Single plate clutch**: A lined steel plate ($n=2$ active pairs) splined to the driven shaft and clamped between the flywheel and a spring-loaded pressure plate. Pressing the pedal pushes the thrust (release) bearing against three release levers to pull the pressure plate back.

![[15.8-02-single-plate-clutch.webp|420]]
*Fig. 24.2. Single plate clutch: flywheel, clutch plate, pressure plate, springs, release levers, and thrust bearing. (Khurmi Ch. 24, p. 888)*

- **Multiple disc clutch**: Alternating driven steel discs and driving bronze discs stacked in oil to carry high torque in a compact diameter.
- **Cone clutch**: A hollow female driving cone and a lined male driven cone on a feather key. A shallow semi-cone angle $\alpha$ wedges the faces to multiply normal force, but small $\alpha$ causes seizing.
- **Centrifugal clutch**: Weighted friction shoes on a driving spider slide radially outward against tension springs and press the driven drum above engagement speed (typically $\frac{3}{4}$ of running speed).

| Friction surfaces | Condition | $\mu$ | Max temp (°C) | Max $p$ (N/mm²) |
| :---- | :---- | :---- | :---- | :---- |
| Cast iron on CI or steel | Dry / oil | 0.15 to 0.20 / 0.06 | 250 to 300 | 0.25 to 0.4 / 0.6 to 0.8 |
| Hardened steel on steel | Oil | 0.08 | 250 | 0.8 |
| Bronze on CI or steel | Oil | 0.05 | 150 | 0.4 |
| Pressed asbestos on CI/steel | Dry | 0.30 | 150 to 250 | 0.2 to 0.3 |
| Powder metal on CI/steel | Dry / oil | 0.40 / 0.10 | 550 | 0.3 / 0.8 |

> [!tip] Quick fact Oil cuts $\mu$ by half to two-thirds while allowing 2 to 3 times higher contact pressure. Typical board values: $\mu=0.25$ to $0.30$ (dry molded/asbestos), $\mu=0.10$ (steel on bronze in oil). Release bearing clearance is 2 to 3 mm. Flash slip temperature can reach 1,000 °C for 0.0001 s.

## 2. Formulas

Units unless noted: $P$ in W, $N$ in rpm, $W$ in N, $T$ in N·m (or N·mm when $r_1,r_2,R,b$ are in mm and $p$ is in N/mm² = MPa). Here $r_1$ is outer radius and $r_2$ is inner radius ($D=2r_1$, $d=2r_2$).

### Power, plate, and multiple disc clutches

$$T=\frac{60P}{2\pi N}\ (\text{SI}),\qquad \text{hp}=\frac{TN}{63,000}\ (\text{IP, }T\text{ in in}\cdot\text{lb})$$

$$T=n\mu WR,\qquad n=2\ (\text{single plate}),\qquad n=n_1+n_2-1\ (\text{multiple disc})$$

![[15.8-03-disc-clutch-forces.webp|420]]
*Fig. 24.3. Disc clutch axial thrust $W$, pressure $p$, and elementary ring of radius $r$ and width $dr$. (Khurmi Ch. 24, p. 889)*

- **Uniform pressure (new, rigid clutch):**

$$p=\frac{W}{\pi(r_1^2-r_2^2)},\qquad R=\frac{2}{3},\frac{r_1^3-r_2^3}{r_1^2-r_2^2}=\frac{1}{3},\frac{D^3-d^3}{D^2-d^2}$$

- **Uniform wear (worn-in clutch, design default, $pr=C$):**

$$W=2\pi C(r_1-r_2),\qquad R=\frac{r_1+r_2}{2}=\frac{D+d}{4}$$

$$p_{\max}=\frac{C}{r_2},\qquad p_{\min}=\frac{C}{r_1},\qquad p_{\text{av}}=\frac{W}{\pi(r_1^2-r_2^2)},\qquad \frac{p_{\max}}{p_{\min}}=\frac{r_1}{r_2}$$

- **Multiple disc wear:** $n$ contact pairs have $2n$ wearing faces; total axial wear $\Delta x=2n\delta$, spring-load loss $\Delta W=k_{\text{total}},\Delta x$.

![[15.8-05-multiple-disc-clutch.webp|420]]
*Fig. 24.5. Multiple disc clutch: alternating driven steel discs and driving bronze discs. (Khurmi Ch. 24, p. 892)*

### Slip and heat during engagement

$$\Delta t=\left|\frac{\omega_0-\omega_e}{\alpha_e-\alpha_0}\right|,\qquad \theta=\omega\Delta t+\frac{1}{2}\alpha(\Delta t)^2,\qquad \theta_{\text{slip}}=|\theta_0-\theta_e|,\qquad Q=T\theta_{\text{slip}}$$

- Constant-speed driver starting a stationary flywheel ($I=mk^2$ in kg·m²): $\alpha_{\text{acc}}=T/I$, $t=\omega/\alpha_{\text{acc}}$, $\theta_{\text{slip}}=\frac{1}{2}\omega t$, $Q=\frac{1}{2}T\omega t=\frac{1}{2}I\omega^2$.

### Cone clutch

![[15.8-07-cone-frustum.webp|420]]
*Fig. 24.7. Cone clutch frustum: semi-cone angle $\alpha$, slant width $b$, outer radius $r_1$, inner radius $r_2$. (Khurmi Ch. 24, p. 904)*

$$T=\mu WR\operatorname{cosec}\alpha=\mu W_n R=2\pi\mu p_n R^2 b\quad(\text{uniform wear})$$

$$W=W_n\sin\alpha,\qquad W_n=2\pi R b p_n,\qquad r_1-r_2=b\sin\alpha$$

- **Uniform pressure:** $W=\pi p_n(r_1^2-r_2^2)$ and $T=\mu W\operatorname{cosec}\alpha\cdot\dfrac{2}{3}\dfrac{r_1^3-r_2^3}{r_1^2-r_2^2}$.
- **Engaging force (Khurmi 25% rule):** $W_e=W_n(\sin\alpha+0.25\mu\cos\alpha)$.
- **Free disengagement:** $\tan\alpha>\mu$; if $\tan\alpha\le\mu$ (self-locking), release requires $W_d=W_n(\mu\cos\alpha-\sin\alpha)$. Standard SAE $\alpha=12.5^\circ$ (Khurmi $12^\circ$ to $15^\circ$; summary $7.5^\circ$ to $30^\circ$).

### Centrifugal clutch

![[15.8-10-centrifugal-shoe-forces.webp|420]]
*Fig. 24.11. Centrifugal shoe forces: outward $P_c$, inward spring $P_s$, rim reaction $P_c-P_s$, friction $F$. (Khurmi Ch. 24, p. 911)*

$$P_c=m\omega^2 r,\qquad P_s=m\omega_1^2 r,\qquad T=n\mu(P_c-P_s)R,\qquad l=\theta R,\qquad lbp=P_c-P_s$$

- $m$ = shoe mass (kg), $n$ = shoes, $r$ = shoe CG radius (m), $R$ = drum inside radius (m). Default $\omega_1=\frac{3}{4}\omega$ gives $P_s=\frac{9}{16}P_c$ and $P_c-P_s=\frac{7}{16}m\omega^2 r$. Default $\theta=60^\circ=\pi/3\text{ rad}$, $p\approx 0.1\text{ N/mm}^2$.

## 3. Worked answers

### 1. Uniform pressure then uniform wear (Khurmi Ex. 24.2)

Single plate ($n=2$), $P=110\text{ kW}$, $N=1250\text{ rpm}$, $d_1=300\text{ mm}$ ($r_1=150\text{ mm}$), $\mu=0.4$. Find (a) $d_2$ for uniform pressure $p=0.17\text{ N/mm}^2$, and (b) $T$ and $p_{\max}$ at uniform wear with the same $W$.

- $T=\dfrac{60(110{,}000)}{2\pi(1250)}=840.34\text{ N}\cdot\text{m}=840{,}338\text{ N}\cdot\text{mm}$
- $840{,}338=2(0.4)(0.17)\pi\left(\dfrac{2}{3}\right)(150^3-r_2^3)=0.28484(3.375\times 10^6-r_2^3)$
- $r_2=75.17\approx 75\text{ mm}\implies\boxed{d_2=150\text{ mm}}$
- $W=0.17\pi(150^2-75^2)=9012\text{ N}$[^1], $R_w=\dfrac{150+75}{2}=112.5\text{ mm}$
- $T_w=2(0.4)(9012\text{ N})(0.1125\text{ m})=\boxed{811.1\text{ N}\cdot\text{m}}$
- $p_{\max}=\dfrac{9012}{2\pi(75)(150-75)}=\boxed{0.255\text{ N/mm}^2}$

### 2. Multiple disc wear and power loss (Khurmi Ex. 24.10)

$n_1=3$, $n_2=2$ ($n=4$ pairs, $2n=8$ wearing faces), $d_1=240\text{ mm}$, $d_2=120\text{ mm}$, $\mu=0.3$, $P=25\text{ kW}$ at $N=1575\text{ rpm}$. Find (a) new spring load (uniform pressure), and (b) max power after $1.25\text{ mm}$ wear per face with 6 springs of $k=13\text{ kN/m}$ (uniform wear).

- $T=\dfrac{60(25{,}000)}{2\pi(1575)}=151.58\text{ N}\cdot\text{m}=151{,}576\text{ N}\cdot\text{mm}$
- $R_p=\dfrac{2}{3},\dfrac{120^3-60^3}{120^2-60^2}=93.33\text{ mm}$
- $W_{\text{new}}=\dfrac{151{,}576}{4(0.3)(93.33)}=\boxed{1353\text{ N}}$
- $\Delta x=8(1.25\text{ mm})=10\text{ mm}=0.010\text{ m}$, $\Delta W=6(13{,}000\text{ N/m})(0.010\text{ m})=780\text{ N}$
- $W_{\text{worn}}=1353.36-780=573.36\text{ N}$, $R_w=\dfrac{120+60}{2}=90\text{ mm}=0.090\text{ m}$
- $T_{\text{worn}}=4(0.3)(573.36\text{ N})(0.090\text{ m})=61.92\text{ N}\cdot\text{m}$
- $P_{\text{worn}}=\dfrac{2\pi(1575)(61.92)}{60}=10{,}213\text{ W}=\boxed{10.21\text{ kW}}$[^2]

### 3. Cone torque, flywheel run-up, and slip heat (Khurmi Ex. 24.11)

Engine at $N=900\text{ rpm}$ drives a stationary flywheel ($m=14\text{ kg}$, $k=160\text{ mm}$) via a cone clutch ($D_m=80\text{ mm}$, $\alpha=15^\circ$, $\mu=0.3$, $W=200\text{ N}$). Find $T$, run-up time $t$, and energy lost $E_{\text{lost}}$.

- $T=\mu WR\operatorname{cosec}\alpha=0.3(200\text{ N})(0.040\text{ m})\operatorname{cosec}15^\circ=\boxed{9.273\text{ N}\cdot\text{m}}$
- $I=mk^2=14\text{ kg}(0.16\text{ m})^2=0.3584\text{ kg}\cdot\text{m}^2$, $\alpha_{\text{acc}}=\dfrac{9.273}{0.3584}=25.87\text{ rad/s}^2$
- $\omega=\dfrac{2\pi(900)}{60}=94.25\text{ rad/s}$, $t=\dfrac{94.25}{25.87}=\boxed{3.64\text{ s}}$
- $\theta_{\text{slip}}=\dfrac{1}{2}(94.25)(3.643)=171.7\text{ rad}$, $E_{\text{lost}}=9.273(171.7)=\boxed{1592\text{ J}}$ (equals $\frac{1}{2}I\omega^2$)

### 4. Cone face width and engaging force (Khurmi Ex. 24.12)

Cone clutch, $P=45\text{ kW}$, $N=1000\text{ rpm}$, $\alpha=12.5^\circ$, $D_m=500\text{ mm}$ ($R=250\text{ mm}$), $\mu=0.2$, $p_n=0.1\text{ N/mm}^2$. Find $b$ and $W_e$.

- $T=\dfrac{60(45{,}000)}{2\pi(1000)}=429.72\text{ N}\cdot\text{m}=429{,}718\text{ N}\cdot\text{mm}$
- $b=\dfrac{T}{2\pi\mu p_n R^2}=\dfrac{429{,}718}{2\pi(0.2)(0.1)(250)^2}=54.71\text{ mm}\implies\boxed{b=55\text{ mm}}$
- $W_n=2\pi R b p_n=2\pi(250)(55)(0.1)=8639\text{ N}$
- $W_e=8639(\sin 12.5^\circ+0.25(0.2)\cos 12.5^\circ)=\boxed{2292\text{ N}}$[^3]

### 5. Centrifugal clutch shoe mass and width (Khurmi Ex. 24.14)

$P=15\text{ kW}$, $N=900\text{ rpm}$, $n=4$ shoes, $\omega_1=0.75\omega$, $R=150\text{ mm}$, $r=120\text{ mm}$, $\mu=0.25$, $\theta=60^\circ$, $p=0.1\text{ N/mm}^2$. Find $m$, $l$, and $b$.

- $\omega=\dfrac{2\pi(900)}{60}=94.25\text{ rad/s}$, $\omega_1=70.69\text{ rad/s}$
- $P_c-P_s=m(94.25^2-70.69^2)(0.12\text{ m})=466.34,m\text{ N}$
- $T=\dfrac{60(15{,}000)}{2\pi(900)}=159.15\text{ N}\cdot\text{m}$
- $159.15=4(0.25)(466.34,m)(0.15\text{ m})=69.95,m\implies\boxed{m=2.28\text{ kg}}$[^4]
- $l=\dfrac{\pi}{3}(150\text{ mm})=\boxed{157.1\text{ mm}}$
- $b=\dfrac{466.34(2.275)}{157.1(0.1)}=\boxed{67.5\text{ mm}}$

## 4. Traps

1. **Default to uniform wear.** Uniform pressure applies only to a new, flat clutch and overestimates worn torque capacity.
2. **Peak pressure is at inner radius $r_2$.** Under uniform wear ($pr=C$), using $C/r_1$ instead of $C/r_2$ underestimates $p_{\max}$ by $r_1/r_2$.
3. **Subscript swap against Statics.** Khurmi sets $r_1$ outer and $r_2$ inner; Hibbeler Statics reverses them ($R_2$ outer, $R_1$ inner). Check which radius is larger before substituting.
4. **Contact pairs $n$ vs. disc count.** Single plate lined on both sides has $n=2$ ($N_p=1$ only if one face is active); multiple disc has $n=n_1+n_2-1$. Round fractional $n$ up to the next even integer, then recompute actual $W'$ and pressures.
5. **Wearing faces vs. contact pairs.** A stack with $n$ pairs has $2n$ individual wearing surfaces, not $n$.
6. **Average vs. maximum pressure limit.** Check whether the allowable pressure given is $p_{\text{av}}=W/[\pi(r_1^2-r_2^2)]$ or $p_{\max}=W/[2\pi r_2(r_1-r_2)]$.
7. **Cone semi-angle $\alpha$.** Divide any included cone angle (such as $25^\circ$) by 2 to get $\alpha=12.5^\circ$.
8. **Cone engaging vs. steady force.** The $0.25\mu\cos\alpha$ friction term enters only $W_e$; steady running uses $W=W_n\sin\alpha$. Free release requires $\tan\alpha>\mu$.
9. **Centrifugal radii $r$ vs. $R$.** Use shoe CG radius $r$ in $P_c$ and $P_s$, and inside drum radius $R$ in $T$ and $l=\theta R$ ($r<R$).
10. **Jaw clutch rotation and engagement.** Square jaws drive both ways (engage at rest); spiral jaws drive one way only and can engage at low speed.

[^1]: Khurmi prints $W=9011\text{ N}$ from intermediate rounding.

[^2]: Khurmi prints $10.227\text{ kW}$ using rounded $T_{\text{worn}}=62\text{ N}\cdot\text{m}$.

[^3]: Khurmi prints $W_n=8640\text{ N}$ and $W_e=2290\text{ N}$.

[^4]: Khurmi prints $m=2.27\text{ kg}$ and $b=67.4\text{ mm}$.
