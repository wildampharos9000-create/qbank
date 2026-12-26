---
type: drill-set
generated: drill_to_md
drill: ref-refrigeration-compressors
area: Power and Industrial Plant Engineering (PIPE)
subject: Refrigeration Systems
semester: 3rd Year - 2nd Semester
topic: "Refrigeration Compressors, Condensers, and Evaporators"
companion: "[[Refrigeration Compressors, Condensers, and Evaporators - Reviewer]]"
tags:
  - drill
---
# Refrigeration Compressors, Condensers, and Evaporators - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Refrigeration Compressors, Condensers, and Evaporators - Reviewer]].

## Formulas from memory

> [!question]- RC1F1. Piston displacement rate $\dot{V}_p$ of a single-acting reciprocating compressor with $z$ cylinders, bore $D$, stroke $L$, and speed $N$ (rpm)
> $$\dot{V}_p = z\left(\frac{\pi}{4} D^2 L\right)\frac{N}{60}$$ in $\text{m}^3/\text{s}$ ($D, L$ in m, $N$ in rpm). Multiply by 2 for double-acting cylinders.

> [!question]- RC1F2. Geometric displacement per revolution $V_p$ of a rolling-piston rotary compressor (cylinder ID $A$, roller OD $B$, height $H$)
> $$V_p = \frac{\pi}{4} H (A^2 - B^2)$$ in $\text{m}^3/\text{rev}$ when $A, B, H$ are in meters.

> [!question]- RC1F3. Mean piston speed $C_m$ and its typical upper design limit for refrigeration compressors
> $$C_m = \frac{2 L N}{60}$$ in $\text{m/s}$ ($L$ in m, $N$ in rpm). Typical refrigeration design limit is roughly $3\text{ m/s}$ to limit valve impact and wear.

> [!question]- RC1F4. Ideal clearance volumetric efficiency $\eta_{cv}$ in terms of clearance factor $C$, pressures $p_1, p_2$, and polytropic exponent $n$
> $$\eta_{cv} = 1 + C - C\left(\frac{p_2}{p_1}\right)^{1/n} = 1 + C - C\left(\frac{v_1}{v_2}\right)$$ where $p_1$ and $p_2$ are absolute pressures and $C = V_c / V_p$.

> [!question]- RC1F5. Minimum possible suction pressure $p_{1,\min}$ where ideal clearance volumetric efficiency drops to zero
> $$p_{1,\min} = \frac{p_2}{(1 + 1/C)^n}$$ in the same absolute pressure units as $p_2$.

> [!question]- RC1F6. Actual volumetric efficiency $\eta_v$ accounting for suction/discharge valve pressure drops and cylinder suction heating (neglecting leakage)
> $$\eta_v = \left(\frac{p_1'}{p_1}\right)\left(\frac{T_1}{T_1'}\right)\left[1 + C - C\left(\frac{p_2'}{p_1'}\right)^{1/n}\right]$$ with $p_1' = p_1 - \Delta p_s$, $p_2' = p_2 + \Delta p_d$, and $T_1, T_1'$ in K.

> [!question]- RC1F7. Piston displacement per ton of refrigeration $\dot{V}^*$ in $\text{m}^3/(\text{min}\cdot\text{TR})$
> $$\dot{V}^* = \frac{211\, v_1}{q_0\, \eta_v}$$ using $1\text{ TR} = 211\text{ kJ/min}$, suction specific volume $v_1$ ($\text{m}^3/\text{kg}$), and refrigerating effect $q_0$ ($\text{kJ/kg}$).

> [!question]- RC1F8. Polytropic indicated compression power $\dot{W}_{\text{ind}}$ and brake power $\dot{W}_{\text{brake}}$ with mechanical efficiency $\eta_m$
> $$\dot{W}_{\text{ind}} = \frac{n}{n-1}\, p_1 \dot{V}_1 \left[\left(\frac{p_2}{p_1}\right)^{(n-1)/n} - 1\right], \qquad \dot{W}_{\text{brake}} = \frac{\dot{W}_{\text{ind}}}{\eta_m}$$ in kW when $p_1$ is in kPa and $\dot{V}_1$ is in $\text{m}^3/\text{s}$.

> [!question]- RC1F9. Heat rejection ratio (HRR or HRF) of a refrigeration condenser in terms of $\dot{Q}_k$, $\dot{Q}_0$, and $\text{COP}$
> $$\text{HRR} = \frac{\dot{Q}_k}{\dot{Q}_0} = \frac{\dot{Q}_0 + \dot{W}}{\dot{Q}_0} = 1 + \frac{1}{\text{COP}}$$ Typical values are $1.25$ to $1.35$ for open-type AC units and $1.30$ to $1.45$ for hermetic units.

> [!question]- RC1F10. USCS cooling-water (gpm) and cooling-air (cfm) condenser heat-balance shortcuts
> Water: $$\dot{Q}_k\ (\text{Btu/h}) = 500 \times \text{gpm} \times \Delta t_w\ (^\circ\text{F})$$ Air: $$\dot{Q}_k\ (\text{Btu/h}) = 1.08 \times \text{cfm} \times \Delta t_a\ (^\circ\text{F})$$

> [!question]- RC1F11. Condenser/evaporator LMTD equation and overall heat-transfer coefficient $U_o$ based on outside tube area (with fouling)
> $$\dot{Q} = U_o A_o \Delta T_{\text{lm}}, \qquad \Delta T_{\text{lm}} = \frac{\Delta T_{\max} - \Delta T_{\min}}{\ln(\Delta T_{\max}/\Delta T_{\min})}$$ $$\frac{1}{U_o} = \frac{1}{h_o} + R_{f,o} + \frac{D_o \ln(D_o/D_i)}{2k_w} + \frac{D_o}{D_i}\left(\frac{1}{h_i} + R_{f,i}\right)$$

> [!question]- RC1F12. Steady-state thermal balance equation between a condensing unit and an evaporator
> $$\dot{Q}_{\text{cu}}(t_0) = \dot{Q}_{\text{evap}}(t_0) = U_e A_e (t_{\text{room}} - t_0)$$ Solving this intersection gives the equilibrium evaporating temperature $t_0$ and actual plant capacity $\dot{Q}_0$.


## Problems with fresh numbers

### RC1P1

An ammonia reciprocating compressor ($\gamma = 1.18$, clearance factor $C = 0.07$) operates between condensing pressure $p_2 = 13.000\text{ bar}$ and evaporating pressure $p_1 = 3.200\text{ bar}$. Valve pressure drops are $\Delta p_s = 0.10\text{ bar}$ (suction) and $\Delta p_d = 0.25\text{ bar}$ (discharge). Test measurements give an overall volumetric efficiency of $64\%$ at a suction-flange temperature of $8^\circ\text{C}$.

> [!question]- Part 1. Find the ideal clearance volumetric efficiency $\eta_{cv}$ (in %) and the minimum suction pressure $p_{1,\min}$ (in bar).
> **Hint**
>
> $\eta_{cv} = 1 + C - C(p_2/p_1)^{1/\gamma}$ and $p_{1,\min} = p_2/(1 + 1/C)^\gamma$.
>
> **Work**
>
> $\eta_{cv} = 1 + 0.07 - 0.07(13.000/3.200)^{1/1.18} = 84.04\%$; $p_{1,\min} = 13.000/(1 + 1/0.07)^{ 1.18 } = 0.521\text{ bar}$.
>
> **Answer:** $eta_cv = 84.04$ %; $p_1,min = 0.5206$ bar

> [!question]- Part 2. Calculate the volumetric efficiency accounting for suction and discharge valve throttling (in %).
> **Hint**
>
> Set $p_1' = p_1 - \Delta p_s$, $p_2' = p_2 + \Delta p_d$, and include $(p_1'/p_1)$.
>
> **Work**
>
> $p_1' = 3.100\text{ bar}$, $p_2' = 13.250\text{ bar}$; $\eta_{v,\text{throttle}} = (3.100/3.200)[1 + 0.07 - 0.07(13.250/3.100)^{1/1.18}] = 80.43\%$.
>
> **Answer:** $eta_v,throttle = 80.43$ %

> [!question]- Part 3. Neglecting leakage, estimate the gas temperature $t_1'$ inside the cylinder at the start of compression (in $^\circ\text{C}$).
> **Hint**
>
> Use $T_1' = T_1 (\eta_{v,\text{throttle}}/\eta_v)$ in K, then subtract $273.15$.
>
> **Work**
>
> $T_1 = 281.15\text{ K}$; $T_1' = 281.15(80.43/64) = 353.34\text{ K} = 80.2^\circ\text{C}$.
>
> **Answer:** $t_1' = 80.19$ degC

### RC1P2

A 4-cylinder, single-acting R-22 hermetic reciprocating compressor ($C = 0.05$, $n = 1.12$, $L/D = 1.0$, $N = 1150\text{ rpm}$) is designed for $11.5\text{ TR}$ ($1\text{ TR} = 3.5167\text{ kW}$). Suction properties are $p_1 = 5.800\text{ bar}$, $h_1 = 410.0\text{ kJ/kg}$, $v_1 = 0.0400\text{ m}^3/\text{kg}$; condensing properties are $p_2 = 14.500\text{ bar}$ and $h_3 = 252.0\text{ kJ/kg}$. Valve pressure drops are $\Delta p_s = 0.25\text{ bar}$ and $\Delta p_d = 0.45\text{ bar}$.

> [!question]- Part 1. Find the refrigerant mass flow rate $\dot{m}$ (in kg/s) and volumetric efficiency $\eta_v$ (in %).
> **Hint**
>
> $\dot{m} = \dot{Q}_0/(h_1 - h_3)$ and $\eta_v = (p_1'/p_1)[1 + C - C(p_2'/p_1')^{1/n}]$.
>
> **Work**
>
> $\dot{Q}_0 = 40.44\text{ kW}$, $q_0 = 158.00\text{ kJ/kg}$, $\dot{m} = 0.2560\text{ kg/s}$; $\eta_v = (5.550/5.800)[1 + 0.05 - 0.05(14.950/5.550)^{1/1.12}] = 88.88\%$.
>
> **Answer:** $m_dot = 0.2560$ kg/s; $eta_v = 88.88$ %

> [!question]- Part 2. Determine the cylinder bore $D$ (in mm), stroke $L$ (in mm), and mean piston speed $C_m$ (in m/s).
> **Hint**
>
> $\dot{V}_p = \dot{m}v_1/\eta_v = z(\pi/4)D^2(L/D \cdot D)(N/60)$, and $C_m = 2LN/60$.
>
> **Work**
>
> $\dot{V}_p = 0.01152\text{ m}^3/\text{s}$; $D = 57.6\text{ mm}$, $L = 1.0D = 57.6\text{ mm}$, $C_m = 2(0.0576)(1150)/60 = 2.21\text{ m/s}$.
>
> **Answer:** $D = 57.62$ mm; $L = 57.62$ mm; $C_m = 2.209$ m/s

### RC1P3

A 2-cylinder, single-acting ammonia compressor with $24\text{ cm}$ bore and $28\text{ cm}$ stroke runs at $375\text{ rpm}$ between an evaporator pressure of $300\text{ kPa}$ ($v_1 = 0.575\text{ m}^3/\text{kg}$) and a condenser pressure of $1050\text{ kPa}$. Clearance is $C = 0.04$, polytropic compression exponent is $n = 1.30$, and mechanical efficiency is $82\%$.

> [!question]- Part 1. Find the piston displacement rate $\dot{V}_p$ (in $\text{m}^3/\text{min}$) and clearance volumetric efficiency $\eta_{cv}$ (in %).
> **Hint**
>
> $\dot{V}_p = z(\pi/4)D^2 L N$ in $\text{m}^3/\text{min}$, and $\eta_{cv} = 1 + C - C(p_2/p_1)^{1/n}$.
>
> **Work**
>
> $\dot{V}_p = 2(\pi/4)(0.24)^2(0.28)(375) = 9.50\text{ m}^3/\text{min}$ ($0.1583\text{ m}^3/\text{s}$); $\eta_{cv} = 93.51\%$.
>
> **Answer:** $V_p = 9.500$ m^3/min; $eta_cv = 93.51$ %

> [!question]- Part 2. Find the ammonia mass flow rate $\dot{m}$ (in kg/s).
> **Hint**
>
> $\dot{V}_1 = \eta_{cv} \dot{V}_p$ (in $\text{m}^3/\text{s}$) and $\dot{m} = \dot{V}_1 / v_1$.
>
> **Work**
>
> $\dot{V}_1 = (0.9351)(0.1583) = 0.1481\text{ m}^3/\text{s}$; $\dot{m} = 0.1481/0.575 = 0.2575\text{ kg/s}$.
>
> **Answer:** $m_dot = 0.2575$ kg/s

> [!question]- Part 3. Determine the polytropic indicated power $\dot{W}_{\text{ind}}$ (in kW) and brake power $\dot{W}_{\text{brake}}$ (in kW).
> **Hint**
>
> $\dot{W}_{\text{ind}} = \frac{n}{n-1}p_1\dot{V}_1[(p_2/p_1)^{(n-1)/n} - 1]$ and $\dot{W}_{\text{brake}} = \dot{W}_{\text{ind}}/\eta_m$.
>
> **Work**
>
> $\dot{W}_{\text{ind}} = (1.30/(1.30-1))(300)(0.1481)[(1050/300)^{(1.30-1)/1.30} - 1] = 64.53\text{ kW}$; $\dot{W}_{\text{brake}} = 64.53/(82/100) = 78.69\text{ kW}$.
>
> **Answer:** $W_ind = 64.53$ kW; $W_brake = 78.69$ kW

### RC1P4

Three USCS condenser sizing checks are required: (a) an open-type unit has cooling capacity $33000\text{ Btu/h}$ with $\text{HRF} = 1.28$; (b) a water-cooled condenser rejects $210000\text{ Btu/h}$ with a $15^\circ\text{F}$ water temperature rise; (c) an air-cooled condenser rejects $135000\text{ Btu/h}$ with a $25^\circ\text{F}$ air temperature rise.

> [!question]- Part 1. Find the condenser load $\dot{Q}_k$ for unit (a) in Btu/h.
> **Hint**
>
> $\dot{Q}_k = \dot{Q}_0 \times \text{HRF}$.
>
> **Work**
>
> $\dot{Q}_k = (33000)(1.28) = 42,240\text{ Btu/h}$.
>
> **Answer:** $Q_k = 42,240$ Btu/h

> [!question]- Part 2. Find the required cooling-water flow rate for unit (b) in gpm (using the standard 500 shortcut).
> **Hint**
>
> $\text{gpm} = \dot{Q}_k / (500\,\Delta t_w)$.
>
> **Work**
>
> $\text{gpm} = 210000 / (500 \times 15) = 28.0\text{ gpm}$.
>
> **Answer:** $V_w = 28.00$ gpm

> [!question]- Part 3. Find the required cooling-air flow rate for unit (c) in cfm (using the standard 1.08 shortcut).
> **Hint**
>
> $\text{cfm} = \dot{Q}_k / (1.08\,\Delta t_a)$.
>
> **Work**
>
> $\text{cfm} = 135000 / (1.08 \times 25) = 5,000\text{ cfm}$.
>
> **Answer:** $V_a = 5,000$ cfm

### RC1P5

(a) An air-cooled condenser rejects $55\text{ kW}$ at $t_k = 44^\circ\text{C}$ to $16\text{ kg/s}$ of air entering at $32^\circ\text{C}$ ($c_{pa} = 1.0\text{ kJ/(kg}\cdot\text{K)}$, $U = 40\text{ W/(m}^2\cdot\text{K)}$). (b) A second air-cooled condenser rejects $95\text{ kW}$ with $A = 160\text{ m}^2$, $U = 0.044\text{ kW/(m}^2\cdot\text{K)}$, and $8.6\text{ m}^3/\text{s}$ of air ($\rho_a = 1.15\text{ kg/m}^3$, $c_{pa} = 1.02\text{ kJ/(kg}\cdot\text{K)}$) at a maximum condensing temperature of $53^\circ\text{C}$.

> [!question]- Part 1. For condenser (a), find the LMTD (in K) and required air-side surface area $A$ (in $\text{m}^2$).
> **Hint**
>
> Find $t_{a2} = t_{a1} + \dot{Q}_k/(\dot{m}_a c_{pa})$, then $\Delta T_{\text{lm}}$ and $A = 1000\dot{Q}_k/(U\Delta T_{\text{lm}})$.
>
> **Work**
>
> $t_{a2} = 35.44^\circ\text{C}$, $\Delta T_{\max} = 12.00\text{ K}$, $\Delta T_{\min} = 8.56\text{ K}$; $\Delta T_{\text{lm}} = 10.18\text{ K}$, $A = 135.0\text{ m}^2$.
>
> **Answer:** $LMTD = 10.18$ K; $A = 135.0$ m^2

> [!question]- Part 2. For condenser (b), find the maximum allowable inlet air temperature $t_{a1}$ (in $^\circ\text{C}$).
> **Hint**
>
> Compute $\Delta T_{\text{lm}} = \dot{Q}_k/(UA)$, $\Delta t_a = \dot{Q}_k/(\dot{m}_a c_{pa})$, $R = \exp(\Delta t_a/\Delta T_{\text{lm}})$, and $t_{a1} = t_k - R\Delta t_a/(R - 1)$.
>
> **Work**
>
> $\Delta T_{\text{lm}} = 13.494\text{ K}$, $\Delta t_a = 9.417\text{ K}$, $R = 2.0095$; $\Delta T_{\max} = 18.75\text{ K}$, $t_{a1} = 53 - 18.75 = 34.3^\circ\text{C}$.
>
> **Answer:** $t_a1,max = 34.25$ degC

### RC1P6

A 3-pass shell-and-tube R-22 condenser with 120 plain copper tubes ($D_o = 19.0\text{ mm}$, $D_i = 16.8\text{ mm}$) serves a $30\text{ TR}$ chiller ($1\text{ TR} = 3.5167\text{ kW}$, $\text{HRR} = 1.26$, $t_k = 40^\circ\text{C}$). Cooling water ($c_{pw} = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $\rho_w = 1000\text{ kg/m}^3$) enters at $28^\circ\text{C}$ and leaves at $32.0^\circ\text{C}$. Film coefficients are $h_o = 1500\text{ W/(m}^2\cdot\text{K)}$ and $h_i = 6750\text{ W/(m}^2\cdot\text{K)}$, with water-side fouling resistance $R_{f,i} = 0.00018\text{ m}^2\cdot\text{K/W}$ (neglect copper wall resistance).

> [!question]- Part 1. Find the cooling-water mass flow rate $\dot{m}_w$ (in kg/s), water velocity inside the tubes $u_w$ (in m/s), and $\Delta T_{\text{lm}}$ (in K).
> **Hint**
>
> $\dot{Q}_k = 3.5167\,\text{TR}\,\text{HRR}$, $\dot{m}_w = \dot{Q}_k/(4.187\Delta t_w)$, and tubes per pass $= N_{\text{tubes}}/N_{\text{pass}}$.
>
> **Work**
>
> $\dot{Q}_k = 132.93\text{ kW}$, $\dot{m}_w = 7.94\text{ kg/s}$, $u_w = 0.90\text{ m/s}$, $\Delta T_{\text{lm}} = 9.87\text{ K}$.
>
> **Answer:** $m_w = 7.937$ kg/s; $u_w = 0.8951$ m/s; $LMTD = 9.865$ K

> [!question]- Part 2. Calculate the fouled overall heat-transfer coefficient $U_{o,\text{fouled}}$ (in $\text{W/(m}^2\cdot\text{K)}$) and the required fouled tube length $L_{\text{fouled}}$ (in m).
> **Hint**
>
> $1/U_o = 1/h_o + (D_o/D_i)(1/h_i + R_{f,i})$ and $L = A_o/(N_{\text{tubes}}\pi D_o)$.
>
> **Work**
>
> $U_{o,\text{fouled}} = 963.6\text{ W/(m}^2\cdot\text{K)}$, $A_{o,\text{fouled}} = 13.98\text{ m}^2$, $L_{\text{fouled}} = 1.95\text{ m}$.
>
> **Answer:** $U_o,fouled = 963.6$ W/(m^2*K); $L_fouled = 1.952$ m

### RC1P7

A $115\text{ TR}$ chilled-water plant ($1\text{ TR} = 3.5167\text{ kW}$, $c_{pw} = 4.187\text{ kJ/(kg}\cdot\text{K)}$) cools water from $15.0^\circ\text{C}$ to $7.0^\circ\text{C}$ using an evaporating temperature of $t_0 = 2.5^\circ\text{C}$. Compare a flooded shell-and-tube chiller ($U_{\text{flood}} = 1150\text{ W/(m}^2\cdot\text{K)}$) with a direct-expansion (DX) chiller ($U_{\text{dx}} = 660\text{ W/(m}^2\cdot\text{K)}$).

> [!question]- Part 1. Find the chilled-water mass flow rate $\dot{m}_{cw}$ (in kg/s) and the evaporator $\Delta T_{\text{lm}}$ (in K).
> **Hint**
>
> $\dot{m}_{cw} = \dot{Q}_0/[4.187(t_{\text{in}} - t_{\text{out}})]$, with $\Delta T_{\max} = t_{\text{in}} - t_0$ and $\Delta T_{\min} = t_{\text{out}} - t_0$.
>
> **Work**
>
> $\dot{Q}_0 = 404.42\text{ kW}$, $\dot{m}_{cw} = 12.07\text{ kg/s}$; $\Delta T_{\max} = 12.5\text{ K}$, $\Delta T_{\min} = 4.5\text{ K}$, $\Delta T_{\text{lm}} = 7.83\text{ K}$.
>
> **Answer:** $m_cw = 12.07$ kg/s; $LMTD = 7.830$ K

> [!question]- Part 2. Determine the required heat-transfer surface area for the flooded chiller $A_{\text{flood}}$ and the DX chiller $A_{\text{dx}}$ (both in $\text{m}^2$).
> **Hint**
>
> $A = 1000\dot{Q}_0/(U\Delta T_{\text{lm}})$.
>
> **Work**
>
> $A_{\text{flood}} = 44.9\text{ m}^2$; $A_{\text{dx}} = 78.3\text{ m}^2$.
>
> **Answer:** $A_flood = 44.91$ m^2; $A_dx = 78.25$ m^2

### RC1P8

A packaged condensing unit has capacity $\dot{Q}_{\text{cu}} = 24.0 + 0.85\,t_0$ (in kW, with $t_0$ in $^\circ\text{C}$). It serves a cold-room evaporator with $U_e A_e = 3.0\text{ kW/K}$ at a design room temperature of $t_{\text{room}} = 5.0^\circ\text{C}$. Later, frost buildup reduces $U_e A_e$ to $1.9\text{ kW/K}$ at the same room temperature.

> [!question]- Part 1. Find the design equilibrium evaporating temperature $t_0$ (in $^\circ\text{C}$) and plant capacity $\dot{Q}_0$ (in kW).
> **Hint**
>
> Set $a + b\,t_0 = U_e A_e(t_{\text{room}} - t_0)$ and solve for $t_0$.
>
> **Work**
>
> $t_0 = [(3.0)(5.0) - 24.0]/(0.85 + 3.0) = -2.34^\circ\text{C}$; $\dot{Q}_0 = 24.0 + 0.85(-2.34) = 22.01\text{ kW}$.
>
> **Answer:** $t_0 = -2.338$ degC; $Q_0 = 22.01$ kW

> [!question]- Part 2. Find the frosted-coil evaporating temperature $t_{0,\text{frost}}$ (in $^\circ\text{C}$) and plant capacity $\dot{Q}_{0,\text{frost}}$ (in kW).
> **Hint**
>
> Repeat the balance with $U_e A_e = 1.9\text{ kW/K}$.
>
> **Work**
>
> $t_{0,\text{frost}} = [(1.9)(5.0) - 24.0]/(0.85 + 1.9) = -5.27^\circ\text{C}$; $\dot{Q}_{0,\text{frost}} = 24.0 + 0.85(-5.27) = 19.52\text{ kW}$.
>
> **Answer:** $t_0,frost = -5.273$ degC; $Q_0,frost = 19.52$ kW


## Terms

> [!question]- RC1T1. Welded hermetic compressor
> Motor and compressor share one shaft inside a welded steel dome cooled by incoming suction vapor, with no shaft seal; used up to about 10 to 15 TR and replaced as a whole unit on burnout.

> [!question]- RC1T2. Semi-hermetic (accessible hermetic) compressor
> Suction-cooled motor and compressor inside a bolted cast housing with no shaft seal, allowing field overhaul of valves, pistons, and windings; typical range is 5 to 150 TR.

> [!question]- RC1T3. Open-type refrigeration compressor
> External motor or engine drives the crankshaft through a mechanical shaft seal. Mandatory for ammonia (R-717) because ammonia corrodes copper motor windings in the presence of moisture.

> [!question]- RC1T4. Safety head (in a reciprocating refrigeration compressor)
> A spring-loaded discharge-valve assembly that lifts off its seat during liquid slugging so incompressible liquid escapes without shattering the piston or connecting rods.

> [!question]- RC1T5. Crankcase heater
> An electric heater that warms the compressor oil sump during shutdown so dissolved liquid refrigerant boils out before startup, preventing violent oil foaming and oil carryover.

> [!question]- RC1T6. Pull-down power peak
> The maximum power drawn by a reciprocating compressor during warm startup, when high evaporator pressure increases mass flow faster than specific compression work decreases.

> [!question]- RC1T7. Non-overloading characteristic (centrifugal compressor)
> Behavior where centrifugal compressor power decreases as condensing temperature rises because higher head cuts mass flow faster than specific work rises, while capacity falls toward surge.

> [!question]- RC1T8. Three internal condenser heat-transfer zones (with typical share of $\dot{Q}_k$)
> Desuperheating zone (10 to 15% of $\dot{Q}_k$), isothermal condensation zone (80 to 85% of $\dot{Q}_k$), and liquid subcooling zone (2 to 5% of $\dot{Q}_k$, preventing flash gas ahead of the expansion valve).

> [!question]- RC1T9. Evaporative condenser
> A single casing combining a bare refrigerant condenser coil with sprayed water and an induced/forced-draft fan, rejecting heat near ambient wet-bulb temperature; widely used in large ammonia plants.

> [!question]- RC1T10. Direct-expansion (DX) vs. flooded evaporator
> A DX evaporator boils refrigerant inside tubes (fed by TXV or capillary) with 4 to $8^\circ\text{C}$ exit superheat, small charge, and positive oil return. A flooded evaporator submerges the tube bundle in float-controlled liquid for higher $U$, but needs a large charge, eliminator plates, and an oil-return bleed or oil still.

> [!question]- RC1T11. Baudelot cooler and cracking-off
> A Baudelot cooler cascades milk, wort, or process water in an open thin film over vertical banks of bare horizontal evaporator tubes to cool near $0^\circ\text{C}$ without freeze rupture. Cracking-off is thermal-shock scale removal performed on saline/brine evaporator coils while operating.


## Theory check

> [!question]- RC1C1. Why must ammonia (R-717) plants use open-type compressors and steel condenser tubes instead of hermetic compressors and copper tubes?
> With trace moisture, ammonia chemically corrodes copper and copper alloys (brass, bronze). Open-type compressors isolate copper stator windings from the refrigerant, and steel tubes prevent condenser corrosion.

> [!question]- RC1C2. At the same cooling capacity and cycle COP, why does a suction-cooled hermetic chiller need a larger condenser than an open-type chiller?
> A hermetic compressor rejects its motor electrical losses (roughly 10 to 15% of input power) directly into the suction refrigerant, raising the condenser heat rejection factor (HRF) above that of an open-type compressor whose motor rejects heat to room air.

> [!question]- RC1C3. How do reciprocating and centrifugal compressors compare in power and capacity when condensing temperature $t_k$ rises on a hot day?
> Reciprocating power increases slightly (overload risk) while capacity drops modestly. Centrifugal power decreases (non-overloading characteristic) because higher head sharply cuts mass flow, while capacity drops steeply toward surge.

> [!question]- RC1C4. Compare the part-load efficiency of hot-gas bypass, suction-valve unloading, screw slide valves, and variable-frequency drives (VFDs).
> Hot-gas bypass has poor efficiency because compressor power stays near full load while discharge gas recirculates. Suction-valve unloading and screw slide valves cut power in steps or steplessly, and a VFD gives the highest part-load COP because pressure ratio drops alongside speed.

> [!question]- RC1C5. Why does just 1% non-condensable air in a condenser raise head pressure by far more than 1%, and how do you tell when ammonia purging into water is finished?
> Stagnant air blankets the tube surface and cuts the condensing film coefficient $h_o$ by up to 50% (forcing $t_k$ and $p_k$ upward), while Dalton's law adds air's partial pressure on top. Purging ammonia into water shifts from dull bubbling (air) to a sharp cracking sound once pure ammonia dissolves.

> [!question]- RC1C6. Why does a direct-expansion (DX) water chiller require roughly 40 to 55% more tube area than a flooded chiller at the same tonnage and LMTD?
> A flooded chiller keeps 100% of the tube surface wetted with high-$h$ boiling liquid, whereas the final 10 to 20% of a DX tube carries low-$h$ dry superheated vapor that lowers the average overall $U$.

> [!question]- RC1C7. How does the evaporator temperature difference ($\text{TD} = t_{\text{room}} - t_0$) affect relative humidity in a cold-storage room?
> A smaller TD (4 to $6^\circ\text{C}$, requiring a larger coil) maintains high relative humidity (85 to 95%) for fresh produce, whereas a larger TD (8 to $12^\circ\text{C}$) condenses more moisture and dehumidifies the space more strongly.

> [!question]- RC1C8. On the condensing-unit and evaporator balance chart, what happens to evaporating temperature $t_0$ and capacity $\dot{Q}_0$ when heavy frost builds up on the evaporator coil?
> Both $t_0$ and $\dot{Q}_0$ drop. Frost reduces $U_e A_e$ and flattens the evaporator line, sliding the equilibrium intersection down the condensing-unit curve to a lower suction pressure (which accelerates further frosting) and lower capacity.

> [!question]- RC1C9. What faults cause a compressor to short-cycle on the low-pressure cutout versus the high-pressure cutout?
> Low-pressure cutout trips come from low $t_0$: frosted or dirty evaporator coil, failed evaporator fan, undercharge, or clogged expansion strainer. High-pressure cutout trips come from high $t_k$: fouled condenser tubes, failed condenser fan/water pump, non-condensable air, or refrigerant overcharge.
