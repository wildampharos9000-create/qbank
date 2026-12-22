---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Condensers, feedwater & cooling towers"
drill: ppe-condensers-cooling-towers-bfp
board-subject: PIPE
tags:
  - power-plant-engineering
  - reviewer
---

# Condensers, Cooling Towers and Feedwater Pumps - Reviewer

> [!abstract] What this lesson asks for
> - Steam condenser functions and surface vs. jet (low-level, barometric, ejector) types.
> - Dalton's law, absolute pressure from vacuum, corrected vacuum, air partial pressure, and vacuum efficiency.
> - Condenser heat balance, undercooling, condenser efficiency, TTD, LMTD, heat-transfer area, tube count, and length.
> - Cooling tower types, range, approach, effectiveness, moist-air balance, evaporation, blowdown, and make-up.
> - Feedwater loop sequence, boiler feed pump parts, and pump work and power input with line losses.

Full treatment, derivations and every worked step: [[Condensers, Cooling Towers and Feedwater Pumps]].

## 1. Terms

- **Steam condenser:** Maintains vacuum at the turbine exhaust to increase enthalpy drop, and condenses exhaust steam into pure liquid feedwater for boiler return.
- **Surface condenser:** Shell-and-tube exchanger where cooling water flows inside tubes and steam condenses outside; keeps condensate pure and allows impure cooling water.
- **Jet (contact) condenser:** Mixing chamber where cooling water sprays directly into steam; compact and uses less cooling water, but wastes condensate unless coolant is pure.

![[9.5-05-jet-vs-surface-condenser.webp|420]]
*Jet condenser (direct contact, mixed) and surface condenser (indirect contact, non-mixed). Mallare Deck 2, slide 15.*

- **Jet condenser variants:** **Low-level** (uses an extraction pump), **high-level or barometric** (stands $\ge 10.3\ \text{m}$ above the hot well so gravity drains the mixture without an extraction pump), and **ejector** (converging water nozzles entrain steam and air).

![[9.5-18-barometric-condenser-leg.webp|420]]
*Barometric jet condenser: tail pipe balances $P_{\text{atm}} - P_c$ for gravity drainage.*

- **Steam jet air ejector:** Converging-diverging steam nozzle removing non-condensable air from the coolest condenser zone, where $P_s$ is lowest and air-to-steam ratio is highest.
- **Undercooling (subcooling):** Dropping condensate temperature below $T_{\text{sat}}$ ($\Delta T_{\text{sub}} = T_{\text{sat}} - t_{\text{hotwell}}$), wasting heat the boiler must replace.
- **Cooling tower:** Cools warm condenser water by evaporative contact with air, lowering water temperature toward entering air **wet-bulb** temperature.

| Type | Air flow | Key feature |
| :---- | :---- | :---- |
| Natural draught | Buoyancy in hyperbolic shell | No fan power; high capital cost |
| Forced draught | Fans at base push air | Handles dry air; recirculation risk |
| Induced draught | Fans at top pull air | Standard mechanical type; upward plume |
| Dry (air-cooled) | Air over finned tubes | Zero water loss; dry-bulb limited |

![[9.2-15-cooling-water-circuit.webp|420]]
*Cooling water circuit with spray fill, basin, make-up, and blowdown. Mallare Deck 2, slide 9.*

- **Make-up losses:** **Evaporation** ($\approx 1\ \%$ of circulating flow per 6 to 7 °C range), **drift** (entrained droplets), and **blowdown** (drainage controlling dissolved solids at $C$ cycles of concentration).
- **Feedwater loop:** Hot well $\to$ **condensate extraction pump** $\to$ make-up junction $\to$ LP heaters $\to$ **deaerator** $\to$ **boiler feed pump (BFP)** $\to$ HP heaters $\to$ regulating valves $\to$ economizer $\to$ boiler drum.

![[9.5-16-feedwater-loop.webp|420]]
*Feedwater loop from condenser to boiler drum. After Capote & Mandawe Ch. 10.*

- **Boiler feed pump (BFP):** High-pressure multistage centrifugal barrel pump (impellers, diffusers, wear rings, hydraulic balancing drum/disc, minimum-flow recirculation line) raising feedwater from deaerator pressure above boiler pressure.

## 2. Formulas

**Vacuum and Dalton's law** ($760\ \text{mmHg} = 29.92\ \text{inHg} = 101.325\ \text{kPa}$)

$$P_c = P_s + P_a, \qquad P_s = P_{\text{sat}}(T), \qquad P_{\text{abs}} = P_{\text{bar}} - V_{\text{actual}}$$

$$V_{\text{corr}} = 760 - (P_{\text{bar}} - V_{\text{actual}})\ \text{mmHg}, \qquad e_v = \frac{P_{\text{atm}} - P_{\text{total}}}{P_{\text{atm}} - P_{\text{sat}}} \le 1$$[^1]

Barometric leg: $h = (P_{\text{atm}} - P_c)/(\rho g)$ in m ($10.33\ \text{m}$ at perfect vacuum).

**Condenser heat balance and tubes** ($c_{pw} = 4.187\ \text{kJ/(kg}\cdot\text{K)} = 1.0\ \text{Btu/(lb}\cdot\text{°F)}$; $E_h = 1$ adiabatic)

$$\dot Q = \dot m_w c_{pw}(t_2 - t_1) = \dot m_s(h_s - h_f) E_h$$

$$\theta_1 = T_{\text{sat}} - t_1, \qquad \theta_2 = \text{TTD} = T_{\text{sat}} - t_2, \qquad \eta_c = \frac{t_2 - t_1}{T_{\text{sat}} - t_1} = 1 - \frac{\theta_2}{\theta_1}$$

$$\text{LMTD} = \frac{\theta_1 - \theta_2}{\ln(\theta_1/\theta_2)}, \qquad A = \frac{\dot Q}{U \cdot \text{LMTD}}$$

![[9.5-17-condenser-lmtd-profile.webp|420]]
*Condenser temperature profile: constant $T_{\text{sat}}$ on the steam side, cooling water rising from $t_1$ to $t_2$.*

$$d_i = d_o - 2t_{\text{wall}}, \qquad a_t = \frac{\pi}{4}d_i^2, \qquad n_{\text{per pass}} = \frac{\dot V_w}{a_t V_w}, \qquad N = (\text{passes}),n_{\text{per pass}}, \qquad L = \frac{A}{N\pi d_o}$$

Overall $U$: $1/U_{\text{clean}} = 1/h_i + x_{\text{wall}}/k_{\text{wall}} + 1/h_o$; $U_{\text{eff}} = U_{\text{clean}}(1 - \text{fouling fraction})$.

**Cooling tower** ($T$ in °C, $P$ in kPa, $\omega$ in kg/kg da, $h$ in kJ/kg da)

$$\text{Range} = t_{\text{hot}} - t_{\text{cold}}, \qquad \text{Approach} = t_{\text{cold}} - t_{wb}, \qquad \eta_{ct} = \frac{\text{Range}}{\text{Range} + \text{Approach}}$$

$$\omega = \frac{0.622 P_v}{P - P_v}, \qquad P_v = \phi P_{\text{sat}}(T), \qquad h = 1.005 T + \omega(2501 + 1.82 T)$$

$$\dot m_a\left[(h_2 - h_1) - (\omega_2 - \omega_1)h_{w,\text{out}}\right] = \dot m_{w,\text{in}}(h_{w,\text{in}} - h_{w,\text{out}})$$

$$\dot m_{\text{evap}} = \dot m_a(\omega_2 - \omega_1), \qquad \dot m_{\text{makeup}} = \dot m_{\text{evap}} + \dot m_{\text{drift}} + \dot m_{\text{blowdown}}, \qquad \dot m_{\text{blowdown}} = \frac{\dot m_{\text{evap}}}{C - 1}$$

**Boiler feed pump** ($v_1$ in m³/kg at inlet, $P$ in kPa, $\dot m$ in kg/s, $W$ in kW)

$$w_{p,s} = v_1(P_2 - P_1), \qquad w_p = \frac{w_{p,s}}{e_p}, \qquad W_{p,\text{in}} = \frac{\dot m v_1(P_2 - P_1)}{e_p}$$

Constants: $1\ \text{kWh} = 3412.14\ \text{Btu}$; water $8.333\ \text{lb/gal} = 62.34\ \text{lb/ft}^3$.

## 3. Worked answers

**1. Vacuum efficiency and air pressure (Sample Problem 13)** Given: $V_{\text{actual}}=635\ \text{mmHg}$, $P_{\text{bar}}=760\ \text{mmHg}$, $T=45.81\ \text{°C}$ ($P_{\text{sat}}=10\ \text{kPa}$). $P_{\text{sat}}=(10\ \text{kPa})(760/101.325)=75.01\ \text{mmHg}$ $V_{\text{ideal}}=760-75.01=684.99\ \text{mmHg}$ $e_v=635/684.99=\boxed{92.70\ \%}$ $P_{\text{total}}=(760-635)(101.325/760)=16.67\ \text{kPa}$ $P_a=16.67-10.00=\boxed{6.67\ \text{kPa}}$

**2. Condenser trial (Day 7 Reviewer)** Given: $V_{\text{actual}}=680\ \text{mmHg}$, $P_{\text{bar}}=764\ \text{mmHg}$, $T_{\text{cond}}=36.2\ \text{°C}$ ($P_{\text{sat}}=45.09\ \text{mmHg}$, $h_f=151.65$, $h_{fg}=2415.04\ \text{kJ/kg}$), $t_{\text{hw}}=30\ \text{°C}$ ($h_{f,30}=125.74\ \text{kJ/kg}$), $\dot m_s=1780\ \text{kg/h}$, $\dot m_w=1250\ \text{kg/min}$, $t_1=20\ \text{°C}$, $t_2=32\ \text{°C}$, $c_{pw}=4.186\ \text{kJ/(kg}\cdot\text{K)}$. $V_{\text{corr}}=760-(764-680)=\boxed{676\ \text{mmHg}}$ $e_v=680/(764-45.09)=\boxed{94.59\ \%}$ $\Delta T_{\text{sub}}=36.2-30.0=\boxed{6.2\ \text{°C}}$ $\eta_c=(32-20)/(36.2-20)=\boxed{74.07\ \%}$ $\dot Q=(1250\times 60\ \text{kg/h})(4.186)(12)=3{,}767{,}400\ \text{kJ/h}$ $h_s=125.74+3{,}767{,}400/1780=2242.26\ \text{kJ/kg}$ $x_s=(2242.26-151.65)/2415.04=\boxed{86.57\ \%}$

**3. Surface condenser design (Sample Problem 14)** Given: $10{,}000\ \text{kW}$, $10\ \text{lb/kWh}$, $e_g=0.92$, inlet 650 psia / 700 °F ($h_1=1347.9\ \text{Btu/lb}$),[^2] vacuum 29 inHg on 30 in barometer ($T_{\text{sat}}=79.0\ \text{°F}$, $h_f=47.07\ \text{Btu/lb}$), water 60 to 72 °F, $U=700\ \text{Btu/(h}\cdot\text{ft}^2\cdot\text{°F)}$, 2-pass, $d_o=0.75\ \text{in}$, $t_{\text{wall}}=0.049\ \text{in}$, $V_w=7\ \text{ft/s}$. $\dot m_s=(10{,}000)(10)=100{,}000\ \text{lb/h}$ $w_t=3412.14/(10\times 0.92)=370.88\ \text{Btu/lb}$; $h_2=1347.9-370.88=977.02\ \text{Btu/lb}$ $\dot Q=(100{,}000)(977.02-47.07)=92{,}994{,}500\ \text{Btu/h}$ $\dot m_w=92{,}994{,}500/12=7{,}749{,}500\ \text{lb/h}$ $\text{gpm}=7{,}749{,}500/(8.333\times 60)=\boxed{15{,}500\ \text{gpm}}$ $\text{LMTD}=(19.0-7.0)/\ln(19.0/7.0)=12.02\ \text{°F}$ $A=92{,}994{,}500/(700\times 12.02)=\boxed{11{,}050\ \text{ft}^2}$ $d_i=0.75-2(0.049)=0.652\ \text{in}$; $a_t=(\pi/4)(0.652/12)^2=0.0023186\ \text{ft}^2$ $\dot V_w=7{,}749{,}500/(62.34\times 3600)=34.53\ \text{ft}^3/\text{s}$ $n_{\text{per pass}}=34.53/(0.0023186\times 7)=2128$; $N=2(2128)=\boxed{4256\ \text{tubes}}$ $L=11{,}054.5/[4256,\pi(0.75/12)]=\boxed{13.2\ \text{ft}}$

**4. Cooling tower balance** Given: $\dot m_{w,\text{in}}=100\ \text{kg/s}$, 38 °C ($h_{w,\text{in}}=159.17\ \text{kJ/kg}$) to 30 °C ($h_{w,\text{out}}=125.74\ \text{kJ/kg}$); air in at 101.325 kPa, 30 °C, 50 % RH ($P_{\text{sat}}=4.2469\ \text{kPa}$, $t_{wb}=21.9\ \text{°C}$); air out saturated at 34 °C ($P_{\text{sat}}=5.3527\ \text{kPa}$). $\text{Range}=38-30=\boxed{8.0\ \text{°C}}$; $\text{Approach}=30-21.9=\boxed{8.1\ \text{°C}}$; $\eta_{ct}=8.0/16.1=\boxed{49.7\ \%}$ $\omega_1=0.622(2.1235)/(101.325-2.1235)=0.013314\ \text{kg/kg da}$; $h_1=64.18\ \text{kJ/kg da}$ $\omega_2=0.622(5.3527)/(101.325-5.3527)=0.034691\ \text{kg/kg da}$; $h_2=123.08\ \text{kJ/kg da}$ $\dot m_a=[100(159.17-125.74)]/[(123.08-64.18)-(0.021377)(125.74)]=\boxed{59.48\ \text{kg/s}}$ $v_1=(0.287)(303.15)/(101.325-2.1235)=0.8770\ \text{m}^3/\text{kg da}$; $\dot V_1=(59.48)(0.8770)=\boxed{52.2\ \text{m}^3/\text{s}}$ $\dot m_{\text{evap}}=(59.48)(0.021377)=\boxed{1.27\ \text{kg/s}}$

**5. Feed pump work with line loss (Sample Problem 15)** Given: Turbine inlet 17.5 MPa, condenser 7 kPa ($v_f=0.0010074\ \text{m}^3/\text{kg}$), line loss 1.5 MPa, $e_p=0.70$. $P_2=17.5+1.5=19.0\ \text{MPa}=19{,}000\ \text{kPa}$ $w_{p,s}=(0.0010074\ \text{m}^3/\text{kg})(19{,}000-7\ \text{kPa})=19.13\ \text{kJ/kg}$ $w_p=19.13/0.70=\boxed{27.33\ \text{kJ/kg}}$

**6. Utility feed pump power** Given: 600 MW unit, $\dot m=500\ \text{kg/s}$, deaerator 1 MPa saturated ($v_f=0.001127\ \text{m}^3/\text{kg}$), discharge 19 MPa, $e_p=0.80$. $w_{p,s}=(0.001127)(19{,}000-1000)=20.29\ \text{kJ/kg}$ $W_{p,\text{in}}=(500\ \text{kg/s})(20.29\ \text{kJ/kg})/0.80=12{,}679\ \text{kW}\approx\boxed{12.7\ \text{MW}}$ (2.1 % of output)

## 4. Traps

1. **Inverted vacuum efficiency:** $e_v$ is actual over ideal vacuum ($\le 100\ \%$); above 100 % means the ratio was flipped.
2. **Vacuum is not absolute pressure:** Subtract vacuum from barometric pressure before entering steam tables.
3. **Wrong $P_{\text{sat}}$ lookup:** $P_{\text{sat}}$ comes from steam or condensate temperature; $P_{\text{total}} - P_{\text{sat}}$ is air partial pressure.
4. **Actual vs. isentropic exhaust:** Condenser heat balance uses actual exhaust enthalpy $h_s$, not $h_{2s}$.
5. **Tube ID vs. OD:** Flow area $a_t$ uses $d_i$; heat-transfer surface $A = N\pi d_o L$ uses $d_o$.
6. **Two-pass tube count:** Total tubes $N = \text{passes} \times n_{\text{per pass}}$; tube length divides $A$ by total tubes $N$.
7. **Wet-bulb approach:** Approach is $t_{\text{cold}} - t_{wb}$, never dry bulb; higher humidity raises $t_{wb}$ and condenser pressure.
8. **Pump efficiency direction:** Divide ideal work by $e_p$ ($w_p = w_{p,s}/e_p$), never multiply.
9. **Line pressure losses:** BFP discharge $P_2$ equals turbine inlet pressure plus feed-line, heater, economizer, boiler, and superheater losses.
10. **Two distinct pumps:** Condensate extraction pump feeds the deaerator; boiler feed pump takes saturated water from the elevated deaerator (for $\text{NPSH}_A$) to the boiler.

[^1]: Capote & Mandawe (p. 457) and Mallare Deck 2.5 (slide 46) print $(P_{\text{atm}} - P_{\text{sat}})/(P_{\text{atm}} - P_{\text{total}})$, which is inverted ($\ge 1$); Mallare's worked example (slides 48 to 49) uses actual over ideal vacuum.

[^2]: Source solution uses $h_1 = 1349.9\ \text{Btu/lb}$ and obtains 15,533 gpm, 11,048 ft², 4264 tubes, and 13.20 ft; IAPWS-IF97 gives $1347.9\ \text{Btu/lb}$ (under 0.3 % difference).
