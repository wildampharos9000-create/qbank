---
type: drill-set
generated: drill_to_md
drill: ref-vapor-compression-refrigeration
area: Power and Industrial Plant Engineering (PIPE)
subject: Refrigeration Systems
semester: 3rd Year - 2nd Semester
topic: "Vapor Compression Refrigeration"
companion: "[[Vapor Compression Refrigeration - Reviewer]]"
tags:
  - drill
---
# Vapor Compression Refrigeration - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Vapor Compression Refrigeration - Reviewer]].

## Formulas from memory

> [!question]- VCR1F1. Standard vapor-compression refrigerating effect (RE), capacity $Q_A$, and tonnage (TR)
> $$\text{RE} = h_1 - h_4, \qquad Q_A = m(h_1 - h_4), \qquad \text{TR} = \frac{Q_A}{3.516}$$ with $m$ in $\text{kg/s}$, $h$ in $\text{kJ/kg}$, $Q_A$ in $\text{kW}$, and $1\text{ TR} = 3.516\text{ kW} = 12{,}000\text{ Btu/h} = 211\text{ kJ/min}$.

> [!question]- VCR1F2. Compressor work $W_c$, condenser heat rejected $Q_R$, and Coefficient of Performance (COP) for the simple cycle
> $$W_c = m(h_2 - h_1), \qquad Q_R = m(h_2 - h_3) = Q_A + W_c, \qquad \text{COP} = \frac{Q_A}{W_c} = \frac{h_1 - h_4}{h_2 - h_1}$$

> [!question]- VCR1F3. Throttling relation across the expansion valve and flash-gas quality $x$ after expansion
> $$h_4 = h_3 = h_f + x h_{fg} \implies x = \frac{h_3 - h_f}{h_{fg}}$$ where $h_f$ and $h_{fg}$ are evaluated at the evaporator pressure.

> [!question]- VCR1F4. Power per ton of refrigeration, power per kW of cooling, and mass flow per ton
> $$\frac{W_c}{\text{TR}} = \frac{3.516}{\text{COP}}\text{ kW/TR}, \qquad P_{\text{kW}} = \frac{1}{\text{COP}}\text{ kW/kW}, \qquad m' = \frac{211}{h_1 - h_4}\text{ kg/(min}\cdot\text{TR)}$$

> [!question]- VCR1F5. Water-side heat balance for chilled water or condenser cooling water and $^\circ\text{F}$ to $^\circ\text{C}$ temperature-difference conversion
> $$Q = m_w c_p \Delta t, \qquad \Delta t\,(^\circ\text{C}) = \frac{5}{9}\Delta t\,(^\circ\text{F})$$ with $c_p = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $1\text{ L water} = 1\text{ kg}$, and $1\text{ gal} = 3.785\text{ L}$.

> [!question]- VCR1F6. Reversed Carnot COP for a refrigerator and for a heat pump
> $$\text{COP}_R = \frac{Q_L}{W} = \frac{T_L}{T_H - T_L}, \qquad \text{COP}_{\text{HP}} = \frac{Q_H}{W} = \frac{T_H}{T_H - T_L} = \text{COP}_R + 1$$ with $T_L$ and $T_H$ in absolute temperature (K).

> [!question]- VCR1F7. Entropy form of heat absorbed, heat rejected, and work for a reversed Carnot cycle
> $$Q_L = T_L(s_1 - s_4), \qquad Q_H = T_H(s_1 - s_4), \qquad W = (T_H - T_L)(s_1 - s_4)$$

> [!question]- VCR1F8. Piston displacement $V_D$ and suction volume flow rate $V_1'$ of a reciprocating compressor
> $$V_D = \frac{\pi D^2}{4} L N n \quad (\times 2\text{ if double-acting}), \qquad V_1' = m v_1$$ with bore $D$ and stroke $L$ in m, speed $N$ in rpm (giving $V_D$ in $\text{m}^3/\text{min}$), and $n$ cylinders.

> [!question]- VCR1F9. Actual volumetric efficiency $e_{va}$ and clearance volumetric efficiency $e_{vc}$ (pressure-ratio and specific-volume forms)
> $$e_{va} = \frac{V_1'}{V_D}, \qquad e_{vc} = 1 + c - c\left(\frac{P_2}{P_1}\right)^{1/k} = 1 + c - c\frac{v_1}{v_2}$$ where $c = V_{\text{clearance}}/V_D$ is the clearance factor.

> [!question]- VCR1F10. Speed scaling relation for a reciprocating compressor at constant cooling capacity and constant suction state/volumetric efficiency
> $$\frac{m}{N} = \frac{m'}{N'} \implies N' = N \frac{m'}{m} = N \frac{h_1 - h_4}{h_1 - h_{4'}}$$ Higher condensing pressure lowers RE, raising mass flow $m'$ and required speed $N'$.

> [!question]- VCR1F11. Subcooled cycle COP and superheated cycle COP (with useful cooling)
> $$\text{COP}_{\text{sub}} = \frac{h_1 - h_{4'}}{h_2 - h_1}, \qquad \text{COP}_{\text{sup, useful}} = \frac{h_{1'} - h_4}{h_{2'} - h_{1'}}$$ If superheating gives no useful cooling, $\text{RE} = h_1 - h_4$ remains unchanged.

> [!question]- VCR1F12. Three-stage product freezing load $Q$ from initial temperature $t_1$ above freezing to final temperature $t_2$ below freezing point $t_f$
> $$Q = m\left[c_1(t_1 - t_f) + L + c_2(t_f - t_2)\right]$$ For water/ice: $c_1 = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $L = 335\text{ kJ/kg}$ ($144\text{ Btu/lb}$), and $c_{\text{ice}} = 2.09\text{ kJ/(kg}\cdot\text{K)}$.


## Problems with fresh numbers

### VCR1P1

A 120 TR simple vapor-compression ammonia plant operates with compressor suction enthalpy $h_1 = 1435\text{ kJ/kg}$ (saturated vapor), condenser entrance enthalpy $h_2 = 1665\text{ kJ/kg}$, and condenser exit enthalpy $h_3 = 380\text{ kJ/kg}$. At the evaporator pressure, saturated liquid enthalpy is $h_f = 145\text{ kJ/kg}$.

> [!question]- Part 1. Find the cycle COP and the flash-gas quality $x_4$ after the expansion valve (in %).
> **Hint**
>
> $\text{COP} = (h_1 - h_3)/(h_2 - h_1)$ and $x_4 = (h_3 - h_f)/(h_1 - h_f)$.
>
> **Work**
>
> $\text{RE} = 1435 - 380 = 1,055.0\text{ kJ/kg}$, $\text{COP} = 1,055.0/(1665 - 1435) = 4.587$. $x_4 = (380 - 145)/(1435 - 145) \times 100 = 18.22\%$.
>
> **Answer:** $COP = 4.587$; $x_4 = 18.22$ %

> [!question]- Part 2. Find the refrigerant mass flow rate $m$ (kg/s), compressor work $W_c$ (kW), and heat rejected $Q_R$ (kW).
> **Hint**
>
> $Q_A = \text{TR}(3.516)$, $m = Q_A/(h_1 - h_3)$, $W_c = m(h_2 - h_1)$, and $Q_R = Q_A + W_c$.
>
> **Work**
>
> $Q_A = 120(3.516) = 421.92\text{ kW}$, $m = 421.92/1,055.0 = 0.3999\text{ kg/s}$, $W_c = 0.3999(1665 - 1435) = 91.98\text{ kW}$, $Q_R = 421.92 + 91.98 = 513.90\text{ kW}$.
>
> **Answer:** $m = 0.3999$ kg/s; $W_c = 91.98$ kW; $Q_R = 513.90$ kW

### VCR1P2

A 70 TR refrigeration system has a refrigerant-side COP of 4.6 and an actual compressor power input of 0.95 kW per ton of refrigeration.

> [!question]- Part 1. Find the work done on the refrigerant in kW and in hp ($1\text{ hp} = 0.746\text{ kW}$).
> **Hint**
>
> $W_{\text{ref}} = \text{TR}(3.516)/\text{COP}$ and $\text{hp} = \text{kW}/0.746$.
>
> **Work**
>
> $Q_A = 70(3.516) = 246.12\text{ kW}$, $W_{\text{ref}} = 246.12/4.6 = 53.50\text{ kW} = 53.50/0.746 = 71.72\text{ hp}$.
>
> **Answer:** $W_ref = 53.50$ kW; $W_ref (hp) = 71.72$ hp

> [!question]- Part 2. Find the compressor efficiency $\eta_c$ (%) and the heat rejected by the condenser $Q_R$ (kW).
> **Hint**
>
> $\eta_c = W_{\text{ref}} / P_{\text{in}}$ and $Q_R = Q_A + W_{\text{ref}}$.
>
> **Work**
>
> $P_{\text{in}} = 0.95(70) = 66.50\text{ kW}$, $\eta_c = (53.50/66.50)\times 100 = 80.46\%$, $Q_R = 246.12 + 53.50 = 299.62\text{ kW}$.
>
> **Answer:** $eta_c = 80.46$ %; $Q_R = 299.62$ kW

### VCR1P3

A water chiller cools 60 gal/min of water ($1\text{ gal} = 3.785\text{ L}$, $c_p = 4.187\text{ kJ/(kg}\cdot\text{K)}$) from 19 $^\circ\text{C}$ to 5 $^\circ\text{C}$. The refrigeration cycle has a COP of 3.75, and its water-cooled condenser uses 12 L/s of cooling water entering at 26 $^\circ\text{C}$.

> [!question]- Part 1. Find the cooling capacity $Q_A$ in kW and in TR.
> **Hint**
>
> Convert gpm to kg/s using $\text{gpm} \times 3.785/60$, then $Q_A = m_w c_p (t_{\text{in}} - t_{\text{out}})$.
>
> **Work**
>
> $m_w = 60(3.785)/60 = 3.785\text{ kg/s}$, $Q_A = 3.785(4.187)(19 - 5) = 221.87\text{ kW}$, $\text{TR} = 221.87/3.516 = 63.10\text{ TR}$.
>
> **Answer:** $Q_A = 221.87$ kW; $TR = 63.10$ TR

> [!question]- Part 2. Find the condenser heat rejected $Q_R$ (kW) and the cooling-water outlet temperature $t_{\text{cw,out}}$ ($^\circ\text{C}$).
> **Hint**
>
> $Q_R = Q_A(1 + 1/\text{COP})$ and $t_{\text{cw,out}} = t_{\text{cw,in}} + Q_R/(m_{cw} c_p)$.
>
> **Work**
>
> $Q_R = 221.87(1 + 1/3.75) = 281.03\text{ kW}$, $t_{\text{cw,out}} = 26 + 281.03/(12 \times 4.187) = 31.59\ ^\circ\text{C}$.
>
> **Answer:** $Q_R = 281.03$ kW; $t_cw,out = 31.59$ degC

### VCR1P4

A reversed Carnot refrigeration plant is driven by 35 hp ($1\text{ hp} = 0.746\text{ kW}$) and operates between 3 $^\circ\text{C}$ and 32 $^\circ\text{C}$ (use $T = t + 273$).

> [!question]- Part 1. Find the Carnot refrigerator COP ($\text{COP}_R$) and heat pump COP ($\text{COP}_{\text{HP}}$).
> **Hint**
>
> $\text{COP}_R = T_L/(T_H - T_L)$ and $\text{COP}_{\text{HP}} = \text{COP}_R + 1$.
>
> **Work**
>
> $T_L = 3 + 273 = 276\text{ K}$, $T_H = 32 + 273 = 305\text{ K}$. $\text{COP}_R = 276/(305 - 276) = 9.517$, $\text{COP}_{\text{HP}} = 9.517 + 1 = 10.517$.
>
> **Answer:** $COP_R = 9.517$; $COP_HP = 10.517$

> [!question]- Part 2. Find the refrigerating capacity in TR and the condenser heat rejection $Q_H$ in kW.
> **Hint**
>
> $W = \text{hp}(0.746)$, $Q_A = \text{COP}_R \cdot W$, $\text{TR} = Q_A/3.516$, and $Q_H = Q_A + W$.
>
> **Work**
>
> $W = 35(0.746) = 26.11\text{ kW}$, $Q_A = 9.517(26.11) = 248.50\text{ kW}$, $\text{TR} = 248.50/3.516 = 70.68\text{ TR}$, $Q_H = 248.50 + 26.11 = 274.61\text{ kW}$.
>
> **Answer:** $TR = 70.68$ TR; $Q_H = 274.61$ kW

### VCR1P5

A single-acting, 8-cylinder ammonia compressor with bore equal to stroke ($L = D$) runs at 1200 rpm and handles 400 kg/h of vapor. Suction specific volume is $v_1 = 0.49\text{ m}^3/\text{kg}$, discharge specific volume is $v_2 = 0.1531\text{ m}^3/\text{kg}$, and the clearance volumetric efficiency is 72%.

> [!question]- Part 1. Find the percent clearance $c$ (%).
> **Hint**
>
> Solve $e_v = 1 + c - c(v_1/v_2)$ for $c$.
>
> **Work**
>
> $c = (1 - 0.72)/(0.49/0.1531 - 1) \times 100 = 12.72\%$.
>
> **Answer:** $c = 12.72$ %

> [!question]- Part 2. Find the piston displacement $V_D$ ($\text{m}^3/\text{min}$) and the cylinder bore $D$ (mm).
> **Hint**
>
> $V_1' = (m_h/60)v_1$, $V_D = V_1'/e_v$, and $V_D = (\pi/4)D^3 N n$.
>
> **Work**
>
> $V_1' = (400/60)(0.49) = 3.267\text{ m}^3/\text{min}$, $V_D = 3.267/0.72 = 4.537\text{ m}^3/\text{min}$, $D = [4.537/((\pi/4)(1200)(8))]^{1/3} = 0.0844\text{ m} = 84.4\text{ mm}$.
>
> **Answer:** $V_D = 4.537$ m^3/min; $D = 84.42$ mm

### VCR1P6

A reciprocating compressor delivers 70 kW of refrigeration at 900 rpm with suction vapor enthalpy $h_1 = 184\text{ kJ/kg}$ and condenser saturated-liquid enthalpy $h_{f1} = 88\text{ kJ/kg}$. When the condensing pressure rises, the condenser exit enthalpy increases to $h_{f2} = 95\text{ kJ/kg}$ while the suction state and volumetric efficiency stay unchanged.

> [!question]- Part 1. Find the initial refrigerant mass flow $m_1$ and the new mass flow $m_2$ (kg/s) needed for the same capacity.
> **Hint**
>
> $m = Q_A / (h_1 - h_f)$ for each condensing pressure.
>
> **Work**
>
> $m_1 = 70/(184 - 88) = 0.7292\text{ kg/s}$, $m_2 = 70/(184 - 95) = 0.7865\text{ kg/s}$.
>
> **Answer:** $m_1 = 0.7292$ kg/s; $m_2 = 0.7865$ kg/s

> [!question]- Part 2. Find the required new compressor speed $N_2$ (rpm).
> **Hint**
>
> At constant suction state and $e_v$, $m/N = m'/N'$.
>
> **Work**
>
> $N_2 = 900(0.7865/0.7292) = 970.8\text{ rpm}$.
>
> **Answer:** $N_2 = 970.8$ rpm

### VCR1P7

A twin-cylinder ($n = 2$), single-acting ammonia compressor with bore-to-stroke ratio $D/L = 0.90$ and 5% clearance runs at 900 rpm to meet a 140 kW cooling load. With subcooling and superheating, the cycle properties are $h_1 = 1475\text{ kJ/kg}$, $h_2 = 1700\text{ kJ/kg}$, $h_3 = h_4 = 365\text{ kJ/kg}$, $v_1 = 0.48\text{ m}^3/\text{kg}$, and $v_2 = 0.14\text{ m}^3/\text{kg}$.

> [!question]- Part 1. Find the clearance volumetric efficiency $e_v$ (%) and piston displacement $V_D$ ($\text{m}^3/\text{min}$).
> **Hint**
>
> $m = Q_A/(h_1 - h_3)$, $V_1' = 60 m v_1$, $e_v = 1 + c - c(v_1/v_2)$, and $V_D = V_1'/e_v$.
>
> **Work**
>
> $m = 140/(1475 - 365) = 0.1261\text{ kg/s}$, $V_1' = 0.1261(0.48)(60) = 3.632\text{ m}^3/\text{min}$, $e_v = 1 + 0.05 - 0.05(0.48/0.14) = 0.8786$ ($87.86\%$), $V_D = 3.632/0.8786 = 4.134\text{ m}^3/\text{min}$.
>
> **Answer:** $e_v = 87.86$ %; $V_D = 4.134$ m^3/min

> [!question]- Part 2. Find the bore $D$ and stroke $L$ in mm.
> **Hint**
>
> Substitute $L = D/r$ into $V_D = (\pi/4)D^2 L N n$.
>
> **Work**
>
> $D = [4.134(0.90)/((\pi/4)(900)(2))]^{1/3} = 0.1381\text{ m} = 138.1\text{ mm}$, $L = 138.1/0.90 = 153.4\text{ mm}$.
>
> **Answer:** $D = 138.1$ mm; $L = 153.4$ mm

> [!question]- Part 3. Find the compressor power $W_c$ (kW) and cycle COP.
> **Hint**
>
> $W_c = m(h_2 - h_1)$ and $\text{COP} = Q_A / W_c$.
>
> **Work**
>
> $W_c = 0.1261(1700 - 1475) = 28.38\text{ kW}$, $\text{COP} = 140/28.38 = 4.93$.
>
> **Answer:** $W_c = 28.38$ kW; $COP = 4.933$

### VCR1P8

An ammonia ice plant makes 24 short tons of ice per 24-hour day (1 short ton = 907 kg) at -15 $^\circ\text{C}$ from water at 26 $^\circ\text{C}$, with 10% miscellaneous losses. Use $c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $L = 335\text{ kJ/kg}$, and $c_{\text{ice}} = 2.09\text{ kJ/(kg}\cdot\text{K)}$. The ammonia cycle has $h_1 = 1450\text{ kJ/kg}$, $h_2 = 1765\text{ kJ/kg}$, and $h_3 = h_4 = 350\text{ kJ/kg}$.

> [!question]- Part 1. Find the heat removed per kg of ice $q$ (kJ/kg) and the required plant capacity in TR.
> **Hint**
>
> $q = c_w(t_w - 0) + L + c_{\text{ice}}(0 - t_{\text{ice}})$, then scale by $m_{\text{ice}}$ and $(1 + \text{loss})$.
>
> **Work**
>
> $q = 4.187(26) + 335 + 2.09(15) = 475.21\text{ kJ/kg}$. $m_{\text{ice}} = 24(907)/86400 = 0.2519\text{ kg/s}$. $Q_A = 0.2519(475.21)(1 + 10/100) = 131.70\text{ kW}$, $\text{TR} = 131.70/3.516 = 37.46\text{ TR}$.
>
> **Answer:** $q = 475.21$ kJ/kg; $TR = 37.46$ TR

> [!question]- Part 2. Find the ammonia mass flow rate $m_{\text{ref}}$ (kg/s) and compressor power $W_c$ (kW).
> **Hint**
>
> $m_{\text{ref}} = Q_A / (h_1 - h_3)$ and $W_c = m_{\text{ref}}(h_2 - h_1)$.
>
> **Work**
>
> $m_{\text{ref}} = 131.70/(1450 - 350) = 0.1197\text{ kg/s}$, $W_c = 0.1197(1765 - 1450) = 37.71\text{ kW}$.
>
> **Answer:** $m_ref = 0.1197$ kg/s; $W_c = 37.71$ kW


## Terms

> [!question]- VCR1T1. Refrigeration
> The process of removing heat from a space or substance to keep it below the surrounding temperature.

> [!question]- VCR1T2. Compressor (and its three main types)
> The heart of the vapor-compression system that raises low-pressure vapor from the evaporator to condenser pressure. Reciprocating and rotary compressors are positive-displacement machines, while centrifugal compressors act by centrifugal force.

> [!question]- VCR1T3. Condenser
> A heat exchanger that receives superheated discharge vapor from the compressor, removes its superheat, and liquefies it by rejecting heat to air or water.

> [!question]- VCR1T4. Expansion valve
> The throttling device that drops liquid refrigerant pressure from condenser pressure to evaporator pressure at constant enthalpy ($h_4 = h_3$) and meters flow into the evaporator.

> [!question]- VCR1T5. Evaporator
> A heat exchanger in which the cold boiling refrigerant absorbs heat from the air, water, brine, or product being cooled.

> [!question]- VCR1T6. Ton of refrigeration (TR)
> The rate of heat removal needed to freeze 1 short ton (2000 lb or 907 kg) of water at $0\ ^\circ\text{C}$ in 24 hours: $3.516\text{ kW} = 12{,}000\text{ Btu/h} = 211\text{ kJ/min}$.

> [!question]- VCR1T7. Quality after expansion ($x$)
> The mass fraction of liquid refrigerant that flashes into vapor during constant-enthalpy throttling through the expansion valve, $x = (h_3 - h_f)/h_{fg}$.

> [!question]- VCR1T8. Condenser approach
> The temperature difference between the condensing refrigerant temperature and the leaving cooling-water temperature ($t_{\text{cond}} = t_{\text{out}} + \text{approach}$).

> [!question]- VCR1T9. Subcooling
> Cooling liquid refrigerant below its saturation temperature before the expansion valve; it increases refrigerating effect and COP while reducing liquid-line flashing.

> [!question]- VCR1T10. Clearance factor ($c$)
> The ratio of cylinder clearance volume to piston displacement ($c = V_{\text{clearance}}/V_D$), which causes re-expansion of trapped high-pressure vapor and lowers volumetric efficiency.


## Theory check

> [!question]- VCR1C1. Name the four processes of the standard (simple) vapor-compression cycle in order from state 1 to state 4.
> 1 to 2: reversible adiabatic (isentropic) compression from saturated vapor to condenser pressure; 2 to 3: constant-pressure desuperheating and condensation to saturated liquid; 3 to 4: irreversible constant-enthalpy throttling; 4 to 1: constant-pressure evaporation to saturated vapor.

> [!question]- VCR1C2. Why is $h_4 = h_3$ across the expansion valve, and is this process reversible?
> The expansion valve is an adiabatic throttle with zero shaft work and negligible kinetic-energy change, so enthalpy stays constant ($h_4 = h_3$). It is irreversible ($s_4 > s_3$).

> [!question]- VCR1C3. For the same temperature limits $T_L$ and $T_H$, why is the reversed Carnot heat pump COP always 1 greater than the refrigerator COP?
> By the First Law, $Q_H = Q_L + W$. Dividing both sides by $W$ gives $\text{COP}_{\text{HP}} = Q_H/W = Q_L/W + 1 = \text{COP}_R + 1$.

> [!question]- VCR1C4. How does liquid subcooling affect refrigerating effect, compressor work per kg, and COP?
> Subcooling lowers $h_3 = h_4$, which raises refrigerating effect ($h_1 - h_{4'}$). Because compressor suction state 1 is unchanged, work per kg ($h_2 - h_1$) stays the same, so COP increases.

> [!question]- VCR1C5. Contrast suction-vapor superheating with useful cooling against superheating without useful cooling.
> With useful cooling (inside the refrigerated space), RE rises, but compressor work per kg and suction specific volume also rise, reducing capacity per unit displacement. Without useful cooling (picked up in the suction line outside the space), RE does not increase at all, so both capacity and COP drop.

> [!question]- VCR1C6. If condenser pressure rises while cooling capacity, suction state, and volumetric efficiency stay fixed, must the compressor speed up or slow down?
> It must speed up. Higher condensing pressure raises $h_3 = h_4$, lowering refrigerating effect ($h_1 - h_4$), so more refrigerant mass flow is needed for the same capacity.

> [!question]- VCR1C7. Why does 1 ton of refrigeration equal $3.516\text{ kW}$, and what mass does '20 tons of ice per day' represent on Philippine ME board problems?
> Freezing 1 short ton ($2000\text{ lb} = 907\text{ kg}$) of water at $0\ ^\circ\text{C}$ ($L = 144\text{ Btu/lb}$) in 24 hours takes $12{,}000\text{ Btu/h} = 3.516\text{ kW}$. Thus 20 tons of ice per day means $20 \times 907 = 18{,}140\text{ kg/day}$.

> [!question]- VCR1C8. How do you convert a condenser or evaporator temperature difference of $18\ ^\circ\text{F}$ into $^\circ\text{C}$?
> Multiply by $5/9$ only, with no 32 offset: $18 \times (5/9) = 10\ ^\circ\text{C}$.
