---
type: drill-set
generated: drill_to_md
drill: acv-moist-air-thermodynamics-and
area: Power and Industrial Plant Engineering (PIPE)
subject: Air Conditioning and Ventilation
semester: 4th Year - 1st Semester
topic: "Moist Air Thermodynamics and Reading the Psychrometric Chart"
companion: "[[Moist Air Thermodynamics and Reading the Psychrometric Chart - Reviewer]]"
tags:
  - drill
---
# Moist Air Thermodynamics and Reading the Psychrometric Chart - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Moist Air Thermodynamics and Reading the Psychrometric Chart - Reviewer]].

## Formulas from memory

> [!question]- MA1F1. Dalton's law of partial pressures for moist air
> $$P = P_a + P_v$$ where $P$ is total barometric pressure, $P_a$ is dry-air partial pressure, and $P_v$ is water-vapor partial pressure (all in $\text{kPa}$).

> [!question]- MA1F2. Specific volume of moist air per unit mass of dry air ($v$)
> $$v = \frac{V}{m_a} = \frac{R_a T}{P_a} = \frac{R_a T}{P - P_v}$$ in $\text{m}^3/\text{kg d.a.}$, with $R_a = 0.2870\text{ kJ/(kg}\cdot\text{K)}$ and $T$ in $\text{K}$.

> [!question]- MA1F3. Total density of moist air ($\rho$) in terms of specific volume ($v$) and humidity ratio ($\omega$)
> $$\rho = \frac{m_a + m_v}{V} = \rho_a + \rho_v = \frac{1 + \omega}{v}$$ in $\text{kg moist air}/\text{m}^3$.

> [!question]- MA1F4. Humidity ratio ($\omega$) in terms of vapor pressure ($P_v$) and total pressure ($P$)
> $$\omega = \frac{m_v}{m_a} = 0.622\frac{P_v}{P - P_v} = \frac{0.622\,\phi P_g}{P - \phi P_g}$$ in $\text{kg H}_2\text{O}/\text{kg d.a.}$, where $0.622 = M_v / M_a$.

> [!question]- MA1F5. Vapor partial pressure ($P_v$) solved from humidity ratio ($\omega$) and total pressure ($P$)
> $$P_v = \frac{\omega P}{0.622 + \omega}$$ in the same pressure units as $P$.

> [!question]- MA1F6. Relative humidity ($\phi$) in terms of vapor pressure ($P_v$) and in terms of humidity ratio ($\omega$)
> $$\phi = \frac{P_v}{P_g(T)} = \frac{\omega P}{(0.622 + \omega) P_g(T)}$$ where $P_g(T)$ is the saturation pressure of water at the dry-bulb temperature $T$.

> [!question]- MA1F7. Degree of saturation ($\mu$) in terms of $\omega$ and in terms of relative humidity ($\phi$)
> $$\mu = \frac{\omega}{\omega_s} = \phi\left(\frac{1 - P_g/P}{1 - P_v/P}\right)$$ with $\mu \le \phi$ always.

> [!question]- MA1F8. Specific enthalpy of moist air per kilogram of dry air ($h$) under Çengel and ASHRAE conventions
> $$h = c_{p,a} T + \omega h_g(T) \approx 1.005\,T + \omega(2500.9 + 1.82\,T)$$ (ASHRAE: $1.006\,T + \omega(2501 + 1.86\,T)$), in $\text{kJ/kg d.a.}$ with $T$ in ${}^\circ\text{C}$.

> [!question]- MA1F9. Humid specific heat ($c_{p,m}$) of moist air
> $$c_{p,m} = c_{p,a} + \omega c_{p,v} \approx 1.005 + 1.86\,\omega$$ in $\text{kJ/(kg d.a.}\cdot\text{K)}$ (about $1.022\text{ kJ/(kg d.a.}\cdot\text{K)}$ at room conditions).

> [!question]- MA1F10. Adiabatic saturation equation for inlet humidity ratio ($\omega_1$) from $(T_1, T_2)$
> $$\omega_1 = \frac{c_{p,a}(T_2 - T_1) + \omega_2 h_{fg2}}{h_{g1} - h_{f2}} \quad \text{with} \quad \omega_2 = \frac{0.622 P_{g2}}{P - P_{g2}}$$ where state 2 is saturated at $T_2 = T^* \approx T_{\text{wb}}$.

> [!question]- MA1F11. Carrier empirical equation for vapor partial pressure ($P_v$) from $(T_{\text{db}}, T_{\text{wb}}, P)$ in SI
> $$P_v = P_{g,\text{wb}} - \frac{(P - P_{g,\text{wb}})(T_{\text{db}} - T_{\text{wb}})(1.8)}{2800 - 1.3(1.8\,T_{\text{db}} + 32)}$$ with temperatures in ${}^\circ\text{C}$ and pressures in consistent units.

> [!question]- MA1F12. Enthalpy deviation ($D$) between actual enthalpy ($h$) and saturated enthalpy ($h^*$) at the same wet-bulb temperature
> $$D = h - h^* = (\omega - \omega^*) h_f^*$$ in $\text{kJ/kg d.a.}$, which is small and negative for unsaturated air.


## Problems with fresh numbers

### MA1P1

A room with volume 115 $\text{m}^3$ contains moist air at $T_{\text{db}} = 22\,{}^\circ\text{C}$, $\phi = 70\%$, and total pressure $P = 100\text{ kPa}$. At $22\,{}^\circ\text{C}$, take $P_g = 2.6442\text{ kPa}$ and $h_g = 2,540.9\text{ kJ/kg}$ ($R_a = 0.2870\text{ kJ/(kg}\cdot\text{K)}$, $c_{p,a} = 1.005\text{ kJ/(kg}\cdot\text{K)}$).

> [!question]- Part 1. Find the dry-air partial pressure $P_a$ in $\text{kPa}$ and humidity ratio $\omega$ in $\text{kg H}_2\text{O}/\text{kg d.a.}$
> **Hint**
>
> $P_v = \phi P_g$, $P_a = P - P_v$, and $\omega = 0.622 P_v / P_a$.
>
> **Work**
>
> $P_v = (0.70)(2.6442) = 1.851\text{ kPa}$, $P_a = 100 - 1.851 = 98.15\text{ kPa}$, $\omega = 0.622(1.851/98.15) = 0.01173\text{ kg/kg d.a.}$
>
> **Answer:** $P_a = 98.15$ kPa; $omega = 0.01173$ kg/kg d.a.

> [!question]- Part 2. Find the specific enthalpy $h$ in $\text{kJ/kg d.a.}$ and specific volume $v$ in $\text{m}^3/\text{kg d.a.}$
> **Hint**
>
> Use $T$ in ${}^\circ\text{C}$ for $h = 1.005 T + \omega h_g$, and $T$ in $\text{K}$ with $P_a$ for $v = R_a T / P_a$.
>
> **Work**
>
> $h = 1.005(22) + (0.01173)(2,540.9) = 51.91\text{ kJ/kg d.a.}$; $v = (0.2870)(295.15)/(98.15) = 0.8631\text{ m}^3/\text{kg d.a.}$
>
> **Answer:** $h = 51.91$ kJ/kg d.a.; $v = 0.8631$ m^3/kg d.a.

> [!question]- Part 3. Find the mass of dry air $m_a$ and water vapor $m_v$ in the room (in $\text{kg}$).
> **Hint**
>
> $m_a = V / v$ and $m_v = \omega m_a$.
>
> **Work**
>
> $m_a = 115 / 0.8631 = 133.25\text{ kg}$; $m_v = (0.01173)(133.25) = 1.56\text{ kg}$
>
> **Answer:** $m_a = 133.25$ kg; $m_v = 1.563$ kg

### MA1P2

Moist air is at $T_{\text{db}} = 30\,{}^\circ\text{C}$, $\phi = 50\%$, and barometric pressure $P = 98\text{ kPa}$. At $30\,{}^\circ\text{C}$, $P_g = 4.2451\text{ kPa}$.

> [!question]- Part 1. Find the saturated humidity ratio $\omega_s$ (in $\text{kg/kg d.a.}$) and degree of saturation $\mu$ (in $\%$).
> **Hint**
>
> $\omega_s = 0.622 P_g / (P - P_g)$ and $\mu = (\omega / \omega_s) \times 100\%$.
>
> **Work**
>
> $\omega = 0.622(2.123)/(95.88) = 0.01377$; $\omega_s = 0.622(4.2451)/(98 - 4.2451) = 0.02816$; $\mu = (0.01377/0.02816)\times 100 = 48.89\%$
>
> **Answer:** $omega_s = 0.02816$ kg/kg d.a.; $mu = 48.89$ %

> [!question]- Part 2. Find the total moist-air density $\rho$ (in $\text{kg/m}^3$) and humid specific heat $c_{p,m}$ (in $\text{kJ/(kg d.a.}\cdot\text{K)}$).
> **Hint**
>
> Find $v = 0.2870(T_{\text{db}} + 273.15)/P_a$, then $\rho = (1 + \omega)/v$ and $c_{p,m} = 1.005 + 1.86\omega$.
>
> **Work**
>
> $v = 0.9075\text{ m}^3/\text{kg d.a.}$; $\rho = (1 + 0.01377)/0.9075 = 1.117\text{ kg/m}^3$; $c_{p,m} = 1.005 + 1.86(0.01377) = 1.031\text{ kJ/(kg d.a.}\cdot\text{K)}$
>
> **Answer:** $rho = 1.117$ kg/m^3; $c_{p,m} = 1.031$ kJ/(kg d.a. K)

### MA1P3

Moist air at $T_{\text{db}} = 36\,{}^\circ\text{C}$ and $P = 101.325\text{ kPa}$ has a humidity ratio of $10\text{ g H}_2\text{O}/\text{kg d.a.}$ At $36\,{}^\circ\text{C}$, $P_g = 5.9456\text{ kPa}$.

> [!question]- Part 1. Find the vapor partial pressure $P_v$ (in $\text{kPa}$) and relative humidity $\phi$ (in $\%$).
> **Hint**
>
> Convert $\omega$ to $\text{kg/kg d.a.}$ first, then use $P_v = \omega P / (0.622 + \omega)$ and $\phi = (P_v / P_g) \times 100\%$.
>
> **Work**
>
> $\omega = 0.0100\text{ kg/kg d.a.}$; $P_v = (0.0100)(101.325)/(0.622 + 0.0100) = 1.603\text{ kPa}$; $\phi = (1.603/5.9456)\times 100 = 27.0\%$
>
> **Answer:** $P_v = 1.603$ kPa; $RH = 26.97$ %

> [!question]- Part 2. Find the specific volume $v$ in $\text{m}^3/\text{kg d.a.}$
> **Hint**
>
> Use $P_a = P - P_v$ and $T$ in Kelvin.
>
> **Work**
>
> $P_a = 101.325 - 1.603 = 99.722\text{ kPa}$; $v = (0.2870)(36 + 273.15)/99.722 = 0.8897\text{ m}^3/\text{kg d.a.}$
>
> **Answer:** $v = 0.8897$ m^3/kg d.a.

### MA1P4

A sling psychrometer at $P = 98\text{ kPa}$ reads $T_{\text{db}} = 28\,{}^\circ\text{C}$ and $T_{\text{wb}} = 17\,{}^\circ\text{C}$. Steam-table properties: at $17\,{}^\circ\text{C}$, $P_{g2} = 1.9376\text{ kPa}$, $h_{f2} = 71.16\text{ kJ/kg}$, $h_{fg2} = 2,460.6\text{ kJ/kg}$; at $28\,{}^\circ\text{C}$, $P_{g1} = 3.7814\text{ kPa}$, $h_{g1} = 2,551.9\text{ kJ/kg}$.

> [!question]- Part 1. Using the adiabatic saturation equation, find the saturated exit humidity ratio $\omega_2$ and inlet humidity ratio $\omega_1$ (in $\text{kg/kg d.a.}$).
> **Hint**
>
> $\omega_2 = 0.622 P_{g2}/(P - P_{g2})$ and $\omega_1 = [1.005(T_2 - T_1) + \omega_2 h_{fg2}]/(h_{g1} - h_{f2})$.
>
> **Work**
>
> $\omega_2 = 0.622(1.9376)/(98 - 1.9376) = 0.01255$; $\omega_1 = [1.005(17 - 28) + (0.01255)(2,460.6)]/(2,551.9 - 71.16) = 0.00799\text{ kg/kg d.a.}$
>
> **Answer:** $omega_2 = 0.01255$ kg/kg d.a.; $omega_1 = 0.007988$ kg/kg d.a.

> [!question]- Part 2. Find the relative humidity $\phi_1$ (in $\%$) and specific enthalpy $h_1$ (in $\text{kJ/kg d.a.}$).
> **Hint**
>
> $\phi_1 = [\omega_1 P / ((0.622 + \omega_1) P_{g1})] \times 100\%$ and $h_1 = 1.005 T_{\text{db}} + \omega_1 h_{g1}$.
>
> **Work**
>
> $\phi_1 = [(0.00799)(98)/((0.622 + 0.00799)(3.7814))]\times 100 = 32.9\%$; $h_1 = 1.005(28) + (0.00799)(2,551.9) = 48.52\text{ kJ/kg d.a.}$
>
> **Answer:** $RH_1 = 32.86$ %; $h_1 = 48.52$ kJ/kg d.a.

### MA1P5

A sling psychrometer in atmospheric air at $P = 95\text{ kPa}$ reads $T_{\text{db}} = 26\,{}^\circ\text{C}$ and $T_{\text{wb}} = 16\,{}^\circ\text{C}$. Take $P_{g,\text{wb}} = 1.8181\text{ kPa}$ and $P_{g,\text{db}} = 3.3624\text{ kPa}$.

> [!question]- Part 1. Find the vapor partial pressure $P_v$ (in $\text{kPa}$) and relative humidity $\phi$ (in $\%$) using Carrier's equation.
> **Hint**
>
> $P_v = P_{g,\text{wb}} - \frac{(P - P_{g,\text{wb}})(T_{\text{db}} - T_{\text{wb}})(1.8)}{2800 - 1.3(1.8 T_{\text{db}} + 32)}$, then $\phi = (P_v / P_{g,\text{db}}) \times 100\%$.
>
> **Work**
>
> $P_v = 1.8181 - \frac{(95 - 1.8181)(26 - 16)(1.8)}{2800 - 1.3(1.8\times 26 + 32)} = 1.196\text{ kPa}$; $\phi = (1.196/3.3624)\times 100 = 35.6\%$
>
> **Answer:** $P_v (Carrier) = 1.196$ kPa; $RH (Carrier) = 35.58$ %

> [!question]- Part 2. Cross-check $P_v$ (in $\text{kPa}$) using the modified Apjohn equation.
> **Hint**
>
> $P_v = P_{g,\text{wb}} - 1.8 P (T_{\text{db}} - T_{\text{wb}}) / 2700$.
>
> **Work**
>
> $P_v = 1.8181 - \frac{1.8(95)(26 - 16)}{2700} = 1.185\text{ kPa}$
>
> **Answer:** $P_v (Apjohn) = 1.185$ kPa

### MA1P6

Unsaturated moist air has $T_{\text{db}} = 33\,{}^\circ\text{C}$, $T_{\text{wb}} = 20\,{}^\circ\text{C}$, and actual humidity ratio $\omega = 0.00947\text{ kg/kg d.a.}$ At the wet-bulb temperature $20\,{}^\circ\text{C}$, the saturated humidity ratio is $\omega^* = 0.01489\text{ kg/kg d.a.}$ and saturated liquid enthalpy is $h_f^* = 83.72\text{ kJ/kg}$.

> [!question]- Part 1. Find the wet-bulb depression (WBD) in ${}^\circ\text{F}$.
> **Hint**
>
> Wet-bulb depression is a temperature difference, so multiply by $1.8$ without adding $32$.
>
> **Work**
>
> $\text{WBD} = (33 - 20)\times 1.8 = 23.4\,{}^\circ\text{F}$
>
> **Answer:** $WBD = 23.40$ deg F

> [!question]- Part 2. Find the enthalpy deviation $D = h - h^*$ in $\text{kJ/kg d.a.}$ (include the negative sign).
> **Hint**
>
> $D = (\omega - \omega^*) h_f^*$.
>
> **Work**
>
> $D = (0.00947 - 0.01489)(83.72) = -0.454\text{ kJ/kg d.a.}$
>
> **Answer:** $D = -0.4538$ kJ/kg d.a.

### MA1P7

Outdoor air at a high-altitude site ($P_{\text{alt}} = 84\text{ kPa}$) is at $T_{\text{db}} = 30\,{}^\circ\text{C}$ and $\phi = 70\%$. Compare it to sea-level air ($P_{\text{SL}} = 101.325\text{ kPa}$) at the same $(T_{\text{db}}, \phi)$. At $30\,{}^\circ\text{C}$, $P_g = 4.2451\text{ kPa}$.

> [!question]- Part 1. Find the humidity ratio $\omega_{\text{alt}}$ (in $\text{kg/kg d.a.}$) and specific volume $v_{\text{alt}}$ (in $\text{m}^3/\text{kg d.a.}$) at the high-altitude site.
> **Hint**
>
> $P_v = \phi P_g$ stays the same at both sites; use $P_{a,\text{alt}} = P_{\text{alt}} - P_v$.
>
> **Work**
>
> $P_v = (0.70)(4.2451) = 2.9716\text{ kPa}$; $P_{a,\text{alt}} = 84 - 2.9716 = 81.028\text{ kPa}$; $\omega_{\text{alt}} = 0.622(2.9716)/81.028 = 0.02281$; $v_{\text{alt}} = 0.2870(30 + 273.15)/81.028 = 1.0737\text{ m}^3/\text{kg d.a.}$
>
> **Answer:** $omega_alt = 0.02281$ kg/kg d.a.; $v_alt = 1.0737$ m^3/kg d.a.

> [!question]- Part 2. Find the percentage increase in $\omega$ (and $v$) at high altitude compared to sea level.
> **Hint**
>
> Compute $\omega_{\text{SL}} = 0.622 P_v / (101.325 - P_v)$, then $[(\omega_{\text{alt}} - \omega_{\text{SL}})/\omega_{\text{SL}}] \times 100\%$.
>
> **Work**
>
> $\omega_{\text{SL}} = 0.01879\text{ kg/kg d.a.}$; $\%\text{ increase} = [(0.02281 - 0.01879)/0.01879]\times 100 = 21.4\%$
>
> **Answer:** $% increase = 21.38$ %


## Terms

> [!question]- MA1T1. Dry air (composition, apparent molar mass, and gas constant)
> Atmospheric air with all water vapor removed, having a nearly fixed composition with apparent molar mass $M_a = 28.97\text{ kg/kmol}$ and gas constant $R_a = 0.2870\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- MA1T2. Humidity ratio ($\omega$ or $w$, also called specific humidity)
> The mass of water vapor present per unit mass of dry air ($m_v / m_a$), expressed in $\text{kg H}_2\text{O}/\text{kg d.a.}$ or $\text{g/kg d.a.}$

> [!question]- MA1T3. Relative humidity ($\phi$ or RH)
> The ratio of the actual vapor partial pressure $P_v$ to the saturation pressure $P_g(T_{\text{db}})$ at the same dry-bulb temperature, measuring how close the vapor is to condensing.

> [!question]- MA1T4. Degree of saturation ($\mu$, or percent saturation)
> The ratio of the actual humidity ratio $\omega$ to the saturated humidity ratio $\omega_s$ at the same dry-bulb temperature and total pressure ($\mu = \omega / \omega_s$).

> [!question]- MA1T5. Specific volume of moist air ($v$) on a psychrometric chart
> Total mixture volume divided by the mass of dry air alone ($v = V / m_a$ in $\text{m}^3/\text{kg d.a.}$), because dry-air mass stays constant across air-conditioning processes.

> [!question]- MA1T6. Humid specific heat ($c_{p,m}$)
> The heat capacity of $(1 + \omega)\text{ kg}$ of moist air per kilogram of dry air ($c_{p,m} = c_{p,a} + \omega c_{p,v} \approx 1.005 + 1.86\omega$), used for sensible heating or cooling ($\Delta h = c_{p,m}\Delta T$).

> [!question]- MA1T7. Dew-point temperature ($T_{\text{dp}}$)
> The saturation temperature of water corresponding to the actual vapor partial pressure, $T_{\text{sat}}(P_v)$, at which condensation begins when moist air is cooled at constant pressure and constant $\omega$.

> [!question]- MA1T8. Adiabatic saturation temperature ($T^*$, thermodynamic wet-bulb temperature)
> The saturated exit temperature of an insulated steady-flow channel where water evaporates into an airstream with makeup water supplied at $T^*$; it is a true thermodynamic property.

> [!question]- MA1T9. Wet-bulb temperature ($T_{\text{wb}}$) and wet-bulb depression (WBD)
> $T_{\text{wb}}$ is the steady reading of a thermometer with a water-soaked wick spun in air (sling psychrometer); wet-bulb depression is $\text{WBD} = T_{\text{db}} - T_{\text{wb}}$, which equals zero at $100\%$ RH.

> [!question]- MA1T10. Enthalpy deviation ($D$) on a precision psychrometric chart
> The small negative difference $D = h - h^* = (\omega - \omega^*) h_f^*$ between true moist-air enthalpy $h$ and saturated enthalpy $h^*$ at the same wet-bulb temperature.


## Theory check

> [!question]- MA1C1. Why can water vapor in moist air be treated as an ideal gas with $h_v(T, P_v) \approx h_g(T)$ even at $100\%$ RH?
> Across air-conditioning temperatures ($-10\,{}^\circ\text{C}$ to $50\,{}^\circ\text{C}$), water's saturation pressure is very low ($P_g \le 12.352\text{ kPa}$), so intermolecular forces are negligible and water vapor obeys ideal-gas behavior within $0.2\%$ error.

> [!question]- MA1C2. At the same temperature and total pressure, which is denser: dry air or moist air, and why?
> Dry air is denser (moist air is less dense) because water vapor ($M_v = 18.015\text{ kg/kmol}$) has a lower molar mass than dry air ($M_a = 28.97\text{ kg/kmol}$), lowering the mixture's apparent molar mass.

> [!question]- MA1C3. During sensible heating of moist air at constant pressure, which properties stay constant, which rise, and which fall?
> Constant: $\omega$, $P_v$, and $T_{\text{dp}}$. Rise: $T_{\text{db}}$, $h$, $T_{\text{wb}}$, and $v$. Fall: $\phi$ and $\mu$ (because $P_g(T)$ rises sharply while $P_v$ stays fixed).

> [!question]- MA1C4. How does degree of saturation ($\mu$) compare to relative humidity ($\phi$), and when are they equal?
> Always $\mu \le \phi$ because $(1 - P_g/P)/(1 - P_v/P) \le 1$; they are equal only at $\phi = 0\%$ (dry air) and $\phi = 100\%$ (saturated air).

> [!question]- MA1C5. Why does $T_{\text{wb}} \approx T^*$ for air-water vapor at atmospheric pressure, and does this hold for all gas-vapor mixtures?
> For air-water vapor at atmospheric pressure, the Lewis number $\text{Le} = h_c / (k_w c_{p,m}) = (\alpha / D_{AB})^{2/3} \approx 0.945 \approx 1$, making the transport balance match the adiabatic saturation balance within $0.1\,{}^\circ\text{C}$. It fails for mixtures like air-ethanol where $\text{Le} \ne 1$.

> [!question]- MA1C6. Can you fix a moist-air state on a sea-level psychrometric chart given only $\omega$ and $T_{\text{dp}}$?
> No. At a fixed barometric pressure $P$, $\omega$ and $T_{\text{dp}}$ are dependent properties because both lie on the same horizontal line ($P_v = \text{const}$); you need a second independent property.

> [!question]- MA1C7. At fixed $(T_{\text{db}}, \phi)$, how does lowering barometric pressure (moving to high altitude) affect $P_v$, $\omega$, $h$, and $v$?
> $P_v = \phi P_g(T)$ stays unchanged, while $P_a = P - P_v$ drops, causing $\omega$, $h$, and $v$ to increase (by about $20\%$ for $\omega$ and $v$ at $1500\text{ m}$).

> [!question]- MA1C8. How do you read $\omega$, $T_{\text{dp}}$, $T_{\text{wb}}$, $h$, and $v$ once a state point is located on the psychrometric chart?
> Move horizontally right for $\omega$, horizontally left to saturation for $T_{\text{dp}}$, up-left along the sloping wet-bulb line to saturation for $T_{\text{wb}}$, up-left to the diagonal scale for $h$, and interpolate between the steep constant-$v$ lines for $v$.
