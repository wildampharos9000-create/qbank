---
type: drill-set
generated: drill_to_md
drill: dcm-three-phase-induction-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: DC and AC Machinery
semester: 3rd Year - 1st Semester
topic: "Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection"
companion: "[[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection - Reviewer]]"
tags:
  - drill
---
# Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection - Reviewer]].

## Formulas from memory

> [!question]- IMSMF1. Synchronous speed $N_s$, fractional slip $s$, rotor speed $N_r$, and rotor frequency $f_r$
> $$N_s = \frac{120f}{P}, \qquad s = \frac{N_s - N_r}{N_s}, \qquad N_r = N_s(1-s), \qquad f_r = s f$$ with $N_s, N_r$ in rpm, $f, f_r$ in Hz, and $P$ equal to the number of poles.

> [!question]- IMSMF2. Shop-test extraction of $R_1$, $R_2'$, $P_{\text{rot}}$, and frequency-scaled $X_{\text{br}}(f)$ for a Y-connected induction motor
> $$R_1 = \frac{V_{\text{dc}}}{2I_{\text{dc}}}, \qquad R_{\text{br}} = \frac{P_{\text{br}}}{3I_{\text{br}}^2} = R_1 + R_2', \qquad P_{\text{rot}} = P_{\text{nl}} - 3I_{\text{nl}}^2 R_1, \qquad X_{\text{br}}(f) = X_{\text{br}}(f_{\text{br}})\frac{f}{f_{\text{br}}}$$ with $X_m = X_{\text{nl}} - X_1$ and IEEE 112 $X_1/X_2'$ splits of 50/50% (Design A, D, wound rotor), 40/60% (Design B), and 30/70% (Design C).

> [!question]- IMSMF3. Induction motor power-stage ratio ($P_{\text{ag}}, P_{\text{RCL}}, P_{\text{conv}}$), shaft power $P_{\text{sh}}$, and developed vs. shaft torque
> $$P_{\text{ag}} : P_{\text{RCL}} : P_{\text{conv}} = 1 : s : (1 - s), \qquad P_{\text{sh}} = P_{\text{conv}} - P_{\text{rot}}$$ $$T_d = \frac{P_{\text{ag}}}{\omega_s} = \frac{P_{\text{conv}}}{\omega_r}, \qquad T_{\text{sh}} = \frac{P_{\text{sh}}}{\omega_r}$$ where $\omega_s = 2\pi N_s/60$ and $\omega_r = (1-s)\omega_s$ in rad/s.

> [!question]- IMSMF4. Thevenin breakdown slip $s_{\max}$ and breakdown (pull-out) torque $T_{\max}$ of a three-phase induction motor
> $$s_{\max} = \frac{R_2'}{\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}}, \qquad T_{\max} = \frac{3V_{\text{th}}^2}{2\omega_s\left[R_{\text{th}} + \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}\right]}$$ Note that $T_{\max}$ is independent of $R_2'$ and scales with $V^2$.

> [!question]- IMSMF5. Kloss torque-slip ratio equation (neglecting $R_{\text{th}}$) and standstill starting torque ratio $T_{\text{st}}/T_{\max}$
> $$\frac{T}{T_{\max}} = \frac{2}{\dfrac{s}{s_{\max}} + \dfrac{s_{\max}}{s}}, \qquad \frac{T_{\text{st}}}{T_{\max}} = \frac{2 s_{\max}}{1 + s_{\max}^2}$$ valid when $R_{\text{th}} \ll X_{\text{th}} + X_2'$.

> [!question]- IMSMF6. DOL starting torque ratio $T_{\text{DOL}}/T_{\text{FL}}$ and line-current / torque reduction factors for Wye-Delta, autotransformer (tap $k$), and primary resistor (fraction $x$)
> $$\frac{T_{\text{DOL}}}{T_{\text{FL}}} = \left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}}$$ Wye-Delta: $I_{\text{line}} = \frac{1}{3}I_{\text{DOL}},\ T_{\text{st}} = \frac{1}{3}T_{\text{DOL}}$. Autotransformer: $I_{\text{line}} = k^2 I_{\text{DOL}},\ T_{\text{st}} = k^2 T_{\text{DOL}}$ ($I_{\text{motor}} = k I_{\text{DOL}}$). Primary resistor: $I_{\text{line}} = x I_{\text{DOL}},\ T_{\text{st}} = x^2 T_{\text{DOL}}$.

> [!question]- IMSMF7. Alternator per-phase RMS EMF equation, pitch factor $k_p$, distribution factor $k_d$, and short-pitch angle $\alpha$ to eliminate the $n$th odd harmonic
> $$E_{\text{ph}} = 4.44\,f\Phi T_{\text{ph}} k_p k_d, \qquad k_p = \cos\left(\frac{\alpha}{2}\right), \qquad k_d = \frac{\sin(m\beta/2)}{m\sin(\beta/2)}, \qquad \alpha = \frac{180^\circ}{n}$$ where $m$ is slots per pole per phase and $\beta = 180^\circ / (\text{slots/pole})$.

> [!question]- IMSMF8. Alternator synchronous impedance $Z_s$ and reactance $X_s$ from OCC/SCC tests, internal EMF $E_0$, and voltage regulation VR
> $$Z_s = \frac{E_{\text{oc,L}}/\sqrt{3}}{I_{\text{sc}}}, \qquad X_s = \sqrt{Z_s^2 - R_a^2}$$ $$E_0 = \sqrt{(V_p\cos\phi + I_a R_a)^2 + (V_p\sin\phi \pm I_a X_s)^2}, \qquad \text{VR} = \frac{E_0 - V_p}{V_p} \times 100\%$$ using $+$ for lagging PF and $-$ for leading PF.

> [!question]- IMSMF9. Cylindrical-rotor synchronous machine real power $P$, reactive power $Q$, and static stability limit $P_{\max}$ (neglecting $R_a$)
> $$P = \frac{3V_p E_0}{X_s}\sin\delta = P_{\max}\sin\delta, \qquad Q = \frac{3V_p}{X_s}(E_0\cos\delta - V_p), \qquad P_{\max} = \frac{3V_p E_0}{X_s}$$ where $\delta$ is the power angle and static stability peaks at $\delta = 90^\circ$.

> [!question]- IMSMF10. Parallel alternator governor speed-droop equation for real power sharing
> $$P = s_P(f_{\text{nl}} - f_{\text{sys}}), \qquad P_A + P_B = P_{\text{load}}$$ where $s_P$ is the governor droop slope (MW/Hz or kW/Hz), $f_{\text{nl}}$ is the no-load setpoint frequency, and $f_{\text{sys}}$ is the common electrical frequency.

> [!question]- IMSMF11. Synchronous motor electrical input power, leading reactive power $Q_{\text{sm}}$, kVA rating $S_{\text{sm}}$, and operating PF for plant PF correction
> $$P_{\text{sm}} = \frac{P_{\text{sh}}}{\eta_{\text{sm}}}, \qquad Q_{\text{sm}} = Q_{\text{tot}} - Q_1, \qquad S_{\text{sm}} = \sqrt{P_{\text{sm}}^2 + Q_{\text{sm}}^2}, \qquad \text{PF}_{\text{sm}} = \frac{P_{\text{sm}}}{S_{\text{sm}}}\text{ leading}$$ where $Q_1 = P_1\tan(\arccos\text{PF}_1)$ and $Q_{\text{tot}} = (P_1 + P_{\text{sm}})\tan(\arccos\text{PF}_{\text{tot}})$.

> [!question]- IMSMF12. Intermittent duty-cycle RMS power $P_{\text{rms}}$ (with standstill cooling discount) and high-altitude motor derating rule above $1000\text{ m}$
> $$P_{\text{rms}} = \sqrt{\frac{\sum P_i^2 t_i}{t_{\text{eff}}}}, \qquad t_{\text{eff}} = t_{\text{run}} + c\,t_{\text{rest}}$$ with $c = 1/2$ for TEFC and $c = 1/3$ for ODP, checking $P_{\text{peak}} \le 2.0\,P_{\text{rated}}$. Above $1000\text{ m}$ elevation, derate allowable output by $1\%$ per $100\text{ m}$.


## Problems with fresh numbers

### IMSMP1

A 440 V (L-L), 60 Hz, 4-pole, Y-connected NEMA Design B squirrel-cage induction motor yields the following shop-test readings: DC stator test (L-L) $V_{\text{dc}} = 12.0\text{ V}$, $I_{\text{dc}} = 28\text{ A}$; no-load test at 440 V, 60 Hz with $I_{\text{nl}} = 18.5\text{ A}$, $P_{\text{nl}} = 1700\text{ W}$; blocked-rotor test at 15 Hz with $V_{\text{br}} = 64.5\text{ V}$ (L-L), $I_{\text{br}} = 65\text{ A}$, $P_{\text{br}} = 4500\text{ W}$. Use the IEEE Design B split ($X_1 = 0.40 X_{\text{br}}$, $X_2' = 0.60 X_{\text{br}}$) and analyze the motor at slip $s = 2.5\%$.

> [!question]- Part 1. Find the referred rotor resistance $R_2'$ and magnetizing reactance $X_m$ (at 60 Hz) in $\Omega$.
> **Hint**
>
> $R_1 = V_{\text{dc}}/(2I_{\text{dc}})$, $R_2' = P_{\text{br}}/(3I_{\text{br}}^2) - R_1$, scale $X_{\text{br}}$ by $60/15$, and $X_m = X_{\text{nl}} - X_1$.
>
> **Work**
>
> $R_1 = 12.0/(2\times 28) = 0.214\ \Omega$, $R_{\text{br}} = 4500/(3\times 65^2) = 0.3550\ \Omega$, so $R_2' = 0.141\ \Omega$. $X_{\text{br}}(60\text{ Hz}) = 1.799\ \Omega \implies X_1 = 0.719\ \Omega$. From no-load, $X_{\text{nl}} = 13.631\ \Omega \implies X_m = 13.631 - 0.719 = 12.912\ \Omega$.
>
> **Answer:** $R2' = 0.1407$ ohm; $Xm = 12.91$ ohm

> [!question]- Part 2. At $s = 2.5\%$, find the stator current $I_1$ (A) and developed electromagnetic torque $T_d$ ($\text{N}\cdot\text{m}$).
> **Hint**
>
> Combine $jX_m$ in parallel with $R_2'/s + jX_2'$, add $R_1 + jX_1$, then use $T_d = P_{\text{ag}}/\omega_s$.
>
> **Work**
>
> $\mathbf{Z}_{\text{in}} = 4.341 + j3.376\ \Omega$ ($|\mathbf{Z}_{\text{in}}| = 5.499\ \Omega$), so $I_1 = 254.03/5.499 = 46.20\text{ A}$. $P_{\text{ag}} = 27.79 - 1.37 = 26.42\text{ kW}$, giving $T_d = (26.42\times 1000)/188.50 = 140.16\text{ N}\cdot\text{m}$.
>
> **Answer:** $I1 = 46.20$ A; $Td = 140.16$ N*m

> [!question]- Part 3. Find the shaft output power $P_{\text{sh}}$ (kW) and overall efficiency $\eta$ (%).
> **Hint**
>
> $P_{\text{conv}} = (1-s)P_{\text{ag}}$, $P_{\text{sh}} = P_{\text{conv}} - P_{\text{rot}}$, and $\eta = (P_{\text{sh}}/P_{\text{in}})\times 100\%$.
>
> **Work**
>
> $P_{\text{rot}} = 1,480.0\text{ W}$, $P_{\text{conv}} = (1-0.025)(26.42) = 25.76\text{ kW}$, so $P_{\text{sh}} = 24.28\text{ kW}$ and $\eta = (24.28/27.79)\times 100\% = 87.36\%$.
>
> **Answer:** $P_sh = 24.28$ kW; $eta = 87.36$ %

### IMSMP2

A 480 V (L-L), 60 Hz, 6-pole, Y-connected three-phase induction motor has per-phase IEEE equivalent-circuit parameters $R_1 = 0.24\ \Omega$, $R_2' = 0.16\ \Omega$, $X_1 = 0.85\ \Omega$, $X_2' = 1.05\ \Omega$, and $X_m = 14.0\ \Omega$.

> [!question]- Part 1. Using the exact Thevenin equivalent, find the breakdown slip $s_{\max}$ (%) and breakdown torque $T_{\max}$ ($\text{N}\cdot\text{m}$).
> **Hint**
>
> $D = \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}$, $s_{\max} = R_2'/D$, $T_{\max} = 3V_{\text{th}}^2 / [2\omega_s(R_{\text{th}} + D)]$.
>
> **Work**
>
> $V_{\text{th}} = 261.23\text{ V}$, $R_{\text{th}} = 0.2133\ \Omega$, $X_{\text{th}} = 0.8048\ \Omega$, $D = 1.8670\ \Omega$. Thus $s_{\max} = 0.16/1.8670 = 8.57\%$ and $T_{\max} = 391.57\text{ N}\cdot\text{m}$.
>
> **Answer:** $s_max = 8.570$ %; $T_max = 391.57$ N*m

> [!question]- Part 2. Find the reduced breakdown torque $T_{\max,\text{dip}}$ ($\text{N}\cdot\text{m}$) during a 15% feeder voltage dip.
> **Hint**
>
> Torque scales with the square of supply voltage: $T \propto V^2$.
>
> **Work**
>
> $T_{\max,\text{dip}} = (1 - 15/100)^2(391.57) = 282.91\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_max,dip = 282.91$ N*m

> [!question]- Part 3. If this were a wound-rotor motor, find the external referred rotor resistance $R_{\text{ext}}'$ ($\Omega$) needed to place peak torque $T_{\max}$ right at standstill ($s_{\max} = 1$).
> **Hint**
>
> Set $R_2' + R_{\text{ext}}' = D = \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}$.
>
> **Work**
>
> $R_{\text{ext}}' = D - R_2' = 1.8670 - 0.16 = 1.707\ \Omega$.
>
> **Answer:** $R_ext' = 1.707$ ohm

### IMSMP3

A 460 V, 60 Hz, three-phase $\Delta$-rated squirrel-cage induction motor has a full-load current of $I_{\text{FL}} = 46\text{ A}$ and full-load slip $s_{\text{FL}} = 3.5\%$. Started direct-on-line (DOL), it draws $6.5$ times full-load current. Neglect starter losses and magnetizing current.

> [!question]- Part 1. Find the DOL starting current $I_{\text{DOL}}$ (A) and DOL starting torque as a multiple of full-load torque ($T_{\text{DOL}}/T_{\text{FL}}$).
> **Hint**
>
> $I_{\text{DOL}} = (I_{\text{DOL}}/I_{\text{FL}})I_{\text{FL}}$ and $T_{\text{DOL}}/T_{\text{FL}} = (I_{\text{DOL}}/I_{\text{FL}})^2 s_{\text{FL}}$.
>
> **Work**
>
> $I_{\text{DOL}} = (6.5)(46) = 299.0\text{ A}$, $T_{\text{DOL}}/T_{\text{FL}} = (6.5)^2(3.5/100) = 1.48$.
>
> **Answer:** $I_DOL = 299.0$ A; $T_DOL/T_FL = 1.479$ pu

> [!question]- Part 2. Find the supply line starting current (A) for (i) a Wye-Delta ($Y$-$\Delta$) starter and (ii) an autotransformer on its 80% tap.
> **Hint**
>
> Wye-Delta scales line current by $1/3$; an autotransformer scales line current by $k^2$.
>
> **Work**
>
> $I_{Y\text{-}\Delta} = 299.0/3 = 99.7\text{ A}$; $I_{\text{line,auto}} = (0.80)^2(299.0) = 191.4\text{ A}$ (vs. $239.2\text{ A}$ for a 80% primary resistor).
>
> **Answer:** $I_Y-Delta = 99.67$ A; $I_line,auto = 191.4$ A

> [!question]- Part 3. If the driven load requires a minimum breakaway torque of $1.15\,T_{\text{FL}}$, find the minimum autotransformer tap $k_{\min}$ (%) and resulting supply line current $I_{\text{line}}$ (A).
> **Hint**
>
> Solve $k_{\min}^2 T_{\text{DOL}} = T_{\text{req}}$, then $I_{\text{line}} = k_{\min}^2 I_{\text{DOL}}$.
>
> **Work**
>
> $k_{\min} = \sqrt{1.15/1.48} = 88.2\%$, and $I_{\text{line}} = (1.15/1.48)(299.0) = 232.5\text{ A}$.
>
> **Answer:** $k_min = 88.19$ %; $I_line = 232.5$ A

### IMSMP4

A 1000 kVA, 11000 V (L-L), 60 Hz, 3-phase Y-connected cylindrical-rotor alternator has effective armature resistance $R_a = 0.40\ \Omega$/phase. At a chosen DC field current, the OCC gives $E_{\text{oc,L}} = 6,050\text{ V}$ (L-L) and the SCC gives $I_{\text{sc}} = 100\text{ A}$.

> [!question]- Part 1. Find the synchronous reactance $X_s$ in $\Omega$/phase.
> **Hint**
>
> Convert $E_{\text{oc,L}}$ to per-phase ($E_{\text{oc,L}}/\sqrt{3}$), find $Z_s = E_{\text{oc,ph}}/I_{\text{sc}}$, then $X_s = \sqrt{Z_s^2 - R_a^2}$.
>
> **Work**
>
> $E_{\text{oc,ph}} = 6,050/\sqrt{3} = 3,493.0\text{ V}$, $Z_s = 3,493.0/100 = 34.930\ \Omega$, $X_s = \sqrt{34.930^2 - 0.40^2} = 34.93\ \Omega$.
>
> **Answer:** $Xs = 34.93$ ohm

> [!question]- Part 2. Compute the full-load voltage regulation (%) at $0.75$ lagging PF and at $0.75$ leading PF (include sign for leading PF).
> **Hint**
>
> $E_0 = \sqrt{(V_p\cos\phi + I_a R_a)^2 + (V_p\sin\phi \pm I_a X_s)^2}$ ($+$ lag, $-$ lead), $\text{VR} = (E_0 - V_p)/V_p \times 100\%$.
>
> **Work**
>
> $V_p = 6,350.9\text{ V}$, $I_a = 52.49\text{ A}$. Lagging: $E_0 = 7,700.4\text{ V} \implies \text{VR}_{\text{lag}} = 21.25\%$. Leading: $E_0 = 5,337.9\text{ V} \implies \text{VR}_{\text{lead}} = -15.95\%$.
>
> **Answer:** $VR_lag = 21.25$ %; $VR_lead = -15.95$ %

> [!question]- Part 3. Neglecting $R_a$, find the power angle $\delta$ (degrees) and static stability limit $P_{\max}$ (MW) at full load and $0.75$ lagging PF.
> **Hint**
>
> $\mathbf{E}_0 = (V_p + X_s I_a\sin\phi) + j(X_s I_a\cos\phi)$, $\delta = \arctan(E_{0,\text{im}}/E_{0,\text{re}})$, and $P_{\max} = 3V_p E_0/X_s$.
>
> **Work**
>
> $\mathbf{E}_0 = 7,563.4 + j1,374.9\text{ V}$ ($E_0 = 7,687.4\text{ V}$), so $\delta = 10.30^\circ$ and $P_{\max} = 4.19\text{ MW}$.
>
> **Answer:** $delta = 10.30$ deg; $P_max = 4.193$ MW

### IMSMP5

Two isolated parallel alternators supply a combined plant load of $P_L = 3.20\text{ MW}$. Generator A has no-load frequency $f_{\text{nl},A} = 61.2\text{ Hz}$ with governor droop slope $s_{PA} = 1.8\text{ MW/Hz}$. Generator B has $f_{\text{nl},B} = 60.8\text{ Hz}$ with $s_{PB} = 1.6\text{ MW/Hz}$.

> [!question]- Part 1. Find the common system frequency $f_{\text{sys}}$ in Hz.
> **Hint**
>
> Solve $s_{PA}(f_{\text{nl},A} - f_{\text{sys}}) + s_{PB}(f_{\text{nl},B} - f_{\text{sys}}) = P_L$ for $f_{\text{sys}}$.
>
> **Work**
>
> $f_{\text{sys}} = [(1.8)(61.2) + (1.6)(60.8) - 3.20] / (1.8 + 1.6) = 60.07\text{ Hz}$.
>
> **Answer:** $f_sys = 60.07$ Hz

> [!question]- Part 2. Find the real power output of Generator A ($P_A$) and Generator B ($P_B$) in MW.
> **Hint**
>
> Substitute $f_{\text{sys}}$ back into $P = s_P(f_{\text{nl}} - f_{\text{sys}})$ for each unit.
>
> **Work**
>
> $P_A = 1.8(61.2 - 60.07) = 2.03\text{ MW}$, $P_B = 1.6(60.8 - 60.07) = 1.17\text{ MW}$.
>
> **Answer:** $P_A = 2.033$ MW; $P_B = 1.167$ MW

### IMSMP6

An industrial plant draws $P_1 = 600\text{ kW}$ at $0.80$ lagging power factor from a 460 V three-phase feeder. A new compressor is installed, driven by a synchronous motor rated at $150\text{ kW}$ shaft output with $92\%$ efficiency. The synchronous motor is over-excited to raise the combined plant power factor to $0.95$ lagging.

> [!question]- Part 1. Find the synchronous motor real electrical input power $P_{\text{sm}}$ (kW) and the leading reactive power $Q_{\text{sm}}$ (kVAR) it must supply.
> **Hint**
>
> $P_{\text{sm}} = P_{\text{sh}}/\eta_{\text{sm}}$; compute $Q_1 = P_1\tan(\arccos\text{PF}_1)$ and $Q_{\text{tot}} = (P_1+P_{\text{sm}})\tan(\arccos\text{PF}_{\text{tot}})$, then $Q_{\text{sm,lead}} = Q_1 - Q_{\text{tot}}$.
>
> **Work**
>
> $P_{\text{sm}} = 150/(92/100) = 163.04\text{ kW}$. $Q_1 = 450.00\text{ kVAR}$, $Q_{\text{tot}} = 250.80\text{ kVAR}$, so the motor supplies $Q_{\text{sm}} = 450.00 - 250.80 = 199.20\text{ kVAR}$ leading.
>
> **Answer:** $P_sm = 163.04$ kW; $Q_sm (lead) = 199.20$ kVAR

> [!question]- Part 2. Find the required kVA rating $S_{\text{sm}}$ (kVA) and operating leading power factor $\text{PF}_{\text{sm}}$ of the synchronous motor.
> **Hint**
>
> $S_{\text{sm}} = \sqrt{P_{\text{sm}}^2 + Q_{\text{sm}}^2}$ and $\text{PF}_{\text{sm}} = P_{\text{sm}}/S_{\text{sm}}$.
>
> **Work**
>
> $S_{\text{sm}} = \sqrt{163.04^2 + 199.20^2} = 257.42\text{ kVA}$, $\text{PF}_{\text{sm}} = 163.04/257.42 = 0.633$ leading.
>
> **Answer:** $S_sm = 257.42$ kVA; $PF_sm = 0.6334$ leading

> [!question]- Part 3. Find the new combined feeder line current $I_{L,\text{new}}$ in amperes.
> **Hint**
>
> $S_{\text{tot}} = P_{\text{tot}}/\text{PF}_{\text{tot}}$ and $I_{L,\text{new}} = S_{\text{tot}}/(\sqrt{3}V_L)$.
>
> **Work**
>
> $S_{\text{tot}} = 763.04/0.95 = 803.20\text{ kVA} \implies I_{L,\text{new}} = 1,008.1\text{ A}$.
>
> **Answer:** $I_L,new = 1,008.1$ A

### IMSMP7

(a) A TEFC motor repeats a periodic duty cycle: 50 kW for 15 s, 30 kW for 30 s, 12 kW for 15 s, and rest (0 kW) for 30 s (use TEFC standstill cooling factor $0.50$). (b) Separately, a centrifugal pump at 1500 m elevation ($40^\circ\text{C}$ ambient) requires $45.0\text{ kW}$ continuous shaft power from a 440 V, 60 Hz three-phase supply, with $\eta = 91\%$ and $\text{PF} = 0.88$ lagging (altitude derating $1\%$ per $100\text{ m}$ above $1000\text{ m}$).

> [!question]- Part 1. For part (a), compute the required thermally equivalent RMS power $P_{\text{rms}}$ in kW.
> **Hint**
>
> $t_{\text{eff}} = t_{\text{run}} + 0.5\,t_{\text{rest}}$ and $P_{\text{rms}} = \sqrt{\sum P_i^2 t_i / t_{\text{eff}}}$.
>
> **Work**
>
> $\sum P_i^2 t_i = 66,660\text{ kW}^2\cdot\text{s}$, $t_{\text{eff}} = 75.0\text{ s}$, so $P_{\text{rms}} = \sqrt{66,660/75.0} = 29.81\text{ kW}$.
>
> **Answer:** $P_rms = 29.81$ kW

> [!question]- Part 2. For part (b), find the required sea-level continuous motor rating $P_{\text{req,sea}}$ (kW) and the operating line current $I_L$ (A).
> **Hint**
>
> Derating factor $= 1 - 0.01(\text{elev} - 1000)/100$; $P_{\text{req,sea}} = P_{\text{sh}}/\text{df}$; $I_L = (P_{\text{sh}}/\eta)/(\sqrt{3}V_L\cos\phi)$.
>
> **Work**
>
> Derating factor $= 0.950$, so $P_{\text{req,sea}} = 45.0/0.950 = 47.37\text{ kW}$. Electrical input $P_{\text{in}} = 49.45\text{ kW}$, giving $I_L = 73.74\text{ A}$.
>
> **Answer:** $P_req,sea = 47.37$ kW; $I_L = 73.74$ A


## Terms

> [!question]- IMSMT1. IEEE induction motor equivalent circuit convention
> Keeps the shunt magnetizing reactance $jX_m$ in the middle of the T-network (because air-gap $I_m$ is 25% to 45% of rated current), splits referred rotor resistance into $R_2'$ (copper loss) plus $R_2'(1-s)/s$ (mechanical load), and lumps core loss with friction and windage into $P_{\text{rot}}$.

> [!question]- IMSMT2. Deep-bar and double-cage squirrel-cage rotors
> Rotor designs that use skin effect to achieve high effective resistance at standstill ($60\text{ Hz}$ rotor frequency forces current into the narrow upper bar edge or high-resistance outer cage for high starting torque) and low resistance at full load ($f_r \approx 1.8\text{ Hz}$ spreads current across the full copper bar or inner cage for high efficiency).

> [!question]- IMSMT3. NEMA Design Classes A, B, C, and D (MG 1)
> Design A: high inrush (6 to $8\,I_{\text{FL}}$), high $T_{\max}$, low slip. Design B: general-purpose standard (5 to $6\,I_{\text{FL}}$, 2% to 5% slip: pumps, fans). Design C: double-cage, high $T_{\text{st}}$ (2.0 to $2.5\,T_{\text{FL}}$), low slip (conveyors, compressors). Design D: high-resistance cage, very high $T_{\text{st}} \ge 2.75\,T_{\text{FL}}$, high slip 5% to 13% (punch presses, hoists).

> [!question]- IMSMT4. NEMA locked-rotor kVA code letter
> A nameplate code (`A` through `V`, such as Code G at 5.60 to 6.29 kVA/hp) specifying locked-rotor apparent power per horsepower at rated voltage and frequency so worst-case DOL inrush current can be calculated directly.

> [!question]- IMSMT5. VFD constant-torque region vs. field-weakening region
> Below base frequency ($f \le 60\text{ Hz}$), the VFD holds $V/f$ constant to maintain rated flux and full rated torque (constant-torque region). Above base frequency, voltage caps at $V_{\text{rated}}$ so flux and available torque drop as $1/f$ at constant power (field-weakening region).

> [!question]- IMSMT6. Cylindrical (non-salient) rotor vs. salient-pole alternator rotor
> High-speed steam and gas turbines (1800 or 3600 rpm at 60 Hz) use solid forged 2- or 4-pole cylindrical rotors to withstand centrifugal stress; low-speed hydro turbines and diesel engines (100 to 1200 rpm) use large-diameter multi-pole salient-pole rotors.

> [!question]- IMSMT7. Open-Circuit Characteristic (OCC), Short-Circuit Characteristic (SCC), and Short-Circuit Ratio (SCR)
> OCC plots $E_{\text{oc,L}}$ vs. $I_f$ (bends with iron saturation); SCC plots $I_{\text{sc}}$ vs. $I_f$ as a straight line (demagnetizing armature reaction keeps the core unsaturated). $\text{SCR} \approx 1/X_{s,\text{pu}}$; higher SCR indicates a larger air gap, better voltage regulation, and higher stability margin.

> [!question]- IMSMT8. Damper (amortisseur) windings and synchronous condenser
> Damper windings are short-circuited copper bars embedded in synchronous motor pole faces that start the rotor as an induction motor to ~95% $N_s$ and damp hunting. A synchronous condenser is an over-excited synchronous motor running unloaded solely to supply leading kVAR for power factor correction.

> [!question]- IMSMT9. Constant-torque, variable-torque (quadratic), and constant-power mechanical load profiles
> Constant-torque ($T = \text{const}, P \propto N$: conveyors, reciprocating compressors); variable-torque/quadratic ($T \propto N^2, P \propto N^3$: centrifugal pumps, fans); constant-power ($T \propto 1/N$: lathe spindles, center-driven winders).

> [!question]- IMSMT10. Motor enclosures (ODP, TEFC, XP), insulation thermal classes (A, B, F, H), and Service Factor (SF)
> ODP (IP22, clean dry indoor), TEFC (IP54 to IP55, dusty/outdoor industrial standard), XP (contains internal gas/dust explosion). Max hot-spot limits at $40^\circ\text{C}$ ambient: Class A ($105^\circ\text{C}$), B ($130^\circ\text{C}$), F ($155^\circ\text{C}$ standard), H ($180^\circ\text{C}$). SF (typically 1.15) is brief-overload margin, not a continuous design target.


## Theory check

> [!question]- IMSMC1. Why does IEEE Standard 112 run the blocked-rotor test at 25% of rated frequency (15 Hz for a 60 Hz motor)?
> In deep-bar and double-cage rotors, skin effect at 60 Hz inflates effective rotor resistance and lowers leakage reactance compared to normal running slip ($f_r \approx 1.5$ to $3\text{ Hz}$). Testing at 15 Hz captures realistic running rotor parameters, after which $X_{\text{br}}$ is scaled back by $f/f_{\text{br}}$.

> [!question]- IMSMC2. What happens to breakdown torque $T_{\max}$ and breakdown slip $s_{\max}$ when you double rotor resistance $R_2'$ in a wound-rotor induction motor?
> Breakdown torque $T_{\max}$ stays completely unchanged because $R_2'$ does not appear in the $T_{\max}$ equation. Breakdown slip $s_{\max}$ doubles, shifting the peak toward standstill and raising starting torque.

> [!question]- IMSMC3. At the same 70% reduced motor voltage, why does an autotransformer starter draw less supply line current than a primary resistor starter while delivering identical starting torque?
> Both apply $0.70\,V_1$ to the motor, so both produce $0.70^2 = 49\%$ of DOL torque and $70\%$ of DOL motor current. A series resistor passes all $70\%$ current directly from the line, whereas an autotransformer steps line current down by the turns ratio $k$ a second time to $0.70^2 = 49\%$ of $I_{\text{DOL}}$.

> [!question]- IMSMC4. Why does an alternator show positive voltage regulation at lagging PF, negative voltage regulation at strongly leading PF, and why is the synchronous-impedance (EMF) method called pessimistic?
> Lagging current produces demagnetizing armature reaction (reducing flux so $E_0 > V_p$, positive VR), while leading current is magnetizing (boosting flux so $E_0 < V_p$, negative VR). The EMF method uses a single constant (often unsaturated) $X_s$, which overestimates demagnetization and predicts a higher-than-actual VR.

> [!question]- IMSMC5. How does changing DC field excitation $I_f$ affect armature current $I_a$ and power factor on a synchronous motor V-curve at constant shaft load?
> Constant shaft load fixes active current $I_a\cos\phi$, so varying $I_f$ shifts only reactive current. Under-excitation ($E_b\cos\delta < V_p$) draws lagging current, normal excitation gives unity PF and minimum $I_a$, and over-excitation ($E_b\cos\delta > V_p$) draws leading current (supplying kVAR to the grid).

> [!question]- IMSMC6. Why is a bare three-phase synchronous motor not self-starting, and what happens to its field winding during damper-bar startup?
> Sweeping stator poles exert alternating forward and reverse torque pulses 60 times per second on a stationary DC rotor, giving zero average torque. During damper-bar induction startup, the DC field winding is shorted through a discharge resistor to prevent dangerously high induced transformer voltages until the rotor reaches ~95% $N_s$.

> [!question]- IMSMC7. What two electrical penalties occur when an induction motor is heavily oversized (for example, running continuously at 33% rated load)?
> Near-constant magnetizing current $I_m$ dominates stator current at light load, causing power factor to plunge sharply (raising kVA demand and feeder losses) and lowering operating efficiency below its 75% to 95% rated-load optimum.

> [!question]- IMSMC8. State the Arrhenius thermal-life rule for motor insulation and explain why rest intervals are discounted in intermittent RMS duty-cycle sizing.
> Every $10^\circ\text{C}$ continuous temperature rise above an insulation class hot-spot limit cuts winding insulation life roughly in half. Rest intervals are discounted ($1/2$ for TEFC, $1/3$ for ODP) because the shaft-mounted cooling fan stops during standstill, reducing heat dissipation compared to running intervals.
