---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Columns & combined loading"
subtopic:
  - Columns & combined loading
  - Beam deflection & slope
  - Stress states
semester: "3rd Year - 1st Semester"
needs:
  - "[[Stress and Strain Transformation]]"
  - "[[Deflection of Beams]]"
concepts:
  - elastic strain energy under axial, torsional, flexural, and transverse shear loads
  - 3D strain energy density and volumetric vs distortional decomposition
  - Castigliano's second theorem for trusses, beams, shafts, and bent frames
  - dummy load and dummy couple methods
  - Castigliano's theorem of least work for statically indeterminate structures
  - axial, torsional, and flexural impact loading and impact amplification factor
  - shock-absorption design and reduced-shank bolt principle
  - ductile static failure theories (Tresca, von Mises, octahedral shear, Haigh, St. Venant)
  - brittle static failure theories (Rankine, Brittle Coulomb-Mohr, Modified Mohr)
  - failure envelopes and proportional load-line factor of safety
sources:
  - "Hibbeler, Mechanics of Materials, Ch. 10 Strain Transformation (Failure Theories) and Ch. 14 Energy Methods"
  - "Budynas and Nisbett, Shigley's Mechanical Engineering Design, Ch. 4 Deflection and Stiffness (Castigliano) and Ch. 5 Failures Resulting from Static Loading"
  - "Khurmi and Gupta, A Textbook of Machine Design, Ch. 4 Art. 4.23 Impact Stress (pp. 113-116) and Ch. 5 Arts. 5.9 to 5.14 Theories of Failure (pp. 151-159)"
  - "Pytel and Singer, Strength of Materials, Chapters on Strain Energy, Impact Loading, and Combined Stresses"
status: unread
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reading-pack
  - strain-energy
  - castigliano
  - impact-loading
  - failure-theories
---

# Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories

> [!abstract] Overview
> Every deformed elastic body stores mechanical work as internal strain energy. That single scalar quantity connects four topics that often look separate in undergraduate courses: calculating deflections of trusses and 3D bent frames by Castigliano's second theorem, solving statically indeterminate reactions by the theorem of least work, predicting peak dynamic stresses during axial, torsional, or flexural impact, and deriving the distortion-energy (von Mises) yield criterion directly from the 3D strain energy density. This pack unifies those energy methods with the complete set of ductile and brittle static failure theories (including Brittle Coulomb-Mohr and Modified Mohr for unequal-strength cast irons) so you can move cleanly from internal loads to deflections, shock stresses, and factors of safety.

**Sources.** Built from Hibbeler (*Mechanics of Materials*, Ch. 10 and Ch. 14), Budynas and Nisbett (*Shigley's Mechanical Engineering Design*, Ch. 4 and Ch. 5), Khurmi and Gupta (*A Textbook of Machine Design*, Ch. 4 Art. 4.23 pp. 113-116 and Ch. 5 Arts. 5.9 to 5.14 pp. 151-159), and Pytel and Singer (*Strength of Materials*). Where Khurmi uses older notation ($C$ for shear modulus, $1/m$ for Poisson's ratio) or omits brittle Mohr variants, modern SI notation ($G$, $\nu$) is used and the textbook convention is flagged directly.

**How to read this pack.** Read Sections 1 and 2 together to see how strain energy density splits into volumetric and distortional parts and how differentiating total strain energy yields deflections without solving differential equations. Section 3 applies the same derivative to statically indeterminate supports. Section 4 uses energy conservation to solve impact problems across axial, torsional, and bending members. Sections 5 and 6 close the loop by linking the distortional energy term from Section 1 directly to ductile yielding and extending static failure analysis to brittle materials with unequal tensile and compressive strengths.

**Assumed background.** You should already be comfortable finding principal stresses and drawing Mohr's circle from [[Stress and Strain Transformation]], computing beam moments and standard elastic deflections from [[Deflection of Beams]], and using basic stress-strain curves and resilience definitions from [[Stress, Strain and Mechanical Properties]].

## 1. Elastic strain energy and the volumetric-distortional split

When a force deforms an elastic member slowly from zero to its final value, the external work done by the force is stored inside the material as recoverable **elastic strain energy** $U$. Because energy is a scalar, the total strain energy of a member carrying axial force, torque, bending moment, and transverse shear is found by integrating the local energy density over the volume of the body.

### 1.1 Strain energy density and resilience

For a uniaxial linear-elastic bar stretched to stress $\sigma$ and strain $\varepsilon = \sigma/E$, the work per unit volume is the triangular area under the $\sigma\text{--}\varepsilon$ line:

$$u = \int_0^{\varepsilon} \sigma \, d\varepsilon = \frac{1}{2}\sigma\varepsilon = \frac{\sigma^2}{2E}$$

Integrating up to the yield strength $S_y$ gives the **modulus of resilience** $u_r = S_y^2/(2E)$, which measures how much energy per unit volume the material can absorb and release without permanent set. Integrating all the way to fracture gives the **modulus of toughness** $u_t$, which governs energy absorption during destructive crashes. For pure shear stress $\tau$ and shear strain $\gamma = \tau/G$, the elastic strain energy density is $u = \frac{1}{2}\tau\gamma = \tau^2/(2G)$.

### 1.2 Strain energy of structural members

Integrating $u\,dV$ across a member's cross section and along its length $L$ produces four standard structural strain-energy integrals. Let $N(x)$ be the internal axial force, $T(x)$ the internal torque, $M(x)$ the internal bending moment, and $V(x)$ the internal transverse shear force:

$$U_{\text{axial}} = \int_0^L \frac{N^2 \, dx}{2AE}, \qquad U_{\text{torsion}} = \int_0^L \frac{T^2 \, dx}{2GJ}$$

$$U_{\text{bending}} = \int_0^L \frac{M^2 \, dx}{2EI}, \qquad U_{\text{shear}} = \int_0^L \frac{\kappa V^2 \, dx}{2GA}$$

Here $\kappa$ is the **shear form factor** (also written $f_s$ in some textbooks) that accounts for the non-uniform shear stress distribution across the section:

| Cross-section shape | Shear form factor $\kappa$ | Notes |
| :--- | :---: | :--- |
| Solid rectangle | $6/5 = 1.20$ | Exact for parabolic shear profile |
| Solid circle | $10/9 \approx 1.11$ | Exact for circular cross section |
| Thin-walled circular tube | $2.00$ | Shear carried mainly near neutral axis |
| Wide-flange I-beam | $A / A_{\text{web}}$ | Approximates shear as uniform in the web |

Two cautions matter before you add these terms. First, the four integrals are independent only when the coordinate axes are **principal centroidal axes** of the cross section and the material is linear elastic. Second, **strain energy does not obey linear superposition with respect to loads**: because $U$ depends on the square of the internal force, the strain energy of two loads $P_1 + P_2$ applied together includes a cross term $P_1 P_2$ and is generally not equal to $U(P_1) + U(P_2)$.

### 1.3 General 3D strain energy density and the hydrostatic-deviatoric split

At any point inside a 3D isotropic linear-elastic body, rotate the element to its principal axes so the shear stresses vanish and only the principal stresses $\sigma_1, \sigma_2, \sigma_3$ act. Applying generalized Hooke's law from [[Stress and Strain Transformation]] gives:

$$u = \frac{1}{2}\left(\sigma_1\varepsilon_1 + \sigma_2\varepsilon_2 + \sigma_3\varepsilon_3\right) = \frac{1}{2E}\left[\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu\left(\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1\right)\right]$$

> [!info] Volumetric vs. Distortional Strain Energy Split
> Define the **mean (hydrostatic) stress** as $\sigma_m = \frac{1}{3}(\sigma_1 + \sigma_2 + \sigma_3)$. Every 3D stress state splits cleanly into a hydrostatic part $(\sigma_m, \sigma_m, \sigma_m)$ that changes volume without changing shape, and a **deviatoric part** $(s_1, s_2, s_3)$ where $s_i = \sigma_i - \sigma_m$ that changes shape at constant volume. The total strain energy density splits with zero cross term into:
> $$u = u_v + u_d$$
> $$u_v = \frac{3(1 - 2\nu)}{2E}\sigma_m^2 = \frac{1 - 2\nu}{6E}(\sigma_1 + \sigma_2 + \sigma_3)^2$$
> $$u_d = \frac{1 + \nu}{6E}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right] = \frac{1 + \nu}{3E}\sigma_{\text{vm}}^2$$

Notice the algebra in the last line: the **von Mises equivalent stress** $\sigma_{\text{vm}}$ appears automatically inside $u_d$. Because $u_v$ vanishes when $\nu = 0.5$ (an incompressible material) and produces no shear stress on any plane, ductile metals subjected to extreme hydrostatic pressure do not yield. Yielding in ductile metals is governed by $u_d$, which is why Section 5 recovers the distortion-energy failure theory straight from this equation.

![[se-01-strain-energy-density-split.webp|480]]
*Figure 1. (a) Uniaxial stress-strain curve contrasting modulus of resilience and modulus of toughness. (b) Decomposition of a general 3D stress state into volumetric (hydrostatic) and distortional (deviatoric) strain energy density.*

> [!tip] Quick fact
> In SI units, $\text{MPa}$ and $\text{MJ/m}^3$ are numerically identical because $1\text{ MPa} = 10^6\text{ N/m}^2 = 10^6\text{ N}\cdot\text{m/m}^3 = 1\text{ MJ/m}^3 = 1000\text{ kJ/m}^3$. Keeping $\sigma$ and $E$ in $\text{MPa}$ gives $u$ directly in $\text{MJ/m}^3$.

> [!example] Worked Example 1: 3D Strain Energy Density Split (Volumetric vs. Distortional)
> A ductile steel shaft element ($E = 200\text{ GPa}$, $\nu = 0.30$, $S_y = 320\text{ MPa}$) experiences principal stresses $\sigma_1 = 180\text{ MPa}$, $\sigma_2 = 60\text{ MPa}$, and $\sigma_3 = -90\text{ MPa}$. Calculate (a) the total strain energy density $u$, (b) the volumetric part $u_v$ and distortional part $u_d$, and (c) the von Mises stress $\sigma_{\text{vm}}$ and yield factor of safety $N_{\text{vm}}$.
>
> **Step 1. Convert $E$ to $\text{MPa}$ and compute total strain energy density $u$.**
> $$E = 200\text{ GPa} = 200{,}000\text{ MPa}$$
> $$\sigma_1^2 + \sigma_2^2 + \sigma_3^2 = (180)^2 + (60)^2 + (-90)^2 = 32{,}400 + 3{,}600 + 8{,}100 = 44{,}100\text{ MPa}^2$$
> $$\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1 = (180)(60) + (60)(-90) + (-90)(180) = 10{,}800 - 5{,}400 - 16{,}200 = -10{,}800\text{ MPa}^2$$
> $$u = \frac{1}{2(200{,}000\text{ MPa})}\left[44{,}100 - 2(0.30)(-10{,}800)\right]\text{ MPa}^2 = \frac{50{,}580}{400{,}000} = 0.12645\text{ MJ/m}^3 = 126.45\text{ kJ/m}^3$$
>
> **Step 2. Compute the mean stress $\sigma_m$ and volumetric energy density $u_v$.**
> $$\sigma_m = \frac{180 + 60 + (-90)}{3} = 50.0\text{ MPa}$$
> $$u_v = \frac{3(1 - 2 \times 0.30)}{2(200{,}000\text{ MPa})}(50.0\text{ MPa})^2 = \frac{1.20}{400{,}000}(2{,}500) = 0.00750\text{ MJ/m}^3 = 7.50\text{ kJ/m}^3$$
>
> **Step 3. Compute the distortional energy density $u_d$ and verify $u_v + u_d = u$.**
> $$(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2 = (120)^2 + (150)^2 + (-270)^2 = 14{,}400 + 22{,}500 + 72{,}900 = 109{,}800\text{ MPa}^2$$
> $$u_d = \frac{1 + 0.30}{6(200{,}000\text{ MPa})}(109{,}800\text{ MPa}^2) = 0.11895\text{ MJ/m}^3 = 118.95\text{ kJ/m}^3$$
> Check: $u_v + u_d = 7.50 + 118.95 = 126.45\text{ kJ/m}^3 = u$. Distortional energy accounts for $94.1\%$ of the total stored energy.
>
> **Step 4. Find $\sigma_{\text{vm}}$ and the factor of safety $N_{\text{vm}}$.**
> $$\sigma_{\text{vm}} = \sqrt{\frac{1}{2}(109{,}800\text{ MPa}^2)} = \sqrt{54{,}900} = 234.31\text{ MPa}$$
> $$N_{\text{vm}} = \frac{S_y}{\sigma_{\text{vm}}} = \frac{320\text{ MPa}}{234.31\text{ MPa}} = 1.366$$
>
> > [!success] Answer
> > (a) $u = 126.45\text{ kJ/m}^3$; (b) $u_v = 7.50\text{ kJ/m}^3$ ($5.9\%$), $u_d = 118.95\text{ kJ/m}^3$ ($94.1\%$); (c) $\sigma_{\text{vm}} = 234.3\text{ MPa}$, $N_{\text{vm}} = 1.37$.

> [!example] Worked Example 2: Bending vs. Shear Strain Energy and Single-Load Deflection
> A rectangular steel cantilever beam ($b = 50\text{ mm}$, $h = 100\text{ mm}$, $L = 1.5\text{ m}$, $E = 200\text{ GPa}$, $G = 80\text{ GPa}$) carries a single downward load $P = 8\text{ kN}$ at its free end. Compute the bending strain energy $U_b$, the transverse shear strain energy $U_s$ (with $\kappa = 6/5$), and the total tip deflection $\delta$ using $W_{\text{ext}} = U$.
>
> **Step 1. Compute cross-sectional properties.**
> $$A = bh = (0.050\text{ m})(0.100\text{ m}) = 5.0 \times 10^{-3}\text{ m}^2$$
> $$I = \frac{bh^3}{12} = \frac{(0.050\text{ m})(0.100\text{ m})^3}{12} = 4.1667 \times 10^{-6}\text{ m}^4$$
>
> **Step 2. Integrate bending and shear strain energy along $0 \le x \le L$ from the free end.**
> With $M(x) = -Px$ and $V(x) = -P$:
> $$U_b = \int_0^L \frac{(-Px)^2}{2EI}\,dx = \frac{P^2 L^3}{6EI} = \frac{(8{,}000\text{ N})^2 (1.5\text{ m})^3}{6(200 \times 10^9\text{ Pa})(4.1667 \times 10^{-6}\text{ m}^4)} = 43.200\text{ J}$$
> $$U_s = \int_0^L \frac{\kappa (-P)^2}{2GA}\,dx = \frac{\kappa P^2 L}{2GA} = \frac{(6/5)(8{,}000\text{ N})^2 (1.5\text{ m})}{2(80 \times 10^9\text{ Pa})(5.0 \times 10^{-3}\text{ m}^2)} = 0.1440\text{ J}$$
> $$U_{\text{total}} = 43.200 + 0.1440 = 43.344\text{ J}$$
>
> **Step 3. Equate external work $\frac{1}{2}P\delta$ to $U_{\text{total}}$.**
> $$\delta = \frac{2 U_{\text{total}}}{P} = \frac{2(43.344\text{ J})}{8{,}000\text{ N}} = 0.010836\text{ m} = 10.84\text{ mm}$$
> Bending contributes $10.80\text{ mm}$ and transverse shear adds $0.036\text{ mm}$ ($0.33\%$ of the total). For this slender span ($L/h = 15$), ignoring shear introduces less than $0.4\%$ error.
>
> > [!success] Answer
> > $U_b = 43.20\text{ J}$, $U_s = 0.144\text{ J}$, and $\delta = 10.84\text{ mm}$ downward.

## 2. Work-energy method and Castigliano's second theorem

Equating external work $\frac{1}{2}P\delta$ to internal strain energy $U$ works only when a **single** external load acts on the structure, and it gives only the displacement component directly aligned with that load. As soon as two forces act on a beam, or you need the horizontal movement of a roller where no horizontal force acts, the simple work-energy balance cannot separate the unknown displacements. **Castigliano's second theorem** removes that restriction.

### 2.1 Statement and linearity conditions

Consider a linear-elastic structure supported against rigid-body motion by unyielding supports at constant temperature, carrying independent generalized loads $P_1, P_2, \dots, P_n$ (forces or couples). If the total strain energy $U$ is expressed as a function of the loads, the partial derivative of $U$ with respect to any load $P_i$ equals the displacement $\Delta_i$ (translation for a force, rotation in radians for a couple) at the point of application of $P_i$ in the direction of $P_i$:

> [!info] Castigliano's Second Theorem
> $$\Delta_i = \frac{\partial U}{\partial P_i}, \qquad \theta_j = \frac{\partial U}{\partial M_j}$$
> **Required assumptions:** linear-elastic material (Hooke's law), small deflections (geometry does not change during loading), constant temperature, and rigid (unyielding) supports. If the material is nonlinear, the theorem requires complementary strain energy $U^*$ rather than $U$.

### 2.2 Differentiating under the integral sign and the dummy-load technique

Never square $M(x)$ or $N(x)$ and integrate first if you can avoid it. Differentiating inside the sum or integral before evaluating the algebra cuts the work in half and prevents sign errors:

$$\Delta_i = \sum_{\text{truss}} \frac{N L}{AE}\frac{\partial N}{\partial P_i} + \int_0^L \frac{M}{EI}\frac{\partial M}{\partial P_i}\,dx + \int_0^L \frac{T}{GJ}\frac{\partial T}{\partial P_i}\,dx + \int_0^L \frac{\kappa V}{GA}\frac{\partial V}{\partial P_i}\,dx$$

When you want the deflection at a point (or in a direction) where **no real load exists**, place a fictitious **dummy load** $Q$ (for translation) or **dummy couple** $M_0$ (for slope in radians) at that point in the desired direction. Keep $Q$ symbolic while writing $N, M, T, V$ and computing their partial derivatives $\partial N/\partial Q, \partial M/\partial Q, \dots$. Immediately after differentiating, **set $Q = 0$** (or $M_0 = 0$) before integrating or summing. A positive numerical result confirms the displacement is in the assumed direction of $Q$; a negative result means the opposite direction.

Notice how this connects directly to the **unit-load (virtual work) method**: because every internal force is linear in $Q$, the partial derivative $\partial N/\partial Q$ is identical to the internal force $n$ caused by a unit virtual load ($Q = 1$) acting alone. Castigliano's second theorem with differentiation under the integral sign and the unit-load method produce the exact same integral.

![[se-02-castigliano-truss-frame.webp|480]]
*Figure 2. (a) Three-member pin-jointed truss (Worked Example 3) showing real load $P$ at B and horizontal dummy load $Q$ at roller C. (b) Three-dimensional bent cantilever crank (Worked Example 4) carrying combined bending and torsion in segment AB.*

> [!tip] Quick fact
> For a **close-coiled helical spring** of wire diameter $d$, mean coil diameter $D$, and $n_c$ active coils under axial force $P$, Castigliano's theorem with torsion $T = PD/2$ and direct shear $V = P$ gives $\delta = \frac{8 P D^3 n_c}{G d^4}\left(1 + \frac{1}{2C^2}\right)$, where $C = D/d$ is the spring index. The first term matches the standard deflection formula already verified in [[Deflection of Beams]].

> [!example] Worked Example 3: Truss Deflections by Castigliano's Second Theorem
> The 3-member steel pin-jointed truss in Figure 2(a) has a pin at A(0, 0), a roller at C(8 m, 0), and top joint B(4 m, 3 m). Those coordinates give $L_{AB} = L_{BC} = 5\text{ m}$ and $L_{AC} = 8\text{ m}$. Every member has $A = 1{,}200\text{ mm}^2$ and $E = 200\text{ GPa}$. A vertical load $P = 60\text{ kN}$ acts downward at B. Find (a) the vertical deflection $\delta_{By}$ of joint B, and (b) the horizontal deflection $\delta_{Cx}$ of roller C.
>
> **Step 1. Apply a horizontal dummy load $Q$ rightward at C and solve for member forces.**
> From global equilibrium: $R_{Cy} = R_{Ay} = P/2$, and $R_{Ax} = -Q$ (leftward).
> At joint C ($\sin\theta = 3/5$, $\cos\theta = 4/5$, tension positive):
> $$\sum F_y = 0: \quad \frac{P}{2} + N_{BC}\left(\frac{3}{5}\right) = 0 \implies N_{BC} = -\frac{5}{6}P$$
> $$\sum F_x = 0: \quad Q - N_{AC} - N_{BC}\left(\frac{4}{5}\right) = 0 \implies N_{AC} = \frac{2}{3}P + Q$$
> By symmetry at joint A, $N_{AB} = -\frac{5}{6}P$.
>
> **Step 2. Build the Castigliano table and set $Q = 0$ after differentiating.**
> With $P = 60\text{ kN}$ and $AE = (1{,}200 \times 10^{-6}\text{ m}^2)(200 \times 10^9\text{ Pa}) = 240\text{ MN} = 240{,}000\text{ kN}$:
>
> | Member | $L$ (m) | $N$ at $Q=0$ (kN) | $\partial N/\partial P$ | $\partial N/\partial Q$ | $N (\partial N/\partial P) L$ ($\text{kN}\cdot\text{m}$) | $N (\partial N/\partial Q) L$ ($\text{kN}\cdot\text{m}$) |
> | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
> | AB | $5.0$ | $-50.0$ | $-5/6$ | $0$ | $+208.33$ | $0$ |
> | BC | $5.0$ | $-50.0$ | $-5/6$ | $0$ | $+208.33$ | $0$ |
> | AC | $8.0$ | $+40.0$ | $+2/3$ | $+1$ | $+213.33$ | $+320.00$ |
> | **Sum** | | | | | **$+630.00$** | **$+320.00$** |
>
> **Step 3. Divide each sum by $AE$.**
> $$\delta_{By} = \frac{630.00\text{ kN}\cdot\text{m}}{240{,}000\text{ kN}} = 0.002625\text{ m} = 2.625\text{ mm}\text{ (downward)}$$
> $$\delta_{Cx} = \frac{320.00\text{ kN}\cdot\text{m}}{240{,}000\text{ kN}} = 0.001333\text{ m} = 1.333\text{ mm}\text{ (rightward)}$$
>
> > [!success] Answer
> > $\delta_{By} = 2.63\text{ mm}$ downward; $\delta_{Cx} = 1.33\text{ mm}$ rightward.

> [!example] Worked Example 4: Deflection of a 3D Bent Cantilever Crank (Bending + Torsion)
> A solid circular steel rod ($d = 30\text{ mm}$, $E = 200\text{ GPa}$, $G = 80\text{ GPa}$) is bent at $90^\circ$ in the horizontal plane, as shown in Figure 2(b). Segment AB ($L_1 = 0.6\text{ m}$) is fixed to a wall at A, and segment BC ($L_2 = 0.4\text{ m}$) extends perpendicular to AB. A vertical downward force $P = 1.2\text{ kN}$ acts at C. Find the vertical deflection at C due to bending and torsion (neglecting transverse shear).
>
> **Step 1. Compute section stiffnesses $EI$ and $GJ$.**
> $$I = \frac{\pi d^4}{64} = \frac{\pi (0.030\text{ m})^4}{64} = 3.9761 \times 10^{-8}\text{ m}^4$$
> $$J = 2I = 7.9522 \times 10^{-8}\text{ m}^4$$
> $$EI = (200 \times 10^9)(3.9761 \times 10^{-8}) = 7{,}952.2\text{ N}\cdot\text{m}^2$$
> $$GJ = (80 \times 10^9)(7.9522 \times 10^{-8}) = 6{,}361.7\text{ N}\cdot\text{m}^2$$
>
> **Step 2. Write internal moments and torques for each segment.**
> For segment BC ($0 \le s \le L_2$, measured from C toward B):
> $$M_{BC}(s) = Ps, \qquad \frac{\partial M_{BC}}{\partial P} = s, \qquad T_{BC} = 0$$
> For segment AB ($0 \le x \le L_1$, measured from B toward A):
> $$M_{AB}(x) = Px, \qquad \frac{\partial M_{AB}}{\partial P} = x$$
> $$T_{AB}(x) = P L_2, \qquad \frac{\partial T_{AB}}{\partial P} = L_2$$
>
> **Step 3. Apply Castigliano's second theorem across both segments.**
> $$\delta_C = \int_0^{L_2} \frac{P s^2}{EI}\,ds + \int_0^{L_1} \frac{P x^2}{EI}\,dx + \int_0^{L_1} \frac{P L_2^2}{GJ}\,dx = \frac{P L_2^3}{3EI} + \frac{P L_1^3}{3EI} + \frac{P L_2^2 L_1}{GJ}$$
> $$\delta_{BC,\text{bend}} = \frac{(1{,}200)(0.4)^3}{3(7{,}952.2)} = 0.003219\text{ m} = 3.22\text{ mm}$$
> $$\delta_{AB,\text{bend}} = \frac{(1{,}200)(0.6)^3}{3(7{,}952.2)} = 0.010865\text{ m} = 10.87\text{ mm}$$
> $$\delta_{AB,\text{tors}} = \frac{(1{,}200)(0.4)^2(0.6)}{6{,}361.7} = 0.018108\text{ m} = 18.11\text{ mm}$$
> $$\delta_C = 3.22 + 10.87 + 18.11 = 32.19\text{ mm}$$
> Torsion in segment AB causes $56\%$ of the total tip drop. Ignoring the twist of AB would cut the predicted deflection by more than half.
>
> > [!success] Answer
> > $\delta_C = 32.2\text{ mm}$ downward ($3.22\text{ mm}$ bending in BC, $10.87\text{ mm}$ bending in AB, $18.11\text{ mm}$ torsion in AB).

## 3. Statically indeterminate structures by the theorem of least work

In [[Deflection of Beams]], you solved statically indeterminate beams using double integration, superposition, or the three-moment equation. Castigliano's second theorem gives an alternative route that works equally well for beams, trusses, and 3D frames without memorizing separate deflection tables.

### 3.1 The theorem of least work

Suppose a structure is statically indeterminate to degree $k$. Choose $k$ support reactions or internal member forces $R_1, R_2, \dots, R_k$ as the **redundants** so that removing them leaves a stable, statically determinate primary structure. Express every internal force and moment in terms of the applied loads and the unknown redundants. If each redundant acts at an **unyielding** support (zero displacement in the direction of $R_j$), Castigliano's second theorem requires:

> [!info] Castigliano's Theorem of Least Work (Menabrea's Theorem)
> $$\frac{\partial U}{\partial R_j} = 0 \qquad (j = 1, 2, \dots, k)$$
> Physically, among all statically admissible values of the redundant reactions, the true elastic values are the ones that **minimize the total internal strain energy** $U$ of the structure. If a support settles by a known amount $\delta_s$ in the direction of $R_j$, replace $0$ with $\delta_s$ (keeping the sign convention consistent: $+\delta_s$ if the support moves in the direction of $R_j$, $-\delta_s$ if it moves opposite to $R_j$).

When a structure has an **elastic** support (such as a spring of stiffness $k_s$ under a beam tip), include the spring's strain energy $U_{\text{spring}} = R_B^2/(2k_s)$ in $U_{\text{total}}$ before setting $\partial U_{\text{total}}/\partial R_B = 0$. That automatically enforces compatibility $\delta_{\text{beam}, B} = -R_B/k_s$.

![[se-03-least-work-indeterminate.webp|480]]
*Figure 3. (a) Propped cantilever beam (Worked Example 5) solved by treating roller reaction $R_B$ as the redundant. (b) Resulting bending moment diagram showing hogging moment at fixed support A and sagging moment under the midpoint load.*

> [!tip] Quick fact
> Always pick the redundant reaction that makes your moment equation $M(x)$ shortest. On a propped cantilever, choosing the **roller reaction $R_B$** and measuring $x$ from the roller eliminates both fixed-end unknowns ($R_A$ and $M_A$) from the integral completely.

> [!example] Worked Example 5: Propped Cantilever by the Theorem of Least Work
> A uniform beam AB of length $L = 4.0\text{ m}$ is fixed at A and supported by a rigid roller at B, as shown in Figure 3(a). A downward concentrated load $P = 32\text{ kN}$ acts at the midpoint C ($2.0\text{ m}$ from B). Use Castigliano's theorem of least work to find the roller reaction $R_B$, the fixed-end vertical reaction $R_A$, and the fixed-end moment $M_A$.
>
> **Step 1. Select $R_B$ as the redundant and measure $x$ leftward from roller B.**
> For $0 \le x \le L/2$ (segment BC):
> $$M_1(x) = R_B x, \qquad \frac{\partial M_1}{\partial R_B} = x$$
> For $L/2 \le x \le L$ (segment CA):
> $$M_2(x) = R_B x - P\left(x - \frac{L}{2}\right), \qquad \frac{\partial M_2}{\partial R_B} = x$$
>
> **Step 2. Set $\partial U/\partial R_B = 0$ (assuming constant $EI$ and neglecting shear).**
> $$\frac{\partial U}{\partial R_B} = \frac{1}{EI}\left[\int_0^{L/2} (R_B x)(x)\,dx + \int_{L/2}^L \left(R_B x - Px + \frac{PL}{2}\right) x\,dx\right] = 0$$
> Combine the $R_B x^2$ terms over the full span $[0, L]$:
> $$\int_0^L R_B x^2\,dx - P \int_{L/2}^L \left(x^2 - \frac{L}{2}x\right)\,dx = 0$$
> $$R_B \frac{L^3}{3} - P \left[\frac{x^3}{3} - \frac{L x^2}{4}\right]_{L/2}^L = 0$$
> Evaluate the bracket at the limits:
> $$\left(\frac{L^3}{3} - \frac{L^3}{4}\right) - \left(\frac{L^3}{24} - \frac{L^3}{16}\right) = \frac{L^3}{12} - \left(-\frac{L^3}{48}\right) = \frac{5 L^3}{48}$$
> $$R_B \frac{L^3}{3} = \frac{5}{48} P L^3 \implies R_B = \frac{5}{16}P = \frac{5}{16}(32\text{ kN}) = 10.0\text{ kN}\text{ (upward)}$$
>
> **Step 3. Solve for the remaining reactions at fixed support A by static equilibrium.**
> $$R_A = P - R_B = 32\text{ kN} - 10.0\text{ kN} = 22.0\text{ kN}\text{ (upward)}$$
> $$M_A = P\left(\frac{L}{2}\right) - R_B L = (32\text{ kN})(2.0\text{ m}) - (10.0\text{ kN})(4.0\text{ m}) = 24.0\text{ kN}\cdot\text{m}\text{ (hogging/CCW)}$$
>
> > [!success] Answer
> > $R_B = 10.0\text{ kN}$ upward, $R_A = 22.0\text{ kN}$ upward, and $M_A = 24.0\text{ kN}\cdot\text{m}$ counterclockwise (hogging).

## 4. Impact loading across axial, torsional, and flexural members

In static loading, a force rises slowly from $0$ to $W$, so the work done is $\frac{1}{2}W\Delta_{\text{st}}$. In **impact loading**, a moving mass strikes a structural member and transfers its potential or kinetic energy in milliseconds. Because the full weight $W$ drops through height $h$ plus the dynamic deflection $\Delta_{\max}$, the peak deflection and peak stress can reach tens or hundreds of times their static values.

### 4.1 Energy balance and the unified impact factor

Under the standard elastic-impact idealization (all energy converts to elastic strain energy, the member stays within its proportional limit, stress waves propagate instantly so the deformed shape matches the static shape, and the member's own mass is negligible compared with the striker), energy conservation for a falling weight $W = mg$ dropped from height $h$ onto any linear-elastic structure of stiffness $k$ (where $\Delta_{\text{st}} = W/k$) gives:

$$W(h + \Delta_{\max}) = \frac{1}{2}k \Delta_{\max}^2 = \frac{W}{2\Delta_{\text{st}}}\Delta_{\max}^2$$

Solving this quadratic for $\Delta_{\max}$ yields the universal **impact amplification factor** $n$:

> [!info] Unified Impact Equations (Axial, Bending, or Spring Systems)
> **Vertical drop from height $h$:**
> $$n = \frac{\Delta_{\max}}{\Delta_{\text{st}}} = \frac{\sigma_{\max}}{\sigma_{\text{st}}} = \frac{F_{\text{dyn}}}{W} = 1 + \sqrt{1 + \frac{2h}{\Delta_{\text{st}}}}$$
> **Horizontal impact at velocity $v$** (no gravity work during deflection, $\frac{1}{2}mv^2 = \frac{1}{2}k\Delta_{\max}^2$):
> $$n = \sqrt{\frac{v^2}{g \Delta_{\text{st}}}}, \qquad \Delta_{\max} = v\sqrt{\frac{m}{k}}$$
> **Suddenly applied load ($h = 0$, released from rest in contact):**
> $$n = 1 + \sqrt{1 + 0} = 2 \implies \Delta_{\max} = 2\Delta_{\text{st}}, \quad \sigma_{\max} = 2\sigma_{\text{st}}$$

Two important limits follow immediately. First, when $h \gg \Delta_{\text{st}}$ (common in stiff metal bars), the approximation $n \approx \sqrt{2h/\Delta_{\text{st}}}$ is within a few percent, but board exams routinely test the exact $1 + \sqrt{1 + 2h/\Delta_{\text{st}}}$ form whenever $h/\Delta_{\text{st}}$ is moderate. Second, this simplified model **overestimates** the actual stress because it ignores local contact indentation, support friction, and the kinetic energy lost when accelerating the member's own mass. When the struck member has non-negligible mass $m_b$, **Rayleigh's effective-mass correction** multiplies the striker's kinetic energy by the reduction factor $\eta = \frac{1}{1 + \alpha m_b/m}$, where $\alpha = 1/3$ for an axially struck rod, $\alpha = 33/140$ for a cantilever struck at its tip, and $\alpha = 17/35$ for a simply supported beam struck at midspan.

### 4.2 Shock-absorption design and the reduced-shank principle

For a uniform bar of volume $V = AL$ under a given kinetic energy input $U_0$, setting $U_0 = \frac{\sigma_{\max}^2}{2E}V$ gives:

$$\sigma_{\max} = \sqrt{\frac{2 E U_0}{V}}$$

That equation reverses standard static design intuition. Under a static force, thickening a bar lowers stress. Under an **impact energy** load, **thickening part of a bar while leaving a short reduced neck raises the peak stress**. The thicker segment carries lower stress and absorbs very little strain energy; the small neck volume must absorb almost the entire shock. This is why impact-resistant bolts (such as connecting-rod bolts) have their shanks turned down to the **thread root diameter** along their entire length: equalizing the stress along the shank maximizes the volume working at $\sigma_{\max}$ and maximizes energy capacity. For the same reason, lowering $E$, increasing length $L$, or adding a compliant cushion spring in series all cut impact stress sharply.

![[se-04-impact-stepped-vs-uniform.webp|480]]
*Figure 4. (a) Impact factor $n$ vs. drop ratio $h/\Delta_{\text{st}}$ showing the suddenly applied limit $n = 2$ and large-drop asymptote. (b) Uniform vs. stepped rod (Worked Example 6) illustrating why adding material away from the minimum section raises impact stress.*

### 4.3 Torsional impact on rotating shafts

When a rotating flywheel or rotor of mass moment of inertia $I_m$ spinning at angular speed $\omega = 2\pi N/60$ is suddenly stopped at the opposite end of a shaft of length $L$ and torsional stiffness $GJ/L$, the rotational kinetic energy converts into torsional strain energy:

$$\frac{1}{2}I_m \omega^2 = \frac{T_{\max}^2 L}{2GJ} = \frac{\tau_{\max}^2}{4G} V_{\text{solid}}$$

Solving for peak torque, shear stress, and twist angle gives:

$$T_{\max} = \sqrt{\frac{2GJ \cdot \text{KE}}{L}}, \qquad \tau_{\max} = \frac{T_{\max} r}{J}, \qquad \phi_{\max} = \frac{T_{\max} L}{GJ}$$

Notice the factor of $4G$ in the solid-shaft energy density term (instead of $2G$): because shear stress varies linearly from $0$ at the shaft center to $\tau_{\max}$ at the outer radius, the average shear strain energy density across a solid circular shaft is only half of $\tau_{\max}^2/(2G)$. A thin-walled hollow shaft uses its material far more uniformly under torsional impact.

![[se-05-torsional-flexural-impact.webp|480]]
*Figure 5. (a) Rotating flywheel suddenly locked at the far end of a steel shaft (Worked Example 7). (b) Cantilever beam protected by a series cushion spring under vertical drop impact (Worked Example 8).*

> [!tip] Quick fact
> When an elastic member is placed **in series** with a cushion spring, both carry the exact same dynamic force $F_{\text{dyn}}$, so their static deflections add directly: $\Delta_{\text{st,total}} = \Delta_{\text{st,member}} + \Delta_{\text{st,spring}}$. Increasing $\Delta_{\text{st,total}}$ lowers $n$, which lowers $F_{\text{dyn}} = nW$ and drops the bending stress in the beam.

> [!example] Worked Example 6: Axial Impact on a Uniform Rod vs. a Stepped Rod
> Two steel rods ($E = 200\text{ GPa}$) of total length $L = 1.2\text{ m}$ are each struck axially at their lower end by a collar of mass $m = 20\text{ kg}$ falling through $h = 150\text{ mm}$ ($g = 9.81\text{ m/s}^2$). Rod A has a uniform diameter $d = 20\text{ mm}$ over its full $1.2\text{ m}$ length. Rod B has a thicker upper diameter $D = 30\text{ mm}$ for $L_1 = 0.9\text{ m}$ and a reduced lower neck $d = 20\text{ mm}$ for $L_2 = 0.3\text{ m}$ (Figure 4b). Compare the maximum impact stress in each rod and their energy absorption capacities at $\sigma_{\text{allow}} = 200\text{ MPa}$.
>
> **Step 1. Compute weight $W$ and cross-sectional areas.**
> $$W = mg = (20\text{ kg})(9.81\text{ m/s}^2) = 196.2\text{ N}$$
> $$A_{\text{small}} = \frac{\pi}{4}(0.020\text{ m})^2 = 3.1416 \times 10^{-4}\text{ m}^2 = 314.16\text{ mm}^2$$
> $$A_{\text{large}} = \frac{\pi}{4}(0.030\text{ m})^2 = 7.0686 \times 10^{-4}\text{ m}^2 = 706.86\text{ mm}^2$$
> $$\sigma_{\text{st,neck}} = \frac{W}{A_{\text{small}}} = \frac{196.2\text{ N}}{314.16\text{ mm}^2} = 0.6245\text{ MPa}$$
>
> **Step 2. Evaluate Rod A (uniform $d = 20\text{ mm}$).**
> $$\Delta_{\text{st}, A} = \frac{W L}{A_{\text{small}} E} = \frac{(196.2\text{ N})(1.2\text{ m})}{(3.1416 \times 10^{-4}\text{ m}^2)(200 \times 10^9\text{ Pa})} = 3.747 \times 10^{-6}\text{ m}$$
> $$n_A = 1 + \sqrt{1 + \frac{2(0.150\text{ m})}{3.747 \times 10^{-6}\text{ m}}} = 1 + 282.96 = 284.0$$
> $$\sigma_{\max, A} = n_A \sigma_{\text{st,neck}} = (284.0)(0.6245\text{ MPa}) = 177.3\text{ MPa}$$
>
> **Step 3. Evaluate Rod B (stepped: $0.9\text{ m}$ at $30\text{ mm}$, $0.3\text{ m}$ at $20\text{ mm}$).**
> $$\Delta_{\text{st}, B} = \frac{W}{E}\left(\frac{L_1}{A_{\text{large}}} + \frac{L_2}{A_{\text{small}}}\right) = \frac{196.2}{200 \times 10^9}\left(\frac{0.9}{7.0686 \times 10^{-4}} + \frac{0.3}{3.1416 \times 10^{-4}}\right) = 2.186 \times 10^{-6}\text{ m}$$
> $$n_B = 1 + \sqrt{1 + \frac{2(0.150\text{ m})}{2.186 \times 10^{-6}\text{ m}}} = 1 + 370.48 = 371.5$$
> $$\sigma_{\max, B} = n_B \sigma_{\text{st,neck}} = (371.5)(0.6245\text{ MPa}) = 232.0\text{ MPa}$$
>
> **Step 4. Compare energy capacities at $\sigma_{\text{allow}} = 200\text{ MPa}$.**
> $$U_{\text{cap}, A} = \frac{(200\text{ MPa})^2}{2(200{,}000\text{ MPa})}(3.1416 \times 10^{-4}\text{ m}^2)(1.2\text{ m}) \times 10^6 = 37.70\text{ J}$$
> When the neck of Rod B reaches $200\text{ MPa}$, the $30\text{ mm}$ section reaches only $200(20/30)^2 = 88.89\text{ MPa}$:
> $$U_{\text{cap}, B} = \frac{(200)^2}{2(200{,}000)}(3.1416 \times 10^{-4})(0.3)(10^6) + \frac{(88.89)^2}{2(200{,}000)}(7.0686 \times 10^{-4})(0.9)(10^6) = 9.42 + 12.57 = 21.99\text{ J}$$
> Adding material to $75\%$ of the rod raised the peak impact stress by $30.8\%$ and cut energy capacity to $58.3\%$ of the uniform rod.
>
> > [!success] Answer
> > Rod A: $\sigma_{\max} = 177.3\text{ MPa}$, $U_{\text{cap}} = 37.7\text{ J}$. Rod B: $\sigma_{\max} = 232.0\text{ MPa}$ ($+30.8\%$ higher), $U_{\text{cap}} = 22.0\text{ J}$.

> [!example] Worked Example 7: Torsional Impact on a Suddenly Stopped Shaft
> A solid steel shaft ($d = 40\text{ mm}$, $L = 1.5\text{ m}$, $G = 80\text{ GPa}$) carries a flywheel of mass moment of inertia $I_m = 0.45\text{ kg}\cdot\text{m}^2$ rotating at $N = 300\text{ rpm}$ (Figure 5a). If the opposite end of the shaft is locked instantaneously by a brake, find the maximum torque $T_{\max}$, maximum shear stress $\tau_{\max}$, and maximum angle of twist $\phi_{\max}$.
>
> **Step 1. Compute angular speed $\omega$ and rotational kinetic energy $\text{KE}$.**
> $$\omega = \frac{2\pi N}{60} = \frac{2\pi (300)}{60} = 31.416\text{ rad/s}$$
> $$\text{KE} = \frac{1}{2}I_m \omega^2 = \frac{1}{2}(0.45\text{ kg}\cdot\text{m}^2)(31.416\text{ rad/s})^2 = 222.07\text{ J}$$
>
> **Step 2. Compute polar moment of inertia $J$ and equate $\text{KE} = T_{\max}^2 L / (2GJ)$.**
> $$J = \frac{\pi d^4}{32} = \frac{\pi (0.040\text{ m})^4}{32} = 2.5133 \times 10^{-7}\text{ m}^4$$
> $$T_{\max} = \sqrt{\frac{2GJ \cdot \text{KE}}{L}} = \sqrt{\frac{2(80 \times 10^9\text{ Pa})(2.5133 \times 10^{-7}\text{ m}^4)(222.07\text{ J})}{1.5\text{ m}}} = 2{,}439.9\text{ N}\cdot\text{m}$$
>
> **Step 3. Compute maximum shear stress and angle of twist.**
> $$\tau_{\max} = \frac{T_{\max} (d/2)}{J} = \frac{(2{,}439.9\text{ N}\cdot\text{m})(0.020\text{ m})}{2.5133 \times 10^{-7}\text{ m}^4} = 194.16 \times 10^6\text{ Pa} = 194.2\text{ MPa}$$
> $$\phi_{\max} = \frac{T_{\max} L}{GJ} = \frac{(2{,}439.9)(1.5)}{(80 \times 10^9)(2.5133 \times 10^{-7})} = 0.1820\text{ rad} = 10.43^\circ$$
>
> > [!success] Answer
> > $T_{\max} = 2{,}440\text{ N}\cdot\text{m}$, $\tau_{\max} = 194.2\text{ MPa}$, and $\phi_{\max} = 10.43^\circ$.

> [!example] Worked Example 8: Flexural Impact on a Cantilever with a Series Cushion Spring
> A steel cantilever beam ($L = 1.2\text{ m}$, $I = 4.0 \times 10^6\text{ mm}^4$, outer fiber distance $c = 60\text{ mm}$, $E = 200\text{ GPa}$) is struck at its free end by a mass $m = 15\text{ kg}$ dropped from $h = 100\text{ mm}$ ($g = 9.81\text{ m/s}^2$). Compare the maximum bending stress at the fixed wall (a) with the mass striking the beam directly, and (b) with a cushion spring of stiffness $k_s = 120\text{ kN/m}$ mounted on top of the beam tip in series (Figure 5b).
>
> **Step 1. Compute weight $W$ and static deflections of beam and spring.**
> $$W = (15\text{ kg})(9.81\text{ m/s}^2) = 147.15\text{ N}$$
> $$\Delta_{\text{st,beam}} = \frac{W L^3}{3EI} = \frac{(147.15\text{ N})(1.2\text{ m})^3}{3(200 \times 10^9\text{ Pa})(4.0 \times 10^{-6}\text{ m}^4)} = 1.0595 \times 10^{-4}\text{ m} = 0.1059\text{ mm}$$
> $$\Delta_{\text{st,spring}} = \frac{W}{k_s} = \frac{147.15\text{ N}}{120{,}000\text{ N/m}} = 1.2263 \times 10^{-3}\text{ m} = 1.2263\text{ mm}$$
>
> **Step 2. Case (a) without spring.**
> $$n_a = 1 + \sqrt{1 + \frac{2(0.100\text{ m})}{1.0595 \times 10^{-4}\text{ m}}} = 1 + 43.46 = 44.46$$
> $$F_{\text{dyn},a} = n_a W = (44.46)(147.15\text{ N}) = 6{,}542\text{ N}$$
> $$\sigma_{\max,a} = \frac{M_{\max} c}{I} = \frac{(F_{\text{dyn},a} L) c}{I} = \frac{(6{,}542\text{ N})(1.2\text{ m})(0.060\text{ m})}{4.0 \times 10^{-6}\text{ m}^4} = 117.76\text{ MPa}$$
>
> **Step 3. Case (b) with cushion spring in series.**
> $$\Delta_{\text{st,total}} = 0.1059\text{ mm} + 1.2263\text{ mm} = 1.3322\text{ mm} = 1.3322 \times 10^{-3}\text{ m}$$
> $$n_b = 1 + \sqrt{1 + \frac{2(0.100\text{ m})}{1.3322 \times 10^{-3}\text{ m}}} = 1 + 12.29 = 13.29$$
> $$F_{\text{dyn},b} = n_b W = (13.29)(147.15\text{ N}) = 1{,}956\text{ N}$$
> $$\sigma_{\max,b} = \frac{(1{,}956\text{ N})(1.2\text{ m})(0.060\text{ m})}{4.0 \times 10^{-6}\text{ m}^4} = 35.21\text{ MPa}$$
> Adding the series cushion spring cuts the peak beam bending stress by $70.1\%$.
>
> > [!success] Answer
> > (a) Without spring: $\sigma_{\max} = 117.8\text{ MPa}$ ($n = 44.5$); (b) With spring: $\sigma_{\max} = 35.2\text{ MPa}$ ($n = 13.3$, a $70.1\%$ reduction).

## 5. Ductile static failure theories and 3D yield envelopes

In [[Stress and Strain Transformation]], you learned how to compute principal stresses $\sigma_1, \sigma_2, \sigma_3$ and applied the five classical failure criteria to shaft and bolt examples from Khurmi. Here we step back to see **why** those theories have the shapes they do in principal stress space, how the 3D strain energy split from Section 1 generates the von Mises criterion directly, and when each theory is conservative or physically flawed.

### 5.1 Distortion and hydrostatic pressure in ductile yielding

Ductile materials (typically defined as having elongation at fracture $\varepsilon_f \ge 5\%$, such as structural steel, alloy steels, and ductile aluminum alloys) fail under static loading by **yielding** along slip planes rather than sudden cleavage. Bridgman's classic high-pressure experiments showed that ductile metals withstand enormous hydrostatic compression ($\sigma_1 = \sigma_2 = \sigma_3 = -p$) without yielding at all. Because hydrostatic stress produces zero shear stress and zero distortional energy $u_d$, any physically valid ductile yield criterion must depend only on **stress differences** $(\sigma_1 - \sigma_2)$, $(\sigma_2 - \sigma_3)$, and $(\sigma_3 - \sigma_1)$.

### 5.2 The two modern ductile standards: Tresca and von Mises

Rank the three 3D principal stresses algebraically as $\sigma_1 \ge \sigma_2 \ge \sigma_3$ (remembering that in plane stress, one of the three principal stresses is always $\sigma_z = 0$, which becomes $\sigma_3$ in Quadrant I, $\sigma_2$ in Quadrants II and IV, and $\sigma_1$ in Quadrant III).

1. **Maximum Shear Stress Theory (Tresca / Guest, MSST).** Yielding begins when the absolute maximum shear stress $\tau_{\text{abs,max}} = (\sigma_1 - \sigma_3)/2$ reaches the shear stress at tensile yield $S_y/2$:
   $$\sigma_1 - \sigma_3 = \frac{S_y}{N}$$
   In plane stress with in-plane principal stresses $\sigma_A, \sigma_B$, this forms a **six-sided hexagon** inscribed inside the von Mises ellipse (Figure 6). Notice the common exam trap: when $\sigma_A$ and $\sigma_B$ have the **same sign** (Quadrant I or III), $\sigma_3 = 0$ (or $\sigma_1 = 0$), so Tresca depends only on $\max(|\sigma_A|, |\sigma_B|)$, not $|\sigma_A - \sigma_B|$.

2. **Distortion Energy Theory (von Mises / Hencky, DET).** Equating the 3D distortional energy density $u_d$ from Section 1.3 to the distortional energy density at uniaxial tensile yield $u_{d,y} = \frac{1 + \nu}{3E}S_y^2$ cancels the elastic constants completely and yields:
   $$\sigma_{\text{vm}} = \sqrt{\frac{1}{2}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]} = \frac{S_y}{N}$$
   In plane stress ($\sigma_C = 0$), this simplifies to:
   $$\sigma_{\text{vm}} = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}$$
   **Octahedral shear stress equivalence:** On the eight octahedral planes inclined equally to the three principal axes, the shear stress is $\tau_{\text{oct}} = \frac{\sqrt{2}}{3}\sigma_{\text{vm}}$. Setting $\tau_{\text{oct}} = \tau_{\text{oct},y} = \frac{\sqrt{2}}{3}S_y$ reproduces the von Mises equation identically.

### 5.3 Historical theories (Haigh and St. Venant) and why modern codes drop them

- **Total Strain Energy Theory (Haigh / Beltrami):** Equates total $u = u_v + u_d$ to $S_y^2/(2E)$, giving $\sqrt{\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu(\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1)} = S_y/N$. Because it retains $u_v$, it falsely predicts yielding under pure hydrostatic compression at $|\sigma| = S_y/\sqrt{3(1-2\nu)}$ ($\approx 0.91 S_y$ for $\nu = 0.30$). That prediction contradicts experiment.
- **Maximum Principal Strain Theory (St. Venant):** Predicts yielding when $|\varepsilon_1| = S_y/E$, or $|\sigma_1 - \nu(\sigma_2 + \sigma_3)| = S_y/N$. It overpredicts strength in Quadrant I biaxial tension ($S_y/(1-\nu) \approx 1.43 S_y$) and is no longer used for ductile metals, though Philippine ME board exams still test it via Khurmi Ch. 5.

> [!info] Ductile Pure-Shear Benchmark and Textbook Convention Note
> Under pure torsion ($\sigma_A = +\tau$, $\sigma_B = -\tau$, $\sigma_C = 0$), **Tresca** predicts yielding at $S_{sy} = 0.500 S_y$, while **von Mises** predicts $S_{sy} = S_y/\sqrt{3} \approx 0.577 S_y$. Thus Tresca is always **more conservative** than von Mises by up to $15.5\%$ (at pure shear) and agrees with von Mises at uniaxial tension and equal biaxial tension.
> **Convention flag:** As noted in [[Stress and Strain Transformation]], Khurmi Art. 5.14 prints an incorrect cross term in its distortion-energy formula; always use the standard $-\sigma_A\sigma_B$ (plane stress) and $+3\tau_{xy}^2$ form above.

![[se-06-ductile-failure-envelopes.webp|480]]
*Figure 6. Plane-stress ductile yield envelopes ($S_y = 300\text{ MPa}$, $\nu = 0.30$) comparing Tresca, von Mises, Haigh, and St. Venant, with proportional load lines plotted for Worked Example 9.*

> [!tip] Quick fact
> On a failure-envelope plot, the **factor of safety $N$** for proportional loading is simply the geometric ratio $N = OB / OA$, where $A(\sigma_A, \sigma_B)$ is the operating stress point and $B$ is where the ray from the origin through $A$ pierces the failure boundary.

> [!example] Worked Example 9: Comparing Ductile Yield Theories Across Quadrants I and IV
> A ductile steel component ($S_y = 300\text{ MPa}$, $\nu = 0.30$) is analyzed at two critical locations in plane stress ($\sigma_z = 0$):
> - **Case A (pressurized cylinder wall, Quadrant I):** $\sigma_A = 160\text{ MPa}$, $\sigma_B = 80\text{ MPa}$.
> - **Case B (combined bending and torsion, Quadrant IV):** $\sigma_A = 140\text{ MPa}$, $\sigma_B = -90\text{ MPa}$.
> Compute the yield factor of safety $N$ for both cases using Tresca, von Mises, and Haigh.
>
> **Step 1. Case A ($\sigma_1 = 160\text{ MPa}$, $\sigma_2 = 80\text{ MPa}$, $\sigma_3 = 0$).**
> - Tresca (use $\sigma_1 - \sigma_3$, not $\sigma_1 - \sigma_2$):
> $$N_{\text{Tresca}} = \frac{S_y}{\sigma_1 - \sigma_3} = \frac{300\text{ MPa}}{160 - 0\text{ MPa}} = 1.875$$
> - von Mises:
> $$\sigma_{\text{vm}} = \sqrt{(160)^2 - (160)(80) + (80)^2} = \sqrt{19{,}200} = 138.56\text{ MPa}$$
> $$N_{\text{vm}} = \frac{300\text{ MPa}}{138.56\text{ MPa}} = 2.165$$
> - Haigh (total strain energy, $\nu = 0.30$):
> $$\sigma_{\text{Haigh}} = \sqrt{(160)^2 - 2(0.30)(160)(80) + (80)^2} = \sqrt{24{,}320} = 155.95\text{ MPa}$$
> $$N_{\text{Haigh}} = \frac{300\text{ MPa}}{155.95\text{ MPa}} = 1.924$$
>
> **Step 2. Case B ($\sigma_1 = 140\text{ MPa}$, $\sigma_2 = 0$, $\sigma_3 = -90\text{ MPa}$).**
> - Tresca:
> $$N_{\text{Tresca}} = \frac{S_y}{\sigma_1 - \sigma_3} = \frac{300\text{ MPa}}{140 - (-90)\text{ MPa}} = \frac{300}{230} = 1.304$$
> - von Mises:
> $$\sigma_{\text{vm}} = \sqrt{(140)^2 - (140)(-90) + (-90)^2} = \sqrt{40{,}300} = 200.75\text{ MPa}$$
> $$N_{\text{vm}} = \frac{300\text{ MPa}}{200.75\text{ MPa}} = 1.494$$
> - Haigh:
> $$\sigma_{\text{Haigh}} = \sqrt{(140)^2 - 2(0.30)(140)(-90) + (-90)^2} = \sqrt{35{,}260} = 187.78\text{ MPa}$$
> $$N_{\text{Haigh}} = \frac{300\text{ MPa}}{187.78\text{ MPa}} = 1.598$$
> Notice that in Case B (Quadrant IV), Haigh is *less* conservative than von Mises ($1.60 > 1.49$), while Tresca remains the most conservative ($1.30$) in both quadrants.
>
> > [!success] Answer
> > Case A: $N_{\text{Tresca}} = 1.88$, $N_{\text{vm}} = 2.17$, $N_{\text{Haigh}} = 1.92$. Case B: $N_{\text{Tresca}} = 1.30$, $N_{\text{vm}} = 1.49$, $N_{\text{Haigh}} = 1.60$.

## 6. Brittle static failure theories and combined-loading selection

Brittle materials ($\varepsilon_f < 5\%$, such as gray cast iron, high-carbon hardened tool steels, concrete, and ceramics) fracture cleanly with almost no plastic yielding. Crucially, most brittle materials are **much stronger in compression than in tension** ($S_{uc} > S_{ut}$, often by a factor of $3$ to $4$ for gray cast iron) because microscopic flaws close under compression but open under tension. Any theory that uses a single symmetric yield strength fails to capture that asymmetry.

### 6.1 Three brittle static failure theories in plane stress

Order the in-plane principal stresses as $\sigma_A \ge \sigma_B$ (with $S_{ut} > 0$ and $S_{uc} > 0$ both entered as **positive magnitudes**):

1. **Maximum Normal Stress Theory (Rankine, MNS).** Fracture occurs when the largest tensile stress hits $S_{ut}$ or the largest compressive stress hits $-S_{uc}$:
   $$\sigma_A \le \frac{S_{ut}}{N} \quad (\text{when } \sigma_A > 0), \qquad |\sigma_B| \le \frac{S_{uc}}{N} \quad (\text{when } \sigma_B < 0)$$
   Its locus is a simple rectangle (Figure 7). In Quadrant IV ($\sigma_A > 0 > \sigma_B$), experimental fracture data for gray cast iron falls well **inside** the Rankine corner, making Rankine dangerously **unconservative** under combined tension and compression (including pure torsion).

2. **Brittle Coulomb-Mohr Theory (BCM).** Connects the uniaxial tension Mohr circle (diameter $S_{ut}$) and the uniaxial compression Mohr circle (diameter $S_{uc}$) with straight tangent lines. In plane stress:
   - Quadrant I ($\sigma_A \ge \sigma_B \ge 0$): $\dfrac{\sigma_A}{S_{ut}} = \dfrac{1}{N}$
   - Quadrant IV ($\sigma_A \ge 0 \ge \sigma_B$): $\dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{N}$ (note that $\sigma_B < 0$, so $-\sigma_B/S_{uc}$ is positive and **adds** to the tension term)
   - Quadrant III ($0 \ge \sigma_A \ge \sigma_B$): $\dfrac{|\sigma_B|}{S_{uc}} = \dfrac{1}{N}$

   BCM is conservative everywhere in Quadrant IV and is simple to evaluate on an exam. (The same straight-line envelope using unequal yield strengths $S_{yt}$ and $S_{yc}$ is called **Ductile Coulomb-Mohr** for even-ductility alloys with strength-differential effects.)

3. **Modified Mohr Theory (MM).** Experimental cast-iron fracture points in Quadrant IV stay near the vertical Rankine line $\sigma_A = S_{ut}$ down to $\sigma_B = -S_{ut}$ (pure shear slope $|\sigma_B/\sigma_A| = 1$) before sloping linearly to $(0, -S_{uc})$:
   - Quadrant I, or Quadrant IV with $|\sigma_B/\sigma_A| \le 1$: $\dfrac{\sigma_A}{S_{ut}} = \dfrac{1}{N}$
   - Quadrant IV with $|\sigma_B/\sigma_A| > 1$:
     $$\frac{S_{uc} - S_{ut}}{S_{uc} S_{ut}}\sigma_A - \frac{\sigma_B}{S_{uc}} = \frac{1}{N}$$
   - Quadrant III: $\dfrac{|\sigma_B|}{S_{uc}} = \dfrac{1}{N}$

   Modified Mohr sits between BCM (conservative) and Rankine (unconservative) in Quadrant IV and is Shigley's recommended static criterion for brittle materials.

![[se-07-brittle-failure-envelopes.webp|480]]
*Figure 7. Asymmetric brittle failure envelopes for ASTM Class 30 gray cast iron ($S_{ut} = 210\text{ MPa}$, $S_{uc} = 750\text{ MPa}$) comparing Rankine, Brittle Coulomb-Mohr, and Modified Mohr, with the Quadrant IV load line for Worked Example 10.*

### 6.2 Decision matrix for static failure selection

| Material class | Static condition | Recommended theory | Conservative fallback |
| :--- | :--- | :--- | :--- |
| Ductile, $S_{yt} = S_{yc}$ ($\varepsilon_f \ge 5\%$) | General 2D or 3D static stress | **von Mises (DET)** | **Tresca (MSST)** (up to $15.5\%$ more conservative) |
| Ductile, $S_{yt} \ne S_{yc}$ | Unequal tensile/compressive yield | **Ductile Coulomb-Mohr** | Reduce to $S_{yt}$ with Tresca |
| Brittle, $S_{uc} > S_{ut}$ ($\varepsilon_f < 5\%$) | General 2D static stress | **Modified Mohr (MM)** | **Brittle Coulomb-Mohr (BCM)** |
| Brittle, pure tension (Quadrant I) | $\sigma_A \ge \sigma_B \ge 0$ | **Rankine = BCM = MM** (all identical) | Same |

For machine parts with geometric stress concentrations (fillets, keyways, holes) or cyclic fluctuating loads, static failure theories alone are not enough: see [[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]] for notch-sensitivity rules and [[Variable Stresses and Fatigue]] for S-N and Goodman fatigue design. For localized contact stresses, plastic limit analysis, and time-dependent creep, see [[Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional)]].

> [!tip] Quick fact
> In Quadrant IV ($\sigma_A > 0 > \sigma_B$), always check the **sign** of $\sigma_B$ in the Coulomb-Mohr and Modified Mohr equations. Because $\sigma_B$ is negative, the term $-\sigma_B/S_{uc}$ is **positive** and increases $1/N$, which lowers $N$ compared with Rankine.

> [!example] Worked Example 10: Brittle Static Failure of Gray Cast Iron in Quadrant IV
> A bracket made of ASTM Class 30 gray cast iron ($S_{ut} = 210\text{ MPa}$, $S_{uc} = 750\text{ MPa}$) has a critical plane-stress point with $\sigma_x = 40\text{ MPa}$, $\sigma_y = -180\text{ MPa}$, and $\tau_{xy} = 75\text{ MPa}$. Find the principal stresses and compute the static factor of safety $N$ by (a) Rankine (MNS), (b) Brittle Coulomb-Mohr (BCM), and (c) Modified Mohr (MM).
>
> **Step 1. Compute in-plane principal stresses $\sigma_A$ and $\sigma_B$.**
> $$\sigma_{\text{avg}} = \frac{\sigma_x + \sigma_y}{2} = \frac{40 + (-180)}{2} = -70.0\text{ MPa}$$
> $$R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sqrt{(110)^2 + (75)^2} = \sqrt{17{,}725} = 133.14\text{ MPa}$$
> $$\sigma_A = -70.0 + 133.14 = +63.14\text{ MPa}, \qquad \sigma_B = -70.0 - 133.14 = -203.14\text{ MPa}$$
> Since $\sigma_A > 0 > \sigma_B$, the point lies in **Quadrant IV**, with ratio $|\sigma_B/\sigma_A| = 203.14 / 63.14 = 3.217 > 1$.
>
> **Step 2. Rankine (Maximum Normal Stress).**
> $$N_{\text{MNS}} = \min\!\left(\frac{S_{ut}}{\sigma_A},\; \frac{S_{uc}}{|\sigma_B|}\right) = \min\!\left(\frac{210}{63.14},\; \frac{750}{203.14}\right) = \min(3.326,\; 3.692) = 3.33$$
>
> **Step 3. Brittle Coulomb-Mohr (BCM).**
> $$\frac{1}{N_{\text{BCM}}} = \frac{\sigma_A}{S_{ut}} - \frac{\sigma_B}{S_{uc}} = \frac{63.14}{210} - \frac{-203.14}{750} = 0.3007 + 0.2709 = 0.5715$$
> $$N_{\text{BCM}} = \frac{1}{0.5715} = 1.75$$
>
> **Step 4. Modified Mohr (MM), since $|\sigma_B/\sigma_A| = 3.217 > 1$.**
> $$\frac{1}{N_{\text{MM}}} = \frac{S_{uc} - S_{ut}}{S_{uc} S_{ut}}\sigma_A - \frac{\sigma_B}{S_{uc}} = \frac{750 - 210}{(750)(210)}(63.14) - \frac{-203.14}{750}$$
> $$\frac{1}{N_{\text{MM}}} = (0.0034286)(63.14) + 0.27085 = 0.21648 + 0.27085 = 0.48733$$
> $$N_{\text{MM}} = \frac{1}{0.48733} = 2.05$$
> Rankine overpredicts safety by $62\%$ compared with Modified Mohr and by $90\%$ compared with BCM.
>
> > [!success] Answer
> > $\sigma_A = +63.1\text{ MPa}$, $\sigma_B = -203.1\text{ MPa}$; (a) $N_{\text{MNS}} = 3.33$, (b) $N_{\text{BCM}} = 1.75$, (c) $N_{\text{MM}} = 2.05$.

## Self-checks

> [!question]- 1. Why can you not add the strain energies of two loads $P_1$ and $P_2$ applied separately to get the total strain energy when both act together?
>
> > [!success]- Answer
> > Because strain energy is a **quadratic** function of load ($U \propto P^2$), not a linear one. Applying $P_1$ and $P_2$ simultaneously yields $U(P_1 + P_2) = U(P_1) + U(P_2) + U_{12}$, where the cross term $U_{12}$ equals the work done by $P_1$ riding through the deflection produced by $P_2$.

> [!question]- 2. Under pure hydrostatic compression $\sigma_1 = \sigma_2 = \sigma_3 = -p$, what are $u_v$, $u_d$, and $\sigma_{\text{vm}}$?
>
> > [!success]- Answer
> > The mean stress is $\sigma_m = -p$, so $u_v = \frac{3(1-2\nu)}{2E}p^2 > 0$ (unless $\nu = 0.5$). Every stress difference vanishes, so $u_d = 0$ and $\sigma_{\text{vm}} = 0$. Therefore distortion-energy theory predicts zero tendency to yield under hydrostatic pressure.

> [!question]- 3. When using Castigliano's second theorem with a dummy load $Q$, why must you set $Q = 0$ *after* taking $\partial M/\partial Q$ rather than before?
>
> > [!success]- Answer
> > Setting $Q = 0$ before differentiating wipes out the dependence of $M$ on $Q$ so that $\partial M/\partial Q$ falsely vanishes. You must keep $Q$ symbolic long enough to capture its unit-load influence $\partial M/\partial Q$, then set $Q = 0$ so only the real loads remain in $M$.

> [!question]- 4. A cantilever beam has a rigid prop at its free end. If you choose the prop reaction $R_B$ as the redundant, what equation gives $R_B$ when the prop settles downward by $\delta_s$?
>
> > [!success]- Answer
> > Taking $R_B$ upward, a downward settlement moves opposite to $R_B$, so Castigliano's second theorem gives $\partial U/\partial R_B = -\delta_s$. Setting $\partial U/\partial R_B = 0$ applies only when the redundant support is completely rigid.

> [!question]- 5. A load $W$ is held just touching the top of a vertical spring (zero drop height, $h = 0$) and released suddenly. Why is the peak deflection $2\Delta_{\text{st}}$ instead of $\Delta_{\text{st}}$?
>
> > [!success]- Answer
> > As the load falls through $\Delta_{\text{st}}$, gravity does work $W\Delta_{\text{st}}$ while the spring absorbs only $\frac{1}{2}W\Delta_{\text{st}}$; the leftover $\frac{1}{2}W\Delta_{\text{st}}$ is kinetic energy at equilibrium, which carries the mass past equilibrium until total spring energy $\frac{1}{2}k\Delta_{\max}^2$ equals total gravity work $W\Delta_{\max}$. Solving that balance yields $\Delta_{\max} = 2\Delta_{\text{st}}$.

> [!question]- 6. A ductile steel plate in plane stress has $\sigma_A = +150\text{ MPa}$ and $\sigma_B = +150\text{ MPa}$. Which is larger: the Tresca factor of safety or the von Mises factor of safety?
>
> > [!success]- Answer
> > They are **equal**. With $\sigma_1 = 150$, $\sigma_2 = 150$, and $\sigma_3 = 0$, Tresca uses $\sigma_1 - \sigma_3 = 150\text{ MPa}$ and von Mises gives $\sqrt{150^2 - 150^2 + 150^2} = 150\text{ MPa}$. Both yield $N = S_y / 150$.

> [!question]- 7. Why does Modified Mohr give the exact same factor of safety as Rankine in Quadrant IV when $\sigma_A = +100\text{ MPa}$ and $\sigma_B = -80\text{ MPa}$?
>
> > [!success]- Answer
> > Because $|\sigma_B/\sigma_A| = 80/100 = 0.80 \le 1$. In Modified Mohr, the Quadrant IV boundary stays vertical at $\sigma_A = S_{ut}$ all the way down to $|\sigma_B/\sigma_A| = 1$, matching Rankine in that zone and diverging only when $|\sigma_B/\sigma_A| > 1$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Family A: Castigliano Deflections and Indeterminate Supports

- **Spot it:** Keywords like *Castigliano*, *strain energy*, *deflection of a truss joint*, *bent rod / crank*, *helical spring deflection*, or *propped cantilever / indeterminate reaction by least work*.
- **3-Minute Steps:**
  1. Check if a real load already acts at the target point in the target direction. If not, add a dummy load $Q$ (for translation) or dummy couple $M_0$ (for slope in radians).
  2. Write internal force $N$, moment $M(x)$, or torque $T(x)$ for each segment with $Q$ (or redundant $R$) kept symbolic.
  3. Take the partial derivatives $\partial N/\partial Q$, $\partial M/\partial Q$, $\partial T/\partial Q$ *before* squaring. Set $Q = 0$ immediately afterward.
  4. Sum $\frac{NL}{AE}\frac{\partial N}{\partial Q}$ (trusses) or integrate $\frac{M}{EI}\frac{\partial M}{\partial Q} + \frac{T}{GJ}\frac{\partial T}{\partial Q}$ (beams/frames). For an indeterminate rigid support, set the sum/integral equal to $0$ and solve for $R$.
- **Traps & conventions:** Do not drop the torsion term $TL/(GJ)$ on 3D bent cranks; convert $I$ and $J$ to $\text{m}^4$ (or keep everything consistently in $\text{N}$ and $\text{mm}$ so $E, G$ are in $\text{MPa}$ and $\delta$ comes out directly in $\text{mm}$).
- **Sanity check:** For a cantilever or simple beam, check that your Castigliano result matches the standard $\frac{PL^3}{3EI}$ or $\frac{PL^3}{48EI}$ scaling and has the right sign.

### Family B: Impact loading

- **Spot it:** Keywords like *dropped from height $h$*, *suddenly applied load*, *falling collar*, *struck by moving mass at velocity $v$*, or *rotating flywheel suddenly stopped*.
- **3-Minute Steps:**
  1. For vertical drops (axial or bending), compute the **static deflection** $\Delta_{\text{st}}$ under weight $W = mg$ (adding deflections in series if the bar is stepped or has a cushion spring).
  2. Compute $n = 1 + \sqrt{1 + 2h/\Delta_{\text{st}}}$ (or $n = 2$ if suddenly applied with $h = 0$). Multiply $\sigma_{\text{st}}$ and $\Delta_{\text{st}}$ by $n$.
  3. For horizontal velocity $v$ or torsional flywheel stop, bypass $n$ and equate kinetic energy directly to elastic strain energy: $\frac{1}{2}mv^2 = U(\Delta_{\max})$ or $\frac{1}{2}I_m\omega^2 = \frac{T_{\max}^2 L}{2GJ}$.
- **Traps & conventions:** Never plug mass $m$ (in $\text{kg}$) where weight $W = mg$ (in $\text{N}$) is needed. In a stepped rod, $\sigma_{\max}$ occurs at the **smallest area** $A_{\min}$, while $\Delta_{\text{st}}$ sums $WL_i/(A_i E)$ over *all* segments.
- **Sanity check:** $n$ must always be $\ge 2$ for any vertical drop ($h \ge 0$), and adding a softer spring in series must always *decrease* $\sigma_{\max}$.

### Family C: Static Failure Theories (Ductile and Brittle)

- **Spot it:** Keywords like *factor of safety*, *von Mises / distortion energy*, *Tresca / maximum shear stress*, *Haigh*, *Rankine*, *Coulomb-Mohr*, *Modified Mohr*, or *cast iron / ductile steel under combined loading*.
- **3-Minute Steps:**
  1. Classify the material: ductile ($S_y$, $\varepsilon_f \ge 5\%$) vs. brittle ($S_{ut}, S_{uc}$, $\varepsilon_f < 5\%$).
  2. Find principal stresses $\sigma_A, \sigma_B$ from Mohr's circle (or use the direct plane-stress von Mises formula $\sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}$).
  3. For **ductile**, include $\sigma_z = 0$ and rank $\sigma_1 \ge \sigma_2 \ge \sigma_3$ before applying Tresca ($\sigma_1 - \sigma_3 = S_y/N$). For **brittle** in Quadrant IV ($\sigma_A > 0 > \sigma_B$), check $|\sigma_B/\sigma_A|$ against $1$ for Modified Mohr, and keep the negative sign on $\sigma_B$ in $-\sigma_B/S_{uc}$.
- **Traps & conventions:** In Quadrant I, Tresca uses $\sigma_1 - 0 = \sigma_1$, never $\sigma_1 - \sigma_2$. For cast iron in Quadrant IV, check that $N_{\text{BCM}} \le N_{\text{MM}} \le N_{\text{MNS}}$.
- **Sanity check:** For ductile materials, $N_{\text{Tresca}} \le N_{\text{vm}} \le 1.155\,N_{\text{Tresca}}$ always holds.

## Appendix A. Formula sheet

| Quantity | Formula | Validity / Notes |
| :--- | :--- | :--- |
| Uniaxial strain energy density | $u = \dfrac{\sigma^2}{2E}$, $\quad u_r = \dfrac{S_y^2}{2E}$ | Linear elastic; $u_r$ at yield |
| 3D strain energy density | $u = \dfrac{1}{2E}\left[\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu(\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1)\right]$ | Isotropic linear elastic |
| Volumetric energy density | $u_v = \dfrac{1 - 2\nu}{6E}(\sigma_1 + \sigma_2 + \sigma_3)^2$ | Hydrostatic part ($\sigma_m = \frac{1}{3}\sum\sigma_i$) |
| Distortional energy density | $u_d = \dfrac{1 + \nu}{6E}\left[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\right] = \dfrac{1+\nu}{3E}\sigma_{\text{vm}}^2$ | Shape-change part; drives ductile yield |
| Member strain energies | $U = \int\dfrac{N^2}{2AE}dx + \int\dfrac{T^2}{2GJ}dx + \int\dfrac{M^2}{2EI}dx + \int\dfrac{\kappa V^2}{2GA}dx$ | Principal centroidal axes |
| Castigliano's 2nd theorem | $\Delta_i = \dfrac{\partial U}{\partial P_i} = \sum\dfrac{NL}{AE}\dfrac{\partial N}{\partial P_i} + \int\dfrac{M}{EI}\dfrac{\partial M}{\partial P_i}dx + \int\dfrac{T}{GJ}\dfrac{\partial T}{\partial P_i}dx$ | Linear elastic, small deflection, rigid supports |
| Theorem of Least Work | $\dfrac{\partial U}{\partial R_j} = 0$ | Unyielding redundant support $R_j$ |
| Vertical impact factor | $n = 1 + \sqrt{1 + \dfrac{2h}{\Delta_{\text{st}}}}$ | Suddenly applied ($h=0 \Rightarrow n=2$) |
| Horizontal impact | $\Delta_{\max} = v\sqrt{\dfrac{m}{k}}, \quad n = \sqrt{\dfrac{v^2}{g\Delta_{\text{st}}}}$ | Kinetic energy $\frac{1}{2}mv^2 = \frac{1}{2}k\Delta_{\max}^2$ |
| Torsional impact (flywheel) | $\dfrac{1}{2}I_m\omega^2 = \dfrac{T_{\max}^2 L}{2GJ} = \dfrac{\tau_{\max}^2}{4G}V_{\text{solid}}$ | Solid circular shaft suddenly stopped |
| Tresca (MSST) | $\sigma_1 - \sigma_3 = \dfrac{S_y}{N}$ | Ranked 3D principals $\sigma_1 \ge \sigma_2 \ge \sigma_3$ |
| von Mises (DET) | $\sigma_{\text{vm}} = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2} = \dfrac{S_y}{N}$ | Plane stress; $S_{sy} = 0.577 S_y$ |
| Octahedral shear stress | $\tau_{\text{oct}} = \dfrac{\sqrt{2}}{3}\sigma_{\text{vm}} = \dfrac{\sqrt{2}}{3}\dfrac{S_y}{N}$ | Identical to von Mises |
| Haigh (Total Strain Energy) | $\sqrt{\sigma_A^2 - 2\nu\sigma_A\sigma_B + \sigma_B^2} = \dfrac{S_y}{N}$ | Plane stress; fails under hydrostatic pressure |
| St. Venant (Max Principal Strain) | $\max\left(|\sigma_A - \nu\sigma_B|,\; |\sigma_B - \nu\sigma_A|\right) = \dfrac{S_y}{N}$ | Plane stress; historical |
| Rankine (MNS) | $\sigma_A = \dfrac{S_{ut}}{N}\;(\sigma_A>0), \quad |\sigma_B| = \dfrac{S_{uc}}{N}\;(\sigma_B<0)$ | Unconservative in Q IV for cast iron |
| Brittle Coulomb-Mohr (BCM) | $\dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{N}$ | Quadrant IV ($\sigma_A > 0 > \sigma_B$); $S_{ut}, S_{uc} > 0$ |
| Modified Mohr (MM) | $\dfrac{S_{uc} - S_{ut}}{S_{uc}S_{ut}}\sigma_A - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{N}$ | Quadrant IV when $|\sigma_B/\sigma_A| > 1$ |

## Appendix B. Board traps

1. **Superposing strain energy directly.** $U(P_1 + P_2) \ne U(P_1) + U(P_2)$ because $U$ is quadratic in load. Always sum the internal forces first, then square and integrate.
2. **Setting the dummy load $Q = 0$ before differentiating.** Setting $Q = 0$ too early destroys $\partial M/\partial Q$ and gives zero deflection. Differentiate first, then set $Q = 0$.
3. **Forgetting torsion in 3D bent rods and cranks.** A vertical load on an L-shaped horizontal arm twists the root segment as well as bending it; torsion often contributes over half the total deflection (Worked Example 4).
4. **Using $\sigma_A - \sigma_B$ for Tresca in Quadrant I.** When both in-plane principal stresses are positive (such as a thin-walled pressure vessel), the third principal stress is $\sigma_3 = 0$, so absolute maximum shear is $\sigma_A/2$, not $(\sigma_A - \sigma_B)/2$.
5. **Dropping the minus sign on $\sigma_B$ in Brittle Coulomb-Mohr.** In Quadrant IV, $\sigma_B$ is negative, so $-\sigma_B/S_{uc}$ is a positive number that adds to $\sigma_A/S_{ut}$. Subtracting $|\sigma_B|/S_{uc}$ by mistake inflates $N$ above Rankine.
6. **Using Rankine on cast iron in pure torsion or Quadrant IV.** Rankine ignores the weakening effect of perpendicular compression on a tensile stress state; use Modified Mohr or Brittle Coulomb-Mohr instead.
7. **Copying Khurmi's Art. 5.14 von Mises typo.** Older printings of Khurmi & Gupta misprint the plane-stress distortion-energy cross term. Always use $\sigma_{\text{vm}} = \sqrt{\sigma_A^2 - \sigma_A\sigma_B + \sigma_B^2}$.
8. **Assuming thicker sections always reduce impact stress.** Adding material to only part of an axially struck bar reduces $\Delta_{\text{st}}$, concentrates shock energy into the remaining thin neck, and raises peak stress (Worked Example 6).
9. **Using $2G$ instead of $4G$ in solid-shaft torsional impact energy.** For a solid circular shaft, torsional strain energy is $\frac{\tau_{\max}^2}{4G}V$, not $\frac{\tau_{\max}^2}{2G}V$, because shear stress varies linearly with radius.
10. **Confusing suddenly applied load ($n = 2$) with static load ($n = 1$).** Releasing a weight from $h = 0$ (in contact, zero initial velocity) still doubles the static deflection and stress.
11. **Forgetting $g = 9.81\text{ m/s}^2$ when converting striker mass $m$ to weight $W$.** Impact formulas using $\Delta_{\text{st}}$ require force $W = mg$ in Newtons; always multiply mass in kilograms by $9.81\text{ m/s}^2$ first.
12. **Mixing degrees and radians in Castigliano's slope formula.** Differentiating $U$ with respect to a dummy couple $M_0$ always returns the slope $\theta$ in **radians**, never degrees.

## Appendix C. Source index

### Reference texts

- **Hibbeler**, *Mechanics of Materials*, Ch. 10 (Failure Theories) and Ch. 14 (Energy Methods: external work, strain energy, Castigliano's theorem, impact loading).
- **Budynas & Nisbett**, *Shigley's Mechanical Engineering Design*, Ch. 4 (Castigliano's theorem, shock/impact, indeterminate members) and Ch. 5 (Ductile and Brittle Static Failure Theories: Tresca, von Mises, Brittle Coulomb-Mohr, Modified Mohr).
- **Khurmi & Gupta**, *A Textbook of Machine Design*, Ch. 4 Art. 4.23 (Impact Stress, pp. 113-116) and Ch. 5 Arts. 5.9 to 5.14 (Theories of Failure, pp. 151-159). Notation cross-walk: Khurmi's $C = G$ (shear modulus), $1/m = \nu$ (Poisson's ratio), and $f_t, f_s = \sigma, \tau$.
- **Pytel & Singer**, *Strength of Materials*, Chapters on Strain Energy, Impact Loading, and Combined Stresses.

### Figures in this pack

| Figure | File | Covers |
| :--- | :--- | :--- |
| Figure 1 | `se-01-strain-energy-density-split.webp` | Uniaxial resilience vs. toughness and 3D volumetric-distortional energy split (WE1) |
| Figure 2 | `se-02-castigliano-truss-frame.webp` | 3-member truss with dummy load $Q$ (WE3) and 3D bent crank with bending + torsion (WE4) |
| Figure 3 | `se-03-least-work-indeterminate.webp` | Propped cantilever beam with redundant $R_B$ and resulting moment diagram (WE5) |
| Figure 4 | `se-04-impact-stepped-vs-uniform.webp` | Impact factor curve $n$ vs. $h/\Delta_{\text{st}}$ and uniform vs. stepped rod shock absorption (WE6) |
| Figure 5 | `se-05-torsional-flexural-impact.webp` | Flywheel-shaft torsional impact (WE7) and cantilever + series cushion spring (WE8) |
| Figure 6 | `se-06-ductile-failure-envelopes.webp` | Plane-stress ductile yield envelopes (Tresca, von Mises, Haigh, St. Venant) with WE9 load lines |
| Figure 7 | `se-07-brittle-failure-envelopes.webp` | Asymmetric brittle failure envelopes for gray cast iron (Rankine, BCM, MM) with WE10 load line |
