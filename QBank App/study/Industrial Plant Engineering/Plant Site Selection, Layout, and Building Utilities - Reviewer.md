---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Plant utilities & water systems"
drill: ipe-plant-layout
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - reviewer
  - Plant-utilities-and-water-systems
---

# Plant Site Selection, Layout, and Building Utilities - Reviewer

> [!abstract] What this lesson asks for
> - Site selection drivers (weight-losing vs. weight-gaining, Philippine environmental statutes) and screening (factor rating, cost-volume crossover, center of gravity).
> - Four plant layout types, ASME process symbols, from-to travel charts (rectilinear load-distance), and Muther's SLP REL chart (`A-E-I-O-U-X`).
> - Equipment bay clearances (tube pulling, EOT crane hook approach and headroom, aisles) and PSME Code room and equipment limits.
> - Groundwater and well terms, screened intakes, wet pits, hydropneumatic tanks, drain strainers, and sewage treatment basics.

Full treatment, derivations, and worked steps: [[Plant Site Selection, Layout, and Building Utilities]].

## 1. Terms

- **Weight-losing vs. weight-gaining:** Weight-losing plants (smelting, sugar milling, clinkering) locate near raw materials; weight-gaining or bulky plants (bottling, ice plants, gas cylinders) locate near markets.
- **Philippine permits:** Industrial sites require an ECC plus compliance with RA 8749 (Clean Air), RA 9275 (Clean Water), and RA 9003 (Solid Waste).
- **Plant layout types:**
  - **Process (functional):** Groups similar machines into departments with an overhead utility grid; low-to-medium volume, high variety, high WIP (90% to 95% move/queue time), low breakdown vulnerability.
  - **Product (flow-line):** Sequence-ordered stations along conveyors and a linear utility spine; high volume, low variety, low WIP, high stoppage vulnerability.
  - **Cellular (Group Technology):** U-shaped or L-shaped cell of dissimilar machines for a part family; medium volume, low intra-cell WIP.
  - **Fixed-position:** Stationary massive workpiece (boiler drum, ship hull, scroll case) served by overhead cranes and portable utilities.

![[ipe-layout-02-four-plant-layouts.png|420]]
*Floor arrangement, material paths, and utility spines for the four plant layouts (Groover, Ch. 39; Heizer and Render, Ch. 9).*

- **Operation vs. flow process chart:** Operation charts show operations ($\bigcirc$) and inspections ($\Box$); flow charts add transportation ($\Rightarrow$), delay ($D$), and storage ($\nabla$).
- **SLP and REL chart:** Muther's method uses P-Q-R-S-T inputs (Product, Quantity, Routing, Supporting services, Time) and closeness codes **A** (absolutely necessary), **E** (especially important), **I** (important), **O** (ordinary), **U** (unimportant), and **X** (undesirable, separate for heat, fumes, noise, or fire).

![[ipe-layout-03-slp-rel-and-travel.png|420]]
*Muther's REL chart with reason codes and U-flow block-layout comparison.*

- **Aisle widths:** Pedestrian $0.9\text{ to }1.2\ \text{m}$; one-way pallet jack $1.8\text{ to }2.4\ \text{m}$; two-way forklift $3.5\text{ to }4.2\ \text{m}$.
- **Groundwater and wells:** **Aquifer** is a saturated permeable rock/sand stratum yielding water; **specific yield** is gravity-drained water per unit aquifer volume; **ground water** is water from a well driven into an aquifer;[^1] **SWL** is resting depth (pump off), **PWL** is pumping depth, and **drawdown** is $\text{PWL}-\text{SWL}$.
- **Wet pit and trash rack:** A **wet pit** is a concrete, masonry, or timber enclosure with a screened inlet kept partially filled by a river, lake, or pond. A coarse **trash rack** ($25\text{ to }100\ \text{mm}$ bars) blocks logs ahead of the fine **traveling water screen** ($3\text{ to }10\ \text{mm}$ mesh).

![[ipe-layout-05-screened-intake-wet-pit.png|420]]
*Screened surface water intake, concrete wet pit, and vertical turbine pump.*

- **Steam strainers and sewage:** Mount steam Y-strainers horizontally on their sides to prevent condensate pooling and water hammer. Sewage bacteria are mostly **saprophytic**; **lime** ($\text{Ca(OH)}_2$ or $\text{CaO}$) speeds sedimentation; **microscreening** removes pond algae; chlorination is $0\text{ to }25\ \text{ppm}$. Boiler feedwater hardness is $0\text{ to }10\ \text{ppm}$ at pH 10 to 11.

### PSME Code clearances

| Item | Requirement |
| :---- | :---- |
| Boiler exits / walls | $\ge 2$ exits; $\ge 1.0\ \text{m}$ from any wall; $\ge 3.0\ \text{m}$ outside non-fire-resistive building |
| Boiler ceiling / valve | $\ge 2{,}130\ \text{mm}$ above boiler top; $\ge 915\ \text{mm}$ ($36\ \text{in}$) above single highest valve stem |
| Boiler aisle / workroom | $\ge 36\ \text{in}$ ($914\ \text{mm}$) all sides;[^2] workroom ceiling $\ge 3{,}000\ \text{mm}$ |
| Refrigeration room / pipe | Walking space $\ge 3\ \text{ft}\times 6\ \text{ft}\ 8\ \text{in}$; pipe over passageway $\ge 2.2\ \text{m}$ |
| Roof guards / drains | Setback $\ge 6\ \text{ft}$, guard $\ge 42\ \text{in}$; drain strainer opening $\le \frac{1}{2}\ \text{in}$ ($12.7\ \text{mm}$) |
| Foundations / sleeves | $25\ \text{mm}$ isolation gap ($150\text{ to }300\ \text{mm}$ bedplate margin); sleeve ID $\ge 3,d_{\text{bolt}}$, length $\ge 18,d_{\text{bolt}}$ |
| Elevators / escalators | $\ge 4$ elevators in same zone need $\ge 2$ hoistways (max 4/hoistway); escalator $\le 30^\circ$, width $560\ \text{mm}$ to $1.20\ \text{m}$, speed $\le 38\ \text{m/min}$ |

## 2. Formulas

**Site selection** $$S_j = \sum_{i=1}^{m} w_i R_{ij}\ \left(\sum w_i = 1\right), \qquad TC_j = F_j + v_j Q, \qquad Q^**{AB} = \frac{F_B - F_A}{v_A - v_B}$$ $$\bar{x} = \frac{\sum d_{ix} Q_i}{\sum Q_i}, \qquad \bar{y} = \frac{\sum d_{iy} Q_i}{\sum Q_i}$$ $w_i$ weight, $R_{ij}$ rating, $F_j$ annual fixed cost, $v_j$ unit variable cost, $Q$ annual volume, $(d_{ix}, d_{iy})$ coordinates, $Q_i$ shipment load.

![[ipe-layout-01-site-cost-crossover.png|420]]
*Locational cost-volume crossover curves and weighted factor-rating breakdown.*

**Layout load-distance** $$d_{ij} = |x_i - x_j| + |y_i - y_j|, \qquad LD = \sum_i \sum_j W_{ij},d_{ij}$$ $d_{ij}$ rectilinear aisle distance ($\text{m}$), $W_{ij}$ flow ($\text{trips/day}$ or $\text{t/day}$). Use Euclidean distance $\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}$ only for straight-line cranes or diagonal conveyors.

**Bay depth, crane coverage, and headroom** $$L_{\text{pull}} = L_{\text{tube}} + c_{\text{buf}}, \qquad D_{\text{bay}} = c_{\text{rear}} + L_{\text{shell}} + L_{\text{pull}}$$ $$W_{\text{eff}} = W_{\text{bay}} - 2c_{\text{hook}}, \qquad H_{\text{truss}} = h_{\text{equip}} + h_{\text{lift_clr}} + h_{\text{sling}} + h_{\text{hoist}} + h_{\text{girder}}$$ All lengths in $\text{m}$; buffer $c_{\text{buf}} \approx 0.6\text{ to }1.0\ \text{m}$.

![[ipe-layout-04-clearances-crane-tubes.png|420]]
*Tube-pulling zones, crane hook coverage, and elevation headroom stack.*

**Screened water intake and wells** $$DD = \text{PWL} - \text{SWL}, \qquad A_{\text{gross}} = \frac{Q}{v_a}, \qquad B = \frac{A_{\text{gross}}}{d_{\text{sub}}}$$ $$A_{\text{net}} = A_{\text{gross}},\varepsilon_{\text{open}},(1 - f_{\text{clog}}), \qquad v_{\text{thru}} = \frac{Q}{A_{\text{net}}}$$ $Q$ ($\text{m}^3/\text{s}$), approach velocity $v_a$ ($0.15\text{ to }0.30\ \text{m/s}$), submerged height $d_{\text{sub}}$ ($\text{m}$), open-area ratio $\varepsilon_{\text{open}}$ ($0.60\text{ to }0.75$), clogging fraction $f_{\text{clog}}$ ($0.15\text{ to }0.30$), $v_{\text{thru}} \le 0.60\ \text{m/s}$.

**Hydropneumatic pressure tanks (Boyle's law, absolute pressures)** $$V_{\text{tank,pre}} = \frac{V_w,P_2}{P_2 - P_1}, \qquad V_{\text{tank,unpre}} = \frac{V_w,P_1 P_2}{P_0,(P_2 - P_1)}, \qquad P_{\text{design}} = 2,\text{TDP}_{\max}$$ $V_w$ drawdown ($\text{L}$ or $\text{m}^3$), $P_1, P_2$ absolute cut-in/cut-out pressures ($P_g + 101.325\ \text{kPa}$), $P_0 = 101.325\ \text{kPa}$, $\text{TDP}_{\max}$ max total dynamic pressure (PSME Code).

## 3. Worked answers

**1. Weighted factor-rating site selection** Given: $w=[0.30,0.25,0.20,0.15,0.10]$; A $[85,70,80,75,90]$, B $[75,92,65,85,60]$, C $[90,78,88,70,72]$. $$S_A = 0.30(85)+0.25(70)+0.20(80)+0.15(75)+0.10(90) = 79.25$$ $$S_B = 0.30(75)+0.25(92)+0.20(65)+0.15(85)+0.10(60) = 77.25$$ $$S_C = 0.30(90)+0.25(78)+0.20(88)+0.15(70)+0.10(72) = \boxed{81.80\ (\text{Site C})}$$

**2. From-to travel chart (rectilinear load-distance)** Given: $2\times2$ grid ($12\ \text{m}$ H, $10\ \text{m}$ V, $22\ \text{m}$ diag); $W$: $R!\to!M=35$, $R!\to!A=10$, $M!\to!A=45$, $M!\to!S=5$, $A!\to!M=10$, $A!\to!S=40\ \text{trips/day}$. $$LD_1\ (R\text{ NW},A\text{ NE},S\text{ SW},M\text{ SE}) = 35(22)+10(12)+45(10)+5(12)+10(10)+40(22) = 2{,}380\ \text{trip-m/day}$$ $$LD_2\ (R\text{ NW},M\text{ NE},A\text{ SE},S\text{ SW}) = 35(12)+10(22)+45(10)+5(22)+10(10)+40(12) = \boxed{1{,}780\ \text{trip-m/day}}$$ $$\Delta LD = 2{,}380 - 1{,}780 = 600\ \text{trip-m/day}, \qquad \%\ \text{reduction} = \frac{600}{2{,}380}\times100\% = \boxed{25.21\%}$$

**3. Equipment bay sizing, crane coverage, and headroom** Given: $W_{\text{bay}}=14.0\ \text{m}$, $L_s=4.80\ \text{m}$, $L_{\text{tube}}=4.20\ \text{m}$, $c_{\text{rear}}=1.00\ \text{m}$, $c_{\text{buf}}=0.60\ \text{m}$, $c_{\text{hook}}=0.90\ \text{m}$, $h_{\text{equip}}=2.40\ \text{m}$, $h_{\text{lift_clr}}=0.50\ \text{m}$, $h_{\text{sling}}=1.10\ \text{m}$, $h_{\text{hoist}}=1.40\ \text{m}$, $h_{\text{girder}}=0.80\ \text{m}$. $$L_{\text{pull}} = 4.20+0.60 = 4.80\ \text{m}, \qquad D_{\text{bay}} = 1.00+4.80+4.80 = \boxed{10.60\ \text{m}}$$ $$A_{\text{bay}} = (14.0\ \text{m})(10.60\ \text{m}) = \boxed{148.4\ \text{m}^2}, \qquad W_{\text{eff}} = 14.0 - 2(0.90) = \boxed{12.20\ \text{m}}$$ $$H_{\text{truss}} = 2.40+0.50+1.10+1.40+0.80 = \boxed{6.20\ \text{m}}\quad (\text{boiler-ceiling } 3.80\ \text{m} > 2.13\ \text{m})$$

**4. Screened water intake and wet pit** Given: $Q=1.80\ \text{m}^3/\text{s}$, $v_a=0.25\ \text{m/s}$, $d_{\text{sub}}=2.40\ \text{m}$, $\varepsilon_{\text{open}}=0.72$, $f_{\text{clog}}=0.20$. $$A_{\text{gross}} = \frac{1.80\ \text{m}^3/\text{s}}{0.25\ \text{m/s}} = \boxed{7.20\ \text{m}^2}, \qquad B = \frac{7.20\ \text{m}^2}{2.40\ \text{m}} = \boxed{3.00\ \text{m}}$$ $$A_{\text{net}} = (7.20\ \text{m}^2)(0.72)(1-0.20) = 4.147\ \text{m}^2, \qquad v_{\text{thru}} = \frac{1.80\ \text{m}^3/\text{s}}{4.147\ \text{m}^2} = \boxed{0.434\ \text{m/s}}$$

**5. Hydropneumatic tank sizing and PSME design pressure** Given: $P_{1g}=280\ \text{kPa}$, $P_{2g}=420\ \text{kPa}$ ($\text{TDP}_{\max}=420\ \text{kPa}$ gauge), $P_{\text{atm}}=101.325\ \text{kPa}$, $V_w=450\ \text{L}$. $$P_1 = 280+101.325 = 381.325\ \text{kPa abs}, \qquad P_2 = 420+101.325 = 521.325\ \text{kPa abs}$$ $$V_{\text{tank,pre}} = \frac{(450\ \text{L})(521.325\ \text{kPa})}{521.325 - 381.325\ \text{kPa}} = \boxed{1{,}675.7\ \text{L}\ (1.68\ \text{m}^3)}$$ $$V_{\text{tank,unpre}} = \frac{(450\ \text{L})(381.325)(521.325)}{(101.325)(140)} = \boxed{6{,}306.3\ \text{L}\ (6.31\ \text{m}^3)}, \qquad P_{\text{design}} = 2(420\ \text{kPa}) = \boxed{840\ \text{kPa gauge}}$$

## 4. Traps

- **Gauge vs. absolute pressure:** Using gauge pressures in Boyle's law understates tank size by $V_w P_{\text{atm}}/(P_2-P_1)$ (over $700\ \text{L}$ in Problem 5); always add $101.325\ \text{kPa}$ ($14.7\ \text{psi}$).
- **Precharged vs. unprecharged tank:** If the tank starts full of air at atmospheric pressure, use $V_w P_1 P_2 / [P_0(P_2-P_1)]$ (roughly $3\text{ to }5\times$ larger than a precharged bladder tank).
- **Double hook approach:** Subtract $c_{\text{hook}}$ at both runway walls ($W_{\text{eff}}=W_{\text{bay}}-2c_{\text{hook}}$), not once.
- **Three PSME ceiling heights:** $2{,}130\ \text{mm}$ above boiler top; $915\ \text{mm}$ above single highest valve stem; $3{,}000\ \text{mm}$ workroom floor to ceiling.
- **Return flows and distance metric:** Include lower-triangle ($j\to i$) trips in $LD$; use rectilinear distance unless a straight-line crane or diagonal conveyor is specified.
- **Approach vs. through-screen velocity:** $v_a$ uses gross submerged area $B,d_{\text{sub}}$; $v_{\text{thru}}$ uses net unclogged area $A_{\text{gross}}\varepsilon_{\text{open}}(1-f_{\text{clog}})$ and is always larger.
- **Wet pit vs. dry pit:** A wet pit holds river/pond water via a screened inlet; a dry pit houses pumps in air beside a separate suction well.
- **Isolation gap vs. bedplate margin:** $25\ \text{mm}$ separates foundation concrete from floor slabs; $150\text{ to }300\ \text{mm}$ ($6\text{ to }12\ \text{in}$) is the top-face margin around the bedplate.
- **Drain strainers:** Maximum least-dimension opening is $\frac{1}{2}\ \text{in}$ ($12.7\ \text{mm}$) for ratproofing, not $1\ \text{in}$ or $\frac{1}{4}\ \text{in}$.
- **Unnormalized weights:** If site weights are points instead of fractions, divide by $\sum w_i$ first; $S_j$ must sit between the site's lowest and highest raw ratings.

[^1]: *IPE Reviewers 1427-1522* slide 68 and *Listahan* R1495 key **Ground water** for water available from a well driven into an aquifer rather than "well water".

[^2]: *PME CODE PIPE* slide 46 lists `24 in`, `18 in`, `12 in`, and `36 in`; standard PSME Code rules require $36\ \text{in}$ ($914\ \text{mm}$) unobstructed passageways around boilers (some local fire-tube clearances cite $24\ \text{in}$).
