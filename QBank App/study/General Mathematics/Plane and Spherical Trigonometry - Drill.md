---
type: drill-set
generated: drill_to_md
drill: gmath-plane-and-spherical-trigonometry
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: General Mathematics
semester: 1st Year - 1st Semester
topic: "Plane and Spherical Trigonometry"
companion: "[[Plane and Spherical Trigonometry - Reviewer]]"
tags:
  - drill
---
# Plane and Spherical Trigonometry - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Plane and Spherical Trigonometry - Reviewer]].

## Formulas from memory

> [!question]- PT1F1. Master angle conversion relation among degrees, radians, gradians, and artillery mils, plus arc length $s$ and sector area $A_{\text{sec}}$
> $$\frac{\theta^\circ}{360^\circ} = \frac{\theta_{\text{rad}} }{2\pi} = \frac{\theta_{\text{grad}} }{400} = \frac{\theta_{\text{mil}} }{6400}, \qquad s = r\theta_{\text{rad}}, \qquad A_{\text{sec}} = \frac{1}{2}r^2\theta_{\text{rad}}$$ Note $1\text{ rad} \approx 57.2958^\circ \approx 1018.59\text{ mils}$ and $1\text{ mil} = 3.375'$.

> [!question]- PT1F2. Three Pythagorean trigonometric identities
> $$\sin^2\theta + \cos^2\theta = 1, \qquad 1 + \tan^2\theta = \sec^2\theta, \qquad 1 + \cot^2\theta = \csc^2\theta$$

> [!question]- PT1F3. Addition and subtraction identities for $\sin(\alpha \pm \beta)$, $\cos(\alpha \pm \beta)$, and $\tan(\alpha \pm \beta)$
> $$\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta, \qquad \cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$$ $$\tan(\alpha \pm \beta) = \frac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta}$$

> [!question]- PT1F4. Double-angle identities for $\sin 2\theta$, $\cos 2\theta$ (all three forms), and $\tan 2\theta$
> $$\sin 2\theta = 2\sin\theta\cos\theta, \qquad \cos 2\theta = \cos^2\theta - \sin^2\theta = 2\cos^2\theta - 1 = 1 - 2\sin^2\theta, \qquad \tan 2\theta = \frac{2\tan\theta}{1 - \tan^2\theta}$$

> [!question]- PT1F5. Half-angle identities for $\sin(\theta/2)$, $\cos(\theta/2)$, and $\tan(\theta/2)$ (including rational forms)
> $$\sin\frac{\theta}{2} = \pm\sqrt{\frac{1 - \cos\theta}{2}}, \qquad \cos\frac{\theta}{2} = \pm\sqrt{\frac{1 + \cos\theta}{2}}, \qquad \tan\frac{\theta}{2} = \frac{\sin\theta}{1 + \cos\theta} = \frac{1 - \cos\theta}{\sin\theta} = \csc\theta - \cot\theta$$

> [!question]- PT1F6. Triple-angle identities for $\sin 3\theta$ and $\cos 3\theta$, plus power-reduction identities for $\sin^2\theta$ and $\cos^2\theta$
> $$\sin 3\theta = 3\sin\theta - 4\sin^3\theta, \qquad \cos 3\theta = 4\cos^3\theta - 3\cos\theta$$ $$\sin^2\theta = \frac{1 - \cos 2\theta}{2}, \qquad \cos^2\theta = \frac{1 + \cos 2\theta}{2}$$

> [!question]- PT1F7. Sum-to-product identities for $\sin\alpha \pm \sin\beta$ and $\cos\alpha \pm \cos\beta$
> $$\sin\alpha \pm \sin\beta = 2\sin\left(\frac{\alpha \pm \beta}{2}\right)\cos\left(\frac{\alpha \mp \beta}{2}\right)$$ $$\cos\alpha + \cos\beta = 2\cos\left(\frac{\alpha + \beta}{2}\right)\cos\left(\frac{\alpha - \beta}{2}\right), \qquad \cos\alpha - \cos\beta = -2\sin\left(\frac{\alpha + \beta}{2}\right)\sin\left(\frac{\alpha - \beta}{2}\right)$$

> [!question]- PT1F8. Inverse trigonometric cofunction identities and the common-to-natural logarithm conversion with modulus $M$
> $$\sin^{-1} x + \cos^{-1} x = \frac{\pi}{2}, \qquad \tan^{-1} x + \cot^{-1} x = \frac{\pi}{2}, \qquad \sec^{-1} x + \csc^{-1} x = \frac{\pi}{2}$$ $$\log x = M\ln x \quad (M = \log_{10} e \approx 0.43429), \qquad \ln x = (\ln 10)\log x \approx 2.30259\log x$$

> [!question]- PT1F9. Plane Law of Sines (with circumradius $R$), Law of Cosines, and Mollweide's two equations
> $$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R, \qquad a^2 = b^2 + c^2 - 2bc\cos A$$ $$\frac{a - b}{c} = \frac{\sin\left(\frac{A - B}{2}\right)}{\cos\left(\frac{C}{2}\right)}, \qquad \frac{a + b}{c} = \frac{\cos\left(\frac{A - B}{2}\right)}{\sin\left(\frac{C}{2}\right)}$$

> [!question]- PT1F10. Two-station height formula for a vertical tower observed at angles of elevation $\theta_1 > \theta_2$ from two level-ground stations on the same side separated by distance $d$
> $$h = \frac{d}{\cot\theta_2 - \cot\theta_1} = \frac{d\sin\theta_1\sin\theta_2}{\sin(\theta_1 - \theta_2)}$$ For stations on opposite sides of the tower, replace the minus sign in the denominator with a plus sign.

> [!question]- PT1F11. Napier's two rules (SIN-TAN-AD and SIN-COS-OP) and the cyclic order of Napier's five-sector circle for a right spherical triangle ($C = 90^\circ$)
> Cyclic order: $(c^c, A^c, b, a, B^c)$ where $X^c = 90^\circ - X$. $$\sin(\text{mid}) = \tan(\text{adj}_1)\tan(\text{adj}_2), \qquad \sin(\text{mid}) = \cos(\text{opp}_1)\cos(\text{opp}_2)$$

> [!question]- PT1F12. Oblique spherical Law of Sines, Law of Cosines for sides, and Law of Cosines for angles
> $$\frac{\sin a}{\sin A} = \frac{\sin b}{\sin B} = \frac{\sin c}{\sin C}$$ $$\cos a = \cos b\cos c + \sin b\sin c\cos A, \qquad \cos A = -\cos B\cos C + \sin B\sin C\cos a$$

> [!question]- PT1F13. Spherical excess $E$ (angle sum and L'Huilier's theorem), spherical triangle surface area $A_{\text{sph}}$, and terrestrial great-circle distance $d$
> $$E = A + B + C - 180^\circ, \qquad \tan\frac{E}{4} = \sqrt{\tan\frac{s}{2}\tan\frac{s-a}{2}\tan\frac{s-b}{2}\tan\frac{s-c}{2}}, \qquad A_{\text{sph}} = \frac{\pi R^2 E^\circ}{180^\circ}$$ $$\cos d = \sin\phi_1\sin\phi_2 + \cos\phi_1\cos\phi_2\cos(\Delta\lambda), \qquad D_{\text{nmi}} = 60\,d^\circ, \qquad \Delta t = 4\,\Delta\lambda^\circ\text{ min}$$


## Problems with fresh numbers

### PT1P1

The interior angles of a plane triangle are in the ratio $3 : 5 : 7$.

> [!question]- Part 1. Express the largest interior angle in radians.
> **Hint**
>
> Set $(3 + 5 + 7)x = 180^\circ$, find the largest angle $\theta_3 = 7x$, and multiply by $\pi/180$.
>
> **Work**
>
> $\theta_3 = 180^\circ \cdot \frac{ 7 }{ 15 } = 84.00^\circ$; $\;\theta_{3,\text{rad}} = 84.00^\circ \cdot \frac{\pi}{180^\circ} = 1.4661\text{ rad}$
>
> **Answer:** $theta_3 = 1.4661$ rad

> [!question]- Part 2. Express the same largest interior angle in artillery mils ($1\text{ rev} = 6400\text{ mils}$).
> **Hint**
>
> Use $\theta_{\text{mil}} = \theta^\circ \cdot \frac{6400}{360}$.
>
> **Work**
>
> $\theta_{3,\text{mil}} = 84.00^\circ \cdot \frac{6400}{360^\circ} = 1,493.33\text{ mils}$
>
> **Answer:** $theta_3 = 1,493.33$ mils

### PT1P2

An angle $\theta$ lies in Quadrant IV with $\csc\theta = -\dfrac{ 16 }{ 9 }$.

> [!question]- Part 1. Find $\tan\theta$.
> **Hint**
>
> In Q IV, $\sin\theta = -9/16 < 0$ and $\cos\theta = +\sqrt{1 - \sin^2\theta} > 0$.
>
> **Work**
>
> $\sin\theta = -0.5625$, $\;\cos\theta = \sqrt{1 - (-0.5625)^2} = 0.8268$, $\;\tan\theta = \frac{\sin\theta}{\cos\theta} = -0.6803$
>
> **Answer:** $tan(theta) = -0.6803$

> [!question]- Part 2. Compute $\tan 2\theta$.
> **Hint**
>
> Use the double-angle tangent identity $\tan 2\theta = \frac{2\tan\theta}{1 - \tan^2\theta}$.
>
> **Work**
>
> $\tan 2\theta = \frac{2(-0.6803)}{1 - (-0.6803)^2} = -2.5332$
>
> **Answer:** $tan(2*theta) = -2.5332$

### PT1P3

Two sides of an oblique triangle are $b = 300\text{ m}$ and $a = 210\text{ m}$, and the angle opposite side $a$ is $A = 32^\circ$. Because $b\sin A < a < b$, two distinct triangles exist.

> [!question]- Part 1. Find the longer possible length $c_1$ of the third side (corresponding to acute angle $B_1$) in meters.
> **Hint**
>
> Solve $B_1 = \arcsin\left(\frac{b\sin A}{a}\right)$, then $C_1 = 180^\circ - A - B_1$ and $c_1 = \frac{a\sin C_1}{\sin A}$.
>
> **Work**
>
> $\sin B = \frac{ 300\sin 32^\circ}{ 210 } = 0.75703 \implies B_1 = 49.20^\circ$, $\;C_1 = 98.80^\circ$, $\;c_1 = \frac{ 210\sin 98.80^\circ}{\sin 32^\circ} = 391.62\text{ m}$
>
> **Answer:** $c_1 = 391.62$ m

> [!question]- Part 2. Find the shorter possible length $c_2$ of the third side (corresponding to obtuse angle $B_2 = 180^\circ - B_1$) in meters.
> **Hint**
>
> Set $B_2 = 180^\circ - B_1$, find $C_2 = 180^\circ - A - B_2$, and apply $c_2 = \frac{a\sin C_2}{\sin A}$.
>
> **Work**
>
> $B_2 = 180^\circ - 49.20^\circ = 130.80^\circ$, $\;C_2 = 17.20^\circ$, $\;c_2 = \frac{ 210\sin 17.20^\circ}{\sin 32^\circ} = 117.20\text{ m}$
>
> **Answer:** $c_2 = 117.20$ m

### PT1P4

An oblique triangle has sides $a = 13\text{ cm}$ and $b = 16\text{ cm}$ with included angle $C = 34^\circ$.

> [!question]- Part 1. Find the third side $c$ in cm.
> **Hint**
>
> Apply the Law of Cosines: $c = \sqrt{a^2 + b^2 - 2ab\cos C}$.
>
> **Work**
>
> $c = \sqrt{ 13^2 + 16^2 - 2(13)(16)\cos 34^\circ} = 8.95\text{ cm}$
>
> **Answer:** $c = 8.951$ cm

> [!question]- Part 2. Find angle $B$ (opposite the longer given side $b$) in degrees.
> **Hint**
>
> Use the Law of Cosines $\cos B = \frac{a^2 + c^2 - b^2}{2ac}$ so an obtuse angle is caught cleanly.
>
> **Work**
>
> $\cos B = \frac{ 13^2 + (8.9510)^2 - 16^2}{2(13)(8.9510)} = -0.02956 \implies B = 91.69^\circ$
>
> **Answer:** $B = 91.69$ deg

### PT1P5

From a level-ground station $A$, the angle of elevation to the top of a vertical flagpole is $\theta_1 = 39^\circ$. Walking $d = 36\text{ m}$ directly away from the base along level ground to station $C$ lowers the angle of elevation to $\theta_2 = 24^\circ$.

> [!question]- Part 1. Find the height $h$ of the flagpole in meters.
> **Hint**
>
> Use the two-station cotangent difference $h = \frac{d}{\cot\theta_2 - \cot\theta_1}$.
>
> **Work**
>
> $h = \frac{ 36 }{\cot 24^\circ - \cot 39^\circ} = \frac{ 36 }{ 2.2460 - 1.2349 } = 35.60\text{ m}$
>
> **Answer:** $h = 35.60$ m

> [!question]- Part 2. Find the horizontal distance $x$ from the closer station $A$ to the base of the flagpole in meters.
> **Hint**
>
> Use $x = h\cot\theta_1 = h/\tan\theta_1$.
>
> **Work**
>
> $x = (35.60)\cot 39^\circ = 43.97\text{ m}$
>
> **Answer:** $x = 43.97$ m

### PT1P6

A right spherical triangle $ABC$ ($C = 90^\circ$) has leg $a = 56^\circ$ and hypotenuse $c = 72^\circ$.

> [!question]- Part 1. Use Napier's rules to find leg $b$ in degrees.
> **Hint**
>
> With middle part $c^c$ and opposite parts $a, b$: $\cos c = \cos a\cos b$.
>
> **Work**
>
> $\cos b = \frac{\cos 72^\circ}{\cos 56^\circ} = 0.55261 \implies b = 56.45^\circ$
>
> **Answer:** $b = 56.45$ deg

> [!question]- Part 2. Find interior angles $A$ and $B$ in degrees.
> **Hint**
>
> Use $\sin a = \sin c\sin A$ ($A$ same species as $a$) and $\cos B = \cot c\tan a = \frac{\tan a}{\tan c}$.
>
> **Work**
>
> $\sin A = \frac{\sin 56^\circ}{\sin 72^\circ} = 0.87170 \implies A = 60.66^\circ$; $\;\cos B = \frac{\tan 56^\circ}{\tan 72^\circ} = 0.48171 \implies B = 61.20^\circ$
>
> **Answer:** $A = 60.66$ deg; $B = 61.20$ deg

### PT1P7

In an oblique spherical triangle $ABC$, sides $a = 124^\circ$ and $c = 70^\circ$ include angle $B = 90^\circ$.

> [!question]- Part 1. Find side $b$ in degrees.
> **Hint**
>
> Apply the spherical Law of Cosines for sides: $\cos b = \cos a\cos c + \sin a\sin c\cos B$.
>
> **Work**
>
> $\cos b = \cos 124^\circ\cos 70^\circ + \sin 124^\circ\sin 70^\circ\cos 90^\circ = -0.19126 \implies b = 101.03^\circ$
>
> **Answer:** $b = 101.03$ deg

> [!question]- Part 2. Find the spherical excess $E$ of the triangle in degrees.
> **Hint**
>
> Solve $\cos A = \frac{\cos a - \cos b\cos c}{\sin b\sin c}$ and $\cos C = \frac{\cos c - \cos a\cos b}{\sin a\sin b}$, then $E = A + B + C - 180^\circ$.
>
> **Work**
>
> $A = 122.37^\circ$, $\;C = 73.21^\circ$, $\;E = 122.37^\circ + 90^\circ + 73.21^\circ - 180^\circ = 105.58^\circ$
>
> **Answer:** $E = 105.58$ deg

### PT1P8

City 1 is at latitude $20.5^\circ\text{ N}$, longitude $105^\circ\text{ E}$, and City 2 is at latitude $33.5^\circ\text{ N}$, longitude $159^\circ\text{ E}$. Model Earth as a sphere with $1'\text{ arc} = 1\text{ nmi} = 1.852\text{ km}$.

> [!question]- Part 1. Find the local solar time difference between the two cities in minutes.
> **Hint**
>
> Both longitudes are East, so $\Delta\lambda = \lambda_2 - \lambda_1$ and $\Delta t = 4\,\Delta\lambda^\circ\text{ min}$.
>
> **Work**
>
> $\Delta\lambda = 159^\circ - 105^\circ = 54^\circ$; $\;\Delta t = 4(54) = 216.0\text{ min}$
>
> **Answer:** $Delta t = 216.0$ min

> [!question]- Part 2. Find the shortest great-circle distance between the cities in nautical miles (nmi) and kilometers (km).
> **Hint**
>
> Compute $\cos d = \sin\phi_1\sin\phi_2 + \cos\phi_1\cos\phi_2\cos(\Delta\lambda)$, then $D_{\text{nmi}} = 60\,d^\circ$ and $D_{\text{km}} = 1.852\,D_{\text{nmi}}$.
>
> **Work**
>
> $\cos d = 0.65240 \implies d = 49.2773^\circ$; $\;D = 60(49.2773) = 2,956.6\text{ nmi} = 5,475.7\text{ km}$
>
> **Answer:** $D = 2,956.6$ nmi; $D = 5,475.7$ km


## Terms

> [!question]- PT1T1. Artillery mil (board convention) vs. gradian (gon)
> An artillery mil is $1/6400$ of a revolution ($90^\circ = 1600\text{ mils}$, $1\text{ mil} = 3.375'$). A gradian (gon) is $1/400$ of a revolution ($90^\circ = 100\text{ grad}$).

> [!question]- PT1T2. Nautical mile (nmi)
> The arc length along a great circle of Earth subtended by $1'$ ($1/60^\circ$) of central angle, equal to $1852\text{ m}$ ($\approx 1.15\text{ statute miles}$).

> [!question]- PT1T3. Reflex angle vs. oblique angle
> A reflex angle satisfies $180^\circ < \theta < 360^\circ$. An oblique angle is any angle that is not a multiple of $90^\circ$ (neither right nor straight), so acute, obtuse, and reflex angles are oblique.

> [!question]- PT1T4. Complementary, supplementary, and explementary (conjugate) angles
> Two angles are complementary if they sum to $90^\circ$, supplementary if they sum to $180^\circ$, and explementary (conjugate) if they sum to $360^\circ$.

> [!question]- PT1T5. Angle of elevation and angle of depression
> Vertical angles measured from the horizontal line of sight at eye level: above the horizontal for elevation, and below the horizontal for depression.

> [!question]- PT1T6. Great circle and spherical triangle
> A great circle is the intersection of a sphere with a plane through its center (giving the shortest surface path). A spherical triangle is bounded by three great-circle arcs ($a, b, c < 180^\circ$).

> [!question]- PT1T7. Spherical excess ($E$) and spherical defect ($D$)
> Spherical excess $E = A + B + C - 180^\circ$ measures how much the interior angle sum exceeds $180^\circ$ (proportional to area). Spherical defect $D = 360^\circ - (a + b + c)$ measures how much the side sum falls short of $360^\circ$.

> [!question]- PT1T8. Quadrantal, birectangular, and trirectangular spherical triangles
> Quadrantal has at least one side $= 90^\circ$; birectangular has two angles $= 90^\circ$; trirectangular has all three angles $= 90^\circ$ (and all three sides $= 90^\circ$, covering $1/8$ of the sphere).

> [!question]- PT1T9. Same species (spherical trigonometry)
> Two spherical parts (angles or sides) are of the same species when they lie in the same quadrant: both in $(0^\circ, 90^\circ)$ or both in $(90^\circ, 180^\circ)$.

> [!question]- PT1T10. Colatitude ($\psi$) and colure
> Colatitude is the angular distance from the North Pole, $\psi = 90^\circ - \phi$ (with North latitude positive and South negative). A colure is either of the two celestial great circles through the poles at right angles (equinoctial and solstitial colures).


## Theory check

> [!question]- PT1C1. Why must $\theta$ be in radians for $s = r\theta$, whereas $\theta$ in degrees works inside $\sin\theta$?
> Trig functions return dimensionless side ratios independent of angular unit when calculator mode matches, whereas $s = r\theta$ comes directly from the geometric definition of a radian ($\theta_{\text{rad}} = s/r$). Plugging degrees into $r\theta$ overstates the arc by $180/\pi \approx 57.3$.

> [!question]- PT1C2. Why can squaring both sides of a trig equation like $2\sin\theta - \cos\theta = 1$ create extraneous roots?
> Squaring $\cos\theta = 2\sin\theta - 1$ also admits all solutions of the negated equation $\cos\theta = -(2\sin\theta - 1)$. Every candidate root obtained after squaring must be checked in the original unsquared equation.

> [!question]- PT1C3. What are the principal value ranges and negative-argument identities of $\sin^{-1}(-x)$ vs. $\cos^{-1}(-x)$?
> $\sin^{-1} x \in [-\pi/2, \pi/2]$ is odd, so $\sin^{-1}(-x) = -\sin^{-1} x$. $\cos^{-1} x \in [0, \pi]$ maps negative inputs to Quadrant II, so $\cos^{-1}(-x) = \pi - \cos^{-1} x$.

> [!question]- PT1C4. In an SSA triangle with $A < 90^\circ$, when do 0, 1, or 2 triangles exist?
> Compute $h = b\sin A$: $0$ triangles if $a < h$; $1$ right triangle if $a = h$; $2$ triangles if $h < a < b$; and $1$ triangle if $a \ge b$ (because $B_2 = 180^\circ - B_1$ gives $A + B_2 \ge 180^\circ$).

> [!question]- PT1C5. In an SSS plane triangle, why should you solve for the angle opposite the largest side first using the Law of Cosines?
> Only the largest side can face an obtuse angle, and $\arccos$ uniquely distinguishes acute ($\cos > 0$) from obtuse ($\cos < 0$). Using Law of Sines first on the largest side risks missing an obtuse angle because $\arcsin$ only returns acute values.

> [!question]- PT1C6. What are the bounds on the angle sum $A + B + C$ and side sum $a + b + c$ of a spherical triangle?
> Interior angles satisfy $180^\circ < A + B + C < 540^\circ$, and sides satisfy $0^\circ < a + b + c < 360^\circ$.

> [!question]- PT1C7. In a right spherical triangle ($C = 90^\circ$), how do the species rules determine quadrants when $c < 90^\circ$ vs. $c > 90^\circ$?
> Each leg and its opposite angle are always of the same species ($a \leftrightarrow A$, $b \leftrightarrow B$). From $\cos c = \cos a\cos b$, legs $a$ and $b$ are of the same species when $c < 90^\circ$ and of opposite species when $c > 90^\circ$.

> [!question]- PT1C8. Why is the great-circle path between two cities shorter than following a parallel of latitude (other than the Equator)?
> On a sphere, the geodesic (shortest surface path) is always the minor arc of the great circle (radius $R$) through both points. Non-equatorial parallels of latitude are small circles with smaller radii of curvature, bending further away from the straight chord through Earth.
