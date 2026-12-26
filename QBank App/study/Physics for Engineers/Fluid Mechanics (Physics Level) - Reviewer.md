---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Fluid mechanics (physics level)"
drill: phys-fluid-mechanics-physics-level
board-subject: MESL
tags:
  - physics-for-engineers
  - fluid-mechanics
  - fluid-statics
  - buoyancy
  - bernoulli
  - viscosity
  - poiseuille
  - reviewer
---

# Fluid Mechanics (Physics Level) - Reviewer

> [!abstract] What this lesson asks for
> - Fluid properties: density, specific weight across SI and English ($\text{lb}_m$, slug) systems, specific gravity, liquid mixtures, bulk modulus, surface tension (droplets, soap bubbles, capillarity), and dynamic vs. kinematic viscosity.
> - Fluid statics: hydrostatic pressure with depth, gauge vs. absolute pressure and barometers, Pascal's hydraulic press, U-tube manometers, and hydrostatic force on submerged plane gates.
> - Buoyancy and Archimedes' principle: floating fraction, loaded submersion depth, and apparent-weight specific gravity.
> - Ideal fluid dynamics: steady continuity, Bernoulli's equation, Torricelli's efflux theorem, Venturi meters, and Pitot tubes.
> - Viscous pipe flow: Reynolds number flow regimes, parabolic laminar profile, and Poiseuille's Law ($r^4$ pressure-drop scaling).

Full treatment, derivations, and every worked step: [[Fluid Mechanics (Physics Level)]].

## 1. Terms

- **Fluid**: Substance that deforms continuously under any applied shear stress, however small. At rest it supports only normal stress. Liquids hold fixed volume and form a free surface; gases expand to fill the container.
- **Ideal (perfect) fluid**: Incompressible and inviscid ($\mu = 0$) model with zero shear resistance.
- **Density ($\rho$), specific weight ($\gamma$), and specific gravity ($SG$)**: Density is mass per unit volume; specific weight is weight per unit volume; specific gravity is the dimensionless ratio to water (at $4^\circ\text{C}$ in physics, $15.6^\circ\text{C}$ in engineering). Pure water peaks in density at $4^\circ\text{C}$ ($1000\ \text{kg/m}^3$).
- **Bulk modulus ($B$) and compressibility ($\beta$)**: $B$ measures resistance to uniform volume compression; $\beta = 1/B$ is its reciprocal. Liquids typically change volume by well under $1\%$ at ordinary pressures.
- **Surface tension ($\sigma$) and vapor pressure ($P_v$)**: $\sigma$ is the cohesive force per unit length along a liquid free surface pulling toward minimum area. $P_v$ is the equilibrium vapor pressure above a liquid in a closed space.
- **Capillarity**: Rise or depression of a liquid in a narrow tube from adhesion vs. cohesion. Wetting liquids (water in clean glass, $\theta < 90^\circ$) rise with a concave meniscus; non-wetting liquids (mercury in glass, $\theta > 90^\circ$) depress with a convex meniscus.
- **Dynamic ($\mu$) and kinematic ($\nu$) viscosity**: $\mu$ measures internal resistance to shear rate; $\nu = \mu/\rho$. Raising temperature lowers $\mu$ in liquids (weaker cohesion) and raises $\mu$ in gases (faster molecular momentum exchange).
- **Pressure scales**: Absolute pressure ($P_{\text{abs}} \ge 0$) references a perfect vacuum. Gauge pressure ($P_{\text{gage}}$) references local atmospheric pressure ($P_{\text{atm}}$). Vacuum pressure is $P_{\text{atm}} - P_{\text{abs}}$ when $P_{\text{abs}} < P_{\text{atm}}$.
- **Pascal's Law**: Hydrostatic pressure at a point acts equally in all directions, and pressure added to an enclosed incompressible fluid transmits undiminished everywhere in the fluid.
- **Center of pressure ($CP$)**: Line of action of the resultant hydrostatic force on a submerged plane gate. Always lies deeper than the geometric centroid ($CG$) because pressure increases with depth.
- **Buoyant force ($F_B$)**: Upward thrust equal to the weight of displaced fluid, acting through the centroid of the displaced volume.
- **Steady flow and streamline**: At steady flow, fluid properties at every fixed point stay constant with time, and particles follow fixed streamlines that do not cross.
- **No-slip condition and Reynolds number ($Re$)**: Real fluids adhere to stationary walls ($u = 0$). $Re$ is the ratio of inertial to viscous forces and classifies circular pipe flow as laminar ($Re \le 2000$), transition ($2000 < Re \le 4000$), or turbulent ($Re > 4000$).

## 2. Formulas

Constants: $g = 9.81\ \text{m/s}^2 = 32.174\ \text{ft/s}^2$, $g_c = 32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$, $\rho_w = 1000\ \text{kg/m}^3$, $\gamma_w = 9.81\ \text{kN/m}^3 = 62.4\ \text{lb}_f/\text{ft}^3$, $1\ \text{atm} = 101.325\ \text{kPa} = 1.01325\ \text{bar} = 14.696\ \text{psi} = 760\ \text{mmHg} = 29.921\ \text{in Hg} = 10.33\ \text{m H}_2\text{O} = 1.0332\ \text{kg}_f/\text{cm}^2$, $1\ \text{psi} = 144\ \text{lb}_f/\text{ft}^2$, $1\ \text{poise} = 0.1\ \text{Pa}\cdot\text{s}$, $1\ \text{stoke} = 10^{-4}\ \text{m}^2/\text{s}$.

### Fluid properties, capillarity, and viscosity

![[phys1-6-01-viscosity-capillarity.png|420]]
*Left: Couette shear profile between moving and stationary plates. Right: wetting capillary rise ($h > 0$) vs. non-wetting depression ($h < 0$).*

$$\rho = \frac{m}{V}, \qquad v = \frac{1}{\rho}, \qquad \gamma = \frac{W}{V} = \rho g \ (\text{SI, slug}), \qquad \gamma = \frac{\rho g}{g_c} \ (\text{lb}_m)$$ $$SG = \frac{\rho}{\rho_w} = \frac{\gamma}{\gamma_w}, \qquad B = -\frac{\Delta P}{\Delta V / V_0} = \frac{\Delta P}{\Delta \rho / \rho_0}, \qquad \beta = \frac{1}{B}$$ $$\Delta P_{\text{drop}} = \frac{2\sigma}{R}, \qquad \Delta P_{\text{bubble}} = \frac{4\sigma}{R}, \qquad h = \frac{4\sigma\cos\theta}{\gamma d} = \frac{2\sigma\cos\theta}{\rho g r}$$ $$\tau = \mu \frac{du}{dy} = \mu \frac{U}{\Delta y}, \qquad \nu = \frac{\mu}{\rho}, \qquad \Delta y = \frac{D_c - D_p}{2}$$

For ideal liquid mixtures, volumes and masses add: $v_{\text{mix}} = (V_1 + V_2)/(m_1 + m_2)$. Units: $\rho$ ($\text{kg/m}^3$), $\gamma$ ($\text{N/m}^3$), $B$ ($\text{Pa}$), $\sigma$ ($\text{N/m}$), $\mu$ ($\text{Pa}\cdot\text{s}$), $\nu$ ($\text{m}^2/\text{s}$).

### Fluid statics, manometers, and submerged plane gates

![[phys1-6-02-statics-manometer-press.png|420]]
*Left: absolute, gauge, and vacuum pressure datum. Center: differential U-tube manometer rule. Right: hydraulic press and submerged vertical plate.*

$$P_2 = P_1 + \gamma h, \qquad P_2 = P_1 \exp!\left(-\frac{gh}{RT}\right) \ (\text{isothermal gas}), \qquad H = \frac{P}{\gamma}$$ $$P_{\text{abs}} = P_{\text{atm}} + P_{\text{gage}}, \qquad P_{\text{atm}} = P_v + \gamma h_{\text{bar}}, \qquad F_2 = F_1\left(\frac{A_2}{A_1}\right) = F_1\left(\frac{d_2}{d_1}\right)^2$$ $$F = \gamma h_c A, \qquad y_p = y_c + \frac{I_g}{A y_c}, \qquad h_p = h_c + \frac{I_g \sin^2\theta}{A h_c}$$

Manometer march: start at $A$, add $+\gamma h$ going down, subtract $-\gamma h$ going up, and equate to $P_B$. For a rectangle of width $b$ and slant height $H$, $I_g = bH^3/12$.

### Buoyancy and Archimedes' principle

![[phys1-6-03-buoyancy-archimedes.png|420]]
*Free-body diagrams for floating ($V_{\text{sub}}/V = \rho_{\text{obj}}/\rho_f$), neutral, and sunken objects supported by a scale ($W_{\text{app}} = W_{\text{air}} - F_B$).*

$$F_B = \gamma_f V_{\text{sub}}, \qquad \frac{V_{\text{sub}}}{V} = \frac{SG_{\text{obj}}}{SG_f} \ (\text{floating}), \qquad SG_{\text{obj}} = \frac{W_{\text{air}}}{W_{\text{air}} - W_{\text{water}}}$$

### Continuity, Bernoulli, and flow meters

![[phys1-6-04-bernoulli-venturi-torricelli.png|420]]
*Left: Venturi constriction and Pitot stagnation principle. Right: open-tank Torricelli efflux.*

$$\dot{m} = \rho_1 A_1 v_1 = \rho_2 A_2 v_2, \qquad Q = A_1 v_1 = A_2 v_2 \ (\text{incompressible})$$ $$P_1 + \frac{1}{2}\rho v_1^2 + \rho g z_1 = P_2 + \frac{1}{2}\rho v_2^2 + \rho g z_2, \qquad \frac{P_1}{\gamma} + \frac{v_1^2}{2g} + z_1 = \frac{P_2}{\gamma} + \frac{v_2^2}{2g} + z_2$$ $$v_{\text{ideal}} = \sqrt{2gh_{\text{eq}}}, \qquad h_{\text{eq}} = h + \frac{P_{\text{gage}}}{\gamma}, \qquad Q_{\text{act}} = C_d A_o \sqrt{2gh}$$ $$Q_{\text{Venturi}} = A_2 \sqrt{\frac{2g,\Delta h}{1 - (D_2/D_1)^4}}, \qquad \Delta h = h_m!\left(\frac{SG_m}{SG_f} - 1\right), \qquad v_{\text{Pitot}} = \sqrt{\frac{2(P_0 - P)}{\rho}}$$

Ideal Bernoulli requires steady, incompressible, inviscid flow along a single streamline with no pumps or turbines.

### Viscous pipe flow

![[phys1-6-05-poiseuille-laminar-turbulent.png|420]]
*Left: laminar parabolic profile ($u_{\max} = 2V_{\text{avg}}$) vs. turbulent profile. Right: Poiseuille fourth-power pressure-drop rise as radius shrinks.*

$$Re = \frac{\rho V D}{\mu} = \frac{V D}{\nu}, \qquad u(r) = u_{\max}!\left(1 - \frac{r^2}{R^2}\right), \qquad u_{\max} = 2V_{\text{avg}}$$ $$Q = \frac{\pi \Delta P r^4}{8\mu L} = \frac{\pi \Delta P D^4}{128\mu L}, \qquad \Delta P = \frac{8\mu L Q}{\pi r^4} = \frac{32\mu L V}{D^2}, \qquad h_f = \frac{\Delta P}{\gamma} = \frac{32\mu L V}{\gamma D^2}$$

## 3. Worked answers

**1. Oil properties, mixture, and bulk modulus**

- Given: (a) Oil $SG = 0.85$, $V = 12.0\ \text{ft}^3$; (b) $200\ \text{g}$ water ($\rho_1 = 1000\ \text{kg/m}^3$) + $150\ \text{g}$ alcohol ($\rho_2 = 790\ \text{kg/m}^3$); (c) water $B = 2.2\ \text{GPa}$, $V_0 = 0.50\ \text{m}^3$, $\Delta P = 15.0\ \text{MPa}$.
- $\gamma_{\text{oil}} = (0.85)(62.4\ \text{lb}_f/\text{ft}^3) = 53.04\ \text{lb}_f/\text{ft}^3 = 8.339\ \text{kN/m}^3$
- $W = (53.04\ \text{lb}_f/\text{ft}^3)(12.0\ \text{ft}^3) = \boxed{636.5\ \text{lb}_f}$; $m = \boxed{636.5\ \text{lb}_m} = 636.48 / 32.174 = \boxed{19.78\ \text{slugs}}$
- $V_{\text{mix}} = (0.200/1000 + 0.150/790)\ \text{m}^3 = 3.899 \times 10^{-4}\ \text{m}^3$
- $v_{\text{mix}} = 3.899 \times 10^{-4} / 0.350 = \boxed{1.114 \times 10^{-3}\ \text{m}^3/\text{kg}}$; $\rho_{\text{mix}} = \boxed{897.7\ \text{kg/m}^3}$
- $\Delta V = -(0.50\ \text{m}^3)(15.0 \times 10^6 / 2.2 \times 10^9) = \boxed{-3.41\ \text{L}}$ ($-0.682\%$)
- $\rho = 1000 / (1 - 0.006818) = \boxed{1006.9\ \text{kg/m}^3}$

**2. Couette piston shear, bubble pressure, and mercury capillarity**

- Given: (a) $D_p = 160\ \text{mm}$, $D_c = 160.3\ \text{mm}$, $L = 120\ \text{mm}$, $U = 4.5\ \text{m/s}$, $SG = 0.88$, $\mu = 0.80\ \text{poise}$; (b) $R = 2.0\ \text{mm}$, $\sigma_w = 0.073\ \text{N/m}$; Hg $SG = 13.6$, $\sigma = 0.48\ \text{N/m}$, $\theta = 140^\circ$, $d = 2.0\ \text{mm}$.
- $\mu = (0.80)(0.1) = \boxed{0.080\ \text{Pa}\cdot\text{s}}$; $\nu = 0.080 / 880 = \boxed{9.09 \times 10^{-5}\ \text{m}^2/\text{s}}$ ($0.909\ \text{St}$)
- $\Delta y = (0.1603 - 0.1600)/2 = 1.500 \times 10^{-4}\ \text{m}$
- $\tau = (0.080)(4.5) / (1.500 \times 10^{-4}) = \boxed{2400\ \text{Pa}}$
- $F = (2400)(\pi)(0.160)(0.120) = \boxed{144.8\ \text{N}}$
- $\Delta P_{\text{drop}} = 2(0.073)/0.0020 = \boxed{73.0\ \text{Pa}}$; $\Delta P_{\text{bubble}} = 4(0.073)/0.0020 = \boxed{146.0\ \text{Pa}}$
- $h = 4(0.48)\cos 140^\circ / [(13.6 \times 9810)(0.0020)] = \boxed{-5.51\ \text{mm}}$

**3. Multi-layer tank and U-tube differential manometer**

- Given: (a) $2.0\ \text{m}$ oil ($SG = 0.82$) over $3.5\ \text{m}$ water, air $25.0\ \text{kPag}$, $P_{\text{atm}} = 101.325\ \text{kPa}$; (b) $h_1 = 0.60\ \text{m}$ water, $h_{\text{Hg}} = 0.25\ \text{m}$ Hg, $h_2 = 0.40\ \text{m}$ oil ($SG = 0.85$).
- $P_{\text{bot, gage}} = 25.0 + (0.82 \times 9.81)(2.0) + 9.81(3.5) = \boxed{75.42\ \text{kPag}}$ ($\boxed{10.94\ \text{psig}}$)
- $P_{\text{bot, abs}} = 75.423 + 101.325 = \boxed{176.75\ \text{kPaa}}$
- $P_A - P_B = (13.6 \times 9.81)(0.25) + (0.85 \times 9.81)(0.40) - 9.81(0.60) = \boxed{30.80\ \text{kPa}}$

**4. Hydraulic press and vertical rectangular gate**

- Given: (a) $d_1 = 25\ \text{mm}$, $d_2 = 200\ \text{mm}$, $F_1 = 180\ \text{N}$, $s_1 = 150\ \text{mm}$; (b) $b = 1.5\ \text{m}$, $H = 2.0\ \text{m}$, top edge $3.0\ \text{m}$ below water surface.
- $P = 180 / [\pi(0.025)^2/4] = \boxed{366.7\ \text{kPa}}$
- $F_2 = 180(200/25)^2 = \boxed{11.52\ \text{kN}}$; $s_2 = 150 / 64 = \boxed{2.34\ \text{mm}}$
- $h_c = 3.0 + 1.0 = 4.00\ \text{m}$; $A = (1.5)(2.0) = 3.00\ \text{m}^2$
- $F = (9.81\ \text{kN/m}^3)(4.00\ \text{m})(3.00\ \text{m}^2) = \boxed{117.7\ \text{kN}}$
- $I_g = 1.5(2.0)^3/12 = 1.000\ \text{m}^4$; $h_p = 4.00 + 1.000 / [(3.00)(4.00)] = \boxed{4.083\ \text{m}}$

**5. Loaded floating block and apparent-weight specific gravity**

- Given: (a) Timber $0.60 \times 0.40 \times 0.30\ \text{m}$, $SG = 0.65$ in seawater ($SG = 1.03$) with $25.0\ \text{kg}$ load; (b) casting $W_{\text{air}} = 120.0\ \text{N}$, $W_w = 95.0\ \text{N}$, oil $SG = 0.80$.
- Unloaded fraction: $V_{\text{sub},0}/V = 0.65/1.03 = \boxed{63.1\%}$
- $m_{\text{total}} = 650(0.0720) + 25.0 = 71.80\ \text{kg}$; $V_{\text{sub}} = 71.80/1030 = 0.06971\ \text{m}^3$
- $h_{\text{sub}} = 0.06971 / (0.60 \times 0.40) = \boxed{29.05\ \text{cm}}$
- $F_{B,w} = 120.0 - 95.0 = 25.0\ \text{N}$; $V = 25.0/9810 = \boxed{2548\ \text{cm}^3}$
- $SG = 120.0 / 25.0 = \boxed{4.80}$; $W_{\text{oil}} = 120.0 - 0.80(25.0) = \boxed{100.0\ \text{N}}$

**6. Inclined reducer, Torricelli, Venturi, and Pitot**

- Given: (a) Water $Q = 0.045\ \text{m}^3/\text{s}$, $D_1 = 200\ \text{mm}$, $z_1 = 0$, $P_1 = 320\ \text{kPag}$ to $D_2 = 100\ \text{mm}$, $z_2 = 4.0\ \text{m}$; (b) tank $d = 40\ \text{mm}$, $h = 5.0\ \text{m}$ (then $30\ \text{kPag}$ headspace); (c) Venturi $D_1 = 150\ \text{mm}$, $D_2 = 75\ \text{mm}$, $h_{\text{Hg}} = 220\ \text{mm}$; (d) Pitot $\Delta P = 18.0\ \text{kPa}$ in water.
- $v_1 = 0.045/[\pi(0.200)^2/4] = \boxed{1.432\ \text{m/s}}$; $v_2 = 4v_1 = \boxed{5.730\ \text{m/s}}$
- $P_2 = 320.0 + 0.5(1.4324^2 - 5.7296^2) - 9.81(4.0) = \boxed{265.4\ \text{kPag}}$
- Open tank: $v = \sqrt{2(9.81)(5.0)} = \boxed{9.91\ \text{m/s}}$; $Q = A v = \boxed{12.45\ \text{L/s}}$
- Pressurized tank: $h_{\text{eq}} = 5.0 + 30.0/9.81 = 8.058\ \text{m}$; $v = \sqrt{2(9.81)(8.058)} = \boxed{12.57\ \text{m/s}}$
- Venturi: $\Delta h_w = 0.220(13.6 - 1.0) = 2.772\ \text{m}$; $\Delta P = 9.81(2.772) = \boxed{27.19\ \text{kPa}}$
- $v_2 = \sqrt{2(9.81)(2.772)/[1 - (0.5)^4]} = \boxed{7.62\ \text{m/s}}$; $Q = A_2 v_2 = \boxed{33.65\ \text{L/s}}$
- Pitot: $v = \sqrt{2(18{,}000)/1000} = \boxed{6.00\ \text{m/s}}$

**7. Reynolds number and Poiseuille laminar flow**

- Given: Oil $SG = 0.90$, $\mu = 0.12\ \text{Pa}\cdot\text{s}$, $Q = 0.35\ \text{L/s}$, $D = 20\ \text{mm}$ ($r = 10\ \text{mm}$), $L = 15\ \text{m}$.
- $V = (3.50 \times 10^{-4})/[\pi(0.020)^2/4] = \boxed{1.114\ \text{m/s}}$
- $Re = 900(1.1141)(0.020)/0.12 = \boxed{167.1}$ (laminar, $\le 2000$)
- $\Delta P = 8(0.12)(15)(3.50 \times 10^{-4})/[\pi(0.010)^4] = \boxed{160.4\ \text{kPa}}$; $h_f = 160.43/8.829 = \boxed{18.17\ \text{m}}$
- Halving radius ($r_2 = 5.0\ \text{mm}$): $\Delta P_2 = (160.43)(2)^4 = \boxed{2.57\ \text{MPa}}$

## 4. Traps

- **Linear density averaging in mixtures**: Masses and volumes add, not densities. Always compute $V_i = m_i/\rho_i$ first.
- **English $\text{lb}_m$ vs. $\text{lb}_f$ and the 144 factor**: Water has $\rho_w = 62.4\ \text{lb}_m/\text{ft}^3$ and $\gamma_w = 62.4\ \text{lb}_f/\text{ft}^3$ only at standard Earth gravity ($\gamma = \rho g/g_c$). Computing $(62.4\ \text{lb}_f/\text{ft}^3)h$ with $h$ in feet gives $\text{psf}$; divide by $144$ for $\text{psi}$.
- **Radial vs. diametral clearance**: Piston-cylinder oil-film thickness is $\Delta y = (D_c - D_p)/2$, not $D_c - D_p$.
- **Bubble vs. droplet pressure**: A soap bubble has two interfaces ($\Delta P = 4\sigma/R$), double a liquid droplet ($2\sigma/R$).
- **Viscosity vs. temperature**: Heating lowers viscosity in liquids but raises viscosity in gases.
- **Gauge vs. absolute and volatile barometers**: Check whether answers require $\text{kPag}/\text{psig}$ or $\text{kPaa}/\text{psia}$. Subtract vapor pressure $P_v$ in volatile-liquid barometers ($P_{\text{atm}} = \gamma h + P_v$).
- **Poiseuille limits and $r$ vs. $D$**: Never apply Poiseuille's Law to turbulent flow ($Re > 4000$). Confusing radius $r$ with diameter $D$ halves $Re$ and distorts $\Delta P$ by $16\times$.
- **Source misprints to ignore**: Capote & Mandawe prints $\rho = m/g$ (p. 456, use $m/V$), velocity gradient as $dV/dt$ (p. 457, use $du/dy$), $e^{-h/(RT)}$ without $g$ (p. 460, use $e^{-gh/(RT)}$), and $\frac{P}{3}P$ in Bernoulli (p. 467, use $P/\gamma$). ES Tables (p. 23) prints poise as `dyne/cm2 - s` (use $\text{dyne}\cdot\text{s/cm}^2 = 0.1\ \text{Pa}\cdot\text{s}$), and Conversions (p. 2) prints `1 Pa = 1 N/mm2` (that is $1\ \text{MPa}$; $1\ \text{Pa} = 1\ \text{N/m}^2$).
