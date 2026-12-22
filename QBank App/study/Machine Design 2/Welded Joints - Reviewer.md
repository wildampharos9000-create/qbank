---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Welded & riveted joints"
drill: md2-welded-joints
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - joints
  - welded-joints
---

# Welded Joints - Reviewer

> [!abstract] What this lesson asks for
> - Compare welded and riveted joints, classify fusion vs. forge processes, and decode AWS/ASTM electrode codes.
> - Identify lap (fillet), butt, corner, edge, T, plug, spot, intermittent, and tack joints, plus IS 813 / AWS weld symbols.
> - Size single, double, and combined transverse and parallel fillets for static and fatigue loads with start-stop allowance.
> - Compute stresses and torque in circular and long fillet welds under torsion and bending, and state maximum shear plane angles.
> - Balance parallel fillet lengths on axially loaded unsymmetrical angles about the centroidal axis.
> - Solve eccentrically loaded welded brackets in out-of-plane bending (Case 1) and in-plane twist (Case 2).

Full treatment, derivations, and every worked step: [[Welded Joints]].

## 1. Terms

- **Welded joint:** Permanent joint fusing two parts, with or without pressure and filler metal. Efficiency can reach 100% since no holes cut tension-plate area (riveted joints lose net width). Drawbacks: distortion, residual stresses, shrinkage cracks if restrained, skill dependence, and harder internal inspection.
- **Fusion welding:** Heat alone, no pressure. *Thermit* (iron oxide + aluminium powder) cools uniformly with low residual stress (rails, frames, gear teeth). *Gas welding* (oxy-acetylene/oxy-hydrogen) suits thin plates and sheet metal. *Electric arc welding* uses coated (shielded) electrodes for gas and slag protection; bare arcs absorb $\text{O}_2$ and $\text{N}_2$. *SAW* blankets automatic bare wire in granular flux; *atomic-hydrogen* recombines split hydrogen atoms at the work surface.
- **Forge welding:** Heat to plastic state plus pressure. *Electric resistance welding* (spot, seam, projection, upset, flash) belongs here.
- **Lap (fillet) vs. butt joint:** *Lap joints* overlap plates with triangular fillet beads (single transverse, double transverse, parallel); a single transverse fillet lets the unwelded edge buckle or warp. *Butt joints* align plates edge to edge: square edges need no bevel below $5\text{ mm}$; $5$ to $12.5\text{ mm}$ (and thicker) use single-V, single-U, double-V, or double-U grooves.

![[15.3-02-fillet-joint-types.webp|420]]
*Fig. 10.2. Lap (fillet) joints: single transverse, double transverse, and parallel fillet configurations. (Khurmi Ch. 10, p. 344)*

- **Specialty welds:** *Plug* fills a hole in an overlapping plate; *spot* is a circular resistance weld on thin sheets; *intermittent* spaces short beads along a seam; *tack* holds parts aligned before final welding.
- **Welding symbols (IS 813 / AWS A2.4):** Eight elements (reference line, arrow, basic symbol, dimensions, supplementary, finish, tail, specification/process). Symbol *below* reference line = *arrow side*; *above* = *other side*; both = *both sides*. Circle at arrow bend = *weld all around*; solid flag = *field weld*.
- **Leg ($s$), throat ($t$), reinforcement:** Equal-leg $45^\circ$ fillet has leg $s$ along each plate and throat $t=0.707s$ from root to hypotenuse (minimum area, maximum stress). *Reinforcement* adds about 10% convex metal outside the hypotenuse; design uses $t=0.707s$.

![[15.3-08-fillet-weld-throat.webp|420]]
*Fig. 10.7. Fillet weld cross-section showing leg size $s$, $45^\circ$ throat thickness $t=BD$, and reinforcement. (Khurmi Ch. 10, p. 349)*

- **Start-and-stop allowance:** Arc striking/breaking tapers ends and forms an *arc crater*. Khurmi adds $12.5\text{ mm}$ per calculated fillet length and takes effective transverse length across width $b$ as $l_1=b-12.5\text{ mm}$.

>
> [!tip] Quick fact **AWS/ASTM electrode code (e.g., E6010):** `E` = electrode, `60` = minimum tensile strength in **ksi** ($60{,}000\text{ psi}$, not MPa), last two digits = position, polarity, and flux coating. *(Llovido Sec. T, p. 89)*

## 2. Formulas

Units: $\text{mm}$ and $\text{MPa}$ ($\text{N/mm}^2$) give forces in $\text{N}$ and torques/moments in $\text{N}\cdot\text{mm}$.

### Fillet and butt weld strength

$$t=0.707s \qquad A=0.707sl$$

- **Transverse fillets ($\sigma_t$):** single $P=0.707sl\sigma_t$; double $P=1.414sl\sigma_t$.
- **Parallel fillets ($\tau$):** single $P=0.707sl\tau$; double $P=1.414sl\tau$.
- **Combined single transverse + double parallel:** $P=0.707sl_1\sigma_t+1.414sl_2\tau$ ($l_1=b-12.5\text{ mm}$ in Khurmi).
- **Butt welds (no $0.707$):** single-V/square $P=tl\sigma_t$; double-V $P=(t_1+t_2)l\sigma_t$.
- **T-fillet max shear plane:** parallel peaks at $45^\circ$ ($P_{\text{par}}=1.414sl\tau_{\max}$); transverse peaks at $67.5^\circ$ ($P_{\text{trans}}=1.657sl\tau_{\max}$). Ratio $P_{\text{par}}/P_{\text{trans}}=0.854$ (transverse is 17% stronger in shear).[^1]
- **Fatigue $K$ (Table 10.6):** Static $K=1.0$. For fatigue, divide $\sigma_t$ or $\tau$ by $K$: reinforced butt $1.2$, transverse toe $1.5$, T-butt sharp corner $2.0$, parallel end $2.7$.
- **Minimum fillet leg $s$ (Table 10.4):** $3\text{ mm}$ ($3$ to $5\text{ mm}$ plate), $5\text{ mm}$ ($6$ to $8\text{ mm}$), $6\text{ mm}$ ($10$ to $16\text{ mm}$), $10\text{ mm}$ ($18$ to $24\text{ mm}$), $14\text{ mm}$ ($26$ to $55\text{ mm}$), $20\text{ mm}$ ($>58\text{ mm}$).

### Circular and long fillet welds

![[15.3-10-circular-weld-torsion.webp|420]]
*Fig. 10.9. Circular fillet weld of leg size $s$ joining a shaft of diameter $d$ to a plate under torque $T$. (Khurmi Ch. 10, p. 351)*

$$\tau_{\max}=\frac{2.83T}{\pi sd^2}\ \text{(circular torsion)} \qquad \sigma_{b(\max)}=\frac{5.66M}{\pi sd^2}\ \text{(circular bending)} \qquad \tau_{\max}=\frac{4.242T}{sl^2}\ \text{(long double fillet)}$$

Constants $2.83$, $5.66$, and $4.242$ already include $1/0.707$; plug leg size $s$ directly.

### Axially loaded unsymmetrical sections

![[15.3-14-unsymmetrical-section.webp|420]]
*Fig. 10.20. Unsymmetrical angle welded along top and bottom edges; lengths $l_a$ and $l_b$ balance moments about the centroidal axis. (Khurmi Ch. 10, p. 360)*

$$l=\frac{P}{0.707s\tau} \qquad l_a=\frac{lb}{a+b} \qquad l_b=\frac{la}{a+b}$$

Total length $l=l_a+l_b$ uses $0.707$ (both beads combined). Longer weld sits on the heel side closer to the centroid ($b<a \implies l_b>l_a$).

### Eccentrically loaded welded joints (Case 1 and Case 2)

![[15.3-15-eccentric-case-1.webp|420]]
*Fig. 10.22. Case 1 eccentric loading: out-of-plane load $P$ at overhang $e$ induces direct shear $\tau$ and bending stress $\sigma_b$. (Khurmi Ch. 10, p. 361)*

- **Case 1 (out-of-plane bending + shear):** $\tau=P/A$, $\sigma_b=Pe/Z$ (two vertical fillets of length $l$: $Z=tl^2/3=sl^2/4.242$):

$$\sigma_{t(\max)}=\frac{\sigma_b}{2}+\frac{1}{2}\sqrt{\sigma_b^2+4\tau^2} \qquad \tau_{\max}=\frac{1}{2}\sqrt{\sigma_b^2+4\tau^2}$$

- **Case 2 (in-plane twist + shear):** $\tau_1=P/A$, $\tau_2=Per_2/J$ at farthest radius $r_2$ from centroid $G$:

$$\tau=\sqrt{\tau_1^2+\tau_2^2+2\tau_1\tau_2\cos\theta} \qquad \cos\theta=\frac{r_1}{r_2}$$

| Weld group ($t=0.707s$) | Polar moment $J$ (Case 2) | Section modulus $Z$ (Case 1) |
| :---- | :---- | :---- |
| Single straight line of length $l$ | $tl^3/12$ | $tl^2/6$ |
| Two parallel horizontal lines ($l$, spaced $b$) | $tl(3b^2+l^2)/6$ | $tbl$ |
| Rectangle, depth $b$ (bending plane) $\times$ width $l$ | $t(b+l)^3/6$ | $t(bl+b^2/3)$ |
| Circle of diameter $d$, welded all around | $\pi td^3/4$ | $\pi td^2/4$ |

![[15.3-17-bracket-example-10-13.webp|420]]
*Figs. 10.28 and 10.29. Case 2 eccentric bracket with two horizontal fillets under in-plane load: primary shear $\tau_1$ and secondary shear $\tau_2$ at critical corner $A$. (Khurmi Ch. 10, p. 369)*

## 3. Worked answers

### 1. Double parallel fillets, static vs. fatigue (Khurmi Ex. 10.4)

Given: $b=100\text{ mm}$, $s=12.5\text{ mm}$, $P=50{,}000\text{ N}$, $\tau=56\text{ MPa}$, fatigue $K=2.7$.

- Static: $l=\dfrac{50{,}000\text{ N}}{1.414(12.5\text{ mm})(56\text{ MPa})}=50.52\text{ mm} \implies l_{\text{static}}=50.52+12.5=\boxed{63.0\text{ mm}}$
- Fatigue: $\tau_{\text{fat}}=56/2.7=20.74\text{ MPa}$
- $l=\dfrac{50{,}000\text{ N}}{1.414(12.5\text{ mm})(20.74\text{ MPa})}=136.39\text{ mm} \implies l_{\text{fatigue}}=136.39+12.5=\boxed{148.9\text{ mm}}$ ($148.7\text{ mm}$ in Khurmi)

### 2. Combined single transverse + double parallel fillets (Khurmi Ex. 10.5)

Given: $b=75\text{ mm}$, $s=12.5\text{ mm}$, $\sigma_t=70\text{ MPa}$, $\tau=56\text{ MPa}$, full plate strength; fatigue $K=1.5$ (transverse), $2.7$ (parallel).

- $P=(75\text{ mm})(12.5\text{ mm})(70\text{ MPa})=65{,}625\text{ N}$; $l_1=75-12.5=62.5\text{ mm}$
- Static: $P_1=0.707(12.5)(62.5)(70)=38{,}664\text{ N}$; $P_2=65{,}625-38{,}664=26{,}961\text{ N}$
- $l_{2,\text{static}}=\dfrac{26{,}961\text{ N}}{1.414(12.5\text{ mm})(56\text{ MPa})}+12.5=27.24+12.5=\boxed{39.7\text{ mm}}$
- Fatigue: $\sigma_{t,\text{fat}}=70/1.5=46.67\text{ MPa}$; $\tau_{\text{fat}}=56/2.7=20.74\text{ MPa}$
- $P_{1,\text{fat}}=0.707(12.5)(62.5)(46.67)=25{,}776\text{ N}$; $P_{2,\text{fat}}=65{,}625-25{,}776=39{,}849\text{ N}$
- $l_{2,\text{fat}}=\dfrac{39{,}849\text{ N}}{1.414(12.5\text{ mm})(20.74\text{ MPa})}+12.5=108.70+12.5=\boxed{121.2\text{ mm}}$

### 3. Circular fillet weld in torsion (Khurmi Ex. 10.2)

Given: $d=50\text{ mm}$, $s=10\text{ mm}$, $\tau_{\max}=80\text{ MPa}$.

- $T=\dfrac{(80\text{ MPa})\pi(10\text{ mm})(50\text{ mm})^2}{2.83}=2.220\times 10^6\text{ N}\cdot\text{mm}=\boxed{2.22\text{ kN}\cdot\text{m}}$

### 4. Overhung shaft welded to a plate (Khurmi Ex. 10.10)

Given: $d=50\text{ mm}$, $s=15\text{ mm}$, $P=10{,}000\text{ N}$, $e=200\text{ mm}$ (Case 1 circular).

- $A=0.707(15)\pi(50)=1665.8\text{ mm}^2 \implies \tau=10{,}000/1665.8=6.00\text{ MPa}$
- $Z=\pi(0.707)(15)(50)^2/4=20{,}823\text{ mm}^3 \implies \sigma_b=(10{,}000\times 200)/20{,}823=96.05\text{ MPa}$
- $\tau_{\max}=\dfrac{1}{2}\sqrt{96.05^2+4(6.00)^2}=\boxed{48.4\text{ MPa}}$; $\sigma_{t(\max)}=\dfrac{96.05}{2}+48.40=\boxed{96.4\text{ MPa}}$

### 5. Unsymmetrical angle welded to a gusset plate (Khurmi Ex. 10.8)

Given: $200\times 150\times 10\text{ mm}$ angle ($200\text{ mm}$ leg on plate), $P=200{,}000\text{ N}$, $s=10\text{ mm}$, $\tau=75\text{ MPa}$.

- $l=\dfrac{200{,}000\text{ N}}{0.707(10\text{ mm})(75\text{ MPa})}=377.18\text{ mm}$
- $b=\dfrac{(190\times 10)(105)+(150\times 10)(5)}{1900+1500}=60.88\text{ mm}$; $a=200-60.88=139.12\text{ mm}$[^2]
- $l_a=\dfrac{377.18\times 60.88}{200}=\boxed{114.8\text{ mm}}$; $l_b=377.18-114.82=\boxed{262.4\text{ mm}}$

### 6. Bracket in out-of-plane bending and shear, Case 1 (Khurmi Ex. 10.9)

Given: two vertical fillets $l=40\text{ mm}$, $P=2000\text{ N}$, $e=120\text{ mm}$, $\tau_{\max}=25\text{ MPa}$.

- $A=1.414s(40)=56.56s\text{ mm}^2 \implies \tau=2000/(56.56s)=35.36/s\text{ MPa}$
- $Z=s(40)^2/4.242=377.18s\text{ mm}^3 \implies \sigma_b=240{,}000/(377.18s)=636.30/s\text{ MPa}$
- $25=\dfrac{1}{2s}\sqrt{636.30^2+4(35.36)^2}=\dfrac{320.11}{s} \implies s=\dfrac{320.11}{25}=\boxed{12.8\text{ mm}}$

### 7. Bracket in in-plane twist, Case 2 (Khurmi Ex. 10.13)

Given: two horizontal fillets $l=50\text{ mm}$ spaced $b=80\text{ mm}$ apart, $P=15{,}000\text{ N}$, $e=125\text{ mm}$, $\tau_{\text{allow}}=80\text{ MPa}$.

- $A=1.414s(50)=70.70s\text{ mm}^2 \implies \tau_1=15{,}000/(70.70s)=212.16/s\text{ MPa}$
- $J=\dfrac{0.707s(50)[3(80)^2+50^2]}{6}=127{,}849s\text{ mm}^4$; $r_2=\sqrt{40^2+25^2}=47.17\text{ mm}$
- $\tau_2=\dfrac{15{,}000\times 125\times 47.17}{127{,}849s}=\dfrac{691.78}{s}\text{ MPa}$; $\cos\theta=\dfrac{25}{47.17}=0.5300$
- $80=\dfrac{1}{s}\sqrt{212.16^2+691.78^2+2(212.16)(691.78)(0.5300)}=\dfrac{824.11}{s} \implies s=\boxed{10.3\text{ mm}}$

## 4. Traps

1. **Leg used as throat:** Use throat $t=0.707s$ for fillet area, never leg $s$ (Llovido writes leg as $b$, giving $t=0.707b$).
2. **Double-counting $0.707$:** Circular and long-weld constants ($2.83$, $5.66$, $4.242$) already absorb $1/0.707$; plug in leg $s$ directly.
3. **Single vs. double fillet factor:** Single fillets use $0.707sl$; double fillets use $1.414sl$. For angles, total length $l=l_a+l_b$ uses $0.707sl$ since $l$ already sums both beads.
4. **Start-and-stop allowance ($12.5\text{ mm}$):** Khurmi adds $12.5\text{ mm}$ per calculated fillet length and takes effective transverse length across width $b$ as $l_1=b-12.5\text{ mm}$.
5. **Fatigue $K$ factors:** Divide static allowable stress by $1.2$ (butt), $1.5$ (transverse toe), $2.0$ (T-butt corner), or $2.7$ (parallel end); never apply one $K$ to both welds in a combined joint.
6. **Butt throat and bevel threshold:** Full-penetration butt welds use full plate thickness $t$ (no $0.707$). Square edges work below $5\text{ mm}$; $5\text{ mm}$ and thicker require V or U bevelling.
7. **Maximum shear plane angle:** $45^\circ$ for parallel load vs. $67.5^\circ$ for transverse load.
8. **Case 1 vs. Case 2 eccentric welds:** Bending + shear (Case 1) uses $\tau_{\max}=\frac{1}{2}\sqrt{\sigma_b^2+4\tau^2}$; in-plane twist + shear (Case 2) uses vector addition $\sqrt{\tau_1^2+\tau_2^2+2\tau_1\tau_2\cos\theta}$.
9. **Eccentricity reference and rectangular $Z$:** Measure $e$ from weld-group centroid $G$, never the bracket edge. In $Z=t(bl+b^2/3)$, $b$ is depth in the bending plane.
10. **Angle centroid slip:** Add bottom flange thickness to the upper vertical leg midpoint ($y_2=t_f+(h-t_f)/2$), and check $l_b>l_a$.
11. **Electrode code units:** In `E6010`, `60` is $60\text{ ksi}$ minimum tensile strength, not MPa.

[^1]: Khurmi rounds $1.6569$ down to $1.65$ and prints $1.414/1.65=0.857$; unrounded values give $1.4142/1.6569=0.8536\approx 0.854$. *(Khurmi Ch. 10, p. 359)*

[^2]: Khurmi Ex. 10.8 uses $95\text{ mm}$ instead of $10+95=105\text{ mm}$ for the upper vertical leg centroid, giving printed $b=55.3\text{ mm}$, $l_a=104.2\text{ mm}$, $l_b=272.8\text{ mm}$. *(Khurmi Ch. 10, p. 361)*
