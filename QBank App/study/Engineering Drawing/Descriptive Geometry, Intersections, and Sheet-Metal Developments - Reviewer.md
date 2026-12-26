---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Projections, sections & working drawings"
drill: edraw-descriptive-geometry-intersections
lesson: "Descriptive Geometry, Intersections, and Sheet-Metal Developments"
board-subject: MD
tags:
  - engineering-drawing
  - descriptive-geometry
  - sheet-metal
  - reviewer
---
# Descriptive Geometry, Intersections, and Sheet-Metal Developments - Reviewer

> [!abstract] What this lesson asks for
> - Test whether crossing 3D lines intersect or are skew, determine visibility, and find true length and slope.
> - Compute shortest skew-line clearance, line-to-plane angle, and dihedral or press-brake bend angles.
> - Construct centered and offset cylinder-to-cylinder saddle intersections with the double-visibility rule.
> - Develop mitered elbows, oblique cylinders, eccentric conical reducers, and square-to-round transitions.
> - Compute sheet-metal bend allowance, outside setback, bend deduction, flat blank length, and seam/hem allowances.

Full treatment and complete derivations: [[Descriptive Geometry, Intersections, and Sheet-Metal Developments]].

## 1. Terms

- **Folding line (`H/F`, `F/1`, `1/2`):** Reference line between adjacent orthographic views; perpendicular projectors connect corresponding points across it.
- **Skew lines:** Non-parallel, non-intersecting 3D lines whose apparent crossings in two adjacent views do not align on the same projector.
- **Visibility test (third-angle):** Inspect the adjacent view at a crossing; the line closer to `H/F` is visible (higher $z$ in Top view, smaller $y$ in Front view).
- **Revolution vs. auxiliary view:** Auxiliary views move the viewer to see true length ($TL$) or true size; revolution swings the object until parallel to a principal plane.
- **Strike and dip:** Strike is the bearing of a horizontal line in a plane; dip is the acute angle between the plane and the horizontal plane.
- **Edge view / point view:** An edge view projects a plane as a line (sighting along a $TL$ line in the plane). A point view projects a line as a dot.
- **Dihedral angle ($\phi_{\text{int}}$):** True angle between intersecting planes, seen where their intersection edge shows as a point view; its supplement is the bend angle.
- **Double-visibility rule:** An intersection segment is solid only on visible faces of both solids in that view.
- **Right section:** Cross-section perpendicular to parallel elements of an oblique prism or cylinder; serves as the stretchout baseline.
- **Development methods:** **Parallel-line** for prisms and cylinders; **radial-line** for pyramids and cones; **triangulation** for transitions like square-to-round ducts.
- **Gores and zones:** Approximate sphere developments slicing along meridians (gores) or parallel circles (zones).
- **Neutral axis and $K$-factor:** Unstretched layer inside a bent sheet; $K$ places it from the inside face as a fraction of thickness $t$.
- **Shop allowances:** Grooved lock seam adds $3W$ ($1.5W$ per edge); Pittsburgh lock uses a $25\text{ to }32\text{ mm}$ pocket and $6\text{ to }9\text{ mm}$ male edge; a single hem folds an edge flat.

![[ed3-01-skew-lines-visibility-and-revolution.webp|420]]
*(a) Third-angle Top/Front visibility test for skew rods AB and CD; (b) cone-of-revolution construction for TL and slope. Section 1.2.*

## 2. Formulas

- **True length & slope:** $H=\sqrt{\Delta x^2+\Delta y^2}$, $TL=\sqrt{H^2+\Delta z^2}$, $\tan\alpha=\Delta z/H$ (m or mm).
- **Skew-line clearance** ($\mathbf{u}=P_2-P_1$, $\mathbf{v}=Q_2-Q_1$, $\mathbf{w}_0=Q_1-P_1$):
$$d_{\min}=\frac{|\mathbf{w}_0\cdot(\mathbf{u}\times\mathbf{v})|}{\|\mathbf{u}\times\mathbf{v}\|}$$
- **Line-to-plane angle $\psi$:** $\sin\psi=\frac{|\mathbf{u}\cdot\mathbf{n}|}{\|\mathbf{u}\|\|\mathbf{n}\|}$ ($\mathbf{n}$: plane normal).
- **Interior dihedral angle** (inward normals $\mathbf{n}_1,\mathbf{n}_2$):
$$\phi_{\text{int}}=180^\circ-\arccos\left(\frac{\mathbf{n}_1\cdot\mathbf{n}_2}{\|\mathbf{n}_1\|\|\mathbf{n}_2\|}\right), \quad \theta_{\text{bend}}=180^\circ-\phi_{\text{int}}$$

![[ed3-02-skew-clearance-and-dihedral.webp|420]]
*(a) Edge view giving skew-pipe clearance $d_{\min}=0.995\text{ m}$; (b) point view along the hopper hip edge giving $\phi_{\text{int}}=101.02^\circ$. Section 2.4.*

- **Cylinder-cylinder saddle** (header $R=D/2$, branch $r=d/2$, offset $e$, $e+r\le R$):
$$z(\theta)=\sqrt{R^2-(e+r\sin\theta)^2}, \quad L(\theta)=H_{\text{top}}-z(\theta)$$
Centered max drop: $\Delta z_{\max}=R-\sqrt{R^2-r^2}$.
- **$N$-piece mitered elbow** (turn angle $\Phi$ in deg, radius $R=D/2$, centerline radius $R_c$):
$$\alpha_m=\frac{\Phi}{2(N-1)}, \quad h_{\text{end}}(\theta)=(R_c-R\cos\theta)\tan\alpha_m, \quad h_{\text{mid}}=2h_{\text{end}}$$
Stretchout $L=\pi D$; nested height $H_{\text{nested}}=2(N-1)R_c\tan\alpha_m$.
- **Oblique cone virtual apex** (radii $R_1,R_2$, height $h$, offset $e$):
$$H_{\text{full}}=\frac{hR_1}{R_1-R_2}, \quad x_V=e\frac{H_{\text{full}}}{h}, \quad s_{1,i}=\sqrt{r_i^2+H_{\text{full}}^2}$$
12-division chord: $c=2R\sin 15^\circ$. Inner slant: $s_{2,i}=s_{1,i}(H_{\text{top}}/H_{\text{full}})$.
- **Triangulation element:** $TL=\sqrt{H^2+h^2}$ ($H$: plan length, $h$: height).

![[ed3-03-cylinder-intersection-saddle.webp|420]]
*(a) $\varnothing 120\text{ mm}$ branch on $\varnothing 200\text{ mm}$ header showing $20.0\text{ mm}$ drop; (b) branch flat-pattern profile. Section 3.3.*

- **Bend allowance, setback, and deduction** ($\theta$ from flat in deg, inside radius $R_i$, thickness $t$ in mm):
$$BA=\frac{\pi\theta}{180^\circ}(R_i+Kt), \quad OSSB=(R_i+t)\tan(\theta/2), \quad BD=2\cdot OSSB-BA$$
Flat blank length: $L_{\text{flat}}=\sum L_{\text{outside}}-\sum BD_i$ (plus hems and seams).

![[ed3-07-bend-allowance-and-seams.webp|420]]
*(a) $90^\circ$ bend section labeling $R_i$, $t$, neutral axis $r_n$, $OSSB$, and $BA$; (b) shop seams and hems. Section 7.2.*

## 3. Worked answers

### 1. Skew-line visibility and revolution
$A(0,0,2.8)$, $B(4,3,1.2)$, $C(0,3,1.6)$, $D(4,0,4.0)$ (m).
Top crossing: $3t=3-3t\implies t=s=0.50$, $x=2.00\text{ m}$, $y=1.50\text{ m}$.
$z_{AB}=2.00\text{ m}$, $z_{CD}=2.80\text{ m}$ ($z_{CD}>z_{AB}$: skew; **$CD$ visible in Top**).
Front crossing: $2.8-1.6t=1.6+2.4t\implies t=s=0.30$, $x=1.20\text{ m}$, $z=2.32\text{ m}$.
$y_{AB}=0.90\text{ m}$, $y_{CD}=2.10\text{ m}$ ($y_{AB}<y_{CD}$: **$AB$ visible in Front**).
$H_{CD}=\sqrt{4^2+(-3)^2}=5.00\text{ m}$, $\Delta z_{CD}=2.40\text{ m}$.
$TL_{CD}=\sqrt{5.00^2+2.40^2}=\boxed{5.55\text{ m}}$; $\alpha_{CD}=\arctan(2.40/5.00)=\boxed{25.64^\circ}$.

### 2. Skew-pipe clearance and hopper dihedral
$\mathbf{u}=\langle 4,2,2\rangle$, $\mathbf{v}=\langle 4,-2,-1\rangle$, $\mathbf{w}_0=\langle 0,3,1\rangle$ m; OD $=200\text{ mm}$ ($R=0.10\text{ m}$).
$\mathbf{n}=\mathbf{u}\times\mathbf{v}=\langle 2,12,-16\rangle\text{ m}^2$, $\|\mathbf{n}\|=\sqrt{404}=20.100\text{ m}^2$.
$d_{\min}=|20.0|/20.100=\boxed{0.995\text{ m}}$; gap $=0.995-0.20=\boxed{0.795\text{ m}}$.
Hopper normals: $\mathbf{n}_1=\langle 0,1,0.4\rangle$, $\mathbf{n}_2=\langle -1,0,0.6\rangle$.
$\theta_{\text{bend}}=\arccos\frac{0.2400}{(1.0770)(1.1662)}=\boxed{78.98^\circ}$; $\phi_{\text{int}}=180^\circ-78.98^\circ=\boxed{101.02^\circ}$.

### 3. Cylinder-to-cylinder saddle
$R=100\text{ mm}$, $r=60\text{ mm}$, $H_{\text{top}}=180\text{ mm}$.
Centered ($e=0$): $z(90^\circ)=\sqrt{100^2-60^2}=80.00\text{ mm}$, $\Delta z_{\max}=100-80=\boxed{20.00\text{ mm}}$.
Offset ($e=25\text{ mm}$): $y_{\max}=85.0\text{ mm}<100\text{ mm}$; $z_{\min}=\sqrt{100^2-85^2}=52.68\text{ mm}$.
$L_{\max}=180.0-52.68=\boxed{127.32\text{ mm}}$.
Crown ($y=0$): $\sin\theta=-25/60\implies\theta=\boxed{204.62^\circ, 335.38^\circ}$ ($L_{\min}=80.00\text{ mm}$).

### 4. Four-piece $90^\circ$ mitered elbow
$N=4$, $\Phi=90^\circ$, $D=300\text{ mm}$ ($R=150\text{ mm}$), $R_c=450\text{ mm}$.
$\alpha_m=90^\circ/[2(4-1)]=\boxed{15.00^\circ}$; $L=\pi(300)=\boxed{942.48\text{ mm}}$.
End: throat $(450-150)\tan 15^\circ=\boxed{80.38\text{ mm}}$; CL $\boxed{120.58\text{ mm}}$; heel $\boxed{160.77\text{ mm}}$.
Middle gore: double end ($160.77, 241.15, 321.54\text{ mm}$).
Nested sheet: $H_{\text{nested}}=6(120.577)=\boxed{723.46\text{ mm}}$; blank $\boxed{942.48\times 723.46\text{ mm}}$.

![[ed3-04-mitered-elbow-development.webp|420]]
*(a) 4-piece $90^\circ$ elbow elevation; (b) zero-waste nested blank ($942.48\times 723.46\text{ mm}$). Section 4.3.*

### 5. Flat-bottom eccentric conical reducer
$R_1=120\text{ mm}$, $R_2=60\text{ mm}$, $h=200\text{ mm}$, $e=60\text{ mm}$.
$H_{\text{full}}=200(120)/(120-60)=\boxed{400.0\text{ mm}}$; $x_V=60(400/200)=\boxed{120.0\text{ mm}}$.
Chords: $c_1=2(120)\sin 15^\circ=\boxed{62.12\text{ mm}}$; $c_2=2(60)\sin 15^\circ=\boxed{31.06\text{ mm}}$.
$0^\circ$: $s_1=\boxed{400.00\text{ mm}}$ ($s_2=200.00\text{ mm}$); $180^\circ$: $s_1=\sqrt{240^2+400^2}=\boxed{466.48\text{ mm}}$ ($s_2=233.24\text{ mm}$).

![[ed3-05-oblique-cone-development.webp|420]]
*(a) Eccentric conical reducer with apex at $(120,400)\text{ mm}$; (b) asymmetric radial-line pattern. Section 5.3.*

### 6. Square-to-round transition and bent channel
Transition ($400\text{ mm}$ square, $r=125\text{ mm}$, $h=300\text{ mm}$):
$TL_{S1}=\sqrt{(200-125)^2+300^2}=\boxed{309.23\text{ mm}}$; $c=2(125)\sin 15^\circ=\boxed{64.70\text{ mm}}$.
$TL_{A1}=\sqrt{200^2+309.233^2}=\boxed{368.27\text{ mm}}$.

Channel ($t=2.0\text{ mm}$, $R_i=3.0\text{ mm}$, $K=0.38$, two $90^\circ$ bends, outside $80/120/80\text{ mm}$):
$BA=(\pi/2)(3.0+0.38\times 2.0)=\boxed{5.906\text{ mm}}$; $OSSB=(3+2)\tan 45^\circ=\boxed{5.000\text{ mm}}$.
$BD=2(5.000)-5.906=\boxed{4.094\text{ mm}}$; $L_{\text{flat}}=280-2(4.094)=\boxed{271.81\text{ mm}}$.
With $10\text{ mm}$ hem and $3W=18\text{ mm}$ seam: $L_{\text{total}}=\boxed{299.81\text{ mm}}$.

## 4. Traps

- **One-view crossings:** Lines intersect only when crossings in both adjacent views align on the same projector.
- **Reversed visibility:** Always inspect the adjacent view; the line closer to `H/F` is visible.
- **Vertical gap vs. $d_{\min}$:** $|z_1-z_2|$ at the top crossing is always $\ge d_{\min}$.
- **Cosine for line-to-plane angle:** Use $\sin\psi=|\mathbf{u}\cdot\mathbf{n}|/(\|\mathbf{u}\|\|\mathbf{n}\|)$, not $\cos\psi$.
- **Double visibility:** Draw an intersection curve solid only on visible faces of both solids.
- **Offset branch tangents:** Fixed $30^\circ$ stations miss the crown ($y=0$) and tangents ($y=e\pm r$).
- **Elbow miter divisor:** Divide $\Phi$ by $2(N-1)$, not $N$ (4-piece $90^\circ$ elbow: $15^\circ$, not $22.5^\circ$).
- **Oblique stretchout:** Use a right section perpendicular to the elements, never the base perimeter.
- **Foreshortened heights:** Project cut points horizontally onto a $TL$ edge before swinging arcs.
- **Oblique cone formula:** Never apply $\theta=360^\circ(R_1/s_1)$ to an oblique cone; triangulate station by station.
- **Adding $BA$ to outside legs:** Subtract $BD$ from outside dimensions; add $BA$ only to straight flat legs.
- **Included vs. bend angle:** $BA$ and $OSSB$ use the bend angle $\theta$ from flat ($180^\circ$ minus included angle).
