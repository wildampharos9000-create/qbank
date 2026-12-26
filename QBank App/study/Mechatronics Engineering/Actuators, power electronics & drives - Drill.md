---
type: drill-set
generated: drill_to_md
drill: mech-actuators-power-electronics-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechatronics Engineering
semester: 4th Year - 1st Semester
topic: "Actuators, power electronics & drives"
companion: "[[Actuators, power electronics & drives - Reviewer]]"
tags:
  - drill
---
# Actuators, power electronics & drives - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Actuators, power electronics & drives - Reviewer]].

## Formulas from memory

> [!question]- ACTF1. Power MOSFET conduction loss for steady inductive load current $I_a$ at duty cycle $D$
> $$P_{\text{cond}} = I_{\text{rms}}^2 R_{DS(\text{on})} = D I_a^2 R_{DS(\text{on})}$$ in W, using the hot (elevated-$T_J$) value of $R_{DS(\text{on})}$ in $\Omega$.

> [!question]- ACTF2. Piecewise-linear switching transition loss $P_{\text{sw}}$ for a hard-switched MOSFET or IGBT
> $$P_{\text{sw}} = \frac{1}{2} V_s I_a (t_r + t_f) f_{\text{sw}}$$ in W, with bus voltage $V_s$ in V, load current $I_a$ in A, rise/fall times $t_r, t_f$ in s, and switching frequency $f_{\text{sw}}$ in Hz.

> [!question]- ACTF3. Steady-state junction temperature $T_J$ and maximum allowable heatsink thermal resistance $\theta_{SA,\max}$
> $$T_J = T_A + P_{\text{tot}}(\theta_{JC} + \theta_{CS} + \theta_{SA}), \qquad \theta_{SA,\max} = \frac{T_{J,\max} - T_A}{P_{\text{tot}}} - \theta_{JC} - \theta_{CS}$$ with temperatures in $^\circ\text{C}$, $P_{\text{tot}} = P_{\text{cond}} + P_{\text{sw}}$ in W, and thermal resistances in $^\circ\text{C/W}$.

> [!question]- ACTF4. Average armature voltage $V_{\text{avg}}$ for unipolar vs. bipolar (locked anti-phase) H-bridge PWM
> Unipolar PWM: $$V_{\text{avg}} = D V_s$$ (range $0$ to $+V_s$). Bipolar PWM: $$V_{\text{avg}} = (2D - 1) V_s$$ (range $-V_s$ to $+V_s$, with $V_{\text{avg}} = 0$ at $D = 0.50$).

> [!question]- ACTF5. Unipolar PWM peak-to-peak armature current ripple $\Delta I_a$ and worst-case ripple
> $$\Delta I_a = \frac{V_s D(1 - D)}{L_a f_{\text{sw}}}$$ in A, reaching its maximum $\Delta I_{a,\max} = \frac{V_s}{4 L_a f_{\text{sw}}}$ at $D = 0.50$.

> [!question]- ACTF6. Ideal continuous-conduction voltage transfer ratios for buck, boost, and buck-boost DC-DC converters
> Buck: $$V_{\text{out}} = D V_{\text{in}}$$ Boost: $$V_{\text{out}} = \frac{V_{\text{in}}}{1 - D}$$ Buck-boost (inverting): $$V_{\text{out}} = -\frac{D}{1 - D} V_{\text{in}}$$

> [!question]- ACTF7. BLDC electrical frequency $f_e$, six-step commutation frequency $f_{\text{comm}}$, and SI motor constant conversion from $\text{V/krpm}$
> $$f_e = \frac{P N}{120}, \qquad f_{\text{comm}} = 6 f_e$$ in Hz (with $P$ poles and $N$ in rpm), and $$K_t\ [\text{N}\cdot\text{m/A}] = K_{e,\text{SI}}\ [\text{V/(rad/s)}] = \frac{K_{e,\text{V/krpm}}}{104.72}$$

> [!question]- ACTF8. Three-phase voltage-source inverter (VSI) linear SPWM line-to-line RMS output voltage and SVPWM maximum
> Linear SPWM ($m_a \le 1$): $$V_{LL,\text{rms}} = \frac{\sqrt{3}}{2\sqrt{2}} m_a V_{\text{dc}} \approx 0.612\, m_a V_{\text{dc}}$$ Space-vector PWM (SVPWM) raises the linear maximum by $15.5\%$ to $V_{LL,\text{rms}} = V_{\text{dc}} / \sqrt{2} \approx 0.707\, V_{\text{dc}}$.

> [!question]- ACTF9. Stepper step angle $\theta_s$, microstepped lead-screw resolution $\Delta x$, and ball-screw required torque $T_{\text{req}}$
> $$\theta_s = \frac{360^\circ}{m N_r}, \qquad \Delta x = \frac{p}{N_{\text{steps}} k_\mu}, \qquad T_{\text{req}} = \frac{F_a p}{2\pi \eta_s}$$ with $N_{\text{steps}} = 360^\circ / \theta_s$ and screw lead $p$ in m/rev when computing $T_{\text{req}}$ in $\text{N}\cdot\text{m}$.

> [!question]- ACTF10. Servo reflected load inertia $J_{\text{ref}}$, optimal gear ratio $N_g^*$ for maximum load acceleration, and cycle RMS torque $T_{\text{rms}}$
> $$J_{\text{ref}} = \frac{J_L}{N_g^2}, \qquad N_g^* = \sqrt{\frac{J_L}{J_m}}, \qquad T_{\text{rms}} = \sqrt{\frac{\sum T_i^2 t_i}{\sum t_i}}$$ with dwell time included in the denominator $\sum t_i$.

> [!question]- ACTF11. Double-acting cylinder areas, extension/retraction force and speed, hydraulic power, and pneumatic free air delivery (FAD)
> $$A_{\text{cap}} = \frac{\pi}{4} D_p^2, \quad A_{\text{rod}} = \frac{\pi}{4}(D_p^2 - d_r^2), \quad F = P A \eta_m, \quad v = \frac{Q}{A}, \quad P_{\text{hyd}} = P Q$$ and $$Q_{\text{FAD}} = (A_{\text{cap}} + A_{\text{rod}}) L n \left(\frac{P_g + P_{\text{atm}}}{P_{\text{atm}}}\right)$$ with $P_{\text{atm}} = 1.013\text{ bar}$.

> [!question]- ACTF12. Linear solenoid magnetic pull force $F$ and piezoelectric stack free displacement $\Delta L_0$, blocking force $F_{\text{block}}$, and loaded displacement $\Delta L$
> Solenoid: $$B = \frac{\mu_0 N I}{g}, \qquad F = \frac{B^2 A}{2\mu_0} = \frac{\mu_0 A (NI)^2}{2 g^2}$$ Piezo stack: $$\Delta L_0 = n d_{33} V, \qquad F_{\text{block}} = k_p \Delta L_0, \qquad \Delta L = \Delta L_0 \left(\frac{k_p}{k_p + k_L}\right)$$


## Problems with fresh numbers

### ACTP1

A 24 V DC PWM motor drive uses an $n$-channel power MOSFET carrying a steady inductive motor current of $I_a = 13$ A at duty cycle $D = 0.70$ and switching frequency $f_{\text{sw}} = 20$ kHz. At operating temperature, $R_{DS(\text{on})} = 0.045\ \Omega$, $t_r = 90$ ns, and $t_f = 70$ ns. Thermal resistances are $\theta_{JC} = 0.8\ ^\circ\text{C/W}$ and $\theta_{CS} = 0.6\ ^\circ\text{C/W}$, with ambient temperature $T_A = 40\ ^\circ\text{C}$ and $T_{J,\max} = 125\ ^\circ\text{C}$.

> [!question]- Part 1. Find the conduction loss $P_{\text{cond}}$ and switching loss $P_{\text{sw}}$ in W.
> **Hint**
>
> $P_{\text{cond}} = D I_a^2 R_{DS(\text{on})}$ and $P_{\text{sw}} = 0.5 V_s I_a (t_r + t_f) f_{\text{sw}}$.
>
> **Work**
>
> $P_{\text{cond}} = (0.70)(13)^2(0.045) = 5.32\text{ W}$; $P_{\text{sw}} = 0.5(24)(13)(90 + 70)\times 10^{-9}(20\times 10^3) = 0.499\text{ W}$; $P_{\text{tot}} = 5.823\text{ W}$.
>
> **Answer:** $P_cond = 5.323$ W; $P_sw = 0.4992$ W

> [!question]- Part 2. Find the maximum allowable heatsink thermal resistance $\theta_{SA,\max}$ in $^\circ\text{C/W}$.
> **Hint**
>
> $\theta_{SA,\max} = (T_{J,\max} - T_A) / P_{\text{tot}} - \theta_{JC} - \theta_{CS}$.
>
> **Work**
>
> $\theta_{SA,\max} = (125 - 40)/5.823 - 0.8 - 0.6 = 13.20\ ^\circ\text{C/W}$.
>
> **Answer:** $theta_SA,max = 13.20$ C/W

> [!question]- Part 3. Find the actual junction temperature $T_J$ in $^\circ\text{C}$ if an extruded heatsink rated at $\theta_{SA} = 10.6\ ^\circ\text{C/W}$ is installed.
> **Hint**
>
> $T_J = T_A + P_{\text{tot}}(\theta_{JC} + \theta_{CS} + \theta_{SA})$.
>
> **Work**
>
> $T_J = 40 + (5.823)(0.8 + 0.6 + 10.6) = 109.9\ ^\circ\text{C}$.
>
> **Answer:** $T_J = 109.9$ C

### ACTP2

A 48 V unipolar H-bridge drive powers a permanent-magnet DC motor with $R_a = 0.90\ \Omega$, $L_a = 2.4$ mH, and $K_e = K_t = 0.105\text{ V/(rad/s)} = 0.105\text{ N}\cdot\text{m/A}$. The drive switches at $f_{\text{sw}} = 12$ kHz with duty cycle $D = 0.85$ against a steady load torque $T_L = 0.60\text{ N}\cdot\text{m}$ (neglect brush drop and friction).

> [!question]- Part 1. Compute the average armature voltage $V_{\text{avg}}$ (V), steady-state current $I_a$ (A), and shaft speed $N$ (rpm).
> **Hint**
>
> $V_{\text{avg}} = D V_s$, $I_a = T_L / K_t$, $E_b = V_{\text{avg}} - I_a R_a$, and $N = 60(E_b/K_e)/(2\pi)$.
>
> **Work**
>
> $V_{\text{avg}} = (0.85)(48) = 40.80\text{ V}$; $I_a = 0.60/0.105 = 5.71\text{ A}$; $E_b = 40.80 - (5.71)(0.90) = 35.66\text{ V}$; $\omega = 339.59\text{ rad/s}$, $N = 3,242.9\text{ rpm}$.
>
> **Answer:** $V_avg = 40.80$ V; $I_a = 5.714$ A; $N = 3,242.9$ rpm

> [!question]- Part 2. Compute the electrical time constant $\tau_e$ (ms) and peak-to-peak armature current ripple $\Delta I_a$ (A).
> **Hint**
>
> $\tau_e = L_a / R_a$ and $\Delta I_a = V_s D(1-D) / (L_a f_{\text{sw}})$.
>
> **Work**
>
> $\tau_e = 2.4/0.90 = 2.67\text{ ms}$; $\Delta I_a = (48)(0.85)(1 - 0.85)/(2.4\times 10^{-3} \cdot 12\times 10^3) = 0.212\text{ A}$.
>
> **Answer:** $tau_e = 2.667$ ms; $Delta I_a = 0.2125$ A

> [!question]- Part 3. Compute the motor electrical-to-mechanical efficiency $\eta$ (%).
> **Hint**
>
> $\eta = (T_L \omega) / (V_{\text{avg}} I_a) \times 100\%$.
>
> **Work**
>
> $P_{\text{elec}} = 233.14\text{ W}$, $P_{\text{mech}} = 203.76\text{ W}$, $\eta = 87.4\%$.
>
> **Answer:** $eta = 87.39$ %

### ACTP3

A 8-pole, three-phase Y-connected BLDC motor runs off a 60 V DC bus via a six-switch MOSFET inverter using six-step trapezoidal commutation. Datasheet parameters are $K_{e,LL} = 12.0\text{ V/krpm}$ and line-to-line resistance $R_{LL} = 0.28\ \Omega$. At shaft speed $N = 3600$ rpm and PWM duty cycle $D = 0.85$ (neglecting inverter switch drops):

> [!question]- Part 1. Find the electrical frequency $f_e$ (Hz) and six-step commutation frequency $f_{\text{comm}}$ (Hz).
> **Hint**
>
> $f_e = P N / 120$ and $f_{\text{comm}} = 6 f_e$.
>
> **Work**
>
> $f_e = (8)(3600)/120 = 240.0\text{ Hz}$; $f_{\text{comm}} = 6(240.0) = 1,440.0\text{ Hz}$.
>
> **Answer:** $f_e = 240.0$ Hz; $f_comm = 1,440.0$ Hz

> [!question]- Part 2. Find the SI torque constant $K_t$ ($\text{N}\cdot\text{m/A}$) and DC bus current $I_{\text{bus}}$ (A).
> **Hint**
>
> $K_t = K_{e,\text{SI}} = K_{e,LL} / (1000 \cdot 2\pi / 60)$ and $I_{\text{bus}} = (D V_{\text{bus}} - E_{LL}) / R_{LL}$.
>
> **Work**
>
> $K_t = 12.0 / 104.72 = 0.1146\text{ N}\cdot\text{m/A}$; $E_{LL} = 43.20\text{ V}$, $V_{\text{app}} = 51.00\text{ V}$, $I_{\text{bus}} = (51.00 - 43.20)/0.28 = 27.86\text{ A}$.
>
> **Answer:** $K_t = 0.1146$ N*m/A; $I_bus = 27.86$ A

> [!question]- Part 3. Find the developed torque $T_d$ ($\text{N}\cdot\text{m}$) and developed mechanical power $P_d$ (W).
> **Hint**
>
> $T_d = K_t I_{\text{bus}}$ and $P_d = T_d \omega = E_{LL} I_{\text{bus}}$.
>
> **Work**
>
> $T_d = (0.1146)(27.86) = 3.192\text{ N}\cdot\text{m}$; $P_d = (3.192)(376.99) = 1,203.4\text{ W}$.
>
> **Answer:** $T_d = 3.192$ N*m; $P_d = 1,203.4$ W

### ACTP4

A 2-phase hybrid stepper motor with full-step angle $\theta_s = 1.8^\circ$ is driven by a bipolar chopper set to $1/8$ microstepping ($k_\mu = 8$). It couples directly to a ball screw of lead $p = 8.0$ mm/rev and efficiency $\eta_s = 0.90$. The axis traverses at $v = 40$ mm/s against a steady axial thrust $F_a = 680$ N, using a torque safety factor $\text{SF} = 2.00$.

> [!question]- Part 1. Find the linear axis resolution $\Delta x$ in $\mu\text{m/microstep}$.
> **Hint**
>
> $N_{\text{steps}} = 360^\circ / \theta_s$, $N_\mu = N_{\text{steps}} k_\mu$, and $\Delta x = 1000\, p / N_\mu$.
>
> **Work**
>
> $N_{\text{steps}} = 200$, $N_\mu = 1,600\text{ microsteps/rev}$, $\Delta x = 1000(8.0)/1,600 = 5.000\ \mu\text{m/microstep}$.
>
> **Answer:** $Delta x = 5.000$ um/microstep

> [!question]- Part 2. Find the screw speed $N$ (rpm) and driver pulse frequency $f_{\text{pulse}}$ (kHz).
> **Hint**
>
> $n = v / p$ (rev/s), $N = 60 n$, and $f_{\text{pulse}} = n N_\mu / 1000$ (kHz).
>
> **Work**
>
> $n = 40/8.0 = 5.00\text{ rev/s}$, $N = 300.0\text{ rpm}$, $f_{\text{pulse}} = (5.00)(1,600)/1000 = 8.00\text{ kHz}$.
>
> **Answer:** $N = 300.0$ rpm; $f_pulse = 8.000$ kHz

> [!question]- Part 3. Find the required motor torque $T_{\text{req}}$ and minimum pull-out torque $T_{\text{pull-out,min}}$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $T_{\text{req}} = F_a p / (2\pi \eta_s)$ (with $p$ in meters) and $T_{\text{pull-out,min}} = \text{SF} \cdot T_{\text{req}}$.
>
> **Work**
>
> $T_{\text{req}} = (680)(8.0\times 10^{-3}) / (2\pi \cdot 0.90) = 0.962\text{ N}\cdot\text{m}$; $T_{\text{pull-out,min}} = (2.00)(0.962) = 1.924\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_req = 0.9620$ N*m; $T_pull-out,min = 1.924$ N*m

### ACTP5

A rotary indexing table has load inertia $J_L = 0.028\text{ kg}\cdot\text{m}^2$ and constant friction torque $T_f = 1.4\text{ N}\cdot\text{m}$. A servomotor with rotor inertia $J_m = 5.0 \times 10^{-4}\text{ kg}\cdot\text{m}^2$ drives it through a standard $N_g = 8:1$ gearbox of efficiency $\eta_g = 0.88$. The table runs a repeating cycle: accelerate from rest to $\omega_L = 10.0\text{ rad/s}$ in $t_1 = 0.15$ s, cruise for $t_2 = 0.60$ s, decelerate to rest in $t_3 = 0.15$ s, and dwell for $t_4 = 1.00$ s.

> [!question]- Part 1. Compute the optimal gear ratio $N_g^*$ for maximum load acceleration and the inertia mismatch ratio $R_J = J_{\text{ref}} / J_m$ with the installed $8:1$ gearbox.
> **Hint**
>
> $N_g^* = \sqrt{J_L / J_m}$ and $J_{\text{ref}} = J_L / N_g^2$.
>
> **Work**
>
> $N_g^* = \sqrt{0.028 / (5.0\times 10^{-4})} = 7.48$; $J_{\text{ref}} = 0.028/8^2$, $R_J = J_{\text{ref}} / J_m = 0.88$.
>
> **Answer:** $N_g* = 7.483$; $R_J = 0.8750$

> [!question]- Part 2. Compute the motor torque during acceleration $T_{m1}$ and during back-driving deceleration $T_{m3}$ in $\text{N}\cdot\text{m}$ (include the negative sign on $T_{m3}$).
> **Hint**
>
> $\alpha_L = \omega_L / t_1$, $\alpha_m = N_g \alpha_L$; $T_{m1} = J_m \alpha_m + (J_L \alpha_L + T_f)/(N_g \eta_g)$ and $T_{m3} = -J_m \alpha_m + (T_f - J_L \alpha_L)\eta_g / N_g$.
>
> **Work**
>
> $\alpha_L = 66.7\text{ rad/s}^2$, $\alpha_m = 533.3\text{ rad/s}^2$; $T_{m1} = 0.731\text{ N}\cdot\text{m}$, $T_{m2} = 0.199\text{ N}\cdot\text{m}$, $T_{m3} = -0.318\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_m1 = 0.7307$ N*m; $T_m3 = -0.3180$ N*m

> [!question]- Part 3. Compute the cycle RMS torque $T_{\text{rms}}$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $T_{\text{rms}} = \sqrt{(T_{m1}^2 t_1 + T_{m2}^2 t_2 + T_{m3}^2 t_3) / (t_1 + t_2 + t_3 + t_4)}$.
>
> **Work**
>
> $t_{\text{cyc}} = 1.90\text{ s}$; $T_{\text{rms}} = 0.250\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_rms = 0.2502$ N*m

### ACTP6

A double-acting hydraulic cylinder has bore diameter $D_p = 80$ mm and piston rod diameter $d_r = 50$ mm. A hydraulic pump supplies oil at $P = 12$ MPa and flow rate $Q = 24$ L/min. Neglect seal friction and line losses.

> [!question]- Part 1. Find the extension force $F_{\text{ext}}$ and retraction force $F_{\text{ret}}$ in kN.
> **Hint**
>
> $A_{\text{cap}} = (\pi/4) D_p^2$, $A_{\text{rod}} = (\pi/4)(D_p^2 - d_r^2)$, and $F = P A$.
>
> **Work**
>
> $F_{\text{ext}} = P A_{\text{cap}} = 60.3\text{ kN}$; $F_{\text{ret}} = P A_{\text{rod}} = 36.8\text{ kN}$.
>
> **Answer:** $F_ext = 60.32$ kN; $F_ret = 36.76$ kN

> [!question]- Part 2. Find the extension speed $v_{\text{ext}}$ and retraction speed $v_{\text{ret}}$ in mm/s.
> **Hint**
>
> Convert $Q$ to $\text{m}^3\text{/s}$ by dividing by $60{,}000$, then $v = Q / A$.
>
> **Work**
>
> $Q = 24/60{,}000\text{ m}^3\text{/s}$; $v_{\text{ext}} = 79.6\text{ mm/s}$, $v_{\text{ret}} = 130.6\text{ mm/s}$.
>
> **Answer:** $v_ext = 79.58$ mm/s; $v_ret = 130.6$ mm/s

> [!question]- Part 3. Find the hydraulic power $P_{\text{hyd}}$ delivered to the cylinder in kW.
> **Hint**
>
> $P_{\text{hyd}} = P Q$ (in W with Pa and $\text{m}^3\text{/s}$, or divide by 1000 for kW).
>
> **Work**
>
> $P_{\text{hyd}} = (12\times 10^6)(24/60{,}000)/1000 = 4.80\text{ kW}$.
>
> **Answer:** $P_hyd = 4.800$ kW

### ACTP7

A double-acting pneumatic cylinder has bore $D = 50$ mm, piston rod $d = 16$ mm, and stroke $L = 300$ mm. It operates at gauge pressure $P_g = 6.5$ bar ($P_{\text{atm}} = 1.013$ bar) at $n = 30$ full double-acting cycles per minute.

> [!question]- Part 1. Compute the compressed air volume displaced per full cycle $V_{\text{cyc}}$ in L/cycle.
> **Hint**
>
> $V_{\text{cyc}} = (A_{\text{cap}} + A_{\text{rod}}) L$ (multiply $\text{m}^3$ by 1000 for liters).
>
> **Work**
>
> $V_{\text{cyc}} = 1000 \cdot \frac{\pi}{4}[(50\times 10^{-3})^2 + ((50\times 10^{-3})^2 - (16\times 10^{-3})^2)](300\times 10^{-3}) = 1.1178\text{ L/cycle}$.
>
> **Answer:** $V_cyc = 1.1178$ L/cycle

> [!question]- Part 2. Compute the required compressor free air delivery $Q_{\text{FAD}}$ in L/min.
> **Hint**
>
> $Q_{\text{FAD}} = V_{\text{cyc}} \cdot n \cdot (P_g + P_{\text{atm}}) / P_{\text{atm}}$.
>
> **Work**
>
> $Q_{\text{FAD}} = (1.1178)(30)(6.5 + 1.013)/1.013 = 248.7\text{ L/min}$.
>
> **Answer:** $Q_FAD = 248.7$ L/min

### ACTP8

**Part A (Solenoid):** A cylindrical DC plunger solenoid has pole-face area $A = 3.0\text{ cm}^2$, $N = 600$ turns, pull-in current $I = 2.50$ A, and initial air gap $g = 2.0$ mm (neglect iron reluctance and fringing). **Part B (Piezo stack):** A PZT stack has $n = 150$ layers, $d_{33} = 350 \times 10^{-12}\text{ m/V}$, and stiffness $k_p = 55\text{ N}/\mu\text{m}$, driven at $V = 180$ V against an external flexure of stiffness $k_L = 30\text{ N}/\mu\text{m}$.

> [!question]- Part 1. For the solenoid, find the air-gap flux density $B$ (T) and magnetic pull force $F$ (N).
> **Hint**
>
> $B = \mu_0 N I / g$ and $F = B^2 A / (2\mu_0)$ with $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$.
>
> **Work**
>
> $B = (4\pi\times 10^{-7})(600)(2.50)/(2.0\times 10^{-3}) = 0.942\text{ T}$; $F = (0.942)^2(3.0\times 10^{-4})/(2\mu_0) = 106.03\text{ N}$.
>
> **Answer:** $B = 0.9425$ T; $F = 106.03$ N

> [!question]- Part 2. For the piezo stack, find the unloaded free displacement $\Delta L_0$ ($\mu\text{m}$) and blocking force $F_{\text{block}}$ (N).
> **Hint**
>
> $\Delta L_0 = n d_{33} V$ and $F_{\text{block}} = k_p \Delta L_0$.
>
> **Work**
>
> $\Delta L_0 = (150)(350\times 10^{-12})(180) = 9.45\ \mu\text{m}$; $F_{\text{block}} = (55)(9.45) = 519.8\text{ N}$.
>
> **Answer:** $Delta L_0 = 9.450$ um; $F_block = 519.8$ N

> [!question]- Part 3. Find the loaded displacement $\Delta L$ ($\mu\text{m}$) and load force $F_{\text{load}}$ (N) against the flexure $k_L$.
> **Hint**
>
> $\Delta L = \Delta L_0 \cdot k_p / (k_p + k_L)$ and $F_{\text{load}} = k_L \Delta L$.
>
> **Work**
>
> $\Delta L = (9.45)(55)/(55 + 30) = 6.11\ \mu\text{m}$; $F_{\text{load}} = (30)(6.11) = 183.4\text{ N}$.
>
> **Answer:** $Delta L = 6.115$ um; $F_load = 183.4$ N


## Terms

> [!question]- ACTT1. Freewheeling (flyback) diode
> A fast-recovery diode wired in anti-parallel across an inductive load (motor winding, solenoid, or relay coil) to circulate decaying current when the switch opens and clamp destructive $L\,di/dt$ voltage spikes to one forward drop above the rail.

> [!question]- ACTT2. Shoot-through fault and dead time (in an H-bridge)
> Shoot-through is the destructive DC-bus short caused when both high-side and low-side switches on the same vertical leg conduct simultaneously; dead time (typically $0.2$ to $2\ \mu\text{s}$) is the hardware blanking delay keeping both switches OFF during transitions.

> [!question]- ACTT3. Continuous conduction mode (CCM) in a PWM motor drive
> Operating regime where the switching period is much shorter than the armature electrical time constant ($T_{\text{sw}} \ll \tau_e = L_a/R_a$), so armature current never falls to zero during $t_{\text{off}}$ and oscillates as a small triangle wave around its average.

> [!question]- ACTT4. Six-step (trapezoidal) commutation
> BLDC switching sequence driven by three Hall sensors $120^\circ$ electrically apart that divides each electrical cycle into six $60^\circ$ steps, energizing two stator phases in series while the third floats to match a $120^\circ$ flat-top trapezoidal back EMF.

> [!question]- ACTT5. Field-Oriented Control (FOC)
> Vector control method for AC synchronous/PMSM drives that transforms three-phase stator currents into a rotor-locked $(d, q)$ frame so $i_d$ regulates flux (zero for surface PM rotors) and $i_q$ controls torque linearly ($T = K_t i_q$).

> [!question]- ACTT6. Holding torque vs. detent (cogging) torque in a stepper motor
> Holding torque ($T_H$) is the maximum static external torque an energized stepper resists at zero speed without slipping poles; detent (cogging) torque is the smaller residual torque from the permanent magnet alone when power is OFF.

> [!question]- ACTT7. Pull-in torque vs. pull-out torque in a stepper motor
> Pull-in torque is the maximum load torque against which a stepper can start, stop, or reverse instantaneously without losing steps; pull-out torque is the higher maximum torque it can carry in the slew region once ramped smoothly up to speed.

> [!question]- ACTT8. Cascaded servo control loops
> Three nested feedback loops in an industrial servo amplifier ordered fastest-to-slowest: inner current/torque loop ($1$ to $5\text{ kHz}$), middle velocity loop ($100$ to $500\text{ Hz}$), and outer position loop ($10$ to $100\text{ Hz}$).

> [!question]- ACTT9. ISO 1219 directional control valve notation ($P/S$) and tandem-center 4/3 valve
> $P/S$ denotes the number of ports ($P$) over the number of discrete spool positions ($S$); in a tandem-center 4/3 hydraulic valve, actuator ports $A$ and $B$ are blocked (locking the cylinder) while $P$ connects to $T$ so the pump unloads at low pressure.

> [!question]- ACTT10. Meter-in vs. meter-out flow control
> Meter-in throttles fluid entering a cylinder (suitable only for resistive loads); meter-out throttles exhaust/return fluid leaving the cylinder, creating back-pressure that holds overrunning loads and damps pneumatic stick-slip.

> [!question]- ACTT11. Shading ring in an AC solenoid
> A short-circuited copper ring embedded in the pole face of an AC solenoid that induces a phase-shifted secondary magnetic flux so total pull force never drops to zero at AC line zero-crossings, preventing audible chatter.

> [!question]- ACTT12. Blocking force ($F_{\text{block}}$) of a piezoelectric stack actuator
> The maximum compressive force ($F_{\text{block}} = k_p \Delta L_0$) a driven piezo stack exerts when constrained to zero displacement against an infinitely rigid wall.


## Theory check

> [!question]- ACTC1. Why does raising PWM switching frequency from $5\text{ kHz}$ to $40\text{ kHz}$ shrink motor current ripple while making the MOSFET heatsink run hotter?
> Current ripple $\Delta I_a = V_s D(1-D)/(L_a f_{\text{sw}})$ is inversely proportional to $f_{\text{sw}}$ (cutting ripple by $8\times$), whereas switching loss $P_{\text{sw}} = \frac{1}{2} V_s I_a (t_r + t_f) f_{\text{sw}}$ rises linearly with $f_{\text{sw}}$ ($8\times$ more transitions/s), raising $P_{\text{tot}}$ and $T_J$.

> [!question]- ACTC2. When should you pick a silicon power MOSFET over an IGBT, and why must you use hot $R_{DS(\text{on})}$ for thermal sizing?
> Silicon MOSFETs dominate below $200$ to $600\text{ V}$ and at high switching frequencies ($10\text{ kHz}$ to $1\text{ MHz}$) due to zero minority-carrier tail, while IGBTs dominate above $600\text{ V}$ and $10\text{ kW}$ via a fixed $V_{CE(\text{sat})}$; silicon $R_{DS(\text{on})}$ roughly doubles from $25^\circ\text{C}$ to $125^\circ\text{C}$, so cold values underestimate $T_J$.

> [!question]- ACTC3. A $24\text{ V}$ DC motor runs on a bipolar (locked anti-phase) H-bridge at $D = 0.25$. What is $V_{\text{avg}}$, which way does it turn, and why use bipolar PWM?
> $V_{\text{avg}} = (2D - 1)V_s = (2(0.25) - 1)(24) = -12.0\text{ V}$, driving the motor in reverse at half bus voltage. Bipolar PWM eliminates zero-crossing deadband and gives active holding stiffness at $D = 0.50$, at the cost of doubled voltage swing and higher ripple.

> [!question]- ACTC4. What happens during regenerative braking on a wall-powered drive fed by a non-regenerative diode rectifier, and what hardware prevents bus overvoltage?
> Kinetic energy returned through the H-bridge or inverter diodes cannot flow backward through the input diode bridge into the AC grid, so it charges and spikes the DC bus capacitor unless a braking chopper switches a dump resistor across the bus.

> [!question]- ACTC5. Why does a PMSM with FOC run smoother at very low speeds than a six-step BLDC motor of the same frame size?
> A six-step BLDC energizes only two phases in discrete $60^\circ$ blocks, causing torque notches at each commutation step; a PMSM with FOC energizes all three phases continuously with $120^\circ$ sinusoidal currents locked to a high-resolution encoder, keeping the stator flux vector constant and orthogonal.

> [!question]- ACTC6. Does $1/16$ microstepping increase a stepper motor's holding torque or eliminate step loss, and how do you check the datasheet pull-out curve?
> No: microstepping smooths motion and damps resonance, but incremental restoring torque per microstep drops sharply and step loss still occurs above the pull-out curve. Always divide microstep pulse rate $f_{\text{pulse}}$ by $k_\mu$ to get the full-step equivalent rate before reading the datasheet.

> [!question]- ACTC7. How does doubling a servo gearbox ratio $N_g$ change reflected load inertia vs. reflected load torque, and what mistake occurs if dwell time is dropped from $T_{\text{rms}}$?
> Doubling $N_g$ cuts reflected inertia $J_{\text{ref}} = J_L / N_g^2$ by $4\times$ while cutting reflected load torque $T_L / (N_g \eta_g)$ by only $2\times$. Omitting dwell time from the denominator $\sum t_i$ artificially inflates $T_{\text{rms}}$ and oversizes the motor.

> [!question]- ACTC8. Why is meter-out flow control preferred on pneumatic cylinders and vertical hydraulic loads, and how does halving a DC solenoid's air gap affect its pull force?
> Meter-out throttles exhaust/return flow to build back-pressure that resists overrunning gravity loads and damps pneumatic stick-slip. Because solenoid pull force $F \propto 1/g^2$ (below iron saturation), halving the air gap increases magnetic pull force by $2^2 = 4\times$, which is why PWM peak-and-hold cuts coil heating after seating.
