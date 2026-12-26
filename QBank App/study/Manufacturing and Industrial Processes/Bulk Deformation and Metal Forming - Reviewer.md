---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Forming, forging & other processes"
drill: mfg-bulk-deformation-and-metal-forming
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - bulk-deformation
  - rolling
  - forging
  - extrusion
  - wire-drawing
  - reviewer
---

# Bulk Deformation and Metal Forming - Reviewer

> [!abstract] What this lesson asks for
> - Classify cold, warm, and hot working using absolute $T/T_m$ and recrystallization temperature $T_R$.
> - Compute true strain ($\epsilon$), instantaneous flow stress ($Y_f$), average flow stress ($\bar{Y}_f$), and ideal plastic work ($u$).
> - Check flat-rolling bite ($d \le d_{\max}$) and solve contact length ($L$), force ($F$), torque ($T$), and power ($P$).
> - Solve open-die upsetting force ($F=K_f Y_f A_f$), distinguish forging dies, presses vs. hammers, and name secondary forging operations.
> - Solve extrusion pressure and force under both the board $K_e$ model and Groover's Johnson model, and distinguish extrusion types and defects.
> - Solve wire-drawing reduction ($r$), Schey drawing stress ($\sigma_d$), yield safety, force ($F$), power ($P$), and the $63.2\%$ ideal limit.

Full treatment, derivations, and every worked step: [[Bulk Deformation and Metal Forming]].

## 1. Terms

- **Bulk deformation:** Plastic metalworking on low surface-area-to-volume stock (billets, bars, slabs, rods) producing large area or thickness changes via rolling, forging, extrusion, or drawing.
- **Working temperature regimes:** Classified against absolute melting temperature $T_m$ (K or $^\circ\text{R}$) and recrystallization temperature $T_R \approx 0.4,T_m$ ($0.3,T_m$ pure metals; $0.4$ to $0.5,T_m$ alloys). **Cold working** ($T<0.3,T_m$) strain-hardens metal for tight tolerances, smooth finish, zero scale, elongated grains, and high forces. **Warm working** ($0.3,T_m \le T<0.5,T_m$) lowers force with light scale. **Hot working** ($T>0.5,T_m$, above $T_R$) triggers dynamic recrystallization, cancelling strain hardening, refining cast dendrites into fine equiaxed grains, welding porosity shut, and enabling large reductions at low force, with mill scale and looser tolerances. Philippine ME boards split hot ($>T_R$) vs. cold ($<T_R$).

![[d4b-3-working-regimes.png|420]]
*Homologous temperature scale ($T/T_m$) for cold, warm, and hot working bands. Groover, Ch. 18; Kalpakjian & Schmid, Ch. 13.*

- **Friction and lubrication:** Coulomb shear ($\tau_f=\mu p$) transitions to sticking friction ($\tau_f=k$, where $k=Y_f/2$ Tresca or $Y_f/\sqrt{3}$ von Mises) when $\mu p \ge k$. Low friction helps forging, extrusion, and drawing; entry friction is required in flat rolling to pull stock into the bite. Cold lubricants: oils, soaps, zinc-phosphate coatings. Hot lubricants: graphite, $\text{MoS}_2$, molten glass (Ugine-Sejournet steel extrusion).
- **Primary rolled shapes:** **Bloom** (square, $>150\times150\ \text{mm}$, for beams/rails), **billet** (square, $40$ to $150\ \text{mm}$, for bars/forging stock), **slab** (width $\ge2\times$ thickness, rolled into **plate** $>6\ \text{mm}$ or **sheet/strip** $\le6\ \text{mm}$). Hot-rolled strip is **pickled** in HCl or $\text{H}_2\text{SO}_4$ to remove scale before cold rolling.
- **Roll stands and specialty rolling:** **2-high** (simple/reversing; roll **crowning** counters bending), **3-high** (elevating tables reverse pass direction), **4-high** (small work rolls cut $L$ and $F$; large backup rolls stop bending), **cluster/Sendzimir** (tiny work rolls in backup pyramids for thin hard foil), **tandem** (series of 4-high stands holding $t_i v_i$ constant). Specialty: **shape rolling** (grooved rolls for beams), **ring rolling** (seamless bearing races/flanges), **thread rolling** (chipless cold threads with compressive residual stress and higher fatigue strength than cut threads), **Mannesmann roll piercing** (skewed barrel rolls plus mandrel for seamless tubing).
- **Forging dies and machines:** **Open-die** compresses stock between flat dies; friction restricts ends and causes **barreling**. **Impression-die (closed-die)** squeezes excess metal into a thin **flash** inside a gutter; flash cools fast to build cavity back-pressure (needs $3^\circ$ to $10^\circ$ draft and generous fillets against cold shuts). **Flashless** traps the billet ($\pm1\%$ volume control). **Hammers** (gravity, power drop, counterblow) are energy-limited with high impact speed; **presses** (mechanical, hydraulic, screw) are force/stroke-limited for deeper penetration and less shock.

![[d4b-3-forging-dies.png|420]]
*Open-die barreling, impression-die flash gutter, and flashless forging. Groover, Ch. 19; Kalpakjian & Schmid, Ch. 14.*

### Secondary forging operations

| Operation | Mechanism | Board cue / application |
| :---- | :---- | :---- |
| **Heading (upsetting)** | Cold-gathers unsupported rod end ($L_0 \le 3D_0$) | Bolt heads, rivets, nails, valve stems |
| **Drawing out (cogging)** | Repeated blows along rotating stock | Lengthens stock while reducing area |
| **Fullering / Edging** | Fullering (convex): thins; Edging (concave): gathers | Preforming blanks before impression dies |
| **Swaging** | Rotating radial dies deliver rapid blows | Pointing rods, tapering tubes, fittings |
| **Coining / Sizing** | Coining: cold $5$ to $6,Y_f$ embossing; Sizing: light pass | Coins/medallions; close final tolerance |
| **Trimming / Hubbing** | Trimming: shears flash; Hubbing: punch sinks cavity | Flash removal; mold/die making |

- **Extrusion types and defects:** **Direct (forward)** slides the billet along the container wall (high breakthrough pressure falling with $L$, then spikes at the **butt**; hollows use a mandrel or aluminum **spider/porthole die**). **Indirect (backward)** pushes a hollow ram/die into a stationary billet (no wall friction; $25\%$ to $30\%$ lower, flat pressure). **Hydrostatic** uses pressurized fluid (zero wall friction; forms brittle alloys). **Impact** cold-forms soft slugs (Al, Pb, Sn, Zn, Cu) into tubes/cans. Defects: **centerburst** (internal chevrons from centerline tension), **piping** (oxides drawn inward near stroke end), **surface cracking** (hot shortness from excess speed/heat).

![[d4b-3-extrusion-types.png|420]]
*Direct, indirect, and hydrostatic extrusion with ram pressure vs. stroke curves. Groover, Ch. 19; Kalpakjian & Schmid, Ch. 15.*

- **Wire, rod, and tube drawing:** Pulls pointed stock in tension through a conical carbide/diamond die (**draw bench** for bars $>10\ \text{mm}$; multi-die **capstans/bull blocks** for wire). Tube drawing uses **tube sinking** (no mandrel), **fixed plug**, **floating plug** (coiled tube), or **moving mandrel** (highest wall reduction).

## 2. Formulas

### Flow stress and work

![[d4b-3-flow-stress-curve.png|420]]
*Instantaneous $Y_f$ vs. average $\bar{Y}_f$ flow stress and ideal work area $u=\bar{Y}_f\epsilon$. Groover, Ch. 18.*

$$T_R \approx 0.4,T_m\ (\text{K or }^\circ\text{R}),\qquad \epsilon=\ln!\left(\frac{h_0}{h_f}\right)=\ln!\left(\frac{A_0}{A_f}\right)$$

$$Y_f=K\epsilon^n,\qquad \bar{Y}_f=\frac{K\epsilon^n}{1+n}=\frac{Y_f}{1+n},\qquad u=\bar{Y}_f\epsilon,\qquad Y_{f,\text{hot}}=C\dot{\epsilon}^m$$

- Units: $K,Y_f,\bar{Y}_f$ in MPa (psi); $u$ in $\text{MJ/m}^3$ when $\bar{Y}_f$ is in MPa; $C$ in $\text{MPa}\cdot\text{s}^m$; $\dot{\epsilon}$ in $\text{s}^{-1}$.

### Flat rolling

![[d4b-3-flat-rolling.png|420]]
*Flat rolling contact zone: $t_0,t_f,d,\alpha,L$, and neutral point. Groover, Ch. 19.*

$$d=t_0-t_f,\qquad r=\frac{d}{t_0},\qquad d_{\max}=\mu^2 R,\qquad L\approx\sqrt{R,d},\qquad \cos\alpha=1-\frac{d}{2R}$$

$$t_0 v_0=t_f v_f,\qquad s=\frac{v_f-v_r}{v_r},\qquad F=\bar{Y}_f w L,\qquad T=0.5FL\ (\text{per roll}),\qquad P=2\pi NFL\ (\text{both rolls})$$

- Units: $F$ in N ($\text{MPa}\times\text{mm}^2$); $T$ in $\text{N}\cdot\text{m}$ ($L$ in m); $N$ in rev/s for $P$ in W (divide rpm by $60$). US hp ($N$ rpm, $F$ lbf, $L$ ft): $\text{hp}=2\pi NFL/33{,}000$.
- Slab-friction variant (Kalpakjian, only if asked): $F\approx\bar{Y}_f wL[1+\mu L/(2\bar{t})]$, $\bar{t}=(t_0+t_f)/2$.

### Forging

$$V=\frac{\pi}{4}D_0^2 h_0=A_f h_f,\qquad F=K_f Y_f A_f,\qquad K_f=1+\frac{0.4\mu D_f}{h_f}\ (\text{open-die})$$

- Open-die peak force uses **instantaneous** $Y_f$ at $h_f$. Impression-die $K_f$: $3$ to $5$ (simple, no flash), $5$ to $8$ (simple, flash), $8$ to $12$ (complex, flash); $A$ includes flash land.

### Extrusion

$$r_x=\frac{A_0}{A_f}=\left(\frac{D_0}{D_f}\right)^2,\qquad \epsilon=\ln r_x$$

- **Board hot ($K_e$ given):** $p=K_e\ln r_x$, $F=pA_0$.
- **Johnson cold/warm ($K,n,a,b,L$ given):** $\epsilon_x=a+b\ln r_x$ ($a\approx0.8$, $b\approx1.2$ to $1.5$), $p_{\text{ind}}=\bar{Y}_f\epsilon_x$, $p_{\text{dir}}=\bar{Y}_f(\epsilon_x+2L/D_0)$, $F=pA_0$.

### Wire and rod drawing

![[d4b-3-wire-drawing.png|420]]
*Wire-drawing die half-angle $\alpha$, contact length $L_c$, and $\sigma_d$ vs. $\alpha$ optimum. Groover, Ch. 19; Kalpakjian & Schmid, Ch. 15.*

$$r=1-\frac{A_f}{A_0},\qquad \epsilon=\ln!\left(\frac{A_0}{A_f}\right)=\ln!\left(\frac{1}{1-r}\right),\qquad \sigma_d=\bar{Y}_f!\left(1+\frac{\mu}{\tan\alpha}\right)\phi\epsilon$$

$$\phi=\max!\left(1,;0.88+0.12\frac{D}{L_c}\right),\quad D=\frac{D_0+D_f}{2},\quad L_c=\frac{D_0-D_f}{2\sin\alpha},\quad F=\sigma_d A_f,\quad P=Fv_f$$

- Safe draw: $\sigma_d<Y_f$. Ideal frictionless limit: $r_{\max}=1-e^{-1}=63.2\%$. Optimal half-angle: $\alpha=6^\circ$ to $15^\circ$.

## 3. Worked answers

**1. Cold-working flow stress and ideal work** Given: Cu cylinder, $h_0=60\ \text{mm}$, $h_f=38\ \text{mm}$, $K=315\ \text{MPa}$, $n=0.54$. $\epsilon=\ln(60/38)=\boxed{0.457}$; $\%\text{CW}=(60-38)/60\times100=\boxed{36.7\%}$ $Y_f=(315\ \text{MPa})(0.4568)^{0.54}=\boxed{206.3\ \text{MPa}}$ $\bar{Y}_f=206.32\ \text{MPa}/1.54=\boxed{134.0\ \text{MPa}}$ $u=(133.97\ \text{MPa})(0.4568)=\boxed{61.2\ \text{MJ/m}^3}$

**2. Flat rolling draft, force, torque, and power** Given: steel strip $w=300\ \text{mm}$, $t_0=25\ \text{mm}$, $t_f=21\ \text{mm}$, $D=500\ \text{mm}$ ($R=250\ \text{mm}$), $N=30\ \text{rpm}$, $\mu=0.14$, $K=530\ \text{MPa}$, $n=0.26$. $d=25-21=4.00\ \text{mm}$; $d_{\max}=(0.14)^2(250\ \text{mm})=4.90\ \text{mm}\ge4.00\ \text{mm}$ ($\boxed{\text{feasible}}$) $L=\sqrt{(250\ \text{mm})(4.00\ \text{mm})}=\boxed{31.62\ \text{mm}}=0.03162\ \text{m}$; $\alpha=\arccos[1-4/(500)]=7.25^\circ$ $\epsilon=\ln(25/21)=0.1744$; $\bar{Y}_f=(530\ \text{MPa})(0.1744)^{0.26}/1.26=267.10\ \text{MPa}$ $F=(267.10\ \text{N/mm}^2)(300\ \text{mm})(31.623\ \text{mm})=2{,}533{,}953\ \text{N}=\boxed{2534\ \text{kN}}$ $T=0.5(2{,}533{,}953\ \text{N})(0.031623\ \text{m})=\boxed{40.1\ \text{kN}\cdot\text{m}\ \text{per roll}}$ $P=2\pi(30/60\ \text{rev/s})(2{,}533{,}953\ \text{N})(0.031623\ \text{m})=\boxed{251.7\ \text{kW}}$ $P_{\text{hp}}=251.74\ \text{kW}/(0.7457\ \text{kW/hp})=\boxed{337.6\ \text{hp}}$

**3. Open-die upsetting force with friction** Given: steel billet $D_0=50\ \text{mm}$, $h_0=75\ \text{mm}$, $h_f=36\ \text{mm}$, $K=600\ \text{MPa}$, $n=0.22$, $\mu=0.15$. $V=(\pi/4)(50\ \text{mm})^2(75\ \text{mm})=147{,}262.2\ \text{mm}^3$ $A_f=147{,}262.2/36=4090.6\ \text{mm}^2$; $D_f=\sqrt{4(4090.6)/\pi}=\boxed{72.2\ \text{mm}}$ $\epsilon=\ln(75/36)=0.7340$; $Y_f=(600\ \text{MPa})(0.7340)^{0.22}=560.53\ \text{MPa}$ $K_f=1+0.4(0.15)(72.17\ \text{mm})/(36\ \text{mm})=1.1203$ $F=(1.1203)(560.53\ \text{N/mm}^2)(4090.6\ \text{mm}^2)=\boxed{2569\ \text{kN}\ (2.57\ \text{MN})}$

**4A. Hot extrusion via extrusion constant $K_e$** Given: 70-30 brass, $D_0=125\ \text{mm}$, $D_f=50\ \text{mm}$, $K_e=240\ \text{MPa}$. $A_0=(\pi/4)(125\ \text{mm})^2=12{,}271.8\ \text{mm}^2$; $r_x=(125/50)^2=\boxed{6.25}$ $p=(240\ \text{MPa})\ln(6.25)=\boxed{439.8\ \text{MPa}}$ $F=(439.82\ \text{N/mm}^2)(12{,}271.8\ \text{mm}^2)=\boxed{5.40\ \text{MN}}$

**4B. Cold extrusion via Johnson model (direct vs. indirect)** Given: 1100 Al, $K=180\ \text{MPa}$, $n=0.20$, $D_0=75\ \text{mm}$, $L=150\ \text{mm}$, $D_f=25\ \text{mm}$, $a=0.8$, $b=1.5$. $r_x=(75/25)^2=9.00$; $\epsilon=\ln(9.00)=2.1972$; $\bar{Y}_f=(180\ \text{MPa})(2.1972)^{0.20}/1.20=175.58\ \text{MPa}$ $\epsilon_x=0.8+1.5(2.1972)=4.0958$; $A_0=(\pi/4)(75\ \text{mm})^2=4417.9\ \text{mm}^2$; $2L/D_0=4.00$ $p_{\text{dir}}=(175.58\ \text{MPa})(4.0958+4.00)=\boxed{1421\ \text{MPa}}$; $F_{\text{dir}}=(1421.44\ \text{N/mm}^2)(4417.9\ \text{mm}^2)=\boxed{6.28\ \text{MN}}$ $p_{\text{ind}}=(175.58\ \text{MPa})(4.0958)=\boxed{719\ \text{MPa}}$; $F_{\text{ind}}=(719.13\ \text{N/mm}^2)(4417.9\ \text{mm}^2)=\boxed{3.18\ \text{MN}}$

**5. Wire drawing stress, force, power, and yield check** Given: steel wire $D_0=4.0\ \text{mm}$, $D_f=3.2\ \text{mm}$, $\alpha=8^\circ$, $v_f=2.5\ \text{m/s}$, $\mu=0.08$, $K=500\ \text{MPa}$, $n=0.25$. $A_0=12.566\ \text{mm}^2$; $A_f=8.042\ \text{mm}^2$; $r=(12.566-8.042)/12.566=\boxed{36.0\%}$; $\epsilon=\ln(12.566/8.042)=0.4463$ $Y_f=(500\ \text{MPa})(0.4463)^{0.25}=408.67\ \text{MPa}$; $\bar{Y}_f=408.67/1.25=326.94\ \text{MPa}$ $D=3.60\ \text{mm}$; $L_c=(4.0-3.2)/(2\sin8^\circ)=2.874\ \text{mm}$; $\phi=0.88+0.12(3.60/2.874)=1.0303$ $\sigma_d=(326.94\ \text{MPa})(1+0.08/\tan8^\circ)(1.0303)(0.4463)=\boxed{235.9\ \text{MPa}}<Y_f=408.7\ \text{MPa}$ (safe) $F=(235.90\ \text{N/mm}^2)(8.0425\ \text{mm}^2)=\boxed{1.90\ \text{kN}}$ $P=(1897.2\ \text{N})(2.5\ \text{m/s})=\boxed{4.74\ \text{kW}}$

## 4. Traps

1. **Celsius in homologous temperature:** Always convert $T$ and $T_m$ to **K** (or $^\circ\text{R}$) before computing $T_R\approx0.4,T_m$. Lead ($600\ \text{K}$) hot-works at room temperature; tungsten ($3695\ \text{K}$) cold-works at $1000\ ^\circ\text{C}$.
2. **Instantaneous $Y_f$ vs. average $\bar{Y}_f$:** Rolling, extrusion, and drawing use $\bar{Y}_f$; peak open-die forging at $h_f$ uses instantaneous $Y_f$.
3. **Roll diameter vs. radius:** $d_{\max}=\mu^2 R$ and $L=\sqrt{Rd}$ both take **radius $R=D/2$**, never diameter $D$.
4. **Doubling rolling power:** $P=2\pi NFL$ already includes **both** rolls ($2\times0.5FL=FL$); never double it again.
5. **RPM vs. rev/s:** Divide rpm by $60$ in SI ($P=2\pi(N/60)FL$ in W), or divide by $33{,}000$ in US units ($L$ in ft) for hp.
6. **Friction in flat rolling:** Friction is harmful in forging, extrusion, and drawing, but **essential** at entry in flat rolling.
7. **Extrusion area vs. drawing area:** Extrusion pushes on **billet area $A_0$** ($F=pA_0$); drawing pulls on **exit area $A_f$** ($F=\sigma_d A_f$).
8. **Two extrusion models:** Use $p=K_e\ln(A_0/A_f)$ when $K_e$ is given; use Johnson's $\bar{Y}_f(a+b\ln r_x+2L/D_0)$ when $K,n,a,b,L$ are given.
9. **Extrusion ratio vs. reduction:** $r_x=A_0/A_f>1$, while rolling/drawing reduction $r=(A_0-A_f)/A_0<1$.
10. **Die half-angle:** $\alpha$ in wire drawing is the **half-angle**; halve an included cone angle first.
11. **Upsetting buckling rule:** Unsupported stock in heading/upsetting buckles whenever $L_0>3D_0$.
12. **Flash in impression-die forging:** Flash creates back-pressure to fill die cavities; projected area $A$ in $F=K_f Y_f A$ must include the flash land.
