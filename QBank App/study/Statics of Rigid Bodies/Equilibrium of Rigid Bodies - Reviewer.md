---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Statics: force systems & equilibrium"
drill: stat-equilibrium-of-rigid-bodies
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - reviewer
  - equilibrium
---

# Equilibrium of Rigid Bodies - Reviewer

> [!abstract] What this lesson asks for
> - Identify 2D and 3D support reactions (cables, rollers, pins, fixed supports, ball-and-socket joints, aligned bearings).
> - Solve 2D beams, distributed loads, fulcrum beams, levers, and rollers over steps.
> - Apply two-force collinearity and three-force concurrency.
> - Solve 3D equilibrium using scalar axis moments or cross products.
> - Classify support arrangements as determinate, indeterminate, partial, or improper.

Full treatment and derivations: [[Equilibrium of Rigid Bodies]].

## 1. Terms

- **Static equilibrium:** Resultant external force and moment about any point equal zero, giving zero linear and angular acceleration.
- **Free-body diagram (FBD):** Isolated sketch showing external loads, weight at $G$, support reactions, axes, and dimensions.
- **Internal forces:** Equal, opposite, collinear pairs between connected parts; they cancel on a whole-body FBD.
- **Support reaction rule:** Prevented translation produces a force; prevented rotation produces a couple moment.
- **Two-force member:** Weightless body loaded at two points only, with no couples; forces are equal, opposite, and collinear along the straight pin-to-pin chord, even if bent.
- **Three-force member:** Body under exactly three non-zero forces with no couples; lines of action are concurrent at one point or parallel.
- **Statically determinate:** Properly constrained with $r = n_{\text{eq}}$ ($3$ in 2D, $6$ in 3D).
- **Statically indeterminate:** Redundant supports with $r > n_{\text{eq}}$; requires deformation compatibility to solve.
- **Partially constrained:** Missing constraints with $r < n_{\text{eq}}$, leaving at least one degree of freedom free.
- **Improperly constrained:** Unstable despite $r \ge n_{\text{eq}}$ because reactions are concurrent (2D), intersect one axis (3D), or are parallel.

| 2D Support | Unknowns | Reactions |
| :---- | :---- | :---- |
| Cable or weightless link | 1 | Tension or pin-to-pin axial force |
| Roller, rocker, smooth surface, pin in slot, pinned collar | 1 | Normal to surface, slot, or rod |
| Smooth pin or hinge | 2 | $F_x, F_y$ |
| Fixed collar on smooth rod | 2 | $F \perp \text{rod}$ and $M$ |
| Fixed support | 3 | $F_x, F_y, M$ |

![[stat-3-01.png|420]]
*Common 2D support idealizations and beam FBD from Hibbeler Example 5.5.*

| 3D Support | Unknowns | Notes |
| :---- | :---- | :---- |
| Cable, smooth surface, roller | 1 | Along cable or normal to surface |
| Ball-and-socket | 3 | $F_x, F_y, F_z$ |
| Journal bearing | 4 | $F_x, F_z, M_x, M_z$; omit moments if aligned |
| Square-shaft journal bearing | 5 | Adds $M_y$; omit $M_x, M_z$ if aligned |
| Thrust bearing, pin, or hinge | 5 | $F_x, F_y, F_z, M_x, M_z$; omit moments if aligned |
| Fixed support | 6 | All three forces and three moments |

![[stat-3-05.png|420]]
*2D support classifications: determinate, indeterminate, improper concurrent, improper parallel.*

## 2. Formulas

**Equilibrium equations** Force in $\text{N}$ ($\text{lb}$); moment in $\text{N}\cdot\text{m}$ ($\text{lb}\cdot\text{ft}$).

$$\sum\mathbf{F}=\mathbf{0}, \qquad \sum\mathbf{M}_O=\mathbf{0}$$

- **2D standard:** $\sum F_x=0$, $\sum F_y=0$, $\sum M_O=0$.
- **2D alternative 1:** $\sum F_x=0$, $\sum M_A=0$, $\sum M_B=0$ ($AB$ not parallel to $y$).
- **2D alternative 2:** $\sum M_A=0$, $\sum M_B=0$, $\sum M_C=0$ ($A,B,C$ non-collinear).
- **Board balance form:** $F_R=F_L$, $F_U=F_D$, $F_1=F_2$, $M_A=M_B$.
- **3D scalar:** $\sum F_x=\sum F_y=\sum F_z=0$ and $\sum M_x=\sum M_y=\sum M_z=0$.
- **Skew-axis moment:** $\sum M_a=\mathbf{u}_a\cdot\sum(\mathbf{r}\times\mathbf{F})=0$.

**Distributed loads, levers, and rollers**

- **UDL** ($w$ in $\text{N/m}$, length $L$): $R=wL$ at $L/2$.
- **Triangular load** (peak $w_o$ to $0$, length $L$): $R=\frac{1}{2}w_o L$ at $L/3$ from peak end.
- **Lever balance:** $F_1 d_1 = F_2 d_2$.
- **Roller over step** (horizontal pull at top, $h<r$):

$$P = W\frac{\sqrt{r^2-(r-h)^2}}{2r-h}$$

For a horizontal pull at the axle, replace $2r-h$ with $r-h$.

> [!tip] Quick fact Cord tension stays constant across a frictionless pulley of negligible axle friction, regardless of wrap angle.

![[stat-3-02.png|420]]
*Equivalent resultants for uniform plus point load and partial triangular plus midspan load.*

## 3. Worked answers

**1. Offset inclined load on beam (Hibbeler Ex. 5.5)** Given: rocker $A$, pin $B$ ($7\text{ m}$ span); $600\text{ N}$ at $45^\circ$, $0.2\text{ m}$ above beam, $2\text{ m}$ from $A$; $100\text{ N}$ down at $5\text{ m}$; $200\text{ N}$ down at $B$. $\sum F_x=0:\ 600\cos45^\circ\text{ N}-B_x=0 \implies \boxed{B_x=424.26\text{ N}\ (\leftarrow)}$ $\sum M_B=0:\ (100)(2)+(600\sin45^\circ)(5)-(600\cos45^\circ)(0.2)-A_y(7)=0 \implies \boxed{A_y=319.50\text{ N}\ (\uparrow)}$ $\sum F_y=0:\ 319.50-600\sin45^\circ-100-200+B_y=0 \implies \boxed{B_y=404.77\text{ N}\ (\uparrow)}$

**2. Simply supported beam with UDL (DAY 19 Lec #14 / TH #5)** Given: $5\text{ m}$ span; UDL $300\text{ N/m}$ (incl. self-weight); $100\text{ N}$ at $2\text{ m}$ from $A$. $W_{\text{UDL}}=(300\text{ N/m})(5\text{ m})=1500\text{ N}$ at $2.5\text{ m}$ from $A$ $\sum M_B=0:\ -R_A(5)+(1500)(2.5)+(100)(3)=0 \implies \boxed{R_A=810\text{ N}\ (\uparrow)}$ $\sum F_y=0:\ R_B=1500+100-810 \implies \boxed{R_B=790\text{ N}\ (\uparrow)}$

**3. Partial triangular load (DAY 19 Lec #15)** Given: span $2L$; triangle $W_o$ at $A$ to $0$ at $L$; $F=W_o L/6$ at $L$. $R_{\text{tri}}=\frac{1}{2}W_o L$ at $L/3$ from $A$ ($d_B=5L/3$) $\sum M_B=0:\ -R_A(2L)+(\frac{1}{2}W_o L)(\frac{5L}{3})+(\frac{W_o L}{6})(L)=0 \implies \boxed{R_A=\frac{W_o L}{2}\ (\uparrow)}$

**4. Uniform beam on fulcrum (DAY 19 TH #6)** Given: fulcrum $1.2\text{ m}$ from left end; $350\text{ kg}$ at left balances; $350\text{ kg}$ at right needs $1000\text{ kg}$ at left. Case 1: $(350\text{ kg})(1.2\text{ m})=W_b(L/2-1.2)=420\text{ kg}\cdot\text{m}$ Case 2: $(1000)(1.2)=350(L-1.2)+420 \implies 350(L-1.2)=780 \implies \boxed{L=3.43\text{ m}}$

**5. Roller over brick step** Given: $D=20\text{ in}$ ($r=10\text{ in}$), $W=32\text{ lb}$, $h=2\text{ in}$, horizontal pull at top. $x_W=\sqrt{10^2-(10-2)^2}=6.00\text{ in}$, $y_P=2(10)-2=18.0\text{ in}$ $\sum M_{\text{corner}}=0:\ P=(32\text{ lb})(6.00\text{ in})/(18.0\text{ in}) \implies \boxed{P=10.67\text{ lb}}$

**6. Two-force link and three-force lever (Hibbeler Ex. 5.13)** Given: lever $ABC$ pinned at $A$; $B(-0.1,0.2)\text{ m}$, $C(-0.1,0.7)\text{ m}$ with $400\text{ N}$ right; link pinned at $B$ and $D(-0.3,0)\text{ m}$. $\alpha_{DB}=\tan^{-1}(0.2/0.2)=45^\circ$; concurrency $O(0.4,0.7)\text{ m}\implies \theta_A=\tan^{-1}(0.7/0.4)=60.255^\circ$ $F_A(\cos60.255^\circ-\sin60.255^\circ)=-400\text{ N} \implies \boxed{F_A=1.07\text{ kN}}$ $F_{BD}=(1074.97\text{ N})\sin60.255^\circ/\sin45^\circ \implies \boxed{F_{BD}=1.32\text{ kN}}$

![[stat-3-03.png|420]]
*Two-force bent link $BD$ and three-force lever $ABC$ meeting at concurrency point $O$.*

**7. Scalar 3D plate (Hibbeler Ex. 5.15)** Given: $100\text{ kg}$ plate ($W=981\text{ N}$ at $(1.5,1,0)\text{ m}$); roller $A(3,0,0)$, ball-and-socket $B(3,2,0)$, cord $C(0,2,0)$; $300\text{ N}$ down at $(1.5,0,0)$; $200\text{ N}\cdot\text{m}$ couple about $+y$. $\sum F_x=\sum F_y=0 \implies \boxed{B_x=0\text{ N},\ B_y=0\text{ N}}$ $\sum M_{x'}=0:\ (981)(1)+(300)(2)-A_z(2)=0 \implies \boxed{A_z=790.5\text{ N}}$ $\sum M_{y'}=0:\ -(300)(1.5)-(981)(1.5)-200+T_C(3)=0 \implies \boxed{T_C=707.17\text{ N}}$ $\sum F_z=0:\ B_z=981+300-790.5-707.17 \implies \boxed{B_z=-216.67\text{ N}}$

![[stat-3-04.png|420]]
*3D free-body diagrams for scalar plate equilibrium and rod $AB$ vector equilibrium.*

## 4. Traps

1. **Pin vs. fixed support:** A 2D pin has $A_x, A_y$ only; only a fixed wall adds $M_A$.
2. **Bent two-force link:** Force acts along the straight pin-to-pin chord, never tangent to the bend.
3. **Internal forces:** Omit contact forces between connected parts on a combined FBD.
4. **Double self-weight:** If a uniform load states "including its own weight," do not add beam weight again.
5. **Offset horizontal force:** A horizontal load off the beam centerline still creates a moment about a centerline pin.
6. **Negative reaction sign:** Retain negative values in later equations, or flip the FBD arrow first.
7. **Unilateral lift-off:** Negative roller normal force or cable tension means lift-off or slack unless confined in a slot.
8. **Diameter vs. radius:** Use $r=D/2$ in step problems; top pull uses $2r-h$, axle pull uses $r-h$.
9. **Improper constraint at $r=n_{\text{eq}}$:** Check for concurrent lines (or one 3D axis) and parallel lines.
10. **Aligned 3D bearings:** Omit $M_x, M_z$ when paired bearings or hinges are properly aligned.
11. **Collinear three-moment centers:** Three moment equations fail if $A, B, C$ lie on one line.
12. **Mass-as-force (`kg`):** Philippine MESL problems often state loads in `kg` (meaning $\text{kgf}$); keep `kg` when $g$ cancels, and multiply by $9.81\text{ m/s}^2$ when mixing with newtons.
