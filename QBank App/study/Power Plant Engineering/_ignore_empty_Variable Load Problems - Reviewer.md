---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Plant load, capacity & economics"
drill: ppe-variable-load-alco
board-subject: PIPE
tags:
  - power-plant-engineering
  - plant-load-capacity-and-economics
  - reviewer
---

# Variable Load Problems - Reviewer

> [!abstract] What this lesson asks for
> - Read daily, monthly, yearly, and load duration curves for peak load, energy, average load, and load factor.
> - Compute the eight load and plant factors, reserve over peak, and operating hours from factor identities.
> - Step maximum demand upstream from connected loads and recover connected loads downstream with demand and diversity factors.
> - Classify base-load vs. peak-load plants, reserve and power terms, unit selection rules, and interconnected grid benefits.
> - Compute generation cost per kWh, two-part tariff bills, and straight-line or sinking-fund depreciation.

Full treatment, derivations and every worked step: [[Variable Load Problems]].

## 1. Terms

- **Variable load:** Continuous change in station demand because bulk electricity cannot be stored on the busbar. Penalties: extra regulating gear (fuel, air, water controls) and higher cost per kWh (multiple smaller units keep running units near full-load efficiency, but cost more per kW and take more floor area).
- **Load curves:** Power (kW or MW) vs. time. **Daily** (24 h) gives peak load, energy (area), average load (area / 24), and operating schedule; **monthly** fixes energy rates; **yearly** gives annual load factor.
- **Load duration curve:** Hourly loads re-sorted in descending order, showing hours each load was equalled or exceeded, enclosing the same energy area as the chronological curve.

![[9.7-02-load-curve-and-load-duration-curve.webp|420]]
*Chronological daily load curve (left) and load duration curve (right) enclosing the same energy. Agulan L3.0, slide 11.*

- **Core power levels:** **Connected load (CL)** is the sum of continuous ratings of connected equipment; **maximum demand (MD)** is peak load in a period; **average load** is energy divided by period hours.
- **Load classes:** **Domestic** (10 to 12 % LF, evening peak), **commercial** (longer hours, seasonal HVAC), **industrial** (small $\le 25\ \text{kW}$, medium $25$ to $100\ \text{kW}$, large $> 500\ \text{kW}$; weather-independent), **municipal** (night street lighting, off-peak pumping raising LF), **irrigation** (~12 h nightly), **traction** (morning/evening peaks).
- **Base load vs. peak load:** Base load is steady 24-hour demand; peak load sits above it for short hours. Interconnecting both plant types minimizes total cost.[^1]

| Property | Base-load plants | Peak-load plants |
| :---- | :---- | :---- |
| Examples | Steam, nuclear, geothermal, hydro, run-of-river | Diesel, gas turbine, storage hydro, pumped storage |
| Capital / Fuel cost | High / Low | Low / High |
| Start time / LF | Hours / High | Minutes / Low |

![[9.7-05-hydro-steam-load-division.webp|420]]
*Hydro-steam load division: hydro carries base load on high-flow days and peak load on low-flow days. Agulan L3.0, slide 26.*

- **Power and reserve terms:** **Firm power** is always available; **prime power** is maximum power constantly available; **dump power** is surplus hydro. **Cold reserve** is available, off; **hot reserve** is running, disconnected; **spinning reserve** is running, synchronized, and connected to the bus.[^2] **Reserve equipment** exceeds peak load (standby when idle); **system reserve** includes conductors; **spare equipment** is for repair. **Run-of-river** hydro lacks storage; **auxiliary power** runs station auxiliaries (often via a **house turbine**).
- **Unit selection and interconnected grid:** Install 15 to 20 % above MD for growth plus a spare unit; pick mixed sizes fitting curve plateaus without too many small units. An **interconnected grid** ties stations in parallel to exchange peaks, use older units on peaks, run efficient plants at high LF, raise diversity factor, cut reserve, and raise reliability.
- **Costs and tariffs:** **Fixed costs** (interest, depreciation, taxes, insurance) scale with installed kW; **semi-fixed** covers permanent staff; **running costs** (fuel, water, lube oil, variable O&M) scale with kWh. **Tariffs:** simple flat, flat by class, block rate, **two-part** (demand charge per kW of MD + energy charge per kWh), three-part (adds fixed customer charge), and power factor tariff.

>
> [!tip] Quick fact
> 

> - Higher load factor and higher diversity factor both lower generation cost per kWh.
> - Prime movers and alternators reach peak efficiency near full rated load.

## 2. Formulas

![[9.7-09-load-curve-capacity-peak-average.webp|420]]
*Daily load curve showing plant capacity, peak load, average load, shaded energy area, and reserve over peak. Capote & Mandawe, p. 607.*

### Load and plant factors

| Quantity | Formula | Bounds / Units |
| :---- | :---- | :---- |
| Demand factor (DF) | $\dfrac{\text{MD}}{\text{CL}}$ | $\le 1$ |
| Average load | $\dfrac{E}{t}$ | kW or MW |
| Load factor (LF) | $\dfrac{\text{Average load}}{\text{MD}} = \dfrac{E}{\text{MD} \times t}$ | $\le 1$[^3] |
| Diversity factor (DivF) | $\dfrac{\sum \text{individual MDs}}{\text{Maximum simultaneous demand}}$ | $\ge 1$[^4] |
| Capacity (plant) factor (CF) | $\dfrac{E}{C \times t} = \dfrac{\text{Average load}}{C}$ | $\le 1$ |
| Use (output) factor | $\dfrac{E}{C \times t_{\text{op}}}$ | $\text{CF} \le \text{Use} \le 1$ |
| Utilization factor (UF) | $\dfrac{\text{MD}}{C}$ | $\le 1$ |
| Operation factor (OF) | $\dfrac{t_{\text{op}}}{t}$ | $\le 1$ |
| Reserve over peak | $C - \text{MD}$ | kW or MW |

Symbols: $E$ energy (kWh or MWh), $C$ capacity (kW or MW), $t$ period hours ($24$ day, $720$ 30-day month, $8760$ normal year, $8784$ leap year), $t_{\text{op}}$ operating hours.

$$E = (\text{Average load})(t) = (\text{LF})(\text{MD})(t), \qquad \text{CF} = \text{LF} \times \text{UF}, \qquad t_{\text{op}} = 8760,\frac{\text{CF}}{\text{Use factor}}$$

### Distribution system build-up

![[9.7-03-transformer-feeding-consumers.webp|420]]
*Distribution transformer on a feeder supplying consumers a, b, and c. Agulan L3.0, slide 21.*

$$\text{MD}*{\text{consumer}} = (\text{DF})(\text{CL}), \qquad \text{MD}*{\text{group}} = \frac{\sum \text{MD}_{\text{members}}}{\text{DivF}}$$

Upstream: multiply by DF, divide by DivF. Downstream: multiply by DivF, divide by DF. Typical DivF falls upstream: 3 to 4 (residential), 1.5 (commercial/power), 1.3 (transformers), 1.2 (feeders), 1.1 (substations).

### Generation cost and depreciation

![[9.7-08-cost-per-kwh-vs-load-factor.webp|420]]
*Generation cost per kWh against annual load factor: fixed charges per kWh fall toward running cost as LF rises. Worked Example 11.*

$$\text{Cost per kWh} = \frac{\text{Annual fixed charges}}{(\text{LF})(\text{MD})(8760)} + \text{Running cost per kWh}$$

- Fuel cost/kWh $= (\text{Heat rate, kJ/kWh})(\text{Fuel price, PHP/kJ})$.
- Straight line ($P$ first cost, $S$ salvage, $n$ life, $m$ age, $i$ interest): $D = (P - S)/n$, $\text{BV}_m = P - mD$.
- Sinking fund: $q = \dfrac{(P - S),i}{(1 + i)^n - 1}$, $\text{BV}_m = P - q,\dfrac{(1 + i)^m - 1}{i}$. Declining balance: $\text{BV}_m = P(1 - r)^m$.

## 3. Worked answers

**1. Peak load and reserve over peak (ALCO #1).** $C = 50\ \text{MW}$, avg $= 31{,}500\ \text{kW} = 31.5\ \text{MW}$, $\text{LF} = 0.70$. $\text{MD} = 31.5\ \text{MW}/0.70 = \boxed{45\ \text{MW}}$ $\text{Reserve} = 50\ \text{MW} - 45\ \text{MW} = \boxed{5\ \text{MW}}$

**2. Operating hours (ALCO #4).** $\text{Use} = 0.50$, $\text{CF} = 0.44$. $t_{\text{op}} = (8760\ \text{h})(0.44/0.50) = \boxed{7708.8\ \text{h}}$ ($\approx 7709\ \text{h}$, $321.2\ \text{days}$)

**3. Factor chain (ALCO Day 5; SP 9).** (a) $C = 30{,}000\ \text{kW}$, $\text{UF} = 0.83$, $\text{CF} = 0.56$: $\text{LF} = 0.56/0.83 = \boxed{67.47\ \%}$ (b) $\text{MD} = 15{,}000\ \text{kW}$, $\text{LF} = 0.50$, $\text{CF} = 0.40$: $\text{Avg} = (0.50)(15{,}000\ \text{kW}) = 7500\ \text{kW}$ $C = 7500\ \text{kW}/0.40 = 18{,}750\ \text{kW}$ $\text{Reserve} = 18{,}750\ \text{kW} - 15{,}000\ \text{kW} = \boxed{3750\ \text{kW}}$

**4. Annual LF with outage (SP 3).** $100\ \text{MW}$ for $2\ \text{h}$, $50\ \text{MW}$ for $6\ \text{h}$ daily; $45$ outage days/yr. $E_{\text{day}} = (100\ \text{MW})(2\ \text{h}) + (50\ \text{MW})(6\ \text{h}) = 500\ \text{MWh/day}$ $E_{\text{yr}} = (500\ \text{MWh/day})(365 - 45\ \text{days}) = 160{,}000\ \text{MWh}$ $\text{LF} = 160{,}000\ \text{MWh}/[(100\ \text{MW})(8760\ \text{h})] = \boxed{18.26\ \%}$

**5. Daily stepped load cycle (SP 6).** 0 to 6 h: 40 MW; 6 to 10: 50; 10 to 12: 60; 12 to 16: 50; 16 to 20: 70; 20 to 24: 40. $\text{MD} = \boxed{70\ \text{MW}}$ $E = [40(6)+50(4)+60(2)+50(4)+70(4)+40(4)]\ \text{MWh} = \boxed{1200\ \text{MWh}}$ $\text{Avg} = 1200\ \text{MWh}/24\ \text{h} = \boxed{50\ \text{MW}}$ $\text{LF} = 50\ \text{MW}/70\ \text{MW} = \boxed{71.4\ \%}$

**6. Distribution demand and connected loads (SP 7).** Group MDs, DivF, DF: Domestic (1500 kW, 1.2, 0.8), Commercial (2000 kW, 1.1, 0.9), Industrial (10,000 kW, 1.25, 1.0); system DivF $= 1.35$. $\text{MD}*{\text{sys}} = (1500 + 2000 + 10{,}000\ \text{kW})/1.35 = \boxed{10{,}000\ \text{kW}}$ $\text{CL}*{\text{dom}} = (1500\ \text{kW})(1.2)/0.8 = \boxed{2250\ \text{kW}}$ $\text{CL}*{\text{com}} = (2000\ \text{kW})(1.1)/0.9 = \boxed{2444\ \text{kW}}$ $\text{CL}*{\text{ind}} = (10{,}000\ \text{kW})(1.25)/1.0 = \boxed{12{,}500\ \text{kW}}$

**7. Generation cost per kWh vs. LF (WE 11).** $C = 50\ \text{MW}$, $\text{MD} = 45\ \text{MW}$, capital $\text{PHP}\ 3.0\times 10^9$, fixed $12\ \%$, running $\text{PHP}\ 3.50/\text{kWh}$. $F = (0.12)(3.0\times 10^9\ \text{PHP}) = 360\times 10^6\ \text{PHP/yr}$ At 40 % LF: $E = (0.40)(45{,}000\ \text{kW})(8760\ \text{h}) = 157.68\times 10^6\ \text{kWh}$ $\text{Cost}*{40} = (360/157.68) + 3.50 = \boxed{\text{PHP}\ 5.78/\text{kWh}}$ At 70 % LF: $E = (0.70)(45{,}000\ \text{kW})(8760\ \text{h}) = 275.94\times 10^6\ \text{kWh}$ $\text{Cost}*{70} = (360/275.94) + 3.50 = \boxed{\text{PHP}\ 4.80/\text{kWh}}$

## 4. Traps

- **Factor bounds:** $\text{DF} \le 1$, $\text{LF} \le 1$, $\text{CF} \le \text{LF}$, $\text{Use} \ge \text{CF}$, $\text{DivF} \ge 1$. A diversity factor below 1 or operating hours above 8760 means an inverted ratio.
- **kW vs. MW mix:** Match units before dividing or subtracting (kWh with kW, MWh with MW) to avoid a $1000\times$ error.
- **8760 h includes outages:** Annual LF and CF always use $8760\ \text{h}$ ($8784\ \text{h}$ leap year), even with shutdowns; only use factor divides by $t_{\text{op}}$.
- **Capacity vs. MD:** CF divides by $C$; LF divides by MD. Given $C$, average load, and LF, solve $\text{MD} = \text{Avg}/\text{LF}$ first; $C$ enters only for reserve ($C - \text{MD}$).
- **Annual energy uses MD:** Cost-per-kWh problems use $E = (\text{LF})(\text{MD})(8760)$, not $(\text{LF})(C)(8760)$.
- **Upstream vs. downstream diversity:** Upstream multiplies by DF and divides by DivF; downstream reverses both. Do not divide again if a table already lists group MDs.
- **Reserve types:** Cold is off; hot is running, disconnected; spinning is running, synchronized, and connected to the bus.
- **Stepped vs. linear curves:** Use rectangles $P,\Delta t$ for steps and trapezoids $\tfrac{1}{2}(P_1+P_2),\Delta t$ for linear ramps; check that intervals sum to 24 h.

[^1]: Handout p. 5 lists wind and solar under base load and writes "run-off river." Wind and solar are variable renewable energy (VRE); the correct term is run-of-river.

[^2]: Slide 16 and handout p. 3 append the system reserve definition to spinning reserve. Spinning reserve covers only synchronized capacity connected to the bus.

[^3]: Slides state $\text{LF} < 1$ and $\text{DivF} > 1$. Exact bounds are $\text{LF} \le 1$ (constant load) and $\text{DivF} \ge 1$ (coincident peaks).

[^4]: Slides state $\text{LF} < 1$ and $\text{DivF} > 1$. Exact bounds are $\text{LF} \le 1$ (constant load) and $\text{DivF} \ge 1$ (coincident peaks).
