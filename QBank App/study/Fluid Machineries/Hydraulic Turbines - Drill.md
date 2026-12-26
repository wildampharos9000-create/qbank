---
type: drill-set
generated: drill_to_md
drill: fmach-hydraulic-turbines
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Hydraulic Turbines"
companion: "[[Hydraulic Turbines - Reviewer]]"
tags:
  - drill
---
# Hydraulic Turbines - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Hydraulic Turbines - Reviewer]].

## Formulas from memory

> [!question]- HTF1. Net head $h$ of a reaction turbine at the casing inlet vs. an impulse turbine at the nozzle
> Reaction turbine: $$h = \frac{p}{\gamma} + \frac{V^2}{2g} + z$$ with $z$ measured to the **tailwater** surface. Impulse turbine: $$h = \frac{p}{\gamma} + \frac{V^2}{2g}$$ measured at the nozzle (no tailwater elevation $z$).

> [!question]- HTF2. Water power, brake power, and overall (total) efficiency chain of a hydraulic turbine
> $$P_w = \gamma Q h = 9.81 Q h \text{ (kW)}, \qquad BP = e_o P_w, \qquad e_o = e_h e_m e_v$$ where $e_h = h_u/h$, $e_v = (Q - Q_L)/Q$, and $e_m = BP/\text{blade power}$.

> [!question]- HTF3. Euler turbine head $H_e$ and hydraulic efficiency $e_h$ from velocity triangles
> $$H_e = \frac{u_1 V_{u1} - u_2 V_{u2}}{g}, \qquad e_h = \frac{H_e}{h}$$ At best design with no outlet whirl ($V_{u2} = 0$), $H_e = u_1 V_{u1}/g$.

> [!question]- HTF4. Degree of reaction $R$ of a hydraulic turbine runner
> $$R = 1 - \frac{V_1^2 - V_2^2}{2g H_e}$$ $R = 0$ for an impulse turbine (Pelton) and $0 < R < 1$ for reaction turbines (Francis, Kaplan).

> [!question]- HTF5. Pelton wheel jet velocity $V_1$, peripheral coefficient $\phi$, and bucket speed ratio
> $$V_1 = C_v\sqrt{2gH}, \qquad \phi = \frac{u}{\sqrt{2gH}} \ (0.43\text{ to }0.47), \qquad \frac{u}{V_1} = \frac{\phi}{C_v}$$

> [!question]- HTF6. Pelton bucket force $F$, runner power $P$, bucket efficiency $\eta_b$, and maximum bucket efficiency
> $$F = \rho Q(V_1 - u)(1 + k\cos\beta), \qquad P = Fu$$ $$\eta_b = 2\frac{u}{V_1}\left(1 - \frac{u}{V_1}\right)(1 + k\cos\beta), \qquad \eta_{b,\max} = \frac{1 + k\cos\beta}{2} \text{ at } \frac{u}{V_1} = \frac{1}{2}$$

> [!question]- HTF7. Pelton wheel pitch diameter $D$, jet ratio $m$, number of buckets $Z$, and flow for $n$ jets
> $$D = \frac{60u}{\pi N} \ (N\text{ in rpm}), \qquad m = \frac{D}{d}, \qquad Z = 15 + \frac{m}{2}, \qquad Q = n\frac{\pi}{4}d^2 V_1$$

> [!question]- HTF8. Francis runner inlet flow velocity $V_{f1}$, whirl component $V_{u1}$, and shock-free guide-vane angle $\alpha_1$
> $$V_{f1} = \frac{Q}{\pi D_1 B_1} = \frac{Q}{2\pi r_1 B_1}, \qquad V_{u1} = u_1 + V_{f1}\cot\beta_1, \qquad \tan\alpha_1 = \frac{V_{f1}}{V_{u1}}$$ with $\beta_1$ measured from the direction of $u_1$.

> [!question]- HTF9. Axial-flow (propeller or Kaplan) runner discharge $Q$ using outer diameter $D_o$, hub diameter $D_b$, and hub ratio $x$
> $$Q = \frac{\pi}{4}\left(D_o^2 - D_b^2\right)V_f = \frac{\pi}{4}D_o^2(1 - x^2)V_f, \qquad x = \frac{D_b}{D_o}$$

> [!question]- HTF10. Turbine specific speed $N_s$ in English and metric forms, and the conversion factor between them
> English (rpm, hp, ft): $$N_{s,\text{eng}} = \frac{N\sqrt{\text{hp}}}{h_{\text{ft}}^{5/4}}$$ Metric (rpm, kW, m): $$N_{s,\text{met}} = \frac{N\sqrt{P_{\text{kW}}}}{h_{\text{m}}^{5/4}} = 3.81 \times N_{s,\text{eng}}$$

> [!question]- HTF11. Unit quantities, geometric similarity invariants, and Moody efficiency step-up formula
> Unit quantities: $N_u = N/\sqrt{H}$, $Q_u = Q/\sqrt{H}$, $P_u = P/H^{3/2}$. Similar runners: $ND/\sqrt{H}$, $Q/(D^2\sqrt{H})$, and $P/(D^2 H^{3/2})$ are constant. Moody: $$1 - \eta_p = (1 - \eta_m)\left(\frac{D_m}{D_p}\right)^{1/5}$$

> [!question]- HTF12. Draft-tube efficiency $\eta_d$, absolute pressure head $p_2/\gamma$ at the draft-tube top, and Thoma cavitation factor $\sigma$
> $$\eta_d = \frac{(V_2^2 - V_3^2)/(2g) - h_f}{V_2^2/(2g)}, \qquad \frac{p_2}{\gamma} = H_a - H_s - \frac{V_2^2 - V_3^2}{2g} + h_f$$ $$\sigma = \frac{H_a - H_v - H_s}{H} > \sigma_c$$

> [!question]- HTF13. Water hammer Joukowsky pressure rise, head rise, and critical closure time $t_c$
> $$\Delta p = \rho a \Delta V, \qquad \Delta H = \frac{a \Delta V}{g}, \qquad t_c = \frac{2L}{a}$$ Full Joukowsky rise occurs when closure time is less than $t_c$.


## Problems with fresh numbers

### HTP1

A hydraulic turbine has a mechanical efficiency of 92%, a volumetric efficiency of 98%, and a total (overall) efficiency of 78%. The net head supplied to the turbine is 75 m.

> [!question]- Part 1. Find the hydraulic efficiency $e_h$ in percent.
> **Hint**
>
> $e_o = e_h e_m e_v$, so $e_h = e_o / (e_m e_v)$.
>
> **Work**
>
> $e_h = \frac{78/100}{(92/100)(98/100)} = 0.8651 = 86.51\%$
>
> **Answer:** $e_h = 86.51$ %

> [!question]- Part 2. Find the utilized head $h_u$ used by the runner in meters.
> **Hint**
>
> $h_u = e_h h$.
>
> **Work**
>
> $h_u = (0.8651)(75) = 64.88\text{ m}$
>
> **Answer:** $h_u = 64.88$ m

### HTP2

A Pelton wheel operates under a net head of 320 m at the nozzle ($C_v = 0.97$) with a jet diameter of 100 mm and a peripheral coefficient $\phi = 0.45$. The buckets leave an exit angle $\beta = 18^\circ$ with friction factor $k = 0.95$, and the wheel turns at 450 rpm (take $\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the jet velocity $V_1$ (m/s) and the wheel pitch diameter $D$ (m).
> **Hint**
>
> $V_1 = C_v\sqrt{2gH}$, $u = \phi\sqrt{2gH}$, and $D = 60u/(\pi N)$.
>
> **Work**
>
> $\sqrt{2gH} = 79.24\text{ m/s}$, $V_1 = (0.97)(79.24) = 76.86\text{ m/s}$, $u = (0.45)(79.24) = 35.66\text{ m/s}$, $D = \frac{60(35.66)}{\pi(450)} = 1.513\text{ m}$
>
> **Answer:** $V_1 = 76.86$ m/s; $D = 1.513$ m

> [!question]- Part 2. Find the runner power $P$ (kW) and bucket efficiency $\eta_b$ (%).
> **Hint**
>
> $Q = (\pi/4)d^2 V_1$, $F = \rho Q(V_1 - u)(1 + k\cos\beta)$, $P = Fu$, and $\eta_b = 2(u/V_1)(1 - u/V_1)(1 + k\cos\beta)$.
>
> **Work**
>
> $Q = 0.6037\text{ m}^3/\text{s}$, $F = 47,344.3\text{ N}$, $P = Fu/1000 = 1,688.1\text{ kW}$, $\eta_b = 94.68\%$
>
> **Answer:** $P = 1,688.1$ kW; $eta_b = 94.68$ %

### HTP3

Water enters a hydraulic turbine at a velocity of 1.80 m/s and a gauge pressure of 480 kPa (elevation head neglected). The runner diameter is 650 mm and the rotational speed is 580 rpm (take $\gamma = 9.81\text{ kN/m}^3$, $g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the head at the turbine entry $h$ in meters.
> **Hint**
>
> $h = p/\gamma + V^2/(2g)$.
>
> **Work**
>
> $h = \frac{480}{9.81} + \frac{1.80^2}{2(9.81)} = 49.095\text{ m}$
>
> **Answer:** $h = 49.095$ m

> [!question]- Part 2. Find the turbine speed factor (peripheral coefficient) $\phi$.
> **Hint**
>
> $u = \pi D N / 60$ and $\phi = u / \sqrt{2gh}$.
>
> **Work**
>
> $u = \frac{\pi(0.650)(580)}{60} = 19.74\text{ m/s}$, $\sqrt{2gh} = 31.04\text{ m/s}$, $\phi = \frac{19.74}{31.04} = 0.636$
>
> **Answer:** $phi = 0.6360$

### HTP4

A Francis turbine runs at 450 rpm and passes 7.5 $\text{m}^3/\text{s}$ of water. At the runner inlet, the radius is $r_1 = 0.50$ m, the blade height is $B_1 = 0.20$ m, and the blade angle is $\beta_1 = 105^\circ$ (measured from the direction of $u_1$). Water leaves the runner with zero whirl ($V_{u2} = 0$).

> [!question]- Part 1. Find the shock-free guide-vane angle $\alpha_1$ in degrees.
> **Hint**
>
> $u_1 = 2\pi N r_1 / 60$, $V_{f1} = Q / (2\pi r_1 B_1)$, $V_{u1} = u_1 + V_{f1}\cot\beta_1$, and $\alpha_1 = \tan^{-1}(V_{f1}/V_{u1})$.
>
> **Work**
>
> $u_1 = 23.56\text{ m/s}$, $V_{f1} = 11.94\text{ m/s}$, $V_{u1} = 23.56 + 11.94\cot(105^\circ) = 20.36\text{ m/s}$, $\alpha_1 = \tan^{-1}(11.94/20.36) = 30.4^\circ$
>
> **Answer:** $alpha_1 = 30.38$ deg

> [!question]- Part 2. Find the Euler head $H_e$ (m) and the power transferred to the runner $P$ (kW).
> **Hint**
>
> $H_e = u_1 V_{u1} / g$ and $P = \gamma Q H_e$ with $\gamma = 9.81\text{ kN/m}^3$.
>
> **Work**
>
> $H_e = \frac{(23.56)(20.36)}{9.81} = 48.9\text{ m}$, $P = 9.81(7.5)(48.9) = 3,599\text{ kW}$
>
> **Answer:** $H_e = 48.91$ m; $P = 3,599$ kW

### HTP5

A hydroelectric turbine delivers a brake power of 5200 kW while running at 360 rpm under a net head of 65 m (use $1\text{ hp} = 0.746\text{ kW}$ and $1\text{ m} = 3.281\text{ ft}$).

> [!question]- Part 1. Find the English specific speed $N_{s,\text{eng}}$ (using rpm, hp, and ft).
> **Hint**
>
> Convert kW to hp and m to ft, then compute $N_s = N\sqrt{\text{hp}}/h_{\text{ft}}^{5/4}$.
>
> **Work**
>
> $\text{hp} = 5200/0.746 = 6,970.5$, $h_{\text{ft}} = 65(3.281) = 213.27\text{ ft}$, $N_{s,\text{eng}} = \frac{360\sqrt{6,970.5}}{213.27^{1.25}} = 36.88$
>
> **Answer:** $N_s (English) = 36.88$

> [!question]- Part 2. Find the metric specific speed $N_{s,\text{met}}$ (using rpm, kW, and m).
> **Hint**
>
> $N_{s,\text{met}} = N\sqrt{P_{\text{kW}}}/h_{\text{m}}^{5/4}$ (about $3.81 \times N_{s,\text{eng}}$).
>
> **Work**
>
> $N_{s,\text{met}} = \frac{360\sqrt{5200}}{65^{1.25}} = 140.7$
>
> **Answer:** $N_s (metric) = 140.7$

### HTP6

A high-head turbine operates under a design head of 1700 ft with a discharge of 125 $\text{ft}^3/\text{s}$, an overall efficiency of 88%, and an English specific speed of $N_s = 5.5$. It directly drives a 60 Hz generator (use $\gamma = 62.4\text{ lb/ft}^3$, $1\text{ hp} = 550\text{ ft}\cdot\text{lb/s}$).

> [!question]- Part 1. Find the brake power delivered by the turbine in horsepower (hp).
> **Hint**
>
> $\text{hp} = \gamma Q h e_o / 550$.
>
> **Work**
>
> $\text{hp} = \frac{(62.4)(125)(1700)(88/100)}{550} = 21,216\text{ hp}$
>
> **Answer:** $hp = 21,216$ hp

> [!question]- Part 2. Find the required rotational speed $N$ in rpm.
> **Hint**
>
> Rearrange $N_s = N\sqrt{\text{hp}}/h^{5/4}$ for $N$.
>
> **Work**
>
> $N = \frac{5.5(1700)^{1.25}}{\sqrt{21,216}} = 412.2\text{ rpm}$ (nearest even 60 Hz pole count: $7200/412.2 = 17.47 \Rightarrow 18$ poles)
>
> **Answer:** $N = 412.2$ rpm

### HTP7

A geometrically similar model runner of diameter $D_m = 0.35$ m is tested at a head of 7 m, running at 1200 rpm with a flow of 0.22 $\text{m}^3/\text{s}$ and an efficiency of 85%. The full-size prototype has diameter $D_p = 1.75$ m and operates under a head of 50 m.

> [!question]- Part 1. Find the prototype speed $N_p$ (rpm) and flow $Q_p$ ($\text{m}^3/\text{s}$).
> **Hint**
>
> $N_p = N_m (D_m/D_p)\sqrt{H_p/H_m}$ and $Q_p = Q_m (D_p/D_m)^2\sqrt{H_p/H_m}$.
>
> **Work**
>
> $N_p = 1200(0.35/1.75)\sqrt{50/7} = 641.4\text{ rpm}$, $Q_p = 0.22(1.75/0.35)^2\sqrt{50/7} = 14.70\text{ m}^3/\text{s}$
>
> **Answer:** $N_p = 641.4$ rpm; $Q_p = 14.70$ m^3/s

> [!question]- Part 2. Estimate the prototype efficiency $\eta_p$ (%) using the Moody step-up formula (exponent 0.2).
> **Hint**
>
> $1 - \eta_p = (1 - \eta_m)(D_m/D_p)^{0.2}$.
>
> **Work**
>
> $\eta_p = \left[1 - (1 - 85/100)(0.35/1.75)^{0.2}\right] \times 100 = 89.1\%$
>
> **Answer:** $eta_p = 89.13$ %

### HTP8

A Francis turbine under a net head of 70 m discharges through a draft tube with the runner outlet set $H_s = 2.0$ m above tailwater. The water velocity is $V_2 = 7.0$ m/s at the draft-tube inlet and $V_3 = 1.4$ m/s at the exit, with tube friction loss $h_f = 0.25$ m. Take atmospheric pressure head $H_a = 10.347$ m, water vapor pressure head $H_v = 0.239$ m, and critical Thoma factor $\sigma_c = 0.10$.

> [!question]- Part 1. Find the absolute pressure head at the draft-tube top $p_2/\gamma$ (m) and the draft-tube efficiency $\eta_d$ (%).
> **Hint**
>
> $p_2/\gamma = H_a - H_s - (V_2^2 - V_3^2)/(2g) + h_f$ and $\eta_d = [(V_2^2 - V_3^2)/(2g) - h_f]/(V_2^2/(2g))$.
>
> **Work**
>
> $(V_2^2 - V_3^2)/(2g) = 2.398\text{ m}$, $p_2/\gamma = 10.347 - 2.0 - 2.398 + 0.25 = 6.20\text{ m (abs)}$, $\eta_d = 86.0\%$
>
> **Answer:** $p_2/gamma = 6.199$ m; $eta_d = 85.99$ %

> [!question]- Part 2. Find the plant Thoma cavitation factor $\sigma$ and the maximum allowable setting $H_{s,\max}$ (m).
> **Hint**
>
> $\sigma = (H_a - H_v - H_s)/H$ and $H_{s,\max} = H_a - H_v - \sigma_c H$.
>
> **Work**
>
> $\sigma = \frac{10.347 - 0.239 - 2.0}{70} = 0.116$, $H_{s,\max} = 10.347 - 0.239 - (0.10)(70) = 3.11\text{ m}$
>
> **Answer:** $sigma = 0.1158$; $H_{s,max} = 3.108$ m


## Terms

> [!question]- HTT1. Impulse turbine
> A turbine in which all available head is converted to kinetic energy in a nozzle before reaching the moving blades, so the jet strikes buckets at atmospheric pressure with the runner only partly filled (for example, a Pelton wheel).

> [!question]- HTT2. Reaction turbine
> A turbine whose runner passages run completely full of water under pressure, with pressure dropping across both the guide vanes and the runner (Francis, propeller, and Kaplan turbines; all require a draft tube).

> [!question]- HTT3. Spiral casing (volute)
> The casing surrounding a reaction turbine whose cross-section tapers around the circumference so water enters the guide vanes at uniform velocity.

> [!question]- HTT4. Wicket gates (guide vanes)
> Movable vanes rotated together by the governor that regulate the flow rate into a reaction turbine and set the water entry angle $\alpha_1$ for shock-free entry.

> [!question]- HTT5. Draft tube
> An expanding diffuser connecting a reaction turbine runner exit to the tailwater that lets the runner sit above tailwater without losing head and recovers exit kinetic energy as pressure.

> [!question]- HTT6. Setting (of a hydraulic turbine)
> Either the complete assembly of turbine, draft tube, and related parts, or specifically the elevation height $H_s$ of the reaction runner exit above the tailwater level.

> [!question]- HTT7. Specific speed of a turbine ($N_s$)
> The speed at which a geometrically similar turbine would run if scaled to deliver unit power under unit head; it classifies runner geometry for a single unit.

> [!question]- HTT8. Thoma cavitation factor ($\sigma$)
> The dimensionless ratio $(H_a - H_v - H_s)/H$ comparing available net positive suction head to net turbine head; cavitation is avoided when $\sigma > \sigma_c$.

> [!question]- HTT9. Runaway speed
> The maximum speed a turbine reaches at full gate opening if external load is suddenly lost and the governor fails to act, accelerating until water torque drops to zero.

> [!question]- HTT10. Surge tank
> A free-surface tank placed at the foot of the headrace to absorb flow changes during gate closure or opening and protect the headrace from water hammer.


## Theory check

> [!question]- HTC1. Why does a reaction turbine's net head include the height $z$ above tailwater, whereas an impulse turbine's net head ends at the nozzle?
> A reaction runner runs full and discharges through a draft tube dipped below tailwater, creating a sub-atmospheric water column that recovers elevation $z$. A Pelton wheel hangs in air above tailwater, so water falls freely after leaving the buckets and that elevation is lost.

> [!question]- HTC2. Why does an ideal Pelton wheel reach maximum efficiency at $u/V_1 = 0.5$, and why is real bucket efficiency always below 100%?
> At $u = V_1/2$ with a 180-degree frictionless turn, water leaves with zero absolute velocity and carries away no kinetic energy. Real buckets turn the jet only 160 to 170 degrees (so leaving water clears the next bucket) and lose speed to friction ($k < 1$), capping efficiency at $(1 + k\cos\beta)/2$.

> [!question]- HTC3. Why does a Pelton wheel stay efficient at part load while a fixed-blade propeller turbine drops off, and how does a Kaplan turbine fix this?
> A Pelton spear valve reduces flow while keeping jet velocity $V_1$ constant, preserving the velocity triangles. A propeller turbine has fixed blades matched to one flow, causing shock losses off-design; a Kaplan turbine uses a pressure-oil servomotor and cam to adjust runner blade pitch together with the wicket gates (double regulation).

> [!question]- HTC4. How do net head and specific speed separate Pelton, Francis, and Kaplan turbines?
> Because $N_s \propto h^{-5/4}$, high head gives low $N_s$ (Pelton: above ~396 m, metric $N_s$ 5 to 70), medium head gives medium $N_s$ (Francis: ~34 to 244 m, metric $N_s$ 60 to 400), and low head with high discharge gives high $N_s$ (Propeller/Kaplan: up to ~21 m, metric $N_s$ 300 to 1100).

> [!question]- HTC5. Why are reaction runners designed for zero whirl at the outlet ($V_{u2} = 0$)?
> Any positive outlet whirl $V_{u2}$ subtracts directly from Euler head $H_e = (u_1 V_{u1} - u_2 V_{u2})/g$ and carries unused kinetic energy out into the draft tube.

> [!question]- HTC6. How do higher site altitude, warmer water, and higher specific speed affect the maximum allowable turbine setting $H_s$?
> All three force a lower setting (smaller or even negative $H_s$): altitude lowers atmospheric head $H_a$ (~1.2 m per 1000 m), warm water raises vapor pressure head $H_v$, and higher specific speed raises critical Thoma factor $\sigma_c$.

> [!question]- HTC7. During sudden load rejection on a Pelton wheel, why is a jet deflector used instead of slamming the spear valve shut?
> Closing the spear valve faster than the critical time $2L/a$ triggers a full Joukowsky water-hammer pressure surge in the penstock. The deflector diverts the jet off the buckets immediately to stop runaway while the spear valve closes slowly.

> [!question]- HTC8. What rounding rules apply when solving for generator poles and the number of identical turbines from specific speed?
> Generator poles ($P = 120f/N$) must be rounded to the nearest even integer. The number of identical units ($n = P_{\text{total}}/P_1$) must be rounded UP so that no single unit exceeds the rated specific speed.
