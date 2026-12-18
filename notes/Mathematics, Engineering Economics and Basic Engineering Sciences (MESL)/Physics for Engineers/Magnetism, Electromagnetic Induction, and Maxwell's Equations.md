---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Magnetism, electromagnetism & EM waves"
subtopic:
  - "Magnetic fields, Faraday's law & inductance"
  - "Maxwell's equations & EM waves"
concepts:
  - "Magnetic fields and Lorentz force"
  - "Cyclotron motion and Hall effect"
  - "Magnetic torque and dipole moment"
  - "Biot-Savart law and Ampere's law"
  - "Faraday's law, Lenz's law, and motional emf"
  - "Self-inductance, mutual inductance, and RL/LC/RLC circuits"
  - "Displacement current and Maxwell's equations"
  - "Electromagnetic waves, Poynting vector, and radiation pressure"
board-subject: MESL
status: unread
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. I (23rd ed.), Ch. 6 (pp. 257-272), Ch. 7 (pp. 297-312), Ch. 8 (pp. 317-325), Ch. 22 (pp. 823-826)"
  - "Young & Freedman, University Physics (15th ed.), Ch. 27-32 (CHED CMO No. 97, Series of 2017, Physics for Engineers)"
tags:
  - physics-for-engineers
  - magnetism
  - electromagnetic-induction
  - inductance
  - maxwells-equations
  - electromagnetic-waves
  - reading-pack
needs:
  - "[[Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics]]"
---

# Magnetism, Electromagnetic Induction, and Maxwell's Equations

> [!abstract] Overview
> - **Section 1 (Magnetic Fields and Forces):** Lorentz force, zero magnetic work, Gauss's law for magnetism, cyclotron orbits, velocity selectors, the Hall effect, force on current-carrying conductors, and torque on magnetic dipoles (Worked Example 1).
> - **Section 2 (Sources of Magnetic Field):** Biot-Savart law for straight wires and circular loops, force between parallel busbars, Ampere's law for cylindrical conductors, solenoids, and toroids, and magnetic behavior of materials (Worked Example 2).
> - **Section 3 (Electromagnetic Induction):** Faraday's law, Lenz's law as energy conservation, motional emf on sliding rails and rotating bars, AC generator waveforms, non-conservative induced electric fields, and eddy currents (Worked Example 3).
> - **Section 4 (Inductance, Energy, and Transients):** Self-inductance, mutual inductance, magnetic energy density, first-order RL current growth and decay, and LC/RLC oscillations mapped to mechanical SHM (Worked Example 4).
> - **Section 5 (Displacement Current and Maxwell's Equations):** Resolving the charging-capacitor paradox with Maxwell's displacement current and unifying electricity and magnetism into Maxwell's four integral and differential equations (Worked Example 5).
> - **Section 6 (Electromagnetic Waves and Energy Transport):** Deriving the vacuum wave speed $c = 1/\sqrt{\mu_0 \varepsilon_0}$, transverse field relations ($E = cB$), the Poynting vector, wave intensity, and radiation pressure (Worked Example 6).
> - **Section 7 and Appendices:** Seven folded self-checks, the **Board-Exam Solving Guide (Under 3 Minutes)**, Formula Sheet (Appendix A), Board Traps (Appendix B), and Source Index (Appendix C).

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume I: Basic Electrical Engineering* (S. Chand, 23rd ed.), Chapters 6, 7, 8, and 22 (cited as Theraja Ch. n, pp. x-y); and standard calculus-based engineering physics following CHED CMO No. 97, Series of 2017, aligned with Young & Freedman, *University Physics*, Chapters 27 through 32 (cited as University Physics Ch. n).

**How to read this pack.** Sections 1 and 2 establish magnetostatics: how magnetic fields push on moving charges and how steady currents generate magnetic fields. Sections 3 and 4 introduce time-varying magnetic fields, induced electromotive force, inductance, and transient energy storage. Sections 5 and 6 complete classical electromagnetism by adding displacement current, uniting the four Maxwell equations, and deriving electromagnetic wave propagation. Work through the six worked examples in order because each later section builds on the field geometry and energy relations established earlier.

**Assumed background.** Electric fields, electric flux, Gauss's law, electric potential, capacitance, and steady DC current from [[Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics]]; vector cross products from [[Vectors and Kinematics]]; circular dynamics from [[Newton's Laws of Motion and Particle Dynamics]]; work and power from [[Work, Energy, Power, and Linear Momentum]]; and damped harmonic oscillation and mechanical waves from [[Oscillations, Mechanical Waves, and Sound]]. Applied circuit analysis and magnetic circuits continue in [[Electrical fundamentals & circuits]], rotating machines continue in [[DC & AC machinery]], and wave optics continues in [[Geometric and Physical Optics, Wave Interference, and Modern Physics]].

## 1. Magnetic fields, Lorentz force, and charged-particle motion

In electrostatics, a stationary charge $q$ experiences a force $\mathbf{F}_E = q\mathbf{E}$ along the electric field line. Magnetism behaves differently: a stationary charge placed near even the strongest magnet feels zero magnetic force. A magnetic force appears only when a charge moves across a magnetic field $\mathbf{B}$, and that force pushes strictly sideways (perpendicular to both velocity $\mathbf{v}$ and field $\mathbf{B}$). Because every electric motor, mass spectrometer, and Hall-effect speed sensor relies on this sideways deflection, the cross product $\mathbf{v} \times \mathbf{B}$ is the foundation of magnetic mechanics *(University Physics Ch. 27)*.

> [!tip] Quick fact
> - **SI unit of magnetic field $B$:** the **tesla** ($\text{T}$), where $1\ \text{T} = 1\ \text{N}/(\text{A}\cdot\text{m}) = 1\ \text{Wb/m}^2$. Older sources also use the **gauss** ($\text{G}$): $1\ \text{T} = 10^4\ \text{G}$.
> - **Zero magnetic work:** Because $\mathbf{F}_B \perp \mathbf{v}$ at every instant, a static magnetic field changes a particle's direction of motion without changing its speed or kinetic energy ($W_B = 0$).
> - **No magnetic monopoles:** Magnetic field lines always form closed loops and never intersect; net magnetic flux through any closed surface is zero ($\oint \mathbf{B}\cdot d\mathbf{A} = 0$).

### 1.1 The Lorentz force and Gauss's law for magnetism

When both an electric field $\mathbf{E}$ and a magnetic field $\mathbf{B}$ occupy the same region, a point charge $q$ moving with velocity $\mathbf{v}$ experiences the combined **Lorentz force** *(University Physics Ch. 27)*:

> [!info] Lorentz force law
> The **Lorentz force** is the total electromagnetic force acting on a point charge $q$ moving at velocity $\mathbf{v}$ through combined electric and magnetic fields $\mathbf{E}$ and $\mathbf{B}$.
>
> Formula: $\mathbf{F} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$, with magnetic magnitude $F_B = |q| v B \sin\phi$
>
> Units: $\mathbf{F}$ in newtons ($\text{N}$), $q$ in coulombs ($\text{C}$), $v$ in $\text{m/s}$, $B$ in teslas ($\text{T}$); $\phi$ is the angle between $\mathbf{v}$ and $\mathbf{B}$.
>
> *(University Physics Ch. 27)*

The direction of $\mathbf{v} \times \mathbf{B}$ follows the right-hand rule: point the fingers along $\mathbf{v}$, curl toward $\mathbf{B}$, and the thumb points along $\mathbf{v} \times \mathbf{B}$. For a **negative charge** (such as an electron, $q = -e$), the magnetic force points in the **exact opposite direction** of $\mathbf{v} \times \mathbf{B}$. If a charge moves parallel or antiparallel to $\mathbf{B}$ ($\phi = 0^\circ$ or $180^\circ$), then $F_B = 0$.

Just as electric flux counts electric field lines piercing a surface, **magnetic flux** $\Phi_B$ counts magnetic field lines piercing a surface area $\mathbf{A}$:

$$\Phi_B = \int \mathbf{B} \cdot d\mathbf{A} = B A \cos\theta \quad (\text{uniform } \mathbf{B}, \text{ flat area } A)$$

where $\theta$ is the angle between $\mathbf{B}$ and the **area normal vector** $\hat{\mathbf{n}}$ (not the plane of the surface). Magnetic flux is measured in **webers** ($\text{Wb}$), with $1\ \text{Wb} = 1\ \text{T}\cdot\text{m}^2$. Because isolated north or south poles do not exist, every magnetic field line that enters a closed volume must also leave it. That physical fact gives **Gauss's law for magnetism** *(Theraja Ch. 6, pp. 258-261; University Physics Ch. 27)*:

$$\oint \mathbf{B} \cdot d\mathbf{A} = 0$$

### 1.2 Cyclotron motion, velocity selectors, and the Hall effect

When a particle of mass $m$ and charge $q$ enters a uniform magnetic field $\mathbf{B}$ with velocity $\mathbf{v}$ perpendicular to $\mathbf{B}$, the magnetic force has constant magnitude $|q|vB$ and stays perpendicular to $\mathbf{v}$. That is the exact kinematic condition for uniform circular motion from [[Newton's Laws of Motion and Particle Dynamics]]. Setting the magnetic force equal to centripetal force gives the **cyclotron radius** $r$ and **cyclotron frequency** $f$:

$$|q| v B = \frac{m v^2}{r} \implies r = \frac{m v}{|q| B}, \qquad \omega = \frac{v}{r} = \frac{|q| B}{m}, \qquad f = \frac{\omega}{2\pi} = \frac{|q| B}{2\pi m}$$

Notice a key property: the cyclotron frequency $f$ and period $T = 1/f$ are **independent of particle speed $v$ and orbit radius $r$** (at non-relativistic speeds). Faster particles trace proportionally larger circles in the exact same time. If $\mathbf{v}$ has a component $v_\parallel$ along $\mathbf{B}$ and $v_\perp$ perpendicular to $\mathbf{B}$, the particle follows a **helix** of radius $r = m v_\perp / (|q|B)$ and pitch $p = v_\parallel T$ *(University Physics Ch. 27)*.

In a **velocity selector**, crossed uniform $\mathbf{E}$ and $\mathbf{B}$ fields ($\mathbf{E} \perp \mathbf{B}$) exert opposing forces on a beam entering perpendicular to both. Only particles satisfying $qE = qvB$ travel straight through without deflection:

$$v = \frac{E}{B}$$

In a **mass spectrometer**, ions leaving a velocity selector enter a uniform magnetic field $B_2$ and strike a detector after half a circular orbit (diameter $D = 2r$). This geometry separates isotopes by their mass-to-charge ratio $m/|q| = r B_2 / v$.

The same sideways magnetic deflection inside a flat conducting strip carrying current $I$ creates the **Hall effect**. Charge carriers drifting at velocity $v_d$ are pushed toward one edge of the strip until the transverse **Hall electric field** $E_H = v_d B$ balances the magnetic force. Across a strip of width $w$ and thickness $t$ with mobile carrier density $n$, the measured **Hall voltage** is *(University Physics Ch. 27)*:

$$V_H = E_H w = v_d B w = \frac{I B}{n |q| t}$$

The sign of $V_H$ reveals whether the charge carriers are negative (electrons in metals and n-type semiconductors) or positive (holes in p-type semiconductors), and the linear proportionality $V_H \propto B$ makes Hall-effect probes standard non-contact sensors for gear-tooth tachometers and brushless DC motor rotors.

### 1.3 Force on a current-carrying wire and torque on a current loop

A wire of length $L$ carrying steady current $I$ contains moving charges whose collective drift produces a macroscopic magnetic force. Summing $q\mathbf{v}_d \times \mathbf{B}$ over all mobile carriers in the segment yields *(Theraja Ch. 6, pp. 262-264; University Physics Ch. 27)*:

$$\mathbf{F} = I \mathbf{L} \times \mathbf{B}, \qquad F = I L B \sin\phi$$

where $\mathbf{L}$ points in the direction of conventional current $I$. For a curved wire in a non-uniform field, integrate $d\mathbf{F} = I\, d\mathbf{l} \times \mathbf{B}$. A closed current loop in a **uniform** magnetic field always experiences **zero net translational force** ($\oint d\mathbf{l} = \mathbf{0}$), yet the opposite forces on opposite sides form a **force couple** that twists the loop.

For a flat coil of $N$ turns and area $A$ carrying current $I$, define the **magnetic dipole moment** $\boldsymbol{\mu} = N I A \hat{\mathbf{n}}$ (units: $\text{A}\cdot\text{m}^2$ or $\text{J/T}$), where $\hat{\mathbf{n}}$ is the unit normal found by curling the right-hand fingers along the current. In a uniform field $\mathbf{B}$, the torque $\boldsymbol{\tau}$ and magnetic potential energy $U$ are *(University Physics Ch. 27)*:

$$\boldsymbol{\tau} = \boldsymbol{\mu} \times \mathbf{B}, \qquad \tau = N I A B \sin\theta, \qquad U = -\boldsymbol{\mu} \cdot \mathbf{B} = -\mu B \cos\theta$$

Here $\theta$ is the angle between the normal $\boldsymbol{\mu}$ and $\mathbf{B}$. Torque is maximum ($\tau_{\max} = NIAB$) when the coil plane lies **parallel** to $\mathbf{B}$ ($\theta = 90^\circ$), and torque is zero when the coil plane lies **perpendicular** to $\mathbf{B}$ ($\theta = 0^\circ$, stable equilibrium, minimum $U = -\mu B$). This magnetic couple is the exact torque-producing mechanism of DC motor armatures analyzed in [[DC & AC machinery]].

![[phys2-9-01-lorentz-cyclotron-loop.webp|480]]
*Figure 1: (a) Circular cyclotron trajectory of a positive charge in a uniform magnetic field directed into the page; (b) side view of a current-carrying coil in a uniform magnetic field showing the force couple and magnetic dipole moment $\boldsymbol{\mu}$. (University Physics Ch. 27)*

> [!example] Worked Example 1. Mass spectrometer orbit and motor coil torque
> **(a)** Singly ionized carbon-12 ions ($q = +e = 1.602 \times 10^{-19}\ \text{C}$, $m = 12\ \text{u} = 1.993 \times 10^{-26}\ \text{kg}$) pass undeflected through a velocity selector with $E = 1.50 \times 10^4\ \text{V/m}$ and $B_1 = 0.050\ \text{T}$, then enter a uniform spectrometer field $B_2 = 0.250\ \text{T}$ perpendicular to their velocity. Find the selected speed $v$, the circular orbit radius $r$, and the cyclotron frequency $f$.
> **(b)** A rectangular motor coil has $N = 80\ \text{turns}$, dimensions $0.12\ \text{m} \times 0.08\ \text{m}$, and carries $I = 4.5\ \text{A}$ in a uniform field $B = 0.60\ \text{T}$. When the plane of the coil makes an angle of $30^\circ$ with $\mathbf{B}$, find the magnetic dipole moment $\mu$, the torque $\tau$, and the potential energy $U$.
> *(University Physics Ch. 27)*
>
> **Basis:** Non-relativistic ion motion ($v \ll c$); uniform fields; plane angle $30^\circ$ to $\mathbf{B}$ gives normal angle $\theta = 90^\circ - 30^\circ = 60^\circ$.
>
> **(a) Velocity selector and cyclotron parameters**
> $$v = \frac{E}{B_1} = \frac{1.50 \times 10^4\ \text{V/m}}{0.050\ \text{T}} = 3.00 \times 10^5\ \text{m/s}$$
> $$r = \frac{m v}{|q| B_2} = \frac{(1.993 \times 10^{-26}\ \text{kg})(3.00 \times 10^5\ \text{m/s})}{(1.602 \times 10^{-19}\ \text{C})(0.250\ \text{T})} = 0.1492\ \text{m} = 14.92\ \text{cm}$$
> $$f = \frac{|q| B_2}{2\pi m} = \frac{(1.602 \times 10^{-19}\ \text{C})(0.250\ \text{T})}{2\pi (1.993 \times 10^{-26}\ \text{kg})} = 3.199 \times 10^5\ \text{Hz} = 319.9\ \text{kHz}$$
>
> **(b) Coil dipole moment, torque, and potential energy**
> $$A = (0.12\ \text{m})(0.08\ \text{m}) = 0.0096\ \text{m}^2$$
> $$\mu = N I A = (80)(4.5\ \text{A})(0.0096\ \text{m}^2) = 3.456\ \text{A}\cdot\text{m}^2$$
> $$\tau = \mu B \sin\theta = (3.456\ \text{A}\cdot\text{m}^2)(0.60\ \text{T})\sin 60^\circ = 1.796\ \text{N}\cdot\text{m}$$
> $$U = -\mu B \cos\theta = -(3.456\ \text{A}\cdot\text{m}^2)(0.60\ \text{T})\cos 60^\circ = -1.037\ \text{J}$$
>
> > [!success] Answer
> > (a) $v = 3.00 \times 10^5\ \text{m/s}$, $r = 14.92\ \text{cm}$, $f = 319.9\ \text{kHz}$; (b) $\mu = 3.456\ \text{A}\cdot\text{m}^2$, $\tau = 1.796\ \text{N}\cdot\text{m}$, $U = -1.037\ \text{J}$.

## 2. Sources of magnetic field: Biot-Savart law and Ampere's law

Electric fields originate on electric charges; magnetic fields originate on **moving charges** (electric currents). Hans Christian Oersted demonstrated in 1820 that a steady current in a straight wire deflects a compass needle into circles centered on the wire. Two complementary laws compute the magnetic field created by any steady current distribution: the **Biot-Savart law** (direct integration over current elements, analogous to Coulomb's law) and **Ampere's law** (line integration around closed loops, analogous to Gauss's law) *(University Physics Ch. 28)*.

> [!tip] Quick fact
> - **Permeability of free space:** $\mu_0 = 4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A}$ (or $\text{H/m}$), so $\frac{\mu_0}{2\pi} = 2 \times 10^{-7}\ \text{T}\cdot\text{m/A}$.
> - **Parallel currents attract; antiparallel currents repel:** Two long parallel wires carrying $I_1$ and $I_2$ separated by $d$ exert a force per unit length $F/L = \frac{\mu_0 I_1 I_2}{2\pi d}$.
> - **Ideal solenoid interior field:** $B = \mu_0 n I$, where $n = N/\ell$ is the turn density ($\text{turns/m}$), uniform inside and independent of cross-sectional radius.

### 2.1 The Biot-Savart law and standard current geometries

A tiny wire element $d\mathbf{l}$ carrying steady current $I$ creates a differential magnetic field $d\mathbf{B}$ at a point located by displacement vector $\mathbf{r}$ (unit vector $\hat{\mathbf{r}} = \mathbf{r}/r$) from the element *(University Physics Ch. 28)*:

> [!info] Biot-Savart law
> The **Biot-Savart law** gives the magnetic field contribution $d\mathbf{B}$ produced by a steady current element $I\,d\mathbf{l}$ at distance $r$.
>
> Formula: $d\mathbf{B} = \dfrac{\mu_0}{4\pi} \dfrac{I\, d\mathbf{l} \times \hat{\mathbf{r}}}{r^2}$
>
> Constants: $\dfrac{\mu_0}{4\pi} = 10^{-7}\ \text{T}\cdot\text{m/A}$
>
> *(University Physics Ch. 28)*

Integrating the Biot-Savart law yields the core magnetostatic geometries tested on engineering exams *(University Physics Ch. 28)*:

| Geometry | Field Formula ($B$) | Notes / Domain |
|---|---|---|
| Long straight wire at distance $r$ | $B = \dfrac{\mu_0 I}{2\pi r}$ | Circular field lines (right-hand grip rule) |
| Circular arc of angle $\alpha$ (rad), radius $R$ | $B = \dfrac{\mu_0 I \alpha}{4\pi R}$ | At center of curvature |
| Full circular loop ($N$ turns), at center | $B = \dfrac{\mu_0 N I}{2 R}$ | Set $\alpha = 2\pi$ in arc formula |
| Circular loop ($N$ turns), on axis at $x$ | $B = \dfrac{\mu_0 N I R^2}{2(R^2 + x^2)^{3/2}}$ | Reduces to $\mu_0 NI/(2R)$ at $x = 0$ |

*Table 2.1: Standard magnetic field formulas derived from the Biot-Savart law. (University Physics Ch. 28)*

When two long parallel conductors separated by center-to-center distance $d$ carry steady currents $I_1$ and $I_2$, wire 1 produces a field $B_1 = \mu_0 I_1 / (2\pi d)$ at wire 2, which then feels a Lorentz force $F = I_2 L B_1$:

$$\frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d}$$

Applying the right-hand rule shows that **currents in the same direction attract** while **currents in opposite directions repel** (opposite to like/unlike static charges). In industrial switchgear and transformer substations, short-circuit fault currents of tens of kiloamperes generate large electromagnetic forces between parallel busbars that require mechanical bracing *(Theraja Ch. 6, pp. 263-265; University Physics Ch. 28)*.

### 2.2 Ampere's law: cylindrical wires, solenoids, and toroids

Whenever a current distribution possesses high symmetry (infinite cylinder, infinite sheet, long solenoid, or toroid), **Ampere's law** extracts $B$ in two lines without vector integration *(University Physics Ch. 28)*:

> [!info] Ampere's law (magnetostatic form)
> **Ampere's law** states that the line integral of the magnetic field $\mathbf{B}$ around any closed Amperian path equals $\mu_0$ times the net steady current $I_{\text{enc}}$ piercing the surface bounded by the path.
>
> Formula: $\oint \mathbf{B} \cdot d\mathbf{l} = \mu_0 I_{\text{enc}}$
>
> *(University Physics Ch. 28)*

Three symmetry results from Ampere's law appear repeatedly in engineering problems:

1. **Solid cylindrical conductor of radius $R$ carrying uniform current $I$:** Outside the wire ($r \ge R$), the enclosed current is $I_{\text{enc}} = I$, so $B = \frac{\mu_0 I}{2\pi r}$ (falling as $1/r$). Inside the wire ($r \le R$), the enclosed current scales with area as $I_{\text{enc}} = I(r^2 / R^2)$, giving $B(2\pi r) = \mu_0 I (r^2 / R^2)$, so $B = \frac{\mu_0 I r}{2\pi R^2}$ (rising linearly from zero at the center to a peak at the surface $r = R$).
2. **Long ideal solenoid ($N$ turns over length $\ell$, turn density $n = N/\ell$):** Choosing a rectangular Amperian loop with one side of length $L_{\text{loop}}$ inside the solenoid along its axis and the opposite side outside (where $B \approx 0$) encloses $n L_{\text{loop}}$ turns, yielding $B L_{\text{loop}} = \mu_0 (n L_{\text{loop}} I)$, or:
   $$B = \mu_0 n I = \frac{\mu_0 N I}{\ell}$$
3. **Toroid ($N$ turns wound tightly around a donut-shaped core):** Inside the core at radius $r$ from the center of symmetry, a circular Amperian path of circumference $2\pi r$ encloses all $N$ turns, so $B = \frac{\mu_0 N I}{2\pi r}$. Outside the winding (both in the central hole and beyond the outer radius), $I_{\text{enc}} = 0$, so $B = 0$.

### 2.3 Magnetic properties of matter

When a material fills the interior of a solenoid or toroid, atomic orbital and spin magnetic dipoles respond to the applied magnetizing force $H = n I$. The total flux density becomes $B = \mu_0(H + M) = \mu_0 \mu_r H$, where $M$ is the magnetization, $\chi_m = M/H$ is the magnetic susceptibility, and $\mu_r = 1 + \chi_m$ is the **relative permeability** *(Theraja Ch. 6, pp. 260-262; Ch. 8, pp. 317-325; University Physics Ch. 28)*:

- **Diamagnetic materials** (copper, bismuth, water): $\chi_m$ is small and negative ($\sim -10^{-5}$), so $\mu_r$ is slightly less than $1$. They weakly oppose an applied field.
- **Paramagnetic materials** (aluminum, oxygen, platinum): $\chi_m$ is small and positive ($\sim +10^{-5}$ to $+10^{-3}$), so $\mu_r$ is slightly greater than $1$. Their atomic dipoles align weakly with $\mathbf{B}$ and follow Curie's law ($\chi_m \propto 1/T$).
- **Ferromagnetic materials** (iron, silicon steel, nickel, cobalt): adjacent atomic spins lock into aligned microscopic **magnetic domains**, producing $\mu_r \gg 1$ (hundreds to tens of thousands) and nonlinear **hysteresis** (retentivity $B_r$ and coercivity $H_c$). Above the **Curie temperature** $T_C$ ($770^\circ\text{C}$ for pure iron), thermal agitation destroys domain alignment and the material reverts to paramagnetism. Detailed magnetic circuit calculations and hysteresis loss formulas are developed in [[Electrical fundamentals & circuits]].

![[phys2-9-02-biot-savart-ampere.webp|480]]
*Figure 2: (a) Magnetic field magnitude $B(r)$ inside and outside a solid cylindrical conductor of radius $R$; (b) attractive force between parallel current-carrying busbars and the Amperian loop geometry of an ideal solenoid. (Theraja Ch. 6, pp. 263-265; University Physics Ch. 28)*

> [!example] Worked Example 2. Parallel busbar forces and solenoid field
> **(a)** Two long parallel copper busbars in a substation are separated by $d = 0.080\ \text{m}$ and carry steady DC currents $I_1 = 150\ \text{A}$ and $I_2 = 220\ \text{A}$ in the **same direction**. Find the magnetic field $B_1$ created by busbar 1 at the location of busbar 2, the net magnetic field $B_{\text{mid}}$ midway between them, and the total magnetic force on a $L = 2.50\ \text{m}$ span of busbar 2.
> **(b)** An air-core solenoid of length $\ell = 0.40\ \text{m}$ has $N = 1{,}200\ \text{turns}$ and carries $I = 3.5\ \text{A}$. Find the interior magnetic field $B_{\text{sol}}$.
> *(Theraja Ch. 6, pp. 263-265; University Physics Ch. 28)*
>
> **Basis:** Long-conductor approximation ($L \gg d$); air permeability $\mu_r \approx 1$; $\mu_0 = 4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A}$.
>
> **(a) Busbar magnetic fields and force**
> $$B_1 = \frac{\mu_0 I_1}{2\pi d} = \frac{(4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A})(150\ \text{A})}{2\pi (0.080\ \text{m})} = 3.750 \times 10^{-4}\ \text{T} = 0.3750\ \text{mT}$$
> At the midpoint ($r = d/2 = 0.040\ \text{m}$), right-hand grip rules show $\mathbf{B}_1$ and $\mathbf{B}_2$ point in **opposite** directions, so the fields subtract:
> $$B_{\text{mid},1} = \frac{(2 \times 10^{-7}\ \text{T}\cdot\text{m/A})(150\ \text{A})}{0.040\ \text{m}} = 0.7500\ \text{mT}$$
> $$B_{\text{mid},2} = \frac{(2 \times 10^{-7}\ \text{T}\cdot\text{m/A})(220\ \text{A})}{0.040\ \text{m}} = 1.1000\ \text{mT}$$
> $$B_{\text{mid}} = |B_{\text{mid},2} - B_{\text{mid},1}| = 1.1000\ \text{mT} - 0.7500\ \text{mT} = 0.3500\ \text{mT}$$
> $$\frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d} = \frac{(2 \times 10^{-7}\ \text{T}\cdot\text{m/A})(150\ \text{A})(220\ \text{A})}{0.080\ \text{m}} = 0.08250\ \text{N/m}$$
> $$F = \left(\frac{F}{L}\right) L = (0.08250\ \text{N/m})(2.50\ \text{m}) = 0.2062\ \text{N}\ \text{(attractive, toward busbar 1)}$$
>
> **(b) Ideal solenoid field**
> $$n = \frac{N}{\ell} = \frac{1{,}200\ \text{turns}}{0.40\ \text{m}} = 3{,}000\ \text{turns/m}$$
> $$B_{\text{sol}} = \mu_0 n I = (4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A})(3{,}000\ \text{m}^{-1})(3.5\ \text{A}) = 0.01319\ \text{T} = 13.19\ \text{mT}$$
>
> > [!success] Answer
> > (a) $B_1 = 0.3750\ \text{mT}$, $B_{\text{mid}} = 0.3500\ \text{mT}$, $F = 0.2062\ \text{N}$ (attractive); (b) $B_{\text{sol}} = 13.19\ \text{mT}$.

## 3. Electromagnetic induction: Faraday's law, Lenz's law, and motional emf

Holding a powerful magnet motionless inside a copper coil produces zero current. Move the magnet, change the coil area, or rotate the coil, and a current immediately flows. Michael Faraday discovered in 1831 that nature responds not to the presence of magnetic flux $\Phi_B$, but to its **rate of change** $d\Phi_B/dt$. Because $\Phi_B = B A \cos\theta$, there are exactly three physical ways to induce an electromotive force (emf): change the field magnitude $B(t)$ (transformers), change the loop area $A(t)$ (sliding rails), or change the orientation angle $\theta(t)$ (rotating generators) *(Theraja Ch. 7, pp. 297-303; University Physics Ch. 29)*.

> [!tip] Quick fact
> - **Faraday's law:** $\mathcal{E} = -N \frac{d\Phi_B}{dt}$. The induced emf depends strictly on how **fast** flux changes; a large static flux $\Phi_B$ induces zero emf.
> - **Lenz's law is conservation of energy:** Induced current always produces a magnetic field that **opposes the change** in flux (not the flux itself).
> - **Motional emf:** A straight conductor of length $L$ moving at speed $v$ perpendicular to $\mathbf{B}$ develops $|\mathcal{E}| = B L v$. A rod pivoted at one end rotating at $\omega$ in uniform $\mathbf{B}$ develops $|\mathcal{E}| = \frac{1}{2} B \omega L^2$.

### 3.1 Faraday's law and Lenz's law

> [!info] Faraday's law of electromagnetic induction
> **Faraday's law** states that the electromotive force $\mathcal{E}$ induced in a closed conducting circuit of $N$ tightly wound turns equals the negative time rate of change of the magnetic flux $\Phi_B$ through a single turn.
>
> Formula: $\mathcal{E} = -N \dfrac{d\Phi_B}{dt}$
>
> Units: $\mathcal{E}$ in volts ($\text{V} = \text{Wb/s}$), $\Phi_B$ in webers ($\text{Wb}$), $t$ in seconds ($\text{s}$).
>
> *(Theraja Ch. 7, pp. 298-303; University Physics Ch. 29)*

The minus sign in Faraday's law is **Lenz's law**: the induced current flows in whichever direction generates an induced magnetic field $\mathbf{B}_{\text{ind}}$ opposing the **change** $\Delta \Phi_B$. If the external flux into a loop is increasing, $\mathbf{B}_{\text{ind}}$ points out of the loop to fight the rise; if the external flux into the loop is decreasing, $\mathbf{B}_{\text{ind}}$ points into the loop to fight the drop. If the minus sign were reversed, a slight nudge on a magnet toward a coil would create an attractive force that pulled the magnet in faster, generating ever more electrical energy and kinetic energy from nothing and violating conservation of energy *(University Physics Ch. 29)*.

### 3.2 Motional emf, power balance, and AC generators

Consider a straight conducting rod of length $L$ sliding rightward at constant speed $v$ across frictionless U-shaped conducting rails closed by a resistor $R$, immersed in a uniform magnetic field $\mathbf{B}$ directed into the page. As the rod advances by $dx = v\,dt$, the loop area grows at $dA/dt = L v$, so Faraday's law gives the **motional emf**:

$$|\mathcal{E}| = \frac{d(B A)}{dt} = B L v$$

The same formula follows directly from the Lorentz force: free charges inside the moving rod experience $\mathbf{v} \times \mathbf{B}$ along the rod, separating positive and negative charge to the ends until the electrostatic field balances the magnetic push ($E = vB$, so $\Delta V = EL = BLv$). When the loop is closed through resistance $R$, induced current $I = BLv/R$ flows counterclockwise (producing outward $\mathbf{B}_{\text{ind}}$ to oppose the growing inward flux). That current inside $\mathbf{B}$ feels a retarding magnetic force $F_B = I L B = \frac{B^2 L^2 v}{R}$ opposing $\mathbf{v}$. To maintain constant speed $v$, an external agent must supply mechanical power equal to the electrical heat dissipated in $R$ *(University Physics Ch. 29)*:

$$P_{\text{mech}} = F_{\text{ext}} v = \frac{B^2 L^2 v^2}{R} = I^2 R = P_{\text{elec}}$$

If a conducting bar of length $L$ instead pivots about one end at angular speed $\omega$ in a plane perpendicular to uniform $\mathbf{B}$, each element $dr$ at radius $r$ moves at local speed $v(r) = \omega r$. Integrating $d\mathcal{E} = B (\omega r)\,dr$ from $r = 0$ to $L$ yields:

$$|\mathcal{E}| = \int_0^L B \omega r\, dr = \frac{1}{2} B \omega L^2$$

In an **AC generator**, a coil of $N$ turns and area $A$ rotates at constant angular velocity $\omega = 2\pi f$ inside a uniform magnetic field $B$. The flux varies as $\Phi_B(t) = B A \cos(\omega t)$, so differentiating gives the sinusoidal emf *(Theraja Ch. 7, pp. 299-301; University Physics Ch. 29)*:

$$\mathcal{E}(t) = -N \frac{d}{dt}\big[B A \cos(\omega t)\big] = N B A \omega \sin(\omega t) = \mathcal{E}_{\max} \sin(\omega t), \qquad \mathcal{E}_{\max} = N B A \omega$$

Notice the $90^\circ$ phase shift: induced emf reaches its **maximum** magnitude at the exact instant the flux passes through **zero** (when the coil plane is parallel to $\mathbf{B}$ and the flux slope $d\Phi_B/dt$ is steepest).

### 3.3 Induced electric fields and eddy currents

When a stationary conducting loop sits inside a changing magnetic field $B(t)$, the charges are initially at rest ($v = 0$), so magnetic force $q\mathbf{v} \times \mathbf{B}$ cannot start the current. Instead, the changing magnetic flux induces a circular, **non-conservative electric field** $\mathbf{E}_{\text{ind}}$ in space itself:

$$\oint \mathbf{E} \cdot d\mathbf{l} = -\frac{d\Phi_B}{dt}$$

Unlike electrostatic fields (where $\oint \mathbf{E}\cdot d\mathbf{l} = 0$ and electric potential $V$ is uniquely defined), an induced electric field has closed field lines and a non-zero circulation. As a direct consequence, Kirchhoff's voltage loop rule ($\sum V = 0$) from [[Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics]] applies only when magnetic flux through the loop is constant or lumped explicitly into inductor elements $L\,di/dt$ *(University Physics Ch. 29)*.

When a solid metal block or sheet moves through a non-uniform magnetic field (or sits in an alternating field), induced electric fields drive closed swirling loops of current called **eddy currents**. By Lenz's law, eddy currents create drag forces (useful in magnetic brakes on trains and induction meters) and $I^2R$ core heating (useful in induction furnaces, wasteful in transformers and motors). Transformer and motor iron cores are therefore built from thin **insulated silicon-steel laminations** stacked parallel to the magnetic flux. The insulating layers break up eddy-current paths and cut core losses sharply *(Theraja Ch. 7, p. 302; University Physics Ch. 29)*.

![[phys2-9-03-faraday-motional-emf.webp|480]]
*Figure 3: (a) Motional emf in a conducting rod sliding on U-shaped rails in a uniform magnetic field; (b) 90-degree phase shift between magnetic flux $\Phi_B(t)$ and induced emf $\mathcal{E}(t)$ in a rotating AC generator. (Theraja Ch. 7, pp. 298-301; University Physics Ch. 29)*

> [!example] Worked Example 3. Sliding rail motional emf and AC generator output
> **(a)** A conducting rod of length $L = 0.60\ \text{m}$ slides at constant speed $v = 4.0\ \text{m/s}$ along frictionless rails closed by a $R = 1.2\ \Omega$ resistor in a uniform field $B = 0.50\ \text{T}$ perpendicular to the rails. Find the induced emf $\mathcal{E}$, the induced current $I$, the retarding magnetic force $F_B$, and verify that $P_{\text{mech}} = P_{\text{elec}}$.
> **(b)** An AC generator armature has $N = 250\ \text{turns}$, area $A = 0.015\ \text{m}^2$, and rotates at $1{,}800\ \text{rpm}$ in a uniform field $B = 0.35\ \text{T}$. Find the frequency $f$, angular speed $\omega$, peak induced emf $\mathcal{E}_{\max}$, and rms emf $\mathcal{E}_{\text{rms}}$.
> *(Theraja Ch. 7, pp. 299-302; University Physics Ch. 29)*
>
> **Basis:** Negligible rail and rod resistance; uniform magnetic fields; pure sinusoidal rotation.
>
> **(a) Sliding rod motional emf and power balance**
> $$|\mathcal{E}| = B L v = (0.50\ \text{T})(0.60\ \text{m})(4.0\ \text{m/s}) = 1.200\ \text{V}$$
> $$I = \frac{|\mathcal{E}|}{R} = \frac{1.200\ \text{V}}{1.2\ \Omega} = 1.000\ \text{A}$$
> $$F_B = I L B = (1.000\ \text{A})(0.60\ \text{m})(0.50\ \text{T}) = 0.3000\ \text{N}$$
> $$P_{\text{mech}} = F_B v = (0.3000\ \text{N})(4.0\ \text{m/s}) = 1.200\ \text{W}$$
> $$P_{\text{elec}} = I^2 R = (1.000\ \text{A})^2 (1.2\ \Omega) = 1.200\ \text{W} \quad (\text{exact match})$$
>
> **(b) Rotating AC generator**
> $$f = \frac{1{,}800\ \text{rev/min}}{60\ \text{s/min}} = 30.00\ \text{Hz}$$
> $$\omega = 2\pi f = 2\pi (30.00\ \text{Hz}) = 188.50\ \text{rad/s}$$
> $$\mathcal{E}_{\max} = N B A \omega = (250)(0.35\ \text{T})(0.015\ \text{m}^2)(188.50\ \text{rad/s}) = 247.4\ \text{V}$$
> $$\mathcal{E}_{\text{rms}} = \frac{\mathcal{E}_{\max}}{\sqrt{2}} = \frac{247.4\ \text{V}}{\sqrt{2}} = 174.9\ \text{V}$$
>
> > [!success] Answer
> > (a) $|\mathcal{E}| = 1.200\ \text{V}$, $I = 1.000\ \text{A}$, $F_B = 0.3000\ \text{N}$, $P_{\text{mech}} = P_{\text{elec}} = 1.200\ \text{W}$; (b) $f = 30.00\ \text{Hz}$, $\omega = 188.50\ \text{rad/s}$, $\mathcal{E}_{\max} = 247.4\ \text{V}$, $\mathcal{E}_{\text{rms}} = 174.9\ \text{V}$.

## 4. Inductance, magnetic energy, and RL/LC/RLC circuits

Just as mass $m$ opposes changes in a body's velocity, **inductance** $L$ opposes changes in a circuit's electric current. Any coil carrying a changing current $i(t)$ generates a changing magnetic flux through its own turns, which by Faraday's law induces a **self-induced back-emf** opposing the current change. That electrical inertia governs switchgear arcing, inductive transients, tuned radio oscillators, and transformer coupling *(Theraja Ch. 7, pp. 304-312; Ch. 22, pp. 823-826; University Physics Ch. 30)*.

> [!tip] Quick fact
> - **SI unit of inductance:** the **henry** ($\text{H}$), where $1\ \text{H} = 1\ \text{Wb/A} = 1\ \text{V}\cdot\text{s/A}$.
> - **Solenoid self-inductance:** $L = \frac{\mu_0 \mu_r N^2 A}{\ell} = \mu_0 \mu_r n^2 A \ell$ (depends strictly on geometry and core permeability, never on current).
> - **Magnetic energy density:** $u_B = \frac{B^2}{2\mu_0}$ (in vacuum/air), directly paired with electrostatic energy density $u_E = \frac{1}{2}\varepsilon_0 E^2$.
> - **RL time constant:** $\tau = L/R$ (notice $R$ is in the denominator, opposite to $\tau = RC$).

### 4.1 Self-inductance and mutual inductance

> [!info] Self-inductance ($L$) and mutual inductance ($M$)
> **Self-inductance** $L$ is the ratio of total magnetic flux linkage $N\Phi_B$ in a coil to the current $i$ producing it. **Mutual inductance** $M$ is the ratio of flux linkage in coil 2 caused by current $i_1$ in a neighboring coil 1.
>
> Formula: $L = \dfrac{N\Phi_B}{i}$, $\quad \mathcal{E}_L = -L\dfrac{di}{dt}$, $\quad M = \dfrac{N_2 \Phi_{21}}{i_1} = \dfrac{N_1 \Phi_{12}}{i_2} = k\sqrt{L_1 L_2}$, $\quad \mathcal{E}_2 = -M\dfrac{di_1}{dt}$
>
> Units: $L$ and $M$ in henrys ($\text{H}$); coupling coefficient $k$ is dimensionless ($0 \le k \le 1$).
>
> *(Theraja Ch. 7, pp. 304-311; University Physics Ch. 30)*

For a long solenoid of length $\ell$, cross-sectional area $A$, and $N$ turns (core relative permeability $\mu_r$), substituting $\Phi_B = B A = (\mu_0 \mu_r N i / \ell) A$ into $L = N\Phi_B / i$ gives:

$$L = \frac{\mu_0 \mu_r N^2 A}{\ell}$$

Because $L \propto N^2$, doubling the number of turns on the same core quadruples the inductance. When two coils $L_1$ and $L_2$ are connected in series with magnetic coupling $M$, their equivalent inductance is $L_{\text{eq}} = L_1 + L_2 + 2M$ (**series-aiding**, fluxes add) or $L_{\text{eq}} = L_1 + L_2 - 2M$ (**series-opposing**, fluxes subtract).

### 4.2 Magnetic energy and energy density

Building a current from $0$ to $I$ in an inductor requires work against the back-emf $\mathcal{E}_L = -L\,di/dt$. Integrating the instantaneous power $P = i L (di/dt)$ yields the stored **magnetic potential energy** *(Theraja Ch. 7, p. 311; University Physics Ch. 30)*:

$$U_B = \int_0^I L i\, di = \frac{1}{2} L I^2$$

Substituting $L = \mu_0 n^2 (A\ell)$ and $I = B / (\mu_0 n)$ for an air-core solenoid of interior volume $V = A\ell$ isolates the **magnetic energy density** $u_B$ (energy per unit volume, $\text{J/m}^3$) stored in the magnetic field itself:

$$u_B = \frac{U_B}{A\ell} = \frac{B^2}{2\mu_0} \qquad \left(\text{in linear medium: } u_B = \frac{B^2}{2\mu_0 \mu_r}\right)$$

This result is universal: any region of space containing a magnetic field $\mathbf{B}$ stores energy at density $B^2 / (2\mu_0)$, directly mirroring the electric energy density $u_E = \frac{1}{2}\varepsilon_0 E^2$ from [[Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics]].

### 4.3 First-order RL transients and LC/RLC oscillations

Connecting a DC battery $\mathcal{E}$ to a series $R$-$L$ circuit at $t = 0$ satisfies Kirchhoff's loop equation $\mathcal{E} - iR - L\frac{di}{dt} = 0$. Because inductor current cannot jump instantaneously, an unenergized inductor behaves as an **open circuit** at $t = 0^+$ ($i = 0$) and as a **short circuit** at steady state $t \to \infty$ ($di/dt = 0$, $i = \mathcal{E}/R$). Solving the first-order ODE gives the growth and decay curves with **inductive time constant** $\tau = L/R$ *(Theraja Ch. 22, pp. 823-826; University Physics Ch. 30)*:

$$i_{\text{growth}}(t) = \frac{\mathcal{E}}{R}\left(1 - e^{-t/\tau}\right), \qquad i_{\text{decay}}(t) = I_0 e^{-t/\tau}, \qquad \tau = \frac{L}{R}$$

At $t = \tau$, the current reaches $1 - e^{-1} = 63.2\%$ of its final value (or falls to $36.8\%$ during decay). After $t = 5\tau$, the transient is $99.3\%$ complete.

Connecting a charged capacitor $C$ (initial charge $Q_0$) to an ideal inductor $L$ ($R = 0$) produces an **LC oscillator**. Applying KVL gives $L\frac{d^2 q}{dt^2} + \frac{1}{C} q = 0$, the exact mathematical twin of a frictionless mass-spring oscillator from [[Oscillations, Mechanical Waves, and Sound]]. Energy sloshes back and forth between the capacitor's electric field and the inductor's magnetic field at the natural angular frequency:

$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}, \qquad q(t) = Q_0 \cos(\omega_0 t + \phi)$$

Adding series resistance $R$ introduces Joule damping: $L\ddot{q} + R\dot{q} + \frac{1}{C}q = 0$, with damping rate $\alpha = R/(2L)$ and **critical damping resistance** $R_{\text{crit}} = 2\sqrt{L/C}$. For $R < R_{\text{crit}}$ (underdamped), charge oscillates within an exponential envelope $e^{-(R/2L)t}$ at damped frequency $\omega' = \sqrt{\frac{1}{LC} - \left(\frac{R}{2L}\right)^2}$ *(University Physics Ch. 30)*.

| Mechanical SHM Quantity | Symbol | Electrical RLC Analog | Symbol |
|---|---|---|---|
| Displacement | $x$ ($\text{m}$) | Charge | $q$ ($\text{C}$) |
| Velocity | $v = \dot{x}$ ($\text{m/s}$) | Current | $i = \dot{q}$ ($\text{A}$) |
| Mass (inertia) | $m$ ($\text{kg}$) | Inductance | $L$ ($\text{H}$) |
| Viscous damping | $b$ ($\text{N}\cdot\text{s/m}$) | Resistance | $R$ ($\Omega$) |
| Spring stiffness | $k$ ($\text{N/m}$) | Reciprocal capacitance | $1/C$ ($\text{F}^{-1}$) |
| Kinetic / Potential energy | $\frac{1}{2}mv^2$ / $\frac{1}{2}kx^2$ | Magnetic / Electric energy | $\frac{1}{2}Li^2$ / $\frac{q^2}{2C}$ |

*Table 4.1: Exact mathematical analogy between damped mechanical SHM and series RLC circuits. (University Physics Ch. 30)*

![[phys2-9-04-rl-transient-lc-oscillation.webp|480]]
*Figure 4: (a) First-order RL current growth and decay normalized by time constant $\tau = L/R$; (b) comparison of ideal LC, underdamped RLC, and critically damped RLC charge decay. (Theraja Ch. 22, pp. 823-826; University Physics Ch. 30)*

> [!example] Worked Example 4. Solenoid inductance, RL transient, and RLC damping
> **(a)** An air-core solenoid has $N = 800\ \text{turns}$, length $\ell = 0.32\ \text{m}$, radius $a = 0.025\ \text{m}$, and winding resistance $R = 16\ \Omega$. It is switched onto a $24\ \text{V}$ DC supply at $t = 0$. Find its self-inductance $L$, time constant $\tau$, current at $t = 0.50\ \text{ms}$, steady-state magnetic energy density $u_B$, and total stored magnetic energy $U_B$.
> **(b)** The same inductor $L$ is disconnected from the DC supply and wired in series with a $C = 10\ \mu\text{F}$ capacitor. Find the undamped natural frequency $f_0$ and the critical damping resistance $R_{\text{crit}}$.
> *(Theraja Ch. 7, pp. 304-312; Ch. 22, pp. 823-826; University Physics Ch. 30)*
>
> **Basis:** Long-solenoid uniform-field model; $\mu_r = 1$; $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$.
>
> **(a) Inductance, RL transient, and magnetic energy**
> $$A = \pi a^2 = \pi (0.025\ \text{m})^2 = 1.9635 \times 10^{-3}\ \text{m}^2$$
> $$L = \frac{\mu_0 N^2 A}{\ell} = \frac{(4\pi \times 10^{-7}\ \text{H/m})(800)^2(1.9635 \times 10^{-3}\ \text{m}^2)}{0.32\ \text{m}} = 4.935 \times 10^{-3}\ \text{H} = 4.935\ \text{mH}$$
> $$I_{\text{ss}} = \frac{\mathcal{E}}{R} = \frac{24\ \text{V}}{16\ \Omega} = 1.500\ \text{A}$$
> $$\tau = \frac{L}{R} = \frac{4.935 \times 10^{-3}\ \text{H}}{16\ \Omega} = 3.084 \times 10^{-4}\ \text{s} = 0.3084\ \text{ms}$$
> $$i(0.50\ \text{ms}) = (1.500\ \text{A})\left(1 - e^{-0.50/0.3084}\right) = (1.500\ \text{A})(0.8023) = 1.204\ \text{A}$$
> $$B_{\text{ss}} = \mu_0 \frac{N}{\ell} I_{\text{ss}} = (4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A})\left(\frac{800}{0.32\ \text{m}}\right)(1.500\ \text{A}) = 4.712 \times 10^{-3}\ \text{T}$$
> $$u_B = \frac{B_{\text{ss}}^2}{2\mu_0} = \frac{(4.712 \times 10^{-3}\ \text{T})^2}{2(4\pi \times 10^{-7}\ \text{H/m})} = 8.836\ \text{J/m}^3$$
> $$U_B = \frac{1}{2} L I_{\text{ss}}^2 = \frac{1}{2}(4.935 \times 10^{-3}\ \text{H})(1.500\ \text{A})^2 = 5.552 \times 10^{-3}\ \text{J} = 5.552\ \text{mJ}$$
> *(Sanity check: $u_B (A\ell) = (8.836\ \text{J/m}^3)(1.9635 \times 10^{-3}\ \text{m}^2)(0.32\ \text{m}) = 5.552\ \text{mJ}$.)*
>
> **(b) LC natural frequency and RLC critical resistance**
> $$f_0 = \frac{1}{2\pi\sqrt{L C}} = \frac{1}{2\pi\sqrt{(4.935 \times 10^{-3}\ \text{H})(10 \times 10^{-6}\ \text{F})}} = 716.5\ \text{Hz}$$
> $$R_{\text{crit}} = 2\sqrt{\frac{L}{C}} = 2\sqrt{\frac{4.935 \times 10^{-3}\ \text{H}}{10 \times 10^{-6}\ \text{F}}} = 44.43\ \Omega$$
>
> > [!success] Answer
> > (a) $L = 4.935\ \text{mH}$, $\tau = 0.3084\ \text{ms}$, $i(0.50\ \text{ms}) = 1.204\ \text{A}$, $u_B = 8.836\ \text{J/m}^3$, $U_B = 5.552\ \text{mJ}$; (b) $f_0 = 716.5\ \text{Hz}$, $R_{\text{crit}} = 44.43\ \Omega$.

## 5. Displacement current and Maxwell's equations

Ampere's law $\oint \mathbf{B}\cdot d\mathbf{l} = \mu_0 I_{\text{enc}}$ works for steady currents, yet it breaks down inside a charging capacitor. Draw a circular Amperian loop $C$ around the wire feeding a charging parallel-plate capacitor. A flat disk surface $S_1$ bounded by $C$ is pierced by the wire, so $\oint_C \mathbf{B}\cdot d\mathbf{l} = \mu_0 I_c$. Now stretch a bulging bag surface $S_2$ bounded by the exact same loop $C$ so that $S_2$ passes through the empty gap between the plates. No physical electrons cross the air gap, so $S_2$ gives $\oint_C \mathbf{B}\cdot d\mathbf{l} = 0$. One closed loop cannot yield two different magnetic fields. James Clerk Maxwell resolved this contradiction in 1861 by recognizing that a **changing electric flux** generates a magnetic field in the same way a conduction current does *(University Physics Ch. 29, Ch. 32)*.

> [!tip] Quick fact
> - **Displacement current:** $I_d = \varepsilon_0 \frac{d\Phi_E}{dt}$. In a charging capacitor, $I_d$ across the gap equals the conduction current $I_c$ in the leads ($I_d = I_c$).
> - **Symmetry of induction:** A changing $\mathbf{B}$ induces a curling $\mathbf{E}$ (Faraday's law); a changing $\mathbf{E}$ induces a curling $\mathbf{B}$ (Ampere-Maxwell law).
> - **Maxwell's four equations + Lorentz force** form the complete mathematical foundation of all classical electricity, magnetism, and optics.

### 5.1 Maxwell's displacement current

Between the charging plates of area $A$ carrying charge $q(t)$, the uniform electric field is $E = q / (\varepsilon_0 A)$, so the electric flux through the gap is $\Phi_E = E A = q / \varepsilon_0$. Differentiating both sides with respect to time gives:

$$\varepsilon_0 \frac{d\Phi_E}{dt} = \frac{dq}{dt} = I_c$$

> [!info] Displacement current ($I_d$)
> **Displacement current** is the effective current associated with a time-varying electric flux $\Phi_E$, which is a source of magnetic field even in empty space with no moving charges.
>
> Formula: $I_d = \varepsilon_0 \dfrac{d\Phi_E}{dt} = \varepsilon_0 A \dfrac{dE}{dt}$ (for uniform $\mathbf{E}$ perpendicular to area $A$)
>
> Units: amperes ($\text{A}$), with $\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$.
>
> *(University Physics Ch. 29)*

Adding $I_d$ to the conduction current $I_c$ produces the generalized **Ampere-Maxwell law**:

$$\oint \mathbf{B} \cdot d\mathbf{l} = \mu_0 \left(I_c + \varepsilon_0 \frac{d\Phi_E}{dt}\right)$$

Now both surfaces $S_1$ (pierced by $I_c$) and $S_2$ (pierced by $I_d = I_c$) yield the exact same line integral $\mu_0 I_c$. Inside the circular capacitor gap of radius $R$ at radial distance $r \le R$, the enclosed displacement current scales with area as $I_{d,\text{enc}} = I_c (r^2 / R^2)$, producing a circular magnetic field $B = \frac{\mu_0 I_c r}{2\pi R^2}$ that rises linearly to the rim $r = R$ and matches the external wire field $B = \frac{\mu_0 I_c}{2\pi r}$ for $r \ge R$.

### 5.2 Maxwell's four equations in integral and differential form

Combining Gauss's laws, Faraday's law, and the Ampere-Maxwell law yields **Maxwell's equations** in vacuum (or linear isotropic free space with charge density $\rho$ and current density $\mathbf{J}$) *(University Physics Ch. 29, Ch. 32)*:

| Law | Integral Form | Differential Form | Physical Meaning |
|---|---|---|---|
| **1. Gauss's law (Electric)** | $\displaystyle \oint \mathbf{E}\cdot d\mathbf{A} = \frac{Q_{\text{enc}}}{\varepsilon_0}$ | $\nabla \cdot \mathbf{E} = \dfrac{\rho}{\varepsilon_0}$ | Electric charges are sources and sinks of $\mathbf{E}$ |
| **2. Gauss's law (Magnetic)** | $\displaystyle \oint \mathbf{B}\cdot d\mathbf{A} = 0$ | $\nabla \cdot \mathbf{B} = 0$ | No magnetic monopoles; $\mathbf{B}$ lines form closed loops |
| **3. Faraday's law** | $\displaystyle \oint \mathbf{E}\cdot d\mathbf{l} = -\frac{d\Phi_B}{dt}$ | $\nabla \times \mathbf{E} = -\dfrac{\partial \mathbf{B}}{\partial t}$ | A changing magnetic field induces a curling electric field |
| **4. Ampere-Maxwell law** | $\displaystyle \oint \mathbf{B}\cdot d\mathbf{l} = \mu_0 I_c + \mu_0 \varepsilon_0 \frac{d\Phi_E}{dt}$ | $\nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \varepsilon_0 \dfrac{\partial \mathbf{E}}{\partial t}$ | Electric currents and changing $\mathbf{E}$ both induce curling $\mathbf{B}$ |

*Table 5.1: Maxwell's four equations in integral form (for symmetry calculations) and differential form (for wave derivations). (University Physics Ch. 29, Ch. 32)*

![[phys2-9-05-displacement-current-maxwell.webp|480]]
*Figure 5: (a) Charging parallel-plate capacitor showing flat surface $S_1$ and bulging surface $S_2$ reconciled by displacement current $I_d$; (b) architecture of Maxwell's four equations showing static sources and vacuum wave coupling. (University Physics Ch. 29, Ch. 32)*

> [!example] Worked Example 5. Displacement current and induced magnetic field in a capacitor
> A circular parallel-plate capacitor has plates of radius $R = 0.060\ \text{m}$ separated by an air gap and is being charged by a steady current $I_c = 1.80\ \text{A}$. Neglecting edge fringing, find:
> **(a)** the total displacement current $I_d$ between the plates and the rate of change of the electric field $dE/dt$;
> **(b)** the induced magnetic field $B$ inside the gap at $r_1 = 0.030\ \text{m}$, at the plate rim $r_2 = 0.060\ \text{m}$, and outside at $r_3 = 0.100\ \text{m}$.
> *(University Physics Ch. 29)*
>
> **Basis:** Uniform electric field between plates; negligible fringing; $\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$; $\mu_0 = 4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A}$.
>
> **(a) Displacement current and $dE/dt$**
> $$I_d = I_c = 1.80\ \text{A}$$
> $$A = \pi R^2 = \pi (0.060\ \text{m})^2 = 1.1310 \times 10^{-2}\ \text{m}^2$$
> $$\frac{dE}{dt} = \frac{I_d}{\varepsilon_0 A} = \frac{1.80\ \text{A}}{(8.854 \times 10^{-12}\ \text{F/m})(1.1310 \times 10^{-2}\ \text{m}^2)} = 1.798 \times 10^{13}\ \text{V/(m}\cdot\text{s)}$$
>
> **(b) Induced magnetic field at $r_1$, $r_2$, and $r_3$**
> At $r_1 = 0.030\ \text{m}$ ($r_1 < R$):
> $$B(r_1) = \frac{\mu_0 I_d r_1}{2\pi R^2} = \frac{(2 \times 10^{-7}\ \text{T}\cdot\text{m/A})(1.80\ \text{A})(0.030\ \text{m})}{(0.060\ \text{m})^2} = 3.000 \times 10^{-6}\ \text{T} = 3.000\ \mu\text{T}$$
> At the plate rim $r_2 = 0.060\ \text{m}$ ($r_2 = R$):
> $$B(r_2) = \frac{\mu_0 I_d}{2\pi R} = \frac{(2 \times 10^{-7}\ \text{T}\cdot\text{m/A})(1.80\ \text{A})}{0.060\ \text{m}} = 6.000 \times 10^{-6}\ \text{T} = 6.000\ \mu\text{T}$$
> Outside the gap at $r_3 = 0.100\ \text{m}$ ($r_3 > R$):
> $$B(r_3) = \frac{\mu_0 I_d}{2\pi r_3} = \frac{(2 \times 10^{-7}\ \text{T}\cdot\text{m/A})(1.80\ \text{A})}{0.100\ \text{m}} = 3.600 \times 10^{-6}\ \text{T} = 3.600\ \mu\text{T}$$
>
> > [!success] Answer
> > (a) $I_d = 1.80\ \text{A}$, $dE/dt = 1.798 \times 10^{13}\ \text{V/(m}\cdot\text{s)}$; (b) $B(3\ \text{cm}) = 3.000\ \mu\text{T}$, $B(6\ \text{cm}) = 6.000\ \mu\text{T}$, $B(10\ \text{cm}) = 3.600\ \mu\text{T}$.

## 6. Electromagnetic waves, energy transport, and radiation pressure

In empty space free of charges ($\rho = 0$) and conduction currents ($\mathbf{J} = \mathbf{0}$), Maxwell's equations 3 and 4 lock into a self-sustaining cycle: a changing electric field generates a changing magnetic field, which generates a changing electric field farther ahead. Unlike sound or string waves in [[Oscillations, Mechanical Waves, and Sound]], this coupled field disturbance needs **no physical medium** to propagate *(University Physics Ch. 32)*.

> [!tip] Quick fact
> - **Vacuum wave speed:** $c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} = 2.998 \times 10^8\ \text{m/s}$. In a dielectric of refractive index $n = \sqrt{K_e K_m}$, speed slows to $v = c/n$.
> - **Transverse in-phase fields:** $\mathbf{E} \perp \mathbf{B} \perp \mathbf{S}$ (direction of propagation), with $E = c B$ at every instant in vacuum.
> - **Poynting intensity:** $I = S_{\text{avg}} = \frac{E_{\max} B_{\max}}{2\mu_0} = \frac{E_{\text{rms}}^2}{c\mu_0} = c \varepsilon_0 E_{\text{rms}}^2$.
> - **Radiation pressure:** $p_{\text{rad}} = I/c$ for total absorption and $p_{\text{rad}} = 2I/c$ for total reflection.

### 6.1 Wave equation and the speed of light

Consider a plane wave traveling in the $+x$ direction with $\mathbf{E} = E_y(x,t)\hat{\mathbf{j}}$ and $\mathbf{B} = B_z(x,t)\hat{\mathbf{k}}$. In source-free vacuum, Faraday's law and the Ampere-Maxwell law reduce to two coupled first-order PDEs:

$$\frac{\partial E_y}{\partial x} = -\frac{\partial B_z}{\partial t}, \qquad -\frac{\partial B_z}{\partial x} = \mu_0 \varepsilon_0 \frac{\partial E_y}{\partial t}$$

Differentiating the first with respect to $x$ and substituting the second eliminates $B_z$ and yields the exact 1D wave equation (identical in form to a taut string wave in [[Oscillations, Mechanical Waves, and Sound]]) *(University Physics Ch. 32)*:

$$\frac{\partial^2 E_y}{\partial x^2} = \mu_0 \varepsilon_0 \frac{\partial^2 E_y}{\partial t^2}, \qquad \frac{\partial^2 B_z}{\partial x^2} = \mu_0 \varepsilon_0 \frac{\partial^2 B_z}{\partial t^2}$$

Comparing against $\frac{\partial^2 y}{\partial x^2} = \frac{1}{v^2}\frac{\partial^2 y}{\partial t^2}$ predicts the propagation speed strictly from static electric and magnetic constants:

$$c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} = \frac{1}{\sqrt{(4\pi \times 10^{-7}\ \text{H/m})(8.854 \times 10^{-12}\ \text{F/m})}} = 2.998 \times 10^8\ \text{m/s}$$

Because this theoretical number matched the measured speed of light, Maxwell proved that **light is an electromagnetic wave**. For a sinusoidal plane wave $E_y(x,t) = E_{\max}\cos(kx - \omega t)$ and $B_z(x,t) = B_{\max}\cos(kx - \omega t)$, the fields oscillate **in phase**, satisfy $\omega/k = c = \lambda f$, and maintain the fixed amplitude ratio:

$$\frac{E}{B} = \frac{E_{\max}}{B_{\max}} = \frac{E_{\text{rms}}}{B_{\text{rms}}} = c \quad (\text{in vacuum})$$

In a linear non-conducting dielectric medium with permittivity $\varepsilon = K_e \varepsilon_0$ and permeability $\mu = K_m \mu_0$ (usually $K_m \approx 1$), the wave slows to $v = 1/\sqrt{\mu\varepsilon} = c/n$, where $n = \sqrt{K_e K_m}$ is the **index of refraction** carried forward into [[Geometric and Physical Optics, Wave Interference, and Modern Physics]]. All electromagnetic radiation (radio, microwave, infrared, visible $400\text{--}700\ \text{nm}$, ultraviolet, X-rays, and gamma rays) obeys these exact same equations in vacuum, differing only in frequency $f$ and wavelength $\lambda = c/f$ *(University Physics Ch. 32)*.

### 6.2 Poynting vector, intensity, and radiation pressure

An electromagnetic wave carries both energy and linear momentum through space. The instantaneous energy flux (power per unit area, $\text{W/m}^2$) and direction of travel are given by the **Poynting vector** *(University Physics Ch. 32)*:

> [!info] Poynting vector ($\mathbf{S}$) and wave intensity ($I$)
> The **Poynting vector** $\mathbf{S}$ points in the direction of electromagnetic wave propagation and equals the instantaneous electromagnetic power crossing a unit area perpendicular to $\mathbf{S}$.
>
> Formula: $\mathbf{S} = \dfrac{1}{\mu_0} (\mathbf{E} \times \mathbf{B})$, $\quad I = S_{\text{avg}} = \dfrac{E_{\max} B_{\max}}{2\mu_0} = \dfrac{E_{\max}^2}{2\mu_0 c} = c \varepsilon_0 E_{\text{rms}}^2$
>
> Units: $\text{W/m}^2$.
>
> *(University Physics Ch. 32)*

Substituting $E = cB$ and $c^2 = 1/(\mu_0 \varepsilon_0)$ shows that the electric and magnetic energy densities in a vacuum plane wave are **strictly equal** at every point and instant: $u_E = \frac{1}{2}\varepsilon_0 E^2 = \frac{B^2}{2\mu_0} = u_B$. The total time-averaged energy density is $u_{\text{avg}} = \frac{1}{2}\varepsilon_0 E_{\max}^2 = \varepsilon_0 E_{\text{rms}}^2$, and intensity equals energy density times wave speed: $I = u_{\text{avg}} c$.

Because an electromagnetic wave carries momentum density $g = S/c^2$, striking a surface perpendicular to the beam exerts a mechanical **radiation pressure** $p_{\text{rad}}$ (force per unit area, $\text{Pa} = \text{N/m}^2$) *(University Physics Ch. 32)*:

$$p_{\text{rad}} = \frac{I}{c} \quad (\text{completely absorbing surface}), \qquad p_{\text{rad}} = \frac{2 I}{c} \quad (\text{completely reflecting surface})$$

Reflection doubles the momentum transfer ($\Delta p = 2 p_{\text{inc}}$) just as an elastic ball bouncing off a wall transfers twice the impulse of a clay ball sticking to it.

![[phys2-9-06-em-wave-poynting.webp|480]]
*Figure 6: (a) Transverse plane electromagnetic wave in vacuum showing orthogonal in-phase $\mathbf{E}$ and $\mathbf{B}$ fields and Poynting propagation vector $\mathbf{S}$; (b) electromagnetic spectrum from radio waves to gamma rays. (University Physics Ch. 32)*

> [!example] Worked Example 6. Plane electromagnetic wave intensity and radiation pressure
> A sinusoidal plane electromagnetic wave travels in vacuum along the $+x$ direction with frequency $f = 100\ \text{MHz}$ and peak electric field $E_{\max} = 120\ \text{V/m}$ along the $+y$ axis. Find:
> **(a)** the wavelength $\lambda$, wavenumber $k$, angular frequency $\omega$, and peak magnetic field $B_{\max}$ (with direction);
> **(b)** the rms fields $E_{\text{rms}}$ and $B_{\text{rms}}$, time-averaged intensity $I$, and average energy density $u_{\text{avg}}$;
> **(c)** the radiation pressure on a perfectly absorbing surface and the total radiation force on a $2.0\ \text{m}^2$ perfectly reflecting panel facing the beam.
> *(University Physics Ch. 32)*
>
> **Basis:** Vacuum propagation ($c = 2.998 \times 10^8\ \text{m/s}$); $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$; normal incidence.
>
> **(a) Wave kinematics and magnetic field amplitude**
> $$\lambda = \frac{c}{f} = \frac{2.998 \times 10^8\ \text{m/s}}{100 \times 10^6\ \text{Hz}} = 2.998\ \text{m}$$
> $$k = \frac{2\pi}{\lambda} = \frac{2\pi}{2.998\ \text{m}} = 2.096\ \text{rad/m}$$
> $$\omega = 2\pi f = 2\pi (100 \times 10^6\ \text{Hz}) = 6.283 \times 10^8\ \text{rad/s}$$
> $$B_{\max} = \frac{E_{\max}}{c} = \frac{120\ \text{V/m}}{2.998 \times 10^8\ \text{m/s}} = 4.003 \times 10^{-7}\ \text{T} = 0.4003\ \mu\text{T}$$
> Since $\mathbf{E} \times \mathbf{B}$ must point along $+x$ and $\mathbf{E}$ is along $+y$, $\mathbf{B}$ oscillates along the $+z$ axis ($\hat{\mathbf{j}} \times \hat{\mathbf{k}} = \hat{\mathbf{i}}$).
>
> **(b) RMS values, intensity, and energy density**
> $$E_{\text{rms}} = \frac{E_{\max}}{\sqrt{2}} = \frac{120\ \text{V/m}}{\sqrt{2}} = 84.85\ \text{V/m}, \qquad B_{\text{rms}} = \frac{0.4003\ \mu\text{T}}{\sqrt{2}} = 0.2830\ \mu\text{T}$$
> $$I = \frac{E_{\max} B_{\max}}{2\mu_0} = \frac{(120\ \text{V/m})(4.003 \times 10^{-7}\ \text{T})}{2(4\pi \times 10^{-7}\ \text{H/m})} = 19.11\ \text{W/m}^2$$
> $$u_{\text{avg}} = \frac{I}{c} = \frac{19.11\ \text{W/m}^2}{2.998 \times 10^8\ \text{m/s}} = 6.375 \times 10^{-8}\ \text{J/m}^3$$
>
> **(c) Radiation pressure and reflecting force**
> $$p_{\text{abs}} = \frac{I}{c} = 6.375 \times 10^{-8}\ \text{Pa}$$
> $$p_{\text{ref}} = \frac{2 I}{c} = 2(6.375 \times 10^{-8}\ \text{Pa}) = 1.275 \times 10^{-7}\ \text{Pa}$$
> $$F_{\text{ref}} = p_{\text{ref}} A = (1.275 \times 10^{-7}\ \text{Pa})(2.0\ \text{m}^2) = 2.550 \times 10^{-7}\ \text{N}$$
>
> > [!success] Answer
> > (a) $\lambda = 2.998\ \text{m}$, $k = 2.096\ \text{rad/m}$, $\omega = 6.283 \times 10^8\ \text{rad/s}$, $B_{\max} = 0.4003\ \mu\text{T}$ along $+z$; (b) $E_{\text{rms}} = 84.85\ \text{V/m}$, $B_{\text{rms}} = 0.2830\ \mu\text{T}$, $I = 19.11\ \text{W/m}^2$, $u_{\text{avg}} = 6.375 \times 10^{-8}\ \text{J/m}^3$; (c) $p_{\text{abs}} = 6.375 \times 10^{-8}\ \text{Pa}$, $F_{\text{ref}} = 2.550 \times 10^{-7}\ \text{N}$.

## 7. Self-checks

> [!question]- 1. A proton and an alpha particle ($q_\alpha = 2e$, $m_\alpha = 4m_p$) enter a uniform magnetic field $\mathbf{B}$ perpendicular to $\mathbf{B}$ with the same speed $v$. How do their cyclotron radii and cyclotron frequencies compare?
> > [!success]- Answer
> > Radius $r = mv/(|q|B)$: for the alpha particle, $m/|q| = 4m_p / (2e) = 2(m_p/e)$, so $r_\alpha = 2 r_p$. Frequency $f = |q|B/(2\pi m)$ scales inversely with $m/|q|$, so $f_\alpha = f_p / 2$.

> [!question]- 2. Two long parallel overhead feeders carry equal currents in opposite directions. Do they pull together or push apart, and do their magnetic fields add or subtract at the midpoint between them?
> > [!success]- Answer
> > Antiparallel currents **repel** (push apart). By the right-hand grip rule, both wires produce magnetic fields pointing in the **same direction** at the midpoint between them, so the midpoint fields **add** ($B_{\text{mid}} = 2 B_1$).

> [!question]- 3. A $0.50\ \text{m}$ aluminum rod rotates at $\omega = 20\ \text{rad/s}$ about one end in a plane perpendicular to a uniform $0.40\ \text{T}$ magnetic field. What is the induced emf between its pivot and tip?
> > [!success]- Answer
> > Using $|\mathcal{E}| = \frac{1}{2} B \omega L^2 = \frac{1}{2}(0.40\ \text{T})(20\ \text{rad/s})(0.50\ \text{m})^2 = 1.0\ \text{V}$.

> [!question]- 4. A coil sits flat in a strong, steady $5.0\ \text{T}$ magnetic field, while an identical coil sits in a field that is instantaneously $0\ \text{T}$ but rising at $100\ \text{T/s}$. Which coil has the larger induced emf?
> > [!success]- Answer
> > The second coil. Faraday's law depends strictly on $d\Phi_B/dt$: the steady $5.0\ \text{T}$ field has $dB/dt = 0$ and induces $0\ \text{V}$, while the rising field induces $N A (100\ \text{T/s})$.

> [!question]- 5. Why does opening a switch that interrupts current in a large DC motor field winding often draw a bright arc across the switch contacts?
> > [!success]- Answer
> > Opening the switch forces $di/dt$ to become very large and negative over a tiny time interval. The winding's self-inductance generates a huge voltage spike $\mathcal{E}_L = -L\,di/dt$ in the same direction as the original current, ionizing the air gap to keep current flowing until the stored energy $\frac{1}{2}LI^2$ dissipates.

> [!question]- 6. Sunlight reaching Earth's upper atmosphere has average intensity $I = 1{,}361\ \text{W/m}^2$. Estimate $E_{\text{rms}}$ and $B_{\text{rms}}$ of the incoming solar electromagnetic wave.
> > [!success]- Answer
> > From $I = E_{\text{rms}}^2 / (c\mu_0)$, $E_{\text{rms}} = \sqrt{I \mu_0 c} = \sqrt{(1{,}361)(4\pi \times 10^{-7})(2.998 \times 10^8)} = 716.1\ \text{V/m}$, and $B_{\text{rms}} = E_{\text{rms}} / c = 2.39\ \mu\text{T}$.

> [!question]- 7. Which of Maxwell's four equations changes when a time-varying electric field exists in a region with zero conduction current, and what physical phenomenon does that term predict?
> > [!success]- Answer
> > The **Ampere-Maxwell law** adds the displacement current term $\mu_0 \varepsilon_0 (d\Phi_E/dt)$. Coupled with Faraday's law, that term predicts self-propagating electromagnetic waves traveling in vacuum at $c = 1/\sqrt{\mu_0 \varepsilon_0}$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Charged particle in uniform $\mathbf{B}$ or crossed $\mathbf{E}$ and $\mathbf{B}$
- **Spot it:** gives $q, m, v, B$ (or $E$ and $B$), asks for orbit radius $r$, diameter $2r$, period $T$, frequency $f$, or undeflected speed $v$.
- **3-Minute Steps:**
  1. If both $E$ and $B$ act on an undeflected beam, compute $v = E/B$ first.
  2. Compute $r = mv / (|q|B)$ (if accelerated through voltage $\Delta V$ first, find $v = \sqrt{2|q|\Delta V / m}$).
  3. Compute $f = |q|B / (2\pi m)$ and $T = 1/f$.
- **Traps & conventions:** use $r = D/2$ when a mass spectrometer gives impact distance $D$; reverse the right-hand rule direction for electrons ($q < 0$).
- **Sanity check:** $r$ scales linearly with $v$, while $f$ and $T$ do not change with $v$.

### Pattern 2: Torque on a current loop or force between parallel conductors
- **Spot it:** gives $N, I, A, B$ and an angle (coil torque), or $I_1, I_2, d, L$ (two parallel wires).
- **3-Minute Steps:**
  1. For a loop, check whether the given angle is with the **plane** ($\alpha$) or the **normal** ($\theta = 90^\circ - \alpha$), then compute $\tau = N I A B \sin\theta$.
  2. For parallel wires, compute $F/L = (2 \times 10^{-7}) I_1 I_2 / d$, then multiply by $L$.
  3. Assign direction: same-direction currents attract; opposite-direction currents repel.
- **Traps & conventions:** never confuse the plane angle with the normal angle $\theta$; convert $d$ from $\text{cm}$ or $\text{mm}$ to meters.
- **Sanity check:** $\tau$ must satisfy $0 \le \tau \le NIAB$.

### Pattern 3: Magnetic field of a wire, loop, solenoid, or toroid
- **Spot it:** asks for $B$ at distance $r$ from a straight wire, inside a solid wire, at a loop center, or inside a solenoid/toroid.
- **3-Minute Steps:**
  1. Match the geometry: straight wire $B = \mu_0 I/(2\pi r)$; loop center $B = \mu_0 NI/(2R)$; solenoid $B = \mu_0 (N/\ell) I$; toroid $B = \mu_0 NI/(2\pi r)$.
  2. If multiple wires exist, find each $B_i$ magnitude, determine directions by right-hand grip rule, and add or subtract vectorially.
- **Traps & conventions:** in a solenoid, $n = N/\ell$ is turns **per meter**, not total turns $N$; inside a solid wire ($r < R$), $B$ scales linearly with $r/R^2$, not $1/r$.
- **Sanity check:** solenoid fields for typical lab currents ($1\text{--}10\ \text{A}$) are usually in the $\text{mT}$ range ($10^{-3}\text{--}10^{-1}\ \text{T}$).

### Pattern 4: Faraday's law, motional emf, and AC generator peak emf
- **Spot it:** gives changing $B(t)$, sliding rod speed $v$, rotating bar $\omega$, or rotating coil $N, A, B, \text{rpm}$.
- **3-Minute Steps:**
  1. Pick the flux-change form: $\mathcal{E} = -N A (dB/dt)$ for changing $B$; $|\mathcal{E}| = BLv$ for a sliding rod; $|\mathcal{E}| = \frac{1}{2}B\omega L^2$ for a pivoted rod; $\mathcal{E}_{\max} = N B A \omega$ for a generator.
  2. Convert $\text{rpm}$ to $\omega = 2\pi (\text{rpm}/60)$.
  3. Find $I = |\mathcal{E}|/R$ and mechanical power $P = I^2 R$.
- **Traps & conventions:** do not forget the factor $N$ (number of turns) or the factor $1/2$ for a pivoted rotating rod; $\mathcal{E}_{\text{rms}} = \mathcal{E}_{\max}/\sqrt{2}$.
- **Sanity check:** $F_B v$ must equal $I^2 R$ for constant-velocity sliding rails.

### Pattern 5: Inductance, magnetic energy, RL transients, and LC/RLC frequency
- **Spot it:** asks for $L$, $U_B$, $u_B$, RL current $i(t)$ after switching, or LC resonance $f_0$.
- **3-Minute Steps:**
  1. Compute $L = \mu_0 \mu_r N^2 A / \ell$ (if not given) and $\tau = L/R$.
  2. For RL growth: $i(t) = (\mathcal{E}/R)(1 - e^{-t/\tau})$; for decay: $i(t) = I_0 e^{-t/\tau}$.
  3. For LC/RLC: $f_0 = 1/(2\pi\sqrt{LC})$ and $R_{\text{crit}} = 2\sqrt{L/C}$.
- **Traps & conventions:** $\tau = L/R$ (never $LR$); convert $\text{mH}$ ($10^{-3}$) and $\mu\text{F}$ ($10^{-6}$) before taking square roots.
- **Sanity check:** at $t = \tau$, growth current is $63.2\%$ of $\mathcal{E}/R$.

### Pattern 6: Displacement current and electromagnetic wave intensity
- **Spot it:** asks for $I_d$ or $B$ inside a charging capacitor, or gives $E_{\max}, B_{\max}, f, I$ of an EM wave.
- **3-Minute Steps:**
  1. For a charging capacitor, set $I_d = I_c = \varepsilon_0 A (dE/dt)$ and use $B = \mu_0 I_d r / (2\pi R^2)$ for $r \le R$.
  2. For an EM wave in vacuum, link fields by $E = cB$ and kinematics by $c = \lambda f$.
  3. Compute intensity $I = E_{\max}^2 / (2\mu_0 c) = E_{\text{rms}}^2 / (\mu_0 c)$, then $p_{\text{rad}} = I/c$ (absorbed) or $2I/c$ (reflected).
- **Traps & conventions:** $B = E/c$ (never $E \cdot c$); check whether $E$ is peak ($E_{\max}$, has factor $1/2$) or rms ($E_{\text{rms}}$, no factor $1/2$).
- **Sanity check:** $B$ in $\text{T}$ is always about $3 \times 10^8$ times smaller numerically than $E$ in $\text{V/m}$.

## Appendix A. Formula sheet

### Magnetic forces and torques
| Relation | Equation | Symbols and SI Units |
|---|---|---|
| Lorentz force | $\mathbf{F} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$ | $F$ ($\text{N}$), $q$ ($\text{C}$), $v$ ($\text{m/s}$), $B$ ($\text{T}$) |
| Magnetic flux | $\Phi_B = \int \mathbf{B}\cdot d\mathbf{A} = BA\cos\theta$ | $\Phi_B$ ($\text{Wb}$), $A$ ($\text{m}^2$), $\theta$ angle to normal |
| Cyclotron radius & frequency | $r = \dfrac{mv}{|q|B}$, $\quad f = \dfrac{|q|B}{2\pi m}$ | $r$ ($\text{m}$), $f$ ($\text{Hz}$), $m$ ($\text{kg}$) |
| Velocity selector | $v = \dfrac{E}{B}$ | $E$ ($\text{V/m}$), $B$ ($\text{T}$) |
| Hall voltage | $V_H = \dfrac{I B}{n |q| t}$ | $V_H$ ($\text{V}$), $n$ ($\text{m}^{-3}$), $t$ thickness ($\text{m}$) |
| Force on straight wire | $\mathbf{F} = I\mathbf{L}\times\mathbf{B}$, $\quad F = ILB\sin\phi$ | $I$ ($\text{A}$), $L$ ($\text{m}$) |
| Magnetic dipole torque & energy | $\boldsymbol{\tau} = \boldsymbol{\mu}\times\mathbf{B}$, $\quad U = -\boldsymbol{\mu}\cdot\mathbf{B}$, $\quad \mu = NIA$ | $\tau$ ($\text{N}\cdot\text{m}$), $\mu$ ($\text{A}\cdot\text{m}^2$), $U$ ($\text{J}$) |

### Sources of magnetic field
| Relation | Equation | Symbols and SI Units |
|---|---|---|
| Biot-Savart law | $d\mathbf{B} = \dfrac{\mu_0}{4\pi}\dfrac{I\,d\mathbf{l}\times\hat{\mathbf{r}}}{r^2}$ | $\mu_0 = 4\pi \times 10^{-7}\ \text{T}\cdot\text{m/A}$ |
| Long straight wire | $B = \dfrac{\mu_0 I}{2\pi r}$ | $r$ perpendicular distance ($\text{m}$) |
| Inside solid wire ($r \le R$) | $B = \dfrac{\mu_0 I r}{2\pi R^2}$ | $R$ wire radius ($\text{m}$) |
| Parallel wire force per length | $\dfrac{F}{L} = \dfrac{\mu_0 I_1 I_2}{2\pi d}$ | $d$ center-to-center spacing ($\text{m}$) |
| Circular loop center ($N$ turns) | $B = \dfrac{\mu_0 N I}{2 R}$ | $R$ loop radius ($\text{m}$) |
| Ideal solenoid / Toroid | $B_{\text{sol}} = \mu_0 n I$, $\quad B_{\text{tor}} = \dfrac{\mu_0 N I}{2\pi r}$ | $n = N/\ell$ ($\text{m}^{-1}$) |
| Magnetic matter relation | $B = \mu_0 (H + M) = \mu_0 \mu_r H$ | $H$ ($\text{A/m}$), $\mu_r = 1 + \chi_m$ |

### Induction, inductance, and transients
| Relation | Equation | Symbols and SI Units |
|---|---|---|
| Faraday-Lenz law | $\mathcal{E} = -N\dfrac{d\Phi_B}{dt}$ | $\mathcal{E}$ ($\text{V}$), $N$ turns |
| Motional emf (rod / pivoted bar) | $|\mathcal{E}| = BLv$, $\quad |\mathcal{E}| = \dfrac{1}{2}B\omega L^2$ | $v$ ($\text{m/s}$), $\omega$ ($\text{rad/s}$) |
| AC generator emf | $\mathcal{E}(t) = NBA\omega\sin(\omega t)$ | $\omega = 2\pi f$ ($\text{rad/s}$) |
| Self-inductance (general / solenoid) | $L = \dfrac{N\Phi_B}{i}$, $\quad L = \dfrac{\mu_0 \mu_r N^2 A}{\ell}$ | $L$ ($\text{H}$) |
| Mutual inductance & series coupling | $M = k\sqrt{L_1 L_2}$, $\quad L_{\text{eq}} = L_1 + L_2 \pm 2M$ | $M$ ($\text{H}$), $0 \le k \le 1$ |
| Magnetic energy & energy density | $U_B = \dfrac{1}{2}LI^2$, $\quad u_B = \dfrac{B^2}{2\mu_0}$ | $U_B$ ($\text{J}$), $u_B$ ($\text{J/m}^3$) |
| RL transient growth / decay | $i(t) = \dfrac{\mathcal{E}}{R}(1 - e^{-t/\tau})$, $\quad i(t) = I_0 e^{-t/\tau}$ | $\tau = L/R$ ($\text{s}$) |
| LC frequency & RLC critical resistance | $f_0 = \dfrac{1}{2\pi\sqrt{LC}}$, $\quad R_{\text{crit}} = 2\sqrt{\dfrac{L}{C}}$ | $f_0$ ($\text{Hz}$), $R_{\text{crit}}$ ($\Omega$) |

### Maxwell's equations and electromagnetic waves
| Relation | Equation | Symbols and SI Units |
|---|---|---|
| Displacement current | $I_d = \varepsilon_0 \dfrac{d\Phi_E}{dt}$ | $\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$ |
| Vacuum wave speed & dielectric speed | $c = \dfrac{1}{\sqrt{\mu_0 \varepsilon_0}} = 2.998 \times 10^8\ \text{m/s}$, $\quad v = \dfrac{c}{n}$ | $n = \sqrt{K_e K_m}$ |
| Field ratio & wave kinematics | $E = c B$, $\quad c = \lambda f = \dfrac{\omega}{k}$ | $\lambda$ ($\text{m}$), $k = 2\pi/\lambda$ ($\text{rad/m}$) |
| Poynting vector & intensity | $\mathbf{S} = \dfrac{1}{\mu_0}(\mathbf{E}\times\mathbf{B})$, $\quad I = \dfrac{E_{\max}B_{\max}}{2\mu_0} = \dfrac{E_{\text{rms}}^2}{\mu_0 c}$ | $S, I$ ($\text{W/m}^2$) |
| Energy density & radiation pressure | $u_{\text{avg}} = \dfrac{I}{c}$, $\quad p_{\text{abs}} = \dfrac{I}{c}$, $\quad p_{\text{ref}} = \dfrac{2I}{c}$ | $u$ ($\text{J/m}^3$), $p$ ($\text{Pa}$) |

## Appendix B. Board traps

1. **Claiming a magnetic field accelerates a charge's speed.** A static magnetic field changes direction only; it does zero work ($W_B = 0$) and leaves kinetic energy unchanged.
2. **Forgetting to flip the right-hand rule for electrons.** The cross product $\mathbf{v} \times \mathbf{B}$ gives the force direction for positive charges; negative charges deflect in the opposite direction.
3. **Confusing the coil-plane angle with the area-normal angle.** In both $\Phi_B = BA\cos\theta$ and $\tau = NIAB\sin\theta$, $\theta$ is measured between the **normal** $\hat{\mathbf{n}}$ and $\mathbf{B}$. If a problem gives the angle $\alpha$ with the coil plane, substitute $\theta = 90^\circ - \alpha$.
4. **Assuming parallel currents repel like static charges.** Parallel currents in the same direction attract; antiparallel currents repel.
5. **Plugging total turns $N$ instead of turn density $n = N/\ell$ into $B = \mu_0 n I$.** Always divide $N$ by solenoid length $\ell$ in meters.
6. **Applying $B = \mu_0 I/(2\pi r)$ inside a solid conductor.** Inside a wire of radius $R$, $B$ rises linearly from $0$ at the center as $\frac{\mu_0 I r}{2\pi R^2}$.
7. **Thinking Lenz's law opposes the magnetic field $\mathbf{B}$ itself.** Lenz's law opposes the **change** in flux $d\Phi_B/dt$; when $\Phi_B$ decreases, the induced field reinforces the existing $\mathbf{B}$.
8. **Omitting the factor $1/2$ in a rotating bar's motional emf.** Because speed varies linearly from $0$ at the pivot to $\omega L$ at the tip, the average speed is $\frac{1}{2}\omega L$, so $|\mathcal{E}| = \frac{1}{2} B \omega L^2$.
9. **Writing the RL time constant as $\tau = LR$.** Inductive time constant is $\tau = L/R$; larger resistance dissipates magnetic energy faster and shortens the transient.
10. **Applying Kirchhoff's loop rule $\sum V = 0$ to a circuit enclosing changing magnetic flux.** An induced electric field is non-conservative ($\oint \mathbf{E}\cdot d\mathbf{l} = -d\Phi_B/dt \ne 0$).
11. **Inverting the EM wave field ratio ($B = cE$).** The electric field is numerically much larger: $E = cB$, so $B = E/c$.
12. **Mixing peak and rms values in Poynting intensity or dropping the factor of 2 on reflection.** $I = E_{\max}^2/(2\mu_0 c) = E_{\text{rms}}^2/(\mu_0 c)$, and a mirror experiences $p_{\text{ref}} = 2I/c$, twice the pressure of a black absorber.

## Appendix C. Source index

### Text sources
| Source | Chapters / Pages | Sections in this pack |
|---|---|---|
| B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Vol. I* (23rd ed.) | Ch. 6 (pp. 257-272) | Sections 1.1, 1.3, 2.1, 2.3; Worked Example 2 |
| B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Vol. I* (23rd ed.) | Ch. 7 (pp. 297-312) | Sections 3.1-3.3, 4.1-4.2; Worked Examples 3, 4 |
| B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Vol. I* (23rd ed.) | Ch. 8 (pp. 317-325) | Section 2.3 (ferromagnetic hysteresis and Curie temperature) |
| B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Vol. I* (23rd ed.) | Ch. 22 (pp. 823-826) | Section 4.3 (RL transients); Worked Example 4 |
| Young & Freedman, *University Physics* (15th ed.) / CHED CMO No. 97, s. 2017 | Ch. 27 (Magnetic Field and Forces) | Section 1; Worked Example 1 |
| Young & Freedman, *University Physics* (15th ed.) / CHED CMO No. 97, s. 2017 | Ch. 28 (Sources of Magnetic Field) | Section 2; Worked Example 2 |
| Young & Freedman, *University Physics* (15th ed.) / CHED CMO No. 97, s. 2017 | Ch. 29 (Electromagnetic Induction) | Sections 3, 5; Worked Examples 3, 5 |
| Young & Freedman, *University Physics* (15th ed.) / CHED CMO No. 97, s. 2017 | Ch. 30 (Inductance) | Section 4; Worked Example 4 |
| Young & Freedman, *University Physics* (15th ed.) / CHED CMO No. 97, s. 2017 | Ch. 32 (Electromagnetic Waves) | Sections 5.2, 6; Worked Example 6 |

### Figure manifest
| Figure | File (in `Images/`) | Section | Description |
|---|---|---|---|
| Figure 1 | `phys2-9-01-lorentz-cyclotron-loop.webp` | Section 1 | Cyclotron circular orbit in uniform $\mathbf{B}$ and side view of torque couple on a current loop |
| Figure 2 | `phys2-9-02-biot-savart-ampere.webp` | Section 2 | Radial $B(r)$ profile for a solid cylindrical wire, parallel busbar attraction, and ideal solenoid Amperian loop |
| Figure 3 | `phys2-9-03-faraday-motional-emf.webp` | Section 3 | Sliding conducting rod motional emf on rails and 90-degree phase shift in a rotating AC generator |
| Figure 4 | `phys2-9-04-rl-transient-lc-oscillation.webp` | Section 4 | Normalized first-order RL growth/decay curves and LC vs. underdamped/critically damped RLC charge oscillations |
| Figure 5 | `phys2-9-05-displacement-current-maxwell.webp` | Section 5 | Charging parallel-plate capacitor $S_1$/$S_2$ displacement current geometry and Maxwell's four equations coupling diagram |
| Figure 6 | `phys2-9-06-em-wave-poynting.webp` | Section 6 | Orthogonal transverse plane EM wave ($\mathbf{E} \perp \mathbf{B} \perp \mathbf{S}$) and electromagnetic spectrum bar |
