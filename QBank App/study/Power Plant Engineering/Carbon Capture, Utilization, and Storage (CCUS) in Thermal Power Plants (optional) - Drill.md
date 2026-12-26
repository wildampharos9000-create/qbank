---
type: drill-set
generated: drill_to_md
drill: ppe-ccus
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional)"
companion: "[[Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional)]]"
tags:
  - drill
---
# Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional)]].

## Formulas from memory

> [!question]- F1. Minimum isothermal separation work $w_{\min}$ (kJ/kmol $\text{CO}_2$) for an ideal gas mixture at ambient temperature $T_0$ with feed mole fraction $y_0$, capture fraction $\eta_c$, vent mole fraction $y_{\text{vent}}$, and pure product ($y_p = 1$).
> $$w_{\min} = \frac{R_u T_0}{\eta_c y_0}\left[\left(y_0 \ln y_0 + (1-y_0)\ln(1-y_0)\right) - (1 - \eta_c y_0)\left(y_{\text{vent}}\ln y_{\text{vent}} + (1-y_{\text{vent}})\ln(1-y_{\text{vent}})\right)\right]$$
> where $y_{\text{vent}} = \dfrac{(1-\eta_c)y_0}{1 - \eta_c y_0}$ and $R_u = 8.3145\ \text{kJ/(kmol}\cdot\text{K)}$. Divide by $M_{\text{CO}_2} = 44.01\ \text{kg/kmol}$ for $\text{kJ/kg}\ \text{CO}_2$.

> [!question]- F2. Reboiler steam extraction mass flow $\dot{m}_{s,\text{ext}}$, lost steam-turbine power $\Delta \dot{W}_{\text{steam}}$, and Power Loss Factor (PLF) for an amine capture unit.
> $$\dot{Q}_{\text{reb}} = \dot{m}_{\text{CO}_2,\text{cap}}\, q_{\text{reb}}, \qquad \dot{m}_{s,\text{ext}} = \frac{\dot{Q}_{\text{reb}}}{h_{\text{ext}} - h_{\text{reb,out}}}$$
> $$\Delta \dot{W}_{\text{steam}} = \dot{m}_{s,\text{ext}}(h_{\text{ext}} - h_{\text{LP,out}})\,\eta_{\text{mg}}, \qquad \text{PLF} = \frac{\Delta \dot{W}_{\text{steam}}}{\dot{Q}_{\text{reb}}}$$ (typically $0.20\text{ to }0.26\ \text{MW}_e/\text{MW}_{\text{th}}$ for IP/LP crossover extraction).

> [!question]- F3. Net plant efficiency with capture $e_{\text{CCS}}$, efficiency penalty $\Delta e$, and relative fuel (energy) penalty $F_{\text{pen}}$ at constant fuel input.
> $$\dot{W}_{\text{CCS}} = \dot{W}_{\text{ref}} - (\Delta \dot{W}_{\text{steam}} + \dot{W}_{\text{comp}} + \dot{W}_{\text{aux}}), \qquad e_{\text{CCS}} = \frac{\dot{W}_{\text{CCS}}}{\dot{Q}_{\text{fuel}}}$$
> $$\Delta e = e_{\text{ref}} - e_{\text{CCS}} \text{ (percentage points)}, \qquad F_{\text{pen}} = \frac{e_{\text{ref}}}{e_{\text{CCS}}} - 1$$

> [!question]- F4. Specific emissions $E_{\text{ref}}$ and $E_{\text{CCS}}$, $\text{CO}_2$ captured per net MWh ($C_{\text{cap}}$), and $\text{CO}_2$ avoided per net MWh ($C_{\text{avoid}}$).
> $$E_{\text{ref}} = \frac{3.6\,\text{EF}}{e_{\text{ref}}}, \qquad E_{\text{CCS}} = \frac{3.6\,\text{EF}(1 - \eta_c)}{e_{\text{CCS}}}, \qquad C_{\text{cap}} = \frac{3.6\,\text{EF}\,\eta_c}{e_{\text{CCS}}}, \qquad C_{\text{avoid}} = E_{\text{ref}} - E_{\text{CCS}}$$
> (with $\text{EF}$ in $\text{kg}\ \text{CO}_2/\text{MJ}_{\text{th}}$ and $e$ as a decimal, giving $\text{t}\ \text{CO}_2/\text{MWh}$).

> [!question]- F5. Cost of $\text{CO}_2$ captured and Cost of $\text{CO}_2$ avoided ($\text{USD/t}\ \text{CO}_2$) from reference and CCS levelized costs of electricity (LCOE).
> $$\text{Cost}_{\text{captured}} = \frac{\text{LCOE}_{\text{CCS}} - \text{LCOE}_{\text{ref}}}{C_{\text{cap}}}, \qquad \text{Cost}_{\text{avoided}} = \frac{\text{LCOE}_{\text{CCS}} - \text{LCOE}_{\text{ref}}}{E_{\text{ref}} - E_{\text{CCS}}}$$
> Because $E_{\text{ref}} - E_{\text{CCS}} < C_{\text{cap}}$ (due to extra fuel burned per net MWh), $\text{Cost}_{\text{avoided}}$ is always higher than $\text{Cost}_{\text{captured}}$.

> [!question]- F6. Specific work of $N$-stage intercooled gas compression (equal pressure ratio $r_p$) plus dense-phase liquid pumping for supercritical $\text{CO}_2$.
> $$r_p = \left(\frac{P_{\text{crit,out}}}{P_1}\right)^{1/N}, \qquad w_{\text{comp}} = \frac{N}{\eta_s}\left(\frac{k}{k-1}\right)Z R_{\text{CO}_2} T_1 \left(r_p^{(k-1)/k} - 1\right)$$
> $$w_{\text{pump}} = \frac{P_{\text{pipe}} - P_{\text{crit,out}}}{\rho_{\text{dense}}\,\eta_p}, \qquad w_{\text{total}} = w_{\text{comp}} + w_{\text{pump}}$$
> with $R_{\text{CO}_2} = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$. Divide $\text{kJ/kg}$ by $3.6$ for $\text{kWh/t}\ \text{CO}_2$.


## Problems with fresh numbers

### P1. Minimum separation work and second-law efficiency

A thermal power plant exhausts dry flue gas containing $6\%$ $\text{CO}_2$ by mole. A capture system separates $95\%$ of the $\text{CO}_2$ as a pure stream ($y_p = 1.0$) at ambient temperature $T_0 = 303.15\ \text{K}$. The actual amine reboiler uses $q_{\text{reb}} = 3,800\ \text{kJ}_{\text{th}}/\text{kg}\ \text{CO}_2$ with a steam Power Loss Factor $\text{PLF} = 0.24$.

> [!question]- Part 1. Find the $\text{CO}_2$ mole fraction in the vented gas $y_{\text{vent}}$ and the minimum isothermal separation work $w_{\min}$ in $\text{kJ/kg}\ \text{CO}_2$.
> **Hint**
>
> Compute $y_{\text{vent}} = (1 - \eta_c)y_0 / (1 - \eta_c y_0)$ first, then apply the Gibbs free energy of mixing formula and divide by $44.01\ \text{kg/kmol}$.
>
> **Work**
>
> $y_{\text{vent}} = \dfrac{(1 - 0.95)(0.06)}{1 - (0.95)(0.06)} = 0.00318$.
> $w_{\min} = \dfrac{8.3145(303.15)}{(0.95)(0.06)}\left[(-0.22697) - (1 - 0.95\cdot0.06)(-0.02147)\right] = -9,141.20\ \text{kJ/kmol}$.
> Dividing by $44.01\ \text{kg/kmol}$ gives $w_{\min} = -207.71\ \text{kJ/kg}\ \text{CO}_2$.
>
> **Answer:** $y_vent = 0.003181$; $w_min = -207.71$ kJ/kg CO2

> [!question]- Part 2. Find the equivalent electrical separation work $w_{\text{eq,sep}}$ ($\text{kJ}_e/\text{kg}\ \text{CO}_2$) and the second-law separation efficiency $\eta_{\text{II}}$ (%).
> **Hint**
>
> Multiply $q_{\text{reb}}$ by $\text{PLF}$, then take $w_{\min} / w_{\text{eq,sep}}$.
>
> **Work**
>
> $w_{\text{eq,sep}} = q_{\text{reb}} \cdot \text{PLF} = 3,800 \times 0.24 = 912.0\ \text{kJ}_e/\text{kg}\ \text{CO}_2$.
> $\eta_{\text{II}} = \dfrac{-207.71}{912.0} \times 100\% = -22.77\%$.
>
> **Answer:** $w_eq,sep = 912.0$ kJ_e/kg CO2; $eta_II = -22.77$ %

### P2. Post-combustion coal plant steam extraction and derating

A $600\ \text{MW}_e$ coal-fired steam plant operates at net efficiency $e_{\text{ref}} = 40\%$ (HHV) burning coal with $\text{EF} = 0.094\ \text{kg}\ \text{CO}_2/\text{MJ}_{\text{th}}$. An amine capture retrofit captures $90\%$ of the $\text{CO}_2$ at constant fuel input with reboiler duty $q_{\text{reb}} = 2.8\ \text{MJ}_{\text{th}}/\text{kg}\ \text{CO}_2$. Steam is extracted at the IP/LP crossover ($h_{\text{ext}} = 2,840\ \text{kJ/kg}$, condensate return $h_{\text{reb,out}} = 560\ \text{kJ/kg}$, LP exhaust $h_{\text{LP,out}} = 2,260\ \text{kJ/kg}$, $\eta_{\text{mg}} = 0.98$). Compression uses $0.36\ \text{MJ}_e/\text{kg}\ \text{CO}_2$ and capture auxiliaries use $0.08\ \text{MJ}_e/\text{kg}\ \text{CO}_2$.

> [!question]- Part 1. Calculate the reboiler heat duty $\dot{Q}_{\text{reb}}$ ($\text{MW}_{\text{th}}$), extracted steam flow $\dot{m}_{s,\text{ext}}$ (kg/s), and lost turbine power $\Delta \dot{W}_{\text{steam}}$ ($\text{MW}_e$).
> **Hint**
>
> Find $\dot{Q}_{\text{fuel}} = \dot{W}_{\text{ref}}/e_{\text{ref}}$, then $\dot{m}_{\text{CO}_2,\text{cap}} = \eta_c \cdot \text{EF} \cdot \dot{Q}_{\text{fuel}}$.
>
> **Work**
>
> $\dot{Q}_{\text{fuel}} = 600 / 0.40 = 1,500.00\ \text{MW}_{\text{th}}$, $\dot{m}_{\text{CO}_2,\text{cap}} = 1,500.00 \times 0.094 \times 0.90 = 126.90\ \text{kg/s}$.
> $\dot{Q}_{\text{reb}} = 126.90 \times 2.8 = 355.32\ \text{MW}_{\text{th}}$.
> $\dot{m}_{s,\text{ext}} = \dfrac{355.32 \times 1000}{2,840 - 560} = 155.84\ \text{kg/s}$.
> $\Delta \dot{W}_{\text{steam}} = 155.84(2,840 - 2,260)(0.98)/1000 = 88.58\ \text{MW}_e$.
>
> **Answer:** $Q_reb = 355.32$ MW_th; $m_s,ext = 155.84$ kg/s; $dW_steam = 88.58$ MW_e

> [!question]- Part 2. Find the net plant output $\dot{W}_{\text{CCS}}$ ($\text{MW}_e$), net efficiency $e_{\text{CCS}}$ (%), efficiency penalty $\Delta e$ (percentage points), and $\text{CO}_2$ avoided $C_{\text{avoid}}$ ($\text{t/MWh}$).
> **Hint**
>
> Subtract $\Delta \dot{W}_{\text{steam}} + \dot{W}_{\text{comp}} + \dot{W}_{\text{aux}}$ from $\dot{W}_{\text{ref}}$, then use $C_{\text{avoid}} = E_{\text{ref}} - E_{\text{CCS}}$.
>
> **Work**
>
> $\dot{W}_{\text{comp}} = 45.68\ \text{MW}_e$, $\dot{W}_{\text{aux}} = 10.15\ \text{MW}_e$, $\Delta \dot{W}_{\text{total}} = 144.42\ \text{MW}_e$.
> $\dot{W}_{\text{CCS}} = 600 - 144.42 = 455.58\ \text{MW}_e$, $e_{\text{CCS}} = 30.37\%$ ($\Delta e = 9.63\ \text{pts}$).
> $E_{\text{ref}} = 0.8460\ \text{t/MWh}$, $E_{\text{CCS}} = 0.1114\ \text{t/MWh}$, $C_{\text{avoid}} = 0.7346\ \text{t/MWh}$.
>
> **Answer:** $W_CCS = 455.58$ MW_e; $e_CCS = 30.37$ %; $C_avoid = 0.7346$ t/MWh

### P3. NGCC post-combustion capture penalty and fuel penalty

A $700\ \text{MW}_e$ natural gas combined cycle (NGCC) plant operates at net efficiency $e_{cc,\text{ref}} = 55\%$ (HHV) with natural gas emission factor $\text{EF} = 0.0503\ \text{kg}\ \text{CO}_2/\text{MJ}_{\text{th}}$. Adding $95\%$ post-combustion amine capture at constant fuel input imposes a total equivalent electrical penalty of $w_{\text{eq,tot}} = 1.45\ \text{MJ}_e/\text{kg}\ \text{CO}_2$ captured.

> [!question]- Part 1. Find the captured $\text{CO}_2$ mass flow ($\text{kg/s}$), total power penalty $\Delta \dot{W}_{\text{total}}$ ($\text{MW}_e$), and net efficiency with capture $e_{cc,\text{CCS}}$ (%).
> **Hint**
>
> Compute $\dot{Q}_{\text{fuel}} = \dot{W}_{\text{ref}} / e_{cc,\text{ref}}$, then $\dot{m}_{\text{CO}_2,\text{cap}}$ and $\Delta \dot{W}_{\text{total}} = \dot{m}_{\text{CO}_2,\text{cap}} \cdot w_{\text{eq,tot}}$.
>
> **Work**
>
> $\dot{Q}_{\text{fuel}} = 1,272.73\ \text{MW}_{\text{th}}$, $\dot{m}_{\text{CO}_2,\text{cap}} = 60.82\ \text{kg/s}$.
> $\Delta \dot{W}_{\text{total}} = 60.82 \times 1.45 = 88.19\ \text{MW}_e$, $\dot{W}_{\text{CCS}} = 611.81\ \text{MW}_e$.
> $e_{cc,\text{CCS}} = 48.07\%$ ($\Delta e = 6.93\ \text{percentage points}$).
>
> **Answer:** $m_CO2,cap = 60.82$ kg/s; $dW_total = 88.19$ MW_e; $e_cc,CCS = 48.07$ %

> [!question]- Part 2. Find the relative fuel penalty $F_{\text{pen}}$ (%) to maintain constant net output and the $\text{CO}_2$ avoided $C_{\text{avoid}}$ ($\text{t/MWh}$).
> **Hint**
>
> $F_{\text{pen}} = (e_{cc,\text{ref}}/e_{cc,\text{CCS}} - 1) \times 100\%$ and $C_{\text{avoid}} = E_{\text{ref}} - E_{\text{CCS}}$.
>
> **Work**
>
> $F_{\text{pen}} = (55 / 48.07 - 1) \times 100\% = 14.41\%$.
> $E_{\text{ref}} = 0.3292\ \text{t/MWh}$, $E_{\text{CCS}} = 0.0188\ \text{t/MWh}$, $C_{\text{avoid}} = 0.3104\ \text{t/MWh}$.
>
> **Answer:** $F_pen = 14.41$ %; $C_avoid = 0.3104$ t/MWh

### P4. CO2 compression, dense-phase pumping, and avoided vs captured cost

Dry $\text{CO}_2$ leaves a stripper at $P_1 = 0.16\ \text{MPa}$ and is compressed to $8.0\ \text{MPa}$ in $4$ equal-pressure-ratio intercooled stages (inlet $T_1 = 308.15\ \text{K}$, $k = 1.28$, $Z = 0.90$, $R_{\text{CO}_2} = 0.18892\ \text{kJ/(kg}\cdot\text{K)}$, $\eta_s = 0.80$), liquefied to $\rho = 750\ \text{kg/m}^3$, and pumped to $P_{\text{pipe}} = 12.0\ \text{MPa}$ ($\eta_p = 0.75$). In the plant economic model, adding CCUS raises LCOE by $\Delta\text{LCOE} = 36\ \text{USD/MWh}$ with $C_{\text{cap}} = 1.05\ \text{t/MWh}$ and $C_{\text{avoid}} = 0.74\ \text{t/MWh}$.

> [!question]- Part 1. Find the stage pressure ratio $r_p$, total compression plus pumping work $w_{\text{total}}$ in $\text{kJ/kg}\ \text{CO}_2$, and specific electrical work in $\text{kWh/t}\ \text{CO}_2$.
> **Hint**
>
> Compute $r_p = (8.0/P_1)^{1/4}$, then $w_{\text{comp}} = 4 w_{\text{stage,ideal}}/\eta_s$ and $w_{\text{pump}} = \Delta P / (\rho \eta_p)$ with $\Delta P$ in kPa.
>
> **Work**
>
> $r_p = (8.0 / 0.16)^{0.25} = 2.6591$, $w_{\text{comp}} = 285.68\ \text{kJ/kg}$, $w_{\text{pump}} = 7.11\ \text{kJ/kg}$.
> $w_{\text{total}} = 292.79\ \text{kJ/kg}\ \text{CO}_2 = 81.33\ \text{kWh/t}\ \text{CO}_2$.
>
> **Answer:** $r_p = 2.6591$; $w_total (kJ/kg) = 292.79$ kJ/kg; $w_total (kWh/t) = 81.33$ kWh/t CO2

> [!question]- Part 2. Find the cost of $\text{CO}_2$ captured and the cost of $\text{CO}_2$ avoided ($\text{USD/t}\ \text{CO}_2$).
> **Hint**
>
> Divide $\Delta\text{LCOE}$ by $C_{\text{cap}}$ for captured cost and by $C_{\text{avoid}}$ for avoided cost.
>
> **Work**
>
> $\text{Cost}_{\text{captured}} = 36 / 1.05 = 34.29\ \text{USD/t}\ \text{CO}_2$.
> $\text{Cost}_{\text{avoided}} = 36 / 0.74 = 48.65\ \text{USD/t}\ \text{CO}_2$.
>
> **Answer:** $Cost captured = 34.29$ USD/t CO2; $Cost avoided = 48.65$ USD/t CO2


## Terms

> [!question]- T1. Post-combustion, pre-combustion, and oxy-fuel capture: distinguish what is separated and where it happens.
> **Post-combustion** scrubs dilute $\text{CO}_2$ (4 to 14 mol %) from atmospheric flue gas after the boiler or HRSG using chemical amines. **Pre-combustion** gasifies fuel to syngas, shifts $\text{CO}$ to $\text{CO}_2$ via water-gas shift, and strips concentrated $\text{CO}_2$ (35 to 40 mol % at 2 to 4 MPa) before the gas turbine. **Oxy-fuel** separates $\text{O}_2$ from air before combustion so exhaust is nearly pure $\text{CO}_2 + \text{H}_2\text{O}$.

> [!question]- T2. Power Loss Factor (PLF) in steam-cycle capture integration.
> The lost steam-turbine electrical power per unit of reboiler thermal duty supplied by extracted steam: $\text{PLF} = \Delta \dot{W}_{\text{steam}} / \dot{Q}_{\text{reb}}$ ($\text{MW}_e/\text{MW}_{\text{th}}$). Typical values are **0.20 to 0.26** for IP/LP crossover extraction at 3 to 5 bar.

> [!question]- T3. Heat-stable salts (HSS) and why coal plants need $\text{SO}_2 < 10\ \text{ppmv}$ before the absorber.
> Acid gases like $\text{SO}_2$ react irreversibly with aqueous amines to form **heat-stable salts** that cannot be decomposed in the 120 °C reboiler, consuming active solvent and fouling heat exchangers. Coal units therefore pair wet FGD with a caustic polishing direct-contact cooler (DCC) upstream of the absorber.

> [!question]- T4. Allam-Fetvedt cycle.
> A semi-closed, direct-fired supercritical $\text{CO}_2$ ($\text{sCO}_2$) oxy-combustion Brayton cycle operating around 30 MPa and 1,150 °C with a multi-stream recuperator. Combustion water condenses out and a pipeline-pressure $\text{CO}_2$ slipstream is bled off directly without a chemical solvent unit.

> [!question]- T5. The four geological $\text{CO}_2$ trapping mechanisms in order of increasing security over time.
> 1. **Structural and stratigraphic trapping** (impermeable caprock seal, immediate). 2. **Residual (capillary) trapping** (disconnected $\text{CO}_2$ droplets locked in rock pores). 3. **Solubility trapping** ($\text{CO}_2$ dissolves into brine, forming denser brine that sinks). 4. **Mineral trapping** (dissolved $\text{CO}_2$ precipitates as solid carbonate minerals over centuries to millennia).


## Theory check

> [!question]- Q1. Why does NGCC flue gas (4 mol % $\text{CO}_2$) require ~45 % more minimum separation work per kg $\text{CO}_2$ than coal PC flue gas (13 mol % $\text{CO}_2$), yet NGCC suffers a smaller net efficiency penalty in percentage points?
> Higher dilution lowers $\text{CO}_2$ partial pressure, raising the Gibbs free energy of unmixing per kg $\text{CO}_2$ ($222$ vs. $153\ \text{kJ/kg}$). However, natural gas emits roughly half the $\text{CO}_2$ per MJ of fuel ($0.0503$ vs. $0.095\ \text{kg/MJ}$) and an NGCC runs at much higher base efficiency (~56 % vs. 40 %), so an NGCC captures less than half as much $\text{CO}_2$ per MWh of electricity.

> [!question]- Q2. Why is reboiler steam extracted at the IP/LP crossover (~3 to 5 bar) instead of throttling HP main steam from the boiler?
> The amine reboiler only needs saturated condensing steam at 130 to 140 °C (~3 bar). Throttling HP main steam wastes the entire work potential of the HP and IP turbines; extracting at the IP/LP crossover lets the steam generate HP and IP power first and sacrifices only the remaining LP expansion (~0.20 to 0.26 $\text{MW}_e/\text{MW}_{\text{th}}$).

> [!question]- Q3. Why do physical solvents (Selexol, Rectisol) work well in IGCC pre-combustion capture but fail in atmospheric PC post-combustion capture?
> Physical solvent capacity follows Henry's law and scales linearly with $\text{CO}_2$ partial pressure. Pressurized shifted syngas (2 to 4 MPa, 35 to 40 % $\text{CO}_2$) has a $\text{CO}_2$ partial pressure above 700 kPa, enabling pressure-swing release. Atmospheric PC flue gas has a $\text{CO}_2$ partial pressure of only 12 to 15 kPa, where physical solvents absorb almost nothing.

> [!question]- Q4. Why is the cost of $\text{CO}_2$ avoided always higher than the cost of $\text{CO}_2$ captured for a power plant?
> Because capture imposes an energy penalty, the CCS plant must burn more fuel per net MWh delivered. Part of the captured $\text{CO}_2$ merely offsets the extra fuel burned to run the capture unit itself, so net $\text{CO}_2$ avoided ($E_{\text{ref}} - E_{\text{CCS}}$) is smaller than total $\text{CO}_2$ captured ($C_{\text{cap}}$). Dividing the same $\Delta\text{LCOE}$ by a smaller denominator always gives a higher avoided cost.

> [!question]- Q5. Why do $\text{CO}_2$ compression trains cool and liquefy $\text{CO}_2$ near 8 MPa and pump it to 15 MPa instead of using gas compressor stages all the way?
> Above the critical point (7.38 MPa, 31.1 °C), cooled dense-phase $\text{CO}_2$ has a liquid-like density of 700 to 800 $\text{kg/m}^3$. Pumping an incompressible dense fluid requires $v\,\Delta P$, which is an order of magnitude less shaft work than compressing a compressible gas across the same pressure rise.
