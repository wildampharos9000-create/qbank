---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Fluid flow & energy equations"
subtopic:
  - "Drag, lift & compressible flow"
  - "Nozzles & blading"
concepts:
  - Adiabatic wall temperature and recovery factor
  - Eckert reference temperature and radiation-equilibrium skin temperature
  - Oblique shock polar, weak vs. strong shock, and shock reflection
  - Regular reflection vs. Mach reflection
  - Prandtl-Meyer expansion fan and shock-expansion airfoil theory
  - Ackeret linearized supersonic airfoil theory
  - Fanno flow (adiabatic constant-area duct flow with friction)
  - Fanno choking length parameter 4fL*/D and normal-shock matching
  - Rayleigh flow thermal choking and Fanno-Rayleigh entropy comparison
sources:
  - "John D. Anderson, Jr., Modern Compressible Flow: With Historical Perspective, 4th ed. (2021), Ch. 4, 5, 9, 10"
  - "Ascher H. Shapiro, The Dynamics and Thermodynamics of Compressible Fluid Flow, Vol. 1 (1953), Ch. 6, 7, 16"
  - "Yunus A. Cengel & Michael A. Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 17"
  - "Ames Research Staff, Equations, Tables, and Charts for Compressible Flow, NACA Report 1135 (1953)"
status: unread
board-subject: PIPE
tags:
  - compressible-flow
  - supersonic-flow
  - oblique-shocks
  - fanno-flow
  - rayleigh-flow
  - aerothermodynamics
semester: 2nd Year - 2nd Semester
needs:
  - "[[Introductory Compressible Flow]]"
---

# Supersonic Aerothermodynamics, Oblique Shocks, and Fanno-Rayleigh Duct Flow (optional)

> [!abstract] Overview
> - **Section 1:** supersonic aerothermodynamics: how viscous dissipation in a high-speed boundary layer raises the adiabatic wall temperature $T_{aw}$ above the freestream static temperature, how the recovery factor $r$ bridges $T_\infty$ and $T_0$, and how radiation equilibrium sets the steady skin temperature of a supersonic vehicle.
> - **Section 2:** oblique shock waves beyond the single-turn formula: the pressure-deflection shock polar, weak versus strong shock branches, regular reflection from a solid wall, and the transition to Mach reflection when the second turn exceeds $\theta_{\max}(\text{Ma}_2)$.
> - **Section 3:** Prandtl-Meyer expansion fans and shock-expansion theory for supersonic airfoils, plus a direct comparison with Ackeret linearized theory for lift and wave drag.
> - **Section 4:** Fanno flow (adiabatic, constant-area duct flow with friction): why friction accelerates a subsonic stream and decelerates a supersonic stream toward $\text{Ma}=1$, the choking parameter $4fL^*/D$, and how a normal shock sits inside a supersonic frictional duct.
> - **Section 5:** Rayleigh flow extensions and Fanno-Rayleigh comparisons: why both curves peak in entropy at $\text{Ma}=1$, how a converging nozzle feeds a Fanno pipe, and how thermal choking differs from frictional choking.
> - **Section 6 and Guides:** six self-checks, a four-pattern solving guide, a compact formula sheet, common traps, and a source index.

**Sources.** John D. Anderson, Jr., *Modern Compressible Flow: With Historical Perspective*, 4th edition (2021), Chapters 4, 5, 9, and 10; Ascher H. Shapiro, *The Dynamics and Thermodynamics of Compressible Fluid Flow*, Vol. 1 (1953), Chapters 6, 7, and 16; Yunus A. Cengel and Michael A. Boles, *Thermodynamics: An Engineering Approach*, 8th edition (2015), Chapter 17 (pp. 865-877); and NACA Report 1135, *Equations, Tables, and Charts for Compressible Flow* (1953). This is an optional advanced pack that extends the compressible-flow core for students interested in high-speed propulsion, supersonic aerodynamics, and long-duct gas piping.

**How to read this pack.** Read Section 1 if your focus is high-speed thermal design and boundary-layer heating. Sections 2 and 3 build the two-dimensional wave machinery (oblique shocks and expansion fans) into complete airfoil and wall-reflection calculations. Sections 4 and 5 cover one-dimensional internal duct flows with friction (Fanno) and heat addition (Rayleigh), which govern long gas pipelines, supersonic wind-tunnel diffusers, and combustor ducts. Throughout, air is treated as a calorically perfect ideal gas with $k=1.4$, $R=287\text{ J/(kg}\cdot\text{K)}$ ($0.287\text{ kJ/(kg}\cdot\text{K)}$), and $c_p=1005\text{ J/(kg}\cdot\text{K)}$ ($1.005\text{ kJ/(kg}\cdot\text{K)}$) unless a problem states otherwise.

**Assumed background.** Stagnation properties ($T_0, P_0$), speed of sound ($c=\sqrt{kRT}$), 1D isentropic ratios, normal-shock relations, the basic $\theta$-$\beta$-$\text{Ma}$ equation, the Prandtl-Meyer function $\nu(\text{Ma})$, and basic Rayleigh heating from [[Introductory Compressible Flow]]. Those foundations are used directly here without re-derivation.

**Property basis.** Every numerical result in the worked examples, reference table, and self-checks is computed from the exact ideal-gas equations for $k=1.4$, $R=287\text{ J/(kg}\cdot\text{K)}$, and $c_p=1005\text{ J/(kg}\cdot\text{K)}$.

---

## 1. Supersonic aerothermodynamics and convective heating

In [[Introductory Compressible Flow]], a stationary thermometer placed in a fast stream reads the stagnation temperature $T_0 = T_\infty + V_\infty^2/(2c_p)$ because the gas is brought to rest at the nose. Along a flat wall or wing skin parallel to the stream, the fluid is also brought to rest at the surface by viscosity. The difference is that a viscous boundary layer is thin, so heat conduction and viscous shear work act across the same layer. If the Prandtl number $\text{Pr} = \mu c_p / k_{\text{th}}$ equals 1, viscous heating and thermal conduction balance exactly, and an insulated wall reaches $T_0$. For air, $\text{Pr} \approx 0.71 < 1$, which means heat conducts away from the wall slightly faster than viscous shear generates it. As a result, an insulated wall reaches an **adiabatic wall temperature** $T_{aw}$ that sits below $T_0$ and well above $T_\infty$.

> [!info] Recovery factor and adiabatic wall temperature
> The **recovery factor** $r$ measures what fraction of the freestream dynamic temperature $T_0 - T_\infty$ is recovered as a wall temperature rise on an insulated surface:
>
> $$r = \frac{T_{aw} - T_\infty}{T_0 - T_\infty} \qquad\Longrightarrow\qquad T_{aw} = T_\infty \left[ 1 + r \frac{k-1}{2}\text{Ma}_\infty^2 \right]$$
>
> For air and moderate supersonic Mach numbers ($\text{Pr} \approx 0.71$):
>
> $$r_{\text{lam}} \approx \text{Pr}^{1/2} \approx 0.843 \qquad r_{\text{turb}} \approx \text{Pr}^{1/3} \approx 0.892$$
>
> *(Anderson Ch. 10; Shapiro Vol. 2, Ch. 26)*

Notice why turbulent boundary layers run hotter than laminar ones at the same freestream Mach number: turbulent eddies mix momentum and energy more vigorously across the boundary layer. That extra mixing raises the recovery factor from $\text{Pr}^{1/2}$ to $\text{Pr}^{1/3}$. Because the freestream temperature $T_\infty$ no longer drives convection on its own, Newton's law of cooling in high-speed flow replaces $T_\infty$ with $T_{aw}$:

$$q_w = h \left( T_{aw} - T_w \right)$$

Here $q_w$ is positive when heat flows from the boundary layer into the wall. Even if the freestream air is freezing ($T_\infty = 216.65\text{ K}$ in the stratosphere) and the skin is warm ($T_w = 350\text{ K}$), aerodynamic heating still drives heat into the skin whenever $T_{aw} > T_w$.

![[supersonic-01-aerothermodynamic-bl.webp|520]]
*Fig. 1. Left: boundary-layer temperature profiles for an adiabatic wall ($T_w = T_{aw}$) and a cooled wall ($T_w < T_{aw}$). Right: laminar and turbulent adiabatic wall temperature versus freestream Mach number for air at $T_\infty = 216.65\text{ K}$ and $\text{Pr}=0.71$.*

Because static temperature varies strongly across a supersonic boundary layer, fluid properties ($\rho, \mu, k_{\text{th}}$) cannot be evaluated accurately at $T_\infty$ alone. **Eckert's reference temperature** $T^*$ provides a single effective temperature at which incompressible skin-friction and heat-transfer correlations can be evaluated for compressible boundary layers:

$$T^* = T_\infty + 0.50\left(T_w - T_\infty\right) + 0.22\left(T_{aw} - T_\infty\right)$$

On an uncooled supersonic aircraft skin or missile fairing, heat absorbed from the boundary layer is radiated back to the surroundings. In steady flight with negligible internal conduction, convective heating balances thermal radiation ($q_{\text{conv}} = q_{\text{rad}}$):

$$h\left(T_{aw} - T_{w,\text{eq}}\right) = \varepsilon \sigma \left(T_{w,\text{eq}}^4 - T_{\text{surr}}^4\right)$$

where $\varepsilon$ is the surface emissivity, $\sigma = 5.670\times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$ is the Stefan-Boltzmann constant, and $T_{w,\text{eq}}$ is the **radiation-equilibrium wall temperature**.

> [!tip] Quick fact
> - At $\text{Ma}=2.4$ in the stratosphere ($216.65\text{ K}$), $T_{aw}$ reaches $427\text{ K}$ ($154^\circ\text{C}$) laminar and $439\text{ K}$ ($166^\circ\text{C}$) turbulent, even though the outside air is $-56.5^\circ\text{C}$.
> - Use $T_{aw}$, never $T_\infty$, as the driving temperature in $q_w = h(T_{aw} - T_w)$.
> - A turbulent boundary layer always gives a higher $T_{aw}$ than a laminar one because $\text{Pr}^{1/3} > \text{Pr}^{1/2}$ when $\text{Pr} < 1$.

### 1.1 Worked examples

> [!example] Worked Example 1. Aerodynamic heating on a Mach 2.4 stratospheric wing
> A supersonic aircraft cruises at $\text{Ma}_\infty = 2.4$ at an altitude where $T_\infty = 216.65\text{ K}$. Take $k = 1.4$ and $\text{Pr} = 0.71$. Find (a) the stagnation temperature $T_0$, (b) the laminar and turbulent adiabatic wall temperatures, (c) the convective heat flux into a wing skin held at $T_w = 350\text{ K}$ with a turbulent heat-transfer coefficient $h = 180\text{ W/(m}^2\cdot\text{K)}$, and (d) Eckert's reference temperature $T^*$ for the turbulent case.
>
> **Basis:** ideal-gas air, $k=1.4$, $\text{Pr}=0.71$.
>
> **(a) Stagnation temperature.**
> $$T_0 = T_\infty\left(1 + \frac{k-1}{2}\text{Ma}_\infty^2\right) = 216.65\left[1 + 0.2(2.4)^2\right] = 216.65(2.152) = 466.23\text{ K}$$
>
> **(b) Laminar and turbulent adiabatic wall temperatures.**
> $$r_{\text{lam}} = \text{Pr}^{1/2} = (0.71)^{1/2} = 0.8426$$
> $$T_{aw,\text{lam}} = 216.65\left[1 + 0.8426(0.2)(2.4)^2\right] = 216.65(1.9707) = 426.95\text{ K}$$
> $$r_{\text{turb}} = \text{Pr}^{1/3} = (0.71)^{1/3} = 0.8921$$
> $$T_{aw,\text{turb}} = 216.65\left[1 + 0.8921(0.2)(2.4)^2\right] = 216.65(2.0277) = 439.30\text{ K}$$
>
> **(c) Convective heat flux into the skin.**
> $$q_{w,\text{turb}} = h(T_{aw,\text{turb}} - T_w) = 180(439.30 - 350.0) = 16\,074\text{ W/m}^2 = 16.07\text{ kW/m}^2$$
>
> **(d) Eckert reference temperature.**
> $$T^* = 216.65 + 0.50(350.0 - 216.65) + 0.22(439.30 - 216.65) = 216.65 + 66.68 + 48.98 = 332.31\text{ K}$$
>
> > [!success] Answer
> > (a) $T_0 = 466.2\text{ K}$; (b) $T_{aw,\text{lam}} = 427.0\text{ K}$, $T_{aw,\text{turb}} = 439.3\text{ K}$; (c) $q_w = 16.1\text{ kW/m}^2$; (d) $T^* = 332.3\text{ K}$.

> [!example] Worked Example 2. Radiation-equilibrium skin temperature at Mach 3.5
> An insulated thermal-protection panel on a Mach $3.5$ vehicle flies where $T_\infty = 220\text{ K}$ and $T_{\text{surr}} = 220\text{ K}$. The turbulent boundary layer has $r = 0.892$ and $h = 110\text{ W/(m}^2\cdot\text{K)}$, and the panel surface has emissivity $\varepsilon = 0.80$. Find the steady radiation-equilibrium wall temperature $T_{w,\text{eq}}$ and the radiated heat flux $q_{\text{rad}}$.
>
> **Basis:** $k=1.4$, $\sigma = 5.670\times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$.
>
> **Step 1. Adiabatic wall temperature.**
> $$T_{aw} = 220\left[1 + 0.892(0.2)(3.5)^2\right] = 220(3.1854) = 700.79\text{ K}$$
>
> **Step 2. Convective-radiative balance.**
> $$110\left(700.79 - T_{w,\text{eq}}\right) = (0.80)\left(5.670\times 10^{-8}\right)\left(T_{w,\text{eq}}^4 - 220^4\right)$$
> Solving numerically (for example by Newton iteration starting at $630\text{ K}$):
> - At $T_{w,\text{eq}} = 634.79\text{ K}$: $q_{\text{conv}} = 110(700.79 - 634.79) = 7260\text{ W/m}^2$.
> - Radiation term: $(0.80)(5.670\times 10^{-8})(634.79^4 - 220^4) = 7260\text{ W/m}^2$.
>
> > [!success] Answer
> > $T_{w,\text{eq}} = 634.8\text{ K}$ ($361.6^\circ\text{C}$) and $q_{\text{rad}} = 7.26\text{ kW/m}^2$. Radiation drops the steady skin temperature by $66\text{ K}$ below $T_{aw}$.

---

## 2. Oblique shocks, shock polars, and wave reflections

[[Introductory Compressible Flow]] introduced the single-turn oblique shock relation: a supersonic stream at $\text{Ma}_1$ deflected through a wedge angle $\theta$ creates a shock at wave angle $\beta$ governed by the $\theta$-$\beta$-$\text{Ma}$ equation:

$$\tan\theta = 2\cot\beta \left[ \frac{\text{Ma}_1^2 \sin^2\beta - 1}{\text{Ma}_1^2 (k + \cos 2\beta) + 2} \right]$$

Every quantity across the oblique shock depends only on the **normal Mach component** $\text{Ma}_{1,n} = \text{Ma}_1 \sin\beta$, and the downstream Mach number is:

$$\text{Ma}_2 = \frac{\text{Ma}_{2,n}}{\sin(\beta - \theta)}$$

For any $\theta < \theta_{\max}(\text{Ma}_1)$, the $\theta$-$\beta$-$\text{Ma}$ equation yields two physical roots: a **weak shock** (smaller $\beta$, usually $\text{Ma}_2 > 1$) and a **strong shock** (larger $\beta$, always $\text{Ma}_2 < 1$). In unconfined external flows, nature almost always selects the weak shock because the downstream pressure matches the lower ambient pressure. The strong shock occurs only when a high downstream back pressure forces it (such as inside a constrained duct or near the nose of a blunt body).

A useful way to track multiple turns and shock interactions is the **pressure-deflection shock polar**, which plots the pressure ratio $P_2/P_1$ (or $\ln(P_2/P_1)$) against flow deflection $\theta$ for a given upstream Mach number $\text{Ma}_1$. All states reachable through a single oblique shock from state 1 lie on a closed loop (the heart-shaped polar). When the flow hits a second wall or reflects off a symmetry plane, the new states lie on a second polar drawn from state 2.

![[supersonic-02-shock-polar-reflection.webp|520]]
*Fig. 2. Left: regular reflection of an incident oblique shock ($\beta_1$) from a flat wall, producing a reflected shock ($\beta_2$) that turns the flow back parallel to the wall. Right: pressure-deflection shock polars for $\text{Ma}_1=2.8$ and the post-shock state $\text{Ma}_2=2.25$ after $\theta=12^\circ$.*

When an oblique shock generated by a wedge of angle $\theta$ strikes a flat wall (or a symmetry centerline between two symmetric wedges), the flow downstream of the incident shock (region 2) is inclined at angle $\theta$ toward the wall. Because the flow cannot penetrate the solid wall, a **reflected shock** must form at the reflection point to turn the flow back through $-\theta$ so that region 3 is once again parallel to the wall.

Two regimes are possible:
1. **Regular reflection:** If $\theta \le \theta_{\max}(\text{Ma}_2)$, a straight reflected oblique shock turns the flow back by $\theta$ at wave angle $\beta_2$ relative to the region-2 streamline (making an angle $\beta_2 - \theta$ with the wall). Notice that $\text{Ma}_2 < \text{Ma}_1$, so the reflected shock angle $\beta_2$ is larger than $\beta_1$, and even if $\beta_2 - \theta$ is close to $\beta_1$, the two waves are not symmetric.
2. **Mach reflection:** Because $\text{Ma}_2 < \text{Ma}_1$, the maximum turning angle after the first shock is smaller than the original maximum turning angle ($\theta_{\max}(\text{Ma}_2) < \theta_{\max}(\text{Ma}_1)$). Whenever $\theta > \theta_{\max}(\text{Ma}_2)$, no attached oblique shock can turn the region-2 flow back parallel to the wall. Instead, the reflection point lifts off the wall and forms a nearly normal **Mach stem** perpendicular to the wall, joined to the incident and reflected shocks at a **triple point**, with a slip line trailing downstream.

> [!tip] Quick fact
> - Weak vs. strong shock: weak shocks keep $\text{Ma}_2 > 1$ (except in a narrow band just below $\theta_{\max}$) and appear in external wedge flows; strong shocks always produce $\text{Ma}_2 < 1$.
> - Regular reflection fails and transitions to **Mach reflection** whenever the required return turn exceeds $\theta_{\max}(\text{Ma}_2)$, even though $\theta < \theta_{\max}(\text{Ma}_1)$.
> - Across two regular shocks (incident + reflected), static pressure multiplies ($P_3/P_1 = (P_2/P_1)(P_3/P_2)$) while stagnation pressure drops twice.

### 2.1 Worked examples

> [!example] Worked Example 3. Regular oblique shock reflection from a flat wall
> A supersonic air stream at $\text{Ma}_1 = 2.8$ and $P_1 = 50\text{ kPa}$ passes a wedge of half-angle $\theta = 12^\circ$. The weak oblique shock strikes a flat horizontal wall downstream and reflects regularly. Find (a) the incident wave angle $\beta_1$, $\text{Ma}_2$, and $P_2$, (b) the maximum turning angle $\theta_{\max}(\text{Ma}_2)$, and (c) the reflected wave angle $\beta_2$, the angle of the reflected shock relative to the wall, $\text{Ma}_3$, and $P_3$.
>
> **Basis:** $k=1.4$, weak-shock branch at both turns.
>
> **(a) Incident oblique shock ($\text{Ma}_1 = 2.8$, $\theta = 12^\circ$).**
> Solving the $\theta$-$\beta$-$\text{Ma}$ relation gives the weak root $\beta_1 = 30.83^\circ$:
> $$\text{Ma}_{1,n} = 2.8 \sin(30.83^\circ) = 1.4350$$
> $$\text{Ma}_{2,n} = \sqrt{\frac{1 + 0.2(1.4350)^2}{1.4(1.4350)^2 - 0.2}} = 0.7254$$
> $$\text{Ma}_2 = \frac{0.7254}{\sin(30.83^\circ - 12^\circ)} = \frac{0.7254}{\sin(18.83^\circ)} = 2.2476$$
> $$\frac{P_2}{P_1} = 1 + \frac{2(1.4)}{2.4}\left(1.4350^2 - 1\right) = 2.2356 \implies P_2 = 50(2.2356) = 111.78\text{ kPa}$$
>
> **(b) Check regular reflection feasibility.**
> At $\text{Ma}_2 = 2.2476$, the maximum turning angle is $\theta_{\max}(\text{Ma}_2) = 26.76^\circ > 12^\circ$, so regular reflection is possible.
>
> **(c) Reflected oblique shock ($\text{Ma}_2 = 2.2476$, $\theta = 12^\circ$).**
> Solving $\theta$-$\beta$-$\text{Ma}$ at $\text{Ma}_2 = 2.2476$ and $\theta = 12^\circ$ gives $\beta_2 = 37.12^\circ$ relative to the region-2 streamline.
> - Angle of reflected shock to the horizontal wall: $\beta_2 - \theta = 37.12^\circ - 12^\circ = 25.12^\circ$.
> - Normal Mach component: $\text{Ma}_{2,n}' = 2.2476 \sin(37.12^\circ) = 1.3565$.
> - Post-reflection normal Mach: $\text{Ma}_{3,n} = 0.7589$, so $\text{Ma}_3 = 0.7589 / \sin(37.12^\circ - 12^\circ) = 1.7871$.
> - Pressure ratio: $P_3/P_2 = 1 + (2.8/2.4)(1.3565^2 - 1) = 1.9802$, so $P_3 = 111.78(1.9802) = 221.35\text{ kPa}$ ($P_3/P_1 = 4.427$).
>
> > [!success] Answer
> > (a) $\beta_1 = 30.83^\circ$, $\text{Ma}_2 = 2.248$, $P_2 = 111.8\text{ kPa}$; (b) $\theta_{\max}(\text{Ma}_2) = 26.76^\circ > 12^\circ$ (regular reflection); (c) $\beta_2 = 37.12^\circ$ ($25.12^\circ$ to the wall), $\text{Ma}_3 = 1.787$, $P_3 = 221.4\text{ kPa}$.

> [!example] Worked Example 4. Onset of Mach reflection
> Air at $\text{Ma}_1 = 2.2$ hits a wedge of angle $\theta = 16^\circ$. Determine whether the resulting oblique shock can undergo regular reflection at a flat wall downstream.
>
> **Basis:** $k=1.4$.
>
> **Step 1. Incident shock.**
> At $\text{Ma}_1 = 2.2$, $\theta_{\max}(2.2) = 26.10^\circ > 16^\circ$, so an attached weak oblique shock forms at $\beta_1 = 42.49^\circ$.
> $$\text{Ma}_{1,n} = 2.2 \sin(42.49^\circ) = 1.4860 \implies \text{Ma}_{2,n} = 0.7061 \implies \text{Ma}_2 = \frac{0.7061}{\sin(42.49^\circ - 16^\circ)} = 1.5831$$
>
> **Step 2. Maximum turning angle for region 2.**
> At $\text{Ma}_2 = 1.5831$, the maximum turning angle is $\theta_{\max}(\text{Ma}_2) = 14.23^\circ$.
> Because $\theta = 16^\circ > 14.23^\circ$, no attached oblique shock can turn the region-2 stream back parallel to the wall.
>
> > [!success] Answer
> > Regular reflection is impossible because $\theta = 16^\circ > \theta_{\max}(\text{Ma}_2) = 14.23^\circ$. A **Mach reflection** (with a normal Mach stem at the wall) forms instead.

---

## 3. Prandtl-Meyer expansion and shock-expansion theory

When a supersonic flow turns *away* from itself through an angle $\Delta\theta$, it accelerates smoothly and isentropically across a continuous **Prandtl-Meyer expansion fan** bounded by the upstream Mach wave ($\mu_1 = \arcsin(1/\text{Ma}_1)$) and the downstream Mach wave ($\mu_2 = \arcsin(1/\text{Ma}_2)$). The turning is governed by the Prandtl-Meyer function $\nu(\text{Ma})$:

$$\nu(\text{Ma}) = \sqrt{\frac{k+1}{k-1}}\arctan\sqrt{\frac{k-1}{k+1}(\text{Ma}^2 - 1)} - \arctan\sqrt{\text{Ma}^2 - 1}$$

$$\nu(\text{Ma}_2) = \nu(\text{Ma}_1) + \Delta\theta$$

Because the expansion is isentropic, $P_0$ and $T_0$ stay constant across the fan, so the downstream static pressure and temperature follow directly from the isentropic ratios at $\text{Ma}_2$:

$$\frac{P_2}{P_1} = \left[\frac{1 + \frac{k-1}{2}\text{Ma}_1^2}{1 + \frac{k-1}{2}\text{Ma}_2^2}\right]^{k/(k-1)}$$

Combining oblique shocks (on compression faces) and Prandtl-Meyer fans (on expansion faces) gives **shock-expansion theory**, an exact inviscid method for thin supersonic airfoils with sharp leading edges. Each flat segment of the upper and lower surfaces experiences a uniform static pressure $P_i$. Integrating those surface pressures yields the sectional lift coefficient $c_l$ and **wave-drag coefficient** $c_{d,w}$, which exists even in inviscid supersonic flow because oblique shocks raise entropy and create a rearward pressure component.

![[supersonic-03-shock-expansion-airfoil.webp|520]]
*Fig. 3. Left: wave pattern around a symmetric diamond-wedge airfoil at angle of attack $\alpha$, showing the lower oblique shock, upper leading-edge expansion, shoulder expansion fans, and trailing-edge shocks. Right: comparison of exact shock-expansion theory and Ackeret linearized theory for a flat plate at $\text{Ma}_\infty = 2.5$.*

For a flat-plate airfoil of chord $c$ at angle of attack $\alpha$ (with $P_l$ uniform on the lower surface and $P_u$ uniform on the upper surface):

$$c_n = \frac{P_l - P_u}{\frac{1}{2}k P_\infty \text{Ma}_\infty^2} \qquad c_l = c_n \cos\alpha \qquad c_{d,w} = c_n \sin\alpha$$

For a symmetric diamond-wedge airfoil of half-angle $\varepsilon$ at angle of attack $\alpha$, each surface has a forward half-chord ($u1, l1$) and a rear half-chord ($u2, l2$):

$$c_n = \frac{1}{k\text{Ma}_\infty^2}\left[\left(\frac{P_{l1}}{P_\infty} + \frac{P_{l2}}{P_\infty}\right) - \left(\frac{P_{u1}}{P_\infty} + \frac{P_{u2}}{P_\infty}\right)\right]\cos\varepsilon$$

$$c_a = \frac{1}{k\text{Ma}_\infty^2}\left[\left(\frac{P_{l1}}{P_\infty} - \frac{P_{l2}}{P_\infty}\right) + \left(\frac{P_{u1}}{P_\infty} - \frac{P_{u2}}{P_\infty}\right)\right]\sin\varepsilon$$

$$c_l = c_n \cos\alpha - c_a \sin\alpha \qquad c_{d,w} = c_n \sin\alpha + c_a \cos\alpha$$

When deflections are small ($\alpha, \varepsilon \ll 1$), **Ackeret linearized supersonic theory** replaces shocks and fans with weak acoustic waves ($C_p = \pm 2\delta/\sqrt{\text{Ma}_\infty^2 - 1}$), giving fast closed-form estimates:

$$c_l \approx \frac{4\alpha}{\sqrt{\text{Ma}_\infty^2 - 1}} \qquad c_{d,w,\text{plate}} \approx \frac{4\alpha^2}{\sqrt{\text{Ma}_\infty^2 - 1}} \qquad c_{d,w,\text{diamond}} \approx \frac{4\left(\alpha^2 + \varepsilon^2\right)}{\sqrt{\text{Ma}_\infty^2 - 1}}$$

In all three Ackeret expressions, enter $\alpha$ and $\varepsilon$ in **radians**.

> [!tip] Quick fact
> - Always convert $\alpha$ and $\varepsilon$ to **radians** before plugging into Ackeret's formulas.
> - In supersonic flow, even a zero-thickness flat plate at angle of attack experiences **wave drag** ($c_{d,w} = c_l \tan\alpha$) because the resultant pressure force acts perpendicular to the plate and tilts backward by $\alpha$.
> - Notice from Ackeret's formula that a thin airfoil's lift depends on $\alpha$ alone (independent of thickness $\varepsilon$), while wave drag adds an $\varepsilon^2$ thickness penalty.

### 3.1 Worked examples

> [!example] Worked Example 5. Flat-plate supersonic airfoil (shock-expansion vs. Ackeret)
> A thin flat plate flies at $\text{Ma}_\infty = 2.5$ at angle of attack $\alpha = 8^\circ$. Find $c_l$, $c_{d,w}$, and the inviscid lift-to-drag ratio $L/D$ using (a) exact shock-expansion theory and (b) Ackeret linearized theory.
>
> **Basis:** $k=1.4$, $\text{Ma}_\infty = 2.5$, $\alpha = 8^\circ = 0.13963\text{ rad}$.
>
> **(a) Exact shock-expansion theory.**
> - *Lower surface* (compression turn $\theta = 8^\circ$): solving $\theta$-$\beta$-$\text{Ma}$ gives $\beta_l = 30.01^\circ$, so $\text{Ma}_{1,n} = 2.5\sin(30.01^\circ) = 1.2505$ and
> $$\frac{P_l}{P_\infty} = 1 + \frac{2(1.4)}{2.4}\left(1.2505^2 - 1\right) = 1.6568$$
> - *Upper surface* (Prandtl-Meyer expansion $\Delta\theta = 8^\circ$): at $\text{Ma}_\infty = 2.5$, $\nu_1 = 39.12^\circ$. Adding $8^\circ$ gives $\nu_2 = 47.12^\circ$, which inverts to $\text{Ma}_u = 2.8670$. By isentropic expansion:
> $$\frac{P_u}{P_\infty} = \left[\frac{1 + 0.2(2.5)^2}{1 + 0.2(2.8670)^2}\right]^{3.5} = \left(\frac{2.250}{2.6440}\right)^{3.5} = 0.5686$$
> - *Force coefficients:*
> $$c_n = \frac{1.6568 - 0.5686}{0.5(1.4)(2.5)^2} = \frac{1.0882}{4.375} = 0.2487$$
> $$c_l = 0.2487\cos 8^\circ = 0.2463 \qquad c_{d,w} = 0.2487\sin 8^\circ = 0.03462 \qquad \frac{L}{D} = \frac{1}{\tan 8^\circ} = 7.12$$
>
> **(b) Ackeret linearized theory.**
> $$\sqrt{\text{Ma}_\infty^2 - 1} = \sqrt{2.5^2 - 1} = 2.2913$$
> $$c_l = \frac{4(0.13963)}{2.2913} = 0.2438 \qquad c_{d,w} = \frac{4(0.13963)^2}{2.2913} = 0.03403$$
>
> > [!success] Answer
> > Shock-expansion gives $c_l = 0.2463$, $c_{d,w} = 0.03462$, $L/D = 7.12$; Ackeret predicts $c_l = 0.2438$ ($1.0\%$ low) and $c_{d,w} = 0.03403$ ($1.7\%$ low).

> [!example] Worked Example 6. Symmetric diamond-wedge airfoil
> A symmetric diamond-wedge airfoil with half-angle $\varepsilon = 5^\circ$ flies at $\text{Ma}_\infty = 2.2$ and $\alpha = 6^\circ$. Compute $c_l$, $c_{d,w}$, and $L/D$ by shock-expansion theory, and compare with Ackeret theory.
>
> **Basis:** $k=1.4$, $\varepsilon = 5^\circ = 0.08727\text{ rad}$, $\alpha = 6^\circ = 0.10472\text{ rad}$.
>
> **Step 1. Upper surface.**
> - Forward upper face turns away from freestream by $\alpha - \varepsilon = 6^\circ - 5^\circ = 1^\circ$ (expansion): $\nu(2.2) = 31.73^\circ \implies \nu_{u1} = 32.73^\circ \implies \text{Ma}_{u1} = 2.2388$ and $P_{u1}/P_\infty = 0.9411$.
> - Rear upper face turns away at the shoulder by $2\varepsilon = 10^\circ$ (expansion): $\nu_{u2} = 42.73^\circ \implies \text{Ma}_{u2} = 2.6593$ and $P_{u2}/P_\infty = 0.4890$.
>
> **Step 2. Lower surface.**
> - Forward lower face compresses the flow by $\alpha + \varepsilon = 6^\circ + 5^\circ = 11^\circ$ (oblique shock): $\beta = 36.81^\circ$, $\text{Ma}_{1,n} = 1.3182$, $\text{Ma}_{l1} = 1.7843$, $P_{l1}/P_\infty = 1.8605$.
> - Rear lower face expands at the shoulder by $2\varepsilon = 10^\circ$: $\nu(1.7843) = 20.26^\circ \implies \nu_{l2} = 30.26^\circ \implies \text{Ma}_{l2} = 2.1441$ and $P_{l2}/P_\infty = 1.0652$.
>
> **Step 3. Lift and wave drag.**
> $$c_n = \frac{(1.8605 + 1.0652) - (0.9411 + 0.4890)}{1.4(2.2)^2}\cos 5^\circ = \frac{1.4956}{6.776}(0.99619) = 0.2199$$
> $$c_a = \frac{(1.8605 - 1.0652) + (0.9411 - 0.4890)}{1.4(2.2)^2}\sin 5^\circ = \frac{1.2474}{6.776}(0.08716) = 0.01604$$
> $$c_l = 0.2199\cos 6^\circ - 0.01604\sin 6^\circ = 0.2178$$
> $$c_{d,w} = 0.2199\sin 6^\circ + 0.01604\cos 6^\circ = 0.03909 \qquad \frac{L}{D} = \frac{0.2178}{0.03909} = 5.57$$
> Ackeret theory gives $c_l = 4(0.10472)/\sqrt{2.2^2 - 1} = 0.2138$ and $c_{d,w} = 4(0.10472^2 + 0.08727^2)/\sqrt{2.2^2 - 1} = 0.03793$.
>
> > [!success] Answer
> > Shock-expansion: $c_l = 0.2178$, $c_{d,w} = 0.03909$, $L/D = 5.57$. Ackeret: $c_l = 0.2138$, $c_{d,w} = 0.03793$.

---

## 4. Fanno flow: adiabatic constant-area duct flow with friction

Now turn from external waves to internal duct flow. Consider steady, one-dimensional flow of an ideal gas in a **constant-area adiabatic duct with wall friction**, called **Fanno flow**. Because the duct is insulated and does no shaft work, the stagnation temperature $T_0$ stays constant everywhere along the pipe. Mass conservation keeps the mass flux $G = \dot{m}/A = \rho V$ constant. Wall shear stress $\tau_w$ opposes the motion, so the momentum equation reads:

$$dP + \rho V\,dV + \frac{4\tau_w}{D}\,dx = 0 \qquad \text{with } \tau_w = \frac{f_D}{8}\rho V^2 = \frac{f_F}{2}\rho V^2$$

Notice the two friction-factor conventions used in engineering: the **Darcy friction factor** $f_D$ (from Moody charts) and the **Fanning friction factor** $f_F = f_D / 4$. Most compressible-flow textbooks write the dimensionless friction group as $4fL/D$, where $f = f_F$ is the Fanning factor, so $4f_F L/D = f_D L/D$. Always check which factor a problem states before plugging in.

By the Second Law, wall friction is irreversible, so entropy $s$ must increase in the flow direction ($ds \ge 0$). On an $h$-$s$ (or $T$-$s$) diagram, the locus of states satisfying constant $h_0$ and constant $G$ is the **Fanno line**. Its entropy reaches a maximum at $\text{Ma}=1$:
- On the **subsonic branch** ($\text{Ma} < 1$), increasing entropy moves the state to the right and downward: **Mach number increases**, static pressure and static temperature **drop**, and velocity **rises** toward $\text{Ma}=1$.
- On the **supersonic branch** ($\text{Ma} > 1$), increasing entropy moves the state to the right and upward: **Mach number decreases**, static pressure and static temperature **rise**, and velocity **drops** toward $\text{Ma}=1$.

In both branches, friction drives the flow toward $\text{Ma}=1$. Stagnation pressure $P_0$ always drops because $ds = -R\ln(P_{02}/P_{01}) > 0$.

> [!info] Fanno flow functions ($k=1.4$ ideal gas, $T_0 = \text{const}$)
> Using the sonic state ($\text{Ma}=1$, superscript $*$) as the reference state:
>
> $$\frac{T}{T^*} = \frac{k+1}{2 + (k-1)\text{Ma}^2} \qquad \frac{P}{P^*} = \frac{1}{\text{Ma}}\sqrt{\frac{k+1}{2 + (k-1)\text{Ma}^2}}$$
>
> $$\frac{V}{V^*} = \text{Ma}\sqrt{\frac{k+1}{2 + (k-1)\text{Ma}^2}} \qquad \frac{P_0}{P_0^*} = \frac{1}{\text{Ma}}\left[\frac{2 + (k-1)\text{Ma}^2}{k+1}\right]^{\frac{k+1}{2(k-1)}}$$
>
> Integrating the momentum equation from $\text{Ma}$ to $\text{Ma}=1$ defines the **maximum dimensionless duct length** $4fL^*/D$ (or $f_D L^*/D$):
>
> $$\frac{4fL^*}{D} = \frac{1 - \text{Ma}^2}{k\text{Ma}^2} + \frac{k+1}{2k}\ln\left[\frac{(k+1)\text{Ma}^2}{2 + (k-1)\text{Ma}^2}\right]$$
>
> Between any two duct stations $1$ and $2$ separated by length $L$ with no shock in between:
>
> $$\frac{4fL}{D} = \left(\frac{4fL^*}{D}\right)_1 - \left(\frac{4fL^*}{D}\right)_2$$
>
> *(Anderson Ch. 4; Shapiro Vol. 1, Ch. 6, pp. 159-185)*

![[supersonic-04-fanno-line-functions.webp|520]]
*Fig. 4. Left: Fanno line in $T/T_0$ versus $\Delta s/c_p$ showing the subsonic and supersonic branches converging on the maximum-entropy sonic point ($\text{Ma}=1$). Right: Fanno property ratios $T/T^*$, $P/P^*$, $P_0/P_0^*$, and $4fL^*/D$ for $k=1.4$.*

| $\text{Ma}$ | $T/T^*$ | $P/P^*$ | $P_0/P_0^*$ | $V/V^*$ | $4fL^*/D$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0.10 | 1.1976 | 10.9435 | 5.8218 | 0.1094 | 66.9216 |
| 0.20 | 1.1905 | 5.4554 | 2.9635 | 0.2182 | 14.5333 |
| 0.25 | 1.1852 | 4.3546 | 2.4027 | 0.2722 | 8.4834 |
| 0.30 | 1.1788 | 3.6191 | 2.0351 | 0.3257 | 5.2993 |
| 0.40 | 1.1628 | 2.6958 | 1.5901 | 0.4313 | 2.3085 |
| 0.50 | 1.1429 | 2.1381 | 1.3398 | 0.5345 | 1.0691 |
| 0.60 | 1.1194 | 1.7634 | 1.1882 | 0.6348 | 0.4908 |
| 0.70 | 1.0929 | 1.4935 | 1.0944 | 0.7318 | 0.2081 |
| 0.80 | 1.0638 | 1.2893 | 1.0382 | 0.8251 | 0.0723 |
| 0.90 | 1.0327 | 1.1291 | 1.0089 | 0.9146 | 0.0145 |
| 1.00 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 |
| 1.20 | 0.9317 | 0.8044 | 1.0304 | 1.1583 | 0.0336 |
| 1.50 | 0.8276 | 0.6065 | 1.1762 | 1.3646 | 0.1361 |
| 2.00 | 0.6667 | 0.4082 | 1.6875 | 1.6330 | 0.3050 |
| 2.50 | 0.5333 | 0.2921 | 2.6367 | 1.8257 | 0.4320 |
| 3.00 | 0.4286 | 0.2182 | 4.2346 | 1.9640 | 0.5222 |
| 4.00 | 0.2857 | 0.1336 | 10.7188 | 2.1381 | 0.6331 |

*Table 1. Fanno flow functions for an ideal gas with $k=1.4$.*

What happens if a pipe is longer than $L_1^*$? The flow **chokes**: it cannot reach $\text{Ma}=1$ before the exit and then continue past it. In a subsonic pipe fed from a fixed reservoir, adding length beyond $L_1^*$ forces the inlet Mach number $\text{Ma}_1$ and mass flow rate $\dot{m}$ to **drop** so that $\text{Ma}=1$ occurs right at the pipe exit. In a supersonic duct, adding length or raising the back pressure pushes a **normal shock** into the duct. Upstream of the shock, the flow decelerates along the supersonic Fanno branch; across the shock, it jumps discontinuously to the subsonic Fanno branch at the same $T_0$ and $G$; downstream of the shock, it accelerates along the subsonic branch toward the exit.

> [!tip] Quick fact
> - Friction **accelerates** subsonic flow and **decelerates** supersonic flow, always pushing $\text{Ma} \to 1$.
> - Check friction factor convention every time: $4f_F L/D = f_D L/D$. If a problem gives Darcy $f_D = 0.020$, then $4fL/D = 0.020(L/D)$, not $4(0.020)(L/D)$.
> - Across a normal shock inside a Fanno duct, $T^*$ stays the same (since $T_0$ is constant), while $P^*$ and $P_0^*$ increase in inverse proportion to the stagnation pressure ratio across the shock.

### 4.1 Worked examples

> [!example] Worked Example 7. Subsonic Fanno flow in a gas pipeline
> Air enters a horizontal insulated pipe of diameter $D = 0.050\text{ m}$ and length $L = 12\text{ m}$ at $\text{Ma}_1 = 0.25$, $T_1 = 300\text{ K}$, and $P_1 = 400\text{ kPa}$. The average Darcy friction factor is $f_D = 0.020$ ($f_F = 0.005$). Find (a) the choking length $L_1^*$, (b) the exit Mach number $\text{Ma}_2$, and (c) the exit static temperature $T_2$, static pressure $P_2$, and stagnation pressure $P_{02}$.
>
> **Basis:** $k=1.4$, Fanno flow, $4f_F = f_D = 0.020$.
>
> **(a) Choking length at inlet.**
> From Table 1 (or the Fanno length equation) at $\text{Ma}_1 = 0.25$:
> $$\left(\frac{4fL^*}{D}\right)_1 = 8.4834 \implies L_1^* = \frac{8.4834(0.050)}{0.020} = 21.21\text{ m}$$
> Because $L = 12\text{ m} < 21.21\text{ m}$, the pipe is not choked.
>
> **(b) Exit Mach number.**
> $$\frac{4fL}{D} = f_D\frac{L}{D} = 0.020\left(\frac{12}{0.050}\right) = 4.80$$
> $$\left(\frac{4fL^*}{D}\right)_2 = 8.4834 - 4.80 = 3.6834$$
> Solving the Fanno length equation for $(4fL^*/D)_2 = 3.6834$ gives $\text{Ma}_2 = 0.3422$.
>
> **(c) Exit properties.**
> At $\text{Ma}_1 = 0.25$: $T_1/T^* = 1.1852$, $P_1/P^* = 4.3546$, $P_{01}/P_0^* = 2.4027$.
> At $\text{Ma}_2 = 0.3422$: $T_2/T^* = 1.1725$, $P_2/P^* = 3.1640$, $P_{02}/P_0^* = 1.8126$.
> $$T_2 = T_1\frac{T_2/T^*}{T_1/T^*} = 300\left(\frac{1.1725}{1.1852}\right) = 296.80\text{ K}$$
> $$P_2 = P_1\frac{P_2/P^*}{P_1/P^*} = 400\left(\frac{3.1640}{4.3546}\right) = 290.66\text{ kPa}$$
> Using isentropic inlet $P_{01} = 400\left[1 + 0.2(0.25)^2\right]^{3.5} = 417.78\text{ kPa}$:
> $$P_{02} = P_{01}\frac{P_{02}/P_0^*}{P_{01}/P_0^*} = 417.78\left(\frac{1.8126}{2.4027}\right) = 315.19\text{ kPa}$$
>
> > [!success] Answer
> > (a) $L_1^* = 21.21\text{ m}$; (b) $\text{Ma}_2 = 0.3422$; (c) $T_2 = 296.8\text{ K}$, $P_2 = 290.7\text{ kPa}$, $P_{02} = 315.2\text{ kPa}$.

> [!example] Worked Example 8. Supersonic Fanno duct with an internal normal shock
> Air enters a constant-area adiabatic duct ($D = 0.040\text{ m}$, Darcy $f_D = 0.016$) at $\text{Ma}_1 = 2.4$. A normal shock stands at $x = 0.80\text{ m}$ downstream of the inlet. Find (a) the Mach number just upstream of the shock, $\text{Ma}_{s1}$, (b) the Mach number just downstream of the shock, $\text{Ma}_{s2}$, and (c) the maximum additional duct length $L_{\text{rem,max}}$ downstream of the shock before the exit chokes.
>
> **Basis:** $k=1.4$, $4f_F = f_D = 0.016$.
>
> **(a) Upstream of the shock ($0 \le x \le 0.80\text{ m}$).**
> At $\text{Ma}_1 = 2.4$, $(4fL^*/D)_1 = 0.4099$ ($L_1^* = 0.4099 \times 0.040 / 0.016 = 1.025\text{ m}$).
> Over $x = 0.80\text{ m}$:
> $$\frac{4fx}{D} = 0.016\left(\frac{0.80}{0.040}\right) = 0.3200$$
> $$\left(\frac{4fL^*}{D}\right)_{s1} = 0.4099 - 0.3200 = 0.0899 \implies \text{Ma}_{s1} = 1.3724$$
>
> **(b) Across the normal shock.**
> $$\text{Ma}_{s2} = \sqrt{\frac{1 + 0.2(1.3724)^2}{1.4(1.3724)^2 - 0.2}} = 0.7516$$
>
> **(c) Maximum remaining subsonic duct length.**
> At $\text{Ma}_{s2} = 0.7516$, $(4fL^*/D)_{s2} = 0.1251$:
> $$L_{\text{rem,max}} = \frac{0.1251(0.040)}{0.016} = 0.313\text{ m}$$
>
> > [!success] Answer
> > (a) $\text{Ma}_{s1} = 1.372$; (b) $\text{Ma}_{s2} = 0.752$; (c) $L_{\text{rem,max}} = 0.313\text{ m}$ (total max duct length $1.113\text{ m}$).

---

## 5. Rayleigh flow extensions and Fanno-Rayleigh-shock interactions

[[Introductory Compressible Flow]] introduced **Rayleigh flow**: frictionless, constant-area duct flow with heat addition or rejection. On the $T$-$s$ diagram, both Fanno flow (friction, adiabatic) and Rayleigh flow (heat transfer, frictionless) form smooth curves whose maximum entropy occurs at $\text{Ma}=1$. There is one key geometric difference between them:
- In **Fanno flow**, $T_0$ is constant, so the maximum static temperature $T_{\max}$ occurs at $\text{Ma} \to 0$ ($T \to T_0$), and entropy peaks at $\text{Ma}=1$.
- In **Rayleigh flow**, $T_0$ changes with heat addition ($q = c_p(T_{02}-T_{01})$). Static temperature reaches its maximum at $\text{Ma} = 1/\sqrt{k}$ ($\approx 0.845$ for air), while $T_0$ and entropy $s$ peak at $\text{Ma} = 1$. Between $\text{Ma}=1/\sqrt{k}$ and $\text{Ma}=1$, heating a subsonic gas causes its static temperature to **drop** because kinetic energy grows faster than heat is added.

![[supersonic-05-fanno-rayleigh-comparison.webp|480]]
*Fig. 5. Comparison of Fanno and Rayleigh lines on a dimensionless $T/T^*$ versus $\Delta s/c_p$ diagram for $k=1.4$. Both curves reach maximum entropy at $\text{Ma}=1$; the normal shock jumps from the supersonic intersection to the subsonic intersection.*

A classic plant and propulsion problem couples an **isentropic converging nozzle** to a **constant-area Fanno pipe** discharging into a receiver at back pressure $P_b$. When $P_b$ is low enough, choking occurs at the **pipe exit** ($\text{Ma}_2 = 1$), not at the nozzle throat. That exit choke fixes $\text{Ma}_1 < 1$ at the pipe inlet via $(4fL^*/D)_1 = 4fL/D$, which in turn fixes the mass flow rate $\dot{m}$ below the nozzle's ideal frictionless choked flow.

> [!tip] Quick fact
> - In a converging nozzle plus Fanno pipe, **choking occurs at the pipe exit first** ($\text{Ma}_2 = 1$), so the nozzle exit stays subsonic ($\text{Ma}_1 < 1$).
> - The flow is choked whenever the back pressure $P_b \le P_2^*$. Lowering $P_b$ further does not increase $\dot{m}$.
> - In Rayleigh flow, heating always pushes $\text{Ma} \to 1$, whereas cooling pulls $\text{Ma}$ away from $1$.

### 5.1 Worked example

> [!example] Worked Example 9. Converging nozzle feeding a Fanno pipe
> Air from a large reservoir at $P_0 = 500\text{ kPa}$ and $T_0 = 400\text{ K}$ flows isentropically through a converging nozzle into a constant-area insulated pipe of diameter $D = 0.040\text{ m}$ and length $L = 3.0\text{ m}$ with Darcy friction factor $f_D = 0.020$. The pipe discharges into a receiver at $P_b = 150\text{ kPa}$. Determine whether the system is choked and find the mass flow rate $\dot{m}$.
>
> **Basis:** $k=1.4$, $R = 287\text{ J/(kg}\cdot\text{K)}$, $4f_F = f_D = 0.020$.
>
> **Step 1. Assume the pipe exit is choked ($\text{Ma}_2 = 1$).**
> $$\frac{4fL}{D} = 0.020\left(\frac{3.0}{0.040}\right) = 1.50$$
> For $\text{Ma}_2 = 1$, $(4fL^*/D)_1 = 1.50$, which solves to $\text{Ma}_1 = 0.4557$.
>
> **Step 2. Check the exit pressure $P_2 = P^*$ against $P_b$.**
> Since the converging nozzle is isentropic, $P_{01} = P_0 = 500\text{ kPa}$ and $T_{01} = T_0 = 400\text{ K}$.
> At $\text{Ma}_1 = 0.4557$:
> $$P_1 = \frac{500}{\left[1 + 0.2(0.4557)^2\right]^{3.5}} = \frac{500}{1.1530} = 433.64\text{ kPa}$$
> From the Fanno pressure ratio at $\text{Ma}_1 = 0.4557$, $P_1/P^* = 2.3555$:
> $$P_2 = P^* = \frac{433.64}{2.3555} = 184.08\text{ kPa}$$
> Because $P^* = 184.08\text{ kPa} > P_b = 150\text{ kPa}$, the pipe exit is indeed choked at $\text{Ma}_2 = 1$ (with expansion waves adjusting the jet outside the exit).
>
> **Step 3. Mass flow rate.**
> $$T_1 = \frac{400}{1 + 0.2(0.4557)^2} = 384.05\text{ K}$$
> $$\rho_1 = \frac{P_1}{R T_1} = \frac{433\,640}{287(384.05)} = 3.934\text{ kg/m}^3$$
> $$V_1 = \text{Ma}_1\sqrt{kRT_1} = 0.4557\sqrt{1.4(287)(384.05)} = 179.01\text{ m/s}$$
> $$A = \frac{\pi}{4}(0.040)^2 = 1.2566\times 10^{-3}\text{ m}^2$$
> $$\dot{m} = \rho_1 A V_1 = 3.934(1.2566\times 10^{-3})(179.01) = 0.8849\text{ kg/s}$$
>
> > [!success] Answer
> > The pipe is choked at its exit ($P^* = 184.1\text{ kPa} > P_b = 150\text{ kPa}$) and the mass flow rate is $\dot{m} = 0.885\text{ kg/s}$.

---

## 6. Self-checks

> [!question]- Check 1. Adiabatic wall temperature vs. stagnation temperature
> Air at $\text{Ma}_\infty = 2.0$ and $T_\infty = 342.2\text{ K}$ flows over an insulated plate with recovery factor $r = 0.84$. Find $T_0$ and $T_{aw}$.
>
> > [!success]- Answer
> > $$T_0 = 342.2\left[1 + 0.2(2.0)^2\right] = 616.0\text{ K}$$
> > $$T_{aw} = 342.2\left[1 + 0.84(0.2)(2.0)^2\right] = 572.4\text{ K}$$

> [!question]- Check 2. Why Mach reflection occurs
> If an incident oblique shock at $\text{Ma}_1 = 2.5$ turns a flow by $\theta = 18^\circ$, why can a regular reflection fail even though $\theta < \theta_{\max}(2.5)$?
>
> > [!success]- Answer
> > Across the incident shock, the Mach number drops ($\text{Ma}_2 < \text{Ma}_1$), which lowers the maximum turning angle $\theta_{\max}(\text{Ma}_2)$. Whenever the required return deflection $\theta$ exceeds $\theta_{\max}(\text{Ma}_2)$, an attached reflected shock cannot turn the flow parallel to the wall, so a normal Mach stem forms.

> [!question]- Check 3. Maximum Prandtl-Meyer turning angle
> What is the theoretical maximum Prandtl-Meyer turning angle $\nu_{\max}$ as $\text{Ma} \to \infty$ for $k = 1.4$?
>
> > [!success]- Answer
> > As $\text{Ma} \to \infty$, both $\arctan$ terms approach $\pi/2$:
> > $$\nu_{\max} = \left(\sqrt{\frac{k+1}{k-1}} - 1\right)\frac{\pi}{2} = \left(\sqrt{6} - 1\right)(90^\circ) = 130.45^\circ$$

> [!question]- Check 4. Subsonic Fanno pipe length
> Air enters a $D = 0.025\text{ m}$ insulated pipe with Darcy friction factor $f_D = 0.020$ at $\text{Ma}_1 = 0.40$ and exits at $\text{Ma}_2 = 0.80$. Find the pipe length $L$.
>
> > [!success]- Answer
> > From Table 1: $(4fL^*/D)_1 = 2.3085$ and $(4fL^*/D)_2 = 0.0723$.
> > $$\frac{4fL}{D} = 2.3085 - 0.0723 = 2.2362 \implies L = \frac{2.2362(0.025)}{0.020} = 2.795\text{ m}$$

> [!question]- Check 5. Supersonic Fanno direction of change
> In supersonic Fanno flow without a shock, do static pressure $P$, static temperature $T$, and stagnation pressure $P_0$ increase or decrease along the pipe?
>
> > [!success]- Answer
> > Static pressure $P$ and static temperature $T$ **increase** (because friction decelerates the supersonic stream toward $\text{Ma}=1$), while stagnation pressure $P_0$ **decreases** (because friction generates entropy).

> [!question]- Check 6. Rayleigh static temperature peak
> In subsonic Rayleigh heating of air ($k=1.4$), between what Mach numbers does adding heat cause the static temperature $T$ to fall?
>
> > [!success]- Answer
> > Between $\text{Ma} = 1/\sqrt{k} = 0.845$ and $\text{Ma} = 1.0$. Above $0.845$, the drop in static enthalpy needed to accelerate the flow outpaces the heat added.

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Pattern 1: Aerodynamic heating ($T_{aw}$ and $q_w$).**
   Compute $T_{aw} = T_\infty\left[1 + r\frac{k-1}{2}\text{Ma}_\infty^2\right]$ with $r = \text{Pr}^{1/2}$ (laminar) or $\text{Pr}^{1/3}$ (turbulent), then compute $q_w = h(T_{aw} - T_w)$. Never plug $T_\infty$ into Newton's cooling law at supersonic speed.
2. **Pattern 2: Oblique shock reflection check.**
   Solve $\theta$-$\beta$-$\text{Ma}$ at $(\text{Ma}_1, \theta)$ to get $\text{Ma}_{1,n} = \text{Ma}_1\sin\beta_1$ and $\text{Ma}_2$. Compare $\theta$ to $\theta_{\max}(\text{Ma}_2)$: if $\theta \le \theta_{\max}(\text{Ma}_2)$, solve $\theta$-$\beta$-$\text{Ma}$ a second time at $(\text{Ma}_2, \theta)$ to get $\beta_2$; if $\theta > \theta_{\max}(\text{Ma}_2)$, report Mach reflection.
3. **Pattern 3: Supersonic airfoil lift and wave drag.**
   For quick estimates with small angles, convert $\alpha$ and $\varepsilon$ to radians and use Ackeret: $c_l = 4\alpha/\sqrt{\text{Ma}_\infty^2 - 1}$ and $c_{d,w} = 4(\alpha^2+\varepsilon^2)/\sqrt{\text{Ma}_\infty^2 - 1}$. For exact shock-expansion, compute $P_l/P_\infty$ via oblique shock and $P_u/P_\infty$ via $\nu(\text{Ma}_2) = \nu(\text{Ma}_1) + \Delta\theta$.
4. **Pattern 4: Fanno pipe length and choking.**
   Confirm whether the given friction factor is Darcy ($f_D$) or Fanning ($f_F = f_D/4$) so $4fL/D = f_D L/D$. Find $(4fL^*/D)_1$, subtract $4fL/D$ to get $(4fL^*/D)_2$, look up $\text{Ma}_2$, and ratio $T, P, P_0$ through their $*$ values. For a nozzle + Fanno pipe, test $\text{Ma}_2 = 1$ first and compare $P^*$ against $P_b$.

---

## Appendix A. Formula sheet

| Relation | Formula | Notes |
| :--- | :--- | :--- |
| Adiabatic wall temperature | $T_{aw} = T_\infty\left[1 + r\frac{k-1}{2}\text{Ma}_\infty^2\right]$ | $r = \text{Pr}^{1/2}$ lam., $\text{Pr}^{1/3}$ turb. |
| Convective heat flux | $q_w = h(T_{aw} - T_w)$ | Positive into wall |
| Eckert reference temp. | $T^* = T_\infty + 0.50(T_w - T_\infty) + 0.22(T_{aw} - T_\infty)$ | Property evaluation |
| Radiation equilibrium | $h(T_{aw} - T_{w,\text{eq}}) = \varepsilon\sigma(T_{w,\text{eq}}^4 - T_{\text{surr}}^4)$ | $\sigma = 5.670\times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$ |
| Oblique shock normal Mach | $\text{Ma}_{1,n} = \text{Ma}_1\sin\beta$, $\text{Ma}_2 = \text{Ma}_{2,n}/\sin(\beta-\theta)$ | Weak root for external flow |
| Prandtl-Meyer turning | $\nu(\text{Ma}_2) = \nu(\text{Ma}_1) + \Delta\theta$ | Isentropic expansion |
| Ackeret airfoil lift & drag | $c_l = \frac{4\alpha}{\sqrt{\text{Ma}_\infty^2-1}}$, $c_{d,w} = \frac{4(\alpha^2+\varepsilon^2)}{\sqrt{\text{Ma}_\infty^2-1}}$ | $\alpha, \varepsilon$ in radians |
| Fanno length relation | $\frac{4fL}{D} = \left(\frac{4fL^*}{D}\right)_1 - \left(\frac{4fL^*}{D}\right)_2$ | $4f_F = f_D$ (Darcy) |
| Fanno temperature ratio | $\frac{T}{T^*} = \frac{k+1}{2 + (k-1)\text{Ma}^2}$ | Constant $T_0$ |
| Fanno pressure ratio | $\frac{P}{P^*} = \frac{1}{\text{Ma}}\sqrt{\frac{k+1}{2 + (k-1)\text{Ma}^2}}$ | Drops subsonic, rises supersonic |

---

## Appendix B. Board traps

1. **Confusing Darcy and Fanning friction factors.** Moody charts give Darcy $f_D = 4f_F$. Always verify whether $4fL/D$ already uses Fanning $f_F$ or if $f_D L/D$ is required; mixing them up shifts the pipe length by a factor of $4$.
2. **Degrees instead of radians in Ackeret theory.** $c_l = 4\alpha/\sqrt{\text{Ma}_\infty^2 - 1}$ requires $\alpha$ and $\varepsilon$ in radians. Leaving $\alpha = 8^\circ$ in degrees inflates $c_l$ by $57.3\times$.
3. **Using $T_\infty$ in high-speed heat transfer.** At $\text{Ma}_\infty > 0.3$, viscous dissipation heats the boundary layer, so $q_w = h(T_{aw} - T_w)$, not $h(T_\infty - T_w)$.
4. **Assuming symmetric shock reflection.** Across the first shock $\text{Ma}_2 < \text{Ma}_1$, so the reflected wave angle $\beta_2$ is larger than $\beta_1$ and the angle to the wall ($\beta_2 - \theta$) differs from $\beta_1$.
5. **Forgetting that friction accelerates subsonic flow.** Subsonic Fanno flow accelerates toward $\text{Ma}=1$ while $P$ and $T$ drop; supersonic Fanno flow decelerates toward $\text{Ma}=1$ while $P$ and $T$ rise.

---

## Appendix C. Source index

### Authoritative references
- John D. Anderson, Jr., *Modern Compressible Flow: With Historical Perspective*, 4th ed., McGraw-Hill (2021): Ch. 4 (Oblique Shock and Expansion Waves), Ch. 9 (Shock-Expansion and Linearized Theory), Ch. 10 (Viscous Flow and Aerodynamic Heating).
- Ascher H. Shapiro, *The Dynamics and Thermodynamics of Compressible Fluid Flow*, Vol. 1, Ronald Press (1953): Ch. 6 (Fanno Flow), Ch. 7 (Rayleigh Flow), Ch. 16 (Oblique Shocks and Reflections).
- Yunus A. Cengel and Michael A. Boles, *Thermodynamics: An Engineering Approach*, 8th ed., McGraw-Hill (2015): Ch. 17 (Compressible Flow).
- Ames Research Staff, *Equations, Tables, and Charts for Compressible Flow*, NACA Report 1135 (1953).

### Figures
- `supersonic-01-aerothermodynamic-bl.webp`: Boundary-layer temperature profile (adiabatic vs. cooled wall) and $T_{aw}(\text{Ma}_\infty)$ for laminar ($\text{Pr}^{1/2}$) and turbulent ($\text{Pr}^{1/3}$) air at $T_\infty=216.65\text{ K}$.
- `supersonic-02-shock-polar-reflection.webp`: Regular oblique shock reflection geometry and $\ln(P_2/P_1)$-$\theta$ shock polars at $\text{Ma}_1=2.8$ and $\text{Ma}_2=2.25$.
- `supersonic-03-shock-expansion-airfoil.webp`: Diamond-wedge supersonic wave pattern and $c_l, c_{d,w}$ comparison between shock-expansion and Ackeret theory at $\text{Ma}_\infty=2.5$.
- `supersonic-04-fanno-line-functions.webp`: Fanno line on $T/T_0$-$\Delta s/c_p$ and Fanno dimensionless functions $T/T^*$, $P/P^*$, $P_0/P_0^*$, $4fL^*/D$ for $k=1.4$.
- `supersonic-05-fanno-rayleigh-comparison.webp`: Fanno vs. Rayleigh curves on $T/T^*$-$\Delta s/c_p$ showing the normal-shock jump between supersonic and subsonic intersections.
