---
type: drill-set
generated: drill_to_md
drill: phys-magnetism-electromagnetic-induction
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Magnetism, Electromagnetic Induction, and Maxwell's Equations"
companion: "[[Magnetism, Electromagnetic Induction, and Maxwell's Equations - Reviewer]]"
tags:
  - drill
---
# Magnetism, Electromagnetic Induction, and Maxwell's Equations - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Magnetism, Electromagnetic Induction, and Maxwell's Equations - Reviewer]].

## Formulas from memory

> [!question]- MEF1. Lorentz force on a point charge $q$ moving at velocity $\mathbf{v}$ in fields $\mathbf{E}$ and $\mathbf{B}$
> $$\mathbf{F} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$$ with magnetic magnitude $F_B = |q|vB\sin\phi$ ($F$ in N, $q$ in C, $v$ in m/s, $B$ in T).

> [!question]- MEF2. Cyclotron orbit radius $r$, cyclotron frequency $f$, and velocity-selector speed $v$
> $$r = \frac{mv}{|q|B}, \qquad f = \frac{|q|B}{2\pi m}, \qquad v = \frac{E}{B}$$ with $r$ in m, $f$ in Hz, $m$ in kg, $E$ in V/m, and $B$ in T.

> [!question]- MEF3. Hall voltage $V_H$ across a conducting strip of thickness $t$ and carrier density $n$
> $$V_H = v_d B w = \frac{I B}{n |q| t}$$ with $V_H$ in V, $I$ in A, $B$ in T, $n$ in $\text{m}^{-3}$, and $t$ in m.

> [!question]- MEF4. Magnetic force on a straight current-carrying wire, magnetic dipole moment $\mu$, coil torque $\tau$, and dipole potential energy $U$
> $$F = I L B \sin\phi, \qquad \mu = N I A, \qquad \tau = N I A B \sin\theta, \qquad U = -\mu B \cos\theta$$ where $\theta$ is the angle between the area normal $\hat{\mathbf{n}}$ and $\mathbf{B}$.

> [!question]- MEF5. Biot-Savart law and the magnetic field of a long straight wire, a circular loop center ($N$ turns), and inside a solid wire ($r \le R$)
> $$d\mathbf{B} = \frac{\mu_0}{4\pi}\frac{I\,d\mathbf{l}\times\hat{\mathbf{r}}}{r^2}, \quad B_{\text{wire}} = \frac{\mu_0 I}{2\pi r}, \quad B_{\text{loop}} = \frac{\mu_0 N I}{2R}, \quad B_{\text{in}} = \frac{\mu_0 I r}{2\pi R^2}$$ with $\mu_0 = 4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A}$.

> [!question]- MEF6. Force per unit length between two long parallel wires, ideal solenoid interior field, and toroid core field
> $$\frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d}, \qquad B_{\text{sol}} = \mu_0 n I = \frac{\mu_0 N I}{\ell}, \qquad B_{\text{tor}} = \frac{\mu_0 N I}{2\pi r}$$ where $n = N/\ell$ is turns per meter.

> [!question]- MEF7. Faraday-Lenz law, sliding-rod motional emf, pivoted rotating-bar motional emf, and AC generator peak emf
> $$\mathcal{E} = -N\frac{d\Phi_B}{dt}, \qquad |\mathcal{E}|_{\text{rod}} = B L v, \qquad |\mathcal{E}|_{\text{pivot}} = \frac{1}{2} B \omega L^2, \qquad \mathcal{E}_{\max} = N B A \omega$$ with $\mathcal{E}$ in V and $\omega = 2\pi f$ in rad/s.

> [!question]- MEF8. Self-inductance of a solenoid, mutual inductance via coupling coefficient $k$, and series-coupled equivalent inductance
> $$L = \frac{\mu_0 \mu_r N^2 A}{\ell}, \qquad M = k\sqrt{L_1 L_2}, \qquad L_{\text{eq}} = L_1 + L_2 \pm 2M$$ with $L, M$ in H ($+$ for series-aiding, $-$ for series-opposing).

> [!question]- MEF9. Stored magnetic energy $U_B$ in an inductor and magnetic energy density $u_B$ in vacuum and in a linear medium
> $$U_B = \frac{1}{2} L I^2, \qquad u_B = \frac{B^2}{2\mu_0} \quad \left(\text{medium: } u_B = \frac{B^2}{2\mu_0 \mu_r}\right)$$ with $U_B$ in J and $u_B$ in $\text{J/m}^3$.

> [!question]- MEF10. First-order RL current growth and decay, inductive time constant $\tau$, LC natural frequency $f_0$, and RLC critical resistance $R_{\text{crit}}$
> $$i_{\text{growth}}(t) = \frac{\mathcal{E}}{R}\left(1 - e^{-t/\tau}\right), \quad i_{\text{decay}}(t) = I_0 e^{-t/\tau}, \quad \tau = \frac{L}{R}, \quad f_0 = \frac{1}{2\pi\sqrt{LC}}, \quad R_{\text{crit}} = 2\sqrt{\frac{L}{C}}$$

> [!question]- MEF11. Maxwell's displacement current $I_d$ and the generalized Ampere-Maxwell law
> $$I_d = \varepsilon_0 \frac{d\Phi_E}{dt} = \varepsilon_0 A \frac{dE}{dt}, \qquad \oint \mathbf{B}\cdot d\mathbf{l} = \mu_0\left(I_c + \varepsilon_0 \frac{d\Phi_E}{dt}\right)$$ with $\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$.

> [!question]- MEF12. Vacuum EM wave speed $c$, field amplitude ratio, Poynting vector $\mathbf{S}$, wave intensity $I$, and radiation pressure $p_{\text{rad}}$
> $$c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}}, \quad E = cB, \quad \mathbf{S} = \frac{1}{\mu_0}(\mathbf{E}\times\mathbf{B}), \quad I = \frac{E_{\max}^2}{2\mu_0 c} = \frac{E_{\text{rms}}^2}{\mu_0 c}, \quad p_{\text{abs}} = \frac{I}{c}, \quad p_{\text{ref}} = \frac{2I}{c}$$


## Problems with fresh numbers

### MEP1

Singly ionized atoms ($q = +1.602 \times 10^{-19}\ \text{C}$, $m = 3.819 \times 10^{-26}\ \text{kg}$) pass undeflected through a velocity selector with $E = 17.5\ \text{kV/m}$ and $B_1 = 0.04\ \text{T}$, then enter a uniform spectrometer field $B_2 = 0.30\ \text{T}$ perpendicular to their velocity.

> [!question]- Part 1. Find the selected ion speed $v$ in km/s.
> **Hint**
>
> $v = E / B_1$
>
> **Work**
>
> $v = (17.5 \times 10^3)/(0.04) = 437,500\ \text{m/s} = 437.5\ \text{km/s}$
>
> **Answer:** $v = 437.5$ km/s

> [!question]- Part 2. Find the circular orbit radius $r$ in cm and the cyclotron frequency $f$ in kHz inside $B_2$.
> **Hint**
>
> $r = mv/(|q|B_2)$ and $f = |q|B_2/(2\pi m)$
>
> **Work**
>
> $r = (3.819\times 10^{-26})(437,500)/[(1.602\times 10^{-19})(0.30)] = 34.77\ \text{cm}$; $f = (1.602\times 10^{-19})(0.30)/[2\pi(3.819\times 10^{-26})] = 200.3\ \text{kHz}$
>
> **Answer:** $r = 34.77$ cm; $f = 200.3$ kHz

### MEP2

A rectangular motor coil has $N = 90$ turns, dimensions $0.16\ \text{m} \times 0.08\ \text{m}$, and carries $I = 3.0\ \text{A}$ in a uniform magnetic field $B = 0.80\ \text{T}$. The plane of the coil makes an angle $\alpha = 40^\circ$ with $\mathbf{B}$.

> [!question]- Part 1. Find the magnetic dipole moment $\mu$ in $\text{A}\cdot\text{m}^2$.
> **Hint**
>
> $\mu = N I A$ where $A = a b$
>
> **Work**
>
> $A = (0.16)(0.08) = 0.0128\ \text{m}^2$; $\mu = (90)(3.0)(0.0128) = 3.456\ \text{A}\cdot\text{m}^2$
>
> **Answer:** $\mu = 3.456$ A·m^2

> [!question]- Part 2. Find the magnetic torque $\tau$ in $\text{N}\cdot\text{m}$ and magnetic potential energy $U$ in J.
> **Hint**
>
> Convert plane angle to normal angle $\theta = 90^\circ - \alpha$, then $\tau = \mu B \sin\theta$ and $U = -\mu B \cos\theta$
>
> **Work**
>
> $\theta = 90^\circ - 40^\circ = 50^\circ$; $\tau = (3.456)(0.80)\sin 50^\circ = 2.118\ \text{N}\cdot\text{m}$; $U = -(3.456)(0.80)\cos 50^\circ = -1.777\ \text{J}$
>
> **Answer:** $\tau = 2.118$ N·m; $U = -1.777$ J

### MEP3

Two long parallel copper busbars in a substation are separated by $d = 10.0\ \text{cm}$ and carry steady DC currents $I_1 = 180\ \text{A}$ and $I_2 = 310\ \text{A}$ in the same direction.

> [!question]- Part 1. Find the magnetic field $B_1$ produced by busbar 1 at busbar 2, and the net field $B_{\text{mid}}$ midway between them (both in mT).
> **Hint**
>
> $B_1 = \frac{\mu_0 I_1}{2\pi d}$; for same-direction currents, midpoint fields oppose and subtract: $B_{\text{mid}} = \frac{\mu_0 |I_2 - I_1|}{2\pi (d/2)}$
>
> **Work**
>
> $B_1 = (2\times 10^{-7})(180)/(0.100) = 0.3600\ \text{mT}$; $B_{\text{mid}} = (2\times 10^{-7})|310 - 180|/(0.100/2) = 0.5200\ \text{mT}$
>
> **Answer:** $B_1 = 0.3600$ mT; $B_{\text{mid}} = 0.5200$ mT

> [!question]- Part 2. Find the attractive magnetic force $F$ on a $L = 4.00\ \text{m}$ span of busbar 2 in N.
> **Hint**
>
> $F = \frac{\mu_0 I_1 I_2}{2\pi d} L$
>
> **Work**
>
> $F = [(2\times 10^{-7})(180)(310)/(0.100)](4.00) = 0.4464\ \text{N}$
>
> **Answer:** $F = 0.4464$ N

### MEP4

A conducting rod of length $L = 0.70\ \text{m}$ slides at constant speed $v = 3.5\ \text{m/s}$ along frictionless U-shaped rails closed by a $R = 1.4\ \Omega$ resistor in a uniform magnetic field $B = 0.35\ \text{T}$ perpendicular to the rails.

> [!question]- Part 1. Find the motional emf $|\mathcal{E}|$ in V and the induced current $I$ in A.
> **Hint**
>
> $|\mathcal{E}| = B L v$ and $I = |\mathcal{E}|/R$
>
> **Work**
>
> $|\mathcal{E}| = (0.35)(0.70)(3.5) = 0.857\ \text{V}$; $I = (0.857)/(1.4) = 0.612\ \text{A}$
>
> **Answer:** $|\mathcal{E}| = 0.8575$ V; $I = 0.6125$ A

> [!question]- Part 2. Find the retarding magnetic force $F_B$ in N and the required mechanical power $P$ in W.
> **Hint**
>
> $F_B = I L B$ and $P = F_B v = I^2 R$
>
> **Work**
>
> $F_B = (0.612)(0.70)(0.35) = 0.1501\ \text{N}$; $P = (0.1501)(3.5) = 0.525\ \text{W}$
>
> **Answer:** $F_B = 0.1501$ N; $P = 0.5252$ W

### MEP5

An AC generator armature has $N = 150$ turns, cross-sectional area $A = 0.030\ \text{m}^2$, and rotates at $2400\ \text{rpm}$ in a uniform magnetic field $B = 0.35\ \text{T}$.

> [!question]- Part 1. Find the angular speed $\omega$ in rad/s.
> **Hint**
>
> $\omega = 2\pi f = 2\pi(\text{rpm}/60)$
>
> **Work**
>
> $f = 2400/60 = 40.00\ \text{Hz}$; $\omega = 2\pi(40.00) = 251.33\ \text{rad/s}$
>
> **Answer:** $\omega = 251.33$ rad/s

> [!question]- Part 2. Find the peak induced emf $\mathcal{E}_{\max}$ and rms emf $\mathcal{E}_{\text{rms}}$ in V.
> **Hint**
>
> $\mathcal{E}_{\max} = N B A \omega$ and $\mathcal{E}_{\text{rms}} = \mathcal{E}_{\max}/\sqrt{2}$
>
> **Work**
>
> $\mathcal{E}_{\max} = (150)(0.35)(0.030)(251.33) = 395.8\ \text{V}$; $\mathcal{E}_{\text{rms}} = 395.8/\sqrt{2} = 279.9\ \text{V}$
>
> **Answer:** $\mathcal{E}_{\max} = 395.8$ V; $\mathcal{E}_{\text{rms}} = 279.9$ V

### MEP6

An air-core solenoid has $N = 1100$ turns, length $\ell = 0.28\ \text{m}$, radius $a = 4.0\ \text{cm}$, and winding resistance $R = 14\ \Omega$. It is switched onto a $30\ \text{V}$ DC supply at $t = 0$. Later, the same inductor is wired in series with a $C = 15\ \mu\text{F}$ capacitor.

> [!question]- Part 1. Find the self-inductance $L$ in mH and inductive time constant $\tau$ in ms.
> **Hint**
>
> $L = \mu_0 N^2 (\pi a^2)/\ell$ and $\tau = L/R$
>
> **Work**
>
> $L = (4\pi\times 10^{-7})(1100)^2\pi(0.0400)^2/(0.28) = 27.297\ \text{mH}$; $\tau = 27.297/14 = 1.9498\ \text{ms}$
>
> **Answer:** $L = 27.297$ mH; $\tau = 1.9498$ ms

> [!question]- Part 2. Find the current $i(t)$ at $t = 1.00\ \text{ms}$ in A and steady-state stored magnetic energy $U_B$ in mJ.
> **Hint**
>
> $i(t) = (\mathcal{E}/R)(1 - e^{-t/\tau})$ and $U_B = \frac{1}{2} L I_{\text{ss}}^2$
>
> **Work**
>
> $I_{\text{ss}} = 30/14 = 2.143\ \text{A}$; $i(1.00\ \text{ms}) = 2.143(1 - e^{-1.00/1.9498}) = 0.860\ \text{A}$; $U_B = \frac{1}{2}(27.297\ \text{mH})(2.143)^2 = 62.671\ \text{mJ}$
>
> **Answer:** $i(t) = 0.8598$ A; $U_B = 62.671$ mJ

> [!question]- Part 3. When connected with $C = 15\ \mu\text{F}$, find the LC natural frequency $f_0$ in Hz and critical damping resistance $R_{\text{crit}}$ in $\Omega$.
> **Hint**
>
> $f_0 = 1/(2\pi\sqrt{LC})$ and $R_{\text{crit}} = 2\sqrt{L/C}$
>
> **Work**
>
> $f_0 = 1/[2\pi\sqrt{(27.297\times 10^{-3})(15\times 10^{-6})}] = 248.7\ \text{Hz}$; $R_{\text{crit}} = 2\sqrt{(27.297\times 10^{-3})/(15\times 10^{-6})} = 85.32\ \Omega$
>
> **Answer:** $f_0 = 248.7$ Hz; $R_{\text{crit}} = 85.32$ \Omega

### MEP7

A circular parallel-plate capacitor with air-gap plates of radius $R = 4.0\ \text{cm}$ is charged by a steady current $I_c = 3.00\ \text{A}$ (neglect edge fringing).

> [!question]- Part 1. Find the rate of change of the electric field $dE/dt$ between the plates in $10^{13}\ \text{V/(m}\cdot\text{s)}$.
> **Hint**
>
> $I_d = I_c = \varepsilon_0 A (dE/dt)$ with $A = \pi R^2$ and $\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$
>
> **Work**
>
> $dE/dt = 3.00/[(8.854\times 10^{-12})\pi(0.040)^2] = 6.741 \times 10^{13}\ \text{V/(m}\cdot\text{s)}$
>
> **Answer:** $dE/dt = 6.741$ ×10^13 V/(m·s)

> [!question]- Part 2. Find the induced magnetic field $B$ at $r_1 = 2.00\ \text{cm}$ (inside), at the rim $r_2 = 4.0\ \text{cm}$, and outside at $r_3 = 6.00\ \text{cm}$ (all in $\mu\text{T}$).
> **Hint**
>
> Inside ($r \le R$): $B = \frac{\mu_0 I_d r}{2\pi R^2}$; outside ($r \ge R$): $B = \frac{\mu_0 I_d}{2\pi r}$
>
> **Work**
>
> $B(r_1) = (2\times 10^{-7})(3.00)(0.0200)/(0.040)^2 = 7.500\ \mu\text{T}$; $B(R) = (2\times 10^{-7})(3.00)/(0.040) = 15.000\ \mu\text{T}$; $B(r_3) = (2\times 10^{-7})(3.00)/(0.0600) = 10.000\ \mu\text{T}$
>
> **Answer:** $B(r_1) = 7.500$ µT; $B(R) = 15.000$ µT; $B(r_3) = 10.000$ µT

### MEP8

A sinusoidal plane electromagnetic wave travels in vacuum with frequency $f = 120\ \text{MHz}$ and peak electric field $E_{\max} = 120\ \text{V/m}$. It strikes a perfectly reflecting flat panel of area $A = 4.0\ \text{m}^2$ at normal incidence.

> [!question]- Part 1. Find the wavelength $\lambda$ in m and the peak magnetic field $B_{\max}$ in $\mu\text{T}$.
> **Hint**
>
> $\lambda = c/f$ and $B_{\max} = E_{\max}/c$ with $c = 2.998 \times 10^8\ \text{m/s}$
>
> **Work**
>
> $\lambda = (2.998\times 10^8)/(120\times 10^6) = 2.498\ \text{m}$; $B_{\max} = 120/(2.998\times 10^8) = 0.4003\ \mu\text{T}$
>
> **Answer:** $\lambda = 2.498$ m; $B_{\max} = 0.4003$ µT

> [!question]- Part 2. Find the time-averaged wave intensity $I$ in $\text{W/m}^2$ and the total radiation force $F_{\text{ref}}$ on the reflecting panel in $\mu\text{N}$.
> **Hint**
>
> $I = E_{\max}^2/(2\mu_0 c)$ and $F_{\text{ref}} = (2I/c)A$
>
> **Work**
>
> $I = (120)^2/[2(4\pi\times 10^{-7})(2.998\times 10^8)] = 19.11\ \text{W/m}^2$; $F_{\text{ref}} = [2(19.11)/(2.998\times 10^8)](4.0) = 0.5100\ \mu\text{N}$
>
> **Answer:** $I = 19.11$ W/m^2; $F_{\text{ref}} = 0.5100$ µN


## Terms

> [!question]- MET1. Lorentz force
> The combined electric and magnetic force $\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ acting on a moving charge; its magnetic part is always perpendicular to velocity and does zero work.

> [!question]- MET2. Magnetic flux ($\Phi_B$) and its SI unit
> The surface integral $\Phi_B = \int \mathbf{B}\cdot d\mathbf{A}$ counting magnetic field lines piercing an area, measured in webers ($1\ \text{Wb} = 1\ \text{T}\cdot\text{m}^2$).

> [!question]- MET3. Hall effect
> The transverse voltage $V_H = IB/(n|q|t)$ developed across a current-carrying conductor placed in a perpendicular magnetic field, whose sign identifies carrier polarity (electrons vs. holes).

> [!question]- MET4. Magnetic dipole moment ($\boldsymbol{\mu}$)
> A vector $\boldsymbol{\mu} = N I A \hat{\mathbf{n}}$ (units $\text{A}\cdot\text{m}^2$ or J/T) characterizing a current loop, where $\hat{\mathbf{n}}$ follows the right-hand curl of the current.

> [!question]- MET5. Diamagnetic, paramagnetic, and ferromagnetic materials
> Diamagnetic materials ($\mu_r < 1$, e.g., copper, bismuth) weakly oppose $\mathbf{B}$; paramagnetic materials ($\mu_r > 1$, e.g., aluminum, oxygen) weakly align with $\mathbf{B}$; ferromagnetic materials ($\mu_r \gg 1$, e.g., iron, silicon steel) form aligned magnetic domains with hysteresis.

> [!question]- MET6. Curie temperature ($T_C$)
> The critical temperature ($770^\circ\text{C}$ for pure iron) above which thermal agitation destroys ferromagnetic domain alignment and the material reverts to paramagnetism.

> [!question]- MET7. Lenz's law
> The direction rule behind the minus sign in Faraday's law: induced current always produces a magnetic field that opposes the change in magnetic flux, enforcing conservation of energy.

> [!question]- MET8. Eddy currents
> Closed swirling loops of current driven by non-conservative induced electric fields inside bulk metal in a changing magnetic field, minimized in transformer cores using thin insulated silicon-steel laminations.

> [!question]- MET9. Self-inductance ($L$) and mutual inductance ($M$)
> Self-inductance $L = N\Phi_B/i$ measures a coil's opposition to changes in its own current; mutual inductance $M = N_2\Phi_{21}/i_1$ measures flux linkage induced in a second coil by current in the first (both in henrys, $1\ \text{H} = 1\ \text{Wb/A}$).

> [!question]- MET10. Displacement current ($I_d$) and Poynting vector ($\mathbf{S}$)
> Displacement current $I_d = \varepsilon_0 (d\Phi_E/dt)$ is the effective magnetic-field source produced by a changing electric flux; the Poynting vector $\mathbf{S} = (\mathbf{E}\times\mathbf{B})/\mu_0$ gives the direction and power flux ($\text{W/m}^2$) of an electromagnetic wave.


## Theory check

> [!question]- MEC1. Why does a static magnetic field never change a charged particle's kinetic energy, and how do cyclotron radius and frequency scale when speed $v$ doubles?
> Because $\mathbf{F}_B = q\mathbf{v}\times\mathbf{B}$ is always perpendicular to $\mathbf{v}$, magnetic work $W_B = 0$ and speed stays constant. Doubling $v$ doubles the orbit radius $r = mv/(|q|B)$, while cyclotron frequency $f = |q|B/(2\pi m)$ stays unchanged.

> [!question]- MEC2. Do two long parallel feeders carrying opposite-direction currents attract or repel, and do their magnetic fields add or subtract at the midpoint between them?
> Antiparallel currents repel each other. By the right-hand grip rule, both wires produce magnetic fields in the same direction at the midpoint, so their midpoint fields add ($B_{\text{mid}} = B_1 + B_2$).

> [!question]- MEC3. How does the magnetic field $B(r)$ behave inside vs. outside a long solid cylindrical wire of radius $R$ carrying uniform current $I$?
> Inside ($r \le R$), enclosed current scales as $r^2/R^2$, so $B = \mu_0 I r/(2\pi R^2)$ rises linearly from zero at the axis to a maximum at $r = R$. Outside ($r \ge R$), $B = \mu_0 I/(2\pi r)$ decays inversely with $r$.

> [!question]- MEC4. Compare the induced emf in a coil sitting in a steady $5.0\ \text{T}$ field versus an identical coil in a field that is instantaneously $0\ \text{T}$ but rising at $100\ \text{T/s}$.
> The second coil has the larger emf ($N A \cdot 100\ \text{T/s}$), while the steady $5.0\ \text{T}$ field induces $0\ \text{V}$, because Faraday's law depends strictly on the time rate of change $d\Phi_B/dt$.

> [!question]- MEC5. Why does Kirchhoff's voltage loop rule ($\sum V = 0$) fail for a loop enclosing a time-varying magnetic flux, and why does opening a switch on a large DC field winding draw an arc?
> A changing magnetic flux induces a non-conservative electric field with $\oint \mathbf{E}\cdot d\mathbf{l} = -d\Phi_B/dt \ne 0$, so potential is not single-valued. Interrupting inductor current forces a huge negative $di/dt$, creating a large voltage spike $\mathcal{E}_L = -L\,di/dt$ that ionizes the air gap until $\frac{1}{2}LI^2$ dissipates.

> [!question]- MEC6. What are the mechanical SHM analogs of charge $q$, current $i$, inductance $L$, resistance $R$, and reciprocal capacitance $1/C$ in a series RLC circuit?
> Charge $q$ maps to displacement $x$, current $i$ to velocity $v$, inductance $L$ to mass $m$, resistance $R$ to viscous damping $b$, and $1/C$ to spring stiffness $k$.

> [!question]- MEC7. How does Maxwell's displacement current resolve the charging-capacitor paradox, and what physical phenomenon does it predict when paired with Faraday's law?
> Adding $I_d = \varepsilon_0 (d\Phi_E/dt)$ to Ampere's law makes both a flat disk pierced by the wire ($I_c$) and a bulging surface through the air gap ($I_d = I_c$) yield the same $\oint \mathbf{B}\cdot d\mathbf{l} = \mu_0 I_c$. Coupled with Faraday's law in vacuum, it predicts self-propagating EM waves at speed $c = 1/\sqrt{\mu_0 \varepsilon_0}$.

> [!question]- MEC8. How are $\mathbf{E}$, $\mathbf{B}$, and $\mathbf{S}$ oriented in a vacuum plane EM wave, and why does a perfect mirror experience twice the radiation pressure of a perfect absorber?
> $\mathbf{E}$, $\mathbf{B}$, and $\mathbf{S}$ are mutually perpendicular with $\mathbf{E}$ and $\mathbf{B}$ oscillating in phase ($E = cB$, direction along $\mathbf{E}\times\mathbf{B}$). Reflection reverses wave momentum ($\Delta p = 2 p_{\text{inc}}$), doubling the pressure from $I/c$ to $2I/c$.
