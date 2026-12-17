---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Beams & bending"
subtopic:
  - Curved beams
  - Unsymmetric bending
  - Shear center of thin-walled sections
concepts:
  - Winkler-Bach curved beam derivation and neutral-axis shift
  - composite curved sections and stress correction factors Ki and Ko
  - radial web stress and flange distortion in curved beams
  - Castigliano deflection of curved beams
  - general unsymmetric flexure formula with product of inertia Iyz
  - principal axes of inertia and skew deflection
  - shear flow and shear center in thin-walled open sections
  - shear flow and shear center in single-cell closed thin-walled sections
sources:
  - "Boresi and Schmidt, Advanced Mechanics of Materials, 6th ed., Ch. 7 (Unsymmetrical Bending), Ch. 8 (Shear Center for Thin-Wall Beam Cross Sections), Ch. 9 (Curved Beams)"
  - "Budynas and Nisbett, Shigley's Mechanical Engineering Design, 11th ed., Ch. 3, Sec. 3-18 (Curved Beams in Bending)"
  - "Ugural and Fenster, Advanced Mechanics of Materials and Applied Elasticity, 6th ed., Ch. 5 (Bending of Beams) and Ch. 6 (Shear Center)"
  - "Hibbeler, Mechanics of Materials, 10th ed., Ch. 6 (Bending) and Ch. 7 (Transverse Shear)"
  - "Timoshenko, Strength of Materials, Part II, Ch. 2 (Curved Bars)"
status: unread
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reading-pack
  - curved-beams
  - unsymmetric-bending
  - shear-center
  - thin-walled-sections
  - optional
semester: 3rd Year - 1st Semester
needs:
  - "[[Bending]]"
  - "[[Transverse Shear]]"
---

# Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections (optional)

> [!abstract] Overview
> - **Section 1:** derivation of the Winkler-Bach curved-beam formula from strain kinematics, composite-section summation for $R_n$, curved-beam stress correction factors $K_i$ and $K_o$, and numerical precision rules for $e = R - R_n$.
> - **Section 2:** radial normal stress $\sigma_r$ in curved webs, Bleich flange distortion, and Castigliano's strain-energy theorem for curved-beam deflection.
> - **Section 3:** general unsymmetric bending in non-principal centroidal axes $(y, z)$ with product of inertia $I_{yz}$, principal-axis rotation, neutral-axis tilt, and skew deflection of an unequal-leg angle.
> - **Section 4:** shear flow and shear center in thin-walled open sections beyond the symmetric channel: unequal-flange I-beams, semicircular arcs, split circular tubes, lipped channels, point-symmetric Z-sections, and the general two-coordinate method.
> - **Section 5:** single-cell closed thin-walled sections using the virtual-cut method and Bredt-Batho zero-twist compatibility to locate the shear center.
> - **Worked examples:** seven full calculations covering crane hooks, curved T-section radial web stress, semicircular C-ring deflection, an unequal-leg angle cantilever, a split circular tube, an unequal-flange I-beam, and an asymmetric closed rectangular box.

**Sources.** This optional advanced reading pack draws on five standard engineering texts: A. P. Boresi and R. J. Schmidt, *Advanced Mechanics of Materials* (6th ed., Ch. 7, 8, and 9); R. G. Budynas and J. K. Nisbett, *Shigley's Mechanical Engineering Design* (11th ed., Ch. 3, Sec. 3-18); A. C. Ugural and S. K. Fenster, *Advanced Mechanics of Materials and Applied Elasticity* (6th ed., Ch. 5 and 6); R. C. Hibbeler, *Mechanics of Materials* (10th ed., Ch. 6 and 7); and S. Timoshenko, *Strength of Materials*, Part II (Ch. 2). Every worked calculation is verified in Python.

**How to read this pack.** Sections 1 and 2 extend curved-beam theory from [[Bending]] Section 8 to composite sections, radial web splitting, and deflection. Section 3 generalizes [[Bending]] Section 7 to cross-sections with no axis of symmetry ($I_{yz} \neq 0$) and computes skew deflection. Sections 4 and 5 extend [[Transverse Shear]] Section 5 to curved open arcs, unequal-flange beams, and closed thin-walled cells. Each topic is self-contained after the prerequisites, so you can study curved beams, unsymmetric bending, or shear center in any order.

**Assumed background.** The straight-beam flexure formula $\sigma = -My/I$, elementary unsymmetric bending along principal axes, and the introductory Winkler-Bach table in [[Bending]]; the transverse shear formula $\tau = VQ/(It)$, shear flow $q = VQ/I$, and the symmetric channel shear center in [[Transverse Shear]]; centroids, moments of inertia, and the parallel-axis theorem in [[Centroids, Center of Gravity, and Moments of Inertia]]; torsional shear flow in closed thin-walled tubes in [[Torsion]]; and strain energy methods in [[Deflection of Beams]]. The course map is [[Mechanics of Deformable Bodies Overview|Mechanics of Deformable Bodies]].

---

## 1. Curved beams: Winkler-Bach theory and neutral-axis shift

A crane hook lifting a steel ladle, the C-frame of a hydraulic punch press, and a chain link all carry heavy bending moments around a tight bend whose radius of curvature is comparable to the cross-section depth. In [[Bending]] Section 8, the Winkler-Bach formula was stated and applied to a trapezoidal punch-press frame. Here we derive that relation from geometry so you can see where every term comes from, handle built-up T-sections and I-sections, and know when the straight-beam formula is accurate enough.

### 1.1 Kinematics and derivation of the Winkler-Bach formula

Take a curved beam segment subtending an infinitesimal angle $d\theta$ about the center of curvature $O$. Every fiber at radius $r$ has an initial arc length $ds = r\,d\theta$. Because inner fibers sit at a smaller radius $R_i$ than outer fibers at $R_o$, **the inner fibers are physically shorter than the outer fibers**.

When a pure bending moment $M$ (taken positive when it tends to straighten the beam, reducing curvature) rotates one cross-section relative to the adjacent face by $d\phi$, plane sections remain plane. A fiber at radius $r$ changes length by $(R_n - r)\,d\phi$, where $R_n$ is the radius of the neutral axis (zero strain). Dividing the elongation by the fiber's own initial length $r\,d\theta$ gives the circumferential normal strain:

$$\varepsilon_\theta = \frac{(R_n - r)\,d\phi}{r\,d\theta} = \frac{R_n - r}{r}\cdot\frac{d\phi}{d\theta}$$

Applying Hooke's law $\sigma_\theta = E\,\varepsilon_\theta$ shows immediately why the stress profile is **hyperbolic** rather than linear: the factor $1/r$ amplifies strain on the inside of the bend and reduces it on the outside *(Boresi and Schmidt 6e, Ch. 9, pp. 319-325; Budynas and Nisbett 11e, Sec. 3-18, pp. 130-134)*.

To find $R_n$, enforce horizontal force equilibrium on the cross-section under pure bending ($\int_A \sigma_\theta\,dA = 0$):

$$\int_A E\,\frac{d\phi}{d\theta}\,\frac{R_n - r}{r}\,dA = 0 \implies R_n \int_A \frac{dA}{r} = \int_A dA = A \implies R_n = \frac{A}{\int_A \frac{dA}{r}}$$

Because the harmonic mean $R_n$ of any positive distribution is strictly smaller than its arithmetic mean $R = \frac{1}{A}\int_A r\,dA$, **the neutral axis always shifts from the centroidal axis toward the center of curvature** by the eccentricity:

$$e = R - R_n > 0$$

Next, enforce moment equilibrium about the **centroidal axis** ($M = \int_A \sigma_\theta (R - r)\,dA$):

$$M = E\,\frac{d\phi}{d\theta}\int_A \frac{(R_n - r)(R - r)}{r}\,dA = E\,\frac{d\phi}{d\theta}\left[R_n R \int_A \frac{dA}{r} - (R_n + R)\int_A dA + \int_A r\,dA\right]$$

Substituting $\int_A \frac{dA}{r} = A/R_n$ and $\int_A r\,dA = AR$ simplifies the bracket to $AR - AR_n - AR + AR = A(R - R_n) = Ae$. Thus $E\,(d\phi/d\theta) = M/(Ae)$, and substituting back into $\sigma_\theta = E\,\varepsilon_\theta$ yields the Winkler-Bach formula:

$$\sigma_\theta = \frac{M(R_n - r)}{A e r} = \frac{M y}{A e (R_n - y)}$$

where $y = R_n - r$ is measured from the neutral axis, **positive toward the center of curvature** (matching the convention in [[Bending]] Section 8). Evaluating at the inner fiber ($r = R_i$, $y_i = R_n - R_i$) and outer fiber ($r = R_o$, $y_o = R_o - R_n$) gives the extreme bending stresses:

$$\sigma_{bi} = \frac{M y_i}{A e R_i}, \qquad \sigma_{bo} = -\frac{M y_o}{A e R_o}$$

When an axial force $N$ also acts through the centroid, add the uniform direct stress $\sigma_d = N/A$ algebraically: $\sigma = N/A + \sigma_\theta$.

![[cb-01-curved-beam-kinematics.webp|660]]
*Fig. 1. (a) Hyperbolic Winkler-Bach stress profile compared with straight-beam $My/I$ for a rectangular curved beam at $R/c = 2$; (b) curved-beam stress correction factors $K_i$ and $K_o$ versus $R/c$ for rectangular and circular sections. Computed from Winkler-Bach equations.*

> [!info] Neutral-axis eccentricity $e$
> **Neutral-axis eccentricity** $e = R - R_n$ is the inward shift of the neutral axis from the centroidal radius $R$ toward the center of curvature $O$.
>
> Because $e$ sits in the denominator of $\sigma_\theta = M(R_n - r)/(Aer)$ as a small difference between two large radii, premature rounding of $R_n$ introduces large stress errors.
>
> Formula: $e = R - R_n$, with $R_n = A / \int_A (dA/r)$
>
> Units: mm (m)
>
> *(Boresi and Schmidt 6e, Ch. 9, pp. 319-325; Budynas and Nisbett 11e, Sec. 3-18, pp. 130-134)*

> [!tip] Quick fact
> - Always compute $M$ about the **centroidal axis** (radius $R$), never about the neutral axis ($R_n$). Taking $M$ about the neutral axis while adding $N/A$ double-counts the shift $e$.
> - Keep at least **five significant figures** in $R$ and $R_n$ before subtracting $e = R - R_n$. For gentle curves ($R/c > 10$), avoid subtraction error altogether by using the series limit $e \approx I / (A R)$.

### 1.2 Neutral-axis radius for standard and composite sections

For a cross-section built from simple sub-areas $A_1, A_2, \dots, A_k$ (such as a T-section, I-section, or modified crane-hook section), the integral $\int_A (dA/r)$ is strictly additive:

$$R_n = \frac{\sum A_k}{\sum \int_{A_k} \frac{dA}{r}}$$

| Cross-section | Area $A$ | Integral $\int_A \frac{dA}{r}$ | Centroidal radius $R$ |
|---|---|---|---|
| Rectangle (width $b$, depth $h = R_o - R_i$) | $bh$ | $b\ln\left(\dfrac{R_o}{R_i}\right)$ | $R_i + \dfrac{h}{2}$ |
| Solid circle (radius $c = d/2$) | $\pi c^2$ | $2\pi\left(R - \sqrt{R^2 - c^2}\right)$ | $R_i + c$ |
| Hollow circle (outer $c_o$, inner $c_i$) | $\pi(c_o^2 - c_i^2)$ | $2\pi\left(\sqrt{R^2 - c_i^2} - \sqrt{R^2 - c_o^2}\right)$ | $R_i + c_o$ |
| Trapezoid ($b_i$ inside, $b_o$ outside, depth $h$) | $\dfrac{b_i + b_o}{2}h$ | $\dfrac{b_i R_o - b_o R_i}{h}\ln\left(\dfrac{R_o}{R_i}\right) - (b_i - b_o)$ | $R_i + \dfrac{h(b_i + 2b_o)}{3(b_i + b_o)}$ |
| T-section (inner flange $b_1 \times t_1$, web $b_2 \times h_2$) | $b_1 t_1 + b_2 h_2$ | $b_1\ln\left(\dfrac{R_i + t_1}{R_i}\right) + b_2\ln\left(\dfrac{R_o}{R_i + t_1}\right)$ | $\dfrac{A_1 r_1 + A_2 r_2}{A_1 + A_2}$ |
| I-section (flanges $b_1 \times t_1$, $b_3 \times t_3$; web $b_2 \times h_2$) | $A_1 + A_2 + A_3$ | $b_1\ln\left(\dfrac{r_{12}}{R_i}\right) + b_2\ln\left(\dfrac{r_{23}}{r_{12}}\right) + b_3\ln\left(\dfrac{R_o}{r_{23}}\right)$ | $\dfrac{A_1 r_1 + A_2 r_2 + A_3 r_3}{A_1 + A_2 + A_3}$ |

*(Budynas and Nisbett 11e, Table 3-4, p. 132; Boresi and Schmidt 6e, Table 9.1, p. 324)*

### 1.3 Curved-beam stress correction factors $K_i$ and $K_o$

For rapid design checks, engineers express curved-beam extreme stresses as multiples of the straight-beam values:

$$\sigma_{bi} = K_i\,\frac{M c_i}{I}, \qquad \sigma_{bo} = -K_o\,\frac{M c_o}{I}$$

The table below lists exact values computed from Winkler-Bach for symmetric rectangular and circular sections as a function of $R/c$ (where $c = h/2$ or $d/2$).

| Curvature ratio $R/c$ | $R/h$ | Rectangle $K_i$ | Rectangle $K_o$ | Circle $K_i$ | Circle $K_o$ |
|---|---|---|---|---|---|
| 1.2 | 0.60 | 2.888 | 0.566 | 3.408 | 0.537 |
| 1.5 | 0.75 | 1.924 | 0.651 | 2.118 | 0.624 |
| 2.0 | 1.00 | 1.523 | 0.730 | 1.616 | 0.705 |
| 3.0 | 1.50 | 1.288 | 0.810 | 1.332 | 0.791 |
| 4.0 | 2.00 | 1.200 | 0.853 | 1.229 | 0.837 |
| 6.0 | 3.00 | 1.124 | 0.898 | 1.142 | 0.887 |
| 10.0 | 5.00 | 1.071 | 0.937 | 1.081 | 0.930 |

*(Budynas and Nisbett 11e, Sec. 3-18, pp. 133-136; Timoshenko Part II, Ch. 2, pp. 65-72)*

> [!tip] Quick fact
> When $R/c \ge 10$ ($R/h \ge 5$), the straight-beam flexure formula underestimates the inner-fiber stress by about **7 % to 8 %**. For crane hooks and C-frames, where $R/c$ typically lies between 1.5 and 3.0, the straight-beam error reaches **30 % to 110 %** and Winkler-Bach is mandatory.

> [!example] Worked Example 1. Curved T-section crane hook (composite summation)
> A forged steel crane hook has a T-shaped critical cross-section with its wide flange on the inside of the curve: inner flange $b_1 = 80\text{ mm}$ wide by $t_1 = 20\text{ mm}$ thick ($R_i = 60\text{ mm}$ to $r_j = 80\text{ mm}$) and web $b_2 = 20\text{ mm}$ wide by $h_2 = 80\text{ mm}$ deep ($r_j = 80\text{ mm}$ to $R_o = 160\text{ mm}$). A vertical load $P = 40\text{ kN}$ passes through the center of curvature $O$. Find the total stresses at the inner and outer fibers and compare the bending stresses against the straight-beam formula. *(Modelled on Budynas and Nisbett 11e, Sec. 3-18, pp. 134-136)*
>
> **Basis:** direct tensile load $N = P = 40\text{ kN}$ plus opening bending moment $M = PR$ about the centroidal axis; plane sections remain plane.
>
> **Step 1. Area and centroidal radius $R$.**
>
> $A_1 = (80\text{ mm})(20\text{ mm}) = 1600\text{ mm}^2$ at $r_1 = 60 + 10 = 70\text{ mm}$
>
> $A_2 = (20\text{ mm})(80\text{ mm}) = 1600\text{ mm}^2$ at $r_2 = 80 + 40 = 120\text{ mm}$
>
> $A = 1600 + 1600 = 3200\text{ mm}^2$
>
> $R = \dfrac{1600(70) + 1600(120)}{3200} = 95.000\text{ mm}$
>
> **Step 2. Neutral-axis radius $R_n$ and shift $e$.**
>
> $\int_A \dfrac{dA}{r} = 80\ln\left(\dfrac{80}{60}\right) + 20\ln\left(\dfrac{160}{80}\right) = 23.0146 + 13.8629 = 36.8775\text{ mm}$
>
> $R_n = \dfrac{3200}{36.8775} = 86.7738\text{ mm}$
>
> $e = R - R_n = 95.0000 - 86.7738 = 8.2262\text{ mm}$
>
> **Step 3. Moment, direct stress, and curved-beam bending stresses.**
>
> $M = PR = (40\,000\text{ N})(95.000\text{ mm}) = 3.800 \times 10^6\text{ N}\cdot\text{mm} = 3.800\text{ kN}\cdot\text{m}$
>
> $\sigma_d = \dfrac{40\,000\text{ N}}{3200\text{ mm}^2} = 12.50\text{ MPa}$ (tension)
>
> $y_i = R_n - R_i = 86.7738 - 60 = 26.7738\text{ mm}$, $y_o = R_o - R_n = 160 - 86.7738 = 73.2262\text{ mm}$
>
> $\sigma_{bi} = \dfrac{(3.800 \times 10^6)(26.7738)}{(3200)(8.2262)(60)} = 64.42\text{ MPa}$ (tension)
>
> $\sigma_{bo} = -\dfrac{(3.800 \times 10^6)(73.2262)}{(3200)(8.2262)(160)} = -66.07\text{ MPa}$ (compression)
>
> **Step 4. Total stresses and straight-beam comparison.**
>
> $\sigma_i = 12.50 + 64.42 = 76.92\text{ MPa}$ (tension)
>
> $\sigma_o = 12.50 - 66.07 = -53.57\text{ MPa}$ (compression)
>
> For the straight-beam check: $I_c = \frac{80(20)^3}{12} + 1600(25)^2 + \frac{20(80)^3}{12} + 1600(25)^2 = 2.9067 \times 10^6\text{ mm}^4$. That yields $Mc_i/I_c = 45.76\text{ MPa}$ ($K_i = 1.41$, +40.8 %) and $-Mc_o/I_c = -84.98\text{ MPa}$ ($K_o = 0.78$, -22.3 %).
>
> > [!success] Answer
> > Inner fiber: $\sigma_i = 76.9\text{ MPa}$ (tension); outer fiber: $\sigma_o = 53.6\text{ MPa}$ (compression). Placing the wide flange on the inside pulls the centroid inward and balances the inner and outer bending stresses, yet curved-beam effects still raise the inner bending stress by 40.8 % above $Mc/I$.

---

## 2. Radial stresses and deflection in curved beams

In a straight beam, normal stresses act only along the beam axis; transverse normal stress between adjacent longitudinal layers is negligible. In a **curved beam**, that simplification can fail catastrophically. Picture a curved T-section or I-section press frame being pried open by a bending moment: the inner flange carries circumferential tension that pulls radially inward to straighten the flange, while the outer flange carries compression that pushes radially outward. Those opposing radial pulls must pass through the thin web connecting the flanges, generating a high **radial tensile stress** $\sigma_r$ that can split a thin web lengthwise before the flanges ever yield.

### 2.1 Radial normal stress in curved webs

Isolate the inner sub-region of a curved segment of angle $d\theta$ from the inner surface $R_i$ up to any radius $r$. Because the two radial faces of the sub-element sit at angle $d\theta$ to each other, the circumferential tensile force $F_\theta(r) = \int_{R_i}^{r} \sigma_\theta(r')\,b(r')\,dr'$ has an inward radial resultant $F_\theta\,d\theta$. Radial equilibrium requires a tensile radial stress $\sigma_r$ acting across the cylindrical cut of area $t(r)\,r\,d\theta$, where $t(r)$ is the section width at radius $r$:

$$\sigma_r(r)\,t(r)\,r\,d\theta = F_\theta(r)\,d\theta \implies \sigma_r(r) = \frac{1}{t(r)\,r}\int_{R_i}^{r} \sigma_\theta(r')\,b(r')\,dr'$$

For pure bending ($\sigma_\theta = \frac{M(R_n - r')}{A e r'}$), integrating from $R_i$ to $r$ gives the closed-form radial stress *(Boresi and Schmidt 6e, Ch. 9, pp. 331-334; Timoshenko Part II, Ch. 2, pp. 75-78)*:

$$\sigma_r(r) = \frac{M}{t(r)\,r\,A\,e}\left(R_n \int_{R_i}^{r} \frac{dA}{r'} - A'\right)$$

where $A' = \int_{R_i}^{r} b(r')\,dr'$ is the sub-area between $R_i$ and $r$. At both free surfaces ($r = R_i$ and $r = R_o$), $\sigma_r = 0$. Inside a rectangular or circular section, $\sigma_r$ stays small compared to $\sigma_\theta$. Inside a **T-section or I-section with a thin web**, however, $t(r)$ drops abruptly from flange width $b_f$ to web thickness $t_w$ at the web-flange junction $r_j$. That width drop multiplies $\sigma_r$ by the ratio $b_f / t_w$.

![[cb-02-radial-stress-and-curved-t.webp|660]]
*Fig. 2. (a) Curved T-section geometry and radial tension across the web-flange junction; (b) computed circumferential stress $\sigma_\theta$ and radial stress $\sigma_r$ through the depth for Worked Example 2 ($M = 12\text{ kN}\cdot\text{m}$).*

> [!tip] Quick fact
> - In a curved T-section or I-section with a wide flange and thin web, **radial tensile stress $\sigma_r$ at the web-flange junction can exceed the inner-fiber circumferential stress $\sigma_{\theta i}$**.
> - Because $\sigma_r$ and $\sigma_\theta$ act at right angles on the web junction, check the combined stress state with a failure theory (von Mises for ductile steel, maximum normal stress for cast iron) from [[Stress and Strain Transformation]].

> [!example] Worked Example 2. Radial stress at the web-flange junction of a curved T-section
> A curved steel T-section frame has an inner flange $b_f = 100\text{ mm}$ wide by $t_f = 16\text{ mm}$ thick ($R_i = 50\text{ mm}$ to $r_j = 66\text{ mm}$) and a web $t_w = 12\text{ mm}$ thick by $h_w = 84\text{ mm}$ deep ($r_j = 66\text{ mm}$ to $R_o = 150\text{ mm}$). Under a pure opening bending moment $M = 12\text{ kN}\cdot\text{m}$, find the circumferential stress at the inner fiber and the radial stress in the web right at the junction $r_j = 66\text{ mm}$. *(Modelled on Boresi and Schmidt 6e, Ch. 9, pp. 333-335)*
>
> **Basis:** pure bending ($N = 0$); Winkler-Bach circumferential stress; radial equilibrium at $r_j = 66\text{ mm}$ using web width $t_w = 12\text{ mm}$.
>
> **Step 1. Section properties $A$, $R$, $R_n$, and $e$.**
>
> $A_f = 100(16) = 1600\text{ mm}^2$ at $r_f = 58\text{ mm}$; $A_w = 12(84) = 1008\text{ mm}^2$ at $r_w = 108\text{ mm}$
>
> $A = 1600 + 1008 = 2608\text{ mm}^2$
>
> $R = \dfrac{1600(58) + 1008(108)}{2608} = 77.3252\text{ mm}$
>
> $I'_f = \int_{50}^{66} \dfrac{b_f}{r'}\,dr' = 100\ln\left(\dfrac{66}{50}\right) = 27.7632\text{ mm}$
>
> $I'_w = \int_{66}^{150} \dfrac{t_w}{r'}\,dr' = 12\ln\left(\dfrac{150}{66}\right) = 9.8518\text{ mm}$
>
> $R_n = \dfrac{2608}{27.7632 + 9.8518} = 69.3342\text{ mm}$, $e = 77.3252 - 69.3342 = 7.9910\text{ mm}$
>
> **Step 2. Circumferential stresses.**
>
> $\sigma_{\theta i} = \dfrac{(12 \times 10^6)(69.3342 - 50)}{(2608)(7.9910)(50)} = 222.7\text{ MPa}$ (tension)
>
> $\sigma_{\theta o} = \dfrac{(12 \times 10^6)(69.3342 - 150)}{(2608)(7.9910)(150)} = -309.7\text{ MPa}$ (compression)
>
> **Step 3. Radial stress in the web at $r_j = 66\text{ mm}$.**
>
> $F_{\theta,\text{flange}} = \dfrac{M}{A e}\left(R_n I'_f - A_f\right) = \dfrac{12 \times 10^6}{(2608)(7.9910)}\left(69.3342 \times 27.7632 - 1600\right) = 187.10\text{ kN}$
>
> $\sigma_{r,\text{web}} = \dfrac{F_{\theta,\text{flange}}}{t_w\,r_j} = \dfrac{187\,099\text{ N}}{(12\text{ mm})(66\text{ mm})} = 236.2\text{ MPa}$ (tension)
>
> > [!success] Answer
> > Inner circumferential stress $\sigma_{\theta i} = 222.7\text{ MPa}$ (tension); radial stress in the web at $r_j = 66\text{ mm}$ is $\sigma_r = 236.2\text{ MPa}$ (tension), which is **106 % of the inner-fiber circumferential stress**.

### 2.2 Flange distortion (Bleich's correction)

In a curved I-beam or T-beam with wide, thin overhanging flanges, the radial inward force on the flange tips bends the projecting flange legs transversely toward the center of curvature. Because the flange tips deflect radially, they relieve their own circumferential strain and shed load toward the web root, where stress rises above the simple Winkler-Bach value. H. Bleich showed that this effect can be accounted for by replacing the actual projecting flange width $b_p$ with a reduced effective width $b'_p = \alpha\,b_p$, where $\alpha$ depends on the dimensionless parameter $b_p^2 / (r_m t_f)$ ($r_m$ = mean flange radius, $t_f$ = flange thickness). Keeping $b_p^2 / (r_m t_f) < 0.4$ keeps flange distortion below 5 % *(Boresi and Schmidt 6e, Ch. 9, pp. 335-339)*.

### 2.3 Deflection of curved beams by Castigliano's theorem

Evaluating the strain energy $U = \frac{1}{2E}\int_V \sigma_\theta^2\,dV + \frac{k}{2G}\int_V \tau^2\,dV$ with the Winkler-Bach stress $\sigma_\theta = \frac{N}{A} + \frac{M(R_n - r)}{A e r}$ produces four distinct terms per unit arc length $R\,d\theta$ *(Budynas and Nisbett 11e, Sec. 4-9, pp. 176-180; Boresi and Schmidt 6e, Ch. 9, pp. 340-346)*:

$$U = \int \left(\frac{M^2}{2 A e E R} + \frac{N^2}{2 A E} - \frac{M N}{A E R} + \frac{k V^2}{2 A G}\right) R\,d\theta$$

The cross term $-MN/(AER)$ arises because the neutral axis and centroidal axis do not coincide: a positive opening moment $M$ (tension on inside) and a positive tensile normal force $N$ produce opposite-signed cross-products when integrated with $r\,dA$. By Castigliano's second theorem, the displacement $\delta$ in the direction of a load $P$ is $\delta = \partial U / \partial P$:

$$\delta = \int \frac{M}{A e E}\frac{\partial M}{\partial P}\,d\theta + \int \frac{N R}{A E}\frac{\partial N}{\partial P}\,d\theta - \int \frac{1}{A E}\left(M\frac{\partial N}{\partial P} + N\frac{\partial M}{\partial P}\right)d\theta + \int \frac{k V R}{A G}\frac{\partial V}{\partial P}\,d\theta$$

where $k$ is the transverse shear form factor ($k = 1.2$ for a rectangle, $10/9$ for a solid circle). When the beam is slender ($R/h > 10$), $AeR \to I$ and the axial, coupling, and shear terms become negligible, reducing the equation to the familiar slender-ring formula:

$$\delta \approx \int \frac{M}{E I}\frac{\partial M}{\partial P}\,R\,d\theta$$

> [!example] Worked Example 3. Opening deflection of a semicircular steel C-ring
> A semicircular steel ring ($E = 200\text{ GPa}$, $G = 77\text{ GPa}$) has mean radius $R = 80\text{ mm}$ and a rectangular cross-section $b = 30\text{ mm}$ wide by $h = 40\text{ mm}$ deep ($R/h = 2.0$). Opposing opening loads $P = 10\text{ kN}$ pull the two ends apart along the diameter. Find the total relative separation $\delta$ of the two ends using Castigliano's curved-beam equation, and compare it with the slender-ring approximation. *(Modelled on Budynas and Nisbett 11e, Ch. 4, pp. 178-180)*
>
> **Basis:** $R_i = 60\text{ mm}$, $R_o = 100\text{ mm}$; at angle $\theta \in [0, \pi]$ measured from one end, $M = PR\sin\theta$, $N = P\sin\theta$, and $V = P\cos\theta$; rectangular shear factor $k = 1.2$.
>
> **Step 1. Section properties.**
>
> $A = (30)(40) = 1200\text{ mm}^2$, $I = \dfrac{30(40)^3}{12} = 160\,000\text{ mm}^4$
>
> $R_n = \dfrac{40}{\ln(100/60)} = 78.3046\text{ mm}$, $e = 80 - 78.3046 = 1.6954\text{ mm}$
>
> **Step 2. Partial derivatives and trigonometric integrals.**
>
> $\dfrac{\partial M}{\partial P} = R\sin\theta$, $\dfrac{\partial N}{\partial P} = \sin\theta$, $\dfrac{\partial V}{\partial P} = \cos\theta$, and $\int_0^\pi \sin^2\theta\,d\theta = \int_0^\pi \cos^2\theta\,d\theta = \dfrac{\pi}{2}$
>
> **Step 3. Four Castigliano deflection terms.**
>
> $\delta_M = \dfrac{P R^2}{A e E}\cdot\dfrac{\pi}{2} = \dfrac{(10\,000)(80)^2}{(1200)(1.6954)(200\,000)}\cdot\dfrac{\pi}{2} = 0.2471\text{ mm}$
>
> $\delta_N = \dfrac{P R}{A E}\cdot\dfrac{\pi}{2} = \dfrac{(10\,000)(80)}{(1200)(200\,000)}\cdot\dfrac{\pi}{2} = 0.0052\text{ mm}$
>
> $\delta_{MN} = -\dfrac{2 P R}{A E}\cdot\dfrac{\pi}{2} = -2(0.00524) = -0.0105\text{ mm}$
>
> $\delta_V = \dfrac{k P R}{A G}\cdot\dfrac{\pi}{2} = \dfrac{1.2(10\,000)(80)}{(1200)(77\,000)}\cdot\dfrac{\pi}{2} = 0.0163\text{ mm}$
>
> **Step 4. Total deflection and slender-ring comparison.**
>
> $\delta = 0.2471 + 0.0052 - 0.0105 + 0.0163 = 0.2582\text{ mm}$
>
> $\delta_{\text{slender}} = \dfrac{\pi P R^3}{2 E I} = \dfrac{\pi (10\,000)(80)^3}{2(200\,000)(160\,000)} = 0.2513\text{ mm}$ (2.6 % below exact)
>
> > [!success] Answer
> > Total end separation $\delta = 0.258\text{ mm}$. Even at $R/h = 2$, the negative coupling term $\delta_{MN}$ partly offsets $\delta_N$ and $\delta_V$, so the slender-ring formula stays within 2.6 % for deflection even though straight-beam stress is off by 20 %.

---

## 3. Unsymmetric bending: general flexure formula and principal axes

In [[Bending]] Section 7, unsymmetric bending was analyzed only for cross-sections whose principal axes were already aligned with the horizontal and vertical coordinate axes (such as a tilted load on a rectangular beam). Structural angles ($L$-sections), Z-purlins, and asymmetric machine brackets have **no axis of symmetry aligned with the loading plane**. Even when a strictly vertical load passes through the shear center (so there is no twisting), the beam bends sideways as well as downward, and the neutral axis tilts away from the horizontal.

### 3.1 Product of inertia and principal axes

Take a right-handed centroidal coordinate system $(x, y, z)$ matching [[Bending]] Section 7: $x$ runs along the beam axis, $y$ points vertically upward, and $z$ points to the left when viewing the cross-section from the $+x$ end. The three second moments of area about the centroid are:

$$I_z = \int_A y^2\,dA, \qquad I_y = \int_A z^2\,dA, \qquad I_{yz} = \int_A y z\,dA$$

Unlike $I_z$ and $I_y$, the **product of inertia** $I_{yz}$ can be positive, negative, or zero. If either $y$ or $z$ is an axis of symmetry, $I_{yz} = 0$ and the axes are already principal. For composite shapes built from rectangles whose own local axes are parallel to $(y, z)$, the parallel-axis theorem gives:

$$I_{yz} = \sum \left(\bar{I}_{yz,k} + A_k\,y_k\,z_k\right)$$

where $\bar{I}_{yz,k} = 0$ for each rectangle and $(y_k, z_k)$ are the centroid coordinates of sub-area $k$ relative to the composite centroid.

Rotating the centroidal axes counterclockwise in the $(z, y)$ plane by angle $\phi$ (from $+z$ toward $+y$) defines new axes $(u, v)$:

$$u = z\cos\phi + y\sin\phi, \qquad v = -z\sin\phi + y\cos\phi$$

The product of inertia $I_{uv} = \frac{I_z - I_y}{2}\sin(2\phi) + I_{yz}\cos(2\phi)$ vanishes at the **principal axes** orientation $\phi_p$:

$$\tan(2\phi_p) = -\frac{2 I_{yz}}{I_z - I_y}$$

The principal moments of inertia $I_u$ and $I_v$ (the maximum and minimum second moments of area, found geometrically by Mohr's circle for inertia) are:

$$I_{1,2} = \frac{I_z + I_y}{2} \pm \sqrt{\left(\frac{I_z - I_y}{2}\right)^2 + I_{yz}^2}$$

*(Boresi and Schmidt 6e, Ch. 7, pp. 247-256; Ugural and Fenster 6e, Ch. 5, pp. 201-208; Hibbeler 10e, Ch. 6, pp. 322-328)*

### 3.2 General unsymmetric flexure formula (without rotating axes)

You do not need to rotate to principal axes to compute bending stress. Under pure bending, plane sections remain plane, so the longitudinal stress is a linear function of centroidal coordinates: $\sigma_x = a y + b z$. Enforcing moment equilibrium $M_z = -\int_A y\,\sigma_x\,dA$ and $M_y = \int_A z\,\sigma_x\,dA$ gives a $2 \times 2$ linear system in $(a, b)$ whose solution is the **general unsymmetric flexure formula**:

$$\sigma_x = -\frac{(M_z I_y + M_y I_{yz})\,y - (M_y I_z + M_z I_{yz})\,z}{I_y I_z - I_{yz}^2}$$

Check the sign convention against [[Bending]] Section 7: when $I_{yz} = 0$, this reduces identically to $\sigma_x = -\frac{M_z y}{I_z} + \frac{M_y z}{I_y}$. Setting $\sigma_x = 0$ gives the equation of the **neutral axis**, which always passes through the centroid at angle $\alpha$ measured from the $+z$ axis toward $+y$:

$$\tan\alpha = \frac{y_{\text{NA}}}{z_{\text{NA}}} = \frac{M_y I_z + M_z I_{yz}}{M_z I_y + M_y I_{yz}}$$

> [!info] Generalized flexure formula
> The **generalized flexure formula** gives the normal stress at any point $(y, z)$ of an arbitrary elastic cross-section using centroidal axes that need not be principal, provided the transverse load acts through the shear center so no twisting occurs.
>
> Formula: $\sigma_x = -\dfrac{(M_z I_y + M_y I_{yz})y - (M_y I_z + M_z I_{yz})z}{I_y I_z - I_{yz}^2}$
>
> Units: MPa ($\text{N/mm}^2$) when $M$ is in $\text{N}\cdot\text{mm}$, $y, z$ in mm, and $I$ in $\text{mm}^4$.
>
> *(Boresi and Schmidt 6e, Ch. 7, pp. 252-258; Ugural and Fenster 6e, Ch. 5, pp. 204-210)*

### 3.3 Skew deflection of unsymmetric beams

To compute deflections, resolving the load onto the **principal axes** $(u, v)$ is the cleanest route because the two bending planes decouple completely. If a cantilever of length $L$ carries a tip load with principal components $P_u$ (bending about the $v$-axis, stiffness $E I_v$) and $P_v$ (bending about the $u$-axis, stiffness $E I_u$), the tip deflections along the principal axes are:

$$\delta_u = \frac{P_u L^3}{3 E I_v}, \qquad \delta_v = \frac{P_v L^3}{3 E I_u}$$

Rotating $(\delta_u, \delta_v)$ back to $(z, y)$ gives the horizontal and vertical deflections. Because every cross-section rotates strictly about the neutral axis, **the total deflection vector $\vec{\delta}$ is always perpendicular to the neutral axis**, not parallel to the applied load *(Boresi and Schmidt 6e, Ch. 7, pp. 262-268)*.

![[cb-03-unsymmetric-angle-na.webp|580]]
*Fig. 3. Unequal-leg angle ($100 \times 75 \times 10\text{ mm}$) under $M_z = -3.0\text{ kN}\cdot\text{m}$ (Worked Example 4), showing centroidal axes $(z, y)$, principal axes $(u, v)$, tilted neutral axis NA ($\alpha = -40.0^\circ$), deflection vector $\vec{\delta} \perp \text{NA}$, and extreme corner stresses.*

> [!tip] Quick fact
> - In unsymmetric bending, the **neutral axis** is always perpendicular to the **deflection direction**, while the load generally acts at a skew angle.
> - When a section has a large principal inertia ratio $I_u / I_v$ (such as an angle or Z-purlin), the beam deflects mostly along the weak principal axis even under a vertical load.

> [!example] Worked Example 4. Unequal-leg angle cantilever under vertical load
> A $100 \times 75 \times 10\text{ mm}$ steel angle cantilever ($L = 1.5\text{ m}$, $E = 200\text{ GPa}$) has its 100 mm leg vertical (along $+y$) and its 75 mm leg horizontal (along $+z$, to the left in cross-section view). A downward vertical tip load $P = 2.0\text{ kN}$ acts through the shear center (the heel intersection of the leg centerlines). At the fixed support this creates $M_z = -PL = -3.0\text{ kN}\cdot\text{m}$ and $M_y = 0$. Find the neutral-axis orientation, the maximum tensile and compressive stresses at the fixed end (verifying with principal axes), and the tip deflection components. *(Modelled on Boresi and Schmidt 6e, Ch. 7, pp. 260-265)*
>
> **Basis:** origin of construction at the outer heel $(Z = 0, Y = 0)$; vertical leg $10 \times 100\text{ mm}$ and remaining horizontal leg $65 \times 10\text{ mm}$; load passes through shear center so no torsion occurs.
>
> **Step 1. Centroid and centroidal second moments of area.**
>
> $A_1 = 10(100) = 1000\text{ mm}^2$ at $(Z_1, Y_1) = (5, 50)\text{ mm}$
>
> $A_2 = 65(10) = 650\text{ mm}^2$ at $(Z_2, Y_2) = (42.5, 5)\text{ mm}$; $A = 1650\text{ mm}^2$
>
> $\bar{Y} = \dfrac{1000(50) + 650(5)}{1650} = 32.273\text{ mm}$, $\bar{Z} = \dfrac{1000(5) + 650(42.5)}{1650} = 19.773\text{ mm}$
>
> $I_z = \left[\dfrac{10(100)^3}{12} + 1000(17.727)^2\right] + \left[\dfrac{65(10)^3}{12} + 650(-27.273)^2\right] = 1.6365 \times 10^6\text{ mm}^4$
>
> $I_y = \left[\dfrac{100(10)^3}{12} + 1000(-14.773)^2\right] + \left[\dfrac{10(65)^3}{12} + 650(22.727)^2\right] = 0.7912 \times 10^6\text{ mm}^4$
>
> $I_{yz} = 1000(17.727)(-14.773) + 650(-27.273)(22.727) = -0.6648 \times 10^6\text{ mm}^4$
>
> **Step 2. Neutral-axis angle and stresses by the general formula.**
>
> $D = I_y I_z - I_{yz}^2 = (0.7912)(1.6365) \times 10^{12} - (-0.6648 \times 10^6)^2 = 0.8528 \times 10^{12}\text{ mm}^8$
>
> With $M_y = 0$, $\tan\alpha = \dfrac{I_{yz}}{I_y} = \dfrac{-0.6648}{0.7912} = -0.8402 \implies \alpha = -40.04^\circ$ from the $+z$ axis.
>
> $\sigma_x = -\dfrac{M_z I_y}{D}\,y + \dfrac{M_z I_{yz}}{D}\,z = (2.7834\text{ MPa/mm})\,y + (2.3386\text{ MPa/mm})\,z$
>
> Checking the extreme corners farthest from the neutral axis:
>
> Corner B (top inner corner of vertical leg, $y = +67.73\text{ mm}$, $z = -9.77\text{ mm}$): $\sigma_B = 2.7834(67.73) + 2.3386(-9.77) = +165.6\text{ MPa}$ (tension)
>
> Corner C (outer heel, $y = -32.27\text{ mm}$, $z = -19.77\text{ mm}$): $\sigma_C = 2.7834(-32.27) + 2.3386(-19.77) = -136.1\text{ MPa}$ (compression)
>
> **Step 3. Principal-axis check and tip deflection.**
>
> $\tan(2\phi_1) = \dfrac{-2(-0.6648)}{1.6365 - 0.7912} = +1.5729 \implies \phi_1 = +28.78^\circ$
>
> $I_u = 2.0016 \times 10^6\text{ mm}^4$, $I_v = 0.4261 \times 10^6\text{ mm}^4$
>
> Resolving $P_y = -2000\text{ N}$ onto $(u, v)$: $P_u = -2000\sin(28.78^\circ) = -962.8\text{ N}$, $P_v = -2000\cos(28.78^\circ) = -1753.0\text{ N}$
>
> $\delta_u = \dfrac{(-962.8)(1500)^3}{3(200\,000)(0.4261 \times 10^6)} = -12.71\text{ mm}$, $\delta_v = \dfrac{(-1753.0)(1500)^3}{3(200\,000)(2.0016 \times 10^6)} = -4.93\text{ mm}$
>
> Rotating back to $(z, y)$: $\delta_z = \delta_u\cos\phi_1 - \delta_v\sin\phi_1 = -8.77\text{ mm}$, $\delta_y = \delta_u\sin\phi_1 + \delta_v\cos\phi_1 = -10.44\text{ mm}$, $|\delta| = 13.63\text{ mm}$
>
> Orthogonality check: $\delta_y\sin(-40.04^\circ) + \delta_z\cos(-40.04^\circ) = (-10.44)(-0.6433) + (-8.77)(0.7656) = 0.00\text{ mm}$.
>
> > [!success] Answer
> > Neutral axis at $\alpha = -40.0^\circ$ from $+z$; $\sigma_{\max,T} = 165.6\text{ MPa}$ at corner B, $\sigma_{\max,C} = 136.1\text{ MPa}$ at heel C (ignoring $I_{yz}$ would have underpredicted peak tension as $124.2\text{ MPa}$, a 25 % error). Tip deflects $10.44\text{ mm}$ downward and $8.77\text{ mm}$ sideways ($|\delta| = 13.63\text{ mm}$ perpendicular to the neutral axis).

---

## 4. Shear flow and shear center in thin-walled open sections

[[Transverse Shear]] Section 5 introduced the shear center $S$ as the point through which a transverse load must act so a thin-walled beam bends without twisting, and solved the symmetric channel ($e = 3b^2/(h + 6b)$). Real airframes, cold-formed steel purlins, and machine-tool guideways use curved arcs, slit tubes, unequal-flange I-beams, and asymmetric open sections where the shear center can sit far outside the material.

### 4.1 General shear flow for arbitrary open sections

When a thin-walled open section has no axis of symmetry ($I_{yz} \neq 0$), longitudinal equilibrium on a differential wall strip of length $dx$ and arc coordinate $s$ (measured from a free edge where $q = 0$) couples directly to the generalized flexure formula of Section 3. Differentiating $\sigma_x$ with respect to $x$ and using $dM_z/dx = V_y$ and $dM_y/dx = -V_z$ gives the **general open-section shear flow** *(Boresi and Schmidt 6e, Ch. 8, pp. 285-296; Ugural and Fenster 6e, Ch. 6, pp. 242-252)*:

$$q(s) = -\frac{V_y I_y - V_z I_{yz}}{I_y I_z - I_{yz}^2}\,Q_z(s) - \frac{V_z I_z - V_y I_{yz}}{I_y I_z - I_{yz}^2}\,Q_y(s)$$

where $Q_z(s) = \int_0^s y\,t\,ds'$ and $Q_y(s) = \int_0^s z\,t\,ds'$. When $(y, z)$ are principal axes ($I_{yz} = 0$), this simplifies to the decoupled form:

$$q(s) = -\frac{V_y}{I_z}\,Q_z(s) - \frac{V_z}{I_y}\,Q_y(s)$$

To locate both coordinates $(y_S, z_S)$ of the shear center for an unsymmetric section:

1. Apply a vertical shear $V_y$ alone ($V_z = 0$) and sum moments of the internal shear flow about any convenient reference point $O$ to find the horizontal coordinate $z_S$ from $V_y z_S = \int q\,r_\perp\,ds$.
2. Apply a horizontal shear $V_z$ alone ($V_y = 0$) and equate moments about $O$ to find the vertical coordinate $y_S$.

### 4.2 Catalog of classic open-section shear centers

The table below collects the standard closed-form shear center locations for thin-walled open sections of constant thickness $t$ (except where unequal flange inertias $I_1, I_2$ are shown).

| Open section | Symmetry | Shear center $S$ location |
|---|---|---|
| Symmetric C-channel (flanges $b$, web $h$, uniform $t$) | 1 axis | On symmetry axis, $e = \dfrac{3b^2}{h + 6b}$ outside web |
| Unequal-flange I-beam (flange inertias $I_1, I_2$ about web axis, depth $h$) | 1 axis (web) | On web centerline, $e_1 = \dfrac{h I_2}{I_1 + I_2}$ from flange 1 |
| Semicircular arc (radius $R$, uniform $t$) | 1 axis | On symmetry axis, $e = \dfrac{4R}{\pi} \approx 1.273 R$ from center $O$ |
| Split circular tube (radius $R$, slit on one side, uniform $t$) | 1 axis | On symmetry axis, $e = 2R$ from center $O$ (opposite slit) |
| Lipped C-channel (flange $b$, web $h$, inward lips $c$, uniform $t$) | 1 axis | $e = \dfrac{b h^2 t}{4 I_z}\left(b + 2c - \dfrac{4 c^2}{h} + \dfrac{4 c^3}{3 h^2}\right)$ outside web |
| Point-symmetric Z-section (equal flanges, uniform $t$) | Point-symmetric | Coincides with the **centroid $C$** |
| Angle ($L$) or T-section (two straight legs) | 0 or 1 axis | At the **intersection of the leg centerlines** |

*(Boresi and Schmidt 6e, Ch. 8, pp. 288-298; Ugural and Fenster 6e, Ch. 6, pp. 244-254; Hibbeler 10e, Ch. 7, pp. 388-394)*

![[cb-04-open-section-shear-centers.webp|640]]
*Fig. 4. Shear flow directions and shear center locations $S$ for four classic thin-walled open sections: (a) unequal-flange I-beam, (b) semicircular arc, (c) split circular tube, and (d) point-symmetric Z-section.*

> [!tip] Quick fact
> - Cutting a single lengthwise slit down a thin circular tube moves its shear center from the **center of the circle** all the way out to **$e = 2R$** on the opposite side (one full radius outside the outer wall).
> - In a point-symmetric **Z-section**, the two flange forces point in the **same horizontal direction**, so their moments about the centroid cancel identically ($F_f(h/2) - F_f(h/2) = 0$) and $S = C$.

> [!example] Worked Example 5. Shear center of a split circular tube
> A thin-walled circular tube of mean radius $R = 50\text{ mm}$ and wall thickness $t = 2\text{ mm}$ has a narrow longitudinal slit along the horizontal symmetry axis at $\phi = 0$. It carries a vertical downward shear force $V = 5.0\text{ kN}$. Derive the shear flow $q(\phi)$, find the maximum shear stress, and locate the shear center $S$ from the tube center $O$. *(Modelled on Hibbeler 10e, Ch. 7, pp. 390-393; Boresi and Schmidt 6e, Ch. 8, pp. 292-294)*
>
> **Basis:** thin-wall approximation $I_z = \pi R^3 t$; angle $\phi$ measured counterclockwise from the slit ($\phi = 0$ to $2\pi$); $y = R\sin\phi$, $ds = R\,d\phi$.
>
> **Step 1. Second moment of area and first moment $Q_z(\phi)$.**
>
> $I_z = \pi (50\text{ mm})^3 (2\text{ mm}) = 785\,398\text{ mm}^4$
>
> $Q_z(\phi) = \int_0^\phi (R\sin\alpha)\,t\,(R\,d\alpha) = R^2 t (1 - \cos\phi)$
>
> **Step 2. Shear flow distribution and maximum shear stress.**
>
> $q(\phi) = \dfrac{V Q_z(\phi)}{I_z} = \dfrac{V R^2 t (1 - \cos\phi)}{\pi R^3 t} = \dfrac{V}{\pi R}(1 - \cos\phi)$
>
> Maximum shear flow occurs directly opposite the slit at $\phi = \pi$ ($\cos\pi = -1$):
>
> $q_{\max} = \dfrac{2 V}{\pi R} = \dfrac{2(5000\text{ N})}{\pi (50\text{ mm})} = 63.66\text{ N/mm}$
>
> $\tau_{\max} = \dfrac{q_{\max}}{t} = \dfrac{63.66\text{ N/mm}}{2\text{ mm}} = 31.8\text{ MPa}$
>
> **Step 3. Shear center by moments about the center $O$.**
>
> Every wall element has moment arm $R$ about $O$:
>
> $M_O = \int_0^{2\pi} q(\phi)\,R\,(R\,d\phi) = \dfrac{V R}{\pi}\int_0^{2\pi} (1 - \cos\phi)\,d\phi = \dfrac{V R}{\pi}(2\pi - 0) = 2 V R$
>
> Equating $V e = M_O = 2 V R$:
>
> $e = 2 R = 2(50\text{ mm}) = 100.0\text{ mm}$
>
> > [!success] Answer
> > $q(\phi) = \frac{V}{\pi R}(1 - \cos\phi)$, $\tau_{\max} = 31.8\text{ MPa}$ opposite the slit, and the shear center lies at $e = 2R = 100.0\text{ mm}$ from the center $O$ on the side opposite the slit.

> [!example] Worked Example 6. Shear center of an unequal-flange I-section
> An I-section has a vertical web of centerline height $h = 160\text{ mm}$ and thickness $t_w = 6\text{ mm}$, a top flange $b_1 = 120\text{ mm}$ wide by $t_1 = 8\text{ mm}$ thick, and a bottom flange $b_2 = 60\text{ mm}$ wide by $t_2 = 8\text{ mm}$ thick. Locate the shear center $S$ and find the shear force carried by each flange under a horizontal load $V_z = 15\text{ kN}$. *(Modelled on Ugural and Fenster 6e, Ch. 6, pp. 246-249)*
>
> **Basis:** the vertical web centerline is an axis of symmetry, so $S$ lies on the web; thin-wall approximation ignores $h t_w^3 / 12$ ($0.22\%$ of $I_y$).
>
> **Step 1. Flange moments of inertia about the vertical web axis.**
>
> $I_{1y} = \dfrac{t_1 b_1^3}{12} = \dfrac{8(120)^3}{12} = 1.1520 \times 10^6\text{ mm}^4$
>
> $I_{2y} = \dfrac{t_2 b_2^3}{12} = \dfrac{8(60)^3}{12} = 0.1440 \times 10^6\text{ mm}^4$
>
> $I_y = I_{1y} + I_{2y} = 1.2960 \times 10^6\text{ mm}^4$
>
> **Step 2. Shear force in each flange.**
>
> Integrating $q = (V_z/I_y) Q_y$ across each flange yields $V_k = V_z (I_{ky}/I_y)$:
>
> $V_1 = 15\text{ kN}\left(\dfrac{1.1520}{1.2960}\right) = 13.33\text{ kN}$ (88.9 %), $V_2 = 15\text{ kN}\left(\dfrac{0.1440}{1.2960}\right) = 1.67\text{ kN}$ (11.1 %)
>
> **Step 3. Shear center distance $e_1$ below the top flange.**
>
> Summing moments about the top flange centerline ($V_z e_1 = V_2 h$):
>
> $e_1 = \dfrac{h I_{2y}}{I_{1y} + I_{2y}} = \dfrac{160(0.1440)}{1.2960} = 17.78\text{ mm}$
>
> > [!success] Answer
> > The shear center lies on the web centerline **$17.78\text{ mm}$ below the top flange** (pulled strongly toward the stiffer flange, which carries 88.9 % of the horizontal shear).

---

## 5. Shear flow and shear center in closed thin-walled sections

Close the open face of a C-channel with a thin cover plate to form a rectangular box girder or aircraft wing D-spar, and two major changes occur immediately. First, torsional stiffness increases by two orders of magnitude because torque is carried by a continuous shear-flow loop ([[Torsion]]). Second, there is **no longer a free edge where $q = 0$**, so equilibrium alone cannot determine the shear flow distribution: the closed cell is statically indeterminate to the first degree.

### 5.1 Cut-and-restore method and Bredt-Batho compatibility

To solve a single-cell closed thin-walled section carrying a transverse shear force $V$ (along a principal axis $y$), decompose the total shear flow $q(s)$ into two parts:

$$q(s) = q_b(s) + q_0$$

1. **Make a virtual cut** at any convenient point $s = 0$ on the cell perimeter. The cut creates an open section whose **base shear flow** $q_b(s)$ starts at zero at the cut and follows the open-section formula $q_b(s) = -(V/I_z) Q_z(s)$.
2. **Restore continuity** by adding an unknown constant circulating shear flow $q_0$ around the entire closed loop. Because $q_0$ is constant around a closed loop, its net horizontal and vertical force resultants are zero, so adding $q_0$ never disturbs force equilibrium; it adds only a pure torque $T_0 = 2 A_m q_0$, where $A_m$ is the area enclosed by the wall centerline.

From [[Torsion]], the rate of twist per unit length of a closed thin-walled tube with shear flow $q(s)$ is given by the Bredt-Batho compatibility equation:

$$\frac{d\theta}{dx} = \frac{1}{2 G A_m}\oint \frac{q(s)}{t(s)}\,ds$$

By definition, a load passing through the **shear center** produces **zero twist** ($d\theta/dx = 0$). Setting the loop integral to zero solves directly for the unknown constant flow $q_0$ *(Boresi and Schmidt 6e, Ch. 8, pp. 285-296; Ugural and Fenster 6e, Ch. 6, pp. 242-252)*:

$$\oint \frac{q_b(s) + q_0}{t(s)}\,ds = 0 \implies q_0 = -\frac{\oint \dfrac{q_b(s)}{t(s)}\,ds}{\oint \dfrac{ds}{t(s)}}$$

Once $q_0$ is known, the total shear flow $q(s) = q_b(s) + q_0$ is completely fixed. Taking moments of $q(s)$ about any convenient reference point $O$ (such as one web centerline) locates the shear center $e$:

$$V e = \oint q(s)\,r_\perp\,ds = \oint q_b(s)\,r_\perp\,ds + 2 A_m q_0$$

> [!info] Zero-twist compatibility condition
> For a closed thin-walled cell loaded through its shear center, the line integral of shear strain $\gamma = q/(Gt)$ around the closed perimeter must vanish so the cross-section bends without twisting.
>
> Formula: $\oint \dfrac{q_b(s) + q_0}{t(s)}\,ds = 0 \implies q_0 = -\dfrac{\oint (q_b/t)\,ds}{\oint (1/t)\,ds}$
>
> Units: $q_0$ in N/mm (N/m); $t$ and $ds$ in mm (m).
>
> *(Boresi and Schmidt 6e, Ch. 8, pp. 285-296; Ugural and Fenster 6e, Ch. 6, pp. 242-252)*

![[cb-05-closed-cell-shear-flow.webp|660]]
*Fig. 5. Single-cell rectangular box beam with unequal webs ($t_1 = 6\text{ mm}$, $t_3 = 2\text{ mm}$, $t_f = 3\text{ mm}$) from Worked Example 7: (a) virtual cut at the top-right corner and constant circulating flow $q_0 = -28\text{ N/mm}$; (b) final shear flow distribution and shear center $S$ ($e = 22.0\text{ mm}$) versus centroid $C$ ($33.3\text{ mm}$).*

> [!tip] Quick fact
> - Unlike an open channel (whose shear center lies **outside** the web), a single-cell closed box with unequal webs always has its shear center **inside the cell**, shifted closer to the thicker web than the centroid is.
> - You can place the virtual cut **anywhere** on the perimeter; changing the cut location shifts both $q_b$ and $q_0$ by a constant, leaving the total shear flow $q = q_b + q_0$ and the shear center $S$ unchanged.

> [!example] Worked Example 7. Shear flow and shear center of an asymmetric closed box beam
> A single-cell rectangular thin-walled box beam has centerline dimensions $b = 100\text{ mm}$ wide by $h = 150\text{ mm}$ deep. The left web has thickness $t_1 = 6\text{ mm}$, the right web has $t_3 = 2\text{ mm}$, and both horizontal flanges have $t_f = 3\text{ mm}$. A vertical downward shear force $V = 20\text{ kN}$ acts through the shear center. Find the constant flow $q_0$, the peak shear stress in each web, and the horizontal distance $e$ of the shear center $S$ from the left web centerline. *(Modelled on Boresi and Schmidt 6e, Ch. 8, pp. 299-306)*
>
> **Basis:** horizontal mid-plane is an axis of symmetry, so $S$ lies on the horizontal axis; virtual cut at the top-right corner ($s = 0$), tracing counterclockwise (CCW positive) around top flange (wall 2), left web (wall 1), bottom flange (wall 4), and right web (wall 3).
>
> **Step 1. Moment of inertia $I_z$ and enclosed area $A_m$.**
>
> $I_z = \dfrac{6(150)^3}{12} + \dfrac{2(150)^3}{12} + 2(100)(3)(75)^2 = 1.6875 \times 10^6 + 0.5625 \times 10^6 + 3.3750 \times 10^6 = 5.6250 \times 10^6\text{ mm}^4$
>
> $A_m = (100\text{ mm})(150\text{ mm}) = 15\,000\text{ mm}^2$
>
> **Step 2. Base open-section shear flow $q_b(s)$ (CCW from top-right cut).**
>
> With $V / I_z = 20\,000 / (5.6250 \times 10^6) = 3.5556 \times 10^{-3}\text{ N/mm}^4$:
>
> Wall 2 (top flange, right to left, $s \in [0, 100]$): $q_{b2}(s) = \dfrac{V}{I_z}(3)(75)s = 0.800 s\text{ N/mm}$ (reaches $80.0\text{ N/mm}$ at top-left)
>
> Wall 1 (left web, top to bottom, $s_1 \in [0, 150]$): $q_{b1}(s_1) = 80.0 + \dfrac{V}{I_z}(6)\left(75 s_1 - \dfrac{s_1^2}{2}\right)$ (peaks at $140.0\text{ N/mm}$ at mid-height)
>
> Wall 4 (bottom flange, left to right, $s_4 \in [0, 100]$): $q_{b4}(s_4) = 80.0 - 0.800 s_4\text{ N/mm}$ (drops to $0$ at bottom-right)
>
> Wall 3 (right web, bottom to top, $s_3 \in [0, 150]$): $q_{b3}(s_3) = \dfrac{V}{I_z}(2)\left(-75 s_3 + \dfrac{s_3^2}{2}\right)$ (peaks at $-20.0\text{ N/mm}$ at mid-height)
>
> **Step 3. Zero-twist compatibility for $q_0$.**
>
> $\oint \dfrac{ds}{t} = \dfrac{100}{3} + \dfrac{150}{6} + \dfrac{100}{3} + \dfrac{150}{2} = 33.333 + 25.000 + 33.333 + 75.000 = 166.667$
>
> $\int_{\text{wall 2}} \dfrac{q_{b2}}{t_f}\,ds = \dfrac{0.5(80.0)(100)}{3} = 1333.33\text{ N/mm}$; $\int_{\text{wall 4}} \dfrac{q_{b4}}{t_f}\,ds = 1333.33\text{ N/mm}$
>
> $\int_{\text{wall 1}} \dfrac{q_{b1}}{t_1}\,ds = \dfrac{80.0(150) + (2/3)(60.0)(150)}{6} = 3000.00\text{ N/mm}$
>
> $\int_{\text{wall 3}} \dfrac{q_{b3}}{t_3}\,ds = \dfrac{(2/3)(-20.0)(150)}{2} = -1000.00\text{ N/mm}$
>
> $\oint \dfrac{q_b}{t}\,ds = 1333.33 + 3000.00 + 1333.33 - 1000.00 = 4666.67\text{ N/mm}$
>
> $q_0 = -\dfrac{4666.67}{166.667} = -28.00\text{ N/mm}$ (clockwise)
>
> **Step 4. Peak web shear stresses and shear center $e$ from left web.**
>
> Left web (mid-height, downward): $q_{1,\max} = 140.0 - 28.0 = 112.0\text{ N/mm}$, $\tau_{1,\max} = 112.0 / 6 = 18.67\text{ MPa}$
>
> Right web (mid-height, downward): $q_{3,\max} = |-20.0 - 28.0| = 48.0\text{ N/mm}$, $\tau_{3,\max} = 48.0 / 2 = 24.00\text{ MPa}$
>
> Vertical forces in webs: $F_1 = (80.0 - 28.0)(150) + \frac{2}{3}(60.0)(150) = 13.80\text{ kN}$; $F_3 = 28.0(150) + \frac{2}{3}(20.0)(150) = 6.20\text{ kN}$ (check: $F_1 + F_3 = 20.00\text{ kN}$).
>
> Horizontal flange force (top leftward, bottom rightward): $F_2 = F_4 = \frac{1}{2}(80.0)(100) - 28.0(100) = 1.20\text{ kN}$.
>
> Summing moments about the left web centerline ($V e = F_3 b - F_2 h$):
>
> $e = \dfrac{(6.20\text{ kN})(100\text{ mm}) - (1.20\text{ kN})(150\text{ mm})}{20.0\text{ kN}} = \dfrac{620 - 180}{20.0} = 22.00\text{ mm}$
>
> > [!success] Answer
> > $q_0 = -28.0\text{ N/mm}$ (clockwise); $\tau_{1,\max} = 18.7\text{ MPa}$ in the thick web and $\tau_{3,\max} = 24.0\text{ MPa}$ in the thin web; the shear center lies **$e = 22.0\text{ mm}$ to the right of the thick web** (closer to the thick web than the centroid at $33.3\text{ mm}$).

---

## 6. Self-checks

> [!question]- 1. Why does the neutral axis of a curved beam always shift toward the center of curvature rather than away from it?
> > [!success]- Answer
> > Inner fibers have a shorter initial arc length $r\,d\theta$ than outer fibers, so the same cross-section rotation $d\phi$ produces higher strain (and stress) on the inside of the bend. To keep the total tensile force equal to the total compressive force under pure bending ($\int \sigma_\theta\,dA = 0$), the neutral axis must move inward to shrink the high-stress inner zone and widen the low-stress outer zone.

> [!question]- 2. In a curved beam carrying an eccentric tensile load $P$, why must $M$ be computed about the centroidal axis (radius $R$) instead of the neutral axis (radius $R_n$)?
> > [!success]- Answer
> > The Winkler-Bach equation $\sigma_\theta = M(R_n - r)/(Aer)$ was derived using moment equilibrium about the centroidal axis so that the uniform direct stress $N/A$ and the pure bending stress $\sigma_\theta$ decouple cleanly. Computing $M$ about $R_n$ while still adding $N/A$ introduces an error equal to $N e$ in the moment.

> [!question]- 3. When can the radial stress $\sigma_r$ in a curved beam govern the design over the circumferential bending stress $\sigma_\theta$?
> > [!success]- Answer
> > In a curved T-section or I-section with a wide inner flange and a narrow web, the radial resultant of the flange circumferential tension must pass through the thin web at the junction $r_j$. Because the width drops sharply from $b_f$ to $t_w$, $\sigma_r$ spikes by the ratio $b_f / t_w$ and can exceed $\sigma_{\theta i}$ (as in Worked Example 2, where $\sigma_r = 236.2\text{ MPa}$ exceeded $\sigma_{\theta i} = 222.7\text{ MPa}$).

> [!question]- 4. A vertical downward load acts through the shear center of an unequal-leg angle cantilever. Does the tip deflect straight down?
> > [!success]- Answer
> > No. Because the vertical and horizontal centroidal axes are not principal axes ($I_{yz} \neq 0$), the neutral axis tilts away from the horizontal ($\tan\alpha = I_{yz}/I_y$). The tip deflects strictly perpendicular to the tilted neutral axis, so it moves sideways as well as downward.

> [!question]- 5. A rectangular beam has $I_z = 4 I_y$. If a bending moment vector is tilted $10^\circ$ off the strong $z$-axis, is the neutral axis tilted more than $10^\circ$ or less than $10^\circ$?
> > [!success]- Answer
> > More than $10^\circ$: $\tan\alpha = (I_z/I_y)\tan\theta = 4\tan 10^\circ = 0.7053$, so $\alpha = 35.2^\circ$. The neutral axis always swings closer to the weak principal axis than the moment vector does.

> [!question]- 6. Why does the shear center of a point-symmetric Z-section lie at its centroid, whereas the shear center of a C-channel lies outside the web?
> > [!success]- Answer
> > In a C-channel, the two flange shear forces point in opposite horizontal directions and form a net torque $F_f h$ that must be balanced by shifting the load $V$ outside the web. In a Z-section, the two flanges extend on opposite sides of the web so their shear forces point in the same horizontal direction; their moments about the centroid are equal and opposite, so the net torque about $C$ is zero.

> [!question]- 7. If you move the virtual cut of a single-cell closed box beam from the top-right corner to the bottom-left corner, how do $q_b(s)$, $q_0$, and the final shear flow $q(s)$ change?
> > [!success]- Answer
> > Both $q_b(s)$ and $q_0$ shift by equal and opposite constants, so their sum $q(s) = q_b(s) + q_0$ and the resulting shear center position $e$ remain completely unchanged.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Curved-beam extreme stresses (Winkler-Bach vs. $K_i$ shortcut)
- **Spot it:** crane hook, C-frame, chain link, or curved bar with $R_i$, $R_o$, or $R/h < 5$ asking for inner/outer fiber stress.
- **3-Minute Steps:**
  1. For a symmetric rectangle or circle, check $R/c$; if $K_i$ is known or quickly computed, use $\sigma_{bi} = K_i (Mc/I)$ directly.
  2. For a trapezoid, T-section, or I-section, compute $A = \sum A_k$, $R = (\sum A_k r_k)/A$, and $\int (dA/r) = \sum b_k \ln(r_{\text{out},k}/r_{\text{in},k})$.
  3. Compute $R_n = A / \int (dA/r)$ to **5 significant figures**, then $e = R - R_n$.
  4. Compute $M$ about the **centroidal axis** ($R$), evaluate $\sigma_{bi} = M(R_n - R_i)/(AeR_i)$ and $\sigma_{bo} = -M(R_o - R_n)/(AeR_o)$, and add $\sigma_d = N/A$.
- **Traps and conventions:** rounding $R_n$ to 3 digits ruins $e = R - R_n$; taking $M$ about $R_n$ instead of $R$ double-counts the shift.
- **Sanity check:** $R_i < R_n < R < R_o$; for pure opening bending on a symmetric section, $|\sigma_{bi}| > Mc/I > |\sigma_{bo}|$.

### Pattern 2. Radial stress and Castigliano deflection of curved beams
- **Spot it:** curved T-section or I-section asking for radial web stress $\sigma_r$, or a semicircular ring / C-frame asking for opening deflection $\delta$.
- **3-Minute Steps:**
  1. For radial stress at junction $r_j$, compute the flange integral $I'_f = b_f \ln(r_j/R_i)$ and flange area $A_f$, then $\sigma_r = \frac{M}{t_w r_j A e}(R_n I'_f - A_f)$.
  2. For deflection of a curved ring with $R/h > 5$, use the slender-ring integral $\delta \approx \int \frac{M}{EI}\frac{\partial M}{\partial P} R\,d\theta$ (for a semicircular ring with end loads $P$, $\delta = \pi P R^3 / (2EI)$).
  3. For thick rings ($R/h \le 5$), add the exact Winkler-Bach $M$, $N$, $-MN$, and $kV$ terms.
- **Traps and conventions:** dividing $F_\theta$ by flange width $b_f$ instead of web thickness $t_w$ misses the peak radial stress by a factor of $b_f / t_w$.
- **Sanity check:** $\sigma_r = 0$ at $R_i$ and $R_o$, and $\sigma_r > 0$ (tension) under an opening moment.

### Pattern 3. Unsymmetric bending ($I_{yz} \neq 0$)
- **Spot it:** unequal-leg angle, Z-section, or skewed load on a beam asking for neutral-axis angle $\alpha$, maximum corner stress, or sideways deflection.
- **3-Minute Steps:**
  1. Compute centroidal $I_z$, $I_y$, and $I_{yz} = \sum A_k y_k z_k$ (carefully tracking the signs of $y_k$ and $z_k$).
  2. For stress only, skip rotation and plug straight into $\sigma_x = -\frac{(M_z I_y + M_y I_{yz})y - (M_y I_z + M_z I_{yz})z}{I_y I_z - I_{yz}^2}$.
  3. Find the neutral axis $\tan\alpha = (M_y I_z + M_z I_{yz}) / (M_z I_y + M_y I_{yz})$ and evaluate $\sigma_x$ at the corners farthest from that line.
  4. For deflection, rotate to principal axes ($\tan 2\phi_p = -2 I_{yz}/(I_z - I_y)$), compute $\delta_u$ and $\delta_v$, and rotate back.
- **Traps and conventions:** forgetting the sign of $I_{yz}$ flips the tilt of the neutral axis to the wrong quadrant.
- **Sanity check:** the computed deflection vector must satisfy $\vec{\delta} \cdot \hat{n}_{\text{NA}} = 0$ (perpendicular to the neutral axis).

### Pattern 4. Shear center of thin-walled open sections
- **Spot it:** channel, unequal-flange I-beam, semicircular arc, split tube, Z-section, or L-angle asking for the twist-free load position $e$.
- **3-Minute Steps:**
  1. Check symmetry first: $S$ lies on any symmetry axis, at the leg intersection of an L or T, and at the centroid of a point-symmetric Z.
  2. Recall fast closed forms: channel $e = 3b^2/(h + 6b)$; unequal-flange I-beam $e_1 = h I_2/(I_1 + I_2)$; semicircle $e = 4R/\pi$; split tube $e = 2R$.
  3. For any custom shape, integrate $q(s) = (V/I) Q(s)$ from a free edge, integrate $q$ over each flange to get $F_k$, and equate $V e = \sum F_k d_k$ about the web.
- **Traps and conventions:** measuring $b$ and $h$ to outer edges instead of wall centerlines; placing $S$ on the flange side of a channel instead of outside the web.
- **Sanity check:** $e$ depends only on section geometry, never on $V$, $E$, or $G$.

### Pattern 5. Shear center of a single-cell closed thin-walled section
- **Spot it:** rectangular box beam with unequal web thicknesses, D-spar, or closed thin-walled tube asking for $q_0$ and $e$.
- **3-Minute Steps:**
  1. Place a virtual cut at a corner or symmetry point and write the open-section flow $q_b(s) = (V/I_z) Q_z(s)$ around the loop.
  2. Compute $q_0 = -\oint (q_b/t)\,ds / \oint (1/t)\,ds$ (using the area under each linear or parabolic $q_b$ segment).
  3. Sum moments about one web: $V e = \oint q_b\,r_\perp\,ds + 2 A_m q_0$ (or directly $V e = F_3 b - F_2 h$).
- **Traps and conventions:** mixing clockwise and counterclockwise signs between $q_b$, $q_0$, and $2 A_m q_0$.
- **Sanity check:** total vertical web forces must equal $V$ ($F_1 + F_3 = V$), and $S$ must lie inside the cell closer to the thicker web than the centroid.

---

## Appendix A. Formula sheet

### Curved beams
| Quantity | Formula | Units |
|---|---|---|
| Neutral-axis radius | $R_n = \dfrac{A}{\int_A \frac{dA}{r}}$ | mm (m) |
| Neutral-axis shift | $e = R - R_n$ (for $R/c > 10$: $e \approx \dfrac{I}{AR}$) | mm (m) |
| Winkler-Bach stress | $\sigma_\theta = \dfrac{M(R_n - r)}{A e r} = \dfrac{M y}{A e (R_n - y)}$ | MPa |
| Combined curved-beam stress | $\sigma = \dfrac{N}{A} + \dfrac{M(R_n - r)}{A e r}$ | MPa |
| Stress correction factors | $\sigma_{bi} = K_i \dfrac{M c_i}{I}$, $\sigma_{bo} = -K_o \dfrac{M c_o}{I}$ | MPa |
| Radial normal stress (pure bending) | $\sigma_r(r) = \dfrac{M}{t(r)\,r\,A\,e}\left(R_n \int_{R_i}^{r} \dfrac{dA}{r'} - A'\right)$ | MPa |
| Curved-beam strain energy | $U = \int \left(\dfrac{M^2}{2AeER} + \dfrac{N^2}{2AE} - \dfrac{MN}{AER} + \dfrac{kV^2}{2AG}\right) R\,d\theta$ | N$\cdot$mm (J) |

### Unsymmetric bending
| Quantity | Formula | Units |
|---|---|---|
| Product of inertia | $I_{yz} = \int_A y z\,dA = \sum (\bar{I}_{yz,k} + A_k y_k z_k)$ | $\text{mm}^4$ ($\text{m}^4$) |
| Principal-axis angle | $\tan(2\phi_p) = -\dfrac{2 I_{yz}}{I_z - I_y}$ | rad (deg) |
| Principal moments of inertia | $I_{1,2} = \dfrac{I_z + I_y}{2} \pm \sqrt{\left(\dfrac{I_z - I_y}{2}\right)^2 + I_{yz}^2}$ | $\text{mm}^4$ ($\text{m}^4$) |
| Generalized flexure formula | $\sigma_x = -\dfrac{(M_z I_y + M_y I_{yz})y - (M_y I_z + M_z I_{yz})z}{I_y I_z - I_{yz}^2}$ | MPa |
| Neutral-axis orientation | $\tan\alpha = \dfrac{M_y I_z + M_z I_{yz}}{M_z I_y + M_y I_{yz}}$ | rad (deg) |
| Principal cantilever deflections | $\delta_u = \dfrac{P_u L^3}{3 E I_v}$, $\delta_v = \dfrac{P_v L^3}{3 E I_u}$ | mm (m) |

### Thin-walled shear flow and shear center
| Quantity | Formula | Units |
|---|---|---|
| General open-section shear flow | $q(s) = -\dfrac{V_y I_y - V_z I_{yz}}{I_y I_z - I_{yz}^2} Q_z(s) - \dfrac{V_z I_z - V_y I_{yz}}{I_y I_z - I_{yz}^2} Q_y(s)$ | N/mm |
| Symmetric channel shear center | $e = \dfrac{3 b^2}{h + 6 b}$ (outside web) | mm (m) |
| Unequal-flange I-beam shear center | $e_1 = \dfrac{h I_{2y}}{I_{1y} + I_{2y}}$ (from flange 1) | mm (m) |
| Semicircular arc shear center | $e = \dfrac{4 R}{\pi}$ (from center $O$) | mm (m) |
| Split circular tube shear center | $e = 2 R$ (from center $O$, opposite slit) | mm (m) |
| Closed-cell twist rate | $\dfrac{d\theta}{dx} = \dfrac{1}{2 G A_m}\oint \dfrac{q(s)}{t(s)}\,ds$ | rad/mm |
| Closed-cell redundant flow ($d\theta/dx = 0$) | $q_0 = -\dfrac{\oint (q_b/t)\,ds}{\oint (1/t)\,ds}$ | N/mm |
| Closed-cell shear center moment | $V e = \oint q_b\,r_\perp\,ds + 2 A_m q_0$ | N$\cdot$mm |

---

## Appendix B. Board traps

1. **Rounding $R_n$ too early:** $e = R - R_n$ is a small difference of two large radii; rounding $R_n$ to three significant figures can corrupt $e$ and $\sigma_\theta$ by 10 % to 30 %. Always keep at least five significant figures in $R$ and $R_n$.
2. **Computing $M$ about the neutral axis instead of the centroidal axis:** in Winkler-Bach with axial load $N$, $M$ is always the moment about the centroidal axis ($R$), never about $R_n$.
3. **Assuming the inner fiber always governs in an unsymmetrical curved section:** for a symmetric curved section, $|\sigma_{bi}| > |\sigma_{bo}|$ always holds; for a T-section or trapezoid with a heavy inner flange, the outer fiber compression can exceed the inner fiber tension (as in Worked Example 2).
4. **Ignoring radial stress $\sigma_r$ in curved T-beams and I-beams:** the sharp width drop from $b_f$ to $t_w$ at the web-flange junction can make $\sigma_r$ larger than $\sigma_{\theta i}$.
5. **Omitting the negative $-MN/(AER)$ coupling term in thick curved-beam Castigliano deflection:** forgetting that $M$ and $N$ couple when $R_n \neq R$ overpredicts the axial-plus-bending deflection.
6. **Using $\sigma = -M_z y/I_z + M_y z/I_y$ on non-principal axes:** that two-term formula is valid only when $I_{yz} = 0$; applying it to an unequal-leg angle without the $I_{yz}$ terms underpredicts peak stress substantially (25 % low in Worked Example 4).
7. **Sign errors in $I_{yz}$:** each rectangle's parallel-axis term $A_k y_k z_k$ depends on the signs of both centroidal offsets $y_k$ and $z_k$; verify quadrant signs carefully against the chosen $(y, z)$ axes.
8. **Assuming the neutral axis is perpendicular to the load in unsymmetric bending:** the neutral axis is always perpendicular to the **deflection vector**, whereas the load vector sits at a skew angle whenever $I_{yz} \neq 0$ or the load misses the principal axes.
9. **Assuming the shear center coincides with the centroid:** $S = C$ holds only for doubly symmetric sections and point-symmetric sections (such as a Z-section), not for channels, angles, unequal-flange I-beams, or asymmetric boxes.
10. **Applying the split-tube shear center ($e = 2R$) to a closed tube:** a closed circular tube has $S$ at the center $O$; cutting a longitudinal slit jumps $S$ outside the wall to $e = 2R$.
11. **Forgetting the $2 A_m q_0$ torque term in a closed cell:** the constant flow $q_0$ adds zero net force, but it contributes a moment $2 A_m q_0$ about every reference point in the plane.
12. **Mixing outer dimensions with centerline dimensions in thin-walled sections:** thin-walled shear center formulas ($b$, $h$, $R$, $A_m$) are derived on wall centerlines; mixing outer dimensions introduces a systematic error of order $t/h$.

---

## Appendix C. Source index

### Reference texts
| Source | Chapters / Sections | Where used in this pack |
|---|---|---|
| Boresi and Schmidt, *Advanced Mechanics of Materials* (6th ed.) | Ch. 7 (Unsymmetrical Bending) | Section 3 (generalized flexure, principal axes, skew deflection, Worked Example 4) |
| Boresi and Schmidt, *Advanced Mechanics of Materials* (6th ed.) | Ch. 8 (Shear Center for Thin-Wall Beam Cross Sections) | Sections 4 and 5 (general open-section flow, closed-cell compatibility, Worked Examples 5 and 7) |
| Boresi and Schmidt, *Advanced Mechanics of Materials* (6th ed.) | Ch. 9 (Curved Beams) | Sections 1 and 2 (Winkler-Bach derivation, radial web stress, Bleich flange distortion, Castigliano energy, Worked Example 2) |
| Budynas and Nisbett, *Shigley's Mechanical Engineering Design* (11th ed.) | Ch. 3 (Sec. 3-18) and Ch. 4 (Sec. 4-9) | Sections 1 and 2 (composite $R_n$ table, $K_i$/$K_o$ factors, Worked Examples 1 and 3) |
| Ugural and Fenster, *Advanced Mechanics of Materials and Applied Elasticity* (6th ed.) | Ch. 5 and Ch. 6 | Sections 3, 4, and 5 (generalized flexure, unequal-flange I-beam, closed cells, Worked Example 6) |
| Hibbeler, *Mechanics of Materials* (10th ed.) | Ch. 6 and Ch. 7 | Sections 1, 3, and 4 (sign-convention alignment with [[Bending]] and [[Transverse Shear]], split tube) |
| Timoshenko, *Strength of Materials*, Part II | Ch. 2 (Curved Bars) | Sections 1 and 2 ($K_i$/$K_o$ ratios, radial stress equilibrium) |

### Figures
| File | Section | Description and data basis |
|---|---|---|
| `cb-01-curved-beam-kinematics.webp` | Section 1 | Hyperbolic Winkler-Bach stress vs. straight-beam $My/I$ at $R/c = 2$, and $K_i$, $K_o$ curves vs. $R/c$ for rectangular and circular sections |
| `cb-02-radial-stress-and-curved-t.webp` | Section 2 | Curved T-section geometry and computed $\sigma_\theta(r)$ vs. $\sigma_r(r)$ depth profile for Worked Example 2 |
| `cb-03-unsymmetric-angle-na.webp` | Section 3 | $100 \times 75 \times 10\text{ mm}$ unequal-leg angle showing centroidal axes, principal axes, tilted neutral axis, deflection vector, and corner stresses for Worked Example 4 |
| `cb-04-open-section-shear-centers.webp` | Section 4 | Four-panel shear flow and shear center summary for unequal-flange I-beam, semicircular arc, split circular tube, and Z-section |
| `cb-05-closed-cell-shear-flow.webp` | Section 5 | Virtual cut, constant circulating flow $q_0$, total shear flow $q$, and shear center $S$ vs. centroid $C$ for Worked Example 7 |
