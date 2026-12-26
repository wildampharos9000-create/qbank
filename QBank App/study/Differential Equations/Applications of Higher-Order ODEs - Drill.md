---
type: drill-set
generated: drill_to_md
drill: de-applications-of-higher-order-odes
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Applications of Higher-Order ODEs"
companion: "[[Applications of Higher-Order ODEs - Reviewer]]"
tags:
  - drill
---
# Applications of Higher-Order ODEs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Applications of Higher-Order ODEs - Reviewer]].

## Formulas from memory

> [!question]- AHOF1. Undamped natural frequency $\omega_0$, natural period $T_0$, and amplitude-phase form for a vertical spring-mass system
> $$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{\frac{g}{\ell}}, \qquad T_0 = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac{m}{k}}, \qquad y(t) = R\cos(\omega_0 t - \delta)$$ with $k = W/\ell$, $R = \sqrt{c_1^2 + c_2^2}$, $\cos\delta = c_1/R$, and $\sin\delta = c_2/R$.

> [!question]- AHOF2. Free damped spring-mass ODE, critical damping coefficient $\gamma_c$, and damping ratio $\zeta$
> $$m y'' + \gamma y' + k y = 0, \qquad \gamma_c = 2\sqrt{mk} = 2m\omega_0, \qquad \zeta = \frac{\gamma}{\gamma_c} = \frac{\gamma}{2\sqrt{mk}}$$ Overdamped if $\zeta > 1$, critically damped if $\zeta = 1$, and underdamped if $0 < \zeta < 1$.

> [!question]- AHOF3. Damped circular frequency $\omega_d$ and quasi-period $T_d$ for an underdamped oscillator ($0 < \zeta < 1$)
> $$\omega_d = \frac{\sqrt{4mk - \gamma^2}}{2m} = \omega_0\sqrt{1 - \zeta^2}, \qquad T_d = \frac{2\pi}{\omega_d} = \frac{T_0}{\sqrt{1 - \zeta^2}}$$ with $\omega_d < \omega_0$ and $T_d > T_0$.

> [!question]- AHOF4. Logarithmic decrement $\delta_{\text{log}}$ over $n$ cycles and its inverse formula for the damping ratio $\zeta$
> $$\delta_{\text{log}} = \frac{1}{n}\ln\left(\frac{y_0}{y_n}\right) = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}}, \qquad \zeta = \frac{\delta_{\text{log}}}{\sqrt{4\pi^2 + \delta_{\text{log}}^2}}$$

> [!question]- AHOF5. Undamped forced beats solution ($y(0) = y'(0) = 0$), beat period $T_{\text{beat}}$, and pure resonance solution ($\omega_1 = \omega_0$)
> Beats ($\omega_1 \neq \omega_0$): $$y(t) = \frac{F}{2\bar{\omega}\beta}\sin(\beta t)\sin(\bar{\omega} t), \qquad T_{\text{beat}} = \frac{\pi}{|\beta|} = \frac{2\pi}{|\omega_1 - \omega_0|}$$ with $F = F_0/m$, $\bar{\omega} = (\omega_1+\omega_0)/2$, $\beta = (\omega_1-\omega_0)/2$. Pure resonance ($\omega_1 = \omega_0$): $$y(t) = \frac{F}{2\omega_0} t \sin(\omega_0 t)$$

> [!question]- AHOF6. Damped forced steady-state amplitude $R_{\text{ss}}$, dynamic magnification factor $M(r)$, and phase lag $\phi$
> $$R_{\text{ss}} = \frac{F_0}{k}\,M(r), \qquad M(r) = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \tan\phi = \frac{2\zeta r}{1 - r^2}$$ where $r = \omega_1/\omega_0$ and $y_{\text{st}} = F_0/k$.

> [!question]- AHOF7. Practical resonance frequency $\omega_r$, existence condition on $\zeta$, and peak magnification factor $M_{\max}$
> $$\omega_r = \omega_0\sqrt{1 - 2\zeta^2}, \qquad M_{\max} = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}$$ Exists only for $0 < \zeta < \dfrac{1}{\sqrt{2}} \approx 0.7071$; otherwise $M(r)$ decreases monotonically from $M(0) = 1$.

> [!question]- AHOF8. Series RLC circuit ODE (KVL) in charge $q(t)$ and current $i(t)$, resonant frequency $\omega_0$, and critical resistance $R_c$
> $$L q'' + R q' + \frac{1}{C} q = E(t), \qquad L i'' + R i' + \frac{1}{C} i = E'(t)$$ $$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad R_c = 2\sqrt{\frac{L}{C}}, \qquad \zeta = \frac{R}{2}\sqrt{\frac{C}{L}}$$

> [!question]- AHOF9. Series RLC AC steady-state impedance $Z$, current amplitude $I_{\max}$, and phase lag $\phi$ for $E(t) = E_0\cos(\omega t)$
> $$Z = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}, \qquad I_{\max} = \frac{E_0}{Z}, \qquad \tan\phi = \frac{\omega L - 1/(\omega C)}{R}$$ where $X_L = \omega L$ and $X_C = 1/(\omega C)$.

> [!question]- AHOF10. Parallel RLC circuit ODE (KCL) in node voltage $v(t)$, parallel critical resistance $R_{c,\text{par}}$, and damping ratio $\zeta_{\text{par}}$
> $$C v'' + \frac{1}{R} v' + \frac{1}{L} v = I_S'(t), \qquad R_{c,\text{par}} = \frac{1}{2}\sqrt{\frac{L}{C}}, \qquad \zeta_{\text{par}} = \frac{1}{2R}\sqrt{\frac{L}{C}}$$

> [!question]- AHOF11. Euler-Bernoulli beam equation ($y, w$ downward positive) and Euler critical buckling load $P_{\text{cr}}$ and stress $\sigma_{\text{cr}}$
> $$EI y^{(4)} = w(x) \quad (EI y'' = -M(x),\; EI y''' = -V(x))$$ $$P_{\text{cr}} = \frac{\pi^2 E I_{\min}}{(KL)^2}, \qquad \sigma_{\text{cr}} = \frac{\pi^2 E}{(KL/r_g)^2}$$ with $K \in \{1.0,\, 0.5,\, 0.7,\, 2.0\}$ and $r_g = \sqrt{I/A}$.

> [!question]- AHOF12. Small-angle natural frequency and period for a simple pendulum, physical pendulum, and torsional pendulum
> Simple: $\omega_0 = \sqrt{g/l}$, $T_0 = 2\pi\sqrt{l/g}$. Physical: $\omega_0 = \sqrt{mgd/I_O}$, $T_0 = 2\pi\sqrt{l_{\text{eq}}/g}$ with $l_{\text{eq}} = I_O/(md) = d + k_G^2/d$. Torsional: $\omega_0 = \sqrt{\kappa/I}$, $T_0 = 2\pi\sqrt{I/\kappa}$.


## Problems with fresh numbers

### AHOP1

A 2.0 kg mass is attached to an undamped spring with stiffness $k = 400$ N/m. At $t = 0$, the mass is pulled downward $12$ cm from static equilibrium and released with a downward velocity of $150$ cm/s.

> [!question]- Part 1. Find the natural circular frequency $\omega_0$ (in rad/s) and natural period $T_0$ (in s).
> **Hint**
>
> $\omega_0 = \sqrt{k/m}$ and $T_0 = 2\pi/\omega_0$.
>
> **Work**
>
> $\omega_0 = \sqrt{400/2.0} = 14.142\text{ rad/s}$, $T_0 = 2\pi/14.142 = 0.4443\text{ s}$.
>
> **Answer:** $w_0 = 14.142$ rad/s; $T_0 = 0.4443$ s

> [!question]- Part 2. Find the maximum downward displacement $R$ (in cm) and the first positive time $t_{\max}$ (in s) at which it occurs.
> **Hint**
>
> Set $c_1 = y_0$, $c_2 = v_0/\omega_0$, $R = \sqrt{c_1^2 + c_2^2}$, and $\delta = \arctan(c_2/c_1)$ in Quadrant I; peak occurs at $\omega_0 t_{\max} = \delta$.
>
> **Work**
>
> $c_1 = 12\text{ cm}$, $c_2 = 150/14.142 = 10.607\text{ cm}$, $R = \sqrt{12^2 + 10.607^2} = 16.02\text{ cm}$, $\delta = \arctan(10.607/12) = 0.7238\text{ rad}$, $t_{\max} = 0.7238/14.142 = 0.0512\text{ s}$.
>
> **Answer:** $R = 16.02$ cm; $t_max = 0.05118$ s

### AHOP2

A block weighing 12 lb stretches a vertical spring 8 in. beyond its natural length and is connected to a viscous damper with $\gamma = 4.0$ lb·s/ft. Use $g = 32\text{ ft/s}^2$.

> [!question]- Part 1. Find the critical damping coefficient $\gamma_c$ (in lb·s/ft) and the damping ratio $\zeta$.
> **Hint**
>
> Convert $m = W/32$ (slugs), $\ell = \ell_{\text{in}}/12$ (ft), $k = W/\ell$ (lb/ft), then $\gamma_c = 2\sqrt{mk}$ and $\zeta = \gamma/\gamma_c$.
>
> **Work**
>
> $m = 12/32 = 0.3750\text{ slug}$, $k = 12/(8/12) = 18.00\text{ lb/ft}$, $\gamma_c = 2\sqrt{(0.3750)(18.00)} = 5.196\text{ lb}\cdot\text{s/ft}$, $\zeta = 4.0/5.196 = 0.7698$.
>
> **Answer:** $gamma_c = 5.196$ lb*s/ft; $zeta = 0.7698$

> [!question]- Part 2. Find the damped frequency $\omega_d$ (in rad/s), quasi-period $T_d$ (in s), and logarithmic decrement $\delta_{\text{log}}$.
> **Hint**
>
> $\omega_0 = \sqrt{k/m}$, $\omega_d = \omega_0\sqrt{1-\zeta^2}$, $T_d = 2\pi/\omega_d$, and $\delta_{\text{log}} = 2\pi\zeta/\sqrt{1-\zeta^2}$.
>
> **Work**
>
> $\omega_0 = 6.928\text{ rad/s}$, $\omega_d = 6.928\sqrt{1 - 0.7698^2} = 4.422\text{ rad/s}$, $T_d = 2\pi/4.422 = 1.4208\text{ s}$, $\delta_{\text{log}} = 7.578$.
>
> **Answer:** $w_d = 4.422$ rad/s; $T_d = 1.4208$ s; $delta_log = 7.578$

### AHOP3

A 2.5 kg instrument carriage is mounted on a spring of stiffness $k = 160.0$ N/m and fitted with a critical damper ($\gamma = \gamma_c$). It starts at $y(0) = 0.20$ m and is struck toward equilibrium with initial velocity $y'(0) = -2.2$ m/s.

> [!question]- Part 1. Find the critical damping coefficient $\gamma_c$ (in N·s/m) and the coefficient $c_2$ (in m/s) in $y(t) = (c_1 + c_2 t)e^{-\omega_0 t}$.
> **Hint**
>
> $\gamma_c = 2\sqrt{mk} = 2m\omega_0$, $c_1 = y(0)$, and $y'(0) = c_2 - \omega_0 c_1$ gives $c_2 = y'(0) + \omega_0 y(0)$.
>
> **Work**
>
> $\omega_0 = \sqrt{160.0/2.5} = 8\text{ rad/s}$, $\gamma_c = 2(2.5)(8) = 40.00\text{ N}\cdot\text{s/m}$, $c_2 = -2.2 + (8)(0.20) = -0.600\text{ m/s}$.
>
> **Answer:** $gamma_c = 40.00$ N*s/m; $c_2 = -0.6000$ m/s

> [!question]- Part 2. Find the equilibrium crossing time $t_0$ (in s) and the peak overshoot $y(t_{\min})$ (in mm, negative).
> **Hint**
>
> Set $c_1 + c_2 t_0 = 0$ for $t_0 = -c_1/c_2$; setting $y'(t) = 0$ gives $t_{\min} = t_0 + 1/\omega_0$.
>
> **Work**
>
> $t_0 = -0.20/(-0.600) = 0.3333\text{ s}$, $t_{\min} = 0.3333 + 1/8 = 0.4583\text{ s}$, $y(t_{\min}) = (0.20 + (-0.600)(0.4583))e^{-(8)(0.4583)} = -1.92\text{ mm}$.
>
> **Answer:** $t_0 = 0.3333$ s; $y_min = -1.917$ mm

### AHOP4

A rotating machine of mass $m = 20$ kg rests on mounts with total stiffness $k = 18,000$ N/m and viscous damping $\gamma = 240.0$ N·s/m. An unbalanced rotor applies a vertical harmonic force $f(t) = 120\cos(24.0 t)$ N.

> [!question]- Part 1. Find the steady-state vibration amplitude $R_{\text{ss}}$ (in mm) and phase lag $\phi$ (in degrees).
> **Hint**
>
> Compute $\omega_0 = \sqrt{k/m}$, $\zeta = \gamma/(2\sqrt{mk})$, $r = \omega_1/\omega_0$, $M(r) = 1/\sqrt{(1-r^2)^2 + (2\zeta r)^2}$, $R_{\text{ss}} = (F_0/k)M(r)$, and $\phi = \arctan(2\zeta r/(1-r^2))$.
>
> **Work**
>
> $\omega_0 = 30\text{ rad/s}$, $\zeta = 0.20$, $r = 0.80$, $y_{\text{st}} = 6.67\text{ mm}$, $M = 2.0761$, $R_{\text{ss}} = 13.84\text{ mm}$, $\phi = 41.63^\circ$.
>
> **Answer:** $R_ss = 13.84$ mm; $phi = 41.63$ deg

> [!question]- Part 2. Find the practical resonance frequency $\omega_r$ (in rad/s) and the peak steady-state amplitude $R_{\max}$ (in mm).
> **Hint**
>
> Since $\zeta < 1/\sqrt{2}$, $\omega_r = \omega_0\sqrt{1 - 2\zeta^2}$ and $M_{\max} = 1/(2\zeta\sqrt{1 - \zeta^2})$.
>
> **Work**
>
> $\omega_r = 30\sqrt{1 - 2(0.20)^2} = 28.77\text{ rad/s}$, $M_{\max} = 2.5516$, $R_{\max} = (6.67)(2.5516) = 17.01\text{ mm}$.
>
> **Answer:** $w_r = 28.77$ rad/s; $R_max = 17.01$ mm

### AHOP5

A series RLC circuit has $L = 0.4$ H, $R = 20$ $\Omega$, and $C = 5000$ $\mu\text{F}$, driven by an AC voltage source $E(t) = 100\cos(30 t)$ V.

> [!question]- Part 1. Find the critical resistance $R_c$ (in $\Omega$) and the electrical resonant frequency $\omega_0$ (in rad/s).
> **Hint**
>
> Convert $C$ to farads ($\times 10^{-6}$), then $R_c = 2\sqrt{L/C}$ and $\omega_0 = 1/\sqrt{LC}$.
>
> **Work**
>
> $R_c = 2\sqrt{0.4/(5000\times 10^{-6})} = 17.89\ \Omega$, $\omega_0 = 1/\sqrt{(0.4)(5000\times 10^{-6})} = 22.36\text{ rad/s}$.
>
> **Answer:** $R_c = 17.89$ ohm; $w_0 = 22.36$ rad/s

> [!question]- Part 2. Find the net reactance $X = X_L - X_C$ (in $\Omega$), impedance $Z$ (in $\Omega$), and steady-state current amplitude $I_{\max}$ (in A).
> **Hint**
>
> $X_L = \omega L$, $X_C = 1/(\omega C)$, $Z = \sqrt{R^2 + X^2}$, and $I_{\max} = E_0/Z$.
>
> **Work**
>
> $X_L = 12.00\ \Omega$, $X_C = 6.67\ \Omega$, $X = 5.33\ \Omega$, $Z = \sqrt{20^2 + (5.33)^2} = 20.70\ \Omega$, $I_{\max} = 100/20.70 = 4.831\text{ A}$.
>
> **Answer:** $X = 5.333$ ohm; $Z = 20.70$ ohm; $I_max = 4.831$ A

### AHOP6

A cantilever beam of length $L = 3.0$ m is fixed at $x = 0$ and free at $x = L$. It has $E = 70$ GPa, $I = 4.0 \times 10^{-5}\text{ m}^4$, and carries a uniform downward load $w_0 = 7.0$ kN/m. Take $y(x)$ downward positive in $EI y^{(4)} = w_0$.

> [!question]- Part 1. Find the wall shear $V(0)$ (in kN) and wall bending moment $M(0)$ (in kN·m, negative for hogging).
> **Hint**
>
> Integrating $EI y^{(4)} = w_0$ with $y''(L) = y'''(L) = 0$ gives $V(0) = w_0 L$ and $M(0) = -\frac{1}{2}w_0 L^2$.
>
> **Work**
>
> $V(0) = (7.0)(3.0) = 21.00\text{ kN}$, $M(0) = -0.5(7.0)(3.0)^2 = -31.50\text{ kN}\cdot\text{m}$.
>
> **Answer:** $V(0) = 21.00$ kN; $M(0) = -31.50$ kN*m

> [!question]- Part 2. Find the free-tip slope $\theta(L)$ (in rad) and maximum tip deflection $y(L)$ (in mm).
> **Hint**
>
> $EI = E I$ in $\text{N}\cdot\text{m}^2$, $\theta(L) = w_0 L^3/(6EI)$, and $y(L) = w_0 L^4/(8EI)$.
>
> **Work**
>
> $EI = 2,800,000\text{ N}\cdot\text{m}^2$, $\theta(L) = (7.0\times 10^3)(3.0)^3/(6\,EI) = 0.01125\text{ rad}$, $y(L) = (7.0\times 10^3)(3.0)^4/(8\,EI) = 25.31\text{ mm}$.
>
> **Answer:** $theta(L) = 0.01125$ rad; $y(L) = 25.31$ mm

### AHOP7

A solid circular column of diameter $d = 40$ mm, length $L = 3.0$ m, and Young's modulus $E = 200$ GPa ($\sigma_y = 250$ MPa) has an end-support effective-length factor $K = 2.0$.

> [!question]- Part 1. Find the effective slenderness ratio $L_e / r_g$.
> **Hint**
>
> For a solid circular section, $r_g = d/4$ and $L_e = KL$.
>
> **Work**
>
> $r_g = 40/4 = 10.00\text{ mm}$, $L_e = (2.0)(3.0) = 6.00\text{ m}$, $L_e/r_g = 6.00\times 1000/10.00 = 600.0$.
>
> **Answer:** $L_e/r_g = 600.0$

> [!question]- Part 2. Find the Euler critical buckling load $P_{\text{cr}}$ (in kN) and critical buckling stress $\sigma_{\text{cr}}$ (in MPa).
> **Hint**
>
> $I = \pi d^4/64$, $A = \pi d^2/4$, $P_{\text{cr}} = \pi^2 EI/(KL)^2$, and $\sigma_{\text{cr}} = P_{\text{cr}}/A$.
>
> **Work**
>
> $P_{\text{cr}} = \pi^2(200\times 10^9)(\pi d^4/64)/(6.00)^2 = 6.89\text{ kN}$, $\sigma_{\text{cr}} = P_{\text{cr}}/A = 5.48\text{ MPa}$.
>
> **Answer:** $P_cr = 6.890$ kN; $sigma_cr = 5.483$ MPa

### AHOP8

A uniform slender rod of length $L = 2.25$ m is pivoted at one end and released from rest at a small angle $\theta(0) = 7^\circ$ from the downward vertical. Use $g = 9.81\text{ m/s}^2$ (for a rod pivoted at one end, $I_O = \frac{1}{3}mL^2$ and $d = L/2$).

> [!question]- Part 1. Find the equivalent simple-pendulum length $l_{\text{eq}}$ (in m) and the small-angle natural frequency $\omega_{\text{rod}}$ (in rad/s).
> **Hint**
>
> $l_{\text{eq}} = I_O/(md) = \frac{2}{3}L$ and $\omega_{\text{rod}} = \sqrt{g/l_{\text{eq}}}$.
>
> **Work**
>
> $l_{\text{eq}} = \frac{2}{3}(2.25) = 1.500\text{ m}$, $\omega_{\text{rod}} = \sqrt{9.81/1.500} = 2.557\text{ rad/s}$.
>
> **Answer:** $l_eq = 1.500$ m; $w_rod = 2.557$ rad/s

> [!question]- Part 2. Find the small-angle period $T_{\text{rod}}$ (in s) and the initial amplitude $\theta_0$ (in rad).
> **Hint**
>
> $T_{\text{rod}} = 2\pi/\omega_{\text{rod}}$ and $\theta_0 = \theta_{\text{deg}}\cdot(\pi/180)$.
>
> **Work**
>
> $T_{\text{rod}} = 2\pi/2.557 = 2.457\text{ s}$, $\theta_0 = 7(\pi/180) = 0.1222\text{ rad}$.
>
> **Answer:** $T_rod = 2.457$ s; $theta_0 = 0.1222$ rad


## Terms

> [!question]- AHOT1. Static equilibrium cancellation
> When a hanging mass $m$ stretches a vertical spring by $\ell = mg/k$ and displacement $y(t)$ is measured from that equilibrium position, the constant weight $mg$ and static spring pull $k\ell$ cancel out ($mg - k\ell = 0$), leaving $m y'' + ky = 0$.

> [!question]- AHOT2. Simple harmonic motion (SHM)
> Free undamped oscillation governed by $y'' + \omega_0^2 y = 0$, executing pure sinusoidal motion $y(t) = R\cos(\omega_0 t - \delta)$ with constant amplitude $R$ and natural period $T_0 = 2\pi/\omega_0$.

> [!question]- AHOT3. Critical damping coefficient ($\gamma_c$) and damping ratio ($\zeta$)
> $\gamma_c = 2\sqrt{mk}$ is the exact damping that makes the discriminant $\gamma^2 - 4mk = 0$, separating oscillatory from non-oscillatory decay; $\zeta = \gamma/\gamma_c$ is the dimensionless ratio that classifies the regime.

> [!question]- AHOT4. Quasi-period ($T_d$) and logarithmic decrement ($\delta_{\text{log}}$)
> $T_d = 2\pi/\omega_d$ is the constant time between consecutive positive peaks of an underdamped oscillation; $\delta_{\text{log}} = \ln(y_0/y_1)$ measures the per-cycle exponential decay of peak amplitude.

> [!question]- AHOT5. Transient response vs. steady-state response
> In a damped forced system ($y = y_c + y_p$, $\gamma > 0$), the transient response $y_c(t)$ depends on initial conditions and decays to zero exponentially, while the steady-state response $y_p(t)$ persists at the forcing frequency $\omega_1$.

> [!question]- AHOT6. Beats vs. pure resonance
> In an undamped forced oscillator, beats occur when $\omega_1$ is close to $\omega_0$ (producing a slowly pulsing amplitude envelope), whereas pure resonance occurs at $\omega_1 = \omega_0$ (producing linear unbounded growth $t\sin(\omega_0 t)$).

> [!question]- AHOT7. Dynamic magnification factor ($M(r)$) and practical resonance
> $M(r) = R_{\text{ss}}/(F_0/k)$ is the ratio of steady-state dynamic amplitude to static deflection; practical resonance is the finite amplitude peak at $\omega_r = \omega_0\sqrt{1 - 2\zeta^2}$ that exists only when $0 < \zeta < 1/\sqrt{2}$.

> [!question]- AHOT8. Force-voltage vs. force-current electromechanical analogies
> Force-voltage maps $(m, \gamma, k, y, y', f)$ to $(L, R, 1/C, q, i, E)$ in a series RLC loop; force-current maps them to $(C, 1/R, 1/L, \int v\,dt, v, I_S)$ in a parallel RLC node.

> [!question]- AHOT9. Flexural rigidity ($EI$) and Euler-Bernoulli elastic curve
> $EI$ is the product of Young's modulus $E$ and cross-sectional area moment of inertia $I$ measuring bending stiffness; the elastic curve $y(x)$ is the deflected shape of the beam's neutral axis governed by $EI y^{(4)} = w(x)$.

> [!question]- AHOT10. Equivalent length ($l_{\text{eq}}$) and center of oscillation
> For a physical pendulum pivoted at $O$, $l_{\text{eq}} = I_O/(md) = d + k_G^2/d$ is the length of a simple pendulum having the same small-angle period; the point at distance $l_{\text{eq}}$ from $O$ is the center of oscillation.


## Theory check

> [!question]- AHOC1. Why does gravity ($mg$) disappear from the vertical spring-mass ODE, and how does this let you find $\omega_0$ without knowing $m$ or $k$?
> At static equilibrium $mg = k\ell$, so measuring $y(t)$ from equilibrium cancels $mg - k\ell = 0$ from Newton's second law. Because $k/m = (mg/\ell)/m = g/\ell$, knowing only the static stretch $\ell$ gives $\omega_0 = \sqrt{g/\ell}$ directly.

> [!question]- AHOC2. Can an overdamped ($\zeta > 1$) or critically damped ($\zeta = 1$) free system ever cross equilibrium $y = 0$?
> Yes, at most once. If the initial velocity is directed strongly enough toward equilibrium (for example, $v_0/y_0 < -\omega_0$ in critical damping), $c_1$ and $c_2$ have opposite signs and the mass overshoots $y = 0$ once before decaying monotonically back to zero.

> [!question]- AHOC3. How are $\omega_r$, $\omega_d$, and $\omega_0$ ordered for a lightly damped oscillator, and what happens to the magnification curve when $\zeta \ge 1/\sqrt{2}$?
> For $0 < \zeta < 1/\sqrt{2}$, the strict ordering is $\omega_r < \omega_d < \omega_0$. When $\zeta \ge 1/\sqrt{2} \approx 0.7071$, no resonant peak exists at all and $M(r)$ decreases monotonically from $M(0) = 1$.

> [!question]- AHOC4. What are the steady-state phase lag $\phi$ and magnification factor $M(r)$ at $r = 1$ ($\omega_1 = \omega_0$), and what happens as $r \gg 1$?
> At $r = 1$, $\phi = 90^\circ$ ($\pi/2\text{ rad}$) for every $\zeta > 0$ and $M(1) = 1/(2\zeta)$. As $r \gg 1$, $M(r) \approx 1/r^2 \to 0$ and $\phi \to 180^\circ$, which is the basis of vibration isolation mounts.

> [!question]- AHOC5. How does the resistor's damping limit reverse between a series RLC circuit and a parallel RLC circuit?
> In series RLC ($L q'' + R q' + q/C = E$), damping is proportional to $R$, so shorting the resistor ($R \to 0$) removes damping. In parallel RLC ($C v'' + (1/R)v' + v/L = I_S'$), damping is proportional to $1/R$, so opening the resistor ($R \to \infty$) removes damping.

> [!question]- AHOC6. What are the four boundary conditions for a cantilever beam fixed at $x = 0$ and free at $x = L$, and why is $y'(L) = 0$ wrong?
> Fixed end at $x = 0$: $y(0) = 0$ and $y'(0) = 0$. Free tip at $x = L$: $y''(L) = 0$ (zero moment) and $y'''(L) = 0$ (zero shear). Setting $y'(L) = 0$ is wrong because the free tip deflects and rotates freely with a nonzero slope.

> [!question]- AHOC7. Why is Euler column buckling an eigenvalue problem, which moment of inertia governs $P_{\text{cr}}$, and when is Euler's formula invalid?
> The homogeneous BVP $EI y'' + Py = 0$ with $y(0) = y(L) = 0$ has only the trivial straight solution except at discrete eigenvalues $P_n = n^2\pi^2 EI/L^2$, with $n = 1$ giving $P_{\text{cr}}$. A column always buckles about its weakest axis ($I_{\min}$), and Euler's formula is invalid if $\sigma_{\text{cr}} \ge \sigma_y$ (inelastic yielding).

> [!question]- AHOC8. Why is $l_{\text{eq}}$ always greater than $d$ for a physical pendulum, and how does small-angle linearization compare to the exact nonlinear period at large release angles?
> Because $l_{\text{eq}} = d + k_G^2/d$ and $k_G^2/d > 0$ for any extended rigid body, the center of oscillation always lies farther from the pivot than the center of mass $G$. Small-angle linearization ($\sin\theta \approx \theta$) underpredicts the true period at large angles (about $0.19\%$ low at $10^\circ$ and $6.82\%$ low at $60^\circ$).
