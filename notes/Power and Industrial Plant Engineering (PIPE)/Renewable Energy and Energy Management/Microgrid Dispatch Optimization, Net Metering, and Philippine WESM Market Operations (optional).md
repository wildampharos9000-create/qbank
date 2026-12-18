---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional)"
subtopic:
  - "Microgrid Dispatch Optimization"
  - "Philippine Net Metering and DER Rules"
  - "Philippine WESM Market Operations"
semester: "3rd Year - 2nd Semester"
board-subject: PIPE
status: unread
optional: true
needs:
  - "[[Energy storage & grid integration]]"
  - "[[Energy management & auditing]]"
concepts:
  - IEEE 2030.7 three-level microgrid control hierarchy (Primary, Secondary, Tertiary)
  - Philippine Microgrid Systems Act (RA 11646) and Microgrid System Providers (MGSP)
  - Economic dispatch, quadratic fuel cost curves, and equal incremental cost (lambda iteration)
  - Generator capacity clamping, transmission loss penalty factors, and Unit Commitment MILP
  - Intertemporal BESS State of Charge (SoC) dynamics and complementarity constraints
  - Time-of-Use (TOU) arbitrage profitability threshold with round-trip efficiency and degradation
  - Combined energy arbitrage and monthly peak-demand shaving optimization
  - Philippine Net Metering (RA 9513, ERC Res. 09 s. 2013, Res. 06 s. 2019, Res. 15 s. 2025)
  - Philippine DER Rules (ERC Res. 11 s. 2022), RCOA, and GEOP capacity ladder
  - Prosumer billing economics, Self-Consumption Ratio (SCR), Self-Sufficiency Ratio (SSR), and credit rollover
  - Philippine WESM architecture under EPIRA (RA 9136) and 5-minute EWDO dispatch intervals
  - Merit-order supply stack, System Marginal Price (SMP), and Locational Marginal Pricing (LMP)
  - Two-bus transmission congestion, Marginal Congestion Cost (MCC), and Congestion Rent
  - WESM Energy Trading Amount (ETA), Bilateral Contract Quantity (BCQ), and Line Rental (LLCC)
  - WESM Offer Price Cap (PHP 32,000/MWh), Offer Floor (-PHP 10,000/MWh), Secondary Price Cap (PHP 6,245/MWh), and Administered Price
  - Co-optimized WESM Reserve Market and generator opportunity-cost pricing
sources:
  - "Wood, A. J., Wollenberg, B. F. & Sheble, G. B., Power Generation, Operation, and Control, 3rd ed., Chs. 3, 4, 7, 8"
  - "Kirschen, D. S. & Strbac, G., Fundamentals of Power System Economics, 2nd ed., Chs. 3, 4, 6"
  - "Masters, G. M., Renewable and Efficient Electric Power Systems, 2nd ed., Chs. 8, 9"
  - "IEEE Std 2030.7-2017 (Microgrid Controllers) & IEEE Std 1547-2018 (DER Interconnection)"
  - "Republic Act No. 9136 (EPIRA of 2001), Republic Act No. 9513 (RE Act of 2008), and Republic Act No. 11646 (Microgrid Systems Act of 2022; DOE DC2022-05-0017)"
  - "ERC Resolution No. 09 s. 2013, Res. 06 s. 2019, Res. 11 s. 2022 (DER Rules), and Res. 15 s. 2025 (Amended Net-Metering Rules)"
  - "IEMOP WESM Rules, Price Determination Methodology (PDM) Manual (EWDO 5-minute dispatch), and Reserve Market Guidelines"
tags:
  - renewable-energy-and-energy-management
  - microgrid-dispatch
  - net-metering
  - wesm
  - optional-reading-pack
---

# Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional)

> [!abstract] Overview
> - **Section 1** establishes the physical microgrid control architecture under IEEE 2030.7 (primary, secondary, and tertiary loops) and the Philippine Microgrid Systems Act (RA 11646).
> - **Section 2** derives single-period economic dispatch (equal incremental cost and $\lambda$-iteration with generator limits) and extends it to multi-period Mixed-Integer Linear Programming (MILP) Unit Commitment.
> - **Section 3** formulates 24-hour microgrid dispatch with Battery Energy Storage Systems (BESS), combining Time-of-Use (TOU) arbitrage profitability thresholds with monthly peak-demand shaving.
> - **Section 4** covers the Philippine distributed generation regulatory ladder (Net Metering up to $100\text{ kW}$, DER Rules up to $1\text{ MW}$, GEOP, and RCOA) and quantifies how Self-Consumption Ratio drives rooftop solar payback.
> - **Section 5** explains the Philippine Wholesale Electricity Spot Market (WESM) gross-pool architecture, 5-minute Enhanced WESM Design and Operations (EWDO), merit-order clearing, and Locational Marginal Pricing (LMP) under transmission congestion.
> - **Section 6** derives WESM settlement equations for Bilateral Contract Quantities (BCQ) and Line Rental (LLCC), reviews WESM price caps (including the PHP 6,245/MWh Secondary Price Cap), and explains co-optimized Reserve Market opportunity-cost pricing.
> - **Worked Examples 1 to 5** compute generator dispatch clamping, 24-hour BESS arbitrage and peak shaving, commercial Net Metering payback, two-bus congested LMP, and WESM BCQ settlement.

**Sources.** Wood, Wollenberg & Sheble *Power Generation, Operation, and Control* 3rd ed. (WWS); Kirschen & Strbac *Fundamentals of Power System Economics* 2nd ed. (KS); Masters *Renewable and Efficient Electric Power Systems* 2nd ed. (Masters); IEEE Std 2030.7-2017; Philippine statutes RA 9136 (EPIRA), RA 9513 (RE Act), and RA 11646 (Microgrid Systems Act); ERC Resolutions 09 s. 2013, 06 s. 2019, 11 s. 2022, and 15 s. 2025; and IEMOP WESM Rules and Price Determination Methodology (PDM) Manual.

**How to read this pack.** Sections 1 and 4 are regulatory and architectural frameworks paired with quantitative billing models. Sections 2, 3, 5, and 6 are calculation-heavy optimization and market-pricing sections. Every worked example builds on the same engineering economics and storage notation established in the prerequisite packs.

**Assumed background.** Battery C-rate, round-trip efficiency ($\eta_{\text{RTE}}$), State of Charge ($\text{SoC}$), Grid-Forming inverters, and microgrid Point of Common Coupling (PCC) hardware from [[Energy storage & grid integration]]; industrial utility demand charges, Time-of-Use tariffs, power factor, and Simple Payback Period ($\text{SPP}$) from [[Energy management & auditing]].

---

## 1. Microgrid control hierarchy and Philippine RA 11646

A commercial or island microgrid consists of a common medium-voltage or low-voltage AC bus ($13.8\text{ kV}$ or $480\text{ V}$, $60\text{ Hz}$) fed by local distributed energy resources (solar PV arrays, containerized LFP battery banks, and reciprocating gas or diesel generator sets) and tied to the distribution utility through a single **Point of Common Coupling (PCC)** switchgear cabinet. Inside that cabinet sit a fast solid-state or motorized transfer breaker, a bi-directional revenue meter, and protection relays that monitor bus frequency and voltage every cycle. Above those devices sits an industrial server called the **Microgrid Central Controller (MGCC)**, which polls meter telemetry over Modbus or IEC 61850 and issues active and reactive power setpoints to every inverter and engine governor. Without coordinated control across timescales, fast inverter trips fight slow engine governors during a cloud transient or grid fault, which drives bus voltage sag and nuisance blackouts *(IEEE 2030.7-2017; Masters Ch. 9)*.

### 1.1 Three-level hierarchical control (IEEE 2030.7)

Because electrical transients happen in milliseconds while fuel and tariff schedules evolve over hours, microgrid control is separated into three nested layers by timescale *(IEEE 2030.7-2017)*:

1. **Primary control (milliseconds to seconds, local hardware):** Runs autonomously inside each inverter Power Conversion System (PCS) and engine governor without waiting for external SCADA commands. When load jumps in islanded mode, Grid-Forming units share the sudden active and reactive load change using local **frequency-power ($P\text{-}f$) and voltage-reactive ($Q\text{-}V$) droop curves** (introduced in [[Energy storage & grid integration]], Section 5.3). Primary control stabilizes the bus immediately, but it leaves a small steady-state frequency or voltage offset (for example, $59.75\text{ Hz}$ instead of $60.00\text{ Hz}$).
2. **Secondary control (seconds to minutes, MGCC):** Measures the residual steady-state frequency error ($\Delta f$) and bus voltage error ($\Delta V$), then broadcasts small vertical shifts to the primary droop curves until bus frequency returns exactly to $60.00\text{ Hz}$ and voltage returns to $1.00\text{ pu}$. Secondary control also manages **planned and unplanned islanding transitions** and **resynchronization** across the PCC breaker by matching voltage magnitude, frequency, and phase angle before closing.
3. **Tertiary control (5 minutes to 24 hours, MGCC Energy Management System):** Solves an economic optimization problem over a rolling forecast horizon (typically 24 hours in 5-, 15-, or 60-minute steps). It decides how much power to import from or export to the utility, when to charge or discharge the BESS, and which fuel-burning gensets to start or stop to minimize total operating cost subject to equipment ratings and reliability reserves.

> [!info] Microgrid Central Controller (MGCC)
> The **Microgrid Central Controller (MGCC)** is the supervisory computer and software platform that executes Secondary control (voltage and frequency restoration, PCC synchronization) and Tertiary control (economic dispatch optimization and utility market interface) for a microgrid.
>
> It communicates with local DER controllers via SCADA protocols while leaving millisecond fault protection and droop sharing to Primary local hardware.
>
> *(IEEE Std 2030.7-2017, Sec. 4)*

> [!tip] Quick fact
> **Control separation rule:** Primary control must remain **communication-free** so the microgrid survives if the Ethernet or fiber SCADA network drops out. Secondary and Tertiary control improve power quality and operating cost, but losing them must never crash bus stability *(IEEE 2030.7-2017)*.

![[reem-mg-01-control-hierarchy-and-pcc.webp|540]]
*Figure 1. Left: IEEE 2030.7 three-level microgrid control hierarchy showing timescales and upward/downward signals. Right: Single-line architecture of a grid-connected microgrid showing the PCC static switch, bi-directional meter, MGCC, and local DERs (IEEE 2030.7-2017; Masters Ch. 9).*

### 1.2 Philippine Microgrid Systems Act (RA 11646)

In the Philippines, thousands of remote barangays and off-grid islands sit outside the main Luzon, Visayas, and Mindanao grids, historically relying on subsidized diesel plants run by the National Power Corporation Small Power Utilities Group (NPC-SPUG). **Republic Act No. 11646 (Microgrid Systems Act)**, signed in January 2022 and implemented under **DOE Department Circular DC2022-05-0017**, opened these areas to private hybrid solar-BESS-diesel microgrids *(RA 11646; DOE DC2022-05-0017)*:

- **Unserved vs. underserved areas:** Distribution utilities (DUs) must inventory all unserved areas (no electricity access at all) and underserved areas (less than 24-hour service or chronic poor voltage quality) in their Local Total Electrification Roadmap (LTER). Areas not scheduled for DU grid extension are declared open by the DOE.
- **Microgrid System Provider (MGSP):** Any qualified private firm, cooperative, LGU, or joint venture can bid through a DOE-administered **Competitive Selection Process (CSP)** to build, own, and operate integrated generation and distribution microgrids in declared areas.
- **No congressional franchise required:** Under Section 8 of the IRR, owning and operating an MGSP microgrid in declared unserved or underserved areas is **not** classified as a traditional public utility requiring a congressional franchise. Instead, the MGSP secures an **Authority to Operate (ATO)** and a **Certificate of Compliance (COC)** from the Energy Regulatory Commission (ERC).
- **DU-operated microgrids:** A franchise DU may form a joint venture to operate a microgrid inside its franchise area as a DU-operated microgrid only if the DU holds at least **51% of the venture's capital** *(DOE DC2022-05-0017, Sec. 8–9)*.

> [!tip] Quick fact
> **RA 11646 licensing shortcut:** Unlike a conventional distribution utility (which requires a legislative franchise from Congress), a private **Microgrid System Provider (MGSP)** serving DOE-declared unserved or underserved areas only needs an ERC **Authority to Operate (ATO)** and **Certificate of Compliance (COC)** after winning a DOE Competitive Selection Process *(RA 11646; DOE DC2022-05-0017)*.

---

## 2. Economic dispatch and unit commitment

Suppose a factory microgrid runs two diesel or biogas generators in parallel to carry a $500\text{ kW}$ load. Dividing the load equally at $250\text{ kW}$ each looks fair, yet it almost always burns excess fuel. If raising Unit 1 by $1\text{ kW}$ costs PHP 8.20/h in extra fuel while lowering Unit 2 by $1\text{ kW}$ saves PHP 9.40/h, shifting that single kilowatt saves PHP 1.20/h with zero change in total output. Minimum fuel cost occurs only when shifting one kilowatt between any two unconstrained units produces zero net saving, which means their **marginal (incremental) fuel costs are equal** *(WWS Ch. 3, pp. 42–52)*.

### 2.1 Quadratic fuel-cost curves and equal incremental cost ($\lambda$-iteration)

A thermal generator's input-output heat rate curve is well approximated over its operating range by a convex quadratic function of active power output $P_i$ ($\text{kW}$ or $\text{MW}$). Multiplying the fuel input rate by fuel price yields the hourly operating cost $C_i(P_i)$ ($\text{PHP/h}$) *(WWS Ch. 3, pp. 43–45)*:

$$C_i(P_i) = a_i + b_i P_i + c_i P_i^2$$

where $a_i$ ($\text{PHP/h}$) is the no-load fixed running cost (friction, auxiliary pumps, excitation), $b_i$ ($\text{PHP/kWh}$) is the linear fuel slope, and $c_i > 0$ ($\text{PHP}/(\text{kW}^2\cdot\text{h})$) captures the rising heat rate at higher loads. Differentiating with respect to $P_i$ gives the **incremental cost ($\text{IC}_i$)** in $\text{PHP/kWh}$:

$$\text{IC}_i(P_i) = \frac{dC_i}{dP_i} = b_i + 2c_i P_i$$

To minimize total generation cost $\sum_{i=1}^{N} C_i(P_i)$ subject to the power balance constraint $\sum_{i=1}^{N} P_i = P_D$ (neglecting line losses), form the **Lagrangian** with multiplier $\lambda$ ($\text{PHP/kWh}$):

$$\mathcal{L}(P_1, \dots, P_N, \lambda) = \sum_{i=1}^{N} C_i(P_i) + \lambda \left( P_D - \sum_{i=1}^{N} P_i \right)$$

Setting $\partial \mathcal{L} / \partial P_i = 0$ yields the **Equal Incremental Cost Criterion**:

$$\frac{dC_i}{dP_i} = b_i + 2c_i P_i = \lambda \quad \implies \quad P_i = \frac{\lambda - b_i}{2c_i}$$

Substituting $P_i$ into $\sum P_i = P_D$ gives a direct closed-form solution for the unconstrained **system marginal cost** $\lambda$:

$$\lambda = \frac{P_D + \sum_{i=1}^{N} \dfrac{b_i}{2c_i}}{\sum_{i=1}^{N} \dfrac{1}{2c_i}}$$

> [!info] System marginal cost ($\lambda$)
> The **Lagrange multiplier $\lambda$** in economic dispatch is the **system incremental cost**: the exact cost in PHP/kWh (or PHP/MWh) to supply the next infinitesimal kilowatt-hour of load from the fleet of unconstrained generating units.
>
> When all generators are within their limits, every generator operates at $\text{IC}_i = \lambda$. In a wholesale electricity market without congestion or losses, $\lambda$ equals the **System Marginal Price (SMP)**.
>
> Formula: $\lambda = \left(P_D + \sum \frac{b_i}{2c_i}\right) \Big/ \left(\sum \frac{1}{2c_i}\right)$
>
> Units: $\text{PHP/kWh}$ or $\text{PHP/MWh}$
>
> *(Wood, Wollenberg & Sheble, Ch. 3, pp. 44–48)*

### 2.2 Generator capacity limits and transmission loss penalty factors

Real generators have physical minimum stable loads ($P_{i,\min}$, set by combustion stability or boiler minimum flow) and maximum ratings ($P_{i,\max}$). Applying the **Karush-Kuhn-Tucker (KKT)** optimality conditions gives a simple clamping rule *(WWS Ch. 3, pp. 49–50)*:

- If unconstrained $P_i > P_{i,\max}$, **clamp** $P_i^* = P_{i,\max}$ (at which $\text{IC}_i < \lambda^*$), subtract $P_{i,\max}$ from $P_D$, and re-solve $\lambda^*$ across the remaining free units.
- If unconstrained $P_i < P_{i,\min}$, **clamp** $P_i^* = P_{i,\min}$ (at which $\text{IC}_i > \lambda^*$), subtract $P_{i,\min}$ from $P_D$, and re-solve $\lambda^*$ across the remaining free units.

When generators sit far from the load center so resistive transmission losses $P_{\text{loss}}$ are significant, the power balance becomes $\sum P_i = P_D + P_{\text{loss}}$. The coordination equation introduces a **penalty factor ($L_i$)** for each generator *(WWS Ch. 3, pp. 55–58)*:

$$L_i \frac{dC_i}{dP_i} = \lambda \qquad \text{where} \qquad L_i = \frac{1}{1 - \dfrac{\partial P_{\text{loss}}}{\partial P_i}}$$

A distant generator whose incremental output causes $5\%$ marginal line loss ($\partial P_{\text{loss}} / \partial P_i = 0.05$) has $L_i = 1 / 0.95 = 1.0526$, so it is penalized by $5.26\%$ relative to a local generator right next to the load ($L_i = 1.00$).

> [!tip] Quick fact
> **No-load cost $a_i$ never enters economic dispatch:** Differentiating $C_i(P_i) = a_i + b_i P_i + c_i P_i^2$ eliminates $a_i$. Once a generator is already synchronized online, $a_i$ is a sunk fixed cost per hour. However, $a_i$ **does** matter in **Unit Commitment** when deciding whether to keep the generator running or shut it off *(WWS Ch. 3–4)*.

![[reem-mg-02-economic-dispatch-lambda.webp|540]]
*Figure 2. Incremental fuel cost curves for the three microgrid generators in Worked Example 1, showing how clamping Unit 1 at its 250 kW upper limit shifts the remaining system marginal cost from $\lambda_0 = \text{PHP } 9.44/\text{kWh}$ up to $\lambda^* = \text{PHP } 9.65/\text{kWh}$.*

> [!example] Worked Example 1. Three-Generator Microgrid Economic Dispatch with Capacity Limits
> *(Board-format optimization example aligned to Wood, Wollenberg & Sheble Ch. 3)*
>
> An industrial microgrid operates three dispatchable generators in parallel to serve an islanded load of $P_D = 620\text{ kW}$ (neglecting line losses). Their hourly fuel cost functions in $\text{PHP/h}$ (with $P_i$ in $\text{kW}$) and operating limits are:
> - **Unit 1 (Biogas engine):** $C_1(P_1) = 180 + 5.0 P_1 + 0.008 P_1^2$, with $50 \le P_1 \le 250\text{ kW}$
> - **Unit 2 (Natural gas genset):** $C_2(P_2) = 240 + 6.2 P_2 + 0.006 P_2^2$, with $80 \le P_2 \le 350\text{ kW}$
> - **Unit 3 (Diesel genset):** $C_3(P_3) = 300 + 8.0 P_3 + 0.010 P_3^2$, with $60 \le P_3 \le 300\text{ kW}$
>
> Determine: (a) the unconstrained $\lambda_0$ and generator outputs, identifying any limit violation; (b) the constrained optimal dispatch $(P_1^*, P_2^*, P_3^*)$ and system marginal cost $\lambda^*$; and (c) the total hourly operating cost and hourly savings compared with equal load sharing ($206.67\text{ kW}$ per unit).
>
> **Basis:** All three units are committed online; feeder losses neglected ($L_i = 1.0$).
>
> **Step 1. Solve unconstrained economic dispatch (Part a).**
> Compute $\dfrac{1}{2c_i}$ and $\dfrac{b_i}{2c_i}$ for each unit:
> $$\sum_{i=1}^{3} \frac{1}{2c_i} = \frac{1}{2(0.008)} + \frac{1}{2(0.006)} + \frac{1}{2(0.010)} = 62.500 + 83.333 + 50.000 = 195.833\ \text{kW}^2\cdot\text{h/PHP}$$
> $$\sum_{i=1}^{3} \frac{b_i}{2c_i} = \frac{5.0}{0.016} + \frac{6.2}{0.012} + \frac{8.0}{0.020} = 312.500 + 516.667 + 400.000 = 1229.167\ \text{kW}$$
> $$\lambda_0 = \frac{620 + 1229.167}{195.833} = 9.4426\ \text{PHP/kWh}$$
> Check unconstrained outputs:
> $$P_{1,\text{unc}} = \frac{9.4426 - 5.0}{0.016} = 277.66\text{ kW} > 250\text{ kW} \quad (\text{violates } P_{1,\max})$$
> $$P_{2,\text{unc}} = \frac{9.4426 - 6.2}{0.012} = 270.21\text{ kW} \in [80, 350]\text{ kW}$$
> $$P_{3,\text{unc}} = \frac{9.4426 - 8.0}{0.020} = 72.13\text{ kW} \in [60, 300]\text{ kW}$$
>
> **Step 2. Clamp Unit 1 at $P_{1,\max} = 250\text{ kW}$ and re-solve Units 2 and 3 (Part b).**
> Remaining load for Units 2 and 3:
> $$P_{\text{rem}} = 620 - 250 = 370.0\text{ kW}$$
> Recompute $\lambda^*$ across Units 2 and 3:
> $$\lambda^* = \frac{370.0 + 516.667 + 400.000}{83.333 + 50.000} = \frac{1286.667}{133.333} = 9.6500\ \text{PHP/kWh}$$
> $$P_2^* = \frac{9.6500 - 6.2}{0.012} = 287.50\text{ kW} \in [80, 350]\text{ kW}$$
> $$P_3^* = \frac{9.6500 - 8.0}{0.020} = 82.50\text{ kW} \in [60, 300]\text{ kW}$$
> Verify balance and KKT check: $250.0 + 287.5 + 82.5 = 620.0\text{ kW}$; at $P_1^* = 250\text{ kW}$, $\text{IC}_1 = 5.0 + 0.016(250) = 9.00\text{ PHP/kWh} < \lambda^* = 9.65\text{ PHP/kWh}$ (confirming Unit 1 belongs at its upper limit).
>
> **Step 3. Compute total optimal cost and savings over equal sharing (Part c).**
> $$C_1(250) = 180 + 5.0(250) + 0.008(250)^2 = \text{PHP } 1{,}930.00/\text{h}$$
> $$C_2(287.5) = 240 + 6.2(287.5) + 0.006(287.5)^2 = \text{PHP } 2{,}518.44/\text{h}$$
> $$C_3(82.5) = 300 + 8.0(82.5) + 0.010(82.5)^2 = \text{PHP } 1{,}028.06/\text{h}$$
> $$C_{\text{opt}} = 1930.00 + 2518.44 + 1028.06 = \text{PHP } 5{,}476.50/\text{h}$$
> Under equal load sharing ($P_1 = P_2 = P_3 = 206.67\text{ kW}$):
> $$C_{\text{eq}} = 1555.02 + 1777.60 + 2380.44 = \text{PHP } 5{,}713.07/\text{h}$$
> $$\text{Hourly savings} = 5713.07 - 5476.50 = \text{PHP } 236.57/\text{h} \quad (\text{PHP } 2{,}072{,}324/\text{yr at } 8{,}760\text{ h/yr})$$
>
> > [!success] Answer
> > (a) $\lambda_0 = \text{PHP } 9.44/\text{kWh}$, $P_{1,\text{unc}} = 277.66\text{ kW}$ (violates $250\text{ kW}$ max); (b) $P_1^* = 250.0\text{ kW}$, $P_2^* = 287.5\text{ kW}$, $P_3^* = 82.5\text{ kW}$ at $\lambda^* = \text{PHP } 9.65/\text{kWh}$; (c) $C_{\text{opt}} = \text{PHP } 5{,}476.50/\text{h}$, saving **PHP 236.57/h** over equal load sharing.

### 2.3 From economic dispatch to Unit Commitment (MILP)

Single-period economic dispatch assumes every generator is already synchronized and spinning. Over a 24-hour horizon, deciding **which units to turn on or off in each hour** introduces binary commitment variables $u_{i,t} \in \{0, 1\}$, transforming the problem into a **Mixed-Integer Linear Program (MILP)** called **Unit Commitment (UC)** *(WWS Ch. 4, pp. 131–150)*:

- **Coupled output limits:** $u_{i,t} P_{i,\min} \le P_{i,t} \le u_{i,t} P_{i,\max}$. When $u_{i,t} = 0$, the generator outputs zero and incurs zero no-load cost $a_i u_{i,t}$.
- **Startup and shutdown costs:** Starting a cold engine or steam turbine consumes warming fuel and causes thermal fatigue ($C_{\text{SU},i} y_{i,t}$, where binary $y_{i,t} = 1$ when $u_{i,t} - u_{i,t-1} = 1$).
- **Minimum up-time ($T_{\text{up},i}$) and minimum down-time ($T_{\text{down},i}$):** Prevent rapid on-off cycling that destroys engine bearings and boiler refractories.
- **Ramp-rate limits:** $|P_{i,t} - P_{i,t-1}| \le R_i \Delta t$, restricting how fast a thermal unit can follow sudden evening net-load ramps (the duck curve ramp covered in [[Energy storage & grid integration]], Section 5.1).

---

## 3. Multi-period BESS dispatch under TOU tariffs and peak shaving

Adding a Battery Energy Storage System (BESS) to a grid-connected commercial microgrid couples every hour of the day together: charging $100\text{ kWh}$ at 02:00 changes the battery State of Charge available at 15:00. Unlike a diesel generator whose marginal fuel cost is set by diesel price, a battery's marginal cost is an **intertemporal opportunity cost**: the price of the electricity used to charge it, divided by round-trip efficiency, plus battery cell wear *(Masters Ch. 8; WWS Ch. 7)*.

### 3.1 Intertemporal SoC dynamics and complementarity

Using the AC-side power convention from [[Energy storage & grid integration]] (Section 2.1), let $P_{\text{ch},t} \ge 0$ ($\text{kW}$) be the AC charging power drawn from the microgrid bus during time step $\Delta t$ ($\text{h}$), and let $P_{\text{dis},t} \ge 0$ ($\text{kW}$) be the AC discharging power delivered to the bus. Because charging incurs inverter and cell losses ($\eta_c < 1$) and discharging incurs losses ($\eta_d < 1$, with $\eta_{\text{RTE}} = \eta_c \eta_d$), the discrete-time **State of Charge ($\text{SoC}_t$)** state equation is:

$$\text{SoC}_t = \text{SoC}_{t-1} + \frac{\eta_c P_{\text{ch},t} \Delta t}{E_{\text{nom}}} - \frac{P_{\text{dis},t} \Delta t}{\eta_d E_{\text{nom}}}$$

subject to four mandatory operational constraints:

1. **SoC window bounds:** $\text{SoC}_{\min} \le \text{SoC}_t \le \text{SoC}_{\max}$ (for example, $15\%$ to $95\%$ for LFP cells, giving usable Depth of Discharge $\text{DoD} = \text{SoC}_{\max} - \text{SoC}_{\min} = 80\%$).
2. **PCS power rating and complementarity:** A battery cannot physically charge and discharge in the same interval ($P_{\text{ch},t} \cdot P_{\text{dis},t} = 0$). In a MILP optimizer, this is linearized with a binary mode variable $z_t \in \{0, 1\}$:
   $$0 \le P_{\text{ch},t} \le z_t P_{\text{PCS,max}} \qquad \text{and} \qquad 0 \le P_{\text{dis},t} \le (1 - z_t) P_{\text{PCS,max}}$$
3. **Terminal SoC constraint:** $\text{SoC}_T \ge \text{SoC}_0$. Without this boundary condition, a 24-hour optimizer will always drain the battery empty at midnight to earn free revenue at the expense of the next day.
4. **Power balance at the PCC:** At every interval $t$:
   $$P_{\text{imp},t} - P_{\text{exp},t} + P_{\text{PV},t} + P_{\text{dis},t} - P_{\text{ch},t} = P_{\text{load},t}$$

### 3.2 TOU arbitrage threshold and combined peak-demand shaving

Under a **Time-of-Use (TOU)** electricity tariff (introduced in [[Energy management & auditing]], Section 5.2), buying off-peak energy at $p_{\text{off}}$ ($\text{PHP/kWh}$) and discharging during peak hours at $p_{\text{peak}}$ ($\text{PHP/kWh}$) loses $(1 - \eta_{\text{RTE}})$ of every kilowatt-hour as heat and consumes battery cycle life at a marginal degradation cost $c_{\text{deg}}$ ($\text{PHP/kWh}$ of AC energy discharged). Arbitrage generates positive net margin if and only if:

$$p_{\text{peak}} > \frac{p_{\text{off}}}{\eta_{\text{RTE}}} + c_{\text{deg}}$$

For commercial and industrial facilities in the Philippines, **monthly peak demand charges** ($c_{\text{dem}}$, typically PHP 400 to PHP 650 per $\text{kW}\cdot\text{month}$ on the highest 15-minute average import) often dominate pure TOU energy arbitrage. The combined MILP objective function over a billing horizon minimizes energy imports, peak demand charge, and battery degradation minus export credits:

$$\min \sum_{t=1}^{T} \left( p_{\text{imp},t} P_{\text{imp},t} - p_{\text{exp},t} P_{\text{exp},t} + c_{\text{deg}} P_{\text{dis},t} \right) \Delta t + c_{\text{dem}} P_{\text{peak,grid}}$$

where the continuous variable $P_{\text{peak,grid}}$ tracks the monthly maximum grid import via the linear epigraph constraint $P_{\text{peak,grid}} \ge P_{\text{imp},t}$ for all $t$.

> [!tip] Quick fact
> **Value stacking beats pure arbitrage:** On a typical LFP BESS ($\eta_{\text{RTE}} \approx 88\%$, $c_{\text{deg}} \approx \text{PHP } 1.50/\text{kWh}$), TOU energy arbitrage alone requires a peak-to-off-peak spread wider than roughly $\text{PHP } 2.30/\text{kWh}$ just to break even. Stacking **peak-demand shaving** on the same daily discharge cycle often doubles total monthly bill savings with zero extra battery cycles *(Masters Ch. 8; Turner & Doty Ch. 5)*.

![[reem-mg-03-24h-microgrid-dispatch.webp|540]]
*Figure 3. Computed 24-hour dispatch for Worked Example 2. Top: Baseline facility load (450 kW peak) vs. net grid import after BESS off-peak charging and 4-hour peak shaving (337.2 kW peak). Bottom: Coupled BESS State of Charge trajectory and three-tier TOU tariff.*

> [!example] Worked Example 2. 24-Hour Commercial BESS TOU Arbitrage and Peak Shaving
> *(Board-format microgrid dispatch example aligned to Masters Ch. 8 and [[Energy management & auditing]] Sec. 5.2)*
>
> A commercial building installs a $200\text{ kW} / 600\text{ kWh}$ LFP BESS with one-way charging efficiency $\eta_c = 0.94$, discharging efficiency $\eta_d = 0.94$, operating window $\text{SoC} \in [0.15, 0.95]$, and marginal cell degradation cost $c_{\text{deg}} = \text{PHP } 1.50/\text{kWh}$ (per $\text{kWh}$ AC discharged). The utility bills under a three-tier TOU energy tariff: Off-Peak = $\text{PHP } 6.20/\text{kWh}$ (00:00–08:00, 22:00–24:00), Mid-Peak = $\text{PHP } 9.50/\text{kWh}$, Peak = $\text{PHP } 13.80/\text{kWh}$ (13:00–19:00), plus a monthly peak demand charge of $c_{\text{dem}} = \text{PHP } 480/(\text{kW}\cdot\text{month})$. Baseline facility demand plateaus at $450\text{ kW}$ for 4 peak hours (14:00–18:00) on 26 operating days per month.
>
> Determine: (a) the AC-to-AC round-trip efficiency, usable AC discharge energy per full cycle, and required AC recharge energy; (b) the breakeven peak tariff and net daily arbitrage profit; and (c) the constant 4-hour peak-shaving reduction and total combined monthly bill savings.
>
> **Basis:** One full cycle per operating day (26 days/month); charging occurs over 4 off-peak hours (01:00–05:00) and discharging occurs evenly across the 4 peak plateau hours (14:00–18:00).
>
> **Step 1. Compute round-trip efficiency and cycle AC energies (Part a).**
> $$\eta_{\text{RTE}} = \eta_c \eta_d = (0.94)(0.94) = 0.8836 = 88.36\%$$
> Usable DC energy window inside the battery cells:
> $$E_{\text{usable,DC}} = E_{\text{nom}}(\text{SoC}_{\max} - \text{SoC}_{\min}) = (600\text{ kWh})(0.95 - 0.15) = 480.0\text{ kWh}$$
> AC energy delivered to the building during discharge and AC energy drawn from the grid during recharge:
> $$E_{\text{dis,AC}} = E_{\text{usable,DC}}\,\eta_d = (480.0\text{ kWh})(0.94) = 451.20\text{ kWh/cycle}$$
> $$E_{\text{ch,AC}} = \frac{E_{\text{usable,DC}}}{\eta_c} = \frac{480.0\text{ kWh}}{0.94} = 510.64\text{ kWh/cycle}$$
> (Sanity check: $451.20 / 510.64 = 0.8836 = \eta_{\text{RTE}}$.)
>
> **Step 2. Check arbitrage threshold and daily net arbitrage profit (Part b).**
> $$p_{\text{peak,min}} = \frac{p_{\text{off}}}{\eta_{\text{RTE}}} + c_{\text{deg}} = \frac{\text{PHP } 6.20/\text{kWh}}{0.8836} + \text{PHP } 1.50/\text{kWh} = 7.0167 + 1.50 = \text{PHP } 8.52/\text{kWh}$$
> Since $p_{\text{peak}} = \text{PHP } 13.80/\text{kWh} > \text{PHP } 8.52/\text{kWh}$, arbitrage is profitable with a net margin of $13.80 - 8.52 = \text{PHP } 5.28/\text{kWh}$ AC.
> $$\text{Daily avoided peak cost} = (451.20\text{ kWh})(\text{PHP } 13.80/\text{kWh}) = \text{PHP } 6{,}226.56/\text{day}$$
> $$\text{Daily off-peak charge cost} = (510.64\text{ kWh})(\text{PHP } 6.20/\text{kWh}) = \text{PHP } 3{,}165.96/\text{day}$$
> $$\text{Daily degradation cost} = (451.20\text{ kWh})(\text{PHP } 1.50/\text{kWh}) = \text{PHP } 676.80/\text{day}$$
> $$\text{Daily net arbitrage} = 6226.56 - 3165.96 - 676.80 = \text{PHP } 2{,}383.80/\text{day}$$
> $$\text{Monthly arbitrage (26 days)} = (26)(\text{PHP } 2{,}383.80) = \text{PHP } 61{,}978.87/\text{month}$$
>
> **Step 3. Compute 4-hour peak shaving and combined monthly savings (Part c).**
> Discharging $451.20\text{ kWh}$ evenly across 4 peak hours gives constant AC power:
> $$P_{\text{shave}} = \frac{451.20\text{ kWh}}{4\text{ h}} = 112.80\text{ kW} \le 200\text{ kW (within PCS rating)}$$
> $$P_{\text{peak,after}} = 450.0 - 112.80 = 337.20\text{ kW}$$
> $$\text{Monthly demand savings} = (112.80\text{ kW})(\text{PHP } 480/\text{kW}\cdot\text{mo}) = \text{PHP } 54{,}144.00/\text{month}$$
> $$\text{Total monthly savings} = 61{,}978.87 + 54{,}144.00 = \text{PHP } 116{,}122.87/\text{month} \quad (\text{PHP } 1{,}393{,}474/\text{yr})$$
>
> > [!success] Answer
> > (a) $\eta_{\text{RTE}} = 88.36\%$, $E_{\text{dis,AC}} = 451.20\text{ kWh}$, $E_{\text{ch,AC}} = 510.64\text{ kWh}$; (b) Breakeven peak rate = $\text{PHP } 8.52/\text{kWh}$, net arbitrage = $\text{PHP } 2{,}383.80/\text{day}$ ($\text{PHP } 61{,}979/\text{mo}$); (c) Peak shaved by $112.80\text{ kW}$ (to $337.20\text{ kW}$), adding $\text{PHP } 54{,}144/\text{mo}$ for **PHP 116,123/month** combined savings.

---

## 4. Philippine Net Metering and DER prosumer economics

On the exterior wall of a solar-equipped Philippine home or commercial building, a **bi-directional digital revenue meter** replaces the standard one-way utility meter. Internally, the meter keeps two separate cumulative registers: Register 1 counts kilowatt-hours flowing **from the utility into the building** (import), and Register 2 counts surplus kilowatt-hours flowing **from the solar inverter out to the distribution feeder** (export). A standard grid-tied net-metered inverter has no battery and must execute **anti-islanding protection** (ceasing to energize the utility line within $2.0\text{ s}$ of a utility outage per IEEE 1547-2018 and PDC 2017, covered in [[Energy storage & grid integration]], Section 6.2). Net metering is strictly a **billing arrangement**, not backup power during a brownout *(RA 9513; ERC Res. 15 s. 2025)*.

### 4.1 Philippine distributed generation regulatory ladder

Philippine energy laws divide behind-the-meter and small distributed energy systems into distinct capacity tiers with different interconnection and export rules *(RA 9513; RA 9136; RA 11646; ERC Res. 11 s. 2022; ERC Res. 15 s. 2025)*:

| Program / Rule | Governing Law / ERC Issuance | Capacity Range | Export Rule & Valuation | Key Technical / Regulatory Requirement |
|---|---|---|---|---|
| **Net Metering** | RA 9513 Sec. 10; ERC Res. 09 s. 2013, Res. 06 s. 2019, Res. 15 s. 2025 | **$\le 100\text{ kW}$** (RE systems, with or without BESS) | Surplus exported via bi-directional meter; credited at DU's **blended generation charge**; unused credits bank and roll over | DU technical review, LGU Certificate of Final Electrical Inspection (CFEI), IEEE 1547 anti-islanding |
| **DER Rules** | ERC Resolution No. 11, Series of 2022 | **$> 100\text{ kW}$ to $1\text{ MW}$** ($100\text{ kWp}$–$1\text{ MWp}$ PV) | May export up to **30% of nameplate capacity** to DU; zero-export SGFs have no upper capacity cap | Distribution Impact Study (DIS), Distribution Asset Study (DAS), ERC Certificate of Compliance (COC) |
| **GEOP** | RA 9513 Sec. 9; DOE DC2018-07-0019 | End-user peak demand **$\ge 100\text{ kW}$** | End-user contracts 100% RE supply directly from a licensed RE Supplier | Bypasses captive DU generation charge; DU still collects wheeling/distribution fee |
| **RCOA** | RA 9136 (EPIRA) Sec. 31 | End-user peak demand **$\ge 500\text{ kW}$** | Contestable customer chooses Retail Electricity Supplier (RES) or trades directly in WESM | Mandatory interval revenue metering; open access over NGCP and DU wires |
| **MGSP** | RA 11646 (2022); DOE DC2022-05-0017 | Unserved / underserved off-grid areas | Integrated local generation and distribution tariff set via DOE CSP | ERC Authority to Operate (ATO) and COC; no congressional franchise required |

> [!tip] Quick fact
> **Philippine Net Metering is NOT a 1-to-1 retail swap:** Under ERC Resolution No. 06, Series of 2019 (and retained in ERC Resolution No. 15, Series of 2025), every $\text{kWh}$ you consume directly behind the meter saves the **full retail rate** (generation + transmission + distribution + system loss + universal charges + VAT, roughly $\text{PHP } 11\text{--}13/\text{kWh}$). Every $\text{kWh}$ you export to the DU is credited only at the DU's **blended generation charge** (roughly $\text{PHP } 6\text{--}9/\text{kWh}$, excluding other generation adjustments) *(ERC Res. 06 s. 2019; ERC Res. 15 s. 2025)*.

### 4.2 Prosumer billing equations and self-consumption ratios

Let a prosumer's solar PV array generate $E_{\text{PV}}$ ($\text{kWh/month}$) while the building consumes $E_{\text{load}}$ ($\text{kWh/month}$). Behind the meter, the portion of PV generation consumed instantaneously on site is $E_{\text{self}}$, leaving exported energy $E_{\text{exp}} = E_{\text{PV}} - E_{\text{self}}$ and grid import $E_{\text{imp}} = E_{\text{load}} - E_{\text{self}}$. Two dimensionless ratios govern system economics *(Masters Ch. 8)*:

$$\text{SCR} = \frac{E_{\text{self}}}{E_{\text{PV}}} \qquad \text{and} \qquad \text{SSR} = \frac{E_{\text{self}}}{E_{\text{load}}}$$

- **Self-Consumption Ratio ($\text{SCR}$):** Fraction of solar energy used directly on site (maximizing $\text{SCR}$ maximizes the peso value of each solar $\text{kWh}$).
- **Self-Sufficiency Ratio ($\text{SSR}$):** Fraction of total building load met directly by solar without touching the grid.

With full retail import tariff $p_{\text{retail}}$ ($\text{PHP/kWh}$), utility blended generation export rate $p_{\text{gen}}$ ($\text{PHP/kWh}$), and fixed monthly metering/customer charges $F_{\text{fixed}}$ ($\text{PHP/month}$), the monthly net electricity bill and total monthly peso savings are:

$$\text{Net Bill} = E_{\text{imp}}\,p_{\text{retail}} - E_{\text{exp}}\,p_{\text{gen}} + F_{\text{fixed}}$$

$$\text{Monthly Savings} = E_{\text{self}}\,p_{\text{retail}} + E_{\text{exp}}\,p_{\text{gen}} = E_{\text{PV}}\left[\text{SCR}\cdot p_{\text{retail}} + (1 - \text{SCR})\cdot p_{\text{gen}}\right]$$

Because $p_{\text{retail}} > p_{\text{gen}}$ by $\text{PHP } 4\text{--}6/\text{kWh}$ in the Philippines, **oversizing a rooftop solar array beyond daytime load pushes surplus energy into the lower-valued export tier and lengthens the Simple Payback Period**. Under **ERC Resolution No. 15, Series of 2025**, any unused Net Metering peso credits are banked and rolled over continuously to succeeding billing periods rather than forfeited at year-end *(ERC Res. 15 s. 2025)*.

![[reem-mg-04-net-metering-economics.webp|540]]
*Figure 4. Left: Daily behind-the-meter solar PV and load profile showing self-consumed, exported, and imported energy blocks. Right: Simple Payback Period vs. Self-Consumption Ratio for the 50 kWp commercial system in Worked Example 3 under Philippine blended generation credit vs. a hypothetical 1-to-1 retail credit.*

> [!example] Worked Example 3. Commercial 50 kWp Rooftop Solar PV Under Philippine Net Metering
> *(Board-format prosumer economics example aligned to RA 9513, ERC Res. 15 s. 2025, and [[Energy management & auditing]] Sec. 2.2)*
>
> A commercial building installs a $50\text{ kWp}$ grid-tied solar PV system costing $\text{PHP } 48{,}000/\text{kWp}$ ($\text{CAPEX} = \text{PHP } 2{,}400{,}000$), registered under Philippine Net Metering ($\le 100\text{ kW}$). With $4.2\text{ peak sun hours/day}$ and a performance ratio of $0.80$, monthly PV yield is $E_{\text{PV}} = 50 \times 4.2 \times 30 \times 0.80 = 5{,}040\text{ kWh/month}$. Total building demand is $E_{\text{load}} = 7{,}200\text{ kWh/month}$. Utility rates are $p_{\text{retail}} = \text{PHP } 12.50/\text{kWh}$, blended generation export credit $p_{\text{gen}} = \text{PHP } 6.80/\text{kWh}$, and fixed charges $F_{\text{fixed}} = \text{PHP } 350/\text{month}$.
>
> Compare two operating profiles: **Case A** (daytime office/workshop, $\text{SCR} = 75\%$) and **Case B** (evening-heavy restaurant/residence, $\text{SCR} = 35\%$). For each case, compute: (a) $E_{\text{self}}$, $E_{\text{exp}}$, $E_{\text{imp}}$, and $\text{SSR}$; (b) monthly net bill and monthly savings against the baseline bill; and (c) Simple Payback Period ($\text{SPP}$).
>
> **Basis:** Constant monthly yield and rates; no battery storage; zero-inflation Simple Payback Period.
>
> **Step 1. Compute baseline monthly bill (without solar).**
> $$\text{Baseline Bill} = (7{,}200\text{ kWh})(\text{PHP } 12.50/\text{kWh}) + \text{PHP } 350 = \text{PHP } 90{,}350.00/\text{month}$$
>
> **Step 2. Evaluate Case A (Daytime commercial load, $\text{SCR} = 0.75$).**
> $$E_{\text{self},A} = (5{,}040\text{ kWh})(0.75) = 3{,}780\text{ kWh} \qquad E_{\text{exp},A} = 5{,}040 - 3{,}780 = 1{,}260\text{ kWh}$$
> $$E_{\text{imp},A} = 7{,}200 - 3{,}780 = 3{,}420\text{ kWh} \qquad \text{SSR}_A = \frac{3{,}780}{7{,}200} = 52.50\%$$
> $$\text{Import Charge}_A = (3{,}420)(\text{PHP } 12.50) = \text{PHP } 42{,}750.00 \qquad \text{Export Credit}_A = (1{,}260)(\text{PHP } 6.80) = \text{PHP } 8{,}568.00$$
> $$\text{Net Bill}_A = 42{,}750.00 - 8{,}568.00 + 350.00 = \text{PHP } 34{,}532.00/\text{month}$$
> $$\text{Monthly Savings}_A = 90{,}350.00 - 34{,}532.00 = \text{PHP } 55{,}818.00/\text{month} \quad (\text{PHP } 669{,}816/\text{yr})$$
> $$\text{SPP}_A = \frac{\text{PHP } 2{,}400{,}000}{\text{PHP } 669{,}816/\text{yr}} = 3.58\text{ years}$$
>
> **Step 3. Evaluate Case B (Evening-heavy load, $\text{SCR} = 0.35$).**
> $$E_{\text{self},B} = (5{,}040\text{ kWh})(0.35) = 1{,}764\text{ kWh} \qquad E_{\text{exp},B} = 5{,}040 - 1{,}764 = 3{,}276\text{ kWh}$$
> $$E_{\text{imp},B} = 7{,}200 - 1{,}764 = 5{,}436\text{ kWh} \qquad \text{SSR}_B = \frac{1{,}764}{7{,}200} = 24.50\%$$
> $$\text{Import Charge}_B = (5{,}436)(\text{PHP } 12.50) = \text{PHP } 67{,}950.00 \qquad \text{Export Credit}_B = (3{,}276)(\text{PHP } 6.80) = \text{PHP } 22{,}276.80$$
> $$\text{Net Bill}_B = 67{,}950.00 - 22{,}276.80 + 350.00 = \text{PHP } 46{,}023.20/\text{month}$$
> $$\text{Monthly Savings}_B = 90{,}350.00 - 46{,}023.20 = \text{PHP } 44{,}326.80/\text{month} \quad (\text{PHP } 531{,}922/\text{yr})$$
> $$\text{SPP}_B = \frac{\text{PHP } 2{,}400{,}000}{\text{PHP } 531{,}921.60/\text{yr}} = 4.51\text{ years}$$
>
> > [!success] Answer
> > **Case A (75% SCR):** $\text{SSR} = 52.5\%$, Net Bill = $\text{PHP } 34{,}532/\text{mo}$, Savings = $\text{PHP } 55{,}818/\text{mo}$, $\text{SPP} = \mathbf{3.58\text{ yr}}$. **Case B (35% SCR):** $\text{SSR} = 24.5\%$, Net Bill = $\text{PHP } 46{,}023/\text{mo}$, Savings = $\text{PHP } 44{,}327/\text{mo}$, $\text{SPP} = \mathbf{4.51\text{ yr}}$ (nearly a full year slower due to the $\text{PHP } 5.70/\text{kWh}$ retail-to-export spread).

---

## 5. Philippine WESM dispatch and Locational Marginal Pricing (LMP)

Above individual microgrids and distribution feeders sits the bulk transmission grid spanning Luzon, Visayas, and Mindanao (interconnected by $230\text{ kV}$–$500\text{ kV}$ AC lines and submarine HVDC links). Every **five minutes**, hundreds of power plants must match aggregate national demand to the megawatt while respecting every transmission line's thermal limit. In the Philippines, that coordination is governed by the **Wholesale Electricity Spot Market (WESM)**, established under **Republic Act No. 9136 (EPIRA of 2001)** and operated by the **Independent Electricity Market Operator of the Philippines (IEMOP)** in tandem with the **National Grid Corporation of the Philippines (NGCP)** as System Operator *(RA 9136; IEMOP WESM Briefer)*.

### 5.1 Gross pool design and 5-minute EWDO dispatch

The Philippine WESM is a **mandatory gross pool market**: virtually all grid-connected generation (even energy covered by bilateral Power Supply Agreements, or PSAs) is centrally scheduled through IEMOP's **Market Dispatch Optimization Model (MDOM)** *(IEMOP WESM Rules & PDM Manual)*:

- **Enhanced WESM Design and Operations (EWDO):** Launched commercially in June 2021 in Luzon and Visayas (and extended to Mindanao in January 2023), EWDO shortened the dispatch and settlement interval from 1 hour down to **5 minutes** (288 trading intervals per day).
- **Ex-ante settlement:** Because actual output deviations inside a 5-minute window are small, EWDO eliminated the legacy two-pass ex-ante/ex-post pricing structure. MDOM computes settlement-ready dispatch targets and nodal prices directly before each 5-minute interval.
- **Merit-order stack:** Generators submit step-wise price-quantity offers (up to 10 price-quantity pairs per unit). MDOM sorts offers from lowest to highest marginal cost:
  1. **Must-dispatch and Priority-dispatch units** (solar PV, wind, run-of-river hydro, and biomass) are scheduled first at zero or very low offer prices.
  2. **Baseload plants** (geothermal and pulverized-coal steam turbines) fill the steady lower band.
  3. **Mid-merit plants** (combined-cycle natural gas turbines, CCGT) follow daytime load swings.
  4. **Peaking plants** (diesel engines, bunker-fired units, and open-cycle gas turbines, OCGT) run during afternoon and evening peaks or forced outages of baseload units and set the highest marginal clearing prices.

In an unconstrained lossless network, all dispatched generators receive the uniform **System Marginal Price (SMP)** set by the last (most expensive) megawatt needed to clear demand. Every cheaper generator earns an **inframarginal rent** equal to $(\text{SMP} - \text{MC}_i) \cdot P_i$, which pays for its fixed capital cost *(KS Ch. 3, pp. 47–55)*.

### 5.2 Locational Marginal Pricing (LMP) and transmission congestion

Electricity cannot be routed arbitrarily like postal packages; it follows Kirchhoff's laws across transmission lines with finite thermal ratings (MVA limits). When a transmission corridor reaches its thermal ceiling, MDOM cannot ship another megawatt from a cheap coal or geothermal hub to a distant load center. It must back down the cheap generator and ramp up a more expensive generator located inside the load pocket. That out-of-merit redispatch creates **nodal price separation**, captured by **Locational Marginal Pricing (LMP)** *(IEMOP PDM Manual; KS Ch. 6; WWS Ch. 8)*:

$$\text{LMP}_i = \text{SMP} + \text{MLC}_i + \text{MCC}_i$$

> [!info] Locational Marginal Price (LMP)
> The **Locational Marginal Price ($\text{LMP}_i$)** at grid node $i$ is the marginal cost (in $\text{PHP/MWh}$) of serving the next $1\text{ MWh}$ of electrical load at that specific node while obeying all transmission thermal limits and physical loss equations.
>
> It decomposes into three additive components:
> - **System Marginal Price ($\text{SMP}$):** Uniform energy cost at the market reference bus.
> - **Marginal Loss Cost ($\text{MLC}_i$):** Extra generation cost caused by incremental $I^2R$ transmission losses delivering $1\text{ MW}$ to node $i$.
> - **Marginal Congestion Cost ($\text{MCC}_i$):** Extra redispatch cost caused by binding transmission line limits between the reference bus and node $i$ ($\text{MCC}_i = 0$ when no line is congested).
>
> Formula: $\text{LMP}_i = \text{SMP} + \text{MLC}_i + \text{MCC}_i$
>
> Units: $\text{PHP/MWh}$
>
> *(IEMOP WESM PDM Manual; Kirschen & Strbac, Ch. 6)*

When a line carrying flow $F_{AB}$ hits its thermal limit $F_{\max}$, load at Bus B pays $\text{LMP}_B$ while the generator at Bus A receives only $\text{LMP}_A$. Total customer payments therefore exceed total generator revenues by the **Congestion Rent** (also called **Merchandising Surplus**):

$$\text{Congestion Rent} = \sum_{\text{loads}} L_i\,\text{LMP}_i - \sum_{\text{gens}} P_j\,\text{LMP}_j = F_{\max}\,(\text{LMP}_B - \text{LMP}_A)$$

> [!tip] Quick fact
> **Why VRE lowers midday WESM prices:** Because solar and wind have zero fuel cost and **Must-Dispatch** status, high midday solar output shifts the entire thermal merit-order stack to the right, pushing expensive oil and gas peakers off the margin and depressing midday SMP. At sunset, the reverse occurs rapidly. That evening drop creates steep price spikes *(IEMOP WESM Rules; KS Ch. 3)*.

![[reem-mg-05-wesm-merit-order-and-lmp.webp|540]]
*Figure 5. Left: Illustrative Philippine WESM merit-order supply stack showing how evening demand growth moves the marginal clearing unit from mid-merit CCGT (PHP 7,200/MWh) to peaking OCGT/diesel (PHP 14,500/MWh). Right: Two-bus congested transmission network and nodal LMP separation from Worked Example 4.*

> [!example] Worked Example 4. Two-Bus Congested Transmission Network and Nodal LMP
> *(Board-format wholesale market example aligned to Kirschen & Strbac Ch. 6 and IEMOP PDM Manual)*
>
> Two grid buses are linked by a single lossless transmission line rated at $F_{\max} = 150\text{ MW}$:
> - **Bus A (Generation hub):** Generator 1 (coal/geothermal, $P_{1,\max} = 350\text{ MW}$, constant marginal offer $c_1 = \text{PHP } 4{,}200/\text{MWh}$) and local load $L_A = 100\text{ MW}$.
> - **Bus B (Load center):** Generator 2 (peaking gas/oil unit, $P_{2,\max} = 200\text{ MW}$, constant marginal offer $c_2 = \text{PHP } 9{,}800/\text{MWh}$) and local load $L_B = 220\text{ MW}$.
>
> Determine: (a) the unconstrained dispatch, line flow, SMP, and generation cost; (b) the security-constrained optimal dispatch and nodal prices $\text{LMP}_A$, $\text{LMP}_B$, and $\text{MCC}_B$ (using Bus A as reference); and (c) total load payments, total generator revenues, and the hourly Congestion Rent.
>
> **Basis:** Lossless DC power flow ($\text{MLC}_i = 0$); marginal offers equal true marginal costs; 1-hour steady interval.
>
> **Step 1. Solve unconstrained dispatch (Part a).**
> Total system load is $L_A + L_B = 100 + 220 = 320\text{ MW}$. Since $c_1 < c_2$ and $P_{1,\max} = 350\text{ MW} > 320\text{ MW}$, Generator 1 serves the entire system:
> $$P_{1,\text{unc}} = 320\text{ MW} \qquad P_{2,\text{unc}} = 0\text{ MW} \qquad \text{SMP}_{\text{unc}} = \text{PHP } 4{,}200/\text{MWh}$$
> $$F_{A \to B,\text{unc}} = P_{1,\text{unc}} - L_A = 320 - 100 = 220\text{ MW} > 150\text{ MW} \quad (\text{thermal overload!})$$
> $$C_{\text{unc}} = (320\text{ MWh})(\text{PHP } 4{,}200/\text{MWh}) = \text{PHP } 1{,}344{,}000/\text{h}$$
>
> **Step 2. Enforce line limit $F_{A \to B} = 150\text{ MW}$ and compute nodal LMPs (Part b).**
> Generator 1 can supply only local load $L_A$ plus the maximum line export:
> $$P_1^* = L_A + F_{\max} = 100 + 150 = 250\text{ MW}$$
> Generator 2 must make up the remaining Bus B deficit:
> $$P_2^* = L_B - F_{\max} = 220 - 150 = 70\text{ MW}$$
> Now test the cost of adding $1\text{ MW}$ of load at each bus:
> - At **Bus A**, Generator 1 has $100\text{ MW}$ of unused headroom, so $+1\text{ MW}$ costs $\text{LMP}_A = \text{PHP } 4{,}200/\text{MWh}$.
> - At **Bus B**, the line is full, so $+1\text{ MW}$ must come from Generator 2. Therefore $\text{LMP}_B = \text{PHP } 9{,}800/\text{MWh}$.
> With Bus A as reference ($\text{SMP} = \text{PHP } 4{,}200/\text{MWh}$ and $\text{MLC} = 0$):
> $$\text{MCC}_B = \text{LMP}_B - \text{LMP}_A = 9{,}800 - 4{,}200 = \text{PHP } 5{,}600/\text{MWh}$$
> $$C_{\text{con}} = (250)(\text{PHP } 4{,}200) + (70)(\text{PHP } 9{,}800) = 1{,}050{,}000 + 686{,}000 = \text{PHP } 1{,}736{,}000/\text{h}$$
> (Congestion adds $\text{PHP } 392{,}000/\text{h}$ in out-of-merit redispatch fuel cost.)
>
> **Step 3. Compute settlements and Congestion Rent (Part c).**
> $$\text{Load Payments} = (100\text{ MWh})(\text{PHP } 4{,}200) + (220\text{ MWh})(\text{PHP } 9{,}800) = 420{,}000 + 2{,}156{,}000 = \text{PHP } 2{,}576{,}000/\text{h}$$
> $$\text{Generator Revenues} = (250\text{ MWh})(\text{PHP } 4{,}200) + (70\text{ MWh})(\text{PHP } 9{,}800) = 1{,}050{,}000 + 686{,}000 = \text{PHP } 1{,}736{,}000/\text{h}$$
> $$\text{Congestion Rent} = 2{,}576{,}000 - 1{,}736{,}000 = \text{PHP } 840{,}000/\text{h}$$
> Check via line flow formula: $(150\text{ MWh})(\text{PHP } 9{,}800 - \text{PHP } 4{,}200) = (150)(5{,}600) = \text{PHP } 840{,}000/\text{h}$.
>
> > [!success] Answer
> > (a) Unconstrained $P_1 = 320\text{ MW}$, $F = 220\text{ MW}$ (overloaded), $\text{SMP} = \text{PHP } 4{,}200/\text{MWh}$; (b) Constrained $P_1^* = 250\text{ MW}$, $P_2^* = 70\text{ MW}$, $\text{LMP}_A = \text{PHP } 4{,}200/\text{MWh}$, $\text{LMP}_B = \text{PHP } 9{,}800/\text{MWh}$, $\text{MCC}_B = \text{PHP } 5{,}600/\text{MWh}$; (c) Load payment = $\text{PHP } 2{,}576{,}000/\text{h}$, Gen revenue = $\text{PHP } 1{,}736{,}000/\text{h}$, **Congestion Rent = PHP 840,000/h**.

---

## 6. WESM bilateral settlement, price caps and Reserve Market co-optimization

Even when a Philippine distribution utility signs a long-term Power Supply Agreement (PSA) with a generation company at a fixed contract price, the physical electricity still flows through the shared transmission grid and settles through IEMOP's gross-pool ledger. Understanding how **Bilateral Contract Quantities (BCQ)** interact with nodal prices explains why a utility with a fixed-price contract can still face WESM charges during transmission congestion *(IEMOP WESM Billing & Settlement Manual)*.

### 6.1 WESM Energy Trading Amount (ETA) and Bilateral Line Rental (LLCC)

Under EWDO, IEMOP calculates each trading participant's **Energy Trading Amount ($\text{ETA}$, in PHP)** for every 5-minute interval as Gross Trading Amount minus Bilateral Amount *(IEMOP WESM Briefer & PDM Manual)*:

$$\text{ETA} = (\text{GESQ} \times \text{FEDP}) - (\text{BCQ} \times \text{FEDP}_S)$$

where:
- **$\text{GESQ}$ (Gross Energy Settlement Quantity, $\text{MWh}$):** Metered energy adjusted for site-specific losses. Sign convention: **positive ($+$)** for generator injections, **negative ($-$)** for customer withdrawals.
- **$\text{FEDP}$ (Final Energy Dispatch Price, $\text{PHP/MWh}$):** Nodal LMP at the participant's own bus after applying any price mitigation rules.
- **$\text{BCQ}$ (Bilateral Contract Quantity, $\text{MWh}$):** Energy declared and confirmed between seller and buyer for that interval ($+$ for seller, $-$ for buyer).
- **$\text{FEDP}_S$ ($\text{PHP/MWh}$):** FEDP at the designated bilateral reference node (typically the generator's plant-gate node).

Adding and subtracting $\text{BCQ} \times \text{FEDP}$ reveals the two physical terms hidden inside $\text{ETA}$:

$$\text{ETA} = \underbrace{(\text{GESQ} - \text{BCQ}) \times \text{FEDP}}_{\text{Spot Quantity (SQ) Settlement}} + \underbrace{\text{BCQ} \times (\text{FEDP} - \text{FEDP}_S)}_{\text{Bilateral Line Rental (LLCC)}}$$

Even if a customer's metered load matches its bilateral contract exactly ($\text{GESQ} = \text{BCQ}$, so spot quantity $\text{SQ} = 0$), the customer still pays **Bilateral Line Loss and Congestion Cost ($\text{LLCC}$, called Line Rental)** whenever its load node price $\text{FEDP}$ exceeds the generator's node price $\text{FEDP}_S$ due to transmission losses or congestion *(IEMOP Billing & Settlement Manual)*.

### 6.2 WESM price caps and administered pricing

Because electricity demand is nearly inelastic in the short run, tight supply margins during El Nino droughts or simultaneous plant forced outages can push spot offers to extreme levels. The ERC and IEMOP enforce three layers of price mitigation *(ERC Orders; IEMOP PDM Manual)*:

| Mechanism | Threshold / Value | Trigger Condition and Rule |
|---|---|---|
| **Offer Price Cap** | **PHP 32,000/MWh** ($\text{PHP } 32.00/\text{kWh}$) | Hard upper ceiling on any generator energy offer submitted into WESM |
| **Offer Price Floor** | **$-$PHP 10,000/MWh** ($-\text{PHP } 10.00/\text{kWh}$) | Lower floor allowing inflexible baseload or must-run units to bid negative prices to avoid shutdown |
| **Secondary Price Cap (SPC)** | **PHP 6,245/MWh** ($\text{PHP } 6.245/\text{kWh}$) | Automatically caps nodal prices when the **72-hour (3-day) rolling average** spot price breaches **PHP 9,000/MWh**; remains active until the rolling average drops back below PHP 9,000/MWh |
| **Administered Price (AP)** | Weighted average of 4 previous similar days and intervals | Applied during **Market Suspension or Market Intervention** (such as grid blackout or MMS failure). If both SPC and AP apply in the same interval, the **lower** of the two prices governs *(WESM PDM Manual Sec. 4.12.5)* |

> [!tip] Quick fact
> **SPC vs. Administered Price tie-breaker:** Under Section 4.12.5 of the WESM Price Determination Methodology Manual, whenever a 5-minute interval is subject to **both** Market Suspension (Administered Price) and the Secondary Price Cap ($\text{PHP } 6{,}245/\text{MWh}$), IEMOP settles the interval at the **lower of the two prices** *(ERC Order 2024-017-MC; WESM PDM Manual)*.

### 6.3 Co-optimized Reserve Market and opportunity-cost pricing

On **January 26, 2024**, the Philippines integrated the **Reserve Market** directly into WESM, converting WESM into a **co-optimized energy and ancillary services market** *(IEMOP 2024–2025 Market Reports)*. Instead of NGCP procuring all Regulating, Contingency, and Dispatchable Reserves solely through bilateral contracts (covered in [[Energy storage & grid integration]], Section 5.3), MDOM now solves energy output $P_i$ and reserve allocation $R_i$ simultaneously every 5 minutes subject to the shared generator headroom constraint:

$$P_i + R_i \le P_{i,\max}$$

Because every megawatt of capacity reserved for spinning contingency cannot simultaneously sell energy into the spot market, backing down a generator whose marginal energy cost $c_i$ is below the energy LMP incurs an **opportunity cost**:

$$\text{Opportunity Cost}_i = \max\left(0,\; \text{LMP}_{\text{energy}} - c_i\right)$$

Even if a fast-ramping gas turbine submits a reserve offer of $\text{PHP } 0/\text{MW}\cdot\text{h}$, the co-optimized **Reserve Marginal Price (RMP)** automatically rises to cover that generator's lost energy margin ($\text{LMP}_{\text{energy}} - c_i$), keeping the generator financially indifferent between selling energy and holding spinning reserve for grid security *(KS Ch. 4; IEMOP Reserve Market Rules)*.

![[reem-mg-06-wesm-settlement-and-spc.webp|540]]
*Figure 6. Left: Simulated 96-hour WESM price trace illustrating the 72-hour rolling average crossing PHP 9,000/MWh and imposing the PHP 6,245/MWh Secondary Price Cap. Right: Distribution utility WESM settlement decomposition showing Gross Withdrawal minus Bilateral Offset equaling Spot Purchase plus Bilateral Line Rental (Worked Example 5).*

> [!example] Worked Example 5. WESM BCQ Settlement, Line Rental (LLCC), and Reserve Opportunity Cost
> *(Board-format WESM settlement example aligned to IEMOP WESM PDM Manual and Reserve Market Rules)*
>
> During a 1-hour steady operating period in WESM:
> - **Generator G** at Node A ($\text{FEDP}_A = \text{PHP } 5{,}200/\text{MWh}$) injects $\text{GESQ}_G = +120\text{ MWh}$.
> - **Distribution Utility (DU)** at Node B ($\text{FEDP}_B = \text{PHP } 5{,}650/\text{MWh}$) withdraws $\text{GESQ}_{\text{DU}} = -105\text{ MWh}$.
> - Both parties declare a confirmed **Bilateral Contract Quantity** of $90\text{ MWh}$ referenced at the generator's plant-gate node ($\text{FEDP}_S = \text{FEDP}_A = \text{PHP } 5{,}200/\text{MWh}$), so $\text{BCQ}_G = +90\text{ MWh}$ and $\text{BCQ}_{\text{DU}} = -90\text{ MWh}$.
>
> Determine: (a) Generator G's WESM Energy Trading Amount ($\text{ETA}_G$); (b) the DU's WESM Energy Trading Amount ($\text{ETA}_{\text{DU}}$), verifying its exact split into Spot Quantity purchase and Bilateral Line Rental ($\text{LLCC}$); and (c) the minimum Reserve Marginal Price and hourly reserve payment for a separate $100\text{ MW}$ gas unit (marginal energy cost $\text{PHP } 5{,}000/\text{MWh}$, zero reserve offer) that MDOM backs down by $20\text{ MW}$ to hold Contingency Reserve when nodal energy $\text{LMP} = \text{PHP } 6{,}400/\text{MWh}$.
>
> **Basis:** EWDO sign convention ($+$ = injection/receivable from WESM; $-$ = withdrawal/payable to WESM); PSA contract price is settled privately outside IEMOP.
>
> **Step 1. Compute Generator G's WESM Energy Trading Amount (Part a).**
> $$\text{ETA}_G = (\text{GESQ}_G \times \text{FEDP}_A) - (\text{BCQ}_G \times \text{FEDP}_S)$$
> $$\text{ETA}_G = (+120\text{ MWh})(\text{PHP } 5{,}200/\text{MWh}) - (+90\text{ MWh})(\text{PHP } 5{,}200/\text{MWh})$$
> $$\text{ETA}_G = 624{,}000 - 468{,}000 = +\text{PHP } 156{,}000 \quad (\text{receivable from WESM for } 30\text{ MWh excess spot sale})$$
>
> **Step 2. Compute DU's WESM Energy Trading Amount and decompose Line Rental (Part b).**
> $$\text{ETA}_{\text{DU}} = (\text{GESQ}_{\text{DU}} \times \text{FEDP}_B) - (\text{BCQ}_{\text{DU}} \times \text{FEDP}_S)$$
> $$\text{ETA}_{\text{DU}} = (-105\text{ MWh})(\text{PHP } 5{,}650/\text{MWh}) - (-90\text{ MWh})(\text{PHP } 5{,}200/\text{MWh})$$
> $$\text{ETA}_{\text{DU}} = -593{,}250 - (-468{,}000) = -\text{PHP } 125{,}250 \quad (\text{payable to WESM})$$
> Verify via Spot Quantity + Bilateral Line Rental ($\text{LLCC}$):
> $$\text{SQ}_{\text{DU}} = \text{GESQ}_{\text{DU}} - \text{BCQ}_{\text{DU}} = -105 - (-90) = -15\text{ MWh}$$
> $$\text{Spot Purchase} = (-15\text{ MWh})(\text{PHP } 5{,}650/\text{MWh}) = -\text{PHP } 84{,}750$$
> $$\text{LLCC}_{\text{DU}} = \text{BCQ}_{\text{DU}}(\text{FEDP}_B - \text{FEDP}_S) = (-90\text{ MWh})(\text{PHP } 5{,}650 - \text{PHP } 5{,}200) = -\text{PHP } 40{,}500$$
> $$\text{Check: } -84{,}750 + (-40{,}500) = -\text{PHP } 125{,}250 = \text{ETA}_{\text{DU}}$$
>
> **Step 3. Compute Reserve Market opportunity cost and payment (Part c).**
> $$\text{RMP}_{\min} = \text{LMP}_{\text{energy}} - c_{\text{gas}} = \text{PHP } 6{,}400/\text{MWh} - \text{PHP } 5{,}000/\text{MWh} = \text{PHP } 1{,}400/(\text{MW}\cdot\text{h})$$
> $$\text{Hourly Reserve Payment} = (20\text{ MW})(\text{PHP } 1{,}400/\text{MW}\cdot\text{h}) = \text{PHP } 28{,}000/\text{h}$$
>
> > [!success] Answer
> > (a) $\text{ETA}_G = +\mathbf{\text{PHP } 156{,}000}$ (receivable from WESM); (b) $\text{ETA}_{\text{DU}} = -\mathbf{\text{PHP } 125{,}250}$ (payable to WESM), split into $\text{PHP } 84{,}750$ for $15\text{ MWh}$ spot purchase plus $\text{PHP } 40{,}500$ in Bilateral Line Rental ($\text{LLCC}$); (c) Minimum Reserve Marginal Price = $\mathbf{\text{PHP } 1{,}400/\text{MW}\cdot\text{h}}$ and pays $\text{PHP } 28{,}000/\text{h}$ for $20\text{ MW}$ held.

---

## 7. Self-checks

> [!question]- 1. Why does the no-load fixed cost coefficient $a_i$ disappear from single-period economic dispatch, yet remain critical in 24-hour Unit Commitment?
> > [!success]- Answer
> > In single-period economic dispatch, all units are assumed already online, so $a_i$ is constant and drops out when taking $dC_i/dP_i = b_i + 2c_i P_i$. In 24-hour Unit Commitment, each unit has a binary on/off variable $u_{i,t} \in \{0,1\}$, so shutting an inefficient unit off saves $a_i$ every hour it stays offline.

> [!question]- 2. A commercial BESS has $\eta_{\text{RTE}} = 85\%$ and degradation cost $c_{\text{deg}} = \text{PHP } 1.60/\text{kWh}$ AC. Off-peak electricity costs $\text{PHP } 6.80/\text{kWh}$ and peak electricity costs $\text{PHP } 9.20/\text{kWh}$. Should the EMS cycle the battery purely for TOU energy arbitrage?
> > [!success]- Answer
> > No. The breakeven peak tariff is $p_{\text{peak,min}} = 6.80 / 0.85 + 1.60 = 8.00 + 1.60 = \text{PHP } 9.60/\text{kWh}$. Since the actual peak rate ($\text{PHP } 9.20/\text{kWh}$) is below $\text{PHP } 9.60/\text{kWh}$, pure arbitrage loses $\text{PHP } 0.40/\text{kWh}$ discharged. Cycling is only justified if it shaves a monthly peak demand charge.

> [!question]- 3. Why does a $120\text{ kWp}$ rooftop solar installation on a factory NOT qualify for Philippine Net Metering, and which ERC framework governs it instead?
> > [!success]- Answer
> > Section 4(j) and Section 10 of RA 9513 cap Philippine Net Metering strictly at $100\text{ kW}$. A $120\text{ kWp}$ on-grid renewable system falls under the **ERC Distributed Energy Resources (DER) Rules (ERC Resolution No. 11, Series of 2022)** covering $>100\text{ kW}$ up to $1\text{ MW}$, which allows energy export up to $30\%$ of nameplate capacity after a DIS/DAS and ERC COC.

> [!question]- 4. A hospital installs a $40\text{ kWp}$ grid-tied solar PV system under Net Metering (with no battery). When a typhoon knocks out the distribution utility feeder, why does the hospital lose solar power even at noon under clear skies?
> > [!success]- Answer
> > Grid-tied Net Metering inverters must comply with **IEEE 1547-2018 anti-islanding protection** and cease energizing within $2.0\text{ s}$ of a utility outage to protect lineworkers from back-fed live wires. Keeping power on during a blackout requires a **hybrid microgrid** with a PCC transfer switch and a Grid-Forming BESS or standby genset.

> [!question]- 5. In a two-bus lossless WESM network where the line from Bus A to Bus B is congested at $100\text{ MW}$, $\text{LMP}_A = \text{PHP } 4{,}500/\text{MWh}$ and $\text{LMP}_B = \text{PHP } 8{,}500/\text{MWh}$. What happens to Congestion Rent if NGCP upgrades the line rating from $100\text{ MW}$ to $250\text{ MW}$ so congestion disappears completely?
> > [!success]- Answer
> > Once the line is no longer congested, cheap generation at Bus A serves Bus B without restriction, so $\text{LMP}_B$ drops to equal $\text{LMP}_A$ ($\text{MCC}_B = 0$), and Congestion Rent drops from $(100)(4{,}000) = \text{PHP } 400{,}000/\text{h}$ down to **zero**.

> [!question]- 6. A distribution utility contracts $100\%$ of its hourly load ($80\text{ MWh}$) under a fixed-price bilateral PSA referenced at the generator's node ($\text{FEDP}_S = \text{PHP } 4{,}800/\text{MWh}$), while its own load node settles at $\text{FEDP}_B = \text{PHP } 5{,}300/\text{MWh}$. Is the DU's WESM Energy Trading Amount zero?
> > [!success]- Answer
> > No. Although Spot Quantity is zero ($\text{SQ} = -80 - (-80) = 0$), the DU still owes **Bilateral Line Rental (LLCC)** equal to $\text{BCQ}_{\text{DU}}(\text{FEDP}_B - \text{FEDP}_S) = (-80)(5{,}300 - 4{,}800) = -\text{PHP } 40{,}000$ to WESM for transmission losses and congestion between the two nodes.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Economic Dispatch with Generator Capacity Limits
- **Spot it:** Quadratic cost equations $C_i(P_i) = a_i + b_i P_i + c_i P_i^2$, total load $P_D$, and min/max limits $[P_{i,\min}, P_{i,\max}]$.
- **3-Minute Steps:**
  1. Compute $1/(2c_i)$ and $b_i/(2c_i)$ for every unit; solve unconstrained $\lambda_0 = (P_D + \sum b_i/2c_i) / \sum (1/2c_i)$.
  2. Calculate $P_i = (\lambda_0 - b_i)/(2c_i)$ and check against $[P_{i,\min}, P_{i,\max}]$.
  3. Clamp any violating unit at its violated bound, subtract its clamped output from $P_D$, and recompute $\lambda^*$ for the remaining free units.
- **Traps & conventions:** Never include $a_i$ in $\lambda$; always include $a_i$ when computing total hourly cost $C_{\text{total}}$. Verify $P_i$ units ($\text{kW}$ vs. $\text{MW}$) match $b_i$ and $c_i$.
- **Sanity check:** A unit clamped at $P_{\max}$ must have $\text{IC}_i(P_{\max}) < \lambda^*$; a unit clamped at $P_{\min}$ must have $\text{IC}_i(P_{\min}) > \lambda^*$.

### Pattern 2: BESS TOU Arbitrage and Peak-Demand Shaving
- **Spot it:** BESS rating ($\text{kW}/\text{kWh}$), $\eta_c$, $\eta_d$, $\text{SoC}$ bounds, TOU off-peak/peak rates, degradation cost $c_{\text{deg}}$, and monthly demand charge ($\text{PHP/kW}\cdot\text{mo}$).
- **3-Minute Steps:**
  1. Compute $\eta_{\text{RTE}} = \eta_c \eta_d$, usable DC energy $E_{\text{nom}}(\text{SoC}_{\max} - \text{SoC}_{\min})$, AC output $E_{\text{dis,AC}} = E_{\text{usable,DC}}\eta_d$, and AC charge input $E_{\text{ch,AC}} = E_{\text{usable,DC}}/\eta_c$.
  2. Test arbitrage threshold $p_{\text{peak}} > p_{\text{off}}/\eta_{\text{RTE}} + c_{\text{deg}}$, then multiply net margin by $E_{\text{dis,AC}}$ and operating days/month.
  3. Compute peak shave $P_{\text{shave}} = \min(P_{\text{PCS,max}}, E_{\text{dis,AC}} / t_{\text{peak}})$ and add $P_{\text{shave}} \cdot c_{\text{dem}}$.
- **Traps & conventions:** Do not multiply $E_{\text{nom}}$ by $\text{DoD}$ and forget $\eta_d$ when computing delivered AC $\text{kWh}$ or forget $\eta_c$ on grid recharge $\text{kWh}$.
- **Sanity check:** Always verify $E_{\text{dis,AC}} / E_{\text{ch,AC}} = \eta_{\text{RTE}}$ and $P_{\text{shave}} \le P_{\text{PCS,max}}$.

### Pattern 3: Philippine Net Metering Bill and Payback
- **Spot it:** Rooftop PV $\le 100\text{ kW}$, monthly $E_{\text{PV}}$, $E_{\text{load}}$, Self-Consumption Ratio ($\text{SCR}$), $p_{\text{retail}}$, and blended generation export rate $p_{\text{gen}}$.
- **3-Minute Steps:**
  1. Split $E_{\text{self}} = \text{SCR} \cdot E_{\text{PV}}$, $E_{\text{exp}} = (1 - \text{SCR}) E_{\text{PV}}$, and $E_{\text{imp}} = E_{\text{load}} - E_{\text{self}}$.
  2. Compute $\text{Net Bill} = E_{\text{imp}} p_{\text{retail}} - E_{\text{exp}} p_{\text{gen}} + F_{\text{fixed}}$ and $\text{Savings} = E_{\text{self}} p_{\text{retail}} + E_{\text{exp}} p_{\text{gen}}$.
  3. Compute $\text{SPP} = \text{CAPEX} / (12 \times \text{Monthly Savings})$.
- **Traps & conventions:** Never credit exported $\text{kWh}$ at the full retail rate in the Philippines; always use blended generation charge $p_{\text{gen}}$.
- **Sanity check:** $\text{Baseline Bill} - \text{Net Bill}$ must equal $E_{\text{self}} p_{\text{retail}} + E_{\text{exp}} p_{\text{gen}}$ to the exact centavo.

### Pattern 4: Two-Bus Constrained LMP and Congestion Rent
- **Spot it:** Two buses with distinct generator offers $c_1 < c_2$, loads $L_A, L_B$, and a line thermal limit $F_{\max}$.
- **3-Minute Steps:**
  1. Test unconstrained flow $F_{\text{unc}} = P_{1,\text{unc}} - L_A$ against $F_{\max}$.
  2. If $F_{\text{unc}} > F_{\max}$, fix $F = F_{\max}$, set $P_1^* = L_A + F_{\max}$ and $P_2^* = L_B - F_{\max}$.
  3. Read $\text{LMP}_A = c_1$, $\text{LMP}_B = c_2$, $\text{MCC}_B = c_2 - c_1$, and $\text{Congestion Rent} = F_{\max}(\text{LMP}_B - \text{LMP}_A)$.
- **Traps & conventions:** Do not confuse **redispatch cost** $(c_2 - c_1) P_2^*$ with **Congestion Rent** $(c_2 - c_1) F_{\max}$; they are different numbers!
- **Sanity check:** Total Load Payment minus Total Generator Revenue must equal $F_{\max}(\text{LMP}_B - \text{LMP}_A)$.

### Pattern 5: WESM BCQ Settlement and Line Rental (LLCC)
- **Spot it:** Metered $\text{GESQ}$, declared $\text{BCQ}$, participant nodal $\text{FEDP}$, and reference node $\text{FEDP}_S$.
- **3-Minute Steps:**
  1. Assign signs carefully: $+$ for generator injection, $-$ for customer withdrawal.
  2. Compute $\text{ETA} = (\text{GESQ} \times \text{FEDP}) - (\text{BCQ} \times \text{FEDP}_S)$.
  3. Cross-check by splitting into $\text{SQ} \cdot \text{FEDP} + \text{BCQ} \cdot (\text{FEDP} - \text{FEDP}_S)$.
- **Traps & conventions:** Never drop the negative sign on customer $\text{GESQ}$ and $\text{BCQ}$, or the bilateral offset sign flips backward.
- **Sanity check:** If $\text{FEDP}_B > \text{FEDP}_S$, the buyer's Line Rental ($\text{LLCC}$) must be negative (an extra payable to WESM).

---

## Appendix A. Formula Sheet

### Economic dispatch and unit commitment

| Quantity | Formula | Units / Notes |
|---|---|---|
| Quadratic fuel cost | $C_i(P_i) = a_i + b_i P_i + c_i P_i^2$ | $\text{PHP/h}$ ($P_i$ in $\text{kW}$ or $\text{MW}$) |
| Incremental cost | $\text{IC}_i = \dfrac{dC_i}{dP_i} = b_i + 2c_i P_i$ | $\text{PHP/kWh}$ or $\text{PHP/MWh}$ |
| Unconstrained system $\lambda$ | $\lambda = \dfrac{P_D + \sum_{i=1}^N \frac{b_i}{2c_i}}{\sum_{i=1}^N \frac{1}{2c_i}}$ | $\text{PHP/kWh}$ (lossless) |
| Loss coordination equation | $L_i \dfrac{dC_i}{dP_i} = \lambda, \quad L_i = \dfrac{1}{1 - \partial P_{\text{loss}} / \partial P_i}$ | $L_i \ge 1$ penalty factor |
| UC coupled output limit | $u_{i,t} P_{i,\min} \le P_{i,t} \le u_{i,t} P_{i,\max}$ | $u_{i,t} \in \{0,1\}$ binary |

### BESS multi-period dispatch and peak shaving

| Quantity | Formula | Units / Notes |
|---|---|---|
| Discrete SoC state equation | $\text{SoC}_t = \text{SoC}_{t-1} + \dfrac{\eta_c P_{\text{ch},t}\Delta t}{E_{\text{nom}}} - \dfrac{P_{\text{dis},t}\Delta t}{\eta_d E_{\text{nom}}}$ | Dimensionless ($0$ to $1$) |
| Round-trip efficiency | $\eta_{\text{RTE}} = \eta_c \eta_d$ | AC-to-AC basis |
| TOU arbitrage breakeven | $p_{\text{peak}} > \dfrac{p_{\text{off}}}{\eta_{\text{RTE}}} + c_{\text{deg}}$ | $\text{PHP/kWh}$ AC |
| Peak-shaving power | $P_{\text{shave}} = \min\!\left(P_{\text{PCS,max}},\; \dfrac{E_{\text{dis,AC}}}{t_{\text{peak}}}\right)$ | $\text{kW}$ |

### Philippine Net Metering and prosumer economics

| Quantity | Formula | Units / Notes |
|---|---|---|
| Self-Consumption Ratio | $\text{SCR} = \dfrac{E_{\text{self}}}{E_{\text{PV}}}$ | Fraction of PV used on site |
| Self-Sufficiency Ratio | $\text{SSR} = \dfrac{E_{\text{self}}}{E_{\text{load}}}$ | Fraction of load met by PV |
| Monthly Net Bill | $\text{Net Bill} = E_{\text{imp}} p_{\text{retail}} - E_{\text{exp}} p_{\text{gen}} + F_{\text{fixed}}$ | $\text{PHP/month}$ |
| Monthly Savings | $\text{Savings} = E_{\text{self}} p_{\text{retail}} + E_{\text{exp}} p_{\text{gen}}$ | $\text{PHP/month}$ |

### Philippine WESM pricing, settlement and reserves

| Quantity | Formula | Units / Notes |
|---|---|---|
| Locational Marginal Price | $\text{LMP}_i = \text{SMP} + \text{MLC}_i + \text{MCC}_i$ | $\text{PHP/MWh}$ |
| Two-bus Congestion Rent | $\text{CR} = F_{\max}(\text{LMP}_B - \text{LMP}_A)$ | $\text{PHP/h}$ |
| WESM Energy Trading Amount | $\text{ETA} = (\text{GESQ} \times \text{FEDP}) - (\text{BCQ} \times \text{FEDP}_S)$ | $\text{PHP}$ ($+$ gen, $-$ load) |
| Bilateral Line Rental (LLCC) | $\text{LLCC} = \text{BCQ} \times (\text{FEDP} - \text{FEDP}_S)$ | $\text{PHP}$ |
| Reserve opportunity cost | $\text{RMP}_{\min} = \max(0,\; \text{LMP}_{\text{energy}} - c_i)$ | $\text{PHP}/(\text{MW}\cdot\text{h})$ |

---

## Appendix B. Board Traps

1. **Treating Philippine Net Metering as a 1-to-1 retail credit.** Exported $\text{kWh}$ is credited only at the DU's blended generation charge ($p_{\text{gen}}$), not the full retail rate ($p_{\text{retail}}$) *(ERC Res. 06 s. 2019; Res. 15 s. 2025)*.
2. **Assuming Net Metering provides blackout backup.** Standard grid-tied Net Metering inverters must trip within $2.0\text{ s}$ under IEEE 1547-2018 anti-islanding rules; backup requires a PCC transfer switch and Grid-Forming BESS or genset.
3. **Mixing up the 100 kW Net Metering cap and the 1 MW DER Rules cap.** Systems $\le 100\text{ kW}$ fall under RA 9513 Net Metering; on-grid RE systems $>100\text{ kW}$ to $1\text{ MW}$ fall under ERC Resolution No. 11 s. 2022 (with export capped at $30\%$ of nameplate).
4. **Assuming an MGSP under RA 11646 needs a congressional franchise.** Private Microgrid System Providers serving DOE-declared unserved or underserved areas operate under an ERC Authority to Operate (ATO) and COC, without securing a congressional franchise.
5. **Including no-load cost $a_i$ in equal incremental cost $\lambda$.** The constant term $a_i$ vanishes in $dC_i/dP_i = b_i + 2c_i P_i$ and only affects total cost and Unit Commitment on/off decisions.
6. **Forgetting to re-solve $\lambda^*$ after clamping a generator limit.** When Unit 1 hits $P_{1,\max}$, simply truncating $P_1$ leaves a power deficit; you must subtract $P_{1,\max}$ from $P_D$ and recompute a higher $\lambda^*$ across the remaining free units.
7. **Ignoring one-way efficiencies $\eta_c$ and $\eta_d$ in BESS SoC dynamics.** Using $\eta_{\text{RTE}}$ on both sides double-counts losses; use $\eta_c$ on charging and $1/\eta_d$ on discharging so $E_{\text{dis,AC}} / E_{\text{ch,AC}} = \eta_c \eta_d = \eta_{\text{RTE}}$.
8. **Omitting the terminal SoC constraint ($\text{SoC}_T \ge \text{SoC}_0$).** Without it, a finite-horizon optimizer drains stored energy to zero at the end of the 24-hour horizon and overstates net daily profit.
9. **Using outdated 1-hour WESM ex-ante/ex-post rules.** Since EWDO implementation (June 2021), WESM operates on **5-minute dispatch intervals** with single-pass ex-ante settlement.
10. **Confusing Congestion Rent with redispatch fuel cost.** Redispatch cost is $(c_2 - c_1) P_2^*$, whereas Congestion Rent is $(c_2 - c_1) F_{\max}$, which can be far larger than the extra fuel burned.
11. **Assuming a 100% Bilateral Contract Quantity (BCQ) eliminates WESM settlement.** Whenever $\text{FEDP}_{\text{load}} \ne \text{FEDP}_{\text{gen}}$, the participant still settles Bilateral Line Rental ($\text{LLCC} = \text{BCQ}(\text{FEDP} - \text{FEDP}_S)$) in WESM.
12. **Applying the higher price when both SPC and Administered Price trigger.** Under WESM PDM Manual Sec. 4.12.5, the **lower** of the Secondary Price Cap ($\text{PHP } 6{,}245/\text{MWh}$) and the Administered Price governs settlement.

---

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Sections / Clauses Used | Where Used in Pack |
|---|---|---|
| Wood, Wollenberg & Sheble, *Power Generation, Operation, and Control* (3rd ed.) | Ch. 3 (Economic Dispatch), Ch. 4 (Unit Commitment), Ch. 7–8 (Storage & OPF) | Sections 2, 3, 5; Worked Example 1 |
| Kirschen & Strbac, *Fundamentals of Power System Economics* (2nd ed.) | Ch. 3 (Markets), Ch. 4 (Ancillary Services), Ch. 6 (Transmission & LMP) | Sections 5, 6; Worked Example 4 |
| Masters, *Renewable and Efficient Electric Power Systems* (2nd ed.) | Ch. 8 (Storage & Economics), Ch. 9 (Microgrids & Integration) | Sections 1, 3, 4; Worked Examples 2–3 |
| IEEE Std 2030.7-2017 & IEEE Std 1547-2018 | Hierarchical microgrid control; anti-islanding ($2.0\text{ s}$) | Sections 1, 4; Figure 1 |
| RA 9136 (EPIRA), RA 9513 (RE Act), RA 11646 (Microgrid Systems Act; DOE DC2022-05-0017) | WESM mandate; Net Metering ($\le 100\text{ kW}$) & GEOP; MGSP ATO/CSP | Sections 1, 4, 5 |
| ERC Resolutions 09 s. 2013, 06 s. 2019, 11 s. 2022, and 15 s. 2025 | Blended generation export credit; credit rollover; DER Rules ($>100\text{ kW}$ to $1\text{ MW}$, 30% export cap) | Section 4; Worked Example 3 |
| IEMOP WESM Rules, PDM Manual (EWDO), & Reserve Market Guidelines (2024–2025) | 5-minute dispatch, LMP, ETA/BCQ/LLCC, Offer Cap (PHP 32,000/MWh), Floor (-PHP 10,000/MWh), SPC (PHP 6,245/MWh at PHP 9,000/MWh 72-h trigger), co-optimized reserves | Sections 5, 6; Worked Examples 4–5 |

### Figure Specifications (`Images/`)

| Filename | Section | Basis / Description |
|---|---|---|
| `reem-mg-01-control-hierarchy-and-pcc.webp` | Section 1 | IEEE 2030.7 three-level control hierarchy (Primary, Secondary, Tertiary) and single-line microgrid PCC architecture |
| `reem-mg-02-economic-dispatch-lambda.webp` | Section 2 | Computed marginal cost curves $dC_i/dP_i$ for Worked Example 1 showing unconstrained $\lambda_0$ vs. clamped $\lambda^*$ |
| `reem-mg-03-24h-microgrid-dispatch.webp` | Section 3 | Computed 24-hour commercial microgrid dispatch, peak shaving ($450 \to 337.2\text{ kW}$), BESS SoC, and TOU tariff (Worked Example 2) |
| `reem-mg-04-net-metering-economics.webp` | Section 4 | Behind-the-meter solar/load overlap and Simple Payback Period sensitivity to SCR for Worked Example 3 |
| `reem-mg-05-wesm-merit-order-and-lmp.webp` | Section 5 | Philippine WESM merit-order supply stack and two-bus congested network LMP/Congestion Rent diagram (Worked Example 4) |
| `reem-mg-06-wesm-settlement-and-spc.webp` | Section 6 | Simulated 96-hour WESM Secondary Price Cap trigger (72-h rolling average) and DU settlement waterfall (Worked Example 5) |
