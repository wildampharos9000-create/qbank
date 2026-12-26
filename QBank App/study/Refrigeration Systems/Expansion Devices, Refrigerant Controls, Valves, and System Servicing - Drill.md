---
type: drill-set
generated: drill_to_md
drill: ref-expansion-devices-refrigerant
area: Power and Industrial Plant Engineering (PIPE)
subject: Refrigeration Systems
semester: 3rd Year - 2nd Semester
topic: "Expansion Devices, Refrigerant Controls, Valves, and System Servicing"
companion: "[[Expansion Devices, Refrigerant Controls, Valves, and System Servicing - Reviewer]]"
tags:
  - drill
---
# Expansion Devices, Refrigerant Controls, Valves, and System Servicing - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Expansion Devices, Refrigerant Controls, Valves, and System Servicing - Reviewer]].

## Formulas from memory

> [!question]- ED1F1. Isenthalpic throttling relation across an expansion valve or capillary tube
> $$h_4 = h_3 = h_{f3}$$ in $\text{kJ/kg}$. Throttling is adiabatic with zero shaft work and is irreversible ($s_4 > s_3$, never isentropic).

> [!question]- ED1F2. Flash-gas vapor quality $x_4$ entering the evaporator after throttling
> $$x_4 = \frac{h_3 - h_{f4}}{h_{g4} - h_{f4}} = \frac{h_3 - h_{f4}}{h_{fg4}}$$ Dimensionless ($0 < x_4 < 1$); subcooling lowers $h_3$ and cuts $x_4$.

> [!question]- ED1F3. Automatic expansion valve (AEV) diaphragm equilibrium force balance
> $$F_7 + F_5 = F_0 + F_{14}$$ Opening forces (atmospheric $F_7$ + adjustable spring $F_5$) balance closing forces (evaporator pressure $F_0$ + closing spring $F_{14}$), holding $p_0$ constant.

> [!question]- ED1F4. Externally equalized TXV diaphragm pressure balance
> $$p_0' = p_{02} + f_{14}$$ where $p_0'$ is sensing-bulb pressure, $p_{02}$ is evaporator outlet pressure, and $f_{14} = F_{14}/A_d$ is the superheat spring pressure equivalent.

> [!question]- ED1F5. Internally equalized TXV pressure balance on an evaporator with coil pressure drop $\Delta p_{\text{coil}}$
> $$p_0' = p_{01} + f_{14} = p_{02} + \Delta p_{\text{coil}} + f_{14}$$ Because the diaphragm senses inlet pressure $p_{01}$, the coil drop $\Delta p_{\text{coil}}$ inflates actual exit superheat.

> [!question]- ED1F6. Required refrigerant charge mass $m$ in a gas-charged (MOP) TXV power element of volume $V$
> $$m = \frac{V}{v_g(p_{\text{fade}})}$$ in $\text{kg}$, where $V$ is total internal power-element volume ($\text{m}^3$) and $v_g$ is saturated vapor specific volume ($\text{m}^3/\text{kg}$) at fade-out pressure.

> [!question]- ED1F7. Capillary tube finite-difference momentum balance and section length $\Delta L$
> $$\Delta p = G(u_2 - u_1) + \frac{G}{2D} f_m u_m \Delta L, \qquad \Delta L = \frac{2D[\Delta p - G(u_2 - u_1)]}{G f_m u_m}$$ with $G = \dot{m}/(\pi D^2/4)$, $\Delta p$ in Pa, $D$ in m, and $u_m = (u_1 + u_2)/2$ in m/s.

> [!question]- ED1F8. Control differential of an on-off thermostat or pressure switch
> $$\text{Differential} = |\text{Cut-in} - \text{Cut-out}|$$ Setting the differential too narrow causes compressor short-cycling.

> [!question]- ED1F9. Net oil pressure monitored by a differential oil-pressure safety switch
> $$\Delta p_{\text{oil}} = p_{\text{oil}} - p_{\text{suct}}$$ Must exceed the cutout minimum (typically $1.0$ to $2.0\text{ bar}$) after the $30$ to $120\text{ s}$ startup time delay.

> [!question]- ED1F10. Single-phase hermetic motor starting torque proportionality and approximate compressor torque demand
> $$T \propto I_m I_a \sin\phi, \qquad T_{\text{req}} \approx \frac{1}{2} V_p (p_k - p_0)$$ in $\text{N}\cdot\text{m}$, with swept volume $V_p$ in $\text{m}^3$ and pressures in Pa.

> [!question]- ED1F11. ASHRAE Standard 15 / PSME Code minimum pressure-relief valve discharge capacity $C$
> $$C = f D L$$ in $\text{kg/s}$ of air, with vessel $D$ and $L$ in m; $f = 0.041$ (NH$_3$), $f = 0.131$ (R-22, R-134a, R-404A), and $f = 0.204$ (R-410A, CO$_2$) in $\text{kg/(s}\cdot\text{m}^2)$.

> [!question]- ED1F12. Minimum condenser subcooling needed to prevent flashing in a vertical liquid-line riser
> $$\Delta T_{\text{sub,min}} = (\Delta p_{\text{static}} + \Delta p_{\text{fric}})\left(\frac{dT}{dp}\right)_{\text{sat}}$$ where $\Delta p_{\text{static}} = \rho_l g \Delta z$ and $(dT/dp)_{\text{sat}}$ is evaluated at condensing temperature.


## Problems with fresh numbers

### ED1P1

Liquid R-134a enters a throttling valve from a condenser where saturated liquid has $h_{f,\text{sat}} = 116.0\text{ kJ/kg}$ and expands isenthalpically into an evaporator where $h_{f4} = 44.0\text{ kJ/kg}$ and $h_{g4} = 258.0\text{ kJ/kg}$. A subcooler lowers the entering liquid enthalpy to $h_{3,\text{sub}} = 100.0\text{ kJ/kg}$.

> [!question]- Part 1. Find the flash-gas percentage without subcooling (saturated liquid entering).
> **Hint**
>
> $x_{\text{sat}} = (h_{3,\text{sat}} - h_{f4})/(h_{g4} - h_{f4}) \times 100\%$
>
> **Work**
>
> $h_{fg4} = 258.0 - 44.0 = 214.0\text{ kJ/kg}$; $x_{\text{sat}} = (116.0 - 44.0)/214.0 \times 100\% = 33.64\%$
>
> **Answer:** $x_sat = 33.64$ %

> [!question]- Part 2. Find the flash-gas percentage with subcooling and the relative percentage reduction in flash gas.
> **Hint**
>
> $x_{\text{sub}} = (h_{3,\text{sub}} - h_{f4})/h_{fg4} \times 100\%$; reduction $= (x_{\text{sat}} - x_{\text{sub}})/x_{\text{sat}} \times 100\%$
>
> **Work**
>
> $x_{\text{sub}} = (100.0 - 44.0)/214.0 \times 100\% = 26.17\%$; reduction $= (33.64 - 26.17)/33.64 \times 100\% = 22.22\%$
>
> **Answer:** $x_sub = 26.17$ %; $Reduction = 22.22$ %

### ED1P2

A straight-charged TXV is factory-set for $8.0^\circ\text{C}$ superheat at $t_0 = 0^\circ\text{C}$ ($p_{\text{sat}}(0^\circ\text{C}) = 2.900\text{ bar}$, $p_{\text{sat}}(8.0^\circ\text{C}) = 3.860\text{ bar}$, giving a local saturation slope of $0.120\text{ bar}/^\circ\text{C}$ near $0^\circ\text{C}$). It is installed on an evaporator with inlet pressure $p_{01} = 2.650\text{ bar}$ and coil pressure drop $\Delta p_{\text{coil}} = 0.200\text{ bar}$, where the exit saturation temperature is $t_{02} = -7.5^\circ\text{C}$.

> [!question]- Part 1. Find the superheat spring pressure equivalent $f_{14}$ and the required bulb pressure $p_0'$ if the TXV is internally equalized (in bar).
> **Hint**
>
> $f_{14} = p_{\text{sat}}(t_0 + \Delta T_{\text{set}}) - p_{\text{sat}}(t_0)$; internally equalized: $p_0' = p_{01} + f_{14}$.
>
> **Work**
>
> $f_{14} = 3.860 - 2.900 = 0.960\text{ bar}$; $p_{0,\text{int}}' = 2.650 + 0.960 = 3.610\text{ bar}$
>
> **Answer:** $f_14 = 0.9600$ bar; $p'_0 (int) = 3.610$ bar

> [!question]- Part 2. If an external equalizer is fitted, find the exit superheat $\Delta T_{\text{sh,ext}}$ in $^\circ\text{C}$ using the local saturation slope near $0^\circ\text{C}$.
> **Hint**
>
> $p_{02} = p_{01} - \Delta p_{\text{coil}}$, $p_0' = p_{02} + f_{14}$, $t_0' = (p_0' - p_{\text{sat}}(0^\circ\text{C}))/(\Delta p/\Delta T)$, and $\Delta T_{\text{sh,ext}} = t_0' - t_{02}$.
>
> **Work**
>
> $p_{02} = 2.650 - 0.200 = 2.450\text{ bar}$; $p_{0,\text{ext}}' = 2.450 + 0.960 = 3.410\text{ bar}$; $t_0' = (3.410 - 2.900)/0.120 = 4.25^\circ\text{C}$; $\Delta T_{\text{sh,ext}} = 4.25 - (-7.5) = 11.75^\circ\text{C}$
>
> **Answer:** $dT_sh,ext = 11.75$ degC

### ED1P3

A gas-charged R-134a TXV has a total internal power-element volume (bulb, capillary, and diaphragm chamber) of $V = 24\text{ cm}^3$. At its maximum operating pressure (MOP) fade-out point, the saturated vapor specific volume is $v_g = 0.0460\text{ m}^3/\text{kg}$.

> [!question]- Part 1. Calculate the required refrigerant charge mass inside the power element in grams.
> **Hint**
>
> Convert $V$ to $\text{m}^3$ ($1\text{ cm}^3 = 10^{-6}\text{ m}^3$), then $m = V/v_g$ and multiply by $1000$ for grams.
>
> **Work**
>
> $m = (24 / 10^6) / 0.0460 \times 1000 = 0.5217\text{ g}$
>
> **Answer:** $m = 0.5217$ g

### ED1P4

An R-22 capillary tube of bore diameter $D = 1.9\text{ mm}$ carries mass flow rate $\dot{m} = 0.0180\text{ kg/s}$. Across an upstream finite-difference section, total pressure drop is $\Delta p = 3.60\text{ bar}$, velocity rises from $u_1 = 9.00\text{ m/s}$ to $u_2 = 16.50\text{ m/s}$, and the mean Darcy friction factor is $f_m = 0.0195$.

> [!question]- Part 1. Find the mass flux $G$ in $\text{kg/(s}\cdot\text{m}^2)$ and the momentum acceleration pressure drop $\Delta p_A$ in bar.
> **Hint**
>
> $A = \pi D^2/4$, $G = \dot{m}/A$, and $\Delta p_A = G(u_2 - u_1)$ (divide Pa by $10^5$ for bar).
>
> **Work**
>
> $G = 0.0180 / (\pi (0.0019)^2 / 4) = 6,348.6\text{ kg/(s}\cdot\text{m}^2)$; $\Delta p_A = 6,348.6(16.50 - 9.00)/10^5 = 0.476\text{ bar}$
>
> **Answer:** $G = 6,348.6$ kg/(s*m^2); $dp_A = 0.4761$ bar

> [!question]- Part 2. Find the required section length $\Delta L$ in meters.
> **Hint**
>
> $\Delta p_F = \Delta p - \Delta p_A$, $u_m = (u_1 + u_2)/2$, and $\Delta L = 2D\Delta p_F / (G f_m u_m)$ with $\Delta p_F$ in Pa.
>
> **Work**
>
> $\Delta p_F = 3.60 - 0.476 = 3.124\text{ bar}$; $u_m = 12.750\text{ m/s}$; $\Delta L = 2(0.0019)(3.124 \times 10^5)/(6,348.6 \times 0.0195 \times 12.750) = 0.752\text{ m}$
>
> **Answer:** $dL = 0.7521$ m

### ED1P5

A hermetic reciprocating compressor with swept volume $V_p = 6.50\text{ cm}^3$ originally started against $p_k = 13.00\text{ bar}$ and $p_0 = 1.00\text{ bar}$ using a split-phase motor with phase angle $\phi_0 = 35^\circ$. It is upgraded to a capacitor-start motor ($\phi = 90^\circ$ at the same winding currents) for a replacement refrigerant with $p_k = 14.50\text{ bar}$ and $p_0 = 1.50\text{ bar}$. Use $T_{\text{req}} = \frac{1}{2} V_p (p_k - p_0)$.

> [!question]- Part 1. Find the upgraded capacitor-start motor starting torque $T_{\text{new}}$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $T_0 = \frac{1}{2} V_p (p_{k1} - p_{01})$ with $V_p$ in $\text{m}^3$ and $p$ in Pa; $T_{\text{new}} = T_0 (\sin 90^\circ / \sin\phi_0)$.
>
> **Work**
>
> $T_0 = 0.5(6.50/10^6)(13.00 - 1.00)(10^5) = 3.900\text{ N}\cdot\text{m}$; $T_{\text{new}} = 3.900 / \sin(35^\circ) = 6.799\text{ N}\cdot\text{m}$
>
> **Answer:** $T_new = 6.799$ N*m

> [!question]- Part 2. Find the starting torque required by the replacement refrigerant $T_{\text{req}}$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $T_{\text{req}} = \frac{1}{2} V_p (p_{k2} - p_{02})$ with $p$ in Pa.
>
> **Work**
>
> $T_{\text{req}} = 0.5(6.50/10^6)(14.50 - 1.50)(10^5) = 4.225\text{ N}\cdot\text{m}$
>
> **Answer:** $T_req = 4.225$ N*m

### ED1P6

A cylindrical liquid receiver has an outside diameter of $D = 20\text{ in}$ and an overall length of $L = 45\text{ in}$. The ASHRAE Standard 15 / PSME refrigerant factor is $f = 0.204\text{ kg/(s}\cdot\text{m}^2)$.

> [!question]- Part 1. Calculate the minimum required pressure-relief valve discharge capacity in $\text{kg/s}$ and $\text{kg/h}$ of air.
> **Hint**
>
> Convert $D$ and $L$ to meters ($1\text{ in} = 0.0254\text{ m}$), compute $C = fDL$, and multiply by $3600$ for $\text{kg/h}$.
>
> **Work**
>
> $D = 0.5080\text{ m}$, $L = 1.1430\text{ m}$; $C = (0.204)(0.5080)(1.1430) = 0.1185\text{ kg/s} = 426.42\text{ kg/h}$
>
> **Answer:** $C (kg/s) = 0.1185$ kg/s; $C (kg/h) = 426.42$ kg/h

### ED1P7

An R-22 liquid line rises $H = 8\text{ m}$ vertically from a basement receiver to a rooftop TXV through $L_{\text{eq}} = 60\text{ m}$ of equivalent pipe length with a friction drop of $0.10\text{ bar per }100\text{ m}$. Use the R-22 static-head gradient of $0.1275\text{ bar per }1.11\text{ m}$ lift and a local saturation slope of $(dT/dp)_{\text{sat}} = 4.50^\circ\text{C/bar}$.

> [!question]- Part 1. Find the total liquid-line pressure drop $\Delta p_{\text{tot}}$ in bar and the minimum condenser subcooling $\Delta T_{\text{sub,min}}$ in $^\circ\text{C}$ needed to prevent flashing.
> **Hint**
>
> $\Delta p_{\text{static}} = (H/1.11)(0.1275)$, $\Delta p_{\text{fric}} = (L_{\text{eq}}/100)(\text{rate})$, $\Delta T_{\text{sub,min}} = \Delta p_{\text{tot}}(dT/dp)_{\text{sat}}$.
>
> **Work**
>
> $\Delta p_{\text{static}} = 0.919\text{ bar}$, $\Delta p_{\text{fric}} = 0.060\text{ bar}$, $\Delta p_{\text{tot}} = 0.979\text{ bar}$; $\Delta T_{\text{sub,min}} = 0.979 \times 4.50 = 4.41^\circ\text{C}$
>
> **Answer:** $dp_tot = 0.9789$ bar; $dT_sub,min = 4.405$ degC


## Terms

> [!question]- ED1T1. Flash gas
> Vapor formed instantaneously during isenthalpic throttling ($h_4 = h_3$) because $h_{f3} > h_{f4}$. It provides zero cooling in the evaporator while increasing specific volume and coil pressure drop.

> [!question]- ED1T2. Automatic expansion valve (AEV)
> Constant-pressure expansion valve that holds evaporator pressure $p_0$ fixed. It opens wider when cooling load drops, so it fits only small, constant-load, critically charged DX units.

> [!question]- ED1T3. Thermostatic expansion valve (TXV)
> Metering valve that uses a suction-line sensing bulb to hold constant evaporator outlet superheat (typically $4^\circ\text{C}$ to $7^\circ\text{C}$), keeping DX coils active while preventing liquid floodback.

> [!question]- ED1T4. External equalizer (TXV)
> A $1/4\text{-in}$ copper line connecting the underside of the TXV diaphragm to the suction line immediately downstream of the sensing bulb, required whenever coil pressure drop exceeds about $0.14\text{ bar}$ ($2\text{ psi}$) or a distributor is installed.

> [!question]- ED1T5. Gas-charged (MOP) bulb and fade-out point
> A TXV bulb with a tiny liquid charge that completely vaporizes at a set maximum operating pressure (MOP, the fade-out point), capping suction pressure to protect the compressor motor during hot pull-down.

> [!question]- ED1T6. Capillary tube
> Fixed-bore copper restrictor ($0.5$ to $2.25\text{ mm}$ ID, $0.5$ to $5\text{ m}$ long) used in small DX systems ($\le 10\text{ kW}$ or $3\text{ TR}$). It follows Fanno-line two-phase flow, equalizes pressures off-cycle, and requires a critical charge.

> [!question]- ED1T7. Automatic pump-down cycle
> Control sequence where the thermostat closes an upright liquid-line solenoid valve and the compressor evacuates the evaporator to $0.05$ to $0.2\text{ bar g}$ until the LP cutout stops it, preventing off-cycle refrigerant migration and startup slugging.

> [!question]- ED1T8. Evaporator pressure regulator (EPR) vs. suction pressure regulator (SPR/CPR)
> An EPR sits at the evaporator outlet and senses upstream pressure to keep evaporator pressure from falling too low (preventing freeze-up); an SPR/CPR sits near the compressor and senses downstream pressure to cap suction pressure during pull-down.

> [!question]- ED1T9. King valve and compressor service valve positions
> The king valve is the master shutoff at the liquid receiver outlet. Three-port compressor service valves are back-seated (normal run, gauge isolated), mid-seated (gauge/charging), or front-seated (compressor isolated).

> [!question]- ED1T10. Discharge oil separator and suction accumulator
> An oil separator sits in the discharge line to coalesce oil mist and return it to the crankcase (mandatory on NH$_3$ plants). A suction accumulator sits ahead of the compressor to trap liquid slugs and bleed oil back slowly.


## Theory check

> [!question]- ED1C1. Why does an AEV perform poorly on variable-load evaporators?
> When cooling load drops, boiling slows and $p_0$ falls, so the fixed opening spring pushes the AEV wider open and feeds more liquid into a coil that needs less, risking floodback and slugging; at high load, $p_0$ rises and the AEV closes down to starve the coil.

> [!question]- ED1C2. Why must a TXV external equalizer be tapped downstream of the sensing bulb rather than upstream?
> If tapped upstream, any tiny internal refrigerant bleed past the TXV pushrod packing flashes inside the equalizer line, chills the suction pipe under the bulb, and tricks the TXV into throttling shut and starving the evaporator.

> [!question]- ED1C3. How do low-side and high-side float valves differ in receiver use, charge sensitivity, and number of evaporators?
> A low-side float maintains evaporator level, allows a liquid receiver (non-critical charge), and can serve multiple parallel evaporators. A high-side float drains the condenser continuously with no receiver, requires a critical charge, and serves only one evaporator.

> [!question]- ED1C4. Why is a capacitor-start (CSIR) motor needed on TXV systems whereas a split-phase (RSIR) motor works on capillary-tube units?
> A capillary tube equalizes high- and low-side pressures during the off-cycle, so low starting torque ($\phi \approx 30^\circ$ to $35^\circ$) suffices. A TXV closes off-cycle and holds a pressure difference, requiring the high starting torque of a capacitor-start motor ($\phi \approx 90^\circ$).

> [!question]- ED1C5. Why must ammonia plants use steel piping and oil separators, while halocarbon plants use copper piping and minimum suction velocities?
> Ammonia corrodes copper and brass in the presence of moisture, and mineral oil is immiscible with NH$_3$ so an oil separator is mandatory. Halocarbons are copper-compatible and carry matched oil (mineral for R-22, hygroscopic POE for HFCs), relying on suction velocities $\ge 3.8\text{ m/s}$ horizontal and $\ge 7.6\text{ m/s}$ in risers for oil return.

> [!question]- ED1C6. What is the ASHRAE 15 maximum liquid fill rule for a liquid receiver, and why does it exist?
> A receiver must never be filled above $90\%$ of its internal volume at $90^\circ\text{F}$ ($32.2^\circ\text{C}$) so liquid thermal expansion during warm ambient conditions cannot hydraulically rupture the vessel.

> [!question]- ED1C7. Why must you pressure-test only with dry nitrogen, close the vacuum isolation valve before stopping the vacuum pump, and stop manual pump-down at $+1$ to $+2\text{ psig}$?
> Oxygen explodes with compressor oil under pressure. Stopping a vacuum pump while open lets atmospheric pressure suck pump oil into the circuit. Stopping pump-down slightly above $0\text{ psig}$ prevents moist air from rushing in when fittings are opened.

> [!question]- ED1C8. How do you distinguish a halide torch leak test from an ammonia sulfur-candle test, and why does a halide torch fail on R-134a?
> A halide torch flame turns green to blue-purple on chlorinated refrigerants (CFCs/HCFCs) and fails on chlorine-free HFCs like R-134a. A burning sulfur candle forms dense white ammonium sulfite smoke at an ammonia leak (and NH$_3$ turns moist red litmus paper blue).

> [!question]- ED1C9. A running system shows low suction pressure, normal-to-high head pressure, high superheat, bubbles in the sight glass, and frost at the outlet of the liquid-line filter-drier. What is the fault?
> A clogged liquid-line filter-drier is acting as a premature expansion valve, flashing liquid across the restriction (causing frost at the drier outlet) and starving the TXV and evaporator.
