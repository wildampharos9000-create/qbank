---
type: drill-set
generated: drill_to_md
drill: ipe-air-compressors-alco
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "ALCO Air Compressor 3 to 36"
companion: "[[P5B.2 Air Compressors]]"
board-subject: PIPE
tags:
  - drill
---
# Air Compressors (ALCO board items) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P5B.2 Air Compressors]].

## Formulas from memory

> [!question]- ACF1. Piston displacement, single acting and double acting
> $V_D = \dfrac{\pi}{4}D^2 L N$ per cylinder per working side; double acting doubles it (rod neglected), $N$ in rev/s for m³/s

> [!question]- ACF2. Clearance and clearance volumetric efficiency
> $c = V_c/V_D$; $\eta_v = 1 + c - c\,(P_2/P_1)^{1/n}$

> [!question]- ACF3. Capacity and suction volume
> $V_1' = \eta_v V_D$; $P_1V_1' = mRT_1$

> [!question]- ACF4. Free air capacity
> $P_F V_F/T_F = P_1 V_1/T_1$ (absolute temperatures)

> [!question]- ACF5. Polytropic compressor work
> $W = \dfrac{n P_1 V_1}{n-1}\left[(P_2/P_1)^{(n-1)/n} - 1\right]$

> [!question]- ACF6. Isentropic and isothermal work
> isentropic: $n \to k = 1.4$; isothermal: $W = P_1V_1\ln(P_2/P_1)$

> [!question]- ACF7. Intercooler pressure, two stages and $s$ stages
> $P_x = \sqrt{P_1P_2}$; $P_x = \sqrt[s]{P_1^{\,s-1}P_f}$ for the first interstage pressure

> [!question]- ACF8. Work of $s$ stages with perfect intercooling
> $W = \dfrac{s\,n P_1V_1}{n-1}\left[(P_x/P_1)^{(n-1)/n} - 1\right]$

> [!question]- ACF9. Intercooler heat
> $Q = m c_p (T_x - T_1)$ with $T_x = T_1(P_x/P_1)^{(n-1)/n}$; the book takes $c_p = 1.0$ kJ/kg·K

> [!question]- ACF10. Piston speed and mean effective pressure
> $v_p = 2LN$; $W = P_m V_D$

> [!question]- ACF11. Compressor, adiabatic and isothermal efficiency
> $\eta_c = \dfrac{\text{compressor work}}{\text{brake power}}$; $\eta_{ad} = W_{isentropic}/W_{input}$; $\eta_{iso} = W_{isothermal}/W_{input}$

> [!question]- ACF12. Exponent $n$ from measured temperatures
> $\dfrac{T_2}{T_1} = (P_2/P_1)^{(n-1)/n}$, so $\dfrac{n-1}{n} = \dfrac{\ln(T_2/T_1)}{\ln(P_2/P_1)}$


## Problems with fresh numbers

### ACA1

A single-acting air compressor, bore 0.25 m and stroke 0.35 m, runs at 300 rpm. It has 0.05 clearance (as a fraction of displacement). Air enters at 100 kPa and is delivered at 700 kPa; the same exponent $n$ = 1.3 applies to compression and re-expansion.

> [!question]- Part 1. Find the piston displacement in m³/s.
> **Hint**
>
> $V_D = (\pi/4)D^2LN$
>
> **Work**
>
> $V_D = 0.0859$ m³/s
>
> **Answer:** $V_D = 0.08590$ m³/s

> [!question]- Part 2. Find the volumetric efficiency.
> **Hint**
>
> $\eta_v = 1 + c - c(P_2/P_1)^{1/n}$
>
> **Work**
>
> $\eta_v = 0.8266$
>
> **Answer:** $η_v = 0.8266$

> [!question]- Part 3. Find the volume of air at suction in m³/h.
> **Hint**
>
> $V_1 = \eta_v V_D$
>
> **Work**
>
> $V_1 = 255.6$ m³/h
>
> **Answer:** $V_1 = 255.6$ m³/h

### ACA2

A double-acting compressor has a displacement of 0.4 m³/s and delivers gas from 100 kPa to 600 kPa at a measured suction rate of 0.2 m³/s. The exponent for compression and expansion is 1.33.

> [!question]- Part 1. Find the volumetric efficiency.
> **Hint**
>
> $\eta_v = V_1/V_D$
>
> **Work**
>
> $\eta_v = 0.5000$
>
> **Answer:** $η_v = 0.5000$

> [!question]- Part 2. Find the percent clearance.
> **Hint**
>
> solve $\eta_v = 1 + c - c(P_2/P_1)^{1/n}$ for $c$
>
> **Work**
>
> $c = (1 - \eta_v)/[(P_2/P_1)^{1/n} - 1] = 17.56$ %
>
> **Answer:** $c = 17.56$ %

### ACA3

An air compressor takes 0.25 m³/s at 100 kPa and discharges at 700 kPa. Use $n$ = 1.3. Compare one stage with two stages and a perfect intercooler.

> [!question]- Part 1. Find the single-stage power.
> **Hint**
>
> $W = nP_1V_1/(n-1)\,[(P_2/P_1)^{(n-1)/n} - 1]$
>
> **Work**
>
> $W_1 = 61.41$ kW
>
> **Answer:** $W_1 = 61.41$ kW

> [!question]- Part 2. Find the intercooler pressure and the two-stage power.
> **Hint**
>
> $P_x = \sqrt{P_1P_2}$; two equal stages
>
> **Work**
>
> $P_x = 264.58$ kPa; $W_2 = 54.54$ kW
>
> **Answer:** $P_x = 264.58$ kPa; $W_2 = 54.54$ kW

> [!question]- Part 3. Find the power saved by staging.
> **Hint**
>
> $W_1 - W_2$
>
> **Work**
>
> saved = $6.86$ kW
>
> **Answer:** $saved = 6.865$ kW

### ACA4

A two-stage compressor takes air at 101.3 kPa and 25 °C and discharges at 800 kPa. Air leaves the first stage (the intercooler intake) at 105 °C. The intercooler pressure is the ideal one.

> [!question]- Part 1. Find the intercooler pressure.
> **Hint**
>
> $P_x = \sqrt{P_1P_2}$
>
> **Work**
>
> $P_x = 284.68$ kPa
>
> **Answer:** $P_x = 284.68$ kPa

> [!question]- Part 2. Find the polytropic exponent $n$.
> **Hint**
>
> $(n-1)/n = \ln(T_x/T_1)/\ln(P_x/P_1)$
>
> **Work**
>
> $T_x/T_1 = 1.2685$; $n = 1.299$
>
> **Answer:** $n = 1.299$

### ACA5

A two-stage compressor receives 0.3 kg/s of air at 120 kPa and 290 K and delivers it at 4000 kPa. Compression is isentropic ($k$ = 1.4) and the air leaving the intercooler is back at $T_1$. Use $c_p$ = 1.0 kJ/kg·K.

> [!question]- Part 1. Find the intercooler pressure and the temperature entering the intercooler.
> **Hint**
>
> $P_x = \sqrt{P_1P_2}$; $T_x = T_1(P_x/P_1)^{0.4/1.4}$
>
> **Work**
>
> $P_x = 692.82$ kPa; $T_x = 478.58$ K
>
> **Answer:** $P_x = 692.82$ kPa; $T_x = 478.58$ K

> [!question]- Part 2. Find the heat removed in the intercooler.
> **Hint**
>
> $Q = mc_p(T_x - T_1)$
>
> **Work**
>
> $Q = 56.57$ kW
>
> **Answer:** $Q = 56.57$ kW

### ACA6

A motor draws 37.3 kW to drive a compressor that handles 0.15 m³/s of air at 100 kPa and 300 K and discharges at 377.1 kPa.

> [!question]- Part 1. Find the isentropic work and the adiabatic efficiency.
> **Hint**
>
> $W = kP_1V_1/(k-1)\,[(P_2/P_1)^{(k-1)/k} - 1]$
>
> **Work**
>
> $W = 24.21$ kW; $\eta_{ad} = 64.91$ %
>
> **Answer:** $W_ad = 24.21$ kW; $η_ad = 64.91$ %

> [!question]- Part 2. Find the isothermal work and the isothermal efficiency.
> **Hint**
>
> $W = P_1V_1\ln(P_2/P_1)$
>
> **Work**
>
> $W = 19.91$ kW; $\eta_{iso} = 53.38$ %
>
> **Answer:** $W_iso = 19.91$ kW; $η_iso = 53.38$ %

### ACA7

A two-stage compressor works between 98.6 kPa and 1103 kPa with $PV^{n}$ = C, $n$ = 1.2. The swept volume of the low-pressure piston is 0.142 m³. The intercooler water fails, so the air goes to the high-pressure cylinder without cooling, and the whole job behaves like a single stage.

> [!question]- Part 1. Find the power per cycle with a working intercooler and without it.
> **Hint**
>
> two stages: $2nP_1V/(n-1)\,[(P_x/P_1)^{(n-1)/n} - 1]$; single stage: use $P_2$
>
> **Work**
>
> $W_2 = 37.45$ kJ; $W_1 = 41.62$ kJ
>
> **Answer:** $W_2 = 37.45$ kJ; $W_1 = 41.62$ kJ

> [!question]- Part 2. Find the percentage increase in power.
> **Hint**
>
> $(W_1 - W_2)/W_2$
>
> **Work**
>
> increase = $11.15$ %
>
> **Answer:** $increase = 11.15$ %

### ACA8

A single-acting compressor, bore 0.3 m, stroke 0.381 m, 150 rpm, clearance 0.04, takes air at 97.9 kPa and 27 °C and delivers it at 500 kPa; $n$ = 1.3 for compression and expansion. The surrounding air is at 101.325 kPa and 20 °C.

> [!question]- Part 1. Find the volumetric efficiency and the suction volume.
> **Hint**
>
> $\eta_v = 1 + c - c(P_2/P_1)^{1/n}$
>
> **Work**
>
> $V_D = 0.06733$; $\eta_v = 0.8998$; $V_1 = 0.06058$ m³/s
>
> **Answer:** $η_v = 0.8998$; $V_1 = 0.06058$ m³/s

> [!question]- Part 2. Find the free air capacity.
> **Hint**
>
> $P_FV_F/T_F = P_1V_1/T_1$
>
> **Work**
>
> $V_F = 0.05717$ m³/s
>
> **Answer:** $V_F = 0.05717$ m³/s

### ACA9

A single-acting reciprocating compressor, 0.3 m by 0.3 m, runs at 500 rpm with 0.05 clearance. Air enters at 100 kPa (taken as the cylinder inlet pressure) and is delivered at 1200 kPa; $n$ = 1.3.

> [!question]- Part 1. Find the volumetric efficiency and the suction volume.
> **Hint**
>
> $\eta_v = 1 + c - c(P_2/P_1)^{1/n}$
>
> **Work**
>
> $\eta_v = 0.7118$; $V_1 = 0.12579$ m³/s
>
> **Answer:** $η_v = 0.7118$; $V_1 = 0.12579$ m³/s

> [!question]- Part 2. Find the compressor power.
> **Hint**
>
> $W = nP_1V_1/(n-1)\,[(P_2/P_1)^{(n-1)/n} - 1]$
>
> **Work**
>
> $W = 42.21$ kW
>
> **Answer:** $W = 42.21$ kW

### ACA10

A single-acting air compressor has a displacement of 0.2 m³/s and a piston speed of 120 m/min.

> [!question]- Part 1. Find the cylinder diameter in mm.
> **Hint**
>
> $v_p = 2LN$, so $LN = v_p/2$; then $V_D = (\pi/4)D^2(LN)$
>
> **Work**
>
> $LN = 60.0$ m/min; $D = 504.6$ mm
>
> **Answer:** $D = 504.6$ mm


## Terms

> [!question]- ACT1. Compressor
> A machine that raises the pressure of a gas by reducing its volume.

> [!question]- ACT2. Piston displacement
> Volume swept by the piston from top to bottom dead centre per unit time.

> [!question]- ACT3. Clearance
> Volume left above the piston at the end of the stroke, as a fraction of displacement.

> [!question]- ACT4. Volumetric efficiency
> Actual volume drawn in at intake conditions over piston displacement.

> [!question]- ACT5. Free air capacity
> Capacity restated at the surrounding (atmospheric) pressure and temperature.

> [!question]- ACT6. Intercooler
> Heat exchanger between stages that returns the air to near its inlet temperature.

> [!question]- ACT7. Aftercooler
> Cools the final discharge and condenses moisture out of the compressed air.

> [!question]- ACT8. Compression ratio per stage
> Equal for every stage when the work is a minimum: $r = (P_f/P_1)^{1/s}$.

> [!question]- ACT9. Mean effective pressure
> Work per cycle over displacement: $P_m = W/V_D$.

> [!question]- ACT10. Compressor efficiency
> Compressor (air) power over brake power at the shaft.

> [!question]- ACT11. Rotary compressor use
> Large quantities of air at low pressure.

> [!question]- ACT12. Centrifugal compressor
> Static pressure of the air rises in the impeller and in the diffuser.


## Theory check

> [!question]- ACQ1. Why does clearance lower capacity but not the work per kg?
> The trapped gas re-expands and returns its work; only the intake volume falls.

> [!question]- ACQ2. Why is $P_x = \sqrt{P_1P_2}$ used with absolute pressures?
> The ratio $P_x/P_1 = P_2/P_x$ holds for absolute pressures; gage values break it (ALCO No. 11).

> [!question]- ACQ3. Why does intercooling reduce work?
> Cooling the air between stages brings its volume down before the second stage, so the second stage works on denser air.

> [!question]- ACQ4. What happens to the saving if the intercooler fails?
> The air enters the second stage hot, the compression is nearly a single stage, and power rises (ALCO No. 35: about 11 %).

> [!question]- ACQ5. Does an increase of discharge pressure raise or lower $\eta_v$?
> Lower: the trapped gas re-expands farther.

> [!question]- ACQ6. A compressor problem does not say single or double acting. Which do you assume?
> Single acting, unless the statement says double acting.

> [!question]- ACQ7. Why does isothermal work set the lower bound?
> Constant-temperature compression needs the least work between two pressures; polytropic and isentropic need more.

> [!question]- ACQ8. Does intercooling help a Brayton cycle?
> Yes for the net work, but it raises the heat added, so thermal efficiency can fall unless a regenerator is added.
