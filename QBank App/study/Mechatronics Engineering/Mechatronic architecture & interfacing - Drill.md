---
type: drill-set
generated: drill_to_md
drill: mech-mechatronic-architecture-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechatronics Engineering
semester: 4th Year - 1st Semester
topic: "Mechatronic architecture & interfacing"
companion: "[[Mechatronic architecture & interfacing - Reviewer]]"
tags:
  - drill
---
# Mechatronic architecture & interfacing - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Mechatronic architecture & interfacing - Reviewer]].

## Formulas from memory

> [!question]- MAF1. Unipolar $n$-bit ADC voltage step $\Delta V_{\text{ADC}}$, max mid-tread quantization error, and PWM average voltage $V_{\text{avg}}$
> $$\Delta V_{\text{ADC}} = \frac{V_{\text{ref}}}{2^n}, \qquad e_{q,\max} = \pm \frac{1}{2}\,\text{LSB} = \pm \frac{V_{\text{ref}}}{2^{n+1}}, \qquad V_{\text{avg}} = D\,V_{\text{supply}}$$ with $D = t_{\text{on}}/T_{\text{PWM}} \in [0, 1]$ and $V_{\text{ref}}, V_{\text{supply}}$ in V.

> [!question]- MAF2. Undamped torsional natural frequency ($\omega_n, f_n$) and conservative position-loop bandwidth ceiling $f_{\text{bw}}$
> $$\omega_n = \sqrt{\frac{K_t}{J_{\text{eq}}}}, \qquad f_n = \frac{1}{2\pi}\sqrt{\frac{K_t}{J_{\text{eq}}}}, \qquad f_{\text{bw}} \le \frac{f_n}{5}\text{ (up to }\frac{f_n}{3}\text{)}$$ with $K_t$ in $\text{N}\cdot\text{m/rad}$, $J_{\text{eq}}$ in $\text{kg}\cdot\text{m}^2$, and $f_n, f_{\text{bw}}$ in Hz.

> [!question]- MAF3. Practical digital control sampling frequency rule $f_s$ and zero-order hold (ZOH) phase lag $\Delta\phi_{\text{ZOH}}$
> $$f_s \ge 10\,f_{\text{bw}}\text{ to }20\,f_{\text{bw}}, \qquad \Delta\phi_{\text{ZOH}} = -\frac{1}{2}\omega_{\text{bw}} T_s\text{ (rad)} = -180^\circ\left(\frac{f_{\text{bw}}}{f_s}\right)$$ where $T_s = 1/f_s$.

> [!question]- MAF4. Reflected rotational inertia $J_{\text{ref}}$, damping $b_{\text{ref}}$, stiffness $K_{\text{ref}}$, and load torque $T_{\text{ref}}$ across gear ratio $N$ and efficiency $\eta$
> $$J_{\text{ref}} = \frac{J_L}{N^2}, \qquad b_{\text{ref}} = \frac{b_L}{N^2}, \qquad K_{\text{ref}} = \frac{K_L}{N^2}, \qquad T_{\text{ref}} = \frac{T_L}{\eta N}$$ where $N = \omega_m/\omega_L = z_2/z_1 > 1$ for speed reduction and $\eta \in (0, 1]$.

> [!question]- MAF5. Geared motor-shaft equation of motion $T_m$, optimal pure-inertia gear ratio $N_{\text{opt}}$, and inertia mismatch ratio $R_J$
> $$T_m = \left(J_m + J_g + \frac{J_L}{N^2}\right)\alpha_m + \left(b_m + \frac{b_L}{N^2}\right)\omega_m + \frac{T_L}{\eta N}, \qquad N_{\text{opt}} = \sqrt{\frac{J_L}{J_m}}, \qquad R_J = \frac{J_{\text{ref}}}{J_m}$$ with $\alpha_m = N\alpha_L$.

> [!question]- MAF6. Lead-screw / ball-screw reflected linear inertia $J_{\text{ref,lin}}$, forward driving torque $T_{\text{screw}}$, and static back-driving torque $T_{\text{back}}$
> $$J_{\text{ref,lin}} = \frac{m}{N^2}\left(\frac{l}{2\pi}\right)^2, \qquad T_{\text{screw}} = \frac{F_a\,l}{2\pi\,\eta_s}, \qquad T_{\text{back}} = \frac{F_g\,l\,\eta_{\text{back}}}{2\pi}$$ with lead $l = n_{\text{starts}} p$ in m/rev, $m$ in kg, and $F_a, F_g$ in N.

> [!question]- MAF7. Toothed timing-belt and rack-and-pinion pitch circumference $C$, reflected linear inertia $J_{\text{ref,lin}}$, and required motor torque $T_m$
> $$C = 2\pi r_p = z_p p_b, \qquad J_{\text{ref,lin}} = \frac{m\,r_p^2}{N^2}, \qquad T_m = \frac{F_a\,r_p}{\eta N}$$ with pitch radius $r_p$ in m, carriage mass $m$ in kg, and net linear force $F_a$ in N.

> [!question]- MAF8. Linear positioning resolution $\Delta x$ for a screw drive and for a timing-belt or rack-and-pinion drive
> $$\Delta x_{\text{screw}} = \frac{l}{N \cdot N_{\text{steps}}}, \qquad \Delta x_{\text{belt/rack}} = \frac{2\pi r_p}{N \cdot N_{\text{steps}}} = \frac{z_p p_b}{N \cdot N_{\text{steps}}}$$ where $N_{\text{steps}}$ is steps or $4\times$ quadrature counts per motor revolution.

> [!question]- MAF9. Two-mass compliant drive anti-resonance frequency $f_{\text{ar}}$, resonance frequency $f_r$, and elastic shaft windup $\Delta\theta_{\text{windup}}$
> $$f_{\text{ar}} = \frac{1}{2\pi}\sqrt{\frac{K_t}{J_L}}, \qquad f_r = \frac{1}{2\pi}\sqrt{K_t\left(\frac{1}{J_m} + \frac{1}{J_L}\right)} = f_{\text{ar}}\sqrt{1 + \frac{J_L}{J_m}}, \qquad \Delta\theta_{\text{windup}} = \frac{T}{K_t} = \frac{T L}{G J_p}$$

> [!question]- MAF10. Stribeck nonlinear friction model $F_f(v)$ for nonzero velocity $v$
> $$F_f(v) = \operatorname{sgn}(v)\left[F_c + (F_s - F_c)\,e^{-(v/v_s)^2}\right] + b\,v$$ with stiction $F_s$, Coulomb friction $F_c$, Stribeck velocity $v_s$, and viscous coefficient $b$.

> [!question]- MAF11. Resistive loading voltage $V_{\text{meas}}$, loading error, optocoupler LED resistor $R_{\text{LED}}$, and inductive flyback voltage $v_L$
> $$V_{\text{meas}} = V_s\left(\frac{R_{\text{in}}}{R_{\text{out}} + R_{\text{in}}}\right), \qquad \text{Error (\%)} = -\frac{R_{\text{out}}}{R_{\text{out}} + R_{\text{in}}}\times 100\%, \qquad R_{\text{LED}} = \frac{V_{\text{GPIO}} - V_f}{I_f}, \qquad v_L = L\frac{di}{dt}$$

> [!question]- MAF12. Total CPU utilization $U$ and Liu-Layland Rate-Monotonic (RM) sufficient schedulability bound $U_{\text{RM}}(n)$
> $$U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le U_{\text{RM}}(n) = n\left(2^{1/n} - 1\right)$$ with $C_i$ (WCET) and $T_i$ (period) in the same time unit ($U_{\text{RM}}(2) = 0.828$, $U_{\text{RM}}(3) = 0.780$, $U_{\text{RM}}(\infty) \to \ln 2 \approx 0.693$).


## Problems with fresh numbers

### MAP1

A motorized linear stage with a 60 mm stroke uses a linear potentiometer outputting 0 V at $x = 0$ and 1.200 V at full stroke. A non-inverting op-amp ($R_1 = 20\text{ k}\Omega$, $R_f = 30\text{ k}\Omega$) scales the signal to match a 14-bit unipolar ADC with $V_{\text{ref}} = 3.0\text{ V}$. The controller drives a 24 V DC motor through an H-bridge at PWM duty cycle $D = 55.0\%$.

> [!question]- Part 1. Find the ADC voltage resolution (mV/LSB) and equivalent linear position resolution ($\mu\text{m/LSB}$).
> **Hint**
>
> $\Delta V_{\text{ADC}} = V_{\text{ref}}/2^n$ and $\Delta x_{\text{ADC}} = x_{\max}/2^n$.
>
> **Work**
>
> $2^{ 14 } = 16,384$; $\Delta V_{\text{ADC}} = 3.0/16,384 = 0.183\text{ mV/LSB}$; $\Delta x_{\text{ADC}} = (60\text{ mm})/16,384 = 3.66\ \mu\text{m/LSB}$.
>
> **Answer:** $dV_ADC = 0.1831$ mV/LSB; $dx_ADC = 3.662$ um/LSB

> [!question]- Part 2. When the ADC reads count 3,277, find the stage position $x$ (mm) and raw sensor voltage $V_{\text{sens}}$ (V).
> **Hint**
>
> $x = (\text{count}/2^n)\,x_{\max}$ and $V_{\text{sens}} = V_{\text{ADC}}/G$ with $G = 1 + R_f/R_1$.
>
> **Work**
>
> $G = 1 + 30/20 = 2.500$; $x = (3,277/16,384)(60) = 12.00\text{ mm}$; $V_{\text{ADC}} = (3,277/16,384)(3.0) = 0.6000\text{ V}$; $V_{\text{sens}} = 0.6000/2.500 = 0.2400\text{ V}$.
>
> **Answer:** $x = 12.00$ mm; $V_sens = 0.2400$ V

> [!question]- Part 3. Find the average PWM motor voltage $V_{\text{avg}}$ (V).
> **Hint**
>
> $V_{\text{avg}} = D\,V_{\text{supply}}$.
>
> **Work**
>
> $V_{\text{avg}} = (55.0/100)(24) = 13.20\text{ V}$.
>
> **Answer:** $V_avg = 13.20$ V

### MAP2

A servo axis has an equivalent rotational inertia $J_{\text{eq}} = 0.0010\text{ kg}\cdot\text{m}^2$ and overall drive-train torsional stiffness $K_t = 320\text{ N}\cdot\text{m/rad}$.

> [!question]- Part 1. Find the undamped torsional natural frequency $f_n$ (Hz) and the conservative maximum position-loop bandwidth $f_{\text{bw,max}}$ (Hz) using the $f_n/5$ rule.
> **Hint**
>
> $f_n = \frac{1}{2\pi}\sqrt{K_t/J_{\text{eq}}}$ and $f_{\text{bw,max}} = f_n/5$.
>
> **Work**
>
> $\omega_n = \sqrt{ 320/0.0010 } = 565.69\text{ rad/s}$; $f_n = 565.69/(2\pi) = 90.03\text{ Hz}$; $f_{\text{bw,max}} = 90.03/5 = 18.01\text{ Hz}$.
>
> **Answer:** $f_n = 90.03$ Hz; $f_bw,max = 18.01$ Hz

> [!question]- Part 2. Find the recommended digital sampling rate bounds at $10\times$ ($f_{s,\min}$) and $20\times$ ($f_{s,\text{rec}}$) in Hz.
> **Hint**
>
> $f_{s,\min} = 10\,f_{\text{bw,max}}$ and $f_{s,\text{rec}} = 20\,f_{\text{bw,max}}$.
>
> **Work**
>
> $f_{s,\min} = 10(18.01) = 180.1\text{ Hz}$; $f_{s,\text{rec}} = 20(18.01) = 360.1\text{ Hz}$.
>
> **Answer:** $f_s,min = 180.1$ Hz; $f_s,rec = 360.1$ Hz

> [!question]- Part 3. Compute the zero-order hold (ZOH) phase lag $\Delta\phi_{\text{ZOH}}$ (deg, include minus sign) at $f_{\text{bw,max}}$ for $f_s = 500\text{ Hz}$ and for $f_s = 80\text{ Hz}$.
> **Hint**
>
> $\Delta\phi_{\text{ZOH}} = -180^\circ(f_{\text{bw}}/f_s)$.
>
> **Work**
>
> At 500 Hz: $\Delta\phi = -180(18.01/500) = -6.48^\circ$; at 80 Hz: $\Delta\phi = -180(18.01/80) = -40.51^\circ$.
>
> **Answer:** $dphi_1 = -6.482$ deg; $dphi_2 = -40.51$ deg

### MAP3

A rotary indexing table ($J_L = 0.140\text{ kg}\cdot\text{m}^2$) faces a constant drag torque $T_L = 24\text{ N}\cdot\text{m}$ and must accelerate at $\alpha_L = 10\text{ rad/s}^2$. It is driven by a servomotor ($J_m = 0.0005\text{ kg}\cdot\text{m}^2$) through a $10:1$ planetary gearhead ($\eta = 85\%$, input-referred inertia $J_g = 0.00010\text{ kg}\cdot\text{m}^2$). Neglect viscous damping.

> [!question]- Part 1. Find the reflected load inertia $J_{\text{ref}}$ and total motor-shaft inertia $J_{\text{tot}}$ in $\text{kg}\cdot\text{m}^2$.
> **Hint**
>
> $J_{\text{ref}} = J_L/N^2$ and $J_{\text{tot}} = J_m + J_g + J_{\text{ref}}$.
>
> **Work**
>
> $J_{\text{ref}} = 0.140/10^2 = 0.00140\text{ kg}\cdot\text{m}^2$; $J_{\text{tot}} = 0.0005 + 0.00010 + 0.00140 = 0.00200\text{ kg}\cdot\text{m}^2$.
>
> **Answer:** $J_ref = 0.001400$ kg*m^2; $J_tot = 0.002000$ kg*m^2

> [!question]- Part 2. Find the inertia mismatch ratio $R_J = J_{\text{ref}}/J_m$ and the theoretical pure-inertia optimal gear ratio $N_{\text{opt}}$.
> **Hint**
>
> $R_J = J_{\text{ref}}/J_m$ and $N_{\text{opt}} = \sqrt{J_L/J_m}$.
>
> **Work**
>
> $R_J = 0.00140/0.0005 = 2.80$; $N_{\text{opt}} = \sqrt{ 0.140/0.0005 } = 16.73$.
>
> **Answer:** $R_J = 2.800$; $N_opt = 16.73$

> [!question]- Part 3. Find the required peak motor torque $T_m$ ($\text{N}\cdot\text{m}$).
> **Hint**
>
> $\alpha_m = N\alpha_L$ and $T_m = J_{\text{tot}}\alpha_m + T_L/(\eta N)$.
>
> **Work**
>
> $\alpha_m = (10)(10) = 100.0\text{ rad/s}^2$; $T_{\text{accel}} = (0.00200)(100.0) = 0.2000\text{ N}\cdot\text{m}$; $T_{\text{load,ref}} = 24/(0.85\times10) = 2.824\text{ N}\cdot\text{m}$; $T_m = 3.024\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_m = 3.024$ N*m

### MAP4

A direct-coupled ($N = 1$) vertical CNC Z-axis uses a ball screw with lead $l = 4\text{ mm}$, efficiency $\eta_s = \eta_{\text{back}} = 90\%$, and screw inertia $J_s = 0.00010\text{ kg}\cdot\text{m}^2$. The stepper motor ($J_m = 0.00025\text{ kg}\cdot\text{m}^2$) runs at 800 steps/rev. The moving head ($m = 35\text{ kg}$) accelerates upward at $a = 2.5\text{ m/s}^2$ against a downward process force $F_{\text{ext}} = 110\text{ N}$. Use $g = 9.81\text{ m/s}^2$ and neglect guideway friction.

> [!question]- Part 1. Find the linear positioning resolution $\Delta x$ ($\mu\text{m/step}$) and the reflected linear mass inertia $J_{\text{ref,lin}}$ in $10^{-5}\text{ kg}\cdot\text{m}^2$.
> **Hint**
>
> $\Delta x = l/N_{\text{steps}}$ and $J_{\text{ref,lin}} = m(l/2\pi)^2$.
>
> **Work**
>
> $\Delta x = 4\text{ mm}/800 = 5.00\ \mu\text{m/step}$; $J_{\text{ref,lin}} = (35)(0.0040/(2\pi))^2 = 1.42 \times 10^{-5}\text{ kg}\cdot\text{m}^2$.
>
> **Answer:** $dx = 5.000$ um/step; $J_ref,lin = 1.418$ 10^-5 kg*m^2

> [!question]- Part 2. Find the peak motor torque $T_{m,\text{peak}}$ ($\text{N}\cdot\text{m}$) for upward acceleration (route $ma$ through $\eta_s$; do not double-count).
> **Hint**
>
> $\alpha_m = (2\pi/l)a$, $T_{m,\text{peak}} = (mg + F_{\text{ext}} + ma)\,l/(2\pi\eta_s) + (J_m + J_s)\alpha_m$.
>
> **Work**
>
> $\alpha_m = (2\pi/0.0040)(2.5) = 3,927.0\text{ rad/s}^2$; $T_{\text{static}} = 0.3207$, $T_{\text{lin,accel}} = 0.0619$, $T_{\text{rot,accel}} = 1.3744$; $T_{m,\text{peak}} = 1.757\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_m,peak = 1.757$ N*m

> [!question]- Part 3. Find the minimum static holding brake torque $T_{\text{back}}$ ($\text{N}\cdot\text{m}$) required to prevent back-driving on power loss.
> **Hint**
>
> $T_{\text{back}} = (mg)\,l\,\eta_{\text{back}}/(2\pi)$.
>
> **Work**
>
> $T_{\text{back}} = (35\times 9.81)(0.0040)(0.90)/(2\pi) = 0.197\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_back = 0.1967$ N*m

### MAP5

A horizontal packaging gantry drives a 6 kg carriage with a toothed timing belt on a 20-tooth pulley ($p_b = 5\text{ mm}$) through a $5:1$ gearbox ($\eta = 95\%$). The motor shaft carries a 1000 PPR quadrature encoder ($4\times$ decoding). Guide friction is $F_f = 40\text{ N}$, peak acceleration is $a = 3.5\text{ m/s}^2$, and cruise speed is $v = 1.0\text{ m/s}$. Neglect pulley and motor rotor inertia.

> [!question]- Part 1. Find the pulley pitch radius $r_p$ (mm) and linear resolution $\Delta x$ ($\mu\text{m/count}$).
> **Hint**
>
> $C = z_p p_b$, $r_p = C/(2\pi)$, and $\Delta x = C/(N \cdot 4\,\text{PPR})$.
>
> **Work**
>
> $C = (20)(5) = 100.0\text{ mm}$; $r_p = 100.0/(2\pi) = 15.92\text{ mm}$; $N_{\text{counts}} = 4(1000) = 4,000$; $\Delta x = 100.0/(5\times4,000) = 5.00\ \mu\text{m/count}$.
>
> **Answer:** $r_p = 15.92$ mm; $dx = 5.000$ um/count

> [!question]- Part 2. Find the reflected carriage inertia at the motor shaft $J_{\text{ref,motor}}$ in $10^{-4}\text{ kg}\cdot\text{m}^2$ and the motor speed $n_m$ (rpm) at cruise.
> **Hint**
>
> $J_{\text{ref,motor}} = m r_p^2 / N^2$ and $n_m = (N v / r_p) \cdot 60/(2\pi)$.
>
> **Work**
>
> $J_{\text{ref,motor}} = (6)(0.01592)^2/5^2 = 0.608 \times 10^{-4}\text{ kg}\cdot\text{m}^2$; $\omega_m = 5(1.0/0.01592) = 314.16\text{ rad/s} \implies n_m = 3,000.0\text{ rpm}$.
>
> **Answer:** $J_ref,motor = 0.6079$ 10^-4 kg*m^2; $n_m = 3,000.0$ rpm

> [!question]- Part 3. Find the required motor torque $T_m$ ($\text{N}\cdot\text{m}$) during peak acceleration.
> **Hint**
>
> $F_{\text{belt}} = ma + F_f$ and $T_m = F_{\text{belt}} r_p / (\eta N)$.
>
> **Work**
>
> $F_{\text{belt}} = (6)(3.5) + 40 = 61.0\text{ N}$; $T_{\text{pulley}} = (61.0)(0.01592) = 0.971\text{ N}\cdot\text{m}$; $T_m = 0.971/(95/100 \times 5) = 0.204\text{ N}\cdot\text{m}$.
>
> **Answer:** $T_m = 0.2044$ N*m

### MAP6

A direct-drive servo axis ($N = 1$) connects a motor ($J_m = 0.0012\text{ kg}\cdot\text{m}^2$) to a load ($J_L = 0.0036\text{ kg}\cdot\text{m}^2$) through a flexible coupling of combined torsional stiffness $K_t = 440\text{ N}\cdot\text{m/rad}$. Peak shaft torque is $T = 10.0\text{ N}\cdot\text{m}$. Separately, a planetary gearhead rated at 5 arcmin output backlash drives a 10 mm-lead ball screw.

> [!question]- Part 1. Find the two-mass anti-resonance frequency $f_{\text{ar}}$ (Hz) and resonance frequency $f_r$ (Hz).
> **Hint**
>
> $f_{\text{ar}} = \frac{1}{2\pi}\sqrt{K_t/J_L}$ and $f_r = \frac{1}{2\pi}\sqrt{K_t(1/J_m + 1/J_L)}$.
>
> **Work**
>
> $\omega_{\text{ar}} = \sqrt{ 440/0.0036 } = 349.60\text{ rad/s} \implies f_{\text{ar}} = 55.64\text{ Hz}$; $\omega_r = \sqrt{ 440(1/0.0012 + 1/0.0036) } = 699.21\text{ rad/s} \implies f_r = 111.28\text{ Hz}$.
>
> **Answer:** $f_ar = 55.64$ Hz; $f_r = 111.28$ Hz

> [!question]- Part 2. Find the elastic shaft windup angle $\Delta\theta_{\text{windup}}$ (deg) under peak torque $T = 10.0\text{ N}\cdot\text{m}$.
> **Hint**
>
> $\Delta\theta = (T/K_t)\cdot(180^\circ/\pi)$.
>
> **Work**
>
> $\Delta\theta = (10.0/440) = 0.0227\text{ rad} = 1.302^\circ$.
>
> **Answer:** $dtheta_windup = 1.302$ deg

> [!question]- Part 3. Find the linear lost motion $\Delta x_{\text{backlash}}$ ($\mu\text{m}$) at the table on each direction reversal.
> **Hint**
>
> $\beta = \text{arcmin}/60$ (deg) and $\Delta x_{\text{backlash}} = (\beta/360^\circ)\,l$.
>
> **Work**
>
> $\beta = 5/60 = 0.0833^\circ$; $\Delta x_{\text{backlash}} = (0.0833/360)(10\text{ mm}) = 2.31\ \mu\text{m}$.
>
> **Answer:** $dx_backlash = 2.315$ um

### MAP7

(a) A sensor amplifier with $V_s = 4.50\text{ V}$ and $R_{\text{out}} = 15\text{ k}\Omega$ connects directly to an ADC input with $R_{\text{in}} = 60\text{ k}\Omega$. (b) A $5.0\text{ V}$ MCU GPIO drives an optocoupler IR LED ($V_f = 1.2\text{ V}$) at $I_f = 15\text{ mA}$. (c) On the isolated $12\text{ V}$ side, a low-side MOSFET switches a solenoid coil of resistance $R_{\text{coil}} = 20\ \Omega$.

> [!question]- Part 1. Find the direct measured ADC voltage $V_{\text{meas}}$ (V) and percentage loading error (\%, include minus sign).
> **Hint**
>
> $V_{\text{meas}} = V_s R_{\text{in}}/(R_{\text{out}} + R_{\text{in}})$ and $\text{Error} = ((V_{\text{meas}} - V_s)/V_s)\times 100\%$.
>
> **Work**
>
> $V_{\text{meas}} = (4.50)(60/(15 + 60)) = 3.600\text{ V}$; $\text{Error} = ((3.600 - 4.50)/4.50)\times 100\% = -20.00\%$.
>
> **Answer:** $V_meas = 3.600$ V; $Loading_err = -20.00$ %

> [!question]- Part 2. Find the required optocoupler LED current-limiting resistor $R_{\text{LED}}$ ($\Omega$).
> **Hint**
>
> $R_{\text{LED}} = (V_{\text{GPIO}} - V_f)/I_f$ with $I_f$ in amperes.
>
> **Work**
>
> $R_{\text{LED}} = (5.0 - 1.2)/(15/1000) = 253.3\ \Omega$.
>
> **Answer:** $R_LED = 253.3$ Ohm

> [!question]- Part 3. Find the steady-state solenoid coil current $I_{\text{coil}}$ (A) and steady-state coil power $P_{\text{coil}}$ (W).
> **Hint**
>
> $I_{\text{coil}} = V_{\text{bus}}/R_{\text{coil}}$ and $P_{\text{coil}} = V_{\text{bus}} I_{\text{coil}}$.
>
> **Work**
>
> $I_{\text{coil}} = 12/20 = 0.60\text{ A}$; $P_{\text{coil}} = (12)(0.60) = 7.2\text{ W}$.
>
> **Answer:** $I_coil = 0.6000$ A; $P_coil = 7.200$ W

### MAP8

An embedded motion controller runs three periodic tasks on a single MCU under preemptive Rate-Monotonic scheduling: Task 1 (current loop) at $f_1 = 10\text{ kHz}$ with WCET $C_1 = 20\ \mu\text{s}$; Task 2 (position/velocity PID) at $f_2 = 2.0\text{ kHz}$ with $C_2 = 150\ \mu\text{s}$; and Task 3 (HMI telemetry) at $f_3 = 100\text{ Hz}$ with $C_3 = 1.2\text{ ms}$.

> [!question]- Part 1. Find the total CPU utilization $U$ (\%) and remaining idle CPU capacity (\%).
> **Hint**
>
> Convert each $C_i$ and $T_i = 1/f_i$ to the same time unit and sum $U = \sum (C_i/T_i)$.
>
> **Work**
>
> $U_1 = 20/100.0 = 20.00\%$, $U_2 = 150/500.0 = 30.00\%$, $U_3 = 1.2/10.0 = 12.00\%$; $U = 62.00\%$, idle $= 100 - 62.00 = 38.00\%$.
>
> **Answer:** $U = 62.00$ %; $Idle = 38.00$ %

> [!question]- Part 2. Find the margin relative to the 3-task Liu-Layland Rate-Monotonic bound, $U_{\text{RM}}(3) - U$ (\%, negative if $U$ exceeds $U_{\text{RM}}(3)$).
> **Hint**
>
> $U_{\text{RM}}(3) = 3(2^{1/3} - 1) \times 100\% = 77.98\%$.
>
> **Work**
>
> $U_{\text{RM}}(3) = 3(2^{1/3} - 1) \times 100\% = 77.98\%$; $\text{Margin} = 77.98 - 62.00 = 15.98\%$.
>
> **Answer:** $RM_margin = 15.98$ %


## Terms

> [!question]- MAT1. Mechatronic system and V-model co-design
> A unified engineering system where mechanical structures, sensors, signal conditioning, power drives, actuators, and embedded software are co-designed concurrently along a V-model (top-down system specification on the left leg; bottom-up component and hardware-in-the-loop verification on the right leg).

> [!question]- MAT2. Canonical 8-stage closed-loop mechatronic signal chain
> 1. Sensor/transducer, 2. Signal conditioning, 3. ADC or hardware counter, 4. Digital controller (MCU/DSP/PLC), 5. DAC or PWM generator, 6. Power drive (amplifier/H-bridge), 7. Actuator, and 8. Mechanical transmission and load feeding back to Stage 1.

> [!question]- MAT3. Open-loop vs. closed-loop control and feedforward
> Open-loop sends predetermined commands with no feedback and cannot reject disturbances; closed-loop measures actual output to correct $e[k] = r[k] - y[k]$. Feedforward supplies expected acceleration torque immediately while feedback trims residual error.

> [!question]- MAT4. Reflected inertia ($J_{\text{ref}}$) and inertia mismatch ratio ($R_J$)
> Reflected inertia $J_{\text{ref}} = J_L/N^2$ is the effective downstream load inertia felt at the motor shaft through ratio $N$. The mismatch ratio $R_J = J_{\text{ref}}/J_m$ targets $\le 3:1$ to $5:1$ for high-dynamic servos (up to roughly $10:1$ for general industrial drives).

> [!question]- MAT5. Screw pitch ($p$) vs. screw lead ($l$)
> Pitch $p$ is the axial distance between adjacent thread crests, whereas lead $l$ is the axial distance the nut advances in one full screw revolution ($l = n_{\text{starts}}\,p$, so $l = p$ only on single-start screws).

> [!question]- MAT6. Self-locking vs. back-driving screws
> A screw self-locks when lead angle $\lambda < \phi_f$ (efficiency $\eta_s < 50\%$). Sliding Acme screws ($20\%$ to $45\%$) usually self-lock; rolling ball screws ($85\%$ to $95\%$) always back-drive and require a power-off holding brake on vertical axes.

> [!question]- MAT7. Backlash (lost motion) and limit-cycle hunting
> Backlash is the clearance deadband $2b$ (quoted in arcminutes, $1\text{ arcmin} = 1/60^\circ$) traversed on reversal before the opposite flank engages. Limit-cycle hunting is sustained oscillation when a load-side encoder with integral control winds up across the deadband and repeatedly slams and overshoots.

> [!question]- MAT8. Two-mass anti-resonance ($f_{\text{ar}}$) vs. resonance ($f_r$)
> Anti-resonance $f_{\text{ar}}$ is the frequency where load oscillation cancels motor motion (a sharp notch in motor-velocity response); resonance $f_r > f_{\text{ar}}$ is the frequency where motor and load oscillate $180^\circ$ out of phase across the compliant shaft.

> [!question]- MAT9. Stribeck friction and stick-slip motion
> Stribeck friction is the low-speed dip from static stiction $F_s$ down to kinetic Coulomb friction $F_c$ as lubricant films form, creating negative damping ($dF_f/dv < 0$) that causes jerky stick-slip lurching at slow feed rates.

> [!question]- MAT10. Sinking (NPN) vs. sourcing (PNP) industrial digital I/O
> A sourcing (PNP) sensor switches $+24\text{ V}$ into a sinking PLC input, whereas a sinking (NPN) sensor switches $0\text{ V}$ GND to pull current out of a sourcing PLC input. Sourcing devices must always pair with sinking inputs.

> [!question]- MAT11. Galvanic isolation (optocoupler) and star grounding
> Galvanic isolation uses an optical barrier (IR LED and phototransistor) with no copper path to break ground loops and block $2.5$ to $5\text{ kV}$ transients. Star grounding routes clean logic ground and dirty power ground separately to a single common tie point at the supply.

> [!question]- MAT12. Hard vs. soft real-time tasks, jitter, watchdog timer (WDT), and Safe Torque Off (STO)
> Missing a hard real-time deadline (current loop) causes instability or damage, whereas missing a soft deadline (HMI) only lags the display. Jitter is cycle-to-cycle timing variation; a WDT resets a hung CPU; STO cuts motor power in hardware independently of software.


## Theory check

> [!question]- MAC1. Why must closed-loop position bandwidth stay well below the lowest mechanical natural frequency ($f_{\text{bw}} \le f_n/5$)?
> Near $f_n$, structural compliance introduces a sharp $180^\circ$ phase lag between motor and load, turning negative feedback into positive feedback and causing violent oscillation that software tuning alone cannot fix without notch filtering.

> [!question]- MAC2. Why is sampling at the Nyquist rate ($2 f_{\text{bw}}$) unacceptable for a closed-loop digital controller?
> Nyquist prevents aliasing for signal logging, but a zero-order hold (ZOH) adds $T_s/2$ transport delay, producing $-90^\circ$ of phase lag at $f_s = 2 f_{\text{bw}}$ and destroying phase margin. Control loops require $f_s \ge 10 f_{\text{bw}}$ to $20 f_{\text{bw}}$ ($-18^\circ$ to $-9^\circ$ ZOH lag).

> [!question]- MAC3. Why does reflected inertia scale as $1/N^2$ while reflected load torque scales as $1/(\eta N)$, and what happens at $N = N_{\text{opt}}$?
> Kinetic energy scales with speed squared ($\frac{1}{2}J_L(\omega_m/N)^2$), giving $1/N^2$, while power balance ($\eta T_{\text{ref}}\omega_m = T_L\omega_L$) scales linearly with $1/(\eta N)$. At $N_{\text{opt}} = \sqrt{J_L/J_m}$, $J_{\text{ref}} = J_m$ ($1:1$ match) and half the motor torque accelerates the rotor while half accelerates the load.

> [!question]- MAC4. Why do vertical ball-screw axes require a spring-applied power-off holding brake, and why does $\eta$ move to the numerator in $T_{\text{back}}$?
> Ball screws have $85\%$ to $95\%$ efficiency (well above the $50\%$ self-locking threshold), so gravity back-drives them when power is lost. In back-driving, thread friction resists motion instead of opposing motor drive, so $T_{\text{back}} = F_g l \eta_{\text{back}}/(2\pi)$.

> [!question]- MAC5. How does encoder placement (motor-side vs. load-side) affect a geared axis with mechanical backlash?
> A motor-side encoder (semi-closed loop) stays stable because backlash sits outside the loop, but the workpiece suffers full lost motion on every reversal. A load-side encoder (full closed loop) sees the deadband and can trigger limit-cycle hunting under integral action.

> [!question]- MAC6. Why should an analog sensor interface satisfy $R_{\text{in}} \gg R_{\text{out}}$ instead of the maximum power transfer condition $R_{\text{in}} = R_{\text{out}}$?
> Setting $R_{\text{in}} = R_{\text{out}}$ drops half the sensor voltage ($-50\%$ loading error). Instrumentation interfaces maximize voltage transfer: $R_{\text{in}} \ge 99 R_{\text{out}}$ keeps error below $1\%$, and an op-amp voltage follower ($R_{\text{in}} > 10\text{ M}\Omega$) eliminates loading.

> [!question]- MAC7. Why are both an anti-parallel flyback diode and a hardwired E-stop mandatory on industrial actuator circuits?
> Interrupting an inductive coil without a flyback diode creates a huge $L\,di/dt$ spike that destroys the MOSFET via avalanche breakdown (the diode clamps it to $V_{\text{bus}} + 0.7\text{ V}$). A software-only E-stop fails if the CPU hangs, violating ISO 13849 / IEC 62061.

> [!question]- MAC8. Under Rate-Monotonic scheduling, what does it mean when $U_{\text{RM}}(n) < U \le 1.0$ versus $U > 1.0$?
> Because the Liu-Layland bound $U_{\text{RM}}(n) = n(2^{1/n} - 1)$ is sufficient but not necessary, a task set with $U_{\text{RM}}(n) < U \le 1.0$ may still be schedulable and requires exact response-time analysis; $U > 1.0$ is strictly unschedulable on a single CPU.
