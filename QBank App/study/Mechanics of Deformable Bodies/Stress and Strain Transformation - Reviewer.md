---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Simple stress & strain"
drill: def-stress-and-strain-transformation
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - stress-transformation
  - mohrs-circle
  - principal-stress
  - strain-rosette
  - failure-theories
---

# Stress and Strain Transformation - Reviewer

> [!abstract] What this lesson asks for
> - Normal and shear stress on an inclined plane of an axial bar or a general plane-stress element
> - Principal stresses, principal planes, maximum in-plane shear stress, and Mohr's circle parameters
> - Three-dimensional absolute maximum shear stress when the third principal stress is zero
> - Plane strain transformation, Mohr's circle for strain, generalized Hooke's law, and 45-degree or 60-degree strain rosettes
> - Static failure theories (Rankine, Tresca, St. Venant, Haigh, von Mises) and factor of safety against yielding
> - Equivalent twisting moment, equivalent bending moment, and shaft diameter under combined bending and torsion

Full treatment, derivations and worked steps: [[Stress and Strain Transformation]].

## 1. Terms

- **Plane stress:** A stress state where all components with a $z$ subscript vanish ($\sigma_z=\tau_{xz}=\tau_{yz}=0$), leaving $\sigma_x$, $\sigma_y$, and $\tau_{xy}$. It occurs on any unloaded free surface, such as the outside of a shaft or a thin pressure vessel.
- **Sign convention:** Tension is positive. A shear stress $\tau_{xy}$ is positive when it points in the $+y$ direction on the $+x$ face, and $\theta$ is positive counterclockwise from the $x$ axis to the new normal $x'$.
- **Principal planes and principal stresses:** The two perpendicular planes through a point that carry zero shear stress. The normal stresses acting on them are the algebraic maximum $\sigma_1$ and minimum $\sigma_2$ of all normal stresses at that point.
- **Maximum in-plane shear stress ($\tau_{\max}$):** The largest shear stress on planes perpendicular to the $xy$ plane, equal to the radius $R$ of Mohr's circle. It acts on planes rotated $45^\circ$ from the principal planes, accompanied by the average normal stress $\sigma_{\text{avg}}$.
- **Mohr's circle:** A graphical plot of $(\sigma_{x'},\tau_{x'y'})$ with centre $C=\sigma_{\text{avg}}$ and radius $R=\tau_{\max}$. Ends of any diameter represent perpendicular planes, and an angle $\theta$ on the element maps to $2\theta$ in the same sense on the circle.
- **Absolute maximum shear stress ($\tau_{\text{abs}}$):** The largest shear stress across all 3D orientations, governed by the largest of the three principal Mohr circles ($\sigma_3=0$ included for plane stress).
- **Plane strain:** A deformation state where $\varepsilon_z=\gamma_{xz}=\gamma_{yz}=0$, typical of long restrained bodies such as dams or thick cylinders. Plane stress and plane strain differ: in plane stress $\sigma_z=0$ but $\varepsilon_z\neq0$.
- **Strain rosette:** Three normal strain gages mounted at fixed angles on a surface to determine $\varepsilon_x$, $\varepsilon_y$, and $\gamma_{xy}$ from normal strain readings alone. Standard layouts are the $45^\circ$ rectangular rosette ($0^\circ, 45^\circ, 90^\circ$) and the $60^\circ$ delta rosette ($0^\circ, 60^\circ, 120^\circ$).
- **Theory of failure:** A rule that reduces a multiaxial stress state $(\sigma_1,\sigma_2,\sigma_3)$ to one equivalent stress for comparison with uniaxial test strength ($S_y$ for ductile materials, $S_u$ for brittle materials).

| Theory | Alternate names | Material use | Pure-shear yield limit |
| :---- | :---- | :---- | :---- |
| Maximum normal stress | Rankine | Brittle ($S_u$) | $\tau_y = S_u$ (unsafe for ductile) |
| Maximum shear stress | Tresca, Guest | Ductile ($S_y$, conservative) | $\tau_y = 0.500,S_y$ |
| Maximum principal strain | St. Venant | Rarely used | $\tau_y = S_y/(1+\nu)$ |
| Maximum strain energy | Haigh, Beltrami | Replaced by von Mises | $\tau_y = S_y/\sqrt{2(1+\nu)}$ |
| Distortion energy | von Mises, Hencky, octahedral shear | Ductile ($S_y$, best fit) | $\tau_y = 0.577,S_y$ |

## 2. Formulas

### Plane stress and Mohr's circle

Symbols: $\sigma_x,\sigma_y,\tau_{xy}$ in MPa or ksi; $\theta$ in degrees counterclockwise from $x$.

![[3.7-01-stress-element-wedge.png|420]]
*Positive stress components on a plane-stress element and the wedge cut at angle $\theta$. Hibbeler, Ch. 9, redrawn.*

$$\sigma_{x'}=\frac{\sigma_x+\sigma_y}{2}+\frac{\sigma_x-\sigma_y}{2}\cos2\theta+\tau_{xy}\sin2\theta$$ $$\tau_{x'y'}=-\frac{\sigma_x-\sigma_y}{2}\sin2\theta+\tau_{xy}\cos2\theta$$ $$\sigma_{y'}=\sigma_x+\sigma_y-\sigma_{x'}$$

Axial bar ($\sigma_x=\sigma$, $\sigma_y=\tau_{xy}=0$), with $\theta$ from the bar axis to the plane normal: $$\sigma_\theta=\sigma\cos^2\theta,\qquad \tau_\theta=\frac{\sigma}{2}\sin2\theta,\qquad \tau_{\max}=\frac{\sigma}{2}\text{ at }\theta=45^\circ$$

Principal stresses, principal angle, and Mohr's circle centre $C$ and radius $R$: $$C=\sigma_{\text{avg}}=\frac{\sigma_x+\sigma_y}{2},\qquad R=\tau_{\max}=\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}$$ $$\sigma_{1,2}=C\pm R,\qquad \tan2\theta_p=\frac{2\tau_{xy}}{\sigma_x-\sigma_y},\qquad \theta_s=\theta_p\pm45^\circ$$

![[3.7-04-mohr-circle-construction.png|420]]
*Mohr's circle for $\sigma_x=100$, $\sigma_y=20$, $\tau_{xy}=40$ MPa, showing centre $C$, radius $R$, principal stresses, and the plane at $\theta=30^\circ$.*

Invariants: $\sigma_1+\sigma_2=\sigma_x+\sigma_y$ and $\sigma_1\sigma_2=\sigma_x\sigma_y-\tau_{xy}^2$. For a shaft with net direct stress $\sigma$ and torsional shear $\tau$ ($\sigma_y=0$): $\sigma_{1,2}=\tfrac12\sigma\pm\tfrac12\sqrt{\sigma^2+4\tau^2}$ and $\tau_{\max}=\tfrac12\sqrt{\sigma^2+4\tau^2}$.

### Three-dimensional absolute maximum shear

Rank all three principal stresses as signed numbers, including $\sigma_3=0$ for plane stress: $$\tau_{\text{abs}}=\frac{\sigma_{\max}-\sigma_{\min}}{2}$$

- Opposite-sign $\sigma_1,\sigma_2$: $\tau_{\text{abs}}=\tfrac12(\sigma_1-\sigma_2)=R$.
- Same-sign $\sigma_1,\sigma_2$: $\tau_{\text{abs}}=\tfrac12|\sigma_{\text{larger}}|>R$.

![[3.7-07-three-dimensional-mohr.png|420]]
*Three principal circles for same-sign (left) and opposite-sign (right) in-plane principals; $\sigma_3=0$ sets $\tau_{\text{abs}}$ when signs match.*

### Plane strain, rosettes, and generalized Hooke's law

Symbols: $\varepsilon_x,\varepsilon_y,\gamma_{xy}$ dimensionless or in microstrain ($1\ \mu=10^{-6}$); $E,G$ in MPa or GPa; $\nu$ Poisson's ratio. Replace $\sigma\to\varepsilon$ and $\tau\to\gamma/2$ in all stress transformation formulas: $$\varepsilon_{x'}=\frac{\varepsilon_x+\varepsilon_y}{2}+\frac{\varepsilon_x-\varepsilon_y}{2}\cos2\theta+\frac{\gamma_{xy}}{2}\sin2\theta,\qquad \frac{\gamma_{x'y'}}{2}=-\frac{\varepsilon_x-\varepsilon_y}{2}\sin2\theta+\frac{\gamma_{xy}}{2}\cos2\theta$$ $$\varepsilon_{1,2}=\frac{\varepsilon_x+\varepsilon_y}{2}\pm\sqrt{\left(\frac{\varepsilon_x-\varepsilon_y}{2}\right)^2+\left(\frac{\gamma_{xy}}{2}\right)^2},\qquad \tan2\theta_p=\frac{\gamma_{xy}}{\varepsilon_x-\varepsilon_y},\qquad \gamma_{\max}=2R=\varepsilon_1-\varepsilon_2$$

![[3.7-09-strain-rosettes.png|420]]
*Rectangular ($45^\circ$) and delta ($60^\circ$) strain rosettes with their reductions for $\varepsilon_x$, $\varepsilon_y$, and $\gamma_{xy}$. Hibbeler, Ch. 10, redrawn.*

- **Rectangular ($45^\circ$) rosette** ($0^\circ, 45^\circ, 90^\circ$): $\varepsilon_x=\varepsilon_a$, $\varepsilon_y=\varepsilon_c$, $\gamma_{xy}=2\varepsilon_b-\varepsilon_a-\varepsilon_c$.
- **Delta ($60^\circ$) rosette** ($0^\circ, 60^\circ, 120^\circ$): $\varepsilon_x=\varepsilon_a$, $\varepsilon_y=\tfrac{2(\varepsilon_b+\varepsilon_c)-\varepsilon_a}{3}$, $\gamma_{xy}=\tfrac{2(\varepsilon_b-\varepsilon_c)}{\sqrt{3}}$.
- **Generalized Hooke's law (plane stress):** $$\sigma_x=\frac{E}{1-\nu^2}(\varepsilon_x+\nu\varepsilon_y),\qquad \sigma_y=\frac{E}{1-\nu^2}(\varepsilon_y+\nu\varepsilon_x),\qquad \tau_{xy}=G\gamma_{xy},\qquad G=\frac{E}{2(1+\nu)}$$ $$\varepsilon_z=-\frac{\nu}{E}(\sigma_x+\sigma_y)=-\frac{\nu}{1-\nu}(\varepsilon_x+\varepsilon_y)$$

### Static failure theories and equivalent shaft moments

Symbols: $S_y,S_u$ in MPa; $N$ factor of safety; $M,T,T_e,M_e,M_{\text{vm}}$ in N$\cdot$mm (with $d$ in mm and stress in MPa).

![[3.7-10-failure-loci-principal-plane.png|420]]
*Rankine, Tresca, and von Mises yield loci in the $(\sigma_1,\sigma_2)$ plane scaled by $S_y$.*

- **Rankine:** $\sigma_1=S/N$ (shaft: $\tfrac{\sigma}{2}+\sqrt{\tfrac{\sigma^2}{4}+\tau^2}=S/N$).
- **Tresca:** $\sigma_{\max}-\sigma_{\min}=S_y/N$, or $\tau_{\text{abs}}=S_y/(2N)$ (shaft: $\sigma^2+4\tau^2=(S_y/N)^2$).
- **St. Venant:** $\sigma_1-\nu\sigma_2=S_y/N$.
- **Haigh:** $\sigma_1^2+\sigma_2^2-2\nu\sigma_1\sigma_2=(S_y/N)^2$.
- **von Mises:** $\sigma_{\text{vm}}=\sqrt{\sigma_1^2-\sigma_1\sigma_2+\sigma_2^2}=\sqrt{\sigma_x^2-\sigma_x\sigma_y+\sigma_y^2+3\tau_{xy}^2}=S_y/N$ (shaft: $\sqrt{\sigma^2+3\tau^2}=S_y/N$).

Equivalent shaft moments (multiply $M$ and $T$ by $k_m$ and $k_t$ first when shock factors are given): $$T_e=\sqrt{M^2+T^2},\qquad \tau_{\max}=\frac{16,T_e}{\pi d^3},\qquad d=\sqrt[3]{\frac{16,T_e}{\pi,\tau_{\text{all}}}}\quad\left(\tau_{\text{all}}=\frac{S_y}{2N}\right)$$ $$M_e=\frac{1}{2}\left(M+\sqrt{M^2+T^2}\right)=\frac{1}{2}(M+T_e),\qquad \sigma_1=\frac{32,M_e}{\pi d^3},\qquad d=\sqrt[3]{\frac{32,M_e}{\pi,\sigma_{\text{all}}}}$$ $$M_{\text{vm}}=\sqrt{M^2+\frac{3}{4}T^2},\qquad \sigma_{\text{vm}}=\frac{32,M_{\text{vm}}}{\pi d^3}$$

> [!tip] Quick fact $T_e$ pairs with the constant $16$ and allowable shear stress $\tau_{\text{all}}$; $M_e$ and $M_{\text{vm}}$ pair with $32$ and allowable normal stress $\sigma_{\text{all}}$. Always $M_e\le T_e$ and $N_{\text{Tresca}}\le N_{\text{vm}}\le 1.155,N_{\text{Tresca}}$.

## 3. Worked answers

**1. General plane stress at $\theta=30^\circ$ and principal stresses** Given: $\sigma_x=100\text{ MPa}$, $\sigma_y=20\text{ MPa}$, $\tau_{xy}=40\text{ MPa}$, $\theta=30^\circ$. $C=\frac{100+20}{2}=60\text{ MPa}$, $D=\frac{100-20}{2}=40\text{ MPa}$, $2\theta=60^\circ$. $\sigma_{x'}=60+40\cos60^\circ+40\sin60^\circ=60+20+34.64=\boxed{114.64\text{ MPa}}$. $\tau_{x'y'}=-40\sin60^\circ+40\cos60^\circ=-34.64+20=\boxed{-14.64\text{ MPa}}$. $R=\tau_{\max}=\sqrt{40^2+40^2}=\boxed{56.57\text{ MPa}}$. $\sigma_1=60+56.57=\boxed{116.57\text{ MPa}}$, $\sigma_2=60-56.57=\boxed{3.43\text{ MPa}}$. $\tan2\theta_p=\frac{2(40)}{100-20}=1\implies 2\theta_p=45^\circ\implies \theta_p=\boxed{22.5^\circ}$.

**2. Inclined plane of an axial bar** Given: $A=400\text{ mm}^2$, $P=60\text{ kN}=60,000\text{ N}$, $\theta=30^\circ$ (normal to axis). $\sigma=\frac{P}{A}=\frac{60,000\text{ N}}{400\text{ mm}^2}=150\text{ MPa}$. $\sigma_\theta=150\cos^2 30^\circ=150(0.75)=\boxed{112.5\text{ MPa}}$. $\tau_\theta=\frac{150}{2}\sin60^\circ=75(0.8660)=\boxed{64.95\text{ MPa}}$. $\tau_{\max}=\frac{150}{2}=\boxed{75\text{ MPa}}$ (at $45^\circ$).

**3. Hollow shaft under torque, axial thrust, and bending (Khurmi Ex. 5.13)** Given: $d_o=40\text{ mm}$, $d_i=25\text{ mm}$, $T=120\text{ N}\cdot\text{m}=120,000\text{ N}\cdot\text{mm}$, $P=10\text{ kN}=10,000\text{ N}$ (thrust), $M=80\text{ N}\cdot\text{m}=80,000\text{ N}\cdot\text{mm}$. $A=\frac{\pi}{4}(40^2-25^2)=765.76\text{ mm}^2$, $Z=\frac{\pi(40^4-25^4)}{32(40)}=5324.4\text{ mm}^3$, $J/c=2Z=10,648.9\text{ mm}^3$. $\sigma_o=\frac{10,000\text{ N}}{765.76\text{ mm}^2}=13.06\text{ MPa}$, $\sigma_b=\frac{80,000\text{ N}\cdot\text{mm}}{5324.4\text{ mm}^3}=15.03\text{ MPa}$, $\sigma_c=13.06+15.03=28.08\text{ MPa}$. $\tau=\frac{120,000\text{ N}\cdot\text{mm}}{10,648.9\text{ mm}^3}=11.27\text{ MPa}$. $\tau_{\max}=\frac{1}{2}\sqrt{28.08^2+4(11.27)^2}=\boxed{18.00\text{ MPa}}$. $\sigma_{c(\max)}=\frac{28.08}{2}+18.00=\boxed{32.05\text{ MPa}}$ (compression).[^1]

**4. In-plane versus absolute maximum shear on a thin cylinder** Given: $r=500\text{ mm}$, $t=10\text{ mm}$, $p=2\text{ MPa}$ on outer surface ($\sigma_3=0$). $\sigma_1=\frac{pr}{t}=\frac{2(500)}{10}=100\text{ MPa}$, $\sigma_2=\frac{pr}{2t}=50\text{ MPa}$, $\sigma_3=0\text{ MPa}$. $\tau_{\max,\text{in-plane}}=\frac{100-50}{2}=\boxed{25\text{ MPa}}$. $\tau_{\text{abs}}=\frac{100-0}{2}=\boxed{50\text{ MPa}}$.

**5. Rectangular ($45^\circ$) strain rosette on steel** Given: $E=200\text{ GPa}=200,000\text{ MPa}$, $\nu=0.3$, $\varepsilon_a=700\ \mu$, $\varepsilon_b=400\ \mu$, $\varepsilon_c=-300\ \mu$. $\varepsilon_x=700\ \mu$, $\varepsilon_y=-300\ \mu$, $\gamma_{xy}=2(400)-700-(-300)=400\ \mu$. $C_\varepsilon=\frac{700-300}{2}=200\ \mu$, $R_\varepsilon=\sqrt{500^2+200^2}=538.5\ \mu$. $\varepsilon_1=200+538.5=\boxed{738.5\ \mu}$, $\varepsilon_2=200-538.5=\boxed{-338.5\ \mu}$. $\tan2\theta_p=\frac{400}{700-(-300)}=0.4\implies \theta_p=\boxed{10.9^\circ}$ from gage $a$. $\sigma_1=\frac{200,000}{1-0.3^2}(738.5+0.3(-338.5))\times10^{-6}=\boxed{140.0\text{ MPa}}$. $\sigma_2=\frac{200,000}{1-0.3^2}(-338.5+0.3(738.5))\times10^{-6}=\boxed{-25.7\text{ MPa}}$.

**6. Shaft diameter by Tresca, Rankine, and von Mises** Given: $S_y=250\text{ MPa}$, $N=2$, $M=1200\text{ N}\cdot\text{m}$, $T=1600\text{ N}\cdot\text{m}$. $\sigma_{\text{all}}=\frac{250}{2}=125\text{ MPa}$, $\tau_{\text{all}}=\frac{125}{2}=62.5\text{ MPa}$. $T_e=\sqrt{1200^2+1600^2}=2000\text{ N}\cdot\text{m}$, $M_e=\frac{1}{2}(1200+2000)=1600\text{ N}\cdot\text{m}$, $M_{\text{vm}}=\sqrt{1200^2+0.75(1600)^2}=1833.0\text{ N}\cdot\text{m}$. Tresca: $d=\sqrt[3]{\frac{16(2000\times10^3\text{ N}\cdot\text{mm})}{\pi(62.5\text{ MPa})}}=\boxed{54.6\text{ mm}}$ (governs for ductile steel). von Mises: $d=\sqrt[3]{\frac{32(1833.0\times10^3\text{ N}\cdot\text{mm})}{\pi(125\text{ MPa})}}=\boxed{53.1\text{ mm}}$. Rankine: $d=\sqrt[3]{\frac{32(1600\times10^3\text{ N}\cdot\text{mm})}{\pi(125\text{ MPa})}}=\boxed{50.7\text{ mm}}$ (brittle only).

## 4. Traps

- **$\theta$ versus $2\theta$:** Transformation formulas and Mohr's circle both use $2\theta$. A $30^\circ$ rotation on the element is $60^\circ$ on the circle.
- **Inclined-bar angle definition:** $\sigma_\theta=\sigma\cos^2\theta$ holds only when $\theta$ is the angle between the bar axis and the plane's **normal** (equivalently, between the plane and the cross-section). A plane cut at $30^\circ$ to the bar axis has $\theta=60^\circ$.
- **Radius arithmetic and quadrant:** $R=\sqrt{D^2+\tau_{xy}^2}$, never $D+\tau_{xy}$. Use $\operatorname{atan2}(2\tau_{xy},\sigma_x-\sigma_y)$ or the Mohr circle sketch to find $2\theta_p$; plain $\arctan$ fails when $\sigma_x<\sigma_y$.
- **Forgetting $\sigma_3=0$ in plane stress:** When $\sigma_1$ and $\sigma_2$ share the same sign (such as on a thin cylinder), $\tau_{\text{abs}}=\tfrac12\sigma_{\text{larger}}$ exceeds the in-plane radius $R$, and Tresca uses $\sigma_{\max}-\sigma_{\min}=\sigma_1-0$, not $\sigma_1-\sigma_2$.
- **Halving engineering shear strain:** The vertical axis of Mohr's circle for strain is $\gamma/2$, not $\gamma$, so $\gamma_{\max}=2R$.
- **Uniaxial Hooke's law on a biaxial surface:** $\sigma_x=E\varepsilon_x$ is valid only when $\sigma_y=0$. On a free surface with two strains, use $\sigma_x=\frac{E}{1-\nu^2}(\varepsilon_x+\nu\varepsilon_y)$.
- **Rankine on ductile steel:** Rankine ignores shear and overstates the factor of safety when $\sigma_1$ and $\sigma_2$ have opposite signs. Use Tresca or von Mises for ductile metals.
- **Khurmi Art. 5.14 distortion-energy misprint:** Khurmi prints $\sigma_{t1}^2+\sigma_{t2}^2-2\sigma_{t1}\sigma_{t2}=(\sigma_{yt}/FS)^2$, which collapses to Tresca $(\sigma_{t1}-\sigma_{t2})^2$. The correct von Mises term is $-\sigma_1\sigma_2$ without the factor of $2$.[^2]
- **Equivalent moment constants and units:** Pair $T_e$ with $16$ and $\tau_{\text{all}}$, pair $M_e$ with $32$ and $\sigma_{\text{all}}$, keep the $\tfrac12$ in $M_e=\tfrac12(M+T_e)$, and convert N$\cdot$m to N$\cdot$mm ($\times10^3$) when $d$ is in mm and stress is in MPa.

[^1]: Khurmi p. 149 prints $32.035\text{ MPa}$ from rounded section properties $A=766\text{ mm}^2$ and $Z=5325\text{ mm}^3$.

[^2]: Khurmi pp. 154 and 156; this misprint produces $d=13.4\text{ mm}$ in Example 5.16 part 5 instead of the correct $12.98\text{ mm}$.
