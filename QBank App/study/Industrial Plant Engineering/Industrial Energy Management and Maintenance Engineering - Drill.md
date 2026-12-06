---
type: drill-set
generated: drill_to_md
drill: ipe-energy-maintenance
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE 11.6 Industrial Energy Management and Maintenance Engineering"
companion: "[[Industrial Energy Management and Maintenance Engineering]]"
tags:
  - drill
---
# Industrial Energy Management and Maintenance Engineering - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Industrial Energy Management and Maintenance Engineering]].

## Formulas from memory

> [!question]- EMF1. Energy Use Intensity (EUI) and Specific Energy Consumption (SEC)
> $\text{EUI} = E_{\text{annual}}/A_{\text{floor}}$ (kWh/m²·yr); $\text{SEC} = E_{\text{annual}}/\text{Production}$ (GJ/tonne)

> [!question]- EMF2. Simple Payback Period (SPP) and kWh-to-GJ conversion
> $\text{SPP} = \text{CAPEX}/\text{Annual Net Savings}$ (yr); $1\ \text{kWh} = 3{,}600\ \text{kJ} = 0.0036\ \text{GJ}$

> [!question]- EMF3. Steam pipe warm-up condensate mass
> $m_{\text{cond}} = \dfrac{m_{\text{pipe}}\,c_p\,(T_{\text{sat}} - T_{\text{init}})}{h_{fg}}$, with $m_{\text{pipe}} = w\,L$

> [!question]- EMF4. Flash steam mass fraction from pressure drop P₁ to P₂
> $x = \dfrac{h_{f1} - h_{f2}}{h_{fg2}}$, using absolute pressures for saturation enthalpies

> [!question]- EMF5. Flash steam thermal power displaced relative to makeup water
> $\dot Q_{\text{flash}} = \dot m_f\,(h_{g2} - h_{\text{mu}})$, with $\dot m_f = x\,\dot m_c$

> [!question]- EMF6. Boiler continuous blowdown fraction from feedwater and drum TDS
> $\dfrac{\dot m_{bd}}{\dot m_{fw}} = \dfrac{C_{fw}}{C_{\text{max}}}$, and $\dfrac{\dot m_{bd}}{\dot m_s} = \dfrac{C_{fw}}{C_{\text{max}} - C_{fw}}$

> [!question]- EMF7. Waste heat recovery heat rate and counterflow LMTD
> $\dot Q = \varepsilon\,C_{\min}\,(T_{h,\text{in}} - T_{c,\text{in}}) = U\,A\,\Delta T_{\text{lm}}$, with $\Delta T_{\text{lm}} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$

> [!question]- EMF8. PdM inspection interval rule on the P-F curve
> $\Delta t_{\text{inspect}} \le \dfrac{1}{2}\,(\text{P-F interval})$

> [!question]- EMF9. Overall Equipment Effectiveness (OEE) and its three factors
> $\text{OEE} = A \times P \times Q = \dfrac{t_{\text{op}}}{\text{PPT}} \times \dfrac{t_{\text{ideal}}\,N_{\text{total}}}{t_{\text{op}}} \times \dfrac{N_{\text{good}}}{N_{\text{total}}}$

> [!question]- EMF10. MTBF, MTTR, failure rate, and Inherent Availability
> $\text{MTBF} = T_{\text{op}}/N_f$, $\text{MTTR} = T_{\text{rep}}/N_f$, $\lambda = 1/\text{MTBF}$, $A_i = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$


## Problems with fresh numbers

### EM1

A food-processing plant with 4500 m² floor area produces 18000 tonnes/yr. Annual consumption is 3200000 kWh of electricity at PHP 8.50/kWh and 420000 L of Bunker C oil (density 0.96 kg/L, HHV 41,800 kJ/kg) at PHP 48.00/L. A Level 2 retrofit costing PHP 4200000 cuts electricity by 12% and fuel by 8%.

> [!question]- Part 1. Find total annual energy consumption in GJ.
> **Hint**
>
> $E_{\text{tot}} = E_{\text{elec}}(0.0036) + m_{\text{fuel}}(\text{HHV})/10^6$
>
> **Work**
>
> $E_{\text{elec}} = 11,520.0$ GJ; $E_{\text{fuel}} = 16,853.76$ GJ; $E_{\text{tot}} = 28,373.8$ GJ
>
> **Answer:** $E_tot = 28,373.8$ GJ/yr

> [!question]- Part 2. Find the Energy Use Intensity (EUI) and Specific Energy Consumption (SEC).
> **Hint**
>
> Convert total GJ to $\text{kWh}_{\text{eq}}$ ($\div 0.0036$) then divide by area; SEC divides GJ by tonnes
>
> **Work**
>
> $\text{EUI} = 1,751.5$ kWh_eq/m²·yr; $\text{SEC} = 1.576$ GJ/tonne
>
> **Answer:** $EUI = 1,751.5$ kWh_eq/m²·yr; $SEC = 1.576$ GJ/tonne

> [!question]- Part 3. Find the simple payback period of the retrofit.
> **Hint**
>
> $\text{SPP} = \text{CAPEX} / \text{Annual Cost Savings}$
>
> **Work**
>
> $\text{Savings} = \text{PHP } 4,876,800/\text{yr}$; $\text{SPP} = 0.86$ yr
>
> **Answer:** $SPP = 0.8612$ yr

### EM2

A 120 m steel steam header of unit mass 28.3 kg/m and specific heat 0.6 kJ/kg·°C is warmed from 25 °C with dry saturated steam at 0.80 MPa abs ($T_{\text{sat}} = 170.41\ ^\circ\text{C}$, $h_{fg} = 2{,}047.28\ \text{kJ/kg}$) over 20 min.

> [!question]- Part 1. Find the total condensate formed during warm-up.
> **Hint**
>
> $m_{\text{cond}} = w\,L\,c_p\,(T_{\text{sat}} - T_0)/h_{fg}$
>
> **Work**
>
> $m_{\text{pipe}} = 3,396.0$ kg; $m_{\text{cond}} = 144.72$ kg
>
> **Answer:** $m_cond = 144.72$ kg

> [!question]- Part 2. Find the average warm-up condensation rate in kg/h.
> **Hint**
>
> $\dot m_{\text{wu}} = m_{\text{cond}}/(t_{\text{wu}}/60)$
>
> **Work**
>
> $\dot m_{\text{wu}} = 144.72 / (20/60) = 434.2$ kg/h
>
> **Answer:** $m_dot_wu = 434.2$ kg/h

### EM3

Saturated condensate at 2 kg/s and 1.0 MPa abs ($h_{f1} = 762.68$ kJ/kg) flashes into a vessel at 0.15 MPa abs ($h_{f2} = 467.08$ kJ/kg, $h_{g2} = 2{,}693.11$ kJ/kg, $h_{fg2} = 2{,}226.03$ kJ/kg). Makeup water is at 25 °C ($h_{\text{mu}} = 104.93$ kJ/kg). Boiler efficiency is 0.85 (ratio) burning oil of HHV 41000 kJ/kg for 8000 h/yr.

> [!question]- Part 1. Find the flash steam percentage and flash steam flow rate.
> **Hint**
>
> $x = (h_{f1} - h_{f2})/h_{fg2}$
>
> **Work**
>
> $x = 13.28\%$; $\dot m_f = 0.2656$ kg/s
>
> **Answer:** $x = 13.28$ %; $m_f = 0.2656$ kg/s

> [!question]- Part 2. Find the boiler heat displaced by flash steam and by returning the remaining condensate.
> **Hint**
>
> $\dot Q_{\text{flash}} = \dot m_f(h_{g2} - h_{\text{mu}})$; $\dot Q_{\text{cond}} = (\dot m_c - \dot m_f)(h_{f2} - h_{\text{mu}})$
>
> **Work**
>
> $\dot Q_{\text{flash}} = 687.4$ kW; $\dot Q_{\text{cond}} = 628.1$ kW
>
> **Answer:** $Q_flash = 687.4$ kW; $Q_cond = 628.1$ kW

> [!question]- Part 3. Find the annual fuel mass saved by flash steam recovery in tonnes/yr.
> **Hint**
>
> $\dot m_{\text{fuel}} = \dot Q_{\text{flash}}/(\eta_b\,\text{HHV})$
>
> **Work**
>
> $m_{\text{fuel,yr}} = 568.1$ tonnes/yr
>
> **Answer:** $fuel_saved = 568.1$ tonnes/yr

### EM4

Continuous blowdown of 0.4 kg/s leaves a 2.0 MPa abs boiler drum ($h_{f1} = 908.62$ kJ/kg) and flashes at 0.20 MPa abs ($h_{f2} = 504.68$ kJ/kg, $h_{g2} = 2{,}706.24$ kJ/kg, $h_{fg2} = 2{,}201.56$ kJ/kg). Remaining brine cools to 40 °C ($h_{\text{drain}} = 167.62$ kJ/kg) while preheating 3 kg/s of 25 °C makeup water ($h_{\text{mu}} = 104.93$ kJ/kg, $c_p = 4.184$ kJ/kg·K).

> [!question]- Part 1. Find the total blowdown heat recovered (flash + HX) in kW.
> **Hint**
>
> $\dot Q_{\text{rec}} = \dot m_f(h_{g2} - h_{\text{mu}}) + \dot m_{\text{brine}}(h_{f2} - h_{\text{drain}})$
>
> **Work**
>
> $\dot Q_{\text{flash}} = 190.91$ kW; $\dot Q_{\text{HX}} = 110.09$ kW; $\dot Q_{\text{rec}} = 301.00$ kW
>
> **Answer:** $Q_rec = 301.00$ kW

> [!question]- Part 2. Find the overall recovery percentage and the makeup water exit temperature.
> **Hint**
>
> $\eta_{\text{rec}} = \dot Q_{\text{rec}} / [\dot m_{bd}(h_{f1} - h_{\text{mu}})]$; $\Delta T_{\text{mu}} = \dot Q_{\text{HX}}/(\dot m_{\text{mu}} c_p)$
>
> **Work**
>
> $\eta_{\text{rec}} = 93.6\%$; $T_{\text{mu,out}} = 33.77$ °C
>
> **Answer:** $eta_rec = 93.63$ %; $T_mu_out = 33.77$ °C

### EM5

Flue gas at 6 kg/s ($c_{p,g} = 1.08$ kJ/kg·K, $T_{h,\text{in}} = 520$ °C) enters a counterflow recuperator ($\varepsilon = 0.6$) preheating 6.5 kg/s of air ($c_{p,a} = 1.01$ kJ/kg·K, $T_{c,\text{in}} = 35$ °C). Furnace input without preheat is 9500 kW.

> [!question]- Part 1. Find the heat recovery rate and gas outlet temperature.
> **Hint**
>
> $\dot Q = \varepsilon\,C_{\min}(T_{h,\text{in}} - T_{c,\text{in}})$; $T_{h,\text{out}} = T_{h,\text{in}} - \dot Q/C_g$
>
> **Work**
>
> $\dot Q = 1,885.7$ kW; $T_{h,\text{out}} = 229.00$ °C
>
> **Answer:** $Q = 1,885.7$ kW; $T_h_out = 229.00$ °C

> [!question]- Part 2. Find the required UA and the percentage furnace fuel saving.
> **Hint**
>
> $UA = \dot Q / \Delta T_{\text{lm}}$; $\%\text{ saving} = \dot Q / \dot Q_{\text{furn}}$
>
> **Work**
>
> $\text{LMTD} = 195.88$ °C; $UA = 9.63$ kW/K; fuel saving $= 19.8\%$
>
> **Answer:** $UA = 9.627$ kW/K; $fuel_saving = 19.85$ %

### EM6

An automated line runs a 480 min shift including 30 min of scheduled maintenance. Unplanned breakdowns take 28 min and setup takes 17 min. Ideal cycle time is 0.40 min/unit. Total output is 800 units with 54 total rejects. Separately, a monthly maintenance record reports 720 h operating time, 14 failures, and 35 h total corrective repair time.

> [!question]- Part 1. Find Availability, Performance, Quality, and OEE (%).
> **Hint**
>
> $\text{PPT} = 480 - \text{planned stop}$; $P = 0.40\,N_{\text{total}}/t_{\text{op}}$; $Q = N_{\text{good}}/N_{\text{total}}$
>
> **Work**
>
> $A = 90.00\%$, $P = 79.01\%$, $Q = 93.25\%$, $\text{OEE} = 66.31\%$
>
> **Answer:** $A = 90.00$ %; $P = 79.01$ %; $Q = 93.25$ %; $OEE = 66.31$ %

> [!question]- Part 2. Find MTBF, MTTR, and inherent availability $A_i$ (%).
> **Hint**
>
> $\text{MTBF} = T_{\text{op}}/N_f$; $\text{MTTR} = T_{\text{rep}}/N_f$; $A_i = \text{MTBF}/(\text{MTBF}+\text{MTTR})$
>
> **Work**
>
> $\text{MTBF} = 51.43$ h; $\text{MTTR} = 2.50$ h; $A_i = 95.36\%$
>
> **Answer:** $MTBF = 51.43$ h; $MTTR = 2.500$ h; $A_i = 95.36$ %


## Terms

> [!question]- EMT1. Energy audit
> Systematic inspection, survey, and engineering analysis of facility energy flows to quantify losses and recommend cost-effective ECMs.

> [!question]- EMT2. Significant Energy Use (SEU), EnB, and EnPI in ISO 50001
> SEU: equipment/process with high energy share and saving potential; EnB: normalized reference period; EnPI: measurable energy performance metric.

> [!question]- EMT3. Flash steam
> Low-pressure vapor formed instantaneously when high-pressure saturated liquid condensate or blowdown drops isenthalpically to a lower pressure.

> [!question]- EMT4. Continuous vs. bottom boiler blowdown
> Continuous blowdown skims upper drum water steadily to control TDS and enable heat recovery; bottom blowdown intermittently flushes mud-drum sludge.

> [!question]- EMT5. Recuperator vs. regenerator
> Recuperators transfer heat continuously through a stationary separating wall; regenerators store heat cyclically in a rotating or alternating porous matrix.

> [!question]- EMT6. Heat pipe
> Passive sealed two-phase tube with an internal wick: fluid vaporizes at the hot evaporator, condenses at the cold end, and returns via capillary action.

> [!question]- EMT7. Economizer
> Finned-tube gas-to-liquid heat exchanger in a boiler uptake that uses waste flue gas to preheat pressurized boiler feedwater.

> [!question]- EMT8. P-F interval
> Time elapsed between Point P (onset of a detectable potential failure) and Point F (functional failure).

> [!question]- EMT9. Reliability-Centered Maintenance (RCM)
> Structured process answering seven questions about functions, failure modes, and consequences to select the right proactive or default maintenance task.

> [!question]- EMT10. Total Productive Maintenance (TPM) and autonomous maintenance
> Plant-wide system targeting zero breakdowns, defects, and accidents; autonomous maintenance engages operators in daily cleaning, lubrication, and inspection.


## Theory check

> [!question]- EMQ1. How do ASHRAE Level 1, Level 2, and Level 3 energy audits differ?
> Level 1 is a walk-through and bill benchmark (±20–30%); Level 2 adds end-use survey and payback calculations (±10–15%); Level 3 adds extended logging and calibrated modeling (±5%) for major capital or ESCO financing.

> [!question]- EMQ2. What are the statutory RA 11285 Designated Establishment thresholds and required officers?
> Type 1 (500,000 to 4,000,000 kWh/yr) requires a Certified Energy Conservation Officer (CECO); Type 2 (> 4,000,000 kWh/yr) requires a Certified Energy Manager (CEM) and an EnMS.

> [!question]- EMQ3. What happens in a plant if a steam trap fails open vs. fails closed?
> Failed open wastes live steam into the return line; failed closed causes condensate waterlogging, lost heat-transfer capacity, and water hammer.

> [!question]- EMQ4. Why must flue gas outlet temperature stay above about 135–160 °C in an oil- or coal-fired economizer?
> Cooling below the sulfuric acid dew point condenses H₂SO₄ on tube metal and produces rapid cold-end corrosion.

> [!question]- EMQ5. What fault types do vibration analysis, IR thermography, ultrasound, and oil analysis detect best?
> Vibration catches unbalance (1×) and misalignment (2×); IR catches loose electrical joints and failed traps; ultrasound catches early bearing micro-spalling and compressed-air leaks; oil analysis catches wear metals and contamination.

> [!question]- EMQ6. What task does RCM assign to hidden protective failures such as standby relief valves?
> Scheduled failure-finding (functional) tests, because hidden failures give no warning during normal operation.

> [!question]- EMQ7. List the Six Big Losses of TPM by OEE category.
> Availability: breakdowns, setup/adjustments. Performance: minor stops/idling, reduced speed. Quality: startup rejects, process defects/rework.

> [!question]- EMQ8. How does Inherent Availability differ from Operational Availability and OEE Availability?
> Inherent A_i uses corrective repair time only (MTBF/(MTBF+MTTR)); Operational A_o includes PM and logistics delays; OEE A divides operating time by Planned Production Time (excluding planned stops).
