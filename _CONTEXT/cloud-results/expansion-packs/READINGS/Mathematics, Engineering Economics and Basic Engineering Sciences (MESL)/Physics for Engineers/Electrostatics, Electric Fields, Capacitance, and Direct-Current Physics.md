---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Electrostatics & DC circuits"
subtopic:
  - "Electric charge, Gauss's law & capacitance"
  - "DC circuits & Kirchhoff's rules"
concepts:
  - "Electric Charge & Field"
  - "Gauss's Law"
  - "Electric Potential"
  - "Capacitance & Dielectrics"
  - "Current & Resistance"
  - "Circuit Analysis"
board-subject: MESL
status: unread
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. I (23rd ed.), Ch. 1 (pp. 2-16), Ch. 2 (pp. 53-62), Ch. 4 (pp. 190-207), Ch. 5 (pp. 214-237)"
  - "Capote & Mandawe, Engineering Mathematics & Sciences, Ch. 9 Differential Equations (p. 240)"
  - "AERC Review Handout, Day 24: Engineering Sciences - Physics & Mechanics (pp. 5-6)"
  - "Lesson 14 Physics Reviewer Deck (slides 8, 61)"
tags:
  - electrostatics
  - electric-field
  - gauss-law
  - electric-potential
  - capacitance
  - dielectrics
  - dc-circuits
  - kirchhoff-rules
  - rc-transients
needs:
  - "[[Work, Energy, Power, and Linear Momentum]]"
  - "[[Foundations of Integration]]"
---

# Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics

> [!abstract] Overview
> - **Charge, Coulomb's law, and electric fields:** charge quantization and conservation, vector superposition, electric field intensity $\mathbf{E}$ of discrete and continuous charge distributions via integration, and electric dipoles in uniform fields.
> - **Electric flux and Gauss's law:** electric flux $\Phi_E$, flux density $\mathbf{D}$, spherical, cylindrical, and planar symmetry derivations, and conductors in electrostatic equilibrium.
> - **Electric potential and dielectric breakdown:** conservative-force work, potential energy $U$, scalar potential $V$, equipotential surfaces, potential gradient $\mathbf{E} = -\nabla V$, and breakdown voltage in air and solid insulators.
> - **Capacitance, dielectrics, and field energy:** geometric capacitance derived from Gauss's law (parallel-plate, coaxial, spherical), composite dielectrics, stored energy and energy density $u_E = \frac{1}{2}\varepsilon E^2$, electrostatic plate force, and constant-voltage vs. constant-charge changes.
> - **Microscopic conduction and DC circuits:** electron drift velocity vs. field propagation, resistivity and temperature dependence, EMF and internal resistance, maximum power transfer, Kirchhoff's rules, and calculus derivation of first-order RC charging and discharging transients.

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Vol. I* (23rd ed.), Chapters 1, 2, 4, and 5 (cited as Theraja); Capote & Mandawe, *Engineering Mathematics & Sciences*, Chapter 9, p. 240 (cited as Capote & Mandawe); *AERC Review Handout, Day 24: Engineering Sciences - Physics & Mechanics*, pp. 5-6 (cited as AERC Day 24); and *Lesson 14 Physics Reviewer Deck*, slides 8 and 61 (cited as Lesson 14). Standard calculus-based physics derivations bridge the formula sheets and worked examples.

**How to read this pack.** Sections 1 through 4 build electrostatics from the ground up: forces and fields first, then Gauss's law to bypass hard integrals when symmetry holds, then scalar potential to turn vector work into algebra, and finally capacitance as the engineering container for electric field energy. Sections 5 and 6 allow charges to move in steady and transient direct-current circuits, linking microscopic electron drift to Kirchhoff's rules and first-order RC differential equations. For advanced AC circuits, phasors, and network theorems (Thevenin, Norton, superposition, and three-phase power), continue to [[Electrical fundamentals & circuits]]; for magnetic fields and induction, continue to [[Magnetism, Electromagnetic Induction, and Maxwell's Equations]].

**Assumed background.** Vector components, conservative-force potential energy ($W = -\Delta U$), and work-energy conservation from [[Work, Energy, Power, and Linear Momentum]], plus definite integration, $u$-substitution, and separation of variables from [[Foundations of Integration]].

## 1. Electric charge, Coulomb's law, and the electric field

Matter contains two kinds of electric charge, positive (protons) and negative (electrons). Two conservation rules govern every electrostatic problem. First, charge is **conserved**: an isolated system never creates or destroys net charge; it only transfers electrons from one body to another. Second, charge is **quantized**: any observable free charge $q$ is an integer multiple of the elementary charge $e = 1.602 \times 10^{-19}\text{ C}$, so $q = \pm n e$.

Materials respond to electric charge according to how freely their electrons move. In **conductors** (metals such as copper and aluminum), outer electrons detach from individual atoms and move freely throughout the lattice. In **insulators** or **dielectrics** (glass, rubber, air, porcelain), electrons stay bound to parent molecules, though an external field can still stretch or align those molecules slightly. When two identical conducting spheres carrying charges $Q_1$ and $Q_2$ touch and separate, symmetry forces the total charge to split equally, so each sphere keeps $(Q_1 + Q_2)/2$ (Theraja, Ch. 4, p. 193).

> [!tip] Quick fact
> One coulomb is a large static charge: it equals the charge of $6.242 \times 10^{18}$ electrons ($1 / 1.602 \times 10^{-19}$). Laboratory static charges are therefore typically measured in microcoulombs ($\mu\text{C} = 10^{-6}\text{ C}$), nanocoulombs ($\text{nC} = 10^{-9}\text{ C}$), or picocoulombs ($\text{pC} = 10^{-12}\text{ C}$, written $\mu\mu\text{C}$ in older texts).

### Coulomb's law and vector superposition

Two stationary point charges $q_1$ and $q_2$ separated by distance $r$ in a homogeneous medium of permittivity $\varepsilon = \varepsilon_0 \varepsilon_r$ exert equal and opposite forces along the line joining them. Like charges repel; opposite charges attract (Lesson 14, slide 8; Theraja, Ch. 4, pp. 190-191).

> [!info] Definition: Coulomb's law (vector form)
> The electrostatic force exerted by point charge $q_1$ on point charge $q_2$ is
> $$\mathbf{F}_{12} = \frac{1}{4\pi\varepsilon_0 \varepsilon_r}\frac{q_1 q_2}{r^2}\,\hat{\mathbf{r}}_{12} = \frac{k_e}{\varepsilon_r}\frac{q_1 q_2}{r^2}\,\hat{\mathbf{r}}_{12}$$
> where $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$ is the permittivity of free space, $\varepsilon_r$ is the relative permittivity of the medium ($\varepsilon_r = 1$ in vacuum and $\approx 1.0006$ in air), $k_e = \frac{1}{4\pi\varepsilon_0} = 8.988 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2 \approx 9.0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$, and $\hat{\mathbf{r}}_{12}$ is the unit vector pointing from $q_1$ toward $q_2$.

When three or more point charges are present, the **principle of superposition** applies: the net force on any target charge is the vector sum of the pairwise Coulomb forces exerted by every other charge acting independently:

$$\mathbf{F}_{\text{net}} = \sum_{i} \mathbf{F}_i$$

Never add force magnitudes directly unless all forces point along the exact same line and direction. Resolve each pairwise force into orthogonal components ($F_x, F_y$), sum the components, and reconstruct magnitude and angle at the end.

### Electric field intensity and continuous charge distributions

Action at a distance becomes clearer when we split the interaction into two steps: source charges modify the space around them by creating an **electric field** $\mathbf{E}$, and a small positive test charge $q_0$ placed in that space experiences a force $\mathbf{F} = q_0 \mathbf{E}$. Because $q_0$ divides out, $\mathbf{E}$ depends only on the source charges and the observation point (Lesson 14, slide 61; Theraja, Ch. 4, p. 195).

> [!info] Definition: Electric field intensity $\mathbf{E}$
> At any point in space, the electric field intensity is the force per unit positive test charge:
> $$\mathbf{E} = \lim_{q_0 \to 0}\frac{\mathbf{F}}{q_0} \qquad \left(\text{units: }\text{N/C} = \text{V/m}\right)$$
> For a point charge $Q$ in vacuum, $\mathbf{E} = \frac{k_e Q}{r^2}\,\hat{\mathbf{r}}$, pointing radially away from a positive charge and radially toward a negative charge.

When charge is spread smoothly over a wire, sheet, or volume rather than concentrated at isolated points, we slice the object into infinitesimal charge elements $dq$, write the field $d\mathbf{E}$ of one element as if it were a point charge, and integrate over the whole object using [[Foundations of Integration]]:

$$\mathbf{E} = \int d\mathbf{E} = k_e \int \frac{dq}{r^2}\,\hat{\mathbf{r}}$$

Three charge densities convert $dq$ into a geometric differential:
- **Linear charge density** $\lambda = dq / dl$ ($\text{C/m}$) for thin wires, rods, and rings: $dq = \lambda\,dl$.
- **Surface charge density** $\sigma = dq / dA$ ($\text{C/m}^2$) for plates, disks, and shells: $dq = \sigma\,dA$.
- **Volume charge density** $\rho = dq / dV$ ($\text{C/m}^3$) for solid insulating spheres or slabs: $dq = \rho\,dV$.

Because $\mathbf{E}$ is a vector, always inspect the geometry for symmetry before integrating. Components perpendicular to a symmetry axis cancel in pairs; only a single scalar integral along the axis remains.

![[phys-e8-01-coulomb-continuous-field.webp|480]]
*Figure 1. (a) Vector superposition of equal repulsive Coulomb forces on a vertex of an equilateral triangle, yielding $F_{\text{net}} = \sqrt{3}\,F$ (Theraja, Ch. 4, Ex. 4.3). (b) Continuous charge element $dq$ on a uniformly charged ring of radius $R$, where symmetric elements $dq$ and $dq'$ cancel perpendicular field components $dE_\perp$ and reinforce axial components $dE_x$.*

### Electric dipole in a uniform electric field

An **electric dipole** consists of two equal and opposite charges $+q$ and $-q$ separated by a small displacement vector $\mathbf{d}$ pointing from $-q$ to $+q$. Its **electric dipole moment** is $\mathbf{p} = q\mathbf{d}$ ($\text{C}\cdot\text{m}$). Placed in a uniform electric field $\mathbf{E}$, the forces $+q\mathbf{E}$ and $-q\mathbf{E}$ sum to zero net translational force, so the center of mass does not accelerate. However, the two forces form a couple that twists the dipole toward alignment with $\mathbf{E}$:

$$\boldsymbol{\tau} = \mathbf{p} \times \mathbf{E}, \qquad \tau = p E \sin\theta$$

The work done by the field in rotating the dipole defines its orientational potential energy (choosing $U = 0$ at $\theta = 90^\circ$):

$$U = -\mathbf{p} \cdot \mathbf{E} = -p E \cos\theta$$

Minimum energy ($U = -pE$, stable equilibrium) occurs when $\mathbf{p}$ aligns parallel to $\mathbf{E}$ ($\theta = 0^\circ$); maximum energy ($U = +pE$, unstable equilibrium) occurs when $\mathbf{p}$ points antiparallel ($\theta = 180^\circ$). Polar molecules inside dielectric insulators behave as microscopic dipoles under an applied field, which explains dielectric polarization in Section 4.

> [!example] Example 1.1: Vector superposition on a triangle and equilibrium on a square (Theraja, Ch. 4, Ex. 4.3, p. 192)
> (a) Three identical positive point charges, each $Q$ coulombs, sit at the vertices of an equilateral triangle of side $d = 10\text{ cm}$ in vacuum. Find the net electrostatic force on any one charge.
> (b) Two identical charges $Q$ sit at opposite corners of a square of side $d$. What charge $q$ placed at each of the other two corners makes the net force on each charge $Q$ equal to zero?
>
> **Solution.**
>
> **Part (a):** Consider the top charge $Q_3$ in Figure 1(a). Both $Q_1$ and $Q_2$ repel $Q_3$ with equal magnitudes:
> $$F = \frac{k_e Q^2}{d^2} = \frac{(9.0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2)\,Q^2}{(0.10\text{ m})^2} = 9.0 \times 10^{11}\,Q^2\text{ N}$$
> The angle between $\mathbf{F}_{13}$ and $\mathbf{F}_{23}$ is $60^\circ$. By symmetry, horizontal components cancel and vertical components add:
> $$F_{\text{net}} = 2 F \cos 30^\circ = 2 F \left(\frac{\sqrt{3}}{2}\right) = \sqrt{3}\,F = \sqrt{3}\,(9.0 \times 10^{11}\,Q^2) = 1.56 \times 10^{12}\,Q^2\text{ N}$$
> directed radially outward along the angle bisector of the vertex.
>
> **Part (b):** Let the two charges $Q$ sit at opposite corners $A$ and $C$ of a square of side $d$ (diagonal length $\sqrt{2}\,d$), and place charge $q$ at corners $B$ and $D$. On charge $Q$ at $C$, the repulsive force from $Q$ at $A$ points outward along diagonal $AC$:
> $$F_{AC} = \frac{k_e Q^2}{(\sqrt{2}\,d)^2} = \frac{k_e Q^2}{2 d^2}$$
> To cancel this outward force, $q$ must be negative (attractive). The two equal attractive forces from $B$ and $D$ act along sides $CB$ and $CD$ at $90^\circ$ to each other, so their resultant points inward along diagonal $CA$ with magnitude:
> $$F_{BD} = \sqrt{2}\,\frac{k_e |q| Q}{d^2}$$
> Setting $F_{BD} = F_{AC}$:
> $$\sqrt{2}\,\frac{k_e |q| Q}{d^2} = \frac{k_e Q^2}{2 d^2} \implies |q| = \frac{Q}{2\sqrt{2}}$$
> Since $q$ must attract $Q$, $q$ carries the opposite sign: $q = -\frac{Q}{2\sqrt{2}} \approx -0.354\,Q$.
>
> > [!success] Answer
> > (a) $F_{\text{net}} = 1.56 \times 10^{12}\,Q^2\text{ N}$ outward along the vertex bisector.
> > (b) $q = -\dfrac{Q}{2\sqrt{2}} \approx -0.354\,Q$.

> [!example] Example 1.2: Electric field on the axis of a uniformly charged ring
> A thin insulating ring of radius $R = 12\text{ cm}$ carries a uniform positive charge $Q = 6.0\ \mu\text{C}$.
> (a) Derive the electric field $E_x$ at an axial point $P$ located a distance $x$ from the center of the ring, and evaluate $E_x$ at $x = 9.0\text{ cm}$.
> (b) Find the axial distance $x_{\max}$ where the field reaches its maximum value, and compute $E_{\max}$.
>
> **Solution.**
>
> **Part (a):** Every charge element $dq$ on the ring sits at the same distance $r = \sqrt{x^2 + R^2}$ from $P$ and makes the same angle $\theta$ with the $x$-axis, where $\cos\theta = x / \sqrt{x^2 + R^2}$ (Figure 1b). Opposite elements cancel all perpendicular components, leaving only the axial sum:
> $$dE_x = dE \cos\theta = \frac{k_e\,dq}{x^2 + R^2}\cdot\frac{x}{\sqrt{x^2 + R^2}} = \frac{k_e x}{(x^2 + R^2)^{3/2}}\,dq$$
> Because $x$ and $R$ are constant around the ring, they factor outside the integral:
> $$E_x = \frac{k_e x}{(x^2 + R^2)^{3/2}}\int_0^Q dq = \frac{k_e Q x}{(x^2 + R^2)^{3/2}}$$
> Check limiting behavior: at $x = 0$, $E_x = 0$ (all radial pulls cancel at the center); for $x \gg R$, $E_x \approx k_e Q / x^2$ (the ring looks like a point charge). Substituting $Q = 6.0 \times 10^{-6}\text{ C}$, $R = 0.12\text{ m}$, and $x = 0.09\text{ m}$ (note $\sqrt{0.09^2 + 0.12^2} = 0.15\text{ m}$):
> $$E_x(0.09\text{ m}) = \frac{(8.988 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2)(6.0 \times 10^{-6}\text{ C})(0.09\text{ m})}{(0.15\text{ m})^3} = 1.438 \times 10^6\text{ N/C} = 1.44\text{ MN/C}$$
>
> **Part (b):** Differentiate $E_x(x)$ with respect to $x$ and set $dE_x/dx = 0$:
> $$\frac{d}{dx}\left[x(x^2 + R^2)^{-3/2}\right] = (x^2 + R^2)^{-3/2} - 3 x^2 (x^2 + R^2)^{-5/2} = \frac{R^2 - 2x^2}{(x^2 + R^2)^{5/2}} = 0$$
> $$R^2 = 2x^2 \implies x_{\max} = \frac{R}{\sqrt{2}} = \frac{12\text{ cm}}{\sqrt{2}} = 8.49\text{ cm}$$
> Substituting $x_{\max} = 0.08485\text{ m}$:
> $$E_{\max} = \frac{(8.988 \times 10^9)(6.0 \times 10^{-6})(0.08485)}{(0.08485^2 + 0.12^2)^{3/2}} = 1.441 \times 10^6\text{ N/C} = 1.44\text{ MN/C}$$
>
> > [!success] Answer
> > (a) $E_x = \dfrac{k_e Q x}{(x^2 + R^2)^{3/2}} = 1.44\text{ MN/C}$ at $x = 9.0\text{ cm}$.
> > (b) $x_{\max} = R/\sqrt{2} = 8.49\text{ cm}$, with $E_{\max} = 1.44\text{ MN/C}$.

## 2. Electric flux and Gauss's law

Direct Coulomb integration works for a ring or rod, but it turns tedious for a sphere, a long coaxial cable, or a large charged plate. **Gauss's law** replaces vector integration with a counting argument: if you surround a charge distribution with any closed imaginary surface (a **Gaussian surface**), the net number of electric field lines piercing outward through that surface depends solely on the total charge enclosed inside it.

### Electric flux and flux density

For a small flat surface element of area $dA$ with outward unit normal $\hat{\mathbf{n}}$ (written as vector area $d\mathbf{A} = dA\,\hat{\mathbf{n}}$), the **electric flux** $d\Phi_E$ measures how much electric field passes perpendicularly through the patch:

$$\Phi_E = \int \mathbf{E} \cdot d\mathbf{A} = \int E \cos\theta\,dA \qquad \left(\text{units: }\text{N}\cdot\text{m}^2/\text{C} = \text{V}\cdot\text{m}\right)$$

In electrical engineering texts (Theraja, Ch. 4, pp. 196-198), it is also convenient to define **electric flux density** (electric displacement) $\mathbf{D} = \varepsilon \mathbf{E} = \varepsilon_0 \varepsilon_r \mathbf{E}$ (units: $\text{C/m}^2$). Unlike $\mathbf{E}$, the normal component of $\mathbf{D}$ depends only on free charge and does not jump when crossing a boundary between two different dielectrics.

> [!info] Definition: Gauss's law
> The net electric flux out of any closed surface $S$ equals the net enclosed free charge divided by $\varepsilon_0$ (in vacuum):
> $$\Phi_E = \oint_S \mathbf{E} \cdot d\mathbf{A} = \frac{Q_{\text{enc}}}{\varepsilon_0}$$
> Equivalently, in terms of electric flux density $\mathbf{D}$ inside any linear medium, $\oint_S \mathbf{D} \cdot d\mathbf{A} = Q_{\text{free,enc}}$ (Theraja, Ch. 4, pp. 199-200).

Gauss's law is always true for every closed surface, even lumpy ones, but it is **useful for solving for $E$** only when the charge distribution has enough symmetry (spherical, cylindrical, or planar) that you can choose a Gaussian surface where $\mathbf{E}$ has constant magnitude and is either perpendicular or parallel to every face so $E$ pulls straight outside the integral.

> [!tip] Quick fact
> Charges located **outside** a Gaussian surface contribute zero net flux: every field line from an external charge that enters the closed surface on one side must exit on the other side. Inside the integral $\oint \mathbf{E}\cdot d\mathbf{A}$, however, $\mathbf{E}$ is still the total field from all charges (inside and outside).

### Canonical Gauss's law results

Applying $\oint \mathbf{E}\cdot d\mathbf{A} = Q_{\text{enc}}/\varepsilon_0$ to the three high-symmetry geometries yields the core formulas of electrostatics:

| Charge geometry | Gaussian surface | Electric field $E$ |
| :--- | :--- | :--- |
| Thin spherical shell (radius $R$, total charge $Q$) | Concentric sphere of radius $r$ | $E = 0$ ($r < R$); $E = \dfrac{k_e Q}{r^2}$ ($r > R$) |
| Uniform insulating solid sphere (radius $R$, charge $Q$) | Concentric sphere of radius $r$ | $E = \dfrac{k_e Q r}{R^3}$ ($r \le R$); $E = \dfrac{k_e Q}{r^2}$ ($r \ge R$) |
| Infinite straight line charge (density $\lambda$) | Coaxial cylinder of radius $r$, length $L$ | $E = \dfrac{\lambda}{2\pi\varepsilon_0 r}$ (radially outward) |
| Infinite non-conducting flat sheet (density $\sigma$) | Pillbox crossing sheet, face area $A$ | $E = \dfrac{\sigma}{2\varepsilon_0}$ (uniform on both sides) |
| Pair of opposite parallel plates ($+\sigma$ and $-\sigma$) | Pillbox piercing one conducting plate | $E = \dfrac{\sigma}{\varepsilon_0}$ between plates; $E = 0$ outside |

![[phys-e8-02-gauss-symmetry-profiles.webp|480]]
*Figure 2. Radial profiles of (a) electric field $E(r)$ and (b) electric potential $V(r)$ for a conducting spherical shell vs. a uniformly charged solid insulating sphere of equal radius $R$ and total charge $Q$. Both share identical exterior fields ($r > R$), but inside the solid insulator $E \propto r$ linearly while inside the conductor $E = 0$ and $V$ remains flat at $V(R)$.*

### Conductors in electrostatic equilibrium

When no net current flows (electrostatic equilibrium), free electrons inside a conductor settle into a configuration that obeys four strict rules (Theraja, Ch. 4, pp. 195, 203-204):

1. **Zero interior field:** $\mathbf{E} = \mathbf{0}$ everywhere inside the conducting material. If $\mathbf{E}$ were nonzero, free electrons would accelerate, which contradicts equilibrium.
2. **All excess charge resides on the surface:** Apply Gauss's law to a closed surface drawn just inside the conductor boundary. Since $\mathbf{E} = \mathbf{0}$ everywhere on that surface, $\Phi_E = 0$, so $Q_{\text{enc}} = 0$.
3. **Field just outside is normal to the surface:** Any tangential component $E_\parallel$ would push surface charges sideways until they rearranged to cancel it. A Gaussian pillbox half-inside and half-outside the surface gives $E_{\text{surf}} = \sigma / \varepsilon_0$ (twice the field of a single insulating sheet, because no field lines penetrate into the metal).
4. **Entire conductor is an equipotential volume:** Because $\mathbf{E} = \mathbf{0}$ inside, moving a test charge anywhere within or across the conductor requires zero work, so $V$ has one uniform value throughout the metal. This is the physical basis of **electrostatic shielding** (a Faraday cage).

> [!example] Example 2.1: Three concentric charged conducting spheres (Theraja, Ch. 4, Ex. 4.9, p. 205)
> Three thin concentric conducting spherical shells $A$, $B$, and $C$ have radii $r_A = 4\text{ cm}$, $r_B = 6\text{ cm}$, and $r_C = 8\text{ cm}$ and carry net charges $Q_A = +8\text{ pC}$, $Q_B = -6\text{ pC}$, and $Q_C = +4\text{ pC}$ in air. Calculate the electric field intensity $E$ and electric potential $V$ at distances $r = 2\text{ cm}$, $5\text{ cm}$, $7\text{ cm}$, and $10\text{ cm}$ from the common center $O$.
>
> **Solution.**
>
> By Gauss's law, a spherical shell produces $E = 0$ inside its own radius and $E = k_e Q / r^2$ outside it. By superposition of potentials (Section 3), a shell of radius $R$ contributes $k_e Q / R$ at every interior point ($r \le R$) and $k_e Q / r$ at every exterior point ($r \ge R$). Use $k_e = 9.0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$.
>
> **1. At $r = 2\text{ cm} = 0.02\text{ m}$ (inside all three shells):**
> $$Q_{\text{enc}} = 0 \implies E(2\text{ cm}) = 0\text{ V/m}$$
> $$V(2\text{ cm}) = k_e \left(\frac{Q_A}{r_A} + \frac{Q_B}{r_B} + \frac{Q_C}{r_C}\right) = (9.0 \times 10^9)\left(\frac{8 \times 10^{-12}}{0.04} - \frac{6 \times 10^{-12}}{0.06} + \frac{4 \times 10^{-12}}{0.08}\right)$$
> $$V(2\text{ cm}) = (9.0 \times 10^9)(2.0 - 1.0 + 0.5) \times 10^{-10} = 1.35\text{ V}$$
>
> **2. At $r = 5\text{ cm} = 0.05\text{ m}$ (outside $A$, inside $B$ and $C$):**
> $$Q_{\text{enc}} = Q_A = +8 \times 10^{-12}\text{ C}$$
> $$E(5\text{ cm}) = \frac{(9.0 \times 10^9)(8 \times 10^{-12})}{(0.05\text{ m})^2} = 28.8\text{ V/m}\quad\text{(radially outward)}$$
> $$V(5\text{ cm}) = (9.0 \times 10^9)\left(\frac{8 \times 10^{-12}}{0.05} - \frac{6 \times 10^{-12}}{0.06} + \frac{4 \times 10^{-12}}{0.08}\right) = (9.0 \times 10^9)(1.6 - 1.0 + 0.5) \times 10^{-10} = 0.99\text{ V}$$
>
> **3. At $r = 7\text{ cm} = 0.07\text{ m}$ (outside $A$ and $B$, inside $C$):**
> $$Q_{\text{enc}} = Q_A + Q_B = (8 - 6) \times 10^{-12}\text{ C} = +2 \times 10^{-12}\text{ C}$$
> $$E(7\text{ cm}) = \frac{(9.0 \times 10^9)(2 \times 10^{-12})}{(0.07\text{ m})^2} = 3.67\text{ V/m}\quad\text{(radially outward)}$$
> $$V(7\text{ cm}) = (9.0 \times 10^9)\left(\frac{8 \times 10^{-12}}{0.07} - \frac{6 \times 10^{-12}}{0.07} + \frac{4 \times 10^{-12}}{0.08}\right) = (9.0 \times 10^9)(0.2857 + 0.5000) \times 10^{-10} = 0.707\text{ V}$$
>
> **4. At $r = 10\text{ cm} = 0.10\text{ m}$ (outside all three shells):**
> $$Q_{\text{enc}} = Q_A + Q_B + Q_C = (8 - 6 + 4) \times 10^{-12}\text{ C} = +6 \times 10^{-12}\text{ C}$$
> $$E(10\text{ cm}) = \frac{(9.0 \times 10^9)(6 \times 10^{-12})}{(0.10\text{ m})^2} = 5.40\text{ V/m}\quad\text{(radially outward)}$$
> $$V(10\text{ cm}) = \frac{(9.0 \times 10^9)(6 \times 10^{-12})}{0.10\text{ m}} = 0.54\text{ V}$$
>
> > [!success] Answer
> > At $2\text{ cm}$: $E = 0\text{ V/m}$, $V = 1.35\text{ V}$.
> > At $5\text{ cm}$: $E = 28.8\text{ V/m}$, $V = 0.99\text{ V}$.
> > At $7\text{ cm}$: $E = 3.67\text{ V/m}$, $V = 0.707\text{ V}$.
> > At $10\text{ cm}$: $E = 5.40\text{ V/m}$, $V = 0.54\text{ V}$.

## 3. Electric potential, potential energy, and dielectric breakdown

Just as gravitational force is conservative in [[Work, Energy, Power, and Linear Momentum]], the electrostatic force obeys an inverse-square central law and is strictly **conservative**. The work required to move a charge from point $a$ to point $b$ in an electrostatic field depends only on the endpoints, never on the path taken. That lets us replace vector force tracking with a scalar energy function.

### Electric potential energy and electric potential

If an electrostatic field moves a test charge $q_0$ from $a$ to $b$, the work done by the field is $W_{a \to b} = \int_a^b q_0 \mathbf{E}\cdot d\mathbf{l}$, and the change in electric potential energy is $\Delta U = U_b - U_a = -W_{a \to b}$. Dividing by $q_0$ strips out the test charge and defines the **electric potential** $V$ (voltage) of the field itself (Theraja, Ch. 1, p. 3; Ch. 4, pp. 202-203).

> [!info] Definition: Electric potential difference $\Delta V$ and absolute potential $V$
> The potential difference between points $a$ and $b$ is the work done per unit positive charge by an external agent moving $q_0$ slowly from $a$ to $b$:
> $$\Delta V = V_b - V_a = \frac{\Delta U}{q_0} = -\int_a^b \mathbf{E} \cdot d\mathbf{l} \qquad \left(1\text{ V} = 1\text{ J/C}\right)$$
> Setting the zero reference at infinity ($V(\infty) = 0$), the potential of a point charge $Q$ at distance $r$ is
> $$V(r) = \frac{k_e Q}{r}$$
> and the electrostatic potential energy of a pair of point charges $q_1, q_2$ separated by $r_{12}$ is $U = \frac{k_e q_1 q_2}{r_{12}}$.

Because potential is a **scalar**, the total potential from multiple charges is an algebraic sum ($V = \sum k_e q_i / r_i$) with signs included without vector decomposition. For a charged particle of mass $m$ and charge $q$ moving freely through a potential difference $\Delta V$, conservation of mechanical energy from [[Work, Energy, Power, and Linear Momentum]] gives:

$$\Delta K + \Delta U = 0 \implies \frac{1}{2}m v_f^2 - \frac{1}{2}m v_i^2 = -q\,\Delta V$$

A positive charge accelerates spontaneously toward **lower** potential ($\Delta V < 0$); a negative charge (such as an electron) accelerates spontaneously toward **higher** potential ($\Delta V > 0$). In particle physics and electronics, energy is often stated in **electron-volts**: $1\text{ eV} = e(1\text{ V}) = 1.602 \times 10^{-19}\text{ J}$.

### Equipotential surfaces, potential gradient, and dielectric strength

An **equipotential surface** is any surface where $V$ has the same value at every point. Moving a charge along an equipotential requires zero work ($W = -q_0 \Delta V = 0$), which means $\mathbf{E} \cdot d\mathbf{l} = 0$ everywhere tangent to the surface: **electric field lines always intersect equipotential surfaces at right angles** and point from higher potential toward lower potential.

Inverting $\Delta V = -\int \mathbf{E}\cdot d\mathbf{l}$ gives the differential relation between field and potential:

$$\mathbf{E} = -\nabla V = -\left(\frac{\partial V}{\partial x}\hat{\mathbf{i}} + \frac{\partial V}{\partial y}\hat{\mathbf{j}} + \frac{\partial V}{\partial z}\hat{\mathbf{k}}\right)$$

In one dimension (such as between parallel plates separated by $d$ with voltage $V$), the magnitude of the **potential gradient** equals the electric field intensity: $E = -dV/dx$, or $E = V/d$ for a uniform field. Notice why $\text{V/m}$ and $\text{N/C}$ are identical SI units.

Every insulating medium has a finite ceiling on the electric field it can withstand before electrons are ripped free from its molecules and the insulator breaks down into a conducting spark path. That threshold field is the **dielectric strength** $E_{\max}$ (also called breakdown potential gradient). For dry air at standard temperature and pressure, $E_{\max} \approx 3.0 \times 10^6\text{ V/m} = 30\text{ kV/cm}$ (Theraja, Ch. 4, pp. 206-207). Sharp metallic points have tiny radii of curvature $r$, and since $E_{\text{surf}} = V/r$ on a sphere, sharp tips reach breakdown at much lower voltages than smooth spheres and initiate corona discharge.

![[phys-e8-03-equipotentials-breakdown.webp|480]]
*Figure 3. (a) Electric field lines (solid blue) and orthogonal equipotential contours (dashed teal) of an electric dipole, with the bisecting $V = 0$ plane. (b) Surface electric field $E = V/r$ of an isolated conducting sphere held at $1\text{ MV}$ vs. sphere radius $r$, showing the $r_{\min} = 33.3\text{ cm}$ threshold for dry-air breakdown at $3.0\text{ MV/m}$ (Theraja, Ch. 4, Ex. 4.12).*

> [!tip] Quick fact
> Zero electric field does **not** imply zero potential (inside a charged hollow conducting sphere, $E = 0$ while $V = k_e Q / R \ne 0$). Conversely, zero potential does **not** imply zero electric field (on the perpendicular bisector of an electric dipole, $V = 0$ everywhere while $\mathbf{E}$ points strongly from $+$ to $-$).

> [!example] Example 3.1: Work done moving a point charge (Theraja, Ch. 4, Ex. 4.10, p. 206)
> Two positive point charges $Q_1 = 12 \times 10^{-10}\text{ C}$ and $Q_2 = 8 \times 10^{-10}\text{ C}$ sit $10\text{ cm}$ apart in air. Calculate the external work required to bring the two charges $4\text{ cm}$ closer together (to a final separation of $6\text{ cm}$).
>
> **Solution.**
>
> Hold $Q_1$ fixed and compute the potential it creates at the initial and final positions of $Q_2$:
> $$V_a = \frac{k_e Q_1}{r_a} = \frac{(9.0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2)(12 \times 10^{-10}\text{ C})}{0.10\text{ m}} = 108\text{ V}$$
> $$V_b = \frac{k_e Q_1}{r_b} = \frac{(9.0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2)(12 \times 10^{-10}\text{ C})}{0.06\text{ m}} = 180\text{ V}$$
> The potential difference climbed by $Q_2$ is $\Delta V = V_b - V_a = 180 - 108 = 72\text{ V}$. The external work required equals the gain in potential energy:
> $$W_{\text{ext}} = Q_2\,\Delta V = (8 \times 10^{-10}\text{ C})(72\text{ V}) = 5.76 \times 10^{-8}\text{ J} = 57.6\text{ nJ}$$
>
> > [!success] Answer
> > $W_{\text{ext}} = 5.76 \times 10^{-8}\text{ J}$ ($57.6\text{ nJ}$).

> [!example] Example 3.2: Minimum sphere radius before air breakdown (Theraja, Ch. 4, Ex. 4.12, p. 207)
> Find the minimum radius of an isolated conducting sphere that can be charged to $V = 1.0 \times 10^6\text{ V}$ ($1\text{ MV}$) in air without sparking, given the dielectric strength of air $E_{\max} = 30{,}000\text{ V/cm}$. Also find the maximum charge the sphere holds at that limit.
>
> **Solution.**
>
> Convert dielectric strength to SI units: $E_{\max} = 30{,}000\text{ V/cm} = 3.0 \times 10^6\text{ V/m}$. On the surface of an isolated sphere of radius $r$ carrying charge $Q$:
> $$V = \frac{k_e Q}{r}, \qquad E_{\text{surf}} = \frac{k_e Q}{r^2}$$
> Dividing $V$ by $E_{\text{surf}}$ eliminates $Q$ directly:
> $$\frac{V}{E_{\text{surf}}} = r \implies r_{\min} = \frac{V}{E_{\max}} = \frac{1.0 \times 10^6\text{ V}}{3.0 \times 10^6\text{ V/m}} = 0.333\text{ m} = 33.3\text{ cm}$$
> At this radius and voltage, the stored charge is:
> $$Q_{\max} = \frac{V r_{\min}}{k_e} = \frac{(1.0 \times 10^6\text{ V})(0.3333\text{ m})}{9.0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2} = 3.70 \times 10^{-5}\text{ C} = 37.0\ \mu\text{C}$$
>
> > [!success] Answer
> > $r_{\min} = 0.333\text{ m}$ ($33.3\text{ cm}$); $Q_{\max} = 37.0\ \mu\text{C}$.

## 4. Capacitance, dielectrics, and electrostatic field energy

Any pair of isolated conductors separated by an insulator can store equal and opposite charges $+Q$ and $-Q$ when connected to a voltage source $V$. Because $\mathbf{E}$ scales linearly with $Q$, the potential difference $V = -\int \mathbf{E}\cdot d\mathbf{l}$ also scales linearly with $Q$. Their ratio is a pure property of geometry and the insulating material between them: **capacitance**.

> [!info] Definition: Capacitance $C$
> The capacitance of a two-conductor system is the magnitude of charge stored on either conductor per unit potential difference between them:
> $$C = \frac{Q}{V} \qquad \left(1\text{ farad (F)} = 1\text{ C/V}\right)$$
> Capacitance $C$ is always positive and depends solely on conductor geometry and the permittivity $\varepsilon = \varepsilon_0 \varepsilon_r$ of the dielectric, never on $Q$ or $V$ (Theraja, Ch. 5, p. 214).

### Deriving capacitance from Gauss's law

Every standard capacitance formula follows the exact same three-step sequence: (1) assume charge $+Q$ and $-Q$ on the conductors; (2) find $\mathbf{E}$ between them using Gauss's law; (3) integrate $V = \int_{+}^{-} \mathbf{E}\cdot d\mathbf{l}$ and divide $C = Q/V$:

1. **Parallel-plate capacitor** (plate area $A$, separation $d \ll \sqrt{A}$): Gauss's law gives uniform $E = Q/(\varepsilon A)$, so $V = Ed = Qd/(\varepsilon A)$ and
   $$C = \frac{\varepsilon_0 \varepsilon_r A}{d}$$
2. **Coaxial cylindrical capacitor** (inner radius $a$, outer radius $b$, length $L \gg b$): Gauss's law on a cylinder of radius $r$ gives $E(r) = \frac{Q}{2\pi\varepsilon L r}$. Integrating from $a$ to $b$ yields $V = \frac{Q}{2\pi\varepsilon L}\ln(b/a)$, so
   $$C = \frac{2\pi\varepsilon_0 \varepsilon_r L}{\ln(b/a)}$$
   Notice that the electric field is not uniform: $E(r) = \frac{V}{r\ln(b/a)}$ peaks at the inner conductor surface ($r = a$), where insulation breakdown always starts first (Theraja, Ch. 5, pp. 222-224).
3. **Concentric spherical capacitor** (inner radius $a$, outer radius $b$): $E(r) = \frac{Q}{4\pi\varepsilon r^2}$, so $V = \frac{Q}{4\pi\varepsilon}\left(\frac{1}{a} - \frac{1}{b}\right)$ and
   $$C = 4\pi\varepsilon_0 \varepsilon_r \frac{ab}{b - a}$$
   Letting $b \to \infty$ gives the self-capacitance of an isolated sphere of radius $a$: $C = 4\pi\varepsilon_0 \varepsilon_r a$.

### Dielectrics and composite insulation

Inserting a dielectric of relative permittivity $\varepsilon_r$ (often written $\kappa$ in physics texts) between charged plates aligns molecular dipoles against the applied field. Bound surface charges appear on the dielectric faces, reducing the internal electric field by a factor of $\varepsilon_r$ for a fixed free charge $Q$. Lower field means lower voltage $V = V_0 / \varepsilon_r$ for the same charge and raises capacitance to $C = \varepsilon_r C_0$.

When multiple flat dielectric layers of thicknesses $d_1, d_2, \dots, d_n$ and relative permittivities $\varepsilon_{r1}, \varepsilon_{r2}, \dots, \varepsilon_{rn}$ are stacked in series between parallel plates of area $A$, every layer carries the same electric flux density $D = Q/A$, so the electric field inside layer $i$ is $E_i = D / (\varepsilon_0 \varepsilon_{ri})$ and the total voltage is $V = \sum E_i d_i$. The equivalent capacitance is (Theraja, Ch. 5, p. 217):

$$C = \frac{\varepsilon_0 A}{\dfrac{d_1}{\varepsilon_{r1}} + \dfrac{d_2}{\varepsilon_{r2}} + \cdots + \dfrac{d_n}{\varepsilon_{rn}}}$$

Because $E_i \propto 1/\varepsilon_{ri}$, **the dielectric layer with the lowest relative permittivity carries the highest electric field stress**. An air gap ($\varepsilon_r = 1$) trapped inside high-voltage insulation ($\varepsilon_r \approx 4$ to $6$) therefore concentrates field stress by $4\times$ to $6\times$ and triggers partial discharge first.

![[phys-e8-04-capacitor-geometries.webp|480]]
*Figure 4. (a) Three-layer composite parallel-plate capacitor at $5\text{ kV}$, showing constant flux density $D = 34.0\ \mu\text{C/m}^2$ and piecewise-constant field $E_i$ peaking in the lowest-$\varepsilon_r$ layer (Example 4.1). (b) Radial field profile $E(r) = V/[r\ln(b/a)]$ in a coaxial cable at $600\text{ V}$, peaking at $332.2\text{ kV/m}$ on the inner core (Example 4.2).*

### Series and parallel combinations, stored energy, and plate force

For capacitors wired in **parallel** (same voltage $V$, charges add), $C_{\text{eq}} = C_1 + C_2 + \cdots + C_n$. For capacitors wired in **series** (same charge $Q$, voltages add), $\frac{1}{C_{\text{eq}}} = \frac{1}{C_1} + \frac{1}{C_2} + \cdots + \frac{1}{C_n}$. Notice this is the exact reverse of resistor combinations (see [[Electrical fundamentals & circuits]] for multi-branch capacitive networks).

Charging a capacitor from $q = 0$ to $q = Q$ requires pushing each increment $dq$ across the instantaneous voltage $v = q/C$. Integrating via [[Foundations of Integration]] gives the stored electrostatic potential energy:

$$U = \int_0^Q \frac{q}{C}\,dq = \frac{Q^2}{2C} = \frac{1}{2} Q V = \frac{1}{2} C V^2$$

Where does this energy live? Substituting $C = \varepsilon A / d$ and $V = Ed$ into $U = \frac{1}{2}CV^2$ gives $U = \left(\frac{1}{2}\varepsilon E^2\right)(A d)$. Dividing by the volume $Ad$ between the plates yields the **electrostatic energy density** (valid for every electric field in space, not only parallel plates):

$$u_E = \frac{1}{2}\varepsilon E^2 = \frac{1}{2} D E \qquad \left(\text{units: }\text{J/m}^3\right)$$

Using virtual work ($F = -dU/dx$ at constant charge $Q$), the attractive electrostatic force between the two opposite plates of a parallel-plate capacitor is:

$$F = \frac{Q^2}{2\varepsilon A} = \frac{1}{2}\varepsilon A E^2 = \frac{1}{2} Q E$$

Notice the factor of $\frac{1}{2}$: one plate cannot exert a force on itself, so the charge $Q$ on plate 2 sits only in the field $E_{\text{plate 1}} = \frac{\sigma}{2\varepsilon} = \frac{E}{2}$ produced by plate 1.

> [!tip] Quick fact
> When you alter a capacitor's plate spacing or insert a dielectric, check whether the **battery stays connected** (constant $V$: use $U = \frac{1}{2}CV^2$, so doubling $C$ doubles $U$ because the battery supplies extra charge) or is **disconnected first** (constant $Q$: use $U = \frac{Q^2}{2C}$, so doubling $C$ halves $U$ because the electric field pulls the dielectric or plates inward, doing positive mechanical work).

> [!example] Example 4.1: Three-layer composite parallel-plate capacitor (Theraja, Ch. 5, Ex. 5.5, p. 219)[^1]
> A parallel-plate capacitor has plate area $A = 100\text{ cm}^2$ and three series dielectric slabs, each $1\text{ mm}$ thick, with relative permittivities $\varepsilon_{r1} = 5.5$, $\varepsilon_{r2} = 2.2$, and $\varepsilon_{r3} = 1.5$. A potential difference of $V = 5{,}000\text{ V}$ is applied across the plates. Calculate (a) the equivalent capacitance, (b) the stored charge and flux density, and (c) the electric field intensity (potential gradient) in each dielectric.
>
> **Solution.**
>
> Convert geometry to SI: $A = 100 \times 10^{-4}\text{ m}^2 = 0.010\text{ m}^2$ and $d_1 = d_2 = d_3 = 1.0 \times 10^{-3}\text{ m}$.
>
> **Part (a):** Compute the effective air-equivalent thickness:
> $$\frac{d_1}{\varepsilon_{r1}} + \frac{d_2}{\varepsilon_{r2}} + \frac{d_3}{\varepsilon_{r3}} = (1.0 \times 10^{-3}\text{ m})\left(\frac{1}{5.5} + \frac{1}{2.2} + \frac{1}{1.5}\right) = (1.0 \times 10^{-3}\text{ m})(1.3030) = 1.3030 \times 10^{-3}\text{ m}$$
> $$C = \frac{\varepsilon_0 A}{\sum (d_i/\varepsilon_{ri})} = \frac{(8.854 \times 10^{-12}\text{ F/m})(0.010\text{ m}^2)}{1.3030 \times 10^{-3}\text{ m}} = 6.795 \times 10^{-11}\text{ F} = 67.95\text{ pF}$$
>
> **Part (b):** Stored charge and uniform flux density:
> $$Q = C V = (67.95 \times 10^{-12}\text{ F})(5{,}000\text{ V}) = 3.397 \times 10^{-7}\text{ C} = 0.340\ \mu\text{C}$$
> $$D = \frac{Q}{A} = \frac{3.397 \times 10^{-7}\text{ C}}{0.010\text{ m}^2} = 3.397 \times 10^{-5}\text{ C/m}^2 = 34.0\ \mu\text{C/m}^2$$
>
> **Part (c):** Electric field intensity $E_i = D / (\varepsilon_0 \varepsilon_{ri})$ in each layer:
> $$E_1 = \frac{3.397 \times 10^{-5}}{(8.854 \times 10^{-12})(5.5)} = 6.98 \times 10^5\text{ V/m} = 0.698\text{ MV/m}$$
> $$E_2 = \frac{3.397 \times 10^{-5}}{(8.854 \times 10^{-12})(2.2)} = 1.744 \times 10^6\text{ V/m} = 1.74\text{ MV/m}$$
> $$E_3 = \frac{3.397 \times 10^{-5}}{(8.854 \times 10^{-12})(1.5)} = 2.558 \times 10^6\text{ V/m} = 2.56\text{ MV/m}$$
> Verification: $V_1 + V_2 + V_3 = (E_1 + E_2 + E_3)(10^{-3}\text{ m}) = 698 + 1{,}744 + 2{,}558 = 5{,}000\text{ V}$, which matches the applied voltage.
>
> > [!success] Answer
> > (a) $C = 67.95\text{ pF}$.
> > (b) $Q = 0.340\ \mu\text{C}$, $D = 34.0\ \mu\text{C/m}^2$.
> > (c) $E_1 = 0.698\text{ MV/m}$, $E_2 = 1.74\text{ MV/m}$, $E_3 = 2.56\text{ MV/m}$.

> [!example] Example 4.2: Coaxial cable capacitance and peak electric stress (Theraja, Ch. 5, Ex. 5.9, pp. 223-224)[^2]
> A concentric (coaxial) cable has an inner conductor diameter of $3\text{ mm}$, an outer sheath inner diameter of $10\text{ mm}$, and insulation with relative permittivity $\varepsilon_r = 3$. Find its capacitance per meter. When $V = 600\text{ V}$ is applied between conductors, calculate the electric flux density $D$ and electric field intensity $E$ at (a) the inner conductor surface and (b) the outer sheath inner surface.
>
> **Solution.**
>
> The conductor radii are $a = 1.5\text{ mm} = 1.5 \times 10^{-3}\text{ m}$ and $b = 5.0\text{ mm} = 5.0 \times 10^{-3}\text{ m}$, so $b/a = 10/3$ and $\ln(b/a) = \ln(10/3) = 1.2040$.
>
> Capacitance per meter ($L = 1\text{ m}$):
> $$\frac{C}{L} = \frac{2\pi\varepsilon_0 \varepsilon_r}{\ln(b/a)} = \frac{2\pi(8.854 \times 10^{-12}\text{ F/m})(3)}{1.2040} = 1.386 \times 10^{-10}\text{ F/m} = 138.6\text{ pF/m}$$
> Charge per meter at $V = 600\text{ V}$:
> $$\frac{Q}{L} = \left(\frac{C}{L}\right)V = (138.62 \times 10^{-12}\text{ F/m})(600\text{ V}) = 8.317 \times 10^{-8}\text{ C/m} = 83.2\text{ nC/m}$$
>
> **Part (a) at inner surface ($r = a = 1.5 \times 10^{-3}\text{ m}$):**
> $$D_a = \frac{Q/L}{2\pi a} = \frac{8.317 \times 10^{-8}\text{ C/m}}{2\pi(1.5 \times 10^{-3}\text{ m})} = 8.825 \times 10^{-6}\text{ C/m}^2 = 8.83\ \mu\text{C/m}^2$$
> $$E_a = \frac{D_a}{\varepsilon_0 \varepsilon_r} = \frac{8.825 \times 10^{-6}\text{ C/m}^2}{(8.854 \times 10^{-12}\text{ F/m})(3)} = 3.322 \times 10^5\text{ V/m} = 332.2\text{ kV/m}$$
>
> **Part (b) at outer surface ($r = b = 5.0 \times 10^{-3}\text{ m}$):**
> $$D_b = \frac{Q/L}{2\pi b} = \frac{8.317 \times 10^{-8}\text{ C/m}}{2\pi(5.0 \times 10^{-3}\text{ m})} = 2.647 \times 10^{-6}\text{ C/m}^2 = 2.65\ \mu\text{C/m}^2$$
> $$E_b = \frac{D_b}{\varepsilon_0 \varepsilon_r} = \frac{2.647 \times 10^{-6}\text{ C/m}^2}{(8.854 \times 10^{-12}\text{ F/m})(3)} = 9.967 \times 10^4\text{ V/m} = 99.7\text{ kV/m}$$
> Direct check: $E_a / E_b = b / a = 5.0 / 1.5 = 3.333$, and $332.2 / 99.67 = 3.333$.
>
> > [!success] Answer
> > $C/L = 138.6\text{ pF/m}$.
> > (a) Inner surface: $D_a = 8.83\ \mu\text{C/m}^2$, $E_a = 332.2\text{ kV/m}$.
> > (b) Outer surface: $D_b = 2.65\ \mu\text{C/m}^2$, $E_b = 99.7\text{ kV/m}$.

> [!example] Example 4.3: Energy change when halving plate spacing at constant $V$ vs. constant $Q$ (Theraja, Ch. 5, Ex. 5.29, p. 235)
> A parallel-plate air capacitor with plate area $A = 120\text{ cm}^2$ and spacing $d_1 = 2\text{ mm}$ is charged to $V_0 = 100\text{ V}$. Find the change in stored energy when the spacing is reduced to $d_2 = 1\text{ mm}$ (a) with the $100\text{ V}$ supply kept connected, and (b) after disconnecting the supply.
>
> **Solution.**
>
> Initial and final capacitances ($A = 120 \times 10^{-4}\text{ m}^2 = 0.012\text{ m}^2$):
> $$C_1 = \frac{\varepsilon_0 A}{d_1} = \frac{(8.854 \times 10^{-12})(0.012)}{2.0 \times 10^{-3}} = 53.12\text{ pF}, \qquad C_2 = \frac{\varepsilon_0 A}{d_2} = 106.25\text{ pF}$$
> Initial stored energy:
> $$U_1 = \frac{1}{2} C_1 V_0^2 = \frac{1}{2}(53.12 \times 10^{-12}\text{ F})(100\text{ V})^2 = 2.656 \times 10^{-7}\text{ J} = 0.266\ \mu\text{J}$$
>
> **Part (a) Constant voltage ($V = 100\text{ V}$):**
> $$U_2 = \frac{1}{2} C_2 V_0^2 = \frac{1}{2}(106.25 \times 10^{-12})(100)^2 = 0.531\ \mu\text{J}$$
> $$\Delta U = U_2 - U_1 = +0.266\ \mu\text{J} \quad \text{(stored energy doubles; the supply pushes extra charge onto the plates)}$$
>
> **Part (b) Constant charge ($Q = C_1 V_0$):**
> Since $U = Q^2/(2C)$ and $C_2 = 2 C_1$, the final energy is half the initial energy:
> $$U_2 = \frac{U_1}{2} = 0.133\ \mu\text{J}$$
> $$\Delta U = U_2 - U_1 = -0.133\ \mu\text{J} \quad \text{(stored energy drops by half as the plates attract inward)}$$
>
> > [!success] Answer
> > (a) At constant voltage: $\Delta U = +0.266\ \mu\text{J}$ (increase).
> > (b) At constant charge: $\Delta U = -0.133\ \mu\text{J}$ (decrease).

## 5. Microscopic conduction, resistance, and power

In electrostatics, free electrons settle quickly until $\mathbf{E} = \mathbf{0}$ inside a conductor. Connecting a battery across a closed conducting loop breaks equilibrium: the battery maintains a steady electric field $\mathbf{E}$ along the wire and drives a steady flow of charge called **electric current**.

### Current, current density, and drift velocity

**Electric current** is the net rate at which charge crosses a conductor cross-section $A$: $I = dQ/dt$ ($1\text{ A} = 1\text{ C/s}$, AERC Day 24, p. 5). By universal engineering convention, **conventional current** points in the direction positive charge would move (the direction of $\mathbf{E}$). In metallic wires, the actual mobile carriers are negatively charged electrons drifting in the **opposite** direction to $\mathbf{E}$ and $I$.

Consider a cylindrical wire segment of cross-section $A$ containing $n$ free electrons per unit volume, each of charge magnitude $e$ that drift with average velocity $v_d$. In time $\Delta t$, all electrons within distance $\Delta x = v_d\,\Delta t$ cross the end face and transfer charge $\Delta Q = n e (A v_d\,\Delta t)$. Dividing by $\Delta t$ connects macroscopic current to microscopic motion (Theraja, Ch. 1, p. 2):

> [!info] Definition: Microscopic current and current density
> $$I = n e A v_d, \qquad \mathbf{J} = \frac{I}{A}\,\hat{\mathbf{u}} = n q \mathbf{v}_d \qquad \left(J\text{ in A/m}^2\right)$$
> where $n$ is the free charge-carrier density ($\text{m}^{-3}$), $e = 1.602 \times 10^{-19}\text{ C}$, $A$ is the cross-sectional area ($\text{m}^2$), and $v_d$ is the average drift speed ($\text{m/s}$).

Why does a light turn on immediately when you flip a wall switch if electrons drift slower than a snail? Because the **electric field** propagates along the wire at a large fraction of the speed of light ($\sim 2 \times 10^8\text{ m/s}$), nudging all free electrons already sitting inside the lamp filament into motion almost simultaneously (Theraja, Ch. 1, p. 2).

### Resistivity, macroscopic Ohm's law, and temperature dependence

As electrons accelerate in $\mathbf{E}$, they collide repeatedly with vibrating metal lattice ions, losing kinetic energy to thermal vibration (Joule heat) and settling into a steady drift speed proportional to $E$. That produces **microscopic Ohm's law**:

$$\mathbf{J} = \sigma \mathbf{E} = \frac{\mathbf{E}}{\rho}$$

where $\sigma$ is electrical conductivity ($\text{S/m}$) and $\rho = 1/\sigma$ is **resistivity** ($\Omega\cdot\text{m}$). For a uniform wire of length $L$ and cross-section $A$ with voltage $V = EL$ and current $I = JA$, substituting into $J = E/\rho$ gives macroscopic **Ohm's law** and the **resistance formula** (AERC Day 24, p. 5; Theraja, Ch. 1, pp. 4-5):

$$V = I R, \qquad R = \rho \frac{L}{A}$$

In US and Philippine electrical practice, circular wire cross-sections are also specified in **circular mils** ($\text{CM}$), where $1\text{ mil} = 0.001\text{ in}$ and $A_{\text{CM}} = d_{\text{mils}}^2 = (1000\,d_{\text{in}})^2$ (AERC Day 24, p. 5).

In pure metals, raising temperature makes lattice ions vibrate more vigorously, increasing electron collisions and raising resistivity nearly linearly over moderate ranges (Theraja, Ch. 1, pp. 10-12):

$$R_T = R_{\text{ref}}\left[1 + \alpha_{\text{ref}}(T - T_{\text{ref}})\right], \qquad \alpha_T = \frac{\alpha_0}{1 + \alpha_0 T}$$

Here $\alpha_{\text{ref}}$ (${}^\circ\text{C}^{-1}$) is the **temperature coefficient of resistance** defined specifically at $T_{\text{ref}}$. Note that semiconductors (silicon, carbon) and electrolytes have **negative** $\alpha$: heating releases more charge carriers and lowers resistance.

### EMF, internal resistance, Joule heating, and maximum power transfer

A battery or generator does non-electrostatic work (chemical or mechanical) to lift charge from low potential to high potential. Its **electromotive force (EMF)** $\mathcal{E}$ is the open-circuit voltage (work per unit charge supplied by the source). Every real source also has an **internal resistance** $r$. When the source supplies current $I$ to an external load $R_L$:

$$I = \frac{\mathcal{E}}{R_L + r}, \qquad V_T = \mathcal{E} - I r \quad \text{(discharging)}$$

If a stronger external source forces current *backward* into the positive terminal to recharge the battery, the internal drop reverses sign and $V_T = \mathcal{E} + I r$ (charging).

The electrical power delivered to any circuit element carrying current $I$ across voltage $V$ is $P = V I$ (AERC Day 24, p. 5). In a pure resistor, this power converts entirely into thermal energy (**Joule heating**):

$$P = V I = I^2 R = \frac{V^2}{R}, \qquad E_{\text{heat}} = P t = I^2 R t$$

For a fixed source $(\mathcal{E}, r)$ feeding a variable load $R_L$, the load power $P_L = I^2 R_L = \frac{\mathcal{E}^2 R_L}{(R_L + r)^2}$ reaches its maximum when $dP_L/dR_L = 0$, which occurs at **impedance matching** $R_L = r$. At maximum power transfer, $P_{\max} = \mathcal{E}^2 / (4r)$, and exactly half of the generated power is wasted inside $r$; the resulting electrical efficiency is $\eta = R_L / (R_L + r) = 50\%$.

![[phys-e8-05-drift-and-emf.webp|480]]
*Figure 5. (a) Microscopic conduction model showing free electrons drifting opposite to the applied electric field $\mathbf{E}$ and conventional current $I$. (b) Normalized load power $P_L/P_{\max}$ and terminal voltage ratio $V_T/\mathcal{E}$ (equal to electrical efficiency $\eta$) vs. $R_L/r$, peaking at $R_L = r$ with $\eta = 50\%$.*

> [!example] Example 5.1: Electron drift speed and transit time in copper (Theraja, Ch. 1, Ex. 1.2, p. 2)
> A copper conductor of cross-sectional area $A = 1\text{ cm}^2$ and length $L = 10\text{ km}$ carries a steady current of $I = 1\text{ A}$. Given copper's free-electron density $n = 8.5 \times 10^{28}\text{ m}^{-3}$ and $e = 1.6 \times 10^{-19}\text{ C}$, find (a) the electron drift velocity and (b) the time required for one electron to travel the full $10\text{ km}$ length.
>
> **Solution.**
>
> Convert area and length to SI: $A = 1\text{ cm}^2 = 1.0 \times 10^{-4}\text{ m}^2$, $L = 10\text{ km} = 1.0 \times 10^4\text{ m}$.
>
> **Part (a):** Solve $I = n e A v_d$ for $v_d$:
> $$v_d = \frac{I}{n e A} = \frac{1.0\text{ A}}{(8.5 \times 10^{28}\text{ m}^{-3})(1.6 \times 10^{-19}\text{ C})(1.0 \times 10^{-4}\text{ m}^2)} = 7.35 \times 10^{-7}\text{ m/s} = 0.735\ \mu\text{m/s}$$
>
> **Part (b):** Transit time at constant drift speed:
> $$t = \frac{L}{v_d} = \frac{1.0 \times 10^4\text{ m}}{7.353 \times 10^{-7}\text{ m/s}} = 1.36 \times 10^{10}\text{ s}$$
> Converting to years ($1\text{ yr} = 365 \times 24 \times 3600 = 3.1536 \times 10^7\text{ s}$):
> $$t = \frac{1.360 \times 10^{10}\text{ s}}{3.1536 \times 10^7\text{ s/yr}} = 431\text{ years}$$
>
> > [!success] Answer
> > (a) $v_d = 7.35 \times 10^{-7}\text{ m/s}$ ($0.735\ \mu\text{m/s}$).
> > (b) $t = 1.36 \times 10^{10}\text{ s} \approx 431\text{ years}$.

> [!example] Example 5.2: Filament length of an incandescent lamp at operating temperature (Theraja, Ch. 1, Ex. 1.21, p. 16)
> A $240\text{ V}$, $60\text{ W}$ metal-filament lamp operates at a filament temperature of $2420\,{}^\circ\text{C}$. The wire diameter is $d = 0.02\text{ mm}$, its resistivity at $20\,{}^\circ\text{C}$ is $\rho_{20} = 4.3\ \mu\Omega\cdot\text{cm}$, and its temperature coefficient at $20\,{}^\circ\text{C}$ is $\alpha_{20} = 0.005\,{}^\circ\text{C}^{-1}$. Find the required filament length $L$.
>
> **Solution.**
>
> First find the hot operating resistance from rated voltage and power:
> $$R_{2420} = \frac{V^2}{P} = \frac{(240\text{ V})^2}{60\text{ W}} = 960\ \Omega$$
> Scale back to the cold resistance at $20\,{}^\circ\text{C}$ ($\Delta T = 2420 - 20 = 2400\,{}^\circ\text{C}$):
> $$R_{2420} = R_{20}\left[1 + \alpha_{20}\Delta T\right] \implies 960 = R_{20}\left[1 + (0.005)(2400)\right] = 13\,R_{20}$$
> $$R_{20} = \frac{960}{13} = 73.85\ \Omega$$
> Convert $\rho_{20}$ and wire cross-sectional area $A$ to SI ($\rho_{20} = 4.3 \times 10^{-6}\ \Omega\cdot\text{cm} = 4.3 \times 10^{-8}\ \Omega\cdot\text{m}$, $d = 2.0 \times 10^{-5}\text{ m}$):
> $$A = \frac{\pi d^2}{4} = \frac{\pi (2.0 \times 10^{-5}\text{ m})^2}{4} = 3.142 \times 10^{-10}\text{ m}^2$$
> Solve $R_{20} = \rho_{20} L / A$ for $L$:
> $$L = \frac{R_{20} A}{\rho_{20}} = \frac{(73.85\ \Omega)(3.142 \times 10^{-10}\text{ m}^2)}{4.3 \times 10^{-8}\ \Omega\cdot\text{m}} = 0.540\text{ m} = 54.0\text{ cm}$$
>
> > [!success] Answer
> > $L = 54.0\text{ cm}$ ($0.540\text{ m}$).

## 6. Kirchhoff's rules and RC circuit transients

When a DC network contains multiple voltage sources in different branches or bridge connections that cannot reduce to simple series and parallel resistor groups, **Kirchhoff's two rules** handle any topology by translating two fundamental conservation laws into linear algebra (Theraja, Ch. 2, p. 53).

### Kirchhoff's junction and loop rules

> [!info] Definition: Kirchhoff's rules
> 1. **Junction rule (KCL, conservation of charge):** At any node in a steady-state circuit, charge cannot accumulate, so the algebraic sum of currents meeting at the node is zero:
>    $$\sum I_{\text{in}} = \sum I_{\text{out}} \qquad \text{or} \qquad \sum I = 0$$
> 2. **Loop rule (KVL, conservation of energy):** Because the electrostatic field is conservative, the algebraic sum of all potential rises and drops around any closed loop is zero:
>    $$\sum \Delta V = 0$$

Consistent sign conventions prevent sign errors when walking around a loop:
- Crossing an EMF source from $-$ to $+$: potential **rises** ($+\mathcal{E}$); from $+$ to $-$: potential **drops** ($-\mathcal{E}$).
- Crossing a resistor **with** the assumed current direction: potential **drops** ($-IR$); **against** the assumed current direction: potential **rises** ($+IR$).

If a solved branch current comes out **negative**, the arithmetic is valid; the actual current has that exact magnitude in the opposite direction to your initial arrow.

### First-order RC charging and discharging transients

Connecting a resistor $R$ and an uncharged capacitor $C$ in series with a DC battery $\mathcal{E}$ produces a time-varying current. At $t = 0^+$, the uncharged capacitor has $v_C(0^+) = q(0^+)/C = 0$, acting momentarily like a **short circuit** with peak initial current $I_0 = \mathcal{E}/R$. As charge accumulates on the plates, $v_C$ rises and opposes the battery until, as $t \to \infty$, $v_C \to \mathcal{E}$ and $i \to 0$, so the fully charged capacitor acts like an **open circuit**.

Applying KVL around the charging loop gives a first-order separable differential equation (Capote & Mandawe, Ch. 9, p. 240):

$$\mathcal{E} - i R - \frac{q}{C} = 0 \implies R\frac{dq}{dt} + \frac{q}{C} = \mathcal{E}$$

Separating variables and integrating from $q(0) = 0$ to $q(t)$ using [[Foundations of Integration]]:

$$\int_0^q \frac{dq'}{q' - C\mathcal{E}} = -\int_0^t \frac{dt'}{RC} \implies \ln\left(\frac{C\mathcal{E} - q}{C\mathcal{E}}\right) = -\frac{t}{RC}$$

Defining the **RC time constant** $\tau = RC$ (units: $\Omega\cdot\text{F} = \text{s}$) yields the complete charging and discharging equations:

- **Charging from $v_C(0) = 0$:**
  $$q(t) = C\mathcal{E}\left(1 - e^{-t/\tau}\right), \qquad v_C(t) = \mathcal{E}\left(1 - e^{-t/\tau}\right), \qquad i(t) = \frac{dq}{dt} = \frac{\mathcal{E}}{R}e^{-t/\tau}$$
- **Discharging from initial voltage $V_0$ ($Q_0 = CV_0$) through $R$:**
  $$q(t) = Q_0\,e^{-t/\tau}, \qquad v_C(t) = V_0\,e^{-t/\tau}, \qquad i(t) = -\frac{V_0}{R}e^{-t/\tau}$$

At $t = 1\tau$, a charging capacitor reaches $1 - e^{-1} = 63.2\%$ of $\mathcal{E}$ while current falls to $e^{-1} = 36.8\%$ of $I_0$. At $t = 5\tau$, the capacitor reaches $1 - e^{-5} = 99.3\%$ of $\mathcal{E}$, which engineering practice treats as steady state.

Integrating the resistor's Joule heating over the full charging interval yields a direct energy balance (Theraja, Ch. 5, Ex. 5.32, p. 237):

$$W_R = \int_0^\infty i^2 R\,dt = \int_0^\infty \frac{\mathcal{E}^2}{R}e^{-2t/(RC)}\,dt = \frac{\mathcal{E}^2}{R}\left(\frac{RC}{2}\right) = \frac{1}{2}C\mathcal{E}^2$$

Meanwhile, the battery delivers total work $W_{\text{batt}} = Q_{\text{final}}\mathcal{E} = C\mathcal{E}^2$, and the capacitor stores $U_C = \frac{1}{2}C\mathcal{E}^2$. **Exactly 50% of the battery's energy is always dissipated as heat in the resistor during constant-voltage charging, completely independent of the resistance value $R$.**

![[phys-e8-06-kirchhoff-rc-transients.webp|480]]
*Figure 6. (a) Two-battery parallel circuit with internal resistances supplying a $10\ \Omega$ load, where the stronger $12\text{ V}$ battery charges the weaker $8\text{ V}$ battery (Example 6.1). (b) Normalized first-order RC charging voltage $v_C(t)/\mathcal{E}$ and exponential decay $e^{-t/\tau}$ showing the $1\tau$ ($63.2\%$ / $36.8\%$) and $5\tau$ ($99.3\%$) benchmarks.*

> [!example] Example 6.1: Two unequal batteries in parallel feeding a load (Theraja, Ch. 2, Ex. 2.11, p. 62)
> Two batteries $A$ ($\mathcal{E}_A = 12\text{ V}$, $r_A = 2\ \Omega$) and $B$ ($\mathcal{E}_B = 8\text{ V}$, $r_B = 1\ \Omega$) are connected in parallel across a $10\ \Omega$ external load resistor (Figure 6a). Using Kirchhoff's rules, find the current in each battery, the load current, and the terminal voltage across the load.
>
> **Solution.**
>
> Assume battery $A$ supplies upward current $I_A$ and battery $B$ supplies upward current $I_B$ into the top node $D$. By KCL at node $D$, the downward load current is $I_L = I_A + I_B$.
>
> Apply KVL clockwise around the left loop (up through $A$, down through $B$):
> $$+12 - 2 I_A + 1 I_B - 8 = 0 \implies 2 I_A - I_B = 4 \qquad \text{(1)}$$
> Apply KVL clockwise around the right loop (up through $B$, down through the $10\ \Omega$ load):
> $$+8 - 1 I_B - 10(I_A + I_B) = 0 \implies 10 I_A + 11 I_B = 8 \qquad \text{(2)}$$
> From Equation (1), $I_B = 2 I_A - 4$. Substitute into Equation (2):
> $$10 I_A + 11(2 I_A - 4) = 8 \implies 32 I_A = 52 \implies I_A = 1.625\text{ A}$$
> Then:
> $$I_B = 2(1.625) - 4 = -0.750\text{ A}$$
> The negative sign means $0.750\text{ A}$ flows **downward into** the positive terminal of battery $B$, so battery $A$ is charging battery $B$ while powering the load.
>
> Load current and load terminal voltage:
> $$I_L = I_A + I_B = 1.625 + (-0.750) = 0.875\text{ A}$$
> $$V_L = I_L R_L = (0.875\text{ A})(10\ \Omega) = 8.75\text{ V}$$
> Check terminal voltages: $V_A = 12 - (1.625)(2) = 8.75\text{ V}$ and $V_B = 8 + (0.750)(1) = 8.75\text{ V}$. Both agree.
>
> > [!success] Answer
> > $I_A = 1.625\text{ A}$ (discharging); $I_B = 0.750\text{ A}$ (charging); $I_L = 0.875\text{ A}$; $V_L = 8.75\text{ V}$.

> [!example] Example 6.2: First-order RC charging transient and energy balance (Capote & Mandawe, Ch. 9, p. 240; Theraja, Ch. 5, Ex. 5.32, p. 237)
> An uncharged $50\ \mu\text{F}$ capacitor is connected in series with a $20\text{ k}\Omega$ resistor and an ideal $12\text{ V}$ DC supply at $t = 0$. Find (a) the time constant $\tau$, (b) the capacitor voltage and circuit current at $t = 1.5\text{ s}$, (c) the time required to reach $90\%$ of the final voltage, and (d) the total energy stored in the capacitor and dissipated in the resistor once fully charged.
>
> **Solution.**
>
> **Part (a):** Time constant:
> $$\tau = R C = (20 \times 10^3\ \Omega)(50 \times 10^{-6}\text{ F}) = 1.00\text{ s}$$
>
> **Part (b):** At $t = 1.5\text{ s}$ ($t/\tau = 1.5$, $e^{-1.5} = 0.2231$):
> $$v_C(1.5\text{ s}) = \mathcal{E}\left(1 - e^{-t/\tau}\right) = (12\text{ V})(1 - 0.2231) = 9.32\text{ V}$$
> $$i(1.5\text{ s}) = \frac{\mathcal{E}}{R}e^{-t/\tau} = \frac{12\text{ V}}{20 \times 10^3\ \Omega}(0.2231) = 1.34 \times 10^{-4}\text{ A} = 0.134\text{ mA}$$
>
> **Part (c):** Solve $v_C / \mathcal{E} = 0.90 = 1 - e^{-t/\tau}$:
> $$e^{-t/\tau} = 0.10 \implies t = -\tau \ln(0.10) = (1.00\text{ s})(2.3026) = 2.30\text{ s}$$
>
> **Part (d):** Final stored energy and total resistor heat:
> $$U_C = \frac{1}{2} C \mathcal{E}^2 = \frac{1}{2}(50 \times 10^{-6}\text{ F})(12\text{ V})^2 = 3.60 \times 10^{-3}\text{ J} = 3.60\text{ mJ}$$
> $$W_R = \frac{1}{2} C \mathcal{E}^2 = 3.60\text{ mJ} \qquad \left(W_{\text{batt}} = U_C + W_R = 7.20\text{ mJ}\right)$$
>
> > [!success] Answer
> > (a) $\tau = 1.00\text{ s}$.
> > (b) $v_C(1.5\text{ s}) = 9.32\text{ V}$, $i(1.5\text{ s}) = 0.134\text{ mA}$.
> > (c) $t_{90\%} = 2.30\text{ s}$.
> > (d) $U_C = 3.60\text{ mJ}$ and $W_R = 3.60\text{ mJ}$.

## 7. Self-checks

> [!question]- Self-check 1: Zero-field point between two like charges
> Two positive point charges $q_1 = +4.0\ \mu\text{C}$ (at $x = 0$) and $q_2 = +1.0\ \mu\text{C}$ (at $x = 0.60\text{ m}$) lie on the $x$-axis. At what coordinate $x$ between them is the net electric field zero?
>
> > [!success]- Answer
> > Between two like charges, the individual fields point in opposite directions. Set magnitudes equal:
> > $$\frac{k_e (4.0\ \mu\text{C})}{x^2} = \frac{k_e (1.0\ \mu\text{C})}{(0.60 - x)^2} \implies \frac{2}{x} = \frac{1}{0.60 - x} \implies 1.20 - 2x = x \implies x = 0.40\text{ m}$$
> > The null point sits closer to the weaker charge, at $x = 0.40\text{ m}$.

> [!question]- Self-check 2: Inside vs. outside a uniform insulating solid sphere
> A solid insulating sphere of radius $R = 10\text{ cm}$ carries a uniformly distributed charge $Q = 5.0\ \mu\text{C}$. Compare the electric field magnitude at $r = 5.0\text{ cm}$ (inside) and $r = 20\text{ cm}$ (outside).
>
> > [!success]- Answer
> > Inside ($r = R/2$): $E_{\text{in}} = \dfrac{k_e Q r}{R^3} = \dfrac{(8.988 \times 10^9)(5.0 \times 10^{-6})(0.05)}{(0.10)^3} = 2.25\text{ MN/C}$.
> > Outside ($r = 2R$): $E_{\text{out}} = \dfrac{k_e Q}{r^2} = \dfrac{(8.988 \times 10^9)(5.0 \times 10^{-6})}{(0.20)^2} = 1.12\text{ MN/C}$.
> > Ratio: $E_{\text{in}} / E_{\text{out}} = 2.00$.

> [!question]- Self-check 3: Electron speed across a potential difference
> An electron ($m_e = 9.109 \times 10^{-31}\text{ kg}$, $q = -1.602 \times 10^{-19}\text{ C}$) starts from rest and accelerates through a potential rise of $\Delta V = +500\text{ V}$. Find its final speed.
>
> > [!success]- Answer
> > By energy conservation, $\frac{1}{2}m_e v^2 = e\,\Delta V$:
> > $$v = \sqrt{\frac{2 e\,\Delta V}{m_e}} = \sqrt{\frac{2(1.602 \times 10^{-19}\text{ C})(500\text{ V})}{9.109 \times 10^{-31}\text{ kg}}} = 1.33 \times 10^7\text{ m/s}$$

> [!question]- Self-check 4: Inserting a dielectric slab with battery connected vs. disconnected
> A parallel-plate air capacitor is charged to $V_0$. A dielectric slab with $\varepsilon_r = 4$ fills the gap completely. What happens to $C$, $V$, $Q$, and $U$ if the battery (a) remains connected, or (b) is disconnected first?
>
> > [!success]- Answer
> > (a) **Battery connected ($V = V_0$ fixed):** $C \to 4C_0$, $V$ unchanged, $Q = CV \to 4Q_0$, and $U = \frac{1}{2}CV^2 \to 4U_0$.
> > (b) **Battery disconnected ($Q = Q_0$ fixed):** $C \to 4C_0$, $Q$ unchanged, $V = Q/C \to V_0/4$, and $U = Q^2/(2C) \to U_0/4$.

> [!question]- Self-check 5: Stretching a wire at constant volume
> A copper wire of resistance $R$ is drawn uniformly to twice its original length ($L' = 2L$) without losing any metal. What is its new resistance $R'$?
>
> > [!success]- Answer
> > Constant volume ($V_{\text{vol}} = A L = A' L'$) means doubling $L$ halves the cross-sectional area ($A' = A/2$). Therefore:
> > $$R' = \rho \frac{L'}{A'} = \rho \frac{2L}{A/2} = 4\left(\rho\frac{L}{A}\right) = 4R$$

> [!question]- Self-check 6: RC discharging time
> A $100\ \mu\text{F}$ capacitor charged to $24\text{ V}$ discharges through a $10\text{ k}\Omega$ resistor. How long does it take for the capacitor voltage to drop to $6.0\text{ V}$?
>
> > [!success]- Answer
> > Time constant $\tau = RC = (10 \times 10^3\ \Omega)(100 \times 10^{-6}\text{ F}) = 1.00\text{ s}$. From $v_C(t) = V_0 e^{-t/\tau}$:
> > $$\frac{6.0}{24.0} = 0.25 = e^{-t/\tau} \implies t = \tau \ln(4) = (1.00\text{ s})(1.386) = 1.39\text{ s}$$

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Identify the regime first.** Are charges static (Sections 1-4) or flowing (Sections 5-6)? In electrostatics, never use $V = IR$; in DC circuits, use Kirchhoff's rules and $V = IR$.
2. **Choose between vector Coulomb, Gauss's law, and scalar potential.**
   - Point charges asking for force or field: draw arrows first, resolve into $(x, y)$ components, use symmetry to cancel perpendicular parts.
   - Spherical, cylindrical, or planar symmetry: apply Gauss's law immediately ($\oint \mathbf{E}\cdot d\mathbf{A} = Q_{\text{enc}}/\varepsilon_0$); do not integrate $dq$.
   - Work, speed of a charged particle, or voltage between points: skip forces and go straight to scalar potential $V = \sum k_e q_i / r_i$ and $\Delta K = -q\,\Delta V$.
3. **Check dielectric boundary conditions on capacitor problems.** Ask two questions before writing a formula: (a) Are layers in series (same $D$, $C = \varepsilon_0 A / \sum (d_i/\varepsilon_{ri})$, peak $E$ in lowest $\varepsilon_r$) or parallel (same $E$, capacitances add)? (b) Is the battery connected (constant $V$) or disconnected (constant $Q$)?
4. **Watch conductor geometry scaling.** For stretched wires at constant volume, $R \propto L^2 \propto 1/A^2 \propto 1/d^4$. For temperature scaling, check which reference temperature $\alpha$ is defined at.
5. **Anchor RC transients at $t = 0^+$ and $t = \infty$.** Compute $\tau = RC$ first (remember $\text{k}\Omega \times \mu\text{F} = \text{ms}$ and $\text{M}\Omega \times \mu\text{F} = \text{s}$). Use $1 - e^{-t/\tau}$ for rising charging voltage and $e^{-t/\tau}$ for all decaying quantities (charging current and discharging voltage/current).

## Appendix A. Formula sheet

| Quantity / Law | Equation | SI Units / Notes |
| :--- | :--- | :--- |
| Coulomb's law | $F = \dfrac{k_e |q_1 q_2|}{\varepsilon_r r^2}$ | $k_e = 8.988 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$ |
| Electric field & dipole | $\mathbf{E} = \mathbf{F}/q_0$, $\boldsymbol{\tau} = \mathbf{p}\times\mathbf{E}$, $U = -\mathbf{p}\cdot\mathbf{E}$ | $\text{N/C} = \text{V/m}$; $\mathbf{p} = q\mathbf{d}$ |
| Charged ring (on axis) | $E_x = \dfrac{k_e Q x}{(x^2 + R^2)^{3/2}}$ | Peak at $x = R/\sqrt{2}$ |
| Gauss's law & flux density | $\oint \mathbf{E}\cdot d\mathbf{A} = \dfrac{Q_{\text{enc}}}{\varepsilon_0}$, $\mathbf{D} = \varepsilon_0 \varepsilon_r \mathbf{E}$ | $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$ |
| Symmetry fields | Line: $\dfrac{\lambda}{2\pi\varepsilon_0 r}$; Sheet: $\dfrac{\sigma}{2\varepsilon_0}$; Plates: $\dfrac{\sigma}{\varepsilon_0}$ | Solid sphere ($r<R$): $\dfrac{k_e Q r}{R^3}$ |
| Potential & gradient | $V = \dfrac{k_e Q}{r}$, $\Delta V = -\int \mathbf{E}\cdot d\mathbf{l}$, $\mathbf{E} = -\nabla V$ | $1\text{ V} = 1\text{ J/C}$; $1\text{ eV} = 1.602 \times 10^{-19}\text{ J}$ |
| Capacitance geometries | Plate: $\dfrac{\varepsilon A}{d}$; Coax: $\dfrac{2\pi\varepsilon L}{\ln(b/a)}$; Sphere: $\dfrac{4\pi\varepsilon ab}{b-a}$ | Composite series: $\dfrac{\varepsilon_0 A}{\sum (d_i/\varepsilon_{ri})}$ |
| Capacitor energy & force | $U = \frac{1}{2}CV^2 = \frac{Q^2}{2C}$, $u_E = \frac{1}{2}\varepsilon E^2$, $F = \frac{1}{2}\varepsilon A E^2$ | $U$ in $\text{J}$, $u_E$ in $\text{J/m}^3$ |
| Drift current & resistance | $I = n e A v_d$, $\mathbf{J} = \sigma\mathbf{E}$, $R = \rho L/A$ | $A_{\text{CM}} = (1000\,d_{\text{in}})^2$ |
| Temperature resistance | $R_T = R_{\text{ref}}[1 + \alpha_{\text{ref}}(T - T_{\text{ref}})]$ | $\alpha_T = \alpha_0 / (1 + \alpha_0 T)$ |
| Real source & power | $V_T = \mathcal{E} \mp I r$, $P = VI = I^2 R = V^2/R$ | Max power at $R_L = r$ ($\eta = 50\%$) |
| Kirchhoff's rules | $\sum I = 0$ (node), $\sum \Delta V = 0$ (loop) | Charge & energy conservation |
| RC charging ($\tau = RC$) | $v_C = \mathcal{E}(1 - e^{-t/\tau})$, $i = (\mathcal{E}/R)e^{-t/\tau}$ | $W_R = U_C = \frac{1}{2}C\mathcal{E}^2$ |
| RC discharging | $v_C = V_0 e^{-t/\tau}$, $i = -(V_0/R)e^{-t/\tau}$ | $1\tau \to 36.8\%$, $5\tau \to 0.67\%$ |

## Appendix B. Board traps

1. **Adding Coulomb forces or electric fields as scalars.** Always resolve non-collinear vectors into components; two equal forces at $60^\circ$ give $\sqrt{3}\,F$, not $2F$.
2. **Putting the sign of $q$ into $F = k_e q_1 q_2 / r^2$ and also applying a direction arrow.** Use magnitudes in Coulomb's formula and assign vector directions from like-repel / opposite-attract. By contrast, **always** keep algebraic signs in scalar potential $V = \sum k_e q_i / r_i$.
3. **Confusing $E = 0$ inside a conducting shell with $V = 0$.** Inside a hollow conductor of radius $R$, $E = 0$, so $V$ is constant and equal to the surface potential $k_e Q / R$.
4. **Assuming a solid insulating sphere has $E = 0$ inside.** Only conductors (and hollow shells with no interior charge) have $E = 0$ inside; a uniformly charged solid insulator has $E = k_e Q r / R^3$.
5. **Using $\sigma / (2\varepsilon_0)$ for a conducting surface.** An infinite non-conducting sheet has $E = \sigma / (2\varepsilon_0)$ on each side, whereas just outside a conductor (or between opposite parallel plates), $E = \sigma / \varepsilon_0$.
6. **Reversing series and parallel formulas for capacitors.** Capacitors in parallel add ($C_1 + C_2$); capacitors in series add reciprocally.
7. **Forgetting whether the battery is connected during a capacitor change.** Constant $V$ means $U \propto C$; constant $Q$ means $U \propto 1/C$.
8. **Assuming breakdown happens in the highest-$\varepsilon_r$ layer.** In a series composite dielectric, $D$ is uniform, so $E_i = D / (\varepsilon_0 \varepsilon_{ri})$ is **largest** in the layer with the **lowest** $\varepsilon_r$ (for example, an air gap).
9. **Evaluating coaxial cable stress at the outer sheath instead of the core.** Since $E(r) = V/[r\ln(b/a)]$, peak electric stress always occurs at the smallest radius $r = a$.
10. **Scaling stretched-wire resistance linearly with length.** Pulling a wire to $n$ times its length at constant volume reduces its area to $A/n$, so $R$ increases by $n^2$, not $n$.
11. **Applying $\alpha_0$ directly at a non-zero reference temperature.** If $\alpha_0$ is given at $0\,{}^\circ\text{C}$, either reference both temperatures to $0\,{}^\circ\text{C}$ via $R_2 / R_1 = (1 + \alpha_0 T_2)/(1 + \alpha_0 T_1)$ or compute $\alpha_{T_1} = \alpha_0 / (1 + \alpha_0 T_1)$ first.
12. **Thinking a smaller resistor wastes less total energy when charging a capacitor.** Changing $R$ changes only the charging speed $\tau = RC$; the total energy dissipated as heat in $R$ is always $\frac{1}{2}C\mathcal{E}^2$.

## Appendix C. Source index

| Section / Element | Source Reference |
| :--- | :--- |
| Sec. 1 (Charge, Coulomb's law, $\mathbf{E}$, Ex. 1.1) | Theraja, Ch. 4, pp. 190-195 (Ex. 4.3, p. 192); Lesson 14, slides 8, 61 |
| Sec. 1 (Continuous ring Ex. 1.2, dipole) | Calculus-based physics bridge via [[Foundations of Integration]] |
| Sec. 2 (Flux, $\mathbf{D}$, Gauss's law, Ex. 2.1) | Theraja, Ch. 4, pp. 196-205 (Ex. 4.9, p. 205) |
| Sec. 3 (Potential, gradient, breakdown, Ex. 3.1-3.2) | Theraja, Ch. 1, p. 3; Ch. 4, pp. 202-207 (Ex. 4.10, 4.12); [[Work, Energy, Power, and Linear Momentum]] |
| Sec. 4 (Capacitance, dielectrics, energy, Ex. 4.1-4.3) | Theraja, Ch. 5, pp. 214-235 (Ex. 5.5, 5.9, 5.29) |
| Sec. 5 (Drift, resistivity, temp., power, Ex. 5.1-5.2) | Theraja, Ch. 1, pp. 2-16 (Ex. 1.2, 1.21); AERC Day 24, pp. 5-6 |
| Sec. 6 (Kirchhoff's rules, RC transients, Ex. 6.1-6.2) | Theraja, Ch. 2, pp. 53-62 (Ex. 2.11); Ch. 5, p. 237 (Ex. 5.32); Capote & Mandawe, Ch. 9, p. 240 |
| Figures 1-6 (`Images/phys-e8-01-*.webp` to `06-*.webp`) | Generated directly from verified source equations and worked-example parameters |

[^1]: In Theraja, Ch. 5, Example 5.5 (p. 219), the printed solution states $C = 292\text{ pF}$, $D = 146\ \mu\text{C/m}^2$, and layer fields of $3.0$, $7.5$, and $11.0\text{ MV/m}$. Those printed gradients sum to $21{,}500\text{ V}$ across the three $1\text{ mm}$ layers rather than the stated $5{,}000\text{ V}$. Evaluating $\sum(d_i/\varepsilon_{ri}) = 1.3030\text{ mm}$ gives the corrected capacitance $C = 67.95\text{ pF}$ and layer fields $0.698$, $1.74$, and $2.56\text{ MV/m}$, whose voltage drops sum to $5{,}000\text{ V}$.
[^2]: In Theraja, Ch. 5, Example 5.9 (p. 224), the printed solution contains two typographical slips: $Q = 138.8 \times 10^{-12} \times 600$ is printed as $8.33 \times 10^{-9}\text{ C}$ (missing a factor of 10, though $8.33 \times 10^{-8}$ is then used for $D$), and the resulting electric fields are printed as $332.6\text{ V/m}$ and $99.82\text{ V/m}$ instead of $\text{kV/m}$ (missing a factor of $10^3$). Using $\ln(10/3) = 1.2040$ gives $C/L = 138.6\text{ pF/m}$, $E_a = 332.2\text{ kV/m}$, and $E_b = 99.7\text{ kV/m}$.
