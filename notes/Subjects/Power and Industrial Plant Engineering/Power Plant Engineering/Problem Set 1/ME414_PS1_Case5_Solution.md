# ME 414 Power Plant Engineering — Problem Set 1
## Case 5: Closed Feedwater Heaters, Cascaded Backward

### Given

- Main steam: 15 MPa, 600°C
- Extraction locations reused from Case 4: 4 MPa (pre-reheat) and 0.5 MPa (post-reheat)
- Condenser pressure: 10 kPa
- Closed FWH, TTD = 0°C: feedwater leaves each heater at the saturation temperature of the extracted steam
- Drains cascade backward: the 4 MPa heater's drain is throttled to the 0.5 MPa heater; the 0.5 MPa heater's combined drain is throttled to the condenser
- Only one main feedwater pump is used

### What changes from an open FWH

A closed heater is a heat exchanger, not a mixing chamber — the extracted steam (shell side) and the feedwater (tube side) never combine. Three consequences follow directly:

1. **No intermediate mixing pressure.** Since the streams never mix, the feedwater doesn't need to be at the extraction pressure at any point — it only needs to be above it, so it can be pumped once, straight from the condenser to the boiler pressure, before it enters either heater. That's why only one pump appears in this design.
2. **Feedwater state is fixed by temperature, not by a saturation table lookup at the shell pressure.** TTD = 0 means the feedwater leaves each heater at T = T_sat(shell pressure), but the feedwater itself is a compressed liquid at 15 MPa, not a saturated liquid at the shell pressure. Its enthalpy is estimated with the standard compressed-liquid approximation, h(T, P) ≈ h_f(T) + v_f(T)[P − P_sat(T)], evaluating h_f and v_f at the shell-side saturation temperature and applying the pressure correction up to 15 MPa. This is the same idea used for pump work in the earlier cases, just applied across a heat exchanger instead of a pump.
3. **The drains carry their own pressure history.** Each closed heater's shell side discharges a drain fixed (by the same TTD = 0 idealization) at saturated-liquid enthalpy for *that heater's* pressure. When a drain is throttled down to a lower pressure, the process is isenthalpic (no work, no heat, negligible velocity change), so its specific enthalpy doesn't change — only its temperature and quality do. A drain thrown into a lower-pressure environment at an enthalpy above that environment's h_f will partially flash to vapor, and that flash vapor contributes real heat to whatever it's mixed with next.

### Assumptions

- All turbines and pumps isentropic; no pressure drop in piping, boiler, or heat exchangers (given).
- Feedwater pump work: w_p = v_f(P_exit − P_inlet), v evaluated at the pump inlet (standard incompressible-liquid pump relation).
- Throttling valves: isenthalpic (h_in = h_out).
- Each closed heater's drain leaves as saturated liquid at that heater's own shell pressure (the natural counterpart of TTD = 0 on the shell side — the shell-side stream is understood to fully condense before draining).
- Main steam, reheat, and condenser-side turbine states are unchanged from Case 4, so states 1–5 carry over directly.

### Cycle configuration

Main steam expands to state 2 (4 MPa); a fraction m₁ is extracted there and routed to the shell side of the high-pressure closed heater. The rest is reheated to state 3 and expands to state 4 (0.5 MPa), where a fraction m₂ is extracted to the shell side of the low-pressure closed heater. The remainder, (1 − m₁ − m₂), continues to state 5 and enters the condenser. On the feedwater side, the full 1 kg is pumped once, from condenser pressure directly to 15 MPa (state 7), then flows through the low-pressure heater's tube side (exiting at state 8, T = T_sat at 0.5 MPa) and then the high-pressure heater's tube side (exiting at state 9, T = T_sat at 4 MPa) before entering the boiler. On the drain side, the high-pressure heater's drain (state 10, saturated liquid at 4 MPa) is throttled down to 0.5 MPa (state 11) and dumped into the low-pressure heater's shell, where it joins m₂'s condensate; the combined drain (state 12, saturated liquid at 0.5 MPa) is throttled down to condenser pressure (state 13) and dumped into the condenser alongside the turbine exhaust. Every kilogram of flow therefore passes through the condenser in this design, unlike the open-heater cases.

### a. State properties

| State | Location | P (MPa) | T (°C) | h (kJ/kg) | s (kJ/kg·K) | Phase |
|---|---|---|---|---|---|---|
| 1 | Main steam / HP turbine inlet | 15 | 600 | 3582.30 | 6.6776 | superheated |
| 2 | HP turbine exit / extraction 1 | 4 | 374.8 | 3153.20 | 6.6776 | superheated |
| 3 | Reheater exit / IP-LP turbine inlet | 4 | 600 | 3674.40 | 7.3688 | superheated |
| 4 | Extraction 2 | 0.5 | 275.6 | 3014.06 | 7.3688 | superheated |
| 5 | Turbine exhaust (into condenser) | 0.01 | 45.81 (sat) | 2335.36 | 7.3688 | wet, x = 0.8958 |
| 6 | Condenser exit | 0.01 | 45.81 (sat) | 191.83 | 0.6493 | saturated liquid |
| 7 | Main feedwater pump exit | 15 | ≈45.8 | 206.97 | 0.6493 | compressed liquid |
| 8 | Feedwater exit, LP closed heater (tube) | 15 | 151.8 | 656.08 | 1.8607 | compressed liquid |
| 9 | Feedwater exit, HP closed heater (tube) / boiler inlet | 15 | 250.40 | 1101.08 | 2.7964 | compressed liquid |
| 10 | HP heater drain (shell outlet) | 4 | 250.40 (sat) | 1087.31 | 2.7964 | saturated liquid |
| 11 | State 10 after throttling, into LP heater shell | 0.5 | 151.8 (sat) | 1087.31 | 2.9128 | wet, x = 0.2121 |
| 12 | LP heater combined drain (shell outlet) | 0.5 | 151.8 (sat) | 640.23 | 1.8607 | saturated liquid |
| 13 | State 12 after throttling, into condenser | 0.01 | 45.81 (sat) | 640.23 | 2.0550 | wet, x = 0.1874 |

**How the entropy column was filled in**, since it plays no role in the mass/energy balances above but the problem statement asks for it at every state: states 1–5 are the same isentropic turbine expansion as Case 4. From state 6 on:
- **State 7** (isentropic pump): s₇ = s₆ = 0.6493 exactly.
- **States 8, 9** (closed-heater tube exits, compressed liquid): s ≈ s_f(T), the same weak-pressure-dependence approximation used for enthalpy — s₈ ≈ s_f(151.8°C) = 1.8607, s₉ ≈ s_f(250.40°C) = 2.7964.
- **States 10, 12** (drains, saturated liquid): s = s_f at that pressure directly — 2.7964 at 4 MPa, 1.8607 at 0.5 MPa.
- **States 11, 13** (throttled drains): throttling is irreversible, so unlike enthalpy, entropy is *not* conserved here — it's recovered from the quality already found: s₁₁ = s_f + x₁₁·s_fg @0.5MPa = 1.8607 + 0.2121(6.821 − 1.8607) = **2.9128 kJ/kg·K**; s₁₃ = s_f + x₁₃·s_fg @10kPa = 0.6493 + 0.1874(8.1502 − 0.6493) = **2.0550 kJ/kg·K**. Both throttled states end up with higher entropy than before the valve — exactly what you'd expect from an irreversible, constant-enthalpy pressure drop.

### State-property derivations

**States 1–6 — carried over from Case 4** (identical main steam, reheat, extraction, and condenser conditions).

**State 7 — main feedwater pump, 10 kPa → 15 MPa (full 1 kg, the only pump in this design)**
w_p = v_f6(P₇ − P₆) = (1.0102×10⁻³)(15000 − 10) = 15.14 kJ/kg
h₇ = 191.83 + 15.14 = **206.97 kJ/kg**

**State 8 — feedwater leaving the LP closed heater, TTD = 0 at 0.5 MPa**
T₈ = T_sat@0.5MPa = 151.8°C. Compressed-liquid approximation at 15 MPa:
h₈ = h_f(151.8°C) + v_f(151.8°C)(15000 − 500) = 640.23 + (1.093×10⁻³)(14500) = 640.23 + 15.85 = **656.08 kJ/kg**

**State 9 — feedwater leaving the HP closed heater, TTD = 0 at 4 MPa**
T₉ = T_sat@4MPa = 250.40°C. Compressed-liquid approximation at 15 MPa:
h₉ = h_f(250.40°C) + v_f(250.40°C)(15000 − 4000) = 1087.31 + (1.2522×10⁻³)(11000) = 1087.31 + 13.77 = **1101.08 kJ/kg**
(This is numerically identical to Case 1's boiler feed pump exit — same formula, same start and end pressure and temperature, just reached by heat exchange here instead of by an isentropic pump.)

**State 10 — HP heater drain, saturated liquid at 4 MPa**
h₁₀ = h_f@4MPa = **1087.31 kJ/kg** (same as Case 1)

**State 11 — state 10 throttled to 0.5 MPa**
Isenthalpic: h₁₁ = h₁₀ = **1087.31 kJ/kg**. Since h_f@0.5MPa = 640.23 and h_g@0.5MPa = 2748.1, this places state 11 in the two-phase region:
x₁₁ = (1087.31 − 640.23)/(2748.1 − 640.23) = 447.08/2107.87 = **0.2121**
About 21% of this drain flashes to vapor on the way down — that flash vapor is real heat input to the LP heater, on top of m₂'s extraction steam.

**State 12 — LP heater combined drain, saturated liquid at 0.5 MPa**
h₁₂ = h_f@0.5MPa = **640.23 kJ/kg** (same value used in Case 3/4)

**State 13 — state 12 throttled to 10 kPa**
Isenthalpic: h₁₃ = h₁₂ = **640.23 kJ/kg**. Since h_f@10kPa = 191.83 and h_g@10kPa = 2584.7:
x₁₃ = (640.23 − 191.83)/(2584.7 − 191.83) = 448.40/2392.87 = **0.1874**

### b. Mass extraction fractions

**High-pressure heater (4 MPa):** an energy balance across the whole exchanger (shell in/out plus tube in/out; nothing crosses the boundary except heat between the two sides, which cancels in the overall balance):

m₁h₂ + h₈ = m₁h₁₀ + h₉
m₁(h₂ − h₁₀) = h₉ − h₈
m₁ = (h₉ − h₈)/(h₂ − h₁₀) = (1101.08 − 656.08)/(3153.20 − 1087.31) = 445.00/2065.89

**m₁ = 0.2154 kg per kg of main steam**

**Low-pressure heater (0.5 MPa):** shell side now receives two inputs — the m₂ extraction and the throttled HP drain (m₁ kg at h₁₁) — and discharges the combined drain at h₁₂:

m₂h₄ + m₁h₁₁ + h₇ = (m₁ + m₂)h₁₂ + h₈
m₂(h₄ − h₁₂) = (h₈ − h₇) + m₁(h₁₂ − h₁₁)
m₂ = [(h₈ − h₇) + m₁(h₁₂ − h₁₁)]/(h₄ − h₁₂)
m₂ = [(656.08 − 206.97) + 0.2154(640.23 − 1087.31)]/(3014.06 − 640.23)
m₂ = [449.11 + 0.2154(−447.08)]/2373.83
m₂ = [449.11 − 96.30]/2373.83 = 352.81/2373.83

**m₂ = 0.1486 kg per kg of main steam**

Combined drain reaching the condenser: m₁ + m₂ = 0.2154 + 0.1486 = **0.3640 kg**
Fraction reaching the condenser directly from the turbine: 1 − m₁ − m₂ = **0.6360 kg**

Unlike the open-FWH cases, both of these streams end up at the condenser — the total mass flow through the condenser in this design is the full 1 kg, made up of the turbine exhaust plus the two cascaded drains.

### c. Total heat added, q_A

Boiler (state 9 to 1, full mass) plus reheater (state 2 to 3, on the (1 − m₁) fraction not extracted before reheat):

q_A = (h₁ − h₉) + (1 − m₁)(h₃ − h₂)
q_A = (3582.30 − 1101.08) + 0.7846(3674.40 − 3153.20)
q_A = 2481.22 + 0.7846(521.20)
q_A = 2481.22 + 408.93

**q_A = 2890.15 kJ/kg**

### d. Total heat rejected, q_R

The condenser now has two incoming streams to condense down to saturated liquid — the turbine exhaust and the throttled combined drain:

q_R = (1 − m₁ − m₂)(h₅ − h₆) + (m₁ + m₂)(h₁₃ − h₆)
q_R = 0.6360(2335.36 − 191.83) + 0.3640(640.23 − 191.83)
q_R = 0.6360(2143.53) + 0.3640(448.40)
q_R = 1363.29 + 163.22

**q_R = 1526.50 kJ/kg**

### e. Total turbine work, w_T

w_T = (h₁ − h₂) + (1 − m₁)(h₃ − h₄) + (1 − m₁ − m₂)(h₄ − h₅)

w_T = 429.10 + 0.7846(3674.40 − 3014.06) + 0.6360(3014.06 − 2335.36)

w_T = 429.10 + 0.7846(660.34) + 0.6360(678.70)

w_T = 429.10 + 518.10 + 431.65

**w_T = 1378.85 kJ/kg**

### f. Total pump work, w_P

Only one pump in this design, carrying the full 1 kg:

**w_P = 15.14 kJ/kg**

### g. Net work, w_net

w_net = w_T − w_P = 1378.85 − 15.14

**w_net = 1363.71 kJ/kg**

Check: q_A − q_R = 2890.15 − 1526.50 = 1363.65 kJ/kg, within 0.06 kJ/kg of w_net — consistent within table rounding.

### h. Thermal efficiency, η_th

η_th = w_net/q_A = 1363.71/2890.15

**η_th = 0.4718 = 47.18%**

This is lower than Case 4's 48.98% even though both use the same two extraction pressures. The difference is the throttling: every drain in this design loses its pressure (and the exergy that comes with it) across a valve on its way down to the next heater or the condenser, instead of being pumped back into the feedwater line at a useful pressure the way an open heater's outlet is. That throttling loss is the structural efficiency penalty of a cascaded-backward closed-heater train, and it's the reason utilities that use closed heaters generally pump the drains forward instead (Case 6) rather than cascading them all the way back to the condenser.

### i. Second law efficiency, η_II

Same Carnot reference: T_H = 873 K, T_L = 318.81 K, η_Carnot = 63.48%.

η_II = η_th/η_Carnot = 0.4718/0.6348

**η_II = 0.7432 = 74.32%**

### j. Back work ratio, BWR

BWR = w_P/w_T = 15.14/1378.85

**BWR = 0.0110 (1.10%)**

Notably lower than the open-FWH cases (1.1–1.2% there too, but this design needs only one pump instead of two or three, and it never has to fight through the intermediate pressures the open heaters require).

### k. Work ratio

Work Ratio = w_net/w_T = 1363.71/1378.85 = 1 − BWR

**Work Ratio = 0.9890**

### l. Heat rate

Heat Rate = 3600/η_th = 3600/0.4718

**Heat Rate = 7630.4 kJ/kWh**

### m. Specific steam consumption, SSC

SSC = 3600/w_net = 3600/1363.71

**SSC = 2.640 kg/kWh**

---

### Summary table

| Quantity | Symbol | Value |
|---|---|---|
| Extraction fraction, HP heater (4 MPa) | m₁ | 0.2154 |
| Extraction fraction, LP heater (0.5 MPa) | m₂ | 0.1486 |
| Combined drain to condenser | — | 0.3640 |
| Turbine exhaust to condenser | — | 0.6360 |
| Heat added | q_A | 2890.15 kJ/kg |
| Heat rejected | q_R | 1526.50 kJ/kg |
| Turbine work | w_T | 1378.85 kJ/kg |
| Pump work | w_P | 15.14 kJ/kg |
| Net work | w_net | 1363.71 kJ/kg |
| Thermal efficiency | η_th | 47.18% |
| Carnot efficiency (reference) | η_Carnot | 63.48% |
| Second law efficiency | η_II | 74.32% |
| Back work ratio | BWR | 0.0110 |
| Work ratio | — | 0.9890 |
| Heat rate | HR | 7630.4 kJ/kWh |
| Specific steam consumption | SSC | 2.640 kg/kWh |
