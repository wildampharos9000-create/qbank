---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-applications-of-higher-order-odes
board-subject: MESL
tags:
  - differential-equations
  - applications-of-higher-order-odes
  - reviewer
---

# Applications of Higher-Order ODEs - Reviewer

> [!abstract] What this lesson asks for
> - Solve free undamped and damped spring-mass IVPs (SI and US customary), including amplitude-phase form, $\zeta$, $T_d$, and $\delta_{\text{log}}$.
> - Compute undamped beats, pure resonance envelopes, damped steady-state amplitude $R_{\text{ss}}$, phase lag $\phi$, and practical resonance $\omega_r$.
> - Solve series (KVL) and parallel (KCL) RLC ODEs, AC impedance, electrical resonance, and electromechanical analogies.
> - Integrate $EI y^{(4)}=w(x)$ with beam boundary conditions and compute Euler critical buckling loads $P_{\text{cr}}$.
> - Find small-angle natural frequency and period for simple, physical, and torsional pendulums.

Full treatment, derivations and every worked step: [[Applications of Higher-Order ODEs]].

## 1. Terms

- **Static equilibrium cancellation:** Hanging mass $m$ stretches a vertical spring by $\ell=mg/k$; measuring $y(t)$ downward from equilibrium cancels $mg-k\ell=0$.
- **Simple harmonic motion (SHM):** Undamped free oscillation ($y''+\omega_0^2 y=0$) with constant amplitude $R$ and natural period $T_0=2\pi/\omega_0$.
- **Critical damping ($\gamma_c$) and damping ratio ($\zeta$):** $\gamma_c=2\sqrt{mk}$ sets $\gamma^2-4mk=0$; $\zeta=\gamma/\gamma_c$ classifies free damped motion:
  - **Overdamped ($\zeta>1$):** Two negative real roots; slow return to rest, crosses $y=0$ at most once.
  - **Critically damped ($\zeta=1$):** Repeated root $r=-\omega_0$; fastest non-oscillatory return, crosses $y=0$ at most once.
  - **Underdamped ($0<\zeta<1$):** Complex roots $-\zeta\omega_0\pm i\omega_d$; decaying oscillation inside $\pm R e^{-\zeta\omega_0 t}$.
- **Quasi-period ($T_d$) and logarithmic decrement ($\delta_{\text{log}}$):** $T_d=2\pi/\omega_d$ is the time between consecutive peaks; $\delta_{\text{log}}=\ln(y_0/y_1)$ measures per-cycle decay.
- **Transient vs. steady-state response:** In $y=y_c+y_p$ with $\gamma>0$, $y_c(t)\to 0$ exponentially while $y_p(t)$ persists at the forcing frequency $\omega_1$.
- **Beats and pure resonance:** For undamped forced motion, $\omega_1\approx\omega_0$ gives a pulsing beat envelope; $\omega_1=\omega_0$ gives linear growth $t\sin\omega_0 t$.
- **Dynamic magnification ($M$) and practical resonance:** $M(r)=R_{\text{ss}}/(F_0/k)$; a peak above $1$ occurs at $\omega_r$ only when $0<\zeta<1/\sqrt{2}$.
- **Electromechanical analogies:** Force-voltage maps $(m,\gamma,k,y,y',f)$ to $(L,R,1/C,q,i,E)$ in series RLC; force-current maps them to $(C,1/R,1/L,\int v,dt,v,I_S)$ in parallel RLC.
- **Euler-Bernoulli beam and buckling BVP:** $EI y^{(4)}=w(x)$ uses four end boundary conditions ($EI$ is flexural rigidity); Euler buckling $EI y''+Py=0$ yields $P_{\text{cr}}$ as its lowest eigenvalue.
- **Physical pendulum:** A rigid body pivoted at $O$ oscillates at small angles like a simple pendulum of equivalent length $l_{\text{eq}}=I_O/(md)=d+k_G^2/d$.

## 2. Formulas

### Mechanical vibrations (free and forced)

![[aho-01-spring-mass-equilibrium.webp|420]]
*Vertical spring-mass geometry ($L_0$, static stretch $\ell$, displacement $y(t)$). Kohler & Johnson Sec. 3.6, Figs. 3.7-3.9.*

$$m y''+\gamma y'+k y=f(t),\quad k=\frac{W}{\ell},\quad \omega_0=\sqrt{\frac{k}{m}}=\sqrt{\frac{g}{\ell}},\quad T_0=\frac{2\pi}{\omega_0}=\frac{1}{f_0}$$

Units: $m$ ($\text{kg}$, $\text{slug}=W/32$ in US); $k$ ($\text{N/m}$, $\text{lb/ft}$); $\gamma$ ($\text{N}\cdot\text{s/m}$, $\text{lb}\cdot\text{s/ft}$); $\omega_0$ ($\text{rad/s}$); $T_0$ ($\text{s}$). SHM amplitude-phase: $y=R\cos(\omega_0 t-\delta)$, $R=\sqrt{c_1^2+c_2^2}$, $\cos\delta=c_1/R$, $\sin\delta=c_2/R$.

![[aho-02-free-damping-regimes.webp|420]]
*Free vibration trajectories for $\omega_0=5\ \text{rad/s}$ across all four damping regimes.*

$$\gamma_c=2\sqrt{mk},\quad \zeta=\frac{\gamma}{\gamma_c},\quad \omega_d=\omega_0\sqrt{1-\zeta^2},\quad T_d=\frac{2\pi}{\omega_d},\quad \delta_{\text{log}}=\frac{1}{n}\ln\frac{y_0}{y_n}=\frac{2\pi\zeta}{\sqrt{1-\zeta^2}}$$

Inverting $\delta_{\text{log}}$: $\zeta=\delta_{\text{log}}/\sqrt{4\pi^2+\delta_{\text{log}}^2}$. Undamped forced ($y''+\omega_0^2 y=F\cos\omega_1 t$, $F=F_0/m$, zero IC): beats $y=\dfrac{F}{2\bar{\omega}\beta}\sin(\beta t)\sin(\bar{\omega} t)$ with $\bar{\omega}=(\omega_1+\omega_0)/2$, $\beta=(\omega_1-\omega_0)/2$, $T_{\text{beat}}=\pi/|\beta|$; pure resonance ($\omega_1=\omega_0$) gives $y=\dfrac{F}{2\omega_0}t\sin\omega_0 t$.

![[aho-04-magnification-curves.webp|420]]
*Dynamic magnification factor $M(r)$ with peaks for $\zeta<1/\sqrt{2}$ (left) and phase lag $\phi(r)$ (right).*

$$M(r)=\frac{R_{\text{ss}}}{F_0/k}=\frac{1}{\sqrt{(1-r^2)^2+(2\zeta r)^2}},\quad \tan\phi=\frac{2\zeta r}{1-r^2},\quad r=\frac{\omega_1}{\omega_0}$$

$$\omega_r=\omega_0\sqrt{1-2\zeta^2};;(0<\zeta<1/\sqrt{2}),\quad M_{\max}=\frac{1}{2\zeta\sqrt{1-\zeta^2}},\quad M(1)=\frac{1}{2\zeta}$$

> [!tip] Quick fact When $0<\zeta<1/\sqrt{2}$, $\omega_r<\omega_d<\omega_0$. At $r=1$, $\phi=90^\circ$ for every $\zeta>0$.

### RLC circuits

![[aho-05-rlc-and-analogy.webp|420]]
*Series RLC loop (KVL) and parallel RLC node (KCL). Kohler & Johnson Sec. 3.10, Figs. 3.18-3.19.*

$$L q''+R q'+\frac{1}{C}q=E(t);;(i=q'),\qquad C v''+\frac{1}{R}v'+\frac{1}{L}v=I_S'(t)$$

$$\omega_0=\frac{1}{\sqrt{LC}},\quad R_{c,\text{ser}}=2\sqrt{\frac{L}{C}},\quad R_{c,\text{par}}=\frac{1}{2}\sqrt{\frac{L}{C}},\quad Z=\sqrt{R^2+\left(\omega L-\frac{1}{\omega C}\right)^2}$$

AC steady-state series current: $I_{\max}=E_0/Z$, $\tan\phi=(\omega L-1/(\omega C))/R$. At $\omega=\omega_0$, $Z=R$ and $I_{\text{res}}=E_0/R$. Units: $L$ ($\text{H}$), $R$ ($\Omega$), $C$ ($\text{F}$), $q$ ($\text{C}$), $i$ ($\text{A}$), $E,v$ ($\text{V}$).

### Structural mechanics and pendulums

![[aho-06-beam-and-buckling-bvp.webp|420]]
*Cantilever elastic curve (a) and pinned-pinned column buckling modes $n=1,2,3$ (b).*

$$EI y^{(4)}=w(x),\quad EI y'''=-V(x),\quad EI y''=-M(x);;(y,w\text{ downward})$$

Beam BCs: fixed ($y=y'=0$), pinned ($y=y''=0$), free tip ($y''=y'''=0$).

$$P_{\text{cr}}=\frac{\pi^2 E I_{\min}}{(KL)^2},\qquad \sigma_{\text{cr}}=\frac{P_{\text{cr}}}{A}=\frac{\pi^2 E}{(KL/r_g)^2},\qquad r_g=\sqrt{\frac{I_{\min}}{A}}$$

Effective-length factors $K$: pinned-pinned $1.0$, fixed-fixed $0.5$, fixed-pinned $0.7$, fixed-free $2.0$ (valid for $\sigma_{\text{cr}}<\sigma_y$).

![[aho-07-pendulum-linearization.webp|420]]
*Simple/physical pendulum geometry (a) and linearized vs. nonlinear swings at $15^\circ$ and $60^\circ$ (b).*

$$\text{Simple: }T_0=2\pi\sqrt{\frac{l}{g}};\qquad \text{Physical: }l_{\text{eq}}=\frac{I_O}{md}=d+\frac{k_G^2}{d},;;T_0=2\pi\sqrt{\frac{l_{\text{eq}}}{g}};\qquad \text{Torsional: }T_0=2\pi\sqrt{\frac{I}{\kappa}}$$

## 3. Worked answers

**1. Free undamped and underdamped spring-mass (US customary)**

- Given: $W=8\ \text{lb}$, $\ell=6\ \text{in.}=0.5\ \text{ft}$, $y(0)=3\ \text{in.}=0.25\ \text{ft}$, $y'(0)=0$, $g=32\ \text{ft/s}^2$.
- $m=8/32=0.25\ \text{slug}$; $k=8/0.5=16\ \text{lb/ft}$; $\omega_0=\sqrt{16/0.25}=8\ \text{rad/s}$; $T_0=2\pi/8=0.7854\ \text{s}$.
- Undamped ($\gamma=0$): $c_1=0.25\ \text{ft}$, $c_2=0\implies\boxed{y(t)=0.25\cos(8t)\ \text{ft},;T_0=0.7854\ \text{s}}$.
- Add $\gamma=1\ \text{lb}\cdot\text{s/ft}$: $\gamma_c=2\sqrt{(0.25)(16)}=4\ \text{lb}\cdot\text{s/ft}$; $\zeta=0.25$; $r=-2\pm 2\sqrt{15},i$ ($\omega_d=7.746\ \text{rad/s}$).
- $T_d=\dfrac{2\pi}{2\sqrt{15}}=0.8112\ \text{s}$; $\delta_{\text{log}}=\dfrac{2\pi(0.25)}{\sqrt{1-0.25^2}}=1.622$; $c_1=0.25\ \text{ft}$, $c_2=\dfrac{1}{4\sqrt{15}}\ \text{ft}$.
- $\boxed{y(t)=\dfrac{1}{4}e^{-2t}!\left[\cos(2\sqrt{15},t)+\dfrac{1}{\sqrt{15}}\sin(2\sqrt{15},t)\right]\text{ft},;T_d=0.8112\ \text{s},;\delta_{\text{log}}=1.622}$.

**2. Critically damped equilibrium-crossing check**

- Given: $m=2\ \text{kg}$, $k=50\ \text{N/m}$, $y(0)=0.12\ \text{m}$, $y'(0)=-1.0\ \text{m/s}$.
- $\gamma_c=2\sqrt{(2)(50)}=20\ \text{N}\cdot\text{s/m}$; $\omega_0=5\ \text{rad/s}$; $y(t)=(c_1+c_2 t)e^{-5t}$.
- $c_1=0.12\ \text{m}$; $c_2-5(0.12)=-1.0\implies c_2=-0.40\ \text{m/s}$.
- Zero crossing: $0.12-0.40 t_0=0\implies t_0=0.30\ \text{s}$; peak at $y'=0\implies t_{\min}=0.50\ \text{s}$, $y(0.50)=-0.08 e^{-2.5}=-6.57\ \text{mm}$.
- $\boxed{y(t)=(0.12-0.40 t)e^{-5t}\ \text{m},;t_0=0.30\ \text{s},;y_{\min}=-6.57\ \text{mm}}$.

**3. Damped forced steady-state and practical resonance**

- Given: $m=25\ \text{kg}$, $k=10{,}000\ \text{N/m}$, $\gamma=200\ \text{N}\cdot\text{s/m}$, $f(t)=120\cos(18t)\ \text{N}$.
- $\omega_0=\sqrt{10{,}000/25}=20.0\ \text{rad/s}$; $\gamma_c=1{,}000\ \text{N}\cdot\text{s/m}$; $\zeta=0.200$; $r=18/20=0.90$; $y_{\text{st}}=12.0\ \text{mm}$.
- $M(0.90)=[(1-0.90^2)^2+(0.36)^2]^{-1/2}=2.4566$; $R_{\text{ss}}=(12.0\ \text{mm})(2.4566)=29.48\ \text{mm}$; $\phi=\arctan(0.36/0.19)=62.18^\circ$.
- Since $\zeta<0.7071$: $\omega_r=20.0\sqrt{1-2(0.200)^2}=19.18\ \text{rad/s}$; $M_{\max}=[2(0.200)\sqrt{0.96}]^{-1}=2.5516$; $R_{\max}=30.62\ \text{mm}$.
- $\boxed{R_{\text{ss}}=29.48\ \text{mm},;\phi=62.18^\circ;;\omega_r=19.18\ \text{rad/s},;R_{\max}=30.62\ \text{mm}}$.

**4. Series RLC transient and AC steady-state**

- Given: $L=0.5\ \text{H}$, $R=20\ \Omega$, $C=1/250\ \text{F}$, $q(0)=i(0)=0$.
- *(a)* DC $100\ \text{V}$: $q''+40 q'+500 q=200\implies r=-20\pm 10i$, $q_p=0.40\ \text{C}$, $c_1=-0.40\ \text{C}$, $c_2=-0.80\ \text{C}$.
- $R_c=2\sqrt{0.5/(1/250)}=22.36\ \Omega$; $i(t)=q'(t)=20 e^{-20t}\sin(10t)\ \text{A}$.
- *(b)* AC $100\cos(30t)\ \text{V}$: $X_L=15.0\ \Omega$, $X_C=8.333\ \Omega$, $Z=\sqrt{20^2+6.667^2}=21.08\ \Omega$, $I_{\max}=4.743\ \text{A}$, $\phi=18.43^\circ$.
- Resonance: $\omega_0=1/\sqrt{LC}=22.36\ \text{rad/s}$, $I_{\text{res}}=100/20=5.00\ \text{A}$.
- $\boxed{\text{(a) }i(t)=20 e^{-20t}\sin(10t)\ \text{A};\quad\text{(b) }I_{\max}=4.743\ \text{A},;\phi=18.43^\circ,;I_{\text{res}}=5.00\ \text{A}}$.

**5. Cantilever beam deflection and Euler column buckling**

- *(a)* Cantilever: $L=3.0\ \text{m}$, $E=200\ \text{GPa}$, $I=4.5\times10^{-5}\ \text{m}^4$, $w_0=6.0\ \text{kN/m}$.
- $EI=9.00\times10^6\ \text{N}\cdot\text{m}^2$; $V(0)=w_0 L=18.0\ \text{kN}$; $M(0)=-\frac{1}{2}w_0 L^2=-27.0\ \text{kN}\cdot\text{m}$.
- $\theta(L)=\dfrac{w_0 L^3}{6EI}=0.00300\ \text{rad}$; $y(L)=\dfrac{w_0 L^4}{8EI}=6.75\ \text{mm}$.
- *(b)* Solid steel column: $d=60\ \text{mm}$, $L=4.0\ \text{m}$, $E=200\ \text{GPa}$, $\sigma_y=250\ \text{MPa}$; $I=6.3617\times10^{-7}\ \text{m}^4$, $A=2.8274\times10^{-3}\ \text{m}^2$.
- Pinned-pinned ($K=1.0$): $P_{\text{cr}}=\pi^2 EI/L^2=78.48\ \text{kN}$ ($\sigma_{\text{cr}}=27.76\ \text{MPa}<\sigma_y$); fixed-free ($K=2.0$): $19.62\ \text{kN}$; fixed-fixed ($K=0.5$): $313.94\ \text{kN}$ ($111.03\ \text{MPa}$).
- $\boxed{\text{(a) }y_{\max}=6.75\ \text{mm},;\theta(L)=0.00300\ \text{rad};\quad\text{(b) P-P: }78.48\ \text{kN},;\text{F-Free: }19.62\ \text{kN},;\text{F-Fix: }313.94\ \text{kN}}$.

**6. Simple and slender-rod physical pendulum**

- Given: $l=L=1.2\ \text{m}$, $g=9.81\ \text{m/s}^2$, $\theta(0)=10^\circ=0.1745\ \text{rad}$, $\theta'(0)=0$.
- Simple: $\omega_0=\sqrt{9.81/1.2}=2.859\ \text{rad/s}$; $T_0=2\pi/2.859=2.198\ \text{s}$.
- Uniform rod pivoted at one end ($I_O=\frac{1}{3}mL^2$, $d=L/2$): $l_{\text{eq}}=\frac{2}{3}L=0.800\ \text{m}$; $T_{\text{rod}}=2\pi\sqrt{0.800/9.81}=1.794\ \text{s}$.
- $\boxed{\text{Simple: }T_0=2.198\ \text{s},;\theta=0.1745\cos(2.859 t)\ \text{rad};\quad\text{Rod: }l_{\text{eq}}=0.800\ \text{m},;T_{\text{rod}}=1.794\ \text{s}}$.

## 4. Traps

- **Weight used as mass in US units:** Pounds are force; divide by $g=32\ \text{ft/s}^2$ for slugs ($8\ \text{lb}\to 0.25\ \text{slug}$).
- **Mixing inches and feet:** Convert $\ell$, $y(0)$, and $k$ to feet ($\text{lb/ft}$) before pairing with slugs.
- **Keeping $+mg$ in a vertical spring ODE:** Measuring $y(t)$ from static equilibrium already cancels $mg-k\ell=0$.
- **Assuming $\zeta\ge 1$ never crosses zero:** Critically damped and overdamped systems can cross $y=0$ once if initial velocity pushes strongly enough toward equilibrium.
- **Confusing $\omega_0$, $\omega_d$, and $\omega_r$:** Always check $\omega_r<\omega_d<\omega_0$; practical resonance exists only when $\zeta<1/\sqrt{2}\approx 0.7071$.
- **Using $F_0$ directly in the monic forced ODE:** Divide by $m$ ($F=F_0/m$), or use $y_{\text{st}}=F_0/k$ in $R_{\text{ss}}=y_{\text{st}}M(r)$.
- **Mapping $C$ to stiffness $k$:** In $Lq''+Rq'+(1/C)q=E(t)$, stiffness corresponds to $1/C$, not $C$.
- **Mixing series and parallel RLC damping limits:** Undamped means $R\to 0$ in series RLC, but $R\to\infty$ in parallel RLC.
- **Reporting charge $q(t)$ when current $i(t)$ is asked:** Differentiate $q(t)$ to get $i(t)=q'(t)$.
- **Wrong free-tip beam BCs:** A cantilever free tip has $y''(L)=0$ and $y'''(L)=0$, never $y(L)=0$ or $y'(L)=0$.
- **Using $I_{\max}$ or forgetting $K^2$ in buckling:** Columns buckle about $I_{\min}$, and $P_{\text{cr}}=\pi^2 E I_{\min}/(KL)^2$ squares $K$.
- **Degrees in pendulum ODEs or $I_G$ instead of $I_O$:** Convert $\theta_0$ to radians, and use $I_O=I_G+md^2$ about pivot $O$.
