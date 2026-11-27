---
type: drill-set
generated: drill_to_md
drill: ppe-diesel-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "9.8 Diesel Power Plants (ALCO additions)"
companion: "[[P4C.8 Diesel Power Plants]]"
board-subject: PIPE
tags:
  - drill
---
# Diesel Power Plants, ALCO board problems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.8 Diesel Power Plants]].

## Formulas from memory

> [!question]- DAF1. Displacement, double-acting engine
> $V_D = \frac{\pi}{4}(D^2 L + (D^2 - d^2)L)\,N\,n_c$; $N$ is rev/s for two-stroke, rev/s over 2 for four-stroke

> [!question]- DAF2. Friction power from the mechanical efficiency
> $FP = BP\left(\dfrac{1}{e_m} - 1\right)$

> [!question]- DAF3. Heating value from API gravity
> $Q_h = 41{,}130 + 139.6\,(°\text{API})$ kJ/kg; $SG = 141.5/(131.5 + °\text{API})$

> [!question]- DAF4. Fuel volume at 15.6 °C from a warm volume
> $V_{15.6} = V_t\,SG_t/SG_{15.6}$, with $SG_t = SG_{15.6}[1 - 0.0007(t - 15.6)]$

> [!question]- DAF5. Cut-off ratio from injection data
> $r_c = (V_c + \text{injected fraction}\,V_D)/V_c$

> [!question]- DAF6. Pressure effect alone at altitude
> $P = P_s\,B/29.92$ with $B = 29.92 - h_{ft}/1000$ in Hg

> [!question]- DAF7. Heat balance of an engine
> $Q_g = BP + Q_{\text{jacket}} + Q_{\text{exhaust}} + Q_{\text{friction and radiation}}$

> [!question]- DAF8. English-unit cooling water
> $\dot m_w\ (\text{lb/min}) = Q\ (\text{Btu/min})/(c_p\Delta t)$; gpm $= \dot m_w(7.481)/62.4$; 1 hp = 42.4 Btu/min


## Problems with fresh numbers

### DAN1

A double-acting, two-stroke, 6-cylinder engine has bore 0.8 m, stroke 1.2 m and piston rod diameter 0.2 m. It runs at 120 rpm. The indicated mean effective pressures above and below the pistons are 6 bar and 5.2 bar. The mechanical efficiency is 0.8.

> [!question]- Part 1. Find the total indicated power.
> **Hint**
>
> head end $\frac{\pi}{4}D^2$, crank end $\frac{\pi}{4}(D^2 - d^2)$; $IP = p_{mi}V_D$
>
> **Work**
>
> $V_h = 7.238$; $V_c = 6.786$ m³/s; $IP = 7,872$ kW
>
> **Answer:** $IP = 7,872$ kW

> [!question]- Part 2. Find the brake power.
> **Hint**
>
> $BP = e_m IP$
>
> **Work**
>
> $BP = 6,297$ kW
>
> **Answer:** $BP = 6,297$ kW

### DAN2

A diesel plant uses 1 barrel (42 gal; 1 gal = 3.785 L) of 25 °API oil per 550 kWh produced. The generator efficiency is 0.95 and the engine mechanical efficiency 0.8.

> [!question]- Part 1. Find the mass of oil in one barrel and its heating value.
> **Hint**
>
> $SG = 141.5/(131.5 + °API)$; $Q_h = 41{,}130 + 139.6\,°API$
>
> **Work**
>
> $m = 143.7$ kg; $Q_h = 44,620$ kJ/kg
>
> **Answer:** $m = 143.7$ kg; $Q_h = 44,620$ kJ/kg

> [!question]- Part 2. Find the thermal efficiency based on the indicated power.
> **Hint**
>
> indicated output $= \text{kWh}/(\eta_g e_m)$
>
> **Work**
>
> $IP\,t = 723.7$ kWh; $e_{ti} = 40.62$ %
>
> **Answer:** $e_ti = 40.62$ %

### DAN3

A diesel-electric plant used 180 gal of 26 °API fuel measured at 30 °C in 24 h and produced 3930 kWh. Fuel was bought at P5.5 per litre at 15.6 °C. Use $SG_t = SG_{15.6}[1 - 0.0007(t - 15.6)]$.

> [!question]- Part 1. Find the volume at 15.6 °C in litres.
> **Hint**
>
> $V_{15.6} = V_t\,SG_t/SG_{15.6}$
>
> **Work**
>
> $SG_{15.6} = 0.8984$; $SG_t = 0.8894$; $V_{15.6} = 178.2$ gal $= 674.4$ L
>
> **Answer:** $V = 674.4$ L

> [!question]- Part 2. Find the fuel cost per kWh in pesos.
> **Hint**
>
> litres times price over kWh
>
> **Work**
>
> cost $= 0.944$ P/kWh
>
> **Answer:** $cost = 0.9439$ P/kWh

### DAN4

A 6-cylinder four-stroke engine, 0.4 m × 0.5 m, runs at 300 rpm with an imep of 130 psi. Fuel consumption is 0.6 lb per indicated hp-hr on 18500 Btu/lb. The jacket water carries away 0.3 of the heat supplied and may rise 40 °F ($c_p$ = 1 Btu/lb·°F). 14.7 psi = 101.325 kPa; 1 hp = 0.746 kW.

> [!question]- Part 1. Find the indicated power in hp.
> **Hint**
>
> $IP = p_{mi}V_D$
>
> **Work**
>
> $V_D = 0.942$ m³/s; $IP = 845$ kW $= 1,132$ hp
>
> **Answer:** $IHP = 1,132$ hp

> [!question]- Part 2. Find the jacket-water flow in gpm.
> **Hint**
>
> $Q_j = f_j\dot m_f Q_h$; 7.481 gal per ft³, 62.4 lb/ft³
>
> **Work**
>
> $\dot m_f = 679$ lb/h; $Q_j = 62,830$ Btu/min; $\dot m_w = 1,571$ lb/min; $188.3$ gpm
>
> **Answer:** $V_w = 188.3$ gpm

### DAN5

An engine of 1000 kW brake power uses 0.23 kg/kWh of fuel of 44099 kJ/kg. The jacket-water loss is 0.28 and the friction and radiation loss 0.07 of the fuel energy. A waste heat boiler recovers 0.4 of the exhaust loss and makes dry saturated steam with $h_g$ = 2689.1 kJ/kg from feedwater at 80 °C (take $h_f = 4.187\,t$).

> [!question]- Part 1. Find the exhaust loss.
> **Hint**
>
> $Q_g = BP + Q_j + Q_{ex} + Q_{fr}$
>
> **Work**
>
> $Q_g = 2,817$ kW; exhaust $= 831$ kW
>
> **Answer:** $Q_ex = 831.3$ kW

> [!question]- Part 2. Find the steam produced in kg/h.
> **Hint**
>
> $\dot m_s(h_g - h_f) = f Q_{ex}$
>
> **Work**
>
> $Q_b = 333$ kW; $\dot m_s = 509$ kg/h
>
> **Answer:** $m_s = 508.5$ kg/h

### DAN6

A 2000 kW diesel engine works at an altitude of 1000 m ($B = 29.92 - h/1000$ in Hg and $T = 520 - 3.6h/1000$ °R, with $h$ in ft).

> [!question]- Part 1. Find the power considering the pressure effect alone.
> **Hint**
>
> $P = P_s B/29.92$
>
> **Work**
>
> $h = 3,281$ ft; $B = 26.639$ in Hg; $P = 1,780.7$ kW
>
> **Answer:** $P = 1,780.7$ kW

> [!question]- Part 2. Find the power with pressure and temperature (standard form).
> **Hint**
>
> $P = P_s(B/29.92)\sqrt{520/T}$
>
> **Work**
>
> $T = 508.2$ °R; $P = 1,801.3$ kW
>
> **Answer:** $P = 1,801.3$ kW

### DAN7

A four-stroke, single-acting, 6-cylinder diesel engine, bore 0.394 m and stroke 0.5 m, delivers 300 bhp at 320 rpm. The mechanical efficiency is 0.89. Use 1 hp = 0.746 kW.

> [!question]- Part 1. Find the brake mean effective pressure.
> **Hint**
>
> $BP = p_{mb}V_D$
>
> **Work**
>
> $V_D = 0.975$ m³/s; $p_{mb} = 229.4$ kPa
>
> **Answer:** $p_mb = 229.4$ kPa

> [!question]- Part 2. Find the indicated mean effective pressure.
> **Hint**
>
> $p_{mi} = p_{mb}/e_m$
>
> **Work**
>
> $p_{mi} = 257.8$ kPa
>
> **Answer:** $p_mi = 257.8$ kPa

### DAN8

A dynamometer test of 1 hour at steady load: the engine burns 45 kg of fuel of 43000 kJ/kg and develops a torque of 2 kN·m at 700 rpm.

> [!question]- Part 1. Find the brake power.
> **Hint**
>
> $BP = 2\pi TN$
>
> **Work**
>
> $BP = 146.61$ kW
>
> **Answer:** $BP = 146.61$ kW

> [!question]- Part 2. Find the brake thermal efficiency.
> **Hint**
>
> $e_{tb} = BP/(\dot m_f Q_h)$
>
> **Work**
>
> $e_{tb} = 146.61/537.50 = 27.28$ %
>
> **Answer:** $e_tb = 27.28$ %

### DAN9

A 60 bhp blast-furnace gas engine uses 9 ft³ of gas per bhp-hr. The gas has a heating value of 32000 kJ/m³ (1 m = 3.281 ft; 1 hp = 0.746 kW).

> [!question]- Part 1. Find the brake thermal efficiency.
> **Hint**
>
> heat in kW $= $ ft³/h converted to m³/h, times $Q_h$, over 3600
>
> **Work**
>
> $Q_g = 135.90$ kW; $e_{tb} = 32.94$ %
>
> **Answer:** $e_tb = 32.94$ %


## Terms

> [!question]- DAT1. Two-stroke against four-stroke in the displacement
> Two-stroke: $N$ = rev/s; four-stroke: $N/2$; double-acting adds the crank-end area $(D^2 - d^2)$.

> [!question]- DAT2. Pressure effect alone
> Only $B/29.92$; no temperature factor.

> [!question]- DAT3. Barrel
> 42 US gallons, 159 L.

> [!question]- DAT4. Units that the ALCO key mixes
> 1 hp = 0.746 kW; 14.7 psi = 101.325 kPa; 1 hp = 42.4 Btu/min; 1 kgf-m = 0.00981 kN·m.

> [!question]- DAT5. Exhaust loss
> The fuel energy left after brake power, jacket water and friction and radiation; the waste heat boiler takes a fraction of it.


## Theory check

> [!question]- DAQ1. ALCO No. 25 asks for the pressure effect alone and keys 983 kW. What is the pressure-alone value for 1000 kW at 1500 m?
> 835.5 kW; the key's 983 kW comes from a temperature factor only.

> [!question]- DAQ2. ALCO No. 49 states 95 % mechanical efficiency but the key divides by 0.85. What does the stated 95 % give?
> 53.7 %, not among the choices; the keyed 60 % needs 85 %.

> [!question]- DAQ3. Jacket-water loss is a fraction of which energy?
> The heat supplied by the fuel, not the brake power.

> [!question]- DAQ4. A fuel volume is measured warm. What is done before pricing it?
> Correct it to 15.6 °C with the specific-gravity relation.

> [!question]- DAQ5. Why is the friction power constant in the altitude items?
> The engine constants of the handout hold it fixed; only the indicated power follows the air density.
