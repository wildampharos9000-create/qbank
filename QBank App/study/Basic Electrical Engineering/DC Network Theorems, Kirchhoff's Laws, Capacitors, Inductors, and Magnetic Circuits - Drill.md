---
type: drill-set
generated: drill_to_md
drill: bee-dc-network-theorems-kirchhoff-s
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Electrical Engineering
semester: 2nd Year - 2nd Semester
topic: "DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits"
companion: "[[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits - Reviewer]]"
tags:
  - drill
---
# DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits - Reviewer]].

## Formulas from memory

> [!question]- DC1F1. Number of independent nodal and mesh equations for a connected planar circuit with $n$ nodes and $b$ branches, plus the matrix forms
> Independent nodal equations: $n - 1$. Independent mesh equations: $b - n + 1$. Matrix forms: $$[R][I] = [V], \qquad [G][V] = [I]$$ where $R$ is resistance ($\Omega$), $G = 1/R$ is conductance ($\text{S}$), $I$ is current ($\text{A}$), and $V$ is voltage ($\text{V}$).

> [!question]- DC1F2. Millman's theorem for $n$ parallel voltage branches $(E_k, R_k)$ feeding a common bus
> $$V_{\text{eq}} = \frac{\sum_{k=1}^{n} E_k G_k}{\sum_{k=1}^{n} G_k}, \qquad R_{\text{eq}} = \frac{1}{\sum_{k=1}^{n} G_k}$$ where $G_k = 1/R_k$ in siemens ($\text{S}$).

> [!question]- DC1F3. Source transformation and Thevenin-Norton equivalence relations at terminals $a$-$b$
> Source transformation: $V_s = I_s R_s$ with the same series/parallel resistance $R_s$. Thevenin-Norton duality: $$I_N = \frac{V_{\text{th}}}{R_{\text{th}}}, \qquad R_N = R_{\text{th}} = \frac{V_{\text{oc}}}{I_{\text{sc}}}$$.

> [!question]- DC1F4. DC Maximum Power Transfer condition, maximum load power $P_{\max}$, and transfer efficiency $\eta$ for a variable resistive load $R_L$
> $$R_L = R_{\text{th}}, \qquad P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}, \qquad \eta = \frac{R_L}{R_{\text{th}} + R_L} = 50\%$$

> [!question]- DC1F5. Composite multi-layer parallel-plate capacitance $C$ and electric field intensity $E_k$ in slab $k$
> $$C = \frac{\varepsilon_0 A}{\sum_{k=1}^{n} (d_k / \varepsilon_{rk})}, \qquad E_k = \frac{D}{\varepsilon_0 \varepsilon_{rk}} = \frac{Q}{\varepsilon_0 \varepsilon_{rk} A}$$ with $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, $A$ in $\text{m}^2$, $d_k$ in $\text{m}$, and $D$ in $\text{C/m}^2$.

> [!question]- DC1F6. Single-core coaxial cable capacitance $C$ and maximum electric stress $E_{\max}$ at the inner conductor surface
> $$C = \frac{2\pi \varepsilon_0 \varepsilon_r \ell}{\ln(r_o / r_i)}, \qquad E_{\max} = \frac{V}{r_i \ln(r_o / r_i)}$$ where $r_i$ and $r_o$ are inner and outer radii ($\text{m}$) and $\ell$ is cable length ($\text{m}$).

> [!question]- DC1F7. Series capacitor voltage division and maximum safe applied DC voltage $V_{\max}$ across a series string
> $$V_k = V_T \frac{C_{\text{eq}}}{C_k}, \qquad Q_{\max,k} = C_k V_{\text{rated},k}, \qquad V_{\max} = \frac{\min(Q_{\max,k})}{C_{\text{eq}}}$$ The capacitor with the smallest $Q_{\max,k}$ breaks down first.

> [!question]- DC1F8. Final common voltage $V_f$ and electrostatic energy lost $\Delta W$ when two charged capacitors $(C_1, V_1)$ and $(C_2, V_2)$ are connected in parallel (like-to-like polarity)
> $$V_f = \frac{C_1 V_1 + C_2 V_2}{C_1 + C_2}, \qquad \Delta W = \frac{1}{2}\left(\frac{C_1 C_2}{C_1 + C_2}\right)(V_1 - V_2)^2$$ in volts ($\text{V}$) and joules ($\text{J}$).

> [!question]- DC1F9. Universal complete first-order RC and RL transient response $x(t)$ and the two time constants
> $$x(t) = x(\infty) + \left[x(0^+) - x(\infty)\right] e^{-t/\tau}, \qquad \tau_{\text{RC}} = R_{\text{th}} C, \qquad \tau_{\text{RL}} = \frac{L}{R_{\text{th}}}$$ where $x$ is $v_C$ for RC or $i_L$ for RL, and $R_{\text{th}}$ is the post-switch Thevenin resistance ($\Omega$).

> [!question]- DC1F10. Mutual inductance $M$, series-aiding and series-opposing coupled inductance, and parallel coupled inductance $L_{\text{par}}$
> $$M = k\sqrt{L_1 L_2}, \qquad L_{\text{ser}} = L_1 + L_2 \pm 2M, \qquad M = \frac{L_{\text{aid}} - L_{\text{opp}}}{4}$$ $$L_{\text{par}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$$ (minus in the denominator for parallel-aiding, plus for parallel-opposing; $0 \le k \le 1$).

> [!question]- DC1F11. Composite air-gap magnetic circuit mmf $\mathcal{F}$ (with leakage factor $\lambda$ and stacking factor $k_s$) and electromagnet pulling force $F$ per pole face
> $$\mathcal{F} = NI = \frac{\Phi_i \ell_i}{\mu_0 \mu_r A_{\text{iron}}} + \frac{\Phi_g \ell_g}{\mu_0 A_g}, \qquad \Phi_i = \lambda \Phi_g, \qquad A_{\text{iron}} = k_s A_{\text{gross}}$$ $$F = \frac{B^2 A}{2 \mu_0}$$ per pole face (in $\text{N}$), with $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$.

> [!question]- DC1F12. Hysteresis power loss $P_h$ (loop area and Steinmetz's law) and eddy-current power loss $P_e$
> $$P_h = (\text{Area}_{B\text{-}H}) V f = \eta B_{\max}^{1.6} f V, \qquad P_e = k_e B_{\max}^2 f^2 t^2 V$$ in watts ($\text{W}$), with core volume $V$ in $\text{m}^3$, frequency $f$ in $\text{Hz}$, and lamination thickness $t$ in $\text{m}$.


## Problems with fresh numbers

### DC1P1

Two batteries $A$ and $B$ are connected in parallel across a $20\ \Omega$ load resistor. Battery $A$ has emf $18\text{ V}$ and internal resistance $r_A = 2.5\ \Omega$; battery $B$ has emf $12\text{ V}$ and internal resistance $r_B = 1.5\ \Omega$. Define battery current as positive when leaving the positive terminal (discharging) and negative when entering it (charging).

> [!question]- Part 1. Find the terminal voltage $V_L$ across the load (in $\text{V}$) and the load current $I_L$ (in $\text{A}$).
> **Hint**
>
> Use Nodal analysis or Millman's theorem: $V_L = \frac{E_A/r_A + E_B/r_B}{1/r_A + 1/r_B + 1/R_L}$, then $I_L = V_L / R_L$.
>
> **Work**
>
> $V_L = \frac{18/2.5 + 12/1.5}{1/2.5 + 1/1.5 + 1/20} = 13.61\text{ V}$; $I_L = \frac{13.61}{20} = 0.681\text{ A}$
>
> **Answer:** $V_L = 13.61$ V; $I_L = 0.6806$ A

> [!question]- Part 2. Find the battery currents $I_A$ and $I_B$ (in $\text{A}$, signed).
> **Hint**
>
> $I_A = (E_A - V_L)/r_A$ and $I_B = (E_B - V_L)/r_B$.
>
> **Work**
>
> $I_A = \frac{18 - 13.61}{2.5} = 1.755\text{ A}$; $I_B = \frac{12 - 13.61}{1.5} = -1.075\text{ A}$
>
> **Answer:** $I_A = 1.755$ A; $I_B = -1.075$ A

### DC1P2

A $24\text{ V}$ DC supply is connected across nodes $A$ (top) and $C$ (bottom) of an unbalanced Wheatstone bridge. The left arm has $R_1 = 8\ \Omega$ ($A$ to $B$) and $R_3 = 4\ \Omega$ ($B$ to $C$). The right arm has $R_2 = 12\ \Omega$ ($A$ to $D$) and $R_4 = 8\ \Omega$ ($D$ to $C$). A detector resistor $R_G = 6\ \Omega$ connects diagonal terminals $B$ and $D$.

> [!question]- Part 1. Find the Thevenin voltage $V_{\text{th}} = V_B - V_D$ (in $\text{V}$, signed) and Thevenin resistance $R_{\text{th}}$ (in $\Omega$) seen by $R_G$.
> **Hint**
>
> Remove $R_G$, use voltage division for $V_B$ and $V_D$, and short $V_s$ so $R_{\text{th}} = (R_1 \parallel R_3) + (R_2 \parallel R_4)$.
>
> **Work**
>
> $V_B = (24)\frac{4}{8 + 4} = 8.00\text{ V}$, $V_D = (24)\frac{8}{12 + 8} = 9.60\text{ V}$, $V_{\text{th}} = -1.60\text{ V}$; $R_{\text{th}} = (8 \parallel 4) + (12 \parallel 8) = 7.47\ \Omega$
>
> **Answer:** $V_th = -1.600$ V; $R_th = 7.467$ ohm

> [!question]- Part 2. Find the detector current $I_G$ from $B$ to $D$ (in $\text{A}$, signed) and the maximum power $P_{\max}$ (in $\text{W}$) deliverable to a variable $R_G$.
> **Hint**
>
> $I_G = V_{\text{th}} / (R_{\text{th}} + R_G)$ and $P_{\max} = V_{\text{th}}^2 / (4 R_{\text{th}})$.
>
> **Work**
>
> $I_G = \frac{-1.60}{7.47 + 6} = -0.1188\text{ A}$; $P_{\max} = \frac{(-1.60)^2}{4(7.47)} = 0.0857\text{ W}$
>
> **Answer:** $I_G = -0.1188$ A; $P_max = 0.08571$ W

### DC1P3

A $21\text{ V}$ ideal DC voltage source in series with $R_1 = 8\ \Omega$ feeds node $A$. A $4.5\text{ A}$ ideal current source pointing into node $A$ is connected in parallel with $R_2 = 14\ \Omega$ between node $A$ and ground. A load resistor $R_L = 4\ \Omega$ connects node $A$ to ground.

> [!question]- Part 1. Find the Norton equivalent current $I_N$ (in $\text{A}$) and Norton resistance $R_N$ (in $\Omega$) seen by $R_L$.
> **Hint**
>
> Transform $(V_s, R_1)$ into a current source $V_s/R_1$ in parallel with $R_1$, then sum parallel currents and parallel resistances.
>
> **Work**
>
> $I_N = \frac{21}{8} + 4.5 = 7.12\text{ A}$; $R_N = 8 \parallel 14 = 5.09\ \Omega$
>
> **Answer:** $I_N = 7.125$ A; $R_N = 5.091$ ohm

> [!question]- Part 2. Find the downward load current $I_L$ (in $\text{A}$) and the true power $P_L$ (in $\text{W}$) dissipated in $R_L$.
> **Hint**
>
> Apply current division $I_L = I_N \frac{R_N}{R_N + R_L}$, then $P_L = I_L^2 R_L$.
>
> **Work**
>
> $I_L = (7.12)\frac{5.09}{5.09 + 4} = 3.99\text{ A}$; $P_L = (3.99)^2 (4) = 63.7\text{ W}$
>
> **Answer:** $I_L = 3.990$ A; $P_L = 63.68$ W

### DC1P4

A parallel-plate capacitor has three stacked dielectric layers with relative permittivities $\varepsilon_{r1} = 6.5$, $\varepsilon_{r2} = 2.6$, and $\varepsilon_{r3} = 1.3$. Each plate has area $A = 100\text{ cm}^2$ and each dielectric layer is $d = 0.5\text{ mm}$ thick. A DC voltage of $V = 5000\text{ V}$ is applied across the plates ($\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$).

> [!question]- Part 1. Find the composite capacitance $C$ (in $\text{pF}$) and stored charge $Q$ (in $\mu\text{C}$).
> **Hint**
>
> Convert $A$ to $\text{m}^2$ ($\times 10^{-4}$) and $d$ to $\text{m}$ ($\times 10^{-3}$); $C = \varepsilon_0 A / [d(1/\varepsilon_{r1} + 1/\varepsilon_{r2} + 1/\varepsilon_{r3})]$ and $Q = CV$.
>
> **Work**
>
> $C = \frac{(8.854\text{ pF/m})(0.0100\text{ m}^2)}{(0.0005\text{ m})(1/6.5 + 1/2.6 + 1/1.3)} = 135.41\text{ pF}$; $Q = (135.41\text{ pF})(5000\text{ V}) = 0.6771\ \mu\text{C}$
>
> **Answer:** $C = 135.41$ pF; $Q = 0.6771$ uC

> [!question]- Part 2. Find the peak electric field intensity $E_3$ in the lowest-permittivity layer (in $\text{MV/m}$).
> **Hint**
>
> $D = Q/A$ is uniform across all slabs; $E_3 = D / (\varepsilon_0 \varepsilon_{r3})$.
>
> **Work**
>
> $E_3 = \frac{0.6771 \times 10^{-6}/0.0100}{(8.854 \times 10^{-12})(1.3)} = 5.882\text{ MV/m}$
>
> **Answer:** $E_3 = 5.882$ MV/m

### DC1P5

A $15\ \mu\text{F}$ capacitor with initial voltage $v_C(0^-) = 15\text{ V}$ is switched at $t = 0$ onto a linear DC network whose Thevenin equivalent is $V_{\text{th}} = 180\text{ V}$ and $R_{\text{th}} = 5\text{ k}\Omega$.

> [!question]- Part 1. Find the time constant $\tau$ (in $\text{s}$) and the capacitor voltage $v_C$ at $t = 0.10\text{ s}$ (in $\text{V}$).
> **Hint**
>
> $\tau = R_{\text{th}} C$ and $v_C(t) = V_{\text{th}} + [v_C(0^+) - V_{\text{th}}]e^{-t/\tau}$.
>
> **Work**
>
> $\tau = (5\text{ k}\Omega)(15\ \mu\text{F}) = 0.075\text{ s}$; $v_C(0.10) = 180 + (15 - 180)e^{-0.10/0.075} = 136.51\text{ V}$
>
> **Answer:** $tau = 0.07500$ s; $v_C(t) = 136.51$ V

> [!question]- Part 2. Find the capacitor current $i_C$ at $t = 0.10\text{ s}$ (in $\text{mA}$) and the time $t$ (in $\text{s}$) required for $v_C(t)$ to reach $85\text{ V}$.
> **Hint**
>
> $i_C(t) = \frac{V_{\text{th}} - v_C(0^+)}{R_{\text{th}}} e^{-t/\tau}$, and solve $e^{-t/\tau} = \frac{V_{\text{th}} - V_{\text{target}}}{V_{\text{th}} - v_C(0^+)}$ for $t$.
>
> **Work**
>
> $i_C(0.10) = \frac{180 - 15}{5\text{ k}\Omega} e^{-0.10/0.075} = 8.70\text{ mA}$; $t = -(0.075)\ln\left(\frac{180 - 85}{180 - 15}\right) = 0.0414\text{ s}$
>
> **Answer:** $i_C(t) = 8.699$ mA; $t = 0.04141$ s

### DC1P6

An industrial DC relay coil has inductance $L = 0.70\text{ H}$ and winding resistance $R_{\text{coil}} = 10\ \Omega$. It is switched onto a $48\text{ V}$ DC supply at $t = 0$. After reaching steady state, the supply is disconnected and the coil is routed across a $R_{\text{dis}} = 220\ \Omega$ discharge resistor.

> [!question]- Part 1. Find the steady-state current $I_{\text{ss}}$ (in $\text{A}$), energization time constant $\tau_{\text{on}}$ (in $\text{ms}$), and coil current at $t = 40\text{ ms}$ (in $\text{A}$).
> **Hint**
>
> $I_{\text{ss}} = V_{\text{dc}}/R_{\text{coil}}$, $\tau_{\text{on}} = L/R_{\text{coil}}$, and $i_L(t) = I_{\text{ss}}(1 - e^{-t/\tau_{\text{on}}})$.
>
> **Work**
>
> $I_{\text{ss}} = \frac{48}{10} = 4.800\text{ A}$; $\tau_{\text{on}} = \frac{0.70}{10} = 70.0\text{ ms}$; $i_L(40\text{ ms}) = (4.800)(1 - e^{-40/70.0}) = 2.089\text{ A}$
>
> **Answer:** $I_ss = 4.800$ A; $tau_on = 70.00$ ms; $i_L(t) = 2.089$ A

> [!question]- Part 2. Find the discharge time constant $\tau_{\text{off}}$ (in $\text{ms}$) and the magnitude of the initial terminal kickback voltage $V_{\text{spike}}$ across the coil (in $\text{V}$).
> **Hint**
>
> Total discharge resistance is $R_{\text{off}} = R_{\text{coil}} + R_{\text{dis}}$, so $\tau_{\text{off}} = L/R_{\text{off}}$; terminal spike is $V_{\text{spike}} = I_{\text{ss}} R_{\text{dis}}$.
>
> **Work**
>
> $R_{\text{off}} = 10 + 220 = 230\ \Omega$, $\tau_{\text{off}} = \frac{0.70}{230} = 3.04\text{ ms}$; $V_{\text{spike}} = (4.800)(220) = 1,056.0\text{ V}$
>
> **Answer:** $tau_off = 3.043$ ms; $V_spike = 1,056.0$ V

### DC1P7

A laminated soft-iron ring of relative permeability $\mu_r = 1400$ has mean iron length $\ell_i = 750\text{ mm}$ and gross cross-sectional area $A_{\text{gross}} = 450\text{ mm}^2$. A radial air gap of width $\ell_g = 1.5\text{ mm}$ is cut in the ring, which is wound with $N = 1300$ turns. Neglecting fringing, take leakage factor $\lambda = 1.20$ and stacking factor $k_s = 0.92$. The useful air-gap flux is $\Phi_g = 0.30\text{ mWb}$.

> [!question]- Part 1. Find the total magnetomotive force $\mathcal{F}_{\text{total}}$ (in $\text{A-t}$) and the exciting current $I$ (in $\text{A}$).
> **Hint**
>
> Use $A_{\text{iron}} = k_s A_{\text{gross}}$, $A_g = A_{\text{gross}}$, and $\Phi_i = \lambda \Phi_g$; sum $\mathcal{F}_g + \mathcal{F}_i$ and divide by $N$.
>
> **Work**
>
> $\mathcal{F}_g = 795.77\text{ A-t}$, $\mathcal{F}_i = 370.70\text{ A-t}$, $\mathcal{F}_{\text{total}} = 1,166.5\text{ A-t}$; $I = \frac{1,166.5}{1300} = 0.897\text{ A}$
>
> **Answer:** $F_total = 1,166.5$ A-t; $I = 0.8973$ A

> [!question]- Part 2. Find the percentage of total mmf consumed by the air gap (in $\%$) and the magnetic pulling force $F$ across the air gap (in $\text{N}$).
> **Hint**
>
> Percentage is $100\,(\mathcal{F}_g / \mathcal{F}_{\text{total}})$; pulling force is $F = B_g^2 A_g / (2\mu_0)$ with $B_g = \Phi_g / A_g$.
>
> **Work**
>
> $\%\mathcal{F}_g = \frac{795.77}{1,166.5} \times 100\% = 68.22\%$; $B_g = 0.667\text{ T}$, $F = \frac{(0.667)^2(0.000450)}{2(4\pi \times 10^{-7})} = 79.6\text{ N}$
>
> **Answer:** $%F_g = 68.22$ %; $F = 79.58$ N

### DC1P8

The hysteresis loop of a sheet-steel specimen at peak flux density $B_{\max,1} = 1.4\text{ T}$ has an area of $70\text{ cm}^2$ when plotted to scales of $1\text{ cm} = 0.15\text{ T}$ ($y$-axis) and $1\text{ cm} = 60\text{ A-t/m}$ ($x$-axis). The core has volume $V = 2000\text{ cm}^3$ and operates initially at $f_1 = 75\text{ Hz}$.

> [!question]- Part 1. Find the hysteresis energy loss per cubic meter per cycle $w_h$ (in $\text{J/(m}^3\cdot\text{cycle)}$) and the hysteresis power loss $P_{h1}$ (in $\text{W}$) at $f_1$ and $B_{\max,1}$.
> **Hint**
>
> $w_h = (\text{Area})(s_B)(s_H)$, convert $V$ to $\text{m}^3$ ($\times 10^{-6}$), and compute $P_{h1} = w_h V f_1$.
>
> **Work**
>
> $w_h = (70)(0.15)(60) = 630.0\text{ J/(m}^3\cdot\text{cycle)}$; $P_{h1} = (630.0)(2000 \times 10^{-6})(75) = 94.50\text{ W}$
>
> **Answer:** $w_h = 630.0$ J/(m^3*cycle); $P_h1 = 94.50$ W

> [!question]- Part 2. Using Steinmetz's law ($P_h \propto B_{\max}^{1.6} f$), estimate the hysteresis loss $P_{h2}$ (in $\text{W}$) at $f_2 = 60\text{ Hz}$ and $B_{\max,2} = 1.2\text{ T}$.
> **Hint**
>
> $P_{h2} = P_{h1} (B_{\max,2} / B_{\max,1})^{1.6} (f_2 / f_1)$.
>
> **Work**
>
> $P_{h2} = (94.50)\left(\frac{1.2}{1.4}\right)^{1.6}\left(\frac{60}{75}\right) = 59.08\text{ W}$
>
> **Answer:** $P_h2 = 59.08$ W


## Terms

> [!question]- DC1T1. Node, branch, loop, and mesh
> A **node** joins two or more elements; a **branch** is a single element or series chain between two nodes; a **loop** is any closed path; a **mesh** is a minimal loop enclosing no other branches inside it.

> [!question]- DC1T2. Independent source vs. dependent (controlled) source
> An **independent source** fixes its voltage or current regardless of the circuit; a **dependent source** sets its output as a scalar multiple of a controlling voltage or current elsewhere (VCVS, VCCS, CCVS, CCCS) and stays active during Superposition and Thevenin resistance checks.

> [!question]- DC1T3. Supermesh and supernode
> A **supermesh** combines two adjacent meshes sharing a current source by writing a current constraint and taking KVL around the outer boundary. A **supernode** encloses two non-reference nodes joined by a voltage source, writing a voltage constraint and one combined KCL equation.

> [!question]- DC1T4. Superposition theorem
> In a linear bilateral network, the current through or voltage across any element equals the algebraic sum of the responses from each independent source acting alone (voltage sources shorted, current sources opened; dependent sources stay active). It does not apply to power or nonlinear devices.

> [!question]- DC1T5. Thevenin and Norton equivalents
> Two-terminal linear network reductions replacing everything behind terminals $a$-$b$ with an open-circuit voltage $V_{\text{th}}$ in series with $R_{\text{th}}$ (Thevenin), or a short-circuit current $I_N = V_{\text{th}}/R_{\text{th}}$ in parallel with $R_N = R_{\text{th}}$ (Norton).

> [!question]- DC1T6. Dot convention on magnetically coupled coils
> Marks physical winding orientation: current entering the dotted terminal of both coils produces reinforcing flux (**series-aiding**, $+2M$); current entering one dotted and one undotted terminal produces opposing flux (**series-opposing**, $-2M$).

> [!question]- DC1T7. Inductive kickback and freewheeling (flyback) diode
> **Inductive kickback** is the high reverse voltage spike $v_L = L\,di/dt$ generated when an energized inductor is opened suddenly, which can arc across contacts. A **freewheeling diode** across the coil clamps the reverse spike to about $0.7\text{ V}$ while dissipating stored magnetic energy safely in the coil resistance.

> [!question]- DC1T8. Magnetic leakage factor ($\lambda$) and fringing
> **Leakage factor** is $\lambda = \Phi_{\text{iron}} / \Phi_{\text{gap}} > 1$ (typically $1.10$ to $1.25$) because some core flux bypasses the air gap. **Fringing** is the outward bulging of flux lines across an air gap, increasing effective gap area $A_g$ and slightly lowering $B_g$.

> [!question]- DC1T9. Stacking factor ($k_s$) in laminated magnetic cores
> Ratio of net steel cross-sectional area to gross core area ($A_{\text{iron}} = k_s A_{\text{gross}}$, typically $0.90$ to $0.95$), accounting for thin varnish insulation between laminations. It applies only to the iron core, never to the air gap.

> [!question]- DC1T10. Hysteresis loss vs. eddy-current loss in AC iron cores
> **Hysteresis loss** dissipates energy realigning magnetic domains every AC cycle ($\propto B_{\max}^{1.6} f$). **Eddy-current loss** is $I^2 R$ heating from circulating currents induced inside the conductive core ($\propto B_{\max}^2 f^2 t^2$).


## Theory check

> [!question]- DC1C1. If source 1 alone delivers $4\text{ W}$ and source 2 alone delivers $9\text{ W}$ to the same $4\ \Omega$ resistor (with aiding currents), why is the combined power $25\text{ W}$ rather than $13\text{ W}$?
> Superposition applies only to linear currents and voltages, not quadratic power ($P = I^2 R$). The individual currents are $I_1 = 1\text{ A}$ and $I_2 = 1.5\text{ A}$, so $I = 2.5\text{ A}$ and $P = (2.5)^2(4) = 25\text{ W}$ (including the $2 I_1 I_2 R = 12\text{ W}$ cross term).

> [!question]- DC1C2. Why can you never find $R_{\text{th}}$ simply by shorting voltage sources and opening current sources when a dependent source is present?
> A dependent source still responds to internal circuit variables when independent sources are turned off, altering the terminal resistance. Keep dependent sources active and compute $R_{\text{th}} = V_{\text{oc}}/I_{\text{sc}}$ or apply an external test source $V_{\text{test}}/I_{\text{test}}$.

> [!question]- DC1C3. Why do sensor and amplifier stages match $R_L = R_{\text{th}}$ while electric utilities and industrial motors keep $R_L \gg R_{\text{th}}$?
> Matching $R_L = R_{\text{th}}$ maximizes power extracted from a weak signal source, but caps efficiency at $50\%$. Power utilities keep $R_L \gg R_{\text{th}}$ to achieve efficiencies above $90\%$ and avoid wasting half of generated megawatts as internal heat.

> [!question]- DC1C4. In a stacked multi-layer dielectric capacitor, why does a thin air void ($\varepsilon_r = 1$) break down first even when the average field $V/d_{\text{total}}$ looks safe?
> All series slabs carry the same electric flux density $D = Q/A$, so $E_k = D/(\varepsilon_0 \varepsilon_{rk})$ is inversely proportional to $\varepsilon_r$. An air void concentrates the electric field by a factor of $\varepsilon_{r,\text{insulation}}$, causing corona discharge and puncture.

> [!question]- DC1C5. Why can you not add individual voltage ratings to find the safe DC voltage of capacitors wired in series?
> Series capacitors share identical charge $Q$, so voltage divides inversely with capacitance ($V_k = Q/C_k$). The smaller capacitor takes a disproportionately large voltage share; the string fails as soon as $Q$ reaches the smallest $Q_{\max,k} = C_k V_{\text{rated},k}$.

> [!question]- DC1C6. When a charged capacitor is connected in parallel with an identical uncharged capacitor, what happens to the total charge and total stored energy?
> Total charge is conserved (voltage halves to $V_1/2$), but exactly **$50\%$** of the initial electrostatic energy is lost. Even for tiny wire resistance $R$, the surge current dissipates $\Delta W = \frac{1}{2}\frac{C_1 C_2}{C_1 + C_2}(V_1 - V_2)^2$ as Joule heat and contact spark.

> [!question]- DC1C7. Why can two coupled coils with $L_1 = 40\text{ mH}$ and $L_2 = 90\text{ mH}$ never have $M = 70\text{ mH}$, and why does $L_{\text{aid}} - L_{\text{opp}} = 4M$?
> Conservation of energy limits $k \le 1$, so $M_{\max} = \sqrt{L_1 L_2} = 60\text{ mH}$ (making $70\text{ mH}$ impossible). Subtracting $L_{\text{opp}} = L_1 + L_2 - 2M$ from $L_{\text{aid}} = L_1 + L_2 + 2M$ gives $4M$ because each coil contributes $\pm M$.

> [!question]- DC1C8. Why does cutting a small air gap into a transformer or inductor core prevent DC magnetic saturation, and how do silicon-steel laminations reduce core losses?
> The air gap adds a large linear reluctance $\mathcal{R}_g = \ell_g/(\mu_0 A)$ that never saturates, allowing much higher DC current before the iron reaches $B_{\text{sat}}$. Thin insulated laminations ($0.3$ to $0.5\text{ mm}$) cut eddy-current loss as $t^2$, while $3$ to $4\%$ silicon raises resistivity (cutting $P_e$) and narrows the $B$-$H$ loop (cutting $P_h$).
