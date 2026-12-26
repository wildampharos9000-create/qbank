---
type: drill-set
generated: drill_to_md
drill: thermo1-properties-of-pure-compressible
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "Properties of Pure Compressible Substances"
companion: "[[Properties of Pure Compressible Substances - Reviewer]]"
tags:
  - drill
---
# Properties of Pure Compressible Substances - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Properties of Pure Compressible Substances - Reviewer]].

## Formulas from memory

> [!question]- PS1F1. Specific enthalpy $h$ and total enthalpy $H$ (with key $Pv$ unit conversions)
> $$h = u + Pv \qquad H = U + PV$$ with $h, u$ in $\text{kJ/kg}$, $P$ in $\text{kPa}$, and $v$ in $\text{m}^3\text{/kg}$ ($1\text{ kPa}\cdot\text{m}^3 = 1\text{ kJ}$, $1\text{ MPa}\cdot\text{m}^3 = 1000\text{ kJ}$).

> [!question]- PS1F2. Degrees of superheat (${}^\circ\text{SH}$) for a superheated vapor
> $${}^\circ\text{SH} = T_{\text{actual}} - T_{\text{sat}@P}$$ in $^\circ\text{C}$ (or $\text{K}$, $^\circ\text{F}$, $\text{R}$), always a positive magnitude.

> [!question]- PS1F3. Degrees of subcooling (${}^\circ\text{SC}$ or ${}^\circ\text{SB}$) for a subcooled liquid
> $${}^\circ\text{SC} = {}^\circ\text{SB} = T_{\text{sat}@P} - T_{\text{actual}}$$ in $^\circ\text{C}$ (or $\text{K}$, $^\circ\text{F}$, $\text{R}$), always a positive magnitude.

> [!question]- PS1F4. Quality (dryness fraction) $x$ and moisture content $y$ from phase masses
> $$x = \frac{m_g}{m_t} = \frac{m_g}{m_f + m_g}, \qquad y = \frac{m_f}{m_t} = 1 - x$$ defined only for saturated mixtures ($0 \le x \le 1$).

> [!question]- PS1F5. Wet-mixture property equations for $v, u, h, s$ in terms of quality $x$
> $$y = y_f + x y_{fg} = (1 - x)y_f + x y_g$$ where $y \in \{v, u, h, s\}$ and $y_{fg} = y_g - y_f$.

> [!question]- PS1F6. Lever rule for finding quality $x$ from a known wet-mixture property $y$
> $$x = \frac{y - y_f}{y_{fg}} = \frac{y - y_f}{y_g - y_f}$$ valid only when $y_f \le y \le y_g$ ($y \in \{v, u, h, s\}$).

> [!question]- PS1F7. Phase volumes $V_f$ and $V_g$ and total volume $V$ of a saturated mixture
> $$V_f = m_f v_f = (1 - x)m_t v_f, \qquad V_g = m_g v_g = x m_t v_g, \qquad V = V_f + V_g = m_t v$$ with $V$ in $\text{m}^3$, $m$ in $\text{kg}$, and $v$ in $\text{m}^3\text{/kg}$.

> [!question]- PS1F8. Constant-pressure heat transfer $q$ and complete evaporation volume change $\Delta V$ and heat $Q$
> $$q = \Delta h = h_2 - h_1$$ For complete constant-pressure vaporization ($x = 0$ to $x = 1$): $\Delta V = m v_{fg}$ and $Q = m h_{fg}$.

> [!question]- PS1F9. Linear interpolation factor $f$ and interpolated property $\psi$ between $(\phi_1, \psi_1)$ and $(\phi_2, \psi_2)$
> $$f = \frac{\phi - \phi_1}{\phi_2 - \phi_1}, \qquad \psi = \psi_1 + f(\psi_2 - \psi_1)$$ with $0 \le f \le 1$.

> [!question]- PS1F10. Compressed liquid approximation for $v, u, h$ when Table A-7 is unavailable
> $$v \approx v_{f@T}, \qquad u \approx u_{f@T}, \qquad h \approx h_{f@T}$$ Always evaluate saturated liquid properties at the given temperature $T$, never at $P$.

> [!question]- PS1F11. Pressure-corrected enthalpy approximation for a compressed liquid
> $$h \approx h_{f@T} + v_{f@T}(P - P_{\text{sat}@T})$$ with $v_f$ in $\text{m}^3\text{/kg}$ and $P, P_{\text{sat}}$ in $\text{kPa}$ so the correction term is in $\text{kJ/kg}$.

> [!question]- PS1F12. Benchmark critical point and triple point values for water (Cengel 8e / IAPWS)
> Critical point: $T_{\text{cr}} = 373.95^\circ\text{C}$ ($647.10\text{ K}$), $P_{\text{cr}} = 22.064\text{ MPa}$, $v_{\text{cr}} = 0.003106\text{ m}^3\text{/kg}$ ($h_{fg} = 0$). Triple point: $T_{\text{tp}} = 0.01^\circ\text{C}$ ($273.16\text{ K}$), $P_{\text{tp}} = 0.6117\text{ kPa}$.


## Problems with fresh numbers

### PS1P1

A steam boiler operates at $5\text{ MPa}$, where the saturation temperature of water is $T_{\text{sat}} = 263.94^\circ\text{C}$ (Table A-5). Superheated steam leaves the superheater at 290 $^\circ\text{C}$, while subcooled feedwater enters the economizer at 200 $^\circ\text{C}$ at the same pressure.

> [!question]- Part 1. Find the degrees of superheat (${}^\circ\text{SH}$) of the outlet steam in $^\circ\text{C}$.
> **Hint**
>
> ${}^\circ\text{SH} = T_{\text{actual}} - T_{\text{sat}@P}$
>
> **Work**
>
> ${}^\circ\text{SH} = 290 - 263.94 = 26.06^\circ\text{C}$
>
> **Answer:** $deg SH = 26.06$ °C

> [!question]- Part 2. Find the degrees of subcooling (${}^\circ\text{SB}$) of the entering feedwater in $^\circ\text{C}$.
> **Hint**
>
> ${}^\circ\text{SB} = T_{\text{sat}@P} - T_{\text{actual}}$
>
> **Work**
>
> ${}^\circ\text{SB} = 263.94 - 200 = 63.94^\circ\text{C}$
>
> **Answer:** $deg SB = 63.94$ °C

### PS1P2

Subcooled liquid water with specific enthalpy $h_1 = 125\text{ kJ/kg}$ is heated at a constant pressure of $101.325\text{ kPa}$ ($h_f = 419.06\text{ kJ/kg}$, $h_{fg} = 2256.5\text{ kJ/kg}$, $h_g = 2675.6\text{ kJ/kg}$) until it becomes superheated steam with $h_4 = 2785\text{ kJ/kg}$.

> [!question]- Part 1. Find the sensible heat added to the liquid ($q_{12}$) and the sensible heat added to the vapor ($q_{34}$) in $\text{kJ/kg}$.
> **Hint**
>
> $q_{12} = h_f - h_1$ and $q_{34} = h_4 - h_g$
>
> **Work**
>
> $q_{12} = 419.06 - 125 = 294.06\text{ kJ/kg}$; $q_{34} = 2785 - 2675.6 = 109.40\text{ kJ/kg}$
>
> **Answer:** $q_12 = 294.06$ kJ/kg; $q_34 = 109.40$ kJ/kg

> [!question]- Part 2. Find the total heat added per kilogram ($q_{14}$) in $\text{kJ/kg}$ and the latent heat share as a percentage of total heat.
> **Hint**
>
> $q_{14} = h_4 - h_1$ and $\%\text{ latent} = (h_{fg}/q_{14}) \times 100\%$
>
> **Work**
>
> $q_{14} = 2785 - 125 = 2,660.00\text{ kJ/kg}$; $\%\text{ latent} = (2256.5 / 2,660.00) \times 100 = 84.8\%$
>
> **Answer:** $q_14 = 2,660.00$ kJ/kg; $latent share = 84.83$ %

### PS1P3

A mass of 920 g of saturated liquid water is completely vaporized at a constant pressure of $100\text{ kPa}$. From Table A-5 at $100\text{ kPa}$: $v_f = 0.001043\text{ m}^3\text{/kg}$, $v_g = 1.6941\text{ m}^3\text{/kg}$, and $h_{fg} = 2257.5\text{ kJ/kg}$.

> [!question]- Part 1. Find the volume change $\Delta V$ during complete vaporization in $\text{m}^3$.
> **Hint**
>
> Convert mass to $\text{kg}$, then $\Delta V = m(v_g - v_f)$
>
> **Work**
>
> $m = 920/1000 = 0.92\text{ kg}$; $v_{fg} = 1.6941 - 0.001043 = 1.6931\text{ m}^3\text{/kg}$; $\Delta V = (0.92)(1.6931) = 1.5576\text{ m}^3$
>
> **Answer:** $dV = 1.5576$ m^3

> [!question]- Part 2. Find the total energy transferred to the water ($Q$) in $\text{kJ}$.
> **Hint**
>
> $Q = m h_{fg}$
>
> **Work**
>
> $Q = (0.92)(2257.5) = 2,076.9\text{ kJ}$
>
> **Answer:** $Q = 2,076.9$ kJ

### PS1P4

A rigid tank contains a saturated liquid-vapor mixture of water at $90^\circ\text{C}$ ($P_{\text{sat}} = 70.183\text{ kPa}$, $v_f = 0.001036\text{ m}^3\text{/kg}$, $v_g = 2.3593\text{ m}^3\text{/kg}$). Inside the tank are 9.5 kg of saturated liquid and 2.5 kg of saturated vapor.

> [!question]- Part 1. Find the quality $x$ (as a decimal) and the mixture specific volume $v$ in $\text{m}^3\text{/kg}$.
> **Hint**
>
> $x = m_g/(m_f + m_g)$ and $v = v_f + x(v_g - v_f)$
>
> **Work**
>
> $m_t = 9.5 + 2.5 = 12.0\text{ kg}$; $x = 2.5/12.0 = 0.208$; $v = 0.001036 + (0.208)(2.3593 - 0.001036) = 0.4923\text{ m}^3\text{/kg}$
>
> **Answer:** $x = 0.2083$; $v = 0.4923$ m^3/kg

> [!question]- Part 2. Find the total volume of the tank $V$ in $\text{m}^3$.
> **Hint**
>
> $V = m_f v_f + m_g v_g = m_t v$
>
> **Work**
>
> $V = (9.5)(0.001036) + (2.5)(2.3593) = 5.908\text{ m}^3$
>
> **Answer:** $V = 5.908$ m^3

### PS1P5

A 60-L rigid vessel contains 3.0 kg of refrigerant-134a at $160\text{ kPa}$. From Table A-12 at $160\text{ kPa}$: $T_{\text{sat}} = -15.60^\circ\text{C}$, $v_f = 0.0007435\text{ m}^3\text{/kg}$, $v_g = 0.12355\text{ m}^3\text{/kg}$, $h_f = 31.18\text{ kJ/kg}$, and $h_{fg} = 209.96\text{ kJ/kg}$.

> [!question]- Part 1. Find the specific volume $v$ in $\text{m}^3\text{/kg}$ and the quality $x$ (as a decimal).
> **Hint**
>
> Convert liters to $\text{m}^3$ ($V = V_L/1000$), compute $v = V/m_t$, then $x = (v - v_f)/(v_g - v_f)$
>
> **Work**
>
> $v = 0.060/3.0 = 0.0200\text{ m}^3\text{/kg}$; $x = (0.0200 - 0.0007435)/(0.12355 - 0.0007435) = 0.157$
>
> **Answer:** $v = 0.02000$ m^3/kg; $x = 0.1568$

> [!question]- Part 2. Find the specific enthalpy $h$ in $\text{kJ/kg}$ and the volume occupied by the vapor phase $V_g$ in $\text{m}^3$.
> **Hint**
>
> $h = h_f + x h_{fg}$ and $V_g = x m_t v_g$
>
> **Work**
>
> $h = 31.18 + (0.1568)(209.96) = 64.10\text{ kJ/kg}$; $V_g = (0.1568)(3.0)(0.12355) = 0.0581\text{ m}^3$
>
> **Answer:** $h = 64.10$ kJ/kg; $V_g = 0.05812$ m^3

### PS1P6

Superheated steam at $P = 0.5\text{ MPa}$ ($500\text{ kPa}$) has specific enthalpy $h = 2924\text{ kJ/kg}$. From Table A-6 at $0.5\text{ MPa}$: at $200^\circ\text{C}$, $h_1 = 2855.8\text{ kJ/kg}$ and $v_1 = 0.42503\text{ m}^3\text{/kg}$; at $250^\circ\text{C}$, $h_2 = 2961.0\text{ kJ/kg}$ and $v_2 = 0.47443\text{ m}^3\text{/kg}$.

> [!question]- Part 1. Find the linear interpolation factor $f$ and the steam temperature $T$ in $^\circ\text{C}$.
> **Hint**
>
> $f = (h - h_1)/(h_2 - h_1)$ and $T = T_1 + f(T_2 - T_1)$
>
> **Work**
>
> $f = (2924 - 2855.8)/(2961.0 - 2855.8) = 0.6483$; $T = 200 + (0.6483)(250 - 200) = 232.4^\circ\text{C}$
>
> **Answer:** $f = 0.6483$; $T = 232.4$ °C

> [!question]- Part 2. Using linear interpolation, find the specific volume $v$ in $\text{m}^3\text{/kg}$ and the specific internal energy $u = h - Pv$ in $\text{kJ/kg}$.
> **Hint**
>
> $v = v_1 + f(v_2 - v_1)$, then $u = h - Pv$ with $P = 500\text{ kPa}$
>
> **Work**
>
> $v = 0.42503 + (0.6483)(0.47443 - 0.42503) = 0.4571\text{ m}^3\text{/kg}$; $u = 2924 - (500)(0.4571) = 2,695.5\text{ kJ/kg}$
>
> **Answer:** $v = 0.4571$ m^3/kg; $u = 2,695.5$ kJ/kg

### PS1P7

Compressed liquid water at $T = 60^\circ\text{C}$ is pumped to a pressure of $P = 3.5\text{ MPa}$. From Table A-4 at $60^\circ\text{C}$: $P_{\text{sat}} = 19.947\text{ kPa}$, $v_f = 0.001017\text{ m}^3\text{/kg}$, and $h_f = 251.18\text{ kJ/kg}$.

> [!question]- Part 1. Compute the pressure-work enthalpy correction $\Delta h_P = v_{f@T}(P - P_{\text{sat}@T})$ in $\text{kJ/kg}$.
> **Hint**
>
> Convert $P$ from $\text{MPa}$ to $\text{kPa}$ ($P_{\text{kPa}} = 1000 P_{\text{MPa}}$) before multiplying by $v_f$
>
> **Work**
>
> $P = 3,500\text{ kPa}$; $\Delta h_P = (0.001017)(3,500 - 19.947) = 3.54\text{ kJ/kg}$
>
> **Answer:** $dh_P = 3.539$ kJ/kg

> [!question]- Part 2. Compute the pressure-corrected specific enthalpy $h$ in $\text{kJ/kg}$ and the percentage increase over the simple $h_{f@T}$ approximation.
> **Hint**
>
> $h \approx h_{f@T} + \Delta h_P$ and $\%\text{ increase} = (\Delta h_P / h_{f@T}) \times 100\%$
>
> **Work**
>
> $h = 251.18 + 3.54 = 254.72\text{ kJ/kg}$; $\%\text{ increase} = (3.54 / 251.18) \times 100 = 1.41\%$
>
> **Answer:** $h = 254.72$ kJ/kg; $pct increase = 1.409$ %


## Terms

> [!question]- PS1T1. Pure substance
> Matter with a fixed, homogeneous chemical composition throughout, even across multiple phases (for example, $\mathrm{H_2O}$ in liquid, ice, or steam form, or single-phase gaseous air).

> [!question]- PS1T2. Working substance
> The fluid medium in a thermodynamic system from which energy can be stored, transferred, or extracted as heat and work (such as steam in a Rankine plant or R-134a in a chiller).

> [!question]- PS1T3. Phase
> A quantity of matter having a distinct, uniform molecular arrangement throughout and separated from other phases by identifiable boundary surfaces (solid, liquid, gas, or distinct solid/liquid forms).

> [!question]- PS1T4. Compressed (subcooled) liquid
> A liquid that is not about to vaporize: its pressure exceeds $P_{\text{sat}@T}$ ($P > P_{\text{sat}@T}$), or equivalently its temperature is below $T_{\text{sat}@P}$ ($T < T_{\text{sat}@P}$).

> [!question]- PS1T5. Saturated liquid and saturated vapor
> A saturated liquid ($x = 0$) is a liquid about to vaporize at $T_{\text{sat}@P}$ with no vapor; a saturated vapor ($x = 1$) is a dry vapor about to condense at $T_{\text{sat}@P}$ with no liquid droplets.

> [!question]- PS1T6. Superheated vapor
> A vapor that is not about to condense: its temperature is higher than $T_{\text{sat}@P}$ ($T > T_{\text{sat}@P}$), or its pressure is lower than $P_{\text{sat}@T}$ ($P < P_{\text{sat}@T}$).

> [!question]- PS1T7. Saturation temperature ($T_{\text{sat}}$) and saturation pressure ($P_{\text{sat}}$)
> The paired temperature and pressure at which a pure substance changes phase; raising pressure always increases the boiling temperature $T_{\text{sat}}$.

> [!question]- PS1T8. Sensible heat vs. latent heat
> Sensible heat changes a substance's temperature without phase change; latent heat changes phase at constant temperature and pressure (fusion $h_{if}$, vaporization $h_{fg}$).

> [!question]- PS1T9. Critical point and supercritical fluid
> The critical point is the peak of the vapor dome where saturated liquid and vapor states merge ($v_{fg} = h_{fg} = s_{fg} = 0$). Above $P_{\text{cr}}$, a supercritical fluid shifts smoothly in density without a distinct boiling plateau.

> [!question]- PS1T10. Triple point, triple line, and sublimation
> The triple point is the unique $(T_{\text{tp}}, P_{\text{tp}})$ where solid, liquid, and vapor coexist in equilibrium (a point on $P$-$T$, a horizontal triple line on $P$-$v$ and $T$-$v$). Sublimation is direct solid-to-vapor transition at $P < P_{\text{tp}}$.

> [!question]- PS1T11. Reference state (in thermodynamic tables)
> An arbitrary state where unmeasurable properties are set to zero (water in Cengel/IAPWS: $u_f = s_f = 0$ at $0.01^\circ\text{C}$; R-134a: $h_f = s_f = 0$ at $-40^\circ\text{C}$). Differences ($\Delta u, \Delta h, \Delta s$) cancel the reference within one table set.


## Theory check

> [!question]- PS1C1. Why is a mixture of liquid water and steam a pure substance, whereas a mixture of liquid air and gaseous air is not?
> Liquid water and steam are both $100\%\ \mathrm{H_2O}$ with identical composition. In two-phase air, oxygen and nitrogen condense at different temperatures, so the liquid phase becomes richer in $\mathrm{O_2}$ than the gas phase above it.

> [!question]- PS1C2. Can temperature and pressure alone fix the state and enthalpy of a wet steam mixture inside the vapor dome?
> No. Inside the two-phase dome, $P$ and $T$ are dependent ($T = T_{\text{sat}}(P)$). Any enthalpy from $h_f$ to $h_g$ shares that $(P, T)$ pair, so a second independent property ($x, v, u, h$, or $s$) is required.

> [!question]- PS1C3. Why can a low-quality wet steam mixture (such as $x = 0.20$ at $90^\circ\text{C}$) have over $99\%$ of its tank volume occupied by vapor?
> Because saturated vapor specific volume $v_g$ is orders of magnitude larger than saturated liquid specific volume $v_f$ (at $90^\circ\text{C}$, $v_g/v_f \approx 2277$), so a small mass fraction of vapor fills nearly the entire vessel.

> [!question]- PS1C4. How does latent heat of vaporization $h_{fg}$ change as pressure rises toward $P_{\text{cr}}$, and what happens during heating at $P > P_{\text{cr}}$?
> As pressure increases toward $P_{\text{cr}} = 22.064\text{ MPa}$, $h_{fg}$ decreases steadily to $0$ at the critical point. Above $P_{\text{cr}}$, no boiling plateau or phase boundary forms and density decreases continuously.

> [!question]- PS1C5. Why does solid $\mathrm{CO_2}$ (dry ice) turn directly into gas at $1\text{ atm}$ instead of melting into a liquid?
> The triple-point pressure of $\mathrm{CO_2}$ is $517\text{ kPa}$ ($5.1\text{ atm}$). Because atmospheric pressure ($101.325\text{ kPa}$) is below $P_{\text{tp}}$, no stable liquid phase can exist and dry ice sublimes directly.

> [!question]- PS1C6. How do isobars slope on a $T$-$v$ diagram compared to isotherms on a $P$-$v$ diagram, and why does water's fusion line lean left on $P$-$T$?
> Isobars slope upward in single-phase regions on $T$-$v$ (flat across the dome), while isotherms slope downward on $P$-$v$. Water expands on freezing ($\rho_{\text{ice}} < \rho_{\text{liquid}}$), so higher pressure lowers its melting point and tilts the fusion line left.

> [!question]- PS1C7. Why must compressed liquid properties be approximated at $T_{\text{given}}$ rather than $P_{\text{given}}$ when Table A-7 is unavailable?
> Compressed liquid properties depend strongly on temperature and very weakly on pressure. Reading $h_f$ at $P_{\text{given}}$ evaluates the liquid at the much higher $T_{\text{sat}@P}$ and causes massive error.

> [!question]- PS1C8. If applying $x = (u - u_f)/u_{fg}$ at a given pressure yields $x = 1.15$, what does that indicate?
> Quality $x$ is defined only for $0 \le x \le 1$ inside the vapor dome. Getting $x > 1$ means $u > u_g$, so the steam is superheated vapor and must be evaluated in Table A-6.
