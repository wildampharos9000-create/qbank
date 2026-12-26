---
type: drill-set
generated: drill_to_md
drill: comb-combustion-and-flue-gas-analysis
area: Power and Industrial Plant Engineering (PIPE)
subject: Combustion Engineering
semester: 3rd Year - 2nd Semester
topic: "Combustion and Flue Gas Analysis"
companion: "[[Combustion and Flue Gas Analysis - Reviewer]]"
tags:
  - drill
---
# Combustion and Flue Gas Analysis - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Combustion and Flue Gas Analysis - Reviewer]].

## Formulas from memory

> [!question]- CFAF1. Composition of dry air by volume (moles) and by mass, and the molal ratio of $\text{N}_2$ to $\text{O}_2$
> By volume: $21\%\ \text{O}_2$ and $79\%\ \text{N}_2$, giving molal ratio $\dfrac{\text{N}_2}{\text{O}_2} = \dfrac{79}{21} = 3.76$ ($4.76\text{ kmol air per kmol O}_2$, $M_{\text{air}} = 28.97\text{ kg/kmol}$). By mass: $23\%\ \text{O}_2$ (precisely $23.2\%$) and $77\%\ \text{N}_2$.

> [!question]- CFAF2. Theoretical air-fuel ratio $W_{ta}$ for a solid fuel from its ultimate analysis ($C, H, O, S$)
> $$W_{ta} = 11.5\,C + 34.5\left(H - \frac{O}{8}\right) + 4.3\,S$$ in $\text{kg air/kg fuel}$, with $C, H, O, S$ as mass fractions (Capote & Mandawe constants based on $23.2\%\ \text{O}_2$; the $23\%$ set uses $11.6, 34.8, 4.35$).

> [!question]- CFAF3. Approximate theoretical air-fuel ratio $W_{ta}$ from the higher heating value $Q_h$
> $$W_{ta} = \frac{Q_h\ (\text{kJ/kg})}{3117} = \frac{Q_h\ (\text{kcal/kg})}{745} = \frac{Q_h\ (\text{Btu/lb})}{1340}$$ in $\text{kg air/kg fuel}$ (about $3.1\text{ MJ}$ released per kg of theoretical air).

> [!question]- CFAF4. Actual air-fuel ratio $W_{aa}$ from theoretical air and percent excess air, and percent theoretical air
> $$W_{aa} = W_{ta}\left(1 + \frac{\%\text{EA}}{100}\right), \qquad \%\text{EA} = \frac{W_{aa} - W_{ta}}{W_{ta}} \times 100, \qquad \%\text{TA} = 100 + \%\text{EA}$$

> [!question]- CFAF5. Balanced stoichiometric combustion equation for $\text{C}_n\text{H}_m$ with dry air, and its theoretical air-fuel ratio on a mole and mass basis
> $$\text{C}_n\text{H}_m + a(\text{O}_2 + 3.76\text{N}_2) \rightarrow n\text{CO}_2 + \frac{m}{2}\text{H}_2\text{O} + 3.76a\text{N}_2, \quad a = n + \frac{m}{4}$$ with $(A/F)_{t,\text{molal}} = 4.76a$ and $(A/F)_t = \dfrac{32a + 28(3.76a)}{12n + m}\text{ kg/kg}$.

> [!question]- CFAF6. Equivalence ratio $\phi$ and excess air ratio $\lambda$ (with lean, stoichiometric, and rich conditions)
> $$\phi = \frac{(A/F)_t}{(A/F)_a} = \frac{(F/A)_a}{(F/A)_t}, \qquad \lambda = \frac{1}{\phi} = \frac{(A/F)_a}{(A/F)_t}$$ where $\phi = 1$ is stoichiometric, $\phi < 1$ is fuel-lean (excess air), and $\phi > 1$ is fuel-rich (deficient air).

> [!question]- CFAF7. Percent excess air from the Orsat dry flue gas oxygen reading ($\text{O}_2, \text{CO}, \text{N}_2$ in % by volume)
> $$\text{\%EA} = \frac{\text{O}_2 - \text{CO}/2}{0.264\,\text{N}_2 - (\text{O}_2 - \text{CO}/2)} \times 100$$ using dry volume percentages from the Orsat analysis.

> [!question]- CFAF8. Percent excess air from theoretical $(\text{CO}_2)_t$ and actual $(\text{CO}_2)_a$ dry flue gas percentages
> $$\text{\%EA} = \frac{7900\,[(\text{CO}_2)_t - (\text{CO}_2)_a]}{(\text{CO}_2)_a\,[100 - (\text{CO}_2)_t]}$$ where $(\text{CO}_2)_t$ is the maximum dry $\text{CO}_2$ percentage at stoichiometric complete combustion.

> [!question]- CFAF9. Actual air-fuel ratio $W_{aa}$ from the Orsat analysis by carbon and nitrogen balance
> $$W_{aa} = \frac{1}{32.72}\left(\frac{C \times \text{N}_2}{\text{CO}_2 + \text{CO}}\right) \text{ ($C$ in \%)} = 3.056\,\frac{C \times \text{N}_2}{\text{CO}_2 + \text{CO}} \text{ ($C$ in kg/kg)}$$ in $\text{kg air/kg fuel}$, with $\text{N}_2, \text{CO}_2, \text{CO}$ in % by volume.

> [!question]- CFAF10. Wet flue gas mass $w_{fg}$ and dry flue gas mass $W_{dg}$ per kg of fuel by mass balance
> $$w_{fg} = W_{aa} + 1 - A, \qquad W_{dg} = W_{aa} + 1 - (9H + M + A)$$ in $\text{kg/kg fuel}$, where $H, M, A$ are the mass fractions of hydrogen, moisture, and ash (or refuse).

> [!question]- CFAF11. Dry flue gas mass $W_{dg}$ per kg of fuel from the Orsat analysis by carbon balance
> $$W_{dg} = \frac{11\,\text{CO}_2 + 8\,\text{O}_2 + 7\,(\text{N}_2 + \text{CO})}{3\,(\text{CO}_2 + \text{CO})}\left(C_b + \frac{S}{2.67}\right)$$ in $\text{kg/kg fuel}$, where $C_b$ is the mass fraction of carbon actually burned and $S$ is the sulfur mass fraction.

> [!question]- CFAF12. Water vapor partial pressure $P_v$ for flue gas dew point, and standard heat of reaction $\bar{h}_R$
> $$P_v = y_{\text{H}_2\text{O}}\,P = \frac{n_{\text{H}_2\text{O}}}{n_{\text{total,wet}}}\,P, \quad T_{dp} = T_{\text{sat}}(P_v); \qquad \bar{h}_R = \sum n_p\bar{h}_{f,p}^\circ - \sum n_r\bar{h}_{f,r}^\circ$$ with $P_v$ in kPa and $\bar{h}_R$ in kJ/kmol (negative for exothermic combustion).


## Problems with fresh numbers

### CFAP1

A bituminous coal has ultimate analysis (by mass): C 76.0%, H 4.0%, O 6.0%, and S 1.0% (balance nitrogen, ash, and moisture), with higher heating value $Q_h = 32500$ kJ/kg. It is burned with 15% excess air.

> [!question]- Part 1. Find the theoretical air-fuel ratio $W_{ta}$ from the ultimate analysis (using Capote & Mandawe constants $11.5, 34.5, 4.3$) in kg air/kg coal.
> **Hint**
>
> $W_{ta} = 11.5\,C + 34.5(H - O/8) + 4.3\,S$ with $C, H, O, S$ as mass fractions.
>
> **Work**
>
> $H - O/8 = 0.0400 - 0.0600/8 = 0.03250$; $W_{ta} = 11.5(0.760) + 34.5(0.03250) + 4.3(0.010) = 9.90\text{ kg/kg}$
>
> **Answer:** $W_ta = 9.904$ kg/kg

> [!question]- Part 2. Estimate the theoretical air-fuel ratio from the higher heating value $Q_h$ in kg air/kg coal.
> **Hint**
>
> $W_{ta,\text{HHV}} = Q_h / 3117$ for $Q_h$ in kJ/kg.
>
> **Work**
>
> $W_{ta,\text{HHV}} = 32500 / 3117 = 10.43\text{ kg/kg}$
>
> **Answer:** $W_ta (HHV) = 10.43$ kg/kg

> [!question]- Part 3. Find the actual air-fuel ratio $W_{aa}$ based on the ultimate analysis in kg air/kg coal.
> **Hint**
>
> $W_{aa} = W_{ta}(1 + \%\text{EA}/100)$
>
> **Work**
>
> $W_{aa} = (9.904)(1 + 15/100) = 11.39\text{ kg/kg}$
>
> **Answer:** $W_aa = 11.39$ kg/kg

### CFAP2

A liquid hydrocarbon fuel $\text{C}_{ 6 }\text{H}_{ 14 }$ is burned completely with 20% excess dry air. Use atomic masses $\text{C}=12, \text{H}=1$ and molar masses $\text{O}_2=32, \text{N}_2=28$ with $3.76\text{ kmol N}_2$ per $\text{kmol O}_2$.

> [!question]- Part 1. Find the actual air-fuel ratio $(A/F)_a$ by mass (kg air/kg fuel) and the equivalence ratio $\phi$.
> **Hint**
>
> $a_t = n + m/4$, $a_a = (1 + e)a_t$, $(A/F)_a = [32a_a + 28(3.76a_a)]/(12n + m)$, and $\phi = (A/F)_t / (A/F)_a = 1/(1 + e)$.
>
> **Work**
>
> $a_t = 6 + 14/4 = 9.50$, $a_a = (1 + 20/100)(9.50) = 11.40$, $(A/F)_a = [32(11.40) + 28(42.86)]/86 = 18.20\text{ kg/kg}$; $\phi = 15.16/18.20 = 0.833$
>
> **Answer:** $(A/F)_a = 18.20$ kg/kg; $phi = 0.8333$

> [!question]- Part 2. Find the Orsat (dry) flue gas volume percentages of $\text{CO}_2$ and $\text{O}_2$.
> **Hint**
>
> Dry products are $n\text{ CO}_2 + e a_t\text{ O}_2 + 3.76a_a\text{ N}_2$ (omit $\text{H}_2\text{O}$).
>
> **Work**
>
> $n_{\text{dry}} = 6 + 1.90 + 42.86 = 50.76\text{ kmol}$; $\text{CO}_2 = 100(6)/50.76 = 11.82\%$; $\text{O}_2 = 100(1.90)/50.76 = 3.74\%$
>
> **Answer:** $CO_2 = 11.82$ %; $O_2 = 3.743$ %

### CFAP3

A furnace burns natural gas with volumetric analysis: $\text{CH}_4$ 86%, $\text{C}_2\text{H}_6$ 6%, and $\text{C}_3\text{H}_8$ 8%. The gas flow rate is 0.90 $\text{m}^3/\text{s}$ at 25 °C and 101.325 kPa, burned completely with 35% excess air.

> [!question]- Part 1. Find the molal air-fuel ratio in mol air/mol fuel.
> **Hint**
>
> Balance 1 kmol of fuel: $b = \sum y_i n_i$, $c = \sum y_i m_i / 2$, $a_t = b + c/2$, and $(A/F)_{\text{molal}} = 4.76(1 + e)a_t$.
>
> **Work**
>
> $b = 1.220$, $c = 2.220$, $a_t = 2.330$, $a_a = 3.1455$, $(A/F)_{\text{molal}} = 4.76(3.1455) = 14.97\text{ mol/mol}$
>
> **Answer:** $(A/F)_molal = 14.97$ mol/mol

> [!question]- Part 2. Find the volume flow rate of the wet flue gas at 25 °C and 101.325 kPa in $\text{m}^3/\text{s}$.
> **Hint**
>
> At the same $T$ and $P$, volume ratio equals mole ratio: $Q_{fg} = n_{\text{wet}} Q_{\text{fuel}}$.
>
> **Work**
>
> $n_{\text{wet}} = 1.220 + 2.220 + 0.8155 + 11.827 = 16.08\text{ mol/mol}$; $Q_{fg} = (16.08)(0.90) = 14.47\text{ m}^3/\text{s}$
>
> **Answer:** $Q_fg = 14.47$ m^3/s

> [!question]- Part 3. Find the partial pressure of water vapor $P_v$ in the wet products at 101.325 kPa (in kPa).
> **Hint**
>
> $P_v = (n_{\text{H}_2\text{O}} / n_{\text{wet}}) P$
>
> **Work**
>
> $P_v = (2.220 / 16.08)(101.325) = 13.99\text{ kPa}$
>
> **Answer:** $P_v = 13.99$ kPa

### CFAP4

A coal containing 69.0% carbon by mass is burned in a boiler. The Orsat dry flue gas analysis shows $\text{CO}_2$ 14.00%, $\text{CO}$ 0.10%, $\text{O}_2$ 2.50%, and $\text{N}_2$ 83.40% by volume (assume all carbon burns).

> [!question]- Part 1. Find the actual air-fuel ratio $W_{aa}$ from the Orsat carbon-nitrogen balance in kg air/kg coal.
> **Hint**
>
> $W_{aa} = \dfrac{1}{32.72}\left(\dfrac{C \times \text{N}_2}{\text{CO}_2 + \text{CO}}\right)$ with $C$ in percent.
>
> **Work**
>
> $W_{aa} = \dfrac{(69.0)(83.40)}{32.72(14.00 + 0.10)} = 12.47\text{ kg/kg}$
>
> **Answer:** $W_aa = 12.47$ kg/kg

> [!question]- Part 2. Find the percent excess air from the flue gas oxygen formula.
> **Hint**
>
> $\%\text{EA} = \dfrac{\text{O}_2 - \text{CO}/2}{0.264\,\text{N}_2 - (\text{O}_2 - \text{CO}/2)} \times 100$
>
> **Work**
>
> $\text{O}_2 - \text{CO}/2 = 2.450$; $\%\text{EA} = \dfrac{ 2.450 }{0.264(83.40) - 2.450} \times 100 = 12.5\%$
>
> **Answer:** $%EA = 12.52$ %

### CFAP5

A boiler burns 7000 kg/h of coal (H 5.5%, moisture 3.0%, ash 11.0% by mass) with an actual air-fuel ratio $W_{aa} = 13.50$ kg air/kg coal. The dry flue gas analysis by volume is $\text{CO}_2$ 12.5%, $\text{O}_2$ 6.0%, and $\text{N}_2$ 81.5% (no CO).

> [!question]- Part 1. Find the wet flue gas mass per kg of coal $w_{fg}$ and the total wet flue gas mass flow rate $\dot{W}_{fg}$ in kg/h.
> **Hint**
>
> $w_{fg} = W_{aa} + 1 - A$, then multiply by the coal rate $\dot{m}_f$.
>
> **Work**
>
> $w_{fg} = 13.50 + 1 - 0.110 = 14.390\text{ kg/kg}$; $\dot{W}_{fg} = (14.390)(7000) = 100,730\text{ kg/h}$
>
> **Answer:** $w_fg = 14.39$ kg/kg; $W_fg_dot = 100,730$ kg/h

> [!question]- Part 2. Find the dry flue gas mass per kg of coal $W_{dg}$ by mass balance.
> **Hint**
>
> $W_{dg} = W_{aa} + 1 - (9H + M + A)$
>
> **Work**
>
> $W_{dg} = 13.50 + 1 - [9(0.055) + 0.030 + 0.110] = 13.87\text{ kg/kg}$
>
> **Answer:** $W_dg = 13.87$ kg/kg

> [!question]- Part 3. Find the apparent molar mass $M_{dg}$ (kg/kmol) and gas constant $R_{dg}$ (kJ/(kg·K)) of the dry flue gas.
> **Hint**
>
> $M_{dg} = \sum y_i M_i$ using $M_{\text{CO}_2}=44, M_{\text{O}_2}=32, M_{\text{N}_2}=28$, and $R_{dg} = 8.314 / M_{dg}$.
>
> **Work**
>
> $M_{dg} = [44(12.5) + 32(6.0) + 28(81.5)]/100 = 30.24\text{ kg/kmol}$; $R_{dg} = 8.314/30.24 = 0.275\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $M_dg = 30.24$ kg/kmol; $R_dg = 0.2749$ kJ/(kg·K)

### CFAP6

An unknown hydrocarbon fuel $\text{C}_x\text{H}_y$ is burned in dry air. The Orsat dry flue gas analysis is $\text{CO}_2$ 12.0%, $\text{CO}$ 0.0%, $\text{O}_2$ 3.0%, and $\text{N}_2$ 85.0% by volume. Use $M_{\text{O}_2}=32, M_{\text{N}_2}=28$, and $3.76\text{ kmol N}_2/\text{kmol O}_2$.

> [!question]- Part 1. Find the fuel's hydrogen-to-carbon molar ratio $y/x$.
> **Hint**
>
> Per 100 kmol of dry gas: $a = \text{N}_2/3.76$, $x = \text{CO}_2 + \text{CO}$, $w = 2a - (2\text{CO}_2 + \text{CO} + 2\text{O}_2)$, and $y = 2w$.
>
> **Work**
>
> $a = 85.0/3.76 = 22.606$, $x = 12.00$, $w = 2(22.606) - [2(12.0) + 0.0 + 2(3.0)] = 15.213$, $y = 2w = 30.43$; $y/x = 2.54$
>
> **Answer:** $y/x = 2.535$

> [!question]- Part 2. Find the percent theoretical air supplied.
> **Hint**
>
> $a_t = x + y/4$, and $\%\text{TA} = 100(a / a_t)$.
>
> **Work**
>
> $a_t = 12.00 + 30.43/4 = 19.606$; $\%\text{TA} = 100(22.606/19.606) = 115.3\%$
>
> **Answer:** $%TA = 115.3$ %

> [!question]- Part 3. Find the actual air-fuel ratio $(A/F)_a$ by mass in kg air/kg fuel.
> **Hint**
>
> $(A/F)_a = (32a + 28\text{N}_2) / (12x + y)$
>
> **Work**
>
> $(A/F)_a = [32(22.606) + 28(85.0)] / [12(12.00) + 30.43] = 17.79\text{ kg/kg}$
>
> **Answer:** $(A/F)_a = 17.79$ kg/kg

### CFAP7

A gaseous fuel mixture of 78% $\text{CH}_4$, 18% $\text{C}_2\text{H}_6$, and 4% $\text{C}_3\text{H}_8$ (by mole) burns completely with air at standard reference conditions (25 °C, 1 atm). Use $\bar{h}_f^\circ$ (kJ/kmol): $\text{CO}_2 = -393{,}520$, $\text{H}_2\text{O}(g) = -241{,}820$, $\text{H}_2\text{O}(l) = -285{,}830$, $\text{CH}_4 = -74{,}850$, $\text{C}_2\text{H}_6 = -84{,}680$, $\text{C}_3\text{H}_8 = -103{,}850$; and molar masses $16.043, 30.070, 44.097$ kg/kmol.

> [!question]- Part 1. Find the molar heat of reaction $\bar{h}_R$ with water in the products as vapor (in kJ/kmol of fuel, include sign).
> **Hint**
>
> $\bar{h}_R = n_{\text{CO}_2}\bar{h}_{f,\text{CO}_2}^\circ + n_{\text{H}_2\text{O}}\bar{h}_{f,\text{H}_2\text{O}(g)}^\circ - \bar{h}_{f,\text{fuel}}^\circ$ (negative for exothermic combustion).
>
> **Work**
>
> $n_{\text{CO}_2} = 1.26$, $n_{\text{H}_2\text{O}} = 2.26$, $\bar{h}_{f,\text{fuel}}^\circ = -77,779\text{ kJ/kmol}$; $\bar{h}_{R,\text{vap}} = (1.26)(-393520) + (2.26)(-241820) - (-77,779) = -964,569\text{ kJ/kmol}$
>
> **Answer:** $h_R (vap) = -964,569$ kJ/kmol

> [!question]- Part 2. Find the lower heating value (LHV) and higher heating value (HHV) of the fuel mixture in kJ/kg.
> **Hint**
>
> $\text{LHV} = -\bar{h}_{R,\text{vap}} / M_{\text{fuel}}$ and $\text{HHV} = -\bar{h}_{R,\text{liq}} / M_{\text{fuel}}$.
>
> **Work**
>
> $M_{\text{fuel}} = 19.690\text{ kg/kmol}$; $\text{LHV} = 48,988\text{ kJ/kg}$; $\text{HHV} = 54,039\text{ kJ/kg}$
>
> **Answer:** $LHV = 48,988$ kJ/kg; $HHV = 54,039$ kJ/kg


## Terms

> [!question]- CFAT1. The three T's of good combustion
> **Time** (enough residence time in the furnace), **Temperature** (above the ignition temperature across the reaction zone), and **Turbulence** (intimate mixing of fuel and air), supplemented by sufficient air.

> [!question]- CFAT2. Theoretical (stoichiometric) air
> The exact, chemically correct amount of air determined from the combustion reactions to burn a unit amount of fuel completely, leaving no free oxygen and no unburned fuel in the products.

> [!question]- CFAT3. Excess air
> The amount of air supplied beyond the theoretical requirement to compensate for imperfect mixing in a real furnace, expressed as a percentage of the theoretical air.

> [!question]- CFAT4. Equivalence ratio ($\phi$)
> The ratio of the theoretical air-fuel ratio to the actual air-fuel ratio, $\phi = (A/F)_t / (A/F)_a$; values below 1 indicate a fuel-lean mixture and values above 1 indicate a fuel-rich mixture.

> [!question]- CFAT5. Orsat apparatus
> A volumetric gas analyzer that cools a 100 mL flue gas sample over water (giving a dry basis) and sequentially absorbs $\text{CO}_2$ in potassium hydroxide, $\text{O}_2$ in alkaline pyrogallol, and $\text{CO}$ in cuprous chloride, taking the remainder as $\text{N}_2$.

> [!question]- CFAT6. Maximum $\text{CO}_2$ (theoretical $\text{CO}_2$)
> The percentage of $\text{CO}_2$ in the dry flue gas when a fuel burns completely with exactly theoretical air (about 18 to 19% for coal, 15 to 16% for fuel oil, and 12% for natural gas).

> [!question]- CFAT7. Acid dew point
> The temperature (commonly 110 to 150 °C for sulfur-bearing fuels) at which sulfuric acid vapor formed from $\text{SO}_3$ and water vapor begins to condense, causing severe corrosion on cold-end heat transfer surfaces.

> [!question]- CFAT8. Adiabatic flame temperature
> The maximum temperature the combustion products can reach when a fuel burns completely with no heat loss and no work, so all heat of reaction goes into heating the products.

> [!question]- CFAT9. Flashback vs. blow-off (lift-off)
> **Flashback** occurs when the fuel-air mixture velocity falls below the flame speed and the flame travels back into the burner; **blow-off** occurs when the mixture velocity exceeds the flame speed and the flame lifts off the burner.

> [!question]- CFAT10. Fluidized bed combustion (BFB vs. CFB)
> Burning fuel at 800 to 900 °C inside a bed of inert particles and crushed limestone lifted by upward air; in a bubbling fluidized bed (BFB) particles stay in the lower furnace, while in a circulating fluidized bed (CFB) higher air velocity carries particles up to hot cyclones and returns them.


## Theory check

> [!question]- CFAC1. How much heat is wasted when carbon burns only to $\text{CO}$ instead of $\text{CO}_2$, and what should an operator check first if flue gas shows both $\text{CO}$ and free $\text{O}_2$?
> Burning 1 kg of carbon to $\text{CO}$ releases only 9,200 kJ instead of 32,800 kJ, wasting 23,560 kJ/kg (about 72% of its heat). If both $\text{CO}$ and free $\text{O}_2$ appear, fix fuel-air mixing (atomization, burner registers, burner condition) before adding more air, because extra air raises stack loss without fixing poor mixing.

> [!question]- CFAC2. Why must the Orsat absorption pipettes be used in the exact order $\text{CO}_2$, then $\text{O}_2$, then $\text{CO}$?
> Alkaline pyrogallol (for $\text{O}_2$) also absorbs $\text{CO}_2$, and cuprous chloride (for $\text{CO}$) also absorbs $\text{O}_2$. Each gas must be removed before the sample enters a reagent that would absorb it and corrupt the reading.

> [!question]- CFAC3. Why does the Orsat $\text{CO}_2$ reading include $\text{SO}_2$, and how is that handled in the dry flue gas carbon balance?
> The potassium hydroxide solution in pipette 1 absorbs $\text{SO}_2$ along with $\text{CO}_2$. In the carbon-balance formula for $W_{dg}$, sulfur is added to burned carbon as $(C_b + S/2.67)$, converting sulfur mass into its molar equivalent of carbon ($32/12 = 2.67$).

> [!question]- CFAC4. What is the trade-off between too little excess air and too much excess air in a boiler furnace?
> Too little air causes incomplete combustion ($\text{CO}$, soot, unburned carbon, smoke, slagging, and explosion risk); too much air increases dry flue gas stack loss, lowers flame temperature and radiant heat transfer, raises FD/ID fan power, and favors $\text{NO}_x$ and $\text{SO}_3$ formation.

> [!question]- CFAC5. Why do coal- and oil-fired boilers discharge flue gas at about 130 to 160 °C when the water dew point is only around 45 to 55 °C?
> Sulfur in coal and oil forms $\text{SO}_3$, which combines with water vapor to form sulfuric acid vapor with an acid dew point around 110 to 150 °C. Keeping exit temperatures above this range prevents acid condensation and corrosion in the cold end of the air preheater and ducts.

> [!question]- CFAC6. Why do gas turbine combustors operate with 300 to 400% theoretical air ($\phi \approx 0.25$ to $0.35$)?
> Stoichiometric combustion produces temperatures near 2300 K, far above what turbine blades can survive. Large excess air dilutes the products down to safe turbine inlet temperatures while burning near stoichiometric inside a primary zone.

> [!question]- CFAC7. How does fluidized bed combustion control both $\text{SO}_2$ and thermal $\text{NO}_x$ inside the furnace?
> Crushed limestone calcines to $\text{CaO}$ and reacts with $\text{SO}_2$ and $\text{O}_2$ to form solid $\text{CaSO}_4$ in the bed, capturing sulfur without a separate scrubber. The low, uniform bed temperature (800 to 900 °C) stays well below the roughly 1500 °C threshold where thermal $\text{NO}_x$ forms rapidly.

> [!question]- CFAC8. What is the role of the gas-gas heater (GGH) paired with a wet limestone desulfurization unit (FGD) in a coal-fired plant?
> The GGH cools untreated flue gas entering the wet FGD (improving $\text{SO}_2$ absorption) and uses that recovered heat to reheat the saturated cleaned gas leaving the scrubber (about 50 °C) above its dew point, restoring stack buoyancy and preventing duct corrosion without burning extra fuel.
