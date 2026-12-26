---
type: drill-set
generated: drill_to_md
drill: comb-industrial-burners-solid-liquid-gas
area: Power and Industrial Plant Engineering (PIPE)
subject: Combustion Engineering
semester: 3rd Year - 2nd Semester
topic: "Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control"
companion: "[[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control - Reviewer]]"
tags:
  - drill
---
# Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control - Reviewer]].

## Formulas from memory

> [!question]- IBF1. Burner thermal input and full-load fuel mass flow rate from boiler heat output and thermal efficiency
> $$\dot{Q}_{\text{in}} = \frac{\dot{Q}_{\text{out}}}{\eta_b} = \dot{m}_f \cdot \text{HHV}, \qquad \dot{m}_f = \frac{\dot{Q}_{\text{in}}}{\text{HHV}}$$ with $\dot{Q}_{\text{in}}$ in $\text{kW}$, $\dot{m}_f$ in $\text{kg/s}$, and $\text{HHV}$ in $\text{kJ/kg}$.

> [!question]- IBF2. Burner turndown ratio ($\text{TDR}$)
> $$\text{TDR} = \frac{\dot{Q}_{\max}}{\dot{Q}_{\min}} = \frac{\dot{m}_{f,\max}}{\dot{m}_{f,\min}}$$ (dimensionless ratio, e.g., $4:1$ or $10:1$).

> [!question]- IBF3. Heating steam mass flow rate required by a heavy fuel-oil preheater
> $$\dot{m}_{\text{steam,pre}} = \frac{\dot{m}_f c_p (T_2 - T_1)}{\eta_{\text{pre}} h_{fg}}$$ with $\dot{m}_f$ in $\text{kg/s}$, $c_p$ in $\text{kJ/(kg}\cdot\text{K)}$, $T$ in $^\circ\text{C}$ or $\text{K}$, and $h_{fg}$ in $\text{kJ/kg}$.

> [!question]- IBF4. Subsonic gas burner orifice mass flow rate ($\Delta P / P_{\text{up}} < 0.2$)
> $$\dot{m}_g = C_d A_{\text{orif}} \sqrt{2 \rho_{\text{up}} \Delta P}$$ with $A_{\text{orif}}$ in $\text{m}^2$, $\rho_{\text{up}}$ in $\text{kg/m}^3$, and $\Delta P$ in $\text{Pa}$.

> [!question]- IBF5. Wobbe Index ($W_I$) for fuel-gas interchangeability
> $$W_I = \frac{\text{HHV}_v}{\sqrt{\text{SG}}}$$ in $\text{MJ/m}^3$, where $\text{HHV}_v$ is volumetric higher heating value and $\text{SG}$ is gas specific gravity relative to air.

> [!question]- IBF6. Grate heat release rate ($\text{GHRR}$) and furnace volumetric heat release rate ($\text{FVHRR}$)
> $$\text{GHRR} = \frac{\dot{m}_f \cdot \text{HHV}}{A_g} \ (\text{kW/m}^2), \qquad \text{FVHRR} = \frac{\dot{m}_f \cdot \text{HHV}}{V_f} \ (\text{kW/m}^3)$$

> [!question]- IBF7. Unburned carbon in stoker refuse per kg of coal fired (from coal ash fraction $a$ and refuse carbon fraction $c_r$)
> $$m_{\text{refuse}} = \frac{a}{1 - c_r}, \qquad m_c = c_r \cdot m_{\text{refuse}} = c_r \frac{a}{1 - c_r}$$ in $\text{kg C/kg coal}$.

> [!question]- IBF8. Stoker grate efficiency ($e_{\text{grate}}$)
> $$e_{\text{grate}} = 1 - \frac{m_c Q_c}{\text{HHV}}$$ where $m_c$ is unburned carbon per kg coal and $Q_c \approx 32{,}780\text{ kJ/kg}$ (or $33{,}820\text{ kJ/kg}$).

> [!question]- IBF9. Boiler and furnace efficiency ($e_{bf}$) accounting for unburned combustible in ash
> $$e_{bf} = \frac{\dot{m}_s (h_s - h_f)}{\dot{m}_f \text{HHV} - \dot{m}_{\text{ash}} Q_{\text{ash}}}$$

> [!question]- IBF10. Deutsch-Anderson equation and Specific Collection Area ($\text{SCA}$) for an electrostatic precipitator
> $$\eta = 1 - \exp\!\left(-\frac{w A}{Q}\right) = 1 - \exp(-w \cdot \text{SCA}), \qquad \text{SCA} = \frac{A}{Q} = -\frac{\ln(1 - \eta)}{w}$$ with $w$ in $\text{m/s}$, $A$ in $\text{m}^2$, and actual gas flow $Q$ in $\text{m}^3/\text{s}$.

> [!question]- IBF11. Wet limestone FGD raw limestone mass feed rate from molar $\text{SO}_2$ removed
> $$\dot{m}_{\text{ls}} = \dot{n}_{\text{SO}_2,\text{rem}} \left(\frac{\text{Ca}}{\text{S}}\right) \frac{100}{\text{purity}}$$ in $\text{kg/s}$, where $\dot{n}_{\text{SO}_2,\text{rem}} = \eta_{\text{FGD}} \dot{m}_{\text{SO}_2,\text{in}} / 64$ in $\text{kmol/s}$.

> [!question]- IBF12. Wet limestone FGD dry gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) production rate
> $$\dot{m}_{\text{gyp}} = \dot{n}_{\text{SO}_2,\text{rem}} (172)$$ in $\text{kg/s}$, using $1\text{ kmol}$ of dihydrate gypsum ($172\text{ kg/kmol}$) per $1\text{ kmol}$ of $\text{SO}_2$ removed.


## Problems with fresh numbers

### IBP1

A packaged water-tube industrial boiler produces 19000 kg/h of dry saturated steam ($h_g = 2,792.2\text{ kJ/kg}$) from feedwater with $h_f = 419.04\text{ kJ/kg}$ at a boiler thermal efficiency of 80%. It fires Grade 6 fuel oil (Bunker C) with $\text{HHV} = 43000\text{ kJ/kg}$ and $c_p = 1.95\text{ kJ/(kg}\cdot\text{K)}$. The burner modulates stably down to 21% of full load. Before atomization, the oil is preheated from 40 °C to 120 °C in a steam-coil heater using dry saturated steam ($h_{fg} = 2,144.3\text{ kJ/kg}$) at 95% heater efficiency.

> [!question]- Part 1. Find the full-load burner thermal input in MW and the full-load fuel mass flow rate in kg/h.
> **Hint**
>
> Convert steam rate to kg/s, compute $\dot{Q}_{\text{out}} = \dot{m}_s(h_g - h_f)$, divide by $\eta_b$ for $\dot{Q}_{\text{in}}$, then divide by HHV.
>
> **Work**
>
> $\dot{m}_s = 19000/3600 = 5.2778\text{ kg/s}$; $\dot{Q}_{\text{out}} = 5.2778(2,792.2 - 419.04) = 12,525.01\text{ kW}$; $\dot{Q}_{\text{in}} = 12,525.01/(80/100) = 15,656.26\text{ kW} = 15.656\text{ MW}$; $\dot{m}_{f,\max} = (15,656.26/43000)\times 3600 = 1,310.8\text{ kg/h}$.
>
> **Answer:** $Q_in = 15.656$ MW; $m_f,max = 1,310.8$ kg/h

> [!question]- Part 2. Find the minimum firing rate in MW and the required turndown ratio (TDR).
> **Hint**
>
> $\dot{Q}_{\min} = (\text{min load fraction})\dot{Q}_{\text{in}}$ and $\text{TDR} = \dot{Q}_{\text{in}}/\dot{Q}_{\min}$.
>
> **Work**
>
> $\dot{Q}_{\min} = (21/100)(15.656) = 3.288\text{ MW}$; $\text{TDR} = 100/21 = 4.76$.
>
> **Answer:** $Q_min = 3.288$ MW; $TDR = 4.762$

> [!question]- Part 3. Find the heating steam mass flow rate required by the oil preheater at full load in kg/h.
> **Hint**
>
> $\dot{m}_{\text{steam}} = \dot{m}_{f,\max} c_p (T_2 - T_1) / (\eta_{\text{pre}} h_{fg})$.
>
> **Work**
>
> $\dot{Q}_{\text{pre}} = 0.36410(1.95)(120 - 40) = 56.80\text{ kW}$; $\dot{m}_{\text{steam}} = [56.80 / ((95/100)(2,144.3))]\times 3600 = 100.4\text{ kg/h}$.
>
> **Answer:** $m_steam = 100.4$ kg/h

### IBP2

A nozzle-mix industrial gas burner fires pure methane ($\text{CH}_4$, $M = 16.04\text{ kg/kmol}$, $\text{LHV} = 50{,}020\text{ kJ/kg}$) at a thermal input of 3500 kW based on LHV. Gas enters the burner manifold at 35 °C and gauge pressure 14 kPa above a furnace at atmospheric pressure ($101.325\text{ kPa}$). The gas spud ring has discharge coefficient $C_d = 0.80$ and 12 identical circular ports. Combustion air is supplied at 35 °C and $101.325\text{ kPa}$ ($R_{\text{air}} = 0.287\text{ kJ/(kg}\cdot\text{K)}$) with 5% excess air.

> [!question]- Part 1. Find the fuel gas mass flow rate in kg/s.
> **Hint**
>
> $\dot{m}_g = \dot{Q}_{\text{in}} / \text{LHV}$.
>
> **Work**
>
> $\dot{m}_g = 3500 / 50020 = 0.0700\text{ kg/s}$.
>
> **Answer:** $m_g = 0.06997$ kg/s

> [!question]- Part 2. Find the total orifice area in $\text{mm}^2$ and the diameter of each circular port in mm.
> **Hint**
>
> Find $\rho_{\text{up}} = (101.325 + \Delta P)/(R_g T)$, then $A_{\text{orif}} = \dot{m}_g / (C_d\sqrt{2\rho_{\text{up}}\Delta P})$ with $\Delta P$ in Pa.
>
> **Work**
>
> $R_g = 8.3145/16.04 = 0.51836\text{ kJ/(kg}\cdot\text{K)}$; $\rho_{\text{up}} = 115.325/(0.51836 \times 308.15) = 0.7220\text{ kg/m}^3$; $A_{\text{orif}} = 0.0700/(0.80\sqrt{2(0.7220)(14\times 1000)}) = 615.2\text{ mm}^2$; $d_1 = \sqrt{4(51.26)/\pi} = 8.08\text{ mm}$.
>
> **Answer:** $A_orif = 615.2$ mm^2; $d_1 = 8.079$ mm

> [!question]- Part 3. Find the actual combustion air volumetric flow rate in $\text{m}^3/\text{h}$.
> **Hint**
>
> For $\text{CH}_4$, $(A/F)_t = 17.117\text{ kg/kg}$; multiply by $(1 + \text{EA})\dot{m}_g$ and divide by $\rho_{\text{air}}$.
>
> **Work**
>
> $(A/F)_a = (1 + 5/100)(17.117) = 17.979$; $\dot{m}_{\text{air}} = 17.979(0.0700) = 1.2581\text{ kg/s}$; $\rho_{\text{air}} = 101.325/(0.287 \times 308.15) = 1.1457\text{ kg/m}^3$; $\dot{V}_{\text{air}} = (1.2581/1.1457)\times 3600 = 3,953\text{ m}^3/\text{h}$.
>
> **Answer:** $V_air = 3,953$ m^3/h

### IBP3

A spreader-stoker industrial boiler burns 1200 kg/h of bituminous coal ($\text{HHV} = 25000\text{ kJ/kg}$, ash content 14% by mass) on a traveling grate with projected area $A_g = 8.0\text{ m}^2$ inside a furnace of volume $V_f = 50.0\text{ m}^3$. Dry ash-pit refuse sampled from the grate contains 14% unburned carbon by mass (take $Q_c = 32{,}780\text{ kJ/kg}$).

> [!question]- Part 1. Calculate the grate heat release rate ($\text{GHRR}$) in $\text{MW/m}^2$ and the furnace volumetric heat release rate ($\text{FVHRR}$) in $\text{kW/m}^3$.
> **Hint**
>
> Compute $\dot{Q}_f = \dot{m}_f \cdot \text{HHV}$ in kW, then divide by $A_g$ (and by 1000 for MW) and by $V_f$.
>
> **Work**
>
> $\dot{m}_f = 1200/3600 = 0.3333\text{ kg/s}$; $\dot{Q}_f = 0.3333(25000) = 8,333.3\text{ kW}$; $\text{GHRR} = 8,333.3/(8.0\times 1000) = 1.042\text{ MW/m}^2$; $\text{FVHRR} = 8,333.3/50.0 = 166.7\text{ kW/m}^3$.
>
> **Answer:** $GHRR = 1.042$ MW/m^2; $FVHRR = 166.7$ kW/m^3

> [!question]- Part 2. Find the mass of unburned carbon in the refuse per kg of coal fired.
> **Hint**
>
> Use an ash balance: $m_{\text{refuse}} = a/(1 - c_r)$, then $m_c = c_r m_{\text{refuse}}$.
>
> **Work**
>
> $m_{\text{refuse}} = (14/100)/(1 - 14/100) = 0.16279\text{ kg/kg coal}$; $m_c = (14/100)(0.16279) = 0.02279\text{ kg C/kg coal}$.
>
> **Answer:** $m_c = 0.02279$ kg C/kg coal

> [!question]- Part 3. Calculate the grate efficiency in percent.
> **Hint**
>
> $e_{\text{grate}} = (1 - m_c Q_c / \text{HHV}) \times 100\%$.
>
> **Work**
>
> $e_{\text{grate}} = [1 - (0.02279 \times 32780)/25000]\times 100 = 97.01\%$.
>
> **Answer:** $e_grate = 97.01$ %

### IBP4

A 175 MW pulverized-coal power unit operates at an overall plant thermal efficiency of 39% burning coal with $\text{HHV} = 22000\text{ kJ/kg}$ and actual air-fuel ratio $(A/F)_a = 10.0\text{ kg air/kg coal}$. Each medium-speed bowl mill is rated at 20 t/h at standard $\text{HGI} = 50$, but the plant's harder coal imposes a capacity derating factor of 0.95. Primary air accounts for 25% of total combustion air.

> [!question]- Part 1. Determine the full-load coal firing rate in t/h and the derated capacity per mill in t/h.
> **Hint**
>
> $\dot{m}_f = P_{\text{net}}/(\eta_o \cdot \text{HHV})$ in kg/s (multiply by $3.6$ for t/h); $C_{\text{derated}} = C_{\text{nom}} F_{\text{HGI}}$.
>
> **Work**
>
> $\dot{Q}_f = (175\times 1000)/(39/100) = 448,718\text{ kW}$; $\dot{m}_f = 448,718/22000 = 20.396\text{ kg/s} = 73.43\text{ t/h}$; $C_{\text{derated}} = 20(0.95) = 19.00\text{ t/h}$.
>
> **Answer:** $m_f = 73.43$ t/h; $C_derated = 19.00$ t/h

> [!question]- Part 2. Find the total combustion air flow rate and primary air flow rate in kg/s.
> **Hint**
>
> $\dot{m}_{\text{air,tot}} = (A/F)_a \dot{m}_f$ and $\dot{m}_{\text{PA}} = (\text{PA fraction})\dot{m}_{\text{air,tot}}$.
>
> **Work**
>
> $\dot{m}_{\text{air,tot}} = 10.0(20.396) = 203.96\text{ kg/s}$; $\dot{m}_{\text{PA}} = (25/100)(203.96) = 50.99\text{ kg/s}$.
>
> **Answer:** $m_air,tot = 203.96$ kg/s; $m_PA = 50.99$ kg/s

> [!question]- Part 3. Find the primary-air-to-coal mass ratio (kg PA/kg coal) and the secondary air flow rate in kg/s.
> **Hint**
>
> $\dot{m}_{\text{PA}}/\dot{m}_f$ and $\dot{m}_{\text{SA}} = \dot{m}_{\text{air,tot}} - \dot{m}_{\text{PA}}$.
>
> **Work**
>
> $\dot{m}_{\text{PA}}/\dot{m}_f = 50.99/20.396 = 2.50\text{ kg PA/kg coal}$; $\dot{m}_{\text{SA}} = 203.96 - 50.99 = 152.97\text{ kg/s}$.
>
> **Answer:** $PA/coal = 2.500$ kg/kg; $m_SA = 152.97$ kg/s

### IBP5

A coal-fired boiler discharges 100 $\text{m}^3/\text{s}$ of actual flue gas at $140\ ^\circ\text{C}$ into a 3-field electrostatic precipitator (ESP) with equal electrical fields. Inlet fly-ash loading is 19000 mg/Ncm, and the required outlet limit is 120 mg/Ncm. Take the effective particle migration velocity as $w = 0.090\text{ m/s}$.

> [!question]- Part 1. Find the required ESP collection efficiency in percent.
> **Hint**
>
> $\eta_{\text{req}} = (1 - C_{\text{out}}/C_{\text{in}}) \times 100\%$.
>
> **Work**
>
> $\eta_{\text{req}} = (1 - 120/19000) \times 100 = 99.37\%$.
>
> **Answer:** $eta_req = 99.37$ %

> [!question]- Part 2. Find the required Specific Collection Area (SCA) in $\text{m}^2/(\text{m}^3/\text{s})$ and total collector plate area $A$ in $\text{m}^2$.
> **Hint**
>
> $\text{SCA} = -\ln(1 - \eta_{\text{req}})/w$ and $A = \text{SCA} \cdot Q$.
>
> **Work**
>
> $\text{SCA} = -\ln(120/19000)/0.090 = 56.27\text{ m}^2/(\text{m}^3/\text{s})$; $A = 56.27(100) = 5,627\text{ m}^2$.
>
> **Answer:** $SCA = 56.27$ m^2/(m^3/s); $A = 5,627$ m^2

> [!question]- Part 3. Find the outlet particulate concentration in mg/Ncm if one of the 3 equal electrical fields trips offline.
> **Hint**
>
> Active SCA drops by $(N_f - 1)/N_f$; compute $\eta' = 1 - \exp(-w \cdot \text{SCA}')$ and $C'_{\text{out}} = (1 - \eta')C_{\text{in}}$.
>
> **Work**
>
> $\text{SCA}' = (3 - 1)/3 \times 56.27 = 37.52$; $C'_{\text{out}} = 19000\exp(-0.090 \times 37.52) = 649.2\text{ mg/Ncm}$.
>
> **Answer:** $C_out' = 649.2$ mg/Ncm

### IBP6

A new coal-fired steam generator burns 26.0 kg/s of coal containing 3.0% sulfur by mass (fraction 0.92 of fuel sulfur converts to $\text{SO}_2$) and produces 8.5 Ncm of dry flue gas per kg of coal. A wet limestone FGD unit removes 92% of the $\text{SO}_2$ at a molar ratio $\text{Ca/S} = 1.08$ per mole of $\text{SO}_2$ removed using limestone of 90% $\text{CaCO}_3$ purity. Molar masses: $\text{S} = 32$, $\text{SO}_2 = 64$, $\text{CaCO}_3 = 100$, $\text{CaSO}_4\cdot 2\text{H}_2\text{O} = 172\text{ kg/kmol}$.

> [!question]- Part 1. Determine the uncontrolled inlet and FGD-outlet $\text{SO}_2$ concentrations in mg/Ncm.
> **Hint**
>
> $\dot{m}_{\text{SO}_2,\text{in}} = f_{\text{ox}}\dot{m}_S(64/32)$, $C_{\text{in}} = \dot{m}_{\text{SO}_2,\text{in}}\times 10^6/\dot{V}_g$, and $C_{\text{out}} = (1 - \eta_{\text{FGD}})C_{\text{in}}$.
>
> **Work**
>
> $\dot{m}_{\text{SO}_2,\text{in}} = 0.92(0.7800)(2) = 1.4352\text{ kg/s}$; $\dot{V}_g = 26.0(8.5) = 221.0\text{ Ncm/s}$; $C_{\text{in}} = 6,494\text{ mg/Ncm}$; $C_{\text{out}} = (1 - 92/100)(6,494) = 519.5\text{ mg/Ncm}$.
>
> **Answer:** $C_in = 6,494$ mg/Ncm; $C_out = 519.5$ mg/Ncm

> [!question]- Part 2. Find the required raw limestone feed rate in t/h.
> **Hint**
>
> $\dot{n}_{\text{SO}_2,\text{rem}} = \eta_{\text{FGD}}\dot{m}_{\text{SO}_2,\text{in}}/64$; multiply by $(\text{Ca/S})(100)/\text{purity}$ and convert kg/s to t/h ($\times 3.6$).
>
> **Work**
>
> $\dot{n}_{\text{rem}} = (92/100)(1.4352)/64 = 0.020631\text{ kmol/s}$; $\dot{m}_{\text{ls}} = [1.08(0.020631)(100)/(90/100)]\times 3.6 = 8.91\text{ t/h}$.
>
> **Answer:** $m_limestone = 8.913$ t/h

> [!question]- Part 3. Find the dry gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) production rate in t/h.
> **Hint**
>
> $1\text{ kmol}$ of dry gypsum ($172\text{ kg/kmol}$) forms per $1\text{ kmol}$ of $\text{SO}_2$ removed.
>
> **Work**
>
> $\dot{m}_{\text{gyp}} = 0.020631(172)(3.6) = 12.77\text{ t/h}$.
>
> **Answer:** $m_gypsum = 12.77$ t/h


## Terms

> [!question]- IBT1. Internal recirculation zone (flame stabilization)
> A low-pressure core formed by swirling air registers, a bluff-body diffuser, and a diverging refractory quarl that pulls hot combustion gas back toward the nozzle to continuously ignite incoming fuel and air.

> [!question]- IBT2. Fuel-oil atomization (target droplet size and viscosity window)
> Breaking liquid fuel oil into fine $50$ to $150\ \mu\text{m}$ droplets so it vaporizes rapidly; requires an oil viscosity of about $15$ to $30\text{ cSt}$ ($75$ to $150\text{ SSU}$) at the burner tip.

> [!question]- IBT3. Return-flow (spill-back) pressure-jet atomizer vs. twin-fluid atomizer
> A return-flow pressure-jet returns excess oil from the swirl chamber to keep spray pressure high at low load (~$6:1$ turndown), whereas a twin-fluid atomizer shears oil with $0.5$ to $1.0\text{ MPa}$ steam ($0.5\%$ to $1.5\%$ of boiler steam) or air for $8:1$ to $10:1$ turndown.

> [!question]- IBT4. Premix vs. nozzle-mix (diffusion) gas burner
> A premix burner blends gas and air upstream of the ports (compact flame, $5\%$ to $10\%$ excess air, flashback hazard), whereas a nozzle-mix burner mixes them at the quarl (no flashback, $\ge 10:1$ turndown, accepts preheated air).

> [!question]- IBT5. Flashback vs. lift-off / blow-off
> Flashback occurs when port velocity drops below flame speed and the flame travels back into a premix manifold; lift-off and blow-off occur when jet velocity exceeds flame speed and detaches or extinguishes the flame.

> [!question]- IBT6. Underfire air vs. overfire air in mechanical stokers
> Underfire air flows upward through the grate bars to cool the metal and oxidize the solid char bed, while high-velocity overfire air enters above the bed to mix and burn rising volatiles and CO.

> [!question]- IBT7. Hardgrove Grindability Index (HGI)
> A standard index (base $50$) measuring how easily coal grinds in a pulverizer; higher HGI means softer coal, while lower HGI means harder coal that derates mill throughput below nameplate.

> [!question]- IBT8. Corner (tangential) pulverized-coal firing
> Multi-level coal and air nozzles in all four furnace corners aim tangent to an imaginary central circle, forming a single rotating fireball with tilting nozzles that help regulate superheater and reheater steam temperatures.

> [!question]- IBT9. Cross-limiting (lead-lag) combustion control
> A load-control safeguard that increases air flow before fuel on ramp-up and cuts fuel flow before air on ramp-down so the furnace never goes fuel-rich during transients.

> [!question]- IBT10. Burner Management System (BMS) and Master Fuel Trip (MFT)
> An NFPA 85 safety interlock system that enforces pre-purge ($\ge 25\%$ airflow, $\ge 4$ volume changes), UV/IR flame proving, and a $5$ to $10\text{ s}$ ignition trial, and triggers an immediate MFT shutting all fuel valves on flame failure or unsafe draft/pressure.


## Theory check

> [!question]- IBC1. Why does a simplex pressure-jet oil burner have a much narrower turndown (~3:1) than a steam-atomizing burner (8:1 to 10:1)?
> In a simplex pressure-jet, flow varies with $\sqrt{\Delta P}$, so cutting flow to one-third drops oil pressure to one-ninth and ruins droplet breakup. A steam-atomizing burner gets breakup energy from high-velocity steam rather than oil pressure alone, preserving fine spray down to low load.

> [!question]- IBC2. Which component is NOT part of a typical pulverized-coal burner, and what maintenance class is cleaning a rotary-cup oil burner?
> An **atomizer** is NOT part of a coal burner (it belongs only to oil burners; a coal burner uses air registers, coal-air nozzle, and ignitor). Cleaning the spinning cup on a rotary-cup burner is **preventive maintenance**.

> [!question]- IBC3. Which fuel oil grades (1 to 6) require preheating, and what are the pumping and atomizing temperature windows for Grade 6 (Bunker C)?
> Grades 1, 2, and 4 generally need no preheating; Grade 5 needs moderate preheating; Grade 6 (Bunker C) needs $40$ to $60\ ^\circ\text{C}$ for pumping and $100$ to $130\ ^\circ\text{C}$ for atomization (reaching $15$ to $30\text{ cSt}$).

> [!question]- IBC4. What are the typical operating excess-air and flue-gas $\text{O}_2$ bands for gas, oil, pulverized coal, and stokers, plus the board-exam dry $\text{CO}_2$ benchmark?
> Gas: $5\%$ to $10\%$ EA ($1\%$ to $2\%$ $\text{O}_2$); oil: $10\%$ to $15\%$ EA ($2\%$ to $3\%$ $\text{O}_2$); PC: $15\%$ to $25\%$ EA ($3\%$ to $4.5\%$ $\text{O}_2$); stoker: $25\%$ to $40\%$ EA ($5\%$ to $7\%$ $\text{O}_2$). The board benchmark for an efficiently fired boiler is about $12\%$ dry $\text{CO}_2$.

> [!question]- IBC5. Why does a circulating fluidized-bed (CFB) boiler inherently emit far less thermal $\text{NO}_x$ and $\text{SO}_2$ than a cyclone furnace?
> A CFB runs at a uniform $800$ to $900\ ^\circ\text{C}$ (far below the $1{,}500\ ^\circ\text{C}$ thermal $\text{NO}_x$ threshold, whereas cyclones exceed $1{,}650\ ^\circ\text{C}$) and feeds limestone ($\text{CaCO}_3$) directly into the bed to capture $85\%$ to $95\%$ of $\text{SO}_2$ in situ as solid $\text{CaSO}_4$.

> [!question]- IBC6. Compare SCR and SNCR temperature windows and removal efficiencies, and state what happens if SNCR operates too cold or too hot.
> SCR uses a $\text{V}_2\text{O}_5/\text{TiO}_2$ catalyst at $300$ to $400\ ^\circ\text{C}$ for $80\%$ to $90\%+$ removal; SNCR uses no catalyst at $850$ to $1{,}100\ ^\circ\text{C}$ for $30\%$ to $60\%$ removal. Below $850\ ^\circ\text{C}$ SNCR causes **ammonia slip**; above $1{,}100\ ^\circ\text{C}$ ammonia oxidizes to form additional $\text{NO}$.

> [!question]- IBC7. Under the Deutsch-Anderson equation, what happens to ESP outlet dust concentration if collector plate area $A$ is doubled at fixed $Q$ and $w$?
> Outlet dust drops far more than half: penetration $P = 1 - \eta = e^{-wA/Q}$ is **squared** ($P_{\text{new}} = P_{\text{old}}^2$). For example, $90\%$ efficiency ($P = 0.10$) becomes $99\%$ ($P = 0.01$), cutting outlet dust tenfold.

> [!question]- IBC8. State the headline Philippine RA 8749 Section 19 emission limits for new urban/industrial steam generators and the course low-dust coal-plant flue-gas train order.
> RA 8749 new-source limits: PM $= 150\text{ mg/Ncm}$ (urban/industrial; $200$ other), $\text{SO}_2 = 700\text{ mg/Ncm}$ ($1{,}500$ existing), $\text{NO}_x = 1{,}000\text{ mg/Ncm}$ (coal) or $500\text{ mg/Ncm}$ (oil; $1{,}500$ existing), CO $= 500\text{ mg/Ncm}$. Course low-dust train: Boiler/Economizer $\to$ ESP $\to$ SCR $\to$ Air Preheater $\to$ GGH (cool) $\to$ Wet FGD $\to$ GGH (reheat) $\to$ ID Fan/Stack.
