---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional)"
subtopic:
  - "Whirling of rotating shafts & rotordynamics"
  - "Campbell diagrams, stability & fluid-film bearings"
concepts:
  - Jeffcott (Laval) rotor complex-coordinate formulation, synchronous whirl amplitude, phase inversion, and supercritical self-centering
  - Bode and Nyquist (polar) plots, half-power bandwidth, and API amplification factor (AF)
  - support stiffness anisotropy, split critical speeds, elliptical orbits, and forward vs. backward synchronous whirl
  - gyroscopic couple matrix, conical whirl stiffening and softening, and Campbell diagram construction
  - API 617 and API 684 critical speed separation margins and amplification factor criteria
  - hydrodynamic journal bearing Sommerfeld number, static equilibrium locus, and eight linearized stiffness and damping coefficients
  - skew-symmetric cross-coupled stiffness, energy transfer per whirl cycle, and Muszynska fluid circumferential velocity ratio
  - complex eigenvalue stability, logarithmic decrement, Lund whirl frequency ratio (WFR), oil whirl tracking, and oil whip lock-in
  - internal shaft hysteresis, Alford aerodynamic cross-coupling, labyrinth seal swirl, and anti-whirl cures including tilting-pad journal bearings
  - ISO 21940-11 rigid-rotor balance quality grades and single-plane complex influence-coefficient trim balancing
sources:
  - "Friswell, M. I., Penny, J. E. T., Garvey, S. D. & Lees, A. W., Dynamics of Rotating Machines (Cambridge University Press, 2010), Ch. 3, 5, 6, 8 (cited by section)"
  - "Muszynska, A., Rotordynamics (CRC Press / Taylor & Francis, 2005), Ch. 2-4 (cited by section)"
  - "Childs, D. W., Turbomachinery Rotordynamics: Phenomena, Modeling, and Analysis (John Wiley & Sons, 1993), Ch. 1, 3, 4 (cited by section)"
  - "Vance, J. M., Rotordynamics of Turbomachinery (John Wiley & Sons, 1988), Ch. 4-6 (cited by section)"
  - "Bently, D. E. & Hatch, C. T., Fundamentals of Rotating Machinery Diagnostics (Bently Pressurized Bearing Press, 2002), Ch. 6-11 (cited by section)"
  - "Rao, S. S., Mechanical Vibrations (6th ed., Pearson, 2017), Sec. 3.6, 10.8 (cited by section)"
  - "API Standard 617 (8th ed., 2014) and API Recommended Practice 684 (2nd ed., 2005), Lateral Rotordynamic Analysis and Stability Criteria"
  - "ISO 21940-11:2016, Mechanical vibration - Rotor balancing - Part 11: Procedures and tolerances for rotors with rigid behaviour"
status: unread
board-subject: MD
tags:
  - vibration-engineering
  - rotordynamics
  - campbell-diagram
  - jeffcott-rotor
  - gyroscopic-effect
  - oil-whirl
  - oil-whip
  - fluid-film-bearings
  - api-617
  - optional
  - reading-pack
needs:
  - "[[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]]"
---

# Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional)

> [!abstract] Overview
> - **Section 1 (Jeffcott rotor and synchronous whirl):** complex-coordinate equation of motion, synchronous amplitude and phase lag, Bode plots, amplification factor $AF$, and supercritical self-centering (Worked Example 1).
> - **Section 2 (Support anisotropy and backward whirl):** horizontal-vertical stiffness splitting, elliptical orbit decomposition into forward and backward circular components, backward synchronous whirl bands, and alternating shaft bending stress (Worked Example 2).
> - **Section 3 (Gyroscopic moments and Campbell diagrams):** skew-symmetric gyroscopic matrix $\Omega[G]$, forward stiffening vs. backward softening of conical modes, Campbell diagram intersections, and API 617 separation margin checks (Worked Example 3).
> - **Section 4 (Hydrodynamic journal bearing dynamics):** Sommerfeld number, Ocvirk static equilibrium locus, eight linearized stiffness and damping coefficients, and tangential energy input from cross-coupled stiffness (Worked Example 4).
> - **Section 5 (Oil whirl, oil whip, and stability threshold):** Muszynska fluid circumferential average velocity ratio $\lambda$, complex eigenvalues, logarithmic decrement $\delta$, Lund whirl frequency ratio (WFR), and frequency lock-in above $2 N_{cr,1}$ (Worked Example 5).
> - **Section 6 (Self-excitation mechanisms and engineering cures):** internal rotor hysteresis, Alford aerodynamic cross-coupling, labyrinth seal swirl, and anti-whirl fixes including elliptical, pressure-dam, and tilting-pad journal bearings (Worked Example 6).
> - **Section 7 (Rotordynamic balancing and field diagnostics):** rigid vs. flexible rotor balancing, ISO 21940-11 balance quality grades, complex influence-coefficient trim balancing, and plot-based fault isolation (Worked Example 7).
> - **Section 8 and Guides:** seven folded self-checks, a 3-minute Board-Exam Solving Guide, grouped formula sheet (Appendix A), board traps (Appendix B), and source index with figure inventory (Appendix C).

**Sources.** Michael I. Friswell, John E. T. Penny, Seamus D. Garvey, and Arthur W. Lees, *Dynamics of Rotating Machines* (Cambridge University Press, 2010), cited as *(Friswell et al., Sec. n.m)*; Agnes Muszynska, *Rotordynamics* (CRC Press, 2005), cited as *(Muszynska, Sec. n.m)*; Dara W. Childs, *Turbomachinery Rotordynamics* (John Wiley & Sons, 1993), cited as *(Childs, Ch. n)*; John M. Vance, *Rotordynamics of Turbomachinery* (John Wiley & Sons, 1988), cited as *(Vance, Ch. n)*; Donald E. Bently and Charles T. Hatch, *Fundamentals of Rotating Machinery Diagnostics* (Bently Pressurized Bearing Press, 2002), cited as *(Bently & Hatch, Ch. n)*; Singiresu S. Rao, *Mechanical Vibrations* (6th ed., Pearson, 2017), cited as *(Rao MV, Sec. n.m)*; API Standard 617 (8th ed.) and API RP 684 (2nd ed.); and ISO 21940-11:2016.

**How to read this pack.** Sections 1 through 3 build the structural mechanics of spinning shafts: synchronous unbalance response, bearing-pedestal anisotropy, gyroscopic stiffening, and Campbell diagrams. Sections 4 through 6 add fluid-film bearings and aerodynamic seals, explaining why rotating machines suffer self-excited oil whirl and oil whip and how engineers eliminate them. Section 7 translates rotordynamics into shop and field balancing and diagnostic chart reading.

**Assumed background.** Matrix equations of motion $[M]\ddot{\mathbf{x}} + [C]\dot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{F}(t)$, eigenvalues, complex state-space damping, proximity probes, and introductory oil-whirl FFT signatures from [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]]; SDOF rotating unbalance and Rayleigh-Dunkerley critical speed bounds from [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]].

---

## 1. Jeffcott rotor synchronous whirl and supercritical self-centering

A high-speed steam turbine or centrifugal compressor rotor is a slender steel shaft carrying heavy impellers between two bearings, running inside stationary casing seals with radial clearances often under $0.3\ \text{mm}$. No machining process puts the center of mass $G$ exactly on the geometric shaft centerline $C$; a tiny residual eccentricity $e$ (even $10\ \mu\text{m}$ to $30\ \mu\text{m}$) creates a rotating centrifugal force $m e \Omega^2$ that bends the shaft into a bow. As the shaft spins at angular velocity $\Omega$, that bent centerline sweeps out a closed path called a **whirl orbit**. If the orbit grows larger than the seal clearance, the rotor rubs the casing and can destroy the machine within seconds. *(Friswell et al., Sec. 3.2, pp. 74 to 82; Vance, Ch. 4)*

### 1.1 Complex-coordinate equation of motion and synchronous response

The simplest model that captures lateral rotor bending is the **Jeffcott rotor** (also called the Laval rotor): a rigid point mass $m$ mounted at the midspan of a massless, flexible shaft of isotropic lateral stiffness $k$ supported by rigid bearings, with external viscous damping $c$ from air drag or bearing seals. Because the shaft moves in a two-dimensional plane $(x, y)$ perpendicular to the spin axis, we combine the two orthogonal equations of motion into a single **complex lateral displacement** $z(t) = x(t) + j y(t)$, where $j = \sqrt{-1}$ *(Friswell et al., Sec. 3.2, Eq. 3.9; Muszynska, Sec. 2.1)*:

$$m\ddot{z} + c\dot{z} + k z = m e \Omega^2 e^{j\Omega t}$$

> [!info] Synchronous whirl
> **Synchronous whirl** is lateral precession of a rotating shaft centerline at the exact frequency of shaft rotation ($\omega = \Omega$, or $1\times$).
>
> Mass unbalance always drives synchronous whirl because the centrifugal force vector rotates fixed to the shaft. During circular synchronous whirl, the bent shaft fiber on the outside of the bow stays in steady tension rather than reversing every revolution.
>
> Formula: $z(t) = R\,e^{j(\Omega t - \phi)}$
>
> Units: $R$ in $\text{m}$ or $\mu\text{m}$ (0-to-peak; peak-to-peak is $2R$), $\phi$ in $\text{rad}$ or degrees
>
> *(Friswell et al., Sec. 3.2; Bently & Hatch, Ch. 6)*

Substituting the steady-state synchronous solution $z(t) = R\,e^{j(\Omega t - \phi)}$ into the complex equation of motion yields the whirl radius $R$ and the phase lag $\phi$ by which the **high spot** (maximum shaft bow) trails the **heavy spot** (location of mass eccentricity $e$) *(Friswell et al., Sec. 3.2; Rao MV, Sec. 3.6)*:

$$R(\Omega) = \frac{e\,r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \tan\phi = \frac{2\zeta r}{1 - r^2}$$

where $r = \Omega/\omega_n$ is the speed ratio, $\omega_n = \sqrt{k/m}$ is the undamped lateral natural frequency (the **first critical speed**, $N_{cr} = 30\omega_n/\pi$ in rpm), and $\zeta = c/(2\sqrt{km})$ is the damping ratio. Notice that the exact peak of $R(\Omega)$ occurs slightly above $\omega_n$ at $r_{\text{peak}} = 1/\sqrt{1 - 2\zeta^2}$, with peak amplitude $R_{\text{peak}} = e / (2\zeta\sqrt{1 - \zeta^2})$.

### 1.2 Phase inversion and Bode plots

Tracking the phase lag $\phi$ across speed reveals why high-speed turbines deliberately run *above* their first critical speed:

1. **Subcritical speed ($r \ll 1$, $\phi \to 0^\circ$):** Spring stiffness dominates inertia. The centrifugal force pulls the shaft outward in the direction of the heavy spot, so the **heavy spot lies on the outside** of the whirl orbit.
2. **At critical speed ($r = 1$, $\phi = 90^\circ$):** Elastic restoring force and shaft inertia cancel exactly. Only damping limits the orbit radius to $R = e/(2\zeta)$, and the heavy spot leads the high spot by $90^\circ$.
3. **Supercritical speed ($r \gg 1$, $\phi \to 180^\circ$):** Inertia dominates stiffness. The phase flips by nearly $180^\circ$ so the **heavy spot swings to the inside** of the orbit and $R \to e$. The mass center $G$ approaches the stationary bearing axis, and the rotor spins calmly about its own center of mass. This phenomenon is called **supercritical self-centering** (first proved by Gustaf de Laval and H. H. Jeffcott). *(Friswell et al., Sec. 3.2, pp. 74 to 82; Vance, Ch. 4)*

Engineers plot synchronous amplitude $R$ and phase lag $\phi$ against shaft speed $N$ on a **Bode plot** (or as a complex locus on a **Nyquist / polar plot**) during startup or coast-down. The sharpness of a critical speed peak is quantified by the **Amplification Factor ($AF$)** using the half-power ($-3\ \text{dB}$, or $0.707\,R_{\text{peak}}$) speed points $N_1$ and $N_2$ bracketing the peak speed $N_{cr}$ *(API 617, Sec. 4.8; API 684, Sec. 2.2)*:

$$AF = \frac{N_{cr}}{N_2 - N_1} \approx \frac{1}{2\zeta} \qquad (\text{for light damping }\zeta \lesssim 0.15)$$

> [!tip] Quick fact
> Under **API 617 and API 684**, a critical speed with **$AF < 2.5$** (corresponding to $\zeta > 0.20$) is classified as **critically damped (well-damped)** and requires **no separation margin** from the operating speed range.

![[rotor-01-jeffcott-bode-phase.webp|480]]
*Jeffcott rotor normalized synchronous amplitude $R/e$ and phase lag $\phi$ vs. speed ratio $r = \Omega/\omega_n$ for $\zeta = 0.08, 0.15, 0.30$, showing the $90^\circ$ resonance crossing and supercritical self-centering ($R/e \to 1, \phi \to 180^\circ$). Computed from the Jeffcott model (Worked Example 1).*

> [!example] Worked Example 1. Jeffcott rotor synchronous response, AF, and self-centering
> **Problem.** A symmetric steel turbine rotor modeled as a Jeffcott rotor has disk mass $m = 40.0\ \text{kg}$, midspan lateral stiffness $k = 1.60 \times 10^6\ \text{N/m}$, effective external damping $c = 1280\ \text{N}\cdot\text{s/m}$, and residual mass eccentricity $e = 25.0\ \mu\text{m}$. Determine: **(a)** the undamped critical speed $N_{cr}$ (rpm), damping ratio $\zeta$, and amplification factor $AF$; **(b)** the synchronous whirl amplitude $R$ ($\mu\text{m}$ 0-pk and pk-pk) and phase lag $\phi$ at $1200\ \text{rpm}$, at $N_{cr}$, at $3600\ \text{rpm}$, and at $7200\ \text{rpm}$; **(c)** the exact peak speed $N_{\text{peak}}$ and whether supercritical self-centering is established at $7200\ \text{rpm}$. *(Board-format synthesis from Friswell et al., Sec. 3.2)*
>
> **Basis.** Isotropic rigid bearings, linear external viscous damping, negligible gyroscopic effect (midspan disk).
>
> **Step 1. Compute critical speed, damping ratio, and amplification factor.**
> $$\omega_n = \sqrt{\frac{k}{m}} = \sqrt{\frac{1.60 \times 10^6\ \text{N/m}}{40.0\ \text{kg}}} = 200.0\ \text{rad/s}$$
> $$N_{cr} = \frac{30\,\omega_n}{\pi} = \frac{30(200.0\ \text{rad/s})}{\pi} = 1909.9\ \text{rpm}$$
> $$\zeta = \frac{c}{2\sqrt{km}} = \frac{1280\ \text{N}\cdot\text{s/m}}{2\sqrt{(1.60 \times 10^6\ \text{N/m})(40.0\ \text{kg})}} = \frac{1280}{16{,}000} = 0.0800$$
> $$AF \approx \frac{1}{2\zeta} = \frac{1}{2(0.0800)} = 6.25 \qquad (\text{exact half-power bandwidth: } AF = 6.09)$$
>
> **Step 2. Evaluate synchronous amplitude and phase lag across speeds.**
> Using $r = N/N_{cr}$, $R = e\,r^2 / \sqrt{(1 - r^2)^2 + (2\zeta r)^2}$, and $\phi = \text{atan2}(2\zeta r,\ 1 - r^2)$:
> - At $N = 1200\ \text{rpm}$ ($r = 1200/1909.86 = 0.6283$):
> $$R = \frac{(25.0\ \mu\text{m})(0.6283)^2}{\sqrt{(1 - 0.6283^2)^2 + [2(0.0800)(0.6283)]^2}} = \frac{9.870}{\sqrt{0.3663 + 0.0101}} = 16.09\ \mu\text{m}\ (32.17\ \mu\text{m\ pk-pk})$$
> $$\phi = \arctan\!\left(\frac{0.1005}{0.6052}\right) = 9.43^\circ$$
> - At $N = N_{cr} = 1909.9\ \text{rpm}$ ($r = 1.000$):
> $$R = \frac{25.0\ \mu\text{m}}{2(0.0800)} = 156.25\ \mu\text{m}\ (312.50\ \mu\text{m\ pk-pk}), \qquad \phi = 90.00^\circ$$
> - At $N = 3600\ \text{rpm}$ ($r = 1.8850$):
> $$R = \frac{(25.0\ \mu\text{m})(1.8850)^2}{\sqrt{(1 - 3.5532)^2 + [2(0.0800)(1.8850)]^2}} = 34.55\ \mu\text{m}\ (69.10\ \mu\text{m\ pk-pk}), \qquad \phi = 173.26^\circ$$
> - At $N = 7200\ \text{rpm}$ ($r = 3.7699$):
> $$R = \frac{(25.0\ \mu\text{m})(3.7699)^2}{\sqrt{(1 - 14.212)^2 + [2(0.0800)(3.7699)]^2}} = 26.86\ \mu\text{m}\ (53.73\ \mu\text{m\ pk-pk}), \qquad \phi = 177.39^\circ$$
>
> **Step 3. Find exact peak speed and assess self-centering.**
> $$r_{\text{peak}} = \frac{1}{\sqrt{1 - 2\zeta^2}} = \frac{1}{\sqrt{1 - 2(0.0800)^2}} = 1.00646$$
> $$N_{\text{peak}} = 1.00646(1909.86\ \text{rpm}) = 1922.2\ \text{rpm}, \qquad R_{\text{peak}} = 156.75\ \mu\text{m}$$
> At $7200\ \text{rpm}$, $R/e = 26.86/25.0 = 1.074$ and $\phi = 177.4^\circ$. This confirms supercritical self-centering.
>
> > [!success] Answer
> > **(a)** $N_{cr} = 1910\ \text{rpm}$, $\zeta = 0.080$, $AF \approx 6.25$ (half-power $6.09$).
> > **(b)** $1200\ \text{rpm}$: $16.1\ \mu\text{m}$ ($32.2\ \mu\text{m}$ pk-pk) at $9.4^\circ$; $N_{cr}$: $156.3\ \mu\text{m}$ ($312.5\ \mu\text{m}$ pk-pk) at $90.0^\circ$; $3600\ \text{rpm}$: $34.6\ \mu\text{m}$ ($69.1\ \mu\text{m}$ pk-pk) at $173.3^\circ$; $7200\ \text{rpm}$: $26.9\ \mu\text{m}$ ($53.7\ \mu\text{m}$ pk-pk) at $177.4^\circ$.
> > **(c)** $N_{\text{peak}} = 1922\ \text{rpm}$ ($R_{\text{peak}} = 156.8\ \mu\text{m}$); self-centering is well established at $7200\ \text{rpm}$ ($R/e = 1.07$, $\phi = 177.4^\circ$).

---

## 2. Support anisotropy and backward synchronous whirl

Real bearing pedestals are rarely symmetric in stiffness. A pillow-block pedestal bolted to a concrete foundation resists downward compression far more rigidly than sideways shear, so vertical support stiffness exceeds horizontal stiffness ($k_y > k_x$). Fluid-film journal bearings are also inherently anisotropic because gravity loads the oil film vertically. When $k_x \ne k_y$, the shaft centerline no longer traces a circle: it traces an **ellipse**, its single critical speed **splits into two distinct peaks**, and between those two peaks the shaft can whirl **backward** against its own rotation. *(Friswell et al., Sec. 3.6, pp. 96 to 106; Muszynska, Sec. 2.5)*

### 2.1 Split critical speeds and the backward synchronous whirl band

With uncoupled orthotropic supports ($k_x \ne k_y$, $c_x$ and $c_y$), the $x$ and $y$ equations of motion driven by synchronous unbalance force $F_0 = m e \Omega^2$ decouple cleanly *(Friswell et al., Sec. 3.6)*:

$$m\ddot{x} + c_x\dot{x} + k_x x = F_0\cos(\Omega t), \qquad m\ddot{y} + c_y\dot{y} + k_y y = F_0\sin(\Omega t)$$

This produces **two separate critical speeds**, $\omega_{nx} = \sqrt{k_x/m}$ (horizontal peak) and $\omega_{ny} = \sqrt{k_y/m}$ (vertical peak). Suppose $\omega_{nx} < \omega_{ny}$, and track the shaft motion as speed $\Omega$ climbs through the gap $\omega_{nx} < \Omega < \omega_{ny}$:

- Below $\omega_{nx}$: both $x$ and $y$ lag their driving forces by nearly $0^\circ$, so $y$ trails $x$ by $90^\circ$ and the orbit precesses **forward** (same sense as shaft spin).
- **Between $\omega_{nx}$ and $\omega_{ny}$:** the horizontal response $x$ has passed its resonance ($\phi_x \approx 180^\circ$, inverted sign), while the vertical response $y$ has not yet reached its resonance ($\phi_y \approx 0^\circ$). Because $x$ flipped sign while $y$ did not, the orbit reverses direction and precesses **backward** (opposite to shaft spin).
- Above $\omega_{ny}$: both $x$ and $y$ have inverted ($\phi_x \approx \phi_y \approx 180^\circ$) and **forward** precession returns.

> [!warning] Fatigue hazard of backward synchronous whirl
> During forward circular synchronous whirl, the bent shaft experiences a static bending stress (the same fiber stays on the outside of the bow). During **backward synchronous whirl** at $-\Omega$, the shaft spins forward at $+\Omega$ while its bow rotates backward at $-\Omega$, subjecting every outer fiber to **fully reversed cyclic bending stress at $2\Omega$** ($2\times$ running speed), which rapidly accelerates shaft bending fatigue. *(Friswell et al., Sec. 3.6; Bently & Hatch, Ch. 6)*

### 2.2 Complex orbit decomposition into forward and backward components

Any steady-state elliptical orbit $x(t) = \text{Re}(Z_x e^{j\omega t})$ and $y(t) = \text{Re}(Z_y e^{j\omega t})$ can be decomposed uniquely into the sum of a **forward circular orbit** of complex amplitude $R_f$ and a **backward circular orbit** of complex amplitude $R_b$ *(Friswell et al., Sec. 3.6.1; Bently & Hatch, Ch. 7)*:

$$z(t) = x(t) + j y(t) = R_f e^{j\omega t} + R_b e^{-j\omega t}$$

where the forward and backward complex radii follow directly from the horizontal and vertical phasors $Z_x$ and $Z_y$:

$$R_f = \frac{1}{2}(Z_x + j Z_y), \qquad R_b = \frac{1}{2}(Z_x^* + j Z_y^*)$$

Here $Z^*$ denotes the complex conjugate. The orbit geometry and precession sense read off immediately:
- **Precession direction:** **Forward** if $|R_f| > |R_b|$; **backward** if $|R_b| > |R_f|$; pure straight-line oscillation if $|R_f| = |R_b|$.
- **Ellipse dimensions:** Semi-major axis $a = |R_f| + |R_b|$; semi-minor axis $b = \big|\,|R_f| - |R_b|\,\big|$.

> [!tip] Quick fact
> A **full-spectrum FFT** (computed from a pair of orthogonal $X$-$Y$ proximity probes) plots forward precession components on the $+f$ axis and backward precession components on the $-f$ axis. A tall $-1\times$ line alongside $+1\times$ diagnoses **highly elliptical or backward synchronous whirl** caused by support anisotropy, heavy radial preload, or casing rub. *(Bently & Hatch, Ch. 7)*

![[rotor-02-anisotropic-orbits.webp|480]]
*Split horizontal and vertical critical speed response for an anisotropic-support rotor ($k_y/k_x = 1.6$) with the backward synchronous whirl band between $1910\ \text{rpm}$ and $2416\ \text{rpm}$ and the clockwise (backward) elliptical shaft orbit at $2150\ \text{rpm}$. Computed for Worked Example 2.*

> [!example] Worked Example 2. Anisotropic support split criticals and backward whirl decomposition
> **Problem.** A $50.0\ \text{kg}$ rotor with mass eccentricity $e = 20.0\ \mu\text{m}$ runs in orthotropic pedestals with horizontal stiffness $k_x = 2.00 \times 10^6\ \text{N/m}$, vertical stiffness $k_y = 3.20 \times 10^6\ \text{N/m}$, and damping $c_x = 1000\ \text{N}\cdot\text{s/m}$ and $c_y = 1265\ \text{N}\cdot\text{s/m}$. **(a)** Compute the split horizontal and vertical critical speeds $N_{cx}$ and $N_{cy}$. **(b)** At $N = 2150\ \text{rpm}$ (inside the split band), compute the $X$ and $Y$ amplitudes, decompose the orbit into $|R_f|$ and $|R_b|$, confirm the precession direction, and find the ellipse semi-major and semi-minor axes. *(Board-format synthesis from Friswell et al., Sec. 3.6)*
>
> **Basis.** Uncoupled orthotropic linear supports, steady-state synchronous unbalance $F_x = F_0\cos(\Omega t)$, $F_y = F_0\sin(\Omega t)$ (CCW spin = forward).
>
> **Step 1. Compute split critical speeds.**
> $$\omega_{nx} = \sqrt{\frac{k_x}{m}} = \sqrt{\frac{2.00 \times 10^6\ \text{N/m}}{50.0\ \text{kg}}} = 200.0\ \text{rad/s} \implies N_{cx} = \frac{30(200.0)}{\pi} = 1909.9\ \text{rpm}$$
> $$\omega_{ny} = \sqrt{\frac{k_y}{m}} = \sqrt{\frac{3.20 \times 10^6\ \text{N/m}}{50.0\ \text{kg}}} = 252.98\ \text{rad/s} \implies N_{cy} = \frac{30(252.98)}{\pi} = 2415.8\ \text{rpm}$$
>
> **Step 2. Compute $X$ and $Y$ complex response phasors at $N = 2150\ \text{rpm}$.**
> $$\Omega = \frac{2\pi(2150\ \text{rpm})}{60\ \text{s/min}} = 225.15\ \text{rad/s}$$
> $$F_0 = m e \Omega^2 = (50.0\ \text{kg})(20.0 \times 10^{-6}\ \text{m})(225.15\ \text{rad/s})^2 = 50.69\ \text{N}$$
> $$Z_x = \frac{F_0}{(k_x - m\Omega^2) + j c_x \Omega} = \frac{50.69\ \text{N}}{(-5.346 \times 10^5 + j\,2.252 \times 10^5)\ \text{N/m}} = (-80.53 - j\,33.92)\ \mu\text{m}$$
> $$|Z_x| = 87.39\ \mu\text{m}, \qquad \phi_x = 157.2^\circ\ \text{lag}$$
> For $F_y = F_0\sin(\Omega t) = \text{Re}(-j F_0 e^{j\Omega t})$:
> $$Z_y = \frac{-j F_0}{(k_y - m\Omega^2) + j c_y \Omega} = \frac{-j(50.69\ \text{N})}{(6.654 \times 10^5 + j\,2.848 \times 10^5)\ \text{N/m}} = (-27.55 - j\,64.38)\ \mu\text{m}$$
> $$|Z_y| = 70.03\ \mu\text{m}, \qquad \phi_y = 23.2^\circ\ \text{lag}$$
>
> **Step 3. Decompose into forward ($R_f$) and backward ($R_b$) circular orbits.**
> $$R_f = \frac{1}{2}(Z_x + j Z_y) = \frac{1}{2}[(-80.53 - j\,33.92) + (64.38 - j\,27.55)] = (-8.08 - j\,30.74)\ \mu\text{m} \implies |R_f| = 31.78\ \mu\text{m}$$
> $$R_b = \frac{1}{2}(Z_x^* + j Z_y^*) = \frac{1}{2}[(-80.53 + j\,33.92) + (-64.38 - j\,27.55)] = (-72.46 + j\,3.19)\ \mu\text{m} \implies |R_b| = 72.53\ \mu\text{m}$$
> Since $|R_b| = 72.53\ \mu\text{m} > |R_f| = 31.78\ \mu\text{m}$, the orbit precesses **backward** (clockwise).
> $$a = |R_f| + |R_b| = 31.78 + 72.53 = 104.31\ \mu\text{m}, \qquad b = \big|\,|R_f| - |R_b|\,\big| = 72.53 - 31.78 = 40.75\ \mu\text{m}$$
>
> > [!success] Answer
> > **(a)** Split critical speeds: $N_{cx} = 1910\ \text{rpm}$ (horizontal) and $N_{cy} = 2416\ \text{rpm}$ (vertical).
> > **(b)** At $2150\ \text{rpm}$: $A_x = 87.4\ \mu\text{m}$, $A_y = 70.0\ \mu\text{m}$; $|R_f| = 31.8\ \mu\text{m}$, $|R_b| = 72.5\ \mu\text{m}$ (**backward whirl**); semi-major axis $104.3\ \mu\text{m}$, semi-minor axis $40.8\ \mu\text{m}$.

---

## 3. Gyroscopic stiffening and Campbell diagrams

When a disk sits at the exact midspan of a symmetric shaft, the first bending mode moves the disk sideways without tilting it. On an **overhung impeller**, a cantilevered turbine stage, or the second bending mode of any multi-stage rotor, shaft deflection forces the spinning disk to **tilt (pitch and yaw)**. A spinning wheel resists tilting because changing the direction of its spin angular momentum $I_p \Omega$ requires a **gyroscopic moment** perpendicular to both the spin axis and the tilt velocity. Because that gyroscopic moment depends linearly on spin speed $\Omega$, the natural frequencies of a rotating machine are **no longer fixed constants**: they shift continuously as the machine speeds up. *(Friswell et al., Sec. 3.5, pp. 86 to 95; Childs, Ch. 1)*

### 3.1 Gyroscopic matrix and conical mode splitting

In matrix form, extending the MDOF equation from [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]] to a spinning rotor introduces a **skew-symmetric gyroscopic matrix** $\Omega[G]$ ($[G]^T = -[G]$) alongside the damping matrix $[C]$ *(Friswell et al., Sec. 3.5.3; Muszynska, Sec. 2.4)*:

$$[M]\ddot{\mathbf{q}} + \big([C] + \Omega[G]\big)\dot{\mathbf{q}} + [K]\mathbf{q} = \mathbf{F}(t)$$

Because $[G]$ is skew-symmetric, the gyroscopic force $\Omega[G]\dot{\mathbf{q}}$ does **zero net work** (it is conservative, never adding or removing energy), but it couples orthogonal tilting coordinates $\theta_x$ and $\theta_y$. For an undamped axisymmetric rotor tilting in a pure conical mode with transverse (diametral) mass moment of inertia $I_t$, polar mass moment of inertia $I_p$, and isotropic angular stiffness $k_\theta$, the coupled equations are:

$$I_t\ddot{\theta}_x + I_p \Omega \dot{\theta}_y + k_\theta \theta_x = 0, \qquad I_t\ddot{\theta}_y - I_p \Omega \dot{\theta}_x + k_\theta \theta_y = 0$$

Defining the complex tilt angle $\Theta = \theta_x + j\theta_y$, the inertia ratio $\alpha = I_p/I_t$, and the zero-speed natural frequency $\omega_0 = \sqrt{k_\theta / I_t}$, substituting $\Theta(t) = \Theta_0 e^{j\omega t}$ gives the characteristic quadratic:

$$\omega^2 - \alpha \Omega \omega - \omega_0^2 = 0$$

Its two roots give the **forward whirl ($\omega_{\text{FW}} > 0$)** and **backward whirl ($\omega_{\text{BW}} > 0$ magnitude)** natural frequencies as explicit functions of shaft spin speed $\Omega$ *(Friswell et al., Sec. 3.5.3; Vance, Ch. 4)*:

$$\omega_{\text{FW}}(\Omega) = \frac{\alpha \Omega}{2} + \sqrt{\left(\frac{\alpha \Omega}{2}\right)^2 + \omega_0^2}, \qquad \omega_{\text{BW}}(\Omega) = -\frac{\alpha \Omega}{2} + \sqrt{\left(\frac{\alpha \Omega}{2}\right)^2 + \omega_0^2}$$

The physical takeaway is direct:
- **Forward whirl ($\omega_{\text{FW}}$) stiffens with speed:** the gyroscopic moment acts like an extra restoring spring opposing the tilt and raises $\omega_{\text{FW}}$ as $\Omega$ increases.
- **Backward whirl ($\omega_{\text{BW}}$) softens with speed:** the gyroscopic moment acts *with* the tilt and lowers $\omega_{\text{BW}}$ toward zero as $\Omega \to \infty$.

Setting $\omega = \Omega$ locates the **synchronous ($1\times$) critical speeds**:

$$\Omega_{cr,\text{FW}} = \frac{\omega_0}{\sqrt{1 - \alpha}} \quad (\text{exists only if } \alpha < 1), \qquad \Omega_{cr,\text{BW}} = \frac{\omega_0}{\sqrt{1 + \alpha}}$$

> [!tip] Quick fact
> For a **thin circular disk**, the perpendicular-axis theorem gives $I_p = 2 I_t$ ($\alpha = 2$). Because $\alpha \ge 1$, the forward conical branch $\omega_{\text{FW}}(\Omega)$ rises faster than the $1\times$ synchronous line and **never intersects it**: a pure thin-disk conical mode has **no forward synchronous critical speed** at any speed. *(Friswell et al., Sec. 3.5.3)*

### 3.2 Campbell diagrams and API 617 / API 684 separation margins

> [!info] Campbell diagram
> A **Campbell diagram** (also called a whirl-speed map) plots a rotor's damped natural frequencies (vertical axis, in $\text{Hz}$ or $\text{cpm}$) against shaft spin speed $N$ (horizontal axis, in $\text{rpm}$), overlaid with straight excitation-order rays ($1\times$ unbalance, $2\times$ misalignment, blade-pass $Z\times$, or sub-synchronous $0.45\times$).
>
> Every intersection between an excitation ray and a natural-frequency branch marks a **critical speed** where resonance can occur.
>
> *(Friswell et al., Sec. 3.5.4; API 684, Sec. 2.2)*

To ensure a turbomachine does not operate too close to a lightly damped critical speed, **API 617 (8th ed.)** and **API 684** mandate a minimum **Separation Margin ($SM$)** between any critical speed $N_{cr}$ (with $AF \ge 2.5$) and the continuous operating speed envelope $[N_{\min},\ N_{\max}]$ *(API 617, Sec. 4.8.2; API 684, SP6.8.2)*:

- **Well-damped exemption ($AF < 2.5$):** API 617 requires no separation margin.
- **Critical speed below $N_{\min}$ (subsynchronous relative to operating range):**
$$SM_{\text{actual}} = \frac{N_{\min} - N_{cr}}{N_{\min}} \times 100\%, \qquad SM_{\text{req}} = 17\left(1 - \frac{1}{AF - 1.5}\right)\% \quad (\text{capped at } 17\%)$$
- **Critical speed above $N_{\max}$ (supersynchronous relative to operating range):**
$$SM_{\text{actual}} = \frac{N_{cr} - N_{\max}}{N_{\max}} \times 100\%, \qquad SM_{\text{req}} = \left[10 + 17\left(1 - \frac{1}{AF - 1.5}\right)\right]\% \quad (\text{capped at } 27\%)$$

Notice that API demands a wider margin above $N_{\max}$ (up to $27\%$) than below $N_{\min}$ (up to $17\%$), because unbalance force scales as $\Omega^2$ and overspeed trips push the machine upward toward upper criticals.

![[rotor-03-campbell-diagram.webp|480]]
*Campbell diagram for a conical gyroscopic mode ($\alpha = I_p/I_t = 0.60$, static $\omega_0 = 3820\ \text{cpm}$) showing forward stiffening, backward softening, $1\times$ critical intersections at $3020\ \text{rpm}$ and $6040\ \text{rpm}$, and API 617 separation margin clearance below $N_{\min} = 7500\ \text{rpm}$. Computed for Worked Example 3.*

> [!example] Worked Example 3. Gyroscopic Campbell diagram and API 617 separation margin audit
> **Problem.** A multi-stage compressor drum section vibrating in a conical tilting mode has transverse inertia $I_t = 0.250\ \text{kg}\cdot\text{m}^2$, polar inertia $I_p = 0.150\ \text{kg}\cdot\text{m}^2$, and isotropic angular stiffness $k_\theta = 4.00 \times 10^4\ \text{N}\cdot\text{m/rad}$. **(a)** Compute the static natural frequency $\omega_0$ and the $1\times$ synchronous backward and forward critical speeds. **(b)** Compute the forward and backward whirl natural frequencies (in $\text{cpm}$) when the machine runs at $N = 4800\ \text{rpm}$. **(c)** If the compressor operates continuously between $N_{\min} = 7500\ \text{rpm}$ and $N_{\max} = 10{,}000\ \text{rpm}$ and the forward critical speed has a measured amplification factor $AF = 4.0$, check compliance with API 617. *(Board-format synthesis from Friswell et al., Sec. 3.5; API 617)*
>
> **Basis.** Axisymmetric rotor, pure conical mode, undamped natural frequency estimates for Campbell intersections.
>
> **Step 1. Compute inertia ratio $\alpha$, static frequency $\omega_0$, and $1\times$ critical speeds.**
> $$\alpha = \frac{I_p}{I_t} = \frac{0.150\ \text{kg}\cdot\text{m}^2}{0.250\ \text{kg}\cdot\text{m}^2} = 0.600$$
> $$\omega_0 = \sqrt{\frac{k_\theta}{I_t}} = \sqrt{\frac{4.00 \times 10^4\ \text{N}\cdot\text{m/rad}}{0.250\ \text{kg}\cdot\text{m}^2}} = 400.0\ \text{rad/s} \implies N_0 = \frac{30(400.0)}{\pi} = 3819.7\ \text{cpm}$$
> $$\Omega_{cr,\text{BW}} = \frac{\omega_0}{\sqrt{1 + \alpha}} = \frac{400.0\ \text{rad/s}}{\sqrt{1 + 0.600}} = 316.23\ \text{rad/s} \implies N_{cr,\text{BW}} = 3019.8\ \text{rpm}$$
> $$\Omega_{cr,\text{FW}} = \frac{\omega_0}{\sqrt{1 - \alpha}} = \frac{400.0\ \text{rad/s}}{\sqrt{1 - 0.600}} = 632.46\ \text{rad/s} \implies N_{cr,\text{FW}} = 6039.5\ \text{rpm}$$
>
> **Step 2. Compute forward and backward whirl frequencies at $N = 4800\ \text{rpm}$.**
> $$\Omega = \frac{2\pi(4800\ \text{rpm})}{60\ \text{s/min}} = 502.65\ \text{rad/s}, \qquad \frac{\alpha\Omega}{2} = \frac{0.600(502.65)}{2} = 150.80\ \text{rad/s}$$
> $$\omega_{\text{FW}} = 150.80 + \sqrt{(150.80)^2 + (400.0)^2} = 150.80 + 427.48 = 578.28\ \text{rad/s} = 5522.1\ \text{cpm}$$
> $$\omega_{\text{BW}} = -150.80 + 427.48 = 276.68\ \text{rad/s} = 2642.1\ \text{cpm}$$
>
> **Step 3. Perform API 617 separation margin check on $N_{cr,\text{FW}} = 6039.5\ \text{rpm}$ ($AF = 4.0$).**
> Since $AF = 4.0 \ge 2.5$ and $N_{cr,\text{FW}} < N_{\min} = 7500\ \text{rpm}$:
> $$SM_{\text{req}} = 17\left(1 - \frac{1}{4.0 - 1.5}\right)\% = 17(1 - 0.400)\% = 10.20\%$$
> $$SM_{\text{actual}} = \frac{7500 - 6039.5}{7500} \times 100\% = 19.47\%$$
> Since $19.47\% \ge 10.20\%$, the forward critical speed passes API 617.
>
> > [!success] Answer
> > **(a)** Static $\omega_0 = 400.0\ \text{rad/s}$ ($3820\ \text{cpm}$); $N_{cr,\text{BW}} = 3020\ \text{rpm}$, $N_{cr,\text{FW}} = 6040\ \text{rpm}$.
> > **(b)** At $4800\ \text{rpm}$: $\omega_{\text{FW}} = 5522\ \text{cpm}$, $\omega_{\text{BW}} = 2642\ \text{cpm}$.
> > **(c)** Required API 617 $SM = 10.2\%$; actual $SM = 19.5\%$ (**PASS**).

---

## 4. Hydrodynamic journal bearing dynamics and the eight linearized coefficients

Rolling-element bearings fail by contact fatigue at high DN values, so large steam turbines, centrifugal compressors, and boiler feed pumps ride on **hydrodynamic fluid-film journal bearings**. Inside a stationary cylindrical shell of radius $R + C_r$, the spinning shaft journal of radius $R$ drags lubricating oil into a converging wedge. Viscous shear builds a hydrodynamic pressure film that lifts the rotor off the babbitt metal without solid contact. That same oil film acts as both a spring and a damper, and its properties control whether the rotor runs smoothly or erupts into violent self-excited whirl. *(Childs, Ch. 3, pp. 120 to 145; Friswell et al., Sec. 5.5)*

### 4.1 Sommerfeld number and the static equilibrium locus

Under a downward static weight $W$, the spinning journal does not sit straight down at the bottom of the bearing bore. Because oil is dragged circumferentially into the wedge, the pressure peak shifts forward in the direction of rotation, pushing the journal center sideways to an equilibrium **eccentricity** $e_0$ (dimensionless **eccentricity ratio** $\varepsilon = e_0/C_r$, with $0 \le \varepsilon < 1$) and an **attitude angle** $\phi_0$ measured from the load line. The operating point is governed by the dimensionless **Sommerfeld number** $S$ *(Childs, Ch. 3, pp. 120 to 145; Friswell et al., Sec. 5.5)*:

$$S = \frac{\mu N_s}{P}\left(\frac{R}{C_r}\right)^2, \qquad P = \frac{W}{L D}$$

where $\mu$ is dynamic oil viscosity ($\text{Pa}\cdot\text{s}$), $N_s = N/60$ is shaft speed ($\text{rev/s}$), $P$ is projected unit bearing load ($\text{Pa}$), $R = D/2$ is journal radius, $L$ is bearing axial length, and $C_r$ is radial clearance. For short bearings ($L/D \le 0.5$, the **Ocvirk short-bearing approximation**), the Sommerfeld number and attitude angle relate directly to $\varepsilon$ *(Friswell et al., Sec. 5.5.1)*:

$$S\left(\frac{L}{D}\right)^2 = \frac{(1 - \varepsilon^2)^2}{\pi\varepsilon\sqrt{\pi^2(1 - \varepsilon^2) + 16\varepsilon^2}}, \qquad \tan\phi_0 = \frac{\pi\sqrt{1 - \varepsilon^2}}{4\varepsilon}$$

The minimum oil film thickness is $h_{\min} = C_r(1 - \varepsilon)$. Notice the trend: **high speed or light load** yields a large Sommerfeld number $S$, driving the journal toward the center of the bore ($\varepsilon \to 0$, $\phi_0 \to 90^\circ$), which is the most unstable region for a plain cylindrical bearing.

### 4.2 The eight linearized stiffness and damping coefficients

For small perturbations $(x, y)$ around the static equilibrium position, the fluid-film reaction force $\Delta\mathbf{F}$ is linearized into **four stiffness coefficients** and **four damping coefficients** *(Childs, Ch. 3; Friswell et al., Sec. 5.5.2)*:

$$\begin{Bmatrix} \Delta F_x \\ \Delta F_y \end{Bmatrix} = -\begin{bmatrix} k_{xx} & k_{xy} \\ k_{yx} & k_{yy} \end{bmatrix}\begin{Bmatrix} x \\ y \end{Bmatrix} - \begin{bmatrix} c_{xx} & c_{xy} \\ c_{yx} & c_{yy} \end{Bmatrix}\begin{Bmatrix} \dot{x} \\ \dot{y} \end{Bmatrix}$$

Dimensionless bearing charts tabulate $K_{ij} = k_{ij} C_r / W$ and $C_{ij} = c_{ij} C_r \Omega / W$ as functions of $\varepsilon$ and $L/D$. Unlike a structural elastic spring whose stiffness matrix is always symmetric ($k_{xy} = k_{yx}$), a hydrodynamic oil film has **non-symmetric cross-coupled stiffness** ($k_{xy} \ne k_{yx}$, typically with **opposite signs**, $k_{xy} > 0$ and $k_{yx} < 0$).

> [!info] Cross-coupled stiffness ($k_{xy}, k_{yx}$)
> **Cross-coupled stiffness** is a fluid-film reaction force acting *perpendicular* to the journal's radial displacement.
>
> Because a spinning journal drags oil circumferentially, pushing the shaft downward alters the wedge thickness asymmetrically and generates a sideways tangential force in the direction of rotation. That tangential force is non-conservative: it pumps mechanical energy from the drive motor into lateral forward whirl.
>
> Destabilizing work per circular forward orbit of radius $A$: $W_{\text{destab}} = \pi A^2 (k_{xy} - k_{yx})$
>
> *(Childs, Ch. 3; Muszynska, Sec. 4.1)*

On a circular forward whirl orbit of radius $A$ and frequency $\omega$, direct damping dissipates energy $W_{\text{damp}} = \pi A^2 \omega (c_{xx} + c_{yy})$ per cycle, while cross-coupled stiffness injects energy $W_{\text{destab}} = \pi A^2 (k_{xy} - k_{yx})$ per cycle. The net energy balance per cycle is:

$$W_{\text{net}} = W_{\text{destab}} - W_{\text{damp}} = \pi A^2 \big[(k_{xy} - k_{yx}) - \omega(c_{xx} + c_{yy})\big]$$

Whenever $W_{\text{net}} > 0$, the oil film feeds more energy into the orbit than damping removes, and the rotor becomes **dynamically unstable**.

> [!tip] Quick fact
> In a fluid-film bearing, **direct damping** ($c_{xx}, c_{yy}$) opposes whirl velocity and stabilizes the rotor, while the **skew-symmetric cross-coupled stiffness** $Q = \frac{1}{2}(k_{xy} - k_{yx})$ drives forward whirl and destabilizes the rotor. Stability depends on whether $\omega(c_{xx} + c_{yy})$ beats $(k_{xy} - k_{yx})$. *(Childs, Ch. 3)*

![[rotor-04-bearing-coefficients-locus.webp|480]]
*Journal static equilibrium locus inside the radial clearance circle (left, showing Worked Example 4 at $\varepsilon = 0.67, \phi_0 = 41.3^\circ$) and tangential force balance on a forward whirl orbit (right), contrasting destabilizing cross-coupled stiffness $+k_{xy}A$ against stabilizing direct damping $-c_d\omega A$.*

> [!example] Worked Example 4. Journal bearing Sommerfeld number, eight coefficients, and cycle energy
> **Problem.** A plain cylindrical journal bearing ($D = 100\ \text{mm}$, $L = 50\ \text{mm}$, $L/D = 0.5$, radial clearance $C_r = 75.0\ \mu\text{m}$) supports a steady downward load $W = 12{,}000\ \text{N}$ at $N = 3600\ \text{rpm}$ with ISO VG 32 oil ($\mu = 0.0150\ \text{Pa}\cdot\text{s}$). **(a)** Calculate the unit load $P$, Sommerfeld number $S$, Ocvirk eccentricity ratio $\varepsilon$, attitude angle $\phi_0$, and minimum film thickness $h_{\min}$. **(b)** Given dimensionless bearing coefficients at this operating point of $K_{xx} = 1.50$, $K_{xy} = 2.10$, $K_{yx} = -0.80$, $K_{yy} = 3.20$, $C_{xx} = 1.60$, $C_{xy} = C_{yx} = 1.10$, and $C_{yy} = 3.80$, compute the dimensional stiffness and damping coefficients. **(c)** For a forward circular orbit of radius $A = 10.0\ \mu\text{m}$ at sub-synchronous whirl frequency $\omega = 0.45\,\Omega$, calculate the destabilizing energy input and damping energy dissipation per cycle. *(Board-format synthesis from Childs, Ch. 3; Friswell et al., Sec. 5.5)*
>
> **Basis.** Ocvirk short-bearing relation ($L/D = 0.5$), linearized small-perturbation force model.
>
> **Step 1. Compute unit load, Sommerfeld number, and Ocvirk equilibrium point.**
> $$P = \frac{W}{LD} = \frac{12{,}000\ \text{N}}{(0.050\ \text{m})(0.100\ \text{m})} = 2.400 \times 10^6\ \text{Pa} = 2.400\ \text{MPa}$$
> $$N_s = \frac{3600\ \text{rpm}}{60\ \text{s/min}} = 60.0\ \text{rev/s}, \qquad \Omega = 2\pi(60.0) = 376.99\ \text{rad/s}$$
> $$S = \frac{\mu N_s}{P}\left(\frac{R}{C_r}\right)^2 = \frac{(0.0150\ \text{Pa}\cdot\text{s})(60.0\ \text{s}^{-1})}{2.400 \times 10^6\ \text{Pa}}\left(\frac{0.050\ \text{m}}{75.0 \times 10^{-6}\ \text{m}}\right)^2 = 0.1667$$
> Solving $S(L/D)^2 = 0.1667(0.5)^2 = 0.04167 = (1 - \varepsilon^2)^2 / [\pi\varepsilon\sqrt{\pi^2(1 - \varepsilon^2) + 16\varepsilon^2}]$ numerically gives $\varepsilon = 0.6662$:
> $$\phi_0 = \arctan\!\left(\frac{\pi\sqrt{1 - 0.6662^2}}{4(0.6662)}\right) = 41.32^\circ$$
> $$h_{\min} = C_r(1 - \varepsilon) = (75.0\ \mu\text{m})(1 - 0.6662) = 25.03\ \mu\text{m}$$
>
> **Step 2. Scale dimensionless coefficients to dimensional units.**
> $$\frac{W}{C_r} = \frac{12{,}000\ \text{N}}{75.0 \times 10^{-6}\ \text{m}} = 160.0\ \text{MN/m}, \qquad \frac{W}{C_r\Omega} = \frac{160.0 \times 10^6\ \text{N/m}}{376.99\ \text{rad/s}} = 424.41\ \text{kN}\cdot\text{s/m}$$
> - Stiffnesses: $k_{xx} = 240.0\ \text{MN/m}$, $k_{xy} = 336.0\ \text{MN/m}$, $k_{yx} = -128.0\ \text{MN/m}$, $k_{yy} = 512.0\ \text{MN/m}$.
> - Dampings: $c_{xx} = 679.1\ \text{kN}\cdot\text{s/m}$, $c_{xy} = c_{yx} = 466.9\ \text{kN}\cdot\text{s/m}$, $c_{yy} = 1612.8\ \text{kN}\cdot\text{s/m}$.
>
> **Step 3. Evaluate energy balance per cycle at $\omega = 0.45\,\Omega = 169.65\ \text{rad/s}$.**
> $$W_{\text{destab}} = \pi A^2 (k_{xy} - k_{yx}) = \pi(10.0 \times 10^{-6}\ \text{m})^2\big[336.0 - (-128.0)\big] \times 10^6\ \text{N/m} = 145.8\ \text{mJ/cycle}$$
> $$W_{\text{damp}} = \pi A^2 \omega (c_{xx} + c_{yy}) = \pi(10.0 \times 10^{-6}\ \text{m})^2(169.65\ \text{rad/s})(679.06 + 1612.77) \times 10^3\ \text{N}\cdot\text{s/m} = 122.1\ \text{mJ/cycle}$$
> $$W_{\text{net}} = 145.8 - 122.1 = +23.6\ \text{mJ/cycle} > 0$$
> Because $W_{\text{net}} > 0$, this sub-synchronous circular whirl gains energy from the oil film at $3600\ \text{rpm}$.
>
> > [!success] Answer
> > **(a)** $P = 2.40\ \text{MPa}$, $S = 0.167$, $\varepsilon = 0.666$, $\phi_0 = 41.3^\circ$, $h_{\min} = 25.0\ \mu\text{m}$.
> > **(b)** $k_{xx} = 240$, $k_{xy} = 336$, $k_{yx} = -128$, $k_{yy} = 512\ \text{MN/m}$; $c_{xx} = 679$, $c_{xy} = c_{yx} = 467$, $c_{yy} = 1613\ \text{kN}\cdot\text{s/m}$.
> > **(c)** $W_{\text{destab}} = 145.8\ \text{mJ/cycle}$, $W_{\text{damp}} = 122.1\ \text{mJ/cycle}$, $W_{\text{net}} = +23.6\ \text{mJ/cycle}$ (**net destabilizing**).

---

## 5. Oil whirl and oil whip instability

Forced unbalance resonance is bounded and predictable: amplitude spikes as the rotor passes $N_{cr}$ and drops safely once speed moves past it, and precision balancing shrinks the peak. **Rotordynamic instability** behaves completely differently. Above a specific **threshold speed of instability** $\Omega_{\text{th}}$, a tiny random disturbance grows exponentially into a large, violent, sub-synchronous forward orbit fed directly by the drive motor's rotational energy. Increasing speed further makes it worse rather than better, and **re-balancing the rotor will not cure it**. *(Muszynska, Ch. 4, pp. 210 to 252; Bently & Hatch, Ch. 10)*

### 5.1 Fluid circumferential velocity ratio ($\lambda$) and oil whirl

Consider the oil trapped in the thin clearance gap between a stationary bearing shell (tangential velocity $0$) and a spinning shaft surface (tangential velocity $R\Omega$). In ideal Couette shear flow, the average circumferential velocity of the oil is exactly half the shaft surface speed ($0.50\,R\Omega$). Real bearings experience axial end leakage and pressure gradients that slow the average oil swirl slightly below $0.50$. Agnes Muszynska defined this key parameter as the **fluid circumferential average velocity ratio $\lambda$**, which typically lies between **$0.42$ and $0.48$** for plain cylindrical bearings *(Muszynska, Sec. 4.2)*:

$$\omega_{\text{whirl}} \approx \lambda \Omega \qquad (\lambda \approx 0.42\ \text{to}\ 0.48)$$

As long as the fluid wedge orbits forward at $\lambda\Omega$, any shaft perturbation near that frequency rides the pressure wave with minimal resistance. In the FFT spectrum (introduced in Section 7.1 of [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]]), **oil whirl** appears as a sub-synchronous forward peak at $0.42\times$ to $0.48\times$ that **tracks shaft speed linearly** as $N$ increases.

### 5.2 Complex eigenvalues and oil whip lock-in

In a complex-coordinate Jeffcott rotor with direct damping $c$ and fluid-film cross-coupled stiffness $q(\Omega) = \lambda c \Omega$ (from Muszynska's linearized fluid force $F_{\text{fluid}} = c(\dot{z} - j\lambda\Omega z)$), the free lateral equation of motion is *(Muszynska, Sec. 4.3; Childs, Ch. 1)*:

$$m\ddot{z} + c\dot{z} + \big(k - j\,q(\Omega)\big)z = 0$$

Seeking free solutions $z(t) = Z_0 e^{s t}$ yields complex eigenvalues $s = \sigma + j\omega_d$, where $\sigma$ is the real **growth/decay rate** ($\text{s}^{-1}$) and $\omega_d$ is the damped whirl frequency ($\text{rad/s}$):
- If $\sigma < 0$: perturbations decay exponentially (**stable**).
- If $\sigma = 0$: neutral stability boundary (**instability threshold** $\Omega_{\text{th}}$).
- If $\sigma > 0$: perturbations grow exponentially (**unstable** and expand into a nonlinear limit cycle bounded by bearing clearance).

Rotordynamics standards express stability using the **logarithmic decrement $\delta$** *(API 617, Sec. 4.8.5; Childs, Ch. 1)*:

$$\delta = -\frac{2\pi\sigma}{\omega_d} \approx 2\pi\zeta_{\text{eff}}$$

Substituting the neutral stability condition $s = j\omega_{\text{th}}$ into $m s^2 + c s + (k - j\lambda c \Omega) = 0$ and separating real and imaginary parts gives the exact stability threshold:
- Real part: $-m\omega_{\text{th}}^2 + k = 0 \implies \omega_{\text{th}} = \sqrt{k/m} = \omega_{n,1}$
- Imaginary part: $c\omega_{\text{th}} - \lambda c \Omega_{\text{th}} = 0 \implies \Omega_{\text{th}} = \dfrac{\omega_{n,1}}{\lambda} \approx 2.0\,\omega_{cr,1}\ \text{to}\ 2.4\,\omega_{cr,1}$

For a general eight-coefficient bearing, J. W. Lund generalized $\lambda$ into the **Whirl Frequency Ratio ($\text{WFR}$)**, defined as the ratio of the whirl frequency at instability onset to the threshold spin speed ($\text{WFR} = \omega_{\text{th}}/\Omega_{\text{th}}$). Plain cylindrical bearings exhibit $\text{WFR} \approx 0.50$, which caps their stable speed near **$2 N_{cr,1}$**.

> [!info] Oil whip
> **Oil whip** is a violent, self-excited forward lateral instability that occurs when a rotor supported on plain fluid-film bearings exceeds roughly twice its first critical speed ($N \ge N_{cr,1}/\lambda \approx 2 N_{cr,1}$).
>
> Once the rising oil-whirl frequency $\lambda N$ reaches the rotor's first bending natural frequency $f_{cr,1}$, the fluid excitation **locks onto $f_{cr,1}$** and stays fixed at $f_{cr,1}$ regardless of how much higher shaft speed rises. Amplitude jumps abruptly to fill the bearing clearance, often causing immediate babbitt wipe or seal rub.
>
> Threshold speed: $N_{\text{th}} = \dfrac{N_{cr,1}}{\lambda} = \dfrac{N_{cr,1}}{\text{WFR}} \approx 2 N_{cr,1}$
>
> *(Muszynska, Sec. 4.5; Bently & Hatch, Ch. 10)*

> [!tip] Quick fact
> **API 617** requires every forward-whirl mode of a centrifugal compressor to maintain a minimum **logarithmic decrement $\delta \ge +0.10$** (including destabilizing seal and aerodynamic cross-coupling) across the entire operating envelope. A positive $\delta$ below $0.10$ is marginally stable and fails acceptance. *(API 617, Sec. 4.8.5)*

![[rotor-05-oil-whirl-whip-waterfall.webp|480]]
*Speed-frequency transition from $0.46\times$ oil whirl to constant-frequency oil whip locked at $f_{cr,1} = 59.9\ \text{Hz}$ above $N_{\text{th}} = 7814\ \text{rpm}$ (top), paired with the forward-mode logarithmic decrement $\delta$ crossing API 617's $+0.10$ limit and dropping below zero at $N_{\text{th}}$ (bottom). Computed for Worked Example 5.*

> [!example] Worked Example 5. Oil whirl tracking, oil whip onset speed, and logarithmic decrement
> **Problem.** A symmetric centrifugal compressor rotor has modal mass $m = 120\ \text{kg}$, first bending stiffness $k = 1.70 \times 10^7\ \text{N/m}$, and plain cylindrical journal bearings providing effective direct damping $c = 4500\ \text{N}\cdot\text{s/m}$ with fluid circumferential average velocity ratio $\lambda = 0.46$. **(a)** Compute the first critical speed $N_{cr,1}$ and the oil-whip instability threshold speed $N_{\text{th}}$. **(b)** Compute the forward-mode complex eigenvalue $s = \sigma + j\omega_d$ and logarithmic decrement $\delta$ at $6000\ \text{rpm}$ and at $8500\ \text{rpm}$, and check API 617 stability compliance ($\delta \ge 0.10$). *(Board-format synthesis from Muszynska, Sec. 4.3; API 617)*
>
> **Basis.** Linearized isotropic rotor-bearing model $m\ddot{z} + c\dot{z} + (k - j\lambda c\Omega)z = 0$, forward whirl root ($\text{Im}(s) > 0$).
>
> **Step 1. Compute first critical speed and whip onset threshold.**
> $$\omega_{n,1} = \sqrt{\frac{k}{m}} = \sqrt{\frac{1.70 \times 10^7\ \text{N/m}}{120\ \text{kg}}} = 376.39\ \text{rad/s} \implies N_{cr,1} = \frac{30(376.39)}{\pi} = 3594.2\ \text{rpm}\ (f_{cr,1} = 59.90\ \text{Hz})$$
> $$\Omega_{\text{th}} = \frac{\omega_{n,1}}{\lambda} = \frac{376.39\ \text{rad/s}}{0.46} = 818.23\ \text{rad/s} \implies N_{\text{th}} = \frac{30(818.23)}{\pi} = 7813.5\ \text{rpm} = 2.174\,N_{cr,1}$$
>
> **Step 2. Solve the complex characteristic quadratic at $N = 6000\ \text{rpm}$.**
> $$\Omega = \frac{2\pi(6000\ \text{rpm})}{60\ \text{s/min}} = 628.32\ \text{rad/s}$$
> $$q = \lambda c \Omega = (0.46)(4500\ \text{N}\cdot\text{s/m})(628.32\ \text{rad/s}) = 1.3006 \times 10^6\ \text{N/m}$$
> $$120 s^2 + 4500 s + (1.70 \times 10^7 - j\,1.3006 \times 10^6) = 0$$
> Solving via the complex quadratic formula for the forward root ($\omega_d > 0$):
> $$s_{\text{FW}} = -4.345 + j\,376.19\ \text{rad/s} \quad (f_d = 59.87\ \text{Hz})$$
> $$\delta = -\frac{2\pi(-4.345)}{376.19} = +0.0726$$
> The rotor is linearly stable ($\sigma < 0$), but $\delta = 0.073 < 0.10$, so it **fails** API 617's stability margin even at $6000\ \text{rpm}$.
>
> **Step 3. Solve at $N = 8500\ \text{rpm}$ (above threshold).**
> $$\Omega = \frac{2\pi(8500\ \text{rpm})}{60\ \text{s/min}} = 890.12\ \text{rad/s}, \qquad q = (0.46)(4500)(890.12) = 1.8425 \times 10^6\ \text{N/m}$$
> $$s_{\text{FW}} = +1.643 + j\,376.47\ \text{rad/s} \quad (f_d = 59.92\ \text{Hz})$$
> $$\delta = -\frac{2\pi(+1.643)}{376.47} = -0.0274$$
> Because $\sigma > 0$ ($\delta < 0$), the rotor is **unstable** and locks into oil whip at $59.9\ \text{Hz}$.
>
> > [!success] Answer
> > **(a)** $N_{cr,1} = 3594\ \text{rpm}$ ($59.9\ \text{Hz}$); oil-whip onset $N_{\text{th}} = 7814\ \text{rpm}$ ($2.17\,N_{cr,1}$).
> > **(b)** At $6000\ \text{rpm}$: $s = -4.35 + j\,376.2\ \text{rad/s}$, $\delta = +0.073$ (stable, **fails** API 617 $\delta \ge 0.10$). At $8500\ \text{rpm}$: $s = +1.64 + j\,376.5\ \text{rad/s}$, $\delta = -0.027$ (**unstable oil whip** locked at $59.9\ \text{Hz}$).

---

## 6. Other self-excitation mechanisms and engineering cures for instability

Replacing a plain journal bearing does not always guarantee stability on a high-pressure compressor or steam turbine, because oil wedges are not the only source of tangential cross-coupled forces. Any mechanism that generates a follower force pushing the whirling rotor in its direction of precession can drive $\delta$ negative. *(Childs, Ch. 4, pp. 227 to 255; Vance, Ch. 6)*

### 6.1 Non-bearing self-excitation mechanisms

| Mechanism | Physical source | Direction & speed trigger | Classic engineering cure |
|---|---|---|---|
| **Internal shaft damping (hysteresis / shrink-fit slip)** | Micro-slip at interference-fit impeller hubs or splines creates internal damping rotating *with* the shaft | **Forward whirl** only when operating **above** $N_{cr,1}$ ($\Omega > \omega_{cr,1}$); stabilizing below $N_{cr,1}$ | Reduce shrink-fit contact length, add external bearing damping, avoid loose splines |
| **Alford / Thomas aerodynamic force** | Eccentric turbine or compressor rotor narrows tip clearance on one side, raising local blade efficiency and tangential blade force on the tight side | **Forward whirl** in turbines ($\beta > 0$); scales with stage torque $T$ | Shrouded blades, tighter concentricity, higher bearing damping |
| **Labyrinth seal swirl** | Process gas enters annular seals with high circumferential preswirl, acting like a gas journal bearing | **Forward whirl** at high pressure ratios (centrifugal compressors, balance pistons) | **Swirl brakes** (inlet vanes), shunt injection, **hole-pattern / honeycomb damper seals** |
| **Dry friction rotor-stator rub** | Heavy intermittent or full annular contact between rotor and stationary seal/casing; friction pulls against spin | **Backward whip** (often destructive, bouncing at shaft natural frequency or sub-harmonics $1/2\times, 1/3\times$) | Increase clearances, restore alignment, use abradable seal materials |

The **Thomas-Alford aerodynamic cross-coupled stiffness** $Q_{\text{aero}}$ for a single axial turbine or compressor stage is estimated from stage torque $T = P/\Omega$, blade pitch diameter $D_p$, and blade height $H$ *(Vance, Ch. 6; API 617)*:

$$Q_{\text{aero}} = k_{xy,\text{aero}} = \frac{\beta\,T}{D_p H}$$

where $\beta$ is the aerodynamic efficiency-clearance sensitivity factor (typically $1.5$ to $3.0$ for unshrouded turbine stages, with $\beta \approx 2.0$ commonly used in preliminary API Level I screening). For a rotor vibrating at damped frequency $\omega_d$ with total direct damping $C_{\text{direct}}$ and total cross-coupled stiffness $Q_{\text{tot}} = Q_{\text{brg}} + Q_{\text{aero}} + Q_{\text{seal}}$, the **effective damping** and approximate logarithmic decrement are:

$$C_{\text{eff}} = C_{\text{direct}} - \frac{Q_{\text{tot}}}{\omega_d}, \qquad \delta \approx 2\pi\zeta_{\text{eff}} = \frac{\pi C_{\text{eff}}}{m_{\text{mod}}\,\omega_d}$$

> [!tip] Quick fact
> **Internal (rotating) damping** from shaft hysteresis or shrink-fit friction stabilizes a rotor below its first critical speed ($\Omega < \omega_{cr,1}$) but **destabilizes** it above $N_{cr,1}$, because the shaft spins faster than the whirl orbit and internal friction drags the bow forward. **External (stationary) damping** from bearings and squeeze-film dampers always stabilizes at every speed. *(Friswell et al., Sec. 3.7; Vance, Ch. 6)*

### 6.2 Anti-whirl bearing designs and damping hardware

Engineers raise the stability threshold speed $\Omega_{\text{th}}$ by disrupting the uniform $360^\circ$ circumferential oil wedge or adding stationary damping *(Childs, Ch. 3; Bently & Hatch, Ch. 10)*:

1. **Increase bearing unit load / eccentricity ($\varepsilon > 0.70$):** Narrowing bearing length $L$ or lowering oil viscosity (warmer oil, within film-thickness limits) raises $\varepsilon$, which breaks oil-film symmetry and pushes $\Omega_{\text{th}}$ upward on plain bearings.
2. **Elliptical (lemon-bore) and multi-lobe bearings:** Machining two or three offset arcs into the stationary shell creates converging preloaded wedges even at light load and lower $\text{WFR}$ to roughly $0.35$ to $0.45$.
3. **Pressure-dam (step) bearings:** Cutting a pocket and sharp step into the unloaded top half generates a downward hydrodynamic force that artificially preloads the journal into a higher, more stable eccentricity.
4. **Tilting-pad journal bearings (TPJBs):** Replacing the solid shell with 4 or 5 individually pivoted pads allows each pad to tilt freely to face the journal. Because a free pivot cannot sustain a net moment, each pad's reaction force points radially through the pivot, driving **cross-coupled stiffness nearly to zero ($k_{xy} \approx k_{yx} \approx 0 \implies \text{WFR} = 0$)**. Tilting-pad bearings are the standard anti-whirl bearing on API 617 compressors and high-speed turbines.
5. **Squeeze-film dampers (SFDs):** Used around rolling-element bearings in aero gas turbines, a non-rotating oil annulus around the outer race squeezes radially without spinning to supply pure stationary damping with zero oil-whirl cross-coupling.

![[rotor-06-bearing-stability-comparison.webp|480]]
*Cross-section schematics of plain cylindrical, elliptical (lemon-bore), pressure-dam, and 5-pad tilting-pad journal bearings (left), alongside their dimensionless instability threshold boundaries $\Omega_{\text{th}}/\omega_{n,1}$ vs. Sommerfeld number $S$ (right). Adapted from Childs (Ch. 3) and Vance (Ch. 5).*

> [!example] Worked Example 6. Alford aerodynamic cross-coupling and tilting-pad bearing upgrade
> **Problem.** A high-pressure steam turbine stage delivers $P = 15.0\ \text{MW}$ at $N = 3600\ \text{rpm}$ with blade pitch diameter $D_p = 0.850\ \text{m}$, blade height $H = 0.080\ \text{m}$, and Alford sensitivity factor $\beta = 2.0$. The turbine rotor's first forward bending mode has modal mass $m_{\text{mod}} = 450\ \text{kg}$ and damped natural frequency $\omega_d = 250.0\ \text{rad/s}$. **(a)** Compute the Alford aerodynamic cross-coupled stiffness $Q_{\text{aero}}$. **(b)** With plain cylindrical bearings contributing $Q_{\text{brg}} = 1.60\ \text{MN/m}$ and direct damping $C_{\text{brg}} = 12{,}000\ \text{N}\cdot\text{s/m}$, evaluate effective damping $C_{\text{eff}}$ and log decrement $\delta$. **(c)** Re-evaluate after retrofitting 5-pad tilting-pad bearings ($Q_{\text{brg}} = 0$, $C_{\text{brg}} = 14{,}000\ \text{N}\cdot\text{s/m}$) and verify API 617 compliance ($\delta \ge 0.10$). *(Board-format synthesis from Vance, Ch. 6; API 617)*
>
> **Basis.** Single-mode effective damping approximation $C_{\text{eff}} = C_{\text{brg}} - Q_{\text{tot}}/\omega_d$, $\delta \approx \pi C_{\text{eff}}/(m_{\text{mod}}\omega_d)$.
>
> **Step 1. Compute stage torque and Alford cross-coupled stiffness.**
> $$\Omega = \frac{2\pi(3600\ \text{rpm})}{60\ \text{s/min}} = 376.99\ \text{rad/s}$$
> $$T = \frac{P}{\Omega} = \frac{15.0 \times 10^6\ \text{W}}{376.99\ \text{rad/s}} = 39{,}789\ \text{N}\cdot\text{m}$$
> $$Q_{\text{aero}} = \frac{\beta T}{D_p H} = \frac{(2.0)(39{,}789\ \text{N}\cdot\text{m})}{(0.850\ \text{m})(0.080\ \text{m})} = 1.170 \times 10^6\ \text{N/m} = 1.170\ \text{MN/m}$$
>
> **Step 2. Evaluate stability with plain cylindrical bearings.**
> $$Q_{\text{tot}} = Q_{\text{aero}} + Q_{\text{brg}} = 1.170\ \text{MN/m} + 1.600\ \text{MN/m} = 2.770\ \text{MN/m}$$
> $$C_{\text{eff}} = C_{\text{brg}} - \frac{Q_{\text{tot}}}{\omega_d} = 12{,}000\ \text{N}\cdot\text{s/m} - \frac{2.770 \times 10^6\ \text{N/m}}{250.0\ \text{rad/s}} = 12{,}000 - 11{,}081 = 919\ \text{N}\cdot\text{s/m}$$
> $$\delta = \frac{\pi C_{\text{eff}}}{m_{\text{mod}}\,\omega_d} = \frac{\pi(919\ \text{N}\cdot\text{s/m})}{(450\ \text{kg})(250.0\ \text{rad/s})} = +0.0257$$
> Marginally stable, but $\delta = 0.026 < 0.10$ (**FAILS** API 617).
>
> **Step 3. Re-evaluate with 5-pad tilting-pad bearings ($Q_{\text{brg}} = 0$).**
> $$Q_{\text{tot}} = Q_{\text{aero}} + 0 = 1.170\ \text{MN/m}$$
> $$C_{\text{eff}} = 14{,}000\ \text{N}\cdot\text{s/m} - \frac{1.170 \times 10^6\ \text{N/m}}{250.0\ \text{rad/s}} = 14{,}000 - 4681 = 9319\ \text{N}\cdot\text{s/m}$$
> $$\delta = \frac{\pi(9319\ \text{N}\cdot\text{s/m})}{(450\ \text{kg})(250.0\ \text{rad/s})} = +0.2602$$
> Since $\delta = 0.260 \ge 0.10$, the tilting-pad retrofit **PASSES** API 617 with ample stability margin.
>
> > [!success] Answer
> > **(a)** $Q_{\text{aero}} = 1.170\ \text{MN/m}$.
> > **(b)** Plain cylindrical bearings: $C_{\text{eff}} = 919\ \text{N}\cdot\text{s/m}$, $\delta = +0.026$ (**FAILS** API 617).
> > **(c)** Tilting-pad bearings: $C_{\text{eff}} = 9319\ \text{N}\cdot\text{s/m}$, $\delta = +0.260$ (**PASSES** API 617).

---

## 7. Rotordynamic balancing (rigid vs. flexible rotors) and field diagnostics

Even a perfectly stable machine on tilting-pad bearings will shake its foundation if its center of mass does not align with its spin axis. **Balancing** adds or removes small trial-verified correction weights so centrifugal forces cancel. How many balance planes you need depends directly on whether the rotor behaves as a **rigid body** or a **flexible bending beam** at operating speed. *(Friswell et al., Ch. 8, pp. 345 to 368; ISO 21940-11)*

### 7.1 Rigid vs. flexible rotors and ISO 21940-11 balance grades

- **Rigid rotor ($\Omega < 0.7\,\omega_{cr,1}$):** Shaft bending is negligible at service speed. Any arbitrary unbalance distribution reduces to one static force plus one couple, so balancing in **any two correction planes** at low speed remains balanced at every speed up to service speed.
- **Flexible rotor ($\Omega \ge 0.7\,\omega_{cr,1}$):** Shaft deflection changes the effective unbalance distribution as each bending mode excites. A rotor balanced in two planes at low speed can still bow severely at its first or second critical speed, requiring **multi-plane ($N + 2$ planes for $N$ flexible modes) high-speed balancing** via **modal balancing** or **multi-speed influence-coefficient balancing**. *(Friswell et al., Sec. 8.3)*

> [!info] ISO 21940-11 Balance Quality Grade ($G$)
> The **balance quality grade $G$** (formerly ISO 1940-1) sets the maximum permissible circumferential velocity of the rotor's mass center ($e_{\text{per}}\Omega$, in $\text{mm/s}$) at maximum continuous service speed $\Omega$.
>
> A smaller $G$ number denotes a tighter balance tolerance. Higher speeds require proportionally smaller permissible eccentricity $e_{\text{per}}$ to keep centrifugal forces bounded.
>
> Formula: $e_{\text{per}} = \dfrac{G}{\Omega}$ ($\text{mm}$, with $G$ in $\text{mm/s}$ and $\Omega$ in $\text{rad/s}$); total permissible residual unbalance $U_{\text{per}} = m\,e_{\text{per}}$
>
> Units: $e_{\text{per}}$ in $\mu\text{m}$ or $\text{mm}$; $U_{\text{per}}$ in $\text{g}\cdot\text{mm}$
>
> *(ISO 21940-11:2016)*

| ISO 21940-11 Grade | $G$ ($\text{mm/s}$) | Typical rotating machinery |
|---|---|---|
| **G 1.0** | $1.0$ | Precision grinding spindles, high-speed jet engine rotors |
| **G 2.5** | $2.5$ | Steam and gas turbines, turbo-generators, centrifugal compressors |
| **G 6.3** | $6.3$ | Centrifugal pumps, industrial fans, standard electric motors, flywheels |
| **G 16** | $16$ | Agricultural machinery, crushing equipment, heavy drive shafts |

### 7.2 Complex influence-coefficient trim balancing

Field trim balancing on a single plane requires **only two runs** (initial run + one trial-weight run) using a Keyphasor phase reference and complex phasors *(Friswell et al., Sec. 8.2; Bently & Hatch, Ch. 11)*:

1. Measure the initial $1\times$ vibration vector $\mathbf{V}_0$ (amplitude and phase angle).
2. Attach a known trial weight $\mathbf{W}_t$ (mass $m_t$ at angular location $\theta_t$) and measure the new $1\times$ vibration vector $\mathbf{V}_1$.
3. Compute the **influence coefficient** $\boldsymbol{\alpha}$ (vibration response per unit balance weight) and the required **correction weight** $\mathbf{W}_c$ (assuming the trial weight is removed before installing $\mathbf{W}_c$):

$$\Delta\mathbf{V} = \mathbf{V}_1 - \mathbf{V}_0, \qquad \boldsymbol{\alpha} = \frac{\Delta\mathbf{V}}{\mathbf{W}_t}, \qquad \mathbf{W}_c = -\frac{\mathbf{V}_0}{\boldsymbol{\alpha}} = -\mathbf{W}_t\frac{\mathbf{V}_0}{\mathbf{V}_1 - \mathbf{V}_0}$$

> [!tip] Quick fact
> In single-plane field balancing, a safe **trial weight** should produce a centrifugal force $m_t r_c \Omega^2$ of roughly **$5\%$ to $10\%$ of the static bearing load** (enough to shift $\mathbf{V}_0$ by at least $30\%$ in amplitude or $30^\circ$ in phase so measurement noise does not corrupt $\boldsymbol{\alpha}$). *(Bently & Hatch, Ch. 11)*

### 7.3 Field rotordynamic diagnostic plot matrix

| Diagnostic plot | Axes | Primary fault signatures |
|---|---|---|
| **Bode plot** | $1\times$ amplitude and phase vs. $N$ | Critical speed identification ($90^\circ$ phase crossing, $AF$ half-power width), slow-roll runout subtraction |
| **Polar (Nyquist) plot** | $1\times$ complex vector $(R, \phi)$ parameterized by $N$ | Circular resonance loops; thermal bow or cracked-shaft phase drift at constant speed |
| **X-Y Shaft orbit** | $x(t)$ vs. $y(t)$ with Keyphasor dot | Circular $1\times$ = unbalance; banana/figure-8 = misalignment/preload; internal loops with shifting dot = oil whirl/whip |
| **Shaft centerline plot** | Static DC gap $(x_{\text{DC}}, y_{\text{DC}})$ vs. $N$ | Tracks journal rise along the clearance semicircle; verifies normal hydrodynamic lift vs. bearing wear or rub |
| **Cascade / waterfall plot** | FFT spectra stacked vs. $N$ | Diagonal $1\times$ ridge = unbalance; diagonal $0.45\times$ ridge = oil whirl; vertical constant-$f_{cr,1}$ wall = oil whip |

![[rotor-07-balancing-vectors-iso.webp|480]]
*Complex phasor construction for single-plane influence-coefficient trim balancing (left, Worked Example 7b) paired with ISO 21940-11 permissible specific unbalance $e_{\text{per}} = G/\Omega$ vs. maximum service speed for grades G1.0, G2.5, and G6.3 (right, Worked Example 7a).*

> [!example] Worked Example 7. ISO 21940-11 balance tolerance and single-plane complex trim balancing
> **Problem.** **(a)** A $320\ \text{kg}$ rigid centrifugal compressor rotor operates at $N = 6000\ \text{rpm}$ and must meet **ISO 21940-11 Grade G2.5**. Find the permissible specific unbalance $e_{\text{per}}$ ($\mu\text{m}$), total permissible residual unbalance $U_{\text{per}}$ ($\text{g}\cdot\text{mm}$), and maximum allowable residual mass per plane (symmetric two-plane split) at correction radius $r_c = 180\ \text{mm}$. **(b)** During field trim balancing of a fan rotor, the initial $1\times$ vibration is $\mathbf{V}_0 = 68.0\ \mu\text{m}\ \text{pk-pk} \angle 40.0^\circ$. Adding a trial weight $\mathbf{W}_t = 12.0\ \text{g} \angle 120.0^\circ$ changes the $1\times$ reading to $\mathbf{V}_1 = 46.0\ \mu\text{m}\ \text{pk-pk} \angle 155.0^\circ$. Remove the trial weight and compute the exact correction weight $\mathbf{W}_c$ (mass and angle). *(Board-format synthesis from ISO 21940-11; Friswell et al., Sec. 8.2)*
>
> **Basis.** Linear rotor response, symmetric two-plane split ($U_{\text{plane}} = U_{\text{per}}/2$), standard counter-clockwise angle convention.
>
> **Step 1. Compute ISO 21940-11 G2.5 permissible unbalance (Part a).**
> $$\Omega = \frac{2\pi(6000\ \text{rpm})}{60\ \text{s/min}} = 628.32\ \text{rad/s}$$
> $$e_{\text{per}} = \frac{G}{\Omega} = \frac{2.5\ \text{mm/s}}{628.32\ \text{rad/s}} = 3.979 \times 10^{-3}\ \text{mm} = 3.98\ \mu\text{m}$$
> $$U_{\text{per}} = m\,e_{\text{per}} = (320{,}000\ \text{g})(3.979 \times 10^{-3}\ \text{mm}) = 1273.2\ \text{g}\cdot\text{mm}$$
> $$U_{\text{plane}} = \frac{1273.2\ \text{g}\cdot\text{mm}}{2} = 636.6\ \text{g}\cdot\text{mm}, \qquad m_{\text{per,plane}} = \frac{636.6\ \text{g}\cdot\text{mm}}{180\ \text{mm}} = 3.54\ \text{g}$$
>
> **Step 2. Compute trial-weight effect $\Delta\mathbf{V}$ and influence coefficient $\boldsymbol{\alpha}$ (Part b).**
> $$\mathbf{V}_0 = 68.0(\cos 40^\circ + j\sin 40^\circ) = 52.09 + j\,43.71\ \mu\text{m}$$
> $$\mathbf{V}_1 = 46.0(\cos 155^\circ + j\sin 155^\circ) = -41.69 + j\,19.44\ \mu\text{m}$$
> $$\Delta\mathbf{V} = \mathbf{V}_1 - \mathbf{V}_0 = (-41.69 - 52.09) + j(19.44 - 43.71) = -93.78 - j\,24.27\ \mu\text{m} = 96.87\ \mu\text{m} \angle 194.51^\circ$$
> $$\boldsymbol{\alpha} = \frac{\Delta\mathbf{V}}{\mathbf{W}_t} = \frac{96.87\ \mu\text{m}\angle 194.51^\circ}{12.0\ \text{g}\angle 120.0^\circ} = 8.073\ \frac{\mu\text{m}}{\text{g}} \angle 74.51^\circ$$
>
> **Step 3. Solve for the correction weight $\mathbf{W}_c$.**
> $$\mathbf{W}_c = -\frac{\mathbf{V}_0}{\boldsymbol{\alpha}} = \frac{68.0\ \mu\text{m}\angle (40.0^\circ + 180^\circ)}{8.073\ (\mu\text{m/g})\angle 74.51^\circ} = 8.42\ \text{g} \angle 145.49^\circ$$
>
> > [!success] Answer
> > **(a)** $e_{\text{per}} = 3.98\ \mu\text{m}$, $U_{\text{per}} = 1273\ \text{g}\cdot\text{mm}$ ($637\ \text{g}\cdot\text{mm/plane}$) (at most **$3.54\ \text{g}$ per plane** at $r_c = 180\ \text{mm}$).
> > **(b)** Remove the $12.0\ \text{g}$ trial weight and install **$\mathbf{W}_c = 8.42\ \text{g}$ at $145.5^\circ$**.

---

## 8. Self-checks

> [!question]- 1. Why does a supercritical Jeffcott rotor ($r \gg 1$) run more smoothly than it does at its critical speed, and where does the heavy spot sit relative to the shaft centerline?
> > [!success]- Answer
> > Above $N_{cr}$, phase lag shifts toward $180^\circ$ and moves the heavy spot to the **inside** of the whirl orbit. As $r \to \infty$, $R \to e$ so the center of mass $G$ aligns with the bearing axis (supercritical self-centering) without the $1/(2\zeta)$ resonance amplification.

> [!question]- 2. Why is backward synchronous whirl between split anisotropic critical speeds more damaging to shaft fatigue life than forward synchronous whirl of the same amplitude?
> > [!success]- Answer
> > In forward circular synchronous whirl, the bent shaft holds a steady deflection relative to the spinning shaft so the fiber experiences static bending stress. In backward synchronous whirl ($-\Omega$ orbit vs. $+\Omega$ spin), every outer shaft fiber cycles between tension and compression at $2\Omega$ and accelerates high-cycle bending fatigue.

> [!question]- 3. Why does a thin circular disk ($I_p = 2 I_t$) in a pure conical tilting mode have no forward synchronous ($1\times$) critical speed?
> > [!success]- Answer
> > Setting $\omega = \Omega$ in $\omega^2 - \alpha\Omega\omega - \omega_0^2 = 0$ gives $(1 - \alpha)\Omega^2 = \omega_0^2$. For a thin disk, $\alpha = I_p/I_t = 2 > 1$, so $(1 - \alpha)$ is negative and no real $\Omega$ exists: gyroscopic stiffening raises $\omega_{\text{FW}}(\Omega)$ faster than the $1\times$ excitation line.

> [!question]- 4. A compressor running on plain cylindrical journal bearings shows a $0.45\times$ sub-synchronous peak that climbs linearly with speed, then suddenly locks at $58\ \text{Hz}$ and triples in amplitude above $7800\ \text{rpm}$. What happened, and will precision balancing fix it?
> > [!success]- Answer
> > The machine transitioned from **oil whirl** (tracking $0.45\times N$) to **oil whip** locked onto its first critical speed ($f_{cr,1} = 58\ \text{Hz}$, onset near $2 \times 58\ \text{Hz} \approx 7000\text{ to }7800\ \text{rpm}$). Precision balancing will **not** cure oil whip because fluid-film cross-coupled stiffness drives the self-excited instability independently of mass unbalance.

> [!question]- 5. How does internal shaft hysteresis damping behave differently below vs. above the first critical speed?
> > [!success]- Answer
> > Below $N_{cr,1}$ ($\Omega < \omega_{cr,1}$), internal damping dissipates whirl energy and is stabilizing. Above $N_{cr,1}$ ($\Omega > \omega_{cr,1}$), the shaft spins faster than the forward whirl orbit, so internal friction drags the bowed shaft forward and injects destabilizing energy into the orbit.

> [!question]- 6. Physically, why do tilting-pad journal bearings eliminate oil whirl and oil whip?
> > [!success]- Answer
> > Each bearing pad is mounted on a pivot that cannot support a moment, forcing the hydrodynamic film resultant on each pad to pass radially through the pivot center. This eliminates the net tangential cross-coupled stiffness ($k_{xy} \approx k_{yx} \approx 0$) and sets the whirl frequency ratio $\text{WFR}$ to zero.

> [!question]- 7. A flexible turbine rotor is balanced to ISO G2.5 on a low-speed ($600\ \text{rpm}$) two-plane balancing machine, yet vibrates severely when run up to $9000\ \text{rpm}$ past its first critical speed ($4200\ \text{rpm}$). Why?
> > [!success]- Answer
> > Low-speed two-plane balancing cancels only the rigid-body static force and couple. At $4200\ \text{rpm}$ and $9000\ \text{rpm}$, shaft bending excites the first and second flexural modes, where midspan unbalance and end-plane weights no longer cancel along the curved mode shape; high-speed multi-plane or modal balancing is required.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Jeffcott synchronous response and amplification factor
- **Spot it:** Single-mass rotor on flexible shaft with $m, k, c, e$ and spin speed $N$ (rpm); asks for $N_{cr}$, whirl radius $R$, phase lag $\phi$, or $AF$.
- **3-Minute Steps:**
  1. Compute $\omega_n = \sqrt{k/m}$, $N_{cr} = 30\omega_n/\pi$, and $\zeta = c/(2\sqrt{km})$.
  2. Compute $r = N/N_{cr}$ and $R = e\,r^2 / \sqrt{(1 - r^2)^2 + (2\zeta r)^2}$ (multiply by $2$ if peak-to-peak is asked).
  3. Compute $\phi = \text{atan2}(2\zeta r,\ 1 - r^2)$ (watch quadrant: $\phi > 90^\circ$ whenever $r > 1$).
  4. Estimate $AF \approx 1/(2\zeta)$ (well-damped under API 617 if $AF < 2.5$).
- **Traps & conventions:** Confusing 0-to-peak whirl radius $R$ with peak-to-peak proximity-probe reading $2R$; forgetting $\phi$ jumps past $90^\circ$ above $N_{cr}$.
- **Sanity check:** At $r = 1$, $R/e = 1/(2\zeta)$ and $\phi = 90^\circ$; as $r \gg 1$, $R/e \to 1$ and $\phi \to 180^\circ$.

### Pattern 2: Anisotropic split critical speeds and backward whirl
- **Spot it:** Different horizontal and vertical support stiffnesses $k_x \ne k_y$; asks for split criticals, orbit axes, or whirl direction.
- **3-Minute Steps:**
  1. Compute $N_{cx} = \frac{30}{\pi}\sqrt{k_x/m}$ and $N_{cy} = \frac{30}{\pi}\sqrt{k_y/m}$.
  2. Any speed strictly between $N_{cx}$ and $N_{cy}$ (with light damping) produces **backward synchronous whirl**.
  3. For exact orbit decomposition, form complex phasors $Z_x, Z_y$ and compute $R_f = \frac{1}{2}(Z_x + j Z_y)$, $R_b = \frac{1}{2}(Z_x^* + j Z_y^*)$.
  4. Semi-major axis $a = |R_f| + |R_b|$; semi-minor $b = \big||R_f| - |R_b|\big|$; backward if $|R_b| > |R_f|$.
- **Traps & conventions:** Using $F_y = F_0$ instead of $-j F_0$ for $\sin(\Omega t)$ relative to $\cos(\Omega t)$, which reverses forward and backward labels.
- **Sanity check:** For $k_x = k_y$ and $c_x = c_y$, $Z_y = -j Z_x \implies R_b = 0$ (pure forward circle).

### Pattern 3: Gyroscopic conical critical speeds and API 617 separation margin
- **Spot it:** Overhung disk or drum with $I_p, I_t, k_\theta$ (or Campbell diagram) plus operating range $[N_{\min}, N_{\max}]$ and $AF$.
- **3-Minute Steps:**
  1. Compute $\alpha = I_p/I_t$ and static frequency $\omega_0 = \sqrt{k_\theta/I_t}$.
  2. At any speed $\Omega$: $\omega_{\text{FW,BW}} = \pm\frac{1}{2}\alpha\Omega + \sqrt{(\frac{1}{2}\alpha\Omega)^2 + \omega_0^2}$.
  3. Synchronous $1\times$ criticals: $\Omega_{cr,\text{BW}} = \omega_0/\sqrt{1 + \alpha}$; $\Omega_{cr,\text{FW}} = \omega_0/\sqrt{1 - \alpha}$ (only if $\alpha < 1$).
  4. API 617 $SM_{\text{req}}$: if $AF < 2.5$, $0\%$; else $17(1 - \frac{1}{AF - 1.5})\%$ below $N_{\min}$, or $+10\%$ more above $N_{\max}$.
- **Traps & conventions:** Plugging $\alpha > 1$ into $\sqrt{1 - \alpha}$ (no real forward $1\times$ critical exists); forgetting to convert $\text{rad/s}$ to $\text{rpm}$ via $\times 30/\pi$.
- **Sanity check:** Always verify $\Omega_{cr,\text{BW}} < \omega_0 < \Omega_{cr,\text{FW}}$.

### Pattern 4: Journal bearing Sommerfeld number and stability energy balance
- **Spot it:** Plain bearing $D, L, C_r, W, \mu, N$ and dimensionless $K_{ij}, C_{ij}$ coefficients.
- **3-Minute Steps:**
  1. Compute $P = W/(LD)$, $N_s = N/60$, and $S = (\mu N_s/P)(R/C_r)^2$ (all SI: $\text{Pa}\cdot\text{s}, \text{s}^{-1}, \text{Pa}, \text{m}$).
  2. Scale dimensional values: $k_{ij} = K_{ij}(W/C_r)$ and $c_{ij} = C_{ij}(W/(C_r\Omega))$.
  3. Compare destabilizing work $W_{\text{destab}} = \pi A^2(k_{xy} - k_{yx})$ against damping $W_{\text{damp}} = \pi A^2\omega(c_{xx} + c_{yy})$.
- **Traps & conventions:** Using $N$ in rpm instead of $N_s$ in rev/s in $S$; using diameter $D$ instead of radius $R$ in $(R/C_r)^2$; dropping the minus sign on $k_{yx} < 0$ inside $(k_{xy} - k_{yx})$.
- **Sanity check:** Typical $S$ lies in $0.05$ to $2.0$; $h_{\min} = C_r(1 - \varepsilon)$ must be positive and smaller than $C_r$.

### Pattern 5: Oil whip onset and logarithmic decrement
- **Spot it:** First critical speed $N_{cr,1}$, swirl ratio $\lambda$ (or WFR), turbine power/torque for Alford $Q_{\text{aero}}$, or complex root $s = \sigma + j\omega_d$.
- **3-Minute Steps:**
  1. Oil-whip onset: $N_{\text{th}} = N_{cr,1}/\lambda \approx 2 N_{cr,1}$; whip frequency locks at $f_{cr,1}$.
  2. Alford stiffness: $Q_{\text{aero}} = \beta T/(D_p H)$ with $T = P/\Omega$.
  3. Effective damping: $C_{\text{eff}} = C_{\text{direct}} - Q_{\text{tot}}/\omega_d$; log decrement $\delta = -2\pi\sigma/\omega_d \approx \pi C_{\text{eff}}/(m_{\text{mod}}\omega_d)$.
  4. Compare against API 617 minimum $\delta \ge +0.10$.
- **Traps & conventions:** Sign flip on $\delta = -2\pi\sigma/\omega_d$ (negative $\sigma$ means positive $\delta$ = stable; positive $\sigma$ means negative $\delta$ = unstable).
- **Sanity check:** Tilting-pad bearings set $Q_{\text{brg}} = 0$, which must increase $C_{\text{eff}}$ and $\delta$.

### Pattern 6: ISO 21940-11 balance grade and complex trim balancing
- **Spot it:** Balance grade (G1.0, G2.5, G6.3) with rotor mass $m$ and speed $N$, OR initial/trial vibration phasors $\mathbf{V}_0, \mathbf{V}_1, \mathbf{W}_t$.
- **3-Minute Steps:**
  1. ISO 21940-11: $\Omega = 2\pi N/60$; $e_{\text{per}} = G/\Omega$ ($\text{mm}$); $U_{\text{per}} = m\,e_{\text{per}}$ ($\text{g}\cdot\text{mm}$ with $m$ in $\text{g}$); divide by $2$ for symmetric two-plane split and divide by radius $r_c$ for mass.
  2. Trim balance: convert $\mathbf{V}_0, \mathbf{V}_1$ to rectangular form, compute $\Delta\mathbf{V} = \mathbf{V}_1 - \mathbf{V}_0$, then $\boldsymbol{\alpha} = \Delta\mathbf{V}/\mathbf{W}_t$ and $\mathbf{W}_c = -\mathbf{V}_0/\boldsymbol{\alpha}$.
- **Traps & conventions:** Forgetting the minus sign in $\mathbf{W}_c = -\mathbf{V}_0/\boldsymbol{\alpha}$ (adding $180^\circ$ to the angle); mixing $\text{kg}$ and $\text{g}$ when computing $U_{\text{per}}$ in $\text{g}\cdot\text{mm}$.
- **Sanity check:** Substitute $\mathbf{V}_0 + \boldsymbol{\alpha}\mathbf{W}_c$ and verify it equals $0$.

---

## Appendix A. Formula sheet

### Jeffcott rotor and gyroscopic Campbell relations

| Relation | Formula | Symbols & SI units |
|---|---|---|
| **Jeffcott complex EOM** | $m\ddot{z} + c\dot{z} + k z = m e \Omega^2 e^{j\Omega t}$ | $z = x + jy$ ($\text{m}$), $e$ ($\text{m}$), $\Omega$ ($\text{rad/s}$) |
| **Synchronous amplitude & phase** | $R = \dfrac{e\,r^2}{\sqrt{(1-r^2)^2+(2\zeta r)^2}},\ \tan\phi = \dfrac{2\zeta r}{1-r^2}$ | $r = \Omega/\omega_n$, $\zeta = c/(2\sqrt{km})$ |
| **Exact unbalance peak speed** | $r_{\text{peak}} = \dfrac{1}{\sqrt{1 - 2\zeta^2}},\ R_{\text{peak}} = \dfrac{e}{2\zeta\sqrt{1-\zeta^2}}$ | $\zeta < 1/\sqrt{2}$ |
| **Amplification factor ($AF$)** | $AF = \dfrac{N_{cr}}{N_2 - N_1} \approx \dfrac{1}{2\zeta}$ | $N_1, N_2$ at $0.707\,R_{\text{peak}}$ ($\text{rpm}$) |
| **Orbit FW/BW decomposition** | $R_f = \dfrac{1}{2}(Z_x + j Z_y),\ R_b = \dfrac{1}{2}(Z_x^* + j Z_y^*)$ | $a = |R_f|+|R_b|$, $b = \big||R_f|-|R_b|\big|$ |
| **General rotor matrix EOM** | $[M]\ddot{\mathbf{q}} + ([C] + \Omega[G])\dot{\mathbf{q}} + [K]\mathbf{q} = \mathbf{F}(t)$ | $[G]^T = -[G]$ (gyroscopic matrix) |
| **Conical gyroscopic whirl** | $\omega_{\text{FW,BW}} = \pm\dfrac{\alpha\Omega}{2} + \sqrt{\left(\dfrac{\alpha\Omega}{2}\right)^2 + \omega_0^2}$ | $\alpha = I_p/I_t$, $\omega_0 = \sqrt{k_\theta/I_t}$ |
| **Conical $1\times$ criticals** | $\Omega_{cr,\text{FW}} = \dfrac{\omega_0}{\sqrt{1-\alpha}}\ (\alpha<1),\ \Omega_{cr,\text{BW}} = \dfrac{\omega_0}{\sqrt{1+\alpha}}$ | $\text{rad/s}$ ($\times 30/\pi$ for $\text{rpm}$) |
| **API 617 separation margin** | $SM_{\text{below}} = 17\!\left(1 - \dfrac{1}{AF-1.5}\right)\%,\ SM_{\text{above}} = 10\% + SM_{\text{below}}$ | Applies when $AF \ge 2.5$ |

### Fluid-film bearings and rotor balancing

| Relation | Formula | Symbols & SI units |
|---|---|---|
| **Sommerfeld number** | $S = \dfrac{\mu N_s}{P}\left(\dfrac{R}{C_r}\right)^2,\ P = \dfrac{W}{LD}$ | $\mu$ ($\text{Pa}\cdot\text{s}$), $N_s$ ($\text{rev/s}$), $C_r$ ($\text{m}$) |
| **Ocvirk short-bearing ($L/D \le 0.5$)** | $S\!\left(\dfrac{L}{D}\right)^2 = \dfrac{(1-\varepsilon^2)^2}{\pi\varepsilon\sqrt{\pi^2(1-\varepsilon^2)+16\varepsilon^2}},\ \tan\phi_0 = \dfrac{\pi\sqrt{1-\varepsilon^2}}{4\varepsilon}$ | $\varepsilon = e_0/C_r$, $h_{\min} = C_r(1-\varepsilon)$ |
| **Bearing coefficient scaling** | $k_{ij} = K_{ij}\dfrac{W}{C_r},\ c_{ij} = C_{ij}\dfrac{W}{C_r\Omega}$ | $k_{ij}$ ($\text{N/m}$), $c_{ij}$ ($\text{N}\cdot\text{s/m}$) |
| **Cycle energy balance** | $W_{\text{net}} = \pi A^2\big[(k_{xy}-k_{yx}) - \omega(c_{xx}+c_{yy})\big]$ | $> 0$ destabilizing ($\text{J/cycle}$) |
| **Oil-whirl / oil-whip threshold** | $\omega_{\text{whirl}} \approx \lambda\Omega,\ N_{\text{th}} = \dfrac{N_{cr,1}}{\lambda} = \dfrac{N_{cr,1}}{\text{WFR}} \approx 2 N_{cr,1}$ | $\lambda \approx 0.42\text{ to }0.48$ |
| **Logarithmic decrement** | $\delta = -\dfrac{2\pi\sigma}{\omega_d} \approx \dfrac{\pi C_{\text{eff}}}{m_{\text{mod}}\omega_d},\ C_{\text{eff}} = C_{\text{direct}} - \dfrac{Q_{\text{tot}}}{\omega_d}$ | API 617 min: $\delta \ge +0.10$ |
| **Alford aerodynamic stiffness** | $Q_{\text{aero}} = \dfrac{\beta T}{D_p H},\ T = \dfrac{P}{\Omega}$ | $D_p, H$ ($\text{m}$), $T$ ($\text{N}\cdot\text{m}$) |
| **ISO 21940-11 unbalance limit** | $e_{\text{per}} = \dfrac{G}{\Omega},\ U_{\text{per}} = m\,e_{\text{per}}$ | $G$ ($\text{mm/s}$), $e_{\text{per}}$ ($\text{mm}$) |
| **Influence-coefficient balance** | $\boldsymbol{\alpha} = \dfrac{\mathbf{V}_1 - \mathbf{V}_0}{\mathbf{W}_t},\ \mathbf{W}_c = -\dfrac{\mathbf{V}_0}{\boldsymbol{\alpha}}$ | Complex phasors ($\mu\text{m}$, $\text{g}$) |

---

## Appendix B. Board traps

1. **Thinking balancing cures oil whirl or oil whip.** Unbalance causes $1\times$ synchronous forced vibration. Oil whirl and oil whip are self-excited instabilities driven by fluid-film cross-coupled stiffness; precision balancing can even *worsen* oil whirl slightly by removing the stabilizing synchronous preload.
2. **Confusing 0-to-peak whirl radius $R$ with peak-to-peak displacement $2R$.** The Jeffcott equation gives orbit radius $R$ (0-to-peak), whereas proximity probes and API 617 clearance limits report peak-to-peak ($\mu\text{m}$ pk-pk $= 2R$).
3. **Treating rotor natural frequencies as speed-independent.** Whenever a rotor carries overhung disks, thick wheels, or tilting modes, gyroscopic moments split each static mode into a rising forward branch and a falling backward branch on the Campbell diagram.
4. **Assuming forward whirl is always the lowest critical speed.** Gyroscopic softening pushes the backward whirl branch *downward*, so the backward $1\times$ critical speed sits *below* the static natural frequency $\omega_0$, while the forward $1\times$ critical sits *above* $\omega_0$.
5. **Plugging shaft speed in rpm directly into the Sommerfeld number.** $S = (\mu N_s/P)(R/C_r)^2$ requires $N_s$ in $\text{rev/s}$ ($N/60$), not rpm; using rpm inflates $S$ by a factor of $60$.
6. **Using bearing diameter $D$ instead of radius $R$ in $(R/C_r)^2$.** With radial clearance $C_r$, the ratio is $R/C_r = D/C_d$ (diametral clearance $C_d = 2 C_r$). Mixing $D$ with $C_r$ inflates $S$ by a factor of $4$.
7. **Forgetting the opposite signs of $k_{xy}$ and $k_{yx}$.** In $W_{\text{destab}} = \pi A^2(k_{xy} - k_{yx})$, $k_{xy} > 0$ and $k_{yx} < 0$ add together in magnitude; subtracting their absolute values underestimates destabilizing energy.
8. **Misinterpreting the sign of the real eigenvalue part $\sigma$ in $\delta = -2\pi\sigma/\omega_d$.** In $e^{(\sigma + j\omega_d)t}$, **negative $\sigma$** means decaying (stable) vibration and **positive $\delta$**. Positive $\sigma$ gives negative $\delta$ (exponential growth).
9. **Assuming oil whip always occurs at exactly $2.00\,N_{cr,1}$.** Because the real fluid swirl ratio $\lambda$ is typically $0.42$ to $0.48$ (slightly less than $0.50$), whip onset $N_{cr,1}/\lambda$ commonly appears between $2.08\,N_{cr,1}$ and $2.38\,N_{cr,1}$.
10. **Believing internal damping always helps stability.** Internal hysteresis or shrink-fit friction stabilizes only below $N_{cr,1}$; above $N_{cr,1}$ it becomes a destabilizing follower force driving forward whip.
11. **Forgetting to remove the trial weight (or add $180^\circ$) in single-plane balancing.** $\mathbf{W}_c = -\mathbf{V}_0/\boldsymbol{\alpha}$ assumes the trial weight $\mathbf{W}_t$ is removed before installing $\mathbf{W}_c$. Leaving $\mathbf{W}_t$ on requires installing the vector difference $\mathbf{W}_c - \mathbf{W}_t$.
12. **Assuming a rotor balanced at low speed stays balanced above its first critical speed.** Rigid-rotor two-plane balancing guarantees zero net force and couple only below roughly $0.7\,N_{cr,1}$; flexible rotors require multi-plane or modal balancing at speed.

---

## Appendix C. Source index

### Authoritative textbooks and standards

| Reference | Sections used | Topics covered |
|---|---|---|
| Friswell, M. I. et al. (2010), *Dynamics of Rotating Machines* | Ch. 3 (3.2, 3.5, 3.6, 3.7), Ch. 5 (5.5), Ch. 8 (8.2, 8.3) | Jeffcott rotor, complex coordinates, anisotropic orbits, gyroscopic Campbell diagrams, internal damping, Ocvirk bearings, balancing |
| Muszynska, A. (2005), *Rotordynamics* | Ch. 2 (2.1, 2.4, 2.5), Ch. 4 (4.1 to 4.5) | Fluid circumferential average velocity ratio $\lambda$, linearized fluid-film model, oil whirl tracking, oil whip lock-in |
| Childs, D. W. (1993), *Turbomachinery Rotordynamics* | Ch. 1, Ch. 3, Ch. 4 | Eight bearing stiffness/damping coefficients, cycle energy transfer, stability boundaries, labyrinth seal swirl and damper seals |
| Vance, J. M. (1988), *Rotordynamics of Turbomachinery* | Ch. 4, Ch. 5, Ch. 6 | Self-centering, anti-whirl bearings, Thomas-Alford aerodynamic cross-coupling, internal friction |
| Bently, D. E. & Hatch, C. T. (2002), *Fundamentals of Rotating Machinery Diagnostics* | Ch. 6, Ch. 7, Ch. 10, Ch. 11 | Bode/polar/orbit/centerline/cascade plots, full-spectrum FFT, oil whirl/whip diagnostics, trial-weight sizing |
| Rao, S. S. (2017), *Mechanical Vibrations* (6th ed.) | Sec. 3.6, Sec. 10.8 | Rotating unbalance, critical speed of whirling shafts, machinery fault diagnostics |
| API Standard 617 (8th ed.) & API RP 684 (2nd ed.) | Lateral analysis & stability criteria | Amplification factor $AF$, separation margins ($SM$), minimum logarithmic decrement $\delta \ge 0.10$, Alford Level I screening |
| ISO 21940-11:2016 | Rigid-rotor balance tolerances | Balance quality grades (G1.0, G2.5, G6.3, G16), permissible specific unbalance $e_{\text{per}} = G/\Omega$ |

### Prerequisite pack links

| Prerequisite pack | Link type | Concepts carried forward |
|---|---|---|
| [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]] | Direct prerequisite (`needs:`) | Matrix EOM $[M]\ddot{\mathbf{x}}+[C]\dot{\mathbf{x}}+[K]\mathbf{x}=\mathbf{F}(t)$, state-space damping, proximity probes, FFT oil whirl/whip signatures |
| [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]] | Earlier foundation | Rotating unbalance magnification $M(r)$, phase lag, Rayleigh-Dunkerley shaft critical speed bounds |

### Figure inventory (`Images/`)

| Figure file | Embedded in | Content |
|---|---|---|
| `rotor-01-jeffcott-bode-phase.webp` | Sec. 1.2 | Jeffcott rotor normalized synchronous amplitude $R/e$ and phase lag $\phi$ vs. speed ratio $r$ for $\zeta = 0.08, 0.15, 0.30$ (Worked Example 1) |
| `rotor-02-anisotropic-orbits.webp` | Sec. 2.2 | Split horizontal/vertical critical speeds on anisotropic supports, backward whirl band, and CW elliptical orbit at $2150\ \text{rpm}$ (Worked Example 2) |
| `rotor-03-campbell-diagram.webp` | Sec. 3.2 | Gyroscopic conical mode Campbell diagram ($\alpha = 0.60$) with FW/BW branches, $1\times/2\times/0.45\times$ rays, and API 617 separation margin (Worked Example 3) |
| `rotor-04-bearing-coefficients-locus.webp` | Sec. 4.2 | Journal static equilibrium locus in clearance circle ($\varepsilon = 0.67, \phi_0 = 41.3^\circ$) and tangential force balance on forward orbit (Worked Example 4) |
| `rotor-05-oil-whirl-whip-waterfall.webp` | Sec. 5.2 | Oil whirl ($0.46\times$) to oil whip ($f_{cr,1} = 59.9\ \text{Hz}$) transition map and logarithmic decrement $\delta$ vs. speed (Worked Example 5) |
| `rotor-06-bearing-stability-comparison.webp` | Sec. 6.2 | Anti-whirl bearing cross-sections (plain, elliptical, pressure-dam, 5-pad tilting-pad) and stability threshold ratio $\Omega_{\text{th}}/\omega_{n,1}$ vs. Sommerfeld number $S$ |
| `rotor-07-balancing-vectors-iso.webp` | Sec. 7.3 | Single-plane complex influence-coefficient balancing vectors ($\mathbf{V}_0, \mathbf{V}_1, \Delta\mathbf{V}, \mathbf{W}_c$) and ISO 21940-11 $e_{\text{per}}$ vs. speed chart (Worked Example 7) |
