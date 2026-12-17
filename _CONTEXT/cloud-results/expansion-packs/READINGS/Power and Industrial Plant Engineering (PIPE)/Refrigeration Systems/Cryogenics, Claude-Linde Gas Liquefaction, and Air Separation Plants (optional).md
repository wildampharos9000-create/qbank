---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Absorption & special systems"
subtopic:
  - "Absorption & special systems"
concepts:
  - cryogenic temperature regime and common cryogens
  - ideal minimum work of gas liquefaction and Figure of Merit
  - Joule-Thomson coefficient and inversion curve
  - simple and pre-cooled Linde-Hampson liquefaction cycles
  - Claude, Heylandt, Kapitza, and Collins expansion-engine cycles
  - cryogenic air separation unit (ASU) and pre-purification
  - Linde double-column rectification and condenser-reboiler coupling
  - cryogenic insulation, cold-box metallurgy, and liquid expansion hazards
sources:
  - "Randall F. Barron, Cryogenic Systems, 2nd ed. (Oxford University Press, 1985), Ch. 1–4"
  - "Klaus D. Timmerhaus and Thomas M. Flynn, Cryogenic Process Engineering (Plenum Press, 1989), Ch. 1–4"
  - "Yunus A. Cengel and Michael A. Boles, Thermodynamics: An Engineering Approach, Ch. 11 (Gas Liquefaction)"
  - "NIST / Span-Wagner Real-Gas Equations of State (CoolProp reference properties for N2, O2, Ar, Air, H2, He, Ne, CH4)"
  - "Linde Engineering, Air Separation Plants: History and Technological Progress (technical monograph)"
status: unread
board-subject: PIPE
tags:
  - refrigeration-systems
  - reading-pack
  - cryogenics
  - gas-liquefaction
  - air-separation
  - optional
semester: 3rd Year - 2nd Semester
needs:
  - "[[Multi-Stage, Cascade, and Absorption Refrigeration]]"
---

# Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional)

> [!abstract] Overview
> - **Section 1** defines the cryogenic temperature regime, tabulates NIST properties of common cryogens, and derives the ideal minimum liquefaction work and Figure of Merit (Example 1).
> - **Section 2** develops Joule-Thomson throttling from real-gas thermodynamics, maps the inversion curve, and explains why hydrogen and helium warm at room temperature while nitrogen and air cool (Example 2).
> - **Section 3** covers the simple and pre-cooled Linde-Hampson liquefiers, deriving liquid yield, specific liquefaction work, and the penalty of finite heat-exchanger effectiveness (Example 3).
> - **Section 4** introduces work-producing expansion in the Claude cycle and compares the Heylandt, Kapitza, and Collins variants used from industrial air plants to liquid helium (Example 4).
> - **Section 5** explains cryogenic air separation units (ASU), molecular-sieve pre-purification, the thermal coupling of the Linde double column, argon recovery, and cold-box insulation and safety (Example 5).
> - **Section 6** provides six self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and **Appendices A to C**.

**Sources.** This optional extended-study pack draws on Randall F. Barron, *Cryogenic Systems* (2nd ed., 1985), cited as *(Barron, Ch. n)*; Klaus D. Timmerhaus and Thomas M. Flynn, *Cryogenic Process Engineering* (1989), cited as *(Timmerhaus & Flynn, Ch. n)*; Yunus A. Cengel and Michael A. Boles, *Thermodynamics: An Engineering Approach*, Chapter 11 (*Refrigeration Cycles*), cited as *(Cengel & Boles, Ch. 11)*; Linde Engineering technical documentation on double-column air separation, cited as *(Linde Engineering)*; and real-gas thermodynamic properties from the NIST / Span-Wagner equations of state *(NIST)*.

**How to read this pack.** Sections 1 and 2 establish the thermodynamic floor (ideal work and real-gas throttling behavior) before any plant hardware is drawn. Sections 3 and 4 apply steady-flow control-volume energy balances to the two foundational liquefaction architectures (Linde-Hampson and Claude). Section 5 applies phase-equilibrium and mass-balance reasoning to cryogenic distillation in air separation plants. Read the system diagram and state labels before writing any enthalpy balance.

**Assumed background.** Multi-stage vapor compression, cascade temperature limits (down to $-100\ ^\circ\text{C}$), reversed Brayton air-cycle turbine expansion ($W_{\text{net}} = W_C - W_E$), and steady-flow energy balances from [[Multi-Stage, Cascade, and Absorption Refrigeration]] and [[Vapor Compression Refrigeration]].

---

## 1. Cryogenic regime and ideal liquefaction work

In [[Multi-Stage, Cascade, and Absorption Refrigeration]], cascade vapor-compression loops reach about $-100\ ^\circ\text{C}$ ($173\ \text{K}$) by stacking two refrigerants across a cascade condenser. Below roughly $120\ \text{K}$ ($-153\ ^\circ\text{C}$), conventional halocarbon and ammonia refrigerants freeze solid or drop to impractically deep vacuum pressures, and atmospheric gases such as nitrogen, oxygen, and argon cannot be condensed by ambient-temperature cooling water because their critical temperatures sit far below $300\ \text{K}$. A cryogenic plant sits inside an insulated steel enclosure called a **cold box**, where high-pressure gas is cooled against its own returning cold vapor in counterflow heat exchangers and then expanded until part of the stream condenses into a boiling liquid bath.

> [!info] Cryogenics
> **Cryogenics** is the branch of thermal engineering dealing with the production, storage, and application of temperatures below $120\ \text{K}$ ($-153\ ^\circ\text{C}$), the region where permanent gases such as methane, oxygen, argon, nitrogen, hydrogen, and helium liquefy at atmospheric pressure.
>
> Conventional refrigeration systems cannot cross this threshold because ambient heat sinks sit above the critical temperatures of these gases.
>
> Units: $\text{K}$ or $^\circ\text{C}$ ($^\circ\text{F}$ in older Imperial references)
>
> *(Barron, Ch. 1, pp. 1–4; NIST cryogenic threshold)*

> [!tip] Quick fact
> - **NIST vs. board convention:** Modern cryogenic engineering sets the upper boundary at **$120\ \text{K}$** ($-153.15\ ^\circ\text{C}$) so that liquefied natural gas (methane at $111.7\ \text{K}$) falls within the range. Philippine ME board reviewers cite the older Imperial range **$-250\ ^\circ\text{F}$ to $-459\ ^\circ\text{F}$** (about $-157\ ^\circ\text{C}$ to $-273\ ^\circ\text{C}$) *(see [[Multi-Stage, Cascade, and Absorption Refrigeration]])*.
> - **Critical temperature rule:** A gas cannot be liquefied by compression alone at room temperature ($300\ \text{K}$) if its critical temperature $T_c < 300\ \text{K}$. Every cryogen in Table 1 has $T_c \le 191\ \text{K}$.

### 1.1 Thermophysical properties of common cryogens

Because cryogenic equipment operates near atmospheric pressure in the liquid bath and high pressure in the feed line, six properties govern cycle selection: normal boiling point $T_{\text{nbp}}$ at $1\ \text{atm}$ ($101.325\ \text{kPa}$), critical point $(T_c, P_c)$, latent heat of vaporization $h_{fg}$, maximum Joule-Thomson inversion temperature $T_{\text{inv,max}}$, and the liquid-to-gas volumetric expansion ratio upon warming to $300\ \text{K}$ *(NIST; Barron, Ch. 1, pp. 8–12)*.

| Cryogen | Formula | $T_{\text{nbp}}$ (K) | $T_{\text{nbp}}$ ($^\circ\text{C}$) | $T_c$ (K) | $P_c$ (MPa) | $h_{fg}$ at $1\ \text{atm}$ (kJ/kg) | $T_{\text{inv,max}}$ (K) | Expansion ratio ($300\ \text{K}$, $1\ \text{atm}$) |
|---|---|---|---|---|---|---|---|---|
| Helium | $\text{He}$ | $4.22$ | $-268.93$ | $5.20$ | $0.23$ | $20.6$ | $43$ | $767:1$ |
| Hydrogen | $\text{H}_2$ | $20.37$ | $-252.78$ | $33.14$ | $1.30$ | $448.7$ | $202$ | $866:1$ |
| Neon | $\text{Ne}$ | $27.10$ | $-246.05$ | $44.40$ | $2.66$ | $85.8$ | $260$ | $1472:1$ |
| Nitrogen | $\text{N}_2$ | $77.35$ | $-195.80$ | $126.19$ | $3.40$ | $199.2$ | $623$ | $708:1$ |
| Dry Air | $\text{Air}$ | $78.90$ | $-194.25$ | $132.53$ | $3.79$ | $204.8$ | $603$ | $744:1$ |
| Argon | $\text{Ar}$ | $87.30$ | $-185.85$ | $150.69$ | $4.86$ | $161.1$ | $723$ | $859:1$ |
| Oxygen | $\text{O}_2$ | $90.19$ | $-182.96$ | $154.60$ | $5.05$ | $213.1$ | $761$ | $877:1$ |
| Methane | $\text{CH}_4$ | $111.67$ | $-161.48$ | $190.56$ | $4.60$ | $510.8$ | $968$ | $647:1$ |

*Table 1. Properties of major cryogenic fluids at $1\ \text{atm}$ ($101.325\ \text{kPa}$) from NIST / Span-Wagner equations of state; maximum inversion temperatures from Barron, Ch. 2, and Lebrun (CERN).*

Two practical engineering consequences stand out in Table 1. First, liquid helium has a tiny latent heat ($20.6\ \text{kJ/kg}$, one-tenth that of nitrogen), so even milliwatts of heat leak boil off helium rapidly and demand multi-shield vacuum insulation. Second, helium, hydrogen, and neon all have maximum inversion temperatures **below** $300\ \text{K}$, which rules out unassisted room-temperature throttling for those three gases.

### 1.2 Ideal minimum work of liquefaction and Figure of Merit

A liquefier is an **open** steady-flow process: ambient gas enters at state $1$ ($T_0, P_0$), heat is rejected to the ambient sink at $T_0$, and saturated liquid leaves at state $f$ ($T_{\text{nbp}}, P_0$). To find the absolute thermodynamic floor on work input, imagine a completely reversible two-step path on the $T$–$s$ diagram *(Barron, Ch. 3, pp. 62–66; Timmerhaus & Flynn, Ch. 3)*:

1. **1 to $2_{\text{ideal}}$ (reversible isothermal compression at $T_0$):** Compress the gas at constant ambient temperature $T_0$ until its specific entropy drops all the way to the saturated-liquid entropy $s_2 = s_f$. Heat rejected to the environment is $q_{\text{rej}} = T_0(s_1 - s_f)$.
2. **$2_{\text{ideal}}$ to $f$ (reversible isentropic expansion):** Expand the dense fluid through an ideal turbine at constant entropy ($s = s_f$) directly onto the saturated-liquid line at $1\ \text{atm}$ and recovers expansion work.

![[cryo-01-ideal-liquefaction-ts.webp|560]]
*Fig. 1. Ideal minimum-work liquefaction path for nitrogen from ambient gas ($300\ \text{K}, 1\ \text{atm}$) to saturated liquid ($77.35\ \text{K}, 1\ \text{atm}$) plotted from NIST Span-Wagner properties.*

Applying the steady-flow First Law ($w_{\min} = q_{\text{rej}} + h_f - h_1$) to the reversible path gives the exact minimum work per unit mass liquefied, which is identical to the **flow exergy** (availability) of the saturated liquid relative to the ambient dead state $(T_0, P_0)$:

$$w_{\min} = T_0(s_1 - s_f) - (h_1 - h_f)$$

Notice that $w_{\min}$ is **smaller** than the Carnot work required if all the enthalpy $(h_1 - h_f)$ were rejected at the single lowest temperature $T_{\text{nbp}}$, because in the reversible liquefier the sensible heat of cooling from $300\ \text{K}$ down to $77.35\ \text{K}$ is removed continuously at each intermediate temperature rather than all at $77.35\ \text{K}$ *(Barron, Ch. 3, pp. 65–78)*.

No real machine can execute step $1 \to 2_{\text{ideal}}$ because the required pressure at $300\ \text{K}$ for $s_2 = s_f$ exceeds thousands of megapascals. Real liquefiers are therefore graded against $w_{\min}$ using the **Figure of Merit (FOM)**, which is the Second-Law (exergetic) efficiency of liquefaction:

> [!info] Figure of Merit (FOM)
> The **Figure of Merit** of a gas liquefaction system is the ratio of the ideal reversible minimum work of liquefaction to the actual net work required per unit mass of liquid produced.
>
> It measures how close a real liquefier comes to the Second-Law thermodynamic limit; practical industrial plants achieve $\text{FOM}$ values from about $0.10$ (simple Linde-Hampson) to $0.50$–$0.65$ (large Claude or Kapitza plants).
>
> Formula: $\text{FOM} = \dfrac{w_{\min}}{w_L}$
>
> Units: dimensionless (or $\%$)
>
> *(Barron, Ch. 3, pp. 62–66; Timmerhaus & Flynn, Ch. 3)*

> [!example] Worked Example 1. Ideal minimum work of liquefying nitrogen vs. Carnot cooling
> Nitrogen enters a reversible liquefaction system at ambient conditions $T_0 = 300\ \text{K}$ and $P_0 = 101.325\ \text{kPa}$ and leaves as saturated liquid at $P_0 = 101.325\ \text{kPa}$ ($T_{\text{nbp}} = 77.35\ \text{K}$). From NIST nitrogen tables: $h_1 = 311.19\ \text{kJ/kg}$, $s_1 = 6.8417\ \text{kJ/kg}\cdot\text{K}$, $h_f = -122.02\ \text{kJ/kg}$, and $s_f = 2.8342\ \text{kJ/kg}\cdot\text{K}$. Find (a) the ideal minimum work of liquefaction $w_{\min}$ in $\text{kJ/kg}$ and $\text{kWh/kg}$, and (b) the Carnot refrigerator work if the same total enthalpy $(h_1 - h_f)$ were removed isothermally at $77.35\ \text{K}$.
>
> **Basis.** Steady-flow reversible open system; kinetic and potential energy changes neglected; NIST Span-Wagner reference states.
>
> **Solution.**
> 1. **Total enthalpy change to remove:**
>    $$h_1 - h_f = 311.19\ \text{kJ/kg} - (-122.02\ \text{kJ/kg}) = 433.21\ \text{kJ/kg}$$
> 2. **Total entropy reduction:**
>    $$s_1 - s_f = 6.8417\ \text{kJ/kg}\cdot\text{K} - 2.8342\ \text{kJ/kg}\cdot\text{K} = 4.0075\ \text{kJ/kg}\cdot\text{K}$$
> 3. **Ideal minimum work of liquefaction:**
>    $$w_{\min} = T_0(s_1 - s_f) - (h_1 - h_f)$$
>    $$w_{\min} = (300\ \text{K})(4.0075\ \text{kJ/kg}\cdot\text{K}) - 433.21\ \text{kJ/kg} = 1202.25 - 433.21 = 769.04\ \text{kJ/kg}$$
>    $$w_{\min} = \frac{769.04\ \text{kJ/kg}}{3600\ \text{kJ/kWh}} = 0.2136\ \text{kWh/kg}$$
> 4. **Comparison with a Carnot refrigerator operating solely at $T_{\text{nbp}} = 77.35\ \text{K}$:**
>    $$\text{COP}_{\text{Carnot}} = \frac{T_{\text{nbp}}}{T_0 - T_{\text{nbp}}} = \frac{77.35\ \text{K}}{300\ \text{K} - 77.35\ \text{K}} = 0.3474$$
>    $$w_{\text{Carnot}} = \frac{h_1 - h_f}{\text{COP}_{\text{Carnot}}} = \frac{433.21\ \text{kJ/kg}}{0.3474} = 1247.0\ \text{kJ/kg}$$
>
> > [!success] Answer
> > (a) $w_{\min} = 769.0\ \text{kJ/kg}$ ($0.214\ \text{kWh/kg}$); (b) $w_{\text{Carnot}} = 1247\ \text{kJ/kg}$ ($62\%$ higher than $w_{\min}$, showing why progressive sensible cooling is far cheaper than isothermal cooling at $77.35\ \text{K}$).

---

## 2. Joule-Thomson expansion and the inversion curve

In a standard vapor-compression refrigerator ([[Vapor Compression Refrigeration]]), liquid refrigerant flashes across an expansion valve and cools because it boils inside the two-phase dome. A supercritical cryogenic gas at $20\ \text{MPa}$ and $300\ \text{K}$ is far above its critical temperature, so there is no boiling when it enters an insulated needle valve (a **Joule-Thomson valve**). Whether its temperature drops or rises across the valve depends entirely on real-gas intermolecular forces *(Barron, Ch. 2, pp. 42–55; Cengel & Boles, Ch. 11)*.

Across a well-insulated throttling valve with no shaft work and negligible velocity change, the steady-flow First Law reduces to $h_{\text{out}} = h_{\text{in}}$ (**isenthalpic expansion**). Expanding a gas separates its molecules against attractive van der Waals forces, which converts kinetic energy into potential energy and **cools** the gas. At very high pressures or high temperatures, however, short-range molecular repulsion dominates and the flow-work change $\Delta(Pv)$ becomes negative during expansion, so internal energy rises and the gas **warms** *(Timmerhaus & Flynn, Ch. 2)*.

> [!info] Joule-Thomson coefficient ($\mu_{JT}$)
> The **Joule-Thomson coefficient** is the partial derivative of temperature with respect to pressure along a constant-enthalpy (isenthalpic) throttling process.
>
> Because pressure always drops across a valve ($\Delta P < 0$), a **positive** $\mu_{JT}$ produces cooling ($\Delta T < 0$), a **negative** $\mu_{JT}$ produces warming ($\Delta T > 0$), and $\mu_{JT} = 0$ marks the inversion boundary. For an ideal gas, $h = h(T)$ alone, so $\mu_{JT} = 0$ identically.
>
> Formula: $\mu_{JT} = \left(\dfrac{\partial T}{\partial P}\right)_h = \dfrac{1}{c_p}\left[T\left(\dfrac{\partial v}{\partial T}\right)_P - v\right]$
>
> Units: $\text{K/MPa}$ or $\text{K/kPa}$
>
> *(Cengel & Boles, Ch. 11; Barron, Ch. 2, pp. 44–48)*

> [!tip] Quick fact
> - **Sign check:** Pressure drops across a throttling valve ($dP < 0$). Therefore: $\mu_{JT} > 0 \implies$ **cooling**; $\mu_{JT} < 0 \implies$ **warming**; $\mu_{JT} = 0 \implies$ **inversion point** (zero temperature change).
> - **Ideal-gas trap:** An ideal gas obeys $Pv = RT$ so $T(\partial v/\partial T)_P - v = T(R/P) - v = 0$. Real-gas departure is mandatory for Joule-Thomson cooling.
> - **Room-temperature throttling:** Air ($T_{\text{inv,max}} = 603\ \text{K}$), $\text{N}_2$ ($623\ \text{K}$), $\text{Ar}$ ($723\ \text{K}$), and $\text{O}_2$ ($761\ \text{K}$) cool when throttled at $300\ \text{K}$. Hydrogen ($202\ \text{K}$), neon ($260\ \text{K}$), and helium ($43\ \text{K}$) **warm** at $300\ \text{K}$ and must be pre-cooled below $T_{\text{inv,max}}$ before any JT valve can cool them.

Plotting constant-enthalpy curves (isenthalps) on a $T$–$P$ diagram makes the cooling limit visible immediately. Each isenthalp peaks at a point where its slope $(\partial T/\partial P)_h = 0$. The smooth locus connecting all those peaks is the **inversion curve** *(Barron, Ch. 2, pp. 48–52)*.

![[cryo-02-jt-inversion-curve.webp|560]]
*Fig. 2. Computed Joule-Thomson inversion curve ($\mu_{JT} = 0$) and constant-enthalpy curves for nitrogen on the $T$–$P$ plane from NIST Span-Wagner properties with Example 2 throttling paths marked.*

Look closely at the shape of the inversion curve in Fig. 2:
- **Cooling region ($\mu_{JT} > 0$):** Inside the inversion dome, an isenthalpic pressure drop lowers the gas temperature.
- **Warming region ($\mu_{JT} < 0$):** Outside the dome, the same pressure drop raises the temperature instead.
- **Optimal high pressure at a fixed temperature:** At $T = 300\ \text{K}$, the nitrogen inversion curve sits at $P_{\text{inv}} \approx 39.1\ \text{MPa}$. Compressing above $39.1\ \text{MPa}$ at $300\ \text{K}$ puts the gas into the warming region, so the initial portion of the pressure drop actually warms the gas before it re-enters the cooling dome. That exact pressure ($39.1\ \text{MPa}$) therefore maximizes the net enthalpy drop $(h_1 - h_2)$ and the theoretical liquid yield of a simple Linde-Hampson cycle *(Barron, Ch. 3, pp. 65–78)*.

> [!example] Worked Example 2. Throttling nitrogen at 300 K vs. 150 K, and hydrogen at 300 K
> High-pressure gas at $P_{\text{in}} = 20\ \text{MPa}$ is throttled isenthalpically through a Joule-Thomson valve to $P_{\text{out}} = 101.325\ \text{kPa}$ ($1\ \text{atm}$). Using NIST real-gas properties, determine the outlet temperature and temperature change $\Delta T = T_{\text{out}} - T_{\text{in}}$ for:
> (a) Nitrogen entering at $T_{\text{in}} = 300\ \text{K}$ ($h = 279.11\ \text{kJ/kg}$);
> (b) Nitrogen entering at $T_{\text{in}} = 150\ \text{K}$ ($h = 33.44\ \text{kJ/kg}$; at $1\ \text{atm}$, $h_f = -122.02\ \text{kJ/kg}$, $h_g = 77.16\ \text{kJ/kg}$, $T_{\text{nbp}} = 77.35\ \text{K}$);
> (c) Hydrogen entering at $T_{\text{in}} = 300\ \text{K}$ ($h = 4061.06\ \text{kJ/kg}$).
>
> **Basis.** Adiabatic, steady-flow throttling ($h_{\text{out}} = h_{\text{in}}$); NIST Span-Wagner equations of state.
>
> **Solution.**
> 1. **Part (a): Nitrogen at $300\ \text{K}$, $20\ \text{MPa} \to 1\ \text{atm}$:**
>    At $P_{\text{out}} = 101.325\ \text{kPa}$ and $h_{\text{out}} = 279.11\ \text{kJ/kg}$, the NIST state is superheated vapor at:
>    $$T_{\text{out}} = 269.19\ \text{K}$$
>    $$\Delta T = 269.19\ \text{K} - 300.00\ \text{K} = -30.81\ \text{K} \quad (\text{average } \bar{\mu}_{JT} = 1.55\ \text{K/MPa})$$
> 2. **Part (b): Nitrogen at $150\ \text{K}$, $20\ \text{MPa} \to 1\ \text{atm}$:**
>    Compare $h_{\text{out}} = 33.44\ \text{kJ/kg}$ against the $1\ \text{atm}$ saturation enthalpies ($h_f = -122.02\ \text{kJ/kg}$, $h_g = 77.16\ \text{kJ/kg}$). Because $h_f < h_{\text{out}} < h_g$, the stream lands inside the two-phase dome at $T_{\text{out}} = T_{\text{nbp}} = 77.35\ \text{K}$:
>    $$\Delta T = 77.35\ \text{K} - 150.00\ \text{K} = -72.65\ \text{K}$$
>    $$x_{\text{vap}} = \frac{h_{\text{out}} - h_f}{h_g - h_f} = \frac{33.44 - (-122.02)}{77.16 - (-122.02)} = \frac{155.46}{199.18} = 0.7805 \implies \text{liquid fraction } = 1 - 0.7805 = 21.95\%$$
> 3. **Part (c): Hydrogen at $300\ \text{K}$, $20\ \text{MPa} \to 1\ \text{atm}$:**
>    Because $300\ \text{K} > T_{\text{inv,max}}(\text{H}_2) = 202\ \text{K}$, hydrogen sits in the warming region ($\mu_{JT} < 0$). At $1\ \text{atm}$ and $h_{\text{out}} = 4061.06\ \text{kJ/kg}$:
>    $$T_{\text{out}} = 307.17\ \text{K}$$
>    $$\Delta T = 307.17\ \text{K} - 300.00\ \text{K} = +7.17\ \text{K} \quad (\text{warming})$$
>
> > [!success] Answer
> > (a) $T_{\text{out}} = 269.2\ \text{K}$ ($\Delta T = -30.8\ \text{K}$, cooling); (b) $T_{\text{out}} = 77.35\ \text{K}$ ($\Delta T = -72.7\ \text{K}$, $22.0\%$ liquid formed); (c) $T_{\text{out}} = 307.2\ \text{K}$ ($\Delta T = +7.2\ \text{K}$, warming).

---

## 3. Linde-Hampson gas liquefaction cycles

Worked Example 2a exposes a practical obstacle: throttling $300\ \text{K}$ nitrogen from $20\ \text{MPa}$ to $1\ \text{atm}$ only drops its temperature to $269.2\ \text{K}$, nowhere near its $77.35\ \text{K}$ boiling point. In 1895, Carl von Linde and William Hampson independently solved this by inserting a **counterflow regenerative heat exchanger** ahead of the JT valve *(Barron, Ch. 3, pp. 68–84; Cengel & Boles, Ch. 11)*.

During startup, the first batch of $269\ \text{K}$ expanded gas flows back through the low-pressure passage of the heat exchanger and cools the incoming $300\ \text{K}$ high-pressure stream. That cooler high-pressure gas then throttles to an even lower temperature, which cools the next incoming gas further. As Example 2b showed, once the high-pressure stream reaches about $150\ \text{K}$ ahead of the valve, isenthalpic expansion lands inside the two-phase dome at $77.35\ \text{K}$. A liquid-vapor separator catches the liquid fraction $y = \dot{m}_f / \dot{m}$, and the remaining saturated vapor $(1 - y)\dot{m}$ returns through the heat exchanger to sustain the cycle at steady state.

### 3.1 Simple Linde-Hampson cycle balances

![[cryo-03-linde-hampson-cycle.webp|650]]
*Fig. 3. (a) Flow schematic of the simple Linde-Hampson gas liquefier showing states 1 to 5, $f$, and $g$. (b) NIST-computed nitrogen liquid yield $y$ and specific liquefaction work $w_L$ vs. discharge pressure $P_2$ at $300\ \text{K}$ for $\varepsilon = 1.00$ and $\varepsilon = 0.95$.*

Draw a single adiabatic control volume enclosing the **counterflow heat exchanger, JT valve, and liquid-vapor separator** (everything below states $2$ and $5$ in Fig. 3a). No shaft work crosses this boundary, and with zero heat leak the steady-flow First Law equates entering and leaving enthalpy flows *(Barron, Ch. 3, pp. 65–78)*:

$$\dot{m} h_2 = \dot{m}_f h_f + (\dot{m} - \dot{m}_f) h_5$$

Dividing by the total compressor mass flow $\dot{m}$ and solving for the **liquid yield** $y = \dot{m}_f / \dot{m}$ gives:

$$y = \frac{h_5 - h_2}{h_5 - h_f}$$

In the ideal limit of a $100\%$ effective heat exchanger ($\varepsilon = 1$), the return vapor warms all the way to ambient temperature ($T_5 = T_1$, so $h_5 = h_1$):

$$y_{\text{ideal}} = \frac{h_1 - h_2}{h_1 - h_f}$$

This equation reveals a striking result: **the liquid yield depends solely on the warm-end enthalpy difference $(h_1 - h_2)$ at ambient temperature $T_1$** and the total cooling enthalpy $(h_1 - h_f)$. Because $(h_1 - h_2) = 0$ for an ideal gas, a simple Linde-Hampson liquefier works purely because high pressure lowers the real-gas enthalpy at $T_1$.

> [!info] Governing relations for the simple Linde-Hampson liquefier
> - **Ideal liquid yield ($\varepsilon = 1$, $q_L = 0$):** $y = \dfrac{h_1 - h_2}{h_1 - h_f}$
> - **Actual liquid yield (finite HX effectiveness $\varepsilon$ and heat leak $q_L$ per unit $\dot{m}$):**
>   $$h_5 = h_1 - (1 - \varepsilon)(h_1 - h_g), \qquad y = \frac{(h_1 - h_2) - (1 - \varepsilon)(h_1 - h_g) - q_L}{(h_1 - h_f) - (1 - \varepsilon)(h_1 - h_g)}$$
> - **Reversible isothermal compressor work (per kg compressed):** $w_c = T_1(s_1 - s_2) - (h_1 - h_2)$
> - **Work per unit mass liquefied:** $w_L = \dfrac{w_c}{y} = \dfrac{w_c}{\eta_c \, y}$ (including isothermal compressor efficiency $\eta_c$ when non-ideal)
> - **Figure of Merit:** $\text{FOM} = \dfrac{w_{\min}}{w_L}$
>
> *(Barron, Ch. 3, pp. 62–66; Timmerhaus & Flynn, Ch. 3)*

> [!tip] Quick fact
> - **Heat-exchanger sensitivity:** Cryogenic heat exchangers must have effectiveness $\varepsilon > 0.95$ (typically $0.97$ to $0.99$). For nitrogen at $300\ \text{K}$ and $20\ \text{MPa}$, reducing $\varepsilon$ from $1.00$ to $0.95$ cuts liquid yield by more than **one-third** (from $7.41\%$ to $4.84\%$), and below $\varepsilon \approx 0.86$ the yield drops to **zero** *(Barron, Ch. 3, pp. 65–78)*.
> - **Why $20\ \text{MPa}$ is chosen instead of $39\ \text{MPa}$:** Fig. 3b shows that liquid yield peaks at $39.1\ \text{MPa}$ ($9.21\%$), but the specific work $w_L$ flattens out between $20\ \text{MPa}$ and $40\ \text{MPa}$. Most practical Linde-Hampson units run near $20\ \text{MPa}$ ($200\ \text{bar}$) to limit compressor cost and vessel wall thickness.

### 3.2 Pre-cooled and dual-pressure Linde-Hampson systems

Because the simple Linde-Hampson cycle converts only $7\%$ to $9\%$ of compressed nitrogen into liquid and wastes energy in irreversible throttling, two modifications are used before moving to expanders *(Barron, Ch. 3, pp. 65–78)*:

- **Pre-cooled Linde-Hampson cycle:** An auxiliary vapor-compression refrigerator (such as R-134a or ammonia operating at $-40\ ^\circ\text{C}$ / $233\ \text{K}$) cools the high-pressure stream inside the upper heat exchanger. Because $(h_1 - h_2)$ grows rapidly at lower temperatures, pre-cooling nitrogen to $233\ \text{K}$ at $20\ \text{MPa}$ more than **doubles** the liquid yield (from $7.41\%$ to $15.52\%$) and lifts the Figure of Merit from roughly $12\%$ to over $20\%$. For hydrogen and neon, liquid-nitrogen pre-cooling at $77\ \text{K}$ is **mandatory** to bring the gas below $T_{\text{inv,max}}$ before the JT valve.
- **Dual-pressure (Linde high-pressure) cycle:** Only a fraction of the gas is compressed all the way to $20\ \text{MPa}$ and throttled to an intermediate pressure ($4$–$5\ \text{MPa}$), where most of the unliquefied gas returns to the high-stage compressor without ever dropping back to $1\ \text{atm}$. Because compression work scales with $\ln(P_2/P_1)$, avoiding the $1 \to 40\ \text{bar}$ re-compression for the bulk recycle stream cuts work per unit liquid by roughly $35\%$ to $40\%$.

> [!example] Worked Example 3. Simple Linde-Hampson nitrogen liquefier at 20 MPa
> A simple Linde-Hampson liquefier produces liquid nitrogen from ambient gas at $T_1 = 300\ \text{K}$ and $P_1 = 101.325\ \text{kPa}$. A reversible isothermal compressor discharges at $P_2 = 20\ \text{MPa}$ and $T_2 = 300\ \text{K}$. Using NIST nitrogen properties: $h_1 = 311.19\ \text{kJ/kg}$, $s_1 = 6.8417\ \text{kJ/kg}\cdot\text{K}$, $h_2 = 279.11\ \text{kJ/kg}$, $s_2 = 5.1630\ \text{kJ/kg}\cdot\text{K}$, $h_f = -122.02\ \text{kJ/kg}$, $h_g = 77.16\ \text{kJ/kg}$, and $w_{\min} = 769.04\ \text{kJ/kg}$ (from Example 1). Determine (a) the liquid yield $y$, compressor work $w_c$, work per unit liquid $w_L$, and Figure of Merit $\text{FOM}$ for an ideal heat exchanger ($\varepsilon = 1$), and (b) the revised yield $y$ and work $w_L$ if the heat exchanger effectiveness drops to $\varepsilon = 0.95$ (zero heat leak).
>
> **Basis.** Steady-flow adiabatic cold end ($q_L = 0$); reversible isothermal compression at $300\ \text{K}$.
>
> **Solution.**
> 1. **Ideal liquid yield ($\varepsilon = 1$):**
>    $$y = \frac{h_1 - h_2}{h_1 - h_f} = \frac{311.19\ \text{kJ/kg} - 279.11\ \text{kJ/kg}}{311.19\ \text{kJ/kg} - (-122.02\ \text{kJ/kg})} = \frac{32.08}{433.21} = 0.07405 \quad (7.41\%)$$
> 2. **Reversible isothermal compressor work per kg compressed:**
>    $$w_c = T_1(s_1 - s_2) - (h_1 - h_2)$$
>    $$w_c = (300\ \text{K})(6.8417 - 5.1630)\ \text{kJ/kg}\cdot\text{K} - 32.08\ \text{kJ/kg} = 503.61 - 32.08 = 471.53\ \text{kJ/kg}$$
> 3. **Work per kg liquefied and Figure of Merit ($\varepsilon = 1$):**
>    $$w_L = \frac{w_c}{y} = \frac{471.53\ \text{kJ/kg}}{0.07405} = 6367.7\ \text{kJ/kg}$$
>    $$\text{FOM} = \frac{w_{\min}}{w_L} = \frac{769.04\ \text{kJ/kg}}{6367.7\ \text{kJ/kg}} = 0.1208 \quad (12.1\%)$$
> 4. **Effect of finite heat-exchanger effectiveness ($\varepsilon = 0.95$):**
>    Warm return enthalpy $h_5$:
>    $$h_5 = h_1 - (1 - \varepsilon)(h_1 - h_g) = 311.19 - (0.05)(311.19 - 77.16) = 311.19 - 11.70 = 299.49\ \text{kJ/kg}$$
>    Revised liquid yield and specific work:
>    $$y_{95} = \frac{h_5 - h_2}{h_5 - h_f} = \frac{299.49 - 279.11}{299.49 - (-122.02)} = \frac{20.38}{421.51} = 0.04835 \quad (4.84\%)$$
>    $$w_{L,95} = \frac{471.53\ \text{kJ/kg}}{0.04835} = 9752.4\ \text{kJ/kg}, \qquad \text{FOM}_{95} = \frac{769.04}{9752.4} = 0.0789 \quad (7.9\%)$$
>
> > [!success] Answer
> > (a) $y = 7.41\%$, $w_c = 471.5\ \text{kJ/kg}$, $w_L = 6368\ \text{kJ/kg}$, $\text{FOM} = 12.1\%$; (b) at $\varepsilon = 0.95$, $y = 4.84\%$, $w_L = 9752\ \text{kJ/kg}$, $\text{FOM} = 7.9\%$.

---

## 4. Expansion-engine liquefaction cycles

A simple Linde-Hampson plant wastes almost $88\%$ of its input work (Example 3) because isenthalpic throttling extracts zero external work and generates large amounts of entropy. In [[Multi-Stage, Cascade, and Absorption Refrigeration]], the reversed Brayton air cycle achieved much deeper cooling per bar of pressure drop by expanding gas through a **work-producing turbine** instead of a valve. In 1902, Georges Claude applied that same thermodynamic insight to gas liquefaction *(Barron, Ch. 3, pp. 62–66; Timmerhaus & Flynn, Ch. 3)*.

Expanding a cryogenic gas all the way into the liquid dome inside a reciprocating piston or high-speed turboexpander creates severe mechanical problems: liquid droplets erode turbine blades at high tip speeds and wash away cylinder lubricants. Claude solved this by **splitting the high-pressure stream**. After cooling through the warm heat exchanger (HX-1), a bypass fraction $x = \dot{m}_e / \dot{m}$ (typically $60\%$ to $80\%$) diverts into an **expander**, where it expands nearly isentropically to $1\ \text{atm}$ while staying dry vapor just above $T_{\text{nbp}}$. The cold exhaust gas at state $e$ rejoins the return line and chills the remaining high-pressure stream $(1 - x)\dot{m}$ through HX-2 and HX-3 until a final JT valve flashes it into liquid.

### 4.1 Claude cycle control-volume balance

![[cryo-04-claude-cycle.webp|650]]
*Fig. 4. (a) Claude liquefaction system showing three heat exchangers, expander bypass fraction $x$, and final JT valve. (b) Nitrogen $T$–$s$ diagram for Example 4 ($4\ \text{MPa}$, $T_3 = 220\ \text{K}$, $\eta_e = 80\%$) plotted from NIST Span-Wagner properties.*

Draw a single adiabatic control volume around all three heat exchangers, the expander, the JT valve, and the separator (everything below states $2$ and $5$ in Fig. 4a). Unlike the Linde-Hampson control volume, **shaft work** $\dot{W}_e = \dot{m}_e(h_3 - h_e) = x\dot{m}(h_3 - h_e)$ now **leaves** the control volume through the expander shaft! With ideal heat exchangers ($h_5 = h_1$) and zero heat leak, the steady-flow First Law gives:

$$\dot{m} h_2 = \dot{m}_f h_f + (\dot{m} - \dot{m}_f) h_1 + x\dot{m}(h_3 - h_e)$$

Dividing by $\dot{m}$ and solving for the liquid yield $y = \dot{m}_f / \dot{m}$ yields the **Claude liquid-yield equation** *(Barron, Ch. 3, pp. 65–78)*:

$$y = \frac{h_1 - h_2}{h_1 - h_f} + x\,\frac{h_3 - h_e}{h_1 - h_f}$$

Look at the two terms side by side. The first term is the Linde-Hampson throttling contribution. The second term is the **expander refrigeration contribution** $x(h_3 - h_e)/(h_1 - h_f)$. Because work extraction cools **any** gas at **any** temperature (even above $T_{\text{inv,max}}$, and even an ideal gas), the second term dominates and lets the Claude cycle run at a modest $4\ \text{MPa}$ instead of $20\ \text{MPa}$, while liquefying helium and hydrogen without needing room-temperature JT cooling *(Timmerhaus & Flynn, Ch. 3)*.

> [!info] Governing relations for the Claude liquefaction cycle
> - **Actual expander outlet enthalpy (isentropic efficiency $\eta_e$):** $h_e = h_3 - \eta_e(h_3 - h_{e,s})$
> - **Liquid yield ($\varepsilon = 1$, $q_L = 0$):** $y = \dfrac{h_1 - h_2}{h_1 - h_f} + x\,\dfrac{h_3 - h_e}{h_1 - h_f}$
> - **Expander work per kg compressed:** $w_e = x(h_3 - h_e)$
> - **Net work per unit mass liquefied:**
>   - If expander work is **recovered** (coupled to compressor or generator): $w_L = \dfrac{w_c - x(h_3 - h_e)}{y}$
>   - If expander work is **dissipated** (oil brake or blower load in small plants): $w_L = \dfrac{w_c}{y}$
>
> *(Barron, Ch. 3, pp. 68–84; Cengel & Boles, Ch. 11)*

> [!tip] Quick fact
> - **Why small plants often waste $w_e$:** In small liquefiers, recovering a few kilowatts from a cold expander shaft is not worth the mechanical coupling complexity, so $w_e$ is dissipated in a brake or eddy-current load. Even when $w_e$ is **not** recovered, the expander still multiplies the liquid yield $y$ via the term $x(h_3 - h_e)/(h_1 - h_f)$ and lowers $w_L$ by more than a factor of three compared with a simple Linde-Hampson unit.
> - **Dryness constraint:** The expander inlet temperature $T_3$ must be chosen high enough that the actual exhaust state $e$ stays above saturation ($T_e > T_{\text{nbp}}$) to prevent liquid impingement inside the expander.

### 4.2 Industrial Claude-family variants

Every modern large-scale gas liquefier is a practical adaptation of the Claude architecture tuned to a specific pressure level, expander machine, or boiling point *(Barron, Ch. 3, pp. 62–66; Timmerhaus & Flynn, Ch. 3)*:

| Cycle variant | Typical $P_2$ (MPa) | Bypass $x$ | Expander type & inlet | Primary application |
|---|---|---|---|---|
| **Claude** (1902) | $4.0$ | $0.60$–$0.80$ | Reciprocating piston; cooled inlet ($\sim 220\ \text{K}$) | Medium-scale air and $\text{N}_2$ liquefaction |
| **Heylandt** | $20.0$ | $0.55$–$0.65$ | Reciprocating piston; **ambient $300\ \text{K}$ inlet** (no HX-1) | High-pressure air / $\text{LOX}$ plants (warm cylinder allows standard oil lubrication) |
| **Kapitza** (1939) | $0.6$–$0.8$ | $0.70$–$0.85$ | Centrifugal **turboexpander**; low-pressure regenerators | Modern large-scale air separation and $\text{LN}_2$/$\text{LOX}$ plants |
| **Collins** (1947) | $1.5$–$2.0$ | Multi-stage | **2 to 5 expanders in series** (+ optional $\text{LN}_2$ precool) | **Helium liquefaction** ($4.22\ \text{K}$) and superconducting magnet cooling |

*Table 2. Comparison of Claude-family gas liquefaction architectures (Barron, Ch. 3; Timmerhaus & Flynn, Ch. 3).*

> [!example] Worked Example 4. Claude nitrogen liquefier at 4 MPa vs. Simple Linde-Hampson
> A Claude liquefier produces liquid nitrogen from ambient gas at $T_1 = 300\ \text{K}$ and $P_1 = 101.325\ \text{kPa}$, using a reversible isothermal compressor discharging at $P_2 = 4\ \text{MPa}$ ($300\ \text{K}$). A bypass fraction $x = 0.70$ enters the expander at $T_3 = 220\ \text{K}$ ($4\ \text{MPa}$) and expands to $101.325\ \text{kPa}$ with an isentropic efficiency of $\eta_e = 80\%$. From NIST nitrogen tables: $h_1 = 311.19\ \text{kJ/kg}$, $s_1 = 6.8417\ \text{kJ/kg}\cdot\text{K}$, $h_2 = 302.94\ \text{kJ/kg}$, $s_2 = 5.7248\ \text{kJ/kg}\cdot\text{K}$, $h_3 = 211.85\ \text{kJ/kg}$, $h_{e,s} = 74.22\ \text{kJ/kg}$ (at $s_3 = 5.3710\ \text{kJ/kg}\cdot\text{K}$, $1\ \text{atm}$), $h_f = -122.02\ \text{kJ/kg}$, and $w_{\min} = 769.04\ \text{kJ/kg}$. Assuming ideal heat exchangers ($\varepsilon = 1$) and zero heat leak, determine (a) the actual expander exit enthalpy $h_e$ and verify it exits dry, (b) the liquid yield $y$, (c) the work per kg liquefied $w_L$ and $\text{FOM}$ with expander work recovery, and (d) $w_L$ and $\text{FOM}$ without expander work recovery.
>
> **Basis.** Steady-flow adiabatic cold end; $\varepsilon = 1$; NIST Span-Wagner properties.
>
> **Solution.**
> 1. **Actual expander exit enthalpy and dryness check:**
>    $$h_e = h_3 - \eta_e(h_3 - h_{e,s}) = 211.85 - 0.80(211.85 - 74.22) = 211.85 - 110.10 = 101.75\ \text{kJ/kg}$$
>    Since $h_e = 101.75\ \text{kJ/kg} > h_g(1\ \text{atm}) = 77.16\ \text{kJ/kg}$, the exhaust is dry superheated vapor ($T_e = 99.87\ \text{K} > 77.35\ \text{K}$).
> 2. **Liquid yield $y$:**
>    $$y = \frac{h_1 - h_2}{h_1 - h_f} + x\,\frac{h_3 - h_e}{h_1 - h_f}$$
>    $$y = \frac{311.19 - 302.94}{311.19 - (-122.02)} + 0.70\left(\frac{211.85 - 101.75}{311.19 - (-122.02)}\right) = \frac{8.25}{433.21} + \frac{77.07}{433.21} = 0.01904 + 0.17790 = 0.1970 \quad (19.70\%)$$
> 3. **Isothermal compressor work and expander work per kg compressed:**
>    $$w_c = T_1(s_1 - s_2) - (h_1 - h_2) = (300\ \text{K})(6.8417 - 5.7248)\ \text{kJ/kg}\cdot\text{K} - 8.25\ \text{kJ/kg} = 335.07 - 8.25 = 326.82\ \text{kJ/kg}$$
>    $$w_e = x(h_3 - h_e) = 0.70(211.85 - 101.75) = 77.07\ \text{kJ/kg}$$
> 4. **Specific liquefaction work and FOM (with recovery vs. without recovery):**
>    With recovery:
>    $$w_{L,\text{rec}} = \frac{w_c - w_e}{y} = \frac{326.82 - 77.07}{0.1970} = \frac{249.75}{0.1970} = 1267.8\ \text{kJ/kg}, \qquad \text{FOM}_{\text{rec}} = \frac{769.04}{1267.8} = 0.6066 \quad (60.7\%)$$
>    Without recovery:
>    $$w_{L,\text{no-rec}} = \frac{w_c}{y} = \frac{326.82}{0.1970} = 1659.0\ \text{kJ/kg}, \qquad \text{FOM}_{\text{no-rec}} = \frac{769.04}{1659.0} = 0.4636 \quad (46.4\%)$$
>
> > [!success] Answer
> > (a) $h_e = 101.75\ \text{kJ/kg}$ ($T_e = 99.9\ \text{K}$, dry vapor); (b) $y = 19.70\%$; (c) with recovery, $w_L = 1268\ \text{kJ/kg}$ ($\text{FOM} = 60.7\%$); (d) without recovery, $w_L = 1659\ \text{kJ/kg}$ ($\text{FOM} = 46.4\%$). Compared with Example 3 ($6368\ \text{kJ/kg}$ at $20\ \text{MPa}$), the Claude cycle uses one-fifth the pressure and one-fifth the work per kg of liquid nitrogen.

---

## 5. Cryogenic air separation units (ASU) and Linde double-column rectification

Liquefying atmospheric air produces a liquid mixture containing roughly $78.08\%\ \text{N}_2$, $20.95\%\ \text{O}_2$, and $0.93\%\ \text{Ar}$ by volume (dry basis). Steelmaking blast furnaces, medical oxygen hospitals, semiconductor fabs, and ammonia plants require separated gases at $99.5\%$ to $99.999\%$ purity. A **cryogenic air separation unit (ASU)** achieves this by **fractional distillation (rectification)** inside tall tray or structured-packing columns housed inside an insulated cold box, taking advantage of the boiling-point gap at $1\ \text{atm}$: nitrogen boils first at $77.35\ \text{K}$, argon at $87.30\ \text{K}$, and oxygen last at $90.19\ \text{K}$ *(Barron, Ch. 4, pp. 139–175; Linde Engineering)*.

### 5.1 Air compression and molecular-sieve pre-purification (PPU)

Ambient air contains water vapor, carbon dioxide ($\sim 420\ \text{ppm}$), and trace hydrocarbons such as acetylene ($\text{C}_2\text{H}_2$). Before entering the cold box, compressed air (around $5.5$ to $6.0\ \text{bar}$) passes through a chilled-water direct-contact aftercooler and a twin-bed **molecular-sieve adsorber (pre-purification unit, PPU)** *(Linde Engineering)*:
- **Freeze-out prevention:** Water freezes at $273\ \text{K}$ and $\text{CO}_2$ sublimes into solid dry ice near $195\ \text{K}$. If left in the feed air, both plug the narrow brazed-aluminum plate-fin heat-exchanger channels within hours.
- **Explosion prevention:** Acetylene and heavier hydrocarbons have very low solubility in liquid oxygen ($\text{LOX}$). If they precipitate as solid crystals in the reboiler bath, mechanical impact or static discharge can detonate the reboiler. Dual molecular-sieve beds strip $\text{H}_2\text{O}$, $\text{CO}_2$, and $\text{C}_2\text{H}_2$ to sub-ppm levels while one bed regenerates with warm waste nitrogen.

### 5.2 Why a single column fails and how the Linde double column works

In a single distillation column running near $1.3\ \text{bar}$, liquid air cascades downward over sieve trays while vapor rises upward. Because nitrogen is more volatile, the rising vapor becomes richer in $\text{N}_2$ and the descending liquid becomes richer in $\text{O}_2$ and collects pure liquid oxygen ($99.5\%+$) in the bottom sump. However, to obtain **pure nitrogen** at the top as well, the column needs pure liquid nitrogen **reflux** pouring down from the top tray. In a single column, the overhead nitrogen vapor ($79.5\ \text{K}$ at $1.3\ \text{bar}$) cannot condense against boiling liquid oxygen in the sump ($92.6\ \text{K}$ at $1.3\ \text{bar}$) because heat cannot flow uphill from $79.5\ \text{K}$ to $92.6\ \text{K}$. As a result, a simple single column wastes up to $7\%$ oxygen in the overhead nitrogen stream *(Barron, Ch. 4, pp. 139–175; Linde Engineering)*.

In 1910, Carl von Linde solved this by stacking **two columns at different pressures** on top of each other, linked thermally by a single **main condenser-reboiler** *(Linde Engineering)*:

![[cryo-05-linde-double-column-asu.webp|650]]
*Fig. 5. (a) NIST-computed vapor-pressure curves of $\text{N}_2$, $\text{Ar}$, and $\text{O}_2$ illustrating the $3.74\ \text{K}$ thermal driving force across the condenser-reboiler. (b) Schematic of the Linde double-column air separation unit.*

1. **High-pressure (HP) lower column ($\approx 6.0\ \text{bar}$):** Purified air cooled near its dew point ($\sim 101\ \text{K}$) enters the bottom of the HP column. Rectification produces nearly pure gaseous $\text{N}_2$ at the top and **oxygen-enriched "rich liquid"** ($\approx 35\%$ to $40\%\ \text{O}_2$) in the sump.
2. **Main condenser-reboiler (thermal link):** Raising the HP column to $6.0\ \text{bar}$ elevates the saturation temperature of pure $\text{N}_2$ to **$96.38\ \text{K}$**, which is **$3.74\ \text{K}$ hotter** than boiling liquid $\text{O}_2$ at $1.3\ \text{bar}$ (**$92.64\ \text{K}$**). Heat flows naturally from condensing HP nitrogen into boiling LP liquid oxygen. Half of the condensed pure $\text{LN}_2$ returns as reflux to the HP column; the other half throttles across a JT valve to the top of the LP column.
3. **Low-pressure (LP) upper column ($\approx 1.3\ \text{bar}$):** Rich liquid from the HP sump throttles to $1.3\ \text{bar}$ and enters near the middle of the LP column, while pure $\text{LN}_2$ reflux enters at the very top. Pure gaseous nitrogen ($99.9\%$ to $99.999\%$) leaves the top at $79.5\ \text{K}$, and pure liquid or gaseous oxygen ($99.5\%+$) leaves the bottom sump at $92.6\ \text{K}$.
4. **Argon side-column (argon belly):** Because argon's boiling point ($87.30\ \text{K}$) sits right between $\text{N}_2$ ($77.35\ \text{K}$) and $\text{O}_2$ ($90.19\ \text{K}$), argon concentrates in a mid-lower zone of the LP column called the **argon belly** ($\approx 8\%$ to $12\%\ \text{Ar}$). A vapor side-draw feeds a tall structured-packing crude argon column to produce $99.999\%$ pure argon while boosting oxygen purity above $99.5\%$ *(Linde Engineering)*.

> [!tip] Quick fact
> - **Double-column pressure rule:** The lower column runs at **$\approx 5.5\text{–}6.0\ \text{bar}$** and the upper column at **$\approx 1.2\text{–}1.4\ \text{bar}$** specifically so that $T_{\text{sat,N}_2}(P_{\text{HP}}) > T_{\text{sat,O}_2}(P_{\text{LP}})$ by $2$ to $4\ \text{K}$ across the main condenser-reboiler.
> - **Minimum work of air separation:** Separating an ideal gas mixture isothermally at $T_0$ requires reversing the entropy of mixing:
>   $$w_{\text{sep,min}} = -R_u T_0 \sum_i y_i \ln y_i \quad (\text{kJ/kmol mixture})$$
>   For dry binary air ($21\%\ \text{O}_2$, $79\%\ \text{N}_2$ by mole) at $300\ \text{K}$, $w_{\text{sep,min}} = 1282\ \text{kJ/kmol air} = 44.4\ \text{kJ/kg air}$ ($191\ \text{kJ/kg O}_2$).

### 5.3 Cold-box insulation, metallurgy, and safety

Operating between $4\ \text{K}$ and $100\ \text{K}$ imposes mechanical and safety constraints absent in ordinary refrigeration *(Barron, Ch. 7, pp. 340–378; Timmerhaus & Flynn, Ch. 5)*:

- **Insulation hierarchy:** Large ASU cold boxes pack the steel casing around columns and brazed-aluminum heat exchangers with dry **expanded perlite** powder purged with dry nitrogen ($k_{\text{eff}} \approx 0.02\text{–}0.04\ \text{W/m}\cdot\text{K}$). Mobile $\text{LN}_2$/$\text{LOX}$ tanks use **evacuated perlite** ($< 10\ \text{Pa}$). Liquid hydrogen and liquid helium dewars require **multilayer insulation (MLI / superinsulation)** consisting of dozens of aluminized Mylar radiation shields separated by low-conductivity spacers inside a high vacuum ($< 10^{-3}\ \text{Pa}$) with an effective conductivity near $10^{-4}\ \text{W/m}\cdot\text{K}$.
- **Cold-box metallurgy (avoiding brittle fracture):** Plain carbon steel and ferritic alloys have a body-centered cubic (BCC) crystal structure that undergoes a sharp **ductile-to-brittle transition temperature (DBTT)** well above cryogenic temperatures and can fail in brittle fracture under impact. Cryogenic vessels and piping therefore use face-centered cubic (FCC) metals that remain ductile down to $4\ \text{K}$: **austenitic stainless steels** (AISI 304/304L, 316/316L), **aluminum alloys** (5083, 6061, brazed 3003 plate-fin cores), **9% nickel steel** (for LNG tanks), and copper/brass alloys.
- **Cryogenic safety hazards:**
  - **Pressure rupture from liquid expansion:** Trapping cryogenic liquid between two closed isolation valves without a pressure-relief device causes hydrostatic pressure to spike catastrophically as ambient heat warms the liquid (volume expands by **$708:1$ for $\text{LN}_2$** and **$877:1$ for $\text{LOX}$** from boiling liquid to $300\ \text{K}$ gas at $1\ \text{atm}$). Every isolated cryogenic pipe segment requires a thermal relief valve.
  - **Asphyxiation ($\text{LN}_2$/$\text{LAr}$) vs. fire enrichment ($\text{LOX}$):** Nitrogen and argon boil-off displace room oxygen silently without odor and pose a rapid asphyxiation hazard in confined spaces. Liquid oxygen leaks saturate clothing, asphalt, and lubricants and can cause normally non-combustible materials to ignite violently.

> [!example] Worked Example 5. Linde double-column ASU mass balance, thermal coupling, and minimum separation work
> A Linde double-column air separation unit processes $\dot{m}_{\text{air}} = 10.0\ \text{kg/s}$ of purified dry air (approximated as $23.20\%\ \text{O}_2$ and $76.80\%\ \text{N}_2$ by mass; $21.0\%\ \text{O}_2$ and $79.0\%\ \text{N}_2$ by mole, $M_{\text{air}} = 28.85\ \text{kg/kmol}$). The plant produces an oxygen stream at $99.50\%\ \text{O}_2$ by mass and a nitrogen stream at $99.90\%\ \text{N}_2$ ($0.10\%\ \text{O}_2$) by mass. The HP column runs at $6.0\ \text{bar}$ ($T_{\text{sat,N}_2} = 96.38\ \text{K}$) and the LP column at $1.3\ \text{bar}$ ($T_{\text{sat,O}_2} = 92.64\ \text{K}$). Determine (a) the condenser-reboiler temperature driving force $\Delta T$, (b) the product mass flow rates $\dot{m}_{\text{O}_2\text{,prod}}$ and $\dot{m}_{\text{N}_2\text{,prod}}$ and the fractional oxygen recovery, and (c) the minimum theoretical separation power $\dot{W}_{\text{sep,min}}$ at $T_0 = 300\ \text{K}$.
>
> **Basis.** Steady-state binary-air mass balance; ideal-gas mixture isothermal separation at $300\ \text{K}$; $R_u = 8.3145\ \text{kJ/kmol}\cdot\text{K}$.
>
> **Solution.**
> 1. **Condenser-reboiler driving temperature difference:**
>    $$\Delta T = T_{\text{sat,N}_2}(6.0\ \text{bar}) - T_{\text{sat,O}_2}(1.3\ \text{bar}) = 96.38\ \text{K} - 92.64\ \text{K} = 3.74\ \text{K}$$
>    Because $\Delta T > 0$, HP nitrogen condenses while transferring heat directly to boiling LP oxygen.
> 2. **Overall and oxygen component mass balances:**
>    $$\dot{m}_{\text{O}_2\text{,prod}} + \dot{m}_{\text{N}_2\text{,prod}} = \dot{m}_{\text{air}} = 10.0\ \text{kg/s}$$
>    $$(0.9950)\dot{m}_{\text{O}_2\text{,prod}} + (0.0010)\dot{m}_{\text{N}_2\text{,prod}} = (0.2320)(10.0\ \text{kg/s}) = 2.320\ \text{kg/s}$$
>    Substitute $\dot{m}_{\text{N}_2\text{,prod}} = 10.0 - \dot{m}_{\text{O}_2\text{,prod}}$:
>    $$\dot{m}_{\text{O}_2\text{,prod}} = \frac{10.0(0.2320 - 0.0010)}{0.9950 - 0.0010} = \frac{2.310}{0.9940} = 2.324\ \text{kg/s}$$
>    $$\dot{m}_{\text{N}_2\text{,prod}} = 10.0 - 2.324 = 7.676\ \text{kg/s}$$
>    Oxygen recovery:
>    $$\text{Recovery}_{\text{O}_2} = \frac{(0.9950)(2.324\ \text{kg/s})}{2.320\ \text{kg/s}} = 0.9967 \quad (99.67\%)$$
> 3. **Minimum isothermal work of separation at $300\ \text{K}$:**
>    $$w_{\text{sep,mol}} = -R_u T_0\left(y_{\text{O}_2}\ln y_{\text{O}_2} + y_{\text{N}_2}\ln y_{\text{N}_2}\right)$$
>    $$w_{\text{sep,mol}} = -(8.3145\ \text{kJ/kmol}\cdot\text{K})(300\ \text{K})\left[0.21\ln(0.21) + 0.79\ln(0.79)\right]$$
>    $$w_{\text{sep,mol}} = -(2494.35)(-0.32774 - 0.18622) = 1282.0\ \text{kJ/kmol air}$$
>    Convert to per kg air and total power for $10.0\ \text{kg/s}$:
>    $$w_{\text{sep,air}} = \frac{1282.0\ \text{kJ/kmol}}{28.85\ \text{kg/kmol}} = 44.44\ \text{kJ/kg air}$$
>    $$\dot{W}_{\text{sep,min}} = (10.0\ \text{kg/s})(44.44\ \text{kJ/kg}) = 444.4\ \text{kW}$$
>
> > [!success] Answer
> > (a) $\Delta T = 3.74\ \text{K}$; (b) $\dot{m}_{\text{O}_2\text{,prod}} = 2.324\ \text{kg/s}$, $\dot{m}_{\text{N}_2\text{,prod}} = 7.676\ \text{kg/s}$, $\text{O}_2$ recovery $= 99.67\%$; (c) $\dot{W}_{\text{sep,min}} = 444.4\ \text{kW}$ ($44.4\ \text{kJ/kg air}$).

---

## 6. Self-checks

> [!question]- 1. Why a simple Linde-Hampson unit fails on hydrogen at room temperature
> An engineer feeds $300\ \text{K}$ hydrogen at $20\ \text{MPa}$ directly into a simple Linde-Hampson liquefier with no precooling. What happens across the JT valve, and what hardware change fixes it?
> > [!success]- Answer
> > Hydrogen has a maximum inversion temperature of $202\ \text{K}$, so at $300\ \text{K}$ its Joule-Thomson coefficient is negative ($\mu_{JT} < 0$) and throttling **warms** the gas (by $+7.2\ \text{K}$ at $20\ \text{MPa}$). To liquefy hydrogen, it must either be **pre-cooled below $202\ \text{K}$** (typically with a liquid-nitrogen bath at $77\ \text{K}$) or expanded through a **work-producing expander** (Claude/Collins cycle), which cools at any temperature.

> [!question]- 2. Ideal liquefaction work vs. Carnot cooling at the boiling point
> Why is the ideal minimum work of liquefying nitrogen ($769\ \text{kJ/kg}$) much smaller than the Carnot refrigerator work ($1247\ \text{kJ/kg}$) needed to reject the same enthalpy $(h_1 - h_f)$ at $77.35\ \text{K}$?
> > [!success]- Answer
> > A Carnot refrigerator at $77.35\ \text{K}$ lifts every kilojoule of sensible heat from $77.35\ \text{K}$ up to $300\ \text{K}$. A reversible liquefier removes sensible heat incrementally at each temperature between $300\ \text{K}$ and $77.35\ \text{K}$, so only the latent heat $h_{fg}$ is rejected at the lowest temperature $77.35\ \text{K}$.

> [!question]- 3. Heat-exchanger effectiveness penalty in Linde-Hampson systems
> Why does a $5\%$ drop in counterflow heat-exchanger effectiveness ($\varepsilon = 1.00 \to 0.95$) cut a simple Linde-Hampson liquefier's yield by roughly $35\%$?
> > [!success]- Answer
> > The ideal yield numerator $(h_1 - h_2)$ is small ($32.1\ \text{kJ/kg}$ for $\text{N}_2$ at $20\ \text{MPa}$), while the total gas enthalpy span $(h_1 - h_g)$ is large ($234.0\ \text{kJ/kg}$). A $5\%$ warm-end loss subtracts $0.05 \times 234.0 = 11.7\ \text{kJ/kg}$ directly from the $32.1\ \text{kJ/kg}$ numerator and removes more than a third of the liquid yield.

> [!question]- 4. Why the Claude cycle still keeps a JT valve
> If an expander produces far more cooling and higher efficiency than a throttling valve, why does a Claude liquefier still send the cold stream $(1 - x)\dot{m}$ through a JT valve instead of expanding $100\%$ of the gas through the turbine into the separator?
> > [!success]- Answer
> > High-speed liquid droplets formed inside a turboexpander erode rotor blades rapidly, and liquid washes away lubricant in reciprocating expanders. Keeping the expander exhaust in the dry vapor region ($T_e > T_{\text{nbp}}$) and performing the final two-phase flash across a static JT valve protects the expander mechanically.

> [!question]- 5. Thermal coupling in the Linde double column
> Why must the lower (HP) column of a Linde double-column air separation plant run near $6\ \text{bar}$ while the upper (LP) column runs near $1.3\ \text{bar}$?
> > [!success]- Answer
> > At equal pressure, nitrogen boils at a lower temperature than oxygen ($77.35\ \text{K}$ vs. $90.19\ \text{K}$ at $1\ \text{atm}$), so condensing nitrogen cannot boil liquid oxygen. Raising the HP column to $6\ \text{bar}$ lifts nitrogen's condensation temperature to $96.38\ \text{K}$ and establishes a $+3.74\ \text{K}$ driving difference above oxygen boiling at $1.3\ \text{bar}$ ($92.64\ \text{K}$) across the shared condenser-reboiler.

> [!question]- 6. Material selection for cryogenic pressure vessels
> Why is plain carbon steel unacceptable for a liquid-nitrogen storage tank ($77\ \text{K}$), whereas AISI 304 stainless steel and 5083 aluminum alloy are standard?
> > [!success]- Answer
> > Carbon steel has a BCC lattice with a sharp ductile-to-brittle transition well above $77\ \text{K}$ and risks sudden brittle fracture under shock or thermal stress. Austenitic stainless steel (304/316) and aluminum alloys have an FCC crystal structure with no DBTT and retain high impact toughness down to $4.2\ \text{K}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

**Pattern 1. Ideal liquefaction work and Figure of Merit (FOM)**
- **Spot it:** "minimum work to liquefy", "ideal liquefaction", "Figure of Merit", ambient $(T_0, h_1, s_1)$ and saturated liquid $(h_f, s_f)$.
- **3-Minute Steps:** 1) Confirm $T_0$ is in **Kelvin**. 2) Compute $w_{\min} = T_0(s_1 - s_f) - (h_1 - h_f)$. 3) If actual $w_L$ is given, compute $\text{FOM} = w_{\min} / w_L$.
- **Traps & conventions:** Watch the sign of $h_f$ (NIST nitrogen tables set $h_f < 0$ at $1\ \text{atm}$, so subtracting a negative $h_f$ increases $h_1 - h_f$). Do not confuse $w_{\min}$ with $q / \text{COP}_{\text{Carnot}}$.
- **Sanity check:** For nitrogen/air from $300\ \text{K}$, $w_{\min} \approx 750\text{–}770\ \text{kJ/kg}$ ($0.21\ \text{kWh/kg}$); $\text{FOM}$ must always satisfy $0 < \text{FOM} < 1$.

**Pattern 2. Joule-Thomson inversion and throttling check**
- **Spot it:** "Joule-Thomson", "throttling", "inversion temperature", "ideal gas", "warms or cools".
- **3-Minute Steps:** 1) Check if ideal gas ($\mu_{JT} = 0$, $\Delta T = 0$). 2) Compare $T_{\text{in}}$ against $T_{\text{inv,max}}$: if $T_{\text{in}} > T_{\text{inv,max}}$ ($\text{H}_2, \text{He}, \text{Ne}$ at $300\ \text{K}$), gas **warms** ($\mu_{JT} < 0$). 3) For numerical throttling, set $h_{\text{out}} = h_{\text{in}}$ and read $T_{\text{out}}$ (or quality $x_{\text{vap}} = (h_{\text{out}} - h_f)/h_{fg}$ if $h_f < h_{\text{out}} < h_g$).
- **Traps & conventions:** Remember $dP < 0$ across a valve, so positive $\mu_{JT}$ corresponds to **cooling**.
- **Sanity check:** Throttling always increases entropy ($s_{\text{out}} > s_{\text{in}}$) and never changes enthalpy ($h_{\text{out}} = h_{\text{in}}$).

**Pattern 3. Simple Linde-Hampson yield and work**
- **Spot it:** "Linde-Hampson", "liquid yield", "counterflow heat exchanger", "isothermal compressor", discharge pressure $P_2$.
- **3-Minute Steps:** 1) For $\varepsilon = 1$, $y = (h_1 - h_2)/(h_1 - h_f)$. 2) If $\varepsilon < 1$, first compute $h_5 = h_1 - (1 - \varepsilon)(h_1 - h_g)$, then $y = (h_5 - h_2)/(h_5 - h_f)$. 3) Compute $w_c = T_1(s_1 - s_2) - (h_1 - h_2)$ and $w_L = w_c / y$.
- **Traps & conventions:** Do not forget to divide $w_c$ by $y$ to get work **per unit mass liquefied** ($w_L$ is typically $10\times$ to $15\times$ larger than $w_c$).
- **Sanity check:** For nitrogen/air at $300\ \text{K}$ and $20\ \text{MPa}$, $y \approx 7\%$–$8\%$ and $\text{FOM} \approx 12\%$.

**Pattern 4. Claude cycle yield and net work**
- **Spot it:** "Claude", "expander", "bypass fraction $x$", "isentropic efficiency $\eta_e$".
- **3-Minute Steps:** 1) Find actual expander exit $h_e = h_3 - \eta_e(h_3 - h_{e,s})$. 2) Compute $y = [(h_1 - h_2) + x(h_3 - h_e)] / (h_1 - h_f)$. 3) Compute $w_c = T_1(s_1 - s_2) - (h_1 - h_2)$ and $w_e = x(h_3 - h_e)$. 4) Compute $w_L = (w_c - w_e)/y$ (recovered) or $w_c/y$ (not recovered).
- **Traps & conventions:** Always multiply $(h_3 - h_e)$ by the **bypass fraction $x$** in both the yield equation and the expander work term.
- **Sanity check:** Claude yield ($15\%$–$25\%$) is $2\times$–$3\times$ higher than simple Linde-Hampson, and $w_L$ is roughly $4\times$–$5\times$ smaller.

**Pattern 5. ASU mass balance and minimum separation work**
- **Spot it:** "air separation", "double column", "oxygen purity", "nitrogen recovery", "minimum separation work".
- **3-Minute Steps:** 1) Write total mass balance ($\dot{m}_P + \dot{m}_W = \dot{m}_{\text{air}}$) and $\text{O}_2$ component balance ($w_P \dot{m}_P + w_W \dot{m}_W = w_{\text{in}}\dot{m}_{\text{air}}$). 2) Solve $\dot{m}_P = \dot{m}_{\text{air}}(w_{\text{in}} - w_W)/(w_P - w_W)$. 3) For minimum work, use mole fractions $y_i$ in $w_{\text{sep,min}} = -R_u T_0 \sum y_i \ln y_i$ and divide by $M_{\text{air}}$ for $\text{kJ/kg air}$.
- **Traps & conventions:** Never plug mass fractions into $-R_u T_0 \sum y_i \ln y_i$ (must use **mole fractions**), and never mix mole fractions with mass flow rates in the component balance without converting via $M_i$.
- **Sanity check:** For $23.2\%$ mass $\text{O}_2$ in air, pure $\text{O}_2$ product flow cannot exceed $0.232 \dot{m}_{\text{air}}$ (unless purity $< 100\%$); $w_{\text{sep,min}} \approx 44\ \text{kJ/kg air}$ at $300\ \text{K}$.

---

## Appendix A. Formula sheet

| Category | Formula | Symbols and Units |
|---|---|---|
| Ideal liquefaction work | $w_{\min} = T_0(s_1 - s_f) - (h_1 - h_f)$ | $T_0$ ($\text{K}$); $h$ ($\text{kJ/kg}$); $s$ ($\text{kJ/kg}\cdot\text{K}$) |
| Figure of Merit | $\text{FOM} = \dfrac{w_{\min}}{w_L}$ | Dimensionless ($0 < \text{FOM} < 1$) |
| Joule-Thomson coefficient | $\mu_{JT} = \left(\dfrac{\partial T}{\partial P}\right)_h = \dfrac{1}{c_p}\left[T\left(\dfrac{\partial v}{\partial T}\right)_P - v\right]$ | $\mu_{JT}$ ($\text{K/MPa}$); $c_p$ ($\text{kJ/kg}\cdot\text{K}$); $v$ ($\text{m}^3/\text{kg}$) |
| Simple Linde-Hampson yield ($\varepsilon = 1$) | $y = \dfrac{h_1 - h_2}{h_1 - h_f}$ | $y = \dot{m}_f / \dot{m}$ (dimensionless) |
| Finite-HX warm return enthalpy | $h_5 = h_1 - (1 - \varepsilon)(h_1 - h_g)$ | $\varepsilon$ (HX effectiveness, $0$ to $1$) |
| Simple Linde-Hampson yield ($\varepsilon < 1$, $q_L$) | $y = \dfrac{(h_1 - h_2) - (1 - \varepsilon)(h_1 - h_g) - q_L}{(h_1 - h_f) - (1 - \varepsilon)(h_1 - h_g)}$ | $q_L$ (heat leak per unit $\dot{m}$, $\text{kJ/kg}$) |
| Reversible isothermal compression | $w_c = T_1(s_1 - s_2) - (h_1 - h_2)$ | $w_c$ ($\text{kJ/kg compressed}$) |
| Specific liquefaction work (L-H) | $w_L = \dfrac{w_c}{y}$ | $w_L$ ($\text{kJ/kg liquefied}$) |
| Claude expander exit enthalpy | $h_e = h_3 - \eta_e(h_3 - h_{e,s})$ | $\eta_e$ (expander isentropic efficiency) |
| Claude liquid yield ($\varepsilon = 1$) | $y = \dfrac{h_1 - h_2}{h_1 - h_f} + x\,\dfrac{h_3 - h_e}{h_1 - h_f}$ | $x = \dot{m}_e / \dot{m}$ (bypass fraction) |
| Claude work per kg liquid | $w_L = \dfrac{w_c - x(h_3 - h_e)}{y}$ (recovered) or $\dfrac{w_c}{y}$ (unrecovered) | $w_L$ ($\text{kJ/kg liquefied}$) |
| Ideal gas separation work | $w_{\text{sep,min}} = -R_u T_0 \sum_i y_i \ln y_i$ | $R_u = 8.3145\ \text{kJ/kmol}\cdot\text{K}$; $y_i$ (mole fraction) |

---

## Appendix B. Board traps

1. **Celsius vs. Kelvin in $w_{\min}$ and $w_c$:** Always convert $T_0$ and $T_1$ to **Kelvin** ($+273.15$) before multiplying by $(s_1 - s_f)$ or $(s_1 - s_2)$.
2. **Negative reference enthalpies in NIST tables:** Modern NIST/CoolProp tables often set $h = 0$ at the normal boiling point or a reference state where $h_f < 0$ (for nitrogen, $h_f = -122.02\ \text{kJ/kg}$). Keep the minus sign intact so $h_1 - h_f = 311.19 - (-122.02) = 433.21\ \text{kJ/kg}$.
3. **Ideal gas throttling error:** Assuming an ideal gas in a Linde-Hampson problem makes $h_2 = h_1$ and $y = 0$. Real-gas enthalpy tables or charts are mandatory.
4. **Sign of $\mu_{JT}$:** Because $dP < 0$ across a throttling valve, **$\mu_{JT} > 0$ means cooling** and **$\mu_{JT} < 0$ means warming**.
5. **Forgetting to pre-cool $\text{H}_2$, $\text{Ne}$, and $\text{He}$:** All three have $T_{\text{inv,max}} < 300\ \text{K}$ ($202\ \text{K}$, $260\ \text{K}$, $43\ \text{K}$) and warm up if throttled from room temperature.
6. **Confusing $w_c$ (per kg compressed) with $w_L$ (per kg liquefied):** In a $7.4\%$ yield Linde-Hampson unit, $w_L = w_c / y$ is **$13.5\times$ larger** than $w_c$. Always check the denominator requested by the problem.
7. **Omitting the bypass fraction $x$ in the Claude cycle:** Only the fraction $x\dot{m}$ passes through the expander, so both the yield boost and the recovered work carry the factor $x$.
8. **Mixing up boiling order in air separation:** From coldest (most volatile, top of column) to warmest (least volatile, bottom sump), the order is **$\text{N}_2$ ($77.35\ \text{K}$) $<$ $\text{Ar}$ ($87.30\ \text{K}$) $<$ $\text{O}_2$ ($90.19\ \text{K}$)**. Nitrogen rises to the top; oxygen collects at the bottom.
9. **Assuming HP and LP columns share one pressure:** The Linde double column works **only** because the lower HP column runs near $6\ \text{bar}$ and the upper LP column near $1.3\ \text{bar}$, reversing the $\text{N}_2$/$\text{O}_2$ saturation temperature order across the condenser-reboiler.
10. **Using mass fractions in the entropy-of-mixing work equation:** $w_{\text{sep,min}} = -R_u T_0 \sum y_i \ln y_i$ requires **mole fractions** ($0.21$ and $0.79$ for binary air), not mass fractions ($0.232$ and $0.768$).
11. **Cryogenic material selection trap:** Carbon steel is brittle at cryogenic temperatures due to its BCC ductile-to-brittle transition; FCC austenitic stainless steels (304/316) and aluminum alloys remain ductile down to $4\ \text{K}$.

---

## Appendix C. Source index

### Authoritative references

| Source | Coverage | Pack section |
|---|---|---|
| Barron, *Cryogenic Systems*, 2nd ed. (1985), Ch. 1–2 | Cryogenic range, fluid properties, inversion curves, insulation, metallurgy | 1, 2, 5.3 |
| Barron, *Cryogenic Systems*, 2nd ed. (1985), Ch. 3 | Ideal liquefaction work, FOM, Linde-Hampson, pre-cooled, dual-pressure, Claude, Heylandt, Kapitza, Collins cycles | 1.2, 3, 4 |
| Barron, *Cryogenic Systems*, 2nd ed. (1985), Ch. 4 | Air separation, minimum work of separation, Linde single and double columns | 5 |
| Timmerhaus & Flynn, *Cryogenic Process Engineering* (1989), Ch. 1–5 | Cryogenic thermodynamics, expander cycles, insulation systems, safety | 1, 2, 4, 5.3 |
| Cengel & Boles, *Thermodynamics: An Engineering Approach*, Ch. 11 | Gas liquefaction overview, Joule-Thomson coefficient, Linde-Hampson fundamentals | 2, 3 |
| Linde Engineering, *Air Separation Plants: History and Technological Progress* | PPU molecular sieves, double-column pressures ($6\ \text{bar}$ / $1.3\ \text{bar}$), argon belly and crude argon column | 5.1, 5.2 |
| NIST / Span-Wagner Equations of State (CoolProp) | Exact real-gas properties for Table 1, Examples 1–5, and Figures 1–5 | 1–5 |

### Figure inventory

| Figure | File | Section | Data / drawing basis |
|---|---|---|---|
| Fig. 1 | `cryo-01-ideal-liquefaction-ts.webp` | 1.2 | Nitrogen $T$–$s$ diagram and ideal liquefaction path computed from NIST Span-Wagner EOS |
| Fig. 2 | `cryo-02-jt-inversion-curve.webp` | 2 | Nitrogen $T$–$P$ Joule-Thomson inversion curve ($\mu_{JT} = 0$) and isenthalps computed from NIST EOS |
| Fig. 3 | `cryo-03-linde-hampson-cycle.webp` | 3.1 | Simple Linde-Hampson schematic plus NIST-computed $y$ and $w_L$ vs. $P_2$ ($\varepsilon = 1.00, 0.95$) |
| Fig. 4 | `cryo-04-claude-cycle.webp` | 4.1 | Claude cycle schematic plus NIST-computed nitrogen $T$–$s$ path for Example 4 ($4\ \text{MPa}$, $\eta_e = 80\%$) |
| Fig. 5 | `cryo-05-linde-double-column-asu.webp` | 5.2 | NIST vapor-pressure curves ($\text{N}_2, \text{Ar}, \text{O}_2$) showing $3.74\ \text{K}$ pinch plus Linde double-column schematic |
