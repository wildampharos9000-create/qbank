---
type: drill-set
generated: drill_to_md
drill: ctrl-frequency-domain-analysis-bode
area: Power and Industrial Plant Engineering (PIPE)
subject: Instrumentation and Control
semester: 4th Year - 1st Semester
topic: "Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control"
companion: "[[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control - Reviewer]]"
tags:
  - drill
---
# Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control - Reviewer]].

## Formulas from memory

> [!question]- FDF1. Low-frequency Bode magnitude asymptote for a Type $N$ unity-feedback plant ($\omega \ll$ lowest corner)
> $$|G(j\omega)|_{\text{dB}} \approx 20\log_{10} K_{\text{Bode}} - 20N\log_{10}\omega$$ where $K_{\text{Bode}} = K_p$ ($N=0$), $K_v$ ($N=1$), or $K_a$ ($N=2$).

> [!question]- FDF2. Exact Bode magnitude bump $\Delta M_{\text{dB}}$ and damping ratio $\zeta$ for a quadratic pole pair evaluated at $\omega = \omega_n$
> $$\Delta M_{\text{dB}} = -20\log_{10}(2\zeta) \iff \zeta = \frac{1}{2}\cdot 10^{-\Delta M_{\text{dB}}/20}$$ (phase is $-90^\circ$ at $\omega = \omega_n$).

> [!question]- FDF3. Closed-loop resonant peak $M_r$ and resonant frequency $\omega_r$ for a canonical second-order system ($\zeta < 0.707$)
> $$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}, \qquad \omega_r = \omega_n\sqrt{1 - 2\zeta^2}$$ (for $\zeta \ge 0.707$, $M_r = 1$ or $0\text{ dB}$ at $\omega_r = 0$).

> [!question]- FDF4. Closed-loop $-3\text{ dB}$ bandwidth $\omega_{BW}$ of a canonical second-order system in terms of $\omega_n$ and $\zeta$
> $$\omega_{BW} = \omega_n\sqrt{(1 - 2\zeta^2) + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$$ in $\text{rad/s}$.

> [!question]- FDF5. Sensitivity $S(s)$, complementary sensitivity $T(s)$, and their fundamental algebraic identity
> $$S(s) = \frac{1}{1 + L(s)}, \qquad T(s) = \frac{L(s)}{1 + L(s)}, \qquad S(j\omega) + T(j\omega) = 1$$

> [!question]- FDF6. Nyquist stability criterion relating closed-loop RHP poles $Z$, encirclements $N$, and open-loop RHP poles $P$
> $$Z = N + P$$ Closed-loop stability requires $Z = 0$, so $N = -P$ ($P$ counterclockwise encirclements of $-1 + j0$, where $N > 0$ is clockwise).

> [!question]- FDF7. Maximum tolerable pure dead time $L_{\max}$ for a loop with un-delayed phase margin $PM_0$ and gain crossover $\omega_{gc}$
> $$L_{\max} = \frac{PM_0\text{ (rad)}}{\omega_{gc}}$$ in seconds ($PM_0$ must be in radians, $\text{deg}\times\pi/180$).

> [!question]- FDF8. Phase-lead compensator ($\alpha > 1$) transfer function, maximum phase lead $\phi_m$, peak frequency $\omega_m$, and magnitude boost at $\omega_m$
> $$G_c(s) = \frac{1 + \alpha T s}{1 + T s}, \quad \sin\phi_m = \frac{\alpha - 1}{\alpha + 1}, \quad \omega_m = \frac{1}{T\sqrt{\alpha}} = \sqrt{\omega_z\omega_p}$$ Magnitude boost at $\omega_m$ is $+10\log_{10}\alpha\text{ dB}$ (ratio $\sqrt{\alpha}$).

> [!question]- FDF9. Phase-lag compensator ($\beta > 1$) transfer function and standard Bode zero/pole placement rules
> $$G_c(s) = \frac{1 + T s}{1 + \beta T s}, \qquad \omega_z = \frac{1}{T} = 0.1\,\omega_{gc,\text{new}}, \qquad \omega_p = \frac{1}{\beta T} = \frac{\omega_z}{\beta}$$ High-frequency attenuation is $-20\log_{10}\beta\text{ dB}$.

> [!question]- FDF10. Transformed state-space matrices $(\bar{A}, \bar{B}, \bar{C})$ under similarity transformation $\mathbf{x} = P\bar{\mathbf{x}}$
> $$\bar{A} = P^{-1}AP, \qquad \bar{B} = P^{-1}B, \qquad \bar{C} = CP$$ (eigenvalues, $G(s)$, and controllability/observability ranks remain invariant).

> [!question]- FDF11. Ackermann's formula for full-state feedback gain $K$ (in $u = -K\mathbf{x}$) and DC reference pre-gain $\bar{N}$ (in $u = -K\mathbf{x} + \bar{N}r$)
> $$K = \begin{bmatrix}0 & \dots & 0 & 1\end{bmatrix}\mathcal{C}^{-1}\alpha_c(A), \qquad \bar{N} = -\frac{1}{C(A - BK)^{-1}B}$$

> [!question]- FDF12. Full-order Luenberger observer equation, error dynamics, and Ackermann's observer gain formula $L$
> $$\dot{\hat{\mathbf{x}}} = (A - LC)\hat{\mathbf{x}} + Bu + Ly, \qquad \dot{\mathbf{e}} = (A - LC)\mathbf{e}, \qquad L = \alpha_e(A)\,\mathcal{O}^{-1}\begin{bmatrix}0 & \dots & 0 & 1\end{bmatrix}^T$$

> [!question]- FDF13. LQR quadratic cost function $J$, optimal gain $K$, and guaranteed full-state stability margins
> $$J = \int_0^\infty (\mathbf{x}^T Q \mathbf{x} + \mathbf{u}^T R \mathbf{u})\,dt, \qquad K = R^{-1}B^T P$$ Full-state LQR guarantees upward $GM = \infty$ (downward $GM = 0.5$ or $-6\text{ dB}$) and $PM \ge 60^\circ$.


## Problems with fresh numbers

### FDP1

A swept-sine test on a minimum-phase unity-feedback Type 1 actuator gives an initial $-20\text{ dB/dec}$ asymptote passing through $+14.0\text{ dB}$ at $\omega = 1\text{ rad/s}$, a real pole corner at $\omega_1 = 2.5\text{ rad/s}$ ($-20$ to $-40\text{ dB/dec}$), and a quadratic pole corner at $\omega_n = 40\text{ rad/s}$ ($-40$ to $-80\text{ dB/dec}$) whose exact curve sits $+10.0\text{ dB}$ above the corner at $\omega_n$.

> [!question]- Part 1. Find the velocity error constant $K_v$ (in $\text{s}^{-1}$) and the quadratic damping ratio $\zeta$.
> **Hint**
>
> $K_v = 10^{M_1/20}$ and $\zeta = 0.5\cdot 10^{-\Delta M/20}$.
>
> **Work**
>
> $K_v = 10^{14.0/20} = 5.01\text{ s}^{-1}$; $\zeta = 0.5\cdot 10^{-10.0/20} = 0.158$.
>
> **Answer:** $Kv = 5.012$ s^-1; $zeta = 0.1581$

> [!question]- Part 2. Find the exact magnitude $|G(j\omega_n)|_{\text{dB}}$ (in dB) and exact phase $\angle G(j\omega_n)$ (in degrees) at $\omega = 40\text{ rad/s}$.
> **Hint**
>
> At $\omega = \omega_n$, the quadratic denominator magnitude is $2\zeta$ and its phase is $-90^\circ$.
>
> **Work**
>
> $|G(j40)| = \frac{5.01}{40\sqrt{1+(40/2.5)^2}(2\cdot0.158)} = 0.0247 \implies -32.14\text{ dB}$; $\angle G(j40) = -90^\circ - \tan^{-1}(40/2.5) - 90^\circ = -266.42^\circ$.
>
> **Answer:** $|G| dB = -32.14$ dB; $Phase = -266.42$ deg

> [!question]- Part 3. Find the quadratic factor's true resonant peak $M_r$ (linear ratio) and resonant frequency $\omega_r$ (in rad/s).
> **Hint**
>
> $M_r = 1/(2\zeta\sqrt{1-\zeta^2})$ and $\omega_r = \omega_n\sqrt{1-2\zeta^2}$.
>
> **Work**
>
> $M_r = \frac{1}{2(0.158)\sqrt{1-0.158^2}} = 3.203$; $\omega_r = 40\sqrt{1-2(0.158)^2} = 38.99\text{ rad/s}$.
>
> **Answer:** $Mr = 3.203$; $wr = 38.99$ rad/s

### FDP2

A unity-feedback servo positioning loop has a canonical second-order closed-loop transfer function with natural frequency $\omega_n = 20\text{ rad/s}$ and damping ratio $\zeta = 0.50$.

> [!question]- Part 1. Compute the closed-loop resonant peak $M_r$ (linear ratio) and resonant frequency $\omega_r$ (in rad/s).
> **Hint**
>
> Since $\zeta < 0.707$, use $M_r = 1/(2\zeta\sqrt{1-\zeta^2})$ and $\omega_r = \omega_n\sqrt{1-2\zeta^2}$.
>
> **Work**
>
> $M_r = \frac{1}{2(0.50)\sqrt{1-0.50^2}} = 1.155$ ($+1.25\text{ dB}$); $\omega_r = 20\sqrt{1-2(0.50)^2} = 14.14\text{ rad/s}$.
>
> **Answer:** $Mr = 1.155$; $wr = 14.14$ rad/s

> [!question]- Part 2. Compute the closed-loop $-3\text{ dB}$ bandwidth $\omega_{BW}$ (in rad/s).
> **Hint**
>
> $\omega_{BW} = \omega_n\sqrt{(1-2\zeta^2) + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$.
>
> **Work**
>
> $\omega_{BW} = 20\sqrt{(1 - 2(0.50)^2) + \sqrt{4(0.50)^4 - 4(0.50)^2 + 2}} = 25.44\text{ rad/s}$.
>
> **Answer:** $wBW = 25.44$ rad/s

> [!question]- Part 3. Compute the step percent overshoot $\%OS$ and $2\%$ settling time $t_s$ (in s).
> **Hint**
>
> $\%OS = 100\exp(-\pi\zeta/\sqrt{1-\zeta^2})$ and $t_s(2\%) = 4/(\zeta\omega_n)$.
>
> **Work**
>
> $\%OS = 100\exp(-\pi(0.50)/\sqrt{1-0.50^2}) = 16.3\%$; $t_s = 4/((0.50)(20)) = 0.40\text{ s}$.
>
> **Answer:** $%OS = 16.30$ %; $ts = 0.4000$ s

### FDP3

A canonical unity-feedback second-order servo loop must be redesigned to meet a closed-loop resonant peak $M_r = 1.20$ and a $-3\text{ dB}$ bandwidth $\omega_{BW} = 10\text{ rad/s}$.

> [!question]- Part 1. Find the required damping ratio $\zeta$.
> **Hint**
>
> Solve $u^2 - u + 1/(4M_r^2) = 0$ for $u = \zeta^2 < 0.5$, then take $\zeta = \sqrt{u}$.
>
> **Work**
>
> $u = \frac{1 - \sqrt{1 - 1/1.20^2}}{2} = 0.2236 \implies \zeta = \sqrt{0.2236} = 0.473$.
>
> **Answer:** $zeta = 0.4729$

> [!question]- Part 2. Find the required natural frequency $\omega_n$ (in rad/s) and the resulting $2\%$ settling time $t_s$ (in s).
> **Hint**
>
> Compute $\omega_{BW}/\omega_n$ from $\zeta^2$, divide $\omega_{BW}$ by that ratio, then use $t_s = 4/(\zeta\omega_n)$.
>
> **Work**
>
> $\omega_{BW}/\omega_n = 1.302 \implies \omega_n = 10/1.302 = 7.68\text{ rad/s}$; $t_s = 4/((0.473)(7.68)) = 1.10\text{ s}$.
>
> **Answer:** $wn = 7.680$ rad/s; $ts = 1.101$ s

### FDP4

A thermal heat-exchanger loop with pipe transport delay has open-loop transfer function $L(s) = \frac{2.0e^{-Ls}}{s + 0.5}$ under unity negative feedback.

> [!question]- Part 1. Find the gain crossover frequency $\omega_{gc}$ (in rad/s).
> **Hint**
>
> Since $|e^{-j\omega L}| = 1$, solve $2.0/\sqrt{\omega_{gc}^2 + 0.5^2} = 1$.
>
> **Work**
>
> $\omega_{gc} = \sqrt{2.0^2 - 0.5^2} = 1.936\text{ rad/s}$.
>
> **Answer:** $wgc = 1.936$ rad/s

> [!question]- Part 2. Find the un-delayed phase margin $PM_0$ (in degrees) and the exact maximum tolerable dead time $L_{\max}$ (in s).
> **Hint**
>
> $PM_0 = 180^\circ - \tan^{-1}(\omega_{gc}/a)$, then convert $PM_0$ to radians and divide by $\omega_{gc}$.
>
> **Work**
>
> $PM_0 = 180^\circ - \tan^{-1}(1.936/0.5) = 104.5^\circ$ ($1.823\text{ rad}$); $L_{\max} = 1.823/1.936 = 0.942\text{ s}$.
>
> **Answer:** $PM0 = 104.5$ deg; $Lmax = 0.9416$ s

### FDP5

A unity-feedback motor positioning plant $G(s) = \frac{K}{s(s + 1.5)}$ requires a velocity error constant $K_v = 20\text{ s}^{-1}$ and phase margin $PM \ge 55^\circ$ using a unity-DC-gain phase-lead compensator $G_c(s) = \frac{1 + \alpha T s}{1 + T s}$ with a $6^\circ$ safety margin (round $\phi_m$ to 1 decimal place).

> [!question]- Part 1. Find the required open-loop gain $K$ and the uncompensated phase margin $PM_{\text{un}}$ (in degrees).
> **Hint**
>
> $K_v = K/p$, solve $\omega^4 + p^2\omega^2 - K^2 = 0$ for $\omega_{gc,\text{un}}$, then $PM_{\text{un}} = 90^\circ - \tan^{-1}(\omega_{gc,\text{un}}/p)$.
>
> **Work**
>
> $K = (20)(1.5) = 30.0$; $\omega_{gc,\text{un}} = 5.376\text{ rad/s}$; $PM_{\text{un}} = 90^\circ - \tan^{-1}(5.376/1.5) = 15.59^\circ$.
>
> **Answer:** $K = 30.00$; $PM_un = 15.59$ deg

> [!question]- Part 2. Compute the lead ratio $\alpha$ and the new gain crossover frequency $\omega_m$ (in rad/s).
> **Hint**
>
> $\phi_m = PM_{\text{spec}} - PM_{\text{un}} + 6^\circ$, $\alpha = (1+\sin\phi_m)/(1-\sin\phi_m)$, and solve $|G(j\omega_m)| = 1/\sqrt{\alpha}$.
>
> **Work**
>
> $\phi_m = 45.4^\circ \implies \alpha = 5.945$; solving $\omega_m^4 + 1.5^2\omega_m^2 - 30.0^2(5.945) = 0$ gives $\omega_m = 8.487\text{ rad/s}$.
>
> **Answer:** $alpha = 5.945$; $wm = 8.487$ rad/s

> [!question]- Part 3. Find the compensator zero frequency $\omega_z$ (in rad/s) and pole frequency $\omega_p$ (in rad/s).
> **Hint**
>
> $T = 1/(\omega_m\sqrt{\alpha})$, $\omega_z = 1/(\alpha T)$, and $\omega_p = 1/T$.
>
> **Work**
>
> $T = 0.04832\text{ s} \implies \omega_z = 3.48\text{ rad/s}$ and $\omega_p = 20.69\text{ rad/s}$.
>
> **Answer:** $wz = 3.481$ rad/s; $wp = 20.69$ rad/s

### FDP6

A two-state plant has $A = \begin{bmatrix}-2 & 4 \\ 0 & -5\end{bmatrix}$, $B = \begin{bmatrix}1 \\ 1\end{bmatrix}$, and $C = \begin{bmatrix}1 & 0\end{bmatrix}$. Closed-loop poles are to be placed at $s = -4 \pm j3$ via $u = -K\mathbf{x} + \bar{N}r$.

> [!question]- Part 1. Use Ackermann's formula to find the state-feedback gains $k_1$ and $k_2$ in $K = [k_1, k_2]$.
> **Hint**
>
> $\mathcal{C} = [B \;\; AB]$, $\alpha_c(s) = s^2 + 2\sigma s + (\sigma^2 + \omega_d^2)$, and $K = [0 \;\; 1]\mathcal{C}^{-1}\alpha_c(A)$.
>
> **Work**
>
> $\det(\mathcal{C}) = -7$; $\alpha_c(s) = s^2 + 8s + 25$; bottom row of $\mathcal{C}^{-1}$ is $\frac{1}{-7}[-1, 1]$, giving $k_1 = 1.857$ and $k_2 = -0.857$.
>
> **Answer:** $k1 = 1.857$; $k2 = -0.8571$

> [!question]- Part 2. Find the unscaled closed-loop DC gain $y_{\text{ss}}$ (for $u = -K\mathbf{x} + r$, $r = 1$) and the required DC pre-gain $\bar{N}$ for zero steady-state step error.
> **Hint**
>
> $y_{\text{ss}} = -C(A - BK)^{-1}B$ and $\bar{N} = 1/y_{\text{ss}}$.
>
> **Work**
>
> $y_{\text{ss}} = -C(A - BK)^{-1}B = \frac{4 + 5}{25} = 0.360$; $\bar{N} = 1/0.360 = 2.78$.
>
> **Answer:** $y_ss = 0.3600$; $N_bar = 2.778$

### FDP7

For the observable two-state plant $A = \begin{bmatrix}-1 & 1 \\ 0 & -5\end{bmatrix}$ and $C = \begin{bmatrix}1 & 0\end{bmatrix}$, design a full-order Luenberger observer gain $L = [l_1, l_2]^T$ to place both observer poles at $s = -14, -14$.

> [!question]- Part 1. Use Ackermann's observer formula to compute $l_1$ and $l_2$.
> **Hint**
>
> $\mathcal{O} = \begin{bmatrix}C \\ CA\end{bmatrix}$, $\alpha_e(s) = (s + 14)^2$, and $L = \alpha_e(A)\mathcal{O}^{-1}[0, 1]^T$.
>
> **Work**
>
> Last column of $\mathcal{O}^{-1}$ is $[0, 1/1]^T$; $l_1 = 2(14) - 1 - 5 = 22.00$ and $l_2 = (14 - 5)^2/1 = 81.00$.
>
> **Answer:** $l1 = 22.00$; $l2 = 81.00$


## Terms

> [!question]- FDT1. Bode system identification
> Extracting an unknown minimum-phase transfer function $G(s)$ from experimental swept-sine data using initial low-frequency slope, corner breakpoints, slope changes, and quadratic resonant bumps.

> [!question]- FDT2. Closed-loop resonant peak ($M_r$) and resonant frequency ($\omega_r$)
> The maximum magnitude of the closed-loop frequency response $|T(j\omega)|$ and the frequency where it occurs; a peak above $0\text{ dB}$ exists only when $\zeta < 0.707$.

> [!question]- FDT3. Closed-loop bandwidth ($\omega_{BW}$)
> The frequency where $|T(j\omega)|$ drops $3.01\text{ dB}$ (factor $0.707$) below its DC gain; higher $\omega_{BW}$ gives faster transient response ($t_s \propto 1/\omega_{BW}$) but admits more high-frequency sensor noise.

> [!question]- FDT4. Sensitivity $S(j\omega)$ and complementary sensitivity $T(j\omega)$
> $S = 1/(1+L)$ governs tracking error and load-disturbance rejection; $T = L/(1+L)$ governs reference tracking and sensor-noise transmission, linked at all frequencies by $S + T = 1$.

> [!question]- FDT5. Constant-$M$ circles and Nichols chart
> Contours of constant closed-loop magnitude $|T(j\omega)| = M$ plotted on the polar plane or gain-phase (Nichols) plane; the highest $M$-contour tangent to the open-loop curve equals $M_r$ at $\omega_r$.

> [!question]- FDT6. Nyquist $D$-contour indentation
> A tiny counterclockwise semicircle in the RHP detouring around a pole at $s = 0$ so $\Gamma_s$ excludes it from $P$; each integrator maps to a clockwise $180^\circ$ arc at infinity.

> [!question]- FDT7. Conditionally stable system
> A feedback loop whose Nyquist plot crosses the negative real axis multiple times, so closed-loop stability holds only inside a bounded gain window $K_{\min} < K < K_{\max}$.

> [!question]- FDT8. Non-minimum-phase RHP zero
> A zero $(1 - s/z)$ with $z > 0$ that gives the same $+20\text{ dB/dec}$ magnitude rise as a LHP zero but adds $-90^\circ$ phase lag and produces an inverse step response.

> [!question]- FDT9. Phase-lead vs. phase-lag compensator
> Phase-lead ($\omega_z < \omega_p$) adds phase lead near $\omega_{gc}$ and widens $\omega_{BW}$ (faster, more noise); phase-lag ($\omega_p < \omega_z$) attenuates high-frequency gain to lower $\omega_{gc}$ (slower, less noise).

> [!question]- FDT10. Luenberger observer and the Separation Principle
> A real-time plant model that estimates unmeasured states using output error $L(y - C\hat{\mathbf{x}})$; the Separation Principle proves the combined $2n$ eigenvalues are $\text{eig}(A-BK) \cup \text{eig}(A-LC)$, allowing independent design of $K$ and $L$.


## Theory check

> [!question]- FDC1. On a Type 2 Bode magnitude plot ($-40\text{ dB/dec}$ initial slope), how do the $\omega = 1\text{ rad/s}$ height and the $0\text{ dB}$ intercept differ?
> The initial asymptote height at $\omega = 1\text{ rad/s}$ equals $20\log_{10} K_a$, whereas its $0\text{ dB}$ intercept occurs at $\omega = \sqrt{K_a}$ (not $K_a$).

> [!question]- FDC2. Why can you not make both $|S(j\omega)| \ll 1$ and $|T(j\omega)| \ll 1$ at the same frequency, and how does loop shaping resolve this?
> Because $S(j\omega) + T(j\omega) = 1$ at every frequency. Loop shaping separates them by frequency: make $|L| \gg 1$ at low frequency (small $|S|$ for tracking and disturbance rejection) and $|L| \ll 1$ at high frequency (small $|T|$ for sensor-noise rejection).

> [!question]- FDC3. Why can positive Bode $GM$ and $PM$ mislead you on an open-loop unstable plant ($P > 0$)?
> Simple Bode margin rules apply only to open-loop stable ($P = 0$), minimum-phase plants. When $P > 0$, closed-loop stability requires $Z = N + P = 0$, meaning the Nyquist plot must make $P$ counterclockwise encirclements of $-1 + j0$.

> [!question]- FDC4. What does a pure time delay $e^{-Ls}$ do to the Bode magnitude curve, gain crossover $\omega_{gc}$, and phase margin?
> Because $|e^{-j\omega L}| = 1$ ($0\text{ dB}$) at all frequencies, it leaves Bode magnitude and $\omega_{gc}$ unchanged while subtracting $\omega L$ radians ($57.296\,\omega L$ degrees) of phase, shrinking phase margin until instability at $L_{\max} = PM_0(\text{rad})/\omega_{gc}$.

> [!question]- FDC5. In Bode phase-lead design, why must $\omega_m$ be placed where $|G(j\omega_m)|_{\text{dB}} = -10\log_{10}\alpha\text{ dB}$ rather than at the old uncompensated $\omega_{gc}$?
> A lead compensator adds $+10\log_{10}\alpha\text{ dB}$ of gain at $\omega_m$. Placing $\omega_m$ where $|G| = -10\log_{10}\alpha\text{ dB}$ forces the new crossover $\omega_{gc,\text{new}}$ to land right at $\omega_m$, capturing the full peak phase lead $\phi_m$.

> [!question]- FDC6. Under an invertible similarity transformation $\mathbf{x} = P\bar{\mathbf{x}}$, which system properties change and which stay strictly invariant?
> Only the coordinate matrices $(A, B, C)$ change (to $P^{-1}AP, P^{-1}B, CP$). The eigenvalues, characteristic polynomial, transfer function $G(s)$, and controllability/observability ranks are strictly invariant.

> [!question]- FDC7. When should you use integral-action state augmentation instead of a DC reference pre-gain $\bar{N}$ for step tracking?
> Pre-gain $\bar{N}$ is an open-loop scaling factor that loses zero steady-state error if plant parameters drift or a constant load disturbance enters. Integral augmentation ($\dot{x}_I = r - C\mathbf{x}$) eliminates step error even under parameter drift and constant disturbances.

> [!question]- FDC8. Why do engineers place Luenberger observer poles $2\times$ to $5\times$ faster than controller poles instead of $50\times$ faster?
> Although the Separation Principle keeps nominal controller poles unchanged, placing observer poles $50\times$ faster requires huge observer gains $L$ that amplify high-frequency sensor noise into $\hat{\mathbf{x}}$ and chatter or overheat the actuator.
