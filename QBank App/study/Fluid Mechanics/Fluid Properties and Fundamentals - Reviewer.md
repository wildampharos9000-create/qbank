---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Fluid properties"
drill: fmech-fluid-properties-and-fundamentals
board-subject: PIPE
tags:
  - fluid-mechanics
  - reviewer
  - fluid-properties
  - viscosity
  - surface-tension
  - cavitation
---

# Fluid Properties and Fundamentals - Reviewer

> [!abstract] What this lesson asks for
> - Define fluids, continuum limits ($Kn$), and SI/English units ($g_c$).
> - Compute $\rho$, $\gamma$, $v$, $\text{SG}$, mixtures, gas density, and API or Baume gravity with temperature correction.
> - Solve liquid compression, gas bulk modulus, speed of sound, and Mach number.
> - Convert viscosity units and compute oil-film shear, force, torque, and power.
> - Classify Newtonian and non-Newtonian fluids and find apparent viscosity.
> - Compute excess pressure in droplets, bubbles, and jets, plus capillary rise or depression.
> - Find boiling points, maximum suction lift, and cavitation number.

Full treatment, derivations, and all 24 worked examples: [[Fluid Properties and Fundamentals]].

## 1. Terms

- **Fluid:** Substance that deforms continuously under any shear stress. Liquids hold a fixed volume with a free surface; gases fill their container.
- **Ideal fluid:** Zero viscosity (frictionless) and incompressible.
- **Continuum hypothesis:** Treats fluid properties as smooth functions of position; valid for Knudsen number $Kn=\lambda/L<0.01$.
- **Density ($\rho$), specific weight ($\gamma$), specific volume ($v$):** Mass per volume, weight per volume ($\rho g$), and volume per mass ($1/\rho$).
- **Specific gravity ($\text{SG}$):** Dimensionless ratio to water at $4^\circ\text{C}$ ($1000\text{ kg/m}^3$), or $15.6^\circ\text{C}$ for petroleum; gases use air.
- **API and Baume gravity:** Hydrometer scales inversely tied to SG for light oils; $^\circ\text{API}>10$ floats on water, $^\circ\text{API}<10$ sinks.
- **Bulk modulus ($E_v$) and compressibility ($\beta$):** Stiffness against pressure change; $\beta=1/E_v$.
- **Mach number ($\text{Ma}$):** Ratio $V/c$. Regimes: subsonic ($<0.8$), transonic ($0.8$ to $1.3$), sonic ($1$), supersonic ($1.3$ to $5$), hypersonic ($>5$). Gas flow acts incompressible for $\text{Ma}<0.3$.
- **No-slip condition:** Fluid touching a solid wall moves at the wall velocity.
- **Dynamic ($\mu$) and kinematic ($\nu$) viscosity:** $\mu$ measures internal shear resistance; $\nu=\mu/\rho$ removes force/mass units. Fluidity is $1/\mu$.
- **Temperature effect on viscosity:** Liquid viscosity **falls** with rising temperature (weaker cohesion); gas viscosity **rises** (more molecular momentum transfer).
- **Non-Newtonian fluids:** Apparent viscosity $\mu_a=\tau/(du/dy)$ varies with shear rate:
  - **Bingham plastic:** Needs yield stress $\tau_y$ before flow (toothpaste, drilling mud, concrete).
  - **Pseudoplastic ($n<1$):** Shear-thinning; $\mu_a$ falls with shear rate (paint, blood, ketchup).
  - **Dilatant ($n>1$):** Shear-thickening; $\mu_a$ rises with shear rate (cornstarch-water, wet sand).
  - **Time-dependent:** Thixotropic thins over time under constant shear; rheopectic thickens.
- **Surface tension ($\sigma$):** Tensile force per length ($F/L$, N/m) along a free surface; falls with temperature and surfactants.
- **Cohesion, adhesion, contact angle ($\theta$):** Cohesion binds like molecules; adhesion binds liquid to wall. Wetting liquids ($\theta<90^\circ$, water on clean glass $\theta\approx0^\circ$) rise; non-wetting ($\theta>90^\circ$, mercury $\theta\approx130^\circ$ to $140^\circ$) depress.
- **Vapor pressure ($p_v$) and cavitation:** $p_v$ is absolute saturation pressure at temperature $T$; boiling occurs when local pressure drops to $p_v$. Cavitation is vapor bubble formation and violent collapse in flow, causing noise, pitting, and head loss.

>
> [!tip] Quick fact Defaults: $g=9.81\text{ m/s}^2$, $g_c=32.174\text{ lbm}\cdot\text{ft}/(\text{lbf}\cdot\text{s}^2)$, water $\rho_w=1000\text{ kg/m}^3$ ($\gamma_w=9.81\text{ kN/m}^3=62.4\text{ lbf/ft}^3$, $E_v=2.2\text{ GPa}$, and at $20^\circ\text{C}$: $\mu=1.00\text{ cP}$, $\nu=1.00\text{ cSt}$, $\sigma=0.0728\text{ N/m}$, $p_v=2.339\text{ kPa}$), mercury $\text{SG}=13.6$, air $R=0.287\text{ kJ}/(\text{kg}\cdot\text{K})$ and $k=1.4$.

## 2. Formulas

### Mass properties and gravity scales

$$\rho=\frac{m}{V},\qquad \gamma=\rho g,\qquad v=\frac{1}{\rho},\qquad \text{SG}=\frac{\rho}{\rho_w}=\frac{\gamma}{\gamma_w},\qquad \rho_{\text{gas}}=\frac{p}{RT}$$

Mixtures: $\rho_{\text{mix}}=\sum m_i/\sum V_i$. API: $^\circ\text{API}=\frac{141.5}{\text{SG}_{15.6}}-131.5\iff\text{SG}_{15.6}=\frac{141.5}{131.5+{}^\circ\text{API}}$. Baume: $^\circ\text{B'e}=\frac{140}{\text{SG}}-130$ (lighter), $^\circ\text{B'e}=145-\frac{145}{\text{SG}}$ (heavier). Petroleum temperature correction (board constant): $\text{SG}_t=\text{SG}_{15.6}[1-0.00072(t-15.6)]$ ($t$ in $^\circ\text{C}$), or $1-0.0004(t-60)$ ($^\circ\text{F}$).

### Compressibility and speed of sound

$$E_v=-V\frac{dp}{dV}=\rho\frac{dp}{d\rho},\qquad \beta=\frac{1}{E_v},\qquad \frac{\Delta V}{V}\approx-\frac{\Delta p}{E_v}$$

Ideal gas ($p$ absolute): $E_v=p$ (isothermal), $E_v=kp$ (isentropic).

$$c=\sqrt{\frac{E_v}{\rho}}\ \text{(liquid)},\qquad c=\sqrt{kRT}\ \text{(gas)},\qquad c=\sqrt{\frac{E_v g_c}{\rho}}\ \text{(English)},\qquad \text{Ma}=\frac{V}{c}$$

### Viscosity and oil films

![[3.1-05-couette-flow.png|420]]
*Linear velocity profile between a fixed and moving plate across gap $h$. Source pack, Section 4.1.*

$$\tau=\mu\frac{du}{dy}=\mu\frac{U}{h},\qquad F=\tau A,\qquad P=FU,\qquad \nu=\frac{\mu}{\rho}$$

- **Conversions:** $1\text{ Pa}\cdot\text{s}=10\text{ P}=1000\text{ cP}$ ($1\text{ cP}=1\text{ mPa}\cdot\text{s}$); $1\text{ m}^2/\text{s}=10^4\text{ St}=10^6\text{ cSt}$; $1\text{ lbf}\cdot\text{s/ft}^2=47.88\text{ Pa}\cdot\text{s}$; $1\text{ ft}^2/\text{s}=0.0929\text{ m}^2/\text{s}$.
- **Inclined block:** $V=Wh\sin\theta/(\mu A)$. **Piston:** $h=(D-d)/2$, $A=\pi dL$. **Falling sphere ($\text{Re}<1$):** $\mu=(\rho_s-\rho)gd^2/(18V)$.

![[3.1-07-journal-bearing.png|420]]
*Journal bearing oil film of radial clearance $c$ sheared at surface speed $\omega R$. Source pack, Section 4.4.*

$$\tau=\frac{\mu\omega R}{c},\qquad T=\tau(2\pi RL)R,\qquad P=T\omega,\qquad \omega=\frac{2\pi N}{60}$$

![[3.1-08-viscosity-vs-temperature.png|420]]
*Water viscosity (falls with temperature) and air viscosity (rises with temperature). Source pack, Section 4.5.*

### Non-Newtonian models

![[3.1-09-rheology-curves.png|420]]
*Shear stress vs. velocity gradient for Newtonian, Bingham, pseudoplastic, and dilatant fluids. Source pack, Section 5.*

$$\tau=K\left(\frac{du}{dy}\right)^n,\qquad \mu_a=K\left(\frac{du}{dy}\right)^{n-1},\qquad \tau=\tau_y+\mu_p\frac{du}{dy}\ \text{(Bingham)}$$

### Surface tension and capillarity

![[3.1-11-capillary-rise.png|420]]
*Capillary rise for wetting water ($\theta<90^\circ$) and depression for mercury ($\theta>90^\circ$). Source pack, Section 6.3.*

- **Excess pressure:** droplet $\Delta p=4\sigma/d$; soap bubble (2 surfaces) $\Delta p=8\sigma/d$; jet $\Delta p=2\sigma/d$. Wire frame soap film: $F=2\sigma L$.
- **Capillarity:** tube $h=\frac{4\sigma\cos\theta}{\gamma d}$; parallel plates spacing $t$: $h=\frac{2\sigma\cos\theta}{\gamma t}$.

### Vapor pressure and cavitation

![[3.1-14-suction-lift-limit.png|420]]
*Maximum liquid column supported by atmospheric pressure above vapor pressure $p_v$. Source pack, Section 7.2.*

$$h_{\text{max}}=\frac{p_{\text{atm}}-p_v}{\gamma},\qquad \text{Ca}=\frac{p-p_v}{\tfrac{1}{2}\rho V^2}$$

## 3. Worked answers

**1. API fuel oil day tank.** $32^\circ\text{API}$ oil at $40^\circ\text{C}$, $\dot{m}=0.30\text{ kg/s}$. $$\text{SG}_{15.6}=\frac{141.5}{131.5+32}=\boxed{0.865},\quad \text{SG}_{40}=0.86544[1-0.00072(40-15.6)]=\boxed{0.850}$$ $$V=\frac{(0.30\text{ kg/s})(86{,}400\text{ s/day})}{850.24\text{ kg/m}^3}=\boxed{30.5\text{ m}^3/\text{day}}$$

**2. Tank air mass.** $0.5\text{ m}^3$ tank at $600\text{ kPa}$ gauge, $25^\circ\text{C}$; $p_{\text{atm}}=101.325\text{ kPa}$, $R=0.287\text{ kJ}/(\text{kg}\cdot\text{K})$. $$p_{\text{abs}}=600+101.325=701.325\text{ kPa},\quad T=25+273.15=298.15\text{ K}$$ $$m=\frac{(701.325\text{ kPa})(0.5\text{ m}^3)}{(0.287\text{ kJ}/(\text{kg}\cdot\text{K}))(298.15\text{ K})}=\boxed{4.10\text{ kg}}$$

**3. Water compression and gas bulk modulus.** (a) $2.00\text{ m}^3$ water ($\rho_1=998.2\text{ kg/m}^3$, $E_v=2.18\text{ GPa}$) from $0.1$ to $20\text{ MPa}$; (b) air ($k=1.4$) at $150\text{ kPa}$ abs compressed isentropically from $0.9$ to $0.3\text{ m}^3$. $$\Delta V=-\frac{(2.00\text{ m}^3)(19.9\times10^6\text{ Pa})}{2.18\times10^9\text{ Pa}}=\boxed{-0.0183\text{ m}^3},\quad \rho_2=\frac{998.2}{1-0.009128}=\boxed{1007\text{ kg/m}^3}$$ $$p_2=(150\text{ kPa})(0.9/0.3)^{1.4}=698.33\text{ kPa},\quad E_{v2}=1.4(698.33\text{ kPa})=\boxed{978\text{ kPa}}$$

**4. Speed of sound (English) and Mach check.** (a) $150^\circ\text{F}$ water, $\rho=61.2\text{ lbm/ft}^3$, $E_v=328{,}000\text{ psi}$ *(PIPE Reviewer, slide 62)*; (b) air at $20^\circ\text{C}$, $V=60\text{ m/s}$. $$E_v=(328{,}000)(144)=4.7232\times10^7\text{ lbf/ft}^2,\quad c=\sqrt{\frac{(4.7232\times10^7)(32.174)}{61.2}}=\boxed{4983\text{ ft/s}}$$ $$c_{\text{air}}=\sqrt{(1.4)(287)(293.15)}=\boxed{343.2\text{ m/s}},\quad \text{Ma}=\frac{60}{343.2}=\boxed{0.175}\ (<0.3,\text{ incompressible})$$

**5. Viscosity conversion.** Oil with $\text{SG}=0.88$, $\mu=3.5\text{ P}$. $$\mu=(3.5)(0.1)=\boxed{0.35\text{ Pa}\cdot\text{s}}=\frac{0.35}{47.88}=\boxed{7.31\times10^{-3}\text{ lbf}\cdot\text{s/ft}^2}$$ $$\nu=\frac{0.35\text{ Pa}\cdot\text{s}}{880\text{ kg/m}^3}=\boxed{3.98\times10^{-4}\text{ m}^2/\text{s}}=\boxed{3.98\text{ St}}=\boxed{398\text{ cSt}}$$

**6. Inclined block and journal bearing.** (a) $20\text{ cm}$ cube, $20\text{ kg}$, $30^\circ$, $\mu=2.16\times10^{-3}\text{ Pa}\cdot\text{s}$, $h=0.025\text{ mm}$ *(PIPE Reviewer, slide 11)*; (b) $60\text{ mm}$ shaft, $1200\text{ rpm}$, $L=80\text{ mm}$, $c=0.2\text{ mm}$, $\mu=0.05\text{ Pa}\cdot\text{s}$. $$\tau=\frac{(20)(9.81)\sin30^\circ}{0.20^2}=2452.5\text{ Pa},\quad V=\frac{(2452.5)(2.5\times10^{-5})}{2.16\times10^{-3}}=\boxed{28.39\text{ m/s}}$$ $$\omega=\frac{2\pi(1200)}{60}=125.66\text{ rad/s},\quad \tau=\frac{(0.05)(125.66)(0.03)}{0.0002}=942.5\text{ Pa}$$ $$T=(942.5)(\pi\times0.06\times0.08)(0.03)=\boxed{0.426\text{ N}\cdot\text{m}},\quad P=(0.4264)(125.66)=\boxed{53.6\text{ W}}$$

**7. Droplet, bubble, and capillary tubes.** Water ($\sigma=0.0728\text{ N/m}$, $\gamma=9790\text{ N/m}^3$, $\theta=0^\circ$), soap ($\sigma=0.025\text{ N/m}$), mercury ($\sigma=0.44\text{ N/m}$, $\rho=13{,}550\text{ kg/m}^3$, $\theta=135^\circ$). $$\Delta p_{\text{drop}}=\frac{4(0.0728)}{0.0012}=\boxed{243\text{ Pa}},\qquad \Delta p_{\text{bubble}}=\frac{8(0.025)}{0.05}=\boxed{4.0\text{ Pa}}$$ $$h_w=\frac{4(0.0728)(1)}{(9790)(0.0015)}=\boxed{19.8\text{ mm}},\qquad h_{\text{Hg}}=\frac{4(0.44)\cos135^\circ}{(132{,}926)(0.003)}=\boxed{-3.12\text{ mm}}$$

**8. Maximum suction lift and cavitation number.** (a) $70^\circ\text{C}$ water at sea level ($\rho=977.5\text{ kg/m}^3$, $p_v=31.51\text{ kPa}$); (b) $20^\circ\text{C}$ water ($\rho=998\text{ kg/m}^3$, $p_v=2.339\text{ kPa}$) at $18\text{ m/s}$, $p=60\text{ kPa}$ abs. $$\gamma_{70}=\frac{(977.5)(9.81)}{1000}=9.589\text{ kN/m}^3,\quad h_{\text{max}}=\frac{101.325-31.51}{9.589}=\boxed{7.28\text{ m}}$$ $$\text{Ca}=\frac{60{,}000-2339}{0.5(998)(18)^2}=\boxed{0.357}$$

## 4. Traps

- **Poise vs. Pa$\cdot$s and stokes vs. poise:** $1\text{ Pa}\cdot\text{s}=10\text{ P}=1000\text{ cP}$; divide by $\rho$ to convert dynamic viscosity to kinematic viscosity.
- **Gauge pressure in gas $E_v$, ideal gas $\rho$, or $p_v$:** All three require **absolute** pressure; gas formulas require kelvin.
- **Radial vs. diametral clearance:** Film thickness is $h=(D-d)/2$. Using $D-d$ halves shear stress and force.
- **Droplet vs. soap bubble and $d$ vs. $R$:** Soap bubbles have two surfaces ($8\sigma/d$), double a droplet ($4\sigma/d$). Never mix $d$ and $R$.
- **English speed of sound:** Convert $E_v$ from psi to $\text{lbf/ft}^2$ ($\times144$) and include $g_c=32.174$ with $\rho$ in $\text{lbm/ft}^3$.
- **Contact angle sign:** Mercury ($\theta>90^\circ$) gives negative $h$, meaning capillary depression below the outer level.
- **Viscosity temperature trend:** Liquids thin when heated; gases thicken.
- **Hot water density:** Use $\rho$ at the stated temperature ($977.5\text{ kg/m}^3$ at $70^\circ\text{C}$), not $1000\text{ kg/m}^3$ ($2.3\%$ error).
- **Mach limit:** Incompressible gas assumption ends at $\text{Ma}=0.3$, not the subsonic limit $\text{Ma}=0.8$.
- **Petroleum SG correction:** $\text{SG}_t=\text{SG}_{15.6}[1-0.00072(t-15.6)]$ applies only to petroleum oils, not water.
- **Lecture misprint:** The $70^\circ\text{C}$ water viscosity example prints $\text{SG}=0.0978$; use $\text{SG}=0.978$ ($\nu=4.11\times10^{-7}\text{ m}^2/\text{s}$).[^1]

[^1]: PIPE Reviewer, Day 5, slide 10 prints SG as 0.0978; 0.978 matches $70^\circ\text{C}$ water and reproduces the printed answer.
