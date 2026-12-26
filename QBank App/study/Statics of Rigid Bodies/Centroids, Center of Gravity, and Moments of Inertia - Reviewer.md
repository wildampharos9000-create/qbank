---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Centroids & moments of inertia"
drill: stat-centroids-center-of-gravity-and
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - reviewer
  - centroids
  - moments-of-inertia
---

# Centroids, Center of Gravity, and Moments of Inertia - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish center of gravity $G$, center of mass $C_m$, and geometric centroid $C$, and know when they coincide.
> - Locate centroids of lines, areas, and composite bodies (including negative cutouts) by integration or tables.
> - Apply the Theorems of Pappus and Guldinus for surface area and volume of revolution.
> - Compute hydrostatic resultant force $F_R$ and center of pressure on flat and curved submerged walls.
> - Calculate area moments of inertia ($I_x, I_y, J_O$), radius of gyration $k$, product of inertia $I_{xy}$, principal moments, and Mohr's Circle angles.
> - Determine mass moment of inertia ($I_m$) for common solids and composite assemblies using the Parallel-Axis Theorem.

Full treatment, derivations, and every worked step: [[Centroids, Center of Gravity, and Moments of Inertia]].

## 1. Terms

- **Center of gravity ($G$):** The point through which the resultant weight of a body acts for any orientation in a uniform gravity field.
- **Center of mass ($C_m$):** The mass-weighted average position of a body, obtained from $G$ when $g$ is constant ($dW = g,dm$). It coincides with $G$ in a uniform gravity field.
- **Centroid ($C$, or barycenter):** The purely geometric center of a line, area, or volume. It coincides with $G$ and $C_m$ only when the material is homogeneous (constant density $\rho$). A centroid can sit in open space outside the material (as in a ring or L-angle).
- **Center of pressure ($P$):** The point on a submerged plate where the resultant hydrostatic force acts. Because fluid pressure increases linearly with depth, $P$ always lies deeper than the plate centroid $C'$, coinciding with $C'$ only for a horizontal plate.
- **Area moment of inertia ($I_x, I_y$):** The second moment of area ($\int y^2,dA$ or $\int x^2,dA$), always positive, measuring bending stiffness of a cross-section.
- **Polar moment of inertia ($J_O$):** The second moment of area about an axis perpendicular to the plane ($J_O = I_x + I_y$).
- **Radius of gyration ($k$):** The distance from an axis at which the total area (or mass) could be concentrated as a thin strip without changing $I$.
- **Product of inertia ($I_{xy}$):** The mixed second moment $\int xy,dA$, measuring asymmetry across the axes. It can be positive, negative, or zero, and equals zero whenever either $x$ or $y$ is an axis of symmetry.
- **Principal axes and moments ($I_{\max}, I_{\min}$):** The orthogonal centroidal axes where $I_{xy} = 0$ and the area moments of inertia reach their maximum and minimum values. Any axis of symmetry is a principal axis.
- **Mass moment of inertia ($I_m$):** The quantity $\int r^2,dm$, measuring a rigid body's resistance to angular acceleration about a given axis.

![[stat-7-01.png|420]]
*Vertical differential strip on $y = x^2$ and standard geometric centroids for a triangle, quarter circle, and parabolic shapes. Hibbeler Ex. 9.5; Capote and Mandawe pp. 352 to 355.*

## 2. Formulas

### Center of gravity, mass, and centroids

$$\bar{x} = \frac{\int \tilde{x},dM}{\int dM}, \qquad \bar{y} = \frac{\int \tilde{y},dM}{\int dM}, \qquad \bar{z} = \frac{\int \tilde{z},dM}{\int dM} \qquad (dM \in {dW, dm, dV, dA, dL})$$ $$\bar{x} = \frac{\sum \tilde{x}_i M_i}{\sum M_i}, \qquad \bar{y} = \frac{\sum \tilde{y}_i M_i}{\sum M_i}, \qquad \bar{z} = \frac{\sum \tilde{z}_i M_i}{\sum M_i}$$

- Line element: $dL = \sqrt{(dx)^2 + (dy)^2} = R,d\theta$ (circular arc).
- Units: $\bar{x}, \bar{y}, \bar{z}$ in $\text{m}, \text{mm}, \text{ft}, \text{in.}$ Cutouts enter with negative $A_i$ or $V_i$.

| Shape | Measure | Centroid from reference |
| :---- | :---- | :---- |
| Circular arc (half-angle $\theta$ rad) | $L = 2r\theta$ | $\bar{x} = (r\sin\theta)/\theta$ ($2r/\pi$ for semicircle or quarter arc) |
| Triangle ($b \times h$) | $A = bh/2$ | $\bar{y} = h/3$ from base |
| Semicircle (radius $r$) | $A = \pi r^2/2$ | $\bar{y} = 4r/(3\pi)$ from flat diameter |
| Quarter circle (radius $r$) | $A = \pi r^2/4$ | $\bar{x} = \bar{y} = 4r/(3\pi)$ from straight edges |
| Circular sector (half-angle $\theta$ rad) | $A = r^2\theta$ | $\bar{x} = (2r\sin\theta)/(3\theta)$ from center |
| Parabola Type 1 (spandrel) | $A = bh/3$ | $\bar{x} = 3b/4,\ \bar{y} = 3h/10$ from vertex |
| Parabola Type 2 (half-segment) | $A = 2bh/3$ | $\bar{x} = 3b/8,\ \bar{y} = 3h/5$ from vertex |
| Right cone ($r, h$) | $V = \pi r^2 h/3$ | $\bar{z} = h/4$ from circular base |
| Hemisphere (radius $r$) | $V = 2\pi r^3/3$ | $\bar{z} = 3r/8$ from flat face |

![[stat-7-02.png|420]]
*Composite plate breakdown (Triangle 1, Square 2, negative Cutout 3) and Pappus-Guldinus profile rotated about the $z$-axis. Hibbeler Ex. 9.10 and 9.13.*

### Theorems of Pappus and Guldinus (non-intersecting axis, $\theta$ in rad)

$$A = \theta,\bar{r},L = \theta\sum \bar{r}_i L_i, \qquad V = \theta,\bar{r},A = \theta\sum \bar{r}_i A_i$$

- Full revolution: $\theta = 2\pi\ \text{rad}$. Oblique line $ax+by+c=0$: $\bar{r} = |a\bar{x}+b\bar{y}+c|/\sqrt{a^2+b^2}$.

### Hydrostatic fluid pressure

$$p = \gamma z = \rho g z, \qquad F_R = \gamma,\bar{z},A, \qquad h = \frac{1}{3}\left(\frac{2w_1 + w_2}{w_1 + w_2}\right)L$$

- $\gamma_w = 9.81\ \text{kN/m}^3$ ($9810\ \text{N/m}^3$) in SI, $62.4\ \text{lb/ft}^3$ in English, or $1000\ \text{kgf/m}^3$ when force is asked in $\text{kgf}$.
- $h$ is measured upward from the deeper edge of a constant-width flat plate of slant length $L$ with load intensities $w_1$ (top) and $w_2$ (bottom).
- Curved wall: $F_h$ acts on the vertical projection, $F_v$ equals the enclosed fluid block weight, and $F_R = \sqrt{F_h^2 + F_v^2}$.

![[stat-7-03.png|420]]
*Trapezoidal loading on vertical plate $AB$ and liquid-block split on a curved parabolic seawall. Hibbeler Ex. 9.14 and 9.15.*

### Area moments of inertia, product of inertia, and Mohr's Circle

$$I_x = \bar{I}_{x'} + A d_y^2, \qquad I_y = \bar{I}_{y'} + A d_x^2, \qquad J_O = \bar{J}_C + A d^2 = I_x + I_y, \qquad k = \sqrt{\frac{I}{A}}$$ $$I_{xy} = \bar{I}_{x'y'} + A d_x d_y, \qquad \tan 2\theta_p = \frac{-I_{xy}}{(I_x - I_y)/2}, \qquad I_{\max,\min} = \frac{I_x + I_y}{2} \pm \sqrt{\left(\frac{I_x - I_y}{2}\right)^2 + I_{xy}^2}$$

- Units: $I_x, I_y, J_O, I_{xy}$ in $\text{m}^4, \text{mm}^4, \text{ft}^4, \text{in.}^4$; $k$ in length units.
- Mohr's Circle: center $O = \left((I_x+I_y)/2,, 0\right)$, point $A = (I_x, I_{xy})$, radius $R = \sqrt{((I_x-I_y)/2)^2 + I_{xy}^2}$. Always check $I_{\max} + I_{\min} = I_x + I_y$.
- Common shapes: rectangle $\bar{I}_x = bh^3/12$, base $bh^3/3$; triangle $\bar{I}_x = bh^3/36$, base $bh^3/12$; circle $\bar{I}_x = \pi r^4/4 = \pi d^4/64$, $\bar{J}_C = \pi d^4/32$; semicircle base $I_x = I_y = \pi r^4/8$; quarter circle $I_x = I_y = \pi r^4/16$; ellipse $\bar{I}_x = \pi ab^3/4$; Parabola Type 1 $I_x = bh^3/21,\ I_y = b^3h/5$; Parabola Type 2 $I_x = 2bh^3/7,\ I_y = 2b^3h/15$.
- Annular wheel shortcut ($D_o, D_i$): polar $k_O = \sqrt{(D_o^2 + D_i^2)/8}$, diametral $k_x = \sqrt{(D_o^2 + D_i^2)/16}$.

![[stat-7-04.png|420]]
*Z-section with principal axes $u, v$ and corresponding Mohr's Circle plotting $O$, $A$, $I_{\min}$, and $I_{\max}$. Hibbeler Ex. 10.5, 10.7, 10.8, and 10.9.*

### Mass moment of inertia

$$I = \int_m r^2,dm, \qquad I = I_G + m d^2, \qquad k = \sqrt{\frac{I}{m}}$$

- Units: $\text{kg}\cdot\text{m}^2$ (SI) or $\text{slug}\cdot\text{ft}^2$ (English, $m = W/g$, $g = 32.2\ \text{ft/s}^2$).
- Common solids: slender rod $mL^2/12$ (center) or $mL^2/3$ (end); solid cylinder or disk $mR^2/2$; hollow cylinder $m(R_o^2 + R_i^2)/2$; thin hoop $mR^2$; solid sphere $2mR^2/5$; cone $3mR^2/10$.

![[stat-7-05.png|420]]
*Perforated circular steel plate pinned at rim $O$ and two-rod T-pendulum showing composite mass center $G$. Hibbeler Ex. 10.12 and 10.13.*

## 3. Worked answers

**1. Composite plate centroid (triangle + square minus cutout)**

- Triangle 1: $A_1 = 4.5\ \text{ft}^2,\ \tilde{x}_1 = 1.0\ \text{ft},\ \tilde{y}_1 = 1.0\ \text{ft}$
- Square 2: $A_2 = 9.0\ \text{ft}^2,\ \tilde{x}_2 = -1.5\ \text{ft},\ \tilde{y}_2 = 1.5\ \text{ft}$
- Cutout 3: $A_3 = -2.0\ \text{ft}^2,\ \tilde{x}_3 = -2.5\ \text{ft},\ \tilde{y}_3 = 2.0\ \text{ft}$
- $\sum A = 4.5 + 9.0 - 2.0 = 11.5\ \text{ft}^2$
- $\bar{x} = [4.5(1.0) + 9.0(-1.5) + (-2.0)(-2.5)]\ \text{ft}^3 / 11.5\ \text{ft}^2 = -4.0 / 11.5 = \boxed{-0.348\ \text{ft}}$
- $\bar{y} = [4.5(1.0) + 9.0(1.5) + (-2.0)(2.0)]\ \text{ft}^3 / 11.5\ \text{ft}^2 = 14.0 / 11.5 = \boxed{1.22\ \text{ft}}$

**2. Square ($10\ \text{in.}$) plus top semicircle ($r = 5\ \text{in.}$)**

- $A_1 = (10\ \text{in.})^2 = 100.0\ \text{in.}^2,\ \tilde{y}_1 = 5.00\ \text{in.}$
- $A_2 = \frac{1}{2}\pi(5\ \text{in.})^2 = 39.2699\ \text{in.}^2,\ \tilde{y}_2 = 10 + \frac{4(5)}{3\pi} = 12.1221\ \text{in.}$
- $\bar{y} = \frac{100.0(5.00) + 39.2699(12.1221)}{139.2699}\ \text{in.} = \frac{976.032}{139.2699} = \boxed{7.01\ \text{in.}}$ from bottom

**3. Pappus-Guldinus revolved profile (full turn about $z$-axis)**

- $S = 2\pi[2.5(2) + 3.0\sqrt{2} + 3.5(3) + 3.0(1)]\ \text{in.}^2 = 2\pi(22.7426) = \boxed{143\ \text{in.}^2}$
- $V = 2\pi\left[\left(2.5 + \frac{2}{3}\right)\frac{1(1)}{2} + 3.0(1)(2)\right]\ \text{in.}^3 = 2\pi(7.5833) = \boxed{47.6\ \text{in.}^3}$

**4. Hydrostatic force on vertical rectangular plate ($3\ \text{m} \times 1.5\ \text{m}$, depths $2\ \text{m}$ to $5\ \text{m}$)**

- $w_A = (1.5\ \text{m})(9.81\ \text{kN/m}^3)(2\ \text{m}) = 29.430\ \text{kN/m}$
- $w_B = (1.5\ \text{m})(9.81\ \text{kN/m}^3)(5\ \text{m}) = 73.575\ \text{kN/m}$
- $F_R = \frac{1}{2}(3\ \text{m})(29.430 + 73.575)\ \text{kN/m} = \boxed{154.5\ \text{kN}}$
- $h = \frac{1}{3}\left(\frac{2(29.430) + 73.575}{29.430 + 73.575}\right)(3\ \text{m}) = \boxed{1.29\ \text{m}}$ above $B$

**5. Perforated rectangle $I_x$ ($100 \times 150\ \text{mm}$, hole $r = 25\ \text{mm}$ at $y = 75\ \text{mm}$)**

- $I_{x,\text{rect}} = \frac{1}{12}(100)(150)^3 + (100)(150)(75)^2 = 112.500 \times 10^6\ \text{mm}^4$
- $I_{x,\text{hole}} = \frac{1}{4}\pi(25)^4 + \pi(25)^2(75)^2 = 11.352 \times 10^6\ \text{mm}^4$
- $I_x = (112.500 - 11.352) \times 10^6 = \boxed{101 \times 10^6\ \text{mm}^4}$

**6. Z-section principal moments and Mohr's Circle**

- $I_x = 2.90 \times 10^9\ \text{mm}^4,\ I_y = 5.60 \times 10^9\ \text{mm}^4,\ I_{xy} = -3.00 \times 10^9\ \text{mm}^4$
- $a = (2.90 + 5.60)/2 = 4.25 \times 10^9\ \text{mm}^4$
- $R = \sqrt{(-1.35)^2 + (-3.00)^2} \times 10^9 = 3.2898 \times 10^9\ \text{mm}^4$
- $I_{\max} = (4.25 + 3.2898) \times 10^9 = \boxed{7.54 \times 10^9\ \text{mm}^4}$, $I_{\min} = (4.25 - 3.2898) \times 10^9 = \boxed{0.960 \times 10^9\ \text{mm}^4}$
- $2\theta_{p1} = 180^\circ - \sin^{-1}(3.00/3.2898) = 114.23^\circ\ \text{CCW} \implies \boxed{\theta_{p1} = 57.1^\circ\ \text{CCW},\ \theta_{p2} = -32.9^\circ}$

**7. Two-rod T-pendulum mass inertia (each rod $2\ \text{ft}$, $10\ \text{lb}$, pinned at $O$)**

- $m_{\text{rod}} = (10\ \text{lb}) / (32.2\ \text{ft/s}^2) = 0.31056\ \text{slug}$
- $(I_{OA})_O = \frac{1}{3}(0.31056)(2)^2 = 0.4141\ \text{slug}\cdot\text{ft}^2$
- $(I_{BC})_O = \frac{1}{12}(0.31056)(2)^2 + (0.31056)(2)^2 = 1.3458\ \text{slug}\cdot\text{ft}^2$
- $I_O = 0.4141 + 1.3458 = \boxed{1.76\ \text{slug}\cdot\text{ft}^2}$
- $I_G = 1.7598 - (0.62112\ \text{slug})(1.50\ \text{ft})^2 = \boxed{0.362\ \text{slug}\cdot\text{ft}^2}$

## 4. Traps

- Applying $I = I_1 + Ad^2$ between two non-centroidal axes. Always start at the centroidal axis $\bar{I}$ (for a triangle, shift to $\bar{I} = bh^3/36$ before shifting to the apex).
- Confusing area inertia ($\text{in.}^4, \text{mm}^4$) with mass inertia ($\text{kg}\cdot\text{m}^2, \text{slug}\cdot\text{ft}^2$). A rod question asking for $\text{in.}^4$ wants $\pi d^4/64$ and ignores rod length.
- Plugging weight $W$ in $\text{lb}_f$ straight in as mass $m$. Divide by $g = 32.2\ \text{ft/s}^2$ first.
- Measuring triangle or semicircle centroids from the wrong edge: $h/3$ is from the base, and $4r/(3\pi)$ is from the flat diameter.
- Dropping signs on negative cutout areas or coordinates in composite tables, or dropping signs on $d_x, d_y$ in $I_{xy} = \bar{I}_{x'y'} + Ad_x d_y$.
- Mixing up Parabola Type 1 (spandrel, $A = bh/3$, $I_x = bh^3/21$) and Type 2 (half-segment, $A = 2bh/3$, $I_x = 2bh^3/7$).
- Using degrees instead of radians in Pappus-Guldinus and circular-sector formulas, or revolving an area about an axis that cuts through its interior.
- Halving Mohr's Circle angle $2\theta_p$ wrong or rotating in the opposite sense. Move $\theta_p$ in the same direction (CCW or CW) as $2\theta_p$.
- Computing centroidal $I_x$ of a T-beam or other asymmetric section before locating $\bar{y}$.
- Mixing $\text{kgf}$ and $\text{kN}$ in hydrostatic pressure ($\gamma_w = 9.81\ \text{kN/m}^3$ for $\text{kN}$, $1000\ \text{kgf/m}^3$ for $\text{kgf}$).
