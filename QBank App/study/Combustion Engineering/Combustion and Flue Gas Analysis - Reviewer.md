---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Combustion & flue gas analysis"
drill: comb-combustion-and-flue-gas-analysis
board-subject: PIPE
tags:
  - combustion-engineering
  - pipe
  - reviewer
---

# Combustion and Flue Gas Analysis - Reviewer

> [!abstract] What this lesson asks for
> - Combustion conditions, complete vs. incomplete burning, and ignition terms
> - Air composition, molal ratio 3.76, and element mass balances (C, H, S)
> - Theoretical and actual air for solid fuels, hydrocarbons, and gas mixtures
> - Orsat dry flue gas analysis, excess air, flue gas mass, and unknown fuel formula
> - Water and acid dew points, heat of reaction, and adiabatic flame temperature
> - Firing equipment, pollutants, and coal-plant flue gas treatment train

Full treatment, derivations, and every worked step: [[Combustion and Flue Gas Analysis]].

## 1. Terms

- **Combustion:** Rapid oxidation of C, H, and S requiring fuel, oxygen, and temperature at or above ignition temperature. Good furnace combustion needs the three T's: time, temperature, and turbulence.
- **Complete vs. incomplete combustion:** Complete burning forms $\text{CO}_2$, $\text{H}_2\text{O}$, and $\text{SO}_2$. Incomplete burning leaves CO, soot, or unburned carbon; burning C only to CO loses $23{,}560$ of $32{,}800\text{ kJ/kg}$ ($72\%$).
- **Ignition terms:** Autoignition temperature is the lowest temperature for self-sustained burning without an external spark. Flashback happens when mixture velocity falls below flame speed; blow-off happens when it exceeds flame speed.
- **Dry air:** $21\%\ \text{O}_2$ and $79\%\ \text{N}_2$ by volume ($\text{N}_2/\text{O}_2=3.76$, $M_{\text{air}}=28.97\text{ kg/kmol}$), and $23.2\%\ \text{O}_2$ (rounded to $23\%$) by mass.
- **Excess air:** Air supplied above stoichiometric for imperfect mixing (natural gas $5\%$ to $10\%$, oil $10\%$ to $20\%$, pulverized coal and fluidized bed $15\%$ to $25\%$, chain-grate stoker $25\%$ to $50\%$, spreader stoker $30\%$ to $60\%$).

![[5.2-05-losses-vs-excess-air-schematic.png|420]]
*Dry flue gas loss and incomplete-combustion loss versus excess air. Figure 5.2-05.*

- **Orsat apparatus:** Measures dry flue gas by volume in fixed order: KOH absorbs $\text{CO}_2$ (plus $\text{SO}_2$), alkaline pyrogallol absorbs $\text{O}_2$, cuprous chloride absorbs CO, and $\text{N}_2$ is by difference.

![[5.2-01-orsat-apparatus.png|420]]
*Orsat apparatus with 100 mL burette and three absorption pipettes. Figure 5.2-01.*

- **Maximum $\text{CO}_2$:** Stoichiometric dry $\text{CO}_2$ percentage: about $18\%$ to $19\%$ (coal), $15\%$ to $16\%$ (oil), and $12\%$ (natural gas). Excess air lowers $\text{CO}_2$ and raises $\text{O}_2$.

![[5.2-02-flue-gas-composition-vs-excess-air.png|420]]
*Dry flue gas composition versus excess air for coal and natural gas. Figure 5.2-02.*

- **Dew point and acid dew point:** Water dew point is $T_{\text{sat}}$ at the water vapor partial pressure in wet products. Acid dew point ($110$ to $150\ ^\circ\text{C}$) comes from $\text{SO}_3$ forming sulfuric acid, keeping boiler exit gas at $130$ to $160\ ^\circ\text{C}$.
- **Adiabatic flame temperature ($T_{ad}$):** Maximum product temperature with no heat loss and no work. It drops with excess air and rises with air preheat.

![[5.2-03-adiabatic-flame-temperature-methane.png|420]]
*Adiabatic flame temperature of methane versus percent theoretical air. Figure 5.2-03.*

- **Equipment:** Oil burners use pressure-jet, steam/air atomizing, or rotary-cup nozzles (heavy oil preheated to $100$ to $130\ ^\circ\text{C}$). Stokers (chain-grate, spreader, underfeed) burn lump coal or biomass. Pulverized coal grinds coal ($70\%$ to $80\%$ passing $75\ \mu\text{m}$) in ball, bowl-and-roller, or impact mills. Fluidized-bed (BFB/CFB) units burn at $800$ to $900\ ^\circ\text{C}$ with limestone for in-bed $\text{SO}_2$ capture.
- **Flue gas treatment:** Under RA 8749, a coal plant uses an electrostatic precipitator (fly ash, $>99\%$), SCR denitrification ($300$ to $400\ ^\circ\text{C}$ before the air heater), air heater, gas-gas heater, and wet limestone FGD ($\text{SO}_2$ to gypsum).

![[5.2-04-flue-gas-treatment-coal-plant.png|420]]
*Flue gas treatment train in a coal-fired power plant. Agulan L2.3, slide 13.*

## 2. Formulas

Constants: C 12, H 1, O 16, N 14, S 32; $M_{\text{air}}=28.97\text{ kg/kmol}$; $R_u=8.314\text{ kJ/kmol}\cdot\text{K}$.

**Solid fuels (mass fractions $C,H,O,S,M,A$)** $$\text{O}_{2,\text{req}} = 2.667C + 8(H - O/8) + S \quad (\text{kg O}2/\text{kg fuel})$$ $$W{ta} = 11.5C + 34.5(H - O/8) + 4.3S \quad (\text{kg air}/\text{kg fuel, }23.2\%\ \text{O}2)$$ Rounded $23\%\ \text{O}2$ rule (BEE): $W{ta}=11.6C+34.8(H-O/8)+4.35S$. From HHV: $W{ta}=Q_h/3117$ (kJ/kg) $=Q_h/745$ (kcal/kg) $=Q_h/1340$ (Btu/lb). $$W_{aa} = W_{ta}\left(1 + \frac{\%\text{EA}}{100}\right), \qquad \%\text{EA} = \frac{W_{aa}-W_{ta}}{W_{ta}}\times 100$$

**Hydrocarbon and gaseous fuels ($\text{C}_n\text{H}_m$)** $$\text{C}_n\text{H}_m + a(\text{O}_2 + 3.76\text{N}_2) \to n\text{CO}_2 + \tfrac{m}{2}\text{H}_2\text{O} + 3.76a\text{N}_2, \quad a = n + m/4$$ $$\left(\frac{A}{F}\right)_t = \frac{32a+28(3.76a)}{12n+m}, \qquad \phi = \frac{(A/F)_t}{(A/F)_a}, \qquad \lambda = \frac{1}{\phi}$$ Molal A/F $=4.76a$ kmol/kmol ($\text{m}^3/\text{m}^3$ at equal $T,P$). Percent theoretical air $=100+\%\text{EA}=100\lambda$.

**Orsat / dry flue gas (volume percentages)** $$W_{aa} = \frac{1}{32.72}\frac{C,\text{N}_2}{\text{CO}_2+\text{CO}};(C\text{ in \%}) = 3.056\frac{C,\text{N}_2}{\text{CO}_2+\text{CO}};(C\text{ in kg/kg})$$ $$\%\text{EA} = \frac{\text{O}_2-\text{CO}/2}{0.264\text{N}_2-(\text{O}_2-\text{CO}/2)}\times 100 = \frac{7900[(\text{CO}_2)_t-(\text{CO}_2)_a]}{(\text{CO}_2)_a[100-(\text{CO}_2)_t]}$$

**Flue gas mass, dew point, and energy** $$w_{fg} = W_{aa}+1-A, \qquad W_{dg} = W_{aa}+1-(9H+M+A)$$ $$W_{dg} = \frac{11\text{CO}_2+8\text{O}_2+7(\text{N}2+\text{CO})}{3(\text{CO}2+\text{CO})}\left(C_b+\frac{S}{2.67}\right)$$ $$P_v = y{\text{H}2\text{O}}P, \qquad T{dp}=T{\text{sat}}(P_v), \qquad \bar{h}R = \sum n_p\bar{h}{f,p}^\circ - \sum n_r\bar{h}_{f,r}^\circ$$ $$\sum n_p(\bar{h}_f^\circ+\bar{h}-\bar{h}^\circ)_p = \sum n_r(\bar{h}_f^\circ+\bar{h}-\bar{h}^\circ)_r$$

## 3. Worked answers

**1. Coal air requirement.** C 76.4%, H 4.5%, O 2.6%, N 1.3%, S 1.4%, A 10.1%, M 3.7%; $Q_h=31{,}199\text{ kJ/kg}$; 20% EA.

- $H-O/8=0.045-0.026/8=0.04175$
- $W_{ta}=11.5(0.764)+34.5(0.04175)+4.3(0.014)=\boxed{10.29\text{ kg/kg}}$
- $W_{ta,\text{HHV}}=31{,}199/3117=\boxed{10.01\text{ kg/kg}}$
- $W_{aa}=10.287(1.20)=\boxed{12.34\text{ kg/kg}}$

**2. Octane ($\text{C}_8\text{H}_{18}$), theoretical air, 101.325 kPa.**

- $a=8+18/4=12.5$, $3.76a=47.0\text{ kmol N}_2$
- $(A/F)_t=[12.5(32)+47(28)]/114=\boxed{15.05\text{ kg/kg}}$
- Dry ($55\text{ kmol}$): $\text{CO}_2=8/55=\boxed{14.55\%}$, $\text{N}_2=47/55=\boxed{85.45\%}$
- $P_v=(9/64)(101.325)=14.25\text{ kPa}\Rightarrow T_{dp}=\boxed{52.7\ ^\circ\text{C}}$

**3. Fuel oil ($\text{C}_{16}\text{H}_{32}$), 20% EA, 101.325 kPa.**

- $a_t=24$, $a=28.8$, $d=4.8$, $\text{N}_2=108.29$
- $(A/F)_t=14.71\text{ kg/kg}$; $(A/F)_a=[28.8(32)+108.29(28)]/224=\boxed{17.65\text{ kg/kg}}$; $\phi=\boxed{0.833}$
- Dry ($129.09\text{ kmol}$): $\text{CO}_2=\boxed{12.39\%}$, $\text{O}_2=\boxed{3.72\%}$, $\text{N}_2=\boxed{83.89\%}$
- $P_v=(16/145.09)(101.325)=11.17\text{ kPa}\Rightarrow T_{dp}=\boxed{47.7\ ^\circ\text{C}}$

**4. Natural gas (85% $\text{CH}_4$, 12% $\text{C}_2\text{H}_6$, 3% $\text{C}_3\text{H}_8$), 25% EA, $0.50\text{ m}^3/\text{s}$, $25\ ^\circ\text{C}$, 1 atm.**

- $b=1.18$, $c=2.18$, $a_t=2.27$, $a=2.8375$, $d=0.5675$, $\text{N}_2=10.669$
- $(A/F)_{\text{molal}}=2.8375+10.669=\boxed{13.51\text{ mol/mol}}$
- $Q_{\text{fg}}=(1.18+2.18+0.5675+10.669)(0.50)=\boxed{7.30\text{ m}^3/\text{s}}$
- $M_f=18.568\Rightarrow (A/F)_a=(13.507)(28.97)/18.568=\boxed{21.07\text{ kg/kg}}$
- $P_v=(2.18/14.60)(101.325)=15.13\text{ kPa}\Rightarrow T_{dp}=\boxed{54.1\ ^\circ\text{C}}$

**5. Boiler test Orsat.** Ex. 1 coal ($W_{ta}=10.287$), $\text{CO}_2$ 15.76%, CO 0.03%, $\text{O}_2$ 3.13%, $\text{N}_2$ 81.11%.

- $W_{aa}=(76.4)(81.11)/[32.72(15.79)]=\boxed{11.99\text{ kg/kg}}$
- $\%\text{EA}_{A/F}=(11.994-10.287)/10.287\times 100=\boxed{16.6\%}$
- $\%\text{EA}_{\text{O}_2}=(3.13-0.015)/[0.264(81.11)-3.115]\times 100=\boxed{17.0\%}$

**6. Flue gas mass and $R$.** Ex. 5 ($W_{aa}=11.994$), coal rate $8{,}985\text{ kg/h}$.

- $w_{fg}=11.994+1-0.101=\boxed{12.89\text{ kg/kg}}$; $\dot{W}_{fg}=\boxed{115{,}846\text{ kg/h}}$
- $W_{dg,\text{mass}}=11.994+1-(0.405+0.037+0.101)=\boxed{12.45\text{ kg/kg}}$
- $W_{dg,\text{C}}=\frac{11(15.76)+8(3.13)+7(81.14)}{3(15.79)}(0.764+0.014/2.67)=\boxed{12.45\text{ kg/kg}}$
- $M_{dg}=3065.52/100.03=\boxed{30.65\text{ kg/kmol}}$; $R_{dg}=8.314/30.65=\boxed{0.271\text{ kJ/kg}\cdot\text{K}}$

**7. Unknown fuel from Orsat.** $\text{CO}_2$ 11.85%, CO 0.62%, $\text{O}_2$ 3.24%, $\text{N}_2$ 84.29%.

- $a=84.29/3.76=22.418$, $x=12.47$, $w=14.035$, $y=28.07$
- $y/x=\boxed{2.25}$ ($\text{C}_8\text{H}_{18}$); $\%\text{TA}=22.418/19.488\times 100=\boxed{115.0\%}$
- $(A/F)_a=[32(22.418)+28(84.29)]/[12(12.47)+28.07]=\boxed{17.32\text{ kg/kg}}$

**8. Methane HHV, LHV, and $T_{ad}$** (theoretical air, $25\ ^\circ\text{C}$).

- $\bar{h}_{R,v}=-802{,}310\text{ kJ/kmol}\Rightarrow \text{LHV}=802{,}310/16.043=\boxed{50{,}010\text{ kJ/kg}}$
- $\bar{h}_{R,l}=-890{,}330\text{ kJ/kmol}\Rightarrow \text{HHV}=890{,}330/16.043=\boxed{55{,}496\text{ kJ/kg}}$
- Trial: 790,154 kJ (2300 K) and 812,190 kJ (2350 K) $\Rightarrow T_{ad}=\boxed{2328\text{ K}}$

## 4. Traps

1. **Available hydrogen is $H-O/8$,** not $H$; in gas mixtures, subtract fuel $\text{O}_2$ from $\text{O}_2$ needed.
2. **Theoretical-air constants:** $11.5,34.5,4.3$ assumes $23.2\%\ \text{O}_2$; $11.6,34.8,4.35$ assumes $23\%\ \text{O}_2$.
3. **Air molar mass:** $32/28$ for $\text{O}_2/\text{N}_2$ runs $0.4\%$ below $M_{\text{air}}=28.97$; never mix them in one problem.
4. **Actual-air Orsat constant:** Use $1/32.72$ for $C$ in percent (76.4); use $3.056$ for $C$ as a fraction (0.764).
5. **Orsat is dry and folds $\text{SO}_2$ into $\text{CO}_2$.** Find water vapor by oxygen or hydrogen balance before computing dew point or wet fractions.
6. **In the $\text{O}_2$ excess-air formula, subtract $\text{CO}/2$ from $\text{O}_2$.**
7. **Equivalence ratio $\phi=(A/F)_t/(A/F)_a$:** Below 1 is lean; above 1 is rich. Percent theoretical air $=100+\%\text{EA}$.
8. **Equal mole and volume ratios need equal $T$ and $P$.** Convert flue gas volume to stack temperature for fan and chimney sizing.
9. **Printed Capote & Mandawe slips:** Example 4 (p. 261) prints $b=1.28$ then uses $1.18$; dry gas balance (p. 258) omits $M$ and subtracts $\text{SO}_2$. Use $W_{dg}=W_{aa}+1-(9H+M+A)$.
10. **Inconsistent Orsat data:** If a fuel formula is given and $\text{O}_2$ and C-N methods disagree sharply, follow the C-N route to match the board key.
