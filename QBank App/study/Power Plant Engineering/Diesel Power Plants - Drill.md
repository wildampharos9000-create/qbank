---
type: drill-set
generated: drill_to_md
drill: ppe-diesel-alco
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Diesel Power Plants (Agulan L4.0, Capote & Mandawe Ch. 4, ALCO Nos. 1-51, Day 8)"
companion: "[[Diesel Power Plants]]"
tags:
  - drill
---
# Diesel Power Plants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Diesel Power Plants]].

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

> [!question]- DAF9. Piston speed of a reciprocating engine
> $V_p = 2LN$ (m/s with $L$ in m and $N$ in rev/s).

> [!question]- DAF10. IMEP from an indicator card
> $p_{mi} = \dfrac{A_c S_c}{L_c}$ (kPa with $A_c$ in mm$^2$, $L_c$ in mm, $S_c$ in kPa/mm).

> [!question]- DAF11. Morse test indicated power for identical cylinders
> $IP_{(1)} = BP_{\text{all}} - BP_{\text{one cut}}$; $IP_{\text{total}} = n_c\,[BP_{\text{all}} - BP_{\text{one cut}}]$.

> [!question]- DAF12. Heat rate from thermal efficiency (SI and English)
> SI: $\text{HR} = 3600 / e$ (kJ/kWh); English: $\text{HR} = 2545 / e$ (Btu/hp$\cdot$h).

> [!question]- DAF13. Synchronous generator speed and gear reduction ratio
> $N_{\text{gen}} = \dfrac{120f}{P}$ (rpm, $f = 60\ \text{Hz}$ in the Philippines); speed ratio $= N_{\text{eng}}/N_{\text{gen}}$.

> [!question]- DAF14. Standard altitude power correction (pressure and temperature)
> $P = P_s\left(\dfrac{B}{29.92}\right)\sqrt{\dfrac{520}{T}}$ with $B = 29.92 - h/1000$ in Hg and $T = 520 - 3.6h/1000\ {}^\circ\text{R}$ ($h$ in ft).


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

### DAN10

A 8-cylinder, four-stroke diesel engine runs at 1800 rpm during a Morse test. Brake torque is 200 N·m with all cylinders firing and 162 N·m with one cylinder cut out.

> [!question]- Part 1. Find the total indicated power $IP$, friction power $FP$, and mechanical efficiency $e_m$.
> **Hint**
>
> $IP_{(1)} = BP_{\text{all}} - BP_{\text{cut}}$, $IP = n_c\,IP_{(1)}$, $FP = IP - BP_{\text{all}}$, $e_m = BP_{\text{all}}/IP$.
>
> **Work**
>
> $BP_{\text{all}} = 2\pi(200/1000)(1800/60) = 37.70$ kW; $BP_{\text{cut}} = 30.54$ kW; $IP_{(1)} = 7.16$ kW; $IP = 8(7.16) = 57.30$ kW; $FP = 19.60$ kW; $e_m = 65.8\%$.
>
> **Answer:** $IP = 57.30$ kW; $FP = 19.60$ kW; $e_m = 65.79$ %

### DAN11

A diesel engine has a brake heat rate of 9500 kJ/kWh, compression ratio 17, and cut-off ratio 2.3. Take $k = 1.4$.

> [!question]- Part 1. Find the ideal Diesel cycle efficiency $e$ and the brake engine efficiency $e_{eb}$.
> **Hint**
>
> $e_{tb} = 3600/\text{HR}$, $e = 1 - r_k^{1-k}\dfrac{r_c^k - 1}{k(r_c - 1)}$, $e_{eb} = e_{tb}/e$.
>
> **Work**
>
> $e_{tb} = 3600/9500 = 0.3789$; $e = 0.6091$; $e_{eb} = 0.3789/0.6091 = 62.21\%$.
>
> **Answer:** $e = 60.91$ %; $e_eb = 62.21$ %

### DAN12

A 500 kW diesel engine develops a shaft torque of 2 kN·m and drives a 6-pole, 60 Hz alternator through a speed reduction gear.

> [!question]- Part 1. Find the engine speed, generator synchronous speed, and gear speed reduction ratio.
> **Hint**
>
> $N_{\text{eng}} = 60\,BP/(2\pi T)$, $N_{\text{gen}} = 120f/P$, ratio $= N_{\text{eng}}/N_{\text{gen}}$.
>
> **Work**
>
> $N_{\text{eng}} = 2,387.3$ rpm; $N_{\text{gen}} = 120(60)/6 = 1,200$ rpm; ratio $= 2,387.3/1,200 = 1.99$.
>
> **Answer:** $N_eng = 2,387.3$ rpm; $N_gen = 1,200$ rpm; $ratio = 1.989$

### DAN13

At 101.325 kPa and 27 °C, a diesel engine delivers 400 kW brake power at 0.82 mechanical efficiency and BSFC 0.27 kg/kWh. It is moved to a high-altitude site at 88 kPa and 23 °C.

> [!question]- Part 1. Find the brake power and BSFC at the elevated site using the engine constants.
> **Hint**
>
> $FP$ and $\dot m_f$ stay constant; $IP_2 = IP_1(\rho_2/\rho_1)$ and $BP_2 = IP_2 - FP$.
>
> **Work**
>
> $IP_1 = 487.80$ kW; $FP = 87.80$ kW; $\rho_2/\rho_1 = 0.8802$; $IP_2 = 429.38$ kW; $BP_2 = 341.57$ kW; $\text{BSFC}_2 = 108.00/341.57 = 0.3162$ kg/kWh.
>
> **Answer:** $BP_2 = 341.57$ kW; $BSFC_2 = 0.3162$ kg/kWh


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

> [!question]- DAT6. Bridge gauge
> A gauge used to check the radial wear and alignment of crankshaft main bearings.

> [!question]- DAT7. Planimeter
> An instrument used to measure the enclosed area of an indicator card ($P$-$V$ diagram) to compute IMEP.

> [!question]- DAT8. Diesel knock
> Rough, noisy combustion caused by a long ignition delay that lets excess fuel accumulate and ignite almost all at once.

> [!question]- DAT9. Closed cooling system
> A two-loop cooling arrangement where treated fresh water circulates through the engine jackets and rejects heat to raw water in a heat exchanger.

> [!question]- DAT10. Day tank
> An engine-room fuel tank holding roughly 24 hours of fuel supply, with overflow returning to main storage.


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

> [!question]- DAQ6. Why does a diesel engine retain high thermal efficiency at part load compared with a gasoline engine?
> Load is controlled by fuel quantity (quality governing) without throttling intake air, so compression pressure stays high and pumping losses remain small.

> [!question]- DAQ7. Why must exhaust gas leaving a waste heat recovery boiler stay above the acid dew point?
> Below the acid dew point, sulfur oxides and water vapor condense into sulfuric acid and corrode the boiler tubes.

> [!question]- DAQ8. Why are large stationary diesel engines (above roughly 75 kW) started with compressed air instead of electric batteries?
> Their high compression ratios and heavy rotating inertia require far more cranking torque than practical battery-motor starters can deliver.
