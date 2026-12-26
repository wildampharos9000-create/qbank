---
type: drill-set
generated: drill_to_md
drill: ppe-boilers-alco
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Steam Generators (Boilers) (Agulan, Capote, Mallare & ALCO)"
companion: "[[Steam Generators (Boilers)]]"
tags:
  - drill
---
# Steam Generators (Boilers) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Steam Generators (Boilers)]].

## Formulas from memory

> [!question]- BLF1. Rated boiler horsepower
> $HS/0.91$ (water-tube); $HS/1.1$ (fire-tube), HS in m²

> [!question]- BLF2. Developed boiler horsepower
> $\dfrac{\dot m_s(h_s - h_f)}{35{,}322}$ with $\dot m_s$ in kg/h

> [!question]- BLF3. Percent rating
> $\dfrac{\text{Developed Bo.hp}}{\text{Rated Bo.hp}}\times 100$

> [!question]- BLF4. Factor of evaporation
> $FE = (h_s - h_f)/2257$, so $h_s - h_f = 2257\,FE$

> [!question]- BLF5. Boiler efficiency
> $\eta_b = \dfrac{\dot m_s(h_s - h_f)}{\dot m_f Q_h}$; add reheat and blowdown terms when given

> [!question]- BLF6. Net boiler efficiency
> $\dfrac{\dot m_s(h_s - h_f) - \text{auxiliary power}}{\dot m_f Q_h}$, one unit throughout

> [!question]- BLF7. Theoretical air, ALCO form
> $11.5C + 34.5(H - O/8) + 4.3S$ kg/kg, with fractions

> [!question]- BLF8. Dulong heating value
> $33{,}820C + 144{,}212(H - O/8) + 9304S$ kJ/kg

> [!question]- BLF9. Volume of air
> $V = \dot m_a R T/P$, $R_a = 0.287$

> [!question]- BLF10. kg/cm² to kPa (ALCO)
> $101.325/1.033 = 98.09$ kPa per kg/cm²

> [!question]- BLF11. Boiler efficiency from ASE and FE
> $\eta_b = \dfrac{\text{ASE} \times FE \times 2257}{Q_h}$, where $\text{ASE} = \dot m_s/\dot m_f$

> [!question]- BLF12. Fuel-oil higher heating value from API gravity (Cragoe)
> $Q_h = 41{,}130 + 139.6({}^\circ\text{API})$ kJ/kg


## Problems with fresh numbers

### BLA1

A water-tube boiler has 256 m² of heating surface, a factor of evaporation of 1.1 and a percent rating of 1.5 (as a ratio).

> [!question]- Part 1. Find the rated boiler horsepower.
> **Hint**
>
> $HS/0.91$
>
> **Work**
>
> $\text{Rated} = 281.32$ hp
>
> **Answer:** $rated = 281.32$ hp

> [!question]- Part 2. Find the actual steam rate.
> **Hint**
>
> developed = rating × rated; $\dot m_s = \text{Bo.hp}\times 35{,}322/(FE\times 2257)$
>
> **Work**
>
> $\text{Developed} = 421.98$ hp; $\dot m_s = 6,003.6$ kg/h
>
> **Answer:** $m_s = 6,003.6$ kg/h

> [!question]- Part 3. Find the equivalent evaporation from and at 100 °C.
> **Hint**
>
> $\dot m_s\times FE$
>
> **Work**
>
> $\dot m_e = 6,604$ kg/h
>
> **Answer:** $m_e = 6,604$ kg/h

### BLA2

A boiler must generate 50000 kg/h of saturated steam ($h_s$ = 2770 kJ/kg) from feedwater at $h_f$ = 300 kJ/kg. The furnace burns 4800 kg/h of coal at 0.8 boiler efficiency.

> [!question]- Part 1. Find the minimum heating value of the coal.
> **Hint**
>
> $Q_h = \dot m_s(h_s - h_f)/(\eta_b\dot m_f)$
>
> **Work**
>
> $Q_h = 32,161$ kJ/kg
>
> **Answer:** $Q_h = 32,161$ kJ/kg

> [!question]- Part 2. Find the developed boiler horsepower.
> **Hint**
>
> divide the heat absorbed per hour by 35,322
>
> **Work**
>
> $\text{Developed} = 3,496.40$ hp
>
> **Answer:** $Bo.hp = 3,496.40$ hp

### BLA3

The ASME evaporation units of a boiler are 24827000 kJ/h. The auxiliaries use 2 MW. The fuel supplies 32000000 kJ/h.

> [!question]- Part 1. Find the gross boiler efficiency.
> **Hint**
>
> output over fuel heat, both in kW
>
> **Work**
>
> $\eta = 77.58$ %
>
> **Answer:** $η_gross = 77.58$ %

> [!question]- Part 2. Find the net boiler efficiency.
> **Hint**
>
> subtract the auxiliary power from the output
>
> **Work**
>
> $\eta_{net} = 55.08$ %
>
> **Answer:** $η_net = 55.08$ %

### BLA4

A boiler generates 6.5 kg/s of steam at $h_s$ = 3200 kJ/kg and blows down 0.31 kg/s of saturated liquid at 1097.02 kJ/kg. Feedwater is at 629.87 kJ/kg. The furnace burns 0.8 kg/s of coal of 29000 kJ/kg.

> [!question]- Part 1. Find the feedwater flow.
> **Hint**
>
> steam plus blowdown
>
> **Work**
>
> $\dot m_{fw} = 6.81$ kg/s
>
> **Answer:** $m_fw = 6.810$ kg/s

> [!question]- Part 2. Find the boiler efficiency.
> **Hint**
>
> heat absorbed $= \dot m_s h_s + \dot m_{bo}h_{bo} - \dot m_{fw}h_f$
>
> **Work**
>
> $Q = 16,850.7$ kW; $\eta = 72.63$ %
>
> **Answer:** $η = 72.63$ %

### BLA5

A coal has C = 0.705, H = 0.045, O = 0.05, S = 0.03 by mass (fractions). A boiler of 200000 kg/h steaming capacity, FE = 1.2, efficiency 0.75, burns it with 1.4 times the theoretical air. Air at 20 °C and 101.325 kPa.

> [!question]- Part 1. Find the theoretical air-fuel ratio.
> **Hint**
>
> $11.5C + 34.5(H - O/8) + 4.3S$
>
> **Work**
>
> $\text{A/F}_{th} = 9.573$; actual $13.403$ kg/kg
>
> **Answer:** $A/F = 9.573$ kg/kg

> [!question]- Part 2. Find the Dulong heating value.
> **Hint**
>
> $33{,}820C + 144{,}212(H - O/8) + 9304S$
>
> **Work**
>
> $Q_h = 29,710$ kJ/kg
>
> **Answer:** $Q_h = 29,710$ kJ/kg

> [!question]- Part 3. Find the coal burned per hour and per 24 h in metric tons.
> **Hint**
>
> $\dot m_f = \dot m_s FE(2257)/(\eta_b Q_h)$
>
> **Work**
>
> $\dot m_f = 24,309$ kg/h; $583.4$ t/day
>
> **Answer:** $m_f = 24,309$ kg/h; $day = 583.4$ t

> [!question]- Part 4. Find the volume of air per hour.
> **Hint**
>
> $V = \dot m_a R T/P$
>
> **Work**
>
> $V = 270,395$ m³/h
>
> **Answer:** $V = 270,395$ m³/h

### BLA6

The actual specific evaporation of a boiler is 10 kg steam per kg of fuel, the factor of evaporation is 1.1 and the fuel heating value is 28000 kJ/kg.

> [!question]- Part 1. Find the boiler efficiency.
> **Hint**
>
> $\eta_b = (\dot m_s/\dot m_f)(2257\,FE)/Q_h$
>
> **Work**
>
> $\eta = 88.7$ %
>
> **Answer:** $η = 88.67$ %

### BLA7

A boiler on test generates 885000 lb of steam in 5 hours at $h_2$ = 1362.7 Btu/lb from feedwater at 249.1 Btu/lb. Efficiency 0.825; the coal has 13850 Btu/lb.

> [!question]- Part 1. Find the coal burned in short tons per hour.
> **Hint**
>
> $\dot m_f = \dot m_s(h_2 - h_1)/(\eta Q_h)$; 2000 lb per short ton
>
> **Work**
>
> $\dot m_s = 177,000$ lb/h; $\dot m_f = 17,250$ lb/h $= 8.63$ tons/h
>
> **Answer:** $m_f = 8.625$ short tons/h

### BLA8

A boiler makes 1000 kg/h of steam at FE = 1.3, efficiency 0.65, burning coal of 17500 kcal/kg ($1\ \text{kcal} = 4.187\ \text{kJ}$). The bunker holds 60000 kg.

> [!question]- Part 1. Find the coal rate and the hours the bunker lasts.
> **Hint**
>
> $\dot m_f = \dot m_s FE(2257)/(\eta Q)$
>
> **Work**
>
> $\dot m_f = 61.61$ kg/h; $t = 973.9$ h
>
> **Answer:** $m_f = 61.61$ kg/h; $t = 973.9$ h

### BLA9

The heating value of fuel supplied in a boiler is 40000 kJ/kg. The factor of evaporation is 1.08 and the actual specific evaporation is 10 kg steam/kg fuel.

> [!question]- Part 1. Find the boiler efficiency.
> **Hint**
>
> $\eta_b = \text{ASE} \times FE \times 2257 / Q_h$
>
> **Work**
>
> $\eta_b = 60.94$ %
>
> **Answer:** $η_b = 60.94$ %

### BLA10

An auxiliary boiler produces steam at 0.80 MPa ($h_f = 721$ kJ/kg, $h_{fg} = 2048$ kJ/kg) and 0.98 dryness from feedwater at 43 °C ($h_{fw} = 4.187\,t_{fw}$). The fuel oil has 25 °API gravity, burned at 1 metric tons per day at 0.75 boiler efficiency.

> [!question]- Part 1. Find the steam water rate in kg/h.
> **Hint**
>
> $Q_h = 41{,}130 + 139.6({}^\circ\text{API})$; $\dot m_s = \eta_b \dot m_f Q_h / (h_s - h_{fw})$
>
> **Work**
>
> $Q_h = 44,620$ kJ/kg; $\dot m_s = 547.2$ kg/h
>
> **Answer:** $m_s = 547.2$ kg/h

> [!question]- Part 2. Find the developed boiler horsepower.
> **Hint**
>
> $\text{Bo.hp} = \dot m_s(h_s - h_{fw})/35{,}322$
>
> **Work**
>
> $\text{Developed Bo.hp} = 39.48$ hp
>
> **Answer:** $Bo.hp = 39.48$ hp


## Terms

> [!question]- BLT1. Rated horsepower
> Set by heating surface, not by steam produced.

> [!question]- BLT2. Developed horsepower
> Set by the steam produced.

> [!question]- BLT3. ASME evaporation units
> Heat absorbed by the water and steam, $\dot m_s(h_s - h_f)$, in kJ/h.

> [!question]- BLT4. Equivalent evaporation
> $\dot m_s\times FE$: kg/h from and at 100 °C.

> [!question]- BLT5. Blowdown
> Water drawn off the drum to carry out dissolved solids; it carries its own enthalpy.

> [!question]- BLT6. Short ton
> 2000 lb (907 kg).

> [!question]- BLT7. Percent rating
> Developed over rated horsepower; above 100 % is normal.

> [!question]- BLT8. Economizer
> Heats feedwater with flue gas.


## Theory check

> [!question]- BLQ1. Which constant for water-tube, which for fire-tube?
> 0.91 and 1.1 m² per rated horsepower.

> [!question]- BLQ2. Board value of one boiler horsepower?
> 35,322 kJ/h (15.65 kg/h × 2257 kJ/kg).

> [!question]- BLQ3. Where do the ALCO stems misprint?
> No. 7 gives 30,000 kJ/h for 30,000,000; No. 13 gives 5 % for 65 %; No. 9 omits the 30 % excess air.

> [!question]- BLQ4. What does ALCO use to turn kg/cm² into kPa?
> $101.325/1.033$.

> [!question]- BLQ5. Where do the two theoretical-air coefficient sets come from?
> 23.0 % oxygen by mass gives 11.6, 34.8, 4.35; 23.2 % gives 11.5, 34.5, 4.3.

> [!question]- BLQ6. Feedwater flow when there is blowdown?
> Steam flow plus blowdown flow.
