---
type: drill-set
generated: drill_to_md
drill: def-bending
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Bending"
companion: "[[Bending - Reviewer]]"
tags:
  - drill
---
# Bending - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Bending - Reviewer]].

## Formulas from memory

> [!question]- BDF1. Differential and integral relations between distributed load $w$, shear force $V$, and bending moment $M$ (with $w$ positive downward)
> $$\frac{dV}{dx} = -w, \qquad \frac{dM}{dx} = V, \qquad \Delta V = -\int_{x_1}^{x_2} w\,dx, \qquad \Delta M = \int_{x_1}^{x_2} V\,dx$$

> [!question]- BDF2. Standard maximum bending moments for simply supported, cantilever, and fixed-fixed beams of span $L$ under a central/end point load $P$ or full uniform load $w$
> Simply supported: $PL/4$ (central $P$) and $wL^2/8$ (uniform $w$). Cantilever: $PL$ (end $P$) and $wL^2/2$ (uniform $w$). Fixed-fixed: $PL/8$ (central $P$) and $wL^2/12$ (uniform $w$).

> [!question]- BDF3. Flexure formula linking bending moment $M$, second moment of area $I$, stress $\sigma$, distance $y$, modulus $E$, radius of curvature $\rho$, and section modulus $S$
> $$\frac{M}{I} = \frac{\sigma}{y} = \frac{E}{\rho}, \qquad \sigma = -\frac{My}{I}, \qquad \sigma_{\max} = \frac{Mc}{I} = \frac{M}{S}, \qquad S = \frac{I}{c}$$

> [!question]- BDF4. Section modulus $S = I/c$ for a rectangle ($b \times h$), solid circle ($d$), hollow circle ($D, d$), and ellipse (semi-axes $a$ in depth, $b$ in width)
> $$S_{\text{rect}} = \frac{bh^2}{6}, \qquad S_{\text{circ}} = \frac{\pi d^3}{32}, \qquad S_{\text{tube}} = \frac{\pi(D^4 - d^4)}{32D}, \qquad S_{\text{ellipse}} = \frac{\pi a^2 b}{4}$$

> [!question]- BDF5. Section modulus of a square of side $a$ with sides horizontal vs. rotated 45 degrees (diagonal vertical)
> Sides horizontal: $S = a^3/6$. Rotated 45 degrees (diagonal vertical): $S = \dfrac{a^3}{6\sqrt{2}} \approx 0.1179a^3$ (weaker by $1/\sqrt{2}$).

> [!question]- BDF6. Parallel-axis theorem for second moment of area $I$ and centroid formula $\bar y$ for a built-up section
> $$I = \bar I + A d^2, \qquad \bar y = \frac{\sum A_i y_i}{\sum A_i}$$ where $\bar I$ is the part's centroidal second moment of area and $d$ is the distance between parallel axes.

> [!question]- BDF7. Cantilever beam of uniform strength under end load $P$ at distance $x$ from the free end: depth $h(x)$ for constant width $b$, and width $b(x)$ for constant depth $h$
> Constant width $b$: $$h(x) = \sqrt{\frac{6Px}{b\sigma_{\text{allow}}}}$$ (parabolic). Constant depth $h$: $$b(x) = \frac{6Px}{h^2\sigma_{\text{allow}}}$$ (triangular plan).

> [!question]- BDF8. Transformed-section modular ratio $n$ and bending stresses $\sigma_1$ (base material $E_1$) and $\sigma_2$ (transformed material $E_2$)
> $$n = \frac{E_2}{E_1}, \qquad \sigma_1 = -\frac{My}{I_{\text{tr}}}, \qquad \sigma_2 = -n\frac{My}{I_{\text{tr}}}$$ with the width of material 2 multiplied by $n$ and its depth unchanged.

> [!question]- BDF9. Unsymmetric bending stress $\sigma$ and neutral-axis angle $\alpha$ about principal axes $z$ and $y$ for moment $M$ at angle $\theta$ from the $z$ axis
> $$\sigma = -\frac{M_z y}{I_z} + \frac{M_y z}{I_y}, \qquad \tan\alpha = \frac{I_z}{I_y}\tan\theta$$ where $M_z = M\cos\theta$ and $M_y = M\sin\theta$.

> [!question]- BDF10. Winkler-Bach curved-beam bending stress at radius $r = R_n - y$, plus the inside and outside extreme-fiber forms
> $$e = R - R_n, \qquad \sigma_b = \frac{My}{Ae(R_n - y)}, \qquad \sigma_{bi} = \frac{M y_i}{A e R_i}, \qquad \sigma_{bo} = \frac{M y_o}{A e R_o}$$ with $M$ taken about the centroidal axis, $y_i = R_n - R_i$, and $y_o = R_o - R_n$.

> [!question]- BDF11. Neutral-axis radius $R_n$ of a curved beam for a rectangular section (depth $h$) and a solid circular section (diameter $d$)
> Rectangle: $$R_n = \frac{h}{\ln(R_o / R_i)}$$ Circle: $$R_n = \frac{(\sqrt{R_o} + \sqrt{R_i})^2}{4}$$

> [!question]- BDF12. Yield moment $M_Y$, plastic moment $M_p$, shape factor $f$, and partial-yield moment for a rectangular section (elastic core half-depth $y_Y$)
> $$M_Y = \sigma_Y S, \qquad M_p = \sigma_Y Z, \qquad f = \frac{M_p}{M_Y} = \frac{Z}{S}, \qquad M = M_Y\left[\frac{3}{2} - \frac{1}{2}\left(\frac{y_Y}{c}\right)^2\right]$$ with $f = 1.5$ for a rectangle and $f = 16/(3\pi) \approx 1.70$ for a solid circle.


## Problems with fresh numbers

### BDP1

An overhanging beam has pin support A at $x = 0$ and roller support B at $x = 8$ m, with an overhang extending 3.5 m past B to the free tip. A downward uniform load of $w = 6$ kN/m covers the main span from $x = 0$ to $x = 8$ m, and a downward point load $P = 30$ kN acts at the free tip.

> [!question]- Part 1. Find the maximum positive bending moment $M_{\max}^+$ between A and B (in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> Find $R_B$ from $\Sigma M_A = 0$, then $R_A = wL + P - R_B$. Zero shear occurs at $x = R_A / w$, where $M_{\max}^+ = R_A x - \frac{1}{2}wx^2$.
>
> **Work**
>
> $R_B = \frac{(6)(8)^2/2 + (30)(8 + 3.5)}{ 8 } = 67.12\text{ kN}$, $R_A = 10.88\text{ kN}$. $V = 0$ at $x = 10.88/6 = 1.812\text{ m}$, so $M_{\max}^+ = (10.88)(1.812) - 0.5(6)(1.812)^2 = 9.86\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_max+ = 9.855$ kN*m

> [!question]- Part 2. Find the bending moment $M_B$ at support B (in $\text{kN}\cdot\text{m}$, including its sign) and the inflection point $x_0$ from A where $M = 0$ (in m).
> **Hint**
>
> Take the overhang from the free tip: $M_B = -Pa$. For $0 < x < L$, set $R_A x - \frac{1}{2}wx^2 = 0$ to get $x_0 = 2R_A / w$.
>
> **Work**
>
> $M_B = -(30)(3.5) = -105.00\text{ kN}\cdot\text{m}$. Setting $M(x) = 10.88x - 0.5(6)x^2 = 0$ gives $x_0 = 2(10.88)/6 = 3.62\text{ m}$.
>
> **Answer:** $M_B = -105.00$ kN*m; $x_0 = 3.625$ m

### BDP2

A rectangular timber beam $200$ mm wide by $250$ mm deep spans $5.0$ m between simple supports and carries a concentrated load $P = 14$ kN at midspan. The timber has unit weight $\gamma = 8.5\text{ kN/m}^3$.

> [!question]- Part 1. Find the maximum bending moment at midspan including self-weight (in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> Compute self-weight per meter $w = \gamma A$ (with $A$ in $\text{m}^2$), then add $M = PL/4 + wL^2/8$.
>
> **Work**
>
> $w = (8.5)(200/1000)(250/1000) = 0.4250\text{ kN/m}$. $M = \frac{(14)(5.0)}{4} + \frac{(0.4250)(5.0)^2}{8} = 18.83\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_max = 18.83$ kN*m

> [!question]- Part 2. Find the maximum bending stress $\sigma_{\max}$ (in MPa).
> **Hint**
>
> Use $S = bh^2/6$ in $\text{mm}^3$ and convert $M$ to $\text{N}\cdot\text{mm}$ by multiplying $\text{kN}\cdot\text{m}$ by $10^6$.
>
> **Work**
>
> $S = \frac{(200)(250)^2}{6} = 2,083,333\text{ mm}^3$. $\sigma_{\max} = \frac{18.83 \times 10^6}{ 2,083,333 } = 9.04\text{ MPa}$.
>
> **Answer:** $sigma_max = 9.037$ MPa

### BDP3

A solid circular rocking shaft is simply supported by bearings A and B spaced $900$ mm apart. It carries downward forces $P_1 = 30$ kN at $220$ mm from left bearing A and $P_2 = 35$ kN at $180$ mm from right bearing B. The allowable bending stress is $\sigma_{\text{allow}} = 90$ MPa.

> [!question]- Part 1. Find the governing maximum bending moment in the shaft (in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> Compute reactions $R_A$ and $R_B$, then compare $M_C = R_A a$ and $M_D = R_B b$ (convert $\text{kN}\cdot\text{mm}$ to $\text{kN}\cdot\text{m}$ by dividing by 1000).
>
> **Work**
>
> $R_B = \frac{(30)(220) + (35)(900 - 180)}{ 900 } = 35.33\text{ kN}$, $R_A = 29.67\text{ kN}$. $M_C = 6.527\text{ kN}\cdot\text{m}$, $M_D = 6.360\text{ kN}\cdot\text{m}$, so $M_{\max} = 6.527\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_max = 6.527$ kN*m

> [!question]- Part 2. Find the minimum required shaft diameter $d$ (in mm).
> **Hint**
>
> For a solid circular shaft, $S = \pi d^3 / 32$, so $d = \left(\frac{32 M_{\max}}{\pi \sigma_{\text{allow}}}\right)^{1/3}$ with $M_{\max}$ in $\text{N}\cdot\text{mm}$.
>
> **Work**
>
> $d = \left(\frac{32(6,526,667)}{\pi(90)}\right)^{1/3} = 90.4\text{ mm}$.
>
> **Answer:** $d = 90.40$ mm

### BDP4

A cast-iron T-section has a top flange $120$ mm wide by $24$ mm thick resting on a vertical stem $24$ mm wide by $160$ mm deep. Allowable stresses are $\sigma_t = 35$ MPa in tension and $\sigma_c = 100$ MPa in compression.

> [!question]- Part 1. Find the centroidal second moment of area $I$ about the horizontal neutral axis (in $10^6\text{ mm}^4$).
> **Hint**
>
> Measure $\bar y$ from the bottom of the stem, then apply $I = \sum(\bar I_i + A_i d_i^2)$.
>
> **Work**
>
> $\bar y = 119.43\text{ mm}$, $c_{\text{top}} = 64.57\text{ mm}$. $I = 22.26 \times 10^6\text{ mm}^4$.
>
> **Answer:** $I = 22.26$ 10^6 mm^4

> [!question]- Part 2. Find the maximum allowable positive (sagging) moment $M^+$ and negative (hogging) moment $M^-$ (both as positive magnitudes in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> Sagging puts the bottom stem tip ($c = \bar y$) in tension and top flange ($c = c_{\text{top}}$) in compression; hogging reverses them. Take the smaller of the tension and compression limits for each sign.
>
> **Work**
>
> Sagging: $M^+ = \min(\sigma_t I / \bar y, \sigma_c I / c_{\text{top}}) = 6.52\text{ kN}\cdot\text{m}$. Hogging: $M^- = \min(\sigma_t I / c_{\text{top}}, \sigma_c I / \bar y) = 12.07\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M+ = 6.523$ kN*m; $M- = 12.07$ kN*m

### BDP5

A timber beam $150$ mm wide by $240$ mm deep has a steel plate $60$ mm wide by $12$ mm thick bonded to its underside. Take $E_{\text{timber}} = 10$ GPa and $E_{\text{steel}} = 200$ GPa. The composite beam carries a positive bending moment $M = 12\text{ kN}\cdot\text{m}$.

> [!question]- Part 1. Find the neutral-axis height $\bar y$ measured from the bottom of the steel plate (in mm).
> **Hint**
>
> Use timber as the base material: $n = E_{\text{steel}}/E_{\text{timber}}$, widen the steel strip to $n b_s$ (keeping thickness $t_s$ unchanged), and find the centroid $\bar y$.
>
> **Work**
>
> $n = 200/10 = 20.00$, $b_{s,\text{tr}} = 1,200.0\text{ mm}$. $\bar y = \frac{A_s(6.0) + A_w(132.0)}{A_s + A_w} = 96.00\text{ mm}$.
>
> **Answer:** $y_bar = 96.00$ mm

> [!question]- Part 2. Find the maximum compressive stress in the timber and maximum tensile stress in the steel (in MPa).
> **Hint**
>
> Compute $I_{\text{tr}}$ about $\bar y$, then $\sigma_{\text{timber,max}} = M c_{\text{top}} / I_{\text{tr}}$ and $\sigma_{\text{steel,max}} = n M \bar y / I_{\text{tr}}$.
>
> **Work**
>
> $I_{\text{tr}} = 336,268,800\text{ mm}^4$. $\sigma_{\text{timber,max}} = \frac{(12 \times 10^6)(156.00)}{ 336,268,800 } = 5.57\text{ MPa}$; $\sigma_{\text{steel,max}} = 20.00\frac{(12 \times 10^6)(96.00)}{ 336,268,800 } = 68.5\text{ MPa}$.
>
> **Answer:** $sigma_timber = 5.567$ MPa; $sigma_steel = 68.52$ MPa

### BDP6

A rectangular beam $80$ mm wide by $160$ mm deep carries a bending moment $M = 15.0\text{ kN}\cdot\text{m}$ whose moment vector is inclined at $\theta = 30^\circ$ from the horizontal strong axis $z$.

> [!question]- Part 1. Find the angle $\alpha$ of the neutral axis from the horizontal $z$ axis (in degrees).
> **Hint**
>
> Use $\tan\alpha = (I_z / I_y)\tan\theta$, where $I_z = bh^3/12$ and $I_y = hb^3/12$.
>
> **Work**
>
> $I_z / I_y = (160/80)^2$. $\alpha = \arctan\left(\frac{I_z}{I_y}\tan 30^\circ\right) = 66.59^\circ$.
>
> **Answer:** $alpha = 66.59$ deg

> [!question]- Part 2. Find the maximum bending stress $\sigma_{\max}$ at the extreme corner (in MPa).
> **Hint**
>
> Resolve $M_z = M\cos\theta$ and $M_y = M\sin\theta$, then add the two corner magnitudes: $\sigma_{\max} = \frac{M_z(h/2)}{I_z} + \frac{M_y(b/2)}{I_y}$.
>
> **Work**
>
> $M_z = 12.990\text{ kN}\cdot\text{m}$, $M_y = 7.500\text{ kN}\cdot\text{m}$. $\sigma_{\max} = \frac{(12.990\times 10^6)(160/2)}{ 27,306,667 } + \frac{(7.500\times 10^6)(80/2)}{ 6,826,667 } = 82.00\text{ MPa}$.
>
> **Answer:** $sigma_max = 82.00$ MPa

### BDP7

A curved punch-press frame has a trapezoidal cross-section $18$ mm wide on the inside, $10$ mm wide on the outside, and $45$ mm deep, with inside radius $R_i = 20$ mm. A tensile opening load $W = 6000$ N acts at a distance $x = 80 + R$ mm from the centroidal axis (where $R$ is the centroidal radius).

> [!question]- Part 1. Find the eccentricity $e = R - R_n$ between the centroidal and neutral axes (in mm).
> **Hint**
>
> Compute $R_o = R_i + h$, $A = \frac{b_i + b_o}{2}h$, $R = R_i + \frac{h(b_i + 2b_o)}{3(b_i + b_o)}$, and $R_n = \frac{A}{\frac{b_i R_o - b_o R_i}{h}\ln(R_o/R_i) - (b_i - b_o)}$.
>
> **Work**
>
> $A = 630.0\text{ mm}^2$, $R = 40.36\text{ mm}$, $R_n = 36.19\text{ mm}$, so $e = R - R_n = 4.164\text{ mm}$.
>
> **Answer:** $e = 4.164$ mm

> [!question]- Part 2. Find the resultant normal stresses at the inner surface $\sigma_i$ and outer surface $\sigma_o$ (in MPa, positive for tension and negative for compression).
> **Hint**
>
> Add direct stress $\sigma_d = W/A$ to Winkler-Bach bending stresses: $\sigma_i = \sigma_d + \frac{My_i}{AeR_i}$ and $\sigma_o = \sigma_d - \frac{My_o}{AeR_o}$, with $M = W(80 + R)$.
>
> **Work**
>
> $\sigma_d = 9.52\text{ MPa}$, $\sigma_{bi} = 222.9\text{ MPa}$, $\sigma_{bo} = 122.0\text{ MPa}$. Thus $\sigma_i = 232.4\text{ MPa}$ and $\sigma_o = -112.5\text{ MPa}$.
>
> **Answer:** $sigma_i = 232.4$ MPa; $sigma_o = -112.5$ MPa

### BDP8

A ductile rectangular beam $150$ mm wide by $240$ mm deep is made of elastic-perfectly plastic steel with yield strength $\sigma_Y = 300$ MPa.

> [!question]- Part 1. Find the yield moment $M_Y$ and the fully plastic moment $M_p$ (in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> For a rectangle, $S = bh^2/6$ and $Z = bh^2/4$ (so $M_p = 1.5 M_Y$). Divide $\text{N}\cdot\text{mm}$ by $10^6$ for $\text{kN}\cdot\text{m}$.
>
> **Work**
>
> $S = 1,440,000\text{ mm}^3$, $M_Y = 300(1,440,000)/10^6 = 432.0\text{ kN}\cdot\text{m}$. $Z = 2,160,000\text{ mm}^3$, $M_p = 300(2,160,000)/10^6 = 648.0\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M_Y = 432.0$ kN*m; $M_p = 648.0$ kN*m

> [!question]- Part 2. Find the bending moment $M$ when the elastic core occupies a fraction $y_Y / c = 0.75$ of the section depth (in $\text{kN}\cdot\text{m}$).
> **Hint**
>
> Use $M = M_Y \left[\frac{3}{2} - \frac{1}{2}\left(\frac{y_Y}{c}\right)^2\right]$.
>
> **Work**
>
> $M = 432.0[1.5 - 0.5(0.75)^2] = 526.5\text{ kN}\cdot\text{m}$.
>
> **Answer:** $M = 526.5$ kN*m


## Terms

> [!question]- BDT1. Neutral axis (NA)
> The line across a beam's cross-section where longitudinal bending strain and bending stress are zero. For a straight, homogeneous, elastic beam in pure bending, it passes through the centroid.

> [!question]- BDT2. Section modulus ($S$ or $Z$)
> The geometric bending-strength measure $S = I/c$ (units $\text{mm}^3$ or $\text{in.}^3$), giving the moment capacity $M = \sigma S$ for a given extreme-fiber stress.

> [!question]- BDT3. Flexural rigidity ($EI$)
> The product of elastic modulus $E$ and second moment of area $I$, measuring a beam's resistance to bending curvature ($1/\rho = M/(EI)$).

> [!question]- BDT4. Inflection point (point of contraflexure)
> A section along a beam where the bending moment $M$ is zero and changes sign, reversing the curvature between sagging and hogging.

> [!question]- BDT5. Pure bending
> A beam region where the bending moment $M$ is constant and the transverse shear force $V = 0$, making the plane-sections flexure formula exact.

> [!question]- BDT6. Beam of uniform strength
> A beam whose cross-section varies along its length so that the extreme-fiber bending stress $\sigma = M(x)/S(x)$ equals the allowable stress at every section.

> [!question]- BDT7. Modular ratio ($n$)
> The ratio of elastic moduli $n = E_2/E_1$ used to transform the width of material 2 into an equivalent width of base material 1 in a composite beam.

> [!question]- BDT8. Transformed section
> An equivalent homogeneous cross-section formed by scaling the width (never the depth) of secondary materials by their modular ratio $n = E_2/E_1$ so the ordinary flexure formula can be applied.

> [!question]- BDT9. Eccentricity ($e$) in a curved beam
> The radial shift $e = R - R_n$ of the neutral axis from the centroidal axis toward the center of curvature in an initially curved beam.

> [!question]- BDT10. Plastic hinge and shape factor ($f$)
> A plastic hinge forms when a cross-section reaches its fully plastic moment $M_p = \sigma_Y Z$ and rotates at constant moment. The shape factor $f = M_p/M_Y = Z/S$ measures reserve bending capacity beyond first yield.


## Theory check

> [!question]- BDC1. In the standard beam sign convention, what does positive $M$ do to the top and bottom fibers, and where can $M_{\max}$ occur?
> Positive $M$ bends the beam concave upward (sagging), putting top fibers in compression and bottom fibers in tension. Extreme moments occur where $V$ passes through zero, at a concentrated load, or at a support (such as a cantilever wall or overhang support).

> [!question]- BDC2. Why must the neutral axis pass through the centroid of a straight homogeneous elastic beam, and name two cases where it does not.
> Zero net axial force requires $\int \sigma\,dA = 0$; with $\sigma \propto y$, this gives $\int y\,dA = 0$, the definition of the centroid. It does not hold for a composite beam (centroid of the transformed section) or a curved beam ($R_n < R$, shifted toward the center of curvature).

> [!question]- BDC3. A square beam is rotated 45 degrees so a diagonal is vertical. Does its bending strength rise or fall, and by what factor?
> It falls by $1/\sqrt{2}$ (stress rises by $\sqrt{2} \approx 1.414$, or 41%). Although $I = a^4/12$ is unchanged, $c$ increases by $\sqrt{2}$, so $S = I/c$ drops from $a^3/6$ to $a^3/(6\sqrt{2})$.

> [!question]- BDC4. Why cannot the theoretical depth of a constant-width cantilever of uniform strength be allowed to go to zero at the free end?
> The transverse shear force $V = P$ at the free end is nonzero and still requires cross-sectional area to carry shear stress ($\tau = 1.5V/(bh)$). A minimum tip depth is set by shear and deflection checks.

> [!question]- BDC5. In a bonded steel-timber composite beam, why does the bending stress jump at the interface even though the strain is continuous?
> Because plane sections remain plane and the bond prevents slip, strain $\varepsilon$ is continuous across the interface, but $\sigma = E\varepsilon$ jumps by the modular ratio $n = E_s/E_t$, so the stiffer steel carries $n$ times the stress of the adjacent timber.

> [!question]- BDC6. Why is the bending stress at the inside fiber of a curved beam (like a crane hook) larger than the straight-beam formula $Mc/I$ predicts?
> Inside fibers are shorter than outside fibers, so the same angular rotation produces a larger strain on the inside. Equilibrium shifts the neutral axis toward the center of curvature, producing a hyperbolic stress distribution that exceeds $Mc/I$ at the inside and falls below it at the outside.

> [!question]- BDC7. In unsymmetric bending of a rectangular beam with $I_z > I_y$, how does the neutral-axis angle $\alpha$ compare with the moment-vector angle $\theta$?
> Because $\tan\alpha = (I_z/I_y)\tan\theta$ and $I_z > I_y$, we have $\alpha > \theta$: the neutral axis rotates farther from the strong axis than the moment vector does, and even a small load tilt significantly increases corner stress.

> [!question]- BDC8. How should a cast-iron T-beam be oriented under bending, and why?
> Place the wide flange on the tension side. Cast iron is much weaker in tension than in compression, and putting the flange in tension keeps the neutral axis closer to the tension extreme fiber (smaller $c_t$), allowing a much larger bending moment before tensile failure.
