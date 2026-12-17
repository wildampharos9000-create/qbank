---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Statics: force systems & equilibrium"
subtopic: ["Equilibrium & supports"]
board-subject: MESL
status: unread
sources:
  - "Allen & Zalewski, Form and Forces: Designing Efficient, Expressive Structures (Wiley, 2010)"
  - "Culmann, Die graphische Statik (Zurich, 1866)"
  - "Maxwell, On Reciprocal Figures, Frames, and Diagrams of Forces (Trans. Royal Soc. Edinburgh, 1870)"
  - "Cremona, Le figure reciproche nella statica grafica (Milan, 1872); Bow, Economics of Construction (1873)"
  - "Heyman, The Stone Skeleton (Cambridge University Press, 1995)"
  - "Baker et al., Maxwell's Reciprocal Diagrams and Discrete Michell Frames (SMO, 2013); Block & Ochsendorf, Thrust Network Analysis (2007)"
tags:
  - statics-of-rigid-bodies
  - graphic-statics
  - funicular-polygon
  - structural-design
  - optional-topic
  - reading-pack
needs:
  - "[[Structural Analysis (Trusses, Frames, and Machines)]]"
---
# Graphic Statics and Funicular Polygon Structural Design (optional)

> [!abstract] Overview
> - **Section 1** introduces the geometric duality between form diagrams and force diagrams, establishes Bow's interval notation, and shows how clockwise tracing around a joint identifies tension ($T$) and compression ($C$) directly (Worked Example 1).
> - **Section 2** constructs the funicular (string) polygon from a pole $O$ and pole distance $H$, locates the resultant line of action of non-concurrent loads, and solves support reactions graphically with the closing line (Worked Example 2).
> - **Section 3** derives Culmann's moment law $M(x) = H \cdot z(x)$ from similar triangles, connects funicular ordinates to beam bending moment diagrams, and applies parabolic funicular relations to arch and cable sizing (Worked Example 3).
> - **Section 4** extends graphical equilibrium to pin-jointed trusses through Maxwell-Cremona reciprocal diagrams, demonstrating how zero-force members appear as coincident vertices and solving a four-panel pitched roof truss (Worked Example 4).
> - **Section 5** applies graphic statics to structural form-finding, masonry arch thrust lines under Heyman's Safe Theorem, Maxwell's Load Path Theorem for minimum-volume trusses, and 3D polyhedral thrust networks (Worked Example 5).
> - **Section 6** provides six folded self-checks, followed by the Board-Exam Solving Guide and Appendices A to C.

**Sources.** Edward Allen and Waclaw Zalewski, *Form and Forces: Designing Efficient, Expressive Structures* (Wiley, 2010), cited as *(Allen & Zalewski, Ch. n)*; Karl Culmann, *Die graphische Statik* (1866), cited as *(Culmann 1866)*; James Clerk Maxwell, *On Reciprocal Figures, Frames, and Diagrams of Forces* (1870), cited as *(Maxwell 1870)*; Luigi Cremona (1872) and Robert H. Bow (1873), cited as *(Cremona 1872; Bow 1873)*; Jacques Heyman, *The Stone Skeleton* (1995), cited as *(Heyman 1995, pp. 12–28)*; William F. Baker et al. (2013) and Philippe Block and John Ochsendorf (2007), cited as *(Baker et al. 2013; Block & Ochsendorf 2007)*.

**How to read this pack.** This is an optional enrichment topic extending [[Structural Analysis (Trusses, Frames, and Machines)]]. Sections 1 and 2 establish the geometric rules for reading and drawing reciprocal diagrams. Sections 3 and 4 apply those tools to beams, arches, cables, and trusses. Section 5 shifts from analysis of a fixed shape to form-finding and structural optimization. Follow each figure alongside the worked example in its section before moving to the next diagram.

**Assumed background.** Coplanar force equilibrium ($\sum F_x = 0$, $\sum F_y = 0$, $\sum M_O = 0$), pin and roller supports, two-force members, tension ($T$) and compression ($C$) conventions, static determinacy ($m + r = 2j$), and zero-force member rules from [[Structural Analysis (Trusses, Frames, and Machines)]].

---

## 1. Duality of form and force diagrams with Bow's notation

Algebraic methods such as the Method of Joints and Method of Sections in [[Structural Analysis (Trusses, Frames, and Machines)]] solve for internal bar forces only after the geometry of the structure is already fixed. If a designer wants to reshape a roof truss or bridge arch so that chord forces stay uniform or web forces shrink, algebraic analysis requires repeated trial-and-error recalculation. **Graphic statics** solves equilibrium using two coupled geometric drawings: a **form diagram** showing the physical geometry of the structure and lines of action of loads, and a **force diagram** showing the magnitudes and directions of all external and internal forces drawn to a chosen force scale. *(Allen & Zalewski, Ch. 1, pp. 1–28; Culmann 1866)*

> [!info] Form diagram and force diagram (reciprocal figures)
> The **form diagram** is a scaled geometric drawing of a structure (in meters or feet) showing member axes alongside external load and reaction lines of action.
>
> The **force diagram** is a scaled vector drawing (in $\text{kN}$ or $\text{lb}$) in which every line segment is parallel to a corresponding bar or force line in the form diagram, and its length equals the force magnitude.
>
> Two diagrams are **reciprocal** (Maxwell 1864; Cremona 1872) when every concurrent node in the form diagram corresponds to a closed polygon in the force diagram, and every closed cell in the form diagram corresponds to a vertex in the force diagram.
>
> *(Maxwell 1870, p. 166; Cremona 1872; Allen & Zalewski, pp. 14–22)*

> [!tip] Quick fact
> In a Cremona force diagram, every line is drawn **parallel** to its corresponding member in the form diagram. In Maxwell's original 1864 formulation, force lines were drawn **perpendicular** (rotated $90^\circ$) to the form lines; Cremona's parallel convention became standard in structural engineering because parallel lines are faster to project directly onto drafting sheets and CAD viewports. *(Cremona 1872; Baker et al. 2013, pp. 2–3)*

### 1.1 Closed force polygons for concurrent systems

When coplanar forces act through a single pin joint, the scalar conditions $\sum F_x = 0$ and $\sum F_y = 0$ are equivalent to a single geometric statement: **the force vectors placed head-to-tail form a closed polygon**. If the polygon fails to close, the vector drawn from the start of the first force to the tip of the last force is the resultant $\mathbf{R}$, and the equal and opposite vector closing the loop is the equilibrant. *(Allen & Zalewski, pp. 8–18)*

Because a planar joint has two independent equilibrium equations, a graphical joint polygon can close uniquely when **at most two member magnitudes are unknown** (their directions are known from the form diagram). That geometric constraint is identical to the two-unknown limit in the algebraic Method of Joints from [[Structural Analysis (Trusses, Frames, and Machines)]].

### 1.2 Bow's interval notation and tension-compression tracing

Labeling each bar individually with two joint letters (such as $F_{AB}$) becomes cluttered when many joint polygons are superimposed. In 1873, Robert H. Bow introduced **interval notation** (space labeling) to link the form diagram and force diagram unambiguously. *(Bow 1873; Allen & Zalewski, pp. 15–19)*

1. **Label exterior spaces with capital letters ($A, B, C, \dots$):** Sweep **clockwise** around the outside of the structure and place one capital letter in each open region between adjacent external loads and support reactions.
2. **Label interior cells with numbers ($1, 2, 3, \dots$):** Place one integer inside each closed triangular panel of the truss.
3. **Name every force by the two regions it separates:** An external load separating regions $A$ and $B$ is force $AB$. An internal bar separating exterior region $A$ and interior cell $1$ is bar $A\text{–}1$.
4. **Mirror labels as vertices in the force diagram:** Each region letter $A$ in the form diagram becomes a vertex $a$ in the force diagram; each interior cell $1$ becomes a vertex $1$. The segment connecting vertices $a$ and $1$ gives the magnitude and direction of bar $A\text{–}1$.

> [!tip] Quick fact
> **Reading tension ($T$) vs. compression ($C$) by clockwise tracing:** Stand at a single joint in the form diagram and sweep **clockwise** around that pin. Read the two region labels across a target bar in clockwise order (for example, $b \to 1$). Then trace from vertex $b$ to vertex $1$ in the force diagram. If the vector $b \to 1$ **pushes toward** the pin in the form diagram, the bar is in **compression ($C$)**; if it **pulls away** from the pin, the bar is in **tension ($T$)**. *(Bow 1873; Allen & Zalewski, pp. 15–19)*

![[gs-01-bows-notation-reciprocity.webp|480]]
*Reciprocal form diagram (left) and force diagram (right) for a wall-mounted bracket under a 15 kN vertical load with Bow's interval notation and clockwise tracing at pin B. Constructed from Example 1 calculations.*

> [!example] Worked Example 1. Graphical and analytical solution of a two-bar wall bracket using Bow's notation
> A pin-connected steel bracket consists of an inclined tie rod $AB$ pinned to a vertical wall at $A(0, 2.4\text{ m})$ and a horizontal strut $CB$ pinned at $C(0, 0)$. The two members meet at joint $B(3.2\text{ m}, 0)$, where a vertical downward load $P = 15\text{ kN}$ is suspended. Use Bow's notation to construct the reciprocal force diagram at joint $B$, determine the magnitude and sense ($T$ or $C$) of each member, and verify analytically. *(Original example following Allen & Zalewski, pp. 14–20)*
>
> **Basis.** Pin-connected concurrent system at joint $B$. Both $AB$ and $CB$ are unloaded between their end pins, so both are axial two-force members. Length of $AB$ is $L_{AB} = \sqrt{3.2^2 + 2.4^2} = 4.0\text{ m}$ (a $3\text{–}4\text{–}5$ slope triangle with $\sin\theta = 0.60$, $\cos\theta = 0.80$).
>
> **Step 1. Assign Bow's notation around joint $B$**
>
> Moving clockwise around pin $B$: place capital $A$ above tie $AB$ and to the right of load $P$; place capital $B$ below strut $CB$ and to the left of load $P$; place number $1$ inside the triangular space enclosed by $AB$, $CB$, and the wall.
>
> **Step 2. Draw the known load vector $a \to b$**
>
> Crossing load $P$ clockwise around joint $B$ moves from space $A$ to space $B$. Draw vertical segment $a \to b$ downward with length $15\text{ kN}$:
>
> $$a = (0,\, 15\text{ kN}), \qquad b = (0,\, 0\text{ kN})$$
>
> **Step 3. Intersect the two unknown member lines to locate vertex $1$**
>
> Strut $CB$ separates spaces $B$ and $1$ and is horizontal, so draw a horizontal line through $b(0, 0)$. Tie $AB$ separates spaces $1$ and $A$ and has slope $-2.4/3.2 = -0.75$, so draw a line of slope $-0.75$ through $a(0, 15\text{ kN})$. Their intersection gives vertex $1$:
>
> $$y_1 = 0, \qquad 0 - 15\text{ kN} = -0.75\,x_1 \implies x_1 = \frac{15\text{ kN}}{0.75} = 20.0\text{ kN}$$
>
> **Step 4. Measure segment lengths and trace sense clockwise around joint $B$**
>
> Segment $b \to 1$ runs horizontally to the right from $(0, 0)$ to $(20.0, 0)$:
>
> $$F_{CB} = 20.0\text{ kN}$$
>
> Because $b \to 1$ points rightward (pushing **toward** pin $B$ along strut $CB$), strut $CB$ is in **compression ($C$)**.
>
> Segment $1 \to a$ runs up-left from $(20.0, 0)$ to $(0, 15.0)$:
>
> $$F_{AB} = \sqrt{(-20.0\text{ kN})^2 + (15.0\text{ kN})^2} = 25.0\text{ kN}$$
>
> Because $1 \to a$ points up-left (pulling **away** from pin $B$ along tie $AB$), tie $AB$ is in **tension ($T$)**.
>
> **Step 5. Analytical check at joint $B$**
>
> $$\sum F_y = 0: \quad F_{AB}(0.60) - 15\text{ kN} = 0 \implies F_{AB} = 25.0\text{ kN (T)}$$
>
> $$\sum F_x = 0: \quad F_{CB} - (25.0\text{ kN})(0.80) = 0 \implies F_{CB} = 20.0\text{ kN (C)}$$
>
> > [!success] Answer
> > $F_{AB} = 25.0\text{ kN (T)}$, $F_{CB} = 20.0\text{ kN (C)}$. Both graphical vertex coordinates and algebraic equilibrium match exactly.

---

## 2. Funicular polygons and graphical support reactions

A closed force polygon checks only $\sum F_x = 0$ and $\sum F_y = 0$. For **non-concurrent forces** (such as vertical loads spaced along a bridge beam), the force polygon collapses onto a single vertical line (the **load line**) and gives no information about moments or where the resultant acts. Karl Culmann resolved this limitation in 1866 by pairing the load line with an arbitrary off-line **pole $O$** to construct the **funicular polygon** (also called the string polygon). *(Culmann 1866; Allen & Zalewski, pp. 20–32)*

> [!info] Funicular polygon (string polygon) and pole distance ($H$)
> A **funicular polygon** is the piecewise-linear geometry formed by a weightless, perfectly flexible cable (Latin *funiculus*, little rope) hanging in pure axial tension under a given system of concentrated loads.
>
> The **pole ($O$)** is a chosen point in the force diagram offset from the load line. The **rays** ($O\text{–}a, O\text{–}b, \dots$) connecting $O$ to each vertex on the load line give the tension vectors of the corresponding funicular string segments.
>
> For vertical loads, the perpendicular horizontal distance from the load line to pole $O$ is the **pole distance ($H$)**, which equals the constant **horizontal thrust** (horizontal tension component) carried by every segment of the funicular cable.
>
> Units: $H$ in $\text{N}$, $\text{kN}$, or $\text{lb}$.
>
> *(Culmann 1866; Allen & Zalewski, pp. 20–32)*

### 2.1 Why the funicular construction works physically

By choosing a pole $O$ in the force diagram, you split each external vertical load $P_i$ (represented by segment $a\text{–}b$ on the load line) into two inclined component rays ($O\text{–}a$ and $O\text{–}b$) that form a closed triangle $Oab$. At the next load $P_{i+1}$ (segment $b\text{–}c$), ray $O\text{–}b$ acts equal and opposite to cancel the shared internal string force; only the outer rays $O\text{–}a$ and $O\text{–}d$ remain unbalanced. Therefore:

1. **Line of action of the resultant $\mathbf{R}$:** Extending the **first string** (parallel to $O\text{–}a$) and the **last string** (parallel to $O\text{–}d$) until they intersect gives a point lying directly on the line of action of the total resultant $\mathbf{R}$. *(Culmann 1866)*
2. **Support reactions via the closing line:** When the loads rest on a simply supported beam between supports $A$ and $B$, the first and last strings meet the vertical support lines at two points. Connecting those two points draws the **closing line**. Drawing a **closing ray** $O\text{–}e$ through pole $O$ parallel to the closing line intersects the load line at point $e$, dividing the total load into the exact support reactions $R_A$ (segment $e\text{–}a$) and $R_B$ (segment $d\text{–}e$). *(Allen & Zalewski, pp. 8–18)*

> [!tip] Quick fact
> **Effect of moving the pole $O$:**
> - Moving pole $O$ **horizontally** away from the load line increases horizontal thrust $H$ and makes the funicular shallower ($y \propto 1/H$).
> - Moving pole $O$ **vertically** parallel to the load line tilts the closing line (shearing the funicular vertically) without changing the vertical distance $z(x)$ between the funicular and the closing line, and without changing $R_A$ or $R_B$.
> - Placing $O$ directly to the **right** of the load line produces a hanging tension cable; placing $O$ to the **left** inverts the shape into a pure-compression arch (Hooke's 1675 hanging-chain principle). *(Allen & Zalewski, pp. 24–52)*

![[gs-02-funicular-reactions.webp|480]]
*Form diagram and funicular polygon (left) paired with the force diagram and pole O at H = 50 kN (right) for a 12 m beam carrying three asymmetric loads. The closing line Oe determines R_A = 40 kN and R_B = 50 kN, while the intersection of strings Oa and Od locates the resultant at x_R = 6.67 m.*

> [!example] Worked Example 2. Graphical resultant and support reactions for an asymmetrically loaded beam
> A simply supported beam of span $L = 12\text{ m}$ (pin at $A$, $x = 0$; roller at $B$, $x = 12\text{ m}$) carries three vertical downward loads: $P_1 = 20\text{ kN}$ at $x = 3\text{ m}$, $P_2 = 40\text{ kN}$ at $x = 6\text{ m}$, and $P_3 = 30\text{ kN}$ at $x = 10\text{ m}$. Using a pole $O$ at horizontal pole distance $H = 50\text{ kN}$ to the right of the load line and vertical elevation $y_O = -30\text{ kN}$, construct the funicular polygon, determine the closing-line reactions $R_A$ and $R_B$, and locate the line of action $x_R$ of the resultant. *(Original example following Culmann 1866 and Allen & Zalewski, Ch. 1)*
>
> **Basis.** Vertical coplanar non-concurrent load system with Bow's exterior spaces $A, B, C, D$ above the beam and $E$ below the beam. Force diagram coordinates place $a = (0, 0)$ with downward loads negative along the vertical load line.
>
> **Step 1. Construct the load line and ray slopes from pole $O(50, -30)\text{ kN}$**
>
> The load-line vertices are $a(0, 0)$, $b(0, -20)$, $c(0, -60)$, and $d(0, -90)\text{ kN}$ (total load $R = 90\text{ kN}$ downward). Each ray $O\text{–}k$ runs from $(50, -30)$ to $(0, y_k)$, giving slope $m_k = (y_k - y_O)/(-H)$:
>
> $$m_{Oa} = \frac{0 - (-30)}{-50} = -0.60, \qquad m_{Ob} = \frac{-20 - (-30)}{-50} = -0.20$$
>
> $$m_{Oc} = \frac{-60 - (-30)}{-50} = +0.60, \qquad m_{Od} = \frac{-90 - (-30)}{-50} = +1.20$$
>
> **Step 2. Trace the funicular polygon starting at $(0, 0)$**
>
> Moving across each interval $\Delta x$ with the parallel ray slope:
>
> $$y(3\text{ m}) = 0 + (-0.60)(3\text{ m}) = -1.80\text{ m}$$
>
> $$y(6\text{ m}) = -1.80\text{ m} + (-0.20)(3\text{ m}) = -2.40\text{ m}$$
>
> $$y(10\text{ m}) = -2.40\text{ m} + (+0.60)(4\text{ m}) = 0.00\text{ m}$$
>
> $$y(12\text{ m}) = 0.00\text{ m} + (+1.20)(2\text{ m}) = +2.40\text{ m}$$
>
> **Step 3. Draw the closing line and project closing ray $O\text{–}e$ to find $R_A$ and $R_B$**
>
> The closing line joins $(0, 0)$ on support line $A$ to $(12\text{ m}, +2.40\text{ m})$ on support line $B$:
>
> $$m_{\text{close}} = \frac{2.40\text{ m} - 0}{12\text{ m} - 0} = +0.20$$
>
> Drawing ray $O\text{–}e$ from $O(50, -30)$ with slope $+0.20$ back to the load line ($x = 0$):
>
> $$y_e = y_O + m_{\text{close}}(-H) = -30\text{ kN} + (0.20)(-50\text{ kN}) = -40.0\text{ kN}$$
>
> Reading the two segments on the load line:
>
> $$R_A = y_a - y_e = 0 - (-40.0\text{ kN}) = 40.0\text{ kN (upward)}$$
>
> $$R_B = y_e - y_d = -40.0\text{ kN} - (-90.0\text{ kN}) = 50.0\text{ kN (upward)}$$
>
> **Step 4. Intersect the first string ($Oa$) and last string ($Od$) to locate $x_R$**
>
> Line $Oa$: $y = -0.60x$. Line $Od$: $y = 2.40 + 1.20(x - 12) = 1.20x - 12.0$. Equating $y$:
>
> $$-0.60x_R = 1.20x_R - 12.0 \implies 1.80x_R = 12.0 \implies x_R = 6.67\text{ m}$$
>
> Analytical check: $\sum M_A = 0 \implies R_B(12) = 20(3) + 40(6) + 30(10) = 600\text{ kN}\cdot\text{m} \implies R_B = 50.0\text{ kN}$, $R_A = 40.0\text{ kN}$, and $x_R = 600/90 = 6.67\text{ m}$.
>
> > [!success] Answer
> > $R_A = 40.0\text{ kN}$ upward, $R_B = 50.0\text{ kN}$ upward, and resultant $R = 90.0\text{ kN}$ downward at $x_R = 6.67\text{ m}$ from support $A$.

---

## 3. Graphical bending moments and funicular arch-cable design

The funicular polygon does more than find external reactions. At every cross-section $x$ along a simply supported span, the vertical height $z(x)$ measured between the funicular polygon and its closing line is **directly proportional to the internal bending moment $M(x)$** of a beam carrying the same loads. *(Culmann 1866; Allen & Zalewski, Ch. 16, pp. 420–438)*

### 3.1 Derivation of Culmann's moment theorem ($M = H \cdot z$)

Consider any vertical cut at distance $x$ from support $A$. On the left segment of the beam, the resultant of all vertical forces to the left of $x$ is the upward reaction $R_A$ minus any downward loads between $0$ and $x$, which equals the vertical shear $V(x)$. In the funicular diagram, that same left-side vertical resultant is balanced by two inclined forces: the closing-line tension along ray $O\text{–}e$ and the active funicular string tension along ray $O\text{–}k$.

Both rays share the exact same horizontal component $H$ (the pole distance). Because the horizontal components are equal and opposite ($+H$ and $-H$) and separated vertically by distance $z(x)$ at section $x$, they form an internal couple of magnitude $H \cdot z(x)$. Taking moments about the beam section at $x$ gives:

$$M(x) = H \cdot z(x)$$

where $M(x)$ is the bending moment at $x$ ($\text{kN}\cdot\text{m}$), $H$ is the pole distance ($\text{kN}$), and $z(x)$ is the vertical ordinate between the funicular polygon and the closing line ($\text{m}$). *(Culmann 1866; Allen & Zalewski, Ch. 16, pp. 420–438)*

> [!info] Culmann's Moment Theorem
> For any planar vertical load system on a simple span, the bending moment $M(x)$ at any section $x$ equals the product of the horizontal pole distance $H$ (force scale) and the vertical depth $z(x)$ of the funicular polygon measured from its closing line (length scale):
>
> $$M(x) = H \cdot z(x)$$
>
> Units: $M(x)$ in $\text{N}\cdot\text{m}$ or $\text{kN}\cdot\text{m}$, $H$ in $\text{N}$ or $\text{kN}$, $z(x)$ in $\text{m}$.
>
> *(Culmann 1866; Allen & Zalewski, Ch. 16, pp. 420–438)*

> [!tip] Quick fact
> **Zero-moment structural design rule:** Because $M(x) = H \cdot z(x)$, shaping a cable or arch centerline to match the bending moment diagram scaled by $1/H$ ($y(x) = M(x)/H$) guarantees that the internal bending moment is **identically zero** at every cross-section under that load case. The entire load is carried by pure axial force. *(Allen & Zalewski, pp. 24–52)*

Verifying Culmann's theorem on Worked Example 2 ($H = 50\text{ kN}$):
- At $x = 3\text{ m}$: $y_{\text{close}} = +0.60\text{ m}$, $y_{\text{fun}} = -1.80\text{ m} \implies z = 2.40\text{ m} \implies M = (50\text{ kN})(2.40\text{ m}) = 120\text{ kN}\cdot\text{m}$.
- At $x = 6\text{ m}$: $y_{\text{close}} = +1.20\text{ m}$, $y_{\text{fun}} = -2.40\text{ m} \implies z_{\max} = 3.60\text{ m} \implies M_{\max} = (50\text{ kN})(3.60\text{ m}) = 180\text{ kN}\cdot\text{m}$.
- At $x = 10\text{ m}$: $y_{\text{close}} = +2.00\text{ m}$, $y_{\text{fun}} = 0.00\text{ m} \implies z = 2.00\text{ m} \implies M = (50\text{ kN})(2.00\text{ m}) = 100\text{ kN}\cdot\text{m}$.

### 3.2 Parabolic funicular arches and cables under uniform load

When a bridge deck transfers a **uniformly distributed load $w$ per unit horizontal length** ($\text{kN/m}$) to a suspension cable or an arch rib across a span $L$, the simply supported bending moment diagram is a parabola with midspan peak $M_{\max} = wL^2 / 8$. Setting the cable sag or arch crown rise equal to $h$ at midspan gives the governing thrust equation directly from $M_{\max} = H \cdot h$:

$$H = \frac{w L^2}{8 h}$$

At either support (springing), the vertical reaction is $V = wL / 2$, so the maximum axial force in the cable or arch occurs at the supports:

$$R_{\max} = \sqrt{H^2 + V^2} = \sqrt{\left(\frac{w L^2}{8 h}\right)^2 + \left(\frac{w L}{2}\right)^2}$$

and the tangent angle $\theta$ at the supports satisfies $\tan\theta = V / H = 4h / L$. *(Allen & Zalewski, pp. 24–52)*

> [!tip] Quick fact
> **Parabola vs. catenary distinction:** A cable or arch carrying a load uniform per **horizontal** meter (like a level bridge deck) has a **parabolic** funicular shape ($y = 4h(x/L)(1 - x/L)$). A cable carrying only its own **self-weight** (uniform per unit **arc length**) hangs in a **catenary** ($y = a \cosh(x/a)$). For shallow rise-to-span ratios ($h/L \le 0.10$), the two curves differ by less than $1\%$, but for deep arches ($h/L > 0.25$) the distinction matters. *(Allen & Zalewski, pp. 8–18)*

![[gs-03-moment-scaling-parabolic-arch.webp|480]]
*(a) Bending moment diagram recovered directly from the Example 2 funicular ordinates via M(x) = H z(x). (b) Horizontal thrust H and springing axial force R_max as functions of the rise-to-span ratio h/L for the 40 m parabolic arch in Example 3.*

> [!example] Worked Example 3. Sizing a parabolic funicular arch bridge and evaluating rise-to-span trade-offs
> A three-hinged parabolic steel arch bridge spans $L = 40\text{ m}$ and carries a uniform horizontal deck load $w = 18\text{ kN/m}$. Compare two architectural profiles: a deep arch with crown rise $h_1 = 8\text{ m}$ ($h/L = 0.20$) and a shallow arch with crown rise $h_2 = 4\text{ m}$ ($h/L = 0.10$). For each profile, find the horizontal thrust $H$, the maximum axial compression $R_{\max}$ at the springings, the springing inclination $\theta$, and the minimum steel cross-sectional area $A_{\min}$ required at an allowable compressive stress $\sigma_{\text{allow}} = 150\text{ MPa}$ (neglecting buckling). *(Original example following Allen & Zalewski, pp. 40–55)*
>
> **Basis.** Parabolic funicular centerline matching $y(x) = M(x)/H$, so internal bending moment is zero everywhere under the uniform load $w$. Vertical support reaction $V = wL/2$ is identical for both profiles.
>
> **Step 1. Vertical support reaction and midspan beam moment**
>
> $$V = \frac{w L}{2} = \frac{(18\text{ kN/m})(40\text{ m})}{2} = 360\text{ kN}$$
>
> $$M_{\max} = \frac{w L^2}{8} = \frac{(18\text{ kN/m})(40\text{ m})^2}{8} = 3600\text{ kN}\cdot\text{m}$$
>
> **Step 2. Deep arch ($h_1 = 8\text{ m}$)**
>
> $$H_1 = \frac{M_{\max}}{h_1} = \frac{3600\text{ kN}\cdot\text{m}}{8\text{ m}} = 450\text{ kN}$$
>
> $$R_{\max, 1} = \sqrt{H_1^2 + V^2} = \sqrt{(450\text{ kN})^2 + (360\text{ kN})^2} = 576.3\text{ kN}$$
>
> $$\theta_1 = \arctan\left(\frac{V}{H_1}\right) = \arctan\left(\frac{360\text{ kN}}{450\text{ kN}}\right) = 38.66^\circ$$
>
> $$A_{\min, 1} = \frac{R_{\max, 1}}{\sigma_{\text{allow}}} = \frac{576{,}280\text{ N}}{150\text{ N/mm}^2} = 3842\text{ mm}^2$$
>
> **Step 3. Shallow arch ($h_2 = 4\text{ m}$)**
>
> $$H_2 = \frac{M_{\max}}{h_2} = \frac{3600\text{ kN}\cdot\text{m}}{4\text{ m}} = 900\text{ kN}$$
>
> $$R_{\max, 2} = \sqrt{H_2^2 + V^2} = \sqrt{(900\text{ kN})^2 + (360\text{ kN})^2} = 969.3\text{ kN}$$
>
> $$\theta_2 = \arctan\left(\frac{360\text{ kN}}{900\text{ kN}}\right) = 21.80^\circ$$
>
> $$A_{\min, 2} = \frac{969{,}330\text{ N}}{150\text{ N/mm}^2} = 6462\text{ mm}^2$$
>
> Halving the arch rise doubles the horizontal abutment thrust ($450\text{ kN} \to 900\text{ kN}$) and raises the required steel area at the springings by $68.2\%$.
>
> > [!success] Answer
> > Deep arch ($h = 8\text{ m}$): $H = 450\text{ kN}$, $R_{\max} = 576.3\text{ kN}$ at $38.66^\circ$, $A_{\min} = 3842\text{ mm}^2$. Shallow arch ($h = 4\text{ m}$): $H = 900\text{ kN}$, $R_{\max} = 969.3\text{ kN}$ at $21.80^\circ$, $A_{\min} = 6462\text{ mm}^2$ ($+68.2\%$).

---

## 4. Maxwell-Cremona force diagrams for planar trusses

In [[Structural Analysis (Trusses, Frames, and Machines)]], the algebraic Method of Joints isolates one pin at a time and writes $\sum F_x = 0$ and $\sum F_y = 0$ separately for each joint. If you draw each joint's closed force polygon separately, every internal bar appears twice (once at each end pin, equal and opposite). Luigi Cremona (1872), building on James Clerk Maxwell's reciprocal theory (1864), showed that all joint polygons of a statically determinate planar truss can be **superimposed into a single unified force diagram** where every internal bar is drawn **exactly once**. *(Cremona 1872; Maxwell 1870, p. 166; Allen & Zalewski, pp. 96–118)*

> [!info] Maxwell-Cremona diagram
> A single composite force diagram for a statically determinate planar truss ($m + r = 2j$) constructed using Bow's notation. The exterior load polygon forms the boundary, and each interior truss cell maps to a single vertex. The scaled length of the segment between any two adjacent region labels equals the axial force in the bar separating those regions.
>
> *(Cremona 1872; Allen & Zalewski, pp. 96–115)*

### 4.1 Step-by-step construction procedure

1. **Check static determinacy:** Confirm $m + r = 2j$ and stable triangular bracing (from [[Structural Analysis (Trusses, Frames, and Machines)]]).
2. **Solve external support reactions:** Use global equilibrium ($\sum M = 0$, $\sum F_y = 0$, $\sum F_x = 0$) or the funicular closing line from Section 2.
3. **Apply Bow's notation:** Label exterior spaces clockwise ($A, B, C, \dots$) around the perimeter between all external loads and reactions; number every interior triangular cell ($1, 2, 3, \dots$).
4. **Plot the closed exterior load polygon:** Draw every external load and reaction head-to-tail in clockwise order. Because the whole truss is in equilibrium, the exterior polygon closes back on its starting vertex $a$.
5. **March joint by joint ($\le 2$ unknowns per joint):** Start at a support or corner joint where only two bars meet. From the two already-plotted vertices on the load polygon, draw lines parallel to the two unknown bars; their intersection locates the first interior vertex ($1$). Proceed to adjacent joints with at most two unknown bars until every interior vertex is plotted.
6. **Check closure and read sense:** The final bar segment drawn between the last two vertices must automatically be parallel to its corresponding bar in the form diagram; any discrepancy exposes a drafting or arithmetic error. Read tension ($T$) vs. compression ($C$) by tracing clockwise around any joint.

> [!tip] Quick fact
> **How zero-force members appear in a Maxwell-Cremona diagram:** When a bar carries zero axial force (such as an unloaded vertical strut at a three-member collinear bottom chord), the two interior vertices on either side of that bar **coincide at the exact same point** in the force diagram so the connecting segment has zero length. *(Allen & Zalewski, pp. 102–112)*

![[gs-04-cremona-truss.webp|480]]
*Form diagram (left) and exact Maxwell-Cremona force diagram (right) for the 12 m, four-panel pitched roof truss in Example 4. Coincident vertices 1, 2, 5, and 6 indicate zero-force verticals BH and DF directly.*

> [!example] Worked Example 4. Maxwell-Cremona reciprocal construction for a four-panel pitched roof truss
> A symmetric planar pitched roof truss spans $L = 12\text{ m}$ with a ridge height of $3.0\text{ m}$ at midspan ($26.57^\circ$ roof pitch, slope $1{:}2$). Joints lie at $A(0,0)$, $B(3, 1.5)$, $C(6, 3.0)$, $D(9, 1.5)$, $E(12, 0)$ along the top rafters, and $H(3,0)$, $G(6,0)$, $F(9,0)$ along the horizontal bottom chord. Web members are verticals $BH, CG, DF$ and diagonals $BG, DG$. Three vertical loads of $10\text{ kN}$ act downward at $B$, $C$, and $D$, supported by a pin at $A$ and a roller at $E$. Construct the Maxwell-Cremona force diagram and determine the magnitude and sense ($T$ or $C$) of every member. *(Original example following Cremona 1872 and Allen & Zalewski, pp. 98–114)*
>
> **Basis.** Count: $j = 8$, $m = 13$, $r = 3 \implies m + r = 16 = 2j$ (statically determinate). By symmetry, $R_A = R_E = 15.0\text{ kN}$ upward and $A_x = 0$. Exterior Bow's spaces clockwise: $A$ (left of $B$), $B$ (between $B$ and $C$), $C$ (between $C$ and $D$), $D$ (right of $D$), $E$ (below bottom chord). Interior cells left to right: $1$ ($ABH$), $2$ ($BHG$), $3$ ($BCG$), $4$ ($CDG$), $5$ ($DGF$), $6$ ($DEF$).
>
> **Step 1. Plot the vertical load line**
>
> Moving clockwise around the exterior: $a \to b$ ($10\text{ kN}$ down), $b \to c$ ($10\text{ kN}$ down), $c \to d$ ($10\text{ kN}$ down), $d \to e$ ($R_E = 15\text{ kN}$ up), $e \to a$ ($R_A = 15\text{ kN}$ up). Placing $d = (0, 0)$ gives:
>
> $$a = (0, 30), \quad b = (0, 20), \quad c = (0, 10), \quad d = (0, 0), \quad e = (0, 15)\text{ kN}$$
>
> **Step 2. Joint $A$ (locating vertex $1$)**
>
> Clockwise around $A$: $E \to A$ ($R_A$), $A \to 1$ (rafter $AB$, slope $+0.5$), $1 \to E$ (chord $AH$, horizontal). Intersecting the slope-$+0.5$ line from $a(0, 30)$ with the horizontal line $y = 15$ from $e(0, 15)$:
>
> $$15 - 30 = 0.5(x_1 - 0) \implies x_1 = -30.0\text{ kN}, \quad y_1 = 15.0\text{ kN}$$
>
> Vector $a \to 1 = (-30, -15)\text{ kN}$ points down-left (pushing into $A$):
>
> $$F_{AB} = \sqrt{(-30.0)^2 + (-15.0)^2} = 33.54\text{ kN (C)}$$
>
> Vector $1 \to e = (+30, 0)\text{ kN}$ points right (pulling away from $A$):
>
> $$F_{AH} = 30.0\text{ kN (T)}$$
>
> **Step 3. Joint $H$ (locating vertex $2$)**
>
> Joint $H$ is an unloaded three-member joint with collinear horizontal chords $AH$ and $HG$. By Zero-Force Rule 2 (from [[Structural Analysis (Trusses, Frames, and Machines)]]), $F_{BH} = 0$, so vertex $2$ coincides with vertex $1$:
>
> $$\text{vertex } 2 = (-30.0,\, 15.0)\text{ kN} \implies F_{BH} = 0, \quad F_{HG} = 30.0\text{ kN (T)}$$
>
> **Step 4. Joint $B$ (locating vertex $3$)**
>
> Clockwise around $B$: $A \to B$ ($10\text{ kN}$ down), $B \to 3$ (rafter $BC$, slope $+0.5$), $3 \to 2$ (diagonal $BG$, slope $-0.5$). Intersecting $y - 20 = 0.5x$ (from $b$) with $y - 15 = -0.5(x + 30)$ (from vertex $2$):
>
> $$0.5x_3 + 20 = -0.5x_3 \implies x_3 = -20.0\text{ kN}, \quad y_3 = 10.0\text{ kN}$$
>
> Vector $b \to 3 = (-20, -10)\text{ kN}$ pushes down-left into $B$:
>
> $$F_{BC} = \sqrt{(-20.0)^2 + (-10.0)^2} = 22.36\text{ kN (C)}$$
>
> Vector $3 \to 2 = (-10, +5)\text{ kN}$ pushes up-left into $B$:
>
> $$F_{BG} = \sqrt{(-10.0)^2 + (5.0)^2} = 11.18\text{ kN (C)}$$
>
> **Step 5. Joint $C$ (locating vertex $4$) and right-half symmetry**
>
> Clockwise around $C$: $B \to C$ ($10\text{ kN}$ down), $C \to 4$ (rafter $CD$, slope $-0.5$), $4 \to 3$ (vertical $CG$, vertical line $x = -20$). Intersecting $y - 10 = -0.5x$ (from $c$) with $x = -20$:
>
> $$x_4 = -20.0\text{ kN}, \quad y_4 = 10 - 0.5(-20.0) = 20.0\text{ kN}$$
>
> Vector $4 \to 3 = (0, -10)\text{ kN}$ pulls downward away from apex $C$:
>
> $$F_{CG} = 10.0\text{ kN (T)}$$
>
> By symmetry, vertices $5$ and $6$ coincide with $(-30.0, 15.0)\text{ kN}$. That symmetry yields $F_{CD} = 22.36\text{ kN (C)}$, $F_{DE} = 33.54\text{ kN (C)}$, $F_{DG} = 11.18\text{ kN (C)}$, $F_{DF} = 0$, and $F_{GF} = F_{FE} = 30.0\text{ kN (T)}$.
>
> > [!success] Answer
> > Top rafters: $F_{AB} = F_{DE} = 33.54\text{ kN (C)}$, $F_{BC} = F_{CD} = 22.36\text{ kN (C)}$. Bottom chord: $F_{AH} = F_{HG} = F_{GF} = F_{FE} = 30.0\text{ kN (T)}$. Webs: $F_{BG} = F_{DG} = 11.18\text{ kN (C)}$, $F_{CG} = 10.0\text{ kN (T)}$, and zero-force verticals $F_{BH} = F_{DF} = 0$.

---

## 5. Form-finding, masonry thrust lines and Maxwell's load path theorem

Graphic statics also works in reverse: instead of fixing a geometry and solving for forces, you edit the force diagram directly to shape an efficient structure. *(Allen & Zalewski, Ch. 10, pp. 254–280; Baker et al. 2013, pp. 3–6)*

### 5.1 Constant-force trusses by circular-arc form-finding

In a parallel-chord truss (flat top and bottom chords), the chord force grows toward midspan in proportion to the bending moment $M(x)/d$, while the diagonal web bars carry the entire vertical shear $V(x)$. If instead you lay out the force diagram so that the chord force vertices lie on a **circular arc centered on the pole**, every top-chord panel carries the **same axial force magnitude**, and the truss automatically curves into a **funicular (parabolic or lenticular) profile**. Under the design load case, the curved chord absorbs the vertical shear through its own slope, driving all diagonal web forces to zero (diagonals are then sized only for asymmetric live or wind loads). *(Allen & Zalewski, pp. 256–272)*

### 5.2 Masonry arches and Heyman's Safe Theorem

Unreinforced stone and brick masonry has high compressive strength but negligible tensile strength across mortar joints. In 1966 (summarized in *The Stone Skeleton*, 1995), Jacques Heyman established plastic limit analysis for masonry arches under three idealizations: (1) masonry has zero tensile strength, (2) stone has effectively infinite compressive strength at ordinary gravity stresses, and (3) sliding between voussoirs cannot occur. *(Heyman 1995, pp. 12–28)*

> [!info] Heyman's Safe Theorem (Lower-Bound Theorem of Limit Analysis)
> A masonry arch is **guaranteed safe against collapse** if at least **one** funicular thrust line in equilibrium with the applied loads can be drawn **completely inside the geometric thickness** of the masonry arch ring.
>
> If the thrust line also stays inside the **middle third** (central kern, $\pm t/6$ from the centerline) of a rectangular voussoir cross-section, compressive stress remains positive across the entire joint and no mortar crack opens.
>
> *(Heyman 1995, pp. 15–22; Allen & Zalewski, Ch. 8, pp. 198–218)*

Because a masonry arch is statically indeterminate (typically 3 degrees of indeterminacy), infinitely many equilibrium thrust lines exist between two physical limits:
- **Minimum horizontal thrust ($H_{\min}$)** corresponds to the deepest admissible thrust line, which touches the extrados (outer curve) at the crown and the intrados (inner curve) at the haunches.
- **Maximum horizontal thrust ($H_{\max}$)** corresponds to the shallowest admissible thrust line, which touches the intrados at the crown and the extrados at the haunches.

As long as $H_{\min} \le H_{\max}$ (meaning at least one thrust line fits inside the ring), the arch stands; collapse requires a four-hinge mechanism where the thrust line alternately touches extrados and intrados four times. *(Heyman 1995, pp. 12–28)*

### 5.3 Maxwell's Load Path Theorem and minimum-volume structures

In 1870, James Clerk Maxwell proved a conservation law linking every member's internal force $F$ and length $L$ directly to the external loads $\mathbf{P}_k$ and their position vectors $\mathbf{r}_k$. Defining the **load path** of a bar as the product $|F| L$ ($\text{kN}\cdot\text{m}$):

$$\sum_{i \in T} F_i L_i - \sum_{j \in C} |F_j| L_j = \sum_{k} \mathbf{P}_k \cdot \mathbf{r}_k = C_{\text{ext}}$$

where $C_{\text{ext}}$ depends **only on the external forces and their application points**, never on the internal truss layout. *(Maxwell 1870, p. 175; Baker et al. 2013, pp. 4–5)*

> [!tip] Quick fact
> **Double weight penalty in truss design:** Because $\sum T_i L_i - \sum C_j L_j = C_{\text{ext}}$ is fixed for a given load and support layout, any geometric change that increases the tension load path by $\Delta$ must also increase the compression load path by $\Delta$. The total load path $\sum |F| L$ therefore rises by $2\Delta$. For a fully stressed structure with allowable stresses $\sigma_T$ and $\sigma_C$, the minimum material volume is:
>
> $$V_{\min} = \frac{1}{\sigma_T}\sum_{i \in T} F_i L_i + \frac{1}{\sigma_C}\sum_{j \in C} |F_j| L_j$$
>
> Minimizing structural weight therefore reduces to minimizing either $\sum T_i L_i$ or $\sum C_j L_j$ alone (the basis of **Michell minimum-weight trusses**). *(Maxwell 1870, p. 175; Baker et al. 2013, pp. 4–5)*

### 5.4 Modern 3D graphic statics (polyhedral reciprocal diagrams)

In three dimensions, planar edge-to-edge force polygons no longer suffice for spatial trusses and compression shells. Building on William Rankine's 1864 observation, modern computational graphic statics (notably **Thrust Network Analysis** by Block and Ochsendorf, 2007) replaces 2D force segments with **closed 3D polyhedra**: each node in a 3D spatial structure maps to a closed polyhedral cell whose **face areas** equal the axial forces in the bars meeting at that node, and whose **face normals** are parallel to the bar axes. This framework supports interactive form-finding of doubly curved masonry vaults and spatial timber gridshells. *(Block & Ochsendorf 2007, pp. 167–176)*

![[gs-05-thrust-line-and-constant-force.webp|480]]
*(a) Masonry voussoir arch ring with its middle-third kern and an admissible parabolic thrust line satisfying Heyman's Safe Theorem. (b) Maxwell load path comparison from Example 5 showing identical tension-compression balance (C_ext = 0) with a 52.9% material reduction at 45°.*

> [!example] Worked Example 5. Applying Maxwell's Load Path Theorem to compare two truss depths
> A central vertical load $P = 60\text{ kN}$ hangs at the midpoint $M(4\text{ m}, 0)$ of an $8\text{ m}$ span supported by a pin at $A(0, 0)$ and a roller at $B(8\text{ m}, 0)$. Compare two symmetric triangular king-post trusses carrying this load: **Design A** (shallow height $h_A = 1.0\text{ m}$) and **Design B** ($45^\circ$ height $h_B = 4.0\text{ m}$). Each truss consists of two top rafters $AC, BC$, a horizontal bottom tie $AM\text{–}MB$, and a central vertical hanger $CM$ carrying the load up to apex $C(4\text{ m}, h)$. Verify Maxwell's Load Path Theorem for both designs and compare their minimum steel volumes at $\sigma_T = \sigma_C = 150\text{ MPa}$. *(Original example following Maxwell 1870, p. 175, and Baker et al. 2013, p. 4)*
>
> **Basis.** Pin-jointed trusses with reactions $R_A = R_B = 30\text{ kN}$ upward at $y = 0$ and load $P = 60\text{ kN}$ downward at $y = 0$.
>
> **Step 1. Compute the external load-path invariant $C_{\text{ext}} = \sum \mathbf{P}_k \cdot \mathbf{r}_k$**
>
> Choosing the origin at $A(0, 0)$, all three external forces are purely vertical ($P_x = 0$) and act at $y = 0$:
>
> $$C_{\text{ext}} = (0)(0) + (30)(0) + (0)(4) + (-60)(0) + (0)(8) + (30)(0) = 0\text{ kN}\cdot\text{m}$$
>
> Maxwell's theorem therefore predicts $\sum T_i L_i = \sum C_j L_j$ for **every** possible truss geometry spanning $A$ to $B$ with load at $M$.
>
> **Step 2. Design A ($h_A = 1.0\text{ m}$)**
>
> Rafter length: $L_{AC} = \sqrt{4.0^2 + 1.0^2} = 4.123\text{ m}$.
>
> Vertical hanger at $M$: $T_{CM} = 60.0\text{ kN (T)}$, length $1.0\text{ m}$.
>
> Apex $C$ vertical equilibrium: $2 C_{AC} (1.0 / 4.123) = 60.0\text{ kN} \implies C_{AC} = C_{BC} = 123.69\text{ kN (C)}$.
>
> Joint $A$ horizontal equilibrium: $T_{AM} = T_{MB} = (123.69\text{ kN})(4.0 / 4.123) = 120.0\text{ kN (T)}$, total tie length $8.0\text{ m}$.
>
> Load paths:
>
> $$\sum T_i L_i = (60.0\text{ kN})(1.0\text{ m}) + (120.0\text{ kN})(8.0\text{ m}) = 60 + 960 = 1020\text{ kN}\cdot\text{m}$$
>
> $$\sum C_j L_j = 2(123.69\text{ kN})(4.1231\text{ m}) = 1020\text{ kN}\cdot\text{m}$$
>
> Difference: $1020 - 1020 = 0 = C_{\text{ext}}$. Total load path: $2040\text{ kN}\cdot\text{m}$.
>
> $$V_A = \frac{2040\text{ kN}\cdot\text{m}}{150{,}000\text{ kN/m}^2} = 0.01360\text{ m}^3 = 13{,}600\text{ cm}^3$$
>
> **Step 3. Design B ($h_B = 4.0\text{ m}$)**
>
> Rafter length: $L_{AC} = \sqrt{4.0^2 + 4.0^2} = 5.657\text{ m}$.
>
> Vertical hanger: $T_{CM} = 60.0\text{ kN (T)}$, length $4.0\text{ m}$.
>
> Rafters: $C_{AC} = C_{BC} = (30.0\text{ kN})(5.657 / 4.0) = 42.43\text{ kN (C)}$.
>
> Bottom tie: $T_{AM} = T_{MB} = (30.0\text{ kN})(4.0 / 4.0) = 30.0\text{ kN (T)}$, total length $8.0\text{ m}$.
>
> Load paths:
>
> $$\sum T_i L_i = (60.0\text{ kN})(4.0\text{ m}) + (30.0\text{ kN})(8.0\text{ m}) = 240 + 240 = 480\text{ kN}\cdot\text{m}$$
>
> $$\sum C_j L_j = 2(42.426\text{ kN})(5.6569\text{ m}) = 480\text{ kN}\cdot\text{m}$$
>
> Difference: $480 - 480 = 0 = C_{\text{ext}}$. Total load path: $960\text{ kN}\cdot\text{m}$.
>
> $$V_B = \frac{960\text{ kN}\cdot\text{m}}{150{,}000\text{ kN/m}^2} = 0.00640\text{ m}^3 = 6{,}400\text{ cm}^3$$
>
> > [!success] Answer
> > Both designs satisfy Maxwell's identity ($\sum TL - \sum CL = 0$). Raising the truss from $h = 1\text{ m}$ to the optimal $45^\circ$ height $h = 4\text{ m}$ cuts total load path from $2040\text{ kN}\cdot\text{m}$ to $960\text{ kN}\cdot\text{m}$ and reduces minimum steel volume by **$52.9\%$** ($13{,}600\text{ cm}^3 \to 6{,}400\text{ cm}^3$).

---

## 6. Self-checks

> [!question]- 1. In Bow's notation, you sweep clockwise around pin $J$ and cross bar $B\text{–}3$ moving from region $B$ into region $3$. In the force diagram, the directed segment from vertex $b$ to vertex $3$ points **away** from pin $J$ along the axis of bar $B\text{–}3$. Is bar $B\text{–}3$ in tension or compression?
> > [!success]- Answer
> > **Tension ($T$).** Tracing clockwise around a joint gives the direction of the force exerted by the member **on the pin**. A force pulling away from the pin indicates tension; a force pushing toward the pin indicates compression.

> [!question]- 2. A funicular polygon is drawn for a simply supported beam using horizontal pole distance $H = 40\text{ kN}$. The maximum vertical ordinate between the funicular and the closing line is $z_{\max} = 1.80\text{ m}$. What is the maximum bending moment $M_{\max}$ in the beam, and what happens to $z_{\max}$ if the pole distance is doubled to $H = 80\text{ kN}$?
> > [!success]- Answer
> > By Culmann's Moment Theorem, $M_{\max} = H \cdot z_{\max} = (40\text{ kN})(1.80\text{ m}) = \mathbf{72.0\text{ kN}\cdot\text{m}}$. Doubling the pole distance to $80\text{ kN}$ halves the vertical ordinate to $z_{\max} = 72.0 / 80 = \mathbf{0.90\text{ m}}$, while $M_{\max}$ stays unchanged.

> [!question]- 3. A parabolic suspension cable spans $L = 60\text{ m}$ with midspan sag $h = 5\text{ m}$ and carries a uniform horizontal deck load $w = 12\text{ kN/m}$. Find the horizontal tension $H$ and the maximum cable tension $T_{\max}$ at the towers.
> > [!success]- Answer
> > $H = \dfrac{w L^2}{8h} = \dfrac{(12)(60)^2}{8(5)} = \mathbf{1080\text{ kN}}$. Vertical reaction $V = \dfrac{wL}{2} = \dfrac{(12)(60)}{2} = 360\text{ kN}$. Maximum tension at the towers: $T_{\max} = \sqrt{1080^2 + 360^2} = \mathbf{1138.4\text{ kN}}$.

> [!question]- 4. While constructing a Maxwell-Cremona diagram for a roof truss, you find that interior vertices $2$ and $3$ land on the exact same coordinates. What does this tell you about the member separating cells $2$ and $3$?
> > [!success]- Answer
> > The member separating cells $2$ and $3$ is a **zero-force member** under the current loading case, because the segment length between vertices $2$ and $3$ is zero.

> [!question]- 5. According to Heyman's Safe Theorem, does an unreinforced masonry arch collapse the instant its thrust line moves outside the middle-third kern?
> > [!success]- Answer
> > **No.** Moving outside the middle third opens a hairline crack on the tension face of the mortar joint (forming a hinge), but the arch remains **stable** as long as an equilibrium thrust line fits completely inside the full masonry thickness without forming a four-hinge collapse mechanism.

> [!question]- 6. A vertical downward load $P = 40\text{ kN}$ is applied at $(0, 2.0\text{ m})$ above a horizontal support line ($y = 0$) where supports sit at $A(-3\text{ m}, 0)$ and $B(+3\text{ m}, 0)$. Using Maxwell's Load Path Theorem, find $\sum T_i L_i - \sum C_j L_j$ for any planar truss supporting this load without solving any bar forces.
> > [!success]- Answer
> > With the origin at $(0, 0)$, the vertical support reactions at $y = 0$ contribute zero to $\sum \mathbf{P}_k \cdot \mathbf{r}_k$. The downward load $\mathbf{P} = (0, -40\text{ kN})$ at $\mathbf{r} = (0, 2.0\text{ m})$ gives $\sum T_i L_i - \sum C_j L_j = \mathbf{P} \cdot \mathbf{r} = (-40\text{ kN})(2.0\text{ m}) = \mathbf{-80.0\text{ kN}\cdot\text{m}}$, so total compression load path exceeds total tension load path by $80.0\text{ kN}\cdot\text{m}$ for every truss geometry.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Funicular polygon moment and reaction scaling

**Spot it.** Questions giving a funicular (string) polygon, pole distance $H$, vertical ordinate $z$, or asking for the resultant line of action and bending moment of parallel loads.

**3-Minute Steps.**
1. Compute the total load $R = \sum P_i$ and locate the resultant line of action via $x_R = (\sum P_i x_i) / R$ (the exact intersection of the first and last funicular strings).
2. Convert any vertical ordinate $z(x)$ between the funicular and the closing line directly to bending moment with $M(x) = H \cdot z(x)$.
3. If the pole distance changes from $H_1$ to $H_2$, scale ordinates inversely: $z_2 = z_1 (H_1 / H_2)$.

**Traps & conventions.** Measuring $z(x)$ from the horizontal $x$-axis instead of from the tilted **closing line**; mixing force-scale units ($\text{kN}$) with length-scale units ($\text{m}$ or $\text{mm}$).

**Sanity check.** At both simple supports ($x = 0$ and $x = L$), the funicular meets the closing line, so $z = 0$ and $M = 0$.

### Pattern 2: Parabolic arch and suspension cable thrust

**Spot it.** A uniform load $w$ ($\text{kN/m}$ or $\text{lb/ft}$) on a parabolic cable or three-hinged arch of span $L$ and sag/rise $h$, asking for horizontal thrust $H$, maximum axial force, or support slope angle.

**3-Minute Steps.**
1. Compute vertical reaction $V = wL / 2$ and midspan moment $M_{\max} = wL^2 / 8$.
2. Compute horizontal thrust $H = M_{\max} / h = wL^2 / (8h)$.
3. Compute maximum axial force at the supports: $R_{\max} = \sqrt{H^2 + V^2}$, and support angle $\theta = \arctan(4h / L)$.

**Traps & conventions.** Using $H = wL^2 / (8h)$ for a **single point load** $P$ at midspan instead of $H = PL / (4h)$; forgetting that the maximum tension or compression occurs at the **supports**, not at midspan (where axial force equals $H$ alone).

**Sanity check.** $R_{\max}$ must always exceed both $H$ and $V$, and for shallow profiles ($h/L < 0.15$), $H$ dominates $V$.

### Pattern 3: Maxwell-Cremona truss triage and load path check

**Spot it.** Problems asking for tension vs. compression from a Bow's-notation force diagram, or comparing structural weight/efficiency of two trusses under identical loads.

**3-Minute Steps.**
1. For Bow's sense: sweep **clockwise** around the joint in the form diagram, read the two region labels across the bar, and trace that directed vector in the force diagram (toward joint = $C$, away from joint = $T$).
2. For load path checks: compute $C_{\text{ext}} = \sum \mathbf{P}_k \cdot \mathbf{r}_k$ once, then verify $\sum T L - \sum C L = C_{\text{ext}}$.
3. Estimate minimum material volume at equal allowable stress $\sigma$: $V_{\min} = (\sum |F| L) / \sigma$.

**Traps & conventions.** Reversing the sweep direction (counterclockwise instead of clockwise) flips every $T$ and $C$; dropping the sign of $\mathbf{P}_k \cdot \mathbf{r}_k$ when a downward load acts above the support line.

**Sanity check.** For vertical loads applied on the same horizontal line as the supports ($y = 0$), $\sum T L$ must equal $\sum C L$ identically.

---

## Appendix A. Formula sheet

| Quantity / Rule | Relation | Meaning and units |
|---|---|---|
| Planar truss determinacy | $m + r = 2j$ | $m$ members, $r$ reactions, $j$ joints |
| Culmann's Moment Theorem | $M(x) = H \cdot z(x)$ | Bending moment ($\text{kN}\cdot\text{m}$), pole distance $H$ ($\text{kN}$), ordinate $z$ ($\text{m}$) |
| Parabolic cable / arch thrust | $H = \dfrac{w L^2}{8 h}$ | Uniform horizontal load $w$ ($\text{kN/m}$), span $L$ ($\text{m}$), rise/sag $h$ ($\text{m}$) |
| Point-load funicular thrust (midspan $P$) | $H = \dfrac{P L}{4 h}$ | Central point load $P$ ($\text{kN}$), span $L$ ($\text{m}$), rise/sag $h$ ($\text{m}$) |
| Support vertical reaction (uniform $w$) | $V = \dfrac{w L}{2}$ | Vertical reaction at each symmetric support ($\text{kN}$) |
| Maximum axial force at supports | $R_{\max} = \sqrt{H^2 + V^2}$ | Peak tension (cable) or compression (arch) at supports ($\text{kN}$) |
| Support tangent angle (parabola) | $\tan\theta = \dfrac{V}{H} = \dfrac{4 h}{L}$ | Slope of parabolic cable/arch at springing |
| Masonry middle-third kern | $|e| \le \dfrac{t}{6}$ | Max eccentricity $e$ from centerline for zero tension across thickness $t$ |
| Maxwell's Load Path Theorem | $\sum T_i L_i - \sum C_j L_j = \sum \mathbf{P}_k \cdot \mathbf{r}_k$ | Load path balance ($\text{kN}\cdot\text{m}$); independent of internal geometry |
| Minimum material volume | $V_{\min} = \dfrac{\sum T_i L_i}{\sigma_T} + \dfrac{\sum C_j L_j}{\sigma_C}$ | Fully stressed truss volume ($\text{m}^3$); $\sigma$ in $\text{kN/m}^2$ |

---

## Appendix B. Board traps

1. **Measuring $z(x)$ from the horizontal axis instead of the closing line:** When pole $O$ is not aligned with the reaction split point $e$, the closing line tilts. Only the vertical distance between the funicular and the **closing line** scales to $M(x)$.
2. **Sweeping counterclockwise around a joint in Bow's notation:** If exterior spaces were labeled clockwise, a counterclockwise sweep around a joint reverses every tension and compression call.
3. **Confusing the load line with a closed polygon:** For non-concurrent parallel forces, the load line closes back on itself along a single vertical line, which checks $\sum F_y = 0$ but does **not** check $\sum M = 0$ until the funicular closing line is drawn.
4. **Assuming maximum cable tension occurs at midspan:** At midspan the slope is zero, so axial force equals $H$ alone (the **minimum** force in the cable). Maximum tension $T_{\max} = \sqrt{H^2 + V^2}$ always occurs at the supports.
5. **Using $H = wL^2 / (8h)$ for a central point load:** A single central load $P$ produces $M_{\max} = PL / 4$, so $H = PL / (4h)$, not $PL / (8h)$.
6. **Confusing parabolic and catenary funiculars:** A level bridge deck (uniform load per horizontal meter) produces a parabola; a bare hanging cable under its own weight (uniform per arc length) produces a catenary.
7. **Treating middle-third violation as immediate arch collapse:** Leaving the middle third opens a tension crack in unreinforced masonry, but Heyman's Safe Theorem guarantees stability as long as an admissible thrust line remains inside the full ring thickness.
8. **Starting a Maxwell-Cremona diagram at a 3-unknown joint:** Just like algebraic Method of Joints, every graphical joint step requires at most two unknown bar magnitudes so two lines can intersect at a unique vertex.
9. **Forgetting to include external reactions in $\sum \mathbf{P}_k \cdot \mathbf{r}_k$:** Maxwell's Load Path Theorem requires all external forces (both applied loads **and** support reactions) in equilibrium; omitting a support reaction at a non-zero coordinate corrupts $C_{\text{ext}}$.
10. **Neglecting buckling when interpreting $V_{\min}$:** Maxwell's volume formula $V_{\min} = \sum |F| L / \sigma$ assumes constant allowable stress $\sigma_C$; in real steel trusses, long slender compression bars require larger cross-sections to prevent Euler buckling.

---

## Appendix C. Source index

**Authoritative engineering references (optional enrichment topic)**

| Reference | Scope and contribution | Section in this pack |
|---|---|---|
| Allen & Zalewski, *Form and Forces* (Wiley, 2010), Ch. 1–2, 4, 8, 10, 16 | Funicular polygons, Bow's notation, Cremona trusses, masonry arches, constant-force trusses, graphical bending moments | 1–5, Examples 1–4 |
| Culmann, *Die graphische Statik* (Zurich, 1866) | Original formulation of the string (funicular) polygon, pole distance $H$, closing line, and graphical moment theorem $M = Hz$ | 2, 3, Example 2 |
| Maxwell (1864, 1870) | Reciprocal form-force figures and Maxwell's Load Path Theorem ($\sum TL - \sum CL = \sum \mathbf{P}\cdot\mathbf{r}$) | 1, 4, 5.3, Example 5 |
| Cremona (1872); Bow (1873) | Parallel-edge reciprocal truss diagrams and clockwise interval notation | 1.2, 4, Examples 1, 4 |
| Heyman, *The Stone Skeleton* (Cambridge, 1995) | Plastic limit analysis of masonry arches, Safe Theorem, middle-third kern, $H_{\min}$ and $H_{\max}$ | 5.2 |
| Baker et al. (SMO, 2013); Block & Ochsendorf (J. IASS, 2007) | Discrete Michell frames via reciprocal diagrams; 3D polyhedral Thrust Network Analysis | 5.3, 5.4 |

**Generated figures (`Images/`)**

| Figure file | Content and basis | Section |
|---|---|---|
| `gs-01-bows-notation-reciprocity.webp` | Wall bracket form diagram with Bow's spaces and closed force triangle at pin $B$ (Example 1) | 1.2 |
| `gs-02-funicular-reactions.webp` | 12 m beam funicular polygon with closing line and pole-$O$ force diagram (Example 2) | 2.1 |
| `gs-03-moment-scaling-parabolic-arch.webp` | Bending moment scaling $M(x) = Hz(x)$ and parabolic arch thrust vs. rise-to-span ratio $h/L$ (Examples 2–3) | 3.2 |
| `gs-04-cremona-truss.webp` | 4-panel pitched roof truss form diagram and exact Maxwell-Cremona force diagram with coincident zero-force vertices (Example 4) | 4.1 |
| `gs-05-thrust-line-and-constant-force.webp` | Masonry voussoir arch with middle-third kern and admissible thrust line; Example 5 Maxwell load path comparison | 5.4 |
