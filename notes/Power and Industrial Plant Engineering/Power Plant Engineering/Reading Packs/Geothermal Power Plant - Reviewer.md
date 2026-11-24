---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Geothermal and Combined Cycle Power Plants"
lesson: "Lesson 7.0 Geothermal Power Plant"
drill: geothermal
board-subject: PIPE
tags:
  - ME414
  - geothermal
  - reviewer
semester: 4th Year - 1st Semester
---
# Geothermal Power Plant - Reviewer

> [!abstract] What this lesson asks for
> - Definitions and field terms, the 6 plant types and what sets each apart.
> - Components, advantages and disadvantages, the Philippine plants.
> - The single-flash calculation chain (well water to electric power and efficiency), number of wells, condenser cooling water, and the binary plant.

## 1. Definitions and numbers

- **Geothermal energy:** heat from the Earth's interior (*geo* earth, *thermal* heat).
- Found mostly in regions of **active volcanism**: hot springs, geysers, boiling mud pools, **fumaroles** (vents through which steam and volcanic gases escape).
- Useful reservoirs hold hot water and steam at **80 to 350 °C**; water and steam **hotter than 180 °C** run most power plants.
- Wells are drilled **1 to 2 miles** (1.6 to 3.2 km) deep.
- **Magma:** molten rock, up to about **1200 °C**.
- **Well-bore product:** whatever comes out of the well (steam, hot water, or both).

| Field | Well-bore product | Plant it suits |
|---|---|---|
| **Steam-dominated (vapor-dominated)** | All steam | Dry steam |
| **Liquid-dominated (hot-water)** | Practically all hot, pressurized water | Flash and binary |

**Four sources:** hydrothermal fluids (the only one tapped commercially); geopressurized brines (deeper than about 3 km, above-hydrostatic pressure, with dissolved methane); hot dry rock; magma.

**Energy chain:** heat (well) → mechanical (turbine) → electrical (generator).

**Working principle in 5 steps**

1. Hot water under high pressure rises through the **production well**.
2. At the surface the pressure drops and part of the water **flashes** to steam.
3. Steam spins the **turbine**, which drives the **generator**.
4. Exhaust steam is condensed; the water is cooled in a **cooling tower**.
5. Cooled water and separated brine go back through the **injection (reinjection) well**.

## 2. The six plant types

| # | Type | Field | What sets it apart |
|---|---|---|---|
| A | **Dry (superheated) steam** | Vapor-dominated | Steam goes **straight to the turbine**; only a **rock catcher**. Simplest and oldest. |
| B | **Single-flash (separated steam)** | Liquid-dominated | Throttle, then **separator**: steam to turbine, hot water reinjected. Commonest. |
| C | **Double-flash** | Liquid-dominated | A **flasher** on the separator's water outlet; its steam goes to the turbine's **low-pressure side** (about 15 to 25 % more power). |
| D | **Single-flash with pumped well** | Liquid-dominated | **Down-hole pump** for better steam recovery; keeps the water from flashing and scaling in the well (low reservoir pressure). |
| E | **Binary** | Liquid-dominated, moderate temperature (about 100 to 180 °C) | **Two working fluids**; a **heat exchanger is the boiler** of a secondary fluid (isobutane, pentane). Geothermal water never touches the turbine. |
| F | **Combined flash/binary** | Liquid-dominated | The heat of the **separated brine**, or of a **back-pressure turbine's exhaust**, boils a binary fluid. |

> [!tip] Telling them apart
> No separator: dry steam. Separator: flash. Separator plus flasher: double flash. Down-hole pump: pumped well. Heat exchanger as boiler: binary.

## 3. Components, pros and cons

**Five essential components:** well and separator; heat exchanger (vaporizer); turbine; condenser; generator. Geothermal steam carries non-condensable gases (CO₂, H₂S), so the condenser needs large gas-extraction equipment.

| Advantages | Disadvantages |
|---|---|
| More environmentally friendly than fossil fuels | **Location-specific** (the largest single disadvantage) |
| Renewable | Gases (CO₂, H₂S) released during drilling |
| Always available, unlike wind and solar | Risk of triggering small earthquakes |
| Reliable, predictable output: **base load** | Fluid must be reinjected and extraction managed |
| No fuel needed; much lower pollution | |

**Philippine plants (lesson values)**

| Plant | Location | MW |
|---|---|---|
| Tiwi | Albay | 330 |
| Makiling-Banahaw (Mak-Ban) | Los Baños, Laguna | 330 |
| Tongonan | Leyte | 112.5 |
| Palinpinon | Negros Oriental | 112.5 |
| Bacon-Manito (BacMan) | Sorsogon and Albay | 140 (Mallare deck only) |

## 4. The single-flash model

| State | Where | What it is |
|---|---|---|
| 1 | Production well | Hot water, flow $\dot m_g$; class method $h_1 = h_f$ at $T_1$ |
| 2 | After the throttle | Wet mixture at the flash pressure |
| 3 | Turbine inlet | **Saturated vapor at the separator pressure**, flow $\dot m_s$ |
| 4 | Turbine exhaust | Wet mixture at the condenser pressure |
| 5 | Condenser exit | Saturated liquid |
| 6 | Separator water outlet | Brine $\dot m_b$ to the injection well |

**Flash (1 to 2), $h$ constant**

$x_2 = (h_1 - h_{f2}) / h_{fg2}$

$\dot m_s = x_2\,\dot m_g$ and $\dot m_b = (1 - x_2)\,\dot m_g$

**Turbine (3 to 4)**

$x_4 = (s_3 - s_{f4}) / s_{fg4}$ and $h_4 = h_{f4} + x_4\,h_{fg4}$

$W_T' = \dot m_s (h_3 - h_4)\,e_t$ and $h_4' = h_3 - e_t (h_3 - h_4)$

**Power chain**

$BP = e_m\,W_T'$ (with $e_m = 1 - \text{mechanical loss}$) and $EP = e_g\,BP$

Given a "mechanical-electrical efficiency": $W_T' = EP / (e_m e_g)$

**Condenser**

$Q_R = \dot m_s (h_4' - h_5)$ and $\dot m_w = Q_R / [c_{pw}(t_{w2} - t_{w1})]$, $c_{pw} = 4.187$

**Efficiency (all the well water)**

$e_{th}' = W_T' / (\dot m_g h_1)$ and $e_{overall} = EP / (\dot m_g h_1)$

**Wells:** $n = \dot m_g / \dot m_{well}$, rounded **up**.

**Vacuum to absolute:** $P_{abs} = P_{atm} - P_{vac}$; $1$ mmHg $= 101.325/760 = 0.13332$ kPa.

## 5. The binary plant

Working fluid: 1 turbine inlet, 2 turbine exit, 3 condenser exit, 4 pump exit.

$Q_{in} = \dot m_{geo}(h_{w,in} - h_{w,out})$, water enthalpies $h_f$ at each temperature

$\dot m_{wf} = Q_{in} / (h_1 - h_4)$

$W_{net} = \dot m_{wf}[(h_1 - h_2) - (h_4 - h_3)] - W_{fan}$ and $e_{th} = W_{net} / Q_{in}$

## 6. Lesson answers to know

| Problem | Answer |
|---|---|
| 1. 1,500,000 kg/h, 330 °C, flashed to 1.75 MPa | $x_2 = 0.3377$, $\dot m_s = 140.71$ kg/s, $EP \approx 71.9$ MW, $e_{th}' = 11.84$ % |
| 2. 16 MW, 280 °C, 1.4 MPa, 195,000 kg/h per well | $\dot m_g = 216$ kg/s, **4 wells** |
| 3. 50 MW, 204 °C, 1.04 MPa, 0.034 MPa | $\dot m_g \approx 2433$ kg/s (class deck 2441) |
| 4. 2 MW, 2.5 kg/s, 10 °C rise | $\dot V_w = 0.0836$ m³/s |
| 5. Isobutane binary, 150 kg/s, 150 to 90 °C | 80.04 kg/s, 3891 kW, 10.16 % |

## 7. Traps

1. Throttling keeps **$h$** constant, not $s$.
2. $x_2$ is the steam fraction of the **well water**.
3. Turbine inlet is saturated vapor at the **separator** pressure, not the well pressure.
4. Convert **vacuum to absolute** before using the tables.
5. Condenser heat uses the **actual** exhaust $h_4'$ when a turbine efficiency is given.
6. Efficiency is over **all** the well water, $\dot m_g h_1$.
7. **Round wells up.**
8. A given binary pump-exit enthalpy already includes the pump efficiency.
9. Geothermal plants are **base-load** plants.
