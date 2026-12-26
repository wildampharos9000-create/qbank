---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Work, energy, power & linear momentum"
drill: phys-work-energy-power-and-linear
board-subject: MESL
tags:
  - physics-for-engineers
  - work-energy-power
  - conservation-of-energy
  - impulse-momentum
  - collisions
  - rocket-propulsion
  - reviewer
---

# Work, Energy, Power, and Linear Momentum - Reviewer

> [!abstract] What this lesson asks for
> - Constant-force work, zero-work conditions, spring work, power, and efficiency across SI, CGS, and English units.
> - Kinetic energy, Work-Energy Theorem, conservative vs. non-conservative forces, $U(x)$ curves, and energy conservation.
> - Linear momentum ($\text{SI}$, $\text{lb}_m$, slug), Impulse-Momentum Theorem, and momentum conservation.
> - 1D collisions, restitution $e$, kinetic energy loss, drop-rebound, oblique bounce, and ballistic pendulum.
> - Center of mass (discrete and continuous) and variable-mass rocket propulsion.

Full treatment and derivations: [[Work, Energy, Power, and Linear Momentum]].

## 1. Terms

- **Work ($W$):** Scalar energy transfer from force acting through displacement. Positive for $0^\circ\le\theta<90^\circ$; zero for $\theta=90^\circ$ (normal force, centripetal force, horizontal carry) or $s=0$; negative for $90^\circ<\theta\le180^\circ$.
- **Power ($P$) and efficiency ($\eta$):** Time rate of doing work. $\eta=P_{\text{out}}/P_{\text{in}}=\text{AMA}/\text{IMA}\le1$ accounts for friction losses.
- **Kinetic energy ($K$):** Scalar motion energy proportional to $v^2$; doubling $v$ quadruples $K$ and braking distance.
- **Conservative force:** Path-independent work ($\oint\mathbf{F}\cdot d\mathbf{r}=0$), such as gravity and ideal springs. Friction and drag are non-conservative.
- **Potential energy ($U$) and equilibrium:** On a $U(x)$ curve, $K=E-U(x)\ge0$; turning points satisfy $U=E$. At $dU/dx=0$: $d^2U/dx^2>0$ is stable, $<0$ is unstable, $=0$ is neutral.
- **Linear momentum ($\mathbf{p}$) and impulse ($\mathbf{J}$):** $\mathbf{p}=m\mathbf{v}$ scales linearly with $v$. $\mathbf{J}=\int\mathbf{F},dt=\Delta\mathbf{p}$ equals the area under the $F(t)$ curve.
- **Coefficient of restitution ($e$):** Separation speed divided by approach speed along the line of impact ($0\le e\le1$).

| Collision type | $e$ | Momentum $\mathbf{P}$ | Kinetic energy $K$ | Behavior |
| :---- | :---- | :---- | :---- | :---- |
| Perfectly elastic | $1$ | Conserved | Conserved | Relative speed unchanged |
| Inelastic | $0<e<1$ | Conserved | Lost ($K_f<K_i$) | Losses to heat, sound, deformation |
| Completely inelastic | $0$ | Conserved | Max loss | Bodies stick ($v_{1f}=v_{2f}=V$) |

- **CM, CG, and centroid:** CM is mass-weighted average position; CG is where weight acts (equals CM in uniform $g$); centroid is the geometric center (equals CM in uniform density).
- **Ballistic pendulum:** Two stages. Momentum is conserved during impact; mechanical energy is conserved during the swing.

## 2. Formulas

Constants: $g=9.81\ \text{m/s}^2=32.174\ \text{ft/s}^2$, $g_c=32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$, $1\ \text{J}=10^7\ \text{erg}$, $1\ \text{ft}\cdot\text{lb}_f=1.3558\ \text{J}$, $1\ \text{Btu}=778\ \text{ft}\cdot\text{lb}_f=1.055\ \text{kJ}$, $1\ \text{kWh}=3600\ \text{kJ}$, $1\ \text{hp}=550\ \text{ft}\cdot\text{lb}_f/\text{s}=746\ \text{W}$, $1\ \text{MHP}=75\ \text{kg}_f\cdot\text{m/s}=0.736\ \text{kW}$.

### Work, springs, power, and efficiency

![[phys1-4-01-work-variable-force.png|420]]
*Left: $F\cos\theta$ along displacement $s$. Right: spring work as area under $F_{\text{ext}}(x)=kx$.*

$$W=\mathbf{F}\cdot\mathbf{s}=Fs\cos\theta,\qquad W=\int_{\mathbf{r}_1}^{\mathbf{r}2}\mathbf{F}\cdot d\mathbf{r}$$ $$F_s=-kx,\qquad W_s=\frac{1}{2}k(x_1^2-x_2^2),\qquad W{\text{ext}}=\frac{1}{2}k(x_2^2-x_1^2)$$ $$W_{\text{lift}}=mgh\ \text{(SI)},\quad \frac{mgh}{g_c}\ \text{(}\text{lb}_m\text{)},\qquad P_{\text{avg}}=\frac{W}{\Delta t},\quad P=\mathbf{F}\cdot\mathbf{v},\quad \eta=\frac{P_{\text{out}}}{P_{\text{in}}}$$

Accelerating incline: $F_{\text{tractive}}=ma+mg\sin\theta+F_d+F_{\text{rolling}}$. Units: $W$ in $\text{J}$, $\text{erg}$, or $\text{ft}\cdot\text{lb}_f$; $P$ in $\text{W}$, $\text{kW}$, $\text{hp}$, or $\text{MHP}$.

### Energy and conservation

![[phys1-4-02-energy-diagram.png|420]]
*Potential energy curve $U(x)$ with turning points $x_a, x_b$ and equilibrium points.*

$$K=\frac{1}{2}mv^2\ \text{(SI, slug)},\qquad K=\frac{mv^2}{2g_c}=\frac{W_gv^2}{2g}\ \text{(}\text{lb}_m\text{)}$$ $$W_{\text{net}}=K_2-K_1,\qquad U_g=mgy\ \text{(or }mgh/g_c\text{)},\qquad U_s=\frac{1}{2}kx^2,\qquad F_x=-\frac{dU}{dx}$$ $$K_1+U_1+W_{\text{nc}}=K_2+U_2$$

### Momentum, impulse, and collisions

![[phys1-4-03-impulse-force-time.png|420]]
*Impulse $J$ as area under $F(t)$, equal to $F_{\text{avg}}\Delta t$.*

$$\mathbf{p}=m\mathbf{v}\ \text{(SI, slug)},\quad \frac{m\mathbf{v}}{g_c}\ \text{(}\text{lb}_f\cdot\text{s}\text{)},\qquad \mathbf{F}_{\text{net}}=\frac{d\mathbf{p}}{dt}$$ $$\mathbf{J}=\int_{t_1}^{t_2}\mathbf{F}_{\text{net}},dt=\mathbf{F}_{\text{avg}}\Delta t=m(\mathbf{v}_f-\mathbf{v}i),\qquad \sum m_k\mathbf{v}{k,i}=\sum m_k\mathbf{v}_{k,f}$$ $$e=\frac{v_{2f}-v_{1f}}{v_{1i}-v_{2i}},\qquad \Delta K_{\text{lost}}=\frac{1}{2}\frac{m_1m_2}{m_1+m_2}(1-e^2)(v_{1i}-v_{2i})^2$$

Elastic hit on stationary $m_2$: $m_1=m_2$ gives $v_{1f}=0$; $m_1<m_2$ rebounds $m_1$; $m_1>m_2$ keeps both moving forward.

![[phys1-4-04-collisions-restitution.png|420]]
*Left: oblique bounce with angles $\beta, \theta$ from the surface. Right: two-stage ballistic pendulum.*

$$e=\sqrt{\frac{h_2}{h_1}},\quad h_n=e^{2(n-1)}h_1,\quad H_{\text{total}}=h_1\frac{1+e^2}{1-e^2},\quad e=\tan\theta\cot\beta,\quad v_b=\frac{m_b+M}{m_b}\sqrt{2gh}$$

### Center of mass and rocket propulsion

![[phys1-4-05-cm-and-rocket.png|420]]
*Left: CM of a non-uniform rod. Right: rocket exhaust momentum balance.*

$$\mathbf{r}_{\text{cm}}=\frac{\sum m_i\mathbf{r}i}{M}=\frac{1}{M}\int\mathbf{r},dm,\qquad \mathbf{P}{\text{tot}}=M\mathbf{v}_{\text{cm}},\qquad \sum\mathbf{F}_{\text{ext}}=M\mathbf{a}_{\text{cm}}$$ $$F_{\text{th}}=v_{\text{ex}}\left|\frac{dm}{dt}\right|,\qquad v_f-v_i=v_{\text{ex}}\ln\left(\frac{m_i}{m_f}\right)-gt_b,\qquad t_b=\frac{m_i-m_f}{|dm/dt|}$$

## 3. Worked answers

**1. Inclined pull and spring.** (a) $F=200\ \text{lb}_f$, $\theta=28^\circ$, $s=2.0\ \text{ft}$. (b) $k=1800\ \text{N/m}$, $x_1=0.040\ \text{m}$, $x_2=0.100\ \text{m}$.

- $W=200\cos28^\circ(2.0)=\boxed{353.2\ \text{ft}\cdot\text{lb}_f}$
- $W_{\text{SI}}=353.18(1.3558)=\boxed{478.8\ \text{J}}$ (unrounded $478.84\ \text{J}$)
- $W_{\text{ext}}=\frac{1}{2}(1800)(0.100^2-0.040^2)=\boxed{+7.56\ \text{J}}$, $W_s=\boxed{-7.56\ \text{J}}$

**2. Car power (1:10 slope).** $m=2000\ \text{kg}$, $v=25\ \text{m/s}$, $a=0.85\ \text{m/s}^2$, $F_d=0.30v^2$, $\eta=0.82$.

- $\sin\theta=1/\sqrt{101}=0.099504$
- $F_{\text{tractive}}=2000(0.85)+2000(9.81)(0.099504)+0.30(25^2)=\boxed{3840\ \text{N}}$
- $P_{\text{wheel}}=3839.76(25)=\boxed{96.0\ \text{kW}}$
- $P_{\text{engine}}=95.994/0.82=\boxed{117.1\ \text{kW}}=\boxed{156.9\ \text{hp}}$

**3. English KE and braking.** $m=490\ \text{lb}_m$, $W_g=490\ \text{lb}_f$, $v_1=6.0\ \text{mph}$, $\mu_k=0.28$.

- $v_1=6.0(5280/3600)=8.80\ \text{ft/s}$
- $K_1=490(8.80^2)/[2(32.174)]=\boxed{589.7\ \text{ft}\cdot\text{lb}_f}$
- $s=589.69/[0.28(490)]=\boxed{4.30\ \text{ft}}$

**4. Mass onto vertical spring.** $m=11.5\ \text{kg}$, $h=1.50\ \text{m}$, $k=3.6\ \text{kg}_f/\text{cm}$, $y=0.20\ \text{m}$.

- $k=3.6(9.81)(100)=3531.6\ \text{N/m}$
- $11.5(9.81)(1.70)=5.75v^2+0.5(3531.6)(0.20^2)\implies v=\boxed{4.59\ \text{m/s}}$
- $1765.8y_{\max}^2-112.815y_{\max}-169.223=0\implies y_{\max}=\boxed{0.343\ \text{m}}$

**5. Bat-ball impulse.** $m=0.145\ \text{kg}$, $v_{ix}=-38.0\ \text{m/s}$, $v_f=46.0\ \text{m/s}$ at $25^\circ$, $\Delta t=1.20\ \text{ms}$.

- $v_{fx}=+41.690\ \text{m/s}$, $v_{fy}=+19.440\ \text{m/s}$
- $J_x=0.145(41.690+38.0)=\boxed{+11.56\ \text{N}\cdot\text{s}}$, $J_y=0.145(19.440)=\boxed{+2.82\ \text{N}\cdot\text{s}}$
- $|\mathbf{J}|=\sqrt{11.555^2+2.819^2}=\boxed{11.89\ \text{N}\cdot\text{s}}$ at $\boxed{13.7^\circ}$
- $F_{\text{avg}}=11.894/(1.20\times10^{-3})=\boxed{9.91\ \text{kN}}$

**6. Direct 1D collision.** $m_1=4.0\ \text{kg}$, $v_{1i}=+6.0\ \text{m/s}$, $m_2=6.0\ \text{kg}$, $v_{2i}=-2.0\ \text{m/s}$, $e=0.75$.

- $P_{\text{tot}}=4(6)+6(-2)=+12.0\ \text{kg}\cdot\text{m/s}$
- $v_{2f}-v_{1f}=0.75(6+2)=6.0\ \text{m/s}$
- $10v_{1f}+36=12\implies v_{1f}=\boxed{-2.40\ \text{m/s}}$, $v_{2f}=\boxed{+3.60\ \text{m/s}}$
- $K_i=84.0\ \text{J}$, $K_f=50.4\ \text{J}$, $\Delta K_{\text{lost}}=\boxed{33.6\ \text{J}}$ ($\boxed{40.0\%}$)

**7. Ballistic pendulum and bounces.** (a) $m_b=0.012\ \text{kg}$, $M=2.40\ \text{kg}$, $h=0.22\ \text{m}$. (b) $h_1=4.00\ \text{m}$, $h_2=2.56\ \text{m}$, $\beta=35^\circ$.

- $V=\sqrt{2(9.81)(0.22)}=2.078\ \text{m/s}$, $v_b=(2.412/0.012)(2.0776)=\boxed{417.6\ \text{m/s}}$ ($\boxed{99.5\%}$ $K$ lost)
- $e=\sqrt{2.56/4.00}=\boxed{0.800}$, $h_3=0.800^2(2.56)=\boxed{1.64\ \text{m}}$
- $H_{\text{total}}=4.00(1.64/0.36)=\boxed{18.22\ \text{m}}$, $\theta=\arctan(0.800\tan35^\circ)=\boxed{29.3^\circ}$

**8. Rod CM and rocket burn.** (a) $\lambda=3+1.5x\ \text{kg/m}$, $L=2.0\ \text{m}$. (b) $m_i=2500\ \text{kg}$, $m_f=1000\ \text{kg}$, $|\dot{m}|=25\ \text{kg/s}$, $v_{\text{ex}}=2400\ \text{m/s}$.

- $M=9.00\ \text{kg}$, $x_{\text{cm}}=10.00/9.00=\boxed{1.111\ \text{m}}$
- $F_{\text{th}}=2400(25)=\boxed{60.0\ \text{kN}}$, $a_0=(60{,}000-24{,}525)/2500=\boxed{14.19\ \text{m/s}^2}$
- $t_b=1500/25=\boxed{60.0\ \text{s}}$, $v_f=2400\ln2.5-9.81(60)=\boxed{1610.5\ \text{m/s}}$

## 4. Traps

- **Missing $g_c$ in Capote:** Capote & Mandawe (p. 368) print $PE=mgh$ and $KE=\frac{1}{2}mV^2$ for $m$ in $\text{lb}_m$. Divide by $g_c=32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$ unless $m$ is in slugs.
- **Capote symbol collision and typos:** Uppercase $P$ denotes both power (pp. 368 to 369) and momentum (pp. 370 to 371); p. 370 prints `J = P x r = I r sin theta` and omits "times the time interval" in prose. Remember $\mathbf{H}=\mathbf{r}\times\mathbf{p}$ and $\mathbf{J}_{\text{ang}}=\mathbf{r}\times\mathbf{F}\Delta t$.
- **CGS vs. English work:** The erg ($10^{-7}\ \text{J}$) is CGS, not English ($\text{ft}\cdot\text{lb}_f$). Older `kg-m` choices mean $\text{kg}_f\cdot\text{m}=9.81\ \text{J}$.
- **Horsepower types:** $1\ \text{hp}=746\ \text{W}$ (English); $1\ \text{MHP}=736\ \text{W}$ (metric).
- **Spring work limits and sign:** Use $\frac{1}{2}k(x_2^2-x_1^2)$, never $\frac{1}{2}k(x_2-x_1)^2$. Work on the spring is positive; work by the spring is negative.
- **Vertical spring drop height:** Total drop is $h+y$, not $h$ alone.
- **Rebound impulse sign:** Reversing from $+v_i$ to $-v_f$ gives $|\Delta p|=m(v_f+v_i)$, not $m|v_f-v_i|$.
- **Oblique bounce angle:** Capote (p. 373) measures $\beta, \theta$ from the surface ($e=\tan\theta\cot\beta$). From the normal ($\alpha_i,\alpha_r$), use $e=\tan\alpha_i\cot\alpha_r$.
- **Ballistic pendulum:** Never equate $\frac{1}{2}m_bv_b^2$ to $(m_b+M)gh$. Conserve momentum first, then energy.
- **All-false collision MCQ:** Lesson 14, slide 118 prints four false choices; use the Section 1 table.
