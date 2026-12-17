---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Boilers & steam generators"
subtopic:
  - Supercritical and ultra-supercritical steam cycles
  - Once-through (Benson) supercritical steam generators
  - High-temperature boiler and turbine metallurgy
  - Sliding-pressure operation and part-load control
concepts:
  - Critical point and pseudo-critical temperature
  - Supercritical (SC), ultra-supercritical (USC), and advanced ultra-supercritical (A-USC) steam parameters
  - Mean temperature of heat addition
  - Once-through (Benson) steam generator and spiral-wound waterwall
  - Pseudo-critical specific heat peak and heat-transfer deterioration
  - Creep rupture and Larson-Miller parameter
  - Ferritic-martensitic steels (T22, T91/P91, T92/P92), austenitic steels (Super304H, HR3C), and nickel superalloys (Alloy 617, Alloy 740H)
  - Type IV weld cracking and steam-side oxide exfoliation
  - Constant-pressure throttle governing, nozzle-group governing, and sliding-pressure operation
  - Stodola cone law (ellipse law) and part-load boiler feed pump power
sources:
  - "Cengel, Y. A., & Boles, M. A., Thermodynamics: An Engineering Approach, 9th ed. (McGraw-Hill), Ch. 10 Vapor and Combined Power Cycles"
  - "El-Wakil, M. M., Powerplant Technology (McGraw-Hill), Ch. 2-5 Steam Cycles, Boilers, and Turbines"
  - "Babcock & Wilcox, Steam: Its Generation and Use, 42nd ed., Ch. 1, 2, 18, 19 (Once-Through Boilers and Metallurgy)"
  - "IAPWS-IF97 Industrial Formulation (Water and Steam Properties)"
  - "IEA Clean Coal Centre (CCC/229) & EPRI / US DOE Advanced Ultra-Supercritical (A-USC) Technology Reports"
  - "ASME Boiler and Pressure Vessel Code (BPVC), Section I (PG-27) & Section II-D (Allowable Stresses)"
  - "Cotton, K. C., Evaluating and Improving Steam Turbine Performance, 2nd ed. (Stodola Ellipse Law and Sliding-Pressure Governing)"
status: unread
board-subject: PIPE
tags:
  - Supercritical-steam-cycles
  - Ultra-supercritical-metallurgy
  - Sliding-pressure-operation
  - optional-topic
semester: 4th Year - 1st Semester
needs:
  - "[[Steam Generators (Boilers)]]"
  - "[[Steam Prime Movers (Nozzles, Turbines and Engines)]]"
---

# Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional)

> [!abstract] Overview
> - **Supercritical steam thermodynamics:** behavior above the critical point ($22.064\text{ MPa}$, $373.95\ ^\circ\text{C}$), mean temperature of heat addition, SC/USC/A-USC steam classes, and why higher pressures demand reheat.
> - **Once-through (Benson) steam generators:** elimination of the steam drum, the pseudo-critical $c_p$ peak, heat-transfer deterioration, spiral-wound furnace walls, and full-flow condensate polishing.
> - **Ultra-supercritical and A-USC metallurgy:** 100,000-hour creep rupture strength, ASME Section I wall-thickness sizing, Larson-Miller life extrapolation, four alloy families (T22 through Alloy 740H), Type IV weld cracking, and oxide exfoliation.
> - **Sliding-pressure operation:** constant-pressure throttle governing versus nozzle-group and sliding-pressure control, Stodola's cone law, boiler feed pump power savings, and HP turbine first-stage temperature stability.
> - **Modern grid integration and worked examples:** flexibility requirements alongside variable renewables, six IAPWS-IF97 verified worked examples, a 3-minute solving guide, and Appendices A to C.

**Sources.** Y. A. Cengel and M. A. Boles, *Thermodynamics: An Engineering Approach*, 9th ed., Chapter 10 (cited as Cengel & Boles); M. M. El-Wakil, *Powerplant Technology*, Chapters 2 to 5 (cited as El-Wakil); Babcock & Wilcox, *Steam: Its Generation and Use*, 42nd ed., Chapters 1, 2, 18, and 19 (cited as B&W 42e); IAPWS-IF97 Industrial Formulation for water and steam properties (cited as IAPWS-IF97); IEA Clean Coal Centre Report CCC/229 and EPRI / US DOE A-USC technology reports (cited as IEA CCC/229; EPRI/DOE A-USC); ASME Boiler and Pressure Vessel Code, Section I PG-27 and Section II-D (cited as ASME BPVC); K. C. Cotton, *Evaluating and Improving Steam Turbine Performance*, 2nd ed. (cited as Cotton).

**How to read this pack.** This is an optional advanced topic that builds directly on [[Steam Generators (Boilers)]] and [[Steam Prime Movers (Nozzles, Turbines and Engines)]]. Section 1 covers supercritical cycle thermodynamics and efficiency gains. Section 2 explains how drumless once-through boilers handle the pseudo-critical property transition. Section 3 links steam temperature limits directly to alloy creep strength and pipe wall thickness. Section 4 analyzes part-load turbine control and Stodola's cone law. Section 5 connects supercritical plant flexibility to modern power grids. Work through the six numbered examples before attempting the Self-checks and the 3-Minute Solving Guide.

**Assumed background.** Water-tube boiler circulation and Benson once-through classification ([[Steam Generators (Boilers)]]); steam turbine staging, stage efficiency, and the Willans line ([[Steam Prime Movers (Nozzles, Turbines and Engines)]]); Rankine reheat and regenerative cycles ([[Vapor and Combined Power Cycles]]); steam-table property lookups ([[Properties of Pure Compressible Substances]]).

---

## 1. Thermodynamics of supercritical and ultra-supercritical steam cycles

Inside a subcritical utility boiler running at $16.5\text{ MPa}$, water climbs the furnace wall tubes as a boiling two-phase mixture of liquid and steam bubbles at a fixed saturation temperature ($350\ ^\circ\text{C}$), and a heavy steel steam drum separates the vapor from the liquid before sending dry steam to the superheater. Inside a supercritical boiler running at $25\text{ to }30\text{ MPa}$, no bubbles ever form and no liquid-vapor interface exists. The feedwater enters the economizer as a dense liquid-like fluid, heats continuously through the furnace tubes as its density drops smoothly from roughly $700\text{ kg/m}^3$ to below $160\text{ kg/m}^3$, and leaves the final superheater at $600\ ^\circ\text{C}$ as a single-phase vapor-like fluid ready to drive the high-pressure (HP) turbine *(B&W 42e, Ch. 1, p. 1-4; Cengel & Boles, Ch. 10, p. 574)*.

> [!info] Critical point of water
> **Critical point** is the thermodynamic state above which distinct liquid and vapor phases cannot coexist and the latent heat of vaporization vanishes ($h_{fg} = 0$).
>
> At pressures above $P_{\text{crit}}$, heating water at constant pressure produces a continuous density transition with no boiling plateau and no meniscus.
>
> Values (IAPWS-IF97): $P_{\text{crit}} = 22.064\text{ MPa}$ ($220.64\text{ bar}$), $T_{\text{crit}} = 373.946\ ^\circ\text{C}$ ($647.096\text{ K}$), $\rho_{\text{crit}} = 322\text{ kg/m}^3$.
>
> *(IAPWS-IF97; Cengel & Boles, Ch. 3, p. 122)*

> [!tip] Quick fact
> - Critical point of water: $22.064\text{ MPa}$ ($3200.1\text{ psia}$) and $373.95\ ^\circ\text{C}$ ($705.1\ ^\circ\text{F}$).
> - Above $22.064\text{ MPa}$, latent heat of vaporization is zero ($h_{fg} = 0$), so a steam drum cannot separate liquid from steam.

### 1.1 Mean temperature of heat addition and efficiency gain

The Carnot principle governs every steam power cycle: thermal efficiency rises whenever heat is added at a higher average temperature or rejected at a lower average temperature. Because condenser pressure is bounded by ambient cooling-water or air temperature (typically $35\text{ to }45\ ^\circ\text{C}$, or $5.6\text{ to }9.6\text{ kPa}$), engineers improve plant efficiency primarily by raising the **mean temperature of heat addition**, $T_{\text{m,in}}$ *(Cengel & Boles, Ch. 10, p. 575; El-Wakil, Ch. 2, p. 44)*:

$$T_{\text{m,in}} = \frac{q_{\text{in}}}{\Delta s_{\text{in}}} = \frac{(h_1 - h_6) + (h_3 - h_2)}{(s_1 - s_6) + (s_3 - s_2)}$$

where $q_{\text{in}}$ is total heat added per unit mass in the boiler and reheater ($\text{kJ/kg}$) and $\Delta s_{\text{in}}$ is total entropy gain during heat addition ($\text{kJ/(kg}\cdot\text{K)}$). In an idealized internally reversible cycle rejecting heat at constant condenser temperature $T_{\text{cond}}$, the thermal efficiency equals $1 - T_{\text{cond}}/T_{\text{m,in}}$.

Raising boiler pressure from $16.5\text{ MPa}$ to $28\text{ MPa}$ lifts the entire constant-pressure heating curve above the saturation dome on a $T\text{-}s$ diagram and eliminates the flat $350\ ^\circ\text{C}$ boiling shelf. Pairing that higher pressure with main steam at $600\ ^\circ\text{C}$ and reheat at $620\ ^\circ\text{C}$ pushes $T_{\text{m,in}}$ up by roughly $30\text{ K}$ in a single-reheat cycle.

![[sc-01-ts-cycle-comparison.webp|540]]
*T-s comparison of a subcritical single-reheat cycle (16.5 MPa / 540 °C / 540 °C) and an ultra-supercritical cycle (28 MPa / 600 °C / 620 °C) plotted from exact IAPWS-IF97 states.*

### 1.2 Industry steam-parameter classes

Power plant engineers divide coal-fired and steam-cycle plants into four classes based on throttle pressure and main/reheat steam temperature *(IEA CCC/229, p. 11; EPRI/DOE A-USC, p. 3)*. Note that efficiency figures depend on whether they are quoted on a Lower Heating Value (LHV, common in Europe and Asia) or Higher Heating Value (HHV, standard in North America and Philippine board problems) basis; LHV efficiencies sit roughly $2\text{ to }3$ percentage points higher than HHV efficiencies for bituminous coal because the latent heat of water vapor in the flue gas is excluded from LHV.

| Plant class | Main steam pressure [MPa] | Main / reheat temp. [$^\circ\text{C}$] | Net efficiency, LHV [%] | Specific coal rate [g/kWh] | Primary boiler-tube metallurgy |
|---|---|---|---|---|---|
| Subcritical | $< 22.06$ (typically $16\text{ to }18$) | $538 / 538$ | $33\text{ to }38$ | $360\text{ to }410$ | Carbon steel, T11/T22 ($2.25\text{Cr-1Mo}$) |
| Supercritical (SC) | $22.1\text{ to }25.0$ | $540\text{ to }580$ | $38\text{ to }41$ | $330\text{ to }360$ | T22, T91/P91 ($9\text{Cr-1Mo-V}$) |
| Ultra-Supercritical (USC) | $25.0\text{ to }30.0$ | $590\text{ to }620$ | $42\text{ to }46$ | $295\text{ to }330$ | P91/P92 headers, Super304H / HR3C tubes |
| Advanced USC (A-USC) | $30.0\text{ to }35.0$ | $700\text{ to }760$ | $47\text{ to }52$ | $260\text{ to }295$ | Nickel superalloys (Alloy 617, Alloy 740H) |

> [!tip] Quick fact
> - Commercial supercritical steam generation entered the Philippine grid with the **San Buenaventura Power Plant** in Mauban, Quezon ($455\text{ MW}$ net / $500\text{ MW}$ gross, commissioned 2019), followed by **GNPower Dinginin** in Mariveles, Bataan ($2 \times 668\text{ MW}$ net supercritical units).
> - Every $1$ percentage point increase in net plant efficiency reduces fuel consumption and specific $\text{CO}_2$ emissions by roughly $2.2\%$ to $2.5\%$ *(IEA CCC/229, p. 11)*.

### 1.3 Why higher pressure requires reheat

Increasing throttle pressure alone shifts the turbine expansion line to the left on the $T\text{-}s$ diagram. Without reheat, steam entering at $28\text{ MPa}$ and $600\ ^\circ\text{C}$ expands deep into the two-phase dome and reaches nearly $19\%$ liquid moisture at an $8\text{ kPa}$ condenser. High-velocity water droplets strike the leading edges of the rotating LP last-stage blades (whose tip speeds exceed $500\text{ m/s}$), causing rapid **moisture impingement erosion** and aerodynamic braking loss *(El-Wakil, Ch. 2, p. 48; Cotton, Ch. 2, p. 31)*. Utility steam turbines keep exhaust moisture below $10\%\text{ to }12\%$ (exhaust quality $x_4 \ge 0.88$). Consequently, supercritical plants always use at least **single reheat**, and many USC/A-USC units above $28\text{ MPa}$ employ **double reheat** (two reheat stages, e.g., $28\text{ MPa} / 600\ ^\circ\text{C} / 610\ ^\circ\text{C} / 610\ ^\circ\text{C}$) to add another $1\text{ to }1.5$ percentage points of thermal efficiency while protecting LP blading.

> [!example] Worked Example 1. Subcritical vs. Ultra-Supercritical Single-Reheat Cycle
> Compare a subcritical single-reheat steam cycle ($16.5\text{ MPa} / 540\ ^\circ\text{C}$, reheated at $4.0\text{ MPa}$ to $540\ ^\circ\text{C}$) against an ultra-supercritical single-reheat cycle ($28.0\text{ MPa} / 600\ ^\circ\text{C}$, reheated at $5.5\text{ MPa}$ to $620\ ^\circ\text{C}$). Both cycles reject heat at $P_{\text{cond}} = 8.0\text{ kPa}$ ($0.008\text{ MPa}$) with HP turbine isentropic efficiency $\eta_{\text{HP}} = 0.88$, IP/LP isentropic efficiency $\eta_{\text{LP}} = 0.90$, feed pump efficiency $\eta_p = 0.85$, boiler efficiency $\eta_b = 0.90$, and mechanical-generator efficiency $\eta_{mg} = 0.985$. For a $600\text{ MW}$ net plant burning coal with $\text{LHV} = 25{,}000\text{ kJ/kg}$, find the cycle efficiency, net plant efficiency, net heat rate, and hourly coal savings. *(Author-constructed IAPWS-IF97 example)*
>
> **Basis.** Steady flow, negligible piping pressure drops and kinetic energy changes, saturated liquid leaving the condenser (State 5), no regenerative feedwater heaters so the steam-parameter effect is isolated. Steam properties from IAPWS-IF97.
>
> **Step 1. Subcritical cycle states ($16.5\text{ MPa} / 540\ ^\circ\text{C} / 540\ ^\circ\text{C}$)**
> State 1 ($16.5\text{ MPa}, 540\ ^\circ\text{C}$): $h_1 = 3406.52\text{ kJ/kg}$, $s_1 = 6.4298\text{ kJ/(kg}\cdot\text{K)}$
> State 2s ($4.0\text{ MPa}, s_{2s} = 6.4298$): $h_{2s} = 2999.92\text{ kJ/kg}$
> Actual HP exhaust:
> $$h_2 = h_1 - \eta_{\text{HP}}(h_1 - h_{2s}) = 3406.52 - 0.88(3406.52 - 2999.92) = 3048.71\text{ kJ/kg}$$
> State 3 ($4.0\text{ MPa}, 540\ ^\circ\text{C}$): $h_3 = 3537.34\text{ kJ/kg}$, $s_3 = 7.2073\text{ kJ/(kg}\cdot\text{K)}$
> State 4s ($0.008\text{ MPa}, s_{4s} = 7.2073$): $h_{4s} = 2255.25\text{ kJ/kg}$ ($x_{4s} = 0.8664$)
> Actual LP exhaust:
> $$h_4 = h_3 - \eta_{\text{LP}}(h_3 - h_{4s}) = 3537.34 - 0.90(3537.34 - 2255.25) = 2383.46\text{ kJ/kg} \quad (x_4 = 0.9198)$$
> State 5 ($0.008\text{ MPa}, x = 0$): $h_5 = 173.85\text{ kJ/kg}$, $s_5 = 0.5925\text{ kJ/(kg}\cdot\text{K)}$
> State 6 (pump to $16.5\text{ MPa}$): $w_{p,s} = h_{6s} - h_5 = 16.57\text{ kJ/kg}$
> $$w_p = \frac{16.57\text{ kJ/kg}}{0.85} = 19.50\text{ kJ/kg}, \quad h_6 = 173.85 + 19.50 = 193.35\text{ kJ/kg}$$
>
> **Step 2. Subcritical work, heat input, and efficiency**
> $$w_{\text{net,sub}} = (h_1 - h_2) + (h_3 - h_4) - w_p = 357.81 + 1153.88 - 19.50 = 1492.20\text{ kJ/kg}$$
> $$q_{\text{in,sub}} = (h_1 - h_6) + (h_3 - h_2) = 3213.17 + 488.63 = 3701.80\text{ kJ/kg}$$
> $$\eta_{\text{cycle,sub}} = \frac{1492.20}{3701.80} = 0.4031 \ (40.31\%)$$
> $$\eta_{\text{net,sub}} = 0.4031 \times 0.90 \times 0.985 = 0.3573 \ (35.73\%), \quad \text{HR}_{\text{net,sub}} = \frac{3600}{0.3573} = 10{,}074.2\text{ kJ/kWh}$$
> $$\dot{m}_{\text{coal,sub}} = \frac{600{,}000\text{ kW} \times 10{,}074.2\text{ kJ/kWh}}{25{,}000\text{ kJ/kg}} = 241{,}781\text{ kg/h} = 241.78\text{ t/h}$$
>
> **Step 3. Ultra-supercritical cycle states ($28.0\text{ MPa} / 600\ ^\circ\text{C} / 620\ ^\circ\text{C}$)**
> State 1 ($28.0\text{ MPa}, 600\ ^\circ\text{C}$): $h_1 = 3465.74\text{ kJ/kg}$, $s_1 = 6.2863\text{ kJ/(kg}\cdot\text{K)}$
> State 2s ($5.5\text{ MPa}, s_{2s} = 6.2863$): $h_{2s} = 2992.19\text{ kJ/kg}$
> Actual HP exhaust:
> $$h_2 = 3465.74 - 0.88(3465.74 - 2992.19) = 3049.01\text{ kJ/kg}$$
> State 3 ($5.5\text{ MPa}, 620\ ^\circ\text{C}$): $h_3 = 3709.56\text{ kJ/kg}$, $s_3 = 7.2659\text{ kJ/(kg}\cdot\text{K)}$
> State 4s ($0.008\text{ MPa}, s_{4s} = 7.2659$): $h_{4s} = 2273.68\text{ kJ/kg}$ ($x_{4s} = 0.8741$)
> Actual LP exhaust:
> $$h_4 = 3709.56 - 0.90(3709.56 - 2273.68) = 2417.27\text{ kJ/kg} \quad (x_4 = 0.9338)$$
> State 6 (pump to $28.0\text{ MPa}$): $w_{p,s} = 28.06\text{ kJ/kg}$, $w_p = 28.06/0.85 = 33.02\text{ kJ/kg}$, $h_6 = 206.87\text{ kJ/kg}$
>
> **Step 4. Ultra-supercritical work, heat input, and fuel savings**
> $$w_{\text{net,USC}} = 416.73 + 1292.29 - 33.02 = 1676.00\text{ kJ/kg}$$
> $$q_{\text{in,USC}} = 3258.87 + 660.55 = 3919.42\text{ kJ/kg}$$
> $$\eta_{\text{cycle,USC}} = \frac{1676.00}{3919.42} = 0.4276 \ (42.76\%)$$
> $$\eta_{\text{net,USC}} = 0.4276 \times 0.90 \times 0.985 = 0.3791 \ (37.91\%), \quad \text{HR}_{\text{net,USC}} = \frac{3600}{0.3791} = 9{,}496.7\text{ kJ/kWh}$$
> $$\dot{m}_{\text{coal,USC}} = \frac{600{,}000\text{ kW} \times 9{,}496.7\text{ kJ/kWh}}{25{,}000\text{ kJ/kg}} = 227{,}920\text{ kg/h} = 227.92\text{ t/h}$$
> $$\text{Fuel saved} = 241.78 - 227.92 = 13.86\text{ t/h} \quad \left(\frac{13.86}{241.78} \times 100\% = 5.73\%\right)$$
>
> > [!success] Answer
> > - **Subcritical:** $\eta_{\text{cycle}} = 40.31\%$, $\eta_{\text{net}} = 35.73\%$, $\text{HR}_{\text{net}} = 10{,}074\text{ kJ/kWh}$, coal rate $= 241.78\text{ t/h}$.
> > - **Ultra-Supercritical:** $\eta_{\text{cycle}} = 42.76\%$, $\eta_{\text{net}} = 37.91\%$, $\text{HR}_{\text{net}} = 9{,}497\text{ kJ/kWh}$, coal rate $= 227.92\text{ t/h}$.
> > - **Savings:** $13.86\text{ t/h}$ ($5.73\%$ less coal and $\text{CO}_2$). Adding $7\text{ to }9$ regenerative feedwater heaters lifts both net efficiencies by roughly $5\text{ to }6$ percentage points into commercial ranges ($41\%$ to $44\%$ LHV).

> [!example] Worked Example 2. Checking Moisture Erosion Without Reheat at Ultra-Supercritical Pressure
> Suppose an engineer tries to expand $28.0\text{ MPa}, 600\ ^\circ\text{C}$ steam directly to an $8.0\text{ kPa}$ condenser in a single turbine without reheat ($\eta_t = 0.89$). Find the actual exhaust quality and moisture percentage, and compare it against the single-reheat USC result from Worked Example 1. *(Author-constructed IAPWS-IF97 example)*
>
> **Basis.** Direct expansion from State 1 ($28.0\text{ MPa}, 600\ ^\circ\text{C}$) to $P_4 = 0.008\text{ MPa}$, $\eta_t = 0.89$, IAPWS-IF97 properties.
>
> **Step 1. Inlet state and isentropic exhaust**
> State 1 ($28.0\text{ MPa}, 600\ ^\circ\text{C}$): $h_1 = 3465.74\text{ kJ/kg}$, $s_1 = 6.2863\text{ kJ/(kg}\cdot\text{K)}$
> State 4s ($0.008\text{ MPa}, s_{4s} = 6.2863$): $h_{4s} = 1965.46\text{ kJ/kg}$, $x_{4s} = 0.7458$
>
> **Step 2. Actual exhaust enthalpy and moisture**
> $$h_4 = h_1 - \eta_t(h_1 - h_{4s}) = 3465.74 - 0.89(3465.74 - 1965.46) = 2130.49\text{ kJ/kg}$$
> At $0.008\text{ MPa}$ ($h_f = 173.85\text{ kJ/kg}$, $h_{fg} = 2402.31\text{ kJ/kg}$):
> $$x_4 = \frac{h_4 - h_f}{h_{fg}} = \frac{2130.49 - 173.85}{2402.31} = 0.8145$$
> $$\text{Moisture} = (1 - 0.8145) \times 100\% = 18.55\%$$
>
> > [!success] Answer
> > Direct expansion leaves **$18.55\%$ liquid moisture** ($x_4 = 0.8145$), which exceeds the $10\%\text{ to }12\%$ LP blade erosion limit. Single reheat at $5.5\text{ MPa} / 620\ ^\circ\text{C}$ cuts exhaust moisture to **$6.62\%$** ($x_4 = 0.9338$).

---

## 2. Once-through (Benson) supercritical steam generators and pseudo-critical heat transfer

As established in [[Steam Generators (Boilers)]] Section 5.5, natural circulation relies on the buoyancy head created by the density difference between cool liquid in the downcomers and the steam-water mixture in the heated risers. That density ratio drops from $170:1$ at $1\text{ MPa}$ down to $4:1$ at $18\text{ MPa}$, and disappears completely at $22.064\text{ MPa}$. Above the critical pressure, gravity cannot separate vapor from liquid, so the heavy cylindrical steam drum vanishes. Instead, the **boiler feed pump (BFP)** pushes water in a single continuous pass from the economizer inlet, up the furnace waterwall tubes, through a small start-up separator vessel, and straight into the superheaters *(B&W 42e, Ch. 18, p. 18-1; El-Wakil, Ch. 4, p. 136)*.

> [!info] Once-through (Benson) steam generator
> **Once-through steam generator** is a drumless water-tube boiler in which the feedwater pump forces the working fluid in a single pass through the economizer, evaporator/transition wall, and superheater with no recirculation at normal operating loads.
>
> Because no fixed water level exists, the boundary between liquid-like fluid and vapor-like steam floats up or down the furnace tubes as the firing-rate-to-feedwater-flow ratio changes.
>
> *(B&W 42e, Ch. 18; [[Steam Generators (Boilers)]] Sec. 5.5)*

### 2.1 The pseudo-critical temperature and property transition

Although latent heat vanishes above $22.064\text{ MPa}$, supercritical water does not behave like an ideal gas. At any fixed supercritical pressure $P > P_{\text{crit}}$, there is a sharp **pseudo-critical temperature** $T_{\text{pc}}$ (forming the Widom line extending from the critical point) where the isobaric specific heat $c_p = (\partial h / \partial T)_P$ spikes to a pronounced maximum while density $\rho$, dynamic viscosity $\mu$, and thermal conductivity $k$ drop steeply *(IAPWS-IF97; B&W 42e, Ch. 2, p. 2-6)*.

| Supercritical pressure $P$ [MPa] | Pseudo-critical temperature $T_{\text{pc}}$ [$^\circ\text{C}$] | Peak specific heat $c_{p,\max}$ [kJ/(kg·K)] | Density at $T_{\text{pc}}$ [kg/m³] |
|---|---|---|---|
| $23.0$ | $377.50$ | $225.62$ | $311.6$ |
| $25.0$ | $384.90$ | $71.11$ | $316.1$ |
| $28.0$ | $395.40$ | $35.26$ | $324.8$ |
| $30.0$ | $402.10$ | $26.71$ | $329.6$ |
| $35.0$ | $417.50$ | $17.24$ | $343.5$ |

Near $23\text{ MPa}$ (just above the critical point), $c_p$ surges to $225.6\text{ kJ/(kg}\cdot\text{K)}$ (over fifty times the specific heat of liquid water at room temperature), meaning the fluid absorbs massive enthalpy over a temperature span of only a few degrees. As pressure rises toward $35\text{ MPa}$, the peak widens and drops to $17.2\text{ kJ/(kg}\cdot\text{K)}$.

![[sc-02-pseudocritical-cp-density.webp|580]]
*Isobaric specific heat peak at the pseudo-critical temperature (a) and steep liquid-like to vapor-like density drop (b) for supercritical water at 23 to 35 MPa (IAPWS-IF97).*

> [!tip] Quick fact
> - At $25\text{ MPa}$, supercritical water has $T_{\text{pc}} = 384.9\ ^\circ\text{C}$ and $c_{p,\max} = 71.1\text{ kJ/(kg}\cdot\text{K)}$.
> - In a Benson boiler, steam temperature at the superheater outlet is controlled primarily by the **fuel-to-feedwater ratio** (not by water level), with spray attemperators providing fast fine-tuning.

### 2.2 Heat-transfer deterioration, spiral-wound waterwalls, and water chemistry

In a subcritical boiler, excessive furnace heat flux triggers departure from nucleate boiling (DNB) and blankets the tube wall with insulating vapor. In a supercritical boiler, an analogous hazard called **heat-transfer deterioration (HTD)** occurs when the tube inner wall temperature exceeds $T_{\text{pc}}$ while the bulk fluid remains below $T_{\text{pc}}$. A thin, low-density, low-conductivity vapor-like boundary layer forms against the wall, causing buoyancy forces to dampen near-wall turbulence and driving tube metal temperatures upward by $50\text{ to }150\ ^\circ\text{C}$ *(B&W 42e, Ch. 2, p. 2-12; El-Wakil, Ch. 4, p. 142)*.

Boiler designers prevent HTD and thermal unbalance using three hardware features:

1. **Spiral-wound furnace waterwalls:** Wrapping the furnace tubes at an inclination angle of $15^\circ\text{ to }25^\circ$ from horizontal cuts the number of parallel flow paths by a factor of $\sin\theta$, boosting internal mass flux $G = \dot{m}/(N A_i)$ into the safe turbulent band ($1500\text{ to }2500\text{ kg/(m}^2\cdot\text{s)}$). Because every spiral tube wraps around all four furnace walls, each tube receives nearly identical average radiant heat flux regardless of burner asymmetry.
2. **Internally rifled vertical tubes:** Modern vertical-tube Benson designs (using helical internal ribs) induce swirl that throws denser liquid-like fluid to the tube wall, allowing lower mass flux and lower pumping pressure drop without complex spiral-wall hangers.
3. **Start-up separator vessel and low-load recirculation:** Below roughly $30\%\text{ to }35\%$ of maximum continuous rating (MCR), mass flux through the waterwalls would drop too low for safe tube cooling. A vertical **separator vessel** downstream of the waterwall catches any wet mixture during subcritical start-up or low-load operation and returns liquid via a **boiler recirculation pump** back to the economizer inlet. Above the Benson minimum load ($\approx 35\%$ MCR), the separator runs dry and the unit operates in pure once-through mode.

![[sc-03-benson-once-through-schematic.webp|560]]
*Flow path of a spiral-wound Benson once-through supercritical steam generator showing the start-up separator and low-load recirculation loop (active only below 35% MCR).*

**Feedwater purity.** Because a once-through boiler has no drum and therefore **zero blowdown**, every dissolved solid entering the economizer either plates out inside the furnace waterwall tubes (raising tube metal temperature) or carries over to deposit on the HP turbine blades. Supercritical plants therefore require **full-flow condensate polishing** (mixed-bed ion exchange) and **oxygenated treatment (OT)** or all-volatile treatment (AVT). These systems hold feedwater cation conductivity below $0.15\ \mu\text{S/cm}$, silica below $10\text{ ppb}$, and total dissolved solids (TDS) below $20\text{ ppb}$ *(B&W 42e, Ch. 42, p. 42-8)*.

> [!example] Worked Example 3. Spiral-Wound Waterwall Mass Flux and Pseudo-Critical Enthalpy Absorption
> A $600\text{ MW}$ USC once-through boiler has a square furnace perimeter of $64\text{ m}$ ($16\text{ m} \times 16\text{ m}$) and delivers $\dot{m} = 500\text{ kg/s}$ of steam. The waterwall uses seamless tubes with inside diameter $d_i = 24.5\text{ mm}$ spaced at center-to-center pitch $p = 50\text{ mm}$. Water enters the waterwall at $29.0\text{ MPa}, 330\ ^\circ\text{C}$ and leaves at $29.0\text{ MPa}, 435\ ^\circ\text{C}$.
> (a) Compare the tube mass flux $G$ for vertical tubes against spiral-wound tubes inclined at $\theta = 22^\circ$ from horizontal.
> (b) Find the total waterwall heat absorption and the fraction absorbed within the $30\text{ K}$ pseudo-critical band from $385\ ^\circ\text{C}$ to $415\ ^\circ\text{C}$. *(Author-constructed IAPWS-IF97 example)*
>
> **Basis.** Uniform flow distribution across parallel tubes; constant average waterwall pressure $P = 29.0\text{ MPa}$; IAPWS-IF97 enthalpies.
>
> **Step 1. Single-tube flow area**
> $$A_i = \frac{\pi d_i^2}{4} = \frac{\pi (0.0245\text{ m})^2}{4} = 4.7144 \times 10^{-4}\text{ m}^2$$
>
> **Step 2. Vertical vs. spiral-wound tube count and mass flux**
> Vertical tubes around perimeter:
> $$N_{\text{vert}} = \frac{\text{Perimeter}}{p} = \frac{64\text{ m}}{0.050\text{ m}} = 1280\text{ tubes}$$
> $$G_{\text{vert}} = \frac{\dot{m}}{N_{\text{vert}} A_i} = \frac{500\text{ kg/s}}{1280 \times 4.7144 \times 10^{-4}\text{ m}^2} = 828.6\text{ kg/(m}^2\cdot\text{s)}$$
> Spiral-wound tubes at $\theta = 22^\circ$ (horizontal pitch $= p / \sin\theta$):
> $$N_{\text{spiral}} = \frac{\text{Perimeter} \cdot \sin\theta}{p} = \frac{64 \times \sin 22^\circ}{0.050} = 479.5 \approx 479\text{ tubes}$$
> $$G_{\text{spiral}} = \frac{500\text{ kg/s}}{479 \times 4.7144 \times 10^{-4}\text{ m}^2} = 2214.2\text{ kg/(m}^2\cdot\text{s)}$$
>
> **Step 3. Waterwall heat absorption and pseudo-critical share (at $29.0\text{ MPa}$)**
> From IAPWS-IF97 at $29.0\text{ MPa}$:
> - $h(330\ ^\circ\text{C}) = 1490.27\text{ kJ/kg}$ ($\rho = 690.4\text{ kg/m}^3$)
> - $h(435\ ^\circ\text{C}) = 2742.96\text{ kJ/kg}$ ($\rho = 156.6\text{ kg/m}^3$)
> - $h(385\ ^\circ\text{C}) = 1907.52\text{ kJ/kg}$ and $h(415\ ^\circ\text{C}) = 2540.46\text{ kJ/kg}$
> $$\dot{Q}_{\text{ww}} = \dot{m}(h_{\text{out}} - h_{\text{in}}) = 500\text{ kg/s} \times (2742.96 - 1490.27)\text{ kJ/kg} = 626{,}345\text{ kW} = 626.35\text{ MW}$$
> $$\Delta h_{\text{pc}} = 2540.46 - 1907.52 = 632.94\text{ kJ/kg}$$
> $$\text{Fraction in } 385\text{ to }415\ ^\circ\text{C} = \frac{632.94}{2742.96 - 1490.27} \times 100\% = 50.5\%$$
>
> > [!success] Answer
> > - **Mass flux:** Vertical smooth tubes give $G = 828.6\text{ kg/(m}^2\cdot\text{s)}$ (prone to heat-transfer deterioration); $22^\circ$ spiral winding raises $G$ to **$2214.2\text{ kg/(m}^2\cdot\text{s)}$**.
> > - **Heat absorption:** Total $\dot{Q}_{\text{ww}} = 626.35\text{ MW}$, with **$50.5\%$** of the enthalpy rise occurring inside the narrow $30\text{ K}$ pseudo-critical band ($28.6\%$ of the temperature span).

---

## 3. Ultra-supercritical and A-USC metallurgy: creep, oxidation, and alloy selection

Walk into the penthouse above an ultra-supercritical boiler and look at the final superheater outlet header: it is a forged thick-walled steel cylinder that carries $28\text{ MPa}$ steam at $600\ ^\circ\text{C}$ and glows dull red beneath its mineral-wool insulation. Inside the furnace gas pass just meters away, final superheater tubes carry $600\text{ to }620\ ^\circ\text{C}$ steam while bathed in $1150\ ^\circ\text{C}$ corrosive coal flue gas, so their outer metal skin reaches $640\text{ to }660\ ^\circ\text{C}$. Thermodynamics does not stop engineers from building a $750\ ^\circ\text{C}$ steam plant; **metallurgy and economics** do. At temperatures above roughly $0.4\,T_{\text{melt}}$ (in kelvin), metals slowly stretch under constant stress until they fracture, even when the applied stress is far below room-temperature yield strength *(B&W 42e, Ch. 19, p. 19-4; IEA CCC/229, p. 18)*.

> [!info] Creep and 100,000-hour creep rupture strength
> **Creep** is time-dependent plastic deformation of a metal held under sustained mechanical stress at elevated temperature. It progresses through three stages: primary (decelerating strain rate), secondary (steady-state minimum creep rate), and tertiary (accelerating void coalescence leading to rupture).
>
> **100,000-hour creep rupture strength** ($\sigma_{r,10^5}$) is the stress that causes fracture after $100{,}000\text{ hours}$ ($\approx 11.4\text{ years}$) at a stated temperature. Alloy screening for USC and A-USC boilers uses a design benchmark of $\sigma_{r,10^5} \ge 100\text{ MPa}$ at the target service temperature.
>
> *(ASME BPVC Sec. II-D; IEA CCC/229, p. 19)*

### 3.1 Larson-Miller parameter and ASME Section I wall-thickness sizing

Running a $100{,}000$-hour ($11.4$-year) lab test for every candidate alloy is impractical during early screening. Engineers instead run accelerated rupture tests at slightly higher temperatures ($1{,}000\text{ to }30{,}000\text{ h}$) and extrapolate using the **Larson-Miller Parameter (LMP)** *(B&W 42e, Ch. 19, p. 19-6; EPRI/DOE A-USC, p. 8)*:

$$\text{LMP} = T\left(\log_{10} t_r + C\right)$$

where $T$ is absolute metal temperature ($\text{K}$), $t_r$ is time to rupture ($\text{h}$), and $C$ is a material constant (typically $C = 20$ for conservative ferritic/martensitic steel life estimates, and $C \approx 15\text{ to }20$ for nickel alloys). Because temperature multiplies the logarithm of time, a small temperature overshoot causes an exponential drop in component life.

Once ASME Section II-D establishes the maximum allowable stress $S$ (governed at USC temperatures by $67\%$ of average $100{,}000$-h rupture strength or $80\%$ of minimum rupture strength), **ASME BPVC Section I (PG-27)** sets the minimum required wall thickness $t$ for a cylindrical pipe or header of outside diameter $D_o$ under internal design pressure $P$ *(ASME BPVC Sec. I, PG-27.2.2, p. 25)*:

$$t = \frac{P D_o}{2 S E + 2 y P} + C_a$$

where $E$ is weld joint efficiency ($E = 1.0$ for seamless pipe), $y$ is a temperature-dependent plasticity factor ($y = 0.4$ for ferritic steels $\le 482\ ^\circ\text{C}$ and $y = 0.7$ at $\ge 566\ ^\circ\text{C}$), and $C_a$ is the corrosion/erosion allowance ($\text{mm}$).

Why does a stronger alloy matter beyond simply holding pressure? Because **thermal stress during start-up and load ramps scales with wall thickness squared** ($\sigma_{\text{th}} \propto \dot{T}\,t^2$). Using a weak low-alloy steel (like P22) at $28\text{ MPa} / 600\ ^\circ\text{C}$ produces an impossibly thick wall that cracks from thermal fatigue after only a few dozen start-ups.

### 3.2 The four boiler and turbine alloy families

Modern supercritical, USC, and A-USC plants match each temperature zone to the cheapest alloy that survives creep, fireside corrosion, and steam-side oxidation *(IEA CCC/229, p. 20; B&W 42e, Ch. 19, p. 19-9)*:

| Alloy family | Representative ASME grades | Nominal composition | Max metal temp. [$^\circ\text{C}$] | $\sigma_{r,10^5}$ at $600\ ^\circ\text{C}$ [MPa] | Typical USC / A-USC component role |
|---|---|---|---|---|---|
| Low-alloy ferritic steel | T11/P11, T22/P22, T23/T24 | $1.25\text{ to }2.25\text{Cr-1Mo}$ (T23 adds W, V) | $540\text{ to }565$ | $\approx 34$ (T22) | Furnace waterwalls, economizer, primary SH |
| $9\text{ to }12\%$ Cr martensitic (CSEF) | T91/P91, T92/P92 | $9\text{Cr-1Mo-V-Nb}$ (P92 replaces Mo with $1.8\text{W}$) | $600\text{ to }625$ | $100$ (P91) / $128$ (P92) | Thick main-steam & hot-reheat headers, steam piping, HP/IP rotors |
| Austenitic stainless steel | TP347HFG, Super304H, HR3C | $18\text{Cr-9Ni-3Cu-Nb-N}$ (Super304H); $25\text{Cr-20Ni}$ (HR3C) | $650\text{ to }680$ | $175$ (Super304H) | Thin-walled final SH and RH tubing |
| Nickel-base superalloy | Alloy 617, Alloy 740H, Haynes 282 | Ni-22Cr-12Co-9Mo (617); Ni-25Cr-20Co $\gamma'$ (740H) | $720\text{ to }760$ | $> 200$ at $700\ ^\circ\text{C}$ (740H) | A-USC ($700\text{ to }760\ ^\circ\text{C}$) final SH/RH, headers, HP blades |

![[sc-04-metallurgy-creep-strength.webp|540]]
*100,000-hour creep rupture strength versus metal temperature across the four boiler alloy families, showing the 100 MPa design benchmark and SC, USC, and A-USC operating bands (synthesized from EPRI / IEA CCC/229 data).*

> [!tip] Quick fact
> - **Why austenitic steels (Super304H, HR3C) are used for thin tubes but NOT thick headers:** austenitic stainless steels have roughly $40\%$ higher thermal expansion ($\alpha$) and $35\%$ lower thermal conductivity ($k$) than $9\%$ Cr ferritic-martensitic steels (P91/P92), causing severe thermal-fatigue cracking in thick-walled headers during load cycling.
> - **P91 vs. P92:** Replacing half the molybdenum in P91 with tungsten ($1.8\%$ W) and adding trace boron lifts $100{,}000$-h creep rupture strength at $600\ ^\circ\text{C}$ from $\approx 100\text{ MPa}$ to $\approx 128\text{ MPa}$ and reduces header wall thickness by about $17\%$.

### 3.3 High-temperature degradation mechanisms

Even when bulk creep strength is adequate, three localized damage modes govern USC maintenance *(IEA CCC/229, p. 20; B&W 42e, Ch. 19, p. 19-9)*:

- **Type IV weld cracking:** During welding of CSEF steels (P91/P92), the narrow intercritical / fine-grained heat-affected zone (FGHAZ) heated just above $A_{c1}$ ($\approx 800\text{ to }830\ ^\circ\text{C}$) loses its fine carbonitride precipitate strengthening. Under long-term creep, cavitation concentrates in this soft band, reducing cross-weld rupture strength by $20\%\text{ to }30\%$ below parent metal. Strict preheat ($200\text{ to }250\ ^\circ\text{C}$) and post-weld heat treatment (PWHT at $750\text{ to }770\ ^\circ\text{C}$) are mandatory.
- **Steam-side oxidation and solid-particle erosion (SPE):** Above $560\ ^\circ\text{C}$, superheated steam reacts with tube inner walls to grow magnetite ($\text{Fe}_3\text{O}_4$) and Fe-Cr spinel oxide scales. The scale forms a thermal insulator (raising tube metal temperature) and spalls off during cooling transients; hard oxide flakes fly into the HP turbine first-stage nozzles and cause **solid-particle erosion** that degrades stage efficiency. Fine-grained austenitic steels (TP347HFG, Super304H) form a thin, adherent chromia ($\text{Cr}_2\text{O}_3$) layer that resists spalling.
- **Fireside coal-ash corrosion:** Sulfur and alkali metals (Na, K) in coal ash form molten alkali-iron trisulfates ($\text{Na}_3\text{Fe}(\text{SO}_4)_3$) that dissolve protective oxide films, peaking in a bell-shaped attack band between $620\ ^\circ\text{C}$ and $720\ ^\circ\text{C}$. High-chromium alloys ($25\%$ Cr, such as HR3C or Alloy 740H) are required when burning high-sulfur coals in USC/A-USC final superheaters.

> [!example] Worked Example 4. ASME Section I Main Steam Pipe Wall Thickness (P22 vs. P91 vs. P92)
> A USC main steam line carries steam at design pressure $P = 28.0\text{ MPa}$ and design metal temperature $600\ ^\circ\text{C}$ in a seamless pipe of outside diameter $D_o = 406.4\text{ mm}$ ($16\text{ in}$ NPS). Using ASME BPVC Section I (PG-27) with $E = 1.0$, $y = 0.7$, $C_a = 0$, and steel density $\rho = 7800\text{ kg/m}^3$, compare the minimum required wall thickness and mass per meter for P22 ($S = 26\text{ MPa}$), P91 ($S = 68\text{ MPa}$), and P92 ($S = 86\text{ MPa}$). *(Author-constructed ASME PG-27 example)*
>
> **Basis.** ASME BPVC Section I formula $t = P D_o / (2 S E + 2 y P)$; representative Section II-D allowable stresses at $600\ ^\circ\text{C}$.
>
> **Step 1. P22 ($2.25\text{Cr-1Mo}$, $S = 26.0\text{ MPa}$)**
> $$t_{\text{P22}} = \frac{28.0\text{ MPa} \times 406.4\text{ mm}}{2(26.0\text{ MPa})(1.0) + 2(0.7)(28.0\text{ MPa})} = \frac{11{,}379.2}{52.0 + 39.2} = 124.77\text{ mm}$$
> $$D_i = 406.4 - 2(124.77) = 156.86\text{ mm}$$
> $$m'_{\text{P22}} = \frac{\pi}{4}(0.4064^2 - 0.15686^2)\text{ m}^2 \times 7800\text{ kg/m}^3 = 861.1\text{ kg/m}$$
>
> **Step 2. P91 ($9\text{Cr-1Mo-V}$, $S = 68.0\text{ MPa}$)**
> $$t_{\text{P91}} = \frac{11{,}379.2}{2(68.0)(1.0) + 39.2} = \frac{11{,}379.2}{175.2} = 64.95\text{ mm}$$
> $$D_i = 406.4 - 2(64.95) = 276.50\text{ mm}, \quad m'_{\text{P91}} = 543.4\text{ kg/m}$$
>
> **Step 3. P92 ($9\text{Cr-1.8W-V-Nb}$, $S = 86.0\text{ MPa}$)**
> $$t_{\text{P92}} = \frac{11{,}379.2}{2(86.0)(1.0) + 39.2} = \frac{11{,}379.2}{211.2} = 53.88\text{ mm}$$
> $$D_i = 406.4 - 2(53.88) = 298.64\text{ mm}, \quad m'_{\text{P92}} = 465.4\text{ kg/m}$$
>
> > [!success] Answer
> > - **P22:** $t = 124.77\text{ mm}$ ($861.1\text{ kg/m}$) : mechanically impractical and prone to immediate thermal-fatigue cracking.
> > - **P91:** $t = 64.95\text{ mm}$ ($543.4\text{ kg/m}$) : cuts wall thickness by $47.9\%$ versus P22.
> > - **P92:** $t = 53.88\text{ mm}$ ($465.4\text{ kg/m}$) : cuts wall thickness by $56.8\%$ versus P22 and $17.0\%$ versus P91, while widening the internal steam bore from $157\text{ mm}$ to $299\text{ mm}$.

> [!example] Worked Example 5. Larson-Miller Creep Life Sensitivity to Overheating
> A P91 superheater outlet header is designed for a $100{,}000$-hour ($11.4$-year) creep rupture life at a metal temperature of $600\ ^\circ\text{C}$ using Larson-Miller constant $C = 20$. If internal oxide scaling or poor attemperation raises the sustained metal temperature at the same operating stress to (a) $615\ ^\circ\text{C}$ and (b) $625\ ^\circ\text{C}$, find the resulting creep rupture life. *(Author-constructed LMP example)*
>
> **Basis.** Constant applied hoop stress implies constant Larson-Miller Parameter $\text{LMP} = T(\log_{10} t_r + C)$ with $T$ in kelvin and $C = 20$.
>
> **Step 1. Design Larson-Miller Parameter at $600\ ^\circ\text{C}$**
> $$T_1 = 600 + 273.15 = 873.15\text{ K}, \quad \log_{10}(100{,}000) = 5.0000$$
> $$\text{LMP} = 873.15\text{ K} \times (5.0000 + 20) = 21{,}828.75\text{ K}$$
>
> **Step 2. Rupture life at $T_2 = 615\ ^\circ\text{C}$ ($888.15\text{ K}$)**
> $$\log_{10} t_{r,2} = \frac{\text{LMP}}{T_2} - C = \frac{21{,}828.75}{888.15} - 20 = 24.5778 - 20 = 4.5778$$
> $$t_{r,2} = 10^{4.5778} = 37{,}825\text{ h} \quad \left(\frac{37{,}825}{8760} = 4.32\text{ years}\right)$$
>
> **Step 3. Rupture life at $T_3 = 625\ ^\circ\text{C}$ ($898.15\text{ K}$)**
> $$\log_{10} t_{r,3} = \frac{21{,}828.75}{898.15} - 20 = 24.3041 - 20 = 4.3041$$
> $$t_{r,3} = 10^{4.3041} = 20{,}143\text{ h} \quad \left(\frac{20{,}143}{8760} = 2.30\text{ years}\right)$$
>
> > [!success] Answer
> > A $15\ ^\circ\text{C}$ overheating excursion slashes creep rupture life by **$62.2\%$** (from $11.4\text{ yr}$ to **$4.32\text{ yr}$**); a $25\ ^\circ\text{C}$ excursion slashes it by **$79.9\%$** (down to **$2.30\text{ yr}$**).

---

## 4. Sliding-pressure operation, Stodola's cone law, and part-load control

When grid electricity demand drops overnight from $600\text{ MW}$ to $300\text{ MW}$, the power plant must cut its steam mass flow rate roughly in half. In a conventional subcritical drum plant, the boiler stays locked at full rated pressure ($16.5\text{ MPa}$) while heavy hydraulic governor valves upstream of the HP turbine pinch closed to choke the flow down to half. That valve throttling destroys available work (exergy), cools the steam entering the thick HP turbine rotor by $40\text{ to }50\ ^\circ\text{C}$ through Joule-Thomson expansion, and forces the boiler feed pump to keep pumping against full boiler pressure even though half of that pressure is immediately wasted across the control valve *(Cotton, Ch. 4, p. 88; El-Wakil, Ch. 5, p. 214)*.

Once-through supercritical boilers remove the thick steam drum that limits pressure-change rates, allowing the entire unit to operate in **sliding-pressure mode**: the turbine control valves stay wide open (or nearly wide open), and the boiler firing rate and variable-speed feed pump slide the main steam pressure downward in proportion to load.

> [!info] Sliding-pressure operation
> **Sliding-pressure operation** is a steam power plant control strategy in which turbine governor valves remain wide open (or near-open) over the mid-to-upper load range, and unit output is varied by adjusting boiler firing rate and feedwater pump speed so main steam pressure varies proportionally with steam mass flow.
>
> *(Cotton, Ch. 4, p. 90; B&W 42e, Ch. 18, p. 18-14)*

### 4.1 Stodola's cone law (ellipse law)

How does a multistage steam turbine respond when its governor valves are wide open and main steam pressure drops? Across a group of high-pressure turbine stages with fixed nozzle geometry, mass flow rate follows **Stodola's cone law** (also called Stodola's ellipse law) *(Cotton, Ch. 3, p. 56)*:

$$\frac{\dot{m}}{\dot{m}_0} = \frac{P_1}{P_{1,0}} \sqrt{\frac{T_{1,0}}{T_1}} \sqrt{\frac{1 - (P_2/P_1)^2}{1 - (P_{2,0}/P_{1,0})^2}}$$

where subscript $0$ denotes full-load design conditions, $P_1$ and $T_1$ are turbine-group inlet pressure and absolute temperature ($\text{K}$), and $P_2$ is group exhaust pressure. In a condensing or multi-stage HP turbine where $P_2/P_1$ is small (typically $0.18\text{ to }0.22$) or remains nearly constant because downstream stages also follow Stodola's law, the pressure-ratio square root cancels to unity:

$$\frac{\dot{m}}{\dot{m}_0} \approx \frac{P_1}{P_{1,0}} \sqrt{\frac{T_{1,0}}{T_1}}$$

When boiler attemperation holds main steam temperature constant ($T_1 = T_{1,0}$), **main steam pressure slides linearly with mass flow**: $P_1 / P_{1,0} \approx \dot{m} / \dot{m}_0$. Look at what happens to the volumetric flow rate entering the HP first-stage nozzles: because specific volume $v_1 \propto T_1 / P_1$ (approximately ideal-gas scaling at high superheat), the product $\dot{V}_1 = \dot{m}\,v_1$ stays nearly **constant** across the entire sliding-pressure load range! Constant volumetric flow preserves the steam jet velocity $V_1$ and blade speed ratio $\rho = U/V_1$ (from [[Steam Prime Movers (Nozzles, Turbines and Engines)]] Section 3.3), so HP stage aerodynamic efficiency stays flat even at $50\%$ load.

### 4.2 Comparing the four part-load governing modes

| Governing mode | Main steam pressure at 50% load | Throttling loss | BFP shaft power at 50% load | HP first-stage temp. stability | Spinning reserve (grid response) |
|---|---|---|---|---|---|
| Constant-pressure throttling | $100\%$ rated | High ($\Delta s > 0$) | High ($\approx 45\%\text{ to }50\%$ full-load) | Poor ($40\text{ to }50\ ^\circ\text{C}$ drop) | Fast (high stored boiler energy) |
| Nozzle-group (partial-arc) | $100\%$ rated | Low at valve points | High ($\approx 45\%\text{ to }50\%$ full-load) | Moderate ($25\text{ to }40\ ^\circ\text{C}$ drop) | Fast |
| Pure sliding pressure (VWO) | $\approx 50\%$ rated | Zero | Lowest ($\approx 22\%\text{ to }26\%$ full-load) | Best ($\approx 0\ ^\circ\text{C}$ change) | Slow (limited by firing ramp) |
| **Hybrid (modified) sliding** | $\approx 55\%\text{ to }60\%$ rated | Very small | Very low ($\approx 25\%\text{ to }30\%$ full-load) | Very good ($< 10\ ^\circ\text{C}$ change) | Good ($5\%\text{ to }10\%$ immediate valve reserve) |

> [!tip] Quick fact
> - Real supercritical utility units almost always run **hybrid (modified) sliding pressure**: governor valves stay $85\%\text{ to }90\%$ open so they can snap to $100\%$ open within seconds to arrest a grid frequency drop (primary frequency response), while still capturing almost all of the feed-pump power and thermal-fatigue benefits of sliding pressure.
> - Below $30\%\text{ to }40\%$ load, sliding pressure hits a minimum subcritical floor (typically $8\text{ to }10\text{ MPa}$), and the unit switches back to constant-pressure throttling with boiler recirculation active.

### 4.3 Three physical payoffs of sliding-pressure operation

1. **Boiler feed pump (BFP) power savings:** Pump shaft power scales as $\dot{W}_{\text{BFP}} = \dot{m}\,v_{\text{fw}}\,(P_{\text{disch}} - P_{\text{in}})/\eta_p$. Under constant-pressure throttling, $P_{\text{disch}}$ stays high so $\dot{W}_{\text{BFP}} \propto \dot{m}$ (cutting load to $50\%$ only halves pump power). Under sliding pressure, both $\dot{m}$ and $P_{\text{disch}}$ fall by half, so $\dot{W}_{\text{BFP}} \propto \dot{m}^2$ , so cutting load to $50\%$ drops BFP power to roughly **$25\%$** of full-load power! In a $600\text{ MW}$ supercritical plant where the BFP draws $18\text{ MW}$ at full load ($3\%$ of gross output), sliding pressure saves over $4\text{ MW}$ of auxiliary power at half load.
2. **Elimination of throttling irreversibility:** Throttling across a partially closed valve is isenthalpic ($h_{\text{after}} = h_{\text{before}}$) but generates entropy ($\Delta s > 0$) and lowers the available isentropic enthalpy drop across the HP turbine.
3. **Thermal-fatigue protection for thick HP rotors and casings:** Holding HP first-stage steam temperature flat across $40\%\text{ to }100\%$ load eliminates the $40\text{ to }50\ ^\circ\text{C}$ temperature swings that drive low-cycle thermal fatigue cracks in the HP rotor wheel grooves.

![[sc-05-sliding-vs-throttle-partload.webp|580]]
*Exact IAPWS-IF97 part-load comparison for a 25 MPa / 600 °C unit from 40% to 100% load: (a) boiler feed pump power savings and (b) HP turbine first-stage temperature stability.*

> [!example] Worked Example 6. Part-Load Comparison: Constant-Pressure Throttling vs. Pure Sliding Pressure at 50% Load
> A supercritical steam plant operates at full load with $\dot{m}_0 = 500\text{ kg/s}$, main steam at $P_{1,0} = 25.0\text{ MPa}$ and $T_{1,0} = 600\ ^\circ\text{C}$, HP exhaust at $P_{2,0} = 5.0\text{ MPa}$, and $\eta_{\text{HP}} = 0.88$. Boiler and piping friction drop is $\Delta P_{\text{fric},0} = 2.5\text{ MPa}$ at full load (scaling with $\dot{m}^2$). Subcooled feedwater enters the variable-speed BFP from the deaerator at $0.8\text{ MPa}, 165\ ^\circ\text{C}$ ($v_{\text{fw}} = 0.001108\text{ m}^3/\text{kg}$, $\eta_{\text{BFP}} = 0.84$). At $50\%$ steam flow ($\dot{m} = 250\text{ kg/s}$, HP exhaust $P_2 = 2.5\text{ MPa}$), compare:
> (a) **Constant-pressure throttle governing** (boiler held at $25.0\text{ MPa}, 600\ ^\circ\text{C}$; governor valve throttles steam to $12.5\text{ MPa}$).
> (b) **Pure sliding-pressure operation** (valves wide open; boiler pressure slides to $12.5\text{ MPa}$ while holding $T_1 = 600\ ^\circ\text{C}$).
> Find the HP inlet temperature, throttling entropy generation, HP shaft power, BFP power, and combined net power gain on the HP+BFP block. *(Author-constructed IAPWS-IF97 example)*
>
> **Basis.** Stodola's law sets turbine inlet pressure at $50\%$ flow to $12.5\text{ MPa}$ and HP exhaust to $2.5\text{ MPa}$. Friction drop at $50\%$ flow is $\Delta P_{\text{fric}} = 2.5 \times 0.5^2 = 0.625\text{ MPa}$. Steam states from IAPWS-IF97.
>
> **Step 1. Full-load reference states ($500\text{ kg/s}$, $25.0\text{ MPa}, 600\ ^\circ\text{C}$)**
> Boiler exit: $h_{1,0} = 3493.69\text{ kJ/kg}$, $s_{1,0} = 6.3638\text{ kJ/(kg}\cdot\text{K)}$
> Full-load BFP discharge: $P_{\text{disch},0} = 25.0 + 2.5 = 27.5\text{ MPa}$
> $$\dot{W}_{\text{BFP},0} = \frac{\dot{m}_0\,v_{\text{fw}}\,(P_{\text{disch},0} - P_{\text{in}})}{\eta_{\text{BFP}}} = \frac{500\text{ kg/s} \times 0.001108\text{ m}^3/\text{kg} \times (27.5 - 0.8) \times 10^3\text{ kPa}}{0.84 \times 1000} = 17.61\text{ MW}$$
>
> **Step 2. Case (a): Constant-pressure throttling at $50\%$ load ($250\text{ kg/s}$)**
> Isenthalpic throttling from $25.0\text{ MPa}$ to $12.5\text{ MPa}$ at $h_{\text{th}} = 3493.69\text{ kJ/kg}$ (IAPWS-IF97):
> - $T_{\text{th}} = 556.60\ ^\circ\text{C}$ (a temperature drop of $600.00 - 556.60 = 43.40\ ^\circ\text{C}$)
> - $s_{\text{th}} = 6.6524\text{ kJ/(kg}\cdot\text{K)}$, so $\Delta s_{\text{throttle}} = 6.6524 - 6.3638 = +0.2886\text{ kJ/(kg}\cdot\text{K)}$
> HP expansion to $P_2 = 2.5\text{ MPa}$: $h_{2s,\text{th}} = 3013.33\text{ kJ/kg}$
> $$h_{2,\text{th}} = 3493.69 - 0.88(3493.69 - 3013.33) = 3070.97\text{ kJ/kg}$$
> $$\dot{W}_{\text{HP,th}} = 250\text{ kg/s} \times (3493.69 - 3070.97)\text{ kJ/kg} \times 10^{-3} = 105.68\text{ MW}$$
> BFP discharge pressure: $P_{\text{disch,th}} = 25.0 + 0.625 = 25.625\text{ MPa}$
> $$\dot{W}_{\text{BFP,th}} = \frac{250 \times 0.001108 \times (25.625 - 0.8)}{0.84} = 8.19\text{ MW}$$
> $$\dot{W}_{\text{net,th}} = 105.68 - 8.19 = 97.49\text{ MW}$$
>
> **Step 3. Case (b): Pure sliding pressure at $50\%$ load ($250\text{ kg/s}$)**
> HP inlet ($12.5\text{ MPa}, 600.00\ ^\circ\text{C}$, zero throttling drop): $h_{1,\text{sp}} = 3604.77\text{ kJ/kg}$, $s_{1,\text{sp}} = 6.7829\text{ kJ/(kg}\cdot\text{K)}$
> HP expansion to $P_2 = 2.5\text{ MPa}$: $h_{2s,\text{sp}} = 3090.42\text{ kJ/kg}$
> $$h_{2,\text{sp}} = 3604.77 - 0.88(3604.77 - 3090.42) = 3152.14\text{ kJ/kg}$$
> $$\dot{W}_{\text{HP,sp}} = 250 \times (3604.77 - 3152.14) \times 10^{-3} = 113.16\text{ MW}$$
> BFP discharge pressure: $P_{\text{disch,sp}} = 12.5 + 0.625 = 13.125\text{ MPa}$
> $$\dot{W}_{\text{BFP,sp}} = \frac{250 \times 0.001108 \times (13.125 - 0.8)}{0.84} = 4.06\text{ MW}$$
> $$\dot{W}_{\text{net,sp}} = 113.16 - 4.06 = 109.09\text{ MW}$$
>
> **Step 4. Net sliding-pressure advantage**
> - Extra HP turbine work: $113.16 - 105.68 = +7.48\text{ MW}$
> - BFP power saved: $8.19 - 4.06 = 4.12\text{ MW}$ ($50.4\%$ BFP reduction)
> - Combined HP+BFP net gain: $109.09 - 97.49 = +11.60\text{ MW}$
>
> > [!success] Answer
> > - **Constant-pressure throttling:** $T_{\text{HP,in}} = 556.6\ ^\circ\text{C}$ ($-43.4\ ^\circ\text{C}$ shock), $\Delta s_{\text{th}} = +0.2886\text{ kJ/(kg}\cdot\text{K)}$, $\dot{W}_{\text{HP}} = 105.68\text{ MW}$, $\dot{W}_{\text{BFP}} = 8.19\text{ MW}$.
> > - **Pure sliding pressure:** $T_{\text{HP,in}} = 600.0\ ^\circ\text{C}$ ($0\ ^\circ\text{C}$ drop), $\dot{W}_{\text{HP}} = 113.16\text{ MW}$, $\dot{W}_{\text{BFP}} = 4.06\text{ MW}$ ($50.4\%$ less pump power). The combined net gain on the HP+BFP block is **$+11.60\text{ MW}$**.

---

## 5. Integrating supercritical steam plants with modern grids and renewables

Modern power systems with high shares of solar photovoltaics and wind generation no longer run thermal power plants at flat $100\%$ baseload year-round. Instead, coal and biomass steam units must ramp down during midday solar peaks and climb steeply at sunset. Because Benson once-through supercritical boilers eliminate the thick-walled steam drum (whose $150\text{ to }200\text{ mm}$ wall limits subcritical heating and cooling rates to $1\%\text{ to }2\%$ MCR/min) and pair naturally with hybrid sliding-pressure control, well-designed USC units achieve **load ramp rates of $3\%\text{ to }6\%$ MCR/min** and **minimum stable loads down to $25\%\text{ to }35\%$ MCR** using their start-up recirculation loop *(IEA CCC/229, p. 11; EPRI/DOE A-USC, p. 3)*.

At the same time, raising net thermal efficiency from a subcritical $35.5\%$ to a USC $44.0\%$ (LHV) cuts specific $\text{CO}_2$ emissions for bituminous coal from roughly $959\text{ kg/MWh}_e$ down to $774\text{ kg/MWh}_e$ (a $19\%$ reduction per megawatt-hour generated), and moving to A-USC at $49.5\%$ drops emissions to roughly $688\text{ kg/MWh}_e$. High baseline efficiency also lowers the energy penalty when post-combustion carbon capture (amine scrubbing) is retrofitted to a thermal plant.

![[sc-06-efficiency-co2-tradeoff.webp|540]]
*Specific CO₂ emissions per electrical megawatt-hour versus net plant thermal efficiency (LHV basis) across Subcritical, SC, USC, and A-USC bituminous coal plants.*

> [!tip] Quick fact
> - Specific $\text{CO}_2$ emissions scale inversely with net efficiency: $e_{\text{CO}_2} = e_{\text{fuel}} / \eta_{\text{net}}$ (for bituminous coal, $e_{\text{fuel}} \approx 340.6\text{ kg CO}_2/\text{MWh}_{\text{th}}$ on an LHV basis).
> - Because drumless Benson boilers hold less water inventory and run thinner headers (P91/P92), they ramp $2\text{ to }3$ times faster than subcritical drum boilers, so they follow intermittent solar and wind output more effectively.

---

## 6. Self-checks

> [!question]- 1. Why is it physically impossible to operate a natural-circulation drum boiler at $25\text{ MPa}$?
> > [!success]- Answer
> > Water's critical pressure is $22.064\text{ MPa}$. At $25\text{ MPa}$, no distinct liquid and vapor phases exist ($h_{fg} = 0$), so gravity cannot separate steam from water inside a drum and no two-phase buoyancy head exists to drive natural circulation. Only a forced-flow once-through (Benson) boiler can operate above $22.064\text{ MPa}$.

> [!question]- 2. What happens to the isobaric specific heat $c_p$ and density $\rho$ of supercritical water as it passes through the pseudo-critical temperature $T_{\text{pc}}$?
> > [!success]- Answer
> > Specific heat $c_p$ rises to a sharp peak at $T_{\text{pc}}$ ($71.1\text{ kJ/(kg}\cdot\text{K)}$ at $25\text{ MPa}$, $384.9\ ^\circ\text{C}$) while density drops steeply from liquid-like values ($\approx 600\text{ to }700\text{ kg/m}^3$) to vapor-like values ($\approx 150\text{ kg/m}^3$). As pressure increases further above $P_{\text{crit}}$, $T_{\text{pc}}$ shifts higher and the $c_p$ peak becomes shorter and broader.

> [!question]- 3. Why do USC boilers use austenitic stainless steel (Super304H) for thin final superheater tubes, yet switch back to ferritic-martensitic steel (P91/P92) for thick main steam headers?
> > [!success]- Answer
> > Austenitic stainless steels have higher creep strength and oxidation resistance for thin-walled tubing, but they have roughly $40\%$ higher thermal expansion and $35\%$ lower thermal conductivity than $9\%$ Cr ferritic-martensitic steels. In thick-walled headers, that combination generates severe thermal-fatigue stresses during start-ups and load changes, so P91 or P92 is used instead.

> [!question]- 4. A P92 header is rated for $100{,}000\text{ h}$ at $610\ ^\circ\text{C}$ ($C = 20$). Without a calculator, does a $15\ ^\circ\text{C}$ temperature overshoot cut its life by about $10\%$, $30\%$, or more than $50\%$?
> > [!success]- Answer
> > More than $50\%$ (specifically about $62\%$, dropping life from $100{,}000\text{ h}$ to roughly $38{,}000\text{ h}$). Because $T$ multiplies $\log_{10} t_r + 20$ in the Larson-Miller equation, a small percentage increase in absolute temperature causes an exponential drop in rupture time.

> [!question]- 5. Under pure sliding-pressure operation with constant main steam temperature, how do boiler feed pump power and HP first-stage volumetric flow behave when steam flow drops to $50\%$?
> > [!success]- Answer
> > By Stodola's cone law, main steam pressure drops to $50\%$ of rated pressure. Because both mass flow and pump discharge head are roughly halved, boiler feed pump power drops to roughly $25\%$ of full-load power ($\dot{W}_{\text{BFP}} \propto \dot{m}^2$). Meanwhile, specific volume doubles as pressure halves, so HP inlet volumetric flow $\dot{V}_1 = \dot{m}v_1$ stays nearly constant.

> [!question]- 6. Why do real utility supercritical plants use hybrid (modified) sliding pressure instead of pure valve-wide-open sliding pressure?
> > [!success]- Answer
> > Pure sliding pressure has slow grid frequency response because raising power requires ramping boiler firing and feedwater flow first. Holding the governor valves slightly throttled ($85\%\text{ to }90\%$ open) preserves a $5\%\text{ to }10\%$ pressure reserve that can open immediately to arrest sudden grid frequency drops while retaining nearly all of the part-load efficiency and thermal-stress benefits.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Supercritical Reheat Cycle Efficiency and Coal Rate
- **Spot it:** Given $P_1 > 22.06\text{ MPa}$, $T_1$, reheat state $(P_{\text{rh}}, T_{\text{rh}})$, condenser pressure $P_{\text{cond}}$, and component efficiencies ($\eta_{\text{HP}}, \eta_{\text{LP}}, \eta_p, \eta_b, \eta_{mg}$); asked for $\eta_{\text{cycle}}$, $\eta_{\text{net}}$, heat rate, or coal rate.
- **3-Minute Steps:**
  1. Look up $h_1, s_1$ at $(P_1, T_1)$ and find $h_{2s}$ at $(P_{\text{rh}}, s_1)$; compute $h_2 = h_1 - \eta_{\text{HP}}(h_1 - h_{2s})$.
  2. Look up $h_3, s_3$ at $(P_{\text{rh}}, T_{\text{rh}})$ and find $h_{4s}$ at $(P_{\text{cond}}, s_3)$; compute $h_4 = h_3 - \eta_{\text{LP}}(h_3 - h_{4s})$ and check $x_4 \ge 0.88$.
  3. Compute pump work $w_p \approx v_5(P_1 - P_{\text{cond}})/\eta_p$ (watch units: $\text{m}^3/\text{kg} \times \text{kPa} = \text{kJ/kg}$), then $h_6 = h_5 + w_p$.
  4. Compute $w_{\text{net}} = (h_1 - h_2) + (h_3 - h_4) - w_p$, $q_{\text{in}} = (h_1 - h_6) + (h_3 - h_2)$, $\eta_{\text{cycle}} = w_{\text{net}}/q_{\text{in}}$, $\eta_{\text{net}} = \eta_{\text{cycle}}\eta_b\eta_{mg}$, and $\text{HR}_{\text{net}} = 3600/\eta_{\text{net}}$.
- **Traps & conventions:** Never neglect pump work at supercritical pressures! At $28\text{ MPa}$, $w_p \approx 33\text{ kJ/kg}$ ($2\%$ of turbine work), whereas at $3\text{ MPa}$ it is only $3.5\text{ kJ/kg}$. Also verify whether coal heating value is LHV or HHV.
- **Sanity check:** Single-reheat USC cycle without FWHs gives $\eta_{\text{cycle}} \approx 42\%\text{ to }44\%$; with full regeneration, $\eta_{\text{net}} \approx 42\%\text{ to }46\%$ (LHV) and $\text{HR}_{\text{net}} \approx 7800\text{ to }8600\text{ kJ/kWh}$.

### Pattern 2: ASME Section I Pipe/Tube Wall Thickness
- **Spot it:** Given design pressure $P$, outside diameter $D_o$, allowable stress $S$ (for P22, P91, P92, etc.), joint efficiency $E$, and $y$-factor; asked for minimum wall thickness $t$ or pipe mass per meter.
- **3-Minute Steps:**
  1. Confirm $P$ and $S$ are in identical pressure units ($\text{MPa}$ or $\text{psi}$).
  2. Apply $t = \dfrac{P D_o}{2 S E + 2 y P} + C_a$ (do not use the thin-wall formula $PD/(2S)$ when $P$ is $25\text{ to }35\text{ MPa}$).
  3. Compute $D_i = D_o - 2t$ and $m' = \rho \frac{\pi}{4}(D_o^2 - D_i^2)$ if mass per meter is requested.
- **Traps & conventions:** Using $y = 0.4$ instead of $y = 0.7$ for ferritic steels at $600\ ^\circ\text{C}$ overpredicts thickness; forgetting the $2yP$ term in the denominator overpredicts thickness by $20\%\text{ to }40\%$ at supercritical pressures.
- **Sanity check:** For a $406\text{ mm}$ OD main steam pipe at $28\text{ MPa}, 600\ ^\circ\text{C}$, P91/P92 walls sit around $50\text{ to }70\text{ mm}$ ($t/D_o \approx 0.13\text{ to }0.17$).

### Pattern 3: Larson-Miller Creep Rupture Life Extrapolation
- **Spot it:** Given design temperature $T_1$, design rupture life $t_{r,1}$ (usually $100{,}000\text{ h}$), constant $C$ (usually $20$), and a new operating temperature $T_2$ at the same stress; asked for $t_{r,2}$.
- **3-Minute Steps:**
  1. Convert both temperatures to kelvin: $T_1 = t_1 + 273.15$, $T_2 = t_2 + 273.15$.
  2. Compute $\text{LMP} = T_1(\log_{10} t_{r,1} + C)$.
  3. Solve $\log_{10} t_{r,2} = \text{LMP}/T_2 - C$, then $t_{r,2} = 10^{\log_{10} t_{r,2}}$.
- **Traps & conventions:** Using $^\circ\text{C}$ instead of $\text{K}$ or natural log $\ln$ instead of base-10 $\log_{10}$ destroys the answer.
- **Sanity check:** Every $+10\text{ to }+15\ ^\circ\text{C}$ increase near $600\ ^\circ\text{C}$ cuts creep rupture life roughly in half.

### Pattern 4: Stodola Cone Law and Sliding-Pressure BFP Power
- **Spot it:** Given full-load flow $\dot{m}_0$, pressure $P_{1,0}$, temperature $T_{1,0}$, and part-load flow $\dot{m}$; asked for sliding-pressure inlet $P_1$, throttling temperature drop, or BFP power savings.
- **3-Minute Steps:**
  1. Compute $P_1 = P_{1,0}(\dot{m}/\dot{m}_0)\sqrt{T_1/T_{1,0}}$ (simplifies to $P_1 = P_{1,0}(\dot{m}/\dot{m}_0)$ when $T_1 = T_{1,0}$).
  2. For throttling, hold $h_{\text{th}} = h_{1,0}$ at pressure $P_1$ to read $T_{\text{th}}$ and $s_{\text{th}}$; entropy generated is $\Delta s = s_{\text{th}} - s_{1,0}$.
  3. For BFP power, scale boiler friction drop as $\Delta P_{\text{fric}} = \Delta P_{\text{fric},0}(\dot{m}/\dot{m}_0)^2$, set $P_{\text{disch}} = P_{\text{boiler}} + \Delta P_{\text{fric}}$, and evaluate $\dot{W}_{\text{BFP}} = \dot{m}\,v_{\text{fw}}(P_{\text{disch}} - P_{\text{in}})/\eta_{\text{BFP}}$.
- **Traps & conventions:** Remember that under constant-pressure throttling, $P_{\text{boiler}}$ stays at $P_{1,0}$ even though turbine inlet pressure drops to $P_1$.
- **Sanity check:** At $50\%$ flow, sliding-pressure BFP power should be close to $23\%\text{ to }26\%$ of full-load BFP power (roughly half of constant-pressure BFP power).

---

## Appendix A. Formula sheet

| Quantity | Formula | Symbols and units |
|---|---|---|
| Critical point of water | $P_{\text{crit}} = 22.064\text{ MPa},\; T_{\text{crit}} = 373.946\ ^\circ\text{C}$ | $\rho_{\text{crit}} = 322\text{ kg/m}^3$, $h_{fg} = 0$ (IAPWS-IF97) |
| Mean temp. of heat addition | $T_{\text{m,in}} = \dfrac{q_{\text{in}}}{\Delta s_{\text{in}}}$ | $T_{\text{m,in}}$ [K], $q_{\text{in}}$ [kJ/kg], $\Delta s_{\text{in}}$ [kJ/(kg·K)] |
| Single-reheat cycle efficiency | $\eta_{\text{cycle}} = \dfrac{(h_1 - h_2) + (h_3 - h_4) - w_p}{(h_1 - h_6) + (h_3 - h_2)}$ | $h, w_p$ [kJ/kg] |
| Net plant efficiency & heat rate | $\eta_{\text{net}} = \eta_{\text{cycle}}\,\eta_b\,\eta_{mg},\quad \text{HR}_{\text{net}} = \dfrac{3600}{\eta_{\text{net}}}$ | $\text{HR}_{\text{net}}$ [kJ/kWh] |
| Specific coal consumption | $\dot{m}_{\text{coal}} = \dfrac{\dot{W}_{\text{net}}\,\text{HR}_{\text{net}}}{\text{LHV}}$ | $\dot{W}_{\text{net}}$ [kW], LHV [kJ/kg], $\dot{m}_{\text{coal}}$ [kg/h] |
| Spiral-wound tube count | $N_{\text{spiral}} = \dfrac{\text{Perimeter}\cdot\sin\theta}{p}$ | $\theta$ = inclination from horizontal, $p$ = tube pitch [m] |
| Tube internal mass flux | $G = \dfrac{\dot{m}}{N A_i} = \dfrac{4\dot{m}}{N\pi d_i^2}$ | $G$ [kg/(m²·s)], $\dot{m}$ [kg/s], $d_i$ [m] |
| ASME Sec. I wall thickness (PG-27) | $t = \dfrac{P D_o}{2 S E + 2 y P} + C_a$ | $P, S$ [MPa], $D_o, t, C_a$ [mm], $E$ = joint eff., $y$ = temp. factor |
| Larson-Miller Parameter | $\text{LMP} = T(\log_{10} t_r + C)$ | $T$ [K], $t_r$ [h], $C \approx 20$ (ferritic/martensitic steels) |
| Stodola cone law (general) | $\dfrac{\dot{m}}{\dot{m}_0} = \dfrac{P_1}{P_{1,0}}\sqrt{\dfrac{T_{1,0}}{T_1}}\sqrt{\dfrac{1-(P_2/P_1)^2}{1-(P_{2,0}/P_{1,0})^2}}$ | $P$ [MPa abs], $T$ [K], $\dot{m}$ [kg/s] |
| Stodola law (high $P_1/P_2$, const. $T_1$) | $\dfrac{P_1}{P_{1,0}} \approx \dfrac{\dot{m}}{\dot{m}_0}$ | Linear pressure slide with steam flow |
| Boiler feed pump shaft power | $\dot{W}_{\text{BFP}} = \dfrac{\dot{m}\,v_{\text{fw}}\,(P_{\text{disch}} - P_{\text{in}})}{\eta_{\text{BFP}}}$ | $v_{\text{fw}}$ [m³/kg], $P$ [kPa], $\dot{W}_{\text{BFP}}$ [kW] |
| Specific $\text{CO}_2$ emissions | $e_{\text{CO}_2} = \dfrac{e_{\text{fuel}}}{\eta_{\text{net}}}$ | $e_{\text{fuel}} \approx 340.6\text{ kg CO}_2/\text{MWh}_{\text{th}}$ (bituminous coal, LHV) |

---

## Appendix B. Board traps

1. **Assuming boiling occurs in a supercritical boiler:** Above $22.064\text{ MPa}$, $h_{fg} = 0$. There is no saturation temperature, no two-phase bubble regime, and no steam drum; the transition occurs continuously across the pseudo-critical temperature $T_{\text{pc}}$.
2. **Neglecting feed pump work at supercritical pressures:** Neglecting $w_p$ is acceptable at $2\text{ MPa}$ ($w_p \approx 2\text{ kJ/kg}$), but at $28\text{ MPa}$ pump work exceeds $33\text{ kJ/kg}$ (roughly $2\%$ of turbine output), noticeably shifting $\eta_{\text{cycle}}$.
3. **Confusing LHV and HHV efficiency benchmarks:** European and IEA USC figures ($42\%\text{ to }46\%$) are typically quoted on an LHV basis, while US/EPRI and Philippine board problems often use HHV (which reads $2\text{ to }3$ percentage points lower for coal). Always check the heating-value basis before comparing plants.
4. **Assuming supercritical steam guarantees dry LP exhaust without reheat:** Raising throttle pressure without reheat actually *increases* LP exhaust moisture (to $18.5\%$ in Worked Example 2). Reheat is mandatory to hold $x_4 \ge 0.88$.
5. **Confusing the start-up separator vessel with a steam drum:** A Benson boiler's separator vessel is small, handles low-load wet flow only below $\approx 35\%$ MCR, and runs dry in normal once-through operation; it does not support natural circulation or continuous blowdown.
6. **Using smooth vertical tubes at low mass flux:** Below roughly $1500\text{ kg/(m}^2\cdot\text{s)}$ in smooth tubes near $T_{\text{pc}}$, buoyancy-induced heat-transfer deterioration can overheat furnace walls; spiral winding or internal rifling is required.
7. **Applying the thin-wall hoop formula $t = PD/(2S)$ to USC headers:** At $28\text{ MPa}$, $t/D_o$ exceeds $0.12$, so ASME Section I PG-27 ($t = PD_o/(2SE + 2yP)$) must be used.
8. **Plugging $^\circ\text{C}$ or $\ln$ into the Larson-Miller equation:** $\text{LMP} = T(\log_{10} t_r + C)$ strictly requires **kelvin** (or Rankine with adjusted units) and **base-10 logarithm**.
9. **Picking austenitic stainless steel for thick USC headers:** High thermal expansion and low thermal conductivity cause austenitic headers to crack under thermal cycling; reserve austenitic alloys (Super304H, HR3C) for thin-walled SH/RH tubes and use P91/P92 for thick headers.
10. **Ignoring Type IV weld strength reduction in P91/P92:** Cross-weld creep rupture strength in the fine-grained HAZ is $20\%\text{ to }30\%$ lower than parent metal; ASME codes apply a weld strength reduction factor (WSRF) to longitudinal and circumferential welds.
11. **Forgetting Joule-Thomson cooling during constant-pressure throttling:** Isenthalpic throttling of real high-pressure superheated steam ($25\text{ to }12.5\text{ MPa}$) is NOT isothermal; steam cools by over $40\ ^\circ\text{C}$ and imposes thermal shock on the HP rotor.
12. **Assuming pure sliding pressure has fast grid frequency response:** Because boiler pressure and stored steam energy fall at part load, pure VWO sliding pressure responds slowly to sudden grid frequency drops; real plants run **hybrid sliding pressure** with $10\%\text{ to }15\%$ valve throttling margin.

---

## Appendix C. Source index

### C.1 Authoritative engineering references

| Reference | Scope used in this pack | Sections |
|---|---|---|
| Cengel, Y. A., & Boles, M. A., *Thermodynamics: An Engineering Approach*, 9th ed., Ch. 3 & 10 | Critical point, mean temperature of heat addition, reheat Rankine cycle | Sec. 1 |
| IAPWS-IF97 Industrial Formulation | Exact supercritical steam/water enthalpies, entropies, $c_p(T)$, $\rho(T)$, and all 6 worked examples | Sec. 1, 2, 4, Figs. 1, 2, 5 |
| Babcock & Wilcox, *Steam: Its Generation and Use*, 42nd ed., Ch. 1, 2, 18, 19, 42 | Once-through (Benson) boilers, spiral-wound walls, HTD, metallurgy, oxygenated water treatment | Sec. 1, 2, 3 |
| El-Wakil, M. M., *Powerplant Technology*, Ch. 2 to 5 | Supercritical cycle thermodynamics, once-through steam generators, turbine governing | Sec. 1, 2, 4 |
| IEA Clean Coal Centre (CCC/229) & EPRI / US DOE A-USC Reports | SC / USC / A-USC parameter classes, alloy creep benchmarks, Type IV cracking, $\text{CO}_2$ intensity | Sec. 1, 3, 5, Figs. 4, 6 |
| ASME BPVC Section I (PG-27) & Section II-D | Thick-wall pipe/header sizing formula, $y$-factor, allowable stress basis | Sec. 3, Worked Ex. 4 |
| Cotton, K. C., *Evaluating and Improving Steam Turbine Performance*, 2nd ed., Ch. 2 to 4 | LP moisture erosion limits, Stodola ellipse/cone law, sliding-pressure vs. throttle governing | Sec. 1, 4 |
| Philippine utility references (San Buenaventura Power Ltd. Co.; GNPower Dinginin) | Local supercritical power plant fleet context (Luzon grid) | Sec. 1 |

### C.2 Figure inventory (`.webp` files in `Images/`)

| Filename | Section | Basis and content |
|---|---|---|
| `sc-01-ts-cycle-comparison.webp` | Sec. 1.1 | Exact IAPWS-IF97 $T\text{-}s$ plot comparing Subcritical ($16.5/540/540$) and USC ($28/600/620$) single-reheat cycles |
| `sc-02-pseudocritical-cp-density.webp` | Sec. 2.1 | Two-panel IAPWS-IF97 plot of $c_p(T)$ peaks at $T_{\text{pc}}$ and $\rho(T)$ transition at $23, 25, 28, 35\text{ MPa}$ |
| `sc-03-benson-once-through-schematic.webp` | Sec. 2.2 | Engineering flow schematic of a spiral-wound Benson once-through boiler with start-up separator and low-load recirculation |
| `sc-04-metallurgy-creep-strength.webp` | Sec. 3.2 | 100,000-hour creep rupture strength vs. metal temperature for T22, P91, P92, Super304H, Alloy 617, and Alloy 740H |
| `sc-05-sliding-vs-throttle-partload.webp` | Sec. 4.3 | Two-panel IAPWS-IF97 part-load comparison ($40\%$ to $100\%$ load) of BFP power and HP first-stage temperature |
| `sc-06-efficiency-co2-tradeoff.webp` | Sec. 5 | Specific $\text{CO}_2$ emissions ($\text{kg/MWh}_e$) vs. net LHV thermal efficiency across Subcritical, SC, USC, and A-USC classes |
