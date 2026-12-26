---
type: drill-set
generated: drill_to_md
drill: chem-water-and-environmental-chemistry
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Chemistry for Engineers
semester: 1st Year - 1st Semester
topic: "Water and Environmental Chemistry"
companion: "[[Water and Environmental Chemistry - Reviewer]]"
tags:
  - drill
---
# Water and Environmental Chemistry - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Water and Environmental Chemistry - Reviewer]].

## Formulas from memory

> [!question]- WECF1. Conversion of an ion concentration $C_{\text{ion}}$ (mg/L) to $\text{mg/L as CaCO}_3$ via equivalent weight
> $$\text{Conc. (mg/L as CaCO}_3) = \frac{C_{\text{ion}}}{EW_{\text{ion}}} \times EW_{\text{CaCO}_3} = \left(\frac{C_{\text{ion}}}{M_{\text{ion}}/z}\right) \times 50.045$$ with $EW_{\text{CaCO}_3} = 50.045\text{ g/eq}$ (board rounding $50\text{ g/eq}$).

> [!question]- WECF2. Partition rules for Total Hardness ($\text{TH}$), Carbonate Hardness ($\text{CH}$), and Non-Carbonate Hardness ($\text{NCH}$)
> $$\text{TH} = [\text{Ca}^{2+}] + [\text{Mg}^{2+}], \qquad \text{CH} = \min(\text{TH}, \text{Alk}), \qquad \text{NCH} = \max(0, \text{TH} - \text{Alk})$$ with all terms in $\text{mg/L as CaCO}_3$ (or $\text{meq/L}$).

> [!question]- WECF3. Fouled overall heat-transfer coefficient $U_{\text{fouled}}$ with mineral scale of thickness $\delta_{\text{scale}}$ and conductivity $k_{\text{scale}}$
> $$\frac{1}{U_{\text{fouled}}} = \frac{1}{U_{\text{clean}}} + R_f = \frac{1}{U_{\text{clean}}} + \frac{\delta_{\text{scale}}}{k_{\text{scale}}}$$ with $U$ in $\text{W/(m}^2\cdot{}^\circ\text{C)}$, $\delta_{\text{scale}}$ in $\text{m}$, and $k_{\text{scale}}$ in $\text{W/(m}\cdot\text{K)}$.

> [!question]- WECF4. Theoretical hydrated lime ($\text{Ca(OH)}_2$) and soda ash ($\text{Na}_2\text{CO}_3$) demands in lime-soda softening (in $\text{meq/L}$)
> $$\text{Lime (meq/L)} = [\text{CO}_2] + [\text{Alk}] + [\text{Mg}^{2+}], \qquad \text{Soda Ash (meq/L)} = \text{NCH} = \max(0, \text{TH} - \text{Alk})$$ using $EW_{\text{Ca(OH)}_2} = 37.05\text{ mg/meq}$ and $EW_{\text{Na}_2\text{CO}_3} = 53.00\text{ mg/meq}$.

> [!question]- WECF5. Boiler Cycles of Concentration ($\text{COC}$), percent blowdown ($\%B$), and blowdown mass flow $B$ in terms of steam rate $S$
> $$\text{COC} = \frac{C_B}{C_F} = \frac{F}{B}, \qquad \%B = \frac{C_F}{C_B} \times 100\%, \qquad B = S\left(\frac{C_F}{C_B - C_F}\right)$$ with $F = S + B$ and zero salt carryover in steam ($C_S = 0$).

> [!question]- WECF6. Stoichiometric oxygen-scavenging reactions and mass ratios for sodium sulfite ($\text{Na}_2\text{SO}_3$) and hydrazine ($\text{N}_2\text{H}_4$)
> $$2\text{Na}_2\text{SO}_3 + \text{O}_2 \to 2\text{Na}_2\text{SO}_4 \quad (7.88\text{ mg Na}_2\text{SO}_3/\text{mg O}_2)$$ $$\text{N}_2\text{H}_4 + \text{O}_2 \to \text{N}_2(g) + 2\text{H}_2\text{O}(l) \quad (1.00\text{ mg N}_2\text{H}_4/\text{mg O}_2)$$

> [!question]- WECF7. Unseeded and seeded 5-day Biochemical Oxygen Demand ($\text{BOD}_5$) equations
> $$\text{Unseeded: } \text{BOD}_5 = \frac{\text{DO}_i - \text{DO}_f}{P}, \qquad \text{Seeded: } \text{BOD}_5 = \frac{(\text{DO}_i - \text{DO}_f) - (B_i - B_f)(1 - P)}{P}$$ where $P = V_{\text{sample}}/V_{\text{bottle}}$ ($V_{\text{bottle}} = 300\text{ mL}$ standard).

> [!question]- WECF8. First-order carbonaceous BOD exertion equation and relation between $\text{BOD}_5$ and ultimate BOD ($L_0$)
> $$\text{BOD}_t = L_0(1 - e^{-kt}), \qquad L_0 = \frac{\text{BOD}_5}{1 - e^{-5k}}$$ where $k$ is the base-$e$ deoxygenation constant in $\text{d}^{-1}$ ($k_e = 2.3026\,k_{10}$).

> [!question]- WECF9. Streeter-Phelps dissolved oxygen deficit equation $D(t)$ for $k_r \ne k_d$
> $$D(t) = \frac{k_d L_0}{k_r - k_d}\left(e^{-k_d t} - e^{-k_r t}\right) + D_0 e^{-k_r t}$$ where $D(t) = \text{DO}_{\text{sat}} - \text{DO}(t)$ in $\text{mg/L}$ and $t$ is in days.

> [!question]- WECF10. Streeter-Phelps critical time $t_c$, critical deficit $D_c$, and minimum downstream $\text{DO}_{\min}$
> $$t_c = \frac{1}{k_r - k_d}\ln\left[\frac{k_r}{k_d}\left(1 - \frac{D_0(k_r - k_d)}{k_d L_0}\right)\right], \qquad D_c = \frac{k_d L_0}{k_r}e^{-k_d t_c}, \qquad \text{DO}_{\min} = \text{DO}_{\text{sat}} - D_c$$ with downstream distance $x_c = v_{\text{river}} t_c$.

> [!question]- WECF11. Wet-limestone FGD overall reaction and plant greenhouse-gas carbon footprint ($\text{CO}_2\text{e}$)
> $$\text{SO}_2 + \text{CaCO}_3 + \frac{1}{2}\text{O}_2 + 2\text{H}_2\text{O} \to \text{CaSO}_4\cdot 2\text{H}_2\text{O} + \text{CO}_2, \qquad \text{CO}_2\text{e} = \sum_i m_i \times \text{GWP}_{100,i}$$ with typical $\text{GWP}_{100}$ values: $\text{CO}_2 = 1$, $\text{CH}_4 = 28$, $\text{N}_2\text{O} = 273$.


## Problems with fresh numbers

### WECP1

A raw water analysis at $\text{pH} = 7.5$ reports $\text{Ca}^{2+} = 72.0\text{ mg/L}$, $\text{Mg}^{2+} = 25.2\text{ mg/L}$, and $\text{HCO}_3^- = 164.7\text{ mg/L}$ (negligible $\text{CO}_3^{2-}$ and $\text{OH}^-$). Use $EW_{\text{CaCO}_3} = 50.045$, $EW_{\text{Ca}} = 20.039$, $EW_{\text{Mg}} = 12.152$, and $EW_{\text{HCO}_3} = 61.017\text{ mg/meq}$.

> [!question]- Part 1. Find the Total Hardness ($\text{TH}$) and Total Alkalinity ($\text{Alk}$) in $\text{mg/L as CaCO}_3$.
> **Hint**
>
> Convert each ion to $\text{meq/L} = C/EW$ and multiply by $50.045$.
>
> **Work**
>
> $\text{Ca}^{2+} = (72.0/20.039)(50.045) = 179.81$, $\text{Mg}^{2+} = (25.2/12.152)(50.045) = 103.78$, so $\text{TH} = 283.59\text{ mg/L as CaCO}_3$. $\text{Alk} = (164.7/61.017)(50.045) = 135.08\text{ mg/L as CaCO}_3$.
>
> **Answer:** $TH = 283.6$ mg/L as CaCO3; $Alk = 135.1$ mg/L as CaCO3

> [!question]- Part 2. Partition $\text{TH}$ into Temporary Carbonate Hardness ($\text{CH}$) and Permanent Non-Carbonate Hardness ($\text{NCH}$) in $\text{mg/L as CaCO}_3$.
> **Hint**
>
> $\text{CH} = \min(\text{TH}, \text{Alk})$ and $\text{NCH} = \text{TH} - \text{CH}$.
>
> **Work**
>
> Since $\text{Alk} < \text{TH}$, $\text{CH} = 135.08\text{ mg/L as CaCO}_3$ and $\text{NCH} = 283.59 - 135.08 = 148.51\text{ mg/L as CaCO}_3$.
>
> **Answer:** $CH = 135.1$ mg/L as CaCO3; $NCH = 148.5$ mg/L as CaCO3

### WECP2

An industrial plant softens $Q = 1400\text{ m}^3/\text{day}$ of raw water containing $\text{CO}_2 = 15.4\text{ mg/L}$, $\text{Ca}^{2+} = 70.0\text{ mg/L}$, $\text{Mg}^{2+} = 26.7\text{ mg/L}$, and $\text{HCO}_3^- = 256.2\text{ mg/L}$. Commercial hydrated lime ($\text{Ca(OH)}_2$, $EW = 37.047$) is $85\%$ pure and soda ash ($\text{Na}_2\text{CO}_3$, $EW = 52.995$) is $97\%$ pure.

> [!question]- Part 1. Find the required commercial hydrated lime mass flow in $\text{kg/day}$.
> **Hint**
>
> $\text{meq}_{\text{lime}} = [\text{CO}_2] + [\text{Alk}] + [\text{Mg}^{2+}]$; multiply by $37.047$ and $Q/1000$, then divide by purity.
>
> **Work**
>
> $\text{meq}_{\text{lime}} = 0.700 + 4.199 + 2.199 = 7.098\text{ meq/L}$. Pure dose $= 262.96\text{ mg/L}$. Commercial lime $= (262.96)(1400/1000)/(85/100) = 433.1\text{ kg/day}$.
>
> **Answer:** $Commercial lime = 433.1$ kg/day

> [!question]- Part 2. Find the required commercial soda ash mass flow in $\text{kg/day}$.
> **Hint**
>
> $\text{meq}_{\text{soda}} = \text{TH} - \text{Alk}$; multiply by $52.995$ and $Q/1000$, then divide by purity.
>
> **Work**
>
> $\text{NCH} = 5.692 - 4.199 = 1.494\text{ meq/L}$. Pure dose $= 79.15\text{ mg/L}$. Commercial soda ash $= (79.15)(1400/1000)/(97/100) = 114.2\text{ kg/day}$.
>
> **Answer:** $Commercial soda ash = 114.2$ kg/day

### WECP3

A sodium-zeolite softener treats $Q = 9.0\text{ m}^3/\text{h}$ of water with $\text{TH} = 190\text{ mg/L as CaCO}_3$. The column holds $V_{\text{resin}} = 1.20\text{ m}^3$ of resin rated at $57.5\text{ kg CaCO}_3/\text{m}^3$ resin, regenerated at $130\text{ kg NaCl/m}^3$ resin using $10\%\text{ w/w}$ brine ($\rho = 1.07\text{ kg/L}$).

> [!question]- Part 1. Find the total hardness removed per cycle ($\text{kg as CaCO}_3$) and the volume of water treated per cycle ($\text{m}^3$).
> **Hint**
>
> $C_{\text{cycle}} = V_{\text{resin}} \times \text{Cap}$ and $1\text{ mg/L} = 0.001\text{ kg/m}^3$.
>
> **Work**
>
> $C_{\text{cycle}} = (1.20)(57.5) = 69.0\text{ kg as CaCO}_3$. $V_{\text{water}} = 69.0 / (190/1000) = 363.2\text{ m}^3$.
>
> **Answer:** $C_cycle = 69.00$ kg as CaCO3; $V_water = 363.2$ m^3

> [!question]- Part 2. Find the service run time between regenerations in hours.
> **Hint**
>
> $t_{\text{run}} = V_{\text{water}} / Q$.
>
> **Work**
>
> $t_{\text{run}} = 363.2 / 9.0 = 40.4\text{ h}$.
>
> **Answer:** $t_run = 40.35$ h

> [!question]- Part 3. Find the $\text{NaCl}$ mass ($\text{kg}$) and $10\%$ brine volume ($\text{L}$) required per regeneration.
> **Hint**
>
> $m_{\text{NaCl}} = V_{\text{resin}} \times \text{dosage}$, $m_{\text{brine}} = m_{\text{NaCl}}/0.10$, $V_{\text{brine}} = m_{\text{brine}}/\rho$.
>
> **Work**
>
> $m_{\text{NaCl}} = (1.20)(130) = 156.0\text{ kg}$. $V_{\text{brine}} = (156.0/0.10)/1.07 = 1,457.9\text{ L}$.
>
> **Answer:** $m_NaCl = 156.0$ kg; $V_brine = 1,457.9$ L

### WECP4

A steam boiler delivers $S = 30000\text{ kg/h}$ of dry saturated steam ($C_S = 0$) from feedwater with $\text{TDS}_F = 220\text{ mg/L}$ while holding drum water at $\text{TDS}_B = 2000\text{ mg/L}$. Residual dissolved $\text{O}_2$ after thermal deaeration is $0.060\text{ mg/L}$, scavenged with $\text{Na}_2\text{SO}_3$ ($M = 126.043\text{ g/mol}$) at $10\%$ excess.

> [!question]- Part 1. Find the Cycles of Concentration ($\text{COC}$) and percent blowdown ($\%B$ of feedwater).
> **Hint**
>
> $\text{COC} = C_B/C_F$ and $\%B = (C_F/C_B)\times 100\%$.
>
> **Work**
>
> $\text{COC} = 2000/220 = 9.09$; $\%B = (220/2000)\times 100\% = 11.00\%$.
>
> **Answer:** $COC = 9.091$; $%B = 11.00$ %

> [!question]- Part 2. Find the blowdown rate $B$ and feedwater rate $F$ in $\text{kg/h}$.
> **Hint**
>
> $B = S \cdot C_F/(C_B - C_F)$ and $F = S + B$.
>
> **Work**
>
> $B = (30000)(220)/(2000 - 220) = 3,707.9\text{ kg/h}$; $F = 30000 + 3,707.9 = 33,707.9\text{ kg/h}$.
>
> **Answer:** $B = 3,707.9$ kg/h; $F = 33,707.9$ kg/h

> [!question]- Part 3. Find the required $\text{Na}_2\text{SO}_3$ dosing rate in $\text{g/h}$.
> **Hint**
>
> $\dot{m}_{\text{O}_2} = F \cdot C_{\text{O}_2}/1000$ (in $\text{g/h}$), then multiply by $2(126.043)/31.999 = 7.878$ and $(1 + \text{excess})$.
>
> **Work**
>
> $\dot{m}_{\text{O}_2} = (33,707.9)(0.060)/1000 = 2.022\text{ g/h}$. $\dot{m}_{\text{Na}_2\text{SO}_3} = (2.022)(7.878)(1 + 10/100) = 17.53\text{ g/h}$.
>
> **Answer:** $Na2SO3 dose = 17.53$ g/h

### WECP5

A $3.5\text{ mL}$ wastewater sample is diluted in a standard $300\text{ mL}$ BOD bottle with aerated, seeded water. Initial $\text{DO}_i = 8.30\text{ mg/L}$ drops to $\text{DO}_f = 4.20\text{ mg/L}$ after $5\text{ days}$ at $20\ ^\circ\text{C}$. A seeded blank drops from $B_i = 8.80\text{ mg/L}$ to $B_f = 7.80\text{ mg/L}$. The first-order base-$e$ deoxygenation constant is $k = 0.28\text{ d}^{-1}$.

> [!question]- Part 1. Find the dilution factor $P$ and the seeded $\text{BOD}_5$ in $\text{mg/L}$.
> **Hint**
>
> $P = V_s/300$ and $\text{BOD}_5 = [(\text{DO}_i - \text{DO}_f) - (B_i - B_f)(1 - P)]/P$.
>
> **Work**
>
> $P = 3.5/300 = 0.0117$. $\text{BOD}_5 = [(8.30 - 4.20) - (8.80 - 7.80)(1 - 0.0117)]/0.0117 = 266.7\text{ mg/L}$.
>
> **Answer:** $P = 0.01167$; $BOD5 = 266.7$ mg/L

> [!question]- Part 2. Find the ultimate carbonaceous BOD ($L_0$) in $\text{mg/L}$.
> **Hint**
>
> $L_0 = \text{BOD}_5 / (1 - e^{-5k})$.
>
> **Work**
>
> $L_0 = 266.7 / (1 - e^{-5(0.28)}) = 354.0\text{ mg/L}$.
>
> **Answer:** $L0 = 354.0$ mg/L

### WECP6

A wastewater effluent ($Q_w = 0.30\text{ m}^3/\text{s}$, $\text{BOD}_{5,w} = 140\text{ mg/L}$, $\text{DO}_w = 2.0\text{ mg/L}$) discharges into a river ($Q_r = 2.80\text{ m}^3/\text{s}$, $\text{BOD}_{5,r} = 2.0\text{ mg/L}$, $\text{DO}_r = 8.4\text{ mg/L}$, mean velocity $v = 0.50\text{ m/s}$). At $20\ ^\circ\text{C}$, $\text{DO}_{\text{sat}} = 9.09\text{ mg/L}$, $k_d = 0.28\text{ d}^{-1}$, and $k_r = 0.68\text{ d}^{-1}$ (base $e$).

> [!question]- Part 1. Find the mixed initial $\text{DO}_0$, initial deficit $D_0$, and ultimate BOD $L_0$ (all in $\text{mg/L}$).
> **Hint**
>
> Use flow-weighted averages for $\text{DO}_0$ and $\text{BOD}_{5,0}$, then $D_0 = \text{DO}_{\text{sat}} - \text{DO}_0$ and $L_0 = \text{BOD}_{5,0}/(1 - e^{-5k_d})$.
>
> **Work**
>
> $Q_{\text{mix}} = 3.10\text{ m}^3/\text{s}$, $\text{DO}_0 = 7.78\text{ mg/L}$, $D_0 = 9.09 - 7.78 = 1.31\text{ mg/L}$, $\text{BOD}_{5,0} = 15.35\text{ mg/L}$, $L_0 = 20.38\text{ mg/L}$.
>
> **Answer:** $DO0 = 7.781$ mg/L; $D0 = 1.309$ mg/L; $L0 = 20.38$ mg/L

> [!question]- Part 2. Find the critical time $t_c$ (days) and downstream distance $x_c$ (km).
> **Hint**
>
> $t_c = \frac{1}{k_r - k_d}\ln\left[\frac{k_r}{k_d}\left(1 - \frac{D_0(k_r - k_d)}{k_d L_0}\right)\right]$ and $x_c = v \cdot t_c \cdot 86.4$.
>
> **Work**
>
> $t_c = \ln(2.2057)/(0.68 - 0.28) = 1.98\text{ d}$; $x_c = (0.50)(1.98)(86.4) = 85.4\text{ km}$.
>
> **Answer:** $t_c = 1.978$ d; $x_c = 85.43$ km

> [!question]- Part 3. Find the critical deficit $D_c$ and minimum downstream dissolved oxygen $\text{DO}_{\min}$ (mg/L).
> **Hint**
>
> $D_c = (k_d L_0 / k_r)e^{-k_d t_c}$ and $\text{DO}_{\min} = \text{DO}_{\text{sat}} - D_c$.
>
> **Work**
>
> $D_c = (0.28 \times 20.38 / 0.68)e^{-(0.28)(1.98)} = 4.82\text{ mg/L}$; $\text{DO}_{\min} = 9.09 - 4.82 = 4.27\text{ mg/L}$.
>
> **Answer:** $D_c = 4.824$ mg/L; $DO_min = 4.266$ mg/L

### WECP7

A boiler burns $7500\text{ kg/h}$ of coal containing $3.4\%$ sulfur by mass, with $98\%$ oxidizing to $\text{SO}_2$. A wet-limestone FGD scrubber captures $92\%$ of $\text{SO}_2$ to form gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$). Alongside $9600\text{ kg/h}$ of combustion $\text{CO}_2$ and scrubber $\text{CO}_2$, the stack emits $2.2\text{ kg/h}$ of $\text{CH}_4$ ($\text{GWP}_{100} = 28$) and $0.18\text{ kg/h}$ of $\text{N}_2\text{O}$ ($\text{GWP}_{100} = 273$). Use $M_{\text{S}} = 32.065$, $M_{\text{SO}_2} = 64.064$, $M_{\text{CaCO}_3} = 100.087$, $M_{\text{gypsum}} = 172.171$, $M_{\text{CO}_2} = 44.010$.

> [!question]- Part 1. Find the $\text{SO}_2$ mass flow before and after the scrubber in $\text{kg/h}$.
> **Hint**
>
> $\dot{n}_{\text{SO}_2,\text{in}} = \dot{m}_{\text{S,ox}}/32.065$, then multiply by $64.064$ and $(1 - \eta)$.
>
> **Work**
>
> $\dot{m}_{\text{S,ox}} = 249.90\text{ kg/h}$, $\dot{n}_{\text{SO}_2,\text{in}} = 7.7935\text{ kmol/h}$, $\dot{m}_{\text{SO}_2,\text{in}} = 499.3\text{ kg/h}$, $\dot{m}_{\text{SO}_2,\text{out}} = 39.9\text{ kg/h}$.
>
> **Answer:** $SO2 in = 499.3$ kg/h; $SO2 out = 39.94$ kg/h

> [!question]- Part 2. Find the stoichiometric $\text{CaCO}_3$ consumed and gypsum formed in $\text{kg/h}$.
> **Hint**
>
> FGD stoichiometry is $1:1:1$ on captured $\text{SO}_2$ moles.
>
> **Work**
>
> $\dot{n}_{\text{cap}} = 7.1701\text{ kmol/h}$; $\dot{m}_{\text{CaCO}_3} = 717.6\text{ kg/h}$; $\dot{m}_{\text{gypsum}} = 1,234.5\text{ kg/h}$.
>
> **Answer:** $CaCO3 = 717.6$ kg/h; $Gypsum = 1,234.5$ kg/h

> [!question]- Part 3. Find the total plant GHG footprint in $\text{kg CO}_2\text{e/h}$.
> **Hint**
>
> Include combustion $\text{CO}_2$, scrubber $\text{CO}_2$ ($44.010 \times \dot{n}_{\text{cap}}$), $28\,m_{\text{CH}_4}$, and $273\,m_{\text{N}_2\text{O}}$.
>
> **Work**
>
> $\dot{m}_{\text{CO}_2,\text{scrubber}} = 315.55\text{ kg/h}$; $\text{CO}_2\text{e} = 9600 + 315.55 + (2.2)(28) + (0.18)(273) = 10,026.3\text{ kg CO}_2\text{e/h}$.
>
> **Answer:** $CO2e total = 10,026.3$ kg CO2e/h


## Terms

> [!question]- WECT1. Turbidity
> Optical cloudiness of water caused by finely divided suspended particles of clay, silt, and organic matter that scatter light (measured in $\text{NTU}$); removed by clarification and filtration.

> [!question]- WECT2. Salinity and salimeter (salinometer)
> Salinity is the total mass of dissolved inorganic salts (chiefly $\text{NaCl}$) in water ($\text{mg/L}$, $\text{ppm}$, or $\text{ppt}$). A salimeter is a hydrometer-type instrument calibrated to measure salt density ($0\text{ to }100\%$ of $26.4\%\text{ w/w}$ saturated brine).

> [!question]- WECT3. Chloride index ($\text{Cl}^-$) in river monitoring
> Elevated chloride concentration is a classic positive indicator of river pollution from domestic sewage or industrial effluent because $\text{Cl}^-$ is chemically conservative and does not biodegrade downstream.

> [!question]- WECT4. Phenolphthalein ($P$) alkalinity vs. Methyl-orange ($M$, total) alkalinity
> $P$ alkalinity (titrated to $\text{pH} \approx 8.3$) measures $\text{OH}^-$ plus half of $\text{CO}_3^{2-}$; total $M$ alkalinity (titrated to $\text{pH} \approx 4.5$) measures $\text{OH}^- + \text{CO}_3^{2-} + \text{HCO}_3^-$.

> [!question]- WECT5. Total Dissolved Solids (TDS)
> Combined concentration of all dissolved inorganic salts and small organics remaining after filtration ($0.45\text{ or }2.0\ \mu\text{m}$ filter) and evaporation at $180\ ^\circ\text{C}$.

> [!question]- WECT6. Temporary (carbonate) hardness vs. Permanent (non-carbonate) hardness
> Temporary hardness ($\text{Ca(HCO}_3)_2, \text{Mg(HCO}_3)_2$) precipitates as insoluble carbonate scale upon boiling. Permanent hardness ($\text{CaSO}_4, \text{MgSO}_4, \text{CaCl}_2, \text{MgCl}_2$) stays dissolved on boiling and requires lime-soda softening or ion exchange.

> [!question]- WECT7. USGS water hardness classification scale (in $\text{mg/L as CaCO}_3$)
> Soft: $0\text{ to }60$; Moderately hard: $60\text{ to }120$; Hard: $120\text{ to }180$; Very hard: $> 180\text{ mg/L as CaCO}_3$.

> [!question]- WECT8. Foaming, priming, and caustic embrittlement in boilers
> Foaming is a persistent surface froth from high TDS, oils, or excess alkalinity; priming is violent boiling carrying liquid water slugs into steam headers; caustic embrittlement is intergranular stress-corrosion cracking caused by concentrated $\text{NaOH}$ in stressed crevices.

> [!question]- WECT9. Biochemical Oxygen Demand ($\text{BOD}_5$) vs. Chemical Oxygen Demand ($\text{COD}$)
> $\text{BOD}_5$ measures biodegradable organics oxidized by aerobic microbes over $5\text{ days}$ at $20\ ^\circ\text{C}$ in the dark. $\text{COD}$ uses boiling $\text{K}_2\text{Cr}_2\text{O}_7/\text{H}_2\text{SO}_4$ ($2\text{ h}$) to oxidize both biodegradable and most recalcitrant organics ($\text{COD} \ge \text{BOD}_5$).

> [!question]- WECT10. Biosolids and landfill leachates
> Biosolids are stabilized, nutrient-rich organic solid wastes from biological wastewater treatment. Landfill leachates are highly concentrated polluted liquids formed as rainwater percolates through decomposing landfill refuse.

> [!question]- WECT11. Photochemical smog vs. Acid rain
> Photochemical smog consists of ground-level $\text{O}_3$ and $\text{PAN}$ formed from $\text{NO}_x + \text{VOC} + h\nu$. Acid rain ($\text{pH} < 5.0$) consists of weak $\text{H}_2\text{SO}_4$, $\text{HNO}_3$, and $\text{HCl}$ from stack $\text{SO}_x$, $\text{NO}_x$, and $\text{HCl}$.

> [!question]- WECT12. Mycotoxins
> Poisonous chemicals (such as aflatoxins) produced by molds (fungi) growing on damp stored biomass or agricultural feed.


## Theory check

> [!question]- WECC1. Why does boiling remove temporary hardness inside a kettle while leaving permanent hardness dissolved?
> Heating drives off dissolved $\text{CO}_2(g)$, shifting the bicarbonate equilibrium to precipitate insoluble $\text{CaCO}_3(s)$ and $\text{MgCO}_3(s)$. Sulfate and chloride anions do not decompose on boiling, so permanent hardness stays in solution.

> [!question]- WECC2. Why is aeration used on raw well water, whereas boiler feedwater requires thermal deaeration plus $\text{Na}_2\text{SO}_3$ or $\text{N}_2\text{H}_4$?
> Aeration strips volatile $\text{CO}_2$ and $\text{H}_2\text{S}$ but saturates water with dissolved $\text{O}_2$, which causes severe boiler pitting corrosion. Boiler feedwater must be heated in a thermal deaerator ($\text{O}_2 \le 7\text{ ppb}$) and polished with a chemical oxygen scavenger.

> [!question]- WECC3. Does sodium-zeolite ion exchange lower the Total Dissolved Solids (TDS) of hard water?
> No. It swaps each $\text{Ca}^{2+}$ or $\text{Mg}^{2+}$ ion for two $\text{Na}^+$ ions, leaving TDS roughly constant (or slightly higher in $\text{mg/L}$). Only two-bed demineralization ($\text{H}^+$/$\text{OH}^-$) or reverse osmosis lowers TDS.

> [!question]- WECC4. How does expected scaling affect steam-coil $U$ selection, and where should steam coils enter a corrosive tank?
> Scale exhibits inverse solubility and low thermal conductivity, so designers choose the lower end of the published $U$ range (for example, $550$ in $550\text{ to }1300\text{ W/(m}^2\cdot{}^\circ\text{C)}$). Coils in corrosive solutions must enter and exit through the top of the tank so joints stay above the liquid.

> [!question]- WECC5. An industrial effluent has $\text{BOD}_5 = 120\text{ mg/L}$ and $\text{COD} = 850\text{ mg/L}$. What does the $\text{BOD}_5/\text{COD}$ ratio indicate about treatment?
> $\text{BOD}_5/\text{COD} = 0.14 < 0.2$, meaning most organics are recalcitrant (non-biodegradable) or toxic to microbes; biological activated sludge alone will fail, so chemical oxidation, carbon adsorption, or membranes are needed.

> [!question]- WECC6. In the Streeter-Phelps model, if a river's reaeration constant $k_r$ doubles while discharge BOD stays fixed, how do $D_c$ and $t_c$ change?
> Faster atmospheric $\text{O}_2$ replenishment lowers the critical deficit $D_c$ (raising $\text{DO}_{\min}$) and shortens the critical time $t_c$ so the sag trough occurs closer to the outfall and recovers sooner.

> [!question]- WECC7. How do sulfuric acid plant stack emissions differ from gases produced by anaerobic decay of organic matter?
> Sulfuric acid plants emit $\text{SO}_2$, $\text{SO}_3$, and $\text{H}_2\text{SO}_4$ mist (not $\text{H}_2\text{S}$). Anaerobic decay of organic matter produces $\text{CH}_4$, $\text{NH}_3$, $\text{H}_2\text{S}$, and $\text{CO}_2$ (not $\text{SO}_2$).

> [!question]- WECC8. Contrast tropospheric vs. stratospheric ozone ($\text{O}_3$), and state the core RA 8749 limits for ambient $\text{PM}_{10}$, $\text{O}_3$, boiler $\text{SO}_2$, and Section 20.
> Stratospheric $\text{O}_3$ ($12\text{ to }50\text{ km}$) shields UV radiation and is catalytically destroyed by CFC-derived $\cdot\text{Cl}$ radicals; tropospheric $\text{O}_3$ is toxic photochemical smog. RA 8749 caps $\text{PM}_{10}$ at $150\ \mu\text{g/Ncm}$ ($24\text{ h}$), $\text{O}_3$ at $140\ \mu\text{g/Ncm}$ ($1\text{ h}$), boiler $\text{SO}_2$ at $1.5\text{ g/Ncm}$ (existing) / $0.7\text{ g/Ncm}$ (new), and bans toxic incineration under Section 20.
