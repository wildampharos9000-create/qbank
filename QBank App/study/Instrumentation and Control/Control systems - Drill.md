---
type: drill-set
generated: drill_to_md
drill: ctrl-control-systems
area: Power and Industrial Plant Engineering (PIPE)
subject: Instrumentation and Control
semester: 4th Year - 1st Semester
topic: "Control systems"
companion: "[[Control systems - Reviewer]]"
tags:
  - drill
---
# Control systems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Control systems - Reviewer]].

## Formulas from memory

> [!question]- CSF1. Linear scaling formulas for $4\text{ to }20\text{ mA}$ electronic and $3\text{ to }15\text{ psig}$ pneumatic transmitters over process span $[PV_{\min}, PV_{\max}]$
> $$I = 4 + 16\left(\frac{PV - PV_{\min}}{PV_{\max} - PV_{\min}}\right)\text{ (mA)}, \qquad P = 3 + 12\left(\frac{PV - PV_{\min}}{PV_{\max} - PV_{\min}}\right)\text{ (psig)}$$ with $12\text{ mA}$ and $9\text{ psig}$ at $50\%$ of span.

> [!question]- CSF2. Laplace ($s$-domain) electrical impedances $Z_R, Z_L, Z_C$ and the capacitor-output transfer function $V_C(s)/V_i(s)$ of a series $RLC$ circuit
> $$Z_R(s) = R, \quad Z_L(s) = sL, \quad Z_C(s) = \frac{1}{sC}, \qquad \frac{V_C(s)}{V_i(s)} = \frac{1}{LC s^2 + RC s + 1} = \frac{1/(LC)}{s^2 + (R/L)s + 1/(LC)}$$

> [!question]- CSF3. Transfer function $H(s)/Q_i(s)$, static gain $K$, and time constant $\tau$ of a first-order liquid-level hydraulic tank (area $A$, linear valve resistance $R_h$) and a lumped thermal system ($R_t, C_t$)
> $$\frac{H(s)}{Q_i(s)} = \frac{R_h}{R_h A s + 1} = \frac{K}{\tau s + 1}, \qquad K = R_h, \quad \tau = R_h A$$ For a lumped thermal lag, $\tau_t = R_t C_t = \dfrac{m c_p}{h_c A_s}$.

> [!question]- CSF4. Speed transfer function $\Omega(s)/E_a(s)$, motor gain $K_m$, and mechanical time constant $\tau_m$ of an armature-controlled DC servomotor with negligible inductance ($L_a \approx 0$)
> $$\frac{\Omega(s)}{E_a(s)} = \frac{K_t}{R_a J s + R_a B + K_t K_b} = \frac{K_m}{\tau_m s + 1}, \qquad K_m = \frac{K_t}{R_a B + K_t K_b}, \quad \tau_m = \frac{R_a J}{R_a B + K_t K_b}$$ with $K_t\ (\text{N}\cdot\text{m/A}) = K_b\ (\text{V}\cdot\text{s/rad})$ in SI units.

> [!question]- CSF5. Canonical closed-loop transfer function $T(s) = C(s)/R(s)$ for negative feedback and positive feedback
> $$T(s) = \frac{G(s)}{1 + G(s)H(s)} \text{ (negative feedback)}, \qquad T(s) = \frac{G(s)}{1 - G(s)H(s)} \text{ (positive feedback)}$$ The closed-loop characteristic equation is $1 \pm G(s)H(s) = 0$.

> [!question]- CSF6. Mason's Gain Formula for a signal-flow graph, including the graph determinant $\Delta$ and path cofactor $\Delta_k$
> $$T = \frac{1}{\Delta}\sum_{k=1}^{N} P_k \Delta_k, \qquad \Delta = 1 - \sum L_i + \sum L_i L_j - \sum L_i L_j L_k + \dots$$ where $L_i L_j$ sums products of nontouching loop pairs and $\Delta_k$ drops every loop term touching forward path $P_k$.

> [!question]- CSF7. First-order step response $c(t)$ for $G(s) = K/(\tau s + 1)$ and its $10\%\text{ to }90\%$ rise time $t_r$ and $\pm 5\%$ / $\pm 2\%$ settling times
> $$c(t) = K\left(1 - e^{-t/\tau}\right), \qquad t_r = \tau\ln 9 \approx 2.2\tau, \qquad t_s(5\%) = \tau\ln 20 \approx 3\tau, \qquad t_s(2\%) = \tau\ln 50 \approx 3.91\tau \approx 4\tau$$ At $t = \tau$, $c(\tau) = 0.632K$.

> [!question]- CSF8. Canonical second-order transfer function $T(s)$, attenuation $\sigma$, damped natural frequency $\omega_d$, and underdamped pole locations
> $$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}, \qquad \sigma = \zeta\omega_n, \quad \omega_d = \omega_n\sqrt{1 - \zeta^2}, \quad s_{1,2} = -\sigma \pm j\omega_d$$

> [!question]- CSF9. Peak time $t_p$, $0\%\text{ to }100\%$ rise time $t_r$, and $\pm 2\%$ / $\pm 5\%$ settling times for an underdamped canonical second-order system
> $$t_p = \frac{\pi}{\omega_d}, \qquad t_r = \frac{\pi - \beta}{\omega_d}\ (\beta = \cos^{-1}\zeta\text{ in rad}), \qquad t_s(2\%) \approx \frac{4}{\zeta\omega_n}, \qquad t_s(5\%) \approx \frac{3}{\zeta\omega_n}$$

> [!question]- CSF10. Percent overshoot $\%OS$ in terms of $\zeta$ and the inverse formula for $\zeta$ from $\%OS$
> $$\%OS = 100\exp\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right), \qquad \zeta = \frac{-\ln(\%OS/100)}{\sqrt{\pi^2 + [\ln(\%OS/100)]^2}}$$

> [!question]- CSF11. Static error constants ($K_p, K_v, K_a$) and steady-state error formulas for step $A u(t)$, ramp $A t$, and parabolic $\frac{1}{2}A t^2$ inputs (stable unity feedback)
> $$K_p = \lim_{s\to 0} G(s), \quad K_v = \lim_{s\to 0} sG(s), \quad K_a = \lim_{s\to 0} s^2 G(s)$$ $$e_{ss,\text{step}} = \frac{A}{1 + K_p}, \qquad e_{ss,\text{ramp}} = \frac{A}{K_v}, \qquad e_{ss,\text{para}} = \frac{A}{K_a}$$

> [!question]- CSF12. Closed-loop sensitivities $S_G^T$ and $S_H^T$, PID controller transfer function $G_{\text{PID}}(s)$, and proportional band $PB$
> $$S_G^T = \frac{1}{1 + GH}, \qquad S_H^T = -\frac{GH}{1 + GH}$$ $$G_{\text{PID}}(s) = K_p + \frac{K_i}{s} + K_d s = K_p\left(1 + \frac{1}{T_i s} + T_d s\right), \qquad PB = \frac{100\%}{K_p}$$


## Problems with fresh numbers

### CSP1

A translational mass-spring-damper system has mass $m = 2.5\text{ kg}$, viscous damping coefficient $b = 11.0\text{ N}\cdot\text{s/m}$, and spring stiffness $k = 36.0\text{ N/m}$, with zero initial conditions and transfer function $G(s) = X(s)/F(s) = 1/(m s^2 + b s + k)$.

> [!question]- Part 1. Find the DC gain $G(0)$ in $\text{m/N}$ and the undamped natural frequency $\omega_n$ in $\text{rad/s}$.
> **Hint**
>
> $G(0) = 1/k$ and $\omega_n = \sqrt{k/m}$.
>
> **Work**
>
> $G(0) = 1/36.0 = 0.028\text{ m/N}$; $\omega_n = \sqrt{ 36.0/2.5 } = 3.795\text{ rad/s}$.
>
> **Answer:** $G(0) = 0.02778$ m/N; $w_n = 3.795$ rad/s

> [!question]- Part 2. Find the damping ratio $\zeta$, the real part $\sigma_p$ of the closed-loop poles in $\text{rad/s}$, and the damped natural frequency $\omega_d$ in $\text{rad/s}$.
> **Hint**
>
> $\zeta = b/(2\sqrt{km})$, $\sigma_p = -\zeta\omega_n = -b/(2m)$, and $\omega_d = \omega_n\sqrt{1 - \zeta^2}$.
>
> **Work**
>
> $\zeta = 11.0/(2\sqrt{(36.0)(2.5)}) = 0.580$; $\sigma_p = -(0.580)(3.795) = -2.200\text{ rad/s}$; $\omega_d = (3.795)\sqrt{1 - 0.580^2} = 3.092\text{ rad/s}$.
>
> **Answer:** $zeta = 0.5798$; $Re(p) = -2.200$ rad/s; $w_d = 3.092$ rad/s

### CSP2

An armature-controlled DC servomotor has negligible armature inductance ($L_a \approx 0$), armature resistance $R_a = 4.0\ \Omega$, torque and back-emf constants $K_t = 0.7\text{ N}\cdot\text{m/A}$ ($K_b = 0.7\text{ V}\cdot\text{s/rad}$), rotor inertia $J = 0.030\text{ kg}\cdot\text{m}^2$, and viscous friction $B = 0.04\text{ N}\cdot\text{m}\cdot\text{s/rad}$. A step armature voltage $E_a = 48\text{ V}$ is applied with zero load torque.

> [!question]- Part 1. Find the motor gain $K_m$ in $\text{rad/(s}\cdot\text{V)}$ and the mechanical time constant $\tau_m$ in $\text{s}$.
> **Hint**
>
> $K_m = K_t / (R_a B + K_t K_b)$ and $\tau_m = R_a J / (R_a B + K_t K_b)$.
>
> **Work**
>
> $R_a B + K_t K_b = (4.0)(0.04) + (0.7)^2 = 0.6500$; $K_m = 0.7/0.6500 = 1.077\text{ rad/(s}\cdot\text{V)}$; $\tau_m = (4.0)(0.030)/0.6500 = 0.185\text{ s}$.
>
> **Answer:** $K_m = 1.077$ rad/(s*V); $tau_m = 0.1846$ s

> [!question]- Part 2. Find the steady-state shaft speed $\omega_{ss}$ in $\text{rad/s}$ and $N_{ss}$ in $\text{rpm}$.
> **Hint**
>
> $\omega_{ss} = K_m E_a$ and $N_{ss} = 60\omega_{ss}/(2\pi)$.
>
> **Work**
>
> $\omega_{ss} = (1.077)(48) = 51.69\text{ rad/s}$; $N_{ss} = 60(51.69)/(2\pi) = 493.6\text{ rpm}$.
>
> **Answer:** $w_ss = 51.69$ rad/s; $N_ss = 493.6$ rpm

### CSP3

A six-node signal-flow graph has two forward paths from input $x_1$ to output $x_6$: $P_1 = G_1 G_2 G_3$ (touching all three loops) and $P_2 = G_4$ (touching $L_1$ and $L_3$, but not $L_2$). The three negative feedback loops are $L_1 = -G_1 H_1$, $L_2 = -G_3 H_2$, and $L_3 = -G_1 G_2 G_3 H_3$, where $L_1$ and $L_2$ are the only nontouching loop pair. Given $G_1 = 4.5$, $G_2 = 1.5$, $G_3 = 5.5$, $G_4 = 2.0$, $H_1 = 0.50$, $H_2 = 0.30$, and $H_3 = 0.20$.

> [!question]- Part 1. Find the graph determinant $\Delta$ and the cofactor $\Delta_2$ of path $P_2$.
> **Hint**
>
> $\Delta = 1 - (L_1 + L_2 + L_3) + L_1 L_2$ and $\Delta_2 = 1 - L_2$.
>
> **Work**
>
> $L_1 = -2.250$, $L_2 = -1.650$, $L_3 = -7.425$; $\Delta = 1 - (-2.250 + -1.650 + -7.425) + (-2.250)(-1.650) = 16.038$; $\Delta_2 = 1 - (-1.650) = 2.650$.
>
> **Answer:** $Delta = 16.038$; $Delta_2 = 2.650$

> [!question]- Part 2. Apply Mason's Gain Formula to find the overall transfer gain $T = x_6 / x_1$.
> **Hint**
>
> $T = (P_1 \Delta_1 + P_2 \Delta_2)/\Delta$ with $\Delta_1 = 1$.
>
> **Work**
>
> $P_1 = 37.12$, $P_2 = 2.0$; $T = [(37.12)(1) + (2.0)(2.650)] / 16.038 = 2.645$.
>
> **Answer:** $T = 2.645$

### CSP4

A thermocouple inside a protective thermowell acts as a first-order lag with time constant $\tau = 6.0\text{ s}$. Initially at $T_0 = 30\ ^\circ\text{C}$, it is suddenly plunged into a flue-gas duct at $T_f = 290\ ^\circ\text{C}$.

> [!question]- Part 1. Find the indicated temperature $T(16.0\text{ s})$ in $^\circ\text{C}$ and the time $t_{\text{req}}$ in $\text{s}$ required to reach $225.0\ ^\circ\text{C}$.
> **Hint**
>
> $T(t) = T_0 + (T_f - T_0)(1 - e^{-t/\tau})$ and $t_{\text{req}} = -\tau\ln[1 - (T_{\text{target}} - T_0)/(T_f - T_0)]$.
>
> **Work**
>
> $T(16.0) = 30 + 260(1 - e^{-16.0/6.0 }) = 271.9\ ^\circ\text{C}$; $t_{\text{req}} = -6.0\ln(1 - 0.750) = 8.32\text{ s}$.
>
> **Answer:** $T(t_1) = 271.9$ degC; $t_req = 8.318$ s

> [!question]- Part 2. Find the exact $10\%\text{ to }90\%$ rise time $t_r$ and the exact $\pm 2\%$ settling time $t_s(2\%)$ in $\text{s}$.
> **Hint**
>
> $t_r = \tau\ln(9)$ and $t_s(2\%) = -\tau\ln(0.02)$.
>
> **Work**
>
> $t_r = (6.0)\ln(9) = 13.18\text{ s}$; $t_s(2\%) = -(6.0)\ln(0.02) = 23.47\text{ s}$.
>
> **Answer:** $t_r = 13.18$ s; $t_s(2%) = 23.47$ s

### CSP5

A canonical closed-loop second-order servomechanism has transfer function $T(s) = \dfrac{ 100 }{s^2 + 5s + 100 }$.

> [!question]- Part 1. Find the damping ratio $\zeta$ and the damped natural frequency $\omega_d$ in $\text{rad/s}$.
> **Hint**
>
> $\omega_n = \sqrt{a_0}$, $\sigma = a_1/2$, $\zeta = \sigma/\omega_n$, and $\omega_d = \omega_n\sqrt{1 - \zeta^2}$.
>
> **Work**
>
> $\omega_n = 10.00\text{ rad/s}$, $\sigma = 5/2 = 2.50\text{ s}^{-1}$, $\zeta = 2.50/10.00 = 0.250$, $\omega_d = 10.00\sqrt{1 - 0.250^2} = 9.682\text{ rad/s}$.
>
> **Answer:** $zeta = 0.2500$; $w_d = 9.682$ rad/s

> [!question]- Part 2. Find the peak time $t_p$ in $\text{s}$ and the percent overshoot $\%OS$.
> **Hint**
>
> $t_p = \pi/\omega_d$ and $\%OS = 100\exp(-\pi\zeta/\sqrt{1 - \zeta^2})$.
>
> **Work**
>
> $t_p = \pi/9.682 = 0.324\text{ s}$; $\%OS = 100\exp(-\pi(0.250)/\sqrt{1 - 0.250^2}) = 44.43\%$.
>
> **Answer:** $t_p = 0.3245$ s; $%OS = 44.43$ %

> [!question]- Part 3. Find the $0\%\text{ to }100\%$ rise time $t_r$ and the $\pm 2\%$ settling time $t_s(2\%)$ in $\text{s}$.
> **Hint**
>
> $\beta = \cos^{-1}(\zeta)$ in radians, $t_r = (\pi - \beta)/\omega_d$, and $t_s(2\%) = 4/\sigma$.
>
> **Work**
>
> $\beta = \cos^{-1}(0.250) = 1.3181\text{ rad}$; $t_r = (\pi - 1.3181)/9.682 = 0.188\text{ s}$; $t_s(2\%) = 4/2.50 = 1.600\text{ s}$.
>
> **Answer:** $t_r = 0.1883$ s; $t_s(2%) = 1.600$ s

### CSP6

A unity-feedback control system has open-loop transfer function $G(s) = \dfrac{K}{s(s + a)}$. Design $a$ and $K$ so the closed-loop unit-step response achieves percent overshoot $\%OS = 5\%$ and $\pm 2\%$ settling time $t_s(2\%) = 3.2\text{ s}$.

> [!question]- Part 1. Find the required damping ratio $\zeta$ and undamped natural frequency $\omega_n$ in $\text{rad/s}$.
> **Hint**
>
> $\zeta = -\ln(\%OS/100)/\sqrt{\pi^2 + [\ln(\%OS/100)]^2}$, $\sigma = 4/t_s(2\%)$, and $\omega_n = \sigma/\zeta$.
>
> **Work**
>
> $\ln(5/100) = -2.9957 \implies \zeta = 0.6901$; $\sigma = 4/3.2 = 1.250\text{ s}^{-1}$; $\omega_n = 1.250/0.6901 = 1.811\text{ rad/s}$.
>
> **Answer:** $zeta = 0.6901$; $w_n = 1.811$ rad/s

> [!question]- Part 2. Find the required open-loop parameter $a$ in $\text{s}^{-1}$ and gain $K$ in $\text{s}^{-2}$.
> **Hint**
>
> Closed-loop $T(s) = K/(s^2 + as + K)$, so $a = 2\zeta\omega_n = 2\sigma$ and $K = \omega_n^2$.
>
> **Work**
>
> $a = 2(1.250) = 2.50\text{ s}^{-1}$; $K = (1.811)^2 = 3.28\text{ s}^{-2}$.
>
> **Answer:** $a = 2.500$ s^-1; $K = 3.281$ s^-2

### CSP7

A negative-feedback control loop has nominal DC plant gain $G = 80$ and feedback sensor gain $H = 0.50$. During service, fouling causes the plant gain $G$ to drop by $10\%$.

> [!question]- Part 1. Find the nominal closed-loop gain $T_{\text{nom}}$, plant sensitivity $S_G^T$, and sensor sensitivity $S_H^T$.
> **Hint**
>
> $T_{\text{nom}} = G/(1 + GH)$, $S_G^T = 1/(1 + GH)$, and $S_H^T = -GH/(1 + GH)$.
>
> **Work**
>
> $GH = (80)(0.50) = 40.00$; $T_{\text{nom}} = 80/(1 + 40.00) = 1.951$; $S_G^T = 1/(1 + 40.00) = 0.0244$; $S_H^T = -40.00/(1 + 40.00) = -0.9756$.
>
> **Answer:** $T_nom = 1.951$; $S_G^T = 0.02439$; $S_H^T = -0.9756$

> [!question]- Part 2. Find the approximate percent change in $T$ from sensitivity and the exact percent change in $T$ caused by the $10\%$ drop in $G$.
> **Hint**
>
> $(\Delta T/T)_{\text{approx}} = S_G^T (\Delta G/G)$ and $(\Delta T/T)_{\text{exact}} = [(T_{\text{new}} - T_{\text{nom}})/T_{\text{nom}}] \times 100\%$.
>
> **Work**
>
> $(\Delta T/T)_{\text{approx}} = (0.0244)(-10\%) = -0.244\%$; $G_{\text{new}} = 72.00$, $T_{\text{new}} = 1.9459$, so $(\Delta T/T)_{\text{exact}} = -0.270\%$.
>
> **Answer:** $dT_approx = -0.2439$ %; $dT_exact = -0.2703$ %

### CSP8

A first-order thermal plant $G_p(s) = \dfrac{ 4.0 }{ 5.0s + 1 }$ is placed in a unity-feedback loop with a proportional-only controller $G_c(s) = K_p = 9.0$ and subjected to a unit-step setpoint change.

> [!question]- Part 1. Find the controller proportional band $PB$ in $\%$ and the steady-state offset $e_{ss}$.
> **Hint**
>
> $PB = 100\%/K_p$ and for Type 0 unity feedback, $e_{ss} = 1/(1 + K_p K_0)$.
>
> **Work**
>
> $PB = 100/9.0 = 11.1\%$; $K_p K_0 = 36.00$, so $e_{ss} = 1/(1 + 36.00) = 0.027$.
>
> **Answer:** $PB = 11.11$ %; $e_ss = 0.02703$

> [!question]- Part 2. Find the closed-loop time constant $\tau_{cl}$ in $\text{s}$ and the closed-loop pole location $s_{cl}$ in $\text{s}^{-1}$.
> **Hint**
>
> $T(s) = K_p K_0 / [\tau_0 s + (1 + K_p K_0)]$, so $\tau_{cl} = \tau_0 / (1 + K_p K_0)$ and $s_{cl} = -1/\tau_{cl}$.
>
> **Work**
>
> $\tau_{cl} = 5.0/(1 + 36.00) = 0.135\text{ s}$; $s_{cl} = -(1 + 36.00)/5.0 = -7.40\text{ s}^{-1}$.
>
> **Answer:** $tau_cl = 0.1351$ s; $s_cl = -7.400$ s^-1


## Terms

> [!question]- CST1. Plant (process), controlled variable $c(t)$, and manipulated variable $m(t)$
> The **plant** is the equipment being regulated (boiler, reactor, motor); the **controlled variable** $c(t)$ (PV) is the measured output; the **manipulated variable** $m(t)$ is the actuator input adjusted to steer the plant.

> [!question]- CST2. Reference input (setpoint) $r(t)$, actuating error $e(t)$, and disturbance $d(t)$
> **Setpoint** $r(t)$ is the desired output target; **actuating error** is $e(t) = r(t) - b(t)$ ($r(t) - c(t)$ for unity feedback); a **disturbance** $d(t)$ is an external or internal upset pushing $c(t)$ off setpoint.

> [!question]- CST3. Regulator vs. servomechanism
> A **regulator** holds a controlled variable at a constant setpoint against disturbances (boiler pressure loop, thermostat). A **servomechanism** forces a mechanical position, velocity, or acceleration to track a time-varying command (CNC axis, radar dish).

> [!question]- CST4. Live zero in industrial analog instrumentation
> A nonzero lower range value ($4\text{ mA}$ in $4\text{ to }20\text{ mA}$ DC, $1\text{ V}$ in $1\text{ to }5\text{ V}$ DC across $250\ \Omega$, or $3\text{ psig}$ in $3\text{ to }15\text{ psig}$) so a $0\text{ mA}$ or $0\text{ psig}$ reading immediately flags a broken wire or air failure.

> [!question]- CST5. Transfer function $G(s)$, poles, zeros, and characteristic equation
> $G(s) = C(s)/R(s)$ is the Laplace output-to-input ratio of an LTI system with **all initial conditions zero**. Numerator roots are **zeros**, denominator roots are **poles**, and setting the denominator to zero gives the **characteristic equation** of order $n$.

> [!question]- CST6. Proper vs. strictly proper transfer function and DC gain $G(0)$
> A causal system is **proper** when numerator degree $m \le n$ (denominator degree) and **strictly proper** when $m < n$. The **DC gain** $G(0) = b_0/a_0$ is the steady-state ratio to a constant input when $G(s)$ has no pole at $s = 0$.

> [!question]- CST7. Force-voltage vs. force-current mechanical-electrical analogies
> **Force-voltage** maps $(f, v, x, m, b, k) \leftrightarrow (v, i, q, L, R, 1/C)$ (mesh/KVL analog). **Force-current** maps $(f, v, m, b, k) \leftrightarrow (i, v, C, 1/R, 1/L)$ (nodal/KCL analog).

> [!question]- CST8. System Type $N$ (and how it differs from system order $n$)
> **System Type** $N$ is the number of pure integrators ($1/s$) in the **open-loop** transfer function $G(s)$. It is distinct from system **order** $n$ (the degree of the denominator polynomial).

> [!question]- CST9. BIBO stability vs. marginal stability in the $s$-plane
> An LTI system is **BIBO stable** iff all closed-loop poles lie strictly in the open left-half plane ($\text{Re}(p) < 0$). Simple poles on the $j\omega$-axis with no RHP poles give **marginal stability** (not BIBO stable); RHP or repeated $j\omega$-axis poles are **unstable**.

> [!question]- CST10. Differential gap (hysteresis band) and steady-state offset
> The **differential gap** is a deadband around the setpoint in on-off control that prevents rapid relay chattering. **Offset** is the permanent nonzero steady-state step error left by proportional-only control on a Type 0 plant.


## Theory check

> [!question]- CSC1. Why do process plants prefer $4\text{ to }20\text{ mA}$ current loops over voltage signals for long cable runs?
> By Kirchhoff's current law, series current is identical everywhere in the loop regardless of cable resistance, so long-wire voltage drop does not attenuate the measurement as long as the loop supply has enough compliance voltage.

> [!question]- CSC2. How do feedback control and feedforward control differ, and why are both combined in three-element boiler drum-level control?
> Feedback is reactive (waits for an error before acting), while feedforward measures an upstream disturbance (steam flow) and adjusts feedwater preemptively. Combining them gives fast disturbance rejection from feedforward plus zero steady-state drift from drum-level feedback.

> [!question]- CSC3. What happens to the closed-loop transfer function denominator when feedback changes from negative to positive, and why is positive feedback avoided in process regulation?
> Negative feedback gives $1 + GH$ in the denominator, whereas positive feedback gives $1 - GH$. Positive feedback reinforces deviations and drives the loop toward runaway saturation or oscillation (useful in oscillators, not regulators).

> [!question]- CSC4. Compare the pole locations and step responses of the four canonical second-order damping regimes ($\zeta = 0$, $0 < \zeta < 1$, $\zeta = 1$, $\zeta > 1$), and state why first-order systems never overshoot.
> $\zeta = 0$: pure imaginary poles $\pm j\omega_n$ (sustained oscillation); $0 < \zeta < 1$: complex LHP poles $-\sigma \pm j\omega_d$ (decaying oscillation with overshoot); $\zeta = 1$: repeated real pole $-\omega_n$ (fastest non-oscillatory response); $\zeta > 1$: two distinct real LHP poles (sluggish monotonic rise). A first-order system has only one real pole ($c(t) = K(1 - e^{-t/\tau})$), which approaches $K$ monotonically with $0\%$ overshoot.

> [!question]- CSC5. On the $s$-plane, how does moving underdamped poles farther left (larger $\sigma$) or reducing their angle $\theta = \cos^{-1}(\zeta)$ affect settling time $t_s$ and percent overshoot $\%OS$?
> Moving poles farther left increases $\sigma = \zeta\omega_n$ and shortens settling time ($t_s \approx 4/\sigma$). Reducing the angle $\theta$ from the negative real axis increases $\zeta = \cos\theta$ and reduces percent overshoot $\%OS$.

> [!question]- CSC6. Why must you verify closed-loop stability before applying the Final Value Theorem, and when is the all-positive polynomial coefficient test sufficient?
> The Final Value Theorem returns a meaningless finite number if any closed-loop pole lies in the RHP or on the $j\omega$-axis (where the true error diverges). All-positive coefficients are necessary and sufficient for $n = 1$ and $n = 2$, but only necessary (not sufficient) for $n \ge 3$.

> [!question]- CSC7. Why does high loop gain $|GH| \gg 1$ protect a closed-loop system against plant wear ($G$) but not against sensor calibration drift ($H$)?
> Plant sensitivity is $S_G^T = 1/(1 + GH) \approx 1/(GH) \ll 1$, so feedback strongly suppresses plant gain drift. Sensor sensitivity is $S_H^T = -GH/(1 + GH) \approx -1$, so any calibration error in $H$ passes nearly $100\%$ straight to the output.

> [!question]- CSC8. Why does P-only control leave offset on a Type 0 plant, how does integral (I) action remove it, and why is derivative (D) action never used alone?
> On a Type 0 plant, holding a nonzero valve opening requires a nonzero error $e_{ss} = 1/(1 + K_p K_0)$. Integral action adds a pole at $s = 0$, raising System Type from $0$ to $1$ to drive step offset to zero. Derivative action acts only on $de/dt$, so it produces zero output for a constant nonzero error and also amplifies high-frequency noise.
