---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Geothermal Power Plants"
drill: geothermal
board-subject: PIPE
tags:
  - power-plant-engineering
  - geothermal-power-plants
  - reviewer
---

# Geothermal Power Plants - Reviewer

> [!abstract] What this lesson asks for
> - Field terms, four geothermal sources, six plant types, main components, and Philippine stations.
> - Single-flash cycle: throttling quality $x_2$, steam/brine split, turbine/generator output, and plant efficiency.
> - Production well count from electrical output and combined efficiencies.
> - Condenser heat rejection and cooling-water flow (surface and direct-contact).
> - Binary cycle heat balance, organic fluid flow, net power after pump/fan loads, and thermal efficiency.

Full treatment, derivations, and every worked step: [[Geothermal Power Plants]].

## 1. Terms

- **Geothermal energy:** Natural heat in the Earth's crust, tapped in volcanic belts at 80 to 350 °C (reservoirs $>180\ ^\circ\text{C}$ supply most power plants).
- **Magma:** Molten silicate rock beneath the surface (up to ~1200 °C) heating surrounding rock and groundwater.[^1]
- **Well-bore product:** Fluid leaving a production well (dry steam, pressurized hot water, or a two-phase mixture).
- **Steam-dominated (vapor-dominated) field:** Wells discharge dry or slightly superheated steam directly.
- **Liquid-dominated (hot-water) field:** Wells discharge pressurized hot water; needs flashing or a heat exchanger.
- **Fumarole:** Vent or crack releasing steam and volcanic gases.
- **Four geothermal sources:** (1) **Hydrothermal fluids** (only commercial source today), (2) **geopressurized brines** ($>3$ km deep, dissolved methane), (3) **hot dry rock** (fractured by injected water), and (4) **magma**.
- **Energy conversion:** Heat in hot water or steam drives a turbine (mechanical), which drives a generator (electrical). Stations run as **base-load** plants (steady output, zero fuel cost).

| Plant type | Resource | Turbine fluid | Key hardware |
| :---- | :---- | :---- | :---- |
| Dry steam | Vapor-dominated | Geothermal steam | Rock catcher |
| Single flash | Liquid ($>180\ ^\circ\text{C}$) | Flashed steam | Throttle valve, cyclone separator |
| Double flash | Liquid-dominated | HP and LP steam | Separator + LP flasher (+15 to 25 % output) |
| Pumped wells | Low-pressure water | Flashed steam | Down-hole pump (prevents wellbore scaling) |
| Binary | Moderate (100 to 180 °C) | Organic fluid | Vaporizer heat exchanger, closed loop[^2] |
| Flash/binary | Hot water or mixture | Steam + organic | Separator + binary loop on rejected brine |

![[geothermal-11-plant-selection-by-temperature.webp|420]]
*Plant selection by reservoir temperature and fluid phase: binary below 180 °C, flash above 180 °C, dry steam for vapor-dominated fields.*

![[geothermal-04-double-flash-plant.webp|420]]
*Double-flash plant: HP separator and turbine, plus LP flasher feeding the LP turbine side. Agulan L7.0, slide 15.*

- **Components:** Production well, separator/flasher (or vaporizer), turbine, generator, condenser (oversized vacuum ejectors/pumps for non-condensable $\text{CO}_2$ and $\text{H}_2\text{S}$), cooling tower, and reinjection well.
- **Pros and cons:** Renewable, low emissions, weather-independent base load, zero fuel cost; site-limited to volcanic belts, releases $\text{CO}_2$/$\text{H}_2\text{S}$ if unabated, induced-seismicity risk, managed reinjection needed.
- **Philippine plants (lesson):** Tiwi, Albay (330 MW); Mak-Ban, Laguna (330 MW)[^3]; Tongonan, Leyte (112.5 MW); Palinpinon, Negros Oriental (112.5 MW).

## 2. Formulas

![[geothermal-08-single-flash-schematic-state-points.webp|420]]
*Single-flash state points: well (1), throttle exit (2), turbine inlet (3), exhaust (4), condensate (5), reinjected brine (6). Capote & Mandawe p. 499; Agulan L7.0 PS, p. 6.*

![[geothermal-10-single-flash-ts-worked-example.webp|420]]
*Single-flash plant on T-s from Sample Problem 1: throttling 1-2, separation into 6 and 3, isentropic 3-4s, actual 3-4', condensation 4'-5.*

**Single-flash throttling, turbine, wells, and efficiency (states 1 to 4)**

$$h_2 = h_1, \qquad x_2 = \frac{h_1 - h_{f2}}{h_{fg2}}, \qquad \dot m_s = x_2,\dot m_g, \qquad \dot m_b = (1 - x_2),\dot m_g$$

$$x_4 = \frac{s_3 - s_{f4}}{s_{fg4}}, \qquad h_4 = h_{f4} + x_4 h_{fg4}, \qquad h_4' = h_3 - e_t(h_3 - h_4)$$

$$W_T = \dot m_s(h_3 - h_4), \qquad W_T' = e_t W_T, \qquad BP = e_m W_T', \qquad EP = e_g BP = e_{me} W_T'$$

$$e_{\text{th}}' = \frac{W_T'}{\dot m_g h_1}, \qquad e_{\text{overall}} = \frac{EP}{\dot m_g h_1}, \qquad n = \frac{\dot m_g}{\dot m_{\text{well}}}$$

Units: $h$ in kJ/kg, $s$ in kJ/(kg·K), $\dot m$ in kg/s, power in kW. Well water $h_1$: Table A-7 at $(P_1, T_1)$, or $h_f(T_1)$ (class basis). At separator $P_2$: $h_3 = h_{g2}$, $s_3 = s_{g2}$, $h_6 = h_{f2}$. Here $e_m = 1 - \text{loss}$, $e_{me} = e_m e_g$. Dry steam: $\dot m_s = \dot m_g$. Double flash: $x_{\text{fl}} = (h_6 - h_{f,\text{fl}})/h_{fg,\text{fl}}$, $\dot m_{s2} = x_{\text{fl}},\dot m_b$.

**Vacuum conversion and condenser (states 4 to 5)**

$$P_{\text{abs}} = P_{\text{atm}} - P_{\text{vac}}, \qquad 1\ \text{mmHg} = \frac{101.325}{760}\ \text{kPa}, \qquad 1\ \text{inHg} = \frac{101.325}{29.92}\ \text{kPa}$$

$$Q_R = \dot m_s(h_4' - h_5), \qquad \dot m_w = \frac{Q_R}{c_{pw}(t_{w2} - t_{w1})}, \qquad \dot V_w = \frac{\dot m_w}{\rho_w}$$

Constants: $c_{pw} = 4.187\ \text{kJ/(kg}\cdot\text{K)}$, $\rho_w = 1000\ \text{kg/m}^3$. Direct-contact: $\dot m_w = \dot m_s(h_4' - h_5)/(h_5 - h_{w1})$.

**Binary plant (secondary fluid states 1 to 4)**

![[geothermal-05-binary-plant.webp|420]]
*Binary plant: brine heats the secondary organic fluid in a closed Rankine loop. Agulan L7.0, slide 18.*

$$Q_{\text{in}} = \dot m_{\text{geo}}(h_{w,\text{in}} - h_{w,\text{out}}) = \dot m_{\text{wf}}(h_1 - h_4)$$

$$W_T = \dot m_{\text{wf}}(h_1 - h_2), \qquad W_P = \dot m_{\text{wf}}(h_4 - h_3), \qquad W_{\text{net}} = W_T - W_P - W_{\text{fan}}, \qquad e_{\text{th}} = \frac{W_{\text{net}}}{Q_{\text{in}}}$$

## 3. Worked answers

**Problem 1. Single-flash output and efficiency (Lesson 7.0 Sample 1)** Given: $\dot m_g = 1{,}500{,}000\ \text{kg/h}$ ($17.5\ \text{MPa}$, $330\ ^\circ\text{C}$); $P_2 = 1.75\ \text{MPa}$; $P_4 = 635\ \text{mmHg vac}$ ($P_{\text{atm}} = 762\ \text{mmHg}$); $e_t = 0.75$; mech. loss $1.5\%$; $e_g = 0.97$.

Table A-7 ($17.5\ \text{MPa}$, $330\ ^\circ\text{C}$): $h_1 = 1515.74\ \text{kJ/kg}$ At $1.75\ \text{MPa}$: $h_{f2} = 878.32$, $h_{fg2} = 1916.96$, $h_3 = 2795.28\ \text{kJ/kg}$, $s_3 = 6.3878\ \text{kJ/(kg}\cdot\text{K)}$ $x_2 = (1515.74 - 878.32)/1916.96 = 0.33251$ $\dot m_g = (1{,}500{,}000\ \text{kg/h})/(3600\ \text{s/h}) = 416.667\ \text{kg/s}$ $\dot m_s = (0.33251)(416.667\ \text{kg/s}) = 138.547\ \text{kg/s}$ $P_4 = (762 - 635)(101.325/760) = 16.932\ \text{kPa}$ At $16.932\ \text{kPa}$: $h_{f4} = 235.78$, $h_{fg4} = 2366.64\ \text{kJ/kg}$, $s_{f4} = 0.7846$, $s_{fg4} = 7.1839\ \text{kJ/(kg}\cdot\text{K)}$ $x_4 = (6.3878 - 0.7846)/7.1839 = 0.77996$ $h_4 = 235.78 + (0.77996)(2366.64) = 2081.67\ \text{kJ/kg}$ $W_T' = (138.547\ \text{kg/s})(2795.28 - 2081.67\ \text{kJ/kg})(0.75) = 74{,}152\ \text{kW}$ $BP = (74{,}152\ \text{kW})(0.985) = 73{,}039\ \text{kW}$ $EP = (73{,}039\ \text{kW})(0.97) = \boxed{70{,}848\ \text{kW}}$ $e_{\text{th}}' = 74{,}152/[(416.667)(1515.74)] = \boxed{11.74\%}$ $e_{\text{overall}} = 70{,}848/[(416.667)(1515.74)] = \boxed{11.22\%}$ *(Class basis $h_1 = h_f@330\ ^\circ\text{C} = 1525.74\ \text{kJ/kg}$: $EP = 71{,}960\ \text{kW}$, $e_{\text{th}}' = 11.85\%$, $e_{\text{overall}} = 11.32\%$.)*

**Problem 2. Production wells (Lesson 7.0 Sample 2)** Given: $EP = 16{,}000\ \text{kW}$; $e_{me} = 0.80$; well $17.0\ \text{MPa}$, $280\ ^\circ\text{C}$; $P_2 = 1.4\ \text{MPa}$; $P_4 = 0.1\ \text{MPa}$; $\dot m_{\text{well}} = 195{,}000\ \text{kg/h}$.

Table A-7 ($17.0\ \text{MPa}$, $280\ ^\circ\text{C}$): $h_1 = 1232.19\ \text{kJ/kg}$ At $1.4\ \text{MPa}$: $h_{f2} = 830.13$, $h_{fg2} = 1958.76$, $h_3 = 2788.89\ \text{kJ/kg}$, $s_3 = 6.4675\ \text{kJ/(kg}\cdot\text{K)}$ $x_2 = (1232.19 - 830.13)/1958.76 = 0.20526$ At $0.1\ \text{MPa}$: $h_{f4} = 417.44$, $h_{fg4} = 2257.51\ \text{kJ/kg}$, $s_{f4} = 1.3026$, $s_{fg4} = 6.0562\ \text{kJ/(kg}\cdot\text{K)}$ $x_4 = (6.4675 - 1.3026)/6.0562 = 0.85283$ $h_4 = 417.44 + (0.85283)(2257.51) = 2342.71\ \text{kJ/kg}$ $W_T = (16{,}000\ \text{kW})/0.80 = 20{,}000\ \text{kW}$ $\dot m_s = (20{,}000\ \text{kW})/(2788.89 - 2342.71\ \text{kJ/kg}) = 44.825\ \text{kg/s}$ $\dot m_g = (44.825\ \text{kg/s})/0.20526 = 218.38\ \text{kg/s}$ $\dot m_{\text{well}} = (195{,}000\ \text{kg/h})/(3600\ \text{s/h}) = 54.167\ \text{kg/s}$ $n = (218.38\ \text{kg/s})/(54.167\ \text{kg/s}) = 4.03 \Rightarrow \boxed{5\ \text{wells}}$ *(class basis $h_1 = 1236.67\ \text{kJ/kg}$: $n = 3.99 \Rightarrow 4\ \text{wells}$)*

**Problem 3. Condenser cooling water (Lesson 7.0 Sample 4)** Given: $W_T' = 2000\ \text{kW}$; $h_3 = 2500\ \text{kJ/kg}$; $\dot m_s = 2.5\ \text{kg/s}$; $h_5 = 300\ \text{kJ/kg}$; $\Delta t_w = 10\ ^\circ\text{C}$.

$h_4' = 2500\ \text{kJ/kg} - (2000\ \text{kW})/(2.5\ \text{kg/s}) = 1700\ \text{kJ/kg}$ $Q_R = (2.5\ \text{kg/s})(1700 - 300\ \text{kJ/kg}) = 3500\ \text{kW}$ $\dot m_w = (3500\ \text{kW})/[(4.187\ \text{kJ/(kg}\cdot\text{K)})(10\ \text{K})] = 83.59\ \text{kg/s}$ $\dot V_w = (83.59\ \text{kg/s})/(1000\ \text{kg/m}^3) = \boxed{0.0836\ \text{m}^3/\text{s}\ (83.6\ \text{L/s})}$

**Problem 4. Binary plant with isobutane (Lesson 7.0 Sample 5)** Given: $\dot m_{\text{geo}} = 150\ \text{kg/s}$ ($150\ ^\circ\text{C}$ to $90\ ^\circ\text{C}$); isobutane $h_1 = 755.05$, $h_2 = 691.01$, $h_3 = 270.83$, $h_4 = 276.65\ \text{kJ/kg}$; $W_{\text{fan}} = 0.15,W_T$.

$Q_{\text{in}} = (150\ \text{kg/s})(632.25 - 376.97\ \text{kJ/kg}) = 38{,}292\ \text{kW}$ $\dot m_{\text{iso}} = (38{,}292\ \text{kW})/(755.05 - 276.65\ \text{kJ/kg}) = \boxed{80.04\ \text{kg/s}}$ $W_T = (80.04\ \text{kg/s})(755.05 - 691.01\ \text{kJ/kg}) = 5125.9\ \text{kW}$ $W_P = (80.04\ \text{kg/s})(276.65 - 270.83\ \text{kJ/kg}) = 465.8\ \text{kW}$ $W_{\text{fan}} = (0.15)(5125.9\ \text{kW}) = 768.9\ \text{kW}$ $W_{\text{net}} = 5125.9 - 465.8 - 768.9 = \boxed{3891.2\ \text{kW}\ (3.89\ \text{MW})}$ $e_{\text{th}} = (3891.2\ \text{kW})/(38{,}292\ \text{kW}) = \boxed{10.16\%}$

## 4. Traps

- **Constant $h$, not $s$:** Throttling keeps $h_1 = h_2$; never set $s_2 = s_1$.
- **Steam fraction $x_2$:** Multiplies well-water flow $\dot m_g$ (not $\dot m_s$); typically 5 to 35 % flashes.
- **Turbine inlet pressure:** Saturated vapor at separator pressure $P_2$, never well pressure $P_1$ or an intermediate wellhead pressure.
- **Compressed liquid vs. class basis:** Using $h_1 \approx h_f(T_1)$ instead of Table A-7 shifts $h_1$ by ~1 % and can flip well-count rounding (Problem 2: 3.99 vs. 4.03). Use $h_1 = h_f(T_1)$ on ME 414 tests unless compressed-liquid lookup is requested.
- **Vacuum readings:** Subtract from barometer first ($P_{\text{abs}} = P_{\text{atm}} - P_{\text{vac}}$) before entering steam tables.
- **Power chain:** Mechanical loss multiplies $W_T'$ by $(1 - \text{loss})$, then $e_g$ applies; divide $EP$ by $e_g$, $e_m$, and $e_t$ (or $e_{me}$) to recover $\dot m_s$.
- **Condenser exhaust:** Use actual $h_4'$, not isentropic $h_4$, when $e_t$ is given.
- **Efficiency denominator:** Always total well-water energy $\dot m_g h_1$ (including reinjected brine), giving 7 to 16 %.
- **Well count:** Round fractional wells up (some reviewer keys round to nearest integer).
- **Binary bookkeeping:** Keep brine $\dot m_{\text{geo}}$ separate from organic $\dot m_{\text{wf}}$; subtract both $W_P$ and $W_{\text{fan}}$ from $W_T$.

[^1]: Capote & Mandawe (p. 499) misstate magma as molten nickel-iron (Earth's core); p. 502 correctly calls it molten rock.

[^2]: Some slides call the binary secondary fluid feedwater; actual binary plants use a low-boiling organic fluid (isobutane or pentane).

[^3]: Agulan L7.0 slide 21 misprints Mak-Ban as 3309 MW; module capacity is 330 MW.
