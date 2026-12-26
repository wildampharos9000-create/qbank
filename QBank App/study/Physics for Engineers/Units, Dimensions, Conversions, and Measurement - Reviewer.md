---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Units, dimensions & conversions"
drill: phys-units-dimensions-conversions-and
board-subject: MESL
tags:
  - physics-for-engineers
  - reviewer
  - mesl
  - units-and-dimensions
---

# Units, Dimensions, Conversions, and Measurement - Reviewer

> [!abstract] What this lesson asks for
> - Identify the seven SI base units, classic Kr-86/Cs-133 definitions, SI prefixes raised to powers, and scalar vs. vector quantities.
> - Convert linear, surveying, maritime, angle, area, volume, and Philippine traditional units (ganta, cavan, vara).
> - Check dimensional homogeneity in $[M,L,T,\Theta]$, apply Buckingham Pi ($p = n - k$), and convert empirical equations across unit systems.
> - Apply significant-figure rules, guard digits, and order-of-magnitude checks.
> - Separate mass from weight, apply $g_c$ in English Engineering units, and compare spring scales with beam balances.
> - Convert density, specific weight, $\text{SG}$, ${}^\circ\text{API}$, absolute/gauge/vacuum pressure, hydrostatic head, power ($\text{hp}$, $\text{MHP}$, $\text{BHP}$, $\text{TR}$), and temperature points vs. intervals.

Full treatment, derivations, and every worked step: [[Units, Dimensions, Conversions, and Measurement]].

## 1. Terms

- **Scalar vs. vector:** A scalar needs magnitude only (mass, distance, speed, energy, temperature); a vector needs magnitude and direction (displacement, velocity, acceleration, force, weight, torque).
- **SI base units (seven):** Length ($\text{m}$, $L$), mass ($\text{kg}$, $M$), time ($\text{s}$, $T$), temperature ($\text{K}$, $\Theta$), current ($\text{A}$, $I$), substance ($\text{mol}$, $N$), luminous intensity ($\text{cd}$, $J$). Classic board standards: $1,\text{m} = 1{,}650{,}763.73$ Kr-86 wavelengths; $1,\text{s} = 9{,}192{,}631{,}770$ Cs-133 periods.
- **Coherent vs. non-coherent systems:** Coherent (absolute) systems satisfy $F = ma$ with $k = 1$ (SI: $\text{kg, m, s, N}$; CGS: $\text{g, cm, s, dyne}$; British FPS: $\text{slug, ft, s, lbf}$; English Absolute: $\text{lbm, ft, s, poundal}$). Non-coherent systems define mass and force independently and require $F = ma/g_c$ (English Engineering: $\text{lbm, lbf}$; Metric Gravitational: $\text{kg, kgf}$).

![[phys1-1-01-unit-systems-comparison.png|420]]
*Coherent and non-coherent mechanical unit systems alongside the SI prefix ladder. ES Constants pp. 5, 7-8; Lesson 14 slides 39-40, 76, 80.*

- **Dimensional homogeneity & Buckingham Pi:** Every additive term in a valid equation shares identical primary dimensions; arguments of $\sin, \cos, \ln$, and $\exp$ are dimensionless ($M^0L^0T^0$). A relation among $n$ variables spanning $k$ primary dimensions reduces to $p = n - k$ dimensionless $\Pi$ groups.

![[phys1-1-02-dimensional-tree.png|420]]
*Mechanical, fluid, and thermal engineering dimensions derived from $[M,L,T,\Theta]$. ES Constants pp. 23-24, 29, 32.*

- **Accuracy vs. precision & significant figures (SF):** Accuracy is closeness to the true value (systematic bias); precision is repeatability (random error). Nonzero digits, trapped zeros, and trailing zeros after a decimal point are significant; leading zeros are placeholders; integer trailing zeros require scientific notation; exact definitions have infinite SF.

![[phys1-1-03-sig-figs-and-rounding.png|420]]
*Significant-figure digit rules and the distinction between accuracy and precision.*

- **Mass vs. weight; spring scale vs. beam balance:** Mass ($m$) is an invariant scalar measuring matter and inertia; weight ($W$) is local gravitational force scaling with $g$. A spring scale measures weight ($kx = mg/g_c$) and drops to about $1/6$ on the Moon; a two-pan beam balance equates $m_1g = m_2g$ and reads mass identically wherever $g > 0$.

![[phys1-1-04-mass-weight-earth-moon.png|420]]
*Spring scale weight vs. two-pan beam balance mass on Earth and the Moon. Lesson 14 slides 70-74.*

- **Fluid & pressure definitions:** Density $\rho = m/V$, specific volume $v = 1/\rho$, specific weight $\gamma = W/V$, specific gravity $\text{SG} = \rho/\rho_w = \gamma/\gamma_w$. Absolute pressure ($P_{\text{abs}}$) is measured above perfect vacuum ($0$); gauge pressure ($P_{\text{gauge}}$) is above $P_{\text{atm}}$; vacuum pressure ($P_{\text{vac}}$) is below $P_{\text{atm}}$.

![[phys1-1-05-pressure-and-temp-scales.png|420]]
*Pressure datums relative to $P_{\text{atm}}$ and alignment of the four temperature scales showing the $-40^\circ$ crossover. Capote and Mandawe pp. 404-406.*

## 2. Formulas

**Newton's second law, $g_c$, and gravitation** $$F = ma, \quad W = mg \quad (\text{SI/FPS}); \qquad F = \frac{ma}{g_c}, \quad W = \frac{mg}{g_c}, \quad g_c = 32.174,\frac{\text{lbm}\cdot\text{ft}}{\text{lbf}\cdot\text{s}^2}$$ $$\text{KE} = \frac{mV^2}{2g_c}, \qquad \text{PE} = \frac{mgz}{g_c}, \qquad F = \frac{Gm_1m_2}{r^2}$$ Standard gravity: $g = 9.81,\text{m/s}^2$ ($9.80665$ exact) $= 32.174,\text{ft/s}^2$; $G = 6.674\times10^{-11},\text{N}\cdot\text{m}^2/\text{kg}^2$;[^1] $1,\text{slug} = 32.174,\text{lbm} = 14.594,\text{kg}$; $1,\text{hyl} = 9.80665,\text{kg} = 0.6720,\text{slug}$.[^2]

**Density, hydrometer scales, pressure, wire area, and power** $$\rho = \frac{m}{V}, \quad v = \frac{1}{\rho}, \quad \gamma = \rho g\ \left(\text{or }\frac{\rho g}{g_c}\right), \quad \text{SG} = \frac{\rho}{\rho_w} = \frac{\gamma}{\gamma_w}$$ $${}^\circ\text{API} = \frac{141.5}{\text{SG}} - 131.5, \quad {}^\circ\text{B'e}_{\text{heavy}} = 145 - \frac{145}{\text{SG}}, \quad {}^\circ\text{B'e}_{\text{light}} = \frac{140}{\text{SG}} - 130$$ $$P_{\text{abs}} = P_{\text{atm}} + P_{\text{gauge}} = P_{\text{atm}} - P_{\text{vac}}, \qquad P = \gamma h = \rho gh$$ $$A_{\text{CM}} = (d_{\text{mil}})^2, \qquad P_{\text{kW}} = \frac{T_{\text{N}\cdot\text{mm}},N_{\text{rpm}}}{9.549\times10^6}, \qquad P_{\text{hp}} = \frac{T_{\text{in}\cdot\text{lbf}},N_{\text{rpm}}}{63{,}025}, \qquad \text{EER} = 3.412,\text{COP}$$ Water: $\rho_w = 1{,}000,\text{kg/m}^3 = 62.4,\text{lbm/ft}^3$, $\gamma_w = 9.81,\text{kN/m}^3 = 62.4,\text{lbf/ft}^3$, $1,\text{lbf/ft}^3 = 157.09,\text{N/m}^3$. Common SGs: seawater $1.03$, oil $\approx 0.80$, mercury $13.6$; air $\rho \approx 1.2,\text{kg/m}^3$.[^3]

**Temperature points vs. intervals** $$t_{\text{F}} = \frac{9}{5}t_{\text{C}} + 32, \quad t_{\text{C}} = \frac{5}{9}(t_{\text{F}} - 32), \quad T_{\text{K}} = t_{\text{C}} + 273.15, \quad T_{\text{R}} = t_{\text{F}} + 459.67$$ $$\Delta T_{\text{K}} = \Delta t_{\text{C}} = \frac{5}{9}\Delta t_{\text{F}} = \frac{5}{9}\Delta T_{\text{R}} \quad (\text{no additive offset})$$

**Essential conversion factors**

| Group | Key Equivalences |
| :---- | :---- |
| Length & area | $1,\text{in}=25.4,\text{mm}$; $1,\text{ft}=0.3048,\text{m}$; $1,\text{mi}=5{,}280,\text{ft}=1.60934,\text{km}$; $1,\text{mil}=0.001,\text{in}$; $1,\text{\AA}=10^{-10},\text{m}$; $1,\text{furlong}=220,\text{yd}$; $1,\text{fathom}=6,\text{ft}$; $1,\text{nmi}=1{,}852,\text{m}$ (intl.) or $6{,}080,\text{ft}$ (board); $1,\text{ha}=10{,}000,\text{m}^2=2.471,\text{acres}$; $1,\text{acre}=43{,}560,\text{ft}^2$[^4] |
| Volume & PH | $1,\text{m}^3=1{,}000,\text{L}=35.315,\text{ft}^3=264.17,\text{US gal}$; $1,\text{US gal}=231,\text{in}^3=3.7854,\text{L}$; $1,\text{UK gal}=4.546,\text{L}$; $1,\text{bbl}=42,\text{US gal}$; $1,\text{ganta}=3,\text{L}$; $1,\text{cavan}=25,\text{gantas}=75,\text{L}$ |
| Angle | $1,\text{rev}=360^\circ=2\pi,\text{rad}=400,\text{grads}=6{,}400,\text{mils}$ |
| Force & mass | $1,\text{lbm}=0.453592,\text{kg}=7{,}000,\text{grains}$; $1,\text{lbf}=4.4482,\text{N}=32.174,\text{poundals}$;[^5] $1,\text{N}=10^5,\text{dynes}$; $1,\text{kgf}=9.80665,\text{N}$; short/long/metric ton $=2{,}000/2{,}240,\text{lbm}/1{,}000,\text{kg}$ |
| Pressure | $1,\text{atm}=101.325,\text{kPa}=1.01325,\text{bar}=14.696,\text{psi}=760,\text{mm Hg}=29.92,\text{in Hg}=10.33,\text{m H}_2\text{O}=33.9,\text{ft H}_2\text{O}$; $1,\text{MPa}=1,\text{N/mm}^2$; $1,\text{Pa}=1,\text{N/m}^2$[^6] |
| Energy & power | $1,\text{Btu}=1.055,\text{kJ}=778.17,\text{ft}\cdot\text{lbf}=252,\text{cal}$; $1,\text{cal}=4.187,\text{J}$; $1,\text{kWh}=3{,}600,\text{kJ}$; $1,\text{hp}=550,\text{ft}\cdot\text{lbf/s}=0.7457,\text{kW}=2{,}545,\text{Btu/h}$; $1,\text{MHP}=75,\text{kgf}\cdot\text{m/s}=0.7355,\text{kW}$; $1,\text{BHP}=33{,}475,\text{Btu/h}=9.81,\text{kW}$; $1,\text{TR}=12{,}000,\text{Btu/h}=3.517,\text{kW}$[^7] |

> [!tip] Quick fact Kinematic viscosity ($\nu$), thermal diffusivity ($\alpha$), and mass diffusivity ($D_{AB}$) share dimensions $[L^2T^{-1}]$ ($\text{m}^2/\text{s}$). Addition/subtraction keeps fewest decimal places; multiplication/division keeps fewest SF.

## 3. Worked answers

**1. Maritime, surveying, and Philippine units.** Ship at $21,\text{knots}$ for $21,\text{h}$; $5,\text{furlongs}$; $2.5,\text{cavans}$. $$d=(21,\text{nmi/h})(21,\text{h})=\boxed{441,\text{nmi}}=(441,\text{nmi})(1.852,\text{km/nmi})=\boxed{816.73,\text{km}}$$ $$d_{\text{mi,board}}=(441,\text{nmi})(6{,}080/5{,}280)=\boxed{507.82,\text{statute mi}}\quad(\text{intl.: }507.49,\text{mi})$$ $$L=(5,\text{furlongs})(220,\text{yd/furlong})=\boxed{1{,}100,\text{yd}}=(1{,}100)(0.9144)=\boxed{1{,}005.84,\text{m}}$$ $$V=(2.5,\text{cavans})(25,\text{gantas/cavan})(3,\text{L/ganta})=\boxed{187.5,\text{L}}=\boxed{0.1875,\text{m}^3}$$

**2. Circular mils and prefixes.** Wire $d=2.59,\text{mm}$; laser $\lambda=632.8,\text{nm}$. $$d_{\text{in}}=\frac{2.59,\text{mm}}{25.4,\text{mm/in}}=0.101969,\text{in}, \quad d_{\text{mil}}=\frac{0.101969}{0.001}=\boxed{101.97,\text{mil}}$$ $$A_{\text{CM}}=(101.9685,\text{mil})^2=\boxed{10{,}398,\text{CM}}, \quad A_{\text{in}^2}=\frac{\pi}{4}(0.101969,\text{in})^2=\boxed{8.166\times10^{-3},\text{in}^2}$$ $$\lambda=(632.8,\text{nm})(10^{-3},\mu\text{m/nm})=\boxed{0.6328,\mu\text{m}}=(632.8,\text{nm})(10,\text{\AA/nm})=\boxed{6{,}328,\text{\AA}}$$

**3. Dimensional homogeneity & dimensionless groups.** $x=At^2+B\sin(\omega t)$ ($\text{m, s}$); pipe $\rho=998,\text{kg/m}^3$, $V=2.5,\text{m/s}$, $D=0.05,\text{m}$, $\mu=0.001,\text{Pa}\cdot\text{s}$, $f=0.02$, $L=10,\text{m}$, $g=9.80665,\text{m/s}^2$. $$[A]=\boxed{LT^{-2},(\text{m/s}^2)}, \quad [\omega]=\boxed{T^{-1},(\text{rad/s})}, \quad [B]=\boxed{L,(\text{m})}$$ $$Re=\frac{(998,\text{kg/m}^3)(2.5,\text{m/s})(0.05,\text{m})}{0.001,\text{kg/(m}\cdot\text{s)}}=\boxed{124{,}750}\quad([M^0L^0T^0])$$ $$h_f=(0.02)\left(\frac{10,\text{m}}{0.05,\text{m}}\right)\frac{(2.5,\text{m/s})^2}{2(9.80665,\text{m/s}^2)}=\boxed{1.275,\text{m}}\quad([L])$$

**4. Empirical equation conversion.** Convert $h=0.29(\Delta T/L)^{0.25}$ ($\text{Btu/(h}\cdot\text{ft}^2\cdot{}^\circ\text{F)}$, ${}^\circ\text{F}$, $\text{ft}$) to SI ($\text{W/(m}^2\cdot\text{K)}$, $\text{K}$, $\text{m}$). $$1,\frac{\text{Btu}}{\text{h}\cdot\text{ft}^2\cdot{}^\circ\text{F}}=\frac{1{,}055.056,\text{J}}{(3{,}600,\text{s})(0.3048,\text{m})^2(1/1.8,\text{K})}=5.67826,\frac{\text{W}}{\text{m}^2\cdot\text{K}}$$ $$\frac{h'}{5.67826}=0.29\left(\frac{1.8,\Delta T'}{L'/0.3048}\right)^{0.25}=0.29(0.54864)^{0.25}\left(\frac{\Delta T'}{L'}\right)^{0.25}$$ $$h'=(5.67826)(0.29)(0.86064)\left(\frac{\Delta T'}{L'}\right)^{0.25}=\boxed{1.42\left(\frac{\Delta T'}{L'}\right)^{0.25},\frac{\text{W}}{\text{m}^2\cdot\text{K}}}$$

**5. Significant figures.** Steel bar $d=5.24,\text{cm}$ ($3,\text{SF}$), $L=1.250,\text{m}$ ($4,\text{SF}$), $\rho=7{,}850,\text{kg/m}^3$ ($3,\text{SF}$); $(12.48+3.2)\times0.0451/2.1$. $$V=\frac{\pi}{4}(0.0524,\text{m})^2(1.250,\text{m})=2.69564\times10^{-3},\text{m}^3\to\boxed{2.70\times10^{-3},\text{m}^3}$$ $$m=(7{,}850,\text{kg/m}^3)(2.69564\times10^{-3},\text{m}^3)=21.161,\text{kg}\to\boxed{21.2,\text{kg}}$$ $$\frac{(12.48+3.2)(0.0451)}{2.1}=\frac{(15.68)(0.0451)}{2.1}=0.33675\to\boxed{0.34}\quad(2,\text{SF})$$

**6. Mass, lunar weight, and incline force.** (a) $m=30,\text{lbm}$, $g_{\text{Moon}}=5.47,\text{ft/s}^2$. (b) $50,\text{kg}$ block pushed up $30^\circ$ incline, $a=5,\text{m/s}^2$, $\mu_k=0.015$, $g=9.81,\text{m/s}^2$. $$m_{\text{slug}}=\frac{30,\text{lbm}}{32.174,\text{lbm/slug}}=\boxed{0.932,\text{slug}}$$ $$W_{\text{Moon}}=\frac{(30,\text{lbm})(5.47,\text{ft/s}^2)}{32.174,\text{lbm}\cdot\text{ft/(lbf}\cdot\text{s}^2)}=\boxed{5.10,\text{lbf}}=(5.1004)(4.44822)=\boxed{22.69,\text{N}}$$ $$F=(50)(5)+(50)(9.81)\sin30^\circ+(0.015)(50)(9.81)\cos30^\circ=250.00+245.25+6.37=\boxed{501.6,\text{N}}=\boxed{112.8,\text{lbf}}$$

**7. Kinetic energy with $g_c$ & specific weight.** (a) $m=1{,}200,\text{lbm}$, $V=85,\text{ft/s}$. (b) $\rho_{\text{gas}}=0.003,\text{slug/ft}^3$; convert $60,\text{lbf/ft}^3$ to $\text{kN/m}^3$. $$\text{KE}=\frac{(1{,}200,\text{lbm})(85,\text{ft/s})^2}{2(32.174,\text{lbm}\cdot\text{ft/(lbf}\cdot\text{s}^2))}=\boxed{134{,}736,\text{ft}\cdot\text{lbf}}=\frac{134{,}736.1}{778.17}=\boxed{173.14,\text{Btu}}$$ $$\gamma_{\text{gas}}=(0.003,\text{slug/ft}^3)(32.174,\text{ft/s}^2)=\boxed{0.0965,\text{lbf/ft}^3}=(0.09652)(157.087)=\boxed{15.16,\text{N/m}^3}$$ $$\gamma=(60,\text{lbf/ft}^3)(0.157087,\text{kN/m}^3\text{ per lbf/ft}^3)=\boxed{9.425,\text{kN/m}^3}$$

**8. API gravity & condenser vacuum head.** (a) Oil $\text{SG}=0.85$ at $60{}^\circ\text{F}$. (b) $P_{\text{vac}}=640,\text{mm Hg}$, $P_{\text{atm}}=750,\text{mm Hg}$. $$\rho_{\text{oil}}=0.85(1{,}000)=\boxed{850,\text{kg/m}^3}, \quad \gamma_{\text{oil}}=0.85(9.81)=\boxed{8.339,\text{kN/m}^3}, \quad {}^\circ\text{API}=\frac{141.5}{0.85}-131.5=\boxed{34.97,{}^\circ\text{API}}$$ $$P_{\text{abs}}=750-640=110,\text{mm Hg}=110\left(\frac{101.325,\text{kPa}}{760,\text{mm Hg}}\right)=\boxed{14.67,\text{kPa}}=\boxed{2.127,\text{psia}}$$ $$h_{\text{H}_2\text{O}}=\frac{14.665,\text{kN/m}^2}{9.81,\text{kN/m}^3}=\boxed{1.495,\text{m H}_2\text{O}}$$

**9. Chiller TR, power, & temperature intervals.** $\dot{Q}_L=15,\text{TR}$, $\dot{W}_{\text{in}}=11.5,\text{kW}$, water $85{}^\circ\text{F}$ to $95{}^\circ\text{F}$. $$\dot{Q}_L=(15,\text{TR})(3.51685,\text{kW/TR})=\boxed{52.75,\text{kW}}=\boxed{180{,}000,\text{Btu/h}}$$ $$\text{COP}=\frac{52.753,\text{kW}}{11.5,\text{kW}}=\boxed{4.59}, \quad \text{EER}=\frac{180{,}000,\text{Btu/h}}{11{,}500,\text{W}}=\boxed{15.65,\text{Btu/(W}\cdot\text{h)}}$$ $$P_{\text{hp}}=\frac{11.5}{0.7457}=\boxed{15.42,\text{hp}}, \quad P_{\text{MHP}}=\frac{11.5}{0.7355}=\boxed{15.64,\text{MHP}}$$ $$t_1=\frac{5}{9}(85-32)=\boxed{29.44{}^\circ\text{C}}, \quad T_1=29.44+273.15=\boxed{302.59,\text{K}}, \quad \Delta T=\frac{5}{9}(95-85)=\boxed{5.56{}^\circ\text{C}}=\boxed{5.56,\text{K}}$$

## 4. Traps

1. **Setting $1,\text{lbm}=1,\text{lbf}$ everywhere:** Mass and weight match numerically only at $g=32.174,\text{ft/s}^2$.[^8] Keep $g_c=32.174$ in $\text{KE}=mV^2/(2g_c)$ and whenever $g\neq32.174,\text{ft/s}^2$.
2. **Changing $g_c$ on the Moon:** $g_c=32.174,\text{lbm}\cdot\text{ft/(lbf}\cdot\text{s}^2)$ is a fixed conversion constant; only local $g$ changes (to $5.47,\text{ft/s}^2$).
3. **Forgetting to raise SI prefixes to powers:** $1,\text{cm}^2=10^{-4},\text{m}^2$, $1,\text{cm}^3=10^{-6},\text{m}^3$, and $1,\text{mm}^2=10^{-6},\text{m}^2$ (so $1,\text{MPa}=1,\text{N/mm}^2$ while $1,\text{Pa}=1,\text{N/m}^2$).
4. **Adding $32$ or $273$ to $\Delta T$:** Point readings take offsets; intervals take only the $5/9$ or $9/5$ scale ratio.
5. **Adding vacuum pressure to $P_{\text{atm}}$:** A $640,\text{mm Hg}$ vacuum at $750,\text{mm Hg}$ barometer gives $P_{\text{abs}}=750-640=110,\text{mm Hg}$, never $750+640$.
6. **Swapping $\text{hp}$, $\text{MHP}$, and $\text{BHP}$:** $1,\text{hp}=0.7457,\text{kW}$, $1,\text{MHP}=0.7355,\text{kW}$, and $1,\text{BHP}=9.81,\text{kW}$. For the same power, $\text{MHP}>\text{hp}>\text{kW}$.
7. **US vs. Imperial gallon:** Default to $1,\text{US gal}=231,\text{in}^3=3.7854,\text{L}$ unless British/Imperial ($4.546,\text{L}$) is specified.
8. **Nautical mile variants:** International $1,\text{nmi}=1{,}852,\text{m}$ ($1.1508,\text{mi}$); older board tables use $6{,}080,\text{ft}$ ($1.1515,\text{mi}$) or $1.152,\text{mi}$. Match the closest printed choice.
9. **Spring scale vs. beam balance:** Spring scales read local weight ($W\propto g$); beam balances read invariant mass ($m$).
10. **Source misprints:** `ES Constants` p. 32 mislabels steel linear thermal expansion $\alpha$ ($1/\Theta$) as thermal conductivity, and p. 35 gives $h_f,h_g$ in $\text{Btu/(lbm}\cdot{}^\circ\text{R)}$ instead of $\text{Btu/lbm}$.[^9]

[^1]: `ES Constants` p. 22 prints $G=6.67\times10^{-11},\text{N}\cdot\text{m}^2/\text{kg}$, omitting the exponent $2$ on $\text{kg}$.

[^2]: `ES Constants` p. 8 prints `1 hyl = 1.055 slug(English)`; true value is $9.80665/14.5939=0.6720,\text{slug}$.

[^3]: Capote and Mandawe p. 456 misprints $\rho=m/g$ for $\rho=m/V$.

[^4]: `Conversions.pdf` p. 1 misprints `1 ACRE = 43,560 sq. yards`; correct value is $43{,}560,\text{ft}^2=4{,}840,\text{yd}^2$.

[^5]: `Conversions.pdf` p. 1 prints `1 POUND (lb) = 0.138255 N` (which is $1,\text{poundal}$, not $1,\text{lbf}=4.4482,\text{N}$) and `1 NEWTON = 0.1019 kg = 0.0459` (omitting `f` on `kgf` and adding an extraneous `0.0459`).

[^6]: `Conversions.pdf` p. 2 misprints `1 Pa = 1 N/mm^2`; $1,\text{Pa}=1,\text{N/m}^2$ and $1,\text{MPa}=1,\text{N/mm}^2$. Capote and Mandawe p. 406's $-101.325,\text{kPa}$ for perfect vacuum is gauge pressure ($0,\text{kPa abs}$).

[^7]: `ES Constants` p. 25 prints `1 TOR = 4 FRIGORIES`; $1,\text{TR}\approx3{,}024,\text{kcal/h}\approx3{,}024,\text{frigories/h}$.

[^8]: `ES Constants` p. 7 prints `1 lbm = lbf`, which holds numerically only at $g=32.174,\text{ft/s}^2$.

[^9]: `ES Constants` p. 32 prints $\alpha=11.7\times10^{-6}/{}^\circ\text{C}$ under `THERMAL CONDUCTIVITY OF STEEL` (true $k_{\text{steel}}\approx45\text{ to }54,\text{W/(m}\cdot\text{K)}$); p. 35 prints `BTU/ lbm-°R` on $h_f,h_g$ instead of $\text{Btu/lbm}$.
