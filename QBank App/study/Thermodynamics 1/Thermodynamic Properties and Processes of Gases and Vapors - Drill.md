---
type: drill-set
generated: drill_to_md
drill: thermo1-thermodynamic-properties-and
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "Thermodynamic Properties and Processes of Gases and Vapors"
companion: "[[Thermodynamic Properties and Processes of Gases and Vapors - Reviewer]]"
tags:
  - drill
---
# Thermodynamic Properties and Processes of Gases and Vapors - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Thermodynamic Properties and Processes of Gases and Vapors - Reviewer]].

## Formulas from memory

> [!question]- TP1F1. Absolute pressure from gage pressure and from vacuum pressure, plus standard atmospheric pressure in kPa and psia
> $$p_{\text{abs}} = p_{\text{atm}} + p_{\text{gage}}, \qquad p_{\text{abs}} = p_{\text{atm}} - p_{\text{vac}}$$ Standard atmosphere: $101.325\text{ kPa} = 14.7\text{ psia} = 760\text{ mm Hg} = 29.92\text{ in Hg}$.

> [!question]- TP1F2. Hydrostatic pressure of a fluid column of depth $h$
> $$p = \rho g h = \gamma h$$ with $\rho$ in $\text{kg/m}^3$, $g = 9.81\text{ m/s}^2$, $h$ in m (gives Pa; divide by 1000 for kPa).

> [!question]- TP1F3. Ideal gas equation of state (mass basis) and relation between $R$, $R_u$, and molar mass $M$
> $$pV = mRT, \qquad R = \frac{R_u}{M}$$ where $R_u = 8.314\text{ kJ/(kmol}\cdot\text{K)}$ and $R_{\text{air}} = 0.287\text{ kJ/(kg}\cdot\text{K)}$ ($53.3\text{ ft-lb/(lb}\cdot\text{R)}$). Always use absolute $p$ and $T$.

> [!question]- TP1F4. Combined gas law for a fixed mass of ideal gas between states 1 and 2
> $$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$$ Cancel whichever property stays constant (constant $T$, $V$, or $p$).

> [!question]- TP1F5. Ideal gas specific heat relations connecting $c_p$, $c_v$, $R$, and $k$
> $$c_p - c_v = R, \qquad k = \frac{c_p}{c_v}, \qquad c_v = \frac{R}{k - 1}, \qquad c_p = \frac{kR}{k - 1}$$

> [!question]- TP1F6. Work and heat transfer for constant-volume and constant-pressure ideal gas processes
> Constant volume: $$W = 0, \qquad Q = m c_v \Delta T = \Delta U$$ Constant pressure: $$W = p(V_2 - V_1) = mR\Delta T, \qquad Q = m c_p \Delta T = \Delta H$$

> [!question]- TP1F7. Work and heat transfer for a reversible isothermal process ($pV = C$) of an ideal gas
> $$W = Q = p_1 V_1 \ln\left(\frac{V_2}{V_1}\right) = p_1 V_1 \ln\left(\frac{p_1}{p_2}\right)$$ with $\Delta U = 0$ and $\Delta H = 0$.

> [!question]- TP1F8. Temperature-pressure-volume relations and boundary work for a polytropic process ($pV^n = C$)
> $$\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{n-1} = \left(\frac{p_2}{p_1}\right)^{(n-1)/n}, \qquad W = \frac{p_2 V_2 - p_1 V_1}{1 - n}$$ Replace $n$ with $k$ for an isentropic process (where $Q = 0$).

> [!question]- TP1F9. Calorimetry energy balance for mixing a hot body and a cold body with no heat loss and no phase change
> $$m_h c_h (t_h - t_f) = m_c c_c (t_f - t_c)$$ with $c_{\text{water}} = 4.187\text{ kJ/(kg}\cdot\text{K)} = 1\text{ Btu/(lb}\cdot{}^\circ\text{F)}$.

> [!question]- TP1F10. Entropy change for isothermal heat transfer and for a constant-specific-heat body heated or cooled from $T_1$ to $T_2$
> Isothermal: $$\Delta S = \frac{Q}{T}$$ Constant specific heat: $$\Delta S = m c \ln\left(\frac{T_2}{T_1}\right)$$ Use absolute temperatures $T$ in K or R.

> [!question]- TP1F11. Quality $x$ and specific enthalpy $h$ of a wet steam mixture
> $$x = \frac{m_g}{m_f + m_g}, \qquad h = h_f + x h_{fg}$$ The same linear form applies to $v$, $u$, and $s$.

> [!question]- TP1F12. Thermal efficiency of a Carnot engine and an air-standard Otto cycle
> Carnot: $$e = 1 - \frac{T_L}{T_H} = \frac{T_H - T_L}{T_H}$$ Otto: $$e = 1 - \frac{1}{r^{k-1}}, \qquad r = 1 + \frac{V_D}{V_c}$$


## Problems with fresh numbers

### TP1P1

A rigid 5.0 $\text{m}^3$ tank of compressed air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$) drops from 575 kPa to 360 kPa while the temperature stays constant at 34 ${}^\circ\text{C}$.

> [!question]- Part 1. Find the initial mass of air $m_1$ in the tank (in kg).
> **Hint**
>
> Convert $t$ to kelvin ($T = t + 273$) and apply $m_1 = p_1 V / (RT)$.
>
> **Work**
>
> $T = 34 + 273 = 307\text{ K}$; $m_1 = \frac{(575)(5.0)}{(0.287)(307)} = 32.63\text{ kg}$
>
> **Answer:** $m_1 = 32.63$ kg

> [!question]- Part 2. Find the percentage of the original air mass removed from the tank.
> **Hint**
>
> With $V$, $R$, and $T$ constant, mass is proportional to pressure: $(m_1 - m_2)/m_1 = (p_1 - p_2)/p_1$.
>
> **Work**
>
> $\text{Percent removed} = \frac{ 575 - 360 }{ 575 } \times 100 = 37.39\%$
>
> **Answer:** $Percent removed = 37.39$ %

### TP1P2

Air at 101.3 kPa absolute and 8 ${}^\circ\text{C}$ is compressed in a polytropic process ($pV^{ 1.40 } = C$) to a final pressure of 450 kPa gage (take $p_{\text{atm}} = 101.3\text{ kPa}$).

> [!question]- Part 1. Find the final absolute pressure $p_2$ in kPa.
> **Hint**
>
> Add atmospheric pressure to gage pressure: $p_2 = p_{2,\text{gage}} + p_{\text{atm}}$.
>
> **Work**
>
> $p_2 = 450 + 101.3 = 551.3\text{ kPa}$
>
> **Answer:** $p_2 = 551.3$ kPa

> [!question]- Part 2. Find the final temperature $t_2$ in ${}^\circ\text{C}$.
> **Hint**
>
> Use $T_2 = T_1 (p_2/p_1)^{(n-1)/n}$ in kelvin, then subtract 273.
>
> **Work**
>
> $T_1 = 8 + 273 = 281\text{ K}$; $T_2 = 281 \left(\frac{ 551.3 }{101.3}\right)^{(1.40-1)/1.40 } = 456.0\text{ K}$; $t_2 = 456.0 - 273 = 183.0{}^\circ\text{C}$
>
> **Answer:** $t_2 = 183.0$ °C

### TP1P3

20 kg of ammonia ($M = 17\text{ kg/kmol}$, $R_u = 8.3143\text{ kJ/(kmol}\cdot\text{K)}$) in a piston-cylinder starts at 425 kPa and 40 ${}^\circ\text{C}$. Heat equal to 1,787 kJ is added at constant pressure until the temperature reaches 100 ${}^\circ\text{C}$.

> [!question]- Part 1. Find the boundary work $W$ done by the ammonia in kJ.
> **Hint**
>
> At constant pressure, $W = p(V_2 - V_1) = mR(T_2 - T_1)$ with $R = R_u / M$.
>
> **Work**
>
> $R = 8.3143/17 = 0.4891\text{ kJ/(kg}\cdot\text{K)}$; $W = (20)(0.4891)(100 - 40) = 586.9\text{ kJ}$
>
> **Answer:** $W = 586.9$ kJ

> [!question]- Part 2. Find the change in internal energy $\Delta U$ in kJ.
> **Hint**
>
> Apply the first law for a closed system: $\Delta U = Q - W$.
>
> **Work**
>
> $\Delta U = 1,787 - 586.9 = 1,200.1\text{ kJ}$
>
> **Answer:** $ΔU = 1,200.1$ kJ

### TP1P4

0.15 kg of a hot metal at 90 ${}^\circ\text{C}$ is plunged into 0.04 kg of water ($c_w = 4.19\text{ kJ/(kg}\cdot\text{K)}$) at 15 ${}^\circ\text{C}$ in an insulated vessel. The mixture settles at 40 ${}^\circ\text{C}$ with no phase change.

> [!question]- Part 1. Find the specific heat $c_m$ of the metal in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> Set heat lost by the metal equal to heat gained by the water: $m_m c_m (t_m - t_f) = m_w c_w (t_f - t_w)$.
>
> **Work**
>
> $c_m = \frac{(0.04)(4.19)(40 - 15)}{(0.15)(90 - 40)} = 0.559\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $c_m = 0.5587$ kJ/(kg·K)

### TP1P5

15 kg of hot iron ($c = 0.40\text{ kJ/(kg}\cdot\text{K)}$) at 220 ${}^\circ\text{C}$ is placed into 16 kg of water ($c_w = 4.187\text{ kJ/(kg}\cdot\text{K)}$) at 15 ${}^\circ\text{C}$ inside an insulated tank.

> [!question]- Part 1. Find the equilibrium temperature $t_f$ in ${}^\circ\text{C}$.
> **Hint**
>
> Balance heat lost by iron with heat gained by water: $m_h c_h (t_h - t_f) = m_w c_w (t_f - t_w)$.
>
> **Work**
>
> $t_f = \frac{(15)(0.40)(220) + (16)(4.187)(15)}{(15)(0.40) + (16)(4.187)} = 31.85{}^\circ\text{C}$
>
> **Answer:** $t_f = 31.85$ °C

> [!question]- Part 2. Find the entropy change of the iron $\Delta S_{\text{iron}}$ in kJ/K (include the sign).
> **Hint**
>
> Use $\Delta S = m c \ln(T_f / T_i)$ with temperatures in kelvin ($+273.15$).
>
> **Work**
>
> $\Delta S_{\text{iron}} = (6.00) \ln\left(\frac{ 305.00 }{ 493.15 }\right) = -2.88\text{ kJ/K}$
>
> **Answer:** $ΔS_iron = -2.883$ kJ/K

> [!question]- Part 3. Find the net entropy change $\Delta S_{\text{net}}$ of the isolated iron-water system in kJ/K.
> **Hint**
>
> Add the entropy changes of both bodies: $\Delta S_{\text{net}} = \Delta S_{\text{iron}} + \Delta S_{\text{water}}$.
>
> **Work**
>
> $\Delta S_{\text{water}} = (66.99) \ln\left(\frac{ 305.00 }{ 288.15 }\right) = 3.81\text{ kJ/K}$; $\Delta S_{\text{net}} = -2.88 + 3.81 = 0.92\text{ kJ/K}$
>
> **Answer:** $ΔS_net = 0.9245$ kJ/K

### TP1P6

A rigid tank holds a saturated liquid-vapor water mixture in equilibrium at 1 MPa ($v_f = 0.0011273\text{ m}^3/\text{kg}$, $v_g = 0.1944\text{ m}^3/\text{kg}$, $h_f = 762.81\text{ kJ/kg}$, $h_{fg} = 2015.3\text{ kJ/kg}$). Saturated liquid occupies 20% of the tank volume, and saturated vapor occupies the rest.

> [!question]- Part 1. Find the steam quality $x$ (as a decimal).
> **Hint**
>
> Write masses per unit tank volume: $m_f/V = (f_L/100)/v_f$ and $m_g/V = (1 - f_L/100)/v_g$, then $x = m_g/(m_g + m_f)$.
>
> **Work**
>
> $m_f/V = 177.42$, $m_g/V = 4.115$; $x = \frac{ 4.115 }{ 4.115 + 177.42 } = 0.0227$
>
> **Answer:** $x = 0.02267$

> [!question]- Part 2. Find the specific enthalpy $h$ of the mixture in kJ/kg.
> **Hint**
>
> Apply the wet mixture formula $h = h_f + x h_{fg}$.
>
> **Work**
>
> $h = 762.81 + (0.0227)(2015.3) = 808.5\text{ kJ/kg}$
>
> **Answer:** $h = 808.5$ kJ/kg

### TP1P7

An air-standard Otto engine ($k = 1.4$) has a bore of 18 cm, stroke of 30 cm, and clearance volume of 1600 $\text{cm}^3$. Intake air begins isentropic compression at 20 ${}^\circ\text{C}$.

> [!question]- Part 1. Find the compression ratio $r$.
> **Hint**
>
> Compute displacement $V_D = (\pi/4) D^2 L$, then $r = (V_c + V_D)/V_c$.
>
> **Work**
>
> $V_D = \frac{\pi}{4}(18)^2(30) = 7,634.07\text{ cm}^3$; $r = \frac{ 1600 + 7,634.07 }{ 1600 } = 5.771$
>
> **Answer:** $r = 5.771$

> [!question]- Part 2. Find the air-standard Otto thermal efficiency $e$ in %.
> **Hint**
>
> Use $e = (1 - 1/r^{k-1}) \times 100\%$ with $k = 1.4$.
>
> **Work**
>
> $e = \left(1 - \frac{1}{(5.771)^{0.4}}\right) \times 100 = 50.40\%$
>
> **Answer:** $e = 50.40$ %

> [!question]- Part 3. Find the temperature $T_2$ at the end of isentropic compression in K.
> **Hint**
>
> Convert $t_1$ to K ($+273$) and apply $T_2 = T_1 r^{k-1}$.
>
> **Work**
>
> $T_1 = 20 + 273 = 293\text{ K}$; $T_2 = 293(5.771)^{0.4} = 590.7\text{ K}$
>
> **Answer:** $T_2 = 590.7$ K

### TP1P8

A Carnot heat engine operates between a hot reservoir at 375 ${}^\circ\text{C}$ and a cold reservoir at 75 ${}^\circ\text{C}$, receiving 70 kW of heat from the source.

> [!question]- Part 1. Find the Carnot thermal efficiency $e$ in %.
> **Hint**
>
> Convert both temperatures to kelvin ($+273$) and use $e = (T_H - T_L)/T_H \times 100\%$.
>
> **Work**
>
> $T_H = 648\text{ K}$, $T_L = 348\text{ K}$; $e = \frac{ 648 - 348 }{ 648 } \times 100 = 46.30\%$
>
> **Answer:** $e = 46.30$ %

> [!question]- Part 2. Find the net power output $\dot{W}$ in kW.
> **Hint**
>
> Multiply heat input by the Carnot efficiency: $\dot{W} = \dot{Q}_H (T_H - T_L)/T_H$.
>
> **Work**
>
> $\dot{W} = (70)\left(\frac{ 648 - 348 }{ 648 }\right) = 32.41\text{ kW}$
>
> **Answer:** $Ẇ = 32.41$ kW


## Terms

> [!question]- TP1T1. Absolute pressure vs. gage and vacuum pressure
> Absolute pressure is measured from a perfect vacuum ($p_{\text{abs}} = p_{\text{atm}} + p_{\text{gage}}$ above atmospheric, or $p_{\text{atm}} - p_{\text{vac}}$ below atmospheric). Gage and vacuum pressures are measured relative to local atmospheric pressure.

> [!question]- TP1T2. Specific volume ($v$) and specific gravity (SG)
> Specific volume is volume per unit mass, $v = V/m = 1/\rho$ (in $\text{m}^3/\text{kg}$). Specific gravity is the ratio of a substance's density to that of water ($\rho_{\text{water}} = 1000\text{ kg/m}^3$ or $62.4\text{ lb/ft}^3$).

> [!question]- TP1T3. Flow energy (flow work)
> The mechanical energy needed to push a flowing fluid into or out of a control volume, equal to $pV$ (or $pv$ per unit mass).

> [!question]- TP1T4. Enthalpy ($h$)
> A combined thermodynamic property defined as internal energy plus flow energy: $h = u + pv$ (in $\text{kJ/kg}$ or $\text{Btu/lb}$).

> [!question]- TP1T5. Specific gas constant ($R$)
> The universal gas constant divided by a gas's molar mass ($R = R_u / M$). For air, $R = 0.287\text{ kJ/(kg}\cdot\text{K)} = 53.3\text{ ft-lb/(lb}\cdot\text{R)}$.

> [!question]- TP1T6. Specific heat ratio ($k$)
> The dimensionless ratio of constant-pressure to constant-volume specific heat, $k = c_p / c_v$. For cold air-standard analysis, $k = 1.4$.

> [!question]- TP1T7. Polytropic process
> A general quasi-equilibrium gas process following $pV^n = \text{constant}$, where the exponent $n$ covers special cases: $n = 0$ (isobaric), $n = 1$ (isothermal), $n = k$ (isentropic), and $n = \infty$ (isochoric).

> [!question]- TP1T8. Quality ($x$) and moisture content ($y$)
> In a saturated liquid-vapor mixture, quality $x = m_g / (m_f + m_g)$ is the mass fraction of vapor, and moisture content $y = 1 - x$ is the mass fraction of liquid.

> [!question]- TP1T9. Saturation dome ($f$ and $g$ states)
> The bell-shaped region on a $T$-$s$ or $p$-$v$ diagram where liquid and vapor coexist at constant saturation temperature and pressure. Subscript $f$ marks saturated liquid; subscript $g$ marks saturated vapor.

> [!question]- TP1T10. Compression ratio ($r$) of an Otto engine
> The ratio of total cylinder volume at bottom dead center to clearance volume at top dead center: $r = V_1 / V_2 = (V_c + V_D) / V_c = 1 + V_D / V_c$.


## Theory check

> [!question]- TP1C1. Why must gage pressure be converted to absolute pressure before using $pV = mRT$ or $p_1/T_1 = p_2/T_2$?
> Ideal gas state ratios are proportional to total (absolute) pressure above zero vacuum. Using gage pressure omits $p_{\text{atm}}$ and shifts the answer (for example, a heated tire problem can be off by about 2 psi).

> [!question]- TP1C2. Why does the Carnot efficiency formula fail if you substitute temperatures in ${}^\circ\text{C}$ or ${}^\circ\text{F}$?
> Carnot efficiency depends on the ratio of absolute thermodynamic temperatures ($T_L / T_H$). Celsius and Fahrenheit have shifted zero points, which distorts the ratio and gives a false efficiency.

> [!question]- TP1C3. Why is $c_p$ always greater than $c_v$ for an ideal gas?
> At constant pressure, the gas expands as it is heated and performs boundary work ($p\Delta V = mR\Delta T$), so extra heat equal to $R$ per unit mass per degree is required beyond raising internal energy ($c_p - c_v = R$).

> [!question]- TP1C4. When steam or gas is heated or cooled inside a rigid closed vessel, does heat transfer equal $\Delta U$ or $\Delta H$?
> It equals $\Delta U$. A rigid vessel has constant volume, so boundary work $W = \int p\,dV = 0$, and the closed-system first law reduces to $Q = \Delta U$.

> [!question]- TP1C5. If liquid and vapor each occupy half the volume of a saturated water tank at 1 MPa, why is the quality $x$ far below 50%?
> Quality is a mass fraction, not a volume fraction. Saturated vapor has a much larger specific volume than saturated liquid ($v_g \gg v_f$), so half the tank volume holds very little vapor mass (about 0.58% at 1 MPa).

> [!question]- TP1C6. When hot iron is dropped into cold water inside an insulated tank, what sign must the net entropy change have, and why is $-Q/T_f$ wrong for the iron?
> By the second law, $\Delta S_{\text{net}} = \Delta S_{\text{iron}} + \Delta S_{\text{water}}$ must be positive for an isolated irreversible mixing process. Using $-Q/T_f$ treats the cooling as isothermal at $T_f$ instead of integrating $mc\,dT/T = mc\ln(T_f/T_i)$.

> [!question]- TP1C7. In a calorimetry problem where hot metal is plunged into liquid water and both remain in their original phases, how should a given latent heat of ice be handled?
> Ignore it as a distractor. Latent heat enters the energy balance only when a substance actually melts, freezes, boils, or condenses.

> [!question]- TP1C8. When does an adiabatic process of an ideal gas follow $pV^k = \text{constant}$, and how do board problems treat the phrase 'adiabatic compression'?
> Strictly, $pV^k = C$ holds only when the process is both adiabatic ($Q = 0$) and reversible (isentropic). Standard ME board problems treat 'adiabatic compression' of an ideal gas as isentropic unless an isentropic efficiency is specified.
