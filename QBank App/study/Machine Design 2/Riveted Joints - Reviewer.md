---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Welded & riveted joints"
drill: md2-riveted-joints
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - joints
  - riveted-joints
---

# Riveted Joints - Reviewer

> [!abstract] What this lesson asks for
> - Identify rivet anatomy, driving methods, hole-clearance rules, and boiler rivet heads.
> - Classify lap vs. butt joints, chain vs. zig-zag layouts, spacing terms, and caulking vs. fullering.
> - Compute tearing, shearing, and crushing resistances and joint efficiency for per-pitch and finite-width plates.
> - Design longitudinal boiler butt seams and circumferential lap seams under Indian Boiler Regulations (I.B.R.).
> - Explain the Lozenge (diamond) joint of uniform strength and its structural double-shear factor.
> - Solve eccentrically loaded riveted brackets for direct shear, secondary shear, resultant load, and rivet size.

Full treatment, derivations, and every worked step: [[Riveted Joints]].

## 1. Terms

- **Rivet:** Short cylindrical bar (shank) with one integral head and a tail forged into a second head (point) during driving. Forms a permanent fastening; dismantling destroys it.
- **Hole preparation and driving:** Structural plates are punched; pressure-vessel plates are drilled (or punched undersize and reamed) to prevent cold-worked micro-cracks. Cold riveting covers steel rivets up to $12\text{ mm}$; hot riveting handles larger rivets and steam-tight seams because cooling contraction clamps the plates.
- **Hole-clearance convention:** Holes are $1\text{ mm}$ larger than shanks up to $24\text{ mm}$ ($1.5\text{ mm}$ above $24\text{ mm}$) in Khurmi tables, or $1/16\text{ in}$ ($1.58\text{ mm}$) larger in Philippine board practice. Driving expands the shank to fill the hole, so stress formulas use the driven hole diameter $d$ (or $D$).
- **Rivet heads:** *Snap (cup)* for general structural and machine work; *countersunk* for flush ship hulls and aircraft skins; *conical* for hand-hammering; *pan* for maximum strength under high steam pressure.
- **Lap vs. butt joint:** *Lap joints* overlap the plates in single shear; offset pulls create a bending couple $M=Pt$ that limits them to light loads and circumferential seams. *Butt joints* align plates edge to edge under one cover strap (single shear) or two cover straps (double shear, collinear load path, no bending couple).
- **Chain vs. zig-zag:** *Chain* aligns adjacent rows directly opposite; *zig-zag* staggers each rivet midway between adjacent rivets, allowing a smaller back pitch.
- **Spacing terms:** *Pitch* ($p$) is centre-to-centre distance along a row; *back pitch* ($p_b$) is perpendicular distance between rows; *diagonal pitch* ($p_d$) is centre-to-centre distance between staggered rivets; *margin* ($m$) is hole-centre distance to the nearest plate edge.

![[15.2-03-lap-joints.webp|420]]
*Fig. 9.6. (a) Single riveted lap; (b) double riveted, chain; (c) double riveted, zig-zag, showing $p$, $p_b$, $p_d$, and $m$. (Khurmi Ch. 9, p. 286)*

- **Unequal-strap butt joint:** The wide inner strap catches the outermost row while the narrow outer strap stops short. Halving outer-row rivets raises efficiency above 80%, placing inner rows in double shear and the outer row in single shear.

![[15.2-06-triple-riveted-butt-joint.webp|420]]
*Fig. 9.11. Triple riveted double strap butt joint with unequal straps: outer row has half as many rivets in single shear. (Khurmi Ch. 9, p. 289)*

- **Caulking vs. fullering:** Mechanical forging of a $75^\circ$ to $80^\circ$ bevelled plate edge to seal boiler seams. *Caulking* uses a narrow blunt chisel ($5\text{ mm}$ thick) that can groove the lower plate; *fullering* uses a tool equal to the full plate thickness and has largely replaced caulking.
- **Lozenge (diamond) joint:** Structural double-strap butt joint increasing rivets per row from 1 at the outermost row inward (1, 2, 3), minimizing holes where the main plate carries 100% of the pull.
- **Eccentrically loaded joint:** Load line $P$ misses rivet-group centroid $G$ by eccentricity $e$, giving each rivet direct shear $P_s=P/n$ plus torsional secondary shear $F_i$ perpendicular to its radius $l_i$ from $G$.

>
> [!tip] Quick fact **Indian standard rivet tests:** Ductile steel, brass, aluminium, or copper with $\ge 26\%$ elongation, $180^\circ$ cold bend without cracking, and hot head flattened to $2.5d$ without cracking.

## 2. Formulas

Units: lengths in $\text{mm}$ and stresses in $\text{MPa}$ ($\text{N/mm}^2$) give forces in $\text{N}$. For $\text{kg/cm}^2$ board problems, convert lengths to $\text{cm}$ for forces in $\text{kg}$ (kgf).

### Per-pitch and finite-width joint strength

![[15.2-08-tearing-failures.webp|420]]
*Figs. 9.13 and 9.14. Edge tearing (prevented by $m=1.5d$) and plate tearing across a row through net width $p-d$. (Khurmi Ch. 9, p. 290)*

$$P_t=(p-d)t\sigma_t \qquad P_s=nk\frac{\pi}{4}d^2\tau \qquad P_c=ndt\sigma_c \qquad \eta=\frac{\min(P_t,P_s,P_c)}{pt\sigma_t}$$

![[15.2-09-shearing-of-rivets.webp|420]]
*Figs. 9.15 and 9.16. Single shear (lap or single-strap butt) and double shear (double-strap butt). (Khurmi Ch. 9, p. 291)*

- **Shear factor $k$:** $1$ (single shear), $2$ (double shear theory), $1.875$ (I.B.R. boilers), $1.75$ (structural Lozenge).
- **Rivet count $n$:** Rivets per pitch on one side of a butt seam ($1$ single, $2$ double, $3$ triple, or $5$ for triple unequal-strap: 4 double shear + 1 single shear).
- **Finite-width plate ($L$ wide, $n$ rivets in one row, driven hole $D=d_{\text{rivet}}+\text{clearance}$):** $$F_u=S_ttL \qquad F_t=S_tt(L-nD) \qquad F_s=S_sn\frac{\pi}{4}D^2 \qquad F_b=S_bntD \qquad \eta=\frac{\min(F_t,F_s,F_b)}{F_u}$$
- **Efficiency ceiling:** $\eta\le(p-d)/p$ per pitch, or $(L-nD)/L$ for a finite-width plate.

### Boiler joints (I.B.R. longitudinal and circumferential seams)

![[15.2-11-boiler-long-and-circ-joints.webp|420]]
*Fig. 9.18. Longitudinal triple riveted butt seam meeting a circumferential double riveted zig-zag lap seam. (Khurmi Ch. 9, p. 300)*

$$t=\frac{PD}{2\sigma_t\eta_l}+1\text{ mm} \qquad d=6\sqrt{t}\ (t>8\text{ mm}) \qquad p_{\max}=Ct+41.28\text{ mm}$$

- **I.B.R. limits:** $t\ge 7\text{ mm}$, $+1\text{ mm}$ corrosion allowance, $\eta_l\le 85\%$, $\text{F.S.}\ge 4$, $2d\le p\le p_{\max}$, $d\ge t$, minimum boiler strap $10\text{ mm}$.
- **Thin plates ($t\le 8\text{ mm}$):** Skip Unwin's formula; equate $P_s=P_c$ ($d=4t\sigma_c/(\pi\tau)$ in single shear).
- **Back pitch and margin:** Equal rows: $p_b=0.33p+0.67d$ (zig-zag) or $2d$ (chain). Halved outer row: $p_{b1}=0.2p+1.15d$ (outer), $p_{b2}=0.165p+0.67d$ (inner). Margin $m=1.5d$.
- **Cover straps:** Double equal $t_1=0.625t$ (halved outer: $0.625t(p-d)/(p-2d)$); unequal $t_1=0.75t$ (wide inside), $t_2=0.625t$ (narrow outside); single $t_1=1.125t$.
- **Constant $C$ (Table 9.5):** Lap ($n=1$ to $4$): $1.31,2.62,3.47,4.17$. Single-strap butt ($n=1$ to $3$): $1.53,3.06,4.05$. Double-strap butt ($n=1$ to $5$): $1.75,3.50,4.63,5.52,6.00$.
- **Circumferential lap seam:** $$n=\left(\frac{D}{d}\right)^2\frac{P}{\tau} \qquad \eta_c=\frac{p_1-d}{p_1}\ge 0.50\eta_l \qquad \text{rivets/row}=\frac{\pi(D+t)}{p_1}$$

### Eccentrically loaded riveted bracket

![[15.2-13-eccentric-riveted-joint.webp|420]]
*Fig. 9.23. Eccentric bracket: direct shear $P_s$, secondary shear $F$ perpendicular to radius from $G$, and resultants $R$. (Khurmi Ch. 9, p. 323)*

$$P_s=\frac{P}{n} \qquad F_i=\frac{Pel_i}{\sum l_i^2} \qquad R_i=\sqrt{P_s^2+F_i^2+2P_sF_i\cos\theta} \qquad R_{\max}=\frac{\pi}{4}d^2\tau$$

- Centroid $G$: $\bar{x}=\frac{1}{n}\sum x_i$, $\bar{y}=\frac{1}{n}\sum y_i$ (a rivet at $G$ has $l=0$). Critical rivet sits on the load side with largest $l_i$ and smallest angle $\theta$ between $P_s$ and $F_i$.

## 3. Worked answers

### 1. Double riveted double strap butt joint (Khurmi Ex. 9.3)

Given: $t=20\text{ mm}$, $d=25\text{ mm}$, $p=100\text{ mm}$, $\sigma_t=120\text{ MPa}$, $\tau=100\text{ MPa}$, $\sigma_c=150\text{ MPa}$, $n=2$, $k=2$.

- $P_t=(100-25)(20)(120)=180,000\text{ N}$
- $P_s=2(2)\frac{\pi}{4}(25)^2(100)=196,350\text{ N}$
- $P_c=2(25)(20)(150)=150,000\text{ N}$ (crushing governs)
- $\eta=\dfrac{150,000}{(100)(20)(120)}=\boxed{62.5\%}$

### 2. Finite-width 6-rivet lap joint with clearance (AERC Day 35, p. 8)

Given: $L=30.48\text{ cm}$, $t=0.635\text{ cm}$, $n=6$, $d_{\text{rivet}}=15.87\text{ mm}$, clearance $=1.58\text{ mm}$, $S_t=703$, $S_s=589$, $S_b=1406\text{ kg/cm}^2$.

- $D=15.87+1.58=17.45\text{ mm}=1.745\text{ cm}$
- $F_u=(703)(0.635)(30.48)=\boxed{13,606.4\text{ kg}}$
- $F_t=(703)(0.635)\bigl(30.48-6(1.745)\bigr)=\boxed{8,932.6\text{ kg}}$
- $F_s=(589)(6)\frac{\pi}{4}(1.745)^2=\boxed{8,451.8\text{ kg}}$ (governs)[^1]
- $F_b=(1406)(6)(0.635)(1.745)=\boxed{9,347.7\text{ kg}}$
- $\eta=\dfrac{8,451.8}{13,606.4}=\boxed{62.1\%}$

### 3. Thin-plate triple riveted zig-zag lap joint (Khurmi Ex. 9.5)

Given: $t=7\text{ mm}\le 8\text{ mm}$, $n=3$, $k=1$, $\sigma_t=90\text{ MPa}$, $\tau=60\text{ MPa}$, $\sigma_c=120\text{ MPa}$, $C=3.47$.

- $P_s=P_c \implies d=\dfrac{4(7)(120)}{\pi(60)}=17.83\text{ mm} \implies \boxed{d=19\text{ mm (18 mm rivet)}}$
- $P_s=3\frac{\pi}{4}(19)^2(60)=51,035\text{ N}$; $(p-19)(7)(90)=51,035 \implies p=100.0\text{ mm}$
- $p_{\max}=3.47(7)+41.28=65.57\text{ mm} \implies \boxed{p=66\text{ mm}}$; $p_b=0.33(66)+0.67(19)=\boxed{34.5\text{ mm}}$
- $P_t=(66-19)(7)(90)=29,610\text{ N}<P_c=47,880\text{ N}<P_s=51,035\text{ N} \implies \boxed{\text{tearing governs}}$

### 4. Boiler longitudinal unequal-strap seam (Khurmi Ex. 9.9)

Given: $D=1250\text{ mm}$, $P=2.5\text{ MPa}$, $\sigma_{tu}=420$, $\sigma_{cu}=650$, $\tau_u=300\text{ MPa}$, $\text{F.S.}=5$, $\eta_l=0.80$, $n=5$ (4 double at $k=1.875$, 1 single), $C=6.00$.

- $\sigma_t=84\text{ MPa}$, $\sigma_c=130\text{ MPa}$, $\tau=60\text{ MPa}$
- $t=\dfrac{(2.5)(1250)}{2(84)(0.80)}+1=24.25 \implies \boxed{t=25\text{ mm}}$; $d=6\sqrt{25}=30.0 \implies \boxed{d=31.5\text{ mm}}$
- $P_s=(4\times 1.875+1)\frac{\pi}{4}(31.5)^2(60)=397,449\text{ N}$; $(p-31.5)(25)(84)=397,449 \implies p=220.8\text{ mm}$
- $p_{\max}=6.00(25)+41.28=191.28\text{ mm} \implies p=196\text{ mm}$[^2]; $p_{b1}=76\text{ mm}$, $p_{b2}=54\text{ mm}$, $t_1=20\text{ mm}$, $t_2=16\text{ mm}$, $m=47.5\text{ mm}$
- $P_t=345,450\text{ N}$; $P_c=511,875\text{ N}$; $P_{t2+s1}=(196-63)(25)(84)+\frac{\pi}{4}(31.5)^2(60)=326,059\text{ N}$ (governs)
- $\eta=\dfrac{326,059}{(196)(25)(84)}=\boxed{79.2\%}$

### 5. Boiler circumferential lap seam (Khurmi Ex. 9.10)

Given: $D=1600\text{ mm}$, $P=2.5\text{ MPa}$, $\tau=60\text{ MPa}$, $t=28\text{ mm}$, $d=34.5\text{ mm}$, double zig-zag lap.

- $n=\left(\dfrac{1600}{34.5}\right)^2\left(\dfrac{2.5}{60}\right)=89.62 \implies \boxed{n=90\text{ rivets}}$ (45/row)
- $p_1=\dfrac{\pi(1600+28)}{45}=113.66\text{ mm}$ (book adopts $140\text{ mm}$); $\eta_c=\dfrac{140-34.5}{140}=\boxed{75.4\%}$
- $p_b=0.33(140)+0.67(34.5)=\boxed{70\text{ mm}}$; $m=1.5(34.5)=\boxed{52\text{ mm}}$

### 6. Nine-rivet eccentric bracket (Khurmi Ex. 9.15)

Given: $P=45,000\text{ N}$ downward at $e=500\text{ mm}$ right of $G$; $3\times 3$ grid ($100\text{ mm}$ horizontal, $120\text{ mm}$ vertical), $\tau=40\text{ MPa}$, single shear.

- $P_s=45,000/9=5,000\text{ N}$; corner $l_1=\sqrt{100^2+120^2}=156.20\text{ mm}$
- $\sum l_i^2=4(100^2+120^2)+2(120^2)+2(100^2)+0=146,400\text{ mm}^2$
- $F_1=\dfrac{(45,000)(500)(156.20)}{146,400}=24,007\text{ N}$[^3]; $\cos\theta=\dfrac{100}{156.20}=0.6402$
- $R=\sqrt{5,000^2+24,007^2+2(5,000)(24,007)(0.6402)}=\boxed{27,478\text{ N}}$
- $d=\sqrt{\dfrac{4(27,478)}{\pi(40)}}=29.57\text{ mm} \implies \boxed{32\text{ mm hole (30 mm rivet)}}$

## 4. Traps

1. **Hole vs. rivet diameter:** Add the $1/16\text{ in}$ ($1.58\text{ mm}$) clearance before computing $F_t,F_s,F_b$ whenever clearance is stated; otherwise use the given diameter directly.
2. **Per-pitch vs. finite-width tearing:** Per-pitch seams subtract one hole $(p-d)$; finite-width plates with $n$ rivets in one row subtract all $n$ holes $(L-nD)$.
3. **Crushing area in double shear:** Bearing against the main plate is always $ndt\sigma_c$, never $2ndt\sigma_c$.
4. **Double-shear factor split:** Use $k=2$ (theory), $1.875$ (I.B.R.), $1.75$ (structural Lozenge), or the exact factor stated.
5. **Unwin's formula domain:** Use $d=6\sqrt{t}$ only when $t>8\text{ mm}$; for $t\le 8\text{ mm}$, solve $d$ from $P_s=P_c$.
6. **I.B.R. maximum pitch cap:** Check $p_{\max}=Ct+41.28\text{ mm}$; capping $p$ lowers net plate width and shifts failure to tearing.
7. **Boiler shell limits:** Include $+1\text{ mm}$ corrosion allowance, enforce $t\ge 7\text{ mm}$, and cap boiler efficiency at $85\%$.
8. **Fourth failure path in halved-outer-row seams:** Check second-row tearing (two holes) plus outer-rivet single shear; this combined mode often governs.
9. **Eccentric shear addition:** Combine $P_s$ and $F_i$ vectorially with $\cos\theta$; scalar addition applies only when all rivets lie on one line perpendicular to $P$.
10. **Unit consistency:** Convert $\text{mm}$ to $\text{cm}$ when stresses are given in $\text{kg/cm}^2$.

[^1]: AERC Day 35 prints $F_s=8,580.90\text{ kg}$ and $\eta=63.1\%$ from transposing $589$ to $598\text{ kg/cm}^2$. Using the stated $S_s=589\text{ kg/cm}^2$ gives $F_s=8,451.8\text{ kg}$ and $\eta=62.1\%$. *(AERC Day 35, p. 8)*

[^2]: Khurmi computes $p_{\max}=191.28\text{ mm}$ and adopts $196\text{ mm}$, exceeding the I.B.R. ceiling; strictly $p$ should round down to about $190\text{ mm}$. Remaining steps follow $196\text{ mm}$. *(Khurmi Ch. 9, p. 309)*

[^3]: Khurmi evaluates $\sum l_i^2/l_1$ as $973.2$ instead of $937.2$, printing $F_1=23,120\text{ N}$, $R=26,600\text{ N}$, and a $27\text{ mm}$ rivet. With the correct sum, $F_1=24,007\text{ N}$, $R=27,478\text{ N}$, and $d=29.6\text{ mm}$ ($30\text{ mm}$ rivet in a $32\text{ mm}$ hole). *(Khurmi Ch. 9, p. 330)*
