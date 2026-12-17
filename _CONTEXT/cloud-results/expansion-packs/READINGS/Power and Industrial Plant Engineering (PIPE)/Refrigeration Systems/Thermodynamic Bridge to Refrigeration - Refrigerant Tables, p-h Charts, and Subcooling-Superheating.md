---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Refrigeration Systems
topic: Vapor-compression cycle
subtopic: Cycle modifications
semester: 3rd Year - 2nd Semester
board-subject: PIPE
status: unread
concepts:
  - pressure-enthalpy diagram
  - refrigerant property tables
  - IIR vs ASHRAE reference state
  - Clausius-Clapeyron saturation slope
  - isenthalpic throttling and flash gas
  - liquid subcooling
  - suction vapor superheating
  - useful vs non-useful superheating
  - liquid-suction heat exchanger
  - evaporating and condensing temperature effects
sources:
  - C. P. Arora, Refrigeration and Air Conditioning, 3rd ed., Ch. 1, Ch. 3, Appendix B
  - Y. A. Cengel and M. A. Boles, Thermodynamics: An Engineering Approach, 8th ed., Ch. 3, Ch. 11, Ch. 12
  - ASHRAE Handbook - Fundamentals (IIR and ASHRAE reference-state conventions)
  - PIPE Reviewer Lesson Day 9 - Refrigeration, Airconditioning, Cooling Tower and Dryer
tags:
  - pipe
  - refrigeration-systems
  - vapor-compression-cycle
  - thermodynamics-bridge
  - ph-diagram
  - subcooling-superheating
needs:
  - "[[Properties of Pure Compressible Substances]]"
  - "[[Thermodynamic Property Relations]]"
  - "[[Refrigeration and Heat Pump Cycles]]"
---

# Thermodynamic Bridge to Refrigeration: Refrigerant Tables, p-h Charts, and Subcooling-Superheating

> [!abstract] Overview
> This pack bridges general thermodynamics into applied refrigeration analysis. It explains why refrigeration engineers work on a $\log P$-$h$ chart instead of a $T$-$s$ diagram, how to read saturated and superheated refrigerant tables without falling into the IIR-versus-ASHRAE reference-state trap, why throttling produces flash gas, and how liquid subcooling, suction superheating, liquid-suction heat exchangers, and operating pressure shifts change capacity, power per ton, and COP.

**Sources.** C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (McGraw-Hill, 2009), Ch. 1 (Sec. 1.14), Ch. 3 (Sec. 3.5), and Appendix B (Tables B.7.1, B.7.2, B.9.1, B.9.2); Y. A. Cengel and M. A. Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (McGraw-Hill, 2015), Ch. 3, Ch. 11, and Ch. 12; ASHRAE Handbook: Fundamentals (IIR and ASHRAE reference-state conventions); PIPE Reviewer Lesson Day 9 (*Refrigeration, Airconditioning, Cooling Tower and Dryer*).

**How to read this pack.** Work through Sections 1 to 3 first if you have only used steam tables and $T$-$s$ diagrams before. Sections 4 to 8 build the full vapor-compression modifications step by step using verified R-134a and R-717 (ammonia) numbers from Arora Appendix B. Every worked example shows the exact table values and interpolation steps so you can check your own arithmetic. Use the Board-Exam Solving Guide and Appendix B for fast exam review.

**Assumed background.** You should already know how to read two-phase quality and saturation tables from [[Properties of Pure Compressible Substances]], how the Clapeyron equation and the Joule-Thomson coefficient work from [[Thermodynamic Property Relations]], and how the ideal vapor-compression cycle is defined from [[Refrigeration and Heat Pump Cycles]]. Hardware sizing (compressor bore-stroke, condenser cooling water, and ice-plant loads) is covered in [[Vapor Compression Refrigeration]], while refrigerant numbering, safety groups, and environmental protocols follow in [[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols]].

---

## 1. Why refrigeration moves from T-s to log p-h

In power-plant thermodynamics, the $T$-$s$ diagram is the primary map because the area under a reversible heat-transfer curve equals $\int T\,ds = q$. In a refrigeration plant, however, two practical facts make $T$-$s$ awkward for day-to-day work. First, every major component (evaporator, compressor, condenser, and expansion valve) is a steady-flow device whose energy transfer is an enthalpy difference $\Delta h$, not an area. Second, a refrigeration technician reads high-side and low-side pressure gauges directly, whereas entropy cannot be measured with a gauge.

Plotting pressure $P$ on the vertical axis and specific enthalpy $h$ on the horizontal axis solves both problems at once. Evaporator cooling ($q_L$), compressor work ($w_c$), and condenser heat rejection ($q_H$) all become horizontal line segments whose lengths you can read straight off the $h$-axis. Constant-pressure heat exchange in the evaporator and condenser becomes a horizontal line, and isenthalpic throttling across the expansion valve becomes a vertical drop.

![[ref-bridge-01-ts-vs-ph-geometry.webp|480]]
*Fig. 1. The same ideal R-134a cycle ($-10^\circ\text{C}$ evaporating, $40^\circ\text{C}$ condensing) plotted on (a) $T$-$s$ coordinates, where heat transfers appear as areas, and (b) $\log P$-$h$ coordinates, where $q_L$, $w_c$, and $q_H$ appear directly as horizontal lengths (Arora, pp. 879-881; Day 9, slides 12-19).*

Why is the vertical axis logarithmic ($\log_{10} P$) rather than linear? Saturation pressure rises exponentially with temperature according to the Clausius-Clapeyron relation. For R-134a, the pressure at $-40^\circ\text{C}$ is $0.512\text{ bar}$, at $40^\circ\text{C}$ it is $10.17\text{ bar}$, and at the critical point ($101.06^\circ\text{C}$) it is $40.59\text{ bar}$. On a linear $P$-axis, the entire low-temperature evaporator region below $2\text{ bar}$ would be crushed into the bottom 5% of the page. A logarithmic pressure axis spreads low-pressure lines cleanly and turns equal pressure ratios ($P_2/P_1$) into equal vertical distances.

> [!tip] Quick fact
> On a $\log P$-$h$ chart, isobars are horizontal, isenthalps are vertical, and **isentropes flatten as suction temperature increases**. Because $(\partial P/\partial h)_s = 1/v$, warmer vapor has a larger specific volume $v$, so every bar of pressure rise requires more enthalpy change $\Delta h$.

The thermodynamic property relations from [[Thermodynamic Property Relations]] dictate the exact geometry of every family of lines on the $\log P$-$h$ chart:

> [!info] Property line geometry on the $\log P$-$h$ plane
> - **Isobars ($P = \text{const}$):** horizontal straight lines. Ideal evaporation and condensation follow isobars.
> - **Isenthalps ($h = \text{const}$):** vertical straight lines. Ideal throttling ($3\to 4$) drops straight down.
> - **Isotherms ($T = \text{const}$):** nearly vertical in the subcooled-liquid region (since liquid enthalpy depends almost entirely on temperature), horizontal across the two-phase dome (since $T$ and $P$ are locked together during phase change), and curving downward to the right in the superheated-vapor region, approaching vertical at low pressure where the vapor behaves like an ideal gas with $h = h(T)$.
> - **Isentropes ($s = \text{const}$):** start from the fundamental relation $dh = T\,ds + v\,dP$. At constant entropy ($ds = 0$),
> $$\left(\frac{\partial P}{\partial h}\right)_s = \frac{1}{v} \qquad \Longrightarrow \qquad \left(\frac{\partial (\ln P)}{\partial h}\right)_s = \frac{1}{Pv}$$
> Because $v$ increases as temperature rises at a fixed pressure, the slope $(\partial P/\partial h)_s$ decreases. Isentropes fan out and become **flatter** toward the right of the superheated region. This single geometric fact explains why superheating suction vapor always increases specific compressor work $w_c$.
> - **Isochores ($v = \text{const}$):** slope upward to the right in the superheated region, flatter than isentropes.
> - **Constant-quality lines ($x = \text{const}$):** fan out inside the two-phase dome from the critical point, and divide each horizontal isobar by the lever rule $x = (h - h_f)/(h_g - h_f)$.

> [!example] Worked Example 1. Verifying Clapeyron and isentrope slopes on R-134a
> Using Arora Table B.9.1 for saturated R-134a at $0^\circ\text{C}$, verify the Clapeyron saturation slope $dP_{\text{sat}}/dT$ against the tabulated pressure difference between $-2^\circ\text{C}$ and $+2^\circ\text{C}$. Then compare the isentrope slope $(\partial P/\partial h)_s$ at $2.0\text{ bar}$ between $-10^\circ\text{C}$ ($v = 0.0999\text{ m}^3/\text{kg}$) and $+20^\circ\text{C}$ ($v = 0.1142\text{ m}^3/\text{kg}$).
>
> **1. Tabulated data at $0^\circ\text{C}$ ($273.15\text{ K}$).** From Arora Table B.9.1: $P_{\text{sat}}(-2^\circ\text{C}) = 272.17\text{ kPa}$, $P_{\text{sat}}(+2^\circ\text{C}) = 314.62\text{ kPa}$, $h_f = 200.00\text{ kJ/kg}$, $h_g = 398.60\text{ kJ/kg}$, $\rho_f = 1294.8\text{ kg/m}^3$, and $v_g = 0.06931\text{ m}^3/\text{kg}$.
>
> **2. Numerical saturation slope.**
> $$\frac{\Delta P_{\text{sat}}}{\Delta T} = \frac{314.62 - 272.17}{2 - (-2)} = 10.612\ \text{kPa/K}$$
>
> **3. Clapeyron equation check.** With $h_{fg} = 398.60 - 200.00 = 198.60\text{ kJ/kg}$, $v_f = 1/1294.8 = 0.000772\text{ m}^3/\text{kg}$, and $v_{fg} = 0.06931 - 0.00077 = 0.06854\text{ m}^3/\text{kg}$:
> $$\frac{dP_{\text{sat}}}{dT} = \frac{h_{fg}}{T\,v_{fg}} = \frac{198.60}{273.15 \times 0.06854} = 10.608\ \text{kPa/K}$$
> The Clapeyron value agrees with the table finite difference to $0.04\%$.
>
> **4. Isentrope slope flattening.** At $2.0\text{ bar}$ and $-10^\circ\text{C}$, $(\partial P/\partial h)_s = 1/0.0999 = 10.01\text{ kPa/(kJ/kg)}$. Warming the suction vapor by $30\text{ K}$ to $+20^\circ\text{C}$ raises $v$ to $0.1142\text{ m}^3/\text{kg}$, which lowers the slope to $1/0.1142 = 8.76\text{ kPa/(kJ/kg)}$ (a $12.5\%$ flattening).
>
> > [!success] Answer
> > $dP_{\text{sat}}/dT = 10.61\text{ kPa/K}$ (Clapeyron matches table within $0.04\%$); heating suction vapor from $-10^\circ\text{C}$ to $+20^\circ\text{C}$ at $2.0\text{ bar}$ flattens the isentrope by **$12.5\%$**.

## 2. Reading refrigerant tables and reconciling reference states

Every thermodynamic property table assigns an arbitrary zero (or offset) to enthalpy and entropy at a chosen reference state, because only differences $\Delta h$ and $\Delta s$ enter energy and entropy balances. For water and steam, every major textbook agrees on the triple-point liquid datum ($u_f = 0, s_f = 0$ at $0.01^\circ\text{C}$). For refrigerants, two different reference conventions exist side by side in textbooks, wall charts, and Philippine board review materials.

| Convention | Reference State | Assigned $h_f$ | Assigned $s_f$ | Where You Encounter It |
|---|---|---|---|---|
| **IIR (International Institute of Refrigeration)** | Saturated liquid at $0^\circ\text{C}$ | $200.00\text{ kJ/kg}$ | $1.0000\text{ kJ/(kg}\cdot\text{K)}$ | C. P. Arora Appendix B, ASHRAE Handbook SI tables, modern SI $p$-$h$ charts |
| **ASHRAE / Cengel** | Saturated liquid at $-40^\circ\text{C}$ ($-40^\circ\text{F}$) | $0.00\text{ kJ/kg}$ | $0.0000\text{ kJ/(kg}\cdot\text{K)}$ | Cengel & Boles Tables A-11 to A-13, CoolProp ASHRAE basis, US Customary tables |

Why did the IIR pick $200\text{ kJ/kg}$ and $1.000\text{ kJ/(kg}\cdot\text{K)}$ at $0^\circ\text{C}$? Refrigerants routinely operate down to $-40^\circ\text{C}$ or $-60^\circ\text{C}$. Adding a $200\text{ kJ/kg}$ offset at $0^\circ\text{C}$ keeps liquid enthalpies positive across normal refrigeration temperatures so engineers do not drop minus signs during hand calculations. Notice in Arora Table B.7.1 (p. 875) for ammonia that $h_f$ only turns negative below $-45^\circ\text{C}$ (see Arora, pp. 28-29, for reference-state enthalpy construction).

![[ref-bridge-02-ph-chart-isolines.webp|480]]
*Fig. 2. R-134a $\log P$-$h$ chart skeleton plotted from Arora Table B.9.1 and B.9.2, showing isotherms, isentropes, isochores, constant-quality lines, the critical point ($101.06^\circ\text{C}$, $40.59\text{ bar}$), and both the IIR (bottom) and ASHRAE (top) enthalpy scales shifted by $148.14\text{ kJ/kg}$.*

> [!tip] Quick fact
> Any single-table cycle calculation gives the exact same $q_L$, $w_c$, $q_H$, and COP under IIR or ASHRAE datums. Mixing one state from an IIR table with another state from an ASHRAE table injects a **constant offset error** ($148.14\text{ kJ/kg}$ for R-134a) that destroys the answer.

Three practical lookup rules cover every refrigerant table problem:

1. **Saturated liquid and vapor states:** If the problem specifies evaporating or condensing temperature ($T_e$, $T_c$), enter the temperature-indexed saturation table to read $P_{\text{sat}}, h_f, h_g, s_f, s_g, v_g$. If it specifies pressure, enter the pressure-indexed table or interpolate between bracketing temperatures.
2. **Compressed (subcooled) liquid states:** Refrigerant appendices almost never print compressed-liquid tables. Because liquids are nearly incompressible, use the saturated-liquid approximation at the actual temperature $T$:
   $$h(T, P) \approx h_f(T) \qquad \text{or, with pressure correction,} \qquad h(T, P) \approx h_f(T) + v_f(T)\,[P - P_{\text{sat}}(T)]$$
   The $v_f \Delta P$ correction is typically under $0.2\text{ kJ/kg}$ (less than $0.1\%$ of $h_f$), so $h \approx h_f(T)$ is standard in both textbooks and board exams.
3. **Superheated discharge states ($P_2, s_2 = s_1$):** Enter the superheated-vapor table at the condenser pressure $P_2$ and locate the two temperature rows whose entropies bracket $s_1$. Linearly interpolate $h_2$ and $T_2$. If $P_2$ falls between two tabulated pressure blocks (such as $10.166\text{ bar}$ between $10.0\text{ bar}$ and $12.0\text{ bar}$), perform **double interpolation**: interpolate $h$ at $s_1$ inside each bracketing pressure block first, then interpolate linearly between the two pressures.

> [!example] Worked Example 2. Reconciling IIR and ASHRAE datums on the $-10^\circ\text{C}$ / $40^\circ\text{C}$ R-134a cycle
> In [[Refrigeration and Heat Pump Cycles]] (Worked Example 5, ASHRAE datum), an ideal R-134a cycle between $-10^\circ\text{C}$ ($2.006\text{ bar}$) and $40^\circ\text{C}$ ($10.166\text{ bar}$) has $h_1 = 244.52\text{ kJ/kg}$, $h_3 = 108.27\text{ kJ/kg}$, and $\text{COP}_R = 4.03$. Recompute this cycle using Arora's IIR tables (Tables B.9.1 and B.9.2), show the exact datum shift, and compute the error caused by mixing $h_1$ from Arora with $h_3$ from Cengel.
>
> **1. Saturation states (Arora Table B.9.1, IIR datum).**
> - State 1 (sat. vapor at $-10^\circ\text{C}$): $P_1 = 2.006\text{ bar}$, $h_1 = 392.66\text{ kJ/kg}$, $s_1 = 1.7334\text{ kJ/(kg}\cdot\text{K)}$.
> - State 3 (sat. liquid at $40^\circ\text{C}$): $P_3 = 10.166\text{ bar}$, $h_3 = h_4 = 256.41\text{ kJ/kg}$.
> - Datum offset at $-40^\circ\text{C}$ in Table B.9.1: $h_f(-40^\circ\text{C}) = 148.14\text{ kJ/kg}$, $s_f(-40^\circ\text{C}) = 0.7956\text{ kJ/(kg}\cdot\text{K)}$.
> - Check against Cengel/ASHRAE: $392.66 - 148.14 = 244.52\text{ kJ/kg}$ and $256.41 - 148.14 = 108.27\text{ kJ/kg}$ (exact match to $0.01\text{ kJ/kg}$).
>
> **2. State 2 by double interpolation in Arora Table B.9.2 ($P_2 = 10.166\text{ bar}$, $s_2 = 1.7334$).**
> - At $10.0\text{ bar}$: $T = 40^\circ\text{C}$ gives $h = 419.99, s = 1.7139$; $T = 50^\circ\text{C}$ gives $h = 430.91, s = 1.7482$.
>   $$f_{10} = \frac{1.7334 - 1.7139}{1.7482 - 1.7139} = 0.5685 \implies h_{10} = 419.99 + 0.5685(430.91 - 419.99) = 426.20\ \text{kJ/kg}$$
> - At $12.0\text{ bar}$: $T = 50^\circ\text{C}$ gives $h = 426.51, s = 1.7226$; $T = 60^\circ\text{C}$ gives $h = 437.83, s = 1.7571$.
>   $$f_{12} = \frac{1.7334 - 1.7226}{1.7571 - 1.7226} = 0.3130 \implies h_{12} = 426.51 + 0.3130(437.83 - 426.51) = 430.05\ \text{kJ/kg}$$
> - Interpolate in pressure to $10.166\text{ bar}$ ($f_P = (10.166 - 10.0)/(12.0 - 10.0) = 0.0830$):
>   $$h_2 = 426.20 + 0.0830(430.05 - 426.20) = 426.52\ \text{kJ/kg} \quad (T_2 = 46.30^\circ\text{C})$$
>   Shifted to ASHRAE: $426.52 - 148.14 = 278.38\text{ kJ/kg}$ (within $0.04\text{ kJ/kg}$ of the CoolProp value $278.34$).
>
> **3. Cycle performance (both datums) and the mixing error.**
> - Consistent IIR or ASHRAE: $q_L = 392.66 - 256.41 = 136.25\text{ kJ/kg}$, $w_c = 426.52 - 392.66 = 33.86\text{ kJ/kg}$, $\text{COP}_R = 136.25/33.86 = 4.024$.
> - Mixed tables ($h_{1,\text{IIR}} - h_{3,\text{ASHRAE}}$): $392.66 - 108.27 = 284.39\text{ kJ/kg}$, an error of $+148.14\text{ kJ/kg}$ ($+108.7\%$).
>
> > [!success] Answer
> > Both datums yield **$q_L = 136.25\text{ kJ/kg}$**, **$w_c = 33.86\text{ kJ/kg}$**, and **$\text{COP}_R = 4.024$**. Mixing IIR and ASHRAE values inflates $q_L$ by **$+148.14\text{ kJ/kg}$** ($+108.7\%$).

> [!example] Worked Example 3. Testing the compressed-liquid approximation for subcooled R-134a
> Liquid R-134a leaves a condenser subcooled to $T_{3'} = 34^\circ\text{C}$ at $P = 10.166\text{ bar}$ ($1.0166\text{ MPa}$). Evaluate the enthalpy using $h \approx h_f(34^\circ\text{C})$ and quantify the size of the $v_f(P - P_{\text{sat}})$ pressure correction.
>
> **1. Data at $34^\circ\text{C}$ (Arora Table B.9.1).** $P_{\text{sat}} = 0.86263\text{ MPa}$, $\rho_f = 1171.6\text{ kg/m}^3$, $h_f = 247.54\text{ kJ/kg}$.
>
> **2. Pressure correction term.** With $v_f = 1/1171.6 = 8.535 \times 10^{-4}\text{ m}^3/\text{kg}$ and $\Delta P = (1.0166 - 0.86263)\times 10^3 = 153.97\text{ kPa}$:
> $$v_f(P - P_{\text{sat}}) = (8.535 \times 10^{-4})(153.97) = 0.131\ \text{kJ/kg}$$
>
> **3. Relative error.** $0.131 / 247.54 = 0.053\%$, so $h_{3'} = 247.54\text{ kJ/kg}$ is accurate to within $0.13\text{ kJ/kg}$ without needing a compressed-liquid table.
>
> > [!success] Answer
> > **$h_{3'} \approx h_f(34^\circ\text{C}) = 247.54\text{ kJ/kg}$**; the omitted $v_f\Delta P$ correction is only **$0.13\text{ kJ/kg}$** ($0.05\%$).

## 3. Isenthalpic throttling, flash gas, and why expansion valves replace turbines

Between the condenser outlet (state 3) and the evaporator inlet (state 4), the refrigerant must drop from high pressure $P_c$ to low pressure $P_e$. In principle, an isentropic expansion turbine could recover shaft work while cooling the fluid. In practice, almost every vapor-compression system uses a simple **throttling device** (thermostatic expansion valve, electronic expansion valve, or capillary tube).

Applying the steady-flow energy equation to an adiabatic, zero-work restriction with negligible kinetic and potential energy changes gives (Day 9, slide 18)

$$h_4 = h_3$$

Because the liquid enters at $T_3 = T_c$ (far above the evaporator saturation temperature $T_e$) and its enthalpy cannot leave the control volume, the refrigerant must cool itself internally. As pressure falls below $P_{\text{sat}}(T_3)$, a fraction of the liquid spontaneously boils inside the valve. That vapor absorbs latent heat from the remaining liquid and cools the mixture down to $T_4 = T_e$. The vapor formed during throttling is called **flash gas**.

![[ref-bridge-03-throttling-flash-gas.webp|480]]
*Fig. 3. (a) Zoomed $\log P$-$h$ view of throttling ($3\to 4$) for R-134a from $40^\circ\text{C}$ to $-10^\circ\text{C}$, showing the lever-rule split between flash gas $x_4$ and useful liquid $1 - x_4$, plus how $6^\circ\text{C}$ of subcooling shrinks $x_4$. (b) Flash-gas comparison between R-134a and R-717 (ammonia).*

> [!info] Flash-gas quality and throttling loss
> At evaporator pressure $P_e$, state 4 lies in the two-phase dome with enthalpy $h_4 = h_3 = h_{f4} + x_4 h_{fg4}$. Solving for the mass fraction of flash gas gives
> $$x_4 = \frac{h_3 - h_{f4}}{h_{fg4}} = \frac{h_4 - h_{f4}}{h_{g4} - h_{f4}}$$
> Only the remaining liquid fraction $(1 - x_4)$ evaporates inside the evaporator to absorb heat from the cooled space. For a saturated vapor exit ($h_1 = h_{g4}$), the refrigerating effect is
> $$q_L = h_1 - h_4 = (1 - x_4)\,h_{fg4}$$
> The entropy generated by throttling irreversibility is $s_{\text{gen},3\text{--}4} = s_4 - s_3 > 0$, where $s_4 = s_{f4} + x_4(s_{g4} - s_{f4})$.

> [!tip] Quick fact
> Flash gas performs **zero cooling** in the evaporator, yet it occupies coil volume, adds pressure drop, and must be compressed back to $P_c$. A refrigerant with a large latent heat $h_{fg}$ relative to its liquid specific heat $c_{p,f}$ (like ammonia) flashes far less than a low-$h_{fg}$ halocarbon (like R-134a).

Why do engineers accept throttling loss instead of installing an expansion turbine? The reversible work of expanding a liquid scales with $\int v\,dP$. Because liquid specific volume $v_f$ is tiny (roughly $0.00085\text{ m}^3/\text{kg}$ for R-134a, over $100$ times smaller than vapor $v_g$), the shaft work recoverable from a two-phase liquid expander is small, whereas a turbine handling flashing two-phase liquid-vapor flow suffers erosion, cost, and mechanical complexity. Two-phase expanders appear only in specialized transcritical $\text{CO}_2$ (R-744) plants where the throttling loss is unusually severe.

> [!example] Worked Example 4. Flash-gas fraction and throttling irreversibility: R-134a vs. R-717 (ammonia)
> Compare the flash-gas percentage $x_4$, useful liquid fraction $(1 - x_4)$, and entropy generation $s_4 - s_3$ when saturated liquid at $40^\circ\text{C}$ is throttled to $-10^\circ\text{C}$ for (a) R-134a (Arora Table B.9.1) and (b) R-717 ammonia (Arora Table B.7.1).
>
> **1. R-134a ($40^\circ\text{C} \to -10^\circ\text{C}$).**
> - At $40^\circ\text{C}$: $h_3 = 256.41\text{ kJ/kg}$, $s_3 = 1.1905\text{ kJ/(kg}\cdot\text{K)}$.
> - At $-10^\circ\text{C}$: $h_{f4} = 186.70$, $h_{g4} = 392.66$, $h_{fg4} = 205.96\text{ kJ/kg}$; $s_{f4} = 0.9506$, $s_{g4} = 1.7334\text{ kJ/(kg}\cdot\text{K)}$.
> $$x_4 = \frac{256.41 - 186.70}{205.96} = 0.3385 \quad (33.85\%\ \text{flash gas},\ 66.15\%\ \text{useful liquid})$$
> $$s_4 = 0.9506 + 0.3385(1.7334 - 0.9506) = 1.2155\ \text{kJ/(kg}\cdot\text{K)} \implies s_{\text{gen}} = 1.2155 - 1.1905 = 0.0250\ \text{kJ/(kg}\cdot\text{K)}$$
>
> **2. R-717 ammonia ($40^\circ\text{C} \to -10^\circ\text{C}$).**
> - At $40^\circ\text{C}$: $h_3 = 390.6\text{ kJ/kg}$, $s_3 = 1.6437\text{ kJ/(kg}\cdot\text{K)}$.
> - At $-10^\circ\text{C}$: $h_{f4} = 154.2$, $h_{g4} = 1450.2$, $h_{fg4} = 1296.0\text{ kJ/kg}$; $s_{f4} = 0.8296$, $s_{g4} = 5.7550\text{ kJ/(kg}\cdot\text{K)}$.
> $$x_4 = \frac{390.6 - 154.2}{1296.0} = 0.1824 \quad (18.24\%\ \text{flash gas},\ 81.76\%\ \text{useful liquid})$$
> $$s_4 = 0.8296 + 0.1824(5.7550 - 0.8296) = 1.7280\ \text{kJ/(kg}\cdot\text{K)} \implies s_{\text{gen}} = 1.7280 - 1.6437 = 0.0843\ \text{kJ/(kg}\cdot\text{K)}$$
>
> **3. Physical comparison.** Over one-third of R-134a flashes to useless vapor, compared to less than one-fifth for ammonia, because ammonia's latent heat ($1296\text{ kJ/kg}$) is more than six times R-134a's ($206\text{ kJ/kg}$).
>
> > [!success] Answer
> > **R-134a:** $x_4 = \mathbf{33.85\%}$ flash gas ($s_{\text{gen}} = 0.0250\text{ kJ/(kg}\cdot\text{K)}$). **R-717:** $x_4 = \mathbf{18.24\%}$ flash gas ($s_{\text{gen}} = 0.0843\text{ kJ/(kg}\cdot\text{K)}$).

## 4. Mapping the simple saturation cycle on the p-h chart

With the chart axes and throttling physics in place, the standard four-process simple saturation cycle maps onto the $\log P$-$h$ plane as a clean four-sided loop:

- **Process $1\to 2$ (Compressor):** Saturated vapor at $(P_e, T_e)$ is compressed isentropically ($s_2 = s_1$) to condenser pressure $P_c$ and reaches the superheated region at $T_2 > T_c$.
- **Process $2\to 3$ (Condenser):** Constant-pressure cooling at $P_c$: first desuperheating the vapor from $T_2$ to $T_c$, then condensing to saturated liquid at state 3.
- **Process $3\to 4$ (Expansion valve):** Vertical drop at constant enthalpy ($h_4 = h_3$) into the two-phase dome at $P_e$.
- **Process $4\to 1$ (Evaporator):** Constant-pressure boiling at $P_e$ back to saturated vapor at state 1.

In an actual plant, two major deviations deform this clean rectangle on the $\log P$-$h$ chart. First, compressor friction and internal irreversibilities push the discharge state to the right of the isentropic line ($s_{2a} > s_1$), quantified by the compressor isentropic efficiency $\eta_c$:

$$\eta_c = \frac{h_{2s} - h_1}{h_{2a} - h_1} \qquad \Longrightarrow \qquad h_{2a} = h_1 + \frac{h_{2s} - h_1}{\eta_c}$$

Second, frictional pressure drops in the evaporator coil, suction line, discharge line, and condenser tilt the horizontal isobars downward in the direction of flow, forcing the compressor to span a larger pressure ratio than $(P_c/P_e)_{\text{ideal}}$.

![[ref-bridge-04-simple-and-actual-cycle.webp|480]]
*Fig. 4. Ideal simple saturation cycle (solid navy) overlaid with an actual cycle ($\eta_c = 80\%$ and heat-exchanger pressure drops, dashed crimson) for R-134a between $-10^\circ\text{C}$ and $40^\circ\text{C}$.*

> [!info] Core performance metrics read directly from the $p$-$h$ chart
> - **Refrigerating effect (RE):** $q_L = h_1 - h_4$ (kJ/kg)
> - **Specific compressor work:** $w_c = h_2 - h_1$ (kJ/kg)
> - **Condenser heat rejection:** $q_H = h_2 - h_3 = q_L + w_c$ (kJ/kg)
> - **Coefficient of performance:** $\text{COP}_R = \dfrac{q_L}{w_c} = \dfrac{h_1 - h_4}{h_2 - h_1}$
> - **Mass flow rate:** $\dot m = \dfrac{\dot Q_L}{q_L}$ (kg/s); per ton of refrigeration ($1\text{ TR} = 3.516\text{ kW} = 211\text{ kJ/min}$ in PRC board convention, or $3.517\text{ kW}$ in ASHRAE):
> $$\frac{\dot m}{\text{TR}} = \frac{3.516}{q_L}\ \text{kg/(s}\cdot\text{TR)} = \frac{211}{q_L}\ \text{kg/(min}\cdot\text{TR)}$$
> - **Power per ton:** $\dfrac{\text{kW}}{\text{TR}} = \dfrac{3.516}{\text{COP}_R}$, $\quad \dfrac{\text{hp}}{\text{TR}} = \dfrac{4.715}{\text{COP}_R}$ (often rounded to $4.71/\text{COP}_R$ on board exams)
> - **Suction volume flow rate:** $\dot V_1 = \dot m\,v_1$ ($\text{m}^3/\text{s}$)

> [!tip] Quick fact
> Because $q_H = q_L + w_c$, every extra kilowatt of compressor inefficiency ($\eta_c < 1$) hits the plant twice: you pay for it on the electric meter, and the condenser must reject that extra heat as well.

> [!example] Worked Example 5. Ideal vs. actual 15 TR R-134a cycle ($\eta_c = 0.80$)
> A 15 TR R-134a refrigeration system operates between $-10^\circ\text{C}$ evaporating ($2.006\text{ bar}$) and $40^\circ\text{C}$ condensing ($10.166\text{ bar}$). Using the enthalpies from Worked Example 2 ($h_1 = 392.66$, $h_{2s} = 426.52$, $h_3 = h_4 = 256.41\text{ kJ/kg}$) and $v_1 = 0.09959\text{ m}^3/\text{kg}$, find the refrigerant mass flow rate, suction volume flow rate, and compare compressor power, condenser heat rejection, COP, and kW/TR for (a) an ideal compressor and (b) an actual compressor with $\eta_c = 0.80$. Use $1\text{ TR} = 3.516\text{ kW}$.
>
> **1. Cooling load, mass flow, and suction volume flow.**
> $$\dot Q_L = 15 \times 3.516 = 52.74\ \text{kW}, \qquad q_L = 392.66 - 256.41 = 136.25\ \text{kJ/kg}$$
> $$\dot m = \frac{52.74}{136.25} = 0.3871\ \text{kg/s} \quad \left(1.548\ \text{kg/(min}\cdot\text{TR)}\right)$$
> $$\dot V_1 = \dot m\,v_1 = 0.3871 \times 0.09959 = 0.03855\ \text{m}^3/\text{s} = 2.313\ \text{m}^3/\text{min}$$
>
> **2. Ideal compressor ($\eta_c = 1.00$).**
> $$w_{c,s} = 426.52 - 392.66 = 33.86\ \text{kJ/kg}, \qquad \dot W_s = 0.3871 \times 33.86 = 13.11\ \text{kW}$$
> $$\dot Q_{H,s} = 52.74 + 13.11 = 65.85\ \text{kW}, \qquad \text{COP}_s = \frac{136.25}{33.86} = 4.024, \qquad \frac{\text{kW}}{\text{TR}} = \frac{13.11}{15} = 0.874$$
>
> **3. Actual compressor ($\eta_c = 0.80$).**
> $$w_{c,a} = \frac{33.86}{0.80} = 42.32\ \text{kJ/kg}, \qquad h_{2a} = 392.66 + 42.32 = 434.98\ \text{kJ/kg}$$
> $$\dot W_a = 0.3871 \times 42.32 = 16.38\ \text{kW}, \qquad \dot Q_{H,a} = 52.74 + 16.38 = 69.12\ \text{kW}$$
> $$\text{COP}_a = \frac{136.25}{42.32} = 3.219 \quad (= 0.80 \times 4.024), \qquad \frac{\text{kW}}{\text{TR}} = \frac{16.38}{15} = 1.092$$
>
> > [!success] Answer
> > $\dot m = \mathbf{0.3871\text{ kg/s}}$, $\dot V_1 = \mathbf{2.313\text{ m}^3/\text{min}}$. **Ideal:** $\dot W = 13.11\text{ kW}$, $\dot Q_H = 65.85\text{ kW}$, $\text{COP} = 4.024$, $0.874\text{ kW/TR}$. **Actual ($\eta_c = 0.80$):** $\dot W = \mathbf{16.38\text{ kW}}$, $\dot Q_H = \mathbf{69.12\text{ kW}}$, $\text{COP} = \mathbf{3.219}$, $\mathbf{1.092\text{ kW/TR}}$.

## 5. Liquid subcooling: why every degree below condensing temperature pays off

If liquid refrigerant leaves the condenser at saturation temperature $T_3 = T_c$, any small pressure drop in the liquid line or vertical rise to an upper-floor expansion valve causes bubbles to form ahead of the valve (**liquid-line flashing**), which starves the expansion valve and cuts capacity. Cooling the liquid below $T_c$ to a subcooled state $T_{3'} = T_c - \Delta T_{\text{sub}}$ eliminates liquid-line flashing and simultaneously improves every thermodynamic metric of the cycle.

On the $\log P$-$h$ chart, subcooling moves state 3 horizontally to the left into the compressed-liquid region ($3\to 3'$). Throttling then drops vertically from $3'$ to $4'$ and lands closer to the saturated-liquid line than state 4 did. Notice what happens to the compression line $1\to 2$: **nothing**. State 1 and state 2 do not move at all.

![[ref-bridge-05-subcooling-ph-ts.webp|480]]
*Fig. 5. Liquid subcooling by $6^\circ\text{C}$ ($40^\circ\text{C}\to 34^\circ\text{C}$) on R-134a shown on (a) $\log P$-$h$ and (b) $T$-$s$. The refrigerating effect grows by $\Delta q_L = h_3 - h_{3'} = 8.87\text{ kJ/kg}$ while compressor work $w_c$ stays unchanged.*

> [!info] Complete thermodynamic impact of external liquid subcooling
> Cooling liquid from $T_3 = T_c$ to $T_{3'} = T_c - \Delta T_{\text{sub}}$ at constant $P_c$ (using extra condenser surface or cool condenser-inlet water):
> - **Enthalpy entering evaporator:** drops from $h_3$ to $h_{4'} = h_{3'} \approx h_f(T_{3'}) \approx h_3 - c_{p,f}\,\Delta T_{\text{sub}}$
> - **Flash-gas fraction $x_{4'}$:** strictly **decreases**
> - **Refrigerating effect $q_L = h_1 - h_{4'}$:** strictly **increases** by $\Delta q_L \approx c_{p,f}\,\Delta T_{\text{sub}}$
> - **Specific compressor work $w_c = h_2 - h_1$:** **unchanged**
> - **Suction specific volume $v_1$:** **unchanged**
> - **Mass flow per ton and volume flow per ton:** strictly **decrease**
> - **Power per ton ($\text{kW/TR}$, $\text{hp/TR}$):** strictly **decreases**
> - **COP:** strictly **increases** for **every** refrigerant:
> $$\text{COP}_{\text{sub}} = \frac{h_1 - h_{4'}}{h_2 - h_1} = \text{COP}_{\text{base}} \left(1 + \frac{h_3 - h_{3'}}{h_1 - h_4}\right)$$

> [!tip] Quick fact
> Liquid subcooling improves COP for **every** refrigerant without exception, because it adds to the numerator ($q_L$) while leaving the denominator ($w_c$) untouched. The percentage gain per degree of subcooling is larger for halocarbons (R-134a, ~1.1%/K) than for ammonia (R-717, ~0.46%/K) because ammonia's baseline $q_L$ is much larger relative to $c_{p,f}$.

One practical caution from Arora (Sec. 3.5.4, pp. 108-109) is worth remembering for plant design: if you route cooling water through a separate subcooler *in series* before the condenser, the water enters the condenser warmer, which raises condensing temperature $T_c$ and $P_c$ and can cancel the gain of subcooling. That is why practical condensers usually achieve $3\text{--}8^\circ\text{C}$ of subcooling inside the bottom flooded tubes of a slightly oversized condenser rather than using a series external subcooler.

> [!example] Worked Example 6. Quantifying $6^\circ\text{C}$ of liquid subcooling on R-134a vs. R-717 (ammonia)
> Both an R-134a cycle and an R-717 ammonia cycle operate between $-10^\circ\text{C}$ evaporating and $40^\circ\text{C}$ condensing. Subcool the liquid leaving the condenser by $6^\circ\text{C}$ (to $34^\circ\text{C}$) at constant $P_c$. Compare the new refrigerating effect, flash-gas percentage, and COP gain for both refrigerants.
>
> **1. R-134a (Arora Table B.9.1).**
> - Baseline (Worked Example 2): $h_1 = 392.66$, $h_3 = 256.41$, $q_L = 136.25$, $w_c = 33.86\text{ kJ/kg}$, $x_4 = 33.85\%$, $\text{COP} = 4.024$.
> - Subcooled to $34^\circ\text{C}$: $h_{3'} = h_{4'} \approx h_f(34^\circ\text{C}) = 247.54\text{ kJ/kg}$.
> - New refrigerating effect: $q_L' = 392.66 - 247.54 = 145.12\text{ kJ/kg}$ ($+8.87\text{ kJ/kg}$, or **$+6.51\%$**).
> - New flash gas: $x_{4'} = (247.54 - 186.70)/205.96 = 0.2954$ (**$29.54\%$**, down from $33.85\%$).
> - New COP: $\text{COP}' = 145.12 / 33.86 = \mathbf{4.286}$ ($+6.51\%$). For the 15 TR plant in Worked Example 5, $\dot m$ drops from $0.3871$ to $0.3634\text{ kg/s}$.
>
> **2. R-717 ammonia (Arora Table B.7.1 & B.7.2).**
> - Baseline ($-10^\circ\text{C}$ to $40^\circ\text{C}$): $h_1 = 1450.2$, $s_1 = 5.7550$, $h_3 = 390.6\text{ kJ/kg}$. At $15.54\text{ bar}$ ($40^\circ\text{C}$ sat.), interpolating Table B.7.2 between $90^\circ\text{C}$ ($h = 1640, s = 5.601$) and $140^\circ\text{C}$ ($h = 1770, s = 5.935$) gives $h_2 = 1699.9\text{ kJ/kg}$ ($T_2 = 113.1^\circ\text{C}$). Thus $q_L = 1059.6\text{ kJ/kg}$, $w_c = 249.7\text{ kJ/kg}$, $x_4 = 18.24\%$, $\text{COP} = 4.243$.
> - Subcooled to $34^\circ\text{C}$: $h_{3'} \approx h_f(34^\circ\text{C}) = 361.2\text{ kJ/kg}$.
> - New refrigerating effect: $q_L' = 1450.2 - 361.2 = 1089.0\text{ kJ/kg}$ ($+29.4\text{ kJ/kg}$, or **$+2.77\%$**).
> - New flash gas: $x_{4'} = (361.2 - 154.2)/1296.0 = 0.1597$ (**$15.97\%$**, down from $18.24\%$).
> - New COP: $\text{COP}' = 1089.0 / 249.7 = \mathbf{4.361}$ ($+2.77\%$).
>
> > [!success] Answer
> > $6^\circ\text{C}$ of subcooling raises **R-134a** COP from $4.024$ to **$4.286$ ($+6.51\%$)** and cuts flash gas to $29.54\%$; it raises **R-717** COP from $4.243$ to **$4.361$ ($+2.77\%$)** and cuts flash gas to $15.97\%$.

## 6. Suction vapor superheating: useful cooling vs. parasitic heat gain

Real refrigeration plants almost never run with saturated vapor at the compressor suction port. Engineers intentionally maintain $4\text{--}10^\circ\text{C}$ of suction superheat for two mechanical reasons: it guarantees that no liquid droplets enter the compressor cylinders (preventing **liquid slugging** and valve breakage), and it gives the sensing bulb of a thermostatic expansion valve (TXV) a measurable temperature signal above $T_e$.

Thermodynamically, superheating behaves differently from subcooling (Arora, Sec. 3.5.3, pp. 107-108). On the $\log P$-$h$ chart, heating the suction vapor from state 1 to state $1'$ moves the start of compression to the right. Because isentropes flatten as temperature increases (Section 1), the new compression line $1'\to 2'$ spans a wider horizontal distance than $1\to 2$:

$$w_{c}' = h_{2'} - h_{1'} > h_2 - h_1 = w_c$$

At the same time, discharge temperature $T_{2'}$ rises sharply (stressing compressor lubricating oil), and suction specific volume $v_{1'}$ increases (so each cubic meter swept by the compressor holds less refrigerant mass).

Whether COP goes up or down depends on **where the superheating heat comes from** and **which refrigerant is in the loop**:

| Superheating Type | Where Heat Enters | Effect on $q_L$ | Effect on $w_c$ | Effect on $v_1$ & $T_2$ | Net Effect on COP |
|---|---|---|---|---|---|
| **Useful superheating** | Inside the evaporator / cooled space | Increases ($h_{1'} - h_4$) | Increases ($h_{2'} - h_{1'}$) | Both increase | **Fluid-dependent:** slight **increase** for R-134a (and R-12); **decrease** for R-717 (ammonia) and R-22 |
| **Non-useful (parasitic) superheating** | Uninsulated suction line outside the cooled space | **Unchanged** ($h_1 - h_4$) | Increases ($h_{2'} - h_{1'}$) | Both increase | Strictly **decreases** for **every** refrigerant |

![[ref-bridge-06-superheating-comparison.webp|480]]
*Fig. 6. (a) Suction superheating ($+10^\circ\text{C}$) on R-134a between $2.0\text{ bar}$ and $10.0\text{ bar}$, showing the flatter isentrope $1'\to 2'$ and higher discharge temperature. (b) Percent change in COP relative to the saturated cycle for useful versus parasitic superheating on R-134a and R-717.*

> [!tip] Quick fact
> **Board-exam convention flag:** Some older Philippine ME board review answer keys state flatly that "superheating increases COP," a holdover from R-12 useful-superheat rules. In actual thermodynamics, **parasitic** suction-line superheat always lowers COP, and even **useful** superheat lowers COP for ammonia (R-717) and R-22 while raising it slightly for R-134a. Always check whether the problem specifies useful cooling, suction-line heat gain, or a specific refrigerant.

Why do R-134a and ammonia respond oppositely to useful superheating? Compare the fractional gain in refrigerating effect, $\Delta q_L / q_L$, against the fractional rise in compressor work, $\Delta w_c / w_c$:

$$\text{COP}' = \frac{q_L + \Delta q_L}{w_c + \Delta w_c} > \text{COP} \quad \Longleftrightarrow \quad \frac{\Delta q_L}{q_L} > \frac{\Delta w_c}{w_c}$$

R-134a has a relatively small latent heat $h_{fg}$ and a high vapor specific heat relative to $q_L$, so $+10\text{ K}$ of useful superheat adds $+6.2\%$ to $q_L$ while isentrope flattening adds only $+5.2\%$ to $w_c$; the net COP rises by $+0.93\%$. Ammonia has a much larger latent heat ($1296\text{ kJ/kg}$), so $+20\text{ K}$ of useful superheat adds only $+4.5\%$ to $q_L$ while its steeper adiabatic exponent ($\gamma \approx 1.31$) pushes $w_c$ up by $+6.8\%$; the net COP drops by $-2.08\%$ and discharge temperature climbs to $138^\circ\text{C}$.

> [!example] Worked Example 7. Useful vs. parasitic suction superheating on R-134a and R-717
> Compare the effect of suction superheating on $q_L$, $w_c$, $T_2$, $v_1$, and COP for:
> (a) R-134a between $2.0\text{ bar}$ ($t_{\text{sat}} = -10.07^\circ\text{C}$) and $10.0\text{ bar}$ ($t_{\text{sat}} = 39.39^\circ\text{C}$) superheated to $0^\circ\text{C}$ ($\approx +10\text{ K}$ superheat), using Arora Table B.9.1 and B.9.2;
> (b) R-717 ammonia between $-10^\circ\text{C}$ ($2.91\text{ bar}$) and $40^\circ\text{C}$ ($15.54\text{ bar}$) superheated by $+20\text{ K}$ to $+10^\circ\text{C}$, using Arora Table B.7.1 and B.7.2.
>
> **1. R-134a baseline ($2.0\text{ bar} \to 10.0\text{ bar}$).**
> - From Table B.9.1/B.9.2: $h_1 = 392.71$, $s_1 = 1.7337$, $v_1 \approx 0.0999\text{ m}^3/\text{kg}$, $h_3 = h_f(39.39^\circ\text{C}) = 255.50\text{ kJ/kg}$.
> - Isentropic discharge at $10.0\text{ bar}$ ($s = 1.7337$ between $40^\circ\text{C}$ and $50^\circ\text{C}$): $h_2 = 426.29\text{ kJ/kg}$ ($T_2 = 45.8^\circ\text{C}$).
> - $q_L = 392.71 - 255.50 = 137.21\text{ kJ/kg}$, $w_c = 426.29 - 392.71 = 33.58\text{ kJ/kg}$, $\text{COP} = 4.086$.
>
> **2. R-134a with $+10\text{ K}$ superheat ($T_{1'} = 0^\circ\text{C}$ at $2.0\text{ bar}$).**
> - From Table B.9.2 directly: $h_{1'} = 401.21\text{ kJ/kg}$, $s_{1'} = 1.7654$, $v_{1'} = 0.1048\text{ m}^3/\text{kg}$ ($+4.9\%$).
> - Isentropic discharge at $10.0\text{ bar}$ ($s = 1.7654$ between $50^\circ\text{C}$ [$430.91, 1.7482$] and $60^\circ\text{C}$ [$441.56, 1.7807$]):
>   $$h_{2'} = 430.91 + \frac{1.7654 - 1.7482}{1.7807 - 1.7482}(441.56 - 430.91) = 436.55\ \text{kJ/kg} \quad (T_{2'} = 55.3^\circ\text{C})$$
> - Specific work rises to $w_c' = 436.55 - 401.21 = 35.34\text{ kJ/kg}$ ($+5.22\%$).
> - **Useful superheat:** $q_L' = 401.21 - 255.50 = 145.71\text{ kJ/kg}$ ($+6.19\%$), so $\text{COP}' = 145.71/35.34 = \mathbf{4.123}$ (**$+0.93\%$**).
> - **Parasitic superheat:** $q_L = 137.21\text{ kJ/kg}$ (unchanged), so $\text{COP}' = 137.21/35.34 = \mathbf{3.883}$ (**$-4.96\%$**).
>
> **3. R-717 ammonia with $+20\text{ K}$ superheat ($-10^\circ\text{C} \to +10^\circ\text{C}$ at $2.91\text{ bar}$, condensing at $40^\circ\text{C}$).**
> - Baseline (Worked Example 6): $q_L = 1059.6$, $w_c = 249.7\text{ kJ/kg}$, $T_2 = 113.1^\circ\text{C}$, $\text{COP} = 4.243$.
> - Interpolating Table B.7.2 at $-10^\circ\text{C}$ sat. ($0\text{ K}$ to $+50\text{ K}$ superheat) for $+20\text{ K}$: $h_{1'} = 1498.1\text{ kJ/kg}$, $s_{1'} = 5.9214$, $v_{1'} = 0.462\text{ m}^3/\text{kg}$ ($+10.8\%$).
> - Isentropic discharge at $15.54\text{ bar}$ ($s = 5.9214$ between $90^\circ\text{C}$ and $140^\circ\text{C}$): $h_{2'} = 1764.7\text{ kJ/kg}$ ($T_{2'} = 138.0^\circ\text{C}$).
> - Specific work rises to $w_c' = 1764.7 - 1498.1 = 266.6\text{ kJ/kg}$ ($+6.75\%$).
> - **Useful superheat:** $q_L' = 1498.1 - 390.6 = 1107.5\text{ kJ/kg}$ ($+4.52\%$), so $\text{COP}' = 1107.5/266.6 = \mathbf{4.154}$ (**$-2.08\%$**).
> - **Parasitic superheat:** $q_L = 1059.6\text{ kJ/kg}$, so $\text{COP}' = 1059.6/266.6 = \mathbf{3.975}$ (**$-6.32\%$**).
>
> > [!success] Answer
> > **R-134a ($+10\text{ K}$):** useful superheat nudges COP up **$+0.93\%$** ($4.086\to 4.123$), whereas parasitic superheat cuts COP by **$-4.96\%$** ($3.883$). **R-717 ($+20\text{ K}$):** useful superheat drops COP by **$-2.08\%$** ($4.243\to 4.154$) and parasitic drops it **$-6.32\%$** ($3.975$), while discharge temperature jumps from $113.1^\circ\text{C}$ to **$138.0^\circ\text{C}$**.

## 7. Liquid-suction heat exchanger (LSHX): coupled subcooling and superheating

A **liquid-suction heat exchanger (LSHX)**, also called a liquid-vapor regenerative heat exchanger (Arora, Sec. 3.5.5, pp. 109-111), pairs subcooling and superheating in a single compact shell. Warm high-pressure liquid leaving the condenser (state 3) flows countercurrent against cold low-pressure vapor leaving the evaporator (state 1). Heat leaves the liquid (subcooling it to $3'$) and enters the vapor (superheating it to $1'$).

Because the same refrigerant mass flow $\dot m$ passes through both sides of an adiabatic LSHX, the steady-flow first-law balance requires equal enthalpy changes on both streams:

$$h_3 - h_{3'} = h_{1'} - h_1 \qquad \Longrightarrow \qquad c_{p,f}(T_3 - T_{3'}) \approx c_{p,v}(T_{1'} - T_1)$$

Notice the temperature ratio that follows immediately from that balance. For almost every refrigerant, liquid specific heat $c_{p,f}$ is larger than vapor specific heat $c_{p,v}$ (for R-134a, $c_{p,f} \approx 1.49\text{ kJ/(kg}\cdot\text{K)}$ versus $c_{p,v} \approx 0.85\text{ kJ/(kg}\cdot\text{K)}$). Therefore, the degrees of superheat gained by the vapor are **always larger** than the degrees of subcooling gained by the liquid:

$$\Delta T_{\text{subcool}} = \frac{c_{p,v}}{c_{p,f}}\,\Delta T_{\text{superheat}} < \Delta T_{\text{superheat}}$$

![[ref-bridge-07-lshx-ph.webp|480]]
*Fig. 7. Liquid-suction heat exchanger cycle on $\log P$-$h$ for R-134a ($2.0\text{ bar} / 10.0\text{ bar}$), where equal enthalpy bars ($8.50\text{ kJ/kg}$) produce $5.8\text{ K}$ of liquid subcooling and $10.1\text{ K}$ of vapor superheating (Arora, p. 110).*

> [!tip] Quick fact
> An LSHX gives the same refrigerating effect $q_L = h_1 - h_{4'}$ as useful evaporator superheating ($h_{1'} - h_4$), because $h_1 - h_{4'} = h_1 - (h_3 - (h_{1'} - h_1)) = h_{1'} - h_3$. Its engineering advantage is **where** the heat transfer happens: the entire evaporator stays filled with cold boiling two-phase refrigerant at $T_e$ (higher heat-transfer coefficient and lower mean coil temperature), while liquid-line flashing and compressor slugging are both prevented.

Whether an LSHX pays off depends on the working fluid:
- **Use on R-134a, R-404A, and low-$h_{fg}$ halocarbons:** COP improves slightly (or stays flat), flash gas drops, expansion-valve stability improves, and discharge temperatures remain safely below oil-breakdown limits.
- **Avoid on R-717 (ammonia):** Ammonia already runs hot at discharge ($> 110^\circ\text{C}$ in single-stage operation), and its COP drops with superheating. Adding an LSHX on an ammonia plant pushes discharge temperatures toward compressor-oil coking limits while hurting efficiency.

> [!example] Worked Example 8. Energy balance on an R-134a liquid-suction heat exchanger
> An R-134a system operates at $P_e = 2.0\text{ bar}$ ($t_{\text{sat}} = -10.07^\circ\text{C}$) and $P_c = 10.0\text{ bar}$ ($t_{\text{sat}} = 39.39^\circ\text{C}$) with an adiabatic LSHX. Saturated vapor enters the LSHX at $h_1 = 392.71\text{ kJ/kg}$ and leaves superheated to $0^\circ\text{C}$ ($h_{1'} = 401.21\text{ kJ/kg}$). Saturated liquid enters the LSHX at $h_3 = 255.50\text{ kJ/kg}$. Find the subcooled liquid temperature $T_{3'}$, the new flash-gas fraction $x_{4'}$, and the cycle COP.
>
> **1. Heat exchanged per kilogram.**
> $$q_{\text{hx}} = h_{1'} - h_1 = 401.21 - 392.71 = 8.50\ \text{kJ/kg}$$
>
> **2. Subcooled liquid enthalpy and temperature.**
> $$h_{3'} = h_3 - q_{\text{hx}} = 255.50 - 8.50 = 247.00\ \text{kJ/kg}$$
> From Arora Table B.9.1: $h_f(32^\circ\text{C}) = 244.62$ and $h_f(34^\circ\text{C}) = 247.54\text{ kJ/kg}$. Interpolating:
> $$T_{3'} = 32 + \frac{247.00 - 244.62}{247.54 - 244.62}(2) = 33.63^\circ\text{C}$$
> Thus $10.07\text{ K}$ of vapor superheating produces only $39.39 - 33.63 = \mathbf{5.76\text{ K}}$ of liquid subcooling.
>
> **3. Flash gas and COP.** At $2.0\text{ bar}$ ($h_{f4} \approx 186.61$, $h_{g4} = 392.71$, $h_{fg4} = 206.10\text{ kJ/kg}$):
> $$x_{4'} = \frac{247.00 - 186.61}{206.10} = 0.2930 \quad (29.30\%,\ \text{down from } 33.43\%)$$
> With $q_L = h_1 - h_{4'} = 392.71 - 247.00 = 145.71\text{ kJ/kg}$ and $w_c = 35.34\text{ kJ/kg}$ (from Worked Example 7):
> $$\text{COP}_{\text{LSHX}} = \frac{145.71}{35.34} = \mathbf{4.123} \quad (+0.93\%\ \text{over baseline } 4.086)$$
>
> > [!success] Answer
> > $T_{3'} = \mathbf{33.63^\circ\text{C}}$ ($5.76\text{ K}$ subcooling for $10.07\text{ K}$ superheating), flash gas drops from $33.43\%$ to **$29.30\%$**, and $\text{COP} = \mathbf{4.123}$ ($+0.93\%$).

## 8. Operating pressure shifts: lowering evaporating temperature vs. raising condensing temperature

Real refrigeration systems rarely stay at their catalog design temperatures. Frost buildup on an evaporator coil or a clogged air filter forces the evaporator temperature $T_e$ downward. Dirty condenser fins, scaled condenser tubes, or hot afternoon ambient air force the condensing temperature $T_c$ upward. Both shifts widen the vertical span on the $\log P$-$h$ chart, raise the pressure ratio $P_c/P_e$, and lower COP, but they affect **compressor cooling capacity** very differently (Arora, Sec. 3.5.1-3.5.2, pp. 105-107).

![[ref-bridge-08-temp-shift-sensitivity.webp|480]]
*Fig. 8. Sensitivity of cooling capacity, COP, and suction specific volume for a fixed-displacement R-134a compressor when lowering $T_e$ by $10^\circ\text{C}$ versus raising $T_c$ by $10^\circ\text{C}$ (data from Arora Table B.9.1 and B.9.2, pp. 879-881).*

| Shift on $\log P$-$h$ | Pressure Ratio $P_c/P_e$ | Refrigerating Effect $q_L$ | Specific Work $w_c$ | Suction Specific Volume $v_1$ | Capacity of a Fixed-Displacement Compressor $\dot Q_L = (\dot V_1 / v_1) q_L$ |
|---|---|---|---|---|---|
| **Lower $T_e$ (fixed $T_c$)** | Increases sharply | Decreases slightly | Increases sharply | **Increases sharply** (exponential via Clapeyron) | **Plummets** (hit by both rising $v_1$ and falling $q_L$, plus falling $\eta_v$) |
| **Raise $T_c$ (fixed $T_e$)** | Increases | Decreases (more flash gas) | Increases | **Unchanged** (ideal $\eta_v$ drops only modestly with $P_c/P_e$) | Decreases moderately (driven mainly by smaller $q_L$) |

> [!tip] Quick fact
> For a fixed-displacement compressor, **lowering $T_e$ by $10^\circ\text{C}$ destroys roughly three times as much cooling capacity as raising $T_c$ by $10^\circ\text{C}$** ($-35.5\%$ vs. $-11.2\%$ on R-134a), even though both cut COP by about $23\text{--}24\%$. The culprit is suction specific volume $v_1$, which jumps $+48\%$ when $T_e$ drops from $-10^\circ\text{C}$ to $-20^\circ\text{C}$.

This rapid drop in suction density ($\rho_1 = 1/v_1$) and rise in pressure ratio set the practical limit of single-stage vapor compression. Once $P_c/P_e$ exceeds roughly $8\text{--}10$ (deep-freezing applications below $-25^\circ\text{C}$), volumetric efficiency falls sharply and discharge temperatures climb past lubricating-oil limits, which is why industrial plants switch to the two-stage and cascade cycles developed in [[Multi-Stage, Cascade, and Absorption Refrigeration]].

> [!example] Worked Example 9. Comparing a $10^\circ\text{C}$ evaporator drop vs. a $10^\circ\text{C}$ condenser rise on R-134a
> An ideal R-134a compressor has a constant suction volume flow rate $\dot V_1 = 0.030\text{ m}^3/\text{s}$. Its baseline operating temperatures are $T_e = -10^\circ\text{C}$ ($2.006\text{ bar}$) and $T_c = 40^\circ\text{C}$ ($10.166\text{ bar}$). Compare the cooling capacity $\dot Q_L$, pressure ratio, and COP for:
> (a) **Case A:** $T_e$ drops $10^\circ\text{C}$ to $-20^\circ\text{C}$ ($1.3273\text{ bar}$), $T_c$ fixed at $40^\circ\text{C}$;
> (b) **Case B:** $T_c$ rises $10^\circ\text{C}$ to $50^\circ\text{C}$ ($13.179\text{ bar}$), $T_e$ fixed at $-10^\circ\text{C}$.
>
> **1. Baseline ($-10^\circ\text{C} / 40^\circ\text{C}$).**
> - $P_c/P_e = 10.166 / 2.006 = 5.07$, $v_1 = 0.09959\text{ m}^3/\text{kg}$, $q_L = 136.25\text{ kJ/kg}$, $w_c = 33.86\text{ kJ/kg}$, $\text{COP} = 4.024$.
> - $\dot m = 0.030 / 0.09959 = 0.3012\text{ kg/s}$, $\dot Q_L = 0.3012 \times 136.25 = \mathbf{41.04\text{ kW}}$ ($11.67\text{ TR}$).
>
> **2. Case A: Lower $T_e$ to $-20^\circ\text{C}$ ($T_c = 40^\circ\text{C}$).**
> - From Arora Table B.9.1 at $-20^\circ\text{C}$: $P_e = 1.3273\text{ bar}$, $h_1 = 386.55\text{ kJ/kg}$, $s_1 = 1.7413$, $v_1 = 0.14739\text{ m}^3/\text{kg}$ ($+48.0\%$).
> - Double interpolation in Table B.9.2 at $10.166\text{ bar}$ and $s = 1.7413$ gives $h_2 = 429.04\text{ kJ/kg}$.
> - $P_c/P_e = 10.166 / 1.3273 = \mathbf{7.66}$, $q_L = 386.55 - 256.41 = 130.14\text{ kJ/kg}$, $w_c = 429.04 - 386.55 = 42.49\text{ kJ/kg}$, $\text{COP} = \mathbf{3.063}$ (**$-23.9\%$**).
> - $\dot m = 0.030 / 0.14739 = 0.2035\text{ kg/s}$, so $\dot Q_L = 0.2035 \times 130.14 = \mathbf{26.49\text{ kW}}$ (**$-35.5\%$**).
>
> **3. Case B: Raise $T_c$ to $50^\circ\text{C}$ ($T_e = -10^\circ\text{C}$).**
> - From Arora Table B.9.1 at $50^\circ\text{C}$: $P_c = 13.179\text{ bar}$, $h_3 = 271.62\text{ kJ/kg}$. State 1 is unchanged ($v_1 = 0.09959\text{ m}^3/\text{kg}$, $\dot m = 0.3012\text{ kg/s}$).
> - Double interpolation in Table B.9.2 between $12.0\text{ bar}$ and $14.0\text{ bar}$ at $s = 1.7334$ gives $h_2 = 431.94\text{ kJ/kg}$.
> - $P_c/P_e = 13.179 / 2.006 = \mathbf{6.57}$, $q_L = 392.66 - 271.62 = 121.04\text{ kJ/kg}$, $w_c = 431.94 - 392.66 = 39.28\text{ kJ/kg}$, $\text{COP} = \mathbf{3.081}$ (**$-23.4\%$**).
> - $\dot Q_L = 0.3012 \times 121.04 = \mathbf{36.46\text{ kW}}$ (**$-11.2\%$**).
>
> > [!success] Answer
> > **Baseline:** $41.04\text{ kW}$, $\text{COP} = 4.024$. **Lowering $T_e$ by $10^\circ\text{C}$:** capacity plunges **$-35.5\%$** ($26.49\text{ kW}$), $\text{COP} = 3.063$ ($-23.9\%$). **Raising $T_c$ by $10^\circ\text{C}$:** capacity drops **$-11.2\%$** ($36.46\text{ kW}$), $\text{COP} = 3.081$ ($-23.4\%$).

---

## 9. Self-checks

> [!question]- Self-check 1. Why do constant-entropy lines on a $\log P$-$h$ chart become flatter as you move right into the superheated region?
> > [!success]- Answer
> > From $dh = T\,ds + v\,dP$, holding entropy constant gives $(\partial P/\partial h)_s = 1/v$. Moving right at constant pressure increases temperature and specific volume $v$, so $1/v$ becomes smaller. A flatter isentrope means the compressor must add more enthalpy $\Delta h$ to achieve the same pressure rise.

> [!question]- Self-check 2. You read $h_1 = 398.60\text{ kJ/kg}$ for R-134a from an IIR table and $h_3 = 108.27\text{ kJ/kg}$ from Cengel's Table A-11. What went wrong, and how do you fix it?
> > [!success]- Answer
> > You mixed two incompatible reference states: IIR sets $h_f(0^\circ\text{C}) = 200\text{ kJ/kg}$ while ASHRAE/Cengel sets $h_f(-40^\circ\text{C}) = 0\text{ kJ/kg}$ (a shift of $148.14\text{ kJ/kg}$ for R-134a). Either subtract $148.14$ from $h_1$ (giving $250.46\text{ kJ/kg}$) or add $148.14$ to $h_3$ (giving $256.41\text{ kJ/kg}$) before subtracting.

> [!question]- Self-check 3. An R-134a cycle has $h_3 = 265\text{ kJ/kg}$, $h_{f4} = 186.7\text{ kJ/kg}$, and $h_{g4} = 392.7\text{ kJ/kg}$. What fraction of the refrigerant leaves the expansion valve as liquid?
> > [!success]- Answer
> > First find the flash-gas quality: $x_4 = (265 - 186.7)/(392.7 - 186.7) = 78.3/206.0 = 0.380$ ($38.0\%$ vapor). The liquid fraction is $1 - x_4 = \mathbf{62.0\%}$. (Watch out: the question asked for liquid fraction, not flash-gas quality!)

> [!question]- Self-check 4. Does external liquid subcooling change the compressor work per kilogram ($w_c$) or the compressor power for a fixed tonnage ($\dot W$)?
> > [!success]- Answer
> > It leaves **specific work per kilogram** $w_c = h_2 - h_1$ unchanged, because states 1 and 2 do not move. However, because subcooling increases $q_L$, a fixed tonnage requires **less mass flow** $\dot m = \dot Q_L/q_L$, so total compressor power $\dot W = \dot m w_c$ (and kW/TR) **decreases**.

> [!question]- Self-check 5. Why does parasitic suction-line superheating always reduce COP, whereas useful superheating can slightly increase COP on R-134a?
> > [!success]- Answer
> > Both cases increase compressor work $w_c$ because isentropes flatten at higher $T_1$. Useful superheating happens inside the cooled space, so it also increases $q_L$ (numerator), which can outpace the rise in $w_c$ on R-134a. Parasitic superheating absorbs heat from ambient air outside the cooled space, so $q_L$ does not increase at all while $w_c$ rises.

> [!question]- Self-check 6. In an adiabatic R-134a liquid-suction heat exchanger, if the suction vapor warms by $12\text{ K}$, will the liquid cool by more than $12\text{ K}$, exactly $12\text{ K}$, or less than $12\text{ K}$?
> > [!success]- Answer
> > **Less than $12\text{ K}$** (roughly $7\text{ K}$). Equal mass flow means $c_{p,f}\Delta T_{\text{sub}} \approx c_{p,v}\Delta T_{\text{sup}}$. Because liquid specific heat $c_{p,f}$ ($\approx 1.49\text{ kJ/(kg}\cdot\text{K)}$) is larger than vapor specific heat $c_{p,v}$ ($\approx 0.85\text{ kJ/(kg}\cdot\text{K)}$), the liquid experiences a smaller temperature drop for the same enthalpy transfer.

> [!question]- Self-check 7. A cold-storage compressor loses a third of its cooling capacity after the evaporator coils frost over and $T_e$ drops by $10^\circ\text{C}$. Why did capacity fall much more than $q_L$ fell?
> > [!success]- Answer
> > Refrigerating effect $q_L$ only fell by about $4\text{--}5\%$, but dropping $T_e$ lowers evaporator pressure exponentially, which raises suction specific volume $v_1$ by nearly $50\%$. Because a fixed-displacement compressor pumps a fixed volume per second, the mass flow rate $\dot m = \dot V_1 / v_1$ falls sharply and reduces $\dot Q_L = \dot m q_L$ by over $30\%$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Enthalpies Given Directly (Standard Cycle, Subcooled, or Superheated)
- **Trigger:** Problem prints $h_1, h_2, h_3$ (or $h_{1'}, h_{2'}, h_{3'}$) and asks for COP, mass flow, compressor power, kW/TR, or hp/TR.
- **3-Minute Steps:**
  1. Check whether superheating is **useful** ($q_L = h_{1'} - h_4$) or **non-useful / suction line** ($q_L = h_1 - h_4$ while $w_c = h_{2'} - h_{1'}$).
  2. Set $h_4 = h_3$ (or $h_{4'} = h_{3'}$ if subcooled). Compute $q_L$ and $w_c$.
  3. If $\eta_c$ is given, compute $w_{c,a} = (h_{2s} - h_1)/\eta_c$ before computing power and COP.
  4. Convert capacity using PRC board constants: $1\text{ TR} = 3.516\text{ kW} = 211\text{ kJ/min} = 12{,}000\text{ Btu/h}$; $\dot m = \dot Q_L / q_L$; $\text{kW/TR} = 3.516/\text{COP}$; $\text{hp/TR} = 4.71/\text{COP}$.
- **Traps & Checks:** Always check $\text{COP}_R < T_e/(T_c - T_e)$ (with $T$ in Kelvin) and $q_H = q_L + w_c$.

### Pattern 2: Flash-Gas Quality After Expansion Valve
- **Trigger:** Asks for "quality after expansion," "weight of flash gas per kg circulated," or "percent vapor leaving expansion valve."
- **3-Minute Steps:**
  1. Set $h_4 = h_3$ (use $h_f(T_{3'})$ if liquid is subcooled before the valve).
  2. Compute $x_4 = (h_4 - h_{f4})/(h_{g4} - h_{f4})$.
  3. Check whether the question asks for **flash gas** ($x_4$) or **useful liquid** ($1 - x_4$).
- **Traps & Checks:** $x_4$ is typically $15\text{--}25\%$ for ammonia and $25\text{--}40\%$ for R-134a/R-22 at standard air-conditioning/cold-storage conditions. If you get $x_4 > 1$ or $x_4 < 0$, you mixed datums or swapped $h_3$ and $h_1$.

### Pattern 3: Liquid-Suction Heat Exchanger (LSHX)
- **Trigger:** "Liquid-suction heat exchanger," "regenerative heat exchanger," or liquid subcooled by cold suction vapor.
- **3-Minute Steps:**
  1. Write $h_3 - h_{3'} = h_{1'} - h_1$ (or $c_{p,f}\Delta T_{\text{sub}} = c_{p,v}\Delta T_{\text{sup}}$ if specific heats are given).
  2. Solve for the unknown exit enthalpy ($h_{3'}$ or $h_{1'}$).
  3. Use $q_L = h_1 - h_{3'}$ (which equals $h_{1'} - h_3$) and $w_c = h_{2'} - h_{1'}$.
- **Traps & Checks:** Verify $\Delta T_{\text{sub}} < \Delta T_{\text{sup}}$ because $c_{p,f} > c_{p,v}$.

### Pattern 4: Qualitative Conceptual MCQs (Subcooling, Superheating, Pressure Shifts)
- **Trigger:** "What happens to COP / capacity / power per ton when..."
- **3-Minute Steps:**
  1. Sketch a 5-second $\log P$-$h$ box in the margin.
  2. **Subcooling:** left wall shifts left ($q_L \uparrow$, $w_c$ same, $x_4 \downarrow$, $\text{COP}\uparrow$ always).
  3. **Parasitic superheating:** right wall shifts right and flattens ($q_L$ same, $w_c \uparrow$, $v_1 \uparrow$, $\text{COP}\downarrow$ always).
  4. **Lower $T_e$ / higher $T_c$:** box gets taller ($\text{COP}\downarrow$, $P_c/P_e \uparrow$, capacity $\downarrow$; lower $T_e$ hurts capacity much more because $v_1$ surges).

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| Clapeyron saturation slope | $\dfrac{dP_{\text{sat}}}{dT} = \dfrac{h_{fg}}{T\,v_{fg}}$ | $T$ in K; $h_{fg}$ in kJ/kg gives kPa/K |
| Isentrope slope on $P$-$h$ | $\left(\dfrac{\partial P}{\partial h}\right)_s = \dfrac{1}{v}$ | Flatter at larger $v$ (higher $T$) |
| Compressed liquid enthalpy | $h(T,P) \approx h_f(T) + v_f(P - P_{\text{sat}}) \approx h_f(T)$ | $v_f\Delta P < 0.2\text{ kJ/kg}$ typically |
| Throttling process ($3\to 4$) | $h_4 = h_3$ | Adiabatic, zero work, irreversible |
| Flash-gas quality | $x_4 = \dfrac{h_3 - h_{f4}}{h_{g4} - h_{f4}}$ | Useful liquid fraction $= 1 - x_4$ |
| Refrigerating effect (sat. exit) | $q_L = h_1 - h_4 = (1 - x_4)\,h_{fg4}$ | kJ/kg |
| Compressor work (isentropic / actual) | $w_{c,s} = h_{2s} - h_1, \quad w_{c,a} = \dfrac{h_{2s} - h_1}{\eta_c}$ | kJ/kg |
| Condenser heat rejection | $q_H = h_2 - h_3 = q_L + w_c$ | kJ/kg |
| Coefficient of performance | $\text{COP}_R = \dfrac{q_L}{w_c} = \dfrac{h_1 - h_4}{h_2 - h_1}$ | Dimensionless |
| Mass flow and power per TR | $\dfrac{\dot m}{\text{TR}} = \dfrac{3.516}{q_L}\ \text{kg/s} = \dfrac{211}{q_L}\ \text{kg/min}, \quad \dfrac{\text{kW}}{\text{TR}} = \dfrac{3.516}{\text{COP}_R}$ | PRC board: $1\text{ TR} = 3.516\text{ kW}$, $\text{hp/TR} \approx 4.71/\text{COP}_R$ |
| Suction volume flow | $\dot V_1 = \dot m\,v_1$ | $\text{m}^3/\text{s}$ |
| Subcooling enthalpy drop | $\Delta q_L = h_3 - h_{3'} \approx c_{p,f}(T_c - T_{3'})$ | $w_c$ unchanged; $\text{COP}$ strictly rises |
| LSHX energy balance | $h_3 - h_{3'} = h_{1'} - h_1 \;\Rightarrow\; c_{p,f}\Delta T_{\text{sub}} \approx c_{p,v}\Delta T_{\text{sup}}$ | Equal $\dot m$ on both sides |
| Fixed-displacement capacity ratio | $\dfrac{\dot Q_L'}{\dot Q_L} = \dfrac{q_L'}{q_L}\cdot\dfrac{v_1}{v_1'}$ | Assumes constant volumetric flow $\dot V_1$ |

---

## Appendix B. Board traps

1. **Mixing IIR and ASHRAE tables.** Subtracting an ASHRAE $h_3$ ($0$ at $-40^\circ\text{C}$) from an IIR $h_1$ ($200$ at $0^\circ\text{C}$) adds a phantom $148.14\text{ kJ/kg}$ to R-134a refrigerating effect. Always verify both states come from the same table.
2. **Assuming liquid subcooling changes compressor work per kilogram.** Subcooling moves states 3 and 4 left; states 1 and 2 do not move. $w_c$ (kJ/kg) is unchanged, while total power $\dot W$ (kW) for a fixed tonnage drops only because $\dot m$ drops.
3. **Treating suction-line superheating as useful cooling.** Heat absorbed in an uninsulated suction pipe outside the refrigerated room adds nothing to $q_L$, yet it raises $w_c$, $v_1$, and $T_2$, strictly lowering COP.
4. **Assuming useful superheating always increases COP.** Useful superheating slightly raises COP for R-134a and R-12, but it lowers COP for R-717 (ammonia) and R-22. Watch for older board MCQ keys that generalize R-12 behavior.
5. **Assuming $\Delta T_{\text{sub}} = \Delta T_{\text{sup}}$ in an LSHX.** Because $c_{p,f} > c_{p,v}$, equal enthalpy transfer always produces fewer degrees of liquid subcooling than degrees of vapor superheating.
6. **Reporting flash gas when asked for liquid fraction (or vice versa).** $x_4 = (h_3 - h_{f4})/h_{fg4}$ is the **vapor** (flash gas) fraction; the liquid fraction is $1 - x_4$.
7. **Forgetting to invert $\eta_c$ for a compressor.** Compressor isentropic efficiency is $\eta_c = w_{c,s}/w_{c,a}$, so actual work is **divided** by $\eta_c$ ($w_{c,a} = w_{c,s}/\eta_c > w_{c,s}$), never multiplied.
8. **Using $T_e$ and $T_c$ in Celsius inside Carnot checks.** Always convert to Kelvin ($T + 273.15$) when checking $\text{COP}_{\text{Carnot}} = T_e/(T_c - T_e)$.
9. **Assuming raising $T_c$ hurts fixed-displacement capacity as much as lowering $T_e$.** Lowering $T_e$ expands suction specific volume $v_1$ rapidly via Clapeyron, cutting mass flow and capacity roughly three times faster per degree than raising $T_c$.
10. **Using $h_2$ instead of $h_3$ as the expansion-valve inlet.** State 3 (condenser outlet, liquid) feeds the expansion valve, so $h_4 = h_3$, never $h_2$.
11. **Ignoring units on $211/q_L$ vs. $3.516/q_L$.** $3.516/q_L$ gives **kg/s per TR**; $211/q_L$ gives **kg/min per TR**. Mixing seconds and minutes causes a factor-of-60 error in suction volume flow.
12. **Putting an LSHX on an ammonia plant.** Ammonia's high adiabatic exponent already drives discharge temperatures above $110^\circ\text{C}$; an LSHX worsens discharge heat and lowers COP.

---

## Appendix C. Source index

### Sources used in this pack

| Source | Sections / Tables Used |
|---|---|
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009) | Ch. 1 (Sec. 1.14, reference states & enthalpy calculation); Ch. 3 (Sec. 3.5.1 to 3.5.5, pp. 105-111: effects of $T_e$, $T_c$, superheating, subcooling, and LSHX); Appendix B (Tables B.7.1, B.7.2 for R-717; Tables B.9.1, B.9.2 for R-134a) |
| Y. A. Cengel & M. A. Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015) | Ch. 3 (pure substance tables, compressed-liquid approximation); Ch. 11 (vapor-compression cycles, ASHRAE datum Tables A-11 to A-13); Ch. 12 (Clapeyron & Joule-Thomson relations) |
| ASHRAE Handbook: Fundamentals | IIR ($200\text{ kJ/kg}$ at $0^\circ\text{C}$) and ASHRAE ($0\text{ kJ/kg}$ at $-40^\circ\text{C}$) reference-state definitions |
| PIPE Reviewer Lesson Day 9 (*Refrigeration, Airconditioning, Cooling Tower and Dryer*) | $p$-$h$ diagram construction, PRC board unit constants ($1\text{ TR} = 3.516\text{ kW} = 211\text{ kJ/min}$, $4.71/\text{COP}$), flash-gas equation |

### Figures in this pack

| Figure | File | What It Shows |
|---|---|---|
| Fig. 1 | `ref-bridge-01-ts-vs-ph-geometry.webp` | Side-by-side $T$-$s$ and $\log P$-$h$ plots of the R-134a cycle ($-10^\circ\text{C}$ / $40^\circ\text{C}$) |
| Fig. 2 | `ref-bridge-02-ph-chart-isolines.webp` | R-134a $\log P$-$h$ isolines (isotherms, isentropes, isochores, quality) and dual IIR/ASHRAE scales |
| Fig. 3 | `ref-bridge-03-throttling-flash-gas.webp` | Lever-rule flash-gas split on $\log P$-$h$ and R-134a vs. R-717 flash-gas comparison |
| Fig. 4 | `ref-bridge-04-simple-and-actual-cycle.webp` | Ideal vs. actual ($\eta_c = 80\%$, line $\Delta P$) R-134a cycle on $\log P$-$h$ |
| Fig. 5 | `ref-bridge-05-subcooling-ph-ts.webp` | $6^\circ\text{C}$ liquid subcooling on $\log P$-$h$ and $T$-$s$ |
| Fig. 6 | `ref-bridge-06-superheating-comparison.webp` | Suction superheating flatter isentrope on $\log P$-$h$ and useful vs. parasitic COP impact (R-134a vs. R-717) |
| Fig. 7 | `ref-bridge-07-lshx-ph.webp` | LSHX equal-$\Delta h$ bars on $\log P$-$h$ for R-134a ($2.0\text{ bar} / 10.0\text{ bar}$) |
| Fig. 8 | `ref-bridge-08-temp-shift-sensitivity.webp` | Fixed-displacement R-134a compressor sensitivity to $-10^\circ\text{C}$ in $T_e$ vs. $+10^\circ\text{C}$ in $T_c$ |
