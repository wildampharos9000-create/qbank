---
type: drill-set
generated: drill_to_md
drill: dcm-dc-and-ac-machinery
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: DC and AC Machinery
semester: 3rd Year - 1st Semester
topic: "DC & AC machinery"
companion: "[[DC & AC machinery - Reviewer]]"
tags:
  - drill
---
# DC & AC machinery - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[DC & AC machinery - Reviewer]].

## Formulas from memory

> [!question]- DCMF1. Magnetic field energy density $u$ in a linear medium (air gap vs. ferromagnetic core)
> $$u = \frac{B^2}{2\mu_0 \mu_r}$$ in $\text{J/m}^3$, with $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $\mu_r = 1$ in air, and $\mu_r \approx 1000$ to $5000$ in silicon steel.

> [!question]- DCMF2. DC machine generated EMF or back EMF equation (including parallel paths $A$ for simplex lap and simplex wave)
> $$E = \frac{P \Phi Z N}{60 A} = K_a \Phi \omega$$ in V, where $A = P$ for simplex lap winding, $A = 2$ for simplex wave winding, $\Phi$ is in Wb, and $N$ is in rpm.

> [!question]- DCMF3. DC generator and DC motor terminal voltage (KVL) and shunt-machine current (KCL) equations
> Generator: $$E_g = V + I_a R_a + V_{\text{brush}}, \qquad I_a = I_L + I_{sh}$$ Motor: $$E_b = V - I_a R_a - V_{\text{brush}}, \qquad I_a = I_L - I_{sh}$$

> [!question]- DCMF4. DC motor developed armature torque $T_a$, shaft torque $T_{\text{sh}}$, and speed proportionality
> $$T_a = \frac{P \Phi Z I_a}{2\pi A} = \frac{9.549\, E_b I_a}{N}, \qquad T_{\text{sh}} = \frac{9.549\, P_{\text{out}}}{N}, \qquad N \propto \frac{V - I_a R_a}{\Phi}$$ with torque in $\text{N}\cdot\text{m}$, power in W, and $N$ in rpm.

> [!question]- DCMF5. Transformer RMS EMF equation and ideal transformation ratio $a$ (voltage, current, and impedance)
> $$E = 4.44\, f N \Phi_m = 4.44\, f N B_m A_c, \qquad a = \frac{N_1}{N_2} = \frac{V_1}{V_2} = \frac{I_2}{I_1}, \qquad Z_1' = a^2 Z_2$$

> [!question]- DCMF6. Transformer approximate voltage regulation (lagging and leading PF) and efficiency at load fraction $x$ (with maximum-efficiency load $x_{\max}$)
> $$\text{VR} = \frac{I_1 (R_{e1}\cos\phi \pm X_{e1}\sin\phi)}{V_1} \times 100\%$$ ($+$ lag, $-$ lead), and $$\eta = \frac{x S \cos\phi}{x S \cos\phi + P_i + x^2 P_{\text{cu,FL}}} \times 100\%, \qquad x_{\max} = \sqrt{\frac{P_i}{P_{\text{cu,FL}}}}$$

> [!question]- DCMF7. Open-delta ($V$-$V$) three-phase transformer bank capacity and autotransformer copper-saving fraction
> $$S_{VV} = \frac{1}{\sqrt{3}}\,S_{\Delta\Delta} = 0.577\,S_{\Delta\Delta}$$ Autotransformer copper saving fraction relative to a two-winding unit of equal kVA: $V_L / V_H$.

> [!question]- DCMF8. Three-phase synchronous speed $N_s$, induction motor slip $s$, rotor speed $N_r$, and rotor frequency $f_r$
> $$N_s = \frac{120 f}{P}, \qquad s = \frac{N_s - N_r}{N_s}, \qquad N_r = N_s(1 - s), \qquad f_r = s f$$ with $N_s, N_r$ in rpm, $f, f_r$ in Hz, and $P$ even.

> [!question]- DCMF9. Three-phase induction motor power-stage ratio ($P_{\text{ag}}, P_{\text{RCL}}, P_{\text{conv}}$) and developed torque $T_d$
> $$P_{\text{ag}} : P_{\text{RCL}} : P_{\text{conv}} = 1 : s : (1 - s), \qquad P_{\text{sh}} = P_{\text{conv}} - P_{\text{fw}}, \qquad T_d = \frac{P_{\text{ag}}}{\omega_s}$$

> [!question]- DCMF10. Three-phase alternator pitch factor $k_p$, distribution factor $k_d$, and RMS phase EMF $E_{\text{ph}}$
> $$k_p = \cos\left(\frac{\alpha}{2}\right), \qquad k_d = \frac{\sin(m\beta/2)}{m\sin(\beta/2)}, \qquad E_{\text{ph}} = 4.44\, f \Phi T_{\text{ph}} k_p k_d$$ with $E_L = \sqrt{3}\,E_{\text{ph}}$ for a Y-connected stator.

> [!question]- DCMF11. Alternator per-phase no-load EMF $E_0$ (synchronous-impedance method) and voltage regulation $\text{VR}$
> $$E_0 = \sqrt{(V_p\cos\phi + I_a R_a)^2 + (V_p\sin\phi \pm I_a X_s)^2}, \qquad \text{VR} = \frac{E_0 - V_p}{V_p} \times 100\%$$ using $+$ for lagging PF and $-$ for leading PF.

> [!question]- DCMF12. Shaft torque formulas (SI and US customary), peripheral velocity $v$, and engine-generator plant heat rate chain
> $$T = \frac{9549.3\,P_{\text{kW}}}{N}\;[\text{N}\cdot\text{m}] = \frac{5252.1\,P_{\text{hp}}}{N}\;[\text{lb}\cdot\text{ft}], \qquad v = \pi D\left(\frac{N}{60}\right), \qquad F_t = \frac{T}{D/2}$$ Plant chain: $P_e = S\cos\phi$, $P_b = P_e/\eta_{\text{gen}}$, $\dot{Q}_{\text{fuel}} = P_e/\eta_{\text{plant}}$.


## Problems with fresh numbers

### DCMP1

(a) A 4-pole DC generator has $Z = 920$ armature conductors, a useful flux per pole of $\Phi = 25\text{ mWb}$, and rotates at $N = 1300\text{ rpm}$. (b) A rotary machine has an air-gap volume $V_{\text{gap}} = 6.0\text{ cm}^3$ and combined iron core volume $V_{\text{core}} = 1600\text{ cm}^3$ ($\mu_r = 1200$), both carrying uniform flux density $B = 0.95\text{ T}$.

> [!question]- Part 1. Find the generated EMF for (i) simplex lap winding ($E_{g,\text{lap}}$) and (ii) simplex wave winding ($E_{g,\text{wave}}$) in V.
> **Hint**
>
> Use $E_g = P\Phi Z N / (60 A)$ with $A = P$ for lap and $A = 2$ for wave.
>
> **Work**
>
> $E_{g,\text{lap}} = (4)(0.025)(920)(1300)/(60 \times 4) = 498.33\text{ V}$; $E_{g,\text{wave}} = (4)(0.025)(920)(1300)/(60 \times 2) = 996.67\text{ V}$
>
> **Answer:** $Eg_lap = 498.33$ V; $Eg_wave = 996.67$ V

> [!question]- Part 2. Find the magnetic field energy stored in the air gap ($W_{\text{gap}}$) and in the iron cores ($W_{\text{core}}$) in J.
> **Hint**
>
> $u_{\text{gap}} = B^2/(2\mu_0)$, $W_{\text{gap}} = u_{\text{gap}} V_{\text{gap}}$, and $W_{\text{core}} = (u_{\text{gap}}/\mu_r) V_{\text{core}}$.
>
> **Work**
>
> $u_{\text{gap}} = 0.95^2 / (2 \times 4\pi \times 10^{-7}) = 359,093.3\text{ J/m}^3$; $W_{\text{gap}} = 2.15\text{ J}$; $W_{\text{core}} = 0.48\text{ J}$
>
> **Answer:** $W_gap = 2.155$ J; $W_core = 0.4788$ J

> [!question]- Part 3. Find the ratio of air-gap stored energy to iron-core stored energy ($W_{\text{gap}} / W_{\text{core}}$).
> **Hint**
>
> Divide $W_{\text{gap}}$ by $W_{\text{core}}$.
>
> **Work**
>
> $W_{\text{gap}} / W_{\text{core}} = 2.155 / 0.479 = 4.50$
>
> **Answer:** $Ratio = 4.500$

### DCMP2

A short-shunt compound DC generator delivers $I_L = 55\text{ A}$ at a terminal voltage of $V = 240\text{ V}$. Resistances are $R_a = 0.07\ \Omega$, $R_{se} = 0.35\ \Omega$, and $R_{sh} = 100\ \Omega$. Allow $0.5\text{ V}$ per brush (two brush sets in series) and $P_{\text{rot}} = 600\text{ W}$ for iron, friction, and windage losses.

> [!question]- Part 1. Find the shunt-field current $I_{sh}$ and armature current $I_a$ in A.
> **Hint**
>
> In short-shunt, $V_{sh} = V + I_L R_{se}$, $I_{sh} = V_{sh}/R_{sh}$, and $I_a = I_L + I_{sh}$.
>
> **Work**
>
> $V_{se} = (55)(0.35) = 19.25\text{ V}$, $V_{sh} = 259.25\text{ V}$, $I_{sh} = 259.25/100 = 2.592\text{ A}$, $I_a = 55 + 2.592 = 57.59\text{ A}$
>
> **Answer:** $Ish = 2.592$ A; $Ia = 57.59$ A

> [!question]- Part 2. Find the generated EMF $E_g$ in V.
> **Hint**
>
> $E_g = V + I_L R_{se} + I_a R_a + 2 V_{\text{brush/set}}$.
>
> **Work**
>
> $E_g = 240 + 19.25 + (57.59)(0.07) + 1.0 = 264.28\text{ V}$
>
> **Answer:** $Eg = 264.28$ V

> [!question]- Part 3. Find the electrical efficiency $\eta_e$ and overall (commercial) efficiency $\eta_c$ in %.
> **Hint**
>
> $P_{\text{out}} = V I_L$, $P_{\text{dev}} = E_g I_a$, $P_{\text{in}} = P_{\text{dev}} + P_{\text{rot}}$.
>
> **Work**
>
> $P_{\text{out}} = 13,200.0\text{ W}$, $P_{\text{dev}} = 15,220.6\text{ W}$, $P_{\text{in}} = 15,820.6\text{ W}$; $\eta_e = 86.72\%$, $\eta_c = 83.44\%$
>
> **Answer:** $eta_e = 86.72$ %; $eta_c = 83.44$ %

### DCMP3

A 4-pole, $240\text{ V}$ DC shunt motor has $Z = 660$ simplex lap-wound conductors, $R_a = 0.08\ \Omega$, and $\Phi = 24\text{ mWb}$ per pole. At full load it draws $I_L = 58\text{ A}$ (with $I_{sh} = 1.8\text{ A}$) and delivers shaft power $P_{\text{out}} = 11250\text{ W}$ (neglect brush drop).

> [!question]- Part 1. Find the back EMF $E_b$ (V) and shaft speed $N$ (rpm).
> **Hint**
>
> $I_a = I_L - I_{sh}$, $E_b = V - I_a R_a$, and $N = 60 A E_b / (P \Phi Z)$ with $A = P$.
>
> **Work**
>
> $I_a = 58 - 1.8 = 56.2\text{ A}$, $E_b = 240 - (56.2)(0.08) = 235.50\text{ V}$, $N = 892.06\text{ rpm}$
>
> **Answer:** $Eb = 235.50$ V; $N = 892.06$ rpm

> [!question]- Part 2. Find the developed armature torque $T_a$ and useful shaft torque $T_{\text{sh}}$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $\omega = 2\pi N/60$, $T_a = E_b I_a / \omega$, $T_{\text{sh}} = P_{\text{out}} / \omega$.
>
> **Work**
>
> $\omega = 93.416\text{ rad/s}$, $P_{\text{dev}} = 13,235.3\text{ W}$; $T_a = 141.68\text{ N}\cdot\text{m}$, $T_{\text{sh}} = 120.43\text{ N}\cdot\text{m}$
>
> **Answer:** $Ta = 141.68$ N·m; $Tsh = 120.43$ N·m

> [!question]- Part 3. Find the overall efficiency $\eta$ (%) and the new line current $I_{L,\text{new}}$ (A) if supply voltage drops to $92\%$ of rated at constant input power.
> **Hint**
>
> $\eta = (P_{\text{out}} / V I_L) \times 100\%$ and $I_{L,\text{new}} = P_{\text{in}} / V_{\text{new}}$.
>
> **Work**
>
> $P_{\text{in}} = 13,920.0\text{ W}$, $\eta = 80.82\%$; $V_{\text{new}} = 220.8\text{ V}$, $I_{L,\text{new}} = 13,920.0/220.8 = 63.04\text{ A}$
>
> **Answer:** $eta = 80.82$ %; $IL_new = 63.04$ A

### DCMP4

A $100\text{ kVA}$, $2200/147\text{ V}$, $60\text{ Hz}$ single-phase transformer gives: open-circuit test (LV side) $P_{oc} = 340\text{ W}$; short-circuit test (HV side at rated current $I_1 = 45.455\text{ A}$) $V_{sc} = 121.0\text{ V}$, $P_{sc} = 500\text{ W}$.

> [!question]- Part 1. Find the HV primary-referred equivalent resistance $R_{e1}$ and reactance $X_{e1}$ in $\Omega$.
> **Hint**
>
> $Z_{e1} = V_{sc}/I_1$, $R_{e1} = P_{sc}/I_1^2$, $X_{e1} = \sqrt{Z_{e1}^2 - R_{e1}^2}$.
>
> **Work**
>
> $Z_{e1} = 121.0/45.455 = 2.662\ \Omega$, $R_{e1} = 500/45.455^2 = 0.242\ \Omega$, $X_{e1} = 2.651\ \Omega$
>
> **Answer:** $Re1 = 0.2420$ ohm; $Xe1 = 2.651$ ohm

> [!question]- Part 2. Find the full-load approximate voltage regulation at $0.85$ lagging PF ($\text{VR}_{\text{lag}}$) and at $0.85$ leading PF ($\text{VR}_{\text{lead}}$) in %.
> **Hint**
>
> $\text{VR} = I_1(R_{e1}\cos\phi \pm X_{e1}\sin\phi)/V_1 \times 100\%$ ($+$ lag, $-$ lead).
>
> **Work**
>
> $\sin\phi = 0.5268$; $\text{VR}_{\text{lag}} = 3.31\%$, $\text{VR}_{\text{lead}} = -2.46\%$
>
> **Answer:** $VR_lag = 3.310$ %; $VR_lead = -2.460$ %

> [!question]- Part 3. At $0.85$ lagging PF, find the full-load efficiency $\eta_{\text{FL}}$ (%), the kVA load for maximum efficiency $S_{\max}$ (kVA), and the maximum efficiency $\eta_{\max}$ (%).
> **Hint**
>
> $x_{\max} = \sqrt{P_i/P_{\text{cu,FL}}}$, $S_{\max} = x_{\max} S$, and total loss at max efficiency is $2 P_i$.
>
> **Work**
>
> $\eta_{\text{FL}} = 99.02\%$; $x_{\max} = 0.8246$, $S_{\max} = 82.46\text{ kVA}$, $\eta_{\max} = 99.04\%$
>
> **Answer:** $eta_FL = 99.02$ %; $Smax = 82.46$ kVA; $eta_max = 99.04$ %

### DCMP5

A 8-pole, $50\text{ Hz}$, three-phase induction motor runs at $N_r = 724.5\text{ rpm}$ while drawing $P_{\text{in}} = 28.0\text{ kW}$. Stator copper loss is $1.2\text{ kW}$, stator core loss is $0.6\text{ kW}$, and combined friction, windage, and stray loss is $0.8\text{ kW}$.

> [!question]- Part 1. Find the synchronous speed $N_s$ (rpm), percent slip $s$ (%), and rotor frequency $f_r$ (Hz).
> **Hint**
>
> $N_s = 120f/P$, $s = (N_s - N_r)/N_s$, and $f_r = sf$.
>
> **Work**
>
> $N_s = 120(50)/8 = 750\text{ rpm}$, $s = 3.40\%$, $f_r = (0.0340)(50) = 1.70\text{ Hz}$
>
> **Answer:** $Ns = 750.0$ rpm; $s = 3.400$ %; $fr = 1.700$ Hz

> [!question]- Part 2. Find the air-gap power $P_{\text{ag}}$, rotor copper loss $P_{\text{RCL}}$, and shaft output power $P_{\text{sh}}$ in kW.
> **Hint**
>
> $P_{\text{ag}} = P_{\text{in}} - P_{\text{SCL}} - P_{\text{core}}$, $P_{\text{RCL}} = sP_{\text{ag}}$, $P_{\text{conv}} = (1-s)P_{\text{ag}}$, $P_{\text{sh}} = P_{\text{conv}} - P_{\text{fw}}$.
>
> **Work**
>
> $P_{\text{ag}} = 26.20\text{ kW}$, $P_{\text{RCL}} = 0.89\text{ kW}$, $P_{\text{conv}} = 25.31\text{ kW}$, $P_{\text{sh}} = 24.51\text{ kW}$
>
> **Answer:** $Pag = 26.20$ kW; $Prcl = 0.8908$ kW; $Psh = 24.51$ kW

> [!question]- Part 3. Find the developed torque $T_d$ ($\text{N}\cdot\text{m}$), shaft torque $T_{\text{sh}}$ ($\text{N}\cdot\text{m}$), and overall efficiency $\eta$ (%).
> **Hint**
>
> $T_d = P_{\text{ag}}/\omega_s$ and $T_{\text{sh}} = P_{\text{sh}}/\omega_r$.
>
> **Work**
>
> $\omega_s = 78.540\text{ rad/s}$, $\omega_r = 75.869\text{ rad/s}$; $T_d = 333.59\text{ N}\cdot\text{m}$, $T_{\text{sh}} = 323.04\text{ N}\cdot\text{m}$, $\eta = 87.53\%$
>
> **Answer:** $Td = 333.59$ N·m; $Tsh = 323.04$ N·m; $eta = 87.53$ %

### DCMP6

A 6-pole, 3-phase, $50\text{ Hz}$, Y-connected alternator has $54$ stator slots with $4$ conductors per slot. The coils are short-pitched by $2$ slot(s), and sinusoidal useful flux per pole is $\Phi = 60\text{ mWb}$.

> [!question]- Part 1. Find the pitch factor $k_p$ and combined winding factor $k_w = k_p k_d$.
> **Hint**
>
> $\beta = 180^\circ/(\text{slots/pole})$, $\alpha = (\text{short slots})\beta$, $k_p = \cos(\alpha/2)$, $k_d = \sin(m\beta/2)/(m\sin(\beta/2))$, $k_w = k_p k_d$.
>
> **Work**
>
> $\text{slots/pole} = 9$, $m = 3$, $\beta = 20.00^\circ$, $\alpha = 40.00^\circ$; $k_p = 0.9397$, $k_d = 0.9598$, $k_w = 0.9019$
>
> **Answer:** $kp = 0.9397$; $kw = 0.9019$

> [!question]- Part 2. Find the turns in series per phase $T_{\text{ph}}$ and induced phase EMF $E_{\text{ph}}$ in V.
> **Hint**
>
> $T_{\text{ph}} = Z_{\text{ph}}/2$ and $E_{\text{ph}} = 4.44\,f\Phi T_{\text{ph}} k_p k_d$.
>
> **Work**
>
> $Z_{\text{ph}} = 72$, $T_{\text{ph}} = 36$; $E_{\text{ph}} = 4.44(50)(0.060)(36)(0.9397)(0.9598) = 432.49\text{ V}$
>
> **Answer:** $Tph = 36.00$ turns; $Eph = 432.49$ V

> [!question]- Part 3. Find the induced line-to-line voltage $E_L$ in V.
> **Hint**
>
> For a Y-connected stator, $E_L = \sqrt{3}\,E_{\text{ph}}$.
>
> **Work**
>
> $E_L = \sqrt{3}(432.49) = 749.09\text{ V}$
>
> **Answer:** $EL = 749.09$ V

### DCMP7

A $750\text{ kVA}$, $2200\text{ V}$, 3-phase Y-connected alternator has per-phase armature resistance $R_a = 0.30\ \Omega$ and synchronous reactance $X_s = 3.00\ \Omega$.

> [!question]- Part 1. Find the rated per-phase terminal voltage $V_p$ (V) and full-load armature current $I_a$ (A).
> **Hint**
>
> $V_p = V_L/\sqrt{3}$ and $I_a = S/(\sqrt{3}\,V_L)$.
>
> **Work**
>
> $V_p = 2200/\sqrt{3} = 1,270.17\text{ V}$, $I_a = 750,000/(\sqrt{3}\times 2200) = 196.82\text{ A}$
>
> **Answer:** $Vp = 1,270.17$ V; $Ia = 196.82$ A

> [!question]- Part 2. Find the no-load phase EMF $E_0$ (V) and voltage regulation $\text{VR}_{\text{lag}}$ (%) at full load and $0.85$ lagging PF.
> **Hint**
>
> $E_0 = \sqrt{(V_p\cos\phi + I_a R_a)^2 + (V_p\sin\phi + I_a X_s)^2}$ and $\text{VR} = (E_0 - V_p)/V_p \times 100\%$.
>
> **Work**
>
> $E_0 = 1,697.98\text{ V}$, $\text{VR}_{\text{lag}} = (1,697.98 - 1,270.17)/1,270.17 \times 100\% = 33.68\%$
>
> **Answer:** $E0 = 1,697.98$ V; $VR_lag = 33.68$ %

> [!question]- Part 3. Find the voltage regulation $\text{VR}_{\text{lead}}$ (%) at full load and $0.85$ leading PF (include sign).
> **Hint**
>
> Use the minus sign in the quadrature term: $(V_p\sin\phi - I_a X_s)^2$.
>
> **Work**
>
> $E_{0,\text{lead}} = 1,141.40\text{ V}$, $\text{VR}_{\text{lead}} = (1,141.40 - 1,270.17)/1,270.17 \times 100\% = -10.14\%$
>
> **Answer:** $VR_lead = -10.14$ %

### DCMP8

In a plant equipment audit: (a) a $1500\text{ rpm}$ motor drives a $900\text{ mm}$ diameter circular saw blade through a gear reducer of velocity ratio $\text{VR} = 2.2$; (b) a $500\text{ hp}$, $3600\text{ rpm}$ motor drives a $44\text{ in}$ diameter chain sprocket at $82\%$ output efficiency; (c) the standby engine-generator is rated $7500\text{ kVA}$ at $0.85$ PF with $\eta_{\text{gen}} = 93\%$ and overall plant efficiency $\eta_{\text{plant}} = 24\%$.

> [!question]- Part 1. Find the saw blade peripheral speed in m/s and ft/s.
> **Hint**
>
> $N_{\text{blade}} = N_1/\text{VR}$, $v = \pi D (N_{\text{blade}}/60)$, and $1\text{ ft} = 0.3048\text{ m}$.
>
> **Work**
>
> $N_{\text{blade}} = 681.8\text{ rpm}$; $v = 32.13\text{ m/s} = 105.41\text{ ft/s}$
>
> **Answer:** $v_ms = 32.13$ m/s; $v_fts = 105.41$ ft/s

> [!question]- Part 2. Find the sprocket output power (hp) and tangential chain force $F_t$ (lb).
> **Hint**
>
> $P_{\text{out}} = \eta_{\text{tr}} P_{\text{motor}}$, $T = 33,000 P_{\text{out}}/(2\pi N)$, $r = D/(2\times 12)$, $F_t = T/r$.
>
> **Work**
>
> $P_{\text{out}} = 410.0\text{ hp}$, $T_{\text{out}} = 598.16\text{ lb}\cdot\text{ft}$, $r = 1.83\text{ ft}$, $F_t = 326.27\text{ lb}$
>
> **Answer:** $Pout = 410.0$ hp; $Ft = 326.27$ lb

> [!question]- Part 3. Find the generator real output $P_e$, engine brake power $P_b$, and fuel heat input rate $\dot{Q}_{\text{fuel}}$ in kW.
> **Hint**
>
> $P_e = S\cos\phi$, $P_b = P_e/\eta_{\text{gen}}$, $\dot{Q}_{\text{fuel}} = P_e/\eta_{\text{plant}}$ (do not divide by $\eta_{\text{gen}}$ again).
>
> **Work**
>
> $P_e = 6,375.0\text{ kW}$, $P_b = 6,854.8\text{ kW}$, $\dot{Q}_{\text{fuel}} = 26,562.50\text{ kW}$
>
> **Answer:** $Pe = 6,375.0$ kW; $Pb = 6,854.8$ kW; $Qfuel = 26,562.50$ kW


## Terms

> [!question]- DCMT1. Pole pitch ($Y_p$)
> The peripheral space on a stator or armature allocated to one magnetic pole ($Z/P$ conductors or $S/P$ slots); one pole pitch always spans $180^\circ$ electrical regardless of total pole count.

> [!question]- DCMT2. Commutator and carbon brushes
> A cylindrical ring of hard-drawn copper segments insulated by mica that mechanically rectifies AC to DC, paired with soft, self-lubricating carbon (or electrographite) brushes that wear in place of the copper and aid sparkless commutation.

> [!question]- DCMT3. Simplex lap winding vs. simplex wave winding
> Simplex lap gives $A = P$ parallel armature paths (low voltage, high current); simplex wave gives $A = 2$ parallel paths regardless of $P$ (high voltage, low current).

> [!question]- DCMT4. Armature reaction and interpoles
> Armature load current creates a cross-flux that shifts the magnetic neutral axis (forward in generators, backward in motors) and demagnetizes the main poles; series-wired interpoles and compensating windings counter this flux to prevent brush sparking.

> [!question]- DCMT5. Back EMF (counter-EMF) $E_b$
> The voltage induced in a rotating DC motor armature that opposes the applied line voltage ($E_b = V - I_a R_a - V_{\text{brush}}$), making the motor self-regulating as shaft load varies.

> [!question]- DCMT6. Open-circuit (OC) and short-circuit (SC) transformer tests
> The OC test (LV side at rated voltage, HV open) measures constant core loss $P_i = P_{oc}$; the SC test (HV side at rated current, LV shorted) measures full-load copper loss $P_{\text{cu,FL}} = P_{sc}$ and series impedance $Z_{e1}$.

> [!question]- DCMT7. Current transformer (CT) and potential transformer (PT)
> Instrument transformers that step high grid currents to $5\text{ A}$ or $1\text{ A}$ (CT) and high voltages to $110\text{ V}$ or $120\text{ V}$ (PT) for safe metering; a CT secondary must never be open-circuited under load.

> [!question]- DCMT8. Slip ($s$) in an induction motor
> The fractional lag of the rotor speed $N_r$ behind the rotating stator field speed $N_s$: $s = (N_s - N_r)/N_s$, equal to $1$ at standstill and typically $2\%$ to $5\%$ at full load.

> [!question]- DCMT9. Damper (amortisseur) winding
> Short-circuited copper bars embedded in synchronous motor pole faces that let the motor self-start as a squirrel-cage induction motor up to roughly $95\%$ of $N_s$ before DC excitation pulls it into synchronism, and also damp hunting.

> [!question]- DCMT10. Synchronous condenser and V-curve
> A V-curve plots synchronous motor armature current $I_a$ against DC field current $I_f$ (minimum $I_a$ at unity PF); an over-excited synchronous motor running at no mechanical load draws leading current to correct plant power factor and is called a synchronous condenser.


## Theory check

> [!question]- DCMC1. Why does the tiny air gap store most of the coupling magnetic energy in an electrical machine rather than the much larger silicon-steel iron core?
> Magnetic energy density is $u = B^2/(2\mu_0\mu_r)$. Because silicon steel has $\mu_r \approx 1000$ to $5000$ while air has $\mu_r = 1$, the air gap stores roughly $1000$ times more energy per unit volume at the same flux density $B$.

> [!question]- DCMC2. What four conditions must hold simultaneously for a self-excited DC shunt generator to build up terminal voltage from rest?
> (1) Residual magnetism in the field poles, (2) correct field polarity reinforcing residual flux, (3) shunt-field resistance below the critical resistance $R_c$, and (4) shaft speed above the critical speed $N_c$.

> [!question]- DCMC3. Why must a DC series motor never be started unloaded or driven through a flat belt that could slip off?
> In a series motor, $\Phi \propto I_a$. If shaft load vanishes, $I_a$ and $\Phi$ drop toward zero, forcing $N \propto (V - I_a R_a)/\Phi$ to climb uncontrollably until centrifugal stresses destroy the rotor.

> [!question]- DCMC4. What happens to full-load line current if supply voltage to a loaded shunt or compound DC motor drops to $90\%$ of rated at constant load power?
> Line current increases by roughly $10\%$ (strictly $1/0.90 - 1 = 11.1\%$), raising $I^2R$ copper heating and risking motor overheating unless load is reduced.

> [!question]- DCMC5. Why can a transformer not operate on steady DC, and why must a current transformer (CT) secondary never be open-circuited under load?
> Steady DC produces zero changing flux and zero counter-EMF, so primary current is limited only by tiny winding resistance and burns the coil. Opening a CT secondary removes opposing secondary MMF, driving the core into deep saturation and inducing dangerous high peak voltages.

> [!question]- DCMC6. How do you reverse the rotation of a three-phase induction motor, and by what fraction does a Wye-Delta ($Y$-$\Delta$) starter reduce starting line current and torque?
> Interchange any two of the three supply leads to reverse stator phase sequence. Starting a $\Delta$-rated motor in $Y$ lowers phase voltage to $1/\sqrt{3}$ ($57.7\%$) and cuts both starting line current and starting torque to exactly $1/3$ of DOL values.

> [!question]- DCMC7. How does increasing rotor resistance $R_2'$ affect a three-phase induction motor's maximum (pull-out) torque $T_{\max}$ and the slip $s_{\max}$ at which it occurs?
> The magnitude of $T_{\max}$ is completely independent of $R_2'$; increasing $R_2'$ shifts $s_{\max}$ toward higher slip (lower speed), which raises starting torque without changing the peak torque height.

> [!question]- DCMC8. What four conditions are required to synchronize an alternator to an infinite bus, and which control adjusts real power $P$ vs. reactive power $Q$ afterward?
> Synchronizing requires equal voltage magnitude, equal frequency, identical phase sequence, and zero phase angle. Once paralleled on an infinite bus, the prime mover governor controls real power $P$ and DC field excitation $I_f$ controls reactive power $Q$.
