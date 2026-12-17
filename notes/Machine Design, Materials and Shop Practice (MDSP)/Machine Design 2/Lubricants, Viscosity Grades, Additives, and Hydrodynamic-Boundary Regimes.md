---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Bearings & lubrication"
subtopic:
  - "Lubricants & lubrication"
  - "Journal bearings & hydrodynamics"
board-subject: MD
semester: 4th Year - 2nd Semester
status: unread
needs:
  - "[[Fluid Properties and Fundamentals]]"
  - "[[Introduction to Machine Design]]"
---

# Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes

> [!abstract] Overview
> This reading pack builds directly on viscosity and Newtonian shear from [[Fluid Properties and Fundamentals]] and on contact stress and service factors from [[Introduction to Machine Design]]. It supplies the lubricant physics, grading systems, additive chemistry, and Stribeck regime framework that [[Sliding Contact Bearings]] uses for journal-bearing thermal design and [[Rolling Contact Bearings]] uses for rolling-element lubrication and grease selection.

---

## 1. Why machine surfaces need a lubricant film

Even a ground steel journal with a mirror finish is rough at the micrometer scale. Under a profilometer, two mating machine surfaces meet only at their highest microscopic peaks, called **asperities**. Because the entire radial or axial load concentrates on those tiny contact tips, the local stress reaches the yield strength of the softer metal almost immediately. When one surface slides over the other without a separating layer, the peaks weld microscopically and shear apart. That cycle produces **adhesive wear**, high friction, and rapid heat generation.

A lubricant prevents this failure by placing a controlled, low-shear-strength medium between the two solids. In an operating machine, a lubricant performs five distinct jobs:

1. **Reduce friction** by replacing solid-to-solid shear with fluid shear (or a weak chemical boundary layer).
2. **Prevent wear** by physically separating mating asperities or forming a sacrificial protective film.
3. **Remove heat** carried out of the load zone by circulating oil (critical in high-speed bearings and gears).
4. **Protect against rust and corrosion** by excluding moisture, oxygen, and combustion acids from bare metal.
5. **Flush contaminants and seal clearances** by sweeping wear debris toward filters (oils) or packing the housing lip against dust and water (greases).

> [!tip] Quick fact
> Viscosity is both the asset and the cost of fluid lubrication. A thicker oil builds a thicker load-carrying film at low speeds, but it also creates higher viscous shear drag and generates more heat at high speeds. Selecting a lubricant means picking the thinnest oil that still maintains a safe separating film at the hottest operating temperature.

![[lub-01-asperity-film-separation.webp|480]]
*Figure 1: Microscopic asperity contact across the three lubrication regimes, showing how the minimum film thickness $h_{\min}$ relative to composite surface roughness $R_q$ determines whether metal peaks collide or float on a pressurized fluid film.*

---

## 2. Viscosity, unit conversions, and viscous shear drag

### Dynamic versus kinematic viscosity

In [[Fluid Properties and Fundamentals]], a **Newtonian fluid** obeys Newton's law of viscosity: shear stress $\tau$ is directly proportional to the velocity gradient across the film,

$$\tau = \mu \frac{du}{dy} \approx \mu \frac{V}{h}$$

where $\mu$ is the **dynamic (absolute) viscosity**, $V$ is the relative sliding speed, and $h$ is the uniform film thickness. Because the shear stress resists sliding, dynamic viscosity directly controls both the fluid-film pressure generated in a bearing and the viscous drag force $F = \tau A$.

When oil flows through a capillary tube under its own weight in a standard viscometer, gravity supplies the driving head, which is proportional to density $\rho$. That test measures **kinematic viscosity** $\nu$, defined as the ratio of dynamic viscosity to mass density:

$$\nu = \frac{\mu}{\rho}$$

Industrial oil grades (ISO VG) and laboratory oil reports almost always state kinematic viscosity in **centistokes** ($\text{cSt} = \text{mm}^2/\text{s}$), whereas bearing friction and hydrodynamic equations require dynamic viscosity in $\text{Pa}\cdot\text{s}$, $\text{cP}$, or $\text{reyns}$. Converting between the two requires the oil's density or specific gravity at the exact operating temperature.

> [!warning] Textbook notation split: $Z$ versus $\mu$
> Two symbol conventions appear side by side in Machine Design board references. **Khurmi (Ch. 26)** writes dynamic viscosity as $Z$ (in $\text{kg/m}\cdot\text{s}$) and the coefficient of friction as $\mu$. **Faires, AERC Day 34, and Llovido (Sec. R)** write dynamic viscosity as $\mu$ (in $\text{reyns}$ or $\text{Pa}\cdot\text{s}$) and the coefficient of friction as $f$. Always check which symbol stands for viscosity before substituting into a bearing formula.[^1]

### Unit conversions and Saybolt Universal Seconds (SSU)

| Quantity | Unit | Exact SI equivalent | Practical board conversion |
| :--- | :--- | :--- | :--- |
| Dynamic viscosity ($\mu$ or $Z$) | $\text{Pa}\cdot\text{s} = \text{N}\cdot\text{s/m}^2$ | $1\ \text{kg/m}\cdot\text{s}$ | $1\ \text{Pa}\cdot\text{s} = 10\ \text{P} = 1000\ \text{cP}$ |
| Dynamic viscosity | Poise ($\text{P}$) | $0.1\ \text{Pa}\cdot\text{s}$ | $1\ \text{cP} = 1\ \text{mPa}\cdot\text{s} = 10^{-3}\ \text{Pa}\cdot\text{s}$ |
| Dynamic viscosity | Reyn ($\text{lbf}\cdot\text{s/in}^2$) | $6894.76\ \text{Pa}\cdot\text{s}$ | $1\ \text{reyn} \approx 6.9 \times 10^6\ \text{cP}$ ($1\ \mu\text{reyn} \approx 6.9\ \text{cP}$) |
| Kinematic viscosity ($\nu$) | Stokes ($\text{St} = \text{cm}^2/\text{s}$) | $10^{-4}\ \text{m}^2/\text{s}$ | $1\ \text{cSt} = 1\ \text{mm}^2/\text{s} = 10^{-6}\ \text{m}^2/\text{s}$ |
| Dynamic from kinematic | $Z_{\text{cP}}$ from $\nu_{\text{cSt}}$ | $Z = \rho\,\nu$ | $Z_{\text{cP}} = SG \times \nu_{\text{cSt}}$ |

Older U.S. specifications and many Philippine ME board problems report viscosity in **Saybolt Universal Seconds (SSU or SUS)**, the time $S$ in seconds for $60\ \text{mL}$ of oil to drain through a calibrated Saybolt orifice at a test temperature. Convert $S$ to kinematic or dynamic viscosity using the standard empirical relation:

$$\nu_{\text{cSt}} = 0.22\,S - \frac{180}{S} \qquad \text{(for } S > 100\text{ s)}$$

$$Z_{\text{cP}} = SG_t \left(0.22\,S - \frac{180}{S}\right) \qquad \text{and} \qquad Z_{\text{kg/m}\cdot\text{s}} = SG_t \left(0.000\,22\,S - \frac{0.18}{S}\right)$$

Because oil expands when heated, its specific gravity drops with temperature. Unless the problem states $SG$ at the operating temperature, correct $SG$ from the reference temperature ($60^\circ\text{F} = 15.5^\circ\text{C}$, where typical mineral oils have $\rho \approx 860\text{--}950\ \text{kg/m}^3$, average $900\ \text{kg/m}^3$ or $SG \approx 0.90$):

$$SG_t = SG_{60^\circ\text{F}} - 0.000\,35\,(t_{^\circ\text{F}} - 60) \qquad \text{or} \qquad SG_t = SG_{15.5^\circ\text{C}} - 0.000\,657\,(t_{^\circ\text{C}} - 15.5)$$

### Temperature dependence of oil viscosity

Unlike gases (whose viscosity rises with temperature because of molecular momentum transfer), liquid lubricants lose 75% to 90% of their dynamic viscosity between $40^\circ\text{C}$ and $90^\circ\text{C}$ because thermal energy overcomes intermolecular cohesion. Table 1 lists Khurmi's standard dynamic viscosity values for monograde SAE mineral oils across typical bearing operating temperatures.

*Table 1: Dynamic viscosity $Z$ in $\text{kg/m}\cdot\text{s}$ ($\text{Pa}\cdot\text{s}$) for monograde SAE oils (Khurmi Table 26.2).*

| Oil grade | $40^\circ\text{C}$ | $55^\circ\text{C}$ | $60^\circ\text{C}$ | $75^\circ\text{C}$ | $90^\circ\text{C}$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| SAE 10 | $0.027$ | $0.017$ | $0.014$ | $0.009$ | $0.005$ |
| SAE 20 | $0.042$ | $0.023$ | $0.020$ | $0.011$ | $0.0075$ |
| SAE 30 | $0.078$ | $0.040$ | $0.034$ | $0.019$ | $0.010$ |
| SAE 40 | $0.120$ | $0.060$ | $0.046$ | $0.027$ | $0.013$ |

![[lub-02-viscosity-temperature-sae.webp|480]]
*Figure 2: Dynamic viscosity $Z$ versus operating temperature for monograde SAE 10 through SAE 40 oils from Khurmi Table 26.2. Heating an SAE 40 oil from $40^\circ\text{C}$ to $90^\circ\text{C}$ cuts its dynamic viscosity by nearly an order of magnitude.*

> [!example] Worked Example 1: Saybolt Universal Seconds to cSt, cP, kg/m·s, and reyns
> A mineral lubricating oil has a Saybolt Universal viscosity of $S = 220\ \text{SSU}$ at $60^\circ\text{C}$ and a specific gravity of $SG_{15.5} = 0.895$ at $15.5^\circ\text{C}$. Find its specific gravity at $60^\circ\text{C}$, its kinematic viscosity in $\text{cSt}$, and its dynamic viscosity in $\text{cP}$, $\text{kg/m}\cdot\text{s}$, and $\mu\text{reyn}$.
>
> **Step 1. Correct the specific gravity to $60^\circ\text{C}$.**
> $$SG_{60} = 0.895 - 0.000\,657\,(60 - 15.5) = 0.895 - 0.0292 = 0.8658$$
>
> **Step 2. Compute the kinematic viscosity from SSU.**
> $$\nu = 0.22\,(220) - \frac{180}{220} = 48.40 - 0.818 = 47.58\ \text{cSt}$$
>
> **Step 3. Convert kinematic viscosity to dynamic viscosity.**
> $$Z_{\text{cP}} = SG_{60} \times \nu = 0.8658 \times 47.58\ \text{cSt} = 41.19\ \text{cP}$$
> $$Z = \frac{41.19}{1000} = 0.04119\ \text{kg/m}\cdot\text{s} = 0.04119\ \text{Pa}\cdot\text{s}$$
>
> **Step 4. Convert dynamic viscosity to reyns.**
> Using the exact factor $1\ \text{reyn} = 6894.76\ \text{Pa}\cdot\text{s}$:
> $$\mu = \frac{0.04119\ \text{Pa}\cdot\text{s}}{6894.76\ \text{Pa}\cdot\text{s/reyn}} = 5.97 \times 10^{-6}\ \text{reyn} = 5.97\ \mu\text{reyn}$$
> (The board approximation $41.19 / (6.9 \times 10^6)$ also gives $5.97\ \mu\text{reyn}$.)
>
> > [!success] Answer
> > $SG_{60} = 0.866$, $\nu = 47.6\ \text{cSt}$, $Z = 41.2\ \text{cP} = 0.0412\ \text{kg/m}\cdot\text{s}$, and $\mu = 5.97\ \mu\text{reyn}$.

> [!example] Worked Example 2: Viscous shear drag and power loss (SAE 10 versus SAE 40)
> A concentric journal of diameter $d = 80\ \text{mm}$ and length $L = 100\ \text{mm}$ runs at $N = 1500\ \text{rpm}$ inside a bearing with diametral clearance $c_d = 0.16\ \text{mm}$ (radial film thickness $h = c_r = c_d / 2 = 0.08\ \text{mm}$) at an operating oil temperature of $60^\circ\text{C}$. Compare the viscous shear stress, drag force, friction torque, and power lost to fluid shear when lubricated with SAE 10 versus SAE 40 oil.
>
> **Step 1. Compute journal surface speed and wetted shear area.**
> $$V = \frac{\pi d N}{60} = \frac{\pi\,(0.080\ \text{m})\,(1500\ \text{rpm})}{60\ \text{s/min}} = 6.2832\ \text{m/s}$$
> $$A = \pi d L = \pi\,(0.080\ \text{m})\,(0.100\ \text{m}) = 0.025133\ \text{m}^2$$
> $$h = 0.08\ \text{mm} = 8.0 \times 10^{-5}\ \text{m}$$
>
> **Step 2. Evaluate SAE 10 at $60^\circ\text{C}$ ($Z = 0.014\ \text{kg/m}\cdot\text{s}$ from Table 1).**
> $$\tau_{10} = Z \frac{V}{h} = (0.014\ \text{Pa}\cdot\text{s})\,\frac{6.2832\ \text{m/s}}{8.0 \times 10^{-5}\ \text{m}} = 1099.56\ \text{Pa}$$
> $$F_{10} = \tau_{10} A = (1099.56\ \text{N/m}^2)\,(0.025133\ \text{m}^2) = 27.63\ \text{N}$$
> $$T_{10} = F_{10}\,\frac{d}{2} = (27.63\ \text{N})\,(0.040\ \text{m}) = 1.105\ \text{N}\cdot\text{m}$$
> $$P_{10} = F_{10}\,V = (27.63\ \text{N})\,(6.2832\ \text{m/s}) = 173.6\ \text{W}$$
>
> **Step 3. Evaluate SAE 40 at $60^\circ\text{C}$ ($Z = 0.046\ \text{kg/m}\cdot\text{s}$ from Table 1).**
> $$\tau_{40} = (0.046)\,\frac{6.2832}{8.0 \times 10^{-5}} = 3612.83\ \text{Pa}$$
> $$F_{40} = (3612.83)\,(0.025133) = 90.80\ \text{N}$$
> $$T_{40} = (90.80)\,(0.040) = 3.632\ \text{N}\cdot\text{m}$$
> $$P_{40} = (90.80)\,(6.2832) = 570.5\ \text{W}$$
>
> **Step 4. Compare.**
> Switching from SAE 10 to SAE 40 at the same clearance and speed increases viscous drag and heat generation by $0.046 / 0.014 = 3.29\times$.
>
> > [!success] Answer
> > **SAE 10**: $\tau = 1.10\ \text{kPa}$, $F = 27.6\ \text{N}$, $T = 1.11\ \text{N}\cdot\text{m}$, $P = 173.6\ \text{W}$.
> > **SAE 40**: $\tau = 3.61\ \text{kPa}$, $F = 90.8\ \text{N}$, $T = 3.63\ \text{N}\cdot\text{m}$, $P = 570.5\ \text{W}$ ($3.29\times$ higher shear power loss).

---

## 3. Viscosity Index (VI) and grading systems (ISO VG, SAE J300, SAE J306)

### Viscosity Index (VI)

Because machine temperatures swing between cold startup and hot steady-state running, engineers need a single number describing how strongly an oil's viscosity changes with temperature. **Viscosity Index (VI)** is a dimensionless number that measures that resistance to thinning. A **higher VI** means the viscosity curve is flatter, so the oil flows more easily when cold and retains more film thickness when hot.

> [!info] Origin and meaning of Viscosity Index (ASTM D2270)
> Dean and Davis originally introduced VI in 1929 to indicate the degree of refining of petroleum base stocks: Pennsylvania paraffinic oils (flattest viscosity-temperature curve) were assigned $\text{VI} = 100$, and Gulf Coast naphthenic oils (steepest curve) were assigned $\text{VI} = 0$. Modern hydrocracked base oils, synthetics, and polymer-thickened multigrades reach $\text{VI} = 120\text{--}180$.

For any test oil whose kinematic viscosity is $U$ at $40^\circ\text{C}$ and $Y$ at $100^\circ\text{C}$ (with $\text{VI} \le 100$), ASTM D2270 compares $U$ against two reference oils that have the exact same viscosity $Y$ at $100^\circ\text{C}$: a $\text{VI} = 0$ reference oil with $40^\circ\text{C}$ viscosity $L$, and a $\text{VI} = 100$ reference oil with $40^\circ\text{C}$ viscosity $H$:

$$\text{VI} = \frac{L - U}{L - H} \times 100$$

> [!tip] Quick fact
> **VI is not viscosity.** Two oils can have the exact same ISO VG 68 grade at $40^\circ\text{C}$ while one has $\text{VI} = 95$ (mineral) and another has $\text{VI} = 150$ (synthetic). Conversely, a light SAE 10W oil can have a higher VI than a heavy SAE 50 oil.

### Industrial and automotive grading systems

Three grading standards dominate Machine Design textbooks and plant specifications:

1. **ISO VG (ISO 3448, industrial oils)**: Classifies hydraulic, turbine, compressor, bearing, and industrial gear oils strictly by **midpoint kinematic viscosity in $\text{cSt}$ at $40^\circ\text{C}$**, with an allowed tolerance band of $\pm 10\%$. Standard grades follow a preferred-number progression: ISO VG 10, 15, 22, 32, 46, 68, 100, 150, 220, 320, 460, 680. For example, ISO VG 68 must measure between $61.2\ \text{cSt}$ and $74.8\ \text{cSt}$ at $40^\circ\text{C}$.
2. **SAE J300 (engine / crankcase oils)**: Uses a cold-cranking "W" (winter) rating at sub-zero temperatures and a high-temperature kinematic viscosity band at $100^\circ\text{C}$. A **monograde** such as SAE 30 meets only the $100^\circ\text{C}$ band ($9.3\text{--}12.5\ \text{cSt}$). A **multigrade** such as **SAE 10W-30** starts with a thin SAE 10W base oil for cold cranking and adds **VI improver polymers** that uncoil at high temperature so the blend stays inside the SAE 30 band at $100^\circ\text{C}$.
3. **SAE J306 (automotive gear oils)**: Uses higher numerical labels (75W, 80W, 85W, 90, 140) intentionally offset from SAE J300 so mechanics cannot confuse engine oil with gear oil. **SAE 90 gear oil is not three times thicker than SAE 30 engine oil**; its viscosity at $40^\circ\text{C}$ and $100^\circ\text{C}$ overlaps **SAE 40 to SAE 50** engine oil (roughly ISO VG 150–220).

![[lub-03-iso-sae-grade-comparison.webp|480]]
*Figure 3: Equivalent kinematic viscosity bands at $40^\circ\text{C}$ across ISO VG industrial oils, SAE J300 crankcase grades, and SAE J306 gear grades. Notice that SAE 90 gear oil aligns with SAE 40–50 crankcase oil, not with an oil twice as thick.*

> [!example] Worked Example 3: Computing Viscosity Index (ASTM D2270) and checking ISO VG 68 compliance
> A candidate turbine bearing oil has a kinematic viscosity of $U = 72.0\ \text{cSt}$ at $40^\circ\text{C}$ and $Y = 8.60\ \text{cSt}$ at $100^\circ\text{C}$. From ASTM D2270 tables at $Y = 8.60\ \text{cSt}$, the reference viscosities are $L = 123.3\ \text{cSt}$ ($\text{VI} = 0$) and $H = 68.78\ \text{cSt}$ ($\text{VI} = 100$). Compute the oil's Viscosity Index and determine whether it meets the **ISO VG 68** specification.
>
> **Step 1. Compute Viscosity Index.**
> $$\text{VI} = \frac{L - U}{L - H} \times 100 = \frac{123.3 - 72.0}{123.3 - 68.78} \times 100 = \frac{51.3}{54.52} \times 100 = 94.1$$
>
> **Step 2. Check the ISO VG 68 tolerance band ($\pm 10\%$ around $68\ \text{cSt}$ at $40^\circ\text{C}$).**
> $$\nu_{\min} = 0.90 \times 68\ \text{cSt} = 61.2\ \text{cSt}$$
> $$\nu_{\max} = 1.10 \times 68\ \text{cSt} = 74.8\ \text{cSt}$$
> Because $61.2 \le 72.0 \le 74.8\ \text{cSt}$, the oil passes ISO VG 68.
>
> > [!success] Answer
> > $\text{VI} = 94.1$ (typical paraffinic mineral oil), and the oil **passes ISO VG 68** ($72.0\ \text{cSt}$ lies inside $61.2\text{--}74.8\ \text{cSt}$).

> [!example] Worked Example 4: Selecting an ISO VG and SAE grade from required dynamic viscosity
> A journal bearing thermal analysis requires an oil with dynamic viscosity $Z = 0.088\ \text{kg/m}\cdot\text{s}$ at $40^\circ\text{C}$. The candidate mineral oil has $SG_{40} = 0.875$. Select the matching ISO VG industrial grade and state its approximate SAE crankcase and SAE gear equivalents.
>
> **Step 1. Convert dynamic viscosity to centipoise.**
> $$Z_{\text{cP}} = 0.088\ \text{kg/m}\cdot\text{s} \times 1000\ \frac{\text{cP}}{\text{kg/m}\cdot\text{s}} = 88.0\ \text{cP}$$
>
> **Step 2. Convert dynamic viscosity to kinematic viscosity at $40^\circ\text{C}$.**
> $$\nu_{40} = \frac{Z_{\text{cP}}}{SG_{40}} = \frac{88.0\ \text{cP}}{0.875} = 100.57\ \text{cSt}$$
>
> **Step 3. Match to the ISO VG band and SAE equivalents.**
> ISO VG 100 spans $90.0\text{--}110.0\ \text{cSt}$ at $40^\circ\text{C}$, so $100.57\ \text{cSt}$ sits right at the midpoint. From Figure 3, ISO VG 100 corresponds approximately to **SAE 30** crankcase oil and **SAE 80W–85W** gear oil.
>
> > [!success] Answer
> > Specify **ISO VG 100** ($\nu_{40} = 100.6\ \text{cSt}$, inside $90.0\text{--}110.0\ \text{cSt}$), roughly equivalent to **SAE 30** engine oil or **SAE 80W–85W** gear oil.

---

## 4. Physical, thermal, and chemical oil properties

Viscosity selects the grade, but six physical and chemical test properties decide whether an oil survives cold starts, hot running, water ingress, and acid buildup.

| Property | Standard test meaning | Practical design rule |
| :--- | :--- | :--- |
| **Cloud point** | Temperature where dissolved paraffin wax first precipitates as a cloudy haze. | Warns of filter plugging in cold environments. |
| **Pour point** | Lowest temperature at which the oil still flows under gravity (typically $3^\circ\text{C}$ above the solid-set point). | Keep pour point at least $10^\circ\text{C}$ below the lowest expected startup temperature. |
| **Flash point** | Lowest temperature where oil vapor ignites momentarily when exposed to a test flame (Cleveland Open Cup). | Indicates volatility and fire safety; most mineral lube oils flash above $190\text{--}230^\circ\text{C}$. |
| **Fire point** | Temperature (typically $20\text{--}30^\circ\text{C}$ above flash point) where vapor sustains continuous burning for at least 5 seconds. | Marks sustained combustion hazard near hot exhausts or steam lines. |
| **Neutralization number (TAN / TBN)** | Milligrams of $\text{KOH}$ required to neutralize acids in $1\ \text{g}$ of oil (**Total Acid Number, TAN**) or the equivalent acid neutralized by basic additives (**Total Base Number, TBN**). | Rising **TAN** tracks oxidation in industrial oils; falling **TBN** tracks depletion of acid-neutralizing detergents in engines. |
| **Demulsibility** | Ability of an oil to separate rapidly from entrained water. | Essential in steam turbines, compressors, and circulating bearing sumps so free water can be drained instead of forming sludge. |
| **Oiliness (lubricity)** | Tendency of polar lubricant molecules to adsorb tightly onto metal surfaces under high pressure. | Governs friction in **boundary lubrication** where bulk viscosity can no longer separate the surfaces. |

### Thermal oxidation ceiling and the Arrhenius $10^\circ\text{C}$ rule

Mineral oils begin to oxidize rapidly when oxygen reacts with hot hydrocarbons to form organic acids, varnish, and sludge, which in turn thicken the oil and corrode bearing linings. Continuous bulk oil temperatures in standard mineral-oil bearings and gearboxes should stay below **$90\text{--}105^\circ\text{C}$** (and rolling bearings should never exceed $150^\circ\text{C}$ even with specialized greases, as noted in [[Rolling Contact Bearings]]).

Above roughly **$60\text{--}65^\circ\text{C}$**, the oxidation rate follows the **Arrhenius $10^\circ\text{C}$ rule**: every $10^\circ\text{C}$ ($18^\circ\text{F}$) rise in continuous bulk oil temperature roughly **doubles the oxidation rate** and **halves the useful oil service life**:

$$L(T) = L_0 \cdot 2^{-(T - T_0)/10}$$

where $L_0$ is the baseline oil life at reference temperature $T_0$ (in $^\circ\text{C}$).

![[lub-04-thermal-points-oxidation.webp|480]]
*Figure 4: Operating temperature window for mineral lubricating oils (left), spanning pour/cloud limits to flash/fire points, and the exponential loss of oil service life above $65^\circ\text{C}$ under the Arrhenius $10^\circ\text{C}$ oxidation rule (right).*

> [!example] Worked Example 5: Estimating oil service life under the Arrhenius $10^\circ\text{C}$ rule
> A circulating turbine-oil system delivers a rated oil service life of $L_0 = 4000\ \text{h}$ when held at a bulk sump temperature of $T_0 = 65^\circ\text{C}$. Because of fouled oil-cooler tubes, the sump temperature climbs to $T = 95^\circ\text{C}$ and stays there. Estimate the reduced oil service life.
>
> **Step 1. Find the temperature rise above the baseline.**
> $$\Delta T = T - T_0 = 95^\circ\text{C} - 65^\circ\text{C} = 30^\circ\text{C}$$
>
> **Step 2. Count the number of $10^\circ\text{C}$ halving intervals.**
> $$n = \frac{\Delta T}{10^\circ\text{C}} = \frac{30}{10} = 3 \implies 2^3 = 8$$
>
> **Step 3. Compute the reduced service life.**
> $$L(95^\circ\text{C}) = \frac{4000\ \text{h}}{8} = 500\ \text{h}$$
>
> > [!success] Answer
> > Running $30^\circ\text{C}$ hotter cuts the oil life by a factor of $8$, from $4000\ \text{h}$ down to **$500\ \text{h}$**.

---

## 5. Base oils and the additive package

Every commercial lubricating oil is a blend of **base oil** (typically $75\text{--}99\%$ by volume) and a tailored **additive package** ($1\text{--}25\%$).

### Base oil families (API Groups I–V)

- **Mineral base oils (Groups I, II, III)**: Refined from crude petroleum. Group I (solvent-refined) has the lowest VI ($\approx 80\text{--}119$) and highest sulfur; Group II (hydrotreated) improves oxidation stability; Group III (severely hydrocracked) reaches $\text{VI} > 120$ and is marketed as synthetic in many automotive oils.
- **Synthetic base oils (Groups IV and V)**: Chemically synthesized for uniform molecular weight. **PAO (polyalphaolefin, Group IV)** delivers high VI ($130\text{--}150$), very low pour points (below $-40^\circ\text{C}$), and strong oxidation resistance. **Esters and polyalkylene glycols (Group V)** handle extreme temperatures, high loads (worm gears), or fire-resistant hydraulic service, though seal compatibility must be checked.

### The additive dictionary

Board exams frequently shuffle additive functions. Grouping additives by **where they act inside the machine** makes their roles easy to separate:

| Zone | Additive family | Typical chemistry | Exact function and key distinction |
| :--- | :--- | :--- | :--- |
| **Air-oil interface** | **Anti-foam agents** | Dimethyl silicones | Weaken bubble surface tension so entrained air bursts before reaching pump suction. |
| **Bulk oil** | **VI improvers** | Long-chain polymers (OCP, PMA) | Coils expand as oil heats up and offset base-oil thinning in multigrades. Heavy gear shear can permanently chop the polymers ("shear thinning"). |
| **Bulk oil** | **Pour-point depressants** | Polymethacrylates | Modify paraffin wax crystals so they cannot interlock into a rigid gel at cold start. |
| **Bulk oil** | **Antioxidants** | Hindered phenols, aromatic amines | Interrupt free-radical oxidation chains to slow acid and sludge formation. |
| **Bulk oil** | **Dispersants** | Ashless succinimides | Wrap soot and sludge particles in micelles so contaminants stay suspended until caught by the oil filter. |
| **Bulk oil** | **Demulsifiers** | Alkoxylated resins | Speed up water-oil separation in wet industrial sumps. |
| **Metal surface** | **Detergents** | Overbased Ca/Mg sulfonates | Clean hot surfaces and **neutralize combustion acids** (supplying TBN). Unlike ashless dispersants, metallic detergents leave sulfated ash if burned. |
| **Metal surface** | **Anti-wear (AW)** | ZDDP (zinc dialkyldithiophosphate) | Forms a thin sacrificial glassy film under moderate boundary contact (cams, lifters, hydraulic vanes). |
| **Metal surface** | **Extreme pressure (EP)** | Sulfur-phosphorus (S–P) compounds | Reacts chemically at high contact flash temperatures to form low-shear metal sulfide/phosphide layers that stop scuffing in hypoid gears. Active sulfur EP can corrode yellow metals (bronze, brass, copper). |
| **Metal surface** | **Friction modifiers** | Polar fatty acids, molybdenum organics | Adsorb onto metal surfaces to boost **oiliness** and cut boundary friction. |
| **Metal surface** | **Rust inhibitors** | Polar amine/sulfonate films | Protect **ferrous** metals (iron and steel) from water and oxygen. |
| **Metal surface** | **Anti-corrosion inhibitors** | Triazoles, metal passivators | Protect **non-ferrous** metals (babbitt, bronze, copper-lead bearing overlays) from organic acids. |

![[lub-05-additive-mechanisms.webp|480]]
*Figure 5: Spatial map of lubricant additive action across the air-oil interface, bulk fluid phase, and metal boundary surface.*

> [!tip] Quick fact
> Two board-exam pairs are tested repeatedly: **detergents** are metallic and neutralize acids on hot surfaces, while **dispersants** are ashless and hold soot suspended in bulk oil; **rust inhibitors** protect ferrous steel from moisture, while **anti-corrosion inhibitors** passivate non-ferrous alloys (babbitt, bronze, copper) against oil acids.

---

## 6. Greases and solid lubricants

### Grease composition and release mechanism

A **lubricating grease** is a semi-solid dispersion of **$70\text{--}95\%$ liquid base oil** held inside a fibrous **$5\text{--}20\%$ thickener matrix** (usually a metallic soap), plus $0\text{--}10\%$ additives. Under bearing shear, the soap-fiber network bleeds base oil into the contact zone and reabsorbs it when motion stops. Grease is chosen over circulating oil when housings cannot be sealed oil-tight, speeds are low to moderate, or the bearing must keep dust and water out without an external pump.

### Thickener types and the dropping point

The **dropping point** (ASTM D566 / D2265) is the temperature at which grease transitions from semi-solid to liquid and drips from a standard test cup. Continuous operating temperature must stay well below the dropping point (typically $30\text{--}50^\circ\text{C}$ lower) so the oil does not permanently separate from the soap matrix.

*Table 2: Common grease thickeners, dropping points, and service traits.*

| Thickener | Typical dropping point | Water resistance | Service notes |
| :--- | :---: | :---: | :--- |
| **Lithium soap** | $180\text{--}200^\circ\text{C}$ | Good | Industry all-purpose standard for general ball and roller bearings. |
| **Lithium complex** | $> 260^\circ\text{C}$ | Good to excellent | High-temperature multipurpose upgrade; dominant in modern wheel and electric-motor bearings. |
| **Calcium (lime) soap** | $80\text{--}100^\circ\text{C}$ | Excellent | Smooth, water-resistant, low-temperature chassis and water-pump grease; limited by low dropping point.[^2] |
| **Sodium (soda) soap** | $150\text{--}175^\circ\text{C}$ | Poor (emulsifies) | Fibrous, higher dropping point than plain calcium soap, suited to dry service; washes out in wet environments.[^2] |
| **Polyurea (non-soap)** | $> 240^\circ\text{C}$ | Good | Long-life, ashless, high-speed electric-motor bearings; check compatibility before mixing with soap greases. |
| **Clay (bentone, non-soap)** | None (non-melting) | Good | High-temperature kilns and ovens; base oil still oxidizes above its thermal limit. |

> [!warning] Convention flag: Calcium versus sodium grease in Khurmi Ch. 27
> Modern tribology standards classify **calcium (lime) soap** as water-resistant (low dropping point) and **sodium (soda) soap** as water-soluble (higher dropping point, dry service). However, **Khurmi (Ch. 27, p. 1018)** reverses that pairing in its short rolling-bearing grease summary, assigning calcium-base grease to dry service and potassium/sodium-base grease to moisture. Know the modern tribology behavior for real engineering work, and recognize Khurmi's wording if a verbatim textbook recall item appears on a quiz.[^2]

### NLGI consistency grades and churning heat

The **National Lubricating Grease Institute (NLGI)** grades grease stiffness from **000** (semi-fluid) to **6** (solid block) using the **ASTM D217 worked cone penetration** test at $25^\circ\text{C}$ (depth in tenths of a millimeter that a standard cone sinks in 5 seconds). **Lower penetration means stiffer grease.**

- **NLGI 2** ($265\text{--}295$) is the standard consistency for most ball and roller bearings.
- **NLGI 000–0** ($355\text{--}475$) serve centralized lubrication lines and enclosed gearboxes that require pumpability.
- **NLGI 3–4** ($175\text{--}250$) resist slumping in vertically mounted, vibrating, or water-pump bearings.

Over-packing a rolling-element bearing housing with grease is a classic field failure: instead of lowering temperature, excess grease is continuously churned by the rolling elements, generating severe **churning heat** that oxidizes the base oil and blows out seals. Standard practice fills only **$30\text{--}50\%$** of the free housing cavity at moderate speeds (and even less at high speeds).

![[lub-06-nlgi-grease-consistency.webp|480]]
*Figure 6: NLGI consistency grades (000 through 6) mapped against ASTM D217 worked cone penetration at $25^\circ\text{C}$; NLGI 2 is the standard rolling-bearing grade.*

### Solid lubricants

When temperatures exceed liquid-oil limits, vacuum evaporates liquid films, or extreme static loads squeeze fluid out, **solid lubricants** provide low-shear lamellar or polymeric separation:

- **Graphite**: Layered carbon sheets that shear easily **only in the presence of absorbed moisture or condensable vapors**. Performs well in hot ambient air (up to $\sim 450^\circ\text{C}$ in air), but loses lubricity and becomes abrasive in dry vacuum or high-altitude space service.
- **Molybdenum disulfide ($\text{MoS}_2$)**: Weak van der Waals bonds between sulfur layers allow easy shear **without moisture**, making $\text{MoS}_2$ effective in vacuum, shock-loaded splines, and EP greases; oxidizes in air above roughly $350\text{--}400^\circ\text{C}$.
- **PTFE (polytetrafluoroethylene)**: Very low static and kinetic friction ($\mu \approx 0.04\text{--}0.10$) and broad chemical inertness for light-load, slow-speed dry bushings and food-grade equipment; limited by low thermal conductivity and creep under heavy load (ceiling $\sim 260^\circ\text{C}$).

---

## 7. Lubrication regimes and the Stribeck curve

### Specific film thickness ratio ($\Lambda$)

Whether a bearing runs smoothly for decades or scores in minutes depends on the ratio of the **minimum film thickness** $h_{\min}$ to the **composite root-mean-square surface roughness** $R_q$ of the two mating surfaces:

$$\Lambda = \frac{h_{\min}}{R_q} = \frac{h_{\min}}{\sqrt{R_{q1}^2 + R_{q2}^2}}$$

- **Boundary lubrication ($\Lambda < 1$)**: The film is thinner than the combined asperity height. Load is carried almost entirely by colliding metal peaks and adsorbed chemical boundary films (oiliness, ZDDP, EP). Friction is high ($\mu \approx 0.05\text{--}0.15$) and depends on surface chemistry rather than bulk viscosity.
- **Mixed lubrication ($1 \le \Lambda < 3$)**: Load is shared between pressurized fluid pockets and intermittent asperity contact. Friction drops sharply as speed or viscosity rises.
- **Full-film lubrication ($\Lambda \ge 3$)**: The pressurized lubricant completely separates both surfaces. Wear from sliding contact essentially ceases, friction is very low ($\mu \approx 0.001\text{--}0.01$), and viscous fluid shear governs drag.

Full-film lubrication occurs in three physical forms:

1. **Hydrodynamic (HD) lubrication**: Conformal surfaces (such as a journal inside a sleeve bearing) form a converging wedge; relative sliding drags viscous oil into the wedge and self-generates pressure to lift the shaft. Requires motion, a converging gap, and a viscous fluid.
2. **Elastohydrodynamic (EHL) lubrication**: Non-conformal concentrated contacts (rolling-element bearing balls/rollers and meshing gear teeth) generate Hertzian contact pressures of $1\text{--}3\ \text{GPa}$. Under that pressure, the metal elastically flattens into a tiny parallel land and the oil's viscosity spikes exponentially (**piezoviscosity**). Together those two effects trap a sub-micrometer load-carrying film.
3. **Hydrostatic lubrication**: An external high-pressure pump injects oil into recesses beneath the load so full separation exists even at **zero speed** (used in heavy turbine start-up lift systems, radio telescopes, and precision machine-tool ways).

### The Stribeck curve, Petroff's equation, McKee's equation, and the bearing modulus $K$

Plotting the coefficient of friction $\mu$ against the **bearing characteristic number (Hersey number)** $ZN/p$ produces the **Stribeck curve** (Figure 7), where $Z$ is dynamic viscosity, $N$ is shaft speed, and $p = W/(dl)$ is the projected bearing pressure.

For a lightly loaded, concentric full-film journal bearing, **Petroff's equation** integrates Newtonian shear around the full circumference to give friction torque and friction coefficient:

$$T_f = \frac{4\pi^2 \mu r^3 L n_s}{c_r} \qquad \text{and} \qquad f = 2\pi^2 \left(\frac{\mu n_s}{p}\right)\left(\frac{r}{c_r}\right)$$

where $\mu$ is dynamic viscosity ($\text{Pa}\cdot\text{s}$), $r$ is journal radius ($\text{m}$), $L$ is bearing length ($\text{m}$), $n_s = N/60$ is speed in $\text{rev/s}$, $c_r$ is radial clearance ($\text{m}$), and $p = W/(2rL)$ is projected pressure ($\text{Pa}$). The same parameters assemble into the dimensionless **Sommerfeld number**:

$$S = \left(\frac{r}{c_r}\right)^2 \frac{\mu n_s}{p}$$

In Khurmi's board-exam convention, **McKee's empirical equation** adds an end-leakage correction $k$ to the linear thick-film branch:

$$\mu = \frac{33}{10^8}\left(\frac{ZN}{p}\right)\left(\frac{d}{c}\right) + k$$

where $Z$ is in $\text{kg/m}\cdot\text{s}$, $N$ is in $\text{rpm}$, $p = W/(dl)$ is in $\text{N/mm}^2$ ($\text{MPa}$), $d/c$ is the ratio of journal diameter to **diametral clearance**, and $k = 0.002$ for standard bearing length ratios $0.75 \le l/d \le 2.8$.

### Thermal instability at the bearing modulus $K$

The value of $ZN/p$ at the bottom of the Stribeck curve is the **bearing modulus $K$**. Although friction is lowest at $K$, operating there is **thermally unstable**:

- **To the right of $K$ (hydrodynamic branch, self-regulating)**: If oil temperature rises slightly, viscosity $Z$ drops, so $ZN/p$ moves left toward lower friction. Lower friction produces less heat, so the bearing cools back to equilibrium.
- **To the left of $K$ (mixed/boundary branch, thermal runaway)**: If oil temperature rises, $Z$ drops and $ZN/p$ shifts further left up the steep wall. Friction spikes, generating even more heat, which thins the oil further until the film breaks down and the bearing seizes.

To keep a bearing safely on the stable right-hand branch during load surges or warm-up transients, Khurmi specifies two design margins:

$$\frac{ZN}{p} \ge 3K \quad \text{(steady loads)} \qquad \text{and} \qquad \frac{ZN}{p} \ge 15K \quad \text{(fluctuating or shock loads)}$$

![[lub-07-stribeck-curve-regimes.webp|480]]
*Figure 7: Stribeck curve relating coefficient of friction $\mu$ to bearing characteristic number $ZN/p$, showing the unstable boundary branch ($\Lambda < 1$), transition zone ($1 \le \Lambda < 3$), bearing modulus $K$, and safe hydrodynamic design margins ($3K$ steady, $15K$ shock).*

> [!example] Worked Example 6: Stribeck regime check, McKee friction, Petroff friction, and Sommerfeld number
> A journal bearing has diameter $d = 75\ \text{mm}$, length $l = 100\ \text{mm}$, diametral clearance $c = 0.12\ \text{mm}$, radial load $W = 12\ \text{kN}$, and shaft speed $N = 900\ \text{rpm}$. It runs on **SAE 30** oil at $60^\circ\text{C}$ ($Z = 0.034\ \text{kg/m}\cdot\text{s}$ from Table 1) with a bearing modulus $K = 1.4$ (in Khurmi's $\text{kg/m}\cdot\text{s}$, $\text{rpm}$, $\text{N/mm}^2$ units). Check whether the bearing satisfies Khurmi's steady and shock load margins, then calculate the McKee friction coefficient $\mu$, the Petroff friction coefficient $f$, and the Sommerfeld number $S$.
>
> **Step 1. Compute projected bearing pressure $p$ and check $l/d$.**
> $$\frac{l}{d} = \frac{100}{75} = 1.333 \quad (\text{within } 0.75 \le l/d \le 2.8 \implies k = 0.002)$$
> $$p = \frac{W}{d\,l} = \frac{12\,000\ \text{N}}{(75\ \text{mm})(100\ \text{mm})} = 1.60\ \text{N/mm}^2 = 1.60\ \text{MPa}$$
>
> **Step 2. Compute $ZN/p$ and compare with $3K$ and $15K$.**
> $$\frac{ZN}{p} = \frac{(0.034\ \text{kg/m}\cdot\text{s})(900\ \text{rpm})}{1.60\ \text{N/mm}^2} = 19.125$$
> $$\frac{ZN/p}{K} = \frac{19.125}{1.4} = 13.66$$
> Steady-load minimum: $3K = 4.2$ (**passes**, since $19.125 \ge 4.2$).
> Shock-load minimum: $15K = 21.0$ (**fails**, since $19.125 < 21.0$; shock service would require a heavier oil such as SAE 40, higher speed, or larger projected area).
>
> **Step 3. Compute McKee friction coefficient $\mu$.**
> $$\mu = \frac{33}{10^8}\left(\frac{ZN}{p}\right)\left(\frac{d}{c}\right) + k = \frac{33}{10^8}(19.125)\left(\frac{75}{0.12}\right) + 0.002 = 0.00394 + 0.002 = 0.00594$$
>
> **Step 4. Compute Petroff friction coefficient $f$ and Sommerfeld number $S$ (in consistent SI units).**
> $$n_s = \frac{900}{60} = 15.0\ \text{rev/s}, \qquad \frac{r}{c_r} = \frac{d}{c} = \frac{75}{0.12} = 625, \qquad p = 1.60 \times 10^6\ \text{Pa}$$
> $$f = 2\pi^2 \left(\frac{0.034 \times 15.0}{1.60 \times 10^6}\right)(625) = 0.00393$$
> $$S = (625)^2 \left(\frac{0.034 \times 15.0}{1.60 \times 10^6}\right) = 0.1245$$
> Notice that Petroff's $f = 0.00393$ matches the viscous term of McKee's equation ($0.00394$); McKee simply adds the $k = 0.002$ end-leakage constant.
>
> > [!success] Answer
> > $ZN/p = 19.13 = 13.66K$ (**passes** steady limit $3K = 4.2$, **fails** shock limit $15K = 21.0$); McKee $\mu = 0.00594$; Petroff $f = 0.00393$; Sommerfeld $S = 0.1245$.

> [!example] Worked Example 7: Specific film thickness $\Lambda$ and required $h_{\min}$ for full-film separation
> A ground steel journal ($R_{q1} = 0.40\ \mu\text{m}$) operates in a bored bronze bushing ($R_{q2} = 0.80\ \mu\text{m}$) with a calculated minimum oil film thickness of $h_{\min} = 1.60\ \mu\text{m}$. Identify the active lubrication regime and find the minimum film thickness needed to reach guaranteed full-film separation ($\Lambda \ge 3.0$).
>
> **Step 1. Compute the composite RMS surface roughness $R_q$.**
> $$R_q = \sqrt{R_{q1}^2 + R_{q2}^2} = \sqrt{(0.40)^2 + (0.80)^2} = \sqrt{0.16 + 0.64} = \sqrt{0.80} = 0.8944\ \mu\text{m}$$
>
> **Step 2. Compute $\Lambda$ and classify the regime.**
> $$\Lambda = \frac{h_{\min}}{R_q} = \frac{1.60\ \mu\text{m}}{0.8944\ \mu\text{m}} = 1.79$$
> Because $1 \le 1.79 < 3$, the bearing operates in the **mixed lubrication** regime (partial asperity contact).
>
> **Step 3. Find the required $h_{\min}$ for full-film operation ($\Lambda = 3.0$).**
> $$h_{\min,\text{req}} = 3.0 \times R_q = 3.0 \times 0.8944\ \mu\text{m} = 2.68\ \mu\text{m}$$
>
> > [!success] Answer
> > $\Lambda = 1.79$ (**mixed lubrication**); full-film separation requires $h_{\min} \ge 2.68\ \mu\text{m}$ (or a finer surface finish on the bronze bushing).

---

## 8. Self-checks

> [!question]- 1. Why does raising oil temperature decrease liquid viscosity while raising gas viscosity?
> Think about what produces shear resistance in each phase.

> [!success]- Answer
> In a liquid, viscosity comes primarily from intermolecular cohesive forces; heating gives molecules kinetic energy to overcome those forces, so viscosity drops sharply. In a gas, molecules are far apart and viscosity comes from momentum exchange during random collisions; heating speeds up molecular motion and increases momentum transfer, so viscosity rises.

> [!question]- 2. Two oils are both labeled ISO VG 68. Oil A has $\text{VI} = 95$ and Oil B has $\text{VI} = 145$. Which oil is thicker at $40^\circ\text{C}$, and which oil is thicker at $100^\circ\text{C}$?
> Separate the meaning of ISO VG from the meaning of VI.

> [!success]- Answer
> At $40^\circ\text{C}$, both oils have essentially the same kinematic viscosity (within $61.2\text{--}74.8\ \text{cSt}$) because ISO VG is defined at $40^\circ\text{C}$. At $100^\circ\text{C}$, **Oil B ($\text{VI} = 145$)** is thicker because a higher VI means less thinning as temperature rises.

> [!question]- 3. Why can an SAE 90 gear oil and an SAE 40 crankcase oil have nearly identical viscosity even though one number is more than twice the other?
> Recall how SAE J300 and SAE J306 assign grade numbers.

> [!success]- Answer
> SAE J300 (engine oils) and SAE J306 (gear oils) use intentionally offset numerical scales so maintenance crews do not confuse engine oil with EP gear oil. Both SAE 90 gear oil and SAE 40–50 crankcase oil occupy roughly the same kinematic viscosity band (around ISO VG 150–220 at $40^\circ\text{C}$).

> [!question]- 4. A gear drive uses a bronze worm wheel meshing with a hardened steel worm. Why is an active-sulfur automotive hypoid EP oil risky here?
> Check how active-sulfur EP additives react with yellow metals.

> [!success]- Answer
> Active sulfur EP additives react chemically with copper-bearing ("yellow") alloys like bronze and brass at elevated temperatures and corrode the bronze worm wheel. Worm gears typically use compounded mineral oils (fatty-acid friction modifiers) or synthetic PAG/inactive-EP gear oils.

> [!question]- 5. A maintenance technician packs a high-speed ball bearing housing $100\%$ full of NLGI 2 lithium grease "for extra protection," and the bearing overheats within an hour. What happened?
> Recall how grease behaves mechanically inside a rolling-element cavity.

> [!success]- Answer
> With no free expansion space, the balls and cage continuously plow through excess grease and generate severe **churning heat**. The temperature spike accelerates oil oxidation and can blow out the bearing seals. Rolling-bearing housings should be filled only $30\text{--}50\%$ full at moderate speeds.

> [!question]- 6. Why does graphite fail as a solid lubricant in a space vacuum while $\text{MoS}_2$ still works?
> Compare the shear mechanism of both lamellar solids.

> [!success]- Answer
> Graphite requires adsorbed water vapor or condensable gases between its carbon sheets to lower interlaminar shear strength; in dry vacuum it loses that absorbed film and becomes abrasive. $\text{MoS}_2$ relies on weak intrinsic van der Waals bonds between sulfur layers, so it shears cleanly even in vacuum.

> [!question]- 7. A journal bearing operates right at its bearing modulus $ZN/p = K$, where friction is lowest. Why will a small increase in ambient temperature cause seizure?
> Trace the feedback loop on the left side of the Stribeck curve.

> [!success]- Answer
> A slight temperature rise lowers viscosity $Z$, which decreases $ZN/p$ to a value less than $K$. To the left of $K$, the Stribeck curve rises steeply into mixed and boundary contact, so friction spikes, generating even more heat, which thins the oil further in a runaway positive-feedback loop until metal-to-metal seizure occurs.

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Check the symbol convention first**: If the problem gives $Z$ in $\text{kg/m}\cdot\text{s}$ and $p$ in $\text{N/mm}^2$ with $k = 0.002$, you are in **Khurmi / McKee** units. If it gives $\mu$ in $\text{reyns}$ ($\text{lbf}\cdot\text{s/in}^2$) or $\text{Pa}\cdot\text{s}$ with $n_s$ in $\text{rev/s}$, you are in **Petroff / Sommerfeld** consistent units.
2. **Convert SSU in two lines**: First correct $SG$ to the operating temperature ($SG_t = SG_{15.5} - 0.000\,657\,(t - 15.5)$), then apply $\nu = 0.22\,S - 180/S$ ($\text{cSt}$) and $Z_{\text{cP}} = SG_t\,\nu$. Divide $\text{cP}$ by $1000$ for $\text{Pa}\cdot\text{s}$ ($\text{kg/m}\cdot\text{s}$) or by $6.9 \times 10^6$ for $\text{reyns}$.
3. **ISO VG / SAE grade triage**: ISO VG is always **kinematic viscosity ($\text{cSt}$) at $40^\circ\text{C}$** with $\pm 10\%$ tolerance. Always divide dynamic viscosity ($\text{cP}$) by $SG_{40}$ before matching an ISO VG number.
4. **Regime and thermal life triage**:
   - Given $R_{q1}$, $R_{q2}$, $h_{\min}$: compute $\Lambda = h_{\min}/\sqrt{R_{q1}^2 + R_{q2}^2}$ ($<1$ boundary, $1\text{--}3$ mixed, $\ge 3$ full-film).
   - Given $K$: check $ZN/p \ge 3K$ (steady) and $\ge 15K$ (shock/fluctuating).
   - Given sump temperature rise above $60\text{--}65^\circ\text{C}$: halve oil life for every $+10^\circ\text{C}$.

---

## Appendix A. Formula sheet

| Relation | Formula | Units and notes |
| :--- | :--- | :--- |
| Newton's law of viscosity | $\tau = \mu \dfrac{V}{h}$, $F = \tau A$, $P = F V$ | $\mu$ in $\text{Pa}\cdot\text{s}$, $V$ in $\text{m/s}$, $h$ in $\text{m}$ |
| Kinematic viscosity | $\nu = \dfrac{\mu}{\rho}$; $Z_{\text{cP}} = SG \times \nu_{\text{cSt}}$ | $1\ \text{cSt} = 10^{-6}\ \text{m}^2/\text{s}$; $1\ \text{cP} = 10^{-3}\ \text{Pa}\cdot\text{s}$ |
| Reyn conversion | $1\ \text{reyn} = 6894.76\ \text{Pa}\cdot\text{s} \approx 6.9 \times 10^6\ \text{cP}$ | $1\ \mu\text{reyn} \approx 6.9\ \text{cP}$ |
| SSU conversion ($S > 100\ \text{s}$) | $\nu_{\text{cSt}} = 0.22\,S - \dfrac{180}{S}$; $Z_{\text{kg/m}\cdot\text{s}} = SG_t\left(0.000\,22\,S - \dfrac{0.18}{S}\right)$ | Use $SG_t$ at test temperature |
| Oil $SG$ temperature correction | $SG_t = SG_{60^\circ\text{F}} - 0.000\,35\,(t_{^\circ\text{F}} - 60)$ | Or $SG_{15.5^\circ\text{C}} - 0.000\,657\,(t_{^\circ\text{C}} - 15.5)$ |
| Viscosity Index (ASTM D2270, $\text{VI} \le 100$) | $\text{VI} = \dfrac{L - U}{L - H} \times 100$ | $U, L, H$ in $\text{cSt}$ at $40^\circ\text{C}$ |
| Arrhenius $10^\circ\text{C}$ oxidation rule | $L(T) = L_0 \cdot 2^{-(T - T_0)/10}$ | Valid above $\sim 60\text{--}65^\circ\text{C}$ |
| Specific film thickness | $\Lambda = \dfrac{h_{\min}}{\sqrt{R_{q1}^2 + R_{q2}^2}}$ | $<1$ boundary, $1\text{--}3$ mixed, $\ge 3$ full-film |
| Petroff's equation | $T_f = \dfrac{4\pi^2 \mu r^3 L n_s}{c_r}$; $f = 2\pi^2\left(\dfrac{\mu n_s}{p}\right)\left(\dfrac{r}{c_r}\right)$ | Consistent SI or IPS; $n_s = N/60$ ($\text{rev/s}$) |
| Sommerfeld number | $S = \left(\dfrac{r}{c_r}\right)^2 \dfrac{\mu n_s}{p}$ | Dimensionless |
| McKee's equation (Khurmi) | $\mu = \dfrac{33}{10^8}\left(\dfrac{ZN}{p}\right)\left(\dfrac{d}{c}\right) + k$ | $Z$ ($\text{kg/m}\cdot\text{s}$), $N$ ($\text{rpm}$), $p$ ($\text{N/mm}^2$), $k=0.002$ |
| Bearing modulus design limits | $\dfrac{ZN}{p} \ge 3K$ (steady); $\dfrac{ZN}{p} \ge 15K$ (shock) | $K$ = $ZN/p$ at minimum friction |

---

## Appendix B. Board traps

1. **Reading VI as viscosity**: High VI measures a flatter viscosity-temperature slope rather than a thicker oil.
2. **Matching dynamic viscosity directly to ISO VG**: ISO VG is **kinematic** viscosity ($\text{cSt}$) at $40^\circ\text{C}$. Divide $\text{cP}$ by $SG_{40}$ first.
3. **Using $SG_{15.5}$ at hot operating temperatures**: Always apply the temperature correction when an SSU problem gives $SG$ at $60^\circ\text{F}$ or $15.5^\circ\text{C}$.
4. **Mixing Khurmi's $Z/\mu$ with Faires/Llovido's $\mu/f$**: Verify whether $\mu$ is friction or viscosity, and whether $c$ is diametral clearance ($d/c$) or radial clearance ($r/c_r$). Both ratios are numerically equal ($d/c_d = r/c_r$), but $c_r = c_d/2$ in Petroff's torque formula.
5. **Assuming SAE 90 gear oil is twice as thick as SAE 40 engine oil**: The two scales are offset; SAE 90 gear oil sits in the SAE 40–50 crankcase viscosity band.
6. **Shuffling additive pairs**: Detergents (metallic, acid-neutralizing) versus dispersants (ashless, soot-suspending); rust inhibitors (ferrous steel) versus anti-corrosion inhibitors (non-ferrous bronze/babbitt); AW (ZDDP, moderate boundary) versus EP (S–P, extreme shock/gear scuffing).
7. **Khurmi Ch. 27 calcium vs. sodium grease split**: Modern practice treats calcium soap as water-resistant and sodium soap as water-soluble; Khurmi p. 1018 states the reverse in its short bearing-grease list.
8. **Operating at minimum friction $K$**: Minimum friction sits at the cliff edge of thermal instability; always design at $ZN/p \ge 3K$ (steady) or $\ge 15K$ (fluctuating/shock).
9. **Over-packing rolling bearings with grease**: Excess grease causes churning heat and seal failure instead of improving cooling.

---

## Appendix C. Source index

### Textbooks and board reviewers
- Khurmi, R. S., and Gupta, J. K., *A Textbook of Machine Design* (Ch. 26: Sliding Contact Bearings, pp. 971–977, Table 26.2; Ch. 27: Rolling Contact Bearings, p. 1018).
- Faires, V. M., *Design of Machine Elements* (Journal Bearings & Lubrication, Petroff and Sommerfeld formulations).
- AERC Machine Design Review Notes (Day 34, Bearings and Lubrication).
- Llovido, *ME Board Review Notes*, Section R (pp. 76–77: viscosity conversions, SSU, and $SG$ temperature correction).
- ASTM D2270 (Viscosity Index), ISO 3448 (ISO VG), SAE J300 / J306, ASTM D217 / NLGI consistency classification.

### Linked packs in the Topic Web
- Prerequisites: [[Fluid Properties and Fundamentals]], [[Introduction to Machine Design]].
- Downstream applications: [[Sliding Contact Bearings]], [[Rolling Contact Bearings]].

### Figure index
| Figure | Filename | Concept illustrated |
| :--- | :--- | :--- |
| Figure 1 | `lub-01-asperity-film-separation.webp` | Asperity contact across boundary, mixed, and full-film regimes |
| Figure 2 | `lub-02-viscosity-temperature-sae.webp` | Dynamic viscosity vs. temperature for monograde SAE 10–40 oils (Khurmi Table 26.2) |
| Figure 3 | `lub-03-iso-sae-grade-comparison.webp` | Kinematic viscosity equivalence across ISO VG, SAE J300, and SAE J306 |
| Figure 4 | `lub-04-thermal-points-oxidation.webp` | Operating thermal window and Arrhenius $10^\circ\text{C}$ oxidation life curve |
| Figure 5 | `lub-05-additive-mechanisms.webp` | Spatial zones of lubricant additive action (interface, bulk, metal surface) |
| Figure 6 | `lub-06-nlgi-grease-consistency.webp` | NLGI grease consistency grades (000–6) vs. ASTM D217 worked penetration |
| Figure 7 | `lub-07-stribeck-curve-regimes.webp` | Quantitative Stribeck curve with $K$, $3K$, $15K$, and $\Lambda$ regimes |

[^1]: Khurmi Ch. 26 writes dynamic viscosity as $Z$ ($\text{kg/m}\cdot\text{s}$) and friction coefficient as $\mu$; Faires, AERC Day 34, and Llovido Sec. R write dynamic viscosity as $\mu$ ($\text{reyns}$ or $\text{Pa}\cdot\text{s}$) and friction coefficient as $f$. Both conventions are preserved where their respective equations appear.
[^2]: Modern tribology handbooks (NLGI, STLE, Shigley) classify calcium (lime) soap grease as water-resistant with a low dropping point ($\sim 80\text{--}100^\circ\text{C}$) and sodium (soda) soap grease as water-soluble/emulsifying with a higher dropping point ($\sim 150\text{--}175^\circ\text{C}$). Khurmi Ch. 27 (p. 1018) reverses this pairing in its brief rolling-bearing note.
