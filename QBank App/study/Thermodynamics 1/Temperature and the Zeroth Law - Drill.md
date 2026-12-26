---
type: drill-set
generated: drill_to_md
drill: thermo1-temperature-and-the-zeroth-law
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "Temperature and the Zeroth Law"
companion: "[[Temperature and the Zeroth Law - Reviewer]]"
tags:
  - drill
---
# Temperature and the Zeroth Law - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Temperature and the Zeroth Law - Reviewer]].

## Formulas from memory

> [!question]- TZ1F1. Conversion equations between Celsius ($t_C$) and Fahrenheit ($t_F$) temperature readings
> $$t_F = 1.8\,t_C + 32 = \frac{9}{5}\,t_C + 32, \qquad t_C = \frac{5}{9}(t_F - 32)$$ with $t_C$ in ${}^\circ\text{C}$ and $t_F$ in ${}^\circ\text{F}$.

> [!question]- TZ1F2. Absolute temperature conversions: Kelvin from Celsius and Rankine from Fahrenheit (exact and Philippine board-rounded)
> $$T_K = t_C + 273.15 \quad (\text{board: } +273), \qquad T_R = t_F + 459.67 \quad (\text{board: } +460)$$ with $T_K$ in $\text{K}$ and $T_R$ in $\text{R}$ (${}^\circ\text{R}$).

> [!question]- TZ1F3. Direct conversion equation between Rankine ($T_R$) and Kelvin ($T_K$)
> $$T_R = 1.8\,T_K = \frac{9}{5}\,T_K$$ Exact ratio between the two absolute thermodynamic scales (applying $+273$ and $+460$ simultaneously breaks this by $0.60\text{ R}$ or $0.33\text{ K}$).

> [!question]- TZ1F4. Reaumur reading conversion from Celsius and Reaumur-to-Celsius degree-size (interval) relation
> $$t({}^\circ\text{Ré}) = \frac{4}{5}\,t_C = 0.8\,t_C \quad (\text{readings}), \qquad 1\text{ Ré}^\circ = \frac{5}{4}\text{ C}^\circ = 1.25\text{ C}^\circ \quad (\text{intervals})$$ Because $80\text{ Ré}^\circ$ span the same ice-to-steam range as $100\text{ C}^\circ$, one Reaumur degree is $1.25$ times larger.

> [!question]- TZ1F5. Temperature interval ($\Delta T$) conversion relations across Celsius, Kelvin, Fahrenheit, and Rankine
> $$\Delta T_K = \Delta T_C, \qquad \Delta T_R = \Delta T_F = 1.8\,\Delta T_C = 1.8\,\Delta T_K$$ Additive offsets ($+32$, $+273.15$, $+459.67$) cancel out and are never applied to temperature differences.

> [!question]- TZ1F6. Two-point linear interpolation formula for a custom thermometer scale ${}^\circ\text{X}$ with ice point $X_{\text{ice}}$ and steam point $X_{\text{steam}}$
> $$\frac{t_X - X_{\text{ice}}}{X_{\text{steam}} - X_{\text{ice}}} = \frac{t_C}{100} = \frac{t_F - 32}{180}$$ Rearranged for Celsius input: $t_X = X_{\text{ice}} + (X_{\text{steam}} - X_{\text{ice}})(t_C/100)$.

> [!question]- TZ1F7. Algebraic solution for the Celsius reading where Fahrenheit is $k$ times Celsius ($t_F = k\,t_C$)
> $$k\,t_C = 1.8\,t_C + 32 \implies t_C = \frac{32}{k - 1.8}$$ Benchmarks: $k = 1$ gives $-40{}^\circ\text{C} = -40{}^\circ\text{F}$; $k = 2$ gives $160{}^\circ\text{C} = 320{}^\circ\text{F}$; $k = 3$ gives $26.67{}^\circ\text{C} = 80{}^\circ\text{F}$.

> [!question]- TZ1F8. Constant-volume gas thermometer linear calibration equation and single-point ideal-gas temperature scale
> $$T = a + bP, \qquad T(\text{K}) = 273.16 \lim_{P_{\text{tp}} \to 0} \left(\frac{P}{P_{\text{tp}}}\right)_{V=\text{const}}$$ where $P$ is absolute gas pressure and $a = -273.15{}^\circ\text{C}$ on the Celsius scale.

> [!question]- TZ1F9. Carnot heat-engine thermal efficiency ($\eta_{\text{th}}$) and reversed Carnot refrigerator $\text{COP}_R$
> $$\eta_{\text{th}} = 1 - \frac{T_L}{T_H}, \qquad \text{COP}_R = \frac{T_L}{T_H - T_L}$$ Standalone $T_H$ and $T_L$ must be absolute ($\text{K}$ or $\text{R}$); only the denominator $(T_H - T_L)$ in $\text{COP}_R$ is an interval.

> [!question]- TZ1F10. Combined ideal-gas law and Stefan-Boltzmann blackbody emissive power (equations requiring absolute $T$)
> $$\frac{P_1 V_1}{T_1} = \frac{P_2 V_2}{T_2} \quad (PV = mRT), \qquad E_b = \sigma T^4$$ Both $T$ and $P$ in gas laws must be absolute ($\text{K}$ or $\text{R}$, and $\text{kPaa}$ or $\text{psia}$).


## Problems with fresh numbers

### TZ1P1

A process solution is measured at 104 ${}^\circ\text{C}$. Use exact conversion constants.

> [!question]- Part 1. Express this temperature in ${}^\circ\text{F}$.
> **Hint**
>
> $t_F = 1.8\,t_C + 32$
>
> **Work**
>
> $t_F = 1.8(104) + 32 = 219.20\,{}^\circ\text{F}$
>
> **Answer:** $t_F = 219.20$ °F

> [!question]- Part 2. Express this temperature in Rankine ($\text{R}$) using the exact offset $+459.67$.
> **Hint**
>
> $T_R = t_F + 459.67$
>
> **Work**
>
> $T_R = 219.20 + 459.67 = 678.87\text{ R}$
>
> **Answer:** $T_R = 678.87$ R

> [!question]- Part 3. Express this temperature on the Reaumur scale (${}^\circ\text{Ré}$).
> **Hint**
>
> $t_{\text{Ré}} = 0.8\,t_C$
>
> **Work**
>
> $t_{\text{Ré}} = 0.8(104) = 83.20\,{}^\circ\text{Ré}$
>
> **Answer:** $t_Re = 83.20$ °Ré

### TZ1P2

A hot gas stream is reported at 690 $\text{R}$. Compare the exact Rankine-to-Kelvin conversion with the Philippine board-rounded path (subtract $460$ to get ${}^\circ\text{F}$, convert to ${}^\circ\text{C}$, then add $273$).

> [!question]- Part 1. Find the exact temperature in $\text{K}$ using $T_K = T_R / 1.8$.
> **Hint**
>
> $T_K = T_R / 1.8$
>
> **Work**
>
> $T_{K,\text{exact}} = 690 / 1.8 = 383.33\text{ K}$
>
> **Answer:** $T_K (exact) = 383.33$ K

> [!question]- Part 2. Find the temperature in $\text{K}$ via the board-rounded $-460 / +273$ path.
> **Hint**
>
> $t_F = T_R - 460$, $t_C = \frac{5}{9}(t_F - 32)$, $T_K = t_C + 273$
>
> **Work**
>
> $t_F = 690 - 460 = 230.00\,{}^\circ\text{F}$, $t_C = \frac{5}{9}(230.00 - 32) = 110.00\,{}^\circ\text{C}$, $T_{K,\text{board}} = 110.00 + 273 = 383.00\text{ K}$
>
> **Answer:** $T_K (board) = 383.00$ K

### TZ1P3

Find the temperature at which the Fahrenheit reading is numerically 3.6 times the Celsius reading ($t_F = 3.6\,t_C$).

> [!question]- Part 1. Determine the Celsius reading $t_C$ in ${}^\circ\text{C}$.
> **Hint**
>
> Set $k\,t_C = 1.8\,t_C + 32$ and solve for $t_C$.
>
> **Work**
>
> $t_C = \frac{32}{3.6 - 1.8} = 17.78\,{}^\circ\text{C}$
>
> **Answer:** $t_C = 17.78$ °C

> [!question]- Part 2. Determine the corresponding Fahrenheit reading $t_F$ in ${}^\circ\text{F}$.
> **Hint**
>
> $t_F = k\,t_C$
>
> **Work**
>
> $t_F = (3.6)(17.78) = 64.00\,{}^\circ\text{F}$
>
> **Answer:** $t_F = 64.00$ °F

### TZ1P4

A custom linear temperature scale ${}^\circ\text{X}$ assigns 10 ${}^\circ\text{X}$ to the ice point ($0{}^\circ\text{C}$) and 510 ${}^\circ\text{X}$ to the steam point ($100{}^\circ\text{C}$) at $1\text{ atm}$.

> [!question]- Part 1. Find absolute zero ($-273.15{}^\circ\text{C}$) on scale ${}^\circ\text{X}$.
> **Hint**
>
> $t_X = X_{\text{ice}} + (X_{\text{steam}} - X_{\text{ice}})(t_C / 100)$ with $t_C = -273.15$.
>
> **Work**
>
> $t_{X,\text{abs0}} = 10 + (5.00)(-273.15) = -1,355.75\,{}^\circ\text{X}$
>
> **Answer:** $t_X (abs 0) = -1,355.75$ °X

> [!question]- Part 2. Find the scale ${}^\circ\text{X}$ reading corresponding to 30 ${}^\circ\text{C}$.
> **Hint**
>
> $t_X = X_{\text{ice}} + (X_{\text{steam}} - X_{\text{ice}})(t_C / 100)$
>
> **Work**
>
> $t_X = 10 + (5.00)(30) = 160.00\,{}^\circ\text{X}$
>
> **Answer:** $t_X = 160.00$ °X

### TZ1P5

A constant-volume helium gas thermometer reads $P_{\text{ice}} = 126.00\text{ kPa}$ in an ice-water bath ($0{}^\circ\text{C}$) and $P_{\text{steam}} = 172.13\text{ kPa}$ in boiling water ($100{}^\circ\text{C}$). When immersed in a hot oil bath, it reads $P = 195.30\text{ kPa}$. Use the linear calibration $T({}^\circ\text{C}) = a + bP$.

> [!question]- Part 1. Determine the calibration slope $b$ in ${}^\circ\text{C/kPa}$ (and verify that $a = -b\,P_{\text{ice}} \approx -273.15{}^\circ\text{C}$).
> **Hint**
>
> $b = 100 / (P_{\text{steam}} - P_{\text{ice}})$ and $a = -b\,P_{\text{ice}}$.
>
> **Work**
>
> $b = \frac{100}{172.13 - 126.00} = 2.168\,{}^\circ\text{C/kPa}$; $a = -(2.168)(126.00) = -273.14\,{}^\circ\text{C}$
>
> **Answer:** $b = 2.168$ °C/kPa

> [!question]- Part 2. Find the oil bath temperature in ${}^\circ\text{C}$ and in $\text{K}$.
> **Hint**
>
> $T({}^\circ\text{C}) = a + bP$ and $T(\text{K}) = T({}^\circ\text{C}) + 273.15$.
>
> **Work**
>
> $T_C = -273.14 + (2.168)(195.30) = 150.23\,{}^\circ\text{C}$; $T_K = 150.23 + 273.15 = 423.38\text{ K}$
>
> **Answer:** $T_C = 150.23$ °C; $T_K = 423.38$ K

### TZ1P6

Cooling water enters a condenser at 32 ${}^\circ\text{C}$ and undergoes a temperature rise of 30 ${}^\circ\text{F}$ (i.e., 30 $\text{F}^\circ$).

> [!question]- Part 1. Find the temperature rise $\Delta T_C$ in $\text{C}^\circ$ (or $\text{K}$).
> **Hint**
>
> Interval conversion drops $+32$: $\Delta T_C = \Delta T_F / 1.8$.
>
> **Work**
>
> $\Delta T_C = \frac{30}{1.8} = 16.67\text{ C}^\circ$
>
> **Answer:** $Delta T_C = 16.67$ C°

> [!question]- Part 2. Find the exit water temperature in ${}^\circ\text{C}$ and in $\text{K}$.
> **Hint**
>
> $t_{\text{out}} = t_{\text{in}} + \Delta T_C$, then add $273.15$ for $\text{K}$.
>
> **Work**
>
> $t_{\text{out}} = 32 + 16.67 = 48.67\,{}^\circ\text{C}$; $T_{\text{out}} = 48.67 + 273.15 = 321.82\text{ K}$
>
> **Answer:** $t_out = 48.67$ °C; $T_out = 321.82$ K

### TZ1P7

Water enters a feedwater heater at 25 ${}^\circ\text{C}$ and leaves at 135 ${}^\circ\text{F}$.

> [!question]- Part 1. Determine the temperature rise $\Delta T_C$ in $\text{C}^\circ$.
> **Hint**
>
> Convert the exit reading to ${}^\circ\text{C}$ first using $t_{\text{out},C} = \frac{5}{9}(t_{\text{out},F} - 32)$, then subtract $t_{\text{in},C}$.
>
> **Work**
>
> $t_{\text{out},C} = \frac{5}{9}(135 - 32) = 57.22\,{}^\circ\text{C}$; $\Delta T_C = 57.22 - 25 = 32.22\text{ C}^\circ$
>
> **Answer:** $Delta T_C = 32.22$ C°

> [!question]- Part 2. Express the same temperature rise $\Delta T_R$ in $\text{R}^\circ$ (or $\text{F}^\circ$).
> **Hint**
>
> $\Delta T_R = 1.8\,\Delta T_C$
>
> **Work**
>
> $\Delta T_R = 1.8(32.22) = 58.00\text{ R}^\circ$
>
> **Answer:** $Delta T_R = 58.00$ R°

### TZ1P8

A Carnot heat engine operates between a thermal source at 425 ${}^\circ\text{C}$ and a heat sink at 140 ${}^\circ\text{C}$. Use exact Kelvin conversions ($+273.15$).

> [!question]- Part 1. Convert the source and sink temperatures to absolute Kelvin ($T_H$ and $T_L$).
> **Hint**
>
> $T(\text{K}) = t({}^\circ\text{C}) + 273.15$
>
> **Work**
>
> $T_H = 425 + 273.15 = 698.15\text{ K}$; $T_L = 140 + 273.15 = 413.15\text{ K}$
>
> **Answer:** $T_H = 698.15$ K; $T_L = 413.15$ K

> [!question]- Part 2. Compute the Carnot thermal efficiency $\eta_{\text{th}}$ in percent.
> **Hint**
>
> $\eta_{\text{th}} = (1 - T_L / T_H) \times 100\%$
>
> **Work**
>
> $\eta_{\text{th}} = \left(1 - \frac{413.15}{698.15}\right) \times 100\% = 40.82\%$
>
> **Answer:** $eta_th = 40.82$ %


## Terms

> [!question]- TZ1T1. Temperature ($T$)
> An intensive thermodynamic property that provides a macroscopic measure of thermal energy (average molecular translational kinetic energy in a monatomic ideal gas) and determines the direction of spontaneous heat transfer from hot to cold.

> [!question]- TZ1T2. Thermal equilibrium
> The condition in which two or more bodies in thermal contact exchange zero net heat because their temperatures are equal, even if pressures differ across a rigid diathermal wall.

> [!question]- TZ1T3. Zeroth Law of Thermodynamics
> If two bodies are each in thermal equilibrium with a third body, they are also in thermal equilibrium with each other. Using a calibrated thermometer as the third body makes equal readings establish thermal equilibrium without direct contact.

> [!question]- TZ1T4. Ice point and steam point ($1\text{ atm}$)
> The two historical fixed points of empirical scales at $1\text{ atm}$: the ice point is an air-saturated ice-water mixture in equilibrium ($0{}^\circ\text{C}$, $32{}^\circ\text{F}$, $0{}^\circ\text{Ré}$), and the steam point is an air-free water-vapor mixture in equilibrium ($100{}^\circ\text{C}$ on IPTS-68, $212{}^\circ\text{F}$, $80{}^\circ\text{Ré}$).

> [!question]- TZ1T5. Absolute temperature and absolute zero
> Thermodynamic temperature measured from absolute zero ($0\text{ K} = -273.15{}^\circ\text{C} = 0\text{ R} = -459.67{}^\circ\text{F}$), independent of any thermometric substance; absolute zero is the lower limit where thermally accessible energy vanishes.

> [!question]- TZ1T6. Triple point of water
> The unique equilibrium state where solid ice, liquid water, and water vapor coexist, assigned $273.16\text{ K}$ ($0.01{}^\circ\text{C}$, $32.018{}^\circ\text{F}$, $491.688\text{ R}$); the sole defining fixed point of ITS-90 and the Kelvin scale in Cengel 8e.

> [!question]- TZ1T7. Constant-volume gas thermometer
> A rigid bulb filled with a low-pressure gas (typically $\text{H}_2$ or $\text{He}$) whose absolute pressure varies linearly with temperature ($T = a + bP$) once thermal equilibrium is reached.

> [!question]- TZ1T8. Ideal-gas temperature scale
> The absolute scale obtained by extrapolating constant-volume gas-thermometer measurements to zero pressure ($a = 0$, $T = bP$), anchored at a single fixed point ($273.16\text{ K}$), agreeing identically with the thermodynamic Kelvin scale where the gas behaves ideally.

> [!question]- TZ1T9. International Temperature Scale of 1990 (ITS-90)
> The international practical temperature scale superseding IPTS-68, IPTS-48, and ITS-27, extending from $0.65\text{ K}$ upward across four overlapping ranges using helium vapor pressure, interpolating helium gas thermometry, platinum resistance thermometers, and Planck radiation law.

> [!question]- TZ1T10. Temperature interval ($\Delta T$)
> The difference between two temperature readings on the same scale (such as a temperature rise, drop, or LMTD); interval conversions scale only by degree-size ratios and never include $+32$, $+273.15$, or $+459.67$.

> [!question]- TZ1T11. Thermowell assembly
> A protective closed-end metal pocket installed through a pipe wall so a thermometer or thermocouple can measure the temperature of a pressurized flowing fluid without depressurizing the line.


## Theory check

> [!question]- TZ1C1. Why does a bare metal chair feel much colder to the touch than a wooden chair sitting in the same room at $20{}^\circ\text{C}$?
> Human touch senses the rate of heat transfer (heat flux) leaving the skin rather than temperature itself. Metal has a much higher thermal conductivity than wood and conducts heat out of the hand much faster even though both are at $20{}^\circ\text{C}$.

> [!question]- TZ1C2. Who formulated and named the Zeroth Law of Thermodynamics, when, and why is it numbered 'zeroth'?
> R. H. Fowler formulated and named it in 1931. Its role as an independent postulate defining temperature was recognized more than half a century after the First and Second Laws were established, so it was numbered 'zeroth' to sit logically ahead of them.

> [!question]- TZ1C3. Why do exact conversion ($T_R = 1.8\,T_K$) and the Philippine board-rounded path ($+273$ and $+460$) disagree by $0.60\text{ R}$ ($0.33\text{ K}$)?
> The rounded offsets $273$ and $460$ are not mutually consistent under the $1.8$ factor: $1.8(273) - 32 = 459.4 \ne 460$, creating a $0.60\text{ R}$ (or $0.60/1.8 = 0.33\text{ K}$) shift whenever a conversion passes through ${}^\circ\text{C}$ and ${}^\circ\text{F}$.

> [!question]- TZ1C4. What physical phenomena limit a real constant-volume gas thermometer at very low and very high temperatures?
> At very low temperatures the gas condenses into a liquid, and at very high temperatures the gas molecules dissociate and ionize, breaking ideal-gas linear $P$-$T$ behavior.

> [!question]- TZ1C5. Why did ITS-90 revise the $1\text{ atm}$ steam point of water from $100.000{}^\circ\text{C}$ (IPTS-68) to $99.975{}^\circ\text{C} \pm 0.005{}^\circ\text{C}$?
> High-precision gas thermometry corrected bulb-wall sorption errors in earlier IPTS-68 measurements, where gas impurities adsorbed on the bulb walls at the reference temperature desorbed at higher temperatures and artificially raised the measured pressure.

> [!question]- TZ1C6. List the four overlapping defining temperature ranges of ITS-90 and the primary instrument or law used in each.
> Range 1 ($0.65$ to $5.0\text{ K}$): ${}^3\text{He}$/${}^4\text{He}$ vapor-pressure relations. Range 2 ($3.0$ to $24.5561\text{ K}$): interpolating He gas thermometer. Range 3 ($13.8033$ to $1234.93\text{ K}$): platinum resistance thermometer (PRT). Range 4 (above $1234.93\text{ K}$): Planck radiation law.

> [!question]- TZ1C7. What is the difference between degree-before (${}^\circ\text{C}$) and degree-after ($\text{C}^\circ$) notation, and why does kelvin omit the degree symbol?
> The degree symbol before the letter (${}^\circ\text{C}$, ${}^\circ\text{F}$, ${}^\circ\text{Ré}$) denotes a state temperature reading, whereas after the letter ($\text{C}^\circ$, $\text{F}^\circ$, $\text{Ré}^\circ$) denotes a temperature interval. The 13th CGPM (1967) dropped the degree symbol for kelvin, making $\text{K}$ the standard SI unit.

> [!question]- TZ1C8. When can ${}^\circ\text{C}$ or ${}^\circ\text{F}$ be used directly in a thermodynamic formula, and when is absolute temperature ($\text{K}$ or $\text{R}$) mandatory?
> Formulas using only $\Delta T$ ($Q = mc\Delta T$, conduction $\dot{Q} = kA\Delta T/L$, LMTD, thermal expansion) give identical results in ${}^\circ\text{C}$ or $\text{K}$ (and ${}^\circ\text{F}$ or $\text{R}$). Formulas with standalone $T$ or ratios ($PV = mRT$, $c = \sqrt{kRT}$, Carnot $\eta_{\text{th}}$, $E_b = \sigma T^4$, $dS = \delta Q/T$, and the numerator $T_L$ of $\text{COP}_R$) strictly require absolute $\text{K}$ or $\text{R}$.
