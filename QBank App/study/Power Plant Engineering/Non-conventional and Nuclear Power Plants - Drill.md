---
type: drill-set
generated: drill_to_md
drill: ppe-nonconventional-nuclear
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Non-conventional and Nuclear Power Plants (Agulan L9.0, Capote & Mandawe Ch. 13-14)"
companion: "[[Non-conventional and Nuclear Power Plants]]"
tags:
  - drill
---
# Non-conventional and Nuclear Power Plants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Non-conventional and Nuclear Power Plants]].

## Formulas from memory

> [!question]- NCF1. Solar energy received by a collector with atmospheric interference $i$
> $E_s = Q_s(1 - i)A$, with $Q_s = 1200\ \text{kcal/h}\cdot\text{m}^2 = 1.396\ \text{kW/m}^2$ in the reviewer

> [!question]- NCF2. Steady-flow energy balance on a solar water-heating collector
> $Q_{\text{sun}} = Q_w + PE + Q_{\text{loss}}$, where $Q_w = \dot m c_p (t_o - t_i)$ and $PE = \dot m g H$

> [!question]- NCF3. Kinetic power of the wind through a rotor of diameter $D$
> $KE_{\text{air}} = \tfrac12 \rho A V^3$, with $A = \dfrac{\pi D^2}{4}$ and $\rho = \dfrac{P}{RT}$

> [!question]- NCF4. Betz limit and aerodynamic efficiency for a water-pumping windmill
> Betz limit $= 16/27 = 59.3\ %$; $e_a = \dfrac{W_P}{KE_{\text{air}}}$ with $W_P = \dfrac{\gamma Q H}{e_p}$

> [!question]- NCF5. Ideal work per tide of a simple single-pool tidal system
> $W = \tfrac12 \rho g A R^2$ per tide (centre of mass falls $R/2$; seawater $\rho = 1025\ \text{kg/m}^3$)

> [!question]- NCF6. Deep-water wave wavelength, speed, and energy per unit sea surface
> $\lambda = \dfrac{g\tau^2}{2\pi}$, $V = \dfrac{\lambda}{\tau}$, $e = \tfrac18 \rho g H^2$ ($\text{J/m}^2$), power per metre of crest $P = e\,V/2$

> [!question]- NCF7. Carnot efficiency limit of an OTEC plant
> $e_C = \dfrac{T_1 - T_2}{T_1}$ with $T_1$ and $T_2$ in Kelvin ($\approx 6.7\ %$ for $\Delta T = 20\ ^\circ\text{C}$ near $300\ \text{K}$)

> [!question]- NCF8. Open-cycle (Claude) OTEC flash fraction and condenser cold-water balance
> $x = \dfrac{h_w - h_f}{h_{fg}}$ at evaporator pressure; $\dot m_c(h_f - h_c) = \dot m_s(h_4 - h_f)$

> [!question]- NCF9. Mass of saturated steam generated from biomass fuel
> $m_s = \dfrac{m\,HV\,e_b}{h_g - h_f}$ (saturated liquid feedwater)

> [!question]- NCF10. Nuclear reactor thermal power and condenser heat rejected
> $P_{\text{th}} = \dfrac{P_e}{\eta_{\text{th}}}$; $\dot Q_{\text{rej}} = P_{\text{th}} - P_e = \dot m_w c_p \Delta T$


## Problems with fresh numbers

### NCN1

A solar panel 30 m² in area receives solar energy at 700 W/m². 30 % of the incident energy is lost to the surroundings. Water enters at 0.08 kg/s and 20 °C and leaves 4 m higher ($c_p = 4.187\ \text{kJ/kg}\cdot\text{K}$).

> [!question]- Part 1. Find the heat absorbed by the water in W.
> **Hint**
>
> $Q_w = Q_{sun}(1 - \text{loss}) - \dot m g H$
>
> **Work**
>
> $Q_{sun} = 21,000$ W, $PE = 3.14$ W, $Q_w = 14,696.9$ W
>
> **Answer:** $Q_w = 14,696.9$ W

> [!question]- Part 2. Find the exit water temperature in °C.
> **Hint**
>
> $t_o = t_i + Q_w / (\dot m c_p)$
>
> **Work**
>
> $t_o = 20 + 14,696.9/(0.08 \times 4187) = 63.88$ °C
>
> **Answer:** $t_o = 63.88$ °C

### NCN2

A water-pumping windmill with an aerodynamic efficiency of 10 % pumps 38 L/min against a head of 25 m when the wind blows at 30 kph. Frictional losses divert 25 % of the energy received by the wheel. Take $\rho_{\text{air}} = 1.2\ \text{kg/m}^3$.

> [!question]- Part 1. Find the kinetic power of the wind required in kW.
> **Hint**
>
> $W_P = \gamma Q H / (1 - f_{\text{loss}})$; $KE = W_P / e_a$
>
> **Work**
>
> $P_w = 0.1553$ kW, $W_P = 0.2071$ kW, $KE = 2.071$ kW
>
> **Answer:** $KE = 2.071$ kW

> [!question]- Part 2. Find the required wheel diameter in m.
> **Hint**
>
> $A = 2\,KE/(\rho V^3)$; $D = \sqrt{4A/\pi}$
>
> **Work**
>
> $V = 8.333$ m/s, $A = 5.964$ m², $D = 2.76$ m
>
> **Answer:** $D = 2.756$ m

### NCN3

A wind turbine with a 8 m radius rotor operates at 98 kPa and 27 °C in a steady 15 m/s wind. The overall conversion efficiency is 30 %.

> [!question]- Part 1. Find the kinetic power of the wind passing through the rotor in kW.
> **Hint**
>
> $\rho = P/(RT)$; $KE = \tfrac12 \rho (\pi r^2) V^3$
>
> **Work**
>
> $\rho = 1.1376$ kg/m³, $A = 201.06$ m², $KE = 386.0$ kW
>
> **Answer:** $KE = 386.0$ kW

> [!question]- Part 2. Find the available power output in kW.
> **Hint**
>
> $P_{\text{out}} = \eta\,KE$
>
> **Work**
>
> $P_{\text{out}} = 115.8$ kW
>
> **Answer:** $P_{out} = 115.8$ kW

### NCN4

A deep-water ocean wave has height 3.5 m and period 8 s. Take seawater density $\rho = 1025\ \text{kg/m}^3$.

> [!question]- Part 1. Find the wavelength in m and wave velocity in m/s.
> **Hint**
>
> $\lambda = g\tau^2/(2\pi)$; $V = \lambda/\tau$
>
> **Work**
>
> $\lambda = 99.92$ m, $V = 12.49$ m/s
>
> **Answer:** $\lambda = 99.92$ m; $V = 12.49$ m/s

> [!question]- Part 2. Find the energy per unit area (J/m²) and power potential per unit area (W/m²).
> **Hint**
>
> $w = \tfrac18 \rho g H^2$; $\dot w = w/\tau$
>
> **Work**
>
> $w = 15,397$ J/m², $\dot w = 1,925$ W/m²
>
> **Answer:** $w = 15,397$ J/m²; $\dot w = 1,925$ W/m²

### NCN5

A simple single-pool tidal basin of area 5 km² has a tidal range of 6 m and an overall turbine-generator efficiency of 30 %. Take $\rho = 1025\ \text{kg/m}^3$.

> [!question]- Part 1. Find the ideal tidal work per tide in kWh.
> **Hint**
>
> $W = \tfrac12 \rho g A R^2$; divide J by $3.6\times10^6$ for kWh
>
> **Work**
>
> $W_{\text{ideal}} = 251,381$ kWh
>
> **Answer:** $W_{ideal} = 251,381$ kWh

> [!question]- Part 2. Find the actual electrical energy per tide in kWh.
> **Hint**
>
> $W_{\text{act}} = \eta\,W_{\text{ideal}}$
>
> **Work**
>
> $W_{\text{act}} = 75,414$ kWh
>
> **Answer:** $W_{act} = 75,414$ kWh

### NCN6

A closed-cycle propane OTEC plant produces 100 kW with turbine isentropic efficiency 80 %. Propane enthalpies are $h_2 \approx h_1 = 223.32$ kJ/kg, $h_3 = 581.85$ kJ/kg, and $h_{4s} = 570.73$ kJ/kg. Warm seawater cools by 5 °C in the evaporator ($c_p = 4.18\ \text{kJ/kg}\cdot\text{K}$).

> [!question]- Part 1. Find the propane mass flow rate in kg/s.
> **Hint**
>
> $w_T = \eta_T(h_3 - h_{4s})$; $\dot m_p = \dot W_T / w_T$
>
> **Work**
>
> $w_T = 8.896$ kJ/kg, $\dot m_p = 11.24$ kg/s
>
> **Answer:** $\dot m_p = 11.24$ kg/s

> [!question]- Part 2. Find the warm seawater mass flow rate (kg/s) and thermal efficiency (%).
> **Hint**
>
> $\dot Q_{\text{in}} = \dot m_p(h_3 - h_2)$; $\dot m_w = \dot Q_{\text{in}}/(c_p\Delta t_w)$
>
> **Work**
>
> $\dot Q_{\text{in}} = 4,030.2$ kW, $\dot m_w = 192.8$ kg/s, $e_{th} = 2.48$ %
>
> **Answer:** $\dot m_w = 192.8$ kg/s; $e_{th} = 2.481$ %

### NCN7

50 metric tons of municipal solid waste ($HV = 20000$ kJ/kg) is burned in a boiler ($e_b = 80$ %) to raise saturated steam at 750 kPa ($h_{fg} = 2056.26$ kJ/kg, $h_g = 2765.64$ kJ/kg) from saturated liquid. The steam expands to 50 kPa ($h_{2s} = 2322.84$ kJ/kg) in a turbine of isentropic efficiency 90 % driving a generator of efficiency 97 %.

> [!question]- Part 1. Find the mass of steam generated in kg.
> **Hint**
>
> $m_s = m\,HV\,e_b / h_{fg}$
>
> **Work**
>
> $m_s = 389,056$ kg
>
> **Answer:** $m_s = 389,056$ kg

> [!question]- Part 2. Find the electrical energy produced in kWh.
> **Hint**
>
> $E = m_s\,\eta_T(h_g - h_{2s})\,\eta_g / 3600$
>
> **Work**
>
> $w_T = 398.52$ kJ/kg, $E = 41,776$ kWh
>
> **Answer:** $E = 41,776$ kWh

### NCN8

A pressurized water reactor (PWR) plant delivers 600 MW of net electrical power at an overall thermal efficiency of 32 %. Condenser cooling seawater rises by 8 °C ($c_p = 4.00\ \text{kJ/kg}\cdot\text{K}$).

> [!question]- Part 1. Find the reactor thermal power and condenser heat rejected in MW.
> **Hint**
>
> $P_{\text{th}} = P_e/\eta_{\text{th}}$; $\dot Q_{\text{rej}} = P_{\text{th}} - P_e$
>
> **Work**
>
> $P_{\text{th}} = 1,875.0$ MW, $\dot Q_{\text{rej}} = 1,275.0$ MW
>
> **Answer:** $P_{th} = 1,875.0$ MW; $\dot Q_{rej} = 1,275.0$ MW

> [!question]- Part 2. Find the cooling-water mass flow rate in kg/s.
> **Hint**
>
> $\dot m_w = \dot Q_{\text{rej}} / (c_p \Delta T)$
>
> **Work**
>
> $\dot m_w = 39,844$ kg/s
>
> **Answer:** $\dot m_w = 39,844$ kg/s


## Terms

> [!question]- NCT1. Conventional vs. non-conventional vs. renewable
> Conventional/non-conventional describes maturity of use; renewable/non-renewable describes replenishment. Large hydro is conventional renewable; nuclear fission is conventional non-renewable.

> [!question]- NCT2. Thermosiphon vs. forced-circulation solar water heater
> Thermosiphon places the tank above the collector for buoyancy flow; forced circulation uses a pump and a check valve to stop reverse night-time heat loss.

> [!question]- NCT3. Seebeck effect vs. Peltier effect
> Seebeck: a temperature difference across dissimilar junctions creates a voltage. Peltier: an applied voltage creates a temperature difference.

> [!question]- NCT4. Savonius rotor vs. Darrieus rotor
> Both are vertical-axis wind turbines: Savonius is a drag machine with high starting torque; Darrieus is a lift machine that is not self-starting.

> [!question]- NCT5. Spring tide vs. neap tide
> Spring tide is the maximum tidal range (sun and moon aligned); neap tide is the minimum tidal range.

> [!question]- NCT6. Open-cycle (Claude) vs. closed-cycle (Anderson) OTEC
> Claude cycle vacuum-flashes warm seawater directly to low-pressure steam (can yield desalinated water); Anderson cycle transfers heat to a low-boiling working fluid such as ammonia or propane.

> [!question]- NCT7. Magnetohydrodynamic (MHD) generator
> Generates DC electricity directly with no moving parts by forcing hot seeded ionized gas (2300 to 2700 °C) across a magnetic field.

> [!question]- NCT8. Pyrolysis vs. gasification vs. combustion of biomass
> Pyrolysis heats biomass in the absence of oxygen; gasification uses an oxygen deficit to produce syngas; combustion uses at least 100 % theoretical oxygen.

> [!question]- NCT9. Moderator vs. control rods vs. reflector in a nuclear reactor
> Moderator slows fast neutrons to thermal energies (water, heavy water, graphite, beryllium); control rods absorb neutrons (boron, cadmium, hafnium); reflector bounces leaking neutrons back into the core.

> [!question]- NCT10. Thermal shield vs. biological shield
> The thermal shield is a steel lining inside the reactor vessel protecting the wall from gamma and fast-neutron heating; the biological shield is thick concrete outside the vessel protecting operators.


## Theory check

> [!question]- NCC1. What is the difference between a photovoltaic plant and a solar thermal plant, and which stores energy cheaply?
> A PV plant converts sunlight directly into DC electricity in semiconductor cells (needs batteries to store energy). A solar thermal plant concentrates sunlight to heat oil or molten salt and run a steam turbine, storing heat cheaply in molten salt.

> [!question]- NCC2. If wind speed rises from 6 to 8 m/s, by what factor does available wind power rise?
> Power scales as $V^3$: $(8/6)^3 = 2.37$, so a one-third speed increase more than doubles the power.

> [!question]- NCC3. Why can a wind turbine never extract 100 % of the wind's kinetic energy?
> Stopping the air completely behind the rotor would block fresh air from passing through it; the Betz optimum is $16/27 = 59.3\ %$.

> [!question]- NCC4. Why does an upwind horizontal-axis turbine need a yaw drive while a downwind turbine does not?
> An upwind rotor is unstable in yaw and must be motor-driven to face the wind, whereas a downwind rotor is blown downstream of the tower automatically.

> [!question]- NCC5. Why is the simple single-pool tidal energy $\tfrac12\rho g A R^2$ rather than $\rho g A R^2$?
> The slab of water of thickness $R$ has its centre of mass at $R/2$ above low water, so the average head during emptying is $R/2$.

> [!question]- NCC6. Why is OTEC thermal efficiency only 3 to 4 %, and why is it still pursued?
> The temperature difference is only about 20 °C near 300 K (Carnot limit $\approx 6.7\ %$). It runs continuously day and night without fuel and yields desalinated water and nutrient-rich cold water.

> [!question]- NCC7. Why does a BWR need no steam generator, and what is its main trade-off?
> Feedwater boils directly in the reactor core at ~7 MPa (half PWR pressure), eliminating the steam generator; the trade-off is radioactive steam entering the turbine and condenser.

> [!question]- NCC8. Why does a fast breeder reactor use no moderator and liquid-metal coolant?
> It relies on fast neutrons to breed Pu-239 from U-238; water would moderate (slow) the neutrons, whereas liquid sodium transfers heat without moderating them.
