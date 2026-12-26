---
type: drill-set
generated: drill_to_md
drill: stat-force-vectors-and-particle
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Force Vectors and Particle Equilibrium"
companion: "[[Force Vectors and Particle Equilibrium - Reviewer]]"
tags:
  - drill
---
# Force Vectors and Particle Equilibrium - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Force Vectors and Particle Equilibrium - Reviewer]].

## Formulas from memory

> [!question]- FVPF1. Newton's Second Law and weight formulas in SI/FPS and English Engineering (`lbm` with $g_c$)
> $$\mathbf{F} = m\mathbf{a}, \qquad W = mg \text{ (SI, FPS)}, \qquad W = \frac{mg}{g_c} \text{ (English Eng.)}$$ with $g = 9.81\text{ m/s}^2 = 32.2\text{ ft/s}^2$ and $g_c = 32.174\text{ lbm}\cdot\text{ft}/(\text{lbf}\cdot\text{s}^2)$.

> [!question]- FVPF2. Direct FPS-SI and Philippine board conversion factors for `lb`, `slug`, `ft`, `kgf`, and `kip`
> $1\text{ lb} = 4.448\text{ N}$, $1\text{ slug} = 14.59\text{ kg} = 32.174\text{ lbm}$, $1\text{ ft} = 0.3048\text{ m}$, $1\text{ kgf} = 9.81\text{ N}$, and $1\text{ kip} = 1000\text{ lb}$.

> [!question]- FVPF3. Component of weight $W$ tending to move a block down a smooth ramp inclined at angle $\theta$ from the horizontal
> $$F_{\text{down}} = W\sin\theta$$ with $F_{\text{down}}$ and $W$ in matching force units ($\text{N}$, $\text{kN}$, $\text{lbf}$, or $\text{kgf}$).

> [!question]- FVPF4. Law of Cosines and Law of Sines for an oblique force triangle with sides $A, B, C$ and opposite interior angles $a, b, c$
> $$C = \sqrt{A^2 + B^2 - 2AB\cos c}, \qquad \frac{A}{\sin a} = \frac{B}{\sin b} = \frac{C}{\sin c}$$ When using the tail-to-tail angle $\theta_{\text{tail}} = 180^\circ - c$, the cosine term becomes $+2AB\cos\theta_{\text{tail}}$.

> [!question]- FVPF5. 2D coplanar resultant magnitude $F_R$ and reference angle $\theta_{\text{ref}}$ from scalar component sums
> $$F_{Rx} = \sum F_x, \quad F_{Ry} = \sum F_y, \quad F_R = \sqrt{F_{Rx}^2 + F_{Ry}^2}, \quad \theta_{\text{ref}} = \tan^{-1}\left|\frac{F_{Ry}}{F_{Rx}}\right|$$ Assign the quadrant from the signs of $(F_{Rx}, F_{Ry})$.

> [!question]- FVPF6. 2D rectangular force components using a similar slope triangle with horizontal leg $a$, vertical leg $b$, and hypotenuse $c = \sqrt{a^2 + b^2}$
> $$F_x = \pm F\left(\frac{a}{c}\right), \qquad F_y = \pm F\left(\frac{b}{c}\right)$$ with signs set by the arrowhead sense of $\mathbf{F}$.

> [!question]- FVPF7. 3D Cartesian magnitude $A$, unit vector $\mathbf{u}_A$, and direction-cosine identity
> $$A = \sqrt{A_x^2 + A_y^2 + A_z^2}, \qquad \mathbf{u}_A = \frac{\mathbf{A}}{A} = \cos\alpha\,\mathbf{i} + \cos\beta\,\mathbf{j} + \cos\gamma\,\mathbf{k}, \qquad \cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$$ with $\alpha, \beta, \gamma \in [0^\circ, 180^\circ]$ from $+x, +y, +z$.

> [!question]- FVPF8. 3D position vector $\mathbf{r}_{AB}$ from tail $A$ to head $B$ and force vector $\mathbf{F}$ directed along line $AB$
> $$\mathbf{r}_{AB} = (x_B - x_A)\mathbf{i} + (y_B - y_A)\mathbf{j} + (z_B - z_A)\mathbf{k}, \qquad \mathbf{F} = F\mathbf{u}_{AB} = F\frac{\mathbf{r}_{AB}}{r_{AB}}$$ using head-minus-tail coordinates.

> [!question]- FVPF9. Dot product of two 3D vectors $\mathbf{A}$ and $\mathbf{B}$, angle $\theta$ between them, and orthogonality test
> $$\mathbf{A}\cdot\mathbf{B} = A_x B_x + A_y B_y + A_z B_z = AB\cos\theta, \qquad \theta = \cos^{-1}\left(\frac{\mathbf{A}\cdot\mathbf{B}}{AB}\right)$$ Two nonzero vectors are orthogonal ($\theta = 90^\circ$) if and only if $\mathbf{A}\cdot\mathbf{B} = 0$.

> [!question]- FVPF10. Scalar projection $A_a$, vector projection $\mathbf{A}_a$, and perpendicular magnitude $A_\perp$ of $\mathbf{A}$ onto line $a$-$a$ (unit vector $\mathbf{u}_a$)
> $$A_a = \mathbf{A}\cdot\mathbf{u}_a, \qquad \mathbf{A}_a = A_a\mathbf{u}_a, \qquad A_\perp = \sqrt{A^2 - A_a^2}$$

> [!question]- FVPF11. Linearly elastic spring force $F$ in terms of stiffness $k$, deformed length $l$, and unstretched length $l_0$
> $$F = ks, \qquad s = l - l_0$$ with $k$ in $\text{N/m}$ (or $\text{lb/ft}$) and deformation $s$ in $\text{m}$ (or $\text{ft}$).

> [!question]- FVPF12. Scalar particle equilibrium equations (2D and 3D) and Lami's Theorem for three concurrent coplanar forces
> 2D: $$\sum F_x = 0, \quad \sum F_y = 0$$ 3D: add $$\sum F_z = 0$$ Lami's Theorem (3 concurrent coplanar forces): $$\frac{F_1}{\sin\alpha} = \frac{F_2}{\sin\beta} = \frac{F_3}{\sin\gamma}$$ where $\alpha, \beta, \gamma$ are the angles opposite $F_1, F_2, F_3$.


## Problems with fresh numbers

### FVPP1

A screw eye is subjected to two concurrent forces: $F_1 = 80\text{ N}$ directed at $20^\circ$ above the $+x$ axis, and $F_2 = 150\text{ N}$ directed at $10^\circ$ to the right of the $+y$ axis.

> [!question]- Part 1. Find the magnitude of the resultant force $F_R$ in $\text{N}$ using the parallelogram law and Law of Cosines.
> **Hint**
>
> The interior angle opposite $F_R$ in the head-to-tail triangle is $\psi = 180^\circ - (90^\circ - \theta_1 - \theta_2) = 90^\circ + \theta_1 + \theta_2$.
>
> **Work**
>
> $\psi = 90^\circ + 20^\circ + 10^\circ = 120^\circ$; $F_R = \sqrt{80^2 + 150^2 - 2(80)(150)\cos 120^\circ} = 202.2\text{ N}$
>
> **Answer:** $F_R = 202.2$ N

> [!question]- Part 2. Find the direction angle $\phi$ of $\mathbf{F}_R$ measured counterclockwise from the $+x$ axis (in degrees).
> **Hint**
>
> Use the Law of Sines $\sin\theta = (F_2 / F_R)\sin\psi$, then add $\theta_1$.
>
> **Work**
>
> $\theta = \sin^{-1}\left(\frac{150\sin 120^\circ}{202.24}\right) = 39.97^\circ$; $\phi = 39.97^\circ + 20^\circ = 60.0^\circ$
>
> **Answer:** $phi = 59.97$ deg

### FVPP2

Two coplanar forces act at a pin: $F_1 = 220\text{ N}$ at $40^\circ$ and $F_2 = 500\text{ N}$ at $125^\circ$, both angles measured counterclockwise from the $+x$ axis.

> [!question]- Part 1. Compute the scalar $x$-component $F_{Rx}$ (include the minus sign) and resultant magnitude $F_R$, both in $\text{N}$.
> **Hint**
>
> Sum $F_{Rx} = F_1\cos\theta_1 + F_2\cos\theta_2$ and $F_{Ry} = F_1\sin\theta_1 + F_2\sin\theta_2$.
>
> **Work**
>
> $F_{Rx} = 220\cos 40^\circ + 500\cos 125^\circ = -118.26\text{ N}$; $F_{Ry} = 220\sin 40^\circ + 500\sin 125^\circ = 550.99\text{ N}$; $F_R = \sqrt{(-118.26)^2 + (550.99)^2} = 563.5\text{ N}$
>
> **Answer:** $F_Rx = -118.26$ N; $F_R = 563.5$ N

> [!question]- Part 2. Determine the true direction angle $\theta_R$ measured counterclockwise from the $+x$ axis (in degrees).
> **Hint**
>
> Because $F_{Rx} < 0$ and $F_{Ry} > 0$, the resultant lies in Quadrant II: $\theta_R = 180^\circ - \tan^{-1}(F_{Ry}/|F_{Rx}|)$.
>
> **Work**
>
> $\theta_{\text{ref}} = \tan^{-1}(550.99/|-118.26|) = 77.89^\circ$; $\theta_R = 180^\circ - 77.89^\circ = 102.1^\circ$
>
> **Answer:** $theta_R = 102.1$ deg

### FVPP3

A 3D force $F = 210\text{ lb}$ acts at an elevation angle of $55^\circ$ above the horizontal $x$-$y$ plane. Its horizontal projection $F'$ lies in the $+x, -y$ quadrant at $25^\circ$ clockwise from the $+x$ axis.

> [!question]- Part 1. Find the Cartesian components $F_x$ and $F_y$ in $\text{lb}$ (keep the negative sign on $F_y$).
> **Hint**
>
> Resolve first into $F' = F\cos\phi$ in the $x$-$y$ plane, then $F_x = F'\cos\theta$ and $F_y = -F'\sin\theta$.
>
> **Work**
>
> $F' = 210\cos 55^\circ = 120.45\text{ lb}$; $F_x = (120.45)\cos 25^\circ = 109.17\text{ lb}$; $F_y = -(120.45)\sin 25^\circ = -50.90\text{ lb}$
>
> **Answer:** $F_x = 109.17$ lb; $F_y = -50.90$ lb

> [!question]- Part 2. Find the coordinate direction angle $\beta$ measured from the $+y$ axis (in degrees).
> **Hint**
>
> Use $\beta = \cos^{-1}(F_y / F)$; a negative $F_y$ gives an obtuse angle in $(90^\circ, 180^\circ)$.
>
> **Work**
>
> $\beta = \cos^{-1}(-50.90/210) = 104.0^\circ$
>
> **Answer:** $beta = 104.0$ deg

### FVPP4

Two roof cables exert forces $F_{AB} = 100\text{ N}$ and $F_{AC} = 90\text{ N}$ on a wall hook at $A(0, 0, 6\text{ m})$. Cable $AB$ anchors at $B(5\text{ m}, 0, 0)$ and cable $AC$ anchors at $C(5\text{ m}, 4\text{ m}, 0)$.

> [!question]- Part 1. Compute the resultant components $F_{Rx}$ and $F_{Rz}$ in $\text{N}$ (keep the negative sign on $F_{Rz}$).
> **Hint**
>
> Form head-minus-tail vectors $\mathbf{r}_{AB} = x_B\mathbf{i} - z_A\mathbf{k}$ and $\mathbf{r}_{AC} = x_B\mathbf{i} + y_C\mathbf{j} - z_A\mathbf{k}$, then scale each by $F/r$.
>
> **Work**
>
> $r_{AB} = 7.810\text{ m}$, $r_{AC} = 8.775\text{ m}$; $F_{Rx} = 100(5/7.810) + 90(5/8.775) = 115.3\text{ N}$; $F_{Rz} = -100(6/7.810) - 90(6/8.775) = -138.4\text{ N}$
>
> **Answer:** $F_Rx = 115.3$ N; $F_Rz = -138.4$ N

> [!question]- Part 2. Find the magnitude of the 3D resultant force $F_R$ in $\text{N}$.
> **Hint**
>
> Include $F_{Ry} = F_{AC}(y_C/r_{AC})$ in $F_R = \sqrt{F_{Rx}^2 + F_{Ry}^2 + F_{Rz}^2}$.
>
> **Work**
>
> $F_{Ry} = 41.0\text{ N}$; $F_R = \sqrt{(115.3)^2 + (41.0)^2 + (-138.4)^2} = 184.7\text{ N}$
>
> **Answer:** $F_R = 184.7$ N

### FVPP5

At pipe joint $B$, segment $BA$ has position vector $\mathbf{r}_{BA} = (-1\mathbf{i} - 4\mathbf{j} + 3\mathbf{k})\text{ ft}$ and cable $BC$ has position vector $\mathbf{r}_{BC} = (-3\mathbf{j} + 2\mathbf{k})\text{ ft}$ carrying tension $F = 120\text{ lb}$ along $BC$.

> [!question]- Part 1. Find the angle $\theta$ between cable $BC$ and pipe segment $BA$ (in degrees).
> **Hint**
>
> Use $\cos\theta = (\mathbf{r}_{BA}\cdot\mathbf{r}_{BC})/(r_{BA}\,r_{BC})$.
>
> **Work**
>
> $r_{BA} = 5.099\text{ ft}$, $r_{BC} = 3.606\text{ ft}$, $\mathbf{r}_{BA}\cdot\mathbf{r}_{BC} = (4)(3) + (3)(2) = 18$; $\theta = \cos^{-1}(18/(5.099\times 3.606)) = 11.74^\circ$
>
> **Answer:** $theta = 11.74$ deg

> [!question]- Part 2. Compute the scalar projection $F_{BA}$ of force $F$ parallel to pipe $BA$ (in $\text{lb}$).
> **Hint**
>
> Multiply $F$ by $\cos\theta$ (equivalently $\mathbf{F}\cdot\mathbf{u}_{BA}$).
>
> **Work**
>
> $F_{BA} = (120\text{ lb})(0.9791) = 117.49\text{ lb}$
>
> **Answer:** $F_BA = 117.49$ lb

### FVPP6

A lamp of mass $m = 18\text{ kg}$ hangs at ring $A$ from cord $AC$ inclined at $30^\circ$ above $-x$ and horizontal spring $AB$ ($k = 550\text{ N/m}$, unstretched length $l_0 = 0.3\text{ m}$). The horizontal distance between wall mounts $C$ and $B$ is $L = 2.5\text{ m}$. Use $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the spring tension $T_{AB}$ (in $\text{N}$) and spring stretch $s_{AB}$ (in $\text{m}$).
> **Hint**
>
> From $\sum F_y = 0$, $T_{AC} = W/\sin\theta$; from $\sum F_x = 0$, $T_{AB} = T_{AC}\cos\theta$; then $s_{AB} = T_{AB}/k$.
>
> **Work**
>
> $W = (18)(9.81) = 176.58\text{ N}$; $T_{AC} = 176.58/\sin 30^\circ = 353.16\text{ N}$; $T_{AB} = 353.16\cos 30^\circ = 305.85\text{ N}$; $s_{AB} = 305.85/550 = 0.5561\text{ m}$
>
> **Answer:** $T_AB = 305.85$ N; $s_AB = 0.5561$ m

> [!question]- Part 2. Determine the required length of cord $AC$ in $\text{m}$.
> **Hint**
>
> Add $l_{AB} = l_0 + s_{AB}$, then use horizontal span geometry $L = l_{AC}\cos\theta + l_{AB}$.
>
> **Work**
>
> $l_{AB} = 0.3 + 0.5561 = 0.8561\text{ m}$; $l_{AC} = (2.5 - 0.8561)/\cos 30^\circ = 1.898\text{ m}$
>
> **Answer:** $l_AC = 1.898$ m

### FVPP7

A load $W = 300\text{ lb}$ hangs from the midpoint of a rope stretched between two rigid walls $38\text{ ft}$ apart, producing a midpoint sag of $d = 4.0\text{ ft}$.

> [!question]- Part 1. Find the tension $T$ in each half of the rope (in $\text{lb}$).
> **Hint**
>
> By symmetry both halves carry equal tension $T$ along a right triangle of horizontal leg $L/2$ and vertical leg $d$: $2T(d/L_{\text{half}}) = W$.
>
> **Work**
>
> $L_{\text{half}} = \sqrt{(19.0)^2 + (4.0)^2} = 19.416\text{ ft}$; $T = \frac{300}{2}\left(\frac{19.416}{4.0}\right) = 728.12\text{ lb}$
>
> **Answer:** $T = 728.12$ lb

> [!question]- Part 2. Find the total length of the rope $L_{\text{tot}}$ in $\text{ft}$.
> **Hint**
>
> Double the half-rope hypotenuse $L_{\text{half}}$.
>
> **Work**
>
> $L_{\text{tot}} = 2(19.416) = 38.83\text{ ft}$
>
> **Answer:** $L_tot = 38.83$ ft

### FVPP8

A crate of weight $W = 130\text{ lb}$ hangs from ring $A(0, 0, 0)$ supported by horizontal cable $AD$ along $+x$ and two symmetric cables anchored at $B(-5\text{ ft}, -6\text{ ft}, 8\text{ ft})$ and $C(-5\text{ ft}, 6\text{ ft}, 8\text{ ft})$.

> [!question]- Part 1. Find the tension $F_B$ (equal to $F_C$ by $y$-symmetry) in $\text{lb}$.
> **Hint**
>
> Write $\sum F_y = 0 \implies F_B = F_C$, then $\sum F_z = 0 \implies 2F_B(z_0/r) = W$.
>
> **Work**
>
> $r = \sqrt{5^2 + 6^2 + 8^2} = 11.180\text{ ft}$; $F_B = F_C = \frac{130(11.180)}{2(8)} = 90.84\text{ lb}$
>
> **Answer:** $F_B = 90.84$ lb

> [!question]- Part 2. Find the tension $F_D$ in the horizontal cable along $+x$ (in $\text{lb}$).
> **Hint**
>
> From $\sum F_x = 0$, $F_D = 2F_B(x_0/r) = W x_0 / z_0$.
>
> **Work**
>
> $F_D = 2(90.84)\left(\frac{5}{11.180}\right) = 81.25\text{ lb}$
>
> **Answer:** $F_D = 81.25$ lb


## Terms

> [!question]- FVPT1. Statics vs. dynamics (kinematics and kinetics)
> Statics analyzes rigid bodies at rest or moving at constant velocity (zero acceleration); dynamics analyzes accelerated motion, split into kinematics (geometry of motion) and kinetics (forces causing motion).

> [!question]- FVPT2. Particle (mechanics idealization)
> A body whose mass is retained while its physical size and shape are neglected because all forces pass through a single common point, removing rotational moments from the analysis.

> [!question]- FVPT3. Rigid body and concentrated force
> A rigid body is a collection of particles that stay at fixed distances from each other under load; a concentrated force idealizes a load at a single point when the contact area is small compared with the body.

> [!question]- FVPT4. Concurrent, coplanar, and collinear force systems
> Concurrent forces have lines of action meeting at one common point, coplanar forces lie in the same plane, and collinear forces share the same line of action.

> [!question]- FVPT5. Scalar vs. vector quantity
> A scalar is completely specified by magnitude (mass, time, length, speed); a vector requires magnitude, line of action, and arrowhead sense (force, position, displacement, moment).

> [!question]- FVPT6. Coordinate direction angles ($\alpha, \beta, \gamma$) and direction cosines
> Angles in $[0^\circ, 180^\circ]$ measured from the positive $x, y, z$ axes to the tail of a 3D vector; their cosines equal the components of the unit vector $\mathbf{u}_A = \mathbf{A}/A$.

> [!question]- FVPT7. Position vector ($\mathbf{r}_{AB}$)
> A directed length vector from tail $A$ to head $B$ obtained by head-minus-tail coordinate subtraction: $\mathbf{r}_{AB} = \mathbf{r}_B - \mathbf{r}_A$.

> [!question]- FVPT8. Free-body diagram (FBD)
> An isolated sketch of a particle freed from all supports, showing every active force (weight, applied loads) and reactive force (tensions, spring forces, normal reactions) acting directly on it.

> [!question]- FVPT9. Idealized cable and frictionless pulley
> An inextensible, weightless cable carries tension (pulling force) only along its line of action; passing continuously over a frictionless pulley keeps the tension $T$ constant on both sides regardless of wrap angle.

> [!question]- FVPT10. Smooth contact surface and scalar triple product
> A smooth surface has zero friction and exerts only a normal force $\mathbf{N}$ perpendicular to the tangent surface toward the body. The scalar triple product $(\mathbf{A}\times\mathbf{B})\cdot\mathbf{C}$ is the $3\times 3$ determinant of the three vectors' components.


## Theory check

> [!question]- FVPC1. Why can a parallelogram-law component $F_u$ be larger than the resultant $F$ itself, whereas an orthogonal projection $F_a = \mathbf{F}\cdot\mathbf{u}_a$ cannot exceed $F$?
> Parallelogram resolution along non-orthogonal $u$-$v$ axes forms an oblique triangle where the side opposite an obtuse angle can exceed $F$; an orthogonal projection forms a right triangle with hypotenuse $F$, so $|F_a| = |F\cos\theta| \le F$.

> [!question]- FVPC2. Two forces give $F_{Rx} = -135.7\text{ N}$ and $F_{Ry} = +303.5\text{ N}$, and a calculator outputs $\tan^{-1}(303.5/-135.7) = -65.9^\circ$. What went wrong and what is the true angle?
> The calculator returns the principal angle in Quadrant IV, whereas negative $F_{Rx}$ and positive $F_{Ry}$ lie in Quadrant II; the true angle from $+x$ is $180^\circ - 65.9^\circ = 114.1^\circ$.

> [!question]- FVPC3. Can a 3D vector exist with $\alpha = 60^\circ, \beta = 45^\circ$? What about $\alpha = 40^\circ, \beta = 40^\circ$?
> For $60^\circ$ and $45^\circ$: $\cos^2 60^\circ + \cos^2 45^\circ = 0.75 \le 1$, so $\gamma = 60^\circ$ or $120^\circ$ (valid). For $40^\circ$ and $40^\circ$: $2\cos^2 40^\circ \approx 1.174 > 1$, so no such vector exists.

> [!question]- FVPC4. What happens if you compute $\mathbf{r}_A - \mathbf{r}_B$ instead of $\mathbf{r}_B - \mathbf{r}_A$ for a cable pulling on node $A$?
> You reverse the unit vector $\mathbf{u}$, turning a tensile pull (from $A$ toward $B$) into a compressive push (from $B$ toward $A$), which flips every sign in that cable's column and yields a negative tension scalar.

> [!question]- FVPC5. A spring of stiffness $k = 400\text{ N/m}$ and unstretched length $l_0 = 0.5\text{ m}$ measures $0.8\text{ m}$ in equilibrium. Which length enters $F = ks$, and what is $F$?
> Only the deformation $s = l - l_0 = 0.8 - 0.5 = 0.3\text{ m}$ enters $F = ks$, giving $F = 120\text{ N}$ (never plug in the total length $0.8\text{ m}$).

> [!question]- FVPC6. Why does a continuous cable over a frictionless pulley carry equal tension $T$ on both sides even when the two branches leave at different angles?
> Because the pulley is frictionless, it exerts no tangential force on the rope; equilibrium of the rope segment around the rim requires equal tension $T$ throughout the continuous cord.

> [!question]- FVPC7. When should you keep Philippine board forces in `kg` (`kgf`) versus multiplying mass in `kg` by $g = 9.81\text{ m/s}^2$?
> Keep `kg` (`kgf`) throughout a homogeneous force-only problem when loads and answer choices are in `kg`; multiply mass in `kg` by $9.81\text{ m/s}^2$ when working in SI (`N` or `kN`) or mixing with $\text{N}\cdot\text{m}$.

> [!question]- FVPC8. Why can't transverse/azimuth angles (like $60^\circ$ above the $x$-$y$ plane and $45^\circ$ from $+x$) be plugged directly into $\cos\alpha\,\mathbf{i} + \cos\beta\,\mathbf{j} + \cos\gamma\,\mathbf{k}$?
> Transverse and elevation/azimuth angles are measured to a plane and its projection, not directly from the positive $x, y, z$ axes to the 3D vector itself; you must resolve in two orthogonal steps first.
