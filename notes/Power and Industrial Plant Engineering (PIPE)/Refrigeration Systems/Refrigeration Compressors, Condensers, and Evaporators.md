---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Compressors & components (refrigeration)"
subtopic:
  - Compressor types
  - Parts, valves & service
  - Capacity & displacement
  - Power & performance
  - Compressor components & drive
  - Condensers & Evaporators
concepts:
  - hermetic, semi-hermetic and open-type refrigeration compressors
  - reciprocating, rotary, screw, scroll and centrifugal refrigeration compressors
  - clearance and actual volumetric efficiency with valve throttling and suction heating
  - pull-down power peak and centrifugal non-overloading characteristic
  - capacity control (on-off, valve unloading, clearance pockets, slide valve, hot-gas bypass, inlet guide vanes)
  - heat rejection ratio (HRR) and three-zone condenser temperature profile
  - air-cooled, water-cooled and evaporative condenser sizing with LMTD and fouling
  - effect of non-condensable air in condensers and purging
  - direct-expansion (DX) versus flooded evaporators, boiling, frosting and defrosting
  - compressor-condenser-evaporator system balancing and off-design shifts
sources:
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed., Ch. 6 (Compressors, pp. 236-283), Ch. 7 (Condensers, pp. 286-306), Ch. 9 (Evaporators, pp. 319-344), Ch. 10 (System Balancing, pp. 346-365)"
  - "R. S. Capote and J. A. Mandawe, Industrial Plant Engineering Reviewer, Ch. 1 (Heat Transfer, pp. I-52 to I-60) and Ch. 5 (Refrigeration, pp. V-3 to V-97)"
  - "ALCO, Philippine ME Board Problem Book, Refrigeration section"
  - "PIPE Review Lecture, Day 9: Refrigeration, Air Conditioning, Cooling Tower and Dryer"
status: unread
board-subject: PIPE
tags:
  - refrigeration-systems
  - reading-pack
  - refrigeration-compressors
  - condensers
  - evaporators
semester: 3rd Year - 2nd Semester
needs:
  - "[[Vapor Compression Refrigeration]]"
  - "[[Compressors]]"
---

# Refrigeration Compressors, Condensers, and Evaporators

> [!abstract] Overview
> - **Section 1** compares refrigeration compressor enclosures (hermetic, semi-hermetic, open-type) and machine families (reciprocating, rotary, helical screw, scroll, centrifugal), tying construction details to refrigerant chemistry, oil handling, and capacity range.
> - **Section 2** extends volumetric efficiency to real suction and discharge valve pressure drops and cylinder suction heating, maps reciprocating pull-down power peaks against centrifugal non-overloading behavior, and covers capacity control (Worked Examples 1 to 3).
> - **Section 3** covers condenser heat rejection ratio (HRR), the three internal heat-transfer zones, air-cooled, water-cooled, and evaporative condenser sizing with LMTD and fouling resistance, and the head-pressure penalty of non-condensable air (Worked Examples 4 to 6).
> - **Section 4** contrasts direct-expansion (DX) and flooded evaporators, boiling and oil-return behavior, frosting and defrosting methods, and chiller area sizing (Worked Example 7).
> - **Section 5** joins the compressor, condenser, and evaporator into a system balance chart so you can predict how evaporating temperature and plant capacity shift when ambient temperature, cooling load, or coil frost changes (Worked Example 8).

**Sources.** C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (cited as *Arora Ch. 6, p. 242*); R. S. Capote and J. A. Mandawe, *Industrial Plant Engineering Reviewer* (cited as *Capote & Mandawe, Ch. 5, p. V-94*); ALCO *PIPE Book* (cited as *ALCO Refrigeration*); PIPE Review Lecture Day 9 (cited as *Day 9 Lecture*).

**How to read this pack.** Section 1 and the first halves of Sections 3 and 4 are hardware and physical mechanism. Section 2, the sizing halves of Sections 3 and 4, and Section 5 are calculation-heavy; follow the worked examples with a calculator.

**Assumed background.** Basic vapor-compression cycle enthalpies, COP, tons of refrigeration, and ideal clearance volumetric efficiency come from [[Vapor Compression Refrigeration]]. General gas compression thermodynamics, multistage intercooling, Euler turbomachinery work, and surge fundamentals come from [[Compressors]]. Log mean temperature difference (LMTD) and thermal resistance networks come from [[Conduction, Convection, Radiation and Heat Exchangers]].

---

## 1. Refrigeration compressor enclosures and types

A refrigeration compressor sits in a **closed, pressurized refrigerant loop** filled with both refrigerant vapor and lubricating oil. Unlike an industrial air compressor that draws atmospheric air and vents moisture to a receiver, a refrigeration compressor must contain toxic or high-pressure vapor without leaking to the room, tolerate oil circulating through the discharge line and returning via the suction line, and survive cold liquid droplets that occasionally escape the evaporator. Every construction feature in a refrigeration compressor exists to solve one of those three hardware constraints. *(Arora Ch. 6, pp. 236, 256; Capote & Mandawe, Ch. 5, p. V-3)*

### 1.1 Enclosure configurations

The first split in refrigeration hardware is where the electric motor lives relative to the pressurized refrigerant vapor.

> [!info] Hermetic, semi-hermetic, and open-type compressors
> **Welded hermetic compressor:** The electric motor and compressor sit on a single shaft inside a welded steel dome. Incoming cool suction vapor flows directly over the motor windings to cool them; this layout eliminates any shaft seal. Used in small unitary appliances (domestic refrigerators, window and split air conditioners) up to roughly 10 to 15 TR; a motor burnout requires replacing the entire dome.
>
> **Semi-hermetic (accessible hermetic) compressor:** The motor and compressor still share a common housing cooled by suction gas with no shaft seal, but bolted cylinder heads, stator covers, and crankcase plates allow field repair of valves, pistons, and windings. Standard in commercial refrigeration and packaged chillers from roughly 5 to 150 TR.
>
> **Open-type compressor:** The crankshaft extends through the crankcase wall to an external motor or engine via a direct coupling or V-belt drive. A mechanical **shaft seal** (stationary bellows or rotary carbon-nose seal) keeps refrigerant inside and air outside. Mandatory for **ammonia (R-717)** systems, because ammonia attacks copper motor windings in the presence of moisture.
>
> *(Arora Ch. 6, Sec. 6.8, p. 256; Capote & Mandawe, Ch. 5, p. V-3)*

> [!tip] Quick fact
> - **Ammonia (R-717)** uses **open-type** compressors with **steel or cast-iron** components because ammonia corrodes copper and brass in the presence of moisture.
> - **Hermetic and semi-hermetic** compressors reject their motor electrical losses into the suction refrigerant, which raises the condenser **heat rejection factor (HRF)** above that of an open-type compressor at the same evaporating and condensing temperatures.
> - When adjusting V-belts on an open-type belt-driven compressor, standard maintenance practice leaves roughly **1/2 inch (13 mm) of belt slack** at mid-span to avoid bearing overload while preventing slip.

![[refrig-compressor-types-enclosures.webp|480]]
*Figure 1. Typical cooling capacity application bands (log scale) for the five refrigeration compressor families alongside the three enclosure configurations. *(Built from Arora Ch. 6, pp. 236-268)***

### 1.2 Positive-displacement refrigeration compressors

In all positive-displacement compressors, a fixed trapped volume of suction vapor is mechanically reduced until its pressure exceeds the discharge line pressure (or reaches a fixed discharge port).

**Reciprocating compressors** remain the workhorse from fractional tonnage up to about 250 TR in multi-cylinder V and W banks. Their most vulnerable moving parts are the **suction and discharge valves**, typically thin, low-inertia **reed valves** or **ring-plate valves** seated in the cylinder head. Low valve mass minimizes pressure drop across the ports during high-speed opening and closing. To protect the head and connecting rods against **liquid slugging** (incompressible liquid refrigerant entering the cylinder), industrial ammonia and large commercial compressors fit a spring-loaded **safety head**: the entire discharge-valve assembly lifts off its seat when cylinder pressure spikes so the liquid escapes without shattering the piston. Cast-iron pistons with a radial clearance of about $0.0004\text{ cm/cm}$ of bore can seal without rings in small units, whereas aluminum pistons always require compression and oil-control rings. *(Arora Ch. 6, Sec. 6.8, p. 256)*

Lubrication is either **splash feed** (dippers on the connecting-rod caps in small units) or **forced feed** (gear oil pump driven off the crankshaft in larger multi-cylinder units). During off-cycles, refrigerant migrates to the coldest vessel in the plant and dissolves into the crankcase oil; at startup, the sudden pressure drop makes the oil foam violently and carry out into the system. A **crankcase heater** keeps the oil sump slightly warmer than the coldest part of the system during shutdown so liquid refrigerant boils out before startup.

**Rotary compressors** (rolling-piston and sliding-vane designs) eliminate suction valves and clearance re-expansion pockets, giving high volumetric efficiency up to about 5 TR in room air conditioners and small appliances. In a **rolling-piston** unit, an eccentric roller orbits inside a stationary cylinder while a spring-loaded divider blade separates suction from discharge. Its theoretical displacement per revolution is purely geometric:

$$V_p = \frac{\pi}{4} H (A^2 - B^2)$$

where $A$ is the cylinder inner diameter, $B$ is the roller outer diameter, and $H$ is the cylinder height. In a **sliding-vane** unit, a slotted rotor sits off-center inside the cylinder and centrifugal force pushes sliding vanes against the cylinder wall. Both designs rely on an oil film to seal the high-pressure side from the low-pressure side; when the compressor stops, that seal breaks and pressures equalize, which lowers starting torque. *(Arora Ch. 6, Sec. 6.9, pp. 256-257)*

**Helical screw compressors** bridge medium-to-large industrial plants (20 to 1200 TR). Two meshed helical rotors rotate inside a close-clearance casing: the **male rotor** carries lobes (commonly 4) and drives the **female rotor** carrying gullies (commonly 6) that turns at $4/6 = 2/3$ of male speed. As the rotors unmesh at the suction end, vapor fills the interlobe pocket; as remeshing advances toward the discharge end, the trapped volume shrinks continuously until it uncovers the discharge port. There are **no suction or discharge valves** and zero clearance volume, so there is no clearance re-expansion loss. Large quantities of cooled oil are injected directly into the compression chamber to seal rotor clearances, lubricate the mesh, and absorb compression heat, keeping discharge temperatures low even at high pressure ratios (an external oil separator and oil cooler are therefore mandatory). Because the discharge port position sets a fixed **built-in volume ratio** $V_i$, operating far from the matched pressure ratio causes over-compression or under-compression losses (developed in [[Compressors]], Section 8.1). *(Arora Ch. 6, Sec. 6.10, pp. 257-259)*

**Scroll compressors** (1 to 60 TR, dominant in split air conditioners, VRF systems, and small chillers) pair one **fixed involute spiral** with an identical **orbiting spiral** driven $180^\circ$ out of phase without rotating on its own axis. Crescent-shaped gas pockets form at the outer perimeter and move steadily inward toward the central discharge port while shrinking in volume. Several pockets compress simultaneously at different stages, producing smooth, low-vibration torque with no suction valves, high volumetric efficiency, and good tolerance to small amounts of liquid slugging because the orbiting scroll can separate slightly axially or radially to relieve excess pressure. *(Arora Ch. 6, Sec. 6.11, pp. 259-260)*

### 1.3 Centrifugal refrigeration compressors

**Centrifugal compressors** are dynamic (turbo) machines used in large chilled-water plants (100 to 5000+ TR). A high-speed impeller accelerates refrigerant vapor radially outward, adding kinetic energy that a stationary diffuser and volute convert into static pressure head. Because pressure rise per stage scales with impeller tip speed squared ($u_2^2$) and refrigerant molecular weight, centrifugal chillers work best with **high-molecular-weight, large-specific-volume refrigerants** such as low-pressure **R-123** (historically **R-11**) or medium-pressure **R-134a**. *(Arora Ch. 6, Sec. 6.12, pp. 260-268)*

> [!tip] Quick fact
> - Low-pressure centrifugal chillers (**R-11**, **R-123**) operate below atmospheric pressure in the evaporator (vacuum), so they require an automatic **purge unit** to remove inward-leaking air and moisture from the condenser.
> - Centrifugal compressors suffer **surging** (periodic flow reversal with loud pounding and vibration) when load falls too low at high condensing head.

| Compressor family | Mechanism | Typical capacity | Valves / clearance | Primary capacity control |
| :--- | :--- | :--- | :--- | :--- |
| **Reciprocating** | Piston in cylinder | 0.25 to 250 TR | Reed/ring valves; 3 to 6% clearance | On-off, suction-valve unloading, VFD |
| **Rolling-piston / vane** | Eccentric roller or vanes | 0.25 to 5 TR | Discharge valve only; negligible clearance | On-off, inverter VFD |
| **Scroll** | Fixed + orbiting spirals | 1 to 60 TR | Valveless (check valve at discharge); near-zero clearance | Inverter VFD, digital axial unloading |
| **Helical screw** | Meshed male/female rotors | 20 to 1200 TR | Valveless; fixed built-in volume ratio | **Slide valve** (stepless 10 to 100%), VFD |
| **Centrifugal** | Impeller + diffuser | 100 to 5000+ TR | Valveless; dynamic head machine | **Pre-rotation inlet guide vanes**, VFD |

---

## 2. Volumetric efficiency and capacity control

In [[Vapor Compression Refrigeration]] (Section 5) and [[Compressors]] (Section 3.2), clearance volumetric efficiency was derived for an ideal cylinder with zero valve pressure drop and zero wall heating. In a real refrigeration compressor, three additional physical effects reduce the mass of refrigerant pumped per revolution: pressure drop across the suction and discharge valves, heat absorbed by cool suction vapor from hot cylinder walls and discharge passages, and internal leakage past piston rings and valves. *(Arora Ch. 6, Sec. 6.3, pp. 242-246)*

### 2.1 Clearance and actual volumetric efficiency

> [!info] Clearance volumetric efficiency and minimum suction pressure
> **Clearance volumetric efficiency** ($\eta_{cv}$) accounts only for the re-expansion of high-pressure vapor trapped in the clearance volume $V_c = C V_p$ before the suction valve can open:
>
> Formula: $\eta_{cv} = 1 + C - C \left(\frac{p_2}{p_1}\right)^{1/n} = 1 + C - C \left(\frac{v_1}{v_2}\right)$
>
> At fixed discharge pressure $p_2$, $\eta_{cv}$ falls to zero when the clearance gas expands all the way to bottom dead center, defining the **minimum possible suction pressure**:
>
> Formula: $p_{1,\min} = \frac{p_2}{(1 + 1/C)^n}$
>
> Units: $C$ dimensionless (typically 0.03 to 0.06), $p_1, p_2$ absolute pressure (kPa or bar), $n$ polytropic re-expansion exponent.
>
> *(Arora Ch. 6, Eqs. 6.12 to 6.13, pp. 242-243)*

Now add the two real-machine effects that board and textbook problems test explicitly:

1. **Valve throttling ($\Delta p_s$ and $\Delta p_d$).** To force vapor into the cylinder through the spring-loaded suction valve, the cylinder pressure $p_1'$ must drop below suction-flange pressure $p_1$ by $\Delta p_s$: $p_1' = p_1 - \Delta p_s$. Similarly, to push vapor out past the discharge valve, cylinder discharge pressure $p_2'$ must rise above condenser pressure $p_2$ by $\Delta p_d$: $p_2' = p_2 + \Delta p_d$. This raises the internal pressure ratio to $p_2'/p_1'$ (shrinking the clearance bracket) and reduces the vapor density inside the cylinder at the end of suction by the factor $p_1'/p_1$.
2. **Suction heating ($T_1 \to T_1'$).** Cool suction vapor enters a warm cylinder block and picks up heat before compression starts and expands its specific volume by the ratio $T_1'/T_1$ under the ideal-gas approximation.

Combining clearance re-expansion, valve pressure drops, and cylinder suction heating yields the **total (actual) volumetric efficiency** (excluding leakage):

$$\eta_v = \left(\frac{p_1'}{p_1}\right) \left(\frac{T_1}{T_1'}\right) \left[ 1 + C - C \left(\frac{p_2'}{p_1'}\right)^{1/n} \right]$$

where $T_1$ and $T_1'$ are absolute temperatures in K. Once $\eta_v$ is known, actual suction volume flow, mass flow rate, and piston displacement connect directly:

$$\dot{V}_1 = \dot{m} v_1 = \eta_v \dot{V}_p, \qquad \dot{V}_p = z \left(\frac{\pi}{4} D^2 L\right) \frac{N}{60} \quad (\text{single-acting, } \text{m}^3/\text{s})$$

where $z$ is the number of cylinders, $D$ is bore (m), $L$ is stroke (m), and $N$ is rotational speed (rpm). For refrigeration compressors, standard design ratios are $L/D \approx 1.0$ for ammonia and $L/D \approx 0.8$ for halocarbons (R-22, R-134a), with mean piston speed $C_m = 2 L N / 60 \approx 3\text{ m/s}$ to keep valve impact velocities and wear acceptable. *(Arora Ch. 6, Sec. 6.5, pp. 247-248)*

> [!tip] Quick fact
> - Always use **absolute pressures** ($p_1, p_2$) and **absolute temperatures** ($T_1, T_1'$ in K or $^\circ$R) inside volumetric efficiency formulas.
> - **Piston displacement per ton** is $\dot{V}^* = \frac{211\, v_1}{q_0\, \eta_v}\ \text{m}^3/(\text{min}\cdot\text{TR})$ (using $1\text{ TR} = 211\text{ kJ/min}$). Dropping evaporating temperature by just $5^\circ\text{C}$ raises $v_1$ and lowers $\eta_v$; a fixed compressor loses roughly 20 to 33% of its tonnage. *(Arora Ch. 6, Eq. 6.23, p. 249)*

### 2.2 Performance curves: pull-down peak and reciprocating vs. centrifugal

Holding condensing pressure $p_k$ constant and sweeping evaporating pressure $p_0$ from $p_{0,\min}$ up to $p_k$ exposes two fundamental behaviors of a reciprocating compressor (Figure 2, left):

- **Refrigerating capacity $\dot{Q}_0$ rises steeply with $p_0$.** Higher suction pressure makes the suction vapor denser (smaller $v_1$) and lowers the pressure ratio $p_k/p_0$ (higher $\eta_v$). Both effects multiply together to pump far more mass per revolution.
- **Compressor power $\dot{W} = \dot{m} w$ passes through a maximum (the pull-down power peak).** At $p_0 = p_{0,\min}$, mass flow $\dot{m} = 0$, so $\dot{W} = 0$. At $p_0 = p_k$, pressure ratio is unity so specific work $w = 0$, again making $\dot{W} = 0$. Between those two zeros, power peaks. Most refrigeration plants operate to the left of the peak at design temperature; during warm startup (**pull-down**), evaporator pressure starts high and sweeps right through the power peak, which is why compressor motors must be sized above steady-state running power (or protected by crankcase pressure-regulating valves). *(Arora Ch. 6, Sec. 6.6, pp. 249-250)*

Comparing reciprocating and centrifugal compressors as **condensing temperature $t_k$ rises** at constant $t_0$ and constant speed $N$ reveals a sharp operational contrast (Figure 2, right):

- **Reciprocating:** Power $\dot{W}$ **increases** slightly with rising $t_k$ (risking motor overload on hot days), while capacity $\dot{Q}_0$ drops only modestly because positive displacement forces gas through even against higher head.
- **Centrifugal:** Power $\dot{W}$ **decreases** as $t_k$ rises (**non-overloading characteristic**), because higher condensing head sharply reduces impeller mass flow rate faster than specific work rises. The trade-off is that centrifugal capacity $\dot{Q}_0$ falls steeply on hot days and approaches the surge line. *(Arora Ch. 6, Sec. 6.15, pp. 281-282)*

![[refrig-compressor-performance-curves.webp|480]]
*Figure 2. Left: reciprocating compressor capacity and power versus suction-to-discharge pressure ratio showing the pull-down power peak. Right: reciprocating versus centrifugal power and capacity response to rising condensing temperature. *(Built from Arora Ch. 6, Figs. 6.6 and 6.20)***

### 2.3 Capacity control methods

Because cooling loads fluctuate while standard induction motors run at fixed synchronous speed, refrigeration compressors use dedicated unloading mechanisms:

- **On-off (start-stop) cycling:** Controlled by a thermostat or low-pressure cutout; best for small unitary equipment because induction motors lose efficiency at low part load.
- **Suction-valve unloading (finger depressors):** Most common on multi-cylinder reciprocating compressors. Hydraulic or solenoid-actuated pins hold the suction valves of paired cylinders open during the compression stroke so gas simply pumps back into the suction manifold with only friction work.
- **Clearance pockets:** Opening an auxiliary pocket in the cylinder head increases $C$; this lowers $\eta_{cv}$ and cuts capacity without throttling losses.
- **Hot-gas bypass:** Diverts high-pressure discharge gas back into the suction line or evaporator inlet through a constant-pressure valve to prevent suction pressure from dropping too low (preventing coil freeze-up). **Thermodynamically inefficient**: compressor power stays near full load and suction superheat rises.
- **Slide valve (screw compressors):** Moves axially along the rotor housing to delay the start of compression by venting suction gas back to the inlet port for stepless modulation down to 10 to 25% load.
- **Pre-rotation inlet guide vanes (centrifugal compressors):** Swirl the entering vapor in the direction of impeller rotation; this reduces Euler work and shifts the surge line to lower flows.
- **Variable-frequency drive (VFD):** Varies motor speed directly; offers the highest part-load COP on scroll, screw, and centrifugal chillers because pressure ratio drops alongside load. *(Arora Ch. 6, Sec. 6.7, pp. 253-254; Sec. 6.13.2, p. 270)*

> [!example] Worked Example 1. Clearance and actual volumetric efficiency with valve drops and suction heating *(Arora Ch. 6, Revision Exercise 6.1, p. 283)*
> An ammonia reciprocating compressor ($\gamma = 1.31$, clearance factor $C = 0.07$) operates between a condensing temperature of $35^\circ\text{C}$ ($p_2 = 13.504\text{ bar}$) and an evaporating temperature of $-15^\circ\text{C}$ ($p_1 = 2.363\text{ bar}$).
> (a) Find the ideal clearance volumetric efficiency $\eta_{cv}$ and the minimum suction pressure $p_{1,\min}$ at which capacity drops to zero.
> (b) If throttling losses are $0.15\text{ bar}$ across the suction valve and $0.25\text{ bar}$ across the discharge valve, calculate the volumetric efficiency accounting for valve pressure drops.
> (c) Test measurements give an overall volumetric efficiency of $65.2\%$ when the suction flange temperature is $10^\circ\text{C}$. Neglecting leakage, estimate the gas temperature inside the cylinder at the start of compression.
>
> **Basis.** Ideal-gas density scaling across suction valve and cylinder heating; polytropic re-expansion exponent $n = \gamma = 1.31$.
>
> **Step 1. Ideal clearance volumetric efficiency and minimum suction pressure.**
> $$\frac{p_2}{p_1} = \frac{13.504\text{ bar}}{2.363\text{ bar}} = 5.7148$$
> $$\eta_{cv} = 1 + C - C \left(\frac{p_2}{p_1}\right)^{1/\gamma} = 1 + 0.07 - 0.07(5.7148)^{1/1.31} = 1.07 - 0.2648 = 0.8052 \ (80.52\%)$$
> $$p_{1,\min} = \frac{p_2}{(1 + 1/C)^\gamma} = \frac{13.504\text{ bar}}{(1 + 1/0.07)^{1.31}} = \frac{13.504}{35.63} = 0.379\text{ bar}$$
>
> **Step 2. Volumetric efficiency with suction and discharge valve throttling.**
> $$p_1' = p_1 - \Delta p_s = 2.363 - 0.15 = 2.213\text{ bar}$$
> $$p_2' = p_2 + \Delta p_d = 13.504 + 0.25 = 13.754\text{ bar}$$
> $$\frac{p_2'}{p_1'} = \frac{13.754\text{ bar}}{2.213\text{ bar}} = 6.2151$$
> $$\eta_{v,\text{throttle}} = \left(\frac{p_1'}{p_1}\right) \left[1 + C - C \left(\frac{p_2'}{p_1'}\right)^{1/\gamma}\right] = \left(\frac{2.213}{2.363}\right) \left[1.07 - 0.07(6.2151)^{1/1.31}\right]$$
> $$\eta_{v,\text{throttle}} = (0.9365)(0.7877) = 0.7377 \ (73.77\%)$$
>
> **Step 3. Cylinder suction temperature from measured overall volumetric efficiency.**
> $$T_1 = 10 + 273.15 = 283.15\text{ K}$$
> $$\eta_v = \eta_{v,\text{throttle}} \left(\frac{T_1}{T_1'}\right) \implies T_1' = T_1 \left(\frac{\eta_{v,\text{throttle}}}{\eta_v}\right) = (283.15\text{ K}) \left(\frac{0.7377}{0.652}\right) = 320.35\text{ K} = 47.2^\circ\text{C}$$
>
> > [!success] Answer
> > (a) $\eta_{cv} = \mathbf{80.52\%}$, $p_{1,\min} = \mathbf{0.379\text{ bar}}$; (b) $\eta_{v,\text{throttle}} = \mathbf{73.77\%}$; (c) $T_1' = \mathbf{47.2^\circ\text{C}}$ ($37.2\text{ K}$ of suction-gas heating inside the hot cylinder).

> [!example] Worked Example 2. Sizing an R-22 hermetic compressor and predicting off-design capacity drop *(Arora Ch. 6, Example 6.2, pp. 250-252)*
> A two-cylinder, single-acting R-22 hermetic reciprocating compressor ($C = 0.04$, $n = 1.15$, $L/D = 0.8$, $N = 1400\text{ rpm}$) is designed for $7.5\text{ TR}$ at $4^\circ\text{C}$ evaporating and $40^\circ\text{C}$ condensing temperatures. Valve pressure drops are $\Delta p_s = 0.2\text{ bar}$ and $\Delta p_d = 0.4\text{ bar}$.
> R-22 saturation properties: at $4^\circ\text{C}$, $p_1 = 5.662\text{ bar}$, $h_1 = 406.8\text{ kJ/kg}$, $v_1 = 0.0416\text{ m}^3/\text{kg}$; at $40^\circ\text{C}$, $p_2 = 15.335\text{ bar}$, $h_3 = 249.7\text{ kJ/kg}$, isentropic discharge $h_{2s} = 431.2\text{ kJ/kg}$.
> (a) Find the theoretical compressor power, cycle COP, volumetric efficiency, bore $D$, stroke $L$, and mean piston speed $C_m$.
> (b) If the evaporating temperature drops to $-2^\circ\text{C}$ ($p_1 = 4.668\text{ bar}$, $h_1 = 404.6\text{ kJ/kg}$, $v_1 = 0.0504\text{ m}^3/\text{kg}$, $h_{2s} = 434.0\text{ kJ/kg}$) at the same $40^\circ\text{C}$ condensing temperature and speed, find the new refrigerating capacity, power, and COP.
>
> **Basis.** Simple saturation cycle ($1\text{ TR} = 3.5167\text{ kW}$); volumetric efficiency includes clearance and valve throttling.
>
> **Step 1. Design-point mass flow, power, and COP.**
> $$\dot{Q}_0 = (7.5\text{ TR})(3.5167\text{ kW/TR}) = 26.375\text{ kW}$$
> $$q_0 = h_1 - h_3 = 406.8 - 249.7 = 157.10\text{ kJ/kg}$$
> $$w = h_{2s} - h_1 = 431.2 - 406.8 = 24.40\text{ kJ/kg}, \qquad \text{COP} = \frac{157.10}{24.40} = 6.44$$
> $$\dot{m} = \frac{\dot{Q}_0}{q_0} = \frac{26.375\text{ kW}}{157.10\text{ kJ/kg}} = 0.1679\text{ kg/s}$$
> $$\dot{W} = \dot{m} w = (0.1679\text{ kg/s})(24.40\text{ kJ/kg}) = 4.10\text{ kW}$$
>
> **Step 2. Volumetric efficiency, displacement, bore, and stroke.**
> $$p_1' = 5.662 - 0.2 = 5.462\text{ bar}, \qquad p_2' = 15.335 + 0.4 = 15.735\text{ bar}$$
> $$\eta_v = \left(\frac{5.462}{5.662}\right)\left[1 + 0.04 - 0.04\left(\frac{15.735}{5.462}\right)^{1/1.15}\right] = (0.9647)(0.9396) = 0.9064 \ (90.64\%)$$
> $$\dot{V}_1 = \dot{m} v_1 = (0.1679\text{ kg/s})(0.0416\text{ m}^3/\text{kg}) = 0.00698\text{ m}^3/\text{s}$$
> $$\dot{V}_p = \frac{\dot{V}_1}{\eta_v} = \frac{0.00698\text{ m}^3/\text{s}}{0.9064} = 0.00771\text{ m}^3/\text{s} \ (0.4623\text{ m}^3/\text{min})$$
> $$\dot{V}_p = z \left(\frac{\pi}{4} D^2 (0.8 D)\right) \frac{N}{60} \implies D = \left[\frac{0.00771}{2(\pi/4)(0.8)(1400/60)}\right]^{1/3} = 0.06405\text{ m} = 64.1\text{ mm}$$
> $$L = 0.8 D = 51.2\text{ mm}, \qquad C_m = \frac{2 L N}{60} = \frac{2(0.05124\text{ m})(1400\text{ min}^{-1})}{60\text{ s/min}} = 2.39\text{ m/s}$$
>
> **Step 3. Off-design performance at $t_0 = -2^\circ\text{C}$ (same $\dot{V}_p = 0.00771\text{ m}^3/\text{s}$).**
> $$p_{1b}' = 4.668 - 0.2 = 4.468\text{ bar}$$
> $$\eta_{vb} = \left(\frac{4.468}{4.668}\right)\left[1.04 - 0.04\left(\frac{15.735}{4.468}\right)^{1/1.15}\right] = (0.9572)(0.9204) = 0.8810 \ (88.10\%)$$
> $$\dot{V}_{1b} = \eta_{vb} \dot{V}_p = (0.8810)(0.00771\text{ m}^3/\text{s}) = 0.00679\text{ m}^3/\text{s}$$
> $$\dot{m}_b = \frac{\dot{V}_{1b}}{v_{1b}} = \frac{0.00679\text{ m}^3/\text{s}}{0.0504\text{ m}^3/\text{kg}} = 0.1347\text{ kg/s}$$
> $$\dot{Q}_{0b} = \dot{m}_b(h_{1b} - h_3) = (0.1347\text{ kg/s})(404.6 - 249.7\text{ kJ/kg}) = 20.86\text{ kW} = 5.93\text{ TR}$$
> $$\dot{W}_b = \dot{m}_b(h_{2sb} - h_{1b}) = (0.1347\text{ kg/s})(434.0 - 404.6\text{ kJ/kg}) = 3.96\text{ kW}, \qquad \text{COP}_b = \frac{20.86}{3.96} = 5.27$$
>
> > [!success] Answer
> > (a) $\dot{W} = \mathbf{4.10\text{ kW}}$, $\text{COP} = \mathbf{6.44}$, $\eta_v = \mathbf{90.64\%}$, $D = \mathbf{64.1\text{ mm}}$, $L = \mathbf{51.2\text{ mm}}$ ($C_m = 2.39\text{ m/s}$, well under the $3\text{ m/s}$ ceiling).
> > (b) Dropping $t_0$ by $6^\circ\text{C}$ cuts capacity by **20.9%** (to $\mathbf{5.93\text{ TR}}$) and lowers COP to $\mathbf{5.27}$, while compressor power slips slightly to $\mathbf{3.96\text{ kW}}$ because the operating point lies to the left of the pull-down power peak.

> [!example] Worked Example 3. Twin-cylinder ammonia compressor mass flow and brake power *(Adapted from Capote & Mandawe, Ch. 5, Problem 57, p. V-72)*
> A twin-cylinder, single-acting ammonia compressor with $30\text{ cm}$ bore and $35\text{ cm}$ stroke runs at $400\text{ rpm}$ between an evaporator pressure of $227\text{ kPa}$ ($v_1 = 0.525\text{ m}^3/\text{kg}$) and a condenser pressure of $1204\text{ kPa}$. Clearance is $5\%$, compression is polytropic with $n = 1.2$, and mechanical efficiency is $\eta_m = 85\%$. Determine the piston displacement rate, clearance volumetric efficiency, ammonia mass flow rate, indicated power, and brake power.
>
> **Basis.** Polytropic steady-flow compression work $\dot{W}_{\text{ind}} = \frac{n}{n-1} p_1 \dot{V}_1 \left[(p_2/p_1)^{(n-1)/n} - 1\right]$; $1\text{ hp} = 0.746\text{ kW}$.
>
> **Step 1. Piston displacement and clearance volumetric efficiency.**
> $$\dot{V}_p = z \left(\frac{\pi}{4} D^2 L\right) \frac{N}{60} = 2 \left(\frac{\pi}{4}\right)(0.30\text{ m})^2 (0.35\text{ m}) \left(\frac{400\text{ min}^{-1}}{60\text{ s/min}}\right) = 0.3299\text{ m}^3/\text{s} \ (19.79\text{ m}^3/\text{min})$$
> $$\eta_{cv} = 1 + C - C\left(\frac{p_2}{p_1}\right)^{1/n} = 1 + 0.05 - 0.05\left(\frac{1204\text{ kPa}}{227\text{ kPa}}\right)^{1/1.2} = 1.05 - 0.2008 = 0.8492 \ (84.92\%)$$
>
> **Step 2. Suction volume flow and mass flow rate.**
> $$\dot{V}_1 = \eta_{cv} \dot{V}_p = (0.8492)(0.3299\text{ m}^3/\text{s}) = 0.2801\text{ m}^3/\text{s}$$
> $$\dot{m} = \frac{\dot{V}_1}{v_1} = \frac{0.2801\text{ m}^3/\text{s}}{0.525\text{ m}^3/\text{kg}} = 0.5336\text{ kg/s} \ (32.01\text{ kg/min})$$
>
> **Step 3. Polytropic indicated power and brake power.**
> $$\dot{W}_{\text{ind}} = \frac{1.2}{1.2 - 1} (227\text{ kPa})(0.2801\text{ m}^3/\text{s}) \left[\left(\frac{1204}{227}\right)^{0.2/1.2} - 1\right]$$
> $$\dot{W}_{\text{ind}} = (6)(63.588\text{ kW})(1.3206 - 1) = 122.31\text{ kW}$$
> $$\dot{W}_{\text{brake}} = \frac{\dot{W}_{\text{ind}}}{\eta_m} = \frac{122.31\text{ kW}}{0.85} = 143.89\text{ kW} = 192.9\text{ hp}$$
>
> > [!success] Answer
> > $\dot{V}_p = \mathbf{19.79\text{ m}^3/\text{min}}$, $\eta_{cv} = \mathbf{84.92\%}$, $\dot{m} = \mathbf{0.5336\text{ kg/s}}$, $\dot{W}_{\text{ind}} = \mathbf{122.31\text{ kW}}$, and $\dot{W}_{\text{brake}} = \mathbf{143.89\text{ kW}}$ ($\mathbf{192.9\text{ hp}}$).

---

## 3. Refrigeration condensers and heat rejection

The condenser sits on the high-pressure side directly downstream of the compressor discharge line. Hot, superheated refrigerant vapor enters at the top, gives up its energy to an external heat sink (ambient air, cooling water, or sprayed water plus air), liquefies at the saturation temperature $t_k$, and drains out the bottom toward the liquid receiver and expansion device. Without adequate condenser heat rejection, condensing pressure climbs, compressor power spikes, and the high-pressure cutout trips the plant. *(Arora Ch. 7, pp. 286-288; Capote & Mandawe, Ch. 5, p. V-26)*

### 3.1 Heat rejection ratio and the three internal zones

Inside any refrigeration condenser, the refrigerant passes through three sequential thermal zones (Figure 3, left):

1. **Desuperheating zone (~10 to 15% of $\dot{Q}_k$):** Vapor cools sensibly from compressor discharge temperature down to condensing saturation temperature $t_k$. Vapor-side heat transfer coefficient is low, but the driving temperature difference is large.
2. **Isothermal condensation zone (~80 to 85% of $\dot{Q}_k$):** Vapor condenses at constant temperature $t_k$ (for pure refrigerants) and releases latent heat $h_{fg}$ at a high film coefficient.
3. **Subcooling zone (~2 to 5% of $\dot{Q}_k$):** Condensed liquid pools across the bottom tube rows, contacting the coldest entering water or air so it leaves below $t_k$ and prevents flash gas in the liquid line ahead of the expansion valve.

> [!info] Heat Rejection Ratio (HRR) or Heat Rejection Factor (HRF)
> The **heat rejection ratio** (called **heat rejection factor**, HRF, in Capote & Mandawe and ASHRAE tables) is the ratio of condenser heat rejected to evaporator refrigerating capacity:
>
> Formula: $\text{HRR} = \frac{\dot{Q}_k}{\dot{Q}_0} = \frac{\dot{Q}_0 + \dot{W}}{\dot{Q}_0} = 1 + \frac{1}{\text{COP}}$
>
> Typical values: **1.25 to 1.35** for open-type R-22 or R-134a air-conditioning systems ($t_0 \approx 5^\circ\text{C}$, $t_k \approx 40^\circ\text{C}$); slightly higher (**1.30 to 1.45**) for hermetic compressors because motor losses enter the suction gas.
>
> *(Arora Ch. 7, Eq. 7.1, p. 286; Capote & Mandawe, Ch. 5, Problem 89, p. V-94)*

### 3.2 Condenser types and cooling-medium balances

Condensers are grouped into three families by their cooling medium *(Arora Ch. 7, Sec. 7.2, pp. 286-288; Capote & Mandawe, Ch. 5, p. V-26)*:

- **Air-cooled condensers:** Refrigerant flows inside finned tubes while air moves across the exterior by natural convection (wire-and-tube or plate-and-tube backs on domestic refrigerators) or forced convection by propeller/centrifugal fans (window, split, and packaged units). Forced-convection designs typically use **5 to 7 fins/cm**, **2 to 5 m/s** air face velocity, and **10 to 15 $\text{m}^2$ of total finned surface per TR**. They eliminate water piping and scaling, but air's low heat capacity produces higher condensing temperatures ($t_k$ typically $10\text{ to }15^\circ\text{C}$ above ambient dry-bulb) and higher compressor power.
- **Water-cooled condensers:** Built in three standard geometries: **shell-and-tube** (water inside multi-pass tubes, refrigerant condensing in the shell; bottom of the shell also doubles as a liquid receiver and subcooler), **shell-and-coil** (welded shell with internal water coil, hard to clean mechanically), and **double-tube** (counterflow concentric pipes, refrigerant in annulus, water in inner tube). **Copper tubes** are standard for halocarbons (R-22, R-134a), while **steel tubes** are required for ammonia. Water-cooled condensers pair with a **cooling tower** so condensing temperature tracks ambient wet-bulb rather than dry-bulb and lowers compressor power.
- **Evaporative condensers:** Combine a condenser coil and a cooling tower inside one casing. Water sprays over bare refrigerant coils while a fan draws air upward; heat passes from condensing refrigerant through the tube wall into the falling water film and then into the air stream primarily as latent heat of water evaporation. Widely used in **large ammonia industrial plants** because they reject heat near the ambient wet-bulb temperature with far less water pumping than a separate shell-and-tube plus cooling tower, and ammonia's low cost offsets the larger refrigerant charge inside the coil.

> [!tip] Quick fact
> - **Water-cooled condenser balance:** $\dot{Q}_k = \dot{m}_w c_{pw} \Delta t_w$ (SI, $c_{pw} = 4.187\text{ kJ/(kg}\cdot\text{K)}$); in USCS board problems, $\dot{Q}_k\text{ (Btu/h)} = 500 \times \text{gpm} \times \Delta t_w\ (^\circ\text{F})$ (from $8.33\text{ lb/gal} \times 60\text{ min/h} \times 1.0\text{ Btu/(lb}\cdot^\circ\text{F)} = 499.8 \approx 500$).
> - **Air-cooled condenser balance:** $\dot{Q}_k = \dot{m}_a c_{pa} \Delta t_a$ (SI, $c_{pa} \approx 1.005\text{ kJ/(kg}\cdot\text{K)}$); in USCS board problems, $\dot{Q}_k\text{ (Btu/h)} = 1.08 \times \text{cfm} \times \Delta t_a\ (^\circ\text{F})$ (from $0.075\text{ lb/ft}^3 \times 60\text{ min/h} \times 0.24\text{ Btu/(lb}\cdot^\circ\text{F)} = 1.08$).
> - **Double-shell** is NOT a standard water-cooled refrigeration condenser type (the three standard types are **shell-and-tube**, **shell-and-coil**, and **double-tube**).

### 3.3 Condenser sizing and fouling

Because condensation is nearly isothermal at $t_k$, the heat-transfer rate across a condenser of area $A_o$ and overall heat-transfer coefficient $U_o$ is governed by the **log mean temperature difference (LMTD)**:

$$\dot{Q}_k = U_o A_o \Delta T_{\text{lm}}, \qquad \Delta T_{\text{lm}} = \frac{\Delta T_{\max} - \Delta T_{\min}}{\ln(\Delta T_{\max} / \Delta T_{\min})}$$

where $\Delta T_{\max} = t_k - t_{\text{in}}$ and $\Delta T_{\min} = t_k - t_{\text{out}}$ for the cooling fluid (water or air). The overall thermal resistance based on outside tube area $A_o$ adds the refrigerant condensing film, tube wall conduction, inside water-side film, and inside/outside **fouling resistances** ($R_f$):

$$\frac{1}{U_o} = \frac{1}{h_o} + R_{f,o} + \frac{D_o \ln(D_o/D_i)}{2 k_w} + \frac{D_o}{D_i}\left(\frac{1}{h_i} + R_{f,i}\right)$$

Typical water-side design fouling factors are $R_{f,i} = 0.00009\text{ m}^2\cdot\text{K/W}$ for copper tubes in halocarbon condensers and up to $0.00018\text{ to }0.0009\text{ m}^2\cdot\text{K/W}$ for steel tubes in ammonia condensers depending on water treatment. *(Arora Ch. 7, Sec. 7.3, pp. 288-294)*

**Influence of non-condensable air inside condensers.** Air has a boiling point far below refrigeration temperatures, so any air leaking into low-pressure suction lines accumulates inside the condenser. Even **1% air by volume** can cut the condensing heat-transfer coefficient $h_o$ by **up to 50%**, because stagnant air blankets the tube surface and blocks refrigerant vapor diffusion. Head pressure rises for two stacked reasons: (1) higher required $\Delta T$ across the fouled film forces $t_k$ and $p_k$ upward, and (2) Dalton's law adds the partial pressure of air directly on top of $p_k$. Purge valves sit at the **top of the condenser or receiver** where non-condensables collect; when purging an ammonia condenser into a bucket of water, air makes a dull bubbling sound while ammonia dissolving into water switches sharply to a loud **cracking sound** once purging is complete. *(Arora Ch. 7, Sec. 7.3.7, pp. 294-295)*

![[condenser-temperature-profile-and-types.webp|480]]
*Figure 3. Left: three-zone refrigerant temperature profile against counterflow cooling water in a condenser. Right: cross-sectional schematic of a two-pass water-cooled shell-and-tube condenser showing the bottom subcooling pool and top purge connection. *(Built from Arora Ch. 7, Figs. 7.1 and 7.3)***

> [!example] Worked Example 4. Condenser load via HRF, cooling-water gpm, and air-cooled cfm *(Capote & Mandawe, Ch. 5, Problems 89, 90, and 93, pp. V-94 to V-96)*
> (a) Estimate the condenser load for an open-type compressor with a cooling capacity of $16{,}500\text{ Btu/h}$ and a heat rejection factor of $1.32$.
> (b) A water-cooled condenser rejects $150{,}000\text{ Btu/h}$ with a $10^\circ\text{F}$ water temperature rise. Find the required water flow rate in gpm.
> (c) An air-cooled condenser rejects $121{,}500\text{ Btu/h}$ with a $25^\circ\text{F}$ air temperature rise. Find the required air flow rate in cfm.
>
> **Basis.** Water: $\rho_w = 8.33\text{ lb/gal}$, $c_{pw} = 1.0\text{ Btu/(lb}\cdot^\circ\text{F)}$. Standard air: $\rho_a = 0.075\text{ lb/ft}^3$, $c_{pa} = 0.24\text{ Btu/(lb}\cdot^\circ\text{F)}$.
>
> **Step 1. Condenser load from HRF.**
> $$\dot{Q}_k = \dot{Q}_0 \times \text{HRF} = (16{,}500\text{ Btu/h})(1.32) = 21{,}780\text{ Btu/h}$$
>
> **Step 2. Water-cooled condenser flow rate.**
> $$\dot{m}_w = \frac{\dot{Q}_k}{c_{pw} \Delta t_w} = \frac{150{,}000\text{ Btu/h}}{[1.0\text{ Btu/(lb}\cdot^\circ\text{F)}](10^\circ\text{F})} = 15{,}000\text{ lb/h}$$
> $$\dot{V}_w = \frac{\dot{m}_w}{\rho_w \times 60} = \frac{15{,}000\text{ lb/h}}{(8.33\text{ lb/gal})(60\text{ min/h})} = 30.01\text{ gpm} \quad \left(\text{shortcut: } \frac{150{,}000}{500 \times 10} = 30.0\text{ gpm}\right)$$
>
> **Step 3. Air-cooled condenser flow rate.**
> $$\dot{m}_a = \frac{\dot{Q}_k}{c_{pa} \Delta t_a} = \frac{121{,}500\text{ Btu/h}}{[0.24\text{ Btu/(lb}\cdot^\circ\text{F)}](25^\circ\text{F})} = 20{,}250\text{ lb/h}$$
> $$\dot{V}_a = \frac{\dot{m}_a}{\rho_a \times 60} = \frac{20{,}250\text{ lb/h}}{(0.075\text{ lb/ft}^3)(60\text{ min/h})} = 4500\text{ cfm} \quad \left(\text{shortcut: } \frac{121{,}500}{1.08 \times 25} = 4500\text{ cfm}\right)$$
>
> > [!success] Answer
> > (a) $\dot{Q}_k = \mathbf{21{,}780\text{ Btu/h}}$; (b) $\dot{V}_w = \mathbf{30.0\text{ gpm}}$; (c) $\dot{V}_a = \mathbf{4500\text{ cfm}}$.

> [!example] Worked Example 5. Air-cooled condenser LMTD, surface area, and maximum inlet air temperature *(Capote & Mandawe, Ch. 1, Problems 77 and 78, pp. I-58 to I-59)*
> (a) An air-cooled condenser must reject $60\text{ kW}$ at a condensing temperature of $48^\circ\text{C}$ to $15\text{ kg/s}$ of air entering at $35^\circ\text{C}$ ($c_{pa} = 1.0\text{ kJ/(kg}\cdot\text{K)}$). If the overall heat-transfer coefficient based on air-side area is $U = 30\text{ W/(m}^2\cdot\text{K)}$, find the required air-side surface area.
> (b) Another air-cooled condenser rejects $70\text{ kW}$ with $A = 210\text{ m}^2$, $U = 0.037\text{ kW/(m}^2\cdot\text{K)}$, and $6.6\text{ m}^3/\text{s}$ of air ($\rho_a = 1.15\text{ kg/m}^3$, $c_{pa} = 1.02\text{ kJ/(kg}\cdot\text{K)}$). If condensing temperature is limited to $55^\circ\text{C}$, find the maximum allowable inlet air temperature.
>
> **Basis.** Isothermal condensation at $t_k$; counterflow LMTD formula applies identically to any flow arrangement when one fluid stays at constant temperature.
>
> **Step 1. Part (a): air exit temperature, LMTD, and area.**
> $$\Delta t_a = \frac{\dot{Q}_k}{\dot{m}_a c_{pa}} = \frac{60\text{ kW}}{(15\text{ kg/s})[1.0\text{ kJ/(kg}\cdot\text{K)}]} = 4.00\text{ K} \implies t_{a2} = 35 + 4.00 = 39.00^\circ\text{C}$$
> $$\Delta T_{\max} = 48 - 35 = 13.00\text{ K}, \qquad \Delta T_{\min} = 48 - 39 = 9.00\text{ K}$$
> $$\Delta T_{\text{lm}} = \frac{13.00 - 9.00}{\ln(13.00 / 9.00)} = \frac{4.00}{0.3677} = 10.88\text{ K}$$
> $$A = \frac{\dot{Q}_k}{U \Delta T_{\text{lm}}} = \frac{60{,}000\text{ W}}{[30\text{ W/(m}^2\cdot\text{K)}](10.88\text{ K})} = 183.86\text{ m}^2$$
>
> **Step 2. Part (b): required LMTD and air temperature rise.**
> $$\Delta T_{\text{lm}} = \frac{\dot{Q}_k}{U A} = \frac{70\text{ kW}}{[0.037\text{ kW/(m}^2\cdot\text{K)}](210\text{ m}^2)} = 9.009\text{ K}$$
> $$\dot{m}_a = \rho_a \dot{V}_a = (1.15\text{ kg/m}^3)(6.6\text{ m}^3/\text{s}) = 7.590\text{ kg/s}$$
> $$\Delta t_a = \frac{70\text{ kW}}{(7.590\text{ kg/s})[1.02\text{ kJ/(kg}\cdot\text{K)}]} = 9.042\text{ K}$$
>
> **Step 3. Solve LMTD for maximum inlet air temperature $t_{a1}$.**
> Since $\Delta T_{\max} - \Delta T_{\min} = \Delta t_a = 9.042\text{ K}$:
> $$\ln\left(\frac{55 - t_{a1}}{55 - t_{a1} - 9.042}\right) = \frac{\Delta t_a}{\Delta T_{\text{lm}}} = \frac{9.042}{9.009} = 1.0037 \implies \frac{55 - t_{a1}}{55 - t_{a1} - 9.042} = e^{1.0037} = 2.7282$$
> $$55 - t_{a1} = \frac{2.7282 \times 9.042}{2.7282 - 1} = 14.27\text{ K} \implies t_{a1} = 55 - 14.27 = 40.73^\circ\text{C}$$
>
> > [!success] Answer
> > (a) $A = \mathbf{183.9\text{ m}^2}$ ($\approx 184\text{ m}^2$); (b) maximum inlet air temperature $t_{a1} = \mathbf{40.7^\circ\text{C}}$.

> [!example] Worked Example 6. Shell-and-tube water-cooled condenser tube length with fouling *(Adapted from Arora Ch. 7, Example 7.1, pp. 295-297)*
> A 3-pass shell-and-tube R-22 condenser with 108 plain copper tubes ($D_o = 15.9\text{ mm}$, $D_i = 13.7\text{ mm}$) serves a $40\text{ TR}$ chiller with $\text{HRR} = 1.25$ and $t_k = 43^\circ\text{C}$. Cooling water enters at $30^\circ\text{C}$ and leaves at $34.8^\circ\text{C}$. Film coefficients are $h_o = 1180\text{ W/(m}^2\cdot\text{K)}$ (condensing R-22) and $h_i = 6432\text{ W/(m}^2\cdot\text{K)}$ (water inside tubes). Neglect thin copper wall resistance.
> (a) Find the cooling water flow rate, water velocity inside the tubes, and LMTD.
> (b) Find the required tube length when clean and when fouled with a water-side fouling resistance $R_{f,i} = 0.00009\text{ m}^2\cdot\text{K/W}$.
>
> **Basis.** $1\text{ TR} = 3.5167\text{ kW}$, $c_{pw} = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $\rho_w = 1000\text{ kg/m}^3$, 36 tubes per water pass ($108/3$).
>
> **Step 1. Condenser heat rejection, water flow, and tube velocity.**
> $$\dot{Q}_k = (40\text{ TR})(3.5167\text{ kW/TR})(1.25) = 175.84\text{ kW}$$
> $$\dot{m}_w = \frac{175.84\text{ kW}}{[4.187\text{ kJ/(kg}\cdot\text{K)}](34.8 - 30.0\text{ K})} = 8.749\text{ kg/s}$$
> $$u_w = \frac{\dot{m}_w / \rho_w}{(N_{\text{tubes}}/N_{\text{pass}})(\pi/4) D_i^2} = \frac{8.749 \times 10^{-3}\text{ m}^3/\text{s}}{36(\pi/4)(0.0137\text{ m})^2} = 1.65\text{ m/s}$$
>
> **Step 2. LMTD.**
> $$\Delta T_{\max} = 43 - 30 = 13.0\text{ K}, \qquad \Delta T_{\min} = 43 - 34.8 = 8.2\text{ K}$$
> $$\Delta T_{\text{lm}} = \frac{13.0 - 8.2}{\ln(13.0 / 8.2)} = 10.42\text{ K}$$
>
> **Step 3. Clean vs. fouled overall $U_o$, outside area $A_o$, and tube length $L$.**
> $$\frac{1}{U_{o,\text{clean}}} = \frac{1}{1180} + \left(\frac{15.9}{13.7}\right)\left(\frac{1}{6432}\right) = 0.0008475 + 0.0001804 = 0.0010279 \implies U_{o,\text{clean}} = 972.9\text{ W/(m}^2\cdot\text{K)}$$
> $$\frac{1}{U_{o,\text{fouled}}} = 0.0010279 + \left(\frac{15.9}{13.7}\right)(0.00009) = 0.0011323 \implies U_{o,\text{fouled}} = 883.1\text{ W/(m}^2\cdot\text{K)}$$
> $$A_{o,\text{clean}} = \frac{175{,}840\text{ W}}{(972.9)(10.42)} = 17.35\text{ m}^2 \implies L_{\text{clean}} = \frac{17.35\text{ m}^2}{108 \pi (0.0159\text{ m})} = 3.22\text{ m}$$
> $$A_{o,\text{fouled}} = \frac{175{,}840\text{ W}}{(883.1)(10.42)} = 19.11\text{ m}^2 \implies L_{\text{fouled}} = \frac{19.11\text{ m}^2}{108 \pi (0.0159\text{ m})} = 3.54\text{ m}$$
>
> > [!success] Answer
> > (a) $\dot{m}_w = \mathbf{8.75\text{ kg/s}}$, $u_w = \mathbf{1.65\text{ m/s}}$ (inside the standard $1\text{ to }3\text{ m/s}$ erosion/fouling window), $\Delta T_{\text{lm}} = \mathbf{10.42\text{ K}}$.
> > (b) Clean tube length $L = \mathbf{3.22\text{ m}}$; adding the standard copper water-side fouling factor increases required area and tube length by **10.2%** to $L = \mathbf{3.54\text{ m}}$.

---

## 4. Refrigeration evaporators and boiling regimes

The evaporator is the low-pressure heat exchanger where cold, two-phase refrigerant exiting the expansion device boils at evaporating temperature $t_0$ to absorb latent heat from room air, chilled water, or brine. Everything upstream in the plant exists only to keep this boiling surface supplied with low-pressure liquid and cleared of vapor. *(Arora Ch. 9, pp. 319-322; Capote & Mandawe, Ch. 5, p. V-4)*

### 4.1 Direct-expansion (DX) versus flooded evaporators

The central hardware distinction in evaporators is whether the refrigerant boils **inside tubes with a superheat tail** or **outside tubes inside a liquid-filled shell** (Figure 4).

> [!info] Direct-expansion (dry-expansion, DX) vs. flooded evaporators
> **Direct-expansion (DX / dry) evaporator:** Refrigerant enters from a **thermostatic expansion valve (TXV)** or **capillary tube** and boils inside the tubes. The final 10 to 20% of tube length dries the vapor and adds $4\text{ to }8^\circ\text{C}$ of superheat so liquid does not reach the compressor. Requires a **small refrigerant charge** and provides **positive oil return** (usually fed from the top so gravity assists oil sweeping out the suction header), but the dry vapor tail lowers the average overall heat-transfer coefficient $U$.
>
> **Flooded evaporator:** Liquid refrigerant controlled by a **float valve** fills the shell and submerges the entire tube bundle (water or brine flows inside the tubes). Because 100% of the heat-transfer surface stays wetted with boiling liquid, flooded evaporators achieve a **significantly higher $U$** and tighter temperature approach than DX designs. Trade-offs are a **large refrigerant charge**, a larger vessel with a vapor disengagement space and eliminator plates to stop liquid carryover, and a dedicated oil-return bleed or oil still because oil accumulates in the quiet shell pool.
>
> *(Arora Ch. 9, Sec. 9.1, pp. 319-322)*

![[evaporator-dx-vs-flooded.webp|480]]
*Figure 4. Comparison of a direct-expansion (DX) shell-and-tube water chiller (refrigerant boiling inside tubes with a superheat zone) and a flooded shell-and-tube chiller (water inside tubes submerged in boiling refrigerant controlled by a float valve). *(Built from Arora Ch. 9, Figs. 9.1 and 9.2)***

### 4.2 Construction geometries and defrosting

Evaporator surface geometry matches the external fluid being cooled:

- **Finned-tube DX coils:** Used for air conditioning and cold-room air coolers where air-side convection resistance dominates. In low-temperature **air-blast freezers** ($-35\text{ to }-40^\circ\text{C}$), frost builds fastest at the air-entering face, so coils use **wider fin spacing at the inlet rows** and tighter spacing downstream where the air is already dehumidified. *(Arora Ch. 9, p. 321)*
- **Bare-tube and brine-tank coils:** Used in ice plants and heavy industrial cold storage where thick frost or brine immersion makes thin fins impractical or easy to clog. When evaporator coils sit directly inside the refrigerated space, the plant is a **direct system**; when the coils cool a secondary brine pumped to the space, it is an **indirect system**.
- **Plate-surface (bonded) evaporators:** Two stamped metal sheets welded or roll-bonded together with refrigerant channels between them; common in domestic refrigerator freezers and beverage coolers.
- **Baudelot coolers:** Vertical banks of bare horizontal tubes over which milk, wort, or process water cascades in a thin open film, allowing rapid cooling down near $0^\circ\text{C}$ without freeze-rupturing a closed shell.

**Refrigerant-side pressure drop penalty.** Large DX coils split refrigerant into **multiple parallel circuits** fed by a distributor rather than one long serpentine tube. Excessive refrigerant pressure drop through a single long circuit lowers the saturation pressure at the evaporator exit; the compressor must then pull suction vapor at lower density (larger $v_1$) and higher pressure ratio; both plant capacity and COP drop. *(Arora Ch. 9, Sec. 9.5, p. 340)*

**Frosting, evaporator TD, and defrosting.** Whenever coil surface temperature drops below $0^\circ\text{C}$, moisture from room air freezes on the fins. Frost acts as thermal insulation and narrows air passages so both $U$ and air flow rate fall. A **drier loop** (accumulator or suction-line heat exchanger) is sometimes placed in series with the evaporator to boil off stray liquid droplets before the compressor. Common defrost methods are:
1. **Off-cycle (air) defrost:** Compressor stops while evaporator fans run; works only when room air is above $+2^\circ\text{C}$.
2. **Electric resistance defrost:** Heater rods embedded in the fin pack melt frost during timed shutdowns; simple, but adds direct heat load to the cold room.
3. **Hot-gas defrost:** High-pressure superheated discharge vapor is routed directly into the frosted evaporator coil, melting frost from the inside out rapidly with minimal room warming; standard in large industrial plants.
4. **Water-spray defrost:** Water floods over the coil during compressor shutdown to wash frost away rapidly; requires heated drain pans.

> [!tip] Quick fact
> - **Evaporator temperature difference ($\text{TD} = t_{\text{room}} - t_0$)** controls cold-storage relative humidity: a **smaller TD** (larger coil area, typically $4\text{ to }6^\circ\text{C}$) keeps **high relative humidity** (85 to 95%, needed for fresh produce so it does not shrivel), whereas a **larger TD** ($8\text{ to }12^\circ\text{C}$) dehumidifies the room more aggressively.
> - **Cracking-off** is the thermal-shock scale-removal method used on saline/brine evaporator coils while operating; evaporator coils commonly attach to headers via **union-type fittings** for service removal.

> [!example] Worked Example 7. Sizing a flooded versus direct-expansion water chiller evaporator *(Built on Arora Ch. 9, Sec. 9.1 to 9.2)*
> A $60\text{ TR}$ chilled-water plant cools water from $12^\circ\text{C}$ to $7^\circ\text{C}$ using an evaporating temperature of $t_0 = 2^\circ\text{C}$. Compare the required heat-transfer surface area for:
> (a) a **flooded shell-and-tube chiller** with $U_{\text{flood}} = 950\text{ W/(m}^2\cdot\text{K)}$, and
> (b) a **direct-expansion (DX) shell-and-tube chiller** with $U_{\text{dx}} = 620\text{ W/(m}^2\cdot\text{K)}$.
> Also find the chilled-water circulation rate in kg/s.
>
> **Basis.** $1\text{ TR} = 3.5167\text{ kW}$, $c_{pw} = 4.187\text{ kJ/(kg}\cdot\text{K)}$, isothermal boiling at $2^\circ\text{C}$.
>
> **Step 1. Cooling capacity and chilled-water mass flow.**
> $$\dot{Q}_0 = (60\text{ TR})(3.5167\text{ kW/TR}) = 211.00\text{ kW}$$
> $$\dot{m}_{cw} = \frac{\dot{Q}_0}{c_{pw}(t_{\text{in}} - t_{\text{out}})} = \frac{211.00\text{ kW}}{[4.187\text{ kJ/(kg}\cdot\text{K)}](12 - 7\text{ K})} = 10.08\text{ kg/s} \ (\approx 10.08\text{ L/s})$$
>
> **Step 2. Evaporator LMTD.**
> $$\Delta T_{\max} = 12 - 2 = 10.0\text{ K}, \qquad \Delta T_{\min} = 7 - 2 = 5.0\text{ K}$$
> $$\Delta T_{\text{lm}} = \frac{10.0 - 5.0}{\ln(10.0 / 5.0)} = \frac{5.0}{0.6931} = 7.213\text{ K}$$
>
> **Step 3. Required surface area for flooded vs. DX chiller.**
> $$A_{\text{flood}} = \frac{\dot{Q}_0}{U_{\text{flood}} \Delta T_{\text{lm}}} = \frac{211{,}000\text{ W}}{[950\text{ W/(m}^2\cdot\text{K)}](7.213\text{ K})} = 30.79\text{ m}^2$$
> $$A_{\text{dx}} = \frac{\dot{Q}_0}{U_{\text{dx}} \Delta T_{\text{lm}}} = \frac{211{,}000\text{ W}}{[620\text{ W/(m}^2\cdot\text{K)}](7.213\text{ K})} = 47.18\text{ m}^2$$
>
> > [!success] Answer
> > Chilled-water flow is $\mathbf{10.08\text{ kg/s}}$ ($\Delta T_{\text{lm}} = 7.21\text{ K}$). The flooded chiller requires $\mathbf{30.8\text{ m}^2}$, whereas the DX chiller requires $\mathbf{47.2\text{ m}^2}$ (**53.2% more area**) because part of the DX tube surface carries low-$h$ superheated vapor instead of boiling liquid.

---

## 5. System balancing and component matching

In textbook cycle problems, $t_0$ and $t_k$ are handed to you as fixed numbers. In an operating plant, **neither $t_0$ nor $t_k$ is fixed independently**: they float to the unique equilibrium (**balance point**) where mass flow and heat transfer match across all three major components simultaneously:

1. **Compressor + Condenser (Condensing Unit):** For a given ambient air or cooling-water temperature, the condensing unit's refrigerating capacity $\dot{Q}_{\text{cu}}$ **increases** with evaporating temperature $t_0$ (higher suction density pumps more mass).
2. **Evaporator:** For a given cooled-space or chilled-water temperature $t_{\text{room}}$, the evaporator's heat-absorption rate $\dot{Q}_{\text{evap}} = U_e A_e (t_{\text{room}} - t_0)$ **decreases** linearly as $t_0$ rises (smaller driving temperature difference).

Plotting both curves against $t_0$ (Figure 5) locates the plant's exact operating point at their intersection, $\dot{Q}_{\text{cu}}(t_0) = \dot{Q}_{\text{evap}}(t_0)$. *(Arora Ch. 10, pp. 346-352)*

![[system-balance-compressor-evaporator-condenser.webp|480]]
*Figure 5. Condensing-unit and evaporator balance chart for Worked Example 8, tracing how the equilibrium operating point shifts from Design (A) under higher room load (B) and evaporator frosting (C), plus the downward shift of a fouled condenser. *(Built from Arora Ch. 10, Sec. 10.2)***

### 5.1 Predicting off-design shifts from the balance chart

Once you see the X-shaped intersection in Figure 5, every qualitative board troubleshooting question becomes immediate:

| Plant disturbance | Which curve moves? | Effect on evaporating temp $t_0$ | Effect on plant capacity $\dot{Q}_0$ |
| :--- | :--- | :--- | :--- |
| **Room or chilled-water load rises** ($t_{\text{room}} \uparrow$) | Evaporator line shifts **right/up** | $t_0$ **rises** (higher suction pressure) | $\dot{Q}_0$ **increases** (point A to B) |
| **Evaporator frosts or fouls** ($U_e A_e \downarrow$) | Evaporator line **flattens** | $t_0$ **drops** (lower suction pressure) | $\dot{Q}_0$ **decreases** (point A to C) |
| **Ambient air/water warms or condenser fouls** ($t_k \uparrow$) | Condensing-unit curve shifts **down** | $t_0$ **rises** slightly | $\dot{Q}_0$ **decreases**, head pressure rises |
| **Compressor unloads cylinders** ($\dot{V}_p \downarrow$) | Condensing-unit curve shifts **down** | $t_0$ **rises** (prevents freeze-up) | $\dot{Q}_0$ **decreases** to match part load |

> [!tip] Quick fact
> - If a **compressor short-cycles on low-pressure cutout**, look for causes that drive $t_0$ downward: frosted or dirty evaporator coil, blocked evaporator fan, undercharged refrigerant, or clogged expansion valve strainer.
> - If a **compressor short-cycles on high-pressure cutout**, look for causes that drive $t_k$ upward: fouled condenser tubes, failed condenser fan or water pump, non-condensable air in the condenser, or refrigerant overcharge flooding the condenser tubes.

> [!example] Worked Example 8. Analytical system balance between a condensing unit and an evaporator *(Built on Arora Ch. 10, Sec. 10.2)*
> At $35^\circ\text{C}$ ambient temperature, a packaged condensing unit's capacity follows $\dot{Q}_{\text{cu}} = 24.0 + 1.15\, t_0$ (in kW, with $t_0$ in $^\circ\text{C}$). It serves a cold-room evaporator with $U_e A_e = 2.6\text{ kW/K}$ at a design room temperature of $t_{\text{room}} = 10^\circ\text{C}$.
> (a) Find the equilibrium evaporating temperature $t_0$ and plant capacity $\dot{Q}_0$ at design conditions.
> (b) If a warm product batch raises $t_{\text{room}}$ to $15^\circ\text{C}$, find the new balance point.
> (c) If frost buildup cuts $U_e A_e$ from $2.6$ to $1.8\text{ kW/K}$ while $t_{\text{room}} = 10^\circ\text{C}$, find the new balance point.
>
> **Basis.** Steady-state thermal balance $\dot{Q}_{\text{cu}} = \dot{Q}_{\text{evap}} = U_e A_e (t_{\text{room}} - t_0)$; $1\text{ TR} = 3.5167\text{ kW}$.
>
> **Step 1. Part (a): design balance (Point A in Figure 5).**
> $$24.0 + 1.15\, t_0 = 2.6(10 - t_0) = 26.0 - 2.6\, t_0$$
> $$(1.15 + 2.6)\, t_0 = 26.0 - 24.0 \implies 3.75\, t_0 = 2.0 \implies t_0 = 0.53^\circ\text{C}$$
> $$\dot{Q}_0 = 24.0 + 1.15(0.533) = 24.61\text{ kW} = 7.00\text{ TR}$$
>
> **Step 2. Part (b): warm product load, $t_{\text{room}} = 15^\circ\text{C}$ (Point B in Figure 5).**
> $$24.0 + 1.15\, t_0 = 2.6(15 - t_0) = 39.0 - 2.6\, t_0$$
> $$3.75\, t_0 = 15.0 \implies t_0 = 4.00^\circ\text{C}$$
> $$\dot{Q}_0 = 24.0 + 1.15(4.00) = 28.60\text{ kW} = 8.13\text{ TR}$$
>
> **Step 3. Part (c): frosted coil, $U_e A_e = 1.8\text{ kW/K}$ (Point C in Figure 5).**
> $$24.0 + 1.15\, t_0 = 1.8(10 - t_0) = 18.0 - 1.8\, t_0$$
> $$(1.15 + 1.8)\, t_0 = 18.0 - 24.0 \implies 2.95\, t_0 = -6.0 \implies t_0 = -2.03^\circ\text{C}$$
> $$\dot{Q}_0 = 24.0 + 1.15(-2.034) = 21.66\text{ kW} = 6.16\text{ TR}$$
>
> > [!success] Answer
> > (a) Design balance: $t_0 = \mathbf{0.53^\circ\text{C}}$, $\dot{Q}_0 = \mathbf{24.6\text{ kW}}$ ($\mathbf{7.00\text{ TR}}$).
> > (b) High load: $t_0 = \mathbf{4.00^\circ\text{C}}$, $\dot{Q}_0 = \mathbf{28.6\text{ kW}}$ ($\mathbf{8.13\text{ TR}}$).
> > (c) Frosted coil: $t_0$ drops to $\mathbf{-2.03^\circ\text{C}}$ (accelerating further frost growth!) while capacity falls to $\mathbf{21.7\text{ kW}}$ ($\mathbf{6.16\text{ TR}}$).

---

## 6. Self-checks

> [!question]- 1. Why must ammonia refrigeration plants use open-type compressors with steel condenser tubes instead of hermetic compressors with copper tubes?
> > [!success]- Answer
> > In the presence of trace moisture, ammonia chemically attacks copper and copper alloys (brass, bronze). Hermetic motors have copper stator windings bathed in suction refrigerant, so ammonia would destroy the windings; steel tubes and open-type external motors isolate copper from the refrigerant loop.

> [!question]- 2. A reciprocating compressor running at constant condensing pressure experiences a sudden warm startup (high evaporator pressure). Does its motor draw less power or more power than at its cold design point?
> > [!success]- Answer
> > **More power.** Design operation normally sits to the left of the pull-down power peak (Figure 2). Higher suction pressure raises vapor density and volumetric efficiency so sharply that mass flow increases faster than specific work falls; this drives the compressor through its power peak during pull-down.

> [!question]- 3. How does a centrifugal chiller's motor power react when cooling-tower water gets warmer on a hot humid afternoon, compared to a reciprocating chiller?
> > [!success]- Answer
> > The centrifugal chiller's motor power **decreases** (non-overloading characteristic) because higher condensing head cuts mass flow faster than specific work rises, though cooling capacity drops sharply. A reciprocating chiller's motor power **increases** slightly while holding capacity more steadily.

> [!question]- 4. Two chillers have identical cooling capacity and COP, but Unit A uses an open-type compressor while Unit B uses a suction-cooled hermetic compressor. Which unit requires a larger condenser?
> > [!success]- Answer
> > **Unit B (hermetic).** Its motor electrical inefficiencies (roughly 10 to 15% of input power) transfer directly into the suction vapor and must be rejected by the condenser, giving it a higher heat rejection factor than the open-type unit whose motor rejects heat to the machine room air.

> [!question]- 5. Why does 1% air trapped inside a condenser raise compressor head pressure by far more than 1% of the condenser pressure?
> > [!success]- Answer
> > Two effects stack: (1) non-condensable air blankets the cold tube surface, slashing the condensing heat-transfer coefficient $h_o$ by up to 50% and forcing a much higher refrigerant saturation temperature $t_k$ (and pressure $p_k$) to push the same heat load through; (2) Dalton's law adds the partial pressure of the trapped air directly on top of $p_k$.

> [!question]- 6. Why does a direct-expansion (DX) water chiller need roughly 40 to 55% more tube area than a flooded chiller of the same tonnage and LMTD?
> > [!success]- Answer
> > In a flooded chiller, boiling liquid refrigerant wets 100% of the tube surface. In a DX chiller, the final section of tube length must dry and superheat the vapor (low gas-side heat-transfer coefficient) and pulls down the average overall $U$ value.

> [!question]- 7. A cold-room evaporator coil frosts up heavily while the room thermostat still calls for cooling. What happens to the suction pressure and the refrigerating capacity?
> > [!success]- Answer
> > Both **drop**. Frost reduces $U_e A_e$, flattening the evaporator line on the balance chart (Figure 5, Point A to Point C). The balance point slides down the condensing-unit curve to a lower evaporating temperature (lower suction pressure) and lower cooling capacity.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1. Reciprocating compressor sizing and volumetric efficiency
- **Spot it:** Given bore $D$, stroke $L$, speed $N$, cylinders $z$, clearance $C$, pressures $p_1, p_2$ (and optional valve drops $\Delta p_s, \Delta p_d$ or $v_1$).
- **3-Minute Steps:**
  1. Convert pressures to **absolute** (kPa or bar); apply valve drops if given ($p_1' = p_1 - \Delta p_s$, $p_2' = p_2 + \Delta p_d$).
  2. Compute $\eta_{cv} = 1 + C - C(p_2'/p_1')^{1/n}$; multiply by $(p_1'/p_1)(T_1/T_1')$ if throttling or suction heating is stated.
  3. Compute $\dot{V}_p = z (\frac{\pi}{4} D^2 L)(N/60)$ (double for double-acting) and $\dot{V}_1 = \eta_v \dot{V}_p$.
  4. Get mass flow $\dot{m} = \dot{V}_1 / v_1$ and capacity $\dot{Q}_0 = \dot{m}(h_1 - h_4)$.
- **Traps & conventions:** Watch single-acting vs. double-acting; watch $L/D$ given as bore-to-stroke ($D/L$) vs. stroke-to-bore ($L/D$); watch rpm vs. rps.
- **Sanity check:** Typical $\eta_v$ is $65\text{ to }92\%$; mean piston speed $C_m = 2LN/60$ should sit near $1.5\text{ to }4.0\text{ m/s}$.

### Pattern 2. Condenser load and cooling fluid flow
- **Spot it:** Given cooling tonnage or Btu/h, HRF or COP, and water or air temperature rise $\Delta t$.
- **3-Minute Steps:**
  1. Find $\dot{Q}_k = \dot{Q}_0 \times \text{HRF} = \dot{Q}_0(1 + 1/\text{COP})$ (or $\dot{Q}_0 + \dot{W}_{\text{actual}} - \dot{Q}_{\text{loss}}$ if compressor heat loss is stated).
  2. SI water: $\dot{m}_w = \dot{Q}_k / (4.187 \Delta t_w)$ in kg/s ($\approx \text{L/s}$). USCS water: $\text{gpm} = \dot{Q}_k / (500 \Delta t_w)$.
  3. SI air: $\dot{m}_a = \dot{Q}_k / (1.005 \Delta t_a)$ in kg/s. USCS air: $\text{cfm} = \dot{Q}_k / (1.08 \Delta t_a)$.
- **Traps & conventions:** Do not forget to convert TR to kW ($\times 3.5167$) or Btu/h ($\times 12{,}000$) before dividing.
- **Sanity check:** Water-cooled condensers typically circulate **2.5 to 3.5 gpm/TR** ($\approx 0.16\text{ to }0.22\text{ L/(s}\cdot\text{TR)}$) at a $10^\circ\text{F}$ ($5.5^\circ\text{C}$) rise.

### Pattern 3. Condenser or evaporator area sizing via LMTD and fouling
- **Spot it:** Given $\dot{Q}$ (or TR + HRR), condensing or evaporating temperature $t_{\text{sat}}$, fluid inlet/outlet temperatures, and $U$ (or film coefficients $h_o, h_i$ and fouling factor $R_f$).
- **3-Minute Steps:**
  1. Find fluid exit temperature from $\dot{Q} = \dot{m} c_p \Delta t$ if only flow rate and inlet temperature are given.
  2. Compute $\Delta T_{\max}$ and $\Delta T_{\min}$ relative to $t_{\text{sat}}$, then $\Delta T_{\text{lm}} = (\Delta T_{\max} - \Delta T_{\min}) / \ln(\Delta T_{\max}/\Delta T_{\min})$.
  3. If $h_o, h_i, R_f$ are given, compute $1/U_o = 1/h_o + (D_o/D_i)(1/h_i + R_{f,i})$.
  4. Solve $A_o = \dot{Q} / (U_o \Delta T_{\text{lm}})$ and tube length $L = A_o / (N_{\text{tubes}} \pi D_o)$.
- **Traps & conventions:** Keep $\dot{Q}$ and $U$ in matching watts (W and $\text{W/(m}^2\cdot\text{K)}$) or kilowatts (kW and $\text{kW/(m}^2\cdot\text{K)}$).
- **Sanity check:** $\Delta T_{\text{lm}}$ must strictly lie between $\Delta T_{\min}$ and $\Delta T_{\max}$ (always slightly below their arithmetic mean).

### Pattern 4. Solving LMTD backwards for maximum inlet fluid temperature
- **Spot it:** Given $\dot{Q}$, $A$, $U$, flow rate, and max $t_k$; asks for maximum allowable entering air or water temperature $t_{\text{in}}$.
- **3-Minute Steps:**
  1. Compute $\Delta T_{\text{lm}} = \dot{Q} / (U A)$ and fluid rise $\Delta t = \dot{Q} / (\dot{m} c_p)$.
  2. Compute $R = \exp(\Delta t / \Delta T_{\text{lm}})$.
  3. Solve $\Delta T_{\max} = R \Delta t / (R - 1)$, then $t_{\text{in}} = t_k - \Delta T_{\max}$.
- **Traps & conventions:** Do not approximate LMTD with the arithmetic mean unless $\Delta T_{\max}/\Delta T_{\min} < 1.5$.
- **Sanity check:** Verify $t_{\text{in}} + \Delta t < t_k$; if leaving air or water exceeds $t_k$, check your algebra.

### Pattern 5. Concept and hardware troubleshooting items
- **Spot it:** Multiple-choice questions on compressor enclosures, valves, safety heads, defrosting, purging, or cutout trips.
- **3-Minute Steps:** Match the symptom to the physical mechanism: copper + ammonia = corrosion (open-type + steel); high head = fouled condenser / air / overcharge; low suction = frosted coil / undercharge / restricted TXV; centrifugal at high head = non-overloading power + surge risk.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / notes |
| :--- | :--- | :--- |
| Piston displacement rate (SA) | $\dot{V}_p = z \left(\frac{\pi}{4} D^2 L\right) \frac{N}{60}$ | $\text{m}^3/\text{s}$; multiply by 2 for double-acting |
| Rolling-piston displacement | $V_p = \frac{\pi}{4} H (A^2 - B^2)$ | $\text{m}^3/\text{rev}$; $A$ cyl. ID, $B$ roller OD |
| Mean piston speed | $C_m = \frac{2 L N}{60}$ | $\text{m/s}$; refrigeration limit $\approx 3\text{ m/s}$ |
| Clearance volumetric efficiency | $\eta_{cv} = 1 + C - C(p_2/p_1)^{1/n}$ | $p_1, p_2$ absolute; $C = V_c / V_p$ |
| Minimum suction pressure | $p_{1,\min} = p_2 / (1 + 1/C)^n$ | Pressure where $\eta_{cv} = 0$ |
| Actual volumetric efficiency | $\eta_v = \left(\frac{p_1'}{p_1}\right)\left(\frac{T_1}{T_1'}\right)\left[1 + C - C\left(\frac{p_2'}{p_1'}\right)^{1/n}\right]$ | $p_1' = p_1 - \Delta p_s$, $p_2' = p_2 + \Delta p_d$; $T$ in K |
| Piston displacement per ton | $\dot{V}^* = \frac{211\, v_1}{q_0\, \eta_v}$ | $\text{m}^3/(\text{min}\cdot\text{TR})$ |
| Polytropic indicated power | $\dot{W}_{\text{ind}} = \frac{n}{n-1} p_1 \dot{V}_1 \left[\left(\frac{p_2}{p_1}\right)^{(n-1)/n} - 1\right]$ | kW when $p_1$ in kPa, $\dot{V}_1$ in $\text{m}^3/\text{s}$ |
| Heat rejection ratio (HRR / HRF) | $\text{HRR} = \frac{\dot{Q}_k}{\dot{Q}_0} = 1 + \frac{1}{\text{COP}}$ | Typical 1.25 to 1.35 (open), higher for hermetic |
| Water-cooled condenser (USCS) | $\dot{Q}_k = 500 \times \text{gpm} \times \Delta t_w$ | Btu/h with $\Delta t_w$ in $^\circ\text{F}$ |
| Air-cooled condenser (USCS) | $\dot{Q}_k = 1.08 \times \text{cfm} \times \Delta t_a$ | Btu/h with $\Delta t_a$ in $^\circ\text{F}$ |
| Heat exchanger sizing (LMTD) | $\dot{Q} = U_o A_o \Delta T_{\text{lm}}, \quad \Delta T_{\text{lm}} = \frac{\Delta T_{\max} - \Delta T_{\min}}{\ln(\Delta T_{\max}/\Delta T_{\min})}$ | W (or kW) matching $U_o$ |
| Overall heat-transfer coeff. | $\frac{1}{U_o} = \frac{1}{h_o} + R_{f,o} + \frac{D_o \ln(D_o/D_i)}{2k_w} + \frac{D_o}{D_i}\left(\frac{1}{h_i} + R_{f,i}\right)$ | $\text{m}^2\cdot\text{K/W}$ based on $A_o$ |
| System balance equation | $\dot{Q}_{\text{cu}}(t_0) = U_e A_e (t_{\text{room}} - t_0)$ | Solves for equilibrium $t_0$ and $\dot{Q}_0$ |

---

## Appendix B. Board traps

1. **Gauge vs. absolute pressure in volumetric efficiency:** Entering gauge pressures into $(p_2/p_1)^{1/n}$ distorts the pressure ratio severely at low evaporating pressures (which can even be vacuum). Always add $101.325\text{ kPa}$ ($1.013\text{ bar}$ or $14.7\text{ psia}$) to gauge readings.
2. **Suction density drop across the suction valve:** When a problem gives a suction valve pressure drop $\Delta p_s$, two effects reduce $\eta_v$: the higher internal pressure ratio $p_2'/p_1'$ AND the lower cylinder suction density factor $p_1'/p_1$. Forgetting $p_1'/p_1$ overstates $\eta_v$ by 4 to 7 percentage points.
3. **Bore-to-stroke vs. stroke-to-bore:** Read the exact wording carefully. Arora writes $L/D = 0.8$ (stroke-to-bore), while several Philippine board problems state "bore-to-stroke ratio of $0.85$" ($D/L = 0.85$, so $L = D/0.85$).
4. **Compressor heat loss in condenser energy balance:** When a board problem states that a fraction of compressor shaft power (for example, 35%) is lost as friction and cylinder-jacket cooling, subtract that loss from $\dot{Q}_0 + \dot{W}$ before computing condenser cooling-water flow: $\dot{Q}_k = \dot{Q}_0 + \dot{W} - \dot{Q}_{\text{loss}}$.
5. **Unit mismatch in $Q = UA\Delta T_{\text{lm}}$:** Condenser loads are usually given in kW while $U$ is given in $\text{W/(m}^2\cdot\text{K)}$. Always convert both to W or both to kW.
6. **1 TR convention split:** Modern SI textbooks (Arora, Cengel) use $1\text{ TR} = 3.5167\text{ kW}$ ($211\text{ kJ/min}$), whereas Capote & Mandawe and ALCO often round to $3.516\text{ kW}$. The 0.02% difference does not affect multiple-choice selection, but keep whichever value the problem states.

---

## Appendix C. Source index

### Text sources

| Source | Chapters / pages used | Sections fed |
| :--- | :--- | :--- |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. | Ch. 6 (pp. 236-283) | Sections 1, 2; Worked Examples 1, 2 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. | Ch. 7 (pp. 286-297) | Section 3; Worked Example 6 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. | Ch. 9 (pp. 319-340) | Section 4; Worked Example 7 |
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. | Ch. 10 (pp. 346-352) | Section 5; Worked Example 8 |
| Capote & Mandawe, *Industrial Plant Engineering Reviewer* | Ch. 1 (pp. I-58 to I-59) | Section 3; Worked Example 5 |
| Capote & Mandawe, *Industrial Plant Engineering Reviewer* | Ch. 5 (pp. V-3 to V-97) | Sections 1, 2, 3, 4; Worked Examples 3, 4 |
| PIPE Review Lecture, Day 9 | Slides 1 to 19 | Cross-check of component roles and cycle framing |

### Figure index

| Figure | File | Source basis | Section |
| :--- | :--- | :--- | :--- |
| Figure 1 | `refrig-compressor-types-enclosures.webp` | Redrawn from Arora Ch. 6 capacity bands and Sec. 6.8 enclosures | Section 1 |
| Figure 2 | `refrig-compressor-performance-curves.webp` | Redrawn from Arora Ch. 6, Figs. 6.6 and 6.20 | Section 2 |
| Figure 3 | `condenser-temperature-profile-and-types.webp` | Redrawn from Arora Ch. 7, Figs. 7.1 and 7.3 | Section 3 |
| Figure 4 | `evaporator-dx-vs-flooded.webp` | Redrawn from Arora Ch. 9, Figs. 9.1 and 9.2 | Section 4 |
| Figure 5 | `system-balance-compressor-evaporator-condenser.webp` | Plotted for Worked Example 8 from Arora Ch. 10, Sec. 10.2 | Section 5 |
