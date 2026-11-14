# Thermodynamics 1

Thermodynamics is the science of energy — how it is stored, how it moves as heat and work, and what the universe permits and forbids in its transformations. The course builds the fundamental concepts of systems, properties, and state; the zeroth and first laws; work and heat interactions; the properties of pure substances and ideal gases; first-law analysis of closed and open systems; and the second law with entropy and the Carnot principle. It carries three lecture units, with Physics for Engineers 1 and Calculus 2 as prerequisites, and everything downstream — power plants, engines, refrigeration, heat transfer — stands on it.

The subject was forged in the nineteenth century by people trying to make steam engines pay. Sadi Carnot asked in 1824 how much work a heat engine could possibly extract; Joule measured the mechanical equivalent of heat with paddle wheels; Clausius and Kelvin distilled the results into two laws and coined *entropy* for the quantity the second one conserves or grows. The laws have never needed revision: Einstein called classical thermodynamics the one physical theory he was convinced would never be overthrown.

For the mechanical engineer, thermodynamics is the trade itself. The Mechanical Engineer Licensure Examination draws on it in two subjects at once — directly in Mathematics, Engineering Economics and Basic Engineering Services (35%), and applied throughout Industrial and Power Plant Engineering (35%), where steam cycles, engines, and boilers are thermodynamics wearing hardware. No other course feeds more board questions. The exam style favors property lookups, gas-law computations, energy balances with clean numbers, and Carnot-limit checks — problems that reward command of definitions and a disciplined units habit above all.

## Thermodynamic fundamentals and properties

> [!summary]
> A **system** is whatever is chosen for analysis; its condition is fixed by **properties**; a change of state is a **process**. Precision with these definitions — and with absolute-versus-gauge units — decides more exam questions than any equation.

### Systems, states and processes

A **system** is the region chosen for study; everything else is the **surroundings**, separated by a **boundary**. Three kinds cover all of practice:

- **closed system** (control mass) — no mass crosses the boundary; energy may. A sealed piston-cylinder.
- **open system** (control volume) — both mass and energy cross. A turbine, pump, or boiler.
- **isolated system** — nothing crosses. The idealized thermos.

A **property** is any characteristic measurable without history — pressure, temperature, volume, energy. **Intensive** properties (pressure, temperature, density) do not scale with mass; **extensive** ones (volume, energy) do. Dividing an extensive property by mass yields a **specific** property, written lowercase: $v$, $u$, $h$.

The **state** is the complete set of property values; for a simple compressible substance, **two independent intensive properties fix the state** (the state postulate) — the reason steam tables need only two entries to answer everything. A **process** is a path between states; a **cycle** returns to its start, which forces every property change over the cycle to zero.

> [!info] Equilibrium
> Classical thermodynamics describes systems in **equilibrium** — no unbalanced potentials. Processes are modeled as *quasi-static*: slow enough that the system passes through a chain of equilibrium states. Real machines are faster than that, but their end states obey the analysis anyway, which is why the idealization earns its keep.

### Pressure, temperature and the property scales

**Pressure** is normal force per unit area. The pascal is small, so working units are the kPa, MPa, and bar ($1\ \text{bar} = 100\ \text{kPa}$). Standard atmospheric pressure:

$$p_{atm} = 101.325\ \text{kPa} = 1.013\ \text{bar} = 14.7\ \text{psi} = 760\ \text{mm Hg}$$

Gauges read pressure *relative to the atmosphere*; equations of state demand *absolute* pressure:

$$p_{abs} = p_{gauge} + p_{atm} \qquad\qquad p_{abs} = p_{atm} - p_{vacuum}$$

**Temperature** rests on the **zeroth law**: two bodies each in thermal equilibrium with a third are in equilibrium with each other — which is what makes a thermometer meaningful. Property relations demand the absolute scales:

$$T\,[\text{K}] = T\,[^\circ\text{C}] + 273.15 \qquad\qquad T\,[^\circ\text{R}] = T\,[^\circ\text{F}] + 460$$

A Celsius *difference* equals a Kelvin difference — conversion matters only for absolute values, which is exactly where the exam sets its traps.

> [!example] Gauge to absolute
> A tire gauge reads 220 kPa at a location where the barometer stands at 101.325 kPa. What absolute pressure does the gas-law analysis need?
> $$p_{abs} = 220 + 101.325 = 321.3\ \text{kPa}$$
> Feeding the gauge reading into $pV = mRT$ understates the mass by a third — the most common single error in gas problems.

> [!warning] kPaa vs kPag
> Board questions write "kPaa" (absolute) and "kPag" (gauge) and expect the distinction respected silently. When a pressure arrives unlabeled, treat gauge as the default for instrument readings and absolute for anything entering an equation of state.

### Specific volume, density and specific weight

Three ways of stating how much space matter occupies:

- **density**: $\rho = \dfrac{m}{V}$ (kg/m³)
- **specific volume**: $v = \dfrac{V}{m} = \dfrac{1}{\rho}$ (m³/kg)
- **specific weight**: $\gamma = \rho g$ (N/m³) — weight, not mass, per volume
- **specific gravity**: $SG = \dfrac{\rho}{\rho_{water}}$, with $\rho_{water} = 1000\ \text{kg/m}^3$

Water's round numbers ($\rho = 1000$, $\gamma = 9.81\ \text{kN/m}^3$) anchor most manometer and buoyancy computations.

### Internal energy, enthalpy and specific heats

**Internal energy** $U$ is the energy stored in molecular motion and configuration. **Enthalpy** packages internal energy with flow work:

$$h = u + pv$$

The combination appears whenever fluid crosses a boundary, which is why open-system tables list $h$ and closed-system analysis leans on $u$.

**Specific heats** measure energy needed per degree of temperature change:

- at constant volume: $c_v = \left(\dfrac{\partial u}{\partial T}\right)_v$
- at constant pressure: $c_p = \left(\dfrac{\partial h}{\partial T}\right)_p$
- their ratio: $k = \dfrac{c_p}{c_v}$, and their difference for ideal gases: $c_p - c_v = R$

For air: $c_p \approx 1.005$, $c_v \approx 0.718\ \text{kJ/kg}\cdot \text{K}$, $k = 1.4$ — three numbers used so often they are worth committing to memory.

## Pure substances and steam properties

> [!summary]
> A pure substance changes phase at a saturation temperature fixed by its pressure. Between liquid and vapor, temperature and pressure lock together, and **quality** locates the state inside the dome. The steam table is the instrument; two properties are the price of admission.

### Phases and the saturation dome

Heat water in a piston-cylinder at constant pressure and it passes through five stations: **compressed (subcooled) liquid**, **saturated liquid** (about to boil), the **two-phase mixture** (boiling), **saturated vapor** (just done boiling), and **superheated vapor**. Plotted for all pressures on $T$-$v$ axes, the saturated-liquid and saturated-vapor points trace the **vapor dome**, meeting at the **critical point** (for water: 22.06 MPa, 374°C), beyond which liquid and vapor are indistinguishable. At the other extreme sits the **triple point**, the single condition where solid, liquid, and vapor coexist — for water, 0.01°C at 0.6117 kPa, precise enough that it anchors the kelvin scale's definition.

Inside the dome, **saturation temperature and saturation pressure are one-to-one**: water at 101.325 kPa boils at 100°C, at 1 MPa it boils at 179.9°C, and in a condenser at 10 kPa it condenses at 45.8°C. Every boiler and condenser rating is an application of this single fact.

### Quality and the two-phase mixture

Inside the dome, temperature and pressure are no longer independent, so a second coordinate is needed: the **quality** $x$, the vapor mass fraction of the mixture:

$$x = \frac{m_{vapor}}{m_{total}}$$

Every specific property of the mixture interpolates between the saturated-liquid value (subscript $f$) and the saturated-vapor value (subscript $g$), with $fg$ denoting their difference:

$$v = v_f + x\,v_{fg} \qquad h = h_f + x\,h_{fg} \qquad s = s_f + x\,s_{fg}$$

and, solved for quality when the property is known:

$$x = \frac{v - v_f}{v_{fg}}$$

$h_{fg}$ is the **latent heat of vaporization** — 2257 kJ/kg for water at atmospheric pressure, the number that makes steam such an effective energy carrier.

> [!example] Enthalpy of wet steam
> Steam at 1 MPa has quality 0.85. With table values $h_f = 762.8$ and $h_{fg} = 2015.3\ \text{kJ/kg}$:
> $$h = h_f + x\,h_{fg} = 762.8 + 0.85 \times 2015.3 = 2475.8\ \text{kJ/kg}$$
> The same template answers for $v$, $u$, or $s$ — one formula, four properties.

### Using steam tables

The tables come in three blocks, and choosing the right block is the skill:

1. **Saturation tables** (by temperature or by pressure) — list $v_f, v_g, h_f, h_{fg}, h_g, s_f, s_g$ along the dome.
2. **Superheated vapor tables** — beyond the dome, $T$ and $p$ are independent again; entries are grids of $v, u, h, s$.
3. **Compressed liquid tables** — sparse; when absent, use the saturated-liquid values at the *given temperature* (properties of liquids barely feel pressure).

To locate a state: compare the given temperature against $T_{sat}$ at the given pressure (or a given property against $v_f, v_g$). Below $T_{sat}$ — compressed liquid. At $T_{sat}$ with a property between $f$ and $g$ — two-phase, find $x$. Above $T_{sat}$ — superheated.

> [!tip] Linear interpolation is expected
> Table grids rarely land on the asked value. Interpolate linearly and move on:
> $$y = y_1 + \frac{x - x_1}{x_2 - x_1}\,(y_2 - y_1)$$
> Board answer choices are spaced widely enough that linear interpolation is always accurate enough.

### Superheated and compressed states

Superheated steam behaves increasingly like an ideal gas as it moves away from the dome — but near saturation the tables are the only honest source; the ideal-gas law misstates steam properties by several percent exactly where power-plant analysis lives. Compressed liquid is the mirror case: nearly incompressible, its properties track temperature and ignore pressure, hence the saturated-liquid approximation $v \approx v_f(T)$, $h \approx h_f(T)$.

## Ideal gases and processes

> [!summary]
> Far from condensation, gases obey $pV = mRT$ with $R$ set by molecular mass. Processes follow $pV^n = \text{const}$, and each exponent $n$ carries its own work and heat formulas — the workhorse mathematics of compressors and engines.

### The ideal gas equation of state

$$pV = mRT \qquad\text{or per mole}\qquad pV = n\bar{R}T$$

with $p$ absolute, $T$ absolute, and $R$ the *specific* gas constant. The model is excellent for air, nitrogen, oxygen, hydrogen, and combustion gases at ordinary conditions; it fails near the vapor dome — use tables for steam and refrigerants. Two corollaries the exam asks directly: at fixed state, density $\rho = \dfrac{p}{RT}$; and between two states of a fixed mass,

$$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$$

which contains Boyle's law ($T$ constant) and Charles's law ($p$ constant) as special cases.

### Gas constants and molecular mass

The **universal** gas constant is the same for every gas:

$$\bar{R} = 8.314\ \text{kJ/kmol}\cdot \text{K}$$

The **specific** gas constant belongs to one gas, through its molecular mass $M$:

$$R = \frac{\bar{R}}{M}$$

For air, $M = 28.97$ gives $R = 0.287\ \text{kJ/kg}\cdot \text{K}$ — the most used number in the subject.

> [!example] Mass of air in a room
> A 5 m × 4 m × 3 m room holds air at 100 kPa and 25°C. Find the mass.
>
> $V = 60\ \text{m}^3$, $T = 298\ \text{K}$:
> $$m = \frac{pV}{RT} = \frac{100 \times 60}{0.287 \times 298} = 70.2\ \text{kg}$$
> Two silent conversions carried the problem: pressure already absolute, temperature to kelvin. Both are where the wrong answer choices come from.

> [!warning] Which R is which
> If a computation with $R = 8.314$ produces a mass a thousand times too small, the universal constant was used where the specific one belonged. Divide by $M$ first — or work per kmol throughout and convert at the end.

### Polytropic processes

A **polytropic process** follows

$$pV^n = \text{constant}$$

and the single exponent $n$ encodes the process family:

- $n = 0$ — constant pressure (isobaric)
- $n = 1$ — constant temperature (isothermal, ideal gas)
- $n = k$ — reversible adiabatic (**isentropic**)
- $n = \infty$ — constant volume (isochoric)

For an isentropic path the state ratios follow from combining $pV^k$ with the gas law:

$$\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{k-1}{k}} = \left(\frac{V_1}{V_2}\right)^{k-1}$$

> [!warning] n and k are different animals
> $k = c_p/c_v$ is a **property** of the gas (1.4 for air); $n$ is a **choice of path**. They coincide only in the isentropic case. Reading a compression with $n = 1.3$ as isentropic — or applying $k$ formulas to a cooled compression — mixes the two and misses the answer.

### Isothermal, isobaric, isochoric and isentropic paths

Boundary work is the area under the process curve on $p$-$V$ axes, $W = \int p\,dV$, and each path integrates to its own formula:

- **isobaric**: $W = p(V_2 - V_1)$, and $Q = m\,c_p\,\Delta T$
- **isochoric**: $W = 0$, so $Q = m\,c_v\,\Delta T$
- **isothermal**: $W = p_1 V_1 \ln\dfrac{V_2}{V_1} = mRT\ln\dfrac{V_2}{V_1}$, with $Q = W$ (no change in $u$)
- **isentropic**: $Q = 0$, $W = \dfrac{p_1V_1 - p_2V_2}{k - 1} = m\,c_v(T_1 - T_2)$
- **general polytropic** ($n \neq 1$): $W = \dfrac{p_1V_1 - p_2V_2}{n - 1}$

Compression problems dominate: real compressors run between the isothermal ideal (least work, perfect cooling) and the isentropic worst case (no cooling), which is the physical reason multistage machines intercool between stages.

## The first law and energy analysis

> [!summary]
> Energy is conserved: what enters a system as heat and mass either leaves as work and mass or is stored. One bookkeeping identity — written once for closed systems and once for steady flow — settles every energy question in the course.

### Closed systems

For a control mass, the first law reads

$$Q - W = \Delta U = m\,c_v\,\Delta T \ \ (\text{ideal gas})$$

with the classical sign convention: **heat in positive, work out positive**. A cycle returns to its start, so $\Delta U = 0$ and $Q_{net} = W_{net}$ — the statement that a cycle's net work equals its net heat, the accounting basis of every engine.

### Open systems and steady flow

When mass flows steadily through a device, energy rides in with it — internal, flow ($pv$, bundled into $h$), kinetic, and potential. The **steady-flow energy equation** per unit mass:

$$q - w = \Delta h + \frac{\Delta V^2}{2} + g\,\Delta z$$

Most devices keep only one or two terms:

- **turbine / compressor**: $w = -\Delta h$ (kinetic and potential negligible)
- **nozzle / diffuser**: $\dfrac{\Delta V^2}{2} = -\Delta h$ (no work, no heat)
- **throttling valve**: $\Delta h = 0$ — enthalpy is conserved, the basis of refrigerant expansion
- **heat exchanger / boiler / condenser**: $q = \Delta h$ (no work)

> [!example] Steam turbine power
> Steam enters a turbine at $h_1 = 3230\ \text{kJ/kg}$ and leaves at $h_2 = 2430\ \text{kJ/kg}$, flowing at 5 kg/s. Neglecting kinetic and potential terms, the power is
> $$\dot{W} = \dot{m}(h_1 - h_2) = 5 \times (3230 - 2430) = 4000\ \text{kW} = 4\ \text{MW}$$
> Enthalpy differences and a mass flow — the entire analysis of steady machines in one line.

### Boundary work and flow work

Two kinds of work must not be conflated. **Boundary work** $\int p\,dV$ is done by a *closed* system's moving boundary — the piston stroke. **Flow work** $pv$ is the work needed to push mass across a control surface, and it is already inside $h = u + pv$. Using enthalpy in the steady-flow equation *and* adding flow work separately double-counts it; using $u$ where flow crosses the boundary forgets it. The rule: closed systems think in $u$ and $\int p\,dV$; open systems think in $h$.

## The second law, entropy and availability

> [!summary]
> The first law counts energy; the second law grades it. Heat flows downhill, no engine converts heat to work completely, and the Carnot limit — set by temperatures alone — caps every efficiency. Entropy is the ledger that enforces it.

### Heat engines, refrigerators and the Carnot limit

A **heat engine** draws $Q_H$ from a hot reservoir, converts part to net work, and rejects $Q_L$ to a cold one:

$$\eta_{th} = \frac{W_{net}}{Q_H} = 1 - \frac{Q_L}{Q_H}$$

A **refrigerator** or **heat pump** runs the arrow backward at the price of work input:

$$COP_{ref} = \frac{Q_L}{W_{in}} \qquad COP_{hp} = \frac{Q_H}{W_{in}} = COP_{ref} + 1$$

Carnot's theorem caps them all: no engine between reservoirs at $T_H$ and $T_L$ (absolute!) can beat the reversible one, whose ratios follow temperature alone:

$$\eta_{Carnot} = 1 - \frac{T_L}{T_H} \qquad COP_{ref,Carnot} = \frac{T_L}{T_H - T_L}$$

> [!example] Checking a claimed efficiency
> An inventor claims an engine producing 45% efficiency between 500 K and 300 K. The Carnot limit is
> $$\eta = 1 - \frac{300}{500} = 0.40 = 40\%$$
> The claim exceeds the limit — it is impossible, whatever the mechanism. Temperatures in celsius would have given $1 - 27/227 = 88\%$ and hidden the fraud; the absolute scale is not optional.

### Entropy and irreversibility

**Entropy** measures energy's unavailability for work, defined through reversible heat transfer, $dS = \dfrac{\delta Q_{rev}}{T}$. The **increase-of-entropy principle** is the second law in ledger form: for any real process the entropy of system plus surroundings grows; equality holds only in the reversible limit. Friction, mixing, throttling, and heat transfer across a finite temperature difference all generate entropy — they are the signatures of **irreversibility**.

Working formulas for an ideal gas between two states:

$$\Delta s = c_p \ln\frac{T_2}{T_1} - R\ln\frac{p_2}{p_1} = c_v \ln\frac{T_2}{T_1} + R\ln\frac{V_2}{V_1}$$

and for a solid or liquid, $\Delta s = m\,c\ln\dfrac{T_2}{T_1}$. An **isentropic** process holds $s$ constant — the idealized turbine and compressor path, and the benchmark against which real machines are graded by their isentropic efficiencies.

### Availability (exergy)

Not all energy is equally useful: a kilojoule at 1000 K can drive an engine hard; a kilojoule at ambient temperature can drive nothing. **Availability (exergy)** is the maximum work extractable from a system as it comes to equilibrium with its surroundings at $T_0$. Heat $Q$ drawn at temperature $T$ carries availability $Q\left(1 - \frac{T_0}{T}\right)$ — its Carnot fraction. Every irreversibility destroys availability in proportion to the entropy it generates, $W_{lost} = T_0\,S_{gen}$ — the Gouy-Stodola relation, and the accountant's version of why friction and unrestrained expansion cost money, not just elegance.

## Further study

Books, in the order a reviewer would reach for them:

- **Cengel and Boles, *Thermodynamics: An Engineering Approach*** — the standard text; its property tables and worked examples set the format board questions imitate.
- **Sta. Maria, *Thermodynamics*** (and the companion reviewer) — the Philippine staple, phrased the way local examiners phrase.
- **Faires and Simmang, *Thermodynamics*** — the classical treatment behind many older board items.
- **Capote and Mandawe, *Power Plant Engineering* reviewers** — where this course's material reappears in exam dress.

Video, for topics that resist reading:

- **The Efficient Engineer** — tight visual explanations of the first law, entropy, and the property diagrams.
- **Michel van Biezen** — exhaustive worked-problem playlists on gas processes, steam properties, and cycles.
- **MIT OpenCourseWare (Thermodynamics)** — full lecture treatments when a concept needs rebuilding.
- **Sta. Maria-style board review channels (e.g. Engr. Ybañez, MELE review playlists)** — timed solving in the exam's own idiom.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
