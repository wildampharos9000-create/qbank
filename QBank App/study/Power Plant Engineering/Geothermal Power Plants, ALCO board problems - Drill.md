---
type: drill-set
generated: drill_to_md
drill: ppe-geothermal-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "9.11 Geothermal Power Plants (ALCO additions)"
companion: "[[P4C.11 Geothermal Power Plants]]"
board-subject: PIPE
tags:
  - drill
---
# Geothermal Power Plants, ALCO board problems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.11 Geothermal Power Plants]].

## Formulas from memory

> [!question]- GAF1. Steam fraction when the tank enthalpies are given
> $x = \dfrac{h_1 - h_f}{h_g - h_f}$ (or $h_{fg}$ in the denominator); $\dot m_s = x\,\dot m_g$

> [!question]- GAF2. Overall plant efficiency in the ALCO key
> $\eta_o = \dfrac{\text{output}}{\dot m_g\,h_1}$, the whole well-water flow times its enthalpy

> [!question]- GAF3. Steam flow from the electrical output
> $\dot m_s = \dfrac{EP}{\eta_g\,\eta_T\,(h_3 - h_4)}$ when $h_3 - h_4$ is the ideal drop

> [!question]- GAF4. Number of wells
> $n = \dot m_g/\dot m_{\text{well}}$, rounded up unless the result is whole

> [!question]- GAF5. Turbine exhaust enthalpy from the turbine power
> $h_4 = h_3 - W_T/\dot m_s$

> [!question]- GAF6. Absolute pressure from a vacuum in inches of mercury
> $P = (B - \text{vac})\dfrac{0.101325}{29.92}$ MPa, with $B$ and the vacuum in in Hg


## Problems with fresh numbers

### GAN1

Ground water flows at 1200000 kg/h in a geothermal plant. The quality after throttling is 0.2. The enthalpy change of the steam across the turbine is 600 kJ/kg.

> [!question]- Part 1. Find the steam flow in kg/s.
> **Hint**
>
> $\dot m_s = x\dot m_g$
>
> **Work**
>
> $\dot m_s = 0.2(1200000)/3600 = 66.67$ kg/s
>
> **Answer:** $m_s = 66.67$ kg/s

> [!question]- Part 2. Find the turbine power in MW.
> **Hint**
>
> $W_T = \dot m_s\Delta h$
>
> **Work**
>
> $W_T = 66.67(600) = 40.00$ MW
>
> **Answer:** $W_T = 40.00$ MW

### GAN2

Ground water of enthalpy 650 kJ/kg enters a flash tank. The hot water in the tank has $h_f$ = 480 kJ/kg and the steam to the turbine has $h_g$ = 2700 kJ/kg. The ground-water flow is 60 kg/s.

> [!question]- Part 1. Find the steam fraction.
> **Hint**
>
> $x = (h_1 - h_f)/(h_g - h_f)$
>
> **Work**
>
> $x = (650 - 480)/(2700 - 480) = 0.0766$
>
> **Answer:** $x = 0.07658$

> [!question]- Part 2. Find the steam flow to the turbine.
> **Hint**
>
> $\dot m_s = x\dot m_g$
>
> **Work**
>
> $\dot m_s = 0.0766(60) = 4.59$ kg/s
>
> **Answer:** $m_s = 4.595$ kg/s

### GAN3

A geothermal turbine takes 3 kg/s of steam at $h_3$ = 2780 kJ/kg and delivers 1000 kW. The condenser outlet has $h_5$ = 210 kJ/kg and the cooling water rises 8 °C ($c_p$ = 4.187 kJ/kg·K).

> [!question]- Part 1. Find the turbine exhaust enthalpy.
> **Hint**
>
> $h_4 = h_3 - W_T/\dot m_s$
>
> **Work**
>
> $h_4 = 2780 - 1000/3 = 2,447$ kJ/kg
>
> **Answer:** $h_4 = 2,447$ kJ/kg

> [!question]- Part 2. Find the cooling-water flow.
> **Hint**
>
> $\dot m_s(h_4 - h_5) = \dot m_w c_p\Delta t$
>
> **Work**
>
> $\dot m_w = 3(2,447 - 210)/(4.187 \times 8) = 200.32$ kg/s
>
> **Answer:** $m_w = 200.32$ kg/s

### GAN4

A 15 MW geothermal plant passes 30 kg/s of steam to the turbine. The quality after throttling is 0.3 and the ground water has an enthalpy of 700 kJ/kg.

> [!question]- Part 1. Find the ground-water flow.
> **Hint**
>
> $\dot m_g = \dot m_s/x$
>
> **Work**
>
> $\dot m_g = 30/0.3 = 100.0$ kg/s
>
> **Answer:** $m_g = 100.0$ kg/s

> [!question]- Part 2. Find the overall efficiency.
> **Hint**
>
> $\eta_o = P/(\dot m_g h_1)$
>
> **Work**
>
> $\eta_o = 15(1000)/(100.0 \times 700) = 21.43$ %
>
> **Answer:** $η_o = 21.43$ %

### GAN5

A 16000 kW geothermal plant has generator and turbine efficiencies of 0.9 and 0.85. The quality after throttling is 0.2, each well delivers 250000 kg/h, and the turbine enthalpy drop is 500 kJ/kg.

> [!question]- Part 1. Find the steam flow in kg/s.
> **Hint**
>
> $\dot m_s = P/(\eta_g\eta_T\Delta h)$
>
> **Work**
>
> $\dot m_s = 16000/(0.9 \times 0.85 \times 500) = 41.83$ kg/s
>
> **Answer:** $m_s = 41.83$ kg/s

> [!question]- Part 2. Find the number of wells (calculated, then rounded up).
> **Hint**
>
> $\dot m_g = \dot m_s/x$; divide by the flow of one well
>
> **Work**
>
> $\dot m_g = 752,941$ kg/h; $n = 3.01$, so 4 wells
>
> **Answer:** $n = 3.012$ wells; $n (rounded up) = 4.000$ wells

### GAN6

Well water at 20 MPa and 300 °C ($h_1$ = 1333.3 kJ/kg) is throttled to 1.5 MPa ($h_f$ = 844.89, $h_{fg}$ = 1947.3, $h_g$ = 2792.2 kJ/kg, $s_g$ = 6.4448 kJ/kg·K). The steam expands to 1 atm ($h_f$ = 419.04, $h_{fg}$ = 2257 kJ/kg, $s_f$ = 1.3069, $s_{fg}$ = 6.048 kJ/kg·K). The turbine efficiency is 0.75 and the turbine output 8 MW.

> [!question]- Part 1. Find the steam fraction after throttling and the exhaust enthalpy.
> **Hint**
>
> $x_2 = (h_1 - h_f)/h_{fg}$; $s_4 = s_3$
>
> **Work**
>
> $x_2 = 0.2508$; $x_4 = 0.8495$; $h_4 = 2,336.4$ kJ/kg
>
> **Answer:** $x_2 = 0.2508$; $h_4 = 2,336.4$ kJ/kg

> [!question]- Part 2. Find the overall plant efficiency.
> **Hint**
>
> $\eta_o = W_T/(\dot m_g h_1)$
>
> **Work**
>
> $\dot m_s = 23.40$; $\dot m_g = 93.3$ kg/s; $\eta_o = 6.43$ %
>
> **Answer:** $η_o = 6.431$ %

### GAN7

Saturated well water at 700 kPa ($h_f$ = 697.22 kJ/kg) is flashed to 500 kPa ($h_f$ = 640.23, $h_{fg}$ = 2108.5, $h_g$ = 2748.7 kJ/kg). The well flow is 25 kg/s. The steam expands isentropically to 15 kPa (exhaust $h_4$ = 2211 kJ/kg from the Mollier chart, condensate $h_f$ = 225.94 kJ/kg). The cooling water rises 8 °C.

> [!question]- Part 1. Find the steam flow.
> **Hint**
>
> $x_2 = (h_1 - h_f)/h_{fg}$, $\dot m_s = x_2\dot m_g$
>
> **Work**
>
> $x_2 = 0.0270$; $\dot m_s = 0.676$ kg/s
>
> **Answer:** $m_s = 0.6757$ kg/s

> [!question]- Part 2. Find the power produced.
> **Hint**
>
> $W_T = \dot m_s(h_3 - h_4)$
>
> **Work**
>
> $W_T = 0.676(2748.7 - 2211) = 363.3$ kW
>
> **Answer:** $W_T = 363.3$ kW

> [!question]- Part 3. Find the cooling-water flow.
> **Hint**
>
> $\dot m_s(h_4 - h_5) = \dot m_w c_p\Delta t$
>
> **Work**
>
> $\dot m_w = 40.04$ kg/s
>
> **Answer:** $m_w = 40.04$ kg/s

### GAN8

A turbine exhausts at 24 in Hg vacuum when the barometer reads 29.92 in Hg (standard atmosphere 29.92 in Hg = 0.101325 MPa).

> [!question]- Part 1. Find the exhaust pressure in kPa absolute.
> **Hint**
>
> absolute = barometer - vacuum, then convert
>
> **Work**
>
> $P = (29.92 - 24)(101.325/29.92) = 20.05$ kPa
>
> **Answer:** $P = 20.05$ kPa


## Terms

> [!question]- GAT1. Pressurized ground water
> Compressed liquid; read $h_1$ from the compressed-liquid table, or take $h_f$ at its temperature when only the temperature is given.

> [!question]- GAT2. Combined (mechanical-electrical) efficiency
> $\eta_m\eta_g$; divide the electrical output by it to get the turbine work.

> [!question]- GAT3. Choice letters that do not match
> ALCO Nos. 2, 7 and 8 print choices that omit the worked value; trust the worked number.

> [!question]- GAT4. Chart value of the exhaust enthalpy
> Read from the Mollier chart in the key, good to about 5 kJ/kg; choose the nearest option.


## Theory check

> [!question]- GAQ1. Does the wellhead pressure enter the arithmetic of a saturated-liquid flash problem?
> No. Only the saturation state of the well water fixes $h_1$; the wellhead pressure is a distractor.

> [!question]- GAQ2. Why is the overall efficiency of a flash plant so low when the turbine is 85 % efficient?
> It divides by the energy of all the well water, and most of it never reaches the turbine.

> [!question]- GAQ3. In No. 5 the answer is exactly 4.00 wells. How many wells?
> Four. Round up only when the result is not whole.

> [!question]- GAQ4. Generator output or turbine power: which is given?
> Read the wording: 'brake power of the turbine' is $W_T$; 'plant output' is electrical and is divided by $\eta_g$ (and $\eta_T$ if an ideal drop is used).

> [!question]- GAQ5. What does an unrounded $x_2$ change in ALCO No. 6?
> The answer moves from 7.26 % (with $x_2$ = 0.25) to 7.29 %, the printed choice.
