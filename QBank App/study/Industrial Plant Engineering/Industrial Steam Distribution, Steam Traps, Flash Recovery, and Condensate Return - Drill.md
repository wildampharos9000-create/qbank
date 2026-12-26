---
type: drill-set
generated: drill_to_md
drill: ipe-steam-distribution
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return"
companion: "[[Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return]]"
tags:
  - drill
---
# Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return]].

## Formulas from memory

> [!question]- ISD-F1. Required inside diameter of a steam pipe from mass flow rate, specific volume, and velocity
> $D_i = \sqrt{\dfrac{4\,\dot{m}\,v}{\pi\,V}}$ ($\dot{m}$ in kg/s, $v$ in $\text{m}^3/\text{kg}$, $V$ in m/s)

> [!question]- ISD-F2. Darcy-Weisbach frictional pressure drop in a steam main
> $\Delta P = f\,\dfrac{L_{\text{eq}}}{D_i}\,\dfrac{\rho\,V^2}{2}$ ($\Delta P$ in Pa, $\rho = 1/v$)

> [!question]- ISD-F3. Spray desuperheater water mass flow rate
> $\dot{m}_w = \dot{m}_1\,\dfrac{h_1 - h_{\text{out}}}{h_{\text{out}} - h_w}$

> [!question]- ISD-F4. Pipe warm-up condensate mass formed during cold startup
> $m_{\text{wu}} = \dfrac{m_{\text{pipe}}\,c_{p,\text{pipe}}\,(T_{\text{sat}} - T_{\text{init}})}{h_{fg}}$

> [!question]- ISD-F5. Steady-state running condensate rate from pipe heat loss (in kg/h)
> $\dot{m}_{\text{run}} = \dfrac{3600\,\dot{Q}_{\text{loss}}}{h_{fg}}$ ($\dot{Q}_{\text{loss}}$ in kW, $h_{fg}$ in kJ/kg)

> [!question]- ISD-F6. Steam trap differential pressure and coil stall condition
> $\Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}}$; coil stalls when $\Delta P_{\text{trap}} \le 0$

> [!question]- ISD-F7. Flash steam mass fraction when saturated condensate drops from $P_1$ to $P_2$
> $x_f = \dfrac{h_{f1} - h_{f2}}{h_{fg2}}$ (always use downstream $h_{fg2}$)

> [!question]- ISD-F8. Minimum flash vessel inside diameter to prevent liquid carryover
> $D_v = \sqrt{\dfrac{4\,\dot{m}_f\,v_{g2}}{\pi\,V_{\text{steam}}}}$ with $V_{\text{steam}} \le 3.0\ \text{m/s}$

> [!question]- ISD-F9. Boiler fuel mass rate saved by returning hot condensate instead of cold makeup water
> $\dot{m}_{\text{fuel,saved}} = \dfrac{\dot{m}_c\,(h_{f,c} - h_{f,\text{makeup}})}{\eta_{\text{boiler}}\,\text{HHV}}$

> [!question]- ISD-F10. Net Positive Suction Head Available ($\text{NPSH}_a$) for a hot condensate pump
> $\text{NPSH}_a = \dfrac{P_{\text{surf}} - P_{\text{vap}}(T)}{\rho\,g} + h_s - h_{f,\text{suction}} \ge \text{NPSH}_r$


## Problems with fresh numbers

### ISD-N1

A steam main carries 4 kg/s of dry saturated steam with specific volume $v_g = 0.31558$ $\text{m}^3/\text{kg}$ at a target velocity of 28 m/s.

> [!question]- Part 1. Find the volumetric flow rate $\dot{V}$ ($\text{m}^3/\text{s}$) and the required inside pipe diameter $D_i$ (mm).
> **Hint**
>
> $\dot{V} = \dot{m}\,v_g$ and $D_i = \sqrt{4\dot{V}/(\pi V)}$
>
> **Work**
>
> $\dot{V} = (4)(0.31558) = 1.2623\ \text{m}^3/\text{s}$; $D_i = \sqrt{4(1.2623)/(\pi \times 28)} \times 1000 = 239.6\ \text{mm}$
>
> **Answer:** $V_dot = 1.2623$ m^3/s; $D_i = 239.6$ mm

### ISD-N2

After a PRV, 2.5 kg/s of superheated steam ($h_1 = 2791$ kJ/kg) enters a spray desuperheater to reach $h_{\text{out}} = 2750.3$ kJ/kg using spray water at $h_w = 251.2$ kJ/kg.

> [!question]- Part 1. Find the required spray water rate $\dot{m}_w$ (kg/h) and total outlet steam flow $\dot{m}_{\text{tot}}$ (kg/s).
> **Hint**
>
> $\dot{m}_w = \dot{m}_1 (h_1 - h_{\text{out}})/(h_{\text{out}} - h_w)$
>
> **Work**
>
> $\dot{m}_w = 2.5(2791 - 2750.3)/(2750.3 - 251.2) = 0.0407\ \text{kg/s} = 146.6\ \text{kg/h}$; $\dot{m}_{\text{tot}} = 2.5 + 0.0407 = 2.541\ \text{kg/s}$
>
> **Answer:** $m_w = 146.6$ kg/h; $m_tot = 2.541$ kg/s

### ISD-N3

A 120 m carbon-steel steam main ($w = 28.3$ kg/m, $c_p = 0.49$ kJ/kg-C) warms from 28 C to saturated steam at 0.60 MPa abs ($T_{\text{sat}} = 158.83$ C, $h_{fg} = 2085.64$ kJ/kg) in 30 min.

> [!question]- Part 1. Find the warm-up condensate mass $m_{\text{wu}}$ (kg) and the required drip-trap capacity (kg/h) using safety factor $\text{SF} = 2$.
> **Hint**
>
> $m_{\text{wu}} = w L c_p (T_{\text{sat}} - T_{\text{init}})/h_{fg}$; multiply rate (kg/h) by SF
>
> **Work**
>
> $m_{\text{pipe}} = 3,396.0$ kg; $m_{\text{wu}} = 104.38$ kg; $\dot{m}_{\text{wu}} = 208.8$ kg/h; $\dot{m}_{\text{trap}} = 2(208.8) = 417.5$ kg/h
>
> **Answer:** $m_wu = 104.38$ kg; $m_trap = 417.5$ kg/h

### ISD-N4

A modulated heat exchanger has coil steam pressure $P_{\text{in}} = 135$ kPa abs and lifts hot condensate ($\rho = 960\ \text{kg/m}^3$) by 3 m into an atmospheric return header (101.325 kPa abs, friction neglected).

> [!question]- Part 1. Find the return back pressure $P_{\text{back}}$ (kPa abs) and the trap differential pressure $\Delta P_{\text{trap}}$ (kPa; negative means stall).
> **Hint**
>
> $P_{\text{back}} = 101.325 + \rho g h_{\text{lift}}/1000$; $\Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}}$
>
> **Work**
>
> $P_{\text{lift}} = 28.25$ kPa; $P_{\text{back}} = 129.58$ kPa abs; $\Delta P_{\text{trap}} = 135 - 129.58 = 5.42$ kPa
>
> **Answer:** $P_back = 129.58$ kPa abs; $dP_trap = 5.422$ kPa

### ISD-N5

High-pressure saturated condensate ($h_{f1} = 844.72$ kJ/kg) flows at 3600 kg/h into a flash vessel at 0.20 MPa abs ($h_{f2} = 504.68$ kJ/kg, $h_{fg2} = 2201.56$ kJ/kg, $v_{g2} = 0.88574\ \text{m}^3/\text{kg}$).

> [!question]- Part 1. Find the flash steam fraction $x_f$ (%), recoverable heat $\dot{Q}_f$ (kW), and minimum vessel diameter $D_v$ (mm) at $V_{\text{steam}} = 3.0$ m/s.
> **Hint**
>
> $x_f = (h_{f1} - h_{f2})/h_{fg2}$; $\dot{Q}_f = \dot{m}_f h_{fg2}$; $D_v = \sqrt{4\dot{m}_f v_{g2}/(\pi V)}$
>
> **Work**
>
> $x_f = 15.45\%$; $\dot{m}_f = 556.0$ kg/h; $\dot{Q}_f = 340.0$ kW; $D_v = 241.0$ mm
>
> **Answer:** $x_f = 15.45$ %; $Q_f = 340.0$ kW; $D_v = 241.0$ mm

### ISD-N6

A plant returns 4000 kg/h of condensate at 92 C instead of makeup water at 24 C ($c_w = 4.187$ kJ/kg-C). Boiler efficiency is 0.85 (decimal), fuel oil HHV is 42,500 kJ/kg, and the plant runs 6,000 h/yr.

> [!question]- Part 1. Find the heat saved $\dot{Q}_{\text{save}}$ (kW) and annual fuel oil saved (metric tons/yr).
> **Hint**
>
> $\dot{Q}_{\text{save}} = \dot{m}_c c_w (T_c - T_m)$; divide by $\eta\,\text{HHV}$ for fuel rate
>
> **Work**
>
> $\dot{Q}_{\text{save}} = 316.35$ kW; $\dot{m}_{\text{fuel}} = 31.53$ kg/h; Annual savings $= 189.2$ metric tons/yr
>
> **Answer:** $Q_save = 316.35$ kW; $Fuel saved = 189.2$ metric tons/yr


## Terms

> [!question]- ISD-T1. Steam trap
> An automatic valve that discharges condensate, air, and non-condensable gases from steam lines and equipment while holding back live steam.

> [!question]- ISD-T2. Water hammer (steam piping)
> A violent pressure surge caused either by high-speed steam driving a pooled condensate slug into a fitting (hydraulic shock) or by live steam bubbles collapsing inside subcooled water (thermal shock).

> [!question]- ISD-T3. Eccentric reducer (flat on bottom)
> A pipe diameter reducer aligned flat along the lower pipe wall on horizontal steam mains so condensate flows straight through without pooling behind a step.

> [!question]- ISD-T4. Steam distribution manifold (header)
> A large collecting pipe that receives steam from boilers, distributes it to branch mains, and provides an extra separating function to drop out moisture.

> [!question]- ISD-T5. Desuperheater (attemperator)
> A device that injects atomized clean water into superheated steam to lower its temperature toward saturation while increasing total steam mass flow.

> [!question]- ISD-T6. Coil stall
> Loss of positive differential pressure across a steam trap ($P_{\text{in}} \le P_{\text{back}}$) when a control valve throttles steam pressure down, causing condensate to back up inside the heat exchanger.

> [!question]- ISD-T7. Return trap vs. nonreturn trap
> A nonreturn trap discharges condensate to a lower-pressure return line or drain; a return trap uses live steam pressure to push condensate back to a higher-pressure receiver or boiler.

> [!question]- ISD-T8. Balanced-pressure thermostatic trap
> A thermostatic trap using a volatile-liquid capsule whose boiling curve tracks water's saturation curve, adjusting automatically to changing line pressures.

> [!question]- ISD-T9. Flash steam
> Saturated steam formed instantaneously when high-pressure saturated condensate expands into a lower-pressure space where its excess sensible enthalpy boils off part of the liquid.

> [!question]- ISD-T10. Steam-powered pumping trap
> A float-actuated mechanical pump that uses motive steam pressure to displace boiling condensate out through a check valve with zero cavitation and no electric motor.


## Theory check

> [!question]- ISD-Q1. Where should branch connections leave a horizontal steam main, and how should the main be pitched?
> Take branch lines off the top of the main (dry steam) and pitch the main downward at least 1:100 in the direction of steam flow.

> [!question]- ISD-Q2. Why must a Y-strainer on a horizontal steam line be installed on its side instead of with the screen pointing downward?
> Pointing the strainer pocket downward lets liquid condensate pool inside the strainer body, causing corrosion and water-hammer slugs.

> [!question]- ISD-Q3. What happens thermodynamically when dry saturated steam at 1.2 MPa abs is throttled across a PRV to 0.30 MPa abs?
> Enthalpy stays constant ($h_2 = h_1 > h_{g2}$), so the steam emerges superheated above the downstream saturation temperature.

> [!question]- ISD-Q4. What happens to a heating unit if its steam trap fails closed vs. fails open?
> Failing closed leaves the unit waterlogged and cold; failing open blows live steam into the return line, wasting fuel and raising return back pressure.

> [!question]- ISD-Q5. Why is a Float and Thermostatic (F&T) trap preferred over an inverted bucket trap on a heat exchanger that cannot tolerate waterlogging?
> An F&T trap drains condensate continuously at saturation temperature and has a dedicated automatic thermostatic air vent that purges air faster than an inverted bucket's tiny bleed hole.

> [!question]- ISD-Q6. Why does a thermodynamic disc trap malfunction on high condensate back pressure?
> When back pressure exceeds about 50 to 80% of absolute inlet pressure, flash-steam velocity under the disc drops too low to snap the disc shut.

> [!question]- ISD-Q7. Why must condensate return lines downstream of high-pressure steam traps be sized for two-phase flow rather than liquid water alone?
> Even 10 to 12% flash steam by mass occupies over 98% of the pipe volume because steam specific volume is hundreds of times larger than liquid water.

> [!question]- ISD-Q8. Why do electric centrifugal pumps cavitate when pumping 96 to 100 C condensate from a vented receiver?
> Water vapor pressure approaches atmospheric pressure near 100 C, eliminating the $(P_{\text{atm}} - P_{\text{vap}})/(\rho g)$ margin so local suction pressure falls below $P_{\text{vap}}$ unless the receiver is elevated.
