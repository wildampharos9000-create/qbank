---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Non-Euclidean geometry and projective transformations"
subtopic: ["Elliptic and spherical geometry", "Hyperbolic geometry and models", "Projective geometry and homogeneous coordinates", "Perspective projection and homographies"]
board-subject: MESL
status: unread
sources:
  - "Greenberg, Euclidean and Non-Euclidean Geometries: Development and History (4th ed., W. H. Freeman, 2008)"
  - "Coxeter, Non-Euclidean Geometry (6th ed., Mathematical Association of America, 1998)"
  - "Hartley & Zisserman, Multiple View Geometry in Computer Vision (2nd ed., Cambridge University Press, 2003)"
  - "Rogers & Adams, Mathematical Elements for Computer Graphics (2nd ed., McGraw-Hill, 1990)"
tags:
  - Non-Euclidean-geometry
  - Projective-transformations
  - General-Mathematics
  - Optional
needs:
  - "[[Plane and Solid Geometry (Mensuration)]]"
  - "[[Analytic Geometry]]"
---
# Non-Euclidean Geometry and Projective Transformations (optional)

> [!abstract] Overview
> - **Section 1 (Euclid's Fifth Postulate and Constant-Curvature Spaces):** Playfair's axiom, Gaussian curvature $K$, geodesic circle growth, and the geometric split among elliptic ($K > 0$), Euclidean ($K = 0$), and hyperbolic ($K < 0$) spaces.
> - **Section 2 (Spherical and Elliptic Geometry):** Great-circle geodesics, antipodal identification, Girard's theorem for spherical excess, spherical laws of sines and cosines, and great-circle navigation.
> - **Section 3 (Hyperbolic geometry and standard models):** Angular defect, Lambert-Gauss area theorem, angle of parallelism, hyperbolic trigonometry, and standard Euclidean models of the hyperbolic plane.
> - **Section 4 (Projective geometry and homogeneous coordinates):** The real projective plane $\mathbb{R}P^2$, points at infinity, duality, the 2D transformation hierarchy (Euclidean, similarity, affine, projective), cross-ratio invariance, and 3D pinhole perspective projection.
> - **Section 5 onward:** Six folded self-checks, the **Board-Exam Solving Guide (Under 3 Minutes)**, Formula Sheet (Appendix A), Board Traps (Appendix B), and Source Index (Appendix C).

**Sources.** Greenberg, *Euclidean and Non-Euclidean Geometries: Development and History* (4th ed., W. H. Freeman, 2008), cited as `(Greenberg, Ch. N)`; Coxeter, *Non-Euclidean Geometry* (6th ed., MAA, 1998), cited as `(Coxeter, Ch. N)`; Hartley & Zisserman, *Multiple View Geometry in Computer Vision* (2nd ed., Cambridge University Press, 2003), cited as `(Hartley & Zisserman, Ch. N)`; Rogers & Adams, *Mathematical Elements for Computer Graphics* (2nd ed., McGraw-Hill, 1990), cited as `(Rogers & Adams, Ch. N)`.

**How to read this pack.** Sections 1 through 3 extend classical plane and solid mensuration onto curved surfaces of constant curvature. Angle sums and arc lengths depend directly on Gaussian curvature. Section 4 extends Cartesian analytic geometry into homogeneous coordinates and matrix transformations used in CAD rendering and machine vision. Work through the seven boxed examples in order, test your reasoning in Section 5, and use the Solving Guide for fast method selection.

**Assumed background.** Plane triangle properties and spherical sections from [[Plane and Solid Geometry (Mensuration)]], together with Cartesian lines and coordinate transformations from [[Analytic Geometry]].

---

## 1. Euclid's fifth postulate and constant-curvature spaces

Classical mensuration in [[Plane and Solid Geometry (Mensuration)]] and Cartesian equations in [[Analytic Geometry]] both assume a flat plane where parallel lines remain equidistant forever and every triangle's interior angles sum to $180^\circ$. Those results depend on a single geometric assumption: **Euclid's Fifth Postulate**. Removing or replacing that assumption produces self-consistent geometries that describe curved physical surfaces such as the Earth's globe and thin saddle shells, as well as optical coordinate spaces. *(Greenberg, Ch. 1, pp. 18–25)*

![[ne-01-curvature-geometries.webp|480]]
*Comparison of triangle angle sums, parallel line counts, and geodesic circle circumference growth $C(r)/(2\pi r)$ across elliptic ($K > 0$), Euclidean ($K = 0$), and hyperbolic ($K < 0$) geometries. (Basis: Greenberg, Ch. 1 and Ch. 6; Coxeter, Ch. 10)*

### 1.1 Parallel postulate and Playfair's axiom

Euclid stated his first four postulates as simple construction rules (joining two points by a segment, extending a segment indefinitely, drawing a circle of any center and radius, and declaring all right angles equal). The fifth postulate was different because it predicted what happens infinitely far away: if a transversal crosses two lines so that the interior angles on one side sum to less than $180^\circ$, those two lines meet on that side. Modern geometry usually replaces it with an equivalent statement called **Playfair's axiom**. *(Greenberg, Ch. 1, pp. 18–25)*

> [!tip] Quick fact
> **Playfair's axiom** states that through any point $P$ not on a given line $\ell$, there is **at most one** (in fact, **exactly one**) line parallel to $\ell$. Replacing "exactly one" with "none" yields **elliptic geometry**; replacing it with "at least two (infinitely many)" yields **hyperbolic geometry**. *(Greenberg, Ch. 1, pp. 18–25)*

> [!info] Geodesic
> A **geodesic** is a curve on a surface whose geodesic curvature vanishes everywhere, meaning it represents the locally shortest path between nearby points on that surface.
>
> On a flat plane, geodesics are straight lines. On a sphere, geodesics are great circles. On a saddle surface of constant negative curvature, geodesics diverge exponentially after crossing a common perpendicular.
>
> *(Coxeter, Ch. 1, pp. 1–12; Greenberg, Ch. 6, pp. 240–248)*

When a geometry keeps Euclid's first four postulates (neutral geometry) and varies only the parallel behavior, every triangle's interior angle sum $\Sigma = A + B + C$ locks directly to the parallel axiom:

| Geometry | Curvature $K$ | Parallels through $P \notin \ell$ | Triangle Angle Sum $\Sigma$ | Geodesic Circle Circumference $C(r)$ | Geodesic Circle Area $A(r)$ |
|---|---|---|---|---|---|
| **Elliptic / Spherical** | $K = +\frac{1}{R^2} > 0$ | $0$ (all geodesics meet) | $\Sigma > 180^\circ$ ($\pi + E$) | $2\pi R \sin(r/R)$ | $2\pi R^2 [1 - \cos(r/R)]$ |
| **Euclidean (Flat)** | $K = 0$ | $1$ (unique parallel) | $\Sigma = 180^\circ$ ($\pi$) | $2\pi r$ | $\pi r^2$ |
| **Hyperbolic** | $K = -\frac{1}{R^2} < 0$ | $\infty$ (infinitely many) | $\Sigma < 180^\circ$ ($\pi - \Delta$) | $2\pi R \sinh(r/R)$ | $2\pi R^2 [\cosh(r/R) - 1]$ |

*(Greenberg, Ch. 6, pp. 240–258; Coxeter, Ch. 10, pp. 190–205)*

### 1.2 Gaussian curvature and geodesic circle growth

Why do triangles bulge outward on a sphere and pinch inward on a saddle? The governing quantity is **Gaussian curvature** $K$, defined at any point on a smooth surface as the product of its two principal curvatures $\kappa_1$ and $\kappa_2$:

$$K = \kappa_1 \kappa_2 = \frac{1}{R_1 R_2}$$

*(Coxeter, Ch. 10, pp. 190–205)*

> [!info] Gaussian curvature
> **Gaussian curvature** $K$ measures the intrinsic bending of a surface at a point and remains invariant under any bending that does not stretch or tear the surface (Gauss's *Theorema Egregium*).
>
> Formula: $K = \kappa_1 \kappa_2$
>
> Units: $\text{m}^{-2}$ (inverse length squared)
>
> Example: A sphere of radius $R = 10\ \text{m}$ has $\kappa_1 = \kappa_2 = 1/10\ \text{m}^{-1}$, so $K = +0.01\ \text{m}^{-2}$. A circular cylinder of radius $R = 10\ \text{m}$ has $\kappa_1 = 1/10\ \text{m}^{-1}$ and $\kappa_2 = 0$, so $K = 0$ (intrinsically flat, which is why sheet metal rolls into a cylinder without stretching).
>
> *(Coxeter, Ch. 10, pp. 190–205; Greenberg, Ch. 6, pp. 240–258)*

> [!tip] Quick fact
> For small geodesic radii ($r \ll R$), Taylor expansion gives $C(r) \approx 2\pi r\left(1 - \frac{K r^2}{6}\right)$. A positive curvature ($K > 0$) shrinks the circumference below $2\pi r$; a negative curvature ($K < 0$) expands it above $2\pi r$. *(Coxeter, Ch. 10, pp. 190–205)*

Notice how the three circumference formulas unify cleanly: as $R \to \infty$ ($K \to 0$), both $R \sin(r/R)$ and $R \sinh(r/R)$ approach $r$, recovering the Euclidean mensuration formulas $C = 2\pi r$ and $A = \pi r^2$ from [[Plane and Solid Geometry (Mensuration)]].

> [!example] Worked Example 1. Comparing Geodesic Circles Across Constant Curvatures
> A geodesic circle of surface radius $r = 5.0\ \text{m}$ is laid out on three surfaces with curvature scale $R = 10.0\ \text{m}$: (a) a flat Euclidean plane ($K = 0$), (b) a sphere of radius $R = 10.0\ \text{m}$ ($K = +1/R^2$), and (c) a hyperbolic surface with $K = -1/R^2$. Compute the circumference $C(r)$ and enclosed surface area $A(r)$ for each case, and state the percentage deviation from the Euclidean value. *(Constructed from Coxeter, Ch. 10, pp. 198–204)*
>
> **Basis.** Dimensionless radius $r/R = 5.0\ \text{m} / 10.0\ \text{m} = 0.50\ \text{rad}$. All trigonometric and hyperbolic functions take radians.
>
> **Step 1. Euclidean plane ($K = 0$).**
> $$C_{\text{euc}} = 2\pi r = 2\pi(5.0\ \text{m}) = 31.4159\ \text{m}$$
> $$A_{\text{euc}} = \pi r^2 = \pi(5.0\ \text{m})^2 = 78.5398\ \text{m}^2$$
>
> **Step 2. Spherical surface ($K = +0.01\ \text{m}^{-2}$).**
> $$C_{\text{sph}} = 2\pi R \sin\left(\frac{r}{R}\right) = 2\pi(10.0\ \text{m})\sin(0.50) = 30.1232\ \text{m}$$
> $$A_{\text{sph}} = 2\pi R^2 \left[1 - \cos\left(\frac{r}{R}\right)\right] = 2\pi(10.0\ \text{m})^2[1 - \cos(0.50)] = 76.9171\ \text{m}^2$$
>
> Relative to Euclidean values: $\frac{30.1232 - 31.4159}{31.4159} = -4.11\%$ in circumference and $\frac{76.9171 - 78.5398}{78.5398} = -2.07\%$ in area.
>
> **Step 3. Hyperbolic surface ($K = -0.01\ \text{m}^{-2}$).**
> $$C_{\text{hyp}} = 2\pi R \sinh\left(\frac{r}{R}\right) = 2\pi(10.0\ \text{m})\sinh(0.50) = 32.7414\ \text{m}$$
> $$A_{\text{hyp}} = 2\pi R^2 \left[\cosh\left(\frac{r}{R}\right) - 1\right] = 2\pi(10.0\ \text{m})^2[\cosh(0.50) - 1] = 80.1898\ \text{m}^2$$
>
> Relative to Euclidean values: $\frac{32.7414 - 31.4159}{31.4159} = +4.22\%$ in circumference and $\frac{80.1898 - 78.5398}{78.5398} = +2.10\%$ in area.
>
> > [!success] Answer
> > Euclidean: $C = 31.42\ \text{m}$, $A = 78.54\ \text{m}^2$. Spherical: $C = 30.12\ \text{m}$ ($-4.11\%$), $A = 76.92\ \text{m}^2$ ($-2.07\%$). Hyperbolic: $C = 32.74\ \text{m}$ ($+4.22\%$), $A = 80.19\ \text{m}^2$ ($+2.10\%$).

---

## 2. Spherical and elliptic geometry

In [[Plane and Solid Geometry (Mensuration)]], a sphere of radius $R$ has surface area $4\pi R^2$ and spherical zones bounded by parallel planes. Treating the sphere's surface as a two-dimensional geometry in its own right turns great circles into "lines" and gives exact tools for geodetic surveying, long-range navigation, and spherical four-bar linkages. *(Coxeter, Ch. 6, pp. 92–108; Greenberg, Ch. 6, pp. 240–250)*

![[ne-02-spherical-triangle.webp|480]]
*Spherical triangle $ABC$ bounded by great-circle arcs $a, b, c$ on a sphere of radius $R$, showing central angle $c = d/R$, antipodal point $C'$, and Girard's area theorem. (Basis: Coxeter, Ch. 6; Greenberg, Ch. 6)*

### 2.1 Great circles and Girard's theorem

A **great circle** is the intersection of a sphere with any plane passing through the sphere's center $O$. Because every two distinct planes through $O$ intersect along a diameter, any two distinct great circles intersect at **two antipodal points** (diametrically opposite points such as the North Pole $C$ and South Pole $C'$). *(Greenberg, Ch. 6, pp. 240–252)*

> [!tip] Quick fact
> **Double-elliptic (spherical) geometry** keeps antipodal points distinct, so two "lines" (great circles) meet at two points. **Single-elliptic geometry** identifies every pair of antipodal points as a single point (topologically the real projective plane $\mathbb{R}P^2$). Under that identification, any two distinct lines meet at exactly one point. *(Coxeter, Ch. 6, pp. 92–108)*

On a sphere of radius $R$, two great circles meeting at an angle $A$ (in radians) carve out a **spherical lune** (biangle) whose area is proportional to $A$:

$$A_{\text{lune}} = \frac{A}{2\pi}(4\pi R^2) = 2R^2 A$$

*(Coxeter, Ch. 6, pp. 92–108)*

Extending the three sides of a spherical triangle $ABC$ produces three pairs of antipodal lunes covering the entire sphere, with the triangle $ABC$ and its antipodal copy $A'B'C'$ each covered three times instead of once. Subtracting the excess overlap gives **Girard's theorem**:

$$2(2R^2 A + 2R^2 B + 2R^2 C) - 4 A_\triangle = 4\pi R^2 \implies A_\triangle = R^2(A + B + C - \pi) = R^2 E$$

*(Coxeter, Ch. 6, pp. 92–108; Greenberg, Ch. 6, pp. 240–250)*

> [!info] Spherical excess
> **Spherical excess** $E$ is the amount by which the sum of the interior angles of a spherical triangle exceeds $\pi$ radians ($180^\circ$).
>
> Formula: $E = A + B + C - \pi$ (radians), with $0 < E < 2\pi$
>
> Area relation: $A_\triangle = R^2 E$
>
> Units: $E$ in radians; $A_\triangle$ in length squared ($\text{m}^2$ or $\text{km}^2$)
>
> *(Coxeter, Ch. 6, pp. 92–108)*

Because $A_\triangle = R^2 E > 0$, a spherical triangle's angle sum always satisfies $180^\circ < A + B + C < 540^\circ$. In addition, two spherical triangles with the same three angles must have the same area and are therefore **congruent**; scaling a figure up without changing its angles is impossible on a curved surface.

### 2.2 Spherical laws of sines and cosines

Side lengths $a, b, c$ of a spherical triangle are measured as **central angles** in radians: $a = d_a / R$, where $d_a$ is the physical arc length along the sphere. Taking the dot product of unit vectors from the sphere's center $O$ to vertices $A$ and $B$ yields the **spherical law of cosines** for sides:

$$\cos c = \cos a \cos b + \sin a \sin b \cos C$$

*(Coxeter, Ch. 6, pp. 92–108)*

For angles, the dual relation (the **spherical law of cosines for angles**) holds:

$$\cos C = -\cos A \cos B + \sin A \sin B \cos c$$

And the **spherical law of sines** relates opposite sides and angles:

$$\frac{\sin a}{\sin A} = \frac{\sin b}{\sin B} = \frac{\sin c}{\sin C}$$

*(Coxeter, Ch. 6, pp. 92–108)*

> [!tip] Quick fact
> When the central angle $c$ is very small ($c < 1^\circ$), computing $c = \arccos(\cos c)$ loses floating-point precision because $\cos c \approx 1$. Geodetic and GPS software instead uses the **haversine formula**: $\sin^2(c/2) = \sin^2\left(\frac{a - b}{2}\right) + \sin a \sin b \sin^2\left(\frac{C}{2}\right)$. *(Greenberg, Ch. 6, pp. 240–252)*

> [!example] Worked Example 2. Great-Circle Distance and Spherical Excess Between Manila and Tokyo
> Treat Earth as a sphere of mean radius $R = 6,371\ \text{km}$. Manila lies at latitude $14.60^\circ\ \text{N}$, longitude $120.98^\circ\ \text{E}$, and Tokyo lies at latitude $35.68^\circ\ \text{N}$, longitude $139.69^\circ\ \text{E}$. Form the spherical triangle $ABC$ with vertex $C$ at the North Pole, vertex $B$ at Manila, and vertex $A$ at Tokyo. Find (a) the shortest surface distance $d$ from Manila to Tokyo, (b) the interior angles $A$ and $B$, and (c) the spherical excess $E$ and enclosed surface area $A_\triangle$. *(Constructed from Coxeter, Ch. 6, pp. 96–104)*
>
> **Basis.** Colatitudes give the two meridian sides: $a = 90^\circ - 14.60^\circ = 75.40^\circ$ (North Pole to Manila) and $b = 90^\circ - 35.68^\circ = 54.32^\circ$ (North Pole to Tokyo). The included polar angle is the longitude difference $C = 139.69^\circ - 120.98^\circ = 18.71^\circ$.
>
> **Step 1. Compute central angle $c$ via the spherical law of cosines.**
> $$\cos c = \cos(75.40^\circ)\cos(54.32^\circ) + \sin(75.40^\circ)\sin(54.32^\circ)\cos(18.71^\circ)$$
> $$\cos c = (0.25207)(0.58326) + (0.96771)(0.81229)(0.94715) = 0.14702 + 0.74452 = 0.89154$$
> $$c = \arccos(0.89154) = 0.47006\ \text{rad} = 26.933^\circ$$
>
> **Step 2. Compute great-circle surface distance $d$.**
> $$d = R c = (6,371\ \text{km})(0.47006\ \text{rad}) = 2,994.8\ \text{km}$$
>
> **Step 3. Solve for interior angles $A$ (at Tokyo) and $B$ (at Manila).**
> $$\cos A = \frac{\cos a - \cos b \cos c}{\sin b \sin c} = \frac{\cos(75.40^\circ) - \cos(54.32^\circ)\cos(26.933^\circ)}{\sin(54.32^\circ)\sin(26.933^\circ)} = -0.72822$$
> $$A = \arccos(-0.72822) = 136.74^\circ$$
> $$\cos B = \frac{\cos b - \cos a \cos c}{\sin a \sin c} = \frac{\cos(54.32^\circ) - \cos(75.40^\circ)\cos(26.933^\circ)}{\sin(75.40^\circ)\sin(26.933^\circ)} = 0.81796$$
> $$B = \arccos(0.81796) = 35.12^\circ$$
>
> **Step 4. Compute spherical excess $E$ and surface area $A_\triangle$.**
> $$E = A + B + C - 180^\circ = 136.74^\circ + 35.12^\circ + 18.71^\circ - 180^\circ = 10.57^\circ = 0.18441\ \text{rad}$$
> $$A_\triangle = R^2 E = (6,371\ \text{km})^2(0.18441\ \text{rad}) = 7.485 \times 10^6\ \text{km}^2$$
>
> > [!success] Answer
> > (a) $d = 2,995\ \text{km}$; (b) $A = 136.74^\circ$, $B = 35.12^\circ$; (c) $E = 10.57^\circ$ ($0.1844\ \text{rad}$) and $A_\triangle = 7.49 \times 10^6\ \text{km}^2$.

---

## 3. Hyperbolic geometry and standard models

Hyperbolic geometry (independently developed by Lobachevsky, Bolyai, and Gauss) replaces Playfair's axiom with the **hyperbolic parallel postulate**: through any point $P$ not on line $\ell$, there are at least two distinct lines through $P$ that never meet $\ell$. Unlike a sphere, the complete hyperbolic plane of constant negative curvature $K = -1/R^2$ cannot be embedded smoothly in ordinary 3D Euclidean space without distortion (Hilbert's theorem). Instead, mathematicians and engineers work with exact **Euclidean models** whose distorted metric captures every hyperbolic distance and angle. *(Greenberg, Ch. 6–7, pp. 240–295; Coxeter, Ch. 10, pp. 190–208)*

![[ne-03-poincare-models.webp|480]]
*Two conformal models of the hyperbolic plane: the Poincaré disk ($|z| < 1$) showing limiting parallels, an ultraparallel through $P$, and an ideal triangle of area $\pi R^2$; and the Poincaré upper half-plane ($y > 0$) with vertical-ray and semicircular geodesics. (Basis: Greenberg, Ch. 7; Coxeter, Ch. 11)*

### 3.1 Angular defect and hyperbolic trigonometry

In hyperbolic geometry, every triangle has an interior angle sum strictly less than $\pi$ radians ($180^\circ$). The missing angle is the **angular defect** $\Delta$:

$$\Delta = \pi - (A + B + C), \qquad A_\triangle = R^2 \Delta$$

*(Greenberg, Ch. 6, pp. 240–258; Coxeter, Ch. 10, pp. 190–205)*

> [!tip] Quick fact
> Because $A, B, C > 0$, the area of any hyperbolic triangle is **strictly bounded above** by $\pi R^2$, regardless of how long its sides grow. An **ideal triangle** whose three vertices lie on the boundary at infinity has angles $A = B = C = 0$ and reaches the exact limiting area $A_{\max} = \pi R^2$. *(Greenberg, Ch. 7, pp. 280–305)*

Drop a perpendicular of hyperbolic length $d$ from a point $P$ to a line $\ell$. The two rays from $P$ that just barely fail to intersect $\ell$ (meeting $\ell$ only at infinity) are called **limiting parallels**. Each limiting parallel makes an acute angle $\Pi(d)$, the **angle of parallelism**, with the perpendicular segment, governed by the **Bolyai-Lobachevsky formula**:

$$\tan\left(\frac{\Pi(d)}{2}\right) = e^{-d/R} \iff \Pi(d) = 2\arctan\left(e^{-d/R}\right)$$

*(Coxeter, Ch. 10, pp. 190–205; Greenberg, Ch. 6, pp. 240–258)*

When $d \ll R$, $e^{-d/R} \to 1$ and $\Pi(d) \to 90^\circ$ (Euclidean behavior). As $d$ grows large, $\Pi(d) \to 0^\circ$, opening a wide angular fan of **ultraparallel** lines through $P$ that never meet $\ell$.

Replacing circular functions of sides in spherical trigonometry with hyperbolic functions (substituting $R \to iR$) gives the **hyperbolic law of cosines** and **hyperbolic law of sines** (for unit curvature $R = 1$; otherwise divide each side $a, b, c$ by $R$):

$$\cosh c = \cosh a \cosh b - \sinh a \sinh b \cos C$$

$$\frac{\sinh a}{\sin A} = \frac{\sinh b}{\sin B} = \frac{\sinh c}{\sin C}$$

For a hyperbolic right triangle ($C = 90^\circ$), $\cos C = 0$, giving the **hyperbolic Pythagorean theorem**:

$$\cosh c = \cosh a \cosh b$$

*(Coxeter, Ch. 10, pp. 190–205)*

### 3.2 Conformal and projective models of the hyperbolic plane

Three standard models represent the hyperbolic plane inside Euclidean space, each trading off straightness of lines against preservation of angles:

| Model | Domain in $\mathbb{R}^2$ | Representation of Geodesics ("Lines") | Conformal (True Angles)? | Primary Engineering / Math Use |
|---|---|---|---|---|
| **Poincaré Disk ($\mathbb{D}$)** | Open unit disk $x^2 + y^2 < 1$ | Diameters and circular arcs orthogonal to the boundary circle | Yes | RF Smith-chart impedance matching (hyperbolic distance = reflection-loss metric), hyperbolic network routing |
| **Upper Half-Plane ($\mathbb{H}^2$)** | Half-plane $y > 0$ | Vertical rays and semicircles centered on the $x$-axis | Yes | Complex analysis, Möbius transformations, conformal mapping |
| **Beltrami-Klein Disk** | Open unit disk $x^2 + y^2 < 1$ | Straight Euclidean chords of the disk | No (angles distorted) | Projective geometry connection (geodesics are projective lines) |

*(Greenberg, Ch. 7, pp. 280–305; Coxeter, Ch. 11, pp. 210–225)*

> [!info] Poincaré disk metric
> In the **Poincaré disk model** (constant curvature $K = -1$, so $R = 1$), the infinitesimal hyperbolic arc length $ds$ at complex coordinate $z = x + iy$ ($|z| < 1$) scales up without bound near the boundary $|z| = 1$:
>
> Metric: $ds = \frac{2\sqrt{dx^2 + dy^2}}{1 - (x^2 + y^2)} = \frac{2|dz|}{1 - |z|^2}$
>
> Radial distance from origin $O(0, 0)$ to a point at Euclidean radius $r \in [0, 1)$: $d_H(0, r) = \int_0^r \frac{2\,dt}{1 - t^2} = \ln\left(\frac{1 + r}{1 - r}\right) = 2\operatorname{artanh}(r)$
>
> General distance between $z_1, z_2 \in \mathbb{D}$: $d_H(z_1, z_2) = 2\operatorname{artanh}\left|\frac{z_1 - z_2}{1 - \bar{z}_1 z_2}\right|$
>
> *(Greenberg, Ch. 7, pp. 280–305; Coxeter, Ch. 11, pp. 210–225)*

In the **upper half-plane model** ($y > 0$, $R = 1$), the metric is $ds = \frac{\sqrt{dx^2 + dy^2}}{y}$. Along any vertical geodesic $x = x_0$, the hyperbolic distance between $(x_0, y_1)$ and $(x_0, y_2)$ simplifies to $d_H = \left|\ln(y_2 / y_1)\right|$.

> [!example] Worked Example 3. Hyperbolic distance and area in the Poincaré disk
> In the Poincaré disk model with curvature scale $R = 1$ ($K = -1$), point $O$ sits at the origin $(0, 0)$ and point $P$ sits at $(0.6, 0)$. (a) Find the hyperbolic distance $d_H(O, P)$. (b) Compute the angle of parallelism $\Pi(d)$ at distance $d = d_H(O, P)$. (c) Find the area of a hyperbolic triangle with interior angles $30^\circ$, $45^\circ$, and $60^\circ$. *(Constructed from Greenberg, Ch. 6–7, pp. 265–292)*
>
> **Basis.** Curvature scale $R = 1$. Point $P$ lies on a diameter through $O$, so the radial Poincaré distance formula applies directly.
>
> **Step 1. Compute hyperbolic distance $d_H(O, P)$.**
> $$d_H(O, P) = \ln\left(\frac{1 + r}{1 - r}\right) = \ln\left(\frac{1 + 0.6}{1 - 0.6}\right) = \ln\left(\frac{1.6}{0.4}\right) = \ln 4 = 1.3863\ \text{units}$$
>
> **Step 2. Compute angle of parallelism $\Pi(d)$.**
> $$\Pi(d) = 2\arctan\left(e^{-d/R}\right) = 2\arctan\left(e^{-\ln 4}\right) = 2\arctan(0.25)$$
> $$\Pi(d) = 2(0.24498\ \text{rad}) = 0.48996\ \text{rad} = 28.07^\circ$$
>
> **Step 3. Compute hyperbolic triangle area from angular defect.**
> $$\Delta = 180^\circ - (30^\circ + 45^\circ + 60^\circ) = 45^\circ = \frac{\pi}{4}\ \text{rad} = 0.7854\ \text{rad}$$
> $$A_\triangle = R^2 \Delta = (1)^2(0.7854) = 0.7854\ \text{unit}^2$$
>
> > [!success] Answer
> > (a) $d_H(O, P) = \ln 4 \approx 1.386$; (b) $\Pi(d) = 28.07^\circ$; (c) $A_\triangle = \pi/4 \approx 0.7854\ \text{unit}^2$.

> [!example] Worked Example 4. Solving a Hyperbolic Right Triangle
> A right triangle in the hyperbolic plane ($R = 1$) has right angle $C = 90^\circ$ and hyperbolic leg lengths $a = 0.80$ and $b = 1.20$. Compute the hypotenuse $c$, the acute angles $A$ and $B$, and the angular defect $\Delta$. *(Constructed from Coxeter, Ch. 10, pp. 198–204)*
>
> **Basis.** Use the hyperbolic Pythagorean theorem $\cosh c = \cosh a \cosh b$ and the hyperbolic law of sines $\sin A = \sinh a / \sinh c$ (since $\sin C = 1$).
>
> **Step 1. Compute hypotenuse $c$.**
> $$\cosh c = \cosh(0.80)\cosh(1.20) = (1.33743)(1.81066) = 2.42163$$
> $$c = \operatorname{arcosh}(2.42163) = 1.5319\ \text{units}$$
>
> Note that the Euclidean hypotenuse for legs $0.80$ and $1.20$ would be $\sqrt{0.80^2 + 1.20^2} = 1.4422$; negative curvature makes the hyperbolic hypotenuse strictly longer.
>
> **Step 2. Compute acute angles $A$ and $B$.**
> $$\sin A = \frac{\sinh(0.80)}{\sinh(1.5319)} = \frac{0.88811}{2.20545} = 0.40269 \implies A = 23.75^\circ$$
> $$\sin B = \frac{\sinh(1.20)}{\sinh(1.5319)} = \frac{1.50946}{2.20545} = 0.68442 \implies B = 43.19^\circ$$
>
> **Step 3. Check angle sum and compute angular defect $\Delta$.**
> $$A + B + C = 23.75^\circ + 43.19^\circ + 90^\circ = 156.94^\circ < 180^\circ$$
> $$\Delta = 180^\circ - 156.94^\circ = 23.06^\circ = 0.4026\ \text{rad}$$
>
> > [!success] Answer
> > $c = 1.532$, $A = 23.75^\circ$, $B = 43.19^\circ$, and $\Delta = 23.06^\circ$ ($0.4026\ \text{rad}$).

---

## 4. Projective geometry and homogeneous coordinates

In [[Analytic Geometry]], parallel lines $a x + b y + c_1 = 0$ and $a x + b y + c_2 = 0$ have no solution in $\mathbb{R}^2$, and a 2D translation $(x, y) \mapsto (x + t_x, y + t_y)$ cannot be written as a single $2 \times 2$ matrix multiplication. **Projective geometry** removes both obstacles at once by embedding the Euclidean plane into the **real projective plane** $\mathbb{R}P^2$ via **homogeneous coordinates**. Camera imaging, 3D CAD viewports, and machine-vision homographies all operate in this framework. *(Hartley & Zisserman, Ch. 2, pp. 25–47; Rogers & Adams, Ch. 3, pp. 120–148)*

![[ne-04-projective-hierarchy.webp|480]]
*Hierarchy of 2D projective transformations acting on a unit square (Euclidean, similarity, affine, and general projective homography) alongside a 3D pinhole perspective projection schematic. (Basis: Hartley & Zisserman, Ch. 2 and Ch. 6; Rogers & Adams, Ch. 3)*

### 4.1 Real projective plane $\mathbb{R}P^2$ and duality

To represent a 2D Cartesian point $(x, y)$ in **homogeneous coordinates**, append a non-zero third coordinate $w$ and treat all non-zero scalar multiples as the exact same point:

$$\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} \sim \begin{bmatrix} x_1 / x_3 \\ x_2 / x_3 \\ 1 \end{bmatrix} = \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}, \qquad \lambda \mathbf{x} \sim \mathbf{x} \quad (\lambda \neq 0)$$

*(Hartley & Zisserman, Ch. 2, pp. 25–47)*

> [!info] Ideal points and the line at infinity
> An **ideal point (point at infinity)** in $\mathbb{R}P^2$ is a homogeneous vector with third coordinate $x_3 = 0$: $\mathbf{x}_\infty = [d_x, d_y, 0]^T$. It represents the direction $(d_x, d_y)$ where all parallel lines of that slope converge.
>
> All ideal points satisfy $0 \cdot x_1 + 0 \cdot x_2 + 1 \cdot x_3 = 0$, which defines the **line at infinity**: $\mathbf{l}_\infty = [0, 0, 1]^T$.
>
> *(Hartley & Zisserman, Ch. 2, pp. 25–47)*

A 2D line $a x + b y + c = 0$ is likewise written as a 3-vector $\mathbf{l} = [a, b, c]^T$. Point $\mathbf{x}$ lies on line $\mathbf{l}$ if and only if their dot product vanishes:

$$\mathbf{l}^T \mathbf{x} = a x_1 + b x_2 + c x_3 = 0$$

Because $\mathbf{l}$ and $\mathbf{x}$ enter this incidence equation symmetrically, $\mathbb{R}P^2$ obeys the **principle of duality**: swapping the words "point" and "line" (and "collinear" with "concurrent") turns every true projective theorem into another true projective theorem. Computationally, the 3D cross product handles both operations in one line:

- **Line joining two points** $\mathbf{x}_1, \mathbf{x}_2$: $\mathbf{l} = \mathbf{x}_1 \times \mathbf{x}_2$
- **Intersection of two lines** $\mathbf{l}_1, \mathbf{l}_2$: $\mathbf{x} = \mathbf{l}_1 \times \mathbf{l}_2$

*(Hartley & Zisserman, Ch. 2, pp. 25–47)*

> [!tip] Quick fact
> In $\mathbb{R}P^2$, every pair of distinct lines intersects at **exactly one point** (a finite point if they cross in $\mathbb{R}^2$, or an ideal point $[d_x, d_y, 0]^T$ if they are parallel). No special "parallel case" branch is needed in CAD or vision code. *(Hartley & Zisserman, Ch. 2, pp. 25–47)*

> [!example] Worked Example 5. Line Joining and Parallel Intersection in Homogeneous Coordinates
> Using homogeneous coordinates and cross products: (a) find the equation of the line passing through $P_1(2, 3)$ and $P_2(5, 9)$; (b) find the intersection of the two parallel lines $\ell_a: 2x - y - 1 = 0$ and $\ell_b: 2x - y + 5 = 0$. *(Constructed from Hartley & Zisserman, Ch. 2, pp. 27–45)*
>
> **Basis.** Represent finite points $(x, y)$ as $[x, y, 1]^T$ and lines $ax + by + c = 0$ as $[a, b, c]^T$. Any non-zero scalar multiple represents the same geometric object.
>
> **Step 1. Line through $P_1(2, 3)$ and $P_2(5, 9)$.**
> $$\mathbf{l} = \mathbf{x}_1 \times \mathbf{x}_2 = \begin{bmatrix} 2 \\ 3 \\ 1 \end{bmatrix} \times \begin{bmatrix} 5 \\ 9 \\ 1 \end{bmatrix} = \begin{bmatrix} 3(1) - 1(9) \\ 1(5) - 2(1) \\ 2(9) - 3(5) \end{bmatrix} = \begin{bmatrix} -6 \\ 3 \\ 3 \end{bmatrix}$$
>
> Divide by $-3$ to simplify: $\mathbf{l} \sim [2, -1, -1]^T$, which is $2x - y - 1 = 0$. (Check: $2(2) - 3 - 1 = 0$ and $2(5) - 9 - 1 = 0$.)
>
> **Step 2. Intersection of parallel lines $\ell_a$ and $\ell_b$.**
> $$\mathbf{x}_\infty = \mathbf{l}_a \times \mathbf{l}_b = \begin{bmatrix} 2 \\ -1 \\ -1 \end{bmatrix} \times \begin{bmatrix} 2 \\ -1 \\ 5 \end{bmatrix} = \begin{bmatrix} (-1)(5) - (-1)(-1) \\ (-1)(2) - 2(5) \\ 2(-1) - (-1)(2) \end{bmatrix} = \begin{bmatrix} -6 \\ -12 \\ 0 \end{bmatrix}$$
>
> Divide by $-6$ to simplify: $\mathbf{x}_\infty \sim [1, 2, 0]^T$. Because the third coordinate is $0$, the lines meet at the ideal point in direction $(1, 2)$, which matches their common slope $m = 2$.
>
> > [!success] Answer
> > (a) $2x - y - 1 = 0$; (b) ideal point $\mathbf{x}_\infty = [1, 2, 0]^T$ (slope $2$ on the line at infinity).

### 4.2 Hierarchy of 2D transformations and the cross-ratio

A general **2D projective transformation (homography)** is an invertible $3 \times 3$ matrix $\mathbf{H}$ acting on homogeneous point vectors: $\mathbf{x}' = \mathbf{H}\mathbf{x}$. Because $\mathbf{H}$ is defined only up to a non-zero global scale factor, its 9 entries carry **8 degrees of freedom (DOF)**, so **4 point correspondences** (with no three points collinear) uniquely determine $\mathbf{H}$. *(Hartley & Zisserman, Ch. 2, pp. 25–47)*

Restricting the entries of $\mathbf{H}$ creates a nested hierarchy of geometric groups (Felix Klein's *Erlangen Program*), where each broader group preserves fewer invariants:

| Transformation Group | Matrix Form $\mathbf{H}$ | DOF | Points Needed | Geometric Invariants Preserved |
|---|---|---|---|---|
| **Euclidean (Rigid)** | $\begin{bmatrix} \mathbf{R} & \mathbf{t} \\ \mathbf{0}^T & 1 \end{bmatrix}$, $\mathbf{R}^T\mathbf{R} = \mathbf{I}$, $\det\mathbf{R} = 1$ | $3$ | $2$ (with orientation) | Lengths, angles, areas |
| **Similarity** | $\begin{bmatrix} s\mathbf{R} & \mathbf{t} \\ \mathbf{0}^T & 1 \end{bmatrix}$, $s > 0$ | $4$ | $2$ | Angles, length ratios, parallel lines |
| **Affine** | $\begin{bmatrix} \mathbf{A} & \mathbf{t} \\ \mathbf{0}^T & 1 \end{bmatrix}$, $\det\mathbf{A} \neq 0$ | $6$ | $3$ | Parallelism, ratios of parallel segments, area ratios, $\mathbf{l}_\infty$ |
| **Projective (Homography)** | $\begin{bmatrix} \mathbf{A} & \mathbf{t} \\ \mathbf{v}^T & v \end{bmatrix}$, $\det\mathbf{H} \neq 0$ | $8$ | $4$ | Collinearity, concurrency, tangency, **cross-ratio** |

*(Hartley & Zisserman, Ch. 2, pp. 25–47)*

Notice how the bottom row $\mathbf{v}^T = [h_{31}, h_{32}]$ governs perspective distortion: whenever $\mathbf{v} = \mathbf{0}$, the transformation is affine and maps the line at infinity to itself. When $\mathbf{v} \neq \mathbf{0}$, finite points are divided by $h_{31} x + h_{32} y + h_{33}$. Parallel lines then converge to a finite vanishing point.

Even though a projective transformation distorts lengths and simple segment ratios (such as midpoints), it preserves the **cross-ratio** of any four collinear points $A, B, C, D$:

> [!info] Cross-ratio
> The **cross-ratio** of four collinear points $A, B, C, D$ (with signed distances along the line) is the fundamental scalar invariant of projective geometry.
>
> Formula: $(A, B; C, D) = \frac{AC \cdot BD}{AD \cdot BC}$
>
> Units: dimensionless
>
> Invariance: For any projective transformation $\mathbf{H}$ mapping $A, B, C, D$ to $A', B', C', D'$, $(A', B'; C', D') = (A, B; C, D)$.
>
> *(Hartley & Zisserman, Ch. 2, pp. 44–46; Coxeter, Ch. 2, pp. 25–34)*

> [!example] Worked Example 6. Planar Homography and Cross-Ratio Invariance
> Four collinear points lie along the $x$-axis at $A(0, 0)$, $B(1, 0)$, $C(2, 0)$, and $D(4, 0)$. Apply the planar homography:
> $$\mathbf{H} = \begin{bmatrix} 2 & 0.5 & 1 \\ 0 & 1.5 & 2 \\ 0.2 & 0.1 & 1 \end{bmatrix}$$
> Compute the image points $A', B', C', D'$ in Cartesian coordinates, and verify that the cross-ratio $(A', B'; C', D')$ equals $(A, B; C, D)$. *(Constructed from Hartley & Zisserman, Ch. 2, pp. 27–45)*
>
> **Basis.** Multiply $\mathbf{x}' = \mathbf{H}[x, y, 1]^T$ and normalize by the third coordinate $w' = x'_3$ to obtain Cartesian coordinates $(x'_1/w', x'_2/w')$.
>
> **Step 1. Original cross-ratio along the $x$-axis.**
> $$(A, B; C, D) = \frac{(x_C - x_A)(x_D - x_B)}{(x_D - x_A)(x_C - x_B)} = \frac{(2 - 0)(4 - 1)}{(4 - 0)(2 - 1)} = \frac{6}{4} = 1.5000$$
>
> **Step 2. Transform each point by $\mathbf{H}$ and dehomogenize.**
> - $A(0, 0) \to \mathbf{H}[0, 0, 1]^T = [1, 2, 1]^T \implies A' = (1.0000, 2.0000)$
> - $B(1, 0) \to \mathbf{H}[1, 0, 1]^T = [3, 2, 1.2]^T \implies B' = (2.5000, 1.6667)$
> - $C(2, 0) \to \mathbf{H}[2, 0, 1]^T = [5, 2, 1.4]^T \implies C' = (3.5714, 1.4286)$
> - $D(4, 0) \to \mathbf{H}[4, 0, 1]^T = [9, 2, 1.8]^T \implies D' = (5.0000, 1.1111)$
>
> Notice that the simple ratio $AB / BC = 1/1 = 1$ is NOT preserved: $A'B' = 1.5366$ whereas $B'C' = 1.0976$.
>
> **Step 3. Compute signed distances along the image line from $A'$ and verify cross-ratio.**
> Using the unit direction vector from $A'$ to $D'$, the arc-length coordinates along the line are $s_{A'} = 0$, $s_{B'} = 1.5366$, $s_{C'} = 2.6342$, and $s_{D'} = 4.0976$.
> $$(A', B'; C', D') = \frac{(2.6342 - 0)(4.0976 - 1.5366)}{(4.0976 - 0)(2.6342 - 1.5366)} = \frac{(2.6342)(2.5610)}{(4.0976)(1.0976)} = \frac{6.7462}{4.4975} = 1.5000$$
>
> > [!success] Answer
> > $A'(1.000, 2.000)$, $B'(2.500, 1.667)$, $C'(3.571, 1.429)$, $D'(5.000, 1.111)$; cross-ratio $(A', B'; C', D') = 1.500 = (A, B; C, D)$.

### 4.3 3D pinhole perspective projection and vanishing points

In 3D CAD rendering and industrial photogrammetry, a 3D world point $\mathbf{X} = [X, Y, Z, 1]^T$ in $\mathbb{R}P^3$ projects onto a 2D image plane via a $3 \times 4$ **camera projection matrix** $\mathbf{P}$:

$$\mathbf{x} = \mathbf{P}\mathbf{X} = \mathbf{K}[\mathbf{R} \mid \mathbf{t}]\mathbf{X}$$

where $\mathbf{R}$ ($3 \times 3$) and $\mathbf{t}$ ($3 \times 1$) give the camera's 3D rotation and translation (extrinsics), and $\mathbf{K}$ is the upper-triangular $3 \times 3$ **camera calibration matrix** containing focal length $f$ and principal point $(u_0, v_0)$. *(Hartley & Zisserman, Ch. 6, pp. 153–166; Rogers & Adams, Ch. 3, pp. 128–146)*

For an ideal pinhole camera placed at the origin looking along the $+Z$ axis with focal length $f$ and principal point at $(0, 0)$, the projection matrix simplifies to:

$$\mathbf{P} = \begin{bmatrix} f & 0 & 0 & 0 \\ 0 & f & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} \implies \mathbf{x} = \begin{bmatrix} fX \\ fY \\ Z \end{bmatrix} \implies u = \frac{f X}{Z}, \quad v = \frac{f Y}{Z}$$

*(Hartley & Zisserman, Ch. 6, pp. 153–166; Rogers & Adams, Ch. 3, pp. 128–146)*

> [!tip] Quick fact
> Any 3D line with direction vector $\mathbf{d} = (d_x, d_y, d_z)$ (where $d_z \neq 0$) meets the plane at infinity at the ideal point $\mathbf{X}_\infty = [d_x, d_y, d_z, 0]^T$. Projecting $\mathbf{X}_\infty$ through $\mathbf{P}$ yields its **vanishing point** on the image plane: $\mathbf{v} = \mathbf{P}\mathbf{X}_\infty = [f d_x / d_z,\, f d_y / d_z]^T$. Parallel 3D lines share the same direction $\mathbf{d}$ and therefore converge to the exact same vanishing point. *(Hartley & Zisserman, Ch. 6, pp. 153–166; Rogers & Adams, Ch. 3, pp. 128–146)*

> [!example] Worked Example 7. Pinhole Perspective Projection and Vanishing Point
> A calibrated pinhole camera has focal length $f = 50.0\ \text{mm}$, principal point at $(0, 0)$, and optical center at the origin looking along $+Z$. (a) Find the image coordinates $(u, v)$ in millimeters of two points along a line parallel to the optical axis: $\mathbf{X}_1 = (2.0, 1.5, 10.0)\ \text{m}$ and $\mathbf{X}_2 = (2.0, 1.5, 25.0)\ \text{m}$. (b) Find the vanishing point on the image plane for a family of parallel 3D conveyor rails oriented along direction vector $\mathbf{d} = (2, 1, 4)$. *(Constructed from Hartley & Zisserman, Ch. 6, pp. 154–162; Rogers & Adams, Ch. 3, pp. 132–144)*
>
> **Basis.** The ratios $X/Z$ and $Y/Z$ are dimensionless, so multiplying by $f$ in millimeters yields $(u, v)$ in millimeters.
>
> **Step 1. Project $\mathbf{X}_1 = (2.0, 1.5, 10.0)\ \text{m}$.**
> $$u_1 = \frac{f X_1}{Z_1} = \frac{(50.0\ \text{mm})(2.0\ \text{m})}{10.0\ \text{m}} = 10.00\ \text{mm}$$
> $$v_1 = \frac{f Y_1}{Z_1} = \frac{(50.0\ \text{mm})(1.5\ \text{m})}{10.0\ \text{m}} = 7.50\ \text{mm}$$
>
> **Step 2. Project $\mathbf{X}_2 = (2.0, 1.5, 25.0)\ \text{m}$.**
> $$u_2 = \frac{f X_2}{Z_2} = \frac{(50.0\ \text{mm})(2.0\ \text{m})}{25.0\ \text{m}} = 4.00\ \text{mm}$$
> $$v_2 = \frac{f Y_2}{Z_2} = \frac{(50.0\ \text{mm})(1.5\ \text{m})}{25.0\ \text{m}} = 3.00\ \text{mm}$$
>
> As $Z \to \infty$ along this line, $(u, v) \to (0, 0)$, the principal point.
>
> **Step 3. Project the ideal point $\mathbf{X}_\infty = [2, 1, 4, 0]^T$ for the conveyor rails.**
> $$u_{\text{vp}} = \frac{f d_x}{d_z} = \frac{(50.0\ \text{mm})(2)}{4} = 25.00\ \text{mm}$$
> $$v_{\text{vp}} = \frac{f d_y}{d_z} = \frac{(50.0\ \text{mm})(1)}{4} = 12.50\ \text{mm}$$
>
> > [!success] Answer
> > (a) $\mathbf{x}_1 = (10.00, 7.50)\ \text{mm}$ and $\mathbf{x}_2 = (4.00, 3.00)\ \text{mm}$; (b) vanishing point $(u_{\text{vp}}, v_{\text{vp}}) = (25.00, 12.50)\ \text{mm}$.

---

## 5. Self-checks

> [!question]- 1. A spherical triangle on a sphere of radius $R = 4.0\ \text{m}$ has three right angles ($A = B = C = 90^\circ$). What is its spherical excess $E$ and surface area $A_\triangle$?
> > [!success]- Answer
> > $E = 90^\circ + 90^\circ + 90^\circ - 180^\circ = 90^\circ = \pi/2\ \text{rad}$. By Girard's theorem, $A_\triangle = R^2 E = (4.0\ \text{m})^2(\pi/2) = 8\pi \approx 25.13\ \text{m}^2$, which is exactly $1/8$ of the full sphere area $4\pi(4.0)^2 = 64\pi\ \text{m}^2$.

> [!question]- 2. Why is it impossible to construct two similar but non-congruent triangles in either spherical or hyperbolic geometry?
> > [!success]- Answer
> > In both geometries, triangle area depends solely on the three interior angles ($A_\triangle = R^2 E$ on a sphere and $A_\triangle = R^2 \Delta$ in hyperbolic space). Two triangles with identical angles therefore have identical areas and identical side lengths, so AAA implies congruence rather than mere similarity.

> [!question]- 3. What is the maximum possible area of any hyperbolic triangle on a surface of constant curvature $K = -1/4\ \text{m}^{-2}$ ($R = 2.0\ \text{m}$)?
> > [!success]- Answer
> > The angular defect satisfies $\Delta = \pi - (A + B + C) < \pi$, so $A_\triangle < R^2 \pi = (2.0\ \text{m})^2 \pi = 4\pi \approx 12.57\ \text{m}^2$. Only an ideal triangle with all three vertices on the boundary at infinity reaches $4\pi\ \text{m}^2$.

> [!question]- 4. In the Poincaré disk ($R = 1$), a point lies at Euclidean radius $r = 0.80$ from the origin. What is its hyperbolic distance $d_H$ from the origin?
> > [!success]- Answer
> > $d_H(0, 0.80) = \ln\left(\frac{1 + 0.80}{1 - 0.80}\right) = \ln\left(\frac{1.80}{0.20}\right) = \ln 9 \approx 2.1972\ \text{units}$.

> [!question]- 5. Find the homogeneous intersection of the two parallel lines $3x + 4y - 12 = 0$ and $6x + 8y + 5 = 0$.
> > [!success]- Answer
> > $\mathbf{l}_1 \times \mathbf{l}_2 = [3, 4, -12]^T \times [6, 8, 5]^T = [20 - (-96),\; -72 - 15,\; 24 - 24]^T = [116, -87, 0]^T \sim [4, -3, 0]^T$. This is the ideal point on the line at infinity corresponding to slope $-3/4$.

> [!question]- 6. Four collinear points sit at $x = 0, 2, 5, 8$. Compute their cross-ratio $(A, B; C, D)$. If a perspective camera photographs this line at an oblique angle, does the imaged cross-ratio change?
> > [!success]- Answer
> > $(A, B; C, D) = \frac{(5 - 0)(8 - 2)}{(8 - 0)(5 - 2)} = \frac{30}{24} = 1.25$. Perspective projection is a projective transformation, so the cross-ratio of the four imaged points remains exactly $1.25$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Curvature classification and circle or triangle area
- **Spot it:** Given a triangle's angle sum $\Sigma$, Gaussian curvature $K$, or surface radius $R$, and asked for geometry type, excess/defect, or geodesic circle size.
- **3-Minute Steps:**
  1. Compare $\Sigma$ to $180^\circ$: $\Sigma > 180^\circ$ is spherical/elliptic ($E = \Sigma - \pi$), $\Sigma = 180^\circ$ is Euclidean, $\Sigma < 180^\circ$ is hyperbolic ($\Delta = \pi - \Sigma$).
  2. Convert $E$ or $\Delta$ to **radians** before multiplying by $R^2$ to get $A_\triangle$.
  3. For circles, compute dimensionless ratio $u = r/R$ (radians) and evaluate $2\pi R \sin u$ (spherical) or $2\pi R \sinh u$ (hyperbolic).
- **Traps & conventions:** Plugging $E$ or $\Delta$ in degrees into $A_\triangle = R^2 E$ inflates the area by $180/\pi \approx 57.3\times$.
- **Sanity check:** For small $r/R$, spherical $C(r)$ must sit slightly below $2\pi r$ and hyperbolic $C(r)$ slightly above $2\pi r$.

### Pattern 2. Spherical triangles and great-circle distance
- **Spot it:** Two points on a sphere (or Earth latitudes and longitudes) with radius $R$, where the unknown is shortest surface distance or interior angles.
- **3-Minute Steps:**
  1. Convert latitudes to colatitudes ($90^\circ - \text{lat}$ for North; $90^\circ + |\text{lat}|$ for South) and take $C = |\Delta \text{lon}|$.
  2. Apply $\cos c = \cos a \cos b + \sin a \sin b \cos C$ and take $c = \arccos(\dots)$ in **radians**.
  3. Multiply $d = R c$ for surface distance.
- **Traps & conventions:** Calculator left in degrees when multiplying $R c$ gives a wrong length; convert $c$ to radians first.
- **Sanity check:** Earth's half-circumference is $\pi(6,371) \approx 20,015\ \text{km}$, and $1^\circ$ of great-circle arc is $\approx 111.2\ \text{km}$.

### Pattern 3. Hyperbolic distance and right triangles
- **Spot it:** Point at Euclidean radius $r < 1$ in the Poincaré disk, angle of parallelism $\Pi(d)$, or hyperbolic legs $a, b$ with $C = 90^\circ$.
- **3-Minute Steps:**
  1. Radial Poincaré distance: $d_H = \ln\left(\frac{1 + r}{1 - r}\right)$.
  2. Angle of parallelism: $\Pi(d) = 2\arctan(e^{-d/R})$.
  3. Right triangle hypotenuse: $c = \operatorname{arcosh}(\cosh a \cosh b)$.
- **Traps & conventions:** Hyperbolic law of cosines carries a **minus** sign ($\cosh c = \cosh a \cosh b - \sinh a \sinh b \cos C$), opposite to the spherical plus sign.
- **Sanity check:** Hyperbolic hypotenuse $c$ is always strictly larger than $\sqrt{a^2 + b^2}$, and $d_H(0, r) > 2r$ for all $0 < r < 1$.

### Pattern 4. Homogeneous coordinates and perspective projection
- **Spot it:** Finding a line or intersection without parallel edge cases, mapping a point by a $3 \times 3$ matrix $\mathbf{H}$, or projecting a 3D point $(X, Y, Z)$ through a pinhole camera.
- **3-Minute Steps:**
  1. Write points as $[x, y, 1]^T$ and lines $ax + by + c = 0$ as $[a, b, c]^T$.
  2. Use cross product for join ($\mathbf{x}_1 \times \mathbf{x}_2$) or meet ($\mathbf{l}_1 \times \mathbf{l}_2$).
  3. After multiplying $\mathbf{x}' = \mathbf{H}\mathbf{x}$ or $\mathbf{P}\mathbf{X}$, **always divide** the first two entries by the third coordinate $w'$ (perspective divide).
- **Traps & conventions:** Forgetting to divide by $w'$ after applying a projective matrix $\mathbf{H}$ when $w' \neq 1$.
- **Sanity check:** In pinhole projection, a point at twice the depth $Z$ projects to half the image coordinates $(u, v)$.

---

## Appendix A. Formula sheet

### Constant-curvature and spherical geometry

| Relation | Formula | Symbols and Units |
|---|---|---|
| Gaussian curvature | $K = \kappa_1 \kappa_2 = \frac{1}{R_1 R_2}$ | $\kappa_1, \kappa_2$ principal curvatures ($\text{m}^{-1}$); $K$ ($\text{m}^{-2}$) |
| Spherical circle circumference & area | $C(r) = 2\pi R\sin(r/R)$, $A(r) = 2\pi R^2[1 - \cos(r/R)]$ | $r$ geodesic radius ($\text{m}$); $R$ sphere radius ($\text{m}$) |
| Spherical excess & Girard's theorem | $E = A + B + C - \pi$, $A_\triangle = R^2 E$ | $A, B, C, E$ in radians; $A_\triangle$ ($\text{m}^2$) |
| Spherical law of cosines (sides) | $\cos c = \cos a \cos b + \sin a \sin b \cos C$ | $a, b, c$ angular sides (rad); $C$ opposite angle |
| Spherical law of cosines (angles) | $\cos C = -\cos A \cos B + \sin A \sin B \cos c$ | $A, B, C$ interior angles; $c$ angular side |
| Spherical law of sines | $\frac{\sin a}{\sin A} = \frac{\sin b}{\sin B} = \frac{\sin c}{\sin C}$ | Dimensionless ratio |
| Great-circle surface distance | $d = R c$ | $c$ central angle (rad); $d, R$ ($\text{m}$ or $\text{km}$) |

### Hyperbolic geometry

| Relation | Formula | Symbols and Units |
|---|---|---|
| Hyperbolic circle circumference & area | $C(r) = 2\pi R\sinh(r/R)$, $A(r) = 2\pi R^2[\cosh(r/R) - 1]$ | $r$ geodesic radius; $R = 1/\sqrt{-K}$ |
| Angular defect & Lambert-Gauss area | $\Delta = \pi - (A + B + C)$, $A_\triangle = R^2 \Delta$ | $\Delta \in (0, \pi)$ rad; $A_{\max} = \pi R^2$ |
| Angle of parallelism | $\Pi(d) = 2\arctan\left(e^{-d/R}\right)$ | $d$ perpendicular distance; $\Pi(d) \in (0, \pi/2)$ |
| Hyperbolic law of cosines ($R = 1$) | $\cosh c = \cosh a \cosh b - \sinh a \sinh b \cos C$ | Divide $a, b, c$ by $R$ when $R \neq 1$ |
| Hyperbolic Pythagorean theorem ($R = 1$) | $\cosh c = \cosh a \cosh b$ | Right angle $C = 90^\circ$ |
| Poincaré disk metric & radial distance | $ds = \frac{2|dz|}{1 - |z|^2}$, $d_H(0, r) = \ln\left(\frac{1 + r}{1 - r}\right)$ | $|z| = r < 1$, $R = 1$ |
| Upper half-plane metric | $ds = \frac{\sqrt{dx^2 + dy^2}}{y}$ | $y > 0$, $R = 1$ |

### Projective geometry and perspective projection

| Relation | Formula | Symbols and Units |
|---|---|---|
| Homogeneous point & dehomogenization | $\mathbf{x} = [x_1, x_2, x_3]^T \implies (x, y) = (x_1/x_3, x_2/x_3)$ | $x_3 \neq 0$ finite; $x_3 = 0$ ideal point |
| Point-line incidence, join, and meet | $\mathbf{l}^T\mathbf{x} = 0$, $\mathbf{l} = \mathbf{x}_1 \times \mathbf{x}_2$, $\mathbf{x} = \mathbf{l}_1 \times \mathbf{l}_2$ | $\mathbf{l} = [a, b, c]^T$ for $ax + by + c = 0$ |
| Cross-ratio invariant | $(A, B; C, D) = \frac{AC \cdot BD}{AD \cdot BC}$ | Dimensionless; invariant under any $\mathbf{H}$ |
| 2D planar homography | $\mathbf{x}' = \mathbf{H}\mathbf{x}$ | $\mathbf{H} \in \mathbb{R}^{3\times 3}$, $\det\mathbf{H} \neq 0$, $8$ DOF |
| 3D pinhole projection | $\mathbf{x} = \mathbf{K}[\mathbf{R} \mid \mathbf{t}]\mathbf{X}$; ideal: $u = fX/Z$, $v = fY/Z$ | $f$ focal length; $(X, Y, Z)$ world coords |
| Vanishing point for direction $(d_x, d_y, d_z)$ | $u_{\text{vp}} = f d_x / d_z$, $v_{\text{vp}} = f d_y / d_z$ | $d_z \neq 0$ |

---

## Appendix B. Board traps

1. **Degrees instead of radians in excess and defect area formulas:** $A_\triangle = R^2 E$ and $A_\triangle = R^2 \Delta$ require $E$ and $\Delta$ in radians, never degrees.
2. **Confusing latitude with colatitude in spherical navigation:** The sides $a$ and $b$ measured from the North Pole equal the colatitudes ($90^\circ - \text{lat}$) rather than raw latitudes.
3. **Sign error between spherical and hyperbolic laws of cosines:** Spherical uses $+ \sin a \sin b \cos C$, whereas hyperbolic uses $- \sinh a \sinh b \cos C$.
4. **Assuming a circular cylinder has positive Gaussian curvature:** A cylinder curves in only one principal direction ($\kappa_2 = 0$), so $K = \kappa_1 \kappa_2 = 0$. A cylinder has Euclidean intrinsic geometry.
5. **Assuming similar triangles exist in curved spaces:** AAA similarity is uniquely Euclidean; on a sphere or hyperbolic plane, equal angles force congruent triangles.
6. **Forgetting the factor of $2$ in the Poincaré disk metric:** The metric for $K = -1$ is $ds = \frac{2|dz|}{1 - |z|^2}$, giving $d_H(0, r) = 2\operatorname{artanh}(r) = \ln\frac{1+r}{1-r}$; omitting the $2$ changes the curvature to $K = -4$.
7. **Forgetting perspective division after a homography:** Multiplying $\mathbf{x}' = \mathbf{H}\mathbf{x}$ produces homogeneous coordinates $[x'_1, x'_2, w']^T$; you must divide by $w'$ to recover Cartesian coordinates $(x'_1/w', x'_2/w')$.
8. **Counting 9 DOF instead of 8 DOF for a 2D homography:** Because $\lambda \mathbf{H}$ and $\mathbf{H}$ induce the identical projective map for any $\lambda \neq 0$, a $3 \times 3$ homography has 8 DOF and needs 4 point pairs, not 4.5.
9. **Assuming midpoints or length ratios survive perspective projection:** Affine transformations preserve midpoints and parallel length ratios, but general projective transformations preserve only the cross-ratio of four collinear points.
10. **Treating $[d_x, d_y, 0]^T$ as an error or division-by-zero crash:** A third coordinate of $0$ is a valid ideal point on the line at infinity representing the direction $(d_x, d_y)$ of parallel lines.

---

## Appendix C. Source index

### Authoritative References

| Source | Chapters / Topics Used | Sections in Pack |
|---|---|---|
| Greenberg, *Euclidean and Non-Euclidean Geometries: Development and History* (4th ed., W. H. Freeman, 2008) | Ch. 1 (Euclid's Fifth Postulate & Playfair's Axiom), Ch. 6 (Elliptic & Hyperbolic Geometry), Ch. 7 (Poincaré & Beltrami-Klein Models) | Sections 1, 2, 3 |
| Coxeter, *Non-Euclidean Geometry* (6th ed., MAA, 1998) | Ch. 1–2 (Projective Invariants & Cross-Ratio), Ch. 6 (Spherical & Elliptic Geometry), Ch. 10–11 (Gaussian Curvature, Hyperbolic Trigonometry, Models) | Sections 1, 2, 3, 4 |
| Hartley & Zisserman, *Multiple View Geometry in Computer Vision* (2nd ed., Cambridge University Press, 2003) | Ch. 2 (Projective Geometry & 2D Transformations, Homogeneous Coordinates, Cross-Ratio), Ch. 6 (Camera Models, Pinhole Projection, Vanishing Points) | Section 4 |
| Rogers & Adams, *Mathematical Elements for Computer Graphics* (2nd ed., McGraw-Hill, 1990) | Ch. 3 (Three-Dimensional Transformations, Perspective Projection, Vanishing Points) | Section 4 |

### Figures Index

| File | Description | Embedded In | Basis |
|---|---|---|---|
| `ne-01-curvature-geometries.webp` | Elliptic, Euclidean, and hyperbolic triangle angle sums and geodesic circle circumference ratio $C(r)/(2\pi r)$ | Section 1 | Greenberg, Ch. 1 & 6; Coxeter, Ch. 10 |
| `ne-02-spherical-triangle.webp` | Spherical triangle $ABC$ with great-circle arcs $a, b, c$, central angle $c = d/R$, antipode $C'$, and Girard's theorem | Section 2 | Coxeter, Ch. 6; Greenberg, Ch. 6 |
| `ne-03-poincare-models.webp` | Poincaré disk model (limiting parallels, ultraparallel, ideal triangle) and upper half-plane model | Section 3 | Greenberg, Ch. 7; Coxeter, Ch. 11 |
| `ne-04-projective-hierarchy.webp` | 2D transformation hierarchy (Euclidean, similarity, affine, projective) and pinhole perspective projection schematic | Section 4 | Hartley & Zisserman, Ch. 2 & 6; Rogers & Adams, Ch. 3 |
