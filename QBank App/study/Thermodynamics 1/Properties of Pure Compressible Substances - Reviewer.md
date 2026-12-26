---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Pure substances & steam properties"
drill: thermo1-properties-of-pure-compressible
board-subject: PIPE
tags:
  - thermodynamics-1
  - reviewer
---

# Properties of Pure Compressible Substances - Reviewer

> [!abstract] What this lesson asks for
> - Classify fluid states (compressed liquid, saturated liquid, wet mixture, saturated vapor, superheated vapor) and compute ${}^\circ\text{SH}$ or ${}^\circ\text{SB}$/${}^\circ\text{SC}$.
> - Read critical point, triple point, sublimation, isobars, and isotherms on $T$-$v$, $P$-$v$, $T$-$s$, and $P$-$T$ diagrams.
> - Compute wet-mixture properties ($v, u, h, s$), quality ($x$), moisture ($y$), and phase volumes ($V_f, V_g$) from saturation tables.
> - Look up superheated vapor states using single or double linear interpolation.
> - Approximate compressed liquid properties at $T_{\text{given}}$ and apply the enthalpy pressure correction.

Full treatment and all eleven worked examples: [[Properties of Pure Compressible Substances]].

## 1. Terms

- **Pure substance:** Matter with fixed, uniform chemical composition throughout, including across phases. Gaseous air and two-phase $\mathrm{H_2O}$ qualify; liquid-gas air and oil-water do not.
- **Working substance:** Fluid medium storing or transferring heat and work (steam in a Rankine plant, R-134a in a chiller).
- **Steam and vapor power cycle:** Steam is invisible pure $\mathrm{H_2O}$ vapor (white plumes are condensed droplets in air). A vapor power cycle alternately vaporizes and condenses a working vapor via external heat addition.
- **Phase:** Matter with uniform molecular structure bounded by clear surfaces (solid, liquid, gas, or distinct solid/liquid forms).
- **Five fluid states:** Compressed (subcooled) liquid ($T<T_{\text{sat}@P}$ or $P>P_{\text{sat}@T}$); saturated liquid ($x=0$, about to boil); wet mixture ($0<x<1$, liquid and vapor in equilibrium, where $P$ and $T$ are dependent); saturated vapor ($x=1$, about to condense); superheated vapor ($T>T_{\text{sat}@P}$ or $P<P_{\text{sat}@T}$).

| Comparison at given $P$ or $T$ | Phase |
| :---- | :---- |
| $P > P_{\text{sat}@T}$ or $T < T_{\text{sat}@P}$ | Compressed (subcooled) liquid |
| $T = T_{\text{sat}@P}$ or $P = P_{\text{sat}@T}$ | Saturated ($x=0$, $0<x<1$, or $x=1$) |
| $P < P_{\text{sat}@T}$ or $T > T_{\text{sat}@P}$ | Superheated vapor |

![[thermo-03-saturation-dome.png|420]]
*Pure-substance regions on a $T$-$v$ saturation dome: compressed liquid, saturated liquid ($f$), wet mixture, critical point, saturated vapor ($g$), and superheated vapor.*

- **Saturation temperature ($T_{\text{sat}}$) and pressure ($P_{\text{sat}}$):** Paired $T$ and $P$ of phase change; higher $P$ raises $T_{\text{sat}}$.
- **Sensible and latent heat:** Sensible heat changes temperature without phase change; latent heat changes phase at constant $T$ and $P$ (fusion $h_{if}$, vaporization $h_{fg}$).
- **Critical point and supercritical fluid:** State where saturated liquid and vapor merge ($v_{fg}=h_{fg}=s_{fg}=0$). Above $P_{\text{cr}}$, density shifts continuously without boiling.
- **Triple point, triple line, and sublimation:** Unique $(T_{\text{tp}},P_{\text{tp}})$ where solid, liquid, and vapor coexist in equilibrium (point on $P$-$T$; horizontal line on $P$-$v$ and $T$-$v$). Below $P_{\text{tp}}$, solids pass directly to vapor by **sublimation** (dry ice, $\mathrm{CO_2}$, has $P_{\text{tp}}=517\text{ kPa}>1\text{ atm}$).

![[1.3-02-water-p-t-phase-diagram.png|420]]
*$P$-$T$ diagram of water: triple point ($0.01^\circ\text{C}, 0.6117\text{ kPa}$), critical point ($373.95^\circ\text{C}, 22.064\text{ MPa}$), and leftward-sloping fusion line.*

- **Property diagrams:** Isobars slope upward on $T$-$v$ and run flat across the dome; isotherms slope downward on $P$-$v$; $T$-$s$ plots $T$ against entropy for cycle analysis.

![[1.3-05-tv-pv-property-diagrams.png|420]]
*(a) $T$-$v$ diagram with upward isobars and supercritical curve; (b) $P$-$v$ diagram with downward isotherms and triple line (Çengel & Boles, Figs. 3-16, 3-17, 3-19).*

- **Enthalpy ($h,H$):** Combination property $h=u+Pv$ uniting internal energy and flow work.
- **Quality ($x$) and moisture ($y$):** Vapor mass fraction ($x=m_g/m_t$) and liquid mass fraction ($y=m_f/m_t=1-x$), defined only for $0\le x\le 1$.
- **Reference state:** Arbitrary zero in tables (water in Çengel/IAPWS: $u_f=s_f=0$ at $0.01^\circ\text{C}$; R-134a: $h_f=s_f=0$ at $-40^\circ\text{C}$). Differences ($\Delta u,\Delta h,\Delta s$) cancel the reference within one table set.

>
> [!tip] Quick fact
> 

> - **Water critical point (Çengel 8e):** $T_{\text{cr}}=373.95^\circ\text{C}$ ($647.10\text{ K}$), $P_{\text{cr}}=22.064\text{ MPa}$, $v_{\text{cr}}=0.003106\text{ m}^3\text{/kg}$, $h_{fg}=0$. (Keenan-Keyes: $374.14^\circ\text{C}$, $22.09\text{ MPa}$.)
> - **Water triple point:** $T_{\text{tp}}=0.01^\circ\text{C}$ ($273.16\text{ K}$), $P_{\text{tp}}=0.6117\text{ kPa}$.
> - **Water at $1\text{ atm}$ ($101.325\text{ kPa}$):** $T_{\text{sat}}=99.97^\circ\text{C}$, $h_f=419.06$, $h_{fg}=2256.5$, $h_g=2675.6$, $h_{if}=333.7\text{ kJ/kg}$. Boiling point drops about $3^\circ\text{C}$ per $1000\text{ m}$ altitude.

## 2. Formulas

**Enthalpy and constant-pressure heat transfer** $$h = u + Pv \qquad H = U + PV \qquad q = \Delta h = h_2 - h_1$$

- $h,u,q$ in $\text{kJ/kg}$ ($\text{Btu/lbm}$); $P$ in $\text{kPa}$; $v$ in $\text{m}^3\text{/kg}$.
- Conversions: $1\text{ kPa}\cdot\text{m}^3=1\text{ kJ}$, $1\text{ bar}\cdot\text{m}^3=100\text{ kJ}$, $1\text{ MPa}\cdot\text{m}^3=1000\text{ kJ}$, $1\text{ psia}\cdot\text{ft}^3=0.18505\text{ Btu}$.

**Degrees of superheat and subcooling** $${}^\circ\text{SH} = T_{\text{actual}} - T_{\text{sat}@P} \qquad {}^\circ\text{SC} = {}^\circ\text{SB} = T_{\text{sat}@P} - T_{\text{actual}}$$

![[1.3-01-water-heating-curve-101kPa.png|420]]
*Water heating curve at $101.325\text{ kPa}$ from $60^\circ\text{C}$ liquid to $200^\circ\text{C}$ steam showing sensible zones, $h_{fg}$, ${}^\circ\text{SB}$, and ${}^\circ\text{SH}$.*

**Wet mixtures, quality, and phase volumes** $$x = \frac{m_g}{m_t} \qquad y = \frac{m_f}{m_t} = 1 - x \qquad y_{fg} = y_g - y_f$$ $$y_{\text{mix}} = y_f + x,y_{fg} \qquad x = \frac{y_{\text{mix}} - y_f}{y_{fg}}$$

- $y_{\text{mix}}\in{v,u,h,s}$; valid only for $y_f\le y_{\text{mix}}\le y_g$. Phase volumes: $V_f=(1-x)m_t v_f$, $V_g=x m_t v_g$, $V=V_f+V_g$.

![[1.3-06-quality-lever-rule.png|420]]
*Quality lever rule $x=(y-y_f)/y_{fg}$ on the saturation dome and property regimes (Çengel & Boles, Figs. 3-33, 3-34).*

**Linear interpolation (Table A-6)** $$f = \frac{\phi - \phi_1}{\phi_2 - \phi_1} \qquad \psi = \psi_1 + f(\psi_2 - \psi_1)$$

- $\phi$ known, $\psi$ unknown, $0\le f\le 1$. Double interpolation: interpolate in $T$ at $P_1$ and $P_2$ first, then in $P$.

**Compressed liquid approximation (below $5\text{ MPa}$ or without Table A-7)** $$v \approx v_{f@T} \qquad u \approx u_{f@T} \qquad h \approx h_{f@T} + v_{f@T}(P - P_{\text{sat}@T})$$

- Evaluate at $T_{\text{given}}$ (Table A-4); with $v_f$ in $\text{m}^3\text{/kg}$ and $P$ in $\text{kPa}$, the pressure term yields $\text{kJ/kg}$.

## 3. Worked answers

**1. Superheat and subcooling** *(Agulan L1.0, slides 21-24; Çengel Table A-5)* Given: (a) steam at $300^\circ\text{C}, 5\text{ MPa}$ ($T_{\text{sat}}=263.94^\circ\text{C}$); (b) water at $90^\circ\text{C}, 101.325\text{ kPa}$ ($T_{\text{sat}}=99.97^\circ\text{C}$). ${}^\circ\text{SH}=300^\circ\text{C}-263.94^\circ\text{C}=\boxed{36.06^\circ\text{C}}$ *(Keenan-Keyes: $36.01^\circ\text{C}$)* ${}^\circ\text{SB}=99.97^\circ\text{C}-90^\circ\text{C}=\boxed{9.97^\circ\text{C}}$ *(Keenan-Keyes: $10^\circ\text{C}$)*

**2. Constant-pressure heating ($60^\circ\text{C}$ liquid to $200^\circ\text{C}$ steam at $101.325\text{ kPa}$)** *(Agulan L1.0, slides 21-26)* Given: $h_1\approx h_{f@60^\circ\text{C}}=251.18\text{ kJ/kg}$; Table A-5: $h_f=419.06$, $h_{fg}=2256.5$, $h_g=2675.6\text{ kJ/kg}$; Table A-6 ($200^\circ\text{C}$): $h=2875.5$ ($0.10\text{ MPa}$), $2870.7\text{ kJ/kg}$ ($0.20\text{ MPa}$). $f=\dfrac{0.101325-0.10}{0.20-0.10}=0.01325$ $h_4=2875.5+(0.01325)(2870.7-2875.5)=2875.44\text{ kJ/kg}$ $q_{12}=419.06-251.18=\boxed{167.88\text{ kJ/kg}}$ $q_{23}=h_{fg}=\boxed{2256.5\text{ kJ/kg}}$ $q_{34}=2875.44-2675.6=\boxed{199.84\text{ kJ/kg}}$ $q_{14}=2875.44-251.18=\boxed{2624.26\text{ kJ/kg}}$ *(latent share: $86.0\%$)*

**3. Saturated R-134a mixture in an $80\text{ L}$ vessel** *(Çengel & Boles, Ex. 3-5)* Given: $V=0.080\text{ m}^3$, $m_t=4\text{ kg}$, $P=160\text{ kPa}$; Table A-12: $T_{\text{sat}}=-15.60^\circ\text{C}$, $v_f=0.0007435$, $v_g=0.12355\text{ m}^3\text{/kg}$, $h_f=31.18$, $h_{fg}=209.96\text{ kJ/kg}$. $v=\dfrac{0.080\text{ m}^3}{4\text{ kg}}=0.0200\text{ m}^3\text{/kg}$ *(wet mixture since $v_f<v<v_g$, $T=\boxed{-15.60^\circ\text{C}}$)* $x=\dfrac{0.0200-0.0007435}{0.12355-0.0007435}=\boxed{0.157}$ *(unrounded $0.1568$)* $h=31.18+(0.1568)(209.96)=\boxed{64.10\text{ kJ/kg}}$ $m_g=(0.157)(4\text{ kg})=0.628\text{ kg}$ $V_g=(0.628\text{ kg})(0.12355\text{ m}^3\text{/kg})=\boxed{0.0776\text{ m}^3}$ ($77.6\text{ L}$)

**4. Superheated steam temperature by interpolation** *(Çengel & Boles, Ex. 3-7)* Given: $P=0.5\text{ MPa}$ ($h_g=2748.1\text{ kJ/kg}$), $h=2890\text{ kJ/kg}>h_g$; Table A-6 ($0.50\text{ MPa}$): $h=2855.8$ ($200^\circ\text{C}$), $2961.0\text{ kJ/kg}$ ($250^\circ\text{C}$). $f=\dfrac{2890.0-2855.8}{2961.0-2855.8}=\dfrac{34.2}{105.2}=0.3251$ $T=200^\circ\text{C}+(0.3251)(250-200)^\circ\text{C}=\boxed{216.3^\circ\text{C}}$

**5. Compressed liquid internal energy and error** *(Çengel & Boles, Ex. 3-8)* Given: Water at $T=80^\circ\text{C}$, $P=5\text{ MPa}>P_{\text{sat}@80^\circ\text{C}}=47.416\text{ kPa}$. Table A-7 ($5\text{ MPa},80^\circ\text{C}$): $u_{\text{exact}}=\boxed{333.82\text{ kJ/kg}}$ Table A-4 ($u_{f@80^\circ\text{C}}$): $u_{\text{approx}}=\boxed{334.97\text{ kJ/kg}}$ $\%\text{ error}=\dfrac{334.97-333.82}{333.82}\times 100\%=\boxed{0.34\%}$

## 4. Traps

- **Gauge vs. absolute pressure:** Convert to absolute pressure before table lookup (add $101.325\text{ kPa}$ or $14.7\text{ psia}$ to gauge; subtract vacuum from $P_{\text{atm}}$).
- **Reading compressed liquid at $P_{\text{given}}$:** Properties depend strongly on temperature and weakly on pressure; use $h_{f@T}$, never $h_{f@P}$.
- **Applying $y=y_f+x y_{fg}$ outside the dome:** Check $y_f\le y\le y_g$ first; $x>1$ means superheated vapor (Table A-6) and $x<0$ means compressed liquid.
- **Swapping quality $x$ and moisture $y$:** "$12\%$ moisture" or "$12\%$ wet steam" means $y=0.12$ and $x=0.88$. Convert percent quality to decimal before multiplying.
- **Fixing a saturated state with $(P,T)$ alone:** $P$ and $T$ are dependent inside the dome; use a second independent property ($x,v,u,h,s$) or phase cue.
- **Using $Q=m c_p \Delta T$ for high-pressure steam:** Specific heat varies sharply near saturation and high pressures; use $\Delta h$ from steam tables.
- **Mixing Keenan-Keyes and Çengel/IAPWS tables:** Keenan-Keyes lists $T_{\text{sat}@1\text{ atm}}=100^\circ\text{C}$, $h_{fg}@100^\circ\text{C}=2257.0\text{ kJ/kg}$, $P_{\text{cr}}=22.09\text{ MPa}$; Çengel 8e lists $99.97^\circ\text{C}$, $2256.4\text{ kJ/kg}$, $22.064\text{ MPa}$. Stay on one edition.[^1]
- **Equating "three phases present" with the triple point:** Ice in boiling water is out of equilibrium; the triple point requires equilibrium coexistence ($0.01^\circ\text{C}, 0.6117\text{ kPa}$).[^2]
- **Assuming every substance contracts on freezing:** Water expands on freezing ($\rho_{\text{ice}}<\rho_{\text{water}}$), so its $P$-$T$ fusion line leans left.
- **Calling visible mist "steam":** Steam is invisible $\mathrm{H_2O}$ vapor; white plumes are suspended liquid droplets in air.
- **Missing $Pv$ unit conversions:** $\text{m}^3\text{/kg}\times\text{MPa}=\text{MJ/kg}$ ($1000\times$ too large for $\text{kJ/kg}$); convert $P$ to $\text{kPa}$ first.
- **Overextending compressed-liquid $h$ correction:** $h_{f@T}+v_{f@T}(P-P_{\text{sat}@T})$ can overcorrect at very high $T$ and $P$; use Table A-7 above $5\text{ MPa}$ when available.

[^1]: Agulan L1.0 slides 21-24 and Capote & Mandawe Ch. 1A use 1969 Keenan-Keyes values ($T_{\text{sat}}=100^\circ\text{C}$ at $101.325\text{ kPa}$, $263.99^\circ\text{C}$ at $5\text{ MPa}$); Çengel 8e uses IAPWS-95/97 ($99.97^\circ\text{C}$, $263.94^\circ\text{C}$).

[^2]: Agulan L1.0 slide 26 defines the triple point without stating equilibrium; equilibrium coexistence fixes $T_{\text{tp}}$ and $P_{\text{tp}}$.
