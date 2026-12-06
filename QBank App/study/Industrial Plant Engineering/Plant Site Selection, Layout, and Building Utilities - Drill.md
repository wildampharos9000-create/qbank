---
type: drill-set
generated: drill_to_md
drill: ipe-plant-layout
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE Roadmap 11.1 Plant Site Selection, Layout, and Building Utilities"
companion: "[[Plant Site Selection, Layout, and Building Utilities]]"
tags:
  - drill
---
# Plant Site Selection, Layout, and Building Utilities - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Plant Site Selection, Layout, and Building Utilities]].

## Formulas from memory

> [!question]- IPLF1. Weighted factor-rating site score
> $S_j = \sum_{i=1}^{m} w_i R_{ij}$, where $\sum w_i = 1$

> [!question]- IPLF2. Locational cost-volume total cost and crossover volume
> $TC_j = F_j + v_j Q$; crossover $Q^*_{AB} = \dfrac{F_B - F_A}{v_A - v_B}$

> [!question]- IPLF3. Center-of-gravity location coordinates
> $\bar{x} = \dfrac{\sum d_{ix} Q_i}{\sum Q_i},\quad \bar{y} = \dfrac{\sum d_{iy} Q_i}{\sum Q_i}$

> [!question]- IPLF4. Rectilinear distance and load-distance layout score
> $d_{ij} = |x_i - x_j| + |y_i - y_j|$; $LD = \sum_i \sum_j W_{ij} d_{ij}$

> [!question]- IPLF5. Effective overhead crane hook-coverage span
> $W_{\text{eff}} = W_{\text{bay}} - 2 c_{\text{hook}}$ (symmetric hook approaches)

> [!question]- IPLF6. Equipment bay depth with shell-and-tube bundle pulling
> $D_{\text{bay}} = c_{\text{rear}} + L_{\text{shell}} + (L_{\text{tube}} + c_{\text{buf}})$

> [!question]- IPLF7. Screened water intake gross area and clogged through-screen velocity
> $A_{\text{gross}} = \dfrac{Q}{v_a}$; $v_{\text{thru}} = \dfrac{Q}{A_{\text{gross}}\,\varepsilon_{\text{open}}(1 - f_{\text{clog}})}$

> [!question]- IPLF8. Well drawdown
> $DD = \text{PWL} - \text{SWL}$ (pumping water level minus static water level)

> [!question]- IPLF9. Hydropneumatic tank volume (precharged vs. unprecharged)
> Precharged: $V_{\text{tank}} = \dfrac{V_w P_2}{P_2 - P_1}$; unprecharged: $V_{\text{tank}} = \dfrac{V_w P_1 P_2}{P_0(P_2 - P_1)}$ (all $P$ absolute)

> [!question]- IPLF10. PSME Code pneumatic tank design pressure
> $P_{\text{design}} = 2 \times \text{TDP}_{\max}$ (twice the maximum total dynamic pressure)


## Problems with fresh numbers

### IPLN1

A candidate plant site is rated out of 100 on five factors: Utilities & Water (95, weight 0.30), Logistics (78, weight 0.25), Zoning & Flood Safety (92, weight 0.20), Skilled Labor (75, weight 0.15), and Effluent & Land Cost (76, weight 0.10).

> [!question]- Part 1. Compute the weighted factor-rating score.
> **Hint**
>
> $S = \sum w_i R_i$
>
> **Work**
>
> $S = 0.30(95) + 0.25(78) + 0.20(92) + 0.15(75) + 0.10(76) = 85.25$
>
> **Answer:** $S = 85.25$ pts

### IPLN2

Site 1 has an annual fixed cost of PHP 1800000 and variable cost of PHP 80/unit. Site 2 has an annual fixed cost of PHP 2400000 and variable cost of PHP 60/unit. Expected output is 40000 units/yr.

> [!question]- Part 1. Find the breakeven crossover volume between Site 1 and Site 2.
> **Hint**
>
> $Q^* = (F_2 - F_1)/(v_1 - v_2)$
>
> **Work**
>
> $Q^* = (2400000 - 1800000)/(80 - 60) = 30,000$ units/yr
>
> **Answer:** $Q* = 30,000$ units/yr

> [!question]- Part 2. Find the lower annual total cost at 40000 units/yr.
> **Hint**
>
> $TC = F + vQ$ for each site; take the minimum.
>
> **Work**
>
> $TC_1 = 5,000,000$ PHP; $TC_2 = 4,800,000$ PHP; lower = 4,800,000 PHP/yr
>
> **Answer:** $TC_min = 4,800,000$ PHP/yr

### IPLN3

Four departments (R, M, A, S) occupy a 2 x 2 grid with bay pitches 10 m horizontally and 12 m vertically. Daily rectilinear trips are R->M: 40, R->A: 5, M->A: 45, M->S: 8, A->M: 10, A->S: 40. Layout 1 puts R(NW), A(NE), S(SW), M(SE); Layout 2 puts R(NW), M(NE), A(SE), S(SW).

> [!question]- Part 1. Compute the total load-distance for Layout 1.
> **Hint**
>
> Adjacent horizontal = 10 m, vertical = 12 m, diagonal = 10 + 12 m.
>
> **Work**
>
> $LD_1 = 40(22) + 5(10) + 45(12) + 8(10) + 10(12) + 40(22) = 2,550$ trip-m/day
>
> **Answer:** $LD_1 = 2,550$ trip-m/day

> [!question]- Part 2. Compute the daily travel savings achieved by switching to Layout 2.
> **Hint**
>
> Compute $LD_2$ and subtract from $LD_1$.
>
> **Work**
>
> $LD_2 = 1,746$ trip-m/day; savings $= 2,550 - 1,746 = 804$ trip-m/day
>
> **Answer:** $Savings = 804.0$ trip-m/day

### IPLN4

A utility bay (16 m wide) houses heat exchangers of shell length 4.8 m and tube length 3.6 m with 1 m rear wall clearance and 0.6 m tube-pulling buffer. An EOT crane has symmetric hook approach 0.9 m, girder depth 0.9 m, hoist headroom 1.3 m, sling height 1 m, and lift clearance 0.5 m over a 2.4 m tall boiler.

> [!question]- Part 1. Find the required bay depth and total floor area.
> **Hint**
>
> $D_{\text{bay}} = c_{\text{rear}} + L_s + L_{\text{tube}} + c_{\text{buf}}$
>
> **Work**
>
> $D_{\text{bay}} = 1 + 4.8 + 3.6 + 0.6 = 10.00$ m; $A = 16 \times 10.00 = 160.0$ m²
>
> **Answer:** $D_bay = 10.00$ m; $A_bay = 160.0$ m²

> [!question]- Part 2. Find the effective crane hook span and minimum roof truss height.
> **Hint**
>
> $W_{\text{eff}} = W_{\text{bay}} - 2 c_{\text{hook}}$; $H_{\text{truss}}$ sums the vertical stack.
>
> **Work**
>
> $W_{\text{eff}} = 16 - 2(0.9) = 14.20$ m; $H_{\text{truss}} = 6.10$ m
>
> **Answer:** $W_eff = 14.20$ m; $H_truss = 6.100$ m

### IPLN5

A screened surface water intake supplies 1.8 m³/s to a concrete wet pit at a design approach velocity of 0.2 m/s and low-water submerged screen height 2 m. The traveling screen has clean open-area ratio 0.68 and a design clogging allowance of 0.25 (fraction).

> [!question]- Part 1. Find the required gross screen width.
> **Hint**
>
> $A_{\text{gross}} = Q/v_a$, then $B = A_{\text{gross}}/d_{\text{sub}}$
>
> **Work**
>
> $A_{\text{gross}} = 1.8/0.2 = 9.00$ m²; $B = 9.00/2 = 4.50$ m
>
> **Answer:** $B = 4.500$ m

> [!question]- Part 2. Find the clogged through-screen velocity.
> **Hint**
>
> $v_{\text{thru}} = Q / [A_{\text{gross}}\,\varepsilon\,(1 - f_{\text{clog}})]$
>
> **Work**
>
> $v_{\text{thru}} = 1.8 / (9.00 \times 0.68 \times (1 - 0.25)) = 0.392$ m/s
>
> **Answer:** $v_thru = 0.3922$ m/s

### IPLN6

A building hydropneumatic booster system uses a precharged diaphragm tank delivering 450 L per cycle between cut-in gauge pressure 310 kPa and cut-out (max TDP) gauge pressure 450 kPa ($P_{\text{atm}} = 101.325$ kPa).

> [!question]- Part 1. Compute the required precharged tank volume in liters.
> **Hint**
>
> Convert gauge pressures to absolute first: $V_{\text{tank}} = V_w P_2 / (P_2 - P_1)$
>
> **Work**
>
> $P_1 = 411.325$ kPa, $P_2 = 551.325$ kPa; $V_{\text{tank}} = 450(551.325)/(140) = 1,772.1$ L
>
> **Answer:** $V_tank = 1,772.1$ L

> [!question]- Part 2. Find the minimum PSME Code design pressure of the pneumatic vessel (kPa gauge).
> **Hint**
>
> $P_{\text{design}} = 2 \times \text{TDP}_{\max}$
>
> **Work**
>
> $P_{\text{design}} = 2 \times 450 = 900$ kPa gauge
>
> **Answer:** $P_design = 900.0$ kPa gauge


## Terms

> [!question]- IPLT1. Wet pit
> A timber, concrete, or masonry enclosure with a screened inlet kept partially filled with water by an open body of water such as a pond, lake, or stream.

> [!question]- IPLT2. Trash rack
> A grid or screen composed of parallel steel bars installed at a water intake to catch floating debris such as leaves, branches, and logs.

> [!question]- IPLT3. Aquifer
> An underground geological formation containing sufficient saturated permeable material to yield significant quantities of water.

> [!question]- IPLT4. Specific yield
> The volume of water that drains freely under gravity from a unit volume of a saturated aquifer.

> [!question]- IPLT5. Drawdown (well pumping)
> The vertical difference between the pumping water level (PWL) and the static water level (SWL).

> [!question]- IPLT6. Process (functional) layout
> A plant layout that groups machines performing similar functions (lathe, milling, welding bays) for low-to-medium volume, high-variety production.

> [!question]- IPLT7. Cellular (Group Technology) layout
> A layout that groups dissimilar machines into compact cells dedicated to part families sharing similar geometry or routing.

> [!question]- IPLT8. Muther's REL chart
> An activity relationship matrix in Systematic Layout Planning rating pairwise department closeness on the A-E-I-O-U-X scale with reason codes.

> [!question]- IPLT9. Overhead crane hook approach
> The minimum horizontal distance from the crane runway wall or rail centerline to the closest position the hoist hook can reach.

> [!question]- IPLT10. Microscreening (wastewater)
> Fine mechanical screening used in waste treatment to remove suspended algae from stabilization pond effluents.


## Theory check

> [!question]- IPLC1. Where do weight-losing vs. weight-gaining plants locate relative to raw materials and markets?
> Weight-losing plants (ore smelting, cane sugar, clinker) locate near raw materials; weight-gaining or fragile-product plants (bottling, ice) locate near markets.

> [!question]- IPLC2. What are the five ASME standard flow-process-chart symbols?
> Circle (Operation), Arrow (Transportation), Square (Inspection), D-shape (Delay), Inverted triangle (Storage).

> [!question]- IPLC3. In Muther's REL chart, what does an X rating require?
> Strict physical separation between two departments due to noise, heat, fumes, vibration, or fire/contamination hazard.

> [!question]- IPLC4. State the PSME Code exit-door, wall, and ceiling clearances for boiler rooms.
> At least 2 separate exit doors; boiler at least 1.0 m from any wall (or 3.0 m outside a non-fire-resistive building); 2,130 mm from boiler top to ceiling; 915 mm from highest valve stem to ceiling.

> [!question]- IPLC5. State the PSME Code floor-to-ceiling height for industrial workrooms and minimum height for refrigerant piping crossing a passageway.
> Workrooms (machine/maintenance shop) at least 3,000 mm floor-to-ceiling; refrigerant piping crossing an open passageway at least 2.2 m above floor.

> [!question]- IPLC6. State the PSME Code isolation gap and anchor-bolt pipe sleeve proportions for machine foundations.
> 25 mm perimeter isolation gap from floor slabs or building footings; pipe sleeve ID >= 3 times bolt diameter and sleeve length >= 18 times bolt diameter.

> [!question]- IPLC7. What are the PSME Code rules for elevator hoistway grouping and escalator limits?
> Four or more elevators serving the same zone require at least 2 hoistways (max 4 per hoistway); escalators have angle <= 30 deg, width 560 mm to 1.20 m, rated speed <= 38 m/min.

> [!question]- IPLC8. Why are steam-line Y-strainers mounted on their sides, and what is the maximum opening on building drain strainer plates?
> Steam strainers sit on their sides so condensate drains without pooling and causing water hammer; drain strainer plates allow no opening larger than 1/2 in (12.7 mm) in least dimension for ratproofing.
