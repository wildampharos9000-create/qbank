---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed"
subtopic:
  - Free & harmonically excited SDOF systems
  - 2-DOF/MDOF, vibration absorbers & isolation
concepts:
  - forced harmonic SDOF response, vector force polygon, and exact displacement, velocity, and acceleration resonance peaks
  - transient startup beating, undamped resonant growth, and damped resonant buildup envelope
  - complex frequency response functions (receptance, mobility, accelerance)
  - cycle-by-cycle energy balance, half-power bandwidth Q-factor, Coulomb breakaway threshold, and structural hysteretic damping
  - rotating unbalance response peak shift, reciprocating primary and secondary inertia forces, ISO 21940-11 balance grades, and two-plane dynamic balancing
  - force and displacement transmissibility reciprocity, relative suspension rattle space, and seismic accelerometer phase linearity
  - analytical damped and undamped isolator sizing, flexible-floor deflection limits, concrete inertia blocks, and helical coil spring checks
  - damped Jeffcott rotor whirling, support boundary conditions, bearing compliance, axial thrust effect, and API separation margins
  - multi-rotor shaft critical speed via influence coefficients, Rayleigh upper bound, and Dunkerley lower bound
sources:
  - "Rao, Singiresu S., Vibration of Continuous Systems (2nd ed., John Wiley & Sons, 2019), Sec. 2.1.2 (pp. 36-41)"
  - "Rao, Singiresu S., Mechanical Vibrations (6th ed., Pearson, 2017), Ch. 3, 9, and 10 (cited by section)"
  - "Thomson, W. T. & Dahleh, M. D., Theory of Vibration with Applications (5th ed., Prentice Hall, 1998), Ch. 3 and 8 (cited by section)"
  - "Inman, D. J., Engineering Vibration (4th ed., Pearson, 2014), Ch. 2 and 5 (cited by section)"
  - "Hibbeler, R. C., Engineering Mechanics: Dynamics (14th ed., Pearson, 2016), Ch. 22 (cited by section)"
  - "ISO 21940-11:2016 (formerly ISO 1940-1), Mechanical vibration: Rotor balancing, Part 11"
status: unread
board-subject: MD
tags:
  - vibration-engineering
  - forced-vibration
  - transmissibility
  - vibration-isolation
  - shaft-critical-speed
  - rotating-unbalance
  - dynamic-balancing
  - rayleigh-dunkerley
  - reading-pack
needs:
  - "[[Vibrations]]"
---

# Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed

> [!abstract] Overview
> - **Section 1 (Forced harmonic response, transient beating, and FRF peaks):** rotating force phasor balance, exact peak shifts across displacement ($r_p < 1$), velocity ($r_v = 1$), and acceleration ($r_a > 1$), startup beating and resonant buildup envelopes, and complex frequency response functions (Worked Example 1).
> - **Section 2 (Energy balance, half-power bandwidth, and non-viscous forced damping):** work-per-cycle equilibrium, half-power $Q$-factor identification, Coulomb dry-friction forced response with the $F_0 > \frac{4}{\pi}\mu N$ breakaway threshold, and structural hysteretic damping (Worked Example 2).
> - **Section 3 (Rotating and reciprocating unbalance, ISO grades, and dynamic balancing):** centrifugal and reciprocating excitation, rightward peak shift of rotating unbalance, ISO 21940-11 balance quality grades, and two-plane dynamic balancing equations (Worked Example 3).
> - **Section 4 (Base excitation, transmissibility, rattle space, and seismic instruments):** reciprocity of force and motion transmissibility, relative travel $Z/Y$ clearance checks, and seismic accelerometer damping at $\zeta \approx 0.707$ (Worked Example 4).
> - **Section 5 (Practical vibration isolation, inertia blocks, and mount selection):** closed-form damped isolator sizing, flexible-floor static deflection rules, concrete inertia block ratios, and helical coil spring stability and surge checks (Worked Example 5).
> - **Section 6 (Shaft critical speed, damped Jeffcott whirling, and secondary effects):** synchronous whirl mechanics, support boundary condition multipliers, series bearing compliance, axial thrust reduction, and industrial speed-separation margins (Worked Example 6).
> - **Section 7 (Multi-rotor shafts: Rayleigh and Dunkerley bounds):** influence-coefficient static deflection superposition, Rayleigh upper bound, Dunkerley lower bound with distributed shaft mass, and the bracketing theorem (Worked Example 7).
> - **Section 8 and Guides:** seven folded self-checks, a 3-minute Board-Exam Solving Guide, grouped formula sheet (Appendix A), board traps (Appendix B), and source index with figure inventory (Appendix C). Multi-DOF modal analysis, tuned absorbers, continuous-system PDEs, and FFT machinery diagnostics continue in [[SDOF, MDOF, continuous & diagnostics]].

**Sources.** Singiresu S. Rao, *Vibration of Continuous Systems* (2nd ed., John Wiley & Sons, 2019), Section 2.1.2 (pp. 36 to 41), cited as *(Rao 2019, Sec. 2.1.2, pp. 36 to 41)*; Singiresu S. Rao, *Mechanical Vibrations* (6th ed., Pearson, 2017), Chapters 3, 9, and 10, cited by section as *(Rao MV, Sec. n.m)*; William T. Thomson and Marie Dillon Dahleh, *Theory of Vibration with Applications* (5th ed., Prentice Hall, 1998), Chapters 3 and 8, cited as *(Thomson & Dahleh, Sec. n.m)*; Daniel J. Inman, *Engineering Vibration* (4th ed., Pearson, 2014), Chapters 2 and 5, cited as *(Inman, Sec. n.m)*; R. C. Hibbeler, *Engineering Mechanics: Dynamics* (14th ed., Pearson, 2016), Chapter 22, cited as *(Hibbeler, Sec. 22.n)*; and ISO 21940-11:2016 (formerly ISO 1940-1) for rotor balance grades.

**How to read this pack.** This pack deepens the forced-vibration, isolation, and shaft-whirling foundations introduced in [[Vibrations]], keeping the exact same notation ($x(t)$, $m$, $k$, $c$, $\omega_n$, $\zeta$, $r = \omega/\omega_n$, $M(r)$, $\phi(r)$, $T_r$, $N_c$, $\delta_{\text{st}}$, $m_0 e$, $Q$, and $\Delta W_d$). Sections 1 and 2 build forced harmonic mechanics and energy dissipation. Sections 3 through 5 cover rotating unbalance, base excitation, and practical isolator sizing. Sections 6 and 7 develop single-rotor and multi-rotor shaft critical speed analysis.

**Assumed background.** Free undamped and damped SDOF vibration, equivalent spring stiffness, logarithmic decrement, and basic forced magnification from [[Vibrations]]; beam deflection formulas ($I = \pi d^4/64$, off-center loading, cantilever beams) from [[Mechanics of Deformable Bodies Overview|Mechanics of Deformable Bodies]]; shaft geometry and loading duties from [[Shaft Design]]; and second-order linear ODEs from [[Applications of Higher-Order ODEs]].

## 1. Forced harmonic vibration: transient beating, resonance peaks, and complex frequency response

An industrial compressor, motor-driven fan, or punch press bolted onto flexible mounts experiences continuous periodic shaking whenever it runs. In [[Vibrations]], the steady-state magnification factor $M(r)$ and phase lag $\phi(r)$ were introduced for a single-degree-of-freedom (SDOF) mass-spring-damper driven by $F(t) = F_0\cos(\omega t)$. To diagnose real machines during startup, frequency sweeps, and steady operation, an engineer needs three deeper tools: the rotating force polygon that explains why phase flips across resonance, the transient beating and buildup envelopes during machine run-up, and the exact peak shifts between displacement, velocity, and acceleration responses. *(Rao 2019, Sec. 2.1.2, pp. 36 to 41; Rao MV, Sec. 3.3 to 3.4)*

### 1.1 Force phasor balance and exact resonance peak shifts

Writing the forced SDOF equation of motion as $m\ddot{x} + c\dot{x} + kx = F_0\cos(\omega t)$ and substituting the steady-state solution $x_p(t) = X\cos(\omega t - \phi)$ places four harmonic force vectors into dynamic equilibrium at every instant *(Rao 2019, Sec. 2.1.2, pp. 37 to 40)*:

1. **Spring restoring force** ($-kX$): points directly opposite the displacement vector $X$.
2. **Inertia force** ($+m\omega^2 X$): points along the displacement vector $X$ ($180^\circ$ ahead of $-kX$).
3. **Viscous damping force** ($-c\omega X$): lags displacement by $90^\circ$ (opposing velocity $\dot{x}$).
4. **Applied driving force** ($F_0$): leads displacement by the phase angle $\phi$ and closes the vector polygon so the vector sum equals zero.

At $r = \omega/\omega_n = 1$, the spring force magnitude $kX$ and inertia force magnitude $m\omega_n^2 X$ are equal and cancel along the horizontal axis. Only the damping force $-c\omega_n X$ remains to balance $F_0$, which forces $F_0$ to sit at $\phi = 90^\circ$ ahead of displacement regardless of $\zeta$. Because $x_p(t)$ is harmonic, steady-state velocity and acceleration amplitudes scale with $\omega$ and $\omega^2$:

$$X = \frac{F_0}{k}\,M(r), \qquad V = \omega X = \frac{F_0}{\sqrt{km}}\,r\,M(r), \qquad A = \omega^2 X = \frac{F_0}{m}\,r^2\,M(r)$$

where $M(r) = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}$ and $\tan\phi = \frac{2\zeta r}{1 - r^2}$ (evaluated in quadrant I for $r < 1$, at $90^\circ$ for $r = 1$, and in quadrant II for $r > 1$).

Differentiating $M(r)$, $rM(r)$, and $r^2 M(r)$ with respect to $r$ reveals that **displacement, velocity, and acceleration do not peak at the same frequency** whenever damping is present *(Rao MV, Sec. 3.4; Thomson & Dahleh, Sec. 3.2)*:

| Response quantity | Dimensionless curve | Exact peak frequency ratio | Peak magnitude (for $\zeta < 1/\sqrt{2}$) |
|---|---|---|---|
| Displacement $X$ | $M(r) = \dfrac{1}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}$ | $r_p = \sqrt{1 - 2\zeta^2} < 1$ | $M_{\max} = \dfrac{1}{2\zeta\sqrt{1-\zeta^2}}$ |
| Velocity $V = \omega X$ | $r\,M(r)$ | $r_v = 1$ (exact) | $(rM)_{\max} = \dfrac{1}{2\zeta}$ |
| Acceleration $A = \omega^2 X$ | $r^2\,M(r)$ | $r_a = \dfrac{1}{\sqrt{1 - 2\zeta^2}} > 1$ | $(r^2 M)_{\max} = \dfrac{1}{2\zeta\sqrt{1-\zeta^2}}$ |

Velocity resonance always occurs at exact $r = 1$ ($\omega = \omega_n$) because at $r = 1$ the applied force is $100\%$ in phase with velocity ($\sin\phi = 1$) and mechanical power transfer into the system reaches its peak. For $\zeta \ge 1/\sqrt{2} \approx 0.707$, displacement has no resonant peak and decreases monotonically from $M(0) = 1$, while acceleration rises monotonically toward $1$.

> [!tip] Quick fact
> Under constant-amplitude harmonic forcing $F_0\cos(\omega t)$ with light damping ($\zeta < 0.707$), the displacement peak sits **below** $\omega_n$ ($r_p = \sqrt{1-2\zeta^2}$), the velocity peak sits **at** $\omega_n$ ($r_v = 1$), and the acceleration peak sits **above** $\omega_n$ ($r_a = 1/\sqrt{1-2\zeta^2}$).

### 1.2 Transient startup behavior: beating and resonant growth

When a machine starts from rest ($x(0) = 0$, $\dot{x}(0) = 0$) under harmonic forcing $F_0\cos(\omega t)$, the total motion combines the homogeneous transient and the steady-state particular response *(Rao 2019, Sec. 2.1.2, pp. 36 to 38; Rao MV, Sec. 3.3)*:

- **Undamped beating ($\zeta = 0$, $\omega \approx \omega_n$):** When the driving frequency sits close to $\omega_n$ without hitting it, the two cosines interfere constructively and destructively:
  $$x(t) = \frac{F_0/k}{1 - r^2}\bigl[\cos(\omega t) - \cos(\omega_n t)\bigr] = \frac{2(F_0/k)}{1 - r^2}\sin\!\left(\frac{\omega_n - \omega}{2}\,t\right)\sin\!\left(\frac{\omega_n + \omega}{2}\,t\right)$$
  The fast oscillation runs at the average frequency $\frac{\omega_n + \omega}{2}$, while its outer amplitude envelope pulses slowly at the **beat frequency** $\omega_b = |\omega_n - \omega|$ (beat period $\tau_b = \frac{2\pi}{|\omega_n - \omega|}$). Two poorly synchronized twin pumps or engines bolted to the same skid produce this exact throbbing sound.
- **Undamped exact resonance ($\zeta = 0$, $\omega = \omega_n$):** Taking the limit $\omega \to \omega_n$ gives unbounded linear growth with time:
  $$x(t) = \frac{F_0}{2m\omega_n}\,t\sin(\omega_n t) = \frac{\delta_{\text{st}}\,\omega_n}{2}\,t\sin(\omega_n t)$$
  Each complete cycle adds $\pi\,\delta_{\text{st}}$ to the peak amplitude.
- **Damped resonant startup ($\zeta > 0$, $\omega = \omega_n$):** With light viscous damping starting from rest, the resonant oscillation builds along an exponential saturation envelope toward $X_{\text{res}} = \delta_{\text{st}}/(2\zeta)$:
  $$X_{\text{env}}(t) \approx \frac{\delta_{\text{st}}}{2\zeta}\left(1 - e^{-\zeta\omega_n t}\right)$$
  This explains why a flexible turbine shaft can pass safely through its critical speed if it accelerates rapidly enough: resonance needs roughly $N_{90} = \frac{-\ln(0.10)}{2\pi\zeta} \approx \frac{0.366}{\zeta}$ cycles at $r = 1$ to reach $90\%$ of its steady-state peak.

### 1.3 Complex frequency response functions

Writing the harmonic input in complex exponential form $F(t) = F_0 e^{j\omega t}$ and the steady-state output as $x_p(t) = \bar{X} e^{j\omega t}$ turns the differential equation into an algebraic ratio called the **receptance** (complex frequency response function, FRF) *(Rao MV, Sec. 3.4; Inman, Sec. 2.4)*:

$$H(\omega) = \frac{\bar{X}}{F_0} = \frac{1}{(k - m\omega^2) + j c\omega} = \frac{1/k}{(1 - r^2) + j(2\zeta r)}$$

> [!info] Frequency response function (FRF)
> A **frequency response function (FRF)** is the complex ratio of steady-state harmonic output to harmonic force input as a function of excitation frequency $\omega$.
>
> Engineers use three standard forms depending on the sensor: **receptance** $\alpha(\omega) = \bar{X}/F_0 = H(\omega)$ (displacement per unit force, $\text{m/N}$), **mobility** $Y(\omega) = \bar{V}/F_0 = j\omega H(\omega)$ (velocity per unit force, $\text{m/(s}\cdot\text{N)}$), and **accelerance** (or inertance) $A(\omega) = \bar{A}/F_0 = -\omega^2 H(\omega)$ (acceleration per unit force, $\text{m/(s}^2\cdot\text{N)}$).
>
> *(Rao MV, Sec. 3.4; Inman, Sec. 2.4)*

Its magnitude $|H(\omega)| = \frac{M(r)}{k}$ and phase $\angle H(\omega) = -\phi(r)$ form the **Bode plot** used in experimental modal testing. At exact resonance ($r = 1$), the real part of the denominator vanishes, so $H(\omega_n) = \frac{-j}{c\omega_n}$ is purely imaginary.

![[fsdof-01-forced-phasor-beating-frf.webp|480]]
*Left: rotating force phasor polygon at exact resonance ($r = 1$), where spring and inertia forces cancel and applied force $F_0$ balances viscous damping at $\phi = 90^\circ$. Center: undamped beating ($r = 0.90$) compared against the damped resonant startup envelope ($\zeta = 0.05$). Right: exact peak shift across displacement ($r_p < 1$), velocity ($r_v = 1$), and acceleration ($r_a > 1$) for $\zeta = 0.25$. Plotted from Rao 2019, Sec. 2.1.2, pp. 36 to 41.*

> [!example] Worked Example 1. Forced harmonic response, peak frequencies, and resonant startup cycles
> A $25\ \text{kg}$ reciprocating pump sub-assembly rests on elastic mounts with total stiffness $k = 10{,}000\ \text{N/m}$ and viscous damping $c = 150\ \text{N}\cdot\text{s/m}$. A vertical harmonic force of amplitude $F_0 = 300\ \text{N}$ acts at $f = 3.80\ \text{Hz}$. Determine (a) $\omega_n$, $\zeta$, and $r$, (b) the steady-state displacement amplitude $X$, velocity amplitude $V$, acceleration amplitude $A$, and phase lag $\phi$, (c) the exact frequencies where displacement, velocity, and acceleration peak, and (d) how many cycles at resonance are needed to reach $90\%$ of steady-state resonant amplitude starting from rest. *(Based on Rao 2019, Sec. 2.1.2, pp. 36 to 41)*
>
> **Basis:** Linear viscously damped SDOF system; steady state for parts (a) to (c) and exponential buildup envelope for part (d).
>
> **Step 1. Compute $\omega_n$, $f_n$, $c_c$, $\zeta$, $\omega$, and $r$**
> $$\omega_n = \sqrt{\frac{k}{m}} = \sqrt{\frac{10{,}000\ \text{N/m}}{25\ \text{kg}}} = 20.00\ \text{rad/s}, \qquad f_n = \frac{20.00\ \text{rad/s}}{2\pi} = 3.183\ \text{Hz}$$
> $$c_c = 2\sqrt{km} = 2\sqrt{(10{,}000\ \text{N/m})(25\ \text{kg})} = 1000\ \text{N}\cdot\text{s/m}$$
> $$\zeta = \frac{c}{c_c} = \frac{150\ \text{N}\cdot\text{s/m}}{1000\ \text{N}\cdot\text{s/m}} = 0.150$$
> $$\omega = 2\pi f = 2\pi(3.80\ \text{Hz}) = 23.88\ \text{rad/s}, \qquad r = \frac{\omega}{\omega_n} = \frac{23.88\ \text{rad/s}}{20.00\ \text{rad/s}} = 1.194$$
>
> **Step 2. Compute steady-state $X$, $V$, $A$, and phase lag $\phi$ at $3.80\ \text{Hz}$**
> $$\delta_{\text{st}} = \frac{F_0}{k} = \frac{300\ \text{N}}{10{,}000\ \text{N/m}} = 0.0300\ \text{m} = 30.0\ \text{mm}$$
> $$M(r) = \frac{1}{\sqrt{(1 - 1.1938^2)^2 + [2(0.150)(1.1938)]^2}} = \frac{1}{\sqrt{(-0.4252)^2 + (0.3581)^2}} = 1.799$$
> $$X = \delta_{\text{st}}\,M(r) = (30.0\ \text{mm})(1.7989) = 54.0\ \text{mm}$$
> $$V = \omega X = (23.88\ \text{rad/s})(0.05397\ \text{m}) = 1.29\ \text{m/s}$$
> $$A = \omega^2 X = (23.88\ \text{rad/s})^2(0.05397\ \text{m}) = 30.8\ \text{m/s}^2$$
> Since $r > 1$, $1 - r^2 < 0$, placing $\phi$ in quadrant II:
> $$\phi = 180^\circ + \tan^{-1}\!\left(\frac{0.3581}{-0.4252}\right) = 180^\circ - 40.1^\circ = 139.9^\circ$$
>
> **Step 3. Compute exact displacement, velocity, and acceleration peak frequencies**
> $$r_p = \sqrt{1 - 2(0.150)^2} = 0.9772 \implies f_p = (0.9772)(3.183\ \text{Hz}) = 3.11\ \text{Hz}$$
> $$r_v = 1.000 \implies f_v = f_n = 3.18\ \text{Hz}$$
> $$r_a = \frac{1}{\sqrt{1 - 2(0.150)^2}} = 1.0233 \implies f_a = (1.0233)(3.183\ \text{Hz}) = 3.26\ \text{Hz}$$
>
> **Step 4. Compute startup cycles to reach $90\%$ of steady-state resonant amplitude**
> $$1 - e^{-\zeta\omega_n t} = 0.90 \implies \zeta(2\pi N_{90}) = -\ln(0.10) = 2.3026$$
> $$N_{90} = \frac{2.3026}{2\pi(0.150)} = 2.44\ \text{cycles}$$
>
> > [!success] Answer
> > (a) $\omega_n = 20.0\ \text{rad/s}$ ($3.18\ \text{Hz}$), $\zeta = 0.150$, $r = 1.194$; (b) $X = 54.0\ \text{mm}$, $V = 1.29\ \text{m/s}$, $A = 30.8\ \text{m/s}^2$, $\phi = 139.9^\circ$; (c) $f_p = 3.11\ \text{Hz}$, $f_v = 3.18\ \text{Hz}$, $f_a = 3.26\ \text{Hz}$; (d) $2.44\ \text{cycles}$ at resonance.

## 2. Energy balance, half-power bandwidth, and non-viscous forced damping

Real machines rarely contain pure oil-filled viscous dashpots. Damping in bolted structural joints, slideways, leaf springs, and elastomeric pads comes from dry Coulomb friction or internal material hysteresis. Rather than solving nonlinear piecewise equations for every mount, engineers equate energy dissipated per cycle to an **equivalent viscous damping coefficient** $c_{\text{eq}}$ so linear forced-response formulas stay usable. *(Rao MV, Sec. 3.8 to 3.10; Thomson & Dahleh, Sec. 3.3 and 3.7)*

### 2.1 Cycle-by-cycle energy balance and half-power bandwidth

Over one full steady-state cycle ($0 \le t \le 2\pi/\omega$) with $x(t) = X\cos(\omega t - \phi)$, the spring and inertia forces are conservative and perform zero net work. Steady-state amplitude settles at the exact value where external work input per cycle $\Delta W_{\text{in}}$ equals damper energy dissipation $\Delta W_d$ *(Rao MV, Sec. 3.9)*:

$$\Delta W_{\text{in}} = \oint F(t)\,dx = \pi F_0 X \sin\phi, \qquad \Delta W_d = \oint c\dot{x}\,dx = \pi c \omega X^2$$

Setting $\Delta W_{\text{in}} = \Delta W_d$ gives $X = \frac{F_0\sin\phi}{c\omega}$. At resonance ($\phi = 90^\circ$, $\sin\phi = 1$), this reduces immediately to $X_{\text{res}} = \frac{F_0}{c\omega_n} = \frac{\delta_{\text{st}}}{2\zeta}$.

In field testing where free-decay plucking is impractical, engineers sweep a shaker across resonance and measure the **half-power frequencies** $f_1$ and $f_2$ where amplitude drops to $M_{\max}/\sqrt{2} \approx 0.707\,M_{\max}$ (where dissipated power $\propto X^2$ is half its peak value). For light damping ($\zeta \le 0.1$), the **quality factor** $Q$ and damping ratio satisfy *(Thomson & Dahleh, Sec. 3.3)*:

$$Q = \frac{1}{2\zeta} \approx \frac{f_n}{f_2 - f_1} = \frac{\omega_n}{\omega_2 - \omega_1} \implies \zeta \approx \frac{f_2 - f_1}{2 f_n}$$

> [!tip] Quick fact
> A sharp, narrow resonant peak means high $Q$ and very low damping ($\zeta = \frac{\Delta f}{2f_n}$). Doubling the damping ratio cuts the resonant peak height in half and doubles the half-power bandwidth $\Delta f = f_2 - f_1$.

### 2.2 Forced vibration with Coulomb (dry-friction) damping

In a slideway or dry-friction damper with constant friction force $F_d = \mu N$, the hysteresis loop is a rectangle of width $2X$ and height $2F_d$, whose area equals the energy loss $\Delta W_{\text{Coulomb}} = 4\mu N X$ per cycle. Equating $\Delta W_{\text{Coulomb}} = \pi c_{\text{eq}}\omega X^2$ gives the **equivalent viscous damping** *(Rao MV, Sec. 3.8; Thomson & Dahleh, Sec. 3.7)*:

$$c_{\text{eq}} = \frac{4\mu N}{\pi \omega X}$$

Substituting $c_{\text{eq}}$ into the forced-response amplitude formula and solving for $X$ yields:

$$X = \frac{F_0/k}{|1 - r^2|}\sqrt{1 - \left(\frac{4\mu N}{\pi F_0}\right)^2}, \qquad \tan\phi = \frac{\pm \frac{4\mu N}{\pi F_0}}{\sqrt{1 - \left(\frac{4\mu N}{\pi F_0}\right)^2}}$$

This equation exposes a sharp physical difference between dry friction and viscous damping. Viscous dissipation grows as $X^2$, so it always overtakes linear input work ($\pi F_0 X$) and caps resonant amplitude. Coulomb dissipation grows only linearly as $4\mu N X$. Therefore:

- If $F_0 > \frac{4}{\pi}\mu N \approx 1.273\,\mu N$, energy input per cycle exceeds friction dissipation at every amplitude when $r = 1$, so **resonant amplitude grows without bound** just like an undamped system.
- If $F_0 < \frac{4}{\pi}\mu N$, continuous harmonic sliding cannot persist at resonance; the mass enters intermittent stick-slip motion and friction caps the response.

> [!info] Equivalent viscous damping ($c_{\text{eq}}$)
> **Equivalent viscous damping ($c_{\text{eq}}$)** is the fictitious linear viscous damping coefficient that dissipates the exact same mechanical energy per cycle as a non-viscous damping mechanism at a given frequency $\omega$ and amplitude $X$.
>
> Formula: $c_{\text{eq}} = \dfrac{\Delta W}{\pi \omega X^2}$, with units of $\text{N}\cdot\text{s/m}$.
>
> *(Rao MV, Sec. 3.9)*

### 2.3 Structural (hysteretic) damping

Rubber mounts, composite beams, and welded steel frames dissipate energy through internal material hysteresis that depends on strain amplitude squared ($X^2$) and is **independent of frequency** $\omega$: $\Delta W_{\text{hyst}} = \pi h X^2 = \pi \eta k X^2$, where $h$ is the hysteresis damping constant and $\eta = h/k$ is the dimensionless **structural loss factor** *(Rao MV, Sec. 3.10; Inman, Sec. 2.7)*.

Equating $\pi\eta k X^2 = \pi c_{\text{eq}}\omega X^2$ gives $c_{\text{eq}} = \frac{\eta k}{\omega}$. Substituting $c_{\text{eq}}$ into the complex stiffness $k^* = k(1 + j\eta)$ produces a clean, frequency-independent damping term in the steady-state response:

$$X = \frac{F_0/k}{\sqrt{(1 - r^2)^2 + \eta^2}}, \qquad \tan\phi = \frac{\eta}{1 - r^2}$$

At exact resonance ($r = 1$), $X_{\text{res}} = \frac{F_0}{\eta k} = \frac{\delta_{\text{st}}}{\eta}$, meaning the loss factor $\eta$ plays the exact role of $2\zeta$ at resonance ($\zeta_{\text{eq}} = \eta/2$). Typical loss factors range from $\eta \approx 0.001$ to $0.005$ for solid steel, $0.02$ to $0.06$ for bolted steel structures, and $0.10$ to $0.30$ for industrial rubber isolators.

![[fsdof-02-hysteresis-and-nonviscous-damping.webp|480]]
*Left: force-displacement hysteresis loops comparing viscous elliptical loss ($\propto \omega X^2$), Coulomb rectangular loss ($\propto X$), and structural elliptical loss ($\propto k X^2$, independent of $\omega$). Right: forced Coulomb-damped amplitude showing unbounded resonance whenever $F_0 > \frac{4}{\pi}\mu N$. Plotted from Rao MV, Sec. 3.8 to 3.10.*

> [!example] Worked Example 2. Half-power bandwidth damping identification and Coulomb breakaway check
> (a) During a swept-sine shaker test on a steel blower frame, the resonant peak occurs at $f_n = 24.0\ \text{Hz}$ and the two half-power ($0.707\,X_{\max}$) frequencies are measured at $f_1 = 22.8\ \text{Hz}$ and $f_2 = 25.2\ \text{Hz}$. Determine the quality factor $Q$ and damping ratio $\zeta$. (b) A $50\ \text{kg}$ machine slide rides on dry cast-iron ways ($\mu = 0.15$) tied to a spring of stiffness $k = 20{,}000\ \text{N/m}$. Find the critical harmonic force threshold above which resonant amplitude becomes unbounded, and compute the steady-state amplitude and equivalent viscous damping $c_{\text{eq}}$ when $F_0 = 120\ \text{N}$ acts at $r = 0.80$. *(Based on Rao MV, Sec. 3.8; Thomson & Dahleh, Sec. 3.3)*
>
> **Basis:** Lightly damped half-power approximation for (a); Coulomb equivalent-viscous steady-state formula with $g = 9.80665\ \text{m/s}^2$ for (b).
>
> **Step 1. Compute $Q$ and $\zeta$ from half-power frequencies**
> $$\Delta f = f_2 - f_1 = 25.2\ \text{Hz} - 22.8\ \text{Hz} = 2.40\ \text{Hz}$$
> $$Q = \frac{f_n}{\Delta f} = \frac{24.0\ \text{Hz}}{2.40\ \text{Hz}} = 10.0$$
> $$\zeta = \frac{1}{2Q} = \frac{1}{2(10.0)} = 0.0500$$
>
> **Step 2. Compute dry-friction force $F_d$ and critical breakaway force $F_{\text{crit}}$**
> $$N = mg = (50\ \text{kg})(9.80665\ \text{m/s}^2) = 490.3\ \text{N}$$
> $$F_d = \mu N = (0.15)(490.3\ \text{N}) = 73.55\ \text{N}$$
> $$F_{\text{crit}} = \frac{4}{\pi}F_d = \frac{4}{\pi}(73.55\ \text{N}) = 93.65\ \text{N}$$
> Because $F_0 = 120\ \text{N} > 93.65\ \text{N}$, friction cannot cap resonance at $r = 1$.
>
> **Step 3. Compute steady-state amplitude $X$ and $c_{\text{eq}}$ at $r = 0.80$**
> $$\frac{4 F_d}{\pi F_0} = \frac{93.65\ \text{N}}{120\ \text{N}} = 0.7804$$
> $$X = \frac{120\ \text{N}/(20{,}000\ \text{N/m})}{|1 - 0.80^2|}\sqrt{1 - 0.7804^2} = \frac{0.00600\ \text{m}}{0.360}(0.6253) = 0.01042\ \text{m} = 10.42\ \text{mm}$$
> $$\omega_n = \sqrt{\frac{20{,}000\ \text{N/m}}{50\ \text{kg}}} = 20.00\ \text{rad/s}, \qquad \omega = (0.80)(20.00\ \text{rad/s}) = 16.00\ \text{rad/s}$$
> $$c_{\text{eq}} = \frac{4 F_d}{\pi \omega X} = \frac{4(73.55\ \text{N})}{\pi(16.00\ \text{rad/s})(0.01042\ \text{m})} = 561.6\ \text{N}\cdot\text{s/m}$$
>
> > [!success] Answer
> > (a) $Q = 10.0$ and $\zeta = 0.050$; (b) $F_{\text{crit}} = 93.65\ \text{N}$, and at $F_0 = 120\ \text{N}$, $r = 0.80$: $X = 10.42\ \text{mm}$ and $c_{\text{eq}} = 562\ \text{N}\cdot\text{s/m}$.

## 3. Rotating and reciprocating unbalance, and rotor balancing

In fans, centrifugal pumps, electric motors, and steam turbines, the driving force does not come from an external shaker of fixed amplitude. It comes from an eccentric rotor mass $m_0$ spinning at distance $e$ from the bearing axis, which produces a centrifugal force $F_0 = m_0 e \omega^2$ proportional to speed squared. Because $F_0$ grows with $\omega^2$, rotating unbalance behaves differently from constant-force excitation at both low and high speeds. *(Rao MV, Sec. 3.5; Thomson & Dahleh, Sec. 3.4)*

### 3.1 Rotating unbalance peak shift, transmitted force, and reciprocating harmonics

As introduced in [[Vibrations]], a machine of total mass $M$ containing rotating unbalance $U = m_0 e$ on vertical mounts $(k, c)$ follows:

$$\frac{MX}{m_0 e} = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \tan\phi = \frac{2\zeta r}{1 - r^2}$$

Notice that $\frac{MX}{m_0 e}$ has the exact mathematical shape of the acceleration curve $r^2 M(r)$ from Section 1.1. Two engineering consequences follow immediately:

1. **Rightward peak shift:** Unlike constant-force excitation (whose peak sits below $r = 1$), rotating unbalance peaks **above** the undamped natural frequency at $r_p = \frac{1}{\sqrt{1 - 2\zeta^2}} > 1$ (for $\zeta < 0.707$), with peak value $\left(\frac{MX}{m_0 e}\right)_{\max} = \frac{1}{2\zeta\sqrt{1-\zeta^2}}$.
2. **Transmitted force under unbalance:** The dynamic force transmitted into the floor is $F_T = F_0\,T_r = (m_0 e \omega^2)\,T_r$. At high speed ($r \gg 1$) with zero damping, $T_r \approx 1/r^2$, so $\omega^2$ cancels and transmitted force approaches a constant plateau $F_T \to k(m_0 e / M)$. Adding viscous damping at high speed causes $T_r$ to decay only as $2\zeta/r$, so $F_T$ grows linearly with speed instead of staying flat.

**Reciprocating machinery excitation:** In single-cylinder compressors and internal combustion engines (piston/pin reciprocating mass $m_{\text{rec}}$, crank radius $r_c$, connecting-rod length $l$), slider-crank kinematics generate two primary vertical shaking harmonics along the cylinder axis *(Rao MV, Sec. 9.4)*:

$$F_{\text{rec}}(t) \approx \underbrace{m_{\text{rec}} r_c \omega^2 \cos(\omega t)}_{\text{Primary } (1\times\text{RPM})} + \underbrace{m_{\text{rec}} r_c \omega^2 \left(\frac{r_c}{l}\right)\cos(2\omega t)}_{\text{Secondary } (2\times\text{RPM})}$$

Each harmonic can excite its own resonance when either $1\times\text{RPM}$ or $2\times\text{RPM}$ matches the mount natural frequency.

### 3.2 ISO 21940-11 balance quality grades

Because practical machining tolerances always leave a small residual eccentricity $e > 0$, **ISO 21940-11:2016** (formerly ISO 1940-1) specifies the maximum permissible specific unbalance $e_{\text{per}}$ through a constant peripheral velocity product called the **balance quality grade $G$** (in $\text{mm/s}$):

$$G = e_{\text{per}}\,\omega \implies U_{\text{per}} = m_{\text{rotor}}\,e_{\text{per}} = \frac{m_{\text{rotor}}\,G}{\omega}$$

where $m_{\text{rotor}}$ is the rotor mass (kg), $\omega = 2\pi N/60$ is maximum service angular speed ($\text{rad/s}$), $e_{\text{per}}$ is in $\text{mm}$ (multiply by $1000$ for $\mu\text{m}$), and $U_{\text{per}}$ is in $\text{g}\cdot\text{mm}$ (when $m_{\text{rotor}}$ is in $\text{kg}$ and $e_{\text{per}}$ is in $\mu\text{m}$).

| ISO Grade $G$ ($\text{mm/s}$) | Typical industrial machinery |
|---|---|
| **G16** | Drive shafts, agricultural machinery, crushing machinery |
| **G6.3** | Centrifugal pumps, industrial fans, flywheels, general electric motor armatures |
| **G2.5** | Steam and gas turbines, turbocompressors, medium/large high-speed electric motors |
| **G1.0** | Grinding machine drives, precision spindles |

> [!tip] Quick fact
> For any fixed ISO grade $G$, doubling the operating speed $N$ cuts the allowable residual unbalance $U_{\text{per}} = m_{\text{rotor}} G/\omega$ in **half**, because centrifugal force scales with $\omega^2$.

### 3.3 Single-plane (static) vs. two-plane (dynamic) balancing

As defined in [[Vibrations]], a thin disk (length-to-diameter ratio $L/D < 0.5$ at moderate speed) requires only **single-plane (static) balancing** so that the net centrifugal force vanishes: $\sum m_i \mathbf{r}_i = \mathbf{0}$.

Long rotors (pump shafts, fan drums, motor armatures, turbine rotors) carry unbalance masses at different axial stations $z_i$. Even if $\sum m_i \mathbf{r}_i = \mathbf{0}$, two equal opposite unbalances separated axially by distance $d$ create a rotating **rocking couple** of magnitude $m r \omega^2 d$ that hammers both bearings out of phase. Eliminating both net force and rocking couple requires **two-plane (dynamic) balancing** at two chosen correction planes A ($z_A = 0$) and B ($z_B = L$) *(Rao MV, Sec. 9.2; Hibbeler, Sec. 21.4)*:

1. **Take moments about Plane A** (eliminates $m_A$ immediately):
   $$\sum m_i \mathbf{r}_i z_i + m_B \mathbf{r}_B z_B = \mathbf{0} \implies m_B \mathbf{r}_B = -\frac{1}{z_B}\sum m_i \mathbf{r}_i z_i$$
2. **Enforce radial force equilibrium** (solves for $m_A$):
   $$\sum m_i \mathbf{r}_i + m_A \mathbf{r}_A + m_B \mathbf{r}_B = \mathbf{0} \implies m_A \mathbf{r}_A = -\left(\sum m_i \mathbf{r}_i + m_B \mathbf{r}_B\right)$$

Resolve every vector $\mathbf{r}_i = (r_i\cos\theta_i,\ r_i\sin\theta_i)$ into orthogonal $x$ and $y$ components, solve for $(m_B)_x, (m_B)_y$ and $(m_A)_x, (m_A)_y$, and convert back to magnitude and angle ($\theta = \text{atan2}(y, x)$).

![[fsdof-03-rotating-unbalance-and-two-plane-balancing.webp|480]]
*Left: dimensionless rotating-unbalance amplitude $MX/(m_0 e)$ showing peaks shifting right of $r = 1$ ($r_p = 1/\sqrt{1-2\zeta^2}$) and approaching the self-centering limit $X \to m_0 e/M$. Right: two-plane dynamic balancing geometry with correction planes A and B satisfying both force and moment equilibrium. Plotted from Rao MV, Sec. 3.5 and 9.2.*

> [!example] Worked Example 3. Rotating unbalance peak, ISO G6.3 limit, and two-plane dynamic balancing
> **(a)** An $80\ \text{kg}$ industrial blower assembly rests on mounts of total stiffness $k = 32{,}000\ \text{N/m}$ and $\zeta = 0.12$. Its $40\ \text{kg}$ impeller runs at $1800\ \text{rpm}$ and carries an unbalance of $m_0 = 0.15\ \text{kg}$ at $e = 120\ \text{mm}$. Find the steady-state amplitude $X$ at $1800\ \text{rpm}$, the exact speed $N_p$ where amplitude peaks during run-up, the transmitted floor force $F_T$ at $1800\ \text{rpm}$, and the ISO G6.3 permissible residual unbalance $U_{\text{per}}$ for the $40\ \text{kg}$ rotor.
> **(b)** A long rotor has two unbalance masses: $m_1 = 2.0\ \text{kg}$ at $r_1 = 0.15\ \text{m}$, $\theta_1 = 0^\circ$, $z_1 = 0.20\ \text{m}$; and $m_2 = 1.5\ \text{kg}$ at $r_2 = 0.20\ \text{m}$, $\theta_2 = 90^\circ$, $z_2 = 0.60\ \text{m}$. Determine the correction masses $m_A$ (at $z_A = 0$) and $m_B$ (at $z_B = 0.80\ \text{m}$) placed at correction radius $r_c = 0.25\ \text{m}$. *(Based on Rao MV, Sec. 3.5 and 9.2; ISO 21940-11)*
>
> **Basis:** Linear SDOF vertical response for (a); rigid-rotor two-plane vector balance for (b).
>
> **Step 1. Compute $\omega_n$, $\omega$, $r$, and operating amplitude $X$ for part (a)**
> $$\omega_n = \sqrt{\frac{32{,}000\ \text{N/m}}{80\ \text{kg}}} = 20.00\ \text{rad/s} \quad (N_n = 191.0\ \text{rpm})$$
> $$\omega = \frac{2\pi(1800\ \text{rpm})}{60\ \text{s/min}} = 188.5\ \text{rad/s}, \qquad r = \frac{188.5\ \text{rad/s}}{20.00\ \text{rad/s}} = 9.425$$
> $$\frac{m_0 e}{M} = \frac{(0.15\ \text{kg})(0.120\ \text{m})}{80\ \text{kg}} = 0.225\ \text{mm}$$
> $$X = (0.225\ \text{mm})\frac{9.425^2}{\sqrt{(1 - 9.425^2)^2 + [2(0.12)(9.425)]^2}} = (0.225\ \text{mm})(1.0110) = 0.228\ \text{mm}$$
>
> **Step 2. Compute exact run-up peak speed $N_p$, transmitted force $F_T$, and ISO G6.3 limit**
> $$r_p = \frac{1}{\sqrt{1 - 2(0.12)^2}} = 1.0147 \implies N_p = (1.0147)(190.99\ \text{rpm}) = 193.8\ \text{rpm}$$
> $$F_0 = m_0 e \omega^2 = (0.15\ \text{kg})(0.120\ \text{m})(188.5\ \text{rad/s})^2 = 639.6\ \text{N}$$
> $$T_r = \sqrt{\frac{1 + [2(0.12)(9.425)]^2}{(1 - 9.425^2)^2 + [2(0.12)(9.425)]^2}} = 0.02815 \implies F_T = (639.6\ \text{N})(0.02815) = 18.0\ \text{N}$$
> $$e_{\text{per}} = \frac{G}{\omega} = \frac{6.3\ \text{mm/s}}{188.5\ \text{rad/s}} = 0.0334\ \text{mm} = 33.4\ \mu\text{m}$$
> $$U_{\text{per}} = m_{\text{rotor}}\,e_{\text{per}} = (40\ \text{kg})(33.42\ \mu\text{m}) = 1337\ \text{g}\cdot\text{mm}$$
> (The actual unbalance $m_0 e = 18{,}000\ \text{g}\cdot\text{mm}$ exceeds ISO G6.3 by $13.5\times$, so the rotor must be balanced before relying on mounts.)
>
> **Step 3. Solve two-plane dynamic balancing for part (b)**
> Unbalance vectors: $m_1\mathbf{r}_1 = (0.30,\ 0)\ \text{kg}\cdot\text{m}$ at $z_1 = 0.20\ \text{m}$; $m_2\mathbf{r}_2 = (0,\ 0.30)\ \text{kg}\cdot\text{m}$ at $z_2 = 0.60\ \text{m}$.
> Moments about Plane A ($z_A = 0$):
> $$(m_B)_x = -\frac{(0.30\ \text{kg}\cdot\text{m})(0.20\ \text{m})}{(0.25\ \text{m})(0.80\ \text{m})} = -0.300\ \text{kg}, \qquad (m_B)_y = -\frac{(0.30\ \text{kg}\cdot\text{m})(0.60\ \text{m})}{(0.25\ \text{m})(0.80\ \text{m})} = -0.900\ \text{kg}$$
> $$m_B = \sqrt{(-0.300)^2 + (-0.900)^2} = 0.949\ \text{kg}, \qquad \theta_B = \text{atan2}(-0.900,\ -0.300) = 251.6^\circ$$
> Force equilibrium for Plane A:
> $$(m_A)_x = -\frac{0.30 + (-0.300)(0.25)}{0.25} = -0.900\ \text{kg}, \qquad (m_A)_y = -\frac{0.30 + (-0.900)(0.25)}{0.25} = -0.300\ \text{kg}$$
> $$m_A = \sqrt{(-0.900)^2 + (-0.300)^2} = 0.949\ \text{kg}, \qquad \theta_A = \text{atan2}(-0.300,\ -0.900) = 198.4^\circ$$
>
> > [!success] Answer
> > (a) $X = 0.228\ \text{mm}$, $N_p = 193.8\ \text{rpm}$, $F_T = 18.0\ \text{N}$, and ISO G6.3 limit $U_{\text{per}} = 1337\ \text{g}\cdot\text{mm}$; (b) $m_A = 0.949\ \text{kg}$ at $198.4^\circ$ and $m_B = 0.949\ \text{kg}$ at $251.6^\circ$.

## 4. Base excitation, force and motion transmissibility, and seismic instruments

In vehicle suspensions, shipping crates, and precision metrology tables mounted on vibrating factory floors, the disturbance enters through the **foundation motion** $y(t) = Y\cos(\omega t)$ rather than a force applied directly to the mass. Engineers must track two separate displacements: the **absolute motion** $x(t)$ (which determines how much shock reaches the cargo or passenger) and the **relative motion** $z(t) = x(t) - y(t)$ (which determines how much spring stroke or rattle-space clearance the suspension needs before bottoming out). *(Rao MV, Sec. 3.6 and 10.5; Thomson & Dahleh, Sec. 3.5 to 3.6)*

### 4.1 Reciprocity of force and motion transmissibility

For base motion $y(t) = Y\cos(\omega t)$, the equation of motion is:

$$m\ddot{x} + c\dot{x} + kx = c\dot{y} + ky$$

Solving for the steady-state absolute amplitude $X$ produces the exact same dimensionless **transmissibility ratio $T_r$** derived in [[Vibrations]] for force isolation ($F_T/F_0$) *(Rao MV, Sec. 3.6)*:

$$T_r = \frac{X}{Y} = \frac{F_T}{F_0} = \sqrt{\frac{1 + (2\zeta r)^2}{(1 - r^2)^2 + (2\zeta r)^2}}$$

The phase angle by which $x(t)$ lags base motion $y(t)$ (and by which transmitted force $F_T$ lags applied force $F_0$) is $\phi_T = \phi - \psi$, where $\tan\phi = \frac{2\zeta r}{1 - r^2}$ and $\tan\psi = 2\zeta r$:

$$\tan\phi_T = \frac{2\zeta r^3}{1 - r^2 + (2\zeta r)^2}$$

Because $T_r = 1$ at $r = \sqrt{2} \approx 1.414$ for every value of $\zeta$, any mount operating below $r = \sqrt{2}$ **amplifies** floor vibration ($T_r > 1$), whereas any mount above $r = \sqrt{2}$ **isolates** it ($T_r < 1$).

### 4.2 Relative motion (rattle space) and transmitted force

Rewriting the base-excitation equation in terms of **relative displacement** $z = x - y$ gives $m\ddot{z} + c\dot{z} + kz = -m\ddot{y} = m\omega^2 Y\cos(\omega t)$, whose steady-state amplitude $Z$ satisfies *(Thomson & Dahleh, Sec. 3.6)*:

$$\frac{Z}{Y} = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}$$

Two practical checks follow from comparing $X/Y$ and $Z/Y$:

- **Rattle-space clearance:** At high frequency ($r \gg 1$), $X \to 0$ (good isolation), but $Z/Y \to 1$. The spring and shock absorber must accommodate relative travel at least equal to the base amplitude $Y$ (peak-to-peak stroke $\ge 2Y$), and even larger near resonance where $Z/Y$ peaks above $r = 1$.
- **Transmitted force in base excitation:** Because the absolute acceleration amplitude of the mass is $A = \omega^2 X$, Newton's second law gives the dynamic force transmitted across the mount immediately as:
  $$F_T = m\omega^2 X = k Z \sqrt{1 + (2\zeta r)^2}$$

> [!tip] Quick fact
> In base excitation, isolation ($T_r = X/Y < 1$) holds the mass nearly still in space while the floor moves underneath it; as a result, the relative suspension stroke $Z$ approaches $Y$ rather than zero at high speeds.

### 4.3 Seismic instruments and accelerometer phase linearity

Every seismic vibration pickup (vibrometer, velocity pickup, or accelerometer) measures the relative deflection $z = x - y$ of an internal proof mass $m$ on spring $k$ and damper $c$ *(Rao MV, Sec. 10.5)*:

| Instrument | Natural frequency choice | Operating band | Measured output | Optimal damping |
|---|---|---|---|---|
| **Vibrometer** | Low $f_n$ (heavy mass, soft spring) | $r \gg 1$ ($r \ge 3$) | $Z \approx Y$ (displacement) | Light ($\zeta \approx 0.1$ to $0.2$) |
| **Velocity pickup** | Low $f_n$ (magnet + coil) | $r \ge 2.5$ | Voltage $\propto \dot{z} \approx \dot{y}$ | Moderate ($\zeta \approx 0.5$ to $0.7$) |
| **Accelerometer** | High $f_n$ (tiny mass, stiff piezo crystal) | $r \ll 1$ ($r \le 0.3$) | $Z \approx \frac{\omega^2 Y}{\omega_n^2} = \frac{a_{\max}}{\omega_n^2}$ | **$\zeta \approx 0.65$ to $0.707$** (strain-gauge/MEMS); near zero for piezo ($r < 0.2$) |

Why is $\zeta \approx 0.707$ optimal for damped accelerometers? When measuring a complex waveform containing multiple harmonics ($\omega_1, \omega_2, \dots$), avoiding **waveform distortion** requires every harmonic to experience the same time delay $\Delta t = \phi/\omega$, so $\phi(\omega)$ must be **linear** in $r$. At $\zeta \approx 0.707$, $\phi(r) \approx \frac{\pi}{2}r$ holds almost linearly from $r = 0$ to $r = 1$, while the amplitude factor $M(r)$ stays within $\pm 2\%$ of unity up to $r \approx 0.4$.

![[fsdof-04-transmissibility-and-rattle-space.webp|480]]
*Left: absolute transmissibility $T_r = X/Y$ crossing unity at $r = \sqrt{2}$ compared against relative suspension travel $Z/Y$ (rattle space), which approaches $1$ at high $r$. Right: accelerometer scale factor $\omega_n^2 Z/(\omega^2 Y)$ showing the flat $\pm 2\%$ operating band at $\zeta = 0.65$ to $0.707$. Plotted from Rao MV, Sec. 3.6 and 10.5.*

> [!example] Worked Example 4. Base excitation of a mobile equipment skid on a corrugated road
> A $1200\ \text{kg}$ trailer-mounted generator skid rides on a suspension of total stiffness $k = 96{,}000\ \text{N/m}$ and damping ratio $\zeta = 0.25$. It travels at $v = 54.0\ \text{km/h}$ over a sinusoidal corrugated road of amplitude $Y = 20.0\ \text{mm}$ and wavelength $\lambda = 6.0\ \text{m}$. Determine (a) the road excitation frequency and frequency ratio $r$, (b) the absolute vertical amplitude $X$ of the generator skid, (c) the required minimum suspension stroke (peak-to-peak relative travel $2Z$), (d) the peak dynamic force $F_T$ transmitted to the skid frame, and (e) the road speed that produces resonance. *(Based on Rao MV, Sec. 3.6)*
>
> **Basis:** Linear SDOF base excitation; rigid tires so road profile $y(t) = Y\cos(\omega t)$ drives the base of the suspension directly.
>
> **Step 1. Convert travel speed and compute excitation frequency $f$, $\omega$, $\omega_n$, and $r$**
> $$v = \frac{54.0\ \text{km/h}}{3.6\ (\text{km/h})/(\text{m/s})} = 15.0\ \text{m/s}$$
> $$f = \frac{v}{\lambda} = \frac{15.0\ \text{m/s}}{6.0\ \text{m}} = 2.50\ \text{Hz}, \qquad \omega = 2\pi(2.50\ \text{Hz}) = 15.71\ \text{rad/s}$$
> $$\omega_n = \sqrt{\frac{k}{m}} = \sqrt{\frac{96{,}000\ \text{N/m}}{1200\ \text{kg}}} = 8.944\ \text{rad/s} \quad (f_n = 1.424\ \text{Hz})$$
> $$r = \frac{\omega}{\omega_n} = \frac{15.708\ \text{rad/s}}{8.944\ \text{rad/s}} = 1.756$$
>
> **Step 2. Compute transmissibility $T_r$ and absolute amplitude $X$**
> $$T_r = \sqrt{\frac{1 + [2(0.25)(1.7562)]^2}{(1 - 1.7562^2)^2 + [2(0.25)(1.7562)]^2}} = \sqrt{\frac{1 + 0.7711}{4.344 + 0.7711}} = 0.5884$$
> $$X = T_r\,Y = (0.5884)(20.0\ \text{mm}) = 11.77\ \text{mm}$$
>
> **Step 3. Compute relative travel $Z$ and peak-to-peak suspension stroke**
> $$\frac{Z}{Y} = \frac{1.7562^2}{\sqrt{(1 - 1.7562^2)^2 + [2(0.25)(1.7562)]^2}} = \frac{3.0842}{2.2617} = 1.364$$
> $$Z = (1.3637)(20.0\ \text{mm}) = 27.27\ \text{mm} \implies \text{stroke} = 2Z = 54.5\ \text{mm}$$
>
> **Step 4. Compute transmitted force $F_T$ and resonant travel speed**
> $$F_T = m\omega^2 X = (1200\ \text{kg})(15.708\ \text{rad/s})^2(0.011768\ \text{m}) = 3484\ \text{N} = 3.48\ \text{kN}$$
> $$v_{\text{res}} = f_n\,\lambda = (1.4235\ \text{Hz})(6.0\ \text{m}) = 8.541\ \text{m/s} = 30.7\ \text{km/h}$$
>
> > [!success] Answer
> > (a) $f = 2.50\ \text{Hz}$, $r = 1.756$; (b) $X = 11.8\ \text{mm}$; (c) minimum stroke $2Z = 54.5\ \text{mm}$; (d) $F_T = 3.48\ \text{kN}$; (e) resonance occurs at $30.7\ \text{km/h}$.

## 5. Practical vibration isolation design, inertia blocks, and mount selection

Sizing isolators for real plant machinery (chillers, pumps, diesel generators, air-handling units) requires going beyond the undamped formula $T_r = 1/(r^2 - 1)$ introduced in [[Vibrations]]. Real elastomer mounts carry nonzero damping ($\zeta \approx 0.05$ to $0.12$), upper-story concrete slabs flex under load, and top-heavy machines rock unless stabilized by a concrete inertia block. *(Rao MV, Sec. 9.10; Inman, Sec. 5.5)*

### 5.1 Closed-form sizing for undamped vs. damped isolators

For a target isolation efficiency $\eta_{\text{iso}} = (1 - T_r)\times 100\%$ (so target transmissibility is $T_r = 1 - \eta_{\text{iso}}$):

- **Undamped mount ($\zeta = 0$, $r > \sqrt{2}$):**
  $$r = \sqrt{1 + \frac{1}{T_r}}, \qquad \delta_{\text{st}} = \frac{g}{\omega_n^2} = \frac{g}{\omega^2}\,r^2 = \frac{g}{\omega^2}\left(1 + \frac{1}{T_r}\right)$$
- **Viscously damped mount ($\zeta > 0$):** Squaring $T_r = \sqrt{\frac{1 + (2\zeta r)^2}{(1 - r^2)^2 + (2\zeta r)^2}}$ and setting $u = r^2$ produces a quadratic equation in $u$:
  $$T_r^2\,u^2 + \bigl[T_r^2(4\zeta^2 - 2) - 4\zeta^2\bigr]\,u + (T_r^2 - 1) = 0$$
  Taking the positive root $u > 2$ gives the exact required frequency ratio $r = \sqrt{u}$. Because damping degrades high-frequency isolation ($r > \sqrt{2}$), a damped mount always requires a **larger** $r$ (softer spring and larger static deflection $\delta_{\text{st}}$) than an undamped mount to achieve the same target $\eta_{\text{iso}}$.

Once $r$ is known, the remaining mount parameters follow directly: $\omega_n = \omega/r$, $k_{\text{total}} = M_{\text{total}}\omega_n^2$, $k_{\text{mount}} = k_{\text{total}}/n_{\text{mounts}}$, and $\delta_{\text{st}} = M_{\text{total}}g/k_{\text{total}}$.

### 5.2 Flexible floors and concrete inertia blocks

Two field-installation realities routinely break textbook isolation calculations *(Rao MV, Sec. 9.10; Inman, Sec. 5.5)*:

1. **Flexible upper-story floors:** The SDOF transmissibility equation assumes a perfectly rigid floor ($\delta_{\text{floor}} = 0$). On a long-span concrete or steel mezzanine that deflects statically by $\delta_{\text{floor}}$ under the machine weight, the floor itself behaves as a spring in series with the mounts and turns the system into a 2-DOF assembly. To keep the floor from short-circuiting the isolation, ASHRAE and industrial isolation practice require the mount static deflection to be **at least $3$ to $5$ times the floor static deflection** ($\delta_{\text{mount}} \ge 3\text{ to }5\,\delta_{\text{floor}}$), and up to $10\times$ for sensitive spaces.
2. **Concrete inertia blocks (seismic bases):** Bolting a high-unbalance pump or reciprocating compressor onto a heavy steel-framed concrete block before setting it on springs accomplishes three mechanical jobs:
   - **Cuts vibration amplitude:** Because supercritical unbalance amplitude scales as $X \approx m_0 e / M_{\text{total}}$, tripling the mounted mass cuts machine motion to one-third (protecting connected piping and flexible couplings).
   - **Lowers the center of gravity:** A low, wide inertia block resists overturning and rocking modes caused by horizontal reciprocating forces.
   - **Provides uniform load distribution:** Typical block-to-machine mass ratios are $1.5$ to $2\times$ for centrifugal pumps and fans, and $3$ to $5\times$ for reciprocating compressors and diesel engines.

> [!info] Inertia block
> An **inertia block** is a reinforced concrete mass cast into a structural steel channel frame and placed between a vibrating machine and its spring isolators.
>
> Adding the block increases total mounted mass $M_{\text{total}}$ without changing the internal unbalance $m_0 e$, which lowers vibration amplitude $X$, lowers the combined center of gravity to stabilize rocking, and requires proportionally stiffer springs to hold the same static deflection $\delta_{\text{st}}$.
>
> *(Rao MV, Sec. 9.10)*

### 5.3 Isolator hardware and helical coil spring checks

| Isolator type | Static deflection $\delta_{\text{st}}$ | Typical damping $\zeta$ | Key engineering checks |
|---|---|---|---|
| **Elastomer / neoprene pads** | $1$ to $4\ \text{mm}$ | $0.05$ to $0.10$ | High disturbing speed ($> 1800\ \text{rpm}$); watch oil degradation and creep |
| **Rubber-in-shear mounts** | $3$ to $12\ \text{mm}$ | $0.05$ to $0.12$ | Medium speed ($900$ to $1800\ \text{rpm}$); fails safe if bonded with snubber |
| **Helical steel coil springs** | $15$ to $100\ \text{mm}$ | $< 0.01$ | Low speed ($300$ to $1200\ \text{rpm}$); always pair with elastomeric acoustical pad underneath to block high-frequency coil ring |
| **Air springs (pneumatic)** | Equivalent $50$ to $200\ \text{mm}$ | $0.03$ to $0.08$ | Very low frequency ($1$ to $5\ \text{Hz}$); self-leveling under variable load |

When selecting **helical steel coil springs** (cross-linked to [[Springs]]), verify two failure modes beyond static stress:

- **Lateral stability (buckling):** Keep the ratio of loaded height to mean coil diameter compact (typically $k_{\text{lateral}}/k_{\text{vertical}} \ge 0.8$ to $1.0$, roughly free height $h_0 \le 1.5 D$ for unhoused mounts) so the machine does not topple sideways.
- **Internal coil surge frequency:** A coil spring is a continuous elastic bar with its own longitudinal natural frequency $f_{\text{surge}} = \frac{d}{2\pi D^2 N_a}\sqrt{\frac{G}{2\rho}}$ (where $d$ is wire diameter, $D$ is mean coil diameter, $N_a$ is active coils, $G$ is shear modulus, and $\rho$ is steel density). Keep $f_{\text{surge}} \ge 10\text{ to }15\times$ the highest operating harmonic so standing waves do not short-circuit the isolator.

![[fsdof-05-isolator-design-chart-and-inertia-block.webp|480]]
*Left: undamped isolator sizing chart linking disturbing speed $N$ (rpm) to required static deflection $\delta_{\text{st}}$ (mm) across constant isolation efficiencies ($50\%$ to $95\%$) and the $r = \sqrt{2}$ crossover. Right: machine mounted on a concrete inertia block and parallel helical spring isolators over a structural floor slab. Plotted from Rao MV, Sec. 9.10.*

> [!tip] Quick fact
> Adding a concrete inertia block does **not** reduce the required static deflection $\delta_{\text{st}}$ for a given isolation efficiency: $\delta_{\text{st}} = (g/\omega^2)r^2$ depends only on operating speed $\omega$ and frequency ratio $r$, so you must increase total spring stiffness $k_{\text{total}} = M_{\text{total}}\omega_n^2$ in proportion to the added block mass.

> [!example] Worked Example 5. Damped isolator sizing for a centrifugal chiller with inertia block and floor check
> A $600\ \text{kg}$ centrifugal chiller running at $N = 1450\ \text{rpm}$ is bolted onto a $900\ \text{kg}$ concrete inertia block ($1.5\times$ machine mass) and supported by $6$ identical elastomeric mounts having damping ratio $\zeta = 0.08$. Specify the mounts to achieve $88\%$ force isolation ($T_r = 0.12$): find (a) the required frequency ratio $r$ if damping were ignored vs. the exact $r$ accounting for $\zeta = 0.08$, (b) the natural frequency $f_n$, total stiffness $k_{\text{total}}$, and stiffness per mount $k_{\text{mount}}$, (c) the static deflection $\delta_{\text{st}}$, and (d) whether these mounts are adequate on an upper-story mechanical room floor whose static deflection is $\delta_{\text{floor}} = 2.0\ \text{mm}$. *(Based on Rao MV, Sec. 9.10)*
>
> **Basis:** Viscously damped SDOF vertical isolation; $M_{\text{total}} = 600 + 900 = 1500\ \text{kg}$; $g = 9.80665\ \text{m/s}^2$; flexible-floor rule $\delta_{\text{mount}} \ge 3\text{ to }5\,\delta_{\text{floor}}$.
>
> **Step 1. Convert operating speed and compute undamped vs. exact damped frequency ratio $r$**
> $$f = \frac{1450\ \text{rpm}}{60\ \text{s/min}} = 24.17\ \text{Hz}, \qquad \omega = 2\pi(24.167\ \text{Hz}) = 151.8\ \text{rad/s}$$
> $$r_{\text{undamped}} = \sqrt{1 + \frac{1}{0.12}} = \sqrt{9.333} = 3.055$$
> For $\zeta = 0.08$ and $T_r = 0.12$, form the quadratic in $u = r^2$:
> $$A_q = T_r^2 = 0.01440$$
> $$B_q = 0.01440[4(0.08)^2 - 2] - 4(0.08)^2 = -0.02843 - 0.02560 = -0.05403$$
> $$C_q = 0.01440 - 1 = -0.9856$$
> $$u = \frac{0.05403 + \sqrt{(-0.05403)^2 - 4(0.01440)(-0.9856)}}{2(0.01440)} = \frac{0.05403 + 0.24432}{0.02880} = 10.359$$
> $$r_{\text{damped}} = \sqrt{10.359} = 3.219$$
> (Damping forces $r$ up from $3.06$ to $3.22$ to hold $88\%$ isolation.)
>
> **Step 2. Compute natural frequency and mount stiffnesses**
> $$\omega_n = \frac{\omega}{r_{\text{damped}}} = \frac{151.84\ \text{rad/s}}{3.2186} = 47.18\ \text{rad/s}, \qquad f_n = \frac{47.18\ \text{rad/s}}{2\pi} = 7.51\ \text{Hz}$$
> $$k_{\text{total}} = M_{\text{total}}\omega_n^2 = (1500\ \text{kg})(47.177\ \text{rad/s})^2 = 3.339 \times 10^6\ \text{N/m} = 3339\ \text{kN/m}$$
> $$k_{\text{mount}} = \frac{k_{\text{total}}}{6} = \frac{3338.5\ \text{kN/m}}{6} = 556.4\ \text{kN/m}$$
>
> **Step 3. Compute static deflection and check against the $2.0\ \text{mm}$ flexible floor**
> $$\delta_{\text{st}} = \frac{M_{\text{total}}g}{k_{\text{total}}} = \frac{(1500\ \text{kg})(9.80665\ \text{m/s}^2)}{3.3385 \times 10^6\ \text{N/m}} = 0.004406\ \text{m} = 4.41\ \text{mm}$$
> $$\frac{\delta_{\text{st}}}{\delta_{\text{floor}}} = \frac{4.41\ \text{mm}}{2.0\ \text{mm}} = 2.20$$
> Because $2.20$ falls below the $3$ to $5\times$ flexible-floor rule, these elastomeric mounts are too stiff for the upper-story slab; switch to helical steel coil springs with $\delta_{\text{st}} \ge 10\ \text{mm}$ (or $25\ \text{mm}$ standard HVAC springs).
>
> > [!success] Answer
> > (a) $r_{\text{undamped}} = 3.06$ vs. $r_{\text{damped}} = 3.22$; (b) $f_n = 7.51\ \text{Hz}$, $k_{\text{total}} = 3339\ \text{kN/m}$ ($556.4\ \text{kN/m}$ per mount); (c) $\delta_{\text{st}} = 4.41\ \text{mm}$; (d) inadequate for a $2.0\ \text{mm}$ flexible floor ($\delta_{\text{st}}/\delta_{\text{floor}} = 2.20 < 3$), so use softer coil springs ($\ge 10\ \text{mm}$ deflection).

## 6. Shaft critical speed and damped Jeffcott rotor whirling

A rotating steel transmission shaft carrying a pulley, gear, or turbine disk transmits torque while deflecting as a flexible transverse beam in space (see [[Shaft Design]] for shaft duties and combined stress sizing). Whenever spin speed $\omega$ matches the shaft's transverse bending natural frequency $\omega_n$, centrifugal force balances elastic bending stiffness and the shaft bows outward in violent **synchronous whirling**. [[Vibrations]] introduced the basic undamped simply supported shaft formula $N_c = \frac{30}{\pi}\sqrt{g/\delta_{\text{st}}}$. This section develops damped whirling physics, all four standard support boundary conditions, bearing flexibility, and axial thrust effects. *(Rao MV, Sec. 9.6; Thomson & Dahleh, Sec. 3.4; Hibbeler, Sec. 22.3)*

### 6.1 Damped Jeffcott rotor whirling and internal vs. external damping

In the **Jeffcott rotor** model (a single disk of mass $m$ with mass-center eccentricity $e$ mounted on a massless flexible shaft of lateral bending stiffness $k$ and external viscous damping $c$ from air/fluid drag or bearing squeeze-film dampers), balancing radial and tangential forces in the rotating frame yields the steady-state whirl radius $r_s$ and phase lag $\phi$ between the geometric deflection vector and the heavy spot $G$ *(Rao MV, Sec. 9.6)*:

$$\frac{r_s}{e} = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \tan\phi = \frac{2\zeta r}{1 - r^2}$$

where $r = \omega/\omega_c = N/N_c$ and $\omega_c = \sqrt{k/m}$.

- **Subcritical whirl ($N < N_c$):** $\phi$ stays between $0^\circ$ and $90^\circ$; the heavy spot $G$ rides **outside** the geometric shaft center $S$.
- **At critical speed ($N = N_c$):** $\phi = 90^\circ$; the heavy spot leads the bow by a quarter turn and $r_s = \frac{e}{2\zeta}$.
- **Supercritical whirl ($N > N_c$):** $\phi$ flips past $90^\circ$ toward $180^\circ$ and $r_s \to e$, which pulls $G$ inward toward the bearing axis $O$ (**self-centering**).

**External vs. internal damping:** External stationary damping (bearing squeeze-film dampers, aerodynamic drag) always stabilizes whirling at all speeds. By contrast, **internal rotating damping** (shaft material hysteresis or friction inside shrunk-on hubs and splined couplings) stabilizes subcritical whirl but can pump energy into forward whirl above $N_c$ and trigger violent subsynchronous instability if external damping is too small.

### 6.2 Support boundary conditions and hollow vs. solid shafts

The lowest critical speed $\omega_c = \sqrt{k/m} = \sqrt{g/\delta_{\text{st}}}$ depends directly on shaft bending stiffness $k$, which is governed by bearing end-restraint and cross-section moment of inertia $I = \frac{\pi d^4}{64}$ (for a hollow shaft of outer diameter $d_o$ and inner diameter $d_i$, $I = \frac{\pi(d_o^4 - d_i^4)}{64}$):

| Shaft support configuration | Static deflection $\delta_{\text{st}}$ under load $W$ | Lateral stiffness $k$ | Relative $N_c$ (vs. SS centered) |
|---|---|---|---|
| **Simply supported, centered** (self-aligning bearings) | $\dfrac{W L^3}{48 E I}$ | $\dfrac{48 E I}{L^3}$ | $1.00\times$ |
| **Simply supported, off-center** ($a + b = L$) | $\dfrac{W a^2 b^2}{3 E I L}$ | $\dfrac{3 E I L}{a^2 b^2}$ | $> 1.00\times$ (e.g., $1.33\times$ at $a = L/4$) |
| **Fixed-fixed (clamped), centered** (long rigid sleeves/duplex bearings) | $\dfrac{W L^3}{192 E I}$ | $\dfrac{192 E I}{L^3}$ | **$2.00\times$** |
| **Cantilever (overhung)**, single clamped support | $\dfrac{W L^3}{3 E I}$ | $\dfrac{3 E I}{L^3}$ | **$0.25\times$** |
| **Two-bearing shaft with overhung disk** (bearing span $L$, overhang $a$) | $\dfrac{W a^2 (L + a)}{3 E I}$ | $\dfrac{3 E I}{a^2 (L + a)}$ | Depends on $a/L$ |

Because $N_c \propto \sqrt{I/m}$ and $I \propto d^4$ while shaft self-mass scales as $d^2$, replacing a solid shaft with a **hollow tube** of the same mass puts material farther from the neutral axis, which raises $I/m$ and pushes critical speed sharply upward. That is why automotive propeller shafts and cooling-tower fan shafts ([[Shaft Design]]) are built as thin-walled hollow tubes.

### 6.3 Bearing compliance, axial thrust, and industrial separation margins

Real rotor systems rarely achieve the idealized rigid-bearing critical speed because two effects pull $N_c$ downward *(Rao MV, Sec. 9.6; Thomson & Dahleh, Sec. 8.3)*:

1. **Flexible bearing supports (series compliance):** Rolling-element bearings, oil-film journal bearings, and bearing pedestals have finite radial stiffness $k_b$. For a symmetric shaft supported by two identical bearings, the bearings deflect by $\delta_{\text{brg}} = (W/2)/k_b = W/(2k_b)$ in series with shaft bending deflection $\delta_{\text{shaft}} = W/k_{\text{shaft}}$. The effective stiffness drops to:
   $$\frac{1}{k_{\text{eff}}} = \frac{1}{k_{\text{shaft}}} + \frac{1}{2 k_b} \implies \omega_{c,\text{eff}} = \sqrt{\frac{k_{\text{eff}}}{m}}$$
   Soft bearings can easily lower $N_c$ by $10\%$ to $30\%$.
2. **Axial compressive or tensile thrust:** Marine propeller shafts and vertical pump shafts carry steady axial thrust $P$. An axial **compressive** load softens transverse bending stiffness (approaching zero at the Euler buckling load $P_{\text{cr}} = \frac{\pi^2 E I}{L^2}$ for a simply supported span), while axial **tension** stiffens it:
   $$N_{c,\text{axial}} = N_c \sqrt{1 \mp \frac{P}{P_{\text{cr}}}} \qquad (- \text{ for compression},\ + \text{ for tension})$$
3. **Industrial speed-separation margins:** Following API 610/617 rotordynamics practice, operating speed $N_{\text{op}}$ must stay clear of the forbidden zone around $N_c$:
   - **Stiff shaft design:** $N_{\text{op}} \le 0.75\,N_c$ (at least $25\%$ below first critical speed; common for pumps and industrial fans).
   - **Flexible shaft design:** $N_{\text{op}} \ge 1.25\text{ to }1.40\,N_c$ (at least $25\%$ to $40\%$ above first critical speed; standard for high-speed steam turbines and multistage compressors, provided startup accelerates rapidly through $N_c$).

![[fsdof-06-shaft-whirling-and-boundary-conditions.webp|480]]
*Left: damped Jeffcott rotor whirl radius ratio $r_s/e$ across speed ratio $N/N_c$, with the forbidden $0.75$ to $1.25\,N_c$ separation band shaded between stiff-shaft and flexible-shaft operating zones. Right: relative critical speed multipliers for four standard shaft support boundary conditions. Plotted from Rao MV, Sec. 9.6.*

> [!tip] Quick fact
> Changing a centered shaft's supports from self-aligning (simply supported) to rigid clamped (fixed-fixed) quadruples the bending stiffness ($192/48 = 4$) and **doubles** the critical speed ($N_c \to 2N_c$).

> [!example] Worked Example 6. Critical speed of a rotor shaft with boundary-condition, bearing-compliance, and axial-thrust checks
> A solid steel shaft ($d = 50\ \text{mm}$, $L = 0.80\ \text{m}$, $E = 200\ \text{GPa}$) carries a centered $30\ \text{kg}$ impeller. Neglecting shaft self-weight, determine the lowest critical speed $N_c$ (rpm) for: (a) rigid self-aligning (simply supported) bearings, (b) rigid clamped (fixed-fixed) bearings, (c) simply supported bearings where each bearing pedestal has radial stiffness $k_b = 15\ \text{MN/m}$, and (d) the rigid simply supported shaft subjected to a steady axial compressive thrust of $P = 40\ \text{kN}$. *(Based on Rao MV, Sec. 9.6)*
>
> **Basis:** Uniform circular shaft, $I = \pi d^4/64$, centered disk $m = 30\ \text{kg}$, $g = 9.80665\ \text{m/s}^2$.
>
> **Step 1. Compute rectangular area moment of inertia $I$ and rigid simply supported $N_c$**
> $$I = \frac{\pi d^4}{64} = \frac{\pi(0.050\ \text{m})^4}{64} = 3.0680 \times 10^{-7}\ \text{m}^4$$
> $$k_{\text{ss}} = \frac{48 E I}{L^3} = \frac{48(200 \times 10^9\ \text{N/m}^2)(3.0680 \times 10^{-7}\ \text{m}^4)}{(0.80\ \text{m})^3} = 5.7524 \times 10^6\ \text{N/m} = 5.752\ \text{MN/m}$$
> $$\omega_{c,\text{ss}} = \sqrt{\frac{k_{\text{ss}}}{m}} = \sqrt{\frac{5.7524 \times 10^6\ \text{N/m}}{30\ \text{kg}}} = 437.9\ \text{rad/s}$$
> $$N_{c,\text{ss}} = \frac{30\,\omega_{c,\text{ss}}}{\pi} = \frac{30(437.89\ \text{rad/s})}{\pi} = 4182\ \text{rpm}$$
>
> **Step 2. Compute fixed-fixed critical speed**
> $$k_{\text{ff}} = \frac{192 E I}{L^3} = 4\,k_{\text{ss}} = 23.01\ \text{MN/m} \implies N_{c,\text{ff}} = 2\,N_{c,\text{ss}} = 8363\ \text{rpm}$$
>
> **Step 3. Include bearing pedestal compliance ($k_b = 15\ \text{MN/m}$ per bearing)**
> Two bearings in parallel at the supports give equivalent midspan support stiffness $2k_b = 30.0\ \text{MN/m}$ in series with $k_{\text{ss}}$:
> $$k_{\text{eff}} = \left(\frac{1}{5.7524\ \text{MN/m}} + \frac{1}{30.0\ \text{MN/m}}\right)^{-1} = 4.827\ \text{MN/m}$$
> $$N_{c,\text{brg}} = \frac{30}{\pi}\sqrt{\frac{4.8269 \times 10^6\ \text{N/m}}{30\ \text{kg}}} = 3830\ \text{rpm}$$
> (Bearing flexibility lowers $N_c$ by $8.4\%$.)
>
> **Step 4. Include $40\ \text{kN}$ axial compressive thrust on the rigid simply supported shaft**
> $$P_{\text{cr}} = \frac{\pi^2 E I}{L^2} = \frac{\pi^2(200 \times 10^9\ \text{N/m}^2)(3.0680 \times 10^{-7}\ \text{m}^4)}{(0.80\ \text{m})^2} = 946.2\ \text{kN}$$
> $$N_{c,\text{axial}} = N_{c,\text{ss}}\sqrt{1 - \frac{P}{P_{\text{cr}}}} = (4181.5\ \text{rpm})\sqrt{1 - \frac{40.0\ \text{kN}}{946.2\ \text{kN}}} = 4092\ \text{rpm}$$
>
> > [!success] Answer
> > (a) $N_{c,\text{ss}} = 4182\ \text{rpm}$; (b) $N_{c,\text{ff}} = 8363\ \text{rpm}$; (c) with flexible bearings, $N_{c,\text{brg}} = 3830\ \text{rpm}$ ($-8.4\%$); (d) under $40\ \text{kN}$ axial compression, $N_{c,\text{axial}} = 4092\ \text{rpm}$ ($-2.1\%$).

## 7. Multi-rotor shafts: Rayleigh's upper bound and Dunkerley's lower bound

Industrial gearboxes, multistage centrifugal pumps, and turbine shafts carry two, three, or more heavy disks along the same span, plus the distributed weight of the shaft itself. Computing the exact lowest critical speed of an $n$-disk shaft requires solving an $n \times n$ eigenvalue problem (covered in [[SDOF, MDOF, continuous & diagnostics]]). For rapid board-exam and preliminary design calculations, engineers bracket the exact first critical speed tightly using two classical SDOF-style approximations: **Rayleigh's energy method** (upper bound) and **Dunkerley's formula** (lower bound). *(Rao MV, Sec. 9.6; Thomson & Dahleh, Sec. 8.2 to 8.4)*

### 7.1 Influence coefficients and static deflection superposition

For any linear elastic shaft, the **flexibility influence coefficient** $\alpha_{ij}$ ($\text{m/N}$) is the transverse static deflection at station $i$ caused by a unit load ($1\ \text{N}$) applied at station $j$. By **Maxwell's reciprocity theorem**, $\alpha_{ij} = \alpha_{ji}$. For a uniform simply supported shaft of span $L$ and flexural rigidity $EI$, with $x_i \le x_j$ and $b_j = L - x_j$ *(Thomson & Dahleh, Sec. 8.2)*:

$$\alpha_{ij} = \frac{b_j\,x_i\,(L^2 - b_j^2 - x_i^2)}{6 E I L} \qquad (x_i \le x_j)$$

Setting $x_i = x_j = a$ reproduces the single-point static deflection formula $\alpha_{ii} = \frac{a^2 b^2}{3 E I L}$. The total combined static deflection $y_i$ at each disk $i$ under all disk weights $W_1, W_2, \dots, W_n$ acting simultaneously is:

$$y_i = \sum_{j=1}^{n} \alpha_{ij}\,W_j$$

### 7.2 Rayleigh's upper bound and Dunkerley's lower bound

1. **Rayleigh's energy method (upper bound):** Assuming the fundamental dynamic whirl shape matches the combined static gravity deflection curve $y_i$, equating maximum potential energy $\frac{1}{2}\sum W_i y_i$ to maximum kinetic energy $\frac{1}{2}\omega_1^2 \sum \frac{W_i}{g} y_i^2$ yields *(Rao MV, Sec. 9.6; Thomson & Dahleh, Sec. 8.3)*:
   $$\omega_{1,\text{Rayleigh}} = \sqrt{\frac{g \sum_{i=1}^{n} W_i y_i}{\sum_{i=1}^{n} W_i y_i^2}}, \qquad N_{1,\text{Rayleigh}} = \frac{30}{\pi}\,\omega_{1,\text{Rayleigh}}$$
   Because any assumed deflection shape other than the exact fundamental mode effectively adds artificial constraints to the shaft, **Rayleigh's method always overestimates (or equals) the exact fundamental critical speed** (typically within $0.1\%$ to $2\%$ for simply supported shafts).
2. **Dunkerley's formula (lower bound):** Compute the individual critical speed $\omega_{ii} = \sqrt{g / (\alpha_{ii} W_i)}$ of each disk acting alone on a massless shaft, plus the fundamental transverse frequency $\omega_{00}$ of the bare uniform shaft carrying its own distributed mass $\rho A$ (for a simply supported uniform shaft, $\omega_{00} = \pi^2 \sqrt{\frac{E I}{\rho A L^4}}$). Dunkerley's sum of reciprocal squares gives *(Rao MV, Sec. 9.6)*:
   $$\frac{1}{\omega_{1,\text{Dunkerley}}^2} = \frac{1}{\omega_{00}^2} + \sum_{i=1}^{n} \frac{1}{\omega_{ii}^2}, \qquad \frac{1}{N_{1,\text{Dunkerley}}^2} = \frac{1}{N_{00}^2} + \sum_{i=1}^{n} \frac{1}{N_{ii}^2}$$
   Because Dunkerley drops all higher-mode terms $\sum_{k=2}^{n} \frac{1}{\omega_k^2}$ from the trace of the flexibility-inertia matrix, **Dunkerley's method always underestimates the exact fundamental critical speed**, which makes it conservative for stiff-shaft design.

### 7.3 The bracketing theorem

Combining both methods gives an immediate, verified engineering window around the true first critical speed *(Thomson & Dahleh, Sec. 8.4)*:

$$\omega_{1,\text{Dunkerley}} \le \omega_{1,\text{exact}} \le \omega_{1,\text{Rayleigh}}$$

When shaft mass is small compared to disk mass ($m_{\text{shaft}} < 0.15\sum m_i$), $\omega_{00}$ is very large so $1/\omega_{00}^2$ changes $N_1$ by less than $2\%$. When $m_{\text{shaft}}$ is $20\%$ or more of the disk mass, include $\omega_{00}$ in Dunkerley's sum (or lump $0.5\,m_{\text{shaft}}$ at midspan for a quick Rayleigh estimate).

> [!info] Bracketing theorem (Dunkerley vs. Rayleigh)
> For any linear multi-rotor shaft, **Dunkerley's formula** provides a guaranteed **lower bound** on the fundamental critical speed ($\omega_{\text{Dunkerley}} \le \omega_{1,\text{exact}}$) while **Rayleigh's static-deflection method** provides a guaranteed **upper bound** ($\omega_{1,\text{exact}} \le \omega_{\text{Rayleigh}}$).
>
> Use Dunkerley when checking a stiff shaft against overspeed (conservative low estimate) and Rayleigh when checking clearance above a flexible shaft's first critical speed.
>
> *(Rao MV, Sec. 9.6; Thomson & Dahleh, Sec. 8.4)*

![[fsdof-07-multi-rotor-rayleigh-dunkerley.webp|480]]
*Left: static deflection superposition of two disks ($15\ \text{kg}$ at $0.30\ \text{m}$ and $25\ \text{kg}$ at $0.70\ \text{m}$) on a $1.0\ \text{m}$ simply supported steel shaft via influence coefficients. Right: bracketing comparison showing Dunkerley ($1974.3\ \text{rpm}$) $\le$ exact 2-DOF ($2053.9\ \text{rpm}$) $\le$ Rayleigh ($2054.0\ \text{rpm}$), plus the drop to $1823.5\ \text{rpm}$ when shaft self-weight is included. Plotted from Worked Example 7 data.*

> [!tip] Quick fact
> In Dunkerley's formula, you can work directly in **rpm** ($\frac{1}{N_1^2} = \frac{1}{N_{00}^2} + \frac{1}{N_{11}^2} + \frac{1}{N_{22}^2} + \cdots$) without converting back and forth to $\text{rad/s}$, because the $30/\pi$ factor cancels identically on both sides.

> [!example] Worked Example 7. Two-disk steel shaft: influence coefficients, Rayleigh upper bound, and Dunkerley lower bound
> A uniform simply supported steel shaft ($d = 40\ \text{mm}$, $L = 1.00\ \text{m}$, $E = 200\ \text{GPa}$, $\rho = 7850\ \text{kg/m}^3$) carries two rotors: $m_1 = 15\ \text{kg}$ at $x_1 = 0.30\ \text{m}$ and $m_2 = 25\ \text{kg}$ at $x_2 = 0.70\ \text{m}$ from the left bearing. Determine: (a) the flexibility influence coefficients $\alpha_{11}$, $\alpha_{22}$, and $\alpha_{12}$, (b) Rayleigh's upper bound $N_{1,\text{Rayleigh}}$ (neglecting shaft mass), (c) Dunkerley's lower bound $N_{1,\text{Dunkerley}}$ (neglecting shaft mass), and (d) Dunkerley's bound when the distributed mass of the steel shaft is included. *(Based on Rao MV, Sec. 9.6; Thomson & Dahleh, Sec. 8.3 to 8.4)*
>
> **Basis:** Uniform simply supported circular shaft; $g = 9.80665\ \text{m/s}^2$; $W_1 = 147.10\ \text{N}$, $W_2 = 245.17\ \text{N}$.
>
> **Step 1. Compute $I$, $EI$, and influence coefficients $\alpha_{11}$, $\alpha_{22}$, $\alpha_{12}$**
> $$I = \frac{\pi(0.040\ \text{m})^4}{64} = 1.2566 \times 10^{-7}\ \text{m}^4, \qquad EI = (200 \times 10^9\ \text{N/m}^2)(1.2566 \times 10^{-7}\ \text{m}^4) = 25{,}133\ \text{N}\cdot\text{m}^2$$
> By symmetry ($x_1 = 0.30\ \text{m}$ and $L - x_2 = 0.30\ \text{m}$), $\alpha_{11} = \alpha_{22}$:
> $$\alpha_{11} = \alpha_{22} = \frac{a^2 b^2}{3 E I L} = \frac{(0.30\ \text{m})^2(0.70\ \text{m})^2}{3(25{,}133\ \text{N}\cdot\text{m}^2)(1.00\ \text{m})} = 5.849 \times 10^{-7}\ \text{m/N}$$
> For $\alpha_{12}$ ($x_1 = 0.30\ \text{m}$, $b_2 = 1.00 - 0.70 = 0.30\ \text{m}$):
> $$\alpha_{12} = \frac{b_2 x_1 (L^2 - b_2^2 - x_1^2)}{6 E I L} = \frac{(0.30)(0.30)(1.00^2 - 0.30^2 - 0.30^2)}{6(25{,}133)(1.00)} = 4.894 \times 10^{-7}\ \text{m/N}$$
>
> **Step 2. Compute combined static deflections and Rayleigh's upper bound**
> $$y_1 = \alpha_{11} W_1 + \alpha_{12} W_2 = (5.849 \times 10^{-7})(147.10) + (4.894 \times 10^{-7})(245.17) = 0.2060\ \text{mm}$$
> $$y_2 = \alpha_{12} W_1 + \alpha_{22} W_2 = (4.894 \times 10^{-7})(147.10) + (5.849 \times 10^{-7})(245.17) = 0.2154\ \text{mm}$$
> $$\omega_{1,\text{Rayleigh}} = \sqrt{\frac{(9.80665)[(147.10)(0.0002060) + (245.17)(0.0002154)]}{(147.10)(0.0002060)^2 + (245.17)(0.0002154)^2}} = \sqrt{\frac{0.8150}{1.7616 \times 10^{-5}}} = 215.1\ \text{rad/s}$$
> $$N_{1,\text{Rayleigh}} = \frac{30(215.09\ \text{rad/s})}{\pi} = 2054\ \text{rpm}$$
>
> **Step 3. Compute individual speeds and Dunkerley's lower bound (disks only)**
> $$\delta_{11} = \alpha_{11} W_1 = 0.0860\ \text{mm} \implies N_{11} = \frac{945.8}{\sqrt{0.0860}} = 3224\ \text{rpm}$$
> $$\delta_{22} = \alpha_{22} W_2 = 0.1434\ \text{mm} \implies N_{22} = \frac{945.8}{\sqrt{0.1434}} = 2497\ \text{rpm}$$
> $$N_{1,\text{Dunkerley}} = \left(\frac{1}{3223.9^2} + \frac{1}{2497.3^2}\right)^{-1/2} = 1974\ \text{rpm}$$
> (Exact 2-DOF eigenvalue check gives $2053.9\ \text{rpm}$, which satisfies $1974 \le 2053.9 \le 2054\ \text{rpm}$.)
>
> **Step 4. Add distributed shaft self-weight ($m_{\text{shaft}} = 9.87\ \text{kg}$)**
> $$A = \frac{\pi(0.040\ \text{m})^2}{4} = 1.2566 \times 10^{-3}\ \text{m}^2, \qquad \rho A = (7850\ \text{kg/m}^3)(1.2566 \times 10^{-3}\ \text{m}^2) = 9.865\ \text{kg/m}$$
> $$\omega_{00} = \pi^2 \sqrt{\frac{EI}{\rho A L^4}} = \pi^2 \sqrt{\frac{25{,}133\ \text{N}\cdot\text{m}^2}{(9.865\ \text{kg/m})(1.00\ \text{m})^4}} = 498.2\ \text{rad/s} \implies N_{00} = 4757\ \text{rpm}$$
> $$N_{1,\text{full}} = \left(\frac{1}{4757.2^2} + \frac{1}{3223.9^2} + \frac{1}{2497.3^2}\right)^{-1/2} = 1824\ \text{rpm}$$
>
> > [!success] Answer
> > (a) $\alpha_{11} = \alpha_{22} = 5.849 \times 10^{-7}\ \text{m/N}$, $\alpha_{12} = 4.894 \times 10^{-7}\ \text{m/N}$; (b) $N_{1,\text{Rayleigh}} = 2054\ \text{rpm}$; (c) $N_{1,\text{Dunkerley}} = 1974\ \text{rpm}$ (disks only); (d) $N_{1,\text{full}} = 1824\ \text{rpm}$ including shaft self-weight.

## 8. Self-checks

> [!question]- 1. A damped SDOF system ($\zeta = 0.20$) is driven by a constant-amplitude harmonic force $F_0\cos(\omega t)$. Rank the frequencies at which displacement $X$, velocity $V$, and acceleration $A$ reach their peak values from lowest to highest.
> > [!success]- Answer
> > Lowest to highest: **displacement** ($r_p = \sqrt{1 - 2(0.20)^2} = 0.959$), **velocity** ($r_v = 1.000$), and **acceleration** ($r_a = 1/0.959 = 1.043$). Velocity always peaks at exact $\omega = \omega_n$.

> [!question]- 2. Why can dry Coulomb friction fail to limit resonant amplitude even when the friction coefficient $\mu$ is large?
> > [!success]- Answer
> > Viscous energy loss per cycle grows as $X^2$, so it always overtakes linear input work $\pi F_0 X$. Coulomb friction loss grows only linearly as $4\mu N X$. Whenever $F_0 > \frac{4}{\pi}\mu N \approx 1.273\,\mu N$, energy input exceeds friction loss at every amplitude at $r = 1$ and the response grows without bound.

> [!question]- 3. Two identical industrial fans run at $1200\ \text{rpm}$ and $2400\ \text{rpm}$ and are both specified to ISO balance grade G6.3. Which fan has the tighter (smaller) permissible residual unbalance $U_{\text{per}}$?
> > [!success]- Answer
> > The **$2400\ \text{rpm}$** fan has half the permissible unbalance of the $1200\ \text{rpm}$ fan, because $U_{\text{per}} = m_{\text{rotor}} G / \omega$ is inversely proportional to rotational speed $\omega$.

> [!question]- 4. A precision laser table rests on soft air springs ($r = 5.0$) above a factory floor vibrating at amplitude $Y = 0.40\ \text{mm}$. Roughly how large are (a) the table's absolute amplitude $X$ and (b) the relative travel $Z$ across the air springs?
> > [!success]- Answer
> > (a) With light damping at $r = 5.0$, $T_r \approx 1/(5^2 - 1) = 0.042$, so absolute motion drops to $X \approx 0.017\ \text{mm}$. (b) Relative travel $Z/Y \approx r^2/(r^2 - 1) = 25/24 = 1.04$, so the springs still flex by $Z \approx 0.42\ \text{mm}$ ($> Y$).

> [!question]- 5. A facility engineer doubles the mass of a concrete inertia block under a centrifugal pump while keeping the same target $85\%$ isolation efficiency at $1750\ \text{rpm}$. How must the spring stiffness $k_{\text{total}}$ and static deflection $\delta_{\text{st}}$ change?
> > [!success]- Answer
> > Required static deflection $\delta_{\text{st}} = (g/\omega^2)r^2$ stays **unchanged** because $\omega$ and $r$ did not change. To hold $\delta_{\text{st}}$ constant under the heavier total mass, $k_{\text{total}} = M_{\text{total}}\omega_n^2$ must increase in direct proportion to $M_{\text{total}}$.

> [!question]- 6. A marine propulsion shaft carries a steady compressive axial thrust equal to $19\%$ of its Euler buckling load ($P/P_{\text{cr}} = 0.19$). By what percentage does its lowest critical speed drop?
> > [!success]- Answer
> > $N_{c,\text{axial}} / N_c = \sqrt{1 - 0.19} = \sqrt{0.81} = 0.90$, so the critical speed drops by exactly **$10\%$**.

> [!question]- 7. You calculate $N_{1,\text{Dunkerley}} = 1650\ \text{rpm}$ and $N_{1,\text{Rayleigh}} = 1720\ \text{rpm}$ for a two-rotor pump shaft. If the pump must operate as a stiff shaft ($N_{\text{op}} \le 0.75\,N_c$), which bound should you use to set the maximum safe operating speed?
> > [!success]- Answer
> > Use **Dunkerley's lower bound** ($1650\ \text{rpm}$): $0.75 \times 1650 = 1238\ \text{rpm}$. Because $N_{\text{Dunkerley}} \le N_{\text{exact}} \le N_{\text{Rayleigh}}$, sizing a stiff shaft below Dunkerley guarantees you stay safely below the true critical speed.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Forced SDOF amplitude, phase, and peak frequencies
- **Spot it:** Given $m$, $k$, $c$, $F_0$, and driving frequency $f$ (or $N$ in rpm); asks for $X$, $V$, $A$, $\phi$, or peak frequency $f_p$.
- **3-Minute Steps:**
  1. Compute $\omega_n = \sqrt{k/m}$, $\zeta = c/(2\sqrt{km})$, $\omega = 2\pi f$ (or $2\pi N/60$), and $r = \omega/\omega_n$.
  2. Evaluate $M(r) = [(1 - r^2)^2 + (2\zeta r)^2]^{-1/2}$, then $X = (F_0/k)M$, $V = \omega X$, $A = \omega^2 X$.
  3. For phase: $\phi = \tan^{-1}[2\zeta r / (1 - r^2)]$; add $180^\circ$ whenever $r > 1$.
  4. Peak frequencies: displacement $r_p = \sqrt{1 - 2\zeta^2}$, velocity $r_v = 1$, acceleration $r_a = 1/\sqrt{1 - 2\zeta^2}$.
- **Traps & conventions:** Calculator $\tan^{-1}$ returns a negative angle when $r > 1$; always add $180^\circ$ so $\phi \in (90^\circ, 180^\circ)$.
- **Sanity check:** At $r = 1$, $M = 1/(2\zeta)$ and $\phi = 90^\circ$.

### Pattern 2: Half-power bandwidth, Coulomb breakaway, and hysteretic damping
- **Spot it:** Given half-power frequencies $f_1, f_2$ around $f_n$, OR dry friction $\mu N$ with harmonic force $F_0$, OR structural loss factor $\eta$.
- **3-Minute Steps:**
  1. Bandwidth: $Q = f_n/(f_2 - f_1)$ and $\zeta = (f_2 - f_1)/(2f_n)$.
  2. Coulomb: check $F_{\text{crit}} = \frac{4}{\pi}\mu N \approx 1.273\,\mu N$. If $F_0 > F_{\text{crit}}$, $X = \frac{F_0/k}{|1 - r^2|}\sqrt{1 - (F_{\text{crit}}/F_0)^2}$ and $c_{\text{eq}} = \frac{4\mu N}{\pi\omega X}$.
  3. Structural: replace $2\zeta r$ with $\eta$, so $X = (F_0/k)/\sqrt{(1 - r^2)^2 + \eta^2}$.
- **Traps & conventions:** Do not confuse $\mu N$ with $\frac{4}{\pi}\mu N$ at the breakaway threshold; the factor $4/\pi \approx 1.273$ comes from Fourier energy equivalence.
- **Sanity check:** For structural damping at $r = 1$, $X_{\text{res}} = \delta_{\text{st}}/\eta$ (equivalent to $\zeta = \eta/2$).

### Pattern 3: Rotating unbalance, ISO balance grade, and two-plane balancing
- **Spot it:** Rotor unbalance $m_0 e$ at speed $N$ (rpm), ISO grade $G$, or two/more unbalance masses at axial stations $z_i$ needing correction at planes A and B.
- **3-Minute Steps:**
  1. Unbalance amplitude: $X = (m_0 e/M)\,r^2/\sqrt{(1 - r^2)^2 + (2\zeta r)^2}$; peak occurs at $r_p = 1/\sqrt{1 - 2\zeta^2} > 1$.
  2. ISO grade: $e_{\text{per}} = G/\omega$ ($\text{mm}$, with $G$ in $\text{mm/s}$ and $\omega$ in $\text{rad/s}$); $U_{\text{per}} = m_{\text{rotor}} e_{\text{per}}$.
  3. Two-plane balance: put $z_A = 0$, solve moment sum about A for $(m_B)_x, (m_B)_y$, then force sum for $(m_A)_x, (m_A)_y$.
- **Traps & conventions:** Never forget to resolve $\mathbf{r}_i$ into $x = r_i\cos\theta_i$ and $y = r_i\sin\theta_i$ before summing moments.
- **Sanity check:** For $r \gg 1$, rotating-unbalance amplitude $X$ must sit just above $m_0 e/M$.

### Pattern 4: Base excitation, rattle space, and seismic pickups
- **Spot it:** Foundation or road motion $y(t) = Y\cos(\omega t)$ (or speed $v$ over wavelength $\lambda$), asking for $X$, relative travel $Z$, transmitted force $F_T$, or sensor choice.
- **3-Minute Steps:**
  1. Road frequency: $f = v/\lambda$ (convert $v$ from $\text{km/h}$ to $\text{m/s}$ by dividing by $3.6$), $\omega = 2\pi f$, $r = \omega/\omega_n$.
  2. Absolute amplitude $X = T_r Y$; relative travel $Z = Y\,r^2/\sqrt{(1 - r^2)^2 + (2\zeta r)^2}$; peak-to-peak stroke $= 2Z$.
  3. Transmitted force: $F_T = m\omega^2 X$.
- **Traps & conventions:** Do not report $Z$ when peak-to-peak suspension travel ($2Z$) is requested.
- **Sanity check:** At $r > \sqrt{2}$, $X < Y$ (isolation), whereas $Z > Y$ until $r \to \infty$ ($Z \to Y$).

### Pattern 5: Undamped and damped isolator sizing
- **Spot it:** Machine mass $M$ (plus optional inertia block), speed $N$ (rpm), number of mounts $n$, target isolation $\eta_{\text{iso}}$, and optional mount $\zeta$ or floor deflection $\delta_{\text{floor}}$.
- **3-Minute Steps:**
  1. Convert $T_r = 1 - \eta_{\text{iso}}$ and $\omega = 2\pi N/60$.
  2. If $\zeta = 0$: $r = \sqrt{1 + 1/T_r}$. If $\zeta > 0$: solve $T_r^2 u^2 + [T_r^2(4\zeta^2 - 2) - 4\zeta^2]u + (T_r^2 - 1) = 0$ for $u > 2$, then $r = \sqrt{u}$.
  3. Compute $\omega_n = \omega/r$, $k_{\text{total}} = M_{\text{total}}\omega_n^2$, $k_{\text{mount}} = k_{\text{total}}/n$, and $\delta_{\text{st}} = M_{\text{total}}g/k_{\text{total}}$.
- **Traps & conventions:** Never substitute $\eta_{\text{iso}}$ directly for $T_r$. Damping always makes required $r$ larger, never smaller.
- **Sanity check:** Verify $\delta_{\text{st}} \ge 3\text{ to }5\,\delta_{\text{floor}}$ on flexible upper floors.

### Pattern 6: Single-rotor and multi-rotor shaft critical speed
- **Spot it:** Circular shaft ($d, L, E$) with one or more disks ($W_i$ at $x_i$), bearing type (SS, fixed-fixed, overhung), bearing stiffness $k_b$, or axial thrust $P$.
- **3-Minute Steps:**
  1. Compute $I = \pi d^4/64$ (bending, never $\pi d^4/32$).
  2. Single disk: find $k_{\text{shaft}}$ from support table; if flexible bearings, combine in series ($1/k_{\text{eff}} = 1/k_{\text{shaft}} + 1/(2k_b)$); compute $N_c = \frac{30}{\pi}\sqrt{k_{\text{eff}}/m}$. If axial thrust $P$, multiply by $\sqrt{1 \mp P/P_{\text{cr}}}$.
  3. Multi-disk: compute $\alpha_{ij}$ and individual $N_{ii}$ for Dunkerley ($1/N_1^2 = 1/N_{00}^2 + \sum 1/N_{ii}^2$), or combined $y_i = \sum \alpha_{ij} W_j$ for Rayleigh ($\omega_1 = \sqrt{g\sum W_i y_i / \sum W_i y_i^2}$).
- **Traps & conventions:** Using $J = \pi d^4/32$ inflates $N_c$ by $\sqrt{2}$. Adding bearings in parallel with shaft stiffness instead of in series inflates $N_c$ instead of lowering it.
- **Sanity check:** Confirm $N_{\text{Dunkerley}} \le N_{\text{Rayleigh}}$ and check separation margins ($N_{\text{op}} \le 0.75\,N_c$ or $\ge 1.25\,N_c$).

## Appendix A. Formula sheet

### Forced harmonic response, startup, and FRF

| Relation | Formula | Symbols and units |
|---|---|---|
| Magnification and phase | $M(r) = \dfrac{1}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}$, $\quad \tan\phi = \dfrac{2\zeta r}{1-r^2}$ | $r = \omega/\omega_n$; add $180^\circ$ to $\phi$ when $r > 1$ |
| Exact resonance peaks ($\zeta < 0.707$) | $r_p = \sqrt{1-2\zeta^2}$, $\quad r_v = 1$, $\quad r_a = \dfrac{1}{\sqrt{1-2\zeta^2}}$ | Displacement $<$ Velocity $<$ Acceleration |
| Undamped beating ($\omega \approx \omega_n$) | $\omega_b = |\omega_n - \omega|$, $\quad \tau_b = \dfrac{2\pi}{|\omega_n - \omega|}$ | Envelope modulation frequency |
| Undamped resonant growth | $x(t) = \dfrac{F_0}{2m\omega_n}\,t\sin(\omega_n t)$ | Amplitude grows by $\pi\delta_{\text{st}}$ per cycle |
| Damped resonant startup envelope | $X_{\text{env}}(t) \approx \dfrac{\delta_{\text{st}}}{2\zeta}\bigl(1 - e^{-\zeta\omega_n t}\bigr)$, $\quad N_{90} \approx \dfrac{0.366}{\zeta}$ | Cycles to reach $90\%$ of resonant steady state |
| Complex FRFs | $H(\omega) = \dfrac{1}{(k - m\omega^2) + jc\omega}$, $\quad Y = j\omega H$, $\quad A = -\omega^2 H$ | Receptance, mobility, accelerance |

### Energy balance and non-viscous forced damping

| Relation | Formula | Symbols and units |
|---|---|---|
| Work per cycle | $\Delta W_{\text{in}} = \pi F_0 X\sin\phi = \Delta W_d = \pi c\omega X^2$ | Steady-state energy equilibrium ($\text{J/cycle}$) |
| Half-power bandwidth | $Q = \dfrac{1}{2\zeta} \approx \dfrac{f_n}{f_2 - f_1} \implies \zeta \approx \dfrac{f_2 - f_1}{2f_n}$ | Valid for light damping ($\zeta \le 0.1$) |
| Equivalent viscous damping | $c_{\text{eq}} = \dfrac{\Delta W}{\pi\omega X^2}$ | Coulomb: $\dfrac{4\mu N}{\pi\omega X}$; Structural: $\dfrac{\eta k}{\omega}$ |
| Forced Coulomb response | $X = \dfrac{F_0/k}{|1 - r^2|}\sqrt{1 - \left(\dfrac{4\mu N}{\pi F_0}\right)^2}$, $\quad F_{\text{crit}} = \dfrac{4}{\pi}\mu N$ | Unbounded at $r = 1$ whenever $F_0 > F_{\text{crit}}$ |
| Structural (hysteretic) response | $X = \dfrac{F_0/k}{\sqrt{(1-r^2)^2 + \eta^2}}$, $\quad \tan\phi = \dfrac{\eta}{1-r^2}$ | Loss factor $\eta = h/k$; $\zeta_{\text{eq}} = \eta/2$ at $r = 1$ |

### Rotating unbalance, balancing, transmissibility, and isolation

| Relation | Formula | Symbols and units |
|---|---|---|
| Rotating unbalance response | $\dfrac{MX}{m_0 e} = \dfrac{r^2}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}$, $\quad r_p = \dfrac{1}{\sqrt{1-2\zeta^2}}$ | Peaks **above** $r = 1$; $X \to m_0 e/M$ as $r \to \infty$ |
| ISO 21940-11 balance grade | $G = e_{\text{per}}\omega$, $\quad U_{\text{per}} = \dfrac{m_{\text{rotor}} G}{\omega}$ | $G$ ($\text{mm/s}$), $\omega$ ($\text{rad/s}$), $e_{\text{per}}$ ($\text{mm}$) |
| Two-plane dynamic balance | $\sum m_i \mathbf{r}_i = \mathbf{0}$, $\quad \sum m_i \mathbf{r}_i z_i = \mathbf{0}$ | Resolve into $x$ and $y$ components |
| Transmissibility and isolation | $T_r = \dfrac{F_T}{F_0} = \dfrac{X}{Y} = \sqrt{\dfrac{1 + (2\zeta r)^2}{(1-r^2)^2 + (2\zeta r)^2}}$, $\quad \eta_{\text{iso}} = (1 - T_r)\times 100\%$ | Isolation requires $r > \sqrt{2}$ |
| Relative base-excitation travel | $\dfrac{Z}{Y} = \dfrac{r^2}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}$, $\quad F_T = m\omega^2 X$ | Peak-to-peak rattle-space stroke $= 2Z$ |
| Undamped isolator static deflection | $r = \sqrt{1 + \dfrac{1}{T_r}}$, $\quad \delta_{\text{st}} = \dfrac{g}{\omega^2}\left(1 + \dfrac{1}{T_r}\right)$ | Check $\delta_{\text{mount}} \ge (3\text{ to }5)\delta_{\text{floor}}$ |
| Helical coil surge frequency | $f_{\text{surge}} = \dfrac{d}{2\pi D^2 N_a}\sqrt{\dfrac{G}{2\rho}}$ | Keep $f_{\text{surge}} \ge 10\text{ to }15\times f_{\text{op}}$ |

### Shaft critical speed and multi-rotor bounds

| Relation | Formula | Symbols and units |
|---|---|---|
| Jeffcott damped whirl radius | $\dfrac{r_s}{e} = \dfrac{r^2}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}$ | $r = N/N_c$; $r_s \to e$ (self-centering) for $N \gg N_c$ |
| Single-disk shaft stiffness | $k_{\text{SS}} = \dfrac{48EI}{L^3}$, $\quad k_{\text{SS,off}} = \dfrac{3EIL}{a^2 b^2}$, $\quad k_{\text{FF}} = \dfrac{192EI}{L^3}$, $\quad k_{\text{cant}} = \dfrac{3EI}{L^3}$ | $I = \dfrac{\pi d^4}{64}$ (solid), $\dfrac{\pi(d_o^4 - d_i^4)}{64}$ (hollow) |
| Bearing series compliance | $\dfrac{1}{k_{\text{eff}}} = \dfrac{1}{k_{\text{shaft}}} + \dfrac{1}{2 k_b}$ | Symmetric centered shaft on two bearings of stiffness $k_b$ |
| Axial thrust effect | $N_{c,\text{axial}} = N_c \sqrt{1 \mp \dfrac{P}{P_{\text{cr}}}}$, $\quad P_{\text{cr}} = \dfrac{\pi^2 EI}{L^2}$ | Minus for compression, plus for tension |
| Simply supported influence coeff. | $\alpha_{ij} = \dfrac{b_j x_i (L^2 - b_j^2 - x_i^2)}{6 E I L}$ ($x_i \le x_j$, $b_j = L - x_j$) | $\alpha_{ij} = \alpha_{ji}$ (Maxwell reciprocity) |
| Rayleigh upper bound | $\omega_{1,\text{Rayleigh}} = \sqrt{\dfrac{g \sum W_i y_i}{\sum W_i y_i^2}}$ | $y_i = \sum \alpha_{ij} W_j$; $\omega_{1,\text{exact}} \le \omega_{1,\text{Rayleigh}}$ |
| Dunkerley lower bound | $\dfrac{1}{\omega_1^2} = \dfrac{1}{\omega_{00}^2} + \sum \dfrac{1}{\omega_{ii}^2}$, $\quad \omega_{00} = \pi^2\sqrt{\dfrac{EI}{\rho A L^4}}$ | $\omega_{1,\text{Dunkerley}} \le \omega_{1,\text{exact}}$; valid directly in rpm |

## Appendix B. Board traps

1. **Forgetting the quadrant-II shift in $\phi = \tan^{-1}[2\zeta r/(1 - r^2)]$.** When $r > 1$, $1 - r^2$ is negative and calculators return a negative angle; add $180^\circ$ so the phase lag lies between $90^\circ$ and $180^\circ$.
2. **Assuming rotating unbalance peaks below $r = 1$.** Constant-force displacement peaks below $r = 1$ ($r_p = \sqrt{1-2\zeta^2}$), whereas rotating unbalance peaks **above** $r = 1$ ($r_p = 1/\sqrt{1-2\zeta^2}$).
3. **Treating Coulomb friction as always capping resonance.** Dry friction only limits resonant amplitude when $F_0 < \frac{4}{\pi}\mu N$; above that threshold, resonant amplitude grows without bound.
4. **Assuming static balance guarantees dynamic balance on long rotors.** Two equal opposite unbalances separated axially satisfy $\sum m_i \mathbf{r}_i = \mathbf{0}$ but still create a severe rotating rocking couple unless $\sum m_i \mathbf{r}_i z_i = \mathbf{0}$ is also enforced.
5. **Forgetting to convert road speed from $\text{km/h}$ to $\text{m/s}$ in base excitation.** Always divide $\text{km/h}$ by $3.6$ before computing $f = v/\lambda$.
6. **Assuming isolation ($X \ll Y$) means small spring deflection ($Z \ll Y$).** At high $r$, the mass stays still while the base moves, so relative suspension travel $Z$ approaches $Y$ (peak-to-peak stroke $\ge 2Y$).
7. **Using the undamped formula $r = \sqrt{1 + 1/T_r}$ when mount damping $\zeta$ is specified.** Nonzero damping degrades isolation above $r = \sqrt{2}$ and forces a larger required $r$ from the exact quadratic.
8. **Believing an inertia block reduces required mount static deflection.** An inertia block lowers machine vibration amplitude $X$ and CG height, but $\delta_{\text{st}} = (g/\omega^2)r^2$ stays unchanged for a given isolation target.
9. **Ignoring upper-story floor deflection during mount selection.** If $\delta_{\text{mount}} < 3\,\delta_{\text{floor}}$, floor compliance degrades isolation sharply.
10. **Combining bearing stiffness in parallel with shaft stiffness.** Shaft bending deflection and bearing radial deflection add under load, so $k_{\text{shaft}}$ and $2k_b$ act in **series** and lower $N_c$.
11. **Swapping the sign of axial thrust in $N_{c,\text{axial}}$.** Axial **compression** lowers critical speed ($\sqrt{1 - P/P_{\text{cr}}}$); axial **tension** raises it ($\sqrt{1 + P/P_{\text{cr}}}$).
12. **Swapping Rayleigh and Dunkerley bound directions.** Dunkerley is always the **lower** bound (safe for stiff-shaft sizing); Rayleigh is always the **upper** bound.

## Appendix C. Source index

### Rao, *Vibration of Continuous Systems* (2nd ed., Wiley, 2019)

| Section / Book pages | Topic | Where used in this pack |
|---|---|---|
| Sec. 2.1.2 (pp. 36 to 41) | Harmonically forced SDOF vibration, phasor balance, beating, resonance growth, magnification and phase | Section 1, Worked Example 1 |

### Supplementary standard textbook and standard spine

| Source | Sections referenced | Where used in this pack |
|---|---|---|
| Rao, *Mechanical Vibrations* (6th ed., 2017) | Sec. 3.3 to 3.10, 9.2, 9.4, 9.6, 9.10, 10.5 | Sections 1 to 7; Worked Examples 2 to 7 |
| Thomson & Dahleh, *Theory of Vibration with Applications* (5th ed., 1998) | Sec. 3.2 to 3.7, 8.2 to 8.4 | Sections 1.1, 2.1 to 2.2, 3.1, 4, 6.3, 7; Worked Examples 2, 7 |
| Inman, *Engineering Vibration* (4th ed., 2014) | Sec. 2.4, 2.7, 5.5 | Sections 1.3, 2.3, 5 |
| Hibbeler, *Engineering Mechanics: Dynamics* (14th ed., 2016) | Sec. 21.4, 22.3 | Sections 3.3, 6 |
| ISO 21940-11:2016 (formerly ISO 1940-1) | Balance quality grades $G = e_{\text{per}}\omega$ | Section 3.2, Worked Example 3 |

### Figure inventory (`Images/`)

| File | Section | Description and data basis |
|---|---|---|
| `fsdof-01-forced-phasor-beating-frf.webp` | Section 1 | Rotating force phasor polygon at $r = 1$, undamped beating vs. damped resonant buildup envelope, and displacement/velocity/acceleration FRF peak shift ($\zeta = 0.25$) |
| `fsdof-02-hysteresis-and-nonviscous-damping.webp` | Section 2 | Hysteresis dissipation loops (viscous, Coulomb, structural) and forced Coulomb-damped response showing unbounded resonance for $F_0 > \frac{4}{\pi}\mu N$ |
| `fsdof-03-rotating-unbalance-and-two-plane-balancing.webp` | Section 3 | Rotating-unbalance dimensionless response $MX/(m_0 e)$ with rightward peak shift ($r_p > 1$) and two-plane dynamic balancing schematic |
| `fsdof-04-transmissibility-and-rattle-space.webp` | Section 4 | Force/motion transmissibility $T_r$ vs. relative suspension travel $Z/Y$ (rattle space), plus accelerometer flat-band scale factor at $\zeta \approx 0.707$ |
| `fsdof-05-isolator-design-chart-and-inertia-block.webp` | Section 5 | Undamped isolator sizing chart ($\delta_{\text{st}}$ vs. disturbing speed $N$) and concrete inertia block with parallel spring mounts over a floor slab |
| `fsdof-06-shaft-whirling-and-boundary-conditions.webp` | Section 6 | Damped Jeffcott rotor whirl radius $r_s/e$ with $0.75$ to $1.25\,N_c$ separation band, plus relative critical-speed multipliers across four shaft support conditions |
| `fsdof-07-multi-rotor-rayleigh-dunkerley.webp` | Section 7 | Influence-coefficient static deflection superposition for a two-disk steel shaft and Rayleigh-vs-Dunkerley critical-speed bracketing chart |
