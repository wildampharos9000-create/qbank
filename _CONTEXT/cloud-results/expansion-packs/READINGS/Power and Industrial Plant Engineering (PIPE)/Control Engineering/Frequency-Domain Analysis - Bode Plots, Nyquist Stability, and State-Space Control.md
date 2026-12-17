---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Control Engineering
semester: 4th Year - 1st Semester
topic: "Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control"
subtopic:
  - "Bode plot construction, identification & frequency-domain specs"
  - "Nyquist stability, time delays & non-minimum-phase systems"
  - "Frequency-domain compensation (lead, lag, lead-lag)"
  - "State-space pole placement, observers & reference tracking"
concepts:
  - experimental sinusoidal frequency response and Bode system identification
  - low-frequency Bode asymptotes, System Type N, and static error constants (Kp, Kv, Ka)
  - exact Bode corner corrections and underdamped quadratic resonant peak (Mr, wr)
  - closed-loop bandwidth (wBW), resonant peak, and time-domain damping bridges
  - sensitivity S(jw) and complementary sensitivity T(jw) loop-shaping trade-off
  - constant-M circles and Nichols chart mapping
  - Nyquist D-contour indentations for poles at the origin
  - Nyquist stability criterion Z = N + P for open-loop unstable and conditionally stable plants
  - pure time delay (e^-Ls), maximum tolerable dead time (Lmax), and non-minimum-phase RHP zeros
  - Bode phase-lead, phase-lag, and lead-lag compensator design
  - similarity transformations, modal diagonalization, and invariance of eigenvalues
  - Ackermann's formula for full-state feedback pole placement
  - DC reference pre-gain scaling (N_bar) and integral-action state augmentation
  - full-order Luenberger state observer design and controller-observer duality
  - the Separation Principle and Linear Quadratic Regulator (LQR) optimal control margins
sources:
  - "Katsuhiko Ogata, Modern Control Engineering (5th ed., Prentice Hall), Ch. 7, 9-10"
  - "Norman S. Nise, Control Systems Engineering (8th ed., Wiley), Ch. 10-12"
  - "Richard C. Dorf & Robert H. Bishop, Modern Control Systems (13th ed., Pearson), Ch. 8-11"
  - "Gene F. Franklin, J. David Powell & Abbas Emami-Naeini, Feedback Control of Dynamic Systems (8th ed., Pearson), Ch. 6-7"
  - "Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp & Francis J. Doyle III, Process Dynamics and Control (4th ed., Wiley), Ch. 14"
  - "CHED Memorandum Order No. 97, s. 2017 (BSME Control Engineering course syllabus)"
status: unread
board-subject: PIPE
tags:
  - control-engineering
  - frequency-response
  - bode-plot
  - nyquist
  - lead-lag-compensator
  - state-space
  - ackermann
  - luenberger-observer
  - separation-principle
  - reading-pack
needs:
  - "[[Modeling, stability & PID controllers]]"
---

# Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control

> [!abstract] Overview
> - **Section 1 (Experimental Bode construction and system identification):** Reading System Type $N$ and static error constants ($K_p, K_v, K_a$) from low-frequency asymptotes, exact Bode magnitude and phase corrections, underdamped quadratic resonance, and extracting an unknown transfer function from a measured Bode plot (Worked Example 1).
> - **Section 2 (Closed-loop frequency response, bandwidth, and sensitivity):** Closed-loop resonant peak $M_r$, resonant frequency $\omega_r$, and $-3\text{ dB}$ bandwidth $\omega_{BW}$, time-domain bridges to $\zeta, \omega_n, \%OS$, and $t_s$, sensitivity trade-off $S(j\omega) + T(j\omega) = 1$, and constant-$M$ / Nichols charts (Worked Example 2).
> - **Section 3 (General Nyquist stability, open-loop unstable plants, and time delays):** Indented Nyquist $D$-contours for poles at the origin, applying $Z = N + P$ when $P > 0$, conditional stability, non-minimum-phase RHP zeros, and exact maximum tolerable dead time $L_{\max}$ (Worked Example 3).
> - **Section 4 (Frequency-domain compensator design):** Designing phase-lead, phase-lag, and lead-lag compensators directly on Bode plots to meet simultaneous steady-state accuracy and phase-margin targets (Worked Example 4).
> - **Section 5 (State-space pole placement, Ackermann's formula, and tracking):** Similarity transformations and modal invariance, Ackermann's formula for arbitrary non-canonical controllable plants, DC reference pre-gain $\bar{N}$, and integral-action servo augmentation (Worked Example 5).
> - **Section 6 (Luenberger observers, the Separation Principle, and LQR intuition):** Reconstructing unmeasured internal states from output measurements, controller-observer duality, proving independent pole assignment via the Separation Principle, and Linear Quadratic Regulator (LQR) robustness margins (Worked Example 6).
> - **Practice and reference tools:** Seven folded self-checks (Section 7), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index and figure specifications).

**Sources.** This pack extends [[Modeling, stability & PID controllers]] using standard undergraduate control references cited by chapter: Katsuhiko Ogata, *Modern Control Engineering* (5th ed., Prentice Hall, Ch. 7, 9, 10), cited as *(Ogata Ch. n)*; Norman S. Nise, *Control Systems Engineering* (8th ed., Wiley, Ch. 10, 11, 12), cited as *(Nise Ch. n)*; Richard C. Dorf and Robert H. Bishop, *Modern Control Systems* (13th ed., Pearson, Ch. 8 to 11), cited as *(Dorf & Bishop Ch. n)*; Gene F. Franklin, J. David Powell, and Abbas Emami-Naeini, *Feedback Control of Dynamic Systems* (8th ed., Pearson, Ch. 6, 7), cited as *(Franklin et al. Ch. n)*; Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp, and Francis J. Doyle III, *Process Dynamics and Control* (4th ed., Wiley, Ch. 14), cited as *(Seborg et al. Ch. n)*; and CHED Memorandum Order No. 97, Series of 2017, cited as *(CHED CMO 97 s. 2017)*.

**How to read this pack.** Sections 1 through 4 develop full frequency-domain analysis and design on top of the Bode asymptote table and basic stability margins introduced in [[Modeling, stability & PID controllers]] Section 5. Sections 5 and 6 extend the state-space foundations of [[Modeling, stability & PID controllers]] Sections 1 and 2 from simple $2 \times 2$ companion-matrix pole placement to general Ackermann design, reference tracking, state observers, and optimal control. Work through Sections 1 and 2 before Section 4, because lead-lag compensator design depends on reading $K_v$, phase margin, and bandwidth directly from Bode plots.

**Assumed background.** Basic Bode straight-line building blocks, Gain Margin ($GM$), Phase Margin ($PM$), basic Nyquist equation $Z = N + P$, state-space matrices $(A, B, C, D)$, state transition matrix $\Phi(t) = e^{At}$, and Kalman controllability ($\mathcal{C}$) and observability ($\mathcal{O}$) rank tests from [[Modeling, stability & PID controllers]]; System Type $N$, static error constants ($K_p, K_v, K_a$), and canonical second-order step specifications ($\zeta, \omega_n, \%OS, t_s$) from [[Control systems]]. Advanced multivariable plant strategies continue in [[Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional)]].

## 1. Experimental Bode construction and system identification

Walk onto a turbine test stand or a hydraulic press commissioning bay. Inside the electro-hydraulic servo actuator sit a proportional spool valve, oil compressibility in the cylinder chambers, seal friction, and a heavy steel piston rod. Calculating every leakage coefficient and bulk modulus from first principles takes days and still drifts as oil warms up. Instead, a test engineer connects a dynamic signal analyzer that injects a small swept-sine command $u(t) = A\sin(\omega t)$ from $0.1\text{ rad/s}$ up to $200\text{ rad/s}$ and records the steady-state amplitude ratio $|G(j\omega)|$ and phase shift $\angle G(j\omega)$ at each frequency. Plotting those two measured curves on a Bode diagram lets the engineer identify the plant's transfer function, resonant frequency, and steady-state tracking capability directly from hardware data *(Ogata Ch. 7; Franklin et al. Ch. 6)*.

### 1.1 Exact Bode corrections and underdamped quadratic resonance

In [[Modeling, stability & PID controllers]] Section 5.1, we assembled straight-line Bode asymptotes from normalized Bode (time-constant) factors $(1 + j\omega/\omega_c)^{\pm 1}$. Straight-line asymptotes are fast to sketch, but accurate stability margins and system identification require knowing where the exact curve departs from the straight lines *(Ogata Ch. 7; Nise Ch. 10)*:

| Factor | Frequency | Magnitude correction (Exact $-$ Asymptote) | Phase (exact) |
|---|---|---|---|
| Real pole $(1 + j\omega/\omega_c)^{-1}$ | $0.5\omega_c$ | $-0.97\text{ dB} \approx -1.0\text{ dB}$ | $-26.6^\circ$ |
| Real pole $(1 + j\omega/\omega_c)^{-1}$ | $\omega_c$ | $-3.01\text{ dB} \approx -3.0\text{ dB}$ | $-45.0^\circ$ |
| Real pole $(1 + j\omega/\omega_c)^{-1}$ | $2\omega_c$ | $-0.97\text{ dB} \approx -1.0\text{ dB}$ | $-63.4^\circ$ |
| Real zero $(1 + j\omega/\omega_c)$ | $0.5\omega_c, \omega_c, 2\omega_c$ | $+1.0\text{ dB}, +3.0\text{ dB}, +1.0\text{ dB}$ | $+26.6^\circ, +45.0^\circ, +63.4^\circ$ |
| Quadratic pole $[1 + j2\zeta(\omega/\omega_n) - (\omega/\omega_n)^2]^{-1}$ | $\omega_n$ | $-20\log_{10}(2\zeta)\text{ dB}$ | $-90.0^\circ$ |

Look closely at the last row. For a quadratic pole pair evaluated right at $\omega = \omega_n$, the real part $1 - (\omega/\omega_n)^2$ vanishes and the denominator simplifies to $j2\zeta$. The exact magnitude at $\omega = \omega_n$ is therefore $1/(2\zeta)$, which sits **$-20\log_{10}(2\zeta)$ dB** relative to the $0\text{ dB}$ asymptote corner. Values of $\zeta < 0.5$ push the curve **above** the corner into a resonant bump, $\zeta = 0.5$ puts it directly on the corner ($0\text{ dB}$ error), and $\zeta > 0.5$ drops it below the corner *(Ogata Ch. 7; Dorf & Bishop Ch. 8)*.

> [!tip] Quick fact
> For a quadratic pole factor, a true **resonant peak** ($M_r > 1$, or $M_{r,\text{dB}} > 0\text{ dB}$) occurs only when **$\zeta < 1/\sqrt{2} \approx 0.707$**. At $\omega = \omega_n$, the magnitude equals $1/(2\zeta)$, which is close to the true peak $M_r = 1/(2\zeta\sqrt{1-\zeta^2})$ for light damping ($\zeta \le 0.3$) *(Ogata Ch. 7; Nise Ch. 10)*.

### 1.2 Reading System Type and static error constants from low-frequency asymptotes

Recall from [[Control systems]] Section 5 that a unity-feedback plant written in Bode time-constant form has the low-frequency behavior:

$$G(s) = \frac{K_{\text{Bode}}\prod (1 + s/\omega_{z,i})}{s^N \prod (1 + s/\omega_{p,j})} \implies G(j\omega) \approx \frac{K_{\text{Bode}}}{(j\omega)^N} \qquad (\omega \ll \text{lowest corner})$$

Because all $(1 + j\omega/\omega_c)$ terms approach $1$ at low frequency, the **initial low-frequency slope** immediately reveals the **System Type $N$**, and the vertical position of that initial asymptote directly gives the static error constant ($K_p, K_v$, or $K_a$) *(Ogata Ch. 7; Nise Ch. 10)*:

> [!info] Low-frequency Bode identification of System Type and error constants
> - **Type 0 ($N = 0$):** Initial slope is **$0\text{ dB/dec}$** (flat horizontal line) at height $20\log_{10} K_p$, where $K_p = K_{\text{Bode}}$.
> - **Type 1 ($N = 1$):** Initial slope is **$-20\text{ dB/dec}$**. Extending this initial line (ignoring later corners) hits **$0\text{ dB}$ at $\omega = K_v$**, and its height at $\omega = 1\text{ rad/s}$ equals **$20\log_{10} K_v$**.
> - **Type 2 ($N = 2$):** Initial slope is **$-40\text{ dB/dec}$**. Extending this initial line hits **$0\text{ dB}$ at $\omega = \sqrt{K_a}$**, and its height at $\omega = 1\text{ rad/s}$ equals **$20\log_{10} K_a$**.
>
> *(Ogata Ch. 7; Dorf & Bishop Ch. 8)*

### 1.3 Identifying $G(s)$ from a measured Bode plot

To extract a transfer function from an experimental or sketched Bode plot, walk from low frequency to high frequency in four steps *(Nise Ch. 10; Franklin et al. Ch. 6)*:

1. **Read System Type $N$ and $K_{\text{Bode}}$** from the initial slope ($-20N\text{ dB/dec}$) and the asymptote magnitude at $\omega = 1\text{ rad/s}$ (or its $0\text{ dB}$ intercept).
2. **Locate each breakpoint $\omega_c$** and measure the **slope change** $\Delta m$: a change of $-20\text{ dB/dec}$ indicates a first-order pole $(1 + s/\omega_c)^{-1}$; $+20\text{ dB/dec}$ indicates a first-order zero $(1 + s/\omega_c)$; $-40\text{ dB/dec}$ indicates either a double real pole or an underdamped quadratic pole pair.
3. **Estimate $\zeta$ at any $-40\text{ dB/dec}$ corner** from the vertical bump $\Delta M_{\text{dB}}$ above the asymptotic corner at $\omega = \omega_n$: since $\Delta M_{\text{dB}} = -20\log_{10}(2\zeta)$, solve $\zeta = \frac{1}{2}\cdot 10^{-\Delta M_{\text{dB}}/20}$.
4. **Check phase for non-minimum-phase factors.** A minimum-phase system has a unique phase curve tied to its magnitude slope (each $-20\text{ dB/dec}$ pole contributes $-90^\circ$ asymptotically). If measured phase lags *more* than the minimum-phase magnitude plot predicts, the plant contains a **right-half-plane (RHP) zero** or a **pure time delay** $e^{-Ls}$ *(Franklin et al. Ch. 6)*.

![[ce-fd-01-bode-identification-and-resonance.webp|580]]
*Computed Bode magnitude and phase plots for Worked Example 1 showing exact curves (solid blue), straight-line asymptotes (dashed red), the low-frequency $K_v = 10\text{ s}^{-1}$ intercept extension (dotted green), the $-3.0\text{ dB}$ first-order corner error at $\omega_1 = 2\text{ rad/s}$, and the $+6.0\text{ dB}$ quadratic resonant bump at $\omega_n = 20\text{ rad/s}$.*

> [!example] Worked Example 1. Bode System Identification, Static Error Constant, and Exact Resonance Check
> *(Adapted from Ogata Ch. 7 and Nise Ch. 10)*
>
> A swept-sine test on a unity-feedback electro-hydraulic actuator produces an asymptotic Bode magnitude plot with these measured features:
> - For $\omega < 2\text{ rad/s}$, the asymptote slopes at **$-20\text{ dB/dec}$** and passes through **$+20.0\text{ dB}$ at $\omega = 1\text{ rad/s}$**.
> - At $\omega_1 = 2\text{ rad/s}$, the slope changes to **$-40\text{ dB/dec}$**, and the exact curve sits $3.0\text{ dB}$ below the corner.
> - At $\omega_2 = 20\text{ rad/s}$, the slope changes to **$-80\text{ dB/dec}$**, and the exact curve peaks **$+6.02\text{ dB}$ above** the asymptotic corner.
> - The measured phase approaches $-90^\circ$ as $\omega \to 0$ and $-360^\circ$ as $\omega \to \infty$ (minimum-phase).
>
> **(a)** Identify the transfer function $G(s)$ in Bode time-constant form and state its System Type and velocity error constant $K_v$.
> **(b)** Compute the exact magnitude (in dB) and exact phase (in degrees) of $G(j\omega)$ at $\omega = 2\text{ rad/s}$ and $\omega = 20\text{ rad/s}$.
> **(c)** Compute the true resonant peak $M_r$ (ratio and dB) and resonant frequency $\omega_r$ of the quadratic pole factor alone.
>
> **Basis:** Minimum-phase LTI SISO system; unity feedback.
>
> **Part (a) Step 1: Identify System Type $N$ and $K_v$ from the low-frequency line.**
> Initial slope $= -20\text{ dB/dec} \implies N = 1$ (Type 1 system, one integrator $1/s$).
> Height at $\omega = 1\text{ rad/s}$:
>
> $$20\log_{10} K_v = 20.0\text{ dB} \implies K_v = 10^{20.0/20} = 10\text{ s}^{-1}$$
>
> **Part (a) Step 2: Identify breakpoints and quadratic damping ratio $\zeta$.**
> At $\omega_1 = 2\text{ rad/s}$: slope drops by $-20\text{ dB/dec}$ (from $-20$ to $-40\text{ dB/dec}$) with $-3.0\text{ dB}$ error $\implies$ simple real pole $(1 + s/2)^{-1}$.
> At $\omega_2 = 20\text{ rad/s}$: slope drops by $-40\text{ dB/dec}$ (from $-40$ to $-80\text{ dB/dec}$) $\implies$ quadratic pole pair with $\omega_n = 20\text{ rad/s}$.
> From the $+6.02\text{ dB}$ bump above the corner at $\omega = \omega_n$:
>
> $$-20\log_{10}(2\zeta) = +6.02\text{ dB} \implies 2\zeta = 10^{-6.02/20} = 0.500 \implies \zeta = 0.25$$
>
> Assembling $G(s)$ in Bode form:
>
> $$G(s) = \frac{10}{s\left(1 + \dfrac{s}{2}\right)\left(1 + 2(0.25)\dfrac{s}{20} + \left(\dfrac{s}{20}\right)^2\right)} = \frac{10}{s(1 + 0.5s)(1 + 0.025s + 0.0025s^2)}$$
>
> Phase check: $-90^\circ$ (integrator) $- 90^\circ$ (real pole) $- 180^\circ$ (quadratic pole) $= -360^\circ$ as $\omega \to \infty$. This agrees with the measured high-frequency phase.
>
> **Part (b) Step 3: Exact magnitude and phase at $\omega = 2\text{ rad/s}$.**
> Ratio $\omega/\omega_n = 2/20 = 0.1$:
>
> $$|G(j2)| = \frac{10}{(2)\sqrt{1 + 1^2}\sqrt{(1 - 0.1^2)^2 + (2\cdot 0.25\cdot 0.1)^2}} = \frac{10}{2(1.4142)\sqrt{0.9801 + 0.0025}} = \frac{10}{2.8284(0.9913)} = 3.567$$
>
> $$|G(j2)|_{\text{dB}} = 20\log_{10}(3.567) = +11.05\text{ dB}$$
>
> (Note: the asymptote at $\omega = 2$ is $20\log_{10}(10/2) = 13.98\text{ dB}$, so the exact curve sits $2.93\text{ dB}$ below it.)
> Exact phase at $\omega = 2\text{ rad/s}$:
>
> $$\angle G(j2) = -90^\circ - \tan^{-1}(1) - \tan^{-1}\!\left(\frac{0.05}{0.99}\right) = -90^\circ - 45.00^\circ - 2.89^\circ = -137.89^\circ$$
>
> **Part (b) Step 4: Exact magnitude and phase at $\omega = 20\text{ rad/s}$.**
> At $\omega = \omega_n = 20\text{ rad/s}$, the quadratic denominator magnitude is simply $2\zeta = 0.500$ and its phase is $-90.00^\circ$:
>
> $$|G(j20)| = \frac{10}{(20)\sqrt{1 + 10^2}(0.500)} = \frac{10}{10\sqrt{101}} = 0.09950 \implies |G(j20)|_{\text{dB}} = 20\log_{10}(0.09950) = -20.04\text{ dB}$$
>
> $$\angle G(j20) = -90^\circ - \tan^{-1}(10) - 90^\circ = -90^\circ - 84.29^\circ - 90^\circ = -264.29^\circ$$
>
> **Part (c) Step 5: Quadratic factor resonant peak $M_r$ and resonant frequency $\omega_r$.**
> Since $\zeta = 0.25 < 0.707$:
>
> $$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}} = \frac{1}{2(0.25)\sqrt{1 - 0.0625}} = \frac{1}{0.5(0.9682)} = 2.066 \quad (+6.30\text{ dB})$$
>
> $$\omega_r = \omega_n\sqrt{1 - 2\zeta^2} = 20\sqrt{1 - 2(0.0625)} = 20\sqrt{0.875} = 18.71\text{ rad/s}$$
>
> > [!success] Answer
> > **(a)** Type 1 system, **$K_v = 10\text{ s}^{-1}$**, **$G(s) = \dfrac{10}{s(1 + 0.5s)(1 + 0.025s + 0.0025s^2)}$**.
> > **(b)** At $\omega = 2\text{ rad/s}$: **$+11.05\text{ dB}$**, **$-137.9^\circ$**; at $\omega = 20\text{ rad/s}$: **$-20.04\text{ dB}$**, **$-264.3^\circ$**.
> > **(c)** Quadratic factor alone: **$M_r = 2.066$ ($+6.30\text{ dB}$)** at **$\omega_r = 18.71\text{ rad/s}$**.

## 2. Closed-loop frequency response, bandwidth, and sensitivity

Open-loop Bode plots tell you whether a feedback loop will be stable, but the plant operator cares about the **closed-loop** behavior: how fast the boiler pressure or CNC spindle follows a command, how hard it rings after a sudden load change, and whether high-frequency vibration on the sensor cable shakes the actuator. Closed-loop frequency response translates those physical requirements into three numbers ($M_r$, $\omega_r$, and $\omega_{BW}$) and explains why no feedback controller can simultaneously reject disturbances and sensor noise at the same frequency *(Ogata Ch. 7; Franklin et al. Ch. 6)*.

### 2.1 Closed-loop bandwidth, resonant peak, and time-domain bridges

For a canonical underdamped unity-feedback closed-loop system:

$$T(s) = \frac{Y(s)}{R(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

evaluating $s = j\omega$ gives the exact closed-loop magnitude $|T(j\omega)| = \frac{1}{\sqrt{(1 - u^2)^2 + (2\zeta u)^2}}$, where $u = \omega/\omega_n$. Three frequency-domain performance metrics connect directly to the time-domain specifications in [[Control systems]] Section 4 *(Ogata Ch. 7; Nise Ch. 10)*:

> [!info] Closed-loop frequency specifications ($M_r$, $\omega_r$, $\omega_{BW}$)
> - **Closed-loop resonant peak ($M_r$):** the maximum magnitude of $|T(j\omega)|$. For $\zeta < 0.707$:
>   $$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}, \qquad \omega_r = \omega_n\sqrt{1 - 2\zeta^2}$$
>   For $\zeta \ge 0.707$, $|T(j\omega)|$ decreases monotonically from $1$ ($0\text{ dB}$), so $M_r = 1$ ($0\text{ dB}$) at $\omega_r = 0$.
> - **Closed-loop bandwidth ($\omega_{BW}$):** the frequency where $|T(j\omega)|$ drops to $1/\sqrt{2} \approx 0.707$ ($-3.01\text{ dB}$) below its DC gain $|T(j0)|$:
>   $$\omega_{BW} = \omega_n\sqrt{\left(1 - 2\zeta^2\right) + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$$
>
> *(Ogata Ch. 7; Nise Ch. 10)*

Notice how closely frequency-domain and time-domain performance track each other:
- **Damping link:** Both $M_r$ and step overshoot $\%OS$ depend *only* on $\zeta$. A design target of $M_r \le 1.3$ ($\approx +2.3\text{ dB}$) corresponds roughly to $\zeta \ge 0.42$ and $\%OS \le 23\%$.
- **Speed link:** Since $\omega_{BW}$ is proportional to $\omega_n$ (for $0.3 \le \zeta \le 0.8$, the ratio $\omega_{BW}/\omega_n$ stays between $1.45$ and $0.88$), doubling bandwidth halves rise time $t_r$ and settling time $t_s$ *(Nise Ch. 10; Dorf & Bishop Ch. 8)*.

> [!tip] Quick fact
> **Bandwidth-speed trade-off:** Larger $\omega_{BW}$ gives faster transient response ($t_s \propto 1/\omega_{BW}$), but admits more high-frequency sensor noise into the actuator. In practice, set $\omega_{BW}$ high enough to track the fastest real command, and roll off $|T(j\omega)|$ sharply above that frequency *(Nise Ch. 10)*.

### 2.2 Sensitivity $S(j\omega)$, complementary sensitivity $T(j\omega)$, and loop shaping

Consider a unity-feedback loop with open-loop transfer function $L(s) = G_c(s)G(s)$, reference $R(s)$, output load disturbance $D(s)$, and sensor noise $N_s(s)$. Using block-diagram superposition from [[Control systems]] Section 3:

$$Y(s) = \underbrace{\frac{L(s)}{1 + L(s)}}_{T(s)} R(s) + \underbrace{\frac{1}{1 + L(s)}}_{S(s)} D(s) - \underbrace{\frac{L(s)}{1 + L(s)}}_{T(s)} N_s(s)$$

The **sensitivity function** $S(s) = \frac{1}{1 + L(s)}$ governs tracking error ($E = S R$) and load-disturbance rejection. The **complementary sensitivity function** $T(s) = \frac{L(s)}{1 + L(s)}$ governs reference tracking and sensor-noise transmission. At every frequency $\omega$, they satisfy the exact algebraic identity *(Franklin et al. Ch. 6; Dorf & Bishop Ch. 9)*:

$$S(j\omega) + T(j\omega) = 1$$

Because $S$ and $T$ must sum to $1$ at every frequency, you cannot make both $|S(j\omega)| \ll 1$ and $|T(j\omega)| \ll 1$ at the *same* frequency. Loop shaping works only because real plant signals separate in frequency:
1. **Low frequencies ($\omega \ll \omega_{gc}$):** Setpoints and thermal/load disturbances vary slowly. Making $|L(j\omega)| \gg 1$ forces $|S(j\omega)| \approx 1/|L(j\omega)| \ll 1$ (tiny tracking error and strong disturbance rejection) and $|T(j\omega)| \approx 1$.
2. **Crossover band ($\omega \approx \omega_{gc}$):** Keep the slope of $|L(j\omega)|$ near **$-20\text{ dB/dec}$** for at least one decade around $\omega_{gc}$ so the phase stays well above $-180^\circ$ and avoids a dangerous resonant spike in both $|S|$ and $|T|$.
3. **High frequencies ($\omega \gg \omega_{gc}$):** Electrical noise and structural vibration live at high frequency. Rolling $|L(j\omega)|$ off sharply ($|L(j\omega)| \ll 1$) forces $|T(j\omega)| \approx |L(j\omega)| \ll 1$ and keeps sensor noise from chattering the control valve *(Franklin et al. Ch. 6)*.

### 2.3 Constant-$M$ circles and the Nichols chart

Before digital computers, engineers read closed-loop magnitude $M = |T(j\omega)| = \left|\frac{L(j\omega)}{1 + L(j\omega)}\right|$ directly from an open-loop polar or log-magnitude-phase plot. Setting $L(j\omega) = x + jy$ and $|L/(1+L)| = M$ produces a family of circles in the complex plane called **constant-$M$ circles** (for $M \ne 1$, centered at $x_c = -\frac{M^2}{M^2 - 1}, y_c = 0$ with radius $r_M = \left|\frac{M}{M^2 - 1}\right|$; for $M = 1$, the vertical line $x = -1/2$). Plotting open-loop $|L(j\omega)|_{\text{dB}}$ versus $\angle L(j\omega)$ on a **Nichols chart** displays these constant-$M$ and constant-$N$ (closed-loop phase) contours on rectangular axes: the highest $M$-contour touched tangentially by the open-loop curve equals the exact closed-loop resonant peak $M_r$, and the frequency at the tangent point is $\omega_r$ *(Ogata Ch. 7; Nise Ch. 10)*.

![[ce-fd-02-closed-loop-bandwidth-and-sensitivity.webp|580]]
*(a) Closed-loop magnitude $|T(j\omega)|_{\text{dB}}$ versus normalized frequency $\omega/\omega_n$ for five damping ratios, with $M_r = +3.7\text{ dB}$ and $\omega_{BW}/\omega_n = 1.42$ marked at $\zeta = 0.35$ (Worked Example 2a). (b) Loop-shaping trade-off showing $|S(j\omega)| \ll 1$ at low frequency for tracking and $|T(j\omega)| \ll 1$ at high frequency for noise rejection.*

> [!example] Worked Example 2. Closed-Loop Resonant Peak, Bandwidth, and Reverse Frequency Design
> *(Adapted from Nise Ch. 10 and Ogata Ch. 7)*
>
> **(a)** A unity-feedback servo positioning loop has a canonical second-order closed-loop transfer function with $\omega_n = 10\text{ rad/s}$ and $\zeta = 0.35$. Compute its resonant peak $M_r$ (ratio and dB), resonant frequency $\omega_r$, $-3\text{ dB}$ bandwidth $\omega_{BW}$, step overshoot $\%OS$, and $2\%$ settling time $t_s$.
> **(b)** Redesign the loop so that its closed-loop frequency response meets **$M_r \le 1.25$** ($+1.94\text{ dB}$) and **$\omega_{BW} \ge 12\text{ rad/s}$**. Find the minimum required $\zeta$ and $\omega_n$, and verify the resulting $\%OS$ and $t_s(2\%)$.
>
> **Basis:** Canonical unity-feedback second-order system $T(s) = \omega_n^2 / (s^2 + 2\zeta\omega_n s + \omega_n^2)$.
>
> **Part (a) Step 1: Resonant peak $M_r$ and resonant frequency $\omega_r$.**
> Because $\zeta = 0.35 < 0.707$, a resonant peak exists:
>
> $$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}} = \frac{1}{2(0.35)\sqrt{1 - 0.35^2}} = \frac{1}{0.70(0.9367)} = 1.525 \quad (+3.67\text{ dB})$$
>
> $$\omega_r = \omega_n\sqrt{1 - 2\zeta^2} = 10\sqrt{1 - 2(0.1225)} = 10\sqrt{0.755} = 8.69\text{ rad/s}$$
>
> **Part (a) Step 2: Bandwidth $\omega_{BW}$ and time-domain metrics.**
>
> $$\omega_{BW} = 10\sqrt{(1 - 0.245) + \sqrt{4(0.35)^4 - 4(0.35)^2 + 2}} = 10\sqrt{0.755 + \sqrt{0.0600 - 0.490 + 2}} = 10\sqrt{0.755 + 1.253} = 14.17\text{ rad/s}$$
>
> $$\%OS = 100\exp\!\left(\frac{-\pi(0.35)}{\sqrt{1 - 0.35^2}}\right) = 30.9\%, \qquad t_s(2\%) = \frac{4}{\zeta\omega_n} = \frac{4}{0.35(10)} = 1.14\text{ s}$$
>
> **Part (b) Step 3: Solve $M_r = 1.25$ for minimum $\zeta$.**
>
> $$\frac{1}{2\zeta\sqrt{1 - \zeta^2}} = 1.25 \implies \zeta\sqrt{1 - \zeta^2} = 0.40 \implies \zeta^2(1 - \zeta^2) = 0.16$$
>
> Letting $u = \zeta^2$: $u^2 - u + 0.16 = 0 \implies u = \dfrac{1 \pm \sqrt{1 - 0.64}}{2} = \dfrac{1 \pm 0.60}{2}$.
> Since $M_r > 1$ requires $\zeta < 0.707$ ($u < 0.5$), pick $u = 0.20$:
>
> $$\zeta = \sqrt{0.20} = 0.4472$$
>
> **Part (b) Step 4: Solve $\omega_{BW} = 12\text{ rad/s}$ for $\omega_n$ and check step metrics.**
> With $\zeta^2 = 0.20$:
>
> $$\frac{\omega_{BW}}{\omega_n} = \sqrt{(1 - 0.40) + \sqrt{4(0.04) - 4(0.20) + 2}} = \sqrt{0.60 + \sqrt{1.36}} = \sqrt{0.60 + 1.1662} = 1.329$$
>
> $$\omega_n = \frac{12\text{ rad/s}}{1.329} = 9.03\text{ rad/s}$$
>
> Resulting time-domain performance:
>
> $$\%OS = 100\exp\!\left(\frac{-\pi(0.4472)}{\sqrt{0.80}}\right) = 20.8\%, \qquad t_s(2\%) = \frac{4}{0.4472(9.03)} = 0.99\text{ s}$$
>
> > [!success] Answer
> > **(a)** **$M_r = 1.525$ ($+3.67\text{ dB}$)**, **$\omega_r = 8.69\text{ rad/s}$**, **$\omega_{BW} = 14.17\text{ rad/s}$**, $\%OS = 30.9\%$, $t_s = 1.14\text{ s}$.
> > **(b)** Minimum **$\zeta = 0.447$** and **$\omega_n = 9.03\text{ rad/s}$** (giving $\%OS = 20.8\%$ and $t_s = 0.99\text{ s}$).

## 3. General Nyquist stability, open-loop unstable plants, and time delays

Consider an active magnetic bearing levitating a high-speed turbine shaft, or an exothermic chemical reactor running near an unstable thermal equilibrium. Turn off the feedback controller and the rotor immediately slams into the backup bearing: the open-loop plant has a pole in the right-half $s$-plane ($P > 0$). Or consider a heat-exchanger outlet temperature sensor mounted $15\text{ m}$ downstream in a steam-water pipe: fluid takes $L = 6\text{ s}$ to travel from the exchanger to the thermowell and introduces a pure dead time $e^{-6s}$. In both cases, simple Bode-margin rules can mislead you, and Routh-Hurwitz cannot even handle $e^{-Ls}$ without polynomial approximation. The **Nyquist stability criterion** handles all three (open-loop unstable poles, poles on the $j\omega$-axis, and exact time delays) without approximation *(Ogata Ch. 7; Nise Ch. 10)*.

### 3.1 The Nyquist $D$-contour and $j\omega$-axis indentations

The Nyquist criterion maps a closed clockwise contour $\Gamma_s$ (the **$D$-contour**) enclosing the entire right-half $s$-plane through the open-loop function $L(s) = G(s)H(s)$ into the $L(s)$-plane, then applies Cauchy's argument principle $Z = N + P$ from [[Modeling, stability & PID controllers]] Section 5.3 *(Ogata Ch. 7; Dorf & Bishop Ch. 9)*.

What happens when $L(s)$ has $N_{\text{int}}$ poles right at the origin $s = 0$ (any Type 1 or Type 2 plant)? The contour $\Gamma_s$ cannot pass directly through a pole where $L(s) = \infty$. We detour around $s = 0$ along a tiny **counterclockwise** semicircle of radius $\epsilon \to 0^+$ inside the RHP (keeping the origin pole *outside* $\Gamma_s$, so it is not counted in $P$):

$$s = \epsilon e^{j\theta}, \qquad \theta: -90^\circ \to 0^\circ \to +90^\circ$$

Substituting $s = \epsilon e^{j\theta}$ into $L(s) \approx K_{\text{Bode}}/s^{N_{\text{int}}}$ gives:

$$L(\epsilon e^{j\theta}) \approx \frac{K_{\text{Bode}}}{\epsilon^{N_{\text{int}}}} e^{-j N_{\text{int}}\theta}$$

As $\theta$ sweeps $+180^\circ$ counterclockwise around the origin in the $s$-plane, $L(s)$ sweeps an **infinite-radius clockwise arc** of angle **$-180^\circ N_{\text{int}}$** in the $L(s)$-plane:
- **Type 1 ($N_{\text{int}} = 1$):** One clockwise $180^\circ$ arc at infinity connecting the $\omega = 0^-$ branch to the $\omega = 0^+$ branch.
- **Type 2 ($N_{\text{int}} = 2$):** One full clockwise $360^\circ$ circle at infinity.

> [!tip] Quick fact
> Forgetting to close the infinite-radius arc for poles at the origin is the number-one cause of wrong Nyquist encirclement counts on Type 1 and Type 2 plants. Always verify that the $\omega = 0^-$ end connects smoothly to the $\omega = 0^+$ end via a **clockwise** sweep of $180^\circ$ per integrator *(Ogata Ch. 7; Nise Ch. 10)*.

### 3.2 Open-loop unstable plants ($P > 0$) and conditional stability

Recall $Z = N + P$, where $P$ is the number of open-loop RHP poles of $L(s)$, $N$ is the net number of **clockwise** encirclements of $-1 + j0$ (counterclockwise encirclements are negative), and $Z$ is the number of closed-loop RHP poles. Closed-loop stability requires $Z = 0$, hence **$N = -P$** ($P$ **counterclockwise** encirclements of $-1 + j0$) *(Ogata Ch. 7; Nise Ch. 10)*.

Two physical consequences follow immediately:
1. **Stabilizing an open-loop unstable plant ($P > 0$):** If $K$ is too small, the Nyquist plot shrinks toward the origin and fails to encircle $-1 + j0$ ($N = 0 \implies Z = P > 0$, unstable). Increasing $K$ expands the plot outward until it wraps counterclockwise around $-1 + j0$ exactly $P$ times ($N = -P \implies Z = 0$, stable). Thus open-loop unstable plants often require a **minimum gain** $K > K_{\min}$ to stabilize.
2. **Conditionally stable systems:** If the Nyquist plot crosses the negative real axis more than once (say at $-a$ and $-b$ with $a < b$), scaling $K$ moves the critical point $-1/K$ across different regions of the plot. The closed-loop system is stable only inside a bounded gain window $K_{\min} < K < K_{\max}$; both lowering $K$ below $K_{\min}$ (for instance, actuator saturation reducing effective gain) and raising $K$ above $K_{\max}$ drive the loop unstable *(Dorf & Bishop Ch. 9)*.

### 3.3 Pure time delays and non-minimum-phase RHP zeros

Two physical phenomena degrade phase margin without changing the Bode magnitude curve at all *(Franklin et al. Ch. 6; Seborg et al. Ch. 14)*:

> [!info] Pure time delay ($e^{-Ls}$) and RHP zero ($1 - s/z$)
> - **Pure time delay (dead time):** $G_d(j\omega) = e^{-j\omega L}$ has exact magnitude $|G_d(j\omega)| = 1$ ($0\text{ dB}$) at every frequency, and linearly growing phase lag:
>   $$\angle e^{-j\omega L} = -\omega L\text{ rad} = -57.296\,\omega L\text{ deg}$$
>   Because $\omega_{gc}$ is unchanged by $e^{-j\omega L}$, a plant with un-delayed phase margin $PM_0$ (radians) remains closed-loop stable only for delays up to the **maximum tolerable dead time**:
>   $$L_{\max} = \frac{PM_0\text{ (rad)}}{\omega_{gc}}$$
> - **Non-minimum-phase RHP zero:** Comparing a LHP zero $(1 + s/z)$ against a RHP zero $(1 - s/z)$ (with $z > 0$): both have identical magnitude $\sqrt{1 + (\omega/z)^2}$, but the LHP zero adds $+90^\circ$ phase lead whereas the RHP zero adds **$-90^\circ$ phase lag** (and causes **inverse response**, where a step output initially moves in the *wrong* direction, as in boiler drum level shrink-and-swell) *(Seborg et al. Ch. 14; Franklin et al. Ch. 6)*.

![[ce-fd-03-nyquist-unstable-and-delay.webp|580]]
*(a) Nyquist plot of the open-loop unstable plant $L(s) = K(s+2)/(s-1)$ ($P = 1$) from Worked Example 3a: $K = 1.0$ encircles $(-1, 0)$ once counterclockwise ($N = -1 \implies Z = 0$, stable), whereas $K = 0.3$ misses $(-1, 0)$ ($N = 0 \implies Z = 1$, unstable). (b) Nyquist spirals of $2e^{-Ls}/(s+1)$ from Worked Example 3b showing phase margin shrinking from $120^\circ$ ($L = 0$) to $0^\circ$ at $L_{\max} = 1.21\text{ s}$.*

> [!example] Worked Example 3. Nyquist Stability of an Unstable Plant and Maximum Tolerable Time Delay
> *(Adapted from Ogata Ch. 7, Nise Ch. 10, and Seborg et al. Ch. 14)*
>
> **(a)** An open-loop unstable magnetic-bearing plant has unity-feedback loop transfer function:
>
> $$L(s) = \frac{K(s + 2)}{s - 1}, \qquad K > 0$$
>
> Sketch the Nyquist plot, determine $P$ and $N$ as a function of $K$, and find the exact range of $K$ for closed-loop stability. Verify algebraically.
> **(b)** A thermal heat-exchanger loop with pipe transport delay has open-loop transfer function:
>
> $$L(s) = \frac{2e^{-Ls}}{s + 1}$$
>
> Compute the gain crossover frequency $\omega_{gc}$, the un-delayed phase margin $PM_0$, and the exact maximum dead time $L_{\max}$ (in seconds) before closed-loop instability.
>
> **Basis:** Unity negative feedback ($1 + L(s) = 0$).
>
> **Part (a) Step 1: Count open-loop RHP poles $P$ and evaluate $L(j\omega)$.**
> Open-loop pole at $s = +1 \implies P = 1$.
> Rationalize $L(j\omega)$ by multiplying numerator and denominator by $(-1 - j\omega)$:
>
> $$L(j\omega) = K\,\frac{(2 + j\omega)(-1 - j\omega)}{(-1)^2 + \omega^2} = K\,\frac{(-2 + \omega^2) - j3\omega}{1 + \omega^2}$$
>
> **Part (a) Step 2: Trace key points and encirclement direction.**
> - At $\omega = 0$: $L(j0) = -2K$ (on the negative real axis).
> - For $0 < \omega < \infty$: $\text{Im}[L(j\omega)] = -\dfrac{3K\omega}{1 + \omega^2} < 0$, so the $\omega > 0$ branch sweeps through the lower half-plane from $-2K$ toward $+K$ (counterclockwise).
> - As $\omega \to \infty$: $L(j\infty) = +K$ (on the positive real axis).
> - Mirroring for $-\infty < \omega < 0$ completes a closed circle in the upper half-plane from $+K$ back to $-2K$ in the **counterclockwise** direction.
>
> **Part (a) Step 3: Apply $Z = N + P = 0$.**
> Since $P = 1$, stability requires $N = -1$ (one counterclockwise encirclement of $-1 + j0$). The circle encloses the real interval $(-2K, +K)$, so $-1 + j0$ lies inside the circle if and only if:
>
> $$-2K < -1 \implies K > 0.5$$
>
> Algebraic check: $1 + L(s) = 0 \implies (s - 1) + K(s + 2) = (1 + K)s + (2K - 1) = 0 \implies s = -\dfrac{2K - 1}{1 + K} < 0 \iff K > 0.5$.
>
> **Part (b) Step 4: Find $\omega_{gc}$ and un-delayed phase margin $PM_0$.**
> Because $|e^{-j\omega L}| = 1$ for all $\omega$:
>
> $$|L(j\omega_{gc})| = \frac{2}{\sqrt{1 + \omega_{gc}^2}} = 1 \implies 1 + \omega_{gc}^2 = 4 \implies \omega_{gc} = \sqrt{3} = 1.732\text{ rad/s}$$
>
> Un-delayed phase at $\omega_{gc}$: $\angle L_0(j\sqrt{3}) = -\tan^{-1}(\sqrt{3}) = -60.0^\circ$.
> Un-delayed phase margin:
>
> $$PM_0 = 180^\circ - 60.0^\circ = 120.0^\circ = \frac{2\pi}{3}\text{ rad} = 2.094\text{ rad}$$
>
> **Part (b) Step 5: Compute maximum tolerable dead time $L_{\max}$.**
> Stability is lost when the extra delay phase lag $\omega_{gc} L_{\max}$ consumes all of $PM_0$:
>
> $$L_{\max} = \frac{PM_0\text{ (rad)}}{\omega_{gc}} = \frac{2\pi/3\text{ rad}}{\sqrt{3}\text{ rad/s}} = \frac{2\pi}{3\sqrt{3}}\text{ s} = 1.209\text{ s}$$
>
> > [!success] Answer
> > **(a)** $P = 1$; Nyquist plot is a counterclockwise circle crossing the real axis at $-2K$ and $+K$; closed-loop stable ($Z = 0, N = -1$) for **$K > 0.5$**.
> > **(b)** $\omega_{gc} = 1.732\text{ rad/s}$, $PM_0 = 120.0^\circ$ ($2.094\text{ rad}$), and maximum tolerable dead time **$L_{\max} = 1.21\text{ s}$**.

## 4. Frequency-domain compensator design (lead, lag, and lead-lag)

Suppose a unity-feedback plant $G(s) = K/[s(s+2)]$ must track a ramp command with steady-state error $\le 5\%$ ($K_v \ge 20\text{ s}^{-1}$). Setting $K = 40$ satisfies $K_v = 20$, but pushes the phase margin down to a fragile $18^\circ$ (severe ringing). Turning $K$ back down restores phase margin, but breaks the $K_v$ requirement. Gain adjustment alone cannot decouple low-frequency accuracy from crossover-frequency stability. Inserting a **dynamic compensator** $G_c(s)$ (implemented as an RC op-amp network or a digital difference equation inside a PLC) reshapes one frequency region without ruining the other *(Ogata Ch. 7; Nise Ch. 11)*.

### 4.1 Phase-lead compensator

A **phase-lead compensator** places a zero closer to the origin than its pole so that phase rises positively over a targeted mid-frequency band (like a band-limited PD controller that stops amplifying high-frequency noise) *(Ogata Ch. 7; Nise Ch. 11)*:

> [!info] Phase-lead compensator (Bode design relations)
> Written in Bode unity-DC-gain form (preserving $K_p$ or $K_v$ once $K$ is set):
>
> $$G_c(s) = \frac{1 + \alpha T s}{1 + T s} \qquad (\alpha > 1)$$
>
> *(Notation note: Ogata Ch. 7 writes $G_c(s) = K_c \alpha \frac{Ts + 1}{\alpha Ts + 1}$ with $0 < \alpha < 1$; Nise Ch. 11 writes $\alpha > 1$ as above. Here $\alpha = \omega_p / \omega_z > 1$ always equals the pole-to-zero frequency ratio, and $a = 1/\alpha < 1$ is its reciprocal.)*
>
> - **Maximum phase lead ($\phi_m$)** and the frequency where it occurs ($\omega_m$, geometric mean of $\omega_z = 1/(\alpha T)$ and $\omega_p = 1/T$):
>   $$\sin\phi_m = \frac{\alpha - 1}{\alpha + 1} \iff \alpha = \frac{1 + \sin\phi_m}{1 - \sin\phi_m}, \qquad \omega_m = \frac{1}{T\sqrt{\alpha}} = \sqrt{\omega_z \omega_p}$$
> - **Magnitude boost at $\omega_m$:** $|G_c(j\omega_m)| = \sqrt{\alpha}$, or **$+10\log_{10}\alpha\text{ dB}$** (exactly half of its high-frequency boost $+20\log_{10}\alpha\text{ dB}$).
>
> *(Ogata Ch. 7; Nise Ch. 11)*

**Five-step Bode phase-lead design procedure** *(Ogata Ch. 7; Nise Ch. 11)*:
1. Set open-loop gain $K$ to meet the steady-state error specification ($K_p, K_v$, or $K_a$).
2. Evaluate the uncompensated phase margin $PM_{\text{un}}$. Compute the needed phase lead with a **$5^\circ$ to $12^\circ$ safety margin** (because the lead compensator pushes $\omega_{gc}$ upward where the uncompensated plant has more lag): $\phi_m = PM_{\text{spec}} - PM_{\text{un}} + (5^\circ\text{ to }12^\circ)$.
3. Compute $\alpha = \frac{1 + \sin\phi_m}{1 - \sin\phi_m}$. (Keep $\phi_m \le 60^\circ$, i.e., $\alpha \le 14$, per single stage to avoid excessive high-frequency noise gain.)
4. Place $\omega_m$ right at the **new gain crossover frequency** $\omega_{gc,\text{new}}$: find the frequency where the uncompensated plant has magnitude **$|G(j\omega_m)|_{\text{dB}} = -10\log_{10}\alpha\text{ dB}$** (i.e., $|G(j\omega_m)| = 1/\sqrt{\alpha}$), so that adding the compensator's $+10\log_{10}\alpha\text{ dB}$ sets $|G_c(j\omega_m)G(j\omega_m)| = 0\text{ dB}$.
5. Compute $T = \frac{1}{\omega_m\sqrt{\alpha}}$, zero $\omega_z = \frac{1}{\alpha T}$, and pole $\omega_p = \frac{1}{T}$. Verify the exact compensated $PM$ at $\omega_m$.

### 4.2 Phase-lag compensator

A **phase-lag compensator** works by the opposite strategy: instead of adding phase lead at high frequency, it **attenuates high-frequency gain** to pull the gain crossover frequency $\omega_{gc}$ *down* to a lower frequency where the uncompensated plant already has ample phase margin (like a band-limited PI controller) *(Ogata Ch. 7; Nise Ch. 11)*:

$$G_c(s) = \frac{1 + T s}{1 + \beta T s} \qquad (\beta > 1)$$

**Four-step Bode phase-lag design procedure** *(Ogata Ch. 7; Nise Ch. 11)*:
1. Set $K$ to meet the steady-state error specification ($K_p$ or $K_v$).
2. Find the new desired gain crossover frequency $\omega_{gc,\text{new}}$ where the uncompensated plant phase already equals $-180^\circ + PM_{\text{spec}} + 5^\circ$ (the extra $5^\circ$ budgets for slight residual lag from the compensator).
3. Measure the uncompensated magnitude $M_{\text{dB}} = |G(j\omega_{gc,\text{new}})|_{\text{dB}}$ and set the lag attenuation ratio $\beta = 10^{M_{\text{dB}}/20}$ so that $-20\log_{10}\beta$ drops the curve to $0\text{ dB}$ right at $\omega_{gc,\text{new}}$.
4. Place the compensator zero one decade below $\omega_{gc,\text{new}}$: $\omega_z = 1/T = 0.1\,\omega_{gc,\text{new}}$ (keeping residual phase lag at $\omega_{gc,\text{new}}$ under $\tan^{-1}(0.1) \approx 5.7^\circ$) and pole at $\omega_p = 1/(\beta T) = \omega_z/\beta$.

### 4.3 Comparing lead, lag, and lead-lag compensators

| Property | Phase-Lead ($\alpha > 1$) | Phase-Lag ($\beta > 1$) | Lead-Lag (cascaded) |
|---|---|---|---|
| **Pole-zero order** | Zero closer to origin ($\omega_z < \omega_p$) | Pole closer to origin ($\omega_p < \omega_z$) | Lag pair at low $\omega$; lead pair near $\omega_{gc}$ |
| **Mechanism** | Adds $+\phi_m$ phase lead near $\omega_{gc}$ | Attenuates gain by $-20\log_{10}\beta$ to lower $\omega_{gc}$ | Combines high low-$\omega$ gain with fast crossover |
| **Effect on $\omega_{gc}$ & $\omega_{BW}$** | **Increases** (faster rise/settling time) | **Decreases** (slower transient response) | **Increases** or meets exact target |
| **High-frequency noise** | Amplifies noise by factor $\alpha$ | **Attenuates** noise by factor $\beta$ | Moderate (balanced) |
| **Best physical use** | Fast servos needing more damping and speed | Noisy thermal/process loops needing low steady-state error | Strict specs on *both* $K_v$ and fast, well-damped response |

![[ce-fd-04-lead-lag-bode-design.webp|580]]
*Computed Bode magnitude and phase plots for Worked Example 4 comparing the uncompensated plant $G(s) = 40/[s(s+2)]$ (dashed red, $PM = 18.0^\circ$ at $\omega_{gc} = 6.17\text{ rad/s}$) against the lead-compensated loop (solid blue, $PM = 50.6^\circ$ at $\omega_{gc,\text{new}} = \omega_m = 8.95\text{ rad/s}$).*

> [!example] Worked Example 4. Bode Phase-Lead Compensator Design
> *(Adapted from Ogata Ch. 7 and Nise Ch. 11)*
>
> A unity-feedback motor positioning plant has open-loop transfer function:
>
> $$G(s) = \frac{K}{s(s + 2)}$$
>
> Design a unity-DC-gain phase-lead compensator $G_c(s) = \dfrac{1 + \alpha T s}{1 + T s}$ so that the closed-loop system achieves a velocity error constant **$K_v = 20\text{ s}^{-1}$** and a phase margin **$PM \ge 50^\circ$**. Verify the exact compensated phase margin.
>
> **Basis:** Minimum-phase Type 1 plant; unity feedback; unity-DC-gain lead stage preserves $K_v$.
>
> **Step 1: Set $K$ from $K_v = 20\text{ s}^{-1}$ and find uncompensated $PM$.**
>
> $$K_v = \lim_{s \to 0} s\,G(s) = \frac{K}{2} = 20\text{ s}^{-1} \implies K = 40$$
>
> Find uncompensated $\omega_{gc}$ from $|G(j\omega)| = \dfrac{40}{\omega\sqrt{\omega^2 + 4}} = 1$:
>
> $$\omega^4 + 4\omega^2 - 1600 = 0 \implies \omega^2 = \frac{-4 + \sqrt{16 + 6400}}{2} = 38.05 \implies \omega_{gc,\text{un}} = 6.168\text{ rad/s}$$
>
> Uncompensated phase and phase margin:
>
> $$\angle G(j6.168) = -90^\circ - \tan^{-1}\!\left(\frac{6.168}{2}\right) = -90^\circ - 72.04^\circ = -162.04^\circ$$
>
> $$PM_{\text{un}} = 180^\circ - 162.04^\circ = 17.96^\circ$$
>
> **Step 2: Choose required phase lead $\phi_m$ and compute $\alpha$.**
> Required boost $= 50^\circ - 17.96^\circ = 32.04^\circ$. Adding a $6^\circ$ safety margin gives $\phi_m = 38.0^\circ$:
>
> $$\alpha = \frac{1 + \sin 38.0^\circ}{1 - \sin 38.0^\circ} = \frac{1 + 0.6157}{1 - 0.6157} = 4.204 \qquad (a = 1/\alpha = 0.2379)$$
>
> Lead magnitude boost at $\omega_m$: $+10\log_{10}(4.204) = +6.24\text{ dB}$ (ratio $\sqrt{\alpha} = 2.050$).
>
> **Step 3: Find $\omega_m = \omega_{gc,\text{new}}$ where $|G(j\omega_m)| = 1/\sqrt{\alpha}$.**
>
> $$\frac{40}{\omega_m\sqrt{\omega_m^2 + 4}} = \frac{1}{\sqrt{4.204}} \implies \omega_m^4 + 4\omega_m^2 - 1600(4.204) = 0$$
>
> $$\omega_m^2 = \frac{-4 + \sqrt{16 + 26905.6}}{2} = 80.02 \implies \omega_m = 8.946\text{ rad/s}$$
>
> **Step 4: Compute compensator time constant $T$, zero $\omega_z$, and pole $\omega_p$.**
>
> $$T = \frac{1}{\omega_m\sqrt{\alpha}} = \frac{1}{8.946(2.050)} = 0.05452\text{ s}$$
>
> $$\omega_z = \frac{1}{\alpha T} = 4.363\text{ rad/s}, \qquad \omega_p = \frac{1}{T} = 18.34\text{ rad/s}$$
>
> $$G_c(s) = \frac{1 + 0.2292 s}{1 + 0.05452 s} = 4.204\,\frac{s + 4.363}{s + 18.34}$$
>
> **Step 5: Verify exact compensated magnitude and phase margin at $\omega_m = 8.946\text{ rad/s}$.**
> By construction, $|G_c(j\omega_m)G(j\omega_m)| = \sqrt{\alpha}(1/\sqrt{\alpha}) = 1.000$ ($0\text{ dB}$).
> Exact compensated phase at $\omega_m = 8.946\text{ rad/s}$:
>
> $$\angle L_{\text{comp}}(j8.946) = -90^\circ - \tan^{-1}\!\left(\frac{8.946}{2}\right) + \tan^{-1}\!\left(\frac{8.946}{4.363}\right) - \tan^{-1}\!\left(\frac{8.946}{18.34}\right)$$
>
> $$\angle L_{\text{comp}}(j8.946) = -90^\circ - 77.40^\circ + 64.00^\circ - 26.00^\circ = -129.40^\circ$$
>
> $$PM_{\text{comp}} = 180^\circ - 129.40^\circ = 50.60^\circ \ge 50^\circ \quad (\text{meets spec})$$
>
> > [!success] Answer
> > Required gain **$K = 40$** and phase-lead compensator **$G_c(s) = \dfrac{1 + 0.229s}{1 + 0.0545s}$** ($\alpha = 4.20$, $\omega_z = 4.36\text{ rad/s}$, $\omega_p = 18.34\text{ rad/s}$), which raises gain crossover to **$\omega_{gc,\text{new}} = 8.95\text{ rad/s}$** and lifts phase margin from $18.0^\circ$ to **$50.6^\circ$**.

## 5. State-space pole placement, Ackermann's formula, and reference tracking

In [[Modeling, stability & PID controllers]] Section 2.3, we placed closed-loop poles on a $2 \times 2$ controllable canonical matrix by equating polynomial coefficients. Real mechanical models built from Newton's laws or thermal energy balances (such as a two-tank heater, an inverted pendulum, or a coupled turbine-generator shaft) rarely arrive in companion form. For a non-canonical $3 \times 3$ or $4 \times 4$ matrix, expanding $\det(sI - (A - BK))$ symbolically is tedious and error-prone. Two algebraic tools solve this cleanly: **similarity transformations** (explaining why dynamics do not depend on coordinate choice) and **Ackermann's formula** (computing $K$ directly from $A, B$, and $\mathcal{C}^{-1}$) *(Ogata Ch. 10; Nise Ch. 12)*.

### 5.1 Similarity transformations and modal invariance

Suppose we change state coordinates via any invertible constant matrix $P$ ($\det P \ne 0$): $\mathbf{x} = P\bar{\mathbf{x}}$. Substituting into $\dot{\mathbf{x}} = A\mathbf{x} + Bu$ and $y = C\mathbf{x} + Du$ yields an equivalent state-space model in the new coordinates *(Ogata Ch. 9; Franklin et al. Ch. 7)*:

$$\dot{\bar{\mathbf{x}}} = \bar{A}\bar{\mathbf{x}} + \bar{B}u, \qquad y = \bar{C}\bar{\mathbf{x}} + Du$$

$$\bar{A} = P^{-1}AP, \qquad \bar{B} = P^{-1}B, \qquad \bar{C} = CP$$

Three physical invariants never change under a similarity transformation:
1. **Characteristic polynomial and eigenvalues:** $\det(sI - P^{-1}AP) = \det(sI - A)$. Internal stability depends on the physical plant regardless of the chosen coordinate basis.
2. **Transfer function:** $\bar{C}(sI - \bar{A})^{-1}\bar{B} + D = C(sI - A)^{-1}B + D$.
3. **Controllability and observability ranks:** $\text{rank}(\bar{\mathcal{C}}) = \text{rank}(\mathcal{C})$ and $\text{rank}(\bar{\mathcal{O}}) = \text{rank}(\mathcal{O})$.

When $A$ has $n$ linearly independent eigenvectors, forming $P = [\mathbf{v}_1 \;\; \mathbf{v}_2 \;\; \dots \;\; \mathbf{v}_n]$ turns $\bar{A} = P^{-1}AP = \text{diag}(\lambda_1, \lambda_2, \dots, \lambda_n)$ into **modal (diagonal) canonical form**, completely decoupling every natural mode so you can inspect controllability (no zero row in $\bar{B}$) and observability (no zero column in $\bar{C}$) by eye *(Ogata Ch. 9; Nise Ch. 12)*.

### 5.2 Ackermann's formula for full-state feedback

If $(A, B)$ is completely state controllable ($\text{rank}(\mathcal{C}) = n$), the Cayley-Hamilton theorem (every square matrix satisfies its own characteristic equation) yields a direct closed-form equation for the state-feedback gain row vector $K$ in $u = -K\mathbf{x}$ that works on **any** coordinate basis without transforming to companion form *(Ogata Ch. 10; Franklin et al. Ch. 7)*:

> [!info] Ackermann's formula for state-feedback pole placement
> Let the desired closed-loop characteristic polynomial be:
>
> $$\alpha_c(s) = (s - \mu_1)(s - \mu_2)\cdots(s - \mu_n) = s^n + \alpha_{n-1}s^{n-1} + \dots + \alpha_1 s + \alpha_0$$
>
> Form the matrix polynomial $\alpha_c(A) = A^n + \alpha_{n-1}A^{n-1} + \dots + \alpha_1 A + \alpha_0 I$. Then the unique SISO state-feedback gain $K = [k_1, k_2, \dots, k_n]$ placing $\text{eig}(A - BK) = \{\mu_1, \dots, \mu_n\}$ is:
>
> $$K = \begin{bmatrix} 0 & 0 & \dots & 0 & 1 \end{bmatrix} \mathcal{C}^{-1} \alpha_c(A)$$
>
> where $\mathcal{C} = [B \;\; AB \;\; \dots \;\; A^{n-1}B]$ is the Kalman controllability matrix.
>
> *(Ogata Ch. 10; Nise Ch. 12)*

> [!tip] Quick fact
> In $\alpha_c(A)$, the constant term $\alpha_0$ must multiply the **identity matrix $I$**, never a scalar added to every entry of $A$. Forgetting $I$ (adding $\alpha_0$ to off-diagonal entries) is a classic exam arithmetic slip *(Nise Ch. 12)*.

### 5.3 Reference tracking: DC pre-gain $\bar{N}$ vs. integral action

Full-state feedback $u = -K\mathbf{x}$ is a **regulator**: it drives $\mathbf{x}(t) \to \mathbf{0}$. If you simply add a step setpoint $u = -K\mathbf{x} + r$, the steady-state output ($\dot{\mathbf{x}} = \mathbf{0} \implies \mathbf{x}_{\text{ss}} = -(A - BK)^{-1}Br$) settles to:

$$y_{\text{ss}} = -C(A - BK)^{-1}B\,r \ne r$$

Because $-C(A - BK)^{-1}B$ is generally not equal to $1$, $u = -K\mathbf{x} + r$ leaves a large steady-state offset! Two remedies exist *(Franklin et al. Ch. 7; Ogata Ch. 10)*:
1. **Reference pre-gain scaling ($\bar{N}$):** Multiply the reference by a scalar gain $\bar{N}$ so $u = -K\mathbf{x} + \bar{N}r$:
   $$\bar{N} = -\frac{1}{C(A - BK)^{-1}B}$$
   This guarantees exact unit-step tracking ($y_{\text{ss}} = r$) without changing any closed-loop poles. However, $\bar{N}$ is an **open-loop** scaling factor: if plant parameters drift or an unmeasured constant load disturbance hits the plant, steady-state error returns.
2. **Integral-action servo augmentation:** Add an integrator state $\dot{x}_I = r - y = r - C\mathbf{x}$ and set $u = -K\mathbf{x} + k_I x_I$. Designing $[K \;\; -k_I]$ on the $(n + 1)$-order augmented system guarantees **zero steady-state error** to step commands *and* constant load disturbances even when $(A, B)$ drifts, as long as the augmented system stays stable *(Ogata Ch. 10; Franklin et al. Ch. 7)*.

![[ce-fd-05-state-feedback-tracking.webp|580]]
*(a) State-feedback tracking architecture with reference pre-gain $\bar{N}$. (b) Computed unit-step response for Worked Example 5 comparing $u = -K\mathbf{x} + r$ (settling to $y_{\text{ss}} = 0.200$, $80\%$ error) against $u = -K\mathbf{x} + \bar{N}r$ with $\bar{N} = 5.00$ (settling cleanly to $y_{\text{ss}} = 1.00$).*

> [!example] Worked Example 5. Ackermann Pole Placement and DC Reference Pre-Gain Scaling
> *(Adapted from Ogata Ch. 10 and Franklin et al. Ch. 7)*
>
> A non-canonical two-state thermal-mechanical plant is modeled by:
>
> $$A = \begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad C = \begin{bmatrix} 1 & 0 \end{bmatrix}, \qquad D = 0$$
>
> **(a)** Verify controllability and use **Ackermann's formula** to compute $K = [k_1, k_2]$ placing the closed-loop poles at $s = -3 \pm j4$.
> **(b)** Compute the closed-loop DC gain if $u = -K\mathbf{x} + r$ is applied, and find the reference pre-gain $\bar{N}$ in $u = -K\mathbf{x} + \bar{N}r$ required for zero steady-state step error.
>
> **Basis:** Continuous-time LTI SISO system, $n = 2$.
>
> **Part (a) Step 1: Build $\mathcal{C}$ and invert it.**
>
> $$AB = \begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ -3 \end{bmatrix} \implies \mathcal{C} = \begin{bmatrix} B & AB \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & -3 \end{bmatrix}$$
>
> $$\det(\mathcal{C}) = (1)(-3) - (1)(1) = -4 \ne 0 \quad (\text{completely controllable})$$
>
> $$\mathcal{C}^{-1} = \frac{1}{-4}\begin{bmatrix} -3 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 3/4 & 1/4 \\ 1/4 & -1/4 \end{bmatrix}$$
>
> **Part (a) Step 2: Evaluate desired characteristic polynomial $\alpha_c(A)$.**
> Desired polynomial: $\alpha_c(s) = (s + 3 - j4)(s + 3 + j4) = (s + 3)^2 + 16 = s^2 + 6s + 25$.
> Compute $A^2$:
>
> $$A^2 = \begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix}\begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix} = \begin{bmatrix} 1 & -8 \\ 0 & 9 \end{bmatrix}$$
>
> $$\alpha_c(A) = A^2 + 6A + 25I = \begin{bmatrix} 1 & -8 \\ 0 & 9 \end{bmatrix} + \begin{bmatrix} -6 & 12 \\ 0 & -18 \end{bmatrix} + \begin{bmatrix} 25 & 0 \\ 0 & 25 \end{bmatrix} = \begin{bmatrix} 20 & 4 \\ 0 & 16 \end{bmatrix}$$
>
> **Part (a) Step 3: Apply Ackermann's formula and verify $A - BK$.**
> Note that $[0 \;\; 1]\,\mathcal{C}^{-1}$ simply selects the **bottom row** of $\mathcal{C}^{-1}$, which is $[1/4 \;\; -1/4]$:
>
> $$K = \begin{bmatrix} 1/4 & -1/4 \end{bmatrix}\begin{bmatrix} 20 & 4 \\ 0 & 16 \end{bmatrix} = \begin{bmatrix} 5 & -3 \end{bmatrix}$$
>
> Verification:
>
> $$A_{\text{cl}} = A - BK = \begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix} - \begin{bmatrix} 1 \\ 1 \end{bmatrix}\begin{bmatrix} 5 & -3 \end{bmatrix} = \begin{bmatrix} -6 & 5 \\ -5 & 0 \end{bmatrix}$$
>
> $$\det(sI - A_{\text{cl}}) = s(s + 6) - (-5)(5) = s^2 + 6s + 25 \implies s = -3 \pm j4 \quad (\text{exact match})$$
>
> **Part (b) Step 4: Compute DC gain and pre-gain $\bar{N}$.**
> Invert $A_{\text{cl}}$ (note $\det(A_{\text{cl}}) = (-6)(0) - (5)(-5) = 25$):
>
> $$A_{\text{cl}}^{-1} = \frac{1}{25}\begin{bmatrix} 0 & -5 \\ 5 & -6 \end{bmatrix}$$
>
> $$y_{\text{ss}}\big|_{r=1, \bar{N}=1} = -C A_{\text{cl}}^{-1} B = -\frac{1}{25}\begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} 0 & -5 \\ 5 & -6 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = -\frac{1}{25}\begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} -5 \\ -1 \end{bmatrix} = +\frac{5}{25} = 0.200$$
>
> $$\bar{N} = \frac{1}{0.200} = 5.00$$
>
> > [!success] Answer
> > **(a)** $\det(\mathcal{C}) = -4 \ne 0$; Ackermann's formula yields **$K = [5, \; -3]$** (placing closed-loop poles at $-3 \pm j4$).
> > **(b)** Unscaled DC gain is **$0.200$** ($80\%$ step error); setting pre-gain **$\bar{N} = 5.00$** yields exact unit-step tracking ($y_{\text{ss}} = 1.00$).

## 6. State observers (Luenberger), the Separation Principle, and LQR intuition

Full-state feedback $u = -K\mathbf{x} + \bar{N}r$ assumes that every element of $\mathbf{x}(t)$ is measured in real time. In industrial hardware, that rarely holds: you may have an encoder for shaft angle $x_1$ but no tachometer for velocity $x_2$, or an outlet thermocouple on a steam superheater but no sensor embedded inside the thick alloy tube wall. A **Luenberger state observer** solves this in software: it runs a real-time mathematical model of the plant inside the controller and nudges its estimated state $\hat{\mathbf{x}}(t)$ using the discrepancy between the measured sensor output $y$ and the predicted output $\hat{y} = C\hat{\mathbf{x}}$ *(Ogata Ch. 10; Nise Ch. 12)*.

### 6.1 Full-order Luenberger observer and estimation error dynamics

> [!info] Full-order Luenberger state observer
> Given an observable plant $\dot{\mathbf{x}} = A\mathbf{x} + Bu$, $y = C\mathbf{x}$ ($\text{rank}(\mathcal{O}) = n$), the **full-order state observer** evolves according to:
>
> $$\dot{\hat{\mathbf{x}}} = A\hat{\mathbf{x}} + Bu + L(y - C\hat{\mathbf{x}}) = (A - LC)\hat{\mathbf{x}} + Bu + Ly$$
>
> where $L$ ($n \times 1$ for SISO) is the **observer gain vector**. Defining the estimation error $\mathbf{e}(t) = \mathbf{x}(t) - \hat{\mathbf{x}}(t)$ and subtracting the observer equation from the plant equation cancels $Bu$ completely:
>
> $$\dot{\mathbf{e}}(t) = (A - LC)\mathbf{e}(t)$$
>
> If all eigenvalues of $(A - LC)$ lie in the open LHP, $\mathbf{e}(t) \to \mathbf{0}$ exponentially from any wrong initial guess $\hat{\mathbf{x}}(0)$ *(Ogata Ch. 10; Franklin et al. Ch. 7)*.

**How fast should observer poles be placed?** Place the eigenvalues of $(A - LC)$ **$2\times$ to $5\times$ faster** (farther left in the LHP) than the dominant controller poles of $(A - BK)$. That way, estimation error vanishes quickly so the controller sees accurate states during the transient. Avoid pushing observer poles $20\times$ to $50\times$ faster: huge entries in $L$ act like high-gain differentiators and blast sensor noise straight into $\hat{\mathbf{x}}$ and the actuator *(Franklin et al. Ch. 7; Nise Ch. 12)*.

### 6.2 Duality and Ackermann's observer formula

Because $\det(sI - (A - LC)) = \det(sI - (A^T - C^T L^T))$, designing $L$ for $(A, C)$ is algebraically identical to designing a state-feedback gain $L^T$ for the **dual controllable pair** $(A^T, C^T)$. Applying Ackermann's formula to this dual problem gives **Ackermann's observer formula** directly in terms of the observability matrix $\mathcal{O}$ *(Ogata Ch. 10; Nise Ch. 12)*:

$$L = \alpha_e(A)\,\mathcal{O}^{-1}\begin{bmatrix} 0 \\ \vdots \\ 0 \\ 1 \end{bmatrix}$$

where $\alpha_e(s) = \det(sI - (A - LC))$ is the desired observer characteristic polynomial. Notice that multiplying $\mathcal{O}^{-1}$ on the right by $[0, \dots, 0, 1]^T$ simply extracts the **last column** of $\mathcal{O}^{-1}$.

### 6.3 The separation principle

If we replace the unmeasured true state $\mathbf{x}$ with the observer's estimate $\hat{\mathbf{x}}$ in the control law ($u = -K\hat{\mathbf{x}} + \bar{N}r = -K\mathbf{x} + K\mathbf{e} + \bar{N}r$), does the observer error corrupt the closed-loop poles we chose for $K$? Writing the combined $2n$-state system in coordinates $[\mathbf{x}^T \;\; \mathbf{e}^T]^T$ yields a **block upper-triangular matrix** *(Ogata Ch. 10; Franklin et al. Ch. 7)*:

$$\begin{bmatrix} \dot{\mathbf{x}} \\ \dot{\mathbf{e}} \end{bmatrix} = \begin{bmatrix} A - BK & BK \\ 0 & A - LC \end{bmatrix} \begin{bmatrix} \mathbf{x} \\ \mathbf{e} \end{bmatrix} + \begin{bmatrix} B\bar{N} \\ 0 \end{bmatrix} r$$

The determinant of any block-triangular matrix equals the product of the determinants of its diagonal blocks:

$$\det\!\left(sI - A_{\text{combined}}\right) = \det\big(sI - (A - BK)\big) \cdot \det\big(sI - (A - LC)\big)$$

> [!tip] Quick fact
> **The Separation Principle:** The $2n$ eigenvalues of an observer-based state-feedback system are the exact union of the $n$ controller eigenvalues $\text{eig}(A - BK)$ and the $n$ observer eigenvalues $\text{eig}(A - LC)$. You can design $K$ (assuming full state measurement) and $L$ (for fast estimation) **completely independently** *(Ogata Ch. 10; Nise Ch. 12)*.

### 6.4 Linear Quadratic Regulator (LQR) optimal control intuition

Placing poles by hand works cleanly for $2$- or $3$-state plants, but on a $6$-state MIMO plant (a boiler-turbine unit or a multi-axis robot), guessing six pole locations without saturating actuators is difficult. The **Linear Quadratic Regulator (LQR)** chooses $K$ automatically by minimizing a quadratic cost function that balances state error against control effort *(Ogata Ch. 10; Franklin et al. Ch. 7)*:

$$J = \int_0^\infty \left(\mathbf{x}^T Q \mathbf{x} + \mathbf{u}^T R \mathbf{u}\right) dt \qquad (Q = Q^T \ge 0,\; R = R^T > 0)$$

Large entries in $Q$ penalize state deviations heavily (producing fast, tight response); large entries in $R$ penalize actuator effort heavily (keeping valve travel or motor current small). Solving the **Algebraic Riccati Equation** $A^T P + PA - PBR^{-1}B^T P + Q = 0$ for the symmetric positive-definite matrix $P$ yields the optimal feedback gain $K = R^{-1}B^T P$. Remarkably, any full-state LQR controller automatically guarantees an upward **Gain Margin of $\infty$** (downward $GM = 0.5$, or $-6\text{ dB}$) and a **Phase Margin of at least $60^\circ$** *(Franklin et al. Ch. 7; Ogata Ch. 10)*.

![[ce-fd-06-luenberger-observer-separation.webp|580]]
*(a) Combined observer-based state-feedback architecture demonstrating the Separation Principle. (b) Computed response for Worked Example 6: starting from a wrong initial estimate $\hat{x}_2(0) = 0$ while true $x_2(0) = 1.0$, the observer error $e_2(t)$ (dotted red) decays rapidly to zero within $0.4\text{ s}$ so $\hat{x}_2(t)$ locks onto the unmeasured state $x_2(t)$.*

> [!example] Worked Example 6. Full-Order Luenberger Observer Design and Separation Verification
> *(Adapted from Ogata Ch. 10 and Nise Ch. 12)*
>
> For the plant in Worked Example 5:
>
> $$A = \begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad C = \begin{bmatrix} 1 & 0 \end{bmatrix}$$
>
> only $y = x_1$ is measured; $x_2$ is unmeasured. The controller gain is $K = [5, -3]$ (poles at $-3 \pm j4$).
> **(a)** Verify observability and design a full-order Luenberger observer gain $L = [l_1, l_2]^T$ using Ackermann's observer formula to place both observer poles at **$s = -9, -9$** ($3\times$ faster than the controller real part $\sigma = -3$).
> **(b)** Write the observer equation explicitly and state all four eigenvalues of the combined observer-controller closed-loop system.
>
> **Basis:** LTI SISO plant, $n = 2$; double real observer pole avoids oscillatory estimation transients.
>
> **Part (a) Step 1: Form observability matrix $\mathcal{O}$ and invert it.**
>
> $$CA = \begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix} = \begin{bmatrix} -1 & 2 \end{bmatrix} \implies \mathcal{O} = \begin{bmatrix} C \\ CA \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -1 & 2 \end{bmatrix}$$
>
> $$\det(\mathcal{O}) = (1)(2) - (0)(-1) = 2 \ne 0 \quad (\text{completely observable})$$
>
> $$\mathcal{O}^{-1} = \frac{1}{2}\begin{bmatrix} 2 & 0 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0.5 & 0.5 \end{bmatrix}$$
>
> **Part (a) Step 2: Evaluate desired observer polynomial $\alpha_e(A)$.**
> Desired observer polynomial: $\alpha_e(s) = (s + 9)^2 = s^2 + 18s + 81$.
> Using $A^2 = \begin{bmatrix} 1 & -8 \\ 0 & 9 \end{bmatrix}$ from Worked Example 5:
>
> $$\alpha_e(A) = A^2 + 18A + 81I = \begin{bmatrix} 1 & -8 \\ 0 & 9 \end{bmatrix} + \begin{bmatrix} -18 & 36 \\ 0 & -54 \end{bmatrix} + \begin{bmatrix} 81 & 0 \\ 0 & 81 \end{bmatrix} = \begin{bmatrix} 64 & 28 \\ 0 & 36 \end{bmatrix}$$
>
> **Part (a) Step 3: Apply Ackermann's observer formula and verify $A - LC$.**
> The last column of $\mathcal{O}^{-1}$ is $[0, \; 0.5]^T$:
>
> $$L = \alpha_e(A)\,\mathcal{O}^{-1}\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 64 & 28 \\ 0 & 36 \end{bmatrix}\begin{bmatrix} 0 \\ 0.5 \end{bmatrix} = \begin{bmatrix} 14 \\ 18 \end{bmatrix}$$
>
> Verification:
>
> $$A - LC = \begin{bmatrix} -1 & 2 \\ 0 & -3 \end{bmatrix} - \begin{bmatrix} 14 \\ 18 \end{bmatrix}\begin{bmatrix} 1 & 0 \end{bmatrix} = \begin{bmatrix} -15 & 2 \\ -18 & -3 \end{bmatrix}$$
>
> $$\det(sI - (A - LC)) = (s + 15)(s + 3) - (-18)(2) = s^2 + 18s + 45 + 36 = s^2 + 18s + 81 = (s + 9)^2 \quad (\text{exact match})$$
>
> **Part (b) Step 4: Observer equations and Separation Principle eigenvalues.**
> Observer dynamics $\dot{\hat{\mathbf{x}}} = (A - LC)\hat{\mathbf{x}} + Bu + Ly$:
>
> $$\begin{bmatrix} \dot{\hat{x}}_1 \\ \dot{\hat{x}}_2 \end{bmatrix} = \begin{bmatrix} -15 & 2 \\ -18 & -3 \end{bmatrix}\begin{bmatrix} \hat{x}_1 \\ \hat{x}_2 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \end{bmatrix} u + \begin{bmatrix} 14 \\ 18 \end{bmatrix} y$$
>
> By the Separation Principle, the four eigenvalues of the combined observer-controller system are the exact union of $\text{eig}(A - BK)$ and $\text{eig}(A - LC)$: **$s = -3 \pm j4, \; -9, \; -9$**.
>
> > [!success] Answer
> > **(a)** $\det(\mathcal{O}) = 2 \ne 0$; observer gain **$L = [14, \; 18]^T$** places $\text{eig}(A - LC)$ at **$-9, -9$**.
> > **(b)** Combined $4$-th order closed-loop eigenvalues are **$-3 + j4$, $-3 - j4$, $-9$, and $-9$** (all strictly in LHP; internally stable).

## 7. Self-checks

> [!question]- 1. A unity-feedback plant's low-frequency Bode magnitude asymptote has a slope of $-40\text{ dB/dec}$ and passes through $+14\text{ dB}$ at $\omega = 1\text{ rad/s}$. What is its System Type $N$ and its static acceleration error constant $K_a$?
> > [!success]- Answer
> > Initial slope $-40\text{ dB/dec} = -20N \implies$ **Type 2** ($N = 2$). At $\omega = 1\text{ rad/s}$, the low-frequency asymptote height equals $20\log_{10} K_a = 14\text{ dB}$, so $K_a = 10^{14/20} = \mathbf{5.01\text{ s}^{-2}}$. (Its $0\text{ dB}$ intercept occurs at $\omega = \sqrt{K_a} = 2.24\text{ rad/s}$.)

> [!question]- 2. Compare the closed-loop resonant peak $M_r$ of two canonical second-order systems: System A has $\zeta = 0.707$ and System B has $\zeta = 0.50$. Which one exhibits a resonant peak above $0\text{ dB}$, and at what fraction of $\omega_n$?
> > [!success]- Answer
> > System A ($\zeta = 0.707$) is right at the boundary of monotonic roll-off, so $M_r = 1.00$ ($0\text{ dB}$) at $\omega_r = 0$. System B ($\zeta = 0.50 < 0.707$) has **$M_r = \frac{1}{2(0.5)\sqrt{1 - 0.25}} = 1.155$ ($+1.25\text{ dB}$)** at **$\omega_r = \omega_n\sqrt{1 - 2(0.25)} = 0.707\,\omega_n$**.

> [!question]- 3. An open-loop plant has $P = 2$ poles in the right-half $s$-plane. Its Nyquist plot makes $1$ counterclockwise encirclement of $-1 + j0$. Is the closed-loop system stable, and how many closed-loop poles lie in the RHP?
> > [!success]- Answer
> > Counterclockwise encirclements count as negative, so $N = -1$. By the Nyquist criterion, $Z = N + P = -1 + 2 = \mathbf{1}$. The closed-loop system is **unstable** with **$1$ pole in the open RHP**. (Stabilizing $P = 2$ requires $N = -2$, two counterclockwise encirclements.)

> [!question]- 4. A minimum-phase loop has $\omega_{gc} = 4\text{ rad/s}$ and $PM = 45^\circ$ without delay. A new sensor pipe adds a pure transport lag of $L = 0.25\text{ s}$. Is the loop still stable?
> > [!success]- Answer
> > The delay subtracts $\Delta\phi = \omega_{gc} L = (4\text{ rad/s})(0.25\text{ s}) = 1.00\text{ rad} = \mathbf{57.3^\circ}$ from the phase margin. The new phase margin is $45^\circ - 57.3^\circ = -12.3^\circ < 0$, so the closed-loop system becomes **unstable**. (Maximum tolerable delay is $L_{\max} = (\pi/4)/4 = 0.196\text{ s}$.)

> [!question]- 5. A single-stage phase-lead compensator has pole-to-zero ratio $\alpha = \omega_p / \omega_z = 9$. Find its maximum phase lead $\phi_m$, its magnitude boost at $\omega_m$, and its high-frequency noise amplification in dB.
> > [!success]- Answer
> > $\sin\phi_m = \frac{9 - 1}{9 + 1} = 0.80 \implies \mathbf{\phi_m = 53.1^\circ}$. At $\omega_m$, magnitude boost is $+10\log_{10}(9) = \mathbf{+9.54\text{ dB}}$ (factor $3$). At high frequency ($\omega \gg \omega_p$), gain boost is $+20\log_{10}(9) = \mathbf{+19.08\text{ dB}}$ (factor $9$ noise amplification).

> [!question]- 6. If you transform a state-space system using $\mathbf{x} = P\bar{\mathbf{x}}$ ($\det P \ne 0$), which of these change: (a) the matrices $A, B, C$, (b) the eigenvalues of $A$, (c) the transfer function $G(s)$, or (d) whether the system is controllable?
> > [!success]- Answer
> > Only **(a) the matrices $A, B, C$** change (to $P^{-1}AP, P^{-1}B, CP$). The eigenvalues, transfer function $G(s)$, and controllability/observability ranks are **strictly invariant** under any invertible similarity transformation.

> [!question]- 7. A plant has controller poles placed at $s = -3 \pm j4$ via $K$ and observer poles placed at $s = -15, -15$ via $L$. Why would moving the observer poles to $s = -150, -150$ usually degrade real hardware performance even though the Separation Principle says the controller poles stay at $-3 \pm j4$?
> > [!success]- Answer
> > Although the Separation Principle keeps the nominal controller eigenvalues at $-3 \pm j4$, pushing observer poles $50\times$ faster requires huge observer gains $L$. Large $L$ widens the observer's bandwidth and amplifies high-frequency **sensor noise** directly into $\hat{\mathbf{x}}$ and the actuator command $u = -K\hat{\mathbf{x}}$. That noise drives valve chatter or motor overheating.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Bode identification, System Type, and error constants
- **Spot it:** Given a Bode magnitude sketch (slopes and corner frequencies) or a transfer function in Bode form; asked for System Type $N$, $K_p/K_v/K_a$, or exact magnitude at a corner.
- **3-Minute Steps:**
  1. Read initial slope $-20N\text{ dB/dec} \implies$ System Type $N$.
  2. Read initial asymptote height at $\omega = 1\text{ rad/s}$: $K_{\text{Bode}} = 10^{\text{dB}(\omega=1)/20}$ (equals $K_p$ for Type 0, $K_v$ for Type 1, $K_a$ for Type 2).
  3. At each corner $\omega_c$, read slope change $\Delta m$: $-20 \to (1 + s/\omega_c)^{-1}$, $+20 \to (1 + s/\omega_c)$, $-40 \to$ quadratic pole with $\zeta = \frac{1}{2}\cdot 10^{-\Delta M_{\text{dB}}/20}$ from the peak bump at $\omega_n$.
- **Traps & conventions:** Never confuse $0\text{ dB}$ intercept with $\omega = 1$ height: for Type 2, the $0\text{ dB}$ intercept is $\sqrt{K_a}$, not $K_a$.
- **Sanity check:** Count final high-frequency slope $= -20(n - m)\text{ dB/dec}$ and verify it matches $-90^\circ(n - m)$ asymptotic phase for minimum-phase plants.

### Pattern 2: Closed-loop $M_r$, $\omega_r$, and $\omega_{BW}$ from $\zeta, \omega_n$ (or reverse)
- **Spot it:** Given canonical second-order $(\zeta, \omega_n)$ and asked for $M_r, \omega_r, \omega_{BW}$, or given $M_r$ and $\omega_{BW}$ and asked for $\zeta, \omega_n, \%OS$.
- **3-Minute Steps:**
  1. Check if $\zeta < 0.707$. If yes, $M_r = 1/(2\zeta\sqrt{1-\zeta^2})$ and $\omega_r = \omega_n\sqrt{1-2\zeta^2}$; if $\zeta \ge 0.707$, $M_r = 1$ ($0\text{ dB}$) and $\omega_r = 0$.
  2. Reverse from $M_r$: solve $u^2 - u + 1/(4M_r^2) = 0$ for $u = \zeta^2 < 0.5$, then $\zeta = \sqrt{u}$.
  3. Plug $\zeta^2$ into $\omega_{BW}/\omega_n = \sqrt{(1 - 2\zeta^2) + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$.
- **Traps & conventions:** Do not plug $M_r$ in decibels directly into $1/(2\zeta\sqrt{1-\zeta^2})$; convert $M_r = 10^{M_{r,\text{dB}}/20}$ first.
- **Sanity check:** For $0.3 \le \zeta \le 0.7$, $\omega_{BW}$ is always between $1.0\,\omega_n$ and $1.45\,\omega_n$, and $\omega_r < \omega_n < \omega_{BW}$.

### Pattern 3: Nyquist encirclements ($Z = N + P$) and pure time delay $L_{\max}$
- **Spot it:** Given an open-loop unstable plant ($P > 0$), a Nyquist plot with encirclements, or a plant containing $e^{-Ls}$ and asked for stability range or $L_{\max}$.
- **3-Minute Steps:**
  1. Count open-loop poles with $\text{Re}(s) > 0$ to get $P$ (exclude poles on the $j\omega$-axis).
  2. Count net **clockwise** encirclements $N$ of $-1 + j0$ (CCW is negative) and compute $Z = N + P$. Stable iff $Z = 0$ ($N = -P$).
  3. For $e^{-Ls}$: find $\omega_{gc}$ from the rational part alone (since $|e^{-j\omega L}| = 1$), compute un-delayed $PM_0$ in **radians**, and divide: $L_{\max} = PM_0(\text{rad})/\omega_{gc}$.
- **Traps & conventions:** Dividing $PM_0$ in **degrees** by $\omega_{gc}$ in rad/s makes $L_{\max}$ off by a factor of $57.3$. Always convert degrees to radians ($\times \pi/180$).
- **Sanity check:** For rational $L(s)$, verify the stability boundary $K$ against Routh-Hurwitz on $1 + L(s) = 0$.

### Pattern 4: Phase-lead and phase-lag compensator parameters
- **Spot it:** Asked for $\phi_m$, $\alpha$, $\omega_m$, or $G_c(s)$ to boost $PM$ (lead) or attenuate gain to meet $K_v$ and $PM$ (lag).
- **3-Minute Steps:**
  1. Lead: $\phi_m = PM_{\text{spec}} - PM_{\text{un}} + (5^\circ\text{ to }10^\circ)$; $\alpha = (1 + \sin\phi_m)/(1 - \sin\phi_m)$.
  2. Find $\omega_m$ where $|G(j\omega_m)| = 1/\sqrt{\alpha}$ ($-10\log_{10}\alpha\text{ dB}$); set $T = 1/(\omega_m\sqrt{\alpha})$, $\omega_z = 1/(\alpha T)$, $\omega_p = 1/T$.
  3. Lag: find $\omega_{gc,\text{new}}$ where $\angle G = -180^\circ + PM_{\text{spec}} + 5^\circ$; set $\beta = |G(j\omega_{gc,\text{new}})|$, $\omega_z = 0.1\,\omega_{gc,\text{new}}$, $\omega_p = \omega_z/\beta$.
- **Traps & conventions:** Ogata uses $0 < \alpha < 1$ whereas Nise uses $\alpha > 1$; check whether the zero or pole has the smaller corner frequency ($\omega_z < \omega_p$ is always **lead**; $\omega_p < \omega_z$ is always **lag**).
- **Sanity check:** $\omega_m$ must equal $\sqrt{\omega_z \omega_p}$ (geometric mean, midpoint on a log axis).

### Pattern 5: Ackermann pole placement, pre-gain $\bar{N}$, and Luenberger observer $L$
- **Spot it:** Given $(A, B, C)$ and desired controller or observer poles; asked for $K$, $\bar{N}$, or $L$.
- **3-Minute Steps:**
  1. Check $\det(\mathcal{C}) \ne 0$ (for $K$) or $\det(\mathcal{O}) \ne 0$ (for $L$).
  2. Expand desired polynomial $\alpha(s) = s^n + \dots + \alpha_0$, then evaluate matrix polynomial $\alpha(A) = A^n + \dots + \alpha_0 I$.
  3. $K = (\text{bottom row of }\mathcal{C}^{-1})\,\alpha_c(A)$; $L = \alpha_e(A)\,(\text{last column of }\mathcal{O}^{-1})$.
  4. For step tracking: $\bar{N} = -1/[C(A - BK)^{-1}B]$.
- **Traps & conventions:** Never forget the identity matrix $I$ on $\alpha_0 I$, and never swap the order of matrix multiplication ($K$ has $\mathcal{C}^{-1}$ on the left; $L$ has $\mathcal{O}^{-1}$ on the right).
- **Sanity check:** Compute $\text{trace}(A - BK) = \sum \mu_i$ and $\det(A - BK) = \prod \mu_i$ (for $2 \times 2$, $\det = \alpha_0$ and $-\text{trace} = \alpha_1$) in 10 seconds to guarantee zero arithmetic errors.

## Appendix A. Formula sheet

### Bode identification and closed-loop frequency response

| Quantity | Formula | Units / notes |
|---|---|---|
| Low-frequency asymptote | $\|G(j\omega)\|_{\text{dB}} \approx 20\log_{10} K_{\text{Bode}} - 20N\log_{10}\omega$ | $K_{\text{Bode}} = K_p, K_v, K_a$ for $N = 0, 1, 2$ |
| Quadratic bump at $\omega = \omega_n$ | $\Delta M_{\text{dB}} = -20\log_{10}(2\zeta) \iff \zeta = \frac{1}{2}\cdot 10^{-\Delta M_{\text{dB}}/20}$ | Positive peak when $\zeta < 0.5$ |
| Closed-loop resonant peak | $M_r = \dfrac{1}{2\zeta\sqrt{1 - \zeta^2}}$ at $\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$ | Exists only for $\zeta < 0.707$ |
| Closed-loop $-3\text{ dB}$ bandwidth | $\omega_{BW} = \omega_n\sqrt{(1 - 2\zeta^2) + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$ | rad/s |
| Sensitivity identity | $S(s) = \dfrac{1}{1+L(s)}$, $T(s) = \dfrac{L(s)}{1+L(s)}$, $S(s) + T(s) = 1$ | Dimensionless |

### Nyquist stability, delays, and compensators

| Quantity | Formula | Units / notes |
|---|---|---|
| Nyquist criterion | $Z = N + P$ (stable $\iff Z = 0 \iff N = -P$) | $N > 0$ clockwise; $N < 0$ CCW |
| Maximum tolerable dead time | $L_{\max} = \dfrac{PM_0\text{ (rad)}}{\omega_{gc}}$ | s ($PM_0$ in radians!) |
| Phase-lead compensator ($\alpha > 1$) | $G_c(s) = \dfrac{1 + \alpha T s}{1 + T s}$, $\sin\phi_m = \dfrac{\alpha - 1}{\alpha + 1}$, $\omega_m = \dfrac{1}{T\sqrt{\alpha}}$ | Boost at $\omega_m$: $+10\log_{10}\alpha\text{ dB}$ |
| Phase-lag compensator ($\beta > 1$) | $G_c(s) = \dfrac{1 + T s}{1 + \beta T s}$, $\omega_z = \dfrac{1}{T} = 0.1\,\omega_{gc,\text{new}}$ | High-$\omega$ attenuation: $-20\log_{10}\beta\text{ dB}$ |

### State-space control, observers, and LQR

| Quantity | Formula | Units / notes |
|---|---|---|
| Similarity transform ($\mathbf{x} = P\bar{\mathbf{x}}$) | $\bar{A} = P^{-1}AP$, $\bar{B} = P^{-1}B$, $\bar{C} = CP$ | Eigenvalues and $G(s)$ invariant |
| Ackermann state feedback ($u = -K\mathbf{x}$) | $K = [0 \;\; \dots \;\; 0 \;\; 1]\,\mathcal{C}^{-1}\,\alpha_c(A)$ | Requires $\text{rank}(\mathcal{C}) = n$ |
| DC reference pre-gain ($u = -K\mathbf{x} + \bar{N}r$) | $\bar{N} = -\dfrac{1}{C(A - BK)^{-1}B}$ | Zero step error for nominal plant |
| Luenberger observer | $\dot{\hat{\mathbf{x}}} = (A - LC)\hat{\mathbf{x}} + Bu + Ly$, $\dot{\mathbf{e}} = (A - LC)\mathbf{e}$ | Requires $\text{rank}(\mathcal{O}) = n$ |
| Ackermann observer gain | $L = \alpha_e(A)\,\mathcal{O}^{-1}\,[0 \;\; \dots \;\; 0 \;\; 1]^T$ | Place poles $2\times$ to $5\times$ faster than $A - BK$ |
| Separation Principle | $\det(sI - A_{\text{comb}}) = \det(sI - (A-BK))\det(sI - (A-LC))$ | Independent $K$ and $L$ design |
| LQR optimal control | $J = \int_0^\infty (\mathbf{x}^T Q \mathbf{x} + \mathbf{u}^T R \mathbf{u})\,dt$, $K = R^{-1}B^T P$ | Full-state LQR: $GM = \infty$, $PM \ge 60^\circ$ |

## Appendix B. Board traps

1. **Reading $K_a$ from the $0\text{ dB}$ intercept instead of $\omega = 1\text{ rad/s}$.** For a Type 2 system ($-40\text{ dB/dec}$), the initial asymptote crosses $0\text{ dB}$ at $\omega = \sqrt{K_a}$, whereas its height at $\omega = 1\text{ rad/s}$ equals $20\log_{10} K_a$.
2. **Assuming every quadratic pole has a resonant peak.** A resonant peak above $0\text{ dB}$ exists only for $\zeta < 1/\sqrt{2} \approx 0.707$. For $\zeta \ge 0.707$, $M_r = 1$ ($0\text{ dB}$) at $\omega_r = 0$.
3. **Plugging $M_r$ in dB into $1/(2\zeta\sqrt{1-\zeta^2})$.** Always convert decibels to a linear ratio ($10^{\text{dB}/20}$) before solving for $\zeta$.
4. **Assuming positive Bode $GM$ and $PM$ guarantee stability when $P > 0$.** Simple Bode stability margins apply only to open-loop stable ($P = 0$), minimum-phase plants. Open-loop unstable plants require the full Nyquist count $Z = N + P = 0$.
5. **Forgetting the infinite-radius Nyquist arc for poles at $s = 0$.** Each integrator contributes a $180^\circ$ clockwise sweep at infinity; omitting it reverses the sign or count of $N$.
6. **Mixing degrees and radians in $L_{\max} = PM_0 / \omega_{gc}$.** Because $\omega_{gc}$ is in rad/s, $PM_0$ must be converted to radians ($\text{deg} \times \pi/180$) before dividing.
7. **Treating a RHP zero $(1 - s/z)$ like a LHP zero $(1 + s/z)$ on a Bode plot.** Both raise magnitude by $+20\text{ dB/dec}$, but the RHP zero **subtracts** $90^\circ$ of phase. That extra lag shrinks phase margin and produces an inverse step response.
8. **Mixing up Ogata's $\alpha < 1$ and Nise's $\alpha > 1$ in lead compensators.** Check the corner frequencies instead of memorizing letters: a **lead** compensator always has its zero at a lower frequency than its pole ($\omega_z < \omega_p$); a **lag** compensator always has its pole lower than its zero ($\omega_p < \omega_z$).
9. **Choosing $\omega_m$ at the old uncompensated $\omega_{gc}$ in lead design.** Because a lead stage adds $+10\log_{10}\alpha\text{ dB}$ at $\omega_m$, placing $\omega_m$ at the old $\omega_{gc}$ pushes crossover past $\omega_m$ where the lead angle is already dropping. Always place $\omega_m$ where $|G(j\omega_m)|_{\text{dB}} = -10\log_{10}\alpha\text{ dB}$.
10. **Adding $\alpha_0$ to every entry of $A$ in Ackermann's formula.** The constant term in $\alpha(A)$ is $\alpha_0 I$ (diagonal entries only).
11. **Applying $u = -K\mathbf{x} + r$ and expecting zero steady-state step error.** State feedback scales the DC gain to $-C(A - BK)^{-1}B \ne 1$. You must include pre-gain $\bar{N} = -1/[C(A - BK)^{-1}B]$ or integral-action augmentation.
12. **Placing observer poles $50\times$ faster than controller poles.** While mathematically valid under the Separation Principle, extreme observer gains $L$ amplify high-frequency sensor noise and destabilize real actuators. Keep observer poles $2\times$ to $5\times$ faster than controller poles.

## Appendix C. Source index and figure specifications

### Source index

| Source | Chapters used | Sections in this pack |
|---|---|---|
| Katsuhiko Ogata, *Modern Control Engineering* (5th ed., Prentice Hall) | Ch. 7 (pp. 398-566, Frequency-Response Analysis, Bode, Nyquist & Lead-Lag), Ch. 9-10 (pp. 648-796, State-Space Analysis, Pole Placement, Observers & LQR) | Sections 1 to 6, Worked Examples 1 to 6 |
| Norman S. Nise, *Control Systems Engineering* (8th ed., Wiley) | Ch. 10 (Frequency Response), Ch. 11 (Design via Frequency Response), Ch. 12 (Design via State Space) | Sections 1 to 6, Worked Examples 1, 2, 4, 6 |
| Richard C. Dorf & Robert H. Bishop, *Modern Control Systems* (13th ed., Pearson) | Ch. 8 (Frequency Response), Ch. 9 (Stability in Frequency Domain), Ch. 10 (Design), Ch. 11 (State Variable Design) | Sections 1 to 5 |
| Gene F. Franklin, J. David Powell & Abbas Emami-Naeini, *Feedback Control of Dynamic Systems* (8th ed., Pearson) | Ch. 6 (Frequency-Response Design Method), Ch. 7 (State-Space Design) | Sections 1, 2, 3, 5, 6, Worked Example 5 |
| Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp & Francis J. Doyle III, *Process Dynamics and Control* (4th ed., Wiley) | Ch. 14 (Frequency Response Analysis & Time-Delay Systems) | Section 3, Worked Example 3b |
| CHED Memorandum Order No. 97, s. 2017 | BSME Control Engineering syllabus | Scope and curriculum alignment |

### Figure inventory (`Images/`)

| Figure file | Section | Description and data basis |
|---|---|---|
| `ce-fd-01-bode-identification-and-resonance.webp` | Section 1 | Computed Bode magnitude and phase plots (exact vs. asymptotic) for Worked Example 1, showing $K_v = 10\text{ s}^{-1}$ intercept, $-3.0\text{ dB}$ corner error at $\omega_1 = 2$, and $+6.0\text{ dB}$ quadratic bump at $\omega_n = 20$. |
| `ce-fd-02-closed-loop-bandwidth-and-sensitivity.webp` | Section 2 | (a) Closed-loop $|T(j\omega)|_{\text{dB}}$ for $\zeta \in \{0.2, 0.35, 0.5, 0.707, 1.0\}$ highlighting Worked Example 2a. (b) Sensitivity trade-off $|S(j\omega)|_{\text{dB}}$ vs. $|T(j\omega)|_{\text{dB}}$. |
| `ce-fd-03-nyquist-unstable-and-delay.webp` | Section 3 | (a) Nyquist plot of open-loop unstable $K(s+2)/(s-1)$ ($P = 1$) for $K = 1.0$ vs. $K = 0.3$ (Worked Example 3a). (b) Nyquist delay spirals for $2e^{-Ls}/(s+1)$ at $L = 0, 0.5 L_{\max}, L_{\max}$ (Worked Example 3b). |
| `ce-fd-04-lead-lag-bode-design.webp` | Section 4 | Computed Bode magnitude and phase plots comparing uncompensated vs. lead-compensated $40/[s(s+2)]$ in Worked Example 4 ($PM$ raised from $18.0^\circ$ to $50.6^\circ$). |
| `ce-fd-05-state-feedback-tracking.webp` | Section 5 | (a) State-feedback block diagram with pre-gain $\bar{N}$. (b) Computed unit-step response of Worked Example 5 with $\bar{N} = 5.00$ vs. unscaled $\bar{N} = 1$. |
| `ce-fd-06-luenberger-observer-separation.webp` | Section 6 | (a) Combined observer-controller architecture for the Separation Principle. (b) Computed true state $x_2(t)$, estimate $\hat{x}_2(t)$, and estimation error $e_2(t)$ for Worked Example 6. |
