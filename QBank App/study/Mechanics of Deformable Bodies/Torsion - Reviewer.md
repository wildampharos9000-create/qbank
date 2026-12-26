---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Torsion"
drill: def-torsion
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - torsion
  - shafts
---

# Torsion - Reviewer

> [!abstract] What this lesson asks for
> - Compute torsional shear stress, polar moment of inertia, polar section modulus, and 45-degree principal stresses on circular solid and hollow shafts.
> - Calculate angle of twist, specific twist, torsional rigidity, and strain energy for uniform and stepped shafts.
> - Convert power and speed (kW or hp with rpm) into torque and size shafts for strength and stiffness limits.
> - Solve solid-to-hollow replacement problems for equal strength, weight ratio, and weight saved.
> - Analyze shafts in series, parallel, fixed-fixed, and bonded composite arrangements, plus special cases (stress concentration, inelastic torque, non-circular bars, thin-walled tubes, helical springs).

Full treatment, derivations, and worked steps: [[Torsion]].

## 1. Terms

- **Torsion:** Loading by equal and opposite couples in parallel planes (torque $T$), producing shear stress $\tau$ that is zero on the axis and maximum at the outer surface.
- **Torsion formula assumptions:** Uniform elastic material, constant torque and section along length, plane circular sections remain plane and circular, and diameters stay straight. Valid only for circular shafts; non-circular sections warp.
- **Polar moment of inertia ($J$) and polar section modulus ($Z_p$):** Resistance to twisting ($J=\int\rho^2,dA=2I$) and torsional strength factor ($Z_p=J/c$, $c=d_o/2$).
- **Pure shear and 45-degree planes:** A twisted shaft surface carries pure shear $\tau$ on axial and transverse faces and principal stresses $\sigma_1=+\tau$, $\sigma_2=-\tau$ at $45^\circ$. Ductile steel shears across the cross-section; brittle cast iron or chalk fractures in tension along a $45^\circ$ helix.
- **Torsional rigidity ($GJ$) and stiffness ($k_t$):** $GJ$ resists twist per unit length; $k_t=T/\phi=GJ/L$ is torque per radian. Khurmi writes $C$ for $G$ and $\theta$ for $\phi$.
- **Series vs. parallel shafts:** End-to-end (series) shafts carry equal torque and their twists add. Parallel shafts share one twist and divide torque in proportion to $GJ/L$.
- **Statically indeterminate torsion:** Fixed-fixed or bonded composite shafts where twist compatibility supplies the extra equation. At a bonded interface, shear strain $\gamma$ is continuous while shear stress $\tau=G\gamma$ jumps by $G_1/G_2$.
- **Stress concentration ($K_t$):** Ratio $\tau_{\max}/\tau_{\text{nom}}$ at a shoulder fillet, keyway, or groove, based on the smaller diameter; applied for fatigue and brittle materials.
- **Inelastic torsion:** Above yield $\tau_Y$, outer fibers hold $\tau_Y$ around an elastic core of radius $\rho_Y$. Elastic unloading leaves self-equilibrating residual stress opposite in sign at the surface; for a solid circle, $T_p=\frac{4}{3}T_Y$.
- **Shear flow ($q$):** Wall shear force per unit length ($q=\tau t$), constant around a closed thin-walled tube; $\tau_{\max}$ acts at the thinnest wall.

![[3.3-03-pure-shear-45-planes.png|420]]
*Pure shear element, element rotated 45 degrees, and helical fracture of a brittle shaft. Hibbeler, Ch. 5.*

> [!tip] Quick fact
> 

> - Doubling solid shaft diameter cuts $\tau$ to $1/8$ ($\propto 1/d^3$), cuts $\phi$ and $U$ to $1/16$ ($\propto 1/d^4$), and multiplies torque capacity by $8$.
> - At $k=d_i/d_o=0.5$ with equal $d_o$, a hollow shaft cuts weight by $25\%$ while losing only $6.25\%$ of torque capacity.

## 2. Formulas

SI units: $T$ ($\text{N}\cdot\text{mm}$), $L,d,\rho,c$ ($\text{mm}$), $J$ ($\text{mm}^4$), $Z_p$ ($\text{mm}^3$), $G,\tau$ ($\text{MPa}=\text{N/mm}^2$), $\phi$ ($\text{rad}$). US units: $T$ ($\text{lb}\cdot\text{in}$), $L,d$ ($\text{in}$), $G,\tau$ ($\text{psi}$).

### Circular shaft stress, twist, and strain energy

![[3.3-01-twist-geometry.png|420]]
*Twist of a circular shaft and shear strain of a surface strip. After Khurmi Fig. 5.1, p. 121.*

$$\frac{T}{J}=\frac{\tau}{\rho}=\frac{G\phi}{L}, \qquad \tau_{\max}=\frac{Tc}{J}=\frac{T}{Z_p}, \qquad \phi=\frac{TL}{GJ}\text{ (rad)}$$

| Section | $J$ | $Z_p=J/c$ | $T$ at $\tau_{\max}$ |
| :---- | :---- | :---- | :---- |
| Solid ($d$) | $\dfrac{\pi d^4}{32}$ | $\dfrac{\pi d^3}{16}$ | $\dfrac{\pi}{16}\tau d^3$ |
| Hollow ($d_o,d_i,\ k=d_i/d_o$) | $\dfrac{\pi}{32}(d_o^4-d_i^4)=\dfrac{\pi d_o^4}{32}(1-k^4)$ | $\dfrac{\pi d_o^3}{16}(1-k^4)$ | $\dfrac{\pi}{16}\tau d_o^3(1-k^4)$ |

- Hollow inner stress: $\tau_{\text{inner}}=k,\tau_{\max}$. Stepped shaft: $\phi=\sum T_iL_i/(G_iJ_i)$ (algebraic sum).
- Strain energy: $U=\frac{1}{2}T\phi=\frac{T^2L}{2GJ}=\frac{GJ\phi^2}{2L}$; solid-shaft density $u=\frac{\tau_{\max}^2}{4G}$.

### Power transmission and shaft sizing

![[3.3-06-power-torque-speed.png|420]]
*Gear pair trading speed for torque at constant power, and torque falling as $1/N$.*

$$P=T\omega=\frac{2\pi NT}{60}\quad(P\text{ in W, }T\text{ in N}\cdot\text{m, }N\text{ in rpm})$$

- Torque constants: $T=9549,P_{\text{kW}}/N$ ($\text{N}\cdot\text{m}$), $T=P_{\text{W}}/(2\pi f)$ ($\text{N}\cdot\text{m}$, $f$ in Hz), $T=63{,}025,P_{\text{hp}}/N$ ($\text{lb}\cdot\text{in}$), $T=5252,P_{\text{hp}}/N$ ($\text{lb}\cdot\text{ft}$). $1\text{ hp}=745.7\text{ W}$ ($0.746\text{ kW}$); metric hp ($\text{PS}$) $=735.5\text{ W}$.
- Pump/fan shaft input: $P=\gamma QH/\eta$ ($\gamma=9.81\text{ kN/m}^3$ for water). Multiply $T_{\text{mean}}$ by any stated peak factor ($1.2$, $1.25$, $1.4$).
- Sizing (compute both, take the **larger** diameter, round up to standard):

$$d_{\text{strength}}=\sqrt[3]{\frac{16T}{\pi\tau_{\text{all}}}}, \qquad d_{\text{stiffness}}=\sqrt[4]{\frac{32TL}{\pi G\phi_{\text{all}}}}$$

For hollow shafts with known $k$, divide inside the root by $(1-k^4)$ to obtain $d_o$.

### Solid-to-hollow replacement (same material and length)

![[3.3-07-hollow-vs-solid.png|420]]
*Torque capacity and weight of a hollow shaft relative to a solid shaft, from $1-k^4$ and $1-k^2$.*

$$d_o^3(1-k^4)=d^3\text{ (equal strength)}, \qquad w=\frac{W_{\text{hollow}}}{W_{\text{solid}}}=\frac{d_o^2-d_i^2}{d^2}=\frac{d_o^2(1-k^2)}{d^2}$$

- Equal strength with given $d_o$: $d_i^4=d_o^4-d^3d_o$.
- Equal strength and weight ratio $w$: $d_o(1+k^2)=d/w$. For half weight ($w=0.5$): $k^4+10k^2-7=0 \implies k^2=0.6569$, $k=0.8105$.

### Series, parallel, fixed-fixed, and composite shafts

![[3.3-08-fixed-fixed-shaft.png|420]]
*Shaft fixed at both ends with an intermediate torque and its internal torque diagram. Hibbeler, Ch. 5.*

- **Series:** $T_1=T_2=T$, $\phi=\phi_1+\phi_2$. Equal twist per section (same $G$): $L_i\propto J_i$.
- **Parallel:** $\phi_1=\phi_2$, $T=T_1+T_2$, $T_1/T_2=(G_1J_1/L_1)/(G_2J_2/L_2)$.
- **Fixed-fixed uniform shaft** ($T$ at $a$ from $A$, $b=L-a$ from $B$): $T_A=Tb/L$, $T_B=Ta/L$.
- **Bonded composite:** $T_1=T,G_1J_1/(G_1J_1+G_2J_2)$, then $\tau_i=T_i\rho/J_i$.

### Special cases

- **Stress concentration:** $\tau_{\max}=K_t,Tc/J$ (smaller diameter).
- **Inelastic torsion (solid, radius $c$):** $T_Y=\frac{\pi}{2}\tau_Yc^3$, $T=\frac{\pi\tau_Y}{6}(4c^3-\rho_Y^3)$, $T_p=\frac{4}{3}T_Y$.
- **Rectangle ($b\ge t$):** $\tau_{\max}=T/(\alpha bt^2)$ (midpoint of long side), $\phi=TL/(\beta bt^3G)$. Square: $\alpha=0.208$, $\beta=0.141$; $b/t=3$: $\alpha=0.267$, $\beta=0.263$; thin strip: $\alpha=\beta=1/3$.
- **Ellipse (semi-axes $a>b$):** $\tau_{\max}=2T/(\pi ab^2)$, $\phi=TL(a^2+b^2)/(\pi a^3b^3G)$.
- **Open thin-walled strips:** $J_{\text{eff}}=\sum b_it_i^3/3$, $\tau_{\max}=Tt_{\max}/J_{\text{eff}}$, $\phi=TL/(GJ_{\text{eff}})$.
- **Closed thin-walled tube (Bredt-Batho):** $q=T/(2A_m)$, $\tau=T/(2tA_m)$, $\phi=\frac{TL}{4A_m^2G}\oint\frac{ds}{t}$ ($A_m$ = mid-line enclosed area).
- **Helical spring wire ($D,d,n,C=D/d$):** $\tau=\frac{8PD}{\pi d^3}$, $\delta=\frac{8PD^3n}{Gd^4}$, $K_w=\frac{4C-1}{4C-4}+\frac{0.615}{C}$.

## 3. Worked answers

### 1. Hand wheel on a fixed shaft (Khurmi Ex. 5.2)

Given: $d=35\text{ mm}$, $L=1200\text{ mm}$, wheel $R_w=250\text{ mm}$, $G=80{,}000\text{ MPa}$, $\tau=60\text{ MPa}$. Find $W$ and $\phi$. $$J=\frac{\pi}{32}(35\text{ mm})^4=147{,}324\text{ mm}^4$$ $$W=\frac{\tau J}{(d/2)R_w}=\frac{(60\text{ MPa})(147{,}324\text{ mm}^4)}{(17.5\text{ mm})(250\text{ mm})}=\boxed{2020\text{ N}}$$ $$T=WR_w=(2020.44\text{ N})(250\text{ mm})=505{,}109\text{ N}\cdot\text{mm}$$ $$\phi=\frac{TL}{GJ}=\frac{(505{,}109\text{ N}\cdot\text{mm})(1200\text{ mm})}{(80{,}000\text{ MPa})(147{,}324\text{ mm}^4)}=0.05143\text{ rad}=\boxed{2.95^\circ}$$[^1]

### 2. Solid shaft for strength and stiffness (Khurmi Ex. 5.3)

Given: $P=97.5\text{ kW}$, $N=180\text{ rpm}$, $\tau_{\text{all}}=60\text{ MPa}$, $\phi_{\text{all}}=1^\circ=0.017453\text{ rad}$ in $L=3000\text{ mm}$, $G=80\text{ GPa}$. Find $d$. $$T=\frac{60(97{,}500\text{ W})}{2\pi(180\text{ rpm})}=5172.5\text{ N}\cdot\text{m}=5.1725\times10^6\text{ N}\cdot\text{mm}$$ $$d_{\text{str}}=\sqrt[3]{\frac{16(5.1725\times10^6\text{ N}\cdot\text{mm})}{\pi(60\text{ MPa})}}=76.00\text{ mm}$$ $$d_{\text{stiff}}=\sqrt[4]{\frac{32(5.1725\times10^6\text{ N}\cdot\text{mm})(3000\text{ mm})}{\pi(80{,}000\text{ MPa})(0.017453\text{ rad})}}=103.15\text{ mm}\implies\boxed{d=105\text{ mm (std)}}$$

### 3. Hollow shaft with peak torque factor (Khurmi Ex. 5.4)

Given: $P=600\text{ kW}$, $N=110\text{ rpm}$, $T_{\max}=1.2,T_{\text{mean}}$, $\tau_{\text{all}}=63\text{ MPa}$, $\phi_{\text{all}}=1.4^\circ=0.024435\text{ rad}$ in $3000\text{ mm}$, $k=3/8$, $G=84\text{ GPa}$. Find $d_o$ and $d_i$. $$T_{\max}=1.2\times\frac{60(600{,}000\text{ W})}{2\pi(110\text{ rpm})}=62{,}504\text{ N}\cdot\text{m}=6.2504\times10^7\text{ N}\cdot\text{mm}, \qquad 1-k^4=0.98022$$ $$d_{o,\text{str}}=\sqrt[3]{\frac{16(6.2504\times10^7)}{\pi(63)(0.98022)}}=172.74\text{ mm}$$ $$d_{o,\text{stiff}}=\sqrt[4]{\frac{32(6.2504\times10^7)(3000)}{\pi(84{,}000)(0.024435)(0.98022)}}=175.53\text{ mm}\implies\boxed{d_o=180\text{ mm},\ d_i=67.5\text{ mm}}$$[^2]

### 4. Solid-to-hollow replacement, equal strength and half weight

Given: Solid shaft $d=3.5\text{ in}$, replaced by hollow shaft of equal strength and half weight ($w=0.5$). Find $d_o$ and $d_i$. $$d_o^3(1-k^4)=d^3,\quad d_o^2(1-k^2)=0.5d^2\implies d_o(1+k^2)=2d$$ $$k^4+10k^2-7=0\implies k^2=0.6569,\quad k=0.8105$$ $$d_o=\frac{2(3.5\text{ in})}{1.6569}=\boxed{4.22\text{ in}}, \qquad d_i=0.8105(4.225\text{ in})=\boxed{3.42\text{ in}}$$

### 5. Series shaft with equal twist per section (Khurmi Ex. 5.5)

Given: Steel shaft $ABCD$, $L=3500\text{ mm}$, $G=82.5\text{ GPa}$. $AB$ hollow ($100/62.5\text{ mm}$), $BC$ solid ($100\text{ mm}$), $CD$ solid ($87.5\text{ mm}$); equal twist per section, $\tau_{AB}=47.5\text{ MPa}$. Find lengths, $T$, and $\phi$. $$J_1=8.319\times10^6\text{ mm}^4,\quad J_2=9.817\times10^6\text{ mm}^4,\quad J_3=5.755\times10^6\text{ mm}^4$$ $$L_1(1+J_2/J_1+J_3/J_1)=L_1(1+1.1801+0.6918)=3500\text{ mm}\implies\boxed{L_{AB}=1219\text{ mm},\ L_{BC}=1438\text{ mm},\ L_{CD}=843\text{ mm}}$$ $$T=\frac{(47.5\text{ MPa})(8.319\times10^6\text{ mm}^4)}{50\text{ mm}}=7.903\times10^6\text{ N}\cdot\text{mm}=\boxed{7903\text{ N}\cdot\text{m}}$$ $$\phi=3\frac{TL_1}{GJ_1}=3\times\frac{(7.903\times10^6)(1218.8)}{(82{,}500)(8.319\times10^6)}=0.04210\text{ rad}=\boxed{2.41^\circ}$$[^3]

### 6. Fixed-fixed shaft and bonded composite shaft

**(a) Fixed-fixed:** $d=50\text{ mm}$, $L=2.4\text{ m}$, $G=80\text{ GPa}$, $T=3\text{ kN}\cdot\text{m}$ at $a=0.9\text{ m}$ from $A$ ($b=1.5\text{ m}$). $$T_A=\frac{Tb}{L}=\frac{(3\text{ kN}\cdot\text{m})(1.5\text{ m})}{2.4\text{ m}}=\boxed{1.875\text{ kN}\cdot\text{m}}, \qquad T_B=\frac{Ta}{L}=\boxed{1.125\text{ kN}\cdot\text{m}}$$ $$\tau_{\max}=\frac{16(1.875\times10^6\text{ N}\cdot\text{mm})}{\pi(50\text{ mm})^3}=\boxed{76.4\text{ MPa}}, \qquad \phi_C=\frac{(1.875\times10^6)(900)}{(80{,}000)(6.136\times10^5)}=0.03438\text{ rad}=\boxed{1.97^\circ}$$

**(b) Bonded composite:** Steel core ($d=40\text{ mm}$, $G_s=80\text{ GPa}$) inside aluminium tube ($40/60\text{ mm}$, $G_a=26\text{ GPa}$), $T=2\text{ kN}\cdot\text{m}$. $$G_sJ_s=2.011\times10^{10}\text{ N}\cdot\text{mm}^2,\quad G_aJ_a=2.655\times10^{10}\text{ N}\cdot\text{mm}^2\implies T_s=0.862\text{ kN}\cdot\text{m},\ T_a=1.138\text{ kN}\cdot\text{m}$$ $$\tau_{s,\max}=\frac{(0.862\times10^6)(20)}{2.513\times10^5}=\boxed{68.6\text{ MPa}}, \qquad \tau_{a,\max}=\frac{(1.138\times10^6)(30)}{1.021\times10^6}=\boxed{33.4\text{ MPa}}$$ $$\frac{\phi}{L}=\frac{T_s}{G_sJ_s}=4.287\times10^{-5}\text{ rad/mm}=\boxed{2.46^\circ/\text{m}}$$

## 4. Traps

- **Torque unit slip ($\times 1000$):** kW and rpm give $\text{N}\cdot\text{m}$; $\tau$ in $\text{MPa}$ and $d$ in $\text{mm}$ require $\text{N}\cdot\text{mm}$.
- **Radians vs. degrees:** $\phi=TL/(GJ)$ returns radians. Convert degree limits to radians before sizing and convert final radians to degrees ($\times 180/\pi$) at the end.
- **Hollow $J$:** Use $\frac{\pi}{32}(d_o^4-d_i^4)$, never $\frac{\pi}{32}(d_o-d_i)^4$ or $(d_o^2-d_i^2)^2$.
- **Strength vs. stiffness:** When both limits are given, compute both diameters and take the larger; long shafts are usually stiffness-governed.
- **Peak torque and pump efficiency:** Multiply $T_{\text{mean}}$ by any stated peak factor ($1.2$, $1.25$, $1.4$). For pumps or fans, divide hydraulic power by efficiency for shaft input power.
- **Hollow replacement conditions:** Separate "weight only" from "equal strength and weight"; an equal-strength hollow shaft always has $d_o>d$.[^4]
- **Mechanical vs. metric hp:** Board hp is $745.7\text{ W}$ ($T=63{,}025,P/N\text{ lb}\cdot\text{in}$); metric hp ($\text{PS}=735.5\text{ W}$) applies only when named.
- **Fixed-fixed and composite shafts:** The nearer fixed wall carries the larger torque ($T_A=Tb/L$). In a bonded composite, strain $\gamma$ is continuous across the interface while stress $\tau$ jumps by $G_1/G_2$.
- **Non-circular and thin-walled tubes:** Never apply $Tc/J$ to rectangles or slit tubes. In closed tubes, $A_m$ is the mid-line area and the thinnest wall governs $\tau_{\max}$.
- **Symbol aliases:** $G$, $C$, and $N$ denote shear modulus; $\phi$, $\theta$, and $\alpha$ denote angle of twist.

[^1]: Khurmi p. 123 prints "0.05 degrees"; $0.0514$ is in radians ($2.95^\circ$). Khurmi also prints $J=147.34\times10^3\text{ mm}^4$ instead of $147.32\times10^3\text{ mm}^4$.

[^2]: Khurmi pp. 124-125 rounds $T_{\text{mean}}$ to $52{,}000\text{ N}\cdot\text{m}$ and $\phi$ to $0.024\text{ rad}$, giving $176.2\text{ mm}$ by stiffness; exact arithmetic gives $175.5\text{ mm}$ (same $180\text{ mm}$ standard size).

[^3]: Khurmi pp. 126-128 rounds polar-moment ratios to $0.847$ and $1.447$, printing $L_{BC}=1439\text{ mm}$, $L_{CD}=842.2\text{ mm}$, $T=7900\text{ N}\cdot\text{m}$, and $\phi=2.406^\circ$.

[^4]: Khurmi Exercise 5 (p. 175) prints $0.56$ ($1-k^2$ at equal $d_o$). At equal strength with $k=2/3$, $d_o/d=1.076$ and the weight ratio is $0.643$.
