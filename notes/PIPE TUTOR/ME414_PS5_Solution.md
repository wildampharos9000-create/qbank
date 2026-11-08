---
type: solution
area: Power Plant Engineering
topic: "Problem Set 5 - Geothermal, Combined Cycle and Cogeneration"
subtopic:
  - "P1 Single-flash geothermal plant"
  - "P2 Dry steam geothermal plant"
  - "P3 Binary geothermal plant (isobutane)"
  - "P4 Single-flash plant, turbine efficiency from exit quality"
  - "P5 GT-ST combined plant with supplementary firing"
  - "P6 Cogeneration cycle with process-heat extraction"
source: "ME 414 Problem Set 5 (NEUST); method per Mallare 07 Geothermal deck and Lesson 8.0 Combined Cycle"
status: unread
board-subject: PIPE
---
# ME 414 Power Plant Engineering - Problem Set 5

> [!abstract] Basis used in every problem
> - **Mallare convention:** geothermal well water is taken as saturated liquid at the well temperature, $h_1 = h_f$ at $T_1$.
> - **Plant thermal efficiency (geothermal)** = turbine power / ($\dot m_g * h_1$), all the well water, as in the Mallare deck.
> - Steam properties: IAPWS-IF97 values at the rows of the Çengel tables, interpolated linearly where the row is not printed. Your table may differ in the second decimal.
> - Absolute temperature: $T(K) = T(°C) + 273$.

## Answer summary

| Problem | Item | Answer |
|---|---|---|
| 1 | a. Steam flow | 10.07 kg/s |
| 1 | b. Turbine power; thermal efficiency | 4913.5 kW; 5.76 % |
| 2 | Steam flow; condenser duty | 2.2497 kg/s; 4773.4 kW |
| 3 | a. Isobutane flow | 343.25 kg/s |
| 3 | b. Net power | 20,186.5 kW |
| 3 | c. Thermal efficiency | 12.18 % |
| 4 | a. Steam flow | 38.18 kg/s |
| 4 | b. Turbine isentropic efficiency | 68.63 % |
| 4 | c. Turbine power | 15,403.3 kW |
| 4 | d. Plant thermal efficiency | 6.76 % |
| 5 | a. Air flow; steam flow | 395.94 kg/s; 82.20 kg/s |
| 5 | b. GT power; ST power | 87.68 MW; 112.32 MW |
| 5 | c. Combined thermal efficiency | 49.83 % |
| 5 | d. Air-fuel ratio | 42.71 |
| 6 | a. Steam generator heat | 8.612 × 10⁶ kJ/h |
| 6 | b. Building heating | 9.991 × 10⁵ kJ/h |
| 6 | c. Condenser heat | 5.447 × 10⁶ kJ/h |
| 6 | d. Net power | 2.166 × 10⁶ kJ/h |

---

## Problem 1. Single-flash geothermal plant

> [!question] Problem 1 (10 pts)
> Geothermal liquid water at 200 °C is extracted from a geothermal well at a rate of 100 kg/s. This water is flashed to a pressure of 500 kPa in the flash chamber of a single-flash geothermal power plant. The condenser is maintained at a pressure 10 kPa. The isentropic efficiency of the turbine is 83%.
> a. What is the mass flow rate of steam at the turbine inlet?
> b. Determine the power output from the turbine and the thermal efficiency of the plant.

**Given:** $T_1 = 200$ °C, $\dot m_g = 100$ kg/s, flash pressure $P_2 = 500$ kPa, condenser $P_4 = 10$ kPa, $e_t = 0.83$.

**State points:** 1 well, 2 after flash, 3 turbine inlet (sat. vapor at 500 kPa), 4 turbine exhaust at 10 kPa.

**Properties**

| Row | $h_f$ | $h_{fg}$ | $h_g$ | $s_f$ | $s_{fg}$ | $s_g$ |
|---|---|---|---|---|---|---|
| 200 °C | 852.39 | | | | | |
| 500 kPa | 640.19 | 2107.92 | 2748.11 | | | 6.8206 |
| 10 kPa | 191.81 | 2392.07 | | 0.6492 | 7.4997 | |

### a. Mass flow of steam at turbine inlet

$h_1 = h_f$ at 200 °C

$h_1 = 852.39\ \text{kJ/kg}$

$h_2 = h_1 = 852.39\ \text{kJ/kg}$

$x_2 = (h_2 - h_{f2}) / h_{fg2}$

$x_2 = (852.39 - 640.19) / 2107.92$

$x_2 = 212.20 / 2107.92$

$x_2 = 0.1007$

$\dot m_s = x_2 * \dot m_g$

$\dot m_s = 0.1007 * 100$

$\boxed{\dot m_s = 10.07\ \text{kg/s}}$

### b. Turbine power and plant thermal efficiency

$h_3 = h_g$ at 500 kPa $= 2748.11\ \text{kJ/kg}$

$s_3 = s_g$ at 500 kPa $= 6.8206\ \text{kJ/kg·K}$

$s_4 = s_3 = 6.8206\ \text{kJ/kg·K}$

$x_4 = (s_4 - s_{f4}) / s_{fg4}$

$x_4 = (6.8206 - 0.6492) / 7.4997$

$x_4 = 0.8229$

$h_4 = h_{f4} + x_4 * h_{fg4}$

$h_4 = 191.81 + 0.8229 * 2392.07$

$h_4 = 2160.24\ \text{kJ/kg}$

$h_3 - h_4 = 2748.11 - 2160.24$

$h_3 - h_4 = 587.87\ \text{kJ/kg}$

$W_T' = \dot m_s * (h_3 - h_4) * e_t$

$W_T' = 10.07 * 587.87 * 0.83$

$\boxed{W_T' = 4913.5\ \text{kW}}$

$\dot m_g * h_1 = 100 * 852.39$

$\dot m_g * h_1 = 85{,}239.0\ \text{kW}$

$e_{th} = W_T' / (\dot m_g * h_1)$

$e_{th} = 4913.5 / 85{,}239.0$

$\boxed{e_{th} = 5.76\ \%}$

> [!note] Efficiency basis
> Mallare basis: heat supplied = $\dot m_g * h_1$. Çengel's version of this problem measures heat from the 25 °C dead state, $\dot m_g * (h_1 - h_0)$, and gets a higher figure. Use the Mallare basis for ME 414.

---

## Problem 2. Dry steam plant

> [!question] Problem 2 (10 pts)
> The simplest type of geothermal power plant is the dry steam plant. Steam at 180 °C and a pressure of 400 kPa comes out the well into a turbine. The turbine effluent has a pressure of 20 kPa and a quality of 0.9 and is sent to a condenser to make saturated liquid. The liquid water is finally pumped back underground. If the turbine should produce 1 MW, calculate the required mass flow rate of geothermal steam. Calculate the condenser duty (heat rejected).

**Given:** turbine inlet 400 kPa, 180 °C; exhaust 20 kPa, $x_2 = 0.9$; condenser exit saturated liquid at 20 kPa; $W_T = 1$ MW $= 1000$ kW.

**Properties**

Superheated steam at 400 kPa (bracketing rows):

| T (°C) | h (kJ/kg) |
|---|---|
| 150 | 2752.78 |
| **180** | **2817.71** |
| 200 | 2860.99 |

Saturated at 20 kPa: $h_f = 251.40$, $h_{fg} = 2357.55\ \text{kJ/kg}$

### Turbine inlet enthalpy (interpolation)

$f = (180 - 150) / (200 - 150)$

$f = 0.6$

$h_1 = 2752.78 + 0.6 * (2860.99 - 2752.78)$

$h_1 = 2817.71\ \text{kJ/kg}$

### Turbine exhaust enthalpy

$h_2 = h_f + x_2 * h_{fg}$

$h_2 = 251.40 + 0.9 * 2357.55$

$h_2 = 2373.20\ \text{kJ/kg}$

### Required steam flow

$W_T = \dot m_s * (h_1 - h_2)$

$\dot m_s = W_T / (h_1 - h_2)$

$\dot m_s = 1000 / (2817.71 - 2373.20)$

$\dot m_s = 1000 / 444.51$

$\boxed{\dot m_s = 2.2497\ \text{kg/s}}$

### Condenser duty

$h_3 = h_f$ at 20 kPa $= 251.40\ \text{kJ/kg}$

$Q_R = \dot m_s * (h_2 - h_3)$

$Q_R = 2.2497 * (2373.20 - 251.40)$

$Q_R = 2.2497 * 2121.80$

$\boxed{Q_R = 4773.4\ \text{kW}}$

---

## Problem 3. Binary geothermal plant (isobutane)

> [!question] Problem 3 (15 pts)
> A binary geothermal power plant located in Mindanao uses geothermal water at 160 °C as the heat source. The plant operates on the simple Rankine Cycle with isobutane as the working fluid. Geothermal heat is transferred to the cycle by a 2-shell pass and 8-tube pass, shell and tube heat exchanger in which geothermal liquid water enters at 160 °C at a rate of 555.9 kg/s to the tube side and leaves at 90 °C. Isobutane enters the turbine at 3.25 MPa and 147 °C and leaves at 79.5 °C and 410 kPa. Isobutane is condensed in an unmixed cross flow air-cooled condenser and pumped to the heat exchanger pressure. Site ambient temperature and pressure are 15 °C and 101.325 kPa, respectively. The pump has an isentropic efficiency of 90%. Determine:
> a. the mass flow rate of isobutane in the binary cycle
> b. the net power output from the plant if 10 percent of the turbine power output is used for the fans of condenser
> c. the thermal efficiency of the binary cycle
>
> Note: The properties of isobutane are: $h_1 = 761.54$ kJ/kg, $h_2 = 670.40$ kJ/kg, $h_2' = 689.74$ kJ/kg, $h_3 = 273.01$ kJ/kg, $v_3 = 0.001842$ m³/kg. Take the specific heat of geothermal water to be $c_p = 4.258$ kJ/kgK.

**Given:** geothermal water 555.9 kg/s, 160 °C in, 90 °C out, $c_p = 4.258$ kJ/kg·K. Isobutane: $h_1 = 761.54$ (turbine inlet), $h_2' = 689.74$ (actual turbine exit), $h_3 = 273.01$ (condenser exit), $v_3 = 0.001842$ m³/kg. Turbine inlet 3.25 MPa; condenser 410 kPa; $e_P = 0.90$; fans take 10 % of turbine power.

> [!note] Data not needed
> The heat exchanger layout (2-shell, 8-tube pass), the air-cooled condenser type, the site ambient conditions and the isentropic $h_2 = 670.40$ do not enter parts a to c.

### Heat from the geothermal water

$Q_{in} = \dot m_{geo} * c_p * (t_{in} - t_{out})$

$Q_{in} = 555.9 * 4.258 * (160 - 90)$

$Q_{in} = 165{,}691.6\ \text{kW}$

### Pump exit state (state 4)

$w_P = v_3 * (P_4 - P_3) / e_P$

$w_P = 0.001842 * (3250 - 410) / 0.90$

$w_P = 5.81\ \text{kJ/kg}$

$h_4 = h_3 + w_P$

$h_4 = 273.01 + 5.81$

$h_4 = 278.82\ \text{kJ/kg}$

### a. Mass flow of isobutane

$Q_{in} = \dot m_{iso} * (h_1 - h_4)$

$\dot m_{iso} = Q_{in} / (h_1 - h_4)$

$\dot m_{iso} = 165{,}691.6 / (761.54 - 278.82)$

$\dot m_{iso} = 165{,}691.6 / 482.72$

$\boxed{\dot m_{iso} = 343.25\ \text{kg/s}}$

### b. Net power output

$W_T = \dot m_{iso} * (h_1 - h_2')$

$W_T = 343.25 * (761.54 - 689.74)$

$W_T = 343.25 * 71.80$

$W_T = 24{,}645.3\ \text{kW}$

$W_P = \dot m_{iso} * w_P$

$W_P = 343.25 * 5.81$

$W_P = 1994.3\ \text{kW}$

$W_{fan} = 0.10 * W_T$

$W_{fan} = 0.10 * 24{,}645.3$

$W_{fan} = 2464.5\ \text{kW}$

$W_{net} = W_T - W_P - W_{fan}$

$W_{net} = 24{,}645.3 - 1994.3 - 2464.5$

$\boxed{W_{net} = 20{,}186.5\ \text{kW}}$

### c. Thermal efficiency of the binary cycle

$e_{th} = W_{net} / Q_{in}$

$e_{th} = 20{,}186.5 / 165{,}691.6$

$\boxed{e_{th} = 12.18\ \%}$

---

## Problem 4. Single-flash plant, efficiency from exit moisture

> [!question] Problem 4 (15 pts)
> The geothermal resource exits as a saturated liquid at 230 °C. The geothermal liquid is withdrawn from the production well at a rate of 230 kg/s, and is flashed to a pressure of 500 kPa by an essentially flashing process where the resulting vapor is separated from the liquid in a separator and directed to the turbine. The steam leaves the turbine at 10 kPa with a moisture content of 10% and enters the condenser where it is condensed and routed to a reinjection well along with the liquid coming off the separator. Determine:
> a. the mass flow rate of steam through the turbine
> b. the isentropic efficiency of the turbine
> c. the power output of the turbine
> d. the thermal efficiency of the plant

**Given:** saturated liquid at 230 °C, $\dot m_g = 230$ kg/s, flash to 500 kPa, exhaust 10 kPa with 10 % moisture ($x_4' = 0.90$).

**Properties**

| Row | $h_f$ | $h_{fg}$ | $h_g$ | $s_f$ | $s_{fg}$ | $s_g$ |
|---|---|---|---|---|---|---|
| 230 °C | 990.21 | | | | | |
| 500 kPa | 640.19 | 2107.92 | 2748.11 | | | 6.8206 |
| 10 kPa | 191.81 | 2392.07 | | 0.6492 | 7.4997 | |

### a. Mass flow of steam through the turbine

$h_1 = h_f$ at 230 °C $= 990.21\ \text{kJ/kg}$

$h_2 = h_1 = 990.21\ \text{kJ/kg}$

$x_2 = (h_2 - h_{f2}) / h_{fg2}$

$x_2 = (990.21 - 640.19) / 2107.92$

$x_2 = 350.02 / 2107.92$

$x_2 = 0.1660$

$\dot m_s = x_2 * \dot m_g$

$\dot m_s = 0.1660 * 230$

$\boxed{\dot m_s = 38.18\ \text{kg/s}}$

### b. Isentropic efficiency of the turbine

$h_3 = 2748.11\ \text{kJ/kg}$, $s_3 = 6.8206\ \text{kJ/kg·K}$

Ideal exit (same as Problem 1, since both are 500 kPa to 10 kPa):

$x_4 = (6.8206 - 0.6492) / 7.4997$

$x_4 = 0.8229$

$h_4 = 191.81 + 0.8229 * 2392.07$

$h_4 = 2160.24\ \text{kJ/kg}$

Actual exit:

$h_4' = h_f + x_4' * h_{fg}$

$h_4' = 191.81 + 0.90 * 2392.07$

$h_4' = 2344.67\ \text{kJ/kg}$

$e_t = (h_3 - h_4') / (h_3 - h_4)$

$e_t = (2748.11 - 2344.67) / (2748.11 - 2160.24)$

$e_t = 403.44 / 587.87$

$\boxed{e_t = 0.6863 = 68.63\ \%}$

### c. Power output of the turbine

$W_T' = \dot m_s * (h_3 - h_4')$

$W_T' = 38.18 * 403.44$

$\boxed{W_T' = 15{,}403.3\ \text{kW}}$

### d. Thermal efficiency of the plant

$\dot m_g * h_1 = 230 * 990.21$

$\dot m_g * h_1 = 227{,}748.3\ \text{kW}$

$e_{th} = W_T' / (\dot m_g * h_1)$

$e_{th} = 15{,}403.3 / 227{,}748.3$

$\boxed{e_{th} = 6.76\ \%}$

---

## Problem 5. Combined GT-ST plant with supplementary firing

> [!question] Problem 5 (15 pts)
> In a combined gas turbine-steam turbine power plant, the exhaust gas from the open cycle gas turbine is the supply gas to the steam generator of the steam cycle at which additional fuel is burned in the gas. The pressure ratio for the gas turbine is 7.5, the air inlet temperature is 15 °C and the maximum cycle temperature is 750 °C. Combustion of additional fuel raises the gas temperature to 750 °C and the gas leaves the steam generator at 100 °C. The steam is supplied to the turbine at 5 MPa, 600 °C and the condenser pressure is 0.01 MPa. The total power output of the plant is 200 MW. The calorific value of the fuel burned is 43.3 MJ/kg. Neglecting the effect of the mass flow rate of fuel on the airflow (Neglect pump work.), Determine:
> a. The flow rates of air and steam required
> b. The power output of the gas turbine and steam turbine
> c. The thermal efficiency of the combined plant
> d. Air fuel ratio
>
> Combustion gases: $C_p = 1.11$ kJ/kgK and $k = 1.33$
> Air: $C_p = 1.005$ kJ/kgK and $k = 1.4$

**Given:** $r_p = 7.5$, $T_1 = 15$ °C $= 288$ K, $T_3 = 750$ °C $= 1023$ K. Supplementary firing reheats the GT exhaust to 1023 K; gas leaves the HRSG at 100 °C $= 373$ K. Steam 5 MPa, 600 °C; condenser 10 kPa. Total output 200 MW. Fuel heating value 43,300 kJ/kg. Pump work neglected.

Air: $c_{pa} = 1.005$ kJ/kg·K, $k_a = 1.4$. Gas: $c_{pg} = 1.11$ kJ/kg·K, $k_g = 1.33$.

**States:** gas 1 compressor inlet, 2 compressor exit, 3 GT inlet, 4 GT exit, 5 after supplementary firing (1023 K), 6 HRSG exit (373 K). Steam A turbine inlet, B turbine exit, C condensate.

> [!note] Assumptions
> - No compressor or turbine efficiency is given: both are isentropic.
> - Heat added in the GT combustor uses the gas $c_{pg}$, since the stream leaving the combustor is combustion gas.
> - "Neglecting the effect of fuel mass flow on airflow": the gas flow equals the air flow $\dot m_a$.

### Gas turbine cycle (per kg of air)

$T_2 = T_1 * r_p^{(k_a - 1)/k_a}$

$T_2 = 288 * 7.5^{(1.4 - 1)/1.4}$

$T_2 = 288 * 1.7784$

$T_2 = 512.2\ \text{K}$

$T_4 = T_3 / r_p^{(k_g - 1)/k_g}$

$T_4 = 1023 / 7.5^{(1.33 - 1)/1.33}$

$T_4 = 1023 / 1.6486$

$T_4 = 620.5\ \text{K}$

$w_C = c_{pa} * (T_2 - T_1)$

$w_C = 1.005 * (512.2 - 288)$

$w_C = 225.32\ \text{kJ/kg}$

$w_T = c_{pg} * (T_3 - T_4)$

$w_T = 1.11 * (1023 - 620.5)$

$w_T = 446.78\ \text{kJ/kg}$

$w_{GT} = w_T - w_C$

$w_{GT} = 446.78 - 225.32$

$w_{GT} = 221.46\ \text{kJ/kg air}$

### Heat added (per kg of air)

GT combustor:

$q_1 = c_{pg} * (T_3 - T_2)$

$q_1 = 1.11 * (1023 - 512.2)$

$q_1 = 566.99\ \text{kJ/kg}$

Supplementary firing:

$q_2 = c_{pg} * (T_5 - T_4)$

$q_2 = 1.11 * (1023 - 620.5)$

$q_2 = 446.78\ \text{kJ/kg}$

$q_{total} = q_1 + q_2$

$q_{total} = 566.99 + 446.78$

$q_{total} = 1013.77\ \text{kJ/kg air}$

### Steam cycle (per kg of steam)

At 5 MPa, 600 °C: $h_A = 3666.83\ \text{kJ/kg}$, $s_A = 7.2604\ \text{kJ/kg·K}$

At 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$

$x_B = (s_A - s_f) / s_{fg}$

$x_B = (7.2604 - 0.6492) / 7.4997$

$x_B = 0.8815$

$h_B = h_f + x_B * h_{fg}$

$h_B = 191.81 + 0.8815 * 2392.07$

$h_B = 2300.42\ \text{kJ/kg}$

$w_{ST} = h_A - h_B$

$w_{ST} = 3666.83 - 2300.42$

$w_{ST} = 1366.41\ \text{kJ/kg steam}$

Pump work neglected, so the feedwater enters the HRSG at $h_C = h_f = 191.81\ \text{kJ/kg}$.

$q_s = h_A - h_C$

$q_s = 3666.83 - 191.81$

$q_s = 3475.02\ \text{kJ/kg steam}$

### HRSG balance (steam per kg of air)

$\dot m_a * c_{pg} * (T_5 - T_6) = \dot m_{st} * (h_A - h_C)$

$q_{HRSG} = c_{pg} * (T_5 - T_6)$

$q_{HRSG} = 1.11 * (1023 - 373)$

$q_{HRSG} = 721.50\ \text{kJ/kg air}$

$\dot m_{st} / \dot m_a = q_{HRSG} / q_s$

$\dot m_{st} / \dot m_a = 721.50 / 3475.02$

$\dot m_{st} / \dot m_a = 0.2076\ \text{kg steam/kg air}$

### a. Flow rates of air and steam

$w_{plant} = w_{GT} + (\dot m_{st} / \dot m_a) * w_{ST}$

$w_{plant} = 221.46 + 0.2076 * 1366.41$

$w_{plant} = 505.13\ \text{kJ/kg air}$

$\dot m_a = W_{total} / w_{plant}$

$\dot m_a = 200{,}000 / 505.13$

$\boxed{\dot m_a = 395.94\ \text{kg/s}}$

$\dot m_{st} = 0.2076 * \dot m_a$

$\dot m_{st} = 0.2076 * 395.94$

$\boxed{\dot m_{st} = 82.20\ \text{kg/s}}$

### b. Power output of the gas turbine and steam turbine

$P_{GT} = \dot m_a * w_{GT}$

$P_{GT} = 395.94 * 221.46$

$\boxed{P_{GT} = 87{,}684.9\ \text{kW} = 87.68\ \text{MW}}$

$P_{ST} = \dot m_{st} * w_{ST}$

$P_{ST} = 82.20 * 1366.41$

$\boxed{P_{ST} = 112{,}318.9\ \text{kW} = 112.32\ \text{MW}}$

Check: $87.68 + 112.32 = 200.00$ MW.

### c. Thermal efficiency of the combined plant

$e_{cc} = w_{plant} / q_{total}$

$e_{cc} = 505.13 / 1013.77$

$\boxed{e_{cc} = 49.83\ \%}$

### d. Air-fuel ratio

$Q_{total} = \dot m_a * q_{total}$

$Q_{total} = 395.94 * 1013.77$

$Q_{total} = 401{,}392.1\ \text{kW}$

$\dot m_f = Q_{total} / HV$

$\dot m_f = 401{,}392.1 / 43{,}300$

$\dot m_f = 9.270\ \text{kg/s}$

$A/F = \dot m_a / \dot m_f$

$A/F = 395.94 / 9.270$

$\boxed{A/F = 42.71}$

> [!note] A/F basis
> This is the overall ratio, counting fuel burned in both the GT combustor and the supplementary burner. For the GT combustor alone: $A/F = 43{,}300 / 566.99 = 76.37$.

---

## Problem 6. Cogeneration cycle

> [!question] Problem 6 (15 pts)
> Water is the working fluid in a cogeneration cycle that generates electricity and provides heat for campus buildings. Steam at 2 MPa, 320 °C, enters a two-stage turbine with a mass flow rate of 0.82 kg/s. A fraction of the total flow, 0.141, is extracted between the two stages at 0.15 MPa to provide for building heating, and the remainder expands through the second stage to the condenser pressure of 0.06 bar. Condensate returns from the campus buildings at 0.1 MPa, 60 °C and passes through a trap into the condenser, where it is reunited with the main feedwater flow. Saturated liquid leaves the condenser at 0.06 bar. Each turbine stage has an isentropic efficiency of 80%, and the pumping process can be considered isentropic. Determine:
> a. the rate of heat transfer to the working fluid passing through the steam generator, in kJ/h.
> b. the rate of heat transfer for building heating, in kJ/h.
> c. the rate of heat transfer to the cooling water passing through the condenser, in kJ/h.
> d. the net power developed, in kJ/h.

**Given:** turbine inlet 2 MPa, 320 °C, $\dot m = 0.82$ kg/s. Extraction 0.141 of total flow at 0.15 MPa to building heating. Condenser 0.06 bar $= 6$ kPa. Return condensate 0.1 MPa, 60 °C, throttled into the condenser. Each turbine stage $e_t = 0.80$; pump isentropic.

**States:** 1 turbine inlet, 2 extraction (actual), 3 second-stage exit (actual), 4 condenser exit (sat. liquid 6 kPa), 5 pump exit, 6 return condensate.

### Properties

**State 1**, superheated at 2 MPa (bracketing rows):

| T (°C) | h (kJ/kg) | s (kJ/kg·K) |
|---|---|---|
| 300 | 3024.25 | 6.7685 |
| **320** | **3069.61** | **6.8444** |
| 350 | 3137.64 | 6.9582 |

$f = (320 - 300) / (350 - 300)$

$f = 0.4$

$h_1 = 3024.25 + 0.4 * (3137.64 - 3024.25)$

$h_1 = 3069.61\ \text{kJ/kg}$

$s_1 = 6.7685 + 0.4 * (6.9582 - 6.7685)$

$s_1 = 6.8444\ \text{kJ/kg·K}$

**Saturated at 150 kPa:** $h_f = 467.08$, $h_{fg} = 2226.03$, $s_f = 1.4336$, $s_{fg} = 5.7894$

**Saturated at 6 kPa** (bracketing rows):

| P (kPa) | $h_f$ | $h_{fg}$ | $s_f$ | $s_{fg}$ |
|---|---|---|---|---|
| 5.0 | 137.77 | 2423.00 | 0.4763 | 7.9177 |
| **6.0** | **150.17** | **2415.92** | **0.5163** | **7.8202** |
| 7.5 | 168.76 | 2405.30 | 0.5763 | 7.6739 |

$f = (6 - 5) / (7.5 - 5)$

$f = 0.4$

$h_{f} = 137.77 + 0.4 * (168.76 - 137.77) = 150.17$

$h_{fg} = 2423.00 + 0.4 * (2405.30 - 2423.00) = 2415.92$

$s_{f} = 0.4763 + 0.4 * (0.5763 - 0.4763) = 0.5163$

$s_{fg} = 7.9177 + 0.4 * (7.6739 - 7.9177) = 7.8202$

$v_f = 0.001006\ \text{m}^3/\text{kg}$

**State 6 (return condensate):** compressed liquid, take $h_6 = h_f$ at 60 °C $= 251.15\ \text{kJ/kg}$. The trap is a throttle, so $h$ is unchanged entering the condenser.

### First stage (2 MPa to 0.15 MPa)

$s_{2s} = s_1 = 6.8444$

$x_{2s} = (s_{2s} - s_f) / s_{fg}$

$x_{2s} = (6.8444 - 1.4336) / 5.7894$

$x_{2s} = 0.9346$

$h_{2s} = h_f + x_{2s} * h_{fg}$

$h_{2s} = 467.08 + 0.9346 * 2226.03$

$h_{2s} = 2547.53\ \text{kJ/kg}$

$h_2 = h_1 - e_t * (h_1 - h_{2s})$

$h_2 = 3069.61 - 0.80 * (3069.61 - 2547.53)$

$h_2 = 2651.95\ \text{kJ/kg}$

$x_2 = (h_2 - h_f) / h_{fg}$

$x_2 = (2651.95 - 467.08) / 2226.03$

$x_2 = 0.9815$

$s_2 = s_f + x_2 * s_{fg}$

$s_2 = 1.4336 + 0.9815 * 5.7894$

$s_2 = 7.1159\ \text{kJ/kg·K}$

### Second stage (0.15 MPa to 6 kPa)

$s_{3s} = s_2 = 7.1159$

$x_{3s} = (s_{3s} - s_f) / s_{fg}$

$x_{3s} = (7.1159 - 0.5163) / 7.8202$

$x_{3s} = 0.8439$

$h_{3s} = h_f + x_{3s} * h_{fg}$

$h_{3s} = 150.17 + 0.8439 * 2415.92$

$h_{3s} = 2188.96\ \text{kJ/kg}$

$h_3 = h_2 - e_t * (h_2 - h_{3s})$

$h_3 = 2651.95 - 0.80 * (2651.95 - 2188.96)$

$h_3 = 2281.56\ \text{kJ/kg}$

### Pump

$h_4 = h_f$ at 6 kPa $= 150.17\ \text{kJ/kg}$

$w_P = v_f * (P_5 - P_4)$

$w_P = 0.001006 * (2000 - 6)$

$w_P = 2.01\ \text{kJ/kg}$

$h_5 = h_4 + w_P$

$h_5 = 150.17 + 2.01$

$h_5 = 152.18\ \text{kJ/kg}$

### Mass flows

$\dot m_2 = 0.141 * 0.82 = 0.1156\ \text{kg/s}$ (to heating)

$\dot m_3 = 0.82 - 0.1156 = 0.7044\ \text{kg/s}$ (to second stage)

### a. Heat transfer in the steam generator

$\dot Q_{in} = \dot m * (h_1 - h_5) * 3600$

$\dot Q_{in} = 0.82 * (3069.61 - 152.18) * 3600$

$\boxed{\dot Q_{in} = 8.612 \times 10^6\ \text{kJ/h}}$

### b. Heat transfer for building heating

$\dot Q_{heat} = \dot m_2 * (h_2 - h_6) * 3600$

$\dot Q_{heat} = 0.1156 * (2651.95 - 251.15) * 3600$

$\boxed{\dot Q_{heat} = 9.991 \times 10^5\ \text{kJ/h}}$

### c. Heat transfer to the condenser cooling water

$\dot Q_{cond} = [\dot m_3 * h_3 + \dot m_2 * h_6 - \dot m * h_4] * 3600$

$\dot Q_{cond} = [0.7044 * 2281.56 + 0.1156 * 251.15 - 0.82 * 150.17] * 3600$

$\boxed{\dot Q_{cond} = 5.447 \times 10^6\ \text{kJ/h}}$

### d. Net power developed

$W_T = [\dot m * (h_1 - h_2) + \dot m_3 * (h_2 - h_3)] * 3600$

$W_T = [0.82 * (3069.61 - 2651.95) + 0.7044 * (2651.95 - 2281.56)] * 3600$

$W_T = 2{,}172{,}182\ \text{kJ/h}$

$W_P = \dot m * w_P * 3600$

$W_P = 0.82 * 2.01 * 3600$

$W_P = 5934\ \text{kJ/h}$

$W_{net} = W_T - W_P$

$W_{net} = 2{,}172{,}182 - 5934$

$\boxed{W_{net} = 2.166 \times 10^6\ \text{kJ/h}}$

Check: $\dot Q_{in} = W_{net} + \dot Q_{heat} + \dot Q_{cond}$

$8{,}612{,}253 = 2{,}166{,}248 + 999{,}117 + 5{,}446{,}888$ ✓
