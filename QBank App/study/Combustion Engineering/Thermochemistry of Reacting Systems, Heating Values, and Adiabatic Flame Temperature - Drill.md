---
type: drill-set
generated: drill_to_md
drill: comb-thermochemistry-of-reacting-systems
area: Power and Industrial Plant Engineering (PIPE)
subject: Combustion Engineering
semester: 3rd Year - 2nd Semester
topic: "Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature"
companion: "[[Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature - Reviewer]]"
tags:
  - drill
---
# Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature - Reviewer]].

## Formulas from memory

> [!question]- TCF1. Total molar enthalpy of a reacting species $i$ at temperature $T$ relative to the standard reference state ($25\ ^\circ\text{C}$, $1\ \text{atm}$)
> $$\bar{h}_{\text{total},i}(T) = \bar{h}_{f,i}^\circ + \left(\bar{h}_i(T) - \bar{h}_i^\circ\right) \quad [\text{kJ/kmol}]$$ where $\bar{h}_{f,i}^\circ$ is the enthalpy of formation at $298.15\ \text{K}$ and $\bar{h}_i(T) - \bar{h}_i^\circ$ is the sensible enthalpy change above $298\ \text{K}$.

> [!question]- TCF2. Enthalpy of reaction ($\bar{h}_R$) and enthalpy of combustion ($\bar{h}_C$) at the standard reference state ($25\ ^\circ\text{C}$, $1\ \text{atm}$)
> $$\bar{h}_R = \bar{h}_C = H_{\text{prod}} - H_{\text{react}} = \sum N_p \bar{h}_{f,p}^\circ - \sum N_r \bar{h}_{f,r}^\circ \quad [\text{kJ/kmol fuel}]$$ Negative for exothermic combustion; heating value equals $|\bar{h}_C| / M_{\text{fuel}}$ in $\text{kJ/kg}$.

> [!question]- TCF3. Relation between Higher Heating Value (HHV, $Q_h$) and Lower Heating Value (LHV, $Q_L$) in terms of water formed per kg fuel
> $$\text{HHV} = \text{LHV} + m_w h_{fg,\text{H}_2\text{O}}, \qquad Q_L = Q_h - 2442(9H + M) \quad [\text{kJ/kg}]$$ where $m_w = 9H + M$ (mass fractions of fuel hydrogen $H$ and moisture $M$) and $h_{fg,\text{H}_2\text{O}} = 2442\ \text{kJ/kg}$ ($44{,}010\ \text{kJ/kmol}$) at $25\ ^\circ\text{C}$.

> [!question]- TCF4. Relation between constant-pressure enthalpy of reaction ($\Delta H_R$) and constant-volume internal energy of reaction ($\Delta U_R$) in bomb calorimetry
> $$\Delta H_R = \Delta U_R + \Delta n_{\text{gas}} R_u T \quad [\text{kJ/kmol}]$$ where $\Delta n_{\text{gas}} = N_{p,\text{gas}} - N_{r,\text{gas}}$ counts gaseous moles only and $R_u = 8.31447\ \text{kJ/(kmol}\cdot\text{K)}$.

> [!question]- TCF5. Dulong's empirical formula for the higher heating value ($Q_h$) of coal from ultimate analysis mass fractions ($C, H, O, S$)
> $$Q_h = 33{,}820\,C + 144{,}212\left(H - \frac{O}{8}\right) + 9{,}304\,S \quad [\text{kJ/kg}]$$ with $C, H, O, S$ entered as decimal mass fractions.

> [!question]- TCF6. ASME (${}^\circ\text{API}$) and U.S. Bureau of Standards (SG) empirical HHV formulas for petroleum fuel oils, plus the petroleum hydrogen approximation
> ASME: $$Q_h = 41{,}130 + 139.6({}^\circ\text{API}) \quad [\text{kJ/kg}]$$ Bureau of Standards: $$Q_h = 51{,}716 - 8{,}793.8(\text{SG})^2 \quad [\text{kJ/kg}]$$ with petroleum hydrogen percent $H_2 = 26 - 15(\text{SG})\%$ and $\text{SG} = 141.5 / (131.5 + {}^\circ\text{API})$.

> [!question]- TCF7. General First-Law steady-flow energy balance for a reacting system per kmol of fuel
> $$Q - W = \sum N_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_p - \sum N_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ\right)_r \quad [\text{kJ/kmol fuel}]$$

> [!question]- TCF8. Steady-flow reacting energy balance using $\bar{h}_C^\circ$ (complete combustion only) and heat output rate $\dot{Q}_{\text{out}}$ for a work-free combustor
> $$Q - W = \bar{h}_C^\circ + \sum N_p(\bar{h} - \bar{h}^\circ)_p - \sum N_r(\bar{h} - \bar{h}^\circ)_r$$ For $W = 0$: $$Q_{\text{out}} = H_{\text{react}} - H_{\text{prod}}, \qquad \dot{Q}_{\text{out}} = \dot{m}_{\text{fuel}}\left(\frac{Q_{\text{out}}}{M_{\text{fuel}}}\right) \quad [\text{kW}]$$

> [!question]- TCF9. Closed-system (constant-volume) reacting First-Law energy balance and rigid-vessel final pressure $P_2$
> $$Q - W = \sum N_p \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - P\bar{v}\right)_p - \sum N_r \left(\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ - P\bar{v}\right)_r$$ Replace $P\bar{v} = R_u T$ for ideal gases and drop $P\bar{v}$ for solids/liquids. Rigid-vessel final pressure: $$P_2 = P_1\left(\frac{N_{p,\text{gas}}}{N_{r,\text{gas}}}\right)\left(\frac{T_2}{T_1}\right)$$

> [!question]- TCF10. Adiabatic flame temperature ($T_{\text{ad}}$) energy balance for steady-flow vs. constant-volume combustion and the linear table-interpolation formula
> Steady flow (constant $P$): $H_{\text{prod}}(T_{\text{ad}}) = H_{\text{react}}$. Closed rigid vessel (constant $V$): $U_{\text{prod}}(T_{\text{ad},v}) = U_{\text{react}}$. Linear interpolation between bracketing rows $T_1$ and $T_2$: $$T_{\text{ad}} = T_1 + \frac{\text{RHS} - S(T_1)}{S(T_2) - S(T_1)}(T_2 - T_1)$$

> [!question]- TCF11. Absolute molar entropy of component $i$ in an ideal-gas mixture at temperature $T$ and total mixture pressure $P_m$
> $$\bar{s}_i(T, P_i) = \bar{s}_i^\circ(T, P_0) - R_u \ln\left(\frac{y_i P_m}{P_0}\right) \quad [\text{kJ/(kmol}\cdot\text{K)}]$$ where $y_i = N_i / N_{\text{mix}}$ is the mole fraction and $P_0 = 1\ \text{atm}$.

> [!question]- TCF12. Entropy generation ($S_{\text{gen}}$), exergy destruction ($X_{\text{destroyed}}$), and isothermal standard reversible work ($W_{\text{rev}}$) for a reacting system
> $$S_{\text{gen}} = S_{\text{prod}} - S_{\text{react}} - \sum \frac{Q_k}{T_k} \ge 0, \qquad X_{\text{destroyed}} = T_0 S_{\text{gen}}$$ For isothermal reaction with pure species at $T_0 = 25\ ^\circ\text{C}$ and $1\ \text{atm}$: $$W_{\text{rev}} = \sum N_r \bar{g}_{f,r}^\circ - \sum N_p \bar{g}_{f,p}^\circ = -\Delta G^\circ \quad [\text{kJ/kmol}]$$


## Problems with fresh numbers

### TCP1

A Philippine power plant evaluates two fuels: (1) a bituminous coal with as-received ultimate analysis 76% C, 3.75% H, 7.5% O, 2.25% S, and 2.5% moisture (balance ash), and (2) a petroleum fuel oil rated at 17 ${}^\circ\text{API}$. Take $h_{fg,\text{H}_2\text{O}} = 2442\ \text{kJ/kg}$ at $25\ ^\circ\text{C}$.

> [!question]- Part 1. Using Dulong's formula, find the coal higher heating value ($Q_h$) and lower heating value ($Q_L$) in $\text{kJ/kg}$.
> **Hint**
>
> $Q_h = 33{,}820\,C + 144{,}212(H - O/8) + 9{,}304\,S$ and $Q_L = Q_h - 2442(9H + M)$.
>
> **Work**
>
> $Q_h = 33{,}820(0.7600) + 144{,}212(0.0375 - 0.0750/8) + 9{,}304(0.0225) = 29,968.5\ \text{kJ/kg}$. Water formed: $m_w = 9(0.0375) + 0.0250 = 0.3625\ \text{kg/kg}$, so $Q_L = 29,968.5 - 2442(0.3625) = 29,083.3\ \text{kJ/kg}$.
>
> **Answer:** $Q_h (coal) = 29,968.5$ kJ/kg; $Q_L (coal) = 29,083.3$ kJ/kg

> [!question]- Part 2. For the fuel oil, find its ASME higher heating value ($Q_h$) and approximate lower heating value ($Q_L$) using $H_2 = 26 - 15(\text{SG})\%$.
> **Hint**
>
> $\text{SG} = 141.5/(131.5 + {}^\circ\text{API})$, $Q_h = 41{,}130 + 139.6({}^\circ\text{API})$, and $Q_L = Q_h - 9(H_2)(2442)$ with $H_2$ as a decimal.
>
> **Work**
>
> $\text{SG} = 141.5 / (131.5 + 17) = 0.9529$, $Q_h = 41{,}130 + 139.6(17) = 43,503.2\ \text{kJ/kg}$. Hydrogen fraction $H_2 = (26 - 15(0.9529))/100 = 0.1171$, so $Q_L = 43,503.2 - 9(0.1171)(2442) = 40,930.2\ \text{kJ/kg}$.
>
> **Answer:** $Q_h (oil) = 43,503.2$ kJ/kg; $Q_L (oil) = 40,930.2$ kJ/kg

### TCP2

A liquid normal alkane fuel $\text{C}_{ 11 }\text{H}_{ 24 }(\ell)$ (molar mass $M = 156.312\ \text{kg/kmol}$, $\bar{h}_f^\circ = -328,280\ \text{kJ/kmol}$) burns completely with stoichiometric air at $25\ ^\circ\text{C}$ ($298.15\ \text{K}$) and $1\ \text{atm}$. Use Table A-26 values: $\bar{h}_{f,\text{CO}_2}^\circ = -393{,}520$, $\bar{h}_{f,\text{H}_2\text{O}(\ell)}^\circ = -285{,}830$, $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ = -241{,}820\ \text{kJ/kmol}$, and $R_u = 8.31447\ \text{kJ/(kmol}\cdot\text{K)}$.

> [!question]- Part 1. Find the molar enthalpy of combustion $\bar{h}_C$ (in $\text{kJ/kmol}$, include sign) and the higher heating value $\text{HHV}$ (in $\text{kJ/kg}$) for liquid $\text{H}_2\text{O}$ products.
> **Hint**
>
> $\bar{h}_C = N_{\text{CO}_2}\bar{h}_{f,\text{CO}_2}^\circ + N_{\text{H}_2\text{O}}\bar{h}_{f,\text{H}_2\text{O}(\ell)}^\circ - \bar{h}_{f,\text{fuel}}^\circ$ and $\text{HHV} = |\bar{h}_C| / M$.
>
> **Work**
>
> $\bar{h}_C = (11)(-393{,}520) + (12)(-285{,}830) - (-328,280) = -7,430,400\ \text{kJ/kmol}$, so $\text{HHV} = |-7,430,400| / 156.312 = 47,535.8\ \text{kJ/kg}$.
>
> **Answer:** $h_C = -7,430,400$ kJ/kmol; $HHV = 47,535.8$ kJ/kg

> [!question]- Part 2. Find the lower heating value $\text{LHV}$ (in $\text{kJ/kg}$) for vapor $\text{H}_2\text{O}$ products.
> **Hint**
>
> Replace $\bar{h}_{f,\text{H}_2\text{O}(\ell)}^\circ$ with $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ = -241{,}820\ \text{kJ/kmol}$.
>
> **Work**
>
> $\bar{h}_{C,\text{LHV}} = (11)(-393{,}520) + (12)(-241{,}820) - (-328,280) = -6,902,280\ \text{kJ/kmol}$, so $\text{LHV} = |-6,902,280| / 156.312 = 44,157.2\ \text{kJ/kg}$.
>
> **Answer:** $LHV = 44,157.2$ kJ/kg

> [!question]- Part 3. Find the constant-volume higher heating value $\text{HHV}_v$ (in $\text{kJ/kg}$) measured in a rigid bomb calorimeter at $298.15\ \text{K}$.
> **Hint**
>
> $\Delta n_{\text{gas}} = N_{\text{CO}_2} - N_{\text{O}_2}$ (fuel and product water are liquids), $\bar{u}_C = \bar{h}_C - \Delta n_{\text{gas}} R_u T$, and $\text{HHV}_v = |\bar{u}_C| / M$.
>
> **Work**
>
> $N_{\text{O}_2} = 17.00$, $\Delta n_{\text{gas}} = 11 - 17.00 = -6.00\ \text{kmol}$. $\bar{u}_C = -7,430,400 - (-6.00)(8.31447)(298.15) = -7,415,526\ \text{kJ/kmol}$, so $\text{HHV}_v = |-7,415,526| / 156.312 = 47,440.7\ \text{kJ/kg}$.
>
> **Answer:** $HHV_v = 47,440.7$ kJ/kg

### TCP3

Liquid propane ($\text{C}_3\text{H}_8(\ell)$, $M = 44\ \text{kg/kmol}$, $\bar{h}_f^\circ = -118{,}910\ \text{kJ/kmol}$) enters a steady-flow combustion chamber at $25\ ^\circ\text{C}$ at 0.030 $\text{kg/min}$ and burns with 70% excess air ($M_{\text{air}} = 29\ \text{kg/kmol}$) entering at $7\ ^\circ\text{C}$ ($280\ \text{K}$). All hydrogen forms $\text{H}_2\text{O(g)}$, while 12% of the carbon forms $\text{CO}$ and the rest forms $\text{CO}_2$. Products exit at $1500\ \text{K}$. Ideal-gas enthalpies ($\text{kJ/kmol}$): at $280\ \text{K}$, $\bar{h}_{\text{O}_2} = 8150$, $\bar{h}_{\text{N}_2} = 8141$; at $298\ \text{K}$, $\bar{h}_{\text{O}_2}^\circ = 8682$, $\bar{h}_{\text{N}_2}^\circ = 8669$, $\bar{h}_{\text{H}_2\text{O}}^\circ = 9904$, $\bar{h}_{\text{CO}_2}^\circ = 9364$, $\bar{h}_{\text{CO}}^\circ = 8669$; at $1500\ \text{K}$, $\bar{h}_{\text{O}_2} = 49{,}292$, $\bar{h}_{\text{N}_2} = 47{,}073$, $\bar{h}_{\text{H}_2\text{O}} = 57{,}999$, $\bar{h}_{\text{CO}_2} = 71{,}078$, $\bar{h}_{\text{CO}} = 47{,}517$. Use $\bar{h}_{f,\text{CO}_2}^\circ = -393{,}520$, $\bar{h}_{f,\text{CO}}^\circ = -110{,}530$, and $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ = -241{,}820\ \text{kJ/kmol}$.

> [!question]- Part 1. Find the air-fuel ratio $\text{AF}$ (in $\text{kg air/kg fuel}$) and the mass flow rate of air $\dot{m}_{\text{air}}$ (in $\text{kg/min}$).
> **Hint**
>
> Stoichiometric $\text{O}_2$ is $5\ \text{kmol/kmol }\text{C}_3\text{H}_8$; scale by $(1 + \text{EA})$ and multiply by $4.76(29)/44$.
>
> **Work**
>
> $a_{\text{O}_2} = 5(1 + 70/100) = 8.50\ \text{kmol}$. $\text{AF} = (8.50)(4.76)(29)/44 = 26.67\ \text{kg/kg}$, and $\dot{m}_{\text{air}} = (26.67)(0.030) = 0.80\ \text{kg/min}$.
>
> **Answer:** $AF = 26.67$ kg/kg; $m_dot_air = 0.8000$ kg/min

> [!question]- Part 2. Find the heat transfer out per kmol of propane $Q_{\text{out}}$ (in $\text{kJ/kmol}$) and the heat transfer rate $\dot{Q}_{\text{out}}$ (in $\text{kW}$).
> **Hint**
>
> Balance $N_{\text{O}_2,p} = a_{\text{O}_2} - N_{\text{CO}_2} - 0.5 N_{\text{CO}} - 2$, compute $H_{\text{react}}$ (note negative air $\bar{h}_{280} - \bar{h}_{298}$) and $H_{\text{prod}}$, then $Q_{\text{out}} = H_{\text{react}} - H_{\text{prod}}$.
>
> **Work**
>
> Products per kmol fuel: $2.64\ \text{CO}_2$, $0.36\ \text{CO}$, $4\ \text{H}_2\text{O}$, $3.68\ \text{O}_2$, $31.96\ \text{N}_2$. $H_{\text{react}} = -140,306.9\ \text{kJ/kmol}$ and $H_{\text{prod}} = -299,836.7\ \text{kJ/kmol}$, so $Q_{\text{out}} = 159,530\ \text{kJ/kmol}$, $q_{\text{out}} = 3,625.7\ \text{kJ/kg}$, and $\dot{Q}_{\text{out}} = (0.030)(3,625.7)/60 = 1.81\ \text{kW}$.
>
> **Answer:** $Q_out = 159,530$ kJ/kmol; $Q_dot_out = 1.813$ kW

### TCP4

A rigid constant-volume bomb holds $1\ \text{kmol}$ of methane gas ($\text{CH}_4\text{(g)}$, $M = 16.043\ \text{kg/kmol}$, $\bar{h}_f^\circ = -74{,}850\ \text{kJ/kmol}$) and 2.9 $\text{kmol}$ of $\text{O}_2\text{(g)}$ at $25\ ^\circ\text{C}$ ($298.15\ \text{K}$) and 2.6 $\text{atm}$. The mixture burns completely and cools to $T_2 = 1000\ \text{K}$. Ideal-gas enthalpies ($\text{kJ/kmol}$): at $298\ \text{K}$, $\bar{h}_{\text{O}_2}^\circ = 8682$, $\bar{h}_{\text{CO}_2}^\circ = 9364$, $\bar{h}_{\text{H}_2\text{O}}^\circ = 9904$; at $1000\ \text{K}$, $\bar{h}_{\text{O}_2} = 31{,}389$, $\bar{h}_{\text{CO}_2} = 42{,}769$, $\bar{h}_{\text{H}_2\text{O}} = 35{,}882$. Use $\bar{h}_{f,\text{CO}_2}^\circ = -393{,}520$, $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ = -241{,}820\ \text{kJ/kmol}$, and $R_u = 8.31447\ \text{kJ/(kmol}\cdot\text{K)}$.

> [!question]- Part 1. Find the final pressure $P_2$ inside the rigid bomb (in $\text{atm}$).
> **Hint**
>
> $P_2 = P_1 (N_{p,\text{gas}} / N_{r,\text{gas}})(T_2 / T_1)$ with absolute temperatures.
>
> **Work**
>
> Reaction: $\text{CH}_4 + 2.9\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O(g)} + (n_{\text{O}_2}-2)\,\text{O}_2$, so $N_r = N_p = 3.9\ \text{kmol}$. $P_2 = (2.6)(1000 / 298.15) = 8.72\ \text{atm}$.
>
> **Answer:** $P_2 = 8.720$ atm

> [!question]- Part 2. Find the heat transfer out of the bomb per kmol ($Q_{\text{out}}$ in $\text{kJ/kmol}$) and per kg ($q_{\text{out}}$ in $\text{kJ/kg}$) of methane.
> **Hint**
>
> Subtract $R_u T_1$ from every gaseous reactant (even at $298.15\ \text{K}$) and $R_u T_2$ from every gaseous product, then $Q_{\text{out}} = U_{\text{react}} - U_{\text{prod}}$.
>
> **Work**
>
> $U_{\text{react}} = -84,517.9\ \text{kJ/kmol}$ and $U_{\text{prod}} = -803,789.1\ \text{kJ/kmol}$. $Q_{\text{out}} = -84,517.9 - (-803,789.1) = 719,271\ \text{kJ/kmol}$, and $q_{\text{out}} = 719,271 / 16.043 = 44,834\ \text{kJ/kg}$.
>
> **Answer:** $Q_out = 719,271$ kJ/kmol; $q_out = 44,834$ kJ/kg

### TCP5

Liquid octane ($\text{C}_8\text{H}_{18}(\ell)$, $\bar{h}_f^\circ = -249{,}950\ \text{kJ/kmol}$) at $25\ ^\circ\text{C}$ burns completely in a steady-flow adiabatic combustor with $100\%$ theoretical air preheated so that $\bar{h}_{\text{O}_2,\text{in}} = 14,970\ \text{kJ/kmol}$ and $\bar{h}_{\text{N}_2,\text{in}} = 14,781\ \text{kJ/kmol}$. Reference values at $298\ \text{K}$ ($\text{kJ/kmol}$): $\bar{h}_{\text{O}_2}^\circ = 8682$, $\bar{h}_{\text{N}_2}^\circ = 8669$, $\bar{h}_{\text{CO}_2}^\circ = 9364$, $\bar{h}_{\text{H}_2\text{O}}^\circ = 9904$; $\bar{h}_{f,\text{CO}_2}^\circ = -393{,}520$, $\bar{h}_{f,\text{H}_2\text{O(g)}}^\circ = -241{,}820$. Bracketing product enthalpies ($\text{kJ/kmol}$): at $2500\ \text{K}$, $\bar{h}_{\text{CO}_2} = 131{,}290$, $\bar{h}_{\text{H}_2\text{O}} = 108{,}868$, $\bar{h}_{\text{N}_2} = 82{,}981$; at $2550\ \text{K}$, $\bar{h}_{\text{CO}_2} = 134{,}368$, $\bar{h}_{\text{H}_2\text{O}} = 111{,}565$, $\bar{h}_{\text{N}_2} = 84{,}814$. With unpreheated air ($298\ \text{K}$), $T_{\text{ad}} = 2394.5\ \text{K}$.

> [!question]- Part 1. Find the sensible enthalpy carried in by the preheated air ($\Delta H_{\text{air}}$) and the target product enthalpy sum $\text{RHS} = 8\bar{h}_{\text{CO}_2} + 9\bar{h}_{\text{H}_2\text{O}} + 47\bar{h}_{\text{N}_2}$ (both in $\text{kJ/kmol}$ fuel).
> **Hint**
>
> Reaction: $\text{C}_8\text{H}_{18} + 12.5(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow 8\,\text{CO}_2 + 9\,\text{H}_2\text{O} + 47\,\text{N}_2$. Add $\Delta H_{\text{air}}$ to the unpreheated $\text{RHS}_0 = 5{,}646{,}081\ \text{kJ}$.
>
> **Work**
>
> $\Delta H_{\text{air}} = 12.5(14,970 - 8682) + 47(14,781 - 8669) = 365,864\ \text{kJ/kmol}$. $\text{RHS} = 5{,}646{,}081 + 365,864 = 6,011,945\ \text{kJ/kmol}$.
>
> **Answer:** $Delta H_air = 365,864$ kJ/kmol; $RHS = 6,011,945$ kJ/kmol

> [!question]- Part 2. Linearly interpolate between $2500\ \text{K}$ and $2550\ \text{K}$ to find $T_{\text{ad}}$ and the temperature gain $\Delta T_{\text{ad}}$ over unpreheated air (in $\text{K}$).
> **Hint**
>
> Compute $S(2500) = 5{,}930{,}239\ \text{kJ}$ and $S(2550) = 6{,}065{,}287\ \text{kJ}$, then interpolate.
>
> **Work**
>
> $T_{\text{ad}} = 2500 + 50(6,011,945 - 5{,}930{,}239)/(6{,}065{,}287 - 5{,}930{,}239) = 2,530.3\ \text{K}$, giving $\Delta T_{\text{ad}} = 2,530.3 - 2394.5 = 135.8\ \text{K}$.
>
> **Answer:** $T_ad = 2,530.3$ K; $Delta T_ad = 135.8$ K

### TCP6

Methane gas ($\text{CH}_4\text{(g)}$) and $50\%$ excess air enter a steady-flow adiabatic combustor separately at $298\ \text{K}$ and 2.6 $\text{atm}$. Combustion is complete and products exit at $T_{\text{ad}} = 1789\ \text{K}$ after a 4.5% combustor pressure drop ($P_{\text{out}} = 2.483\ \text{atm}$). Take $P_0 = 1\ \text{atm}$, $T_0 = 294\ \text{K}$, and $R_u = 8.31447\ \text{kJ/(kmol}\cdot\text{K)}$. Standard absolute entropies $\bar{s}^\circ(T)$ ($\text{kJ/(kmol}\cdot\text{K)}$): at $298\ \text{K}$, $\text{CH}_4 = 186.16$, $\text{O}_2 = 205.04$, $\text{N}_2 = 191.61$; at $1789\ \text{K}$, $\text{CO}_2 = 302.52$, $\text{H}_2\text{O(g)} = 258.96$, $\text{O}_2 = 264.47$, $\text{N}_2 = 247.98$.

> [!question]- Part 1. Find the total absolute entropy of the reactants $S_{\text{react}}$ and products $S_{\text{prod}}$ (in $\text{kJ/(kmol }\text{CH}_4\cdot\text{K)}$).
> **Hint**
>
> Reaction: $\text{CH}_4 + 3(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O} + \text{O}_2 + 11.28\,\text{N}_2$. Pure $\text{CH}_4$ enters separately ($y_{\text{CH}_4} = 1$); apply $\bar{s}_i = \bar{s}_i^\circ - R_u \ln(y_i P_m / P_0)$.
>
> **Work**
>
> Air moles $= 14.28$ ($y_{\text{O}_2} = 0.2101$, $y_{\text{N}_2} = 0.7899$), product moles $= 15.28$. Evaluating $\sum N_i(\bar{s}_i^\circ - R_u \ln(y_i P_m))$ gives $S_{\text{react}} = 2,902.28$ and $S_{\text{prod}} = 3,874.20\ \text{kJ/(kmol}\cdot\text{K)}$.
>
> **Answer:** $S_react = 2,902.28$ kJ/(kmol*K); $S_prod = 3,874.20$ kJ/(kmol*K)

> [!question]- Part 2. Find the entropy generation $S_{\text{gen}}$ (in $\text{kJ/(kmol}\cdot\text{K)}$) and exergy destruction $X_{\text{destroyed}}$ (in $\text{MJ/kmol }\text{CH}_4$).
> **Hint**
>
> For an adiabatic combustor ($Q = 0$), $S_{\text{gen}} = S_{\text{prod}} - S_{\text{react}}$ and $X_{\text{destroyed}} = T_0 S_{\text{gen}}$.
>
> **Work**
>
> $S_{\text{gen}} = 3,874.20 - 2,902.28 = 971.92\ \text{kJ/(kmol}\cdot\text{K)}$, and $X_{\text{destroyed}} = (294)(971.92) / 1000 = 285.74\ \text{MJ/kmol}$.
>
> **Answer:** $S_gen = 971.92$ kJ/(kmol*K); $X_destroyed = 285.74$ MJ/kmol


## Terms

> [!question]- TCT1. Standard reference state (for reacting-system thermochemistry)
> The common baseline condition fixed at $25\ ^\circ\text{C}$ ($298.15\ \text{K}$, $77\ ^\circ\text{F}$) and $1\ \text{atm}$ ($101.325\ \text{kPa}$), where every stable element in its natural form ($\text{C(s)}$ graphite, $\text{H}_2\text{(g)}$, $\text{O}_2\text{(g)}$, $\text{N}_2\text{(g)}$) is assigned $\bar{h}_f^\circ = 0$.

> [!question]- TCT2. Enthalpy of formation ($\bar{h}_f^\circ$)
> The heat transferred when $1\ \text{kmol}$ of a substance is formed from its stable elements in a steady-flow process at $25\ ^\circ\text{C}$ and $1\ \text{atm}$ (negative for exothermic formation such as $\text{CO}_2$ at $-393{,}520\ \text{kJ/kmol}$; positive for endothermic compounds such as $\text{C}_2\text{H}_2$ at $+226{,}730\ \text{kJ/kmol}$).

> [!question]- TCT3. Sensible enthalpy change relative to the reference state ($\bar{h}(T) - \bar{h}^\circ$)
> The thermal enthalpy added or removed as a species moves from $298\ \text{K}$ to temperature $T$, computed from the same ideal-gas table so the table's internal $0\ \text{K}$ datum cancels out.

> [!question]- TCT4. Enthalpy of reaction ($\bar{h}_R$) and enthalpy of combustion ($\bar{h}_C$)
> The difference $H_{\text{prod}} - H_{\text{react}}$ for a complete reaction when products return to the reactant state ($25\ ^\circ\text{C}$, $1\ \text{atm}$); called enthalpy of combustion ($\bar{h}_C$) for burning fuels and always negative for exothermic combustion.

> [!question]- TCT5. Higher heating value (HHV, $Q_h$) vs. lower heating value (LHV, $Q_L$)
> The positive magnitude $|h_C|$ of heat released per unit mass of fuel upon complete combustion: HHV assumes product $\text{H}_2\text{O}$ condenses to liquid, whereas LHV assumes product $\text{H}_2\text{O}$ remains vapor (lower by $m_w h_{fg,\text{H}_2\text{O}}$, with $h_{fg} = 2442\ \text{kJ/kg}$ at $25\ ^\circ\text{C}$).

> [!question]- TCT6. Fuel-phase heating value gap
> The extra heat released when a fuel enters as a gas rather than a liquid at $25\ ^\circ\text{C}$, equal to the fuel's enthalpy of vaporization $h_{fg,\text{fuel}}$ (for octane, $41{,}500\ \text{kJ/kmol}$ or $363\ \text{kJ/kg}$).

> [!question]- TCT7. Junkers flow calorimeter vs. oxygen bomb calorimeter
> A Junkers steady-flow gas calorimeter measures constant-pressure heating value ($Q_p = -\Delta H_R = \text{HHV}_p$), whereas a rigid oxygen bomb calorimeter measures constant-volume heating value ($Q_v = -\Delta U_R = \text{HHV}_v$).

> [!question]- TCT8. Adiabatic flame temperature ($T_{\text{ad}}$)
> The maximum temperature reached by combustion products when fuel burns in a perfectly insulated chamber with zero heat transfer ($Q = 0$) and zero work ($W = 0$).

> [!question]- TCT9. High-temperature dissociation (in flames)
> Endothermic reverse reactions above roughly $2000\ \text{K}$ ($\text{CO}_2 \rightleftharpoons \text{CO} + \frac{1}{2}\text{O}_2$ and $\text{H}_2\text{O} \rightleftharpoons \text{H}_2 + \frac{1}{2}\text{O}_2$) that absorb energy and cap real stoichiometric hydrocarbon-air flames below the ideal $T_{\text{ad}}$.

> [!question]- TCT10. Third Law of Thermodynamics and Gibbs function of formation ($\bar{g}_f^\circ$)
> The Third Law sets the entropy of a pure crystalline solid at $0\ \text{K}$ to zero, establishing absolute entropies $\bar{s}^\circ(T, P_0)$ for reacting systems; $\bar{g}_f^\circ = \bar{h}_f^\circ - T_0 \bar{s}^\circ$ gives the maximum isothermal reversible work $W_{\text{rev}} = -\Delta G^\circ$ at $25\ ^\circ\text{C}$ and $1\ \text{atm}$.


## Theory check

> [!question]- TCC1. Why do $\bar{h}_f^\circ$ of $\text{H}_2\text{O}(\ell)$ ($-285{,}830\ \text{kJ/kmol}$) and $\text{H}_2\text{O(g)}$ ($-241{,}820\ \text{kJ/kmol}$) differ at $25\ ^\circ\text{C}$, and what error occurs if liquid $\text{H}_2\text{O}$ is used in a $1500\ \text{K}$ furnace?
> They differ by $44{,}010\ \text{kJ/kmol}$ ($2442\ \text{kJ/kg}$), the latent heat of vaporization $\bar{h}_{fg}$ of water at $25\ ^\circ\text{C}$. Using liquid $\text{H}_2\text{O}$ at $1500\ \text{K}$ adds $44{,}010\ \text{kJ/kmol}$ of phantom heat per mole of water because exhaust water above the dew point is always vapor.

> [!question]- TCC2. Which has a higher HHV per kilogram, gaseous octane or liquid octane, and why?
> Gaseous octane has the higher HHV ($48{,}255$ vs. $47{,}891\ \text{kJ/kg}$), higher by its enthalpy of vaporization at $25\ ^\circ\text{C}$ ($363\ \text{kJ/kg}$ or $41{,}500\ \text{kJ/kmol}$), because liquid octane must absorb that latent heat to vaporize before reacting.

> [!question]- TCC3. When are constant-pressure $\text{HHV}_p$ and constant-volume $\text{HHV}_v$ equal, and why do routine tests often treat bomb readings as HHV?
> They are equal only when $\Delta n_{\text{gas}} = 0$ (such as pure solid carbon burning to $\text{CO}_2$). For hydrocarbons, $\Delta n_{\text{gas}} R_u T$ is under $0.3\%$ of HHV (about $0.20\%$ for liquid octane), so routine engineering tests report bomb readings directly as HHV.

> [!question]- TCC4. Why is the steady-flow shortcut $Q - W = \bar{h}_C^\circ + \sum N_p(\bar{h} - \bar{h}^\circ)_p - \sum N_r(\bar{h} - \bar{h}^\circ)_r$ invalid when $\text{CO}$ forms in the flue gas?
> $\bar{h}_C^\circ$ is defined strictly for complete combustion (all $\text{C}$ to $\text{CO}_2$). Every kmol of $\text{CO}$ leaves $282{,}990\ \text{kJ/kmol}$ ($71.9\%$ of carbon's heating value) unburned, so you must sum $\bar{h}_f^\circ$ for $\text{CO}_2$ and $\text{CO}$ separately.

> [!question]- TCC5. In constant-volume combustion starting at $25\ ^\circ\text{C}$, why does $-R_u T_1$ still appear for gaseous reactants, and when is $P\bar{v}$ dropped?
> At $298.15\ \text{K}$, only the sensible term $(\bar{h} - \bar{h}^\circ)_r$ vanishes; internal energy still requires $\bar{u} = \bar{h} - R_u T_1$ ($R_u T_1 = 2479\ \text{kJ/kmol}$) for every gaseous reactant. $P\bar{v}$ is dropped only for solid or liquid species whose volume is negligible.

> [!question]- TCC6. How does constant-volume $T_{\text{ad},v}$ compare to constant-pressure $T_{\text{ad},p}$, and why does a constant-$c_p$ estimate ($1.1\ \text{kJ/(kg}\cdot\text{K)}$) fail for $T_{\text{ad}}$?
> $T_{\text{ad},v}$ is $300$ to $500\ \text{K}$ higher than $T_{\text{ad},p}$ because no flow or boundary work is done and $c_v < c_p$. Using constant $c_p \approx 1.1\ \text{kJ/(kg}\cdot\text{K)}$ overpredicts $T_{\text{ad}}$ by $400$ to $500\ \text{K}$ because the specific heats of $\text{CO}_2$ and $\text{H}_2\text{O}$ rise sharply above $1000\ \text{K}$.

> [!question]- TCC7. Where does $T_{\text{ad}}$ peak, how do excess air, air preheating, and oxygen enrichment shift it, and why do gas turbines run at $300\%$ to $400\%$ theoretical air?
> $T_{\text{ad}}$ peaks at complete combustion with $100\%$ theoretical air ($\phi = 1$). Excess air and incomplete combustion lower $T_{\text{ad}}$, while air preheating and oxygen enrichment raise it. Gas turbines run at $300\%$ to $400\%$ theoretical air to dilute the flame from $\sim 2400\ \text{K}$ down into the $1300$ to $1700\ \text{K}$ blade-material window.

> [!question]- TCC8. Why does adding excess air to an adiabatic combustor lower $T_{\text{ad}}$ while increasing entropy generation $S_{\text{gen}}$ and exergy destruction $X_{\text{destroyed}}$?
> Excess air dilutes the products and stores the same released chemical energy at a lower thermal temperature while adding irreversible gas mixing, which degrades work potential and increases both $S_{\text{gen}}$ and $X_{\text{destroyed}} = T_0 S_{\text{gen}}$.
