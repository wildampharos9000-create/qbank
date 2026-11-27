---
type: drill-set
generated: drill_to_md
drill: ppe-steam-prime-movers-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "ALCO Steam Engine 1 to 9 and Steam Turbine 1 to 10"
companion: "[[P4C.4 Steam Prime Movers (Nozzles, Turbines and Engines)]]"
board-subject: PIPE
tags:
  - drill
---
# Steam Engines and Turbines (ALCO board items) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.4 Steam Prime Movers (Nozzles, Turbines and Engines)]].

## Formulas from memory

> [!question]- PMF1. Turbine energy balance with kinetic energy and heat loss
> $\dot W = \dot m(h_1 - h_2) + \dot m\dfrac{V_1^2 - V_2^2}{2000} - \dot Q_{loss}$ (kW, $V$ in m/s)

> [!question]- PMF2. Turbine with an extraction
> $\dot W = \dot m_1h_1 - \dot m_2h_2 - \dot m_3h_3 - \dot Q$

> [!question]- PMF3. Stage efficiency and actual exit
> $h_{2a} = h_1 - \eta(h_1 - h_{2s})$

> [!question]- PMF4. Willans line
> $\dot m_s = aL + b$, with $L$ in kW

> [!question]- PMF5. Displacement of a double-acting engine
> $V_D = 2(\pi D^2/4)LN$

> [!question]- PMF6. Indicated and brake power
> $P_{ind} = p_{mi}V_D$; $P_b = \eta_m P_{ind}$

> [!question]- PMF7. Thermal efficiencies of an engine
> $\eta_{ti} = P_{ind}/[\dot m_s(h_1 - h_{f2})]$; $\eta_{tb} = P_b/[\dot m_s(h_1 - h_{f2})]$

> [!question]- PMF8. Engine efficiencies and the Rankine link
> $\eta_{ei} = P_{ind}/[\dot m_s(h_1 - h_2)]$; $\eta_{ti} = \eta_{ei}\eta_R$; $\eta_R = (h_1 - h_2)/(h_1 - h_{f2})$

> [!question]- PMF9. English-unit indicated horsepower
> $P = p(144)V_D/33{,}000$, $p$ in psi, $V_D$ in ft³/min

> [!question]- PMF10. Brake horsepower to kW (ALCO)
> $\times 0.746$


## Problems with fresh numbers

### PMA1

A steam turbine receives 4000 kg/h at $h_1$ = 3100 kJ/kg and 20 m/s. It exhausts at 0.88 quality ($h_f$ = 191.83, $h_{fg}$ = 2392.8 kJ/kg) and 50 m/s. Heat loss 15000 kJ/h.

> [!question]- Part 1. Find the exhaust enthalpy.
> **Hint**
>
> $h_2 = h_f + xh_{fg}$
>
> **Work**
>
> $h_2 = 2,297.49$ kJ/kg
>
> **Answer:** $h_2 = 2,297.49$ kJ/kg

> [!question]- Part 2. Find the power developed.
> **Hint**
>
> $\dot m(h_1 - h_2) + \Delta KE - \dot Q$
>
> **Work**
>
> $\Delta KE = -1.167$ kW; $\dot Q = 4.17$ kW; $\dot W = 886.34$ kW
>
> **Answer:** $W = 886.34$ kW

### PMA2

An extraction turbine with its condenser receives steam at $h_1$ = 3200 kJ/kg. 1.5 kg/s of dry saturated steam ($h_2$ = 2763.5) is extracted for heating and 1 kg/s leaves the condenser as liquid ($h_3$ = 109.84) while 1400 kW goes to the cooling water. Casing heat loss 10 kW; mechanical-electrical efficiency 0.92.

> [!question]- Part 1. Find the steam flow into the turbine.
> **Hint**
>
> mass balance
>
> **Work**
>
> $\dot m_1 = 2.50$ kg/s
>
> **Answer:** $m_1 = 2.500$ kg/s

> [!question]- Part 2. Find the turbine shaft power and the generator output.
> **Hint**
>
> energy balance on turbine plus condenser
>
> **Work**
>
> $\dot W = 2,334.91$ kW; output $2,148.1$ kW
>
> **Answer:** $W = 2,334.91$ kW; $Output = 2,148.1$ kW

### PMA3

A steam engine develops 50 Bhp (1 hp = 0.746 kW) at 0.9 mechanical efficiency on 736.36 kg/h of steam. $h_1$ = 2779.4, isentropic exhaust $h_2$ = 2450, exhaust liquid $h_{f2}$ = 420 kJ/kg.

> [!question]- Part 1. Find the indicated power.
> **Hint**
>
> brake power over mechanical efficiency
>
> **Work**
>
> $P_b = 37.30$ kW; $P_{ind} = 41.44$ kW
>
> **Answer:** $P_ind = 41.44$ kW

> [!question]- Part 2. Find the indicated engine efficiency.
> **Hint**
>
> $P_{ind}/[\dot m_s(h_1 - h_2)]$
>
> **Work**
>
> $\eta_{ei} = 61.51$ %
>
> **Answer:** $η_ei = 61.51$ %

> [!question]- Part 3. Find the equivalent Rankine efficiency and the indicated thermal efficiency.
> **Hint**
>
> $\eta_R = (h_1 - h_2)/(h_1 - h_{f2})$; $\eta_{ti} = \eta_{ei}\eta_R$
>
> **Work**
>
> $\eta_R = 13.96$ %; $\eta_{ti} = 8.59$ %
>
> **Answer:** $η_R = 13.96$ %; $η_ti = 8.588$ %

### PMA4

A double-acting engine, 0.3 m bore, 0.45 m stroke, runs at 220 rpm with indicated mean effective pressure 500 kPa and mechanical efficiency 0.85. It uses 2500 kg/h of steam at 2800 kJ/kg; the exhaust liquid has 400 kJ/kg.

> [!question]- Part 1. Find the indicated and brake power.
> **Hint**
>
> $V_D = 2(\pi D^2/4)LN$; $P_{ind} = p_{mi}V_D$
>
> **Work**
>
> $V_D = 0.2333$ m³/s; $P_{ind} = 116.63$; $P_b = 99.14$ kW
>
> **Answer:** $P_ind = 116.63$ kW; $P_b = 99.14$ kW

> [!question]- Part 2. Find the brake and indicated thermal efficiencies.
> **Hint**
>
> divide by $\dot m_s(h_1 - h_{f2})$
>
> **Work**
>
> $\eta_{tb} = 5.95$ %; $\eta_{ti} = 7.00$ %
>
> **Answer:** $η_tb = 5.948$ %; $η_ti = 6.998$ %

### PMA5

An engine has an average steam pressure of 100 psi, a piston diameter of 8 in. and a stroke of 10 in., and runs at 350 rpm (double-acting).

> [!question]- Part 1. Find the piston displacement in ft³/min.
> **Hint**
>
> $2(\pi/4)D^2LN$ in feet
>
> **Work**
>
> $V_D = 203.62$ ft³/min
>
> **Answer:** $V_D = 203.62$ ft³/min

> [!question]- Part 2. Find the indicated horsepower.
> **Hint**
>
> $p(144)V_D/33{,}000$
>
> **Work**
>
> $P = 88.9$ hp ($= 66.3$ kW)
>
> **Answer:** $P = 88.85$ hp

### PMA6

(a) An engine of 0.12 brake thermal efficiency uses 800 kg/h of steam at 2800 kJ/kg; the exhaust liquid is 400 kJ/kg. (b) An engine of 0.6 indicated engine efficiency has $h_1$ = 2800 and isentropic exhaust 2000 kJ/kg, uses 800 kg/h and has 0.9 mechanical efficiency.

> [!question]- Part 1. (a) Find the brake power.
> **Hint**
>
> $\eta_{tb}\dot m_s(h_1 - h_{f2})$
>
> **Work**
>
> $P_b = 64.00$ kW
>
> **Answer:** $P_b = 64.00$ kW

> [!question]- Part 2. (b) Find the brake power.
> **Hint**
>
> $P_{ind} = \eta_{ei}\dot m_s(h_1 - h_2)$, then × mechanical efficiency
>
> **Work**
>
> $P_{ind} = 106.67$; $P_b = 96.00$ kW
>
> **Answer:** $P_b = 96.00$ kW

### PMA7

A 8000 kW turbine has the Willans line $\dot m_s = 5.5L + 2500$ kg/h ($L$ in kW).

> [!question]- Part 1. Find the steam consumption at 0.6 of rated load.
> **Hint**
>
> substitute the load in kW
>
> **Work**
>
> $L = 4,800$ kW; $\dot m_s = 28,900$ kg/h
>
> **Answer:** $m_s = 28,900$ kg/h

> [!question]- Part 2. Find the steam rate at that load.
> **Hint**
>
> $\dot m_s/L$
>
> **Work**
>
> $6.021$ kg/kWh
>
> **Answer:** $steam rate = 6.021$ kg/kWh

### PMA8

A turbine inlet is 3400 kJ/kg and the isentropic exit 2500 kJ/kg. The stage efficiency is 0.8.

> [!question]- Part 1. Find the actual exit enthalpy.
> **Hint**
>
> $h_{2a} = h_1 - \eta(h_1 - h_{2s})$
>
> **Work**
>
> $h_{2a} = 2,680.0$ kJ/kg
>
> **Answer:** $h_2a = 2,680.0$ kJ/kg

> [!question]- Part 2. Find the turbine work.
> **Hint**
>
> $h_1 - h_{2a}$
>
> **Work**
>
> $W = 720.0$ kJ/kg
>
> **Answer:** $W = 720.0$ kJ/kg


## Terms

> [!question]- PMT1. Brake power
> Power at the shaft, measured by a brake or dynamometer.

> [!question]- PMT2. Indicated power
> Power developed in the cylinder, from the indicator diagram.

> [!question]- PMT3. Mechanical efficiency
> Brake power over indicated power.

> [!question]- PMT4. Stage efficiency
> Actual enthalpy drop over the isentropic drop.

> [!question]- PMT5. Extraction turbine
> Some steam is drawn off at an intermediate pressure for heating.

> [!question]- PMT6. Willans line
> Steam consumption against load; a straight line with a positive intercept.

> [!question]- PMT7. Equivalent Rankine engine
> Isentropic expansion to the exhaust pressure and condensation to saturated liquid.

> [!question]- PMT8. Double-acting engine
> Steam acts on both sides of the piston, doubling the displacement.


## Theory check

> [!question]- PMQ1. Thermal or engine efficiency: which divides by $h_1 - h_{f2}$?
> Thermal. Engine efficiency divides by $h_1 - h_2$.

> [!question]- PMQ2. Does a 60 Bhp rating give the indicated power?
> No. Indicated power is brake over mechanical efficiency.

> [!question]- PMQ3. Where is the boundary when the condenser is inside it?
> The cooling-water heat appears in the balance; the exhaust enthalpy does not.

> [!question]- PMQ4. What does ALCO Steam Turbine No. 3 show about a printed answer?
> It prints 117.01 for 1117.01 kJ/kg; check the order of magnitude.

> [!question]- PMQ5. When does a single-acting engine apply?
> Only when the stem says so; ALCO assumes double-acting.

> [!question]- PMQ6. What load goes into the Willans line?
> The load in kW, not the percentage.
