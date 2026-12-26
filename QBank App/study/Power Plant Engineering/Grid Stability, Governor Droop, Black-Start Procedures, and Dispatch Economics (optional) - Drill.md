---
type: drill-set
generated: drill_to_md
drill: ppe-grid-stability-droop-blackstart-dispatch
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Design with Renewable Energy
semester: 4th Year - 1st Semester
topic: "Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional)"
companion: "[[Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional)]]"
tags:
  - drill
---
# Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional)]].

## Formulas from memory

> [!question]- GSDF1. Generator inertia constant H and stored kinetic energy
> $H = \dfrac{E_k}{S_{\text{rated}}} = \dfrac{\frac{1}{2}J\omega_{sm}^2}{S_{\text{rated}}}$ (in seconds; $1\text{ MVA}\cdot\text{s} = 1\text{ MJ}$)

> [!question]- GSDF2. Equivalent system inertia constant for parallel units
> $H_{\text{sys}} = \dfrac{\sum H_i S_i}{\sum S_i} = \dfrac{E_{k,\text{total}}}{S_{\text{sys}}}$

> [!question]- GSDF3. Initial Rate of Change of Frequency (RoCoF) after a power mismatch
> $\text{RoCoF} = \dfrac{df}{dt} = \dfrac{f_0\,\Delta P}{2 H_{\text{sys}} S_{\text{sys}}} = \dfrac{f_0\,\Delta P}{2 E_{k,\text{total}}}$

> [!question]- GSDF4. Critical clearing angle for a 3-phase terminal fault with unchanged post-fault P_max
> $\cos\delta_{\text{cr}} = \cos\delta_{\max} + \dfrac{P_m}{P_{\max}}(\delta_{\max} - \delta_0)$ with $\delta_0, \delta_{\max}$ in radians

> [!question]- GSDF5. Governor speed droop R and stiffness beta in MW/Hz
> $R = \dfrac{f_{\text{nl}} - f_{\text{fl}}}{f_0}$, $\quad \beta_i = \dfrac{P_{\text{rated},i}}{R_i\,f_0}$

> [!question]- GSDF6. Steady-state frequency drop with parallel governors and load damping D
> $\Delta f = -\dfrac{\Delta P_L}{\sum \beta_i + D\,(P_{L0}/f_0)}$, $\quad \Delta P_i = -\beta_i\,\Delta f$

> [!question]- GSDF7. Area Control Error (ACE) for secondary AGC
> $\text{ACE}_i = (P_{\text{tie,act},i} - P_{\text{tie,sched},i}) + B_i(f_{\text{act}} - f_0)$ (export positive)

> [!question]- GSDF8. Maximum nominal black-start feeder load under Cold Load Pickup (CLPU)
> $P_{\text{feeder,nom}} = \dfrac{\min(P_{\text{headroom}},\,\beta_{\text{BS}}\Delta f_{\text{allow}})}{\text{CLPU}}$

> [!question]- GSDF9. Lossless equal incremental cost criterion and closed-form system lambda
> $\dfrac{dF_i}{dP_i} = b_i + 2c_i P_i = \lambda$, $\quad \lambda = \dfrac{P_D + \sum b_i/(2c_i)}{\sum 1/(2c_i)}$

> [!question]- GSDF10. Penalty factor and lossy economic dispatch coordination equation
> $L_i = \dfrac{1}{1 - \partial P_L / \partial P_i}$, $\quad L_i\dfrac{dF_i}{dP_i} = \lambda$


## Problems with fresh numbers

### GSD1

A 60 Hz islanded grid has online steam units rated 1400 MVA (H = 5.5 s), combined-cycle units rated 800 MVA (H = 4.2 s), hydro units rated 600 MVA (H = 3.5 s), and inverter-based solar PV rated 400 MVA (H = 0 s). A 180 MW generator trips offline suddenly.

> [!question]- Part 1. Find the equivalent system inertia constant H_sys (in seconds).
> **Hint**
>
> $E_{k,\text{total}} = \sum H_i S_i$ and $H_{\text{sys}} = E_{k,\text{total}} / S_{\text{sys}}$
>
> **Work**
>
> $S_{\text{sys}} = 3200$ MVA, $E_k = 13,160.0$ MJ, $H_{\text{sys}} = 13,160.0/3200 = 4.11$ s
>
> **Answer:** $H_sys = 4.112$ s

> [!question]- Part 2. Find the magnitude of the initial RoCoF (in Hz/s).
> **Hint**
>
> $|\text{RoCoF}| = f_0 \Delta P / (2 E_{k,\text{total}})$
>
> **Work**
>
> $|\text{RoCoF}| = (60)(180) / (2 \times 13,160.0) = 0.410$ Hz/s
>
> **Answer:** $|RoCoF| = 0.4103$ Hz/s

### GSD2

Two parallel 60 Hz generators operate with ample headroom: Unit 1 is rated 250 MW with droop 0.04 (decimal), and Unit 2 is rated 450 MW with droop 0.06 (decimal). Neglecting load damping, a sudden 60 MW load increase occurs.

> [!question]- Part 1. Find the new steady-state grid frequency (in Hz).
> **Hint**
>
> $\beta_i = P_{\text{rated},i}/(R_i f_0)$ and $f_{\text{new}} = 60 - \Delta P_L / (\beta_1 + \beta_2)$
>
> **Work**
>
> $\beta_1 = 104.17$, $\beta_2 = 125.00$ MW/Hz; $\Delta f = -60/229.17 = -0.262$ Hz; $f_{\text{new}} = 59.74$ Hz
>
> **Answer:** $f_new = 59.74$ Hz

> [!question]- Part 2. Find the load pickup of Unit 1 (in MW).
> **Hint**
>
> $\Delta P_1 = \beta_1 |\Delta f|$
>
> **Work**
>
> $\Delta P_1 = (104.17)(0.262) = 27.27$ MW
>
> **Answer:** $Delta P_1 = 27.27$ MW

### GSD3

During a black-start restoration, a 40 MW hydro unit (60 Hz, droop 0.05 decimal) supplies the auxiliary cranking load of a 300 MW coal plant (auxiliary fraction 0.08) at an initial island frequency of 60.2 Hz. Operators must pick up a radial feeder with a Cold Load Pickup factor of 1.8 without letting frequency drop below 59.0 Hz or exceeding hydro capacity.

> [!question]- Part 1. Find the coal plant auxiliary cranking power (in MW).
> **Hint**
>
> $P_{\text{aux}} = f_{\text{aux}} P_{\text{coal}}$
>
> **Work**
>
> $P_{\text{aux}} = (0.08)(300) = 24.00$ MW
>
> **Answer:** $P_aux = 24.00$ MW

> [!question]- Part 2. Find the maximum nominal (pre-blackout) feeder block that can be closed in one step (in MW).
> **Hint**
>
> Find $\min(P_{\text{headroom}}, \beta \Delta f_{\text{allow}})$ then divide by CLPU
>
> **Work**
>
> Headroom $= 16.00$ MW, $\Delta P_{\text{freq}} = 16.00$ MW, governing step $= 16.00$ MW; $P_{\text{nom}} = 16.00/1.8 = 8.89$ MW
>
> **Answer:** $P_feeder,nom = 8.889$ MW

### GSD4

Two unconstrained thermal units supply a lossless load of 250 MW with incremental fuel costs $dF_1/dP_1 = 2600 + 2(4.5)P_1$ and $dF_2/dP_2 = 3100 + 2(5)P_2$ (PHP/MWh).

> [!question]- Part 1. Find the optimal system incremental cost lambda (in PHP/MWh).
> **Hint**
>
> $\lambda = (P_D + \sum b_i/(2c_i)) / \sum(1/(2c_i))$
>
> **Work**
>
> $\lambda = (250 + 598.89) / 0.2111 = 4,021.05$ PHP/MWh
>
> **Answer:** $lambda = 4,021.05$ PHP/MWh

> [!question]- Part 2. Find the optimal output of Unit 1 (in MW).
> **Hint**
>
> $P_1 = (\lambda - b_1)/(2c_1)$
>
> **Work**
>
> $P_1 = (4,021.05 - 2600)/(2 \times 4.5) = 157.89$ MW
>
> **Answer:** $P_1 = 157.89$ MW

### GSD5

A remote thermal plant has incremental fuel cost $dF_1/dP_1 = 22 + 0.1 P_1$ ($/MWh) and transmission loss term $B_{11} = 0.0005$ MW^-1 (with $B_{12} = 0$). The system marginal cost at the load center is $\lambda = 34$ $/MWh.

> [!question]- Part 1. Find the optimal plant output P_1 (in MW).
> **Hint**
>
> $P_1 = (\lambda - b_1)/(2c_1 + 2\lambda B_{11})$
>
> **Work**
>
> $P_1 = (34 - 22)/(0.1 + 2(34)(0.0005)) = 89.55$ MW
>
> **Answer:** $P_1 = 89.55$ MW

> [!question]- Part 2. Find the plant penalty factor L_1 (dimensionless).
> **Hint**
>
> $L_1 = 1/(1 - 2 B_{11} P_1)$
>
> **Work**
>
> $\text{ITL}_1 = 2(0.0005)(89.55) = 0.0896$; $L_1 = 1/(1 - 0.0896) = 1.0984$
>
> **Answer:** $L_1 = 1.0984$


## Terms

> [!question]- GSDT1. Inertia constant H
> Ratio of stored rotational kinetic energy at synchronous speed to rated MVA ($E_k / S_{\text{rated}}$), measured in seconds.

> [!question]- GSDT2. Equal-area criterion
> Transient stability test stating that a synchronous rotor stays synchronized if post-fault decelerating area $A_2$ equals or exceeds fault accelerating area $A_1$.

> [!question]- GSDT3. Speed droop (speed regulation) R
> Fractional frequency drop from no load to full load at a fixed speed-changer setting, allowing parallel units to share load stably.

> [!question]- GSDT4. Area Control Error (ACE)
> Composite tie-line and frequency mismatch ($\Delta P_{\text{tie}} + B\Delta f$) used by AGC to command secondary reserve only in the area with the deficit.

> [!question]- GSDT5. Cranking path
> Pre-designated, cleared transmission corridor energized by a black-start unit to deliver auxiliary startup power to a non-black-start thermal plant.

> [!question]- GSDT6. Cold Load Pickup (CLPU)
> Temporary 1.5x to 2.5x demand surge when re-energizing feeders after a prolonged outage due to lost thermostatic diversity and motor inrush.

> [!question]- GSDT7. Penalty factor L_i
> Multiplier $1/(1 - \partial P_L/\partial P_i)$ that scales a remote plant's incremental fuel cost to account for transmission losses.

> [!question]- GSDT8. Locational Marginal Price (LMP)
> Wholesale energy price at a specific substation equal to the sum of marginal energy cost, marginal loss cost, and transmission congestion cost.


## Theory check

> [!question]- GSDQ1. What are the normal operating frequency limits under the Philippine Grid Code (PGC 2016)?
> 59.4 Hz to 60.6 Hz (+/- 0.6 Hz around 60.0 Hz nominal) on the main Luzon, Visayas, and Mindanao grids.

> [!question]- GSDQ2. Why can two parallel synchronous generators not both run in isochronous (0% droop) mode?
> Tiny speed-sensor calibration differences make them fight for load until one hits its maximum limit and the other trips on reverse power.

> [!question]- GSDQ3. Between two equally rated generators with 4% droop and 5% droop, which picks up more MW during a load increase?
> The 4% droop unit picks up more load (ratio 5:4) because a smaller droop percentage produces a stiffer MW/Hz slope.

> [!question]- GSDQ4. What minimum Secondary Reserve (SRAS) does the ERC require on Philippine grids?
> At least 4% of hourly forecast grid demand, controlled via AGC.

> [!question]- GSDQ5. Why can a large coal-fired steam plant not black-start itself?
> Its boiler feed pumps, draft fans, and pulverizers require 5% to 10% of rated MW as auxiliary power before steam can be generated.

> [!question]- GSDQ6. How does a unit's fixed no-load fuel constant a_i affect lossless economic dispatch among online units?
> It has no effect on the MW split because it drops out when differentiating $F_i(P_i)$, though it matters in total hourly cost and unit commitment.
