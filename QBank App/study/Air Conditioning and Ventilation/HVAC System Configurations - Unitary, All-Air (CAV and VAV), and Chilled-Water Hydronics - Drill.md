---
type: drill-set
generated: drill_to_md
drill: acv-hvac-system-configurations-unitary
area: Power and Industrial Plant Engineering (PIPE)
subject: Air Conditioning and Ventilation
semester: 4th Year - 1st Semester
topic: "HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics"
companion: "[[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics - Reviewer]]"
tags:
  - drill
---
# HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics - Reviewer]].

## Formulas from memory

> [!question]- HSF1. Volumetric flow rate $\dot{V}$ and conduit cross-sectional area $A$ for a single-phase fluid carrying cooling load $\dot{Q}$ across temperature change $\Delta T$ at velocity $v$
> $$\dot{V} = \frac{\dot{Q}}{\rho\, c_p\, \Delta T}, \qquad A = \frac{\dot{V}}{v} = \frac{\dot{Q}}{\rho\, c_p\, \Delta T\, v}$$ with $\dot{Q}$ in kW, $\rho$ in $\text{kg/m}^3$, $c_p$ in $\text{kJ/(kg}\cdot\text{K)}$, $\Delta T$ in K, and $v$ in m/s.

> [!question]- HSF2. Conversion formulas linking $\text{COP}$, $\text{EER}$, and specific power $\text{kW/TR}$
> $$\text{COP} = \frac{\dot{Q}}{\dot{W}_{\text{elec}}}, \qquad \text{EER} = 3.412\,\text{COP}, \qquad \frac{\text{kW}}{\text{TR}} = \frac{3.516}{\text{COP}} = \frac{12}{\text{EER}}$$ with $\text{EER}$ in $\text{Btu/(W}\cdot\text{h)}$ and $1\text{ TR} = 3.516\text{ kW} = 12{,}000\text{ Btu/h}$.

> [!question]- HSF3. Annual electrical energy consumption $E_{\text{annual}}$ from average cooling load $\dot{Q}_{\text{avg}}$, $\text{SEER}$, and annual operating hours $t_{\text{annual}}$
> $$E_{\text{annual}} = \frac{\dot{Q}_{\text{avg}}}{\text{SEER}} \cdot t_{\text{annual}}$$ with $\dot{Q}_{\text{avg}}$ in Btu/h, $\text{SEER}$ in $\text{Btu/(W}\cdot\text{h)}$, $t_{\text{annual}}$ in h/yr, and $E_{\text{annual}}$ in Wh/yr (divide by 1,000 for kWh/yr).

> [!question]- HSF4. Cooling coil gross face area $A_f$ and overall bypass factor $\text{BF}_n$ for $n$ identical rows in series
> $$A_f = \frac{\dot{V}}{v_f}, \qquad \text{BF}_n = (\text{BF}_1)^n$$ where design face velocity $v_f$ is $2.0\text{ to }2.5\text{ m/s}$ ($400\text{ to }500\text{ fpm}$). For identical coils in parallel, $\text{BF}$ stays unchanged.

> [!question]- HSF5. Terminal-reheat CAV reheat power penalty $\dot{Q}_{\text{reheat}}$ for a zone operating at part load $\dot{Q}_{s,\text{part}}$ below peak load $\dot{Q}_{s,\text{peak}}$
> $$\dot{Q}_{\text{reheat}} = \dot{m}_z c_{p,a}(t_{s,\text{req}} - t_c) = \dot{Q}_{s,\text{peak}} - \dot{Q}_{s,\text{part}}$$ where $\dot{m}_z$ is the constant zone mass airflow (kg/s) and $t_c$ is the central cold-coil leaving temperature ($^\circ\text{C}$).

> [!question]- HSF6. Dual-duct CAV mixing-box hot-deck mass fraction $\dot{m}_h / \dot{m}_z$ and cold-deck mass flow $\dot{m}_c$
> $$\frac{\dot{m}_h}{\dot{m}_z} = \frac{t_s - t_c}{t_h - t_c}, \qquad \dot{m}_c = \dot{m}_z - \dot{m}_h$$ where $t_s$ is the required zone supply temperature, $t_c$ is the cold-deck temperature, and $t_h$ is the hot-deck temperature.

> [!question]- HSF7. VAV fan affinity laws relating volumetric flow, pressure, and shaft power to fan speed ratio $N_2 / N_1$
> $$\frac{\dot{V}_2}{\dot{V}_1} = \frac{N_2}{N_1}, \qquad \frac{\Delta p_2}{\Delta p_1} = \left(\frac{N_2}{N_1}\right)^2, \qquad \frac{\dot{W}_2}{\dot{W}_1} = \left(\frac{N_2}{N_1}\right)^3 = \left(\frac{\dot{V}_2}{\dot{V}_1}\right)^3$$ valid along an ideal parabolic system resistance curve ($\Delta p = R\dot{V}^2$).

> [!question]- HSF8. VFD fan power fraction $\dot{W} / \dot{W}_1$ when holding a fixed duct static-pressure setpoint $\Delta p_{\text{min}}$ at flow fraction $f = \dot{V}/\dot{V}_1$
> $$\frac{\dot{W}}{\dot{W}_1} = f\left[\frac{\Delta p_{\text{min}}}{\Delta p_1} + \left(1 - \frac{\Delta p_{\text{min}}}{\Delta p_1}\right)f^2\right]$$ where $\Delta p_1$ is design total pressure.

> [!question]- HSF9. Air power wasted $\Delta\dot{W}_{\text{waste}}$ across an outlet throttling damper at reduced flow $\dot{V}_2$
> $$\Delta\dot{W}_{\text{waste}} = \dot{V}_2\,\Delta p_{\text{damper}} = \dot{V}_2\,(\Delta p_{\text{fan}} - \Delta p_{\text{sys}})$$ with $\dot{V}_2$ in $\text{m}^3/\text{s}$, pressures in Pa, and $\Delta\dot{W}_{\text{waste}}$ in W.

> [!question]- HSF10. Induction ratio $\text{IR}$, total supply airflow, and room latent heat balance for a high-pressure air-water induction unit
> $$\text{IR} = \frac{\dot{V}_{\text{sec}}}{\dot{V}_{\text{pri}}}, \qquad \dot{V}_{\text{supply}} = \dot{V}_{\text{pri}}(1 + \text{IR}), \qquad \text{RLH} = 50\,(\text{cmm})_1\,(W_i - W_1)$$ with $\text{RLH}$ in kW, $(\text{cmm})_1$ in $\text{m}^3/\text{min}$, and $W$ in $\text{kg}_w/\text{kg}_{\text{d.a.}}$. Typical $\text{IR} = 3\text{ to }5$.

> [!question]- HSF11. Hydronic water flow rate equations in L/s and gpm, plus standard CHW and CW flow rules of thumb at $\Delta T = 10\ ^\circ\text{F}$
> $$\dot{V}_w\ [\text{L/s}] = \frac{\dot{Q}\ [\text{kW}]}{4.187\,\Delta T\ [\text{K}]}, \qquad \dot{V}_w\ [\text{gpm}] = \frac{\dot{Q}\ [\text{Btu/h}]}{500\,\Delta T\ [{}^\circ\text{F}]}$$ Standard rules at $10\ ^\circ\text{F}$ ($5.56\ ^\circ\text{C}$): $2.4\text{ gpm/TR}$ ($0.151\text{ L/(s}\cdot\text{TR)}$) for chilled water and $3.0\text{ gpm/TR}$ ($0.189\text{ L/(s}\cdot\text{TR)}$) for condenser water.

> [!question]- HSF12. Chiller condenser heat rejection $\dot{Q}_{\text{cond}}$ and AHRI Standard 550/590 IPLV formulas in $\text{kW/TR}$ and in $\text{COP}$
> $$\dot{Q}_{\text{cond}} = \dot{Q}_{\text{evap}} + \dot{W}_{\text{comp}} = \dot{Q}_{\text{evap}}\left(1 + \frac{1}{\text{COP}}\right)$$ $$\text{IPLV}_{\text{kW/TR}} = \frac{1}{\frac{0.01}{A} + \frac{0.42}{B} + \frac{0.45}{C} + \frac{0.12}{D}}, \qquad \text{IPLV}_{\text{COP}} = 0.01A + 0.42B + 0.45C + 0.12D$$ where $A, B, C, D$ are ratings at $100\%, 75\%, 50\%, 25\%$ load.


## Problems with fresh numbers

### HSP1

A building floor requires $\dot{Q} = 190\text{ kW}$ of sensible cooling. Compare an all-air supply duct ($\Delta T_a = 9.5\text{ K}$, $v_a = 5.5\text{ m/s}$, $\rho_a = 1.20\text{ kg/m}^3$, $c_{p,a} = 1.005\text{ kJ/(kg}\cdot\text{K)}$) against a chilled-water supply pipe ($\Delta T_w = 7.0\text{ K}$, $v_w = 2.50\text{ m/s}$, $\rho_w = 1{,}000\text{ kg/m}^3$, $c_{p,w} = 4.187\text{ kJ/(kg}\cdot\text{K)}$).

> [!question]- Part 1. Find the air volumetric flow rate $\dot{V}_a$ (in $\text{m}^3/\text{s}$) and equivalent round duct diameter $D_{\text{duct}}$ (in mm).
> **Hint**
>
> $\dot{V}_a = \dot{Q}/(\rho_a c_{p,a} \Delta T_a)$, $A_{\text{duct}} = \dot{V}_a/v_a$, $D = \sqrt{4A/\pi}$.
>
> **Work**
>
> $\dot{V}_a = 190/((1.20)(1.005)(9.5)) = 16.584\text{ m}^3/\text{s}$; $A_{\text{duct}} = 16.584/5.5 = 3.0152\text{ m}^2$; $D_{\text{duct}} = \sqrt{4(3.0152)/\pi} \times 1000 = 1,959.4\text{ mm}$
>
> **Answer:** $V_a = 16.58$ m^3/s; $D_duct = 1,959$ mm

> [!question]- Part 2. Find the chilled-water flow rate $\dot{V}_w$ (in L/s), equivalent pipe diameter $D_{\text{pipe}}$ (in mm), and duct-to-pipe area ratio $A_{\text{duct}}/A_{\text{pipe}}$.
> **Hint**
>
> $\dot{V}_w = \dot{Q}/(4.187\,\Delta T_w)$ in L/s; convert to $\text{m}^3/\text{s}$ before dividing by $v_w$.
>
> **Work**
>
> $\dot{V}_w = 190/((4.187)(7.0)) = 6.483\text{ L/s}$; $A_{\text{pipe}} = (6.483/1000)/2.50 = 0.002593\text{ m}^2$; $D_{\text{pipe}} = 57.5\text{ mm}$; ratio $= 3.0152/0.002593 = 1,162.8$
>
> **Answer:** $V_w = 6.483$ L/s; $D_pipe = 57.46$ mm; $A_duct/A_pipe = 1,163$

### HSP2

A commercial split air conditioner delivers $\dot{Q} = 4.0\text{ kW}$ of cooling while drawing $\dot{W}_{\text{elec}} = 0.85\text{ kW}$ of electrical power. It runs at that average draw for 12 h/day over 120 days/year at an electricity tariff of PHP 12.00/kWh. Use $1\text{ W} = 3.412\text{ Btu/h}$ and $1\text{ TR} = 3.516\text{ kW}$.

> [!question]- Part 1. Determine its $\text{COP}$, $\text{EER}$ in $\text{Btu/(W}\cdot\text{h)}$, and specific power in $\text{kW/TR}$.
> **Hint**
>
> $\text{COP} = \dot{Q}/\dot{W}_{\text{elec}}$, $\text{EER} = 3.412\,\text{COP}$, $\text{kW/TR} = 3.516/\text{COP}$.
>
> **Work**
>
> $\text{COP} = 4.0/0.85 = 4.706$; $\text{EER} = 3.412(4.706) = 16.06\text{ Btu/(W}\cdot\text{h)}$; $\text{kW/TR} = 3.516/4.706 = 0.747\text{ kW/TR}$
>
> **Answer:** $COP = 4.706$; $EER = 16.06$ Btu/(W*h); $kW/TR = 0.7471$ kW/TR

> [!question]- Part 2. Compute the annual electrical energy consumption (in kWh/yr) and annual operating cost (in PHP/yr).
> **Hint**
>
> $E_{\text{annual}} = \dot{W}_{\text{elec}} \cdot h_{\text{day}} \cdot d_{\text{yr}}$ and $\text{Cost} = E_{\text{annual}} \cdot \text{tariff}$.
>
> **Work**
>
> $E_{\text{annual}} = (0.85)(12)(120) = 1,224.0\text{ kWh/yr}$; $\text{Cost} = (1,224.0)(12.00) = 14,688\text{ PHP/yr}$
>
> **Answer:** $E_annual = 1,224.0$ kWh/yr; $Cost = 14,688$ PHP/yr

### HSP3

An AHU cooling coil handles $\dot{V} = 4400\text{ cfm}$ at a design face velocity of $v_f = 425\text{ fpm}$. A single row of finned tubing has a bypass factor of $\text{BF}_1 = 0.3000$, and the coil has $n = 3$ identical rows in series along the airflow.

> [!question]- Part 1. Find the required gross coil face area $A_f$ in $\text{ft}^2$.
> **Hint**
>
> $A_f = \dot{V}/v_f$ with $\dot{V}$ in cfm and $v_f$ in fpm.
>
> **Work**
>
> $A_f = 4400/425 = 10.35\text{ ft}^2$
>
> **Answer:** $A_f = 10.35$ ft^2

> [!question]- Part 2. Compute the overall $n$-row series bypass factor $\text{BF}_n$ and contact factor $\text{CF}_n$.
> **Hint**
>
> $\text{BF}_n = (\text{BF}_1)^n$ and $\text{CF}_n = 1 - \text{BF}_n$.
>
> **Work**
>
> $\text{BF}_n = (0.3000)^{ 3 } = 0.0270$; $\text{CF}_n = 1 - 0.0270 = 0.9730$
>
> **Answer:** $BF_n = 0.02700$; $CF_n = 0.9730$

### HSP4

A constant-air-volume (CAV) zone maintained at $t_i = 23.0\ ^\circ\text{C}$ has a design peak sensible load of $\dot{Q}_{s,\text{peak}} = 30.0\text{ kW}$ sized for a central cold-coil leaving temperature of $t_c = 13.0\ ^\circ\text{C}$. At part load, the zone sensible load drops to $\dot{Q}_{s,\text{part}} = 17.0\text{ kW}$. Use $c_{p,a} = 1.005\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- Part 1. Find the constant zone mass airflow $\dot{m}_z$ (in kg/s) and the required part-load supply temperature $t_s$ (in $^\circ\text{C}$).
> **Hint**
>
> $\dot{m}_z = \dot{Q}_{s,\text{peak}}/[c_{p,a}(t_i - t_c)]$ and $t_s = t_i - \dot{Q}_{s,\text{part}}/(\dot{m}_z c_{p,a})$.
>
> **Work**
>
> $\dot{m}_z = 30.0/((1.005)(23.0 - 13.0)) = 2.985\text{ kg/s}$; $t_s = 23.0 - 17.0/((2.985)(1.005)) = 17.33\ ^\circ\text{C}$
>
> **Answer:** $m_z = 2.985$ kg/s; $t_s = 17.33$ C

> [!question]- Part 2. In a terminal-reheat CAV system, find the reheat power wasted $\dot{Q}_{\text{reheat}}$ (in kW).
> **Hint**
>
> $\dot{Q}_{\text{reheat}} = \dot{m}_z c_{p,a}(t_s - t_c) = \dot{Q}_{s,\text{peak}} - \dot{Q}_{s,\text{part}}$.
>
> **Work**
>
> $\dot{Q}_{\text{reheat}} = 30.0 - 17.0 = 13.0\text{ kW}$
>
> **Answer:** $Q_reheat = 13.00$ kW

> [!question]- Part 3. If the zone instead uses a dual-duct CAV mixing box with hot deck $t_h = 40.0\ ^\circ\text{C}$ and cold deck $t_c = 13.0\ ^\circ\text{C}$, find the hot-deck mass flow $\dot{m}_h$ and cold-deck mass flow $\dot{m}_c$ (in kg/s).
> **Hint**
>
> $\dot{m}_h/\dot{m}_z = (t_s - t_c)/(t_h - t_c)$ and $\dot{m}_c = \dot{m}_z - \dot{m}_h$.
>
> **Work**
>
> $\dot{m}_h/\dot{m}_z = (17.33 - 13.0)/(40.0 - 13.0) = 0.160$; $\dot{m}_h = 0.479\text{ kg/s}$; $\dot{m}_c = 2.985 - 0.479 = 2.506\text{ kg/s}$
>
> **Answer:** $m_h = 0.4791$ kg/s; $m_c = 2.506$ kg/s

### HSP5

A duct system has a design total pressure loss of $\Delta p_1 = 420\text{ Pa}$ at $\dot{V}_1 = 4.2\text{ m}^3/\text{s}$ (parabolic resistance $\Delta p = R\dot{V}^2$). When a constant-speed outlet damper throttles flow down to $\dot{V}_2 = 3.15\text{ m}^3/\text{s}$, the fan curve produces $\Delta p_B = 344\text{ Pa}$.

> [!question]- Part 1. Compute the system resistance constant $R$ (in $\text{Pa}\cdot\text{s}^2/\text{m}^6$) and the unthrottled system pressure loss $\Delta p_C$ (in Pa) at $\dot{V}_2$.
> **Hint**
>
> $R = \Delta p_1 / \dot{V}_1^2$ and $\Delta p_C = R\dot{V}_2^2$.
>
> **Work**
>
> $R = 420/(4.2)^2 = 23.81\text{ Pa}\cdot\text{s}^2/\text{m}^6$; $\Delta p_C = (23.81)(3.15)^2 = 236.2\text{ Pa}$
>
> **Answer:** $R = 23.81$ Pa*s^2/m^6; $dp_C = 236.2$ Pa

> [!question]- Part 2. Find the pressure drop across the throttling damper $\Delta p_{\text{damper}}$ (in Pa) and the air power wasted $\Delta\dot{W}_{\text{waste}}$ (in W).
> **Hint**
>
> $\Delta p_{\text{damper}} = \Delta p_B - \Delta p_C$ and $\Delta\dot{W}_{\text{waste}} = \dot{V}_2\,\Delta p_{\text{damper}}$.
>
> **Work**
>
> $\Delta p_{\text{damper}} = 344 - 236.2 = 107.8\text{ Pa}$; $\Delta\dot{W}_{\text{waste}} = (3.15)(107.8) = 339.4\text{ W}$
>
> **Answer:** $dp_damper = 107.8$ Pa; $W_waste = 339.4$ W

### HSP6

An office floor VAV supply fan draws $\dot{W}_1 = 9.0\text{ kW}$ at design airflow $\dot{V}_1 = 7.0\text{ m}^3/\text{s}$. At part load, VAV boxes throttle total airflow down to $\dot{V}_2 = 5.60\text{ m}^3/\text{s}$ at constant supply air temperature.

> [!question]- Part 1. Under ideal VFD cube-law speed control, find the part-load fan power $\dot{W}_{\text{VFD,ideal}}$ and power saved (both in kW).
> **Hint**
>
> $f = \dot{V}_2/\dot{V}_1$, $\dot{W}_{\text{ideal}} = \dot{W}_1 f^3$, and $\text{Saved} = \dot{W}_1 - \dot{W}_{\text{ideal}}$.
>
> **Work**
>
> $f = 5.60/7.0 = 0.80$; $\dot{W}_{\text{ideal}} = (9.0)(0.80)^3 = 4.61\text{ kW}$; $\text{Saved} = 9.0 - 4.61 = 4.39\text{ kW}$
>
> **Answer:** $W_ideal = 4.608$ kW; $Saved_ideal = 4.392$ kW

> [!question]- Part 2. If the VFD instead holds a fixed duct static-pressure setpoint equal to 15% of design total pressure, find the fan power $\dot{W}_{\text{VFD,SP}}$ and power saved (both in kW).
> **Hint**
>
> $\dot{W}_{\text{SP}} = \dot{W}_1 f [p_{\text{frac}} + (1 - p_{\text{frac}}) f^2]$.
>
> **Work**
>
> $\dot{W}_{\text{SP}} = (9.0)(0.80)[0.15 + (1 - 0.15)(0.80)^2] = 5.00\text{ kW}$; $\text{Saved} = 9.0 - 5.00 = 4.00\text{ kW}$
>
> **Answer:** $W_SP = 4.997$ kW; $Saved_SP = 4.003$ kW

### HSP7

A central primary-air plant cools outdoor air ($h_o = 72.0\text{ kJ/kg}$) to primary air at $t_1 = 12.0\ ^\circ\text{C}$, $W_1 = 0.0072\text{ kg/kg}$, and $h_1 = 30.0\text{ kJ/kg}$. A room induction unit with induction ratio $\text{IR} = 5$ receives $(\text{cmm})_1 = 7\text{ cmm}$ of primary air and maintains the room at $t_i = 25.0\ ^\circ\text{C}$ using a sensible-only room coil. Room loads are $\text{RSH} = 8.5\text{ kW}$ and $\text{RLH} = 1.4\text{ kW}$. Use Arora standard air factors: $\text{RSH} = 0.0204(\text{cmm})\Delta t$, $\text{RLH} = 50(\text{cmm})_1(W_i - W_1)$, $\dot{Q} = 0.02(\text{cmm})\Delta h$.

> [!question]- Part 1. Find the total supply airflow $(\text{cmm})_s$ (in cmm) and supply air temperature $t_s$ (in $^\circ\text{C}$).
> **Hint**
>
> $(\text{cmm})_s = (\text{cmm})_1(1 + \text{IR})$ and $t_s = t_i - \text{RSH}/[0.0204(\text{cmm})_s]$.
>
> **Work**
>
> $(\text{cmm})_2 = (5)(7) = 35\text{ cmm}$; $(\text{cmm})_s = 7 + 35 = 42\text{ cmm}$; $t_s = 25.0 - 8.5/((0.0204)(42)) = 15.08\ ^\circ\text{C}$
>
> **Answer:** $cmm_s = 42.00$ cmm; $t_s = 15.08$ C

> [!question]- Part 2. Find the room humidity ratio $W_i$ (in kg/kg d.a.), the air temperature leaving the room coil $t_2$ (in $^\circ\text{C}$), and the central primary-air plant cooling load $\dot{Q}_{\text{central}}$ (in kW).
> **Hint**
>
> $W_i = W_1 + \text{RLH}/[50(\text{cmm})_1]$, $t_2 = [(\text{cmm})_s t_s - (\text{cmm})_1 t_1]/(\text{cmm})_2$, $\dot{Q}_{\text{central}} = 0.02(\text{cmm})_1(h_o - h_1)$.
>
> **Work**
>
> $W_i = 0.0072 + 1.4/(50 \times 7) = 0.0112\text{ kg/kg}$; $t_2 = ((42)(15.08) - (7)(12.0))/35 = 15.70\ ^\circ\text{C}$; $\dot{Q}_{\text{central}} = 0.02(7)(72.0 - 30.0) = 5.88\text{ kW}$
>
> **Answer:** $W_i = 0.01120$ kg/kg; $t_2 = 15.70$ C; $Q_central = 5.880$ kW

### HSP8

A $500\text{ TR}$ water-cooled centrifugal chiller has full-load $\text{COP} = 5.4$, supplies chilled water at $6.5\ ^\circ\text{C}$ with $\Delta T_{\text{CHW}} = 6.0\text{ K}$ (returning at $12.5\ ^\circ\text{C}$), and rejects heat to condenser water across $\Delta T_{\text{CW}} = 6.0\text{ K}$. Use $1\text{ TR} = 3.516\text{ kW}$ and $c_{p,w} = 4.187\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- Part 1. Find the evaporator load $\dot{Q}_{\text{evap}}$, compressor power $\dot{W}_{\text{comp}}$, and condenser heat rejection $\dot{Q}_{\text{cond}}$ (all in kW).
> **Hint**
>
> $\dot{Q}_{\text{evap}} = 3.516\,\text{TR}$, $\dot{W}_{\text{comp}} = \dot{Q}_{\text{evap}}/\text{COP}$, $\dot{Q}_{\text{cond}} = \dot{Q}_{\text{evap}} + \dot{W}_{\text{comp}}$.
>
> **Work**
>
> $\dot{Q}_{\text{evap}} = (500)(3.516) = 1,758.0\text{ kW}$; $\dot{W}_{\text{comp}} = 1,758.0/5.4 = 325.6\text{ kW}$; $\dot{Q}_{\text{cond}} = 1,758.0 + 325.6 = 2,083.6\text{ kW}$
>
> **Answer:** $Q_evap = 1,758.0$ kW; $W_comp = 325.6$ kW; $Q_cond = 2,083.6$ kW

> [!question]- Part 2. Find the chilled-water flow $\dot{V}_{\text{CHW}}$ and condenser-water flow $\dot{V}_{\text{CW}}$ (in L/s). In a primary-secondary loop where secondary flow drops to $45.5\text{ L/s}$ (still returning at $12.5\ ^\circ\text{C}$), find the chiller entering water temperature $T_{\text{EWT}}$ (in $^\circ\text{C}$).
> **Hint**
>
> $\dot{V}_w = \dot{Q}/(4.187\,\Delta T)$; $\dot{V}_{\text{bypass}} = \dot{V}_{\text{pri}} - \dot{V}_{\text{sec}}$; $T_{\text{EWT}} = (\dot{V}_{\text{sec}} T_{\text{CHWR}} + \dot{V}_{\text{bypass}} T_{\text{CHWS}})/\dot{V}_{\text{pri}}$.
>
> **Work**
>
> $\dot{V}_{\text{CHW}} = 1,758.0/(4.187 \times 6.0) = 69.98\text{ L/s}$; $\dot{V}_{\text{CW}} = 2,083.6/(4.187 \times 6.0) = 82.94\text{ L/s}$; $T_{\text{EWT}} = [(45.5)(12.5) + (24.48)(6.5)]/69.98 = 10.40\ ^\circ\text{C}$
>
> **Answer:** $V_CHW = 69.98$ L/s; $V_CW = 82.94$ L/s; $T_EWT = 10.40$ C

> [!question]- Part 3. Given AHRI 550/590 part-load ratings $A = 0.64$, $B = 0.54$, $C = 0.42$, and $D = 0.60\text{ kW/TR}$ at $100\%, 75\%, 50\%, 25\%$ load, compute the chiller's $\text{IPLV}$ (in kW/TR) and equivalent $\text{IPLV}_{\text{COP}}$.
> **Hint**
>
> Use the harmonic mean: $\text{IPLV} = 1/(0.01/A + 0.42/B + 0.45/C + 0.12/D)$, then $\text{IPLV}_{\text{COP}} = 3.516/\text{IPLV}$.
>
> **Work**
>
> $\text{IPLV} = 1/(0.01/0.64 + 0.42/0.54 + 0.45/0.42 + 0.12/0.60) = 0.484\text{ kW/TR}$; $\text{IPLV}_{\text{COP}} = 3.516/0.484 = 7.26$
>
> **Answer:** $IPLV = 0.4843$ kW/TR; $IPLV_COP = 7.260$


## Terms

> [!question]- HST1. Thermal distribution system
> The network of ducts, pipes, fans, pumps, coils, and terminal units that conveys cooling or heating from the central plant to conditioned spaces and returns warmed fluid to the plant; classified by ASHRAE into unitary/DX, all-air, all-water, and air-water.

> [!question]- HST2. Direct-expansion (DX) / unitary air conditioner
> A factory-assembled air conditioner (window, split, multi-split, packaged RTU, or VRF) whose refrigerant evaporator coil sits directly in the room airstream, eliminating any intermediate chilled-water loop.

> [!question]- HST3. Variable Refrigerant Flow (VRF / VRV) system
> A multi-zone DX system linking an inverter-driven variable-speed outdoor compressor bank to multiple indoor units via shared refrigerant headers and EEVs; 3-pipe heat-recovery VRF can cool one zone while simultaneously heating another.

> [!question]- HST4. Draw-through vs. blow-through AHU
> In a draw-through AHU, the supply fan sits downstream of the cooling coil so fan motor heat enters the supply air and adds to room sensible load. In a blow-through AHU, the fan sits upstream of the coil so the coil absorbs fan heat (required for dual-duct and multizone units).

> [!question]- HST5. Air-side economizer
> An AHU intake mixing assembly with three coordinated dampers (outdoor air, return air, and relief/exhaust) that brings in up to 100% outdoor air for free cooling whenever outdoor dry-bulb temperature or enthalpy is lower than return air.

> [!question]- HST6. Bucking (in CAV systems)
> Simultaneous cooling and heating of the same airstream (overcooling air at a central cold coil and then reheating it at a terminal coil or mixing it with a hot deck), which wastes energy at both the chiller and the heater.

> [!question]- HST7. Static-pressure reset (trim-and-respond control)
> A VAV building-automation strategy that lowers the duct static-pressure setpoint $\Delta p_{\text{min}}$ until the most-open VAV box damper sits near 85% to 90%, keeping VFD fan power close to the ideal cube law.

> [!question]- HST8. Dedicated Outdoor Air System (DOAS)
> A small central AHU that pre-cools and dehumidifies 100% outdoor ventilation air to room dew point before delivering it to rooms served by local fan-coil units, creating an air-water hybrid.

> [!question]- HST9. Hydraulic decoupler (bypass bridge)
> A short, near-zero-pressure-drop pipe connecting the chilled-water supply and return headers in a primary-secondary loop so constant-flow primary chiller pumps remain hydraulically independent of variable-flow VFD secondary building pumps.

> [!question]- HST10. Low-$\Delta T$ syndrome
> A central chilled-water plant fault in which chilled water returns colder than design (often caused by 3-way bypass valves or fouled coils), forcing the plant to pump excess water and stage extra chillers to meet load.


## Theory check

> [!question]- HSC1. Why do designers switch from all-air distribution to chilled-water hydronics in tall office towers?
> At equal $\Delta T$, liquid water carries about 3,470 times more thermal energy per unit volume than air. Even with air at twice the $\Delta T$ and three times the velocity, an air duct still needs roughly 580 times the cross-sectional area of a chilled-water pipe for the same cooling load.

> [!question]- HSC2. State the four Philippine ME board / PSME Code rules for window air-conditioning units.
> Slant the cabinet slightly toward the outside for condensate drainage; clean or replace filters semi-annually; install exhaust ducts discharging over corridors or sidewalks at least 2.10 m above the floor; size condensate drain piping at least 19 mm (3/4 in.) nominal.

> [!question]- HSC3. Why is cooling coil face velocity limited to $2.0\text{ to }2.5\text{ m/s}$ ($400\text{ to }500\text{ fpm}$), and how do series vs. parallel coils affect bypass factor?
> Higher face velocities strip condensed droplets off wet fins and blow water downstream (condensate carryover). Identical rows in series multiply as $\text{BF}_n = (\text{BF}_1)^n$, whereas identical coils placed in parallel side by side keep the same $\text{BF}$.

> [!question]- HSC4. In AHU face-and-bypass part-load control, which airstream must bypass the cooling coil, and what happens if mixed air is bypassed instead?
> Only recirculated return air may bypass the cooling coil, forcing 100% of outdoor ventilation air through the cold coil. Bypassing mixed air sends humid outdoor air straight into the supply fan and drives room relative humidity upward.

> [!question]- HSC5. How do the hot-air and cold-air dampers move in a dual-duct CAV mixing box, and why does the system waste energy at part load?
> Both dampers are mechanically linked on one actuator so hot airflow varies inversely with cold airflow, keeping total zone volume constant. Mixing cooled cold-deck air with heated hot-deck air creates simultaneous cooling and heating (mixing loss).

> [!question]- HSC6. Why cannot a VAV terminal box close completely to 0% airflow during occupied hours, and what is the typical minimum stop?
> A VAV box holds a minimum stop of 20% to 30% of design airflow. Closing further starves occupants of ASHRAE 62.1 ventilation air and drops diffuser discharge velocity so cold $13\ ^\circ\text{C}$ supply air loses Coanda ceiling attachment and dumps onto occupants.

> [!question]- HSC7. In a high-pressure air-water induction unit, where is the room latent heat load removed, and why are 3-pipe FCU systems obsolete?
> All room latent moisture is removed at the central primary-air plant so the room coil stays dry (sensible cooling only, no room condensate pan). Three-pipe FCU systems are obsolete because mixing chilled and hot return water in one common return header wastes energy at both chiller and boiler.

> [!question]- HSC8. In a primary-secondary chilled-water loop, what does upward flow through the hydraulic decoupler (return header to supply header) indicate, and what action is required?
> Upward flow means secondary building demand exceeds primary chiller flow ($\dot{V}_{\text{sec}} > \dot{V}_{\text{pri}}$), so warm return water is blending into the supply header and raising supply temperature. The plant must stage on an additional chiller and its primary pump.
