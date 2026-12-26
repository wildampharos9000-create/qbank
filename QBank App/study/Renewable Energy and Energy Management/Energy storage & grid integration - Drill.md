---
type: drill-set
generated: drill_to_md
drill: re-energy-storage-and-grid-integration
area: Power and Industrial Plant Engineering (PIPE)
subject: Renewable Energy and Energy Management
semester: 3rd Year - 2nd Semester
topic: "Energy storage & grid integration"
companion: "[[Energy storage & grid integration - Reviewer]]"
tags:
  - drill
---
# Energy storage & grid integration - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Energy storage & grid integration - Reviewer]].

## Formulas from memory

> [!question]- ESF1. Round-trip efficiency ($\eta_{\text{RTE}}$), usable energy capacity ($E_{\text{usable}}$), and discharge duration ($h$)
> $$\eta_{\text{RTE}} = \frac{E_{\text{out}}}{E_{\text{in}}} = \eta_{\text{ch}}\eta_{\text{stor}}\eta_{\text{dis}}, \quad E_{\text{usable}} = E_{\text{nom}} \cdot \text{DoD}, \quad h = \frac{E_{\text{nom}}}{P_{\text{rated}}}$$ with $E$ in kWh or MWh, $P_{\text{rated}}$ in kW or MW, and $h$ in hours.

> [!question]- ESF2. Levelized Cost of Storage (LCOS) and Capital Recovery Factor (CRF)
> $$\text{LCOS} = \frac{C_{\text{capex}} \cdot \text{CRF} + C_{\text{O\&M}} + c_{\text{charge}} E_{\text{in,yr}}}{E_{\text{out,yr}}}, \quad \text{CRF} = \frac{r(1+r)^n}{(1+r)^n - 1}$$ where $E_{\text{in,yr}} = E_{\text{out,yr}}/\eta_{\text{RTE}}$, $r$ is the annual discount rate, and $n$ is project life in years.

> [!question]- ESF3. Battery C-rate, Depth of Discharge (DoD), and battery energy efficiency ($\eta_E$)
> $$\text{C-rate} = \frac{I}{C_{\text{nom}}}, \quad \text{DoD} = 1 - \text{SoC}, \quad \eta_E = \eta_C \cdot \eta_V = \left(\frac{Q_{\text{dis}}}{Q_{\text{ch}}}\right)\left(\frac{\bar{V}_{\text{dis}}}{\bar{V}_{\text{ch}}}\right)$$ with C-rate in $\text{h}^{-1}$ and $\eta_C$, $\eta_V$ dimensionless.

> [!question]- ESF4. Peukert's law for actual battery discharge time ($t_{\text{actual}}$) and effective capacity ($C_{\text{eff}}$)
> $$t_{\text{actual}} = t_{\text{ref}}\left(\frac{I_{\text{ref}}}{I}\right)^k, \qquad C_{\text{eff}} = I \cdot t_{\text{actual}} = C_{\text{ref}}\left(\frac{I_{\text{ref}}}{I}\right)^{k-1}$$ where $I_{\text{ref}} = C_{\text{ref}}/t_{\text{ref}}$ (commonly $t_{\text{ref}} = 20\text{ h}$), $k = 1.15$ to $1.30$ for lead-acid, and $k \approx 1.02$ to $1.05$ for Li-ion.

> [!question]- ESF5. Off-grid / microgrid battery bank required energy ($E_{\text{req}}$), ampere-hour capacity ($C_{\text{Ah,req}}$), and series-parallel cell counts
> $$E_{\text{req}} = \frac{E_{\text{load,day}} \cdot N_{\text{aut}}}{\text{DoD}_{\max} \cdot \eta_{\text{inv}} \cdot \eta_{\text{derate}}}, \quad C_{\text{Ah,req}} = \frac{1000\,E_{\text{req}}}{V_{\text{bus}}}, \quad N_s = \frac{V_{\text{bus}}}{V_{\text{cell}}}, \quad N_p = \left\lceil \frac{C_{\text{Ah,req}}}{C_{\text{cell}}} \right\rceil$$

> [!question]- ESF6. Pumped Hydro Storage (PHS) net heads for generating and pumping and overall round-trip efficiency ($\eta_{\text{PHS}}$)
> $$H_{\text{net},g} = H_{\text{gross}} - h_{f,g}, \qquad H_{\text{net},p} = H_{\text{gross}} + h_{f,p}, \qquad \eta_{\text{PHS}} = \eta_t \eta_p \left(\frac{H_{\text{net},g}}{H_{\text{net},p}}\right)$$ Friction reduces net head during generation and adds to required head during pumping.

> [!question]- ESF7. Pumped Hydro Storage generated electrical energy ($E_{\text{gen}}$) and required pumping electrical energy ($E_{\text{pump}}$)
> $$E_{\text{gen}} = \rho g V H_{\text{net},g}\,\eta_t, \qquad E_{\text{pump}} = \frac{\rho g V H_{\text{net},p}}{\eta_p}$$ in Joules (divide by $3.6 \times 10^9\text{ J/MWh}$ for MWh), with $\rho = 1000\text{ kg/m}^3$ and $g = 9.81\text{ m/s}^2$.

> [!question]- ESF8. Flywheel kinetic energy, hollow-cylinder inertia, usable energy fraction, and hoop-stress specific energy limit
> $$E = \frac{1}{2}I\omega^2, \quad I = \frac{1}{2}m(r_o^2 + r_i^2), \quad \frac{E_{\text{usable}}}{E_{\max}} = 1 - \left(\frac{\omega_{\min}}{\omega_{\max}}\right)^2, \quad \frac{E_{\max}}{m} = K\left(\frac{\sigma_{\max}}{\rho}\right)$$ with $\omega = 2\pi N/60$ in rad/s and $K = 0.5$ for a thin rim ($0.606$ for a uniform solid disc).

> [!question]- ESF9. Sensible and latent Thermal Energy Storage (TES) capacity equations
> $$Q_{\text{sens}} = m c_p \Delta T \, \eta_{\text{FOM}}, \qquad Q_{\text{lat}} = m h_{sf}$$ with $c_{p,w} = 4.186\text{ kJ/(kg}\cdot\text{K)}$ for water, $h_{sf,\text{ice}} = 333.5\text{ kJ/kg}$ for ice, and $1\text{ TR} = 3.517\text{ kW}$.

> [!question]- ESF10. Green hydrogen electrolyzer Specific Energy Consumption (SEC), LHV/HHV efficiencies, and hydrogen mass produced
> $$\eta_{\text{elec,LHV}} = \frac{33.33\text{ kWh/kg}}{\text{SEC}}, \quad \eta_{\text{elec,HHV}} = \frac{39.39\text{ kWh/kg}}{\text{SEC}}, \quad m_{\text{H}_2} = \frac{E_{\text{in}}}{\text{SEC}}$$ where $\text{LHV}_{\text{H}_2} = 33.33\text{ kWh/kg}$ ($120.0\text{ MJ/kg}$) and $\text{HHV}_{\text{H}_2} = 39.39\text{ kWh/kg}$ ($141.8\text{ MJ/kg}$).

> [!question]- ESF11. Synchronous inertia constant ($H$), initial RoCoF from the swing equation, effective inertia with IBRs, and governor droop shift ($\Delta f$)
> $$H = \frac{E_{\text{kin}}}{S_{\text{base}}}, \quad \text{RoCoF} = \frac{df}{dt} = \frac{f_0\,\Delta P}{2 H_{\text{sys}} S_{\text{sys}}}, \quad H_{\text{eff}} = H_{\text{sync}}\frac{S_{\text{sync}}}{S_{\text{base}}}, \quad \Delta f = -R \cdot f_0 \cdot \frac{\Delta P}{P_{\text{rated}}}$$ with $f_0 = 60\text{ Hz}$ in the Philippines and $H$ in seconds.

> [!question]- ESF12. Per-unit voltage rise on a radial distribution feeder under reverse DER power flow
> $$\frac{\Delta V}{V_{\text{nom}}} \approx \frac{P_{\text{net}} R + Q_{\text{net}} X}{V_{\text{nom}}^2}$$ with three-phase $P_{\text{net}}$ in MW, $Q_{\text{net}}$ in MVAR, per-phase $R, X$ in $\Omega$, and line-to-line $V_{\text{nom}}$ in kV.


## Problems with fresh numbers

### ESP1

A utility-scale lithium-ion BESS is rated at 10 MW / 40 MWh (4-hour duration) with an installed capital cost of \$300/kWh of nameplate capacity, fixed O&M of \$10/kW-yr, allowable DoD of 90%, and AC-to-AC round-trip efficiency of 90%. It executes 300 full usable cycles per year over a 15-year life at a 8% annual discount rate, charging with off-peak solar power at \$0.05/kWh.

> [!question]- Part 1. Find the annual discharged energy $E_{\text{out,yr}}$ and annual charging energy $E_{\text{in,yr}}$ in GWh/yr.
> **Hint**
>
> $E_{\text{usable}} = E_{\text{nom}} \cdot \text{DoD}$, then $E_{\text{out,yr}} = E_{\text{usable}} \cdot \text{cycles}$ and $E_{\text{in,yr}} = E_{\text{out,yr}} / \eta_{\text{RTE}}$.
>
> **Work**
>
> $E_{\text{usable}} = (40)(0.90) = 36.00\text{ MWh/cycle}$; $E_{\text{out,yr}} = 10.80\text{ GWh/yr}$; $E_{\text{in,yr}} = 10.80 / 0.90 = 12.00\text{ GWh/yr}$.
>
> **Answer:** $E_out,yr = 10.80$ GWh/yr; $E_in,yr = 12.00$ GWh/yr

> [!question]- Part 2. Find the Levelized Cost of Storage (LCOS) in USD/kWh and USD/MWh.
> **Hint**
>
> Compute $\text{CRF} = r(1+r)^n/[(1+r)^n - 1]$, sum annualized Capex, fixed O&M, and charging cost, then divide by $E_{\text{out,yr}}$.
>
> **Work**
>
> $\text{CRF} = 0.116830\text{ yr}^{-1}$; $C_{\text{tot,yr}} = 2,101,955\text{ USD/yr}$; $\text{LCOS} = 2,101,955 / 10,800,000 = 0.1946\text{ USD/kWh} = 194.63\text{ USD/MWh}$.
>
> **Answer:** $LCOS = 0.1946$ USD/kWh; $LCOS = 194.63$ USD/MWh

### ESP2

(a) A remote telecom station draws an average AC load of 26.0 kWh/day and needs 2.5 days of autonomy on a nominal 25.6 V DC LFP battery bank with maximum DoD = 75%, inverter efficiency $\eta_{\text{inv}} = 94\%$, and wiring/temperature derating $\eta_{\text{derate}} = 97\%$. (b) A separate backup cabinet uses a 250 Ah ($C_{20}$, $t_{\text{ref}} = 20\text{ h}$) lead-acid battery with Peukert exponent $k = 1.22$, discharged continuously at 60 A.

> [!question]- Part 1. Find the required LFP bank energy $E_{\text{req}}$ (kWh) and required ampere-hour capacity $C_{\text{Ah,req}}$ (Ah).
> **Hint**
>
> $E_{\text{req}} = (E_{\text{day}} N_{\text{aut}}) / (\text{DoD} \cdot \eta_{\text{inv}} \cdot \eta_{\text{derate}})$ and $C_{\text{Ah,req}} = 1000 E_{\text{req}} / V_{\text{bus}}$.
>
> **Work**
>
> $E_{\text{req}} = (26.0)(2.5) / [(0.75)(0.94)(0.97)] = 95.05\text{ kWh}$; $C_{\text{Ah,req}} = 1000(95.05) / 25.6 = 3,712.9\text{ Ah}$.
>
> **Answer:** $E_req = 95.05$ kWh; $C_Ah,req = 3,712.9$ Ah

> [!question]- Part 2. Using Peukert's law, find the lead-acid battery's actual runtime $t_{\text{actual}}$ (h) and effective capacity $C_{\text{eff}}$ (Ah).
> **Hint**
>
> $I_{\text{ref}} = C_{20}/20$, $t_{\text{actual}} = 20(I_{\text{ref}}/I)^k$, and $C_{\text{eff}} = I \cdot t_{\text{actual}}$.
>
> **Work**
>
> $I_{\text{ref}} = 250/20 = 12.50\text{ A}$; $t_{\text{actual}} = 20(12.50/60)^{1.22} = 2.95\text{ h}$; $C_{\text{eff}} = (60)(2.95) = 177.0\text{ Ah}$.
>
> **Answer:** $t_actual = 2.951$ h; $C_eff = 177.0$ Ah

### ESP3

A pumped hydro storage plant operates with gross head $H_{\text{gross}} = 360\text{ m}$ and active water volume $V = 2.6 \times 10^6\text{ m}^3$ ($\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$). Penstock friction head loss is $h_{f,g} = 6.0\text{ m}$ during a 7.0-hour generating cycle ($\eta_t = 89\%$) and $h_{f,p} = 10.0\text{ m}$ during a 6.0-hour pumping cycle ($\eta_p = 90\%$).

> [!question]- Part 1. Find the net generating energy $E_{\text{gen}}$ (MWh) and average generating power $P_{\text{gen}}$ (MW).
> **Hint**
>
> $H_{\text{net},g} = H_{\text{gross}} - h_{f,g}$ and $E_{\text{gen}} = \rho g V H_{\text{net},g} \eta_t / (3.6 \times 10^9)$ MWh.
>
> **Work**
>
> $H_{\text{net},g} = 360 - 6.0 = 354.0\text{ m}$; $E_{\text{gen}} = 2,232.2\text{ MWh}$; $P_{\text{gen}} = 2,232.2 / 7.0 = 318.9\text{ MW}$.
>
> **Answer:** $E_gen = 2,232.2$ MWh; $P_gen = 318.9$ MW

> [!question]- Part 2. Find the electrical pumping energy $E_{\text{pump}}$ (MWh) and overall round-trip efficiency $\eta_{\text{PHS}}$ (%).
> **Hint**
>
> $H_{\text{net},p} = H_{\text{gross}} + h_{f,p}$, $E_{\text{pump}} = \rho g V H_{\text{net},p} / (3.6 \times 10^9\,\eta_p)$, and $\eta_{\text{PHS}} = E_{\text{gen}} / E_{\text{pump}}$.
>
> **Work**
>
> $H_{\text{net},p} = 360 + 10.0 = 370.0\text{ m}$; $E_{\text{pump}} = 2,912.7\text{ MWh}$; $\eta_{\text{PHS}} = 2,232.2 / 2,912.7 = 76.64\%$.
>
> **Answer:** $E_pump = 2,912.7$ MWh; $eta_PHS = 76.64$ %

### ESP4

(a) A hollow cylindrical carbon-fiber flywheel rotor has mass $m = 120\text{ kg}$, outer radius $r_o = 0.40\text{ m}$, and inner radius $r_i = 0.28\text{ m}$, operating between $N_{\max} = 30000\text{ rpm}$ and $N_{\min} = 15000\text{ rpm}$. (b) A commercial building installs a stratified chilled-water TES tank to shift $1700\text{ TR}\cdot\text{h}$ of cooling load with $\Delta T = 6.5\ ^\circ\text{C}$ and Figure of Merit $\eta_{\text{FOM}} = 85\%$ ($1\text{ TR} = 3.517\text{ kW}$, $c_p = 4.186\text{ kJ/(kg}\cdot\text{K)}$, $\rho_w = 1000\text{ kg/m}^3$).

> [!question]- Part 1. Find the flywheel moment of inertia $I$ ($\text{kg}\cdot\text{m}^2$) and usable kinetic energy $E_{\text{usable}}$ (kWh).
> **Hint**
>
> $I = \frac{1}{2}m(r_o^2 + r_i^2)$, $\omega_{\max} = 2\pi N_{\max}/60$, $E_{\text{usable}} = \frac{1}{2}I\omega_{\max}^2[1 - (N_{\min}/N_{\max})^2]$, and $1\text{ kWh} = 3.6\text{ MJ}$.
>
> **Work**
>
> $I = 0.5(120)(0.40^2 + 0.28^2) = 14.30\text{ kg}\cdot\text{m}^2$; $E_{\max} = 70.59\text{ MJ}$; $E_{\text{usable}} = 52.94\text{ MJ} = 14.71\text{ kWh}$.
>
> **Answer:** $I = 14.30$ kg·m^2; $E_usable = 14.71$ kWh

> [!question]- Part 2. Find the required chilled-water TES tank volume $V_w$ in $\text{m}^3$.
> **Hint**
>
> $Q_{\text{kJ}} = (\text{TR}\cdot\text{h})(3.517)(3600)$ and $V_w = Q_{\text{kJ}} / (1000\,c_p \Delta T \eta_{\text{FOM}})$.
>
> **Work**
>
> $Q_{\text{shift}} = (1700)(3.517)(3600) = 21,524,040\text{ kJ}$; $V_w = 21,524,040 / [1000(4.186)(6.5)(0.85)] = 930.7\text{ m}^3$.
>
> **Answer:** $V_w = 930.7$ m^3

### ESP5

A 10.0 MW PEM electrolyzer absorbs surplus solar power for 7.0 hours at a system efficiency of 60.0% on an LHV basis ($\text{LHV}_{\text{H}_2} = 33.33\text{ kWh/kg}$, $\text{HHV}_{\text{H}_2} = 39.39\text{ kWh/kg}$). The produced hydrogen is compressed at $\eta_{\text{comp}} = 92.0\%$ and reconverted to AC electricity in a PEM fuel cell at $\eta_{\text{FC,LHV}} = 53.0\%$.

> [!question]- Part 1. Find the electrolyzer Specific Energy Consumption (SEC) in kWh/kg and total hydrogen mass $m_{\text{H}_2}$ produced in kg.
> **Hint**
>
> $\text{SEC} = \text{LHV}_{\text{H}_2} / \eta_{\text{elec,LHV}}$ and $m_{\text{H}_2} = E_{\text{in,kWh}} / \text{SEC}$.
>
> **Work**
>
> $\text{SEC} = 33.33 / 0.600 = 55.55\text{ kWh/kg}$; $E_{\text{in}} = 70,000\text{ kWh}$; $m_{\text{H}_2} = 70,000 / 55.55 = 1,260.1\text{ kg}$.
>
> **Answer:** $SEC = 55.55$ kWh/kg; $m_H2 = 1,260.1$ kg

> [!question]- Part 2. Find the net AC energy delivered by the fuel cell $E_{\text{out}}$ (MWh) and overall Power-to-Power round-trip efficiency $\eta_{\text{P2P}}$ (%).
> **Hint**
>
> $E_{\text{out}} = m_{\text{H}_2} \cdot \text{LHV} \cdot \eta_{\text{comp}} \cdot \eta_{\text{FC}} / 1000$ and $\eta_{\text{P2P}} = \eta_{\text{elec,LHV}} \cdot \eta_{\text{comp}} \cdot \eta_{\text{FC,LHV}}$.
>
> **Work**
>
> $E_{\text{out}} = (1,260.1)(33.33)(0.920)(0.530) / 1000 = 20.48\text{ MWh}$; $\eta_{\text{P2P}} = (0.600)(0.920)(0.530) \times 100 = 29.26\%$.
>
> **Answer:** $E_out = 20.48$ MWh; $eta_P2P = 29.26$ %

### ESP6

A 60 Hz bulk grid has $S_{\text{base}} = 12000\text{ MVA}$ of online generation with synchronous inertia constant $H_{\text{sys}} = 4.4\text{ s}$, and a $600\text{ MW}$ unit suddenly trips offline ($\Delta P = -600\text{ MW}$). At midday, inverter-based solar PV ($H = 0$) displaces 30% of synchronous capacity. A utility BESS can then inject $150\text{ MW}$ of Fast Frequency Response ($< 200\text{ ms}$).

> [!question]- Part 1. Find the initial $\text{RoCoF}_a$ (Hz/s) for the all-synchronous grid and $\text{RoCoF}_b$ (Hz/s) at 30% IBR penetration (include the negative sign).
> **Hint**
>
> $\text{RoCoF} = f_0 \Delta P / (2 H S_{\text{base}})$ and $H_{\text{eff}} = (1 - \alpha) H_{\text{sys}}$.
>
> **Work**
>
> $\text{RoCoF}_a = 60(-600) / [2(4.4)(12000)] = -0.341\text{ Hz/s}$; $H_{\text{eff}} = 3.08\text{ s}$; $\text{RoCoF}_b = 60(-600) / [2(3.08)(12000)] = -0.487\text{ Hz/s}$.
>
> **Answer:** $RoCoF_a = -0.3409$ Hz/s; $RoCoF_b = -0.4870$ Hz/s

> [!question]- Part 2. At 30% IBR penetration, find the constant-RoCoF time $t_{\text{UFLS},b}$ (s) to reach the $59.2\text{ Hz}$ UFLS threshold without BESS, and the improved $\text{RoCoF}_c$ (Hz/s) with $150\text{ MW}$ BESS FFR.
> **Hint**
>
> $t_{\text{UFLS},b} = (59.2 - 60.0) / \text{RoCoF}_b$ and $\Delta P_{\text{net}} = -P_{\text{trip}} + P_{\text{FFR}}$.
>
> **Work**
>
> $t_{\text{UFLS},b} = -0.8 / (-0.487) = 1.64\text{ s}$; $\Delta P_{\text{net}} = -450\text{ MW}$; $\text{RoCoF}_c = 60(-450) / [2(3.08)(12000)] = -0.365\text{ Hz/s}$.
>
> **Answer:** $t_UFLS,b = 1.643$ s; $RoCoF_c = -0.3653$ Hz/s

### ESP7

A 3.50 MW solar PV plant connects at the end of a $13.8\text{ kV}$ three-phase radial distribution feeder with total impedance $R = 4.0\ \Omega/\text{phase}$ and $X = 2.2\ \Omega/\text{phase}$ from the substation (held at $1.00\text{ pu}$). At midday, local resistive load at the PCC is $0.4\text{ MW}$, giving net reverse export $P_{\text{net}} = 3.10\text{ MW}$.

> [!question]- Part 1. At unity power factor ($Q_{\text{net}} = 0$), find the percentage voltage rise $\Delta V$ (%) and PCC line-to-line voltage $V_{\text{PCC}}$ (kV).
> **Hint**
>
> $\Delta V / V_{\text{nom}} \approx P_{\text{net}} R / V_{\text{nom}}^2$ with $P$ in MW, $R$ in $\Omega$, and $V_{\text{nom}}$ in kV.
>
> **Work**
>
> $\Delta V / V_{\text{nom}} = (3.10)(4.0) / 13.8^2 = 0.0651 = 6.51\%$; $V_{\text{PCC}} = 13.8(1 + 0.0651) = 14.70\text{ kV}$.
>
> **Answer:** $dV = 6.511$ %; $V_PCC = 14.70$ kV

> [!question]- Part 2. Find the reactive power $Q_{\text{absorb}}$ (MVAR) the PV inverter must absorb under Volt-VAR control to limit voltage rise to $+3.5\%$, and the required inverter apparent power $S_{\text{inv}}$ (MVA).
> **Hint**
>
> Set $Q_{\text{net}} = -Q_{\text{absorb}}$ in $\Delta V / V_{\text{nom}} = (P_{\text{net}} R - Q_{\text{absorb}} X) / V_{\text{nom}}^2$, then $S_{\text{inv}} = \sqrt{P_{\text{PV}}^2 + Q_{\text{absorb}}^2}$.
>
> **Work**
>
> $Q_{\text{absorb}} = [(3.10)(4.0) - (3.5/100)(190.44)] / 2.2 = 2.61\text{ MVAR}$; $S_{\text{inv}} = \sqrt{3.50^2 + 2.61^2} = 4.36\text{ MVA}$.
>
> **Answer:** $Q_absorb = 2.607$ MVAR; $S_inv = 4.364$ MVA


## Terms

> [!question]- EST1. Round-trip efficiency ($\eta_{\text{RTE}}$)
> The ratio of net AC electrical energy delivered back to the grid during discharge to total AC electrical energy drawn from the grid during charging over one complete cycle, including conversion and auxiliary losses.

> [!question]- EST2. Power-to-energy decoupling
> A storage architecture where energy capacity (reservoir volume, electrolyte tank, or hydrogen tank) scales independently of power capacity (turbine, membrane stack, or electrolyzer rating), as in PHS, VRFB, TES, and green hydrogen.

> [!question]- EST3. Battery Management System (BMS) vs. Power Conversion System (PCS)
> The BMS monitors cell voltages and temperatures, balances series cells, and opens DC contactors to prevent overcharge or thermal runaway. The PCS is the four-quadrant bidirectional inverter converting DC bus power to three-phase 60 Hz AC.

> [!question]- EST4. Depth of Discharge (DoD) and C-rate
> DoD is the fraction of nominal capacity removed from full charge ($\text{DoD} = 1 - \text{SoC}$). C-rate normalizes current to nominal Ah capacity ($I/C_{\text{nom}}$), where $1\text{C}$ discharges the rated capacity in $1\text{ hour}$.

> [!question]- EST5. Peukert exponent ($k$)
> An empirical exponent measuring how sharply a battery's deliverable Ah capacity drops at high discharge currents ($k = 1.15$ to $1.30$ for lead-acid due to acid diffusion lag; $k \approx 1.02$ to $1.05$ for Li-ion).

> [!question]- EST6. Vanadium Redox Flow Battery (VRFB)
> A flow battery storing energy in external tanks of liquid vanadium sulfate electrolyte pumped through a membrane cell stack. Using vanadium on both sides prevents permanent cross-contamination and allows $100\%$ DoD and $15{,}000$ to $20{,}000$ cycles.

> [!question]- EST7. Diabatic CAES vs. Adiabatic CAES
> Diabatic CAES rejects compression heat to atmosphere and burns natural gas to reheat air before expansion ($\sim 42\%$ to $54\%$ RTE). Adiabatic CAES stores compression heat in a thermal bed and returns it during expansion ($\sim 60\%$ to $70\%$ RTE, zero fuel).

> [!question]- EST8. Net load and the solar duck curve
> Net load is total demand minus variable renewable generation ($P_{\text{gross}} - P_{\text{PV}} - P_{\text{wind}}$). High solar PV hollows out midday net load into a belly and creates a steep evening ramp as the sun sets, forming the duck curve.

> [!question]- EST9. Inertia constant ($H$) and frequency nadir
> Inertia constant $H = E_{\text{kin}}/S_{\text{base}}$ (in seconds) is how long a synchronous rotor's kinetic energy could supply rated power before stopping. Frequency nadir is the lowest grid frequency reached after a trip before governors arrest the fall.

> [!question]- EST10. Grid-Following (GFL) vs. Grid-Forming (GFM) inverters
> GFL inverters use a Phase-Locked Loop to synchronize current injection to an existing grid voltage waveform and trip if the grid disappears. GFM inverters synthesize their own internal voltage and phase angle, providing synthetic inertia and black-start capability.


## Theory check

> [!question]- ESC1. Why does stationary utility-scale BESS favor LFP ($\text{LiFePO}_4$) over NMC despite NMC's higher specific energy?
> Stationary containers are not weight-constrained like EVs. LFP's strong P-O covalent bond resists oxygen release (thermal runaway onset $\sim 270\ ^\circ\text{C}$ vs. $\sim 180$ to $210\ ^\circ\text{C}$ for NMC), uses no cobalt, and delivers $4{,}000$ to $8{,}000$ deep cycles.

> [!question]- ESC2. Why does expanding storage duration from 4 hours to 10 hours raise capital cost almost linearly for Li-ion BESS, but much more slowly for VRFB or Pumped Hydro?
> In closed Li-ion cells, power and energy are coupled inside the same cells, so $2.5\times$ duration requires $2.5\times$ as many racks. In VRFB and PHS, power stays fixed by the stack or turbine while extra energy only needs cheaper tanks or reservoir volume.

> [!question]- ESC3. Why does a flywheel over a 2:1 speed window ($\omega_{\min} = 0.5\,\omega_{\max}$) deliver 75% of its stored energy, and why does carbon fiber beat alloy steel?
> Kinetic energy scales with $\omega^2$, so at half speed only $(0.5)^2 = 25\%$ remains and $75\%$ is extracted. Because specific energy is limited by $E_{\max}/m = K(\sigma_{\max}/\rho)$, carbon fiber's much higher strength-to-density ratio stores $5$ to $10\times$ more energy per kg than steel.

> [!question]- ESC4. Why does penstock friction create an asymmetric head penalty in Pumped Hydro Storage?
> Friction always opposes water flow. During generation it subtracts from gross head ($H_{\text{net},g} = H_{\text{gross}} - h_{f,g}$), whereas during pumping the pump must lift water against both gravity and friction ($H_{\text{net},p} = H_{\text{gross}} + h_{f,p}$).

> [!question]- ESC5. Why is green hydrogen Power-to-Power round-trip efficiency only 28% to 42%, and when does it still beat batteries?
> Three conversion losses multiply together: electrolysis ($\sim 65\%$ LHV), compression ($\sim 90\%$), and fuel-cell or turbine reconversion ($\sim 55\%$ LHV), giving $\sim 32\%$. It wins for multi-day or seasonal storage with cheap bulk tanks, or when $\text{H}_2$ is used directly as industrial feedstock.

> [!question]- ESC6. How does displacing synchronous generators with Inverter-Based Resources (IBRs) affect RoCoF and UFLS, and how does BESS Fast Frequency Response help?
> Standard IBRs contribute zero physical inertia ($H = 0$), lowering $H_{\text{eff}}$, steepening initial RoCoF, and driving frequency nadir toward the $59.2\text{ Hz}$ Philippine UFLS trip point. BESS FFR injects active power in $< 200\text{ ms}$, cutting the net power deficit $\Delta P_{\text{net}}$ immediately.

> [!question]- ESC7. What are the four sequential time tiers that restore a 60 Hz grid after a generator trip, and what is the Philippine Grid Code normal frequency band?
> 1) Inertial response / BESS FFR ($0$ to $2\text{ s}$), 2) Primary governor droop ($2$ to $30\text{ s}$, arrests fall with steady-state error), 3) Secondary AGC / Regulating Reserve ($30\text{ s}$ to $15\text{ min}$, restores $60.00\text{ Hz}$), and 4) Tertiary economic dispatch ($15\text{ min}$ to hours). PGC normal band is $59.7$ to $60.3\text{ Hz}$.

> [!question]- ESC8. Why does rooftop PV export cause a much larger percentage voltage rise on a 13.8 kV feeder than on a 230 kV transmission line, and how does Volt-VAR control mitigate it?
> In $\Delta V / V_{\text{nom}} \approx (P_{\text{net}} R + Q_{\text{net}} X)/V_{\text{nom}}^2$, $V_{\text{nom}}^2$ is $278\times$ smaller at $13.8\text{ kV}$ and rural feeders have high $R/X \ge 1$, so active export raises voltage sharply. Volt-VAR commands the inverter to absorb reactive power ($Q_{\text{net}} < 0$), pulling $V_{\text{PCC}}$ down within the PDC $\pm 5\%$ limit without curtailing solar power.
