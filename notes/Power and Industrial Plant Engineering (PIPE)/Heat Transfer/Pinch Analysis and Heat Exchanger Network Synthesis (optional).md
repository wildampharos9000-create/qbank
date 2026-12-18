---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Heat exchangers"
subtopic:
  - "Pinch analysis & process integration"
  - "Heat exchanger network synthesis"
  - "Energy & area targeting"
board-subject: PIPE
semester: 3rd Year - 1st Semester
status: unread
needs:
  - "[[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]]"
concepts:
  - Process stream data extraction (hot streams, cold streams, heat capacity flowrate CP, supply and target temperatures)
  - Temperature-enthalpy (T-H) diagrams and Hot and Cold Composite Curves
  - Minimum approach temperature (Delta T_min), the Pinch Point, and the three Golden Rules of Pinch Technology
  - Problem Table Algorithm (PTA), shifted temperatures, infeasible and feasible heat cascades, and threshold problems
  - Grand Composite Curve (GCC), heat pockets, and multi-level utility targeting
  - Minimum number of heat exchanger units (Euler graph-theory bound) and minimum network area (Bath formula)
  - Supertargeting (capital vs. energy cost trade-off to locate optimal Delta T_min before design)
  - Pinch Design Method (PDM) on the Grid Diagram, stream-count rules, CP inequality rules, tick-off heuristic, and stream splitting
  - Network evolution through heat load loop breaking and utility path relaxation
  - Appropriate placement of heat engines, heat pumps, and distillation columns plus the Plus-Minus Principle
sources:
  - "Kemp, Ian C., Pinch Analysis and Process Integration: A User Guide on Process Integration for the Efficient Use of Energy, 2nd ed. (Butterworth-Heinemann / IChemE, 2007), Ch. 1-4 and Ch. 6"
  - "Smith, Robin, Chemical Process Design and Integration, 2nd ed. (Wiley, 2016), Ch. 15-19"
  - "Linnhoff, B. and Hindmarsh, E., The Pinch Design Method for Heat Exchanger Networks, Chemical Engineering Science, Vol. 38, No. 5 (1983), pp. 745-763"
  - "Linnhoff, B. and Flower, J. R., Synthesis of Heat Exchanger Networks: I. Systematic Generation of Energy Optimal Networks, AIChE Journal, Vol. 24, No. 4 (1978), pp. 633-642"
  - "Townsend, D. W. and Linnhoff, B., Surface Area Targets for Heat Exchanger Networks, IChemE Annual Research Meeting, Bath (1984)"
  - "Linnhoff March, Introduction to Pinch Technology (1998)"
  - "Klemeš, Jiří J. (ed.), Handbook of Process Integration (PI): Minimisation of Energy and Water Use, Waste and Emissions (Woodhead Publishing, 2013)"
tags:
  - heat-transfer
  - pinch-analysis
  - heat-exchanger-networks
  - process-integration
  - pipe
  - optional
  - reading-pack
---

# Pinch Analysis and Heat Exchanger Network Synthesis (optional)

> [!abstract] Overview
> Single-unit heat exchanger sizing answers how large one shell-and-tube or double-pipe exchanger must be once two streams are already paired. Real refineries, sugar mills, and power plants handle dozens of hot and cold streams at once, so buying steam for every cold stream and cooling water for every hot stream wastes large amounts of fuel and capital. Pinch Analysis establishes the thermodynamic minimum utility loads, minimum surface area, and minimum unit count of an entire plant *before* a single exchanger is designed, then synthesizes a near-optimal Heat Exchanger Network (HEN) systematically.
>
> **Prerequisites:** [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]] (heat capacity rates $C_h$ and $C_c$, energy balances, overall heat transfer coefficient $U$, Log Mean Temperature Difference $\Delta T_{lm}$, counterflow vs. multipass correction factor $F$, and shell-and-tube sizing).
>
> **How to read this pack:** Section 1 introduces stream data extraction, Composite Curves, and the Three Golden Rules. Section 2 replaces graphical curve shifting with the exact Problem Table Algorithm and Grand Composite Curve. Section 3 computes capital and operating targets (minimum units, Bath formula area, and supertargeting). Section 4 teaches the Pinch Design Method on the Grid Diagram with $CP$ inequality checks and stream splitting. Section 5 covers network evolution (breaking loops and relaxing utility paths) and appropriate placement of heat engines and heat pumps. Work the folded self-checks in Section 6 before reviewing the 3-minute solving guide and appendices.

## 1. From single heat exchangers to plant-wide heat recovery

Walk through an oil refinery or a sugar mill and you will see dozens of insulated pipes carrying hot process fluids that must be cooled before storage or reaction, running alongside cold feeds that must be heated before entering a furnace or evaporator. If each hot stream goes straight to a cooling-water cooler and each cold stream goes straight to a steam heater, the plant pays twice: once for boiler fuel and once for cooling tower power. Connecting hot process streams directly to cold process streams inside heat-recovery exchangers cuts both bills at the same time, provided every match obeys the second law of thermodynamics and keeps an economical temperature driving force.

### Stream data extraction and heat capacity flowrate

Before drawing any network, an engineer strips away existing exchangers and lists every process stream that needs a temperature change. In [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]], the heat capacity rate of a single-phase stream was written $C = \dot m c_p$. In Pinch Analysis literature (Kemp, Smith, and Linnhoff), this same quantity is universally denoted **$CP$**, with units of $\text{kW/}^\circ\text{C}$ or $\text{kW/K}$:

$$CP \equiv C = \dot m c_p$$

> [!info] Hot stream, cold stream, and stream enthalpy change
> A **hot stream** is any process stream that must be cooled ($T_s > T_t$) and releases thermal power $\Delta H = CP\,(T_s - T_t) > 0$. A **cold stream** is any process stream that must be heated ($T_s < T_t$) and absorbs thermal power $\Delta H = CP\,(T_t - T_s) > 0$.
>
> Here $T_s$ is the **supply temperature** (inlet) and $T_t$ is the **target temperature** (required outlet). On a Temperature-Enthalpy ($T$-$H$) plot, a constant-$CP$ stream is a straight line with slope:
> $$\frac{dT}{dH} = \frac{1}{CP}$$
>
> Units: $T_s, T_t$ in $^\circ\text{C}$ or $\text{K}$; $CP$ in $\text{kW/}^\circ\text{C}$; $\Delta H$ in $\text{kW}$.
>
> *(Kemp, 2nd ed., Ch. 2; Smith, 2nd ed., Ch. 15)*

Four rules govern clean data extraction *(Kemp, 2nd ed., Ch. 4)*:

1. **Exclude utility streams during targeting.** Steam, hot oil, cooling water, and air coolers are utilities, not process streams. Pinch targeting determines how much utility the process *needs*.
2. **Linearize nonlinear streams conservatively.** If $c_p$ varies strongly with temperature or a stream boils or condenses, split it into piecewise-linear segments. Keep extracted hot segments slightly cooler than the real curve and extracted cold segments slightly hotter, so targets stay safe rather than optimistic.
3. **Avoid non-isothermal mixing.** Mixing a hot stream and a cold stream destroys temperature driving force (exergy) irreversibly. Keep them separate until after heat recovery whenever the process allows.
4. **Distinguish hard data from soft data.** A reactor inlet temperature set by kinetics is a hard constraint; a storage-tank runoff temperature with a $10^\circ\text{C}$ tolerance is soft data that can be adjusted to reduce utility loads.

> [!tip] Quick fact
> On a $T$-$H$ diagram, the slope of a stream line is $1/CP$. A steep line means a small $CP$ (large temperature swing per $\text{kW}$); a flat horizontal line means phase change ($CP \to \infty$, isothermal boiling or condensation).

### Composite curves and the Pinch Point

When several hot streams overlap in temperature, their heat loads add horizontally across each temperature band. Summing the $CP$ values of all active hot streams inside each temperature band produces a single piecewise-linear **Hot Composite Curve (HCC)** representing the entire plant's heat source. Doing the same for all cold streams produces the **Cold Composite Curve (CCC)** representing the plant's heat sink *(Linnhoff March, 1998, Ch. 2)*.

Because only enthalpy *differences* $\Delta H$ matter on the horizontal axis, the Cold Composite Curve can slide left or right relative to the Hot Composite Curve:

- **Horizontal overlap** between the two curves equals the **process-to-process heat recovery** $\dot Q_{\text{rec}}$.
- **Left overshoot** of the Hot Composite Curve (where no cold stream sits beneath it) equals the **minimum cold utility** $\dot Q_{C,\min}$.
- **Right overshoot** of the Cold Composite Curve (where no hot stream sits above it) equals the **minimum hot utility** $\dot Q_{H,\min}$.

Sliding the Cold Composite Curve farther left increases $\dot Q_{\text{rec}}$ and shrinks both utilities, but narrows the vertical temperature gap between the curves. Because heat transfer area scales as $A_s = \dot Q / (U \Delta T_{lm})$ (from [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]]), letting the vertical gap reach zero would require infinite surface area. Engineers therefore specify a **minimum allowable approach temperature $\Delta T_{\min}$**. The unique point where the vertical gap between the HCC and CCC equals $\Delta T_{\min}$ is the **Pinch Point**.

![[ht-pinch-01-composite-curves.webp|480]]
*Figure 1. Hot and Cold Composite Curves for the four-stream benchmark process at $\Delta T_{\min} = 10^\circ\text{C}$, showing the Pinch Point ($90^\circ\text{C}$ hot / $80^\circ\text{C}$ cold), maximum heat recovery $\dot Q_{\text{rec}} = 450\ \text{kW}$, and minimum utility targets $\dot Q_{H,\min} = 20\ \text{kW}$ and $\dot Q_{C,\min} = 60\ \text{kW}$. (Adapted from Kemp, 2nd ed., Ch. 2)*

> [!tip] Quick fact
> Typical industrial $\Delta T_{\min}$ starting values *(Linnhoff March, 1998; Kemp, 2nd ed., Table 2.2)*:
> - **Oil refining:** $20\text{ to }40^\circ\text{C}$ (fouling-prone heavy oils, low $U$)
> - **Petrochemicals and bulk chemicals:** $10\text{ to }20^\circ\text{C}$
> - **Pharmaceuticals and food:** $5\text{ to }10^\circ\text{C}$ (plate heat exchangers, high $U$)
> - **Low-temperature and cryogenic processes:** $3\text{ to }5^\circ\text{C}$ (power-intensive refrigeration; small $\Delta T_{\min}$ justifies brazed aluminum plate-fin exchangers)

### The three golden rules of pinch technology

The Pinch divides the entire process into two thermodynamically independent regions *(Linnhoff & Hindmarsh, 1983)*:

- **Above the Pinch:** The system is a **net heat sink**. Every kilowatt of hot stream heat is already absorbed by cold streams, and $\dot Q_{H,\min}$ supplies the remaining deficit.
- **Below the Pinch:** The system is a **net heat source**. Cold streams absorb part of the hot stream heat, and $\dot Q_{C,\min}$ rejects the remaining surplus.

Three strict rules follow directly from the first law of thermodynamics on these two control volumes:

> [!important] The Three Golden Rules of Pinch Technology
> 1. **Do not transfer heat across the Pinch.** Any process-to-process heat load $\dot Q_{\text{cross}}$ moved from above the pinch to below the pinch creates a $\dot Q_{\text{cross}}$ deficit above the pinch and a $\dot Q_{\text{cross}}$ surplus below it, increasing **both** hot utility and cold utility by $\dot Q_{\text{cross}}$:
> $$\dot Q_H = \dot Q_{H,\min} + \dot Q_{\text{cross}}, \qquad \dot Q_C = \dot Q_{C,\min} + \dot Q_{\text{cross}}$$
> 2. **Do not use cold utility above the Pinch.** Rejecting heat $\dot Q_{C,\text{above}}$ to cooling water above the pinch starves the heat sink and forces hot utility up by the same amount.
> 3. **Do not use hot utility below the Pinch.** Adding steam $\dot Q_{H,\text{below}}$ below the pinch adds unneeded heat to a region that already has a surplus and forces cold utility up by the same amount.

Violating any of the three rules incurs a **double penalty**: you pay for the wasted hot utility and you pay again to reject that same energy to cold utility.

> [!example] Worked Example 1: Building Composite Curves on the 4-stream benchmark
> A four-stream industrial process has the stream data listed below. For $\Delta T_{\min} = 10^\circ\text{C}$, construct the temperature-enthalpy segments of the Hot and Cold Composite Curves and verify the total hot duty, total cold duty, and heat recovery balance. *(Classic four-stream benchmark adapted from Kemp, 2nd ed., Ch. 2)*
>
> | Stream | Type | $T_s$ ($^\circ\text{C}$) | $T_t$ ($^\circ\text{C}$) | $CP$ ($\text{kW/}^\circ\text{C}$) | $\Delta H$ ($\text{kW}$) |
> | :--- | :--- | :---: | :---: | :---: | :---: |
> | H1 | Hot | 170 | 60 | 3.0 | 330 |
> | H2 | Hot | 150 | 30 | 1.5 | 180 |
> | C1 | Cold | 20 | 135 | 2.0 | 230 |
> | C2 | Cold | 80 | 140 | 4.0 | 240 |
>
> **Basis:** Constant $CP$ per stream; counterflow heat exchange; $\Delta T_{\min} = 10^\circ\text{C}$.
>
> **Step 1. Compute total hot and cold enthalpy changes.**
> $$\Delta H_{\text{hot,total}} = (3.0)(170 - 60) + (1.5)(150 - 30) = 330 + 180 = 510\ \text{kW}$$
> $$\Delta H_{\text{cold,total}} = (2.0)(135 - 20) + (4.0)(140 - 80) = 230 + 240 = 470\ \text{kW}$$
>
> **Step 2. Build the Hot Composite Curve (HCC) from $30^\circ\text{C}$ to $170^\circ\text{C}$.**
> Sort all hot terminal temperatures: $30, 60, 150, 170^\circ\text{C}$. Sum active $CP_H$ in each band starting from $H = 0\ \text{kW}$ at $30^\circ\text{C}$:
> - $30 \to 60^\circ\text{C}$ (H2 only, $\sum CP_H = 1.5$): $\Delta H = (1.5)(30) = 45\ \text{kW} \implies H = 45\ \text{kW}$ at $60^\circ\text{C}$.
> - $60 \to 150^\circ\text{C}$ (H1 + H2, $\sum CP_H = 4.5$): $\Delta H = (4.5)(90) = 405\ \text{kW} \implies H = 450\ \text{kW}$ at $150^\circ\text{C}$.
> - $150 \to 170^\circ\text{C}$ (H1 only, $\sum CP_H = 3.0$): $\Delta H = (3.0)(20) = 60\ \text{kW} \implies H = 510\ \text{kW}$ at $170^\circ\text{C}$.
>
> **Step 3. Build the Cold Composite Curve (CCC) from $20^\circ\text{C}$ to $140^\circ\text{C}$.**
> Sort all cold terminal temperatures: $20, 80, 135, 140^\circ\text{C}$. Starting from $H_{\text{raw}} = 0\ \text{kW}$ at $20^\circ\text{C}$:
> - $20 \to 80^\circ\text{C}$ (C1 only, $\sum CP_C = 2.0$): $\Delta H = (2.0)(60) = 120\ \text{kW} \implies H_{\text{raw}} = 120\ \text{kW}$ at $80^\circ\text{C}$.
> - $80 \to 135^\circ\text{C}$ (C1 + C2, $\sum CP_C = 6.0$): $\Delta H = (6.0)(55) = 330\ \text{kW} \implies H_{\text{raw}} = 450\ \text{kW}$ at $135^\circ\text{C}$.
> - $135 \to 140^\circ\text{C}$ (C2 only, $\sum CP_C = 4.0$): $\Delta H = (4.0)(5) = 20\ \text{kW} \implies H_{\text{raw}} = 470\ \text{kW}$ at $140^\circ\text{C}$.
>
> **Step 4. Shift the CCC horizontally until the minimum vertical gap equals $10^\circ\text{C}$.**
> At $T_c = 80^\circ\text{C}$, the CCC has a sharp kink where C2 starts ($\sum CP_C$ jumps from $2.0$ to $6.0\ \text{kW/}^\circ\text{C}$). On the HCC, $T_h = 90^\circ\text{C}$ (giving $T_h - T_c = 10^\circ\text{C}$) occurs at:
> $$H_{\text{HCC}}(90^\circ\text{C}) = 45 + (4.5)(90 - 60) = 45 + 135 = 180\ \text{kW}$$
> Aligning $H_{\text{raw}} = 120\ \text{kW}$ of the CCC with $H = 180\ \text{kW}$ requires shifting the CCC right by $\dot Q_{C,\min} = 180 - 120 = 60\ \text{kW}$. The CCC then runs from $H = 60\ \text{kW}$ to $H = 60 + 470 = 530\ \text{kW}$, giving:
> $$\dot Q_{H,\min} = 530 - 510 = 20\ \text{kW}, \qquad \dot Q_{\text{rec}} = 510 - 60 = 450\ \text{kW}$$
> *(Check: $470 - 20 = 450\ \text{kW}$, and every other vertex has $T_h - T_c > 10^\circ\text{C}$, as plotted in Figure 1.)*
>
> > [!success] Answer
> > $\dot Q_{H,\min} = 20\ \text{kW}$, $\dot Q_{C,\min} = 60\ \text{kW}$, $\dot Q_{\text{rec}} = 450\ \text{kW}$, Hot Pinch $= 90^\circ\text{C}$, and Cold Pinch $= 80^\circ\text{C}$.

## 2. The Problem Table Algorithm (PTA) and the Grand Composite Curve (GCC)

Shifting composite curves by hand works for four streams, but on a real 25-stream crude distillation unit graphical alignment introduces rounding errors and easily misses a secondary pinch. In 1978, Linnhoff and Flower converted composite-curve shifting into an exact algebraic procedure called the **Problem Table Algorithm (PTA)** *(Linnhoff & Flower, 1978)*.

### Shifted temperatures and the heat cascade

The trick behind the PTA is to build $\Delta T_{\min}$ directly into a single **shifted temperature scale $T^*$** so that any hot stream and cold stream sitting at the same $T^*$ automatically have an actual temperature difference of exactly $\Delta T_{\min}$:

$$T^*_{\text{hot}} = T_{\text{hot}} - \frac{\Delta T_{\min}}{2}, \qquad T^*_{\text{cold}} = T_{\text{cold}} + \frac{\Delta T_{\min}}{2}$$

Because hot streams shift down by $\Delta T_{\min}/2$ and cold streams shift up by $\Delta T_{\min}/2$, horizontal heat transfer within any shifted temperature interval $[T^*_i, T^*_{i+1}]$ is guaranteed to respect $T_{\text{hot}} - T_{\text{cold}} \ge \Delta T_{\min}$.

The PTA runs in four arithmetic steps *(Kemp, 2nd ed., Ch. 2; Smith, 2nd ed., Ch. 16)*:

1. **Shift all supply and target temperatures** to $T^*$, then sort all unique $T^*$ values from highest ($T^*_0$) to lowest ($T^*_n$) to form $n$ shifted temperature intervals.
2. **Compute each interval's net heat balance $\Delta H_i$** (using the surplus-positive convention):
   $$\Delta H_i = \left(\sum CP_H - \sum CP_C\right)_i \left(T^*_{i-1} - T^*_i\right)$$
   A positive $\Delta H_i$ means a **heat surplus** that can cascade downward to cooler intervals. A negative $\Delta H_i$ means a **heat deficit**.
3. **Run the infeasible heat cascade** starting with zero hot utility ($R_0^{\text{inf}} = 0$):
   $$R_i^{\text{inf}} = R_{i-1}^{\text{inf}} + \Delta H_i$$
   If any $R_i^{\text{inf}} < 0$, heat would have to flow uphill from a colder interval to a hotter interval in violation of the second law.
4. **Shift the cascade to feasibility** by adding $\dot Q_{H,\min} = \max\left(0,\, -\min_i R_i^{\text{inf}}\right)$ to the top of the cascade:
   $$R_i = R_i^{\text{inf}} + \dot Q_{H,\min}$$
   The bottom exit flow is $\dot Q_{C,\min} = R_n$. Every temperature level where $R_i = 0$ is a **Pinch Point**, with actual temperatures $T_{\text{pinch,hot}} = T^*_{\text{pinch}} + \Delta T_{\min}/2$ and $T_{\text{pinch,cold}} = T^*_{\text{pinch}} - \Delta T_{\min}/2$.

> [!tip] Quick fact
> Watch the sign convention in $\Delta H_i$: textbooks using $\Delta H_i = (\sum CP_H - \sum CP_C)\Delta T^*$ add $\Delta H_i$ down the cascade ($R_i = R_{i-1} + \Delta H_i$), whereas textbooks using $\Delta H_i = (\sum CP_C - \sum CP_H)\Delta T^*$ (deficit-positive) subtract $\Delta H_i$ down the cascade ($R_i = R_{i-1} - \Delta H_i$). Both conventions give identical $R_i$, $\dot Q_{H,\min}$, and $\dot Q_{C,\min}$.

### Threshold problems

Not every process requires both hot and cold utilities. If the infeasible cascade never goes negative ($\min_i R_i^{\text{inf}} = 0$), then $\dot Q_{H,\min} = 0$ and the process needs only cold utility. Conversely, if the cascade ends at $R_n = 0$ after adding $\dot Q_{H,\min}$, then $\dot Q_{C,\min} = 0$ and the process needs only hot utility. Such processes are called **threshold problems** *(Kemp, 2nd ed., Ch. 2)*: below a critical **threshold temperature difference $\Delta T_{\text{threshold}}$**, one utility target remains identically zero and no internal pinch exists. Above $\Delta T_{\text{threshold}}$, a standard internal pinch appears.

### The Grand Composite Curve (GCC) and multi-level utilities

Composite curves tell you *how much* hot and cold utility the process needs, but not *at what temperatures* those utilities should be supplied. Plotting the feasible cascade heat flow $R_i$ (horizontal axis) against shifted temperature $T^*_i$ (vertical axis) produces the **Grand Composite Curve (GCC)** *(Smith, 2nd ed., Ch. 17)*.

![[ht-pinch-02-pta-and-gcc.webp|480]]
*Figure 2. (a) Feasible heat cascade from the Problem Table Algorithm at $\Delta T_{\min} = 10^\circ\text{C}$, pinching at $T^* = 85^\circ\text{C}$; (b) Grand Composite Curve showing the upper and lower heat pockets and low-pressure steam placement at $115^\circ\text{C}^*$ ($120^\circ\text{C}$ actual). (Computed from the 4-stream benchmark)*

Three features on the GCC guide utility selection:

- **Pinch touchpoint ($R = 0$):** The GCC touches the vertical axis at $T^*_{\text{pinch}}$. Above this point the process is a net heat sink; below it the process is a net heat source.
- **Heat pockets:** Regions where the GCC bows outward to the right and returns back inward represent self-contained process-to-process heat recovery. Utilities do not need to enter a pocket.
- **Multi-level utility targeting:** Instead of supplying all $\dot Q_{H,\min}$ with expensive high-pressure (HP) steam at the top temperature, draw horizontal utility lines from $R = 0$ out to the GCC boundary at cheaper lower-pressure (LP) steam temperatures. Where a lower-level utility line touches a corner of the GCC, it creates a **utility pinch** that further constrains downstream network design.

> [!example] Worked Example 2: Problem Table Algorithm on the 4-stream benchmark
> Apply the Problem Table Algorithm to the four-stream process of Example 1 at $\Delta T_{\min} = 10^\circ\text{C}$ to determine $\dot Q_{H,\min}$, $\dot Q_{C,\min}$, the shifted pinch temperature $T^*_{\text{pinch}}$, and the actual hot and cold pinch temperatures.
>
> **Basis:** $\Delta T_{\min}/2 = 5^\circ\text{C}$; surplus-positive interval balance $\Delta H_i = (\sum CP_H - \sum CP_C)_i (T^*_{i-1} - T^*_i)$.
>
> **Step 1. Compute shifted stream temperatures.**
> - H1 ($CP = 3.0$): $170 - 5 = 165^\circ\text{C}^*$ to $60 - 5 = 55^\circ\text{C}^*$.
> - H2 ($CP = 1.5$): $150 - 5 = 145^\circ\text{C}^*$ to $30 - 5 = 25^\circ\text{C}^*$.
> - C1 ($CP = 2.0$): $20 + 5 = 25^\circ\text{C}^*$ to $135 + 5 = 140^\circ\text{C}^*$.
> - C2 ($CP = 4.0$): $80 + 5 = 85^\circ\text{C}^*$ to $140 + 5 = 145^\circ\text{C}^*$.
>
> Sorted unique shifted temperatures: $165, 145, 140, 85, 55, 25^\circ\text{C}^*$.
>
> **Step 2. Evaluate interval balances and both heat cascades.**
>
> | Interval | $T^*_{i-1} \to T^*_i$ ($^\circ\text{C}^*$) | $\Delta T^*$ ($^\circ\text{C}$) | Active Streams | $\sum CP_H - \sum CP_C$ ($\text{kW/}^\circ\text{C}$) | $\Delta H_i$ ($\text{kW}$) | $R_i^{\text{inf}}$ ($\text{kW}$) | $R_i$ ($\text{kW}$) |
> | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
> | Top | $165$ | - | - | - | - | $0.0$ | $20.0$ |
> | 1 | $165 \to 145$ | $20$ | H1 | $3.0 - 0.0 = +3.0$ | $+60.0$ | $+60.0$ | $80.0$ |
> | 2 | $145 \to 140$ | $5$ | H1, H2; C2 | $4.5 - 4.0 = +0.5$ | $+2.5$ | $+62.5$ | $82.5$ |
> | 3 | $140 \to 85$ | $55$ | H1, H2; C1, C2 | $4.5 - 6.0 = -1.5$ | $-82.5$ | $-20.0$ | **$0.0$** |
> | 4 | $85 \to 55$ | $30$ | H1, H2; C1 | $4.5 - 2.0 = +2.5$ | $+75.0$ | $+55.0$ | $75.0$ |
> | 5 | $55 \to 25$ | $30$ | H2; C1 | $1.5 - 2.0 = -0.5$ | $-15.0$ | $+40.0$ | $60.0$ |
>
> **Step 3. Read utility targets and actual pinch temperatures.**
> The most negative entry in the infeasible cascade is $-20.0\ \text{kW}$ at $T^* = 85^\circ\text{C}^*$, so $\dot Q_{H,\min} = 20.0\ \text{kW}$. Adding $20.0\ \text{kW}$ to every row yields $\dot Q_{C,\min} = 60.0\ \text{kW}$ and $R = 0.0\ \text{kW}$ at $T^*_{\text{pinch}} = 85^\circ\text{C}^*$.
> $$T_{\text{pinch,hot}} = 85 + 5 = 90^\circ\text{C}, \qquad T_{\text{pinch,cold}} = 85 - 5 = 80^\circ\text{C}$$
>
> > [!success] Answer
> > $\dot Q_{H,\min} = 20.0\ \text{kW}$, $\dot Q_{C,\min} = 60.0\ \text{kW}$, $T^*_{\text{pinch}} = 85^\circ\text{C}^*$, Hot Pinch $= 90^\circ\text{C}$, and Cold Pinch $= 80^\circ\text{C}$.

> [!example] Worked Example 3: Multi-level steam targeting from the GCC and cross-pinch penalty
> Using the Grand Composite Curve of Example 2 (Figure 2b), determine (a) the lowest condensing steam temperature that can supply the entire $20.0\ \text{kW}$ hot utility without violating $\Delta T_{\min} = 10^\circ\text{C}$, (b) the highest cooling-water return temperature that can absorb the entire $60.0\ \text{kW}$ cold utility, and (c) the actual hot and cold utility loads if a poorly designed exchanger transfers $15.0\ \text{kW}$ across the pinch.
>
> **Basis:** Feasible cascade coordinates $(R, T^*)$ from Example 2: $(20, 165)$, $(80, 145)$, $(82.5, 140)$, $(0, 85)$, $(75, 55)$, $(60, 25)$.
>
> **Step 1. Find the minimum shifted temperature for $20.0\ \text{kW}$ of hot utility.**
> Moving upward from the pinch $(0, 85^\circ\text{C}^*)$ along Interval 3 toward $(82.5, 140^\circ\text{C}^*)$, the net heat flow rises linearly at slope $\Delta R / \Delta T^* = 82.5 / 55 = 1.5\ \text{kW/}^\circ\text{C}$. The curve reaches $R = 20.0\ \text{kW}$ at:
> $$T^*_{\text{steam,min}} = 85^\circ\text{C}^* + \frac{20.0\ \text{kW}}{1.5\ \text{kW/}^\circ\text{C}} = 85 + 13.33 = 98.33^\circ\text{C}^*$$
> Because condensing steam is a hot utility, actual steam temperature is $T^* + \Delta T_{\min}/2$:
> $$T_{\text{steam,min}} = 98.33 + 5.0 = 103.3^\circ\text{C}$$
> Because Intervals 1 and 2 form a closed heat pocket above $98.33^\circ\text{C}^*$, cheap low-pressure saturated steam at $120^\circ\text{C}$ ($T^* = 115^\circ\text{C}^*$, roughly $2\ \text{bar}$) can supply the entire $20.0\ \text{kW}$ duty instead of $180^\circ\text{C}$ high-pressure steam.
>
> **Step 2. Find the maximum shifted temperature for $60.0\ \text{kW}$ of cold utility.**
> Moving downward from $(0, 85^\circ\text{C}^*)$ along Interval 4 toward $(75, 55^\circ\text{C}^*)$, the slope magnitude is $75 / 30 = 2.5\ \text{kW/}^\circ\text{C}$. The curve reaches $R = 60.0\ \text{kW}$ at:
> $$T^*_{\text{cw,max}} = 85^\circ\text{C}^* - \frac{60.0\ \text{kW}}{2.5\ \text{kW/}^\circ\text{C}} = 85 - 24.0 = 61.0^\circ\text{C}^*$$
> Because cooling water is a cold utility, actual maximum exit temperature is $T^* - \Delta T_{\min}/2$:
> $$T_{\text{cw,max}} = 61.0 - 5.0 = 56.0^\circ\text{C}$$
>
> **Step 3. Apply Golden Rule 1 for $\dot Q_{\text{cross}} = 15.0\ \text{kW}$.**
> $$\dot Q_H = \dot Q_{H,\min} + \dot Q_{\text{cross}} = 20.0 + 15.0 = 35.0\ \text{kW}$$
> $$\dot Q_C = \dot Q_{C,\min} + \dot Q_{\text{cross}} = 60.0 + 15.0 = 75.0\ \text{kW}$$
>
> > [!success] Answer
> > (a) Minimum condensing steam temperature $= 103.3^\circ\text{C}$; (b) maximum cooling-water outlet temperature $= 56.0^\circ\text{C}$; (c) with $15.0\ \text{kW}$ crossing the pinch, $\dot Q_H = 35.0\ \text{kW}$ and $\dot Q_C = 75.0\ \text{kW}$.

## 3. Capital targets and supertargeting ($\Delta T_{\min}$ optimization)

Choosing $\Delta T_{\min}$ is an economic decision, not just a thermodynamic one. A very small $\Delta T_{\min}$ saves steam and cooling water every hour, yet forces heat exchangers to grow huge and expensive. Pinch Analysis estimates both capital cost (number of shells and total heat transfer area) and operating cost *before* designing the network, a step called **supertargeting** *(Linnhoff & Ahmad, 1990; Smith, 2nd ed., Ch. 16)*.

### Minimum number of heat exchanger units

Treat each process stream and each utility as a vertex in a graph, and each heat exchanger as an edge connecting one hot vertex to one cold vertex. From Euler's graph theory theorem, the minimum number of edges needed to connect $N_S$ vertices into $N_{\text{comp}}$ independent components (usually $N_{\text{comp}} = 1$) without forming any closed loops is:

$$N_{\min} = N_S - N_{\text{comp}} \approx N_S - 1$$

Because a **Minimum Energy Requirement (MER)** network forbids heat transfer across the pinch, the plant splits into two separate graphs, one above the pinch and one below:

$$N_{\min,\text{MER}} = \left(N_{S,\text{above}} - 1\right) + \left(N_{S,\text{below}} - 1\right)$$

where $N_{S,\text{above}}$ counts all hot streams, cold streams, and hot utilities present above the pinch, and $N_{S,\text{below}}$ counts all hot streams, cold streams, and cold utilities present below the pinch. Because most process streams span both sides of the pinch and get counted twice, $N_{\min,\text{MER}}$ is usually larger than the overall bound $N_{\min}$. That excess unit count equals the number of **heat load loops** embedded in the MER design:

$$N_{\text{loops}} = N_{\min,\text{MER}} - N_{\min,\text{overall}}$$

> [!tip] Quick fact
> If two streams happen to have identical heat duties on one side of the pinch (a **subset match**), a single exchanger ticks off both streams at once, creating $N_{\text{comp}} = 2$ independent subsets and cutting $N_{\min,\text{MER}}$ by 1 unit.

### Minimum surface area target (Bath formula)

For a single counterflow exchanger, [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]] gave $A_s = \dot Q / (U \Delta T_{lm})$. Extending this equation to a multi-stream network, Townsend and Linnhoff (1984) divided the composite curves into vertical enthalpy intervals $k$ bounded by every kink on either curve. Assuming purely **vertical counterflow heat transfer** within each enthalpy interval gives the **Bath formula** for the network minimum surface area:

> [!info] Bath formula for minimum network area
> $$A_{\min} = \sum_{k=1}^{K} \frac{1}{\Delta T_{lm,k}} \left( \sum_{i \in H_k} \frac{\dot Q_{i,k}}{h_i} + \sum_{j \in C_k} \frac{\dot Q_{j,k}}{h_j} \right)$$
> where $k$ indexes the vertical enthalpy intervals on the balanced composite curves (including utilities), $\Delta T_{lm,k}$ is the counterflow LMTD across interval $k$, $\dot Q_{i,k}$ and $\dot Q_{j,k}$ are the enthalpy changes of hot stream $i$ and cold stream $j$ inside interval $k$, and $h_i, h_j$ are individual stream heat transfer coefficients (including each stream's fouling resistance, $1/h_i = 1/h_{\text{film},i} + R''_{f,i}$).
>
> When all stream matches share a single uniform overall coefficient $U$, the Bath formula simplifies directly to:
> $$A_{\min} = \sum_{k=1}^{K} \frac{\dot Q_k}{U\,\Delta T_{lm,k}}$$
>
> *(Townsend & Linnhoff, 1984; Smith, 2nd ed., Ch. 16)*

When individual film coefficients $h_i$ are roughly equal, the Bath formula gives the exact thermodynamic lower bound on area, and a well-designed network typically falls within $5\%$ to $10\%$ of $A_{\min}$. When $h_i$ differs by an order of magnitude (such as gas-to-liquid vs. liquid-to-liquid), intentional **criss-cross** matching can actually beat the Bath formula slightly by pairing high-$h$ streams at tighter $\Delta T$ and low-$h$ streams at wider $\Delta T$.

### Supertargeting (capital vs. energy trade-off)

With $\dot Q_{H,\min}$, $\dot Q_{C,\min}$, $N_{\min}$, and $A_{\min}$ all computable as functions of $\Delta T_{\min}$, we can evaluate the **Total Annualized Cost (TAC)** across a sweep of $\Delta T_{\min}$ values:

$$\text{TAC} = C_{\text{energy}} + \text{AF} \cdot C_{\text{capital}}$$

$$C_{\text{energy}} = c_{HU}\dot Q_{H,\min} + c_{CU}\dot Q_{C,\min}, \qquad C_{\text{capital}} = N_{\min}\left[a + b\left(\frac{A_{\min}}{N_{\min}}\right)^c\right]$$

where $c_{HU}$ and $c_{CU}$ are annual unit utility costs ($\text{USD/kW}\cdot\text{yr}$), $a$, $b$, and $c$ are exchanger capital-cost correlation constants (typically $c \approx 0.6\text{ to }0.8$ reflecting economy of scale), and the annualization factor for interest rate $i$ over $n$ years is:

$$\text{AF} = \frac{i(1+i)^n}{(1+i)^n - 1}$$

![[ht-pinch-03-supertargeting-tradeoff.webp|480]]
*Figure 3. Supertargeting curves for the 4-stream process ($U = 0.20\ \text{kW/m}^2\cdot{}^\circ\text{C}$, $i = 10\%$, $n = 5\ \text{yr}$), showing rising energy cost, falling capital cost, and the economic optimum at $\Delta T_{\min,\text{opt}} \approx 14^\circ\text{C}$. (Computed via Bath formula and PTA)*

> [!example] Worked Example 4: Minimum units, Bath formula area, and TAC
> For the 4-stream benchmark at $\Delta T_{\min} = 10^\circ\text{C}$ (Examples 1 and 2), assume uniform overall heat transfer coefficient $U = 0.50\ \text{kW/m}^2\cdot{}^\circ\text{C}$ across all matches, condensing steam at $180^\circ\text{C}$ for hot utility, and cooling water from $15^\circ\text{C}$ to $25^\circ\text{C}$ for cold utility. Compute (a) the overall and MER minimum unit counts, (b) the Bath formula process-to-process area target $A_{\min,\text{proc}}$, and (c) the Total Annualized Cost if $U = 0.20\ \text{kW/m}^2\cdot{}^\circ\text{C}$, $c_{HU} = \$120/\text{kW}\cdot\text{yr}$, $c_{CU} = \$10/\text{kW}\cdot\text{yr}$, $C_{\text{unit}} = \$10{,}000 + \$1{,}200\,A_{\text{unit}}^{0.8}$, $N = 6$, $i = 10\%$, and $n = 5\ \text{yr}$.
>
> **Basis:** Balanced composite curve enthalpy breakpoints from Example 1; uniform $U$; counterflow LMTD in every vertical enthalpy interval.
>
> **Step 1. Compute Euler minimum unit counts.**
> Overall: 4 process streams + 1 hot utility + 1 cold utility $= 6$ streams, so:
> $$N_{\min,\text{overall}} = 6 - 1 = 5\ \text{units}$$
> Above the pinch ($90^\circ\text{C}$ / $80^\circ\text{C}$): H1, H2, C1, C2, and Steam $= 5$ streams $\implies N_{\min,\text{above}} = 5 - 1 = 4$ units (note: H1 and C2 both have $240\ \text{kW}$ above the pinch, creating a subset match that reduces actual needed units above the pinch to $3$).
> Below the pinch: H1, H2, C1, and Cooling Water $= 4$ streams $\implies N_{\min,\text{below}} = 4 - 1 = 3$ units.
> Without subset matching, $N_{\min,\text{MER}} = 4 + 3 = 7$ units (with the H1-C2 subset match, $3 + 3 = 6$ units, leaving $6 - 5 = 1$ heat load loop).
>
> **Step 2. Apply the Bath formula across the process-to-process overlap ($H = 60$ to $510\ \text{kW}$).**
> Combine HCC breakpoints ($H = 0, 45, 450, 510$) and shifted CCC breakpoints ($H = 60, 180, 510, 530$) inside $[60, 510]$ to get three vertical enthalpy intervals:
>
> | Interval $k$ | $H$ range ($\text{kW}$) | $\dot Q_k$ ($\text{kW}$) | $T_h$ ($^\circ\text{C}$) | $T_c$ ($^\circ\text{C}$) | $\Delta T_1, \Delta T_2$ ($^\circ\text{C}$) | $\Delta T_{lm,k}$ ($^\circ\text{C}$) | $A_k = \dot Q_k/(U \Delta T_{lm,k})$ ($\text{m}^2$) |
> | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
> | 1 | $60 \to 180$ | $120$ | $63.33 \to 90.00$ | $20.00 \to 80.00$ | $43.33,\ 10.00$ | $22.73$ | $10.56$ |
> | 2 | $180 \to 450$ | $270$ | $90.00 \to 150.00$ | $80.00 \to 125.00$ | $10.00,\ 25.00$ | $16.37$ | $32.99$ |
> | 3 | $450 \to 510$ | $60$ | $150.00 \to 170.00$ | $125.00 \to 135.00$ | $25.00,\ 35.00$ | $29.72$ | $4.04$ |
>
> Summing the three intervals gives:
> $$A_{\min,\text{proc}} = 10.56 + 32.99 + 4.04 = 47.58\ \text{m}^2$$
> Adding utility areas ($A_{HU} = 0.94\ \text{m}^2$ for steam at $180^\circ\text{C}$ and $A_{CU} = 4.46\ \text{m}^2$ for cooling water $15 \to 25^\circ\text{C}$) gives $A_{\min,\text{total}} = 52.98\ \text{m}^2$ at $U = 0.50\ \text{kW/m}^2\cdot{}^\circ\text{C}$.
>
> **Step 3. Evaluate TAC at $\Delta T_{\min} = 10^\circ\text{C}$ for $U = 0.20\ \text{kW/m}^2\cdot{}^\circ\text{C}$.**
> Scaling total area inversely with $U$: $A_{\text{tot}} = 52.98 \times (0.50 / 0.20) = 132.45\ \text{m}^2$, so $A_{\text{unit}} = 132.45 / 6 = 22.08\ \text{m}^2$.
> $$\text{AF} = \frac{0.10(1.10)^5}{(1.10)^5 - 1} = \frac{0.16105}{0.61051} = 0.26380\ \text{yr}^{-1}$$
> $$C_{\text{energy}} = (120)(20.0) + (10)(60.0) = \$2{,}400 + \$600 = \$3{,}000/\text{yr}$$
> $$C_{\text{capital}} = 6\left[10{,}000 + 1{,}200(22.08)^{0.8}\right] = 6\left[10{,}000 + 14{,}266\right] = \$145{,}596$$
> $$\text{TAC} = \$3{,}000 + (0.26380)(\$145{,}596) = \$3{,}000 + \$38{,}408 = \$41{,}408/\text{yr}$$
> *(Sweeping $\Delta T_{\min}$ in Figure 3 shows TAC drops slightly to its minimum of $\$40{,}735/\text{yr}$ at $\Delta T_{\min,\text{opt}} = 14^\circ\text{C}$.)*
>
> > [!success] Answer
> > (a) $N_{\min,\text{overall}} = 5$ units; $N_{\min,\text{MER}} = 7$ units ($6$ with the H1-C2 subset match).
> > (b) $A_{\min,\text{proc}} = 47.58\ \text{m}^2$ ($A_{\min,\text{total}} = 52.98\ \text{m}^2$ at $U = 0.50\ \text{kW/m}^2\cdot{}^\circ\text{C}$).
> > (c) $\text{TAC} = \$41{,}408/\text{yr}$ at $\Delta T_{\min} = 10^\circ\text{C}$ and $U = 0.20\ \text{kW/m}^2\cdot{}^\circ\text{C}$.

## 4. Heat Exchanger Network Synthesis: The Pinch Design Method (PDM)

Once energy targets are fixed, the engineer must decide which hot stream matches which cold stream, in what sequence, and with what duty. Randomly matching streams from the hot end inward almost always traps you into violating $\Delta T_{\min}$ or crossing the pinch. The **Pinch Design Method (PDM)** *(Linnhoff & Hindmarsh, 1983)* avoids dead ends by working **outward from the Pinch** on a **Grid Diagram**, because the Pinch is the most thermally constrained point in the entire plant.

### The Grid Diagram and Pinch feasibility rules

On a **Grid Diagram**, hot streams run horizontally from **left to right** at the top, cold streams run from **right to left** at the bottom, and a vertical dashed line at the Pinch separates the **Above Pinch** region (left) from the **Below Pinch** region (right). A vertical line linking two circles represents a process-to-process heat exchanger; a single circle marked `H` or `C` represents a utility heater or cooler.

Now think about what happens to the temperature difference $\Delta T = T_h - T_c$ inside a counterflow exchanger whose one end sits directly at the Pinch (where $\Delta T = \Delta T_{\min}$ already):

- **Above the Pinch (moving left, away from the Pinch into hotter temperatures):** Because no cold utility is permitted above the pinch, **every hot stream reaching the pinch must be cooled to $T_{\text{pinch,hot}}$ by a process-to-process match**. For $\Delta T$ to stay $\ge \Delta T_{\min}$ as you move left away from the pinch, the hot stream must rise in temperature at least as fast as the cold stream per kilowatt transferred:
  $$\frac{dT_h}{dH} \ge \frac{dT_c}{dH} \implies \frac{1}{CP_H} \ge \frac{1}{CP_C} \implies CP_H \le CP_C$$
- **Below the Pinch (moving right, away from the Pinch into colder temperatures):** Because no hot utility is permitted below the pinch, **every cold stream reaching the pinch must be heated to $T_{\text{pinch,cold}}$ by a process-to-process match**. For $\Delta T$ to stay $\ge \Delta T_{\min}$ as you move right into colder temperatures, the hot stream must drop *slower* than (or at the same rate as) the cold stream per kilowatt:
  $$\frac{dT_h}{dH} \le \frac{dT_c}{dH} \implies \frac{1}{CP_H} \le \frac{1}{CP_C} \implies CP_H \ge CP_C$$

> [!info] Pinch Design Method feasibility criteria (at the Pinch only)
> | Region | Stream-count rule | $CP$ inequality rule (every pinch match) | Allowed utility |
> | :--- | :---: | :---: | :--- |
> | **Above Pinch** (heat sink) | $N_H \le N_C$ | $CP_H \le CP_C$ | Hot utility (`H`) only |
> | **Below Pinch** (heat source) | $N_H \ge N_C$ | $CP_H \ge CP_C$ | Cold utility (`C`) only |
>
> *(Linnhoff & Hindmarsh, 1983; Kemp, 2nd ed., Ch. 3)*

> [!tip] Quick fact
> The $CP$ inequality rules apply **strictly to matches touching the Pinch**, where $\Delta T$ starts at its floor $\Delta T_{\min}$. Away from the Pinch, temperature driving forces are larger, so matches that violate the $CP$ inequality are allowed as long as both exchanger ends keep $\Delta T \ge \Delta T_{\min}$.

### The Tick-Off Heuristic and stream splitting

Two practical tactics complete the Pinch Design Method *(Kemp, 2nd ed., Ch. 3)*:

1. **Tick-Off Heuristic:** For every feasible match, set its heat load to the maximum possible value, $\dot Q = \min(\Delta H_H, \Delta H_C)$, so at least one stream reaches its target temperature and is completely removed ("ticked off") from the remaining problem. Maximizing match duties keeps the unit count as close as possible to $N_{\min,\text{MER}}$.
2. **Stream Splitting:** If the stream-count rule or the $CP$ inequality rule fails at the Pinch, split a stream into two (or more) parallel branches. Splitting divides the stream's $CP$ across branches ($CP = CP_a + CP_b$) while keeping supply and target temperatures unchanged:
   - Above the pinch: if $N_H > N_C$, split a **cold** stream; if $CP_H > CP_C$, split a **hot** stream (and if that pushes $N_H > N_C$, also split a cold stream).
   - Below the pinch: if $N_C > N_H$, split a **hot** stream; if $CP_C > CP_H$, split a **cold** stream.

![[ht-pinch-04-grid-diagram-mer.webp|480]]
*Figure 4. Synthesized 6-unit Minimum Energy Requirement (MER) Heat Exchanger Network for the 4-stream benchmark at $\Delta T_{\min} = 10^\circ\text{C}$, showing all four process exchangers (E1 to E4), utility heater H ($20\ \text{kW}$), cooler C ($60\ \text{kW}$), and intermediate stream temperatures. (Synthesized via Pinch Design Method)*

> [!example] Worked Example 5: Synthesizing and sizing the 4-stream MER network
> Synthesize a Minimum Energy Requirement (MER) Heat Exchanger Network for the 4-stream benchmark at $\Delta T_{\min} = 10^\circ\text{C}$ (Hot Pinch $90^\circ\text{C}$, Cold Pinch $80^\circ\text{C}$). Then size every exchanger using $U = 0.50\ \text{kW/m}^2\cdot{}^\circ\text{C}$ (steam at $180^\circ\text{C}$, cooling water $15 \to 25^\circ\text{C}$) and compare total network area against the Bath formula target from Example 4.
>
> **Basis:** Pure counterflow shells ($F = 1$); uniform $U = 0.50\ \text{kW/m}^2\cdot{}^\circ\text{C}$; Golden Rules enforced strictly.
>
> **Step 1. Design Above the Pinch ($T_h \ge 90^\circ\text{C}$, $T_c \ge 80^\circ\text{C}$).**
> Active stream duties above the pinch:
> - H1 ($170 \to 90^\circ\text{C}$, $CP = 3.0$): $\Delta H = 240\ \text{kW}$.
> - H2 ($150 \to 90^\circ\text{C}$, $CP = 1.5$): $\Delta H = 90\ \text{kW}$.
> - C1 ($80 \to 135^\circ\text{C}$, $CP = 2.0$): $\Delta H = 110\ \text{kW}$.
> - C2 ($80 \to 140^\circ\text{C}$, $CP = 4.0$): $\Delta H = 240\ \text{kW}$.
>
> Check Pinch rules: $N_H = 2 \le N_C = 2$ (satisfied). Check $CP_H \le CP_C$:
> - H1 ($3.0$) can **only** match C2 ($4.0$), because $3.0 > 2.0$ forbids matching H1 with C1 at the pinch.
> - **Match E1 (H1 with C2):** $\dot Q_{E1} = \min(240, 240) = 240\ \text{kW}$. Both H1 and C2 are ticked off completely.
> - **Match E2 (H2 with C1):** $CP_H = 1.5 \le CP_C = 2.0$ (satisfied). $\dot Q_{E2} = \min(90, 110) = 90\ \text{kW}$. H2 is ticked off; C1 warms from $80^\circ\text{C}$ to $80 + 90/2.0 = 125^\circ\text{C}$.
> - **Heater H (on C1):** Supplies the remaining $110 - 90 = 20\ \text{kW}$ from $125^\circ\text{C}$ to $135^\circ\text{C}$ (matches $\dot Q_{H,\min} = 20\ \text{kW}$).
>
> **Step 2. Design Below the Pinch ($T_h \le 90^\circ\text{C}$, $T_c \le 80^\circ\text{C}$).**
> Active stream duties below the pinch (C2 starts at $80^\circ\text{C}$ and is absent):
> - H1 ($90 \to 60^\circ\text{C}$, $CP = 3.0$): $\Delta H = 90\ \text{kW}$.
> - H2 ($90 \to 30^\circ\text{C}$, $CP = 1.5$): $\Delta H = 90\ \text{kW}$.
> - C1 ($20 \to 80^\circ\text{C}$, $CP = 2.0$): $\Delta H = 120\ \text{kW}$.
>
> Check Pinch rules: $N_H = 2 \ge N_C = 1$ (satisfied). Check $CP_H \ge CP_C$:
> - C1 ($2.0$) can **only** match H1 ($3.0$) at the pinch, because H2 has $CP = 1.5 < 2.0$.
> - **Match E3 (H1 with C1):** $\dot Q_{E3} = \min(90, 120) = 90\ \text{kW}$. H1 is ticked off; C1 enters E3 at $80 - 90/2.0 = 35^\circ\text{C}$.
> - **Match E4 (H2 with C1, away from pinch):** Remaining duties are H2 ($90\ \text{kW}$, $90 \to 30^\circ\text{C}$) and C1 ($30\ \text{kW}$, $20 \to 35^\circ\text{C}$). Set $\dot Q_{E4} = 30\ \text{kW}$; C1 is ticked off and H2 cools from $90^\circ\text{C}$ to $90 - 30/1.5 = 70^\circ\text{C}$. End temperature differences are $90 - 35 = 55^\circ\text{C}$ and $70 - 20 = 50^\circ\text{C}$ (both $\ge 10^\circ\text{C}$).
> - **Cooler C (on H2):** Rejects the remaining $90 - 30 = 60\ \text{kW}$ from $70^\circ\text{C}$ to $30^\circ\text{C}$ (matches $\dot Q_{C,\min} = 60\ \text{kW}$).
>
> **Step 3. Size every exchanger with $\dot Q = U A_s \Delta T_{lm}$ ($U = 0.50\ \text{kW/m}^2\cdot{}^\circ\text{C}$).**
>
> | Unit | Streams | $\dot Q$ ($\text{kW}$) | $\Delta T_1$ ($^\circ\text{C}$) | $\Delta T_2$ ($^\circ\text{C}$) | $\Delta T_{lm}$ ($^\circ\text{C}$) | $A_s = \dot Q/(U\Delta T_{lm})$ ($\text{m}^2$) |
> | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
> | E1 | H1 ($170\to 90$) / C2 ($80\to 140$) | $240$ | $30.0$ | $10.0$ | $18.20$ | $26.37$ |
> | E2 | H2 ($150\to 90$) / C1 ($80\to 125$) | $90$ | $25.0$ | $10.0$ | $16.37$ | $11.00$ |
> | E3 | H1 ($90\to 60$) / C1 ($35\to 80$) | $90$ | $10.0$ | $25.0$ | $16.37$ | $11.00$ |
> | E4 | H2 ($90\to 70$) / C1 ($20\to 35$) | $30$ | $55.0$ | $50.0$ | $52.46$ | $1.14$ |
> | H | Steam ($180$) / C1 ($125\to 135$) | $20$ | $45.0$ | $55.0$ | $49.83$ | $0.80$ |
> | C | H2 ($70\to 30$) / CW ($15\to 25$) | $60$ | $45.0$ | $15.0$ | $27.31$ | $4.39$ |
>
> Summing the four process exchangers gives $A_{\text{proc}} = 49.50\ \text{m}^2$ (just $4.0\%$ above the Bath target of $47.58\ \text{m}^2$), and total area across all six units is $54.70\ \text{m}^2$ ($3.2\%$ above the Bath total of $52.98\ \text{m}^2$).
>
> > [!success] Answer
> > 6-unit MER network (Figure 4): E1 ($240\ \text{kW}$), E2 ($90\ \text{kW}$), E3 ($90\ \text{kW}$), E4 ($30\ \text{kW}$), H ($20\ \text{kW}$), C ($60\ \text{kW}$); $A_{\text{proc}} = 49.50\ \text{m}^2$ ($1.040 \times A_{\min,\text{proc}}$) and $A_{\text{total}} = 54.70\ \text{m}^2$.

> [!example] Worked Example 6: Stream splitting at the Pinch when $CP_H > CP_C$
> Above a process pinch ($T_{\text{pinch,hot}} = 140^\circ\text{C}$, $T_{\text{pinch,cold}} = 130^\circ\text{C}$, $\Delta T_{\min} = 10^\circ\text{C}$), one hot stream and two cold streams are active:
> - H1: $240 \to 140^\circ\text{C}$, $CP = 6.0\ \text{kW/}^\circ\text{C}$ ($\Delta H = 600\ \text{kW}$)
> - C1: $130 \to 220^\circ\text{C}$, $CP = 4.0\ \text{kW/}^\circ\text{C}$ ($\Delta H = 360\ \text{kW}$)
> - C2: $130 \to 210^\circ\text{C}$, $CP = 3.5\ \text{kW/}^\circ\text{C}$ ($\Delta H = 280\ \text{kW}$)
>
> Verify why an unsplit match fails, then design a split-stream above-pinch network that achieves $\dot Q_{H,\min} = 40\ \text{kW}$ with zero $\Delta T_{\min}$ violations.
>
> **Basis:** Above-pinch region only; $CP_H \le CP_C$ required on every match touching the pinch.
>
> **Step 1. Diagnose the Pinch violation.**
> Stream count passes ($N_H = 1 \le N_C = 2$), and the net energy balance gives $\dot Q_{H,\min} = (360 + 280) - 600 = 40\ \text{kW}$. However, $CP_{H1} = 6.0\ \text{kW/}^\circ\text{C}$ exceeds both $CP_{C1} = 4.0$ and $CP_{C2} = 3.5$. Matching unsplit H1 with C1 at the pinch would cool H1 by $360/6.0 = 60^\circ\text{C}$ (so H1 enters at $200^\circ\text{C}$ while C1 leaves at $220^\circ\text{C}$, a $-20^\circ\text{C}$ temperature cross!).
>
> **Step 2. Split H1 into two parallel branches ($H1_a$ and $H1_b$).**
> We need $CP_{H1a} \le 4.0$, $CP_{H1b} \le 3.5$, and $CP_{H1a} + CP_{H1b} = 6.0\ \text{kW/}^\circ\text{C}$ (keeping $N_H = 2 \le N_C = 2$). Choosing the branch split to tick off C1 completely in one match:
> $$CP_{H1a} = \frac{\Delta H_{C1}}{T_{s,H1} - T_{\text{pinch,hot}}} = \frac{360\ \text{kW}}{240 - 140^\circ\text{C}} = 3.6\ \text{kW/}^\circ\text{C} \quad (60\%\ \text{of H1})$$
> $$CP_{H1b} = 6.0 - 3.6 = 2.4\ \text{kW/}^\circ\text{C} \quad (40\%\ \text{of H1})$$
>
> **Step 3. Verify matches and terminal temperature differences.**
> - **Match E1 ($H1_a$ with C1):** $CP_{H1a} = 3.6 \le 4.0$ (feasible). $\dot Q_{E1} = 360\ \text{kW}$; $H1_a$ cools $240 \to 140^\circ\text{C}$, C1 heats $130 \to 220^\circ\text{C}$. End diffs: $\Delta T_1 = 240 - 220 = 20^\circ\text{C}$, $\Delta T_2 = 140 - 130 = 10^\circ\text{C}$.
> - **Match E2 ($H1_b$ with C2):** $CP_{H1b} = 2.4 \le 3.5$ (feasible). $\dot Q_{E2} = (2.4)(100) = 240\ \text{kW}$; $H1_b$ cools $240 \to 140^\circ\text{C}$, C2 heats from $130^\circ\text{C}$ to $130 + 240/3.5 = 198.57^\circ\text{C}$. End diffs: $\Delta T_1 = 240 - 198.57 = 41.43^\circ\text{C}$, $\Delta T_2 = 140 - 130 = 10^\circ\text{C}$.
> - **Heater H (on C2):** Heats C2 from $198.57^\circ\text{C}$ to $210^\circ\text{C}$, $\dot Q_H = (3.5)(210 - 198.57) = 40.0\ \text{kW}$. Both hot branches recombine isothermally at $140^\circ\text{C}$.
>
> > [!success] Answer
> > Split H1 into $60\%$ ($CP = 3.6\ \text{kW/}^\circ\text{C}$) matched with C1 ($360\ \text{kW}$) and $40\%$ ($CP = 2.4\ \text{kW/}^\circ\text{C}$) matched with C2 ($240\ \text{kW}$), plus a $40\ \text{kW}$ heater on C2.

## 5. Network evolution and appropriate placement of thermal equipment

An MER network achieves the theoretical minimum utility bill, but often contains small exchangers (like E4's $30\ \text{kW}$, $1.14\ \text{m}^2$ shell in Example 5) that cost far more in piping, valves, and shell fabrication than the fuel they save. Pinch Analysis also extends beyond heat exchangers to tell engineers where to connect steam turbines, heat pumps, and distillation columns against the plant's background process.

### Network evolution: breaking loops and relaxing utility paths

Whenever an MER network has more units than the overall Euler minimum ($N_{\text{loops}} = N_{\text{MER}} - N_{\min,\text{overall}} > 0$), it contains **heat load loops**. A **heat load loop** is a closed path traced through alternating streams and heat exchangers that returns to its starting point. Shifting a heat load $\Delta \dot Q$ around a loop (adding $\Delta \dot Q$ to alternating units and subtracting $\Delta \dot Q$ from the others) preserves the overall energy balance of every stream.

To eliminate one exchanger and simplify the plant *(Linnhoff & Hindmarsh, 1983; Kemp, 2nd ed., Ch. 3)*:

1. **Identify a loop containing a small exchanger** (in Figure 4, exchangers E2 and E4 both connect H2 and C1, forming a 2-unit loop across the pinch).
2. **Break the loop** by subtracting the smallest exchanger's full duty from itself (eliminating it) and adding that duty to the other exchanger(s) in the loop.
3. **Check every remaining exchanger for $\Delta T < \Delta T_{\min}$.** Because breaking a cross-pinch loop pushes heat across the pinch, one exchanger's cold or hot end often drops below $\Delta T_{\min}$.
4. **Restore $\Delta T_{\min}$ along a utility path.** A **utility path** is an open sequence of streams and exchangers running from a heater (`H`) to a cooler (`C`). Subtracting $\Delta \dot Q_{\text{relax}}$ from the offending exchanger and adding $\Delta \dot Q_{\text{relax}}$ to both `H` and `C` restores $\Delta T_{\min}$ at a calculated energy penalty, letting you weigh the saved capital cost of one shell directly against the extra annual fuel bill.

### Placing heat engines, heat pumps, and columns against the Pinch

The Grand Composite Curve is a thermodynamic map for integrating power cycles and separation units into a plant *(Townsend & Linnhoff, 1983; Smith, 2nd ed., Ch. 18)*:

- **Heat engines (back-pressure steam turbines, gas turbines with HRSG):** Place **entirely above the Pinch** (exhaust supplies process heat above the pinch, turning incremental fuel into shaft work at nearly $100\%$ marginal efficiency because the process absorbs the rejected heat) or **entirely below the Pinch** (converting excess waste heat below the pinch into power). Never place a heat engine across the pinch, because its rejected heat enters a region that already has a heat surplus.
- **Heat pumps and mechanical vapor recompression (MVR):** Place **across the Pinch**. A heat pump absorbs waste heat $\dot Q_{\text{evap}}$ from below the pinch (cutting $\dot Q_{C,\min}$), adds electrical work $W$, and rejects $\dot Q_{\text{cond}} = \dot Q_{\text{evap}} + W$ above the pinch (cutting $\dot Q_{H,\min}$). Placing a heat pump wholly above the pinch converts expensive shaft work into heat at $1{:}1$ equivalence; placing it wholly below the pinch converts shaft work into extra cooling-water load.
- **Distillation columns and evaporators:** Place **wholly above or wholly below the Pinch** (both reboiler and condenser on the same side) so the column borrows heat from the process and returns it at a lower temperature without adding to net site utilities. A column straddling the pinch adds its full reboiler load to $\dot Q_{H,\min}$ and its full condenser load to $\dot Q_{C,\min}$.

> [!tip] Quick fact
> **The Plus-Minus Principle** *(Kemp, 2nd ed., Ch. 6)*: To reduce a plant's minimum energy targets by modifying the process itself (changing reactor pressure, reflux ratio, or feed temperature):
> - **Above the Pinch:** Increase ($+$) hot stream duties or decrease ($-$) cold stream duties to cut $\dot Q_{H,\min}$.
> - **Below the Pinch:** Decrease ($-$) hot stream duties or increase ($+$) cold stream duties to cut $\dot Q_{C,\min}$.
> - **Across the Pinch:** Shifting a hot stream upward across the pinch or a cold stream downward across the pinch reduces **both** $\dot Q_{H,\min}$ and $\dot Q_{C,\min}$.

![[ht-pinch-05-appropriate-placement.webp|480]]
*Figure 5. (a) Appropriate placement of a heat engine (above the pinch) and a heat pump (across the pinch) against the Grand Composite Curve; (b) Evolved 5-unit network for the 4-stream benchmark after breaking the E2-E4 loop and relaxing $7.5\ \text{kW}$ along utility path H-E2-C. (Adapted from Smith, 2nd ed., Ch. 18 and Linnhoff & Hindmarsh, 1983)*

> [!example] Worked Example 7: Loop breaking and utility path relaxation
> Starting from the 6-unit MER network of Example 5 (Figure 4), eliminate the small $30\ \text{kW}$ exchanger E4 by breaking the E2-E4 loop. Identify the resulting $\Delta T_{\min}$ violation and compute the exact path relaxation duty $\Delta \dot Q_{\text{relax}}$ needed to restore $\Delta T_{\min} = 10^\circ\text{C}$.
>
> **Basis:** 6-unit MER network from Example 5; $\Delta T_{\min} = 10^\circ\text{C}$; stream $CP$ values H1 $= 3.0$, H2 $= 1.5$, C1 $= 2.0$, C2 $= 4.0\ \text{kW/}^\circ\text{C}$.
>
> **Step 1. Break the E2-E4 loop.**
> Both E2 ($90\ \text{kW}$, above pinch) and E4 ($30\ \text{kW}$, below pinch) match H2 and C1. Shift $30\ \text{kW}$ from E4 to E2:
> $$\dot Q_{E4,\text{new}} = 30 - 30 = 0\ \text{kW}\ (\text{unit removed}), \qquad \dot Q_{E2,\text{new}} = 90 + 30 = 120\ \text{kW}$$
>
> **Step 2. Recompute intermediate temperatures and check $\Delta T_{\min}$.**
> With E4 gone, C1 enters E3 directly at $20^\circ\text{C}$ and absorbs $90\ \text{kW}$ from H1 ($90 \to 60^\circ\text{C}$):
> $$T_{C1,\text{out,E3}} = 20^\circ\text{C} + \frac{90\ \text{kW}}{2.0\ \text{kW/}^\circ\text{C}} = 65.0^\circ\text{C}$$
> Check E3 ends: $90 - 65 = 25^\circ\text{C}$ and $60 - 20 = 40^\circ\text{C}$ (both $\ge 10^\circ\text{C}$, feasible).
> Next, C1 enters E2 at $65.0^\circ\text{C}$ and absorbs $120\ \text{kW}$ to reach $65.0 + 120/2.0 = 125.0^\circ\text{C}$, while H2 cools from $150^\circ\text{C}$ to $150 - 120/1.5 = 70.0^\circ\text{C}$. Check E2 ends:
> $$\Delta T_{\text{hot,E2}} = 150.0 - 125.0 = 25.0^\circ\text{C}, \qquad \Delta T_{\text{cold,E2}} = 70.0 - 65.0 = 5.0^\circ\text{C} < 10.0^\circ\text{C}$$
> Breaking the loop violated $\Delta T_{\min}$ at the cold end of E2 by $5.0^\circ\text{C}$.
>
> **Step 3. Relax along utility path $\text{H} \to \text{C1} \to \text{E2} \to \text{H2} \to \text{C}$.**
> Because C1 enters E2 at a fixed $65.0^\circ\text{C}$ (set by E3), restoring $\Delta T_{\text{cold,E2}} = 10.0^\circ\text{C}$ requires raising $T_{H2,\text{out,E2}}$ from $70.0^\circ\text{C}$ to $75.0^\circ\text{C}$:
> $$\Delta \dot Q_{\text{relax}} = CP_{H2}\,(75.0 - 70.0^\circ\text{C}) = (1.5\ \text{kW/}^\circ\text{C})(5.0^\circ\text{C}) = 7.5\ \text{kW}$$
> Update the duties along the utility path (Figure 5b):
> $$\dot Q_{E2} = 120.0 - 7.5 = 112.5\ \text{kW}$$
> $$\dot Q_H = 20.0 + 7.5 = 27.5\ \text{kW}, \qquad \dot Q_C = 60.0 + 7.5 = 67.5\ \text{kW}$$
> *(Check C1 exit from E2: $65.0 + 112.5/2.0 = 121.25^\circ\text{C}$; Heater H duty $= 2.0(135 - 121.25) = 27.5\ \text{kW}$; E2 hot end $= 150 - 121.25 = 28.75^\circ\text{C}$, cold end $= 75.0 - 65.0 = 10.0^\circ\text{C}$.)*
>
> > [!success] Answer
> > Eliminating E4 drops E2's cold-end approach to $5.0^\circ\text{C}$. Relaxing $\Delta \dot Q_{\text{relax}} = 7.5\ \text{kW}$ along utility path H-E2-C restores $\Delta T_{\min} = 10.0^\circ\text{C}$ in a 5-unit network with $\dot Q_{E2} = 112.5\ \text{kW}$, $\dot Q_H = 27.5\ \text{kW}$, and $\dot Q_C = 67.5\ \text{kW}$.

## 6. Self-checks

Try each problem on scratch paper before opening the folded answer.

> [!question]- Self-check 1: Cross-pinch penalty
> A chemical process has minimum utility targets $\dot Q_{H,\min} = 150\ \text{kW}$ and $\dot Q_{C,\min} = 220\ \text{kW}$. During a plant audit, you discover an existing heat exchanger transfers $35\ \text{kW}$ from a hot stream above the pinch to a cold stream below the pinch. What are the actual minimum achievable hot and cold utility loads if that exchanger stays in service?
>
> > [!success]- Answer
> > By Golden Rule 1, every kilowatt crossing the pinch increases both hot and cold utility one-for-one: $\dot Q_H = 150 + 35 = 185\ \text{kW}$ and $\dot Q_C = 220 + 35 = 255\ \text{kW}$.

> [!question]- Self-check 2: Shifted temperatures in the PTA
> A process uses $\Delta T_{\min} = 20^\circ\text{C}$. A hot stream cools from $180^\circ\text{C}$ to $80^\circ\text{C}$ and a cold stream heats from $50^\circ\text{C}$ to $160^\circ\text{C}$. Write the shifted supply and target temperatures for both streams.
>
> > [!success]- Answer
> > With $\Delta T_{\min}/2 = 10^\circ\text{C}$, hot temperatures shift down and cold temperatures shift up: Hot stream $= 170^\circ\text{C}^* \to 70^\circ\text{C}^*$; Cold stream $= 60^\circ\text{C}^* \to 170^\circ\text{C}^*$.

> [!question]- Self-check 3: Euler unit bounds and loop count
> A process has 5 streams (3 hot, 2 cold) plus 1 hot utility and 1 cold utility. Above the pinch, 2 hot streams, 2 cold streams, and the hot utility are active. Below the pinch, 3 hot streams, 1 cold stream, and the cold utility are active. Assuming no subset matches, find $N_{\min,\text{overall}}$, $N_{\min,\text{MER}}$, and the number of heat load loops.
>
> > [!success]- Answer
> > Overall: $N_{\min,\text{overall}} = (5 + 2) - 1 = 6$ units.
> > MER split at pinch: $N_{\min,\text{above}} = (2 + 2 + 1) - 1 = 4$; $N_{\min,\text{below}} = (3 + 1 + 1) - 1 = 4$; so $N_{\min,\text{MER}} = 4 + 4 = 8$ units.
> > Number of loops: $N_{\text{loops}} = 8 - 6 = 2$ loops.

> [!question]- Self-check 4: Pinch $CP$ inequality check below the Pinch
> Immediately below a process pinch, two hot streams H1 ($CP = 2.5\ \text{kW/}^\circ\text{C}$) and H2 ($CP = 4.5\ \text{kW/}^\circ\text{C}$) are available to match cold stream C1 ($CP = 3.2\ \text{kW/}^\circ\text{C}$). Which hot stream can legally match C1 at the pinch without splitting, and why?
>
> > [!success]- Answer
> > Below the pinch, feasibility requires $CP_H \ge CP_C$. **H2** ($4.5 \ge 3.2$) is feasible because moving toward colder temperatures widens $\Delta T$ above $\Delta T_{\min}$. Matching H1 ($2.5 < 3.2$) with C1 at the pinch causes $T_h$ to fall faster than $T_c$, immediately violating $\Delta T_{\min}$ unless C1 is split.

> [!question]- Self-check 5: Bath formula with unequal film coefficients
> One vertical enthalpy interval of a composite curve transfers $\dot Q = 300\ \text{kW}$ from a single hot stream ($140^\circ\text{C} \to 100^\circ\text{C}$, $h_h = 1.2\ \text{kW/m}^2\cdot{}^\circ\text{C}$) to a single cold stream ($90^\circ\text{C} \to 120^\circ\text{C}$, $h_c = 0.8\ \text{kW/m}^2\cdot{}^\circ\text{C}$). Compute the Bath formula minimum surface area for this interval.
>
> > [!success]- Answer
> > End diffs: $\Delta T_1 = 140 - 120 = 20^\circ\text{C}$, $\Delta T_2 = 100 - 90 = 10^\circ\text{C}$.
> > $\Delta T_{lm} = (20 - 10)/\ln(20/10) = 14.43^\circ\text{C}$.
> > $A_{\min} = \dfrac{1}{14.43}\left(\dfrac{300}{1.2} + \dfrac{300}{0.8}\right) = \dfrac{250 + 375}{14.43} = 43.32\ \text{m}^2$.
> > *(Check: $U = (1/1.2 + 1/0.8)^{-1} = 0.48\ \text{kW/m}^2\cdot{}^\circ\text{C}$, giving $A = 300 / (0.48 \times 14.43) = 43.32\ \text{m}^2$.)*

> [!question]- Self-check 6: Appropriate placement of a heat pump
> A heat pump with heating coefficient of performance $\text{COP}_{\text{HP}} = \dot Q_{\text{cond}} / W = 4.0$ is placed across a process pinch and absorbs $\dot Q_{\text{evap}} = 120\ \text{kW}$ from below the pinch. How much electrical power $W$ does it consume, and by how much do $\dot Q_{H,\min}$ and $\dot Q_{C,\min}$ drop?
>
> > [!success]- Answer
> > Since $\dot Q_{\text{cond}} = \dot Q_{\text{evap}} + W$ and $\dot Q_{\text{cond}} = 4.0\,W$, we have $4.0\,W = 120 + W \implies W = 40.0\ \text{kW}$ and $\dot Q_{\text{cond}} = 160.0\ \text{kW}$. Cold utility drops by $120\ \text{kW}$ and hot utility drops by $160\ \text{kW}$ for only $40\ \text{kW}$ of shaft work.

> [!question]- Self-check 7: Recognizing a threshold problem
> A two-stream process has H1 ($160 \to 80^\circ\text{C}$, $CP = 4.0\ \text{kW/}^\circ\text{C}$) and C1 ($40 \to 120^\circ\text{C}$, $CP = 2.0\ \text{kW/}^\circ\text{C}$) with $\Delta T_{\min} = 10^\circ\text{C}$. Run the PTA cascade and state $\dot Q_{H,\min}$, $\dot Q_{C,\min}$, and the problem type.
>
> > [!success]- Answer
> > Shifted temperatures: H1 $155 \to 75^\circ\text{C}^*$; C1 $45 \to 125^\circ\text{C}^*$.
> > Intervals: $155\to 125$ ($\Delta H_1 = +120\ \text{kW}$), $125\to 75$ ($\Delta H_2 = +100\ \text{kW}$), $75\to 45$ ($\Delta H_3 = -60\ \text{kW}$).
> > Infeasible cascade: $0 \to 120 \to 220 \to 160\ \text{kW}$. No entry is negative, so $\dot Q_{H,\min} = 0\ \text{kW}$ and $\dot Q_{C,\min} = 160\ \text{kW}$. This is a **threshold problem** needing only cold utility.

## Board-Exam Solving Guide (Under 3 Minutes)

Although Pinch Analysis is an optional advanced topic outside the core PRC board syllabus, its five core calculation patterns appear regularly in process-integration quizzes, plant energy-audit problems, and graduate heat-transfer exams.

1. **Problem Table Algorithm (PTA) energy targets**
   - **Spot it:** Stream table with $T_s, T_t, CP$, and a specified $\Delta T_{\min}$, asking for $\dot Q_{H,\min}$, $\dot Q_{C,\min}$, or the Pinch temperature.
   - **3-Minute Steps:** (1) Shift hot down by $\Delta T_{\min}/2$ and cold up by $\Delta T_{\min}/2$. (2) Sort unique $T^*$ high to low. (3) Compute $\Delta H_i = (\sum CP_H - \sum CP_C)\Delta T^*$ per interval. (4) Accumulate from $0$; take $|\min R^{\text{inf}}|$ as $\dot Q_{H,\min}$, add it to the bottom entry to get $\dot Q_{C,\min}$, and locate $R = 0$ as $T^*_{\text{pinch}}$.
   - **Traps & conventions:** Never forget to unshift $T^*_{\text{pinch}}$ back to actual temperatures ($+ \Delta T_{\min}/2$ for hot, $- \Delta T_{\min}/2$ for cold).
   - **Sanity check:** Verify overall first-law balance: $\sum \Delta H_H + \dot Q_{H,\min} = \sum \Delta H_C + \dot Q_{C,\min}$.

2. **Cross-pinch penalty and utility balance**
   - **Spot it:** Given $\dot Q_{H,\min}, \dot Q_{C,\min}$, and an exchanger transferring $\dot Q_{\text{cross}}$ across the pinch (or hot utility below / cold utility above the pinch).
   - **3-Minute Steps:** Add $\dot Q_{\text{cross}}$ to **both** $\dot Q_{H,\min}$ and $\dot Q_{C,\min}$.
   - **Traps & conventions:** Do not subtract $\dot Q_{\text{cross}}$ from either utility; a pinch violation always penalizes both sides equally.
   - **Sanity check:** $\dot Q_H - \dot Q_C$ must still equal $\sum \Delta H_C - \sum \Delta H_H$.

3. **Pinch matching ($CP$ rule and stream splitting)**
   - **Spot it:** Asked which streams can match at the pinch, or whether a stream must be split.
   - **3-Minute Steps:** (1) Identify side of pinch. (2) Above pinch: check $N_H \le N_C$ and $CP_H \le CP_C$. Below pinch: check $N_H \ge N_C$ and $CP_H \ge CP_C$. (3) If violated, split the larger-$CP$ stream (hot above pinch, cold below pinch).
   - **Traps & conventions:** Do not apply the $CP$ inequality to exchangers away from the pinch.
   - **Sanity check:** Recompute the non-pinch end $\Delta T$; it must be $\ge \Delta T_{\min}$.

4. **Euler minimum units and Bath formula area**
   - **Spot it:** Asked for $N_{\min}$, $N_{\min,\text{MER}}$, loop count, or minimum surface area $A_{\min}$ from composite-curve intervals.
   - **3-Minute Steps:** (1) Count active streams plus utilities on each side of the pinch; subtract 1 per region for $N_{\min,\text{MER}}$ and subtract 1 overall for $N_{\min,\text{overall}}$. (2) For each vertical enthalpy interval, compute $\Delta T_{lm,k}$ and sum $\dot Q_k / (U \Delta T_{lm,k})$ (or $\sum \dot Q/h$ divided by $\Delta T_{lm,k}$).
   - **Traps & conventions:** Count utilities as streams in Euler's formula, and remember that a stream crossing the pinch is counted once on each side.
   - **Sanity check:** $N_{\min,\text{MER}} \ge N_{\min,\text{overall}}$, and actual MER area is normally $1.00$ to $1.10 \times A_{\min}$.

5. **Appropriate placement (heat engine vs. heat pump)**
   - **Spot it:** Conceptual or numerical question placing a turbine, heat pump, or distillation column relative to the pinch.
   - **3-Minute Steps:** Heat engine or distillation column goes **wholly above** or **wholly below** the pinch. Heat pump goes **across** the pinch (evaporator below, condenser above).
   - **Traps & conventions:** Do not swap the heat-engine and heat-pump rules; they are exact opposites.
   - **Sanity check:** For a heat pump across the pinch, $\Delta \dot Q_H = \dot Q_{\text{cond}} = \dot Q_{\text{evap}} + W > \Delta \dot Q_C = \dot Q_{\text{evap}}$.

## Appendix A. Formula sheet

| Quantity | Formula | Key condition / units |
| :--- | :--- | :--- |
| Heat capacity flowrate | $CP = \dot m c_p$ | $\text{kW/}^\circ\text{C}$ or $\text{kW/K}$; slope on $T$-$H$ plot is $1/CP$ |
| Stream enthalpy change | $\Delta H = CP\,|T_s - T_t|$ | $\text{kW}$ (hot: $T_s > T_t$; cold: $T_t > T_s$) |
| Shifted temperatures (PTA) | $T^*_{\text{hot}} = T_{\text{hot}} - \dfrac{\Delta T_{\min}}{2}, \quad T^*_{\text{cold}} = T_{\text{cold}} + \dfrac{\Delta T_{\min}}{2}$ | $^\circ\text{C}^*$; guarantees $T_h - T_c \ge \Delta T_{\min}$ |
| Interval heat balance (surplus-positive) | $\Delta H_i = \left(\sum CP_H - \sum CP_C\right)_i (T^*_{i-1} - T^*_i)$ | $\text{kW}$; $+ =$ surplus, $- =$ deficit |
| Feasible heat cascade | $R_i = R_i^{\text{inf}} + \dot Q_{H,\min}, \quad \dot Q_{H,\min} = \max(0, -\min R_i^{\text{inf}})$ | $\dot Q_{C,\min} = R_n$; Pinch where $R_i = 0$ |
| Actual pinch temperatures | $T_{\text{pinch,hot}} = T^*_{\text{pinch}} + \dfrac{\Delta T_{\min}}{2}, \quad T_{\text{pinch,cold}} = T^*_{\text{pinch}} - \dfrac{\Delta T_{\min}}{2}$ | $T_{\text{pinch,hot}} - T_{\text{pinch,cold}} = \Delta T_{\min}$ |
| Cross-pinch utility penalty | $\dot Q_H = \dot Q_{H,\min} + \dot Q_{\text{cross}}, \quad \dot Q_C = \dot Q_{C,\min} + \dot Q_{\text{cross}}$ | Golden Rule 1 ($\text{kW}$) |
| Overall plant energy balance | $\sum \Delta H_H + \dot Q_{H,\min} = \sum \Delta H_C + \dot Q_{C,\min}$ | First-law check ($\text{kW}$) |
| Minimum units (Euler) | $N_{\min} = N_S - N_{\text{comp}}, \quad N_{\min,\text{MER}} = (N_{S,\text{above}} - 1) + (N_{S,\text{below}} - 1)$ | $N_S$ includes process streams + utilities |
| Number of heat load loops | $N_{\text{loops}} = N_{\min,\text{MER}} - N_{\min,\text{overall}}$ | Loops eliminated during network evolution |
| Bath formula (minimum area) | $A_{\min} = \sum_{k=1}^K \dfrac{1}{\Delta T_{lm,k}} \left(\sum_{i \in H_k} \dfrac{\dot Q_{i,k}}{h_i} + \sum_{j \in C_k} \dfrac{\dot Q_{j,k}}{h_j}\right)$ | Reduces to $\sum \dot Q_k / (U \Delta T_{lm,k})$ for uniform $U$ |
| Annualization factor & TAC | $\text{AF} = \dfrac{i(1+i)^n}{(1+i)^n - 1}, \quad \text{TAC} = C_{\text{energy}} + \text{AF}\cdot C_{\text{capital}}$ | $\text{USD/yr}$; locates $\Delta T_{\min,\text{opt}}$ |
| Pinch $CP$ rules (at Pinch) | Above: $N_H \le N_C$ and $CP_H \le CP_C$; Below: $N_H \ge N_C$ and $CP_H \ge CP_C$ | Applies only to matches touching the Pinch |
| Heat pump across Pinch | $\dot Q_{\text{cond}} = \dot Q_{\text{evap}} + W, \quad \text{COP}_{\text{HP}} = \dfrac{\dot Q_{\text{cond}}}{W}$ | Cuts $\dot Q_C$ by $\dot Q_{\text{evap}}$ and $\dot Q_H$ by $\dot Q_{\text{cond}}$ |

## Appendix B. Board traps

1. **Shifting hot and cold temperatures in the wrong direction:** Hot streams always shift *down* ($-\Delta T_{\min}/2$) and cold streams always shift *up* ($+\Delta T_{\min}/2$). Reversing the signs artificially widens the approach temperature by $2\Delta T_{\min}$ and gives impossible targets.
2. **Reporting the shifted temperature $T^*_{\text{pinch}}$ as the actual pinch temperature:** Always state both actual pinch temperatures ($T^* + \Delta T_{\min}/2$ for hot, $T^* - \Delta T_{\min}/2$ for cold).
3. **Flipping the Above-Pinch and Below-Pinch $CP$ inequalities:** Above the pinch requires $CP_H \le CP_C$; below the pinch requires $CP_H \ge CP_C$. If in doubt, check $\Delta T$ at the far end of the exchanger.
4. **Enforcing the $CP$ inequality away from the Pinch:** Only matches touching the pinch are bound by the $CP$ rule. Exchanger E4 in Example 5 has $CP_H = 1.5 < CP_C = 2.0$ below the pinch and is completely feasible because its approach temperatures are $55^\circ\text{C}$ and $50^\circ\text{C}$.
5. **Forgetting utility streams in Euler's unit-count formula:** $N_S$ counts every process stream **plus** each distinct utility level (steam, cooling water, refrigerant). Omitting utilities undercounts $N_{\min}$ by 2.
6. **Including utility streams in the PTA stream table:** Utilities are outputs of the PTA, never inputs. Including steam or cooling water inside the PTA table destroys the energy target.
7. **Confusing the Grand Composite Curve with the Composite Curves:** The horizontal span of the GCC does **not** equal total heat recovery $\dot Q_{\text{rec}}$; it represents only the *net residual* heat flow after internal horizontal recovery within each temperature interval.
8. **Assuming heat transfer across the pinch only wastes one utility:** By energy conservation, moving $\dot Q_{\text{cross}}$ across the pinch adds $\dot Q_{\text{cross}}$ to **both** $\dot Q_H$ and $\dot Q_C$.
9. **Placing a heat pump wholly above or wholly below the pinch:** A heat pump saves fuel only when it pumps heat *across* the pinch. Placed above the pinch, it simply trades shaft work for steam 1-for-1.
10. **Placing a heat engine across the pinch:** A turbine rejecting exhaust heat below the pinch forces cooling water to remove that exhaust heat and gives no integration advantage over a standalone power plant.
11. **Ignoring $\Delta T_{\min}$ violations after breaking a loop:** Breaking a loop always reduces unit count by 1, but nearly always creates a $\Delta T < \Delta T_{\min}$ pinch violation that must be restored via utility path relaxation.
12. **Mixing $\text{W/m}^2\cdot{}^\circ\text{C}$ and $\text{kW/}^\circ\text{C}$ in the Bath formula:** Keep $\dot Q_k$ in $\text{kW}$ with $U$ and $h$ in $\text{kW/m}^2\cdot{}^\circ\text{C}$, or convert both to watts before dividing.

## Appendix C. Source index

### Topic-to-source mapping

| Pack section | Authoritative engineering references | Worked examples / tables |
| :--- | :--- | :--- |
| Section 1 (Data extraction, Composite Curves, Golden Rules) | Kemp 2e Ch. 1–2 & Ch. 4; Linnhoff March (1998) Ch. 2; Smith 2e Ch. 15 | Ex. 1 (4-stream benchmark adapted from Kemp 2e Ch. 2); Typical $\Delta T_{\min}$ table (Kemp Table 2.2) |
| Section 2 (PTA, threshold problems, GCC, multi-level utilities) | Linnhoff & Flower (1978); Kemp 2e Ch. 2; Smith 2e Ch. 16–17 | Ex. 2 (PTA on 4-stream benchmark); Ex. 3 (GCC steam/CW levels & cross-pinch penalty) |
| Section 3 (Euler units, Bath formula, supertargeting) | Townsend & Linnhoff (1984); Linnhoff & Ahmad (1990); Smith 2e Ch. 16 | Ex. 4 (Euler units, Bath area, TAC at $U = 0.20\ \text{kW/m}^2\cdot{}^\circ\text{C}$) |
| Section 4 (Pinch Design Method, $CP$ rules, stream splitting) | Linnhoff & Hindmarsh (1983); Kemp 2e Ch. 3; Smith 2e Ch. 17 | Ex. 5 (6-unit MER network synthesis & LMTD sizing); Ex. 6 (Above-pinch stream splitting) |
| Section 5 (Loops, paths, appropriate placement, Plus-Minus) | Linnhoff & Hindmarsh (1983); Townsend & Linnhoff (1983); Kemp 2e Ch. 3 & Ch. 6; Smith 2e Ch. 18–19; Klemeš (2013) | Ex. 7 (Loop breaking & utility path relaxation on 4-stream MER network) |

### Figure specifications

| Filename | Section | Content |
| :--- | :--- | :--- |
| `ht-pinch-01-composite-curves.webp` | Section 1 | Hot and Cold Composite Curves for the 4-stream benchmark at $\Delta T_{\min} = 10^\circ\text{C}$ showing $\dot Q_{C,\min} = 60\ \text{kW}$, $\dot Q_{\text{rec}} = 450\ \text{kW}$, $\dot Q_{H,\min} = 20\ \text{kW}$, and the Pinch ($90^\circ\text{C}/80^\circ\text{C}$) |
| `ht-pinch-02-pta-and-gcc.webp` | Section 2 | Two-panel figure: (a) Feasible Problem Table heat cascade with Pinch at $85^\circ\text{C}^*$; (b) Grand Composite Curve showing upper/lower heat pockets and LP steam placement at $115^\circ\text{C}^*$ |
| `ht-pinch-03-supertargeting-tradeoff.webp` | Section 3 | Supertargeting curves (Energy Cost, Annualized Capital Cost, and Total Annualized Cost vs. $\Delta T_{\min}$) for the 4-stream process at $U = 0.20\ \text{kW/m}^2\cdot{}^\circ\text{C}$ marking $\Delta T_{\min,\text{opt}} \approx 14^\circ\text{C}$ |
| `ht-pinch-04-grid-diagram-mer.webp` | Section 4 | Grid Diagram of the synthesized 6-unit MER Heat Exchanger Network (E1–E4, H, C) with Above/Below Pinch regions, $CP$ labels, duties, and intermediate temperatures |
| `ht-pinch-05-appropriate-placement.webp` | Section 5 | Two-panel schematic: (a) Appropriate placement of a heat engine (above pinch) and heat pump (across pinch) against the GCC; (b) Evolved 5-unit network after breaking E2-E4 loop and relaxing $7.5\ \text{kW}$ along utility path H-E2-C |
