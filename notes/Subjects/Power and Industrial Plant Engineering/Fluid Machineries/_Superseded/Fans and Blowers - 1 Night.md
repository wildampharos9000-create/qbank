---
type: reading-pack
area: Fluid Machineries
topic: Fans and Blowers
subtopic:
  - Fan types
  - Fan heads
  - Fan laws
  - Air power and efficiency
source: Capote and Mandawe, Industrial Plant Engineering Reviewer, Ch. 4, pp. 197-199
days: 1
status: unread
board-subject: PIPE
---

# Fans and Blowers: A One-Night Reading Pack

> [!info] What this pack is
> A single-sitting treatment of **Chapter 4, Fans and Blowers**, from the *Industrial Plant Engineering Reviewer* (Capote and Mandawe), pages 197 to 199. Every definition, formula, and symbol on those pages is reproduced with its page citation, reorganized so that the definitions come before the performance quantities and the performance quantities before the laws. The chapter pages supplied carry theory only and no solved problems, so the worked examples here are board-format items built on the chapter's own formulas and constants, each one labeled with the formulas it exercises.

**Source:** *Industrial Plant Engineering Reviewer*, Capote and Mandawe, Chapter 4, pp. 197 to 199 (3 pages).

**Assumed prerequisites.** Bernoulli's equation and the head form of the steady-flow energy equation; ideal-gas density; the pump affinity laws (the fan laws are the same structure applied to a gas); gauge versus absolute pressure.

**How to use the night.** Read sections 1 through 6 in order, working each example with a pen before reading its solution. Close with the self-checks, then Appendix A as the last thing before sleep. Appendix B is the morning re-read.

---

## The night's map

| Section | What it builds | Source pages |
|---|---|---|
| 1 | What a fan is; blower versus exhauster | 197 |
| 2 | The four fan types | 197 |
| 3 | The three heads, and the air column as the working unit | 197 to 198 |
| 4 | Capacity, air power, brake power, the two efficiencies | 198 to 199 |
| 5 | The three fan laws | 199 |
| 6 | Bernoulli's equation applied to a fan | 199 |
| 7 | Where fans sit in a plant (context beyond the chapter) | none |

---

# Night 1: From a manometer reading to a motor rating

> [!abstract] What this night is for
> A fan problem almost always starts with a water manometer and ends with a kilowatt figure, and everything between those two points is unit conversion done through the right density. The single competence being built here is the ability to move cleanly between millimetres of water, metres of air, and kilopascals, and then to know which of the three efficiencies and which of the three fan laws the question is actually asking about.

---

## 1. Fan, blower, exhauster

> [!quote] Page 197
> **Fan** is a machine used to apply power to a gas to increase its energy content, thereby causing it to flow or move.
>
> **Blower** is a fan used to force air under pressure, that is, the resistance to gas flow is imposed primarily upon the discharge.
>
> **Exhauster** is a fan used to withdraw air under suction, that is, the resistance to gas flow is imposed primarily upon the inlet.

The distinction between blower and exhauster in this chapter is not about construction and not about pressure ratio. It is about **which side of the machine the system resistance sits on**. A blower pushes against a duct network downstream and runs with its inlet near atmospheric pressure. An exhauster pulls against a network upstream and runs with its inlet below atmospheric, so its inlet gauge pressure is negative and its inlet gas is slightly less dense than the surrounding air.

> [!note] Teaching note
> This matters computationally, not just definitionally. In section 6 the total head comes out of $P_2 - P_1$, so an exhauster carries a **negative** $P_1$ into that difference, which makes the head larger, not smaller. A sign dropped there is the most common way this chapter is failed.

> [!info] Related jargon the board uses
> Compressors are distinguished from fans and blowers by pressure rise, with the usual dividing line placed where gas density change can no longer be neglected. This chapter does not draw that line, and the fan relations here all assume the gas behaves as incompressible across the machine.

---

## 2. Types of fan

> [!quote] Page 197
> 1. **Propeller fan** consists of a propeller or disk type wheel within a mounting ring or plate and including driving mechanism supports either for belt drive or direct connection.
> 2. **Tubeaxial fan** consists of a propeller or disk type wheel within a cylinder and including driving mechanism supports either for belt drive or direct connection.
> 3. **Vaneaxial fan** consists of a disk type wheel within a cylinder, a set of air guide vanes located either before or after the wheel and including driving mechanism supports either for belt drive or direct connection.
> 4. **Centrifugal fan** consists of a fan rotor or wheel within a scroll type of housing and including driving mechanism supports either for belt drive or direct connection.

The four definitions differ by exactly two features, and a definitional board item is almost always testing one of them.

| Type | Housing | Guide vanes | Flow path |
|---|---|---|---|
| Propeller | Mounting ring or plate | None | Axial |
| Tubeaxial | Cylinder | None | Axial |
| Vaneaxial | Cylinder | Present | Axial |
| Centrifugal | Scroll | None (scroll does the work) | Radial |

> [!note] Teaching note
> Read the ladder physically. A propeller fan in a plate has no means of recovering the tangential velocity the blades impart, so it produces high volume at very low pressure. Enclosing it in a cylinder (tubeaxial) confines the flow and raises the achievable pressure. Adding guide vanes (vaneaxial) straightens the swirl and converts that tangential kinetic energy into static pressure, which is why vaneaxial fans carry the highest pressure of the three axial types. The centrifugal fan does the same recovery differently, by letting the scroll decelerate the gas leaving the wheel rim.

> [!warning] Trap
> The separator between tubeaxial and vaneaxial is the **vanes**, not the cylinder, and the separator between propeller and tubeaxial is the **cylinder**, not the wheel. Both types use the same disk or propeller wheel, and the chapter's wording says so twice.

---

## 3. The three heads

Fan performance in this chapter is stated in **metres of air**, not in pressure units. Everything in section 4 depends on getting into that unit correctly.

> [!quote] Page 197 to 198, Performance of Fans, items 1 to 3
> **Fan performance** is a statement of volume, total pressures, static pressures, speed, power input, mechanical and static efficiency, at standard air density.
>
> **Static Head** is the height of the surface of the fluid above the gauge point.
> $$h_s = \frac{\gamma_w h_w}{\gamma_a}$$
> where $h_s$ = static head, m of air; $h_w$ = manometer reading, m of water; $\gamma_w$ = density of water $= 9.81 \ \text{kN/m}^3$ or $1000 \ \text{kg/m}^3$; $\gamma_a$ = density of air $= 1.2 \ \text{kg/m}^3$ at $101.325 \ \text{kPa}$ and $21.2\ ^\circ\text{C}$.
>
> **Velocity Head** is the head required to produce the flow of fluid.
> $$h_v = \frac{V_o^2}{2g}$$
> where $h_v$ = velocity head, m of air; $V_o$ = outlet velocity; $g = 9.81 \ \text{m/s}^2$ or $32.2 \ \text{ft/s}^2$.
>
> **Total Head** is the sum of the static head and velocity head.
> $$h = h_s + h_v$$

### What the static-head formula is actually doing

The manometer measures a pressure. A column of water of height $h_w$ and a column of air of height $h_s$ represent the same pressure when

$\gamma_w h_w = \gamma_a h_s$

so the conversion is nothing more than an equality of pressures read in two different fluids. For the chapter's standard air,

$\dfrac{\gamma_w}{\gamma_a} = \dfrac{1000}{1.2} = 833.3$

> [!success] Worth memorizing
> $1 \ \text{mm of water} = 0.8333 \ \text{m of air}$, and $1 \ \text{m of water} = 833.3 \ \text{m of air}$, **at standard air density only**.

> [!note] Teaching note on the constants
> Check the chapter's standard air against the ideal-gas equation: $\rho = P/RT = 101.325/(0.287 \times 294.35) = 1.1994 \approx 1.2 \ \text{kg/m}^3$. The odd-looking $21.2\ ^\circ\text{C}$ is chosen precisely so the density comes out at 1.2. Other texts standardize at $20\ ^\circ\text{C}$ or $21.1\ ^\circ\text{C}$ and get 1.20 to 1.21. Use the chapter's value when a problem comes from this book, and use $\rho = P/RT$ whenever the gas is not standard air, which is the usual case in a draft-fan problem.

> [!warning] Trap
> The page lists $\gamma_w$ as "$9.81 \ \text{kN/m}^3$ or $1000 \ \text{kg/m}^3$" and $\gamma_a$ as "$1.2 \ \text{kg/m}^3$" in the same where-list. Those are a specific weight and two densities sitting together. The ratio $\gamma_w/\gamma_a$ is only valid when both are taken in the **same** system: use $1000/1.2$, or use $9.81/0.011772$, never $9.81/1.2$. The last one gives 8.17 instead of 833.3, a factor of 102 error, and it is a distractor the board writes on purpose.

### Velocity head uses the outlet velocity

$h_v = V_o^2/2g$ is written on page 198 with the **outlet** velocity alone, which is the correct form when the fan draws from a large space at rest. When both inlet and outlet velocities are given, section 6 supersedes it with $(V_2^2 - V_1^2)/2g$.

---

## 4. Capacity, power, efficiency

> [!quote] Page 198 to 199, items 4 to 7
> **Capacity of Fan** is the volume flow rate measured at fan outlet.
> $$Q = AV$$
> **Power Output of Fan or Air Power** is based on fan volume and the fan total pressure.
> $$P_{\text{air}} = \gamma Q h$$
> **Power Input of Fan or Brake Power** is the power delivered to the fan shaft.
> $$P_{\text{brake}} = \frac{P_{\text{air}}}{e_m}$$
> **Static Efficiency of Fan** is the mechanical efficiency multiplied by the ratio of the static pressure to the total pressure.
> $$e_s = e_m\left(\frac{h_s}{h}\right)$$

Three notes govern the use of these.

**On $Q$.** Capacity is defined **at the fan outlet**, so the volume is stated at outlet conditions. Mass flow is $\dot m = \rho Q$ with $\rho$ at that same point. A fan is a constant-volume machine at fixed speed, which is the whole content of the third fan law.

**On $\gamma$ in the air-power equation.** For $P_{\text{air}}$ to come out in kilowatts with $Q$ in $\text{m}^3/\text{s}$ and $h$ in metres of air, $\gamma$ must be a **specific weight in kN/m³**:

$\gamma_a = \rho_a g = 1.2 \times 9.81 = 11.772 \ \text{N/m}^3 = 0.011772 \ \text{kN/m}^3$

**On the two efficiencies.** $e_m$ is referenced to total head, $e_s$ to static head. Since $h_s < h$ always, $e_s < e_m$ always. A board item that reports a static efficiency higher than the mechanical efficiency is reporting a mistake.

> [!example] Example 1: heads, power, and both efficiencies
> A centrifugal fan discharges through a rectangular outlet $900 \ \text{mm} \times 600 \ \text{mm}$ at an outlet velocity of $12 \ \text{m/s}$. A water manometer at the discharge reads $50 \ \text{mm}$. Air is standard, $\rho_a = 1.2 \ \text{kg/m}^3$. Mechanical efficiency is $65\%$. Find the capacity, the three heads, the air power, the brake power, and the static efficiency.
>
> **Given**
> $A = 0.900 \ \text{m} \times 0.600 \ \text{m}$
> $V_o = 12 \ \text{m/s}$
> $h_w = 50 \ \text{mm} = 0.050 \ \text{m of water}$
> $\gamma_w = 1000 \ \text{kg/m}^3$, $\gamma_a = 1.2 \ \text{kg/m}^3$, $g = 9.81 \ \text{m/s}^2$, $e_m = 0.65$
>
> **Capacity**
> $Q = AV$
> $A = (0.900 \ \text{m})(0.600 \ \text{m}) = 0.540 \ \text{m}^2$
> $Q = (0.540 \ \text{m}^2)(12 \ \text{m/s}) = 6.48 \ \text{m}^3/\text{s}$
>
> **Static head**
> $h_s = \dfrac{\gamma_w h_w}{\gamma_a}$
> $h_s = \dfrac{(1000 \ \text{kg/m}^3)(0.050 \ \text{m})}{1.2 \ \text{kg/m}^3} = 41.67 \ \text{m of air}$
>
> **Velocity head**
> $h_v = \dfrac{V_o^2}{2g}$
> $h_v = \dfrac{(12 \ \text{m/s})^2}{2(9.81 \ \text{m/s}^2)} = \dfrac{144 \ \text{m}^2/\text{s}^2}{19.62 \ \text{m/s}^2} = 7.34 \ \text{m of air}$
>
> **Total head**
> $h = h_s + h_v$
> $h = 41.67 \ \text{m} + 7.34 \ \text{m} = 49.01 \ \text{m of air}$
>
> **Air power**
> $\gamma_a = \rho_a g = (1.2 \ \text{kg/m}^3)(9.81 \ \text{m/s}^2) = 11.772 \ \text{N/m}^3 = 0.011772 \ \text{kN/m}^3$
> $P_{\text{air}} = \gamma_a Q h$
> $P_{\text{air}} = (0.011772 \ \text{kN/m}^3)(6.48 \ \text{m}^3/\text{s})(49.01 \ \text{m}) = 3.738 \ \text{kW}$
>
> **Brake power**
> $P_{\text{brake}} = \dfrac{P_{\text{air}}}{e_m}$
> $P_{\text{brake}} = \dfrac{3.738 \ \text{kW}}{0.65} = 5.751 \ \text{kW}$
>
> **Static efficiency**
> $e_s = e_m\left(\dfrac{h_s}{h}\right)$
> $e_s = 0.65\left(\dfrac{41.67 \ \text{m}}{49.01 \ \text{m}}\right) = 0.65(0.8502) = 0.5527$
>
> > [!success] Results
> > $Q = 6.48 \ \text{m}^3/\text{s}$, $h_s = 41.67 \ \text{m air}$, $h_v = 7.34 \ \text{m air}$, $h = 49.01 \ \text{m air}$
> > $P_{\text{air}} = 3.74 \ \text{kW}$, $P_{\text{brake}} = 5.75 \ \text{kW}$, $e_s = 55.3\%$

> [!note] Teaching note: the same answer without ever entering metres of air
> Air power is a product of volume flow and pressure rise, so the air column is a convenience, not a necessity. Working the same numbers in pressure:
>
> static pressure: $\Delta p_s = \gamma_w h_w = (9.81 \ \text{kN/m}^3)(0.050 \ \text{m}) = 0.4905 \ \text{kPa}$
> velocity pressure: $\Delta p_v = \tfrac{1}{2}\rho V_o^2 = \tfrac{1}{2}(1.2 \ \text{kg/m}^3)(12 \ \text{m/s})^2 = 86.4 \ \text{Pa} = 0.0864 \ \text{kPa}$
> total: $\Delta p = 0.5769 \ \text{kPa}$
> $P_{\text{air}} = Q\,\Delta p = (6.48 \ \text{m}^3/\text{s})(0.5769 \ \text{kPa}) = 3.738 \ \text{kW}$
>
> Identical to three decimals, because $\gamma_a h_s \equiv \gamma_w h_w$ by construction. Use this as a standing check on any answer produced through the air column. If the two routes disagree, the density used in $h_s$ is wrong.

---

## 5. The fan laws

> [!quote] Page 199, Fan Laws
> There are 3 basic fan laws which encompass all fan functional principles.
>
> **1. Fan Speed Variations** (constant fan size, constant density). If the speed (rpm) is varied:
> $$\frac{Q_2}{Q_1} = \frac{N_2}{N_1} \qquad \frac{h_2}{h_1} = \left(\frac{N_2}{N_1}\right)^2 \qquad \frac{P_2}{P_1} = \left(\frac{N_2}{N_1}\right)^3$$
>
> **2. Fan Size Variations** (constant speed, constant density). If fan wheel diameter $D$ is varied:
> $$\frac{Q_2}{Q_1} = \left(\frac{D_2}{D_1}\right)^3 \qquad \frac{h_2}{h_1} = \left(\frac{D_2}{D_1}\right)^2 \qquad \frac{P_2}{P_1} = \left(\frac{D_2}{D_1}\right)^5$$
>
> **3. Gas Density Variation** (constant fan size, constant speed). If density is varied:
> $$Q_2 = Q_1 \qquad \frac{h_2}{h_1} = \frac{\rho_2}{\rho_1} \qquad \frac{P_2}{P_1} = \frac{\rho_2}{\rho_1}$$

Each law holds **two** of the three variables constant and varies the third. Naming which two are held is the first step of every fan-law problem.

The exponents are not arbitrary. Volume flow scales as (blade tip speed) times (flow area), that is $ND \times D^2$; head scales as the square of tip speed, $(ND)^2$; power is $\rho Q h$, so it scales as the product. Holding $D$ fixed gives $N^1, N^2, N^3$. Holding $N$ fixed gives $D^3, D^2, D^5$. Holding both fixed and varying only $\rho$ leaves the velocities untouched, so $Q$ cannot change at all, and only the density factor in pressure and power survives.

> [!warning] Trap: what $h$ means in the third law
> In the first two laws $h$ can be read either as pressure or as metres of air, because density is constant and the two are proportional. In the **third** law they are not interchangeable. A fan at fixed speed and fixed size produces a fixed **column of gas**, so if $h$ meant metres of air it would be constant and the law would read $h_2 = h_1$. The law as written, $h_2/h_1 = \rho_2/\rho_1$, is a statement about **pressure rise**, equivalently about the manometer reading in millimetres of water. Read the third law in pressure units, always.

> [!warning] Trap: this is the affinity law
> The speed relations are identical in form to the pump affinity laws. The board writes items that swap the exponents of $Q$ and $h$, or that apply the diameter set while the speed is also changing. When both $N$ and $D$ change, the laws must be combined: $Q \propto ND^3$, $h \propto N^2D^2$, $P \propto \rho N^3 D^5$.

> [!example] Example 2: speed variation
> A fan running at $600 \ \text{rpm}$ delivers $5.0 \ \text{m}^3/\text{s}$ against a static pressure of $25 \ \text{mm}$ of water and requires $3.0 \ \text{kW}$ at the shaft. The speed is raised to $750 \ \text{rpm}$. Same fan, same air. Find the new capacity, static pressure, and power.
>
> **Given**
> $N_1 = 600 \ \text{rpm}$, $N_2 = 750 \ \text{rpm}$
> $Q_1 = 5.0 \ \text{m}^3/\text{s}$, $h_1 = 25 \ \text{mm water}$, $P_1 = 3.0 \ \text{kW}$
> Constant: fan size, density. Law 1 applies.
>
> **Speed ratio**
> $\dfrac{N_2}{N_1} = \dfrac{750 \ \text{rpm}}{600 \ \text{rpm}} = 1.25$
>
> **Capacity**
> $Q_2 = Q_1\left(\dfrac{N_2}{N_1}\right)$
> $Q_2 = (5.0 \ \text{m}^3/\text{s})(1.25) = 6.25 \ \text{m}^3/\text{s}$
>
> **Static pressure**
> $h_2 = h_1\left(\dfrac{N_2}{N_1}\right)^2$
> $h_2 = (25 \ \text{mm water})(1.25)^2 = (25 \ \text{mm water})(1.5625) = 39.06 \ \text{mm water}$
>
> **Power**
> $P_2 = P_1\left(\dfrac{N_2}{N_1}\right)^3$
> $P_2 = (3.0 \ \text{kW})(1.25)^3 = (3.0 \ \text{kW})(1.9531) = 5.86 \ \text{kW}$
>
> > [!success] Results
> > $Q_2 = 6.25 \ \text{m}^3/\text{s}$, $h_2 = 39.1 \ \text{mm of water}$, $P_2 = 5.86 \ \text{kW}$
>
> > [!note] Teaching note
> > A 25 percent speed increase costs 95 percent more shaft power. This cube law is the entire economic argument for variable-speed drives on draft fans: throttling a damper to cut flow by 20 percent saves almost nothing, while slowing the fan by 20 percent cuts power to $0.8^3 = 51\%$.

> [!example] Example 3: density variation
> A fan tested on standard air, $\rho_1 = 1.2 \ \text{kg/m}^3$, delivers $4.0 \ \text{m}^3/\text{s}$ at $125 \ \text{mm}$ of water and draws $6.5 \ \text{kW}$. The same fan, at the same speed, is put to work on flue gas at $200\ ^\circ\text{C}$ and $101.325 \ \text{kPa}$, with $R_g = 0.287 \ \text{kJ/kg}\cdot\text{K}$. Find the new capacity, pressure, and power.
>
> **Given**
> $Q_1 = 4.0 \ \text{m}^3/\text{s}$, $h_1 = 125 \ \text{mm water}$, $P_1 = 6.5 \ \text{kW}$, $\rho_1 = 1.2 \ \text{kg/m}^3$
> $T_2 = 200 + 273.15 = 473.15 \ \text{K}$
> Constant: size, speed. Law 3 applies.
>
> **New density**
> $\rho_2 = \dfrac{P}{R_g T_2}$
> $\rho_2 = \dfrac{101.325 \ \text{kPa}}{(0.287 \ \text{kJ/kg}\cdot\text{K})(473.15 \ \text{K})} = \dfrac{101.325}{135.79} = 0.7462 \ \text{kg/m}^3$
>
> **Density ratio**
> $\dfrac{\rho_2}{\rho_1} = \dfrac{0.7462 \ \text{kg/m}^3}{1.2 \ \text{kg/m}^3} = 0.6218$
>
> **Capacity**
> $Q_2 = Q_1 = 4.0 \ \text{m}^3/\text{s}$
>
> **Pressure**
> $h_2 = h_1\left(\dfrac{\rho_2}{\rho_1}\right)$
> $h_2 = (125 \ \text{mm water})(0.6218) = 77.7 \ \text{mm water}$
>
> **Power**
> $P_2 = P_1\left(\dfrac{\rho_2}{\rho_1}\right)$
> $P_2 = (6.5 \ \text{kW})(0.6218) = 4.04 \ \text{kW}$
>
> > [!success] Results
> > $Q_2 = 4.0 \ \text{m}^3/\text{s}$, $h_2 = 77.7 \ \text{mm of water}$, $P_2 = 4.04 \ \text{kW}$
>
> > [!note] Teaching note
> > The fan moves the same cubic metres per second and always will at that speed, but it moves 38 percent less mass and develops 38 percent less pressure. This is the reason an induced-draft fan handling hot gas must be sized on the **hot** density while its motor is checked against the **cold** density: on a cold start, before the gas heats up, the same fan draws its full standard-air power, and a motor sized on the hot-running figure trips.

---

## 6. Bernoulli's equation applied to a fan

> [!quote] Page 199
> Total Head = Static Pressure Head + Velocity Head
> $$h = \frac{P_2 - P_1}{\gamma_a} + \frac{V_2^2 - V_1^2}{2g}$$
> where $P_2 = \gamma_{w2}h_2$, $P_1 = \gamma_{w1}h_1$, $\gamma_a$ = specific weight of air, $\gamma_w$ = specific weight of water, $P_2$ = discharge pressure, $P_1$ = inlet pressure, $V_2$ = discharge velocity, $V_1$ = inlet velocity.

This is the general statement; the $h = h_s + h_v$ of section 3 is its special case with $P_1 = 0$ gauge and $V_1 = 0$. Two readings are worth fixing.

**Both pressures are gauge pressures read from water manometers**, one at the inlet and one at the discharge, which is why the chapter writes them as $\gamma_w h$ products. An exhauster has $P_1 < 0$ and the subtraction $P_2 - P_1$ becomes an addition of magnitudes.

**The elevation term is absent** because the density of air makes any realistic $z$ difference negligible. There is no friction term either, because $h$ here is the head the fan delivers to the gas, not the head the duct system demands.

> [!example] Example 4: a blower with suction and discharge manometers
> A blower takes air through a duct in which the static gauge pressure is $25 \ \text{mm}$ of water **below** atmospheric, and discharges into a duct at $75 \ \text{mm}$ of water gauge. Inlet velocity is $6 \ \text{m/s}$, discharge velocity $15 \ \text{m/s}$. Air is standard, $\rho_a = 1.2 \ \text{kg/m}^3$, and the capacity is $3.0 \ \text{m}^3/\text{s}$. Mechanical efficiency is $60\%$. Find the total head in metres of air, the air power, the brake power, and the static efficiency.
>
> **Given**
> $h_{w1} = -0.025 \ \text{m of water}$ (below atmospheric)
> $h_{w2} = +0.075 \ \text{m of water}$
> $V_1 = 6 \ \text{m/s}$, $V_2 = 15 \ \text{m/s}$, $Q = 3.0 \ \text{m}^3/\text{s}$, $e_m = 0.60$
>
> **Static head**
> $h_s = \dfrac{\gamma_w (h_{w2} - h_{w1})}{\gamma_a}$
> $h_s = \dfrac{(1000 \ \text{kg/m}^3)\left[0.075 \ \text{m} - (-0.025 \ \text{m})\right]}{1.2 \ \text{kg/m}^3} = \dfrac{(1000)(0.100 \ \text{m})}{1.2} = 83.33 \ \text{m of air}$
>
> **Velocity head**
> $h_v = \dfrac{V_2^2 - V_1^2}{2g}$
> $h_v = \dfrac{(15 \ \text{m/s})^2 - (6 \ \text{m/s})^2}{2(9.81 \ \text{m/s}^2)} = \dfrac{225 - 36 \ \text{m}^2/\text{s}^2}{19.62 \ \text{m/s}^2} = \dfrac{189}{19.62} = 9.63 \ \text{m of air}$
>
> **Total head**
> $h = h_s + h_v = 83.33 \ \text{m} + 9.63 \ \text{m} = 92.96 \ \text{m of air}$
>
> **Air power**
> $P_{\text{air}} = \gamma_a Q h$
> $P_{\text{air}} = (0.011772 \ \text{kN/m}^3)(3.0 \ \text{m}^3/\text{s})(92.96 \ \text{m}) = 3.283 \ \text{kW}$
>
> **Brake power**
> $P_{\text{brake}} = \dfrac{3.283 \ \text{kW}}{0.60} = 5.472 \ \text{kW}$
>
> **Static efficiency**
> $e_s = e_m\left(\dfrac{h_s}{h}\right) = 0.60\left(\dfrac{83.33 \ \text{m}}{92.96 \ \text{m}}\right) = 0.60(0.8964) = 0.5378$
>
> > [!success] Results
> > $h = 92.96 \ \text{m of air}$, $P_{\text{air}} = 3.28 \ \text{kW}$, $P_{\text{brake}} = 5.47 \ \text{kW}$, $e_s = 53.8\%$
>
> > [!note] Teaching note
> > Had the negative sign on the suction reading been dropped, $h_s$ would come out as $41.67 \ \text{m}$ instead of $83.33 \ \text{m}$, halving the power. That exact wrong answer is standard board distractor material, so treat any "below atmospheric", "vacuum", or "suction" wording as an instruction to carry a minus sign into $P_2 - P_1$.

---

## 7. Where fans sit in a plant

> [!info] Context beyond pages 197 to 199
> The chapter treats the fan as an isolated machine. In the Group II syllabus it almost never appears that way. The three arrangements worth naming before tomorrow's chimney work:
>
> - **Forced draft:** a blower upstream of the furnace pushes combustion air in. The furnace runs above atmospheric pressure.
> - **Induced draft:** an exhauster downstream of the boiler, usually at the base of the stack, pulls flue gas out. The furnace runs below atmospheric.
> - **Balanced draft:** both, tuned so the furnace sits at or just below atmospheric pressure.
>
> The induced-draft fan is the direct bridge to the chimney chapter: the draft a chimney cannot supply by buoyancy alone is what the ID fan is sized to make up. Its gas is hot, so the third fan law governs its rating.

---

## Self-checks

> [!question]- 1. A fan is tested on standard air and later handles the same volume of a gas at half the density, at unchanged speed and size. What happens to the head in metres of gas, and what happens to the manometer reading?
> > [!success]- Answer
> > The head in **metres of gas** is unchanged, because the velocities in the machine are unchanged and head expressed as a column of the fluid being pumped depends only on those velocities. The **manometer reading** halves, because pressure is $\gamma_g h$ and $\gamma_g$ has halved. This is exactly what the third fan law states, once $h$ there is understood as pressure: $h_2/h_1 = \rho_2/\rho_1$.

> [!question]- 2. Why can the static efficiency never exceed the mechanical efficiency?
> > [!success]- Answer
> > $e_s = e_m (h_s/h)$ and $h = h_s + h_v$ with $h_v > 0$ for any fan actually moving gas, so $h_s/h < 1$ strictly. Physically, static efficiency credits the fan only with the pressure it produces and discards the kinetic energy carried out of the outlet, so it is a deliberately harsher accounting used where the discharge velocity is wasted.

> [!question]- 3. A fan's speed is raised by 10 percent and its wheel is replaced by one 5 percent larger. By what factor does the shaft power change?
> > [!success]- Answer
> > Combine the laws: $P \propto \rho N^3 D^5$. $\;(1.10)^3(1.05)^5 = (1.331)(1.2763) = 1.699$. Power rises about 70 percent. Applying only one of the two laws, the usual error, gives either 1.33 or 1.28.

> [!question]- 4. A manometer at a fan discharge reads 100 mm of water. A student converts it as $h_s = (9.81)(0.100)/1.2 = 0.818$ m of air. What went wrong, and what is the right value?
> > [!success]- Answer
> > A specific weight in $\text{kN/m}^3$ was divided by a density in $\text{kg/m}^3$. Either use $1000/1.2$ or use $9.81/0.011772$; both give $833.3$. The correct value is $h_s = 833.3 \times 0.100 = 83.33 \ \text{m of air}$, larger by a factor of about 102.

> [!question]- 5. Which fan type would you expect to develop the highest static pressure at a given wheel diameter and speed, and why?
> > [!success]- Answer
> > Of the axial types, the vaneaxial, because its guide vanes remove the swirl the wheel imparts and convert that tangential kinetic energy into static pressure; the propeller fan, with no housing and no vanes, develops the least. The centrifugal fan achieves high static pressure by a different route, recovering velocity in the scroll, and is the usual choice where duct resistance is high.

> [!question]- 6. An exhauster has an inlet gauge pressure of $-40 \ \text{mm}$ of water and a discharge gauge pressure of $+10 \ \text{mm}$ of water, with equal inlet and outlet velocities. What is the total head in metres of standard air?
> > [!success]- Answer
> > Equal velocities kill the velocity term, so $h = h_s$. $h_s = (1000/1.2)[0.010 - (-0.040)] = 833.3(0.050) = 41.67 \ \text{m of air}$. Note the machine still does work even though the discharge is barely above atmospheric; what it is paid for is the 50 mm of water total rise.

---

# Appendix A: Consolidated formula sheet

### Heads (all in metres of air unless noted)

| Quantity | Relation | Units expected |
|---|---|---|
| Static head | $h_s = \dfrac{\gamma_w h_w}{\gamma_a}$ | $h_w$ in m of water; $\gamma_w, \gamma_a$ in the same system |
| Velocity head | $h_v = \dfrac{V_o^2}{2g}$ | $V_o$ in m/s, $g$ in m/s² |
| Total head | $h = h_s + h_v$ | m of air |
| General (Bernoulli) | $h = \dfrac{P_2 - P_1}{\gamma_a} + \dfrac{V_2^2 - V_1^2}{2g}$ | $P = \gamma_w h_w$, gauge, sign carried |

### Flow and power

| Quantity | Relation | Units expected |
|---|---|---|
| Capacity (at outlet) | $Q = AV$ | m², m/s, m³/s |
| Air power | $P_{\text{air}} = \gamma_a Q h$ | $\gamma_a$ in kN/m³, $h$ in m of air, result kW |
| Air power (pressure form) | $P_{\text{air}} = Q\,\Delta p$ | $\Delta p$ in kPa, result kW |
| Brake power | $P_{\text{brake}} = P_{\text{air}}/e_m$ | kW |
| Mechanical efficiency | $e_m = P_{\text{air}}/P_{\text{brake}}$ | referenced to total head |
| Static efficiency | $e_s = e_m (h_s/h)$ | always $< e_m$ |

### Fan laws

| Varied | Held constant | $Q$ | $h$ (as pressure) | $P$ |
|---|---|---|---|---|
| Speed $N$ | $D$, $\rho$ | $\propto N$ | $\propto N^2$ | $\propto N^3$ |
| Size $D$ | $N$, $\rho$ | $\propto D^3$ | $\propto D^2$ | $\propto D^5$ |
| Density $\rho$ | $D$, $N$ | unchanged | $\propto \rho$ | $\propto \rho$ |
| Combined | none | $\propto ND^3$ | $\propto \rho N^2D^2$ | $\propto \rho N^3D^5$ |

### Constants used in this chapter

| Symbol | Value | Note |
|---|---|---|
| $\gamma_w$ | $9.81 \ \text{kN/m}^3$ or $1000 \ \text{kg/m}^3$ | page 197 to 198 |
| $\gamma_a$ | $1.2 \ \text{kg/m}^3$ at $101.325 \ \text{kPa}$, $21.2\ ^\circ\text{C}$ | equivalently $0.011772 \ \text{kN/m}^3$ |
| $\gamma_w/\gamma_a$ | $833.3$ | standard air only |
| $g$ | $9.81 \ \text{m/s}^2$ or $32.2 \ \text{ft/s}^2$ | page 198 |
| $R_{\text{air}}$ | $0.287 \ \text{kJ/kg}\cdot\text{K}$ | for non-standard density via $\rho = P/RT$ |
| $1 \ \text{mm water}$ | $9.81 \ \text{Pa} = 1 \ \text{kg/m}^2$ | needed for the chimney chapter |

---

# Appendix B: Error register

1. **Mixed-system density ratio.** $\gamma_w/\gamma_a$ must use both values in one system: $1000/1.2$ or $9.81/0.011772$, giving $833.3$. The mixed form $9.81/1.2 = 8.17$ is wrong by a factor of about 102 and appears as a distractor.
2. **Millimetres left as millimetres.** $h_w$ enters the static-head formula in **metres** of water. A 50 mm reading is 0.050 m.
3. **Specific weight versus density in the power equation.** $P_{\text{air}} = \gamma Q h$ needs $\gamma$ in kN/m³. Using $1.2$ directly gives an answer 9.81 times too small in kW, or a result that is really in kgf·m/s.
4. **The third fan law is about pressure, not about metres of air.** At fixed speed and size the column of gas is constant; it is the pressure that scales with density.
5. **The third fan law does not scale $Q$.** A fan is a constant-volume machine at fixed speed. $Q_2 = Q_1$ regardless of density. Writing $Q \propto \rho$ is a standard trap.
6. **Speed law exponents swapped.** $Q \propto N$, $h \propto N^2$, $P \propto N^3$. The same ordering as the pump affinity laws.
7. **Size law used while the speed also changes.** $P \propto D^5$ holds only at constant $N$. When both vary, use $P \propto \rho N^3 D^5$.
8. **Sign of a suction pressure.** An exhauster inlet or any "below atmospheric" reading enters $P_2 - P_1$ as a negative number, which increases the head. Dropping it typically halves the answer.
9. **Static efficiency reported above mechanical efficiency.** Impossible, since $h_s/h < 1$.
10. **Capacity measured at the wrong point.** The chapter defines $Q$ at the **fan outlet**. Mass flow must use the density at that same state.
11. **Velocity head from the wrong velocity.** Use $V_o^2/2g$ only when the inlet is effectively at rest; otherwise the Bernoulli form with $V_2^2 - V_1^2$ governs.
12. **Standard air assumed for hot gas.** The $833.3$ factor and the $1.2 \ \text{kg/m}^3$ constant belong to $101.325 \ \text{kPa}$ and $21.2\ ^\circ\text{C}$. For flue gas or altitude, recompute $\rho = P/RT$ first.
13. **Blower and exhauster defined by pressure rise.** In this chapter they are defined by **where the resistance sits**, discharge side for a blower and inlet side for an exhauster. Definitional items test exactly that wording.
14. **Tubeaxial and vaneaxial confused.** Both sit in a cylinder; only the vaneaxial has guide vanes.
15. **Source wording to note.** Page 197 to 198 labels $\gamma_w$ and $\gamma_a$ as "density" while listing $\gamma_w = 9.81 \ \text{kN/m}^3$, which is a specific weight. The formulas are consistent as long as the ratio is taken within one system; read the symbols as specific weights and the chapter is coherent throughout.

---

# Appendix C: Source index

| Page | Content | Where it landed |
|---|---|---|
| 197 (top) | Chapter heading; definitions of fan, blower, exhauster | Section 1 |
| 197 (middle) | Types of fan, items 1 to 4 | Section 2 |
| 197 (bottom) | Performance of fans, definition; static head, item 1, with $h_s$, $h_w$, $\gamma_w$ | Section 3 |
| 198 (top) | Remainder of the static-head where-list: $\gamma_w = 9.81 \ \text{kN/m}^3$ or $1000 \ \text{kg/m}^3$, $\gamma_a = 1.2 \ \text{kg/m}^3$ at $101.325 \ \text{kPa}$ and $21.2\ ^\circ\text{C}$ | Section 3, Appendix A constants |
| 198 (item 2) | Velocity head, $h_v = V_o^2/2g$ | Section 3 |
| 198 (item 3) | Total head, $h = h_s + h_v$ | Section 3 |
| 198 (item 4) | Capacity of fan, $Q = AV$ | Section 4 |
| 198 (item 5) | Power output or air power, $P_{\text{air}} = \gamma Q h$ | Section 4, Examples 1 and 4 |
| 198 (item 6) | Power input or brake power, $P_{\text{brake}} = P_{\text{air}}/e_m$ | Section 4, Examples 1 and 4 |
| 199 (item 7) | Static efficiency, $e_s = e_m(h_s/h)$ | Section 4, Examples 1 and 4 |
| 199 (middle) | Fan laws 1 to 3, all nine relations | Section 5, Examples 2 and 3 |
| 199 (bottom) | Bernoulli's equation applied to fan, with the $P = \gamma_w h$ definitions | Section 6, Example 4 |

No page content is unused. The chapter pages supplied carry no figures and no solved problems; Examples 1 through 4 are board-format items constructed on the chapter's own relations and constants. Section 7 is context added beyond the pages and is marked as such.
