---
type: drill-set
generated: drill_to_md
drill: ctrl-process-instrumentation-sensors
area: Power and Industrial Plant Engineering (PIPE)
subject: Instrumentation and Control
semester: 4th Year - 1st Semester
topic: "Process Instrumentation, Sensors, Transmitters, and Final Control Valves"
companion: "[[Process Instrumentation, Sensors, Transmitters, and Final Control Valves - Reviewer]]"
tags:
  - drill
---
# Process Instrumentation, Sensors, Transmitters, and Final Control Valves - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Process Instrumentation, Sensors, Transmitters, and Final Control Valves - Reviewer]].

## Formulas from memory

> [!question]- PIF1. Span, turndown ratio (rangeability), and root-sum-square (RSS) loop uncertainty for $n$ independent instruments
> $$\text{Span} = \text{URV} - \text{LRV}, \qquad \text{Turndown} = \frac{Q_{\max}}{Q_{\min}}, \qquad e_{\text{RSS}} = \sqrt{e_1^2 + e_2^2 + \dots + e_n^2}$$ with all component errors $e_i$ in the same units.

> [!question]- PIF2. First-order sensor step response $T(t)$ with dead time $\theta$ and time constant $\tau$, plus the $1\tau$ and $3\tau$ completion percentages
> $$T(t) = T_0 + (T_f - T_0)\left(1 - e^{-(t - \theta)/\tau}\right) \quad (t \ge \theta)$$ with $T(t) = T_0$ for $0 \le t < \theta$; the response completes $63.2\%$ at $1\tau$, $86.5\%$ at $2\tau$, $95.0\%$ at $3\tau$, and $99.3\%$ at $5\tau$.

> [!question]- PIF3. Thermocouple cold-junction compensation (Law of Intermediate Temperatures) referencing $0\ {}^\circ\text{C}$
> $$E(T_h, 0\ {}^\circ\text{C}) = E_{\text{measured}}(T_h, T_{\text{ref}}) + E_{\text{table}}(T_{\text{ref}}, 0\ {}^\circ\text{C})$$ with all EMFs in mV.

> [!question]- PIF4. Linear Pt100 RTD resistance-temperature equation and IEC 60751 standard values for $R_0$ and $\alpha$
> $$R(T) = R_0\,[1 + \alpha(T - T_0)]$$ with $R_0 = 100.0\ \Omega$ at $T_0 = 0\ {}^\circ\text{C}$ and $\alpha = 0.00385\ /{}^\circ\text{C}$ (sensitivity $0.385\ \Omega/{}^\circ\text{C}$).

> [!question]- PIF5. General hydrostatic DP level equation covering dry-leg zero elevation ($d$) and wet-leg zero suppression ($H_{\text{wet}}$)
> $$\Delta P = P_{\text{HP}} - P_{\text{LP}} = \rho_w g\,(SG_p\,h + SG_p\,d - SG_w\,H_{\text{wet}})$$ in Pa (divide by $1000$ for kPa), where $h$ is liquid height above the bottom tap.

> [!question]- PIF6. Square-root scaling relation for differential-pressure (DP) flowmeters (orifice, nozzle, Venturi)
> $$\frac{Q}{Q_{\max}} = \sqrt{\frac{\Delta P}{\Delta P_{\max}}} \qquad \Longleftrightarrow \qquad \frac{\Delta P}{\Delta P_{\max}} = \left(\frac{Q}{Q_{\max}}\right)^2$$

> [!question]- PIF7. Linear scaling formulas for $4\text{ to }20\text{ mA}$ DC electronic loops and $3\text{ to }15\text{ psig}$ pneumatic loops
> $$X = \text{LRV} + \frac{I - 4}{16}(\text{URV} - \text{LRV}), \qquad X = \text{LRV} + \frac{P_{\text{air}} - 3}{12}(\text{URV} - \text{LRV})$$ with $I$ in mA and $P_{\text{air}}$ in psig ($20\text{ to }100\text{ kPa}$).

> [!question]- PIF8. Maximum loop compliance resistance $R_{\max}$ for a 2-wire $4\text{ to }20\text{ mA}$ transmitter and the minimum loop resistance required for HART
> $$R_{\text{loop,total}} \le R_{\max} = \frac{V_s - V_{\min}}{0.020\text{ A}}$$ in $\Omega$, and HART communication requires $R_{\text{loop,total}} \ge 250\ \Omega$.

> [!question]- PIF9. ANSI/ISA-75.01.01 liquid control valve sizing equations for $C_v$ and $K_v$ and the conversion factor between them
> $$C_v = Q\sqrt{\frac{SG}{\Delta P}} \text{ (gpm, psi)}, \qquad K_v = Q\sqrt{\frac{SG}{\Delta P}} \text{ (m}^3\text{/h, bar)}, \qquad K_v = 0.865\,C_v \; (C_v = 1.156\,K_v)$$

> [!question]- PIF10. Control valve authority $N$ and its recommended design window
> $$N = \frac{\Delta P_{v,\text{full}}}{\Delta P_{v,\text{full}} + \Delta P_{\text{line,full}}} = \frac{\Delta P_{v,\text{full}}}{\Delta P_{\text{total}}}$$ with a typical good-design window of $0.25 \le N \le 0.50$.

> [!question]- PIF11. Inherent equal-percentage valve characteristic $f(x)$ and installed flow characteristic $f_{\text{inst}}(x)$ in terms of authority $N$
> $$f(x) = R^{x - 1}, \qquad f_{\text{inst}}(x) = \frac{Q(x)}{Q_{\max}} = \frac{1}{\sqrt{1 + N\left(\frac{1}{f(x)^2} - 1\right)}}$$ where $x \in [0, 1]$ is fractional lift and $R$ is valve rangeability.

> [!question]- PIF12. Choked liquid pressure drop $\Delta P_{\text{choked}}$ and liquid critical pressure ratio factor $F_F$ (ANSI/ISA-75.01.01)
> $$\Delta P_{\text{choked}} = F_L^2\,(P_1 - F_F\,P_v), \qquad F_F = 0.96 - 0.28\sqrt{\frac{P_v}{P_c}}$$ with $P_1, P_v, P_c$ all in absolute pressure units ($P_c = 3206\text{ psia}$ or $22.06\text{ MPa}$ for water).


## Problems with fresh numbers

### PIP1

A heat-exchanger outlet temperature loop is calibrated for $0\text{ to }250\ {}^\circ\text{C}$. Component accuracies (all as $\%$ of span) are: Pt100 sensor $\pm 0.80\%$, transmitter $\pm 0.20\%$, and PLC input card $\pm 0.10\%$. The thermowell sensor has dead time $\theta = 3.5\text{ s}$ and time constant $\tau = 13.0\text{ s}$. At $t = 0$, fluid temperature steps from $30\ {}^\circ\text{C}$ to $90\ {}^\circ\text{C}$.

> [!question]- Part 1. Compute the overall RSS loop uncertainty $e_{\text{RSS}}$ and worst-case uncertainty $e_{\text{wc}}$ in ${}^\circ\text{C}$.
> **Hint**
>
> Convert each $\pm\%$ of span to ${}^\circ\text{C}$, then take $\sqrt{e_1^2 + e_2^2 + e_3^2}$ and $e_1 + e_2 + e_3$.
>
> **Work**
>
> $e_s = 2.000\ {}^\circ\text{C},\; e_t = 0.500\ {}^\circ\text{C},\; e_p = 0.250\ {}^\circ\text{C}$; $e_{\text{RSS}} = \sqrt{ 2.000^2 + 0.500^2 + 0.250^2 } = 2.077\ {}^\circ\text{C}$; $e_{\text{wc}} = 2.75\ {}^\circ\text{C}$.
>
> **Answer:** $e_RSS = 2.077$ °C; $e_wc = 2.750$ °C

> [!question]- Part 2. Find the indicated temperature at $t = 19.5\text{ s}$.
> **Hint**
>
> $T(t) = T_0 + (T_f - T_0)(1 - e^{-(t - \theta)/\tau})$ for $t \ge \theta$.
>
> **Work**
>
> $T(19.5) = 30 + (90 - 30)(1 - e^{-(19.5 - 3.5)/13.0 }) = 72.48\ {}^\circ\text{C}$.
>
> **Answer:** $T(t) = 72.48$ °C

> [!question]- Part 3. Find the time $t$ required for the indicated temperature to reach $78.0\ {}^\circ\text{C}$.
> **Hint**
>
> Solve $t = \theta - \tau \ln\!\left(1 - \frac{T - T_0}{T_f - T_0}\right)$.
>
> **Work**
>
> $t = 3.5 - (13.0)\ln\!\left(1 - \frac{ 78.0 - 30 }{ 90 - 30 }\right) = 24.42\text{ s}$.
>
> **Answer:** $t = 24.42$ s

### PIP2

(1) A Type K thermocouple produces a measured EMF of $14.80\text{ mV}$ at a terminal block whose $0\ {}^\circ\text{C}$-referenced EMF is $E_{\text{ref}} = 0.850\text{ mV}$. Take average sensitivity $S = 41.0\ \mu\text{V}/{}^\circ\text{C}$. (2) Separately, a Pt100 RTD ($R_0 = 100.0\ \Omega$, $\alpha = 0.00385\ /{}^\circ\text{C}$) measures a feedwater line at $180.0\ {}^\circ\text{C}$ through a 2-wire cable with resistance $R_L = 0.50\ \Omega$ per conductor.

> [!question]- Part 1. Find the cold-junction-compensated EMF $E_{\text{total}}$ (in mV) and the estimated hot-junction temperature $T_h$ (in ${}^\circ\text{C}$).
> **Hint**
>
> Add $E_{\text{ref}}$ to $E_{\text{meas}}$, then divide by $S$ in $\text{mV}/{}^\circ\text{C}$.
>
> **Work**
>
> $E_{\text{total}} = 14.80 + 0.850 = 15.650\text{ mV}$; $T_h = 15.650 / (41.0 \times 10^{-3}) = 381.7\ {}^\circ\text{C}$.
>
> **Answer:** $E_total = 15.650$ mV; $T_h = 381.7$ °C

> [!question]- Part 2. Find the true Pt100 resistance $R_{\text{true}}$, the 2-wire indicated temperature $T_{\text{2-wire}}$, and the 2-wire temperature error $\Delta T_{\text{error}}$.
> **Hint**
>
> $R_{\text{2-wire}} = R_{\text{true}} + 2R_L$ and $\Delta T_{\text{error}} = 2R_L / (R_0\alpha)$.
>
> **Work**
>
> $R_{\text{true}} = 100[1 + 0.00385(180.0)] = 169.30\ \Omega$; $R_{\text{2-wire}} = 170.30\ \Omega \implies T_{\text{2-wire}} = 182.60\ {}^\circ\text{C}$; $\Delta T_{\text{error}} = +2.60\ {}^\circ\text{C}$.
>
> **Answer:** $R_true = 169.30$ ohm; $T_2-wire = 182.60$ °C; $dT_error = 2.597$ °C

### PIP3

A boiler steam drum has level taps spaced $H = 2.30\text{ m}$ apart with hot boiler water of specific gravity $SG_p = 0.84$. A condensing pot keeps the LP wet leg full of cool condensate ($SG_w = 1.00$) over a vertical height $H_{\text{wet}} = 2.90\text{ m}$ down to the DP transmitter at the bottom tap elevation. Take $\rho_w = 1000\text{ kg/m}^3$ and $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Calculate the calibrated LRV (at $h = 0$), URV (at $h = 2.30\text{ m}$), and Span in kPa.
> **Hint**
>
> $\Delta P(h) = \rho_w g(SG_p h - SG_w H_{\text{wet}})/1000$ in kPa; both LRV and URV are negative.
>
> **Work**
>
> $\text{LRV} = 9.81(-2.90) = -28.45\text{ kPa}$; $\text{URV} = 9.81[(0.84)(2.30) - 2.90] = -9.50\text{ kPa}$; $\text{Span} = -9.50 - (-28.45) = 18.95\text{ kPa}$.
>
> **Answer:** $LRV = -28.45$ kPa; $URV = -9.496$ kPa; $Span = 18.95$ kPa

> [!question]- Part 2. When the transmitter senses $\Delta P = -20.87\text{ kPa}$, determine the drum water level $h$ (in m) and the linear $4\text{ to }20\text{ mA}$ output.
> **Hint**
>
> $h = (\Delta P - \text{LRV})/(9.81\,SG_p)$ and $I = 4 + 16(h/H)$.
>
> **Work**
>
> $h = [-20.87 - (-28.45)]/[9.81(0.84)] = 0.920\text{ m}$; $I = 4 + 16(0.920/2.30) = 10.40\text{ mA}$.
>
> **Answer:** $h = 0.9197$ m; $I = 10.40$ mA

### PIP4

An orifice-plate flowmeter on a boiler feedwater header is sized for full-scale flow $Q_{\max} = 60.0\text{ m}^3/\text{h}$ at $\Delta P_{\max} = 25.0\text{ kPa}$. At a given operating point, the measured differential pressure is $\Delta P = 18.00\text{ kPa}$.

> [!question]- Part 1. Calculate the actual volumetric flow rate $Q$ in $\text{m}^3/\text{h}$.
> **Hint**
>
> $Q = Q_{\max}\sqrt{\Delta P / \Delta P_{\max}}$.
>
> **Work**
>
> $Q = 60.0\sqrt{ 18.00/25.0 } = 50.91\text{ m}^3/\text{h}$.
>
> **Answer:** $Q = 50.91$ m^3/h

> [!question]- Part 2. Find the $4\text{ to }20\text{ mA}$ transmitter output if it transmits raw linear $\Delta P$ ($I_{\text{DP}}$) versus square-root-extracted linear flow ($I_{\text{flow}}$).
> **Hint**
>
> $I_{\text{DP}} = 4 + 16(\Delta P/\Delta P_{\max})$ and $I_{\text{flow}} = 4 + 16(Q/Q_{\max})$.
>
> **Work**
>
> $I_{\text{DP}} = 4 + 16(0.7200) = 15.52\text{ mA}$; $I_{\text{flow}} = 4 + 16(0.8485) = 17.58\text{ mA}$.
>
> **Answer:** $I_DP = 15.52$ mA; $I_flow = 17.58$ mA

> [!question]- Part 3. What differential pressure occurs when the plant turns down to $30\%$ of maximum flow?
> **Hint**
>
> $\Delta P = \Delta P_{\max}(Q/Q_{\max})^2$.
>
> **Work**
>
> $\Delta P = (25.0)(30/100)^2 = 2.25\text{ kPa}$.
>
> **Answer:** $dP = 2.250$ kPa

### PIP5

A 2-wire smart pressure transmitter calibrated for $200\text{ to }1800\text{ kPa}$ requires a minimum terminal voltage $V_{\min} = 11.5\text{ V}$ and is powered by a $V_s = 23.0\text{ V DC}$ supply. The series loop includes two-way cable resistance $R_{\text{wire}} = 55\ \Omega$, a PLC/HART input resistor $R_{\text{PLC}} = 250\ \Omega$, and a panel indicator with $R_{\text{ind}} = 150\ \Omega$.

> [!question]- Part 1. Find the maximum allowable loop resistance $R_{\max}$, the actual total loop resistance $R_{\text{total}}$, and the transmitter terminal voltage $V_{\text{tx}}$ at $20.0\text{ mA}$.
> **Hint**
>
> $R_{\max} = (V_s - V_{\min})/0.020$ and $V_{\text{tx}} = V_s - 0.020\,R_{\text{total}}$.
>
> **Work**
>
> $R_{\max} = (23.0 - 11.5)/0.020 = 575.0\ \Omega$; $R_{\text{total}} = 55 + 250 + 150 = 455.0\ \Omega$; $V_{\text{tx}} = 23.0 - 0.020(455.0) = 13.90\text{ V}$.
>
> **Answer:** $R_max = 575.0$ ohm; $R_total = 455.0$ ohm; $V_tx = 13.90$ V

> [!question]- Part 2. What process pressure corresponds to a measured loop current of $14.4\text{ mA}$?
> **Hint**
>
> $P = \text{LRV} + \frac{I - 4}{16}(\text{URV} - \text{LRV})$.
>
> **Work**
>
> $P = 200 + \frac{ 14.4 - 4 }{16}(1600) = 1,240.0\text{ kPa}$.
>
> **Answer:** $P = 1,240.0$ kPa

### PIP6

A reactor jacket uses split-range control from a single $4\text{ to }20\text{ mA}$ controller output converted linearly to $3\text{ to }15\text{ psig}$: the cooling water valve (FO/ATC) is $100\%$ open at $3\text{ psig}$ ($4\text{ mA}$) and $0\%$ open at $9\text{ psig}$ ($12\text{ mA}$); the heating steam valve (FC/ATO) is $0\%$ open at $9\text{ psig}$ ($12\text{ mA}$) and $100\%$ open at $15\text{ psig}$ ($20\text{ mA}$).

> [!question]- Part 1. At a controller output of $10.0\text{ mA}$, find the pneumatic signal $P_{\text{air}}$ (psig) and the cooling valve opening ($\%$).
> **Hint**
>
> $P_{\text{air}} = 3 + 12(I - 4)/16$; for FO cooling ($3\text{ to }9\text{ psig}$), $\text{Open} = 100(9 - P_{\text{air}})/6$.
>
> **Work**
>
> $P_{\text{air}} = 3 + 12(10.0 - 4)/16 = 7.50\text{ psig}$; $\text{Cooling} = 100(9 - 7.50)/6 = 25.0\%$ (steam is $0\%$).
>
> **Answer:** $P_air = 7.500$ psig; $Cooling = 25.00$ %

> [!question]- Part 2. At a controller output of $12.8\text{ mA}$, find the pneumatic signal $P_{\text{air}}$ (psig) and the heating steam valve opening ($\%$).
> **Hint**
>
> For FC heating ($9\text{ to }15\text{ psig}$), $\text{Open} = 100(P_{\text{air}} - 9)/6$.
>
> **Work**
>
> $P_{\text{air}} = 3 + 12(12.8 - 4)/16 = 9.60\text{ psig}$; $\text{Steam} = 100(9.60 - 9)/6 = 10.0\%$ (cooling is $0\%$).
>
> **Answer:** $P_air = 9.600$ psig; $Steam = 10.00$ %

### PIP7

A chilled-water branch requires $Q = 270\text{ gpm}$ of liquid ($SG = 0.90$) at full load. The pump supplies total differential pressure $\Delta P_{\text{total}} = 45.0\text{ psi}$, of which $\Delta P_{\text{line}} = 23.4\text{ psi}$ is lost in the coil and piping at full load.

> [!question]- Part 1. Calculate the available valve pressure drop $\Delta P_v$ (psi) and the valve authority $N$.
> **Hint**
>
> $\Delta P_v = \Delta P_{\text{total}} - \Delta P_{\text{line}}$ and $N = \Delta P_v / \Delta P_{\text{total}}$.
>
> **Work**
>
> $\Delta P_v = 45.0 - 23.4 = 21.6\text{ psi}$; $N = 21.6 / 45.0 = 0.48$.
>
> **Answer:** $dP_v = 21.60$ psi; $N = 0.4800$

> [!question]- Part 2. Find the required liquid flow coefficients $C_v$ and $K_v$.
> **Hint**
>
> $C_v = Q\sqrt{SG / \Delta P_v}$ and $K_v = 0.865\,C_v$.
>
> **Work**
>
> $C_v = 270\sqrt{ 0.90/21.6 } = 55.11$; $K_v = 0.865(55.11) = 47.67$.
>
> **Answer:** $C_v = 55.11$; $K_v = 47.67$

> [!question]- Part 3. At stem lift $x = 0.40$, find the installed flow percentage for an equal-percentage trim ($R = 40$) and for a linear trim.
> **Hint**
>
> Use $f_{\text{inst}}(x) = 1/\sqrt{1 + N(f(x)^{-2} - 1)}$ with $f(x) = R^{x-1}$ or $f(x) = x$.
>
> **Work**
>
> Equal-%: $f_{\text{inh}} = 40^{ 0.40 - 1 } = 0.1093 \implies f_{\text{inst}} = 15.7\%$. Linear: $f_{\text{inst,lin}} = 53.3\%$.
>
> **Answer:** $Equal-% installed = 15.68$ %; $Linear installed = 53.30$ %

### PIP8

A hot boiler-feedwater control valve ($C_v = 65.0$, $F_L = 0.60$) throttles water ($SG = 0.95$, $P_v = 90.0\text{ psia}$, $P_c = 3206\text{ psia}$) from $P_1 = 280.0\text{ psia}$ to $P_2 = 110.0\text{ psia}$.

> [!question]- Part 1. Compute the critical pressure ratio factor $F_F$ and the choked pressure drop $\Delta P_{\text{choked}}$ (in psi).
> **Hint**
>
> $F_F = 0.96 - 0.28\sqrt{P_v / P_c}$ and $\Delta P_{\text{choked}} = F_L^2(P_1 - F_F P_v)$ in absolute pressure.
>
> **Work**
>
> $F_F = 0.96 - 0.28\sqrt{ 90.0/3206 } = 0.9131$; $\Delta P_{\text{choked}} = (0.60)^2[280.0 - (0.9131)(90.0)] = 71.22\text{ psi}$ (since $\Delta P_{\text{act}} = 170.0\text{ psi} > 71.22\text{ psi}$ and $P_2 > P_v$, flow is choked and cavitating).
>
> **Answer:** $F_F = 0.9131$; $dP_choked = 71.22$ psi

> [!question]- Part 2. Find the actual choked flow rate $Q_{\max}$ (gpm) and the erroneous uncorrected flow prediction $Q_{\text{uncorr}}$ (gpm) if choking were ignored.
> **Hint**
>
> Use $\Delta P_{\text{choked}}$ for $Q_{\max}$ and $\Delta P_{\text{actual}} = P_1 - P_2$ for $Q_{\text{uncorr}}$.
>
> **Work**
>
> $Q_{\max} = 65.0\sqrt{ 71.22/0.95 } = 562.8\text{ gpm}$; $Q_{\text{uncorr}} = 65.0\sqrt{ 170.0/0.95 } = 869.5\text{ gpm}$.
>
> **Answer:** $Q_max = 562.8$ gpm; $Q_uncorr = 869.5$ gpm


## Terms

> [!question]- PIT1. ANSI/ISA-5.1 P&ID bubble shapes and signal-line styles
> Plain circle = field-mounted; circle with one horizontal line = control-room panel; circle inside a square with a line = shared DCS/PLC display. Dashed line = electrical ($4\text{ to }20\text{ mA}$); solid line with `//` = pneumatic ($3\text{ to }15\text{ psig}$); `o-o-o` = software/data link.

> [!question]- PIT2. Relay vs. transmitter (Philippine ME board and ISA convention)
> A relay passes on information in an unchanged or modified form (such as an I/P transducer `TY`), whereas a transmitter converts a primary element's raw output into a standardized long-distance signal ($4\text{ to }20\text{ mA}$ DC or $3\text{ to }15\text{ psig}$).

> [!question]- PIT3. Accuracy vs. precision (repeatability)
> Accuracy is closeness to the true physical value (typically $\pm\%$ of span or reading). Precision is how tightly repeated measurements of the same steady input cluster together; a miscalibrated gauge can be precise yet inaccurate.

> [!question]- PIT4. Hysteresis vs. deadband
> Hysteresis is the largest output difference at the same input approached upscale versus downscale (caused by backlash or friction). Deadband is the largest input change that produces zero detectable output change.

> [!question]- PIT5. Thermowell and two-color (ratio) pyrometer
> A thermowell is a drilled bar-stock protective sleeve letting crews replace a probe without draining the line, at the cost of higher $\tau$ and wake-vibration checks (ASME PTC 19.3 TW). A two-color pyrometer takes the radiation ratio at two wavelengths to cancel emissivity ($\varepsilon$) and light dust/smoke loss.

> [!question]- PIT6. Gauge, absolute, and differential pressure references (plus pigtail siphon)
> Gauge ($P_g$) references local atmosphere; absolute ($P_{\text{abs}} = P_g + P_{\text{atm}}$) references sealed full vacuum; differential ($\Delta P = P_{\text{HP}} - P_{\text{LP}}$) compares two taps. A water-filled pigtail siphon protects a Bourdon gauge from live steam.

> [!question]- PIT7. Zero elevation (dry leg) vs. zero suppression (wet leg) in DP level measurement
> Mounting a DP transmitter $d$ below the bottom tap fills the HP leg and produces a positive LRV (zero elevation). Installing a condensing pot on the top tap fills the LP leg to $H_{\text{wet}}$ and makes $\Delta P$ negative across the span (zero suppression).

> [!question]- PIT8. Live zero ($4\text{ mA}$ / $3\text{ psig}$) and NAMUR NE43 fault limits
> Live zero assigns $4\text{ mA}$ (or $3\text{ psig}$) to $0\%$ process value so $0\text{ mA}$ (or $0\text{ psig}$) immediately flags a broken wire or air line, while powering 2-wire transmitters off $< 3.5\text{ mA}$. NAMUR NE43 uses $\le 3.6\text{ mA}$ or $\ge 21.0\text{ mA}$ for diagnostic faults.

> [!question]- PIT9. HART protocol and Intrinsic Safety (IS) barriers
> HART superimposes a zero-average Bell 202 FSK digital signal ($1200/2200\text{ Hz}$, $\pm 0.5\text{ mA}$) onto $4\text{ to }20\text{ mA}$ analog loops (needing $R_{\text{total}} \ge 250\ \Omega$). IS Zener or galvanic barriers limit loop voltage and current entering hazardous zones so a short cannot ignite gas.

> [!question]- PIT10. Valve positioner, bench set, and split-range control
> A positioner senses actual stem travel and supplies full air pressure to overcome packing friction and stiction. Bench set is the unloaded spring air range (e.g., $3\text{ to }15\text{ psig}$). Split-range control drives two valves sequentially from one controller output without overlap.

> [!question]- PIT11. Wire drawing, cavitation, and flashing in liquid control valves
> Wire drawing is high-velocity seat erosion in an oversized valve throttled near closed ($5\%\text{ to }15\%$ lift). Cavitation ($P_{vc} < P_v < P_2$) forms vapor bubbles that implode downstream and pit metal; flashing ($P_{vc} < P_2 < P_v$) leaves a two-phase erosive jet downstream.


## Theory check

> [!question]- PIC1. Why must you never run ordinary copper wire from a field thermocouple head back to a control-room transmitter?
> Switching to copper at the field head moves the cold reference junction out into the hot pipe rack where the transmitter's CJC sensor cannot measure it. Always use matched thermocouple extension-grade wire or mount a head transmitter right at the thermowell.

> [!question]- PIC2. How do 2-wire, 3-wire, and 4-wire Pt100 RTD circuits handle cable lead resistance?
> 2-wire adds both lead resistances ($2R_L$) directly in series. 3-wire (industrial standard) puts two matched leads in adjacent Wheatstone bridge arms so equal resistance cancels. 4-wire drives constant current on two outer leads and senses voltage on two inner high-impedance leads, cancelling even unequal lead resistances.

> [!question]- PIC3. Why does a DP orifice flowmeter suffer poor turndown ($3:1$ to $4:1$) and high pumping penalty compared to a Venturi tube?
> Because $\Delta P \propto Q^2$, turning flow down to $25\%$ drops $\Delta P$ to $6.25\%$ of full scale where noise and zero drift dominate. Abrupt downstream eddies waste $60\%\text{ to }70\%$ of measured $\Delta P$ across an orifice plate, versus only $10\%\text{ to }15\%$ in a Venturi diffuser.

> [!question]- PIC4. Match the best modern flowmeter to: (a) conductive slurry with zero pressure drop, (b) direct mass flow independent of density, (c) high-temperature plant steam with no moving parts.
> (a) Electromagnetic (magmeter, Faraday's law, needs conductivity $\ge 5\ \mu\text{S/cm}$); (b) Coriolis mass flowmeter; (c) Vortex-shedding flowmeter ($Re > 10{,}000$, Strouhal number $St$).

> [!question]- PIC5. Why does process industry standardize on $4\text{ to }20\text{ mA}$ DC current loops instead of $0\text{ to }10\text{ V}$ voltage signals over long plant cable runs?
> In a series current loop, Kirchhoff's current law keeps current identical through the cable and PLC regardless of wire resistance, eliminating $IR$ drop error while resisting electromagnetic noise and enabling live-zero fault detection plus 2-wire loop power.

> [!question]- PIC6. How do you select Fail-Closed (FC/ATO) versus Fail-Open (FO/ATC) control valve action for heating steam/fuel versus reactor cooling water?
> Choose FC/ATO for fuel, heating steam, and hazardous reagent feeds so air or power loss slams the valve shut. Choose FO/ATC for reactor cooling water, condenser bypass, and emergency vents so utility loss floods cooling or relieves pressure.

> [!question]- PIC7. Why does an equal-percentage control valve trim produce a nearly linear installed flow curve in real piping ($N \approx 0.20\text{ to }0.40$)?
> As flow rises, pipe friction steals pressure drop from the valve, bowing any inherent characteristic upward. A linear trim bows into an erratic quick-opening curve, whereas an equal-percentage trim bows upward into a nearly straight linear installed curve with steady loop gain.

> [!question]- PIC8. How do globe, V-notch ball, butterfly, and diaphragm control valves compare in throttling service?
> Globe valves give precision throttling and tight shutoff; V-notch ball valves provide high rangeability ($> 100:1$) and shear fibrous slurries; butterfly valves suit large ducts/water lines throttled only between $15^\circ$ and $65^\circ$; diaphragm valves isolate corrosive chemicals or sterile fluids from metal stems.

> [!question]- PIC9. How do engineers mitigate severe cavitation or high aerodynamic noise ($> 85\text{ dBA}$) in a high-pressure-drop control valve?
> Specify multi-stage anti-cavitation or drilled-hole cage trims that split the pressure drop across several small stages so $P_{vc}$ stays above $P_v$, pair with hardened Stellite/tungsten-carbide seats, or choose a higher-$F_L$ globe valve body instead of a low-$F_L$ rotary body.
