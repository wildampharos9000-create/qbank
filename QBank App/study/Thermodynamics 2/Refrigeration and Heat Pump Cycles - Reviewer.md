---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Vapor-compression cycle"
drill: thermo2-refrigeration-and-heat-pump-cycles
board-subject: PIPE
tags:
  - thermodynamics-2
  - reviewer
  - refrigeration
  - heat-pump
  - vapor-compression
---

# Refrigeration and Heat Pump Cycles - Reviewer

> [!abstract] What this lesson asks for
> - Reversed Carnot refrigerator and heat pump COP limits in kelvin, plus TR, EER, kW/TR, and hp/TR conversions.
> - Ideal and actual vapor-compression balances on $T$-$s$ and $P$-$h$ diagrams: $q_L$, $\dot{m}$, $\dot{W}$, $\dot{Q}_H$, $\eta_C$, and $\eta_{II}$.
> - Refrigerant selection, ASHRAE R-number decoding, ODP, and GWP.
> - Heat pumps, reversing valve role, and multi-stage systems (cascade, flash chamber, dual evaporators, Linde-Hampson).
> - Gas refrigeration (reversed Brayton) with and without regeneration, and reversible absorption COP.

Full treatment: [[Refrigeration and Heat Pump Cycles]].

## 1. Terms

- **Refrigerator and heat pump:** cyclic devices removing $Q_L$ from a cold space using work $W_{\text{net,in}}$ and rejecting $Q_H = Q_L + W_{\text{net,in}}$. A refrigerator targets $Q_L$; a heat pump targets $Q_H$. A four-way reversing valve swaps indoor and outdoor coils without reversing compressor flow.

![[2.4-01-reversed-carnot-schematic-ts.png|420]]
*Refrigerator or heat pump as a cyclic device between two reservoirs. Cengel Sec. 11-1.*

- **Coefficient of performance (COP):** ratio of desired heat transfer ($Q_L$ or $Q_H$) to $W_{\text{net,in}}$; an energy ratio that can exceed 1.
- **Ton of refrigeration (TR):** board-fixed cooling rate of 12,000 Btu/h, 200 Btu/min, 211 kJ/min, or 3.517 kW (melting one short ton of ice in 24 h).
- **Energy efficiency ratio (EER):** cooling rate in Btu/h per watt of electric input ($\text{EER} = 3.412,\text{COP}$).
- **Reversed Carnot cycle:** two isentropic and two isothermal processes setting the upper COP bound; wet compression and two-phase turbine expansion prevent building it.
- **Ideal vapor-compression cycle:** isentropic compression from saturated vapor (1-2), constant-pressure condensation to saturated liquid (2-3), isenthalpic throttling (3-4), and constant-pressure evaporation (4-1).

![[2.4-02-vapor-compression-circuit.png|420]]
*Four-component vapor-compression circuit with state numbering. Cengel Sec. 11-3.*

- **Refrigerating effect ($q_L$):** evaporator heat absorbed per kg, $h_1 - h_4$; flash vapor during throttling lowers it below $h_{fg}$.
- **Superheating and subcooling:** superheating evaporator exit vapor prevents liquid slugging; subcooling condenser liquid lowers $h_4 = h_3$ and raises $q_L$ with no extra work.
- **Refrigerant selection, ODP and GWP:** preferred fluids have low boiling point (evaporator above 1 atm), high $h_{fg}$, high critical temperature, stability, low ODP (vs. R-11), and low GWP (vs. $\text{CO}_2$).
- **Cascade refrigeration:** two cycles in series with separate refrigerants coupled by a heat exchanger for temperatures below $-40\ ^\circ\text{C}$.
- **Flash chamber and mixing chamber:** separator sending liquid fraction $(1 - x)$ to the evaporator while flash vapor cools the low-stage discharge.
- **Back-pressure valve (BPV):** throttling valve dropping warmer evaporator vapor to the colder suction pressure in a one-compressor plant.
- **Linde-Hampson system:** gas liquefaction by compression, cooling, heat exchange, and throttling below the inversion temperature ($h_1 > h_2$).
- **Gas refrigeration (reversed Brayton):** air cycle using a compressor, heat exchanger, and turbine for aircraft cabins; regeneration lowers minimum temperature, not work.
- **Absorption refrigeration:** heat-driven cycle using a cooled absorber, liquid pump, and heated generator. Pairs: ammonia-water (below $0\ ^\circ\text{C}$, rectifier) and LiBr-water (water refrigerant, above $0\ ^\circ\text{C}$).

>
> [!tip] Quick fact
> 

> - Ammonia (R-717) has the highest $h_{fg}$ (about 1,300 kJ/kg at $-10\ ^\circ\text{C}$), is class B2L, and attacks copper alloys.
> - $\text{CO}_2$ (R-744) has $T_{\text{crit}} = 31.0\ ^\circ\text{C}$ and runs transcritical in warm air.

## 2. Formulas

### Energy balances, Carnot limits and board units

$$Q_H = Q_L + W_{\text{net,in}} \qquad \text{COP}_R = \frac{Q_L}{W_{\text{net,in}}} \qquad \text{COP}_{HP} = \frac{Q_H}{W_{\text{net,in}}} = \text{COP}_R + 1$$

$$\text{COP}_{R,\text{Carnot}} = \frac{T_L}{T_H - T_L} \qquad \text{COP}_{HP,\text{Carnot}} = \frac{T_H}{T_H - T_L} \qquad (T\text{ in K})$$

- Board constants: $1\ \text{TR} = 12{,}000\ \text{Btu/h} = 200\ \text{Btu/min} = 211\ \text{kJ/min} = 3.517\ \text{kW}$ (or $3.516\ \text{kW}$); $1\ \text{hp} = 0.7457\ \text{kW}$ ($0.746\ \text{kW}$ on the board).
- Conversions: $\text{EER} = 3.412,\text{COP}_R$; $\text{kW/TR} = 3.517/\text{COP}_R$; $\text{hp/TR} = 4.715/\text{COP}_R$; condenser water $\dot{m}_w = \dot{Q}_H/(c_p \Delta T)$ with $c_p = 4.187\ \text{kJ/kg}\cdot\text{K}$.

### Ideal and actual vapor-compression cycles

![[2.4-03-ideal-cycle-ts-ph.png|420]]
*Ideal vapor-compression cycle on T-s and P-h planes for R-134a between -10 deg C and 40 deg C. Cengel Sec. 11-3.*

$$q_L = h_1 - h_4 \qquad w_{\text{in}} = h_2 - h_1 \qquad q_H = h_2 - h_3 \qquad h_4 = h_3$$

$$\text{COP}_R = \frac{h_1 - h_4}{h_2 - h_1} \qquad \text{COP}_{HP} = \frac{h_2 - h_3}{h_2 - h_1} \qquad \dot{m} = \frac{\dot{Q}_L}{h_1 - h_4} \qquad \dot{V}_1 = \dot{m}v_1$$

![[2.4-04-actual-vs-ideal-ts-ph.png|420]]
*Actual vapor-compression cycle (solid) against the ideal cycle (dashed). Cengel Sec. 11-4.*

$$\eta_C = \frac{h_{2s} - h_1}{h_2 - h_1} \qquad h_2 = h_1 + \frac{h_{2s} - h_1}{\eta_C} \qquad \eta_{II} = \frac{\text{COP}}{\text{COP}_{\text{rev}}}$$

- Flash quality: $x_4 = (h_4 - h_f)/h_{fg}$ at $P_e$.
- ASHRAE R-number ($\text{C}_m\text{H}_n\text{F}_p\text{Cl}_q$): $R\text{-}(m-1)(n+1)(p)$, $q = 2m + 2 - n - p$ (drop leading zero); R-4xx zeotropic, R-5xx azeotropic, R-6xx organic, R-7xx inorganic ($700 + M$: R-717 $\text{NH}_3$, R-718 $\text{H}_2\text{O}$, R-744 $\text{CO}_2$).

### Multi-stage, cascade, dual-evaporator and liquefaction

- Cascade (upper $H$ 1-4, lower $L$ 5-8): $\dot{m}_H(h_1 - h_4) = \dot{m}_L(h_6 - h_7)$; $\text{COP} = \dot{m}_L(h_5 - h_8)/[\dot{m}_L(h_6 - h_5) + \dot{m}_H(h_2 - h_1)]$.

![[2.4-09-two-stage-flash-chamber.png|420]]
*Two-stage compression with a flash chamber and mixing chamber on the P-h plane. Cengel Sec. 11-7.*

$$P_m \approx \sqrt{P_e P_c} \qquad x = \frac{h_6 - h_7}{h_9 - h_7} \qquad h_3 = (1 - x)h_2 + x h_9$$

$$q_L = (1 - x)(h_1 - h_8) \qquad w_{\text{in}} = (1 - x)(h_2 - h_1) + (h_4 - h_3)$$

- Dual evaporators (one compressor): $\dot{m}_i = \dot{Q}_i/(h_i - h_3)$; mixed suction $h_1 = (\dot{m}_A h_A + \dot{m}_B h_B)/(\dot{m}_A + \dot{m}_B)$.
- Linde-Hampson liquid yield: $y = (h_1 - h_2)/(h_1 - h_f)$.

### Gas refrigeration and absorption cycles

![[2.4-12-gas-refrigeration-cycle.png|420]]
*Reversed Brayton (gas refrigeration) cycle flow path and T-s diagram. Cengel Sec. 11-8.*

$$T_2 = T_1 r^{(k-1)/k} \qquad T_4 = \frac{T_3}{r^{(k-1)/k}} \qquad \text{COP}_R = \frac{1}{r^{(k-1)/k} - 1}$$

- Actual air ($c_p = 1.005\ \text{kJ/kg}\cdot\text{K}$, $k = 1.4$): $T_{2a} = T_1 + (T_2 - T_1)/\eta_C$, $T_{4a} = T_3 - \eta_T(T_3 - T_4)$, $q_L = c_p(T_1 - T_{4a})$, $w_{\text{net,in}} = c_p[(T_{2a} - T_1) - (T_3 - T_{4a})]$.
- Regenerator: $T_3 - T_4 = T_1 - T_6$, $q_L = c_p(T_6 - T_5)$, $w_{\text{net,in}} = c_p(T_2 - T_1) - c_p(T_4 - T_5)$.

$$\text{COP}_{\text{abs}} = \frac{Q_L}{Q_{\text{gen}} + W_{\text{pump}}} \approx \frac{Q_L}{Q_{\text{gen}}} \qquad \text{COP}_{\text{abs,rev}} = \left(1 - \frac{T_0}{T_s}\right)\left(\frac{T_L}{T_0 - T_L}\right)$$

Symbols: $h$ enthalpy ($\text{kJ/kg}$); $v_1$ inlet specific volume ($\text{m}^3/\text{kg}$); $\dot{m}$ mass flow ($\text{kg/s}$); $\dot{Q}_L,\dot{Q}_H$ heat rates ($\text{kW}$); $\dot{W}$ power ($\text{kW}$); $x$ quality or flash fraction; $r$ pressure ratio; $T_s,T_0,T_L$ absolute temperatures ($\text{K}$).

## 3. Worked answers

### Problem 1. Reversed Carnot refrigerator and heat pump

Given: $T_L = -10\ ^\circ\text{C} = 263.15\ \text{K}$, $T_H = 40\ ^\circ\text{C} = 313.15\ \text{K}$, $\dot{Q}_L = 10\ \text{TR} = 35.169\ \text{kW}$. $$\text{COP}_{R,\text{Carnot}} = \frac{263.15\ \text{K}}{313.15 - 263.15\ \text{K}} = \boxed{5.26} \qquad \text{COP}_{HP,\text{Carnot}} = 5.263 + 1 = \boxed{6.26}$$ $$\dot{W} = \frac{35.169\ \text{kW}}{5.263} = \boxed{6.68\ \text{kW}} \qquad \text{kW/TR} = \boxed{0.668} \qquad \text{hp/TR} = \frac{0.6682}{0.7457} = \boxed{0.896}$$ $$\dot{Q}_H = 35.169 + 6.682 = \boxed{41.85\ \text{kW}}$$

### Problem 2. Actual vapor-compression cycle with $\eta_C$ and EER

Given: $\dot{Q}_L = 10\ \text{TR} = 35.169\ \text{kW}$, $h_1 = 248.78$, $h_{2s} = 283.50$, $h_3 = h_4 = 102.32\ \text{kJ/kg}$, $\eta_C = 0.80$, $\text{COP}_{R,\text{Carnot}} = 5.263$. $$h_2 = 248.78 + \frac{283.50 - 248.78}{0.80} = \boxed{292.18\ \text{kJ/kg}}$$ $$q_L = 248.78 - 102.32 = 146.46\ \text{kJ/kg} \qquad w_{\text{in}} = 292.18 - 248.78 = 43.40\ \text{kJ/kg}$$ $$\text{COP}_R = \frac{146.46}{43.40} = \boxed{3.37} \qquad \text{EER} = 3.412(3.3747) = \boxed{11.51} \qquad \eta_{II} = \frac{3.3747}{5.263} = \boxed{64.1\%}$$ $$\dot{m} = \frac{35.169}{146.46} = \boxed{0.240\ \text{kg/s}} \qquad \dot{W} = (0.2401)(43.40) = \boxed{10.42\ \text{kW}} \qquad \dot{Q}_H = \boxed{45.59\ \text{kW}}$$

### Problem 3. Two-stage compression with flash chamber

Given: $P_e = 84.38\ \text{kPa}$, $P_c = 1016.6\ \text{kPa}$, $h_1 = 232.17$, $h_2 = 257.22$, $h_4 = 281.95$, $h_5 = h_6 = 108.27$, $h_7 = h_8 = 51.87$, $h_9 = 250.46\ \text{kJ/kg}$. $$P_m = \sqrt{(84.38)(1016.6)} = \boxed{292.9\ \text{kPa}} \qquad x = \frac{108.27 - 51.87}{250.46 - 51.87} = \boxed{0.2840}$$ $$h_3 = (0.7160)(257.22) + (0.2840)(250.46) = \boxed{255.30\ \text{kJ/kg}}$$ $$q_L = (0.7160)(232.17 - 51.87) = 129.09\ \text{kJ/kg}$$ $$w_{\text{in}} = (0.7160)(257.22 - 232.17) + (281.95 - 255.30) = 44.59\ \text{kJ/kg} \qquad \text{COP}_R = \frac{129.09}{44.59} = \boxed{2.90}$$

### Problem 4. Gas refrigeration and reversible absorption

Given (Air): $r = 4$, $T_1 = 253.15\ \text{K}$, $T_3 = 308.15\ \text{K}$, $c_p = 1.005\ \text{kJ/kg}\cdot\text{K}$, $k = 1.4$, $\eta_C = 0.85$, $\eta_T = 0.90$. $$r^{(k-1)/k} = 4^{0.4/1.4} = 1.4860 \qquad T_2 = 376.18\ \text{K} \qquad T_4 = \frac{308.15}{1.4860} = \boxed{207.4\ \text{K}} \qquad \text{COP}_{R,\text{ideal}} = \frac{1}{1.4860 - 1} = \boxed{2.06}$$ $$T_{2a} = 253.15 + \frac{376.18 - 253.15}{0.85} = 397.89\ \text{K} \qquad T_{4a} = 308.15 - 0.90(308.15 - 207.37) = \boxed{217.5\ \text{K}}$$ $$q_{L,a} = 1.005(253.15 - 217.45) = 35.88\ \text{kJ/kg} \qquad w_{\text{net},a} = 1.005[(397.89 - 253.15) - (308.15 - 217.45)] = 54.31\ \text{kJ/kg}$$ $$\text{COP}_{R,\text{actual}} = \frac{35.88}{54.31} = \boxed{0.661}$$

Given (Absorption): $T_s = 393.15\ \text{K}$, $T_0 = 303.15\ \text{K}$, $T_L = 268.15\ \text{K}$, $\dot{Q}_L = 100\ \text{kW}$, $\text{COP}_{\text{actual}} = 0.7$. $$\text{COP}_{\text{abs,rev}} = \left(1 - \frac{303.15}{393.15}\right)\left(\frac{268.15}{303.15 - 268.15}\right) = \boxed{1.75} \qquad \dot{Q}_{\text{gen,min}} = \frac{100\ \text{kW}}{1.7539} = \boxed{57.0\ \text{kW}} \qquad \dot{Q}_{\text{gen,actual}} = \boxed{142.9\ \text{kW}}$$

## 4. Traps

- **Celsius in Carnot COP:** convert temperatures to kelvin before computing $T_L/(T_H - T_L)$.
- **Misapplying $\text{COP}_{HP} = \text{COP}_R + 1$:** holds only for one cycle between the same fixed states.
- **Swapping state 2 and state 3:** condenser entrance is compressor exit (state 2); condenser exit is liquid (state 3).
- **Using $h_4 = h_f(P_e)$:** throttling is isenthalpic ($h_4 = h_3$); using $h_f$ ignores flash vapor and overstates $q_L$.
- **Unit slips:** use $1\ \text{TR} = 3.517\ \text{kW}$ (or $3.516\ \text{kW}$ if stated), not 3.5 or 3.6; $\text{COP} = \text{EER}/3.412$; use printed problem enthalpies over textbook tables.
- **Motor input vs. compressor work:** condenser heat is $\dot{Q}_L + \dot{W}_{\text{compressor}}$, not motor electric input.
- **Cascade temperature and flow:** the lower loop condenses 5 to 10 K above the upper evaporator, and $\dot{m}_H > \dot{m}_L$.
- **Omitting $(1 - x)$ in flash chambers:** only the liquid fraction $(1 - x)$ passes through the evaporator and low-stage compressor.
- **Back-pressure valve:** throttles warmer evaporator vapor at constant enthalpy; one compressor uses more power than separate compressors.
- **Gas cycle and absorption:** raising $r$ lowers gas-cycle COP; regeneration lowers minimum temperature while lowering COP; absorption COP divides by $Q_{\text{gen}}$ (cooled absorber, heated generator).
