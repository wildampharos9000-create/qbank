---
type: drill-set
generated: drill_to_md
drill: fmach-pumps
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Pumps"
companion: "[[Pumps - Reviewer]]"
tags:
  - drill
---
# Pumps - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Pumps - Reviewer]].

## Formulas from memory

> [!question]- PMPF1. The four pump heads: pressure head, velocity head, friction head (Darcy and Morse), and static head
> Pressure head: $$h_p = \frac{P}{\gamma}$$ Velocity head: $$h_v = \frac{V^2}{2g}$$ Friction head: $$h_f = \frac{fLV^2}{2gD} \text{ (Darcy)}, \quad h_f = \frac{2fLV^2}{gD} \text{ (Morse)}$$ Static head: $$H_{\text{static}} = Z_d - Z_s$$

> [!question]- PMPF2. Total dynamic head $H$ in gauge form (pump flanges) and reservoir form (two free surfaces)
> Gauge form: $$H = \frac{P_d - P_s}{\gamma} + (z_d - z_s) + \frac{V_d^2 - V_s^2}{2g}$$ Reservoir form: $$H = (Z_d - Z_s) + \frac{P_{\text{tank}} - P_{\text{source}}}{\gamma} + h_{f,s} + h_{f,d}$$ Vacuum $P_s$ enters as negative; source below centerline has negative $Z_s$.

> [!question]- PMPF3. Hydraulic (water) power $P_w$ in SI (volume flow, mass flow, pressure rise) and English units (hp)
> SI (kW): $$P_w = \gamma Q H = 9.81\,(\text{SG})\,Q H = 0.00981\,\dot{m} H = Q\Delta P = \dot{m}v\Delta P$$ English (hp): $$P_w = \frac{w Q H}{550} = \frac{w\,(\text{gpm}/7.481)\,H}{33{,}000}$$ with $Q$ in $\text{ft}^3/\text{s}$, $w$ in $\text{lb/ft}^3$, and $H$ in ft.

> [!question]- PMPF4. Pump efficiency $e_p$, motor efficiency $e_m$, overall efficiency $e$, and shaft torque power relation
> $$e_p = \frac{P_w}{P_b}, \quad e_m = \frac{P_b}{P_i}, \quad e = \frac{P_w}{P_i} = e_p e_m, \quad P_b = \frac{2\pi T N}{60}$$ where $P_b$ is in W for torque $T$ in $\text{N}\cdot\text{m}$ and speed $N$ in rpm.

> [!question]- PMPF5. Boiler feed pump ideal work per kg $w_p$, shaft work $w_{\text{shaft}}$, and water temperature rise $\Delta t$
> $$w_p = gH = 0.00981\,H = v\Delta P \text{ (kJ/kg)}, \quad w_{\text{shaft}} = \frac{w_p}{e_p}, \quad \Delta t = \frac{w_p(1/e_p - 1)}{c_p}$$ with $H$ in m and $c_p \approx 4.187\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- PMPF6. System head curve $H_{\text{sys}}$ and combined head/flow rules for two identical pumps in series vs. parallel
> $$H_{\text{sys}} = H_{\text{static}} + KQ^2$$ Series: same flow $Q$, heads add ($H_{\text{ser}} = 2H_p(Q)$). Parallel: same head $H$, flows add ($H_{\text{par}} = H_p(Q/2)$).

> [!question]- PMPF7. Pump affinity laws for speed change $N$ (constant $D$) and impeller trim $D$ (constant $N$)
> Speed change: $$\frac{Q_1}{Q_2} = \frac{N_1}{N_2}, \quad \frac{H_1}{H_2} = \left(\frac{N_1}{N_2}\right)^2, \quad \frac{P_1}{P_2} = \left(\frac{N_1}{N_2}\right)^3$$ Impeller trim (small trim, same $N$): $$\frac{Q_1}{Q_2} = \frac{D_1}{D_2}, \quad \frac{H_1}{H_2} = \left(\frac{D_1}{D_2}\right)^2, \quad \frac{P_1}{P_2} = \left(\frac{D_1}{D_2}\right)^3$$

> [!question]- PMPF8. Exact geometric similarity relations for two similar pumps of different speed $N$ and diameter $D$
> $$Q \propto ND^3, \qquad H \propto N^2D^2, \qquad P \propto N^3D^5$$ so $\dfrac{Q_1}{N_1 D_1^3} = \dfrac{Q_2}{N_2 D_2^3}$ at homologous points.

> [!question]- PMPF9. Pump specific speed $N_s$ in US units and conversion from dimensionless SI specific speed $\omega_s$
> $$N_s = \frac{N\sqrt{Q}}{H^{3/4}}$$ with $N$ in rpm, $Q$ in gpm (half total $Q$ for double suction), and $H$ in ft per stage. Dimensionless SI: $$\omega_s = \frac{\omega\sqrt{Q}}{(gH)^{3/4}}, \qquad N_s(\text{US}) = 2733\,\omega_s$$

> [!question]- PMPF10. Allowable head per stage from a specific speed limit and the board tip-speed rule for impeller diameter $D$
> Head per stage: $$H_{\text{stage}} = \left(\frac{N\sqrt{Q}}{N_s}\right)^{4/3}, \qquad n = \left\lceil \frac{H_{\text{total}}}{H_{\text{stage}}} \right\rceil$$ Board tip-speed rule ($K_u = 1$): $$\pi D N = \sqrt{2gh}$$ with $N$ in rev/s.

> [!question]- PMPF11. Net positive suction head available ($\text{NPSH}_A$) from a supply tank and the no-cavitation criterion
> $$\text{NPSH}_A = \frac{P_0 - P_v}{\gamma} + z_s - h_{f,s}$$ using absolute pressures ($z_s > 0$ flooded, $z_s < 0$ suction lift). No cavitation when $\text{NPSH}_A \ge \text{NPSH}_R$.

> [!question]- PMPF12. Double-acting reciprocating pump displacement $V_D$ (rod neglected and considered), slip $S$, percent slip $\%S$, and volumetric efficiency $e_v$
> Rod neglected: $$V_D = \frac{\pi D^2 L N}{2}$$ Rod considered: $$V_D = \frac{\pi D^2}{4}LN + \frac{\pi}{4}(D^2 - d^2)LN$$ Slip and efficiency: $$S = V_D - Q, \quad \%S = \frac{V_D - Q}{V_D}\times 100, \quad e_v = \frac{Q}{V_D} = 1 - \frac{\%S}{100}$$


## Problems with fresh numbers

### PMPP1

Water ($\rho = 1000\text{ kg/m}^3$) flows through a pump at 38 kg/s. The intake gauge sits 2.0 m below the pump centerline and reads 110 kPa gauge; the discharge gauge sits 0.6 m below the pump centerline and reads 480 kPa gauge. The intake and discharge pipe areas are 0.085 $\text{m}^2$ and 0.078 $\text{m}^2$, and the pump efficiency is 70\%.

> [!question]- Part 1. Find the total dynamic head $H$ in m.
> **Hint**
>
> Use the gauge form $H = (P_d - P_s)/\gamma + (z_d - z_s) + (V_d^2 - V_s^2)/(2g)$ with each gauge below the centerline entered as a negative elevation.
>
> **Work**
>
> $Q = 0.0380\text{ m}^3/\text{s}$, $V_s = 0.447\text{ m/s}$, $V_d = 0.487\text{ m/s}$. $H = (480 - 110)/9.81 + (2.0 - 0.6) + (0.487^2 - 0.447^2)/(2\cdot 9.81) = 37.717 + 1.40 + 0.002 = 39.119\text{ m}$.
>
> **Answer:** $H = 39.12$ m

> [!question]- Part 2. Find the hydraulic (water) power $P_w$ and the brake power $P_b$ in kW.
> **Hint**
>
> $P_w = \gamma Q H$ does not use pump efficiency; divide by $e_p$ to get $P_b$.
>
> **Work**
>
> $P_w = (9.81)(0.0380)(39.119) = 14.58\text{ kW}$; $P_b = 14.58/(70/100) = 20.83\text{ kW}$.
>
> **Answer:** $P_w = 14.58$ kW; $P_b = 20.83$ kW

### PMPP2

Water is pumped at 18 L/s from open reservoir A at 6 m elevation to open reservoir B at 50 m elevation. The pump centerline is at 3 m elevation. The suction pipe (150 mm ID) has a head loss of 3 times its velocity head, and the discharge pipe (100 mm ID) has a head loss of 26 times its velocity head. Overall system efficiency is 68\%.

> [!question]- Part 1. Find the total dynamic head $H$ (m) and motor input power $P_{\text{in}}$ (kW).
> **Hint**
>
> Between two open reservoirs at rest, $H = (z_B - z_A) + h_{L,s} + h_{L,d}$ and $P_{\text{in}} = \gamma Q H / e_o$.
>
> **Work**
>
> $V_s = 1.019\text{ m/s}$, $V_d = 2.292\text{ m/s}$, $h_{L,s} = 0.1586\text{ m}$, $h_{L,d} = 6.9605\text{ m}$. $H = (50 - 6) + 0.1586 + 6.9605 = 51.119\text{ m}$. $P_{\text{in}} = (9.81)(0.018)(51.119)/(68/100) = 13.27\text{ kW}$.
>
> **Answer:** $H = 51.12$ m; $P_in = 13.27$ kW

> [!question]- Part 2. Find the suction gauge reading $P_s$ and discharge gauge reading $P_d$ at the pump centerline in kPa.
> **Hint**
>
> Apply Bernoulli from reservoir A to the suction flange ($P_s/\gamma = (z_A - z_p) - V_s^2/(2g) - h_{L,s}$) and from the discharge flange to reservoir B ($P_d/\gamma = (z_B - z_p) + h_{L,d} - V_d^2/(2g)$).
>
> **Work**
>
> $P_s = 9.81[(6 - 3) - 0.0529 - 0.1586] = 27.4\text{ kPa}$; $P_d = 9.81[(50 - 3) + 6.9605 - 0.2677] = 526.7\text{ kPa}$.
>
> **Answer:** $P_s = 27.35$ kPa; $P_d = 526.7$ kPa

### PMPP3

A pump delivers 160 gpm of water (specific weight $w = 61.800\text{ lb/ft}^3$) at a discharge pressure of 210 psig. The suction gauge reads 2 inHg vacuum at the same elevation. Suction and discharge pipe diameters are 6 in and 5 in. Pump efficiency is 65\% and motor efficiency is 80\%. Use $1\text{ hp} = 0.746\text{ kW}$.

> [!question]- Part 1. Find the suction gauge pressure $P_s$ in psig (include the negative sign) and the total dynamic head $H$ in ft.
> **Hint**
>
> Convert inHg vacuum to negative psig using $14.7/29.92$, then compute $H = (P_d - P_s)(144)/w + (V_d^2 - V_s^2)/(2g)$.
>
> **Work**
>
> $P_s = -2(14.7/29.92) = -0.983\text{ psig}$. $Q = 0.3565\text{ ft}^3/\text{s}$, $V_s = 1.815\text{ ft/s}$, $V_d = 2.614\text{ ft/s}$. $H = [210 - (-0.983)](144)/61.800 + (2.614^2 - 1.815^2)/64.4 = 491.7\text{ ft}$.
>
> **Answer:** $P_s = -0.9826$ psig; $H = 491.7$ ft

> [!question]- Part 2. Find the water horsepower (hp) and the electrical power input to the drive motor (kW).
> **Hint**
>
> $\text{whp} = wQH/550$, then divide by $e_p$ and $e_m$, and multiply by $0.746\text{ kW/hp}$.
>
> **Work**
>
> $\text{whp} = (61.800)(0.3565)(491.7)/550 = 19.69\text{ hp}$; $P_{\text{in}} = [19.69/(65/100 \cdot 80/100)](0.746) = 28.25\text{ kW}$.
>
> **Answer:** $whp = 19.69$ hp; $P_in = 28.25$ kW

### PMPP4

A boiler feed pump receives water at 150 $^\circ\text{C}$ and pumps it against a total head of 1300 m with a pump efficiency of 76\%. Assuming the temperature rise comes entirely from pump inefficiency and taking $c_p = 4.187\text{ kJ/(kg}\cdot\text{K)}$, analyze the pump work and exit temperature.

> [!question]- Part 1. Find the ideal pump work $w_p$ and the actual shaft work per kilogram $w_{\text{shaft}}$ in kJ/kg.
> **Hint**
>
> $w_p = 0.00981\,H$ kJ/kg and $w_{\text{shaft}} = w_p/e_p$.
>
> **Work**
>
> $w_p = 0.00981(1300) = 12.753\text{ kJ/kg}$; $w_{\text{shaft}} = 12.753/(76/100) = 16.780\text{ kJ/kg}$.
>
> **Answer:** $w_p = 12.753$ kJ/kg; $w_shaft = 16.780$ kJ/kg

> [!question]- Part 2. Estimate the water temperature rise $\Delta t$ (K) and the leaving water temperature $t_2$ ($^\circ\text{C}$).
> **Hint**
>
> Lost work $q = w_{\text{shaft}} - w_p$ heats the water: $\Delta t = q/c_p$.
>
> **Work**
>
> $q = 16.780 - 12.753 = 4.027\text{ kJ/kg}$; $\Delta t = 4.027/4.187 = 0.962\text{ K}$; $t_2 = 150 + 0.962 = 150.96\,^\circ\text{C}$.
>
> **Answer:** $Delta t = 0.9618$ K; $t_2 = 150.96$ C

### PMPP5

A single centrifugal pump has the head-capacity curve $H = 65 - 0.010Q^2$ ($H$ in m, $Q$ in L/s). It feeds a piping system whose system curve is $H_{\text{sys}} = 8 + 0.002Q^2$.

> [!question]- Part 1. Find the operating flow $Q_1$ (L/s) and head $H_1$ (m) with one pump running.
> **Hint**
>
> Set $A - BQ^2 = H_{\text{st}} + KQ^2$ and solve for $Q$.
>
> **Work**
>
> $Q_1 = \sqrt{(65 - 8)/(0.010 + 0.002)} = 68.9\text{ L/s}$; $H_1 = 8 + 0.002(68.9)^2 = 17.5\text{ m}$.
>
> **Answer:** $Q_1 = 68.92$ L/s; $H_1 = 17.50$ m

> [!question]- Part 2. Find the operating flow with two identical pumps in series ($Q_{\text{ser}}$) and in parallel ($Q_{\text{par}}$) in L/s.
> **Hint**
>
> Series doubles $A$ and $B$: $2A - 2BQ^2 = H_{\text{st}} + KQ^2$. Parallel divides $B$ by $4$: $A - (B/4)Q^2 = H_{\text{st}} + KQ^2$.
>
> **Work**
>
> Series: $Q_{\text{ser}} = \sqrt{(2\cdot 65 - 8)/(2\cdot 0.010 + 0.002)} = 74.5\text{ L/s}$. Parallel: $Q_{\text{par}} = \sqrt{(65 - 8)/(0.010/4 + 0.002)} = 112.5\text{ L/s}$.
>
> **Answer:** $Q_ser = 74.47$ L/s; $Q_par = 112.5$ L/s

### PMPP6

A centrifugal pump running at 350 rpm delivers 30 L/s against a head of 45 m and draws 14 kW. The pump speed is increased to 441 rpm at the same efficiency.

> [!question]- Part 1. Find the new capacity $Q_2$ and the increase in capacity $\Delta Q$ in L/s.
> **Hint**
>
> $Q_2 = Q_1(N_2/N_1)$ and $\Delta Q = Q_2 - Q_1$.
>
> **Work**
>
> $N_2/N_1 = 441/350 = 1.2600$; $Q_2 = 30(1.2600) = 37.80\text{ L/s}$; $\Delta Q = 37.80 - 30 = 7.80\text{ L/s}$.
>
> **Answer:** $Q_2 = 37.80$ L/s; $Delta Q = 7.800$ L/s

> [!question]- Part 2. Find the increase in head $\Delta H$ (m) and the increase in power $\Delta P$ (kW).
> **Hint**
>
> Compute $H_2 = H_1(N_2/N_1)^2$ and $P_2 = P_1(N_2/N_1)^3$, then subtract $H_1$ and $P_1$.
>
> **Work**
>
> $H_2 = 45(1.2600)^2 = 71.44\text{ m} \Rightarrow \Delta H = 26.44\text{ m}$. $P_2 = 14(1.2600)^3 = 28.01\text{ kW} \Rightarrow \Delta P = 14.01\text{ kW}$.
>
> **Answer:** $Delta H = 26.44$ m; $Delta P = 14.01$ kW

### PMPP7

A double-suction, single-stage centrifugal pump delivers 1150 $\text{m}^3/\text{h}$ of sea water (SG = 1.03) from a tidal source whose level varies 2.6 m between high tide and low tide. The pump centerline is 3.4 m above high tide and discharges 6.0 m above the centerline. Suction pipe head loss is 1.4 m and discharge loss is 4.0 m. The pump is coupled to a 1450 rpm motor. Use $1\text{ m} = 3.281\text{ ft}$ and $1\text{ gal} = 3.785\text{ L}$.

> [!question]- Part 1. Find the worst-case (low-tide) total head $H$ in ft and the flow per impeller eye $Q_{\text{eye}}$ in gpm.
> **Hint**
>
> At low tide, suction lift is high-tide lift plus tide range. Halve the total flow for double suction before converting to gpm.
>
> **Work**
>
> $H = (2.6 + 3.4 + 1.4) + (6.0 + 4.0) = 17.40\text{ m} = 57.09\text{ ft}$. $Q_{\text{eye}} = (1150/2)(1000)/(3.785\cdot 60) = 2,531.9\text{ gpm}$.
>
> **Answer:** $H = 57.09$ ft; $Q_eye = 2,531.9$ gpm

> [!question]- Part 2. Find the US specific speed $N_s$ in rpm.
> **Hint**
>
> $N_s = N\sqrt{Q_{\text{eye}}}/H^{3/4}$ with $Q_{\text{eye}}$ in gpm and $H$ in ft. Specific gravity does not enter.
>
> **Work**
>
> $N_s = 1450\sqrt{ 2,531.9 } / (57.09)^{3/4} = 3,513\text{ rpm}$.
>
> **Answer:** $N_s = 3,513$ rpm

### PMPP8

A pump draws warm water (vapor pressure $P_v = 17.50\text{ kPa}$, density $\rho = 988\text{ kg/m}^3$) from an open tank at atmospheric pressure 101.325 kPa through a suction lift of 2.1 m. The suction-line friction loss is 0.4 m, and the pump requires $\text{NPSH}_R = 4.5\text{ m}$.

> [!question]- Part 1. Find the net positive suction head available ($\text{NPSH}_A$) in m.
> **Hint**
>
> $\text{NPSH}_A = (P_{\text{atm}} - P_v)/\gamma - z_{\text{lift}} - h_{f,s}$ with $\gamma = \rho g/1000$ in $\text{kN/m}^3$.
>
> **Work**
>
> $\gamma = (988)(9.81)/1000 = 9.692\text{ kN/m}^3$. $\text{NPSH}_A = (101.325 - 17.50)/9.692 - 2.1 - 0.4 = 6.15\text{ m}$.
>
> **Answer:** $NPSH_A = 6.149$ m

> [!question]- Part 2. Find the maximum allowable suction lift $z_{\text{max}}$ (m) to avoid cavitation at the given $\text{NPSH}_R$.
> **Hint**
>
> Set $\text{NPSH}_A = \text{NPSH}_R$ and solve for $z_{\text{lift}}$.
>
> **Work**
>
> $z_{\text{max}} = (101.325 - 17.50)/9.692 - 0.4 - 4.5 = 3.75\text{ m}$.
>
> **Answer:** $z_max = 3.749$ m


## Terms

> [!question]- PMPT1. Centrifugal pump (volute vs. diffuser casing)
> A kinetic pump that imparts velocity to liquid with a high-speed rotating impeller and converts it to pressure in either a spiral **volute** casing or stationary **diffuser** (turbine) vanes.

> [!question]- PMPT2. Positive displacement pump (rotary vs. reciprocating)
> A pump whose flow is fixed by displacement and speed: **rotary** pumps use rotating gears, screws, cams, or vanes inside a fixed casing, while **reciprocating** pumps use a back-and-forth piston or plunger with valves.

> [!question]- PMPT3. Foot valve with strainer and discharge check valve
> The **foot valve with strainer** sits at the bottom of the suction pipe to keep the suction line primed and block debris; the **discharge check valve** prevents backflow when the pump stops.

> [!question]- PMPT4. Double-suction impeller vs. multistage pump
> A **double-suction** impeller admits liquid from both sides so each eye carries half the total flow; a **multistage** pump places several impellers in series on one shaft so each stage adds its own head.

> [!question]- PMPT5. Closed, semi-open, and open impellers
> **Closed** impellers are shrouded on both sides for clean liquids, **semi-open** impellers have one shroud, and **open** impellers have no shrouds to pass liquids carrying solids.

> [!question]- PMPT6. Total dynamic head (TDH)
> The total energy per unit weight added by the pump, equal to the algebraic sum of static head, pressure head difference, velocity head difference, and suction plus discharge friction heads.

> [!question]- PMPT7. Shutoff head and best efficiency point (BEP)
> **Shutoff head** is the maximum head a centrifugal pump develops at zero flow (closed discharge valve); the **BEP** is the flow and head where pump efficiency peaks.

> [!question]- PMPT8. Specific speed ($N_s$)
> The speed (rpm) at which a geometrically similar impeller would run to deliver 1 gpm against 1 ft of head; it classifies impeller shape from radial to mixed to axial flow.

> [!question]- PMPT9. Cavitation
> Formation of vapor bubbles where absolute liquid pressure drops to vapor pressure (typically at the impeller vane inlet), followed by violent collapse downstream causing noise, vibration, pitting, and head/efficiency loss.

> [!question]- PMPT10. $\text{NPSH}_A$ vs. $\text{NPSH}_R$
> $\text{NPSH}_A$ (available) is the suction head above vapor pressure supplied by the **installation**; $\text{NPSH}_R$ (required) is the minimum suction head demanded by the **pump** at its speed and flow to prevent cavitation.


## Theory check

> [!question]- PMPC1. Why does a reciprocating pump require a relief valve while a centrifugal pump can run briefly against a closed discharge valve?
> A positive displacement pump forces a fixed volume per stroke regardless of pressure, so a closed discharge valve builds pressure until something ruptures; a centrifugal pump simply churns at its finite shutoff head.

> [!question]- PMPC2. How does a suction vacuum gauge reading enter $(P_d - P_s)/\gamma$, and what error happens if you drop its sign?
> A vacuum reading is below atmospheric pressure, so $P_s$ enters as a **negative** number and $P_d - P_s$ adds the magnitudes; dropping the sign subtracts the vacuum and underestimates total head.

> [!question]- PMPC3. Why is pump efficiency excluded when computing hydraulic (water) power $P_w$?
> Hydraulic power $P_w = \gamma Q H$ is the energy actually delivered to the liquid; pump efficiency relates $P_w$ to shaft brake power ($P_b = P_w/e_p$), and overall efficiency relates $P_w$ to motor input ($P_i = P_w/(e_p e_m)$).

> [!question]- PMPC4. Do two identical pumps in series double the head, or in parallel double the flow, on a real piping system?
> No. Series doubles head at a given flow and parallel doubles flow at a given head, but because the system curve rises with $Q^2$, the new operating point gives less than double; use series on steep systems and parallel on flat systems.

> [!question]- PMPC5. Along what curve do homologous points move when pump speed changes, and why does power rise much faster than flow?
> Homologous points move along a parabola $H \propto Q^2$ because $Q \propto N$ and $H \propto N^2$; since $P \propto Q H$, power scales as $N^3$, so a small speed increase causes a large jump in power.

> [!question]- PMPC6. How does impeller geometry vary with US specific speed $N_s$, and why are high-head, low-flow pumps multistaged?
> Low $N_s$ (about 500 to 4000) gives narrow radial impellers, 4000 to 9000 gives mixed flow, and above 9000 gives axial propellers. Below $N_s \approx 500$ a single stage is inefficient, so total head is split across multiple stages.

> [!question]- PMPC7. Why are boiler feed pumps placed below an elevated deaerator instead of lifting hot water from a sump?
> Hot water has a high vapor pressure, and in a saturated deaerator $P_0 = P_v$ so $(P_0 - P_v)/\gamma = 0$; only positive static elevation $z_s$ above the pump centerline remains to supply $\text{NPSH}_A$.

> [!question]- PMPC8. List five practical ways to eliminate cavitation in a pumping installation.
> Lower the pump or raise the source tank, shorten and enlarge the suction pipe to cut $h_{f,s}$, reduce pump speed or flow, switch to a double-suction impeller or add an inducer, or cool the liquid to lower $P_v$.
