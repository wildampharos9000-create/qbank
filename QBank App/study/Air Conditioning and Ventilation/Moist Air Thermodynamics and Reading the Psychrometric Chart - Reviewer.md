---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Air-conditioning and Ventilation Systems
topic: "Psychrometrics"
drill: acv-moist-air-thermodynamics-and
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reviewer
  - psychrometrics
  - pipe
---

# Moist Air Thermodynamics and Reading the Psychrometric Chart - Reviewer

> [!abstract] What this lesson asks for
> - Partial pressures ($P_v,P_a$), humidity ratio ($\omega$), specific volume ($v$), masses ($m_a,m_v$), and density ($\rho$) from $(T_{\text{db}},\phi,P)$ or $(\omega,P,T_{\text{db}})$.
> - Degree of saturation ($\mu$) vs. relative humidity ($\phi$) and enthalpy ($h$) under textbook and Philippine board conventions.
> - Dew-point temperature ($T_{\text{dp}}$) and surface condensation checks.
> - Sling psychrometer states from $(T_{\text{db}},T_{\text{wb}},P)$ via adiabatic saturation, Carrier, or modified Apjohn equations.
> - Reading the standard sea-level SI psychrometric chart ($101.325\text{ kPa}$) and correcting for altitude.

Full treatment, derivations, and worked steps: [[Moist Air Thermodynamics and Reading the Psychrometric Chart]].

## 1. Terms

- **Dry air and moist air.** Dry air has fixed apparent molar mass $M_a=28.97\text{ kg/kmol}$ ($R_a=0.2870\text{ kJ/kg}\cdot\text{K}$); water vapor has $M_v=18.015\text{ kg/kmol}$ ($R_v=0.4615\text{ kJ/kg}\cdot\text{K}$). From $-10,{}^\circ\text{C}$ to $50,{}^\circ\text{C}$, $P_g\le 12.352\text{ kPa}$, so moist air behaves as an ideal-gas mixture within $0.2\%$ error and $h_v(T,P_v)\approx h_g(T)$.

![[psychro-01-vapor-ts-diagram.webp|420]]
*Water $T$-$s$ diagram showing superheated vapor (State 1), constant-$P_v$ cooling to $T_{\text{dp}}$ (State 2), isothermal saturation to $P_g$ (State $g$), and $h_v\approx h_g(T)$ below $50,{}^\circ\text{C}$.*

- **Humidity ratio ($\omega$ or $w$).** Specific humidity or moisture content: mass of water vapor per kilogram of dry air ($\text{kg H}_2\text{O}/\text{kg d.a.}$).
- **Relative humidity ($\phi$ or RH).** Ratio of actual vapor pressure $P_v$ to saturation pressure $P_g(T_{\text{db}})$. Sensible heating at constant $\omega$ raises $P_g$ and drops $\phi$.
- **Degree of saturation ($\mu$).** Ratio of actual humidity ratio $\omega$ to saturated humidity ratio $\omega_s$ at the same $(T_{\text{db}},P)$. Always $\mu\le\phi$, equal only at $\phi=0\%$ and $100\%$.
- **Specific volume ($v$) and density ($\rho$).** Specific volume is total volume per kilogram of dry air ($V/m_a$). Total moist-air density is $\rho=(m_a+m_v)/V=(1+\omega)/v$.

>
> [!tip] Quick fact At the same $(T,P)$, moist air is less dense than dry air because water vapor ($M_v=18.015$) is lighter than dry air ($M_a=28.97$).
> 

- **Humid specific heat ($c_{p,m}$).** Heat capacity of $(1+\omega)\text{ kg}$ of moist air per kilogram of dry air, about $1.022\text{ kJ/kg d.a.}\cdot\text{K}$ at room conditions.
- **Dew-point temperature ($T_{\text{dp}}$).** Saturation temperature at the actual vapor pressure, $T_{\text{sat}}(P_v)$. Any surface colder than $T_{\text{dp}}$ condenses moisture.
- **Adiabatic saturation ($T^*$) and wet-bulb temperature ($T_{\text{wb}}$).** $T^*$ is the saturated exit temperature of an insulated steady-flow channel with makeup water at $T^*$; it is a thermodynamic property. $T_{\text{wb}}$ is the steady reading of a wetted-wick thermometer (sling psychrometer). For air-water vapor at atmospheric pressure, $\text{Le}\approx 0.945\approx 1$, so $T_{\text{wb}}\approx T^*$ within $0.1,{}^\circ\text{C}$. Other gas-vapor pairs (such as air-ethanol) have $\text{Le}\ne 1$ and $T_{\text{wb}}\ne T^*$.

![[psychro-03-adiabatic-saturator.webp|420]]
*Steady-flow adiabatic saturator defining $T^*$ (left) and wetted-wick wet-bulb thermometer defining $T_{\text{wb}}$ (right).*

- **Wet-bulb depression (WBD).** $T_{\text{db}}-T_{\text{wb}}$. Always $T_{\text{dp}}\le T_{\text{wb}}\le T_{\text{db}}$; at saturation ($\phi=100\%$), $\text{WBD}=0$ and all three match.
- **Enthalpy deviation ($D$).** Small negative difference $D=h-h^*=(\omega-\omega^*)h_f^*$ between true enthalpy $h$ and saturated enthalpy $h^*$ at the same $T_{\text{wb}}$.
- **Psychrometric chart.** Property map at fixed barometric pressure ($101.325\text{ kPa}$ sea level). Any two independent properties fix the state; $\omega$ and $T_{\text{dp}}$ are dependent because both lie on the same horizontal line ($P_v=\text{const}$).

| Property | Chart geometry ($101.325\text{ kPa}$) | Reading path |
| :---- | :---- | :---- |
| $T_{\text{db}}$ | Vertical straight lines | Down to bottom axis |
| $\omega$ and $P_v$ | Horizontal straight lines | Right to vertical axis |
| $T_{\text{dp}}$ | Horizontal straight lines | Left to saturation curve |
| $\phi$ | Concave-up curves ($10\%$ to $100\%$) | Interpolate between curves |
| $T_{\text{wb}}$ | Sloping lines (down-right) | Up-left to saturation curve |
| $h$ | Sloping lines, nearly parallel to $T_{\text{wb}}$ | Up-left to diagonal scale (add $D$ if shown) |
| $v$ | Steep sloping lines (down-right) | Interpolate between adjacent lines |

![[psychro-04-psychrometric-chart-anatomy.webp|420]]
*Sea-level SI psychrometric chart ($101.325\text{ kPa}$) showing all seven property families and State P ($35,{}^\circ\text{C}$ DB, $40\%$ RH).*

## 2. Formulas

Units: $P,P_a,P_v,P_g$ in $\text{kPa}$; $T$ in $\text{K}$ for ideal-gas $P$-$v$-$T$ equations and in ${}^\circ\text{C}$ for enthalpy datum and empirical equations; $R_a=0.2870\text{ kJ/kg}\cdot\text{K}$; $c_{p,a}=1.005\text{ kJ/kg}\cdot\text{K}$.

**Dalton's law, specific volume, and masses:**

$$P=P_a+P_v \qquad v=\frac{V}{m_a}=\frac{R_a T}{P_a}=\frac{R_a T}{P-P_v} \quad (\text{m}^3/\text{kg d.a.})$$

$$\rho=\frac{1+\omega}{v} \qquad m_a=\frac{V}{v}=\frac{P_a V}{R_a T} \qquad m_v=\omega m_a$$

**Humidity ratio, relative humidity, and degree of saturation:**

$$\omega=0.622\frac{P_v}{P-P_v}=\frac{0.622,\phi P_g}{P-\phi P_g} \qquad P_v=\frac{\omega P}{0.622+\omega}$$

$$\phi=\frac{P_v}{P_g(T_{\text{db}})}=\frac{\omega P}{(0.622+\omega)P_g(T_{\text{db}})} \qquad \mu=\frac{\omega}{\omega_s}=\phi\left(\frac{1-P_g/P}{1-P_v/P}\right)$$

**Enthalpy and humid specific heat ($T$ in ${}^\circ\text{C}$, $0,{}^\circ\text{C}$ datum):**

$$h=c_{p,a}T+\omega h_g(T) \quad (\text{kJ/kg d.a.}) \qquad c_{p,m}=c_{p,a}+\omega c_{p,v}\approx 1.005+1.86,\omega$$

Variants (within $0.3\%$ at room $T$): Çengel linear $h=1.005T+\omega(2500.9+1.82T)$; ASHRAE $h=1.006T+\omega(2501+1.86T)$; Arora $h=1.005T+\omega(2500+1.88T)$; Philippine board shortcut $h=1.0T+\omega h_g(T)$ (differs by $0.005T$, about $0.15\text{ kJ/kg d.a.}$ at $30,{}^\circ\text{C}$).

![[psychro-02-humidity-enthalpy-scaling.webp|420]]
*Left: $\phi-\mu$ gap across $0$ to $100\%$ RH at $101.325\text{ kPa}$. Right: dry-air sensible vs. vapor share of moist-air enthalpy at $30,{}^\circ\text{C}$.*

**Dew point, adiabatic saturation, Lewis number, and empirical equations:**

$$T_{\text{dp}}=T_{\text{sat}}(P_v) \qquad \text{WBD}=T_{\text{db}}-T_{\text{wb}} \qquad \text{Le}=\frac{h_c}{k_w c_{p,m}}=\left(\frac{\alpha}{D_{AB}}\right)^{2/3}$$

$$\omega_1=\frac{c_{p,a}(T_2-T_1)+\omega_2 h_{fg2}}{h_{g1}-h_{f2}} \qquad \omega_2=\frac{0.622,P_{g2}}{P-P_{g2}} \quad (T_2=T^*\approx T_{\text{wb}})$$

- Carrier ($T$ in ${}^\circ\text{C}$, consistent pressure units): $P_v=P_{g,\text{wb}}-\dfrac{(P-P_{g,\text{wb}})(T_{\text{db}}-T_{\text{wb}})(1.8)}{2800-1.3(1.8T_{\text{db}}+32)}$
- Modified Apjohn ($T$ in ${}^\circ\text{C}$, consistent pressure units): $P_v=P_{g,\text{wb}}-\dfrac{1.8P(T_{\text{db}}-T_{\text{wb}})}{2700}$
- Enthalpy deviation: $D=h-h^*=(\omega-\omega^*)h_f^*$

**Altitude effect:** Lowering $P$ at fixed $(T_{\text{db}},\phi)$ keeps $P_v$ constant, lowers $P_a$, and raises $\omega$, $h$, and $v$. Use equations whenever $P$ departs from $101.325\text{ kPa}$ by more than $3\text{ kPa}$ (above $300\text{ m}$ elevation).

![[psychro-05-altitude-pressure-effect.webp|420]]
*Upward shift of the $\phi=100\%$ and $60\%$ curves when barometric pressure drops from $101.325\text{ kPa}$ to $84.6\text{ kPa}$ ($\approx 1500\text{ m}$).*

## 3. Worked answers

**1. Room state, masses, and density (Çengel Ex. 14-1)**[^1] Given: $V=75\text{ m}^3$, $T=25,{}^\circ\text{C}=298.15\text{ K}$, $P=100\text{ kPa}$, $\phi=0.75$, $P_g=3.1698\text{ kPa}$, $h_g=2546.5\text{ kJ/kg}$. $P_v=\phi P_g=(0.75)(3.1698\text{ kPa})=2.377\text{ kPa}$ $P_a=P-P_v=100-2.377=\boxed{97.62\text{ kPa}}$ $\omega=0.622\dfrac{2.3773}{97.6227}=\boxed{0.01515\text{ kg/kg d.a.}}$ $h=1.005(25)+(0.015147)(2546.5)=\boxed{63.70\text{ kJ/kg d.a.}}$ $v=\dfrac{(0.2870)(298.15)}{97.6227}=\boxed{0.8765\text{ m}^3/\text{kg d.a.}}$ $m_a=\dfrac{75}{0.87653}=\boxed{85.56\text{ kg}}$, $m_v=(0.015147)(85.565)=\boxed{1.30\text{ kg}}$ $\rho_{\text{moist}}=\dfrac{1.01515}{0.87653}=\boxed{1.158\text{ kg/m}^3}<\rho_{\text{dry}}=\dfrac{100}{(0.2870)(298.15)}=1.169\text{ kg/m}^3$

**2. Degree of saturation and enthalpy conventions** Given: $T=30,{}^\circ\text{C}=303.15\text{ K}$, $\phi=0.60$, $P=100\text{ kPa}$, $P_g=4.2469\text{ kPa}$, $h_g=2555.6\text{ kJ/kg}$. $P_v=(0.60)(4.2469)=2.548\text{ kPa}$, $P_a=100-2.5481=97.452\text{ kPa}$ $\omega=0.622\dfrac{2.5481}{97.4519}=\boxed{0.01626\text{ kg/kg d.a.}}$, $\omega_s=0.622\dfrac{4.2469}{95.7531}=0.02759\text{ kg/kg d.a.}$ $\mu=\dfrac{0.016264}{0.027587}=\boxed{58.95\%}$ $h_{\text{Çengel}}=1.005(30)+(0.016264)(2555.6)=\boxed{71.71\text{ kJ/kg d.a.}}$ (ASHRAE: $71.76$; board: $71.56$) $v=\dfrac{(0.2870)(303.15)}{97.4519}=\boxed{0.8928\text{ m}^3/\text{kg d.a.}}$, $c_{p,m}=1.005+1.86(0.016264)=\boxed{1.035\text{ kJ/kg d.a.}\cdot\text{K}}$

**3. Window condensation dew point (Çengel Ex. 14-2)** Given: $T=20,{}^\circ\text{C}$, $\phi=0.75$, $P_g(20,{}^\circ\text{C})=2.3392\text{ kPa}$, $P_g(15,{}^\circ\text{C})=1.7057\text{ kPa}$. $P_v=(0.75)(2.3392\text{ kPa})=1.7544\text{ kPa}$ $T_{\text{dp}}=15+\dfrac{1.7544-1.7057}{2.3392-1.7057}(5)=\boxed{15.4,{}^\circ\text{C}}$

**4. Sling psychrometer via adiabatic saturation and Carrier (Çengel Ex. 14-3)**[^2] Given: $P=101.325\text{ kPa}$, $T_1=25,{}^\circ\text{C}$, $T_2=15,{}^\circ\text{C}$; $P_{g2}=1.7057\text{ kPa}$, $h_{f2}=62.982\text{ kJ/kg}$, $h_{fg2}=2465.4\text{ kJ/kg}$; $P_{g1}=3.1698\text{ kPa}$, $h_{g1}=2546.5\text{ kJ/kg}$. $\omega_2=\dfrac{0.622(1.7057)}{101.325-1.7057}=0.01065\text{ kg/kg d.a.}$ $\omega_1=\dfrac{1.005(15-25)+(0.010650)(2465.4)}{2546.5-62.982}=\boxed{0.00653\text{ kg/kg d.a.}}$ $\phi_1=\dfrac{(0.006526)(101.325)}{(0.622+0.006526)(3.1698)}=\boxed{33.2\%}$ $h_1=1.005(25)+(0.006526)(2546.5)=\boxed{41.74\text{ kJ/kg d.a.}}$, $D=(0.006526-0.010650)(62.982)=-0.26\text{ kJ/kg d.a.}$ Carrier: $P_v=1.7057-\dfrac{(101.325-1.7057)(10)(1.8)}{2800-1.3[1.8(25)+32]}=\boxed{1.042\text{ kPa}}$, $\phi_{\text{Carrier}}=\dfrac{1.0415}{3.1698}=\boxed{32.9\%}$

**5. Specific volume from humidity ratio (PIPE Day 9, p. 45)** Given: $T=40,{}^\circ\text{C}=313.15\text{ K}$, $\omega=0.015\text{ kg/kg d.a.}$, $P=100\text{ kPa}$. $P_v=\dfrac{(0.015)(100)}{0.622+0.015}=2.355\text{ kPa}$, $P_a=100-2.3548=97.645\text{ kPa}$ $v=\dfrac{(0.2870)(313.15)}{97.6452}=\boxed{0.9204\text{ m}^3/\text{kg d.a.}}$

**6. Sea level vs. high altitude (Manila vs. Baguio)** Given: $T=25,{}^\circ\text{C}=298.15\text{ K}$, $\phi=0.60$, $P_g=3.1698\text{ kPa}$, $h_g=2546.5\text{ kJ/kg}$; $P_{\text{SL}}=101.325\text{ kPa}$, $P_{\text{alt}}=84.6\text{ kPa}$. $P_v=(0.60)(3.1698)=1.9019\text{ kPa}$ (same at both sites) Sea level ($P_a=99.423\text{ kPa}$): $\omega=\boxed{0.01190\text{ kg/kg d.a.}}$, $h=\boxed{55.42\text{ kJ/kg d.a.}}$, $v=\boxed{0.8607\text{ m}^3/\text{kg d.a.}}$ Altitude ($P_a=82.698\text{ kPa}$): $\omega=\boxed{0.01430\text{ kg/kg d.a.}}$ ($+20.2\%$), $h=\boxed{61.55\text{ kJ/kg d.a.}}$ ($+11.1\%$), $v=\boxed{1.0347\text{ m}^3/\text{kg d.a.}}$ ($+20.2\%$)

## 4. Traps

1. **Using total pressure $P$ in $v=R_a T/P_a$.** Subtract $P_v$ first; using $P$ underestimates $v$ by $2\%$ to $5\%$ in humid air.
2. **Taking moist-air density as $1/v$.** Chart $v$ is per kilogram of dry air ($V/m_a$); total density is $\rho=(1+\omega)/v$.
3. **Treating humid air as heavier than dry air.** Water vapor has lower molar mass than dry air, so $\rho_{\text{moist}}<\rho_{\text{dry}}$ at the same $(T,P)$.
4. **Adding $32$ when converting WBD to ${}^\circ\text{F}$.** WBD is a temperature difference, so $\text{WBD}_{{}^\circ\text{F}}=1.8,\text{WBD}_{{}^\circ\text{C}}$ (for $35,{}^\circ\text{C}-18,{}^\circ\text{C}=17,{}^\circ\text{C}$, $\text{WBD}=30.6,{}^\circ\text{F}$).
5. **Mixing Celsius and Kelvin.** Use Kelvin ($T+273.15$) in $v=R_a T/P_a$, and Celsius in $h=1.005T+\omega h_g$ and Carrier or Apjohn equations.
6. **Using a sea-level chart at non-standard $P$.** At $P=95$, $90$, or $85\text{ kPa}$, sea-level chart values of $\omega$ and $v$ are off by up to $20\%$; compute by equation.
7. **Reading $P_g$ at the wrong temperature.** Relative humidity uses $P_g(T_{\text{db}})$, while adiabatic saturation $\omega_2$ and Carrier's equation use $P_g(T_{\text{wb}})$.
8. **Mixing $\text{g/kg}$ and $\text{kg/kg}$ for $\omega$.** Divide chart readings in $\text{g H}_2\text{O}/\text{kg d.a.}$ by $1000$ before multiplying by $h_g$ in $\text{kJ/kg}$.
9. **Accepting $\mu>\phi$.** Degree of saturation is always $\mu\le\phi$; eliminate any choice with $\mu>\phi$.

[^1]: Çengel 8e Ex. 14-1 (p. 728) misprints "$T_{\text{sat}}=3.1698\text{ kPa}$" for $P_{\text{sat}}$ and rounds early to $P_v=2.38\text{ kPa}$, $\omega=0.0152$, and $T=298\text{ K}$, giving $h=63.8\text{ kJ/kg d.a.}$ and $m_a=85.61\text{ kg}$.

[^2]: Çengel 8e Ex. 14-3 (p. 733) rounds $h_1$ to $41.8\text{ kJ/kg d.a.}$
