---
type: drill-set
generated: drill_to_md
drill: fmach-positive-displacement-pumps
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Positive Displacement Pumps"
companion: "[[Positive Displacement Pumps - Reviewer]]"
tags:
  - drill
---
# Positive Displacement Pumps - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Positive Displacement Pumps - Reviewer]].

## Formulas from memory

> [!question]- PDPF1. Piston displacement rate $V_D$ of a single-acting reciprocating pump (one cylinder)
> $$V_D = \frac{\pi}{4}D^2 L N$$ with bore $D$, stroke $L$, and speed $N$ in rpm (multiply by $n$ for $n$ cylinders).

> [!question]- PDPF2. Piston displacement rate $V_D$ of a double-acting reciprocating pump (rod neglected and rod considered)
> Rod neglected: $$V_D = \frac{\pi}{2}D^2 L N$$ Rod considered (rod diameter $d$): $$V_D = \frac{\pi}{4}LN(2D^2 - d^2)$$

> [!question]- PDPF3. Slip $S$, percent slip $\%S$, volumetric efficiency $e_v$, and coefficient of discharge $C_d$
> $$S = V_D - Q, \quad \%S = \frac{V_D - Q}{V_D}\times 100, \quad e_v = C_d = \frac{Q}{V_D} = 1 - \frac{\%S}{100}$$

> [!question]- PDPF4. Hydraulic (water) power $P_w$, brake power $P_b$, and motor input power $P_i$ of a pump
> $$P_w = \gamma Q H = Q(p_d - p_s), \quad P_b = \frac{P_w}{e_p}, \quad P_i = \frac{P_b}{e_m}$$ with $P_w$ in kW when $Q$ is in $\text{m}^3/\text{s}$ and $\Delta p$ is in kPa.

> [!question]- PDPF5. Indicated power $P_i$ of a reciprocating pump per working face from its indicator diagram
> $$P_i = p_m A L N$$ where $p_m$ is the mean effective pressure from the indicator diagram, $A$ is piston area, $L$ is stroke, and $N$ is working cycles per unit time.

> [!question]- PDPF6. Volume $V$ displaced by a hydraulic pump lifting a mass $m$ through height $h$ at constant pressure $p$
> $$V = \frac{W_{\text{load}}}{p} = \frac{mgh}{p}$$ Divide by overall efficiency $e$ to get actual displaced volume $V_{\text{actual}} = V/e$.

> [!question]- PDPF7. Peak delivery flow of a simplex single-acting pump and a simplex double-acting pump in terms of mean flow $Q_{\text{mean}}$
> Simplex single-acting: $$Q_{\text{peak}} = \pi Q_{\text{mean}} = \frac{\pi A L N}{60}$$ Simplex double-acting: $$Q_{\text{peak}} = \frac{\pi}{2} Q_{\text{mean}}$$

> [!question]- PDPF8. Acceleration head $h_a$ and maximum acceleration head $h_{a,\max}$ in a reciprocating pump pipe
> $$h_a = \frac{\ell}{g}\frac{A}{a}\omega^2 r \cos\theta, \quad h_{a,\max} = \frac{\ell}{g}\frac{A}{a}\omega^2 r$$ where $\ell$ is pipe length, $A/a$ is piston-to-pipe area ratio, $r = L/2$, and $\omega = 2\pi N/60$.

> [!question]- PDPF9. Air vessel air volume $V_a$ for an allowable total pressure fluctuation fraction $\varepsilon$ and pressure-tank drawdown from Boyle's law
> Air vessel: $$V_a = \frac{\Delta V}{\varepsilon}$$ where $\Delta V = k V_s$ ($k = 0.551$ simplex SA, $0.421$ simplex DA, $0.169$ duplex DA, $0.054$ triplex SA). Pressure tank: $$p_1 V_{a1} = p_2 V_{a2}, \quad V_{\text{out}} = V_{a2} - V_{a1}$$ using absolute pressures.

> [!question]- PDPF10. Net positive suction head available ($\text{NPSH}_A$) for a reciprocating pump
> $$\text{NPSH}_A = \frac{p_0 - p_v}{\gamma} + z_s - h_{f,s} - h_{a,s}$$ where $z_s$ is negative for a suction lift; for a liquid at its boiling point in a closed tank ($p_0 = p_v$), the pressure term drops out.

> [!question]- PDPF11. Delivery $Q$ and shaft torque $T$ of a rotary pump with displacement per revolution $V_d$
> $$Q = e_v V_d N, \quad T = \frac{\Delta p\,V_d}{2\pi e_m}$$ with $V_d$ in $\text{m}^3/\text{rev}$, $N$ in $\text{rev/s}$, and mechanical efficiency $e_m$.

> [!question]- PDPF12. Displacement per revolution $V_d$ of a sliding-vane pump and an external gear pump
> Sliding vane (casing radius $R$, rotor radius $r$, eccentricity $e = R - r$, width $b$): $$V_d = \pi b(R^2 - r^2) = \pi b e (R + r)$$ External gear (outside diameter $D_o$, root diameter $D_i$, width $b$): $$V_d \approx \frac{\pi}{4}(D_o^2 - D_i^2)b$$


## Problems with fresh numbers

### PDPP1

A single-acting piston pump has a 9.0 in bore and a 5.0 in stroke and turns at 220 rpm. Its volumetric efficiency is 91%.

> [!question]- Part 1. Find the piston displacement $V_D$ in $\text{ft}^3/\text{min}$.
> **Hint**
>
> Convert bore and stroke to feet, then use $V_D = \frac{\pi}{4}D^2 L N$.
>
> **Work**
>
> $D = 9.0/12 = 0.7500\text{ ft}$, $L = 5.0/12 = 0.4167\text{ ft}$, $V_D = \frac{\pi}{4}(0.7500)^2(0.4167)(220) = 40.50\text{ ft}^3/\text{min}$
>
> **Answer:** $V_D = 40.50$ ft^3/min

> [!question]- Part 2. Find the actual delivery $Q$ in $\text{ft}^3/\text{min}$ and in $\text{L/s}$ (use $1\text{ ft}^3 = 28.3168\text{ L}$).
> **Hint**
>
> $Q = e_v V_D$, then multiply by $28.3168/60$ to convert $\text{ft}^3/\text{min}$ to $\text{L/s}$.
>
> **Work**
>
> $Q = (91/100)(40.497) = 36.85\text{ ft}^3/\text{min}$; $Q = 36.85 \times 28.3168 / 60 = 17.39\text{ L/s}$
>
> **Answer:** $Q = 36.85$ ft^3/min; $Q = 17.39$ L/s

### PDPP2

A reciprocating pump has a piston displacement of 0.0250 $\text{m}^3/\text{s}$ and delivers a measured discharge of 0.0225 $\text{m}^3/\text{s}$.

> [!question]- Part 1. Find the coefficient of discharge $C_d$.
> **Hint**
>
> $C_d = Q / V_D$.
>
> **Work**
>
> $C_d = 0.0225 / 0.0250 = 0.900$
>
> **Answer:** $C_d = 0.9000$

> [!question]- Part 2. Find the percent slip $\%S$ (include the minus sign if negative slip occurs).
> **Hint**
>
> $\%S = \frac{V_D - Q}{V_D}\times 100$.
>
> **Work**
>
> $\%S = \frac{ 0.0250 - 0.0225}{ 0.0250}\times 100 = 10.00\%$
>
> **Answer:** $%S = 10.00$ %

### PDPP3

A hydraulic pump holds a constant pressure of 800 kPa on its piston while raising a 1600 kg load through 1.25 m. The pump and ram together are 92% efficient.

> [!question]- Part 1. Find the ideal volume of liquid the pump must displace in L.
> **Hint**
>
> $W = mgh$ (in kJ) and $V = W/p$ (in $\text{m}^3$, then multiply by 1000 for L).
>
> **Work**
>
> $W = (1600)(9.81)(1.25)/1000 = 19.620\text{ kJ}$; $V = (19.620/800)\times 1000 = 24.53\text{ L}$
>
> **Answer:** $V_ideal = 24.53$ L

> [!question]- Part 2. Find the actual volume displaced at 92% efficiency in L.
> **Hint**
>
> $V_{\text{actual}} = V_{\text{ideal}} / e$.
>
> **Work**
>
> $V_{\text{actual}} = 24.53 / (92/100) = 26.66\text{ L}$
>
> **Answer:** $V_actual = 26.66$ L

### PDPP4

A double-acting piston pump has a 160 mm bore, a 50 mm piston rod, and a 300 mm stroke, running at 80 rpm with 8% slip. It pumps water ($\gamma = 9.81\text{ kN/m}^3$) against a total head of 40 m at 88% pump efficiency.

> [!question]- Part 1. Find the piston displacement $V_D$ (rod considered) in $\text{m}^3/\text{min}$.
> **Hint**
>
> $V_D = \frac{\pi}{4}LN(2D^2 - d^2)$.
>
> **Work**
>
> $V_D = \frac{\pi}{4}(0.300)(80)[2(0.160)^2 - (0.050)^2] = 0.918\text{ m}^3/\text{min}$
>
> **Answer:** $V_D = 0.9180$ m^3/min

> [!question]- Part 2. Find the actual delivery $Q$ in $\text{L/s}$.
> **Hint**
>
> $Q = V_D(1 - \%S/100)$, then convert $\text{m}^3/\text{min}$ to $\text{L/s}$ by multiplying by $1000/60$.
>
> **Work**
>
> $Q = 0.918(1 - 8/100) = 0.845\text{ m}^3/\text{min} = 14.08\text{ L/s}$
>
> **Answer:** $Q = 14.08$ L/s

> [!question]- Part 3. Find the brake power $P_b$ in kW.
> **Hint**
>
> $P_w = \gamma Q H$ with $Q$ in $\text{m}^3/\text{s}$, then $P_b = P_w / e_p$.
>
> **Work**
>
> $P_w = (9.81)(14.08/1000)(40) = 5.52\text{ kW}$; $P_b = 5.52 / (88/100) = 6.28\text{ kW}$
>
> **Answer:** $P_b = 6.276$ kW

### PDPP5

A single-acting simplex pump has a 110 mm bore and 120 mm stroke and runs at 70 rpm. It lifts water at 20 °C ($p_{\text{atm}} = 101.325\text{ kPa}$, $p_v = 2.34\text{ kPa}$, $\rho = 998.2\text{ kg/m}^3$) from a sump 2.00 m below the cylinder through a 6.0 m suction pipe of 70 mm diameter. The pump requires $\text{NPSH}_R = 3.5\text{ m}$.

> [!question]- Part 1. Find the maximum suction acceleration head $h_{a,\max}$ in m.
> **Hint**
>
> $h_{a,\max} = \frac{\ell}{g}\frac{A}{a}\omega^2 r$ with $A/a = (D/d_p)^2$, $r = L/2$, and $\omega = 2\pi N/60$.
>
> **Work**
>
> $A/a = (110/70)^2 = 2.469$, $\omega = 2\pi(70)/60 = 7.330\text{ rad/s}$, $r = 0.060\text{ m}$, $h_{a,\max} = \frac{ 6.0 }{9.81}(2.469)(7.330)^2(0.060) = 4.87\text{ m}$
>
> **Answer:** $h_a,max = 4.869$ m

> [!question]- Part 2. Find $\text{NPSH}_A$ at the start of the suction stroke in m.
> **Hint**
>
> $\text{NPSH}_A = \frac{p_{\text{atm}} - p_v}{\gamma} - h_s - h_{a,\max}$ (friction is zero at stroke start).
>
> **Work**
>
> $\frac{p_{\text{atm}} - p_v}{\gamma} = 10.11\text{ m}$; $\text{NPSH}_A = 10.11 - 2.00 - 4.87 = 3.24\text{ m}$
>
> **Answer:** $NPSH_A = 3.239$ m

> [!question]- Part 3. Find the maximum allowable speed $N_{\max}$ in rpm to meet $\text{NPSH}_R$.
> **Hint**
>
> Set $h_{a,\text{allow}} = \frac{p_{\text{atm}} - p_v}{\gamma} - h_s - \text{NPSH}_R$ and use $N_{\max} = N\sqrt{h_{a,\text{allow}} / h_{a,\max}}$.
>
> **Work**
>
> $h_{a,\text{allow}} = 10.11 - 2.00 - 3.5 = 4.61\text{ m}$; $N_{\max} = 70\sqrt{ 4.61 / 4.87 } = 68.1\text{ rpm}$
>
> **Answer:** $N_max = 68.10$ rpm

### PDPP6

A 350 L closed pressure tank is 65% full of water at the cut-out pressure of 360 kPa gauge. The pump cuts back in at 180 kPa gauge and delivers 3.5 $\text{m}^3/\text{h}$. Take $p_{\text{atm}} = 101.325\text{ kPa}$ and constant air temperature.

> [!question]- Part 1. Find the volume of water that can be drawn between cut-out and cut-in in L.
> **Hint**
>
> Convert both gauge pressures to absolute, find initial air volume $V_{a1}$, then $V_{a2} = V_{a1}p_1/p_2$ and $V_{\text{out}} = V_{a2} - V_{a1}$.
>
> **Work**
>
> $V_{a1} = 122.5\text{ L}$, $p_1 = 461.325\text{ kPa}$, $p_2 = 281.325\text{ kPa}$, $V_{a2} = 122.5(461.325/281.325) = 200.88\text{ L}$, $V_{\text{out}} = 200.88 - 122.5 = 78.38\text{ L}$
>
> **Answer:** $V_out = 78.38$ L

> [!question]- Part 2. Find the time required for the pump to refill this volume in s.
> **Hint**
>
> $t = (V_{\text{out}} / 1000) / Q \times 3600$.
>
> **Work**
>
> $t = (78.38/1000) / 3.5 \times 3600 = 80.6\text{ s}$
>
> **Answer:** $t = 80.62$ s

### PDPP7

A rotary pump is direct-connected to a 15 hp electric motor running at full load. It delivers oil of specific gravity 0.82 at 45.0 L/s against a total pressure rise of 195 kPa. (Take $1\text{ hp} = 0.7457\text{ kW}$.)

> [!question]- Part 1. Find the hydraulic horsepower $P_w$ in hp.
> **Hint**
>
> $P_w = Q\Delta p$ in kW (specific gravity cancels), then divide by $0.7457$.
>
> **Work**
>
> $P_w = (45.0/1000)(195) = 8.78\text{ kW} = 8.78/0.7457 = 11.77\text{ hp}$
>
> **Answer:** $P_w = 11.77$ hp

> [!question]- Part 2. Find the pump efficiency $e_p$ in %.
> **Hint**
>
> $e_p = (P_w / P_b)\times 100$.
>
> **Work**
>
> $e_p = (11.77 / 15)\times 100 = 78.4\%$
>
> **Answer:** $e_p = 78.45$ %

### PDPP8

A sliding-vane rotary pump has a casing bore of 110 mm, a rotor diameter of 90 mm, and a rotor width of 25 mm. It turns at 1750 rpm against 4.5 MPa with a volumetric efficiency of 86% and an overall efficiency of 80%.

> [!question]- Part 1. Find the displacement per revolution $V_d$ in $\text{cm}^3/\text{rev}$.
> **Hint**
>
> $V_d = \pi b e (R + r)$ where $e = R - r$.
>
> **Work**
>
> $R = 110/2\text{ mm}$, $r = 90/2\text{ mm}$, $V_d = \pi(0.025)(0.010)(0.055 + 0.045)\times 10^6 = 78.54\text{ cm}^3/\text{rev}$
>
> **Answer:** $V_d = 78.54$ cm^3/rev

> [!question]- Part 2. Find the actual delivery $Q$ in $\text{L/s}$.
> **Hint**
>
> $Q = e_v V_d (N/60)$.
>
> **Work**
>
> $Q = (86/100)(78.54/1000)(1750/60) = 1.97\text{ L/s}$
>
> **Answer:** $Q = 1.970$ L/s

> [!question]- Part 3. Find the shaft brake power $P_b$ in kW and shaft torque $T$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $P_w = Q\Delta p$, $P_b = P_w / e$, and $T = P_b / \omega$ with $\omega = 2\pi N/60$.
>
> **Work**
>
> $P_w = (1.97/1000)(4.5\times 1000) = 8.87\text{ kW}$; $P_b = 8.87/(80/100) = 11.08\text{ kW}$; $T = \frac{ 11.08\times 1000}{2\pi(1750)/60} = 60.5\text{ N}\cdot\text{m}$
>
> **Answer:** $P_b = 11.08$ kW; $T = 60.47$ N*m


## Terms

> [!question]- PDPT1. Positive displacement pump
> A pump that traps a fixed volume of liquid in a closed working space and forces it into the discharge by moving a boundary (piston, gear tooth, vane, or screw), so flow per cycle is set by geometry.

> [!question]- PDPT2. Reciprocating pump
> A positive displacement unit in which pumping action is accomplished by the forward and backward movement of a piston, plunger, or diaphragm inside a cylinder fitted with suction and delivery check valves.

> [!question]- PDPT3. Rotary pump
> A valveless positive displacement pump consisting of a fixed casing containing rotating gears, lobes, vanes, screws, or cams actuated by the drive shaft to carry liquid from suction to discharge.

> [!question]- PDPT4. Plunger pump vs. diaphragm pump
> A plunger pump uses a solid plunger moving through packing without touching the cylinder wall (for high pressure); a diaphragm pump uses a flexing membrane with no moving seal in contact with the liquid (for sludge, acids, and gritty pulps).

> [!question]- PDPT5. Direct-acting steam pump vs. power pump
> A direct-acting steam pump connects a steam piston and liquid piston on a common rod with no crank; a power pump drives the piston through a crank and connecting rod from a motor or engine.

> [!question]- PDPT6. Steam reciprocating pump size designation (for example, $3 \times 4 \times 6$)
> Steam cylinder diameter (in) $\times$ liquid cylinder diameter (in) $\times$ stroke (in). In a $3 \times 4 \times 6$ pump, the liquid bore is 4 in, steam bore is 3 in, and stroke is 6 in.

> [!question]- PDPT7. Slip (positive slip vs. negative slip)
> The difference $S = V_D - Q$ between piston displacement and actual discharge. Positive slip ($Q < V_D$, $C_d < 1$) comes from valve and piston leakage; negative slip ($Q > V_D$, $C_d > 1$) happens when suction inertia opens the delivery valve early.

> [!question]- PDPT8. Air vessel (air chamber)
> A closed chamber partly filled with air, mounted close to a reciprocating pump cylinder to absorb excess flow on delivery peaks and release it on valleys, smoothing pulsation and cutting the accelerated pipe length.

> [!question]- PDPT9. Acceleration head ($h_a$)
> The head of liquid needed to accelerate (or recovered while decelerating) the liquid column in the suction or delivery pipe of a reciprocating pump; it peaks at the start of each stroke and rises with $N^2$.

> [!question]- PDPT10. Rotor (in a rotary pump)
> The rotating part mounted on the drive shaft that acts as the principal pumping member (gear, lobe, vaned rotor, or screw).


## Theory check

> [!question]- PDPC1. What happens to flow and pressure if you throttle or close the discharge valve of a running positive displacement pump?
> Flow stays almost constant (set by displacement and speed), while discharge pressure climbs sharply until the pressure relief valve opens or a component fails. Positive displacement pumps are never started against a closed discharge.

> [!question]- PDPC2. Under what three operating conditions does negative slip occur in a reciprocating pump, and how does it affect $C_d$?
> A long suction pipe, a short delivery pipe, and high pump speed. The inertia of the moving suction column forces the delivery valve open before the delivery stroke starts, making $Q > V_D$ and increasing $C_d$ above 1.

> [!question]- PDPC3. Why does a steam-driven duplex double-acting pump deliver more per minute than a power-driven triplex single-acting pump of the same bore, stroke, and rpm?
> A duplex double-acting pump has 2 cylinders $\times$ 2 working faces = 4 delivery strokes per revolution, whereas a triplex single-acting pump has only 3 delivery strokes per revolution.

> [!question]- PDPC4. Why does a triplex single-acting pump produce smoother flow than a duplex double-acting pump?
> Three cylinders offset by $120^\circ$ overlap with a flow ratio between 0.91 and 1.05 of the mean, compared to 0.79 to 1.11 for a duplex double-acting pump. An odd number of cylinders with equal crank offsets fills the valleys more evenly.

> [!question]- PDPC5. Why are acceleration head and pipe friction head NOT added together at the same instant in a reciprocating pump suction check?
> Acceleration head peaks at the start of the stroke ($\theta = 0^\circ$) when piston velocity and friction are zero, while friction head peaks at mid-stroke ($\theta = 90^\circ$) when acceleration head is zero.

> [!question]- PDPC6. Where should an air vessel be placed, and what happens if its air dissolves into the liquid?
> Place it as close to the pump cylinder as possible so only a short column of liquid is accelerated. If the air is lost, the vessel becomes waterlogged, loses its cushion, and full pipe pulsation and acceleration head return.

> [!question]- PDPC7. What causes jerky operation in a reciprocating pump?
> Small air leaks in the suction line, a suction valve only partly open, or a dirty suction valve, any of which lets air in or starves the cylinder so the liquid column fails to follow the piston.

> [!question]- PDPC8. When a rotary gear pump switches from light oil to heavy viscous oil at the same speed and pressure, what happens to volumetric efficiency and shaft power?
> Volumetric efficiency rises toward 100% because thicker oil leaks less through the running clearances (lower slip), while shaft power increases due to higher viscous shear and suction/discharge friction.
