---
type: drill-set
generated: drill_to_md
drill: re-micro-hydro-geothermal-biomass-and
area: Power and Industrial Plant Engineering (PIPE)
subject: Renewable Energy and Energy Management
semester: 3rd Year - 2nd Semester
topic: "Micro-hydro, geothermal, biomass & ocean energy"
companion: "[[Micro-hydro, geothermal, biomass & ocean energy - Reviewer]]"
tags:
  - drill
---
# Micro-hydro, geothermal, biomass & ocean energy - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Micro-hydro, geothermal, biomass & ocean energy - Reviewer]].

## Formulas from memory

> [!question]- MGBOF1. $90^\circ$ V-notch (Thomson) weir and contracted rectangular weir (Francis) discharge formulas
> $$Q_{\text{V-notch}} = 1.38\,H^{2.5}, \qquad Q_{\text{rect}} = 1.84(b - 0.2H)H^{1.5}$$ with crest head $H$ and width $b$ in $\text{m}$, giving $Q$ in $\text{m}^3/\text{s}$.

> [!question]- MGBOF2. Penstock total head loss (Darcy-Weisbach plus minor losses) and micro-hydro electrical power output
> $$h_f = \left(f_D \frac{L}{D} + \sum K\right)\frac{v^2}{2g}, \qquad EP = \gamma Q h\,e_t e_g = 9.81\,Q(h_g - h_f)e_t e_g$$ with $Q$ in $\text{m}^3/\text{s}$, $h$ in $\text{m}$, and $EP$ in $\text{kW}$.

> [!question]- MGBOF3. Elastic penstock pressure-wave celerity $a$, critical closure time $t_{\text{crit}}$, and rapid Joukowsky surge $\Delta p_J$
> $$a = \sqrt{\frac{K_w/\rho}{1 + \dfrac{K_w D}{E_p e_w}}}, \qquad t_{\text{crit}} = \frac{2L}{a}, \qquad \Delta p_J = \rho a \Delta v$$ for rapid closure ($t_c \le t_{\text{crit}}$), with $a$ in $\text{m/s}$ and $\Delta p_J$ in $\text{Pa}$.

> [!question]- MGBOF4. Slow-closure water-hammer pressure head rise ($t_c > 2L/a$)
> $$\Delta h_{\text{slow}} \approx \frac{2 L \Delta v}{g t_c}, \qquad \Delta p_{\text{slow}} = \rho g \Delta h_{\text{slow}}$$ with $L$ in $\text{m}$, $\Delta v$ in $\text{m/s}$, and closure time $t_c$ in $\text{s}$.

> [!question]- MGBOF5. Electronic Load Controller (ELC) power balance, three-phase resistive dump current, and wye per-phase ballast resistance
> $$P_{\text{dump}} = P_{\text{gen}} - P_{\text{consumer}}, \qquad I_{\text{dump}} = \frac{P_{\text{dump}}}{\sqrt{3}\,V_{LL}}, \qquad R_{\text{ph}} = \frac{V_{LL}^2}{P_{\text{ballast,rated}}}$$ at unity power factor ($\text{PF} = 1.0$).

> [!question]- MGBOF6. Binary geothermal ORC pinch-point vaporizer balance and preheater reinjection temperature
> $$\dot{Q}_{\text{vap}} = \dot{m}_{\text{geo}} c_{p,\text{geo}}(T_{\text{geo,in}} - T_{\text{geo,pp}}) = \dot{m}_{\text{wf}}(h_1 - h_{4f})$$ and $$T_{\text{geo,out}} = T_{\text{geo,pp}} - \frac{\dot{m}_{\text{wf}}(h_{4f} - h_4)}{\dot{m}_{\text{geo}} c_{p,\text{geo}}}$$ where $T_{\text{geo,pp}} = T_{\text{evap}} + \Delta T_{\text{pp}}$.

> [!question]- MGBOF7. Geothermal brine specific flow exergy $e_{\text{geo}}$ and Second-Law utilization efficiency $\eta_{\text{II}}$
> $$e_{\text{geo}} \approx c_{p,\text{geo}}\left[(T_{\text{in}} - T_0) - T_0 \ln\left(\frac{T_{\text{in}}}{T_0}\right)\right], \qquad \eta_{\text{II}} = \frac{\dot{W}_{\text{net}}}{\dot{m}_{\text{geo}}\,e_{\text{geo}}}$$ with all temperatures in Kelvin ($\text{K}$) and $e_{\text{geo}}$ in $\text{kJ/kg}$.

> [!question]- MGBOF8. Biomass dry-to-as-received HHV and as-received LHV equations
> $$\text{HHV}_{\text{ar}} = \text{HHV}_d (1 - M_{\text{ar}}), \qquad \text{LHV}_{\text{ar}} = \text{HHV}_{\text{ar}} - 2.442(9 H_{\text{ar}} + M_{\text{ar}})$$ in $\text{MJ/kg}$, where $H_{\text{ar}} = H_d(1 - M_{\text{ar}})$ and $h_{fg} = 2.442\text{ MJ/kg}$ at $25^\circ\text{C}$.

> [!question]- MGBOF9. Biogas lower heating value and total anaerobic digester volume
> $$\text{LHV}_{\text{biogas}} = 35.8\,y_{\text{CH}_4} \quad (\text{MJ/Nm}^3), \qquad V_{\text{total}} = \frac{Q_{\text{slurry}} \cdot \text{HRT}}{f_{\text{fill}}}$$ with $Q_{\text{slurry}}$ in $\text{m}^3/\text{day}$, $\text{HRT}$ in days, and active liquid fill fraction $f_{\text{fill}}$.

> [!question]- MGBOF10. Gasifier Equivalence Ratio ($\text{ER}$), dry producer gas LHV, and Cold Gas Efficiency ($\eta_{\text{cg}}$)
> $$\text{ER} = \frac{(A/F)_{\text{actual}}}{(A/F)_{\text{stoich}}} = \frac{1}{\phi}, \qquad \text{LHV}_{\text{gas}} = 12.63 y_{\text{CO}} + 10.78 y_{\text{H}_2} + 35.80 y_{\text{CH}_4}, \qquad \eta_{\text{cg}} = \frac{\dot{V}_{\text{gas}}\,\text{LHV}_{\text{gas}}}{\dot{m}_{\text{bio}}\,\text{LHV}_{\text{bio}}}$$ with $\text{LHV}_{\text{gas}}$ in $\text{MJ/Nm}^3$.

> [!question]- MGBOF11. Tidal stream hydrokinetic turbine electrical power output and deep-water irregular wave power flux $J$
> $$P_{\text{elec}} = \frac{1}{2}\rho_{\text{sw}} A V^3 C_p \eta_{\text{dt}} \quad (\text{W}), \qquad J = \frac{\rho_{\text{sw}} g^2}{64\pi} H_s^2 T_e \approx 0.491\,H_s^2 T_e \quad (\text{kW/m})$$ with seawater density $\rho_{\text{sw}} = 1{,}025\text{ kg/m}^3$, $H_s$ in $\text{m}$, and $T_e$ in $\text{s}$.

> [!question]- MGBOF12. Deep-water Airy wavelength $\lambda$, group velocity $c_g$, and OTEC Carnot and net plant efficiencies
> $$\lambda = \frac{g T^2}{2\pi}, \qquad c_g = \frac{c}{2} = \frac{g T}{4\pi}, \qquad \eta_C = 1 - \frac{T_C}{T_H} \ (\text{K}), \qquad \eta_{\text{net}} = \frac{P_{\text{gross}} - P_{\text{parasitic}}}{\dot{Q}_{\text{evap}}}$$


## Problems with fresh numbers

### MGBOP1

A run-of-river micro-hydro site has gross head $h_g = 70.0\text{ m}$, $80\%$ exceedance river flow $Q_{80} = 0.170\text{ m}^3/\text{s}$, and environmental flow $Q_{\text{env}} = 0.015\text{ m}^3/\text{s}$. Its welded steel penstock ($E_p = 205\text{ GPa}$, $K_w = 2.15\text{ GPa}$, $\rho = 1{,}000\text{ kg/m}^3$) has length $L = 100\text{ m}$, internal diameter $D = 0.300\text{ m}$, wall thickness $e_w = 0.005\text{ m}$, Darcy friction factor $f_D = 0.018$, and minor-loss sum $\sum K = 2.8$. Turbine efficiency is $e_t = 0.76$ and belt-plus-generator efficiency is $e_g = 0.90$.

> [!question]- Part 1. Find the net head $h$ (m) and electrical output $EP$ (kW).
> **Hint**
>
> Subtract $Q_{\text{env}}$ first, find $v = 4Q/(\pi D^2)$, then $h = h_g - h_f$ and $EP = 9.81 Q h e_t e_g$.
>
> **Work**
>
> $Q = 0.170 - 0.015 = 0.155\text{ m}^3/\text{s}$, $v = 2.193\text{ m/s}$, $h_f = 2.157\text{ m}$, $h = 70.0 - 2.157 = 67.84\text{ m}$, and $EP = 9.81(0.155)(67.84)(0.76)(0.90) = 70.56\text{ kW}$.
>
> **Answer:** $h = 67.84$ m; $EP = 70.56$ kW

> [!question]- Part 2. Find the pressure-wave celerity $a$ (m/s) and the maximum valve pressure $p_{\max}$ (kPa) for rapid shutoff ($t_c \le 2L/a$).
> **Hint**
>
> Compute $a = \sqrt{(K_w/\rho)/(1 + K_w D/(E_p e_w))}$, then $p_{\max} = \rho g h_g + \rho a v$ (convert Pa to kPa).
>
> **Work**
>
> $a = 1,148.7\text{ m/s}$ ($t_{\text{crit}} = 0.174\text{ s}$). $p_{\text{static}} = 686.7\text{ kPa}$, $\Delta p_J = \rho a v = 2,519.0\text{ kPa}$, so $p_{\max} = 686.7 + 2,519.0 = 3,205.7\text{ kPa}$.
>
> **Answer:** $a = 1,148.7$ m/s; $p_max = 3,205.7$ kPa

### MGBOP2

A rural micro-hydro plant has gross head $h_g = 55.0\text{ m}$, rated flow $Q = 0.160\text{ m}^3/\text{s}$, and rated penstock friction loss $h_f = 5.50\text{ m}$. Its three-phase, $400\text{ V}$ (line-to-line) synchronous generator is rated at $EP = 60.0\text{ kW}$ and regulated by an Electronic Load Controller (ELC) with a wye-connected resistive ballast bank sized at $115\%$ of rated output.

> [!question]- Part 1. During the dry season, river flow drops to $0.35$ of rated flow ($e_{t,\text{dry}} = 0.73$, $e_{g,\text{dry}} = 0.86$). Using $h_f \propto Q^2$, find the dry-season electrical output $EP_{\text{dry}}$ (kW).
> **Hint**
>
> Scale head loss by the square of the flow fraction: $h_{f,\text{dry}} = h_f \cdot f^2$, then $h_{\text{dry}} = h_g - h_{f,\text{dry}}$.
>
> **Work**
>
> $Q_{\text{dry}} = (0.35)(0.160) = 0.0560\text{ m}^3/\text{s}$, $h_{f,\text{dry}} = 5.50(0.35)^2 = 0.674\text{ m}$, $h_{\text{dry}} = 54.33\text{ m}$, and $EP_{\text{dry}} = 9.81(0.0560)(54.33)(0.73)(0.86) = 18.74\text{ kW}$.
>
> **Answer:** $EP_dry = 18.74$ kW

> [!question]- Part 2. At night during wet-season rated output ($EP = 60.0\text{ kW}$), village demand drops to $P_{\text{consumer}} = 21.5\text{ kW}$. Find the three-phase dump current $I_{\text{dump}}$ (A) and the wye per-phase ballast resistance $R_{\text{ph}}$ ($\Omega$).
> **Hint**
>
> $P_{\text{dump}} = EP - P_{\text{consumer}}$, $I_{\text{dump}} = P_{\text{dump}}/(\sqrt{3}V_{LL})$, and $R_{\text{ph}} = V_{LL}^2/(1.15\,EP)$.
>
> **Work**
>
> $P_{\text{dump}} = 60.0 - 21.5 = 38.50\text{ kW}$, $I_{\text{dump}} = 38.50 \times 10^3 / (\sqrt{3} \times 400) = 55.57\text{ A}$. Rated ballast is $P_{\text{ballast}} = 1.15(60.0) = 69.00\text{ kW}$, giving $R_{\text{ph}} = 400^2 / (69.00 \times 10^3) = 2.32\ \Omega$.
>
> **Answer:** $I_dump = 55.57$ A; $R_ph = 2.319$ ohm

### MGBOP3

A binary geothermal ORC plant receives $\dot{m}_{\text{geo}} = 120.0\text{ kg/s}$ of pressurized brine at $T_{\text{geo,in}} = 175.0^\circ\text{C}$ ($c_{p,\text{geo}} = 4.25\text{ kJ/kg}\cdot\text{K}$). Isopentane evaporates at $T_{\text{evap}} = 115.0^\circ\text{C}$ with pinch-point difference $\Delta T_{\text{pp}} = 8.0^\circ\text{C}$. Working-fluid properties are $h_{4f} = 185.0\text{ kJ/kg}$, $h_1 = 450.0\text{ kJ/kg}$, $h_{2s} = 386.5\text{ kJ/kg}$, $h_3 = 22.5\text{ kJ/kg}$, and feed pump work $w_p = 1.4\text{ kJ/kg}$. Take $\eta_t = 0.86$, $\eta_g = 0.95$, auxiliary fan and brine pump load $\dot{W}_{\text{aux}} = 250\text{ kW}$, and ambient dead state $T_0 = 25.0^\circ\text{C}$ ($298.15\text{ K}$).

> [!question]- Part 1. Find the working-fluid mass flow rate $\dot{m}_{\text{wf}}$ (kg/s) and brine reinjection temperature $T_{\text{geo,out}}$ ($^\circ\text{C}$).
> **Hint**
>
> Set $T_{\text{geo,pp}} = T_{\text{evap}} + \Delta T_{\text{pp}}$, solve the vaporizer for $\dot{m}_{\text{wf}}$, then solve the preheater with $h_4 = h_3 + w_p$.
>
> **Work**
>
> $T_{\text{geo,pp}} = 123.0^\circ\text{C}$, $\dot{Q}_{\text{vap}} = 26,520.0\text{ kW}$, $\dot{m}_{\text{wf}} = 26,520.0/(450.0 - 185.0) = 100.08\text{ kg/s}$. With $h_4 = 23.9\text{ kJ/kg}$, $\dot{Q}_{\text{pre}} = 16,122.2\text{ kW}$, giving $T_{\text{geo,out}} = 91.39^\circ\text{C}$.
>
> **Answer:** $m_wf = 100.08$ kg/s; $T_geo,out = 91.39$ deg C

> [!question]- Part 2. Find the net electrical power output $\dot{W}_{\text{net}}$ (kW) and Second-Law utilization efficiency $\eta_{\text{II}}$ (%).
> **Hint**
>
> $\dot{W}_{\text{net}} = \dot{m}_{\text{wf}}\eta_t(h_1 - h_{2s})\eta_g - \dot{m}_{\text{wf}}w_p - \dot{W}_{\text{aux}}$, and convert $T_{\text{geo,in}}$ to Kelvin for $e_{\text{geo}}$.
>
> **Work**
>
> $\dot{W}_t = 5,465.1\text{ kW}$, $\dot{W}_p = 140.1\text{ kW}$, so $\dot{W}_{\text{net}} = 4,801.8\text{ kW}$. With $T_{\text{in}} = 448.15\text{ K}$, $e_{\text{geo}} = 121.10\text{ kJ/kg}$, $\dot{E}_{\text{geo}} = 14,532.2\text{ kW}$, and $\eta_{\text{II}} = 33.04\%$.
>
> **Answer:** $W_net = 4,801.8$ kW; $eta_II = 33.04$ %

### MGBOP4

Dry sugarcane bagasse has ultimate mass analysis $C = 45.0\%$, $H = 6.2\%$, $O = 41.0\%$, $S = 0.1\%$ (balance N and ash) and dry higher heating value $\text{HHV}_d = 17.60\text{ MJ/kg}$. As received from the mill, its wet-basis moisture content is $M_{\text{ar}} = 52.0\%$, and it burns in a stoker boiler with $30\%$ excess air ($h_{fg} = 2.442\text{ MJ/kg}$ at $25^\circ\text{C}$).

> [!question]- Part 1. Find the as-received higher heating value $\text{HHV}_{\text{ar}}$ and lower heating value $\text{LHV}_{\text{ar}}$ (MJ/kg).
> **Hint**
>
> Multiply $\text{HHV}_d$ and $H_d$ by $(1 - M_{\text{ar}})$, then subtract $2.442(9 H_{\text{ar}} + M_{\text{ar}})$.
>
> **Work**
>
> $1 - M_{\text{ar}} = 0.480$, $H_{\text{ar}} = 0.0298$, $\text{HHV}_{\text{ar}} = (17.60)(0.480) = 8.448\text{ MJ/kg}$, and $\text{LHV}_{\text{ar}} = 8.448 - 2.442(9 \times 0.0298 + 0.52) = 6.524\text{ MJ/kg}$.
>
> **Answer:** $HHV_ar = 8.448$ MJ/kg; $LHV_ar = 6.524$ MJ/kg

> [!question]- Part 2. Find the actual combustion air required $W_{aa,\text{ar}}$ (kg air/kg as-received fuel).
> **Hint**
>
> Compute $W_{ta,\text{ar}} = 11.5 C_{\text{ar}} + 34.5(H_{\text{ar}} - O_{\text{ar}}/8) + 4.3 S_{\text{ar}}$, then multiply by $(1 + \text{excess air})$.
>
> **Work**
>
> $W_{ta,\text{ar}} = 11.5(0.2160) + 34.5(0.0298 - 0.1968/8) + 4.3(0.00048) = 2.664\text{ kg/kg}$, so $W_{aa,\text{ar}} = (2.664)(1 + 0.30) = 3.463\text{ kg air/kg fuel}$.
>
> **Answer:** $W_aa,ar = 3.463$ kg/kg

### MGBOP5

A $1750$-head commercial swine farm collects $4.0\text{ kg/day}$ of fresh manure per hog ($TS = 20\%$ of manure, $VS = 80\%$ of $TS$). Manure is diluted $1:1$ by mass with washdown water (slurry density $\rho_s = 1{,}020\text{ kg/m}^3$) and fed to a mesophilic anaerobic digester ($\text{HRT} = 20\text{ days}$, $80\%$ active liquid fill). Specific biogas yield is $Y_{\text{bg}} = 0.42\text{ Nm}^3/\text{kg }VS$ containing $62\%\ \text{CH}_4$ ($\text{LHV}_{\text{CH}_4} = 35.8\text{ MJ/Nm}^3$), feeding a continuous gas engine-generator at $\eta_{eg} = 32\%$.

> [!question]- Part 1. Find the daily biogas volume $\dot{V}_{\text{biogas}}$ ($\text{Nm}^3/\text{day}$) and continuous electrical power output $P_{\text{elec}}$ (kW).
> **Hint**
>
> $VS = m_{\text{manure}} \cdot TS \cdot VS_{\text{frac}}$, $\dot{V}_{\text{biogas}} = VS \cdot Y_{\text{bg}}$, and divide daily energy (kJ/day) by $86{,}400\text{ s/day}$.
>
> **Work**
>
> $m_{\text{manure}} = 7,000\text{ kg/day}$, $VS = 1,120.0\text{ kg/day}$, $\dot{V}_{\text{biogas}} = 470.4\text{ Nm}^3/\text{day}$. With $\text{LHV}_{\text{bg}} = 22.20\text{ MJ/Nm}^3$, $P_{\text{th}} = 120.84\text{ kW}$, and $P_{\text{elec}} = 38.67\text{ kW}$.
>
> **Answer:** $V_biogas = 470.4$ Nm^3/day; $P_elec = 38.67$ kW

> [!question]- Part 2. Find the required total digester volume $V_{\text{total}}$ ($\text{m}^3$).
> **Hint**
>
> With $1:1$ dilution, $m_{\text{slurry}} = 2 m_{\text{manure}}$, $Q_{\text{slurry}} = m_{\text{slurry}}/\rho_s$, and $V_{\text{total}} = Q_{\text{slurry}} \cdot \text{HRT} / f_{\text{fill}}$.
>
> **Work**
>
> $Q_{\text{slurry}} = 2(7,000)/1{,}020 = 13.73\text{ m}^3/\text{day}$, so $V_{\text{total}} = (13.73)(20)/(0.80) = 343.1\text{ m}^3$.
>
> **Answer:** $V_total = 343.1$ m^3

### MGBOP6

An air-blown downdraft wood-chip gasifier feeds $\dot{m}_{\text{bio}} = 260\text{ kg/h}$ of dry chips ($\text{LHV}_{\text{bio}} = 17.2\text{ MJ/kg}$, $(A/F)_s = 5.80\text{ kg/kg}$) with actual air supply $\dot{m}_{\text{air}} = 362\text{ kg/h}$. It produces $\dot{V}_{\text{gas}} = 624\text{ Nm}^3/\text{h}$ of dry producer gas with $20.0\%\ \text{CO}$, $15.0\%\ \text{H}_2$, and $3.0\%\ \text{CH}_4$ (balance $\text{CO}_2$ and $\text{N}_2$). The cleaned gas drives an IC engine-generator with $\eta_{eg} = 26\%$.

> [!question]- Part 1. Find the Equivalence Ratio $\text{ER}$ and the dry producer gas lower heating value $\text{LHV}_{\text{gas}}$ ($\text{MJ/Nm}^3$).
> **Hint**
>
> $\text{ER} = (\dot{m}_{\text{air}}/\dot{m}_{\text{bio}})/(A/F)_s$ and $\text{LHV}_{\text{gas}} = 12.63 y_{\text{CO}} + 10.78 y_{\text{H}_2} + 35.80 y_{\text{CH}_4}$.
>
> **Work**
>
> $(A/F)_{\text{actual}} = 362/260 = 1.392$, so $\text{ER} = 1.392/5.80 = 0.240$. $\text{LHV}_{\text{gas}} = 0.200(12.63) + 0.150(10.78) + 0.030(35.80) = 5.217\text{ MJ/Nm}^3$.
>
> **Answer:** $ER = 0.2401$; $LHV_gas = 5.217$ MJ/Nm^3

> [!question]- Part 2. Find the Cold Gas Efficiency $\eta_{\text{cg}}$ (%) and electrical power output $P_{\text{elec}}$ (kW).
> **Hint**
>
> Convert hourly rates to kW by dividing by $3{,}600\text{ s/h}$; $\eta_{\text{cg}} = \dot{Q}_{\text{gas}}/\dot{Q}_{\text{bio}}$ and $P_{\text{elec}} = \dot{Q}_{\text{gas}}\eta_{eg}$.
>
> **Work**
>
> $\dot{Q}_{\text{bio}} = 1,242.2\text{ kW}$, $\dot{Q}_{\text{gas}} = 904.3\text{ kW}$, giving $\eta_{\text{cg}} = 72.80\%$ and $P_{\text{elec}} = (904.3)(0.26) = 235.1\text{ kW}$.
>
> **Answer:** $eta_cg = 72.80$ %; $P_elec = 235.1$ kW

### MGBOP7

A marine-energy assessment in Eastern Visayas evaluates two resources using seawater density $\rho_{\text{sw}} = 1{,}025\text{ kg/m}^3$ and $g = 9.81\text{ m/s}^2$: (1) a tidal stream turbine with rotor diameter $D = 14.0\text{ m}$ in a $V = 1.90\text{ m/s}$ current ($C_p = 0.44$, $\eta_{\text{dt}} = 0.88$); and (2) an irregular deep-water wave site with significant wave height $H_s = 2.80\text{ m}$ and energy period $T_e = 7.5\text{ s}$, using a WEC with capture width $B_{\text{cap}} = 20.0\text{ m}$ and efficiency $\eta_{\text{wec}} = 0.45$.

> [!question]- Part 1. Find the tidal stream turbine electrical output $P_{\text{elec}}$ (kW) and the equivalent sea-level wind speed $V_{\text{wind,eq}}$ (m/s, $\rho_{\text{air}} = 1.225\text{ kg/m}^3$) carrying the same kinetic power density.
> **Hint**
>
> $P_{\text{elec}} = \frac{1}{2}\rho_{\text{sw}}(\pi D^2/4)V^3 C_p \eta_{\text{dt}}$ and $V_{\text{wind,eq}} = V(\rho_{\text{sw}}/\rho_{\text{air}})^{1/3}$.
>
> **Work**
>
> $A = 153.94\text{ m}^2$, $P_{\text{elec}} = 209.5\text{ kW}$, and $V_{\text{wind,eq}} = 1.90(1{,}025/1.225)^{1/3} = 17.90\text{ m/s}$.
>
> **Answer:** $P_elec = 209.5$ kW; $V_wind,eq = 17.90$ m/s

> [!question]- Part 2. Find the irregular deep-water wave power flux $J$ (kW/m) and the WEC electrical output $P_{\text{wec}}$ (kW).
> **Hint**
>
> $J = (\rho_{\text{sw}} g^2 / (64\pi)) H_s^2 T_e / 1{,}000$ (kW/m) and $P_{\text{wec}} = J B_{\text{cap}} \eta_{\text{wec}}$.
>
> **Work**
>
> $\lambda = 87.8\text{ m}$, $c_g = 5.85\text{ m/s}$, $J = 28.85\text{ kW/m}$, and $P_{\text{wec}} = (28.85)(20.0)(0.45) = 259.6\text{ kW}$.
>
> **Answer:** $J = 28.85$ kW/m; $P_wec = 259.6$ kW

### MGBOP8

A $6.0\text{ MW}_e$ (gross) closed-cycle ammonia OTEC plant operates between warm surface seawater at $T_H = 26.5^\circ\text{C}$ (temperature drop $\Delta T_w = 3.5^\circ\text{C}$) and cold deep seawater at $T_C = 4.5^\circ\text{C}$ (temperature rise $\Delta T_c = 3.5^\circ\text{C}$), with $c_{p,\text{sw}} = 4.00\text{ kJ/kg}\cdot\text{K}$ and $\rho_{\text{sw}} = 1{,}025\text{ kg/m}^3$. Gross cycle efficiency is $\eta_{\text{gross}} = 3.0\%$ and parasitic pumping consumes $30\%$ of gross electrical power.

> [!question]- Part 1. Find the Carnot efficiency $\eta_C$ (%) and evaporator heat duty $\dot{Q}_{\text{evap}}$ ($\text{MW}_{\text{th}}$).
> **Hint**
>
> Convert $T_H$ and $T_C$ to Kelvin for $\eta_C = 1 - T_C/T_H$, and compute $\dot{Q}_{\text{evap}} = P_{\text{gross}}/\eta_{\text{gross}}$.
>
> **Work**
>
> $\eta_C = 1 - (4.5 + 273.15)/(26.5 + 273.15) = 7.34\%$, and $\dot{Q}_{\text{evap}} = 6.0 / 0.030 = 200.00\text{ MW}_{\text{th}}$.
>
> **Answer:** $eta_C = 7.342$ %; $Q_evap = 200.00$ MW

> [!question]- Part 2. Find the cold deep seawater volumetric flow rate $Q_{\text{cold}}$ ($\text{m}^3/\text{s}$) and net plant thermal efficiency $\eta_{\text{net}}$ (%).
> **Hint**
>
> $\dot{Q}_{\text{cond}} = \dot{Q}_{\text{evap}} - P_{\text{gross}}$, $\dot{m}_{\text{cold}} = \dot{Q}_{\text{cond}}/(c_{p,\text{sw}}\Delta T_c)$, $Q_{\text{cold}} = \dot{m}_{\text{cold}}/\rho_{\text{sw}}$, and $\eta_{\text{net}} = P_{\text{net}}/\dot{Q}_{\text{evap}}$.
>
> **Work**
>
> $\dot{Q}_{\text{cond}} = 194.00\text{ MW}_{\text{th}}$, $\dot{m}_{\text{cold}} = 13,857\text{ kg/s}$, $Q_{\text{cold}} = 13.52\text{ m}^3/\text{s}$. $P_{\text{net}} = 4.20\text{ MW}_e$, giving $\eta_{\text{net}} = 2.10\%$.
>
> **Answer:** $Q_cold = 13.52$ m^3/s; $eta_net = 2.100$ %


## Terms

> [!question]- MGBOT1. Flow Duration Curve (FDC) and environmental (compensation) flow
> An FDC plots stream discharge $Q$ against percentage of time equaled or exceeded ($Q_{80}$, $Q_{95}$). Environmental flow $Q_{\text{env}}$ is the minimum discharge left in the natural riverbed (typically $10\%$ of mean annual flow or $Q_{95}$) that must be subtracted from river flow to get turbine design flow.

> [!question]- MGBOT2. Banki-Michell cross-flow turbine
> A double-pass cylindrical drum impulse turbine suited to $5$ to $100\text{ m}$ head where the water jet passes radially inward then outward through curved blades. Splitting its inlet nozzle into $1/3$ and $2/3$ cells holds efficiency above $75\%$ down to $30\%$ dry-season flow.

> [!question]- MGBOT3. Electronic Load Controller (ELC) and ballast (dump) load
> An off-grid micro-hydro governor that keeps turbine flow wide open and diverts unused electrical power into a resistive heater bank ($P_{\text{consumer}} + P_{\text{dump}} = P_{\text{gen}}$), locking frequency at $60\text{ Hz}$ without water-hammer transients.

> [!question]- MGBOT4. Dry working fluid (in a binary geothermal ORC)
> An organic fluid (such as isopentane or R245fa) whose saturated vapor curve on a $T$-$s$ diagram has a positive slope ($dT/ds > 0$), so expanding saturated vapor exits in the superheated region without forming blade-eroding liquid droplets.

> [!question]- MGBOT5. Pinch-point temperature difference ($\Delta T_{\text{pp}}$) and silica-scaling floor
> $\Delta T_{\text{pp}} = T_{\text{geo,pp}} - T_{\text{evap}}$ (typically $5$ to $10^\circ\text{C}$) is the closest temperature approach between cooling brine and boiling organic fluid at the vaporizer bubble point. The silica-scaling floor ($70$ to $90^\circ\text{C}$) is the minimum brine reinjection temperature needed to prevent amorphous $\text{SiO}_2$ fouling.

> [!question]- MGBOT6. Enhanced Geothermal Systems (EGS)
> Deep hot crystalline rock ($3$ to $5\text{ km}$, $150$ to $250^\circ\text{C}$) lacking natural permeability or water, engineered by high-pressure hydraulic stimulation to open fractures for closed-loop water circulation feeding a surface binary ORC plant.

> [!question]- MGBOT7. Anaerobic digestion (four stages and mesophilic regime)
> Oxygen-free bacterial breakdown of wet organic waste through hydrolysis, acidogenesis, acetogenesis, and methanogenesis to produce $55$ to $65\%\ \text{CH}_4$ biogas. Mesophilic operation runs at $35$ to $40^\circ\text{C}$ ($\text{HRT} = 20$ to $30\text{ days}$, optimal $\text{C/N} = 20:1$ to $30:1$).

> [!question]- MGBOT8. Downdraft (co-current) biomass gasifier
> A fixed-bed gasifier where biomass and gas both move downward through drying, pyrolysis, a $900$ to $1{,}200^\circ\text{C}$ oxidation throat, and a reduction zone; passing pyrolysis vapors through the hot throat thermally cracks heavy tars, making it suitable for IC engines.

> [!question]- MGBOT9. Transesterification and Coconut Methyl Ester (CME)
> The alkaline-catalyzed reaction of vegetable oil triglycerides with methanol ($\text{NaOH}$ or $\text{KOH}$ at $55$ to $65^\circ\text{C}$) yielding biodiesel (FAME) and glycerol while cutting viscosity roughly tenfold. In the Philippines under RA 9367, CME is the mandated diesel biodiesel blend alongside E10 bioethanol in gasoline.

> [!question]- MGBOT10. Oscillating Water Column (OWC) and Wells turbine
> A partially submerged coastal wave chamber where rising and falling water compresses and decompresses trapped air through a Wells turbine, a symmetrical-airfoil air turbine that rotates in the same direction regardless of reversing airflow.


## Theory check

> [!question]- MGBOC1. Why do off-grid micro-hydro plants use an ELC with a ballast heater instead of a fast mechanical gate governor?
> Fast gate closure on a long penstock causes destructive Joukowsky water-hammer surges ($\Delta p_J = \rho a \Delta v$), and mechanical governors are costly to maintain in remote villages. An ELC holds total electrical load constant at wide-open turbine flow, keeping $60\text{ Hz}$ with zero hydraulic transient.

> [!question]- MGBOC2. Why does a 2-cell Banki-Michell cross-flow turbine outperform a Pump-as-Turbine (PAT) on a monsoon-driven Philippine stream?
> A PAT has fixed impeller geometry, so its efficiency plunges below $70\%$ rated flow. A 2-cell cross-flow runner closes one of its $1/3$ and $2/3$ nozzle compartments during dry months, maintaining over $75\%$ efficiency down to $30$ to $40\%$ flow.

> [!question]- MGBOC3. Why does a binary ORC replace single-flash steam plants for geothermal reservoirs below $180^\circ\text{C}$?
> Flashing liquid brine below $170^\circ\text{C}$ yields a tiny steam fraction ($x < 10\%$) at low pressure, wasting over $90\%$ of the brine mass and exposing turbines to corrosive non-condensable gases. A binary ORC keeps pressurized brine in a closed tube loop and vaporizes a high-density organic fluid instead.

> [!question]- MGBOC4. Why must you solve a binary ORC from the pinch point first rather than picking an arbitrary brine reinjection temperature?
> Choosing $T_{\text{geo,out}}$ arbitrarily can silently force $T_{\text{geo,pp}} < T_{\text{evap}}$ inside the heat exchanger (violating the Second Law) or drop brine below the $70$ to $90^\circ\text{C}$ amorphous silica saturation floor, fouling tubes and plugging reinjection wells.

> [!question]- MGBOC5. Why is the as-received $\text{LHV}_{\text{ar}}$ of wet bagasse much lower than $\text{HHV}_d (1 - M_{\text{ar}})$?
> Multiplying by $(1 - M_{\text{ar}})$ only accounts for moisture diluting dry combustible mass (giving $\text{HHV}_{\text{ar}}$). $\text{LHV}_{\text{ar}}$ also deducts the $2.442\text{ MJ/kg}$ latent heat required to vaporize both free moisture $M_{\text{ar}}$ and combustion water $9 H_{\text{ar}}$.

> [!question]- MGBOC6. What happens inside an air-blown biomass gasifier if Equivalence Ratio $\text{ER}$ rises from $0.28$ to $0.65$, and how does $\text{ER}$ relate to combustion $\phi$?
> Extra oxygen burns combustible $\text{CO}$ and $\text{H}_2$ into inert $\text{CO}_2$ and $\text{H}_2\text{O}$ while adding $\text{N}_2$ dilution, raising bed temperature but sharply lowering syngas LHV and Cold Gas Efficiency. Gasifier $\text{ER} = (A/F)_{\text{act}}/(A/F)_s$ is the reciprocal of combustion equivalence ratio $\phi = 1/\text{ER}$.

> [!question]- MGBOC7. Why does raw biogas need $\text{H}_2\text{S}$ scrubbing before entering an IC engine, and why is an optimal C/N ratio of $20:1$ to $30:1$ required?
> Raw biogas contains $500$ to $3{,}000\text{ ppm}$ $\text{H}_2\text{S}$, which burns to sulfuric acid ($\text{H}_2\text{SO}_4$) and corrodes piston rings and cylinder liners. Too high a C/N starves bacteria of nitrogen, while too low a C/N releases toxic free ammonia ($\text{NH}_3$) that kills methanogens.

> [!question]- MGBOC8. Why does a $2.6\text{ m/s}$ tidal stream carry the same kinetic power density as a $24.5\text{ m/s}$ wind, and why is OTEC net efficiency only $2.0$ to $2.5\%$?
> Seawater ($1{,}025\text{ kg/m}^3$) is $836\times$ denser than air ($1.225\text{ kg/m}^3$), so $V_{\text{wind}}/V_{\text{tide}} = 836^{1/3} \approx 9.42$. For OTEC, a $22^\circ\text{C}$ tropical thermocline caps Carnot efficiency near $7.3\%$, heat-exchanger pinch drops gross efficiency to $3.0$ to $3.5\%$, and pumping massive flows up a $1{,}000\text{ m}$ cold-water pipe consumes $20$ to $30\%$ of gross output.
