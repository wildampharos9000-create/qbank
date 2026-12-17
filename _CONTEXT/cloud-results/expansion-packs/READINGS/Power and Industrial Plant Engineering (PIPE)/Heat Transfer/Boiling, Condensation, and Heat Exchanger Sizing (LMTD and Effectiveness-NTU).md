---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Heat exchangers"
subtopic:
  - "Boiling & condensation"
  - "Types & configuration"
  - "LMTD & effectiveness"
  - "Sizing & performance"
board-subject: PIPE
semester: 3rd Year - 1st Semester
status: unread
needs:
  - "[[Forced and Natural Convection Correlations]]"
  - "[[Thermal Radiation, Blackbody Laws, and View Factor Enclosures]]"
  - "[[Properties of Pure Compressible Substances]]"
concepts:
  - Excess temperature and the four regimes of Nukiyama's pool boiling curve
  - Critical heat flux (burnout), Leidenfrost point, and heat-flux-controlled vs. temperature-controlled heating
  - Rohsenow nucleate boiling correlation, Zuber critical heat flux, and simplified water boiling correlations
  - Flow boiling regimes inside heated tubes and saturated vs. subcooled boiling
  - Filmwise vs. dropwise condensation and why noncondensable gases degrade condenser performance
  - Nusselt laminar film condensation on vertical plates, horizontal cylinders, and N-tier tube banks
  - Shell-and-tube, double-pipe, plate, and compact heat exchanger geometries and baffle function
  - Overall heat transfer coefficient U_i and U_o, five-resistance cylindrical networks, and fouling factors
  - Energy balances on hot and cold streams and heat capacity rates C_h and C_c
  - Log Mean Temperature Difference (LMTD), parallel flow vs. counterflow, temperature cross, and AMTD approximation
  - Multipass and cross-flow correction factor F (P and R parameters) and F = 1 for phase change
  - Effectiveness-NTU method (C_min, c, Q_max, NTU, epsilon) for sizing and rating problems
sources:
  - "Holman, Heat Transfer, 10th ed. (2009), Ch. 9 Condensation and Boiling Heat Transfer (pp. 487-513; PDF pp. 512-538)"
  - "Holman, Heat Transfer, 10th ed. (2009), Ch. 10 Heat Exchangers (pp. 521-568; PDF pp. 546-593)"
  - "Çengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 16 Heat Exchangers (pp. 716-753; PDF pp. 721-758)"
  - "Capote and Mandawe, Industrial Plant Engineering, Ch. 1 Heat Transfer (pp. I-5 to I-11)"
  - "ALCO Philippine ME Board Problems, Heat Transfer Nos. 6, 12-14 (pp. 240, 244-245)"
  - "PIPE Reviewer Day 8: Heat Transfer (pp. 1-10)"
tags:
  - heat-transfer
  - boiling
  - condensation
  - heat-exchangers
  - lmtd
  - effectiveness-ntu
  - pipe
  - reading-pack
---

# Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)

> [!abstract] Overview
> Single-phase convection moves heat by warming or cooling a fluid as it sweeps past a solid wall. When a fluid changes phase at the wall, latent heat $h_{fg}$ enters the energy balance directly, pushing film coefficients up by one to two orders of magnitude while holding the fluid near its saturation temperature $T_{\text{sat}}$. This pack develops the physics and sizing equations for boiling and condensation, then combines internal convection, external convection, fouling, and wall conduction into complete heat exchanger design and rating using both the Log Mean Temperature Difference (LMTD) method and the Effectiveness-NTU ($\varepsilon$-NTU) method.
>
> **Prerequisites:** [[Forced and Natural Convection Correlations]] (single-phase film coefficients $h_i$ and $h_o$, film temperature, internal vs. external correlations, single-stream axial LMTD), [[Thermal Radiation, Blackbody Laws, and View Factor Enclosures]] (radiation heat transfer at high wall temperatures, relevant in film boiling), and [[Properties of Pure Compressible Substances]] (saturation temperature $T_{\text{sat}}(P)$, latent heat of vaporization $h_{fg}$, saturated liquid and vapor properties $\rho_f$, $\rho_g$, $\mu_f$, $c_{pf}$).
>
> **How to read this pack:** Read Sections 1 and 2 to see how phase-change coefficients behave and why geometry (vertical plate vs. horizontal tube bank) controls condensate drainage. Move to Section 3 for the five-resistance circuit that defines $U$, then study Sections 4 and 5 together: LMTD handles sizing when all four terminal temperatures are known or found from an energy balance, while $\varepsilon$-NTU handles rating when outlet temperatures are unknown. Work the folded self-checks in Section 6 before reviewing the under-3-minute solving guide and appendices.

## 1. Boiling regimes and correlations

When a liquid touches a solid surface heated above its saturation temperature $T_{\text{sat}}$, vapor bubbles form at microscopic cavities on the wall, detach, and stir the surrounding liquid. Because every kilogram of liquid that vaporizes absorbs the latent heat of vaporization $h_{fg}$ (roughly $2257\ \text{kJ/kg}$ for water at $1\ \text{atm}$, from [[Properties of Pure Compressible Substances]]), boiling transfers far more heat per square meter than single-phase convection at the same temperature difference.

Boiling is classified along two axes. By fluid motion, **pool boiling** occurs when a submerged surface heats a quiescent pool of liquid so motion comes only from buoyancy and bubble agitation, whereas **flow boiling** occurs when a pump forces liquid through a heated pipe or channel. By bulk liquid temperature, **subcooled (local) boiling** occurs when $T_{\text{bulk}} < T_{\text{sat}}$ so bubbles collapse shortly after leaving the wall, whereas **saturated (bulk) boiling** occurs when $T_{\text{bulk}} = T_{\text{sat}}$ so bubbles rise all the way to the free surface.

> [!info] Excess temperature $\Delta T_e$
> Boiling heat flux is governed not by the bulk liquid temperature, but by the **excess temperature** (wall superheat) above saturation:
> $$\Delta T_e = T_s - T_{\text{sat}}$$
> where $T_s$ is the heated surface temperature and $T_{\text{sat}}$ is the saturation temperature at the local system pressure.

### Nukiyama's pool boiling curve and burnout

In 1934, Shiro Nukiyama electrically heated a platinum wire submerged in saturated water at atmospheric pressure and mapped surface heat flux $q''_s$ against $\Delta T_e$. His log-log plot splits into four distinct physical regimes.

![[ht-boil-01-boiling-curve.webp|480]]
*Figure 1. Nukiyama pool boiling curve for water at $1\ \text{atm}$ ($T_{\text{sat}} = 100^\circ\text{C}$), showing the four boiling regimes, the onset of nucleate boiling (ONB), critical heat flux (Point C), Leidenfrost point (Point D), and the horizontal burnout jump under heat-flux-controlled heating.*

1. **Free convection boiling ($\Delta T_e \lesssim 5^\circ\text{C}$ for water at $1\ \text{atm}$):** The wall is slightly superheated, but bubbles do not yet form. Superheated liquid rises by buoyancy to the free surface and evaporates there. Standard natural convection correlations from [[Forced and Natural Convection Correlations]] apply, with $q''_s \propto \Delta T_e^{4/3}$ in turbulent free convection.
2. **Nucleate boiling ($5^\circ\text{C} \lesssim \Delta T_e \lesssim 30^\circ\text{C}$):** At the onset of nucleate boiling (ONB), isolated vapor bubbles nucleate at wall cavities, grow, and detach. As $\Delta T_e$ rises, bubbles merge into continuous vapor jets and columns. Liquid rushing back to fill the space left by departing bubbles creates intense micro-convection right at the wall. Heat flux climbs steeply ($q''_s \propto \Delta T_e^3$ to $\Delta T_e^4$), reaching a peak at **Point C**, the **Critical Heat Flux (CHF)** or **burnout point** ($q''_{\max} \approx 1.1\text{ to }1.3\ \text{MW/m}^2$ for water at $1\ \text{atm}$). Almost all industrial boilers and evaporators operate in the nucleate boiling regime because it delivers high heat flux at low, safe wall temperatures.
3. **Transition boiling ($30^\circ\text{C} \lesssim \Delta T_e \lesssim 120^\circ\text{C}$):** Beyond Point C, vapor forms so fast that adjacent columns coalesce into unstable patches of insulating vapor blanket on the wall. Because vapor thermal conductivity $k_g$ is roughly $20\text{ to }30$ times smaller than liquid $k_f$, increasing $\Delta T_e$ actually *reduces* heat flux. This negative-slope region can only be observed under temperature-controlled heating (such as condensing steam on the opposite side of a wall).
4. **Film boiling ($\Delta T_e \gtrsim 120^\circ\text{C}$):** At **Point D**, the **Leidenfrost point** ($q''_{\min} \approx 19\ \text{kW/m}^2$ for water at $1\ \text{atm}$), a continuous, stable vapor blanket completely separates the liquid from the wall. Heat crosses this vapor layer by conduction and, as $T_s$ climbs past several hundred degrees Celsius, by thermal radiation (evaluated using the Stefan-Boltzmann law from [[Thermal Radiation, Blackbody Laws, and View Factor Enclosures]]).

> [!tip] Quick fact: Why Point C is called the burnout point
> In an electrical heater or nuclear fuel rod, heat flux $q''_s$ is the independent control variable. If you push $q''_s$ even slightly above $q''_{\max}$ at Point C, the unstable transition region cannot support that flux. The surface temperature jumps horizontally across Figure 1 to the film boiling curve at $\Delta T_e > 1000^\circ\text{C}$, often exceeding the melting point of steel, copper, or Nichrome and destroying the heater.

### Pool boiling correlations

For general liquids and surface finishes in the nucleate boiling regime, the **Rohsenow correlation** relates heat flux to wall superheat using fluid properties evaluated at $T_{\text{sat}}$:

$$q''_{\text{nucleate}} = \mu_f h_{fg} \left[\frac{g(\rho_f - \rho_g)}{\sigma}\right]^{1/2} \left[\frac{c_{pf}(T_s - T_{\text{sat}})}{C_{sf} h_{fg} Pr_f^n}\right]^3$$

Here $\sigma$ is the liquid-vapor surface tension ($\text{N/m}$), $C_{sf}$ is an empirical surface-fluid constant ($0.0130$ for water on mechanically polished stainless steel, $0.0060$ for water on scored copper, $0.0132$ for water on ground stainless steel), and $n = 1.0$ for water ($n = 1.7$ for other fluids). Note the cubic dependence on $\Delta T_e$: doubling $\Delta T_e$ multiplies $q''$ by $8$, and the correlation is sensitive to $C_{sf}$ because surface roughness alters cavity nucleation. Errors of $\pm 100\%$ in predicted $q''$ (or $\pm 25\%$ in $\Delta T_e$) are normal in boiling work.

For **water boiling at atmospheric pressure** ($p_1 = 0.101325\ \text{MPa}$), Holman summarizes simplified power-law equations of the form $h = C (\Delta T_e)^m$ that avoid evaluating surface tension:

| Surface geometry | Heat flux range ($\text{kW/m}^2$) | Simplified $h$ at $1\ \text{atm}$ ($\text{W/m}^2\cdot{}^\circ\text{C}$) |
| :--- | :--- | :--- |
| Horizontal surface | $q'' < 16$ | $h = 1042\,(\Delta T_e)^{1/3}$ |
| Horizontal surface | $16 < q'' < 240$ | $h = 5.56\,(\Delta T_e)^3$ |
| Vertical surface | $q'' < 3$ | $h = 537\,(\Delta T_e)^{1/7}$ |
| Vertical surface | $3 < q'' < 63$ | $h = 7.96\,(\Delta T_e)^3$ |

At elevated or reduced pressure $p$, adjust the $1\ \text{atm}$ coefficient using:

$$h_p = h_1 \left(\frac{p}{p_1}\right)^{0.4}$$

To check safety against burnout on a large horizontal surface, the **Zuber correlation** estimates the critical heat flux independently of surface finish (since burnout is controlled by hydrodynamic vapor-column instability, not wall cavities):

$$q''_{\max} = C_{cr} h_{fg} \left[\sigma g \rho_g^2 (\rho_f - \rho_g)\right]^{1/4}$$

where $C_{cr} = 0.131$ for a large flat horizontal plate ($0.149$ in some references, and Holman uses $\pi/24 \approx 0.131$ in his equivalent form with a weak density-ratio factor).

### Flow boiling inside heated tubes

When liquid is pumped through a heated boiler tube, the flow passes through a sequence of two-phase patterns as vapor quality $x$ rises from $0$ to $1$: bubbly flow, slug flow, annular flow (a thin liquid film on the wall with a fast vapor core), and finally mist flow after **dryout** of the wall film. Heat transfer peaks in annular flow and drops sharply at dryout. Dryout is therefore the flow-boiling counterpart of CHF.

For saturated **water boiling inside smooth vertical or horizontal tubes** at moderate pressure ($0.5\text{ to }14\ \text{MPa}$), Holman recommends the simplified local correlation:

$$h = 2.54\,(\Delta T_e)^3\,e^{p / 1.551}$$

where $h$ is in $\text{W/m}^2\cdot{}^\circ\text{C}$, $\Delta T_e$ is in $^\circ\text{C}$, and $p$ is the absolute pressure in $\text{MPa}$.

> [!example] Example 1: Pool boiling of water in a stainless-steel pan at atmospheric and elevated pressure
> Water boils at atmospheric pressure ($0.101325\ \text{MPa}$) in a mechanically polished stainless-steel pan whose bottom surface is maintained at $108^\circ\text{C}$. (a) Estimate the boiling heat transfer coefficient and heat flux using the simplified water correlation. (b) If the pan is pressurized to $0.17\ \text{MPa}$ at the same excess temperature $\Delta T_e = 8^\circ\text{C}$, find the new heat transfer coefficient and percentage increase in heat flux. *(Adapted from Holman, 10th ed., Ex. 9-5)*
>
> **Given:** $T_{\text{sat}} = 100^\circ\text{C}$ at $p_1 = 0.101325\ \text{MPa}$; $T_s = 108^\circ\text{C}$; $p_2 = 0.17\ \text{MPa}$.
>
> **Step 1. Compute excess temperature and select the simplified correlation.**
> $$\Delta T_e = T_s - T_{\text{sat}} = 108^\circ\text{C} - 100^\circ\text{C} = 8^\circ\text{C}$$
> Try the horizontal nucleate-boiling range ($16 < q'' < 240\ \text{kW/m}^2$):
> $$h_1 = 5.56\,(\Delta T_e)^3 = 5.56\,(8)^3 = 2846.7\ \text{W/m}^2\cdot{}^\circ\text{C}$$
>
> **Step 2. Compute heat flux and verify the range.**
> $$q''_1 = h_1 \Delta T_e = (2846.7\ \text{W/m}^2\cdot{}^\circ\text{C})(8^\circ\text{C}) = 22{,}774\ \text{W/m}^2 = 22.77\ \text{kW/m}^2$$
> Since $16 < 22.77 < 240\ \text{kW/m}^2$, the nucleate-boiling correlation is valid.
>
> **Step 3. Apply the pressure correction to $p_2 = 0.17\ \text{MPa}$.**
> $$h_p = h_1 \left(\frac{p_2}{p_1}\right)^{0.4} = (2846.7\ \text{W/m}^2\cdot{}^\circ\text{C}) \left(\frac{0.17\ \text{MPa}}{0.101325\ \text{MPa}}\right)^{0.4} = 3501.4\ \text{W/m}^2\cdot{}^\circ\text{C}$$
> $$q''_2 = h_p \Delta T_e = (3501.4\ \text{W/m}^2\cdot{}^\circ\text{C})(8^\circ\text{C}) = 28.01\ \text{kW/m}^2$$
> $$\text{Increase} = \frac{3501.4 - 2846.7}{2846.7} \times 100\% = 23.0\%$$
> *(Note: Using $p_1 = 0.101\ \text{MPa}$ as rounded in Holman gives $h_p = 3506\ \text{W/m}^2\cdot{}^\circ\text{C}$ and $+23.2\%$. Cross-checking with the Rohsenow correlation at $C_{sf} = 0.013$ gives $q'' \approx 72.1\ \text{kW/m}^2$. That spread is typical for nucleate boiling correlations.)*
>
> > [!success] Answer
> > (a) $h_1 = 2847\ \text{W/m}^2\cdot{}^\circ\text{C}$, $q''_1 = 22.8\ \text{kW/m}^2$.
> > (b) At $0.17\ \text{MPa}$, $h_p = 3501\ \text{W/m}^2\cdot{}^\circ\text{C}$ and $q''_2 = 28.0\ \text{kW/m}^2$ (a $23.0\%$ increase).

> [!example] Example 2: Flow boiling inside a tube at 5 atm and Zuber burnout check
> Water at $5\ \text{atm}$ ($0.5066\ \text{MPa}$) flows inside a smooth tube of inside diameter $D = 2.54\ \text{cm}$ and length $L = 1.0\ \text{m}$. The inner wall temperature is maintained $10^\circ\text{C}$ above saturation ($\Delta T_e = 10^\circ\text{C}$). (a) Calculate the boiling heat transfer coefficient and heat transfer rate per meter of tube. (b) For reference, compute the Zuber critical heat flux for water pool boiling on a large horizontal plate at $1\ \text{atm}$ ($\rho_f = 957.9\ \text{kg/m}^3$, $\rho_g = 0.598\ \text{kg/m}^3$, $h_{fg} = 2257\ \text{kJ/kg}$, $\sigma = 0.0589\ \text{N/m}$). *(Part (a) adapted from Holman, 10th ed., Ex. 9-4)*
>
> **Step 1. Compute the local flow-boiling coefficient.**
> $$h = 2.54\,(\Delta T_e)^3\,e^{p / 1.551} = 2.54\,(10)^3\,e^{0.5066 / 1.551} = (2540)(1.3863) = 3521.2\ \text{W/m}^2\cdot{}^\circ\text{C}$$
>
> **Step 2. Compute the tube surface area and heat transfer rate.**
> $$A_s = \pi D L = \pi (0.0254\ \text{m})(1.0\ \text{m}) = 0.07980\ \text{m}^2$$
> $$\dot Q = h A_s \Delta T_e = (3521.2\ \text{W/m}^2\cdot{}^\circ\text{C})(0.07980\ \text{m}^2)(10^\circ\text{C}) = 2809.8\ \text{W} \approx 2.81\ \text{kW}$$
>
> **Step 3. Evaluate Zuber critical heat flux for water at $1\ \text{atm}$.**
> $$q''_{\max} = 0.131\,h_{fg}\left[\sigma g \rho_g^2 (\rho_f - \rho_g)\right]^{1/4}$$
> $$\sigma g \rho_g^2 (\rho_f - \rho_g) = (0.0589\ \text{N/m})(9.81\ \text{m/s}^2)(0.598\ \text{kg/m}^3)^2(957.9 - 0.598\ \text{kg/m}^3) = 197.81\ \text{kg}^4/(\text{m}^4\cdot\text{s}^8)$$
> $$q''_{\max} = 0.131\,(2.257 \times 10^6\ \text{J/kg})(197.81)^{1/4} = (2.9567 \times 10^5)(3.7503) = 1.109 \times 10^6\ \text{W/m}^2 = 1.11\ \text{MW/m}^2$$
>
> > [!success] Answer
> > (a) $h = 3521\ \text{W/m}^2\cdot{}^\circ\text{C}$ and $\dot Q = 2.81\ \text{kW}$ per meter of tube.
> > (b) Zuber critical heat flux at $1\ \text{atm}$ is $q''_{\max} = 1.11\ \text{MW/m}^2$.

## 2. Filmwise and dropwise condensation

Condensation occurs whenever a vapor contacts a surface whose temperature $T_s$ lies below $T_{\text{sat}}$ at the vapor pressure. Two distinct modes exist:

In **filmwise condensation**, the condensate wets the surface and spreads into a continuous liquid film that drains downward under gravity. All latent heat released at the liquid-vapor interface must conduct across this liquid film to reach the wall. Because the film thickens in the flow direction, thermal resistance grows downward and local $h_x$ drops. Clean metal surfaces almost always condense filmwise, so condenser designs are conservatively based on filmwise correlations.

In **dropwise condensation**, a non-wetting (hydrophobic) surface causes condensate to bead into discrete droplets that roll off quickly and expose bare metal directly to the vapor. Heat transfer coefficients are **$5$ to $10$ times higher** than in filmwise condensation. However, surface coatings wash away or oxidize over time, so industrial condensers rarely rely on sustained dropwise condensation.

> [!tip] Quick fact: Noncondensable gases ruin condenser performance
> Even $1\%$ air by mass mixed into condensing steam can cut the condensation heat transfer coefficient by more than $50\%$. As steam condenses at the liquid surface, noncondensable air accumulates in a stagnant blanket right next to the film, forcing incoming steam to diffuse through air and lowering the partial pressure (and local $T_{\text{sat}}$) of the steam. This is why steam surface condensers run continuous air ejectors or vacuum pumps.

### Nusselt laminar film condensation analysis

In 1916, Wilhelm Nusselt modeled laminar film condensation on an isothermal vertical plate of height $L$ by balancing gravity against viscous shear inside the film and equating conduction across the film ($k_f / \delta$) to the latent heat released by the growing condensate mass flow rate.

![[ht-boil-02-film-condensation.webp|480]]
*Figure 2. (a) Nusselt laminar film condensation on a cold vertical plate, where film thickness grows downward as $\delta(x) \propto x^{1/4}$. (b) Condensation on a vertical tier of $N$ horizontal tubes, where condensate dripping from upper tubes thickens the film on lower tubes and reduces the bank-average coefficient by $N^{-1/4}$.*

Because the film thickness grows as $\delta(x) \propto x^{1/4}$, the local coefficient $h_x = k_f / \delta(x)$ falls as $x^{-1/4}$, and the plate-average coefficient $\bar h$ equals $\frac{4}{3} h_L$. Evaluating liquid properties ($\rho_f$, $\mu_f$, $k_f$) at the film temperature $T_f = (T_s + T_{\text{sat}})/2$ and $h_{fg}$ at $T_{\text{sat}}$ gives the Nusselt equations:

> [!info] Nusselt laminar film condensation correlations
> **Vertical plate or vertical cylinder of height $L$** (laminar film, $Re_f < 1800$):
> $$\bar h_{\text{vert}} = 0.943 \left[\frac{\rho_f(\rho_f - \rho_g) g h_{fg} k_f^3}{\mu_f L (T_{\text{sat}} - T_s)}\right]^{1/4}$$
> **Single horizontal cylinder of outer diameter $D$:**
> $$\bar h_{\text{horiz,1}} = 0.729 \left[\frac{\rho_f(\rho_f - \rho_g) g h_{fg} k_f^3}{\mu_f D (T_{\text{sat}} - T_s)}\right]^{1/4}$$
> **Vertical tier of $N$ horizontal tubes** (each of outer diameter $D$):
> $$\bar h_{\text{horiz},N} = 0.729 \left[\frac{\rho_f(\rho_f - \rho_g) g h_{fg} k_f^3}{\mu_f (N D) (T_{\text{sat}} - T_s)}\right]^{1/4} = \frac{\bar h_{\text{horiz},1}}{N^{1/4}}$$
> *(When $\rho_f \gg \rho_g$, as for low-pressure steam, $\rho_f(\rho_f - \rho_g)$ simplifies to $\rho_f^2$. To include condensate subcooling, replace $h_{fg}$ with the modified latent heat $h'_{fg} = h_{fg} + 0.68\,c_{pf}(T_{\text{sat}} - T_s)$. For wavy laminar films on vertical surfaces, McAdams replaces $0.943$ with $1.13$, roughly $20\%$ higher; Holman uses $0.943$ as the textbook baseline for pure Nusselt theory.)*

Notice why power-plant condensers mount tubes **horizontally** rather than vertically. Comparing the two formulas for the same tube of length $L$ and diameter $D$ gives:

$$\frac{\bar h_{\text{horiz},1}}{\bar h_{\text{vert}}} = \frac{0.729}{0.943}\left(\frac{L}{D}\right)^{1/4} = 0.773\left(\frac{L}{D}\right)^{1/4}$$

For a typical $2.5\ \text{cm}$ condenser tube that is $3\ \text{m}$ long ($L/D = 120$), $(120)^{1/4} = 3.31$, so horizontal orientation gives $2.56$ times the heat transfer coefficient of a vertical tube because condensate drains off after traveling only $\pi D / 2$ instead of building up along the entire $3\ \text{m}$ length.

### Condensate Reynolds number and turbulent films

To verify whether a vertical condensate film stays laminar, check the **film Reynolds number** at the bottom of the plate:

$$Re_f = \frac{4 \dot m}{\mu_f P}$$

where $\dot m = \dot Q / h_{fg}$ is the total condensate mass flow rate ($\text{kg/s}$) and $P$ is the wetted perimeter ($W$ for a flat plate of width $W$, $\pi D$ for a vertical cylinder, $2L$ for a horizontal cylinder of length $L$). The regime thresholds are:

- $Re_f < 30$: smooth laminar film (pure Nusselt $0.943$).
- $30 < Re_f < 1800$: wavy laminar film (waves enhance mixing by roughly $20\%$ and matches McAdams's $1.13$ coefficient).
- $Re_f > 1800$: turbulent film, where heat transfer increases with film length because eddies transport heat across the thick film:

$$\bar h_{\text{turb}} = 0.0077 \left[\frac{g \rho_f (\rho_f - \rho_g) k_f^3}{\mu_f^2}\right]^{1/3} Re_f^{0.4}$$

> [!example] Example 3: Laminar film condensation of steam on a vertical plate
> A vertical square plate $30\ \text{cm}$ high and $30\ \text{cm}$ wide is exposed to saturated steam at atmospheric pressure ($T_{\text{sat}} = 100^\circ\text{C}$). The plate surface is maintained at $98^\circ\text{C}$. Calculate the heat transfer coefficient, the total heat transfer rate, and the condensate mass flow rate, and verify that the film is laminar. *(Adapted from Holman, 10th ed., Ex. 9-1)*
>
> **Given:** $L = 0.30\ \text{m}$, $W = 0.30\ \text{m}$, $T_{\text{sat}} = 100^\circ\text{C}$, $T_s = 98^\circ\text{C}$, $h_{fg} = 2255\ \text{kJ/kg}$.
>
> **Step 1. Evaluate liquid water properties at the film temperature.**
> $$T_f = \frac{T_{\text{sat}} + T_s}{2} = \frac{100 + 98}{2} = 99^\circ\text{C}$$
> At $99^\circ\text{C}$: $\rho_f = 960\ \text{kg/m}^3$, $\mu_f = 2.82 \times 10^{-4}\ \text{kg/m}\cdot\text{s}$, $k_f = 0.68\ \text{W/m}\cdot{}^\circ\text{C}$. Since $\rho_g \approx 0.6\ \text{kg/m}^3 \ll \rho_f$, use $\rho_f^2$.
>
> **Step 2. Compute $\bar h$ from Nusselt's vertical-plate equation.**
> $$\bar h = 0.943 \left[\frac{\rho_f^2 g h_{fg} k_f^3}{\mu_f L (T_{\text{sat}} - T_s)}\right]^{1/4}$$
> $$\bar h = 0.943 \left[\frac{(960)^2(9.81)(2.255 \times 10^6)(0.68)^3}{(2.82 \times 10^{-4})(0.30)(100 - 98)}\right]^{1/4} = 0.943 \left[\frac{6.410 \times 10^{12}}{1.692 \times 10^{-4}}\right]^{1/4}$$
> $$\bar h = 0.943\,(3.788 \times 10^{16})^{1/4} = 0.943\,(13{,}951.6) = 13{,}156\ \text{W/m}^2\cdot{}^\circ\text{C}$$
>
> **Step 3. Compute heat transfer rate and condensate mass flow rate.**
> $$A_s = L W = (0.30\ \text{m})(0.30\ \text{m}) = 0.090\ \text{m}^2$$
> $$\dot Q = \bar h A_s (T_{\text{sat}} - T_s) = (13{,}156\ \text{W/m}^2\cdot{}^\circ\text{C})(0.090\ \text{m}^2)(2^\circ\text{C}) = 2368\ \text{W}$$
> $$\dot m = \frac{\dot Q}{h_{fg}} = \frac{2368\ \text{J/s}}{2.255 \times 10^6\ \text{J/kg}} = 1.050 \times 10^{-3}\ \text{kg/s} = 3.78\ \text{kg/h}$$
>
> **Step 4. Verify the laminar film assumption.**
> $$Re_f = \frac{4 \dot m}{\mu_f W} = \frac{4\,(1.050 \times 10^{-3}\ \text{kg/s})}{(2.82 \times 10^{-4}\ \text{kg/m}\cdot\text{s})(0.30\ \text{m})} = 49.7 < 1800$$
> The film is laminar (strictly in the low-wavy laminar range; using McAdams's $1.13$ coefficient and $h'_{fg} = 2260.7\ \text{kJ/kg}$ would give $15{,}775\ \text{W/m}^2\cdot{}^\circ\text{C}$).
>
> > [!success] Answer
> > $\bar h = 13{,}156\ \text{W/m}^2\cdot{}^\circ\text{C}$, $\dot Q = 2.37\ \text{kW}$, $\dot m = 3.78\ \text{kg/h}$, and $Re_f = 49.7$ (laminar).

> [!example] Example 4: Steam condensation on a 10-by-10 horizontal tube bank
> One hundred horizontal condenser tubes of outer diameter $D = 1.27\ \text{cm}$ are arranged in a square array ($10$ vertical tiers of $10$ tubes each) and exposed to saturated steam at $1\ \text{atm}$ ($T_{\text{sat}} = 100^\circ\text{C}$). If the outer tube wall is held at $98^\circ\text{C}$, find the average heat transfer coefficient, the heat transfer per meter of tube bank length, and the steam condensation rate per meter of length. *(Adapted from Holman, 10th ed., Ex. 9-2)*
>
> **Given:** $N = 10$ vertical tiers, $n_{\text{total}} = 100$ tubes, $D = 0.0127\ \text{m}$, same film properties at $99^\circ\text{C}$ as Example 3.
>
> **Step 1. Compute the single-tube coefficient and apply the $N$-tier factor.**
> $$\bar h_1 = 0.729 \left[\frac{(960)^2(9.81)(2.255 \times 10^6)(0.68)^3}{(2.82 \times 10^{-4})(0.0127)(2)}\right]^{1/4} = 22{,}299\ \text{W/m}^2\cdot{}^\circ\text{C}$$
> $$\bar h_{10} = \frac{\bar h_1}{N^{1/4}} = \frac{22{,}299\ \text{W/m}^2\cdot{}^\circ\text{C}}{10^{1/4}} = \frac{22{,}299}{1.7783} = 12{,}540\ \text{W/m}^2\cdot{}^\circ\text{C}$$
>
> **Step 2. Compute total surface area and heat transfer per meter of bank length.**
> $$\frac{A_s}{L} = n_{\text{total}}\,\pi D = (100)\,\pi\,(0.0127\ \text{m}) = 3.990\ \text{m}^2/\text{m}$$
> $$\frac{\dot Q}{L} = \bar h_{10} \left(\frac{A_s}{L}\right) (T_{\text{sat}} - T_s) = (12{,}540)(3.990)(2) = 100{,}060\ \text{W/m} = 100.1\ \text{kW/m}$$
>
> **Step 3. Compute the condensation rate per meter of bank length.**
> $$\frac{\dot m}{L} = \frac{\dot Q / L}{h_{fg}} = \frac{100{,}060\ \text{J/(s}\cdot\text{m)}}{2.255 \times 10^6\ \text{J/kg}} = 0.04437\ \text{kg/(s}\cdot\text{m)} = 159.7\ \text{kg/(h}\cdot\text{m)}$$
>
> > [!success] Answer
> > $\bar h_{10} = 12{,}540\ \text{W/m}^2\cdot{}^\circ\text{C}$, $\dot Q / L = 100.1\ \text{kW/m}$, and $\dot m / L = 159.7\ \text{kg/(h}\cdot\text{m)}$.

## 3. Heat exchanger hardware and overall heat transfer coefficient

A **heat exchanger** transfers thermal energy between two or more fluid streams at different temperatures without letting them mix (in indirect-contact or **recuperative** designs) or by alternating them through a solid storage matrix (**regenerative** designs, such as rotary air preheaters in power plants).

### Common hardware configurations

- A **double-pipe (concentric tube)** unit places one fluid inside the inner pipe and the other in the outer annulus. Easy to run in pure **parallel flow** (both fluids enter at the same end) or pure **counterflow** (fluids enter at opposite ends). Practical for small heat transfer areas ($A_s \lesssim 20\ \text{m}^2$).
- A **shell-and-tube** unit encloses a bundle of parallel tubes inside a cylindrical shell and is the workhorse of power and chemical plants. Transverse **baffles** support the tubes against vibration and force the shell-side fluid to weave back and forth across the tube bundle in cross-flow. That cross-flow raises the shell-side coefficient $h_o$ at the cost of higher pressure drop. Exchangers are labeled by pass count, such as **1-2** (one shell pass, two tube passes) or **2-4** (two shell passes, four tube passes).
- A **cross-flow** unit routes the two streams perpendicular to each other. In an **unmixed** stream (finned car radiator tubes), fins prevent fluid from mixing laterally so temperature varies across the face; in a **mixed** stream (open air over bare tubes), fluid mixes freely transverse to flow.
- A **plate-and-frame** unit clamps corrugated thin plates in a frame to provide high turbulence, easy disassembly for cleaning, and very high surface-area density $\beta = A_s / V$. An exchanger with $\beta \ge 700\ \text{m}^2/\text{m}^3$ (such as an automotive radiator or aircraft intercooler) is classified as a **compact heat exchanger**.

![[ht-boil-03-hx-types-and-resistance.webp|480]]
*Figure 3. (a) Schematic of a 1-shell-pass, 2-tube-pass shell-and-tube heat exchanger with transverse baffles. (b) Series five-resistance radial thermal network from inner fluid $T_i$ to outer fluid $T_o$ across convection films, fouling layers, and the tube wall.*

### Overall heat transfer coefficient $U$ and fouling

Heat flowing from the hot fluid to the cold fluid across a cylindrical tube of length $L$, inside diameter $D_i$, outside diameter $D_o$, and wall conductivity $k$ crosses five thermal resistances in series (Figure 3b):

$$R_{\text{total}} = \frac{1}{U A_s} = \frac{1}{U_i A_i} = \frac{1}{U_o A_o} = \frac{1}{h_i A_i} + \frac{R''_{f,i}}{A_i} + \frac{\ln(D_o / D_i)}{2\pi k L} + \frac{R''_{f,o}}{A_o} + \frac{1}{h_o A_o}$$

where $A_i = \pi D_i L$ and $A_o = \pi D_o L$. Because $A_i \ne A_o$, the numerical value of $U$ depends on which reference area you choose, while the product $U A_s$ is invariant:

$$U_i A_i = U_o A_o = \frac{1}{R_{\text{total}}}$$

When the tube wall is thin ($D_i \approx D_o \implies A_i \approx A_o \approx A_s$) and made of high-conductivity metal ($k$ large so $R_w \approx 0$), the equation simplifies to the clean-wall or fouled-wall area-basis form:

$$\frac{1}{U} \approx \frac{1}{h_i} + R''_{f,i} + R''_{f,o} + \frac{1}{h_o}$$

> [!tip] Quick fact: The controlling resistance rule
> Because resistances add in series, the **smallest** convection coefficient produces the **largest** thermal resistance ($1/h$) and controls $U$. In a gas-to-liquid heat exchanger (such as an economizer or car radiator), $h_{\text{gas}} \approx 50\ \text{W/m}^2\cdot{}^\circ\text{C}$ while $h_{\text{water}} \approx 5000\ \text{W/m}^2\cdot{}^\circ\text{C}$, so $U \approx h_{\text{gas}}$. Always put fins on the **gas (low-$h$) side**, never on the liquid or condensing-steam side.

Over weeks or months of operation, mineral scale, rust, algae, or soot deposits on tube walls. This **fouling** adds a thermal resistance per unit area called the **fouling factor** $R''_f$ ($\text{m}^2\cdot{}^\circ\text{C/W}$). Typical TEMA values range from $0.0001\ \text{m}^2\cdot{}^\circ\text{C/W}$ for distilled water or clean steam, $0.0002\text{ to }0.0004$ for treated boiler feedwater or river water, $0.0005\text{ to }0.0009$ for engine oil and fuel oil, up to $0.002$ for diesel exhaust gases. Fouling is highest at low velocities and high wall temperatures; engineers therefore route the dirtier fluid through the **tube side** where mechanical brushes or rods can clean straight bores.

| Fluid combination | Typical $U$ ($\text{W/m}^2\cdot{}^\circ\text{C}$) | Controlling side |
| :--- | :--- | :--- |
| Water-to-water | $850 - 1700$ | Both sides comparable |
| Water-to-oil | $100 - 350$ | Oil side |
| Steam condenser (water in tubes) | $1000 - 6000$ | Water side + fouling |
| Steam-to-light fuel oil | $200 - 400$ | Oil side |
| Water-to-air in finned tubes (air-side area) | $25 - 60$ | Air side |
| Gas-to-gas (recuperator) | $10 - 40$ | Both gas sides |

> [!example] Example 5: Overall heat transfer coefficient $U_i$ and $U_o$ with fouling
> A double-pipe heat exchanger is built from a stainless-steel inner tube ($k = 15.1\ \text{W/m}\cdot{}^\circ\text{C}$) with inside diameter $D_i = 1.5\ \text{cm}$ and outside diameter $D_o = 1.9\ \text{cm}$. The convection coefficients are $h_i = 800\ \text{W/m}^2\cdot{}^\circ\text{C}$ inside and $h_o = 1200\ \text{W/m}^2\cdot{}^\circ\text{C}$ outside. Fouling factors are $R''_{f,i} = 0.0004\ \text{m}^2\cdot{}^\circ\text{C/W}$ on the tube side and $R''_{f,o} = 0.0001\ \text{m}^2\cdot{}^\circ\text{C/W}$ on the shell side. Determine (a) the total thermal resistance per meter of tube length, and (b) the overall heat transfer coefficients $U_i$ and $U_o$ based on the inner and outer surfaces. *(Adapted from Çengel, 2nd ed., Ex. 16-2)*
>
> **Step 1. Compute inner and outer surface areas per unit length ($L = 1.0\ \text{m}$).**
> $$A_i = \pi D_i L = \pi (0.015\ \text{m})(1.0\ \text{m}) = 0.04712\ \text{m}^2$$
> $$A_o = \pi D_o L = \pi (0.019\ \text{m})(1.0\ \text{m}) = 0.05969\ \text{m}^2$$
>
> **Step 2. Evaluate all five series resistances.**
> $$R_i = \frac{1}{h_i A_i} = \frac{1}{(800)(0.04712)} = 0.02653\ ^\circ\text{C/W}$$
> $$R_{f,i} = \frac{R''_{f,i}}{A_i} = \frac{0.0004}{0.04712} = 0.00849\ ^\circ\text{C/W}$$
> $$R_w = \frac{\ln(D_o / D_i)}{2\pi k L} = \frac{\ln(1.9 / 1.5)}{2\pi (15.1)(1.0)} = 0.00249\ ^\circ\text{C/W}$$
> $$R_{f,o} = \frac{R''_{f,o}}{A_o} = \frac{0.0001}{0.05969} = 0.00168\ ^\circ\text{C/W}$$
> $$R_o = \frac{1}{h_o A_o} = \frac{1}{(1200)(0.05969)} = 0.01396\ ^\circ\text{C/W}$$
> $$R_{\text{total}} = 0.02653 + 0.00849 + 0.00249 + 0.00168 + 0.01396 = 0.05314\ ^\circ\text{C/W}$$
>
> **Step 3. Compute $U_i$ and $U_o$.**
> $$U_i = \frac{1}{R_{\text{total}} A_i} = \frac{1}{(0.05314\ ^\circ\text{C/W})(0.04712\ \text{m}^2)} = 399.3\ \text{W/m}^2\cdot{}^\circ\text{C}$$
> $$U_o = \frac{1}{R_{\text{total}} A_o} = \frac{1}{(0.05314\ ^\circ\text{C/W})(0.05969\ \text{m}^2)} = 315.3\ \text{W/m}^2\cdot{}^\circ\text{C}$$
> *(Check: $U_i A_i = (399.3)(0.04712) = 18.82\ \text{W/}^\circ\text{C}$ and $U_o A_o = (315.3)(0.05969) = 18.82\ \text{W/}^\circ\text{C}$. Without fouling, $U_{i,\text{clean}} = 493.8\ \text{W/m}^2\cdot{}^\circ\text{C}$, so fouling cut capacity by $19.1\%$.)*
>
> > [!success] Answer
> > (a) $R_{\text{total}} = 0.0531\ ^\circ\text{C/W}$ per meter of tube.
> > (b) $U_i = 399\ \text{W/m}^2\cdot{}^\circ\text{C}$ and $U_o = 315\ \text{W/m}^2\cdot{}^\circ\text{C}$.

## 4. Energy balances and the Log Mean Temperature Difference (LMTD) method

Every heat exchanger analysis starts with two equations: the **first-law energy balance** (heat lost by the hot stream equals heat gained by the cold stream in a well-insulated shell) and the **heat transfer rate equation**.

### Energy balances and heat capacity rates

For single-phase streams with constant specific heats $c_{ph}$ and $c_{pc}$:

$$\dot Q = \dot m_h c_{ph} (T_{h,i} - T_{h,o}) = C_h (T_{h,i} - T_{h,o})$$

$$\dot Q = \dot m_c c_{pc} (T_{c,o} - T_{c,i}) = C_c (T_{c,o} - T_{c,i})$$

where $C_h = \dot m_h c_{ph}$ and $C_c = \dot m_c c_{pc}$ are the **heat capacity rates** ($\text{W/}^\circ\text{C}$ or $\text{kW/}^\circ\text{C}$). A stream's heat capacity rate tells you how much power is needed to change its temperature by $1^\circ\text{C}$. Therefore, for a given $\dot Q$, the stream with the **smaller** heat capacity rate ($C_{\min}$) undergoes the **larger** temperature change.

When a stream condenses or boils at constant temperature, $\Delta T \to 0$ for a finite $\dot Q = \dot m h_{fg}$, which means its effective heat capacity rate is infinite ($C \to \infty$).

### Derivation and meaning of the LMTD

Because the temperature difference $\Delta T(x) = T_h(x) - T_c(x)$ decays exponentially along a double-pipe exchanger (just as in the constant-wall-temperature pipe derivation in [[Forced and Natural Convection Correlations]]), integrating $d\dot Q = U\,\Delta T\,dA_s$ from end 1 to end 2 yields the **Log Mean Temperature Difference**:

> [!info] LMTD rate equation
> $$\dot Q = U A_s \Delta T_{lm}, \qquad \Delta T_{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}$$
> End-point temperature differences depend on the flow arrangement:
> - **Parallel flow:** $\Delta T_1 = T_{h,i} - T_{c,i}$ and $\Delta T_2 = T_{h,o} - T_{c,o}$.
> - **Counterflow:** $\Delta T_1 = T_{h,i} - T_{c,o}$ and $\Delta T_2 = T_{h,o} - T_{c,i}$.
>
> **Special limit:** If $\Delta T_1 = \Delta T_2$ (which happens in a balanced counterflow exchanger where $C_h = C_c$), the formula yields $0/0$; by L'Hôpital's rule, $\Delta T_{lm} = \Delta T_1 = \Delta T_2$.

![[ht-boil-04-lmtd-profiles.webp|480]]
*Figure 4. Axial temperature profiles along normalized length $x/L$: (a) parallel flow, where $T_{c,o}$ remains below $T_{h,o}$; (b) counterflow, which produces the highest $\Delta T_{lm}$ and allows a temperature cross ($T_{c,o} > T_{h,o}$); (c) condenser ($C_h \to \infty$); (d) boiler or evaporator ($C_c \to \infty$).*

Three physical properties of $\Delta T_{lm}$ are tested constantly on board exams:

1. **Counterflow beats parallel flow for the same terminal temperatures.** For identical $T_{h,i}, T_{h,o}, T_{c,i}, T_{c,o}$, counterflow always gives a larger $\Delta T_{lm}$ and therefore requires a **smaller heat transfer area $A_s$**. Counterflow also allows a **temperature cross** ($T_{c,o} > T_{h,o}$, Figure 4b), which is physically impossible in parallel flow because the two fluids exit at the same end.
2. **Condensers and boilers have identical $\Delta T_{lm}$ in parallel flow and counterflow.** When one stream is isothermal (Figure 4c and 4d), the two end-point temperature differences are identical regardless of flow direction.
3. **AMTD vs. LMTD:** The Arithmetic Mean Temperature Difference $\Delta T_{am} = (\Delta T_1 + \Delta T_2)/2$ is always strictly **greater** than $\Delta T_{lm}$ whenever $\Delta T_1 \ne \Delta T_2$. When $\Delta T_{\max} / \Delta T_{\min} \le 1.5$ (some board reviewers use $\le 2.0$, where error is $4\%$), $\Delta T_{am}$ approximates $\Delta T_{lm}$ within about $1.5\%$. Always use $\Delta T_{lm}$ unless a problem explicitly asks for AMTD or gives a small ratio with a specific instruction.

### Multipass and cross-flow correction factor $F$

In a shell-and-tube exchanger with multiple passes or a cross-flow exchanger, the flow is a mixture of parallel flow, counterflow, and cross-flow. Rather than deriving a new mean temperature for each geometry, engineers calculate the **counterflow** LMTD ($\Delta T_{lm,\text{cf}}$) and multiply by a dimensionless **correction factor $F \le 1$**:

$$\dot Q = U A_s F \Delta T_{lm,\text{cf}}$$

The factor $F$ is read from Bowman-Mueller-Nagle charts (or analytical formulas) as a function of two dimensionless temperature ratios, where $T$ denotes shell-side fluid and $t$ denotes tube-side fluid:

$$P = \frac{t_2 - t_1}{T_1 - t_1}, \qquad R = \frac{T_1 - T_2}{t_2 - t_1} = \frac{C_{\text{tube}}}{C_{\text{shell}}}$$

Notice the limiting cases:
- For **pure counterflow**, $F = 1$.
- For **condensers and boilers** (one fluid isothermal, so either $R = 0$ or $R \to \infty$), **$F = 1$ regardless of the number of shell passes, tube passes, or cross-flow layout**.
- In practical design, engineers keep **$F \ge 0.75$** (or $\ge 0.80$). If $F$ drops below $0.75$, the curves become nearly vertical, small temperature errors cause huge area penalties, and adding another shell pass (moving from 1-2 to 2-4) is more economical.

> [!example] Example 6: Power plant steam condenser sizing
> Steam condenses at $30^\circ\text{C}$ ($h_{fg} = 2431\ \text{kJ/kg}$) on the shell side of a power-plant condenser. Cooling water from a nearby lake enters the tubes at $14^\circ\text{C}$ and leaves at $22^\circ\text{C}$ ($c_p = 4.184\ \text{kJ/kg}\cdot{}^\circ\text{C}$). The condenser has a total heat transfer surface area of $A_s = 45\ \text{m}^2$ and an overall heat transfer coefficient of $U = 2100\ \text{W/m}^2\cdot{}^\circ\text{C}$. Determine (a) the rate of heat transfer, (b) the required mass flow rate of cooling water, and (c) the rate of steam condensation. *(Adapted from Çengel, 2nd ed., Ex. 16-3)*
>
> **Step 1. Compute end-point temperature differences and LMTD.**
> Since steam condenses isothermally at $30^\circ\text{C}$, $F = 1$ and flow direction does not affect $\Delta T_{lm}$:
> $$\Delta T_1 = 30^\circ\text{C} - 14^\circ\text{C} = 16^\circ\text{C}$$
> $$\Delta T_2 = 30^\circ\text{C} - 22^\circ\text{C} = 8^\circ\text{C}$$
> $$\Delta T_{lm} = \frac{16 - 8}{\ln(16 / 8)} = \frac{8}{\ln 2} = 11.542^\circ\text{C}$$
>
> **Step 2. Compute heat transfer rate.**
> $$\dot Q = U A_s \Delta T_{lm} = (2100\ \text{W/m}^2\cdot{}^\circ\text{C})(45\ \text{m}^2)(11.542^\circ\text{C}) = 1{,}090{,}719\ \text{W} = 1090.7\ \text{kW}$$
>
> **Step 3. Compute cooling water mass flow rate and steam condensation rate.**
> $$\dot m_w = \frac{\dot Q}{c_{pw}(T_{c,o} - T_{c,i})} = \frac{1090.7\ \text{kW}}{(4.184\ \text{kJ/kg}\cdot{}^\circ\text{C})(22 - 14^\circ\text{C})} = 32.58\ \text{kg/s}$$
> $$\dot m_s = \frac{\dot Q}{h_{fg}} = \frac{1090.7\ \text{kW}}{2431\ \text{kJ/kg}} = 0.4487\ \text{kg/s}$$
>
> > [!success] Answer
> > (a) $\dot Q = 1091\ \text{kW}$, (b) $\dot m_w = 32.6\ \text{kg/s}$, (c) $\dot m_s = 0.449\ \text{kg/s}$.

> [!example] Example 7: Counterflow double-pipe geothermal water heater sizing
> A counterflow double-pipe heat exchanger heats cold water ($c_{pc} = 4.18\ \text{kJ/kg}\cdot{}^\circ\text{C}$) at $1.2\ \text{kg/s}$ from $20^\circ\text{C}$ to $80^\circ\text{C}$ using hot geothermal water ($c_{ph} = 4.31\ \text{kJ/kg}\cdot{}^\circ\text{C}$) entering at $160^\circ\text{C}$ with a mass flow rate of $2.0\ \text{kg/s}$. The inner tube is thin-walled with diameter $D = 1.5\ \text{cm}$ and overall coefficient $U = 640\ \text{W/m}^2\cdot{}^\circ\text{C}$. Find the required tube length $L$. *(Adapted from Çengel, 2nd ed., Ex. 16-4)*
>
> **Step 1. Find heat transfer rate from the cold stream and outlet temperature of the hot stream.**
> $$\dot Q = \dot m_c c_{pc} (T_{c,o} - T_{c,i}) = (1.2\ \text{kg/s})(4.18\ \text{kJ/kg}\cdot{}^\circ\text{C})(80 - 20^\circ\text{C}) = 300.96\ \text{kW}$$
> $$T_{h,o} = T_{h,i} - \frac{\dot Q}{\dot m_h c_{ph}} = 160^\circ\text{C} - \frac{300.96\ \text{kW}}{(2.0\ \text{kg/s})(4.31\ \text{kJ/kg}\cdot{}^\circ\text{C})} = 160 - 34.91 = 125.09^\circ\text{C}$$
>
> **Step 2. Compute counterflow LMTD.**
> $$\Delta T_1 = T_{h,i} - T_{c,o} = 160 - 80 = 80.00^\circ\text{C}$$
> $$\Delta T_2 = T_{h,o} - T_{c,i} = 125.09 - 20 = 105.09^\circ\text{C}$$
> $$\Delta T_{lm} = \frac{80.00 - 105.09}{\ln(80.00 / 105.09)} = \frac{-25.09}{-0.27279} = 91.97^\circ\text{C}$$
>
> **Step 3. Solve for surface area and tube length.**
> $$A_s = \frac{\dot Q}{U \Delta T_{lm}} = \frac{300{,}960\ \text{W}}{(640\ \text{W/m}^2\cdot{}^\circ\text{C})(91.97^\circ\text{C})} = 5.113\ \text{m}^2$$
> $$L = \frac{A_s}{\pi D} = \frac{5.113\ \text{m}^2}{\pi (0.015\ \text{m})} = 108.5\ \text{m}$$
> *(Because $108.5\ \text{m}$ is too long for a single straight pipe, this duty would be folded into hairpin loops or converted into a compact shell-and-tube bundle.)*
>
> > [!success] Answer
> > Required surface area $A_s = 5.11\ \text{m}^2$ and tube length $L = 108.5\ \text{m}$.

> [!example] Example 8: Two-shell, four-tube glycerin heater with correction factor $F$ and fouling
> A 2-shell-pass, 4-tube-pass heat exchanger uses hot water inside thin-walled tubes ($D = 2\ \text{cm}$, total tube length $L = 60\ \text{m}$) entering at $80^\circ\text{C}$ and leaving at $40^\circ\text{C}$ to heat glycerin on the shell side from $20^\circ\text{C}$ to $50^\circ\text{C}$. The convection coefficients are $h_i = 160\ \text{W/m}^2\cdot{}^\circ\text{C}$ (water side) and $h_o = 25\ \text{W/m}^2\cdot{}^\circ\text{C}$ (glycerin side). Find the heat transfer rate (a) when clean and (b) after a fouling factor $R''_{f,o} = 0.0006\ \text{m}^2\cdot{}^\circ\text{C/W}$ forms on the glycerin side. *(Adapted from Çengel, 2nd ed., Ex. 16-5)*
>
> **Step 1. Compute surface area and counterflow LMTD.**
> $$A_s = \pi D L = \pi (0.02\ \text{m})(60\ \text{m}) = 3.770\ \text{m}^2$$
> $$\Delta T_1 = 80 - 50 = 30^\circ\text{C}, \qquad \Delta T_2 = 40 - 20 = 20^\circ\text{C}$$
> $$\Delta T_{lm,\text{cf}} = \frac{30 - 20}{\ln(30 / 20)} = \frac{10}{0.40547} = 24.66^\circ\text{C}$$
>
> **Step 2. Determine the correction factor $F$ for a 2-4 shell-and-tube exchanger.**
> Tube-side fluid is hot water ($t_1 = 80^\circ\text{C}$, $t_2 = 40^\circ\text{C}$); shell-side fluid is glycerin ($T_1 = 20^\circ\text{C}$, $T_2 = 50^\circ\text{C}$):
> $$P = \frac{t_2 - t_1}{T_1 - t_1} = \frac{40 - 80}{20 - 80} = \frac{-40}{-60} = 0.667$$
> $$R = \frac{T_1 - T_2}{t_2 - t_1} = \frac{20 - 50}{40 - 80} = \frac{-30}{-40} = 0.750$$
> From the 2-shell, 4-tube correction chart (verified analytically), $F = 0.911 \approx 0.91$.
>
> **Step 3. Compute clean and fouled overall coefficients and heat transfer rates.**
> $$U_{\text{clean}} = \left(\frac{1}{160} + \frac{1}{25}\right)^{-1} = (0.00625 + 0.04000)^{-1} = 21.62\ \text{W/m}^2\cdot{}^\circ\text{C}$$
> $$\dot Q_{\text{clean}} = U_{\text{clean}} A_s F \Delta T_{lm,\text{cf}} = (21.62)(3.770)(0.9113)(24.66) = 1832\ \text{W}$$
> $$U_{\text{fouled}} = \left(\frac{1}{160} + \frac{1}{25} + 0.0006\right)^{-1} = (0.04685)^{-1} = 21.34\ \text{W/m}^2\cdot{}^\circ\text{C}$$
> $$\dot Q_{\text{fouled}} = (21.34)(3.770)(0.9113)(24.66) = 1809\ \text{W}$$
> *(Notice that fouling cut $\dot Q$ by only $1.3\%$ here because the low glycerin film coefficient $1/h_o = 0.040$ already dominates total resistance.)*
>
> > [!success] Answer
> > (a) $\dot Q_{\text{clean}} = 1.83\ \text{kW}$; (b) $\dot Q_{\text{fouled}} = 1.81\ \text{kW}$ (with $F = 0.911$).

## 5. The Effectiveness-NTU ($\varepsilon$-NTU) method

The LMTD method works directly when you know all four terminal temperatures (or can find the fourth from an energy balance) and want to solve for the required area $A_s$ (**sizing problem**). Suppose instead you already have an exchanger of known geometry ($A_s$ and $U$ known) and known inlet temperatures ($T_{h,i}$ and $T_{c,i}$), and you want to predict the outlet temperatures $T_{h,o}$ and $T_{c,o}$ (**rating problem**). Trying to use LMTD forces trial-and-error iteration because $\Delta T_{lm}$ and $F$ both depend on the unknown outlets.

In 1955, Kays and London solved this directly by introducing the **Effectiveness-NTU ($\varepsilon$-NTU) method**, which eliminates outlet temperatures from the heat-transfer equation.

### Core $\varepsilon$-NTU parameters

What is the absolute maximum heat transfer rate $\dot Q_{\max}$ that *any* infinitely long counterflow exchanger could achieve between two streams entering at $T_{h,i}$ and $T_{c,i}$? The maximum temperature swing any fluid can experience is $(T_{h,i} - T_{c,i})$. Because $\dot Q = C_h \Delta T_h = C_c \Delta T_c$, the stream with the **smaller heat capacity rate $C_{\min}$** reaches that full temperature swing first and caps heat transfer:

$$\dot Q_{\max} = C_{\min}(T_{h,i} - T_{c,i}), \qquad C_{\min} = \min(C_h, C_c)$$

> [!info] Core $\varepsilon$-NTU definitions
> **Heat exchanger effectiveness $\varepsilon$** ($0 \le \varepsilon \le 1$):
> $$\varepsilon = \frac{\dot Q}{\dot Q_{\max}} = \frac{C_h (T_{h,i} - T_{h,o})}{C_{\min}(T_{h,i} - T_{c,i})} = \frac{C_c (T_{c,o} - T_{c,i})}{C_{\min}(T_{h,i} - T_{c,i})}$$
> **Number of Transfer Units ($\text{NTU}$)** (dimensionless thermal size of the exchanger):
> $$\text{NTU} = \frac{U A_s}{C_{\min}}$$
> **Heat capacity ratio $c$** ($0 \le c \le 1$):
> $$c = \frac{C_{\min}}{C_{\max}}$$

Once you know $\varepsilon$ from the geometry formula or chart for your $(\text{NTU}, c)$ pair, you find $\dot Q = \varepsilon \dot Q_{\max}$ and recover both outlet temperatures in one pass without iteration:

$$T_{h,o} = T_{h,i} - \frac{\dot Q}{C_h}, \qquad T_{c,o} = T_{c,i} + \frac{\dot Q}{C_c}$$

### Closed-form $\varepsilon$-NTU relations and physical limits

![[ht-boil-05-effectiveness-ntu.webp|480]]
*Figure 5. Heat exchanger effectiveness $\varepsilon$ versus $\text{NTU}$ across flow configurations and capacity ratios $c$. Phase-change exchangers ($c = 0$) achieve the highest effectiveness, counterflow can approach $100\%$ even at $c = 1$, whereas parallel flow ($c = 1$) asymptotes at $50\%$ and a 1-2 shell-and-tube exchanger ($c = 1$) asymptotes at $58.6\%$.*

| Exchanger type | Effectiveness $\varepsilon(\text{NTU}, c)$ | Special limit ($c = 1$ or $c = 0$) |
| :--- | :--- | :--- |
| **All exchangers ($c = 0$: condenser or boiler)** | $\varepsilon = 1 - e^{-\text{NTU}}$ | $\text{NTU} = -\ln(1 - \varepsilon)$ |
| **Parallel flow (double pipe)** | $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1+c)}}{1 + c}$ | At $c = 1$: $\varepsilon = \dfrac{1 - e^{-2\text{NTU}}}{2} \le 0.50$ |
| **Counterflow (double pipe)** | $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1-c)}}{1 - c\,e^{-\text{NTU}(1-c)}}$ | At $c = 1$: $\varepsilon = \dfrac{\text{NTU}}{1 + \text{NTU}}$ |
| **1-shell-pass, $2, 4, 6\dots$ tube-pass** | $\varepsilon = 2\left[1 + c + \sqrt{1+c^2}\,\dfrac{1 + e^{-\text{NTU}\sqrt{1+c^2}}}{1 - e^{-\text{NTU}\sqrt{1+c^2}}}\right]^{-1}$ | At $c = 1, \text{NTU}\to\infty$: $\varepsilon_{\max} = \dfrac{2}{2+\sqrt{2}} = 0.586$ |
| **Cross-flow (both fluids unmixed)** | $\varepsilon \approx 1 - \exp\!\left[\dfrac{\text{NTU}^{0.22}}{c}\left(e^{-c\,\text{NTU}^{0.78}} - 1\right)\right]$ | Approximates counterflow at small $c$ |

Look at three design lessons visible directly in Figure 5:
- At small $\text{NTU}$ ($\text{NTU} < 0.3$), every configuration converges to the same line $\varepsilon \approx \text{NTU}$. When an exchanger is thermally small, flow arrangement barely matters.
- Beyond $\text{NTU} \approx 3$, the curves flatten sharply. Doubling the surface area (and hardware cost) buys only a few percentage points of extra effectiveness.
- At $c = 1$, a parallel-flow exchanger with equal heat capacity rates can *never* exceed $50\%$ effectiveness, no matter how long you build it, because both streams converge toward the midpoint temperature $(T_{h,i} + T_{c,i})/2$. Only counterflow can approach $100\%$ effectiveness at $c = 1$.

> [!example] Example 9: Maximum possible heat transfer and $\varepsilon$-NTU sizing cross-check
> (a) Cold water ($c_p = 4.18\ \text{kJ/kg}\cdot{}^\circ\text{C}$) enters a counterflow heat exchanger at $10^\circ\text{C}$ and $8\ \text{kg/s}$, where it is heated by hot water entering at $70^\circ\text{C}$ and $2\ \text{kg/s}$. Determine the maximum possible heat transfer rate and the outlet temperatures at that limit. (b) Verify the required tube length of the geothermal water heater in Example 7 using the $\varepsilon$-NTU method. *(Adapted from Çengel, 2nd ed., Ex. 16-7 and Ex. 16-8)*
>
> **Part (a): Maximum possible heat transfer.**
> $$C_h = \dot m_h c_p = (2\ \text{kg/s})(4.18\ \text{kJ/kg}\cdot{}^\circ\text{C}) = 8.36\ \text{kW/}^\circ\text{C}$$
> $$C_c = \dot m_c c_p = (8\ \text{kg/s})(4.18\ \text{kJ/kg}\cdot{}^\circ\text{C}) = 33.44\ \text{kW/}^\circ\text{C}$$
> $$C_{\min} = C_h = 8.36\ \text{kW/}^\circ\text{C}$$
> $$\dot Q_{\max} = C_{\min}(T_{h,i} - T_{c,i}) = (8.36\ \text{kW/}^\circ\text{C})(70 - 10^\circ\text{C}) = 501.6\ \text{kW}$$
> At this limit, the hot stream cools all the way to $T_{h,o,\min} = 10.0^\circ\text{C}$, while the cold stream warms to $T_{c,o,\max} = 10 + 501.6 / 33.44 = 25.0^\circ\text{C}$ (it cannot reach $70^\circ\text{C}$ without violating energy conservation).
>
> **Part (b): $\varepsilon$-NTU cross-check of Example 7 ($D = 1.5\ \text{cm}$, $U = 640\ \text{W/m}^2\cdot{}^\circ\text{C}$, $\dot Q = 300.96\ \text{kW}$).**
> $$C_h = (2.0)(4.31) = 8.62\ \text{kW/}^\circ\text{C}, \qquad C_c = (1.2)(4.18) = 5.016\ \text{kW/}^\circ\text{C}$$
> $$C_{\min} = C_c = 5.016\ \text{kW/}^\circ\text{C}, \qquad c = \frac{5.016}{8.62} = 0.5819$$
> $$\dot Q_{\max} = (5.016\ \text{kW/}^\circ\text{C})(160 - 20^\circ\text{C}) = 702.24\ \text{kW}$$
> $$\varepsilon = \frac{\dot Q}{\dot Q_{\max}} = \frac{300.96\ \text{kW}}{702.24\ \text{kW}} = 0.4286$$
> Invert the counterflow relation for $\text{NTU}$:
> $$\text{NTU} = \frac{1}{c - 1} \ln\left(\frac{\varepsilon - 1}{\varepsilon c - 1}\right) = \frac{1}{0.5819 - 1} \ln\left(\frac{0.4286 - 1}{(0.4286)(0.5819) - 1}\right) = 0.6524$$
> $$A_s = \frac{\text{NTU} \cdot C_{\min}}{U} = \frac{(0.6524)(5016\ \text{W/}^\circ\text{C})}{640\ \text{W/m}^2\cdot{}^\circ\text{C}} = 5.113\ \text{m}^2, \qquad L = \frac{5.113}{\pi (0.015)} = 108.5\ \text{m}$$
>
> > [!success] Answer
> > (a) $\dot Q_{\max} = 501.6\ \text{kW}$ ($T_{h,o} = 10^\circ\text{C}$, $T_{c,o} = 25^\circ\text{C}$).
> > (b) $\varepsilon = 0.429$, $\text{NTU} = 0.652$, $A_s = 5.11\ \text{m}^2$, $L = 108.5\ \text{m}$ (matching Example 7 exactly).

> [!example] Example 10: Rating a 1-shell, 8-tube-pass oil cooler via $\varepsilon$-NTU
> Hot oil ($c_{ph} = 2.13\ \text{kJ/kg}\cdot{}^\circ\text{C}$) enters the shell side of a 1-shell-pass, 8-tube-pass heat exchanger at $150^\circ\text{C}$ and $0.3\ \text{kg/s}$. Cooling water ($c_{pc} = 4.18\ \text{kJ/kg}\cdot{}^\circ\text{C}$) enters the thin-walled tubes ($D = 1.4\ \text{cm}$, length $5\ \text{m}$ per pass) at $20^\circ\text{C}$ and $0.2\ \text{kg/s}$. If $U = 310\ \text{W/m}^2\cdot{}^\circ\text{C}$, find the rate of heat transfer and the outlet temperatures of both fluids. *(Adapted from Çengel, 2nd ed., Ex. 16-9)*
>
> **Step 1. Compute heat capacity rates, $c$, and $\dot Q_{\max}$.**
> $$C_h = (0.3\ \text{kg/s})(2.13\ \text{kJ/kg}\cdot{}^\circ\text{C}) = 0.6390\ \text{kW/}^\circ\text{C} = 639.0\ \text{W/}^\circ\text{C}$$
> $$C_c = (0.2\ \text{kg/s})(4.18\ \text{kJ/kg}\cdot{}^\circ\text{C}) = 0.8360\ \text{kW/}^\circ\text{C} = 836.0\ \text{W/}^\circ\text{C}$$
> $$C_{\min} = C_h = 639.0\ \text{W/}^\circ\text{C}, \qquad c = \frac{639.0}{836.0} = 0.7644$$
> $$\dot Q_{\max} = C_{\min}(T_{h,i} - T_{c,i}) = (0.6390\ \text{kW/}^\circ\text{C})(150 - 20^\circ\text{C}) = 83.07\ \text{kW}$$
>
> **Step 2. Compute total surface area and $\text{NTU}$.**
> $$A_s = N_{\text{passes}}\,\pi D L_{\text{pass}} = (8)\,\pi\,(0.014\ \text{m})(5.0\ \text{m}) = 1.7593\ \text{m}^2$$
> $$\text{NTU} = \frac{U A_s}{C_{\min}} = \frac{(310\ \text{W/m}^2\cdot{}^\circ\text{C})(1.7593\ \text{m}^2)}{639.0\ \text{W/}^\circ\text{C}} = 0.8535$$
>
> **Step 3. Compute effectiveness $\varepsilon$ for a 1-shell, $2n$-tube-pass exchanger.**
> $$\sqrt{1 + c^2} = \sqrt{1 + 0.7644^2} = 1.2587$$
> $$E = e^{-\text{NTU}\sqrt{1+c^2}} = e^{-(0.8535)(1.2587)} = e^{-1.0743} = 0.3415$$
> $$\varepsilon = \frac{2}{1 + 0.7644 + 1.2587\left(\dfrac{1 + 0.3415}{1 - 0.3415}\right)} = \frac{2}{1.7644 + 2.5646} = 0.4620$$
>
> **Step 4. Find $\dot Q$ and both outlet temperatures.**
> $$\dot Q = \varepsilon \dot Q_{\max} = (0.4620)(83.07\ \text{kW}) = 38.38\ \text{kW}$$
> $$T_{c,o} = T_{c,i} + \frac{\dot Q}{C_c} = 20^\circ\text{C} + \frac{38.38\ \text{kW}}{0.8360\ \text{kW/}^\circ\text{C}} = 65.9^\circ\text{C}$$
> $$T_{h,o} = T_{h,i} - \frac{\dot Q}{C_h} = 150^\circ\text{C} - \frac{38.38\ \text{kW}}{0.6390\ \text{kW/}^\circ\text{C}} = 89.9^\circ\text{C}$$
>
> > [!success] Answer
> > $\dot Q = 38.4\ \text{kW}$, water leaves at $T_{c,o} = 65.9^\circ\text{C}$, and oil leaves at $T_{h,o} = 89.9^\circ\text{C}$.

## 6. Self-checks

Try each problem on scratch paper before opening the folded answer.

> [!question]- Self-check 1: Why does an electric water heater burn out past Point C while a steam-heated kettle does not?
> Compare the physical response of an electrically heated wire (constant $q''_s$) and a steam-jacketed kettle (constant $T_s$) when $\Delta T_e$ exceeds $30^\circ\text{C}$ in water at $1\ \text{atm}$.
>
> > [!success]- Answer
> > An electric wire fixes $q''_s$. Pushing $q''_s$ above CHF forces the operating point to jump horizontally across the unstable transition region to film boiling at $\Delta T_e > 1000^\circ\text{C}$ and melts the wire. A steam-jacketed kettle fixes $T_s$ (limited by the steam saturation temperature); if $\Delta T_e$ moves into transition boiling, $q''_s$ drops safely along the negative-slope branch without a runaway temperature jump.

> [!question]- Self-check 2: Parallel flow vs. counterflow area savings
> Hot oil cools from $120^\circ\text{C}$ to $60^\circ\text{C}$ while heating cold water from $20^\circ\text{C}$ to $55^\circ\text{C}$. Compute $\Delta T_{lm}$ for (a) parallel flow and (b) counterflow, and find the percentage reduction in required heat transfer area $A_s$ achieved by switching from parallel flow to counterflow at the same $U$ and $\dot Q$.
>
> > [!success]- Answer
> > (a) Parallel flow: $\Delta T_1 = 120 - 20 = 100^\circ\text{C}$, $\Delta T_2 = 60 - 55 = 5^\circ\text{C}$, $\Delta T_{lm,\text{pf}} = (100 - 5)/\ln(100/5) = 31.71^\circ\text{C}$.
> > (b) Counterflow: $\Delta T_1 = 120 - 55 = 65^\circ\text{C}$, $\Delta T_2 = 60 - 20 = 40^\circ\text{C}$, $\Delta T_{lm,\text{cf}} = (65 - 40)/\ln(65/40) = 51.49^\circ\text{C}$.
> > Area savings: $(1 - 31.71 / 51.49) \times 100\% = 38.4\%$ less surface area in counterflow.

> [!question]- Self-check 3: Condenser LMTD vs. AMTD
> Saturated steam condenses at $55^\circ\text{C}$ in a shell-and-tube condenser while seawater warms from $25^\circ\text{C}$ to $45^\circ\text{C}$. Calculate $\Delta T_{lm}$ and $\Delta T_{am}$, and state the value of the multipass correction factor $F$.
>
> > [!success]- Answer
> > $\Delta T_1 = 55 - 25 = 30^\circ\text{C}$, $\Delta T_2 = 55 - 45 = 10^\circ\text{C}$.
> > $\Delta T_{lm} = (30 - 10)/\ln(30/10) = 18.20^\circ\text{C}$, whereas $\Delta T_{am} = (30 + 10)/2 = 20.0^\circ\text{C}$ (about $9.9\%$ too high because $\Delta T_1 / \Delta T_2 = 3 > 1.5$). Because steam condenses isothermally, $F = 1$.

> [!question]- Self-check 4: Horizontal vs. vertical condenser tube orientation
> A single condenser tube of diameter $D = 2.0\ \text{cm}$ and length $L = 2.0\ \text{m}$ condenses steam on its outer surface. By what factor does the average condensation coefficient $\bar h$ increase when the tube is installed horizontally instead of vertically?
>
> > [!success]- Answer
> > $\bar h_{\text{horiz}} / \bar h_{\text{vert}} = (0.729 / 0.943)(L / D)^{1/4} = 0.773\,(2.0 / 0.02)^{1/4} = 0.773\,(100)^{1/4} = 0.773\,(3.162) = 2.44$. Horizontal mounting raises $\bar h$ by a factor of $2.44$.

> [!question]- Self-check 5: Where should fins be installed on a gas-to-liquid heat exchanger?
> A boiler economizer transfers heat from flue gas ($h_o = 45\ \text{W/m}^2\cdot{}^\circ\text{C}$) to feedwater inside steel tubes ($h_i = 4500\ \text{W/m}^2\cdot{}^\circ\text{C}$). Should extended fins be attached to the inside or outside of the tubes, and why?
>
> > [!success]- Answer
> > Attach fins to the **outside (flue-gas side)**. The gas film resistance $1/h_o = 0.0222\ \text{m}^2\cdot{}^\circ\text{C/W}$ is $100$ times larger than the water resistance $1/h_i = 0.000222$, so $U$ is limited almost entirely by $h_o A_o$. Adding fins inside the water tube barely moves $U$.

> [!question]- Self-check 6: Balanced counterflow vs. parallel flow effectiveness
> A balanced heat exchanger ($c = 1.0$) operates at $\text{NTU} = 2.0$. Compare its effectiveness $\varepsilon$ in (a) counterflow and (b) parallel flow.
>
> > [!success]- Answer
> > (a) Counterflow ($c = 1$): $\varepsilon = \text{NTU}/(1 + \text{NTU}) = 2 / 3 = 66.7\%$.
> > (b) Parallel flow ($c = 1$): $\varepsilon = (1 - e^{-2\text{NTU}})/2 = (1 - e^{-4})/2 = 49.1\%$ (already close to its $50\%$ hard ceiling).

> [!question]- Self-check 7: Selecting LMTD vs. $\varepsilon$-NTU
> You are given a used shell-and-tube oil cooler ($A_s = 12\ \text{m}^2$, $U = 280\ \text{W/m}^2\cdot{}^\circ\text{C}$) and asked to predict the oil outlet temperature for given inlet temperatures and flow rates. Which method solves this directly without iteration, and what is your first step?
>
> > [!success]- Answer
> > Use the **$\varepsilon$-NTU method**. First compute $C_h = \dot m_h c_{ph}$ and $C_c = \dot m_c c_{pc}$ to identify $C_{\min}$ and $c = C_{\min}/C_{\max}$, then compute $\text{NTU} = U A_s / C_{\min}$ and look up $\varepsilon$.

## Board-Exam Solving Guide (Under 3 Minutes)

Almost every Philippine ME board problem in this topic falls into one of five rapid patterns. Identify the pattern in the first 20 seconds before touching the calculator.

1. **Counterflow or parallel-flow LMTD sizing:** Check the flow direction first. Write $\Delta T_1$ and $\Delta T_2$ using the exact end-pair rule (same-end for parallel, opposite-end for counterflow). If one outlet temperature is missing, find it from $\dot m_h c_{ph} \Delta T_h = \dot m_c c_{pc} \Delta T_c$ first. Solve $A_s = \dot Q / (U \Delta T_{lm})$, then $L = A_s / (\pi D)$ or tube count $n = A_s / (\pi D L)$.
2. **Condenser or boiler sizing:** Immediately set $F = 1$. Use $\dot Q = \dot m_s h_{fg} = \dot m_w c_{pw}(T_{c,o} - T_{c,i}) = U A_s \Delta T_{lm}$. Watch unit consistency: keep $\dot Q$ in $\text{kW}$ with $U$ in $\text{kW/m}^2\cdot{}^\circ\text{C}$, or convert $\dot Q$ to $\text{W}$ with $U$ in $\text{W/m}^2\cdot{}^\circ\text{C}$.
3. **Overall $U$ and fouling:** For thin-walled tubes (when $D_i$ and $D_o$ are not both given), sum $1/h_i + R''_{f,i} + R''_{f,o} + 1/h_o$ and invert. When both $D_i$ and $D_o$ are given, compute $R_{\text{total}}$ per meter of length first so you never misapply $A_i$ vs. $A_o$.
4. **$\varepsilon$-NTU rating (unknown outlets):** Compute $C_h$ and $C_c$ in $\text{W/}^\circ\text{C}$ (watch out for $\text{kJ/kg}\cdot{}^\circ\text{C}$ vs. $\text{W/m}^2\cdot{}^\circ\text{C}$), pick $C_{\min}$, calculate $c = C_{\min}/C_{\max}$ and $\text{NTU} = U A_s / C_{\min}$. Evaluate $\varepsilon$ (use $1 - e^{-\text{NTU}}$ immediately if $c = 0$, or $\text{NTU}/(1+\text{NTU})$ for balanced counterflow), then $\dot Q = \varepsilon C_{\min}(T_{h,i} - T_{c,i})$.
5. **Nusselt condensation or water boiling:** For condensation, check orientation ($0.943$ vertical, $0.729$ horizontal) and divide by $N^{1/4}$ for an $N$-tier bank. For pool boiling of water at $1\ \text{atm}$, check $\Delta T_e = T_s - T_{\text{sat}}$ and apply $h = 5.56(\Delta T_e)^3$ in nucleate boiling. Scale by $(p/p_1)^{0.4}$ if pressurized.

## Appendix A. Formula sheet

| Quantity | Formula | Key condition / units |
| :--- | :--- | :--- |
| Excess temperature | $\Delta T_e = T_s - T_{\text{sat}}$ | $^\circ\text{C}$ or $\text{K}$ |
| Rohsenow nucleate boiling | $q'' = \mu_f h_{fg}\left[\dfrac{g(\rho_f - \rho_g)}{\sigma}\right]^{1/2}\left[\dfrac{c_{pf}\Delta T_e}{C_{sf} h_{fg} Pr_f^n}\right]^3$ | Properties at $T_{\text{sat}}$; $n = 1.0$ (water), $1.7$ (others) |
| Simplified water pool boiling ($1\ \text{atm}$, horiz.) | $h = 5.56\,(\Delta T_e)^3$ | $16 < q'' < 240\ \text{kW/m}^2$; $\text{W/m}^2\cdot{}^\circ\text{C}$ |
| Pressure scaling (water boiling) | $h_p = h_1 (p / p_1)^{0.4}$ | $p_1 = 0.101325\ \text{MPa}$ |
| Zuber critical heat flux | $q''_{\max} = 0.131\,h_{fg}[\sigma g \rho_g^2 (\rho_f - \rho_g)]^{1/4}$ | Large horizontal plate; $\text{W/m}^2$ |
| Flow boiling of water in tubes | $h = 2.54\,(\Delta T_e)^3 e^{p/1.551}$ | $p$ in $\text{MPa}$; $0.5\text{ to }14\ \text{MPa}$ |
| Nusselt vertical plate condensation | $\bar h = 0.943\left[\dfrac{\rho_f(\rho_f - \rho_g) g h_{fg} k_f^3}{\mu_f L (T_{\text{sat}} - T_s)}\right]^{1/4}$ | Laminar ($Re_f < 1800$); liquid props at $T_f$ |
| Nusselt horizontal tube bank ($N$ tiers) | $\bar h_N = 0.729\left[\dfrac{\rho_f(\rho_f - \rho_g) g h_{fg} k_f^3}{\mu_f (N D) (T_{\text{sat}} - T_s)}\right]^{1/4}$ | $\bar h_N = \bar h_1 / N^{1/4}$ |
| Condensate film Reynolds number | $Re_f = \dfrac{4\dot m}{\mu_f P}$ | $P = W$ (plate), $\pi D$ (vert. tube), $2L$ (horiz. tube) |
| Overall heat transfer coefficient | $\dfrac{1}{U_i A_i} = \dfrac{1}{U_o A_o} = \dfrac{1}{h_i A_i} + \dfrac{R''_{f,i}}{A_i} + \dfrac{\ln(D_o/D_i)}{2\pi k L} + \dfrac{R''_{f,o}}{A_o} + \dfrac{1}{h_o A_o}$ | $U_i A_i = U_o A_o = 1/R_{\text{total}}$ |
| Stream energy balances | $\dot Q = C_h(T_{h,i} - T_{h,o}) = C_c(T_{c,o} - T_{c,i})$ | $C = \dot m c_p$ ($\text{W/}^\circ\text{C}$ or $\text{kW/}^\circ\text{C}$) |
| LMTD equation | $\dot Q = U A_s F \Delta T_{lm,\text{cf}}, \quad \Delta T_{lm} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}$ | $F = 1$ for pure counterflow, condensers, boilers |
| Correction factor parameters | $P = \dfrac{t_2 - t_1}{T_1 - t_1}, \qquad R = \dfrac{T_1 - T_2}{t_2 - t_1}$ | $T$ = shell side, $t$ = tube side |
| Effectiveness & NTU | $\varepsilon = \dfrac{\dot Q}{C_{\min}(T_{h,i} - T_{c,i})}, \quad \text{NTU} = \dfrac{U A_s}{C_{\min}}, \quad c = \dfrac{C_{\min}}{C_{\max}}$ | $0 \le \varepsilon \le 1$, $0 \le c \le 1$ |
| All exchangers ($c = 0$) | $\varepsilon = 1 - e^{-\text{NTU}}$ | Condenser or boiler |
| Parallel flow ($\varepsilon$-NTU) | $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1+c)}}{1 + c}$ | Max $50\%$ at $c = 1$ |
| Counterflow ($\varepsilon$-NTU) | $\varepsilon = \dfrac{1 - e^{-\text{NTU}(1-c)}}{1 - c\,e^{-\text{NTU}(1-c)}}$ | $\varepsilon = \dfrac{\text{NTU}}{1 + \text{NTU}}$ at $c = 1$ |

## Appendix B. Board traps

1. **Swapping parallel-flow and counterflow $\Delta T_1, \Delta T_2$ pairs:** Pairing $(T_{h,i} - T_{c,i})$ in a counterflow problem cuts $\Delta T_{lm}$ sharply and oversizes the exchanger. Always sketch the two arrows before subtracting.
2. **Using $\log_{10}$ instead of $\ln$ in LMTD:** Natural logarithm ($\ln$) is mandatory. Using $\log_{10}$ inflates $\Delta T_{lm}$ by a factor of $2.303$.
3. **Forgetting the $1000$ factor between $\text{kW}$ and $\text{W}$ in $\text{NTU}$ and $U A_s$:** Specific heat $c_p$ is usually given in $\text{kJ/kg}\cdot{}^\circ\text{C}$ (giving $C_{\min}$ in $\text{kW/}^\circ\text{C}$), whereas $U$ is given in $\text{W/m}^2\cdot{}^\circ\text{C}$. Convert both to $\text{W}$ before forming $\text{NTU} = U A_s / C_{\min}$.
4. **Using $C_{\max}$ instead of $C_{\min}$ in $\dot Q_{\max}$ or $\text{NTU}$:** Effectiveness is always normalized against $C_{\min}$, because the smaller-capacity stream hits the temperature limit first.
5. **Trying to look up $F < 1$ for a multipass condenser or boiler:** When one fluid changes phase isothermally, $R = 0$ (or $\infty$) and $F = 1$ exactly for every exchanger geometry.
6. **Using $U_i$ with $A_o$ (or $U_o$ with $A_i$):** Always match the subscript: $\dot Q = U_i A_i \Delta T_{lm} = U_o A_o \Delta T_{lm}$.
7. **Dividing by $0$ in balanced counterflow LMTD:** When $C_h = C_c$ in counterflow, $\Delta T_1 = \Delta T_2$, so $\Delta T_{lm} = \Delta T_1$ directly.
8. **Substituting total tube count $n_{\text{total}}$ instead of vertical tiers $N$ in Nusselt's bank formula:** For a $10 \times 10$ square array of $100$ tubes, $N = 10$ (the number of tubes stacked vertically in one column), not $100$.
9. **Evaluating condensation liquid properties at $T_{\text{sat}}$ instead of $T_f$:** Liquid viscosity $\mu_f$ changes rapidly with temperature; evaluate $\rho_f, \mu_f, k_f$ at $T_f = (T_{\text{sat}} + T_s)/2$ and $h_{fg}$ at $T_{\text{sat}}$.
10. **Assuming parallel flow can produce a temperature cross ($T_{c,o} > T_{h,o}$):** If a problem shows $T_{c,o} > T_{h,o}$, the exchanger *must* be counterflow (or multipass with a valid $F$).
11. **Adding fins to the condensing or liquid side of a gas-to-liquid exchanger:** Fins belong on the low-$h$ (gas) side where resistance is concentrated.
12. **Applying AMTD when $\Delta T_1 / \Delta T_2 > 2$:** Some older Philippine board problems (such as ALCO Heat Transfer No. 6) use AMTD as a quick approximation; check whether the problem specifies AMTD or LMTD, and default to LMTD whenever $\Delta T_1 / \Delta T_2 > 1.5$.

## Appendix C. Source index

### Topic-to-source mapping

| Pack section | Primary sources | Worked examples / tables |
| :--- | :--- | :--- |
| Section 1 (Boiling) | Holman 10e Ch. 9 (§9-5 to §9-8, pp. 499-513); PIPE Day 8 (pp. 7-8) | Ex. 1 (Holman Ex. 9-5), Ex. 2 (Holman Ex. 9-4 + Zuber Eq. 9-37) |
| Section 2 (Condensation) | Holman 10e Ch. 9 (§9-2 to §9-4, pp. 487-498); PIPE Day 8 (pp. 8-9) | Ex. 3 (Holman Ex. 9-1), Ex. 4 (Holman Ex. 9-2) |
| Section 3 (HX types, $U$, fouling) | Çengel 2e Ch. 16 (§16-1 to §16-2, pp. 716-727); Holman 10e Ch. 10 (§10-1 to §10-4); Capote & Mandawe Ch. 1 (pp. I-5 to I-11) | Ex. 5 (Çengel Ex. 16-2), Typical $U$ table (Çengel Table 16-1) |
| Section 4 (Energy balance, LMTD, $F$) | Çengel 2e Ch. 16 (§16-3 to §16-4, pp. 727-739); Holman 10e Ch. 10 (§10-5); ALCO Nos. 6, 12-14 | Ex. 6 (Çengel Ex. 16-3), Ex. 7 (Çengel Ex. 16-4), Ex. 8 (Çengel Ex. 16-5) |
| Section 5 ($\varepsilon$-NTU method) | Çengel 2e Ch. 16 (§16-5, pp. 739-750); Holman 10e Ch. 10 (§10-6) | Ex. 9 (Çengel Ex. 16-7 & 16-8), Ex. 10 (Çengel Ex. 16-9) |

### Figure specifications

| Filename | Section | Content |
| :--- | :--- | :--- |
| `ht-boil-01-boiling-curve.webp` | Section 1 | Nukiyama pool boiling curve for water at $1\ \text{atm}$ with four regimes, ONB, CHF, Leidenfrost point, and burnout jump |
| `ht-boil-02-film-condensation.webp` | Section 2 | Side-by-side Nusselt laminar film condensation on a vertical plate ($\delta \propto x^{1/4}$) and $N$-tier horizontal tube bank ($h_N = h_1 N^{-1/4}$) |
| `ht-boil-03-hx-types-and-resistance.webp` | Section 3 | 1-shell, 2-tube baffled shell-and-tube schematic paired with its five-resistance radial thermal circuit |
| `ht-boil-04-lmtd-profiles.webp` | Section 4 | Four-panel axial temperature profile comparison: parallel flow, counterflow with temperature cross, condenser, and boiler |
| `ht-boil-05-effectiveness-ntu.webp` | Section 5 | Effectiveness $\varepsilon$ vs. $\text{NTU}$ across $c = 0$, counterflow, 1-2 shell-and-tube, and parallel flow with diminishing-returns threshold |
