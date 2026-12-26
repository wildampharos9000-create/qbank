---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Refrigerant controls & accessories"
drill: ref-expansion-devices-refrigerant
board-subject: PIPE
tags:
  - refrigeration-systems
  - reviewer
  - expansion-devices
  - refrigerant-controls
  - system-servicing
---

# Expansion Devices, Refrigerant Controls, Valves, and System Servicing - Reviewer

> [!abstract] What this lesson asks for
> - Compute flash-gas quality after isenthalpic throttling and subcooling reduction.
> - Solve AEV/TXV pressure balances, external-equalizer superheat shifts, and MOP fade-out mass.
> - Size capillary tube section length by momentum balance and match expansion devices to loads.
> - Distinguish cutouts, automatic pump-down, EPR vs. SPR/CPR regulators, and hermetic starting torque.
> - Apply ASHRAE 15 relief sizing, receiver/piping rules, commissioning steps, and troubleshooting.

Full treatment and derivations: [[Expansion Devices, Refrigerant Controls, Valves, and System Servicing]].

## 1. Terms

- **Flash gas:** Vapor formed during isenthalpic throttling ($h_4 = h_3$) when $h_{f3} > h_{f4}$; adds pressure drop without cooling.
- **Hand expansion valve:** Fixed manual needle valve; used only on bypasses or attended constant-load brine tanks.
- **Automatic expansion valve (AEV):** Holds evaporator pressure $p_0$ constant. Opens wider at low load, fitting only small, constant-load, critically charged DX units.
- **Thermostatic expansion valve (TXV):** Holds constant outlet superheat ($4^\circ\text{C}$ to $7^\circ\text{C}$) via a suction-line sensing bulb.
  - **External equalizer:** $1/4\text{-in}$ line from under the diaphragm to the suction pipe downstream of the bulb; needed when $\Delta p_{\text{coil}} > 0.14\text{ bar}$ ($2\text{ psi}$) or with a distributor.
  - **Cross-charged bulb:** Uses a fluid with a flatter $p$-$T$ slope to steady superheat over wide evaporating temperatures.
  - **Gas-charged (MOP) bulb:** Limited liquid charge that vaporizes completely at fade-out to cap suction pressure; bulb must stay colder than the valve head.
- **Electronic expansion valve (EEV):** Stepper/PWM valve with thermistor and pressure transducer; holds $2^\circ\text{C}$ to $4^\circ\text{C}$ superheat on inverter systems.
- **Float valves (flooded coils):** **Low-side floats** hold coil level, allow a receiver, and serve multiple coils. **High-side floats** drain the condenser, use no receiver, require a critical charge, and serve one coil only.
- **Capillary tube:** Fixed copper bore ($0.5$ to $2.25\text{ mm}$ ID, $0.5$ to $5\text{ m}$ long) for units $\le 10\text{ kW}$ ($3\text{ TR}$); two-phase Fanno flow, off-cycle equalization, critical charge.
- **Control differential:** Gap between cut-in and cut-out. Too narrow causes **short-cycling** (motor overheating and oil starvation).
- **Safety cutouts:** **HP cutout** stops on high head pressure (manual reset on large plants). **LP cutout** guards against charge loss/freeze-up or runs pump-down. **Oil-pressure switch** monitors $\Delta p_{\text{oil}} = p_{\text{oil}} - p_{\text{suct}}$ ($1.0$ to $2.0\text{ bar}$) after a $30$ to $120\text{ s}$ startup delay.
- **Automatic pump-down:** Thermostat closes the upright liquid-line solenoid; compressor pumps coil down to $0.05$ to $0.2\text{ bar g}$ until LP cutout stops it, preventing migration and slugging.

![[refrig-exp-03-pumpdown-and-controls.webp|420]]
*Automatic pump-down circuit (left) and LP/HP differential bands (right).*

- **EPR vs. SPR/CPR:** **EPR** senses upstream pressure to keep evaporator pressure up (prevents freeze-up; multi-temp coils). **SPR/CPR** senses downstream pressure to cap compressor suction during pull-down.
- **Single-phase hermetic motors:** **Split-phase (RSIR)** ($\phi \approx 30^\circ$ to $35^\circ$, low torque, capillary) vs. **capacitor-start (CSIR)** ($\phi \approx 90^\circ$, high torque, TXV). Starting relay disconnects near $75\%$ speed; shell **thermal overload** trips on high current or dome temperature.
- **Vessels and valves:** **Receiver** (max $90\%$ fill at $90^\circ\text{F}$ / $32.2^\circ\text{C}$); discharge **oil separator** (mandatory on NH$_3$); liquid-line **filter-drier** ahead of **sight glass** (clear = liquid; green = dry, yellow = wet); **suction accumulator** (catches slugs). **Service valves:** back-seated (run), mid-seated (gauge), front-seated (isolate). **King valve:** receiver outlet shutoff.

![[refrig-exp-04-accessories-and-piping.webp|420]]
*Commercial circuit: valves, vessels, TXV bulb, external equalizer, and piping.*

- **Piping, oil, and servicing:** Halocarbons use Type L/K copper (brazed under dry N$_2$) with mineral oil (R-22) or hygroscopic **POE/PAG** (HFCs); NH$_3$ uses steel pipe and mineral oil. **Crankcase heater** ($5^\circ\text{C}$ to $10^\circ\text{C}$ above ambient) stops startup oil foaming. Commission in order: dry N$_2$ pressure test, leak test (electronic; halide torch green/blue on Cl refrigerants; sulfur candle white smoke on NH$_3$), deep vacuum to $1$ to $2\text{ mm Hg}$ (Arora) or $\le 500\text{ microns}$ (modern), then vapor charge (low side, upright) or liquid charge (high side, compressor off; mandatory for zeotropic blends R-407C/R-404A/R-410A).

![[refrig-exp-05-vacuum-boiling-and-service-flow.webp|420]]
*Water boiling curve under vacuum (left) and five-step commissioning workflow (right).*

## 2. Formulas

**Throttling and flash gas** ($h$ in $\text{kJ/kg}$): $$h_4 = h_3 = h_{f3}, \qquad x_4 = \frac{h_3 - h_{f4}}{h_{g4} - h_{f4}} = \frac{h_3 - h_{f4}}{h_{fg4}}$$

**AEV and TXV balances** ($F$ in N; $p_0', p_{01}, p_{02}, f_{14}$ in bar or Pa; $V$ in $\text{m}^3$, $v_g$ in $\text{m}^3/\text{kg}$): $$F_7 + F_5 = F_0 + F_{14}, \qquad m = \frac{V}{v_g(p_{\text{fade}})}, \qquad \Delta T_{\text{sh}} = t_0' - t_{02}$$ $$p_0' = p_{02} + f_{14} \text{ (ext. eq.)}, \qquad p_0' = p_{02} + \Delta p_{\text{coil}} + f_{14} \text{ (int. eq.)}$$

![[refrig-exp-01-aev-txv-force-balance.webp|420]]
*AEV vs. TXV diaphragm balances (left) and coil-drop superheat shift (right).*

**Capillary momentum balance** ($G$ in $\text{kg}/(\text{s}\cdot\text{m}^2)$, $D$ in m, $\Delta p$ in Pa, $u_m=(u_i+u_{i+1})/2$, $Y=G/(2D)$): $$G = \frac{\dot{m}}{\pi D^2/4}, \qquad \Delta p = G(u_{i+1}-u_i) + \frac{G}{2D}f_m u_m \Delta L, \qquad \Delta L = \frac{2D[\Delta p - G(u_{i+1}-u_i)]}{G f_m u_m}$$

![[refrig-exp-02-capillary-fanno-profile.webp|420]]
*Velocity surge and friction vs. acceleration drop along a $2.66\text{ m}$ R-22 capillary tube.*

**Controls, motors, relief, and piping** ($V_p$ in $\text{m}^3$, $p$ in Pa; $D, L$ in m; $C$ in $\text{kg/s}$ air): $$\text{Diff} = |\text{Cut-in}-\text{Cut-out}|, \qquad \Delta p_{\text{oil}} = p_{\text{oil}} - p_{\text{suct}}, \qquad T \propto I_m I_a \sin\phi, \qquad T_{\text{req}} \approx \frac{1}{2}V_p(p_k - p_0)$$ $$C = f D L \quad (f_{\text{NH}_3}=0.041,; f_{\text{R-22/134a/404A}}=0.131,; f_{\text{R-410A/CO}_2}=0.204;\text{kg}/(\text{s}\cdot\text{m}^2))$$

- Lift subcooling: $\Delta T_{\text{sub,min}} = (\Delta p_{\text{static}} + \Delta p_{\text{fric}})(dT/dp)_{\text{sat}}$.
- Halocarbon suction oil return: $u_{\text{horiz}} \ge 3.8\text{ m/s}$ ($750\text{ fpm}$), $u_{\text{riser}} \ge 7.6\text{ m/s}$ ($1500\text{ fpm}$), pitch $\ge 1:200$.

## 3. Worked answers

**1. Flash-gas quality and subcooling** Given: (a) NH$_3$: $h_3=303.6$, $h_{f4}=190.4$, $h_{g4}=1445.6\text{ kJ/kg}$. (b) R-134a: $h_{3,\text{sat}}=108.25$, $h_{3,\text{sub}}=96.36$, $h_{f4}=38.55$, $h_{g4}=244.51\text{ kJ/kg}$.

- (a) $h_{fg4} = 1445.6-190.4 = 1255.20\text{ kJ/kg}$; $x_4 = (303.6-190.4)/1255.20 = \boxed{9.02\%}$
- (b) $h_{fg4} = 244.51-38.55 = 205.96\text{ kJ/kg}$
- $x_{\text{sat}} = (108.25-38.55)/205.96 = \boxed{33.84\%}$; $x_{\text{sub}} = (96.36-38.55)/205.96 = \boxed{28.07\%}$
- Reduction $= (0.3384-0.2807)/0.3384 \times 100\% = \boxed{17.06\%}$

**2. TXV superheat shift (Arora Ex. 8.1)** Given: R-134a TXV set $7^\circ\text{C}$ SH at $0^\circ\text{C}$ ($2.928\text{ bar}$ at $0^\circ\text{C}$, $3.748\text{ bar}$ at $7^\circ\text{C}$); $p_{01}=2.435\text{ bar}$, $\Delta p_{\text{coil}}=0.300\text{ bar}$, $p_{02}=2.135\text{ bar}$ ($t_{02}=-7.9^\circ\text{C}$).

- $f_{14} = 3.748-2.928 = \boxed{0.820\text{ bar}}$
- Int. eq.: $p_0' = 2.435+0.820 = 3.255\text{ bar} \implies t_0' = 2.47^\circ\text{C}$[^1]
- $\Delta T_{\text{sh,int}} = 2.47-(-7.9) = \boxed{10.37^\circ\text{C}}$
- Ext. eq.: $p_0' = 2.135+0.820 = 2.955\text{ bar} \implies t_0' = 0+(2.955-2.928)/(0.820/7) = 0.23^\circ\text{C}$
- $\Delta T_{\text{sh,ext}} = 0.23-(-7.9) = \boxed{8.13^\circ\text{C}}$

**3. Gas-charged TXV fade-out mass** Given: $V=15\text{ cm}^3$, $v_g=0.0582\text{ m}^3/\text{kg}$ at $3.50\text{ bar}$.

- $m = (15\times 10^{-6}\text{ m}^3)/(0.0582\text{ m}^3/\text{kg}) = 2.577\times 10^{-4}\text{ kg} = \boxed{0.2577\text{ g}}$

**4. Capillary tube length (Arora Ex. 8.2)** Given: R-22, $D=2.3\text{ mm}$, $\dot{m}=0.02417\text{ kg/s}$; section `k-1`: $\Delta p=3.212\text{ bar}$, $u_k=5.317$, $u_1=10.474\text{ m/s}$, $f_m=0.0200$.

- $A = \pi(0.0023\text{ m})^2/4 = 4.1548\times 10^{-6}\text{ m}^2$; $G = 0.02417/A = 5817.4\text{ kg}/(\text{s}\cdot\text{m}^2)$
- $\Delta p_A = 5817.4(10.474-5.317) = 0.300\text{ bar}$; $\Delta p_F = 3.212-0.300 = 2.912\times 10^5\text{ Pa}$
- $u_m = 7.896\text{ m/s}$; $Y = G/(2D) = 1.2647\times 10^6\text{ kg}/(\text{s}\cdot\text{m}^3)$
- $\Delta L_{k\text{-}1} = (2.912\times 10^5)/[(1.2647\times 10^6)(0.0200)(7.896)] = \boxed{1.458\text{ m}}$
- All 5 sections (`k-1` to `4-5`): $L = 1.458+0.762+0.312+0.111+0.016 = \boxed{2.66\text{ m}}$[^2]

**5. Single-phase starting torque (Arora Ex. 23.1)** Given: $V_p=5.48\text{ cm}^3$, R-12 ($13.61/1.24\text{ bar}$), $\phi_0=33.3^\circ \to 90^\circ$; R-134a ($14.92/1.0685$), R-152a ($13.32/0.9765\text{ bar}$).

- $T_{\text{R-12}} = \frac{1}{2}(5.48\times 10^{-6}\text{ m}^3)(13.61-1.24)\times 10^5\text{ Pa} = 3.389\text{ N}\cdot\text{m}$
- $T_{\text{new}} = 3.389(\sin 90^\circ/\sin 33.3^\circ) = \boxed{6.173\text{ N}\cdot\text{m}}$
- $T_{\text{R-134a}} = \frac{1}{2}(5.48\times 10^{-6})(14.92-1.0685)\times 10^5 = \boxed{3.795\text{ N}\cdot\text{m}}$ ($< 6.173$, starts)
- $T_{\text{R-152a}} = \frac{1}{2}(5.48\times 10^{-6})(13.32-0.9765)\times 10^5 = \boxed{3.382\text{ N}\cdot\text{m}}$ ($< 6.173$, starts)

**6. ASHRAE 15 relief and liquid-line lift** Given: (a) NH$_3$, $D=29.53\text{ in}$, $L=39.37\text{ in}$, $f=0.041\text{ kg}/(\text{s}\cdot\text{m}^2)$. (b) R-22 $10\text{ m}$ lift ($0.1275\text{ bar}/1.11\text{ m}$), $40\text{ m}$ eq. length ($0.05\text{ bar}/100\text{ m}$), slope $0.9^\circ\text{C}/0.20\text{ bar}$.

- (a) $D=0.7501\text{ m}$, $L=1.0000\text{ m}$; $C=(0.041)(0.7501)(1.0000)=\boxed{0.03075\text{ kg/s}}=\boxed{110.71\text{ kg/h}}$
- (b) $\Delta p_{\text{tot}} = \frac{10}{1.11}(0.1275) + \frac{40}{100}(0.05) = 1.149+0.020 = 1.169\text{ bar}$
- $\Delta T_{\text{sub,min}} = 1.169\text{ bar}\times (0.9^\circ\text{C}/0.20\text{ bar}) = \boxed{5.26^\circ\text{C}}$

## 4. Traps

- **Isentropic throttling:** Expansion is constant-enthalpy ($h_4=h_3$), never isentropic.
- **AEV vs. TXV at low load:** AEV opens at low load (floodback); TXV closes at low load.
- **External equalizer tap:** Tap downstream of the bulb, never upstream (bleed chills the bulb).
- **TXV superheat reference:** Subtract exit $t_{02}$, not inlet $t_{01}$.
- **Capillary pressure units:** Convert $\Delta p$ from bar to Pa ($\times 10^5$) before subtracting $G\Delta u$.
- **EPR vs. SPR/CPR:** EPR holds upstream evaporator pressure up; SPR/CPR holds downstream suction pressure down.
- **Float charge rules:** High-side float needs a critical charge and one coil; low-side float allows a receiver and multiple coils.
- **Pressure testing:** Never use oxygen (explodes with oil) or shop air (moisture); use dry N$_2$ with a regulator.
- **Vacuum shutdown:** Close the isolation valve before switching off the pump, or pump oil sucks into the loop.
- **Pump-down stop:** Stop at $+1$ to $+2\text{ psig}$, never in a vacuum, so opening fittings cannot draw moist air in.
- **Ammonia and halide torch:** Never use copper/brass on NH$_3$. Halide torches detect chlorine only and miss R-134a.
- **Zeotropic blends and POE oil:** Charge R-407C/R-404A/R-410A as liquid (never into a running suction port). Keep POE/PAG sealed against moisture.
- **Sight-glass bubbles:** Clogged filter-driers (frost across drier) or under-subcooled vertical lifts also flash liquid without undercharge.

![[refrig-exp-06-troubleshooting-matrix.webp|420]]
*Four-quadrant troubleshooting matrix mapping gauge pressures against superheat, subcooling, and sight glass.*

[^1]: Arora (3rd ed., Ex. 8.1, p. 308) reads $t_0'=2.47^\circ\text{C}$ from his R-134a table; linear interpolation gives $2.79^\circ\text{C}$.

[^2]: Recomputed from Arora Table 8.2-8.3 ($L=2.659\text{ m}$); Arora (Ex. 8.2, p. 316-317) prints $2.466\text{ m}$ due to rounded $\Delta p_A=0.328\text{ bar}$ and $u_m=7.82\text{ m/s}$ in `k-1`.
