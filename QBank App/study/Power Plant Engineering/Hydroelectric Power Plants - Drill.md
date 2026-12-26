---
type: drill-set
generated: drill_to_md
drill: ppe-hydroelectric
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Hydroelectric Power Plants (Agulan L6.0, Capote & Mandawe Ch. 12, ALCO, AERC Day 7)"
companion: "[[Hydroelectric Power Plants]]"
tags:
  - drill
---
# Hydroelectric Power Plants - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Hydroelectric Power Plants]].

## Formulas from memory

> [!question]- HF1. Gross head
> $h_g = \text{HWE} - \text{TWE}$ (headwater minus tailwater elevation)

> [!question]- HF2. Velocity in the penstock
> $v = Q/(\pi D^2/4)$

> [!question]- HF3. Darcy friction head loss
> $h_f = f_D L v^2/(2gD)$, $f_D \approx 0.02$

> [!question]- HF4. Morse (Fanning) friction head loss
> $h_f = 2 f_F L v^2/(gD)$, $f_F = f_D/4 \approx 0.005$

> [!question]- HF5. Net head and penstock efficiency
> $h = h_g - h_f$; $e_p = h/h_g$

> [!question]- HF6. Water power, SI and English
> $WP = \gamma Q h$ (kW, $\gamma = 9.81$ kN/m³); $WP = \gamma Q h/550$ (hp, $\gamma = 62.4$ lb/ft³)

> [!question]- HF7. Brake and electric power
> $BP = WP \times e_t$; $EP = BP \times e_g$

> [!question]- HF8. Overall turbine efficiency
> $e_o = e_h e_m e_v$; efficiencies multiply

> [!question]- HF9. Hydraulic and volumetric efficiency
> $e_h = h_u/h$; $e_v = (Q - Q_L)/Q$

> [!question]- HF10. Mechanical efficiency
> $e_m = BP/\text{blade power}$, blade power $= \gamma(Q - Q_L)h_u$

> [!question]- HF11. Impulse head at the nozzle inlet
> $h = p/\gamma + v^2/2g$ (gauge $p$)

> [!question]- HF12. Reaction head at the casing inlet
> $h = p/\gamma + z + (V_A^2 - V_B^2)/2g$

> [!question]- HF13. Jet velocity
> $V = C_v\sqrt{2gh}$, $C_v$ about 0.97 to 0.99

> [!question]- HF14. Generator speed and poles
> $N = 120f/P$ (rpm); poles $P$ must be an even integer

> [!question]- HF15. Peripheral coefficient
> $\phi = \pi D N/\sqrt{2gh}$ with $N$ in rev/s; Pelton about 0.43 to 0.47

> [!question]- HF16. Specific speed
> English: $N_s = N\sqrt{\text{hp}}/h^{5/4}$. Metric: $N\sqrt{\text{kW}}/h^{5/4}$. $N_s(\text{Eng}) = 0.2623 \times$ metric

> [!question]- HF17. Energy stored in a reservoir
> $E = \rho g V h$ (J); divide by $3.6 \times 10^6$ for kWh

> [!question]- HF18. Power of a stream with no head
> $P = \gamma Q (v^2/2g)$, i.e. $h = v^2/2g$

> [!question]- HF19. Pumped storage round trip
> $e_{rt} = e_{pm}\, e_{tg}$, about 70 to 80 %

> [!question]- HF20. Catchment runoff discharge from annual rainfall
> $Q = A \cdot R_{\text{rain}} \cdot (\%\text{RO})$ ($A$ in $\text{m}^2$, $R_{\text{rain}}$ in m/s; divide annual mm/yr by $1000 \times 365 \times 86{,}400$)

> [!question]- HF21. Turbine affinity laws for flow, head, and power
> $Q \propto N D^3$, $h \propto N^2 D^2$, $P \propto N^3 D^5$


## Lesson worked problems (lesson numbers)

### HE1

**Lesson problem 1.** A Francis turbine is installed with a vertical draft tube. The pressure gauge at the penstock leading to the turbine casing reads 372.6 kPa and the velocity of water at inlet is 6 m/s. The discharge is 2.5 m³/s. The hydraulic efficiency is 0.85 and the overall efficiency is 0.82. The top of the draft tube is 1.5 m below the centreline of the spiral casing, while the tailrace level is 2.5 m below the top of the draft tube. There is no whirl at the top or bottom of the draft tube and leakage is negligible. Take the draft-tube exit velocity as zero. Calculate the net effective head, the brake power, the plant output for a generator efficiency of 0.92, and the mechanical efficiency.

> [!question]- Part 1. (a) Find the net effective head.
> **Hint**
>
> $z = z_1 + z_2$ (casing centreline above tailrace)
>
> $h = p/\gamma + z + V_A^2/2g$
>
> **Work**
>
> $z = 1.5 + 2.5 = 4.00\ \text{m}$
>
> $p/\gamma = 372.6/9.81 = 37.982\ \text{m}$
>
> $V_A^2/2g = (6)^2/(2 \times 9.81) = 1.835\ \text{m}$
>
> $h = 37.982 + 4.00 + 1.835 = 43.817\ \text{m}$
>
> **Answer:** $h = 43.817$ m

> [!question]- Part 2. (b) Find the brake power.
> **Hint**
>
> $z = z_1 + z_2$ (casing centreline above tailrace)
>
> $h = p/\gamma + z + V_A^2/2g$
>
> $WP = \gamma Q h$
>
> $BP = WP\,e_o$
>
> **Work**
>
> $z = 1.5 + 2.5 = 4.00\ \text{m}$
>
> $p/\gamma = 372.6/9.81 = 37.982\ \text{m}$
>
> $V_A^2/2g = (6)^2/(2 \times 9.81) = 1.835\ \text{m}$
>
> $h = 37.982 + 4.00 + 1.835 = 43.817\ \text{m}$
>
> $WP = 9.81(2.5)(43.817) = 1,074.60\ \text{kW}$
>
> $BP = (1,074.60)(0.82) = 881.17\ \text{kW}$
>
> **Answer:** $BP = 881.17$ kW

> [!question]- Part 3. (c) Find the plant output.
> **Hint**
>
> $z = z_1 + z_2$ (casing centreline above tailrace)
>
> $h = p/\gamma + z + V_A^2/2g$
>
> $WP = \gamma Q h$
>
> $BP = WP\,e_o$
>
> $EP = BP\,e_g$
>
> **Work**
>
> $z = 1.5 + 2.5 = 4.00\ \text{m}$
>
> $p/\gamma = 372.6/9.81 = 37.982\ \text{m}$
>
> $V_A^2/2g = (6)^2/(2 \times 9.81) = 1.835\ \text{m}$
>
> $h = 37.982 + 4.00 + 1.835 = 43.817\ \text{m}$
>
> $WP = 9.81(2.5)(43.817) = 1,074.60\ \text{kW}$
>
> $BP = (1,074.60)(0.82) = 881.17\ \text{kW}$
>
> $EP = (881.17)(0.92) = 810.68\ \text{kW}$
>
> **Answer:** $EP = 810.68$ kW

> [!question]- Part 4. (d) Find the mechanical efficiency (as a decimal).
> **Hint**
>
> $z = z_1 + z_2$ (casing centreline above tailrace)
>
> $h = p/\gamma + z + V_A^2/2g$
>
> $WP = \gamma Q h$
>
> $BP = WP\,e_o$
>
> $EP = BP\,e_g$
>
> $e_m = e_o/(e_h e_v)$, with $e_v = 1$
>
> **Work**
>
> $z = 1.5 + 2.5 = 4.00\ \text{m}$
>
> $p/\gamma = 372.6/9.81 = 37.982\ \text{m}$
>
> $V_A^2/2g = (6)^2/(2 \times 9.81) = 1.835\ \text{m}$
>
> $h = 37.982 + 4.00 + 1.835 = 43.817\ \text{m}$
>
> $WP = 9.81(2.5)(43.817) = 1,074.60\ \text{kW}$
>
> $BP = (1,074.60)(0.82) = 881.17\ \text{kW}$
>
> $EP = (881.17)(0.92) = 810.68\ \text{kW}$
>
> $e_m = 0.82/((0.85)(1)) = 0.9647$
>
> **Answer:** $e_m = 0.9647$

### HE2

**Lesson problem 2.** A Pelton wheel is to be designed for a power of 6000 kW, net head 300 m, speed 550 rpm, ratio of jet diameter to wheel diameter 0.1, overall efficiency 0.85. Assume $C_v = 0.98$ and speed ratio $\phi = 0.46$. Find the quantity of water required, the diameter of the wheel, the diameter of each jet and the number of jets.

> [!question]- Part 1. (a) Find the quantity of water required.
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> **Work**
>
> $Q = 6000/(9.81 \times 300 \times 0.85) = 2.3985\ \text{m}^3/\text{s}$
>
> **Answer:** $Q = 2.3985$ m³/s

> [!question]- Part 2. (b) Find the diameter of the wheel.
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> $\sqrt{2gh}$
>
> $u = \phi\sqrt{2gh}$
>
> $D = u/(\pi N)$, $N$ in rev/s
>
> **Work**
>
> $Q = 6000/(9.81 \times 300 \times 0.85) = 2.3985\ \text{m}^3/\text{s}$
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.720\ \text{m/s}$
>
> $u = 0.46(76.720) = 35.291\ \text{m/s}$
>
> $D = 35.291/(\pi \times 550/60) = 1.2255\ \text{m}$
>
> **Answer:** $D = 1.2255$ m

> [!question]- Part 3. (c) Find the diameter of each jet.
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> $\sqrt{2gh}$
>
> $u = \phi\sqrt{2gh}$
>
> $D = u/(\pi N)$, $N$ in rev/s
>
> $d = D\,(d/D)$
>
> **Work**
>
> $Q = 6000/(9.81 \times 300 \times 0.85) = 2.3985\ \text{m}^3/\text{s}$
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.720\ \text{m/s}$
>
> $u = 0.46(76.720) = 35.291\ \text{m/s}$
>
> $D = 35.291/(\pi \times 550/60) = 1.2255\ \text{m}$
>
> $d = (0.1)(1.2255) = 0.12255\ \text{m}$
>
> **Answer:** $d = 0.12255$ m

> [!question]- Part 4. (d) Find the number of jets (round up).
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> $\sqrt{2gh}$
>
> $u = \phi\sqrt{2gh}$
>
> $D = u/(\pi N)$, $N$ in rev/s
>
> $d = D\,(d/D)$
>
> $V_j = C_v\sqrt{2gh}$
>
> $a_j = \pi d^2/4$; $q_j = a_j V_j$
>
> $n = Q/q_j$, rounded up
>
> **Work**
>
> $Q = 6000/(9.81 \times 300 \times 0.85) = 2.3985\ \text{m}^3/\text{s}$
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.720\ \text{m/s}$
>
> $u = 0.46(76.720) = 35.291\ \text{m/s}$
>
> $D = 35.291/(\pi \times 550/60) = 1.2255\ \text{m}$
>
> $d = (0.1)(1.2255) = 0.12255\ \text{m}$
>
> $V_j = 0.98(76.720) = 75.186\ \text{m/s}$
>
> $a_j = \pi(0.12255)^2/4 = 0.011795\ \text{m}^2$
>
> $q_j = (0.011795)(75.186) = 0.8868\ \text{m}^3/\text{s}$
>
> $n = 2.3985/0.8868 = 2.70$, so 3 jets
>
> **Answer:** $jets = 3.000$

### HE3

**Lesson problem 3.** At a new hydel station the head is 60 m and 33 m³/s of water will be available. Francis turbines of specific speed 28 (English units, with SI inputs use the 0.2623 form) are to run at 400 rpm with an overall efficiency of 0.82. Determine the maximum power available from the turbines and the number of units required.

> [!question]- Part 1. Find the total power available.
> **Hint**
>
> $P = \gamma Q h\,e_o$
>
> **Work**
>
> $P = 9.81(33)(60)(0.82) = 15,927.52\ \text{kW}$
>
> **Answer:** $P = 15,927.52$ kW

> [!question]- Part 2. Find the power of one unit from the specific speed.
> **Hint**
>
> $P = \gamma Q h\,e_o$
>
> $N_s = 0.2623\,N\sqrt{P_1}/h^{5/4}$, so $\sqrt{P_1} = N_s h^{5/4}/(0.2623 N)$
>
> **Work**
>
> $P = 9.81(33)(60)(0.82) = 15,927.52\ \text{kW}$
>
> $h^{5/4} = (60)^{1.25} = 166.989$
>
> $\sqrt{P_1} = (28)(166.989)/(0.2623 \times 400) = 44.564$
>
> $P_1 = (44.564)^2 = 1,985.99\ \text{kW}$
>
> **Answer:** $P_1 = 1,985.99$ kW

> [!question]- Part 3. Find the number of units.
> **Hint**
>
> $P = \gamma Q h\,e_o$
>
> $N_s = 0.2623\,N\sqrt{P_1}/h^{5/4}$, so $\sqrt{P_1} = N_s h^{5/4}/(0.2623 N)$
>
> $n = P/P_1$
>
> **Work**
>
> $P = 9.81(33)(60)(0.82) = 15,927.52\ \text{kW}$
>
> $h^{5/4} = (60)^{1.25} = 166.989$
>
> $\sqrt{P_1} = (28)(166.989)/(0.2623 \times 400) = 44.564$
>
> $P_1 = (44.564)^2 = 1,985.99\ \text{kW}$
>
> $n = 15,927.52/1,985.99 = 8.020$, so 8 units
>
> **Answer:** $n = 8.000$ units

### HE4

**Lesson problem 4.** A hydroelectric plant with a 50 km² reservoir and 100 m head supplies consumers who use $13.5 \times 10^6$ kWh in a five-hour period. The overall generation efficiency is 0.75. Take the head constant. Find the fall in height of water in the reservoir.

> [!question]- Part 1. Find the energy drawn from the water, in millions of kWh.
> **Hint**
>
> $E_{\text{in}} = E_{\text{out}}/e_o$
>
> **Work**
>
> $E_{\text{in}} = 13.5/0.75 = 18.000 \times 10^6\ \text{kWh}$
>
> **Answer:** $E_in = 18.000$ 10^6 kWh

> [!question]- Part 2. Find the volume of water used, in millions of m³.
> **Hint**
>
> $E_{\text{in}} = E_{\text{out}}/e_o$
>
> 1 kWh $= 3.6 \times 10^6$ J
>
> $V = E_{\text{in}}/(\rho g h)$
>
> **Work**
>
> $E_{\text{in}} = 13.5/0.75 = 18.000 \times 10^6\ \text{kWh}$
>
> $E_{\text{in}} = (18.000 \times 10^6)(3.6 \times 10^6) = 64,800,000,000,000\ \text{J}$
>
> $V = 64,800,000,000,000/((1000)(9.81)(100)) = 66,055,046\ \text{m}^3$
>
> **Answer:** $V = 66.055$ 10^6 m³

> [!question]- Part 3. Find the fall in level.
> **Hint**
>
> $E_{\text{in}} = E_{\text{out}}/e_o$
>
> 1 kWh $= 3.6 \times 10^6$ J
>
> $V = E_{\text{in}}/(\rho g h)$
>
> $\Delta y = V/A$, 1 km² $= 10^6$ m²
>
> **Work**
>
> $E_{\text{in}} = 13.5/0.75 = 18.000 \times 10^6\ \text{kWh}$
>
> $E_{\text{in}} = (18.000 \times 10^6)(3.6 \times 10^6) = 64,800,000,000,000\ \text{J}$
>
> $V = 64,800,000,000,000/((1000)(9.81)(100)) = 66,055,046\ \text{m}^3$
>
> $\Delta y = 66,055,046/((50)(10^6)) = 1.3211\ \text{m}$
>
> **Answer:** $Δy = 1.3211$ m

### HE5

**Lesson problem 5.** A run-of-river plant operates on a stream of cross-sectional area 18 m² flowing at 2.5 m/s. The electrical output is 61 kW. What is the overall efficiency?

> [!question]- Part 1. Find the kinetic power of the stream, in kW.
> **Hint**
>
> $P_{\text{kin}} = \tfrac12\rho A v^3$
>
> **Work**
>
> $P_{\text{kin}} = \tfrac12(1000)(18)(2.5)^3 = 140,625\ \text{W} = 140.625\ \text{kW}$
>
> **Answer:** $P_kin = 140.625$ kW

> [!question]- Part 2. Find the overall efficiency.
> **Hint**
>
> $P_{\text{kin}} = \tfrac12\rho A v^3$
>
> $e_o = P_{\text{out}}/P_{\text{kin}}$
>
> **Work**
>
> $P_{\text{kin}} = \tfrac12(1000)(18)(2.5)^3 = 140,625\ \text{W} = 140.625\ \text{kW}$
>
> $e_o = 61/140.625 = 43.38\ \%$
>
> **Answer:** $e_o = 43.38$ %

### HE6

**Lesson problem 6.** The mean discharge of a river per month, in millions of m³, is: Jan 40, Feb 25, Mar 20, Apr 10, May 0, Jun 50, Jul 75, Aug 100, Sep 110, Oct 60, Nov 50, Dec 40. Take each month as 30 days. The head available is 80 m and the overall efficiency is 0.85.

> [!question]- Part 1. Find the flow in January and in August, in m³/s.
> **Hint**
>
> 1 month $= 30 \times 24 \times 3600 = 2{,}592{,}000$ s
>
> $Q = V_{\text{month}}/2{,}592{,}000$
>
> **Work**
>
> $Q_{\text{Jan}} = 40 \times 10^6/2{,}592{,}000 = 15.432\ \text{m}^3/\text{s}$
>
> $Q_{\text{Aug}} = 100 \times 10^6/2{,}592{,}000 = 38.580\ \text{m}^3/\text{s}$
>
> **Answer:** $Q_Jan = 15.432$ m³/s; $Q_Aug = 38.580$ m³/s

> [!question]- Part 2. Find the mean flow, in m³/s.
> **Hint**
>
> 1 month $= 30 \times 24 \times 3600 = 2{,}592{,}000$ s
>
> $Q = V_{\text{month}}/2{,}592{,}000$
>
> $\bar V = V_{\text{year}}/12$
>
> $\bar Q = \bar V/2{,}592{,}000$
>
> **Work**
>
> $Q_{\text{Jan}} = 40 \times 10^6/2{,}592{,}000 = 15.432\ \text{m}^3/\text{s}$
>
> $Q_{\text{Aug}} = 100 \times 10^6/2{,}592{,}000 = 38.580\ \text{m}^3/\text{s}$
>
> $V_{\text{year}} = 40 + 25 + 20 + 10 + 0 + 50 + 75 + 100 + 110 + 60 + 50 + 40 = 580 \times 10^6\ \text{m}^3$
>
> $\bar V = 580/12 = 48.333 \times 10^6\ \text{m}^3/\text{month}$
>
> $\bar Q = 48.333 \times 10^6/2{,}592{,}000 = 18.647\ \text{m}^3/\text{s}$
>
> **Answer:** $Q_mean = 18.647$ m³/s

> [!question]- Part 3. Find the flow equalled or exceeded 50 % of the time (flow duration curve, rank 6 of 12).
> **Hint**
>
> 1 month $= 30 \times 24 \times 3600 = 2{,}592{,}000$ s
>
> $Q = V_{\text{month}}/2{,}592{,}000$
>
> $\bar V = V_{\text{year}}/12$
>
> $\bar Q = \bar V/2{,}592{,}000$
>
> Rank the 12 monthly flows in descending order; rank $k$ is equalled or exceeded $k/12 \times 100$ % of the time
>
> Tied months share the higher percentage
>
> **Work**
>
> $Q_{\text{Jan}} = 40 \times 10^6/2{,}592{,}000 = 15.432\ \text{m}^3/\text{s}$
>
> $Q_{\text{Aug}} = 100 \times 10^6/2{,}592{,}000 = 38.580\ \text{m}^3/\text{s}$
>
> $V_{\text{year}} = 40 + 25 + 20 + 10 + 0 + 50 + 75 + 100 + 110 + 60 + 50 + 40 = 580 \times 10^6\ \text{m}^3$
>
> $\bar V = 580/12 = 48.333 \times 10^6\ \text{m}^3/\text{month}$
>
> $\bar Q = 48.333 \times 10^6/2{,}592{,}000 = 18.647\ \text{m}^3/\text{s}$
>
> Ranked flows (m³/s): 42.44, 38.58, 28.94, 23.15, 19.29, 19.29, 15.43, 15.43, 9.65, 7.72, 3.86, 0
>
> Rank 6 is $6/12 = 50$ %: $Q = 19.290\ \text{m}^3/\text{s}$ (June and November)
>
> **Answer:** $Q_50% = 19.290$ m³/s

> [!question]- Part 4. Find the power available at the mean flow, in MW.
> **Hint**
>
> 1 month $= 30 \times 24 \times 3600 = 2{,}592{,}000$ s
>
> $Q = V_{\text{month}}/2{,}592{,}000$
>
> $\bar V = V_{\text{year}}/12$
>
> $\bar Q = \bar V/2{,}592{,}000$
>
> Rank the 12 monthly flows in descending order; rank $k$ is equalled or exceeded $k/12 \times 100$ % of the time
>
> Tied months share the higher percentage
>
> $P = \gamma \bar Q h\,e_o$
>
> **Work**
>
> $Q_{\text{Jan}} = 40 \times 10^6/2{,}592{,}000 = 15.432\ \text{m}^3/\text{s}$
>
> $Q_{\text{Aug}} = 100 \times 10^6/2{,}592{,}000 = 38.580\ \text{m}^3/\text{s}$
>
> $V_{\text{year}} = 40 + 25 + 20 + 10 + 0 + 50 + 75 + 100 + 110 + 60 + 50 + 40 = 580 \times 10^6\ \text{m}^3$
>
> $\bar V = 580/12 = 48.333 \times 10^6\ \text{m}^3/\text{month}$
>
> $\bar Q = 48.333 \times 10^6/2{,}592{,}000 = 18.647\ \text{m}^3/\text{s}$
>
> Ranked flows (m³/s): 42.44, 38.58, 28.94, 23.15, 19.29, 19.29, 15.43, 15.43, 9.65, 7.72, 3.86, 0
>
> Rank 6 is $6/12 = 50$ %: $Q = 19.290\ \text{m}^3/\text{s}$ (June and November)
>
> $P = 9.81(18.647)(80)(0.85) = 12,439.1\ \text{kW} = 12.439\ \text{MW}$
>
> **Answer:** $P = 12.439$ MW


## Problems with fresh numbers

### HN1

A penstock 1.5 m in diameter and 400 m long carries 4 m³/s from a reservoir with a gross head of 60 m. Use Darcy with $f_D = 0.02$.

> [!question]- Part 1. Find the water velocity.
> **Hint**
>
> $v = Q/A = Q/(\pi D^2/4)$
>
> **Work**
>
> $A = \pi(1.5)^2/4 = 1.7671\ \text{m}^2$
>
> $v = 4/1.7671 = 2.2635\ \text{m/s}$
>
> **Answer:** $v = 2.2635$ m/s

> [!question]- Part 2. Find the friction head loss.
> **Hint**
>
> $v = Q/A = Q/(\pi D^2/4)$
>
> $h_f = f L v^2/(2gD)$, $f = 0.02$
>
> **Work**
>
> $A = \pi(1.5)^2/4 = 1.7671\ \text{m}^2$
>
> $v = 4/1.7671 = 2.2635\ \text{m/s}$
>
> $h_f = 0.02(400)(2.2635)^2/(2 \times 9.81 \times 1.5) = 1.393\ \text{m}$
>
> **Answer:** $h_f = 1.393$ m

> [!question]- Part 3. Find the net head and the penstock efficiency.
> **Hint**
>
> $v = Q/A = Q/(\pi D^2/4)$
>
> $h_f = f L v^2/(2gD)$, $f = 0.02$
>
> $h = h_g - h_f$
>
> $e_p = h/h_g$
>
> **Work**
>
> $A = \pi(1.5)^2/4 = 1.7671\ \text{m}^2$
>
> $v = 4/1.7671 = 2.2635\ \text{m/s}$
>
> $h_f = 0.02(400)(2.2635)^2/(2 \times 9.81 \times 1.5) = 1.393\ \text{m}$
>
> $h = 60 - 1.393 = 58.607\ \text{m}$
>
> $e_p = 58.607/60 = 97.679\ \%$
>
> **Answer:** $h = 58.607$ m; $e_p = 97.679$ %

### HN2

A plant has a net head of 80 m and a flow of 25 m³/s. The turbine efficiency is 0.9 and the generator efficiency is 0.97.

> [!question]- Part 1. Find the water power.
> **Hint**
>
> $WP = \gamma Q h$, $\gamma = 9.81$ kN/m³
>
> **Work**
>
> $WP = 9.81(25)(80) = 19,620.00\ \text{kW}$
>
> **Answer:** $WP = 19,620.00$ kW

> [!question]- Part 2. Find the brake power and the electric power.
> **Hint**
>
> $WP = \gamma Q h$, $\gamma = 9.81$ kN/m³
>
> $BP = WP\,e_t$
>
> $EP = BP\,e_g$
>
> **Work**
>
> $WP = 9.81(25)(80) = 19,620.00\ \text{kW}$
>
> $BP = 19,620.00(0.9) = 17,658.00\ \text{kW}$
>
> $EP = 17,658.00(0.97) = 17,128.26\ \text{kW}$
>
> **Answer:** $BP = 17,658.00$ kW; $EP = 17,128.26$ kW

> [!question]- Part 3. Find the combined efficiency of turbine and generator.
> **Hint**
>
> $WP = \gamma Q h$, $\gamma = 9.81$ kN/m³
>
> $BP = WP\,e_t$
>
> $EP = BP\,e_g$
>
> $e = e_t e_g = EP/WP$
>
> **Work**
>
> $WP = 9.81(25)(80) = 19,620.00\ \text{kW}$
>
> $BP = 19,620.00(0.9) = 17,658.00\ \text{kW}$
>
> $EP = 17,658.00(0.97) = 17,128.26\ \text{kW}$
>
> $e = (0.9)(0.97) = 87.30\ \%$
>
> **Answer:** $e = 87.30$ %

### HN3

A 60 Hz hydroelectric generator has 16 poles.

> [!question]- Part 1. Find its speed in rpm.
> **Hint**
>
> $N = 120f/P$
>
> **Work**
>
> $N = 120(60)/16 = 450.00\ \text{rpm}$
>
> **Answer:** $N = 450.00$ rpm

> [!question]- Part 2. A generator turns at 450.00 rpm on a 60 Hz grid. How many poles has it?
> **Hint**
>
> $N = 120f/P$
>
> $P = 120f/N$, an even integer
>
> **Work**
>
> $N = 120(60)/16 = 450.00\ \text{rpm}$
>
> $P = 120(60)/450.00 = 16$ poles
>
> **Answer:** $P = 16.00$

### HN4

A Pelton plant is to deliver 5000 kW at a head of 300 m. The wheel turns at 600 rpm, overall efficiency 0.85, $C_v = 0.98$, $\phi = 0.46$, and the jet diameter is 0.08 of the wheel diameter.

> [!question]- Part 1. Find the water required.
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> **Work**
>
> $Q = 5000/(9.81 \times 300 \times 0.85) = 1.9988\ \text{m}^3/\text{s}$
>
> **Answer:** $Q = 1.9988$ m³/s

> [!question]- Part 2. Find the jet velocity and the bucket velocity.
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> $\sqrt{2gh}$ (spouting velocity)
>
> $V = C_v\sqrt{2gh}$
>
> $u = \phi\sqrt{2gh}$
>
> **Work**
>
> $Q = 5000/(9.81 \times 300 \times 0.85) = 1.9988\ \text{m}^3/\text{s}$
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.720\ \text{m/s}$
>
> $V = 0.98(76.720) = 75.186\ \text{m/s}$
>
> $u = 0.46(76.720) = 35.291\ \text{m/s}$
>
> **Answer:** $V = 75.186$ m/s; $u = 35.291$ m/s

> [!question]- Part 3. Find the wheel diameter and the jet diameter.
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> $\sqrt{2gh}$ (spouting velocity)
>
> $V = C_v\sqrt{2gh}$
>
> $u = \phi\sqrt{2gh}$
>
> $D = u/(\pi N)$, $N$ in rev/s
>
> $d = D\,(d/D)$
>
> **Work**
>
> $Q = 5000/(9.81 \times 300 \times 0.85) = 1.9988\ \text{m}^3/\text{s}$
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.720\ \text{m/s}$
>
> $V = 0.98(76.720) = 75.186\ \text{m/s}$
>
> $u = 0.46(76.720) = 35.291\ \text{m/s}$
>
> $N = 600/60\ \text{rev/s}$
>
> $D = 35.291/(\pi \times 600/60) = 1.1234\ \text{m}$
>
> $d = (0.08)(1.1234) = 0.08987\ \text{m}$
>
> **Answer:** $D = 1.1234$ m; $d = 0.08987$ m

> [!question]- Part 4. Find the number of jets (round up).
> **Hint**
>
> $Q = P/(\gamma h e_o)$
>
> $\sqrt{2gh}$ (spouting velocity)
>
> $V = C_v\sqrt{2gh}$
>
> $u = \phi\sqrt{2gh}$
>
> $D = u/(\pi N)$, $N$ in rev/s
>
> $d = D\,(d/D)$
>
> $q = (\pi/4)d^2V$
>
> $n = Q/q$, rounded up
>
> **Work**
>
> $Q = 5000/(9.81 \times 300 \times 0.85) = 1.9988\ \text{m}^3/\text{s}$
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.720\ \text{m/s}$
>
> $V = 0.98(76.720) = 75.186\ \text{m/s}$
>
> $u = 0.46(76.720) = 35.291\ \text{m/s}$
>
> $N = 600/60\ \text{rev/s}$
>
> $D = 35.291/(\pi \times 600/60) = 1.1234\ \text{m}$
>
> $d = (0.08)(1.1234) = 0.08987\ \text{m}$
>
> $q = (\pi/4)(0.08987)^2(75.186) = 0.4769\ \text{m}^3/\text{s}$
>
> $n = 1.9988/0.4769 = 4.191$, so 5 jets
>
> **Answer:** $jets = 5.000$

### HN5

A turbine runs at 450 rpm, develops 20000 kW and works under a head of 400 m.

> [!question]- Part 1. Find the metric specific speed ($N$ in rpm, power in kW, head in m).
> **Hint**
>
> $N_s = N\sqrt{\text{kW}}/h^{5/4}$
>
> **Work**
>
> $\sqrt{ 20000 } = 141.421$
>
> $h^{5/4} = (400)^{1.25} = 1,788.854$
>
> $N_s = 450(141.421)/1,788.854 = 35.576$
>
> **Answer:** $N_s metric = 35.576$

> [!question]- Part 2. Find the English specific speed (hp and ft units).
> **Hint**
>
> $N_s = N\sqrt{\text{kW}}/h^{5/4}$
>
> $N_s(\text{Eng}) = 0.2623 \times N_s(\text{metric})$
>
> **Work**
>
> $\sqrt{ 20000 } = 141.421$
>
> $h^{5/4} = (400)^{1.25} = 1,788.854$
>
> $N_s = 450(141.421)/1,788.854 = 35.576$
>
> $N_s = 0.2623(35.576) = 9.331$
>
> **Answer:** $N_s English = 9.331$

### HN6

A reservoir of area 4 km² falls by 0.5 m while supplying a plant with a constant head of 100 m. The overall efficiency is 0.8.

> [!question]- Part 1. Find the volume of water used.
> **Hint**
>
> $V = A\,\Delta y$, 1 km² $= 10^6$ m²
>
> **Work**
>
> $V = (4 \times 10^6)(0.5) = 2,000,000\ \text{m}^3$
>
> **Answer:** $V = 2,000,000$ m³

> [!question]- Part 2. Find the energy in that water and the electrical energy delivered, in MWh.
> **Hint**
>
> $V = A\,\Delta y$, 1 km² $= 10^6$ m²
>
> $E = \rho g V h$ (J); 1 MWh $= 3.6 \times 10^9$ J
>
> $E_{\text{delivered}} = E\,e_o$
>
> **Work**
>
> $V = (4 \times 10^6)(0.5) = 2,000,000\ \text{m}^3$
>
> $E = (1000)(9.81)(2,000,000)(100) = 1,962,000,000,000\ \text{J}$
>
> $E = 1,962,000,000,000/(3.6 \times 10^9) = 545.000\ \text{MWh}$
>
> $E_{\text{delivered}} = (545.000)(0.8) = 436.000\ \text{MWh}$
>
> **Answer:** $E = 545.000$ MWh; $E delivered = 436.000$ MWh

### HN7

A reaction turbine works under a net head of 50 m with 15 m³/s. Its hydraulic efficiency is 0.9, volumetric efficiency 0.97 and mechanical efficiency 0.97.

> [!question]- Part 1. Find the overall turbine efficiency.
> **Hint**
>
> $e_o = e_h e_v e_m$
>
> **Work**
>
> $e_o = (0.9)(0.97)(0.97) = 0.8468$
>
> **Answer:** $e_o = 0.8468$

> [!question]- Part 2. Find the brake power.
> **Hint**
>
> $e_o = e_h e_v e_m$
>
> $WP = \gamma Q h$
>
> $BP = WP\,e_o$
>
> **Work**
>
> $e_o = (0.9)(0.97)(0.97) = 0.8468$
>
> $WP = 9.81(15)(50) = 7,357.50\ \text{kW}$
>
> $BP = (7,357.50)(0.8468) = 6,230.40\ \text{kW}$
>
> **Answer:** $BP = 6,230.40$ kW

### HN8

A pumped-storage plant moves 1 million m³ between ponds 350 m apart. Head loss is 10 m each way. Turbine-generator efficiency is 0.88 and pump-motor efficiency 0.87. Use 2.725 MWh per million m³ per metre of head.

> [!question]- Part 1. Find the energy generated.
> **Hint**
>
> $E_g = \rho g V (h - h_L)\,e_{tg}$; here $\rho g/(3.6 \times 10^9) = 2.725 \times 10^{-6}$ MWh per m³·m
>
> **Work**
>
> $E_g = 2.725(1)(350 - 10)(0.88) = 815.32\ \text{MWh}$
>
> **Answer:** $E_g = 815.32$ MWh

> [!question]- Part 2. Find the energy used in pumping and the round-trip efficiency.
> **Hint**
>
> $E_g = \rho g V (h - h_L)\,e_{tg}$; here $\rho g/(3.6 \times 10^9) = 2.725 \times 10^{-6}$ MWh per m³·m
>
> $E_p = \rho g V (h + h_L)/e_{pm}$
>
> $e_{rt} = E_g/E_p$
>
> **Work**
>
> $E_g = 2.725(1)(350 - 10)(0.88) = 815.32\ \text{MWh}$
>
> $E_p = 2.725(1)(350 + 10)/0.87 = 1,127.59\ \text{MWh}$
>
> $e_{rt} = 815.32/1,127.59 = 72.31\ \%$
>
> **Answer:** $E_p = 1,127.59$ MWh; $e_rt = 72.31$ %

### HN9

A stream flows at 6 m/s with a discharge of 40 m³/s. No head is available; the plant converts the velocity head.

> [!question]- Part 1. Find the equivalent head.
> **Hint**
>
> $h = v^2/2g$
>
> **Work**
>
> $h = (6)^2/(2 \times 9.81) = 1.8349\ \text{m}$
>
> **Answer:** $h = 1.8349$ m

> [!question]- Part 2. Find the power available.
> **Hint**
>
> $h = v^2/2g$
>
> $P = \gamma Q h$
>
> **Work**
>
> $h = (6)^2/(2 \times 9.81) = 1.8349\ \text{m}$
>
> $P = 9.81(40)(1.8349) = 720.000\ \text{kW}$
>
> **Answer:** $P = 720.000$ kW

### HN10

In a Francis turbine, the pressure gauge at the spiral casing inlet reads 420 kPa and the water enters at 6 m/s. If the net effective head is 50 m and the draft-tube exit velocity is negligible, find the elevation of the spiral casing centerline above the tailrace.

> [!question]- Part 1. Find the vertical distance $z$ from the casing centerline to the tailrace.
> **Hint**
>
> $h = p/\gamma + z + V_A^2/(2g)$
>
> **Work**
>
> $p/\gamma = 42.813$ m; $V_A^2/(2g) = 1.835$ m; $z = 50 - 42.813 - 1.835 = 5.35$ m
>
> **Answer:** $z = 5.352$ m

### HN11

A 60-Hz generator is coupled to a high-head impulse turbine operating under a net head of 3200 ft with a flow of 95 cfs. The turbine specific speed is 3 (English units) and the turbine efficiency is 0.84.

> [!question]- Part 1. Find the turbine brake horsepower.
> **Hint**
>
> $BP = (\gamma Q h / 550) e_t$ with $\gamma = 62.4$ lb/ft³
>
> **Work**
>
> $BP = (62.4 \times 95 \times 3200 / 550)(0.84) = 28,971.8$ hp
>
> **Answer:** $BP = 28,971.8$ hp

> [!question]- Part 2. Find the required speed and nearest even number of generator poles.
> **Hint**
>
> $N = N_s h^{5/4}/\sqrt{BP}$; $P = 120f/N$ (even integer)
>
> **Work**
>
> $N = 424.2$ rpm; $P_{\text{raw}} = 7200/424.2 = 16.97 \rightarrow 16$ poles
>
> **Answer:** $P = 16$ poles

### HN12

A catchment area of 400 km² receives an average annual rainfall of 2400 mm/yr with a runoff factor of 0.6. The available net head is 100 m and the overall generation efficiency is 0.82.

> [!question]- Part 1. Find the average river discharge $Q$ in m³/s.
> **Hint**
>
> $Q = A \cdot R_{\text{rain}} \cdot (\%\text{RO})$ with $1\ \text{yr} = 365 \times 86{,}400$ s
>
> **Work**
>
> $Q = 18.26$ m³/s
>
> **Answer:** $Q = 18.26$ m³/s

> [!question]- Part 2. Find the continuous electrical power output in MW.
> **Hint**
>
> $EP = \gamma Q h\,e_o / 1000$
>
> **Work**
>
> $EP = 9.81(18.26)(100)(0.82)/1000 = 14.69$ MW
>
> **Answer:** $EP = 14.69$ MW


## Terms

> [!question]- HT_1. Hydroelectric power plant
> A plant in which a water turbine is the prime mover. Energy path: water (potential energy), turbine (mechanical), generator (electrical).

> [!question]- HT_2. Run-of-river plant without pondage
> Uses the flow as it comes, stores no water. Output follows the river; firm capacity is set by the minimum flow. Base load when flow is good.

> [!question]- HT_3. Pondage and storage
> Pondage: a small pond holds water for a day to a week to follow the daily load. Storage: a large reservoir carries water across seasons.

> [!question]- HT_4. Pumped-storage plant
> Head-water and tail-water ponds with a reversible pump-turbine. Pumps off-peak, generates at peak. Round trip about 70 to 80 %.

> [!question]- HT_5. Plant head classes
> Low head below 30 m; medium 30 to 100 m; high above 100 m. (Turbine selection uses different breaks.)

> [!question]- HT_6. Spillway
> A safety valve for the dam: discharges overflow when the reservoir is full so the dam is not overtopped.

> [!question]- HT_7. Surge tank
> A standpipe on the conduit that protects the penstock and tunnel from water hammer when the load drops and the gates close.

> [!question]- HT_8. Penstock
> The pipe, steel or reinforced concrete, that carries water from the reservoir or surge tank to the turbine.

> [!question]- HT_9. Draft tube
> A tube of gradually increasing section from a reaction turbine outlet to the tail water. It lets the turbine sit above tailwater and recovers kinetic energy. Impulse turbines have none.

> [!question]- HT_10. Trash rack and silt sluice
> Trash rack: screen that keeps debris out of the penstock. Silt sluice: chamber that collects and discharges mud.

> [!question]- HT_11. Impulse turbine (Pelton)
> Pressure is constant (atmospheric) through the runner; the jet's kinetic energy turns the wheel. High head, low flow, tangential flow, horizontal shaft, no draft tube.

> [!question]- HT_12. Francis turbine
> Reaction, mixed flow: water enters radially and leaves axially. Medium head, vertical shaft, spiral casing, draft tube.

> [!question]- HT_13. Kaplan and propeller turbines
> Axial-flow reaction turbines for low head and large flow. Propeller has fixed blades (about 80 %); Kaplan has adjustable blades (about 93 %).

> [!question]- HT_14. Specific speed ranges (metric)
> Pelton 5 to 70; Francis 60 to 400; Kaplan 300 to 1100.

> [!question]- HT_15. Turbine selection by head
> Above about 300 m Pelton; 30 to 300 m Francis; below 30 m Kaplan or propeller. Lower head means higher specific speed.

> [!question]- HT_16. Jet deflector
> A pivoted hood on an impulse turbine that diverts the water jet away from the Pelton buckets during sudden load rejection so the needle valve can close slowly without water hammer.

> [!question]- HT_17. Isolated chamber
> An enclosed chamber at the intake or penstock that houses gate hoists, control equipment, or main valves.


## Theory check

> [!question]- HQ1. Name two advantages and two disadvantages of hydro plants.
> Advantages: no fuel cost, renewable, long life, low running cost, flood control and irrigation. Disadvantages: very high initial cost, long erection time, long transmission lines, output depends on available water.

> [!question]- HQ2. Does the height of a Pelton wheel above tailwater count in the head?
> No. The head ends at the nozzle; the height $z$ is lost. A reaction turbine with a draft tube keeps it.

> [!question]- HQ3. Which friction coefficient goes with which formula?
> Darcy with $f_D \approx 0.02$ in $h_f = fLv^2/(2gD)$; Morse (Fanning) with $f_F \approx 0.005$ in $h_f = 2fLv^2/(gD)$.

> [!question]- HQ4. Friction loss is given as a percent of the head. Of which head?
> Of the gross head, not the net head.

> [!question]- HQ5. Why does $\phi$ use rev/s while $N_s$ uses rpm?
> $V_p = \pi D N$ needs consistent units, so $N$ in rev/s. The specific speed definition and $120f/P$ are in rpm by convention.

> [!question]- HQ6. Pelton jet count: round up or down?
> Up. The water must pass, so the number of jets is rounded up.

> [!question]- HQ7. Is a run-of-river plant without pondage a peak or base plant?
> Base load. With pondage it can serve peak load.

> [!question]- HQ8. Which two head scales appear in the lesson?
> Plant classes break at 30 and 100 m; turbine selection breaks at 30 and 300 m. Check which the question asks about.

> [!question]- HQ9. Efficiencies of a turbine: add, subtract or multiply?
> Multiply: $e_o = e_h e_m e_v$.

> [!question]- HQ10. In pumped storage, how are head and efficiency applied?
> Generating: head minus losses, times efficiency. Pumping: head plus losses, divided by efficiency.

> [!question]- HQ11. Energy delivered is given. Do you multiply or divide by efficiency to get the energy taken from the water?
> Divide.

> [!question]- HQ12. Why can a Francis turbine sit above the tailwater?
> The draft tube, submerged at its outlet, recovers the height and the exit kinetic energy.

> [!question]- HQ13. Why does a high-head Pelton wheel use a jet deflector instead of slamming the needle valve shut on sudden load rejection?
> Slamming the needle valve shut decelerates the long high-head penstock water column abruptly and causes destructive water hammer; the deflector diverts the jet off the buckets immediately while the needle closes slowly.
