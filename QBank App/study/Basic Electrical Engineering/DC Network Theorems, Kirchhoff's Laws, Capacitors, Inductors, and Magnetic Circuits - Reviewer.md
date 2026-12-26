---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electrical Engineering
topic: "Electrical fundamentals & circuits"
drill: bee-dc-network-theorems-kirchhoff-s
board-subject: MESL
tags:
  - basic-electrical-engineering
  - reviewer
---

# DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits - Reviewer

> [!abstract] What this lesson asks for
> - Solve multi-source and parallel-battery DC circuits using KCL, KVL, mesh analysis, nodal analysis, or Millman's theorem.
> - Reduce unbalanced Wheatstone bridges and multi-source networks using Superposition, Thevenin's, Norton's, and Delta-to-Wye transformations, and find maximum power transfer.
> - Compute composite multi-layer dielectric capacitance, coaxial cable capacitance, series capacitor breakdown limits, and charge-sharing energy loss.
> - Evaluate complete first-order RC and RL transients (including inductive kickback) with nonzero initial conditions.
> - Solve composite and air-gap magnetic circuits with leakage and stacking factors, electromagnet pulling force, and AC core losses (hysteresis and eddy currents).

Full treatment, derivations and every worked step: [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]].

## 1. Terms

- **Node, branch, loop, mesh:** A node joins two or more elements; a branch is a single element or series chain between two nodes; a loop is any closed path; a mesh is a minimal loop enclosing no other branches.
- **Independent and dependent sources:** An independent source fixes its voltage or current regardless of the circuit; a dependent (controlled) source sets its output as a scalar multiple of a voltage or current elsewhere (VCVS, VCCS, CCVS, CCCS).
- **Supermesh and supernode:** A supermesh combines two adjacent meshes that share a current source by writing a current constraint and tracing KVL around the outer boundary. A supernode encloses two non-reference nodes linked by a voltage source, writing a voltage constraint and one combined KCL equation.
- **Superposition theorem:** In a linear bilateral network, the current or voltage in any element is the algebraic sum of the responses from each independent source acting alone (voltage sources shorted, current sources opened; dependent sources stay active).
- **Thevenin and Norton equivalents:** Two-terminal reductions replacing a linear network with $V_{\text{th}}$ in series with $R_{\text{th}}$, or $I_N$ in parallel with $R_N = R_{\text{th}}$.
- **Dot convention:** Marks winding orientation on coupled coils. Current entering the dotted terminal of both coils produces aiding flux ($+2M$); entering one dotted and one undotted terminal produces opposing flux ($-2M$).
- **Inductive kickback:** Opening an energized inductor forces $di/dt$ sharply negative, generating a reverse voltage spike $v_L = L,di/dt$ that can arc across contacts unless clamped by a freewheeling diode or discharge resistor.
- **Leakage factor ($\lambda$) and fringing:** Leakage factor is $\Phi_{\text{iron}} / \Phi_{\text{gap}} > 1$ because some flux bypasses the air gap. Fringing is the outward bulging of flux across an air gap, increasing effective gap area $A_{\text{gap}}$.
- **Stacking factor ($k_s$):** Ratio of net steel area to gross core area ($A_{\text{iron}} = k_s A_{\text{gross}}$), typically $0.90$ to $0.95$, accounting for thin insulation between laminations.
- **Hysteresis and eddy-current losses:** Hysteresis loss dissipates energy realigning magnetic domains each AC cycle; eddy-current loss is $I^2 R$ heating from circulating currents induced inside the core.

## 2. Formulas

![[dc-net-01-mesh-nodal-analysis.webp|420]]
*Two-battery parallel supply feeding a $10\ \Omega$ load in mesh and nodal setups. Theraja Vol. I, Ch. 2, Ex. 2.11, p. 62.*

### DC Network Analysis and Theorems

For a connected planar network with $n$ nodes and $b$ branches, there are $n - 1$ independent nodal equations and $b - n + 1$ independent mesh equations. $$[R][I] = [V], \qquad [G][V] = [I]$$ where $R$ is resistance ($\Omega$), $G = 1/R$ is conductance ($\text{S}$), $I$ is current ($\text{A}$), and $V$ is voltage ($\text{V}$).

Millman's theorem for parallel voltage branches $(E_k, R_k)$: $$V_{\text{eq}} = \frac{\sum E_k G_k}{\sum G_k}, \qquad R_{\text{eq}} = \frac{1}{\sum G_k}$$

Thevenin, Norton, and Maximum Power Transfer (variable resistive load $R_L$): $$I_N = \frac{V_{\text{th}}}{R_{\text{th}}}, \qquad R_N = R_{\text{th}} = \frac{V_{\text{oc}}}{I_{\text{sc}}}, \qquad P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}} \text{ at } R_L = R_{\text{th}}\ (\eta = 50\%)$$

![[dc-net-02-thevenin-norton-bridge.webp|420]]
*Unbalanced Wheatstone bridge with $R_G$ removed, plus load power and efficiency curves peaking at $R_G = R_{\text{th}} = 7.20\ \Omega$. Theraja Vol. I, Ch. 2, pp. 115-165.*

### Capacitors and First-Order RC Transients

Composite parallel-plate capacitor with layer thicknesses $d_k$ ($\text{m}$), area $A$ ($\text{m}^2$), and $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$: $$C = \frac{\varepsilon_0 A}{\sum (d_k / \varepsilon_{rk})}, \qquad E_k = \frac{D}{\varepsilon_0 \varepsilon_{rk}}, \qquad D = \frac{Q}{A}$$

Coaxial cable of length $\ell$, inner radius $r_i$, outer radius $r_o$ ($\text{m}$): $$C = \frac{2\pi \varepsilon_0 \varepsilon_r \ell}{\ln(r_o / r_i)}, \qquad E_{\max} = \frac{V}{r_i \ln(r_o / r_i)}$$

Series breakdown limit: $Q_{\max,k} = C_k V_{\text{rated},k}$, then $V_{T,\max} = Q_{\min} / C_{\text{eq}}$.

Charge sharing (like-to-like parallel connection, $\text{J}$): $$V_f = \frac{C_1 V_1 + C_2 V_2}{C_1 + C_2}, \qquad \Delta W = \frac{1}{2}\left(\frac{C_1 C_2}{C_1 + C_2}\right)(V_1 - V_2)^2$$

Complete first-order RC or RL transient ($x$ is $v_C$ in $\text{V}$ or $i_L$ in $\text{A}$; $\tau$ in $\text{s}$): $$x(t) = x(\infty) + \left[x(0^+) - x(\infty)\right] e^{-t/\tau}, \qquad \tau_{\text{RC}} = R_{\text{th}} C, \qquad \tau_{\text{RL}} = \frac{L}{R_{\text{th}}}$$

![[dc-net-03-composite-capacitor-rc-transient.webp|420]]
*Electric field step profile in a three-dielectric capacitor and first-order RC charging curve from $20\text{ V}$ to $100\text{ V}$. Theraja Vol. I, Ch. 5, pp. 220, 248-252.*

### Inductors and Coupled Coils

Induced emf: $e = B\ell v\sin\theta$ (dynamic) and $e = -N,d\Phi/dt$ (static).

Mutual inductance ($\text{H}$) and coupling coefficient ($0 \le k \le 1$): $$M = k\sqrt{L_1 L_2}, \qquad L_{\text{aid}} = L_1 + L_2 + 2M, \qquad L_{\text{opp}} = L_1 + L_2 - 2M, \qquad M = \frac{L_{\text{aid}} - L_{\text{opp}}}{4}$$

Parallel coupled coils (minus for aiding, plus for opposing): $L_{\text{par}} = \dfrac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$.

![[dc-net-04-coupled-inductors-rl-transient.webp|420]]
*Dot convention for series-aiding and series-opposing coils, plus relay-coil growth and $-216\text{ V}$ kickback spike. Theraja Vol. I, Ch. 7, Ex. 7.28, p. 312.*

### Magnetic Circuits and Core Losses

Composite air-gap circuit ($\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $\Phi_i = \lambda \Phi_g$, $A_{\text{iron}} = k_s A_{\text{gross}}$): $$\mathcal{F} = NI = \frac{\Phi_i \ell_i}{\mu_0 \mu_r A_{\text{iron}}} + \frac{\Phi_g \ell_g}{\mu_0 A_g}$$

Energy density ($\text{J/m}^3$) and pulling force per pole face ($\text{N}$): $$w_m = \frac{B^2}{2\mu_0}, \qquad F = \frac{B^2 A}{2\mu_0}$$

Core losses ($\text{W}$, with $f$ in $\text{Hz}$, volume $V$ in $\text{m}^3$, lamination thickness $t$ in $\text{m}$): $$P_h = \eta B_{\max}^{1.6} f V, \qquad P_e = k_e B_{\max}^2 f^2 t^2 V$$

![[dc-net-05-airgap-magnetic-circuit-mmf.webp|420]]
*Laminated iron ring with a $1\text{ mm}$ air gap comparing $0.1\%$ path length share against $48.4\%$ mmf drop share. Theraja Vol. I, Ch. 6, Ex. 6.13, p. 274.*

## 3. Worked answers

**1. Parallel batteries across a load.** $E_A = 12\text{ V}$, $r_A = 2\ \Omega$; $E_B = 8\text{ V}$, $r_B = 1\ \Omega$; $R_L = 10\ \Omega$.

- $V_L = \dfrac{12/2 + 8/1 + 0/10}{1/2 + 1/1 + 1/10} = \dfrac{14}{1.6} = \boxed{8.75\text{ V}}$
- $I_A = \dfrac{12\text{ V} - 8.75\text{ V}}{2\ \Omega} = \boxed{1.625\text{ A}}$ (discharging)
- $I_B = \dfrac{8\text{ V} - 8.75\text{ V}}{1\ \Omega} = \boxed{-0.750\text{ A}}$ ($0.750\text{ A}$ charging)
- $I_L = \dfrac{8.75\text{ V}}{10\ \Omega} = \boxed{0.875\text{ A}}$

**2. Unbalanced Wheatstone bridge and max power.** $V_s = 20\text{ V}$, $R_1 = 4\ \Omega$, $R_3 = 6\ \Omega$, $R_2 = 12\ \Omega$, $R_4 = 8\ \Omega$, $R_G = 10\ \Omega$.

- $V_B = 20\left(\dfrac{6}{4+6}\right) = 12.00\text{ V}$, $V_D = 20\left(\dfrac{8}{12+8}\right) = 8.00\text{ V}$
- $V_{\text{th}} = 12.00\text{ V} - 8.00\text{ V} = \boxed{4.00\text{ V}}$
- $R_{\text{th}} = (4 \parallel 6) + (12 \parallel 8) = 2.40 + 4.80 = \boxed{7.20\ \Omega}$
- $I_G = \dfrac{4.00\text{ V}}{7.20\ \Omega + 10\ \Omega} = \boxed{0.2326\text{ A}}$, $P_G = (0.2326\text{ A})^2(10\ \Omega) = \boxed{0.541\text{ W}}$
- $P_{\max} = \dfrac{(4.00\text{ V})^2}{4(7.20\ \Omega)} = \boxed{0.556\text{ W}}$ at $R_G = 7.20\ \Omega$

**3. Composite dielectric capacitor.** $A = 100\text{ cm}^2$, $d_1 = d_2 = d_3 = 1\text{ mm}$, $\varepsilon_r = 5.5, 2.2, 1.5$, $V = 5{,}000\text{ V}$.

- $\sum (d_k/\varepsilon_{rk}) = (10^{-3}\text{ m})\left(\dfrac{1}{5.5} + \dfrac{1}{2.2} + \dfrac{1}{1.5}\right) = 1.30303 \times 10^{-3}\text{ m}$
- $C = \dfrac{(8.854 \times 10^{-12}\text{ F/m})(0.0100\text{ m}^2)}{1.30303 \times 10^{-3}\text{ m}} = \boxed{67.95\text{ pF}}$
- $Q = CV = (67.949\text{ pF})(5{,}000\text{ V}) = \boxed{0.340\ \mu\text{C}}$, $D = Q/A = 33.975\ \mu\text{C/m}^2$
- $E_1 = \boxed{0.698\text{ MV/m}}$, $E_2 = \boxed{1.744\text{ MV/m}}$, $E_3 = \boxed{2.558\text{ MV/m}}$

**4. Series capacitor breakdown.** $C_1 = 2\ \mu\text{F}/200\text{ V}$, $C_2 = 5\ \mu\text{F}/500\text{ V}$, $C_3 = 10\ \mu\text{F}/100\text{ V}$.

- $C_{\text{eq}} = \left(\dfrac{1}{2} + \dfrac{1}{5} + \dfrac{1}{10}\right)^{-1} = 1.25\ \mu\text{F}$
- $Q_{\max} = 400,\ 2{,}500,\ 1{,}000\ \mu\text{C}$ ($C_1$ fails first)
- $V_{\max} = \dfrac{400\ \mu\text{C}}{1.25\ \mu\text{F}} = \boxed{320\text{ V}}$, $W = \dfrac{1}{2}(1.25\ \mu\text{F})(320\text{ V})^2 = \boxed{64.0\text{ mJ}}$

**5. Charge sharing and RC transient.** (a) $6\ \mu\text{F}$ at $200\text{ V}$ with $4\ \mu\text{F}$ at $50\text{ V}$; (b) $25\ \mu\text{F}$, $v_C(0^-) = 20\text{ V}$, $V_{\text{th}} = 100\text{ V}$, $R_{\text{th}} = 4\text{ k}\Omega$.

- $V_f = \dfrac{(6)(200) + (4)(50)}{6 + 4} = \boxed{140.0\text{ V}}$
- $\Delta W = \dfrac{1}{2}\left(\dfrac{6 \times 4}{6 + 4}\times 10^{-6}\text{ F}\right)(150\text{ V})^2 = \boxed{27.0\text{ mJ}}$
- $\tau = (4\text{ k}\Omega)(25\ \mu\text{F}) = \boxed{0.100\text{ s}}$, $v_C(0.15\text{ s}) = 100 - 80e^{-1.5} = \boxed{82.15\text{ V}}$
- $i_C(0.15\text{ s}) = \dfrac{80\text{ V}}{4\text{ k}\Omega}e^{-1.5} = \boxed{4.46\text{ mA}}$, $t_{80\text{ V}} = -0.100\ln(0.25) = \boxed{0.1386\text{ s}}$

**6. Coupled coils and RL kickback.** (a) $L_{\text{aid}} = 0.60\text{ H}$, $L_{\text{opp}} = 0.10\text{ H}$, $L_1 = 0.20\text{ H}$; (b) $L = 0.40\text{ H}$, $R_{\text{coil}} = 20\ \Omega$, $24\text{ V}$ DC, $R_{\text{dis}} = 180\ \Omega$.

- $M = \dfrac{0.60 - 0.10}{4} = \boxed{0.125\text{ H}}$, $L_2 = \dfrac{0.60 + 0.10}{2} - 0.20 = \boxed{0.150\text{ H}}$, $k = \dfrac{0.125}{\sqrt{0.20(0.150)}} = \boxed{0.722}$
- $I_{\text{ss}} = \dfrac{24\text{ V}}{20\ \Omega} = \boxed{1.200\text{ A}}$, $\tau_{\text{on}} = \dfrac{0.40\text{ H}}{20\ \Omega} = \boxed{20.0\text{ ms}}$, $i_L(20\text{ ms}) = 1.200(1 - e^{-1}) = \boxed{0.759\text{ A}}$
- $\tau_{\text{off}} = \dfrac{0.40\text{ H}}{200\ \Omega} = \boxed{2.00\text{ ms}}$, $V_{\text{spike}} = (1.200\text{ A})(180\ \Omega) = \boxed{216\text{ V}}$

**7. Air-gap magnetic circuit.** $\mu_r = 1{,}000$, $\ell_i = 800\text{ mm}$, $\ell_g = 1\text{ mm}$, $A_{\text{gross}} = 500\text{ mm}^2$, $N = 1{,}000$, $\lambda = 1.2$, $k_s = 0.9$, $\Phi_g = 0.50\text{ mWb}$.

- $A_g = 5.0 \times 10^{-4}\text{ m}^2$, $A_{\text{iron}} = 4.5 \times 10^{-4}\text{ m}^2$, $\Phi_i = 0.60\text{ mWb}$
- $\mathcal{F}_g = \dfrac{0.50\times 10^{-3}(10^{-3})}{\mu_0(5.0\times 10^{-4})} = 795.77\text{ A-t}$, $\mathcal{F}_i = \dfrac{0.60\times 10^{-3}(0.800)}{\mu_0(1{,}000)(4.5\times 10^{-4})} = 848.83\text{ A-t}$
- $\mathcal{F}_{\text{total}} = 1{,}644.60\text{ A-t}$, $I = \dfrac{1{,}644.60}{1{,}000} = \boxed{1.645\text{ A}}$ (air gap takes $48.4\%$ of mmf)
- $B_g = \dfrac{0.50\times 10^{-3}}{5.0\times 10^{-4}} = 1.000\text{ T}$, $F = \dfrac{(1.000)^2(5.0\times 10^{-4})}{2\mu_0} = \boxed{198.9\text{ N}}$

**8. Hysteresis loss.** Loop area $93\text{ cm}^2$, scales $0.1\text{ T/cm}$ and $50\text{ A-t/(m}\cdot\text{cm)}$, $V = 1{,}500\text{ cm}^3$, $f_1 = 65\text{ Hz}$, $B_1 = 1.3\text{ T}$; then $f_2 = 60\text{ Hz}$, $B_2 = 1.0\text{ T}$.

- $w_h = (93)(0.1)(50) = \boxed{465\text{ J/(m}^3\cdot\text{cycle)}}$
- $P_{h1} = (465)(1.50\times 10^{-3}\text{ m}^3)(65\text{ Hz}) = \boxed{45.3\text{ W}}$
- $P_{h2} = (45.3375\text{ W})\left(\dfrac{1.0}{1.3}\right)^{1.6}\left(\dfrac{60}{65}\right) = \boxed{27.5\text{ W}}$

## 4. Traps

- **Superposing power directly:** Never add $P_1 + P_2$ in Superposition. Add linear branch currents or voltages first, then compute $P = I^2 R$ once.
- **Deactivating dependent sources:** Keep dependent sources active when finding $R_{\text{th}}$ or using Superposition; only independent sources are shorted or opened.
- **Closed-circuit bridge voltages:** Compute $V_{\text{th}} = V_B - V_D$ with $R_G$ removed.
- **Adding series capacitor voltage ratings:** Check $Q_{\max,k} = C_k V_{\text{rated},k}$ for every capacitor; the smallest $Q_{\max}$ limits the string.
- **Energy conservation in charge sharing:** Parallel connection of charged capacitors conserves charge, never energy.
- **Pre-switch resistance in $\tau$:** Always use $R_{\text{th}}$ seen by $C$ or $L$ after switching ($t > 0$).
- **Coupled-coil factor of 4:** $L_{\text{aid}} - L_{\text{opp}} = 4M$, not $2M$.
- **RL discharge loop resistance:** Time constant uses $R_{\text{off}} = R_{\text{coil}} + R_{\text{dis}}$, while terminal spike voltage is $I_0 R_{\text{dis}}$.
- **Stacking and leakage factors:** Apply $k_s$ only to the iron area (never the air gap), and use $\Phi_i = \lambda \Phi_g$ ($\lambda > 1$) so the iron carries the larger flux.
- **Three-limb cores and horseshoe magnets:** Sum mmf around central limb plus one outer limb only. Multiply $F = B^2 A / (2\mu_0)$ by 2 for a two-pole horseshoe magnet.
- **Textbook misprint (Theraja Vol. I, Ch. 5, Ex. 5.5, p. 220):** Prints $C = 292\text{ pF}$ and fields summing to $21{,}500\text{ V}$; the stated geometry yields $67.95\text{ pF}$ and drops summing to $5{,}000.0\text{ V}$.
