---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Statics: force systems & equilibrium"
drill: stat-force-system-resultants
board-subject: MESL
tags:
  - statics
  - force-system-resultants
  - moments-and-couples
  - resultants-and-components
  - distributed-loads
  - reviewer
---

# Force System Resultants - Reviewer

> [!abstract] What this lesson asks for
> - Compute 2D scalar moments about a point using perpendicular moment arms or Varignon's Theorem.
> - Evaluate 3D moment vectors about a point with the cross product determinant $\mathbf{M}_O = \mathbf{r} \times \mathbf{F}$ and transmissibility.
> - Project a force moment onto an arbitrary axis or diagonal using the scalar triple product $M_a = \mathbf{u}_a \cdot (\mathbf{r} \times \mathbf{F})$.
> - Add couple moments as free vectors and shift a force to absorb a couple.
> - Reduce coplanar and 3D force-couple systems to an equivalent system at $O$, a single resultant force, or a wrench.
> - Replace uniform, triangular, trapezoidal, parabolic, and pressure-based distributed loads with one resultant at the area centroid.

Full treatment, derivations and every worked step: [[Force System Resultants]].

## 1. Terms

- **Moment of a force ($M_O$):** The rotational tendency of a force about a point $O$, measured by force magnitude times the perpendicular distance to its line of action. In 2D, counterclockwise rotation ($+\mathbf{k}$) is positive by the right-hand rule.
- **Moment arm ($d$):** The shortest perpendicular distance from moment center $O$ to the extended line of action of force $\mathbf{F}$. If the line of action passes through $O$, then $d = 0$ and $M_O = 0$.
- **Varignon's Theorem (Principle of Moments):** The moment of a force about a point equals the sum of the moments of its rectangular components about that same point. It replaces slanted lever-arm geometry with $x$ and $y$ coordinates.
- **Principle of Transmissibility:** A force is a sliding vector, so moving it anywhere along its infinite line of action does not change its external moment about any point. In 3D, pick the endpoint on the line of action with the most zero coordinates for $\mathbf{r}$.
- **Cross product ($\mathbf{A} \times \mathbf{B}$):** A vector perpendicular to both $\mathbf{A}$ and $\mathbf{B}$ with magnitude $AB\sin\theta$ and direction given by curling the right-hand fingers from $\mathbf{A}$ to $\mathbf{B}$. It is anti-commutative: $\mathbf{r} \times \mathbf{F} = -(\mathbf{F} \times \mathbf{r})$.
- **Moment about a specified axis ($M_a$):** The component of $\mathbf{M}_O = \mathbf{r} \times \mathbf{F}$ projected onto the unit vector $\mathbf{u}_a$ along a constrained line such as a hinge or shaft. A force that intersects or runs parallel to axis $a$ produces zero moment about it.
- **Couple:** Two parallel, equal, opposite, non-collinear forces separated by distance $d$. A couple produces zero net force and pure rotation, so its moment vector is a free vector that can be moved anywhere on the rigid body without adding an extra moment.
- **Equivalent force-couple system:** A single resultant force $\mathbf{F}_R$ at reference point $O$ paired with a resultant couple moment $(\mathbf{M}_R)_O$ that gives the same external translation, rotation, and support reactions as the original loads.
- **Wrench (screw):** The simplest equivalent form of a general 3D force-couple system when $\mathbf{F}_R$ and $(\mathbf{M}_R)_O$ are not perpendicular. It consists of $\mathbf{F}_R$ and a collinear couple $\mathbf{M}_\parallel$ acting along the same axis through point $P$.
- **Distributed load intensity ($w(x)$):** Load per unit length along a beam, found from surface pressure $p(x)$ multiplied by constant width $b$. It reduces to one force equal to the load-diagram area acting through its centroid.

## 2. Formulas

### Moments and Varignon's Theorem

$$M_O = F,d = F(r\sin\theta), \qquad (M_R)_O = \sum F,d \quad (\text{CCW } +)$$

$$M_O = F_y x - F_x y \quad (\text{2D Varignon, CCW } +)$$

$$\mathbf{M}_O = \mathbf{r} \times \mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \ r_x & r_y & r_z \ F_x & F_y & F_z \end{vmatrix} = (r_y F_z - r_z F_y)\mathbf{i} - (r_x F_z - r_z F_x)\mathbf{j} + (r_x F_y - r_y F_x)\mathbf{k}$$

- Cyclic products: $\mathbf{i} \times \mathbf{j} = \mathbf{k}$, $\mathbf{j} \times \mathbf{k} = \mathbf{i}$, $\mathbf{k} \times \mathbf{i} = \mathbf{j}$; reversing any pair flips the sign.
- Units: $F$ in $\text{N}$ or $\text{lb}_f$; $r, d$ in $\text{m}$ or $\text{ft}$; $M_O$ in $\text{N}\cdot\text{m}$ or $\text{lb}_f\cdot\text{ft}$.

![[stat-2-01.png|420]]
*Moment representations: (a) scalar moment arm, (b) 3D cross product, and (c) Varignon's Theorem components. Source pack Fig. 1 (Hibbeler §§4.1-4.4).*

### Moment About a Specified Axis

$$M_a = F,d_a = \mathbf{u}_a \cdot (\mathbf{r} \times \mathbf{F}) = \begin{vmatrix} u_{ax} & u_{ay} & u_{az} \ r_x & r_y & r_z \ F_x & F_y & F_z \end{vmatrix}, \qquad \mathbf{M}_a = M_a,\mathbf{u}_a$$

- $\mathbf{u}_a = \mathbf{r}_{AB} / |\mathbf{r}_{AB}|$ is dimensionless; $\mathbf{r}$ runs from any point on axis $a$ to any point on $\mathbf{F}$.

![[stat-2-02.png|420]]
*Projection of $\mathbf{M}_O$ onto axis unit vector $\mathbf{u}_a$ and cube diagonal geometry. Source pack Fig. 2 (Hibbeler §4.5; DAY 19 Lec #5).*

### Couples, Force-Couple Systems, and Wrench Reduction

$$M = F,d \quad (\text{scalar couple}), \qquad \mathbf{M} = \mathbf{r} \times \mathbf{F}, \qquad \mathbf{M}_R = \sum \mathbf{M}_i$$

$$\mathbf{F}_R = \sum \mathbf{F}, \qquad (\mathbf{M}_R)_O = \sum (\mathbf{r} \times \mathbf{F}) + \sum \mathbf{M}$$

$$R = \sqrt{\left(\sum F_x\right)^2 + \left(\sum F_y\right)^2}, \qquad \theta = \tan^{-1}!\left(\frac{\sum F_y}{\sum F_x}\right) \text{ (quadrant-checked)}$$

- 3D direction cosines (Capote & Mandawe p. 343): $\cos\alpha = \sum F_x / R$, $\cos\beta = \sum F_y / R$, $\cos\gamma = \sum F_z / R$.
- Single resultant condition: $\mathbf{F}_R \cdot (\mathbf{M}_R)_O = 0$ (always true for concurrent, coplanar, and parallel systems).
- Coplanar beam intercept: $d = |(M_R)_O| / (F_R)_y$ (or $R,d = \sum M_O$ when $R$ is perpendicular to $d$).
- Parallel 3D slab ($F_R$ along $z$): $y = \sum M_x / F_R$ and $x = \sum M_y / F_R$ (check signs with right-hand rule).

$$M_\parallel = (\mathbf{M}_R)O \cdot \mathbf{u}{F_R}, \qquad \mathbf{M}_\parallel = M_\parallel,\mathbf{u}_{F_R}, \qquad \mathbf{M}_\perp = (\mathbf{M}_R)O - \mathbf{M}\parallel, \qquad d = \frac{|\mathbf{M}_\perp|}{F_R}$$

![[stat-2-03.png|420]]
*Couple pair, shifting a central force to absorb a couple, and 3D couple addition. Source pack Fig. 3 (Hibbeler §4.6; DAY 19 Lec #12).*

![[stat-2-04.png|420]]
*Equivalent force-couple reduction at $O$, angle bracket geometry, and wrench offset. Source pack Fig. 4 (Hibbeler §§4.7-4.8; DAY 19 Lec #13).*

### Distributed Loading Reduction

$$w(x) = p(x),b, \qquad F_R = \int_0^L w(x),dx = A, \qquad \bar{x} = \frac{\int_0^L x,w(x),dx}{F_R}$$

| Load shape ($0 \le x \le L$) | $w(x)$ | Resultant $F_R$ | Centroid $\bar{x}$ from $x=0$ |
| :---- | :---- | :---- | :---- |
| Uniform (rectangular) | $w_0$ | $w_0 L$ | $L/2$ |
| Triangular ($0$ at $x=0$) | $w_0(x/L)$ | $\frac{1}{2}w_0 L$ | $\frac{2}{3}L$ ($\frac{1}{3}L$ from tall end) |
| Trapezoidal ($w_1$ to $w_2$) | $w_1 + (w_2 - w_1)(x/L)$ | $\frac{w_1 + w_2}{2} L$ | $\frac{L}{3}\left(\frac{w_1 + 2w_2}{w_1 + w_2}\right)$ |
| Parabolic spandrel | $w_{\max}(x/L)^2$ | $\frac{1}{3}w_{\max} L$ | $\frac{3}{4}L$ |

![[stat-2-05.png|420]]
*Standard distributed load shapes, resultant areas, and centroid locations. Source pack Fig. 5 (Hibbeler §4.9).*

## 3. Worked answers

### 1. Varignon's Theorem in 2D (Hibbeler Ex. 4.6)

Given: $F = 400\ \text{N}$ downward-right at $30^\circ$ from vertical at $(0.4\ \text{m}, -0.2\ \text{m})$. $F_x = (400\ \text{N})\sin 30^\circ = +200.0\ \text{N}$ $F_y = -(400\ \text{N})\cos 30^\circ = -346.41\ \text{N}$ $M_O = F_y x - F_x y = (-346.41\ \text{N})(0.4\ \text{m}) - (200.0\ \text{N})(-0.2\ \text{m}) = -98.56\ \text{N}\cdot\text{m}$ $$\boxed{M_O = 98.6\ \text{N}\cdot\text{m}\ \text{CW}}$$

### 2. Resultant 3D Moment About $O$ (Hibbeler Ex. 4.4)

Given: $\mathbf{F}_1 = {-60\mathbf{i} + 40\mathbf{j} + 20\mathbf{k}}\ \text{lb}$ at $A(0, 5, 0)\ \text{ft}$; $\mathbf{F}_2 = {80\mathbf{i} + 40\mathbf{j} - 30\mathbf{k}}\ \text{lb}$ at $B(4, 5, -2)\ \text{ft}$. $\mathbf{r}_A \times \mathbf{F}_1 = [5(20)-0]\mathbf{i} - [0]\mathbf{j} + [0-5(-60)]\mathbf{k} = {100\mathbf{i} + 300\mathbf{k}}\ \text{lb}\cdot\text{ft}$ $\mathbf{r}_B \times \mathbf{F}_2 = [5(-30)-(-2)(40)]\mathbf{i} - [4(-30)-(-2)(80)]\mathbf{j} + [4(40)-5(80)]\mathbf{k} = {-70\mathbf{i} - 40\mathbf{j} - 240\mathbf{k}}\ \text{lb}\cdot\text{ft}$ $(\mathbf{M}_R)_O = (100-70)\mathbf{i} + (0-40)\mathbf{j} + (300-240)\mathbf{k}$ $$\boxed{(\mathbf{M}_R)_O = {30\mathbf{i} - 40\mathbf{j} + 60\mathbf{k}}\ \text{lb}\cdot\text{ft} \quad (78.1\ \text{lb}\cdot\text{ft})}$$

### 3. Moment About Cube Body Diagonal $AB$ (DAY 19 Lec #5)

Given: Cube of side $a$; axis $AB$ from $(0,0,0)$ to $(a,a,a)$; force $F$ from $(a,a,0)$ to $(0,a,a)$. $\mathbf{u}_{AB} = \frac{1}{\sqrt{3}}(\mathbf{i} + \mathbf{j} + \mathbf{k})$, $\mathbf{r} = a\mathbf{i} + a\mathbf{j}$, $\mathbf{F} = \frac{F}{\sqrt{2}}(-\mathbf{i} + \mathbf{k})$ $M_{AB} = \frac{aF}{\sqrt{6}}\begin{vmatrix} 1 & 1 & 1 \ 1 & 1 & 0 \ -1 & 0 & 1 \end{vmatrix} = \frac{aF}{\sqrt{6}}[1(1) - 1(1) + 1(1)]$ $$\boxed{|M_{AB}| = \frac{1}{\sqrt{6}},aF \approx 0.408,aF}$$

### 4. Shifting a Central Force to Absorb a Couple (DAY 19 Lec #12 / TH #13)

Given: Disk radius $r = 4\ \text{cm}$; $320\ \text{N}$ force at center $O$ at angle $\theta$ above horizontal; $40\ \text{N}$ CCW couple across $8\ \text{cm}$ diameter; replaced by $320\ \text{N}$ at $B(4\ \text{cm}, 0)$. $M_{O,\text{orig}} = (40\ \text{N})(8\ \text{cm}) = +320\ \text{N}\cdot\text{cm}$ $(320\sin\theta\ \text{N})(4\ \text{cm}) = 320\ \text{N}\cdot\text{cm} \implies \sin\theta = 0.2500$ $$\boxed{\theta = 14.48^\circ}$$

### 5. Angle Bracket Equivalent System at $A$ (DAY 19 Lec #13 / TH #41)

Given: $200\ \text{N}$ left at $(0, 13\ \text{cm})$; $150\ \text{N}$ at $3\text{-}4\text{-}5$ slope (left, down) at $(15\ \text{cm}, 0)$; $150\ \text{N}$ up at $(30\ \text{cm}, 6\ \text{cm})$; $50\ \text{N}\cdot\text{m}$ CCW free couple. $(F_R)_x = -200\ \text{N} - 150(3/5)\ \text{N} = -290.0\ \text{N}$ $(F_R)_y = -150(4/5)\ \text{N} + 150\ \text{N} = +30.0\ \text{N}$ $F_R = \sqrt{(-290.0\ \text{N})^2 + (30.0\ \text{N})^2} = 291.55\ \text{N}$ $\theta = 180^\circ - \tan^{-1}(30.0/290.0) = 174.09^\circ$ (Quadrant II) $(M_R)_A = (200\ \text{N})(0.13\ \text{m}) - (120\ \text{N})(0.15\ \text{m}) + (150\ \text{N})(0.30\ \text{m}) + 50\ \text{N}\cdot\text{m} = +103.0\ \text{N}\cdot\text{m}$ $$\boxed{F_R = 292\ \text{N}\ \text{at}\ 174.1^\circ, \quad (M_R)_A = 103\ \text{N}\cdot\text{m}\ \text{CCW}}$$

### 6. Coplanar Beam Single Resultant (Hibbeler Ex. 4.17)

Given: $4\ \text{kN}$ down at $x = 1.5\ \text{m}$; $15\ \text{kN}\cdot\text{m}$ CW couple; $8\ \text{kN}$ at $3\text{-}4\text{-}5$ slope (right, up) at $(4.5\ \text{m}, 0.5\ \text{m})$. $(F_R)_x = 8(3/5)\ \text{kN} = 4.80\ \text{kN}$, $(F_R)_y = -4\ \text{kN} + 8(4/5)\ \text{kN} = +2.40\ \text{kN}$ $F_R = \sqrt{(4.80\ \text{kN})^2 + (2.40\ \text{kN})^2} = 5.367\ \text{kN}$, $\theta = \tan^{-1}(2.40/4.80) = 26.57^\circ$ $(M_R)_O = -(4\ \text{kN})(1.5\ \text{m}) - 15\ \text{kN}\cdot\text{m} - (4.80\ \text{kN})(0.5\ \text{m}) + (6.40\ \text{kN})(4.5\ \text{m}) = +5.40\ \text{kN}\cdot\text{m}$ $d = \frac{5.40\ \text{kN}\cdot\text{m}}{2.40\ \text{kN}} = 2.25\ \text{m}$ $$\boxed{F_R = 5.37\ \text{kN}\ \text{at}\ 26.6^\circ\ \text{above }+x, \quad d = 2.25\ \text{m}\ \text{right of }O}$$

### 7. Trapezoidal Distributed Load (Hibbeler Ex. 4.23)

Given: $9\ \text{ft}$ beam; $100\ \text{lb/ft}$ at wall $A$ ($x = 0$) tapering linearly to $50\ \text{lb/ft}$ at tip $B$. $F_1\text{ (triangle)} = \frac{1}{2}(9\ \text{ft})(100 - 50\ \text{lb/ft}) = 225.0\ \text{lb}$ at $\bar{x}_1 = \frac{1}{3}(9\ \text{ft}) = 3.00\ \text{ft}$ $F_2\text{ (rectangle)} = (9\ \text{ft})(50\ \text{lb/ft}) = 450.0\ \text{lb}$ at $\bar{x}_2 = \frac{1}{2}(9\ \text{ft}) = 4.50\ \text{ft}$ $F_R = 225.0\ \text{lb} + 450.0\ \text{lb} = 675.0\ \text{lb}$ $\bar{x} = \frac{(225.0\ \text{lb})(3.00\ \text{ft}) + (450.0\ \text{lb})(4.50\ \text{ft})}{675.0\ \text{lb}} = \frac{2700\ \text{lb}\cdot\text{ft}}{675.0\ \text{lb}} = 4.00\ \text{ft}$ $$\boxed{F_R = 675\ \text{lb}\ \text{downward at}\ \bar{x} = 4.00\ \text{ft}\ \text{from }A}$$

## 4. Traps

- **Garbled Capote & Mandawe printout (p. 342):** The printed formula displays `R = (2Fx)+(2F)F` and `Rd = 2M` due to missing summation/root symbols. Use $R = \sqrt{(\sum F_x)^2 + (\sum F_y)^2}$ and $Rd = \sum M$.
- **Swapping $\mathbf{r}$ and $\mathbf{F}$ in the cross product:** Putting $\mathbf{F}$ in Row 2 and $\mathbf{r}$ in Row 3 negates all three moment components. Always put position vector $\mathbf{r}$ (from $O$ to the line of action) in Row 2.
- **Dropping the minus sign on the $\mathbf{j}$ cofactor:** In $3\times 3$ determinant expansion, the middle term is $-(r_x F_z - r_z F_x)\mathbf{j}$.
- **Using an unnormalized axis vector in $M_a$:** Putting $\mathbf{r}_{AB}$ instead of $\mathbf{u}_{AB} = \mathbf{r}_{AB}/L_{AB}$ in Row 1 inflates the answer by a factor of $L_{AB}$.
- **Adding couple forces to $\sum \mathbf{F}$:** Equal and opposite parallel forces cancel in $\mathbf{F}_R$. Include couples only in $\sum \mathbf{M}$.
- **Mixing $\text{cm}$ or $\text{mm}$ arms with $\text{N}\cdot\text{m}$ couples:** Convert all lengths to meters before summing moments (DAY 19 #13 mixes cm arms with a $50\ \text{N}\cdot\text{m}$ couple).
- **Quadrant error on $\tan^{-1}(R_y / R_x)$:** A calculator returns $-5.9^\circ$ for $R_x = -290\ \text{N}, R_y = +30\ \text{N}$, which is Quadrant IV. Check component signs to place it in Quadrant II ($174.1^\circ$).
- **Dividing $(M_R)_O$ by $F_R$ instead of $(F_R)_y$ for beam intercept:** On a horizontal beam along $x$, only $(F_R)_y$ creates moment about $O$, so $d = (M_R)_O / (F_R)_y$.
- **Assuming every 3D system reduces to a single force:** Only systems with $\mathbf{F}_R \cdot (\mathbf{M}_R)_O = 0$ reduce to one force. General 3D systems reduce to a wrench.
- **Hibbeler wrench shorthand (p. 179):** The text writes $\mathbf{M}_\parallel = (\mathbf{M}R)\cdot \mathbf{u}{F_R}$ before subtracting $\mathbf{M}_\perp = \mathbf{M}_R - \mathbf{M}_\parallel$. Multiply the scalar dot product by $\mathbf{u}_{F_R}$ first to form the vector $\mathbf{M}_\parallel$.
- **Triangular centroid from the wrong end:** Place the resultant $\frac{1}{3}L$ from the tall side, which is $\frac{2}{3}L$ from the pointed tip.
- **Omitting beam width $b$ on pressure loads:** Multiply pressure $p(x)$ in $\text{Pa}$ ($\text{N/m}^2$) by width $b$ ($\text{m}$) to get line load $w(x)$ in $\text{N/m}$.
- **DAY 19 Lec #5 typo:** The handout prints "moment of F about the diagram AB"; read this as diagonal $AB$ matching the cube figure.
