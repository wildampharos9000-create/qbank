---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Columns & combined loading"
drill: def-combined-loadings-and-thin-walled
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - combined-loading
  - pressure-vessels
  - eccentric-load
  - kern
---

# Combined Loadings and Thin-Walled Pressure Vessels - Reviewer

> [!abstract] What this lesson asks for
> - Hoop stress, longitudinal stress, wall shear, safe pressure, and plate thickness for thin cylinders, spheres, and hydrostatic tanks.
> - Changes in diameter, length, and volume of a pressurized thin vessel using biaxial Hooke's law.
> - Lame thick-wall equations and the thin-wall cutoff ($r/t \ge 10$).
> - Extreme stresses, biaxial corner stresses, kern limits, and neutral axis for eccentric loads and unsymmetrical brackets.
> - Principal stresses, maximum shear, equivalent moments ($T_e$, $M_e$), shaft diameter, and Tresca or Rankine factors of safety.

Full treatment, derivations, and worked steps: [[Combined Loadings and Thin-Walled Pressure Vessels]].

## 1. Terms

- **Superposition:** For linear elastic members with small deformations, the total stress at a point equals the algebraic sum of stresses from each load acting alone. Add normal stresses to normal stresses and shear stresses to shear stresses on the same face.
- **Thin-walled pressure vessel:** A closed shell with $r/t \ge 10$ (inside radius $r$, wall thickness $t$). Stress is uniform through the wall and radial stress ($-p$ inside, $0$ outside) is neglected. Pressure $p$ is always gauge pressure.
- **Hoop ($\sigma_h$) and longitudinal ($\sigma_L$) stress:** In a closed cylinder, $\sigma_h$ acts circumferentially across a longitudinal cut and $\sigma_L$ acts axially across a transverse cut. Since $\sigma_h = 2\sigma_L$, a cylinder splits longitudinally first. Open-ended vessels and base-supported liquid tanks have $\sigma_L = 0$.
- **Joint (seam) efficiency ($\eta$):** Ratio of seam strength to solid plate strength. Longitudinal seams carry $\sigma_h$ ($\eta_l$); circumferential seams carry $\sigma_L$ ($\eta_c$).
- **Thick-walled (Lame) cylinder:** A cylinder with $r/t < 10$, where hoop stress peaks at the inner surface and compressive radial stress runs from $-p_i$ inside to $0$ outside.
- **Eccentric axial load:** A force $P$ parallel to the member axis at offset $e$ from the centroid, equivalent to a centred load $P$ plus bending moment $M = Pe$.
- **Kern (core):** The central zone of a cross-section within which a compressive load produces no tension anywhere ($e \le Z/A$).
- **Equivalent moments ($T_e$, $M_e$):** Single moments replacing bending $M$ and torque $T$ on a circular shaft to give the same maximum shear stress ($T_e$, Tresca/Guest for ductile steel) or maximum normal stress ($M_e$, Rankine for brittle materials).

## 2. Formulas

### Thin-walled vessels and hydrostatic tanks

Symbols: $p$ gauge pressure (MPa or psi), $r$ inside radius, $D=2r$, $t$ thickness, $L$ length, $E$ elastic modulus, $\nu$ Poisson's ratio, $\eta_l,\eta_c$ seam efficiencies, $\gamma$ liquid unit weight ($9.81\text{ kN/m}^3$ or $62.4\text{ lb/ft}^3 = 0.433\text{ psi/ft}$ for water), $h$ depth.

![[3.6-01-cylinder-free-bodies.png|420]]
*Free bodies of a thin cylinder: diametral cut for hoop stress and axial cut for longitudinal stress. Hibbeler, combined loadings.*

$$\sigma_h = \frac{pr}{t} = \frac{pD}{2t}, \qquad \sigma_L = \frac{pr}{2t} = \frac{pD}{4t}, \qquad \sigma_{\text{sphere}} = \frac{pr}{2t} = \frac{pD}{4t}$$

- Outer-surface shear: cylinder $\tau_{\text{in-plane}} = pr/(4t)$, $\tau_{\text{abs}} = pr/(2t)$; sphere $\tau_{\text{in-plane}} = 0$, $\tau_{\text{abs}} = pr/(4t)$.
- Seam design (smaller working pressure $p$ governs):

$$t = \frac{pD}{2\sigma_{\text{all}}\eta_l}\text{ (long. seam)}, \qquad t = \frac{pD}{4\sigma_{\text{all}}\eta_c}\text{ (circ. seam)}, \qquad t_{\text{sphere}} = \frac{pD}{4\sigma_{\text{all}}\eta}$$

![[3.6-03-seam-efficiency.png|420]]
*Longitudinal and circumferential seams with the working pressure allowed by each. Hibbeler and Pytel and Singer, thin-walled vessels.*

- Biaxial strains and dimension changes (closed cylinder):

$$\varepsilon_h = \frac{\sigma_h - \nu\sigma_L}{E} = \frac{pr}{2tE}(2-\nu), \qquad \varepsilon_L = \frac{\sigma_L - \nu\sigma_h}{E} = \frac{pr}{2tE}(1-2\nu)$$

$$\delta D = D\varepsilon_h, \qquad \delta L = L\varepsilon_L, \qquad \frac{\delta V}{V} = 2\varepsilon_h + \varepsilon_L = \frac{pr}{2tE}(5-4\nu)$$

- Sphere: $\varepsilon = \frac{pr}{2tE}(1-\nu)$, $\delta D = D\varepsilon$, $\frac{\delta V}{V} = 3\varepsilon$.
- Vertical liquid tank ring (depth $h$ at lower edge): $p = \gamma h$, $t_{\min} = \frac{\gamma hD}{2\sigma_{\text{all}}\eta}$.

### Thick-walled cylinders (Lame equations, internal $p_i$, $p_o=0$)

$$\sigma_h = \frac{p_ir_i^2}{r_o^2-r_i^2}\left(1+\frac{r_o^2}{r^2}\right), \qquad \sigma_r = \frac{p_ir_i^2}{r_o^2-r_i^2}\left(1-\frac{r_o^2}{r^2}\right)$$

At $r=r_i$: $\sigma_{h,\max} = p_i\frac{r_o^2+r_i^2}{r_o^2-r_i^2}$ and $\sigma_r = -p_i$.

### Eccentric axial loading and the kern

Symbols: $P$ axial load, $A$ area, $e$ eccentricity from centroid, $I$ moment of inertia about bending axis, $c$ outer fibre distance, $Z=I/c$, $r_g=\sqrt{I/A}$.

![[3.6-06-eccentric-load-superposition.png|420]]
*Eccentric load resolved into a centred force plus a bending couple, with superposed stress blocks. Khurmi Fig. 5.19, p. 160.*

$$\sigma = \frac{P}{A} \pm \frac{Pec}{I} = \sigma_o \pm \sigma_b, \qquad \sigma_{\text{rect}} = \frac{P}{A}\left(1 \pm \frac{6e}{h}\right)$$

- Biaxial rectangle ($b \times h$): $\sigma = \frac{P}{A}\left(1 \pm \frac{6e_x}{b} \pm \frac{6e_y}{h}\right)$; no tension requires $\frac{6e_x}{b}+\frac{6e_y}{h} \le 1$.
- Kern limit $e_{\max}=Z/A$: rectangle $h/6$ (middle third), solid circle $d/8$ (middle fourth), hollow circle $(D^2+d^2)/(8D)$.
- Zero-stress line from centroid (far side): $y_0 = I/(Ae) = r_g^2/e$ (rectangle $h^2/(12e)$).

![[3.6-07-kern-of-section.png|420]]
*Kern (no-tension region) of a rectangle, a solid circle, and a hollow circle. Derived from $e_{\max} = Z/A$.*

> [!tip] Quick fact A rectangular link of depth $b_1$ loaded along one edge ($e=b_1/2$) reaches $\sigma = 4P/A$, four times its centred axial stress.

### Combined shaft loading, equivalent moments, and pressurized tubes

Solid shaft: $\sigma_b = 32M/(\pi d^3)$, $\tau = 16T/(\pi d^3)$ (hollow shaft with $k=d_i/d_o$: divide by $1-k^4$). Thin tube: $\tau = T/(2\pi r^2 t)$.

$$\sigma_{1,2} = \frac{\sigma}{2} \pm \sqrt{\left(\frac{\sigma}{2}\right)^2+\tau^2}, \qquad \tau_{\max} = \sqrt{\left(\frac{\sigma}{2}\right)^2+\tau^2} \quad\text{(one normal stress)}$$

$$\sigma_{1,2} = \frac{\sigma_x+\sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2} \quad\text{(general plane stress)}$$

$$T_e = \sqrt{M^2+T^2}, \qquad M_e = \frac{1}{2}\left(M+\sqrt{M^2+T^2}\right)$$

$$d = \sqrt[3]{\frac{16T_e}{\pi\tau_{\text{all}}}}\text{ (shear)}, \qquad d = \sqrt[3]{\frac{32M_e}{\pi\sigma_{\text{all}}}}\text{ (normal stress)}$$

- ASME factors: $T_e = \sqrt{(K_mM)^2+(K_tT)^2}$. Factors of safety: Tresca $N = \sigma_y/(2\tau_{\text{abs}})$; Rankine $N = \sigma_y/\sigma_1$.

![[3.6-13-pressure-and-torque-element.png|420]]
*Closed thin tube under internal pressure and torque with stresses on an outer surface element. Hibbeler, combined loadings.*

## 3. Worked answers

### Problem 1. Thin-walled cylinder and sphere

Given: Closed cylinder, $D=1500\text{ mm}$ ($r=750\text{ mm}$), $t=12\text{ mm}$, $L=4000\text{ mm}$, $p=1.6\text{ MPa}$, $E=200,000\text{ MPa}$, $\nu=0.3$.

$\sigma_h = \frac{(1.6\text{ MPa})(750\text{ mm})}{12\text{ mm}} = \boxed{100\text{ MPa}}$; $\sigma_L = \frac{100}{2} = \boxed{50\text{ MPa}}$ $\tau_{\text{in-plane}} = \frac{100-50}{2} = \boxed{25\text{ MPa}}$; $\tau_{\text{abs}} = \frac{100-0}{2} = \boxed{50\text{ MPa}}$ $\varepsilon_h = \frac{100-0.3(50)}{200,000} = 425\times10^{-6}$; $\varepsilon_L = \frac{50-0.3(100)}{200,000} = 100\times10^{-6}$ $\delta D = (1500\text{ mm})(425\times10^{-6}) = \boxed{0.638\text{ mm}}$; $\delta L = (4000\text{ mm})(100\times10^{-6}) = \boxed{0.400\text{ mm}}$ $\frac{\delta V}{V} = 2(425\times10^{-6}) + 100\times10^{-6} = \boxed{9.50\times10^{-4}}$ Sphere: $\sigma = \frac{pr}{2t} = \boxed{50\text{ MPa}}$; $\delta D = (1500\text{ mm})\frac{50(1-0.3)}{200,000} = \boxed{0.263\text{ mm}}$

### Problem 2. Boiler shell with seam efficiencies

Given: $D=2000\text{ mm}$, $t=20\text{ mm}$, $S_u=420\text{ MPa}$, $\text{FS}=4$, $\eta_l=0.80$, $\eta_c=0.65$.

$\sigma_{\text{all}} = \frac{420\text{ MPa}}{4} = 105\text{ MPa}$ $p_l = \frac{2(20\text{ mm})(105\text{ MPa})(0.80)}{2000\text{ mm}} = 1.68\text{ MPa}$ $p_c = \frac{4(20\text{ mm})(105\text{ MPa})(0.65)}{2000\text{ mm}} = 2.73\text{ MPa}$ Longitudinal seam governs (smaller $p$): $p = \boxed{1.68\text{ MPa}}$

### Problem 3. Short rectangular post under eccentric compression

Given: $300\text{ mm}\times400\text{ mm}$ post, $P=600\text{ kN}$ compression in the 400-mm plane, $e=100\text{ mm}$. Find edge stresses, $e_{\max}$, and $y_0$.

$A = 120,000\text{ mm}^2$; $Z = \frac{300(400)^2}{6} = 8.0\times10^6\text{ mm}^3$ $\sigma_o = \frac{600,000\text{ N}}{120,000\text{ mm}^2} = 5.0\text{ MPa}$; $\sigma_b = \frac{(600,000\text{ N})(100\text{ mm})}{8.0\times10^6\text{ mm}^3} = 7.5\text{ MPa}$ $\sigma_{\max} = 5.0+7.5 = \boxed{12.5\text{ MPa (C)}}$; $\sigma_{\min} = 5.0-7.5 = \boxed{-2.5\text{ MPa (T)}}$ $e_{\max} = \frac{400\text{ mm}}{6} = \boxed{66.7\text{ mm}}$; $y_0 = \frac{(400\text{ mm})^2}{12(100\text{ mm})} = \boxed{133.3\text{ mm}}$

### Problem 4. Cast-iron T-section bracket (Khurmi Example 5.24)

Given: Pull $P=5000\text{ N}$ acting $50\text{ mm}$ above flange top ($60\times12\text{ mm}$ flange, $9\times78\text{ mm}$ web, depth $90\text{ mm}$).

$A = 720+702 = 1422\text{ mm}^2$; $\sigma_o = \frac{5000\text{ N}}{1422\text{ mm}^2} = 3.52\text{ MPa (T)}$ $\bar{y} = \frac{720(6)+702(51)}{1422} = 28.22\text{ mm}$; $y_{\text{web}} = 90-28.22 = 61.78\text{ mm}$ $I = \frac{60(12)^3}{12}+720(22.22)^2+\frac{9(78)^3}{12}+702(22.78)^2 = 1.084\times10^6\text{ mm}^4$ $e = 50+28.22 = 78.22\text{ mm}$; $M = (5000\text{ N})(78.22\text{ mm}) = 3.911\times10^5\text{ N}\cdot\text{mm}$ $\sigma_{\text{flange}} = 3.52+\frac{(3.911\times10^5)(28.22)}{1.084\times10^6} = \boxed{13.7\text{ MPa (T)}}$ $\sigma_{\text{web}} = \frac{(3.911\times10^5)(61.78)}{1.084\times10^6}-3.52 = \boxed{18.8\text{ MPa (C)}}$[^1]

### Problem 5. Solid shaft under bending and torque

Given: $M=1.8\text{ kN}\cdot\text{m}$, $T=2.4\text{ kN}\cdot\text{m}$, $\tau_{\text{all}}=60\text{ MPa}$, $\sigma_{\text{all}}=100\text{ MPa}$. Find $T_e$, $M_e$, and $d$.

$T_e = \sqrt{1.8^2+2.4^2} = \boxed{3.00\text{ kN}\cdot\text{m}}$; $M_e = \frac{1}{2}(1.8+3.00) = \boxed{2.40\text{ kN}\cdot\text{m}}$ $d_{\text{shear}} = \sqrt[3]{\frac{16(3.00\times10^6\text{ N}\cdot\text{mm})}{\pi(60\text{ MPa})}} = 63.38\text{ mm}$ $d_{\text{normal}} = \sqrt[3]{\frac{32(2.40\times10^6\text{ N}\cdot\text{mm})}{\pi(100\text{ MPa})}} = 62.53\text{ mm}$ Shear governs (larger $d$): $d = \boxed{63.4\text{ mm}}$ (use $64\text{ mm}$ or next standard size)

### Problem 6. Pressurized thin tube with torque

Given: Closed steel tube, $r=60\text{ mm}$, $t=3\text{ mm}$, $p=2.4\text{ MPa}$, $T=2.0\times10^6\text{ N}\cdot\text{mm}$, $\sigma_y=250\text{ MPa}$.

$\sigma_h = \frac{(2.4)(60)}{3} = 48.0\text{ MPa}$; $\sigma_L = 24.0\text{ MPa}$; $\tau = \frac{2.0\times10^6}{2\pi(60)^2(3)} = 29.47\text{ MPa}$ $\sigma_{\text{avg}} = \frac{48.0+24.0}{2} = 36.0\text{ MPa}$; $R = \sqrt{12.0^2+29.47^2} = 31.82\text{ MPa}$ $\sigma_1 = 36.0+31.82 = \boxed{67.8\text{ MPa}}$; $\sigma_2 = 36.0-31.82 = \boxed{4.18\text{ MPa}}$; $\sigma_3 = 0$ $\tau_{\text{abs}} = \frac{67.82-0}{2} = \boxed{33.9\text{ MPa}}$ (exceeds in-plane $R = 31.82\text{ MPa}$) $N = \frac{\sigma_y/2}{\tau_{\text{abs}}} = \frac{125\text{ MPa}}{33.91\text{ MPa}} = \boxed{3.69}$

## 4. Traps

- **Hoop vs. longitudinal:** Hoop stress $\sigma_h=pr/t$ is twice $\sigma_L=pr/(2t)$ and governs cylinder thickness; a sphere needs half the cylinder wall.
- **Gauge pressure:** Always use gauge pressure above ambient, not absolute pressure.
- **Seam pairing:** Longitudinal seams resist hoop stress ($p=2t\sigma\eta_l/D$); circumferential seams resist longitudinal stress ($p=4t\sigma\eta_c/D$). Take the lower pressure.
- **Thick-wall limit:** Below $r/t=10$, the thin-wall formula underpredicts inner hoop stress by over 5 percent; use Lame equations.
- **Uniaxial strain error:** Never use $\varepsilon_h=\sigma_h/E$; omitting $-\nu\sigma_L/E$ overstates radial expansion by about 18 percent for steel ($\nu=0.3$).
- **Tank ring depth:** Size each liquid-tank ring at its bottom depth $h$, never mid-height.
- **Eccentricity reference:** Measure $e$ from the section centroid, not from the loaded edge or flange face.
- **Section modulus orientation:** In $Z=bh^2/6$, $h$ is the depth in the plane of bending. Unsymmetrical sections have separate $c_t$ and $c_c$ values.
- **Kern limits:** Middle third ($h/6$) is for rectangles; middle fourth ($d/8$) is for solid circles. Biaxial eccentricity on a rectangle forms a rhombus ($6e_x/b+6e_y/h \le 1$).
- **Never add $\sigma$ and $\tau$:** Combine normal and shear stresses using $\tau_{\max}=\sqrt{(\sigma/2)^2+\tau^2}$.
- **Equivalent moments:** $T_e=\sqrt{M^2+T^2}$, never $M+T$. Pair $16$ with $T_e$ and $32$ with $M_e$.
- **Out-of-plane shear:** When $\sigma_1,\sigma_2>0$ and $\sigma_3=0$ on a vessel exterior, $\tau_{\text{abs}}=\sigma_1/2$ exceeds the in-plane radius $R$.
- **Sign convention split:** Khurmi labels the larger-magnitude principal stress "maximum" even in compression; Hibbeler orders $\sigma_1 \ge \sigma_2$ algebraically. Both give the same Tresca factor of safety.

[^1]: Khurmi p. 168 prints 18.77 MPa as "maximum compressive stress in the flange"; that stress acts at the bottom of the web, while the flange carries 13.7 MPa tension.
