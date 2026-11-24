---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Geothermal and Combined Cycle Power Plants"
lesson: "Lesson 8.0 Combined Cycle Power Plant"
drill: combined-cycle
board-subject: PIPE
tags:
  - ME414
  - combined-cycle
  - reviewer
semester: 4th Year - 1st Semester
---
# Combined Cycle Power Plant - Reviewer

> [!abstract] What this lesson asks for
> - The idea of a combined cycle, topping and bottoming, the 6 plant types.
> - Cogeneration, PFBC and IGCC, the binary vapor (mercury-steam) cycle, advantages, plant comparisons and selection.
> - The GT-ST calculation (each cycle per kg of its own fluid, linked at the HRSG), the mercury-steam cycle, cycles in series, and the utilization factor.

## 1. The idea

- **Combined cycle:** heat engines working in tandem off the same heat source; **the exhaust of one engine is the heat source of the next**.
- Goal: use the heat at every temperature level it becomes available and reject as little as possible.
- **Why:** steam temperature is limited to about **600 °C**, while the furnace is about **1300 °C**; a high-temperature topping unit works across that gap first.

| Term | Meaning | Usual example |
|---|---|---|
| **Topping cycle** | Receives heat at the highest temperature; its rejected heat feeds the next cycle | Gas turbine (Brayton), mercury, MHD |
| **Bottoming cycle** | Takes the topping cycle's rejected heat; rejects to the surroundings | Steam (Rankine) |

## 2. The six types

| # | Type | Topping unit | Numbers |
|---|---|---|---|
| 1 | **Thermionic-steam** | Heated **emitter** releases electrons across a **vacuum gap** to a cooled **collector**; current returns through the load | MHD exhaust about 1900 °C can heat it; tungsten or rhenium emitters |
| 2 | **Thermoelectric-steam** | **P and N semiconductor** thermocouple; **Seebeck effect** | Can sit in nuclear fuel elements, or use GT and diesel waste heat |
| 3 | **MHD-steam** | Ionized gas through a magnetic field, open or closed cycle | Gas in about **3000 °C**; MHD exhaust about **2000 °C** raises steam |
| 4 | **Nuclear-steam** | Closed **helium** gas turbine heated by a **high-temperature gas-cooled reactor (HTGR)** | Both cycles closed |
| 5 | **Gas turbine-steam turbine (GT-ST)** | GT exhaust raises steam in the **HRSG**; **two generators** | About **45 %** |
| 6 | **MHD-gas turbine** | Heat rejected by the MHD plant heats the GT air | About **70 to 72 %** |

MHD and thermionic generators produce **DC** (need inverters) and have no moving parts.

## 3. Cogeneration, coal and the binary vapor cycle

**Cogeneration:** electricity **and** useful heat from the same fuel. Lesson split: **33 %** electricity, **53 %** useful heat, **14 %** waste. Steam is raised in the HRSG; used for process heating, absorption cooling and space heating.

| Cogeneration | Order | Note |
|---|---|---|
| **Topping** | Electricity first, then rejected heat to the process | **Most used** (process steam is needed at low temperature) |
| **Bottoming** | Process heat first, then power from rejected heat | Heat energy produced first |

**Coal cannot fire a gas turbine directly** (the ash erodes the blades):

| Plant | How |
|---|---|
| **PFBC** (pressurized fluidized-bed combustor) | GT compressor supplies high-pressure air to a fluidized-bed boiler; gas **cleaned in cyclones** drives the GT; steam from **tube bundles in the bed** drives the ST; limestone captures sulfur |
| **IGCC** (integrated gasification combined cycle) | Coal, petroleum residue or biomass **gasified into syngas**; cleaned of sulfur, mercury, particulates (CO₂ can be captured); fires the GT; exhaust raises more steam |

**Binary vapor cycle (mercury-steam):** mercury expands in its turbine, then condenses in a heat exchanger that **boils the water** of the steam cycle; the steam is superheated by flue gas. Mercury boils at 515 °C under only 10 bar; its condenser at about 280 °C boils the water.

## 4. Advantages, comparisons, selection

**Eight advantages:** low environmental effect; small water need; low investment cost; higher efficiency than an open-cycle GT; less smoke than a steam plant; simple operation; great operating flexibility; high power-to-fuel ratio.

| Steam plant | Hydro plant |
|---|---|
| Lower initial cost | Higher initial cost |
| Near the load centre, lower transmission loss | Far from load, higher transmission loss |
| Shorter construction, shorter life | Long construction, longer life |
| Higher generation cost, more pollution | Lower generation cost, no air pollution |
| Not for peak load | **Suits peak load** |

| Steam plant | Nuclear plant |
|---|---|
| Needs coal and water nearby | No such constraint |
| Large fuel storage and space | Little fuel storage, less space |
| Lower maintenance, higher operating cost | Higher maintenance, lower operating cost |
| No radioactive waste | Radioactive waste |
| Efficiency 20 to 30 % (lesson) | 30 to 32 % (lesson) |

| Diesel plant | Gas turbine plant |
|---|---|
| Efficiency 25 to 35 % | 20 to 42 % |
| Needs a particular fuel | Fuels of different quality |
| No special metals, lower cost | Special metals, higher cost |
| Limited capacity, no continuous overload | Larger capacity, can take overload |
| Higher lubrication cost, shorter life | Lower lubrication cost, longer life |

**Selection of a plant (15 factors):** load; fuel and water; fuel storage; transport; land; environment; efficiency; capacity; distance from the load centre; plant life; time available for production; fuel cost; nature of losses; labor; noise and vibration.

## 5. The method

1. Work **each cycle per kg of its own fluid**.
2. **Link the cycles at the heat exchanger:** heat given by one fluid = heat taken by the other. This fixes the **ratio** of the flows.
3. **Scale** with whatever is given (net power, a flow, a heat input).
4. **Combined efficiency** = total net power / heat supplied **from outside only**.

**Gas side (air table)**

$P_{r2} = r_p P_{r1}$ and $h_2 = h_1 + (h_{2s} - h_1)/e_C$

$P_{r4} = P_{r3}/r_p$ and $h_4 = h_3 - e_T(h_3 - h_{4s})$

$w_{net,gas} = (h_3 - h_4) - (h_2 - h_1)$

**Gas side (cold-air standard, only if $c_p$ and $k$ are given)**

$T_{2s} = T_1 r_p^{(k-1)/k}$, $T_{4s} = T_3 / r_p^{(k-1)/k}$, $w = c_p \Delta T$

**Steam side**

$x_{Bs} = (s_A - s_f)/s_{fg}$, $w_{ST} = e_{ST}(h_A - h_{Bs})$

$w_P = v_f(P_D - P_C)/e_P$, $h_D = h_C + w_P$

**HRSG link and totals**

$\dot m_s / \dot m_a = (h_4 - h_5)/(h_A - h_D)$

$W_{net} = \dot m_a w_{net,gas} + \dot m_s w_{net,steam}$ and $e_{cc} = W_{net} / [\dot m_a (h_3 - h_2)]$

**Mercury-steam:** $m = h_{fg,steam} / (h_b - h_c)$ kg Hg per kg water; $q_{in} = m(h_a - h_d) + q_{econ} + q_{SH}$

**Two cycles in series:** $e_{cc} = e_1 + e_2 - e_1 e_2$; with HRSG recovery $e_{HR}$: $e_{cc} = e_1 + e_2 e_{HR}(1 - e_1)$

**Utilization factor:** $\varepsilon_u = (W_{net} + Q_p)/Q_{in}$ (not a thermal efficiency)

## 6. Lesson answers to know

| Problem | Answer |
|---|---|
| 1. GT-ST, 45 MW, $r_p = 12$, 1400 K; steam 8 MPa, 400 °C, 8 kPa | $\dot m_a = 100.85$, $\dot m_s = 15.59$ kg/s; $W_{GT} = 29.02$, $W_{ST} = 15.98$ MW; $e_{cc} = 52.8$ % |
| 2. Mercury 10 bar / 0.2 bar; steam 40 bar, 400 °C, 40 °C | $m = 7.41$ kg Hg/kg water; $e_{cc} = 48.0$ % |
| 3. Steam + R-12 cogeneration, 5 kg/s | $Q_{SG} = 14{,}847$ kW; $W_{net} = 4.04$ MW; $Q_p = 5799$ kW; $\varepsilon_u = 66.2$ % |

## 7. Traps

1. The HRSG balance gives the **ratio** of the flows, not either flow alone.
2. Heat supplied is **only from outside**; heat passed between cycles is not added again.
3. Mercury-steam: mercury gives only the **latent heat**; economizer and superheater heat count in $q_{in}$.
4. Compressor efficiency **divides** the ideal work; turbine efficiency **multiplies** it.
5. $P_r$ goes **up** by $r_p$ in the compressor and **down** by $r_p$ in the turbine.
6. Use the air table unless $c_p$ and $k$ are given.
7. The steam table has **no 8 kPa row**: interpolate between 7.5 and 10 kPa.
8. With a mercury turbine efficiency, use the **actual** $h_b$ in $m$.
9. GT-ST plant: **two generators**; lesson efficiency about 45 %.
