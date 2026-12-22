---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Nonconventional & nuclear energy"
drill: ppe-intro
board-subject: PIPE
tags:
  - power-plant-engineering
  - introduction-to-power-plants
  - nonconventional-and-nuclear-energy
  - reviewer
---

# Introduction to Power Plants - Reviewer

> [!abstract] What this lesson asks for
> - Define power plant, prime mover, and the four-stage energy-conversion chain.
> - Identify the six energy forms and separate renewable vs. non-renewable from conventional vs. non-conventional sources.
> - Classify conventional, non-conventional, and combined-cycle plants by prime mover, cycle, efficiency, and load duty.
> - Compute overall chain efficiency, hydro output, combined-cycle efficiency, solar PV output, wind power and the Betz limit, tidal barrage energy and average power, and the OTEC Carnot ceiling.

Full treatment, derivations, and complete worked steps: [[Introduction to Power Plants]].

## 1. Terms

- **Power plant:** Equipment assembly that generates and delivers mechanical or electrical energy. The generator is the main electrical machine, but the **prime mover** names the plant.
- **Prime mover:** Machine converting primary energy (fuel heat, water head, or wind) into shaft work (steam, gas, or hydraulic turbine; diesel engine; wind rotor). The generator is not a prime mover.

![[9.1-13-power-plant-input-output.webp|420]]
*Prime mover converting primary energy into shaft work to turn the generator. Agulan L1.0, slide 4.*

- **Energy-conversion chain:** Thermal plants run four series stages: chemical/nuclear (furnace or reactor) $\to$ thermal (boiler or HRSG) $\to$ mechanical (prime mover) $\to$ electrical (generator). Hydro, wind, and tidal skip stages 1 and 2; solar PV skips stages 1 to 3.
- **Six energy forms:** **Nuclear** (U-235 fission; all commercial plants use fission, not fusion[^fusion]), **thermal** (random microscopic kinetic and potential energy, internal energy $U$), **chemical** (molecular bond energy released by combustion), **radiant** (electromagnetic waves for photosynthesis or PV), **mechanical** ($KE + PE$), and **electrical** (charge moving across a potential difference).

![[9.1-14-energy-conversion-chain.webp|420]]
*Six forms of energy and the three conversion paths in power plants. Agulan L1.0, slides 4 to 6.*

- **Two source axes:** **Renewable vs. non-renewable** tracks natural replenishment (renewable: solar, wind, hydro, geothermal, tidal, regrown biomass; non-renewable: fossil fuels, uranium, thorium).[^hydro-renew] **Conventional vs. non-conventional** tracks deployment maturity (conventional: coal, oil, gas, large hydro, nuclear fission; non-conventional: solar, wind, tidal/wave, OTEC, biomass, geothermal).

![[9.1-15-energy-sources-matrix.webp|420]]
*Two-axis classification separating replenishment from technology maturity. Agulan L1.0, slides 7, 8, and 14; Mallare Deck 1, slide 12.*

> [!tip] Quick fact
> **Large hydro is conventional and renewable.** **Nuclear fission is conventional and non-renewable.**

| Plant | Prime mover (cycle) | Typical efficiency | Duty | Key note |
|---|---|---|---|---|
| Steam | Steam turbine (Rankine) | 30 to 40 % (45 % SC) | Base | Slow start (hours); boiler + condenser |
| Hydro | Hydraulic turbine (mech.) | 85 to 90 % | Base / peak | Fast start (min); pumped storage 70 to 80 % RT |
| Diesel | Diesel engine (Diesel) | 35 to 45 % | Peak / standby | Low capital, high fuel; island grids |
| Gas turbine | Gas turbine (Brayton) | 25 to 40 % | Peak | Rapid start; hot stack exhaust |
| Combined cycle | Gas + steam (Brayton + Rankine) | 50 to 60 %+ | Base / int. | Exhaust feeds HRSG for steam turbine |
| Nuclear | Steam turbine (Rankine) | 30 to 35 % | Base | Very high capital, very low fuel; U-235 |
| Solar PV / CSP | None / Steam turbine | 15 to 22 % (PV) | Variable | PV: DC cells + inverter; CSP: mirrors + salt |
| Wind | Wind rotor (mech.) | $C_p$ 0.35 to 0.50 | Variable | Airfoil lift; feathers above ~25 m/s |
| Tidal / wave | Low-head water turbine | Periodic | Periodic | 12.42 h barrage; wave uses surface swells |
| OTEC | Vapor turbine (ORC) | 2 to 3 % net | Base | Ammonia: 26 to 28 °C surface, 4 to 5 °C deep |
| Biomass | Steam turbine / gas engine | Thermal / IC | Base | Direct combustion, gasification, digestion |
| Geothermal | Steam / binary turbine | 10 to 20 % | Base | Dry steam, flash (throttling), or binary ORC |

- **Hydro head and turbines:** Low head ($<30\ \text{m}$, high flow) uses Kaplan/propeller (reaction); medium head (30 to 300 m) uses Francis (reaction); high head ($>300\ \text{m}$, low flow) uses Pelton (impulse).

![[9.1-02-hydroelectric-plant.webp|420]]
*Hydroelectric station: reservoir, intake, penstock, turbine, generator, and tailrace. Agulan L1.0, slide 10.*

- **Nuclear reactors:** Core holds $\text{UO}_2$ fuel (3 to 5 % enriched for LWRs), moderator (light/heavy water or graphite), control rods (boron, cadmium, hafnium), coolant (water, $\text{CO}_2$, liquid Na), reflector, and shielding. **PWR** pressurizes primary water (~15 MPa) with a separate steam generator; **BWR** boils in core; **PHWR/CANDU** uses heavy water and natural U; **GCR/AGR** uses graphite/$\text{CO}_2$; **FBR** uses liquid Na, no moderator.
- **Dispatch logic:** High capital + low fuel + slow start = **base load** (nuclear, coal, geothermal, large hydro). Low capital + high fuel + fast start = **peak load** (diesel, open-cycle gas turbine, storage hydro).

![[9.1-16-plant-comparison-efficiency-duty.webp|420]]
*Typical conversion efficiency ranges and usual load duty across major plant types. Agulan L1.0, slides 8 to 20; Mallare Deck 1, slides 12 to 24.*

## 2. Formulas

**Overall chain, mechanical, and electrical power:**

$$\eta_{\text{overall}} = \eta_{\text{comb}}\,\eta_{\text{boiler}}\,\eta_{\text{cycle}}\,\eta_{\text{mech}}\,\eta_{\text{gen}}, \qquad P_{\text{elec}} = \eta_{\text{overall}}\,\dot m_f\,HV$$

- Mechanical: $KE = \tfrac12 m V^2$, $PE = m g z$ ($m$ kg, $V$ m/s, $z$ m, J).
- Electrical: $P = VI$ (DC); $P = \sqrt{3}\,V_L I_L \cos\phi$ (3-phase AC; $V_L, I_L$ line values, $\cos\phi$ power factor, W).

**Hydroelectric, combined cycle, and nuclear scale:**

$$H = H_{\text{gross}} - h_L, \qquad P_{\text{water}} = \rho g Q H, \qquad P_{\text{elec}} = \rho g Q H\,\eta_t\,\eta_g$$

$$\eta_{CC} = \eta_G + \eta_S - \eta_G\,\eta_S \quad (\text{ideal upper bound})$$

- Fresh water $\rho = 1000\ \text{kg/m}^3$, $g = 9.81\ \text{m/s}^2$, $Q$ ($\text{m}^3/\text{s}$), $H$ net head (m), $P$ (W).
- Fission scale: $\approx 200\ \text{MeV}$ per U-235 fission; 1 g U-235 $\approx 1\ \text{MW-day}$ heat ($\approx 3$ tonnes bituminous coal).

**Solar PV, wind, tidal, and OTEC:**

$$P_{PV} = G\,A\,\eta_{PV}, \qquad P_{\text{wind}} = \tfrac12\rho A V^3, \qquad P_{\text{rotor}} = C_p\,\tfrac12\rho A V^3, \qquad C_{p,\max} = \frac{16}{27} \approx 0.593$$

$$E = \tfrac12\rho g A h^2, \qquad P_{\text{avg}} = \frac{E}{t}, \qquad \eta_C = 1 - \frac{T_L}{T_H}$$

- Solar: $G$ ($\text{W/m}^2$; solar constant $\approx 1361\ \text{W/m}^2$, STC $= 1000\ \text{W/m}^2$ at 25 °C), $A$ ($\text{m}^2$).
- Wind: $A = \pi D^2/4$ ($\text{m}^2$), air $\rho = 1.225\ \text{kg/m}^3$, $V$ (m/s).
- Tidal: seawater $\rho \approx 1025\ \text{kg/m}^3$, $A$ ($\text{m}^2$; $1\ \text{km}^2 = 10^6\ \text{m}^2$), range $h$ (m), $E$ (J; $1\ \text{kWh} = 3.6\times10^6\ \text{J}$), $t$ (s).
- Carnot: $T_H, T_L$ in absolute temperature (K or ${}^\circ\text{R}$; $T(\text{K}) = t({}^\circ\text{C}) + 273.15$).

## 3. Worked answers

**1. Overall efficiency.** Given: $\eta_{\text{comb}}=96\ \%$, $\eta_{\text{boiler}}=88\ \%$, $\eta_{\text{cycle}}=42\ \%$, $\eta_{\text{mech}}=98\ \%$, $\eta_{\text{gen}}=97\ \%$.
- $\eta_{\text{overall}} = (0.96)(0.88)(0.42)(0.98)(0.97) = 0.3373$
- $\boxed{\eta_{\text{overall}} = 33.7\ \%}$

**2. Hydro output.** Given: $H = 50\ \text{m}$, $Q = 10\ \text{m}^3/\text{s}$, $\eta_{tg} = 85\ \%$, $\rho = 1000\ \text{kg/m}^3$.
- $P_{\text{water}} = (1000\ \text{kg/m}^3)(9.81\ \text{m/s}^2)(10\ \text{m}^3/\text{s})(50\ \text{m}) = 4905\ \text{kW}$
- $P_{\text{elec}} = (0.85)(4905\ \text{kW}) = 4169.25\ \text{kW}$
- $\boxed{P_{\text{elec}} \approx 4.17\ \text{MW}}$

**3. Combined cycle.** Given: $\eta_G = 35\ \%$, $\eta_S = 30\ \%$, ideal exhaust recovery.
- $\eta_{CC} = 0.35 + 0.30 - (0.35)(0.30) = 0.545$
- $\boxed{\eta_{CC} = 54.5\ \%}$

**4. Solar PV.** Given: $A = 1200\ \text{m}^2$, $\eta_{PV} = 19\ \%$, $G = 850\ \text{W/m}^2$.
- $P = (850\ \text{W/m}^2)(1200\ \text{m}^2)(0.19) = 193{,}800\ \text{W}$
- $\boxed{P = 193.8\ \text{kW}}$

**5. Wind and Betz limit.** Given: $D = 80\ \text{m}$, $V = 10\ \text{m/s}$, $\rho = 1.225\ \text{kg/m}^3$, $C_p = 0.40$.
- $A = \pi(80\ \text{m})^2/4 = 5026.55\ \text{m}^2$
- $P_{\text{wind}} = \tfrac12(1.225\ \text{kg/m}^3)(5026.55\ \text{m}^2)(10\ \text{m/s})^3 = 3.079\ \text{MW}$
- $P_{\text{rotor}} = (0.40)(3.079\ \text{MW}) = 1.232\ \text{MW}$
- $P_{\text{Betz}} = (16/27)(3.079\ \text{MW}) = 1.824\ \text{MW}$
- $\boxed{P_{\text{wind}} = 3.08\ \text{MW},\quad P_{\text{rotor}} = 1.23\ \text{MW},\quad P_{\text{Betz}} = 1.82\ \text{MW}}$

**6. Tidal barrage.** Given: $A = 5\ \text{km}^2 = 5\times10^6\ \text{m}^2$, $h = 4\ \text{m}$, $\rho = 1025\ \text{kg/m}^3$, $t = 12.42\ \text{h}$.
- $E = \tfrac12(1025\ \text{kg/m}^3)(9.81\ \text{m/s}^2)(5\times10^6\ \text{m}^2)(4\ \text{m})^2 = 4.0221\times10^{11}\ \text{J}$
- $E = (4.0221\times10^{11}\ \text{J}) / (3.6\times10^6\ \text{J/kWh}) = 111{,}725\ \text{kWh}$
- $P_{\text{avg}} = (4.0221\times10^{11}\ \text{J}) / [(12.42\ \text{h})(3600\ \text{s/h})] = 8.996\times10^6\ \text{W}$
- $\boxed{E \approx 1.12\times10^5\ \text{kWh},\quad P_{\text{avg}} \approx 9.0\ \text{MW}}$

**7. OTEC Carnot ceiling.** Given: $t_H = 26\ {}^\circ\text{C}$, $t_L = 5\ {}^\circ\text{C}$.
- $T_H = 26 + 273.15 = 299.15\ \text{K}$, $T_L = 5 + 273.15 = 278.15\ \text{K}$
- $\eta_C = 1 - (278.15\ \text{K}) / (299.15\ \text{K}) = 0.0702$
- $\boxed{\eta_C \approx 7.0\ \%}$

## 4. Traps

- **Renewable vs. non-conventional:** Large hydro is both conventional and renewable; never equate conventional with non-renewable.
- **Prime mover vs. generator:** The turbine or engine is the prime mover and names the plant; the generator is not a prime mover.
- **Series and combined-cycle efficiencies:** Multiply series efficiencies ($\prod \eta_i$). For combined cycle, subtract $\eta_G\eta_S$ because the steam cycle receives only $(1-\eta_G)$ of fuel heat.
- **Net head and flow units:** Use $H = H_{\text{gross}} - h_L$ in $P = \rho g Q H$, and convert $Q$ to $\text{m}^3/\text{s}$ ($1\ \text{m}^3/\text{s} = 1000\ \text{L/s}$).
- **Wind scaling and units:** Power scales as $V^3$ and $D^2$ ($2D \to 4P$, $2V \to 8P$). Do not confuse radius with diameter, and divide km/h by 3.6 for m/s.
- **Tidal constants:** Use seawater $\rho = 1025\ \text{kg/m}^3$ (not $1000$), keep $\tfrac12$ in $\tfrac12\rho g A h^2$, and convert $\text{km}^2$ to $\text{m}^2$ ($\times 10^6$).
- **Celsius in Carnot:** Convert to Kelvin before $1 - T_L/T_H$; Celsius gives $80.8\ \%$ instead of $7.0\ \%$.
- **Fission vs. fusion:** Commercial nuclear plants use fission; fusion is a distractor.
- **Base vs. peak duty:** High capital + low fuel = base load; low capital + high fuel = peak load.

[^fusion]: Agulan L1.0, slide 5 says fusion "cannot be controlled." Controlled fusion exists experimentally, but no device delivers net grid power.
[^hydro-renew]: Agulan L1.0, slides 7 and 8 list hydraulic energy under non-renewable sources because it is conventional. Hydro is renewable via the hydrologic cycle; nuclear fuel is the omitted non-renewable source.
