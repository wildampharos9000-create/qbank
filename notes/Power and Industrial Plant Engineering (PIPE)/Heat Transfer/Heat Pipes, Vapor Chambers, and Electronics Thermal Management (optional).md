---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Heat exchangers"
subtopic:
  - "Boiling & condensation"
  - "Heat pipes & vapor chambers"
  - "Electronics thermal management"
board-subject: PIPE
semester: 3rd Year - 1st Semester
status: unread
needs:
  - "[[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]]"
concepts:
  - Closed two-phase heat pipe cycle (evaporator, adiabatic, condenser) and effective thermal conductivity
  - Working fluid selection, container compatibility, and capillary Merit number M
  - Wick structures (screen mesh, sintered powder, axial grooves), porosity, permeability K, and effective pore radius r_eff
  - Young-Laplace capillary pumping head, Darcy liquid pressure drop, laminar vapor pressure drop, and capillary limit
  - Operating limits envelope (viscous, sonic, entrainment, capillary, and boiling limits) and two-phase thermosyphons
  - Vapor chambers (planar 2D heat pipes) vs. solid metal spreaders and Lee-Song-Au spreading resistance
  - Electronics junction-to-ambient thermal resistance network (theta_JC, theta_CS, theta_SA, theta_JA vs. Psi_JT)
  - Thermal interface materials (TIMs), bond line thickness (BLT), interfacial contact resistance, and ASTM D5470
  - Plate-fin heat sink sizing, fin efficiency, overall surface efficiency, and caloric airflow resistance
sources:
  - "Faghri, Heat Pipe Science and Technology, 2nd ed. (2016), Ch. 1, 3, 4, 8 (pp. 1-42, 131-248, 521-578)"
  - "Reay, Kew, and McGlen, Heat Pipes: Theory, Design and Applications, 6th ed. (2014), Ch. 1-4 (pp. 1-145)"
  - "Chi, Heat Pipe Theory and Practice (1976), Ch. 2-3 (pp. 33-98)"
  - "Bergman, Lavine, Incropera, and DeWitt, Fundamentals of Heat and Mass Transfer, 8th ed. (2017), Ch. 3 & 10 (pp. 111-175, 623-668)"
  - "JEDEC Standard JESD51-12 (Guidelines for Reporting and Using Electronic Package Thermal Information, pp. 1-24)"
  - "Song, Lee, and Au (1994), Closed-Form Equation for Thermal Constriction/Spreading Resistances, IEPS Conf. (pp. 111-121)"
tags:
  - heat-transfer
  - heat-pipes
  - vapor-chambers
  - electronics-cooling
  - thermal-management
  - pipe
  - optional
  - reading-pack
---

# Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional)

> [!abstract] Overview
> Solid copper conducts heat at roughly $395\ \text{W/m}\cdot\text{K}$, which is far too low to move $50\text{ to }300\ \text{W}$ out of a fingernail-sized silicon processor without a destructive temperature gradient. Heat pipes and vapor chambers bypass solid conduction by sealing a small charge of saturated liquid and vapor inside a wicked metal shell, using the latent heat of vaporization $h_{fg}$ to transport thermal energy almost isothermally. This pack develops the two-phase physics and design limits of cylindrical heat pipes and planar vapor chambers, then integrates them into the full electronics thermal stack from silicon junction through thermal interface materials (TIMs) to a forced-air finned heat sink.
>
> **Prerequisites:** [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]] (latent heat $h_{fg}$, nucleate boiling, film condensation, noncondensable gas degradation, and multi-resistance thermal circuits), plus familiarity with conduction resistance, extended-surface fin efficiency, and forced convection correlations.
>
> **How to read this pack:** Section 1 builds the physical picture of a heat pipe and its thermal resistance network. Sections 2 and 3 derive the fluid-mechanics pressure balance that caps heat transport (the capillary limit and the four other operating limits). Section 4 extends the same two-phase principle to planar vapor chambers to attack 3D spreading resistance, and Section 5 ties the hardware together inside a complete processor-to-air thermal budget. Work the folded self-checks in Section 6 before reviewing the rapid solving guide and appendices.

## 1. Heat pipe architecture and thermal network

A cylindrical heat pipe looks like a sealed copper tube $3\text{ to }12\ \text{mm}$ in outer diameter, often flattened or bent to snake across a laptop motherboard from the CPU die to an exhaust fan. Inside that evacuated tube sits a thin porous lining (the **wick**, made of sintered copper powder, wrapped wire mesh, or axial micro-grooves) saturated with a small charge of working fluid (usually purified water in electronics). Without a heat pipe, a thin solid copper bar connecting a $45\ \text{W}$ processor to a remote fin stack $185\ \text{mm}$ away would require a temperature drop of more than $400^\circ\text{C}$ and destroy the silicon long before heat reached the fan. With a heat pipe of the exact same outer dimensions, that same $45\ \text{W}$ crosses the $185\ \text{mm}$ span with a temperature drop of roughly $2^\circ\text{C}$.

The heat pipe achieves this performance by replacing slow solid-state conduction with a closed, passive evaporation-condensation cycle that requires no mechanical pump or electrical power *(Faghri, 2nd ed., Ch. 1, pp. 1-14; Reay, Kew, and McGlen, 6th ed., Ch. 1, pp. 1-18)*.

![[ht-hp-01-heat-pipe-cycle.webp|480]]
*Figure 1. (a) Longitudinal cutaway of a cylindrical heat pipe showing the evaporator, adiabatic, and condenser sections with countercurrent vapor and capillary liquid flow. (b) Equivalent series-parallel thermal resistance network comparing the dominant two-phase path against axial wall conduction.*

### The four-step closed two-phase cycle

Every heat pipe is divided axially into an **evaporator section** ($L_e$), an **adiabatic (transport) section** ($L_a$), and a **condenser section** ($L_c$):

1. **Evaporation:** Heat enters through the evaporator wall and conducts across the liquid-saturated wick to the liquid-vapor interface. Because the tube was evacuated before charging, the working fluid sits right at its saturation state $(T_{\text{sat}}, P_{\text{sat}})$. Each kilogram of liquid that vaporizes absorbs the full latent heat $h_{fg}$ (roughly $2334\ \text{kJ/kg}$ for water at $70^\circ\text{C}$), directly applying the phase-change physics from [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]].
2. **Axial vapor transport:** Vapor generation raises the local vapor pressure slightly in the evaporator relative to the condenser. This tiny pressure gradient drives vapor down the hollow core through the adiabatic section toward the condenser at high speed but with almost zero temperature drop (typically $< 0.1^\circ\text{C}$).
3. **Condensation:** In the condenser, the cooled outer wall holds the wick slightly below $T_{\text{sat}}$. Vapor condenses on the liquid-vapor interface, releasing $h_{fg}$ through the wick and wall to an attached heat sink or cold plate.
4. **Capillary liquid return:** As liquid evaporates in the evaporator, the liquid-vapor menisci retreat deeper into the tiny pores of the wick. That tight meniscus curvature lowers the local liquid pressure. In the condenser, incoming condensate flattens the menisci. The resulting capillary pressure difference pumps liquid back through the porous wick from condenser to evaporator to close the loop continuously.

> [!info] Effective thermal conductivity $k_{\text{eff}}$
> To compare a heat pipe against a solid metal bar of the same outer cross-sectional area $A_{\text{pipe}} = \pi D_o^2 / 4$ and effective transport length $L_{\text{eff}} = 0.5 L_e + L_a + 0.5 L_c$, engineers define an **effective thermal conductivity**:
> $$k_{\text{eff}} = \frac{\dot Q\,L_{\text{eff}}}{A_{\text{pipe}}\,(T_e - T_c)} = \frac{L_{\text{eff}}}{A_{\text{pipe}}\,R_{\text{hp}}}$$
> Typical copper-water heat pipes achieve $k_{\text{eff}} = 5{,}000\text{ to }100{,}000\ \text{W/m}\cdot\text{K}$, roughly $15\text{ to }250$ times the conductivity of solid copper ($395\ \text{W/m}\cdot\text{K}$). Because $k_{\text{eff}}$ scales with $L_{\text{eff}}$, it is a system performance metric rather than an intrinsic material property. *(Reay, Kew, and McGlen, 6th ed., Ch. 1, pp. 12-15)*

### Working fluids and container compatibility

A heat pipe only operates between the freezing point and the critical temperature of its working fluid, and its internal vapor pressure must stay high enough to avoid choked or viscous vapor flow while staying low enough not to burst the thin tube wall. Equally critical is **chemical compatibility**: any chemical reaction between the working fluid and the container wall generates **noncondensable gas (NCG)**. Just as air ruins a steam surface condenser in [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]], NCG inside a heat pipe is swept by the vapor stream to the far end of the condenser, forming a cold, dead plug that blocks condensation and shrinks the active condenser length $L_c$.

| Working fluid | Useful operating range ($^\circ\text{C}$) | Compatible container / wick materials | Incompatible pairing (failure mode) | Typical engineering application |
| :--- | :--- | :--- | :--- | :--- |
| Nitrogen / Oxygen | $-200$ to $-150$ | Stainless steel, aluminum | Carbon steel (brittleness) | Cryogenic infrared sensors |
| Ammonia ($\text{NH}_3$) | $-60$ to $+100$ | Aluminum, stainless steel, carbon steel | Copper (stress corrosion) | Spacecraft radiators, satellites |
| Acetone / Methanol | $-20$ to $+120$ | Copper, stainless steel, aluminum (acetone) | Aluminum-methanol (NCG) | Cold-climate electronics (freeze-tolerant) |
| **Water** | $+25$ to $+250$ | **Copper**, Monel, titanium | **Aluminum or steel** ($\text{H}_2$ gas NCG) | Laptops, servers, GPUs, LEDs |
| Dowtherm A / Naphthalene | $+150$ to $+350$ | Carbon steel, stainless steel | Copper (thermal degradation) | Industrial waste-heat recovery |
| Potassium / Sodium | $+500$ to $+1100$ | Stainless steel, Inconel, Haynes 230 | Copper (dissolution/melting) | Nuclear space reactors, solar receivers |

> [!tip] Quick fact: Why you never put water inside an aluminum heat pipe
> Water reacts slowly with aluminum (and carbon steel) to produce hydrogen gas ($2\text{Al} + 3\text{H}_2\text{O} \to \text{Al}_2\text{O}_3 + 3\text{H}_2$). Because hydrogen is noncondensable, vapor sweeps it into the condenser end, turning half the condenser cold and permanently raising the pipe's thermal resistance within weeks. Electronics heat pipes therefore pair water strictly with oxygen-free copper, while spacecraft radiators pair aluminum with anhydrous ammonia. *(Faghri, 2nd ed., Ch. 1, pp. 24-31; Reay, Kew, and McGlen, 6th ed., Ch. 3, pp. 78-84)*

### Thermal resistance network of a heat pipe

Heat moving from the outer evaporator surface ($T_e$) to the outer condenser surface ($T_c$) crosses five radial-and-axial resistances in series along the main two-phase branch, in parallel with axial conduction through the solid metal shell ($R_{\text{wall,axial}}$):

$$R_{\text{series}} = R_{w,e} + R_{wk,e} + R_v + R_{wk,c} + R_{w,c}$$

For a cylindrical pipe of outer diameter $D_o$, inner wall diameter $D_i$, and vapor core diameter $D_v$:

$$R_{w,e} = \frac{\ln(D_o / D_i)}{2\pi k_w L_e}, \qquad R_{wk,e} = \frac{\ln(D_i / D_v)}{2\pi k_{wk} L_e}$$

$$R_{wk,c} = \frac{\ln(D_i / D_v)}{2\pi k_{wk} L_c}, \qquad R_{w,c} = \frac{\ln(D_o / D_i)}{2\pi k_w L_c}$$

Here $k_w$ is the container wall conductivity and $k_{wk}$ is the effective radial conductivity of the liquid-saturated wick (roughly $15\text{ to }40\ \text{W/m}\cdot\text{K}$ for sintered copper-water wicks, and only $1.5\text{ to }3\ \text{W/m}\cdot\text{K}$ for loose stainless-steel screen mesh). The interfacial evaporation/condensation resistances and axial vapor resistance $R_v$ are typically on the order of $10^{-4}\text{ to }10^{-3}\ \text{K/W}$. Consequently, **radial conduction across the liquid-saturated wick ($R_{wk,e}$ and $R_{wk,c}$) dominates the total thermal resistance** of a well-evacuated heat pipe *(Chi, Ch. 2, pp. 34-40)*.

> [!example] Example 1: Thermal resistance network and effective conductivity of a copper-water heat pipe
> A cylindrical copper-water heat pipe ($k_w = 395\ \text{W/m}\cdot\text{K}$) has outer diameter $D_o = 8.0\ \text{mm}$, wall thickness $t_w = 0.50\ \text{mm}$, and a sintered copper powder wick of thickness $t_{wk} = 0.60\ \text{mm}$ with effective radial thermal conductivity $k_{wk} = 20\ \text{W/m}\cdot\text{K}$. Section lengths are $L_e = 50\ \text{mm}$, $L_a = 120\ \text{mm}$, and $L_c = 80\ \text{mm}$. Assume an axial vapor resistance $R_v = 0.0010\ \text{K/W}$. (a) Compute the total heat pipe thermal resistance $R_{\text{hp}}$ and verify that axial wall conduction is negligible. (b) At a thermal load $\dot Q = 45\ \text{W}$, find the end-to-end temperature drop $(T_e - T_c)$ and effective thermal conductivity $k_{\text{eff}}$, and compare with a solid copper rod of the same outer diameter and effective length. *(Methodology from Faghri, 2nd ed., Ch. 4, pp. 210-218; Chi, Ch. 2, pp. 36-40)*
>
> **Basis:** Steady-state radial conduction across cylindrical wall and wick layers; no noncondensable gas; interfacial phase-change resistances lumped into $R_v$.
>
> **Step 1. Determine internal diameters and effective length.**
> $$D_i = D_o - 2 t_w = 8.0 - 2(0.50) = 7.00\ \text{mm} = 0.00700\ \text{m}$$
> $$D_v = D_i - 2 t_{wk} = 7.00 - 2(0.60) = 5.80\ \text{mm} = 0.00580\ \text{m}$$
> $$L_{\text{eff}} = 0.5 L_e + L_a + 0.5 L_c = 0.5(50) + 120 + 0.5(80) = 185.0\ \text{mm} = 0.185\ \text{m}$$
>
> **Step 2. Compute the five series resistances along the two-phase path.**
> $$R_{w,e} = \frac{\ln(8.0 / 7.0)}{2\pi(395\ \text{W/m}\cdot\text{K})(0.050\ \text{m})} = 0.00108\ \text{K/W}$$
> $$R_{w,c} = \frac{\ln(8.0 / 7.0)}{2\pi(395\ \text{W/m}\cdot\text{K})(0.080\ \text{m})} = 0.00067\ \text{K/W}$$
> $$R_{wk,e} = \frac{\ln(7.0 / 5.8)}{2\pi(20\ \text{W/m}\cdot\text{K})(0.050\ \text{m})} = 0.02993\ \text{K/W}$$
> $$R_{wk,c} = \frac{\ln(7.0 / 5.8)}{2\pi(20\ \text{W/m}\cdot\text{K})(0.080\ \text{m})} = 0.01871\ \text{K/W}$$
> $$R_{\text{series}} = 0.00108 + 0.02993 + 0.00100 + 0.01871 + 0.00067 = 0.05138\ \text{K/W}$$
> Notice that the two wick resistances account for $(0.02993 + 0.01871)/0.05138 = 94.7\%$ of the total thermal resistance.
>
> **Step 3. Check parallel axial conduction through the copper shell.**
> $$A_{\text{wall}} = \frac{\pi}{4}(D_o^2 - D_i^2) = \frac{\pi}{4}\left[(0.008)^2 - (0.007)^2\right] = 1.178 \times 10^{-5}\ \text{m}^2$$
> $$R_{\text{wall,axial}} = \frac{L_{\text{eff}}}{k_w A_{\text{wall}}} = \frac{0.185\ \text{m}}{(395\ \text{W/m}\cdot\text{K})(1.178 \times 10^{-5}\ \text{m}^2)} = 39.76\ \text{K/W}$$
> $$R_{\text{hp}} = \left(\frac{1}{0.05138} + \frac{1}{39.76}\right)^{-1} = 0.05132\ \text{K/W}$$
> Axial wall conduction carries only $0.13\%$ of the heat load and can safely be ignored.
>
> **Step 4. Find $\Delta T$, $k_{\text{eff}}$, and compare with a solid copper rod.**
> $$T_e - T_c = \dot Q\,R_{\text{hp}} = (45\ \text{W})(0.05132\ \text{K/W}) = 2.31^\circ\text{C}$$
> $$A_{\text{pipe}} = \frac{\pi}{4} D_o^2 = \frac{\pi}{4}(0.008\ \text{m})^2 = 5.027 \times 10^{-5}\ \text{m}^2$$
> $$k_{\text{eff}} = \frac{\dot Q\,L_{\text{eff}}}{A_{\text{pipe}}(T_e - T_c)} = \frac{(45\ \text{W})(0.185\ \text{m})}{(5.027 \times 10^{-5}\ \text{m}^2)(2.31\ \text{K})} = 71{,}719\ \text{W/m}\cdot\text{K}$$
> $$\frac{k_{\text{eff}}}{k_{\text{Cu}}} = \frac{71{,}719}{395} = 181.6$$
> A solid copper rod of the same $8.0\ \text{mm}$ diameter carrying $45\ \text{W}$ over $185\ \text{mm}$ would require $\Delta T_{\text{Cu}} = (45)(0.185)/[(395)(5.027 \times 10^{-5})] = 419.3^\circ\text{C}$.
>
> > [!success] Answer
> > (a) $R_{\text{hp}} = 0.0513\ \text{K/W}$ (axial shell conduction is negligible at $39.8\ \text{K/W}$).
> > (b) At $45\ \text{W}$, $T_e - T_c = 2.31^\circ\text{C}$ and $k_{\text{eff}} = 71{,}700\ \text{W/m}\cdot\text{K}$ ($182\times$ solid copper, which would require a $419^\circ\text{C}$ drop).

## 2. Wick structures and the capillary limit

If you slice a heat pipe open lengthwise, the wick looks either like a fine metallic sponge fused to the inner wall (sintered powder), several wrapped layers of woven window-screen wire (mesh), or narrow parallel channels extruded along the inner bore (axial grooves). The wick performs two opposing jobs at the same time: it must generate enough **capillary pumping pressure** to pull liquid back to the evaporator, and it must offer low **hydraulic resistance** so liquid flows smoothly without starving the hot end.

That dual requirement creates the core design trade-off of every wick. According to the **Young-Laplace equation**, maximum capillary pumping pressure scales inversely with the effective pore radius $r_{\text{eff}}$:

$$\Delta P_{c,\max} = \frac{2\sigma \cos\theta}{r_{\text{eff}}}$$

where $\sigma$ is the liquid-vapor surface tension ($\text{N/m}$) and $\theta$ is the solid-liquid wetting contact angle ($\cos\theta \approx 1$ for a clean, well-wetted fluid like water on oxidized copper). Making the pores tiny ($r_{\text{eff}} = 10\text{ to }40\ \mu\text{m}$) produces strong capillary suction capable of lifting water vertically against gravity. However, tiny pores also slash the wick's **permeability** $K$ ($\text{m}^2$), which scales roughly with $r_{\text{eff}}^2$ and raises viscous liquid friction.

| Wick structure | Typical effective pore radius $r_{\text{eff}}$ ($\mu\text{m}$) | Typical permeability $K$ ($\text{m}^2$) | Gravity-opposed performance | Max evaporator heat flux | Best application |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Axial grooves** | $150\text{ to }500$ | $10^{-10}\text{ to }10^{-9}$ | Poor (dries out above $\sim 10^\circ\text{ to }15^\circ$) | Low ($< 20\ \text{W/cm}^2$) | Spacecraft ($0g$), horizontal/gravity-aided pipes |
| **Wrapped wire screen mesh** | $40\text{ to }150$ | $2 \times 10^{-11}\text{ to }2 \times 10^{-10}$ | Moderate | Moderate ($< 30\ \text{W/cm}^2$) | Thin bent laptop pipes, low-cost assemblies |
| **Sintered metal powder** | $10\text{ to }60$ | $5 \times 10^{-12}\text{ to }8 \times 10^{-11}$ | Excellent (operates vertical against gravity) | High ($50\text{ to }500\ \text{W/cm}^2$) | Desktop/server CPUs, GPUs, arbitrary orientation |
| **Composite (artery / biporous)** | $10\text{ to }30$ (surface), $> 200$ (artery) | $10^{-10}\text{ to }10^{-9}$ | Excellent | High | High-power long-distance transport |

### Loop pressure balance and the capillary limit

For steady circulation around the closed loop, the maximum available capillary pumping pressure must equal or exceed the sum of all pressure drops opposing fluid motion *(Chi, Ch. 2, pp. 42-56; Faghri, 2nd ed., Ch. 4, pp. 185-196)*:

$$\Delta P_{c,\max} \ge \Delta P_l + \Delta P_v + \Delta P_g$$

![[ht-hp-02-wick-pressure-balance.webp|480]]
*Figure 2. (a) Axial vapor and liquid pressure distributions at the capillary limit, showing the wet point ($P_v \approx P_l$) at the condenser end and maximum meniscus curvature $\Delta P_{c,\max} = 2\sigma / r_{\text{eff}}$ at the evaporator end. (b) Capillary heat transport limit $\dot Q_{\text{cap}}$ vs. tilt angle $\psi$ for sintered powder, wire screen mesh, and axial groove wicks in an $8\ \text{mm}$ copper-water pipe.*

Each pressure drop translates directly from fluid mechanics using the steady mass flow rate $\dot m = \dot Q / h_{fg}$:

1. **Liquid viscous drop ($\Delta P_l$) via Darcy's law:** Because liquid creeps slowly through the porous wick ($Re_l \ll 1$), Darcy's law gives a linear pressure drop across the effective length $L_{\text{eff}} = 0.5 L_e + L_a + 0.5 L_c$:
   $$\Delta P_l = \left(\frac{\mu_l}{K A_w \rho_l h_{fg}}\right) L_{\text{eff}} \dot Q = F_l L_{\text{eff}} \dot Q$$
   where $A_w = \frac{\pi}{4}(D_i^2 - D_v^2)$ is the annular wick cross-sectional area and $F_l$ is the liquid frictional coefficient ($\text{Pa/W}\cdot\text{m}$).
2. **Vapor viscous drop ($\Delta P_v$) via Hagen-Poiseuille flow:** For incompressible laminar vapor flow ($Re_v = 4\dot m / (\pi D_v \mu_v) < 2300$) in a circular vapor core of radius $r_v = D_v / 2$:
   $$\Delta P_v = \left(\frac{8 \mu_v}{\pi r_v^4 \rho_v h_{fg}}\right) L_{\text{eff}} \dot Q = F_v L_{\text{eff}} \dot Q$$
   In moderate-temperature water heat pipes, $F_v$ is typically $100\text{ to }1000$ times smaller than $F_l$, so liquid drag dominates.
3. **Hydrostatic (gravitational) pressure head ($\Delta P_g$):**
   $$\Delta P_g = \rho_l g L_t \sin\psi$$
   where $L_t = L_e + L_a + L_c$ is the total pipe length and $\psi$ is the tilt angle measured from horizontal ($\psi > 0$ when the evaporator sits **above** the condenser so gravity opposes liquid return; $\psi < 0$ when the evaporator sits **below** the condenser so gravity assists return).

Substituting these three terms into the pressure balance and solving for $\dot Q$ yields the **capillary heat transport limit**:

$$\dot Q_{\text{cap}} = \frac{\dfrac{2\sigma}{r_{\text{eff}}} - \rho_l g L_t \sin\psi}{(F_l + F_v)\,L_{\text{eff}}}$$

### The liquid Merit number $M$

When a heat pipe operates horizontally ($\psi = 0$) and vapor drag is small compared to liquid drag ($F_v \ll F_l$), the capillary limit separates cleanly into a geometry group and a fluid-property group:

$$\dot Q_{\text{cap}} \approx \left(\frac{2 K A_w}{r_{\text{eff}} L_{\text{eff}}}\right) \underbrace{\left(\frac{\rho_l \sigma h_{fg}}{\mu_l}\right)}_{M}$$

> [!info] Liquid Merit number $M$ (figure of merit)
> The **Merit number** groups the four liquid properties that govern capillary heat transport into a single fluid-selection index:
> $$M = \frac{\rho_l \sigma h_{fg}}{\mu_l}$$
> Units: $\text{W/m}^2$ (verify: $[\text{kg/m}^3][\text{N/m}][\text{J/kg}]/[\text{Pa}\cdot\text{s}] = [\text{J/s}]/\text{m}^2 = \text{W/m}^2$).
> High liquid density $\rho_l$ and latent heat $h_{fg}$ reduce the required volumetric flow rate per watt, high surface tension $\sigma$ boosts capillary pumping, and low viscosity $\mu_l$ lowers wick drag. *(Reay, Kew, and McGlen, 6th ed., Ch. 3, pp. 74-77)*

> [!tip] Quick fact: Why water beats every other electronics working fluid by an order of magnitude
> At $60^\circ\text{C}$, water has a Merit number $M \approx 3.29 \times 10^{11}\ \text{W/m}^2$, which is roughly $10$ times higher than acetone ($3.16 \times 10^{10}\ \text{W/m}^2$) and $7$ times higher than methanol. That gap comes from water's exceptionally high surface tension ($\sigma \approx 0.066\ \text{N/m}$) and latent heat ($h_{fg} \approx 2359\ \text{kJ/kg}$). Engineers switch away from water only when freezing below $0^\circ\text{C}$ or aluminum-shell weight constraints force the use of acetone, methanol, or ammonia.

> [!example] Example 2: Capillary limit, orientation sensitivity, and Merit number of an 8 mm copper-water heat pipe
> The $8.0\ \text{mm}$ OD copper-water heat pipe from Example 1 ($D_i = 7.00\ \text{mm}$, $D_v = 5.80\ \text{mm}$, $L_e = 50\ \text{mm}$, $L_a = 120\ \text{mm}$, $L_c = 80\ \text{mm}$, $L_t = 250\ \text{mm}$, $L_{\text{eff}} = 185\ \text{mm}$) uses a sintered copper powder wick with effective pore radius $r_{\text{eff}} = 35\ \mu\text{m}$, permeability $K = 4.0 \times 10^{-11}\ \text{m}^2$, and full wetting ($\cos\theta = 1$). At an operating vapor temperature $T_v = 70^\circ\text{C}$, saturated water properties are $\rho_l = 977.8\ \text{kg/m}^3$, $\mu_l = 4.04 \times 10^{-4}\ \text{Pa}\cdot\text{s}$, $\sigma = 0.0644\ \text{N/m}$, $h_{fg} = 2333.8\ \text{kJ/kg}$, $\rho_v = 0.1982\ \text{kg/m}^3$, and $\mu_v = 1.12 \times 10^{-5}\ \text{Pa}\cdot\text{s}$. (a) Calculate the Merit number of water at $70^\circ\text{C}$. (b) Find the capillary heat transport limit $\dot Q_{\text{cap}}$ when horizontal ($\psi = 0^\circ$), and check whether the vapor flow is laminar. (c) Recompute $\dot Q_{\text{cap}}$ when the evaporator is tilted $+30^\circ$ above the condenser (adverse gravity) and $-30^\circ$ below the condenser (gravity-assisted), and state whether the pipe can still carry the $45\ \text{W}$ load from Example 1. *(Method from Chi, Ch. 2, pp. 48-56; Faghri, 2nd ed., Ch. 4, pp. 190-196)*
>
> **Basis:** Steady incompressible laminar vapor flow; uniform heat flux in evaporator and condenser; hydrostatic head computed along full length $L_t$.
>
> **Step 1. Compute the liquid Merit number at $70^\circ\text{C}$.**
> $$M = \frac{\rho_l \sigma h_{fg}}{\mu_l} = \frac{(977.8\ \text{kg/m}^3)(0.0644\ \text{N/m})(2.3338 \times 10^6\ \text{J/kg})}{4.04 \times 10^{-4}\ \text{Pa}\cdot\text{s}} = 3.64 \times 10^{11}\ \text{W/m}^2$$
>
> **Step 2. Compute wick area $A_w$, maximum capillary pressure $\Delta P_{c,\max}$, and frictional coefficients $F_l$ and $F_v$.**
> $$A_w = \frac{\pi}{4}(D_i^2 - D_v^2) = \frac{\pi}{4}\left[(0.00700\ \text{m})^2 - (0.00580\ \text{m})^2\right] = 1.206 \times 10^{-5}\ \text{m}^2$$
> $$\Delta P_{c,\max} = \frac{2\sigma}{r_{\text{eff}}} = \frac{2(0.0644\ \text{N/m})}{3.5 \times 10^{-5}\ \text{m}} = 3680\ \text{Pa}$$
> $$F_l = \frac{\mu_l}{K A_w \rho_l h_{fg}} = \frac{4.04 \times 10^{-4}\ \text{Pa}\cdot\text{s}}{(4.0 \times 10^{-11}\ \text{m}^2)(1.206 \times 10^{-5}\ \text{m}^2)(977.8\ \text{kg/m}^3)(2.3338 \times 10^6\ \text{J/kg})} = 366.9\ \text{Pa/(W}\cdot\text{m)}$$
> $$F_v = \frac{8\mu_v}{\pi r_v^4 \rho_v h_{fg}} = \frac{8(1.12 \times 10^{-5}\ \text{Pa}\cdot\text{s})}{\pi(0.00290\ \text{m})^4(0.1982\ \text{kg/m}^3)(2.3338 \times 10^6\ \text{J/kg})} = 0.872\ \text{Pa/(W}\cdot\text{m)}$$
> Notice $F_l / F_v = 421$: liquid wick drag accounts for $99.8\%$ of the viscous pressure drop.
>
> **Step 3. Compute horizontal capillary limit ($\psi = 0^\circ$) and check vapor Reynolds number.**
> $$\dot Q_{\text{cap,horiz}} = \frac{\Delta P_{c,\max}}{(F_l + F_v) L_{\text{eff}}} = \frac{3680\ \text{Pa}}{(366.9 + 0.872\ \text{Pa/W}\cdot\text{m})(0.185\ \text{m})} = 54.1\ \text{W}$$
> $$\dot m = \frac{\dot Q_{\text{cap,horiz}}}{h_{fg}} = \frac{54.09\ \text{W}}{2.3338 \times 10^6\ \text{J/kg}} = 2.318 \times 10^{-5}\ \text{kg/s}$$
> $$Re_v = \frac{4\dot m}{\pi D_v \mu_v} = \frac{4(2.318 \times 10^{-5}\ \text{kg/s})}{\pi(0.00580\ \text{m})(1.12 \times 10^{-5}\ \text{Pa}\cdot\text{s})} = 454 < 2300 \quad (\text{laminar verified})$$
>
> **Step 4. Evaluate $\pm 30^\circ$ tilt sensitivity.**
> $$\Delta P_g = \rho_l g L_t \sin(30^\circ) = (977.8\ \text{kg/m}^3)(9.81\ \text{m/s}^2)(0.250\ \text{m})(0.500) = 1199\ \text{Pa}$$
> Adverse tilt ($\psi = +30^\circ$, evaporator above condenser):
> $$\dot Q_{\text{cap},+30^\circ} = \frac{3680 - 1199}{(367.8)(0.185)} = 36.5\ \text{W} < 45\ \text{W} \quad (\text{evaporator dries out at } 45\ \text{W})$$
> Gravity-assisted tilt ($\psi = -30^\circ$, evaporator below condenser):
> $$\dot Q_{\text{cap},-30^\circ} = \frac{3680 + 1199}{(367.8)(0.185)} = 71.7\ \text{W}$$
>
> > [!success] Answer
> > (a) $M = 3.64 \times 10^{11}\ \text{W/m}^2$.
> > (b) Horizontal $\dot Q_{\text{cap}} = 54.1\ \text{W}$ (safely above $45\ \text{W}$; vapor flow is laminar at $Re_v = 454$).
> > (c) At $+30^\circ$ adverse tilt, $\dot Q_{\text{cap}} = 36.5\ \text{W}$ (cannot support $45\ \text{W}$ without dryout); at $-30^\circ$ gravity-assisted tilt, $\dot Q_{\text{cap}} = 71.7\ \text{W}$.

## 3. Operating limits envelope and two-phase thermosyphons

Capillary pumping is the most common bottleneck in electronics heat pipes, but four other physical mechanisms can halt heat transport depending on the operating vapor temperature $T_v$. Plotting all five maximum heat transfer curves on a single $\dot Q_{\max}$ vs. $T_v$ chart forms the **heat pipe operating envelope**: the pipe operates safely only **below the lowest curve** at any given temperature *(Faghri, 2nd ed., Ch. 4, pp. 176-209; Reay, Kew, and McGlen, 6th ed., Ch. 2, pp. 42-62)*.

![[ht-hp-03-operating-limits-envelope.webp|480]]
*Figure 3. Log-linear operating limits envelope ($\dot Q_{\max}$ vs. vapor temperature $T_v$) for an illustrative $12\ \text{mm}$ copper-water heat pipe, illustrating how viscous and sonic limits govern cold startup, capillary pumping dominates moderate temperatures, and the boiling limit caps high-temperature operation.*

### The five physical heat pipe limits

1. **Viscous limit (vapor-pressure limit, low $T_v$):** Near the working fluid's freezing point or during cold startup of liquid-metal heat pipes, vapor pressure $P_v$ is so low that vapor viscous friction consumes almost the entire available pressure ($P_{v,e} \to 0$ at the condenser). Busse's analytical criterion flags viscous effects whenever $\Delta P_v / P_v > 0.1$, with the viscous heat transfer ceiling:
   $$\dot Q_v = \frac{r_v^2 h_{fg} \rho_v P_v A_v}{16 \mu_v L_{\text{eff}}}$$
2. **Sonic limit (choked vapor flow, low-to-moderate $T_v$):** Because vapor density $\rho_v$ is small at low temperatures, carrying a given heat load requires high vapor velocity. When the vapor velocity reaches the local speed of sound ($Ma = 1$) at the evaporator exit, the vapor channel chokes. Further lowering the condenser temperature cannot increase $\dot Q$ and only introduces large axial temperature gradients. Busse's inertia-dominated relation (and Levy's equivalent ideal-gas form) gives:
   $$\dot Q_s = 0.474\,A_v h_{fg}\sqrt{\rho_v P_v} \qquad \text{or} \qquad \dot Q_s = A_v \rho_v h_{fg}\sqrt{\frac{\gamma_v R_v T_v}{2(\gamma_v + 1)}}$$
   where $A_v = \pi D_v^2 / 4$ is the vapor core area, $\gamma_v = c_p / c_v$ is the vapor specific heat ratio, $R_v$ is the specific gas constant of the vapor ($\text{J/kg}\cdot\text{K}$), and $T_v$ is absolute vapor temperature ($\text{K}$).
3. **Entrainment limit (interfacial shear, moderate $T_v$):** Inside a heat pipe, fast vapor travels toward the condenser while liquid creeps in the opposite direction inside the wick. If vapor inertia overwhelms liquid surface tension at the porous interface, the vapor tears liquid droplets out of the wick and carries them back to the condenser and starve the evaporator. This onset corresponds to a **Weber number** $We = \rho_v V_v^2 (2 r_{h,w}) / \sigma = 1$:
   $$\dot Q_e = A_v h_{fg}\sqrt{\frac{\sigma \rho_v}{2 r_{h,w}}}$$
   where $r_{h,w}$ is the hydraulic radius of the wick surface pores (for sintered powder or wire mesh, $r_{h,w} \approx r_{\text{eff}}$). Designers typically keep steady power below $75\%$ of $\dot Q_e$.
4. **Capillary limit (wick dryout, moderate $T_v$):** Derived in Section 2; controls most horizontal and tilted electronics heat pipes between $30^\circ\text{C}$ and $130^\circ\text{C}$.
5. **Boiling limit (nucleate boiling inside the wick, high $T_v$):** Unlike an open pool boiler from [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]], where nucleate boiling is desirable because bubbles detach freely, **nucleate boiling inside a heat pipe wick is a failure mode**. Vapor bubbles trapped inside the porous matrix block returning liquid and cause local dryout and wall overheating. Because vapor density $\rho_v$ rises sharply with $T_v$, the wall superheat needed to nucleate a bubble in a wall cavity of radius $r_n$ falls at high temperature, causing $\dot Q_b$ to slope **downward** as $T_v$ increases:
   $$\dot Q_b = \frac{2\pi L_e k_{wk} T_v}{h_{fg}\,\rho_v\,\ln(D_i / D_v)}\left(\frac{2\sigma}{r_n} - \Delta P_c\right)$$
   where $r_n$ is the effective nucleation cavity radius (typically $0.25\text{ to }2.5\ \mu\text{m}$ for sintered copper wicks; Chi uses $2.54 \times 10^{-7}\ \text{m}$ for smooth conventional walls).

> [!tip] Quick fact: Two-phase closed thermosyphons (wickless heat pipes)
> When the heat source always sits **below** the heat sink (as in solar water heaters, permafrost stabilizers, or vertical server rack coolers), the wick can be omitted altogether. Condensate simply drains back down the inner wall under gravity in a **two-phase closed thermosyphon**. Removing the wick eliminates the capillary limit and slashes manufacturing cost, but introduces a **flooding (countercurrent entrainment) limit** where rising vapor holds back falling condensate film, typically estimated by the Kutateladze correlation. *(Reay, Kew, and McGlen, 6th ed., Ch. 4, pp. 112-128)*

> [!example] Example 3: Identifying the controlling operating limit at 70 °C
> For the $8.0\ \text{mm}$ copper-water heat pipe of Examples 1 and 2 operating horizontally at $T_v = 70^\circ\text{C}$ ($343.15\ \text{K}$, $P_v = 31.19\ \text{kPa}$, $\rho_v = 0.1982\ \text{kg/m}^3$, $h_{fg} = 2333.8\ \text{kJ/kg}$, $\sigma = 0.0644\ \text{N/m}$, $\gamma_v = 1.33$, $R_v = 461.5\ \text{J/kg}\cdot\text{K}$, $k_{wk} = 20\ \text{W/m}\cdot\text{K}$, $r_{h,w} = r_{\text{eff}} = 35\ \mu\text{m}$, nucleation cavity radius $r_n = 1.0\ \mu\text{m}$), calculate the (a) sonic limit (both Busse and Levy forms), (b) entrainment limit, and (c) boiling limit. Compare all three against the horizontal capillary limit ($54.1\ \text{W}$) from Example 2 to identify the controlling limit. *(Formulas from Chi, Ch. 2, pp. 56-75; Faghri, 2nd ed., Ch. 4, pp. 196-207)*
>
> **Basis:** Vapor core area $A_v = \frac{\pi}{4}(0.00580\ \text{m})^2 = 2.642 \times 10^{-5}\ \text{m}^2$; evaporator length $L_e = 0.050\ \text{m}$; conservative $\Delta P_c = \Delta P_{c,\max} = 3680\ \text{Pa}$.
>
> **Step 1. Compute the sonic limit.**
> Busse relation:
> $$\dot Q_{s,\text{Busse}} = 0.474\,A_v h_{fg}\sqrt{\rho_v P_v} = (0.474)(2.642 \times 10^{-5}\ \text{m}^2)(2.3338 \times 10^6\ \text{J/kg})\sqrt{(0.1982\ \text{kg/m}^3)(31{,}190\ \text{Pa})}$$
> $$\dot Q_{s,\text{Busse}} = (29.226)(78.625) = 2298\ \text{W} = 2.30\ \text{kW}$$
> Levy ideal-gas relation:
> $$\dot Q_{s,\text{Levy}} = A_v \rho_v h_{fg}\sqrt{\frac{\gamma_v R_v T_v}{2(\gamma_v + 1)}} = (2.642 \times 10^{-5})(0.1982)(2.3338 \times 10^6)\sqrt{\frac{(1.33)(461.5)(343.15)}{2(2.33)}} = 2598\ \text{W} = 2.60\ \text{kW}$$
>
> **Step 2. Compute the entrainment limit.**
> $$\dot Q_e = A_v h_{fg}\sqrt{\frac{\sigma \rho_v}{2 r_{h,w}}} = (2.642 \times 10^{-5}\ \text{m}^2)(2.3338 \times 10^6\ \text{J/kg})\sqrt{\frac{(0.0644\ \text{N/m})(0.1982\ \text{kg/m}^3)}{2(3.5 \times 10^{-5}\ \text{m})}}$$
> $$\dot Q_e = (61.66)(13.504) = 833\ \text{W}$$
>
> **Step 3. Compute the boiling limit.**
> $$\frac{2\sigma}{r_n} - \Delta P_{c,\max} = \frac{2(0.0644\ \text{N/m})}{1.0 \times 10^{-6}\ \text{m}} - 3680\ \text{Pa} = 128{,}800 - 3680 = 125{,}120\ \text{Pa}$$
> $$\dot Q_b = \frac{2\pi(0.050\ \text{m})(20\ \text{W/m}\cdot\text{K})(343.15\ \text{K})}{(2.3338 \times 10^6\ \text{J/kg})(0.1982\ \text{kg/m}^3)\ln(7.0/5.8)}(125{,}120\ \text{Pa}) = \frac{2156.1}{87{,}020}(125{,}120) = 3101\ \text{W}$$
> (This corresponds to an inner evaporator heat flux of $3101 / [\pi(0.007)(0.050)] = 282\ \text{W/cm}^2$.)
>
> **Step 4. Compare all limits.**
> $$\dot Q_{\text{cap}} = 54.1\ \text{W} \ll \dot Q_e = 833\ \text{W} < \dot Q_s = 2300\ \text{W} < \dot Q_b = 3101\ \text{W}$$
>
> > [!success] Answer
> > (a) $\dot Q_s = 2.30\ \text{kW}$ (Busse) / $2.60\ \text{kW}$ (Levy). (b) $\dot Q_e = 833\ \text{W}$. (c) $\dot Q_b = 3.10\ \text{kW}$. The **capillary limit ($54.1\ \text{W}$)** controls operation at $70^\circ\text{C}$ by more than a factor of $15$.

## 4. Vapor chambers and spreading thermal resistance

A **vapor chamber** is a flat, planar heat pipe stamped and diffusion-bonded from two thin copper plates, $1.5\text{ to }5\ \text{mm}$ thick, lined internally with sintered copper wick and braced against atmospheric buckling by an internal grid of porous copper support columns. It sits directly between a small, high-power silicon die (such as a $15 \times 15\ \text{mm}$ GPU or server CPU) and a wide finned heat sink ($100 \times 100\ \text{mm}$). While a cylindrical heat pipe excels at **1D heat transport** from point A to point B, a vapor chamber excels at **2D/3D heat spreading** from a tiny concentrated hotspot out to a much larger cooling footprint.

### Spreading (constriction) thermal resistance

When a small heat source of area $A_s$ is bolted onto the center of a much larger solid heat sink baseplate of area $A_p$ and thickness $t$, heat cannot flow straight down in one dimension. Heat flux lines must fan out laterally through the thin baseplate to reach the outer fins. That lateral crowding creates a hot dome right beneath the chip while leaving the outer fins cool and under-utilized. The extra temperature penalty above uniform 1D conduction is the **spreading thermal resistance** $R_{\text{sp}}$ *(Song, Lee, and Au, 1994, pp. 111-121)*:

$$R_{\text{base,total}} = R_{\text{1D}} + R_{\text{sp}} = \frac{t}{k A_p} + R_{\text{sp}}$$

![[ht-hp-04-vapor-chamber-spreading.webp|480]]
*Figure 4. (a) Cross-sectional heat flux paths in a solid metal baseplate (flux crowding under a $15 \times 15\ \text{mm}$ die) vs. a planar vapor chamber (isothermal radial vapor expansion supported by wicked pillars). (b) Baseplate surface temperature profiles at $\dot Q = 150\ \text{W}$ and $T_a = 35^\circ\text{C}$ and the flat temperature profile produced by a vapor chamber.*

### Lee-Song-Au closed-form spreading resistance correlation

For a centered heat source of area $A_s$ on a rectangular baseplate of area $A_p$, thickness $t$, thermal conductivity $k$, and uniform convective cooling $h_{\text{eff}} = 1 / (R_0 A_p)$ on the finned face (where $R_0$ is the catalog 1D sink-to-ambient resistance), Song, Lee, and Au (1994) map both rectangles onto equivalent circular radii:

$$a = \sqrt{\frac{A_s}{\pi}}, \qquad b = \sqrt{\frac{A_p}{\pi}}, \qquad \epsilon = \frac{a}{b}, \qquad \tau = \frac{t}{b}, \qquad Bi = \frac{h_{\text{eff}}\,b}{k}$$

Using the dimensionless eigenvalue $\lambda_c = \pi + \dfrac{1}{\sqrt{\pi}\,\epsilon}$ and the thickness-Biot factor $\Phi$:

$$\Phi = \frac{\tanh(\lambda_c \tau) + \lambda_c / Bi}{1 + (\lambda_c / Bi)\tanh(\lambda_c \tau)}$$

the average and maximum (peak hotspot) spreading resistances are:

$$R_{\text{sp,avg}} = \frac{0.5(1 - \epsilon)^{3/2}\,\Phi}{k\sqrt{A_s}}, \qquad R_{\text{sp,max}} = \frac{(1 - \epsilon)\,\Phi}{k\sqrt{\pi A_s}}$$

Look closely at what happens as $k$ becomes very large (or as a vapor chamber replaces the solid plate): the term $1/k$ drives $R_{\text{sp}}$ toward zero. Inside a vapor chamber, liquid evaporates directly under the $15 \times 15\ \text{mm}$ die, and vapor flashes radially outward across the entire $100 \times 100\ \text{mm}$ cavity at nearly constant $T_{\text{sat}}$ and condenses evenly at the root of every fin. Liquid then returns radially inward through the sintered wick and vertical support pillars.

> [!tip] Quick fact: When a vapor chamber beats a solid copper baseplate (and when it does not)
> A vapor chamber delivers its biggest temperature drop when three conditions coincide: (1) high heat flux ($> 50\ \text{W/cm}^2$), (2) large spreading ratio ($A_p / A_s > 10$), and (3) thin height budget ($t < 5\ \text{mm}$, such as 1U servers, slim laptops, and GPUs). When the heat source already covers most of the baseplate ($\epsilon > 0.6$) or the heat sink is cooled by weak natural convection ($R_0 > 2\ \text{K/W}$), spreading resistance is already a tiny slice of the total resistance and a solid aluminum or copper plate is cheaper and equally effective. *(Faghri, 2nd ed., Ch. 8, pp. 535-548)*

> [!example] Example 4: Spreading resistance of aluminum, copper, and a vapor chamber baseplate
> A $15\ \text{mm} \times 15\ \text{mm}$ processor die dissipating $\dot Q = 150\ \text{W}$ is centered on a $100\ \text{mm} \times 100\ \text{mm}$ forced-air heat sink baseplate of thickness $t = 3.0\ \text{mm}$. Under uniform heating, the heat sink has a catalog convective resistance $R_0 = 0.25\ \text{K/W}$. Using the Lee-Song-Au closed-form model, compute the 1D conduction resistance, maximum spreading resistance $R_{\text{sp,max}}$, and total peak sink resistance $R_{\text{tot,max}} = R_0 + R_{\text{1D}} + R_{\text{sp,max}}$ for (a) aluminum 6063 ($k = 180\ \text{W/m}\cdot\text{K}$), (b) solid copper ($k = 395\ \text{W/m}\cdot\text{K}$), and (c) a copper-water vapor chamber modeled with an effective planar conductivity $k_{\text{eff}} = 5000\ \text{W/m}\cdot\text{K}$. Find the peak die-base temperature reduction achieved by switching from aluminum to the vapor chamber at $150\ \text{W}$. *(Method from Song, Lee, and Au, 1994, pp. 111-121)*
>
> **Basis:** Centered square source and baseplate mapped to equivalent circular flux tube; uniform $h_{\text{eff}}$ on finned side.
>
> **Step 1. Compute geometric parameters and effective heat transfer coefficient.**
> $$A_s = (0.015\ \text{m})^2 = 2.25 \times 10^{-4}\ \text{m}^2, \qquad A_p = (0.100\ \text{m})^2 = 0.0100\ \text{m}^2$$
> $$a = \sqrt{\frac{2.25 \times 10^{-4}}{\pi}} = 8.463\ \text{mm}, \qquad b = \sqrt{\frac{0.0100}{\pi}} = 56.42\ \text{mm}$$
> $$\epsilon = \frac{a}{b} = 0.1500, \qquad \tau = \frac{t}{b} = \frac{3.0}{56.42} = 0.05317, \qquad \lambda_c = \pi + \frac{1}{\sqrt{\pi}(0.1500)} = 6.903$$
> $$h_{\text{eff}} = \frac{1}{R_0 A_p} = \frac{1}{(0.25\ \text{K/W})(0.0100\ \text{m}^2)} = 400\ \text{W/m}^2\cdot\text{K}$$
> Note $\tanh(\lambda_c \tau) = \tanh(6.903 \times 0.05317) = \tanh(0.3670) = 0.3514$.
>
> **Step 2. Evaluate aluminum 6063 ($k = 180\ \text{W/m}\cdot\text{K}$).**
> $$Bi_{\text{Al}} = \frac{(400)(0.05642)}{180} = 0.1254, \qquad \frac{\lambda_c}{Bi_{\text{Al}}} = 55.06$$
> $$\Phi_{\text{Al}} = \frac{0.3514 + 55.06}{1 + (55.06)(0.3514)} = \frac{55.41}{20.35} = 2.723$$
> $$R_{\text{1D,Al}} = \frac{0.003}{(180)(0.0100)} = 0.0017\ \text{K/W}$$
> $$R_{\text{sp,max,Al}} = \frac{(1 - 0.1500)(2.723)}{(180)\sqrt{\pi(2.25 \times 10^{-4})}} = \frac{2.315}{4.786} = 0.484\ \text{K/W}$$
> $$R_{\text{tot,max,Al}} = 0.250 + 0.0017 + 0.484 = 0.735\ \text{K/W}$$
> Spreading resistance alone is nearly **double** the catalog heat sink resistance $R_0$!
>
> **Step 3. Evaluate solid copper ($k = 395\ \text{W/m}\cdot\text{K}$) and vapor chamber ($k_{\text{eff}} = 5000\ \text{W/m}\cdot\text{K}$).**
> For copper: $Bi_{\text{Cu}} = 0.0571$, $\Phi_{\text{Cu}} = 2.788$, $R_{\text{1D,Cu}} = 0.0008\ \text{K/W}$:
> $$R_{\text{sp,max,Cu}} = \frac{(0.8500)(2.788)}{(395)(0.02659)} = 0.226\ \text{K/W}, \qquad R_{\text{tot,max,Cu}} = 0.476\ \text{K/W}$$
> For vapor chamber: $Bi_{\text{VC}} = 0.00451$, $\Phi_{\text{VC}} = 2.841$, $R_{\text{1D,VC}} = 0.0001\ \text{K/W}$:
> $$R_{\text{sp,max,VC}} = \frac{(0.8500)(2.841)}{(5000)(0.02659)} = 0.018\ \text{K/W}, \qquad R_{\text{tot,max,VC}} = 0.268\ \text{K/W}$$
>
> **Step 4. Peak temperature reduction at $150\ \text{W}$.**
> $$\Delta T_{\text{saved}} = \dot Q\,(R_{\text{tot,max,Al}} - R_{\text{tot,max,VC}}) = (150\ \text{W})(0.735 - 0.268\ \text{K/W}) = 70.1^\circ\text{C}$$
>
> > [!success] Answer
> > (a) Aluminum 6063: $R_{\text{sp,max}} = 0.484\ \text{K/W}$, $R_{\text{tot,max}} = 0.735\ \text{K/W}$.
> > (b) Copper: $R_{\text{sp,max}} = 0.226\ \text{K/W}$, $R_{\text{tot,max}} = 0.476\ \text{K/W}$.
> > (c) Vapor chamber: $R_{\text{sp,max}} = 0.018\ \text{K/W}$, $R_{\text{tot,max}} = 0.268\ \text{K/W}$. Switching from aluminum to a vapor chamber lowers the peak baseplate hotspot by $70.1^\circ\text{C}$ (and by $31.2^\circ\text{C}$ relative to copper) at $150\ \text{W}$.

## 5. Electronics thermal stack and heat sink sizing

A high-power semiconductor chip never touches ambient air directly. Between the active transistors on the silicon die (at **junction temperature** $T_J$, typically capped at $85^\circ\text{C}\text{ to }105^\circ\text{C}$ for CPUs and $125^\circ\text{C}\text{ to }150^\circ\text{C}$ for power MOSFETs/IGBTs) and the cooling air (at ambient $T_a$) sits a multi-layer mechanical stack. Every layer adds a series temperature step, and missing any single bottleneck causes thermal throttling or premature solder-joint fatigue.

![[ht-hp-05-electronics-thermal-stack.webp|480]]
*Figure 5. (a) Vertical cross-section of a packaged processor thermal stack from silicon die through TIM1, IHS, and TIM2 to a forced-air finned heat sink (with secondary PCB path). (b) Temperature ladder for the $180\ \text{W}$ processor analyzed in Examples 5 and 6 with the thermal margin below $T_{J,\max} = 95^\circ\text{C}$.*

### The junction-to-ambient thermal resistance budget

In preliminary sizing, engineers treat the primary upward cooling path as three series resistances:

$$T_J = T_a + P_{\text{diss}}\,(\theta_{JC} + \theta_{CS} + \theta_{SA}) = T_a + P_{\text{diss}}\,\theta_{JA}$$

where:
- $\theta_{JC}$ ($\text{K/W}$ or $^\circ\text{C/W}$): **junction-to-case resistance**, covering silicon die conduction, **TIM1** (solder or grease inside the lid), and the nickel-plated copper **Integrated Heat Spreader (IHS)**. Published on the chip datasheet.
- $\theta_{CS}$ ($\text{K/W}$): **case-to-sink interface resistance**, governed by **TIM2** between the package lid and the heat sink base.
- $\theta_{SA}$ ($\text{K/W}$): **sink-to-ambient resistance**, combining baseplate spreading resistance (Section 4), convective fin resistance, and the air-stream caloric temperature rise.

> [!info] JEDEC JESD51: Thermal resistance ($\theta_{JC}$) vs. thermal characterization parameter ($\Psi_{JT}$)
> Under **JEDEC JESD51-12**, a true **thermal resistance** ($\theta_{JC} = (T_J - T_C)/P_{\text{top}}$) requires *all* heat to leave through the top case (measured in a cold-plate fixture that insulates the PCB). In a real circuit board, $5\%\text{ to }30\%$ of heat escapes downward into the PCB. Multiplying total package power $P_{\text{total}}$ by $\theta_{JC}$ therefore overestimates $T_J$. To estimate $T_J$ accurately on a live board from a thermocouple glued to the top center of the package ($T_T$), JEDEC defines the **thermal characterization parameter**:
> $$\Psi_{JT} = \frac{T_J - T_T}{P_{\text{total}}} \implies T_J = T_T + \Psi_{JT}\,P_{\text{total}}$$
> Because $\Psi_{JT}$ is normalized by total power while allowing realistic PCB heat escape, $\Psi_{JT}$ is always smaller than $\theta_{JC}$ (often $0.05\text{ to }0.3\ \text{K/W}$ for modern flip-chip packages). *(JEDEC JESD51-12, pp. 4-11)*

### Thermal Interface Materials (TIMs) and bond line thickness

Even lapped metal surfaces are microscopically rough: when you clamp a dry copper heat sink onto a flat CPU lid, real metal-to-metal contact occurs at fewer than $2\%$ of the apparent footprint. The remaining $98\%$ is trapped air ($k_{\text{air}} \approx 0.026\ \text{W/m}\cdot\text{K}$). A **Thermal Interface Material (TIM)** displaces that air with a compliant, particle-filled compound.

Per **ASTM D5470**, the area-specific thermal impedance $R''_{\text{TIM}}$ ($\text{m}^2\cdot\text{K/W}$ or $\text{mm}^2\cdot\text{K/W}$) splits into bulk conduction across the compressed **Bond Line Thickness (BLT)** plus two interfacial contact resistances:

$$R''_{\text{TIM}} = \frac{\text{BLT}}{k_{\text{TIM}}} + R''_{c1} + R''_{c2}, \qquad \theta_{CS} = \frac{R''_{\text{TIM}}}{A_{\text{contact}}}$$

| TIM class | Typical $k_{\text{TIM}}$ ($\text{W/m}\cdot\text{K}$) | Typical BLT ($\mu\text{m}$) | Typical $R''_{\text{TIM}}$ ($\text{mm}^2\cdot\text{K/W}$) | Key engineering trade-off |
| :--- | :--- | :--- | :--- | :--- |
| **Thermal grease / paste** | $3\text{ to }12$ | $25\text{ to }75$ | $10\text{ to }30$ | Low resistance, easy rework; vulnerable to **pump-out** and dry-out under thermal cycling |
| **Phase-change material (PCM)** | $3\text{ to }8$ | $25\text{ to }50$ | $12\text{ to }25$ | Solid at assembly, softens at $45\text{ to }60^\circ\text{C}$; resists pump-out better than grease |
| **Elastomeric gap pad** | $1.5\text{ to }12$ | $500\text{ to }3000$ | $100\text{ to }600$ | Bridges large tolerance gaps (VRMs, memory); thick BLT gives high thermal resistance |
| **Liquid metal (Ga-In-Sn)** | $30\text{ to }75$ | $15\text{ to }40$ | $2\text{ to }6$ | Lowest non-solder resistance; electrically conductive and corrodes bare aluminum |

> [!tip] Quick fact: Contact resistance can defeat a high-$k$ TIM upgrade
> If a thin $40\ \mu\text{m}$ TIM joint has interfacial contact resistances totaling $R''_{c1} + R''_{c2} = 15\ \text{mm}^2\cdot\text{K/W}$, tripling the bulk conductivity from $4$ to $12\ \text{W/m}\cdot\text{K}$ only drops total impedance from $25.0$ to $18.3\ \text{mm}^2\cdot\text{K/W}$ (a $26.7\%$ gain, not $67\%$). Mounting pressure, surface flatness, and wetting matter just as much as datasheet $k_{\text{TIM}}$.

### Plate-fin heat sink sizing and caloric air rise

Once heat reaches the heat sink base, it must transfer to the cooling air stream. Because air has low $h$ ($5\text{ to }15\ \text{W/m}^2\cdot\text{K}$ in natural convection; $30\text{ to }100\ \text{W/m}^2\cdot\text{K}$ in forced convection), heat sinks multiply surface area with $N$ parallel plate fins of height $H$, length $L$, and thickness $t_f$. Using the adiabatic-tip corrected length $L_c = H + t_f/2$ *(Bergman et al., 8th ed., Ch. 3, pp. 146-162)*:

$$m = \sqrt{\frac{2 h}{k_{\text{fin}}\,t_f}}, \qquad \eta_f = \frac{\tanh(m L_c)}{m L_c}$$

$$A_f = 2 L L_c, \qquad A_b = (W - N t_f) L, \qquad A_t = N A_f + A_b$$

$$\eta_o = 1 - \frac{N A_f}{A_t}(1 - \eta_f), \qquad \theta_{SA,\text{conv}} = \frac{1}{\eta_o h A_t}$$

In forced-air ducts, the air warms by $\Delta T_{\text{air}} = \dot Q / (\dot m_{\text{air}} c_p)$ as it passes through the fin channels. Relative to the inlet ambient temperature $T_a$, the mean air temperature inside the sink sits $\Delta T_{\text{air}} / 2$ warmer, adding a **caloric resistance** $\theta_{\text{caloric}} = 1 / (2 \dot m_{\text{air}} c_p)$:

$$\theta_{SA,\text{eff}} = \theta_{SA,\text{conv}} + \frac{1}{2 \dot m_{\text{air}} c_p}$$

> [!example] Example 5: Thermal budget, TIM2 impedance, and minimum airflow for a 180 W processor
> A server processor dissipates $P_{\text{diss}} = 180\ \text{W}$ in an inlet ambient temperature $T_a = 35^\circ\text{C}$ and must stay below $T_{J,\max} = 95^\circ\text{C}$. Its datasheet specifies $\theta_{JC} = 0.080\ \text{K/W}$ and an IHS contact area of $35\ \text{mm} \times 35\ \text{mm}$. The TIM2 layer has $k_{\text{TIM}} = 6.0\ \text{W/m}\cdot\text{K}$, compressed $\text{BLT} = 50\ \mu\text{m}$, and contact resistances $R''_{c1} = R''_{c2} = 5.0\ \text{mm}^2\cdot\text{K/W}$. (a) Compute $\theta_{CS}$, the maximum allowable $\theta_{JA,\max}$, and the required sink-to-ambient resistance $\theta_{SA,\text{req}}$. (b) If the cooling air temperature rise across the heat sink is limited to $\Delta T_{\text{air}} = 12^\circ\text{C}$ ($\rho_{\text{air}} = 1.145\ \text{kg/m}^3$, $c_p = 1007\ \text{J/kg}\cdot\text{K}$), calculate the required air mass flow rate and volumetric flow rate in $\text{CFM}$.
>
> **Basis:** 1D primary thermal path through IHS; negligible spreading resistance (vapor-chamber baseplate); sea-level air at $35^\circ\text{C}$.
>
> **Step 1. Compute TIM2 impedance and case-to-sink resistance $\theta_{CS}$.**
> $$R''_{\text{TIM}} = \frac{\text{BLT}}{k_{\text{TIM}}} + R''_{c1} + R''_{c2} = \frac{50 \times 10^{-6}\ \text{m}}{6.0\ \text{W/m}\cdot\text{K}} + 2(5.0 \times 10^{-6}\ \text{m}^2\cdot\text{K/W})$$
> $$R''_{\text{TIM}} = 8.33 \times 10^{-6} + 10.00 \times 10^{-6} = 1.833 \times 10^{-5}\ \text{m}^2\cdot\text{K/W} = 18.33\ \text{mm}^2\cdot\text{K/W}$$
> $$A_{\text{IHS}} = (0.035\ \text{m})(0.035\ \text{m}) = 1.225 \times 10^{-3}\ \text{m}^2$$
> $$\theta_{CS} = \frac{R''_{\text{TIM}}}{A_{\text{IHS}}} = \frac{1.833 \times 10^{-5}\ \text{m}^2\cdot\text{K/W}}{1.225 \times 10^{-3}\ \text{m}^2} = 0.0150\ \text{K/W}$$
>
> **Step 2. Compute maximum $\theta_{JA}$ and required $\theta_{SA,\text{req}}$.**
> $$\theta_{JA,\max} = \frac{T_{J,\max} - T_a}{P_{\text{diss}}} = \frac{95 - 35^\circ\text{C}}{180\ \text{W}} = 0.3333\ \text{K/W}$$
> $$\theta_{SA,\text{req}} = \theta_{JA,\max} - \theta_{JC} - \theta_{CS} = 0.3333 - 0.0800 - 0.0150 = 0.2384\ \text{K/W}$$
>
> **Step 3. Find minimum cooling airflow rate.**
> $$\dot m_{\text{air}} = \frac{P_{\text{diss}}}{c_p \Delta T_{\text{air}}} = \frac{180\ \text{W}}{(1007\ \text{J/kg}\cdot\text{K})(12\ \text{K})} = 0.01490\ \text{kg/s}$$
> $$\dot V_{\text{air}} = \frac{\dot m_{\text{air}}}{\rho_{\text{air}}} = \frac{0.01490\ \text{kg/s}}{1.145\ \text{kg/m}^3} = 0.01301\ \text{m}^3/\text{s} \times 2118.88\ \frac{\text{CFM}}{\text{m}^3/\text{s}} = 27.6\ \text{CFM}$$
>
> > [!success] Answer
> > (a) $\theta_{CS} = 0.0150\ \text{K/W}$, $\theta_{JA,\max} = 0.333\ \text{K/W}$, and $\theta_{SA,\text{req}} = 0.238\ \text{K/W}$.
> > (b) Minimum airflow is $\dot m_{\text{air}} = 0.0149\ \text{kg/s}$ ($27.6\ \text{CFM}$).

> [!example] Example 6: Plate-fin heat sink sizing check for the 180 W processor
> An aluminum plate-fin heat sink ($k_{\text{fin}} = 200\ \text{W/m}\cdot\text{K}$, footprint $W = 100\ \text{mm}$ by $L = 100\ \text{mm}$) with $N = 25$ fins of height $H = 40\ \text{mm}$ and thickness $t_f = 1.0\ \text{mm}$ is mounted on a vapor-chamber baseplate for the $180\ \text{W}$ processor in Example 5. At the design airflow ($\dot m_{\text{air}} = 0.01490\ \text{kg/s}$), the average convective coefficient on the fins is $h = 55\ \text{W/m}^2\cdot\text{K}$. Compute the fin efficiency $\eta_f$, overall surface efficiency $\eta_o$, effective sink-to-ambient resistance $\theta_{SA,\text{eff}}$, and resulting silicon junction temperature $T_J$. *(Method from Bergman et al., 8th ed., Ch. 3, pp. 155-162)*
>
> **Basis:** Isothermal vapor-chamber baseplate ($R_{\text{sp}} \approx 0$); adiabatic corrected fin length $L_c = H + t_f/2$; mean air temperature accounted via caloric resistance.
>
> **Step 1. Compute fin spacing, fin parameter $m$, and single-fin efficiency $\eta_f$.**
> $$s = \frac{W - N t_f}{N - 1} = \frac{100 - 25(1.0)}{24} = 3.125\ \text{mm}$$
> $$L_c = H + \frac{t_f}{2} = 0.040 + 0.0005 = 0.0405\ \text{m}$$
> $$m = \sqrt{\frac{2 h}{k_{\text{fin}} t_f}} = \sqrt{\frac{2(55\ \text{W/m}^2\cdot\text{K})}{(200\ \text{W/m}\cdot\text{K})(0.0010\ \text{m})}} = \sqrt{550} = 23.45\ \text{m}^{-1}$$
> $$m L_c = (23.45\ \text{m}^{-1})(0.0405\ \text{m}) = 0.9498$$
> $$\eta_f = \frac{\tanh(0.9498)}{0.9498} = \frac{0.7397}{0.9498} = 0.7788 \quad (77.9\%)$$
>
> **Step 2. Compute total heat transfer area $A_t$ and overall surface efficiency $\eta_o$.**
> $$A_f = 2 L L_c = 2(0.100\ \text{m})(0.0405\ \text{m}) = 0.00810\ \text{m}^2 \implies N A_f = 25(0.00810) = 0.2025\ \text{m}^2$$
> $$A_b = (W - N t_f) L = (0.100 - 0.025)(0.100) = 0.00750\ \text{m}^2$$
> $$A_t = N A_f + A_b = 0.2025 + 0.00750 = 0.2100\ \text{m}^2$$
> $$\eta_o = 1 - \frac{N A_f}{A_t}(1 - \eta_f) = 1 - \frac{0.2025}{0.2100}(1 - 0.7788) = 0.7867 \quad (78.7\%)$$
>
> **Step 3. Compute convective resistance, caloric resistance, and final $T_J$.**
> $$\theta_{SA,\text{conv}} = \frac{1}{\eta_o h A_t} = \frac{1}{(0.7867)(55\ \text{W/m}^2\cdot\text{K})(0.2100\ \text{m}^2)} = 0.1101\ \text{K/W}$$
> $$\theta_{\text{caloric}} = \frac{1}{2 \dot m_{\text{air}} c_p} = \frac{1}{2(0.01490\ \text{kg/s})(1007\ \text{J/kg}\cdot\text{K})} = 0.0333\ \text{K/W}$$
> $$\theta_{SA,\text{eff}} = 0.1101 + 0.0333 = 0.1434\ \text{K/W} < \theta_{SA,\text{req}} = 0.2384\ \text{K/W}$$
> $$T_J = T_a + P_{\text{diss}}(\theta_{JC} + \theta_{CS} + \theta_{SA,\text{eff}}) = 35.0 + 180(0.0800 + 0.0150 + 0.1434) = 77.9^\circ\text{C}$$
>
> > [!success] Answer
> > $\eta_f = 77.9\%$, $\eta_o = 78.7\%$, $\theta_{SA,\text{eff}} = 0.143\ \text{K/W}$, and $T_J = 77.9^\circ\text{C}$ (leaving a $17.1^\circ\text{C}$ margin below $T_{J,\max} = 95^\circ\text{C}$).

## 6. Self-checks

Try each problem on scratch paper before opening the folded answer.

> [!question]- Self-check 1: Comparing water and methanol via the Merit number
> At $50^\circ\text{C}$, saturated water has $\rho_l = 988\ \text{kg/m}^3$, $\sigma = 0.0679\ \text{N/m}$, $h_{fg} = 2382.7\ \text{kJ/kg}$, and $\mu_l = 5.47 \times 10^{-4}\ \text{Pa}\cdot\text{s}$, while methanol has $\rho_l = 764\ \text{kg/m}^3$, $\sigma = 0.0201\ \text{N/m}$, $h_{fg} = 1125\ \text{kJ/kg}$, and $\mu_l = 3.96 \times 10^{-4}\ \text{Pa}\cdot\text{s}$. Compute $M$ for both fluids and their ratio $M_{\text{water}} / M_{\text{methanol}}$.
>
> > [!success]- Answer
> > $M_{\text{water}} = (988)(0.0679)(2.3827 \times 10^6) / (5.47 \times 10^{-4}) = 2.92 \times 10^{11}\ \text{W/m}^2$.
> > $M_{\text{methanol}} = (764)(0.0201)(1.125 \times 10^6) / (3.96 \times 10^{-4}) = 4.36 \times 10^{10}\ \text{W/m}^2$.
> > Ratio: $M_{\text{water}} / M_{\text{methanol}} = 6.70$. Water carries nearly seven times more capillary heat transport in the same horizontal wick.

> [!question]- Self-check 2: Maximum vertical capillary lift height
> What is the maximum vertical height $h_{\max} = 2\sigma / (\rho_l g r_{\text{eff}})$ to which saturated water at $70^\circ\text{C}$ ($\sigma = 0.0644\ \text{N/m}$, $\rho_l = 977.8\ \text{kg/m}^3$) can be lifted against gravity in (a) a fine sintered wick ($r_{\text{eff}} = 20\ \mu\text{m}$) and (b) a coarse screen wick ($r_{\text{eff}} = 100\ \mu\text{m}$)?
>
> > [!success]- Answer
> > (a) $h_{\max} = 2(0.0644) / [(977.8)(9.81)(20 \times 10^{-6})] = 0.671\ \text{m} = 67.1\ \text{cm}$.
> > (b) $h_{\max} = 0.134\ \text{m} = 13.4\ \text{cm}$. A $25\ \text{cm}$ vertical pipe with the evaporator on top will work with the $20\ \mu\text{m}$ sintered wick but will completely dry out with the $100\ \mu\text{m}$ screen wick.

> [!question]- Self-check 3: Why does nucleate boiling inside a wick hurt a heat pipe when nucleate boiling is ideal in a boiler?
> Contrast bubble behavior in a pool boiler (from [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]]) against bubble formation inside a sintered heat pipe wick.
>
> > [!success]- Answer
> > In an open pool boiler, vapor bubbles detach from the heated wall, rise away by buoyancy, and draw fresh liquid into the wall. Inside a fine porous heat pipe wick, bubbles are physically trapped by the solid matrix; they displace liquid from the pores, choke off capillary return flow, and cause rapid local dryout and wall overheating.

> [!question]- Self-check 4: Estimating $T_J$ on a live circuit board using $\Psi_{JT}$
> A graphics processor dissipates $P_{\text{total}} = 65\ \text{W}$ on a multi-layer PCB. A thermocouple bonded to the center of the package top reads $T_T = 78.2^\circ\text{C}$. The datasheet lists $\theta_{JC} = 0.35\ \text{K/W}$ and $\Psi_{JT} = 0.14\ \text{K/W}$. Which parameter should be used to estimate $T_J$, and what is $T_J$?
>
> > [!success]- Answer
> > Use **$\Psi_{JT}$** because heat escapes through both the top heat sink and the PCB in real operation: $T_J = T_T + \Psi_{JT} P_{\text{total}} = 78.2 + (0.14)(65) = 87.3^\circ\text{C}$. Using $\theta_{JC}$ would wrongly predict $101.0^\circ\text{C}$.

> [!question]- Self-check 5: Contact-dominated TIM upgrade
> A TIM layer has $\text{BLT} = 40\ \mu\text{m}$, $k_1 = 4.0\ \text{W/m}\cdot\text{K}$, and total contact resistance $R''_{c1} + R''_{c2} = 15.0\ \text{mm}^2\cdot\text{K/W}$. If you replace the paste with an expensive compound of $k_2 = 12.0\ \text{W/m}\cdot\text{K}$ at the same BLT and contact resistance, by what percentage does total $R''_{\text{TIM}}$ drop?
>
> > [!success]- Answer
> > Original: $R''_1 = (40/4.0) + 15.0 = 25.0\ \text{mm}^2\cdot\text{K/W}$.
> > New: $R''_2 = (40/12.0) + 15.0 = 18.33\ \text{mm}^2\cdot\text{K/W}$.
> > Reduction: $(25.0 - 18.33)/25.0 = 26.7\%$. Because contact resistance represents $60\%$ of the original impedance, tripling $k_{\text{TIM}}$ yields only a $27\%$ improvement.

> [!question]- Self-check 6: Detecting noncondensable gas (NCG) in a field heat pipe
> A copper-water heat pipe that previously ran with a $3^\circ\text{C}$ end-to-end drop now shows $T_e = 88^\circ\text{C}$ while the last $40\%$ of the condenser sits near room temperature ($30^\circ\text{C}$). What is the most likely physical cause?
>
> > [!success]- Answer
> > **Noncondensable gas (NCG) generation or a micro-leak.** Vapor sweeps NCG to the cold end of the condenser, creating a sharp cold zone that blocks condensation, shrinks active $L_c$, and raises evaporator temperature.

> [!question]- Self-check 7: Choosing between a heat pipe and a vapor chamber
> A $12\ \text{mm} \times 12\ \text{mm}$ laser diode dissipates $120\ \text{W}$ and sits directly beneath a $90\ \text{mm} \times 90\ \text{mm}$ low-profile fin array with only $4\ \text{mm}$ of base height available. Should you use a vapor chamber baseplate or a single $6\ \text{mm}$ cylindrical heat pipe?
>
> > [!success]- Answer
> > Use a **vapor chamber baseplate**. The primary bottleneck is 2D/3D spreading from a $1.44\ \text{cm}^2$ hotspot ($83\ \text{W/cm}^2$) out to an $81\ \text{cm}^2$ footprint ($A_p / A_s = 56$) within a $4\ \text{mm}$ height limit. A single cylindrical pipe only spreads heat along one axis.

## Board-Exam Solving Guide (Under 3 Minutes)

Quantitative problems in heat pipes and electronics cooling follow five rapid patterns. Identify the pattern in the first 20 seconds before opening the calculator.

1. **Heat pipe thermal resistance and $k_{\text{eff}}$:**
   - **Spot it:** Given $D_o$, wall thickness, wick thickness, $k_w$, $k_{wk}$, $L_e$, $L_a$, $L_c$, and $\dot Q$; asked for $R_{\text{hp}}$, $\Delta T$, or $k_{\text{eff}}$.
   - **3-Minute Steps:** (1) Compute $D_i = D_o - 2t_w$, $D_v = D_i - 2t_{wk}$, and $L_{\text{eff}} = 0.5 L_e + L_a + 0.5 L_c$. (2) Sum cylindrical log resistances $R_{w,e} + R_{wk,e} + R_v + R_{wk,c} + R_{w,c}$. (3) Multiply $\Delta T = \dot Q R_{\text{hp}}$, then $k_{\text{eff}} = \dot Q L_{\text{eff}} / (A_{\text{pipe}} \Delta T)$.
   - **Traps & conventions:** Use outer area $A_{\text{pipe}} = \pi D_o^2 / 4$ (not $A_{\text{wall}}$) when computing $k_{\text{eff}}$. Never use $L_t$ in place of $L_{\text{eff}}$ for conduction length.
   - **Sanity check:** $R_{wk,e} + R_{wk,c}$ should be $> 85\%$ of $R_{\text{hp}}$, and $k_{\text{eff}}$ for copper-water pipes typically lands between $5{,}000$ and $100{,}000\ \text{W/m}\cdot\text{K}$.

2. **Capillary limit and tilt angle:**
   - **Spot it:** Given fluid properties ($\rho_l, \mu_l, \sigma, h_{fg}$), wick parameters ($r_{\text{eff}}, K$), geometry, and tilt angle $\psi$.
   - **3-Minute Steps:** (1) Compute $\Delta P_{c,\max} = 2\sigma / r_{\text{eff}}$ and $\Delta P_g = \rho_l g L_t \sin\psi$. (2) Compute $A_w = \frac{\pi}{4}(D_i^2 - D_v^2)$ and $F_l = \mu_l / (K A_w \rho_l h_{fg})$ (add $F_v$ if vapor properties are given). (3) Evaluate $\dot Q_{\text{cap}} = (\Delta P_{c,\max} - \Delta P_g) / [(F_l + F_v) L_{\text{eff}}]$.
   - **Traps & conventions:** Hydrostatic head uses **total length $L_t$**, whereas viscous friction uses **effective length $L_{\text{eff}}$**. Check the sign of $\psi$: positive when evaporator is **above** condenser.
   - **Sanity check:** If $\Delta P_g \ge \Delta P_{c,\max}$, then $\dot Q_{\text{cap}} = 0$ (complete dryout).

3. **Operating limits screening (sonic, entrainment, boiling):**
   - **Spot it:** Given vapor properties ($P_v, \rho_v, T_v$) and asked which limit controls.
   - **3-Minute Steps:** (1) Compute $A_v = \pi D_v^2 / 4$. (2) Plug straight into $\dot Q_s = 0.474 A_v h_{fg}\sqrt{\rho_v P_v}$, $\dot Q_e = A_v h_{fg}\sqrt{\sigma \rho_v / (2 r_{h,w})}$, and $\dot Q_b$. (3) Pick the **minimum** value as the active limit.
   - **Traps & conventions:** Convert $T_v$ to Kelvin ($\text{K}$) in the boiling and Levy sonic formulas, and $h_{fg}$ to $\text{J/kg}$ (not $\text{kJ/kg}$).
   - **Sanity check:** For water at $50\text{ to }100^\circ\text{C}$, $\dot Q_{\text{cap}}$ is usually well below $\dot Q_e$ and $\dot Q_s$.

4. **Electronics thermal stack and TIM2 budget:**
   - **Spot it:** Given $P_{\text{diss}}$, $T_{J,\max}$, $T_a$, $\theta_{JC}$, and TIM2 specs ($\text{BLT}, k_{\text{TIM}}, R''_c, A_{\text{IHS}}$).
   - **3-Minute Steps:** (1) Compute $R''_{\text{TIM}} = \text{BLT}/k_{\text{TIM}} + R''_{c1} + R''_{c2}$ in $\text{m}^2\cdot\text{K/W}$ and divide by $A_{\text{IHS}}$ to get $\theta_{CS}$. (2) Compute $\theta_{JA,\max} = (T_{J,\max} - T_a)/P_{\text{diss}}$. (3) Subtract $\theta_{SA,\text{req}} = \theta_{JA,\max} - \theta_{JC} - \theta_{CS}$.
   - **Traps & conventions:** Watch $\text{mm}^2\cdot\text{K/W}$ vs. $\text{m}^2\cdot\text{K/W}$ ($1\ \text{m}^2 = 10^6\ \text{mm}^2$). Do not use $\theta_{JC}$ with a board-level thermocouple reading $T_T$; use $\Psi_{JT}$.
   - **Sanity check:** For a $100\text{ to }200\ \text{W}$ CPU, $\theta_{JA,\max}$ is around $0.25\text{ to }0.60\ \text{K/W}$, and a good TIM2 contributes $0.01\text{ to }0.05\ \text{K/W}$.

5. **Plate-fin heat sink sizing:**
   - **Spot it:** Given $W, L, N, H, t_f, k_{\text{fin}}, h$, and airflow rate $\dot m_{\text{air}}$.
   - **3-Minute Steps:** (1) $L_c = H + t_f/2$, $m = \sqrt{2h/(k_{\text{fin}} t_f)}$, $\eta_f = \tanh(m L_c)/(m L_c)$. (2) $A_f = 2 L L_c$, $A_b = (W - N t_f)L$, $A_t = N A_f + A_b$, $\eta_o = 1 - (N A_f/A_t)(1 - \eta_f)$. (3) $\theta_{SA,\text{eff}} = 1/(\eta_o h A_t) + 1/(2\dot m_{\text{air}} c_p)$.
   - **Traps & conventions:** Do not forget the factor of $2$ in $A_f = 2 L L_c$ (both faces of each fin) or the factor of $2$ in caloric resistance $1/(2\dot m c_p)$.
   - **Sanity check:** Well-proportioned aluminum forced-air fins run at $\eta_f \approx 70\%\text{ to }90\%$.

## Appendix A. Formula sheet

| Quantity | Formula | Key condition / units |
| :--- | :--- | :--- |
| Effective heat pipe length | $L_{\text{eff}} = 0.5 L_e + L_a + 0.5 L_c$ | Uniform heating/cooling; $\text{m}$ |
| Effective thermal conductivity | $k_{\text{eff}} = \dfrac{\dot Q L_{\text{eff}}}{A_{\text{pipe}}(T_e - T_c)}$ | $A_{\text{pipe}} = \pi D_o^2 / 4$; $\text{W/m}\cdot\text{K}$ |
| Cylindrical radial resistance | $R = \dfrac{\ln(D_{\text{out}}/D_{\text{in}})}{2\pi k L}$ | Applied to wall and wick; $\text{K/W}$ |
| Young-Laplace capillary head | $\Delta P_{c,\max} = \dfrac{2\sigma \cos\theta}{r_{\text{eff}}}$ | $\cos\theta = 1$ for full wetting; $\text{Pa}$ |
| Liquid frictional coefficient | $F_l = \dfrac{\mu_l}{K A_w \rho_l h_{fg}}$ | Darcy wick flow; $\text{Pa/(W}\cdot\text{m)}$ |
| Vapor frictional coefficient | $F_v = \dfrac{8 \mu_v}{\pi r_v^4 \rho_v h_{fg}}$ | Laminar circular core ($Re_v < 2300$) |
| Capillary heat transport limit | $\dot Q_{\text{cap}} = \dfrac{\Delta P_{c,\max} - \rho_l g L_t \sin\psi}{(F_l + F_v) L_{\text{eff}}}$ | $\psi > 0$: evaporator above condenser; $\text{W}$ |
| Liquid Merit number | $M = \dfrac{\rho_l \sigma h_{fg}}{\mu_l}$ | Working fluid figure of merit; $\text{W/m}^2$ |
| Viscous limit (Busse) | $\dot Q_v = \dfrac{r_v^2 h_{fg} \rho_v P_v A_v}{16 \mu_v L_{\text{eff}}}$ | Cold startup / low $P_v$; $\text{W}$ |
| Sonic limit (Busse / Levy) | $\dot Q_s = 0.474 A_v h_{fg}\sqrt{\rho_v P_v} = A_v \rho_v h_{fg}\sqrt{\dfrac{\gamma_v R_v T_v}{2(\gamma_v + 1)}}$ | Choked vapor ($Ma = 1$); $T_v$ in $\text{K}$ |
| Entrainment limit | $\dot Q_e = A_v h_{fg}\sqrt{\dfrac{\sigma \rho_v}{2 r_{h,w}}}$ | $We = 1$; $r_{h,w} \approx r_{\text{eff}}$; $\text{W}$ |
| Boiling limit (wick nucleation) | $\dot Q_b = \dfrac{2\pi L_e k_{wk} T_v}{h_{fg}\rho_v \ln(D_i/D_v)}\left(\dfrac{2\sigma}{r_n} - \Delta P_c\right)$ | $T_v$ in $\text{K}$; $r_n \approx 0.25\text{ to }2.5\ \mu\text{m}$ |
| Lee-Song-Au spreading resistance | $R_{\text{sp,max}} = \dfrac{(1 - \epsilon)\Phi}{k\sqrt{\pi A_s}}, \quad \Phi = \dfrac{\tanh(\lambda_c \tau) + \lambda_c/Bi}{1 + (\lambda_c/Bi)\tanh(\lambda_c \tau)}$ | $\epsilon = a/b$, $\tau = t/b$, $\lambda_c = \pi + 1/(\sqrt{\pi}\epsilon)$ |
| Junction temperature budget | $T_J = T_a + P_{\text{diss}}(\theta_{JC} + \theta_{CS} + \theta_{SA})$ | 1D primary cooling path; $^\circ\text{C}$ |
| JEDEC characterization parameter | $T_J = T_T + \Psi_{JT}\,P_{\text{total}}$ | Live PCB thermocouple estimate |
| TIM impedance (ASTM D5470) | $R''_{\text{TIM}} = \dfrac{\text{BLT}}{k_{\text{TIM}}} + R''_{c1} + R''_{c2}, \quad \theta_{CS} = \dfrac{R''_{\text{TIM}}}{A_{\text{contact}}}$ | Convert $\text{mm}^2$ to $\text{m}^2$ ($\times 10^{-6}$) |
| Plate-fin efficiency and $\theta_{SA}$ | $\eta_f = \dfrac{\tanh(m L_c)}{m L_c}, \quad \eta_o = 1 - \dfrac{N A_f}{A_t}(1 - \eta_f), \quad \theta_{SA,\text{eff}} = \dfrac{1}{\eta_o h A_t} + \dfrac{1}{2\dot m c_p}$ | $m = \sqrt{2h/(k_{\text{fin}} t_f)}$, $L_c = H + t_f/2$ |

## Appendix B. Board traps

1. **Pairing water with aluminum or carbon steel:** Water reacts with aluminum and steel to generate hydrogen NCG and disables the condenser. Always pair water with copper (or Monel/titanium) and aluminum with ammonia or acetone.
2. **Using $L_t$ in Darcy friction or $L_{\text{eff}}$ in hydrostatic gravity head:** Viscous drag acts over $L_{\text{eff}} = 0.5 L_e + L_a + 0.5 L_c$, while hydrostatic gravity head acts over the full end-to-end elevation $L_t \sin\psi$.
3. **Flipping the tilt angle sign $\psi$:** When the evaporator is **above** the condenser, gravity fights capillary return ($\Delta P_g$ is subtracted from $\Delta P_{c,\max}$). When the evaporator is **below** the condenser, gravity assists return ($\Delta P_g$ is added).
4. **Assuming axial grooves work in any orientation:** Grooved wicks have large pore radii ($150\text{ to }500\ \mu\text{m}$) and low $\Delta P_{c,\max}$; tilting the evaporator even $15^\circ$ above horizontal can trigger immediate dryout.
5. **Confusing pool boiling CHF with the heat pipe boiling limit:** Pool boiling nucleate heat transfer is desirable, whereas nucleate boiling inside a heat pipe wick traps vapor bubbles and causes evaporator dryout.
6. **Forgetting Kelvin in the boiling and sonic limits:** Both $\dot Q_b$ and the Levy sonic equation require absolute vapor temperature $T_v$ in $\text{K}$, never $^\circ\text{C}$.
7. **Mixing $\text{kJ/kg}$ and $\text{J/kg}$ for $h_{fg}$:** Every pressure-balance and limit equation uses SI base units ($h_{fg}$ in $\text{J/kg}$, $P_v$ in $\text{Pa}$). Leaving $h_{fg}$ in $\text{kJ/kg}$ throws $\dot Q$ off by a factor of $1000$.
8. **Treating $k_{\text{eff}}$ of a heat pipe as a constant material property:** Because $R_{\text{hp}}$ is dominated by fixed radial wick resistance while $k_{\text{eff}} = L_{\text{eff}} / (A_{\text{pipe}} R_{\text{hp}})$, doubling the pipe length roughly doubles $k_{\text{eff}}$.
9. **Ignoring 3D spreading resistance on wide, thin heat sinks:** Using only 1D conduction $t/(k A_p)$ for a small die on a $100 \times 100\ \text{mm}$ aluminum baseplate underestimates the peak hotspot by tens of degrees.
10. **Using $\theta_{JC}$ instead of $\Psi_{JT}$ with a board-level top-case thermocouple:** $\theta_{JC}$ assumes $100\%$ of power leaves through the top lid; on a live PCB with parallel board conduction, use $\Psi_{JT}$.
11. **Evaluating TIM resistance using only $\text{BLT}/k_{\text{TIM}}$:** In thin joints ($\text{BLT} < 50\ \mu\text{m}$), interfacial contact resistances $R''_{c1} + R''_{c2}$ often exceed the bulk conduction term.
12. **Omitting the caloric air-rise resistance $1/(2\dot m_{\text{air}} c_p)$ in low-airflow ducts:** Computing $\theta_{SA}$ purely as $1/(\eta_o h A_t)$ assumes the cooling air stays at inlet temperature $T_a$ all the way through the fins. That assumption underpredicts $T_J$ whenever $\Delta T_{\text{air}}$ is large.

## Appendix C. Source index

### Topic-to-source mapping

| Pack section | Authoritative engineering references | Worked examples / tables |
| :--- | :--- | :--- |
| Section 1 (Heat pipe cycle, fluids, $R_{\text{hp}}$) | Faghri 2e Ch. 1 & 4 (pp. 1-42, 210-218); Reay, Kew, and McGlen 6e Ch. 1 & 3 (pp. 1-18, 78-84); Chi Ch. 2 (pp. 34-40) | Ex. 1 (cylindrical thermal network & $k_{\text{eff}}$), Working fluid compatibility table |
| Section 2 (Wicks, capillary limit, Merit number) | Chi Ch. 2 (pp. 42-56); Faghri 2e Ch. 4 (pp. 185-196); Reay, Kew, and McGlen 6e Ch. 3 (pp. 74-77) | Ex. 2 (capillary limit, tilt sensitivity, Merit number), Wick comparison table |
| Section 3 (Operating limits, thermosyphons) | Faghri 2e Ch. 4 (pp. 176-209); Chi Ch. 2 (pp. 56-75); Reay, Kew, and McGlen 6e Ch. 2 & 4 (pp. 42-62, 112-128) | Ex. 3 (sonic, entrainment, and boiling limit screening) |
| Section 4 (Vapor chambers, spreading resistance) | Song, Lee, and Au 1994 IEPS Conf. (pp. 111-121); Faghri 2e Ch. 8 (pp. 521-555) | Ex. 4 (Al vs. Cu vs. vapor chamber Lee-Song-Au spreading resistance) |
| Section 5 (Electronics stack, TIMs, heat sinks) | JEDEC JESD51-12 (pp. 1-24); Bergman et al. 8e Ch. 3 (pp. 146-162); ASTM D5470 TIM impedance decomposition | Ex. 5 (180 W CPU thermal budget & TIM2), Ex. 6 (plate-fin heat sink verification), TIM comparison table |

### Figure specifications

| Filename | Section | Content |
| :--- | :--- | :--- |
| `ht-hp-01-heat-pipe-cycle.webp` | Section 1 | Cylindrical heat pipe longitudinal cutaway (evaporator, adiabatic, condenser, countercurrent vapor/liquid flow) paired with its series-parallel thermal resistance network |
| `ht-hp-02-wick-pressure-balance.webp` | Section 2 | Two-panel plot: axial vapor/liquid pressure balance at the capillary limit and tilt-angle sensitivity $\dot Q_{\text{cap}}(\psi)$ across sintered powder, screen mesh, and axial groove wicks |
| `ht-hp-03-operating-limits-envelope.webp` | Section 3 | Log-linear operating limits envelope ($\dot Q_{\max}$ vs. $T_v$) showing viscous, sonic, entrainment, capillary, and boiling limits with shaded safe operating region |
| `ht-hp-04-vapor-chamber-spreading.webp` | Section 4 | Side-by-side 3D spreading flux schematic (solid baseplate vs. vapor chamber with support pillars) and radial hotspot temperature profiles at $150\ \text{W}$ |
| `ht-hp-05-electronics-thermal-stack.webp` | Section 5 | Packaged processor vertical thermal stack (die, TIM1, IHS, TIM2, heat sink, PCB) paired with the $180\ \text{W}$ temperature ladder from $T_a = 35^\circ\text{C}$ to $T_J = 77.9^\circ\text{C}$ |
