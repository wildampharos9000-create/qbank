---
type: drill-set
generated: drill_to_md
drill: mech-pneumatic-and-hydraulic-fluid-power
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechatronics Engineering
semester: 4th Year - 1st Semester
topic: "Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation"
companion: "[[Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation - Reviewer]]"
tags:
  - drill
---
# Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation - Reviewer]].

## Formulas from memory

> [!question]- FPF1. Theoretical flow rate $Q_{\text{th}}$, volumetric efficiency $\eta_v$, mechanical efficiency $\eta_m$, and overall efficiency $\eta_o$ of a positive-displacement hydraulic pump
> $$Q_{\text{th}} = V_d \frac{N}{60} = \frac{V_{d,\text{cc}} N}{1000}\text{ L/min}, \qquad \eta_v = \frac{Q_{\text{act}}}{Q_{\text{th}}}, \qquad T_{\text{th}} = \frac{P V_d}{2\pi}, \qquad \eta_m = \frac{T_{\text{th}}}{T_{\text{act}}}, \qquad \eta_o = \eta_v \eta_m = \frac{P_{\text{hyd}}}{P_{\text{shaft}}}$$

> [!question]- FPF2. Hydraulic output power $P_{\text{hyd}}$ (in SI and practical bar-L/min units) and steady-state oil heat load $\dot{Q}_{\text{heat}}$
> $$P_{\text{hyd}} = P Q_{\text{act}} = \frac{P_{\text{bar}} Q_{\text{L/min}}}{600}\text{ kW}, \qquad \dot{Q}_{\text{heat}} = P_{\text{shaft}} - P_{\text{useful}}$$ Reservoir volume is typically sized at $V_{\text{res}} = 3\text{ to }5 \times Q_{\text{pump}}$ (in L/min).

> [!question]- FPF3. Meter-out rod-end pressure $P_{\text{rod}}$ under load $F_{\text{load}}$ and peak zero-load intensified pressure $P_{\text{rod,max}}$
> $$P_{\text{rod}} = \frac{P_{\text{relief}} A_{\text{cap}} - F_{\text{load}}}{A_{\text{rod}}}, \qquad P_{\text{rod,max}} = P_{\text{relief}} \left(\frac{A_{\text{cap}}}{A_{\text{rod}}}\right)$$ With a $2:1$ area ratio, zero-load rod-side pressure doubles $P_{\text{relief}}$.

> [!question]- FPF4. Regenerative (differential) cylinder extension force $F_{\text{ext,reg}}$, extension speed $v_{\text{ext,reg}}$, and the equal-speed condition ($v_{\text{ext,reg}} = v_{\text{ret}}$)
> $$F_{\text{ext,reg}} = P A_{\text{rod,bar}}, \qquad v_{\text{ext,reg}} = \frac{Q_p}{A_{\text{rod,bar}}}$$ where $A_{\text{rod,bar}} = \frac{\pi}{4} d_r^2$. Equal extension and retraction speed occurs when $A_{\text{cap}} = 2 A_{\text{rod}}$, or $D_p = \sqrt{2}\,d_r \approx 1.414\,d_r$.

> [!question]- FPF5. Gas-charged hydraulic accumulator volume $V_0$ for (a) slow isothermal charge and discharge ($n = 1.0$) and (b) slow isothermal charge ($P_0 \to P_3$) followed by rapid adiabatic discharge ($P_3 \to P_2$, $n = 1.4$)
> $$V_{0,\text{iso}} = \frac{\Delta V}{(P_0/P_2) - (P_0/P_3)}, \qquad V_{0,\text{ad}} = \frac{\Delta V}{(P_0/P_3)\left[(P_3/P_2)^{1/n} - 1\right]}$$ All pressures $P_0, P_2, P_3$ must be **absolute**, with precharge $P_0 = 0.85\text{ to }0.90\,P_2$.

> [!question]- FPF6. Minimum hydraulic tube inside diameter $D_{\min}$, Darcy-Weisbach friction drop $\Delta P_f$, and minor fitting drop $\Delta P_{\text{minor}}$
> $$D_{\min} = \sqrt{\frac{4Q}{\pi V_{\max}}}, \qquad \Delta P_f = f\left(\frac{L}{D}\right)\frac{\rho V^2}{2}, \qquad \Delta P_{\text{minor}} = \left(\sum K\right)\frac{\rho V^2}{2}$$ For laminar oil flow ($Re = VD/\nu < 2300$), $f = 64/Re$ and $\Delta P_f \propto 1/D^4$.

> [!question]- FPF7. Hydraulic valve metric flow factor $K_v$, US flow coefficient $C_v$, and conversion between them
> $$Q_{\text{m}^3\text{/h}} = K_v\sqrt{\frac{\Delta P_{\text{bar}}}{SG}} \implies \Delta P_{\text{bar}} = SG\left(\frac{Q_{\text{m}^3\text{/h}}}{K_v}\right)^2, \qquad Q_{\text{gpm}} = C_v\sqrt{\frac{\Delta P_{\text{psi}}}{SG}}, \qquad K_v = 0.865\,C_v \ (C_v = 1.156\,K_v)$$

> [!question]- FPF8. Pneumatic air receiver tank volume $V_r$ to handle a demand surge $Q_{\text{demand}} > Q_{\text{comp}}$ over duration $t$
> $$V_r = \frac{t\,(Q_{\text{demand}} - Q_{\text{comp}})\,P_{\text{atm}}}{P_{\max} - P_{\min}}$$ with $Q_{\text{demand}}$ and $Q_{\text{comp}}$ in free-air delivery (FAD) units and $P_{\text{atm}} = 1.013\text{ bar abs}$.

> [!question]- FPF9. Critical pressure ratio for choked sonic flow of ideal air ($k = 1.4$) and ISO 6358 choked vs. subsonic flow equations
> $$\left(\frac{P_{2,\text{abs}}}{P_{1,\text{abs}}}\right)_{\text{crit}} = \left(\frac{2}{k+1}\right)^{\frac{k}{k-1}} = 0.5283$$ Choked ($P_{2,\text{abs}}/P_{1,\text{abs}} \le b$): $Q_{\text{FAD}} = C P_{1,\text{abs}}$. Subsonic ($> b$): $Q_{\text{FAD}} = C P_{1,\text{abs}}\sqrt{1 - \left(\frac{P_{2,\text{abs}}/P_{1,\text{abs}} - b}{1 - b}\right)^2}$.

> [!question]- FPF10. DC solenoid steady-state current $I_{\text{ss}}$, power dissipation $P_{\text{coil}}$, stored magnetic energy $E_{\text{mag}}$, and inductive flyback current decay time $t_{\text{off}}$
> $$I_{\text{ss}} = \frac{V_{\text{DC}}}{R}, \qquad P_{\text{coil}} = V_{\text{DC}} I_{\text{ss}}, \qquad E_{\text{mag}} = \frac{1}{2} L I_{\text{ss}}^2, \qquad t_{\text{off}} = \frac{L}{R}\ln\!\left(1 + \frac{V_{\text{DC}}}{V_{\text{clamp}}}\right)$$ with $V_{\text{clamp}} = V_f$ (diode only) or $V_f + V_Z$ (diode + Zener).

> [!question]- FPF11. Pure pneumatic cascade reversing valve count for $n$ groups, plus total cycle time $t_{\text{cyc}}$ and hourly throughput $\dot{N}_{\text{parts/h}}$
> $$N_{\text{rev}} = n - 1, \qquad t_{\text{cyc}} = \sum_i \frac{L_i}{v_i} + \sum t_{\text{dwell}} + N_{\text{sw}} t_{\text{sw}}, \qquad \dot{N}_{\text{parts/h}} = \frac{3600}{t_{\text{cyc}}}$$ with $t_{\text{cyc}}$ in seconds per part.

> [!question]- FPF12. Counterbalance valve standard pressure setting rule for a hanging vertical load $W$ supported on rod-end area $A_{\text{rod}}$
> $$P_{\text{CB}} = 1.3 \left(\frac{W}{A_{\text{rod}}}\right)$$ The $30\%$ margin holds the load statically without drifting, while an external pilot line from the cap port assists opening during controlled lowering.


## Problems with fresh numbers

### FPP1

An axial-piston hydraulic pump has geometric displacement $V_d = 60\text{ cm}^3\text{/rev}$ and runs at $N = 1450\text{ rpm}$. At discharge pressure $P = 120\text{ bar}$, it delivers $Q_{\text{act}} = 78.3\text{ L/min}$ with input shaft torque $T_{\text{act}} = 126\text{ N}\cdot\text{m}$. The machine actuators perform $P_{\text{useful}} = 12.2\text{ kW}$ of average useful work.

> [!question]- Part 1. Find the volumetric efficiency $\eta_v$, mechanical efficiency $\eta_m$, and overall efficiency $\eta_o$ in percent.
> **Hint**
>
> $Q_{\text{th}} = V_{d,\text{cc}} N / 1000$, $T_{\text{th}} = P_{\text{bar}} V_{d,\text{cc}} / (20\pi)$, $\eta_o = \eta_v \eta_m$.
>
> **Work**
>
> $Q_{\text{th}} = (60)(1450)/1000 = 87.00\text{ L/min}$, $\eta_v = 78.3/87.00 = 90.00\%$; $T_{\text{th}} = (120)(60)/(20\pi) = 114.59\text{ N}\cdot\text{m}$, $\eta_m = 114.59/126 = 90.95\%$; $\eta_o = 81.85\%$.
>
> **Answer:** $eta_v = 90.00$ %; $eta_m = 90.95$ %; $eta_o = 81.85$ %

> [!question]- Part 2. Find the hydraulic output power $P_{\text{hyd}}$ and input shaft power $P_{\text{shaft}}$ in kW.
> **Hint**
>
> $P_{\text{hyd}} = P_{\text{bar}} Q_{\text{act}} / 600$ and $P_{\text{shaft}} = P_{\text{hyd}} / \eta_o$.
>
> **Work**
>
> $P_{\text{hyd}} = (120)(78.3)/600 = 15.66\text{ kW}$; $P_{\text{shaft}} = 15.66 / (81.85/100) = 19.13\text{ kW}$.
>
> **Answer:** $P_hyd = 15.66$ kW; $P_shaft = 19.13$ kW

> [!question]- Part 3. Find the steady-state heat load $\dot{Q}_{\text{heat}}$ entering the oil in kW.
> **Hint**
>
> $\dot{Q}_{\text{heat}} = P_{\text{shaft}} - P_{\text{useful}}$.
>
> **Work**
>
> $\dot{Q}_{\text{heat}} = 19.13 - 12.2 = 6.93\text{ kW}$.
>
> **Answer:** $Q_heat = 6.932$ kW

### FPP2

A double-acting hydraulic cylinder with bore $D_p = 100\text{ mm}$ and rod diameter $d_r = 70\text{ mm}$ extends at $v = 45\text{ mm/s}$ against a resistive load $F_{\text{load}} = 60\text{ kN}$. A fixed-displacement pump delivers $Q_{\text{pump}} = 60\text{ L/min}$ with its relief valve set at $P_{\text{relief}} = 17\text{ MPa}$. Neglect seal friction and line losses.

> [!question]- Part 1. Find the required cap-end flow $Q_{\text{cap}}$ and excess flow $Q_{\text{excess}}$ in L/min.
> **Hint**
>
> $A_{\text{cap}} = \frac{\pi}{4} D_p^2$, $Q_{\text{cap}} = A_{\text{cap}} v$, and $Q_{\text{excess}} = Q_{\text{pump}} - Q_{\text{cap}}$.
>
> **Work**
>
> $Q_{\text{cap}} = A_{\text{cap}} v = 21.21\text{ L/min}$; $Q_{\text{excess}} = 60 - 21.21 = 38.79\text{ L/min}$.
>
> **Answer:** $Q_cap = 21.21$ L/min; $Q_excess = 38.79$ L/min

> [!question]- Part 2. For a meter-out circuit, find the loaded rod-end pressure $P_{\text{rod,loaded}}$ and peak zero-load intensified pressure $P_{\text{rod,max}}$ in MPa.
> **Hint**
>
> $P_{\text{rod}} = (P_{\text{relief}} A_{\text{cap}} - F_{\text{load}})/A_{\text{rod}}$ and $P_{\text{rod,max}} = P_{\text{relief}}(A_{\text{cap}}/A_{\text{rod}})$.
>
> **Work**
>
> $P_{\text{rod,loaded}} = 18.35\text{ MPa}$; at $F_{\text{load}} = 0$, $P_{\text{rod,max}} = 17(A_{\text{cap}}/A_{\text{rod}}) = 33.33\text{ MPa}$.
>
> **Answer:** $P_rod_loaded = 18.35$ MPa; $P_rod_max = 33.33$ MPa

> [!question]- Part 3. Find the circuit efficiency for meter-out ($\eta_{\text{MO}}$) versus bleed-off ($\eta_{\text{BO}}$) speed control in percent.
> **Hint**
>
> $P_{\text{useful}} = F_{\text{load}} v$; meter-out runs at $P_{\text{relief}}$, while bleed-off runs at $P_{\text{cap,BO}} = F_{\text{load}}/A_{\text{cap}}$.
>
> **Work**
>
> $P_{\text{useful}} = 2.70\text{ kW}$; $P_{\text{in,MO}} = 17.00\text{ kW} \implies \eta_{\text{MO}} = 15.9\%$; $P_{\text{in,BO}} = 7.64\text{ kW} \implies \eta_{\text{BO}} = 35.3\%$.
>
> **Answer:** $eta_MO = 15.88$ %; $eta_BO = 35.34$ %

### FPP3

Part A: A double-acting cylinder ($D_p = 125\text{ mm}$, $d_r = 70\text{ mm}$) runs in a regenerative extension circuit supplied by $Q_p = 38\text{ L/min}$ at $P = 15\text{ MPa}$. Part B: A dry-nitrogen bladder accumulator must deliver $\Delta V = 7.0\text{ L}$ of usable oil between $P_3 = 250\text{ bar abs}$ and $P_2 = 110\text{ bar abs}$ with precharge $P_0 = 96.8\text{ bar abs}$.

> [!question]- Part 1. For the regenerative circuit, find extension speed $v_{\text{ext,reg}}$ (mm/s), net force $F_{\text{ext,reg}}$ (kN), and total cap-end flow $Q_{\text{cap,reg}}$ (L/min).
> **Hint**
>
> Use rod cross-sectional area $A_{\text{rod,bar}} = \frac{\pi}{4} d_r^2$: $v_{\text{ext,reg}} = Q_p / A_{\text{rod,bar}}$, $F_{\text{ext,reg}} = P A_{\text{rod,bar}}$, and $Q_{\text{cap,reg}} = A_{\text{cap}} v_{\text{ext,reg}}$.
>
> **Work**
>
> $v_{\text{ext,reg}} = 164.6\text{ mm/s}$, $F_{\text{ext,reg}} = 57.73\text{ kN}$, $Q_{\text{cap,reg}} = 121.17\text{ L/min}$.
>
> **Answer:** $v_ext_reg = 164.6$ mm/s; $F_ext_reg = 57.73$ kN; $Q_cap_reg = 121.17$ L/min

> [!question]- Part 2. Find the required nominal accumulator volume $V_0$ (in L) for (i) slow isothermal discharge ($n = 1.0$) and (ii) slow isothermal charge followed by rapid adiabatic discharge ($n = 1.4$).
> **Hint**
>
> $V_{0,\text{iso}} = \Delta V / (P_0/P_2 - P_0/P_3)$ and $V_{0,\text{ad}} = \Delta V / [(P_0/P_3)((P_3/P_2)^{1/1.4} - 1)]$.
>
> **Work**
>
> $V_{0,\text{iso}} = 7.0 / (96.8/110 - 96.8/250) = 14.20\text{ L}$; $V_{0,\text{ad}} = 22.67\text{ L}$.
>
> **Answer:** $V0_iso = 14.20$ L; $V0_ad = 22.67$ L

### FPP4

A hydraulic power pack pumps $Q = 42\text{ L/min}$ of mineral oil ($SG = 0.88$, kinematic viscosity $\nu = 46\text{ cSt}$) through a $L = 12\text{ m}$ steel pressure tube of inside diameter $D = 18\text{ mm}$. The line has fittings with total minor-loss coefficient $\sum K = 3.6$ and a 4/3 directional control valve rated at $K_v = 3.0\text{ m}^3\text{/h}$.

> [!question]- Part 1. Find the oil velocity $V$ (m/s) and Reynolds number $Re$ (confirming laminar flow $Re < 2300$).
> **Hint**
>
> $V = Q / (\frac{\pi}{4} D^2)$ and $Re = VD/\nu$ with $\nu$ in $\text{m}^2\text{/s}$ ($1\text{ cSt} = 10^{-6}\text{ m}^2\text{/s}$).
>
> **Work**
>
> $V = 2.75\text{ m/s}$, $Re = 1,076 < 2300$ (laminar, $f = 64/Re = 0.0595$).
>
> **Answer:** $V = 2.751$ m/s; $Re = 1,076$

> [!question]- Part 2. Find the straight-tube friction drop $\Delta P_f$, minor fitting drop $\Delta P_{\text{minor}}$, and valve drop $\Delta P_{\text{valve}}$ in bar.
> **Hint**
>
> $\Delta P_f = f(L/D)(\rho V^2/2)$, $\Delta P_{\text{minor}} = (\sum K)(\rho V^2/2)$, and $\Delta P_{\text{valve}} = SG(Q_{\text{m}^3\text{/h}}/K_v)^2$.
>
> **Work**
>
> $\Delta P_f = 1.32\text{ bar}$, $\Delta P_{\text{minor}} = 0.12\text{ bar}$, $\Delta P_{\text{valve}} = 0.62\text{ bar}$.
>
> **Answer:** $dP_f = 1.320$ bar; $dP_minor = 0.1199$ bar; $dP_valve = 0.6209$ bar

> [!question]- Part 3. Find the total pressure drop $\Delta P_{\text{total}}$ (bar) and wasted hydraulic power $P_{\text{loss}}$ (W).
> **Hint**
>
> $\Delta P_{\text{total}} = \Delta P_f + \Delta P_{\text{minor}} + \Delta P_{\text{valve}}$ and $P_{\text{loss}} = \Delta P_{\text{total}} Q$.
>
> **Work**
>
> $\Delta P_{\text{total}} = 2.06\text{ bar}$; $P_{\text{loss}} = (2.06 \times 10^5)(0.000700) = 144.2\text{ W}$.
>
> **Answer:** $dP_total = 2.061$ bar; $P_loss = 144.2$ W

### FPP5

A plant compressor supplies $Q_{\text{comp}} = 375\text{ L/min}$ (FAD). During a $t = 3.5\text{ min}$ surge, demand rises to $Q_{\text{demand}} = 850\text{ L/min}$ (FAD) while receiver pressure may drop from $P_{\max} = 8.0\text{ bar}$ gauge to $P_{\min} = 5.5\text{ bar}$ gauge ($P_{\text{atm}} = 1.013\text{ bar}$). Downstream, a 5/2 valve with ISO 6358 sonic conductance $C = 1.4\text{ L/(s}\cdot\text{bar)}$ operates at $P_1 = 5.0\text{ bar}$ gauge inlet and $P_2 = 1.5\text{ bar}$ gauge outlet.

> [!question]- Part 1. Find the minimum required air receiver volume $V_r$ in liters.
> **Hint**
>
> $V_r = t(Q_{\text{demand}} - Q_{\text{comp}})P_{\text{atm}} / (P_{\max} - P_{\min})$.
>
> **Work**
>
> $V_r = (3.5)(850 - 375)(1.013) / (8.0 - 5.5) = 673.6\text{ L}$.
>
> **Answer:** $V_r = 673.6$ L

> [!question]- Part 2. Find the absolute pressure ratio $P_{2,\text{abs}}/P_{1,\text{abs}}$ (confirming choked flow $\le 0.5283$).
> **Hint**
>
> Add $1.013\text{ bar}$ to both gauge pressures before dividing.
>
> **Work**
>
> $P_{1,\text{abs}} = 6.013\text{ bar}$, $P_{2,\text{abs}} = 2.513\text{ bar}$, ratio $= 0.4179 \le 0.5283$ (choked).
>
> **Answer:** $P2/P1 = 0.4179$

> [!question]- Part 3. Find the choked free-air flow rate $Q_{\text{FAD}}$ through the valve in L/s and L/min.
> **Hint**
>
> For choked flow, $Q_{\text{FAD}} = C P_{1,\text{abs}}$.
>
> **Work**
>
> $Q_{\text{FAD}} = (1.4)(6.013) = 8.42\text{ L/s} = 505.1\text{ L/min}$.
>
> **Answer:** $Q_FAD (L/s) = 8.418$ L/s; $Q_FAD (L/min) = 505.1$ L/min

### FPP6

A $24.0\text{ V DC}$ pneumatic manifold uses 5/2 solenoid coils each having resistance $R = 150\ \Omega$ and inductance $L = 300\text{ mH}$. At most 7 coils are energized simultaneously, and the power supply requires a 20% design margin.

> [!question]- Part 1. Find the steady-state coil current $I_{\text{ss}}$ (A), coil power $P_{\text{coil}}$ (W), and stored magnetic energy $E_{\text{mag}}$ (mJ).
> **Hint**
>
> $I_{\text{ss}} = V_{\text{DC}}/R$, $P_{\text{coil}} = V_{\text{DC}} I_{\text{ss}}$, $E_{\text{mag}} = \frac{1}{2} L I_{\text{ss}}^2$.
>
> **Work**
>
> $I_{\text{ss}} = 24.0/150 = 0.160\text{ A}$, $P_{\text{coil}} = 3.84\text{ W}$, $E_{\text{mag}} = 3.84\text{ mJ}$.
>
> **Answer:** $I_ss = 0.1600$ A; $P_coil = 3.840$ W; $E_mag = 3.840$ mJ

> [!question]- Part 2. Find the exact current decay time $t_{\text{off}}$ (ms) using (i) a bare freewheeling diode ($V_f = 0.7\text{ V}$) and (ii) a diode plus $30\text{ V}$ Zener ($V_{\text{clamp}} = 30 + 0.7\text{ V}$).
> **Hint**
>
> $t_{\text{off}} = (L/R)\ln(1 + V_{\text{DC}}/V_{\text{clamp}})$.
>
> **Work**
>
> $\tau = 2.00\text{ ms}$; $t_{\text{off,diode}} = 7.13\text{ ms}$; $t_{\text{off,Zener}} = 1.16\text{ ms}$.
>
> **Answer:** $t_off_diode = 7.127$ ms; $t_off_Zener = 1.155$ ms

> [!question]- Part 3. Find the minimum $24\text{ V}$ power supply current $I_{\text{PSU}}$ (A) and power $P_{\text{PSU}}$ (W) including the 20% margin.
> **Hint**
>
> Multiply 7 simultaneous coils by $(1 + 20/100)$.
>
> **Work**
>
> $I_{\text{PSU}} = (1 + 20/100)(7)(0.160) = 1.34\text{ A}$; $P_{\text{PSU}} = 32.3\text{ W}$.
>
> **Answer:** $I_PSU = 1.344$ A; $P_PSU = 32.26$ W

### FPP7

An automated clamp-and-punch station executes $A+ B+ (\text{dwell } 0.70\text{ s}) B- A-$. Cylinder A has stroke $L_A = 80\text{ mm}$ ($v_{A+} = 280\text{ mm/s}$, $v_{A-} = 360\text{ mm/s}$). Cylinder B has stroke $L_B = 120\text{ mm}$ ($v_{B+} = 140\text{ mm/s}$, $v_{B-} = 280\text{ mm/s}$). Each of the 5 state transitions adds $t_{\text{sw}} = 0.04\text{ s}$ of switching delay.

> [!question]- Part 1. Find the total cycle time $t_{\text{cyc}}$ in seconds.
> **Hint**
>
> $t_{\text{cyc}} = L_A/v_{A+} + L_A/v_{A-} + L_B/v_{B+} + L_B/v_{B-} + t_{\text{dwell}} + 5 t_{\text{sw}}$.
>
> **Work**
>
> $t_{\text{cyc}} = 0.29 + 0.22 + 0.86 + 0.43 + 0.70 + 0.20 = 2.69\text{ s}$.
>
> **Answer:** $t_cyc = 2.694$ s

> [!question]- Part 2. Find the theoretical production throughput in parts/min and parts/h.
> **Hint**
>
> $\dot{N}_{\text{parts/min}} = 60 / t_{\text{cyc}}$ and $\dot{N}_{\text{parts/h}} = 3600 / t_{\text{cyc}}$.
>
> **Work**
>
> $\dot{N}_{\text{parts/min}} = 60 / 2.69 = 22.27\text{ parts/min}$; $\dot{N}_{\text{parts/h}} = 3600 / 2.69 = 1,336.5\text{ parts/h}$.
>
> **Answer:** $parts/min = 22.27$ parts/min; $parts/h = 1,336.5$ parts/h


## Terms

> [!question]- FPT1. Hydraulic power unit (HPU)
> The self-contained prime-mover and conditioning assembly (vented baffled reservoir, coarse suction strainer, motor-driven positive-displacement pump, safety relief valve, oil cooler, and fine return filter) that supplies pressurized oil and keeps oil within $45\text{ to }60\ ^\circ\text{C}$.

> [!question]- FPT2. Pressure override (in a relief valve)
> The pressure rise above cracking pressure required for a relief valve to pass full pump flow ($15\text{ to }30\%$ in a direct-acting poppet valve, versus $3\text{ to }5\%$ in a pilot-operated compound relief valve).

> [!question]- FPT3. Meter-in, meter-out, and bleed-off flow control
> Meter-in throttles oil entering the cylinder (resistive loads only); meter-out throttles oil leaving the cylinder (holds overrunning loads, risks rod-side intensification); bleed-off diverts excess flow to tank at load pressure (highest efficiency, no overrunning load control).

> [!question]- FPT4. Regenerative (differential) hydraulic circuit
> A circuit that connects both cap-end and rod-end ports to supply pressure $P$ during extension so rod oil recirculates to the cap end, trading force for speed so both depend on the rod cross-sectional area $A_{\text{rod,bar}}$.

> [!question]- FPT5. Gas-charged hydraulic accumulator
> A steel pressure vessel storing pressurized oil against dry nitrogen ($\text{N}_2$) precharged to $P_0 = 0.85\text{ to }0.90\,P_{\min}$ (abs) to supply flow bursts, damp hydraulic shock, or make up leakage.

> [!question]- FPT6. FRL service unit
> Point-of-use compressed-air preparation installed in strict order: Filter ($5\text{ to }40\ \mu\text{m}$), relieving Regulator (holds constant working pressure, typically $6\text{ bar}$), and optional Lubricator (omitted on pre-lubricated cylinders).

> [!question]- FPT7. Shuttle valve (OR) and dual-pressure valve (AND)
> A shuttle valve passes air to its output when either of two inputs is pressurized (pneumatic OR gate); a dual-pressure valve outputs air only when both inputs are pressurized simultaneously (pneumatic AND gate, used in two-hand safety controls).

> [!question]- FPT8. Quick-exhaust valve (QEV)
> An auxiliary valve mounted directly on a cylinder port that vents exhausting air straight to atmosphere through a wide local silencer when the 5/2 valve shifts, bypassing tubing and valve restrictions to increase cylinder speed.

> [!question]- FPT9. Monostable vs. bistable 5/2 solenoid valve
> A monostable valve (1 coil + return spring) requires continuous power to stay shifted and returns home on power loss; a bistable valve (2 coils, detented) shifts on a momentary pulse ($> 30\text{ ms}$) and freezes in its last state on power loss.

> [!question]- FPT10. Trapped signal and cascade method
> A trapped signal occurs when a held limit switch opposes a new pilot command on a bistable valve and stalls the spool; the cascade method splits the sequence into groups with no repeated cylinder letter per group so opposing lines lose power at group boundaries.


## Theory check

> [!question]- FPC1. Why does a hydraulic pump suction line use only a coarse strainer ($100\text{ to }150\ \mu\text{m}$) and low fluid velocity ($0.6\text{ to }1.2\text{ m/s}$) instead of a fine micron filter?
> A fine suction filter or high intake velocity creates excessive vacuum drop below the oil vapor pressure, triggering pump cavitation (dissolved air and oil vapor bubbles imploding against gears or pistons). Fine filtration ($5\text{ to }25\ \mu\text{m}$) belongs on the return or pressure line.

> [!question]- FPC2. Which hydraulic pressure-control valve is normally open, and why do both pressure-reducing and sequence valves require an external drain to tank?
> Only the pressure-reducing valve is normally open (relief, unloading, sequence, and counterbalance valves are normally closed). Sequence and pressure-reducing valves have pressurized outlet ports during operation, so an internal drain would add outlet back-pressure to the spring and lock the valve shut.

> [!question]- FPC3. Why must a lowering vertical hydraulic load use meter-out (or a counterbalance valve) rather than meter-in, and what hazard must you check in meter-out?
> A lowering load is an overrunning (aiding) load that pulls the piston faster than pump flow and cavitates the cap end if only inlet oil is throttled. Meter-out traps rod-side back-pressure to cushion the load, but you must check rod-side pressure intensification $P_{\text{rod,max}} = P_{\text{relief}}(A_{\text{cap}}/A_{\text{rod}})$ against seal and hose ratings.

> [!question]- FPC4. Why must hydraulic accumulators be precharged with dry nitrogen ($\text{N}_2$) rather than compressed air or oxygen, and why is an adiabatic accumulator shell larger than an isothermal one?
> Compressed air or oxygen mixed with mineral hydraulic oil under high pressure causes a violent diesel-ignition explosion, so inert dry nitrogen is mandatory. Rapid adiabatic expansion cools the gas so pressure drops faster, requiring a larger shell $V_0$ to deliver the same usable oil volume $\Delta V$.

> [!question]- FPC5. What happens to straight-tube friction pressure drop $\Delta P_f$ in laminar hydraulic oil flow ($Re < 2300$) if the tube inside diameter is cut in half at constant flow rate?
> It increases by a factor of $16$. In Hagen-Poiseuille laminar flow, $\Delta P_f = \frac{128 \mu L Q}{\pi D^4} \propto D^{-4}$, so halving $D$ multiplies $\Delta P_f$ by $2^4 = 16$.

> [!question]- FPC6. In ISO 6358 pneumatic flow, what physically happens once $P_{2,\text{abs}}/P_{1,\text{abs}} \le b$, and why does lowering $P_2$ further not increase flow?
> Air velocity in the valve throat reaches the local speed of sound (Mach 1, choked flow). Pressure disturbances downstream can no longer propagate upstream past the sonic throat, so mass and free-air flow rate depend only on upstream absolute pressure $P_{1,\text{abs}}$.

> [!question]- FPC7. Why does adding a $24\text{ V}$ Zener diode in series with a solenoid's freewheeling diode cut valve drop-out lag by roughly $5\times$, and why are E-stops wired normally closed (NC)?
> A bare diode clamps turn-off voltage to $0.7\text{ V}$, causing slow $RL$ current decay; adding a $24\text{ V}$ Zener raises $V_{\text{clamp}}$ to $24.7\text{ V}$ and drains magnetic energy much faster while staying safe for PLC transistors. Wiring E-stops NC ensures a broken wire or loose terminal drops the input to $0\text{ V}$ and triggers a fail-safe stop.

> [!question]- FPC8. Partition the pneumatic sequence $A+ B+ C+ C- B- A-$ into cascade groups, state how many pneumatic reversing valves are required, and explain how a PLC step-flag (SFC) avoids trapped signals.
> Splitting before $C$ repeats gives 2 groups: Group I = $\{A+, B+, C+\}$ and Group II = $\{C-, B-, A-\}$, needing $n - 1 = 1$ bistable 5/2 reversing valve. A PLC step-flag (SFC) assigns one mutually exclusive memory bit per step so only one step can energize its solenoid at a time.
