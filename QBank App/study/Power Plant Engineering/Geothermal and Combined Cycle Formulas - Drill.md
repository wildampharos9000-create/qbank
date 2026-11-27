---
type: drill-set
generated: drill_to_md
drill: formula-sheet
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "Lessons 7 and 8"
companion: "[[P4C.11 Geothermal Power Plants]]"
board-subject: PIPE
tags:
  - drill
---
# Geothermal and Combined Cycle Formulas - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.11 Geothermal Power Plants]].

## Steam-table basics

### F1-1

Wet mixture at $h_f = 700$ and $h_{fg} = 2000$ kJ/kg, quality $x = 0.3$.

> [!question]- Part 1. Find $h$.
> **Hint**
>
> $h = h_f + x\,h_{fg}$
>
> **Work**
>
> $h = 700 + 0.3 \times 2000 = 1300$ kJ/kg
>
> **Answer:** $h = 1300$ kJ/kg

### F1-2

Wet mixture at $s_f = 2.0$ and $s_{fg} = 4.5$ kJ/kg·K, quality $x = 0.4$.

> [!question]- Part 1. Find $s$.
> **Hint**
>
> $s = s_f + x\,s_{fg}$
>
> **Work**
>
> $s = 2.0 + 0.4 \times 4.5 = 3.80$ kJ/kg·K
>
> **Answer:** $s = 3.800$ kJ/kg·K

### F1-3

Wet mixture at $v_f = 0.001$ and $v_{fg} = 1.2$ m³/kg, quality $x = 0.5$.

> [!question]- Part 1. Find $v$.
> **Hint**
>
> $v = v_f + x\,v_{fg}$
>
> **Work**
>
> $v = 0.001 + 0.5 \times 1.2 = 0.6010$ m³/kg
>
> **Answer:** $v = 0.6010$ m³/kg

### F1-4

A steam sample has $h = 1800$ kJ/kg. At its pressure $h_f = 600$ and $h_{fg} = 2400$ kJ/kg.

> [!question]- Part 1. Find the quality.
> **Hint**
>
> $x = (h - h_f)/h_{fg}$
>
> **Work**
>
> $x = (1800 - 600)/2400 = 0.5000$
>
> **Answer:** $x = 0.5000$

### F1-5

A steam sample has $s = 6.0$ kJ/kg·K. At its pressure $s_f = 1.5$ and $s_{fg} = 6.0$ kJ/kg·K.

> [!question]- Part 1. Find the quality.
> **Hint**
>
> $x = (s - s_f)/s_{fg}$
>
> **Work**
>
> $x = (6.0 - 1.5)/6.0 = 0.7500$
>
> **Answer:** $x = 0.7500$

### F1-6

You need $h_g$ at 450 kPa. The table gives $h_g = 2738.6$ kJ/kg at 400 kPa and $h_g = 2748.7$ kJ/kg at 500 kPa.

> [!question]- Part 1. Find the interpolation factor $f$ and then $h_g$.
> **Hint**
>
> $f = (X - X_{lo})/(X_{hi} - X_{lo})$; $Y = Y_{lo} + f\,(Y_{hi} - Y_{lo})$
>
> **Work**
>
> $f = (450 - 400)/(500 - 400) = 0.500$
>
> $h_g = 2738.6 + 0.500 \times (2748.7 - 2738.6) = 2743.65$ kJ/kg
>
> **Answer:** $f = 0.5000$; $h_g = 2,743.65$ kJ/kg

> [!question]- F1-7. Water is compressed liquid at 120 °C and 2 MPa. At which saturation state do you read its enthalpy?
> $h \approx h_f$ at the liquid\'s temperature, so $h_f$ at 120 °C. Never $h_f$ at 2 MPa (that is 212 °C).

### F1-8

A condenser gauge reads 650 mmHg vacuum with the atmosphere at 760 mmHg.

> [!question]- Part 1. Find the absolute pressure in mmHg and in kPa.
> **Hint**
>
> $P_{abs} = P_{atm} - P_{vac}$; $1\ \text{mmHg} = 0.13332$ kPa
>
> **Work**
>
> $P_{abs} = 760 - 650 = 110$ mmHg
>
> $P_{abs} = 110 \times 0.13332 = 14.67$ kPa
>
> **Answer:** $P_{abs} = 110.0$ mmHg; $P_{abs} = 14.67$ kPa

### F1-9

A boiler gauge reads 350 kPa. Atmosphere is 101.325 kPa.

> [!question]- Part 1. Find the absolute pressure.
> **Hint**
>
> $P_{abs} = P_{gauge} + P_{atm}$
>
> **Work**
>
> $P_{abs} = 350 + 101.325 = 451.325$ kPa
>
> **Answer:** $P_{abs} = 451.325$ kPa

### F1-10

A steam table is listed in bar and MPa, but the formulas here use kPa.

> [!question]- Part 1. Convert 2.5 bar and 0.8 MPa to kPa.
> **Hint**
>
> $1\ \text{bar} = 100$ kPa; $1\ \text{MPa} = 1000$ kPa
>
> **Work**
>
> $2.5 \times 100 = 250$ kPa; $0.8 \times 1000 = 800$ kPa
>
> **Answer:** $2.5\ \text{bar} = 250.0$ kPa; $0.8\ \text{MPa} = 800.0$ kPa


## Efficiencies and the power chain

### F2-1

A turbine takes steam at $h_{in} = 3200$ kJ/kg. The ideal exit is $h_{out} = 2300$ and the measured exit is $h_{out}' = 2450$ kJ/kg.

> [!question]- Part 1. Find the isentropic efficiency.
> **Hint**
>
> $e_t = (h_{in} - h_{out}')/(h_{in} - h_{out})$
>
> **Work**
>
> $e_t = (3200 - 2450)/(3200 - 2300) = 83.33$ %
>
> **Answer:** $e_t = 83.33$ %

### F2-2

Steam enters a turbine at 3000 kJ/kg; the ideal exit is 2200 kJ/kg; $e_t = 0.85$.

> [!question]- Part 1. Find the actual exit enthalpy.
> **Hint**
>
> $h_{out}' = h_{in} - e_t\,(h_{in} - h_{out})$
>
> **Work**
>
> $h_{out}' = 3000 - 0.85 \times (3000 - 2200) = 2320.0$ kJ/kg
>
> **Answer:** $h_{out}' = 2320$ kJ/kg

### F2-3

A compressor takes air at 300 kJ/kg. The ideal exit is 580 and the actual exit is 630 kJ/kg.

> [!question]- Part 1. Find the compressor efficiency.
> **Hint**
>
> $e_C = (h_{out} - h_{in})/(h_{out}' - h_{in})$
>
> **Work**
>
> $e_C = (580 - 300)/(630 - 300) = 84.85$ %
>
> **Answer:** $e_C = 84.85$ %

### F2-4

Air enters a compressor at 300 kJ/kg; the ideal exit is 580 kJ/kg; $e_C = 0.85$.

> [!question]- Part 1. Find the actual exit enthalpy.
> **Hint**
>
> $h_{out}' = h_{in} + (h_{out} - h_{in})/e_C$
>
> **Work**
>
> $h_{out}' = 300 + (580 - 300)/0.85 = 629.41$ kJ/kg
>
> **Answer:** $h_{out}' = 629.411765$ kJ/kg

### F2-5

A pump raises saturated liquid ($v_f = 0.00101$ m³/kg, $h_{in} = 191.8$ kJ/kg) from 10 kPa to 6000 kPa; $e_P = 0.8$.

> [!question]- Part 1. Find the pump work and the exit enthalpy.
> **Hint**
>
> $w_P = v_f\,(P_{out} - P_{in})/e_P$; $h_{out}' = h_{in} + w_P$
>
> **Work**
>
> $w_P = 0.00101 \times (6000 - 10)/0.8 = 7.562$ kJ/kg
>
> $h_{out}' = 191.8 + 7.562 = 199.36$ kJ/kg
>
> **Answer:** $w_P = 7.562$ kJ/kg; $h_{out}' = 199.36$ kJ/kg

### F2-6

Mechanical losses between the turbine and the generator are 3 % of the turbine power.

> [!question]- Part 1. Find the mechanical efficiency.
> **Hint**
>
> $e_m = 1 - \text{mechanical loss fraction}$
>
> **Work**
>
> $e_m = 1 - 0.03 = 0.97$
>
> **Answer:** $e_m = 0.9700$

### F2-7

Actual turbine power $W_T' = 25{,}000$ kW; $e_m = 0.97$.

> [!question]- Part 1. Find the brake power.
> **Hint**
>
> $BP = e_m\,W_T'$
>
> **Work**
>
> $BP = 0.97 \times 25{,}000 = 24{,}250$ kW
>
> **Answer:** $BP = 24250$ kW

### F2-8

Brake power 24{,}250 kW; generator efficiency 0.96.

> [!question]- Part 1. Find the electric power.
> **Hint**
>
> $EP = e_g\,BP$
>
> **Work**
>
> $EP = 0.96 \times 24{,}250 = 23{,}280$ kW
>
> **Answer:** $EP = 23280$ kW

### F2-9

$e_m = 0.97$ and $e_g = 0.95$.

> [!question]- Part 1. Find the mechanical-electrical efficiency.
> **Hint**
>
> $e_{me} = e_m\,e_g$
>
> **Work**
>
> $e_{me} = 0.97 \times 0.95 = 0.9215$
>
> **Answer:** $e_{me} = 0.9215$

### F2-10

A turbine delivers $W_T' = 30{,}000$ kW; $e_{me} = 0.9215$.

> [!question]- Part 1. Find the electric power in one step.
> **Hint**
>
> $EP = e_{me}\,W_T'$
>
> **Work**
>
> $EP = 0.9215 \times 30{,}000 = 27{,}645$ kW
>
> **Answer:** $EP = 27645$ kW

### F2-11

A generator must deliver $EP = 18{,}000$ kW; $e_{me} = 0.9215$.

> [!question]- Part 1. Find the actual turbine power needed.
> **Hint**
>
> $W_T' = EP/e_{me}$
>
> **Work**
>
> $W_T' = 18{,}000/0.9215 = 19{,}533.4$ kW
>
> **Answer:** $W_T' = 19533.36951$ kW

### F2-12

A plant has an efficiency of 35 %.

> [!question]- Part 1. Find the heat rate.
> **Hint**
>
> $HR = 3600/e$
>
> **Work**
>
> $HR = 3600/0.35 = 10285.7$ kJ/kW·h
>
> **Answer:** $HR = 10285.71429$ kJ/kW·h

### F2-13

A steam cycle has a net work of 1000 kJ/kg.

> [!question]- Part 1. Find the steam rate.
> **Hint**
>
> $SR = 3600/w_{net}$
>
> **Work**
>
> $SR = 3600/1000 = 3.60$ kg/kW·h
>
> **Answer:** $SR = 3.600$ kg/kW·h


## Geothermal: single-flash and dry steam

> [!question]- F3-1. Well water enters the plant as hot liquid at $T_1$. How do you get $h_1$ (class convention)?
> $h_1 = h_f$ at $T_1$ (saturated liquid at the well temperature).

### F3-2

Well water at $h_1 = 1000$ kJ/kg is throttled to a flash pressure with $h_f = 700$ and $h_{fg} = 2000$ kJ/kg.

> [!question]- Part 1. Find $h_2$ and the quality $x_2$.
> **Hint**
>
> $h_2 = h_1$ (throttling); $x_2 = (h_1 - h_{f2})/h_{fg2}$
>
> **Work**
>
> $h_2 = h_1 = 1000$ kJ/kg
>
> $x_2 = (1000 - 700)/2000 = 0.1500$
>
> **Answer:** $h_2 = 1,000$ kJ/kg; $x_2 = 0.1500$

### F3-3

Well water flow $\dot m_g = 300$ kg/s; $x_2 = 0.18$.

> [!question]- Part 1. Find the steam flow and the brine flow.
> **Hint**
>
> $\dot m_s = x_2\,\dot m_g$; $\dot m_b = (1 - x_2)\,\dot m_g$
>
> **Work**
>
> $\dot m_s = 0.18 \times 300 = 54$ kg/s
>
> $\dot m_b = (1 - 0.18) \times 300 = 246$ kg/s
>
> **Answer:** $\dot m_s = 54$ kg/s; $\dot m_b = 246$ kg/s

### F3-4

The turbine needs 40 kg/s of steam; $x_2 = 0.16$.

> [!question]- Part 1. Find the well water flow.
> **Hint**
>
> $\dot m_g = \dot m_s/x_2$
>
> **Work**
>
> $\dot m_g = 40/0.16 = 250$ kg/s
>
> **Answer:** $\dot m_g = 250$ kg/s

### F3-5

At the flash pressure the table row reads: $h_f = 762.5$, $h_g = 2776.2$ kJ/kg and $s_g = 6.5828$ kJ/kg·K (saturated, from the separator).

> [!question]- Part 1. Read off the turbine-inlet enthalpy and entropy and the brine enthalpy.
> **Hint**
>
> $h_3 = h_g$ and $s_3 = s_g$ at $P_2$; $h_6 = h_f$ at $P_2$
>
> **Work**
>
> $h_3 = h_g = 2776.2$ kJ/kg
>
> $s_3 = s_g = 6.5828$ kJ/kg·K
>
> $h_6 = h_f = 762.5$ kJ/kg
>
> **Answer:** $h_3 = 2,776.2$ kJ/kg; $s_3 = 6.5828$ kJ/kg·K; $h_6 = 762.5$ kJ/kg

### F3-6

$s_3 = 6.5828$ kJ/kg·K. At the condenser pressure: $s_f = 0.6493$, $s_{fg} = 7.5009$ kJ/kg·K; $h_f = 191.83$, $h_{fg} = 2392.8$ kJ/kg.

> [!question]- Part 1. Find the isentropic exhaust quality and enthalpy.
> **Hint**
>
> $x_4 = (s_3 - s_{f4})/s_{fg4}$; $h_4 = h_{f4} + x_4\,h_{fg4}$
>
> **Work**
>
> $x_4 = (6.5828 - 0.6493)/7.5009 = 0.7910$
>
> $h_4 = 191.83 + 0.7910 \times 2392.8 = 2084.6$ kJ/kg
>
> **Answer:** $x_4 = 0.7910$; $h_4 = 2,084.6$ kJ/kg

### F3-7

$\dot m_s = 50$ kg/s, $h_3 = 2780$, ideal $h_4 = 2150$ kJ/kg, $e_t = 0.8$.

> [!question]- Part 1. Find the ideal turbine power.
> **Hint**
>
> $W_T = \dot m_s\,(h_3 - h_4)$
>
> **Work**
>
> $W_T = 50 \times (2780 - 2150) = 31{,}500$ kW
>
> **Answer:** $W_T = 31500$ kW

> [!question]- Part 2. Find the actual turbine power.
> **Hint**
>
> $W_T' = \dot m_s\,(h_3 - h_4)\,e_t$
>
> **Work**
>
> $W_T' = 31{,}500 \times 0.8 = 25{,}200$ kW
>
> **Answer:** $W_T' = 25200$ kW

### F3-8

$h_3 = 2800$ and ideal $h_4 = 2100$ kJ/kg; $e_t = 0.75$.

> [!question]- Part 1. Find the actual exhaust enthalpy.
> **Hint**
>
> $h_4' = h_3 - e_t\,(h_3 - h_4)$
>
> **Work**
>
> $h_4' = 2800 - 0.75 \times (2800 - 2100) = 2275$ kJ/kg
>
> **Answer:** $h_4' = 2275$ kJ/kg

### F3-9

$\dot m_g = 300$ kg/s, $h_1 = 1100$ kJ/kg, $W_T' = 20{,}000$ kW, $EP = 18{,}500$ kW.

> [!question]- Part 1. Find $e_{th}'$ and $e_{overall}$.
> **Hint**
>
> $e_{th}' = W_T'/(\dot m_g\,h_1)$; $e_{overall} = EP/(\dot m_g\,h_1)$
>
> **Work**
>
> $\dot m_g h_1 = 330{,}000$ kW
>
> $e_{th}' = 20{,}000/330{,}000 = 6.06$ %
>
> $e_{overall} = 18{,}500/330{,}000 = 5.61$ %
>
> **Answer:** $e_{th}' = 6.061$ %; $e_{overall} = 5.606$ %

### F3-10

A dry-steam field delivers 60 kg/s of steam straight to the turbine (no separator). Table value at the well steam's pressure and temperature: $h_3 = 2943$ kJ/kg. Ideal exhaust $h_4 = 2250$; $e_t = 0.8$.

> [!question]- Part 1. Find the steam flow to the turbine.
> **Hint**
>
> $\dot m_s = \dot m_g$ (no separator)
>
> **Work**
>
> $\dot m_s = \dot m_g = 60$ kg/s
>
> **Answer:** $\dot m_s = 60.00$ kg/s

> [!question]- Part 2. Find the actual turbine power.
> **Hint**
>
> $W_T' = \dot m_s\,(h_3 - h_4)\,e_t$
>
> **Work**
>
> $W_T' = 60 \times (2943 - 2250) \times 0.8 = 33{,}264$ kW
>
> **Answer:** $W_T' = 33264$ kW


## Geothermal: condensers and wells

### F4-1

$\dot m_s = 30$ kg/s, $h_4' = 2250$, condensate $h_5 = 200$ kJ/kg.

> [!question]- Part 1. Find the heat rejected in the condenser.
> **Hint**
>
> $Q_R = \dot m_s\,(h_4' - h_5)$
>
> **Work**
>
> $Q_R = 30 \times (2250 - 200) = 61{,}500$ kW
>
> **Answer:** $Q_R = 61500$ kW

### F4-2

A surface condenser rejects $Q_R = 61{,}500$ kW; the cooling water warms by 8 °C; $c_{pw} = 4.187$ kJ/kg·°C.

> [!question]- Part 1. Find the cooling-water flow.
> **Hint**
>
> $\dot m_w = Q_R/[c_{pw}\,(t_{w2} - t_{w1})]$ (from $Q_R = \dot m_w c_{pw}\,\Delta t$)
>
> **Work**
>
> $\dot m_w = 61{,}500/(4.187 \times 8) = 1836.0$ kg/s
>
> **Answer:** $\dot m_w = 1836.040124$ kg/s

### F4-3

Cooling water flows at 1836.04 kg/s and warms by 8 °C ($c_{pw} = 4.187$ kJ/kg·°C).

> [!question]- Part 1. Find the heat the water carries away.
> **Hint**
>
> $Q_R = \dot m_w\,c_{pw}\,(t_{w2} - t_{w1})$
>
> **Work**
>
> $Q_R = 1836.04 \times 4.187 \times 8 = 61{,}500$ kW
>
> **Answer:** $Q_R = 61499.99584$ kW

### F4-4

The cooling-water flow is 1836.04 kg/s; $\rho_w = 1000$ kg/m³.

> [!question]- Part 1. Find the volume flow.
> **Hint**
>
> $\dot V_w = \dot m_w/\rho_w$
>
> **Work**
>
> $\dot V_w = 1836.04/1000 = 1.836$ m³/s
>
> **Answer:** $\dot V_w = 1.836$ m³/s

### F4-5

A direct-contact condenser mixes 20 kg/s of exhaust ($h_4' = 2300$ kJ/kg) with cooling water ($h_{w1} = 84$ kJ/kg). The mixture leaves as liquid at $h_5 = 250$ kJ/kg.

> [!question]- Part 1. Find the cooling-water flow.
> **Hint**
>
> $\dot m_s h_4' + \dot m_w h_{w1} = (\dot m_s + \dot m_w)\,h_5$, so $\dot m_w = \dot m_s\,(h_4' - h_5)/(h_5 - h_{w1})$
>
> **Work**
>
> $\dot m_w = 20 \times (2300 - 250)/(250 - 84) = 246.99$ kg/s
>
> **Answer:** $\dot m_w = 246.987952$ kg/s

> [!question]- Part 2. Check the energy balance: find the total flow leaving the condenser.
> **Hint**
>
> The mixture leaves at $h_5$ with flow $\dot m_s + \dot m_w$
>
> **Work**
>
> $\dot m_s + \dot m_w = 20 + 246.99 = 266.99$ kg/s
>
> **Answer:** $\dot m_s + \dot m_w = 266.99$ kg/s

### F4-6

Each production well gives 252{,}000 kg/h. The plant needs 520 kg/s of well water.

> [!question]- Part 1. Find the flow per well in kg/s.
> **Hint**
>
> $\dot m_{well} = (\text{flow per well in kg/h})/3600$
>
> **Work**
>
> $\dot m_{well} = 252{,}000/3600 = 70.0$ kg/s
>
> **Answer:** $\dot m_{well} = 70.00$ kg/s

> [!question]- Part 2. How many wells (round up)?
> **Hint**
>
> $n = \dot m_g/\dot m_{well}$, then round up
>
> **Work**
>
> $n = 520/70.0 = 7.43$, round up to 8 wells
>
> **Answer:** $n = 8$ wells


## Geothermal: double-flash and binary

### F5-1

Separator brine at $h_6 = 762.5$ kJ/kg, flow $\dot m_b = 200$ kg/s, goes to a flasher where $h_f = 504.7$, $h_{fg} = 2201.9$ kJ/kg.

> [!question]- Part 1. Find the flasher quality and the low-pressure steam flow.
> **Hint**
>
> $x_{fl} = (h_6 - h_{f,fl})/h_{fg,fl}$; $\dot m_{s2} = x_{fl}\,\dot m_b$
>
> **Work**
>
> $x_{fl} = (762.5 - 504.7)/2201.9 = 0.1171$
>
> $\dot m_{s2} = 0.1171 \times 200 = 23.42$ kg/s
>
> **Answer:** $x_{fl} = 0.1171$; $\dot m_{s2} = 23.42$ kg/s

### F5-2

Double-flash plant: high-pressure steam 40 kg/s ($h_3 = 2776$), low-pressure steam 23.42 kg/s ($h_g = 2706.7$ kJ/kg), both ideally exhausting to $h_4 = 2150$ kJ/kg.

> [!question]- Part 1. Find the ideal turbine power.
> **Hint**
>
> $W_T = \dot m_s\,(h_3 - h_4) + \dot m_{s2}\,(h_{g,fl} - h_4)$
>
> **Work**
>
> $W_T = 40 \times (2776 - 2150) + 23.42 \times (2706.7 - 2150) = 25{,}040 + 13{,}036 = 38{,}076$ kW
>
> **Answer:** $W_T = 38075.76548$ kW

> [!question]- F5-3. In a binary plant, how do you get the geothermal-water enthalpies in and out of the vaporizer?
> $h_{w,in} = h_f$ at $t_{geo,in}$ and $h_{w,out} = h_f$ at $t_{geo,out}$ (compressed-liquid convention).

### F5-4

120 kg/s of geothermal water enters the vaporizer at $h_{w,in} = 675.55$ and leaves at $h_{w,out} = 377.04$ kJ/kg.

> [!question]- Part 1. Find the heat taken from the geothermal water.
> **Hint**
>
> $Q_{in} = \dot m_{geo}\,(h_{w,in} - h_{w,out})$
>
> **Work**
>
> $Q_{in} = 120 \times (675.55 - 377.04) = 35{,}821$ kW
>
> **Answer:** $Q_{in} = 35821.2$ kW

### F5-5

Binary plant: $Q_{in} = 25{,}000$ kW. Working fluid: $h_1 = 760$ (turbine inlet), $h_2 = 690$ (turbine exit), $h_3 = 280$ (condenser exit), $h_4 = 286$ kJ/kg (pump exit).

> [!question]- Part 1. Find the working-fluid flow.
> **Hint**
>
> $\dot m_{wf} = Q_{in}/(h_1 - h_4)$
>
> **Work**
>
> $\dot m_{wf} = 25{,}000/(760 - 286) = 52.74$ kg/s
>
> **Answer:** $\dot m_{wf} = 52.74$ kg/s

> [!question]- Part 2. Find the turbine power.
> **Hint**
>
> $W_T = \dot m_{wf}\,(h_1 - h_2)$
>
> **Work**
>
> $W_T = 52.74 \times (760 - 690) = 3692$ kW
>
> **Answer:** $W_T = 3691.983122$ kW

> [!question]- Part 3. Find the pump power.
> **Hint**
>
> $W_P = \dot m_{wf}\,(h_4 - h_3)$
>
> **Work**
>
> $W_P = 52.74 \times (286 - 280) = 316$ kW
>
> **Answer:** $W_P = 316.455696$ kW

### F5-6

Continue the binary plant: $W_T = 3692$ kW, $W_P = 316$ kW, $Q_{in} = 25{,}000$ kW. The cooling fans use 10 % of the turbine power.

> [!question]- Part 1. Find the fan power.
> **Hint**
>
> $W_{fan} = (\text{fan fraction})\,W_T$
>
> **Work**
>
> $W_{fan} = 0.10 \times 3692 = 369$ kW
>
> **Answer:** $W_{fan} = 369.198312$ kW

> [!question]- Part 2. Find the net power.
> **Hint**
>
> $W_{net} = W_T - W_P - W_{fan}$
>
> **Work**
>
> $W_{net} = 3692 - 316 - 369 = 3006$ kW
>
> **Answer:** $W_{net} = 3006.329114$ kW

> [!question]- Part 3. Find the thermal efficiency.
> **Hint**
>
> $e_{th} = W_{net}/Q_{in}$
>
> **Work**
>
> $e_{th} = 3006/25{,}000 = 12.03$ %
>
> **Answer:** $e_{th} = 12.03$ %

### F5-7

100 kg/s of geothermal water ($c_p = 4.25$ kJ/kg·°C) cools from 150 °C to 90 °C in the vaporizer.

> [!question]- Part 1. Find the heat transferred (use the $c_p$ form).
> **Hint**
>
> $Q_{in} = \dot m_{geo}\,c_{p,geo}\,(t_{geo,in} - t_{geo,out})$
>
> **Work**
>
> $Q_{in} = 100 \times 4.25 \times (150 - 90) = 25{,}500$ kW
>
> **Answer:** $Q_{in} = 25500$ kW


## Gas turbine (Brayton)

### F6-1

A compressor takes air at 100 kPa and delivers it at 1200 kPa.

> [!question]- Part 1. Find the pressure ratio.
> **Hint**
>
> $r_p = P_2/P_1$
>
> **Work**
>
> $r_p = 1200/100 = 12.00$
>
> **Answer:** $r_p = 12.00$

### F6-2

Compressor inlet 100 kPa, compressor exit 800 kPa; no pressure losses in the combustor or the exhaust.

> [!question]- Part 1. Find the turbine-inlet and turbine-exit pressures.
> **Hint**
>
> $P_3 = P_2$ and $P_4 = P_1$
>
> **Work**
>
> $P_3 = P_2 = 800$ kPa; $P_4 = P_1 = 100$ kPa
>
> **Answer:** $P_3 = 800.0$ kPa; $P_4 = 100.0$ kPa

### F6-3

Air table: $P_{r1} = 1.386$ at the compressor inlet and $P_{r3} = 450$ at the turbine inlet; $r_p = 10$.

> [!question]- Part 1. Find $P_{r2s}$ and $P_{r4s}$.
> **Hint**
>
> $P_{r2s} = r_p\,P_{r1}$ (up); $P_{r4s} = P_{r3}/r_p$ (down)
>
> **Work**
>
> $P_{r2s} = 10 \times 1.386 = 13.86$
>
> $P_{r4s} = 450/10 = 45.00$
>
> **Answer:** $P_{r2s} = 13.86$; $P_{r4s} = 45.00$

### F6-4

Air table: $h_1 = 300$, $h_{2s} = 580$ kJ/kg; $e_C = 0.85$.

> [!question]- Part 1. Find the actual compressor exit enthalpy.
> **Hint**
>
> $h_2 = h_1 + (h_{2s} - h_1)/e_C$
>
> **Work**
>
> $h_2 = 300 + (580 - 300)/0.85 = 629.41$ kJ/kg
>
> **Answer:** $h_2 = 629.411765$ kJ/kg

### F6-5

Air table: $h_3 = 1500$, $h_{4s} = 800$ kJ/kg; $e_T = 0.88$.

> [!question]- Part 1. Find the actual gas-turbine exit enthalpy.
> **Hint**
>
> $h_4 = h_3 - e_T\,(h_3 - h_{4s})$
>
> **Work**
>
> $h_4 = 1500 - 0.88 \times (1500 - 800) = 884$ kJ/kg
>
> **Answer:** $h_4 = 884$ kJ/kg

### F6-6

Air-table enthalpies: $h_1 = 300$, $h_2 = 629.41$, $h_3 = 1500$, $h_4 = 884$ kJ/kg.

> [!question]- Part 1. Find the compressor work and the turbine work.
> **Hint**
>
> $w_C = h_2 - h_1$; $w_T = h_3 - h_4$
>
> **Work**
>
> $w_C = 629.41 - 300 = 329.41$ kJ/kg
>
> $w_T = 1500 - 884 = 616$ kJ/kg
>
> **Answer:** $w_C = 329.41$ kJ/kg; $w_T = 616.0$ kJ/kg

> [!question]- Part 2. Find the net work and the heat added.
> **Hint**
>
> $w_{net,gas} = w_T - w_C$; $q_{in} = h_3 - h_2$
>
> **Work**
>
> $w_{net,gas} = 616 - 329.41 = 286.59$ kJ/kg
>
> $q_{in} = 1500 - 629.41 = 870.59$ kJ/kg
>
> **Answer:** $w_{net,gas} = 286.59$ kJ/kg; $q_{in} = 870.59$ kJ/kg

### F6-7

Cold-air standard: $T_1 = 300$ K, $T_3 = 1400$ K, $r_p = 10$, $k = 1.4$.

> [!question]- Part 1. Find the ideal compressor exit and turbine exit temperatures.
> **Hint**
>
> $T_{2s} = T_1\,r_p^{(k-1)/k}$; $T_{4s} = T_3/r_p^{(k-1)/k}$
>
> **Work**
>
> $r_p^{(k-1)/k} = 10^{0.2857} = 1.9307$
>
> $T_{2s} = 300 \times 1.9307 = 579.21$ K
>
> $T_{4s} = 1400/1.9307 = 725.13$ K
>
> **Answer:** $T_{2s} = 579.21$ K; $T_{4s} = 725.13$ K

### F6-8

Same cycle: $T_{2s} = 579.21$ K, $T_{4s} = 725.13$ K, $e_C = 0.85$, $e_T = 0.88$.

> [!question]- Part 1. Find the actual compressor exit and turbine exit temperatures.
> **Hint**
>
> $T_2 = T_1 + (T_{2s} - T_1)/e_C$; $T_4 = T_3 - e_T\,(T_3 - T_{4s})$
>
> **Work**
>
> $T_2 = 300 + (579.21 - 300)/0.85 = 628.48$ K
>
> $T_4 = 1400 - 0.88 \times (1400 - 725.13) = 806.11$ K
>
> **Answer:** $T_2 = 628.48$ K; $T_4 = 806.11$ K

### F6-9

Cold-air standard, $c_p = 1.005$ kJ/kg·K: $T_1 = 300$, $T_2 = 628.48$, $T_3 = 1400$, $T_4 = 806.11$ K.

> [!question]- Part 1. Find $w_C$ and $w_T$.
> **Hint**
>
> $w_C = c_p\,(T_2 - T_1)$; $w_T = c_p\,(T_3 - T_4)$
>
> **Work**
>
> $w_C = 1.005 \times (628.48 - 300) = 330.12$ kJ/kg
>
> $w_T = 1.005 \times (1400 - 806.11) = 596.86$ kJ/kg
>
> **Answer:** $w_C = 330.12$ kJ/kg; $w_T = 596.86$ kJ/kg

> [!question]- Part 2. Find the heat added.
> **Hint**
>
> $q_{in} = c_p\,(T_3 - T_2)$
>
> **Work**
>
> $q_{in} = 1.005 \times (1400 - 628.48) = 775.38$ kJ/kg
>
> **Answer:** $q_{in} = 775.38$ kJ/kg

### F6-10

Gas cycle: $w_C = 330.12$, $w_T = 596.86$, $q_{in} = 775.38$ kJ/kg.

> [!question]- Part 1. Find the net work and the gas-cycle efficiency.
> **Hint**
>
> $w_{net,gas} = w_T - w_C$; $e_{gas} = w_{net,gas}/q_{in}$
>
> **Work**
>
> $w_{net,gas} = 596.86 - 330.12 = 266.73$ kJ/kg
>
> $e_{gas} = 266.73/775.38 = 34.40$ %
>
> **Answer:** $w_{net,gas} = 266.73$ kJ/kg; $e_{gas} = 34.40$ %

> [!question]- Part 2. Find the back work ratio.
> **Hint**
>
> $r_{bw} = w_C/w_T$
>
> **Work**
>
> $r_{bw} = 330.12/596.86 = 0.553$
>
> **Answer:** $r_{bw} = 0.5531$

### F6-11

An ideal Brayton cycle has $r_p = 12$ and $k = 1.4$.

> [!question]- Part 1. Find the ideal (cold-air) efficiency.
> **Hint**
>
> $e_{Brayton,ideal} = 1 - 1/r_p^{(k-1)/k}$
>
> **Work**
>
> $r_p^{(k-1)/k} = 2.0339$
>
> $e = 1 - 1/2.0339 = 50.83$ %
>
> **Answer:** $e_{Brayton,ideal} = 50.83$ %

### F6-12

Air flow 80 kg/s; $w_{net,gas} = 320$ kJ/kg; $q_{in} = 610$ kJ/kg.

> [!question]- Part 1. Find the net gas-turbine power and the heat added in the combustor.
> **Hint**
>
> $W_{GT} = \dot m_a\,w_{net,gas}$; $Q_{in} = \dot m_a\,q_{in}$
>
> **Work**
>
> $W_{GT} = 80 \times 320 = 25{,}600$ kW
>
> $Q_{in} = 80 \times 610 = 48{,}800$ kW
>
> **Answer:** $W_{GT} = 25600$ kW; $Q_{in} = 48800$ kW

### F6-13

The combustor receives $Q_{in} = 30{,}000$ kW from fuel with $HV = 44{,}000$ kJ/kg. Air flow is 60 kg/s.

> [!question]- Part 1. Find the fuel flow.
> **Hint**
>
> $Q_{in} = \dot m_f\,HV$
>
> **Work**
>
> $\dot m_f = 30{,}000/44{,}000 = 0.6818$ kg/s
>
> **Answer:** $\dot m_f = 0.6818$ kg/s

> [!question]- Part 2. Find the combustion-gas flow.
> **Hint**
>
> $\dot m_{gas} = \dot m_a + \dot m_f$
>
> **Work**
>
> $\dot m_{gas} = 60 + 0.6818 = 60.682$ kg/s
>
> **Answer:** $\dot m_{gas} = 60.682$ kg/s

> [!question]- Part 3. Find the air-fuel ratio.
> **Hint**
>
> $A/F = \dot m_a/\dot m_f$
>
> **Work**
>
> $A/F = 60/0.6818 = 88.0$
>
> **Answer:** $A/F = 88.00$ kg air/kg fuel

### F6-14

Regenerative cycle: compressor exit $h_2 = 400$, turbine exit $h_4 = 900$, air leaving the regenerator $h_x = 700$, turbine inlet $h_3 = 1300$ kJ/kg.

> [!question]- Part 1. Find the regenerator effectiveness.
> **Hint**
>
> $\varepsilon_{reg} = (h_x - h_2)/(h_4 - h_2)$
>
> **Work**
>
> $\varepsilon_{reg} = (700 - 400)/(900 - 400) = 0.600$
>
> **Answer:** $\varepsilon_{reg} = 0.6000$

> [!question]- Part 2. Find the heat added in the combustor.
> **Hint**
>
> $q_{in} = h_3 - h_x$
>
> **Work**
>
> $q_{in} = 1300 - 700 = 600$ kJ/kg
>
> **Answer:** $q_{in} = 600.0$ kJ/kg

### F6-15

Cold-air ideal Brayton: $T_1 = 300$ K, $T_3 = 1400$ K, $k = 1.4$.

> [!question]- Part 1. Find the pressure ratio for maximum net work.
> **Hint**
>
> $r_{p,opt} = (T_3/T_1)^{k/[2(k-1)]}$
>
> **Work**
>
> $r_{p,opt} = (1400/300)^{1.4/0.8} = 4.667^{1.750} = 14.82$
>
> **Answer:** $r_{p,opt} = 14.82$


## Steam turbine (Rankine)

### F7-1

Steam enters the steam turbine with $s_A = 6.9$ kJ/kg·K. At the condenser pressure: $s_f = 0.6493$, $s_{fg} = 7.5009$ kJ/kg·K; $h_f = 191.83$, $h_{fg} = 2392.8$ kJ/kg.

> [!question]- Part 1. Find the isentropic exit quality and enthalpy.
> **Hint**
>
> $x_{Bs} = (s_A - s_{f,B})/s_{fg,B}$; $h_{Bs} = h_{f,B} + x_{Bs}\,h_{fg,B}$
>
> **Work**
>
> $x_{Bs} = (6.9 - 0.6493)/7.5009 = 0.8333$
>
> $h_{Bs} = 191.83 + 0.8333 \times 2392.8 = 2185.8$ kJ/kg
>
> **Answer:** $x_{Bs} = 0.8333$; $h_{Bs} = 2,185.8$ kJ/kg

### F7-2

$h_A = 3400$, $h_{Bs} = 2150$ kJ/kg; $e_{ST} = 0.88$.

> [!question]- Part 1. Find the turbine work and the actual exit enthalpy.
> **Hint**
>
> $w_{ST} = e_{ST}\,(h_A - h_{Bs})$; $h_B = h_A - w_{ST}$
>
> **Work**
>
> $w_{ST} = 0.88 \times (3400 - 2150) = 1100.0$ kJ/kg
>
> $h_B = 3400 - 1100.0 = 2300.0$ kJ/kg
>
> **Answer:** $w_{ST} = 1,100.0$ kJ/kg; $h_B = 2,300.0$ kJ/kg

> [!question]- F7-3. In the steam cycle, where does the pump-inlet enthalpy $h_C$ come from?
> $h_C = h_f$ at the condenser pressure (saturated liquid leaving the condenser).

### F7-4

Pump inlet: saturated liquid at 10 kPa ($v_f = 0.00101$ m³/kg, $h_C = 191.81$ kJ/kg). Pump exit 8000 kPa; $e_P = 0.85$.

> [!question]- Part 1. Find the pump work and $h_D$.
> **Hint**
>
> $w_P = v_{f,C}\,(P_D - P_C)/e_P$; $h_D = h_C + w_P$
>
> **Work**
>
> $w_P = 0.00101 \times (8000 - 10)/0.85 = 9.494$ kJ/kg
>
> $h_D = 191.81 + 9.494 = 201.30$ kJ/kg
>
> **Answer:** $w_P = 9.494$ kJ/kg; $h_D = 201.30$ kJ/kg

### F7-5

Steam cycle: $w_{ST} = 1100$, $w_P = 9.5$ kJ/kg; $h_A = 3400$, $h_D = 201.3$, $h_B = 2300$, $h_C = 191.81$ kJ/kg.

> [!question]- Part 1. Find the net work.
> **Hint**
>
> $w_{net,steam} = w_{ST} - w_P$
>
> **Work**
>
> $w_{net,steam} = 1100 - 9.5 = 1090.5$ kJ/kg
>
> **Answer:** $w_{net,steam} = 1,090.5$ kJ/kg

> [!question]- Part 2. Find the heat added and the heat rejected.
> **Hint**
>
> $q_{in,steam} = h_A - h_D$; $q_{out,steam} = h_B - h_C$
>
> **Work**
>
> $q_{in,steam} = 3400 - 201.3 = 3198.7$ kJ/kg
>
> $q_{out,steam} = 2300 - 191.81 = 2108.19$ kJ/kg
>
> **Answer:** $q_{in,steam} = 3,198.7$ kJ/kg; $q_{out,steam} = 2,108.19$ kJ/kg

> [!question]- Part 3. Find the steam-cycle efficiency.
> **Hint**
>
> $e_{steam} = w_{net,steam}/q_{in,steam}$
>
> **Work**
>
> $e_{steam} = 1090.5/3198.7 = 34.09$ %
>
> **Answer:** $e_{steam} = 34.09$ %

### F7-6

The steam cycle has $w_{net,steam} = 1090.5$ kJ/kg and a steam flow of 40 kg/s.

> [!question]- Part 1. Find the net steam-cycle power.
> **Hint**
>
> $W_{ST} = \dot m_s\,w_{net,steam}$
>
> **Work**
>
> $W_{ST} = 40 \times 1090.5 = 43{,}620$ kW
>
> **Answer:** $W_{ST} = 43620$ kW

### F7-7

Reheat cycle: $h_A = 3400$ (HP inlet), $h_E = 2900$ (HP exit), $h_F = 3500$ (LP inlet), $h_B = 2400$ (LP exit), $h_D = 205$ kJ/kg.

> [!question]- Part 1. Find the heat added (boiler plus reheater).
> **Hint**
>
> $q_{in,steam} = (h_A - h_D) + (h_F - h_E)$
>
> **Work**
>
> $q_{in,steam} = (3400 - 205) + (3500 - 2900) = 3795$ kJ/kg
>
> **Answer:** $q_{in,steam} = 3,795$ kJ/kg

> [!question]- Part 2. Find the turbine work (HP plus LP).
> **Hint**
>
> $w_{ST} = (h_A - h_E) + (h_F - h_B)$
>
> **Work**
>
> $w_{ST} = (3400 - 2900) + (3500 - 2400) = 1600$ kJ/kg
>
> **Answer:** $w_{ST} = 1,600$ kJ/kg

### F7-8

Open feedwater heater: feedwater enters at $h = 200$ and leaves at $h = 560$ kJ/kg; extracted steam has $h = 2700$ kJ/kg.

> [!question]- Part 1. Find the fraction of steam extracted.
> **Hint**
>
> $y = (h_{fw,out} - h_{fw,in})/(h_{ext} - h_{fw,in})$
>
> **Work**
>
> $y = (560 - 200)/(2700 - 200) = 0.1440$
>
> **Answer:** $y = 0.1440$ kg/kg


## Combined cycle: the HRSG link

### F8-1

HRSG: gas enters at $h_4 = 820$ and leaves at $h_5 = 420$ kJ/kg; steam goes from $h_D = 200$ to $h_A = 3400$ kJ/kg. Air flow 100 kg/s.

> [!question]- Part 1. Find the steam flow from the HRSG energy balance.
> **Hint**
>
> $\dot m_a\,(h_4 - h_5) = \dot m_s\,(h_A - h_D)$
>
> **Work**
>
> $\dot m_s = 100 \times (820 - 420)/(3400 - 200) = 12.50$ kg/s
>
> **Answer:** $\dot m_s = 12.50$ kg/s

> [!question]- Part 2. Find the mass ratio $\dot m_s/\dot m_a$.
> **Hint**
>
> $\dot m_s/\dot m_a = (h_4 - h_5)/(h_A - h_D)$
>
> **Work**
>
> $\dot m_s/\dot m_a = (820 - 420)/(3400 - 200) = 0.1250$
>
> **Answer:** $\dot m_s/\dot m_a = 0.1250$

### F8-2

Cold-air standard: gas enters the HRSG at 850 K and leaves at 450 K ($c_p = 1.005$); steam $h_D = 200$, $h_A = 3400$ kJ/kg.

> [!question]- Part 1. Find the steam-to-air mass ratio.
> **Hint**
>
> $\dot m_s/\dot m_a = c_p\,(T_4 - T_5)/(h_A - h_D)$
>
> **Work**
>
> $\dot m_s/\dot m_a = 1.005 \times (850 - 450)/(3400 - 200) = 0.1256$
>
> **Answer:** $\dot m_s/\dot m_a = 0.1256$

### F8-3

Combined plant: air flow 115 kg/s, $w_{net,gas} = 300$ kJ/kg air; steam flow 14.4 kg/s, $w_{net,steam} = 1000$ kJ/kg steam.

> [!question]- Part 1. Find the total net power.
> **Hint**
>
> $W_{net} = \dot m_a\,w_{net,gas} + \dot m_s\,w_{net,steam}$
>
> **Work**
>
> $W_{net} = 115 \times 300 + 14.4 \times 1000 = 34{,}500 + 14{,}400 = 48{,}900$ kW
>
> **Answer:** $W_{net} = 48900$ kW

### F8-4

Net output 50{,}000 kW; $w_{net,gas} = 300$ kJ/kg air; $w_{net,steam} = 1000$ kJ/kg steam; steam-to-air ratio $\dot m_s/\dot m_a = 0.125$.

> [!question]- Part 1. Find the energy per kg of air, $w_{net,gas} + (\dot m_s/\dot m_a)\,w_{net,steam}$.
> **Hint**
>
> $W_{net} = \dot m_a\,[\,w_{net,gas} + (\dot m_s/\dot m_a)\,w_{net,steam}\,]$
>
> **Work**
>
> $w_{total} = 300 + 0.125 \times 1000 = 425.0$ kJ/kg air
>
> **Answer:** $w_{total} = 425.0$ kJ/kg air

> [!question]- Part 2. Find the air flow.
> **Hint**
>
> $\dot m_a = W_{net}/[\,w_{net,gas} + (\dot m_s/\dot m_a)\,w_{net,steam}\,]$
>
> **Work**
>
> $\dot m_a = 50{,}000/425.0 = 117.65$ kg/s
>
> **Answer:** $\dot m_a = 117.65$ kg/s

### F8-5

Combined plant with $W_{net} = 50{,}000$ kW; air flow 117.65 kg/s; $h_2 = 629.41$ (compressor exit), $h_3 = 1500$ kJ/kg (turbine inlet). Only the combustor adds outside heat.

> [!question]- Part 1. Find the heat added from outside.
> **Hint**
>
> $Q_{in} = \dot m_a\,(h_3 - h_2)$
>
> **Work**
>
> $Q_{in} = 117.65 \times (1500 - 629.41) = 102{,}425$ kW
>
> **Answer:** $Q_{in} = 102424.9135$ kW

> [!question]- Part 2. Find the combined-cycle efficiency.
> **Hint**
>
> $e_{cc} = W_{net}/Q_{in}$
>
> **Work**
>
> $e_{cc} = 50{,}000/102{,}425 = 48.82$ %
>
> **Answer:** $e_{cc} = 48.82$ %

### F8-6

A topping cycle ($e_1 = 32$ %) feeds a bottoming cycle ($e_2 = 30$ %).

> [!question]- Part 1. All the rejected heat is passed on. Find the combined efficiency.
> **Hint**
>
> $e_{cc} = e_1 + e_2 - e_1\,e_2$
>
> **Work**
>
> $e_{cc} = 0.32 + 0.3 - 0.096 = 52.4$ %
>
> **Answer:** $e_{cc} = 52.40$ %

> [!question]- Part 2. Only 80 % of the rejected heat is recovered. Find the combined efficiency.
> **Hint**
>
> $e_{cc} = e_1 + e_2\,e_{HR}\,(1 - e_1)$
>
> **Work**
>
> $e_{cc} = 0.32 + 0.3 \times 0.8 \times (1 - 0.32) = 48.32$ %
>
> **Answer:** $e_{cc} = 48.32$ %

### F8-7

Three cycles in series, each passing on all its rejected heat: $e_1 = 40$ %, $e_2 = 30$ %, $e_3 = 20$ %.

> [!question]- Part 1. Find the overall efficiency.
> **Hint**
>
> $e_{cc} = 1 - (1 - e_1)(1 - e_2)(1 - e_3)$
>
> **Work**
>
> $e_{cc} = 1 - 0.60 \times 0.70 \times 0.80 = 66.4$ %
>
> **Answer:** $e_{cc} = 66.40$ %


## Mercury-steam binary vapor cycle

### F9-1

Mercury turbine inlet: $s_a = 0.52$ kJ/kg·K, $h_a = 363.0$ kJ/kg. At the condensing pressure: $s_f = 0.081$, $s_g = 0.661$ kJ/kg·K; $h_f = 36.0$, $h_g = 330.0$ kJ/kg.

> [!question]- Part 1. Find the isentropic exit quality and enthalpy.
> **Hint**
>
> $x_{bs} = (s_a - s_{f,b})/(s_{g,b} - s_{f,b})$; $h_{bs} = h_{f,b} + x_{bs}\,(h_{g,b} - h_{f,b})$
>
> **Work**
>
> $x_{bs} = (0.52 - 0.081)/(0.661 - 0.081) = 0.7569$
>
> $h_{bs} = 36.0 + 0.7569 \times (330.0 - 36.0) = 258.53$ kJ/kg
>
> **Answer:** $x_{bs} = 0.7569$; $h_{bs} = 258.53$ kJ/kg

### F9-2

Mercury turbine: $h_a = 363.0$, $h_{bs} = 258.53$ kJ/kg; turbine efficiency 85 %.

> [!question]- Part 1. Find the actual exit enthalpy.
> **Hint**
>
> $h_b = h_a - e_{T,Hg}\,(h_a - h_{bs})$
>
> **Work**
>
> $h_b = 363.0 - 0.85 \times (363.0 - 258.53) = 274.20$ kJ/kg
>
> **Answer:** $h_b = 274.20$ kJ/kg

> [!question]- F9-3. Mercury leaves its condenser as saturated liquid. How do you find $h_c$, and what happens to the mercury condenser?
> $h_c = h_f$ at the mercury condenser pressure. The mercury condenser is also the steam boiler (evaporator): the heat mercury gives up evaporates the water.

### F9-4

Mercury pump: $v_f = 7.35e-05$ m³/kg, inlet 20 kPa, exit 1000 kPa, $h_c = 36.0$ kJ/kg.

> [!question]- Part 1. Find the pump work and the pump-exit enthalpy.
> **Hint**
>
> $w_{P,Hg} = v_{f,c}\,(P_d - P_c)$; $h_d = h_c + w_{P,Hg}$
>
> **Work**
>
> $w_{P,Hg} = 7.35e-05 \times (1000 - 20) = 0.072$ kJ/kg
>
> $h_d = 36.0 + 0.072 = 36.072$ kJ/kg
>
> **Answer:** $w_{P,Hg} = 0.07203$ kJ/kg; $h_d = 36.072$ kJ/kg

### F9-5

Water at the steam boiler pressure has $h_{fg} = 1700$ kJ/kg. Mercury leaves its turbine at $h_b = 274.20$ and leaves its condenser at $h_c = 36.0$ kJ/kg.

> [!question]- Part 1. Find the kg of mercury circulated per kg of water.
> **Hint**
>
> $m\,(h_b - h_c) = h_{fg,steam}$, so $m = h_{fg,steam}/(h_b - h_c)$
>
> **Work**
>
> $m = 1700/(274.20 - 36.0) = 7.137$ kg Hg per kg water
>
> **Answer:** $m = 7.137$ kg/kg

### F9-6

$m = 7.137$ kg Hg per kg water; mercury enters its boiler at $h_d = 36.072$ and leaves at $h_a = 363.0$ kJ/kg.

> [!question]- Part 1. Find the heat supplied to the mercury per kg of water.
> **Hint**
>
> $q_{Hg} = m\,(h_a - h_d)$
>
> **Work**
>
> $q_{Hg} = 7.137 \times (363.0 - 36.072) = 2333.3$ kJ per kg water
>
> **Answer:** $q_{Hg} = 2,333.3$ kJ

### F9-7

Steam side: feedwater $h_4 = 200.0$, saturated liquid $h_f = 1085.8$, saturated vapor $h_g = 2800.0$, turbine inlet $h_1 = 3200.0$ kJ/kg. Mercury boiler heat $q_{Hg} = 2333.3$ kJ per kg water.

> [!question]- Part 1. Find the economizer heat and the superheater heat.
> **Hint**
>
> $q_{econ} = h_{f,steam} - h_4$; $q_{SH} = h_1 - h_{g,steam}$
>
> **Work**
>
> $q_{econ} = 1085.8 - 200.0 = 885.8$ kJ/kg
>
> $q_{SH} = 3200.0 - 2800.0 = 400$ kJ/kg
>
> **Answer:** $q_{econ} = 885.8$ kJ/kg; $q_{SH} = 400.0$ kJ/kg

> [!question]- Part 2. Find the total heat supplied per kg of water.
> **Hint**
>
> $q_{in} = q_{Hg} + q_{econ} + q_{SH}$
>
> **Work**
>
> $q_{in} = 2333.3 + 885.8 + 400 = 3619.1$ kJ
>
> **Answer:** $q_{in} = 3,619.1$ kJ

### F9-8

Per kg of water: $m = 7.137$ kg Hg; mercury turbine $h_a = 363.0$, $h_b = 274.20$ kJ/kg; steam turbine $h_1 = 3200.0$, $h_2 = 2100.0$ kJ/kg; mercury pump work 0.072 kJ/kg; steam pump $h_3 = 190.0$, $h_4 = 200.0$ kJ/kg; total heat supplied $q_{in} = 3619.1$ kJ.

> [!question]- Part 1. Find the mercury turbine work and the steam turbine work.
> **Hint**
>
> $w_{T,Hg} = m\,(h_a - h_b)$; $w_{T,steam} = h_1 - h_2$
>
> **Work**
>
> $w_{T,Hg} = 7.137 \times (363.0 - 274.20) = 633.8$ kJ
>
> $w_{T,steam} = 3200.0 - 2100.0 = 1100$ kJ
>
> **Answer:** $w_{T,Hg} = 633.8$ kJ; $w_{T,steam} = 1,100$ kJ

> [!question]- Part 2. Find the total pump work.
> **Hint**
>
> $w_{pumps} = m\,w_{P,Hg} + (h_4 - h_3)$
>
> **Work**
>
> $w_{pumps} = 7.137 \times 0.072 + (200.0 - 190.0) = 10.51$ kJ
>
> **Answer:** $w_{pumps} = 10.51$ kJ

> [!question]- Part 3. Find the net work.
> **Hint**
>
> $w_{net} = w_{T,Hg} + w_{T,steam} - w_{pumps}$
>
> **Work**
>
> $w_{net} = 633.8 + 1100 - 10.51 = 1723.3$ kJ
>
> **Answer:** $w_{net} = 1,723.3$ kJ

> [!question]- Part 4. Find the combined efficiency.
> **Hint**
>
> $e_{cc} = w_{net}/q_{in}$
>
> **Work**
>
> $e_{cc} = 1723.3/3619.1 = 47.62$ %
>
> **Answer:** $e_{cc} = 47.62$ %


## Cogeneration

### F10-1

3 kg/s of extracted steam at $h_{ext} = 2600$ kJ/kg returns from the process as liquid at $h_{ret} = 400$ kJ/kg.

> [!question]- Part 1. Find the process heat.
> **Hint**
>
> $Q_p = \dot m_p\,(h_{ext} - h_{ret})$
>
> **Work**
>
> $Q_p = 3 \times (2600 - 400) = 6600$ kW
>
> **Answer:** $Q_p = 6600$ kW

### F10-2

Two return streams mix adiabatically: 4 kg/s at 400 kJ/kg and 6 kg/s at 250 kJ/kg.

> [!question]- Part 1. Find the enthalpy of the mixed stream.
> **Hint**
>
> $h_{mix} = (\dot m_1 h_{m1} + \dot m_2 h_{m2})/(\dot m_1 + \dot m_2)$
>
> **Work**
>
> $h_{mix} = (4 \times 400 + 6 \times 250)/(4+6) = 310.0$ kJ/kg
>
> **Answer:** $h_{mix} = 310.0$ kJ/kg

### F10-3

Turbine with extraction: total flow 10 kg/s, inlet $h_{in} = 3300$; 3 kg/s is extracted at $h_{ext} = 2700$; the rest exhausts at $h_{exh} = 2200$ kJ/kg.

> [!question]- Part 1. Find the ideal turbine power.
> **Hint**
>
> $W_T = \dot m\,(h_{in} - h_{ext}) + (\dot m - \dot m_p)\,(h_{ext} - h_{exh})$
>
> **Work**
>
> $W_T = 10 \times (3300 - 2700) + (10 - 3) \times (2700 - 2200) = 6000 + 3500 = 9500$ kW
>
> **Answer:** $W_T = 9500$ kW

### F10-4

Steam generator: 10 kg/s, feedwater $h_{fw} = 200$ kJ/kg, turbine inlet $h_{in} = 3300$ kJ/kg.

> [!question]- Part 1. Find the heat added.
> **Hint**
>
> $Q_{in} = \dot m\,(h_{in} - h_{fw})$
>
> **Work**
>
> $Q_{in} = 10 \times (3300 - 200) = 31{,}000$ kW
>
> **Answer:** $Q_{in} = 31000$ kW

### F10-5

Cogeneration plant: $W_{net} = 4000$ kW, $Q_p = 6000$ kW, $Q_{in} = 15{,}000$ kW.

> [!question]- Part 1. Find the utilization factor.
> **Hint**
>
> $\varepsilon_u = (W_{net} + Q_p)/Q_{in}$
>
> **Work**
>
> $\varepsilon_u = (4000 + 6000)/15{,}000 = 66.67$ %
>
> **Answer:** $\varepsilon_u = 66.67$ %

> [!question]- Part 2. Find the power-to-heat ratio.
> **Hint**
>
> $PHR = W_{net}/Q_p$
>
> **Work**
>
> $PHR = 4000/6000 = 0.667$
>
> **Answer:** $PHR = 0.6667$

### F10-6

Steam-to-R-12 link: 5 kg/s of steam enters the heat exchanger at 2700 kJ/kg and leaves at 500 kJ/kg. Refrigerant: turbine inlet $h_{R1} = 250$, turbine exit $h_{R2} = 215$, condenser exit $h_{R3} = 60$, pump exit $h_{R4} = 62$ kJ/kg.

> [!question]- Part 1. Find the heat passed to the refrigerant.
> **Hint**
>
> $Q_{HX} = \dot m_{HX}\,(h_{ext} - h_{HX,out})$
>
> **Work**
>
> $Q_{HX} = 5 \times (2700 - 500) = 11{,}000$ kW
>
> **Answer:** $Q_{HX} = 11000$ kW

> [!question]- Part 2. Find the refrigerant flow.
> **Hint**
>
> $\dot m_R = Q_{HX}/(h_{R1} - h_{R4})$
>
> **Work**
>
> $\dot m_R = 11{,}000/(250 - 62) = 58.51$ kg/s
>
> **Answer:** $\dot m_R = 58.51$ kg/s

> [!question]- Part 3. Find the net power of the refrigerant cycle.
> **Hint**
>
> $W_{net,R} = \dot m_R\,[(h_{R1} - h_{R2}) - (h_{R4} - h_{R3})]$
>
> **Work**
>
> $W_{net,R} = 58.51 \times [(250 - 215) - (62 - 60)] = 1931$ kW
>
> **Answer:** $W_{net,R} = 1930.851064$ kW


## Plant numbers

> [!question]- F11-1. Geothermal resource temperature range, and the temperature most power plants need.
> Reservoirs run from 80 to 350 °C. Most power plants need water or steam above 180 °C.

> [!question]- F11-2. Extra power from a double-flash plant compared with single flash.
> 15 to 25 % more.

> [!question]- F11-3. Steam temperature limit (why topping cycles exist) and the furnace temperature.
> Steam is limited to about 600 °C; the furnace runs near 1300 °C. The gap is what a topping cycle uses.

> [!question]- F11-4. Combined-plant efficiencies from the lessons: GT-ST and MHD-gas turbine.
> GT-ST: about 45 %. MHD-gas turbine: 70 to 72 %. MHD gas about 3000 °C in and 2000 °C out.

> [!question]- F11-5. Cogeneration energy split in the lesson.
> 33 % electricity, 53 % useful heat, 14 % waste.

> [!question]- F11-6. Constants used throughout: water, and air in the cold-air standard.
> Water: $c_p = 4.187$ kJ/kg·°C, $\rho = 1000$ kg/m³. Air: $c_p = 1.005$ kJ/kg·K, $k = 1.4$.
