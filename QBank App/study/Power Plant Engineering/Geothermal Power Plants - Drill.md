---
type: drill-set
generated: drill_to_md
drill: geothermal
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Geothermal Power Plants (Agulan L7.0, Mallare Deck 7, Capote & Mandawe Ch. 11, ALCO, PIPE Reviewer Day 8)"
companion: "[[Geothermal Power Plants]]"
tags:
  - drill
---
# Geothermal Power Plants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Geothermal Power Plants]].

## Formulas from memory

> [!question]- G-a. Steam fraction after throttling: write $x_2$.
> $x_2 = (h_1 - h_{f2}) / h_{fg2}$

> [!question]- G-b. Steam flow and brine flow from the well-water flow $\dot m_g$.
> $\dot m_s = x_2\,\dot m_g$
>
> $\dot m_b = (1 - x_2)\,\dot m_g$

> [!question]- G-c. Isentropic exhaust quality $x_4$ and enthalpy $h_4$.
> $x_4 = (s_3 - s_{f4}) / s_{fg4}$
>
> $h_4 = h_{f4} + x_4\,h_{fg4}$

> [!question]- G-d. Actual turbine power $W_T'$.
> $W_T' = \dot m_s (h_3 - h_4)\,e_t$

> [!question]- G-e. Power chain from turbine to generator terminals.
> $BP = e_m\,W_T'$
>
> $EP = e_g\,BP$

> [!question]- G-f. Cooling-water flow $\dot m_w$.
> $\dot m_w = \dot m_s (h_4' - h_5) / [c_{pw}(t_{w2} - t_{w1})]$

> [!question]- G-g. Geothermal thermal efficiency (actual).
> $e_{th}' = W_T' / (\dot m_g\,h_1)$  (all the well water, not just the steam)

> [!question]- G-h. Binary plant: working-fluid flow and net power.
> $\dot m_{wf} = Q_{in} / (h_1 - h_4)$
>
> $W_{net} = W_T - W_P - W_{fan}$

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


## Flash, turbine and power

### G1

Well water $h_1 = 1200$ kJ/kg is flashed to a pressure where $h_f = 800$ and $h_{fg} = 2000$ kJ/kg.

> [!question]- Part 1. Find $x_2$.
> **Hint**
>
> $x_2 = (h_1 - h_{f2})/h_{fg2}$
>
> **Work**
>
> $x_2 = (1200 - 800)/2000 = 0.20$
>
> **Answer:** $x_2 = 0.2000$

### G2

$\dot m_g = 300$ kg/s, $x_2 = 0.25$.

> [!question]- Part 1. Find the steam flow to the turbine.
> **Hint**
>
> $\dot m_s = x_2\,\dot m_g$
>
> **Work**
>
> $\dot m_s = 0.25 \times 300 = 75$ kg/s
>
> **Answer:** $\dot m_s = 75$ kg/s

### G3

$\dot m_g = 250$ kg/s, $x_2 = 0.18$.

> [!question]- Part 1. Find the brine flow to the injection well.
> **Hint**
>
> $\dot m_b = (1 - x_2)\,\dot m_g$
>
> **Work**
>
> $\dot m_b = 0.82 \times 250 = 205$ kg/s
>
> **Answer:** $\dot m_b = 205$ kg/s

### G4

The turbine needs 40 kg/s of steam and $x_2 = 0.16$.

> [!question]- Part 1. How much well water is needed?
> **Hint**
>
> $\dot m_g = \dot m_s / x_2$
>
> **Work**
>
> $\dot m_g = 40 / 0.16 = 250$ kg/s
>
> **Answer:** $\dot m_g = 250$ kg/s

### G5

The condenser reads 700 mmHg vacuum; the atmosphere is 760 mmHg.

> [!question]- Part 1. Find the absolute pressure.
> **Hint**
>
> $P_{abs} = P_{atm} - P_{vac}$, then $\times\,101.325/760$
>
> **Work**
>
> $P_{abs} = 760 - 700 = 60$ mmHg
>
> $P_{abs} = 60 \times 101.325/760 = 8.00$ kPa
>
> **Answer:** $P_{abs} = 7.999342$ kPa

### G6

$s_3 = 6.5$ kJ/kg·K. At the condenser pressure $s_f = 0.8$ and $s_{fg} = 7.2$ kJ/kg·K.

> [!question]- Part 1. Find $x_4$.
> **Hint**
>
> $x_4 = (s_3 - s_{f4})/s_{fg4}$
>
> **Work**
>
> $x_4 = (6.5 - 0.8)/7.2 = 0.7917$
>
> **Answer:** $x_4 = 0.7917$

### G7

Steam leaves a turbine with quality $x_4 = 0.7917$. At the condenser pressure, $h_f = 230$ and $h_{fg} = 2370$ kJ/kg.

> [!question]- Part 1. Find $h_4$.
> **Hint**
>
> $h_4 = h_{f4} + x_4\,h_{fg4}$
>
> **Work**
>
> $h_4 = 230 + 0.7917 \times 2370 = 2{,}106.33$ kJ/kg
>
> **Answer:** $h_4 = 2106.329$ kJ/kg

### G8

$\dot m_s = 50$ kg/s, $h_3 = 2780$, $h_4 = 2150$ kJ/kg.

> [!question]- Part 1. Find the ideal turbine power.
> **Hint**
>
> $W_T = \dot m_s(h_3 - h_4)$
>
> **Work**
>
> $W_T = 50 \times 630 = 31{,}500$ kW
>
> **Answer:** $W_T = 31500$ kW

### G9

Steam enters a turbine at $\dot m_s = 50$ kg/s and $h_3 = 2780$ kJ/kg. The ideal (isentropic) exhaust enthalpy is $h_4 = 2150$ kJ/kg. The turbine efficiency is 80 %.

> [!question]- Part 1. Find the actual turbine power.
> **Hint**
>
> $W_T' = \dot m_s(h_3 - h_4)\,e_t$
>
> **Work**
>
> $W_T' = 50 \times 630 \times 0.80 = 25{,}200$ kW
>
> **Answer:** $W_T' = 25200$ kW

### G10

Steam enters a turbine at $h_3 = 2780$ kJ/kg. The ideal (isentropic) exhaust enthalpy is $h_4 = 2150$ kJ/kg. The turbine efficiency is 80 %.

> [!question]- Part 1. Find the actual exhaust enthalpy $h_4'$.
> **Hint**
>
> $h_4' = h_3 - e_t(h_3 - h_4)$
>
> **Work**
>
> $h_4' = 2780 - 0.80 \times 630 = 2{,}276$ kJ/kg
>
> **Answer:** $h_4' = 2276$ kJ/kg

### G11

$h_3 = 2800$, ideal $h_4 = 2100$, actual $h_4' = 2300$ kJ/kg.

> [!question]- Part 1. Find the turbine efficiency.
> **Hint**
>
> $e_t = (h_3 - h_4')/(h_3 - h_4)$
>
> **Work**
>
> $e_t = 500/700 = 71.4$ %
>
> **Answer:** $e_t = 71.43$ %

### G12

$W_T' = 20{,}000$ kW; mechanical loss is 2 % of the shaft power.

> [!question]- Part 1. Find the brake power.
> **Hint**
>
> $BP = e_m W_T'$, with $e_m = 1 - \text{loss}$
>
> **Work**
>
> $BP = 0.98 \times 20{,}000 = 19{,}600$ kW
>
> **Answer:** $BP = 19600$ kW

### G13

$BP = 19{,}600$ kW, generator efficiency 96 %.

> [!question]- Part 1. Find the electric power.
> **Hint**
>
> $EP = e_g\,BP$
>
> **Work**
>
> $EP = 0.96 \times 19{,}600 = 18{,}816$ kW
>
> **Answer:** $EP = 18816$ kW

### G14

The plant delivers $EP = 18{,}000$ kW; $e_m = 0.97$, $e_g = 0.95$.

> [!question]- Part 1. Find the turbine power.
> **Hint**
>
> $W_T' = EP/(e_m e_g)$
>
> **Work**
>
> $W_T' = 18{,}000/(0.97 \times 0.95) = 19{,}533.4$ kW
>
> **Answer:** $W_T' = 19533.36951$ kW


## Wells, condenser and efficiency

### G15

The plant needs 500 kg/s of well water; each well gives 70 kg/s.

> [!question]- Part 1. How many wells?
> **Hint**
>
> $n = \dot m_g/\dot m_{well}$, then round up
>
> **Work**
>
> $n = 500/70 = 7.14$, round up to 8 wells
>
> **Answer:** $n = 8$ wells

### G16

$\dot m_s = 30$ kg/s, $h_4' = 2250$, condensate $h_5 = 200$ kJ/kg.

> [!question]- Part 1. Find the heat rejected.
> **Hint**
>
> $Q_R = \dot m_s(h_4' - h_5)$
>
> **Work**
>
> $Q_R = 30 \times 2050 = 61{,}500$ kW
>
> **Answer:** $Q_R = 61500$ kW

### G17

$Q_R = 61{,}500$ kW; the cooling water rises 8 °C; $c_{pw} = 4.187$ kJ/kg·°C.

> [!question]- Part 1. Find the cooling-water mass flow.
> **Hint**
>
> $\dot m_w = Q_R/[c_{pw}\,\Delta t_w]$
>
> **Work**
>
> $\dot m_w = 61{,}500/(4.187 \times 8) = 1{,}836.04$ kg/s
>
> **Answer:** $\dot m_w = 1836.040124$ kg/s

### G18

Convert $\dot m_w = 1836.04$ kg/s to a volume flow ($\rho_w = 1000$ kg/m³).

> [!question]- Part 1. Find $\dot V_w$.
> **Hint**
>
> $\dot V_w = \dot m_w/\rho_w$
>
> **Work**
>
> $\dot V_w = 1.836$ m³/s
>
> **Answer:** $\dot V_w = 1.836$ m³/s

### G19

$\dot m_g = 300$ kg/s, $h_1 = 1100$ kJ/kg, $W_T' = 20{,}000$ kW, $EP = 18{,}500$ kW.

> [!question]- Part 1. Find the thermal efficiency and the overall efficiency.
> **Hint**
>
> $e_{th}' = W_T'/(\dot m_g h_1)$; $e_{overall} = EP/(\dot m_g h_1)$
>
> **Work**
>
> $\dot m_g h_1 = 330{,}000$ kW
>
> $e_{th}' = 20{,}000/330{,}000 = 6.06$ %
>
> $e_{overall} = 18{,}500/330{,}000 = 5.61$ %
>
> **Answer:** $e_{th}' = 6.061$ %; $e_{overall} = 5.606$ %


## Binary plant

### G20

100 kg/s of geothermal water enters the heat exchanger with $h = 650$ kJ/kg and leaves with $h = 400$ kJ/kg.

> [!question]- Part 1. Find the heat input.
> **Hint**
>
> $Q_{in} = \dot m_{geo}(h_{w,in} - h_{w,out})$
>
> **Work**
>
> $Q_{in} = 100 \times 250 = 25{,}000$ kW
>
> **Answer:** $Q_{in} = 25000$ kW

### G21

$Q_{in} = 25{,}000$ kW. Working fluid: turbine inlet $h_1 = 760$, pump exit $h_4 = 280$ kJ/kg.

> [!question]- Part 1. Find the working-fluid flow.
> **Hint**
>
> $\dot m_{wf} = Q_{in}/(h_1 - h_4)$
>
> **Work**
>
> $\dot m_{wf} = 25{,}000/480 = 52.08$ kg/s
>
> **Answer:** $\dot m_{wf} = 52.083333$ kg/s

### G22

$\dot m_{wf} = 52.08$ kg/s; $h_1 = 760$, $h_2 = 690$, $h_3 = 280$, $h_4 = 286$ kJ/kg; fans take 15 % of the turbine output.

> [!question]- Part 1. Find the net power.
> **Hint**
>
> $W_{net} = W_T - W_P - W_{fan}$
>
> **Work**
>
> $W_T = 52.08 \times 70 = 3645.6$ kW
>
> $W_P = 52.08 \times 6 = 312.5$ kW
>
> $W_{fan} = 0.15 \times 3645.6 = 546.8$ kW
>
> $W_{net} = 2786.3$ kW
>
> **Answer:** $W_{net} = 2786.28$ kW

### G23

A binary plant receives $Q_{in} = 25{,}000$ kW from the geothermal water and delivers a net power of $W_{net} = 2786.3$ kW.

> [!question]- Part 1. Find the binary-cycle efficiency.
> **Hint**
>
> $e_{th} = W_{net}/Q_{in}$
>
> **Work**
>
> $e_{th} = 2786.3/25{,}000 = 11.15$ %
>
> **Answer:** $e_{th} = 11.15$ %


## Lesson problems, step by step

### P1. Problem 1. Maximum power and thermal efficiency

1,500,000 kg/h of groundwater at 17.5 MPa, 330 °C is throttled to 1.75 MPa; a separator delivers saturated steam at 1.75 MPa to the turbine. Turbine discharge 635 mmHg vacuum; turbine efficiency 75 %; mechanical loss 1.5 % of shaft power; generator efficiency 97 %; atmospheric pressure 762 mmHg abs.

$h_1 = h_f$ at 330 °C $= 1525.74$. At 1.75 MPa: $h_f = 878.32$, $h_{fg} = 1916.96$, $h_g = 2795.28$ kJ/kg, $s_g = 6.3878$ kJ/kg·K. At 16.932 kPa (interpolated between 15 and 20 kPa): $h_f = 235.78$, $h_{fg} = 2366.64$, $s_f = 0.7846$, $s_{fg} = 7.1839$.

> [!question]- Part 1. Flash: find $x_2$.
> **Hint**
>
> $x_2 = (h_1 - h_{f2})/h_{fg2}$ with $h_1 = h_f$ at 330 °C (class method)
>
> **Work**
>
> $x_2 = (1525.74 - 878.32)/1916.96 = 0.3377$
>
> **Answer:** $x_2 = 0.3377$

> [!question]- Part 2. Find the steam flow to the turbine.
> **Hint**
>
> $\dot m_g = 1{,}500{,}000/3600$; $\dot m_s = x_2\,\dot m_g$
>
> **Work**
>
> $\dot m_g = 416.667$ kg/s
>
> $\dot m_s = 0.3377 \times 416.667 = 140.72$ kg/s
>
> **Answer:** $\dot m_s = 140.721942$ kg/s

> [!question]- Part 3. Find the condenser pressure in kPa.
> **Hint**
>
> $P_4 = P_{atm} - P_{vac}$, then mmHg to kPa
>
> **Work**
>
> $P_4 = 762 - 635 = 127$ mmHg
>
> $P_4 = 127 \times 101.325/760 = 16.932$ kPa
>
> **Answer:** $P_4 = 16.932$ kPa

> [!question]- Part 4. Using the interpolated row at 16.932 kPa, find $x_4$ and $h_4$.
> **Hint**
>
> $x_4 = (s_3 - s_{f4})/s_{fg4}$; $h_4 = h_{f4} + x_4 h_{fg4}$
>
> **Work**
>
> $x_4 = (6.3878 - 0.7846)/7.1839 = 0.7800$
>
> $h_4 = 235.78 + 0.7800 \times 2366.64 = 2081.67$ kJ/kg
>
> **Answer:** $x_4 = 0.7800$; $h_4 = 2081.667829$ kJ/kg

> [!question]- Part 5. Find the actual turbine power.
> **Hint**
>
> $W_T' = \dot m_s(h_3 - h_4)\,e_t$
>
> **Work**
>
> $W_T' = 140.72 \times 713.61 \times 0.75 = 75,315.7$ kW
>
> **Answer:** $W_T' = 75315.66771$ kW

> [!question]- Part 6. Find the maximum (electric) power.
> **Hint**
>
> $BP = e_m W_T'$ with $e_m = 0.985$; $EP = e_g BP$
>
> **Work**
>
> $BP = 0.985 \times 75,315.7 = 74,185.9$ kW
>
> $EP = 0.97 \times 74,185.9 = 71,960.4$ kW (about 71.9 MW)
>
> **Answer:** $EP = 71960.35471$ kW

> [!question]- Part 7. Find the thermal efficiency.
> **Hint**
>
> $e_{th}' = W_T'/(\dot m_g h_1)$
>
> **Work**
>
> $\dot m_g h_1 = 635,725.0$ kW
>
> $e_{th}' = 11.85$ % (overall, on $EP$: 11.32 %)
>
> **Answer:** $e_{th}' = 11.85$ %

### P2. Problem 2. Number of wells

Output 16,000 kW; mechanical-electrical efficiency 80 %. Groundwater at 17.0 MPa, 280 °C enters a flash chamber at 1.4 MPa; saturated vapor at 1.4 MPa enters the turbine and exhausts at 0.1 MPa. One well gives 195,000 kg/h.

$h_1 = h_f$ at 280 °C $= 1236.67$. At 1.4 MPa: $h_f = 830.13$, $h_{fg} = 1958.76$, $h_g = 2788.89$, $s_g = 6.4675$. At 100 kPa: $h_f = 417.44$, $h_{fg} = 2257.51$, $s_f = 1.3026$, $s_{fg} = 6.0562$.

> [!question]- Part 1. Find the turbine power.
> **Hint**
>
> $W_T = EP/e_{me}$ (no turbine efficiency given, so the expansion is ideal)
>
> **Work**
>
> $W_T = 16{,}000/0.80 = 20{,}000$ kW
>
> **Answer:** $W_T = 20000$ kW

> [!question]- Part 2. Find $x_2$.
> **Hint**
>
> $x_2 = (h_1 - h_{f2})/h_{fg2}$
>
> **Work**
>
> $x_2 = (1236.67 - 830.13)/1958.76 = 0.2075$
>
> **Answer:** $x_2 = 0.2076$

> [!question]- Part 3. Find $h_4$ at 100 kPa.
> **Hint**
>
> $x_4 = (s_3 - s_f)/s_{fg}$; $h_4 = h_f + x_4 h_{fg}$
>
> **Work**
>
> $x_4 = (6.4675 - 1.3026)/6.0562 = 0.8528$
>
> $h_4 = 417.44 + 0.8528 \times 2257.51 = 2342.71$ kJ/kg
>
> **Answer:** $h_4 = 2342.708881$ kJ/kg

> [!question]- Part 4. Find the steam flow and the well-water flow.
> **Hint**
>
> $\dot m_s = W_T/(h_3 - h_4)$; $\dot m_g = \dot m_s/x_2$
>
> **Work**
>
> $\dot m_s = 20{,}000/446.18 = 44.82$ kg/s
>
> $\dot m_g = 44.82/0.2075 = 215.97$ kg/s
>
> **Answer:** $\dot m_s = 44.824846$ kg/s; $\dot m_g = 215.971653$ kg/s

> [!question]- Part 5. How many wells?
> **Hint**
>
> $n = \dot m_g/\dot m_{well}$, round up
>
> **Work**
>
> $\dot m_{well} = 195{,}000/3600 = 54.167$ kg/s
>
> $n = 215.97/54.167 = 3.99$, so 4 wells
>
> **Answer:** $n = 4$ wells

### P3. Problem 3. Well-water flow for 50 MW

Well water at 204 °C; separator at 1.04 MPa; direct-contact condenser at 0.034 MPa; turbine efficiency 0.75; cycle output 50 MW.

Interpolated: $h_1 = h_f$ at 204 °C $= 870.47$. At 1.04 MPa: $h_f = 770.09$, $h_{fg} = 2008.45$, $h_g = 2778.54$, $s_g = 6.5718$. At 34 kPa: $h_f = 300.57$, $h_{fg} = 2328.58$, $s_f = 0.9767$, $s_{fg} = 6.7513$.

> [!question]- Part 1. Find $x_2$.
> **Hint**
>
> $x_2 = (h_1 - h_{f2})/h_{fg2}$
>
> **Work**
>
> $x_2 = (870.47 - 770.09)/2008.45 = 0.04998$
>
> **Answer:** $x_2 = 0.04998$

> [!question]- Part 2. Find the ideal exhaust enthalpy $h_4$.
> **Hint**
>
> $x_4 = (s_3 - s_{f4})/s_{fg4}$; $h_4 = h_{f4} + x_4 h_{fg4}$
>
> **Work**
>
> $x_4 = (6.5718 - 0.9767)/6.7513 = 0.8287$
>
> $h_4 = 300.57 + 0.8287 \times 2328.58 = 2230.35$
>
> **Answer:** $h_4 = 2230.354803$ kJ/kg

> [!question]- Part 3. Find the actual work per kg of steam.
> **Hint**
>
> $w_T' = e_t(h_3 - h_4)$
>
> **Work**
>
> $w_T' = 0.75 \times 548.19 = 411.14$ kJ/kg
>
> **Answer:** $w_T' = 411.138898$ kJ/kg

> [!question]- Part 4. Find the well-water flow.
> **Hint**
>
> $\dot m_s = 50{,}000/w_T'$; $\dot m_g = \dot m_s/x_2$
>
> **Work**
>
> $\dot m_s = 50{,}000/411.14 = 121.61$ kg/s
>
> $\dot m_g = 121.61/0.04998 = 2,433$ kg/s (class deck: 2441; a small $x_2$ magnifies table differences)
>
> **Answer:** $\dot m_g = 2433.251781$ kg/s

### P4. Problem 4. Cooling-water volume flow

Turbine power 2 MW; turbine-inlet enthalpy 2500 kJ/kg; steam 2.5 kg/s; condenser-outlet enthalpy 300 kJ/kg; cooling-water rise 10 °C.

> [!question]- Part 1. Find the turbine exhaust enthalpy.
> **Hint**
>
> $W_T = \dot m_s(h_3 - h_4)$
>
> **Work**
>
> $2000 = 2.5(2500 - h_4)$, so $h_4 = 1700$ kJ/kg
>
> **Answer:** $h_4 = 1700$ kJ/kg

> [!question]- Part 2. Find the heat rejected in the condenser.
> **Hint**
>
> $Q_R = \dot m_s(h_4 - h_5)$
>
> **Work**
>
> $Q_R = 2.5 \times 1400 = 3500$ kW
>
> **Answer:** $Q_R = 3500$ kW

> [!question]- Part 3. Find the cooling-water volume flow.
> **Hint**
>
> $\dot m_w = Q_R/(c_{pw}\Delta t)$; $\dot V_w = \dot m_w/1000$
>
> **Work**
>
> $\dot m_w = 3500/41.87 = 83.59$ kg/s
>
> $\dot V_w = 0.0836$ m³/s (83.6 L/s)
>
> **Answer:** $\dot V_w = 0.08359$ m³/s

### P5. Problem 5. Binary plant with isobutane

Geothermal water at 150 °C, 150 kg/s, leaves the heat exchanger at 90 °C. Isobutane: turbine inlet 3.25 MPa, 145 °C; exit 80 °C, 400 kPa; air-cooled condenser; pump efficiency 90 %. Isobutane: $h_1 = 755.05$, $h_2 = 691.01$, $h_3 = 270.83$, $h_4 = 276.65$ kJ/kg (the given $h_4$ already includes the pump efficiency).

$h_f$ at 150 °C $= 632.25$; at 90 °C $= 376.97$ kJ/kg.

> [!question]- Part 1. Find the heat from the geothermal water.
> **Hint**
>
> $Q_{in} = \dot m_{geo}(h_{f,150} - h_{f,90})$
>
> **Work**
>
> $Q_{in} = 150(632.25 - 376.97) = 38,292.0$ kW
>
> **Answer:** $Q_{in} = 38292$ kW

> [!question]- Part 2. (a) Find the isobutane flow.
> **Hint**
>
> $\dot m = Q_{in}/(h_1 - h_4)$
>
> **Work**
>
> $\dot m = 38,292.0/478.40 = 80.04$ kg/s
>
> **Answer:** $\dot m_{iso} = 80.041806$ kg/s

> [!question]- Part 3. (b) Find the net power if the fans take 15 % of the turbine output.
> **Hint**
>
> $W_{net} = W_T - W_P - 0.15\,W_T$
>
> **Work**
>
> $W_T = 80.04 \times 64.04 = 5125.9$ kW
>
> $W_P = 80.04 \times 5.82 = 465.8$ kW
>
> $W_{fan} = 768.9$ kW
>
> $W_{net} = 3891.2$ kW
>
> **Answer:** $W_{net} = 3891.152358$ kW

> [!question]- Part 4. (c) Find the thermal efficiency.
> **Hint**
>
> $e_{th} = W_{net}/Q_{in}$
>
> **Work**
>
> $e_{th} = 3891.2/38,292.0 = 10.16$ %
>
> **Answer:** $e_{th} = 10.16$ %


## Timed-drill problems

### 1A. Drill 1-A. Single-flash plant, full chain

A single-flash plant receives 150 kg/s of saturated water at 250 °C, flashed to 600 kPa. Saturated steam enters the turbine; exhaust at 10 kPa. Turbine efficiency 80 %, mechanical efficiency 98 %, generator efficiency 96 %. The surface condenser delivers saturated liquid at 10 kPa; cooling water rises 10 °C.

250 °C: $h_f = 1085.69$. 600 kPa: $h_f = 670.50$, $h_{fg} = 2085.64$, $h_g = 2756.14$, $s_g = 6.7592$. 10 kPa: $h_f = 191.81$, $h_{fg} = 2392.07$, $s_f = 0.6492$, $s_{fg} = 7.4997$.

> [!question]- Part 1. (a) Find the steam flow and the brine flow.
> **Hint**
>
> $x_2 = (h_1 - h_{f2})/h_{fg2}$; $\dot m_s = x_2\dot m_g$
>
> **Work**
>
> $x_2 = 415.19/2085.64 = 0.1991$
>
> $\dot m_s = 29.86$ kg/s, $\dot m_b = 120.14$ kg/s
>
> **Answer:** $\dot m_s = 29.860618$ kg/s; $\dot m_b = 120.139382$ kg/s

> [!question]- Part 2. (b) Find the electric power.
> **Hint**
>
> $x_4$, $h_4$, then $W_T' = \dot m_s e_t(h_3 - h_4)$, $EP = e_g e_m W_T'$
>
> **Work**
>
> $x_4 = 6.11/7.4997 = 0.8147$; $h_4 = 2140.63$
>
> $w_T' = 0.80 \times 615.51 = 492.41$ kJ/kg
>
> $W_T' = 14,703.7$ kW; $BP = 14,409.6$ kW; $EP = 13,833.2$ kW
>
> **Answer:** $EP = 13833.2067$ kW

> [!question]- Part 3. (c) Find the cooling-water flow.
> **Hint**
>
> $Q_R = \dot m_s(h_4' - h_5)$ with the ACTUAL exhaust $h_4' = h_3 - w_T'$
>
> **Work**
>
> $h_4' = 2263.73$ kJ/kg
>
> $Q_R = 29.86(2263.73 - 191.81) = 61,868.8$ kW
>
> $\dot m_w = 61,868.8/41.87 = 1477.6$ kg/s
>
> **Answer:** $\dot m_w = 1477.640693$ kg/s

> [!question]- Part 4. (d) Find the overall plant efficiency.
> **Hint**
>
> $e_{overall} = EP/(\dot m_g h_1)$
>
> **Work**
>
> $e = 13,833.2/(150 \times 1085.69) = 8.49$ %
>
> **Answer:** $e_{overall} = 8.494$ %

### 1B. Drill 1-B. Number of wells

A 25 MW (electric) geothermal plant uses saturated well water at 230 °C flashed to 500 kPa. Saturated steam enters the turbine (efficiency 78 %) and exhausts at 15 kPa. Mechanical-electrical efficiency is 94 %. Each well delivers 250,000 kg/h.

230 °C: $h_f = 990.21$. 500 kPa: $h_f = 640.19$, $h_{fg} = 2107.92$, $h_g = 2748.11$, $s_g = 6.8206$. 15 kPa: $h_f = 225.94$, $h_{fg} = 2372.37$, $s_f = 0.7548$, $s_{fg} = 7.2523$.

> [!question]- Part 1. Find the actual work per kg of steam.
> **Hint**
>
> $x_4$, $h_4$, then $w_T' = e_t(h_3 - h_4)$
>
> **Work**
>
> $x_4 = 0.8364$; $h_4 = 2210.18$
>
> $w_T' = 0.78 \times 537.93 = 419.58$ kJ/kg
>
> **Answer:** $w_T' = 419.583443$ kJ/kg

> [!question]- Part 2. Find the well-water flow.
> **Hint**
>
> $W_T' = EP/e_{me}$; $\dot m_s = W_T'/w_T'$; $\dot m_g = \dot m_s/x_2$
>
> **Work**
>
> $W_T' = 26,595.7$ kW; $\dot m_s = 63.39$ kg/s
>
> $x_2 = 0.1660$; $\dot m_g = 381.7$ kg/s
>
> **Answer:** $\dot m_g = 381.728931$ kg/s

> [!question]- Part 3. How many wells?
> **Hint**
>
> Round up
>
> **Work**
>
> $n = 381.7/69.44 = 5.50$, so 6 wells (5 give only 91 %)
>
> **Answer:** $n = 6$ wells

### 1C. Drill 1-C. Binary plant

A binary plant uses geothermal water at 160 °C, 120 kg/s, leaving the heat exchanger at 95 °C. Isobutane: turbine inlet 3.0 MPa, 140 °C; condenser at 0.45 MPa (air-cooled); fans take 12 % of the turbine output. Isobutane: $h_1 = 749.17$, $h_2 = 679.11$, $h_3 = 280.72$, $h_4 = 286.26$ kJ/kg.

$h_f$ at 160 °C $= 675.57$; at 95 °C $= 398.02$ kJ/kg.

> [!question]- Part 1. (a) Find the isobutane flow.
> **Hint**
>
> $Q_{in} = \dot m_{geo}\Delta h_w$; $\dot m = Q_{in}/(h_1 - h_4)$
>
> **Work**
>
> $Q_{in} = 120 \times 277.55 = 33,306.0$ kW
>
> $\dot m = 33,306.0/462.91 = 71.95$ kg/s
>
> **Answer:** $\dot m_{iso} = 71.949191$ kg/s

> [!question]- Part 2. (b) Find the net power.
> **Hint**
>
> $W_{net} = W_T - W_P - W_{fan}$
>
> **Work**
>
> $W_T = 5040.8$; $W_P = 398.6$; $W_{fan} = 604.9$
>
> $W_{net} = 4037.3$ kW
>
> **Answer:** $W_{net} = 4037.270564$ kW

> [!question]- Part 3. (c) Find the thermal efficiency.
> **Hint**
>
> $e_{th} = W_{net}/Q_{in}$
>
> **Work**
>
> $e_{th} = 12.12$ %
>
> **Answer:** $e_{th} = 12.12$ %


## Quick problems, Moran & Shapiro style

### MS-G1

Saturated vapor at 1 MPa expands in a turbine to 10 kPa. The actual exit enthalpy is 2250 kJ/kg.

1 MPa: $h_g = 2777.12$, $s_g = 6.585$. 10 kPa: $h_f$ = 191.81, $h_{fg}$ = 2392.07, $s_f$ = 0.6492, $s_{fg}$ = 7.4997.

> [!question]- Part 1. Find the isentropic turbine efficiency.
> **Hint**
>
> $x_{2s} = (s_1 - s_f)/s_{fg}$; $\eta_t = (h_1 - h_2)/(h_1 - h_{2s})$
>
> **Work**
>
> $x_{2s} = (6.585 - 0.6492)/7.4997 = 0.7915$
>
> $h_{2s} = 191.81 + 0.7915(2392.07) = 2085.07$
>
> $\eta_t = (2777.12 - 2250)/(2777.12 - 2085.07) = 76.2$ %
>
> **Answer:** $\eta_t = 76.17$ %

### MS-G2

Saturated liquid at 10 kPa ($v_f = 0.00101$ m³/kg) is pumped isentropically to 6 MPa.

> [!question]- Part 1. Find the pump work per kg.
> **Hint**
>
> $w_P = v_f(P_2 - P_1)$
>
> **Work**
>
> $w_P = 0.00101 \times 5990 = 6.05$ kJ/kg
>
> **Answer:** $w_P = 6.0499$ kJ/kg

### MS-G3

Saturated liquid at 200 °C from a geothermal well is throttled to 300 kPa.

200 °C: $h_f = 852.39$. 300 kPa: $h_f = 561.46$, $h_{fg} = 2163.44$ kJ/kg.

> [!question]- Part 1. What fraction of the water flashes to vapor?
> **Hint**
>
> $x = (h_1 - h_f)/h_{fg}$ at 300 kPa
>
> **Work**
>
> $x = (852.39 - 561.46)/2163.44 = 0.1345$
>
> **Answer:** $x = 0.1345$

### MS-G4

A Rankine cycle: turbine work 1050 kJ/kg, pump work 6 kJ/kg, heat added in the boiler 2600 kJ/kg.

> [!question]- Part 1. Find the thermal efficiency.
> **Hint**
>
> $\eta = (w_t - w_p)/q_{in}$
>
> **Work**
>
> $\eta = 1044/2600 = 40.2$ %
>
> **Answer:** $\eta = 40.15$ %

> [!question]- Part 2. Find the back work ratio.
> **Hint**
>
> $bwr = w_p/w_t$
>
> **Work**
>
> $bwr = 6/1050 = 0.57$ %
>
> **Answer:** $bwr = 0.5714$ %

### MS-G5

A plant has a thermal efficiency of 34 %.

> [!question]- Part 1. Find the heat rate.
> **Hint**
>
> $HR = 3600/\eta$ (kJ/kWh)
>
> **Work**
>
> $HR = 3600/0.34 = 10,588$ kJ/kWh
>
> **Answer:** $HR = 10588.23529$ kJ/kWh

### MS-G6

A Rankine plant delivers 120 MW net. The net work is 1020 kJ/kg of steam.

> [!question]- Part 1. Find the steam mass flow.
> **Hint**
>
> $\dot m = \dot W_{net}/w_{net}$
>
> **Work**
>
> $\dot m = 120{,}000/1020 = 117.6$ kg/s
>
> **Answer:** $\dot m = 117.647059$ kg/s

### MS-G7

90 kg/s of steam enters a condenser at 10 kPa with $h = 2200$ kJ/kg and leaves as saturated liquid ($h_f = 191.81$). The cooling water rises 9 °C ($c_p = 4.18$).

> [!question]- Part 1. Find the cooling-water flow.
> **Hint**
>
> $\dot m_w = \dot m(h_2 - h_3)/(c_p\,\Delta T)$
>
> **Work**
>
> $\dot m_w = 90(2008.19)/(4.18 \times 9) = 4,804$ kg/s
>
> **Answer:** $\dot m_w = 4804.282297$ kg/s

### MS-G8

A geothermal resource at 180 °C rejects heat to surroundings at 30 °C.

> [!question]- Part 1. Find the Carnot (maximum possible) efficiency.
> **Hint**
>
> $\eta_{max} = 1 - T_L/T_H$ (kelvin)
>
> **Work**
>
> $\eta = 1 - 303.15/453.15 = 33.1$ %
>
> **Answer:** $\eta_{max} = 33.10$ %

### MS-G9

120 kg/s of separated brine leaves a separator at 500 kPa as saturated liquid ($h_f = 640.19$ kJ/kg) and is reinjected. Take water at 25 °C ($h = 104.93$ kJ/kg) as the reference.

> [!question]- Part 1. How much heat does the reinjected brine carry away?
> **Hint**
>
> $\dot Q = \dot m(h_f - h_{ref})$
>
> **Work**
>
> $\dot Q = 120(640.19 - 104.93) = 64,231$ kW
>
> **Answer:** $\dot Q_b = 64231.2$ kW

### MS-G10

60 kg/s of geothermal water ($c_p = 4.25$ kJ/kg·K) cools from 140 °C to 80 °C while heating isobutane from $h = 260$ to $h = 700$ kJ/kg.

> [!question]- Part 1. Find the isobutane flow.
> **Hint**
>
> $\dot m_{geo}c_p\Delta T = \dot m_{iso}\Delta h$
>
> **Work**
>
> $\dot m = 60 \times 4.25 \times 60/440 = 34.77$ kg/s
>
> **Answer:** $\dot m_{iso} = 34.772727$ kg/s


## Full problems, Moran & Shapiro style

### MS-GF1. Full 1. Ideal Rankine cycle

Saturated vapor at 6 MPa enters the turbine of an ideal Rankine cycle; the condenser is at 10 kPa. Net power 100 MW. Cooling water rises 10 °C ($c_p = 4.18$).

6 MPa: $h_g = 2784.56$, $s_g = 5.8901$. 10 kPa: $h_f$ = 191.81, $h_{fg}$ = 2392.07, $s_f$ = 0.6492, $s_{fg}$ = 7.4997, $v_f = 0.00101$.

> [!question]- Part 1. Find the turbine-exit quality and enthalpy.
> **Hint**
>
> $x_2 = (s_1 - s_f)/s_{fg}$; $h_2 = h_f + x_2 h_{fg}$
>
> **Work**
>
> $x_2 = (5.8901 - 0.6492)/7.4997 = 0.6988$
>
> $h_2 = 1863.42$ kJ/kg
>
> **Answer:** $x_2 = 0.6988$; $h_2 = 1863.423486$ kJ/kg

> [!question]- Part 2. Find the pump work and $h_4$.
> **Hint**
>
> $w_p = v_f(P_4 - P_3)$
>
> **Work**
>
> $w_p = 0.00101 \times 5990 = 6.05$; $h_4 = 197.86$
>
> **Answer:** $w_p = 6.0499$ kJ/kg; $h_4 = 197.8599$ kJ/kg

> [!question]- Part 3. Find the thermal efficiency.
> **Hint**
>
> $\eta = (w_t - w_p)/(h_1 - h_4)$
>
> **Work**
>
> $w_t = 921.14$; $q_{in} = 2586.70$
>
> $\eta = 915.09/2586.70 = 35.4$ %
>
> **Answer:** $\eta = 35.38$ %

> [!question]- Part 4. Find the steam flow.
> **Hint**
>
> $\dot m = 100{,}000/w_{net}$
>
> **Work**
>
> $\dot m = 109.3$ kg/s
>
> **Answer:** $\dot m = 109.279273$ kg/s

> [!question]- Part 5. Find the cooling-water flow.
> **Hint**
>
> $\dot m_w = \dot m(h_2 - h_3)/(c_p\Delta T)$
>
> **Work**
>
> $\dot Q_{out} = 182,673$ kW
>
> $\dot m_w = 4,370$ kg/s
>
> **Answer:** $\dot m_w = 4370.160448$ kg/s

### MS-GF2. Full 2. Double-flash plant

A double-flash plant: 200 kg/s of saturated water at 230 °C is flashed to 600 kPa. The separated brine is flashed again to 150 kPa. HP steam (600 kPa) and LP steam (150 kPa), each saturated vapor, expand to 15 kPa. Both turbine sections are 80 % efficient.

230 °C: $h_f = 990.21$. 600 kPa: $h_f = 670.5$, $h_{fg} = 2085.64$, $h_g = 2756.14$, $s_g = 6.7592$. 150 kPa: $h_f = 467.08$, $h_{fg} = 2226.03$, $h_g = 2693.11$, $s_g = 7.2229$. 15 kPa: $h_f$ = 225.94, $h_{fg}$ = 2372.37, $s_f$ = 0.7548, $s_{fg}$ = 7.2523.

> [!question]- Part 1. First flash: find the HP steam flow and the brine flow.
> **Hint**
>
> $x = (h_1 - h_f)/h_{fg}$ at 600 kPa
>
> **Work**
>
> $x_1 = (990.21 - 670.5)/2085.64 = 0.1533$
>
> $\dot m_{s1} = 30.66$; $\dot m_{b1} = 169.34$ kg/s
>
> **Answer:** $\dot m_{s1} = 30.658215$ kg/s; $\dot m_{b1} = 169.341785$ kg/s

> [!question]- Part 2. Second flash: find the LP steam flow.
> **Hint**
>
> Brine is saturated liquid at 600 kPa: $x_2 = (h_{f,600} - h_{f,150})/h_{fg,150}$
>
> **Work**
>
> $x_2 = (670.5 - 467.08)/2226.03 = 0.0914$
>
> $\dot m_{s2} = 0.0914 \times 169.34 = 15.47$ kg/s
>
> **Answer:** $\dot m_{s2} = 15.474861$ kg/s

> [!question]- Part 3. Find the HP and LP turbine power.
> **Hint**
>
> $W = \dot m\,\eta_t(h_{in} - h_{out,s})$
>
> **Work**
>
> $h_{a,s} = 2190.10$; $W_{HP} = 13,883$ kW
>
> $h_{b,s} = 2341.78$; $W_{LP} = 4,349$ kW
>
> **Answer:** $W_{HP} = 13883.08565$ kW; $W_{LP} = 4349.392381$ kW

> [!question]- Part 4. By what percentage does the second flash raise the output?
> **Hint**
>
> $W_{LP}/W_{HP}$
>
> **Work**
>
> gain $= 4,349/13,883 = 31.3$ %
>
> **Answer:** $\text{gain} = 31.33$ %

### MS-GF3. Full 3. Rankine cycle with component efficiencies

Steam at 8 MPa, 500 °C enters a turbine (isentropic efficiency 85 %) and exhausts to a 10 kPa condenser. The pump efficiency is 80 %. Net power 50 MW.

8 MPa, 500 °C: $h = 3399.37$, $s = 6.7264$. 10 kPa: $h_f$ = 191.81, $h_{fg}$ = 2392.07, $s_f$ = 0.6492, $s_{fg}$ = 7.4997, $v_f = 0.00101$.

> [!question]- Part 1. Find the actual turbine work and exit enthalpy.
> **Hint**
>
> $h_{2s}$ from $s_1$; $w_t = \eta_t(h_1 - h_{2s})$
>
> **Work**
>
> $x_{2s} = 0.8103$; $h_{2s} = 2130.17$
>
> $w_t = 0.85(3399.37 - 2130.17) = 1078.82$; $h_2 = 2320.55$
>
> **Answer:** $w_t = 1078.823478$ kJ/kg; $h_2 = 2320.546522$ kJ/kg

> [!question]- Part 2. Find the actual pump work.
> **Hint**
>
> $w_p = v_f\Delta P/\eta_p$
>
> **Work**
>
> $w_p = 0.00101 \times 7990/0.80 = 10.09$ kJ/kg
>
> **Answer:** $w_p = 10.087375$ kJ/kg

> [!question]- Part 3. Find the thermal efficiency and the heat rate.
> **Hint**
>
> $\eta = w_{net}/(h_1 - h_4)$; $HR = 3600/\eta$
>
> **Work**
>
> $h_4 = 201.90$; $q_{in} = 3197.47$
>
> $\eta = 1068.74/3197.47 = 33.4$ %; $HR = 10,771$ kJ/kWh
>
> **Answer:** $\eta = 33.42$ %; $HR = 10770.57415$ kJ/kWh

> [!question]- Part 4. Find the steam flow.
> **Hint**
>
> $\dot m = 50{,}000/w_{net}$
>
> **Work**
>
> $\dot m = 46.78$ kg/s
>
> **Answer:** $\dot m = 46.784234$ kg/s


## Theory check

> [!question]- T1. Which geothermal plant type has no separator?
> Dry (superheated) steam plant: the well gives steam directly (rock catcher only). Vapor-dominated field.

> [!question]- T2. Where does the steam from the flasher of a double-flash plant go?
> To the low-pressure side of the turbine (about 15 to 25 % more power).

> [!question]- T3. In a binary plant, which component acts as the boiler?
> The heat exchanger (vaporizer). The geothermal water never touches the turbine; the secondary fluid is isobutane or pentane.

> [!question]- T4. Why use a down-hole pump (single flash with pumped well)?
> Better steam recovery: it keeps the water pressurized so it does not flash and scale inside the well. Used where reservoir pressure is low.

> [!question]- T5. Largest single disadvantage of geothermal energy?
> It is location-specific.

> [!question]- T6. Name the six geothermal plant types.
> Dry steam; single-flash; double-flash; single-flash with pumped well; binary; combined flash/binary.

> [!question]- T7. The five essential components.
> Well and separator; heat exchanger (vaporizer); turbine; condenser; generator.

> [!question]- T8. Resource temperatures in the lesson.
> Reservoirs 80 to 350 °C; water/steam hotter than 180 °C runs most plants. Wells 1 to 2 miles deep.

> [!question]- T9. Philippine plants and capacities (lesson).
> Tiwi, Albay 330 MW; Mak-Ban, Laguna 330 MW; Tongonan, Leyte 112.5 MW; Palinpinon, Negros Oriental 112.5 MW; BacMan 140 MW (Mallare deck).

> [!question]- T10. Steam-dominated vs liquid-dominated field.
> Steam-dominated: the well-bore product is all steam (dry-steam plant). Liquid-dominated: practically all hot pressurized water (flash and binary plants).

> [!question]- T11. Four sources of geothermal energy.
> Hydrothermal fluids (the only one tapped commercially); geopressurized brines (deeper than ~3 km, with methane); hot dry rock; magma (up to ~1200 °C).

> [!question]- T12. What is a fumarole?
> A vent or crack in the earth through which steam and volcanic gases escape.

> [!question]- T13. Combined flash/binary plant: what heats the binary fluid?
> The hot separated brine, or the exhaust of a back-pressure steam turbine.

> [!question]- T14. Why is geothermal used for base load despite ~10 % efficiency?
> No fuel cost and a steady, predictable output; the 10 % is measured on all the well water, most of which is reinjected.

> [!question]- T15. Throttling keeps which property constant?
> Enthalpy ($h_2 = h_1$), not entropy.


## ALCO Board Problems — Problems with fresh numbers

### GAN1

Ground water flows at 1200000 kg/h in a geothermal plant. The quality after throttling is 0.3. The enthalpy change of the steam across the turbine is 650 kJ/kg.

> [!question]- Part 1. Find the steam flow in kg/s.
> **Hint**
>
> $\dot m_s = x\dot m_g$
>
> **Work**
>
> $\dot m_s = 0.3(1200000)/3600 = 100.00$ kg/s
>
> **Answer:** $m_s = 100.00$ kg/s

> [!question]- Part 2. Find the turbine power in MW.
> **Hint**
>
> $W_T = \dot m_s\Delta h$
>
> **Work**
>
> $W_T = 100.00(650) = 65.00$ MW
>
> **Answer:** $W_T = 65.00$ MW

### GAN2

Ground water of enthalpy 700 kJ/kg enters a flash tank. The hot water in the tank has $h_f$ = 500 kJ/kg and the steam to the turbine has $h_g$ = 2750 kJ/kg. The ground-water flow is 60 kg/s.

> [!question]- Part 1. Find the steam fraction.
> **Hint**
>
> $x = (h_1 - h_f)/(h_g - h_f)$
>
> **Work**
>
> $x = (700 - 500)/(2750 - 500) = 0.0889$
>
> **Answer:** $x = 0.08889$

> [!question]- Part 2. Find the steam flow to the turbine.
> **Hint**
>
> $\dot m_s = x\dot m_g$
>
> **Work**
>
> $\dot m_s = 0.0889(60) = 5.33$ kg/s
>
> **Answer:** $m_s = 5.333$ kg/s

### GAN3

A geothermal turbine takes 3 kg/s of steam at $h_3$ = 2780 kJ/kg and delivers 1500 kW. The condenser outlet has $h_5$ = 225 kJ/kg and the cooling water rises 8 °C ($c_p$ = 4.187 kJ/kg·K).

> [!question]- Part 1. Find the turbine exhaust enthalpy.
> **Hint**
>
> $h_4 = h_3 - W_T/\dot m_s$
>
> **Work**
>
> $h_4 = 2780 - 1500/3 = 2,280$ kJ/kg
>
> **Answer:** $h_4 = 2,280$ kJ/kg

> [!question]- Part 2. Find the cooling-water flow.
> **Hint**
>
> $\dot m_s(h_4 - h_5) = \dot m_w c_p\Delta t$
>
> **Work**
>
> $\dot m_w = 3(2,280 - 225)/(4.187 \times 8) = 184.05$ kg/s
>
> **Answer:** $m_w = 184.05$ kg/s

### GAN4

A 12 MW geothermal plant passes 24 kg/s of steam to the turbine. The quality after throttling is 0.25 and the ground water has an enthalpy of 750 kJ/kg.

> [!question]- Part 1. Find the ground-water flow.
> **Hint**
>
> $\dot m_g = \dot m_s/x$
>
> **Work**
>
> $\dot m_g = 24/0.25 = 96.0$ kg/s
>
> **Answer:** $m_g = 96.00$ kg/s

> [!question]- Part 2. Find the overall efficiency.
> **Hint**
>
> $\eta_o = P/(\dot m_g h_1)$
>
> **Work**
>
> $\eta_o = 12(1000)/(96.0 \times 750) = 16.67$ %
>
> **Answer:** $η_o = 16.67$ %

### GAN5

A 20000 kW geothermal plant has generator and turbine efficiencies of 0.9 and 0.8. The quality after throttling is 0.2, each well delivers 200000 kg/h, and the turbine enthalpy drop is 500 kJ/kg.

> [!question]- Part 1. Find the steam flow in kg/s.
> **Hint**
>
> $\dot m_s = P/(\eta_g\eta_T\Delta h)$
>
> **Work**
>
> $\dot m_s = 20000/(0.9 \times 0.8 \times 500) = 55.56$ kg/s
>
> **Answer:** $m_s = 55.56$ kg/s

> [!question]- Part 2. Find the number of wells (calculated, then rounded up).
> **Hint**
>
> $\dot m_g = \dot m_s/x$; divide by the flow of one well
>
> **Work**
>
> $\dot m_g = 1,000,000$ kg/h; $n = 5.00$, so 5 wells
>
> **Answer:** $n = 5.000$ wells; $n (rounded up) = 5.000$ wells

### GAN6

Well water at 20 MPa and 300 °C ($h_1$ = 1333.3 kJ/kg) is throttled to 1.5 MPa ($h_f$ = 844.89, $h_{fg}$ = 1947.3, $h_g$ = 2792.2 kJ/kg, $s_g$ = 6.4448 kJ/kg·K). The steam expands to 1 atm ($h_f$ = 419.04, $h_{fg}$ = 2257 kJ/kg, $s_f$ = 1.3069, $s_{fg}$ = 6.048 kJ/kg·K). The turbine efficiency is 0.85 and the turbine output 12 MW.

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
> $\dot m_s = 30.97$; $\dot m_g = 123.5$ kg/s; $\eta_o = 7.29$ %
>
> **Answer:** $η_o = 7.288$ %

### GAN7

Saturated well water at 700 kPa ($h_f$ = 697.22 kJ/kg) is flashed to 500 kPa ($h_f$ = 640.23, $h_{fg}$ = 2108.5, $h_g$ = 2748.7 kJ/kg). The well flow is 25 kg/s. The steam expands isentropically to 15 kPa (exhaust $h_4$ = 2211 kJ/kg from the Mollier chart, condensate $h_f$ = 225.94 kJ/kg). The cooling water rises 12 °C.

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
> $\dot m_w = 26.70$ kg/s
>
> **Answer:** $m_w = 26.70$ kg/s

### GAN8

A turbine exhausts at 25 in Hg vacuum when the barometer reads 29.92 in Hg (standard atmosphere 29.92 in Hg = 0.101325 MPa).

> [!question]- Part 1. Find the exhaust pressure in kPa absolute.
> **Hint**
>
> absolute = barometer - vacuum, then convert
>
> **Work**
>
> $P = (29.92 - 25)(101.325/29.92) = 16.66$ kPa
>
> **Answer:** $P = 16.66$ kPa


## ALCO Terms

> [!question]- GAT1. Pressurized ground water
> Compressed liquid; read $h_1$ from the compressed-liquid table, or take $h_f$ at its temperature when only the temperature is given.

> [!question]- GAT2. Combined (mechanical-electrical) efficiency
> $\eta_m\eta_g$; divide the electrical output by it to get the turbine work.

> [!question]- GAT3. Choice letters that do not match
> ALCO Nos. 2, 7 and 8 print choices that omit the worked value; trust the worked number.

> [!question]- GAT4. Chart value of the exhaust enthalpy
> Read from the Mollier chart in the key, good to about 5 kJ/kg; choose the nearest option.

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
