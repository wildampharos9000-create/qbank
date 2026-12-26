---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Computer-Aided Drafting
topic: "3D parametric & assembly modeling"
drill: cad-3d-parametric-and-assembly-modeling
board-subject: MD
tags:
  - computer-aided-drafting
  - 3d-cad
  - parametric-modeling
  - assembly-modeling
  - reviewer
---

# 3D Parametric and Assembly Modeling - Reviewer

> [!abstract] What this lesson asks for
> - Contrast wireframe, surface, and solid models, CSG Booleans, and B-Rep topology.
> - Apply the Euler-Poincare equation to blocks with through-holes and blind pockets.
> - Count 2D sketch DOF, name solver states, and separate driving from driven dimensions.
> - Select Extrude, Revolve, Sweep, Loft, and applied features (Shell, Rib, Draft, Fillet) in proper tree order.
> - Compute Pappus-Guldinus revolved volumes and mold draft diameter taper.
> - Track assembly DOF ($3T+3R=6$) across standard and mechanical mates.
> - Compare bottom-up, top-down (skeleton), and hybrid assemblies, plus rigid versus flexible subassemblies.
> - Distinguish interference, clearance, and collision checks; compute clearance, overlap volume, and composite CG.
> - Match Top-Level Only, Parts Only, and Indented BOMs to their uses.

Full treatment: [[3D parametric & assembly modeling]].

## 1. Terms

- **Wireframe / Surface / Solid:** Wireframe stores edges only (ambiguous, no mass). Surface stores zero-thickness faces (area only unless stitched watertight). Solid stores a watertight volume supporting mass, interference, FEA, and CAM.
- **CSG (Constructive Solid Geometry):** Binary tree of primitives combined by regularized Boolean **Union** ($A\cup B$), **Difference** ($A-B$), and **Intersection** ($A\cap B$). Union and Intersection commute; Difference does not ($A-B\neq B-A$).
- **B-Rep (Boundary Representation):** Stores shells, faces, loops, edges, and vertices tied to surface equations. Modern kernels combine a feature history tree with B-Rep evaluation.
- **Parametric modeling:** Geometry driven by **relations** (Coincident, Midpoint, Concentric, Collinear, Horizontal, Vertical, Parallel, Perpendicular, Tangent, Equal, Symmetric) and **driving dimensions**. **Driven (reference) dimensions** only display values.
- **Sketch solver states:** **Under-defined** ($\text{DOF}>0$, blue), **fully defined** ($\text{DOF}=0$, black, anchored to origin), **over-defined** (red/yellow conflict).
- **Design intent:** How a model updates when a driving dimension changes, controlled via symmetry, relations, and equations.
- **Feature Tree:** Top-to-bottom stack of operations. Suppressing a parent breaks or suppresses its children. The **Rollback Bar** freezes history to insert upstream features.
- **Primary 3D features:** **Extrude** (Blind, Through All, Up to Next, Mid Plane), **Revolve** (up to $360^\circ$, profile on one side of axis), **Sweep** (profile along path, $R_{\text{path}}>r_{\text{profile}}$), **Loft** (blends two or more profiles).
- **Applied features:** **Hole Wizard**, **Shell** (uniform wall $t$), **Rib** (open sketch web), **Draft** ($1^\circ$ to $3^\circ$ sand cast, $0.5^\circ$ to $2^\circ$ molded), **Fillet/Chamfer**, **Patterns/Mirrors**, and **Configurations/Design Tables**.
- **Assembly strategies:** **Bottom-up** mates independent parts (best for hardware). **Top-down** builds in-context from a **master skeleton sketch**. Industrial work uses a **hybrid** approach.
- **Subassemblies:** Default to **Rigid** (saves CPU); switch to **Flexible** to articulate internal mates. **Lightweight** mode loads graphics only.
- **Spatial checks:** **Interference** detects static overlap ($V_{\text{overlap}}>0$); **clearance** checks static minimum gap; **collision** stops contact during motion.
- **Bidirectional associativity:** Links 3D part, assembly, and 2D drawing so Model Items edit both ways. Reference dimensions update unidirectionally.
- **Exploded view:** Display configuration separating parts along assembly axes with **explode lines** without breaking mates.
- **BOM types:** **Top-Level Only** (subassemblies as single lines; shop assembly), **Parts Only** (flattened totals; purchasing), **Indented** (numbered tree; engineering/ERP).
- **MBD:** Embeds tolerances and PMI on the 3D model (ASME Y14.41, ISO 16792).

![[cad3d-01-wireframe-csg-brep.webp|420]]
*Wireframe ambiguity versus watertight B-Rep topology and CSG difference tree. Based on Zeid Ch. 6.*

![[cad3d-02-sketch-dof-and-design-intent.webp|420]]
*Sketch solver states and fixed-offset versus equation-driven design intent. Based on Planchard Ch. 2.*

![[cad3d-03-feature-tree-and-3d-operations.webp|420]]
*Extrude, Revolve, Sweep, Loft, Feature Tree order, and Rollback Bar. Based on Planchard Ch. 3-4.*

## 2. Formulas

**Topology, Volume, Mass**

$$V - E + F - R = 2(S - G)$$

- $V$ vertices, $E$ edges, $F$ faces, $R$ inner loops, $S$ shells, $G$ genus (through-holes). No holes ($S=1,G=0,R=0$): $V-E+F=2$.
- Rectangular **through-hole**: $+8V, +12E, +4F, +2R, +1G$. Rectangular **blind pocket**: $+8V, +12E, +5F, +1R, +0G$.
- $V_{\text{net}}=V_{\text{base}}+\sum V_{\text{add}}-\sum V_{\text{cut}}$ ($1\text{ m}^3=10^9\text{ mm}^3$); $m=\rho V$ ($\text{kg}$).

**Sketch DOF, Revolve, Draft**

- Unconstrained 2D DOF: point $2$, line $4$, circle $3$, arc $5$.
- Removed DOF: `Coincident` $-2$; `Horizontal`/`Vertical`/`Parallel`/`Perpendicular`/`Tangent`/`Equal`, driving dimension, or equation $-1$.
- Pappus-Guldinus ($360^\circ$ revolve): $V=2\pi\bar{r}A$ ($\bar{r}$ centroid radius, $A$ area).
- Draft runout: $\Delta r=h\tan\alpha$; cylindrical diameter change $=2\Delta r$.
- Circular pattern angle: $\Delta\theta=360^\circ/n$.

**Assembly DOF ($6$ per free body; fixed base $=0$)**

| Mate | DOF removed | Relation |
| :---- | :---- | :---- |
| Coincident (plane) | $3$ ($1$ axial after Concentric) | Face contact |
| Concentric | $4$ ($T_x,T_y,R_x,R_y$) | Leaves $T_z,R_z$ |
| Parallel | $2$ ($R_x,R_y$) | Orientation locked |
| Perpendicular / Tangent | $1$ | Single constraint |
| Distance / Angle / Lock | $3$ / $2$ / $6$ | Gap / tilt / welded |
| Gear mate | $1$ coupling | $N_2=N_1(Z_1/Z_2)$ |
| Rack-and-Pinion | $1$ coupling | $s=\pi D_p N$ |
| Screw mate | $1$ coupling | $s=NL,\ L=n_{\text{starts}}p$ |

![[cad3d-04-assembly-dof-and-mates.webp|420]]
*Six DOF reduced to one rotation DOF via Concentric and Coincident mates. Based on Planchard Ch. 7.*

**Clearance, Interference, Composite CG**

$$c_r=\frac{D_{\text{bore}}-d_{\text{shaft}}}{2},\qquad V_{\text{interf}}=\frac{\pi}{4}(d_{\text{shaft}}^2-d_{\text{bore}}^2)w,\qquad \bar{x}=\frac{\sum m_i x_i}{\sum m_i}$$

- $c_r>0$: clearance; $c_r<0$: interference ($\text{mm}$). $w$: axial overlap ($\text{mm}$). $m_i$: mass ($\text{kg}$), $x_i$: centroid ($\text{mm}$).

![[cad3d-06-interference-clearance-cg.webp|420]]
*Radial clearance versus interference overlap, and composite assembly CG. Based on Planchard Ch. 7.*

## 3. Worked answers

**1. Euler-Poincare & CSG mass** ($\rho=7870\text{ kg/m}^3$, $120\times80\times40\text{ mm}$ block, $30\times30\text{ mm}$ through-hole, $40\times25\times15\text{ mm}$ blind pocket)

- Base: $V_0=8, E_0=12, F_0=6, S=1, G=0, R=0$.
- Through-hole: $V_1=16, E_1=24, F_1=10, R_1=2, G=1$.
- Blind pocket: $V=24, E=36, F=15, R=3, S=1, G=1$.
- Check: $24-36+15-3=0$ and $2(1-1)=0$ (valid).
- $V_{\text{net}}=384{,}000-36{,}000-15{,}000=333{,}000\text{ mm}^3=\boxed{333.0\text{ cm}^3}$.
- $m=(7870)(333{,}000\times10^{-9})=\boxed{2.62\text{ kg}}$.

**2. 2D sketch DOF & design intent** ($4$ lines, $1$ circle; $4$ corner `Coincident`, $2H$, $2V$, $1$ origin `Coincident`; $W,H$ and $x_c=W/2,y_c=H/2,D=0.25H$; update $W=140,H=80\text{ mm}$)

- $\text{DOF}=4(4)+1(3)-[4(2)+2+2+2]-5=19-14-5=\boxed{0}$ (fully defined).
- $x_c=140/2=\boxed{70.0\text{ mm}}$; $y_c=80/2=\boxed{40.0\text{ mm}}$; $D=0.25(80)=\boxed{20.0\text{ mm}}$.

**3. Revolved flanged hub & draft** ($\rho=7150\text{ kg/m}^3$, $D_f=120,t_f=18,D_b=64,h_b=42,D_{\text{bore}}=32\text{ mm}$; $6$ holes $d_h=10\text{ mm}$; $2^\circ$ boss draft)

- Flange: $A_1=(44.0)(18.0)=792.00\text{ mm}^2$, $r_1=38.00\text{ mm}$.
- Boss: $A_2=(16.0)(42.0)=672.00\text{ mm}^2$, $r_2=24.00\text{ mm}$.
- $\bar{r}=[(792.00)(38.00)+(672.00)(24.00)]/1464.00=31.5738\text{ mm}$.
- $V_{\text{rev}}=2\pi(31.5738)(1464.00)=290{,}433.96\text{ mm}^3$.
- $V_{\text{holes}}=6(\pi/4)(10.0)^2(18.0)=8482.30\text{ mm}^3$.
- $V_{\text{net}}=290{,}433.96-8482.30=281{,}951.66\text{ mm}^3=\boxed{281.95\text{ cm}^3}$.
- $m=(7150)(281{,}951.66\times10^{-9})=\boxed{2.02\text{ kg}}$.
- $\Delta r=42.0\tan2^\circ=\boxed{1.47\text{ mm}}$; $D_{\text{top}}=64.0-2(1.4667)=\boxed{61.07\text{ mm}}$.

**4. Screw-jack DOF & travel** (fixed base; $Z_1=18,Z_2=54$; double-start $p=4.0\text{ mm}$; $N_1=12\text{ rev}$)

- Uncoupled DOF $=0+1+1+1=3$; $\text{DOF}_{\text{assy}}=3-1-1=\boxed{1\text{ DOF}}$.
- $N_2=12(18/54)=4.00\text{ rev}$.
- $L=2(4.0)=8.0\text{ mm/rev}$; $s=(4.00)(8.0)=\boxed{32.0\text{ mm}}$.

**5. Clearance, CG & interference** (housing $\rho_1=7200,D_o=110.0,D_b=50.00,L_1=80.0\text{ mm}$; shaft $\rho_2=7850,d_s=49.94,L_2=180.0\text{ mm}$; collar $d_c=49.50,w_c=16.0\text{ mm}$)

- $c_r=(50.00-49.94)/2=\boxed{0.030\text{ mm}}$.
- $V_1=(\pi/4)(110.0^2-50.00^2)(80.0)=603{,}185.79\text{ mm}^3$; $m_1=4.3429\text{ kg}$; $x_1=40.0\text{ mm}$.
- $V_2=(\pi/4)(49.94^2)(180.0)=352{,}581.45\text{ mm}^3$; $m_2=2.7678\text{ kg}$; $x_2=90.0\text{ mm}$.
- $m_{\text{tot}}=4.3429+2.7678=\boxed{7.11\text{ kg}}$; $\bar{x}=[(4.3429)(40.0)+(2.7678)(90.0)]/7.1107=\boxed{59.46\text{ mm}}$.
- $V_{\text{interf}}=(\pi/4)(49.94^2-49.50^2)(16.0)=\boxed{549.8\text{ mm}^3}$.

## 4. Traps

1. **Wireframe mass:** No closed volume, so mass, CG, and interference are undefined.
2. **CSG Difference order:** $A-B\neq B-A$.
3. **Pocket vs. through-hole genus:** Blind pocket adds $+1R,0G$; through-hole adds $+2R,+1G$.
4. **Volume conversion:** $\text{mm}^3\to\text{m}^3$ multiplies by $10^{-9}$, not $10^{-6}$.
5. **Unanchored sketches:** Width and height alone leave $2$ translational DOF ($T_x,T_y$) until anchored to the origin.
6. **Revolve crossing axis:** Keep the half-profile strictly on one side of the axis.
7. **Shell before Fillet:** Apply Fillet before Shell for uniform wall thickness ($R_{\text{in}}=R_{\text{out}}-t$).
8. **Draft diameter factor:** $\Delta r=h\tan\alpha$ acts on both sides, so diameter changes by $2h\tan\alpha$.
9. **Double-counted mate DOF:** After Concentric ($-4$), planar Coincident removes only $1$ DOF ($T_z$), not $3$.
10. **Duplicate Concentric mates:** Slight hole-spacing mismatch over-constrains; use Concentric + Parallel or Slot.
11. **Multi-start lead:** Screw travel uses lead $L=n_{\text{starts}}p$, not pitch $p$.
12. **Circular references:** Route both parts downward to one master skeleton sketch.
13. **Default density:** Leaving steel at $1000\text{ kg/m}^3$ causes nearly an 8x mass error.
14. **CG by volume:** Weight centroids by mass ($m_i=\rho_i V_i$), never by volume, when densities differ.
15. **Manual BOM edits:** Overwriting quantities breaks associativity; change part counts in the assembly.
