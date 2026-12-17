---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Columns & combined loading"
subtopic:
  - Columns & combined loading
  - Stress states
  - Beams & bending
semester: "3rd Year - 1st Semester"
needs:
  - "[[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]]"
concepts:
  - Hertzian spherical (point) contact mechanics, reduced modulus, and reduced radius
  - subsurface shear stress distribution and why rolling contact yields below the surface
  - Hertzian parallel-cylinder (line) contact and effect of sliding friction on spalling
  - elastic-perfectly-plastic bending, plastic neutral axis (PNA), plastic moment, and shape factor
  - elastic unloading and residual bending stresses
  - plastic hinges, moment redistribution, and collapse mechanisms
  - lower-bound (static), upper-bound (kinematic virtual work), and uniqueness limit theorems
  - linear viscoelastic spring-dashpot models (Maxwell, Kelvin-Voigt, Standard Linear Solid, Burgers)
  - creep compliance, stress relaxation modulus, and recovery behavior
  - high-temperature metallic creep stages, homologous temperature, and Norton power law
  - Monkman-Grant relation and Larson-Miller Parameter (LMP) rupture-life extrapolation
sources:
  - "Johnson, Contact Mechanics (Cambridge University Press, 1985), Ch. 4 Normal Contact of Elastic Solids"
  - "Budynas and Nisbett, Shigley's Mechanical Engineering Design (11th ed.), Ch. 3 Sec. 3-19 Contact Stresses"
  - "Boresi and Schmidt, Advanced Mechanics of Materials (6th ed.), Ch. 17 Contact Stresses"
  - "Hibbeler, Mechanics of Materials (10th ed.), Ch. 6 Sec. 6.9 Inelastic Bending"
  - "Neal, The Plastic Methods of Structural Analysis (3rd ed.) and Horne, Plastic Theory of Structures"
  - "Findley, Lai, and Onaran, Creep and Relaxation of Nonlinear Viscoelastic Materials, Ch. 5"
  - "Dowling, Mechanical Behavior of Materials (4th ed.), Ch. 15 Creep of Materials"
  - "Callister and Rethwisch, Materials Science and Engineering (10th ed.), Ch. 8 Creep"
status: unread
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reading-pack
  - optional
  - contact-mechanics
  - hertzian-stress
  - plastic-hinge
  - limit-analysis
  - viscoelasticity
  - creep
---

# Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional)

> [!abstract] Overview
> - **Sections 1 and 2 (Contact Mechanics):** Derive Hertzian point (spherical) and line (cylindrical) contact pressures, contact patch dimensions, and subsurface 3D principal stresses. Applies Tresca and von Mises yield criteria from [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]] to prove why rolling bearings and gear teeth yield and pit beneath the surface.
> - **Sections 3 and 4 (Plastic Bending and Limit Analysis):** Extend elastic bending from [[Bending]] and indeterminate beams from [[Deflection of Beams]] into fully plastic moments ($M_p$), shape factors ($f = Z/S$), residual stresses after unloading, plastic hinges, and structural collapse loads via the Lower-Bound and Upper-Bound (Virtual Work) theorems.
> - **Sections 5 and 6 (Viscoelasticity and High-Temperature Creep):** Introduce time-dependent deformation through linear spring-dashpot models (Maxwell, Kelvin-Voigt, Standard Linear Solid, Burgers) for polymers and elastomers, then move to high-temperature metallic creep ($T > 0.4 T_m$), the Norton power law, and Larson-Miller Parameter ($P_{\text{LM}}$) life extrapolation for boiler tubes and turbine blades.

**Sources.** Synthesized from K. L. Johnson (*Contact Mechanics*, Ch. 4), Budynas and Nisbett (*Shigley's Mechanical Engineering Design*, 11th ed., Sec. 3-19), Boresi and Schmidt (*Advanced Mechanics of Materials*, 6th ed., Ch. 17), Hibbeler (*Mechanics of Materials*, 10th ed., Sec. 6.9), B. G. Neal (*The Plastic Methods of Structural Analysis*, 3rd ed.), Findley, Lai, and Onaran (*Creep and Relaxation of Nonlinear Viscoelastic Materials*, Ch. 5), N. E. Dowling (*Mechanical Behavior of Materials*, 4th ed., Ch. 15), and Callister and Rethwisch (*Materials Science and Engineering*, 10th ed., Ch. 8). All equations use modern SI notation ($E$, $G$, $\nu$, $S_y$).

**How to read this pack.** Each of the three topics removes one classical assumption from elementary mechanics of materials: Sections 1 and 2 replace uniform bearing stress with localized 3D elastic contact; Sections 3 and 4 drop the restriction that stress stops at $S_y$; Sections 5 and 6 drop the assumption that strain responds instantaneously and stays constant in time. You can study the three pairs independently, though Sections 1 and 2 rely directly on 3D principal stresses and yield criteria, while Sections 3 and 4 build directly on indeterminate beam bending.

**Assumed background.** You should already be comfortable with 3D principal stresses, Tresca and von Mises yield criteria, and Castigliano indeterminate beams from [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]], as well as Mohr's circle from [[Stress and Strain Transformation]] and elastic flexure ($M_y = S_y I / c$) from [[Bending]] and [[Deflection of Beams]].

## 1. Hertzian contact mechanics: spherical (point) contact

Inside a deep-groove ball bearing, hardened steel balls press against curved steel raceways under radial and thrust loads. Before any load is applied, a rigid ball touches a flat plate at a single geometric point of zero area. Dividing a finite load by zero area would predict infinite stress, which is physically impossible. Instead, both bodies flatten elastically over a tiny circular patch of radius $a$ (often fractions of a millimeter across), generating localized compressive pressures of $1{,}000$ to $3{,}500\text{ MPa}$ that can cause permanent indentations (Brinelling) or subsurface fatigue spalling even while the rest of the bearing stays lightly stressed.

### 1.1 Hertz assumptions and effective geometry

Heinrich Hertz (1882) solved the local 3D elasticity problem of two smooth, curved, non-conforming elastic bodies pressed together by a normal force $F$. His closed-form solution rests on four conditions:

1. Both bodies are isotropic, homogeneous, and linear elastic (obeying Hooke's law).
2. Contact patch dimensions are much smaller than the radii of curvature of either body ($a \ll R_1, R_2$), so each solid behaves locally as an elastic half-space.
3. Contacting surfaces are frictionless and transmit only normal pressure $p(r)$ with zero tangential shear traction.
4. Surface profiles near the contact zone are smooth and well approximated by second-degree paraboloids.

To combine the elastic stiffnesses and curvatures of two different bodies into single parameters, define the **reduced (effective) modulus** $E^*$ and the **reduced (effective) radius** $R^*$.

> [!info] Reduced Modulus and Reduced Radius
> **Reduced elastic modulus** $E^*$ combines the Young's moduli ($E_1, E_2$) and Poisson's ratios ($\nu_1, \nu_2$) of the two contacting bodies into one plane-strain contact stiffness:
> $$\frac{1}{E^*} = \frac{1 - \nu_1^2}{E_1} + \frac{1 - \nu_2^2}{E_2}$$
> **Reduced radius of curvature** $R^*$ combines the radii $R_1$ and $R_2$ of two contacting spheres (or parallel cylinders):
> $$\frac{1}{R^*} = \frac{1}{R_1} + \frac{1}{R_2}$$
> Sign convention: $R$ is **positive** for a convex surface (ball, roller, external gear tooth), **infinite** ($1/R = 0$) for a flat plate, and **negative** for a concave surface (inner groove of a bearing raceway or internal ring gear, where $|R_{\text{concave}}| > R_{\text{convex}}$).
>
> Units: $E^*$ in $\text{MPa}$ or $\text{GPa}$; $R^*$ in $\text{mm}$ or $\text{m}$.
>
> *(Johnson, Contact Mechanics, Ch. 4, pp. 84-93)*

When both bodies are made of the same material ($E_1 = E_2 = E$, $\nu_1 = \nu_2 = \nu$), the reduced modulus simplifies to $E^* = \frac{E}{2(1 - \nu^2)}$. For steel with $E = 207\text{ GPa}$ and $\nu = 0.30$, this gives $E^* = 113.74\text{ GPa}$. *(Note on textbook notation: Budynas and Nisbett in Shigley's Sec. 3-19 write the elastic factor as $\frac{1 - \nu_1^2}{E_1} + \frac{1 - \nu_2^2}{E_2}$ directly inside the radical rather than introducing $E^*$, and use diameters $d_1, d_2$ instead of radii $R_1, R_2$; both forms yield identical numerical answers.)*

### 1.2 Contact radius, pressure distribution, and mutual approach

Under normal force $F$, the pressure over the circular contact patch of radius $a$ follows a **semi-ellipsoidal** profile, peaking at the center ($r = 0$) and falling smoothly to zero at the edge ($r = a$):

$$p(r) = p_0 \sqrt{1 - \left(\frac{r}{a}\right)^2}$$

Integrating $p(r)\,2\pi r\,dr$ from $0$ to $a$ gives the total load $F = \frac{2}{3}\pi a^2 p_0$, so the peak pressure is $1.5$ times the average pressure $p_{\text{avg}} = F/(\pi a^2)$. Enforcing displacement compatibility across the half-spaces yields the three core Hertzian spherical contact equations:

$$a = \left(\frac{3 F R^*}{4 E^*}\right)^{1/3}, \qquad p_0 = \frac{3 F}{2 \pi a^2} = \frac{1}{\pi}\left(\frac{6 F (E^*)^2}{(R^*)^2}\right)^{1/3}, \qquad \delta = \frac{a^2}{R^*} = \left(\frac{9 F^2}{16 R^* (E^*)^2}\right)^{1/3}$$

Here $\delta$ is the **mutual approach** (the distance by which distant points in the two bodies move closer together as the surfaces flatten). Notice the nonlinearity: $a \propto F^{1/3}$, $p_0 \propto F^{1/3}$, and $F \propto \delta^{3/2}$. Even though both materials obey linear Hooke's law, the contact stiffness $dF/d\delta$ increases with load because the contact area grows as the bodies press harder together. Doubling the load $F$ increases the peak contact pressure $p_0$ by only $2^{1/3} \approx 26\%$, not $100\%$.

> [!tip] Quick fact
> For spherical (point) contact, peak Hertz pressure scales as $p_0 \propto F^{1/3}$, and mean contact pressure is always $p_{\text{avg}} = \frac{2}{3} p_0$. Because $p_0$ depends on the cube root of $F$, doubling the load raises peak contact stress by only $26\%$.

### 1.3 Subsurface stresses and why yielding begins beneath the surface

Directly at the center of the contact surface ($r = 0, z = 0$), the material experiences extreme compressive pressure $\sigma_z = -p_0$. You might expect yielding to start right at that surface point. It does not, because the surrounding material constrains lateral expansion, generating large compressive radial and tangential stresses $\sigma_r = \sigma_\theta = -\frac{1 + 2\nu}{2} p_0$ at the surface. For $\nu = 0.30$, all three principal stresses at the surface are strongly compressive: $\sigma_z = -1.00\,p_0$ and $\sigma_r = \sigma_\theta = -0.80\,p_0$. Recall from [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]] that hydrostatic compression produces zero distortional energy and cannot cause ductile yielding. At the surface, the principal stress difference is only $|\sigma_r - \sigma_z| = 0.20\,p_0$. That small difference yields a modest surface shear stress $\tau_{\max} = 0.10\,p_0$.

Moving downward along the $z$-axis below the center of the contact patch, the lateral confining stresses $\sigma_r$ and $\sigma_\theta$ decay much faster than the vertical compressive stress $\sigma_z$. Their exact expressions along the $z$-axis (with $u = z/a$) are:

$$\frac{\sigma_z}{p_0} = -\frac{1}{1 + u^2}$$

$$\frac{\sigma_r}{p_0} = \frac{\sigma_\theta}{p_0} = -(1 + \nu)\left(1 - u \arctan\frac{1}{u}\right) + \frac{1}{2(1 + u^2)}$$

Because $\sigma_r = \sigma_\theta$ is the maximum principal stress ($\sigma_1 = \sigma_2 = \sigma_r$, less negative) and $\sigma_z$ is the minimum principal stress ($\sigma_3 = \sigma_z$, most negative), the maximum shear stress and von Mises equivalent stress along the $z$-axis take clean forms:

$$\tau_{\max}(z) = \frac{\sigma_r - \sigma_z}{2}, \qquad \sigma_{\text{vm}}(z) = |\sigma_r - \sigma_z| = 2\tau_{\max}(z)$$

Notice that equality: along the $z$-axis of spherical contact, two principal stresses are equal ($\sigma_1 = \sigma_2$), so **Tresca and von Mises predict the exact same yield condition**! Evaluating these formulas for steel ($\nu = 0.30$) shows that $\tau_{\max}$ rises from $0.10\,p_0$ at the surface to a sharp subsurface peak:

$$\tau_{\max,\text{peak}} = 0.310\,p_0 \quad \text{and} \quad \sigma_{\text{vm,peak}} = 0.620\,p_0 \quad \text{at} \quad z = 0.481\,a \quad (\nu = 0.30)$$

Setting $\sigma_{\text{vm,peak}} = S_y$ shows that subsurface yielding initiates when $p_0 = 1.613\,S_y$ (roughly $1.6\,S_y$). That subsurface shear peak explains why rolling-element bearings fail by **subsurface fatigue spalling (pitting)**: microcracks nucleate roughly half a contact radius below the raceway surface and propagate upward until flakes of metal break out.

![[cm-01-hertz-sphere-subsurface.webp|480]]
*Figure 1. (a) Hertzian spherical contact geometry with semi-ellipsoidal pressure profile $p(r)$ and subsurface peak shear location. (b) Normalized principal stresses, von Mises stress, and maximum shear stress along the $z$-axis for $\nu = 0.30$. (Computed from Johnson, Ch. 4, Sec. 4.2.)*

> [!tip] Quick fact
> For steel spherical contact ($\nu = 0.30$), maximum shear stress occurs **beneath the surface** at $z \approx 0.48a$ with $\tau_{\max} = 0.310\,p_0$ and $\sigma_{\text{vm}} = 0.620\,p_0$. Subsurface yielding begins when $p_0 \approx 1.61\,S_y$, and both Tresca and von Mises give the exact same factor of safety on the contact axis.

> [!example] Worked Example 1: Steel Bearing Ball on a Flat Steel Raceway
> A hardened AISI 52100 steel bearing ball of diameter $d_1 = 20\text{ mm}$ ($E = 207\text{ GPa}$, $\nu = 0.30$, $S_y = 1{,}800\text{ MPa}$) is pressed against a flat raceway of the same steel by a normal load $F = 600\text{ N}$. Calculate (a) the contact patch radius $a$, peak pressure $p_0$, and mutual approach $\delta$, (b) the peak subsurface shear stress $\tau_{\max}$, von Mises stress $\sigma_{\text{vm}}$, and depth $z$ where they occur, and (c) the yield factor of safety $N$ and the load $F_y$ that would initiate subsurface yielding. *(Authoritative textbook example format after Shigley Sec. 3-19 and Johnson Ch. 4.)*
>
> **Basis:** Frictionless linear-elastic Hertzian contact; flat raceway has $R_2 = \infty$; consistent units in $\text{N}$ and $\text{mm}$ ($1\text{ MPa} = 1\text{ N/mm}^2$).
>
> **Step 1. Compute reduced radius $R^*$ and reduced modulus $E^*$.**
> $$R_1 = \frac{20\text{ mm}}{2} = 10.0\text{ mm}, \qquad \frac{1}{R^*} = \frac{1}{10.0\text{ mm}} + \frac{1}{\infty} \implies R^* = 10.0\text{ mm}$$
> $$E^* = \frac{E}{2(1 - \nu^2)} = \frac{207{,}000\text{ MPa}}{2(1 - 0.30^2)} = \frac{207{,}000}{1.82} = 113{,}736\text{ MPa} = 113.74\text{ GPa}$$
>
> **Step 2. Compute contact radius $a$, peak pressure $p_0$, mean pressure $p_{\text{avg}}$, and approach $\delta$.**
> $$a = \left(\frac{3 F R^*}{4 E^*}\right)^{1/3} = \left(\frac{3(600\text{ N})(10.0\text{ mm})}{4(113{,}736\text{ N/mm}^2)}\right)^{1/3} = (0.039565\text{ mm}^3)^{1/3} = 0.3408\text{ mm}$$
> $$p_0 = \frac{3 F}{2 \pi a^2} = \frac{3(600\text{ N})}{2\pi (0.3408\text{ mm})^2} = 2{,}467.3\text{ MPa}$$
> $$p_{\text{avg}} = \frac{2}{3} p_0 = \frac{2}{3}(2{,}467.3\text{ MPa}) = 1{,}644.8\text{ MPa}$$
> $$\delta = \frac{a^2}{R^*} = \frac{(0.3408\text{ mm})^2}{10.0\text{ mm}} = 0.01161\text{ mm} = 11.61\ \mu\text{m}$$
>
> **Step 3. Find subsurface peak shear stress, von Mises stress, and depth ($\nu = 0.30$).**
> $$z_{\text{peak}} = 0.481\,a = 0.481(0.3408\text{ mm}) = 0.1639\text{ mm}$$
> $$\tau_{\max} = 0.310\,p_0 = 0.310(2{,}467.3\text{ MPa}) = 764.9\text{ MPa}$$
> $$\sigma_{\text{vm}} = 0.620\,p_0 = 0.620(2{,}467.3\text{ MPa}) = 1{,}529.8\text{ MPa}$$
>
> **Step 4. Compute yield factor of safety $N$ and critical load $F_y$ for onset of yield.**
> $$N = \frac{S_y}{\sigma_{\text{vm}}} = \frac{1{,}800\text{ MPa}}{1{,}529.8\text{ MPa}} = 1.177$$
> Since $p_0 \propto F^{1/3}$, the load scales with the **cube** of the pressure ratio:
> $$F_y = F \cdot N^3 = (600\text{ N})(1.177)^3 = 977.4\text{ N}$$
> Notice how nonlinear contact affects safety margins: a stress factor of safety of $1.18$ corresponds to a load factor of safety of $1.18^3 = 1.63$.
>
> > [!success] Answer
> > (a) $a = 0.341\text{ mm}$, $p_0 = 2{,}467\text{ MPa}$, $\delta = 11.6\ \mu\text{m}$; (b) $\tau_{\max} = 765\text{ MPa}$ and $\sigma_{\text{vm}} = 1{,}530\text{ MPa}$ at depth $z = 0.164\text{ mm}$; (c) stress factor of safety $N = 1.18$, onset-of-yield load $F_y = 977\text{ N}$.

## 2. Hertzian line contact (parallel cylinders) and subsurface fatigue

Cylindrical roller bearings, cam-and-roller followers, and meshing spur gear teeth touch along a narrow rectangular strip of length $L$ and width $2b$ rather than a circular spot. Spreading the load along the face width $L$ lowers peak contact pressures substantially compared to point contact, which is why cylindrical roller bearings carry higher radial loads than ball bearings of the same bore size, and why spur gear designers check pitting resistance at the pitch line using an equivalent cylinder model.

### 2.1 Contact half-width and semi-elliptical pressure

For two parallel cylinders of length $L$ and radii $R_1, R_2$ pressed together by normal force $F$ (load per unit length $F' = F/L$), the pressure across the contact width $-b \le x \le b$ is **semi-elliptical**:

$$p(x) = p_0 \sqrt{1 - \left(\frac{x}{b}\right)^2}$$

Integrating $p(x)\,dx$ from $-b$ to $+b$ gives $F/L = \frac{\pi}{2} b p_0$, so the mean pressure is $p_{\text{avg}} = \frac{F}{2bL} = \frac{\pi}{4} p_0 \approx 0.785\,p_0$. Using the same reduced modulus $E^*$ and reduced radius $R^*$ from Section 1.1, Hertz's line-contact solution yields:

$$b = \sqrt{\frac{4 F R^*}{\pi L E^*}}, \qquad p_0 = \frac{2 F}{\pi b L} = \sqrt{\frac{F E^*}{\pi L R^*}}$$

Compare the scaling laws: in line contact, $b \propto F^{1/2}$ and $p_0 \propto F^{1/2}$ (square root, rather than the cube root of spherical contact). Doubling the normal load $F$ increases peak contact stress by $\sqrt{2} \approx 41.4\%$, and a stress factor of safety $N$ corresponds to a load factor of safety $N^2$. This exact square-root relation is the foundation of the **AGMA contact stress equation** ($\sigma_c = C_p\sqrt{W^t \dots}$) used in gear design.

> [!tip] Quick fact
> For parallel-cylinder (line) contact, $p_0 \propto F^{1/2}$ and $p_{\text{avg}} = \frac{\pi}{4} p_0 \approx 0.785\,p_0$. A stress factor of safety $N$ gives a **load** factor of safety of $N^2$ (compared with $N^3$ for spherical contact).

### 2.2 Plane-strain subsurface stresses and Tresca vs. von Mises

Away from the cylinder ends, axial strain along the cylinder axis ($x$-direction, parallel to $L$) is constrained to zero (**plane strain**, $\varepsilon_x = 0$). Along the vertical symmetry axis ($z$-axis, with $v = z/b$), the three principal stresses are all compressive:

$$\frac{\sigma_z}{p_0} = -\frac{1}{\sqrt{1 + v^2}}$$

$$\frac{\sigma_y}{p_0} = -\left(\frac{1 + 2v^2}{\sqrt{1 + v^2}} - 2v\right)$$

$$\frac{\sigma_x}{p_0} = \nu\left(\frac{\sigma_y}{p_0} + \frac{\sigma_z}{p_0}\right)$$

Unlike spherical contact, all three principal stresses are distinct below the surface. For steel ($\nu = 0.30$), $\sigma_y$ drops off faster than $\sigma_x$, so the maximum principal stress switches from $\sigma_x$ (near the surface, $z/b < 0.436$) to $\sigma_y$ (deeper down, $z/b > 0.436$). That crossover causes the small kink visible in the $\tau_{\max}$ curve of Figure 2(b). Evaluating the two ductile failure criteria from [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]] for $\nu = 0.30$ yields:

- **Tresca (maximum shear stress):** peaks at $z = 0.786\,b$ with $\tau_{\max} = 0.300\,p_0$; yield begins at $p_{0,y} = 1.665\,S_y$.
- **von Mises (distortion energy):** peaks slightly shallower at $z = 0.704\,b$ with $\sigma_{\text{vm}} = 0.558\,p_0$; yield begins at $p_{0,y} = 1.794\,S_y$.

Notice that Tresca is about $7.7\%$ more conservative than von Mises here, consistent with the general ductile ratio $1.00 \le N_{\text{vm}}/N_{\text{Tresca}} \le 1.155$ established in [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]].

![[cm-02-hertz-cylinder-subsurface.webp|480]]
*Figure 2. (a) Parallel-cylinder (line) contact geometry with semi-elliptical pressure $p(x)$ and half-width $b$. (b) Plane-strain subsurface stress distribution along the $z$-axis for $\nu = 0.30$, showing the distinct Tresca peak ($z = 0.786b$) and von Mises peak ($z = 0.704b$). (Computed from Johnson, Ch. 4, Sec. 4.2.)*

### 2.3 Effect of sliding friction on surface vs. subsurface damage

Real gear teeth roll purely only at the pitch point; everywhere else along the line of action, they slide while rolling. When Coulomb friction adds a tangential surface traction $q(x) = \mu\,p(x)$ across the contact strip (Smith and Liu, 1953; Johnson, Ch. 7), two critical changes occur:

1. **Peak shear stress climbs and migrates upward.** As the friction coefficient $\mu$ increases from $0$, the subsurface shear peak moves closer to the surface and increases in magnitude. Once $\mu \gtrsim 0.25\text{--}0.30$, the maximum shear stress reaches the contact surface itself, shifting the dominant failure mode from subsurface pitting to surface plastic flow, adhesive wear, and scuffing.
2. **Tensile stress appears at the trailing edge.** Pure normal Hertz contact is compressive everywhere inside the patch, but sliding traction creates a sharp **tensile** stress $\sigma_y = +2\mu p_0$ at the trailing edge of the contact zone, which opens surface microcracks directly.

> [!tip] Quick fact
> Under pure rolling ($\mu \approx 0$), maximum shear stress stays deep ($z = 0.786b$ for cylinders) and drives subsurface pitting. Once sliding friction exceeds $\mu \approx 0.25\text{--}0.30$, peak shear moves to the surface and a trailing-edge tensile stress $+2\mu p_0$ triggers surface cracking and scuffing.

> [!example] Worked Example 2: Spur Gear Teeth Modeled as Equivalent Cylinders
> At the pitch point of a pair of steel spur gears ($E = 207\text{ GPa}$, $\nu = 0.30$, case-hardened yield strength $S_y = 1{,}100\text{ MPa}$), the involute tooth profiles have local radii of curvature $R_1 = 15.0\text{ mm}$ (pinion) and $R_2 = 45.0\text{ mm}$ (gear). The gear face width is $L = 30.0\text{ mm}$ and the transmitted normal tooth load is $F = 9{,}000\text{ N}$. Calculate (a) the contact half-width $b$ and peak contact pressure $p_0$, (b) the peak subsurface shear stress $\tau_{\max}$ and von Mises stress $\sigma_{\text{vm}}$ with their depths, and (c) the yield factors of safety by Tresca and von Mises. *(Gear-tooth Hertz contact model after Shigley Sec. 3-19 and Boresi & Schmidt Ch. 17.)*
>
> **Basis:** Frictionless pure rolling at the pitch point; parallel-cylinder plane-strain Hertz model; consistent units in $\text{N}$ and $\text{mm}$.
>
> **Step 1. Compute reduced radius $R^*$ and reduced modulus $E^*$.**
> $$R^* = \frac{R_1 R_2}{R_1 + R_2} = \frac{(15.0\text{ mm})(45.0\text{ mm})}{15.0\text{ mm} + 45.0\text{ mm}} = 11.25\text{ mm}$$
> $$E^* = \frac{E}{2(1 - \nu^2)} = \frac{207{,}000\text{ MPa}}{2(1 - 0.30^2)} = 113{,}736\text{ MPa}$$
>
> **Step 2. Compute contact half-width $b$, peak pressure $p_0$, and mean pressure $p_{\text{avg}}$.**
> $$b = \sqrt{\frac{4 F R^*}{\pi L E^*}} = \sqrt{\frac{4(9{,}000\text{ N})(11.25\text{ mm})}{\pi (30.0\text{ mm})(113{,}736\text{ N/mm}^2)}} = \sqrt{0.037783\text{ mm}^2} = 0.1944\text{ mm}$$
> Total contact strip width is $2b = 0.389\text{ mm}$.
> $$p_0 = \frac{2 F}{\pi b L} = \frac{2(9{,}000\text{ N})}{\pi (0.1944\text{ mm})(30.0\text{ mm})} = 982.6\text{ MPa}$$
> $$p_{\text{avg}} = \frac{\pi}{4} p_0 = 0.7854(982.6\text{ MPa}) = 771.7\text{ MPa}$$
>
> **Step 3. Compute subsurface peaks for Tresca and von Mises ($\nu = 0.30$).**
> $$\tau_{\max} = 0.300\,p_0 = 0.3003(982.6\text{ MPa}) = 295.1\text{ MPa} \quad \text{at} \quad z_{\tau} = 0.786\,b = 0.153\text{ mm}$$
> $$\sigma_{\text{vm,peak}} = 0.558\,p_0 = 0.5575(982.6\text{ MPa}) = 547.8\text{ MPa} \quad \text{at} \quad z_{\text{vm}} = 0.704\,b = 0.137\text{ mm}$$
>
> **Step 4. Evaluate yield factors of safety.**
> $$N_{\text{Tresca}} = \frac{S_y / 2}{\tau_{\max}} = \frac{550\text{ MPa}}{295.1\text{ MPa}} = 1.86$$
> $$N_{\text{vm}} = \frac{S_y}{\sigma_{\text{vm,peak}}} = \frac{1{,}100\text{ MPa}}{547.8\text{ MPa}} = 2.01$$
> Notice why case-hardening depth matters in gear manufacturing: the hardened case must extend well past $z \approx 0.15\text{ mm}$ (typically $0.5$ to $1.0\text{ mm}$ effective case depth) so the softer ductile core is never exposed to the subsurface shear peak.
>
> > [!success] Answer
> > (a) $b = 0.194\text{ mm}$ ($2b = 0.389\text{ mm}$), $p_0 = 983\text{ MPa}$; (b) $\tau_{\max} = 295\text{ MPa}$ at $z = 0.153\text{ mm}$, $\sigma_{\text{vm}} = 548\text{ MPa}$ at $z = 0.137\text{ mm}$; (c) $N_{\text{Tresca}} = 1.86$, $N_{\text{vm}} = 2.01$.

## 3. Inelastic bending, plastic moment, and shape factor

When a structural mild-steel beam (such as an ASTM A36 floor girder or a rectangular crane rail) bends under a growing overload, elastic flexure theory ($\sigma = Mc/I$) stops at the **yield moment** $M_y$, when only the outermost top and bottom fibers reach $S_y$. Does the beam snap or collapse at $M_y$? No. The inner fibers near the neutral axis are still elastic and carry very little stress. Because mild steel can stretch plastically to $10$ to $15$ times its yield strain at nearly constant stress $S_y$, the outer fibers yield while the inner core picks up additional moment until the entire cross section is stressed to $\pm S_y$.

### 3.1 Elastic-perfectly-plastic (EPP) bending and the plastic neutral axis

Plastic bending analysis idealizes ductile structural steel as **elastic-perfectly-plastic (EPP)**: linear elastic up to $\varepsilon_y = S_y / E$, followed by unrestricted plastic flow at constant stress $\pm S_y$ (ignoring strain hardening, which is conservative). Plane sections are still assumed to remain plane ($\varepsilon = -\kappa y$).

As the applied moment increases past $M_y$, two plastic zones spread inward from the top and bottom surfaces, squeezing a shrinking **elastic core** of half-height $y_p$ around the neutral axis. At the limit of infinite curvature ($\kappa \to \infty$, $y_p \to 0$), the entire cross section splits into two uniform rectangular stress blocks: uniform tension $+S_y$ over area $A_T$, and uniform compression $-S_y$ over area $A_C$.

Enforcing horizontal axial equilibrium ($\sum F_x = 0$) in pure bending requires:

$$\int_{A_T} S_y \, dA - \int_{A_C} S_y \, dA = 0 \implies A_T = A_C = \frac{A}{2}$$

> [!info] Plastic Neutral Axis (PNA) and Plastic Section Modulus ($Z$)
> The **plastic neutral axis (PNA)** is the axis that divides the cross-sectional area into two **equal halves** ($A_T = A_C = A/2$). For doubly symmetric sections (rectangles, circles, symmetric I-beams), the PNA coincides with the elastic centroidal axis (ENA). For unsymmetric sections (T-beams, channels bent about the weak axis, angles), the **PNA shifts away from the ENA** toward the heavier flange.
>
> The **fully plastic moment** $M_p$ is the internal couple produced by the two equal forces $F_T = F_C = (A/2) S_y$ acting through the centroids of the tension and compression halves ($\bar{y}_T$ and $\bar{y}_C$ measured from the PNA):
> $$M_p = S_y \left(\frac{A}{2}\bar{y}_T + \frac{A}{2}\bar{y}_C\right) = Z S_y, \qquad Z = \frac{A}{2}(\bar{y}_T + \bar{y}_C)$$
> Here $Z$ is the **plastic section modulus** (units: $\text{mm}^3$ or $\text{m}^3$).
>
> *(Hibbeler, Mechanics of Materials, 10th ed., Sec. 6.9; AISC Steel Construction Manual)*

### 3.2 Shape factor across standard cross sections

The **shape factor** $f$ measures the reserve moment capacity a cross section holds between first yield ($M_y = S S_y$) and full plastification ($M_p = Z S_y$). Because $S_y$ cancels out, $f$ depends purely on cross-sectional geometry:

$$f = \frac{M_p}{M_y} = \frac{Z}{S}$$

| Cross-section shape | Elastic modulus $S = I/c$ | Plastic modulus $Z$ | Shape factor $f = Z/S$ | Physical interpretation |
| :--- | :---: | :---: | :---: | :--- |
| Wide-flange I-beam (strong axis) | $\approx A_f h$ | $\approx A_f h + \frac{1}{4} t_w h_w^2$ | $1.12\text{--}1.18$ | Material already packed at outer edges; small plastic reserve |
| Thin-walled circular tube | $\pi r^2 t$ | $4 r^2 t$ | $4/\pi \approx 1.273$ | Most area near outer rim |
| Solid rectangle ($b \times h$) | $bh^2 / 6$ | $bh^2 / 4$ | $1.500$ | Exact $50\%$ moment reserve above first yield |
| Solid circle (diameter $d$) | $\pi d^3 / 32$ | $d^3 / 6$ | $16 / (3\pi) \approx 1.698$ | Area concentrated near neutral axis |
| Solid diamond (square on diagonal) | $\sqrt{2}\,a^3 / 12$ | $\sqrt{2}\,a^3 / 6$ | $2.000$ | Tiny corner yields early; huge inner core |

Notice the engineering trade-off: an I-beam is the most efficient shape for *elastic* stiffness per kilogram because its flanges sit far from the neutral axis, which means almost all of its material yields at the same time ($f \approx 1.14$). A solid circle or diamond has much more material loafing near the neutral axis at first yield, so it shows a larger shape factor ($f = 1.70$ to $2.00$).

> [!tip] Quick fact
> Memorize three benchmark shape factors: **I-beam** $f \approx 1.12\text{--}1.18$, **solid rectangle** $f = 1.50$ ($M_p = \frac{1}{4}bh^2 S_y$), and **solid circle** $f = 16/(3\pi) \approx 1.70$. For any unsymmetric section, always locate the equal-area PNA first rather than using the centroidal ENA.

### 3.3 Elastic unloading and residual stresses

If a rectangular beam is loaded all the way to $M_p = 1.5\,M_y$ and then the external load is removed completely, the unloading path is **linear elastic** (provided no reverse yielding occurs, which holds whenever $f \le 2$). Unloading subtracts an elastic stress distribution $\sigma_{\text{unload}}(y) = \frac{M_p y}{I} = 1.5\,S_y \frac{y}{h/2}$ from the uniform plastic stress $\pm S_y$:

$$\sigma_{\text{res}}(y) = \sigma_{\text{plastic}}(y) - \sigma_{\text{unload}}(y)$$

At the outer fiber ($y = +h/2$), $\sigma_{\text{res}} = +S_y - 1.5\,S_y = -0.5\,S_y$ (compression where there used to be tension!). Just above the neutral axis ($y = 0^+$), $\sigma_{\text{res}} = +S_y - 0 = +S_y$. These self-equilibrating **residual stresses** integrate to zero net force and zero net moment, yet they lock permanent curvature into the beam (springback is partial) and raise its elastic range on reloading in the same direction (a principle used in autofrettage of gun barrels and prestressing of springs).

![[cm-03-plastic-bending-residual.webp|480]]
*Figure 3. Progression of bending stress in an elastic-perfectly-plastic rectangular beam: (a) elastic limit $M_y$, (b) elastic-plastic core, (c) fully plastic moment $M_p = 1.5 M_y$, and (d) self-equilibrating residual stress after elastic unloading. (Computed from Hibbeler, Sec. 6.9.)*

> [!example] Worked Example 3: Asymmetric T-Beam Plastic Moment and Shape Factor
> An ASTM A36 steel T-beam ($S_y = 250\text{ MPa}$) has a top flange of width $b_f = 120\text{ mm}$ and thickness $t_f = 20\text{ mm}$, and a vertical web of width $b_w = 20\text{ mm}$ and height $h_w = 140\text{ mm}$ below the flange (total depth $H = 160\text{ mm}$). Determine (a) the elastic neutral axis (ENA), elastic section modulus $S_{\min}$, and yield moment $M_y$, and (b) the plastic neutral axis (PNA), plastic section modulus $Z$, plastic moment $M_p$, and shape factor $f$. *(Inelastic bending problem format after Hibbeler Sec. 6.9 and Gere & Goodno Ch. 5.)*
>
> **Basis:** Elastic-perfectly-plastic material with equal tensile and compressive yield strengths $S_y = 250\text{ MPa}$; vertical coordinate $y$ measured upward from the bottom of the web.
>
> **Step 1. Compute areas and locate the elastic neutral axis (ENA).**
> $$A_f = (120\text{ mm})(20\text{ mm}) = 2{,}400\text{ mm}^2, \qquad A_w = (20\text{ mm})(140\text{ mm}) = 2{,}800\text{ mm}^2$$
> $$A_{\text{tot}} = 2{,}400 + 2{,}800 = 5{,}200\text{ mm}^2$$
> Centroidal heights from bottom: $y_w = 70\text{ mm}$ and $y_f = 140 + 10 = 150\text{ mm}$.
> $$y_{\text{ENA}} = \frac{A_w y_w + A_f y_f}{A_{\text{tot}}} = \frac{(2{,}800)(70) + (2{,}400)(150)}{5{,}200} = \frac{556{,}000}{5{,}200} = 106.92\text{ mm}$$
> Extreme fiber distances: $c_{\text{bot}} = 106.92\text{ mm}$ and $c_{\text{top}} = 160 - 106.92 = 53.08\text{ mm}$. First yield occurs at the bottom of the web ($c_{\max} = 106.92\text{ mm}$).
>
> **Step 2. Compute $I$, $S_{\min}$, and elastic yield moment $M_y$.**
> $$I_w = \frac{(20)(140)^3}{12} + 2{,}800(70 - 106.923)^2 = 4.5733 \times 10^6 + 3.8173 \times 10^6 = 8.3906 \times 10^6\text{ mm}^4$$
> $$I_f = \frac{(120)(20)^3}{12} + 2{,}400(150 - 106.923)^2 = 0.0800 \times 10^6 + 4.4535 \times 10^6 = 4.5335 \times 10^6\text{ mm}^4$$
> $$I = 8.3906 \times 10^6 + 4.5335 \times 10^6 = 12.924 \times 10^6\text{ mm}^4$$
> $$S_{\min} = \frac{I}{c_{\max}} = \frac{12.924 \times 10^6\text{ mm}^4}{106.923\text{ mm}} = 120.87 \times 10^3\text{ mm}^3$$
> $$M_y = S_{\min} S_y = (120.87 \times 10^3\text{ mm}^3)(250\text{ N/mm}^2) = 30.22 \times 10^6\text{ N}\cdot\text{mm} = 30.22\text{ kN}\cdot\text{m}$$
>
> **Step 3. Locate the equal-area plastic neutral axis (PNA).**
> Half the total area is $A_{\text{tot}}/2 = 2{,}600\text{ mm}^2$. Since the web alone has $A_w = 2{,}800\text{ mm}^2 > 2{,}600\text{ mm}^2$, the PNA lies inside the web at height $y_{\text{PNA}}$ from the bottom:
> $$b_w y_{\text{PNA}} = 2{,}600\text{ mm}^2 \implies y_{\text{PNA}} = \frac{2{,}600\text{ mm}^2}{20\text{ mm}} = 130.0\text{ mm}$$
> Notice that the PNA sits $23.1\text{ mm}$ *above* the ENA ($10\text{ mm}$ below the flange-web junction).
>
> **Step 4. Compute plastic section modulus $Z$, plastic moment $M_p$, and shape factor $f$.**
> Sum the first moments of area ($A_i d_i$) about the PNA ($y = 130\text{ mm}$):
> - Lower web ($0$ to $130\text{ mm}$): $A_1 = 2{,}600\text{ mm}^2$, centroid at $65\text{ mm}$, lever arm $d_1 = 130 - 65 = 65\text{ mm}$.
> - Upper web strip ($130$ to $140\text{ mm}$): $A_2 = (20)(10) = 200\text{ mm}^2$, centroid at $135\text{ mm}$, lever arm $d_2 = 5\text{ mm}$.
> - Top flange ($140$ to $160\text{ mm}$): $A_3 = 2{,}400\text{ mm}^2$, centroid at $150\text{ mm}$, lever arm $d_3 = 20\text{ mm}$.
> $$Z = (2{,}600)(65) + (200)(5) + (2{,}400)(20) = 169{,}000 + 1{,}000 + 48{,}000 = 218.0 \times 10^3\text{ mm}^3$$
> $$M_p = Z S_y = (218.0 \times 10^3\text{ mm}^3)(250\text{ N/mm}^2) = 54.50 \times 10^6\text{ N}\cdot\text{mm} = 54.50\text{ kN}\cdot\text{m}$$
> $$f = \frac{Z}{S_{\min}} = \frac{218.0 \times 10^3}{120.87 \times 10^3} = 1.804$$
>
> > [!success] Answer
> > (a) $y_{\text{ENA}} = 106.9\text{ mm}$ from bottom, $S_{\min} = 120.9 \times 10^3\text{ mm}^3$, $M_y = 30.2\text{ kN}\cdot\text{m}$; (b) $y_{\text{PNA}} = 130.0\text{ mm}$ from bottom, $Z = 218.0 \times 10^3\text{ mm}^3$, $M_p = 54.5\text{ kN}\cdot\text{m}$, shape factor $f = 1.80$.

## 4. Plastic hinge limit analysis and collapse mechanisms

In a statically determinate beam (such as a simply supported beam), the moment a single cross section reaches $M_p$, that section rotates freely under constant resisting moment and the beam collapses immediately. In a **statically indeterminate** beam or portal frame (like the propped cantilever solved elastically in [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]]), the structure retains substantial reserve capacity. When the highest-moment support reaches $M_p$, it forms a **plastic hinge** that holds its resisting moment steady at $M_p$ while continuing to rotate. Any additional load is shunted into less-stressed parts of the span (**moment redistribution**) until enough plastic hinges form to turn the structure into a kinematic collapse mechanism.

### 4.1 Plastic hinges and degree of indeterminacy

A **plastic hinge** behaves like an ordinary friction pin, except that it resists rotation with a constant moment $M_p$ opposing the direction of hinge rotation. Every plastic hinge removes one degree of static indeterminacy. Therefore, for a structure with static indeterminacy $r$, forming a **complete collapse mechanism** requires:

$$n_h = r + 1$$

plastic hinges. For example:
- Simply supported beam ($r = 0$): $n_h = 1$ hinge (at maximum moment).
- Propped cantilever ($r = 1$): $n_h = 2$ hinges (at the fixed wall and inside the span).
- Fixed-fixed beam ($r = 2$): $n_h = 3$ hinges (at both fixed walls and inside the span).

In multi-span continuous beams or multi-bay frames, a single span can collapse locally as a **partial mechanism** with fewer than $r + 1$ hinges (for instance, 3 hinges in one interior span of a 4-span beam).

### 4.2 The three fundamental theorems of plastic limit analysis

Rather than tracking the messy elastic-plastic history of every fiber step by step, plastic limit analysis brackets or pinpoints the exact **collapse load** $P_c$ (or $w_c$) using three theorems proved by Drucker, Prager, and Greenberg (Neal, Ch. 2):

> [!info] Fundamental Theorems of Plastic Limit Analysis
> 1. **Lower-Bound (Static) Theorem:** Any load $P_s$ for which a bending moment diagram can be drawn that satisfies static equilibrium everywhere and never exceeds the plastic moment ($|M(x)| \le M_p$) is **less than or equal to** the true collapse load ($P_s \le P_c$).
> 2. **Upper-Bound (Kinematic) Theorem:** Any load $P_k$ computed by assuming a kinematically admissible collapse mechanism and equating external virtual work to internal plastic dissipation ($W_{\text{ext}} = W_{\text{int}} = \sum M_p |\theta_i|$) is **greater than or equal to** the true collapse load ($P_k \ge P_c$).
> 3. **Uniqueness Theorem:** If a load simultaneously satisfies **equilibrium**, **yield** ($|M(x)| \le M_p$ everywhere), and **mechanism** (enough hinges with $M = \pm M_p$ matching the hinge rotation sense), then $P_s = P_k = P_c$ is the exact collapse load.
>
> *(Neal, The Plastic Methods of Structural Analysis, 3rd ed., Ch. 2)*

Notice the engineering safety implication of the two bounds: guessing the wrong mechanism in the Upper-Bound (Virtual Work) method gives a load that is **too high (unconservative)**! That is why, when multiple mechanisms are possible (or when an interior hinge location $x$ is unknown under a distributed load), you must always take the **minimum** upper-bound load across all candidate mechanisms and hinge positions.

### 4.3 Virtual work (mechanism) method and standard collapse loads

To apply the Upper-Bound (Virtual Work) method:

1. Place candidate plastic hinges at peak-moment locations (fixed supports, concentrated loads, beam-column joints, or an unknown interior coordinate $x$ under distributed loads).
2. Assign a small virtual rotation $\theta$ to one rigid link and express all other link rotations and hinge relative rotations $|\theta_i|$ using small-angle geometry.
3. Compute external virtual work $W_{\text{ext}} = \sum P_j \Delta_j + \int w(x)\,\Delta(x)\,dx$ (for a uniform load $w$ over a triangular virtual displacement diagram of peak $\Delta$, $W_{\text{ext}} = w \cdot (\text{area of triangle}) = \frac{1}{2} w L \Delta$).
4. Equate $W_{\text{ext}} = \sum M_p |\theta_i|$ and solve for the collapse load. If hinge position $x$ is variable, minimize the load expression with respect to $x$ ($dw/dx = 0$).

| Beam and loading (constant $M_p$) | Hinges $n_h$ | Elastic first-yield load | Plastic collapse load | Reserve factor (for $f = 1.14$) |
| :--- | :---: | :---: | :---: | :---: |
| Simply supported, midspan $P$ | $1$ | $P_y = 4 M_y / L$ | $P_c = 4 M_p / L$ | $1.14$ (no redistribution) |
| Propped cantilever, midspan $P$ | $2$ | $P_y = \frac{16}{3} M_y / L = 5.33 M_y/L$ | $P_c = 6 M_p / L$ | $1.125 f = 1.28$ |
| Propped cantilever, uniform $w$ | $2$ | $w_y = 8 M_y / L^2$ | $w_c = (6 + 4\sqrt{2}) M_p / L^2 \approx 11.66 M_p / L^2$ | $1.457 f = 1.66$ |
| Fixed-fixed beam, midspan $P$ | $3$ | $P_y = 8 M_y / L$ | $P_c = 8 M_p / L$ | $1.14$ (symmetric moments) |
| Fixed-fixed beam, uniform $w$ | $3$ | $w_y = 12 M_y / L^2$ | $w_c = 16 M_p / L^2$ | $1.333 f = 1.52$ |

Look closely at the propped cantilever with midspan load $P$: in Worked Example 5 of [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]], you proved by Castigliano's theorem of least work that the elastic fixed-end moment is $|M_A| = \frac{3}{16}PL$ while the midspan moment is only $M_C = \frac{5}{32}PL$. Elastic design stops when $|M_A| = M_y$ ($P_y = \frac{16}{3}M_y/L$). In plastic collapse, hinge 1 forms at A and holds $M_p$ while the midspan moment climbs to $M_p$; the collapse load rises to $P_c = 6 M_p / L$.

![[cm-04-plastic-hinge-collapse.webp|480]]
*Figure 4. (a) Bending moment redistribution in a uniformly loaded propped cantilever from first yield ($w_y$) to plastic collapse ($w_c$). (b) Virtual-work collapse mechanisms comparing a 2-hinge propped cantilever and a 3-hinge fixed-fixed beam. (Computed from Neal, Ch. 2.)*

> [!tip] Quick fact
> In the propped cantilever under uniform load $w$, the interior plastic hinge does **not** form at midspan ($0.50L$). It forms at $x = (\sqrt{2} - 1)L = 0.414L$ from the roller support, giving $w_c = 11.66\,M_p / L^2$ (lower than the $12\,M_p / L^2$ unconservative upper bound obtained by guessing midspan).

> [!example] Worked Example 4: Propped Cantilever Collapse Under Uniform Load
> A propped cantilever steel I-beam of span $L = 6.0\text{ m}$ ($S = 400 \times 10^3\text{ mm}^3$, $Z = 456 \times 10^3\text{ mm}^3$, $S_y = 250\text{ MPa}$) carries a uniform downward load $w$ ($\text{kN/m}$). Fixed support A is at the left end and roller support B is at the right end. Find (a) $M_y$, $M_p$, and the elastic first-yield load $w_y$, (b) the exact location of the interior plastic hinge and the plastic collapse load $w_c$ by Virtual Work, and (c) the total reserve ratio $w_c / w_y$. *(Classic limit-analysis benchmark after Neal Ch. 2 and Horne Ch. 1.)*
>
> **Basis:** Elastic-perfectly-plastic beam of uniform section; ignore shear-moment interaction and local buckling; $x$ measured from roller support B toward fixed support A.
>
> **Step 1. Compute $M_y$, $M_p$, and elastic first-yield load $w_y$.**
> $$M_y = S S_y = (400 \times 10^3\text{ mm}^3)(250\text{ N/mm}^2) = 100.0\text{ kN}\cdot\text{m}$$
> $$M_p = Z S_y = (456 \times 10^3\text{ mm}^3)(250\text{ N/mm}^2) = 114.0\text{ kN}\cdot\text{m}$$
> For an elastic propped cantilever under uniform load $w$, the peak elastic moment occurs at fixed support A with $|M_A| = wL^2/8$:
> $$w_y = \frac{8 M_y}{L^2} = \frac{8(100.0\text{ kN}\cdot\text{m})}{(6.0\text{ m})^2} = 22.22\text{ kN/m}$$
>
> **Step 2. Set up the Virtual Work equation with an unknown interior hinge at distance $x$ from roller B.**
> The beam has $r = 1$, so collapse requires $n_h = 2$ hinges: one at fixed support A and one inside the span at distance $x$ from B (and $L - x$ from A). Give the interior hinge a downward virtual deflection $\Delta$:
> $$\theta_B = \frac{\Delta}{x}, \qquad \theta_A = \frac{\Delta}{L - x}, \qquad \theta_C = \theta_A + \theta_B = \frac{\Delta L}{x(L - x)}$$
> External virtual work (uniform load $w$ times the area of the triangular deflection diagram $\frac{1}{2}L\Delta$):
> $$W_{\text{ext}} = \frac{1}{2} w L \Delta$$
> Internal plastic work (hinges at A and C only; roller B is a real frictionless pin with zero moment):
> $$W_{\text{int}} = M_p \theta_A + M_p \theta_C = M_p \Delta \left(\frac{1}{L - x} + \frac{L}{x(L - x)}\right) = M_p \Delta \frac{L + x}{x(L - x)}$$
> Equating $W_{\text{ext}} = W_{\text{int}}$ and cancelling $\Delta$:
> $$w(x) = \frac{2 M_p (L + x)}{L x (L - x)}$$
>
> **Step 3. Minimize $w(x)$ with respect to $x$ to find the critical (minimum upper-bound) hinge location.**
> Setting $\frac{d}{dx}\left[\frac{L + x}{Lx - x^2}\right] = 0$:
> $$(Lx - x^2)(1) - (L + x)(L - 2x) = 0 \implies x^2 + 2Lx - L^2 = 0$$
> Taking the positive root inside $(0, L)$:
> $$x = (\sqrt{2} - 1)L = 0.4142(6.0\text{ m}) = 2.485\text{ m} \quad \text{(from roller B)}$$
>
> **Step 4. Evaluate collapse load $w_c$ and total reserve ratio.**
> Substituting $x = (\sqrt{2} - 1)L$ into $w(x)$ simplifies algebraically to:
> $$w_c = (6 + 4\sqrt{2})\frac{M_p}{L^2} = 11.6569 \frac{114.0\text{ kN}\cdot\text{m}}{(6.0\text{ m})^2} = 36.91\text{ kN/m}$$
> $$\frac{w_c}{w_y} = \frac{36.91\text{ kN/m}}{22.22\text{ kN/m}} = 1.661$$
> That $66.1\%$ reserve above first yield comes from two multiplicative effects: section plastification ($f = 1.14$) and structural moment redistribution ($11.657/8 = 1.457$).
>
> > [!success] Answer
> > (a) $M_y = 100.0\text{ kN}\cdot\text{m}$, $M_p = 114.0\text{ kN}\cdot\text{m}$, $w_y = 22.22\text{ kN/m}$; (b) interior hinge at $x = 2.49\text{ m}$ from roller B ($0.414L$), $w_c = 36.91\text{ kN/m}$; (c) reserve ratio $w_c/w_y = 1.66$ ($66\%$ above first yield).

## 5. Linear viscoelasticity: spring-dashpot models

Tighten a bolted flange joint onto a PTFE or rubber gasket to a specified clamping stress, and return a week later: the bolt preload has dropped noticeably even though no nut turned. Rest a heavy compressor on elastomeric isolation pads, and over months the pads sag lower than their initial elastic compression. Polymers, elastomers, composites, and asphalt exhibit **viscoelasticity**: they store part of the mechanical work elastically (like a spring) and dissipate part of it viscously through molecular chain sliding (like a fluid dashpot).

### 5.1 Creep compliance and stress relaxation modulus

Two standardized mechanical tests characterize linear viscoelastic materials (where doubling the stress doubles the strain at every instant $t$, known as **Boltzmann superposition**):

- **Creep test:** Apply a constant step stress $\sigma_0$ at $t = 0$ and record the growing strain $\varepsilon(t)$. The ratio is the **creep compliance**:
  $$J(t) = \frac{\varepsilon(t)}{\sigma_0}$$
- **Stress relaxation test:** Impose a constant step strain $\varepsilon_0$ at $t = 0$ and record the decaying stress $\sigma(t)$. The ratio is the **relaxation modulus**:
  $$E(t) = \frac{\sigma(t)}{\varepsilon_0}$$

Notice an important mathematical warning: for a linear elastic solid, $J = 1/E$, but for a viscoelastic material, **$J(t) \ne 1/E(t)$** at intermediate times $t$! They are reciprocals only in the instantaneous limit ($t = 0^+$) and the long-time equilibrium limit ($t \to \infty$), or in the Laplace transform domain ($s\bar{E}(s) \cdot s\bar{J}(s) = 1$).

### 5.2 Elementary building blocks and the four canonical models

Linear viscoelastic models assemble two ideal 1D elements:
- **Hookean spring:** $\sigma = E\varepsilon$ (instantaneous, fully recoverable deformation).
- **Newtonian dashpot:** $\sigma = \eta \dot{\varepsilon}$ (time-dependent, permanent viscous flow with viscosity $\eta$ in $\text{Pa}\cdot\text{s}$ or $\text{MPa}\cdot\text{h}$).

Combining springs and dashpots in series and parallel produces four standard models:

> [!info] Maxwell and Kelvin-Voigt Models
> **Maxwell model (spring $E$ and dashpot $\eta$ in series):** Both elements carry the same stress ($\sigma = \sigma_s = \sigma_d$) while strains add ($\dot{\varepsilon} = \dot{\varepsilon}_s + \dot{\varepsilon}_d$):
> $$\dot{\varepsilon} = \frac{\dot{\sigma}}{E} + \frac{\sigma}{\eta}$$
> - **Relaxation ($\dot{\varepsilon} = 0$):** $\sigma(t) = \sigma_0 e^{-t/\tau_R}$, where $\tau_R = \eta / E$ is the **relaxation time**.
> - **Creep ($\sigma = \sigma_0$):** $\varepsilon(t) = \frac{\sigma_0}{E} + \frac{\sigma_0}{\eta} t$ (instantaneous elastic jump plus unbounded linear flow; permanent set remains on unloading).
>
> **Kelvin-Voigt model (spring $E$ and dashpot $\eta$ in parallel):** Both elements share the same strain ($\varepsilon = \varepsilon_s = \varepsilon_d$) while stresses add ($\sigma = \sigma_s + \sigma_d$):
> $$\sigma = E\varepsilon + \eta\dot{\varepsilon}$$
> - **Creep ($\sigma = \sigma_0$):** $\varepsilon(t) = \frac{\sigma_0}{E}\left(1 - e^{-t/\tau_K}\right)$, where $\tau_K = \eta / E$ is the **retardation time**. Upon unloading at $t_1$, strain recovers exponentially back to zero.
> - **Limitation:** Cannot show instantaneous elastic strain or finite stress relaxation (a step strain requires an infinite initial impulse in the dashpot).
>
> *(Findley, Lai, & Onaran, Ch. 5; Dowling, Ch. 15, Sec. 15.6)*

Because neither two-element model captures a real solid polymer on its own, engineers use two higher-order models:

1. **Standard Linear Solid (SLS / Zener model, 3 elements):** Places a free spring $E_1$ in **series** with a Kelvin-Voigt unit ($E_2, \eta_2$). Under constant stress $\sigma_0$, it shows instantaneous elastic strain $\sigma_0/E_1$ *plus* bounded delayed viscoelastic creep that levels off at $\sigma_0(1/E_1 + 1/E_2)$:
   $$\varepsilon(t) = \sigma_0\left[\frac{1}{E_1} + \frac{1}{E_2}\left(1 - e^{-t/\tau_K}\right)\right], \qquad \tau_K = \frac{\eta_2}{E_2}$$
   Under constant strain $\varepsilon_0$, stress relaxes exponentially from $E_1 \varepsilon_0$ down to a non-zero equilibrium stress $E_\infty \varepsilon_0$ where $E_\infty = \frac{E_1 E_2}{E_1 + E_2}$.
2. **Burgers model (4 elements):** Places a Maxwell unit ($E_1, \eta_1$) in **series** with a Kelvin-Voigt unit ($E_2, \eta_2$). It captures all three physical regimes of creep simultaneously: instantaneous elastic jump ($\sigma_0/E_1$), delayed recoverable primary creep ($\frac{\sigma_0}{E_2}(1 - e^{-t/\tau_K})$), and steady permanent viscous flow ($\frac{\sigma_0}{\eta_1}t$).

| Model | Elements | Instantaneous elasticity? | Delayed creep & recovery? | Permanent flow? | Realistic relaxation? | Classification |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Maxwell | $E \text{--} \eta$ (series) | Yes | No (linear) | Yes | Yes (to $0$) | Viscoelastic fluid |
| Kelvin-Voigt | $E \parallel \eta$ (parallel) | No | Yes | No | No (impulse) | Viscoelastic solid |
| Standard Linear Solid (SLS) | $E_1 \text{--} (E_2 \parallel \eta_2)$ | Yes | Yes | No | Yes (to $E_\infty \varepsilon_0$) | Viscoelastic solid |
| Burgers | $(E_1 \text{--} \eta_1) \text{--} (E_2 \parallel \eta_2)$ | Yes | Yes | Yes | Yes (to $0$) | Viscoelastic fluid |

![[cm-05-viscoelastic-models.webp|480]]
*Figure 5. (a) Creep and recovery curves under a constant stress applied for $0 \le t \le 3\tau$ and removed at $t = 3\tau$. (b) Stress relaxation under constant strain for the Maxwell fluid and Standard Linear Solid (SLS). (Computed from Findley, Lai, & Onaran, Ch. 5.)*

> [!tip] Quick fact
> At one relaxation time ($t = \tau_R = \eta/E$), a Maxwell material retains $e^{-1} = 36.8\%$ of its initial stress (a $63.2\%$ drop). By $t = 5\tau_R$, over $99.3\%$ of the initial stress has relaxed away.

> [!example] Worked Example 5: Polymer Flange Gasket Relaxation and Creep
> A PTFE-filled polymer flange gasket is evaluated under two loading modes:
> (a) **Bolted flange (constant strain, Maxwell model):** With $E = 400\text{ MPa}$ and $\eta = 2.0 \times 10^5\text{ MPa}\cdot\text{h}$, the gasket is clamped to an initial compressive stress $\sigma_0 = 12.0\text{ MPa}$. Find the relaxation time $\tau_R$, the remaining clamping stress after $1{,}000\text{ h}$, and the time required for the preload to fall to half its initial value ($6.0\text{ MPa}$).
> (b) **Dead-weight mount (constant stress, SLS model):** Modeled as a spring $E_1 = 600\text{ MPa}$ in series with a Kelvin-Voigt unit ($E_2 = 400\text{ MPa}$, $\eta_2 = 1.0 \times 10^5\text{ MPa}\cdot\text{h}$), the polymer carries a constant compressive stress $\sigma_0 = 10.0\text{ MPa}$ for $500\text{ h}$, after which the load is removed. Find the strain at $t = 0^+$, at $t = 500\text{ h}$, immediately after unloading ($t = 500^+\text{ h}$), and the asymptotic creep strain if the load were held forever. *(Viscoelastic design problem after Dowling Ch. 15 and Findley et al. Ch. 5.)*
>
> **Basis:** Linear viscoelastic isothermal behavior; time in hours ($\text{h}$), modulus in $\text{MPa}$, viscosity in $\text{MPa}\cdot\text{h}$.
>
> **Step 1. Maxwell stress relaxation (Part a).**
> $$\tau_R = \frac{\eta}{E} = \frac{2.0 \times 10^5\text{ MPa}\cdot\text{h}}{400\text{ MPa}} = 500.0\text{ h}$$
> $$\sigma(1{,}000\text{ h}) = \sigma_0 e^{-t/\tau_R} = (12.0\text{ MPa}) e^{-1{,}000/500} = (12.0\text{ MPa}) e^{-2} = 1.624\text{ MPa}$$
> For $\sigma(t_{1/2}) = 0.5\sigma_0$:
> $$t_{1/2} = \tau_R \ln(2) = (500.0\text{ h})(0.69315) = 346.6\text{ h}$$
> Because the gasket loses $86.5\%$ of its clamping stress in $1{,}000\text{ h}$ (~42 days), bolted polymer joints require spring washers (Belleville springs) or periodic retorquing to maintain seal pressure.
>
> **Step 2. SLS creep and instantaneous recovery (Part b).**
> $$\tau_K = \frac{\eta_2}{E_2} = \frac{1.0 \times 10^5\text{ MPa}\cdot\text{h}}{400\text{ MPa}} = 250.0\text{ h}$$
> Instantaneous strain at $t = 0^+$ (only spring $E_1$ deflects; dashpot $\eta_2$ is rigid at $t = 0^+$):
> $$\varepsilon(0^+) = \frac{\sigma_0}{E_1} = \frac{10.0\text{ MPa}}{600\text{ MPa}} = 0.01667 \quad (1.667\%)$$
> Strain at $t = 500\text{ h}$ ($t/\tau_K = 2.0$):
> $$\varepsilon(500\text{ h}) = \frac{10.0}{600} + \frac{10.0}{400}\left(1 - e^{-500/250}\right) = 0.01667 + 0.02500(1 - 0.13534) = 0.03828 \quad (3.828\%)$$
> Immediately upon unloading at $t = 500^+\text{ h}$, spring $E_1$ rebounds instantaneously by $\sigma_0/E_1 = 0.01667$, leaving the delayed strain stored in the Kelvin-Voigt unit (which then decays exponentially toward zero):
> $$\varepsilon(500^+\text{ h}) = 0.03828 - 0.01667 = 0.02162 \quad (2.162\%)$$
> Asymptotic strain as $t \to \infty$ (dashpot carries zero stress once motion stops):
> $$\varepsilon(\infty) = 10.0\left(\frac{1}{600} + \frac{1}{400}\right) = 0.04167 \quad (4.167\%)$$
>
> > [!success] Answer
> > (a) $\tau_R = 500\text{ h}$, $\sigma(1{,}000\text{ h}) = 1.62\text{ MPa}$, $t_{1/2} = 347\text{ h}$; (b) $\varepsilon(0^+) = 1.67\%$, $\varepsilon(500\text{ h}) = 3.83\%$, $\varepsilon(500^+\text{ h}) = 2.16\%$, $\varepsilon(\infty) = 4.17\%$.

## 6. High-temperature metallic creep and life prediction

Inside a fossil-fired power plant, superheater boiler tubes carry steam at $540\text{--}600^\circ\text{C}$ under $15\text{--}25\text{ MPa}$ internal pressure for $100{,}000$ to $250{,}000$ operating hours, and gas-turbine first-stage blades spin at $850\text{--}1{,}000^\circ\text{C}$ under heavy centrifugal tension. At those temperatures, metals slowly stretch and eventually rupture even when the applied stress is **far below** the short-term room-temperature yield strength $S_y$. Unlike the linear viscoelasticity of polymers in Section 5, high-temperature metallic creep is **strongly nonlinear** in stress and exponentially sensitive to absolute temperature.

### 6.1 Homologous temperature and the three-stage creep curve

Atomic diffusion becomes fast enough to let dislocations climb past obstacles once a metal's operating temperature exceeds roughly $35\%$ to $40\%$ of its absolute melting temperature $T_m$. This threshold is measured by the **homologous temperature**:

$$T_H = \frac{T}{T_m} \qquad (\text{both } T \text{ and } T_m \text{ in Kelvin or Rankine, never } ^\circ\text{C})$$

For carbon and low-alloy steels ($T_m \approx 1{,}800\text{ K}$), $T_H = 0.40$ corresponds to $720\text{ K} \approx 447^\circ\text{C}$ (in practice, ASME BPVC Section II Part D transitions to time-dependent creep allowable stresses around $370\text{--}425^\circ\text{C}$ for carbon and Cr-Mo steels). For aluminum alloys ($T_m \approx 933\text{ K}$), creep begins near $100^\circ\text{C}$; for lead ($T_m = 600\text{ K}$), room temperature ($293\text{ K}$) is already $T_H = 0.49$, so lead creeps under its own weight at room temperature!

Under constant uniaxial stress $\sigma$ and constant temperature $T > 0.4 T_m$, a metal exhibits an instantaneous elastic-plastic strain $\varepsilon_0$ followed by three distinct creep stages:

1. **Stage I (Primary / transient creep):** Strain rate $\dot{\varepsilon}$ starts high and decreases over time because **strain hardening** (dislocation tangling) outpaces thermal recovery.
2. **Stage II (Secondary / steady-state creep):** Strain hardening and thermally activated **recovery** (dislocation climb) reach a dynamic balance and hold a constant minimum creep rate $\dot{\varepsilon}_s$. This stage occupies most of a component's useful engineering life and governs design.
3. **Stage III (Tertiary creep):** Internal **grain-boundary cavitation** (microvoids coalescing along grain boundaries) and geometric necking shrink the load-bearing cross section, raising true stress and causing $\dot{\varepsilon}$ to accelerate until **creep rupture** at time $t_r$.

> [!tip] Quick fact
> Always compute homologous temperature $T_H = T/T_m$ in **absolute temperature** ($\text{K}$ or $^\circ\text{R}$). Metals enter the creep regime above $T_H \approx 0.40$; for steels ($T_m \approx 1{,}800\text{ K}$), creep governs design above roughly $400\text{--}450^\circ\text{C}$.

### 6.2 Norton power law, Monkman-Grant, and Larson-Miller extrapolation

During Stage II (steady-state creep), the dependence of steady-state strain rate $\dot{\varepsilon}_s$ on applied stress $\sigma$ and absolute temperature $T$ follows the **Norton-Bailey (power-law) creep equation**:

$$\dot{\varepsilon}_s = A \sigma^n \exp\left(-\frac{Q_c}{R T}\right)$$

where $A$ is a material constant, $n$ is the **Norton stress exponent** (typically $n = 3$ to $8$ for dislocation-climb creep in engineering alloys, and $n = 1$ for low-stress diffusional Coble or Nabarro-Herring creep), $Q_c$ is the creep activation energy ($\text{J/mol}$, close to the activation energy for self-diffusion), and $R = 8.314\text{ J/(mol}\cdot\text{K)}$ is the universal gas constant. At constant temperature, this simplifies to $\dot{\varepsilon}_s = B \sigma^n$. Because $n$ is typically $4$ to $7$, even a $25\%$ stress increase multiplies the creep rate by $1.25^5 \approx 3.05$!

Two empirical relations connect steady-state creep rate and accelerated lab tests to decades-long plant life:

> [!info] Monkman-Grant Relation and Larson-Miller Parameter (LMP)
> **Monkman-Grant relation:** For many metals, the product of steady-state creep rate $\dot{\varepsilon}_s$ and rupture time $t_r$ is nearly constant across temperatures and stresses:
> $$\dot{\varepsilon}_s^{\,m} t_r = C_{\text{MG}} \qquad (\text{typically } m \approx 1)$$
>
> **Larson-Miller Parameter ($P_{\text{LM}}$):** Because engineers cannot wait $100{,}000\text{ h}$ ($11.4\text{ years}$) to test a new boiler alloy, they run short-term tests ($100\text{--}1{,}000\text{ h}$) at higher temperature and collapse all rupture data for a given stress $\sigma$ onto a single **master curve** using:
> $$P_{\text{LM}} = T \left(C + \log_{10} t_r\right)$$
> where $T$ is **absolute temperature** ($\text{K}$ or $^\circ\text{R}$), $t_r$ is rupture time in **hours**, and $C$ is a material constant (commonly $C = 20$ for ferritic steels, austenitic stainless steels, and nickel-base superalloys when $t_r$ is in hours). At a fixed applied stress $\sigma$, $P_{\text{LM}}$ stays constant, so two temperature-life states $(T_1, t_{r1})$ and $(T_2, t_{r2})$ satisfy:
> $$T_1 (C + \log_{10} t_{r1}) = T_2 (C + \log_{10} t_{r2})$$
>
> *(Dowling, Mechanical Behavior of Materials, 4th ed., Ch. 15, Sec. 15.3; Callister & Rethwisch, Ch. 8)*

![[cm-06-metallic-creep-lmp.webp|480]]
*Figure 6. (a) Three-stage metallic creep curve showing Stages I, II, and III, steady-state slope $\dot{\varepsilon}_s$, and rupture time $t_r$ at two stress/temperature levels. (b) Larson-Miller master curve for 2.25Cr-1Mo ferritic steel ($C = 20$) illustrating the Worked Example 6 extrapolation from a $500\text{ h}$ lab test at $650^\circ\text{C}$ to $36{,}425\text{ h}$ at $580^\circ\text{C}$. (Computed from Dowling, Ch. 15.)*

> [!tip] Quick fact
> In the Larson-Miller equation $P_{\text{LM}} = T(C + \log_{10} t_r)$, **never** plug $T$ in $^\circ\text{C}$ or $^\circ\text{F}$ and **never** use $\ln$ instead of $\log_{10}$ when $C = 20$! A mere $+20^\circ\text{C}$ overheat on a boiler superheater tube typically cuts creep-rupture life by a factor of $3$ to $4$.

> [!example] Worked Example 6: Superheater Boiler Tube Creep Rate and Larson-Miller Life
> A $2.25\text{Cr--}1\text{Mo}$ (ASTM A213 T22) ferritic alloy steel superheater tube operates in the steady-state creep regime.
> (a) **Norton stress sensitivity:** At $550^\circ\text{C}$, the alloy has a Norton stress exponent $n = 5.0$ and a measured steady-state creep rate $\dot{\varepsilon}_{s1} = 2.0 \times 10^{-7}\text{ h}^{-1}$ at hoop stress $\sigma_1 = 80\text{ MPa}$. If a pressure surge raises the operating stress to $\sigma_2 = 100\text{ MPa}$ at the same temperature, find the new steady-state creep rate $\dot{\varepsilon}_{s2}$ and the total secondary creep strain accumulated over $10{,}000\text{ h}$.
> (b) **Larson-Miller extrapolation:** Under a constant stress of $90\text{ MPa}$, an accelerated laboratory specimen ruptures in $t_{r1} = 500\text{ h}$ at $T_1 = 650^\circ\text{C}$. Using $C = 20$, predict the rupture life $t_{r2}$ at the normal design temperature $T_2 = 580^\circ\text{C}$, and calculate how much life drops if fireside fouling causes the tube metal temperature to overheat by $20^\circ\text{C}$ to $T_3 = 600^\circ\text{C}$. *(Power-plant creep-life problem after Dowling Ch. 15 and Callister Ch. 8.)*
>
> **Basis:** Isothermal power-law creep $\dot{\varepsilon}_s = B\sigma^n$ for Part (a); constant Larson-Miller parameter $P_{\text{LM}} = T(20 + \log_{10} t_r)$ at $\sigma = 90\text{ MPa}$ with $T$ in Kelvin ($\text{K} = {}^\circ\text{C} + 273.15$) and $t_r$ in hours for Part (b).
>
> **Step 1. Apply the Norton power-law ratio (Part a).**
> $$\frac{\dot{\varepsilon}_{s2}}{\dot{\varepsilon}_{s1}} = \left(\frac{\sigma_2}{\sigma_1}\right)^n = \left(\frac{100\text{ MPa}}{80\text{ MPa}}\right)^{5.0} = (1.25)^5 = 3.0518$$
> $$\dot{\varepsilon}_{s2} = 3.0518 (2.0 \times 10^{-7}\text{ h}^{-1}) = 6.104 \times 10^{-7}\text{ h}^{-1}$$
> $$\varepsilon_{\text{creep}}(10{,}000\text{ h}) = \dot{\varepsilon}_{s2} \cdot t = (6.104 \times 10^{-7}\text{ h}^{-1})(10{,}000\text{ h}) = 0.00610 \quad (0.61\%)$$
> A $25\%$ increase in stress more than tripled the creep rate.
>
> **Step 2. Compute $P_{\text{LM}}$ from the accelerated test (Part b).**
> $$T_1 = 650 + 273.15 = 923.15\text{ K}$$
> $$P_{\text{LM}} = T_1 (C + \log_{10} t_{r1}) = (923.15\text{ K})(20 + \log_{10} 500) = 923.15(20 + 2.69897) = 20{,}954.6\text{ K}$$
>
> **Step 3. Extrapolate rupture life to $580^\circ\text{C}$ ($T_2 = 853.15\text{ K}$).**
> $$\log_{10} t_{r2} = \frac{P_{\text{LM}}}{T_2} - C = \frac{20{,}954.6\text{ K}}{853.15\text{ K}} - 20 = 24.5614 - 20 = 4.5614$$
> $$t_{r2} = 10^{4.5614} = 36{,}425\text{ h} \approx 4.16\text{ years}$$
>
> **Step 4. Evaluate sensitivity to a $+20^\circ\text{C}$ overheat ($T_3 = 600^\circ\text{C} = 873.15\text{ K}$).**
> $$\log_{10} t_{r3} = \frac{20{,}954.6\text{ K}}{873.15\text{ K}} - 20 = 23.9988 - 20 = 3.9988$$
> $$t_{r3} = 10^{3.9988} = 9{,}972\text{ h} \approx 1.14\text{ years}$$
> $$\frac{t_{r2}}{t_{r3}} = \frac{36{,}425\text{ h}}{9{,}972\text{ h}} = 3.65$$
> Raising the tube metal temperature by just $20^\circ\text{C}$ slashes remaining creep-rupture life by $73\%$ (a factor of $3.65$).
>
> > [!success] Answer
> > (a) $\dot{\varepsilon}_{s2} = 6.10 \times 10^{-7}\text{ h}^{-1}$, $\varepsilon(10{,}000\text{ h}) = 0.61\%$; (b) $t_r(580^\circ\text{C}) = 36{,}425\text{ h}$ ($4.16\text{ yr}$), dropping to $t_r(600^\circ\text{C}) = 9{,}972\text{ h}$ ($1.14\text{ yr}$), a $3.65\times$ reduction in life.

## Self-checks

> [!question]- 1. Why does Hertzian contact yielding begin beneath the surface ($z \approx 0.48a$ for spheres, $z \approx 0.786b$ for cylinders) instead of right at the surface where compressive pressure $p_0$ is largest?
>
> > [!success]- Answer
> > At the surface center ($z = 0$), lateral confinement makes all three principal stresses strongly compressive ($\sigma_z = -p_0$, $\sigma_r = \sigma_\theta = -0.80\,p_0$ for spherical contact at $\nu = 0.30$). That near-hydrostatic state produces a small principal stress difference and low shear stress ($\tau_{\max} = 0.10\,p_0$). Deeper down, lateral stresses decay faster than $\sigma_z$, widening the difference $|\sigma_1 - \sigma_3|$ until $\tau_{\max}$ peaks beneath the surface.

> [!question]- 2. A spherical ball bearing has a Hertzian stress factor of safety $N = 1.25$ against subsurface yielding. By what factor can the normal load $F$ increase before subsurface yielding starts?
>
> > [!success]- Answer
> > Because $p_0 \propto F^{1/3}$ in spherical contact, the load scales as the cube of the stress ratio: $F_y / F = N^3 = (1.25)^3 = 1.95$. (For parallel-cylinder line contact, where $p_0 \propto F^{1/2}$, the load factor would be $N^2 = 1.56$.)

> [!question]- 3. When a steel ball presses inside a concave steel bearing raceway groove, is the reduced radius $R^*$ larger or smaller than the ball radius $R_1$? How does that affect $p_0$?
>
> > [!success]- Answer
> > Because the concave groove has a **negative** radius $R_2$ (with $|R_2| > R_1$), $\frac{1}{R^*} = \frac{1}{R_1} - \frac{1}{|R_2|} < \frac{1}{R_1}$, so **$R^*$ is larger** than $R_1$. A larger $R^*$ widens the contact patch $a$ and lowers peak contact pressure $p_0$ (which is why ball bearing races are machined with conforming grooves slightly larger than the ball radius).

> [!question]- 4. Why does the plastic neutral axis (PNA) of a T-beam not coincide with its elastic centroidal axis (ENA)?
>
> > [!success]- Answer
> > Elastic equilibrium $\int y\,dA = 0$ locates the centroid (equal first moments of area), whereas fully plastic equilibrium $\int_{A_T} S_y\,dA = \int_{A_C} S_y\,dA$ requires **equal areas** ($A_T = A_C = A/2$). Whenever a section is unsymmetric about its horizontal axis, the equal-area line shifts toward the wider flange.

> [!question]- 5. If you guess a collapse mechanism with a wrong interior hinge location in the Upper-Bound (Virtual Work) method, is your calculated collapse load safe (conservative) or unsafe (unconservative)?
>
> > [!success]- Answer
> > It is **unsafe (unconservative)** because every kinematically admissible mechanism gives an upper bound $P_k \ge P_c$. For example, guessing midspan ($x = 0.5L$) on a uniformly loaded propped cantilever yields $w = 12 M_p/L^2$, which overpredicts the true collapse load $11.66 M_p/L^2$ at $x = 0.414L$.

> [!question]- 6. Which linear viscoelastic model (Maxwell or Kelvin-Voigt) can model stress relaxation of a bolted polymer gasket, and which can model bounded creep with full recovery?
>
> > [!success]- Answer
> > The **Maxwell model** (series) models exponential stress relaxation $\sigma(t) = \sigma_0 e^{-t/\tau_R}$, whereas the **Kelvin-Voigt model** (parallel) models bounded creep and exponential recovery $\varepsilon(t) = \frac{\sigma_0}{E}(1 - e^{-t/\tau_K})$. A real solid polymer that shows both instantaneous elasticity and bounded creep/relaxation requires at least the 3-element **Standard Linear Solid (SLS)**.

> [!question]- 7. A student applies the Larson-Miller Parameter ($C = 20$) to compare a $600^\circ\text{C}$ lab test with a $500^\circ\text{C}$ plant pipe by plugging $T_1 = 600$ and $T_2 = 500$ directly. What goes wrong?
>
> > [!success]- Answer
> > Larson-Miller comes from the Arrhenius factor $\exp(-Q_c/(RT))$, which strictly requires **absolute temperature** ($\text{K}$ or $^\circ\text{R}$). Plugging Celsius ($600/500 = 1.20$ instead of $873.15/773.15 = 1.129$) massively exaggerates the temperature ratio and overpredicts rupture life by more than an order of magnitude.

## Board-Exam Solving Guide (Under 3 Minutes)

### Family A: Hertzian Contact Stresses (Point vs. Line)

- **Spot it:** Keywords like *ball on flat plate*, *two spheres in contact*, *cylindrical roller*, *gear teeth at pitch point*, *contact radius $a$ or half-width $b$*, or *subsurface maximum shear stress*.
- **3-Minute Steps:**
  1. Keep all inputs in **$\text{N}$ and $\text{mm}$** so $E$ is in $\text{MPa}$ ($\text{N/mm}^2$), $a$ or $b$ comes out in $\text{mm}$, and $p_0$ comes out directly in $\text{MPa}$.
  2. Compute $E^* = \left(\frac{1-\nu_1^2}{E_1} + \frac{1-\nu_2^2}{E_2}\right)^{-1}$ (for identical materials, $E^* = \frac{E}{2(1-\nu^2)}$) and $R^* = \left(\frac{1}{R_1} + \frac{1}{R_2}\right)^{-1}$ (flat $\Rightarrow 1/R_2 = 0$; concave $\Rightarrow R_2 < 0$).
  3. **Sphere (point):** $a = (3FR^*/(4E^*))^{1/3}$, $p_0 = 3F/(2\pi a^2)$, $\tau_{\max} = 0.310\,p_0$ at $z = 0.481a$ ($\nu = 0.30$).
  4. **Cylinder (line):** $b = \sqrt{4FR^*/(\pi L E^*)}$, $p_0 = 2F/(\pi b L)$, $\tau_{\max} = 0.300\,p_0$ at $z = 0.786b$ ($\nu = 0.30$).
- **Traps & conventions:** Never plug diameters $d_1, d_2$ into formulas written for radii $R_1, R_2$; never treat a concave raceway radius as positive; remember load safety factor is $N^3$ (sphere) or $N^2$ (cylinder), not $N$.
- **Sanity check:** Steel bearing/gear contact widths are tiny ($a, b \sim 0.1\text{--}1.0\text{ mm}$) while peak pressures $p_0$ routinely hit $500\text{--}3{,}000\text{ MPa}$.

### Family B: Plastic Moment, Shape Factor, and Collapse Loads

- **Spot it:** Keywords like *plastic moment $M_p$*, *plastic section modulus $Z$*, *shape factor $f$*, *plastic neutral axis*, *residual stress*, *plastic hinge*, or *collapse load $P_c$ / $w_c$*.
- **3-Minute Steps:**
  1. For a **section problem**: check symmetry. If symmetric, PNA = centroid. If unsymmetric (T-beam), set $A_{\text{below}} = A_{\text{tot}}/2$ to locate the PNA, then compute $Z = \sum A_i d_i$ about the PNA and $M_p = Z S_y$.
  2. For a **beam collapse problem**: count static indeterminacy $r$ to find needed hinges ($n_h = r + 1$), sketch the kinked deflection triangle, write relative hinge rotations $|\theta_i|$ in terms of $\Delta$, and equate $W_{\text{ext}} = \sum M_p |\theta_i|$.
  3. If a distributed load $w$ acts on an asymmetric span (propped cantilever), keep interior hinge coordinate $x$ symbolic and minimize $w(x)$ ($dw/dx = 0$).
- **Traps & conventions:** Do not include internal plastic work at a real pin/roller support ($M = 0$ there); do not confuse $S$ (elastic) with $Z$ (plastic); always verify $f > 1.0$.
- **Sanity check:** Shape factor $f$ must lie above $1.0$ ($1.14$ I-beam, $1.50$ rectangle, $1.70$ circle, $1.8$ T-beam), and $w_c$ for a propped cantilever ($11.66 M_p/L^2$) must sit strictly between simply supported ($8 M_p/L^2$) and fixed-fixed ($16 M_p/L^2$).

### Family C: Viscoelastic Models and Metallic Creep

- **Spot it:** Keywords like *Maxwell*, *Kelvin-Voigt*, *Standard Linear Solid*, *relaxation time $\tau_R$*, *steady-state creep rate*, *Norton power law*, or *Larson-Miller Parameter*.
- **3-Minute Steps:**
  1. **Polymer / viscoelastic:** Compute $\tau = \eta / E$ (match time units of $\eta$ and $t$!). Use $\sigma(t) = \sigma_0 e^{-t/\tau_R}$ for Maxwell relaxation, $\varepsilon(t) = \frac{\sigma_0}{E}(1 - e^{-t/\tau_K})$ for Kelvin-Voigt creep, and add $\sigma_0/E_1$ for SLS instantaneous strain.
  2. **Metallic Norton ratio (constant $T$):** Use $\dot{\varepsilon}_{s2}/\dot{\varepsilon}_{s1} = (\sigma_2/\sigma_1)^n$, then multiply by time $t$ for secondary creep strain $\varepsilon = \dot{\varepsilon}_s t$.
  3. **Larson-Miller:** Convert every temperature to **Kelvin** ($T = {}^\circ\text{C} + 273.15$), compute $P_{\text{LM}} = T_1(C + \log_{10} t_{r1})$, then solve $\log_{10} t_{r2} = P_{\text{LM}}/T_2 - C$ and raise $10^{\log_{10} t_{r2}}$.
- **Traps & conventions:** Never plug $^\circ\text{C}$ into $T_H = T/T_m$ or $P_{\text{LM}}$; never use natural log $\ln$ in Larson-Miller when $C = 20$ is specified for base-10 $\log_{10}$.
- **Sanity check:** Lowering operating temperature at constant stress must *increase* rupture time $t_r$ exponentially (roughly $3\text{--}4\times$ per $20^\circ\text{C}$ drop in steels).

## Appendix A. Formula sheet

| Quantity | Formula | Validity / Notes |
| :--- | :--- | :--- |
| Reduced modulus $E^*$ | $\dfrac{1}{E^*} = \dfrac{1 - \nu_1^2}{E_1} + \dfrac{1 - \nu_2^2}{E_2}$ | Same material: $E^* = \dfrac{E}{2(1-\nu^2)}$ |
| Reduced radius $R^*$ | $\dfrac{1}{R^*} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$ | Convex $>0$; flat $\infty$; concave $<0$ |
| Hertz sphere contact | $a = \left(\dfrac{3 F R^*}{4 E^*}\right)^{1/3}, \quad p_0 = \dfrac{3F}{2\pi a^2}, \quad \delta = \dfrac{a^2}{R^*}$ | $p_{\text{avg}} = \frac{2}{3}p_0$; $p_0 \propto F^{1/3}$ |
| Sphere subsurface peak ($\nu=0.30$) | $\tau_{\max} = 0.310\,p_0, \quad \sigma_{\text{vm}} = 0.620\,p_0 \text{ at } z = 0.481a$ | Yield onset at $p_0 = 1.613\,S_y$ (Tresca = von Mises) |
| Hertz cylinder contact | $b = \sqrt{\dfrac{4 F R^*}{\pi L E^*}}, \quad p_0 = \dfrac{2F}{\pi b L} = \sqrt{\dfrac{F E^*}{\pi L R^*}}$ | $p_{\text{avg}} = \frac{\pi}{4}p_0$; $p_0 \propto F^{1/2}$ |
| Cylinder subsurface peak ($\nu=0.30$) | $\tau_{\max} = 0.300\,p_0 \text{ at } z = 0.786b; \quad \sigma_{\text{vm}} = 0.558\,p_0 \text{ at } z = 0.704b$ | Plane strain; Tresca $1.665 S_y$, von Mises $1.794 S_y$ |
| Plastic moment & shape factor | $M_p = Z S_y, \quad Z = \sum A_i d_i \text{ (about PNA)}, \quad f = \dfrac{M_p}{M_y} = \dfrac{Z}{S}$ | PNA divides area in half ($A_T = A_C = A/2$) |
| Residual bending stress | $\sigma_{\text{res}}(y) = \sigma_{\text{plastic}}(y) - \dfrac{M_p y}{I}$ | Elastic unloading valid for $f \le 2$ |
| Virtual work (Upper Bound) | $W_{\text{ext}} = \sum P_j \Delta_j + \int w\Delta\,dx = \sum M_p |\theta_i|$ | Requires $n_h = r + 1$ hinges for complete mechanism |
| Maxwell model (series) | $\dot{\varepsilon} = \dfrac{\dot{\sigma}}{E} + \dfrac{\sigma}{\eta}; \quad \sigma(t) = \sigma_0 e^{-t/\tau_R}, \quad \tau_R = \dfrac{\eta}{E}$ | Viscoelastic fluid; models stress relaxation |
| Kelvin-Voigt model (parallel) | $\sigma = E\varepsilon + \eta\dot{\varepsilon}; \quad \varepsilon(t) = \dfrac{\sigma_0}{E}\left(1 - e^{-t/\tau_K}\right), \quad \tau_K = \dfrac{\eta}{E}$ | Viscoelastic solid; bounded creep & recovery |
| Standard Linear Solid (SLS) | $\varepsilon(t) = \sigma_0\left[\dfrac{1}{E_1} + \dfrac{1}{E_2}\left(1 - e^{-t/\tau_K}\right)\right]$ | $E_1$ in series with $(E_2 \parallel \eta_2)$ |
| Homologous temperature | $T_H = \dfrac{T}{T_m}$ | Absolute temperature ($\text{K}$ or $^\circ\text{R}$); creep for $T_H > 0.4$ |
| Norton power-law creep | $\dot{\varepsilon}_s = A \sigma^n \exp\left(-\dfrac{Q_c}{RT}\right)$ | Stage II steady-state; $R = 8.314\text{ J/(mol}\cdot\text{K)}$ |
| Larson-Miller Parameter | $P_{\text{LM}} = T\left(C + \log_{10} t_r\right)$ | $T$ in $\text{K}$ (or $^\circ\text{R}$), $t_r$ in $\text{h}$, $C \approx 20$ for steels |

## Appendix B. Board traps

1. **Plugging diameters instead of radii into Hertz formulas.** Equations written with $R^*$ require radii $R_1 = d_1/2$ and $R_2 = d_2/2$. Using diameters directly inflates $a$ by $2^{1/3}$ ($26\%$) and underpredicts $p_0$ by $37\%$.
2. **Using a positive radius for a concave raceway or internal gear.** A concave mating surface wraps around the ball or roller, reducing relative curvature; its radius $R_2$ must enter $1/R^* = 1/R_1 + 1/R_2$ as a **negative** number.
3. **Treating Hertz contact stress factor of safety as linear in load.** Because $p_0 \propto F^{1/3}$ (sphere) and $p_0 \propto F^{1/2}$ (cylinder), the load factor of safety is $N^3$ for spherical contact and $N^2$ for line contact.
4. **Checking surface compression $\sigma_z = -p_0$ against $S_y$ directly.** Surface hydrostatic confinement prevents yielding at $p_0 = S_y$; yielding actually starts beneath the surface when $p_0 \approx 1.61\,S_y$ (spheres) or $1.67\text{--}1.79\,S_y$ (cylinders, $\nu = 0.30$).
5. **Assuming PNA equals ENA on unsymmetric sections.** On T-beams and angles, the plastic neutral axis is the **equal-area axis** ($A_T = A_C$), not the centroid. Using the centroid produces unbalanced tension and compression forces.
6. **Adding internal work $M_p \theta$ at a real pin or roller support.** A real pin or roller carries zero bending moment; only fixed supports, continuous interior supports, and yielded span sections form plastic hinges.
7. **Assuming the interior hinge of a uniformly loaded propped cantilever sits at midspan.** Midspan ($0.50L$) gives an unconservative upper bound ($12 M_p/L^2$); the true minimum is at $0.414L$ from the roller ($11.66 M_p/L^2$).
8. **Assuming $J(t) = 1/E(t)$ for viscoelastic materials.** Creep compliance and relaxation modulus are reciprocals only at $t = 0^+$ and $t \to \infty$, never at arbitrary finite times $t$.
9. **Using Kelvin-Voigt for stress relaxation or Maxwell for bounded creep.** Maxwell relaxes stress cleanly to zero but creeps forever; Kelvin-Voigt creeps to a finite bound but cannot relax a step strain.
10. **Mismatching viscosity time units.** Viscosity $\eta$ is often given in $\text{Pa}\cdot\text{s}$ while service time $t$ is in hours ($\text{h}$). Always convert $\eta$ and $t$ to the same time unit before computing $t/\tau$.
11. **Plugging $^\circ\text{C}$ instead of Kelvin into $T_H$ or Larson-Miller.** Both homologous temperature and Larson-Miller require absolute temperature ($\text{K} = {}^\circ\text{C} + 273.15$ or $^\circ\text{R} = {}^\circ\text{F} + 459.67$).
12. **Using natural logarithm $\ln$ in Larson-Miller with $C = 20$.** The standard constant $C = 20$ is calibrated strictly for base-10 logarithm $\log_{10}(t_r)$ with $t_r$ in hours.

## Appendix C. Source index

### Reference texts

| Source | Chapters / Sections Used | Pack Sections |
| :--- | :--- | :--- |
| K. L. Johnson, *Contact Mechanics* (Cambridge, 1985) | Ch. 4 (Normal Contact of Elastic Solids, pp. 84-106), Ch. 7 (Sliding Friction) | Sections 1 and 2 |
| R. G. Budynas & J. K. Nisbett, *Shigley's Mechanical Engineering Design* (11th ed.) | Ch. 3, Sec. 3-19 (Contact Stresses: Spherical and Cylindrical) | Sections 1 and 2 |
| A. P. Boresi & R. J. Schmidt, *Advanced Mechanics of Materials* (6th ed.) | Ch. 17 (Contact Stresses and Subsurface Yielding) | Sections 1 and 2 |
| R. C. Hibbeler, *Mechanics of Materials* (10th ed.) | Ch. 6, Sec. 6.9 (Inelastic Bending, Shape Factor, Residual Stress) | Section 3 |
| B. G. Neal, *The Plastic Methods of Structural Analysis* (3rd ed.) | Ch. 1-2 (Plastic Hinges, Limit Theorems, Virtual Work Mechanisms) | Section 4 |
| W. N. Findley, J. S. Lai, & K. Onaran, *Creep and Relaxation of Nonlinear Viscoelastic Materials* | Ch. 5 (Linear Viscoelastic Models: Maxwell, Kelvin-Voigt, SLS, Burgers) | Section 5 |
| N. E. Dowling, *Mechanical Behavior of Materials* (4th ed.) | Ch. 15 (Creep of Materials: Norton Law, Monkman-Grant, LMP, Viscoelasticity) | Sections 5 and 6 |
| W. D. Callister & D. G. Rethwisch, *Materials Science and Engineering* (10th ed.) | Ch. 8 (Creep Stages, Temperature/Stress Effects, Larson-Miller) | Section 6 |

### Figures in this pack

| Figure | File | Covers |
| :--- | :--- | :--- |
| Figure 1 | `cm-01-hertz-sphere-subsurface.webp` | Hertzian spherical contact geometry, semi-ellipsoidal pressure $p(r)$, and subsurface stress profiles ($\nu = 0.30$) |
| Figure 2 | `cm-02-hertz-cylinder-subsurface.webp` | Parallel-cylinder line contact geometry and plane-strain subsurface stresses showing Tresca vs. von Mises peaks ($\nu = 0.30$) |
| Figure 3 | `cm-03-plastic-bending-residual.webp` | Elastic-to-plastic bending progression ($M_y \to M_p$) and self-equilibrating residual stress after unloading (rectangle) |
| Figure 4 | `cm-04-plastic-hinge-collapse.webp` | Moment redistribution in a uniformly loaded propped cantilever (WE4) and 2-hinge vs. 3-hinge virtual-work collapse mechanisms |
| Figure 5 | `cm-05-viscoelastic-models.webp` | Creep and recovery curves (Maxwell, Kelvin-Voigt, SLS, Burgers) and stress relaxation curves (Maxwell vs. SLS) |
| Figure 6 | `cm-06-metallic-creep-lmp.webp` | Three-stage metallic creep curve ($T > 0.4 T_m$) and Larson-Miller master curve for 2.25Cr-1Mo steel (WE6) |
