---
type: drill-set
generated: drill_to_md
drill: ipe-process-industries
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE Roadmap 11.8 Major Process Industries"
companion: "[[Major Process Industries and Industrial Plants]]"
tags:
  - drill
---
# Major Process Industries and Industrial Plants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Major Process Industries and Industrial Plants]].

## Formulas from memory

> [!question]- IPF1. Cement dry raw-meal-to-clinker ratio from raw meal loss on ignition (LOI)
> $m_{\text{raw}}/m_{\text{clinker}} = 1/(1 - \text{LOI})$, where $\text{LOI}$ is the decimal mass fraction lost on calcination

> [!question]- IPF2. Finished cement output from clinker rate and gypsum mass fraction on cement
> $\dot m_{\text{cement}} = \dot m_{\text{clinker}}/(1 - x_g)$, where $x_g$ is gypsum fraction of total cement (typically $0.03\text{--}0.05$)

> [!question]- IPF3. Kiln or furnace fuel mass rate from specific energy consumption (SEC)
> $\dot m_f = (\dot m_{\text{prod}} \cdot \text{SEC})/\text{LHV}$ (consistent mass units)

> [!question]- IPF4. Stoichiometric iron mass fraction in pure hematite ($\text{Fe}_2\text{O}_3$)
> $w_{\text{Fe}} = 2(55.845)/159.69 = 0.69945$ ($69.95\ \%$ Fe)

> [!question]- IPF5. Multiple-effect evaporator dissolved-solids conservation and exhaust steam demand
> $\dot m_{\text{in}} x_{\text{in}} = \dot m_{\text{out}} x_{\text{out}}$ and $\dot m_{\text{steam}} = (\dot m_{\text{in}} - \dot m_{\text{out}})/E$, where $E$ is steam economy

> [!question]- IPF6. Bagasse or black liquor recovery boiler steam generation rate
> $\dot m_s = (\dot m_f \cdot \text{HHV} \cdot \eta_b)/(h_{\text{steam}} - h_f)$

> [!question]- IPF7. Pulp air-dry metric ton (ADt) to oven-dry metric ton (ODt) conversion
> $1\ \text{ADt} = 0.90\ \text{ODt}$ ($10\ \%$ moisture standard)

> [!question]- IPF8. Dryer bone-dry weight (BDW) conservation and water evaporated
> $\text{BDW} = \dot m_{\text{in}}(1 - \text{MC}_{\text{in}}) = \dot m_{\text{out}}(1 - \text{MC}_{\text{out}})$; $\dot m_{\text{evap}} = \dot m_{\text{in}} - \dot m_{\text{out}}$

> [!question]- IPF9. Moisture regain (dry basis) from wet-basis moisture content
> $R = \dfrac{m_w}{\text{BDW}} = \dfrac{\text{MC}_{\text{wb}}}{1 - \text{MC}_{\text{wb}}}$

> [!question]- IPF10. Dryer air mass flow and steam-coil heater duty
> $\dot m_{\text{da}} = \dot m_{\text{evap}}/(W_3 - W_2)$; $\dot Q_{\text{heater}} = \dot m_{\text{da}}(h_2 - h_1)$

> [!question]- IPF11. Crude oil specific gravity at $15.6\ ^\circ\text{C}$ from API gravity and barrel conversion
> $SG_{15.6} = \dfrac{141.5}{131.5 + {}^\circ\text{API}}$; $1\ \text{bbl} = 0.158987\ \text{m}^3$

> [!question]- IPF12. Cryogenic ASU dry-air mass feed rate and $s$-stage compressor ideal power
> $\dot m_{\text{air}} = \dfrac{\dot m_{\text{O}_2,\text{pure}}}{0.2314\,\eta_{\text{rec}}}$; $\dot W_{\text{ideal}} = \dfrac{s n \dot m_{\text{air}} R T_1}{n-1}\left[(P_2/P_1)^{(n-1)/(sn)} - 1\right]$


## Problems with fresh numbers

### IP1

A dry-process rotary cement kiln with a precalciner produces 3000 t/day of clinker from dry raw meal having 37% loss on ignition (LOI). Specific thermal energy consumption is 3350 kJ/kg clinker, fired with coal of LHV = 28500 kJ/kg. Finish grinding blends 4.5% gypsum by mass of total cement and requires 36 kWh/t cement.

> [!question]- Part 1. Find the required dry raw meal feed rate (t/h).
> **Hint**
>
> m_raw = m_clinker / (1 - LOI), with tpd / 24 = t/h
>
> **Work**
>
> $\dot m_{\text{clinker}} = 3000/24 = 125.00$ t/h; $\dot m_{\text{raw}} = 125.00/(1 - 37/100) = 198.41$ t/h
>
> **Answer:** $m_raw = 198.41$ t/h

> [!question]- Part 2. Find the coal firing rate (t/h).
> **Hint**
>
> m_coal = m_clinker * SEC / LHV
>
> **Work**
>
> $\dot m_{\text{coal}} = 125.00 \times 3350 / 28500 = 14.693$ t/h
>
> **Answer:** $m_coal = 14.693$ t/h

> [!question]- Part 3. Find the finish-mill electrical power (MW).
> **Hint**
>
> m_cement = m_clinker / (1 - x_g); P = m_cement * kWh/t / 1000
>
> **Work**
>
> $\dot m_{\text{cement}} = 125.00/(1 - 4.5/100) = 130.89$ t/h; $P_{\text{mill}} = 130.89 \times 36 / 1000 = 4.712$ MW
>
> **Answer:** $P_mill = 4.712$ MW

### IP2

A blast furnace produces 3600 t/day of hot metal containing 94.5% Fe with 97.5% iron recovery from ore containing 85% Fe2O3 (M_Fe = 55.845, M_O = 16.00). In the BOF, 99.5% pure O2 gas oxidizes hot metal from 4.4% C down to 0.1% C (85% to CO, balance to CO2) and oxidizes 0.6% Si to SiO2 (M_C = 12.011, M_Si = 28.085, V_m = 22.414 Nm3/kmol).

> [!question]- Part 1. Find the iron ore feed rate required (t/h).
> **Hint**
>
> w_Fe,ore = (%Fe2O3)*(111.69/159.69); m_ore = m_HM * w_Fe,HM / (eta_rec * w_Fe,ore)
>
> **Work**
>
> $w_{\text{Fe,ore}} = (85/100)(111.69/159.69) = 0.5945$; $\dot m_{\text{ore}} = 150.00 \times (94.5/100) / ((97.5/100) \times 0.5945) = 244.55$ t/h
>
> **Answer:** $m_ore = 244.55$ t/h

> [!question]- Part 2. Find the stoichiometric 99.5% O2 gas volume required per metric ton of hot metal (Nm3/t HM).
> **Hint**
>
> 0.5 kmol O2 per kmol C to CO, 1.0 per kmol C to CO2, 1.0 per kmol Si to SiO2; divide by 0.995 purity
>
> **Work**
>
> $n_{\text{O}_2} = (43.00/12.011)(0.5 \times 85/100 + 1 - 85/100) + (6.00/28.085) = 2.2722$ kmol; $V = 2.2722 \times 22.414 / 0.995 = 51.18$ Nm3/t HM
>
> **Answer:** $V_O2 = 51.18$ Nm3/t

### IP3

A cane sugar central crushes 4800 t cane/day and extracts 102% mixed juice on cane at 13.5 deg Brix. A quadruple-effect evaporator (steam economy 3.5) concentrates the juice to 65 deg Brix syrup. Wet bagasse (29% on cane, HHV = 8800 kJ/kg) fires a boiler at 72% efficiency with steam enthalpy rise dh = 2780 kJ/kg.

> [!question]- Part 1. Find the water evaporated in the quadruple-effect evaporator (t/h).
> **Hint**
>
> m_syrup = m_juice * (Brix_in / Brix_out); m_evap = m_juice - m_syrup
>
> **Work**
>
> $\dot m_{\text{juice}} = 204.00$ t/h; $\dot m_{\text{syrup}} = 204.00(13.5/65) = 42.37$ t/h; $\dot m_{\text{evap}} = 161.63$ t/h
>
> **Answer:** $m_evap = 161.63$ t/h

> [!question]- Part 2. Find the exhaust steam flow supplied to the first effect (t/h).
> **Hint**
>
> m_exh = m_evap / steam economy
>
> **Work**
>
> $\dot m_{\text{exh}} = 161.63 / 3.5 = 46.18$ t/h
>
> **Answer:** $m_exh = 46.18$ t/h

> [!question]- Part 3. Find the high-pressure steam generated by the bagasse boiler (t/h).
> **Hint**
>
> m_HP = m_bag * HHV * eta_b / dh
>
> **Work**
>
> $\dot m_{\text{bag}} = 58.00$ t/h; $\dot m_{\text{HP}} = 58.00 \times 8800 \times (72/100) / 2780 = 132.19$ t/h
>
> **Answer:** $m_HP = 132.19$ t/h

### IP4

A Kraft pulp mill produces 1200 ADt/day of pulp (1 ADt = 0.90 ODt) at 48% oven-dry wood yield. Weak black liquor leaves washers at 16% dry solids (1.6 t dry BLS/ADt) and is concentrated to 75% dry solids before firing in a recovery boiler (dry BLS HHV = 14200 kJ/kg, boiler efficiency = 68%, steam enthalpy rise dh = 2750 kJ/kg).

> [!question]- Part 1. Find the oven-dry wood chip input required (ODt/day).
> **Hint**
>
> Convert ADt to ODt (* 0.90), then divide by oven-dry yield
>
> **Work**
>
> $\dot m_{\text{OD wood}} = (1200 \times 0.90)/(48/100) = 2,250.00$ ODt/day
>
> **Answer:** $m_wood = 2,250.00$ ODt/d

> [!question]- Part 2. Find the water evaporated in the black liquor evaporators (t/h).
> **Hint**
>
> m_evap = m_BLS * (1/x_in - 1/x_out)
>
> **Work**
>
> $\dot m_{\text{BLS}} = 80.00$ t/h; $\dot m_{\text{evap}} = 80.00(100/16 - 100/75) = 393.33$ t/h
>
> **Answer:** $m_evap = 393.33$ t/h

> [!question]- Part 3. Find the high-pressure steam generated by the recovery boiler (t/h).
> **Hint**
>
> m_steam = m_BLS * HHV * eta_r / dh
>
> **Work**
>
> $\dot m_{\text{steam}} = 80.00 \times 14200 \times (68/100) / 2750 = 280.90$ t/h
>
> **Answer:** $m_steam = 280.90$ t/h

### IP5

A continuous paddy tower dryer receives 3500 kg/h of wet grain at 22% moisture (wet basis) and discharges grain at 14% moisture (wet basis). Heating air enters the chamber at W2 = 0.014 kg/kg da after gaining dh_air = 26 kJ/kg da in a steam coil, and exhausts at W3 = 0.024 kg/kg da.

> [!question]- Part 1. Find the dried grain output (kg/h) and water evaporated (kg/h).
> **Hint**
>
> Conserve bone-dry weight: BDW = m_in*(1 - MC_in); m_out = BDW/(1 - MC_out)
>
> **Work**
>
> $\text{BDW} = 2,730.00$ kg/h; $\dot m_{\text{out}} = 2,730.00/(1 - 14/100) = 3,174.42$ kg/h; $\dot m_{\text{evap}} = 3500 - 3,174.42 = 325.58$ kg/h
>
> **Answer:** $m_out = 3,174.42$ kg/h; $m_evap = 325.58$ kg/h

> [!question]- Part 2. Find the steam-coil heater duty (kW).
> **Hint**
>
> m_da = m_evap / (W3 - W2) in kg/s; Q = m_da * dh_air
>
> **Work**
>
> $\dot m_{\text{da}} = 9.044$ kg/s; $\dot Q_{\text{heater}} = 9.044 \times 26 = 235.14$ kW
>
> **Answer:** $Q_heater = 235.14$ kW

### IP6

A float-glass melter pulls 350 t/day of glass absorbing 1800 kJ/kg, with 4000 kW chamber wall losses. Fuel oil (LHV = 40500 kJ/kg, AFR = 15.2 kg air/kg fuel) leaves flue gas at 1450 C (cp_fg = 1.25 kJ/kg-K, ambient 25 C). Regenerators preheat air to 1050 C (cp_air = 1.10 kJ/kg-K).

> [!question]- Part 1. Find the fuel firing rate with regenerative air preheat (kg/s).
> **Hint**
>
> q_avail,B = LHV - (1+AFR)*cp_fg*(T_fg-25) + AFR*cp_air*(T_pre-25); m_f = Q_chamber / q_avail,B
>
> **Work**
>
> $\dot Q_{\text{chamber}} = 11,291.7$ kW; $q_{\text{avail,B}} = 28,781.8$ kJ/kg; $\dot m_{f,B} = 11,291.7 / 28,781.8 = 0.3923$ kg/s
>
> **Answer:** $m_fuel,B = 0.3923$ kg/s

> [!question]- Part 2. Find the percentage fuel saving compared to firing with unheated 25 C air (%).
> **Hint**
>
> % saving = (m_f,A - m_f,B) / m_f,A * 100%
>
> **Work**
>
> $\dot m_{f,A} = 0.9698$ kg/s; $\text{Saving} = (0.9698 - 0.3923)/0.9698 \times 100 = 59.54$%
>
> **Answer:** $Saving = 59.54$ %

### IP7

(a) A refinery processes 80000 bbl/day of 32 deg API crude oil (15.6 C) that yields 38% atmospheric residue by mass. (b) A cryogenic ASU supplies 750 t/day of 99.6% pure O2 (by mass) at 95% O2 recovery from air (23.14% O2 by mass). Its 3-stage MAC (perfect intercooling to 25 C, n = 1.4, eta_c = 82%, R = 0.287 kJ/kg-K) compresses air from 101.325 kPa to 550 kPa.

> [!question]- Part 1. Find the atmospheric residue mass flow rate sent to vacuum distillation (t/h).
> **Hint**
>
> SG = 141.5/(131.5 + API); m_crude = bbl/d * 0.158987 * SG / 24
>
> **Work**
>
> $SG = 0.8654$; $\dot m_{\text{crude}} = 458.65$ t/h; $\dot m_{\text{res}} = 458.65 \times (38/100) = 174.29$ t/h
>
> **Answer:** $m_res = 174.29$ t/h

> [!question]- Part 2. Find the dry-air feed rate (kg/s) and MAC shaft power (MW).
> **Hint**
>
> m_air = m_O2,pure / (eta_rec * 0.2314); use 3-stage compressor power / 0.82
>
> **Work**
>
> $\dot m_{\text{air}} = 39.33$ kg/s; $P_{\text{shaft}} = 7.53$ MW
>
> **Answer:** $m_air = 39.33$ kg/s; $P_MAC = 7.533$ MW


## Terms

> [!question]- IPT1. Calcination vs. clinkerization (cement)
> Calcination is endothermic decomposition of CaCO3 to CaO + CO2 at 800-900 C (mostly in the precalciner); clinkerization is sintering at 1,400-1,450 C in the rotary kiln to form C3S/C2S.

> [!question]- IPT2. Tertiary air (cement plant)
> Preheated air (~800 C) ducted directly from the reciprocating grate cooler to the precalciner burners so it bypasses the rotary kiln.

> [!question]- IPT3. Hot metal vs. Direct Reduced Iron (DRI)
> Hot metal is molten iron (~4.2% C) tapped from a blast furnace; DRI (sponge iron) is solid-state reduced iron pellets made using H2/CO syngas at 850-950 C for EAF charging.

> [!question]- IPT4. Basic Oxygen Furnace (BOF) vs. Electric Arc Furnace (EAF)
> BOF refines molten hot metal exothermically by blowing 99.5% O2 through a lance (zero external fuel); EAF melts cold steel scrap and DRI using high-current graphite electrodes.

> [!question]- IPT5. Degrees Brix and apparent purity (sugar)
> Degrees Brix is the mass percentage of apparent dissolved solids in juice/syrup; apparent purity is the ratio of sucrose (pol) to Brix.

> [!question]- IPT6. Compound imbibition and bagasse
> Imbibition sprays hot water ahead of the last sugar mill and recirculates thin juice backward to leach sucrose; bagasse is the fibrous cane residue (~50% moisture) burned in CHP boilers.

> [!question]- IPT7. Affination (raw sugar refining)
> Mingling raw sugar crystals with warm syrup and centrifuging to wash off the outer molasses film before melting and decolorizing.

> [!question]- IPT8. White liquor, weak black liquor, and green liquor (Kraft pulping)
> White liquor (NaOH + Na2S) cooks wood chips; weak black liquor (spent liquor + dissolved lignin) washes off pulp; green liquor is dissolved recovery-boiler smelt (Na2CO3 + Na2S) before causticizing.

> [!question]- IPT9. Fourdrinier vs. twin-wire paper machine
> Fourdrinier drains diluted fiber stock downward through one horizontal moving wire; a twin-wire former sandwiches the stock jet between two converging wires for faster two-sided dewatering.

> [!question]- IPT10. Bone-dry weight (BDW) vs. regain (drying)
> BDW is constant solids mass after removing all moisture; regain is moisture mass divided by BDW, whereas moisture content is moisture mass divided by gross wet mass.

> [!question]- IPT11. Annealing lehr vs. float tin bath (glass)
> The molten tin bath (under N2/H2 gas) flattens molten glass ribbon at 1,050-600 C; the annealing lehr cools glass slowly through 550-480 C to relieve thermal stress.

> [!question]- IPT12. Linde double-column cryogenic ASU
> A thermally linked HP column (~5.5 bar) and LP column (~1.3 bar) sharing a reboiler-condenser that separates liquid air into O2 (-183.0 C), Ar (-185.9 C), and N2 (-195.8 C).


## Theory check

> [!question]- IPC1. Why does dry-process cement production consume roughly 3,100 kJ/kg clinker compared to 5,500 kJ/kg in a wet kiln?
> Dry feed avoids evaporating 30-40% slurry water inside the kiln, and multi-stage suspension preheaters plus precalciners transfer heat rapidly to suspended dust.

> [!question]- IPC2. Why is clinker quenched rapidly on a grate cooler instead of cooled slowly?
> Rapid cooling freezes reactive alite (C3S) crystals so they do not revert to C2S + CaO, while recovering heat into secondary and tertiary combustion air.

> [!question]- IPC3. What three distinct jobs does metallurgical coke perform inside an iron blast furnace?
> It supplies combustion heat, generates reducing CO gas, and provides a strong porous bed supporting the ore burden where iron and slag melt.

> [!question]- IPC4. Why do sugar mills use a 4- or 5-effect evaporator under vacuum instead of a single open pan?
> Reusing vapor from each effect as heating steam in the next multiplies steam economy to 3.5-4.5, and vacuum lowers boiling temperature to prevent sucrose caramelization.

> [!question]- IPC5. Why must Kraft black liquor be concentrated from 15% to over 70% solids before entering the recovery boiler?
> Liquor at 15% solids is 85% water and will not burn; removing water in evaporators lets dissolved lignin burn autogenously on the char bed and prevents smelt-water explosions.

> [!question]- IPC6. Why is subtracting wet-basis moisture percentages (e.g., 24% - 14%) wrong in dryer calculations?
> Wet-basis percentage divides water by total wet mass, which shrinks as water evaporates; only bone-dry solids mass stays constant across the dryer.

> [!question]- IPC7. How does a regenerative checker-brick glass furnace cut fuel use by roughly 50% compared to cold-air firing?
> Exhaust gas at ~1,450 C stores heat in brick chambers that alternate every 15-20 min to preheat incoming combustion air to ~1,100 C and return flue enthalpy to the melter.

> [!question]- IPC8. Why does a refinery use a vacuum distillation column (3-6 kPa abs) after the atmospheric column?
> Heating atmospheric residue above ~380 C at 1 atm causes thermal cracking and tube coking; vacuum lowers hydrocarbon boiling points so VGO distills below cracking temperature.
