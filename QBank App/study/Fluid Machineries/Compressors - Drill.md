---
type: drill-set
generated: drill_to_md
drill: fmach-compressors
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Compressors"
companion: "[[Compressors - Reviewer]]"
tags:
  - drill
---
# Compressors - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Compressors - Reviewer]].

## Formulas from memory

> [!question]- CMPF1. Reversible steady-flow compression power $W$ for polytropic, isentropic, and isothermal paths (with $r = p_2/p_1$)
> Polytropic: $$W_{\text{poly}} = \frac{n\,p_1\dot{V}_1}{n-1}\left[r^{(n-1)/n} - 1\right]$$ Isentropic: same with $n = k$. Isothermal: $$W_{\text{iso}} = p_1\dot{V}_1\ln r = \dot{m}RT_1\ln r$$ With $p_1$ in kPa and intake volume flow $\dot{V}_1$ in $\text{m}^3/\text{s}$, $W$ is in kW.

> [!question]- CMPF2. Polytropic discharge temperature $T_2$, exponent relation from measured temperatures, and heat removed $q_{\text{out}}$ per unit mass
> $$T_2 = T_1\,r^{(n-1)/n}, \qquad \frac{n-1}{n} = \frac{\ln(T_2/T_1)}{\ln r}, \qquad q_{\text{out}} = c_v\frac{k-n}{n-1}(T_2 - T_1) = w\frac{k-n}{n(k-1)}$$

> [!question]- CMPF3. Isothermal efficiency $\eta_{\text{iso}}$, adiabatic (isentropic) efficiency $\eta_s$, and polytropic (small-stage) efficiency $\eta_p$
> $$\eta_{\text{iso}} = \frac{W_{\text{iso}}}{W_{\text{actual}}}, \qquad \eta_s = \frac{W_{\text{isen}}}{W_{\text{actual}}} = \frac{T_{2s}-T_1}{T_2-T_1}, \qquad \eta_p = \frac{(k-1)/k}{(n-1)/n}$$ Link: $$\eta_s = \frac{r^{(k-1)/k}-1}{r^{(k-1)/(k\eta_p)}-1}$$

> [!question]- CMPF4. Piston displacement $V_D$ (single-acting and double-acting) and mean piston speed $v_p$
> Single-acting: $$V_D = \frac{\pi}{4}D^2 L N$$ Double-acting (rod neglected): multiply by $2$ (with rod diameter $d$, return face area is $\frac{\pi}{4}(D^2 - d^2)$). Mean piston speed: $$v_p = 2LN$$

> [!question]- CMPF5. Clearance $c$, clearance volumetric efficiency $\eta_v$, and theoretical maximum single-stage pressure ratio $r_{\max}$
> $$c = \frac{V_c}{V_D}, \qquad \eta_v = 1 + c - c\left(\frac{p_2}{p_1}\right)^{1/n}, \qquad r_{\max} = \left(\frac{1+c}{c}\right)^n$$ where $\eta_v = 0$ at $r = r_{\max}$.

> [!question]- CMPF6. Intake capacity $\dot{V}_1'$, free air delivered (FAD) $\dot{V}_F$, and mean effective pressure $p_m$
> $$\dot{V}_1' = \eta_v V_D, \qquad \dot{V}_F = \dot{V}_1'\frac{p_1 T_F}{p_F T_1}, \qquad p_m = \frac{W}{\dot{V}_D}$$ with absolute pressures and temperatures ($W$ in kW and $\dot{V}_D$ in $\text{m}^3/\text{s}$ give $p_m$ in kPa).

> [!question]- CMPF7. Optimum intermediate pressures for two-stage, three-stage, and $s$-stage compression with perfect intercooling
> Two stages: $$p_x = \sqrt{p_1 p_2}$$ Three stages: $$p_x = \sqrt[3]{p_1^2 p_f}, \qquad p_y = \sqrt[3]{p_1 p_f^2}$$ General $s$ stages: equal stage pressure ratio $$r_s = \left(\frac{p_f}{p_1}\right)^{1/s}$$ using absolute pressures.

> [!question]- CMPF8. Minimum total power for $s$-stage compression, intercooler heat $Q$, and optimum $p_x$ with imperfect intercooling ($T_b = \phi T_1$)
> $$W_{\min} = \frac{s\,n\,p_1\dot{V}_1}{n-1}\left[r_s^{(n-1)/n} - 1\right], \qquad Q = \dot{m}c_p(T_x - T_1) \text{ per intercooler}$$ Imperfect intercooling (two stages): $$p_x = \sqrt{p_1 p_2}\,\left(\frac{T_b}{T_1}\right)^{1/(2a)}, \quad a = \frac{n-1}{n}$$

> [!question]- CMPF9. Euler compressor work $w$, centrifugal exit tangential velocity $C_{\theta 2}$ with slip, and Wiesner slip factor $\sigma$
> $$w = U_2 C_{\theta 2} - U_1 C_{\theta 1}$$ With axial entry ($C_{\theta 1} = 0$): $$C_{\theta 2} = \sigma U_2 - C_{r2}\tan\beta_2', \qquad \sigma = 1 - \frac{\sqrt{\cos\beta_2'}}{Z^{0.7}}$$ where $\beta_2'$ is measured from the radial direction and $Z$ is the blade count.

> [!question]- CMPF10. Stage total-pressure ratio $p_{03}/p_{01}$ of a dynamic (centrifugal or axial) compressor stage
> $$\frac{p_{03}}{p_{01}} = \left[1 + \frac{\eta_s\,w}{c_p T_{01}}\right]^{k/(k-1)} = \left[1 + \frac{\eta_s\,\Delta T_0}{T_{01}}\right]^{k/(k-1)}$$

> [!question]- CMPF11. Axial compressor stage temperature rise $\Delta T_0$ and degree of reaction $R$ (constant axial velocity $C_a$)
> $$\Delta T_0 = \frac{\lambda U C_a(\tan\beta_1 - \tan\beta_2)}{c_p}, \qquad R = \frac{h_2 - h_1}{h_3 - h_1} = \frac{C_a}{2U}(\tan\beta_1 + \tan\beta_2)$$ where $\lambda$ is the work-done factor and $\beta_1, \beta_2$ are measured from the axial direction.

> [!question]- CMPF12. Corrected mass flow $\dot{m}_{\text{corr}}$, corrected speed $N_{\text{corr}}$, and constant-speed surge margin $SM$
> $$\dot{m}_{\text{corr}} = \frac{\dot{m}\sqrt{\theta}}{\delta}, \qquad N_{\text{corr}} = \frac{N}{\sqrt{\theta}}, \qquad SM = \frac{\dot{m}_{\text{op}} - \dot{m}_{\text{surge}}}{\dot{m}_{\text{op}}}$$ with $\theta = T_{01}/288.15\text{ K}$ and $\delta = p_{01}/101.325\text{ kPa}$.

> [!question]- CMPF13. Built-in pressure ratio $r_i$ and actual adiabatic power $W$ of a screw compressor with built-in volume ratio $V_i$
> $$r_i = V_i^{\,k}, \qquad p_{\text{int}} = p_1 r_i, \qquad W = W_{\text{int}} + \frac{\dot{V}_1}{V_i}(p_d - p_{\text{int}})$$ where $W_{\text{int}}$ is the isentropic power from $p_1$ to $p_{\text{int}}$.


## Problems with fresh numbers

### CMPP1

Air at 110 kPa and 285 K is compressed to 660.0 kPa (pressure ratio $r = 6.0$) in a dynamic compressor with adiabatic efficiency $\eta_s = 0.88$. Take $c_p = 1.005$ kJ/(kg$\cdot$K) and $k = 1.4$.

> [!question]- Part 1. Find the actual work input per kilogram $w$ (in kJ/kg) and actual discharge temperature $T_2$ (in K).
> **Hint**
>
> $T_{2s} = T_1 r^{(k-1)/k}$, $w_s = c_p(T_{2s}-T_1)$, $w = w_s/\eta_s$, and $T_2 = T_1 + w/c_p$.
>
> **Work**
>
> $T_{2s} = 285(6.0)^{0.4/1.4} = 475.53\text{ K}$, $w_s = 1.005(475.53 - 285) = 191.48\text{ kJ/kg}$, $w = 191.48/0.88 = 217.59\text{ kJ/kg}$, $T_2 = 285 + 217.59/1.005 = 501.51\text{ K}$.
>
> **Answer:** $w = 217.59$ kJ/kg; $T_2 = 501.5$ K

> [!question]- Part 2. Find the equivalent polytropic exponent $n$ and polytropic efficiency $\eta_p$.
> **Hint**
>
> $(n-1)/n = \ln(T_2/T_1)/\ln r$, then $n = 1/(1 - a)$ and $\eta_p = [(k-1)/k]/a$.
>
> **Work**
>
> $a = \frac{\ln(501.51/285)}{\ln(6.0)} = 0.3154$, $n = \frac{1}{1 - 0.3154} = 1.461$, $\eta_p = \frac{0.2857}{0.3154} = 0.906$.
>
> **Answer:** $n = 1.461$; $eta_p = 0.9059$

### CMPP2

A single-acting reciprocating compressor running at 180 rpm has a bore of 310 mm, stroke of 260 mm, and 7% clearance. It takes in air at 97 kPa and 30 $^\circ$C and discharges at 360 kPa with $pV^{1.32} = C$ for both compression and re-expansion. Surrounding free air is at 100 kPa and 21.1 $^\circ$C.

> [!question]- Part 1. Find the piston displacement rate $V_D$ (in $\text{m}^3/\text{s}$) and clearance volumetric efficiency $\eta_v$ (as a decimal).
> **Hint**
>
> $V_D = \frac{\pi}{4}D^2 L(N/60)$ and $\eta_v = 1 + c - c(p_2/p_1)^{1/n}$.
>
> **Work**
>
> $V_D = \frac{\pi}{4}(0.310)^2(0.260)(180/60) = 0.05887\text{ m}^3/\text{s}$; $\eta_v = 1 + 0.07 - 0.07(360/97)^{1/1.32} = 0.8810$.
>
> **Answer:** $V_D = 0.05887$ m^3/s; $eta_v = 0.8810$

> [!question]- Part 2. Find the free air capacity $\dot{V}_F$ in $\text{m}^3/\text{s}$.
> **Hint**
>
> $\dot{V}_1' = \eta_v V_D$ and $\dot{V}_F = \dot{V}_1'(p_1/p_F)(T_F/T_1)$ with temperatures in kelvin.
>
> **Work**
>
> $\dot{V}_1' = (0.8810)(0.05887) = 0.05186\text{ m}^3/\text{s}$; $\dot{V}_F = 0.05186(97/100)(294.25/303.15) = 0.0488\text{ m}^3/\text{s}$.
>
> **Answer:** $V_F = 0.04883$ m^3/s

### CMPP3

A reciprocating compressor has a piston stroke of 320 mm and a clearance volume equal to 7% of the stroke volume. Compression starts at 0.98 bar and delivery occurs at 5.2 bar along $pV^{1.25} = C$.

> [!question]- Part 1. Find the distance $s$ (in mm) the piston moves from the start of compression before the discharge valve opens, and express it as a percentage of the stroke.
> **Hint**
>
> Work in cylinder lengths: $L_1 = L(1+c)$, $L_2 = L_1(p_1/p_2)^{1/n}$, $s = L_1 - L_2$, and $\%\text{stroke} = 100s/L$.
>
> **Work**
>
> $L_1 = 320(1 + 0.07) = 342.40\text{ mm}$, $L_2 = 342.40(0.98/5.2)^{1/1.25} = 90.10\text{ mm}$, $s = 342.40 - 90.10 = 252.30\text{ mm}$, $s/L = 78.84\%$.
>
> **Answer:** $s = 252.30$ mm; $s/L = 78.84$ %

### CMPP4

A double-acting reciprocating compressor compresses 75 L/s of dry air (at intake) from 1.00 atm through a pressure ratio of 4.0 ($k = 1.4$). The clearance is 8%, the overall efficiency (isentropic power over shaft power) is 76%, and the shaft runs at 200 rpm.

> [!question]- Part 1. Find the isentropic power $W_s$ and actual shaft power $W_{\text{shaft}}$ in kW.
> **Hint**
>
> $W_s = \frac{k}{k-1}p_1\dot{V}_1[r^{(k-1)/k}-1]$ with $p_1 = p_{1,\text{atm}}(101.325)\text{ kPa}$, then $W_{\text{shaft}} = W_s/\eta_o$.
>
> **Work**
>
> $W_s = \frac{1.4}{0.4}(101.325)(0.075)[4.0^{0.2857}-1] = 12.93\text{ kW}$; $W_{\text{shaft}} = 12.93/(76/100) = 17.01\text{ kW}$.
>
> **Answer:** $W_s = 12.93$ kW; $W_shaft = 17.01$ kW

> [!question]- Part 2. Find the displacement volume per working stroke $V_{\text{stroke}}$ in liters.
> **Hint**
>
> $\eta_v = 1 + c - c\,r^{1/k}$, $\dot{V}_D = \dot{V}_1/\eta_v$, and there are $2N$ working strokes per minute.
>
> **Work**
>
> $\eta_v = 0.8647$, $\dot{V}_D = 0.075/0.8647 = 0.0867\text{ m}^3/\text{s}$, $V_{\text{stroke}} = \frac{1000(0.0867)(60)}{2(200)} = 13.01\text{ L}$.
>
> **Answer:** $V_stroke = 13.01$ L

### CMPP5

A three-stage compressor draws 0.26 $\text{m}^3/\text{s}$ of air at 95 kPa and 310 K and delivers at 1100 kPa with $n = 1.25$ in all stages ($R = 0.287$ kJ/(kg$\cdot$K), $c_p = 1.005$ kJ/(kg$\cdot$K)). Stages are set for equal pressure ratios.

> [!question]- Part 1. Find the two optimum interstage pressures $p_x$ and $p_y$ in kPa.
> **Hint**
>
> $r_s = (p_f/p_1)^{1/3}$, $p_x = p_1 r_s$, and $p_y = p_1 r_s^2$.
>
> **Work**
>
> $r_s = (1100/95)^{1/3} = 2.2623$, $p_x = 95(2.2623) = 214.9\text{ kPa}$, $p_y = 95(2.2623)^2 = 486.2\text{ kPa}$.
>
> **Answer:** $p_x = 214.9$ kPa; $p_y = 486.2$ kPa

> [!question]- Part 2. With perfect intercooling to 310 K, find the minimum total power $W_3$ and total intercooler heat rejected $Q_{\text{ic}}$ (both intercoolers) in kW.
> **Hint**
>
> $W_3 = \frac{3n}{n-1}p_1\dot{V}_1[r_s^{(n-1)/n}-1]$, $T_x = T_1 r_s^{(n-1)/n}$, and $Q_{\text{ic}} = 2\dot{m}c_p(T_x - T_1)$.
>
> **Work**
>
> $\dot{m} = 0.2776\text{ kg/s}$, $W_3 = 65.71\text{ kW}$, $T_x = 365.0\text{ K}$, $Q_{\text{ic}} = 2(0.2776)(1.005)(365.0 - 310) = 30.68\text{ kW}$.
>
> **Answer:** $W_3 = 65.71$ kW; $Q_ic = 30.68$ kW

> [!question]- Part 3. If imperfect intercooling leaves air entering stages 2 and 3 at 320 K (instead of 310 K), find the extra power $\Delta W$ required in kW.
> **Hint**
>
> $W_{3,\text{imp}} = \frac{n}{n-1}\dot{m}R(T_1 + 2T_b)[r_s^{(n-1)/n}-1]$ and $\Delta W = W_{3,\text{imp}} - W_3$.
>
> **Work**
>
> $W_{3,\text{imp}} = 67.13\text{ kW}$, so $\Delta W = 67.13 - 65.71 = 1.41\text{ kW}$.
>
> **Answer:** $Delta W = 1.413$ kW

### CMPP6

A centrifugal compressor impeller with 26 backward-curved blades ($\beta_2' = 20^\circ$ from the radial direction) runs at tip speed $U_2 = 345$ m/s with exit radial velocity $C_{r2} = 105$ m/s and axial entry. Inlet total temperature is $T_{01} = 315$ K, stage isentropic efficiency is $\eta_s = 0.76$, $c_p = 1.005$ kJ/(kg$\cdot$K), and $k = 1.4$. Use the Wiesner slip factor.

> [!question]- Part 1. Find the Wiesner slip factor $\sigma$ and specific work input $w$ in kJ/kg.
> **Hint**
>
> $\sigma = 1 - \sqrt{\cos\beta_2'}/Z^{0.7}$, $C_{\theta 2} = \sigma U_2 - C_{r2}\tan\beta_2'$, and $w = U_2 C_{\theta 2}/1000$.
>
> **Work**
>
> $\sigma = 1 - \sqrt{\cos 20^\circ}/26^{0.7} = 0.901$, $C_{\theta 2} = 0.901(345) - 105\tan 20^\circ = 272.6\text{ m/s}$, $w = 345(272.6)/1000 = 94.05\text{ kJ/kg}$.
>
> **Answer:** $sigma = 0.9009$; $w = 94.05$ kJ/kg

> [!question]- Part 2. Find the exit total temperature $T_{03}$ (in K) and stage total-pressure ratio $p_{03}/p_{01}$.
> **Hint**
>
> $T_{03} = T_{01} + w/c_p$ and $p_{03}/p_{01} = [1 + \eta_s w/(c_p T_{01})]^{k/(k-1)}$.
>
> **Work**
>
> $T_{03} = 315 + 94.05/1.005 = 408.6\text{ K}$; $p_{03}/p_{01} = [1 + 0.76(94.05)/(1.005\times 315)]^{3.5} = 2.04$.
>
> **Answer:** $T_03 = 408.6$ K; $p_03/p_01 = 2.039$

### CMPP7

An axial compressor stage has 50% reaction, mean blade speed $U = 280$ m/s, constant axial velocity $C_a = 160$ m/s, and rotor inlet relative angle $\beta_1 = 46^\circ$ (from axial). The work-done factor is $\lambda = 0.88$, stage efficiency is $\eta_s = 0.84$, inlet total temperature is $T_{01} = 290$ K, $c_p = 1.005$ kJ/(kg$\cdot$K), and $k = 1.4$.

> [!question]- Part 1. Find the rotor exit relative angle $\beta_2$ in degrees.
> **Hint**
>
> For $R = 0.5$, $\frac{C_a}{2U}(\tan\beta_1 + \tan\beta_2) = 0.5 \Rightarrow \tan\beta_2 = U/C_a - \tan\beta_1$.
>
> **Work**
>
> $\tan\beta_2 = 280/160 - \tan 46^\circ = 0.7145$, so $\beta_2 = 35.5^\circ$.
>
> **Answer:** $beta_2 = 35.54$ deg

> [!question]- Part 2. Find the stage stagnation temperature rise $\Delta T_0$ (in K) and stage total-pressure ratio $r_{\text{stage}}$.
> **Hint**
>
> $\Delta T_0 = \lambda U C_a(\tan\beta_1 - \tan\beta_2)/(1000 c_p)$ and $r_{\text{stage}} = [1 + \eta_s \Delta T_0/T_{01}]^{k/(k-1)}$.
>
> **Work**
>
> $\Delta T_0 = 0.88(280)(160)(1.0355 - 0.7145)/1005 = 12.6\text{ K}$; $r_{\text{stage}} = [1 + 0.84(12.6)/290]^{3.5} = 1.134$.
>
> **Answer:** $Delta T_0 = 12.59$ K; $r_stage = 1.134$

### CMPP8

A screw compressor with built-in volume ratio $V_i = 3.4$ takes 0.60 kg/s of air at 101.325 kPa and 300 K ($R = 0.287$ kJ/(kg$\cdot$K), $k = 1.4$) and discharges into a receiver at $p_d = 350$ kPa.

> [!question]- Part 1. Find the built-in pressure ratio $r_i$ and internal port-opening pressure $p_{\text{int}}$ in kPa.
> **Hint**
>
> $r_i = V_i^k$ and $p_{\text{int}} = p_1 r_i$.
>
> **Work**
>
> $r_i = 3.4^{1.4} = 5.55$, $p_{\text{int}} = 101.325(5.55) = 562.1\text{ kPa}$.
>
> **Answer:** $r_i = 5.547$; $p_int = 562.1$ kPa

> [!question]- Part 2. Find the constant-volume port-opening power term $W_{\text{cv}}$ (negative if over-compressed, positive if under-compressed) and total adiabatic power $W$ in kW.
> **Hint**
>
> $\dot{V}_1 = \dot{m}RT_1/p_1$, $W_{\text{int}} = \frac{k}{k-1}p_1\dot{V}_1[r_i^{(k-1)/k}-1]$, $W_{\text{cv}} = (\dot{V}_1/V_i)(p_d - p_{\text{int}})$, and $W = W_{\text{int}} + W_{\text{cv}}$.
>
> **Work**
>
> $\dot{V}_1 = 0.5098\text{ m}^3/\text{s}$, $W_{\text{int}} = 114.18\text{ kW}$, $W_{\text{cv}} = (0.5098/3.4)(350 - 562.1) = -31.80\text{ kW}$, $W = 82.38\text{ kW}$.
>
> **Answer:** $W_cv = -31.80$ kW; $W = 82.38$ kW


## Terms

> [!question]- CMPT1. Positive-displacement compressor vs. dynamic compressor
> A positive-displacement machine traps a fixed volume of gas and compresses it mechanically (nearly constant volume flow, pressure floats with the system). A dynamic machine accelerates gas continuously and diffuses its kinetic energy into pressure (nearly constant pressure, flow floats with the system).

> [!question]- CMPT2. Clearance ($c$) and clearance volumetric efficiency ($\eta_v$)
> Clearance is the ratio of clearance volume to piston displacement ($c = V_c/V_D$). Clearance volumetric efficiency is the ratio of actual intake volume per stroke to piston displacement ($\eta_v = (V_1 - V_4)/V_D$), reduced because trapped clearance gas must re-expand to suction pressure before the intake valve opens.

> [!question]- CMPT3. Free Air Delivered (FAD) vs. intake capacity
> Intake capacity ($\dot{V}_1'$) is the actual volume flow measured at cylinder suction pressure and temperature. Free Air Delivered (FAD) restates that same mass flow at surrounding atmospheric (or specified standard) conditions.

> [!question]- CMPT4. Mean effective pressure ($p_m$) of a compressor
> The constant hypothetical pressure that, acting over the piston displacement rate $\dot{V}_D$, produces the same indicated compression power ($p_m = W/\dot{V}_D$).

> [!question]- CMPT5. Intercooler vs. aftercooler
> An intercooler cools gas at nearly constant pressure between compression stages to reduce work, lower discharge temperatures, and raise volumetric efficiency. An aftercooler follows the final stage to cool the delivered air and condense out moisture.

> [!question]- CMPT6. Polytropic (small-stage) efficiency ($\eta_p$) and reheat factor in compression
> Polytropic efficiency is the constant efficiency of an infinitesimal compression step, independent of overall pressure ratio. Because friction heat in early stages raises the gas temperature and specific volume for later stages (the reheat effect), overall adiabatic efficiency $\eta_s$ is always lower than $\eta_p$.

> [!question]- CMPT7. Slip and slip factor ($\sigma$) in a centrifugal compressor
> Slip is the backward deflection of the impeller exit stream caused by a relative eddy inside each blade passage, making actual tangential velocity $C_{\theta 2}$ less than the ideal blade-angle value $C_{\theta 2}'$. The slip factor is $\sigma = C_{\theta 2}/C_{\theta 2}'$ (typically $0.85$ to $0.95$).

> [!question]- CMPT8. Degree of reaction ($R$) and work-done factor ($\lambda$) in an axial compressor
> Degree of reaction is the fraction of the stage static enthalpy (pressure) rise occurring in the rotor ($R = 0.5$ gives symmetrical triangles and equal rotor/stator diffusion). The work-done factor $\lambda$ (about $0.85$ to $0.95$) accounts for annulus-wall boundary-layer growth that reduces actual stage work.

> [!question]- CMPT9. Rotating stall
> A local flow separation on a few blade passages that travels around the compressor annulus at a fraction of rotor speed. The machine still delivers net forward flow, but at reduced pressure ratio and with severe blade vibration.

> [!question]- CMPT10. Surge and the surge line
> Surge is a violent, system-wide, low-frequency oscillation with periodic flow reversal that occurs when the operating point crosses left of the characteristic peak. The surge line marks the low-flow stability boundary on a compressor map.

> [!question]- CMPT11. Choke (stonewall) and built-in volume ratio ($V_i$)
> Choke (stonewall) is the high-flow limit of a dynamic compressor where sonic velocity is reached at a blade throat or inducer, making the speed line vertical. Built-in volume ratio ($V_i$) is the fixed geometric ratio of suction pocket volume to discharge-port volume in a screw compressor.


## Theory check

> [!question]- CMPC1. Physically, why is isothermal compression work the smallest and isentropic work the largest for a given pressure ratio?
> Reversible steady-flow work is $w = \int v\,dp$. A hotter gas has a larger specific volume $v$ at every pressure, so keeping the gas coolest (isothermal) minimizes $v$ and work, whereas zero heat removal (isentropic) maximizes temperature, $v$, and work.

> [!question]- CMPC2. How does increasing clearance affect the work per kilogram of gas delivered versus the total power of a fixed-size reciprocating compressor?
> Clearance does not change the work per kilogram delivered, because trapped clearance gas returns its compression work during re-expansion. At fixed piston displacement, however, larger clearance lowers $\eta_v$ and mass flow, which reduces total power.

> [!question]- CMPC3. What three practical limits cap a single reciprocating compressor stage at a pressure ratio of roughly 4 to 6?
> High discharge temperature (which degrades cylinder lubricating oil above about $150$ to $200\ ^\circ\text{C}$), falling volumetric efficiency as clearance gas re-expands across more of the stroke, and high mechanical loads ($p_2 A$) on pistons, rings, and valves.

> [!question]- CMPC4. Why does intercooling save compressor work, and what happens to Brayton-cycle thermal efficiency if intercooling is added without a regenerator?
> Cooling the gas between stages reduces its specific volume entering the next stage, shrinking $\int v\,dp$. In a Brayton cycle without a regenerator, thermal efficiency still drops because cooler air leaving the compressor requires more heat input to reach the turbine inlet temperature.

> [!question]- CMPC5. Why is slip in a centrifugal impeller considered a kinematic effect rather than an energy loss, and how does increasing blade count $Z$ affect it?
> Slip reduces the tangential velocity $C_{\theta 2}$ and therefore lowers the work the impeller can put into the gas at a given speed, but the shaft energy actually supplied is still transferred to the gas (friction is separate). Adding more blades guides the flow more tightly, shrinks the relative eddy, and pushes $\sigma$ closer to $1$.

> [!question]- CMPC6. Why does an axial compressor require far more stages than a centrifugal compressor for the same overall pressure ratio?
> An axial stage relies purely on diffusing flow through blade rows, where boundary-layer separation limits diffusion (de Haller ratio $W_2/W_1 \approx 0.72$) to stage ratios of $1.1$ to $1.4$. A centrifugal stage adds centrifugal radius-change work $(U_2^2 - U_1^2)/2$ and achieves $1.5$ to $3.0$ per stage.

> [!question]- CMPC7. What is the graphical stability condition on a compressor characteristic, and what immediate action stops surge?
> Operation is stable when the compressor curve slope $dp/dQ$ is less than the system curve slope (always true on the falling branch right of the peak). To stop surge, open the anti-surge recycle or blow-off valve (or open the throttle) to increase flow and move right of the surge line.

> [!question]- CMPC8. On a cold day ($\theta < 1$), how does a dynamic compressor running at fixed actual rpm behave on its performance map?
> Because $N_{\text{corr}} = N/\sqrt{\theta}$, a colder inlet raises the corrected speed: the compressor behaves as if it were spinning faster, increasing both its pressure ratio and its choke mass flow.

> [!question]- CMPC9. How does a Roots lobe blower differ from a screw compressor in how it compresses gas, and what happens if a screw compressor runs below its built-in pressure ratio?
> A Roots blower has no internal volume reduction and relies on irreversible back-flow from the discharge line, so efficiency drops sharply with pressure ratio. A screw compressor compresses internally to $r_i = V_i^k$; running at $p_d < p_1 r_i$ causes over-compression and wasted expansion work.
