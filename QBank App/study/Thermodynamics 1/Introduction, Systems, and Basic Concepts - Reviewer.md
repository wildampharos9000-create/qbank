---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Thermodynamic fundamentals & properties"
drill: thermo1-introduction-systems-and-basic
board-subject: PIPE
tags:
  - thermodynamics-1
  - reviewer
---

# Introduction, Systems, and Basic Concepts - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish classical vs. statistical viewpoints, macroscopic vs. microscopic energy, and First vs. Second Law scope.
> - Convert SI and English units with unity ratios or $g_c$, separating mass from weight and energy from power.
> - Classify closed, open (control volume), and isolated systems, and sort intensive, extensive, and specific properties.
> - Apply the state postulate to single-phase vs. two-phase systems and identify equilibrium and named processes.
> - Convert absolute, gage, vacuum, and standard-atmosphere pressures, and solve hydrostatic, barometer, Pascal lift, and manometer problems.

Full treatment, derivations, and every worked step: [[Introduction, Systems, and Basic Concepts]].

## 1. Terms

- **Thermodynamics:** The science of energy transformations and property relations. The **First Law** states energy conservation ($E_{\text{in}} - E_{\text{out}} = \Delta E$); the **Second Law** sets energy quality and spontaneous direction (heat flows from hot to cold).
- **Classical vs. statistical:** Classical thermodynamics is macroscopic and uses bulk measured properties ($P$, $T$, $V$); statistical thermodynamics is microscopic and averages particle behavior.
- **Macroscopic vs. microscopic energy:** Macroscopic energy depends on an external frame ($\text{KE}$, $\text{PE}$); microscopic energy resides in molecular motion and structure, summed as **internal energy** ($U$).
- **Dimensions and homogeneity:** Primary dimensions are base quantities ($m$, $L$, $t$, $T$, $I$, $I_v$, $N$); secondary dimensions derive from them (force, pressure, energy). Every additive term in an equation must share identical dimensions.
- **System, surroundings, and boundary:** The **system** is the matter or region studied, the **surroundings** lie outside it, and the **boundary** is the zero-thickness real or imaginary surface (fixed or movable) between them.
- **Closed, open, and isolated systems:** A **closed system** (control mass) keeps fixed mass while heat and work may cross (nonflow). An **open system** (control volume, CV) passes both mass and energy across its control surface (turbines, pumps, nozzles). An **isolated system** blocks both mass and energy.
- **Intensive, extensive, and specific properties:** Halve the system with a partition: **intensive** properties stay unchanged ($T$, $P$, $\rho$) and **extensive** properties halve ($m$, $V$, $U$, $H$). **Specific** properties ($v = V/m$, $u = U/m$, $h = H/m$) are always **intensive**.
- **Continuum idealization:** Treating matter as continuous with no voids; valid when system length $L$ far exceeds molecular mean free path $\lambda$ ($L \gg \lambda$).

![[1.1-03-intensive-vs-extensive.png|420]]
*Partition test for intensive vs. extensive properties and continuum limit ($L_{\text{system}} \gg \lambda$). Cengel & Boles, Figs. 1-23 and 1-24.*

- **Density, specific volume, SG, and specific weight:** $\rho = m/V$, $v = 1/\rho$, $\text{SG} = \rho/\rho_{\text{H}_2\text{O}}$ (water at $4^\circ\text{C}$), and $\gamma_s = \rho g$.
- **Thermodynamic equilibrium:** Simultaneous **thermal** (uniform $T$), **mechanical** (steady $P$), **phase** (constant phase masses), and **chemical** (no net reaction) balance.
- **State postulate:** The state of a **simple compressible system** (no electric, magnetic, gravity, motion, or surface-tension effects) is fixed by **two independent, intensive properties**.

![[1.1-05-state-postulate-equilibrium.png|420]]
*Equilibrium states and why $(T, P)$ fixes a single-phase state but fails in a two-phase mixture. Cengel & Boles, Figs. 1-26 to 1-28.*

- **Process, quasi-equilibrium, and cycle:** A **process** changes state along a **path**. A **quasi-equilibrium** process stays near equilibrium (solid line; nonquasi-equilibrium is dashed). Named processes: **isothermal** ($T = \text{const}$), **isobaric** ($P = \text{const}$), **isochoric** ($v = \text{const}$), **adiabatic** ($Q = 0$), **isentropic** ($s = \text{const}$, reversible adiabatic). A **cycle** returns to its initial state ($\Delta U = \Delta H = 0$, $W_{\text{net}} = Q_{\text{net}}$).
- **Steady-flow vs. transient:** **Steady** means $\partial/\partial t = 0$; **uniform** means no change with position. In **steady-flow**, $m_{\text{CV}}$ and $E_{\text{CV}}$ stay constant ($\dot{m}_{\text{in}} = \dot{m}_{\text{out}}$); in **transient** flow, CV conditions change with time.
- **Pressure and instruments:** Fluid pressure $P = F_n/A$ is a scalar acting equally in all directions. A **barometer** measures local $P_{\text{atm}}$; a **manometer** measures $\Delta P$ via fluid columns; a **Bourdon tube** reads gage pressure; a **deadweight tester** calibrates high pressure via $P = F/A_e$.

## 2. Formulas

### Force, weight, units, and continuity

$$F = \frac{ma}{g_c}, \qquad W = \frac{mg}{g_c}, \qquad \text{KE} = \frac{mV^2}{2g_c}, \qquad \text{PE} = \frac{mgz}{g_c}$$

where $g_{\text{std}} = 9.807\text{ m/s}^2 = 32.174\text{ ft/s}^2$, $g_c = 1\text{ kg}\cdot\text{m/(N}\cdot\text{s}^2)$ in SI, and $g_c = 32.174\text{ lbm}\cdot\text{ft/(lbf}\cdot\text{s}^2)$ in English units.

![[1.1-02-force-units-lbm-vs-lbf.png|420]]
*SI force ($1\text{ N}$) vs. English force ($1\text{ lbf}$), sea-level weights, and unity ratios. Cengel & Boles, Figs. 1-7, 1-8, 1-10, and 1-15.*

Conversions: $1\text{ lbm} = 0.45359\text{ kg}$, $1\text{ slug} = 32.174\text{ lbm}$, $1\text{ lbf} = 4.4482\text{ N}$, $1\text{ kg}_f = 9.80665\text{ N}$, $1\text{ kWh} = 3600\text{ kJ}$, $1\text{ Btu} = 1.0551\text{ kJ} = 778.17\text{ ft}\cdot\text{lbf}$, $1\text{ hp} = 745.7\text{ W} \approx 746\text{ W} = 550\text{ ft}\cdot\text{lbf/s}$. Steady-flow continuity: $\dot{m} = \rho A V = AV/v$.

### Density, specific volume, SG, and specific weight

$$\rho = \frac{m}{V}, \qquad v = \frac{1}{\rho}, \qquad \text{SG} = \frac{\rho}{\rho_{\text{H}_2\text{O}}}, \qquad \gamma_s = \rho g$$

Water ($4^\circ\text{C}$): $\rho_{\text{H}_2\text{O}} = 1000\text{ kg/m}^3 = 62.4\text{ lbm/ft}^3$. Mercury ($0^\circ\text{C}$): $\text{SG}_{\text{Hg}} = 13.6$ ($\rho_{\text{Hg}} = 13{,}600\text{ kg/m}^3$).

### Pressure scales, hydrostatics, Pascal's law, and manometers

$$P_{\text{abs}} = P_{\text{atm}} + P_{\text{gage}}, \qquad P_{\text{abs}} = P_{\text{atm}} - P_{\text{vac}}$$

![[thermo-01-pressure-scales.png|420]]
*Pressure datum diagram connecting absolute zero, local $P_{\text{atm}}$, gage pressure, and vacuum pressure.*

> [!tip] Quick fact $1\text{ atm} = 101.325\text{ kPa} = 1.01325\text{ bar} = 14.696\text{ psi} = 1.033\text{ kg}_f/\text{cm}^2 = 760\text{ mmHg} = 29.92\text{ in.Hg}$. Also $1\text{ bar} = 100\text{ kPa}$ and $1\text{ kg}_f/\text{cm}^2 = 98.0665\text{ kPa}$.[^1]

Hydrostatics ($z$ upward, depth $h$ in $\text{m}$) and Pascal's lift: $$\Delta P = -\rho g,\Delta z, \qquad P_{\text{below}} = P_{\text{above}} + \rho gh, \qquad \frac{F_1}{A_1} = \frac{F_2}{A_2}$$

Barometer, open manometer, and differential manometer (gage fluid $\rho_2$, pipe fluid $\rho_1$; gas pipe $\rho_1 \ll \rho_2 \implies P_1 - P_2 \approx \rho_2 gh$): $$P_{\text{atm}} = \rho_{\text{Hg}} g h, \qquad P_{\text{tank}} = P_{\text{atm}} + \rho g h, \qquad P_1 - P_2 = (\rho_2 - \rho_1)gh$$

![[1.1-08-barometer-and-manometer.png|420]]
*Torricelli mercury barometer and differential U-tube manometer. Cengel & Boles, Figs. 1-48 and 1-58.*

## 3. Worked answers

### 1. Wind turbine energy and unit weights (Cengel Ex. 1-1 & 1-3)

Given: (a) $\dot{W} = 30\text{ kW}$, $\Delta t = 2200\text{ h/yr}$, \$0.12/kWh; (b) $m = 1.00\text{ lbm}$ at $g = 32.174\text{ ft/s}^2$, and $m = 0.4536\text{ kg}$ at $g = 9.81\text{ m/s}^2$. $$E = (30\text{ kW})(2200\text{ h}) = \boxed{66{,}000\text{ kWh}} = (66{,}000\text{ kWh})(3600\text{ kJ/kWh}) = \boxed{2.38 \times 10^8\text{ kJ}}$$ $$\text{Savings} = (66{,}000\text{ kWh})(\text{\$}0.12/\text{kWh}) = \boxed{\text{\$}7920}$$ $$W_{\text{lbf}} = \frac{(1.00\text{ lbm})(32.174\text{ ft/s}^2)}{32.174\text{ lbm}\cdot\text{ft/(lbf}\cdot\text{s}^2)} = \boxed{1.00\text{ lbf}}, \qquad W_{\text{N}} = (0.4536\text{ kg})(9.81\text{ m/s}^2) = \boxed{4.45\text{ N}}$$[^2]

### 2. Ethyl alcohol in a cylindrical tank

Given: $D = 1.20\text{ m}$, $H = 2.50\text{ m}$, $\text{SG} = 0.79$, $\rho_{\text{H}_2\text{O}} = 1000\text{ kg/m}^3$, $g = 9.807\text{ m/s}^2$. $$\rho = (0.79)(1000\text{ kg/m}^3) = \boxed{790\text{ kg/m}^3}, \qquad v = \frac{1}{790\text{ kg/m}^3} = \boxed{1.27 \times 10^{-3}\text{ m}^3/\text{kg}}$$ $$\gamma_s = (790\text{ kg/m}^3)(9.807\text{ m/s}^2) = \boxed{7748\text{ N/m}^3}, \qquad V = \frac{\pi}{4}(1.20\text{ m})^2(2.50\text{ m}) = 2.8274\text{ m}^3$$ $$m = (790\text{ kg/m}^3)(2.8274\text{ m}^3) = \boxed{2234\text{ kg}}, \qquad W = \frac{(7747.5\text{ N/m}^3)(2.8274\text{ m}^3)}{1000\text{ N/kN}} = \boxed{21.9\text{ kN}}$$

### 3. Vacuum chamber and mercury barometer (Cengel Ex. 1-5 & 1-6)

Given: (a) $P_{\text{vac}} = 5.8\text{ psi}$, $P_{\text{atm}} = 14.5\text{ psia}$; (b) $h = 0.740\text{ m}$, $\rho_{\text{Hg}} = 13{,}570\text{ kg/m}^3$, $g = 9.805\text{ m/s}^2$. $$P_{\text{abs}} = 14.5\text{ psia} - 5.8\text{ psi} = \boxed{8.7\text{ psia}}$$ $$P_{\text{atm}} = \frac{(13{,}570\text{ kg/m}^3)(9.805\text{ m/s}^2)(0.740\text{ m})}{1000\text{ Pa/kPa}} = \boxed{98.5\text{ kPa}}$$

### 4. Multifluid manometer on a pressurized tank (Cengel Ex. 1-10 & 1-12)

Given: $\rho_w = 1000$, $\rho_{\text{oil}} = 850$, $\rho_{\text{Hg}} = 13{,}600\text{ kg/m}^3$; $h_1 = 0.1$, $h_2 = 0.2$, $h_3 = 0.35\text{ m}$; $P_{\text{atm}} = 85.6\text{ kPa}$; $g = 9.81\text{ m/s}^2$. Part (b): replace mercury with seawater ($\rho_{\text{sw}} = 1030\text{ kg/m}^3$).

![[1.1-09-multifluid-manometer-ex10.png|420]]
*Multifluid manometer schematic for Worked Answer 4. Cengel & Boles, Fig. 1-59.*

$$P_1 + \rho_w g h_1 + \rho_{\text{oil}} g h_2 - \rho_{\text{Hg}} g h_3 = P_{\text{atm}}$$ $$P_1 = 85.6\text{ kPa} + \frac{(9.81\text{ m/s}^2)\left[(13{,}600)(0.35) - (1000)(0.1) - (850)(0.2)\right]\text{ kg/m}^2}{1000\text{ Pa/kPa}} = 129.65\text{ kPa} \approx \boxed{130\text{ kPa}}$$ $$h_{3,\text{sw}} = \frac{(129{,}647 - 85{,}600)\text{ Pa} + (9.81\text{ m/s}^2)\left[(1000)(0.1) + (850)(0.2)\right]\text{ kg/m}^2}{(1030\text{ kg/m}^3)(9.81\text{ m/s}^2)} = \boxed{4.62\text{ m}}$$

## 4. Traps

1. **Equating $\text{lbm}$ and $\text{lbf}$:** $1\text{ lbm}$ weighs $1\text{ lbf}$ only at $g = 32.174\text{ ft/s}^2$; divide by $g_c$ in $F = ma$, $\text{KE}$, $\text{PE}$, or non-standard $g$.
2. **Mixing $\text{kW}$ and $\text{kWh}$:** $\text{kW}$ is power; $\text{kWh}$ is energy ($1\text{ kWh} = 3600\text{ kJ}$).
3. **Calling specific properties extensive:** $v$, $u$, $h$, and $s$ are **intensive**, whereas $V$, $U$, $H$, and $S$ are extensive.
4. **Assuming $(T, P)$ fixes every state:** $(T, P)$ are independent only in a single phase; inside the two-phase dome $T = T_{\text{sat}}(P)$, so pair $T$ or $P$ with $v$ or $x$.
5. **Using $1.032\text{ kg}_f/\text{cm}^2$ for $1\text{ atm}$:** Exact conversion is $1.033\text{ kg}_f/\text{cm}^2$ ($101.325 / 98.0665 = 1.03323$).[^3]
6. **Ignoring local $P_{\text{atm}}$ or using gage in laws:** Use the stated local $P_{\text{atm}}$ for conversions, and use **absolute** pressure in ideal-gas and steam-table equations.
7. **Double-negating vacuum pressure:** "$25\text{ kPa}$ vacuum" and "$-25\text{ kPag}$" both mean $P_{\text{abs}} = P_{\text{atm}} - 25\text{ kPa}$.
8. **Dropping $\rho_1$ in liquid differential manometers:** $P_1 - P_2 \approx \rho_2 gh$ holds only for gases; omitting $\rho_w$ in a water-mercury manometer adds a $7.9\%$ error.
9. **Jumping horizontally across different fluids:** Horizontal pressure equality holds only through the **same** continuous static fluid.
10. **Overgeneralizing $W_n = P(V_2 - V_1)$ or $W_s = V(P_1 - P_2)$:** They hold only for constant-$P$ closed and constant-$V$ steady-flow processes; otherwise integrate $\int P,dV$ or $-\int V,dP$.
11. **Early rounding and source misprints:** Keep full intermediate precision (e.g., $P_1 = 129.647\text{ kPa}$) and round only the final answer. Note Cengel's hydraulic-jack misprint ($10\text{ kg}_f = 98.1\text{ N}$, not $90.8\text{ N}$).[^4]

[^1]: Some Philippine reviewers print $1\text{ atm} = 1.032\text{ kg}_f/\text{cm}^2$; $g_n = 9.80665\text{ m/s}^2$ gives $101.325 / 98.0665 = 1.03323 \approx 1.033\text{ kg}_f/\text{cm}^2$ (Capote & Mandawe Ch. 1A, p. 2).

[^2]: Cengel & Boles (2015), p. 10 prints $4.49\text{ N}$; $(0.4536\text{ kg})(9.81\text{ m/s}^2) = 4.4498\text{ N} \approx 4.45\text{ N}$.

[^3]: Some Philippine reviewers print $1\text{ atm} = 1.032\text{ kg}_f/\text{cm}^2$; $g_n = 9.80665\text{ m/s}^2$ gives $101.325 / 98.0665 = 1.03323 \approx 1.033\text{ kg}_f/\text{cm}^2$ (Capote & Mandawe Ch. 1A, p. 2).

[^4]: Cengel & Boles (2015), p. 26 prints $10\text{ kg}_f = 90.8\text{ N}$; $1\text{ kg}_f = 9.807\text{ N}$ gives $98.1\text{ N}$.
