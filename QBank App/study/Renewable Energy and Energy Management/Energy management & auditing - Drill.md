---
type: drill-set
generated: drill_to_md
drill: re-energy-management-and-auditing
area: Power and Industrial Plant Engineering (PIPE)
subject: Renewable Energy and Energy Management
semester: 3rd Year - 2nd Semester
topic: "Energy management & auditing"
companion: "[[Energy management & auditing - Reviewer]]"
tags:
  - drill
---
# Energy management & auditing - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Energy management & auditing - Reviewer]].

## Formulas from memory

> [!question]- EMA1F1. Site electricity-to-GJ conversion and fuel-to-$\text{kWh}_{\text{eq}}$ conversion formula
> $$1\ \text{kWh} = 3{,}600\ \text{kJ} = 3.6\ \text{MJ} = 0.0036\ \text{GJ}$$ and $$E_{\text{fuel}}\ (\text{kWh}_{\text{eq}}) = \frac{m_{\text{fuel}} \cdot \text{HHV}}{3{,}600\ \text{kJ/kWh}}$$ with $m_{\text{fuel}} = V\rho$ in $\text{kg}$ and $\text{HHV}$ in $\text{kJ/kg}$.

> [!question]- EMA1F2. Energy Use Intensity (EUI) and Specific Energy Consumption (SEC)
> $$\text{EUI} = \frac{E_{\text{annual}}}{A_{\text{floor}}}, \qquad \text{SEC} = \frac{E_{\text{annual}}}{M_{\text{production}}}$$ with EUI in $\text{kWh}_{\text{eq}}/(\text{m}^2\cdot\text{yr})$ or $\text{GJ}/(\text{m}^2\cdot\text{yr})$ and SEC in $\text{GJ/tonne}$ or $\text{kWh/unit}$.

> [!question]- EMA1F3. Simple Payback Period (SPP), uniform-savings Net Present Value (NPV), and Savings-to-Investment Ratio (SIR)
> $$\text{SPP} = \frac{C_0}{S_{\text{annual}}}, \qquad \text{NPV} = S_{\text{annual}}\left[\frac{1 - (1+i)^{-n}}{i}\right] - C_0, \qquad \text{SIR} = \frac{\text{PV}(\text{Savings})}{C_0}$$ where an ECM is economically attractive when $\text{NPV} > 0$ and $\text{SIR} > 1$.

> [!question]- EMA1F4. Overall Thermal Transfer Value (OTTV) for an air-conditioned building exterior wall
> $$\text{OTTV} = (1 - \text{WWR})\,U_w\,\text{TD}_{\text{eq}} + \text{WWR}\,U_f\,\Delta T + \text{WWR}\,(\text{SF})(\text{SC})$$ in $\text{W/m}^2$, where $\text{SC} = \text{SHGC}/0.87$.

> [!question]- EMA1F5. Lighting Power Density (LPD) and total electrical power saved including tropical HVAC cooling interaction
> $$\text{LPD} = \frac{\sum P_{\text{luminaires}}}{A_{\text{floor}}}\ (\text{W/m}^2), \qquad \Delta P_{\text{total}} = \Delta P_{\text{light}}\left(1 + \frac{f_c}{\text{COP}_{\text{system}}}\right)$$ where $f_c \approx 0.8$ to $1.0$ is the fraction of lamp heat entering the cooled space.

> [!question]- EMA1F6. Chiller efficiency conversions (COP, EER, kW/TR) and AHRI 550/590 IPLV for both COP/EER and kW/TR
> $$\text{EER} = 3.41214\,\text{COP}, \qquad \frac{\text{kW}}{\text{TR}} = \frac{3.51685}{\text{COP}} = \frac{12}{\text{EER}}$$ $$\text{IPLV}_{\text{COP/EER}} = 0.01A + 0.42B + 0.45C + 0.12D, \qquad \text{IPLV}_{\text{kW/TR}} = \frac{1}{\frac{0.01}{A} + \frac{0.42}{B} + \frac{0.45}{C} + \frac{0.12}{D}}$$ at $100\%$ ($A$), $75\%$ ($B$), $50\%$ ($C$), and $25\%$ ($D$) load.

> [!question]- EMA1F7. Motor electrical input power and demand reduction when replacing an existing motor with a higher-efficiency motor
> $$P_{\text{in}} = \frac{L_f P_{\text{rated}}}{\eta_m}, \qquad \Delta P = L_f P_{\text{rated}}\left(\frac{1}{\eta_{\text{old}}} - \frac{1}{\eta_{\text{new}}}\right)$$ in $\text{kW}$, where $L_f$ is the fractional load factor.

> [!question]- EMA1F8. Centrifugal pump/fan affinity laws and pure-friction VFD electrical input power
> $$\frac{Q_2}{Q_1} = \frac{N_2}{N_1}, \quad \frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2, \quad \frac{P_2}{P_1} = \left(\frac{N_2}{N_1}\right)^3, \qquad P_{\text{in, VFD}} = \frac{P_{\text{design}}}{\eta_{\text{VFD}}}\left(\frac{Q}{Q_{\text{design}}}\right)^3$$ (valid for purely frictional systems with zero static head).

> [!question]- EMA1F9. Shunt capacitor bank kVAR sizing ($Q_c$), apparent power reduction ($\Delta S$), and feeder $I^2R$ line-loss reduction
> $$Q_c = P(\tan\theta_1 - \tan\theta_2), \qquad \Delta S = P\left(\frac{1}{\text{PF}_1} - \frac{1}{\text{PF}_2}\right), \qquad \frac{\Delta P_{\text{loss}}}{P_{\text{loss},1}} = 1 - \left(\frac{\text{PF}_1}{\text{PF}_2}\right)^2$$ where $\theta = \arccos(\text{PF})$ and $P$ is constant active power in $\text{kW}$.

> [!question]- EMA1F10. Choked compressed air orifice leak mass flow rate and compressor intake air cooling fractional power reduction
> $$\dot{m}_{\text{leak}} = C_d A P_{\text{abs}}\sqrt{\frac{k}{RT}}\left(\frac{2}{k+1}\right)^{\frac{k+1}{2(k-1)}}, \qquad \frac{\Delta P}{P_1} = \frac{T_{1,\text{old}} - T_{1,\text{new}}}{T_{1,\text{old}}}$$ with $P_{\text{abs}}$ in $\text{Pa}$ and $T$ in $\text{K}$.

> [!question]- EMA1F11. Flash steam mass fraction ($x_f$) from high-pressure condensate and boiler fuel power saved
> $$x_f = \frac{h_{f1} - h_{f2}}{h_{fg2}}, \qquad \dot{Q}_{\text{fuel, saved}} = \frac{\dot{m}_f(h_{g2} - h_{\text{mu}})}{\eta_{\text{boiler}}}$$ where $\dot{m}_f = x_f \dot{m}_c$ and enthalpies are read at absolute pressures.

> [!question]- EMA1F12. CHP Energy Utilization Factor (EUF), Power-to-Heat Ratio (PHR), and Fuel Energy Saving Ratio (FESR / PES)
> $$\text{EUF} = \frac{\dot{W}_e + \dot{Q}_u}{\dot{Q}_f} = \eta_e + \eta_q, \qquad \text{PHR} = \frac{\dot{W}_e}{\dot{Q}_u} = \frac{\eta_e}{\eta_q}, \qquad \text{FESR} = 1 - \frac{1}{\frac{\eta_e}{\eta_{e,\text{ref}}} + \frac{\eta_q}{\eta_{q,\text{ref}}}}$$


## Problems with fresh numbers

### EMA1P1

A food-processing plant with 6000 $\text{m}^2$ gross floor area produces 28000 tonnes/yr. Annual utility records show 2600 MWh of electricity at PHP 8.50/kWh and 220 kL of diesel fuel ($\rho = 0.85\ \text{kg/L}$, $\text{HHV} = 45{,}500\ \text{kJ/kg}$) at PHP 62/L. A Level 2 audit proposes a PHP 3.0 million ECM package that cuts electricity by 8% and diesel by 8% over a 6-year life at a 10% discount rate.

> [!question]- Part 1. Find the total annual site energy in GJ/yr and the facility Specific Energy Consumption (SEC) in GJ/tonne.
> **Hint**
>
> $E_{\text{elec}} = E_{\text{kWh}}(0.0036)$, $E_{\text{fuel}} = V\rho(\text{HHV})/10^6$, and $\text{SEC} = E_{\text{tot}}/M_{\text{prod}}$.
>
> **Work**
>
> $E_{\text{elec}} = (2600000)(0.0036) = 9,360.00\ \text{GJ}$; $m_{\text{diesel}} = (220\times 10^3)(0.85) = 187,000\ \text{kg}$; $E_{\text{fuel}} = (187,000)(45{,}500)/10^6 = 8,508.50\ \text{GJ}$; $E_{\text{tot}} = 17,868.50\ \text{GJ/yr}$; $\text{SEC} = 17,868.50/28000 = 0.6382\ \text{GJ/tonne}$.
>
> **Answer:** $E_tot = 17,868.5$ GJ/yr; $SEC = 0.6382$ GJ/tonne

> [!question]- Part 2. Find the Energy Use Intensity (EUI) in $\text{kWh}_{\text{eq}}/(\text{m}^2\cdot\text{yr})$.
> **Hint**
>
> Convert total GJ to $\text{kWh}_{\text{eq}}$ by dividing by $0.0036$, then divide by floor area.
>
> **Work**
>
> $E_{\text{tot, kWh-eq}} = 17,868.50 / 0.0036 = 4,963,472\ \text{kWh}_{\text{eq}}/\text{yr}$; $\text{EUI} = 4,963,472 / 6000 = 827.25\ \text{kWh}_{\text{eq}}/(\text{m}^2\cdot\text{yr})$.
>
> **Answer:** $EUI = 827.2$ kWh_eq/(m^2*yr)

> [!question]- Part 3. Find the Simple Payback Period (SPP) in years and the Savings-to-Investment Ratio (SIR).
> **Hint**
>
> $\text{SPP} = C_0/S_{\text{annual}}$ and $\text{SIR} = S_{\text{annual}}[(1-(1+i)^{-n})/i]/C_0$.
>
> **Work**
>
> $S_{\text{annual}} = \text{PHP } 2,859,200/\text{yr}$; $\text{SPP} = 3,000,000/2,859,200 = 1.049\ \text{yr}$; $(P/A, 10\%, 6) = 4.3553$; $\text{SIR} = (2,859,200)(4.3553)/3,000,000 = 4.151$.
>
> **Answer:** $SPP = 1.049$ yr; $SIR = 4.151$

### EMA1P2

Inside a 1500 $\text{m}^2$ air-conditioned office floor operating 4000 h/yr, 300 fluorescent luminaires (64 W each including ballast) are replaced with 24 W LED luminaires. The air-conditioning plant operates at $\text{COP} = 3.75$ ($f_c = 1.0$) and electricity costs PHP 11.00/kWh.

> [!question]- Part 1. Find the new Lighting Power Density (LPD) in $\text{W/m}^2$ (PSVARE office limit is $10.8\ \text{W/m}^2$).
> **Hint**
>
> $\text{LPD}_{\text{new}} = N P_{\text{new}} / A_{\text{floor}}$.
>
> **Work**
>
> $\text{LPD}_{\text{new}} = (300)(24\ \text{W}) / 1500\ \text{m}^2 = 4.80\ \text{W/m}^2$.
>
> **Answer:** $LPD_new = 4.800$ W/m^2

> [!question]- Part 2. Find the total annual electricity saved (lighting plus interactive HVAC cooling) in kWh/yr and the annual cost savings in PHP/yr.
> **Hint**
>
> $\Delta E_{\text{tot}} = \Delta E_{\text{light}}(1 + 1/\text{COP})$.
>
> **Work**
>
> $\Delta E_{\text{light}} = (19.20 - 7.20)(4000) = 48,000.0\ \text{kWh/yr}$; $\Delta E_{\text{HVAC}} = 48,000.0/3.75 = 12,800.0\ \text{kWh/yr}$; $\Delta E_{\text{tot}} = 60,800.0\ \text{kWh/yr}$; $S = (60,800.0)(11.00) = \text{PHP } 668,800/\text{yr}$.
>
> **Answer:** $dE_tot = 60,800$ kWh/yr; $Savings = 668,800$ PHP/yr

### EMA1P3

A 400 TR constant-speed water-cooled chiller delivering 2800 equivalent full-load hours per year has part-load inputs of 0.72, 0.78, 0.82, and 0.96 kW/TR at 100%, 75%, 50%, and 25% load, respectively. A proposed VSD centrifugal chiller costing PHP 7.5 million has part-load inputs of 0.60, 0.54, 0.40, and 0.54 kW/TR at the same load points. Electricity costs PHP 11.00/kWh.

> [!question]- Part 1. Compute the AHRI 550/590 IPLV (in kW/TR) for both the existing and proposed chillers.
> **Hint**
>
> Use the harmonic weighted mean: $\text{IPLV}_{\text{kW/TR}} = 1/(0.01/A + 0.42/B + 0.45/C + 0.12/D)$.
>
> **Work**
>
> $\text{IPLV}_{\text{old}} = (0.01/0.72 + 0.42/0.78 + 0.45/0.82 + 0.12/0.96)^{-1} = 0.8156\ \text{kW/TR}$; $\text{IPLV}_{\text{new}} = (0.01/0.60 + 0.42/0.54 + 0.45/0.40 + 0.12/0.54)^{-1} = 0.4669\ \text{kW/TR}$ ($\text{COP}_{\text{new}} = 7.53$).
>
> **Answer:** $IPLV_old = 0.8156$ kW/TR; $IPLV_new = 0.4669$ kW/TR

> [!question]- Part 2. Find the annual electricity savings in kWh/yr and the Simple Payback Period in years.
> **Hint**
>
> $\Delta E = (\text{TR} \cdot \text{EFLH})(\text{IPLV}_{\text{old}} - \text{IPLV}_{\text{new}})$ and $\text{SPP} = C_0 / (\Delta E \cdot \text{rate})$.
>
> **Work**
>
> $\text{Cooling} = 1,120,000\ \text{TR}\cdot\text{h/yr}$; $\Delta E = (1,120,000)(0.8156 - 0.4669) = 390,485\ \text{kWh/yr}$; $S = \text{PHP } 4,295,338/\text{yr}$; $\text{SPP} = 7.5\times 10^6 / 4,295,338 = 1.75\ \text{yr}$.
>
> **Answer:** $dE = 390,485$ kWh/yr; $SPP = 1.746$ yr

### EMA1P4

A 75 kW (shaft-rated) IE1 induction motor drives a continuous process pump at 0.70 load factor for 6000 h/yr with an efficiency of 90.5%. Replacing it upon burnout with an IE3 motor ($\eta = 95.5\%$ at the same load) carries an incremental cost of PHP 210000. Electricity costs PHP 9.00/kWh.

> [!question]- Part 1. Find the electrical power saved in kW and the annual energy saved in kWh/yr.
> **Hint**
>
> $P_{\text{shaft}} = L_f P_{\text{rated}}$ and $\Delta P = P_{\text{shaft}}(1/\eta_{\text{old}} - 1/\eta_{\text{new}})$.
>
> **Work**
>
> $P_{\text{shaft}} = (0.70)(75) = 52.50\ \text{kW}$; $\Delta P = 52.50(1/90.5\% - 1/95.5\%) = 3.037\ \text{kW}$; $\Delta E = (3.037)(6000) = 18,223.4\ \text{kWh/yr}$.
>
> **Answer:** $dP = 3.037$ kW; $dE = 18,223$ kWh/yr

> [!question]- Part 2. Find the annual cost savings in PHP/yr and the Simple Payback Period on the incremental cost in years.
> **Hint**
>
> $S_{\text{annual}} = \Delta E \cdot \text{rate}$ and $\text{SPP} = C_{\text{inc}} / S_{\text{annual}}$.
>
> **Work**
>
> $S_{\text{annual}} = (18,223.4)(9.00) = \text{PHP } 164,010/\text{yr}$; $\text{SPP} = 210000 / 164,010 = 1.280\ \text{yr}$.
>
> **Answer:** $Savings = 164,010$ PHP/yr; $SPP = 1.280$ yr

### EMA1P5

A 50 kW (full-flow input) centrifugal HVAC supply fan operates 7000 h/yr in a purely friction-dominated duct system: 1,400 h at 100% flow, 3,500 h at 75% flow, and 2,100 h at 50% flow. Under the existing outlet damper, input power fractions are 100%, 88%, and 74% at those flows. A PHP 540000 VFD retrofit ($\eta_{\text{VFD}} = 0.98$) is proposed at PHP 10.00/kWh.

> [!question]- Part 1. Find the annual energy consumption with the damper and with the VFD, both in kWh/yr.
> **Hint**
>
> For pure friction, $P_{\text{VFD}} = (P_{\text{design}}/\eta_{\text{VFD}})(Q/Q_{\text{design}})^3$ at each bin.
>
> **Work**
>
> $E_{\text{damper}} = 50[1.00(1,400) + 0.88(3,500) + 0.74(2,100)] = 301,700\ \text{kWh/yr}$; $E_{\text{VFD}} = (50/0.98)[1.00^3(1,400) + 0.75^3(3,500) + 0.50^3(2,100)] = 160,156\ \text{kWh/yr}$.
>
> **Answer:** $E_damper = 301,700$ kWh/yr; $E_VFD = 160,156$ kWh/yr

> [!question]- Part 2. Find the percentage energy reduction and the Simple Payback Period in years.
> **Hint**
>
> $\%\ \text{Red} = 100(E_{\text{damper}} - E_{\text{VFD}})/E_{\text{damper}}$ and $\text{SPP} = C_0 / (\Delta E \cdot \text{rate})$.
>
> **Work**
>
> $\Delta E = 141,544\ \text{kWh/yr}$ ($46.92\%$ reduction); $S = \text{PHP } 1,415,438/\text{yr}$; $\text{SPP} = 540000/1,415,438 = 0.382\ \text{yr}$.
>
> **Answer:** $Reduction = 46.92$ %; $SPP = 0.3815$ yr

### EMA1P6

A manufacturing plant has a peak active load of 550 kW at 0.76 lagging power factor. Its utility bills peak demand on apparent power at PHP 380/(kVA·month). Management installs an automatic capacitor bank costing PHP 2200/kVAR to raise the power factor to 0.98 lagging.

> [!question]- Part 1. Find the required capacitor bank rating $Q_c$ in kVAR and the apparent power reduction $\Delta S$ in kVA.
> **Hint**
>
> $Q_c = P(\tan(\arccos\text{PF}_1) - \tan(\arccos\text{PF}_2))$ and $\Delta S = P(1/\text{PF}_1 - 1/\text{PF}_2)$.
>
> **Work**
>
> $Q_c = 550[\tan(\arccos 0.76) - \tan(\arccos 0.98)] = 358.66\ \text{kVAR}$; $\Delta S = 723.68 - 561.22 = 162.46\ \text{kVA}$.
>
> **Answer:** $Q_c = 358.7$ kVAR; $dS = 162.5$ kVA

> [!question]- Part 2. Find the percentage reduction in plant feeder $I^2R$ line losses and the Simple Payback Period in years (from demand savings).
> **Hint**
>
> $\%\ \text{Loss Red} = 100[1 - (\text{PF}_1/\text{PF}_2)^2]$ and $\text{SPP} = (Q_c \cdot c_{\text{cap}})/(12\,\Delta S \cdot c_{\text{dem}})$.
>
> **Work**
>
> $\%\ \text{Loss Red} = 100[1 - (0.76/0.98)^2] = 39.86\%$; $S_{\text{annual}} = \text{PHP } 740,816/\text{yr}$; $C_0 = \text{PHP } 789,045$; $\text{SPP} = 1.065\ \text{yr}$.
>
> **Answer:** $Loss red. = 39.86$ %; $SPP = 1.065$ yr

### EMA1P7

An ultrasonic audit of a factory air header at 800 kPa gauge ($P_{\text{atm}} = 101.325\ \text{kPa}$, ambient $T = 25\ ^\circ\text{C}$) finds 14 sharp-edged leaks ($C_d = 0.65$) with an average diameter of 3.5 mm. The compressor has a specific power of 5.8 $\text{kW}/(\text{m}^3/\text{min})$ FAD, runs 7000 h/yr at PHP 9.00/kWh, and averages 110 kW while drawing 44 $^\circ\text{C}$ indoor air. Ducting the intake to shaded outdoor air lowers inlet temperature to 26 $^\circ\text{C}$.

> [!question]- Part 1. Find the total leak flow rate in $\text{m}^3/\text{min}$ FAD and the wasted electrical power in kW ($k = 1.4$, $R = 287.05\ \text{J}/(\text{kg}\cdot\text{K})$).
> **Hint**
>
> Use choked orifice mass flow with $P_{\text{abs}}$ in Pa, convert to FAD using $\rho_{\text{amb}} = P_{\text{atm}}/(RT)$, and multiply by $N_{\text{leaks}}$ and specific power.
>
> **Work**
>
> $P_{\text{abs}} = 901,325\ \text{Pa}$; $\dot{m}_1 = 0.01319\ \text{kg/s}$; $\rho_{\text{amb}} = 1.1839\ \text{kg/m}^3$; $\dot{V}_{\text{FAD, tot}} = 9.36\ \text{m}^3/\text{min}$; $P_{\text{leak}} = (9.36)(5.8) = 54.29\ \text{kW}$ (annual leak cost PHP 3,420,333/yr).
>
> **Answer:** $V_FAD = 9.361$ m^3/min; $P_leak = 54.29$ kW

> [!question]- Part 2. Find the percentage compressor power reduction and kW saved from intake air cooling.
> **Hint**
>
> Convert both intake temperatures to kelvin: $\%\ \text{Saved} = 100(T_{\text{old}} - T_{\text{new}})/T_{\text{old}}$.
>
> **Work**
>
> $T_{\text{old}} = 317.15\ \text{K}$, $T_{\text{new}} = 299.15\ \text{K}$; $\%\ \text{Saved} = 100(317.15 - 299.15)/317.15 = 5.68\%$; $\Delta P_{\text{cool}} = (5.68\%)(110) = 6.24\ \text{kW}$.
>
> **Answer:** $Saved % = 5.676$ %; $dP_cool = 6.243$ kW

### EMA1P8

A gas-turbine topping CHP plant burns natural gas at 14.00 MW (LHV basis) to produce 4.20 MW of net electricity and 6.16 MW of process steam via an HRSG for 7500 h/yr. Separate generation uses a reference grid power plant at $\eta_{e,\text{ref}} = 0.40$ and an on-site boiler at $\eta_{q,\text{ref}} = 0.85$.

> [!question]- Part 1. Find the Energy Utilization Factor (EUF) in % and the Power-to-Heat Ratio (PHR).
> **Hint**
>
> $\text{EUF} = (\dot{W}_e + \dot{Q}_u)/\dot{Q}_f$ and $\text{PHR} = \dot{W}_e / \dot{Q}_u$.
>
> **Work**
>
> $\eta_e = 30\%$, $\eta_q = 44\%$; $\text{EUF} = 74.0\%$; $\text{PHR} = 4.20/6.16 = 0.682$.
>
> **Answer:** $EUF = 74.00$ %; $PHR = 0.6818$

> [!question]- Part 2. Find the Fuel Energy Saving Ratio (FESR) in % and the annual primary fuel energy saved in $\text{MWh}_{\text{th}}/\text{yr}$.
> **Hint**
>
> $\dot{Q}_{f,\text{SHP}} = \dot{W}_e/\eta_{e,\text{ref}} + \dot{Q}_u/\eta_{q,\text{ref}}$, $\text{FESR} = (\dot{Q}_{f,\text{SHP}} - \dot{Q}_f)/\dot{Q}_{f,\text{SHP}}$, and $E_{\text{saved}} = (\dot{Q}_{f,\text{SHP}} - \dot{Q}_f) t$.
>
> **Work**
>
> $\dot{Q}_{f,\text{SHP}} = 4.20/0.40 + 6.16/0.85 = 17.747\ \text{MW}$; $\text{FESR} = 100(17.747 - 14.00)/17.747 = 21.11\%$; $E_{\text{saved}} = (17.747 - 14.00)(7500) = 28,103\ \text{MWh}_{\text{th}}/\text{yr}$.
>
> **Answer:** $FESR = 21.11$ %; $E_saved = 28,103$ MWh_th/yr


## Terms

> [!question]- EMA1T1. ASHRAE Standard 211 Energy Audit Levels 1, 2, and 3
> Level 1 is a walk-through preliminary audit ($\pm 20\%$ to $30\%$) for low-cost fixes; Level 2 is an energy survey and engineering analysis ($\pm 10\%$ to $15\%$) with spot metering and SPP/LCC; Level 3 is an Investment-Grade Audit ($\pm 5\%$) with sub-metering, calibrated simulation, and bankable bids for ESCO contracts.

> [!question]- EMA1T2. Designated Establishment (DE) under RA 11285 and DOE DC2023-12-0037
> A facility whose total annual site energy (electricity plus fuel in $\text{kWh}_{\text{eq}}$) exceeds DOE thresholds. Original 2019 RA 11285 bands: Type 1 ($500{,}000$ to $4{,}000{,}000\ \text{kWh/yr}$, CECO) and Type 2 ($>4{,}000{,}000$, CEM). 2024 DOE DC2023-12-0037 industrial bands: Type 1 ($50{,}001$ to $1{,}000{,}000$, CECO), Type 2 ($1{,}000{,}001$ to $8{,}000{,}000$, CEM), Type 3 ($>8{,}000{,}000$, CEM + CECO).

> [!question]- EMA1T3. ISO 50001:2018 PDCA elements: SEU, EnB, and EnPI
> An ISO 50001 Energy Management System uses Plan-Do-Check-Act to identify Significant Energy Uses (SEUs), set a quantitative Energy Baseline (EnB), and track measurable Energy Performance Indicators (EnPIs) for continual improvement.

> [!question]- EMA1T4. CUSUM (Cumulative Sum of Differences) chart
> A running plot of $\sum (E_{\text{actual},k} - E_{\text{baseline},k})$ over time: a flat slope matches baseline, an upward slope signals drift or excess consumption, and a sustained downward slope confirms verified ECM savings.

> [!question]- EMA1T5. Site energy vs. source (primary) energy
> Site energy is metered directly at the facility boundary ($1\ \text{kWh}_e = 3.6\ \text{MJ}$), whereas source energy includes upstream power-plant generation and grid transmission losses (roughly $2.5$ to $3.0\ \text{MJ}_{\text{fuel}}/\text{MJ}_e$).

> [!question]- EMA1T6. IPMVP Measurement and Verification Options A, B, C, and D
> Option A measures key retrofit parameters and stipulates others (e.g., lighting wattage); Option B meters all retrofit parameters continuously (e.g., VFD); Option C uses whole-facility utility meter regression; Option D uses calibrated building/process simulation.

> [!question]- EMA1T7. Overall Thermal Transfer Value (OTTV) and Roof Thermal Transfer Value (RTTV)
> Area-weighted average rate of thermal heat gain ($\text{W/m}^2$) entering an air-conditioned building through its exterior walls (OTTV) or roof and skylights (RTTV), combining opaque conduction, glazing conduction, and solar radiation.

> [!question]- EMA1T8. IEC 60034-30-1 motor efficiency classes (IE1 to IE4)
> Standardized AC induction motor tiers: IE1 (Standard, $\approx 90\%$ to $92\%$ at $75\ \text{kW}$), IE2 (High, $93\%$ to $94\%$), IE3 (Premium, $94.5\%$ to $95.5\%$, standard for new installs), and IE4 (Super Premium, $95.5\%$ to $96.5\%$ for 24/7 duty).

> [!question]- EMA1T9. Peak shaving vs. Time-of-Use (TOU) load shifting
> Peak shaving reduces the 15- or 30-minute monthly peak demand $P_{\text{peak}}$ (via staggered starts, standby generators, or storage) without changing total kWh, while TOU load shifting moves flexible loads into lower-rate off-peak hours.

> [!question]- EMA1T10. Topping cycle CHP, bottoming cycle CHP, and trigeneration (CCHP)
> A topping cycle generates electricity first and recovers exhaust heat for process use; a bottoming cycle supplies high-temperature process heat first and generates electricity from waste exhaust; trigeneration (CCHP) adds an absorption chiller to produce cooling from recovered heat.


## Theory check

> [!question]- EMA1C1. What are the mandatory annual reporting deadline, periodic audit interval, and personnel notice window for a Designated Establishment under RA 11285?
> Submit AEUR and AEECR to the DOE on or before April 15 every year, complete a validated CEA/ESCO energy audit once every 3 years, and notify the DOE within 10 working days of appointing or separating a CECO or CEM.

> [!question]- EMA1C2. Why must AHRI 550/590 IPLV use a harmonic weighted average for kW/TR instead of an arithmetic weighted average?
> Because kW/TR is inversely proportional to COP ($\text{kW/TR} = 3.51685/\text{COP}$); taking an arithmetic average of kW/TR biases the result and disagrees with the COP-weighted average.

> [!question]- EMA1C3. Why does an LED lighting retrofit in a tropical office save more electricity than the lamp wattage drop alone, and what happens in a heated winter climate?
> In a cooled tropical space, removing lamp heat cuts internal cooling load by $f_c \Delta P_{\text{light}}$ and saves an extra $f_c \Delta P_{\text{light}}/\text{COP}$ at the chiller; in a heated winter climate, removing lamp heat creates a heating penalty instead.

> [!question]- EMA1C4. How does induction motor efficiency behave with load factor, and why is $\Delta P = P_{\text{shaft}}(\eta_{\text{new}} - \eta_{\text{old}})$ wrong for motor upgrade savings?
> Efficiency stays nearly flat from $50\%$ to $100\%$ load (peaking near $75\%$) and drops sharply below $40\%$ because core and friction losses dominate. Electrical input is $P_{\text{shaft}}/\eta$, so exact savings are $P_{\text{shaft}}(1/\eta_{\text{old}} - 1/\eta_{\text{new}})$, which is strictly larger than $P_{\text{shaft}}(\eta_{\text{new}} - \eta_{\text{old}})$.

> [!question]- EMA1C5. Why does a boiler feedwater pump achieve smaller percentage VFD savings at 80% flow than a ducted HVAC fan?
> The cubic affinity law $P \propto Q^3$ holds only in purely friction-dominated systems ($H_{\text{static}} = 0$). A boiler feedwater pump works against a large fixed static drum pressure, so speed cannot drop linearly with flow and power stays well above the cubic curve.

> [!question]- EMA1C6. Which electrical quantities change when shunt capacitors are installed, and why should a plant avoid over-correcting past unity into leading power factor?
> Shunt capacitors reduce lagging reactive power $Q$, apparent power $S$, line current $I$, and feeder $I^2R$ losses while active power $P$ stays unchanged. Over-correcting into leading PF can cause voltage rise and harmonic resonance with VFDs.

> [!question]- EMA1C7. State the three industrial audit rules of thumb for compressed air discharge pressure, compressor intake temperature, and boiler flue-gas stack temperature.
> Cutting compressed air discharge pressure by $14\ \text{kPa}$ ($2\ \text{psi}$) saves about $1\%$ power, dropping compressor intake air temperature by $3\ ^\circ\text{C}$ saves about $1\%$ power (using kelvin in the exact ratio), and lowering boiler stack temperature by $20\ ^\circ\text{C}$ (above the $130\ ^\circ\text{C}$ to $150\ ^\circ\text{C}$ acid dew point) raises boiler efficiency by about $1\%$.

> [!question]- EMA1C8. Why does a high CHP Energy Utilization Factor (e.g., 75%) not automatically guarantee primary fuel savings over separate generation?
> EUF treats electricity and low-grade heat equally on a first-law basis. Primary fuel is saved only when $\text{FESR} > 0$, meaning CHP burns less fuel than a reference grid power plant plus a standalone boiler producing the same electricity and heat.
