---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electrical Engineering
topic: "Electrical fundamentals & circuits"
subtopic:
  - "Circuits & network laws"
  - "Electrostatics & magnetism"
  - "Capacitance, inductance & AC basics"
concepts:
  - Kirchhoff's current law (KCL) and Kirchhoff's voltage law (KVL)
  - Maxwell's mesh-current analysis and supermesh constraints
  - nodal analysis, conductance matrix and supernode constraints
  - source transformation, Millman's theorem and Superposition theorem
  - Thevenin's theorem, Norton's theorem, Star-Delta bridge reduction and Maximum Power Transfer
  - composite multi-layer dielectric capacitors and coaxial cable capacitance
  - series capacitor breakdown limits, charge sharing and energy dissipation
  - first-order RC transients with nonzero initial conditions
  - mutual inductance, dot convention, coupled coils and first-order RL kickback transients
  - composite and air-gap magnetic circuits, leakage factor, stacking factor and fringing
  - Steinmetz hysteresis loss, eddy-current loss and electromagnet pulling force
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. I (23rd ed.), Ch. 2 (pp. 51-166), Ch. 5 (pp. 213-256), Ch. 6 (pp. 257-296), Ch. 7 (pp. 297-316), Ch. 8 (pp. 317-338)"
  - "Prerequisite pack: [[Electrical fundamentals & circuits]]"
status: unread
board-subject: MESL
tags:
  - basic-electrical-engineering
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Electrical fundamentals & circuits]]"
---
# DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits

> [!abstract] Overview
> - **Section 1** builds systematic DC network analysis from Kirchhoff's Current Law (KCL) and Kirchhoff's Voltage Law (KVL), covering Maxwell's mesh-current method, nodal analysis, supermesh and supernode constraints, and matrix formulation (Worked Example 1).
> - **Section 2** develops the DC network theorems: source transformation, Millman's theorem, Superposition, Thevenin's and Norton's theorems, Star-Delta ($Y$-$\Delta$) bridge reduction, and Maximum Power Transfer with efficiency trade-offs (Worked Examples 2 and 3).
> - **Section 3** extends electrostatics and capacitance to multi-layer composite dielectrics, coaxial cable geometry, series capacitor breakdown limits, charge redistribution energy loss, and complete first-order RC transients with nonzero initial voltage (Worked Examples 4 and 5).
> - **Section 4** develops electromagnetic induction, mutual inductance, the dot convention for series-aiding and series-opposing coupled coils, and complete first-order RL growth and inductive kickback transients (Worked Example 6).
> - **Section 5** treats composite and air-gap magnetic circuits with leakage and stacking factors, parallel three-limb cores, electromagnet pulling force, and AC core losses from hysteresis and eddy currents (Worked Examples 7 and 8).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume I: Basic Electrical Engineering* (S. Chand, 23rd ed.), cited by chapter and book page as *(Theraja Ch. n, p. x)*. This pack builds directly on [[Electrical fundamentals & circuits]].

**How to read this pack.** Sections 1 and 2 expand DC circuit analysis from simple series-parallel reductions to multi-source and bridge networks. Sections 3 and 4 deepen electric and magnetic energy storage into composite dielectrics, coupled windings, and complete first-order transients. Section 5 extends the uniform toroid into practical air-gap magnetic circuits and iron-core losses. Work through the eight examples in order because transient problems in Sections 3 and 4 reuse the Thevenin reduction developed in Section 2.

**Assumed background.** Basic charge, current, voltage, resistance, Ohm's law, simple series-parallel dividers, uniform-toroid magnetic analogy, and DC power from [[Electrical fundamentals & circuits]]; simultaneous linear equations from [[Algebra and Equations]]; and SI prefix conversions from [[Units, Dimensions, Conversions, and Measurement]]. Steady-state sinusoidal analysis continues in [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]].

---

## 1. Kirchhoff's laws, mesh analysis, and nodal analysis

Single-source resistive circuits reduce to one equivalent resistance using the series and parallel rules covered in [[Electrical fundamentals & circuits]]. Real engineering circuits rarely stay that simple. Backup battery banks share a common bus with different terminal voltages, Wheatstone sensor bridges have diagonal detector branches, and amplifier bias stages contain dependent sources. Analyzing these interconnected networks requires applying two conservation laws systematically so every branch current and node voltage is uniquely determined without double-counting equations. *(Theraja Ch. 2, pp. 51-55)*

> [!tip] Quick fact
> - **Independent equations:** A connected planar network with $n$ nodes and $b$ branches has $n - 1$ independent KCL (nodal) equations and $b - n + 1$ independent KVL (mesh) equations.
> - **Method choice:** Choose **Nodal analysis** when the circuit has fewer non-reference nodes than meshes or contains mostly current sources; choose **Mesh analysis** when it has fewer meshes than nodes or contains mostly voltage sources.
> - **Charging vs. discharging sign:** A negative current leaving a battery's positive terminal means the other source is forcing current **into** that battery (the battery is charging).

### 1.1 Sign conventions, topology, and dependent sources

Every circuit is a graph of **nodes** (junctions where two or more elements meet), **branches** (single elements or series chains between two nodes), **loops** (any closed path), and **meshes** (minimal loops that enclose no other branches inside them). Applying KCL ($\sum I_{\text{in}} = \sum I_{\text{out}}$) at every node produces one redundant equation because the sum of all node currents across the entire closed circuit is identically zero. Picking one node as the **reference (ground) node** ($0\text{ V}$) leaves $n - 1$ independent node voltages. *(Theraja Ch. 2, pp. 51-54)*

> [!info] Independent and dependent (controlled) sources
> An **independent source** fixes its terminal voltage or branch current regardless of the rest of the circuit. A **dependent (controlled) source** sets its voltage or current as a scalar multiple of a controlling voltage or current elsewhere in the circuit (four types: VCVS, VCCS, CCVS, CCCS).
>
> Dependent sources model transistors, operational amplifiers, and rotating machine feedback. They stay active during Superposition and Thevenin resistance calculations because their output depends on circuit variables.
>
> *(Theraja Ch. 2, pp. 69-71)*

When tracing a loop for KVL, adopt one fixed sign convention and keep it across the entire problem. Going from the negative to the positive terminal of a voltage source is a **potential rise** ($+E$). Moving through a resistor in the **same direction** as the assumed branch current is a **potential drop** ($-IR$); moving **against** the assumed current is a rise ($+IR$). If a solved current comes out negative, the algebraic magnitude is exact and the physical current simply flows opposite to the arrow drawn on the diagram. *(Theraja Ch. 2, pp. 53-54)*

### 1.2 Maxwell's mesh-current analysis and supermeshes

Writing KCL at every junction and KVL around every loop creates $b$ simultaneous equations in $b$ branch currents. **Maxwell's mesh-current method** cuts the equation count by assigning one clockwise fictitious current $I_1, I_2, \dots, I_m$ to each mesh window of a planar circuit. Because every branch lies on the boundary of either one mesh (outer branch) or two adjacent meshes (shared branch), this assignment satisfies KCL automatically at every node. The physical current in a shared branch is simply the difference between the two adjacent mesh currents. *(Theraja Ch. 2, pp. 77-80)*

For a resistive network with only independent voltage sources and all mesh currents drawn clockwise, KVL yields a symmetric resistance matrix $[R][I] = [V]$ directly by inspection:

$$\begin{bmatrix} R_{11} & -R_{12} & \cdots \\ -R_{21} & R_{22} & \cdots \\ \vdots & \vdots & \ddots \end{bmatrix} \begin{bmatrix} I_1 \\ I_2 \\ \vdots \end{bmatrix} = \begin{bmatrix} V_1 \\ V_2 \\ \vdots \end{bmatrix}$$

Here $R_{kk}$ is the **self-resistance** (sum of all resistances around mesh $k$), $R_{kj} = R_{jk}$ is the **mutual resistance** shared between meshes $k$ and $j$ (entered with a minus sign when both mesh currents flow clockwise), and $V_k$ is the net clockwise emf rise around mesh $k$. *(Theraja Ch. 2, pp. 78-82)*

> [!note] Handling current sources in Mesh analysis (Supermesh)
> - If a current source lies on the **outer boundary** of mesh $k$, that mesh current is immediately known ($I_k = \pm I_s$) and no KVL equation is written for mesh $k$.
> - If a current source is **shared** between meshes $j$ and $k$, do not write KVL across the current source (its terminal voltage is unknown). Instead, write the **constraint equation** $I_j - I_k = I_s$ (matching the arrow direction), then combine meshes $j$ and $k$ into one larger **supermesh** loop that bypasses the current source and write KVL around the outer perimeter. *(Theraja Ch. 2, pp. 80-83)*

### 1.3 Nodal analysis and supernodes

**Nodal analysis** treats the $n - 1$ non-reference node voltages $V_1, V_2, \dots$ as unknowns and writes KCL at each node using Ohm's law ($I = G \Delta V$, where conductance $G = 1/R$). When a circuit contains only resistors and independent current sources, KCL yields a symmetric conductance matrix $[G][V] = [I]$ by inspection:

$$\begin{bmatrix} G_{11} & -G_{12} & \cdots \\ -G_{21} & G_{22} & \cdots \\ \vdots & \vdots & \ddots \end{bmatrix} \begin{bmatrix} V_1 \\ V_2 \\ \vdots \end{bmatrix} = \begin{bmatrix} I_{\text{in},1} \\ I_{\text{in},2} \\ \vdots \end{bmatrix}$$

Here $G_{kk}$ is the sum of all conductances connected directly to node $k$, $G_{kj} = G_{jk}$ is the sum of conductances directly linking nodes $k$ and $j$, and $I_{\text{in},k}$ is the net independent current source entering node $k$. *(Theraja Ch. 2, pp. 83-90)*

> [!note] Handling voltage sources in Nodal analysis (Supernode)
> - If a voltage source connects node $k$ directly to the **reference node**, then $V_k = \pm E_s$ immediately; no KCL equation is needed at node $k$.
> - If a voltage source connects **two non-reference nodes** $j$ and $k$, the current through the voltage source is unknown. Write the **constraint equation** $V_j - V_k = E_s$, then enclose both nodes and the voltage source inside a single **supernode** boundary and write one combined KCL equation summing all external currents leaving the supernode. *(Theraja Ch. 2, pp. 84-88)*

![[dc-net-01-mesh-nodal-analysis.webp|480]]
*Figure 1.1: Two-battery parallel supply feeding a $10\ \Omega$ load (Worked Example 1), shown in (a) Maxwell's two-mesh KVL setup and (b) single-node KCL setup. (Theraja Ch. 2, Ex. 2.11, p. 62)*

> [!example] Worked Example 1. Two-battery parallel supply solved by Mesh and Nodal analysis
> Two batteries $A$ and $B$ are connected in parallel across a $10\ \Omega$ load resistor. Battery $A$ has an emf of $12\text{ V}$ and internal resistance $r_A = 2\ \Omega$; battery $B$ has an emf of $8\text{ V}$ and internal resistance $r_B = 1\ \Omega$. Find the current in each battery (magnitude and direction), the load current, and the terminal voltage across the $10\ \Omega$ load using **(a)** Mesh analysis and **(b)** Nodal analysis. *(Theraja Ch. 2, Ex. 2.11, p. 62)*
>
> **Basis:** Linear DC resistive network; ideal emfs in series with constant internal resistances; bottom rail chosen as $0\text{ V}$ reference.
>
> **(a) Mesh-current analysis (two clockwise meshes $I_1$ on left, $I_2$ on right)**
> Write the $2 \times 2$ mesh resistance matrix by inspection:
> Self-resistance of Mesh 1: $R_{11} = 2\ \Omega + 1\ \Omega = 3\ \Omega$
> Self-resistance of Mesh 2: $R_{22} = 1\ \Omega + 10\ \Omega = 11\ \Omega$
> Mutual resistance between Mesh 1 and Mesh 2: $R_{12} = R_{21} = 1\ \Omega$
> Net clockwise emf in Mesh 1: $V_1 = +12\text{ V} - 8\text{ V} = 4\text{ V}$
> Net clockwise emf in Mesh 2: $V_2 = +8\text{ V}$
>
> Form the two simultaneous KVL equations:
> $3 I_1 - 1 I_2 = 4\text{ V} \quad \text{(Eq. 1)}$
> $-1 I_1 + 11 I_2 = 8\text{ V} \quad \text{(Eq. 2)}$
>
> From Eq. 2, $I_1 = 11 I_2 - 8$. Substitute into Eq. 1:
> $3(11 I_2 - 8) - I_2 = 4 \implies 32 I_2 = 28 \implies I_2 = \frac{28}{32} = 0.875\text{ A}$
> $I_1 = 11(0.875\text{ A}) - 8 = 9.625 - 8 = 1.625\text{ A}$
>
> Map mesh currents to physical branch currents:
> Battery $A$ current (upward, discharging): $I_A = I_1 = 1.625\text{ A}$
> Load current (downward): $I_L = I_2 = 0.875\text{ A}$
> Battery $B$ current (defined upward, discharging): $I_B = I_2 - I_1 = 0.875\text{ A} - 1.625\text{ A} = -0.750\text{ A}$
> The negative sign shows $0.750\text{ A}$ enters the positive terminal of battery $B$ (battery $B$ is being **charged**).
> Load terminal voltage: $V_L = I_L R_L = (0.875\text{ A})(10\ \Omega) = 8.75\text{ V}$
>
> **(b) Nodal analysis cross-check (one non-reference node $V_L$ at the top bus)**
> Write KCL summing currents leaving the top node:
> $\frac{V_L - 12\text{ V}}{2\ \Omega} + \frac{V_L - 8\text{ V}}{1\ \Omega} + \frac{V_L}{10\ \Omega} = 0$
>
> Multiply through by $10\ \Omega$:
> $5(V_L - 12) + 10(V_L - 8) + V_L = 0$
> $16 V_L = 60 + 80 = 140 \implies V_L = \frac{140}{16} = 8.75\text{ V}$
>
> Compute branch currents from $V_L = 8.75\text{ V}$:
> $I_A = \frac{12\text{ V} - 8.75\text{ V}}{2\ \Omega} = 1.625\text{ A}$ (discharging)
> $I_B = \frac{8\text{ V} - 8.75\text{ V}}{1\ \Omega} = -0.750\text{ A}$ ($0.750\text{ A}$ charging)
> $I_L = \frac{8.75\text{ V}}{10\ \Omega} = 0.875\text{ A}$
>
> > [!success] Answer
> > $V_L = 8.75\text{ V}$; $I_A = 1.625\text{ A}$ (discharging); $I_B = 0.750\text{ A}$ into battery $B$ (charging); $I_L = 0.875\text{ A}$. Notice that Nodal analysis solved this parallel bus in **one equation** instead of two.

---

## 2. DC network theorems

Mesh and nodal analysis always work, but solving a $4 \times 4$ matrix when the exam only asks for the current in **one** load resistor wastes time. Because resistive circuits with linear sources obey homogeneity and additivity, network theorems let us isolate a single branch or reduce a multi-loop network behind terminals $a$ and $b$ to a two-element equivalent. *(Theraja Ch. 2, pp. 92-166)*

> [!tip] Quick fact
> - **Source transformation:** $V_s$ in series with $R_s$ is externally identical to $I_s = V_s / R_s$ in parallel with $R_s$.
> - **Superposition:** Applies only to **linear** quantities (voltage and current). Never add individual powers ($P \neq P_1 + P_2$) because $P = I^2 R$ is quadratic.
> - **Deactivating independent sources:** Replace an independent voltage source with a **short circuit** ($V = 0$); replace an independent current source with an **open circuit** ($I = 0$). Leave **dependent** sources untouched.
> - **Thevenin-Norton duality:** $I_N = \frac{V_{\text{th}}}{R_{\text{th}}}$ and $R_N = R_{\text{th}}$.

### 2.1 Source transformation and Millman's theorem

A practical voltage source ($V_s$ in series with $R_s$) connected to any external load $R_L$ produces terminal voltage $V_L = V_s \frac{R_L}{R_s + R_L}$. A practical current source ($I_s$ in parallel with $R_s$) produces $V_L = I_s (R_s \parallel R_L) = (I_s R_s) \frac{R_L}{R_s + R_L}$. Setting $V_s = I_s R_s$ makes both circuits indistinguishable at their outer terminals for every possible load $R_L$. *(Theraja Ch. 2, pp. 92-98)*

**Millman's theorem** applies source transformation to any number of parallel voltage sources $(E_1, R_1), (E_2, R_2), \dots, (E_k, R_k)$ feeding a common bus. Converting each branch to a Norton current source $E_k G_k$ in parallel with conductance $G_k = 1/R_k$, summing the parallel currents and conductances, and transforming back gives a single equivalent voltage source:

$$V_{\text{eq}} = \frac{\sum_{k=1}^{n} E_k G_k}{\sum_{k=1}^{n} G_k}, \qquad R_{\text{eq}} = \frac{1}{\sum_{k=1}^{n} G_k}$$

Notice that Millman's theorem reproduces the exact $V_L$ of Worked Example 1 in one line if the load branch is treated as a zero-emf branch ($E_3 = 0$, $G_3 = 1/10\text{ S}$): $V_L = \frac{12(0.5) + 8(1.0) + 0(0.1)}{0.5 + 1.0 + 0.1} = \frac{14}{1.6} = 8.75\text{ V}$. *(Theraja Ch. 2, pp. 157-159)*

### 2.2 Superposition theorem

> [!info] Superposition theorem
> In any linear bilateral network containing two or more independent sources, the current through or voltage across any element equals the algebraic sum of the currents or voltages produced by each independent source acting alone while all other independent sources are deactivated.
>
> Deactivating an independent voltage source sets its voltage to zero (short circuit); deactivating an independent current source sets its current to zero (open circuit). If a source has internal resistance, that resistance remains in the circuit.
>
> Limitation: Superposition does **not** apply to power ($P = I^2 R$) or to nonlinear devices such as diodes.
>
> *(Theraja Ch. 2, pp. 99-111)*

### 2.3 Thevenin's theorem, Norton's theorem, and bridge reduction

When a single load resistor $R_L$ varies (as in sensitivity checks, sensor bridges, or maximum power transfer problems), recomputing the entire network for each value of $R_L$ is inefficient. **Thevenin's theorem** replaces everything to the left of terminals $a$ and $b$ with one voltage source $V_{\text{th}}$ in series with one resistance $R_{\text{th}}$. **Norton's theorem** replaces the same network with one current source $I_N$ in parallel with $R_N = R_{\text{th}}$. *(Theraja Ch. 2, pp. 112-128, 143-156)*

Finding $R_{\text{th}}$ follows two cases depending on whether the network contains dependent sources:

1. **Only independent sources:** Remove the load, deactivate all independent sources (short voltage sources, open current sources), and reduce the remaining resistor network looking into terminals $a$ and $b$.
2. **Contains dependent sources:** Leave all dependent sources active. Either compute both the open-circuit voltage $V_{\text{oc}}$ and short-circuit current $I_{\text{sc}}$ and take $R_{\text{th}} = V_{\text{oc}} / I_{\text{sc}}$, or deactivate all independent sources, apply a $1\text{ V}$ test voltage source $V_{\text{test}}$ across $a$–$b$, solve for the resulting current $I_{\text{test}}$, and compute $R_{\text{th}} = V_{\text{test}} / I_{\text{test}}$. *(Theraja Ch. 2, pp. 128-131)*

In an **unbalanced Wheatstone bridge**, the diagonal detector resistor $R_G$ prevents direct series-parallel reduction. Removing $R_G$ splits the remaining four bridge arms into two simple voltage dividers, making Thevenin's theorem the fastest method to find the detector current $I_G$. If instead the problem asks for the **total current drawn from the main supply**, apply the **Delta-to-Wye ($\Delta \to Y$) transformation** from [[Electrical fundamentals & circuits]] to convert one triangle of the bridge into a star so the entire bridge becomes a series-parallel network. *(Theraja Ch. 2, pp. 136-142)*

### 2.4 Maximum Power Transfer and efficiency trade-off

As established in [[Electrical fundamentals & circuits]], a fixed linear source $(V_{\text{th}}, R_{\text{th}})$ delivers maximum power to a variable resistive load $R_L$ when $R_L = R_{\text{th}}$. That maximum power is $P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}$. At that operating point, the load efficiency is:

$$\eta = \frac{P_L}{P_{\text{total}}} = \frac{I_L^2 R_L}{I_L^2 (R_{\text{th}} + R_L)} = \frac{R_L}{R_{\text{th}} + R_L} = \frac{R_{\text{th}}}{2 R_{\text{th}}} = 50\%$$

Engineers therefore match $R_L = R_{\text{th}}$ in **low-power signal, communication, and sensor stages** (amplifiers, antennas, strain-gauge bridges) where maximizing milliwatts extracted from a weak source matters most. Electric power utilities and industrial motors never operate at $R_L = R_{\text{th}}$ because wasting half of the generated megawatts as heat inside the generator and transmission lines would destroy the equipment; power systems keep $R_L \gg R_{\text{th}}$ to achieve efficiencies above $90\%$. *(Theraja Ch. 2, pp. 161-165)*

![[dc-net-02-thevenin-norton-bridge.webp|480]]
*Figure 2.1: (a) Unbalanced Wheatstone bridge of Worked Example 2 with detector load $R_G$ removed to determine $V_{\text{th}}$ and $R_{\text{th}}$; (b) load power $P_G$ and transfer efficiency $\eta$ versus $R_G$, peaking at $R_G = R_{\text{th}} = 7.20\ \Omega$ where $\eta = 50\%$. (Theraja Ch. 2, pp. 115-165)*

> [!example] Worked Example 2. Unbalanced Wheatstone bridge via Thevenin, Max Power Transfer, and Delta-Wye check
> A $20\text{ V}$ DC supply is connected across nodes $A$ (top) and $C$ (bottom) of an unbalanced Wheatstone bridge. The left branch has $R_1 = 4\ \Omega$ ($A$ to $B$) and $R_3 = 6\ \Omega$ ($B$ to $C$). The right branch has $R_2 = 12\ \Omega$ ($A$ to $D$) and $R_4 = 8\ \Omega$ ($D$ to $C$). A detector resistor $R_G = 10\ \Omega$ is connected across the diagonal terminals $B$ and $D$.
> **(a)** Find the Thevenin equivalent $(V_{\text{th}}, R_{\text{th}})$ seen by $R_G$, and calculate the detector current $I_G$ and power $P_G$.
> **(b)** Find the value of $R_G$ that receives maximum power from the bridge and compute $P_{\max}$.
> **(c)** With $R_G = 10\ \Omega$ connected, use a $\Delta \to Y$ transformation on the upper triangle ($R_1, R_2, R_G$) to find the total current drawn from the $20\text{ V}$ supply.
> *(Theraja Ch. 2, pp. 115-140, 161-164)*
>
> **Basis:** Linear resistive bridge; ideal $20\text{ V}$ supply; node $C$ taken as $0\text{ V}$ reference.
>
> **(a) Thevenin equivalent across $B$–$D$ and detector current**
> Remove $R_G$. The left and right arms act as independent voltage dividers across $20\text{ V}$:
> $V_B = (20\text{ V}) \frac{6\ \Omega}{4\ \Omega + 6\ \Omega} = 12.00\text{ V}$
> $V_D = (20\text{ V}) \frac{8\ \Omega}{12\ \Omega + 8\ \Omega} = 8.00\text{ V}$
> $V_{\text{th}} = V_B - V_D = 12.00\text{ V} - 8.00\text{ V} = 4.00\text{ V}$ (node $B$ positive relative to $D$)
>
> Short the $20\text{ V}$ source (tying node $A$ directly to node $C$). Looking into terminals $B$–$D$, $R_1$ is in parallel with $R_3$, and that group is in series with $R_2 \parallel R_4$:
> $R_{\text{th}} = (R_1 \parallel R_3) + (R_2 \parallel R_4) = \frac{(4\ \Omega)(6\ \Omega)}{4\ \Omega + 6\ \Omega} + \frac{(12\ \Omega)(8\ \Omega)}{12\ \Omega + 8\ \Omega}$
> $R_{\text{th}} = 2.40\ \Omega + 4.80\ \Omega = 7.20\ \Omega$
>
> Reconnect $R_G = 10\ \Omega$:
> $I_G = \frac{V_{\text{th}}}{R_{\text{th}} + R_G} = \frac{4.00\text{ V}}{7.20\ \Omega + 10\ \Omega} = \frac{4.00\text{ V}}{17.20\ \Omega} = 0.2326\text{ A}$ (from $B$ to $D$)
> $P_G = I_G^2 R_G = (0.23256\text{ A})^2 (10\ \Omega) = 0.5408\text{ W}$
>
> **(b) Maximum power transfer to the detector**
> $R_{G,\text{opt}} = R_{\text{th}} = 7.20\ \Omega$
> $P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}} = \frac{(4.00\text{ V})^2}{4(7.20\ \Omega)} = \frac{16.0}{28.8} = 0.5556\text{ W}$
>
> **(c) Supply current via $\Delta \to Y$ transformation of upper triangle ($R_1 = 4\ \Omega$, $R_2 = 12\ \Omega$, $R_G = 10\ \Omega$)**
> Sum of the Delta resistors: $S_\Delta = 4\ \Omega + 12\ \Omega + 10\ \Omega = 26\ \Omega$
> $R_a = \frac{(4\ \Omega)(12\ \Omega)}{26\ \Omega} = 1.8462\ \Omega$ (connected to node $A$)
> $R_b = \frac{(4\ \Omega)(10\ \Omega)}{26\ \Omega} = 1.5385\ \Omega$ (connected to node $B$)
> $R_d = \frac{(12\ \Omega)(10\ \Omega)}{26\ \Omega} = 4.6154\ \Omega$ (connected to node $D$)
>
> Combine the remaining series-parallel branches to node $C$:
> $R_{\text{left}} = R_b + R_3 = 1.5385\ \Omega + 6\ \Omega = 7.5385\ \Omega$
> $R_{\text{right}} = R_d + R_4 = 4.6154\ \Omega + 8\ \Omega = 12.6154\ \Omega$
> $R_{\text{tot}} = R_a + (R_{\text{left}} \parallel R_{\text{right}}) = 1.8462\ \Omega + \frac{(7.5385)(12.6154)}{7.5385 + 12.6154}\ \Omega = 1.8462\ \Omega + 4.7187\ \Omega = 6.5649\ \Omega$
> $I_{\text{src}} = \frac{20\text{ V}}{6.5649\ \Omega} = 3.0465\text{ A}$
>
> > [!success] Answer
> > (a) $V_{\text{th}} = 4.00\text{ V}$, $R_{\text{th}} = 7.20\ \Omega$, $I_G = 0.2326\text{ A}$ ($B \to D$), $P_G = 0.541\text{ W}$; (b) $R_{G,\text{opt}} = 7.20\ \Omega$, $P_{\max} = 0.556\text{ W}$; (c) $R_{\text{tot}} = 6.565\ \Omega$, $I_{\text{src}} = 3.047\text{ A}$.

> [!example] Worked Example 3. Multi-source Superposition, Norton check, and non-superposition of power
> An $18\text{ V}$ ideal DC voltage source in series with $R_1 = 6\ \Omega$ feeds node $A$. A $3\text{ A}$ ideal current source pointing into node $A$ is connected in parallel with $R_2 = 12\ \Omega$ between node $A$ and ground. A load resistor $R_L = 4\ \Omega$ connects node $A$ to ground.
> **(a)** Find the load current $I_L$ using Superposition.
> **(b)** Verify $I_L$ using Norton's theorem.
> **(c)** Compute the true power $P_L$ dissipated in $R_L$ and compare it against the sum of the partial powers $P_{L1} + P_{L2}$.
> *(Theraja Ch. 2, pp. 100-108, 144-150)*
>
> **Basis:** Linear resistive DC circuit; downward load current defined as positive.
>
> **(a) Superposition**
> **Case 1 ($18\text{ V}$ source active, $3\text{ A}$ current source opened):**
> $R_2 \parallel R_L = \frac{(12\ \Omega)(4\ \Omega)}{12\ \Omega + 4\ \Omega} = 3.00\ \Omega$
> $I_{\text{tot},1} = \frac{18\text{ V}}{6\ \Omega + 3.00\ \Omega} = 2.00\text{ A}$
> By current division: $I_{L1} = (2.00\text{ A}) \frac{12\ \Omega}{12\ \Omega + 4\ \Omega} = 1.50\text{ A}$ (downward)
>
> **Case 2 ($3\text{ A}$ source active, $18\text{ V}$ voltage source shorted):**
> $R_1 \parallel R_2 = \frac{(6\ \Omega)(12\ \Omega)}{6\ \Omega + 12\ \Omega} = 4.00\ \Omega$
> By current division between $(R_1 \parallel R_2) = 4.00\ \Omega$ and $R_L = 4\ \Omega$:
> $I_{L2} = (3.00\text{ A}) \frac{4.00\ \Omega}{4.00\ \Omega + 4\ \Omega} = 1.50\text{ A}$ (downward)
>
> Combine linear currents: $I_L = I_{L1} + I_{L2} = 1.50\text{ A} + 1.50\text{ A} = 3.00\text{ A}$
>
> **(b) Norton's theorem cross-check**
> Transform the $18\text{ V}$ source in series with $6\ \Omega$ into a current source $I_{s1} = \frac{18\text{ V}}{6\ \Omega} = 3.00\text{ A}$ in parallel with $6\ \Omega$.
> Combine parallel current sources and parallel resistances (with $R_L$ removed):
> $I_N = 3.00\text{ A} + 3.00\text{ A} = 6.00\text{ A}$
> $R_N = 6\ \Omega \parallel 12\ \Omega = 4.00\ \Omega$
> $I_L = I_N \frac{R_N}{R_N + R_L} = (6.00\text{ A}) \frac{4.00\ \Omega}{4.00\ \Omega + 4\ \Omega} = 3.00\text{ A}$
>
> **(c) True power versus invalid power superposition**
> True load power: $P_L = I_L^2 R_L = (3.00\text{ A})^2 (4\ \Omega) = 36.0\text{ W}$
> Partial powers: $P_{L1} = (1.50\text{ A})^2 (4\ \Omega) = 9.0\text{ W}$ and $P_{L2} = (1.50\text{ A})^2 (4\ \Omega) = 9.0\text{ W}$
> Sum of partial powers: $P_{L1} + P_{L2} = 18.0\text{ W}$ (underestimates true power by $50\%$ because the cross term $2 I_{L1} I_{L2} R_L = 18.0\text{ W}$ is missing).
>
> > [!success] Answer
> > (a) $I_L = 3.00\text{ A}$; (b) $I_N = 6.00\text{ A}$, $R_N = 4.00\ \Omega$, which confirms $I_L = 3.00\text{ A}$; (c) $P_L = 36.0\text{ W}$ (whereas $P_{L1} + P_{L2} = 18.0\text{ W}$ is invalid).

---

## 3. Capacitors, multi-layer dielectrics, charge sharing, and RC transients

The basic parallel-plate capacitance $C = \varepsilon_0 \varepsilon_r A / d$, series-parallel capacitor combinations, and uncharged RC step response were introduced in [[Electrical fundamentals & circuits]]. Practical high-voltage cables, power-factor banks, and timing circuits introduce four deeper behaviors that appear regularly in board problems: layered dielectrics with unequal electric stress, voltage-rating breakdown in series strings, irreversible energy loss when charged capacitors are connected in parallel, and RC transients starting from nonzero initial charge inside multi-resistor networks. *(Theraja Ch. 5, pp. 213-256)*

> [!tip] Quick fact
> - **Series dielectric stress:** Across stacked slabs carrying the same electric flux density $D = Q/A$, the electric field $E_k = \frac{D}{\varepsilon_0 \varepsilon_{rk}}$ is **largest in the slab with the lowest $\varepsilon_r$** (an accidental air pocket with $\varepsilon_r = 1$ fails first).
> - **Series capacitor voltage division:** Voltage divides **inversely** with capacitance: $V_k = V_T \frac{C_{\text{eq}}}{C_k}$. Check the maximum allowed charge $Q_{\max,k} = C_k V_{\text{rated},k}$ of each capacitor; the **smallest $Q_{\max,k}$** sets the breakdown limit of the entire string.
> - **Charge sharing:** Connecting two charged capacitors in parallel conserves **total charge** ($Q_f = Q_1 + Q_2$), **not** total electrostatic energy.
> - **General first-order RC response:** $v_C(t) = v_C(\infty) + \left[v_C(0^+) - v_C(\infty)\right] e^{-t / (R_{\text{th}} C)}$.

### 3.1 Composite multi-layer dielectrics and coaxial cable capacitance

When $n$ flat dielectric slabs of thicknesses $d_1, d_2, \dots, d_n$ and relative permittivities $\varepsilon_{r1}, \varepsilon_{r2}, \dots, \varepsilon_{rn}$ are stacked in series between parallel plates of area $A$, every slab carries the same charge $Q$ and therefore the same electric flux density $D = Q / A$. Because $E_k = D / (\varepsilon_0 \varepsilon_{rk})$ and the total applied voltage is $V = \sum E_k d_k$, dividing $Q$ by $V$ yields the composite capacitance:

$$C = \frac{\varepsilon_0 A}{\dfrac{d_1}{\varepsilon_{r1}} + \dfrac{d_2}{\varepsilon_{r2}} + \dots + \dfrac{d_n}{\varepsilon_{rn}}}$$

Notice the physical consequence: inserting a thin air void ($\varepsilon_r = 1$) inside high-permittivity transformer oil or mica insulation concentrates the electric field inside the air void by a factor of $\varepsilon_{r,\text{insulation}}$, causing corona discharge and insulation puncture even when the average field $V/d_{\text{total}}$ looks safe. *(Theraja Ch. 5, pp. 218-221)*

For a **single-core coaxial power cable** of length $\ell$, inner conductor radius $r_i$, outer sheath inner radius $r_o$, and insulation relative permittivity $\varepsilon_r$, the electric field falls radially as $E(r) = \frac{Q}{2\pi \varepsilon_0 \varepsilon_r \ell r}$. Integrating $E(r)$ from $r_i$ to $r_o$ gives the cylindrical capacitance and peak electric stress at the conductor surface:

$$C = \frac{2\pi \varepsilon_0 \varepsilon_r \ell}{\ln(r_o / r_i)}, \qquad E_{\max} = \frac{V}{r_i \ln(r_o / r_i)}$$

*(Theraja Ch. 5, pp. 224-228)*

### 3.2 Series capacitor breakdown and charge-sharing energy loss

Because capacitors connected in series hold identical charge $Q$, the voltage across capacitor $k$ is $V_k = Q / C_k = V_T (C_{\text{eq}} / C_k)$. A small capacitance therefore takes a **large share** of the applied DC voltage. To find the maximum safe DC voltage across a series string with individual ratings $(C_k, V_{\text{rated},k})$, compute each unit's maximum permissible charge $Q_{\max,k} = C_k V_{\text{rated},k}$. The string fails as soon as $Q$ reaches the smallest $Q_{\max,k}$, which sets $V_{T,\max} = Q_{\min} / C_{\text{eq}}$. *(Theraja Ch. 5, pp. 232-236)*

When a capacitor $C_1$ initially charged to $V_1$ is connected in parallel (like-to-like polarity) with a capacitor $C_2$ initially charged to $V_2$, charge flows until both reach a common final voltage $V_f$. Conservation of charge gives:

$$Q_T = C_1 V_1 + C_2 V_2 = (C_1 + C_2) V_f \implies V_f = \frac{C_1 V_1 + C_2 V_2}{C_1 + C_2}$$

Computing the initial stored energy $W_i = \frac{1}{2} C_1 V_1^2 + \frac{1}{2} C_2 V_2^2$ and final stored energy $W_f = \frac{1}{2}(C_1 + C_2)V_f^2$ reveals a strictly positive energy loss whenever $V_1 \neq V_2$:

$$\Delta W = W_i - W_f = \frac{1}{2} \left(\frac{C_1 C_2}{C_1 + C_2}\right) (V_1 - V_2)^2$$

That missing energy does not violate conservation of energy. Even if the connecting wires have tiny resistance $R$, the surge current $i(t) = \frac{V_1 - V_2}{R} e^{-t/(R C_{\text{series}})}$ dissipates $\int_0^\infty i^2 R\,dt = \Delta W$ as Joule heat in the wire and contact spark, independent of how small $R$ is. *(Theraja Ch. 5, pp. 239-242)*

### 3.3 Complete first-order RC transient response

In any linear resistive network containing a single capacitor $C$ switched at $t = 0$, the capacitor voltage cannot jump instantaneously ($v_C(0^+) = v_C(0^-)$) because a step jump would require infinite current $i = C\,dv/dt$. Replacing the entire resistive network seen by the capacitor for $t > 0$ with its Thevenin equivalent $(V_{\text{th}}, R_{\text{th}})$ reduces every first-order RC circuit to one universal exponential solution:

$$v_C(t) = v_C(\infty) + \left[v_C(0^+) - v_C(\infty)\right] e^{-t/\tau}, \qquad \tau = R_{\text{th}} C$$

Here $v_C(0^+)$ is the initial voltage just before switching (treating $C$ as an open circuit if the pre-switch circuit was in steady-state DC), $v_C(\infty) = V_{\text{th}}$ is the final steady-state voltage as $t \to \infty$ (again treating $C$ as an open circuit), and the capacitor current is $i_C(t) = C \frac{dv_C}{dt} = \frac{v_C(\infty) - v_C(0^+)}{R_{\text{th}}} e^{-t/\tau}$. *(Theraja Ch. 5, pp. 244-252)*

![[dc-net-03-composite-capacitor-rc-transient.webp|480]]
*Figure 3.1: (a) Electric field stress step profile across the three-dielectric composite capacitor of Worked Example 4a (uniform $D = 33.97\ \mu\text{C/m}^2$); (b) complete first-order RC charging curve from nonzero initial voltage $v_C(0^+) = 20\text{ V}$ to $v_C(\infty) = 100\text{ V}$ with $\tau = 0.100\text{ s}$ (Worked Example 5b). (Theraja Ch. 5, pp. 220, 248-252)*

> [!example] Worked Example 4. Composite three-dielectric capacitor and series breakdown limit
> **(a)** A parallel-plate capacitor has three stacked dielectric layers with relative permittivities $\varepsilon_{r1} = 5.5$, $\varepsilon_{r2} = 2.2$, and $\varepsilon_{r3} = 1.5$. Each plate has area $A = 100\text{ cm}^2$ and each dielectric layer is $1\text{ mm}$ thick. When $5{,}000\text{ V}$ DC is applied across the plates, find the capacitance $C$, stored charge $Q$, and electric field intensity (potential gradient) in each dielectric. *(Theraja Ch. 5, Ex. 5.5, p. 220)*[^theraja-ex55]
> **(b)** Three capacitors of $C_1 = 2\ \mu\text{F}$, $C_2 = 5\ \mu\text{F}$, and $C_3 = 10\ \mu\text{F}$ have DC breakdown ratings of $200\text{ V}$, $500\text{ V}$, and $100\text{ V}$, respectively. They are connected in series and the applied voltage is gradually increased. Determine which capacitor breaks down first, the maximum safe applied voltage, and the total energy stored at breakdown. *(Theraja Ch. 5, Ex. 5.17, p. 235)*
>
> **Basis:** Uniform electric fields (fringing neglected); $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$; ideal series capacitors.
>
> **(a) Composite parallel-plate capacitor**
> Convert dimensions to SI: $A = 100\text{ cm}^2 = 0.0100\text{ m}^2$; $d_1 = d_2 = d_3 = 1.0 \times 10^{-3}\text{ m}$.
> Sum of effective air-equivalent thicknesses:
> $\frac{d_1}{\varepsilon_{r1}} + \frac{d_2}{\varepsilon_{r2}} + \frac{d_3}{\varepsilon_{r3}} = (1.0 \times 10^{-3}\text{ m})\left(\frac{1}{5.5} + \frac{1}{2.2} + \frac{1}{1.5}\right) = (1.0 \times 10^{-3}\text{ m})(0.18182 + 0.45455 + 0.66667) = 1.30303 \times 10^{-3}\text{ m}$
>
> $C = \frac{\varepsilon_0 A}{\sum (d_k / \varepsilon_{rk})} = \frac{(8.854 \times 10^{-12}\text{ F/m})(0.0100\text{ m}^2)}{1.30303 \times 10^{-3}\text{ m}} = 67.95 \times 10^{-12}\text{ F} = 67.95\text{ pF}$
> $Q = C V = (67.949 \times 10^{-12}\text{ F})(5{,}000\text{ V}) = 0.3397 \times 10^{-6}\text{ C} = 0.3397\ \mu\text{C}$
> $D = \frac{Q}{A} = \frac{0.33975 \times 10^{-6}\text{ C}}{0.0100\text{ m}^2} = 33.975 \times 10^{-6}\text{ C/m}^2$
>
> Electric field intensity in each layer ($E_k = D / (\varepsilon_0 \varepsilon_{rk})$):
> $E_1 = \frac{33.975 \times 10^{-6}\text{ C/m}^2}{(8.854 \times 10^{-12}\text{ F/m})(5.5)} = 0.6977 \times 10^6\text{ V/m} = 0.698\text{ MV/m}$ ($V_1 = 697.7\text{ V}$)
> $E_2 = \frac{33.975 \times 10^{-6}\text{ C/m}^2}{(8.854 \times 10^{-12}\text{ F/m})(2.2)} = 1.744 \times 10^6\text{ V/m} = 1.744\text{ MV/m}$ ($V_2 = 1{,}744.2\text{ V}$)
> $E_3 = \frac{33.975 \times 10^{-6}\text{ C/m}^2}{(8.854 \times 10^{-12}\text{ F/m})(1.5)} = 2.558 \times 10^6\text{ V/m} = 2.558\text{ MV/m}$ ($V_3 = 2{,}558.1\text{ V}$)
> Check KVL: $V_1 + V_2 + V_3 = 697.7 + 1{,}744.2 + 2{,}558.1 = 5{,}000.0\text{ V}$.
>
> **(b) Series capacitor breakdown**
> Equivalent series capacitance:
> $\frac{1}{C_{\text{eq}}} = \frac{1}{2\ \mu\text{F}} + \frac{1}{5\ \mu\text{F}} + \frac{1}{10\ \mu\text{F}} = 0.50 + 0.20 + 0.10 = 0.80\ \mu\text{F}^{-1} \implies C_{\text{eq}} = 1.25\ \mu\text{F}$
>
> Maximum permissible charge on each capacitor:
> $Q_{\max,1} = (2\ \mu\text{F})(200\text{ V}) = 400\ \mu\text{C}$
> $Q_{\max,2} = (5\ \mu\text{F})(500\text{ V}) = 2{,}500\ \mu\text{C}$
> $Q_{\max,3} = (10\ \mu\text{F})(100\text{ V}) = 1{,}000\ \mu\text{C}$
>
> $C_1$ has the smallest charge capacity ($400\ \mu\text{C}$), so **$C_1$ breaks down first**.
> Maximum applied voltage: $V_{\max} = \frac{Q_{\max,1}}{C_{\text{eq}}} = \frac{400\ \mu\text{C}}{1.25\ \mu\text{F}} = 320.0\text{ V}$
> Total energy stored at breakdown: $W = \frac{1}{2} C_{\text{eq}} V_{\max}^2 = \frac{1}{2}(1.25 \times 10^{-6}\text{ F})(320\text{ V})^2 = 0.0640\text{ J} = 64.0\text{ mJ}$
>
> > [!success] Answer
> > (a) $C = 67.95\text{ pF}$, $Q = 0.340\ \mu\text{C}$, $E_1 = 0.698\text{ MV/m}$, $E_2 = 1.744\text{ MV/m}$, $E_3 = 2.558\text{ MV/m}$; (b) $C_1$ ($2\ \mu\text{F}$) fails first at $V_{\max} = 320\text{ V}$ with $W = 64.0\text{ mJ}$.

> [!example] Worked Example 5. Charge sharing energy loss and RC transient with initial charge
> **(a)** A $6\ \mu\text{F}$ capacitor charged to $200\text{ V}$ is connected in parallel (like-to-like polarity) with a $4\ \mu\text{F}$ capacitor previously charged to $50\text{ V}$. Find the final common voltage and the energy lost during redistribution.
> **(b)** A $25\ \mu\text{F}$ capacitor with an initial voltage $v_C(0^-) = 20\text{ V}$ is switched at $t = 0$ onto a linear DC network whose Thevenin equivalent is $V_{\text{th}} = 100\text{ V}$ and $R_{\text{th}} = 4\text{ k}\Omega$. Find the time constant $\tau$, the capacitor voltage and current at $t = 0.15\text{ s}$, and the time required for $v_C(t)$ to reach $80\text{ V}$.
> *(Theraja Ch. 5, pp. 240-252)*
>
> **Basis:** Ideal capacitors; negligible dielectric leakage; constant $R_{\text{th}}$ for $t > 0$.
>
> **(a) Charge sharing and energy dissipated**
> $Q_T = C_1 V_1 + C_2 V_2 = (6\ \mu\text{F})(200\text{ V}) + (4\ \mu\text{F})(50\text{ V}) = 1{,}200\ \mu\text{C} + 200\ \mu\text{C} = 1{,}400\ \mu\text{C}$
> $V_f = \frac{Q_T}{C_1 + C_2} = \frac{1{,}400\ \mu\text{C}}{6\ \mu\text{F} + 4\ \mu\text{F}} = 140.0\text{ V}$
>
> Initial and final stored energy:
> $W_i = \frac{1}{2}(6 \times 10^{-6}\text{ F})(200\text{ V})^2 + \frac{1}{2}(4 \times 10^{-6}\text{ F})(50\text{ V})^2 = 0.120\text{ J} + 0.005\text{ J} = 0.125\text{ J} = 125.0\text{ mJ}$
> $W_f = \frac{1}{2}(10 \times 10^{-6}\text{ F})(140\text{ V})^2 = 0.098\text{ J} = 98.0\text{ mJ}$
> $\Delta W = W_i - W_f = 125.0\text{ mJ} - 98.0\text{ mJ} = 27.0\text{ mJ}$
>
> Cross-check with closed-form loss formula:
> $\Delta W = \frac{1}{2}\left(\frac{(6\ \mu\text{F})(4\ \mu\text{F})}{6\ \mu\text{F} + 4\ \mu\text{F}}\right)(200\text{ V} - 50\text{ V})^2 = \frac{1}{2}(2.4 \times 10^{-6}\text{ F})(150\text{ V})^2 = 0.0270\text{ J} = 27.0\text{ mJ}$
>
> **(b) Complete RC transient from nonzero initial voltage**
> $\tau = R_{\text{th}} C = (4 \times 10^3\ \Omega)(25 \times 10^{-6}\text{ F}) = 0.100\text{ s}$
> Since $v_C(0^+) = 20\text{ V}$ and $v_C(\infty) = 100\text{ V}$:
> $v_C(t) = 100 + (20 - 100)e^{-t/0.100} = 100 - 80 e^{-10t}\text{ V}$
>
> At $t = 0.15\text{ s}$:
> $v_C(0.15\text{ s}) = 100 - 80 e^{-1.5} = 100 - 80(0.22313) = 82.15\text{ V}$
> $i_C(0^+) = \frac{100\text{ V} - 20\text{ V}}{4\text{ k}\Omega} = 20.0\text{ mA}$
> $i_C(0.15\text{ s}) = (20.0\text{ mA}) e^{-1.5} = 4.46\text{ mA}$
>
> Time to reach $v_C(t) = 80\text{ V}$:
> $80 = 100 - 80 e^{-t/0.100} \implies e^{-t/0.100} = \frac{20}{80} = 0.25$
> $t = -0.100 \ln(0.25) = (0.100\text{ s})(1.3863) = 0.1386\text{ s}$
>
> > [!success] Answer
> > (a) $V_f = 140.0\text{ V}$, $\Delta W = 27.0\text{ mJ}$; (b) $\tau = 0.100\text{ s}$, $v_C(0.15\text{ s}) = 82.15\text{ V}$, $i_C(0.15\text{ s}) = 4.46\text{ mA}$, $t_{80\text{ V}} = 0.1386\text{ s}$.

---

## 4. Inductors, mutual inductance, coupled coils, and RL transients

Where a capacitor opposes abrupt changes in **voltage** by storing energy in an electric field, an **inductor** opposes abrupt changes in **current** by storing energy in a magnetic field ($W_L = \frac{1}{2} L I^2$). In real transformers, ignition coils, and multi-winding relays, two coils share the same magnetic flux path so changing the current in one coil induces a voltage in the second. *(Theraja Ch. 7, pp. 297-314)*

> [!tip] Quick fact
> - **Dynamically vs. statically induced emf:** Moving a conductor of length $\ell$ at speed $v$ across flux density $B$ at angle $\theta$ induces **dynamically induced emf** $e = B \ell v \sin\theta$ (generators); a stationary coil in a changing flux produces **statically induced emf** $e = -N \frac{d\Phi}{dt}$ (transformers and inductors).
> - **Mutual inductance and coupling:** $M = k \sqrt{L_1 L_2}$, where $0 \le k \le 1$ is the coefficient of coupling ($k \approx 0.95\text{ to }0.99$ in iron-core transformers; $k < 0.5$ in air-core coils).
> - **Series coupled coils:** $L_{\text{eq}} = L_1 + L_2 + 2M$ (series-aiding) or $L_{\text{eq}} = L_1 + L_2 - 2M$ (series-opposing). Subtracting the two gives $M = \frac{L_{\text{aid}} - L_{\text{opp}}}{4}$.
> - **Inductive kickback:** Opening a switch in series with a energized inductor forces $di/dt \to -\infty$, generating a large reverse voltage spike $v_L = L\,di/dt$ that arcs across contacts unless clamped by a freewheeling diode or discharge resistor.

### 4.1 Mutual inductance, coupling coefficient, and dot convention

> [!info] Mutual inductance ($M$) and coefficient of coupling ($k$)
> **Mutual inductance** ($M$, in henrys, $\text{H}$) is the property of two magnetically coupled coils whereby a changing current in coil 1 induces an emf in coil 2: $e_2 = M \frac{di_1}{dt}$.
>
> If fraction $k$ of the flux from coil 1 links coil 2 (and vice versa in a linear medium), then $M = \frac{N_2 \Phi_{12}}{I_1} = k \sqrt{L_1 L_2}$, where the dimensionless **coefficient of coupling** $k$ lies between $0$ (no shared flux) and $1$ (perfect flux linkage).
>
> *(Theraja Ch. 7, pp. 306-310)*

When two coupled coils are wired in series so both carry the same current $i$, their magnetic fluxes either reinforce or oppose each other depending on winding orientation. Circuit schematics summarize the physical winding sense using the **dot convention**:

- **Series-aiding (cumulatively coupled):** The current enters the **dotted** terminal of both coils (or leaves the dotted terminal of both). The fluxes reinforce, and total inductance increases by $+2M$:

$$L_{\text{aid}} = L_1 + L_2 + 2M$$

- **Series-opposing (differentially coupled):** The current enters the dotted terminal of one coil and the undotted terminal of the other. The fluxes oppose, and total inductance decreases by $-2M$:

$$L_{\text{opp}} = L_1 + L_2 - 2M$$

For two coupled coils wired in **parallel**, the equivalent inductance is $L_{\text{par}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$, taking the minus sign in the denominator for parallel-aiding and the plus sign for parallel-opposing. *(Theraja Ch. 7, pp. 311-314)*

### 4.2 Complete first-order RL transients and inductive kickback

Inductor current cannot jump instantaneously ($i_L(0^+) = i_L(0^-)$) because a step change in current requires infinite voltage $v_L = L\,di/dt$. Reducing the resistive network seen by the inductor for $t > 0$ to its Thevenin equivalent $(V_{\text{th}}, R_{\text{th}})$ produces the exact dual of the RC equation:

$$i_L(t) = i_L(\infty) + \left[i_L(0^+) - i_L(\infty)\right] e^{-t/\tau}, \qquad \tau = \frac{L}{R_{\text{th}}}$$

When a mechanical switch disconnects a DC relay coil (resistance $R_{\text{coil}}$, inductance $L$, carrying steady current $I_0$) and routes it through a protective discharge resistor $R_{\text{dis}}$, the total loop resistance becomes $R_{\text{off}} = R_{\text{coil}} + R_{\text{dis}}$ and the decay time constant shrinks to $\tau_{\text{off}} = L / R_{\text{off}}$. Because the current must stay equal to $I_0$ at the instant of switching ($t = 0^+$), Ohm's law forces the terminal voltage across the coil (and across $R_{\text{dis}}$) to reverse polarity and spike to $V_{\text{spike}} = I_0 R_{\text{dis}}$. Making $R_{\text{dis}}$ very large (like an open air gap) makes $V_{\text{spike}}$ huge enough to arc across switch contacts and puncture insulation; placing a **freewheeling (flyback) diode** across the coil clamps the reverse spike to roughly $0.7\text{ V}$ while letting the stored magnetic energy $\frac{1}{2} L I_0^2$ dissipate safely inside $R_{\text{coil}}$. *(Theraja Ch. 7, pp. 304-306; Ch. 22, pp. 823-826)*

![[dc-net-04-coupled-inductors-rl-transient.webp|480]]
*Figure 4.1: (a) Dot convention for series-aiding ($L_1 + L_2 + 2M$) and series-opposing ($L_1 + L_2 - 2M$) coupled inductors (Worked Example 6a); (b) relay-coil current growth ($\tau_{\text{on}} = 20\text{ ms}$) and fast discharge ($\tau_{\text{off}} = 2\text{ ms}$) showing the $-216\text{ V}$ inductive kickback voltage spike across the coil terminals (Worked Example 6b). (Theraja Ch. 7, Ex. 7.28, p. 312)*

> [!example] Worked Example 6. Coupled coils and RL relay-coil kickback transient
> **(a)** The combined inductance of two magnetically coupled coils connected in series is $0.60\text{ H}$ when aiding and $0.10\text{ H}$ when opposing. If one isolated coil has self-inductance $L_1 = 0.20\text{ H}$, find the mutual inductance $M$, the second coil's self-inductance $L_2$, and the coefficient of coupling $k$. *(Theraja Ch. 7, Ex. 7.28, p. 312)*
> **(b)** An industrial DC relay coil has inductance $L = 0.40\text{ H}$ and winding resistance $R_{\text{coil}} = 20\ \Omega$. It is switched onto a $24\text{ V}$ DC supply at $t = 0$. Find the steady-state current $I_{\text{ss}}$, the energization time constant $\tau_{\text{on}}$, and the current at $t = 20\text{ ms}$. After reaching steady state, the supply is disconnected and the coil is routed across a $180\ \Omega$ discharge resistor. Find the decay time constant $\tau_{\text{off}}$ and the initial terminal kickback voltage across the coil. *(Theraja Ch. 7, pp. 304-306)*
>
> **Basis:** Linear magnetic cores (constant $L$ and $M$); ideal switching; zero initial current at $t = 0$.
>
> **(a) Coupled coils in series**
> $L_{\text{aid}} = L_1 + L_2 + 2M = 0.60\text{ H} \quad \text{(Eq. 1)}$
> $L_{\text{opp}} = L_1 + L_2 - 2M = 0.10\text{ H} \quad \text{(Eq. 2)}$
>
> Subtract Eq. 2 from Eq. 1:
> $4M = 0.60\text{ H} - 0.10\text{ H} = 0.50\text{ H} \implies M = \frac{0.50\text{ H}}{4} = 0.125\text{ H}$
>
> Add Eq. 1 and Eq. 2:
> $2(L_1 + L_2) = 0.70\text{ H} \implies L_1 + L_2 = 0.35\text{ H}$
> $L_2 = 0.35\text{ H} - 0.20\text{ H} = 0.150\text{ H}$
>
> Coefficient of coupling:
> $k = \frac{M}{\sqrt{L_1 L_2}} = \frac{0.125\text{ H}}{\sqrt{(0.20\text{ H})(0.150\text{ H})}} = \frac{0.125}{\sqrt{0.0300}} = \frac{0.125}{0.17321} = 0.7217$
>
> **(b) Relay-coil growth and kickback discharge**
> Energization ($t \ge 0$):
> $I_{\text{ss}} = \frac{V_{\text{dc}}}{R_{\text{coil}}} = \frac{24\text{ V}}{20\ \Omega} = 1.200\text{ A}$
> $\tau_{\text{on}} = \frac{L}{R_{\text{coil}}} = \frac{0.40\text{ H}}{20\ \Omega} = 0.020\text{ s} = 20.0\text{ ms}$
> $i_L(20\text{ ms}) = I_{\text{ss}}\left(1 - e^{-20\text{ ms} / 20\text{ ms}}\right) = (1.200\text{ A})(1 - e^{-1}) = (1.200\text{ A})(0.63212) = 0.7585\text{ A}$
>
> Discharge across $R_{\text{dis}} = 180\ \Omega$:
> Total loop resistance: $R_{\text{off}} = R_{\text{coil}} + R_{\text{dis}} = 20\ \Omega + 180\ \Omega = 200\ \Omega$
> $\tau_{\text{off}} = \frac{L}{R_{\text{off}}} = \frac{0.40\text{ H}}{200\ \Omega} = 0.0020\text{ s} = 2.00\text{ ms}$
> Because $i_L$ remains $1.200\text{ A}$ at the instant of switching, the reverse terminal voltage across the coil equals the voltage across $R_{\text{dis}}$:
> $V_{\text{spike}} = I_{\text{ss}} R_{\text{dis}} = (1.200\text{ A})(180\ \Omega) = 216.0\text{ V}$ (nine times the $24\text{ V}$ supply; internal $|L\,di/dt| = I_{\text{ss}} R_{\text{off}} = 240.0\text{ V}$).
>
> > [!success] Answer
> > (a) $M = 0.125\text{ H}$, $L_2 = 0.150\text{ H}$, $k = 0.722$; (b) $I_{\text{ss}} = 1.200\text{ A}$, $\tau_{\text{on}} = 20.0\text{ ms}$, $i_L(20\text{ ms}) = 0.759\text{ A}$, $\tau_{\text{off}} = 2.00\text{ ms}$, $V_{\text{spike}} = 216\text{ V}$.

---

## 5. Composite and air-gap magnetic circuits, core losses, and magnetic force

A closed uniform iron ring without a break (treated in [[Electrical fundamentals & circuits]]) is only a starting point. Every real motor, generator, relay, and lifting electromagnet has an **air gap** so the rotor or armature can move, and real cores consist of insulated steel laminations rather than solid iron blocks. Cutting even a $1\text{ mm}$ air gap into an iron core dominates the reluctance budget because air has relative permeability $\mu_r = 1$ compared to $\mu_r \approx 500\text{ to }5{,}000$ in electrical steel. *(Theraja Ch. 6, pp. 266-285)*

> [!tip] Quick fact
> - **Air-gap dominance:** Because $\mathcal{R}_m = \frac{\ell}{\mu_0 \mu_r A}$, a $1\text{ mm}$ air gap ($\mu_r = 1$) has the same magnetic reluctance as **$1{,}000\text{ mm}$ ($1\text{ m}$)** of steel with $\mu_r = 1{,}000$.
> - **Leakage factor ($\lambda$):** $\lambda = \frac{\Phi_{\text{iron}}}{\Phi_{\text{gap}}} > 1$ (typically $1.10\text{ to }1.25$). The coil must drive the **larger** total flux $\Phi_{\text{iron}} = \lambda \Phi_{\text{gap}}$ through the iron core.
> - **Stacking factor ($k_s$):** Laminated cores include thin varnish insulation between steel sheets, so net iron cross-section is $A_{\text{iron}} = k_s A_{\text{gross}}$ (typically $0.90\text{ to }0.95$).
> - **Electromagnet lifting force:** $F = \frac{B^2 A}{2 \mu_0}$ per pole face (multiply by $2$ for a two-pole horseshoe lifting magnet).

### 5.1 Series air-gap circuits, leakage, fringing, and parallel cores

In a **composite series magnetic circuit** made of multiple materials and an air gap, the total magnetomotive force required equals the sum of the ampere-turn drops around the closed magnetic path (magnetic KVL):

$$\mathcal{F}_{\text{total}} = NI = \sum_k H_k \ell_k = \Phi_i \mathcal{R}_i + \Phi_g \mathcal{R}_g = \frac{\Phi_i \ell_i}{\mu_0 \mu_r A_{\text{iron}}} + \frac{\Phi_g \ell_g}{\mu_0 A_{\text{gap}}}$$

Three practical engineering effects separate real cores from idealized rings:

- **Magnetic leakage ($\lambda$):** Unlike electric current confined to copper wire surrounded by near-perfect air insulation, air conducts magnetic flux with permeability $\mu_0$. Some flux lines jump across the core window instead of crossing the useful air gap. Thus the core carries $\Phi_i = \lambda \Phi_g$, where $\lambda > 1$.
- **Fringing:** Magnetic flux lines repel laterally and bulge outward as they cross an air gap, increasing the effective gap area $A_{\text{gap}}$ slightly above the gross core area $A_{\text{gross}}$ and lowering the gap flux density $B_g = \Phi_g / A_{\text{gap}}$. (When a problem states "neglect fringing", set $A_{\text{gap}} = A_{\text{gross}}$ while still applying the stacking factor to the laminated iron: $A_{\text{iron}} = k_s A_{\text{gross}}$.)
- **Parallel magnetic circuits (three-limb cores):** In a symmetric three-limb transformer or contactor core with the coil wound on the central limb, the central flux splits equally into the two outer limbs ($\Phi_{\text{center}} = \Phi_{\text{left}} + \Phi_{\text{right}}$, magnetic KCL). Because the two outer limbs are in parallel across the same mmf drop, you only sum the mmf around **one** closed loop (central limb plus one outer limb), never both outer limbs together. *(Theraja Ch. 6, pp. 270-281)*

### 5.2 Magnetic energy density and electromagnet pulling force

A magnetic field of flux density $B$ in air stores energy per unit volume equal to $w_m = \frac{1}{2} B H = \frac{B^2}{2 \mu_0}$ ($\text{J/m}^3$). Consider pulling two magnetized pole faces of area $A$ apart by a small distance $dx$ while holding flux $\Phi = BA$ constant. The mechanical work done ($F\,dx$) equals the increase in air-gap magnetic energy ($w_m A\,dx$), giving the **pulling (lifting) force per pole face**:

$$F = \frac{B^2 A}{2 \mu_0}$$

Because $F$ scales with $B^2$, doubling the air-gap flux density quadruples the lifting force of an electromagnetic crane or solenoid plunger. *(Theraja Ch. 6, pp. 286-288)*

### 5.3 Hysteresis and eddy-current core losses

When an iron core carries alternating flux (as in transformers and AC motors), two distinct iron losses heat the core:

1. **Hysteresis loss ($P_h$):** Energy spent realigning magnetic domains every AC cycle. It equals the $B$–$H$ loop area per unit volume multiplied by core volume $V$ and frequency $f$, and follows **Steinmetz's empirical law**:

$$P_h = \left(\text{Area}_{B\text{-}H}\right) V f = \eta B_{\max}^{1.6} f V$$

where $\eta$ is the Steinmetz hysteresis coefficient ($\text{J/m}^3$ at $1\text{ T}$).
2. **Eddy-current loss ($P_e$):** Changing magnetic flux induces circulating voltages inside the conductive iron core itself, driving local swirl currents that produce $I^2 R$ heat:

$$P_e = k_e B_{\max}^2 f^2 t^2 V$$

Because eddy-current loss varies as the **square of lamination thickness $t$**, electrical machines and transformers stack thin insulated sheets of **silicon steel** ($0.3\text{ to }0.5\text{ mm}$ thick). Adding $3\text{ to }4\%$ silicon raises electrical resistivity (cutting $P_e$) while narrowing the $B$–$H$ loop (cutting $P_h$). *(Theraja Ch. 8, pp. 317-332)*

![[dc-net-05-airgap-magnetic-circuit-mmf.webp|480]]
*Figure 5.1: (a) Laminated soft-iron ring with a $1\text{ mm}$ radial air gap showing fringing and series reluctance model (Worked Example 7); (b) comparison of path-length share ($99.9\%$ iron vs. $0.1\%$ air gap) against mmf drop share ($51.6\%$ iron vs. $48.4\%$ air gap). (Theraja Ch. 6, Ex. 6.13, p. 274)*

> [!example] Worked Example 7. Composite air-gap magnetic circuit and electromagnet pulling force
> A laminated soft-iron ring of relative permeability $\mu_r = 1{,}000$ has a mean circumference of $800\text{ mm}$ and gross cross-sectional area $A_{\text{gross}} = 500\text{ mm}^2$. A radial air gap of width $\ell_g = 1\text{ mm}$ is cut in the ring, which is wound with $N = 1{,}000$ turns. Neglecting fringing, take a leakage factor $\lambda = 1.2$ and a lamination stacking factor $k_s = 0.9$.
> **(a)** Calculate the exciting current $I$ required to establish a useful air-gap flux $\Phi_g = 0.50\text{ mWb}$.
> **(b)** Calculate the percentage of total ampere-turns consumed by the $1\text{ mm}$ air gap.
> **(c)** Calculate the magnetic pulling force across the air gap.
> *(Theraja Ch. 6, Ex. 6.13, p. 274; pp. 286-288)*
>
> **Basis:** Constant $\mu_r = 1{,}000$; $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$; iron path length taken as $\ell_i = 800\text{ mm}$ per textbook convention;[^airgap-len] fringing neglected ($A_g = A_{\text{gross}}$).
>
> **(a) Reluctances, ampere-turns, and exciting current**
> Convert geometry and flux to SI:
> $\ell_g = 1.0 \times 10^{-3}\text{ m}$, $\ell_i = 0.800\text{ m}$
> $A_g = 500\text{ mm}^2 = 5.0 \times 10^{-4}\text{ m}^2$
> $A_{\text{iron}} = k_s A_{\text{gross}} = (0.9)(5.0 \times 10^{-4}\text{ m}^2) = 4.5 \times 10^{-4}\text{ m}^2$
> $\Phi_g = 0.50 \times 10^{-3}\text{ Wb}$
> $\Phi_i = \lambda \Phi_g = (1.2)(0.50 \times 10^{-3}\text{ Wb}) = 0.60 \times 10^{-3}\text{ Wb}$
>
> Reluctance of air gap and laminated iron:
> $\mathcal{R}_g = \frac{\ell_g}{\mu_0 A_g} = \frac{1.0 \times 10^{-3}\text{ m}}{(4\pi \times 10^{-7}\text{ H/m})(5.0 \times 10^{-4}\text{ m}^2)} = 1{,}591{,}549\text{ A-t/Wb}$
> $\mathcal{R}_i = \frac{\ell_i}{\mu_0 \mu_r A_{\text{iron}}} = \frac{0.800\text{ m}}{(4\pi \times 10^{-7}\text{ H/m})(1{,}000)(4.5 \times 10^{-4}\text{ m}^2)} = 1{,}414{,}711\text{ A-t/Wb}$
>
> Ampere-turns required for each section:
> $\mathcal{F}_g = \Phi_g \mathcal{R}_g = (0.50 \times 10^{-3}\text{ Wb})(1{,}591{,}549\text{ A-t/Wb}) = 795.77\text{ A-t}$
> $\mathcal{F}_i = \Phi_i \mathcal{R}_i = (0.60 \times 10^{-3}\text{ Wb})(1{,}414{,}711\text{ A-t/Wb}) = 848.83\text{ A-t}$
> $\mathcal{F}_{\text{total}} = \mathcal{F}_g + \mathcal{F}_i = 795.77 + 848.83 = 1{,}644.60\text{ A-t}$
> $I = \frac{\mathcal{F}_{\text{total}}}{N} = \frac{1{,}644.60\text{ A-t}}{1{,}000\text{ turns}} = 1.645\text{ A}$
>
> **(b) Air-gap mmf share**
> $\% \mathcal{F}_g = \frac{795.77\text{ A-t}}{1{,}644.60\text{ A-t}} \times 100\% = 48.39\%$ (nearly half the total mmf is spent across $0.12\%$ of the path length).
>
> **(c) Magnetic pulling force across the air gap**
> $B_g = \frac{\Phi_g}{A_g} = \frac{0.50 \times 10^{-3}\text{ Wb}}{5.0 \times 10^{-4}\text{ m}^2} = 1.000\text{ T}$
> $F = \frac{B_g^2 A_g}{2 \mu_0} = \frac{(1.000\text{ T})^2 (5.0 \times 10^{-4}\text{ m}^2)}{2(4\pi \times 10^{-7}\text{ H/m})} = 198.94\text{ N}$
>
> > [!success] Answer
> > (a) $\mathcal{F}_{\text{total}} = 1{,}645\text{ A-t}$, $I = 1.645\text{ A}$; (b) air gap consumes $48.4\%$ of total mmf; (c) $B_g = 1.00\text{ T}$, $F = 198.9\text{ N}$.

> [!example] Worked Example 8. Hysteresis loss from $B$–$H$ loop area and Steinmetz scaling
> **(a)** The hysteresis loop of a sheet-steel specimen subjected to a peak flux density $B_{\max} = 1.3\text{ T}$ has an area of $93\text{ cm}^2$ when plotted to scales of $1\text{ cm} = 0.1\text{ T}$ ($y$-axis) and $1\text{ cm} = 50\text{ A-t/m}$ ($x$-axis). Find the hysteresis power loss in watts for $1{,}500\text{ cm}^3$ of this steel operated at $f = 65\text{ Hz}$ and $B_{\max} = 1.3\text{ T}$. *(Theraja Ch. 8, Ex. 8.1, p. 322)*
> **(b)** Using Steinmetz's law ($P_h \propto B_{\max}^{1.6} f$), estimate the hysteresis loss if the same core operates at Philippine grid frequency $f_2 = 60\text{ Hz}$ and reduced peak flux density $B_{\max,2} = 1.0\text{ T}$. *(Theraja Ch. 8, pp. 320-325)*
>
> **Basis:** Uniform flux density throughout the core volume; Steinmetz exponent $1.6$.
>
> **(a) Hysteresis loss from loop area**
> Energy loss per cubic meter per cycle:
> $w_h = (\text{Loop area})(\text{B-scale})(\text{H-scale}) = (93\text{ cm}^2)(0.1\text{ T/cm})(50\text{ A-t/(m}\cdot\text{cm)}) = 465.0\text{ J/(m}^3\cdot\text{cycle)}$
>
> Convert volume to $\text{m}^3$:
> $V = 1{,}500\text{ cm}^3 \times 10^{-6}\text{ m}^3/\text{cm}^3 = 1.50 \times 10^{-3}\text{ m}^3$
>
> Total hysteresis power loss at $65\text{ Hz}$:
> $P_{h1} = w_h V f_1 = \left(465.0\text{ J/(m}^3\cdot\text{cycle)}\right)(1.50 \times 10^{-3}\text{ m}^3)(65\text{ cycles/s}) = 45.34\text{ W}$
>
> **(b) Steinmetz scaling to $60\text{ Hz}$ and $1.0\text{ T}$**
> $P_{h2} = P_{h1} \left(\frac{B_{\max,2}}{B_{\max,1}}\right)^{1.6} \left(\frac{f_2}{f_1}\right)$
> $P_{h2} = (45.3375\text{ W}) \left(\frac{1.0\text{ T}}{1.3\text{ T}}\right)^{1.6} \left(\frac{60\text{ Hz}}{65\text{ Hz}}\right) = (45.3375\text{ W})(0.65702)(0.92308) = 27.50\text{ W}$
>
> > [!success] Answer
> > (a) $w_h = 465\text{ J/(m}^3\cdot\text{cycle)}$, $P_{h1} = 45.3\text{ W}$; (b) $P_{h2} = 27.5\text{ W}$.

---

## 6. Self-checks

> [!question]- 1. A DC circuit has 4 nodes (including ground) and 6 branches, with 2 current sources and 1 voltage source. Would Nodal or Mesh analysis require fewer equations, and why?
> > [!success]- Answer
> > Both yield $n - 1 = 3$ nodal equations and $b - n + 1 = 3$ mesh equations before counting sources, but **Nodal analysis** is simpler if the voltage source connects to ground (reducing the system to 2 equations) and current sources enter the right-hand vector directly without creating supermeshes.

> [!question]- 2. In a circuit with two independent voltage sources, source 1 alone delivers $4\text{ W}$ to a $4\ \Omega$ resistor and source 2 alone delivers $9\text{ W}$ to the same resistor (with currents in the same direction). What is the true power dissipated in the resistor when both sources act together?
> > [!success]- Answer
> > Find the currents first: $I_1 = \sqrt{4/4} = 1\text{ A}$ and $I_2 = \sqrt{9/4} = 1.5\text{ A}$. Since they aid, $I = 1 + 1.5 = 2.5\text{ A}$, so $P = (2.5)^2 (4) = 25\text{ W}$ (not $4 + 9 = 13\text{ W}$).

> [!question]- 3. Why can a Thevenin resistance $R_{\text{th}}$ never be found solely by shorting voltage sources and opening current sources when a dependent source is present?
> > [!success]- Answer
> > A dependent source responds to internal branch currents or voltages even when all independent sources are turned off, so it alters the effective resistance seen at the terminals. You must keep dependent sources active and use either $R_{\text{th}} = V_{\text{oc}} / I_{\text{sc}}$ or an external test source $V_{\text{test}} / I_{\text{test}}$.

> [!question]- 4. Two series capacitors ($1\ \mu\text{F}$ and $9\ \mu\text{F}$) are connected across $100\text{ V}$ DC. Which capacitor holds the larger voltage, and what is it?
> > [!success]- Answer
> > The smaller capacitor ($1\ \mu\text{F}$) holds the larger voltage because series capacitors share the same charge $Q = C_1 V_1 = C_2 V_2$. Here $V_1 = (100\text{ V})\frac{9}{1 + 9} = 90\text{ V}$ and $V_2 = 10\text{ V}$.

> [!question]- 5. Two identical $10\ \mu\text{F}$ capacitors are wired in parallel after one is charged to $100\text{ V}$ and the other is uncharged. What fraction of the initial electrostatic energy is lost?
> > [!success]- Answer
> > Exactly **$50\%$** is lost. Final voltage drops to $50\text{ V}$; initial energy is $\frac{1}{2}(10\ \mu\text{F})(100)^2 = 50\text{ mJ}$, while final energy is $\frac{1}{2}(20\ \mu\text{F})(50)^2 = 25\text{ mJ}$. The missing $25\text{ mJ}$ dissipates as heat and spark in the connecting leads.

> [!question]- 6. Two coupled coils have $L_1 = 40\text{ mH}$ and $L_2 = 90\text{ mH}$. Can their mutual inductance $M$ equal $70\text{ mH}$?
> > [!success]- Answer
> > No. The maximum physically possible mutual inductance occurs at $k = 1$: $M_{\max} = \sqrt{(40\text{ mH})(90\text{ mH})} = 60\text{ mH}$. A value of $70\text{ mH}$ implies $k > 1$, which violates conservation of energy.

> [!question]- 7. Why does cutting a $0.5\text{ mm}$ air gap into a transformer core drastically reduce its self-inductance $L$ while preventing magnetic saturation under DC bias?
> > [!success]- Answer
> > The air gap adds a large linear reluctance $\mathcal{R}_g = \ell_g / (\mu_0 A)$ in series with the small iron reluctance, which lowers $L = N^2 / (\mathcal{R}_i + \mathcal{R}_g)$. Because air never saturates, the higher total reluctance lets the coil carry much larger DC current before the iron core reaches its saturation flux density $B_{\text{sat}}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Parallel batteries, multi-loop circuits, and unbalanced bridges
- **Spot it:** Two or more voltage/current sources feeding a shared load, or a 5-resistor diamond bridge asking for diagonal detector current $I_G$ or maximum detector power.
- **3-Minute Steps:**
  1. For parallel batteries feeding one load, apply **Nodal analysis** (1 equation) or **Millman's theorem**: $V_L = \frac{\sum E_k / R_k}{\sum 1 / R_k}$.
  2. For a diagonal bridge resistor $R_G$, remove $R_G$, compute the two independent divider voltages $V_B$ and $V_D$, get $V_{\text{th}} = V_B - V_D$ and $R_{\text{th}} = (R_1 \parallel R_3) + (R_2 \parallel R_4)$, then $I_G = V_{\text{th}} / (R_{\text{th}} + R_G)$.
  3. For maximum power to $R_G$, set $R_{G,\text{opt}} = R_{\text{th}}$ and compute $P_{\max} = V_{\text{th}}^2 / (4 R_{\text{th}})$.
- **Traps & conventions:** Do not forget the sign of $I_B = (E_B - V_L)/r_B$; a negative result means charging current. Never add partial powers when using Superposition.
- **Sanity check:** In an unbalanced bridge, $V_{\text{th}}$ must be strictly smaller than the supply voltage $V_s$, and $I_G$ drops to zero whenever $R_1 R_4 = R_2 R_3$.

### Pattern 2: Composite dielectrics and series capacitor breakdown
- **Spot it:** Parallel plates with 2 or 3 dielectric layers of different $\varepsilon_r$, or series capacitors with individual voltage ratings asking "which fails first" or "maximum safe voltage."
- **3-Minute Steps:**
  1. Composite plates: compute $C = \varepsilon_0 A / \sum (d_k / \varepsilon_{rk})$, then $Q = CV$, $D = Q/A$, and $E_k = D / (\varepsilon_0 \varepsilon_{rk})$.
  2. Series breakdown: compute $Q_{\max,k} = C_k V_{\text{rated},k}$ for every capacitor; pick the **smallest** $Q_{\min}$; compute $C_{\text{eq}}$ in series; then $V_{\max} = Q_{\min} / C_{\text{eq}}$.
- **Traps & conventions:** Never sum the individual breakdown voltages ($V_1 + V_2 + V_3$) as the safe limit unless all capacitors have identical $Q_{\max}$. Convert $\text{cm}^2$ to $\text{m}^2$ ($\times 10^{-4}$) and $\text{mm}$ to $\text{m}$ ($\times 10^{-3}$) before substituting $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$.
- **Sanity check:** For composite plates, verify $\sum E_k d_k = V_{\text{applied}}$ and confirm the lowest-$\varepsilon_r$ layer has the highest $E_k$.

### Pattern 3: Charge sharing and complete first-order RC/RL transients
- **Spot it:** Two charged capacitors switched in parallel, or an RC/RL circuit switched at $t = 0$ with initial voltage $v_C(0^-)$ or current $i_L(0^-)$ and multiple resistors.
- **3-Minute Steps:**
  1. Charge sharing: $V_f = \frac{C_1 V_1 + C_2 V_2}{C_1 + C_2}$ (use minus sign if connected opposite polarity); $\Delta W = \frac{1}{2}\frac{C_1 C_2}{C_1 + C_2}(V_1 - V_2)^2$.
  2. Transients: find $x(0^+)$ from steady state before switching (capacitor open, inductor short), find $x(\infty)$ and $R_{\text{th}}$ seen by $C$ or $L$ after switching, compute $\tau = R_{\text{th}} C$ or $\tau = L / R_{\text{th}}$, and plug into $x(t) = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$.
- **Traps & conventions:** Always use **$R_{\text{th}}$ after switching** in $\tau$, not the pre-switch resistance. For RL discharge, total loop resistance includes both the coil resistance and the external discharge resistor.
- **Sanity check:** At $t = 0^+$, your formula must return $x(0^+)$; at $t = 5\tau$, it must be within $1\%$ of $x(\infty)$.

### Pattern 4: Coupled coils (series aiding vs. opposing)
- **Spot it:** Two inductors that share mutual inductance $M$ or coupling factor $k$ in series-aiding or series-opposing connection.
- **3-Minute Steps:**
  1. Write $L_{\text{aid}} = L_1 + L_2 + 2M$ and $L_{\text{opp}} = L_1 + L_2 - 2M$.
  2. Solve directly: $M = \frac{L_{\text{aid}} - L_{\text{opp}}}{4}$ and $L_1 + L_2 = \frac{L_{\text{aid}} + L_{\text{opp}}}{2}$.
  3. Find coupling coefficient $k = M / \sqrt{L_1 L_2}$.
- **Traps & conventions:** Dividing $(L_{\text{aid}} - L_{\text{opp}})$ by $2$ instead of $4$ is the most frequent error (each coil gets $+M$ or $-M$, so the difference is $4M$).
- **Sanity check:** $k$ must satisfy $0 \le k \le 1$, and $L_{\text{opp}}$ must always be non-negative.

### Pattern 5: Air-gap magnetic circuits, lifting force, and hysteresis loss
- **Spot it:** Iron core with an air gap (often with leakage factor $\lambda$ and stacking factor $k_s$), electromagnet lifting weight, or $B$–$H$ loop area / Steinmetz core loss.
- **3-Minute Steps:**
  1. Set $A_{\text{iron}} = k_s A_{\text{gross}}$, $A_g = A_{\text{gross}}$ (unless fringing is specified), and $\Phi_i = \lambda \Phi_g$.
  2. Compute $\mathcal{F}_g = \frac{\Phi_g \ell_g}{\mu_0 A_g}$ and $\mathcal{F}_i = \frac{\Phi_i \ell_i}{\mu_0 \mu_r A_{\text{iron}}}$, then $I = (\mathcal{F}_g + \mathcal{F}_i)/N$.
  3. Lifting force: $F = \frac{B_g^2 A_g}{2\mu_0}$ per pole face (multiply by $2$ for a two-pole magnet).
  4. Hysteresis: $P_h = (\text{Area}_{\text{cm}^2} \cdot s_B \cdot s_H) V f$, and Steinmetz scaling gives $P_{h2}/P_{h1} = (B_2/B_1)^{1.6}(f_2/f_1)$.
- **Traps & conventions:** Do not apply the stacking factor $k_s$ to the air gap (there is no lamination varnish in the air gap), and do not multiply the air-gap flux by $\lambda$ (leakage flux already bypassed the gap).
- **Sanity check:** Even a $1\text{ mm}$ air gap typically takes $40\%$ to $90\%$ of the total mmf; if $\mathcal{F}_g \ll \mathcal{F}_i$, recheck your millimeter-to-meter and $\mu_r$ powers of ten.

---

## Appendix A. Formula Sheet

| Topic | Governing Formula | Symbols & SI Units |
|---|---|---|
| Mesh / Nodal matrix | $[R][I] = [V]$; $[G][V] = [I]$ | $R$ ($\Omega$), $G = 1/R$ ($\text{S}$), $I$ ($\text{A}$), $V$ ($\text{V}$) |
| Millman's theorem | $V_{\text{eq}} = \dfrac{\sum E_k G_k}{\sum G_k}$, $R_{\text{eq}} = \dfrac{1}{\sum G_k}$ | Parallel voltage branches $(E_k, R_k)$ |
| Thevenin & Norton | $I_N = \dfrac{V_{\text{th}}}{R_{\text{th}}}$, $R_N = R_{\text{th}} = \dfrac{V_{\text{oc}}}{I_{\text{sc}}}$ | Linear two-terminal network at $a$–$b$ |
| Max power transfer | $R_L = R_{\text{th}}$, $P_{\max} = \dfrac{V_{\text{th}}^2}{4 R_{\text{th}}}$, $\eta = 50\%$ | Variable resistive load $R_L$ ($\Omega$) |
| Composite capacitor | $C = \dfrac{\varepsilon_0 A}{\sum (d_k / \varepsilon_{rk})}$, $E_k = \dfrac{D}{\varepsilon_0 \varepsilon_{rk}}$ | $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, $D = Q/A$ ($\text{C/m}^2$) |
| Coaxial cable cap. | $C = \dfrac{2\pi \varepsilon_0 \varepsilon_r \ell}{\ln(r_o / r_i)}$, $E_{\max} = \dfrac{V}{r_i \ln(r_o / r_i)}$ | $r_i, r_o$ inner/outer radii ($\text{m}$), $\ell$ ($\text{m}$) |
| Charge sharing | $V_f = \dfrac{C_1 V_1 + C_2 V_2}{C_1 + C_2}$, $\Delta W = \dfrac{1}{2}\dfrac{C_1 C_2}{C_1 + C_2}(V_1 - V_2)^2$ | Like-polarity parallel connection ($\text{J}$) |
| First-order RC / RL | $x(t) = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$ | $\tau_{\text{RC}} = R_{\text{th}} C$, $\tau_{\text{RL}} = L / R_{\text{th}}$ ($\text{s}$) |
| Mutual inductance | $M = k\sqrt{L_1 L_2}$, $L_{\text{ser}} = L_1 + L_2 \pm 2M$ | $0 \le k \le 1$; $M = (L_{\text{aid}} - L_{\text{opp}})/4$ ($\text{H}$) |
| Parallel coupled coils | $L_{\text{par}} = \dfrac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$ | Minus for aiding, plus for opposing ($\text{H}$) |
| Air-gap mag. circuit | $\mathcal{F} = NI = \dfrac{\Phi_i \ell_i}{\mu_0 \mu_r A_{\text{iron}}} + \dfrac{\Phi_g \ell_g}{\mu_0 A_g}$ | $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $\Phi_i = \lambda \Phi_g$, $A_{\text{iron}} = k_s A_{\text{gross}}$ |
| Magnetic pull force | $F = \dfrac{B^2 A}{2 \mu_0}$ (per pole face); $w_m = \dfrac{B^2}{2 \mu_0}$ | $F$ ($\text{N}$), $B$ ($\text{T}$), $A$ ($\text{m}^2$), $w_m$ ($\text{J/m}^3$) |
| Core losses | $P_h = \eta B_{\max}^{1.6} f V$; $P_e = k_e B_{\max}^2 f^2 t^2 V$ | $P_h, P_e$ ($\text{W}$), $f$ ($\text{Hz}$), $V$ ($\text{m}^3$), $t$ ($\text{m}$) |

---

## Appendix B. Board Traps

1. **Superposing power directly:** Never add $P_1 + P_2$ from individual sources in Superposition. Always sum the linear branch currents (or voltages) first, then compute $P = I^2 R$ once.
2. **Deactivating dependent sources:** Only independent sources are shorted (voltage) or opened (current) when finding $R_{\text{th}}$ or applying Superposition. Turning off a dependent source destroys the circuit's gain and gives the wrong $R_{\text{th}}$.
3. **Confusing open-circuit vs. closed-circuit bridge voltages:** In a Wheatstone bridge, $V_{\text{th}} = V_B - V_D$ is computed with the diagonal load $R_G$ **removed**. Once $R_G$ is connected, $V_B$ and $V_D$ shift.
4. **Adding series capacitor voltage ratings directly:** A $2\ \mu\text{F}/200\text{ V}$ and a $10\ \mu\text{F}/100\text{ V}$ capacitor in series cannot safely withstand $300\text{ V}$ because the smaller capacitor absorbs five times as much voltage as the larger one. Always check $Q_{\max,k} = C_k V_{\text{rated},k}$.
5. **Assuming charge sharing conserves electrostatic energy:** Parallel connection of capacitors at different initial voltages conserves **charge**, never energy.
6. **Using pre-switch resistance in $\tau$:** The transient time constant $\tau = R_{\text{th}} C$ or $\tau = L / R_{\text{th}}$ always uses the Thevenin resistance seen by the storage element **after** the switch moves ($t > 0$).
7. **Forgetting $4M$ in aiding-minus-opposing coupled coils:** $L_{\text{aid}} - L_{\text{opp}} = (L_1 + L_2 + 2M) - (L_1 + L_2 - 2M) = 4M$, not $2M$.
8. **Omitting coil resistance in RL discharge loops:** When a real relay coil ($R_{\text{coil}}, L$) discharges through an external resistor $R_{\text{dis}}$, the decay time constant uses $R_{\text{off}} = R_{\text{coil}} + R_{\text{dis}}$, while the external terminal spike voltage is $I_0 R_{\text{dis}}$ (not $I_0 R_{\text{off}}$).
9. **Applying stacking factor to the air gap:** The lamination stacking factor $k_s$ reduces only the iron cross-sectional area ($A_{\text{iron}} = k_s A_{\text{gross}}$). The air gap has no steel laminations or varnish, so $A_g = A_{\text{gross}}$ (or larger if fringing is included).
10. **Applying leakage factor $\lambda$ backwards:** Leakage flux leaves the core before reaching the gap, so $\Phi_{\text{iron}} = \lambda \Phi_{\text{gap}}$ is always **larger** than the useful air-gap flux $\Phi_{\text{gap}}$ ($\lambda > 1$).
11. **Double-counting outer limbs in a three-limb parallel core:** The two outer limbs are in parallel. Total mmf required on the central limb equals $\mathcal{F}_{\text{center}} + \mathcal{F}_{\text{one outer limb}}$, not $\mathcal{F}_{\text{center}} + 2\mathcal{F}_{\text{outer}}$.
12. **Forgetting the factor of 2 on a two-pole horseshoe lifting magnet:** $F = B^2 A / (2 \mu_0)$ gives the force of **one** pole face of area $A$. A horseshoe electromagnet has two pole faces in contact with the load, so the total lifting force doubles to $F_{\text{total}} = B^2 A / \mu_0$.

---

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapter / Pages | Pack Section | Notes |
|---|---|---|---|
| B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology*, Vol. I (23rd ed.) | Ch. 2, pp. 51-91 | Section 1 | KCL/KVL sign conventions, Example 2.11, Mesh & Nodal matrices, dependent sources |
| B.L. Theraja & A.K. Theraja, Vol. I | Ch. 2, pp. 92-166 | Section 2 | Source conversion, Superposition, Thevenin, Norton, Millman, Star-Delta, Max Power Transfer |
| B.L. Theraja & A.K. Theraja, Vol. I | Ch. 5, pp. 213-256 | Section 3 | Composite dielectrics (Ex. 5.5, corrected in footnote), coaxial cables, series breakdown (Ex. 5.17), charge sharing, RC transients |
| B.L. Theraja & A.K. Theraja, Vol. I | Ch. 7, pp. 297-316 | Section 4 | Induced emf, mutual inductance, coupling factor, dot convention, coupled coils (Ex. 7.28), RL transients |
| B.L. Theraja & A.K. Theraja, Vol. I | Ch. 6, pp. 257-296 | Section 5 | Composite & air-gap magnetic circuits (Ex. 6.13), leakage & stacking factors, parallel cores, lifting force |
| B.L. Theraja & A.K. Theraja, Vol. I | Ch. 8, pp. 317-338 | Section 5 | Hysteresis loop area (Ex. 8.1), Steinmetz law, eddy-current loss and laminations |
| [[Electrical fundamentals & circuits]] | Sections 2, 4, 5 | Prerequisites | Base definitions, Ohm's law, simple dividers, uniform toroid |

### Figure Specifications (`Images/`)

| Figure | File (`Images/`) | Section | Description & Data Basis |
|---|---|---|---|
| Fig. 1.1 | `dc-net-01-mesh-nodal-analysis.webp` | Section 1 | Two-battery parallel supply schematic comparing Mesh ($I_1, I_2$) and Nodal ($V_L$) setups (Worked Example 1; Theraja Ex. 2.11). |
| Fig. 2.1 | `dc-net-02-thevenin-norton-bridge.webp` | Section 2 | Unbalanced Wheatstone bridge open-circuit terminals $B$–$D$ and $P_G(R_G)$ + $\eta(R_G)$ curves peaking at $R_{\text{th}} = 7.20\ \Omega$ (Worked Example 2). |
| Fig. 3.1 | `dc-net-03-composite-capacitor-rc-transient.webp` | Section 3 | 3-layer dielectric electric field step profile (Worked Example 4a) and RC transient from $v_C(0^+) = 20\text{ V}$ to $100\text{ V}$ (Worked Example 5b). |
| Fig. 4.1 | `dc-net-04-coupled-inductors-rl-transient.webp` | Section 4 | Dot convention for series-aiding vs. series-opposing coupled coils (Worked Example 6a) and RL growth + $-216\text{ V}$ kickback spike (Worked Example 6b). |
| Fig. 5.1 | `dc-net-05-airgap-magnetic-circuit-mmf.webp` | Section 5 | Laminated iron ring with $1\text{ mm}$ radial air gap and bar chart comparing $0.1\%$ path length against $48.4\%$ mmf drop (Worked Example 7; Theraja Ex. 6.13). |

[^theraja-ex55]: Theraja Vol. I (23rd ed., Ch. 5, Ex. 5.5, p. 220) prints $C = 292\text{ pF}$, $Q = 146 \times 10^{-8}\text{ C}$, and field intensities $E_1 = 3\text{ MV/m}$, $E_2 = 7.5\text{ MV/m}$, and $E_3 = 11\text{ MV/m}$. Those printed fields sum to $V = (3 + 7.5 + 11)(10^6)(10^{-3}) = 21{,}500\text{ V}$ rather than the stated $5{,}000\text{ V}$, due to an arithmetic error in evaluating $\sum (d_k / \varepsilon_{rk})$. Using the exact stated dimensions ($A = 100\text{ cm}^2$, $d_k = 1\text{ mm}$) gives $C = 67.95\text{ pF}$, $Q = 0.3397\ \mu\text{C}$, and $E_1 = 0.698\text{ MV/m}$, $E_2 = 1.744\text{ MV/m}$, $E_3 = 2.558\text{ MV/m}$, whose voltage drops sum to exactly $5{,}000.0\text{ V}$.
[^airgap-len]: Theraja Vol. I (Ch. 6, Ex. 6.13, p. 274) uses the full $800\text{ mm}$ mean circumference for $\ell_i$ without subtracting the $1\text{ mm}$ gap width, which gives $I = 1.645\text{ A}$ (printed as $1.64\text{ A}$). Subtracting the gap ($\ell_i = 799\text{ mm}$) gives $I = 1.644\text{ A}$, a difference of $0.06\%$.
