---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Basic Occupational Safety and Health
topic: "Fire protection & industrial safety"
drill: bosh-fire-protection-and-industrial
board-subject: MESL
tags:
  - basic-occupational-safety-and-health
  - reviewer
  - fire-protection
  - industrial-safety
---

# Fire protection & industrial safety - Reviewer

> [!abstract] What this lesson asks for
> - Match fire classes (A through K), tetrahedron elements, and extinguishing mechanisms to agents.
> - Recall portable extinguisher rules, fixed special-hazard limits, discharge rates, and inspection intervals.
> - Apply NFPA standard numbers, RA 9514 sprinkler triggers, the 175 psi cap, standpipe classes, and the 8-storey threshold.
> - Check PME Code workroom dimensions, guarding clearances, and boiler/refrigeration safety rules.
> - Recall hazard control hierarchy, shop signage, Babbitt-pouring safety, pipe colors, and air pollution alert stages.
> - Solve bending, shaft torsion, and set-screw holding-force problems with factor of safety.

Full treatment and derivations: [[Fire protection & industrial safety]].

## 1. Terms

- **Fire tetrahedron:** Fuel, oxygen, heat at ignition temperature, and an uninhibited free-radical chain reaction. Removing heat is **cooling** (water); removing oxygen (<15%) is **smothering** (foam, $\text{CO}_2$); removing fuel is **starvation** (shutoff valve); capturing radicals is **chemical inhibition** (dry chemical, clean agent).
- **Fire classes:** **A** (ordinary solids: wood, cloth, paper, rubber, plastics), **B** (flammable liquids/gases: oil, diesel, gasoline, solvents, LPG; foam is best for oil), **C** (energized electrical; non-conductive agents), **D** (combustible metals: Mg, Na, K, Ti; dry powder), **K** (cooking oils/fats; wet chemical saponification).

![[bosh-fire-01-tetrahedron-classes.webp|420]]
*Fire tetrahedron, extinguishing mechanisms, and Class A to K compatibility. After Labra p. 31, NFPA 10.*

- **Fire wall:** Wall preventing fire spread with a rating of **$\ge 4\text{ hours}$**.
- **Non-combustible:** Does not ignite, burn, or release flammable gas at **$745\ ^\circ\text{C}$** ($749\ ^\circ\text{C}$ / $1,380\ ^\circ\text{F}$ on older sheets) for **5 min**.
- **Egress and storage:** **Means of egress** is an unobstructed exit path to a public way. **Occupant load** is maximum persons allowed. **Horizontal channel** is an uninterrupted space **$> 1,524\text{ mm}$ ($5\text{ ft}$)** between stacked layers.
- **Commodities (Labra p. 31):** **Class 1** (non-combustible on wood pallets), **Class 2** (Class 1 in wooden crates/boxes), **Class 3** (wood, paper, cloth, limited plastics), **Class 4** (appreciable plastics in cartons on wood pallets). **Storage types:** **Type 1** (solid pile $>4,550\text{ mm}$ to $6,400\text{ mm}$; channeled $>3,650\text{ mm}$ to $6,400\text{ mm}$), **Type 2** (solid $\le 4,500\text{ mm}$; channeled $\le 3,650\text{ mm}$), **Type 3** (non-combustible).
- **Portable extinguisher (NFPA 10):** Mounted **$1,500\text{ mm}$ ($5\text{ ft}$)** to top (bottom $\ge 100\text{ mm}$ off floor). Use **PASS**: Pull pin, Aim at base, Squeeze lever, Sweep side to side.
- **Fixed systems:** **$\text{CO}_2$ (NFPA 12)** is banned in occupied spaces (asphyxiation $\ge 34\%$); **dry chemical (NFPA 17)** inhibits radicals; **wet chemical (NFPA 17A)** uses potassium carbonate/acetate for Class K; **foam-water (NFPA 11/16)** protects aircraft hangars; **clean agent (NFPA 2001)** is non-conductive, gaseous, residue-free (replaces Halon 1301, **NFPA 12A**); **water mist (NFPA 750)** uses droplets $<1,000\ \mu\text{m}$.

![[bosh-fire-02-extinguisher-fixed-systems.webp|420]]
*Portable extinguisher 1,500 mm mounting height, PASS steps, and fixed-system inspection intervals. After PME Code PIPE Slides 77 to 95.*

- **Sprinklers (NFPA 13):** **Wet-pipe** (pressurized water; Philippine standard), **dry-pipe** (pressurized air/$\text{N}_2$ for freezers), **pre-action** (detector opens valve, heat still opens closed head; data centers), **deluge** (open heads, all spray at once; transformers, fuel racks).
- **Retard chamber:** Drained holding tank on a wet-pipe alarm check valve. Brief pressure surges drain harmlessly, so it **minimizes false alarms**.
- **Standpipes (NFPA 14):** **Class I** ($2\frac{1}{2}\text{ in.}$/$65\text{ mm}$, fire department; wet in underground buildings), **Class II** ($1\frac{1}{2}\text{ in.}$/$38\text{ mm}$, occupants), **Class III** (both). **Manual dry** has no water supply; **manual wet** stays filled to avoid delay, yet both need a BFP pumper at the FDC.
- **Alarm terms (NFPA 72):** **Nuisance alarm** stems from fault, bad install, or poor maintenance. **Impairment Coordinator** oversees out-of-service systems (NFPA 25).

![[bosh-fire-03-sprinkler-standpipe-zones.webp|420]]
*175 psi sprinkler pressure zones, 8-storey standpipe rule, and retard chamber. After PME Code PIPE Slides 67 to 94.*

- **Shop safety and management:** **Chain guards** enclose power-chain runs. Mandatory signage in machine, blacksmith, welding, and foundry shops is **safety notices in markers/boards**. **Pouring Babbitt** requires PPE, dried/preheated shell and ladle, and ventilation. **Downtime** is lost production from breakdowns, waiting, or minor accidents; **accident prevention is the foreman's responsibility**.
- **Pipe colors:** **Safety red** (fire), **Safety yellow** (hazard), **Brown** (flammable oils), **Yellow ochre** (gases), **Green** (water), **Silver-grey** (steam).
- **Hierarchy of controls:** 1. Elimination, 2. Substitution, 3. Engineering controls, 4. Administrative controls, 5. PPE.
- **Air pollution alert stages:** 1. **Forecast**, 2. **Alert**, 3. **Warning**, 4. **Emergency**.

![[bosh-fire-05-hierarchy-controls-alerts.webp|420]]
*Hierarchy of hazard controls and four-stage air pollution alert ladder.*

## 2. Formulas

| Rule / Parameter | Value |
| :---- | :---- |
| Max sprinkler head pressure | $175\text{ psi}$ ($1,207\text{ kPa}$) |
| Business sprinkler height / Open-plan exit travel | $>15\text{ m}$ / $>46\text{ m}$ ($150\text{ ft}$) |
| Guest-suite exterior-access exception | $\le 3\text{ storeys}$ |
| Standpipe dry / wet limit | Dry $\le 8\text{ storeys}$; Wet $>8\text{ storeys}$ |
| Hangar foam-water / Pyroxylin sprinkler rate | $0.16\text{ gpm/ft}^2$ / $1.66\text{ gpm/ft}^2$ |
| Dry chem test / $\text{CO}_2$ weigh / $\text{CO}_2$ system test | $6\text{ mo}$ / $6\text{ mo}$ / $12\text{ mo}$ |
| Workroom ceiling / Air volume / Indoor railing | $\ge 3,000\text{ mm}$ / $12\text{ m}^3$ ($424\text{ ft}^3$)/person / $\ge 1,000\text{ mm}$ ($42\text{ in.}$ roof) |
| Guard envelope / Bottom gap / Lube clearance | $\le 2,100\text{ mm}$ ($7\text{ ft}$) / $100\text{ mm}$ / $\ge 300\text{ mm}$ |
| Boiler exits / Non-fire-resistive setback / Catwalk | $\ge 2$ / $\ge 3\text{ m}$ / $\ge 455\text{ mm}$ |
| Boiler clearance (proper / valve) / 2 safety valves | $2,130\text{ mm}$ / $915\text{ mm}$ / $>46.5\text{ m}^2$ or $>910\text{ kg/h}$ |
| Refrigeration masks / Unused canister renewal | $>45\text{ kg}$ charge / Every $2\text{ yr}$ |
| $FS$: spring / set screw / soil bearing | $1.5$ / $3$ (steady) to $6$ (shock) / $4$ |
| $FS$: existing boiler / reinstalled (butt / lap) / belt / CI flywheel | $4.5$ / $5$ / $6$ / $10$ / $10\text{ to }13$ |

![[bosh-fire-04-workroom-guarding-envelope.webp|420]]
*PME Code workroom dimensions, guarding envelope, and boiler clearances. After PME Code PIPE Slides 15 to 112.*

**Discharge flow and volume:** $$Q = d_{\text{min}} A, \qquad V = Q t$$ $d_{\text{min}}$ ($\text{gpm/ft}^2$), $A$ ($\text{ft}^2$), $Q$ ($\text{gpm}$), $t$ ($\text{min}$); $1\text{ US gal} = 3.78541\text{ L}$.

**Hydrostatic head and pump pressure:** $$\Delta P_{\text{static}} = \gamma_w H, \qquad P_{\text{base}} = P_{\text{top}} + \Delta P_{\text{static}} + \Delta P_f$$ $\gamma_w = 9.81\text{ kN/m}^3$, $H$ ($\text{m}$), $\Delta P$ ($\text{kPa}$); $1\text{ psi} = 6.89476\text{ kPa}$.

**Workroom occupancy (round down):** $$N_{\max} = \left\lfloor \frac{V_{\text{room}}}{12\text{ m}^3} \right\rfloor = \left\lfloor \frac{V_{\text{room, ft}^3}}{424\text{ ft}^3} \right\rfloor$$

**Factor of safety (bending and torsion):** $$FS = \frac{S_y}{K_t(M/Z)}, \quad Z_{\text{sq}} = \frac{b^3}{6}; \qquad FS = \frac{S_{su}}{\tau}, \quad \tau = \frac{16T}{\pi d^3}$$

**Torque and set-screw holding force:** $$T = \frac{63,025,P_{\text{hp}}}{N_{\text{rpm}}} \approx \frac{63,000,P_{\text{hp}}}{N_{\text{rpm}}}, \qquad F_h = FS \cdot \frac{T}{r} = FS \cdot \frac{2T}{d}$$ $P_{\text{hp}}$ ($\text{hp}$), $N_{\text{rpm}}$ ($\text{rpm}$), $T$ ($\text{in.}\cdot\text{lb}$), $r = d/2$ ($\text{in.}$), $F_h$ ($\text{lb}$).

![[bosh-fire-06-factor-of-safety-comparison.webp|420]]
*Standard factors of safety and bending stress-strength margin.*

## 3. Worked answers

**1. Hangar ($5,000\text{ ft}^2$, $45\text{ min}$) and pyroxylin ($1,000\text{ ft}^2$):** $Q_{\text{hangar}} = (0.16)(5,000) = \boxed{800.0\text{ gpm}} = \boxed{3,028.3\text{ L/min}}$ $V_{45} = (800.0)(45) = \boxed{36,000\text{ gal}} = \boxed{136.27\text{ m}^3}$ $Q_{\text{pyrox}} = (1.66)(1,000) = \boxed{1,660.0\text{ gpm}} = \boxed{6,283.8\text{ L/min}}$

**2. 18-storey office ($H = 63.0\text{ m}$, $P_{\text{top}} = 100\text{ psi}$, $\Delta P_f = 20\text{ psi}$):** Triggers: $63.0\text{ m} > 15\text{ m}$ (sprinklers); $18 > 8$ storeys (wet standpipe) $\Delta P_{\text{static}} = (9.81)(63.0) = 618.03\text{ kPa} = 89.64\text{ psi}$ $P_{\text{base}} = 100.0 + 89.64 + 20.0 = \boxed{209.64\text{ psi}}$ ($1,445.4\text{ kPa}$) $209.64 > 175\text{ psi}$: $\boxed{\text{PRV or pressure zone required}}$

**3. Shop occupancy ($18.0\text{ m} \times 12.0\text{ m} \times 3.5\text{ m}$):** Ceiling: $3,500\text{ mm} \ge 3,000\text{ mm}$ (complies) $V_{\text{room}} = (18.0)(12.0)(3.5) = 756.0\text{ m}^3$ $N_{\max} = 756.0 / 12 = \boxed{63\text{ persons}}$

**4. Cantilever bar ($L = 1.5\text{ m}$, $b = 9\text{ cm}$, $m = 2,000\text{ kg}$, $S_y = 500\text{ MPa}$, $K_t = 1.3$):** $F = (2,000)(9.81) = 19,620\text{ N}$ $M = (19,620)(1.5) = 29,430\text{ N}\cdot\text{m}$ $Z = (0.09)^3 / 6 = 1.215 \times 10^{-4}\text{ m}^3$ $\sigma_{\text{nom}} = 29,430 / (1.215 \times 10^{-4}) = 242.22\text{ MPa}$ $\sigma_{\max} = (1.3)(242.22) = 314.89\text{ MPa}$ $FS = 500 / 314.89 = \boxed{1.59}$

**5. Solid shaft torsion ($d = 2\text{ in.}$, $T = 40,000\text{ in.}\cdot\text{lb}$, $S_{su} = 50,000\text{ psi}$):** $\tau = 16(40,000) / (\pi \cdot 2^3) = 25,464.8\text{ psi}$ $FS = 50,000 / 25,464.8 = \boxed{1.96}$ ($1.95$ for $d = 1.998\text{ in.}$)

**6. Set-screw holding force:** *(a) $d = 2\text{ in.}$, $3\text{ hp}$, $150\text{ rpm}$, $FS = 3$:* $T = 63,000(3)/150 = 1,260\text{ in.}\cdot\text{lb}$ $F_t = 1,260 / 1.0 = 1,260\text{ lb}$ $F_h = (3)(1,260) = \boxed{3,780\text{ lb}}$ *(b) $d = 3\text{ in.}$, $F_{\text{rod}} = 1,000\text{ lb}$, $e = 1.25\text{ in.}$, $FS = 6$:* $T = (1,000)(1.25) = 1,250\text{ in.}\cdot\text{lb}$ $F_t = 1,250 / 1.5 = 833.33\text{ lb}$ $F_h = (6)(833.33) = \boxed{5,000\text{ lb}}$

## 4. Traps

- **LPG is Class B, not Class D:** Class D is strictly combustible metals (Mg, Na, K, Ti).
- **$\text{CO}_2$ is banned in occupied spaces:** Use NFPA 2001 clean agents in staffed control rooms.
- **6 vs. 12 months:** Dry chemical tests and $\text{CO}_2$ cylinder weighing run every 6 months; $\text{CO}_2$ operational tests run every 12 months.
- **NFPA 13A vs. 13/25:** Older PME slides key NFPA 13A for water-based fire protection; modern NFPA uses 13 (installation) and 25 (maintenance).
- **8-storey standpipe rule:** Dry standpipes stop at 8 storeys; $>8$ storeys require wet standpipes. Manual wet still needs a BFP pumper.
- **Retard chamber:** Stops false alarms from pressure surges; does not reduce pressure or store water.
- **$\text{SO}_2$:** Never used as a fire extinguisher in a boiler fireroom (toxic, corrosive).
- **Printed slips:** Non-combustible test is $745\ ^\circ\text{C}$ (Labra) or $749\ ^\circ\text{C}$ (older sheets). Horizontal channel "$1,524\text{ m}$" in Labra p. 31 means **$1,524\text{ mm}$**. Type 2 channeled "not under $3,650\text{ mm}$" means **not over $3,650\text{ mm}$**.
- **Set screw radius:** Divide torque by $r = d/2$, then **multiply** by $FS$.
- **Torsion strength basis:** Check $S_u/\tau$ directly ($1.96$) when no shear factor is given; $0.5,S_u$ yields $0.98 < 1.0$.
- **Units:** $12\text{ m}^3 = 424\text{ ft}^3$; $1,000\text{ mm}$ indoor rail vs. $42\text{ in.}$ ($1,067\text{ mm}$) roof guard; $9\text{ cm} = 0.09\text{ m}$.
