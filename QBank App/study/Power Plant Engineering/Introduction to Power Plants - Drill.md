---
type: drill-set
generated: drill_to_md
drill: ppe-intro
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Lesson 1.0 Introduction to Power Plants"
companion: "[[Introduction to Power Plants]]"
tags:
  - drill
---
# Introduction to Power Plants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Introduction to Power Plants]].

## Formulas from memory

> [!question]- PIF1. Overall thermal power plant efficiency across series stages
> $\eta_{\text{overall}} = \eta_{\text{comb}}\,\eta_{\text{boiler}}\,\eta_{\text{cycle}}\,\eta_{\text{mech}}\,\eta_{\text{gen}}$

> [!question]- PIF2. Hydroelectric electrical power output from net head $H$ and discharge $Q$
> $P_{\text{elec}} = \rho g Q H\,\eta_t\,\eta_g$ (W), where $H = H_{\text{gross}} - h_L$

> [!question]- PIF3. Net head of a hydroelectric plant
> $H = H_{\text{gross}} - h_L$ (m), gross head minus friction and minor head losses

> [!question]- PIF4. Upper-bound combined-cycle thermal efficiency from topping $\eta_G$ and bottoming $\eta_S$
> $\eta_{CC} = \eta_G + \eta_S - \eta_G\,\eta_S$

> [!question]- PIF5. Solar PV array electrical power output
> $P = G\,A\,\eta_{PV}$ (W), where $G$ is irradiance (W/m$^2$) and $A$ is active area (m$^2$)

> [!question]- PIF6. Power available in the wind and wind turbine rotor power
> $P_{\text{wind}} = \tfrac12\rho A V^3$ and $P_{\text{rotor}} = C_p\,\tfrac12\rho A V^3$, with $A = \pi D^2/4$

> [!question]- PIF7. Betz limit for maximum wind turbine power coefficient
> $C_{p,\max} = \dfrac{16}{27} \approx 0.593$ (59.3 %)

> [!question]- PIF8. Maximum potential energy per emptying of a vertical-sided tidal barrage basin
> $E = \tfrac12\rho g A h^2$ (J), with seawater density $\rho \approx 1025\ \text{kg/m}^3$ and average power $P_{\text{avg}} = E/t$

> [!question]- PIF9. Carnot efficiency ceiling for an OTEC plant or any heat engine
> $\eta_C = 1 - \dfrac{T_L}{T_H}$, with $T_H$ and $T_L$ in absolute temperature (K or ${}^\circ\text{R}$)

> [!question]- PIF10. Balanced three-phase AC electrical power
> $P = \sqrt{3}\,V_L I_L \cos\phi$ (W), where $V_L$ and $I_L$ are line values and $\cos\phi$ is the power factor


## Problems with fresh numbers

### PI1

A coal-fired steam power plant has a combustion efficiency of 97 %, a boiler efficiency of 86 %, a cycle thermal efficiency of 38 %, a turbine mechanical efficiency of 97 %, and a generator efficiency of 98 %.

> [!question]- Part 1. Find the overall plant efficiency in percent.
> **Hint**
>
> $\eta_{\text{overall}} = \eta_{\text{comb}}\,\eta_{\text{boiler}}\,\eta_{\text{cycle}}\,\eta_{\text{mech}}\,\eta_{\text{gen}}$
>
> **Work**
>
> $\eta_{\text{overall}} = (97/100)(86/100)(38/100)(97/100)(98/100) \times 100 = 30.1\%$
>
> **Answer:** $eta_overall = 30.13$ %

### PI2

A hydroelectric power plant has a gross head of 120 m, penstock friction head loss of 5 m, and a water discharge of 10 m^3/s. The combined turbine-generator efficiency is 85 %. Use $\rho = 1000\ \text{kg/m}^3$ and $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Find the net head and water power at the turbine inlet.
> **Hint**
>
> $H = H_{\text{gross}} - h_L$ and $P_{\text{water}} = \rho g Q H$
>
> **Work**
>
> $H = 120 - 5 = 115\ \text{m}$; $P_{\text{water}} = (1000)(9.81)(10)(115)/1000 = 11,281.5\ \text{kW}$
>
> **Answer:** $H = 115.0$ m; $P_water = 11,281.5$ kW

> [!question]- Part 2. Find the electrical power output in MW.
> **Hint**
>
> $P_{\text{elec}} = \eta\,P_{\text{water}}$
>
> **Work**
>
> $P_{\text{elec}} = (85/100)(11,281.5\ \text{kW})/1000 = 9.59\ \text{MW}$
>
> **Answer:** $P_elec = 9.589$ MW

### PI3

A combined-cycle power plant uses a gas turbine with a thermal efficiency of 38 % exhausting into an HRSG that drives a steam turbine cycle of 30 % thermal efficiency. Assume full exhaust heat recovery to the steam cycle.

> [!question]- Part 1. Find the ideal overall combined-cycle efficiency in percent.
> **Hint**
>
> $\eta_{CC} = \eta_G + \eta_S - \eta_G\eta_S$
>
> **Work**
>
> $\eta_{CC} = [38/100 + 30/100 - (38/100)(30/100)] \times 100 = 56.6\%$
>
> **Answer:** $eta_CC = 56.60$ %

### PI4

A solar photovoltaic array has a total active panel area of 1400 m^2 and a conversion efficiency of 19 %. Solar irradiance incident on the tilted panels is 800 W/m^2.

> [!question]- Part 1. Find the electrical power output of the array in kW.
> **Hint**
>
> $P = G\,A\,\eta_{PV}$
>
> **Work**
>
> $P = (800)(1400)(19/100)/1000 = 212.8\ \text{kW}$
>
> **Answer:** $P = 212.8$ kW

### PI5

A horizontal-axis wind turbine with a rotor diameter of 80 m operates in a steady 12 m/s wind. Take air density $\rho = 1.225\ \text{kg/m}^3$ and rotor power coefficient $C_p = 0.44$.

> [!question]- Part 1. Find the power available in the wind across the swept disk (MW).
> **Hint**
>
> $A = \pi D^2/4$ and $P_{\text{wind}} = \tfrac12\rho A V^3$
>
> **Work**
>
> $A = \pi(80)^2/4 = 5,026.5\ \text{m}^2$; $P_{\text{wind}} = 0.5(1.225)(5,026.5)(12)^3/10^6 = 5.32\ \text{MW}$
>
> **Answer:** $P_wind = 5.320$ MW

> [!question]- Part 2. Find the rotor shaft power and the Betz theoretical maximum power (MW).
> **Hint**
>
> $P_{\text{rotor}} = C_p P_{\text{wind}}$ and $P_{\text{Betz}} = (16/27)P_{\text{wind}}$
>
> **Work**
>
> $P_{\text{rotor}} = (0.44)(5.32) = 2.34\ \text{MW}$; $P_{\text{Betz}} = (16/27)(5.32) = 3.15\ \text{MW}$
>
> **Answer:** $P_rotor = 2.341$ MW; $P_Betz = 3.153$ MW

### PI6

A vertical-sided tidal barrage basin has a surface area of 3 km^2 and a tidal range of 4 m. Take seawater density $\rho = 1025\ \text{kg/m}^3$, $g = 9.81\ \text{m/s}^2$, and a semi-diurnal tidal cycle of 12.42 h.

> [!question]- Part 1. Find the maximum potential energy available per emptying (kWh).
> **Hint**
>
> $E = \tfrac12\rho g A h^2$ (J), then divide by $3.6\times 10^6\ \text{J/kWh}$
>
> **Work**
>
> $E = 0.5(1025)(9.81)(3\times 10^6)(4)^2 / (3.6\times 10^6) = 67,035\ \text{kWh}$
>
> **Answer:** $E = 67,035$ kWh

> [!question]- Part 2. Find the ideal average power over one 12.42 h tidal cycle (MW).
> **Hint**
>
> $P_{\text{avg}} = E / t$
>
> **Work**
>
> $P_{\text{avg}} = E / (12.42 \times 3600) = 5.40\ \text{MW}$
>
> **Answer:** $P_avg = 5.397$ MW

### PI7

An OTEC plant operates between warm tropical surface seawater at 27 deg C and cold deep seawater at 5 deg C.

> [!question]- Part 1. Find the Carnot efficiency limit in percent.
> **Hint**
>
> Convert both temperatures to Kelvin first: $\eta_C = 1 - T_L/T_H$
>
> **Work**
>
> $T_H = 27 + 273.15 = 300.15\ \text{K}$, $T_L = 5 + 273.15 = 278.15\ \text{K}$; $\eta_C = (1 - 278.15/300.15) \times 100 = 7.33\%$
>
> **Answer:** $eta_C = 7.330$ %


## Terms

> [!question]- PIT1. Prime mover
> The machine (turbine or engine) that converts a primary energy source into rotating shaft work; it names the power plant.

> [!question]- PIT2. Conventional vs. non-conventional energy sources
> A classification by technology maturity: conventional sources (coal, oil, natural gas, large hydro, nuclear) are mature at utility scale; non-conventional sources (solar, wind, tidal, OTEC, biomass, geothermal) are newer or less widely deployed.

> [!question]- PIT3. Impulse vs. reaction hydraulic turbine
> Impulse turbines (Pelton) extract momentum from a high-velocity free jet at high head and low flow; reaction turbines (Francis, Kaplan) run submerged on pressure drop at low-to-medium head and high flow.

> [!question]- PIT4. Heat recovery steam generator (HRSG)
> The finned-tube heat exchanger in a combined-cycle plant that uses hot gas-turbine exhaust to raise steam for the bottoming Rankine cycle.

> [!question]- PIT5. Moderator (nuclear reactor)
> Material (light water, heavy water, or graphite) that slows fast fission neutrons to thermal speeds where U-235 fission is far more probable.

> [!question]- PIT6. Control rods (nuclear reactor)
> Neutron-absorbing rods (boron, cadmium, or hafnium) inserted or withdrawn to regulate reactor power or shut down the chain reaction.

> [!question]- PIT7. Solar constant vs. PV standard test condition (STC)
> Solar constant is roughly 1361 W/m^2 outside the atmosphere; STC at ground level is 1000 W/m^2 at 25 deg C cell temperature.

> [!question]- PIT8. OTEC (Ocean Thermal Energy Conversion)
> A closed-loop organic Rankine plant (usually using ammonia) driven by the 20 to 25 deg C temperature difference between warm tropical surface water and cold deep ocean water.

> [!question]- PIT9. Producer gas vs. biogas (biomass)
> Producer gas (CO, H2, CH4) comes from partial oxidation in a gasifier; biogas (mostly CH4 and CO2) comes from anaerobic bacterial digestion of wet waste.

> [!question]- PIT10. Three geothermal power plant configurations
> Dry steam (vapor direct to turbine), flash steam (hot pressurized water throttled in a separator), and binary cycle (brine heats a secondary organic working fluid).


## Theory check

> [!question]- PIQ1. Why is large hydroelectric power classified as conventional AND renewable?
> Conventional measures technology maturity (used at utility scale for over a century), while renewable measures replenishment (continuously renewed by the hydrologic cycle).

> [!question]- PIQ2. Why is the generator NOT a prime mover?
> The generator only converts mechanical shaft work into electrical energy; it requires a prime mover (turbine or engine) to turn its rotor.

> [!question]- PIQ3. How does doubling wind speed vs. doubling rotor diameter affect wind power?
> Since $P \propto D^2 V^3$, doubling rotor diameter quadruples power ($2^2 = 4$), while doubling wind speed multiplies power by eight ($2^3 = 8$).

> [!question]- PIQ4. Why is the Betz limit 59.3 % rather than 100 %?
> Extracting 100 % of the wind's kinetic energy would stop the air dead at the rotor plane and halt airflow; optimum extraction slows the far wake to one-third of free-stream speed ($C_{p,\max} = 16/27$).

> [!question]- PIQ5. Why do nuclear and coal stations take base load while diesel and open-cycle gas turbines take peak load?
> Nuclear and coal have high capital cost, low fuel cost, and slow start-up so they must run continuously to spread fixed charges; diesel and gas turbines have low capital cost, high fuel cost, and fast start-up.

> [!question]- PIQ6. What separates a PWR from a BWR in nuclear plant design?
> A PWR pressurizes its primary water to about 15 MPa so it never boils and raises steam in a separate steam generator, isolating the turbine from radioactive primary water; a BWR boils water directly in the core.

> [!question]- PIQ7. Why is real OTEC net efficiency only 2 to 3 %?
> A 20 to 25 deg C ocean temperature gradient sets a Carnot ceiling around 7 %, and pumping massive cold-water flows up from ~1000 m depth consumes much of the gross output.

> [!question]- PIQ8. Why does a pumped-storage hydro plant remain useful even though it is a net consumer of energy (70 to 80 % round-trip efficiency)?
> It absorbs cheap off-peak base-load power to pump water uphill and dispatches it during high-value peak hours.
