---
type: drill-set
generated: drill_to_md
drill: def-columns-and-struts
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Columns and Struts"
companion: "[[Columns and Struts - Reviewer]]"
tags:
  - drill
---
# Columns and Struts - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Columns and Struts - Reviewer]].

## Formulas from memory

> [!question]- CS1F1. Euler's crippling (buckling) load $W_{cr}$ in terms of end-fixity coefficient $C$, effective length $L$, and slenderness ratio $L/k$
> $$W_{cr} = \frac{C\pi^2 E I}{l^2} = \frac{\pi^2 E I}{L^2} = \frac{\pi^2 E A}{(L/k)^2}$$ where $I$ and $k$ are taken about the weakest buckling axis.

> [!question]- CS1F2. Euler crippling stress $\sigma_{cr}$ as a function of slenderness ratio $L/k$
> $$\sigma_{cr} = \frac{W_{cr}}{A} = \frac{\pi^2 E}{(L/k)^2}$$

> [!question]- CS1F3. End-fixity coefficient $C$ and equivalent length $L$ for all four standard column end conditions
> Both hinged: $C = 1$, $L = l$. Both fixed: $C = 4$, $L = l/2$. One fixed, one hinged: $C = 2$, $L = l/\sqrt{2} \approx 0.707\,l$ (US/Faires $K = 0.7$). One fixed, one free: $C = 0.25$, $L = 2\,l$.

> [!question]- CS1F4. Radius of gyration $k$ (general formula, solid circular section of diameter $d$, and hollow circular section of diameters $D$ and $d$)
> General: $$k = \sqrt{\frac{I}{A}}$$ Solid circle: $$k = \frac{d}{4}$$ Hollow circle: $$k = \frac{1}{4}\sqrt{D^2 + d^2}$$

> [!question]- CS1F5. Transition slenderness ratio $(L/k)_{\text{trans}}$ between J.B. Johnson's parabolic formula and Euler's formula
> $$\left(\frac{L}{k}\right)_{\text{trans}} = \sqrt{\frac{2\pi^2 E}{\sigma_y}}$$ Euler applies when $L/k$ exceeds this value (Khurmi's mild-steel crushing limit gives $L/k \ge 80$).

> [!question]- CS1F6. Rankine-Gordon crippling load formula and the definition of Rankine's constant $a$
> $$W_{cr} = \frac{\sigma_c A}{1 + a(L/k)^2}$$ with $$a = \frac{\sigma_c}{\pi^2 E}$$ (mild steel: $\sigma_c = 320\text{ MPa},\; a = 1/7500$; cast iron: $\sigma_c = 550\text{ MPa},\; a = 1/1600$).

> [!question]- CS1F7. J.B. Johnson parabolic formula for short and intermediate ductile columns (using effective length $L$)
> $$W_{cr} = A\sigma_y\left[1 - \frac{\sigma_y (L/k)^2}{4\pi^2 E}\right]$$ Do not include $C$ in the denominator once $L = Kl$ is used.

> [!question]- CS1F8. J.B. Johnson straight-line formula for short and intermediate columns
> $$W_{cr} = A\sigma_y\left[1 - \frac{2}{3\pi}\sqrt{\frac{\sigma_y}{3 C E}}\left(\frac{L}{k}\right)\right]$$

> [!question]- CS1F9. Secant formula for maximum compressive stress $\sigma_{\max}$ and maximum bending moment $M_{\max}$ in a hinged eccentrically loaded column
> $$M_{\max} = W e \sec\left(\frac{L}{2}\sqrt{\frac{W}{E I}}\right)$$ $$\sigma_{\max} = \frac{W}{A}\left[1 + \frac{e y_c}{k^2}\sec\left(\frac{L}{2k}\sqrt{\frac{W}{E A}}\right)\right]$$ with the angle inside $\sec(\cdot)$ in radians.

> [!question]- CS1F10. Short-column eccentric compressive stress and the kern limit $e_{\max}$ (no tension) for a hollow circular section
> Short column: $$\sigma_{\max} = \frac{W}{A} + \frac{W e y_c}{I}$$ Hollow circular kern limit: $$e_{\max} = \frac{D^2 + d^2}{8 D}$$

> [!question]- CS1F11. Piston rod axial load $W$ and short-rod ($l/k < 40$) diameter formula from cylinder diameter $D$ and steam pressure $p$
> Axial load: $$W = \frac{\pi}{4} D^2 p$$ Short piston rod diameter: $$d = D\sqrt{\frac{p}{\sigma_t}}$$

> [!question]- CS1F12. Equal buckling strength condition for a connecting rod and the standard forged I-section ($4t \times 5t$) properties
> Equal buckling strength: $$I_{xx} = 4 I_{yy}$$ Standard I-section ($B = 4t$, $H = 5t$): $$A = 11\,t^2,\quad I_{xx} = \frac{419}{12}t^4,\quad I_{yy} = \frac{131}{12}t^4,\quad \frac{I_{xx}}{I_{yy}} = 3.20$$


## Problems with fresh numbers

### CS1P1

A T-section strut has flange width 160 mm, overall depth 120 mm, and uniform thickness 22 mm. It is 3.5 m long, hinged at both ends, with $E = 210\text{ GPa}$ ($\text{kN/mm}^2$).

> [!question]- Part 1. Find the governing (least) moment of inertia $I_{\min}$ in $10^6\text{ mm}^4$.
> **Hint**
>
> Compute $\bar{y}$ from the top of the flange, find both $I_{XX}$ and $I_{YY}$, and take the smaller value.
>
> **Work**
>
> $\bar{y} = 33.79\text{ mm}$, $I_{XX} = 6,680,887\text{ mm}^4$, $I_{YY} = 7,596,292\text{ mm}^4$, so $I_{\min} = 6.68 \times 10^6\text{ mm}^4$.
>
> **Answer:** $I_min = 6.681$ x 10^6 mm^4

> [!question]- Part 2. Find Euler's crippling load $W_{cr}$ in kN.
> **Hint**
>
> Both ends hinged gives $L = l = 3,500\text{ mm}$; use $W_{cr} = \pi^2 E I_{\min} / L^2$.
>
> **Work**
>
> $W_{cr} = \frac{\pi^2(210)(6,680,887)}{(3,500)^2} = 1,130.4\text{ kN}$.
>
> **Answer:** $W_cr = 1,130.4$ kN

### CS1P2

A symmetric I-section column of depth 450 mm, flange width 180 mm, and uniform flange and web thickness 8 mm is 5.0 m long with both ends fixed ($E = 200\text{ GPa}$, design factor $N = 2.5$).

> [!question]- Part 1. Find the least moment of inertia $I_{YY}$ in $10^6\text{ mm}^4$.
> **Hint**
>
> $I_{YY} = 2\left(\frac{t B^3}{12}\right) + \frac{(H - 2t) t^3}{12}$.
>
> **Work**
>
> $I_{YY} = 2\left(\frac{(8)(180)^3}{12}\right) + \frac{(450 - 2\cdot8)(8)^3}{12} = 7.795 \times 10^6\text{ mm}^4$.
>
> **Answer:** $I_YY = 7.795$ x 10^6 mm^4

> [!question]- Part 2. Find Euler's crippling load $W_{cr}$ and safe load $W_{\text{safe}}$ in kN.
> **Hint**
>
> Both ends fixed gives $L = l/2 = 2,500\text{ mm}$. Then $W_{cr} = \pi^2 E I_{YY}/L^2$ and $W_{\text{safe}} = W_{cr}/N$.
>
> **Work**
>
> $W_{cr} = \frac{\pi^2(200)(7,794,517)}{(2,500)^2} = 2,461.7\text{ kN}$; $W_{\text{safe}} = \frac{ 2,461.7 }{ 2.5 } = 984.7\text{ kN}$.
>
> **Answer:** $W_cr = 2,461.7$ kN; $W_safe = 984.7$ kN

### CS1P3

A steam-engine cylinder of diameter 1500 mm operates at a maximum pressure difference of 0.20 MPa. Its solid mild-steel piston rod is 3600 mm long with both ends treated as fixed ($E = 200\text{ GPa}$, $\sigma_c = 320\text{ MPa}$, Rankine $a = 1/7500$, $\text{F.S.} = 6$).

> [!question]- Part 1. Find the design crippling load $W_{cr}$ in kN.
> **Hint**
>
> $W = \frac{\pi}{4} D^2 p$ and $W_{cr} = \text{F.S.} \times W$.
>
> **Work**
>
> $W = \frac{\pi}{4}(1500)^2(0.20) = 353,429\text{ N}$; $W_{cr} = 6(353,429) = 2,120.6\text{ kN}$.
>
> **Answer:** $W_cr = 2,120.6$ kN

> [!question]- Part 2. Find the required rod diameter by Euler's formula ($d_E$) and by Rankine's formula ($d_R$) in mm.
> **Hint**
>
> With $L = l/2 = 1,800\text{ mm}$ and $I = \frac{\pi}{64}d^4$, solve $W_{cr} = \frac{\pi^2 E I}{L^2}$ for $d_E$, and solve $d^4 - \frac{4 W_{cr}}{\pi\sigma_c}d^2 - \frac{64 W_{cr} L^2}{\pi\sigma_c (1/a)} = 0$ for $d_R$.
>
> **Work**
>
> Euler: $d_E = 91.8\text{ mm}$. Rankine: $d^4 - 8,437.5d^2 - 58,320,000 = 0 \implies d_R = 113.8\text{ mm}$.
>
> **Answer:** $d_E = 91.76$ mm; $d_R = 113.8$ mm

### CS1P4

A hollow steel valve push rod of length 320 mm has outer diameter $D = 1.35\,d$ and seats on spherical bearings (both ends hinged). It carries an axial load of 1000 N with $\text{F.S.} = 3.0$ and $E = 210\text{ GPa}$.

> [!question]- Part 1. Find the required inner diameter $d$ and outer diameter $D$ in mm using Euler's formula.
> **Hint**
>
> With $L = l$, $W_{cr} = \text{F.S.}\times W$, and $I = \frac{\pi}{64}[(1.35)^4 - 1]d^4$, solve $W_{cr} = \pi^2 E I / L^2$ for $d$.
>
> **Work**
>
> $W_{cr} = 3,000\text{ N}$, $I = 0.1140\,d^4$; $d = 6.01\text{ mm}$ and $D = 1.35(6.01) = 8.11\text{ mm}$.
>
> **Answer:** $d = 6.005$ mm; $D = 8.107$ mm

### CS1P5

A solid circular ductile steel column of diameter 64 mm and length 800 mm is hinged at both ends ($\sigma_y = 280\text{ MPa}$, $E = 210\text{ GPa}$, design factor $N = 2.0$).

> [!question]- Part 1. Find the slenderness ratio $L/k$ and the Johnson-Euler transition slenderness ratio $(L/k)_{\text{trans}}$.
> **Hint**
>
> For a solid circle $k = d/4$, $L = l$, and $(L/k)_{\text{trans}} = \sqrt{2\pi^2 E / \sigma_y}$.
>
> **Work**
>
> $k = 16.00\text{ mm}$, $L/k = 800/16.00 = 50.0$, and $(L/k)_{\text{trans}} = \sqrt{\frac{2\pi^2(210\times 10^3)}{ 280 }} = 121.7$. Since $L/k < (L/k)_{\text{trans}}$, Johnson's parabolic formula governs.
>
> **Answer:** $L/k = 50.00$; $(L/k)_trans = 121.7$

> [!question]- Part 2. Find the critical load $W_{cr}$ and safe load $W_{\text{safe}}$ in kN using J.B. Johnson's parabolic formula.
> **Hint**
>
> $W_{cr} = A\sigma_y\left[1 - \frac{\sigma_y(L/k)^2}{4\pi^2 E}\right]$ and $W_{\text{safe}} = W_{cr}/N$.
>
> **Work**
>
> $A = 3,217.0\text{ mm}^2$; $W_{cr} = 824.7\text{ kN}$; $W_{\text{safe}} = 824.7/2.0 = 412.4\text{ kN}$.
>
> **Answer:** $W_cr = 824.7$ kN; $W_safe = 412.4$ kN

### CS1P6

A solid circular steel column of diameter 90 mm and length 1600 mm is hinged at both ends ($E = 200\text{ GPa}$). It carries an axial compressive load of 130 kN applied at an eccentricity $e = 14\text{ mm}$ from the centroidal axis.

> [!question]- Part 1. Find the secant angle argument $\theta = \frac{L}{2k}\sqrt{\frac{W}{EA}}$ in radians.
> **Hint**
>
> Use $k = d/4$, $A = \frac{\pi}{4}d^2$, $W$ in N, and $E$ in MPa ($E\times 10^3$). Keep $\theta$ in radians.
>
> **Work**
>
> $A = 6,361.7\text{ mm}^2$, $k = 22.50\text{ mm}$; $\theta = \frac{ 1600 }{2(22.50)}\sqrt{\frac{ 130,000 }{(200\times 10^3)(6,361.7)}} = 0.3594\text{ rad}$.
>
> **Answer:** $theta = 0.3594$ rad

> [!question]- Part 2. Find the maximum compressive stress $\sigma_{\max}$ in MPa using the secant formula.
> **Hint**
>
> $\sigma_{\max} = \frac{W}{A}\left[1 + \frac{e y_c}{k^2}\sec(\theta)\right]$ with $y_c = d/2$ and $\sec(\theta) = 1/\cos(\theta)$ in radians.
>
> **Work**
>
> $\frac{e y_c}{k^2} = 1.244$; $\sigma_{\max} = \frac{ 130,000 }{ 6,361.7 }\left[1 + 1.244\sec(0.3594)\right] = 47.6\text{ MPa}$.
>
> **Answer:** $sigma_max = 47.60$ MPa

### CS1P7

A petrol-engine forged I-section connecting rod ($B = 4t$, $H = 5t$, $A = 11t^2$, $I_{xx} = \frac{419}{12}t^4$) has length 280 mm and serves a 90 mm diameter piston with maximum gas pressure 2.5 MPa. Size the section for buckling in the plane of motion (hinged ends, $L = l$) using Rankine's formula ($\sigma_c = 320\text{ MPa}$, $a = 1/7500$, $\text{F.S.} = 5$).

> [!question]- Part 1. Find the design buckling load $W_{cr}$ in kN.
> **Hint**
>
> $F_L = \frac{\pi}{4} D^2 p$ and $W_{cr} = \text{F.S.} \times F_L$.
>
> **Work**
>
> $F_L = \frac{\pi}{4}(90)^2(2.5) = 15,904\text{ N}$; $W_{cr} = 5(15,904) = 79.52\text{ kN}$.
>
> **Answer:** $W_cr = 79.52$ kN

> [!question]- Part 2. Find the required web/flange thickness $t$ and overall section height $H = 5t$ in mm.
> **Hint**
>
> $k_{xx}^2 = \frac{419/12}{11}t^2 = 3.174\,t^2$. Substitute into Rankine's formula to obtain a quadratic in $t^2$.
>
> **Work**
>
> $t^4 - 22.59t^2 - 74.4 = 0 \implies t = 5.05\text{ mm}$, $H = 5t = 25.25\text{ mm}$.
>
> **Answer:** $t = 5.051$ mm; $H = 25.25$ mm


## Terms

> [!question]- CS1T1. Strut vs. column
> A strut is any machine or structural member under axial compression (horizontal, inclined, or vertical). A vertical strut is called a column, pillar, or stanchion.

> [!question]- CS1T2. Crushing failure vs. buckling (elastic instability)
> Short, stocky members ($l/d < 8$) fail by crushing when direct compressive stress reaches $\sigma_c$. Long, slender members ($l/d > 30$) fail by lateral deflection (buckling) at a load below the crushing load.

> [!question]- CS1T3. Crippling (critical or buckling) load $W_{cr}$
> The axial compressive load at which a slender column just begins to deflect laterally and lose elastic stability.

> [!question]- CS1T4. End-fixity coefficient $C$
> A dimensionless factor in Euler's formula that accounts for end restraint: $1$ (both hinged), $4$ (both fixed), $2$ (one fixed, one hinged), and $0.25$ (one fixed, one free).

> [!question]- CS1T5. Equivalent (effective) length $L$ (or $L_e = K l$)
> The length of an equivalent both-ends-hinged column that has the same crippling load as the actual column ($L = l/\sqrt{C} = K l$).

> [!question]- CS1T6. Slenderness ratio $L/k$
> The ratio of a column's equivalent length $L$ to its least radius of gyration $k$. Higher slenderness ratio means greater tendency to buckle.

> [!question]- CS1T7. Least radius of gyration $k_{\min}$
> The radius of gyration $k_{\min} = \sqrt{I_{\min}/A}$ about the principal axis with the smallest moment of inertia, which governs the buckling plane when end conditions are identical.

> [!question]- CS1T8. Rankine's constant $a$
> The material constant $a = \sigma_c / (\pi^2 E)$ in the Rankine-Gordon denominator $1 + a(L/k)^2$ that blends crushing and Euler buckling.

> [!question]- CS1T9. Eccentricity ratio $e y_c / k^2$
> A dimensionless measure of load offset in the secant formula, where $e$ is load eccentricity, $y_c$ is distance from the centroidal axis to the extreme compression fiber, and $k$ is radius of gyration.

> [!question]- CS1T10. Kern limit $e_{\max}$
> The maximum eccentricity at which an axial compressive load can act on a short column without producing tensile stress on the opposite face ($e_{\max} = (D^2 + d^2)/(8D)$ for a hollow circle).


## Theory check

> [!question]- CS1C1. About which axis does an axially loaded column buckle?
> Always about the axis of least moment of inertia $I_{\min}$ (least radius of gyration $k_{\min}$), unless end restraints differ between the two planes (as in a connecting rod).

> [!question]- CS1C2. Why is Euler's formula unsafe for short columns, and what is Khurmi's mild-steel slenderness limit?
> Euler's formula neglects direct compressive stress $W/A$, so at small $L/k$ its predicted $\sigma_{cr}$ exceeds the material's crushing or yield strength. For mild steel ($\sigma_c = 330\text{ MPa}$, $E = 210\text{ GPa}$), Khurmi sets the limit at $L/k \ge 80$.

> [!question]- CS1C3. In board MCQs, what slenderness ratio defines a short column, and which formulas apply to cast-iron columns vs. both short and long columns?
> A column with $L/k < 32$ is classified as a short column. The straight-line formula is applied to cast-iron columns, while the Rankine-Gordon formula applies to both short and long columns.

> [!question]- CS1C4. Why are hollow sections preferred over solid sections for eccentrically loaded struts?
> For the same cross-sectional area, a hollow section places material farther from the neutral axis, giving a larger moment of inertia $I$ and radius of gyration $k$ to resist bending and buckling.

> [!question]- CS1C5. Why must you omit the end-fixity coefficient $C$ from the denominator of J.B. Johnson's parabolic formula when using effective length $L_e = Kl$?
> Because the end condition is already built into $L_e = Kl = l/\sqrt{C}$. Keeping $C$ in the denominator would double-count the end restraint.

> [!question]- CS1C6. Why can you not simply divide the yield load by $N$ outside the secant formula when sizing an eccentric column?
> The secant formula is nonlinear in $W$ because $W$ appears inside $\sec\left(\frac{L}{2k}\sqrt{\frac{W}{EA}}\right)$. You must substitute $W = N F_{\text{allow}}$ directly inside the secant term when setting $\sigma_{\max} = \sigma_y$.

> [!question]- CS1C7. What are the end conditions of a connecting rod in its two buckling planes, and why is $I_{xx}/I_{yy}$ kept around $3.2$ (between $3$ and $3.5$)?
> It is hinged in the plane of motion (about X-X, $L = l$) and fixed perpendicular to it (about Y-Y, $L = l/2$). Equal buckling strength requires $I_{xx} = 4 I_{yy}$, so keeping $I_{xx}/I_{yy} \approx 3.2 < 4$ ensures buckling governs about X-X and the Y-Y plane is automatically safe.

> [!question]- CS1C8. How do Khurmi and US/Faires conventions differ for a one-end-fixed, one-end-hinged column?
> Khurmi uses $C = 2$, giving $L = l/\sqrt{2} \approx 0.707\,l$. US/Faires structural codes use $K = 0.7$ (theoretical) or $K = 0.8$ (recommended design value).
