---
type: drill-set
generated: drill_to_md
drill: vib-vibrations
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "Vibrations"
companion: "[[Vibrations - Reviewer]]"
tags:
  - drill
---
# Vibrations - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Vibrations - Reviewer]].

## Formulas from memory

> [!question]- VIB1F1. Simple harmonic motion (SHM) differential equation, peak velocity $v_{\max}$, peak acceleration $a_{\max}$, and accelerating force $F$ at displacement $x$ from mid-travel
> $$\ddot{x} = -\omega^2 x, \qquad v_{\max} = \omega X, \qquad a_{\max} = \omega^2 X, \qquad F = m\omega^2 x$$ with $\omega = 2\pi f = 2\pi N/60$ in rad/s and $x$ in m.

> [!question]- VIB1F2. Equivalent stiffness $k_{\text{eq}}$ for springs in parallel and springs in series
> Parallel: $$k_{\text{eq}} = \sum_{i=1}^{n} k_i$$ Series: $$\frac{1}{k_{\text{eq}}} = \sum_{i=1}^{n} \frac{1}{k_i}$$ (for two series springs, $k_{\text{eq}} = \frac{k_1 k_2}{k_1 + k_2}$).

> [!question]- VIB1F3. Structural stiffness $k$ of an axial rod, a cantilever beam with end load, a simply supported beam with off-center load $(a, b)$, and a circular torsional shaft
> Axial rod: $k = \frac{AE}{L}$; cantilever: $k = \frac{3EI}{L^3}$; off-center simply supported beam: $k = \frac{3EIL}{a^2 b^2}$; torsional shaft: $k_t = \frac{GJ}{L}$ with $J = \frac{\pi d^4}{32}$.

> [!question]- VIB1F4. Effective mass $m_{\text{eff}}$ of a mass $m$ supported by a helical spring of non-negligible mass $m_s$
> $$m_{\text{eff}} = m + \frac{1}{3}m_s, \qquad \omega_n = \sqrt{\frac{k}{m + \frac{1}{3}m_s}}$$

> [!question]- VIB1F5. Undamped natural frequency $\omega_n$, $f_n$, and period $\tau_n$ from full-weight static deflection $\delta_{\text{st}}$ (plus the mm and inch shortcuts)
> $$\omega_n = \sqrt{\frac{g}{\delta_{\text{st}}}}, \qquad f_n = \frac{1}{2\pi}\sqrt{\frac{g}{\delta_{\text{st}}}} \approx \frac{15.76}{\sqrt{\delta_{\text{st}}[\text{mm}]}} \approx \frac{3.127}{\sqrt{\delta_{\text{st}}[\text{in}]}}\text{ Hz}, \qquad \tau_n = 2\pi\sqrt{\frac{\delta_{\text{st}}}{g}}$$

> [!question]- VIB1F6. Natural circular frequency $\omega_n$ and period $\tau_n$ of a torsional pendulum (circular shaft of $L, d, G$ and thin disk of mass $m$, radius $R$)
> $$\omega_n = \sqrt{\frac{k_t}{I}} = \sqrt{\frac{GJ}{IL}}, \qquad \tau_n = 2\pi\sqrt{\frac{I}{k_t}}$$ where $J = \frac{\pi d^4}{32}$ (shaft) and $I = \frac{1}{2}mR^2$ (disk).

> [!question]- VIB1F7. Critical damping coefficient $c_c$, damping ratio $\zeta$, and damped natural frequency $\omega_d$ for a viscously damped SDOF system
> $$c_c = 2m\omega_n = 2\sqrt{km}, \qquad \zeta = \frac{c}{c_c} = \frac{c}{2\sqrt{km}}, \qquad \omega_d = \omega_n\sqrt{1 - \zeta^2}$$ (for $0 < \zeta < 1$).

> [!question]- VIB1F8. Logarithmic decrement $\delta$ over $n$ full cycles and exact inversion for damping ratio $\zeta$
> $$\delta = \frac{1}{n}\ln\left(\frac{x_0}{x_n}\right) = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}}, \qquad \zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}}$$

> [!question]- VIB1F9. Coulomb dry-friction amplitude decay per full cycle and dead-zone stopping band
> $$\Delta X_{\text{cycle}} = \frac{4\mu N}{k}, \qquad \text{dead zone: } |x| \le \frac{\mu N}{k}$$ with oscillation frequency unchanged ($\omega = \omega_n$).

> [!question]- VIB1F10. Recoil spring rate $k$ and critical return damping coefficient $c_c$ for a mass $m$ with initial recoil speed $v_0$ and maximum stroke $x_{\max}$
> $$k = \frac{m v_0^2}{x_{\max}^2}, \qquad c_c = 2\sqrt{km} = \frac{2m v_0}{x_{\max}}$$

> [!question]- VIB1F11. Forced harmonic magnification factor $M(r)$, phase lag $\phi(r)$, half-power quality factor $Q$, and viscous energy dissipated per cycle $\Delta W_d$
> $$M(r) = \frac{Xk}{F_0} = \frac{1}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}, \quad \tan\phi = \frac{2\zeta r}{1-r^2}, \quad Q = \frac{1}{2\zeta} \approx \frac{\omega_n}{\omega_2 - \omega_1}, \quad \Delta W_d = \pi c \omega X^2$$

> [!question]- VIB1F12. Dimensionless steady-state amplitude for a machine of total mass $M$ excited by a rotating unbalance $m_0 e$ at frequency ratio $r$
> $$\frac{M X}{m_0 e} = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}$$ with $X \to m_0 e / M$ as $r \to \infty$.

> [!question]- VIB1F13. Lowest bending critical speed $N_c$ (in rpm) of a rotating shaft from static deflection $\delta_{\text{st}}$, and Dunkerley's lower bound for multiple rotors
> $$N_c = \frac{30}{\pi}\sqrt{\frac{g}{\delta_{\text{st}}}} = \frac{945.8}{\sqrt{\delta_{\text{st}}[\text{mm}]}} = \frac{187.7}{\sqrt{\delta_{\text{st}}[\text{in}]}}\text{ rpm}, \qquad \frac{1}{\omega_1^2} \approx \sum \frac{1}{\omega_{ii}^2}$$

> [!question]- VIB1F14. Force and base-motion transmissibility $T_r$, undamped isolation shortcut ($r > \sqrt{2}$), and seismic instrument relative response $Z/Y$
> $$T_r = \frac{F_T}{F_0} = \frac{X}{Y} = \sqrt{\frac{1 + (2\zeta r)^2}{(1-r^2)^2 + (2\zeta r)^2}}, \quad T_{r,\text{undamped}} = \frac{1}{r^2 - 1}, \quad \frac{Z}{Y} = \frac{r^2}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}$$


## Problems with fresh numbers

### VIB1P1

A reciprocating machine component of mass 1.40 kg executes simple harmonic motion in a straight line at 270 oscillations per minute.

> [!question]- Part 1. Find the period of oscillation $\tau$ in s and the circular frequency $\omega$ in rad/s.
> **Hint**
>
> Convert oscillations per minute to Hz ($f = N/60$), then use $\tau = 1/f$ and $\omega = 2\pi f$.
>
> **Work**
>
> $f = 270/60 = 4.5000\text{ Hz}$, $\tau = 1/4.5000 = 0.222\text{ s}$, $\omega = 2\pi(4.5000) = 28.27\text{ rad/s}$.
>
> **Answer:** $tau = 0.2222$ s; $w = 28.27$ rad/s

> [!question]- Part 2. Compute the magnitude of the accelerating force $F$ in N when the component is 70 mm from mid-travel.
> **Hint**
>
> Convert $x$ to meters and use $F = m\omega^2 x$.
>
> **Work**
>
> $x = 70/1000 = 0.070\text{ m}$, $a = (28.27)^2(0.070) = 55.961\text{ m/s}^2$, $F = (1.40)(55.961) = 78.34\text{ N}$.
>
> **Answer:** $F = 78.34$ N

### VIB1P2

Consider two undamped vertical spring suspensions: (a) Spring A ($k_A = 2.0$ kN/m) in series with Spring B ($k_B = 1.5$ kN/m) supporting a 40 kg mass, and (b) a platform resting on 6 identical parallel helical springs each rated at 380 lbf/in carrying a 150 kg mass (use $1\text{ lbf} = 4.44822\text{ N}$ and $1\text{ in} = 0.0254\text{ m}$).

> [!question]- Part 1. For suspension (a), find the equivalent stiffness $k_{\text{eq,a}}$ in N/m and the natural period $\tau_{n,a}$ in s.
> **Hint**
>
> For two springs in series, $k_{\text{eq}} = k_A k_B / (k_A + k_B)$ and $\tau_n = 2\pi\sqrt{m/k_{\text{eq}}}$.
>
> **Work**
>
> $k_{\text{eq,a}} = \frac{(2.0\times 10^3)(1.5\times 10^3)}{(2.0 + 1.5)\times 10^3} = 857.14\text{ N/m}$, $\omega_{n,a} = \sqrt{857.14/40} = 4.6291\text{ rad/s}$, $\tau_{n,a} = 2\pi/4.6291 = 1.357\text{ s}$.
>
> **Answer:** $k_eq,a = 857.14$ N/m; $tau_n,a = 1.357$ s

> [!question]- Part 2. For suspension (b), find the natural period $\tau_{n,b}$ in s.
> **Hint**
>
> Convert each spring rate to N/m ($\times 4.44822/0.0254$), multiply by $n$ for parallel springs, then compute $2\pi\sqrt{m/k_{\text{eq}}}$.
>
> **Work**
>
> $k_{\text{each}} = 380(4.44822/0.0254) = 66,548.2\text{ N/m}$, $k_{\text{eq,b}} = 6(66,548.2) = 399,289.0\text{ N/m}$, $\omega_{n,b} = \sqrt{399,289.0/150} = 51.594\text{ rad/s}$, $\tau_{n,b} = 2\pi/51.594 = 0.1218\text{ s}$.
>
> **Answer:** $tau_n,b = 0.1218$ s

### VIB1P3

A heavy truck body of empty spring-borne weight 19000 lb lowers by 3.5 in when a cargo load of 34000 lb is placed on it (giving a total spring-borne weight of 53000 lb). Use $g = 386.088\text{ in/s}^2$.

> [!question]- Part 1. Find the suspension spring rate $k$ in lb/in and the full-weight static deflection $\delta_{\text{st}}$ in in.
> **Hint**
>
> Find $k = \Delta W / \Delta\delta$ from the added cargo, then divide the total vibrating weight $W_{\text{total}}$ by $k$.
>
> **Work**
>
> $k = 34000 / 3.5 = 9,714.3\text{ lb/in}$, $\delta_{\text{st}} = 53000 / 9,714.3 = 5.46\text{ in}$.
>
> **Answer:** $k = 9,714.3$ lb/in; $delta_st = 5.456$ in

> [!question]- Part 2. Compute the vertical natural frequency $f_n$ of the loaded truck in Hz.
> **Hint**
>
> Use $f_n = \frac{1}{2\pi}\sqrt{g/\delta_{\text{st}}}$ with $g = 386.088\text{ in/s}^2$ and the full-weight deflection $\delta_{\text{st}}$.
>
> **Work**
>
> $\omega_n = \sqrt{386.088 / 5.46} = 8.412\text{ rad/s}$, $f_n = 8.412 / (2\pi) = 1.339\text{ Hz}$.
>
> **Answer:** $f_n = 1.339$ Hz

### VIB1P4

A torsional pendulum consists of a solid circular steel shaft of length $L = 0.90$ m, diameter $d = 6.5$ mm, and shear modulus $G = 75$ GPa, clamped at the top and carrying a thin uniform disk of mass $m = 2.5$ kg and radius $R = 20$ cm at its lower end.

> [!question]- Part 1. Find the torsional stiffness $k_t$ of the shaft in $\text{N}\cdot\text{m/rad}$ and the disk mass moment of inertia $I$ in $\text{kg}\cdot\text{m}^2$.
> **Hint**
>
> Use $J = \pi d^4/32$, $k_t = GJ/L$, and $I = \frac{1}{2}mR^2$ in SI meters.
>
> **Work**
>
> $J = \pi(0.0065)^4/32$, $k_t = (75\times 10^9)J/0.90 = 14.60\text{ N}\cdot\text{m/rad}$; $I = 0.5(2.5)(0.20)^2 = 0.0500\text{ kg}\cdot\text{m}^2$.
>
> **Answer:** $k_t = 14.60$ N*m/rad; $I = 0.05000$ kg*m^2

> [!question]- Part 2. Compute the torsional natural circular frequency $\omega_n$ in rad/s and the natural period $\tau_n$ in s.
> **Hint**
>
> Use $\omega_n = \sqrt{k_t / I}$ and $\tau_n = 2\pi / \omega_n$.
>
> **Work**
>
> $\omega_n = \sqrt{14.60 / 0.0500} = 17.09\text{ rad/s}$, $\tau_n = 2\pi / 17.09 = 0.368\text{ s}$.
>
> **Answer:** $w_n = 17.09$ rad/s; $tau_n = 0.3676$ s

### VIB1P5

A 55 kg machine frame on springs of total stiffness $k = 22000$ N/m is displaced 22.0 mm and released. After 3 complete oscillations, the peak amplitude drops to 5.50 mm.

> [!question]- Part 1. Find the logarithmic decrement $\delta$ and the damping ratio $\zeta$.
> **Hint**
>
> Use $\delta = \frac{1}{n}\ln(x_0/x_n)$ and $\zeta = \delta / \sqrt{4\pi^2 + \delta^2}$.
>
> **Work**
>
> $\delta = \frac{1}{3}\ln(22.0/5.50) = 0.4621$, $\zeta = 0.4621/\sqrt{4\pi^2 + (0.4621)^2} = 0.0733$.
>
> **Answer:** $delta = 0.4621$; $zeta = 0.07335$

> [!question]- Part 2. Compute the damped natural frequency $\omega_d$ in rad/s and the viscous damping coefficient $c$ in $\text{N}\cdot\text{s/m}$.
> **Hint**
>
> Compute $\omega_n = \sqrt{k/m}$, $\omega_d = \omega_n\sqrt{1-\zeta^2}$, $c_c = 2\sqrt{km}$, and $c = \zeta c_c$.
>
> **Work**
>
> $\omega_n = \sqrt{22000/55} = 20.00\text{ rad/s}$, $\omega_d = 20.00\sqrt{1 - (0.0733)^2} = 19.95\text{ rad/s}$, $c_c = 2\sqrt{(22000)(55)} = 2,200.0\text{ N}\cdot\text{s/m}$, $c = (0.0733)(2,200.0) = 161.36\text{ N}\cdot\text{s/m}$.
>
> **Answer:** $w_d = 19.95$ rad/s; $c = 161.36$ N*s/m

### VIB1P6

A 25 kg electric motor rests on elastic supports with total stiffness $k = 24000$ N/m and viscous damping $c = 100$ $\text{N}\cdot\text{s/m}$. A harmonic vertical force of amplitude $F_0 = 320$ N drives it at $f = 4.00$ Hz.

> [!question]- Part 1. Find the steady-state displacement amplitude $X$ in mm and the phase lag $\phi$ in degrees.
> **Hint**
>
> Compute $\omega_n = \sqrt{k/m}$, $\zeta = c/(2\sqrt{km})$, $r = 2\pi f/\omega_n$, $M = [(1-r^2)^2 + (2\zeta r)^2]^{-1/2}$, $X = (F_0/k)M$, and $\phi = \tan^{-1}[2\zeta r/(1-r^2)]$.
>
> **Work**
>
> $\omega_n = 30.98\text{ rad/s}$, $\zeta = 0.065$, $r = 0.8112$, $\delta_{\text{st}} = 13.33\text{ mm}$, $M = 2.796$, $X = 37.28\text{ mm}$, $\phi = 17.0^\circ$.
>
> **Answer:** $X = 37.28$ mm; $phi = 17.02$ deg

> [!question]- Part 2. Compute the resonant amplitude $X_{\text{res}}$ (at $r = 1$) in mm and the energy dissipated by the damper per cycle $\Delta W_d$ (at 4.00 Hz) in J.
> **Hint**
>
> Use $X_{\text{res}} = (F_0/k)/(2\zeta)$ and $\Delta W_d = \pi c \omega X^2$ (with $X$ in m).
>
> **Work**
>
> $X_{\text{res}} = 13.33 / [2(0.065)] = 103.3\text{ mm}$, $\Delta W_d = \pi(100)(25.133)(0.03728)^2 = 10.97\text{ J}$.
>
> **Answer:** $X_res = 103.3$ mm; $Delta W_d = 10.97$ J

### VIB1P7

A solid circular steel shaft ($E = 30 \times 10^6$ psi) of diameter $d = 1.38$ in carries a pulley imposing a transverse bending load of $W = 850$ lb. Two self-aligning bearings support the shaft at distances $a = 4.0$ in and $b = 16.0$ in from the pulley ($L = 20.0$ in). Neglect shaft weight and use $g = 386.088\text{ in/s}^2$.

> [!question]- Part 1. Find the static bending deflection $\delta_{\text{st}}$ under the pulley in inches.
> **Hint**
>
> Use bending $I = \pi d^4/64$ (not $J$) and $\delta_{\text{st}} = W a^2 b^2 / (3 E I L)$.
>
> **Work**
>
> $I = \pi(1.38)^4/64 = 0.17803\text{ in}^4$, $\delta_{\text{st}} = \frac{(850)(4.0)^2(16.0)^2}{3(30\times 10^6)(0.17803)(20.0)} = 0.010865\text{ in}$.
>
> **Answer:** $delta_st = 0.01086$ in

> [!question]- Part 2. Compute the lowest critical speed $N_c$ of the shaft in rpm.
> **Hint**
>
> Use $\omega_c = \sqrt{g/\delta_{\text{st}}}$ and $N_c = 30\omega_c / \pi$ (or $187.7/\sqrt{\delta_{\text{st}}[\text{in}]}$).
>
> **Work**
>
> $\omega_c = \sqrt{386.088 / 0.010865} = 188.51\text{ rad/s}$, $N_c = 30(188.51)/\pi = 1,800.1\text{ rpm}$.
>
> **Answer:** $N_c = 1,800.1$ rpm

### VIB1P8

A reciprocating compressor of total mass $m = 750$ kg operates at $N = 1800$ rpm on 6 identical parallel spring isolators. Size the mounts for 81% force isolation assuming negligible damping ($\zeta \approx 0$), then evaluate the damped isolation if mounts with $\zeta = 0.08$ are used at the same stiffness (use $g = 9.80665\text{ m/s}^2$).

> [!question]- Part 1. Find the required undamped frequency ratio $r$ and natural frequency $f_n$ in Hz.
> **Hint**
>
> Set $T_r = 1 - \eta_{\text{iso}}$, solve $r = \sqrt{1 + 1/T_r}$, then $f_n = (N/60)/r$.
>
> **Work**
>
> $f = 1800/60 = 30.00\text{ Hz}$, $T_r = 0.19$, $r = \sqrt{1 + 1/0.19} = 2.503$, $f_n = 30.00/2.503 = 11.99\text{ Hz}$.
>
> **Answer:** $r = 2.503$; $f_n = 11.99$ Hz

> [!question]- Part 2. Compute the stiffness per isolator $k_{\text{mount}}$ in kN/m and the static deflection $\delta_{\text{st}}$ in mm.
> **Hint**
>
> Use $k_{\text{total}} = m\omega_n^2$, divide by the number of parallel mounts, and find $\delta_{\text{st}} = mg/k_{\text{total}}$.
>
> **Work**
>
> $k_{\text{total}} = 750(75.32)^2 / 1000 = 4,254.7\text{ kN/m}$, $k_{\text{mount}} = 4,254.7/6 = 709.1\text{ kN/m}$, $\delta_{\text{st}} = 1.73\text{ mm}$.
>
> **Answer:** $k_mount = 709.1$ kN/m; $delta_st = 1.729$ mm

> [!question]- Part 3. Find the actual isolation efficiency $\eta_{\text{iso,damped}}$ in % if mounts with $\zeta = 0.08$ are installed at the same stiffness.
> **Hint**
>
> Evaluate $T_r = \sqrt{\frac{1+(2\zeta r)^2}{(1-r^2)^2+(2\zeta r)^2}}$, then $\eta_{\text{iso}} = (1 - T_r)\times 100\%$.
>
> **Work**
>
> $T_{r,\text{damped}} = 0.2041$, $\eta_{\text{iso,damped}} = (1 - 0.2041)\times 100\% = 79.6\%$.
>
> **Answer:** $eta_iso,damped = 79.59$ %


## Terms

> [!question]- VIB1T1. Degrees of freedom (DOF)
> The minimum number of independent coordinates required to specify the positions of all masses in a vibrating system at any instant (an $n$-DOF discrete system has $n$ natural frequencies).

> [!question]- VIB1T2. Perturbation
> A small nudge or disturbance that temporarily or permanently displaces a mechanical body or dynamical system away from its equilibrium state.

> [!question]- VIB1T3. Attractor
> A point, closed trajectory, or set of points in phase space toward which nearby orbits converge over time and which is stable against small disturbances (for example, static equilibrium in a damped oscillator).

> [!question]- VIB1T4. Dynamic seal
> A sealing element used where relative motion (rotating, reciprocating, or vibratory) occurs between rigid parts of an assembly, unlike a static gasket clamped between stationary flanges.

> [!question]- VIB1T5. Amplitude ($X$) vs. peak-to-peak travel
> Amplitude $X$ is the largest displacement of an oscillating body measured from its equilibrium (mid-travel) position; peak-to-peak travel is the full excursion between extremes and equals $2X$.

> [!question]- VIB1T6. Critical damping ($\zeta = 1$)
> The exact damping boundary at which a disturbed system returns to static equilibrium in the shortest possible time without any oscillation or overshoot.

> [!question]- VIB1T7. Logarithmic decrement ($\delta$)
> The natural logarithm of the ratio of any two successive peak amplitudes separated by one damped period in an underdamped free-vibration decay trace ($\delta = \frac{1}{n}\ln(x_0/x_n)$).

> [!question]- VIB1T8. Structural (hysteretic) damping and loss factor ($\eta$)
> Internal material energy dissipation from cyclic stress-strain hysteresis whose energy loss per cycle ($\Delta W = \pi\eta k X^2$) is independent of frequency; $\eta = h/k$ is the dimensionless loss factor.

> [!question]- VIB1T9. Resonance
> The condition where the external excitation frequency $\omega$ coincides with the system's natural frequency $\omega_n$ ($r = 1$), producing a $90^\circ$ phase lag and amplification $M = 1/(2\zeta)$.

> [!question]- VIB1T10. Half-power bandwidth ($\Delta\omega = \omega_2 - \omega_1$)
> The frequency span between the two points on either side of resonance where response amplitude falls to $M_{\max}/\sqrt{2} \approx 0.707 M_{\max}$ (half dissipated power), giving $\zeta \approx (\omega_2 - \omega_1)/(2\omega_n)$.

> [!question]- VIB1T11. Critical speed ($N_c$) and synchronous whirling
> The rotational speed at which centrifugal deflecting force on a shaft equals its elastic bending restoring stiffness (matching the lowest bending natural frequency), causing violent jump-rope bowing.

> [!question]- VIB1T12. Static balancing vs. dynamic balancing
> Static balancing corrects a thin single-plane rotor so net centrifugal force vanishes ($\sum m_i \mathbf{r}_i = \mathbf{0}$); dynamic balancing uses two axial correction planes to eliminate both net force and the rocking couple ($\sum m_i \mathbf{r}_i z_i = \mathbf{0}$).


## Theory check

> [!question]- VIB1C1. In simple harmonic motion, how do the phases of velocity and acceleration compare to displacement, and where are they each maximum?
> Velocity leads displacement by $90^\circ$ and is maximum at equilibrium ($x = 0$); acceleration leads velocity by $90^\circ$ ($180^\circ$ out of phase with displacement) and is maximum at peak displacement ($x = \pm X$).

> [!question]- VIB1C2. Two springs sit on opposite sides of a sliding block, visually end-to-end. Do they act in series or in parallel, and why?
> They act in **parallel** ($k_{\text{eq}} = k_1 + k_2$) because when the block moves by $x$, it compresses one spring by $x$ and stretches the other by the exact same $x$, and both restoring forces add.

> [!question]- VIB1C3. Why is it wrong to plug an incremental cargo deflection $\Delta\delta$ directly into $\omega_n = \sqrt{g/\delta_{\text{st}}}$ for a loaded truck?
> The shortcut $\sqrt{g/\delta_{\text{st}}}$ holds only when $\delta_{\text{st}}$ is the deflection caused by the **full** vibrating weight $W_{\text{total}}$; using only the cargo sag $\Delta\delta$ underestimates $\delta_{\text{st}}$ and overestimates $f_n$.

> [!question]- VIB1C4. How can you distinguish viscous damping from Coulomb dry-friction damping by looking at a free-vibration decay trace?
> Viscous damping decays along a curved exponential envelope approaching zero asymptotically, whereas Coulomb damping decays along a straight-line (linear) envelope dropping by $4\mu N/k$ per cycle and stops abruptly inside the dead zone $|x| \le \mu N/k$.

> [!question]- VIB1C5. For a forced viscously damped SDOF system, what governs the steady-state response in the stiffness-controlled ($r \ll 1$), damping-controlled ($r \approx 1$), and mass-controlled ($r \gg 1$) bands?
> At $r \ll 1$, stiffness dominates ($X \approx F_0/k$, $\phi \approx 0^\circ$); at $r = 1$, spring and inertia cancel so damping alone limits motion ($M = 1/(2\zeta)$, $\phi = 90^\circ$); at $r \gg 1$, inertia dominates ($X \approx F_0/(m\omega^2)$, $\phi \to 180^\circ$).

> [!question]- VIB1C6. When a rotating turbine shaft runs smoothly above its first critical speed ($r > 1$), does its heavy unbalanced side point outward or inward?
> **Inward.** Above resonance ($r > 1$), the phase lag $\phi$ exceeds $90^\circ$ and approaches $180^\circ$, pulling the mass center $G$ inward toward the bearing centerline (supercritical self-centering).

> [!question]- VIB1C7. Why do stiffer mounting pads make vibration isolation worse rather than better?
> Stiffer pads raise the natural frequency $\omega_n$, which lowers the frequency ratio $r = \omega/\omega_n$ toward resonance ($r = \sqrt{2}$ crossover) and increases transmissibility $T_r$. Isolation requires softer mounts with $r > \sqrt{2}$.

> [!question]- VIB1C8. How does increasing viscous damping affect transmissibility $T_r$ below and above the $r = \sqrt{2}$ crossover?
> Below $r = \sqrt{2}$, higher damping lowers the resonant peak; above $r = \sqrt{2}$ (the isolation region), higher damping raises $T_r$ and degrades isolation because the dashpot transmits force proportional to $c\omega X$.

> [!question]- VIB1C9. How do the natural frequency design and operating band of a seismic vibrometer differ from those of an accelerometer?
> A **vibrometer** uses a low natural frequency ($r \gg 1$, soft spring, heavy mass) so $Z \approx Y$ measures displacement; an **accelerometer** uses a high natural frequency ($r \ll 1$, stiff spring, light mass, $\zeta \approx 0.7$) so $Z \approx a_{\max}/\omega_n^2$ measures acceleration.

> [!question]- VIB1C10. Why does the rule 'balance first, isolate second' apply to rotating machinery?
> Isolation mounts only reduce the force transmitted into the floor; they do not reduce internal centrifugal bearing loads inside an unbalanced machine, which can only be cut by balancing the rotor at the source.
