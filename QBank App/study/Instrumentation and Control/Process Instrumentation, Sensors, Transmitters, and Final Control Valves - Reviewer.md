---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Control Engineering
topic: "Modeling, stability & PID controllers"
drill: ctrl-process-instrumentation-sensors
board-subject: PIPE
tags:
  - control-engineering
  - process-instrumentation
  - pipe
  - reviewer
---

# Process Instrumentation, Sensors, Transmitters, and Final Control Valves - Reviewer

> [!abstract] What this lesson asks for
> - Decode ANSI/ISA-5.1 instrument tags, mounting bubbles, and signal line styles on a P&ID.
> - Compute range, span, turndown, RSS loop uncertainty, and first-order sensor step response with dead time.
> - Select thermocouples (Types J, K, E, T, S/R), apply cold-junction compensation, and compare 2-, 3-, and 4-wire Pt100 RTD circuits.
> - Set up dry-leg (zero elevation) and wet-leg (zero suppression) hydrostatic DP level calibrations.
> - Apply square-root scaling to DP flowmeters and pick modern flowmeters (magmeter, Coriolis, vortex, ultrasonic, thermal mass, turbine/PD) by fluid physics.
> - Check 2-wire 4 to 20 mA loop compliance resistance, HART limits, and 3 to 15 psig pneumatic scaling.
> - Select control valve fail-safe action (FC/ATO, FO/ATC, FL), size liquid valves ($C_v$, $K_v$, authority $N$, installed flow), and check for cavitation, flashing, and choked flow.

Full treatment, derivations and every worked step: [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves]].

## 1. Terms

- **ISA-5.1 tag:** First letter gives the measured variable (`T` temperature, `P` pressure, `F` flow, `L` level, `A` analysis); succeeding letters give the function (`E` element, `T` transmitter, `I` indicator, `C` controller, `Y` relay or I/P converter, `V` valve, `S` switch). Plain circle = field-mounted; circle with one horizontal line = control-room panel; circle inside a square with a line = shared DCS/PLC display. Dashed line = electrical signal; solid line with `//` = pneumatic air; `o-o-o` = data link.
- **Range, span, and turndown:** Range is $[\text{LRV}, \text{URV}]$; span is $\text{URV} - \text{LRV}$; turndown (rangeability) is $Q_{\max}/Q_{\min}$ over which stated accuracy holds.
- **Accuracy vs. precision:** Accuracy is closeness to the true value ($\pm\%$ of span or reading). Precision (repeatability) is how tightly repeated readings cluster under steady input.
- **Hysteresis and deadband:** Hysteresis is the largest output difference at the same input approached upscale versus downscale. Deadband is the largest input change causing zero output change.
- **Time constant ($\tau$) and dead time ($\theta$):** $\tau = R_{\text{th}} C_{\text{th}}$ governs how fast a sensor responds after thermal lag; $\theta$ is the flat delay before the reading starts to move.
- **Cold-junction compensation (CJC):** Adding the reference-junction EMF at terminal temperature $T_{\text{ref}}$ so the thermocouple reading references $0\ {}^\circ\text{C}$. Use matched extension-grade wire back to the transmitter, never plain copper.
- **RTD wiring:** 2-wire adds both lead resistances ($2R_L$) in series. 3-wire (industrial standard) puts two matched leads in adjacent Wheatstone bridge arms so cable resistance cancels. 4-wire drives constant excitation on two outer leads and senses voltage on two inner high-impedance leads, cancelling unequal lead resistance.
- **Thermowell and pyrometers:** A thermowell lets crews replace a probe without draining the line, but raises $\tau$ and requires taper/stepping (ASME PTC 19.3 TW) against vortex wake vibration. Two-color (ratio) pyrometers cancel emissivity ($\varepsilon$) and light dust/smoke loss.
- **Pressure references:** Gauge ($P_g$) references local atmosphere; absolute ($P_{\text{abs}} = P_g + P_{\text{atm}}$) references sealed vacuum; differential ($\Delta P = P_{\text{HP}} - P_{\text{LP}}$) compares two taps. Use a water-filled pigtail siphon before a Bourdon gauge on live steam.
- **Dry-leg vs. wet-leg DP level:** Mounting a DP transmitter $d$ below the bottom tap fills the HP leg and produces positive LRV (**zero elevation**). A condensing pot filling the LP leg to $H_{\text{wet}}$ makes $\Delta P$ negative across the span (**zero suppression**).
- **Modern flowmeters:** Electromagnetic (Faraday's law, conductive liquids $\ge 5\ \mu\text{S/cm}$, zero drop); Coriolis (direct mass flow and density, any fluid); Vortex (steam and gases, $Re > 10{,}000$); Ultrasonic transit-time (clean fluids, clamp-on; use Doppler for dirty slurries); Thermal mass (low-pressure gases); Turbine/PD (clean fuels / viscous oils).
- **Live zero, HART, and IS:** 4 mA (and 3 psig) marks $0\%$ process value while 0 mA (or 0 psig) flags a broken wire or tube. HART superimposes Bell 202 FSK ($1200/2200\text{ Hz}$, $\pm 0.5\text{ mA}$) onto 4 to 20 mA and needs $R_{\text{total}} \ge 250\ \Omega$. Intrinsic safety (IS) barriers limit loop energy in hazardous zones.
- **Control valve hardware:** Globe valves give precise throttling and tight shutoff; V-notch ball handles slurries; butterfly handles large ducts ($15^\circ\text{ to }65^\circ$ opening); diaphragm/pinch isolates corrosives. A **valve positioner** runs a fast stem-feedback loop to beat packing friction and enables split-range control.
- **Fail-safe action:** **Fail-Closed / Air-to-Open (FC/ATO)** closes on air/power loss (fuel, steam, hazardous reagents). **Fail-Open / Air-to-Close (FO/ATC)** opens on loss (cooling water, bypass, emergency relief). **Fail-Last (FL)** freezes in place.
- **Cavitation vs. flashing:** In **cavitation**, $P_{vc} < P_v < P_2$, so vapor bubbles collapse downstream and pit the trim. In **flashing**, $P_{vc} < P_2 < P_v$, so bubbles persist as a two-phase jet.

![[ce-inst-01-isa-loop-and-lag.webp|420]]
*ISA-5.1 P&ID temperature loop 101 and first-order sensor step response with $\theta = 2\text{ s}$ and $\tau = 8\text{ s}$.*

![[ce-inst-02-temp-sensors-and-rtd-bridge.webp|420]]
*Seebeck EMF curves for thermocouple types E, J, K, T, and S, and 3-wire Pt100 Wheatstone bridge lead cancellation.*

![[ce-inst-03-dp-level-wet-vs-dry-leg.webp|420]]
*Hydrostatic DP level: dry-leg zero elevation (positive LRV) versus wet-leg condensing-pot zero suppression (negative LRV).*

## 2. Formulas

**Signal scaling, uncertainty, and dynamics** $$\text{Span} = \text{URV} - \text{LRV}, \qquad X = \text{LRV} + \frac{I - 4}{16}(\text{URV} - \text{LRV}) = \text{LRV} + \frac{P_{\text{air}} - 3}{12}(\text{URV} - \text{LRV})$$ Here $I$ is loop current ($\text{mA}$) and $P_{\text{air}}$ is pneumatic pressure ($\text{psig}$, $3\text{ to }15\text{ psig} \equiv 20\text{ to }100\text{ kPa}$). $$e_{\text{RSS}} = \sqrt{e_1^2 + e_2^2 + \dots + e_n^2}, \qquad e_{\text{wc}} = |e_1| + |e_2| + \dots + |e_n|$$ Errors $e_i$ must share the same units. $$T(t) = T_0 + (T_f - T_0)\left(1 - e^{-(t - \theta)/\tau}\right) \qquad (t \ge \theta)$$ Step completion after $\theta$: $63.2\%$ at $1\tau$, $86.5\%$ at $2\tau$, $95.0\%$ at $3\tau$, $99.3\%$ at $5\tau$.

**Temperature** $$E(T_h, 0\ {}^\circ\text{C}) = E_{\text{meas}}(T_h, T_{\text{ref}}) + E(T_{\text{ref}}, 0\ {}^\circ\text{C})$$ $$R(T) = R_0,[1 + \alpha(T - T_0)]$$ For IEC 60751 Pt100: $R_0 = 100.0\ \Omega$, $T_0 = 0\ {}^\circ\text{C}$, $\alpha = 0.00385\ /{}^\circ\text{C}$ ($0.385\ \Omega/{}^\circ\text{C}$).

**Hydrostatic DP level and DP flow** $$\Delta P = P_{\text{HP}} - P_{\text{LP}} = \rho_w g,(SG_p,h + SG_p,d - SG_w,H_{\text{wet}})$$ Here $\rho_w = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$, heights in $\text{m}$, $\Delta P$ in $\text{Pa}$ ($\div 1000$ for $\text{kPa}$). $$\frac{Q}{Q_{\max}} = \sqrt{\frac{\Delta P}{\Delta P_{\max}}} \qquad \Longleftrightarrow \qquad \frac{\Delta P}{\Delta P_{\max}} = \left(\frac{Q}{Q_{\max}}\right)^2$$ Typical DP flowmeter permanent loss: orifice $60\%\text{ to }70\%$, nozzle $35\%\text{ to }50\%$, Venturi $10\%\text{ to }15\%$.

![[ce-inst-04-dp-flow-sqrt-and-pressure-recovery.webp|420]]
*DP flow square-root curve showing poor low-flow sensitivity below 25% flow, and static pressure recovery for orifice vs. Venturi.*

**2-wire 4 to 20 mA loop compliance** $$R_{\text{loop,total}} \le R_{\max} = \frac{V_s - V_{\min}}{0.020\text{ A}}, \qquad V_{\text{tx}} = V_s - I_{\max} R_{\text{loop,total}}$$ PLC $250\ \Omega$ shunt maps $4\text{ to }20\text{ mA}$ to $1.0\text{ to }5.0\text{ V DC}$. HART requires $R_{\text{loop,total}} \ge 250\ \Omega$.

![[ce-inst-05-4-20ma-loop-compliance.webp|420]]
*Series 2-wire 4 to 20 mA DC loop with $250\ \Omega$ PLC/HART load, and loop compliance envelope $R_{\max}(V_s)$.*

**Control valve sizing, authority, and choking (ANSI/ISA-75.01.01)** $$C_v = Q\sqrt{\frac{SG}{\Delta P}}, \qquad K_v = 0.865,C_v, \qquad N = \frac{\Delta P_{v,\text{full}}}{\Delta P_{v,\text{full}} + \Delta P_{\text{line,full}}}$$ $C_v$ uses $Q$ in $\text{gpm}$ and $\Delta P$ in $\text{psi}$; $K_v$ uses $Q$ in $\text{m}^3/\text{h}$ and $\Delta P$ in $\text{bar}$. Target $0.25 \le N \le 0.50$. $$f_{\text{inst}}(x) = \frac{1}{\sqrt{1 + N\left(f(x)^{-2} - 1\right)}}$$ Inherent curves: linear $f(x) = x$, quick-opening $f(x) = \sqrt{x}$, equal-percentage $f(x) = R^{x-1}$ ($R = 30\text{ to }50$). $$\Delta P_{\text{choked}} = F_L^2,(P_1 - F_F,P_v), \qquad F_F = 0.96 - 0.28\sqrt{\frac{P_v}{P_c}}$$ All pressures ($P_1, P_v, P_c$) must be **absolute**. For water, $P_c = 3206\text{ psia}$ ($22.06\text{ MPa}$). If $\Delta P_{\text{actual}} \ge \Delta P_{\text{choked}}$, use $\Delta P_{\text{choked}}$ in $Q_{\max} = C_v\sqrt{\Delta P_{\text{choked}}/SG}$.

![[ce-inst-07-valve-characteristics-and-cavitation.webp|420]]
*Inherent vs. installed flow characteristics at $N = 0.25$, and valve static pressure profile for normal, cavitation, and flashing flow.*

## 3. Worked answers

**1. Loop uncertainty and thermowell lag** Given: range $0\text{ to }200\ {}^\circ\text{C}$, errors $\pm 0.5\%, \pm 0.2\%, \pm 0.1\%$ of span; $\theta = 2.0\text{ s}$, $\tau = 8.0\text{ s}$; step $60\text{ to }140\ {}^\circ\text{C}$.

- $e_s = 1.00\ {}^\circ\text{C}$, $e_{\text{tx}} = 0.40\ {}^\circ\text{C}$, $e_{\text{PLC}} = 0.20\ {}^\circ\text{C}$.
- $e_{\text{RSS}} = \sqrt{1.00^2 + 0.40^2 + 0.20^2}\ {}^\circ\text{C} = \boxed{1.10\ {}^\circ\text{C}}$, $e_{\text{wc}} = \boxed{1.60\ {}^\circ\text{C}}$.
- $T(10.0\text{ s}) = 60 + 80(1 - e^{-(10.0 - 2.0)/8.0}) = \boxed{110.6\ {}^\circ\text{C}}$.
- $t(136.0\ {}^\circ\text{C}) = 2.0 - 8.0\ln(1 - 76/80) = \boxed{26.0\text{ s}}$.

**2. Type K CJC and 2-wire Pt100 error** Given: Type K, $E_{\text{meas}} = 15.16\text{ mV}$, $T_{\text{ref}} = 30\ {}^\circ\text{C}$, $E(30,0) = 1.203\text{ mV}$, $S = 0.0410\text{ mV}/{}^\circ\text{C}$; Pt100 at $150.0\ {}^\circ\text{C}$, $R_L = 0.77\ \Omega/\text{lead}$.

- $E(T_h, 0) = 15.16 + 1.203 = 16.363\text{ mV}$.
- $T_h = 16.363 / 0.0410 = \boxed{399.1\ {}^\circ\text{C}}$.
- $R_{\text{true}} = 100.0[1 + 0.00385(150.0)] = 157.750\ \Omega$.
- $R_{\text{2-wire}} = 157.750 + 2(0.77) = 159.290\ \Omega$.
- $T_{\text{2-wire}} = (159.290/100.0 - 1)/0.00385 = \boxed{154.00\ {}^\circ\text{C}}$ ($\boxed{+4.00\ {}^\circ\text{C}}$ error; 3-wire error $= \boxed{0\ {}^\circ\text{C}}$).

**3. Wet-leg DP level on a steam drum** Given: $H = 1.50\text{ m}$, $SG_p = 0.85$, $H_{\text{wet}} = 1.80\text{ m}$, $SG_w = 1.00$, $\rho_w = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$; $\Delta P = -10.50\text{ kPa}$.

- $\text{LRV} = 9.81[(0.85)(0) - (1.00)(1.80)] = \boxed{-17.66\text{ kPa}}$.
- $\text{URV} = 9.81[(0.85)(1.50) - (1.00)(1.80)] = \boxed{-5.15\text{ kPa}}$.
- $\text{Span} = -5.150 - (-17.658) = \boxed{12.51\text{ kPa}}$.
- $h = (-10.50 - (-17.658))/(9.81 \times 0.85) = \boxed{0.858\text{ m}}$ ($\boxed{57.2\%}$).
- $I = 4 + 16(0.5723) = \boxed{13.16\text{ mA}}$.

**4. Orifice DP flow scaling** Given: $Q_{\max} = 120.0\text{ m}^3/\text{h}$, $\Delta P_{\max} = 25.0\text{ kPa}$, $\Delta P = 9.0\text{ kPa}$.

- $Q = 120.0\sqrt{9.0/25.0} = \boxed{72.0\text{ m}^3/\text{h}}$.
- $I_{\text{DP-lin}} = 4 + 16(9.0/25.0) = \boxed{9.76\text{ mA}}$; $I_{\text{flow-lin}} = 4 + 16(72.0/120.0) = \boxed{13.60\text{ mA}}$.
- $\Delta P_{25\%} = 25.0(0.25)^2 = \boxed{1.56\text{ kPa}}$ ($6.25\%$ of full scale).

**5. 2-wire HART loop compliance and scaling** Given: $0\text{ to }1600\text{ kPa}$, $V_s = 24.0\text{ V}$, $V_{\min} = 12.0\text{ V}$, $R_{\text{wire}} = 45\ \Omega$, $R_{\text{PLC}} = 250\ \Omega$, $R_{\text{ind}} = 150\ \Omega$.

- $R_{\max} = (24.0 - 12.0)/0.020 = \boxed{600.0\ \Omega}$.
- $R_{\text{total}} = 45 + 250 + 150 = \boxed{445.0\ \Omega}$ ($250 \le 445 \le 600\ \Omega$, OK).
- $V_{\text{tx}} = 24.0 - 0.020(445.0) = \boxed{15.10\text{ V}} \ge 12.0\text{ V}$.
- $P(13.6\text{ mA}) = 0 + \frac{13.6 - 4.0}{16.0}(1600) = \boxed{960.0\text{ kPa}}$.

**6. Liquid valve $C_v$, $K_v$, authority, and installed flow** Given: $Q = 180\text{ gpm}$, $SG = 1.00$, $\Delta P_{\text{total}} = 40.0\text{ psi}$, $\Delta P_{\text{line}} = 28.0\text{ psi}$, equal-% $R = 50$, lift $x = 0.50$.

- $\Delta P_v = 40.0 - 28.0 = \boxed{12.0\text{ psi}}$, $N = 12.0/40.0 = \boxed{0.30}$.
- $C_v = 180\sqrt{1.00/12.0} = \boxed{52.0}$, $K_v = 0.865(51.96) = \boxed{45.0}$.
- $f_{\text{eq}}(0.50) = 50^{-0.50} = 0.1414$; $f_{\text{inst}} = [1 + 0.30(0.1414^{-2} - 1)]^{-1/2} = \boxed{0.252\ (25.2\%)}$.
- Linear valve at $x = 0.50$: $f_{\text{inst,lin}} = [1 + 0.30(0.50^{-2} - 1)]^{-1/2} = \boxed{0.725\ (72.5\%)}$.

**7. Choked-flow and cavitation check** Given: $C_v = 45.0$, $F_L = 0.72$, $SG = 0.92$, $P_v = 67.0\text{ psia}$, $P_c = 3206\text{ psia}$, $P_1 = 220.0\text{ psia}$, $P_2 = 90.0\text{ psia}$.

- $F_F = 0.96 - 0.28\sqrt{67.0/3206} = 0.9195$.
- $\Delta P_{\text{choked}} = (0.72)^2[220.0 - (0.9195)(67.0)] = \boxed{82.11\text{ psi}}$.
- $\Delta P_{\text{actual}} = 220.0 - 90.0 = 130.0\text{ psi} > 82.11\text{ psi}$ $\implies$ **choked**; $P_2 > P_v$ $\implies$ **cavitation**.
- $Q_{\max} = 45.0\sqrt{82.11/0.92} = \boxed{425.1\text{ gpm}}$ (ignoring choking gives $534.9\text{ gpm}$, $+25.8\%$ too high).

## 4. Traps

1. **Omitting Cold-Junction Compensation:** Dividing raw thermocouple mV by sensitivity assumes a $0\ {}^\circ\text{C}$ terminal block, under-reading by room temperature ($25\text{ to }35\ {}^\circ\text{C}$).
2. **Double square-root extraction (or none):** Enabling square-root extraction in both the DP transmitter and the PLC takes the fourth root of $\Delta P$; disabling both makes $50\%$ flow read $25\%$ signal.
3. **Gauge pressure in choked-flow equations:** Plugging $\text{psig}$ into $P_1 - F_F P_v$ or $P_v/P_c$ breaks both $F_F$ and $\Delta P_{\text{choked}}$. Convert to absolute pressure first.
4. **Picking a magmeter for oil or steam:** Magmeters need conductive liquid ($\ge 5\ \mu\text{S/cm}$); they read zero on hydrocarbons, condensate, air, and steam.
5. **Swapping fail-safe valve action:** Steam and fuel valves must be **FC/ATO**; exothermic cooling-water valves must be **FO/ATC**.
6. **2-wire Pt100 on long runs:** Cable resistance shifts the reading several ${}^\circ\text{C}$ high. Use 3-wire or 4-wire RTDs.
7. **Forgetting loop limits:** Total 4 to 20 mA resistance above $R_{\max}$ clips $20\text{ mA}$; resistance below $250\ \Omega$ blocks HART communication.
