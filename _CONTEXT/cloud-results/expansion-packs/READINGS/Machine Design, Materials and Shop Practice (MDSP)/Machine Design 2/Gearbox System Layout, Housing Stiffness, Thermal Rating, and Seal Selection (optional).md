---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Gears"
subtopic:
  - "Gearbox system layout"
  - "Housing stiffness"
  - "Thermal rating"
  - "Seal selection"
concepts:
  - stage-ratio-splitting
  - locating-and-non-locating-bearings
  - shaft-thermal-growth
  - housing-stiffness-and-misalignment
  - cast-iron-vs-welded-steel-housings
  - iso-14179-heat-balance
  - natural-vs-forced-convection-cooling
  - radial-lip-seals-and-surface-speed
  - non-contacting-labyrinth-and-taconite-seals
sources:
  - "ISO/TR 14179-1:2001 (Gears: Thermal capacity, Part 1: Rating gear drives with thermal equilibrium at 95 °C sump temperature)"
  - "ANSI/AGMA 6013-A06 / B16 (Standard for Industrial Enclosed Gear Drives)"
  - "KNGEAR Technical Guides: Gearbox Housing Stiffness and Its Effect on Gear Life; Locating and Floating Bearings in Large Industrial Gearboxes"
  - "DIN 3760 / ISO 6194-1 (Rotary Shaft Lip Seals)"
  - "Schaeffler / FAG and SKF Bearing Housing and Sealing Guides"
  - "Khurmi and Gupta, A Textbook of Machine Design (Ch. 27, 29 to 31, prerequisite cross-references)"
status: unread
board-subject: MD
tags:
  - machine-design-2
  - reading-pack
  - optional
  - gearbox-design
needs:
  - "[[Helical, Bevel and Worm Gears]]"
  - "[[Rolling Contact Bearings]]"
---

# Gearbox System Layout, Housing Stiffness, Thermal Rating, and Seal Selection (optional)

> [!abstract] Overview
> Gear teeth and rolling bearings can pass every individual strength and fatigue check yet fail early once bolted inside a gearbox. Three system-level constraints govern whether the drive survives in service: the bearing arrangement must absorb differential shaft thermal growth without binding, the housing must hold gear axes parallel under torque so edge loading stays bounded, and the casing must reject friction and churning heat fast enough to keep oil viscosity intact while shaft seals retain oil and exclude dust.
>
> **Sources.** Built from ISO/TR 14179-1:2001 (thermal capacity at $95\ ^\circ\text{C}$ sump equilibrium), ANSI/AGMA 6013, DIN 3760 / ISO 6194-1 (rotary shaft lip seals), Schaeffler/SKF housing and bearing arrangement guides, and KNGEAR industrial gearbox design notes, integrated with [[Helical, Bevel and Worm Gears]] and [[Rolling Contact Bearings]].
>
> **How to read this pack.** Work through the four system layers in order: shaft layout and bearing float first, then housing stiffness and alignment, then thermal heat balance, and finally shaft sealing. Pause at each worked example to verify the unit conversions before reading the answer.
>
> **Assumed background.** You already know how to compute gear tooth forces ($W_T$, $W_R$, $W_A$) from [[Helical, Bevel and Worm Gears]] and bearing equivalent load and $L_{10}$ rating life from [[Rolling Contact Bearings]].

---

## 1. Gearbox system layout and stage ratio splitting

### 1.1 Shaft architecture and power flow

A gearbox transforms high-speed, low-torque motor power into low-speed, high-torque shaft output. Across $n$ gear stages in series, overall speed ratio multiplies and stage efficiencies compound:

$$i_{\text{total}} = \prod_{j=1}^{n} i_j = \frac{N_{\text{in}}}{N_{\text{out}}}, \qquad \eta_{\text{total}} = \prod_{j=1}^{n} \eta_j$$

where $i_j$ is the reduction ratio of stage $j$ and $\eta_j$ is its mechanical efficiency (typically $0.97$ to $0.98$ for a single helical stage, or $0.96$ to $0.97$ for a planetary stage). Because shaft torque scales inversely with speed, each stage after the input carries higher torque at lower rotational speed:

$$T_{\text{in}} = \frac{9550\,P_{\text{in}}}{N_{\text{in}}} \quad (\text{N}\cdot\text{m},\ P_{\text{in}}\text{ in kW},\ N_{\text{in}}\text{ in rpm})$$

$$T_{j+1} = T_j \, i_j \, \eta_j$$

First-stage bearings operate at high speed under modest tangential tooth loads, whereas final-stage bearings carry lower speeds under amplified radial and axial loads.

> [!info] Common industrial gearbox layouts
> - **Parallel-shaft helical:** input and output axes are parallel and offset. Gives high per-stage efficiency ($97$ to $98\%$), straightforward split-housing access, and easy multi-stage ratio compounding.
> - **Bevel-helical (right-angle):** places a spiral or straight bevel stage ($90^\circ$ turn) ahead of one or two helical stages. Keeps the motor parallel to a conveyor or mill axis when aisle width is tight.
> - **Coaxial planetary:** splits torque across multiple planet meshes around a sun gear. Delivers the highest torque density per unit mass, though thermal rejection surface area per kilowatt is smaller than on a spread-out parallel housing.

### 1.2 Splitting a two-stage ratio

When a total reduction $i_{\text{total}}$ exceeds about $5:1$ to $7:1$ in parallel helical gearing, a single stage requires an awkwardly large bull gear and deep oil sump. Splitting into two stages gives a balanced starting point when both stages share the same ratio:

$$i_1 = i_2 = \sqrt{i_{\text{total}}}$$

In practice, designers often bias the first stage slightly higher ($i_1 > i_2$, roughly $i_1 \approx 1.2\sqrt{i_{\text{total}}}$ to $1.4\sqrt{i_{\text{total}}}$) because the first stage transmits lower torque and uses a smaller module. Making the high-speed gear slightly larger keeps the low-speed bull gear diameter smaller, which reduces overall housing height, cuts gear-oil churning depth, and lowers total drive mass.

### 1.3 Locating and non-locating bearing arrangements

As established in [[Rolling Contact Bearings]], a rotating inner ring requires an interference fit on the shaft to prevent ring creep and fretting. Once inner rings are press-fitted against shaft shoulders, thermal expansion creates a structural constraint: internal gear mesh and bearing losses heat the rotating steel shafts more than the outer casing walls, so the shaft lengthens relative to the housing between bearing seats:

$$\Delta L_{\text{diff}} = L \, \alpha \, (\Delta T_{\text{shaft}} - \Delta T_{\text{housing}})$$

where $L$ is the bearing span ($\text{mm}$), $\alpha \approx 12 \times 10^{-6}\ \text{K}^{-1}$ is the linear thermal expansion coefficient of steel, and $\Delta T_{\text{shaft}} - \Delta T_{\text{housing}}$ is the temperature excess of the shaft over the housing ($\text{K}$ or ${}^\circ\text{C}$).

![[gearbox_locating_floating_layout.webp|480]]
*Two-stage parallel-shaft helical gearbox showing locating (fixed) bearings clamping axial position at one end of each shaft and non-locating (floating) bearings absorbing differential thermal expansion at the opposite end.*

If both ends of a shaft are clamped axially in the housing, $\Delta L_{\text{diff}}$ converts directly into parasitic axial thrust that strips internal bearing clearance and causes rapid spalling or seizure. Four standard arrangements resolve this:

| Arrangement | Typical bearing pairing | How axial growth is handled | Best suited for | Primary failure risk if misapplied |
|---|---|---|---|---|
| **Locating / Non-locating (internal float)** | Matched TRB pair or SRB (locating) + NU/N CRB or CARB (non-locating) | Rollers translate smoothly across the flangeless raceway; both rings take interference fits | Long shafts, high $\Delta T$, heavy or indeterminate radial loads | Axial travel exceeds internal roller raceway width |
| **Locating / Non-locating (housing slide)** | SRB (locating) + SRB with loose H7 outer-ring fit (floating) | Outer ring slides axially in the housing bore | Large, lower-speed output shafts with bending misalignment | Housing bore fretting or stick-slip binding under heavy radial load |
| **Adjusted (cross-located X or O)** | Two opposing single-row TRBs or angular contact ball bearings | Minimal; relies on short span and assembly endplay/preload | Short bevel pinions and compact auxiliary shafts | Thermal growth closes endplay into heavy preload and overheating |
| **Floating (mesh-centered)** | Mirrored NJ CRBs or radially free SRBs with defined float $s$ | Shaft floats axially to center on the double-helical apex | Double-helical (herringbone) stages | Double-locating over-constrains the apex and overloads one helix |

> [!tip] Quick fact
> On a single-helical or bevel-helical shaft, locate the shaft at one bearing (carrying radial load plus bidirectional axial thrust) and let the second bearing float. On a double-helical (herringbone) gear pair, locate only one shaft axially and let the mating shaft float so the herringbone apex can self-center.

A bearing's catalog radial internal clearance (CN, C3, or C4) is an unmounted bench value. Under service, interference fits expand the inner ring and compress the outer ring ($\Delta r_{\text{fit}}$), while a hotter shaft and inner ring reduce clearance relative to a cooler housing ($\Delta r_{\text{temp}}$):

$$r_{\text{initial}} = r_{\text{op}} + \Delta r_{\text{fit}} + \Delta r_{\text{temp}} + \Delta r_{\text{other}}$$

where $r_{\text{op}}$ is the target positive operating clearance and $\Delta r_{\text{other}}$ accounts for sleeve drive-up or axial clamping. Large or high-speed industrial gearboxes routinely specify C3 or C4 clearance so $r_{\text{op}}$ stays positive at thermal equilibrium.

> [!example] Example 1: Two-stage ratio split, stage torques, and differential thermal growth
> A two-stage parallel-shaft helical gearbox receives $32\ \text{kW}$ at $1440\ \text{rpm}$ and delivers power at $90\ \text{rpm}$, with a stage mechanical efficiency of $98\%$ per mesh.
> (a) Find the total ratio, the balanced split, and the intermediate and output torques if the first stage takes $i_1 = 5.0$ and the second takes $i_2 = 3.2$.
> (b) If the intermediate shaft has a bearing span of $L = 800\ \text{mm}$ and warms by $\Delta T_{\text{shaft}} = 50\ \text{K}$ while the steel housing warms by $\Delta T_{\text{housing}} = 20\ \text{K}$ ($\alpha = 12 \times 10^{-6}\ \text{K}^{-1}$), compute the required non-locating axial float $\Delta L_{\text{diff}}$.
>
> **Solution:**
>
> Overall ratio and balanced split:
> $$i_{\text{total}} = \frac{1440\ \text{rpm}}{90\ \text{rpm}} = 16.0$$
> $$i_{\text{bal}} = \sqrt{16.0} = 4.0\text{ per stage}$$
>
> With the compact split ($i_1 = 5.0$, $i_2 = 3.2$, $N_2 = 1440 / 5.0 = 288\ \text{rpm}$), stage torques and overall efficiency are:
> $$T_{\text{in}} = \frac{9550 \times 32\ \text{kW}}{1440\ \text{rpm}} = 212.2\ \text{N}\cdot\text{m}$$
> $$T_{\text{int}} = 212.2\ \text{N}\cdot\text{m} \times 5.0 \times 0.98 = 1039.8\ \text{N}\cdot\text{m}$$
> $$T_{\text{out}} = 1039.8\ \text{N}\cdot\text{m} \times 3.2 \times 0.98 = 3260.9\ \text{N}\cdot\text{m}$$
> $$\eta_{\text{total}} = 0.98 \times 0.98 = 0.9604\ (96.04\%)$$
>
> Differential axial thermal growth across the $800\ \text{mm}$ bearing span:
> $$\Delta L_{\text{shaft}} = (800\ \text{mm})(12 \times 10^{-6}\ \text{K}^{-1})(50\ \text{K}) = 0.480\ \text{mm}$$
> $$\Delta L_{\text{housing}} = (800\ \text{mm})(12 \times 10^{-6}\ \text{K}^{-1})(20\ \text{K}) = 0.192\ \text{mm}$$
> $$\Delta L_{\text{diff}} = 0.480\ \text{mm} - 0.192\ \text{mm} = 0.288\ \text{mm}$$
>
> > [!success] Answer
> > (a) $i_{\text{total}} = 16.0$, $i_{\text{bal}} = 4.0$, $T_{\text{in}} = 212.2\ \text{N}\cdot\text{m}$, $T_{\text{int}} = 1039.8\ \text{N}\cdot\text{m}$, $T_{\text{out}} = 3260.9\ \text{N}\cdot\text{m}$ ($\eta_{\text{total}} = 96.04\%$).
> > (b) Differential shaft expansion is $\Delta L_{\text{diff}} = 0.288\ \text{mm}$, which the non-locating bearing must accommodate freely.

---

## 2. Housing stiffness, materials, and gear mesh alignment

### 2.1 Load path and tooth edge loading

Tangential force $F_t = 2T/d$ plus radial and axial tooth reactions pass from the gear mesh into the shaft, through the bearings, into the bearing seats, down the housing sidewalls and ribs, and into the foundation bolts. Every member along that load path deflects elastically under torque.

At the gear tooth scale, small angular tilts of the housing and shafts produce large contact shifts across wide faces. Across a gear face width $b$, a relative shaft tilt $\theta$ (in radians) creates an end-to-end geometric offset:

$$\Delta = b \, \theta$$

When $\Delta$ exceeds the tooth elastic compliance and lead crowning, contact shifts toward one end of the tooth, shrinking the effective loaded face width and raising local Hertzian contact pressure and root bending stress. In ISO 6336 gear rating, this non-uniformity is captured by the face load factors $K_{H\beta}$ (contact stress) and $K_{F\beta}$ (root bending stress).

![[housing_stiffness_edge_loading.webp|480]]
*A. Relative shaft tilt $\theta$ across face width $b$ produces an end-to-end offset $\Delta = b\theta$ and concentrates contact pressure on one edge ($K_{H\beta} > 1$). B. Identical-geometry bending deflection scales inversely with Young's modulus $E$.*

### 2.2 Housing materials: modulus vs. yield strength

For identical wall geometry in elastic bending, deflection $\delta$ is inversely proportional to $E I$, where $E$ is Young's modulus and $I$ is the section second moment of area. Upgrading to a higher-yield structural steel raises resistance to permanent yielding, but ordinary carbon and alloy steels share nearly the same elastic modulus ($E \approx 200$ to $210\ \text{GPa}$), so yield strength alone does not stiffen a housing.

| Housing material | Indicative $E$ ($\text{GPa}$) | Relative bending deflection (same geometry) | Primary design advantages |
|---|---|---|---|
| **Grey cast iron (EN-GJL-250 / ASTM Class 35)** | $105$ to $115$ | $100\%$ (baseline at $110\ \text{GPa}$) | High internal vibration damping, low casting cost for complex shapes, free-machining graphite |
| **Ductile iron (EN-GJS-500)** | $165$ to $175$ | $\approx 65\%$ | Higher strength and ductility than grey iron while retaining cast geometry |
| **Welded structural steel** | $210$ | $\approx 52\%$ | Highest elastic stiffness for a given thickness, ideal for custom one-off large drives |

> [!warning] Casting damping vs. welded stiffness
> Grey cast iron deflects roughly twice as much as structural steel for the same wall thickness, yet it remains the standard material for serial industrial reducers because flake graphite damps gear-mesh vibration and allows thick bearing bosses and internal oil channels to be cast cleanly. Welded steel housings require stress-relief annealing before finish boring so residual weld stresses do not warp bearing centers later.

### 2.3 Structural features that control deflection

Thickening a low-stress cover plate adds mass without improving mesh alignment. Housing stiffness depends on five targeted details:

1. **Bearing-seat support:** thick bosses or saddle walls directly under the bearing outer rings limit local ovalization and radial displacement.
2. **Rib placement:** external or internal ribs aligned along the bearing reaction vector channel force straight to the mounting feet and raise $I$ far more efficiently than uniform wall thickening.
3. **Empirical wall thickness:** for cast-iron speed reducers, preliminary wall thickness is commonly sized from stage center distance $a$ using $t \approx 0.003\,a + 5\ \text{mm}$ (with a practical foundry minimum of $6$ to $12\ \text{mm}$ depending on casting size) and stiffening ribs at $0.8t$ to $1.0t$.
4. **Split-line bolting and dowels:** horizontally split housings must use closely spaced flange bolts near the bearing bores plus precision dowel pins so the upper and lower halves never slip relative to each other under reversing torque.
5. **Foundation flatness:** soft foot (an uneven mounting pad pulled down by anchor bolts) twists the base and misaligns bores before the gearbox transmits any torque.

> [!example] Example 2: Mesh offset from housing tilt and material substitution
> A helical bull gear has a face width $b = 300\ \text{mm}$. Under rated torque, combined housing and shaft deflection in a grey cast-iron housing ($E_{\text{iron}} = 110\ \text{GPa}$) produces a relative shaft tilt $\theta_{\text{iron}} = 0.10\ \text{mrad}$.
> (a) Find the end-to-end geometric offset $\Delta_{\text{iron}}$ across the tooth face.
> (b) If the identical housing geometry were fabricated in structural steel ($E_{\text{steel}} = 210\ \text{GPa}$) under the same load, estimate the elastic tilt $\theta_{\text{steel}}$ and offset $\Delta_{\text{steel}}$.
>
> **Solution:**
>
> Convert tilt to radians ($0.10\ \text{mrad} = 0.10 \times 10^{-3}\ \text{rad}$) and compute the tooth-face offset:
> $$\Delta_{\text{iron}} = b \, \theta_{\text{iron}} = (300\ \text{mm})(0.10 \times 10^{-3}\ \text{rad}) = 0.030\ \text{mm} = 30.0\ \mu\text{m}$$
>
> Because elastic bending deflection scales as $1/E$ for identical geometry:
> $$\frac{\delta_{\text{steel}}}{\delta_{\text{iron}}} = \frac{E_{\text{iron}}}{E_{\text{steel}}} = \frac{110\ \text{GPa}}{210\ \text{GPa}} = 0.5238\ (52.4\%)$$
> $$\theta_{\text{steel}} = (0.10\ \text{mrad})(0.5238) = 0.0524\ \text{mrad}$$
> $$\Delta_{\text{steel}} = (300\ \text{mm})(0.0524 \times 10^{-3}\ \text{rad}) = 0.0157\ \text{mm} = 15.7\ \mu\text{m}$$
>
> > [!success] Answer
> > (a) $\Delta_{\text{iron}} = 30.0\ \mu\text{m}$.
> > (b) Structural steel cuts elastic deflection to $52.4\%$ of the grey-iron value. That yields $\theta_{\text{steel}} = 0.0524\ \text{mrad}$ and $\Delta_{\text{steel}} = 15.7\ \mu\text{m}$.

---

## 3. Thermal rating and heat balance

### 3.1 Thermal equilibrium principle

Every watt lost inside a gearbox turns into heat. Overheating oxidizes the oil, thins its viscosity, thins the elastohydrodynamic (EHD) oil film below safe thickness on gear teeth and rolling elements, and degrades elastomeric lip seals. A gearbox's **thermal power rating** $P_T$ is the maximum power it can transmit continuously without exceeding the allowable oil sump temperature. Note that mechanical service factors are not applied to thermal rating; thermal rating depends on actual continuous transmitted power.

Under ISO/TR 14179-1 and ANSI/AGMA 6013, steady-state thermal equilibrium occurs when total heat generated $P_V$ equals heat dissipated from the casing to the surroundings $P_Q$:

$$P_V = P_Q$$

Heat generation $P_V$ splits into **load-dependent losses** $P_L$ and **no-load losses** $P_N$:

$$P_V = P_L + P_N = \underbrace{(P_M + P_B)}_{\text{load-dependent}} + \underbrace{(P_W + P_{WB} + P_S + P_P)}_{\text{no-load}}$$

where $P_M$ is loaded gear mesh sliding/rolling friction, $P_B$ is load-dependent bearing friction, $P_W$ is gear oil churning and windage, $P_{WB}$ is bearing churning loss, $P_S$ is radial lip seal friction, and $P_P$ is oil pump power (if equipped). For preliminary sizing when stage efficiency $\eta$ and no-load loss $P_N$ are known:

$$P_V \approx P_A (1 - \eta) + P_N$$

Heat dissipation through the exposed housing surface area $A_c$ ($\text{m}^2$) is modeled by an overall oil-to-ambient heat transfer coefficient $k$ ($\text{kW}/(\text{m}^2\cdot\text{K})$ or $\text{W}/(\text{m}^2\cdot\text{K})$):

$$P_Q = k \, A_c \, (T_{\text{sump}} - T_{\text{amb}})$$

![[thermal_rating_heat_balance.webp|480]]
*Heat balance curves comparing heat generation $P_V$ against natural-convection dissipation $P_{Q,\text{nat}}$ and fan-cooled dissipation $P_{Q,\text{fan}}$ at $T_{\text{amb}} = 30\ ^\circ\text{C}$ and $T_{\text{sump,max}} = 95\ ^\circ\text{C}$.*

### 3.2 Standard rating conditions and convention splits

ISO/TR 14179-1:2001 (pp. 4–5) and ANSI/AGMA 6013 define the basic thermal rating $P_T$ for mineral-oil gear drives under five standard conditions:
- Maximum oil sump temperature: $T_{\text{sump}} = 95\ ^\circ\text{C}$
- Maximum ambient air temperature: $T_{\text{amb}} = 25\ ^\circ\text{C}$ (giving $\Delta T = 70\ \text{K}$)
- Indoor air velocity: $\le 1.4\ \text{m/s}$ in a large indoor space
- Sea-level air density
- Continuous operation

> [!warning] Convention split: ISO/AGMA $95\ ^\circ\text{C}$ vs. Khurmi $60\ ^\circ\text{C}$ sump limit
> In [[Helical, Bevel and Worm Gears]] (Section 8.2, Khurmi & Gupta Ch. 31, p. 1110), worm-gear thermal rating limits the temperature rise $t_2 - t_1$ to $27\text{ to }38\ ^\circ\text{C}$ and caps sump oil temperature at **$60\ ^\circ\text{C}$** using $Q_d = A (t_2 - t_1) K$ with $K = 378\ \text{W}/(\text{m}^2\cdot{}^\circ\text{C})$ based on projected gear disc area $A = \frac{\pi}{4}(D_W^2 + D_G^2)$. Modern enclosed industrial gear standards (ISO/TR 14179-1 and ANSI/AGMA 6013) use a **$95\ ^\circ\text{C}$** mineral-oil sump limit ($25\ ^\circ\text{C}$ ambient) and evaluate $P_Q$ over the full exposed housing area $A_c$. Use Khurmi's $60\ ^\circ\text{C}$ rule when solving textbook worm-gear problems, and use ISO/AGMA's $95\ ^\circ\text{C}$ equilibrium model for industrial enclosed reducers.

### 3.3 Cooling methods and when thermal rating governs

For large or high-speed reducers, mechanical gear tooth capacity often exceeds natural-convection thermal capacity ($P_{\text{mech}} > P_T$). Three cooling tiers bridge the gap:

1. **Natural convection and radiation:** relies on bare housing area $A_c$, with overall $k_{\text{nat}}$ typically $12$ to $18\ \text{W}/(\text{m}^2\cdot\text{K})$ ($0.012$ to $0.018\ \text{kW}/(\text{m}^2\cdot\text{K})$). Overfilling the sump raises churning loss $P_W$ sharply and lowers $P_T$.
2. **Shaft-mounted fan:** a fan on the high-speed input shaft blows air across external housing ribs, raising $k$ over the fan-swept area and doubling or tripling $P_T$ without external utilities.
3. **External heat exchanger or internal cooling coil:** when $P_V > P_{Q,\text{nat}}$ even with fan cooling (or in hot boiler rooms and enclosed spaces), an oil-to-water or oil-to-air cooler must remove the deficit:

$$Q_{\text{cool}} = P_V - P_{Q,\text{housing}}$$

> [!example] Example 3: Thermal rating check and auxiliary cooling load
> An industrial helical gearbox transmits $P_A = 150\ \text{kW}$ continuously at an overall mechanical efficiency of $\eta = 97\%$, with combined no-load churning and seal losses of $P_N = 1.20\ \text{kW}$. The exposed housing area is $A_c = 2.40\ \text{m}^2$, the natural-convection overall heat transfer coefficient is $k_{\text{nat}} = 15\ \text{W}/(\text{m}^2\cdot\text{K}) = 0.015\ \text{kW}/(\text{m}^2\cdot\text{K})$, ambient air is $T_{\text{amb}} = 30\ ^\circ\text{C}$, and the maximum allowable sump temperature is $T_{\text{sump,max}} = 95\ ^\circ\text{C}$.
> (a) Compute total heat generated $P_V$ and natural heat dissipation $P_{Q,\text{nat}}$ at $95\ ^\circ\text{C}$.
> (b) Find the uncooled equilibrium sump temperature, the required auxiliary cooling capacity $Q_{\text{cool}}$, and the gearbox's natural thermal power rating $P_T$ at $30\ ^\circ\text{C}$ ambient.
>
> **Solution:**
>
> Heat generated at $150\ \text{kW}$:
> $$P_L = P_A (1 - \eta) = (150\ \text{kW})(1 - 0.97) = 4.50\ \text{kW}$$
> $$P_V = P_L + P_N = 4.50\ \text{kW} + 1.20\ \text{kW} = 5.70\ \text{kW}$$
>
> Natural heat dissipation at $\Delta T = 95\ ^\circ\text{C} - 30\ ^\circ\text{C} = 65\ \text{K}$:
> $$P_{Q,\text{nat}} = k_{\text{nat}} \, A_c \, \Delta T = \left(0.015\ \frac{\text{kW}}{\text{m}^2\cdot\text{K}}\right)(2.40\ \text{m}^2)(65\ \text{K}) = 2.34\ \text{kW}$$
>
> Uncooled equilibrium sump temperature ($P_V = k_{\text{nat}} A_c (T_{\text{eq}} - T_{\text{amb}})$):
> $$T_{\text{eq}} = 30\ ^\circ\text{C} + \frac{5.70\ \text{kW}}{(0.015\ \text{kW}/(\text{m}^2\cdot\text{K}))(2.40\ \text{m}^2)} = 30\ ^\circ\text{C} + 158.3\ \text{K} = 188.3\ ^\circ\text{C}$$
>
> Required auxiliary cooling capacity to hold $95\ ^\circ\text{C}$:
> $$Q_{\text{cool}} = P_V - P_{Q,\text{nat}} = 5.70\ \text{kW} - 2.34\ \text{kW} = 3.36\ \text{kW}$$
>
> Natural thermal power rating $P_T$ (setting $P_T (1 - \eta) + P_N = P_{Q,\text{nat}}$):
> $$P_T = \frac{P_{Q,\text{nat}} - P_N}{1 - \eta} = \frac{2.34\ \text{kW} - 1.20\ \text{kW}}{1 - 0.97} = 38.0\ \text{kW}$$
>
> > [!success] Answer
> > (a) $P_V = 5.70\ \text{kW}$ generated vs. $P_{Q,\text{nat}} = 2.34\ \text{kW}$ dissipated.
> > (b) Without cooling, the sump would climb to $188.3\ ^\circ\text{C}$ (far above $95\ ^\circ\text{C}$). Auxiliary cooling must remove $Q_{\text{cool}} = 3.36\ \text{kW}$, because the natural thermal rating at $30\ ^\circ\text{C}$ ambient is only $P_T = 38.0\ \text{kW}$.

---

## 4. Seal selection, surface requirements, and power loss

### 4.1 Contacting radial lip seals (DIN 3760 / ISO 6194-1)

Shaft seals keep lubricating oil inside the housing and block dust and water from entering. The primary selection parameter is shaft circumferential surface speed $v$ at the seal lip:

$$v = \frac{\pi \, d_s \, N}{60{,}000} \quad (\text{m/s},\ d_s\text{ in mm},\ N\text{ in rpm})$$

Standard DIN 3760 / ISO 6194-1 radial lip seals use an elastomer sealing lip tensioned by a garter spring. Common configurations include **Form A** (rubber-covered OD for easy installation in split or rough bores), **Form B** (metal-cased OD for rigid press fits), **Form AS / BS** (adds a secondary non-spring dust lip), and **Form C** (double metal case for large diameters).

| Seal type / material | Temperature range (${}^\circ\text{C}$) | Surface speed limit ($\text{m/s}$) | Oil compatibility | Shaft finish and hardness requirements |
|---|---|---|---|---|
| **NBR (Nitrile) lip seal** | $-40$ to $+100$ | $\le 12$ | Mineral oils, grease (poor with synthetic polyglycols) | $R_a = 0.2$ to $0.8\ \mu\text{m}$, $\ge 45\ \text{HRC}$, ISO h11 |
| **FKM (Fluoroelastomer / Viton)** | $-20$ to $+200$ | $\le 38$ | Mineral and synthetic oils, high temperatures | $R_a = 0.2$ to $0.8\ \mu\text{m}$, $\ge 45\ \text{HRC}$ ($55+$ high speed) |
| **PTFE lip seal** | $-80$ to $+250$ | $30$ to $100$ | Aggressive chemicals, dry-running / low lubrication | $R_a = 0.1$ to $0.4\ \mu\text{m}$, $\ge 58$ to $62\ \text{HRC}$ |
| **Labyrinth (LER) / Taconite (TA)** | $-40$ to $+100$ (if NBR ring used) | No speed limit (non-contacting) | Splash oil (LER); grease-purged dust barrier (TA) | Standard turned finish ($R_a \le 3.2\ \mu\text{m}$), ISO h8/h9 |

![[seal_selection_speed_map.webp|480]]
*Operating envelope of DIN 3760 / ISO 6194-1 shaft seals across surface speed and temperature, with the input and output shafts from Example 4 plotted.*

> [!tip] Quick fact
> Radial lip seals are unpressurized components rated for $\le 0.05\ \text{MPa}$ ($0.5\ \text{bar}$) maximum differential pressure. Every sealed gearbox needs a **breather** (ideally a desiccant breather in humid or dusty plants) so air expansion during warm-up does not blow the lip seals out.

Two manufacturing details decide whether a lip seal leaks on day one:
1. **Zero-lead plunge grinding:** the seal journal must be plunge-ground ($R_a = 0.2$ to $0.8\ \mu\text{m}$) rather than traverse-ground or turned, because helical machining marks act like a screw thread that pumps oil straight past the lip.
2. **Housing bore and shaft tolerances:** standard elastomeric seals specify ISO **H8** housing bores ($R_a = 1.6$ to $6.3\ \mu\text{m}$) and ISO **h11** shaft journals.

For thermal heat-balance estimates, the frictional power loss $P_{S,i}$ (in $\text{W}$) of an oil-lubricated elastomer lip seal scales with the square of shaft diameter $d_s$ ($\text{mm}$) and speed $N$ ($\text{rpm}$):

$$P_{S,i} \approx 7.69 \times 10^{-6} \, d_s^2 \, N \quad (\text{W})$$

Real seal drag can vary by a factor of two depending on lip preload, elastomer compound, and oil viscosity, so this formula is an engineering baseline for thermal budgets.

### 4.2 Non-contacting labyrinth and taconite seals

When shaft speed exceeds elastomer limits, when zero seal drag is needed, or when abrasive dust destroys rubber lips, designers replace or back up lip seals with non-contacting designs:

Labyrinth seals (LER) use a tortuous radial/axial gap between stationary and rotating rings. Friction loss and shaft wear are zero, and circumferential speed has no limit, though they require horizontal mounting and controlled oil levels because there is no physical contact barrier against submerged oil.

Taconite seals (TA) combine an inner radial shaft seal (to retain gearbox oil) with an outer grease-filled labyrinth and lamellar/V-ring dust barrier. They are used on mining and quarry conveyors, tolerate up to $0.3^\circ$ misalignment, and require periodic grease-gun purging through a housing nipple to flush out abrasive particles.

> [!example] Example 4: Seal selection, surface speed, and friction loss
> An industrial helical gearbox runs at a sump temperature of $95\ ^\circ\text{C}$. Its input shaft has diameter $d_{\text{in}} = 100\ \text{mm}$ at $N_{\text{in}} = 1800\ \text{rpm}$, and its output shaft has diameter $d_{\text{out}} = 160\ \text{mm}$ at $N_{\text{out}} = 180\ \text{rpm}$.
> (a) Compute the shaft surface speed at each seal and select an appropriate DIN 3760 elastomer material.
> (b) Estimate the combined friction power loss of both lip seals.
>
> **Solution:**
>
> Shaft circumferential speeds:
> $$v_{\text{in}} = \frac{\pi (100\ \text{mm})(1800\ \text{rpm})}{60{,}000} = 9.42\ \text{m/s}$$
> $$v_{\text{out}} = \frac{\pi (160\ \text{mm})(180\ \text{rpm})}{60{,}000} = 1.51\ \text{m/s}$$
>
> Both surface speeds fall below NBR's $12\ \text{m/s}$ limit, but the sump temperature ($95\ ^\circ\text{C}$) sits right against NBR's $100\ ^\circ\text{C}$ ceiling where local under-lip friction heating pushes lip temperature higher. Select **FKM (Viton)** ($-20$ to $+200\ ^\circ\text{C}$, $\le 38\ \text{m/s}$) for the input seal (and both seals if synthetic oil is used).
>
> Estimated lip-seal friction power loss:
> $$P_{S,\text{in}} = 7.69 \times 10^{-6} (100\ \text{mm})^2 (1800\ \text{rpm}) = 138.4\ \text{W}$$
> $$P_{S,\text{out}} = 7.69 \times 10^{-6} (160\ \text{mm})^2 (180\ \text{rpm}) = 35.4\ \text{W}$$
> $$P_{S,\text{total}} = 138.4\ \text{W} + 35.4\ \text{W} = 173.8\ \text{W}\ (0.174\ \text{kW})$$
>
> > [!success] Answer
> > (a) $v_{\text{in}} = 9.42\ \text{m/s}$ and $v_{\text{out}} = 1.51\ \text{m/s}$; specify **FKM (Viton)** on the high-speed input shaft due to $95\ ^\circ\text{C}$ sump heat plus under-lip temperature rise.
> > (b) Estimated total lip-seal power loss is $173.8\ \text{W}$ ($0.174\ \text{kW}$).

---

## Self-checks

> [!question]- Self-check 1: Why does locking both ends of a long helical shaft with deep-groove ball bearings cause early failure?
> > [!success]- Answer
> > Gear mesh and bearing losses heat the shaft above the housing temperature, creating differential elongation $\Delta L_{\text{diff}} = L \alpha (\Delta T_{\text{shaft}} - \Delta T_{\text{housing}})$. If both bearings are clamped axially, that expansion converts into heavy parasitic axial thrust, which eliminates internal clearance and causes rapid spalling or seizure.

> [!question]- Self-check 2: A designer switches a gearbox housing from structural steel ($250\ \text{MPa}$ yield) to high-strength alloy steel ($500\ \text{MPa}$ yield) without changing wall thickness or rib layout. How much does gear-mesh misalignment drop?
> > [!success]- Answer
> > Almost zero. Ordinary carbon and alloy steels share nearly the same elastic modulus ($E \approx 210\ \text{GPa}$). Yield strength prevents permanent yielding, whereas elastic housing deflection under torque depends on $EI$ (elastic modulus and rib/wall geometry).

> [!question]- Self-check 3: A $120\ \text{kW}$ industrial helical reducer has a mechanical rating of $160\ \text{kW}$ and a natural thermal rating of $85\ \text{kW}$ at $25\ ^\circ\text{C}$ ambient. Can it run continuously at $120\ \text{kW}$ without auxiliary cooling?
> > [!success]- Answer
> > No. Because continuous transmitted power ($120\ \text{kW}$) exceeds the natural thermal rating ($85\ \text{kW}$), oil sump temperature will climb past $95\ ^\circ\text{C}$ and thin the oil film. It requires a shaft-mounted fan or an external oil cooler sized for the heat deficit.

> [!question]- Self-check 4: Why must a radial lip seal journal be plunge-ground rather than turned or traverse-ground?
> > [!success]- Answer
> > Turning and traverse grinding leave spiral feed marks (axial lead) on the shaft surface that act like a screw pump and force oil past the elastomer lip during rotation. Plunge grinding produces a zero-lead finish ($R_a = 0.2$ to $0.8\ \mu\text{m}$).

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **System ratio and stage torque chain:**
   - Multiply stage ratios ($i_{\text{total}} = i_1 i_2$) and multiply stage efficiencies ($\eta_{\text{total}} = \eta_1 \eta_2$). Never add ratios or assume single-stage efficiency applies to multi-stage drives.
   - Use $T = 9550\,P / N$ ($\text{kW}$, $\text{rpm}$ $\to$ $\text{N}\cdot\text{m}$) at the input, then $T_{j+1} = T_j i_j \eta_j$.
2. **Differential thermal growth check:**
   - Compute $\Delta L_{\text{diff}} = L \alpha (\Delta T_{\text{shaft}} - \Delta T_{\text{housing}})$ with $\alpha = 12 \times 10^{-6}\ \text{K}^{-1}$ for steel. Confirm the non-locating bearing float $s$ exceeds $\Delta L_{\text{diff}}$.
3. **Housing stiffness and tooth offset:**
   - Check end-to-end edge offset $\Delta = b \theta$ ($\theta$ in radians; $1\ \text{mrad} = 10^{-3}\ \text{rad}$).
   - Compare identical-geometry elastic deflections using $\delta_2 / \delta_1 = E_1 / E_2$ ($E_{\text{steel}} \approx 210\ \text{GPa}$, $E_{\text{grey iron}} \approx 110\ \text{GPa}$).
4. **Thermal rating heat balance:**
   - Set $P_V = P_A(1 - \eta) + P_N$ equal to $P_Q = k A_c (T_{\text{sump}} - T_{\text{amb}})$.
   - Check which sump limit applies to the question: **$95\ ^\circ\text{C}$** for ISO/TR 14179-1 / AGMA 6013 enclosed industrial gearboxes ($25\ ^\circ\text{C}$ ambient), or **$60\ ^\circ\text{C}$** for Khurmi textbook worm-gear problems.
   - If $P_V > P_{Q,\text{nat}}$, required cooler capacity is $Q_{\text{cool}} = P_V - P_{Q,\text{nat}}$.
5. **Shaft seal speed check:**
   - Compute $v = \pi d_s N / 60{,}000$ ($d_s$ in $\text{mm}$, $N$ in $\text{rpm}$). Check against $12\ \text{m/s}$ (NBR) and $38\ \text{m/s}$ (FKM), and remember $100\ ^\circ\text{C}$ vs. $200\ ^\circ\text{C}$ limits.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units and notes |
|---|---|---|
| Overall gear ratio and efficiency | $i_{\text{total}} = \prod i_j$, $\ \eta_{\text{total}} = \prod \eta_j$ | Dimensionless |
| Balanced two-stage split | $i_1 = i_2 = \sqrt{i_{\text{total}}}$ | Compact split biases $i_1 > i_2$ |
| Stage torque | $T = \dfrac{9550\,P}{N}$, $\ T_{j+1} = T_j i_j \eta_j$ | $P$ in $\text{kW}$, $N$ in $\text{rpm}$, $T$ in $\text{N}\cdot\text{m}$ |
| Differential shaft expansion | $\Delta L_{\text{diff}} = L \alpha (\Delta T_{\text{shaft}} - \Delta T_{\text{housing}})$ | $\alpha_{\text{steel}} \approx 12 \times 10^{-6}\ \text{K}^{-1}$ |
| Mounted bearing clearance | $r_{\text{initial}} = r_{\text{op}} + \Delta r_{\text{fit}} + \Delta r_{\text{temp}} + \Delta r_{\text{other}}$ | Ensure $r_{\text{op}} > 0$ at operating $\Delta T$ |
| Tooth face tilt offset | $\Delta = b \, \theta$ | $b$ face width ($\text{mm}$), $\theta$ tilt ($\text{rad}$) |
| Identical-geometry deflection ratio | $\dfrac{\delta_2}{\delta_1} = \dfrac{E_1}{E_2}$ | $E_{\text{iron}} \approx 110\ \text{GPa}$, $E_{\text{steel}} \approx 210\ \text{GPa}$ |
| Cast-iron wall thickness (empirical) | $t \approx 0.003\,a + 5\ \text{mm}$ | $a$ center distance ($\text{mm}$); $6$ to $12\ \text{mm}$ min |
| Heat balance | $P_V = P_A(1 - \eta) + P_N = k A_c (T_{\text{sump}} - T_{\text{amb}})$ | $k$ in $\text{kW}/(\text{m}^2\cdot\text{K})$, $A_c$ in $\text{m}^2$ |
| Auxiliary cooling load | $Q_{\text{cool}} = P_V - P_{Q,\text{nat}}$ | Required when $P_A > P_T$ |
| Seal surface speed | $v = \dfrac{\pi d_s N}{60{,}000}$ | $d_s$ in $\text{mm}$, $N$ in $\text{rpm}$, $v$ in $\text{m/s}$ |
| Lip-seal friction loss (baseline) | $P_{S,i} \approx 7.69 \times 10^{-6} \, d_s^2 \, N$ | $d_s$ in $\text{mm}$, $N$ in $\text{rpm}$, $P_{S,i}$ in $\text{W}$ |

---

## Appendix B. Board traps

1. **Using service factor on thermal rating:** Mechanical rating uses application service factors ($K_o$ or $S_F$), whereas thermal rating $P_T$ is checked against actual continuous transmitted power $P_A$ without multiplying by a service factor.
2. **Double-locating a shaft:** Clamping both bearings axially on a single-helical shaft or double-locating a herringbone shaft traps thermal growth or prevents apex centering.
3. **Confusing yield strength with stiffness:** Swapping mild steel for high-yield alloy steel does not reduce housing bending deflection because $E$ stays near $210\ \text{GPa}$.
4. **Mixing ISO/AGMA $95\ ^\circ\text{C}$ and Khurmi $60\ ^\circ\text{C}$ sump limits:** Match the temperature limit to the problem's standard (ISO/AGMA industrial enclosed drives vs. Khurmi textbook worm-gear checks).
5. **Omitting a gearbox breather:** Sealing a housing without a breather lets internal air pressure exceed the $0.05\ \text{MPa}$ ($0.5\ \text{bar}$) lip-seal limit as the sump warms up.

---

## Appendix C. Source index

### References used
1. **ISO/TR 14179-1:2001**, *Gears: Thermal capacity, Part 1: Rating gear drives with thermal equilibrium at $95\ ^\circ\text{C}$ sump temperature* (pp. 1–6, Clauses 2, 3, 4, 7).
2. **ANSI/AGMA 6013-A06 / B16**, *Standard for Industrial Enclosed Gear Drives* (thermal rating and no-load testing basis).
3. **KNGEAR Technical Guides**, *Gearbox Housing Stiffness and Its Effect on Gear Life* and *Locating and Floating Bearings in Large Industrial Gearboxes* (material moduli, tilt offset, locating/floating arrangements, thermal growth check).
4. **DIN 3760 / ISO 6194-1**, *Rotary shaft lip-type seals* (Form A/B/AS/BS/C, NBR/FKM/PTFE speed and temperature limits, h11/H8 tolerances, $R_a = 0.2$ to $0.8\ \mu\text{m}$ shaft finish).
5. **Schaeffler / FAG & SKF Engineering Guides**, *Other Bearing Housings* (labyrinth LER and taconite TA seals, axial displacement, mounted clearance stack-up).
6. **Khurmi & Gupta**, *A Textbook of Machine Design* (Ch. 27, 29 to 31, p. 1110, cross-referenced via [[Helical, Bevel and Worm Gears]] and [[Rolling Contact Bearings]]).

### Figure inventory

| Figure file | Section | Description |
|---|---|---|
| `gearbox_locating_floating_layout.webp` | Section 1.3 | Two-stage parallel helical gearbox showing locating/non-locating bearings and seals |
| `housing_stiffness_edge_loading.webp` | Section 2.1 | Tooth-face tilt offset $\Delta = b\theta$ and material bending deflection comparison ($1/E$) |
| `thermal_rating_heat_balance.webp` | Section 3.1 | Heat generation $P_V$ vs. natural and fan-cooled dissipation $P_Q$ at $30\ ^\circ\text{C}$ ambient |
| `seal_selection_speed_map.webp` | Section 4.1 | DIN 3760 / ISO 6194-1 shaft seal operating envelope (surface speed vs. temperature) |
