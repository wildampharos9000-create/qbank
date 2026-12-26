---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Simple stress & strain"
drill: def-axial-loading
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - axial-loading
  - thermal-stress
  - statically-indeterminate
---

# Axial Loading - Reviewer

> [!abstract] What this lesson asks for
> - Internal axial force, stress, and elongation for prismatic, stepped, hanging (own-weight), conical, and tapered bars.
> - Minimum rod area or diameter under simultaneous stress and elongation limits.
> - Load sharing in parallel compound bars and nut-tightened rod-and-tube assemblies.
> - Support reactions, segment stresses, and displacements in fixed-fixed bars, rigid bars on rods, and gap problems.
> - Free thermal expansion, restrained thermal stress, rail-gap touch temperature, composite thermal stress, and shrink-fit tyre sizing.
> - Stress concentration factor $K_t$ on the net section, plus first-yield load, limit load, permanent set, and residual stress.

Full treatment, derivations, and worked steps: [[Axial Loading]].

## 1. Terms

- **Axial member:** A bar, rod, wire, hanger, bolt, or truss member loaded along its centroidal axis so each section carries one normal force $N$.
- **Saint-Venant's principle:** Local stress peaks near a concentrated load or pin smooth out to uniform stress $P/A$ within roughly one cross-sectional width from the load.
- **Sign convention:** Tensile force $N$, tensile stress $\sigma$, and elongation $\delta$ are positive; compression and shortening are negative.
- **Axial rigidity ($AE$) and stiffness ($k$):** $AE$ (in N) resists stretch per unit strain; $k=AE/L$ (in N/mm) is force per unit elongation.
- **Principle of superposition:** Total stress or displacement equals the algebraic sum of individual load effects, valid only for linear-elastic material and small deformations.
- **Compound (parallel) bar and modular ratio ($m$):** Side-by-side members tied by rigid end plates so $\delta_1=\delta_2$; $m=E_1/E_2=\sigma_1/\sigma_2$.
- **Statically indeterminate axial member:** A bar with more unknowns than equilibrium equations, solved by combining equilibrium, deformation compatibility, and force-deformation relations (force or displacement method).
- **Gap and lack of fit ($\Delta$):** A support clearance or fabrication length error; no force develops until free deformation closes $\Delta$.
- **Thermal stress:** Stress induced when free thermal strain $\varepsilon_T=\alpha\Delta T$ is wholly or partly prevented by supports or a bonded material with a different $\alpha$.
- **Stress concentration factor ($K_t$):** Ratio $\sigma_{\max}/\sigma_{\text{nom}}$ at a hole or fillet; applied to brittle materials and fatigue loads, neglected for ductile static loads due to local yielding.
- **Limit load ($P_p$), permanent set, and residual stress:** In an elastic-perfectly plastic indeterminate bar, $P_p$ yields all segments. Elastic unloading (slope $E$) leaves permanent deformation and self-equilibrating residual stress.

>
> [!tip] Quick fact Steel ($E=200\text{ GPa}$) at $100\text{ MPa}$ strains by $5\times10^{-4}$ ($0.5\text{ mm/m}$). Under full thermal restraint, steel develops about $2.3\text{ MPa/}^\circ\text{C}$ ($195\text{ psi/}^\circ\text{F}$).

## 2. Formulas

SI units: $P,N,R,F$ ($\text{N}$), $L,d,w,t,\delta,\Delta$ ($\text{mm}$), $A$ ($\text{mm}^2$), $E,\sigma,\tau$ ($\text{MPa}=\text{N/mm}^2$), $\alpha$ ($/^\circ\text{C}$), $\Delta T$ ($^\circ\text{C}$). US units: $\text{lb}$, $\text{in.}$, $\text{psi}$, $\alpha_{/^\circ\text{F}}=\alpha_{/^\circ\text{C}}/1.8$.

### Elastic deformation, varying load, and varying section

![[3.2-02-stepped-bar-axial-force.png|420]]
*Stepped bar fixed at A and its axial force diagram; $N$ steps at each external load and stays constant between loads.*

$$\sigma=\frac{N}{A},\qquad \delta=\frac{PL}{AE},\qquad \delta=\sum\frac{N_iL_i}{A_iE_i},\qquad \delta=\int_0^L\frac{N(x),dx}{A(x)E(x)}$$

- Hanging prismatic bar (end load $P$, own weight $W=\gamma AL$): $\delta=\dfrac{PL}{AE}+\dfrac{WL}{2AE}=\dfrac{PL}{AE}+\dfrac{\gamma L^2}{2E}$, $\sigma_{\max}=\dfrac{P+W}{A}$ at top.
- Cone hung from base (own weight): $\delta=\dfrac{\gamma L^2}{6E}$ (one third of prismatic).
- Tapered round rod ($d_1$ to $d_2$): $\delta=\dfrac{4PL}{\pi Ed_1d_2}$. Tapered flat bar ($b_1$ to $b_2$, thickness $t$): $\delta=\dfrac{PL}{Et(b_2-b_1)}\ln\dfrac{b_2}{b_1}$.
- Combined sizing: $A_{\min}=\max!\left(\dfrac{P}{\sigma_{\text{allow}}},\ \dfrac{PL}{E\delta_{\text{allow}}}\right)$, $d=\sqrt{\dfrac{4A_{\min}}{\pi}}$.

### Parallel bars and statically indeterminate members

![[3.2-04-compound-bar.png|420]]
*Parallel compound bar sharing axial load $P$ at equal elongation between rigid end plates.*

$$P_1=P\frac{A_1E_1}{A_1E_1+A_2E_2},\qquad \frac{\sigma_1}{E_1}=\frac{\sigma_2}{E_2},\qquad \delta=\frac{PL}{\sum A_iE_i}$$

![[3.2-05-indeterminate-bar.png|420]]
*Stepped bar fixed at both ends with load $P$ at C, showing axial force and displacement diagrams.*

- Force method: $\delta_{\text{load}}+\delta_{\text{redundant}}=\delta_{\text{support}}$.
- Displacement method (load $P$ at C): $k_i=A_iE_i/L_i$, $u_C=P/\sum k_i$, $F_i=k_iu_C$.
- Uniform fixed-fixed bar (segments $a,b$, $L=a+b$): $R_A=Pb/L$, $R_B=Pa/L$.

![[3.2-06-rigid-bar-two-rods.png|420]]
*Rigid bar pinned at A and hung from two rods; compatibility gives $\delta_2/\delta_1=x_2/x_1$.*

- Rigid bar pinned at A (rods at $x_1,x_2$): $\sum M_A=0$ and $\delta_1/x_1=\delta_2/x_2$.

### Thermal stress, composite bars, and shrink fit

$$\delta_T=\alpha\Delta TL,\qquad \delta=\frac{PL}{AE}+\alpha\Delta TL,\qquad \sigma_{\text{full}}=E\alpha\Delta T,\qquad F_{\text{full}}=AE\alpha\Delta T$$

- Gap $\Delta$ (if $\alpha\Delta TL>\Delta$): $\sigma=E(\alpha\Delta TL-\Delta)/L$; touch at $\Delta T_{\text{touch}}=\Delta/(\alpha L)$.
- Series bars between rigid walls: $P\sum\dfrac{L_i}{A_iE_i}=\sum\alpha_iL_i\Delta T-\Delta$.

![[3.2-08-composite-thermal.png|420]]
*Parallel composite assembly of copper bar inside a steel tube pinned at both ends (Khurmi Example 4.15).*

- Parallel composite under $\Delta T$: $P=\dfrac{(\alpha_1-\alpha_2)\Delta T}{\frac{1}{A_1E_1}+\frac{1}{A_2E_2}}$.
- Thin tyre (bore $d$) shrunk onto rigid wheel ($D>d$): $\sigma=E\dfrac{D-d}{d}$, $\Delta T_{\min}=\dfrac{D-d}{\alpha d}$.

### Stress concentration and elastoplastic action

$$K_t=\frac{\sigma_{\max}}{\sigma_{\text{nom}}},\qquad K_f=1+q(K_t-1),\qquad P_Y=\sigma_YA$$

- Central hole in plate ($w\times t$, net section): $\sigma_{\text{nom}}=\dfrac{P}{(w-d)t}$, $K_t=3.00-3.14\frac{d}{w}+3.667\left(\frac{d}{w}\right)^2-1.527\left(\frac{d}{w}\right)^3$.
- Permanent set and residual stress: $\varepsilon_p=\varepsilon_{\max}-\sigma_{\max}/E$, $\sigma_{\text{res}}=\sigma_{\text{loaded}}+\Delta\sigma_{\text{elastic unloading}}$.

## 3. Worked answers

### 1. Stepped bar stresses and end displacement

Given: Steel bar ABCD ($E=200\text{ GPa}$) fixed at A; AB ($500\text{ mm}$, $600\text{ mm}^2$), BC ($600\text{ mm}$, $400\text{ mm}^2$), CD ($400\text{ mm}$, $250\text{ mm}^2$); loads $60\text{ kN}$ right at B, $20\text{ kN}$ left at C, $30\text{ kN}$ right at D. Find stresses and $u_D$.

$N_{CD}=+30\text{ kN}$, $N_{BC}=30-20=+10\text{ kN}$, $N_{AB}=10+60=+70\text{ kN}$ $\sigma_{AB}=70,000/600=\boxed{116.7\text{ MPa}}$, $\sigma_{BC}=10,000/400=\boxed{25.0\text{ MPa}}$, $\sigma_{CD}=30,000/250=\boxed{120.0\text{ MPa}}$ $u_D=\dfrac{70,000(500)}{600(200,000)}+\dfrac{10,000(600)}{400(200,000)}+\dfrac{30,000(400)}{250(200,000)}=0.2917+0.0750+0.2400=\boxed{0.607\text{ mm}}$ (right)

### 2. Compound steel and copper bar (Khurmi Example 4.11)

Given: Parallel copper ($E_c=105\text{ GPa}$) and steel ($E_s=210\text{ GPa}$) bars, each $25\times12.5\text{ mm}$ and $L=3000\text{ mm}$, under $P=50\text{ kN}$ tension. Find $\delta$, $\sigma_c$, and $\sigma_s$.

$A_c=A_s=25(12.5)=312.5\text{ mm}^2$ $P_c=50\times\dfrac{105}{105+210}=16.67\text{ kN}$, $P_s=50-16.67=33.33\text{ kN}$ $\delta=\dfrac{16,667\text{ N}\times3000\text{ mm}}{312.5\text{ mm}^2\times105,000\text{ N/mm}^2}=\boxed{1.524\text{ mm}}$ $\sigma_c=\dfrac{16,667}{312.5}=\boxed{53.3\text{ MPa}}$, $\sigma_s=\dfrac{33,333}{312.5}=\boxed{106.7\text{ MPa}}$

### 3. Stepped bar fixed at both ends (displacement method)

Given: Steel bar ($E=200\text{ GPa}$) fixed at A and B; AC ($600\text{ mm}^2$, $300\text{ mm}$), CB ($400\text{ mm}^2$, $500\text{ mm}$); $P=100\text{ kN}$ at C toward B. Find $R_A$, $R_B$, stresses, and $u_C$.

$k_1=\dfrac{600(200,000)}{300}=400\text{ kN/mm}$, $k_2=\dfrac{400(200,000)}{500}=160\text{ kN/mm}$ $u_C=\dfrac{100\text{ kN}}{400+160\text{ kN/mm}}=\boxed{0.179\text{ mm}}$ (toward B) $R_A=400(0.1786)=\boxed{71.43\text{ kN}}$, $R_B=160(0.1786)=\boxed{28.57\text{ kN}}$ $\sigma_{AC}=+71,429/600=\boxed{119.0\text{ MPa (T)}}$, $\sigma_{CB}=-28,571/400=\boxed{71.4\text{ MPa (C)}}$

### 4. Rigid bar hung from steel and aluminum rods

Given: Rigid bar pinned at A; rod 1 (steel, $300\text{ mm}^2$, $2000\text{ mm}$, $200\text{ GPa}$) at $1.0\text{ m}$; rod 2 (aluminum, $500\text{ mm}^2$, $1500\text{ mm}$, $70\text{ GPa}$) at $2.5\text{ m}$; $60\text{ kN}$ down at $3.5\text{ m}$. Find $F_1$, $F_2$, stresses, and $R_A$.

$\sum M_A=0$: $1.0F_1+2.5F_2=3.5(60)=210\text{ kN}\cdot\text{m}$ $\delta_2=2.5\delta_1$: $\dfrac{F_2(1500)}{500(70,000)}=2.5\dfrac{F_1(2000)}{300(200,000)}\Rightarrow F_2=1.9444F_1$ $F_1(1.0+2.5\times1.9444)=210\Rightarrow F_1=\boxed{35.83\text{ kN}}$, $F_2=\boxed{69.67\text{ kN}}$ $\sigma_1=35,829/300=\boxed{119.4\text{ MPa}}$, $\sigma_2=69,668/500=\boxed{139.3\text{ MPa}}$ $R_A=60-35.83-69.67=-45.50\text{ kN}\Rightarrow\boxed{45.5\text{ kN downward}}$

### 5. Steel rails with expansion gap

Given: Rails $L=12,000\text{ mm}$ laid at $10^\circ\text{C}$ with $\Delta=4\text{ mm}$ gap; $\alpha=11.7\times10^{-6}/^\circ\text{C}$, $E=200\text{ GPa}$. Find stress at $55^\circ\text{C}$ and touch temperature.

$\delta_T=(11.7\times10^{-6})(55-10)(12,000\text{ mm})=6.318\text{ mm}>4\text{ mm}$ (gap closes) $\sigma=200,000\text{ N/mm}^2\times\dfrac{6.318-4.0}{12,000}=\boxed{38.6\text{ MPa (C)}}$ $\Delta T_{\text{touch}}=\dfrac{4}{(11.7\times10^{-6})(12,000)}=28.49^\circ\text{C}\Rightarrow T_{\text{touch}}=10+28.49=\boxed{38.5^\circ\text{C}}$

### 6. Copper bar in steel tube heated $50^\circ\text{C}$ (Khurmi Example 4.15)

Given: Copper bar ($50\text{ mm}$ dia., $E_c=105\text{ GPa}$, $\alpha_c=17\times10^{-6}/^\circ\text{C}$) inside steel tube ($75\text{ mm}$ OD, $50\text{ mm}$ ID, $E_s=210\text{ GPa}$, $\alpha_s=11.5\times10^{-6}/^\circ\text{C}$), fixed by $18\text{ mm}$ end pins; $\Delta T=+50^\circ\text{C}$. Find $\sigma_c$, $\sigma_s$, and $\tau_p$.

$A_c=\dfrac{\pi}{4}(50)^2=1963.5\text{ mm}^2$, $A_s=\dfrac{\pi}{4}(75^2-50^2)=2454.4\text{ mm}^2$ $P=\dfrac{(17-11.5)\times10^{-6}(50)}{\frac{1}{1963.5(105,000)}+\frac{1}{2454.4(210,000)}}=\dfrac{2.75\times10^{-4}}{6.7906\times10^{-9}}=40,497\text{ N}$ $\sigma_c=40,497/1963.5=\boxed{20.6\text{ MPa (C)}}$, $\sigma_s=40,497/2454.4=\boxed{16.5\text{ MPa (T)}}$ $\tau_p=\dfrac{40,497\text{ N}}{2\times\frac{\pi}{4}(18)^2\text{ mm}^2}=\boxed{79.6\text{ MPa}}$ (double shear)

## 4. Traps

1. **Own weight uses half the weight:** $\delta_W=WL/(2AE)$, not $WL/(AE)$; dropping the 2 doubles self-weight elongation.
2. **Strength and stiffness give two areas:** Compute both $A_\sigma=P/\sigma_{\text{allow}}$ and $A_\delta=PL/(E\delta_{\text{allow}})$, pick the larger, and round diameters up.
3. **Unit mixing in $\delta=PL/AE$:** Pair $\text{N}$, $\text{mm}$, $\text{mm}^2$, and $\text{MPa}$ for $\text{mm}$; mixing $\text{kN}$ with $\text{mm}^2$ and $\text{GPa}$ causes a $1000\times$ error.
4. **Steel $E$ varies by source:** Board problems use $200$, $207$, or $210\text{ GPa}$ ($29$ or $30\times10^6\text{ psi}$); Khurmi uses $210\text{ GPa}$. Use the given value.
5. **Parallel share follows $AE$, not $A$:** The stiffer material carries more stress in proportion to $E_1/E_2$.
6. **Rigid bar compatibility uses elongation, not force:** $\delta_2/\delta_1=x_2/x_1$; forces scale differently when $L$, $A$, or $E$ differ.
7. **Shorter segment carries the larger reaction:** In a uniform fixed-fixed bar, $R_A=Pb/L>R_B=Pa/L$ when $a<b$.
8. **Test thermal gaps first:** If $\alpha\Delta TL\le\Delta$, stress is zero. Check whether $\Delta$ belongs to one rail or is shared by two rails.[^1]
9. **Thermal stress is independent of $L$ and $A$:** Full-restraint stress is $E\alpha\Delta T$; wall force $AE\alpha\Delta T$ depends on $A$.
10. **Temperature units and $\Delta T$:** $\alpha_{/^\circ\text{F}}=\alpha_{/^\circ\text{C}}/1.8$, and $\Delta T$ is temperature change, not final temperature.
11. **Higher-$\alpha$ member enters compression on heating:** In a parallel composite heated freely, the larger-$\alpha$ bar is compressed and the smaller-$\alpha$ bar is stretched; cooling reverses both.
12. **Through-pins carry double shear:** A pin passing through bar and tube shears on two planes ($A_{\text{shear}}=2\times\frac{\pi}{4}d^2$).
13. **Khurmi rounding:** Khurmi Example 4.12 rounds area ratios ($9.43\text{ MPa}$ vs. exact $9.47\text{ MPa}$), and Example 4.14 rounds contractions to $0.12\text{ mm}$ each ($0.5\%$ to $1\%$ high).[^2]
14. **Net vs. gross section for $K_t$:** Peterson's central-hole curve uses $\sigma_{\text{nom}}=P/[(w-d)t]$ on the net section; confirm the chart basis.
15. **Superposition fails in plastic loading, not unloading:** Limit load exceeds $P_Y$ only in indeterminate bars; unloading is elastic (slope $E$) and superposes onto the plastic state to give residual stress.

[^1]: Board rail problems usually treat $\Delta$ as the clearance closed by one rail of length $L$; if two rails expand into one shared gap, sum both expansions.

[^2]: Khurmi and Gupta, Ch. 4, pp. 104-105 (Example 4.12) and pp. 107-109 (Example 4.14).
