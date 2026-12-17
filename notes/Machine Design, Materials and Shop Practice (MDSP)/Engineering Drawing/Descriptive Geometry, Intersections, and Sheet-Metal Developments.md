---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Descriptive Geometry, Intersections, and Sheet-Metal Developments"
needs:
  - "[[Projections, sections & working drawings]]"
subtopic:
  - Descriptive Geometry
  - Auxiliary Views
  - Intersections and Developments
concepts:
  - folding-line notation and skew-line visibility testing
  - true length and slope by revolution versus auxiliary projection
  - plane strike, dip, edge view, true size, and line-plane piercing points
  - shortest distance between skew lines and dihedral angle between planes
  - cutting-plane and edge-piercing intersections of prisms, cylinders, and cones
  - parallel-line development of oblique prisms, truncated cylinders, and mitered elbows
  - radial-line development of pyramids, right cones, and oblique eccentric cones
  - triangulation of square-to-round duct transition pieces
  - approximate sphere developments using gores and zones
  - sheet-metal bend allowance, K-factor, bend deduction, seams, and hems
sources:
  - "Giesecke et al., Technical Drawing with Engineering Graphics, 15th ed., Ch. 8, 13"
  - "French, Vierck & Foster, Engineering Drawing and Graphic Technology, 14th ed., Ch. 9-10"
  - "Pare, Loving, Hill & Pare, Descriptive Geometry, 9th ed., Ch. 1-14"
  - "ASME Y14.3; ISO 5456-2; SMACNA HVAC Duct Construction Standards"
status: unread
board-subject: MD
tags:
  - engineering-drawing
  - descriptive-geometry
  - sheet-metal
  - reading-pack
semester: 1st Year - 2nd Semester
---

# Descriptive Geometry, Intersections, and Sheet-Metal Developments

> [!abstract] Overview
> - **Section 1** builds on the auxiliary-view chain from [[Projections, sections & working drawings]] to test whether two crossing lines collide or are skew, determine visibility in orthographic views, and find true length and slope by revolution.
> - **Section 2** solves 3D spatial problems involving planes and lines: strike and dip, line-plane piercing points, shortest clearance between skew pipes, and dihedral angles between intersecting chute plates.
> - **Section 3** constructs lines of intersection where prisms, cylinders, and cones meet, including centered and offset cylinder-to-cylinder tee branches.
> - **Section 4** develops prisms, truncated cylinders, multi-piece mitered HVAC elbows, and oblique cylinders using parallel-line layout and right sections.
> - **Section 5** applies radial-line layout to truncated pyramids, obliquely cut right cones, and eccentric flat-bottom conical reducers.
> - **Section 6** lays out non-conical transition pieces (square-to-round ducts) by triangulation and introduces approximate gore and zone layouts for spheres.
> - **Section 7** bridges ideal zero-thickness flat patterns to shop fabrication using bend allowance, K-factor, bend deduction, seams, and hems.
> - **Section 8, Board-Exam Solving Guide, and Appendices A-C** provide folded self-checks, 3-minute exam workflows, a grouped formula sheet, board traps, and source-to-figure mappings.

**Sources.** Giesecke et al., *Technical Drawing with Engineering Graphics*, 15th ed. (`Giesecke Ch. 8, 13`); French, Vierck & Foster, *Engineering Drawing and Graphic Technology*, 14th ed. (`French Ch. 9-10`); Pare, Loving, Hill & Pare, *Descriptive Geometry*, 9th ed. (`Pare Ch. 1-14`); ASME Y14.3 and ISO 5456-2 (`ASME Y14.3`); SMACNA *HVAC Duct Construction Standards* (`SMACNA`).

**How to read this pack.** Sections 1 and 2 establish spatial geometry rules and vector cross-checks. Section 3 focuses on 3D intersection curves. Sections 4 through 6 cover the three sheet-metal flat-pattern methods (parallel-line, radial-line, and triangulation), and Section 7 adds real sheet-thickness allowances. Work through all seven examples with a calculator; every numerical result also maps to a graphical drafting construction.

**Assumed background.** Third-angle orthographic projection, folding lines (`H/F`, `F/1`, `1/2`), basic primary and secondary auxiliary views, and the right-cone frustum formula from [[Projections, sections & working drawings]], plus line types and sheet standards from [[Engineering drawing & standards]].

## 1. Reference planes, visibility of skew lines, and revolution vs. auxiliary methods

In a boiler house or process-piping rack, diagonal steam headers and structural cross-braces cross each other in both the plan drawing and the front elevation. Looking at a single orthographic view cannot tell a field engineer whether two diagonal pipes physically collide or pass safely past one another, nor which pipe runs in front when welding a support clip. Descriptive geometry answers both questions directly from the two adjacent principal views before a single piece of steel is cut. *(Pare Ch. 1-3; Giesecke Ch. 8)*

### 1.1 Folding-line notation and the visibility test for skew lines

Every descriptive geometry construction rests on the **folding-line convention** introduced in [[Projections, sections & working drawings]]: the horizontal plane `H` (top view) and frontal plane `F` (front view) meet along the reference line `H/F`. Any point $P(x, y, z)$ projects onto `H` as $p_H$ (carrying width $x$ and depth $y$ measured away from `H/F`) and onto `F` as $p_F$ (carrying width $x$ and elevation $z$ measured down from `H/F`). Because both views share the same $x$-coordinate, $p_H$ and $p_F$ must lie on the exact same vertical projector perpendicular to `H/F`. *(Pare Ch. 1; French Ch. 9)*

> [!info] Intersecting vs. Skew Lines
> **Intersecting lines** share a common point in 3D space; their apparent crossing points in any two adjacent orthographic views must align on the exact same projector perpendicular to the folding line.
>
> **Skew lines** are non-parallel lines that do not intersect in 3D space. Their apparent crossings in adjacent orthographic views do **not** align on a common projector.
>
> *(Pare Ch. 2; Giesecke Ch. 8)*

Once two lines are confirmed to be skew, the **apparent-crossing visibility test** identifies which line passes in front or on top in each view without sketching in 3D:
1. **Visibility in the Top (`H`) view:** Locate the apparent crossing point where the two lines cross in the top view. Drop a vertical projector straight down to the front (`F`) view. The line struck **first** (closest to `H/F`, meaning **higher elevation $z$**) is **visible on top** in the top view.
2. **Visibility in the Front (`F`) view:** Locate the apparent crossing point in the front view. Project straight up to the top (`H`) view. The line struck **first** (closest to `H/F`, meaning **closer to the front viewer**) is **visible in front** in the front view. *(Pare Ch. 2; French Ch. 9)*

> [!tip] Quick fact
> **Visibility always comes from the adjacent view:** You cannot judge depth from the front view alone or elevation from the top view alone. In third-angle projection, whichever line lies **closer to the `H/F` folding line** in the adjacent view is the one visible at the crossing.

### 1.2 True length and true slope by revolution vs. auxiliary projection

In [[Projections, sections & working drawings]], true length ($TL$) and true slope ($\alpha$) of an oblique line were found by placing an auxiliary elevation folding line `H/1` parallel to the line in the top view. **Revolution** obtains the exact same $TL$ and $\alpha$ without adding an auxiliary view so the layout stays compact on the original drawing sheet. *(Giesecke Ch. 8; Pare Ch. 4)*

To revolve an oblique line $CD$ into true length in the front view:
1. Hold one endpoint ($C$) fixed as a **vertical axis of revolution** (appearing as a point in the top view and a vertical line through $c_F$ in the front view).
2. In the **top view**, swing the other endpoint $d_H$ along a circular arc of radius equal to the horizontal plan length $H = \sqrt{\Delta x^2 + \Delta y^2}$ until the line $c_H d_{Hr}$ lies **parallel to the `H/F` folding line**.
3. Because every point revolving around a vertical axis keeps a constant elevation $z$, the front-view endpoint $d_F$ moves strictly **horizontally** until it meets the vertical projector dropped from $d_{Hr}$ at $d_{Fr}$.
4. The segment $c_F d_{Fr}$ now lies parallel to the frontal plane, so it displays the **true length $TL$** and the **true slope angle $\alpha$** directly in the front view. *(Pare Ch. 4; French Ch. 9)*

The geometric path traced by the revolving line is a right circular cone whose axis is vertical, base radius is $H$, and slant height is $TL$. When laying out sheet-metal transitions in Section 6, this exact cone-of-revolution principle lets a drafter read dozens of true lengths off one compact right-triangle diagram.

![[ed3-01-skew-lines-visibility-and-revolution.webp|480]]
*(a) Third-angle orthographic visibility test for skew tie rods AB and CD in Worked Example 1; (b) cone-of-revolution construction placing rod CD parallel to the frontal plane to read true length TL = 5.55 m and true slope 25.64 degrees. Based on Pare Ch. 2 and Ch. 4.*

| Feature | Auxiliary-View Method | Revolution Method |
|---|---|---|
| **Movement** | Observer moves to a new projection plane (`H/1`); object stays fixed | Object rotates around an axis perpendicular to a principal plane; observer stays fixed |
| **Drawing space** | Requires extra sheet space outside the principal views | Stays inside the existing principal views (compact) |
| **Best shop use** | Complex parts with holes, slots, or multiple faces (machining prints) | Single lines, slant edges of pyramids/cones, and triangulation true-length diagrams |
| **True slope angle $\alpha$** | Measured in any elevation auxiliary view projected from `H` | Measured in `F` or `P` after revolving around a **vertical** axis |

*(Giesecke Ch. 8; Pare Ch. 4)*

> [!example] Worked Example 1. Skew-Line Visibility Test and True Length by Revolution
> **Problem.** Two straight steel tie rods run across an equipment bay with 3D coordinates (East $x$, North $y$, Elevation $z$ in meters): rod $AB$ connects $A(0.0, 0.0, 2.8)$ to $B(4.0, 3.0, 1.2)$, and rod $CD$ connects $C(0.0, 3.0, 1.6)$ to $D(4.0, 0.0, 4.0)$. (a) Prove analytically and graphically that $AB$ and $CD$ are skew lines rather than intersecting lines. (b) Determine which rod is visible at the apparent crossing in the top view and in the front view. (c) Using the revolution relations, find the true length $TL$ and true slope angle $\alpha$ of rod $CD$. *(Standard descriptive geometry problem based on Pare Ch. 2 and Ch. 4)*
>
> **Basis.** Parametric equations $\mathbf{r}_{AB}(t) = A + t(B-A)$ and $\mathbf{r}_{CD}(s) = C + s(D-C)$ with $0 \le t, s \le 1$; third-angle projection where smaller $y$ is closer to the front viewer (`H/F` line) and larger $z$ is higher.
>
> **Step 1. Locate the apparent crossing in the Top (`H`) view ($x$-$y$ plane)**
> $$x_{AB}(t) = 4.0t, \quad y_{AB}(t) = 3.0t \qquad x_{CD}(s) = 4.0s, \quad y_{CD}(s) = 3.0 - 3.0s$$
> Setting $x_{AB} = x_{CD}$ gives $t = s$. Setting $y_{AB} = y_{CD}$ gives:
> $3.0t = 3.0 - 3.0t \implies 6.0t = 3.0 \implies t = s = 0.50$
> Apparent top-view crossing coordinates: $x = 2.00\text{ m}$, $y = 1.50\text{ m}$.
>
> **Step 2. Check elevations $z$ at $x = 2.00\text{ m}$ (tests collision and top-view visibility)**
> $z_{AB}(0.50) = 2.8\text{ m} + (0.50)(1.2 - 2.8)\text{ m} = 2.8\text{ m} - 0.80\text{ m} = 2.00\text{ m}$
> $z_{CD}(0.50) = 1.6\text{ m} + (0.50)(4.0 - 1.6)\text{ m} = 1.6\text{ m} + 1.20\text{ m} = 2.80\text{ m}$
> Because $z_{CD} = 2.80\text{ m} \neq z_{AB} = 2.00\text{ m}$, the rods do **not** intersect; they are **skew lines**. Because $z_{CD} > z_{AB}$, **rod $CD$ is higher and is visible on top** in the top view (by $0.80\text{ m}$ vertical clearance at that crossing).
>
> **Step 3. Locate the apparent crossing in the Front (`F`) view ($x$-$z$ plane) and test visibility**
> Setting $x_{AB} = x_{CD}$ gives $t = s$. Setting $z_{AB} = z_{CD}$ gives:
> $2.8 - 1.6t = 1.6 + 2.4t \implies 4.0t = 1.2 \implies t = s = 0.30$
> Apparent front-view crossing: $x = 4.0(0.30) = 1.20\text{ m}$, $z = 2.8 - 1.6(0.30) = 2.32\text{ m}$.
> Note that $x_{\text{front}} = 1.20\text{ m} \neq x_{\text{top}} = 2.00\text{ m}$; the crossings do not align on a vertical projector.
> Projecting up to the top view at $t = s = 0.30$:
> $y_{AB}(0.30) = 3.0(0.30)\text{ m} = 0.90\text{ m}$
> $y_{CD}(0.30) = 3.0 - 3.0(0.30)\text{ m} = 2.10\text{ m}$
> Because $y_{AB} = 0.90\text{ m} < y_{CD} = 2.10\text{ m}$, **rod $AB$ is closer to the front viewer and is visible in front** in the front view.
>
> **Step 4. True length $TL$ and true slope $\alpha$ of rod $CD$ by revolution**
> Horizontal plan length (revolution radius around vertical axis at $C$):
> $$H_{CD} = \sqrt{(4.0 - 0.0)^2 + (0.0 - 3.0)^2} = \sqrt{16.0 + 9.0}\text{ m} = 5.00\text{ m}$$
> Vertical rise: $\Delta z_{CD} = 4.0\text{ m} - 1.6\text{ m} = 2.40\text{ m}$.
> $$TL_{CD} = \sqrt{H_{CD}^2 + \Delta z_{CD}^2} = \sqrt{(5.00\text{ m})^2 + (2.40\text{ m})^2} = \sqrt{25.00 + 5.76}\text{ m} = \sqrt{30.76}\text{ m} = 5.55\text{ m}$$
> $$\alpha_{CD} = \arctan\left(\frac{\Delta z_{CD}}{H_{CD}}\right) = \arctan\left(\frac{2.40\text{ m}}{5.00\text{ m}}\right) = \arctan(0.4800) = 25.64^\circ$$
>
> > [!success] Answer
> > **(a)** Skew lines (top crossing at $x = 2.00\text{ m}$ has $z_{CD} = 2.80\text{ m} \neq z_{AB} = 2.00\text{ m}$; front crossing sits at $x = 1.20\text{ m}$); **(b)** Top view: **$CD$ visible**; Front view: **$AB$ visible**; **(c)** $TL_{CD} = 5.55\text{ m}$, $\alpha_{CD} = 25.64^\circ$.

## 2. Lines, planes, and spatial clearance problems

Sheet-metal hoppers, conveyor chutes, and roof-penetrating exhaust stacks all reduce to intersections and angles between flat plates and straight pipes in 3D space. Before fabricating a roof flashing collar or checking whether two insulated steam lines clear each other inside a pipe chase, the engineer needs four spatial quantities: the orientation of a plane (strike and dip), where a pipe pierces a plate, the minimum perpendicular clearance between two skew pipes, and the dihedral bend angle where two hopper plates meet along a hip edge. *(Pare Ch. 5-8; French Ch. 9)*

### 2.1 Representation of planes, strike, and dip

A flat plane in space is uniquely defined in four equivalent ways: (1) three non-collinear points, (2) two intersecting lines, (3) two parallel lines, or (4) a line and a point not on it. Every oblique plane is oriented relative to horizontal ground by two geological and structural parameters: **strike** and **dip**. *(Pare Ch. 5; Giesecke Ch. 8)*

> [!info] Strike and Dip of an Oblique Plane
> **Strike** is the compass bearing of any **horizontal line** lying in the plane, measured strictly in the top (`H`) view.
>
> **Dip** is the **true slope angle** (dihedral angle with the horizontal plane) measured in an elevation auxiliary view where the strike line appears as a **point view (PV)** and the plane appears as an **edge view (EV)**, together with the compass quadrant toward which the plane slopes downward (e.g., $\text{Dip } 42^\circ\text{ SE}$).
>
> *(Pare Ch. 5; French Ch. 9)*

To find strike and dip graphically: draw any horizontal line across the plane in the front view (parallel to `H/F`), project its endpoints to the top view (giving the true-length strike line and its bearing), then place folding line `H/1` perpendicular to the strike line. View `1` shows the plane as an edge view, and the angle between that edge and `H/1` is the true dip angle. *(Pare Ch. 5)*

### 2.2 Line-plane piercing point and true angle between line and plane

When a duct or structural brace passes through an inclined plate, locating the **piercing point** (the exact point where the line enters the plane) determines where to cut the opening. Two graphical methods find the piercing point:
1. **Edge-view method:** Project an auxiliary view that shows the plane as an **edge view (EV)**. Where the projected line crosses the edge view of the plane is the piercing point; project it back to the front and top views.
2. **Cutting-plane method (no auxiliary view needed):** Pass a vertical imaginary cutting plane through the given line (so the cutting plane appears as an edge coinciding with the line in the top view). Find the two points where this cutting plane intersects the perimeter edges of the given plane, project those two points to the front view, and connect them to form the **line of intersection** on the plane. Where that line of intersection crosses the given line in the front view is the piercing point $P_F$; project up to locate $P_H$. *(Pare Ch. 6; Giesecke Ch. 8)*

> [!tip] Quick fact
> **True angle between a line and a plane:** The true angle between a line and an oblique plane appears only in a view that shows **both** the plane as an **edge view (EV)** and the line in **true length (TL)**. Analytically, if the line has direction vector $\mathbf{u}$ and the plane has normal vector $\mathbf{n}$, the angle $\psi$ between the line and the plane satisfies $\sin\psi = \frac{|\mathbf{u} \cdot \mathbf{n}|}{\|\mathbf{u}\|\|\mathbf{n}\|}$ (using **sine**, not cosine, because $\mathbf{n}$ is perpendicular to the plane).

### 2.3 Shortest distance between skew lines and specialized connectors

Two skew pipes in a plant never meet, so there exists a **unique common perpendicular** segment joining them that is shorter than every other possible segment between the two lines. Its length $d_{\min}$ is the true minimum center-to-center clearance. Subtracting the two outside pipe radii ($R_1 + R_2$) plus insulation thicknesses tells the piping engineer immediately whether the pipes clash. *(Pare Ch. 7; French Ch. 9)*

Two graphical constructions find $d_{\min}$:
- **Line method:** Project a primary auxiliary view showing line 1 in **true length (TL)**, then a secondary auxiliary view showing line 1 as a **point view (PV)**. Because the common perpendicular is perpendicular to line 1, it appears in **true length** in the PV view as the perpendicular dropped from the point view of line 1 onto line 2.
- **Plane method (preferred when horizontal or grade connectors are also needed):** Through line 2, construct a plane **parallel** to line 1 (by drawing a line through any point on line 2 parallel to line 1). Project a primary auxiliary view showing that plane as an **edge view (EV)**. In this EV view, line 1 and the plane containing line 2 appear strictly **parallel**, and the perpendicular gap between them is the exact shortest distance $d_{\min}$. Projecting a secondary view perpendicular to the EV plane shows both lines crossing at the exact endpoints of the common perpendicular. *(Pare Ch. 7)*

Analytically, if line 1 passes through $P_1$ with direction vector $\mathbf{u} = P_2 - P_1$ and line 2 passes through $Q_1$ with direction vector $\mathbf{v} = Q_2 - Q_1$, the cross product $\mathbf{n} = \mathbf{u} \times \mathbf{v}$ is perpendicular to both lines, and the shortest distance is the scalar projection of $\mathbf{w}_0 = Q_1 - P_1$ onto $\mathbf{n}$:
$$d_{\min} = \frac{|(Q_1 - P_1) \cdot (\mathbf{u} \times \mathbf{v})|}{\|\mathbf{u} \times \mathbf{v}\|}$$
*(Pare Ch. 7)*

In plant piping, engineers often need a **shortest horizontal connector** (a level walkway strut between two sloped beams) or a **shortest specified-grade connector** (a gravity drain line at $2\%$ slope between two process headers). Using the plane method, once the parallel plane is in **elevation edge view (EV)** (projected from `H`), draw a line parallel to `H/1` (for horizontal) or at the specified grade angle to `H/1` (for grade) between the two lines in that EV view; projecting into the secondary view normal to the plane locates the unique crossing point of that connector. *(Pare Ch. 7)*

### 2.4 Dihedral angle between two intersecting planes

As defined in [[Projections, sections & working drawings]], the **dihedral angle** $\phi$ between two intersecting planes (such as adjacent walls of a pyramid hopper or folded steel chute) is measured in a view where their shared **line of intersection (LOI)** appears as a **point view (PV)**. Graphically, this takes at most two auxiliary views: view `1` parallel to the LOI (giving `TL` of the LOI) and view `2` perpendicular to the LOI in view `1` (giving `PV` of the LOI, where both planes reduce into straight edge views forming the angle $\phi$). *(Giesecke Ch. 8; Pare Ch. 8)*

Analytically, if two planes have unit or non-unit **inward normal vectors** $\mathbf{n}_1$ and $\mathbf{n}_2$ pointing into the interior of the hopper, the angle between the normals is $\theta_n = \arccos\left(\frac{\mathbf{n}_1 \cdot \mathbf{n}_2}{\|\mathbf{n}_1\|\|\mathbf{n}_2\|}\right)$, which equals the **exterior bend angle** on a press brake, while the **interior dihedral angle** inside the hopper is supplementary:
$$\phi_{\text{int}} = 180^\circ - \arccos\left(\frac{\mathbf{n}_1 \cdot \mathbf{n}_2}{\|\mathbf{n}_1\|\|\mathbf{n}_2\|}\right)$$
*(Pare Ch. 8)*

![[ed3-02-skew-clearance-and-dihedral.webp|480]]
*(a) Plane-method edge view showing the true shortest clearance d_min = 0.995 m between two skew steam pipes; (b) point-view construction along the shared hip edge of a rectangular hopper showing the interior dihedral angle 101.02 degrees and exterior press-brake bend angle 78.98 degrees (Worked Example 2). Based on Pare Ch. 7 and Ch. 8.*

> [!example] Worked Example 2. Skew-Pipe Minimum Clearance and Hopper Dihedral Angle
> **Problem.** **(a)** Two straight steam pipe centerlines run through a turbine room: pipe $P$ runs from $P_1(0, 0, 1.0)\text{ m}$ to $P_2(4.0, 2.0, 3.0)\text{ m}$, and pipe $Q$ runs from $Q_1(0, 3.0, 2.0)\text{ m}$ to $Q_2(4.0, 1.0, 1.0)\text{ m}$. Determine the minimum center-to-center clearance $d_{\min}$ between the two pipes, and verify whether two $\varnothing 200\text{ mm}$ insulated pipes ($R_{\text{OD}} = 0.10\text{ m}$ each) clear each other safely. **(b)** A sheet-metal hopper tapers from a $1.6\text{ m} \times 1.2\text{ m}$ horizontal top opening at $z = 1.0\text{ m}$ to a $0.4\text{ m} \times 0.4\text{ m}$ discharge at $z = 0.0\text{ m}$, centered on the $z$-axis. Compute the interior dihedral angle $\phi_{\text{int}}$ and the exterior press-brake bend angle between the Front plate and the Right plate along their shared hip edge. *(Standard descriptive geometry problem based on Pare Ch. 7-8)*
>
> **Basis.** Vector formulation of the plane method for skew lines ($d_{\min} = |\mathbf{w}_0 \cdot (\mathbf{u} \times \mathbf{v})| / \|\mathbf{u} \times \mathbf{v}\|$) and inward plate normals for dihedral angle.
>
> **Step 1. Direction vectors and cross product for pipes $P$ and $Q$**
> $\mathbf{u} = P_2 - P_1 = \langle 4.0, 2.0, 2.0 \rangle\text{ m}$
> $\mathbf{v} = Q_2 - Q_1 = \langle 4.0, -2.0, -1.0 \rangle\text{ m}$
> $\mathbf{w}_0 = Q_1 - P_1 = \langle 0.0, 3.0, 1.0 \rangle\text{ m}$
> $$\mathbf{u} \times \mathbf{v} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 4.0 & 2.0 & 2.0 \\ 4.0 & -2.0 & -1.0 \end{vmatrix} = \langle (-2.0 - (-4.0)),\; -(-4.0 - 8.0),\; (-8.0 - 8.0) \rangle = \langle 2.0,\; 12.0,\; -16.0 \rangle\text{ m}^2$$
> $$\|\mathbf{u} \times \mathbf{v}\| = \sqrt{2.0^2 + 12.0^2 + (-16.0)^2} = \sqrt{4 + 144 + 256} = \sqrt{404} = 20.100\text{ m}^2$$
>
> **Step 2. Minimum center-to-center clearance $d_{\min}$ and pipe-surface gap**
> $\mathbf{w}_0 \cdot (\mathbf{u} \times \mathbf{v}) = (0.0)(2.0) + (3.0)(12.0) + (1.0)(-16.0) = 36.0 - 16.0 = 20.0\text{ m}^3$
> $$d_{\min} = \frac{|\mathbf{w}_0 \cdot (\mathbf{u} \times \mathbf{v})|}{\|\mathbf{u} \times \mathbf{v}\|} = \frac{20.0\text{ m}^3}{20.100\text{ m}^2} = 0.995\text{ m}$$
> Clear surface-to-surface gap for two $\varnothing 200\text{ mm}$ ($R = 0.10\text{ m}$) pipes:
> $c_{\text{gap}} = 0.995\text{ m} - (0.10\text{ m} + 0.10\text{ m}) = 0.795\text{ m}$ (safe clearance).
>
> **Step 3. Inward normals of the Front and Right hopper plates**
> Front plate slopes inward by $\Delta y = +0.4\text{ m}$ over $\Delta z = -1.0\text{ m}$ (horizontal top edge along $x$: $\langle 1, 0, 0 \rangle$; slant vector $\langle 0, 0.4, -1.0 \rangle$):
> $\mathbf{n}_1 = \langle 0.0,\; 1.0,\; 0.4 \rangle \qquad \|\mathbf{n}_1\| = \sqrt{1.0^2 + 0.4^2} = \sqrt{1.16} = 1.0770$
> Right plate slopes inward by $\Delta x = -0.6\text{ m}$ over $\Delta z = -1.0\text{ m}$ (horizontal top edge along $y$: $\langle 0, 1, 0 \rangle$; slant vector $\langle -0.6, 0, -1.0 \rangle$):
> $\mathbf{n}_2 = \langle -1.0,\; 0.0,\; 0.6 \rangle \qquad \|\mathbf{n}_2\| = \sqrt{(-1.0)^2 + 0.6^2} = \sqrt{1.36} = 1.1662$
> (Check on shared hip edge $\mathbf{h} = \langle -0.6, 0.4, -1.0 \rangle$: $\mathbf{n}_1 \cdot \mathbf{h} = 0.4 - 0.4 = 0$ and $\mathbf{n}_2 \cdot \mathbf{h} = 0.6 - 0.6 = 0$.)
>
> **Step 4. Dihedral angle and press-brake bend angle**
> $\mathbf{n}_1 \cdot \mathbf{n}_2 = (0)(-1.0) + (1.0)(0) + (0.4)(0.6) = 0.2400$
> $$\theta_{\text{bend}} = \arccos\left(\frac{0.2400}{(1.0770)(1.1662)}\right) = \arccos(0.19108) = 78.98^\circ$$
> $$\phi_{\text{int}} = 180^\circ - 78.98^\circ = 101.02^\circ$$
>
> > [!success] Answer
> > **(a)** Minimum center-to-center clearance $d_{\min} = 0.995\text{ m}$ (surface gap $0.795\text{ m}$, clear of collision); **(b)** Interior dihedral angle $\phi_{\text{int}} = 101.02^\circ$, exterior press-brake bend angle $\theta_{\text{bend}} = 78.98^\circ$.

## 3. Intersections of polyhedra and curved surfaces

Whenever a cylindrical exhaust branch welds onto a larger header, a rectangular duct enters a conical cyclone separator, or two roof trusses intersect, the two 3D surfaces meet along a **line of intersection**. That curve serves two fabrication jobs: it defines the exact cutout hole burned into the main vessel, and it forms the trimmed mating edge on the branch pipe flat pattern. *(Giesecke Ch. 13; French Ch. 10)*

### 3.1 Prism-to-prism and prism-to-pyramid intersections

Two polyhedral solids (prisms and pyramids) have flat polygonal faces, so their line of intersection consists entirely of **straight-line segments** joining **piercing points** where edges of one solid pierce faces of the other. *(French Ch. 10; Giesecke Ch. 13)*

To construct a prism-to-prism intersection without missing a bend or drawing wrong hidden lines:
1. **Locate edge-piercing points:** Use an edge-view projection (usually the top view for a vertical prism) to see directly where every lateral edge of the inclined prism strikes the vertical faces of the vertical prism.
2. **Locate face-corner piercing points:** Check whether any vertical edge of the vertical prism pierces the inclined prism's faces (pass a cutting plane through that vertical edge parallel to the inclined prism's edges).
3. **Connect points in continuous perimeter order:** Number the piercing points sequentially around the cross-section of the branch prism. Connect two piercing points with a straight line **only if both points lie on the same face of solid A AND the same face of solid B**.
4. **Apply the double-visibility rule:** A segment of the line of intersection is drawn as a **visible solid line** only if it lies on a **visible face of solid A AND a visible face of solid B** in that view. If either face is hidden from the viewer, the segment is dashed. *(Giesecke Ch. 13; Pare Ch. 11)*

> [!tip] Quick fact
> **Double-visibility rule for intersections:** A segment of a line of intersection is visible in a given view **if and only if** both intersecting surfaces are visible at that point. If it lies on one visible surface and one hidden surface, it is drawn as a **hidden (dashed) line**.

### 3.2 Cylinder-to-cylinder intersections (equal, unequal, and offset axes)

Two intersecting circular cylinders occur constantly in process piping (tees, laterals, and nozzles). Pass imaginary **cutting planes parallel to both cylinder axes**; each plane slices straight-line elements on both cylinders, and the crossings of matching elements trace the line of intersection. Three geometric cases govern the shape of the front-view curve: *(Giesecke Ch. 13; French Ch. 10)*

1. **Equal diameters ($d = D$), perpendicular intersecting axes:** The two cylinders share the exact same radius, so the front-view line of intersection reduces into **two straight diagonal lines meeting at $90^\circ$** at the center (in 3D, these are two planar ellipses).
2. **Unequal diameters ($d < D$), perpendicular intersecting axes (centered tee):** The smaller vertical branch of radius $r$ seats onto the larger horizontal header of radius $R$ along a smooth curved **saddle** (also called a fishmouth cut). At circumferential angle $\theta$ measured around the branch from the header axis ($x = r\cos\theta$, transverse distance $y = r\sin\theta$), the elevation $z$ where the branch element strikes the header cylinder is:
   $$z(\theta) = \sqrt{R^2 - (r\sin\theta)^2}$$
   The **maximum saddle drop** below the top crown ($z = R$) occurs at the front and back centerlines ($\theta = 90^\circ, 270^\circ$), where $\Delta z_{\max} = R - \sqrt{R^2 - r^2}$.
3. **Offset (eccentric) axes ($e > 0$, where $e + r \le R$):** Shifting the branch centerline laterally by offset $e$ breaks front-to-back symmetry. The transverse distance from the header axis becomes $y(\theta) = e + r\sin\theta$, giving:
   $$z(\theta) = \sqrt{R^2 - (e + r\sin\theta)^2}$$
   Always include the **critical limiting cutting planes** tangent to the front and back of the branch ($y = e \pm r$) and the **crown plane** through the header centerline ($y = 0$, where $z = R$ reaches its highest point). *(Giesecke Ch. 13; Pare Ch. 12)*

> [!info] Limiting (Critical) Cutting Planes
> **Limiting planes** are cutting planes placed tangent to the extreme boundaries of the smaller intersecting solid, plus planes passing through the axes or contour elements of the larger solid. Including them guarantees that the exact peaks, valleys, and visibility-reversal points of the intersection curve are captured rather than rounded off between arbitrary divisions.
>
> *(Pare Ch. 12; French Ch. 10)*

### 3.3 Cylinder-to-cone and cone-to-plane intersections

When a horizontal or inclined cylinder intersects a vertical right circular cone, choose the cutting-plane orientation that yields the simplest curves on **both** surfaces simultaneously:
- **Horizontal cutting planes (best when cylinder axis is horizontal):** Every horizontal plane cuts a **true circle** on the vertical cone and **two straight horizontal elements** on the horizontal cylinder. Projecting the elements into the top view shows immediately where they pierce each circular contour of the cone.
- **Radial cutting planes through the cone apex (best when cylinder axis is vertical or oblique):** Every plane passing through the cone apex cuts straight elements on the cone and straight elements on a vertical cylinder. *(Giesecke Ch. 13; Pare Ch. 12)*

For a single plane slicing a right circular cone (half-apex angle $\gamma$), the cutting plane's inclination angle $\beta$ from the cone axis determines the exact **conic section**: $\beta = 90^\circ$ gives a **circle**; $\gamma < \beta < 90^\circ$ gives an **ellipse**; $\beta = \gamma$ (parallel to one slant element) gives a **parabola**; and $0^\circ \le \beta < \gamma$ gives a **hyperbola**. *(French Ch. 10)*

![[ed3-03-cylinder-intersection-saddle.webp|480]]
*(a) Front orthographic view of a 120 mm vertical branch intersecting a 200 mm horizontal header showing the 20.0 mm saddle drop; (b) developed branch flat-pattern element lengths comparing the symmetric centered branch (e = 0 mm) and asymmetric offset branch (e = 25 mm) in Worked Example 3. Based on Giesecke Ch. 13.*

> [!example] Worked Example 3. Centered vs. Offset Cylinder-to-Cylinder Saddle Intersection
> **Problem.** A vertical $\varnothing 120\text{ mm}$ exhaust branch pipe ($r = 60\text{ mm}$) connects perpendicularly to a horizontal $\varnothing 200\text{ mm}$ main header ($R = 100\text{ mm}$). The flat top flange of the branch sits $H_{\text{top}} = 180\text{ mm}$ above the header centerline. **(a)** For a centered tee ($e = 0\text{ mm}$), compute the saddle elevation $z(\theta)$ and branch element length $L(\theta) = H_{\text{top}} - z(\theta)$ at $\theta = 0^\circ, 30^\circ, 60^\circ, 90^\circ$, and find the maximum saddle drop. **(b)** If the branch is shifted laterally by an offset $e = 25\text{ mm}$, compute the longest branch element $L_{\max}$ and the exact circumferential angles $\theta$ where the shortest element ($L_{\min} = 80.0\text{ mm}$) occurs. *(Standard intersection problem based on Giesecke Ch. 13)*
>
> **Basis.** $R = 100.0\text{ mm}$, $r = 60.0\text{ mm}$, $H_{\text{top}} = 180.0\text{ mm}$; $y(\theta) = e + r\sin\theta$; $z(\theta) = \sqrt{R^2 - y^2}$; $L(\theta) = H_{\text{top}} - z(\theta)$.
>
> **Step 1. Centered branch ($e = 0\text{ mm}$) at $30^\circ$ stations**
> - $\theta = 0^\circ$: $y = 60.0\sin 0^\circ = 0.00\text{ mm}$, $z = \sqrt{100^2 - 0^2} = 100.00\text{ mm}$, $L = 180.0 - 100.00 = 80.00\text{ mm}$
> - $\theta = 30^\circ$: $y = 60.0\sin 30^\circ = 30.00\text{ mm}$, $z = \sqrt{100^2 - 30^2} = \sqrt{9{,}100} = 95.39\text{ mm}$, $L = 180.0 - 95.39 = 84.61\text{ mm}$
> - $\theta = 60^\circ$: $y = 60.0\sin 60^\circ = 51.96\text{ mm}$, $z = \sqrt{100^2 - 51.96^2} = \sqrt{7{,}300} = 85.44\text{ mm}$, $L = 180.0 - 85.44 = 94.56\text{ mm}$
> - $\theta = 90^\circ$: $y = 60.0\sin 90^\circ = 60.00\text{ mm}$, $z = \sqrt{100^2 - 60^2} = \sqrt{6{,}400} = 80.00\text{ mm}$, $L = 180.0 - 80.00 = 100.00\text{ mm}$
>
> Maximum saddle drop for the centered branch:
> $\Delta z_{\max} = R - z(90^\circ) = 100.00\text{ mm} - 80.00\text{ mm} = 20.00\text{ mm}$
>
> **Step 2. Offset branch ($e = 25.0\text{ mm}$): check full intersection and deepest element**
> Extreme lateral reach: $y_{\max} = e + r = 25.0\text{ mm} + 60.0\text{ mm} = 85.0\text{ mm} < R = 100.0\text{ mm}$ (branch seats completely inside the header wall).
> Deepest penetration occurs at $\theta = 90^\circ$ ($y = 85.0\text{ mm}$):
> $$z_{\min} = \sqrt{R^2 - y_{\max}^2} = \sqrt{(100.0\text{ mm})^2 - (85.0\text{ mm})^2} = \sqrt{10{,}000 - 7{,}225}\text{ mm} = \sqrt{2{,}775}\text{ mm} = 52.68\text{ mm}$$
> $$L_{\max} = H_{\text{top}} - z_{\min} = 180.0\text{ mm} - 52.68\text{ mm} = 127.32\text{ mm}$$
>
> **Step 3. Angles of shortest element ($L_{\min}$) on the offset branch**
> The shortest element strikes the top crown of the header where $y(\theta) = 0$ ($z = R = 100.0\text{ mm}$, $L_{\min} = 80.0\text{ mm}$):
> $$e + r\sin\theta = 0 \implies \sin\theta = -\frac{e}{r} = -\frac{25.0\text{ mm}}{60.0\text{ mm}} = -0.4167$$
> Principal inverse sine: $\arcsin(-0.4167) = -24.62^\circ$, which yields two crown crossings on the back half of the branch:
> $\theta_1 = 180^\circ + 24.62^\circ = 204.62^\circ \qquad \theta_2 = 360^\circ - 24.62^\circ = 335.38^\circ$
>
> > [!success] Answer
> > **(a)** Centered branch: $L(0^\circ) = 80.00\text{ mm}$, $L(30^\circ) = 84.61\text{ mm}$, $L(60^\circ) = 94.56\text{ mm}$, $L(90^\circ) = 100.00\text{ mm}$; maximum saddle drop $= 20.00\text{ mm}$. **(b)** Offset branch ($e = 25\text{ mm}$): $L_{\max} = 127.32\text{ mm}$ at $\theta = 90^\circ$; shortest element $L_{\min} = 80.00\text{ mm}$ occurs at $\theta = 204.62^\circ$ and $\theta = 335.38^\circ$.

## 4. Parallel-line development: prisms, truncated cylinders, and mitered elbows

Round galvanized steel exhaust ducts, boiler breeching stacks, and multi-piece $90^\circ$ HVAC elbows are all built from flat rolled steel sheets cut, rolled into cylinders, and joined along mitered edges. Because every straight-line generator on a prism or cylinder stays parallel to every other generator, unrolling the surface places all elements perpendicular to a single straight **stretchout line**. *(Giesecke Ch. 13; SMACNA)*

### 4.1 Right prisms and truncated cylinders

As introduced in [[Projections, sections & working drawings]], a right circular cylinder of diameter $D$ unrolls into a stretchout baseline of length $L = \pi D$, normally divided into **12 equal spaces** ($30^\circ$ intervals) for shop layout (or 24 spaces for large ducts above $600\text{ mm}$ diameter). The seam is placed along the **shortest element** to minimize weld length and distortion, and the pattern is laid out **inside-up** so scribe lines stay on the interior face during rolling. *(Giesecke Ch. 13)*

When a right circular cylinder of radius $R$ is sliced by an inclined plane making angle $\beta$ with the flat base, the true height of each element measured from the base as a function of circumferential angle $\theta$ (starting with $\theta = 0^\circ$ at the shortest element $h_{\min}$) is a pure cosine wave:
$$h(\theta) = h_{\min} + R\tan\beta\,(1 - \cos\theta) = h_{\text{CL}} - R\tan\beta\cos\theta$$
where $h_{\text{CL}} = h_{\min} + R\tan\beta$ is the centerline height at $\theta = 90^\circ$ and $270^\circ$. In a flat-pattern shop layout, stepping off 12 chords of length $c = 2R\sin 15^\circ$ instead of the exact arc $\pi D / 12$ underestimates the circumference by $1 - \frac{12\sin 15^\circ}{\pi} = 1.15\%$; therefore, shop practice always lays out the **calculated exact stretchout** $L = \pi D$ first and divides that straight line into 12 equal segments. *(Giesecke Ch. 13; French Ch. 10)*

### 4.2 Multi-piece mitered cylindrical elbows

Large sheet-metal ducts cannot be bent cleanly in a tube bender without buckling the throat, so fabricators build curved turns from **$N$ cylindrical segments** joined along flat **miter planes**. To keep the turning geometry uniform, the two **end pieces** are half-segments (one miter cut each) and the $N - 2$ **interior pieces (gores)** are full segments (two symmetric miter cuts each), giving $2(N - 1)$ equal half-angles across a total bend angle $\Phi$:
$$\alpha_m = \frac{\Phi}{2(N - 1)}$$
*(SMACNA; Giesecke Ch. 13)*

> [!tip] Quick fact
> **Miter angle for an $N$-piece elbow:** $\alpha_m = \frac{\Phi}{2(N - 1)}$. For a $90^\circ$ elbow: a 2-piece (square) elbow uses $\alpha_m = 45^\circ$; a 3-piece elbow uses $\alpha_m = 22.5^\circ$; a 4-piece elbow uses $\alpha_m = 15^\circ$; a 5-piece elbow uses $\alpha_m = 11.25^\circ$.

Because every miter cut on the same elbow shares the identical angle $\alpha_m$, alternating pieces rotate $180^\circ$ and nest **head-to-toe** with zero waste between cuts on a single rectangular sheet of width $L = \pi D$ and axial length:
$$H_{\text{nested}} = 2(N - 1)\,R_c \tan\alpha_m$$
where $R_c$ is the centerline bend radius of the elbow. Every single interior gore has twice the element height of an end piece at every angle $\theta$: $h_{\text{end}}(\theta) = (R_c - R\cos\theta)\tan\alpha_m$ and $h_{\text{mid}}(\theta) = 2h_{\text{end}}(\theta)$ (with $\theta = 0^\circ$ at the inner throat and $\theta = 180^\circ$ at the outer heel). *(SMACNA; Giesecke Ch. 13)*

### 4.3 Oblique prisms and oblique cylinders (right-section method)

When a prism or cylinder leans at an angle to its horizontal base, the base perimeter is **not** perpendicular to the lateral edges, so unrolling along the base perimeter distorts the pattern. Instead, the drafter applies the **right-section method**:
1. Project an auxiliary view showing the lateral edges or elements in **true length (TL)**.
2. Cut the solid with a **right-section plane** strictly **perpendicular ($90^\circ$) to the TL elements**.
3. Project a second auxiliary view looking straight down the TL elements (showing them as points) to obtain the **true shape and perimeter of the right section**.
4. Lay out the true perimeter of the right section as the straight **stretchout line**, draw perpendicular element lines through each division, and transfer the true lengths measured on both sides of the right-section plane from the TL view. *(Giesecke Ch. 13; French Ch. 10)*

> [!info] Right Section
> A **right section** of a prism or cylinder is a cross-section cut by a plane perpendicular to its lateral edges or elements. For a right prism or right cylinder, the base itself is already a right section; for an oblique prism or oblique cylinder, the right section must be constructed perpendicular to the true-length elements and is the stretchout baseline.
>
> *(Giesecke Ch. 13)*

![[ed3-04-mitered-elbow-development.webp|480]]
*(a) Elevation of the 4-piece 90-degree mitered duct elbow (D = 300 mm, R_c = 450 mm, miter angle 15 degrees) from Worked Example 4; (b) zero-waste nested flat-pattern layout of all four pieces on a single 942.5 mm by 723.5 mm sheet. Based on Giesecke Ch. 13 and SMACNA.*

> [!example] Worked Example 4. Four-Piece 90-Degree Mitered Sheet-Metal Elbow
> **Problem.** An HVAC exhaust line requires a 4-piece $90^\circ$ cylindrical mitered elbow of diameter $D = 300\text{ mm}$ ($R = 150\text{ mm}$) and centerline bend radius $R_c = 450\text{ mm}$ ($R_c / D = 1.5$). Neglecting seam allowances, compute (a) the miter angle $\alpha_m$, (b) the stretchout length $L$ and 12-division spacing, (c) the throat ($\theta = 0^\circ$), centerline ($\theta = 90^\circ$), and heel ($\theta = 180^\circ$) element heights for both an end piece and a middle gore, and (d) the rectangular sheet dimensions needed to nest all four pieces with zero waste. *(Standard HVAC layout problem based on Giesecke Ch. 13 and SMACNA)*
>
> **Basis.** $\alpha_m = \Phi / [2(N - 1)]$; $L = \pi D$; $h_{\text{end}}(\theta) = (R_c - R\cos\theta)\tan\alpha_m$; $h_{\text{mid}}(\theta) = 2 h_{\text{end}}(\theta)$; $H_{\text{nested}} = 2(N - 1) R_c \tan\alpha_m$.
>
> **Step 1. Miter angle $\alpha_m$**
> $$\alpha_m = \frac{\Phi}{2(N - 1)} = \frac{90^\circ}{2(4 - 1)} = \frac{90^\circ}{6} = 15.00^\circ$$
> $\tan(15.00^\circ) = 0.26795$
>
> **Step 2. Stretchout length $L$ and 12-division spacing**
> $$L = \pi D = \pi (300.0\text{ mm}) = 942.48\text{ mm}$$
> $\Delta s = \frac{942.48\text{ mm}}{12} = 78.54\text{ mm}$
>
> **Step 3. Element heights for end piece (P1, P4) and middle gore (P2, P3)**
> - Throat ($\theta = 0^\circ$, $\cos 0^\circ = 1$):
>   $h_{\text{end}}(0^\circ) = (450.0\text{ mm} - 150.0\text{ mm})(0.26795) = (300.0\text{ mm})(0.26795) = 80.38\text{ mm}$
>   $h_{\text{mid}}(0^\circ) = 2(80.38\text{ mm}) = 160.77\text{ mm}$
> - Centerline ($\theta = 90^\circ$, $\cos 90^\circ = 0$):
>   $h_{\text{end}}(90^\circ) = (450.0\text{ mm})(0.26795) = 120.58\text{ mm}$
>   $h_{\text{mid}}(90^\circ) = 2(120.58\text{ mm}) = 241.15\text{ mm}$
> - Heel ($\theta = 180^\circ$, $\cos 180^\circ = -1$):
>   $h_{\text{end}}(180^\circ) = (450.0\text{ mm} + 150.0\text{ mm})(0.26795) = (600.0\text{ mm})(0.26795) = 160.77\text{ mm}$
>   $h_{\text{mid}}(180^\circ) = 2(160.77\text{ mm}) = 321.54\text{ mm}$
>
> **Step 4. Zero-waste nested blank dimensions**
> Check nesting match: $h_{\text{end}}(0^\circ) + h_{\text{end}}(180^\circ) = 80.38\text{ mm} + 160.77\text{ mm} = 241.15\text{ mm} = 2 h_{\text{end}}(90^\circ)$ (exact fit).
> $$H_{\text{nested}} = 2(4 - 1)\,h_{\text{end}}(90^\circ) = 6(120.577\text{ mm}) = 723.46\text{ mm}$$
>
> > [!success] Answer
> > **(a)** $\alpha_m = 15.00^\circ$; **(b)** $L = 942.48\text{ mm}$ (spacing $78.54\text{ mm}$); **(c)** End piece: throat $80.38\text{ mm}$, centerline $120.58\text{ mm}$, heel $160.77\text{ mm}$; Middle gore: throat $160.77\text{ mm}$, centerline $241.15\text{ mm}$, heel $321.54\text{ mm}$; **(d)** Nested blank size: $942.48\text{ mm} \times 723.46\text{ mm}$.

## 5. Radial-line development: pyramids, right and oblique cones, and truncated hoppers

Centrifugal pump suction lines use **eccentric conical reducers** with a flat top (or flat bottom) to prevent air pockets from trapping at the suction flange, and cyclone dust collectors use tapered conical hoppers and pyramidal hoods. Because all lateral edges of a pyramid or elements of a cone converge to a single **apex** (real or virtual), unrolling the surface swings every element radially outward from that apex. *(Giesecke Ch. 13; French Ch. 10)*

### 5.1 Right and truncated pyramids

A common drafting mistake on a square or hexagonal pyramid is measuring slant edges directly off the front view. Unless a lateral edge happens to lie parallel to the frontal plane, it is **foreshortened** in the front view. To develop any truncated pyramid cleanly:
1. **Revolve one lateral edge** (or every distinct edge on an oblique pyramid) in the top view until it lies parallel to `H/F` and project it down to the front view to obtain its **true slant length $TL$**.
2. Swing an arc of radius $TL$ centered at the apex $V$, and step off the **true base edge lengths** (taken directly from the top view) as chords around the arc to lay out the full uncut pyramid.
3. For a **truncated pyramid**, project every corner cut point **horizontally** across the front view onto the revolved **true-length edge** before transferring that radial distance from $V$ onto the matching fold line in the flat pattern. *(Giesecke Ch. 13; French Ch. 10)*

### 5.2 Obliquely truncated right circular cones

The horizontal conical frustum in [[Projections, sections & working drawings]] unrolls into two concentric circular arcs of radii $s_1$ and $s_2$ spanning sector angle $\theta = 360^\circ(R_1/s_1)$. When the cutting plane is **inclined** (as in a conical roof flashing collar meeting a pitched roof), the upper cut edge is no longer a circular arc:
1. Lay out the full right-cone sector of radius $s_1$ and central angle $\theta = 360^\circ(R_1/s_1)$, divided into 12 equal radial elements ($0$ to $12$).
2. In the front view, locate where the inclined cut plane intersects each of the 12 elements.
3. Project each intersection point **horizontally** onto the **outer contour element** of the cone in the front view (the only elements in true length in the front view).
4. Measure the true distance from the apex $V$ along that outer contour element and swing it onto the matching radial element in the flat pattern; connect the points with a smooth French curve. *(Giesecke Ch. 13)*

### 5.3 Oblique (eccentric) cones

In an **oblique cone**, the apex $V$ does not sit directly above the center of the circular base. Consequently, every radial element has a **different true slant length**, and the unfolded base curve is **not a circular arc** centered at $V$:
1. **Locate the virtual apex $V$** (for a frustum/eccentric reducer with parallel bases $R_1, R_2$, height $h$, and centerline offset $e$): extend the two extreme contour elements until they meet. By similar triangles:
   $$H_{\text{full}} = \frac{h R_1}{R_1 - R_2} \qquad x_V = e\,\frac{H_{\text{full}}}{h} = \frac{e R_1}{R_1 - R_2}$$
   For a **flat-bottom (or flat-top) eccentric reducer**, the offset equals the radius difference ($e = R_1 - R_2$), which places the virtual apex directly above the tangent edge ($x_V = R_1$) so the $\theta = 0^\circ$ element is strictly vertical.
2. **Build a true-length diagram:** Divide the base circle into 12 equal divisions ($\Delta\theta = 30^\circ$, base chord $c_1 = 2R_1\sin 15^\circ$). Measure the horizontal plan distance $r_i$ from the apex projection $v_H$ to each base point $i$, and compute (or construct on a right-angle diagram with vertical leg $H_{\text{full}}$) each element's true length:
   $$s_{1,i} = \sqrt{r_i^2 + H_{\text{full}}^2} \qquad s_{2,i} = s_{1,i}\left(\frac{H_{\text{full}} - h}{H_{\text{full}}}\right)$$
3. **Step out the pattern by radial triangulation:** Start at the shortest element (or longest element for symmetry), draw $V$-$0$ of length $s_{1,0}$, then strike an arc of radius $s_{1,1}$ from $V$ intersecting an arc of chord radius $c_1$ from point $0$ to locate point $1$. Repeat around the full circle, then mark $s_{2,i}$ along each ray to form the upper curve. *(Giesecke Ch. 13; French Ch. 10)*

> [!tip] Quick fact
> **Right cone vs. oblique cone development:** A right circular cone unrolls into a true circular sector of constant radius $s_1$ and angle $\theta = 360^\circ(R_1/s_1)$. An **oblique cone** has varying slant heights $s_{1,i}$, so the sector-angle formula **does not apply**; every station must be stepped off with its own true length $s_{1,i}$ and base chord $c_1 = 2R_1\sin(\pi/n)$.

![[ed3-05-oblique-cone-development.webp|480]]
*(a) Front orthographic view of the flat-bottom eccentric conical reducer (D1 = 240 mm to D2 = 120 mm, h = 200 mm, offset e = 60 mm) from Worked Example 5 showing virtual apex V(120, 400); (b) complete unfolded asymmetric radial-line flat pattern. Based on Giesecke Ch. 13.*

> [!example] Worked Example 5. Flat-Bottom Eccentric Conical Pump-Suction Reducer
> **Problem.** A horizontal centrifugal pump suction requires a flat-bottom eccentric conical reducer tapering from $D_1 = 240\text{ mm}$ ($R_1 = 120\text{ mm}$) to $D_2 = 120\text{ mm}$ ($R_2 = 60\text{ mm}$) over axial length $h = 200\text{ mm}$, with centerline offset $e = R_1 - R_2 = 60\text{ mm}$. Compute (a) the virtual apex coordinates $(x_V, H_{\text{full}})$, (b) the 12-division base chord $c_1$ and top chord $c_2$, and (c) the true outer and inner slant lengths $s_1$ and $s_2$ at $\theta = 0^\circ, 60^\circ, 120^\circ, 180^\circ$ measured from the flat-bottom element. *(Standard eccentric-cone layout problem based on Giesecke Ch. 13)*
>
> **Basis.** Base circle centered at $(0, 0, 0)$ in $x$-$y$ plane; top circle centered at $(60, 0, 200)\text{ mm}$; $H_{\text{full}} = h R_1/(R_1 - R_2)$; $r_i = \sqrt{(R_1\cos\theta_i - x_V)^2 + (R_1\sin\theta_i)^2}$; $s_{1,i} = \sqrt{r_i^2 + H_{\text{full}}^2}$.
>
> **Step 1. Virtual apex height $H_{\text{full}}$ and horizontal offset $x_V$**
> $$H_{\text{full}} = \frac{h R_1}{R_1 - R_2} = \frac{(200.0\text{ mm})(120.0\text{ mm})}{120.0\text{ mm} - 60.0\text{ mm}} = \frac{24{,}000}{60.0}\text{ mm} = 400.0\text{ mm}$$
> $H_{\text{top}} = H_{\text{full}} - h = 400.0\text{ mm} - 200.0\text{ mm} = 200.0\text{ mm}$ (ratio $H_{\text{top}}/H_{\text{full}} = 0.500$).
> $$x_V = e\,\frac{H_{\text{full}}}{h} = (60.0\text{ mm})\left(\frac{400.0\text{ mm}}{200.0\text{ mm}}\right) = 120.0\text{ mm}$$
> Because $x_V = R_1 = 120.0\text{ mm}$, the apex sits directly above the $\theta = 0^\circ$ base point; the flat-bottom element is vertical.
>
> **Step 2. 12-division base and top chords**
> $$c_1 = 2 R_1 \sin\left(\frac{180^\circ}{12}\right) = 2(120.0\text{ mm})\sin 15^\circ = (240.0\text{ mm})(0.25882) = 62.12\text{ mm}$$
> $$c_2 = 2 R_2 \sin 15^\circ = 2(60.0\text{ mm})(0.25882) = 31.06\text{ mm}$$
>
> **Step 3. True slant lengths $s_1$ and $s_2$ at key stations**
> - At $\theta = 0^\circ$ (flat-bottom element, base point $(120, 0)$):
>   $r_0 = 0.00\text{ mm} \implies s_1(0^\circ) = \sqrt{0^2 + 400.0^2} = 400.00\text{ mm}$, $s_2(0^\circ) = 0.5(400.00) = 200.00\text{ mm}$
> - At $\theta = 60^\circ$ (base point $(60.0, 103.92)$):
>   $r_{60} = \sqrt{(60.0 - 120.0)^2 + 103.92^2} = \sqrt{3{,}600 + 10{,}800} = 120.00\text{ mm}$
>   $s_1(60^\circ) = \sqrt{120.00^2 + 400.0^2} = \sqrt{174{,}400} = 417.61\text{ mm}$, $s_2(60^\circ) = 208.81\text{ mm}$
> - At $\theta = 120^\circ$ (base point $(-60.0, 103.92)$):
>   $r_{120} = \sqrt{(-60.0 - 120.0)^2 + 103.92^2} = \sqrt{32{,}400 + 10{,}800} = 207.85\text{ mm}$
>   $s_1(120^\circ) = \sqrt{207.85^2 + 400.0^2} = \sqrt{203{,}200} = 450.78\text{ mm}$, $s_2(120^\circ) = 225.39\text{ mm}$
> - At $\theta = 180^\circ$ (heel element, base point $(-120, 0)$):
>   $r_{180} = 240.00\text{ mm} \implies s_1(180^\circ) = \sqrt{240.00^2 + 400.0^2} = \sqrt{217{,}600} = 466.48\text{ mm}$, $s_2(180^\circ) = 233.24\text{ mm}$
>
> > [!success] Answer
> > **(a)** Virtual apex at $x_V = 120.0\text{ mm}$, $H_{\text{full}} = 400.0\text{ mm}$; **(b)** Chords $c_1 = 62.12\text{ mm}$, $c_2 = 31.06\text{ mm}$; **(c)** Outer/inner slant lengths: $0^\circ$: $400.00 / 200.00\text{ mm}$; $60^\circ$: $417.61 / 208.81\text{ mm}$; $120^\circ$: $450.78 / 225.39\text{ mm}$; $180^\circ$: $466.48 / 233.24\text{ mm}$.

## 6. Triangulation, transition pieces, and approximate sphere developments

An air-handling unit discharges through a rectangular flange, while the main distribution duct is a round spiral pipe. The sheet-metal connector joining them is a **transition piece**: its generators neither run parallel (so parallel-line layout fails) nor meet at a single apex (so radial-line layout fails). Instead, the surface decomposes into flat triangles and partial oblique cones, which are unfolded one triangle at a time by **triangulation**. *(Giesecke Ch. 13; French Ch. 10)*

### 6.1 Triangulation workflow and true-length diagrams

Any three-sided polygon is uniquely determined by the true lengths of its three sides. Triangulation unfolds a complex transition piece by dividing its surface into a sequence of adjacent triangles, finding the **true length** of every side and diagonal, and striking intersecting compass arcs to rebuild each triangle flat on the sheet. *(French Ch. 10; Giesecke Ch. 13)*

Because all points on the top opening of a parallel-end transition share the same vertical height $h$ above the bottom opening, every element's true length comes from one **true-length diagram**:
- Draw a single right angle with a vertical leg of height $h$.
- Transfer the **plan-view length $H_{ij}$** of each element directly from the top view onto the horizontal leg.
- The hypotenuse connecting each horizontal mark to the top of the vertical leg is the exact **true length $TL_{ij} = \sqrt{H_{ij}^2 + h^2}$**. *(Giesecke Ch. 13)*

### 6.2 Square-to-round and rectangular-to-round duct transitions

A symmetric square-to-round transition piece consists of **four identical flat isosceles triangles** (one rising from each straight side of the square to the nearest quadrant point on the circle) separated by **four identical oblique corner cones** (each centered at a square corner and sweeping a $90^\circ$ arc of the circle). *(Giesecke Ch. 13; SMACNA)*

Standard shop layout procedure:
1. Divide the circular opening in the top view into **12 equal parts** (3 equal chords per quadrant, $c = 2r\sin 15^\circ$).
2. Place the **seam $S$-$1$** at the midpoint of one straight side of the square (the shortest possible seam for a symmetric pattern).
3. Construct the flat half-triangle $S$-$A$-$1$ using seam true length $TL_{S1}$, half-side $SA = W/2$ (perpendicular to $S$-$1$ in 3D), and corner edge $TL_{A1}$.
4. Build the corner cone $A$-$1$-$2$-$3$-$4$ by swinging arcs of radius $TL_{A2}$, $TL_{A3}$, and $TL_{A4}$ from corner $A$ while stepping off chord $c$ between stations $1$-$2$, $2$-$3$, and $3$-$4$.
5. Attach the next full flat face $A$-$B$-$4$ using side length $AB = W$ and $TL_{B4} = TL_{A4}$, and continue around the perimeter. *(Giesecke Ch. 13)*

> [!tip] Quick fact
> **Press-brake bend lines on a square-to-round transition:** A square-to-round transition has **no sharp $90^\circ$ corners** along the transition body. Each of the four corner cones is formed by making **three light bump bends** (along elements $A$-$1$, $A$-$2$, $A$-$3$, $A$-$4$) on a press brake to approximate the smooth conical curve.

### 6.3 Approximate developments of non-developable surfaces (spheres and tori)

As noted in [[Projections, sections & working drawings]], double-curved surfaces such as **spheres** (tank heads, pressure-vessel domes) and **tori** (smooth pipe bends) cannot unfold flat without plastic stretching (die stamping or hydroforming, covered in [[Sheet Metal Forming Processes]]). When fabricators weld large spherical storage tanks or insulated elbow jackets from flat plates, they approximate the sphere with narrow developable strips using two methods: *(Giesecke Ch. 13; French Ch. 10)*

| Approximate Method | How the Sphere Is Sliced | Developable Strip Shape | Layout Method Used |
|---|---|---|---|
| **Polyconic (Zone) method** | Sliced horizontally along parallels of latitude | Narrow horizontal **conical frustum bands** (zones) | **Radial-line** development for each zone |
| **Polyhedral (Gore / Lune) method** | Sliced vertically along meridians of longitude (orange-peel segments) | Narrow vertical **cylindrical strips** (gores), typically 12 or 16 gores | **Parallel-line** development for each gore |

*(Giesecke Ch. 13)*

![[ed3-06-square-to-round-triangulation.webp|480]]
*(a) Top view of the symmetric 400 mm square-to-250 mm round transition piece in Worked Example 6 showing seam S-1 and corner-cone elements; (b) right-triangle true-length diagram; (c) quarter flat-pattern layout built by triangulation. Based on Giesecke Ch. 13.*

> [!example] Worked Example 6. Square-to-Round Duct Transition by Triangulation
> **Problem.** A centered sheet-metal transition connects a $400\text{ mm} \times 400\text{ mm}$ square air-handler outlet ($W = 400\text{ mm}$) to a $\varnothing 250\text{ mm}$ round duct ($r = 125\text{ mm}$) over vertical height $h = 300\text{ mm}$. Using a 12-division circle layout with the seam at the midpoint $S$ of side $DA$, compute (a) the true length of the seam $S$-$1$, (b) the circular chord length $c$, (c) the true lengths of corner-cone elements $A$-$1$, $A$-$2$, $A$-$3$, and $A$-$4$, and (d) verify $TL_{A1}$ using the flat right triangle $S$-$A$-$1$. *(Standard triangulation problem based on Giesecke Ch. 13)*
>
> **Basis.** Origin at center of square base: $S(0, -200, 0)$, corner $A(200, -200, 0)$; circle stations at $z = 300\text{ mm}$: $P_k = (r\sin\phi_k, -r\cos\phi_k, 300)$ for $\phi_k = 0^\circ, 30^\circ, 60^\circ, 90^\circ$; $TL = \sqrt{H^2 + h^2}$.
>
> **Step 1. True length of seam $S$-$1$**
> Plan distance from $S(0, -200)$ to station $1(0, -125)$:
> $H_{S1} = 200.0\text{ mm} - 125.0\text{ mm} = 75.00\text{ mm}$
> $$TL_{S1} = \sqrt{H_{S1}^2 + h^2} = \sqrt{(75.00\text{ mm})^2 + (300.0\text{ mm})^2} = \sqrt{5{,}625 + 90{,}000}\text{ mm} = \sqrt{95{,}625}\text{ mm} = 309.23\text{ mm}$$
>
> **Step 2. 12-division circular chord length $c$**
> $$c = 2 r \sin\left(\frac{180^\circ}{12}\right) = 2(125.0\text{ mm})\sin 15^\circ = (250.0\text{ mm})(0.25882) = 64.70\text{ mm}$$
> (Exact $30^\circ$ arc length is $\pi(250)/12 = 65.45\text{ mm}$; the $0.75\text{ mm}$ difference per step is within standard duct tolerance.)
>
> **Step 3. True lengths of corner-cone elements from corner $A(200, -200)$**
> - Station $1$ ($\phi = 0^\circ$, $P_1 = (0.00, -125.00)$):
>   $H_{A1} = \sqrt{(0 - 200)^2 + (-125 - (-200))^2} = \sqrt{40{,}000 + 5{,}625} = \sqrt{45{,}625} = 213.60\text{ mm}$
>   $TL_{A1} = \sqrt{213.60^2 + 300.0^2} = \sqrt{45{,}625 + 90{,}000} = \sqrt{135{,}625} = 368.27\text{ mm}$
> - Station $2$ ($\phi = 30^\circ$, $P_2 = (62.50, -108.25)$):
>   $H_{A2} = \sqrt{(62.50 - 200)^2 + (-108.25 + 200)^2} = \sqrt{18{,}906.25 + 8{,}418.06} = \sqrt{27{,}324.3} = 165.30\text{ mm}$
>   $TL_{A2} = \sqrt{165.30^2 + 300.0^2} = \sqrt{27{,}324.3 + 90{,}000} = \sqrt{117{,}324.3} = 342.53\text{ mm}$
> - By symmetry across the $45^\circ$ diagonal of the square:
>   $TL_{A3} = TL_{A2} = 342.53\text{ mm} \qquad TL_{A4} = TL_{A1} = 368.27\text{ mm}$
>
> **Step 4. Geometric verification on flat triangle $S$-$A$-$1$**
> Because $S$-$1$ lies on the symmetry plane perpendicular to edge $SA$ ($200.0\text{ mm}$), triangle $S$-$A$-$1$ is a true right triangle in 3D:
> $$TL_{A1,\text{check}} = \sqrt{SA^2 + TL_{S1}^2} = \sqrt{(200.0\text{ mm})^2 + (309.233\text{ mm})^2} = \sqrt{40{,}000 + 95{,}625}\text{ mm} = 368.27\text{ mm}$$
> Exact match confirms both $TL_{S1}$ and $TL_{A1}$.
>
> > [!success] Answer
> > **(a)** Seam $TL_{S1} = 309.23\text{ mm}$; **(b)** Chord $c = 64.70\text{ mm}$; **(c)** $TL_{A1} = TL_{A4} = 368.27\text{ mm}$, $TL_{A2} = TL_{A3} = 342.53\text{ mm}$; **(d)** Right-triangle check yields $368.27\text{ mm}$ (exact match).

## 7. Shop fabrication allowances: bend allowance, K-factor, seams, and hems

Every geometric development in Sections 4 through 6 treats sheet metal as a zero-thickness mathematical surface folded along razor-sharp lines. Real steel and aluminum sheets have finite thickness $t$ ($0.6\text{ mm}$ to $3.0\text{ mm}$ in HVAC and enclosures) and bend around a finite inside punch radius $R_i$. When a press brake forms a $90^\circ$ flange, the outer metal fibers stretch in tension and the inner fibers compress; if a shop shears the flat blank to the sum of the outside finished dimensions, the bent part comes out oversize. *(Giesecke Ch. 13; SMACNA)*

### 7.1 Neutral axis, K-factor, bend allowance (BA), and bend deduction (BD)

Inside a bent sheet, one cylindrical layer neither stretches nor compresses: the **neutral axis**. Because sheet metal yields more easily in tension than in compression under bending, the neutral axis shifts inward from the mid-thickness ($0.5t$) toward the inside bend radius to a distance $K t$ from the inner face (see also [[Sheet Metal Forming Processes]] and [[Specialized CAD & GD&T]] for CAD sheet-metal tables). *(Giesecke Ch. 13)*

> [!info] K-Factor, Bend Allowance (BA), and Bend Deduction (BD)
> **K-factor ($K$)** is the dimensionless ratio of the neutral-axis distance from the inner face to the sheet thickness $t$, so the neutral-axis bend radius is $r_n = R_i + K t$. Typical values are $K \approx 0.33$ for sharp air bends ($R_i < 2t$), $K \approx 0.38\text{–}0.44$ for standard air bending, and $K = 0.50$ for large-radius rolling ($R_i \ge 4t$).
>
> **Bend allowance ($BA$)** is the true arc length along the neutral axis through bend angle $\theta$ (the angle through which the flange is bent from flat, in degrees):
> $$BA = \frac{\pi \theta}{180^\circ}(R_i + K t)$$
>
> **Outside setback ($OSSB$)** is the tangent distance from the outside mold line (sharp corner apex) to the bend tangent line:
> $$OSSB = (R_i + t)\tan\left(\frac{\theta}{2}\right)$$
>
> **Bend deduction ($BD$)** is the amount subtracted from the sum of the outside leg dimensions to obtain the exact flat blank length:
> $$BD = 2\cdot OSSB - BA$$
>
> *(Giesecke Ch. 13; ASME / shop practice)*

Two equivalent equations yield the exact flat blank length for a part with $n$ bends:
- **Outside-dimension (Bend Deduction) method:** $L_{\text{flat}} = \sum L_{\text{outside}} - \sum BD_i$
- **Straight-leg (Bend Allowance) method:** $L_{\text{flat}} = \sum L_{\text{straight flat}} + \sum BA_i$, where each straight flat segment removes $OSSB$ at every bend end it touches. *(Giesecke Ch. 13)*

> [!tip] Quick fact
> **90-degree bend shortcut:** At $\theta = 90^\circ$, $\tan(45^\circ) = 1$, so $OSSB = R_i + t$ and $BA = \frac{\pi}{2}(R_i + K t) \approx 1.5708(R_i + K t)$. Always verify whether a problem specifies **bend angle** (angle bent from flat) or **included angle** ($180^\circ - \theta$); at $90^\circ$ they are equal, but for acute or obtuse bends they are supplementary.[^bend-angle-conv]

### 7.2 Standard sheet-metal seams, hems, and notch reliefs

After calculating the geometric flat pattern and bend deductions, the shop adds **edge allowances** along borders that will be joined or stiffened, and cuts **corner notches** ($45^\circ$ miter notches or square reliefs) where two folded hems meet so metal layers do not bunch up in the brake. *(Giesecke Ch. 13; SMACNA)*

| Edge Joint / Feature | Typical Application | Standard Allowance Added to Flat Pattern |
|---|---|---|
| **Lap seam** | Spot-welded, riveted, or soldered light-gauge joints | $W$ added to one edge (typically $6\text{ mm}$ to $12\text{ mm}$) |
| **Grooved (locked) seam** | Longitudinal seam on round ducts and stove pipe | Total $3W$ ($1.5W$ added to each mating edge, where $W$ is lock width) |
| **Pittsburgh lock seam** | Standard corner lock on rectangular HVAC ductwork | Female pocket side: $25\text{ mm}$ to $32\text{ mm}$; male single edge: $6\text{ mm}$ to $9\text{ mm}$ |
| **Single hem** | Eliminates raw sharp edge and stiffens light sheet | $6\text{ mm}$ to $12\text{ mm}$ folded $180^\circ$ flat |
| **Double hem** | Extra rigidity on exposed access doors and guards | $2\times$ single hem width (folded twice) |
| **Wired edge** | Heavy-duty round rim reinforcement (buckets, funnels) | $2.5\,d_{\text{wire}}$ (exact circumference $\pi d$ minus springback/tuck) |

*(Giesecke Ch. 13; SMACNA)*

![[ed3-07-bend-allowance-and-seams.webp|480]]
*(a) Cross-section of a 90-degree sheet-metal bend showing inside radius R_i, thickness t, inward-shifted neutral axis r_n = R_i + Kt, outside setback OSSB, and bend allowance BA; (b) standard shop seam and hem edge profiles with flat-pattern allowances. Based on Giesecke Ch. 13 and SMACNA.*

> [!example] Worked Example 7. Flat Blank Length of a Bent Sheet-Metal Channel with Shop Allowances
> **Problem.** A $2.0\text{ mm}$ thick galvanized steel channel ($K = 0.38$) is brake-formed with two $90^\circ$ bends of inside radius $R_i = 3.0\text{ mm}$ to outside dimensions $80.0\text{ mm}$ (left flange), $120.0\text{ mm}$ (center web), and $80.0\text{ mm}$ (right flange). **(a)** Compute the bend allowance $BA$, outside setback $OSSB$, and bend deduction $BD$ for one $90^\circ$ bend. **(b)** Compute the exact flat blank length $L_{\text{flat}}$ using both the bend-deduction method and the straight-leg bend-allowance method. **(c)** Find the total sheared blank width if the left flange carries a $10.0\text{ mm}$ single hem and the right flange carries a full $W = 6.0\text{ mm}$ grooved lock seam allowance ($3W$). *(Standard sheet-metal fabrication problem based on Giesecke Ch. 13)*
>
> **Basis.** $t = 2.0\text{ mm}$, $R_i = 3.0\text{ mm}$, $K = 0.38$, $\theta = 90^\circ$; $BA = \frac{\pi \theta}{180^\circ}(R_i + K t)$; $OSSB = (R_i + t)\tan(\theta/2)$; $BD = 2\cdot OSSB - BA$.
>
> **Step 1. Bend allowance $BA$, outside setback $OSSB$, and bend deduction $BD$**
> $$r_n = R_i + K t = 3.0\text{ mm} + (0.38)(2.0\text{ mm}) = 3.76\text{ mm}$$
> $$BA = \frac{\pi (90^\circ)}{180^\circ}(3.76\text{ mm}) = \frac{\pi}{2}(3.76\text{ mm}) = 5.906\text{ mm}$$
> $$OSSB = (3.0\text{ mm} + 2.0\text{ mm})\tan(45^\circ) = 5.000\text{ mm}$$
> $$BD = 2(5.000\text{ mm}) - 5.906\text{ mm} = 4.094\text{ mm}$$
>
> **Step 2. Flat blank length $L_{\text{flat}}$ by both methods**
> - **Bend-deduction method** (sum of outside dimensions minus two $BD$):
>   $$L_{\text{flat}} = (80.0\text{ mm} + 120.0\text{ mm} + 80.0\text{ mm}) - 2(4.094\text{ mm}) = 280.0\text{ mm} - 8.188\text{ mm} = 271.81\text{ mm}$$
> - **Straight-leg / bend-allowance method** (subtract $OSSB$ at each bend end, then add two $BA$):
>   $L_{\text{leg1}} = 80.0 - 5.0 = 75.0\text{ mm}$, $L_{\text{web}} = 120.0 - 2(5.0) = 110.0\text{ mm}$, $L_{\text{leg2}} = 80.0 - 5.0 = 75.0\text{ mm}$
>   $$L_{\text{flat}} = 75.0\text{ mm} + 110.0\text{ mm} + 75.0\text{ mm} + 2(5.906\text{ mm}) = 260.0\text{ mm} + 11.812\text{ mm} = 271.81\text{ mm}$$
> Both methods agree identically ($271.81\text{ mm}$).
>
> **Step 3. Total shop sheared width with hem and grooved seam**
> Single hem allowance $= 10.0\text{ mm}$; grooved seam allowance $= 3W = 3(6.0\text{ mm}) = 18.0\text{ mm}$.
> $$L_{\text{total}} = 271.81\text{ mm} + 10.0\text{ mm} + 18.0\text{ mm} = 299.81\text{ mm}$$
>
> > [!success] Answer
> > **(a)** $BA = 5.906\text{ mm}$, $OSSB = 5.000\text{ mm}$, $BD = 4.094\text{ mm}$; **(b)** $L_{\text{flat}} = 271.81\text{ mm}$ (both methods); **(c)** Total sheared blank width $= 299.81\text{ mm}$.

## 8. Self-checks

> [!question]- 1. In a third-angle drawing, two straight pipes cross in the top view at $x = 3.2\text{ m}$ and cross in the front view at $x = 3.2\text{ m}$. Are they skew or intersecting?
> > [!success]- Answer
> > They are **intersecting lines** (they physically collide at $x = 3.2\text{ m}$). Because their apparent crossings in both adjacent views lie on the exact same vertical projector perpendicular to `H/F`, both lines share identical $(x, y, z)$ coordinates at that point.

> [!question]- 2. Why does the cone sector-angle formula $\theta = 360^\circ(R_1/s_1)$ fail for an eccentric (oblique) conical reducer?
> > [!success]- Answer
> > The sector-angle formula assumes every element from the apex to the base has the **same constant slant length** $s_1$, which makes the unfolded base a circular arc. In an oblique cone, the apex is offset from the base center, so the slant length $s_{1,i}$ changes continuously around the circumference; the flat pattern must be stepped off using individual true slant lengths $s_{1,i}$ and base chords $c_1$.

> [!question]- 3. What is the miter angle $\alpha_m$ of a 5-piece $90^\circ$ round HVAC elbow, and how many full interior gores does it contain?
> > [!success]- Answer
> > $\alpha_m = \frac{90^\circ}{2(5 - 1)} = \frac{90^\circ}{8} = 11.25^\circ$. It has **2 half-segment end pieces** and **$N - 2 = 3$ full interior gores**.

> [!question]- 4. Two equal-diameter cylinders ($\varnothing 150\text{ mm}$) intersect perpendicularly with coplanar axes. What shape does their line of intersection appear to be in the front view (normal to both axes)?
> > [!success]- Answer
> > **Two straight diagonal lines crossing at $90^\circ$** at the center. In 3D space, those two diagonals are planar ellipses viewed edge-on.

> [!question]- 5. A square-to-round transition has a $400\text{ mm}$ square base and a $\varnothing 250\text{ mm}$ round top. Why is the seam placed at the midpoint of one straight side rather than at a corner of the square?
> > [!success]- Answer
> > The midpoint-to-quadrant element ($S$-$1$, $309.23\text{ mm}$ in Worked Example 6) is strictly **shorter** than the corner element ($A$-$1$, $368.27\text{ mm}$), minimizing weld or lock-seam length and keeping the unfolded pattern symmetric across the centerline.

> [!question]- 6. If a press-brake operator forgets to subtract bend deduction ($BD$) and cuts a $90^\circ$ L-bracket blank to the exact sum of the outside leg lengths ($L_1 + L_2$), will the finished bent bracket be too long or too short?
> > [!success]- Answer
> > **Too long** by exactly $BD = 2(R_i + t) - \frac{\pi}{2}(R_i + K t)$ per $90^\circ$ bend, because the metal stretches along the outer face while only the neutral axis ($r_n = R_i + Kt$) keeps its original length.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Skew-Line Collision Check, Visibility, and Shortest Clearance
- **Spot it:** Coordinates of two 3D pipes, struts, or tie rods $AB$ and $CD$; asks whether they intersect, which is visible in Top/Front view, or what their minimum clearance $d_{\min}$ is.
- **3-Minute Steps:**
  1. Write $\mathbf{u} = B - A$, $\mathbf{v} = D - C$, $\mathbf{w}_0 = C - A$.
  2. Compute cross product $\mathbf{n} = \mathbf{u} \times \mathbf{v}$ and $d_{\min} = |\mathbf{w}_0 \cdot \mathbf{n}| / \|\mathbf{n}\|$. If $d_{\min} = 0$, they intersect; if $d_{\min} > 0$, they are skew.
  3. For Top-view visibility at apparent crossing $(x, y)$, compare elevations $z$ (larger $z$ is visible).
  4. For Front-view visibility at apparent crossing $(x, z)$, compare depths $y$ (smaller $y$, closer to front viewer, is visible).
- **Traps & conventions:** Never confuse **vertical clearance at the top-view crossing** ($|z_1 - z_2|$) with **true shortest 3D distance** $d_{\min}$; $d_{\min}$ is always smaller than or equal to the vertical gap.
- **Sanity check:** Subtract both outside pipe radii ($R_1 + R_2$) from $d_{\min}$ when checking physical pipe-to-pipe clearance.

### Pattern 2: Dihedral Angle Between Planes and Line-Plane Angle
- **Spot it:** Two intersecting chute plates, roof planes, or hopper walls; asks for dihedral angle $\phi$, press-brake bend angle, or angle between a pipe and a plate.
- **3-Minute Steps:**
  1. Find normal vectors $\mathbf{n}_1$ and $\mathbf{n}_2$ pointing into the interior of the hopper (cross two edge vectors on each face).
  2. Compute angle between normals $\theta_n = \arccos\left(\frac{\mathbf{n}_1 \cdot \mathbf{n}_2}{\|\mathbf{n}_1\|\|\mathbf{n}_2\|}\right)$ (equals exterior bend angle).
  3. Interior dihedral angle: $\phi_{\text{int}} = 180^\circ - \theta_n$.
  4. For line-to-plane angle $\psi$: use **sine**, $\sin\psi = |\mathbf{u} \cdot \mathbf{n}| / (\|\mathbf{u}\|\|\mathbf{n}\|)$.
- **Traps & conventions:** Using $\cos\psi$ instead of $\sin\psi$ gives the angle to the plane's **normal** ($90^\circ - \psi$) rather than the angle to the plane itself.
- **Sanity check:** Two vertical walls meeting at $90^\circ$ give $\mathbf{n}_1 \cdot \mathbf{n}_2 = 0 \implies \phi_{\text{int}} = 90^\circ$; sloping hopper walls always open outward, so $\phi_{\text{int}} > 90^\circ$.

### Pattern 3: Cylinder-to-Cylinder Saddle Intersection
- **Spot it:** Vertical branch pipe (diameter $d = 2r$) welded onto a horizontal header (diameter $D = 2R$), centered or offset by $e$; asks for saddle drop or longest/shortest branch element.
- **3-Minute Steps:**
  1. Halve both diameters to get $R = D/2$ and $r = d/2$.
  2. Check $e + r \le R$ (ensures branch seats completely inside header).
  3. Elevation at angle $\theta$: $z(\theta) = \sqrt{R^2 - (e + r\sin\theta)^2}$; element length $L(\theta) = H_{\text{top}} - z(\theta)$.
  4. Maximum saddle drop (centered): $\Delta z_{\max} = R - \sqrt{R^2 - r^2}$.
- **Traps & conventions:** Do not plug diameters $D$ and $d$ directly into $\sqrt{R^2 - y^2}$, and do not confuse elevation $z$ (measured from header axis) with branch length $L$ (measured down from the top flange).
- **Sanity check:** For equal diameters ($r = R$, $e = 0$), $\Delta z_{\max} = R$ (the branch cuts all the way down to the header centerline).

### Pattern 4: Multi-Piece Mitered Elbows and Oblique Conical Reducers
- **Spot it:** $N$-piece $\Phi$-degree round elbow or eccentric conical reducer; asks for miter angle $\alpha_m$, nested sheet size, virtual apex, or true slant lengths.
- **3-Minute Steps:**
  1. Elbow miter angle: $\alpha_m = \Phi / [2(N - 1)]$; stretchout $L = \pi D$.
  2. End-piece heights: $h_{\text{end}}(\theta) = (R_c - R\cos\theta)\tan\alpha_m$; middle gore $= 2 h_{\text{end}}$; nested sheet height $= 2(N - 1)R_c \tan\alpha_m$.
  3. Oblique cone frustum: $H_{\text{full}} = h R_1 / (R_1 - R_2)$, $x_V = e (H_{\text{full}} / h)$.
  4. True slant length at station $i$: $s_{1,i} = \sqrt{r_i^2 + H_{\text{full}}^2}$, $s_{2,i} = s_{1,i}(H_{\text{top}}/H_{\text{full}})$.
- **Traps & conventions:** Dividing $\Phi$ by $N$ instead of $2(N - 1)$ is the most frequent miter-elbow error (for 4 pieces at $90^\circ$, $\alpha_m = 15^\circ$, not $22.5^\circ$).
- **Sanity check:** On a mitered elbow, $h_{\text{throat}} + h_{\text{heel}}$ must equal $2 h_{\text{CL}}$ identically.

### Pattern 5: Triangulation and Sheet-Metal Bend Allowance
- **Spot it:** Square-to-round transition piece or brake-formed sheet-metal bracket/channel with thickness $t$, inside radius $R_i$, and $K$-factor; asks for true element length or flat blank length.
- **3-Minute Steps:**
  1. Triangulation element: find horizontal plan distance $H$ in the top view, then $TL = \sqrt{H^2 + h^2}$; 12-div chord $c = 2r\sin 15^\circ$.
  2. Bend allowance: $BA = \frac{\pi \theta}{180^\circ}(R_i + K t)$.
  3. Outside setback: $OSSB = (R_i + t)\tan(\theta / 2)$; bend deduction $BD = 2\cdot OSSB - BA$.
  4. Flat blank length: $L_{\text{flat}} = \sum L_{\text{outside}} - \sum BD_i$ (then add hem and seam allowances).
- **Traps & conventions:** Never add $BA$ directly to **outside** leg dimensions (adding $BA$ to outside legs double-counts the corner radius; subtract $BD$ from outside legs, or add $BA$ only to **straight flat** legs).
- **Sanity check:** For a $90^\circ$ bend, $BD$ is always roughly $1.5t$ to $2.0t$ for standard radii, so $L_{\text{flat}}$ must always be slightly **smaller** than the sum of outside leg lengths.

## Appendix A. Formula Sheet

| Quantity | Formula | Symbols & Units |
|---|---|---|
| True length & slope (revolution / auxiliary) | $TL = \sqrt{H^2 + \Delta z^2}$, $\tan\alpha = \Delta z / H$ | $H = \sqrt{\Delta x^2 + \Delta y^2}$: plan length; $\Delta z$: vertical rise (m or mm) |
| Shortest distance between skew lines | $d_{\min} = \frac{\|(Q_1 - P_1) \cdot (\mathbf{u} \times \mathbf{v})\|}{\|\mathbf{u} \times \mathbf{v}\|}$ | $\mathbf{u}, \mathbf{v}$: line direction vectors (m or mm) |
| Line-to-plane angle $\psi$ | $\sin\psi = \frac{\|\mathbf{u} \cdot \mathbf{n}\|}{\|\mathbf{u}\|\|\mathbf{n}\|}$ | $\mathbf{u}$: line direction; $\mathbf{n}$: plane normal |
| Interior dihedral angle (inward normals) | $\phi_{\text{int}} = 180^\circ - \arccos\left(\frac{\mathbf{n}_1 \cdot \mathbf{n}_2}{\|\mathbf{n}_1\|\|\mathbf{n}_2\|}\right)$ | $\mathbf{n}_1, \mathbf{n}_2$: inward plane normals; $\theta_{\text{bend}} = 180^\circ - \phi_{\text{int}}$ |
| Cylinder-cylinder saddle elevation | $z(\theta) = \sqrt{R^2 - (e + r\sin\theta)^2}$ | $R$: header radius; $r$: branch radius; $e$: offset (mm) |
| Centered tee maximum saddle drop | $\Delta z_{\max} = R - \sqrt{R^2 - r^2}$ | $R > r$ (mm) |
| $N$-piece mitered elbow miter angle | $\alpha_m = \frac{\Phi}{2(N - 1)}$ | $\Phi$: total turn angle (deg); $N$: number of pieces |
| Elbow end-piece & nested sheet height | $h_{\text{end}}(\theta) = (R_c - R\cos\theta)\tan\alpha_m$, $H_{\text{nested}} = 2(N-1)R_c\tan\alpha_m$ | $R_c$: centerline bend radius; $R$: duct radius (mm) |
| Oblique cone virtual apex | $H_{\text{full}} = \frac{h R_1}{R_1 - R_2}$, $x_V = e\,\frac{H_{\text{full}}}{h}$ | $h$: reducer height; $R_1, R_2$: base/top radii; $e$: offset (mm) |
| Oblique cone slant lengths & 12-div chord | $s_{1,i} = \sqrt{r_i^2 + H_{\text{full}}^2}$, $c = 2R\sin 15^\circ$ | $r_i$: plan distance from apex to base station $i$ (mm) |
| Sheet-metal bend allowance ($BA$) | $BA = \frac{\pi \theta}{180^\circ}(R_i + K t)$ | $\theta$: bend angle from flat (deg); $R_i$: inside radius; $t$: thickness (mm) |
| Outside setback ($OSSB$) & bend deduction ($BD$) | $OSSB = (R_i + t)\tan(\theta/2)$, $BD = 2\cdot OSSB - BA$ | $OSSB, BD$: mm |
| Flat blank length (bend deduction method) | $L_{\text{flat}} = \sum L_{\text{outside}} - \sum BD_i$ | $L_{\text{outside}}$: outside mold-line leg lengths (mm) |

## Appendix B. Board Traps

1. **Assuming lines that cross in one view intersect in 3D:** Two lines intersect only when their crossings in two adjacent views lie on the exact same projector perpendicular to the folding line.
2. **Reversing the visibility test in third-angle projection:** Always inspect the **adjacent view**; the line closer to the `H/F` folding line is the one visible at the crossing (higher $z$ in Top view, smaller depth $y$ in Front view).
3. **Equating vertical clearance at a plan crossing to shortest 3D clearance:** The vertical gap $|z_1 - z_2|$ at the top-view crossing is always greater than or equal to the true shortest perpendicular distance $d_{\min}$.
4. **Using cosine instead of sine for line-to-plane angle:** The dot product with the plane normal $\mathbf{n}$ gives the angle to the normal, so $\sin\psi = |\mathbf{u}\cdot\mathbf{n}|/(\|\mathbf{u}\|\|\mathbf{n}\|)$.
5. **Forgetting the double-visibility rule on intersections:** An intersection curve segment is drawn solid only when it sits on visible faces of **both** solids in that view.
6. **Omitting limiting cutting planes on offset cylinder intersections:** Using only fixed $30^\circ$ intervals misses the exact top crown ($y = 0$) and extreme tangent points ($y = e \pm r$) of an offset branch.
7. **Dividing elbow turn angle $\Phi$ by $N$ instead of $2(N - 1)$:** A 4-piece $90^\circ$ elbow has 6 half-angles ($\alpha_m = 15^\circ$), never 4 ($\neq 22.5^\circ$).
8. **Using the base perimeter as the stretchout line on an oblique prism or cylinder:** Oblique prisms and cylinders require a **right section** perpendicular to the true-length elements as the stretchout baseline.
9. **Taking truncated pyramid or cone cut heights directly from foreshortened edges:** Always project cut points horizontally onto a revolved or contour **true-length** edge before swinging radial distances into the flat pattern.
10. **Applying $\theta = 360^\circ(R_1/s_1)$ to an oblique cone:** Oblique cones have variable slant heights and must be laid out station by station using individual true lengths and base chords.
11. **Adding bend allowance ($BA$) to outside leg dimensions:** Outside dimensions include the corner overlap; subtract **bend deduction ($BD$)** from outside leg sums, or add $BA$ strictly to straight flat leg lengths.
12. **Mixing up bend angle and included angle on acute/obtuse bends:** Standard $BA$ and $OSSB$ formulas use the **bend angle** $\theta$ (angle swept from flat), which is supplementary to the inside included angle ($180^\circ - \theta$).

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Clauses | Pack Sections |
|---|---|---|
| Giesecke et al., *Technical Drawing with Engineering Graphics* (15th ed.) | Ch. 8 (Auxiliary Views & Descriptive Geometry), Ch. 13 (Intersections & Developments) | Sections 1–7, Worked Examples 3–7 |
| French, Vierck & Foster, *Engineering Drawing and Graphic Technology* (14th ed.) | Ch. 9 (Descriptive Geometry), Ch. 10 (Intersections & Developments) | Sections 1–6 |
| Pare, Loving, Hill & Pare, *Descriptive Geometry* (9th ed.) | Ch. 1–8 (Lines, Planes, Skew Clearance, Dihedral Angles), Ch. 11–14 (Intersections & Developments) | Sections 1–3, Worked Examples 1–2 |
| ASME Y14.3; ISO 5456-2 | Orthographic projection, auxiliary views, reference planes | Sections 1–2 |
| SMACNA *HVAC Duct Construction Standards* | Mitered round elbows, square-to-round transitions, Pittsburgh lock and grooved seams | Sections 4, 6, 7, Worked Example 4 |

### Figure Specifications (`Images/`)

All seven figures are generated as `.webp` files in `Images/`:

| Filename | Section | Content & Drawing Specification |
|---|---|---|
| `ed3-01-skew-lines-visibility-and-revolution.webp` | Section 1.2 | (a) Third-angle Top/Front visibility test for skew rods $AB$ and $CD$ in Worked Example 1; (b) cone-of-revolution construction giving $TL = 5.55\text{ m}$ and $\alpha = 25.64^\circ$ |
| `ed3-02-skew-clearance-and-dihedral.webp` | Section 2.4 | (a) Plane-method edge view showing shortest skew-pipe clearance $d_{\min} = 0.995\text{ m}$; (b) point-view construction along the hopper hip edge showing $\phi_{\text{int}} = 101.02^\circ$ and $78.98^\circ$ bend angle |
| `ed3-03-cylinder-intersection-saddle.webp` | Section 3.3 | (a) Front orthographic view of $\varnothing 120\text{ mm}$ branch on $\varnothing 200\text{ mm}$ header with $20.0\text{ mm}$ saddle drop; (b) branch flat-pattern length profile comparing centered ($e = 0$) and offset ($e = 25\text{ mm}$) branches |
| `ed3-04-mitered-elbow-development.webp` | Section 4.3 | (a) 4-piece $90^\circ$ mitered elbow elevation ($D = 300\text{ mm}$, $R_c = 450\text{ mm}$, $\alpha_m = 15^\circ$); (b) zero-waste nested flat-pattern sheet layout ($942.5 \times 723.5\text{ mm}$) |
| `ed3-05-oblique-cone-development.webp` | Section 5.3 | (a) Front view of flat-bottom eccentric conical reducer ($D_1 = 240\text{ mm}$ to $D_2 = 120\text{ mm}$, $h = 200\text{ mm}$, $e = 60\text{ mm}$) with virtual apex $V(120, 400)$; (b) full unfolded asymmetric radial-line flat pattern |
| `ed3-06-square-to-round-triangulation.webp` | Section 6.3 | (a) Top view of $400\text{ mm}$ square-to-$\varnothing 250\text{ mm}$ round transition; (b) true-length right-triangle diagram ($h = 300\text{ mm}$); (c) quarter flat-pattern layout built by triangulation |
| `ed3-07-bend-allowance-and-seams.webp` | Section 7.2 | (a) $90^\circ$ sheet-metal bend cross-section showing $R_i$, $t$, neutral axis $r_n = R_i + Kt$, $OSSB$, and $BA$; (b) standard shop edge profiles (lap, grooved lock, Pittsburgh lock, single hem, wired edge) |

[^bend-angle-conv]: Some press-brake shop charts define the **included angle** $\beta_{\text{inc}}$ inside the bent flange rather than the **bend angle** $\theta = 180^\circ - \beta_{\text{inc}}$ bent from flat. Always convert an included angle to $\theta = 180^\circ - \beta_{\text{inc}}$ before substituting into $BA = \frac{\pi \theta}{180^\circ}(R_i + K t)$ and $OSSB = (R_i + t)\tan(\theta/2)$. *(Giesecke Ch. 13; SMACNA)*
