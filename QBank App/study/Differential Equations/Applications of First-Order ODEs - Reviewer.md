---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-applications-of-first-order-odes
board-subject: MESL
tags:
  - differential-equations
  - applications-of-first-order-odes
  - reviewer
---

# Applications of First-Order ODEs - Reviewer

> [!abstract] What this lesson asks for
> - Find orthogonal and isogonal trajectories (Cartesian) and orthogonal trajectories (polar) after eliminating $C$.
> - Solve exponential growth, decay, half-life, continuous compounding, and power-law growth problems.
> - Apply Newton's law of cooling or heating for single-stage, two-stage, and variable-ambient cases.
> - Set up constant- and variable-volume mixing tanks, reaction kinetics, and logistic or Gompertz models.
> - Solve linear/quadratic drag, escape velocity via $v,dv/dr$, and hanging-cable equations.
> - Compute draining times for cylindrical, conical, and spherical tanks with Torricelli's law ($C_d=0.6$).
> - Solve series RL and RC circuits for DC transients, variable $R(t)$, and sinusoidal AC forcing.

Full treatment, derivations, and all 11 worked examples: [[Applications of First-Order ODEs]].

## 1. Terms

- **Orthogonal trajectories:** Two curve families intersecting at $90^\circ$ ($m_1 m_2 = -1$ Cartesian; $\tan\psi_1\tan\psi_2 = -1$ polar).
- **Isogonal trajectories:** Two curve families intersecting at a constant angle $\alpha \neq 90^\circ$.
- **Half-life ($\tau$) and doubling time ($t_d$):** Constant time for an exponential quantity to halve ($k<0$) or double ($k>0$).
- **Newton's law of cooling or heating:** $dT/dt$ is proportional to the excess temperature $T - T_m(t)$.
- **Well-stirred control volume:** Mixing assumption giving uniform tank concentration $c(t) = Q(t)/V(t)$.
- **Carrying capacity ($P^*$):** Stable upper equilibrium of logistic growth; peak growth rate occurs at $P^*/2$.
- **Terminal velocity ($v_T$):** Asymptotic speed where fluid drag balances weight $mg$ or thrust $F$.
- **Escape velocity ($v_{\text{esc}}$):** Minimum surface launch speed (no drag) to reach $v \to 0$ as $r \to \infty$.
- **Catenary vs. parabola:** Uniform self-weight per arc length forms a catenary ($y=a\cosh(x/a)$); uniform horizontal load forms a parabola.
- **Discharge coefficient ($C_d$):** Actual-to-ideal orifice flow ratio ($1.0$ ideal; $0.6$ sharp-edged orifice).
- **Time constant ($\tau$):** First-order DC decay scale ($\tau=L/R$ RL; $\tau=RC$ RC). Rising steps reach $63.2\%$, $95.0\%$, and $99.3\%$ at $1\tau$, $3\tau$, and $5\tau$.

## 2. Formulas

### Geometry: trajectories

![[afo-01-orthogonal-trajectories.webp|420]]
*Orthogonal pairs: radial lines vs. concentric circles, and parabolas vs. exponential curves. DE 2 Take-Home Day 15, items 21 and 75.*

Eliminate $C$ first to get $y'=f(x,y)$, then substitute:

- **Cartesian orthogonal:** $y' \to -1/y'$.
- **Cartesian isogonal ($\alpha$):** $\dfrac{dy}{dx} = \dfrac{f(x,y)+\tan\alpha}{1-f(x,y)\tan\alpha}$.
- **Polar orthogonal:** $\dfrac{dr}{d\theta} \to -r^2\dfrac{d\theta}{dr}$.

### Growth, decay, and thermal systems

![[afo-02-decay-and-cooling.webp|420]]
*Radioactive decay ($\tau=38\text{ h}$) and two-stage Newton cooling/warming thermometer. DE 2 Lecture Day 15, item 16; Take-Home item 3.*

- **Exponential:** $dQ/dt = kQ \implies Q(t)=Q_0e^{kt}$, $\tau=\dfrac{\ln 2}{|k|}$, and: $$\frac{Q(t)}{Q_0}=\left(\frac{Q_1}{Q_0}\right)^{t/t_1}, \qquad t_2=t_1\frac{\ln(Q_2/Q_0)}{\ln(Q_1/Q_0)}$$
- **Continuous compounding:** $P(t)=P_0e^{rt}$.
- **Power-law ($dP/dt=k\sqrt{P}$):** $2\sqrt{P}=kt+C$.
- **Newton's cooling/heating:** $dT/dt=k(T_m-T)$ ($k>0$). Constant $T_m$: $$T(t)=T_m+(T_0-T_m)e^{-kt}, \qquad \frac{T(t)-T_m}{T_0-T_m}=\left(\frac{T_1-T_m}{T_0-T_m}\right)^{t/t_1}$$ Drifting $T_m(t)$: solve $T'+kT=kT_m(t)$ with $\mu(t)=e^{kt}$.

### Mixing, kinetics, and bounded growth

![[afo-03-mixing-and-logistic.webp|420]]
*Variable-volume brine mixing curves $Q(t)$, $c(t)$ and Verhulst logistic S-curves ($P^*=1000$). DE 2 Lecture Day 15, item 20; Kohler & Johnson Sec. 2.8.*

- **Mixing ($Q$ solute mass, $V(t)=V_0+(r_i-r_o)t$, $c=Q/V$):** $$\frac{dQ}{dt}+\frac{r_o}{V(t)}Q=r_ic_i$$ Constant $V$: $\mu=e^{(r/V_0)t}$. Variable $V$: $\mu=V(t)^{r_o/(r_i-r_o)}$.
- **Second-order kinetics ($a\neq b$):** $X'=k(a-X)(b-X) \implies \dfrac{1}{a-b}\ln\left|\dfrac{b(a-X)}{a(b-X)}\right|=kt$.
- **Logistic:** $P'=r(1-P/P^*)P \implies P(t)=\dfrac{P^*}{1+\left(\frac{P^*-P_0}{P_0}\right)e^{-rt}}$, $H_{\max}=\dfrac{rP^*}{4}$.
- **Gompertz:** $P'=rP\ln(K/P) \implies P(t)=K\exp!\left(-e^{-rt}\ln\dfrac{K}{P_0}\right)$ (inflection at $K/e$).

### Mechanics: drag, escape velocity, and cables

![[afo-04-drag-and-catenary.webp|420]]
*Falling-body velocity under vacuum, linear drag, and quadratic drag ($v_T=40\text{ m/s}$), plus hanging-cable FBD. Kohler & Johnson Sec. 2.9.*

- **Linear drag ($F_d=kv$, $m=W/g$, $v_T=F/k$, from rest):** $$v(t)=v_T\bigl(1-e^{-kt/m}\bigr), \qquad x(t)=v_T\left[t-\frac{m}{k}\bigl(1-e^{-kt/m}\bigr)\right]$$
- **Quadratic drag ($F_d=\kappa v^2$, $v_T=\sqrt{mg/\kappa}$):** Downward from rest $v(t)=v_T\tanh(gt/v_T)$; upward max height $y_m=\dfrac{m}{2\kappa}\ln!\left(1+\dfrac{\kappa v_0^2}{mg}\right)$.
- **Escape velocity:** $v,dv/dr=-gR^2/r^2 \implies v_{\text{esc}}=\sqrt{2gR}$ (matching length units).
- **Catenary ($a=H/w$):** $y=a\cosh(x/a)$, $s=a\sinh(x/a)$, $T=wy$.

### Fluid mechanics: Torricelli's law

![[afo-05-torricelli-draining.webp|420]]
*Draining spherical tank geometry and depth curves for ideal ($C_d=1.0$) and sharp-edged ($C_d=0.6$) discharge. DE 2 Lecture Day 15, item 23.*

$$A_s(h)\frac{dh}{dt}=-C_d A_0\sqrt{2gh}, \qquad t=\frac{1}{C_d A_0\sqrt{2g}}\int_{h_2}^{h_1}\frac{A_s(h)}{\sqrt{h}},dh$$

| Tank geometry | $A_s(h)$ | Full-empty time ($h_1\to 0$) |
| :---- | :---- | :---- |
| Vertical cylinder ($R$) | $\pi R^2$ | $\dfrac{R^2}{C_d r_0^2}\sqrt{\dfrac{2h_1}{g}}$ |
| Inverted cone ($R,H$) | $\pi(Rh/H)^2$ | $\dfrac{2R^2}{5C_d r_0^2}\sqrt{\dfrac{2H}{g}}$ |
| Sphere ($R$, bottom orifice) | $\pi(2Rh-h^2)$ | $\dfrac{16R^{5/2}}{15C_d r_0^2\sqrt{g}}$ |

### Electrical systems: RL and RC circuits

![[afo-06-rl-rc-circuits.webp|420]]
*Series RL and RC Kirchhoff loops and normalized DC step responses at $1\tau$, $3\tau$, and $5\tau$.*

- **DC RL ($i(0)=0$, $\tau=L/R$):** $Li'+Ri=E \implies i(t)=\dfrac{E}{R}(1-e^{-t/\tau})$.
- **AC RL ($E=E_0\sin\omega t$, $i(0)=0$, $Z=\sqrt{R^2+(\omega L)^2}$):** $$i(t)=\frac{E_0}{Z^2}\bigl(R\sin\omega t-\omega L\cos\omega t+\omega L,e^{-Rt/L}\bigr)$$
- **DC RC ($q(0)=0$, $\tau=RC$):** $Rq'+q/C=E \implies q(t)=CE(1-e^{-t/\tau})$, $i(t)=\dfrac{E}{R}e^{-t/\tau}$.

## 3. Worked answers

**1. Orthogonal trajectories** *(DE 2 Take-Home Day 15, item 75)* Given: $y^2=2x+C$. $2yy'=2 \implies y'=1/y$ Orthogonal: $y'=-y \implies dy/y=-dx$ $\ln|y|=-x+C_1 \implies \boxed{y=Ke^{-x}}$

**2. Exponential decay and power-law growth** *(DE 2 Lecture Day 15, items 16, 12)* **(a)** $\tau=38\text{ h}$; $90\%$ dissipated ($Q/Q_0=0.10$). $t=38\text{ h}\cdot\dfrac{\ln 10}{\ln 2}=\boxed{126.23\text{ h}}$ *(key prints $126.5\text{ h}$ from $k\approx0.0182\text{ h}^{-1}$)* **(b)** $dP/dt=\sqrt{P}$, $P(0)=50{,}000$; find $P(20\text{ yr})$. $2\sqrt{P}=t+2\sqrt{50{,}000} \implies \sqrt{P(20)}=10+223.6068=233.6068$ $P(20)=(233.6068)^2=\boxed{54{,}572\text{ inhabitants}}$

**3. Two-stage Newton cooling** *(DE 2 Take-Home Day 15, item 3)* $T_0=70^\circ\text{F}$, $T_{m1}=15^\circ\text{F}$, $T(5\text{ min})=45^\circ\text{F}$; moved to $T_{m2}=70^\circ\text{F}$ at $t=10\text{ min}$. $e^{-5k}=(45-15)/(70-15)=6/11 \implies e^{-10k}=36/121$ $T(10)=15+55(36/121)=31.3636^\circ\text{F}$ $T(20)=70+(31.3636-70)(36/121)=\boxed{58.50^\circ\text{F}}$

**4. Variable-volume mixing** *(DE 2 Lecture Day 15, item 20)* $V_0=200\text{ L}$, $Q_0=0\text{ kg}$, $r_i=4\text{ L/min}$, $c_i=2\text{ kg/L}$, $r_o=3\text{ L/min}$; find $Q(30\text{ min})$. $V(t)=200+t\text{ L}$; $\mu(t)=(200+t)^3$ $\bigl[(200+t)^3Q\bigr]'=8(200+t)^3 \implies Q(t)=2(200+t)-2(200)^4/(200+t)^3$ $Q(30)=460-2(200)^4/(230)^3=\boxed{196.99\text{ kg}}$

**5. Linear drag and escape velocity** *(DE 2 Lecture Day 15, items 22, 26)* **(a)** $W=2150\text{ N}$, $F=110\text{ N}$, $F_d=6.7v\text{ N}$, $v(0)=0$; find $v(10\text{ s})$, $x(10\text{ s})$. $m=2150/9.81=219.164\text{ kg}$; $m/k=32.711\text{ s}$; $v_T=110/6.7=16.4179\text{ m/s}$ $v(10)=16.4179(1-e^{-10/32.711})=\boxed{4.32\text{ m/s}}$ $x(10)=16.4179[10-32.711(1-e^{-10/32.711})]=\boxed{22.72\text{ m}}$ **(b)** Moon $R_m=1080\text{ mi}$, $g_m=0.165(32.2\text{ ft/s}^2)$; find $v_{\text{esc}}$ ($\text{mi/s}$). $g_m=5.313/5280=1.00625\times10^{-3}\text{ mi/s}^2$ $v_{\text{esc}}=\sqrt{2(1.00625\times10^{-3})(1080)}=\boxed{1.47\text{ mi/s}}$

**6. Draining spherical tank** *(DE 2 Lecture Day 15, item 23)* $R=1.0\text{ m}$, $r_0=0.05\text{ m}$, $C_d=0.6$, $g=9.81\text{ m/s}^2$. $t_{\text{empty}}=\dfrac{16(1.0)^{5/2}}{15(0.6)(0.05)^2\sqrt{9.81}}=227.04\text{ s}=\boxed{3.78\text{ min}}$

**7. Series RL circuits** *(DE 2 Lecture Day 15, item 25; Take-Home item 16)* **(a)** DC RL: $R=10,\Omega$, $L=2\text{ H}$, $E=100\text{ V}$, $i(0)=0$; find $i(0.02\text{ s})$. $\tau=2/10=0.2\text{ s}$; $i(0.02)=10(1-e^{-0.02/0.2})=\boxed{0.952\text{ A}}$ **(b)** AC RL: $L=2\text{ H}$, $R=20,\Omega$, $E=100\sin(150t)\text{ V}$, $i(0)=0$; find $i(0.01\text{ s})$. $\omega L=300,\Omega$; $Z^2=90{,}400,\Omega^2$; $\omega t=1.5\text{ rad}$ $i(0.01)=\dfrac{100}{90{,}400}[20\sin(1.5)-300\cos(1.5)+300e^{-0.1}]=\boxed{0.299\text{ A}}$

## 4. Traps

- **Keeping $C$ in orthogonal trajectories:** Eliminate $C$ before substituting $y'\to -1/y'$.
- **Missing $r^2$ in polar orthogonality:** Use $dr/d\theta\to -r^2,d\theta/dr$, not $-d\theta/dr$.
- **Decayed vs. remaining fraction:** "90% dissipated" means $Q/Q_0=0.10$, not $0.90$.
- **Rounding $k$ midway:** Compute $t_2=t_1\ln(Q_2/Q_0)/\ln(Q_1/Q_0)$ in one calculator line.
- **Power-law worded as population:** Rate equal to $\sqrt{P}$ uses $2\sqrt{P}=t+C$, not $P_0e^{kt}$.
- **Raw vs. excess temperature:** Newton's law decays $T-T_m$; in two-stage transfers, reset $T_0$ and $T_m$ while keeping $k$ fixed.
- **Variable-volume mixing:** When $r_i\neq r_o$, $\mu(t)$ is a power of $V(t)$, not an exponential. Solve for mass $Q(t)$ before dividing by $V(t)$.
- **Weight $W$ used as mass $m$:** Divide $W$ (N or lbf) by $g$ in drag ODEs.
- **Mixing miles and feet in $v_{\text{esc}}$:** Convert $g$ to $\text{mi/s}^2$ (divide $\text{ft/s}^2$ by $5280$) or $R$ to feet.
- **Omitting $C_d=0.6$:** Many Philippine ME board draining-tank stems omit $C_d$ while keying the $C_d=0.6$ time ($5/3$ times ideal). Check ideal first.
- **Degrees vs. radians in AC circuits:** Set the calculator to **radians** for $\sin(\omega t)$ and convert $\mu\text{F}$ to $10^{-6}\text{ F}$.
