---
type: drill-set
generated: drill_to_md
drill: ctrl-modeling-stability-and-pid
area: Power and Industrial Plant Engineering (PIPE)
subject: Instrumentation and Control
semester: 4th Year - 1st Semester
topic: "Modeling, stability & PID controllers"
companion: "[[Modeling, stability & PID controllers - Reviewer]]"
tags:
  - drill
---
# Modeling, stability & PID controllers - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Modeling, stability & PID controllers - Reviewer]].

## Formulas from memory

> [!question]- MSPF1. Standard continuous-time LTI state-space equations and the state-space-to-transfer-function formula
> $$\dot{\mathbf{x}}(t) = A\mathbf{x}(t) + B\mathbf{u}(t), \qquad \mathbf{y}(t) = C\mathbf{x}(t) + D\mathbf{u}(t), \qquad G(s) = C(sI - A)^{-1}B + D$$

> [!question]- MSPF2. State transition matrix $\Phi(t)$ and complete time-domain state response $\mathbf{x}(t)$
> $$\Phi(t) = e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}, \qquad \mathbf{x}(t) = e^{At}\mathbf{x}(0) + \int_0^t e^{A(t-\tau)}B\mathbf{u}(\tau)\,d\tau$$ where the first term is the zero-input response and the integral is the zero-state response.

> [!question]- MSPF3. Kalman controllability matrix $\mathcal{C}$, observability matrix $\mathcal{O}$, and full-state feedback closed-loop characteristic equation
> $$\mathcal{C} = \begin{bmatrix} B & AB & \dots & A^{n-1}B \end{bmatrix}, \quad \mathcal{O} = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}, \quad \det(sI - (A - BK)) = 0$$ Full rank ($\text{rank} = n$, or $\det \ne 0$ for SISO) is necessary and sufficient.

> [!question]- MSPF4. Cubic Routh-Hurwitz stability shortcut and boundary oscillation frequency for $a_3 s^3 + a_2 s^2 + a_1 s + a_0 = 0$
> Strictly stable iff all $a_i > 0$ and $$a_2 a_1 > a_3 a_0$$ At the stability boundary ($a_2 a_1 = a_3 a_0$), $$\omega_{\text{osc}} = \sqrt{\frac{a_1}{a_3}} = \sqrt{\frac{a_0}{a_2}}$$

> [!question]- MSPF5. Root Locus angle condition and magnitude condition for $1 + K G(s)H(s) = 0$ ($K \ge 0$)
> Angle condition: $$\angle G(s)H(s) = \sum_{i=1}^{m} \angle(s - z_i) - \sum_{j=1}^{n} \angle(s - p_j) = \pm 180^\circ(2k + 1)$$ Magnitude condition: $$K = \frac{1}{|G(s)H(s)|} = \frac{\prod_{j=1}^{n} |s - p_j|}{\prod_{i=1}^{m} |s - z_i|}$$

> [!question]- MSPF6. Root Locus asymptote centroid $\sigma_a$, asymptote angles $\theta_a$, and breakaway equation
> $$\sigma_a = \frac{\sum p_j - \sum z_i}{n - m}, \qquad \theta_a = \frac{(2k + 1)180^\circ}{n - m} \quad (k = 0, 1, \dots, n - m - 1)$$ Breakaway/break-in points satisfy $\dfrac{dK}{ds} = 0$ with $K(s) = -\dfrac{1}{G(s)H(s)}$.

> [!question]- MSPF7. Gain Margin ($GM$, $GM_{\text{dB}}$) and Phase Margin ($PM$) definitions in terms of $L(j\omega)$
> $$GM = \frac{1}{|L(j\omega_{pc})|}, \qquad GM_{\text{dB}} = -20\log_{10}|L(j\omega_{pc})|, \qquad PM = 180^\circ + \angle L(j\omega_{gc})$$ where $\angle L(j\omega_{pc}) = -180^\circ$ and $|L(j\omega_{gc})| = 1$.

> [!question]- MSPF8. Nyquist stability criterion linking closed-loop RHP poles $Z$, open-loop RHP poles $P$, and encirclements $N$
> $$Z = N + P$$ where $N$ is the net number of clockwise encirclements of $-1 + j0$ (CCW is negative). Closed-loop stability requires $Z = 0 \iff N = -P$.

> [!question]- MSPF9. Standard (ISA) and parallel PID transfer functions, gain conversions, and proportional band $PB$
> $$G_c(s) = K_p\left(1 + \frac{1}{T_i s} + T_d s\right) = K_p + \frac{K_i}{s} + K_d s$$ with $K_i = \dfrac{K_p}{T_i}$, $K_d = K_p T_d$, and $PB(\%) = \dfrac{100\%}{K_p}$.

> [!question]- MSPF10. Ziegler-Nichols Method 1 (open-loop FOPDT) PID tuning formulas from static gain $K$, dead time $L$, and time constant $T$
> For $G_p(s) = \dfrac{K e^{-Ls}}{Ts + 1}$: $$K_p = 1.2\frac{T}{KL}, \qquad T_i = 2L, \qquad T_d = 0.5L$$ (PI uses $K_p = 0.9T/(KL)$ and $T_i = 3.33L$; P uses $K_p = T/(KL)$.)

> [!question]- MSPF11. Ziegler-Nichols Method 2 (closed-loop ultimate gain) PID tuning formulas from $K_u$ and $P_u$
> $$K_p = 0.6\,K_u, \qquad T_i = 0.5\,P_u, \qquad T_d = 0.125\,P_u$$ where $P_u = 2\pi/\omega_u$ in seconds (PI uses $K_p = 0.45K_u, T_i = P_u/1.2$; P uses $K_p = 0.5K_u$).

> [!question]- MSPF12. Liquid control valve sizing formulas for $C_v$ (US customary) and $K_v$ (SI metric)
> $$Q = C_v\sqrt{\frac{\Delta P}{SG}} \iff C_v = Q\sqrt{\frac{SG}{\Delta P}}$$ with $Q$ in US gpm and $\Delta P$ in psi; metric flow factor $K_v = 0.865\,C_v$ ($Q$ in $\text{m}^3/\text{h}$, $\Delta P$ in bar).

> [!question]- MSPF13. Equal-percentage inherent valve flow characteristic and its inverse formula for stem lift $x$
> $$\frac{C_v(x)}{C_{v,\max}} = R^{x - 1} \iff x = 1 + \frac{\ln(C_v / C_{v,\max})}{\ln R}$$ where $x \in [0, 1]$ is fractional stem lift and $R$ (typically $30$ to $50$) is valve rangeability.


## Problems with fresh numbers

### MSPP1

A second-order mechanical plant in controllable canonical form has $A = \begin{bmatrix} 0 & 1 \\ -2 & -4 \end{bmatrix}$ and $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$. Full-state feedback $u = -K\mathbf{x}$ with $K = [k_1,\; k_2]$ is designed to place the closed-loop poles at $s = -7.5 \pm j4.0$.

> [!question]- Part 1. Find the state-feedback gains $k_1$ and $k_2$.
> **Hint**
>
> Equate $\det(sI - (A - BK)) = s^2 + (a_1 + k_2)s + (a_0 + k_1)$ to $(s + \sigma)^2 + \omega_d^2 = s^2 + 2\sigma s + (\sigma^2 + \omega_d^2)$.
>
> **Work**
>
> Desired polynomial: $s^2 + 15.00s + 72.25$. Matching coefficients: $k_1 = 72.25 - 2 = 70.25$ and $k_2 = 15.00 - 4 = 11.00$.
>
> **Answer:** $k_1 = 70.25$; $k_2 = 11.00$

> [!question]- Part 2. Find the closed-loop damping ratio $\zeta$ of the placed poles.
> **Hint**
>
> $\omega_n = \sqrt{\sigma^2 + \omega_d^2}$ and $\zeta = \sigma / \omega_n$.
>
> **Work**
>
> $\omega_n = \sqrt{ 7.5^2 + 4.0^2} = 8.500\text{ rad/s}$, so $\zeta = 7.5/8.500 = 0.882$.
>
> **Answer:** $zeta = 0.8824$

### MSPP2

A unity-feedback control loop has open-loop transfer function $G(s) = \dfrac{K}{s(s + 3.5)(s + 6.0)}$ with $K > 0$.

> [!question]- Part 1. Use the Routh-Hurwitz criterion to find the upper stability gain bound $K_{\max}$.
> **Hint**
>
> Expand $s(s + p_1)(s + p_2) + K = s^3 + a_2 s^2 + a_1 s + K = 0$ and apply the cubic shortcut $a_2 a_1 > a_3 a_0$.
>
> **Work**
>
> $a_2 = 3.5 + 6.0 = 9.50$, $a_1 = (3.5)(6.0) = 21.00$. Stability requires $K < a_2 a_1 = (9.50)(21.00) = 199.50$.
>
> **Answer:** $K_max = 199.50$

> [!question]- Part 2. At $K = K_{\max}$, find the marginal oscillation frequency $\omega_{\text{osc}}$ (rad/s) and oscillation period $T_{\text{osc}}$ (s).
> **Hint**
>
> Form the auxiliary polynomial $A(s) = a_2 s^2 + K_{\max} = 0$, giving $\omega_{\text{osc}} = \sqrt{a_1}$ and $T_{\text{osc}} = 2\pi/\omega_{\text{osc}}$.
>
> **Work**
>
> $\omega_{\text{osc}} = \sqrt{ 21.00 } = 4.583\text{ rad/s}$, and $T_{\text{osc}} = 2\pi / 4.583 = 1.371\text{ s}$.
>
> **Answer:** $omega_osc = 4.583$ rad/s; $T_osc = 1.371$ s

### MSPP3

Consider the Root Locus ($K \ge 0$) of the unity-feedback plant $G(s)H(s) = \dfrac{K}{s(s + 2.0)(s + 7.5)}$.

> [!question]- Part 1. Find the asymptote centroid $\sigma_a$ on the real axis.
> **Hint**
>
> $\sigma_a = (\sum p_j - \sum z_i) / (n - m)$ with $n = 3$ poles at $0, -p_1, -p_2$ and $m = 0$ finite zeros.
>
> **Work**
>
> $\sigma_a = (0 - 2.0 - 7.5) / 3 = -3.167$.
>
> **Answer:** $sigma_a = -3.167$

> [!question]- Part 2. Find the valid real-axis breakaway point $s_{\text{ba}}$ and the gain $K_{\text{ba}}$ at breakaway.
> **Hint**
>
> Set $dK/ds = -(3s^2 + 2a_2 s + a_1) = 0$ and keep the root inside the valid real-axis segment $(-p_1, 0)$.
>
> **Work**
>
> $s_{\text{ba}} = (-9.50 + \sqrt{ 9.50^2 - 3(15.00)})/3 = -0.924$; $K_{\text{ba}} = -(s_{\text{ba}}^3 + 9.50s_{\text{ba}}^2 + 15.00s_{\text{ba}}) = 6.538$.
>
> **Answer:** $s_ba = -0.9244$; $K_ba = 6.538$

### MSPP4

A unity-feedback plant is given in Bode time-constant form as $G(s) = \dfrac{K}{s(0.80s + 1)(0.60s + 1)}$.

> [!question]- Part 1. For $K = 1.1$, find the phase crossover frequency $\omega_{pc}$ (rad/s) and the Gain Margin $GM_{\text{dB}}$ (dB).
> **Hint**
>
> Setting $\angle G(j\omega_{pc}) = -180^\circ$ gives $\tau_1 \tau_2 \omega_{pc}^2 = 1$; then $GM_{\text{dB}} = -20\log_{10}|G(j\omega_{pc})|$.
>
> **Work**
>
> $\omega_{pc} = 1/\sqrt{(0.80)(0.60)} = 1.443\text{ rad/s}$; $|G(j\omega_{pc})| = 0.3771$, so $GM_{\text{dB}} = -20\log_{10}(0.3771) = 8.47\text{ dB}$.
>
> **Answer:** $omega_pc = 1.443$ rad/s; $GM_dB = 8.470$ dB

> [!question]- Part 2. Find the gain crossover frequency $\omega_{gc}$ (rad/s) and required gain $K_{\text{req}}$ to achieve a Phase Margin of $PM = 40^\circ$.
> **Hint**
>
> Use $\tan^{-1}(\tau_1\omega_{gc}) + \tan^{-1}(\tau_2\omega_{gc}) = 90^\circ - PM$, solve the quadratic for $\omega_{gc}$, then set $|G(j\omega_{gc})| = 1$.
>
> **Work**
>
> With $\tan(90^\circ - 40^\circ) = 1.1918$, solving $(1.1918)(0.480)\omega_{gc}^2 + (1.40)\omega_{gc} - 1.1918 = 0$ gives $\omega_{gc} = 0.669\text{ rad/s}$ and $K_{\text{req}} = 0.817$.
>
> **Answer:** $omega_gc = 0.6686$ rad/s; $K_req = 0.8170$

### MSPP5

A unity-feedback plant $G_p(s) = \dfrac{1}{s(s + 1.0)(s + 5.5)}$ is tuned with a standard (ISA) PID controller using Ziegler-Nichols Method 2 (closed-loop ultimate cycling).

> [!question]- Part 1. Find the ultimate gain $K_u$ and ultimate period $P_u$ (s).
> **Hint**
>
> With P-only control, $s^3 + (p_1+p_2)s^2 + p_1 p_2 s + K_p = 0$ gives $K_u = (p_1+p_2)p_1 p_2$, $\omega_u = \sqrt{p_1 p_2}$, and $P_u = 2\pi/\omega_u$.
>
> **Work**
>
> $K_u = (6.50)(5.50) = 35.75$, $\omega_u = \sqrt{ 5.50 } = 2.345\text{ rad/s}$, and $P_u = 2\pi/2.345 = 2.679\text{ s}$.
>
> **Answer:** $K_u = 35.75$; $P_u = 2.679$ s

> [!question]- Part 2. Calculate the Z-N Method 2 PID parameters $K_p$, $T_i$ (s), and $T_d$ (s).
> **Hint**
>
> $K_p = 0.6K_u$, $T_i = 0.5P_u$, and $T_d = 0.125P_u$.
>
> **Work**
>
> $K_p = 0.6(35.75) = 21.45$, $T_i = 0.5(2.679) = 1.340\text{ s}$, $T_d = 0.125(2.679) = 0.335\text{ s}$.
>
> **Answer:** $K_p = 21.45$; $T_i = 1.340$ s; $T_d = 0.3349$ s

> [!question]- Part 3. Convert the ISA settings into the parallel PID gains $K_i$ ($\text{s}^{-1}$) and $K_d$ (s).
> **Hint**
>
> $K_i = K_p / T_i$ and $K_d = K_p T_d$.
>
> **Work**
>
> $K_i = 21.45 / 1.340 = 16.01\text{ s}^{-1}$ and $K_d = (21.45)(0.335) = 7.18\text{ s}$.
>
> **Answer:** $K_i = 16.01$ s^-1; $K_d = 7.183$ s

### MSPP6

During a manual open-loop step test on a steam water heater, stepping the steam valve by $\Delta u = +15\%$ raises the outlet temperature from $55\ {}^\circ\text{C}$ to $71\ {}^\circ\text{C}$. The inflection-point tangent gives dead time $L = 8\text{ s}$ and apparent time constant $T = 80\text{ s}$.

> [!question]- Part 1. Find the FOPDT process static gain $K$ ($^\circ\text{C}/\%$).
> **Hint**
>
> $K = \Delta y / \Delta u = (T_{\text{final}} - T_{\text{init}}) / \Delta u$.
>
> **Work**
>
> $K = (71 - 55) / 15 = 1.067\ {}^\circ\text{C}/\%$.
>
> **Answer:** $K = 1.067$ degC/%

> [!question]- Part 2. Calculate the Ziegler-Nichols Method 1 PID settings $K_p$ ($\%/^\circ\text{C}$), $T_i$ (s), and $T_d$ (s).
> **Hint**
>
> $K_p = 1.2\,T/(KL)$, $T_i = 2L$, and $T_d = 0.5L$.
>
> **Work**
>
> $K_p = 1.2(80)/[(1.067)(8)] = 11.25\%/^\circ\text{C}$, $T_i = 2(8) = 16.0\text{ s}$, $T_d = 0.5(8) = 4.0\text{ s}$.
>
> **Answer:** $K_p = 11.25$ %/degC; $T_i = 16.00$ s; $T_d = 4.000$ s

> [!question]- Part 3. Find the proportional band $PB$ (%) on a $100\ {}^\circ\text{C}$ transmitter span.
> **Hint**
>
> On a $100\ {}^\circ\text{C}$ span, the dimensionless gain equals $K_p$ numerically, so $PB = 100\% / K_p$.
>
> **Work**
>
> $PB = 100\% / 11.25 = 8.9\%$.
>
> **Answer:** $PB = 8.889$ %

### MSPP7

A cooling-coil liquid line requires a design flow rate of $Q = 90\text{ gpm}$ (liquid specific gravity $SG = 0.95$) with an available pressure drop of $\Delta P = 25\text{ psi}$ across the control valve. A commercial equal-percentage valve with $C_{v,\max} = 23$ and rangeability $R = 30$ is selected, and $\Delta P$ stays constant at minimum turndown flow $Q_{\min} = 18\text{ gpm}$.

> [!question]- Part 1. Calculate the required valve flow coefficient $C_v$ and metric flow factor $K_v$.
> **Hint**
>
> $C_v = Q\sqrt{SG / \Delta P}$ and $K_v = 0.865\,C_v$.
>
> **Work**
>
> $C_v = (90)\sqrt{ 0.95/25 } = 17.54$ and $K_v = 0.865(17.54) = 15.18$.
>
> **Answer:** $C_v = 17.54$; $K_v = 15.18$

> [!question]- Part 2. Find the fractional stem lift $x_{\text{design}}$ (%) at design flow and $x_{\min}$ (%) at turndown flow.
> **Hint**
>
> Invert $C_v(x)/C_{v,\max} = R^{x - 1}$ to get $x = 1 + \ln(C_v / C_{v,\max}) / \ln R$, then multiply by $100\%$.
>
> **Work**
>
> At design flow ($C_v = 17.54$): $x_{\text{design}} = 100[1 + \ln(17.54/23)/\ln(30)] = 92.0\%$. At turndown ($C_{v,\min} = 3.51$): $x_{\min} = 100[1 + \ln(3.51/23)/\ln(30)] = 44.7\%$.
>
> **Answer:** $x_design = 92.04$ %; $x_min = 44.72$ %


## Terms

> [!question]- MSPT1. State variables ($\mathbf{x}$)
> The smallest set of internal variables whose values at $t_0$, together with future inputs $\mathbf{u}(t)$, completely determine all future system behavior; their count $n$ equals the number of independent energy-storage elements.

> [!question]- MSPT2. State transition matrix ($\Phi(t) = e^{At}$)
> The matrix operator that propagates the free (zero-input) state vector forward in time from initial condition $\mathbf{x}(0)$.

> [!question]- MSPT3. Internal (asymptotic) stability vs. BIBO stability
> Internal stability requires $\text{Re}(\lambda_i) < 0$ for every eigenvalue of $A$ and guarantees BIBO stability; BIBO stability checks only the poles of $G(s)$ and can miss an unstable RHP mode hidden by pole-zero cancellation.

> [!question]- MSPT4. Complete state controllability and observability
> A system is completely controllable iff $\text{rank}(\mathcal{C}) = n$ (the input can steer every state to any target), and completely observable iff $\text{rank}(\mathcal{O}) = n$ (the output history reveals every initial state).

> [!question]- MSPT5. Routh-Hurwitz Special Case 1 vs. Special Case 2
> Special Case 1 is a single zero in the first column with nonzero entries to its right (replace with $\varepsilon \to 0^+$); Special Case 2 is an entire row of zeros caused by symmetric roots (form auxiliary polynomial $A(s)$ from the row above and substitute $dA/ds$).

> [!question]- MSPT6. Root Locus
> The graphical paths of all closed-loop poles in the $s$-plane as a single loop gain $K$ varies from $0$ to $+\infty$.

> [!question]- MSPT7. Phase crossover frequency ($\omega_{pc}$) and gain crossover frequency ($\omega_{gc}$)
> $\omega_{pc}$ is the frequency where open-loop phase $\angle L(j\omega) = -180^\circ$ (used for $GM$); $\omega_{gc}$ is the frequency where open-loop magnitude $|L(j\omega)| = 1$ or $0\text{ dB}$ (used for $PM$).

> [!question]- MSPT8. Closed-loop bandwidth ($\omega_{BW}$)
> The frequency where closed-loop magnitude $|T(j\omega)|$ drops $3\text{ dB}$ ($0.707$) below its DC value; wider bandwidth gives faster rise time ($t_r \propto 1/\omega_{BW}$) but admits more high-frequency sensor noise.

> [!question]- MSPT9. Integrator windup and anti-windup
> Windup happens when a saturated actuator cannot remove error while the PID integrator keeps accumulating it, causing large overshoot on recovery; anti-windup clamps or bleeds off the integral accumulator during saturation.

> [!question]- MSPT10. Valve authority ($N$)
> The ratio $N = \Delta P_{\text{valve}} / \Delta P_{\text{total}}$ at design flow (typically kept $\ge 0.25$ to $0.50$) so the control valve retains control over the line rather than losing authority to piping friction.

> [!question]- MSPT11. Valve positioner
> A fast local feedback loop mounted on a control valve actuator that measures actual stem position and forces stem lift to match the controller command, overcoming packing friction and deadband (hysteresis).


## Theory check

> [!question]- MSPC1. A state-space model has eigenvalues $\lambda_1 = -3$ and $\lambda_2 = +2$, but its transfer function cancels $(s - 2)$ and reduces to $G(s) = 1/(s + 3)$. Is the physical plant stable?
> No. Although $G(s)$ is BIBO-stable, the plant is internally unstable because the hidden eigenvalue $\lambda_2 = +2$ produces a growing internal mode $e^{+2t}$ whenever excited by nonzero initial conditions or disturbances.

> [!question]- MSPC2. How does adding an open-loop pole (such as a PI integrator) vs. adding an open-loop zero (such as a PD/lead compensator) shift the Root Locus?
> Adding an open-loop pole pulls the asymptote centroid $\sigma_a$ to the right toward the RHP, reducing relative stability and slowing settling; adding an open-loop zero pulls $\sigma_a$ to the left into the LHP, improving stability.

> [!question]- MSPC3. Why do frequency-response methods (Bode and Nyquist) succeed where Routh-Hurwitz and Root Locus struggle?
> Bode and Nyquist handle pure time delays $e^{-Ls}$ (which add unbounded phase lag $-\omega L$ at $0\text{ dB}$) exactly and can be built directly from experimental sinusoidal sweep data without knowing an analytical rational polynomial.

> [!question]- MSPC4. When an open-loop plant is unstable ($P = 2$ RHP poles), what Nyquist encirclement count $N$ around $-1 + j0$ is required for closed-loop stability?
> Exactly $N = -P = -2$, meaning two net counterclockwise encirclements of $-1 + j0$ so that $Z = N + P = -2 + 2 = 0$ closed-loop RHP poles.

> [!question]- MSPC5. What happens to integral action strength if you increase the integral (reset) time $T_i$ on an ISA PID controller?
> Integral action becomes weaker (slower reset), because the parallel integral gain is $K_i = K_p / T_i$ and the reset rate is $R_i = 1/T_i$.

> [!question]- MSPC6. How do industrial PID controllers eliminate setpoint derivative kick and limit high-frequency transmitter noise amplification?
> They apply derivative-on-measurement ($-K_p T_d \dot{c}$ instead of $+K_p T_d \dot{e}$) to eliminate setpoint spikes, and add a first-order derivative filter $G_D(s) = K_p T_d s / [1 + (T_d/N)s]$ ($N = 8$ to $20$) to cap high-frequency gain at $N K_p$.

> [!question]- MSPC7. Which fail-safe valve action (FC or FO) should be chosen for boiler fuel/steam supply vs. reactor or server-room cooling water?
> Fail-Closed (FC / Air-to-Open) for fuel, steam, or hazardous chemical supply so utility loss stops energy or chemical input; Fail-Open (FO / Air-to-Close) for cooling water and emergency vents so utility loss maximizes cooling or relief.

> [!question]- MSPC8. Why is an equal-percentage control valve preferred over a linear valve on heat-exchanger lines with long piping runs?
> Pipe friction grows with $Q^2$, causing $\Delta P$ across the valve to drop sharply at high flow; the equal-percentage valve's exponentially rising $C_v$ compensates for falling $\Delta P$ to produce a nearly linear installed flow curve.

> [!question]- MSPC9. Name the four mechanical parts of a self-acting liquid-filled temperature control loop and the exact purpose of its over-temperature protection.
> The four parts are the sensor bulb, capillary tube, bellows (or piston) actuator, and control valve. Over-temperature protection absorbs excess liquid expansion above setpoint to protect the control system itself (bellows and actuator) from irreversible mechanical damage.
