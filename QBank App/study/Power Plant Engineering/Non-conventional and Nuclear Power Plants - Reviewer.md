---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Nonconventional & nuclear energy"
drill: ppe-nonconventional-nuclear
board-subject: PIPE
tags:
  - power-plant-engineering
  - nonconventional-and-nuclear-energy
  - reviewer
---

# Non-conventional and Nuclear Power Plants - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish non-conventional vs. renewable sources and name the six non-conventional plants plus nuclear fission.
> - Classify solar PV, solar thermal (trough, dish, tower), thermoelectric, and thermionic converters, and solve collector energy balances.
> - Identify wind turbine parts and rotor types, and compute wind kinetic power, Betz limit, and rotor size.
> - Solve simple single-pool tidal work, deep-water wave properties, OTEC (Claude and Anderson) cycles, biomass steam output, and nuclear heat balances.
> - Compare nuclear reactor components and types (PWR, BWR, gas-cooled, liquid-metal, fast breeder).

Full treatment and derivations: [[Non-conventional and Nuclear Power Plants]].

## 1. Terms

- **Non-conventional vs. renewable:** Non-conventional refers to technology maturity; renewable refers to continuous replenishment. Nuclear fission is conventional and non-renewable; large hydro is conventional and renewable.
- **Six non-conventional plants:** Solar, wind, tidal, ocean thermal energy conversion (OTEC), magnetohydrodynamic (MHD), and biomass. Capote & Mandawe also list thermionic converters, fuel cells, and low thermal head plants (OTEC).

![[9.13-00-nonconventional-energy-overview.webp|420]]
*Energy conversion pathways across non-conventional plants and nuclear fission.*

- **Photovoltaic (PV) cell:** An n-type/p-type semiconductor junction (single-crystal silicon, CdS, or GaAs) converting photons directly into DC electricity. An inverter converts DC to AC with 4 to 12 % loss.
- **Solar collectors and water heaters:** Flat-plate collectors absorb direct and diffuse radiation (60 to 100 °C) without tracking; focusing collectors track the sun to reach several hundred degrees. Thermosiphon puts the tank above the collector; forced circulation uses a pump and check valve to stop reverse night-time cooling.
- **Thermoelectric vs. thermionic converter:** Both convert heat directly to DC with no moving parts. Thermoelectric devices use p- and n-type semiconductors (Seebeck: temperature difference makes voltage; Peltier: voltage makes heating or cooling). Thermionic converters boil electrons from a hot emitter to a cooler collector across a cesium-vapor gap (cesium lowers work functions and neutralizes space charge).
- **Solar thermal plants:** *Parabolic trough* (north-south curved mirrors heat oil in a focal pipe to raise steam); *parabolic dish* (focuses sunlight on a Stirling engine at the focus); *solar power tower* (heliostats heat molten salt in a central receiver for thermal storage after sunset).
- **Wind turbine parts:** Rotor (blades and hub), pitch (turns blades out of high wind), nacelle (houses shafts, brake, controller starting at 13 to 26 km/h and cutting out near 88 km/h, 60 Hz induction generator, and gear box stepping 30 to 60 rpm up to 1000 to 1800 rpm).[^1] The anemometer measures speed; the wind vane signals the yaw drive on upwind rotors (downwind rotors align passively).

![[9.13-08-wind-turbine-parts.webp|420]]
*Horizontal-axis wind turbine parts. Agulan L9.0, slide 48.*

- **Wind rotor types:** Horizontal-axis rotors align parallel to the wind. Vertical-axis rotors take wind from any direction: **Savonius** is a high-torque drag machine; **Darrieus** (egg-beater) is a lift machine needing a starter. Classic windmills: turbine, rotor, propeller, Dutch sail, and panemone (vertical drag).
- **Tidal barrage:** Coastal dam with sluice gates and bulb turbines driven by semidiurnal tides (period 12 h 25 min). Spring tide gives maximum range $R$; neap tide gives minimum range. Simple single-pool systems empty at low water; modulated systems draw down progressively during ebb tide.

![[9.13-11-tidal-barrage-flood-and-ebb.webp|420]]
*Tidal barrage: flood filling (top) and ebb generation (bottom). Agulan L9.0, slide 61.*

- **OTEC (low thermal head plant):** Uses the ~20 °C spread between warm surface water (25 to 30 °C) and cold deep water (5 to 10 °C, ~1000 m deep). **Open-cycle (Claude)** vacuum-flashes deaerated warm seawater (like single-flash geothermal), producing desalinated water in a surface condenser but needing huge turbines. **Closed-cycle (Anderson)** evaporates ammonia, propane, or R-134a (like binary geothermal).

![[9.13-13-otec-open-cycle.webp|420]]
*Open-cycle (Claude) OTEC: vacuum flash evaporator, turbine, and condenser. Agulan L9.0, slide 74.*

- **MHD generator:** Seeded ionized gas (K or Cs) moves through a magnetic field in a stationary duct (Faraday's law), generating DC directly with no moving parts and feeding an inverter. Open-cycle MHD runs at 2300 to 2700 °C as a steam topping cycle; closed-cycle MHD recirculates seeded He or Ar at 1400 to 1700 °C.[^2]
- **Biomass conversion:** Organic matter of recent biological origin (~20 MJ/kg, ~50 % moisture). Biochemical: anaerobic digestion (methane-rich **biogas**) and ethanol fermentation. Thermochemical: **pyrolysis** (zero oxygen), **gasification** (oxygen deficit, producer gas), and **combustion** ($\ge100\%$ theoretical oxygen).
- **Nuclear components:** Fuel core (U-235 in U-238), moderator (light/heavy water, graphite, or beryllium to slow neutrons), control rods (B, Cd, or Hf to absorb neutrons), reflector, thermal shield (protects vessel from radiation heating), biological shield (concrete protecting operators), containment vessel, coolant, and Rankine steam loop.

| Reactor | Coolant and loop | Core condition and key feature |
| :---- | :---- | :---- |
| **PWR** | Water, 2 loops (~15 MPa) | Liquid in core (290 to 315 °C); separate steam generator, non-radioactive turbine |
| **BWR** | Water, 1 loop (~7 MPa) | Boils in core directly to turbine; no steam generator, radioactive turbine |
| **Gas-cooled** | $\text{CO}_2$ or He | High temperature at low pressure; high gas pumping power |
| **Liquid-metal** | Liquid Na or NaK | Atmospheric pressure, high conductivity; Na reacts violently with air/water |
| **Fast breeder** | Liquid metal, no moderator | Fast neutrons breed Pu-239 from U-238 (more fissile fuel made than burned) |

![[9.13-20-pwr-vs-bwr-schematic.webp|420]]
*PWR (two loops, ~15 MPa, non-radioactive steam) vs. BWR (single loop, ~7 MPa, core boiling).*

## 2. Formulas

**Solar collectors** ($A$ in $\text{m}^2$, $c_p=4.187\ \text{kJ/kg}\cdot\text{K}$, $H$ in m, $Q_s=1200\ \text{kcal/h}\cdot\text{m}^2=1.396\ \text{kW/m}^2$): $$E_s=Q_s(1-i)A, \qquad Q_{\text{sun}}=Q_w+PE+Q_{\text{loss}}, \qquad Q_w=\dot m c_p(t_o-t_i), \qquad PE=\dot m g H$$

**Wind power** ($\rho$ in $\text{kg/m}^3$, $A$ in $\text{m}^2$, $V$ in m/s, $KE_{\text{air}}$ in W, $R=0.287\ \text{kJ/kg}\cdot\text{K}$): $$KE_{\text{air}}=\tfrac12\rho A V^3, \qquad A=\frac{\pi D^2}{4}=\pi r^2, \qquad \rho=\frac{P}{RT}, \qquad e_a=\frac{W_P}{KE_{\text{air}}}, \qquad W_P=\frac{\gamma Q H}{e_p}$$

- **Betz limit:** $C_{p,\max}=16/27=59.3\%$ (practical three-bladed turbines: 45 to 50 %).

**Tides and deep-water waves** ($\rho=1025\ \text{kg/m}^3$, range $R$ in m, wave height $H$ in m, period $\tau$ in s): $$W_{\text{tide}}=\tfrac12\rho g A R^2\ (\text{J/tide}), \qquad \lambda=\frac{g\tau^2}{2\pi}, \qquad V=\frac{\lambda}{\tau}, \qquad e=\tfrac18\rho g H^2, \qquad \dot w=\frac{e}{\tau}$$

- Modulated pool: $W=\rho g A(aR)\int_{t_1}^{t_2}(y_p-y_s),dt$. Deep water ($h/\lambda>0.5$): surface radius $a=H/2$; crest power $P=eV/2$.

**OTEC, biomass, and nuclear** ($T$ in K, $h$ in kJ/kg, $1\ \text{kWh}=3600\ \text{kJ}=3.6\times10^6\ \text{J}$): $$e_C=\frac{T_1-T_2}{T_1}, \qquad x=\frac{h_w-h_f}{h_{fg}}, \qquad \dot m_c(h_f-h_c)=\dot m_s(h_4-h_f), \qquad \dot m_{\text{water}}c_p\Delta t=\dot m_{\text{wf}}\Delta h$$ $$m_s=\frac{m\cdot HV\cdot e_b}{h_g-h_f}, \qquad P_{\text{th}}=\frac{P_e}{\eta_{\text{th}}}, \qquad \dot Q_{\text{rej}}=P_{\text{th}}-P_e=\dot m_w c_p\Delta T$$

## 3. Worked answers

**1. Solar collector.** Given: $A=20\ \text{m}^2$, $I=750\ \text{W/m}^2$, $35\%$ loss, $\dot m=0.05\ \text{kg/s}$, $t_i=15\ ^\circ\text{C}$, $H=2\ \text{m}$.

- $Q_{\text{sun}}=(750\ \text{W/m}^2)(20\ \text{m}^2)=15{,}000\ \text{W}$
- $Q_{\text{loss}}=0.35(15{,}000\ \text{W})=5250\ \text{W}$
- $PE=(0.05\ \text{kg/s})(9.81\ \text{m/s}^2)(2\ \text{m})=0.981\ \text{W}$
- $Q_w=15{,}000-5250-0.981=9749.0\ \text{W}$
- $t_o=15+\dfrac{9749.0\ \text{W}}{(0.05\ \text{kg/s})(4187\ \text{J/kg}\cdot\text{K})}=\boxed{61.6\ ^\circ\text{C}}$

**2. Water-pumping windmill.** Given: $e_a=10\%$, $Q=38\ \text{L/min}$, $H=18.3\ \text{m}$, $V=30\ \text{kph}$, $30\%$ friction loss, $\rho=1.2\ \text{kg/m}^3$.

- $Q=38/(1000\times60)=6.333\times10^{-4}\ \text{m}^3/\text{s}$
- $P_w=(9.81\ \text{kN/m}^3)(6.333\times10^{-4}\ \text{m}^3/\text{s})(18.3\ \text{m})=0.11370\ \text{kW}$
- $W_P=0.11370/0.70=0.16243\ \text{kW}$
- $KE_{\text{air}}=0.16243/0.10=1.6243\ \text{kW}$
- $V=30/3.6=8.333\ \text{m/s}$
- $A=\dfrac{2(1624.3\ \text{W})}{(1.2\ \text{kg/m}^3)(8.333\ \text{m/s})^3}=4.678\ \text{m}^2$
- $D=\sqrt{4(4.678\ \text{m}^2)/\pi}=\boxed{2.44\ \text{m}}$

**3. Wind turbine power.** Given: $r=6\ \text{m}$, $P=101.325\ \text{kPa}$, $T=294.15\ \text{K}$, $V=20\ \text{m/s}$, $\eta=20\text{ to }25\%$.

- $\rho=\dfrac{101.325\ \text{kPa}}{(0.287\ \text{kJ/kg}\cdot\text{K})(294.15\ \text{K})}=1.2002\ \text{kg/m}^3$
- $A=\pi(6\ \text{m})^2=113.10\ \text{m}^2$
- $KE_{\text{air}}=\tfrac12(1.2002\ \text{kg/m}^3)(113.10\ \text{m}^2)(20\ \text{m/s})^3=542.97\ \text{kW}$
- $P_{\max}=0.25(542.97\ \text{kW})=\boxed{135.7\ \text{kW}}$

**4. Deep-water wave and simple tidal pool.**

- *Wave* ($H=3\ \text{m}$, $\tau=5\ \text{s}$, $h=75\ \text{m}$, $\rho=1025\ \text{kg/m}^3$):
  - $\lambda=\dfrac{(9.81\ \text{m/s}^2)(5\ \text{s})^2}{2\pi}=\boxed{39.03\ \text{m}}$ ($h/\lambda=1.92>0.5$)
  - $V=\dfrac{39.03\ \text{m}}{5\ \text{s}}=\boxed{7.81\ \text{m/s}}$, $a=\dfrac{3\ \text{m}}{2}=\boxed{1.5\ \text{m}}$
  - $e=\tfrac18(1025)(9.81)(3)^2=\boxed{11.31\ \text{kJ/m}^2}$
  - $\dot w=\dfrac{11{,}312\ \text{J/m}^2}{5\ \text{s}}=\boxed{2.26\ \text{kW/m}^2}$
- *Tidal pool* ($A=10^6\ \text{m}^2$, $R=10\ \text{m}$, $\eta=30\%$, $\rho=1025\ \text{kg/m}^3$):
  - $W_{\text{ideal}}=\tfrac12(1025)(9.81)(10^6)(10)^2=5.028\times10^{11}\ \text{J}=139{,}656\ \text{kWh}$
  - $W_{\text{act}}=0.30(139{,}656\ \text{kWh})=\boxed{41{,}897\ \text{kWh}}$

**5. Open-cycle (Claude) OTEC.** Given: $t_w=30\ ^\circ\text{C}$ ($h_w=125.75$), $t_c=10\ ^\circ\text{C}$ ($h_c=42.02$), $\dot m_w=100\ \text{kg/s}$, $P_{\text{evap}}=3\ \text{kPa}$ ($h_f=100.99$, $h_{fg}=2443.89$, $h_g=2544.88$, $s_g=8.5766$, $v_g=45.655\ \text{m}^3/\text{kg}$), $P_{\text{cond}}=1.5\ \text{kPa}$ ($h_f=54.69$, $h_{fg}=2470.06$, $s_f=0.1956$, $s_{fg}=8.6315$), $\eta_T=85\%$.

- $x=\dfrac{125.75-100.99}{2443.89}=0.010131$
- $\dot m_s=0.010131(100\ \text{kg/s})=\boxed{1.013\ \text{kg/s}}$
- $\dot V_s=(1.0131\ \text{kg/s})(45.655\ \text{m}^3/\text{kg})=\boxed{46.3\ \text{m}^3/\text{s}}$
- $x_{4s}=\dfrac{8.5766-0.1956}{8.6315}=0.97098$
- $h_{4s}=54.69+0.97098(2470.06)=2453.06\ \text{kJ/kg}$
- $w_T=0.85(2544.88-2453.06)=78.04\ \text{kJ/kg}$
- $\dot W_T=(1.0131\ \text{kg/s})(78.04\ \text{kJ/kg})=\boxed{79.1\ \text{kW}}$
- $\dot Q_{\text{in}}=100(125.75-100.99)=2476\ \text{kW}$
- $e_{\text{th}}=\dfrac{79.07\ \text{kW}}{2476\ \text{kW}}=\boxed{3.19\%}$
- $h_4=2544.88-78.04=2466.84\ \text{kJ/kg}$
- $\dot m_c=\dfrac{1.0131(2466.84-54.69)}{54.69-42.02}=\boxed{192.9\ \text{kg/s}}$

**6. Biomass (MSW) steam and electricity.** Given: $m=50{,}000\ \text{kg}$, $HV=18{,}000\ \text{kJ/kg}$, $e_b=80\%$, $750\ \text{kPa}$ sat. steam ($h_{fg}=2056.26$, $h_g=2765.64$, $s_g=6.6835$), $50\ \text{kPa}$ exhaust ($h_f=340.48$, $h_{fg}=2304.74$, $s_f=1.0910$, $s_{fg}=6.5020$), $\eta_T=90\%$, $\eta_g=97\%$.

- $Q=(50{,}000\ \text{kg})(18{,}000\ \text{kJ/kg})(0.80)=7.20\times10^8\ \text{kJ}$
- $m_s=\dfrac{7.20\times10^8\ \text{kJ}}{2056.26\ \text{kJ/kg}}=\boxed{350{,}150\ \text{kg}}$
- $x_{2s}=\dfrac{6.6835-1.0910}{6.5020}=0.86012$
- $h_{2s}=340.48+0.86012(2304.74)=2322.83\ \text{kJ/kg}$
- $w_T=0.90(2765.64-2322.83)=398.53\ \text{kJ/kg}$
- $E=\dfrac{(350{,}150\ \text{kg})(398.53\ \text{kJ/kg})(0.97)}{3600\ \text{kJ/kWh}}=\boxed{37{,}600\ \text{kWh}}$

**7. Nuclear PWR heat balance.** Given: $P_e=900\ \text{MW}_e$, $\eta_{\text{th}}=33\%$, $\Delta T=10\ \text{K}$, $c_p=4.00\ \text{kJ/kg}\cdot\text{K}$, $\rho=1025\ \text{kg/m}^3$.

- $P_{\text{th}}=\dfrac{900\ \text{MW}}{0.33}=\boxed{2727\ \text{MW}_{\text{th}}}$
- $\dot Q_{\text{rej}}=2727.27-900=\boxed{1827\ \text{MW}}$
- $\dot m_w=\dfrac{1{,}827{,}273\ \text{kW}}{(4.00\ \text{kJ/kg}\cdot\text{K})(10\ \text{K})}=\boxed{45{,}682\ \text{kg/s}}$
- $\dot V_w=\dfrac{45{,}682\ \text{kg/s}}{1025\ \text{kg/m}^3}=\boxed{44.6\ \text{m}^3/\text{s}}$

## 4. Traps

- **Wind power scales with $V^3$, not $V^2$:** Mass flow adds one $V$ to kinetic energy's $V^2$. Convert kph to m/s ($\div3.6$) before cubing.
- **Radius vs. diameter and Kelvin:** Use $\pi r^2$ for radius and $\pi D^2/4$ for diameter; use Kelvin in $\rho=P/(RT)$ (or $1.2\ \text{kg/m}^3$ when air state is omitted).
- **Order of wind pump losses:** Divide water power by $(1-f_{\text{loss}})$ first, then divide by aerodynamic efficiency $e_a$.
- **Tidal factor of $\tfrac12$ and seawater density:** Center of mass falls $R/2$, giving $\tfrac12\rho g A R^2$; seawater $\rho=1025\ \text{kg/m}^3$, not $1000\ \text{kg/m}^3$.
- **OTEC Carnot limit and cycles:** Use Kelvin ($20/300\approx6.7\%$; actual 2 to 4 %). Open-cycle is **Claude**; closed-cycle is **Anderson**. In Sample Problem 8, treat $h_4=570.73\ \text{kJ/kg}$ as $h_{4s}$ to stay below the 3.41 % Carnot limit.
- **Nuclear shields and reactors:** PWR keeps water liquid at ~15 MPa (2 loops); BWR boils in core at ~7 MPa (1 loop); fast breeders use **no moderator**. The thermal shield protects the vessel wall; the biological shield protects operators.[^3]
- **Units:** $1\ \text{metric ton}=1000\ \text{kg}$; divide kJ by $3600$ for kWh; keep W with $\text{J/kg}\cdot\text{K}$ or kW with $\text{kJ/kg}\cdot\text{K}$.

[^1]: Agulan L9.0 slide 45 omits "to about 1000 to 1800 rpm"; 30 to 60 rpm is rotor speed.

[^2]: Agulan L9.0 slide 90 prints "about 530 °C" (liquid-metal MHD); noble-gas cesium-seeded MHD requires 1400 to 1700 °C.

[^3]: Capote & Mandawe p. 573 assigns escaping-radiation protection to the thermal shield; that is the biological shield's role.
