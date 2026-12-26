---
type: drill-set
generated: drill_to_md
drill: thermo2-thermodynamic-property-relations
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 2
semester: 2nd Year - 2nd Semester
topic: "Thermodynamic Property Relations"
companion: "[[Thermodynamic Property Relations - Reviewer]]"
tags:
  - drill
---
# Thermodynamic Property Relations - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Thermodynamic Property Relations - Reviewer]].

## Formulas from memory

> [!question]- TPRF1. Exactness test for a total differential $dz = M\,dx + N\,dy$
> $$\left(\frac{\partial M}{\partial y}\right)_x = \left(\frac{\partial N}{\partial x}\right)_y$$ Because thermodynamic properties are point functions, the order of mixed partial differentiation does not matter.

> [!question]- TPRF2. Reciprocity and cyclic relations for three linked properties $x$, $y$, and $z$
> $$\left(\frac{\partial x}{\partial z}\right)_y = \frac{1}{(\partial z/\partial x)_y}, \qquad \left(\frac{\partial x}{\partial y}\right)_z\left(\frac{\partial y}{\partial z}\right)_x\left(\frac{\partial z}{\partial x}\right)_y = -1$$

> [!question]- TPRF3. Definitions of the specific Helmholtz function $a$ and specific Gibbs function $g$ (with units)
> $$a = u - Ts, \qquad g = h - Ts$$ with $a, g, u, h$ in $\text{kJ/kg}$, $T$ in $\text{K}$, and $s$ in $\text{kJ/(kg}\cdot\text{K)}$.

> [!question]- TPRF4. The four Gibbs equations for $du$, $dh$, $da$, and $dg$
> $$du = T\,ds - P\,dv, \quad dh = T\,ds + v\,dP, \quad da = -s\,dT - P\,dv, \quad dg = -s\,dT + v\,dP$$

> [!question]- TPRF5. The two most useful Maxwell relations (derived from $da$ and $dg$)
> $$\left(\frac{\partial s}{\partial v}\right)_T = \left(\frac{\partial P}{\partial T}\right)_v \quad (\text{from } da), \qquad \left(\frac{\partial s}{\partial P}\right)_T = -\left(\frac{\partial v}{\partial T}\right)_P \quad (\text{from } dg)$$

> [!question]- TPRF6. Exact Clapeyron equation for vaporization (and general phase change from phase 1 to phase 2)
> $$\left(\frac{dP}{dT}\right)_{sat} = \frac{h_{fg}}{T\,v_{fg}} = \frac{s_{fg}}{v_{fg}}, \qquad \text{general: } \left(\frac{dP}{dT}\right)_{sat} = \frac{h_{12}}{T\,v_{12}}$$ with $T$ in $\text{K}$, $v_{fg}$ in $\text{m}^3/\text{kg}$, $h_{fg}$ in $\text{kJ/kg}$, and slope in $\text{kPa/K}$.

> [!question]- TPRF7. Integrated Clapeyron-Clausius equation for saturation pressure versus temperature
> $$\ln\frac{P_2}{P_1} = \frac{h_{fg}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)$$ with $T_1, T_2$ in $\text{K}$ (absolute), $R = R_u/M$ in $\text{kJ/(kg}\cdot\text{K)}$, $h_{fg}$ in $\text{kJ/kg}$, and consistent units for $P_1, P_2$.

> [!question]- TPRF8. General relations for $du$ and $dh$ of a simple compressible substance
> $$du = c_v\,dT + \left[T\left(\frac{\partial P}{\partial T}\right)_v - P\right]dv, \qquad dh = c_p\,dT + \left[v - T\left(\frac{\partial v}{\partial T}\right)_P\right]dP$$

> [!question]- TPRF9. Definitions of volume expansivity $\beta$ and isothermal compressibility $\alpha$
> $$\beta = \frac{1}{v}\left(\frac{\partial v}{\partial T}\right)_P, \qquad \alpha = -\frac{1}{v}\left(\frac{\partial v}{\partial P}\right)_T$$ with $\beta$ in $\text{K}^{-1}$ and $\alpha$ in $\text{kPa}^{-1}$ or $\text{Pa}^{-1}$.

> [!question]- TPRF10. General specific heat difference $c_p - c_v$ (Mayer relation) in terms of $v$, $T$, $\beta$, and $\alpha$
> $$c_p - c_v = T\left(\frac{\partial v}{\partial T}\right)_P\left(\frac{\partial P}{\partial T}\right)_v = -T\left(\frac{\partial v}{\partial T}\right)_P^2\left(\frac{\partial P}{\partial v}\right)_T = \frac{vT\beta^2}{\alpha}$$ For an ideal gas this reduces to $c_p - c_v = R$.

> [!question]- TPRF11. Joule-Thomson coefficient $\mu_{JT}$ (definition and general $P$-$v$-$T$ expression)
> $$\mu_{JT} = \left(\frac{\partial T}{\partial P}\right)_h = -\frac{1}{c_p}\left[v - T\left(\frac{\partial v}{\partial T}\right)_P\right]$$ with units of $\text{K/kPa}$ or $\text{K/bar}$.

> [!question]- TPRF12. Real-gas changes $\Delta h$, $\Delta s$, and $\Delta u$ using departure factors $Z_h$ and $Z_s$
> $$h_2 - h_1 = (h_2 - h_1)_{ideal} - RT_{cr}(Z_{h2} - Z_{h1}), \quad s_2 - s_1 = (s_2 - s_1)_{ideal} - R(Z_{s2} - Z_{s1}), \quad u_2 - u_1 = (h_2 - h_1) - R(Z_2T_2 - Z_1T_1)$$


## Problems with fresh numbers

### TPRP1

Water has a saturation pressure of 101.42 kPa at 100 $^\circ\text{C}$ and an enthalpy of vaporization $h_{fg} = 2250$ kJ/kg (use $R = 0.4615\text{ kJ/(kg}\cdot\text{K)}$ and constant $h_{fg}$).

> [!question]- Part 1. Estimate the saturation pressure $P_2$ in kPa at 95 $^\circ\text{C}$ using the Clapeyron-Clausius equation.
> **Hint**
>
> $\ln(P_2/P_1) = \frac{h_{fg}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)$ with $T$ in kelvin.
>
> **Work**
>
> $T_1 = 373.15\text{ K}$, $T_2 = 368.15\text{ K}$; $\ln(P_2/101.42) = (2250/0.4615)(1/373.15 - 1/368.15) = -0.1774$; $P_2 = 101.42 e^{ -0.1774 } = 84.93\text{ kPa}$
>
> **Answer:** $P_2 = 84.93$ kPa

> [!question]- Part 2. At what temperature $T_3$ in $^\circ\text{C}$ does water boil when the pressure is 60 kPa?
> **Hint**
>
> $\frac{1}{T_3} = \frac{1}{T_1} - \frac{R}{h_{fg}}\ln\frac{P_3}{P_1}$, then subtract $273.15$ to get $^\circ\text{C}$.
>
> **Work**
>
> $1/T_3 = 1/373.15 - (0.4615/2250)\ln(60/101.42) = 0.002788\text{ K}^{-1}$; $T_3 = 358.74\text{ K} = 85.6\ ^\circ\text{C}$
>
> **Answer:** $T_3 = 85.59$ deg C

### TPRP2

Measured vapor pressures for water ($R = 0.4615\text{ kJ/(kg}\cdot\text{K)}$) are $P_1 = 85.00$ kPa at 70 $^\circ\text{C}$ and $P_2 = 165.75$ kPa at 90 $^\circ\text{C}$.

> [!question]- Part 1. Estimate the enthalpy of vaporization $h_{fg}$ in kJ/kg over this temperature range using the Clapeyron-Clausius equation.
> **Hint**
>
> $h_{fg} = R\,\frac{\ln(P_2/P_1)}{1/T_1 - 1/T_2}$ with $T_1$ and $T_2$ in kelvin.
>
> **Work**
>
> $T_1 = 343.15\text{ K}$, $T_2 = 363.15\text{ K}$; $h_{fg} = 0.4615 \times \frac{\ln(165.75/85.00)}{1/343.15 - 1/363.15} = 1,920.3\text{ kJ/kg}$
>
> **Answer:** $h_{fg} = 1,920.3$ kJ/kg

### TPRP3

A refrigerant at 20 $^\circ\text{C}$ has saturated specific volumes $v_f = 0.000790\text{ m}^3/\text{kg}$ and $v_g = 0.04600\text{ m}^3/\text{kg}$. Its saturation pressure is 440.00 kPa at 16 $^\circ\text{C}$ and 612.00 kPa at 24 $^\circ\text{C}$.

> [!question]- Part 1. Estimate the saturation slope $(dP/dT)_{sat}$ in kPa/K using a central finite difference.
> **Hint**
>
> $(dP/dT)_{sat} \approx (P_{high} - P_{low}) / (T_{high} - T_{low})$
>
> **Work**
>
> $(dP/dT)_{sat} = (612.00 - 440.00) / (24 - 16) = 21.50\text{ kPa/K}$
>
> **Answer:** $(dP/dT)_{sat} = 21.50$ kPa/K

> [!question]- Part 2. Estimate the enthalpy of vaporization $h_{fg}$ in kJ/kg using the exact Clapeyron equation.
> **Hint**
>
> $h_{fg} = T\,(v_g - v_f)\,(dP/dT)_{sat}$ with $T$ in kelvin.
>
> **Work**
>
> $v_{fg} = 0.04600 - 0.000790 = 0.045210\text{ m}^3/\text{kg}$; $h_{fg} = (293.15)(0.045210)(21.50) = 284.95\text{ kJ/kg}$
>
> **Answer:** $h_{fg} = 284.95$ kJ/kg

### TPRP4

Liquid water at 30 $^\circ\text{C}$ has $v = 0.001030\text{ m}^3/\text{kg}$, volume expansivity $\beta = 2.0 \times 10^{-4}\text{ K}^{-1}$, and isothermal compressibility $\alpha = 4.4 \times 10^{-10}\text{ Pa}^{-1}$. It is compressed isothermally and reversibly by $\Delta P = 5.0$ MPa (treat $v$ and $\beta$ as constant).

> [!question]- Part 1. Find the specific heat difference $c_p - c_v$ in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> $c_p - c_v = vT\beta^2/\alpha$ in $\text{J/(kg}\cdot\text{K)}$ when $\alpha$ is in $\text{Pa}^{-1}$; divide by 1000 for $\text{kJ/(kg}\cdot\text{K)}$.
>
> **Work**
>
> $T = 303.15\text{ K}$; $c_p - c_v = \frac{(0.001030)(303.15)(2.0\times 10^{-4})^2}{(4.4\times 10^{-10})(1000)} = 0.0284\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $c_p - c_v = 0.02839$ kJ/(kg*K)

> [!question]- Part 2. Find the entropy change $\Delta s$ in $\text{kJ/(kg}\cdot\text{K)}$ using the fourth Maxwell relation.
> **Hint**
>
> $(\partial s/\partial P)_T = -(\partial v/\partial T)_P = -v\beta$, so $\Delta s = -v\beta\,\Delta P$ with $\Delta P$ in kPa.
>
> **Work**
>
> $\Delta s = -(0.001030)(2.0\times 10^{-4})(5,000) = -0.00103\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $\Delta s = -0.001030$ kJ/(kg*K)

> [!question]- Part 3. Find the heat transfer per kilogram $q$ in kJ/kg (negative if heat leaves the water).
> **Hint**
>
> For a reversible isothermal process, $q = T\,\Delta s$.
>
> **Work**
>
> $q = (303.15)(-0.00103) = -0.312\text{ kJ/kg}$
>
> **Answer:** $q = -0.3122$ kJ/kg

### TPRP5

A real gas at 300 K and 110 bar is throttled adiabatically through a porous plug to 5 bar. Its mean Joule-Thomson coefficient over the process is $\mu_{JT} = 0.18$ K/bar.

> [!question]- Part 1. Find the temperature change $\Delta T = T_2 - T_1$ in K (negative for cooling, positive for warming).
> **Hint**
>
> $\Delta T \approx \mu_{JT}\,(P_2 - P_1)$, noting that $P_2 - P_1 < 0$.
>
> **Work**
>
> $\Delta P = 5 - 110 = -105\text{ bar}$; $\Delta T = (0.18)(-105) = -18.90\text{ K}$
>
> **Answer:** $\Delta T = -18.90$ K

> [!question]- Part 2. Find the exit temperature $T_2$ in K.
> **Hint**
>
> $T_2 = T_1 + \Delta T$
>
> **Work**
>
> $T_2 = 300 + (-18.90) = 281.10\text{ K}$
>
> **Answer:** $T_2 = 281.10$ K

### TPRP6

A pure substance at 170 $^\circ\text{C}$ has specific internal energy $u = 775.00$ kJ/kg, specific enthalpy $h = 778.50$ kJ/kg, and specific entropy $s = 2.000\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- Part 1. Find the specific Helmholtz function $a$ in kJ/kg.
> **Hint**
>
> $a = u - Ts$ with $T$ in kelvin.
>
> **Work**
>
> $T = 443.15\text{ K}$; $a = 775.00 - (443.15)(2.000) = -111.30\text{ kJ/kg}$
>
> **Answer:** $a = -111.30$ kJ/kg

> [!question]- Part 2. Find the specific Gibbs function $g$ in kJ/kg.
> **Hint**
>
> $g = h - Ts$ with $T$ in kelvin.
>
> **Work**
>
> $g = 778.50 - (443.15)(2.000) = -107.80\text{ kJ/kg}$
>
> **Answer:** $g = -107.80$ kJ/kg

### TPRP7

Nitrogen ($R = 0.2968\text{ kJ/(kg}\cdot\text{K)}$, $T_{cr} = 126.2$ K) is compressed isothermally at 360 K from 0.2 MPa to 12 MPa. At state 1: $Z_1 = 0.998$, $Z_{h1} = 0.012$, $Z_{s1} = 0.006$. At state 2: $Z_2 = 1.01$, $Z_{h2} = 0.55$, $Z_{s2} = 0.20$.

> [!question]- Part 1. Find the enthalpy change $\Delta h$ in kJ/kg.
> **Hint**
>
> For an isothermal process, $(h_2 - h_1)_{ideal} = 0$, so $\Delta h = -RT_{cr}(Z_{h2} - Z_{h1})$.
>
> **Work**
>
> $\Delta h = -(0.2968)(126.2)(0.55 - 0.012) = -20.15\text{ kJ/kg}$
>
> **Answer:** $\Delta h = -20.15$ kJ/kg

> [!question]- Part 2. Find the internal energy change $\Delta u$ in kJ/kg.
> **Hint**
>
> $\Delta u = \Delta h - RT(Z_2 - Z_1)$ for an isothermal process.
>
> **Work**
>
> $\Delta u = -20.15 - (0.2968)(360)(1.01 - 0.998) = -21.43\text{ kJ/kg}$
>
> **Answer:** $\Delta u = -21.43$ kJ/kg

> [!question]- Part 3. Find the entropy change $\Delta s$ in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> $\Delta s = -R\ln(P_2/P_1) - R(Z_{s2} - Z_{s1})$ for an isothermal process.
>
> **Work**
>
> $\Delta s = -(0.2968)\ln(12/0.2) - (0.2968)(0.20 - 0.006) = -1.273\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $\Delta s = -1.273$ kJ/(kg*K)


## Terms

> [!question]- TPRT1. Exact differential
> The differential $dz = M\,dx + N\,dy$ of a thermodynamic point function (property), whose integral depends only on end states and satisfies $(\partial M/\partial y)_x = (\partial N/\partial x)_y$.

> [!question]- TPRT2. Helmholtz function ($a$, also written $f$ or $A$)
> A combination property defined as $a = u - Ts$ (in kJ/kg) whose differential $da = -s\,dT - P\,dv$ yields the third Maxwell relation.

> [!question]- TPRT3. Gibbs function ($g$)
> A combination property defined as $g = h - Ts$ (in kJ/kg) whose differential $dg = -s\,dT + v\,dP$ yields the fourth Maxwell relation; it is equal across two phases in equilibrium ($g_f = g_g$).

> [!question]- TPRT4. Maxwell relations
> Four partial-derivative identities obtained by applying the exactness test to the four Gibbs equations ($du, dh, da, dg$), used to express unmeasurable entropy derivatives in terms of measurable $P$, $v$, and $T$.

> [!question]- TPRT5. Clapeyron equation
> The exact relation $(dP/dT)_{sat} = h_{12}/(Tv_{12})$ linking the slope of any two-phase saturation curve on a $P$-$T$ diagram to the latent heat and specific volume change of that phase transition.

> [!question]- TPRT6. Clapeyron-Clausius (Clausius-Clapeyron) equation
> The low-pressure integrated form of the Clapeyron equation, $\ln(P_2/P_1) = (h_{fg}/R)(1/T_1 - 1/T_2)$, assuming $v_f \ll v_g$, ideal-gas vapor, and constant $h_{fg}$.

> [!question]- TPRT7. Volume expansivity ($\beta$)
> The fractional change in specific volume per unit temperature rise at constant pressure: $\beta = \frac{1}{v}(\partial v/\partial T)_P$ (in $\text{K}^{-1}$).

> [!question]- TPRT8. Isothermal compressibility ($\alpha$, also written $\kappa$)
> The fractional decrease in specific volume per unit pressure rise at constant temperature: $\alpha = -\frac{1}{v}(\partial v/\partial P)_T$ (always positive, in $\text{kPa}^{-1}$ or $\text{Pa}^{-1}$).

> [!question]- TPRT9. Joule-Thomson coefficient ($\mu_{JT}$)
> The slope of a constant-enthalpy line on a $T$-$P$ diagram, $\mu_{JT} = (\partial T/\partial P)_h$, measuring how much a fluid's temperature changes per unit pressure drop during adiabatic throttling.

> [!question]- TPRT10. Inversion line and maximum inversion temperature
> The curve passing through the zero-slope points ($\mu_{JT} = 0$) of constant-enthalpy lines on a $T$-$P$ diagram; its intersection with $P = 0$ is the maximum inversion temperature, above which throttling cannot cool the gas.

> [!question]- TPRT11. Enthalpy and entropy departure factors ($Z_h$ and $Z_s$)
> Dimensionless chart factors $Z_h = (\bar{h}^* - \bar{h})_T / (R_u T_{cr})$ and $Z_s = (\bar{s}^* - \bar{s})_{T,P} / R_u$ that measure how far a real gas departs from ideal-gas behavior at the same temperature (and pressure for $Z_s$).


## Theory check

> [!question]- TPRC1. Why do we need the Maxwell relations, and to what kind of systems do they apply?
> Entropy cannot be measured directly, so Maxwell relations replace entropy derivatives with measurable $P$-$v$-$T$ derivatives. They hold for simple compressible systems only (no electric, magnetic, or surface-tension work).

> [!question]- TPRC2. How does the Gibbs function behave across two phases at saturation, and what does the fourth Maxwell relation predict for isothermal compression of liquid water above and below $4^\circ\text{C}$?
> At saturation $g_f = g_g$. From $(\partial s/\partial P)_T = -v\beta$, water above $4^\circ\text{C}$ ($\beta > 0$) loses entropy and rejects heat when compressed isothermally, whereas water below $4^\circ\text{C}$ ($\beta < 0$) gains entropy.

> [!question]- TPRC3. To what change of state does the Clapeyron equation apply, and why does the melting line of water slope backward on a $P$-$T$ diagram?
> It applies to any two-phase equilibrium change at constant $T$ and $P$ (vaporization, melting, or sublimation). For water, liquid is denser than ice so $v_{if} = v_f - v_i < 0$, making $dP/dT = h_{if}/(Tv_{if})$ negative (about $-13.5$ MPa/K).

> [!question]- TPRC4. What three approximations convert the exact Clapeyron equation into the integrated Clapeyron-Clausius equation, and where does it fail?
> It assumes $v_f \approx 0$ ($v_{fg} \approx v_g$), ideal-gas vapor ($v_g = RT/P$), and constant $h_{fg}$ over the temperature interval. It fails fastest near the critical point where $v_{fg} \to 0$ and the vapor is far from ideal.

> [!question]- TPRC5. Why is $c_p \ge c_v$ always true for every substance, even for liquid water below $4^\circ\text{C}$ where $\beta$ is negative?
> In $c_p - c_v = vT\beta^2/\alpha$, specific volume $v > 0$, absolute temperature $T > 0$, and compressibility $\alpha > 0$ for every substance, while $\beta$ enters squared ($\beta^2 \ge 0$). At $4^\circ\text{C}$, $\beta = 0$ so $c_p = c_v$.

> [!question]- TPRC6. When is $c_p - c_v = R$ valid, and why is it wrong to apply it to liquid water?
> $c_p - c_v = R$ holds for an ideal gas (and a gas obeying $P(v - a) = RT$). For liquid water, $c_p - c_v = vT\beta^2/\alpha \approx 0.027\text{ kJ/(kg}\cdot\text{K)}$ at $20^\circ\text{C}$ and 1 atm, far below $R = 0.4615\text{ kJ/(kg}\cdot\text{K)}$.

> [!question]- TPRC7. What property stays constant during steady adiabatic throttling, what happens to entropy, and how does the sign of $\mu_{JT}$ determine whether the fluid cools or warms?
> Enthalpy stays constant ($h_1 = h_2$) while entropy increases because throttling is irreversible. Because pressure drops ($\Delta P < 0$), $\mu_{JT} > 0$ gives cooling, $\mu_{JT} = 0$ gives no temperature change (all ideal gases), and $\mu_{JT} < 0$ gives warming.

> [!question]- TPRC8. Why must hydrogen be pre-cooled before throttling can liquefy it, and why is $\Delta h \neq 0$ for an isothermal compression of a real gas?
> Hydrogen's maximum inversion temperature is about $205\text{ K}$ ($-68^\circ\text{C}$), so at room temperature $\mu_{JT} < 0$ and throttling warms it until pre-cooled below $T_{inv,max}$. For a real gas, enthalpy depends on pressure as well as temperature, so isothermal compression produces $\Delta h = -RT_{cr}(Z_{h2} - Z_{h1}) \neq 0$.
