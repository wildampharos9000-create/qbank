---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Gears"
drill: md2-spur-gears
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - gears
  - spur-gears
---

# Spur Gears - Reviewer

> [!abstract] What this lesson asks for
> - Classify gears by shaft axes, speed, gearing type, and tooth shape.
> - Define pitch circles, module, pitches, tooth depths, backlash, and the law of gearing.
> - Compare cycloidal and involute profiles, standard proportions, and interference limits.
> - Size teeth with the Lewis equation, Barth velocity factor, and weaker wheel check.
> - Verify designs against Buckingham dynamic, static endurance, and wear loads (SI and US board forms).
> - Identify the five tooth failure modes and size gear blanks, overhung shafts, hubs, arms, and rims.

Full treatment and derivations: [[Spur Gears]].

## 1. Terms

- **Pinion and gear:** Smaller wheel is the pinion; larger is the gear. External gears turn opposite; internal (annular) gears turn the same way; rack and pinion converts rotary to linear motion.
- **Classes by axes:** Parallel shafts use spur (straight teeth, zero axial thrust) or helical (inclined teeth; herringbone cancels end thrust). Intersecting shafts use bevels (equal $90^\circ$ bevels are mitres). Skew shafts use spiral or worm gears.
- **Velocity classes:** Low $<3\text{ m/s}$, medium $3\text{ to }15\text{ m/s}$, high $>15\text{ m/s}$.
- **Pitch circle and pressure angle ($\phi$):** Imaginary pure-rolling circle of diameter $D$; mating pitch circles touch at pitch point $P$. Pressure angle $\phi$ lies between the common normal at contact and common tangent at $P$ (standard $14\tfrac{1}{2}^\circ$, $20^\circ$, US $25^\circ$).
- **Module ($m$), circular pitch ($p_c$), diametral pitch ($p_d$):** $m=D/T$ (mm), $p_c=\pi D/T$, $p_d=T/D$ (teeth/in). Meshing gears share the same $m$ (or $p_c$, $p_d$).
- **Addendum ($a$), dedendum ($d$), clearance ($c$):** Radial heights above and below the pitch circle; $c=d-a$ prevents root jamming and holds oil. Working depth is $2a$; total depth is $a+d$.
- **Backlash:** Tooth space minus tooth thickness on the pitch circle; scales with $m$ for thermal expansion and oil film.
- **Law of gearing:** For constant velocity ratio, the common normal at contact must always pass through fixed pitch point $P$. Sliding velocity is zero at $P$ and peaks at approach and recess.
- **Involute vs. cycloidal:** Involute (from base circle $D_b=D\cos\phi$) keeps constant $\phi$, tolerates small centre-distance shifts without changing $V.R.$, and uses straight-sided racks, but can interfere on small pinions. Cycloidal (epicycloid face, hypocycloid flank) has wider flanks and zero interference, but $\phi$ varies and exact centre distance is required.
- **Interference and undercutting:** Tip contacts inside the base circle where no involute exists, scooping out the pinion root. Fixed by raising pinion teeth, using stub teeth, or raising $\phi$.
- **Five tooth failure modes:** Bending breakage at the root fillet (raise $m$ or $b$); pitting from cyclic Hertzian surface fatigue near the pitch line (raise BHN or $b$ so $W_w\ge W_D$); scoring from thermal oil-film breakdown and welding (cool oil, limit speed); abrasive wear from grit (filter oil, raise viscosity); corrosive wear from moisture or additives (anti-corrosive oil, seal housing).

![[15.12-05-gear-terms.webp|420]]
*Spur gear tooth circles, depths, pitches, and flanks. (Khurmi Fig. 28.6, p. 1025)*

> [!tip] Quick fact Minimum pinion teeth without interference: **12** ($14\tfrac{1}{2}^\circ$ composite), **32** ($14\tfrac{1}{2}^\circ$ full depth), **18** ($20^\circ$ full depth), **14** ($20^\circ$ stub). Allowable $\sigma_o$ (MPa): CI $56/70/105$; phosphor bronze $84$; cast steel $140/196$; forged carbon steel $126$ (case), $140\text{--}210$ (untreated), $210\text{--}245$ (HT); alloy steel $350$ (case), $455\text{--}472$ (HT).

## 2. Formulas

Units unless noted: forces in $\text{N}$, $m,b,D,L$ in $\text{mm}$ ($D$ in $\text{m}$ for SI $v$), stresses and $K$ in $\text{MPa}$, $v$ in $\text{m/s}$, $N$ in $\text{r.p.m.}$

### Geometry, proportions, and forces

![[15.12-14-gear-geometry-forces.webp|420]]
*Meshing gear circles, centre distance L, and tooth force triangle at P. (Khurmi pp. 1025-1031)*

$$m=\frac{D}{T}=\frac{25.4}{P_d},\qquad p_c=\pi m,\qquad p_c p_d=\pi,\qquad p_b=p_c\cos\phi,\qquad D_b=D\cos\phi$$

$$L=\frac{m(T_P+T_G)}{2}\ \text{(ext)},\qquad L=\frac{m(T_G-T_P)}{2}\ \text{(int)},\qquad V.R.=\frac{T_G}{T_P}=\frac{D_G}{D_P}=\frac{N_P}{N_G}$$

$$v=\frac{\pi DN}{60}\ \text{(SI)},\qquad W_T=\frac{P}{v}C_S=\frac{2T}{D},\qquad W_N=\frac{W_T}{\cos\phi},\qquad W_R=W_T\tan\phi=W_N\sin\phi$$

| Proportion | Full depth ($14\tfrac{1}{2}^\circ,20^\circ$) | $20^\circ$ stub | US full depth ($P_d$) |
| :---- | :---- | :---- | :---- |
| Addendum $a$ / Dedendum $d$ | $1m$ / $1.25m$ | $0.8m$ / $1m$ | $1/P_d$ / $1.25/P_d$ (min $1.157/P_d$) |
| Working / Total depth | $2m$ / $2.25m$ | $1.6m$ / $1.8m$ | $2/P_d$ / $2.25/P_d$ |
| Clearance $c$ / Thickness $t$ | $0.25m$ / $1.5708m$ | $0.2m$ / $1.5708m$ | $0.25/P_d$ / $\pi/(2P_d)$ |

- Full-depth outside and root diameters: $D_o=m(T+2)$, $D_r=m(T-2.5)$.
- US speed and tangential load: $v_m=\pi DN/12$ ($D$ in in, fpm), $F_t=33,000,\text{hp}/v_m$ (lb).

### Interference and minimum teeth

![[15.12-09-interference.webp|420]]
*Interference points M and N along the common base tangent. (Khurmi Fig. 28.11, p. 1033)*

$$T_P=\frac{2A_W}{G\left[\sqrt{1+\dfrac{1}{G}\left(\dfrac{1}{G}+2\right)\sin^2\phi}-1\right]}$$

- $G=T_G/T_P$; $A_W=1.0$ (full depth) or $0.8$ (stub). Round $T_P$ **up**; round standard $m\le D_P/T_P$ **down**.

### Lewis beam strength and Barth velocity factor

![[15.12-10-lewis-tooth.webp|420]]
*Lewis cantilever tooth model with inscribed parabola at section BC. (Khurmi Fig. 28.12, p. 1037)*

$$W_T=(\sigma_o C_v)b\pi m y\ \text{(SI)},\qquad F_s=\frac{\sigma b Y}{K_f P_d}\ \text{(US, }Y=\pi y\text{)}$$

- Form factor $y$: $0.124-0.684/T$ ($14\tfrac{1}{2}^\circ$); $0.154-0.912/T$ ($20^\circ$ full); $0.175-0.841/T$ ($20^\circ$ stub).
- Weaker wheel governs: compare $\sigma_{oP}y_P$ vs. $\sigma_{oG}y_G$ and size on the smaller product.
- Barth $C_v$ ($v$ in m/s): ordinary $\frac{3}{3+v}$ ($\le 12.5$); careful $\frac{4.5}{4.5+v}$ ($\le 12.5$); ground $\frac{6}{6+v}$ ($\le 20$); precision $\frac{0.75}{0.75+\sqrt{v}}$ ($\le 20$); non-metal $\frac{0.75}{1+v}+0.25$.
- Face width: $9.5m\text{--}12.5m$ (cut), $6.5m\text{--}9.5m$ (cast), $8/P_d<b<12.5/P_d$ (US). Enclosed $C_S$ (8 to 10 h/day): steady $1.00$, light $1.25$, medium $1.54$, heavy $1.80$ (divide by $0.65$ if open/grease-lubricated).

### Buckingham dynamic, static, and wear loads

![[15.12-16-buckingham-dynamic-wear.webp|420]]
*Barth velocity factor curves and Buckingham load hierarchy. (Khurmi pp. 1039-1052)*

$$W_D=W_T+\frac{21v(bC+W_T)}{21v+\sqrt{bC+W_T}},\qquad C=\frac{Ke}{\dfrac{1}{E_P}+\dfrac{1}{E_G}}$$

$$W_S=\sigma_e b\pi m y,\qquad W_w=D_P b Q K,\qquad Q=\frac{2V.R.}{V.R.\pm 1},\qquad K=\frac{\sigma_{es}^2\sin\phi}{1.4}\left(\frac{1}{E_P}+\frac{1}{E_G}\right)$$

- Use steady $W_T=P/v$ **without $C_S$** inside $W_D$. $K=0.107$ ($14\tfrac{1}{2}^\circ$), $0.111$ ($20^\circ$ full), $0.115$ ($20^\circ$ stub).
- Safety checks: $W_S\ge 1.25W_D$ (steady), $1.35W_D$ (pulsating), $1.5W_D$ (shock); wear $W_w\ge W_D$.
- Steel (MPa): $\sigma_o=\sigma_u/3$, $\sigma_e=1.75\text{ BHN}$, $\sigma_{es}=2.8\text{ BHN}-70$. CI ($160\text{ BHN}$): $\sigma_e=84\text{ MPa}$, $\sigma_{es}=630\text{ MPa}$.
- US dynamic load (Llovido): $<20\text{ hp}$ uses $\frac{600+v_m}{600}F_t$ (commercial), $\frac{1200+v_m}{1200}F_t$ (careful), $\frac{78+\sqrt{v_m}}{78}F_t$ (precision); $>20\text{ hp}$ uses $F_d=F_t+\frac{0.05v_m(bC+F_t)}{0.05v_m+\sqrt{bC+F_t}}$.

### Gear body, overhung shaft, arms, and rim

![[15.12-13-gear-loads.webp|420]]
*Resultant radial load on an overhung gear shaft. (Khurmi Fig. 28.16, p. 1058)*

$$W_G=0.00118T_G bm^2,\qquad W_R=\sqrt{W_N^2+W_G^2+2W_NW_G\cos\phi},\qquad T_e=\sqrt{M^2+T^2}=\frac{\pi}{16}\tau d^3$$

$$W_{S,\text{stall}}=\frac{W_T}{C_v},\qquad M_{\text{arm}}=\frac{W_{S,\text{stall}}D_G}{2n},\qquad Z=\frac{\pi}{64}a_1^3\ (a_1=2b_1),\qquad t_R=m\sqrt{\frac{T}{n}}\ge\frac{p_c}{2}$$

- Blanks: solid if $D_P\le 14.75m+60\text{ mm}$; webbed $\le 250\text{ mm}$ ($1.6m\text{--}1.9m$); spoked $>250\text{ mm}$ ($n=4/5$ up to $0.5\text{ m}$, $6$ for $0.5\text{--}1.5\text{ m}$, $8$ for $1.5\text{--}2.0\text{ m}$, $10$ above $2.0\text{ m}$).
- Hub: $1.8d$ (steel), $2d$ (CI); length $1.25d\ge b$. Rim arm axis: $a_2=a_1-D_G/32$.

## 3. Worked answers

### 1. Interference, module, width, and bearing load (Khurmi Ex. 28.1)

$G=10$, $L\approx 660\text{ mm}$, $P=500\text{ kW}$, $N_P=1800\text{ r.p.m.}$, $A_W=1$, $\phi=22.5^\circ$, $q=175\text{ N/mm}$.

- $T_{P,\min}=2(1)/\left(10\left[\sqrt{1+0.1(2.1)\sin^2 22.5^\circ}-1\right]\right)=13.11\implies 14\text{ teeth}$[^1]
- $5.5D_P=660\implies D_P=120\text{ mm}$; $m_{\max}=120/14=8.57\text{ mm}\implies\boxed{m=8\text{ mm}}$
- $T_P=120/8=\boxed{15\text{ teeth}}$, $T_G=10(15)=\boxed{150\text{ teeth}}$
- $T=60(500\times 10^3)/(2\pi\times 1800)=2652.6\text{ N}\cdot\text{m}$
- $W_T=2652.6/0.060=44,210\text{ N}$, $W_N=44,210/\cos 22.5^\circ=47,852\text{ N}$
- $b=47,852/175=\boxed{273.4\text{ mm}}$, $W_R=47,852\sin 22.5^\circ=\boxed{18.31\text{ kN}}$

### 2. Power capacity from Lewis equation (Khurmi Ex. 28.2)

Bronze pinion ($\sigma_{oP}=84\text{ MPa}$, $T_P=16$, $N_P=600\text{ r.p.m.}$), CI gear ($\sigma_{oG}=105\text{ MPa}$, $V.R.=4$), $20^\circ$ full depth, $m=8\text{ mm}$, $b=90\text{ mm}$, $C_v=3/(3+v)$.

- $D_P=128\text{ mm}=0.128\text{ m}$, $v=\pi(0.128)(600)/60=4.021\text{ m/s}$, $C_v=3/(3+4.021)=0.4273$
- $T_G=64$; $y_P=0.0970\implies\sigma_{oP}y_P=8.15\text{ MPa}$ (governs); $\sigma_{oG}y_G=105(0.1397)=14.67\text{ MPa}$
- $W_T=(84)(0.4273)(90)(\pi\times 8)(0.0970)=7875\text{ N}$
- $P=7875\text{ N}\times 4.021\text{ m/s}=31,667\text{ W}=\boxed{31.67\text{ kW}}$

### 3. Module with dynamic, static, and wear checks (Khurmi Ex. 28.4)

$P=22.5\text{ kW}$, $V.R.=2$, $N_P=200\text{ r.p.m.}$, $L=600\text{ mm}$, $20^\circ$ stub, CI ($\sigma_o=60$, $\sigma_e=84\text{ MPa}$), $b=10m$, $C=80\text{ N/mm}$, $K=1.4\text{ N/mm}^2$.

- $1.5D_P=600\implies D_P=400\text{ mm}$, $D_G=800\text{ mm}$ (pinion governs)
- $v=4.189\text{ m/s}$, $C_v=0.4173$, $W_T=22,500/4.189=5371\text{ N}$
- $5371=(60)(0.4173)(10m)(\pi m)(0.175-0.841m/400)\implies m=6.51\text{ mm}\implies\boxed{m=8\text{ mm}}$[^2]
- $\boxed{b=80\text{ mm}}$, $\boxed{T_P=50}$, $\boxed{T_G=100}$
- $W_D=5371+\dfrac{21(4.189)(80\times 80+5371)}{21(4.189)+\sqrt{80\times 80+5371}}=\boxed{10,642\text{ N}}$
- $y_P=0.1582\implies W_S=(84)(80)(\pi\times 8)(0.1582)=\boxed{26,715\text{ N}}\ge 1.25W_D$ (safe)
- $Q=1.333\implies W_w=(400)(80)(1.333)(1.4)=\boxed{59,733\text{ N}}>W_D$ (safe)

### 4. Dissimilar materials, gear governs (Khurmi Ex. 28.5)

$P=12\text{ kW}$, $N_P=300\text{ r.p.m.}$, $V.R.=3$, $20^\circ$ full depth, $T_P=16$, $b=14m$, steel pinion ($\sigma_{oP}=105\text{ MPa}$, $E_P=200\text{ GPa}$), CI gear ($\sigma_{oG}=60\text{ MPa}$, $E_G=100\text{ GPa}$), $C_v=4.5/(4.5+v)$, $\sigma_{es}=600\text{ MPa}$.

- $T_G=48$; $\sigma_{oP}y_P=10.19\text{ MPa}$; $\sigma_{oG}y_G=8.10\text{ MPa}$ (gear governs)
- $v=0.2513m\text{ m/s}$, $W_T=47,746/m\text{ N}$
- $47,746/m=60\left(\frac{4.5}{4.5+0.2513m}\right)(14m)(\pi m)(0.1350)\implies m=5.60\text{ mm}\implies\boxed{m=6\text{ mm}}$
- $\boxed{b=84\text{ mm}}$, $\boxed{D_P=96\text{ mm}}$, $\boxed{D_G=288\text{ mm}}$, $W_T=7958\text{ N}$
- $Q=1.50$, $K=\frac{600^2\sin 20^\circ}{1.4}\left(\frac{1}{200\times 10^3}+\frac{1}{100\times 10^3}\right)=1.319\text{ N/mm}^2\implies W_w=\boxed{15,957\text{ N}}>W_T$

### 5. Complete drive: shafts, arms, and rim (Khurmi Ex. 28.7)

$P=15\text{ kW}$ ($25\%$ starting torque), $N_P=1500\text{ r.p.m.}$, $V.R.=3$, $14\tfrac{1}{2}^\circ$, $T_P=25$, steel ($\sigma_o=200\text{ MPa}$, $\tau=40\text{ MPa}$), $x=100\text{ mm}$, $\sigma_{b,\text{arm}}=42\text{ MPa}$, trial $m=6\text{ mm}$.

- $P_1=18.75\text{ kW}$, $T_G=75$, $D_P=150\text{ mm}$, $D_G=450\text{ mm}$, $v=11.78\text{ m/s}$, $W_T=1592\text{ N}$, $C_v=0.203$
- $y_P=0.0966\implies b_{\text{req}}=21.5\text{ mm}\implies\boxed{b=36\text{ mm}}$ ($6m$), $W_N=1644\text{ N}$
- Pinion: $W_P=38.2\text{ N}$, $W_{RP}=1681\text{ N}$, $T_{eP}=206.2\text{ kN}\cdot\text{mm}\implies d_P=29.7\implies\boxed{d_P=30\text{ mm}}$
- Gear: $W_G=114.7\text{ N}$, $W_{RG}=1755\text{ N}$, $T_{eG}=398.8\text{ kN}\cdot\text{mm}\implies d_G=37.0\implies\boxed{d_G=40\text{ mm}}$
- Arms ($n=4$): $W_{S,\text{stall}}=1592/0.203=7842\text{ N}$, $M_{\text{arm}}=7842(450)/8=441.1\text{ kN}\cdot\text{mm}$
- $a_1=\left(441,087/((\pi/64)(42))\right)^{1/3}=59.8\implies\boxed{a_1=60\text{ mm},\ b_1=30\text{ mm}}$ ($a_2=46\text{ mm}$, $b_2=23\text{ mm}$)
- Rim: $t_{RP}=1.6(6)=\boxed{10\text{ mm}}$, $t_{RG}=6\sqrt{75/4}=\boxed{26.0\text{ mm}}$[^3]

## 4. Traps

- **Khurmi $y$ vs. Faires $Y$:** $Y=\pi y$. Never multiply $Y$ by $\pi$ again, and never omit $\pi$ with Khurmi's $y$.
- **Unit split in Lewis:** Use $D$ in **metres** for $v=\pi DN/60$, then $b$ and $m$ in **mm** with $\sigma_o$ in $\text{MPa}$ so $W_T$ is in $\text{N}$.
- **Weaker wheel:** Always compare $\sigma_{oP}y_P$ and $\sigma_{oG}y_G$; a cast iron gear often governs over a steel pinion.
- **Minimum pinion teeth:** Board answer for $20^\circ$ full depth is **18** (not 17); round $T_P$ up, then round standard $m$ down.
- **Omit $C_S$ in Buckingham:** Use steady $W_T=P/v$ without $C_S$ inside $W_D$. Divide enclosed $C_S$ by $0.65$ for open or grease-lubricated drives.
- **Two meanings of $W_S$:** Tooth endurance $W_S=\sigma_e b\pi m y$ uses $\sigma_e$ (not $\sigma_o$) against $1.25/1.35/1.5W_D$; arm stalling load is $W_{S,\text{stall}}=W_T/C_v$.
- **Pressure angle trade-off:** Raising $\phi$ from $14\tfrac{1}{2}^\circ$ to $20^\circ$ cuts minimum teeth from 32 to 18 and strengthens roots, but raises radial bearing load $W_R=W_T\tan\phi$ by about $41\%$.
- **Rounding module up:** When solving Lewis for $m$, always round up to the next standard module ($6.51\to 8\text{ mm}$).

[^1]: Khurmi prints $T_{P,\min}=13.3$ after rounding the denominator to $0.15$; unrounded gives $13.11$. Both round up to $14$ teeth and give $m=8\text{ mm}$.

[^2]: Khurmi prints the cubic root as "$m=0.65$ say $8\text{ mm}$", a misplaced decimal for $6.5\text{ mm}$.

[^3]: Khurmi uses $45$ teeth from Ex. 28.3 to get $t_{RG}=20\text{ mm}$ instead of $T_G=75$; the correct value is $26.0\text{ mm}$.
