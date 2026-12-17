---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Air-conditioning and Ventilation Systems
topic: "Psychrometrics"
subtopic:
  - "Psychrometric properties"
  - "Chart & calculations"
concepts:
  - Dry air, atmospheric air, and ideal-gas mixture validity below 50 C
  - Dalton's law applied to moist air, vapor pressure, and specific volume per kg dry air
  - Humidity ratio, relative humidity, and degree of saturation
  - Moist-air enthalpy, humid specific heat, and Philippine board enthalpy conventions
  - Dew-point temperature, adiabatic saturation temperature, wet-bulb temperature, and the Lewis relation
  - Carrier and modified Apjohn empirical psychrometric equations
  - Anatomy, line geometry, enthalpy deviation, and reading of the sea-level SI psychrometric chart
  - Non-standard barometric pressure and high-altitude effects on psychrometric properties
sources:
  - "Çengel & Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 14 Gas-Vapor Mixtures and Air-Conditioning, §§14-1 to 14-5, pp. 725-737 (PDF pp. 752-764)"
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed. (2009), Ch. 14 Properties of Moist Air, pp. 446-473 (PDF pp. 474-501)"
  - "PIPE Reviewer, Day 9: Refrigeration, Airconditioning, Cooling Tower and Dryer, pp. 37-45"
  - "Prerequisite packs: [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]]; [[Properties of Pure Compressible Substances]]"
  - "Downstream pack: [[Psychrometrics and Air Conditioning Processes]]"
status: unread
board-subject: PIPE
semester: 4th Year - 1st Semester
tags:
  - air-conditioning-and-ventilation
  - reading-pack
  - psychrometrics
  - pipe
needs:
  - "[[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]]"
  - "[[Properties of Pure Compressible Substances]]"
---

# Moist Air Thermodynamics and Reading the Psychrometric Chart

> [!abstract] Overview
> Atmospheric air is a binary mixture of dry air and water vapor whose vapor component sits close to its saturation dome. That proximity to condensation separates psychrometrics from ordinary dry gas mixtures and makes water vapor the dominant driver of enthalpy changes in air-conditioning systems. This pack builds moist-air thermodynamics from Dalton's law and the water saturation dome, derives humidity ratio, relative humidity, degree of saturation, enthalpy, dew point, adiabatic saturation, and wet-bulb temperature (including why the Lewis number makes $T_{\text{wb}} \approx T^*$ for air-water mixtures), maps every property family on the sea-level SI psychrometric chart, and shows when non-standard barometric pressure forces direct equation work instead of the standard chart.

**Sources.** Primary textbook derivations and worked examples follow Çengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015), Ch. 14 (§§14-1 to 14-5, pp. 725–737), supplemented by C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009), Ch. 14 (*Properties of Moist Air*, pp. 446–473) for degree of saturation, the Lewis relation, Carrier and Apjohn equations, enthalpy deviation, and altitude effects. Philippine ME board-exam notation and shortcut conventions are cross-referenced against the PIPE Reviewer (Day 9, pp. 37–45).

**How to read this pack.** Read Sections 1 through 3 to establish the exact equations that govern moist-air states before touching the chart. Study Section 4 alongside Figure 4 so every line family on the psychrometric chart maps back to an algebraic equation from Sections 1–3. Section 5 explains altitude and barometric pressure shifts and hands off directly to the eight air-conditioning processes, coils, cooling towers, and dryers in [[Psychrometrics and Air Conditioning Processes]].

**Assumed background.** You should already be comfortable with Dalton's law of additive pressures and ideal-gas mixture relations from [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] and with the vapor dome, saturation pressure $P_{\text{sat}}(T)$, and saturated-vapor enthalpy $h_g(T)$ from [[Properties of Pure Compressible Substances]].

## 1. Dry air and the ideal-gas mixture model

In [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]], every gas component remained far above its critical temperature, so no component could condense during heating, cooling, or compression. Atmospheric air breaks that condition. It is a binary mixture of **dry air** (nitrogen, oxygen, argon, and trace gases whose dry composition stays nearly fixed at apparent molar mass $M_a = 28.97\ \text{kg/kmol}$ and $R_a = 0.2870\ \text{kJ/kg}\cdot\text{K}$) and **water vapor** ($M_v = 18.015\ \text{kg/kmol}$, $R_v = 0.4615\ \text{kJ/kg}\cdot\text{K}$) *(Çengel Ch. 14, §14-1, p. 726; Arora §14.2.6, p. 451)*. Because water has a critical temperature of $373.95\,{}^\circ\text{C}$, the water vapor in room and outdoor air ($-10\,{}^\circ\text{C}$ to $50\,{}^\circ\text{C}$) sits far below its critical point and close to the saturated vapor line of [[Properties of Pure Compressible Substances]]. Cooling the mixture can push that vapor across the saturation line and condense liquid water out of the stream.

Even though the water vapor is close to saturation, two physical facts allow us to treat moist air as an ideal-gas mixture across the entire air-conditioning temperature range ($-10\,{}^\circ\text{C}$ to $50\,{}^\circ\text{C}$) with less than $0.2\%$ error *(Çengel §14-1, pp. 726–727)*:

1. **Dry air behaves as an ideal gas with nearly constant specific heat.** From $-10\,{}^\circ\text{C}$ to $50\,{}^\circ\text{C}$, $c_{p,a}$ varies only from $1.0038$ to $1.0065\ \text{kJ/kg}\cdot\text{K}$. Taking $c_{p,a} = 1.005\ \text{kJ/kg}\cdot\text{K}$ and a reference datum of $h_a = 0$ at $0\,{}^\circ\text{C}$ gives $h_a = c_{p,a} T$ (with $T$ in ${}^\circ\text{C}$) within $0.2\%$.
2. **Water vapor exists at very low partial pressure.** At $50\,{}^\circ\text{C}$, the saturation pressure of water is only $P_g(50\,{}^\circ\text{C}) = 12.352\ \text{kPa}$. At pressures below $12.35\ \text{kPa}$, water vapor obeys $P_v v_v = R_v T$ with under $0.2\%$ error, even right on the saturated vapor line.

Because an ideal gas has enthalpy dependent only on temperature, $h_v = h_v(T)$, the constant-enthalpy lines of water vapor in the superheated region below $50\,{}^\circ\text{C}$ are horizontal on a $T$-$s$ diagram and coincide with constant-temperature lines. Therefore, the enthalpy of superheated water vapor in moist air at dry-bulb temperature $T$ and partial pressure $P_v$ equals the saturated-vapor enthalpy at the same temperature *(Çengel Eq. 14-3, p. 726)*:

$$h_v(T, \text{low } P_v) \approx h_g(T)$$

![[psychro-01-vapor-ts-diagram.webp|480]]
*Fig. 1. Low-pressure region of the water $T$-$s$ diagram showing superheated water vapor in unsaturated moist air (State 1), constant-$P_v$ cooling to the dew point (State 2), isothermal saturation to $P_g(T_{\text{db}})$ (State $g$), and the horizontal coincidence of constant-$h$ and constant-$T$ lines below $50\,{}^\circ\text{C}$.*

> [!info] Dalton's law, specific volume, and density of moist air
> Both dry air and water vapor fill the same total volume $V$ at the same mixture temperature $T$ (in Kelvin for ideal-gas equations). Applying Dalton's law *(Çengel Eq. 14-2, p. 726; Arora §14.3, pp. 452–453)*:
>
> $$P = P_a + P_v$$
>
> $$P_a V = m_a R_a T \qquad \text{and} \qquad P_v V = m_v R_v T$$
>
> Because the mass of dry air $m_a$ stays constant through heating, cooling, humidifying, and dehumidifying while $m_v$ changes, psychrometrics expresses **specific volume per kilogram of dry air**, not per kilogram of total mixture:
>
> $$v = \frac{V}{m_a} = \frac{R_a T}{P_a} = \frac{R_a T}{P - P_v} \quad \left(\text{m}^3/\text{kg dry air}\right)$$
>
> The **total density of moist air** (mass of dry air plus vapor per unit volume) is:
>
> $$\rho = \frac{m_a + m_v}{V} = \rho_a + \rho_v = \frac{1 + \omega}{v}$$

> [!tip] Quick fact
> At the same temperature and total pressure, **moist air is less dense than dry air**. Replacing dry-air molecules ($M_a = 28.97\ \text{kg/kmol}$) with water-vapor molecules ($M_v = 18.015\ \text{kg/kmol}$) lowers the apparent molar mass of the mixture, so $\rho_{\text{moist}} < \rho_{\text{dry}}$ *(Arora Ch. 14, Prob. 14.4, p. 473)*.

> [!example] Worked Example 1. Room moist-air state, partial pressures, specific volume, and masses (Çengel Example 14-1, pp. 728–729)
> A $5\ \text{m} \times 5\ \text{m} \times 3\ \text{m}$ room contains air at $25\,{}^\circ\text{C}$ and $100\ \text{kPa}$ with a relative humidity of $75\%$. Determine (a) the partial pressure of dry air, (b) the humidity ratio, (c) the enthalpy per unit mass of dry air, (d) the specific volume and masses of dry air and water vapor in the room, and (e) compare the moist-air density to dry air at the same $(T, P)$.
>
> **Properties at $25\,{}^\circ\text{C}$ (Çengel Table A-4):** $P_g = 3.1698\ \text{kPa}$, $h_g = 2546.5\ \text{kJ/kg}$, $c_{p,a} = 1.005\ \text{kJ/kg}\cdot\text{K}$.
>
> **(a) Partial pressures:**
> $$P_v = \phi P_g = (0.75)(3.1698\ \text{kPa}) = 2.377\ \text{kPa}$$
> $$P_a = P - P_v = 100 - 2.377 = 97.62\ \text{kPa}$$
>
> **(b) Humidity ratio:**
> $$\omega = 0.622 \frac{P_v}{P - P_v} = 0.622 \left(\frac{2.377}{97.62}\right) = 0.01515\ \text{kg H}_2\text{O}/\text{kg dry air}$$
>
> **(c) Specific enthalpy per kg dry air:**
> $$h = c_{p,a} T + \omega h_g = (1.005)(25) + (0.01515)(2546.5) = 25.13 + 38.58 = 63.70\ \text{kJ/kg dry air}$$
>
> **(d) Specific volume and masses ($V = 5 \times 5 \times 3 = 75\ \text{m}^3$, $T = 25 + 273.15 = 298.15\ \text{K}$):**
> $$v = \frac{R_a T}{P_a} = \frac{(0.2870)(298.15)}{97.62} = 0.8765\ \text{m}^3/\text{kg dry air}$$
> $$m_a = \frac{V}{v} = \frac{75}{0.8765} = 85.56\ \text{kg}$$
> $$m_v = \omega m_a = (0.01515)(85.56) = 1.296\ \text{kg}$$
>
> **(e) Density comparison:**
> $$\rho_{\text{moist}} = \frac{m_a + m_v}{V} = \frac{85.56 + 1.296}{75} = 1.158\ \text{kg/m}^3$$
> $$\rho_{\text{dry}} = \frac{P}{R_a T} = \frac{100}{(0.2870)(298.15)} = 1.169\ \text{kg/m}^3$$
>
> > [!success] Answer
> > (a) $P_a = 97.62\ \text{kPa}$. (b) $\omega = 0.01515\ \text{kg/kg d.a.}$ (c) $h = 63.70\ \text{kJ/kg d.a.}$ (d) $v = 0.8765\ \text{m}^3/\text{kg d.a.}$, $m_a = 85.56\ \text{kg}$, $m_v = 1.30\ \text{kg}$. (e) $\rho_{\text{moist}} = 1.158\ \text{kg/m}^3 < \rho_{\text{dry}} = 1.169\ \text{kg/m}^3$.
>
> > [!warning] Textbook rounding and print errata
> > Çengel's printed Example 14-1 (p. 728) contains a typographical error listing "$T_{\text{sat}} = 3.1698\ \text{kPa}$" where it means $P_{\text{sat}} = 3.1698\ \text{kPa}$ (corrected in the book's errata). Çengel also rounds early to $P_v = 2.38\ \text{kPa}$, $\omega = 0.0152$, and $T = 298\ \text{K}$, which yields $h = 63.8\ \text{kJ/kg d.a.}$ and $m_a = 85.61\ \text{kg}$. Keeping four significant digits during intermediate steps yields $h = 63.70\ \text{kJ/kg d.a.}$ and $m_a = 85.56\ \text{kg}$.

## 2. Humidity measures and moist-air enthalpy

Three distinct measures quantify moisture in air, and confusing them is one of the most common mistakes in psychrometrics. Each answers a different physical question.

### 2.1 Humidity ratio ($\omega$), relative humidity ($\phi$), and degree of saturation ($\mu$)

The **humidity ratio** (also called **specific humidity** or **moisture content**, denoted $\omega$ in Çengel and ASHRAE or $w$ in Arora and Philippine board reviewers) measures the actual mass of water vapor carried by $1\ \text{kg}$ of dry air *(Çengel Eqs. 14-6 to 14-8, p. 727)*:

$$\omega = \frac{m_v}{m_a} = \frac{P_v V / (R_v T)}{P_a V / (R_a T)} = \frac{R_a}{R_v} \frac{P_v}{P_a} = \frac{M_v}{M_a} \frac{P_v}{P - P_v} = 0.622 \frac{P_v}{P - P_v}$$

The constant $0.622$ comes directly from the molar mass ratio $M_v / M_a = 18.015 / 28.97 = 0.62185$ (ASHRAE uses the exact dry-air composition value $0.621945$). Notice that $\omega$ depends on the total barometric pressure $P$ as well as $P_v$.

**Relative humidity** ($\phi$ or $\text{RH}$) measures how close the water vapor is to condensing at the current dry-bulb temperature. It is the ratio of the actual vapor mass in a given volume to the maximum vapor mass that same volume could hold when saturated at the same temperature *(Çengel Eq. 14-9, p. 727; Arora Eq. 14.20, p. 456)*:

$$\phi = \frac{m_v}{m_g} = \frac{P_v V / (R_v T)}{P_g V / (R_v T)} = \frac{P_v}{P_g(T)}$$

where $P_g(T) = P_{\text{sat}}(T)$ is the saturation pressure of pure water at the dry-bulb temperature $T$. Because $P_g(T)$ rises roughly exponentially with temperature, heating moist air at constant moisture content ($\omega = \text{const}$, $P_v = \text{const}$) lowers $\phi$ sharply even though no water leaves the air.

The **degree of saturation** (also called **percent saturation**, $\mu$) is the ratio of the actual humidity ratio $\omega$ to the saturated humidity ratio $\omega_s$ at the same temperature and total pressure *(Arora §14.3.3, pp. 455–456; PIPE Day 9, p. 44)*:

$$\mu = \frac{\omega}{\omega_s} = \frac{0.622\,P_v / (P - P_v)}{0.622\,P_g / (P - P_g)} = \phi \left(\frac{1 - P_g / P}{1 - P_v / P}\right)$$

> [!info] Interconversion formulas among $\omega$, $\phi$, $\mu$, and $P_v$
> *(Çengel Eqs. 14-11a,b, p. 728; Arora Eqs. 14.24–14.27, p. 456)*
>
> $$\omega = \frac{0.622\,\phi P_g}{P - \phi P_g} \qquad \Longleftrightarrow \qquad \phi = \frac{\omega P}{(0.622 + \omega)\,P_g}$$
>
> $$P_v = \frac{\omega P}{0.622 + \omega} \qquad \text{and} \qquad \phi = \frac{\mu}{1 - (1 - \mu)\,P_g / P}$$

Because $P_v \le P_g < P$, the factor $(1 - P_g/P)/(1 - P_v/P)$ is always $\le 1$. Thus **$\mu \le \phi$ always**, with equality only at $\phi = 0\%$ (dry air) and $\phi = 100\%$ (saturated air). At $25\,{}^\circ\text{C}$ and $101.325\ \text{kPa}$, $P_g/P \approx 0.031$, so $\mu$ and $\phi$ differ by less than $0.8$ percentage points. At higher temperatures ($55\,{}^\circ\text{C}$, $P_g/P \approx 0.156$) or low barometric pressures, the gap exceeds $4$ percentage points (Figure 2a).

### 2.2 Enthalpy of moist air, humid specific heat, and board conventions

Applying Gibbs-Dalton additivity from [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] §4, the total enthalpy of moist air is $H = m_a h_a + m_v h_v$. Dividing by the dry-air mass $m_a$ gives the specific enthalpy per kilogram of dry air *(Çengel Eq. 14-12, p. 728)*:

$$h = \frac{H}{m_a} = h_a + \omega h_v \approx c_{p,a} T + \omega h_g(T) \quad \left(\text{kJ/kg dry air}\right)$$

With $0\,{}^\circ\text{C}$ as the datum for both dry air ($h_a = 0$) and saturated liquid water ($h_f = 0$), the saturated-vapor enthalpy at $0\,{}^\circ\text{C}$ is $h_g(0\,{}^\circ\text{C}) = h_{fg,0} = 2500.9\ \text{kJ/kg}$. Because the vapor enthalpy is roughly $2500\ \text{kJ/kg}$ while $c_{p,a} \approx 1.005\ \text{kJ/kg}\cdot\text{K}$, even a small humidity ratio ($\omega = 0.015\ \text{kg/kg d.a.}$) contributes nearly $38\ \text{kJ/kg d.a.}$ to $h$, often exceeding the sensible dry-air enthalpy $c_{p,a} T$ (Figure 2b).

![[psychro-02-humidity-enthalpy-scaling.webp|540]]
*Fig. 2. (a) Gap $\phi - \mu$ between relative humidity and degree of saturation across $0$ to $100\%$ RH at $101.325\ \text{kPa}$ for $25\,{}^\circ\text{C}$, $40\,{}^\circ\text{C}$, and $55\,{}^\circ\text{C}$. (b) Breakdown of moist-air specific enthalpy at $30\,{}^\circ\text{C}$ into dry-air sensible enthalpy $h_a = c_{p,a}T$ and water-vapor enthalpy $\omega h_g(T)$.*

Separating the temperature-dependent terms in $h = c_{p,a} T + \omega (h_{fg,0} + c_{p,v} T)$ gives the **humid specific heat** $c_{p,m}$, which is the heat capacity of $(1 + \omega)\ \text{kg}$ of moist air per kilogram of dry air *(Arora §14.3.6, p. 458)*:

$$h = (c_{p,a} + \omega c_{p,v})\,T + \omega h_{fg,0} = c_{p,m} T + \omega h_{fg,0}$$

$$c_{p,m} = c_{p,a} + \omega c_{p,v} \approx 1.005 + 1.86\,\omega \quad \left(\text{kJ/kg dry air}\cdot\text{K}\right)$$

At typical indoor conditions ($\omega \approx 0.009\text{--}0.010$), $c_{p,m} \approx 1.022\ \text{kJ/kg d.a.}\cdot\text{K}$. During purely sensible heating or cooling ($\omega = \text{const}$), the enthalpy change is simply $\Delta h = c_{p,m} \Delta T$.

> [!info] Moist-air enthalpy conventions (textbooks vs. Philippine ME board)
> Different references round $c_{p,a}$ and $h_g(T)$ slightly differently. All four forms agree within $0.3\%$ at room conditions:
>
> | Reference | Formula ($T$ in ${}^\circ\text{C}$) | Notes |
> |---|---|---|
> | Çengel Table A-4 *(p. 728)* | $h = 1.005\,T + \omega h_g(T)$ | Uses steam-table $h_g(T)$ directly |
> | Çengel linear *(Eq. 14-4, p. 727)* | $h = 1.005\,T + \omega(2500.9 + 1.82\,T)$ | Matches Table A-4 within $0.6\ \text{kJ/kg}$ for $-10$ to $50\,{}^\circ\text{C}$ |
> | ASHRAE Fundamentals | $h = 1.006\,T + \omega(2501 + 1.86\,T)$ | Standard HVAC design formula |
> | Arora / PIPE Day 9 *(p. 42)* | $h = 1.005\,T + \omega(2500 + 1.88\,T)$ | Used in Arora Ch. 14 worked examples |
> | Capote / ALCO board shortcut *(PIPE p. 41)* | $h = 1.0\,T + \omega h_g(T)$ | Drops $0.005\,T$ ($\approx 0.15\ \text{kJ/kg}$ at $30\,{}^\circ\text{C}$) |

> [!tip] Quick fact
> In Philippine ME board multiple-choice problems where steam-table $h_g$ is printed in the stem, computing $h = 1.005\,T + \omega h_g$ and $h = 1.0\,T + \omega h_g$ differs by only $0.005\,T$ (about $0.15\ \text{kJ/kg d.a.}$ at $30\,{}^\circ\text{C}$). Compute with $1.005$ first, and check $1.0$ if two close answer choices appear.

> [!example] Worked Example 2. Humidity ratio, degree of saturation, enthalpy conventions, and specific volume at non-standard pressure
> Moist air is at $30\,{}^\circ\text{C}$ dry-bulb temperature, $60\%$ relative humidity, and a barometric pressure of $100\ \text{kPa}$. Determine (a) humidity ratio $\omega$ and saturated humidity ratio $\omega_s$, (b) degree of saturation $\mu$, (c) specific enthalpy $h$ using Çengel, ASHRAE, and the Philippine board shortcut, and (d) specific volume $v$ and humid specific heat $c_{p,m}$.
>
> **Properties at $30\,{}^\circ\text{C}$ (Çengel Table A-4):** $P_g = 4.2469\ \text{kPa}$, $h_g = 2555.6\ \text{kJ/kg}$.
>
> **(a) Vapor pressure and humidity ratios:**
> $$P_v = \phi P_g = (0.60)(4.2469) = 2.548\ \text{kPa}$$
> $$P_a = P - P_v = 100 - 2.548 = 97.45\ \text{kPa}$$
> $$\omega = 0.622 \frac{2.548}{97.45} = 0.01626\ \text{kg/kg d.a.}$$
> $$\omega_s = 0.622 \frac{4.2469}{100 - 4.2469} = 0.02759\ \text{kg/kg d.a.}$$
>
> **(b) Degree of saturation:**
> $$\mu = \frac{\omega}{\omega_s} = \frac{0.01626}{0.02759} = 0.5895 = 58.95\%$$
> *(Notice $\mu = 58.95\% < \phi = 60.00\%$, a gap of $1.05$ percentage points.)*
>
> **(c) Specific enthalpy comparison:**
> $$h_{\text{Çengel}} = 1.005(30) + 0.01626(2555.6) = 30.15 + 41.56 = 71.71\ \text{kJ/kg d.a.}$$
> $$h_{\text{ASHRAE}} = 1.006(30) + 0.01626[2501 + 1.86(30)] = 30.18 + 41.58 = 71.76\ \text{kJ/kg d.a.}$$
> $$h_{\text{board}} = 1.0(30) + 0.01626(2555.6) = 30.00 + 41.56 = 71.56\ \text{kJ/kg d.a.}$$
>
> **(d) Specific volume and humid specific heat ($T = 30 + 273.15 = 303.15\ \text{K}$):**
> $$v = \frac{R_a T}{P_a} = \frac{(0.2870)(303.15)}{97.45} = 0.8928\ \text{m}^3/\text{kg d.a.}$$
> $$c_{p,m} = 1.005 + 1.86(0.01626) = 1.035\ \text{kJ/kg d.a.}\cdot\text{K}$$
>
> > [!success] Answer
> > (a) $\omega = 0.01626\ \text{kg/kg d.a.}$, $\omega_s = 0.02759\ \text{kg/kg d.a.}$ (b) $\mu = 58.95\%$. (c) $h = 71.71\ \text{kJ/kg d.a.}$ (Çengel), $71.76$ (ASHRAE), $71.56$ (board shortcut, within $0.21\%$). (d) $v = 0.8928\ \text{m}^3/\text{kg d.a.}$, $c_{p,m} = 1.035\ \text{kJ/kg d.a.}\cdot\text{K}$.

## 3. Dew-point and wet-bulb temperatures

Humidity ratio $\omega$ and relative humidity $\phi$ cannot be measured directly with an ordinary thermometer. To fix a moist-air state from laboratory or field instruments, engineers rely on three temperature scales: the **dry-bulb temperature** ($T_{\text{db}}$), the **dew-point temperature** ($T_{\text{dp}}$), and the **wet-bulb temperature** ($T_{\text{wb}}$).

### 3.1 Dew-point temperature ($T_{\text{dp}}$)

Consider cooling unsaturated moist air at constant total pressure $P$ without adding or removing moisture. Because $\omega$ and $P$ stay constant, the vapor partial pressure $P_v = \omega P / (0.622 + \omega)$ also stays constant. On the water $T$-$s$ diagram (Figure 1), the vapor moves downward along the $P_v = \text{const}$ isobar from State 1 until it hits the saturated vapor curve at State 2. That saturation temperature is the **dew-point temperature** *(Çengel Eq. 14-13, p. 730)*:

$$T_{\text{dp}} = T_{\text{sat}}(P_v)$$

Cooling below $T_{\text{dp}}$ forces vapor to condense onto any surface colder than $T_{\text{dp}}$ (such as uninsulated chilled-water pipes, cold window glass, or evaporator coils); $P_v$ and $\omega$ then fall along the saturation line. Because $T_{\text{dp}}$ depends only on $P_v$, sensible heating or cooling above the dew point never changes $T_{\text{dp}}$.

> [!example] Worked Example 3. Window condensation and dew point (Çengel Example 14-2, pp. 730–731)
> A house contains air at $20\,{}^\circ\text{C}$ and $75\%$ relative humidity. Below what inner window-surface temperature will moisture begin condensing on the glass?
>
> **Property at $20\,{}^\circ\text{C}$ (Çengel Table A-4):** $P_g = 2.3392\ \text{kPa}$.
>
> **Step 1. Find vapor partial pressure:**
> $$P_v = \phi P_g(20\,{}^\circ\text{C}) = (0.75)(2.3392) = 1.754\ \text{kPa}$$
>
> **Step 2. Look up saturation temperature at $P_v$ (Table A-4 interpolation between $15\,{}^\circ\text{C}$ at $1.7057\ \text{kPa}$ and $20\,{}^\circ\text{C}$ at $2.3392\ \text{kPa}$, or exact saturation curve):**
> $$T_{\text{dp}} = T_{\text{sat}}(1.754\ \text{kPa}) = 15.4\,{}^\circ\text{C}$$
>
> > [!success] Answer
> > Condensation begins when the inner window surface drops to $15.4\,{}^\circ\text{C}$ or lower.

### 3.2 Adiabatic saturation temperature ($T^*$) and wet-bulb temperature ($T_{\text{wb}}$)

Measuring $T_{\text{dp}}$ accurately in the field requires a chilled-mirror hygrometer. A simpler thermodynamic concept is the **adiabatic saturator** (Figure 3a): a long, insulated channel holding a pool of liquid water *(Çengel §14-4, pp. 731–732; Arora §14.5, pp. 461–462)*. Unsaturated air enters at $(T_1, \omega_1, h_1)$. As water evaporates into the airstream, the latent heat of vaporization comes from the air itself, cooling the air while raising its moisture content until it exits saturated ($\phi_2 = 100\%$) at the **adiabatic saturation temperature** (also called the **thermodynamic wet-bulb temperature**) $T_2 = T^*$.

![[psychro-03-adiabatic-saturator.webp|540]]
*Fig. 3. (a) Steady-flow adiabatic saturator defining the thermodynamic wet-bulb temperature $T^*$ via mass and energy conservation. (b) Wetted-wick wet-bulb thermometer where convective sensible heat inflow balances evaporative latent heat outflow across the air boundary film.*

With makeup water supplied at $T_2$ ($\dot{Q} = 0$, $\dot{W} = 0$, $\Delta ke \approx \Delta pe \approx 0$), steady-flow mass and energy balances per unit mass of dry air give:

- **Dry-air mass balance:** $\dot{m}_{a1} = \dot{m}_{a2} = \dot{m}_a$
- **Water mass balance:** $\dot{m}_f = \dot{m}_a(\omega_2 - \omega_1)$
- **Energy balance:** $\dot{m}_a h_1 + \dot{m}_f h_{f2} = \dot{m}_a h_2 \implies h_1 + (\omega_2 - \omega_1) h_{f2} = h_2$

Substituting $h_1 = c_{p,a} T_1 + \omega_1 h_{g1}$, $h_2 = c_{p,a} T_2 + \omega_2 h_{g2}$, and $h_{g2} - h_{f2} = h_{fg2}$ isolates the inlet humidity ratio $\omega_1$ *(Çengel Eqs. 14-14 and 14-15, p. 732)*:

$$\omega_1 = \frac{c_{p,a}(T_2 - T_1) + \omega_2 h_{fg2}}{h_{g1} - h_{f2}} \qquad \text{where} \qquad \omega_2 = \frac{0.622\,P_{g2}}{P - P_{g2}}$$

Because $T^*$ depends solely on the inlet thermodynamic state $(T_1, \omega_1, P)$, **the adiabatic saturation temperature $T^*$ is a true thermodynamic property**.

In practice, engineers measure the **wet-bulb temperature** ($T_{\text{wb}}$) with a **sling psychrometer**: a dry-bulb thermometer mounted beside a second thermometer whose bulb is wrapped in a water-soaked cotton wick and spun in air (Figure 3b). Evaporation cools the wick until convective sensible heat transfer from the air equals evaporative latent heat transfer away from the wick *(Arora §14.4, pp. 460–461)*:

$$h_c A (T_{\text{db}} - T_{\text{wb}}) = k_w A h_{fg,\text{wb}} (\omega_{\text{wb}} - \omega) \implies T_{\text{wb}} = T_{\text{db}} - \frac{k_w h_{fg,\text{wb}}}{h_c}(\omega_{\text{wb}} - \omega)$$

Comparing this heat-and-mass-transfer balance against the adiabatic saturation approximation $T^* \approx T_{\text{db}} - \frac{h_{fg}^*}{c_{p,m}}(\omega^* - \omega)$ reveals the dimensionless **Lewis number** *(Arora Eq. 14.46, p. 463)*:

$$\text{Le} = \frac{h_c}{k_w c_{p,m}} = \left(\frac{\alpha}{D_{AB}}\right)^{2/3}$$

Strictly speaking, $T_{\text{wb}}$ is a transport-equilibrium reading, not a thermodynamic property. For an **air-water vapor mixture at atmospheric pressure**, however, the thermal diffusivity $\alpha$ and mass diffusivity $D_{AB}$ nearly match, so $\text{Le} \approx 0.945 \approx 1$. Because $\text{Le} \approx 1$, the measured wet-bulb temperature $T_{\text{wb}}$ equals the thermodynamic adiabatic saturation temperature $T^*$ within about $0.1\,{}^\circ\text{C}$, so $T_{\text{wb}}$ can be plugged directly into Çengel's adiabatic saturation equation in place of $T_2$. For other gas-vapor mixtures (such as air-ethanol or air-toluene), $\text{Le} \ne 1$ and $T_{\text{wb}} \ne T^*$.

> [!tip] Quick fact
> The **wet-bulb depression** is $\text{WBD} = T_{\text{db}} - T_{\text{wb}}$ *(PIPE Day 9, p. 44)*. For any moist-air state, $T_{\text{dp}} \le T_{\text{wb}} \le T_{\text{db}}$. When air is saturated ($\phi = 100\%$), evaporation stops, $\text{WBD} = 0$, and all three temperatures coincide: $T_{\text{db}} = T_{\text{wb}} = T_{\text{dp}}$.

### 3.3 Empirical psychrometric equations (Carrier and Apjohn)

When a board problem supplies only $T_{\text{db}}$, $T_{\text{wb}}$, barometric pressure $P$, and saturation pressures $P_g(T_{\text{wb}})$ without steam-table enthalpies $h_f$ and $h_{fg}$, empirical correlations give $P_v$ directly *(Arora §14.5.2, Eqs. 14.47 and 14.49, p. 463; PIPE Day 9, p. 43)*:

- **Carrier equation** (temperatures in ${}^\circ\text{C}$; pressures $P$, $P_{g,\text{wb}}$, $P_v$ in any consistent unit such as $\text{kPa}$ or $\text{mmHg}$):
  $$P_v = P_{g,\text{wb}} - \frac{(P - P_{g,\text{wb}})(T_{\text{db}} - T_{\text{wb}})(1.8)}{2800 - 1.3(1.8\,T_{\text{db}} + 32)}$$
- **Modified Apjohn equation** (temperatures in ${}^\circ\text{C}$; pressures in consistent units):
  $$P_v = P_{g,\text{wb}} - \frac{1.8\,P(T_{\text{db}} - T_{\text{wb}})}{2700}$$

> [!example] Worked Example 4. Sling psychrometer analysis via adiabatic saturation and Carrier's equation (Çengel Example 14-3, p. 733)
> A sling psychrometer in atmospheric air at $101.325\ \text{kPa}$ reads $T_{\text{db}} = 25\,{}^\circ\text{C}$ and $T_{\text{wb}} = 15\,{}^\circ\text{C}$. Determine (a) humidity ratio $\omega_1$, (b) relative humidity $\phi_1$, (c) enthalpy $h_1$ and dew point $T_{\text{dp}}$, and (d) cross-check $P_v$ and $\phi_1$ using Carrier's equation.
>
> **Properties (Çengel Table A-4):**
> - At $T_2 = T_{\text{wb}} = 15\,{}^\circ\text{C}$: $P_{g2} = 1.7057\ \text{kPa}$, $h_{f2} = 62.982\ \text{kJ/kg}$, $h_{fg2} = 2465.4\ \text{kJ/kg}$.
> - At $T_1 = T_{\text{db}} = 25\,{}^\circ\text{C}$: $P_{g1} = 3.1698\ \text{kPa}$, $h_{g1} = 2546.5\ \text{kJ/kg}$.
>
> **(a) Humidity ratio via adiabatic saturation:**
> $$\omega_2 = \frac{0.622\,P_{g2}}{P - P_{g2}} = \frac{0.622(1.7057)}{101.325 - 1.7057} = 0.01065\ \text{kg/kg d.a.}$$
> $$\omega_1 = \frac{c_{p,a}(T_2 - T_1) + \omega_2 h_{fg2}}{h_{g1} - h_{f2}} = \frac{1.005(15 - 25) + (0.01065)(2465.4)}{2546.5 - 62.982} = \frac{-10.05 + 26.26}{2483.5} = 0.00653\ \text{kg/kg d.a.}$$
>
> **(b) Relative humidity:**
> $$\phi_1 = \frac{\omega_1 P}{(0.622 + \omega_1)\,P_{g1}} = \frac{(0.006526)(101.325)}{(0.622 + 0.006526)(3.1698)} = 0.3319 = 33.2\%$$
>
> **(c) Enthalpy and dew point:**
> $$h_1 = 1.005(25) + (0.006526)(2546.5) = 25.13 + 16.62 = 41.74\ \text{kJ/kg d.a.}$$
> $$P_{v1} = \phi_1 P_{g1} = (0.3319)(3.1698) = 1.052\ \text{kPa} \implies T_{\text{dp}} = T_{\text{sat}}(1.052\ \text{kPa}) = 7.7\,{}^\circ\text{C}$$
>
> **(d) Cross-check with Carrier's equation:**
> $$P_v = 1.7057 - \frac{(101.325 - 1.7057)(25 - 15)(1.8)}{2800 - 1.3[1.8(25) + 32]} = 1.7057 - \frac{1793.1}{2699.9} = 1.042\ \text{kPa}$$
> $$\phi_{1,\text{Carrier}} = \frac{1.042}{3.1698} = 32.9\% \qquad \text{and} \qquad \omega_{1,\text{Carrier}} = 0.622\frac{1.042}{101.325 - 1.042} = 0.00646\ \text{kg/kg d.a.}$$
>
> > [!success] Answer
> > (a) $\omega_1 = 0.00653\ \text{kg/kg d.a.}$ (b) $\phi_1 = 33.2\%$. (c) $h_1 = 41.74\ \text{kJ/kg d.a.}$ (Çengel rounds to $41.8$), $T_{\text{dp}} = 7.7\,{}^\circ\text{C}$. (d) Carrier's equation gives $P_v = 1.042\ \text{kPa}$ and $\phi_1 = 32.9\%$, which agrees within $0.3$ percentage points.

## 4. Anatomy and reading of the psychrometric chart

By the Gibbs phase rule for a two-component, single-phase gas mixture ($C = 2$, $P_{\text{phases}} = 1$), the number of independent intensive properties required to fix the thermodynamic state is $F = C - P_{\text{phases}} + 2 = 3$. Once the total barometric pressure $P$ is fixed (usually standard sea level, $P = 101.325\ \text{kPa}$), **any two independent intensive properties completely fix the state of moist air** *(Çengel §14-5, p. 734; Arora §14.6, p. 464)*. The **psychrometric chart** plots all remaining properties onto a single two-dimensional map so HVAC engineers can read states and trace processes without repeating steam-table algebra.

### 4.1 Geometry of the seven property families

Every curve or line on the standard SI psychrometric chart (Figure 4) is the graph of one equation from Sections 1–3 at fixed $P = 101.325\ \text{kPa}$:

| Property family | Visual geometry on chart | Governing equation at fixed $P$ |
|---|---|---|
| **Dry-bulb temperature** ($T_{\text{db}}$) | Vertical straight lines (horizontal axis, $0$–$50\,{}^\circ\text{C}$) | $T = \text{const}$ |
| **Humidity ratio** ($\omega$) and $P_v$ | Horizontal straight lines (right vertical axis, $\text{kg/kg d.a.}$ or $\text{g/kg d.a.}$) | $\omega = 0.622 P_v / (P - P_v)$ (one-to-one with $P_v$) |
| **Saturation curve** ($\phi = 100\%$) | Upper-left boundary curving steeply upward | $\omega_s(T) = 0.622 P_g(T) / [P - P_g(T)]$; here $T_{\text{db}} = T_{\text{wb}} = T_{\text{dp}}$ |
| **Relative humidity** ($\phi$) | Family of concave-up curves below saturation ($10\%$ to $90\%$) | $\omega = 0.622 \phi P_g(T) / [P - \phi P_g(T)]$ |
| **Wet-bulb temperature** ($T_{\text{wb}}$) | Straight lines sloping downward to the right from the saturation curve | $\omega \approx \omega^* - \frac{c_{p,m}}{h_{fg}^*}(T - T^*)$ |
| **Specific enthalpy** ($h$) | Straight lines sloping downward to the right, **nearly parallel** to $T_{\text{wb}}$ lines | $h = c_{p,a} T + \omega h_g(T)$ |
| **Specific volume** ($v$) | Steeper straight lines sloping downward to the right ($\text{m}^3/\text{kg d.a.}$) | $v = R_a(T + 273.15) / (P - P_v)$ |

![[psychro-04-psychrometric-chart-anatomy.webp|540]]
*Fig. 4. Computed standard sea-level SI psychrometric chart ($P = 101.325\ \text{kPa}$) displaying all seven property families and the graphical reading path for State P ($35\,{}^\circ\text{C}$ DB, $40\%$ RH) in Worked Example 5.*

### 4.2 Why constant-$h$ and constant-$T_{\text{wb}}$ lines almost coincide: enthalpy deviation

Rearranging the adiabatic saturation energy balance $h + (\omega^* - \omega) h_f^* = h^*$ gives the exact difference between the enthalpy $h$ at any unsaturated state $(T, \omega)$ and the saturated enthalpy $h^*$ at the same wet-bulb temperature $T^*$ *(Arora §14.6.5, p. 468)*:

$$D = h - h^* = (\omega - \omega^*)\,h_f^*$$

This quantity $D$ is called the **enthalpy deviation**. Because liquid water enthalpy $h_f^* \approx 4.186\,T^*$ is tiny compared to $h_{fg}^* \approx 2450\ \text{kJ/kg}$ and $(\omega - \omega^*)$ is negative (typically $-0.002$ to $-0.010\ \text{kg/kg d.a.}$), $D$ is small and negative. In Worked Example 4 ($25\,{}^\circ\text{C}$ DB, $15\,{}^\circ\text{C}$ WB), the saturated enthalpy at $15\,{}^\circ\text{C}$ is $h^* = 42.00\ \text{kJ/kg d.a.}$, while the true enthalpy is $h_1 = 41.74\ \text{kJ/kg d.a.}$. Their difference is $D = (0.00653 - 0.01065)(62.982) = -0.26\ \text{kJ/kg d.a.}$ (about $0.6\%$). That is why many textbook charts use the constant-$T_{\text{wb}}$ lines directly as approximate constant-$h$ lines, while precision ASHRAE charts print dashed enthalpy-deviation contours so the user reads $h = h^* + D$.

### 4.3 Step-by-step protocol for reading any state on the chart

1. **Confirm barometric pressure:** Check that $P \approx 101.325\ \text{kPa}$ (sea level). If not, skip the sea-level chart and use equations (Section 5).
2. **Locate the state point:** Find the intersection of the two given independent properties, such as $(T_{\text{db}}, \phi)$, $(T_{\text{db}}, T_{\text{wb}})$, $(T_{\text{db}}, T_{\text{dp}})$, or $(T_{\text{wb}}, \phi)$. *(Note: $\omega$ and $T_{\text{dp}}$ are **not** independent at fixed $P$, because both are horizontal lines.)*
3. **Read $\omega$:** Move horizontally right to the vertical humidity-ratio axis.
4. **Read $T_{\text{dp}}$:** Move horizontally left to the saturation curve ($\phi = 100\%$) and read the temperature there.
5. **Read $T_{\text{wb}}$:** Follow the sloping constant-$T_{\text{wb}}$ line up and left to the saturation curve.
6. **Read $h$:** Follow the constant-$h$ line (or parallel to the $T_{\text{wb}}$ line, applying $D$ if shown) up and left to the diagonal enthalpy scale beyond the saturation curve.
7. **Read $v$:** Interpolate linearly between the two adjacent steep constant-$v$ lines straddling the state point.

> [!example] Worked Example 5. Reading the psychrometric chart vs. exact equations (Çengel Example 14-4, p. 735)
> Room air is at $101.325\ \text{kPa}$, $T_{\text{db}} = 35\,{}^\circ\text{C}$, and $\phi = 40\%$. Using the psychrometric chart (Figure 4), read (a) humidity ratio $\omega$, (b) enthalpy $h$, (c) wet-bulb temperature $T_{\text{wb}}$, (d) dew-point temperature $T_{\text{dp}}$, and (e) specific volume $v$, then compare every reading against exact equations.
>
> **Graphical readings from Figure 4 (State P at $35\,{}^\circ\text{C}$ vertical line $\cap$ $40\%$ RH curve):**
> - Horizontal right to $\omega$ axis: $\omega \approx 14.2\ \text{g/kg d.a.} = 0.0142\ \text{kg/kg d.a.}$
> - Diagonal up-left to enthalpy scale: $h \approx 71.5\ \text{kJ/kg d.a.}$
> - Up-left along constant-$T_{\text{wb}}$ line to saturation curve: $T_{\text{wb}} \approx 24.0\,{}^\circ\text{C}$
> - Horizontal left to saturation curve: $T_{\text{dp}} \approx 19.4\,{}^\circ\text{C}$
> - Interpolating between $v = 0.85$ and $v = 0.90\ \text{m}^3/\text{kg d.a.}$: $v \approx 0.893\ \text{m}^3/\text{kg d.a.}$
>
> **Exact analytical verification ($P_g(35\,{}^\circ\text{C}) = 5.6291\ \text{kPa}$, $h_g = 2564.6\ \text{kJ/kg}$):**
> $$P_v = (0.40)(5.6291) = 2.252\ \text{kPa} \implies P_a = 101.325 - 2.252 = 99.073\ \text{kPa}$$
> $$\omega = 0.622 \frac{2.252}{99.073} = 0.01414\ \text{kg/kg d.a.}$$
> $$h = 1.005(35) + (0.01414)(2564.6) = 35.18 + 36.26 = 71.43\ \text{kJ/kg d.a.}$$
> $$T_{\text{dp}} = T_{\text{sat}}(2.252\ \text{kPa}) = 19.39\,{}^\circ\text{C}$$
> $$v = \frac{(0.2870)(35 + 273.15)}{99.073} = 0.8927\ \text{m}^3/\text{kg d.a.}$$
> *(Solving the adiabatic saturation equation numerically yields $T_{\text{wb}} = 23.93\,{}^\circ\text{C}$.)*
>
> > [!success] Answer
> > Chart readings (exact values in parentheses): (a) $\omega = 0.0142$ ($0.01414$) $\text{kg/kg d.a.}$, (b) $h = 71.5$ ($71.43$) $\text{kJ/kg d.a.}$, (c) $T_{\text{wb}} = 24.0$ ($23.93$) ${}^\circ\text{C}$, (d) $T_{\text{dp}} = 19.4$ ($19.39$) ${}^\circ\text{C}$, (e) $v = 0.893$ ($0.8927$) $\text{m}^3/\text{kg d.a.}$ All chart readings match exact equations within $0.5\%$.

## 5. Altitude effects and bridge to air-conditioning processes

Every line on the standard psychrometric chart is built for $P = 101.325\ \text{kPa}$ (sea level). At higher elevations, atmospheric pressure drops substantially: at $760\ \text{m}$ elevation, $P \approx 92.4\ \text{kPa}$ ($693\ \text{mmHg}$); at $1500\ \text{m}$ (roughly Baguio City), $P \approx 84.6\ \text{kPa}$ ($635\ \text{mmHg}$); at $2280\ \text{m}$, $P \approx 76.9\ \text{kPa}$ ($577\ \text{mmHg}$) *(Arora §14.6.6, Table 14.2, p. 469)*.

Lowering total pressure $P$ at a fixed dry-bulb temperature $T$ and relative humidity $\phi$ produces a counterintuitive effect that frequently traps students:

- **Vapor partial pressure $P_v = \phi P_g(T)$ does not change**, because $P_g(T)$ is a function of temperature alone.
- **Dry-air partial pressure $P_a = P - P_v$ drops**, so the denominator in both $\omega = 0.622\,P_v / (P - P_v)$ and $v = R_a T / (P - P_v)$ gets smaller.
- **Humidity ratio $\omega$, enthalpy $h$, and specific volume $v$ all increase.** At high altitude, each kilogram of dry air occupies a larger volume and carries more water vapor at the same $(T_{\text{db}}, \phi)$, shifting the entire saturation curve and every constant-$\phi$ curve upward on the $\omega$-$T_{\text{db}}$ plane (Figure 5).

![[psychro-05-altitude-pressure-effect.webp|500]]
*Fig. 5. Upward shift of the $\phi = 100\%$ and $\phi = 60\%$ curves when barometric pressure drops from sea level ($101.325\ \text{kPa}$) to $84.6\ \text{kPa}$ ($\approx 1500\ \text{m}$ elevation). At $25\,{}^\circ\text{C}$ and $60\%$ RH, both $\omega$ and $v$ rise by $20.2\%$.*

In HVAC design, using a sea-level chart for a $1500\ \text{m}$ site underpredicts $\omega$ and $v$ by roughly $20\%$, which undersizes fans ($\dot{V} = \dot{m}_a v$) and miscalculates latent cooling loads. Whenever barometric pressure departs from $101.325\ \text{kPa}$ by more than about $3\ \text{kPa}$ (elevation above $300\ \text{m}$), either use an altitude-specific psychrometric chart or compute properties directly from the ideal-gas equations in Sections 1–3.

> [!example] Worked Example 6. Sea level vs. high altitude at identical temperature and relative humidity
> Compare the psychrometric state of outdoor air at $25\,{}^\circ\text{C}$ and $60\%$ RH in Manila (sea level, $P = 101.325\ \text{kPa}$) versus Baguio ($\approx 1500\ \text{m}$, $P = 84.6\ \text{kPa}$). Find $P_v$, $\omega$, $h$, and $v$ at both sites and compute the percentage increases.
>
> **Properties at $25\,{}^\circ\text{C}$ (Çengel Table A-4):** $P_g = 3.1698\ \text{kPa}$, $h_g = 2546.5\ \text{kJ/kg}$, $T = 298.15\ \text{K}$.
>
> **Vapor partial pressure (identical at both sites):**
> $$P_v = (0.60)(3.1698) = 1.9019\ \text{kPa}$$
>
> **Sea level ($P = 101.325\ \text{kPa}$):**
> $$P_a = 101.325 - 1.9019 = 99.423\ \text{kPa}$$
> $$\omega_{\text{SL}} = 0.622 \frac{1.9019}{99.423} = 0.01190\ \text{kg/kg d.a.}$$
> $$h_{\text{SL}} = 1.005(25) + (0.01190)(2546.5) = 55.42\ \text{kJ/kg d.a.}$$
> $$v_{\text{SL}} = \frac{(0.2870)(298.15)}{99.423} = 0.8607\ \text{m}^3/\text{kg d.a.}$$
>
> **High altitude ($P = 84.6\ \text{kPa}$):**
> $$P_a = 84.6 - 1.9019 = 82.698\ \text{kPa}$$
> $$\omega_{\text{alt}} = 0.622 \frac{1.9019}{82.698} = 0.01430\ \text{kg/kg d.a.} \quad (+20.2\%)$$
> $$h_{\text{alt}} = 1.005(25) + (0.01430)(2546.5) = 61.55\ \text{kJ/kg d.a.} \quad (+11.1\%)$$
> $$v_{\text{alt}} = \frac{(0.2870)(298.15)}{82.698} = 1.0347\ \text{m}^3/\text{kg d.a.} \quad (+20.2\%)$$
>
> > [!success] Answer
> > At $84.6\ \text{kPa}$, $P_v$ stays $1.902\ \text{kPa}$, while $\omega$ rises from $0.01190$ to $0.01430\ \text{kg/kg d.a.}$ ($+20.2\%$), $h$ rises from $55.42$ to $61.55\ \text{kJ/kg d.a.}$ ($+11.1\%$), and $v$ rises from $0.8607$ to $1.0347\ \text{m}^3/\text{kg d.a.}$ ($+20.2\%$).

### 5.1 Bridge to air-conditioning processes

Once you can fix any single state point $(T_{\text{db}}, \omega, h, v, T_{\text{wb}}, T_{\text{dp}})$ by equation or chart, every air-conditioning process becomes a directed path from state 1 to state 2 on the same chart:
- **Horizontal move** ($\omega = \text{const}$, $T_{\text{dp}} = \text{const}$): sensible heating (right, $\phi$ drops) or sensible cooling above $T_{\text{dp}}$ (left, $\phi$ rises).
- **Up-left along constant $T_{\text{wb}}$** ($h \approx \text{const}$): evaporative cooling / adiabatic humidification.
- **Down-left toward the saturation curve**: cooling and dehumidifying across a chilled coil (condensing water out of the air).

Full steady-flow energy and moisture balances for all eight basic processes, sensible heat factor (SHF), adiabatic mixing of two airstreams, cooling-coil bypass factor (BPF) and apparatus dew point (ADP), cooling towers, and dryers are developed in [[Psychrometrics and Air Conditioning Processes]].

## 6. Self-checks

> [!question]- Self-check 1. Why can water vapor in moist air be treated as an ideal gas even when the air is 100% saturated?
> At air-conditioning temperatures ($-10\,{}^\circ\text{C}$ to $50\,{}^\circ\text{C}$), the saturation pressure of water is very low ($P_g \le 12.35\ \text{kPa}$). At such low pressures, intermolecular forces occupy a negligible fraction of the total energy, so water vapor obeys $P_v v_v = R_v T$ and $h_v \approx h_g(T)$ within $0.2\%$, even on the saturated vapor line.

> [!question]- Self-check 2. Air at $20\,{}^\circ\text{C}$ and $50\%$ RH is heated sensibly to $35\,{}^\circ\text{C}$ at constant pressure. Which properties stay constant, which rise, and which fall?
> **Stay constant:** humidity ratio $\omega$, vapor partial pressure $P_v$, and dew-point temperature $T_{\text{dp}}$ (no moisture enters or leaves).
> **Rise:** dry-bulb temperature $T_{\text{db}}$, enthalpy $h$, wet-bulb temperature $T_{\text{wb}}$, and specific volume $v$.
> **Fall:** relative humidity $\phi$ and degree of saturation $\mu$ (because $P_g(T)$ increases steeply with $T$ while $P_v$ stays fixed).

> [!question]- Self-check 3. Compute the specific volume of moist air at $40\,{}^\circ\text{C}$, $\omega = 0.015\ \text{kg/kg d.a.}$, and $P = 100\ \text{kPa}$ *(PIPE Day 9, p. 45)*.
> First find $P_v$:
> $$P_v = \frac{\omega P}{0.622 + \omega} = \frac{(0.015)(100)}{0.622 + 0.015} = 2.355\ \text{kPa}$$
> Then find $P_a = 100 - 2.355 = 97.645\ \text{kPa}$ and $T = 40 + 273.15 = 313.15\ \text{K}$:
> $$v = \frac{R_a T}{P_a} = \frac{(0.2870)(313.15)}{97.645} = 0.9204\ \text{m}^3/\text{kg dry air}$$

> [!question]- Self-check 4. Why is the wet-bulb temperature $T_{\text{wb}}$ nearly equal to the adiabatic saturation temperature $T^*$ for air-water vapor, and does that hold for all gas-vapor mixtures?
> Because the Lewis number $\text{Le} = h_c / (k_w c_{p,m}) = (\alpha / D_{AB})^{2/3}$ happens to be $\approx 0.945 \approx 1$ for air-water vapor at atmospheric pressure, making the convective heat-transfer and evaporative mass-transfer balance coincide numerically with the adiabatic saturation energy balance. It does **not** hold in general: for mixtures like air-ethanol or air-toluene, $\text{Le} \ne 1$ and $T_{\text{wb}} \ne T^*$.

> [!question]- Self-check 5. If air has $T_{\text{db}} = 35\,{}^\circ\text{C}$ and $T_{\text{wb}} = 18\,{}^\circ\text{C}$, what is its wet-bulb depression in ${}^\circ\text{F}$?
> Wet-bulb depression is a **temperature difference**, not an absolute temperature reading, so do **not** add $32$:
> $$\text{WBD} = (35 - 18)\ \text{K} = 17\,{}^\circ\text{C} \times 1.8 = 30.6\,{}^\circ\text{F}$$

> [!question]- Self-check 6. Can you fix a moist-air state on a sea-level psychrometric chart if you are given only $\omega = 0.012\ \text{kg/kg d.a.}$ and $T_{\text{dp}} = 16.9\,{}^\circ\text{C}$?
> **No.** At a fixed barometric pressure $P$, $\omega$ and $T_{\text{dp}}$ are dependent properties (both correspond to the same horizontal line $P_v = \text{const}$). You need a second **independent** property such as $T_{\text{db}}$, $T_{\text{wb}}$, $\phi$, $h$, or $v$.

> [!question]- Self-check 7. Moist air at $27\,{}^\circ\text{C}$ has $\omega = 0.030\ \text{kg/kg d.a.}$ and $h_g(27\,{}^\circ\text{C}) = 2550.8\ \text{kJ/kg}$. Compute $h$ using both Çengel ($c_{p,a} = 1.005$) and the board shortcut ($c_{p,a} = 1.0$).
> $$h_{\text{Çengel}} = 1.005(27) + (0.030)(2550.8) = 27.14 + 76.52 = 103.66\ \text{kJ/kg d.a.}$$
> $$h_{\text{board}} = 1.0(27) + (0.030)(2550.8) = 27.00 + 76.52 = 103.52\ \text{kJ/kg d.a.}$$
> The difference is only $0.14\ \text{kJ/kg d.a.}$ ($0.13\%$).

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Room state and masses from $(T_{\text{db}}, \phi, P)$
1. Compute $P_v = \phi P_g$ and $P_a = P - P_v$ immediately.
2. Plug into $\omega = 0.622\,P_v / P_a$. Check units: $\omega$ is typically $0.004$ to $0.030\ \text{kg/kg d.a.}$ (if you get $14$, that is $\text{g/kg}$, not $\text{kg/kg}$).
3. For enthalpy: $h = 1.005\,T + \omega h_g$ (use $T$ in ${}^\circ\text{C}$; if $h_g$ is not given, use $2501 + 1.86\,T$).
4. For specific volume or room dry-air mass: convert $T$ to Kelvin ($T + 273.15$), use **$P_a$** (never total $P$!) in $v = 0.2870\,T / P_a$, then $m_a = V / v$ and $m_v = \omega m_a$.

### Pattern 2: Vapor pressure and specific volume from $(\omega, P, T_{\text{db}})$
1. Invert the humidity-ratio formula first: $P_v = \omega P / (0.622 + \omega)$.
2. Then $\phi = P_v / P_g(T_{\text{db}})$, $P_a = P - P_v$, and $v = 0.2870\,(T_{\text{db}} + 273.15) / P_a$.

### Pattern 3: Sling psychrometer calculation from $(T_{\text{db}}, T_{\text{wb}}, P)$
1. If steam-table $h_{f2}, h_{fg2}, h_{g1}$ are provided, use the exact adiabatic saturation formula: compute $\omega_2 = 0.622 P_{g2} / (P - P_{g2})$, then $\omega_1 = [1.005(T_2 - T_1) + \omega_2 h_{fg2}] / (h_{g1} - h_{f2})$.
2. If only $P_{g,\text{wb}}$ and $P_{g,\text{db}}$ are provided (no enthalpies), use Carrier's equation to get $P_v$, then $\phi = P_v / P_{g,\text{db}}$ and $\omega = 0.622 P_v / (P - P_v)$.

### Pattern 4: Dew-Point and Condensation Check
1. Find $P_v$ (from $\phi P_g$ or from $\omega P / (0.622 + \omega)$).
2. Read $T_{\text{dp}} = T_{\text{sat}}(P_v)$ from steam tables (or move horizontally left to the saturation curve on the chart). Condensation occurs on any surface with $T_{\text{surface}} < T_{\text{dp}}$.

### Pattern 5: Degree of Saturation ($\mu$) vs. Relative Humidity ($\phi$)
1. Remember $\mu = \omega / \omega_s = \phi (1 - P_g/P)/(1 - P_v/P)$.
2. Quick sanity check: $\mu$ must always be **slightly less than** $\phi$ for unsaturated air. If a choice gives $\mu > \phi$, eliminate it immediately.

## Appendix A. Formula sheet

### Ideal-gas mixture and partial-pressure relations

| Quantity | Formula | Units / Constants |
|---|---|---|
| Dalton's law | $P = P_a + P_v$ | $\text{kPa}$ (std. sea level $101.325\ \text{kPa}$) |
| Specific volume (per kg dry air) | $v = \dfrac{V}{m_a} = \dfrac{R_a T}{P_a} = \dfrac{R_a T}{P - P_v}$ | $\text{m}^3/\text{kg d.a.}$, $R_a = 0.2870\ \text{kJ/kg}\cdot\text{K}$, $T$ in $\text{K}$ |
| Moist-air density | $\rho = \dfrac{m_a + m_v}{V} = \rho_a + \rho_v = \dfrac{1 + \omega}{v}$ | $\text{kg moist air}/\text{m}^3$ |
| Dry-air & vapor masses | $m_a = \dfrac{P_a V}{R_a T}$, $m_v = \dfrac{P_v V}{R_v T} = \omega m_a$ | $\text{kg}$, $R_v = 0.4615\ \text{kJ/kg}\cdot\text{K}$ |

### Humidity and enthalpy relations

| Quantity | Formula | Notes |
|---|---|---|
| Humidity ratio (specific humidity) | $\omega = \dfrac{m_v}{m_a} = 0.622 \dfrac{P_v}{P - P_v} = \dfrac{0.622\,\phi P_g}{P - \phi P_g}$ | $\text{kg H}_2\text{O}/\text{kg d.a.}$ ($M_v/M_a \approx 0.622$) |
| Vapor partial pressure from $\omega$ | $P_v = \dfrac{\omega P}{0.622 + \omega}$ | Same pressure units as $P$ |
| Relative humidity | $\phi = \dfrac{P_v}{P_g(T)} = \dfrac{\omega P}{(0.622 + \omega) P_g(T)}$ | Dimensionless or $\%$ |
| Degree of saturation | $\mu = \dfrac{\omega}{\omega_s} = \phi \left(\dfrac{1 - P_g/P}{1 - P_v/P}\right)$ | Always $\mu \le \phi$ |
| Specific enthalpy (Çengel / Table A-4) | $h = c_{p,a} T + \omega h_g(T) \approx 1.005\,T + \omega(2500.9 + 1.82\,T)$ | $\text{kJ/kg d.a.}$, $T$ in ${}^\circ\text{C}$ |
| Specific enthalpy (ASHRAE / Board) | ASHRAE: $1.006\,T + \omega(2501 + 1.86\,T)$; Board: $1.0\,T + \omega h_g(T)$ | Agree within $0.3\%$ at room $T$ |
| Humid specific heat | $c_{p,m} = c_{p,a} + \omega c_{p,v} \approx 1.005 + 1.86\,\omega \approx 1.022$ | $\text{kJ/kg d.a.}\cdot\text{K}$ |

### Dew-point, adiabatic saturation, wet-bulb, and enthalpy deviation

| Quantity | Formula | Notes |
|---|---|---|
| Dew-point temperature | $T_{\text{dp}} = T_{\text{sat}}(P_v)$ | Constant-$P_v$ saturation temperature |
| Wet-bulb depression | $\text{WBD} = T_{\text{db}} - T_{\text{wb}}$ | Zero at $\phi = 100\%$ ($\Delta T_F = 1.8\,\Delta T_C$) |
| Adiabatic saturation ($\omega_1$) | $\omega_1 = \dfrac{c_{p,a}(T_2 - T_1) + \omega_2 h_{fg2}}{h_{g1} - h_{f2}}$, $\omega_2 = \dfrac{0.622 P_{g2}}{P - P_{g2}}$ | Exact energy balance; $T_2 = T^* \approx T_{\text{wb}}$ |
| Lewis number | $\text{Le} = \dfrac{h_c}{k_w c_{p,m}} = \left(\dfrac{\alpha}{D_{AB}}\right)^{2/3}$ | $\approx 0.945 \approx 1$ for air-water vapor |
| Carrier equation | $P_v = P_{g,\text{wb}} - \dfrac{(P - P_{g,\text{wb}})(T_{\text{db}} - T_{\text{wb}})(1.8)}{2800 - 1.3(1.8\,T_{\text{db}} + 32)}$ | $T$ in ${}^\circ\text{C}$, consistent pressure units |
| Modified Apjohn equation | $P_v = P_{g,\text{wb}} - \dfrac{1.8\,P(T_{\text{db}} - T_{\text{wb}})}{2700}$ | $T$ in ${}^\circ\text{C}$, consistent pressure units |
| Enthalpy deviation | $D = h - h^* = (\omega - \omega^*)\,h_f^*$ | Small negative correction on precision charts |

## Appendix B. Board traps

1. **Using total pressure $P$ instead of dry-air partial pressure $P_a$ in $v = R_a T / P_a$.** Substituting $P$ instead of $P - P_v$ underestimates specific volume by $2\%$ to $5\%$ in humid air. Always subtract $P_v$ first.
2. **Confusing specific volume $v$ (per kg dry air) with reciprocal moist-air density $1/\rho$.** On every psychrometric chart, $v = V / m_a$. The moist-air density is $\rho = (1 + \omega)/v$, not $1/v$.
3. **Treating moist air as heavier than dry air.** Water vapor ($M = 18.015$) is lighter than dry air ($M = 28.97$). At the same $(T, P)$, humid air has **lower** density than dry air.
4. **Adding $32$ when converting wet-bulb depression from ${}^\circ\text{C}$ to ${}^\circ\text{F}$.** Wet-bulb depression is a temperature interval $\Delta T$, so $\text{WBD}_{{}^\circ\text{F}} = 1.8\,\text{WBD}_{{}^\circ\text{C}}$ without $+32$.
5. **Plugging Celsius into $v = R_a T / P_a$ or Kelvin into $h = 1.005\,T + \omega h_g$.** Ideal-gas $P$-$v$-$T$ relations require **Kelvin** ($T + 273.15$); psychrometric enthalpy datum formulas require **Celsius** ($0\,{}^\circ\text{C}$ reference).
6. **Using a sea-level ($101.325\ \text{kPa}$) psychrometric chart when a problem specifies $P = 95\ \text{kPa}$, $90\ \text{kPa}$, or $85\ \text{kPa}$.** Non-standard barometric pressure shifts $\omega$, $h$, and $v$ by up to $20\%$ at $1500\ \text{m}$; always use the equations when $P \ne 101.325\ \text{kPa}$.
7. **Reading $P_g$ at the wrong temperature.** Relative humidity $\phi = P_v / P_g(T_{\text{db}})$ uses saturation pressure at the **dry-bulb** temperature, while adiabatic saturation $\omega_2$ and Carrier's equation use $P_g(T_{\text{wb}})$ at the **wet-bulb** temperature.
8. **Mixing up $\text{g/kg}$ and $\text{kg/kg}$ for $\omega$.** Charts often label the right axis in $\text{g H}_2\text{O}/\text{kg d.a.}$ (e.g., $14.2$). Divide by $1000$ ($0.0142$) before multiplying by $h_g$ in $\text{kJ/kg}$.

## Appendix C. Source index

### Çengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (2015), Ch. 14

| Book pages (PDF pp.) | Section / Item | Where covered in this pack |
|---|---|---|
| pp. 725–727 (752–754) | §14-1 Dry and Atmospheric Air, Eqs. 14-1 to 14-5 | §1, §2.2 |
| pp. 727–729 (754–756) | §14-2 Specific and Relative Humidity, Eqs. 14-6 to 14-12, Ex. 14-1 | §1 (Ex. 1), §2.1, §2.2 |
| pp. 729–731 (756–758) | §14-3 Dew-Point Temperature, Eq. 14-13, Ex. 14-2 | §3.1 (Ex. 3) |
| pp. 731–734 (758–761) | §14-4 Adiabatic Saturation and Wet-Bulb Temperatures, Eqs. 14-14 to 14-15, Ex. 14-3 | §3.2 (Ex. 4) |
| pp. 734–735 (761–762) | §14-5 The Psychrometric Chart, Ex. 14-4 | §4.1, §4.3 (Ex. 5) |

### C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009), Ch. 14

| Book pages (PDF pp.) | Section / Item | Where covered in this pack |
|---|---|---|
| pp. 448–451 (476–479) | §14.2 Dalton, Amagat, Gibbs' theorem, gas constants | §1 |
| pp. 452–459 (480–487) | §14.3 Psychrometric properties, degree of saturation $\mu$, humid specific heat $c_{p,m}$, Ex. 14.3 | §2.1, §2.2 (Ex. 2) |
| pp. 459–464 (487–492) | §14.4–14.5 Wet-bulb temperature, Lewis relation ($\text{Le} \approx 0.945$), Carrier & Apjohn equations, Ex. 14.4 | §3.2, §3.3 (Ex. 4) |
| pp. 464–469 (492–497) | §14.6 Psychrometric chart construction, enthalpy deviation $D$, altitude Table 14.2 | §4.1, §4.2, §5 (Ex. 6) |

### PIPE Reviewer & Vault Cross-References

| Source | Pages / Link | Role in this pack |
|---|---|---|
| PIPE Reviewer, Day 9 | pp. 37–45 | Philippine board conventions ($h = c_p t + w h_g$, Apjohn, WBD, specific volume problem) |
| [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] | Prerequisite (`needs`) | Dalton's law, ideal-gas mixtures, Gibbs-Dalton enthalpy additivity |
| [[Properties of Pure Compressible Substances]] | Prerequisite (`needs`) | Water vapor dome, $T_{\text{sat}}$–$P_{\text{sat}}$, steam table A-4 ($h_f, h_{fg}, h_g$) |
| [[Psychrometrics and Air Conditioning Processes]] | Downstream pack | Eight AC processes, SHF, adiabatic mixing, coils (BPF/ADP), cooling towers, dryers |

### Figure manifest

| File | Section | Description |
|---|---|---|
| `psychro-01-vapor-ts-diagram.webp` | §1 | Low-pressure water $T$-$s$ diagram illustrating superheated vapor, dew point $T_{\text{dp}}$, saturation at $P_g$, and $h_v(T,P_v) \approx h_g(T)$ |
| `psychro-02-humidity-enthalpy-scaling.webp` | §2 | Two-panel computed plot: (a) $\phi - \mu$ divergence at $25, 40, 55\,{}^\circ\text{C}$; (b) sensible vs. vapor share of moist-air enthalpy at $30\,{}^\circ\text{C}$ |
| `psychro-03-adiabatic-saturator.webp` | §3 | Two-panel schematic: (a) steady-flow adiabatic saturator ($T^*$); (b) wetted-wick wet-bulb thermometer ($T_{\text{wb}}$) |
| `psychro-04-psychrometric-chart-anatomy.webp` | §4 | Computed $101.325\ \text{kPa}$ SI psychrometric chart showing all seven property families and Worked Example 5 reading path |
| `psychro-05-altitude-pressure-effect.webp` | §5 | Computed overlay comparing sea-level ($101.325\ \text{kPa}$) and high-altitude ($84.6\ \text{kPa}$, $\approx 1500\ \text{m}$) $\phi = 100\%$ and $60\%$ curves |
