---
type: drill-set
generated: drill_to_md
drill: cad-3d-parametric-and-assembly-modeling
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Computer-Aided Drafting
semester: 2nd Year - 1st Semester
topic: "3D parametric & assembly modeling"
companion: "[[3D parametric & assembly modeling - Reviewer]]"
tags:
  - drill
---
# 3D parametric & assembly modeling - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[3D parametric & assembly modeling - Reviewer]].

## Formulas from memory

> [!question]- CAD5F1. Euler-Poincare topological validity equation for a 2-manifold B-Rep polyhedron (and its simplified form with no holes)
> $$V - E + F - R = 2(S - G)$$ where $V$ = vertices, $E$ = edges, $F$ = faces, $R$ = inner loops (rings), $S$ = shells, and $G$ = genus (through-holes). For $S = 1, G = 0, R = 0$, it reduces to $V - E + F = 2$.

> [!question]- CAD5F2. Topological entity increments ($\Delta V, \Delta E, \Delta F, \Delta R, \Delta G$) for a rectangular through-hole vs. a rectangular blind pocket
> Rectangular **through-hole**: $+8V, +12E, +4F, +2R, +1G$. Rectangular **blind pocket**: $+8V, +12E, +5F, +1R, +0G$ (blind pockets never change genus $G$).

> [!question]- CAD5F3. CSG net solid volume $V_{\text{net}}$ and part mass $m$ with $\text{mm}^3$ to $\text{m}^3$ conversion
> $$V_{\text{net}} = V_{\text{base}} + \sum V_{\text{add}} - \sum V_{\text{cut}}, \qquad m = \rho V_{\text{net}}$$ with $1\text{ m}^3 = 10^9\text{ mm}^3$ (so $V_{\text{m}^3} = V_{\text{mm}^3} \times 10^{-9}$) and $\rho$ in $\text{kg/m}^3$.

> [!question]- CAD5F4. Unconstrained 2D sketch Degrees of Freedom (DOF) for a point, line segment, circle, and circular arc
> **Point**: $2\text{ DOF}$ ($x, y$); **Line segment**: $4\text{ DOF}$ ($x_1, y_1, x_2, y_2$); **Circle**: $3\text{ DOF}$ ($x_c, y_c, r$); **Circular arc**: $5\text{ DOF}$ ($x_c, y_c, r, \theta_1, \theta_2$).

> [!question]- CAD5F5. Second Theorem of Pappus-Guldinus for the volume $V$ of a full $360^{\circ}$ revolved solid
> $$V = 2\pi \bar{r} A$$ where $A$ is the closed half-profile cross-sectional area ($\text{mm}^2$) lying strictly on one side of the axis, and $\bar{r}$ is the centroid distance from the revolution axis ($\text{mm}$).

> [!question]- CAD5F6. Mold/casting draft radial runout $\Delta r$ and resulting top diameter $D_{\text{top}}$ of a drafted cylindrical boss of height $h$ and draft angle $\alpha$
> $$\Delta r = h\tan\alpha, \qquad D_{\text{top}} = D_{\text{base}} - 2\Delta r = D_{\text{base}} - 2h\tan\alpha$$ (taper applies to both sides of the diameter).

> [!question]- CAD5F7. Circular pattern equal-spacing angle $\Delta\theta$ for $n$ instances, and concentric inner fillet radius $R_{\text{in}}$ produced by Fillet before Shell
> $$\Delta\theta = \frac{360^{\circ}}{n}, \qquad R_{\text{in}} = R_{\text{out}} - t$$ (valid when $R_{\text{out}} > t$, maintaining uniform wall thickness $t$).

> [!question]- CAD5F8. Gear mate angular velocity ratio and output revolutions $N_2$ in terms of input revolutions $N_1$ and tooth counts $Z_1, Z_2$
> $$\frac{\omega_2}{\omega_1} = -\frac{Z_1}{Z_2}, \qquad N_2 = N_1\left(\frac{Z_1}{Z_2}\right)$$ (negative sign for external meshing gears, positive for internal gears).

> [!question]- CAD5F9. Rack-and-Pinion mate linear rack travel $s$ from pinion pitch diameter $D_p$ and pinion revolutions $N$
> $$s = \pi D_p N$$ with $D_p$ and $s$ in $\text{mm}$ and $N$ in complete revolutions.

> [!question]- CAD5F10. Screw mate thread lead $L$ and axial nut travel $s$ for $N$ screw revolutions, thread pitch $p$, and $n_{\text{starts}}$ starts
> $$L = n_{\text{starts}} \cdot p, \qquad s = N L = N(n_{\text{starts}} p)$$ with $p$ and $L$ in $\text{mm}$ (or $\text{mm/rev}$) and $s$ in $\text{mm}$.

> [!question]- CAD5F11. Radial clearance $c_r$ between a bore $D_{\text{bore}}$ and shaft $d_{\text{shaft}}$, and static annular interference overlap volume $V_{\text{interf}}$ over axial width $w$
> $$c_r = \frac{D_{\text{bore}} - d_{\text{shaft}}}{2} \quad (c_r > 0\text{ clearance},\; c_r < 0\text{ interference})$$ $$V_{\text{interf}} = \frac{\pi}{4}\left(d_{\text{shaft}}^2 - d_{\text{bore}}^2\right) w \quad (d_{\text{shaft}} > d_{\text{bore}})$$

> [!question]- CAD5F12. Composite assembly Center of Gravity coordinates $(\bar{x}, \bar{y}, \bar{z})$ for multi-material components
> $$\bar{x} = \frac{\sum m_i x_i}{\sum m_i}, \qquad \bar{y} = \frac{\sum m_i y_i}{\sum m_i}, \qquad \bar{z} = \frac{\sum m_i z_i}{\sum m_i}$$ where $m_i = \rho_i V_i$ is each component's mass.


## Problems with fresh numbers

### CAD5P1

A machined mounting block ($\rho = 2700\text{ kg/m}^3$) starts as a solid cuboid measuring $120\text{ mm} \times 80\text{ mm} \times 45\text{ mm}$. Two isolated subtractive CSG operations are cut into it: (1) a $35\text{ mm} \times 35\text{ mm}$ square through-hole passing through the $45\text{ mm}$ thickness, and (2) a $45\text{ mm} \times 30\text{ mm}$ rectangular blind pocket cut $10\text{ mm}$ deep into the top face (giving valid B-Rep topology $V=24, E=36, F=15, R=3, S=1, G=1$).

> [!question]- Part 1. Compute the net CSG volume $V_{\text{net}}$ in $\text{cm}^3$.
> **Hint**
>
> $V_{\text{net}} = LWH - a^2 H - L_p W_p d_p$, then divide $\text{mm}^3$ by $1000$ to get $\text{cm}^3$.
>
> **Work**
>
> $V_A = (120)(80)(45) = 432,000\text{ mm}^3$, $V_B = (35)^2(45) = 55,125\text{ mm}^3$, $V_C = (45)(30)(10) = 13,500\text{ mm}^3$, so $V_{\text{net}} = 363,375\text{ mm}^3 = 363.4\text{ cm}^3$.
>
> **Answer:** $V_net = 363.4$ cm^3

> [!question]- Part 2. Compute the finished mass $m$ in $\text{kg}$.
> **Hint**
>
> $m = \rho V_{\text{net}} \times 10^{-9}$ when $V_{\text{net}}$ is in $\text{mm}^3$.
>
> **Work**
>
> $m = (2700)(363,375 \times 10^{-9}) = 0.98\text{ kg}$.
>
> **Answer:** $m = 0.9811$ kg

### CAD5P2

A fully defined rectangular plate sketch ($4$ lines + $1$ interior circle, $\text{DOF} = 19 - 14 - 5 = 0$) is anchored at its bottom-left corner $(0, 0)$ with design-intent equations $x_c = W/2$, $y_c = H/2$, and $D = 0.20H$. A design revision updates the driving dimensions to $W = 210\text{ mm}$ and $H = 116\text{ mm}$.

> [!question]- Part 1. Find the updated hole center coordinates $x_c$ and $y_c$ in $\text{mm}$.
> **Hint**
>
> Evaluate $x_c = W/2$ and $y_c = H/2$ directly from the revised plate dimensions.
>
> **Work**
>
> $x_c = 210/2 = 105.0\text{ mm}$, $y_c = 116/2 = 58.0\text{ mm}$.
>
> **Answer:** $x_c = 105.0$ mm; $y_c = 58.00$ mm

> [!question]- Part 2. Find the updated hole diameter $D$ in $\text{mm}$.
> **Hint**
>
> $D = k H$.
>
> **Work**
>
> $D = (0.20)(116) = 23.2\text{ mm}$.
>
> **Answer:** $D = 23.20$ mm

### CAD5P3

A cast flanged shaft hub ($\rho = 7150\text{ kg/m}^3$) is created by revolving an L-shaped half-profile $360^{\circ}$ about the $Z$-axis: flange diameter $D_f = 110\text{ mm}$ and thickness $t_f = 14\text{ mm}$; cylindrical boss diameter $D_b = 72\text{ mm}$ and height $h_b = 54\text{ mm}$ above the flange; central through-bore $D_{\text{bore}} = 32\text{ mm}$. A circular pattern cuts $n = 6$ through-bolt holes of diameter $d_h = 8\text{ mm}$ through the flange, and a $2.5^{\circ}$ inward casting draft is applied to the boss starting from its base.

> [!question]- Part 1. Using Pappus-Guldinus ($V = 2\pi \bar{r} A$) minus the bolt holes, find the net volume $V_{\text{net}}$ in $\text{cm}^3$ and finished mass $m$ in $\text{kg}$.
> **Hint**
>
> Split the half-profile into flange ($A_1, r_1$) and boss ($A_2, r_2$) rectangles, find $V_{\text{rev}} = 2\pi \bar{r} A_{\text{tot}}$, then subtract $n(\pi/4)d_h^2 t_f$.
>
> **Work**
>
> $A_1 = 546.0\text{ mm}^2$ ($r_1 = 35.5\text{ mm}$), $A_2 = 1,080.0\text{ mm}^2$ ($r_2 = 26.0\text{ mm}$), $\bar{r} = 29.190\text{ mm}$, $V_{\text{rev}} = 298,218.8\text{ mm}^3$, $V_{\text{holes}} = 4,222.3\text{ mm}^3$, $V_{\text{net}} = 294.00\text{ cm}^3$, $m = 2.10\text{ kg}$.
>
> **Answer:** $V_net = 294.00$ cm^3; $m = 2.102$ kg

> [!question]- Part 2. Find the radial draft runout $\Delta r$ and the resulting outer diameter $D_{\text{boss,top}}$ at the top of the boss in $\text{mm}$.
> **Hint**
>
> $\Delta r = h_b \tan\alpha$ and $D_{\text{boss,top}} = D_b - 2\Delta r$.
>
> **Work**
>
> $\Delta r = (54)\tan(2.5^{\circ}) = 2.36\text{ mm}$; $D_{\text{boss,top}} = 72 - 2(2.36) = 67.28\text{ mm}$.
>
> **Answer:** $Delta r = 2.358$ mm; $D_boss,top = 67.28$ mm

### CAD5P4

In a 1-DOF screw-jack CAD assembly, an input pinion ($Z_1 = 18$ teeth) drives an output gear-screw ($Z_2 = 63$ teeth) through a Gear Mate. The output screw has a 1-start trapezoidal thread of pitch $p = 3.5\text{ mm}$ coupled via a Screw Mate to a non-rotating lifting nut. The input pinion turns $N_1 = 14$ complete revolutions.

> [!question]- Part 1. Find the number of revolutions $N_2$ completed by the output gear-screw.
> **Hint**
>
> $N_2 = N_1 (Z_1 / Z_2)$.
>
> **Work**
>
> $N_2 = (14)(18/63) = 4.00\text{ rev}$.
>
> **Answer:** $N_2 = 4.000$ rev

> [!question]- Part 2. Find the thread lead $L$ in $\text{mm/rev}$ and the lifting nut linear travel $s$ in $\text{mm}$.
> **Hint**
>
> $L = n_{\text{starts}} p$ and $s = N_2 L$.
>
> **Work**
>
> $L = (1)(3.5) = 3.5\text{ mm/rev}$; $s = (4.00)(3.5) = 14.0\text{ mm}$.
>
> **Answer:** $L = 3.500$ mm/rev; $s = 14.00$ mm

### CAD5P5

A coaxial bearing-housing subassembly starts at $x = 0$: Part 1 is a hollow housing ($\rho_1 = 2700\text{ kg/m}^3$) from $x = 0$ to $x = 75\text{ mm}$ with $D_o = 110\text{ mm}$ and bore $D_b = 50.00\text{ mm}$; Part 2 is a solid shaft ($\rho_2 = 8400\text{ kg/m}^3$) from $x = 0$ to $x = 180\text{ mm}$ with diameter $d_s = 49.91\text{ mm}$. Later, an undersized retaining collar (bore $d_c = 49.43\text{ mm}$, width $w_c = 16\text{ mm}$) is mistakenly mated concentrically onto the shaft.

> [!question]- Part 1. Find the radial clearance $c_r$ between the housing bore and the shaft in $\text{mm}$.
> **Hint**
>
> $c_r = (D_b - d_s)/2$.
>
> **Work**
>
> $c_r = (50.00 - 49.91)/2 = 0.045\text{ mm}$.
>
> **Answer:** $c_r = 0.04500$ mm

> [!question]- Part 2. Find the total assembly mass $m_{\text{tot}}$ in $\text{kg}$ and composite CG coordinate $\bar{x}$ in $\text{mm}$ (excluding the mistaken collar).
> **Hint**
>
> Compute $m_1 = \rho_1 V_1$, $m_2 = \rho_2 V_2$, then $\bar{x} = (m_1 x_1 + m_2 x_2)/(m_1 + m_2)$ with $x_1 = L_1/2$ and $x_2 = L_2/2$.
>
> **Work**
>
> $m_1 = 1.5268\text{ kg}$ at $x_1 = 37.5\text{ mm}$, $m_2 = 2.9581\text{ kg}$ at $x_2 = 90.0\text{ mm}$; $m_{\text{tot}} = 4.48\text{ kg}$, $\bar{x} = 72.13\text{ mm}$.
>
> **Answer:** $m_tot = 4.485$ kg; $x_bar = 72.13$ mm

> [!question]- Part 3. Find the static interference overlap volume $V_{\text{interf}}$ of the undersized collar on the shaft in $\text{mm}^3$.
> **Hint**
>
> $V_{\text{interf}} = (\pi/4)(d_s^2 - d_c^2) w_c$.
>
> **Work**
>
> $V_{\text{interf}} = (\pi/4)(49.91^2 - 49.43^2)(16) = 599.2\text{ mm}^3$.
>
> **Answer:** $V_interf = 599.2$ mm^3

### CAD5P6

A linear actuator assembly uses a Rack-and-Pinion mate where a pinion of pitch diameter $D_p = 30\text{ mm}$ rotates $N = 3.75$ revolutions. During static fit verification, its mounting hub bore measures $D_{\text{bore}} = 25.03\text{ mm}$ while the mating shaft measures $d_{\text{shaft}} = 25.05\text{ mm}$.

> [!question]- Part 1. Compute the linear rack travel $s$ in $\text{mm}$.
> **Hint**
>
> $s = \pi D_p N$.
>
> **Work**
>
> $s = \pi(30)(3.75) = 353.43\text{ mm}$.
>
> **Answer:** $s = 353.43$ mm

> [!question]- Part 2. Compute the signed radial clearance $c_r = (D_{\text{bore}} - d_{\text{shaft}})/2$ in $\text{mm}$ (negative indicates static interference).
> **Hint**
>
> $c_r = (D_{\text{bore}} - d_{\text{shaft}})/2$. Keep the sign.
>
> **Work**
>
> $c_r = (25.03 - 25.05)/2 = -0.010\text{ mm}$.
>
> **Answer:** $c_r = -0.010000$ mm


## Terms

> [!question]- CAD5T1. Wireframe vs. Surface vs. Solid CAD models
> **Wireframe** stores 3D vertices and edges only (ambiguous, no mass). **Surface** stores zero-thickness mathematical faces (area only unless stitched watertight). **Solid** stores a watertight closed volume with explicit interior/exterior topology for mass, interference, FEA, and CAM.

> [!question]- CAD5T2. Constructive Solid Geometry (CSG) and regularized Boolean operations
> Represents a 3D part as a binary tree of solid primitives combined by regularized **Union** ($A \cup B$), **Difference** ($A - B$), and **Intersection** ($A \cap B$). Regularization discards dangling zero-thickness faces, edges, or isolated vertices.

> [!question]- CAD5T3. Boundary Representation (B-Rep)
> Defines a 3D solid by explicitly storing its enclosing boundary as a topological hierarchy (**shells, faces, loops, edges, vertices**) tied to underlying surface and curve equations. Modern CAD kernels use a hybrid feature-history / B-Rep architecture.

> [!question]- CAD5T4. Driving dimension vs. Driven (reference) dimension
> A **driving dimension** actively constrains the sketch solver and reshapes geometry when edited. A **driven (reference) dimension** only displays a calculated value (gray/parentheses) without constraining the solver, preventing over-definition.

> [!question]- CAD5T5. Three parametric sketch solver states
> **Under-defined** ($\text{DOF} > 0$, blue, entities can still move or resize), **Fully defined** ($\text{DOF} = 0$, black, uniquely locked to the Sketch Origin), and **Over-defined / Conflicting** (red/yellow, redundant or contradictory constraints).

> [!question]- CAD5T6. Design intent
> The planned way a parametric 3D model updates when its governing dimensions change, controlled through geometric relations, symmetry, end conditions, and equations (such as $x_c = W/2$).

> [!question]- CAD5T7. Feature Tree, Parent-Child relationship, and Rollback Bar
> The **Feature Tree** is the top-to-bottom chronological list of modeling operations. A **parent** provides geometry referenced by a downstream **child** (suppressing the parent suppresses or breaks its children). The **Rollback Bar** freezes history to insert upstream features without rebuilding from scratch.

> [!question]- CAD5T8. Bottom-up vs. Top-down assembly modeling and Master Skeleton Sketch
> **Bottom-up** builds independent part files first and mates them in an assembly (best for standard hardware). **Top-down (in-context)** builds custom parts inside the assembly driven downward by a shared **master skeleton (layout) sketch**.

> [!question]- CAD5T9. Interference Detection vs. Clearance Verification vs. Collision Detection
> **Interference Detection** finds static overlapping volume ($V_{\text{overlap}} > 0$). **Clearance Verification** checks whether the static minimum gap between non-touching parts meets a threshold ($d_{\text{min}} \ge d_{\text{req}}$). **Collision Detection** halts moving parts on contact during dynamic motion.

> [!question]- CAD5T10. Bidirectional associativity, Exploded View, and Model-Based Definition (MBD)
> **Bidirectional associativity** links 3D parts, assemblies, and 2D drawings so Model Items edit both ways. An **Exploded View** separates parts along assembly axes with explode lines without breaking mates. **MBD** (ASME Y14.41, ISO 16792) embeds tolerances and PMI directly on the 3D model.


## Theory check

> [!question]- CAD5C1. Why can a 3D wireframe model not compute mass properties or static interference, and which CSG Boolean operation is non-commutative?
> A wireframe stores only edges and vertices with no closed watertight boundary separating interior solid from exterior air, so volume integration and Boolean overlap are undefined. Among Boolean operators, **Difference** is strictly non-commutative ($A - B \neq B - A$), while Union and Intersection commute.

> [!question]- CAD5C2. A closed rectangle has Horizontal/Vertical relations on all four sides plus driving dimensions $W$ and $H$, yet remains blue (under-defined). How many DOF remain and how do you fix it?
> Exactly **2 translational DOF** ($T_x, T_y$) remain because the rectangle can still slide anywhere in the sketch plane. Adding one `Coincident` relation anchoring a corner (or a centered midpoint construction line) to the **Sketch Origin** $(0, 0)$ locks both remaining DOF.

> [!question]- CAD5C3. Why must you apply Fillet before Shell for uniform wall thickness, and why do decorative fillets sit at the bottom of the Feature Tree?
> **Fillet before Shell** creates concentric outer and inner radii ($R_{\text{in}} = R_{\text{out}} - t$) with uniform wall thickness $t$; **Shell before Fillet** leaves a sharp inner corner and thins the corner wall. Placing decorative fillets last prevents downstream sketches and mates from depending on edges that vanish during edits.

> [!question]- CAD5C4. What geometric limits govern Revolve and Sweep features, and why prefer Through All or Mid Plane over Blind extrusions?
> A **Revolve** profile must lie strictly on one side of the axis without crossing it; a **Sweep** path radius must exceed the profile half-width ($R_{\text{path}} > r_{\text{profile}}$) to avoid self-intersection. **Through All** survives wall-thickness changes, and **Mid Plane** keeps primary datum planes centered for mirrors and mates.

> [!question]- CAD5C5. How many DOF remain on a shaft after Concentric + planar Coincident mates, and why do two Concentric mates on misaligned holes fail?
> **1 DOF** remains (pure axial rotation $R_z$): Concentric removes 4 DOF ($T_x, T_y, R_x, R_y$), and Coincident removes only 1 additional DOF ($T_z$). Two Concentric mates on holes whose center spacing differs even slightly over-constrain the assembly because both mates try to lock $T_x, T_y$ to conflicting positions.

> [!question]- CAD5C6. How do you prevent circular external references in a top-down assembly, and when do you switch a subassembly from Rigid to Flexible?
> Drive all custom mating parts strictly downward from one **master skeleton sketch** instead of referencing Part A to Part B and Part B back to Part A. Switch a subassembly from **Rigid** (default, saves CPU) to **Flexible** whenever its internal mates must articulate inside the top-level mechanism (such as a hydraulic cylinder).

> [!question]- CAD5C7. How should an engineer interpret CAD Interference Detection flags, and why must multi-material assembly CG use mass instead of volume?
> Separate **intentional interference** (press-fit dowel pins, bushings, O-ring squeeze, modeled threads) from **unintended geometric collisions** (bolt shanks piercing ribs). Multi-material CG must weight each centroid by mass $m_i = \rho_i V_i$ because denser metals pull the CG far more strongly than equal volumes of lighter alloys.

> [!question]- CAD5C8. Match Top-Level Only, Parts Only, and Indented BOMs to their users, and explain why manual quantity overrides break associative BOMs.
> **Top-Level Only** (subassemblies as single lines) serves final shop assembly; **Parts Only** (flattened summed totals) serves Purchasing/procurement; **Indented** (hierarchical tree `2, 2.1, 2.2`) serves engineering review and ERP. Typing manual overrides breaks the live link to the 3D assembly; always update part counts in the 3D assembly instead.
