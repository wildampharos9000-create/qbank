---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Steam distribution, piping & steam traps"
subtopic:
  - "Steam traps"
  - "Pipes & fittings"
  - "Valves"
board-subject: PIPE
status: unread
needs:
  - "[[Piping Systems]]"
  - "[[Properties of Pure Compressible Substances]]"
concepts:
  - Industrial steam distribution loop; header, top take-off, drip leg, eccentric reducer, steam separator
  - Steam line sizing; continuity, design velocity limits, Darcy-Weisbach pressure drop
  - Pressure reducing valve (PRV) station; isenthalpic throttling, superheat gain, spray desuperheating
  - Condensate load calculations; pipe warm-up load, process running load, safety factor, coil stall condition
  - Steam trap families; mechanical (float and thermostatic, inverted bucket), thermostatic (balanced pressure, bimetallic), thermodynamic (disc)
  - Steam trap installation, failure modes (fail-open vs fail-closed), and diagnostics
  - Flash steam formation; isenthalpic energy balance, flash fraction, flash vessel velocity sizing
  - Condensate return systems; two-phase return piping, hot-condensate pump NPSH and cavitation, steam-powered pumping traps, boiler fuel savings
sources:
  - "Labra, Industrial Plant Engineering Notes (PIPE), pp. 29-30"
  - "Capote & Mandawe, Industrial Plant Engineering / Power Plant Engineering Reviewer, Ch. 11, pp. 620-632"
  - "Cengel & Boles, Thermodynamics: An Engineering Approach, 8th ed. (SI), Ch. 3 & Table A-5/A-6 (IAPWS-IF97)"
  - "Spirax Sarco, The Steam and Condensate Loop, Ch. 10-14 (industrial steam practice)"
  - "Piping Systems (prerequisite pack, Sections 7.5, 8.1, 8.3)"
  - "Industrial Energy Management and Maintenance Engineering (companion pack, Section 2)"
tags:
  - industrial-plant-engineering
  - steam-distribution
  - steam-traps
  - flash-steam
  - condensate-return
  - pipe
---

# Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return

> [!abstract] Overview
> - **Section 1** builds the physical layout of an industrial steam loop (stop-check valves, pitched headers, top take-offs, drip legs, eccentric reducers, separators, water hammer) and sizes steam mains from continuity, design velocity limits, and Darcy-Weisbach pressure drop (Worked Example 1).
> - **Section 2** covers pressure reducing valve (PRV) stations, why isenthalpic throttling ($h_2 = h_1$) superheats saturated steam, and how to size spray desuperheaters (Worked Example 2).
> - **Section 3** calculates pipe warm-up condensate, steady radiation load, process batch steam demand, trap safety factors, and heat-exchanger stall conditions (Worked Examples 3 and 4).
> - **Section 4** compares the three steam trap families (mechanical, thermostatic, thermodynamic), selection rules, installation hardware, failure modes, and field diagnostics.
> - **Section 5** derives flash steam percentage from an isenthalpic energy balance and sizes flash recovery vessels against liquid carryover (Worked Example 5).
> - **Section 6** covers vented vs. pressurized condensate return, two-phase return line sizing, centrifugal pump NPSH and cavitation on hot condensate, steam-powered pumping traps, and boiler fuel savings (Worked Example 6).
> - **Section 7, Solving Guide, and Appendices A to C** provide folded self-checks, 3-minute board patterns, a grouped formula sheet, 12 board traps, and the source and figure index.

**Sources.** Labra *Industrial Plant Engineering Notes* (pp. 29-30); Capote & Mandawe *Power Plant Engineering / Industrial Plant Engineering Reviewer* (pp. 620-632); Cengel & Boles *Thermodynamics: An Engineering Approach*, 8th ed. SI (Table A-5 and Table A-6, IAPWS-IF97); Spirax Sarco *The Steam and Condensate Loop* (Ch. 10-14, industrial practice); prerequisite pack [[Piping Systems]] (Sections 7.5, 8.1, 8.3) and companion pack [[Industrial Energy Management and Maintenance Engineering]] (Section 2).

**How to read this pack.** Sections 1, 2, 4, and 6 explain hardware layout and operating mechanisms; Sections 1.2, 2.2, 3, 5, and 6.3 carry the quantitative methods tested on the PIPE board exam. Read the physical picture and diagram before looking at the equations.

**Assumed background.** Pipe schedules, wall-thickness formulas, and general valve types live in [[Piping Systems]]. Saturation properties ($T_{\text{sat}}, h_f, h_{fg}, h_g, v_g$), quality $x$, superheated vapor tables, and throttling ($h_1 = h_2$) live in [[Properties of Pure Compressible Substances]]. Energy-audit context for boiler blowdown and heat recovery lives in [[Industrial Energy Management and Maintenance Engineering]].

---

## 1. Industrial steam distribution and line sizing

In a process plant such as a food cannery, textile mill, or oil refinery, the boiler room rarely sits next to the heating equipment. Steam leaves the boiler drum at high pressure (typically $0.8\text{ to }1.5\ \text{MPa}$ abs), travels hundreds of meters through insulated carbon-steel headers, drops in pressure at point-of-use stations, gives up its latent heat of vaporization ($h_{fg}$) inside heat exchangers or jacketed kettles, and returns to the boiler house as hot liquid condensate. Every pipe slope, branch connection, reducer, and drain pocket along that path exists to keep **dry steam** moving smoothly while stripping out **liquid water** before it can block heat transfer or hammer fittings.

![[steam-01-distribution-loop.webp|760]]
*Figure 1. Complete industrial steam distribution, trapping, flash recovery, and condensate return loop showing pitched mains, top take-offs, drip legs, PRV station, flash vessel, and condensate return to the deaerator. Compiled from Labra pp. 29-30 and Spirax Sarco Ch. 10-14.*

### 1.1 Hardware layout and moisture control

Before calculating pipe diameter, picture what happens inside a live steam main. Even well-insulated steel pipe loses heat to ambient air, so a thin film of liquid condensate continuously forms along the pipe bottom. If the pipe slopes backward against steam flow, high-speed steam ($25\text{ to }40\ \text{m/s}$) piles liquid up into waves that seal the pipe bore and accelerate as solid water slugs. When a water slug hits a $90^\circ$ elbow or closed valve, its sudden deceleration generates a violent pressure spike called **water hammer**.

> [!info] Water hammer (steam systems)
> A sudden, high-magnitude pressure surge inside a steam or condensate pipe caused either by **hydraulic shock** (high-velocity steam propelling a slug of pooled condensate into a fitting or valve) or by **thermal shock** (live steam bubbles collapsing violently inside subcooled condensate).
>
> Proper pipe pitch, drip legs, eccentric reducers, and slow valve opening prevent both mechanisms. *(Labra, p. 29; Spirax Sarco, Ch. 10)*

To prevent waterlogging and water hammer, industrial steam mains follow six standard piping rules *(Labra, pp. 29-30; Spirax Sarco, Ch. 10; [[Piping Systems]], Section 8.1)*:

- **Boiler stop-check valve:** Installed at the boiler steam nozzle so steam leaves the boiler into the header, while automatically slamming shut if boiler pressure drops below header pressure (preventing backflow from parallel boilers).
- **Steam distribution manifold (header):** Collects steam from one or more boilers and distributes it to branch mains while providing an **extra separating function** that slows steam velocity and lets entrained droplets fall out *(Capote & Mandawe, p. 622; [[Piping Systems]], Section 8.1)*.
- **Pipe pitch (slope):** Pitch horizontal steam mains downward in the direction of flow at **at least 1:100** ($10\ \text{mm}$ drop per $1\ \text{m}$ of run, or roughly $1\ \text{in}$ per $8\text{ to }10\ \text{ft}$) so gravity and steam drag push condensate together toward drain points.
- **Top take-offs only:** Always pull branch lines off the **top** of the steam main (never the side or bottom). Taking steam from the top skims dry vapor while leaving water and pipe scale on the main floor.
- **Eccentric reducers (flat on bottom):** When reducing pipe diameter along a horizontal steam main, use an **eccentric reducer installed flat on the bottom** so condensate flows straight across without pooling behind a concentric step.
- **Drip legs (dirt pockets) and moisture separators:** Install full-size or near-full-size vertical drip legs every **$30\text{ to }50\ \text{m}$** along straight horizontal mains, at every low point, and immediately upstream of any vertical riser, isolation valve, or PRV. Place a baffle-type or centrifugal **moisture separator** before critical heat exchangers or PRVs to knock out suspended droplets that drip legs cannot catch.

> [!tip] Quick fact
> - **Steam main pitch:** minimum **1:100** downward in the direction of steam flow.
> - **Branch connections:** always **top take-off** to pull dry steam; never bottom take-off.
> - **Horizontal pipe reduction:** **eccentric reducer, flat on bottom** (prevents a dam of condensate).
> - **Drip leg spacing:** every **30 to 50 m** on straight mains, plus before every riser, PRV, and isolation valve.
> - **Header isolation valves:** **gate valves** (fully open or fully closed, never throttled); **globe valves** are for throttling *(Labra, p. 29; [[Piping Systems]], Section 8.1)*.

### 1.2 Steam line sizing and pressure drop

Sizing a steam pipe balances two competing penalties. An **undersized** pipe drives steam velocity too high, causing noise, wire-drawing erosion of valves by wet droplets, and excessive pressure drop that starves downstream equipment. An **oversized** pipe costs more in steel and insulation, has a larger radiating surface area, and generates more steady-state condensate.

From mass conservation (continuity), the volumetric flow rate $\dot{V}$ of steam equals mass flow rate $\dot{m}$ times specific volume $v$ at line pressure and temperature *(Cengel & Boles, Ch. 5; Labra, p. 29)*:

$$\dot{V} = \dot{m}\,v = A\,V = \frac{\pi}{4}\,D_i^2\,V$$

Solving for the required inside diameter $D_i$:

$$D_i = \sqrt{\frac{4\,\dot{m}\,v}{\pi\,V}}$$

where $\dot{m}$ is in $\text{kg/s}$, $v$ is in $\text{m}^3/\text{kg}$ (for dry saturated steam, $v = v_g$ from Table A-5), $V$ is the design steam velocity in $\text{m/s}$, and $D_i$ is in $\text{m}$.

| Steam Service | Recommended Velocity Range ($\text{m/s}$) | Practical Reason |
|---|---|---|
| Saturated steam (distribution mains) | $25\text{ to }40$ (up to $50$ max) | Limits droplet erosion and pressure drop |
| Superheated steam (HP headers, turbine leads) | $50\text{ to }77$ | No liquid droplets present; lower erosion risk |
| Atmospheric exhaust steam | $40\text{ to }60$ | Moderate specific volume |
| Low-pressure / vacuum exhaust steam | $100\text{ to }120$ | Very high specific volume $v_g$ requires higher $V$ to keep pipe size practical |

*(Labra, p. 29; Spirax Sarco, Ch. 10; [[Piping Systems]], Section 7.5)*

Once you pick a commercial nominal pipe size (NPS) and schedule from ASME B36.10M (as established in [[Piping Systems]], Section 7.5), recompute the **actual velocity** $V_{\text{act}}$ using the true inside diameter $D_i = \text{OD} - 2t$, then check the frictional pressure drop over the equivalent length $L_{\text{eq}}$ (straight pipe plus fittings) using the **Darcy-Weisbach equation** *(Cengel & Cimbala; Spirax Sarco, Ch. 10)*:

$$\Delta P = f\,\frac{L_{\text{eq}}}{D_i}\,\frac{\rho\,V_{\text{act}}^2}{2}$$

where $f$ is the dimensionless Darcy friction factor (typically $0.014\text{ to }0.020$ for commercial steel steam mains in fully rough turbulent flow) and $\rho = 1/v$ is steam density in $\text{kg/m}^3$. As a plant design rule, total header pressure drop from boiler to farthest user should stay below **$5\text{ to }10\%$** of absolute inlet pressure (and ideally under $10\text{ to }20\ \text{kPa}$ per $100\ \text{m}$ of main).

> [!example] Worked Example 1. Steam Header Sizing, Actual Velocity, and Pressure Drop
> A factory distributes $4.5\ \text{kg/s}$ ($16{,}200\ \text{kg/h}$) of dry saturated steam at $1.0\ \text{MPa}$ abs through a main of equivalent length $L_{\text{eq}} = 180\ \text{m}$ with Darcy friction factor $f = 0.016$. Using a target velocity of $32\ \text{m/s}$: (a) find the required inside diameter $D_i$; (b) select between commercial Schedule 40 NPS 6 ($\text{OD} = 168.3\ \text{mm}$, $t = 7.11\ \text{mm}$) and NPS 8 ($\text{OD} = 219.1\ \text{mm}$, $t = 8.18\ \text{mm}$); and (c) compute the actual velocity and frictional pressure drop $\Delta P$ for the selected pipe. *(Board-format synthesis on Labra p. 29 and [[Piping Systems]], Section 7.5)*
>
> **Basis.** Dry saturated steam at $1.0\ \text{MPa}$ abs from IAPWS-IF97 (*Cengel & Boles, Table A-5*): $T_{\text{sat}} = 179.89\ ^\circ\text{C}$, $v_g = 0.19435\ \text{m}^3/\text{kg}$, $\rho = 1/v_g = 5.1454\ \text{kg/m}^3$. Incompressible Darcy-Weisbach check valid for $\Delta P / P_1 < 10\%$.
>
> **1. Volumetric flow rate and required inside diameter**
>
> $\dot{V} = \dot{m}\,v_g = (4.5\ \text{kg/s})(0.19435\ \text{m}^3/\text{kg}) = 0.8746\ \text{m}^3/\text{s}$
>
> $D_{\text{req}} = \sqrt{\dfrac{4\,\dot{V}}{\pi\,V}} = \sqrt{\dfrac{4(0.8746\ \text{m}^3/\text{s})}{\pi(32\ \text{m/s})}} = 0.18654\ \text{m} = 186.5\ \text{mm}$
>
> **2. Commercial pipe inside diameters and selection**
>
> NPS 6 Sch 40: $D_{i,6} = 168.3 - 2(7.11) = 154.08\ \text{mm} = 0.15408\ \text{m}$ (too small; would push $V$ to $46.9\ \text{m/s}$ and $\Delta P$ to $105.8\ \text{kPa}$, over $10\%$ of $P_1$)
>
> NPS 8 Sch 40: $D_{i,8} = 219.1 - 2(8.18) = 202.74\ \text{mm} = 0.20274\ \text{m}$ (exceeds $186.5\ \text{mm}$; select **NPS 8 Schedule 40**)
>
> **3. Actual steam velocity in NPS 8 Schedule 40**
>
> $V_{\text{act}} = \dfrac{4\,\dot{V}}{\pi\,D_{i,8}^2} = \dfrac{4(0.8746\ \text{m}^3/\text{s})}{\pi(0.20274\ \text{m})^2} = 27.09\ \text{m/s}$ (well inside the $25\text{ to }40\ \text{m/s}$ saturated steam range)
>
> **4. Frictional pressure drop (Darcy-Weisbach)**
>
> $\Delta P = f\,\dfrac{L_{\text{eq}}}{D_{i,8}}\,\dfrac{\rho\,V_{\text{act}}^2}{2} = (0.016)\left(\dfrac{180\ \text{m}}{0.20274\ \text{m}}\right)\dfrac{(5.1454\ \text{kg/m}^3)(27.09\ \text{m/s})^2}{2} = 26{,}820\ \text{Pa} = 26.82\ \text{kPa}$
>
> $\dfrac{\Delta P}{P_1} = \dfrac{26.82\ \text{kPa}}{1{,}000\ \text{kPa}} = 2.68\%$ (well below the $5\text{ to }10\%$ header limit)
>
> > [!success] Answer
> > (a) Required $D_i = \mathbf{186.5\ \text{mm}}$; (b) select **NPS 8 Schedule 40** ($D_i = 202.74\ \text{mm}$); (c) actual velocity is **$27.1\ \text{m/s}$** and pressure drop is **$26.8\ \text{kPa}$** ($2.68\%$ of inlet pressure).

---

## 2. Pressure reducing stations and desuperheating

A central boiler house almost always generates and distributes steam at a **higher pressure** than most process machines need. Generating and distributing at high pressure reduces specific volume $v_g$, which shrinks pipe diameter and capital cost, increases boiler thermal storage capacity against sudden load spikes, and delivers drier steam. At the process machine, however, **lower pressure** is better: saturation temperature $T_{\text{sat}}$ matches the product's safe temperature limit, equipment shells require thinner walls, and the latent heat of vaporization $h_{fg}$ is actually **higher** at lower pressure (for example, $h_{fg} = 2{,}163.4\ \text{kJ/kg}$ at $0.30\ \text{MPa}$ vs. $1{,}985.3\ \text{kJ/kg}$ at $1.20\ \text{MPa}$, nearly $9\%$ more heat per kilogram of steam). A **pressure reducing valve (PRV) station** bridges those two pressures.

![[steam-02-prv-station.webp|760]]
*Figure 2. Left: standard industrial pressure reducing valve (PRV) station with isolation gate valves, moisture separator, horizontal Y-strainer, siphoned gauges, eccentric expander, safety relief valve, and bypass globe valve. Right: isenthalpic PRV throttling ($h_2 = h_1$) plotted on IAPWS-IF97 $T$-$s$ coordinates from 1.2 MPa saturated vapor to 0.30 MPa superheated vapor.*

### 2.1 PRV station components and layout rules

A PRV is a self-acting diaphragm or pilot-operated throttling valve that senses downstream pressure $P_2$ and adjusts its port opening to hold $P_2$ constant despite upstream pressure or load swings. Never bolt a PRV into a bare pipe; a standard industrial PRV station places seven protective components around it *(Spirax Sarco, Ch. 11; Capote & Mandawe, p. 625)*:

1. **Upstream and downstream isolation gate valves:** Allow full shutoff for PRV maintenance without depressurizing the main header.
2. **Moisture separator with drip trap (upstream):** Strips water droplets before the PRV; high-speed wet steam flashing across a PRV seat cuts grooves into the metal (**wire drawing**) within weeks.
3. **Y-strainer installed on its side (horizontally):** Catches welding slag and pipe scale before the narrow PRV pilot ports. Installing the strainer screen **horizontally** instead of pointing downward prevents a pocket of liquid condensate from pooling inside the strainer basket.
4. **Upstream and downstream pressure gauges with condensate siphons:** Every steam pressure gauge requires a pigtail or U-tube **siphon** filled with cool condensate so live steam never touches the Bourdon tube *(Labra, p. 29; [[Piping Systems]], Section 8.1)*.
5. **Downstream eccentric expander (flat on bottom):** Because specific volume $v_g$ jumps sharply when pressure drops, the downstream pipe must be larger in diameter to keep velocity within $25\text{ to }40\ \text{m/s}$.
6. **Downstream safety relief valve (SRV):** Mandatory protection sized for the **full PRV fail-open capacity** to protect lower-pressure vessels downstream if the PRV diaphragm ruptures.
7. **Bypass line with a normally closed globe valve:** Permits manual throttling during PRV service (never use a gate valve on a bypass).

> [!tip] Quick fact
> - **Why distribute HP and use LP?** HP shrinks pipe size ($v_g$ is small); LP gives **higher latent heat $h_{fg}$** and safer, lower $T_{\text{sat}}$ at the heat exchanger.
> - **Y-strainer orientation on steam lines:** always install **horizontally on its side**, never with the pocket pointing straight down, so condensate cannot collect inside the strainer.
> - **PRV safety rule:** always fit a **safety relief valve** downstream sized for the PRV failing wide open.

### 2.2 Isenthalpic throttling and spray desuperheating

Flow through a PRV is a classic steady-flow **throttling process** ([[Properties of Pure Compressible Substances]]): there is no shaft work, negligible heat loss across the short valve body, and negligible net kinetic energy change once the downstream pipe expands. The steady-flow energy equation reduces to:

$$h_2 = h_1$$

Because the saturated vapor enthalpy $h_g$ of water increases with pressure up to about $3.0\ \text{MPa}$, throttling dry saturated steam from a higher pressure $P_1$ (say $1.2\ \text{MPa}$, $h_{g1} = 2{,}783.77\ \text{kJ/kg}$) down to a lower pressure $P_2$ (say $0.30\ \text{MPa}$, where $h_{g2} = 2{,}724.89\ \text{kJ/kg}$) leaves $h_2 > h_{g2}$. The steam emerges **superheated**, with degrees of superheat:

$${}^\circ\text{SH} = T_2 - T_{\text{sat}}(P_2)$$

Moderate superheat ($10\text{ to }30\ ^\circ\text{C}$) is harmless for short distribution runs and helps keep lines dry, but **superheated steam is a poor heat-transfer medium** in shell-and-tube heat exchangers compared to condensing saturated steam (gas-side convection coefficients are orders of magnitude lower than film condensation coefficients) and can scorch temperature-sensitive products. When a process requires steam near saturation, a **spray desuperheater (attemperator)** injects atomized hot condensate or demineralized water ($\dot{m}_w, h_w$) into the superheated steam ($\dot{m}_1, h_1$) to cool it to a target enthalpy $h_2$ (typically $5\text{ to }10\ ^\circ\text{C}$ above $T_{\text{sat}}$ so droplets fully evaporate).

> [!info] Desuperheater (attemperator)
> A device that injects fine droplets of clean cooling water into superheated steam so the water evaporates, lowering steam temperature toward saturation while increasing total steam mass flow.
>
> Energy and mass balance: $\dot{m}_1\,h_1 + \dot{m}_w\,h_w = (\dot{m}_1 + \dot{m}_w)\,h_2$
>
> Required spray water rate: $\dot{m}_w = \dot{m}_1\,\dfrac{h_1 - h_2}{h_2 - h_w}$
>
> Units: $\dot{m}$ in $\text{kg/s}$ (or $\text{kg/h}$), $h$ in $\text{kJ/kg}$. *(Spirax Sarco, Ch. 11; Cengel & Boles, Ch. 5)*

> [!example] Worked Example 2. PRV Throttling Superheat and Spray Desuperheater Water Rate
> Dry saturated steam at $1.2\ \text{MPa}$ abs flows at $\dot{m}_1 = 2.5\ \text{kg/s}$ through a PRV that reduces its pressure to $0.30\ \text{MPa}$ abs. (a) Find the downstream steam temperature and degrees of superheat using table interpolation. (b) A spray desuperheater downstream cools this steam to $145\ ^\circ\text{C}$ at $0.30\ \text{MPa}$ abs using clean water at $60\ ^\circ\text{C}$. Find the required spray water flow rate $\dot{m}_w$ ($\text{kg/s}$ and $\text{kg/h}$) and total outlet steam flow $\dot{m}_{\text{tot}}$. *(Board-format synthesis on Cengel & Boles Ch. 5 and Spirax Sarco Ch. 11)*
>
> **Basis.** IAPWS-IF97 steam properties (*Cengel & Boles, Tables A-4, A-5, A-6*). Isenthalpic throttling ($h_2 = h_1$) across the PRV; adiabatic mixing inside the desuperheater; compressed liquid water enthalpy approximated by $h_w \approx h_f(60\ ^\circ\text{C}) = 251.15\ \text{kJ/kg}$.
>
> **1. Inlet state and downstream saturation reference**
>
> At $P_1 = 1.2\ \text{MPa}$ abs (saturated vapor): $T_{\text{sat},1} = 187.96\ ^\circ\text{C}$, $h_1 = h_{g1} = 2{,}783.77\ \text{kJ/kg}$
>
> At $P_2 = 0.30\ \text{MPa}$ abs (saturated vapor): $T_{\text{sat},2} = 133.53\ ^\circ\text{C}$, $h_{g2} = 2{,}724.89\ \text{kJ/kg}$
>
> Since $h_2 = h_1 = 2{,}783.77\ \text{kJ/kg} > h_{g2} = 2{,}724.89\ \text{kJ/kg}$, the throttled steam is **superheated**.
>
> **2. Superheated table interpolation at $P_2 = 0.30\ \text{MPa}$ abs**
>
> | Temperature $T$ ($^\circ\text{C}$) | Enthalpy $h$ ($\text{kJ/kg}$) |
> |---|---|
> | $150.00$ | $2{,}761.18$ |
> | **$T_2$ (interpolated)** | **$2{,}783.77$** |
> | $200.00$ | $2{,}865.95$ |
>
> $f = \dfrac{2{,}783.77 - 2{,}761.18}{2{,}865.95 - 2{,}761.18} = \dfrac{22.59}{104.77} = 0.2156$
>
> $T_2 = 150.00 + 0.2156(200.00 - 150.00) = 160.78\ ^\circ\text{C}$ (exact IAPWS-IF97 value: $160.55\ ^\circ\text{C}$; difference $< 0.25\ ^\circ\text{C}$)
>
> ${}^\circ\text{SH} = T_2 - T_{\text{sat},2} = 160.55 - 133.53 = 27.02\ ^\circ\text{C}$ (using linear interpolation: $27.25\ ^\circ\text{C}$)
>
> **3. Spray desuperheater water mass flow rate**
>
> Target outlet state at $0.30\ \text{MPa}$ abs and $145\ ^\circ\text{C}$ (IAPWS-IF97): $h_{\text{out}} = 2{,}750.33\ \text{kJ/kg}$
>
> $\dot{m}_w = \dot{m}_1\,\dfrac{h_1 - h_{\text{out}}}{h_{\text{out}} - h_w} = (2.5\ \text{kg/s})\,\dfrac{2{,}783.77 - 2{,}750.33\ \text{kJ/kg}}{2{,}750.33 - 251.15\ \text{kJ/kg}} = (2.5)\,\dfrac{33.44}{2{,}499.18} = 0.03345\ \text{kg/s}$
>
> $\dot{m}_w = (0.03345\ \text{kg/s})(3{,}600\ \text{s/h}) = 120.4\ \text{kg/h}$
>
> $\dot{m}_{\text{tot}} = \dot{m}_1 + \dot{m}_w = 2.500 + 0.03345 = 2.533\ \text{kg/s}$
>
> > [!success] Answer
> > (a) Downstream temperature is **$160.6\ ^\circ\text{C}$** ($160.8\ ^\circ\text{C}$ by linear interpolation), giving **$27.0\ ^\circ\text{C}$ of superheat**; (b) required spray water is **$0.0334\ \text{kg/s}$ ($120.4\ \text{kg/h}$)** and total outlet steam flow is **$2.533\ \text{kg/s}$**.

---

## 3. Condensate loads and trap sizing

Before choosing a steam trap, you must know **how much condensate** it must pass and **what pressure difference** pushes that condensate through the trap orifice. Two errors cause most field failures: sizing a main drip trap only for steady-state radiation loss (ignoring the massive cold-startup surge), and forgetting that a temperature-controlled heat exchanger can lose positive pressure across its trap at part load (**stall**).

![[steam-06-condensate-loads-stall.webp|760]]
*Figure 3. Left: pipe warm-up condensate surge vs. steady-state running load and $2\times$ trap design capacity from Worked Example 3. Right: heat-exchanger stall condition from Worked Example 4 when a throttling control valve reduces coil pressure below return-line back pressure.*

### 3.1 Pipe warm-up load and steady running load

When a plant admits steam to a cold carbon-steel pipe at startup, the cold pipe wall absorbs sensible heat until its metal reaches the steam saturation temperature $T_{\text{sat}}$. Because condensing steam delivers its latent heat $h_{fg}$ at line pressure, the **warm-up condensate mass** $m_{\text{wu}}$ formed is *(Spirax Sarco, Ch. 11; [[Industrial Energy Management and Maintenance Engineering]], Section 2.1)*:

$$m_{\text{wu}} = \frac{m_{\text{pipe}}\,c_{p,\text{pipe}}\,(T_{\text{sat}} - T_{\text{init}})}{h_{fg}}$$

where $m_{\text{pipe}} = w_{\text{pipe}} L$ is the total pipe mass ($\text{kg}$), $w_{\text{pipe}}$ is pipe linear mass ($\text{kg/m}$), $c_{p,\text{pipe}}$ is the specific heat of steel ($\text{kJ/kg}\cdot{}^\circ\text{C}$), and $T_{\text{init}}$ is initial ambient temperature (${}^\circ\text{C}$). Dividing by the warm-up time $t_{\text{wu}}$ (in hours) gives the average startup condensation rate:

$$\dot{m}_{\text{wu}} = \frac{m_{\text{wu}}}{t_{\text{wu}}}$$

Once the pipe reaches $T_{\text{sat}}$, condensation drops to the **steady-state running (radiation) load**, driven purely by heat loss $\dot{Q}_{\text{loss}}$ ($\text{kW}$) through the insulation:

$$\dot{m}_{\text{run}} = \frac{3{,}600\,\dot{Q}_{\text{loss}}}{h_{fg}} \quad (\text{in kg/h})$$

> [!note] Convention flag: specific heat of carbon steel
> Modern engineering handbooks give carbon steel $c_p = 0.46\text{ to }0.50\ \text{kJ/kg}\cdot{}^\circ\text{C}$ (commonly $0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$). Several Philippine ME board problems explicitly state $c_p = 0.60\ \text{kJ/kg}\cdot{}^\circ\text{C}$; always use the value printed in the problem statement, and default to $0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$ when unstated.[^steel-cp]

> [!example] Worked Example 3. Pipe Warm-Up, Running Condensate Load, and Drip-Trap Sizing
> A $120\ \text{m}$ carbon-steel steam main of NPS 4 Schedule 40 ($w = 16.07\ \text{kg/m}$, $c_p = 0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$) warms from $28\ ^\circ\text{C}$ to dry saturated steam at $0.60\ \text{MPa}$ abs over a $20\text{-min}$ startup period. Steady-state insulation heat loss is $110\ \text{W/m}$, and condensate discharges to a return header at $0.15\ \text{MPa}$ abs. Compute: (a) warm-up condensate mass and average warm-up rate ($\text{kg/h}$); (b) steady-state running condensate rate ($\text{kg/h}$); and (c) required drip-trap capacity using a safety factor $\text{SF} = 2.0$ on warm-up load, along with the operating differential pressure $\Delta P_{\text{trap}}$. *(Board-format synthesis on Spirax Sarco Ch. 11 and [[Industrial Energy Management and Maintenance Engineering]], Section 2.1)*
>
> **Basis.** Dry saturated steam at $0.60\ \text{MPa}$ abs from IAPWS-IF97 (*Cengel & Boles, Table A-5*): $T_{\text{sat}} = 158.83\ ^\circ\text{C}$, $h_{fg} = 2{,}085.64\ \text{kJ/kg}$.
>
> **1. Pipe mass and warm-up condensate**
>
> $m_{\text{pipe}} = (120\ \text{m})(16.07\ \text{kg/m}) = 1{,}928.40\ \text{kg}$
>
> $Q_{\text{wu}} = m_{\text{pipe}}\,c_p\,(T_{\text{sat}} - T_{\text{init}}) = (1{,}928.40\ \text{kg})(0.49\ \text{kJ/kg}\cdot{}^\circ\text{C})(158.83 - 28)\ ^\circ\text{C} = 123{,}625.7\ \text{kJ}$
>
> $m_{\text{wu}} = \dfrac{123{,}625.7\ \text{kJ}}{2{,}085.64\ \text{kJ/kg}} = 59.27\ \text{kg}$
>
> $\dot{m}_{\text{wu}} = \dfrac{59.27\ \text{kg}}{20/60\ \text{h}} = 177.82\ \text{kg/h}$
>
> **2. Steady-state running condensate rate**
>
> $\dot{Q}_{\text{loss}} = \dfrac{(110\ \text{W/m})(120\ \text{m})}{1{,}000\ \text{W/kW}} = 13.20\ \text{kW}$
>
> $\dot{m}_{\text{run}} = \dfrac{(13.20\ \text{kJ/s})(3{,}600\ \text{s/h})}{2{,}085.64\ \text{kJ/kg}} = 22.78\ \text{kg/h}$
>
> Notice that warm-up load ($177.8\ \text{kg/h}$) is nearly **8 times** the steady running load ($22.8\ \text{kg/h}$).
>
> **3. Trap sizing capacity and differential pressure**
>
> $\dot{m}_{\text{trap}} = \text{SF} \times \dot{m}_{\text{wu}} = 2.0 \times 177.82\ \text{kg/h} = 355.6\ \text{kg/h}$
>
> $\Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}} = 0.60 - 0.15 = 0.45\ \text{MPa} = 450\ \text{kPa}$
>
> > [!success] Answer
> > (a) **$59.3\ \text{kg}$** warm-up condensate at **$177.8\ \text{kg/h}$**; (b) steady running load is **$22.8\ \text{kg/h}$**; (c) size the drip trap for **$356\ \text{kg/h}$** at **$\Delta P = 450\ \text{kPa}$**.

### 3.2 Process heat-exchanger loads and coil stall

For a continuous process heater delivering heat transfer rate $\dot{Q}$ ($\text{kW}$), the steam demand is $\dot{m}_s = 3{,}600\,\dot{Q}/h_{fg}$ (in $\text{kg/h}$). For a **batch heater** (such as a jacketed kettle) warming a product mass $m_p$ of specific heat $c_p$ by $\Delta T$ over batch time $t$ (in hours) with fractional thermal loss $\varepsilon$:

$$\dot{m}_s = \frac{(1 + \varepsilon)\,m_p\,c_p\,\Delta T}{t\,h_{fg}}$$

Plants prefer **indirect heating** (steam coils or jackets) over **direct steam injection** (sparging live steam directly into a tank). Direct steam injection mixes condensed steam into the liquid, **diluting the product** and **preventing condensate recovery** back to the boiler *(Capote & Mandawe, p. 628; Labra, p. 30)*.

To select a trap from a manufacturer capacity chart, multiply the calculated condensate load by a **safety (load) factor** and evaluate capacity at the **minimum operating differential pressure** $\Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}}$:

| Application | Typical Safety Factor ($\text{SF}$) |
|---|---|
| Steam main drip legs (on warm-up load) | $2.0$ |
| Tracer lines and unit heaters | $2.0$ |
| Shell-and-tube heat exchangers, jacketed kettles | $2.0\text{ to }3.0$ |
| Air heater coils / large startup surges | $3.0$ |

*(Spirax Sarco, Ch. 11)*

A dangerous operating condition called **stall** happens on temperature-controlled heat exchangers that discharge into an elevated or pressurized return line. At light load, the temperature control valve throttles steam pressure inside the coil downward until $P_{\text{in}}$ drops to or below the condensate back pressure $P_{\text{back}}$ (which equals downstream receiver pressure plus static lift $\rho_w g h_{\text{lift}}$ plus return-line friction). Once $\Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}} \le 0$, **no steam trap of any type can push condensate uphill**. Condensate backs up into the coil, causing erratic temperature swings, corrosion, and violent water hammer when the control valve reopens. The fix is to eliminate the lift (gravity drain) or install a **pumping trap (automatic pump-trap)** at the coil outlet.

> [!tip] Quick fact
> - **Trap sizing equation:** $\dot{m}_{\text{design}} = \text{SF} \times \dot{m}_{\text{cond}}$, evaluated at minimum $\Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}}$.
> - **Static lift back pressure:** every **$1\ \text{m}$** of vertical condensate lift adds roughly **$9.4\text{ to }9.8\ \text{kPa}$** ($\approx 0.1\ \text{bar}$) of back pressure.
> - **Stall rule:** if $P_{\text{in}} \le P_{\text{back}}$, the coil stalls regardless of trap size; use a pumping trap or gravity drain.
> - **Direct steam injection drawback:** dilutes the heated liquid and loses the condensate permanently.

> [!example] Worked Example 4. Batch Kettle Steam Demand and Part-Load Stall Check
> A jacketed kettle heats $2{,}400\ \text{kg}$ of liquid food product ($c_p = 3.85\ \text{kJ/kg}\cdot{}^\circ\text{C}$) from $25\ ^\circ\text{C}$ to $95\ ^\circ\text{C}$ in $45\ \text{min}$ using dry saturated steam at $0.40\ \text{MPa}$ abs. Jacket radiation losses equal $8\%$ of useful product heat. (a) Find the average steam consumption ($\text{kg/h}$) and required trap capacity using $\text{SF} = 2.5$. (b) Near the end of the batch, the temperature control valve throttles jacket steam pressure down to $0.12\ \text{MPa}$ abs while the trap must lift condensate $3.5\ \text{m}$ into an atmospheric return header ($0.101325\ \text{MPa}$ abs, $\rho_w = 960\ \text{kg/m}^3$, negligible pipe friction). Determine whether the kettle stalls. *(Board-format synthesis on Spirax Sarco Ch. 11)*
>
> **Basis.** Saturated steam at $0.40\ \text{MPa}$ abs (IAPWS-IF97, *Cengel & Boles, Table A-5*): $T_{\text{sat}} = 143.61\ ^\circ\text{C}$, $h_{fg} = 2{,}133.33\ \text{kJ/kg}$.
>
> **1. Useful heat, total heat, and average steam rate**
>
> $Q_{\text{use}} = m_p\,c_p\,(T_2 - T_1) = (2{,}400\ \text{kg})(3.85\ \text{kJ/kg}\cdot{}^\circ\text{C})(95 - 25)\ ^\circ\text{C} = 646{,}800\ \text{kJ}$
>
> $Q_{\text{tot}} = 1.08 \times 646{,}800\ \text{kJ} = 698{,}544\ \text{kJ}$
>
> $\dot{m}_s = \dfrac{Q_{\text{tot}}}{t\,h_{fg}} = \dfrac{698{,}544\ \text{kJ}}{(45/60\ \text{h})(2{,}133.33\ \text{kJ/kg})} = 436.59\ \text{kg/h}$
>
> $\dot{m}_{\text{trap}} = 2.5 \times 436.59\ \text{kg/h} = 1{,}091.5\ \text{kg/h}$
>
> **2. Back pressure and stall check at part load**
>
> $P_{\text{lift}} = \rho_w\,g\,h_{\text{lift}} = (960\ \text{kg/m}^3)(9.81\ \text{m/s}^2)(3.5\ \text{m}) = 32{,}962\ \text{Pa} = 32.96\ \text{kPa}$
>
> $P_{\text{back}} = P_{\text{atm}} + P_{\text{lift}} = 101.325 + 32.96 = 134.29\ \text{kPa abs}$
>
> $\Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}} = 120.0 - 134.29 = -14.29\ \text{kPa} < 0$
>
> Because $\Delta P_{\text{trap}}$ is negative, **the kettle stalls** and waterlogs at the end of the batch.
>
> > [!success] Answer
> > (a) Average steam demand is **$436.6\ \text{kg/h}$** and trap design capacity is **$1{,}092\ \text{kg/h}$**; (b) **yes, the kettle stalls** because $P_{\text{in}} = 120.0\ \text{kPa abs} < P_{\text{back}} = 134.3\ \text{kPa abs}$ ($\Delta P = -14.3\ \text{kPa}$).

---

## 4. Steam traps

Every steam heating coil and header drip leg ends at a **steam trap**, an automatic valve that opens to discharge **condensate, air, and non-condensable gases** while closing tight against **live steam** *(Labra, p. 30; [[Piping Systems]], Section 8.3)*. Air removal is just as important as water removal: even a thin insulating blanket of air inside a heat exchanger lowers partial pressure of steam (Dalton's law), drops $T_{\text{sat}}$, and cuts heat transfer sharply.

![[steam-03-trap-families.webp|760]]
*Figure 4. Cross-sectional operating principles and application envelopes of the three steam trap families: mechanical (density), thermostatic (temperature), and thermodynamic (velocity). Synthesized from Labra p. 30, Spirax Sarco Ch. 11, and [[Piping Systems]], Section 8.3.*

### 4.1 The three operating families

All industrial steam traps distinguish liquid condensate from live steam using one of three physical properties *(Labra, p. 30; Capote & Mandawe, p. 624; [[Piping Systems]], Section 8.3)*:

1. **Mechanical (Density-operated) traps** sense the huge density gap between liquid water ($\sim 900\ \text{kg/m}^3$) and steam ($\sim 1\text{ to }10\ \text{kg/m}^3$). They discharge condensate **immediately at saturation temperature** with zero waterlogging.
   - **Float and Thermostatic (F&T) trap:** A sealed hollow ball float rises with condensate level and opens a modulating valve continuously. Because a float alone cannot tell air from steam (both are low-density gases), an integral **thermostatic air vent** sits at the top of the body to purge cold air rapidly. This makes the F&T trap **better at venting air than an inverted bucket trap** and the standard choice for process heat exchangers that cannot tolerate waterlogging *(Labra, p. 30; [[Piping Systems]], Section 8.3)*.
   - **Inverted Bucket (IB) trap:** An upside-down metal bucket sits inside a water-filled body. Steam entering under the bucket makes it buoyant, lifting it to close the top discharge valve; a tiny **bleed vent hole** in the top of the bucket slowly vents air and steam so the bucket eventually sinks and discharges condensate intermittently. Inverted bucket traps are rugged against water hammer and high pressure, but they vent air slowly, require a **water seal (prime)** (so superheated steam can cause them to lose prime and blow live steam), and can freeze outdoors.
   - **Open (upright) bucket trap:** Condensate fills the body and spills into an upright bucket until it sinks and opens the discharge valve *(Labra, p. 30)*.

2. **Thermostatic (Temperature-operated) traps** sense the **temperature difference** between hot live steam and cooler subcooled condensate. Because they remain wide open when cold, they excel at startup air venting.
   - **Balanced-pressure trap:** Contains a flexible bellows or capsule filled with a volatile alcohol-water mixture whose boiling point sits a few degrees below water's $T_{\text{sat}}$ at **every pressure**. Thus the trap adjusts automatically across changing line pressures without recalibration *(Labra, p. 30; [[Piping Systems]], Section 8.3)*.
   - **Bimetallic trap:** Uses stacked strips of two metals with different thermal expansion coefficients to pull the valve closed as temperature rises. Very resistant to water hammer, superheat, and freezing; discharges subcooled condensate (useful on steam tracing lines where sensible heat recovery is wanted).

3. **Thermodynamic (Velocity / Flash-steam operated) traps** exploit Bernoulli's principle and the kinetic energy of **flash steam** *(Labra, p. 30; Spirax Sarco, Ch. 11)*.
   - **Disc trap:** A single free stainless-steel disc sits over a central inlet jet and concentric outlet ring. Cool condensate pushes the disc up and flows out. When hot saturated condensate arrives, part of it flashes to high-velocity steam under the disc, dropping static pressure beneath the disc while pressure builds in the control chamber above it and snaps the disc shut. It stays closed until heat loss from the cap condenses the control-chamber steam and starts the next cycle. Disc traps are compact, tolerate high pressure, superheat, and water hammer, and are widely used on **HP steam main drip legs**. Their main weakness is **high back pressure**: if downstream back pressure exceeds **$50\text{ to }80\%$** of absolute inlet pressure, flash velocity drops and the disc chatters or fails open.
   - **Expansion / orifice (impulse) traps:** Use a flash or expansion chamber between two flow restrictions in series *(Labra, p. 30)*.

| Trap Type | Family | Discharge | Air Venting | Water Hammer Resistance | Best Application |
|---|---|---|---|---|---|
| **Float & Thermostatic (F&T)** | Mechanical | Continuous, at $T_{\text{sat}}$ | Excellent (integral vent) | Fair (float can dent) | Process heat exchangers, coils (no waterlogging) |
| **Inverted Bucket (IB)** | Mechanical | Intermittent, at $T_{\text{sat}}$ | Slow (small vent hole) | Excellent | General process, high-pressure mains (saturated) |
| **Balanced-Pressure** | Thermostatic | Intermittent, subcooled | Excellent | Poor (bellows fragile) | Radiators, small vessels, air vents |
| **Bimetallic** | Thermostatic | Modulating, subcooled | Excellent | Excellent | Steam tracing, superheated mains, outdoors |
| **Thermodynamic Disc** | Thermodynamic | Intermittent blast, at $T_{\text{sat}}$ | Fair (can air-bind) | Excellent | HP steam main drip legs, compact installations |

*(Compiled from Labra p. 30, Spirax Sarco Ch. 11, and [[Piping Systems]], Section 8.3)*

> [!info] Return trap vs. nonreturn trap
> A **nonreturn trap** discharges condensate to a lower-pressure return header, flash tank, or atmospheric drain. A **return trap** (such as a steam-powered pumping trap) uses live boiler steam pressure to push condensate directly back into a higher-pressure receiver or boiler *(Capote & Mandawe, p. 624; [[Piping Systems]], Section 8.3)*.

### 4.2 Installation and diagnostics

Good trap selection fails if piping around the trap is wrong *(Labra, p. 30; Spirax Sarco, Ch. 11)*:

- **Never group-trap:** Connect one dedicated steam trap to each heat exchanger coil. Tying two coils to one trap lets the higher-pressure coil back-pressurize the lower-pressure coil (**short-circuiting**) and causes waterlogging.
- **Upstream Y-strainer:** Always install a strainer ahead of the trap to catch rust, scale, and dirt that would wedge the valve seat open.
- **Downstream check valve:** Required whenever condensate discharges into an overhead or pressurized return header so condensate cannot flood back into an idle coil.
- **Trap failure modes:** A trap that **fails closed** leaves the heating unit **waterlogged** (cold coil, low output, corrosion). A trap that **fails open (blow-through)** passes live steam straight into the return line. This wastes fuel and raises return-header back pressure.
- **Field diagnostics:** A healthy trap shows a clear **temperature drop** between inlet and outlet (matching saturation temperatures at $P_{\text{in}}$ vs. $P_{\text{back}}$) and crisp cycling sounds on an **ultrasonic detector**. Visually at an open test tee, **flash steam** looks like a lazy, misty white cloud drifting right from the pipe mouth, whereas **live steam** shoots out as a sharp, noisy jet with a **clear invisible gap** right at the nozzle before condensing into white mist.

> [!tip] Quick fact
> - **Best trap for a heat exchanger that cannot tolerate waterlogging:** **Float and Thermostatic (F&T)** trap (continuous drainage + superior air venting).
> - **Why F&T beats Inverted Bucket on air venting:** F&T has a dedicated **automatic thermostatic air vent**, whereas IB relies on a tiny top bleed hole.
> - **Trap fails closed** $\rightarrow$ equipment becomes **waterlogged**; **trap fails open** $\rightarrow$ **live steam loss** and high return back pressure.
> - **Mandatory upstream accessory:** **Y-strainer** to block scale and dirt from fouling the valve seat.

---

## 5. Flash steam and flash recovery vessels

When a steam trap discharges saturated liquid condensate at high pressure $P_1$ (enthalpy $h_{f1}$) into a lower-pressure return line or flash vessel at $P_2$ (where saturated liquid can hold only $h_{f2} < h_{f1}$), the liquid suddenly holds **more sensible energy than it can keep as liquid** at $P_2$. Nature restores equilibrium instantly: the excess energy $h_{f1} - h_{f2}$ boils off a fraction of the water into saturated steam at $P_2$, called **flash steam**.

![[steam-04-flash-recovery.webp|760]]
*Figure 5. Left: vertical flash steam recovery vessel showing baffled inlet, low-velocity steam disengaging zone ($V_{\text{steam}} \le 3\ \text{m/s}$), back-pressure relief valve, and bottom F&T trap. Right: IAPWS-IF97 flash steam mass fraction $x_f$ vs. upstream condensate pressure $P_1$ for three flash pressures, with Worked Example 5 marked.*

### 5.1 Flash steam mass fraction and energy balance

Treat the flash process across the trap and vessel as steady-flow **isenthalpic throttling** ($h_{\text{in}} = h_{\text{out}}$), with zero shaft work and negligible heat loss *(Cengel & Boles, Ch. 5; [[Industrial Energy Management and Maintenance Engineering]], Section 2.2)*:

$$h_{f1} = h_{f2} + x_f\,h_{fg2}$$

Solving for the **flash steam mass fraction** $x_f$ (identical in form to thermodynamic quality $x$ in [[Properties of Pure Compressible Substances]]):

$$x_f = \frac{h_{f1} - h_{f2}}{h_{fg2}}$$

For a high-pressure condensate flow rate $\dot{m}_c$:
- **Flash steam generated:** $\dot{m}_f = x_f\,\dot{m}_c$
- **Remaining liquid condensate at $P_2$:** $\dot{m}_{\text{liq}} = (1 - x_f)\,\dot{m}_c$
- **Recoverable latent heat in the flash steam:** $\dot{Q}_f = \dot{m}_f\,h_{fg2}$

> [!info] Flash steam
> Saturated steam formed spontaneously when high-pressure, high-temperature saturated condensate expands into a lower-pressure space whose saturation temperature is lower than the condensate temperature.
>
> Formula: $x_f = \dfrac{h_{f1} - h_{f2}}{h_{fg2}}$
>
> Units: $x_f$ dimensionless (or $\%$ when multiplied by $100$); $h_{f1}, h_{f2}, h_{fg2}$ in $\text{kJ/kg}$. *(Cengel & Boles, Ch. 5; Capote & Mandawe, p. 630)*

### 5.2 Flash recovery vessel sizing

A **flash vessel** is a vertical cylindrical pressure vessel that slows the incoming two-phase mixture so liquid droplets fall by gravity to the bottom (drained by an **F&T trap**) while clean LP flash steam rises out the top into a low-pressure steam header (for space heating, deaerator makeup preheating, or LP process coils). A **back-pressure relief valve** on the LP outlet vents excess flash steam if LP demand temporarily drops below flash supply.

To prevent liquid droplets from being swept upward into the LP steam main (**carryover**), industrial practice limits the **upward steam velocity inside the flash vessel** to **$V_{\text{steam}} \le 3.0\ \text{m/s}$** *(Spirax Sarco, Ch. 13)*. From continuity, the minimum vessel cross-sectional area $A_v$ and inside diameter $D_v$ are:

$$A_v = \frac{\dot{V}_f}{V_{\text{steam}}} = \frac{\dot{m}_f\,v_{g2}}{V_{\text{steam}}}, \qquad D_v = \sqrt{\frac{4\,\dot{m}_f\,v_{g2}}{\pi\,V_{\text{steam}}}}$$

where $\dot{m}_f$ is in $\text{kg/s}$ and $v_{g2}$ is the saturated vapor specific volume at flash pressure $P_2$ ($\text{m}^3/\text{kg}$).

> [!tip] Quick fact
> - **Flash fraction formula:** $x_f = (h_{f1} - h_{f2})/h_{fg2}$ (always use **absolute pressures** to look up $h_{f1}$, $h_{f2}$, and $h_{fg2}$).
> - **Typical magnitude:** flashing condensate from $1.0\ \text{MPa}$ abs to atmospheric ($0.101\ \text{MPa}$ abs) yields roughly **$15\%$** flash steam by mass, which carries over **$50\%$** of the condensate's total energy above $0\ ^\circ\text{C}$.
> - **Flash vessel design limit:** upward steam velocity $V_{\text{steam}} \le \mathbf{3.0\ \text{m/s}}$ to prevent liquid carryover; drain bottom condensate with an **F&T trap**.

> [!example] Worked Example 5. Flash Steam Recovery, Energy Savings, and Flash Vessel Diameter
> High-pressure saturated condensate leaves process traps at $P_1 = 1.0\ \text{MPa}$ abs at a rate of $\dot{m}_c = 3{,}600\ \text{kg/h}$ ($1.0\ \text{kg/s}$) and enters a flash recovery vessel operating at $P_2 = 0.20\ \text{MPa}$ abs. Compute: (a) the flash steam mass fraction $x_f$ ($\%$); (b) the flash steam rate $\dot{m}_f$ and remaining liquid condensate rate $\dot{m}_{\text{liq}}$ (both in $\text{kg/h}$); (c) the recoverable latent heat rate $\dot{Q}_f$ ($\text{kW}$); and (d) the minimum flash vessel inside diameter $D_v$ ($\text{mm}$) if upward steam velocity must not exceed $3.0\ \text{m/s}$. *(Board-format synthesis on Spirax Sarco Ch. 13 and [[Industrial Energy Management and Maintenance Engineering]], Section 2.2)*
>
> **Basis.** IAPWS-IF97 saturated steam properties (*Cengel & Boles, Table A-5*):
> - At $P_1 = 1.0\ \text{MPa}$ abs: $h_{f1} = 762.68\ \text{kJ/kg}$ ($T_{\text{sat},1} = 179.89\ ^\circ\text{C}$)
> - At $P_2 = 0.20\ \text{MPa}$ abs: $h_{f2} = 504.68\ \text{kJ/kg}$, $h_{fg2} = 2{,}201.56\ \text{kJ/kg}$, $v_{g2} = 0.88574\ \text{m}^3/\text{kg}$, $v_{f2} = 0.001061\ \text{m}^3/\text{kg}$ ($T_{\text{sat},2} = 120.21\ ^\circ\text{C}$)
>
> **1. Flash steam mass fraction**
>
> $x_f = \dfrac{h_{f1} - h_{f2}}{h_{fg2}} = \dfrac{762.68 - 504.68\ \text{kJ/kg}}{2{,}201.56\ \text{kJ/kg}} = \dfrac{258.00}{2{,}201.56} = 0.11719 = 11.72\%$
>
> **2. Mass flow rates of flash steam and liquid condensate**
>
> $\dot{m}_f = x_f\,\dot{m}_c = (0.11719)(3{,}600\ \text{kg/h}) = 421.88\ \text{kg/h} = 0.11719\ \text{kg/s}$
>
> $\dot{m}_{\text{liq}} = (1 - x_f)\,\dot{m}_c = (1 - 0.11719)(3{,}600\ \text{kg/h}) = 3{,}178.12\ \text{kg/h}$
>
> **3. Recoverable latent heat rate**
>
> $\dot{Q}_f = \dot{m}_f\,h_{fg2} = (0.11719\ \text{kg/s})(2{,}201.56\ \text{kJ/kg}) = 258.00\ \text{kW}$
>
> (Sanity check: $\dot{Q}_f = \dot{m}_c (h_{f1} - h_{f2}) = (1.0\ \text{kg/s})(258.00\ \text{kJ/kg}) = 258.00\ \text{kW}$!)
>
> **4. Minimum flash vessel inside diameter**
>
> $\dot{V}_f = \dot{m}_f\,v_{g2} = (0.11719\ \text{kg/s})(0.88574\ \text{m}^3/\text{kg}) = 0.10380\ \text{m}^3/\text{s}$
>
> $A_v = \dfrac{\dot{V}_f}{V_{\text{steam}}} = \dfrac{0.10380\ \text{m}^3/\text{s}}{3.0\ \text{m/s}} = 0.03460\ \text{m}^2$
>
> $D_v = \sqrt{\dfrac{4\,A_v}{\pi}} = \sqrt{\dfrac{4(0.03460\ \text{m}^2)}{\pi}} = 0.2099\ \text{m} = 210\ \text{mm}$ (specify at least NPS 10 or $250\ \text{mm}$ standard shell)
>
> > [!success] Answer
> > (a) **$x_f = 11.72\%$**; (b) **$\dot{m}_f = 421.9\ \text{kg/h}$** flash steam and **$\dot{m}_{\text{liq}} = 3{,}178.1\ \text{kg/h}$** liquid condensate; (c) **$\dot{Q}_f = 258.0\ \text{kW}$** recovered; (d) minimum vessel inside diameter is **$210\ \text{mm}$**.

---

## 6. Condensate return and pumping

Condensate is **distilled, hot, oxygen-free boiler water** that has already paid for fuel, water softening, demineralization, and chemical dosing. Dumping it to a sewer throws away **$15\text{ to }25\%$** of boiler heat input, forces cold makeup water into the deaerator (requiring extra steam and chemicals), and often forces the plant to inject cold municipal water just to cool the drain below local sewer temperature limits (typically $60\ ^\circ\text{C}$).

![[steam-05-condensate-return-npsh.webp|760]]
*Figure 6. Left: vented condensate receiver providing flooded static suction head $h_s$ to an electric centrifugal pump vs. steam-powered pumping trap alternative. Right: IAPWS-IF97 atmospheric pressure margin head $(P_{\text{atm}} - P_{\text{vap}})/(\rho g)$ vs. condensate temperature, showing why electric pumps cavitate near $100\ ^\circ\text{C}$ and marking Worked Example 6 at $96\ ^\circ\text{C}$.*

### 6.1 Vented vs. pressurized return and two-phase pipe sizing

Industrial condensate return networks take two basic forms *(Spirax Sarco, Ch. 14)*:

- **Vented (open/atmospheric) condensate return:** Condensate drains by gravity into a vented receiver tank at atmospheric pressure (typically $85\text{ to }98\ ^\circ\text{C}$), where a pump returns it to the boiler deaerator. Simple and inexpensive, though unrecovered flash steam vents to atmosphere unless a flash vessel sits upstream.
- **Pressurized (closed) condensate return:** Keeps condensate sealed above atmospheric pressure all the way back to a pressurized deaerator or boiler feed tank. This eliminates flash losses at higher piping and equipment cost.

A classic piping blunder is sizing a condensate return line downstream of HP steam traps as if it carried **pure liquid water**. Look back at Worked Example 5 ($1.0\ \text{MPa} \to 0.20\ \text{MPa}$): flash steam is only $11.72\%$ by **mass**, yet its specific volume ($v_{g2} = 0.88574\ \text{m}^3/\text{kg}$) is **$835$ times** the liquid specific volume ($v_{f2} = 0.001061\ \text{m}^3/\text{kg}$)! Checking the volumetric flow rates:
- Flash steam volume flow: $\dot{V}_f = 0.10380\ \text{m}^3/\text{s}$ (**$99.11\%$ of pipe cross-section!**)
- Liquid condensate volume flow: $\dot{V}_{\text{liq}} = (3{,}178.12/3{,}600)(0.001061) = 0.000937\ \text{m}^3/\text{s}$ (**$0.89\%$ of pipe cross-section**)

Therefore, **two-phase condensate return lines after HP traps must be sized for the flash steam velocity** (typically $15\text{ to }20\ \text{m/s}$ max to avoid noise and back pressure), whereas purely flooded liquid pump discharge lines are sized at normal liquid velocities ($1.5\text{ to }2.5\ \text{m/s}$).

### 6.2 Pumping hot condensate and NPSH

Pumping cold water is easy; pumping $95\text{ to }100\ ^\circ\text{C}$ condensate destroys standard electric centrifugal pumps through **cavitation**. As water approaches $100\ ^\circ\text{C}$, its **vapor pressure $P_{\text{vap}}$** climbs rapidly toward atmospheric pressure $P_{\text{atm}} = 101.325\ \text{kPa}$. At the pump impeller eye, local static pressure dips slightly; if it falls below $P_{\text{vap}}$, condensate flashes into vapor bubbles that implode violently against the impeller vanes.

To prevent cavitation, the **Net Positive Suction Head Available ($\text{NPSH}_a$)** must exceed the pump manufacturer's **Net Positive Suction Head Required ($\text{NPSH}_r$)** (ideally with a $0.5\ \text{m}$ safety margin) *(Cengel & Cimbala; Spirax Sarco, Ch. 14)*:

$$\text{NPSH}_a = \frac{P_{\text{surf}} - P_{\text{vap}}(T)}{\rho\,g} + h_s - h_{f,\text{suction}} \ge \text{NPSH}_r$$

where $P_{\text{surf}}$ is the absolute pressure on the receiver liquid surface ($P_{\text{atm}}$ for a vented tank), $h_s$ is the vertical static elevation of the liquid surface **above** the pump centerline (positive for flooded suction), and $h_{f,\text{suction}}$ is suction-line friction loss ($\text{m}$). Notice that at $100\ ^\circ\text{C}$ in a vented tank, $P_{\text{surf}} - P_{\text{vap}} = 0$, so the **only** source of $\text{NPSH}_a$ is elevating the receiver tank above the pump by $h_s \ge \text{NPSH}_r + h_{f,\text{suction}}$.

When headroom is tight or condensate sits at $98\text{ to }100\ ^\circ\text{C}$, plants use a **steam-powered mechanical condensate pump (pressure-powered pumping trap)**. Condensate flows by gravity into the pump body until an internal float trips a motive-steam inlet valve; live steam pushes the liquid slug out through a check valve, then vents back to the receiver. Because it has no rotating impeller and no low-pressure eye, it handles boiling condensate with **zero cavitation** and **zero electrical power**.

### 6.3 Boiler fuel savings from condensate return

Returning condensate at temperature $T_c$ instead of feeding cold makeup water at $T_{\text{makeup}}$ saves sensible heat rate $\dot{Q}_{\text{save}}$ and boiler fuel rate $\dot{m}_{\text{fuel,saved}}$ *(Capote & Mandawe, p. 631; [[Industrial Energy Management and Maintenance Engineering]], Section 2.2)*:

$$\dot{Q}_{\text{save}} = \dot{m}_c\,(h_{f,c} - h_{f,\text{makeup}}) \approx \dot{m}_c\,c_w\,(T_c - T_{\text{makeup}})$$

$$\dot{m}_{\text{fuel,saved}} = \frac{\dot{Q}_{\text{save}}}{\eta_{\text{boiler}}\,\text{HHV}}$$

As a quick plant rule of thumb, every **$6\ ^\circ\text{C}$ rise** in boiler feedwater temperature cuts boiler fuel consumption by roughly **$1\%$**.

> [!tip] Quick fact
> - **Two-phase return trap:** Even $10\text{ to }12\%$ flash steam by mass fills **over $98\%$ of the return pipe volume**; size trap-discharge return lines for flash steam velocity, never liquid alone.
> - **Feedwater rule of thumb:** every **$6\ ^\circ\text{C}$ increase** in feedwater temperature saves about **$1\%$** boiler fuel.
> - **Boiling condensate pump fix:** when vented condensate nears $98\text{ to }100\ ^\circ\text{C}$, raise the receiver to satisfy $\text{NPSH}_a > \text{NPSH}_r$ or use a **steam-powered pumping trap** (zero cavitation).

> [!example] Worked Example 6. Condensate Return Fuel Savings and Pump NPSH Elevation
> An industrial plant returns $\dot{m}_c = 4{,}000\ \text{kg/h}$ of hot condensate at $96\ ^\circ\text{C}$ instead of using treated makeup water at $26\ ^\circ\text{C}$. The boiler operates $6{,}000\ \text{h/yr}$ at thermal efficiency $\eta_{\text{boiler}} = 82\%$ burning fuel oil with $\text{HHV} = 42{,}500\ \text{kJ/kg}$. (a) Compute the heat saved ($\text{kW}$) and annual fuel oil saved ($\text{metric tons/yr}$). (b) An electric centrifugal pump draws this $96\ ^\circ\text{C}$ condensate from a vented atmospheric receiver ($P_{\text{atm}} = 101.325\ \text{kPa}$). If suction-line friction loss is $h_f = 0.45\ \text{m}$ and pump $\text{NPSH}_r = 2.0\ \text{m}$, find the minimum receiver liquid elevation $h_s$ above the pump centerline to avoid cavitation (plus the recommended elevation with a $0.5\ \text{m}$ safety margin). *(Board-format synthesis on Capote & Mandawe p. 631 and Spirax Sarco Ch. 14)*
>
> **Basis.** Saturated liquid water properties from IAPWS-IF97 (*Cengel & Boles, Table A-4*):
> - At $96\ ^\circ\text{C}$: $h_{f,c} = 402.23\ \text{kJ/kg}$, $P_{\text{vap}} = 87.77\ \text{kPa}$, $\rho = 961.19\ \text{kg/m}^3$
> - At $26\ ^\circ\text{C}$: $h_{f,\text{makeup}} = 109.02\ \text{kJ/kg}$
> - Mass flow rate: $\dot{m}_c = 4{,}000 / 3{,}600 = 1.1111\ \text{kg/s}$
>
> **1. Heat saved and annual fuel oil saved**
>
> $\dot{Q}_{\text{save}} = \dot{m}_c\,(h_{f,c} - h_{f,\text{makeup}}) = (1.1111\ \text{kg/s})(402.23 - 109.02\ \text{kJ/kg}) = 325.79\ \text{kW}$
>
> (Check with $c_w = 4.187\ \text{kJ/kg}\cdot{}^\circ\text{C}$: $1.1111 \times 4.187 \times 70 = 325.66\ \text{kW}$, agreeing within $0.04\%$.)
>
> $\dot{m}_{\text{fuel,saved}} = \dfrac{\dot{Q}_{\text{save}}}{\eta_{\text{boiler}}\,\text{HHV}} = \dfrac{325.79\ \text{kJ/s}}{(0.82)(42{,}500\ \text{kJ/kg})} = 0.009348\ \text{kg/s} = 33.65\ \text{kg/h}$
>
> $\text{Annual fuel saved} = (33.65\ \text{kg/h})(6{,}000\ \text{h/yr}) = 201{,}925\ \text{kg/yr} = 201.9\ \text{metric tons/yr}$
>
> **2. Minimum static suction elevation $h_s$ for NPSH**
>
> Atmospheric vapor-pressure head margin:
>
> $h_{\text{margin}} = \dfrac{P_{\text{atm}} - P_{\text{vap}}}{\rho\,g} = \dfrac{(101.325 - 87.77) \times 10^3\ \text{Pa}}{(961.19\ \text{kg/m}^3)(9.81\ \text{m/s}^2)} = \dfrac{13{,}555}{9{,}429.3} = 1.437\ \text{m}$
>
> Setting $\text{NPSH}_a = h_{\text{margin}} + h_s - h_f \ge \text{NPSH}_r$:
>
> $h_{s,\min} = \text{NPSH}_r + h_f - h_{\text{margin}} = 2.00 + 0.45 - 1.437 = 1.013\ \text{m}$
>
> With a $0.50\ \text{m}$ safety margin: $h_{s,\text{rec}} = 1.013 + 0.50 = 1.51\ \text{m}$
>
> > [!success] Answer
> > (a) Heat saved is **$325.8\ \text{kW}$**, saving **$201.9\ \text{metric tons/yr}$** of fuel oil; (b) minimum liquid elevation above pump centerline is **$1.01\ \text{m}$** (**$1.51\ \text{m}$** recommended with $0.5\ \text{m}$ safety margin).

---

## 7. Self-checks

> [!question]- 1. Why must horizontal pipe diameter reductions on a steam main use an eccentric reducer installed flat on the bottom rather than a concentric reducer?
> > [!success]- Answer
> > A concentric reducer creates a vertical lip on the bottom of the pipe that dams up liquid condensate. High-speed steam can sweep that pooled water forward as a water-hammer slug. An eccentric reducer installed flat on the bottom keeps the lower pipe wall continuous so condensate drains straight through.

> [!question]- 2. Dry saturated steam at 1.0 MPa abs is throttled across a PRV to 0.25 MPa abs. Does the steam become wet, stay saturated, or become superheated? Why?
> > [!success]- Answer
> > It becomes **superheated**. Throttling is isenthalpic ($h_2 = h_1$). At $1.0\ \text{MPa}$, $h_{g1} = 2{,}777.12\ \text{kJ/kg}$, whereas at $0.25\ \text{MPa}$ saturated vapor enthalpy is only $h_{g2} = 2{,}716.50\ \text{kJ/kg}$. Because $h_2 > h_{g2}$, the excess enthalpy raises steam temperature above $T_{\text{sat}}(0.25\ \text{MPa})$.

> [!question]- 3. A drip trap on an insulated 150 m steam main is sized purely from steady-state radiation heat loss with a 1.5 safety factor. What happens during cold startup?
> > [!success]- Answer
> > The line **waterlogs and hammers violently** during warm-up. Cold pipe warm-up condensation is typically $5\text{ to }10$ times higher than steady radiation loss, so a trap sized only for running loss cannot clear the startup surge.

> [!question]- 4. Why is a Float and Thermostatic (F&T) trap preferred over an inverted bucket trap on a shell-and-tube heat exchanger that cannot tolerate waterlogging?
> > [!success]- Answer
> > An F&T trap drains condensate continuously right at saturation temperature as soon as it forms and has a dedicated **automatic thermostatic air vent** that purges air quickly at startup. An inverted bucket trap discharges intermittently and vents air slowly through a tiny top bleed hole.

> [!question]- 5. Why does a thermodynamic disc trap fail when downstream condensate back pressure climbs to 85% of inlet pressure?
> > [!success]- Answer
> > A disc trap relies on high-velocity flash steam across the underside of the disc (Bernoulli pressure drop) to snap the disc shut. When back pressure exceeds roughly $50\text{ to }80\%$ of absolute inlet pressure, the pressure drop is too small to generate enough flash-steam velocity, so the disc fails to close and blows live steam.

> [!question]- 6. If 12% of high-pressure condensate flashes into steam upon entering a return header, why can you not size the return pipe for liquid water flow plus 12% extra area?
> > [!success]- Answer
> > Because flash steam has a specific volume hundreds of times larger than liquid water (for example, $835\times$ larger at $0.20\ \text{MPa}$ abs). Even $12\%$ flash steam by **mass** occupies **over $98\%$ of the pipe volume**; sizing for liquid alone creates severe back pressure and water hammer.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Steam Pipe Inside Diameter and Velocity Check
- **Spot it:** Given steam mass flow $\dot{m}$, pressure $P$ (saturated or superheated), and velocity $V$ (or NPS/schedule to check velocity and $\Delta P$).
- **3-Minute Steps:**
  1. Convert $\dot{m}$ to $\text{kg/s}$ (divide $\text{kg/h}$ by $3{,}600$).
  2. Look up specific volume $v$ ($v_g$ for saturated steam, Table A-5) at **absolute pressure**.
  3. Compute $\dot{V} = \dot{m}v$ and $D_i = \sqrt{4\dot{V}/(\pi V)}$.
  4. If checking a commercial pipe, use $D_i = \text{OD} - 2t$ (never $\text{OD}$!) to find $V_{\text{act}}$ and $\Delta P = f(L_{\text{eq}}/D_i)(\rho V_{\text{act}}^2/2)$.
- **Traps & conventions:** Mixing gauge and absolute pressure when reading $v_g$; forgetting to convert $\text{kg/h}$ to $\text{kg/s}$; using $\text{OD}$ instead of $D_i$ in continuity.
- **Sanity check:** Saturated mains sit at $25\text{ to }40\ \text{m/s}$; superheated mains at $50\text{ to }77\ \text{m/s}$; header $\Delta P < 10\%$ of $P_1$.

### Pattern 2: PRV Throttling and Spray Desuperheating
- **Spot it:** Steam passes through a pressure reducing valve (PRV) from $P_1$ to $P_2$, optionally followed by spray water injection to reach target $T_{\text{out}}$.
- **3-Minute Steps:**
  1. Read $h_1$ at inlet state $(P_1, x_1\text{ or }T_1)$. Set $h_2 = h_1$.
  2. Compare $h_2$ with $h_{g2}$ at $P_2$ abs; interpolate in Table A-6 (superheated) to find $T_2$ and ${}^\circ\text{SH} = T_2 - T_{\text{sat},2}$.
  3. For spray desuperheating, read $h_{\text{out}}$ at $(P_2, T_{\text{out}})$ and $h_w \approx h_f(T_w)$, then compute $\dot{m}_w = \dot{m}_1(h_1 - h_{\text{out}})/(h_{\text{out}} - h_w)$.
- **Traps & conventions:** Assuming temperature stays at $T_{\text{sat},2}$ after a PRV (wrong; saturated steam superheats on throttling below $\sim 3\ \text{MPa}$). Forgetting that total outlet steam flow increases to $\dot{m}_1 + \dot{m}_w$.
- **Sanity check:** Spray water is usually only $1\text{ to }5\%$ of the steam flow rate for moderate desuperheating.

### Pattern 3: Pipe Warm-Up and Batch Process Condensate Load
- **Spot it:** Cold steel pipe of length $L$ and linear mass $w$ warms from $T_{\text{init}}$ to steam $T_{\text{sat}}$ in time $t_{\text{wu}}$, or a tank/kettle heats a batch of product.
- **3-Minute Steps:**
  1. Look up $T_{\text{sat}}$ and $h_{fg}$ at line absolute pressure.
  2. Compute pipe mass $m_{\text{pipe}} = wL$ and sensible heat $Q = m_{\text{pipe}}c_p(T_{\text{sat}} - T_{\text{init}})$ (use $c_p$ stated in problem, or $0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$).
  3. Divide by $h_{fg}$ for $m_{\text{wu}}$ ($\text{kg}$), divide by $t_{\text{wu}}$ (in **hours**) for $\dot{m}_{\text{wu}}$ ($\text{kg/h}$), then multiply by $\text{SF}$ ($2.0\text{ to }3.0$) for trap design capacity.
- **Traps & conventions:** Confusing $c_p = 0.49$ vs. $0.60\ \text{kJ/kg}\cdot{}^\circ\text{C}$ (use stem value); dividing by minutes instead of hours; using $h_g$ instead of $h_{fg}$ (steam condenses, releasing latent heat $h_{fg}$ only).
- **Sanity check:** Warm-up rate should be much larger than steady radiation loss; $m_{\text{wu}}$ is usually a few percent of pipe metal mass.

### Pattern 4: Coil Stall Check
- **Spot it:** Modulated/throttled heat exchanger discharging condensate upward through height $h_{\text{lift}}$ into a return header.
- **3-Minute Steps:**
  1. Compute lift back pressure $P_{\text{lift}} = \rho_w g h_{\text{lift}}/1000$ ($\text{kPa}$).
  2. Add downstream receiver/header absolute pressure: $P_{\text{back}} = P_{\text{header}} + P_{\text{lift}} + \Delta P_{\text{friction}}$.
  3. Compute $\Delta P_{\text{trap}} = P_{\text{in,min}} - P_{\text{back}}$. If $\le 0$, the coil stalls.
- **Traps & conventions:** Mixing gauge and absolute pressures; forgetting that $1\ \text{m}$ of hot water is $\approx 9.4\text{ to }9.8\ \text{kPa}$.
- **Sanity check:** Any lift over $2\text{ to }3\ \text{m}$ on a low-pressure modulated coil ($P_{\text{in}} < 0.15\ \text{MPa}$ abs) is a prime stall suspect.

### Pattern 5: Flash Steam Percentage and Flash Vessel Diameter
- **Spot it:** Saturated condensate at $P_1$ drops to flash vessel or return header at $P_2$.
- **3-Minute Steps:**
  1. Look up $h_{f1}$ at $P_1$ abs, and $h_{f2}, h_{fg2}, v_{g2}$ at $P_2$ abs.
  2. Compute $x_f = (h_{f1} - h_{f2})/h_{fg2}$, $\dot{m}_f = x_f\dot{m}_c$, and $\dot{Q}_f = \dot{m}_f h_{fg2}$.
  3. For vessel diameter, convert $\dot{m}_f$ to $\text{kg/s}$, compute $\dot{V}_f = \dot{m}_f v_{g2}$, and solve $D_v = \sqrt{4\dot{V}_f/(\pi V_{\text{steam}})}$ using $V_{\text{steam}} \le 3.0\ \text{m/s}$.
- **Traps & conventions:** Dividing by $h_{fg1}$ instead of $h_{fg2}$ (always use **downstream** $h_{fg2}$!); forgetting to convert gauge pressure to absolute pressure before table lookup.
- **Sanity check:** Flash fraction is typically $5\text{ to }20\%$ for industrial pressure drops ($0.5\text{ to }1.5\ \text{MPa}$ to LP/atm). Also $\dot{Q}_f$ must equal $\dot{m}_c(h_{f1} - h_{f2})$ identically.

### Pattern 6: Condensate Return Fuel Savings and Pump NPSH
- **Spot it:** Condensate returned at $T_c$ replaces makeup water at $T_{\text{makeup}}$; or hot condensate pump cavitation / minimum receiver height $h_s$.
- **3-Minute Steps:**
  1. Compute $\dot{Q}_{\text{save}} = \dot{m}_c(h_{f,c} - h_{f,\text{makeup}}) \approx \dot{m}_c c_w(T_c - T_{\text{makeup}})$ (with $\dot{m}_c$ in $\text{kg/s}$ for $\text{kW}$).
  2. Fuel saved rate: $\dot{m}_{\text{fuel}} = \dot{Q}_{\text{save}}/(\eta_{\text{boiler}}\,\text{HHV})$. Multiply by annual operating hours for annual savings.
  3. For NPSH, look up $P_{\text{vap}}(T_c)$ and $\rho(T_c)$ in Table A-4, compute $h_{\text{margin}} = (P_{\text{surf}} - P_{\text{vap}})/(\rho g)$, and solve $h_{s,\min} = \text{NPSH}_r + h_f - h_{\text{margin}}$.
- **Traps & conventions:** Forgetting to divide by $\eta_{\text{boiler}}$ (heat saved is boiler output, so fuel input saved is larger by $1/\eta_{\text{boiler}}$); using cold-water density $1000\ \text{kg/m}^3$ instead of hot-water density ($\approx 960\ \text{kg/m}^3$ at $96\ ^\circ\text{C}$); forgetting $\text{kPa} \to \text{Pa}$ ($\times 10^3$) in head formulas.
- **Sanity check:** Fuel savings scale roughly $1\%$ per $6\ ^\circ\text{C}$ feedwater temperature rise; above $95\ ^\circ\text{C}$ in a vented tank, $h_{\text{margin}}$ drops below $1.7\ \text{m}$, so positive receiver elevation is almost always required.

---

## Appendix A. Formula sheet

| Category | Formula | Symbols and SI Units |
|---|---|---|
| Continuity (line sizing) | $D_i = \sqrt{\dfrac{4\,\dot{m}\,v}{\pi\,V}}$ | $D_i$: inside diameter ($\text{m}$); $\dot{m}$: mass flow ($\text{kg/s}$); $v$: specific volume ($\text{m}^3/\text{kg}$); $V$: velocity ($\text{m/s}$) |
| Pipe pressure drop | $\Delta P = f\,\dfrac{L_{\text{eq}}}{D_i}\,\dfrac{\rho\,V^2}{2}$ | $\Delta P$: pressure drop ($\text{Pa}$); $f$: Darcy friction factor; $L_{\text{eq}}$: equiv. length ($\text{m}$); $\rho = 1/v$ ($\text{kg/m}^3$) |
| PRV throttling | $h_2 = h_1, \quad {}^\circ\text{SH} = T_2 - T_{\text{sat}}(P_2)$ | $h$: specific enthalpy ($\text{kJ/kg}$); $T$: temperature ($^\circ\text{C}$) |
| Spray desuperheater | $\dot{m}_w = \dot{m}_1\,\dfrac{h_1 - h_{\text{out}}}{h_{\text{out}} - h_w}$ | $\dot{m}_w$: spray water rate ($\text{kg/s}$); $h_w \approx h_f(T_w)$ ($\text{kJ/kg}$) |
| Pipe warm-up condensate | $m_{\text{wu}} = \dfrac{m_{\text{pipe}}\,c_{p,\text{pipe}}\,(T_{\text{sat}} - T_{\text{init}})}{h_{fg}}$ | $m_{\text{pipe}} = wL$ ($\text{kg}$); $c_p$: steel specific heat ($0.49$ or $0.60\ \text{kJ/kg}\cdot{}^\circ\text{C}$); $h_{fg}$ ($\text{kJ/kg}$) |
| Steady running load | $\dot{m}_{\text{run}} = \dfrac{3{,}600\,\dot{Q}_{\text{loss}}}{h_{fg}}$ | $\dot{m}_{\text{run}}$ ($\text{kg/h}$); $\dot{Q}_{\text{loss}}$ ($\text{kW}$); $h_{fg}$ ($\text{kJ/kg}$) |
| Batch heating steam | $\dot{m}_s = \dfrac{(1 + \varepsilon)\,m_p\,c_p\,\Delta T}{t\,h_{fg}}$ | $\varepsilon$: fractional loss; $t$: batch time ($\text{h}$); $\dot{m}_s$ ($\text{kg/h}$) |
| Trap design & stall | $\dot{m}_{\text{trap}} = \text{SF}\,\dot{m}_{\text{cond}}, \quad \Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}}$ | Stall if $\Delta P_{\text{trap}} \le 0$; $P_{\text{lift}} = \rho_w g h_{\text{lift}}$ ($\text{Pa}$) |
| Flash steam fraction | $x_f = \dfrac{h_{f1} - h_{f2}}{h_{fg2}}$ | $h_{f1}$ at $P_1$ abs; $h_{f2}, h_{fg2}$ at $P_2$ abs ($\text{kJ/kg}$) |
| Flash steam & heat | $\dot{m}_f = x_f\,\dot{m}_c, \quad \dot{Q}_f = \dot{m}_f\,h_{fg2}$ | $\dot{m}_f$ ($\text{kg/s}$); $\dot{Q}_f$ ($\text{kW}$) |
| Flash vessel diameter | $D_v = \sqrt{\dfrac{4\,\dot{m}_f\,v_{g2}}{\pi\,V_{\text{steam}}}}$ | Limit $V_{\text{steam}} \le 3.0\ \text{m/s}$; $v_{g2}$ at $P_2$ abs ($\text{m}^3/\text{kg}$) |
| Condensate fuel savings | $\dot{Q}_{\text{save}} = \dot{m}_c(h_{f,c} - h_{f,\text{makeup}}), \quad \dot{m}_{\text{fuel}} = \dfrac{\dot{Q}_{\text{save}}}{\eta_{\text{boiler}}\,\text{HHV}}$ | $\dot{m}_c$ ($\text{kg/s}$); $\eta_{\text{boiler}}$ (decimal); $\text{HHV}$ ($\text{kJ/kg}$) |
| Hot-condensate $\text{NPSH}_a$ | $\text{NPSH}_a = \dfrac{P_{\text{surf}} - P_{\text{vap}}(T)}{\rho\,g} + h_s - h_{f,\text{suction}} \ge \text{NPSH}_r$ | $P$ in $\text{Pa}$ abs; $h_s, h_f, \text{NPSH}$ in $\text{m}$ |

---

## Appendix B. Board traps

1. **Gauge vs. absolute pressure in steam tables:** Steam tables (Table A-5 and A-6) require **absolute pressure** ($P_{\text{abs}} = P_{\text{gauge}} + 101.325\ \text{kPa}$). Looking up $h_f$, $h_{fg}$, or $v_g$ at gauge pressure shifts flash fraction and line diameter significantly.
2. **Using $h_{fg1}$ instead of $h_{fg2}$ in the flash formula:** Flash boiling occurs at the **downstream** vessel pressure $P_2$, so always put the downstream $h_{fg2}$ in the denominator.
3. **Assuming PRV outlet steam stays saturated:** Throttling dry saturated steam from any pressure below roughly $3.0\ \text{MPa}$ down to a lower pressure produces **superheated steam** ($h_2 = h_1 > h_{g2}$). It does not stay saturated or turn wet.
4. **Using pipe OD instead of inside diameter $D_i$ in continuity:** Wall-thickness formulas in [[Piping Systems]] use outside diameter $D$, whereas flow velocity and pressure drop always use inside diameter $D_i = \text{OD} - 2t$.
5. **Forgetting the boiler efficiency denominator in fuel savings:** Sensible heat saved in feedwater equals reduced boiler *output*. Dividing by $\eta_{\text{boiler}}$ converts output savings into actual fuel *input* savings.
6. **Using $h_g$ instead of $h_{fg}$ for heating-coil condensate load:** A properly trapped heat exchanger releases only the **latent heat** $h_{fg}$ as steam condenses to saturated liquid; the sensible heat $h_f$ leaves in the condensate.
7. **Steel specific heat convention ($0.49$ vs. $0.60\ \text{kJ/kg}\cdot{}^\circ\text{C}$):** Modern handbooks use $0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$, while several Philippine board problems state $0.60\ \text{kJ/kg}\cdot{}^\circ\text{C}$. Always check the problem stem first.[^steel-cp]
8. **Concentric vs. eccentric reducers on steam mains:** Concentric reducers dam condensate on the pipe bottom; always specify an **eccentric reducer installed flat on the bottom**.
9. **Y-strainer installed vertically downward on steam lines:** On liquid lines, strainer pockets point down; on horizontal **steam** lines, install the Y-strainer **on its side** so condensate does not pool inside the screen.
10. **Group trapping multiple coils to one steam trap:** Different pressure drops across parallel coils cause **short-circuiting** and waterlogging; always install one trap per heating unit.
11. **Sizing condensate return lines for liquid water alone:** Flash steam fills over $95\text{ to }99\%$ of pipe volume downstream of HP traps; sizing for liquid causes high back pressure and water hammer.
12. **Thermodynamic disc trap on high back pressure:** Disc traps fail to close cleanly when back pressure exceeds $50\text{ to }80\%$ of inlet pressure; switch to an F&T or inverted bucket trap on high-back-pressure return lines.

---

## Appendix C. Source index

### Source mapping

| Source | Pages / Sections Used | Mapped Reading Pack Sections |
|---|---|---|
| Labra, *Industrial Plant Engineering Notes (PIPE)* | pp. 29-30 (steam piping velocities, schedule, steam traps, siphon, valves) | Sections 1.1, 1.2, 2.1, 4.1, 4.2 |
| Capote & Mandawe, *Power Plant / Industrial Plant Engineering Reviewer* | Ch. 11, pp. 620-632 (steam traps, return vs. nonreturn, flash recovery, condensate fuel savings) | Sections 1.1, 2.1, 3.2, 4.1, 5.1, 6.3 |
| Cengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed. SI | Ch. 3, Ch. 5, Tables A-4, A-5, A-6 (IAPWS-IF97 steam properties, throttling, mixing) | Sections 1.2, 2.2, 3.1, 5.1, 6.2, 6.3; Worked Examples 1-6 |
| Spirax Sarco, *The Steam and Condensate Loop* | Ch. 10-14 (distribution layout, PRV stations, warm-up/stall, trap sizing, flash vessels, pumping) | Sections 1-6; Worked Examples 1-6 |
| [[Piping Systems]] (prerequisite pack) | Sections 7.5, 8.1, 8.3 (pipe schedules, steam velocities, valves, steam trap overview) | Sections 1.1, 1.2, 2.1, 4.1, 4.2 |
| [[Industrial Energy Management and Maintenance Engineering]] | Section 2 (pipe warm-up load, flash steam recovery, condensate savings) | Sections 3.1, 5.1, 6.3 |

### Figure index

| Figure File | Section | Description | Data / Basis |
|---|---|---|---|
| `steam-01-distribution-loop.webp` | Section 1 | Industrial steam distribution, trapping, flash recovery, and condensate return loop | Redrawn schematic from Labra pp. 29-30 and Spirax Sarco Ch. 10-14 |
| `steam-02-prv-station.webp` | Section 2 | Standard PRV station layout and IAPWS-IF97 $T$-$s$ throttling plot ($1.2 \to 0.30\ \text{MPa}$) | Redrawn schematic + IAPWS-IF97 computation (Worked Example 2) |
| `steam-06-condensate-loads-stall.webp` | Section 3 | Pipe warm-up vs. running condensate load (Ex. 3) and coil stall pressure balance (Ex. 4) | Computed plots from Worked Examples 3 and 4 |
| `steam-03-trap-families.webp` | Section 4 | Operating principles of mechanical, thermostatic, and thermodynamic steam trap families | Redrawn schematic from Labra p. 30 and Spirax Sarco Ch. 11 |
| `steam-04-flash-recovery.webp` | Section 5 | Flash steam recovery vessel schematic and IAPWS-IF97 flash fraction curves | Redrawn schematic + IAPWS-IF97 curves (Worked Example 5) |
| `steam-05-condensate-return-npsh.webp` | Section 6 | Vented receiver flooded suction schematic and IAPWS-IF97 NPSH vapor-head margin curve | Redrawn schematic + IAPWS-IF97 curve (Worked Example 6) |

[^steel-cp]: Modern handbooks (*Spirax Sarco, Ch. 11*; *ASME*) list carbon steel specific heat around $0.46\text{ to }0.50\ \text{kJ/kg}\cdot{}^\circ\text{C}$ ($0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$ is standard for steam warm-up calculations). Older Philippine board reviewer problems frequently adopt $c_p = 0.60\ \text{kJ/kg}\cdot{}^\circ\text{C}$; follow the problem statement when given. All steam properties in this pack use IAPWS-IF97 (*Cengel & Boles, 8th ed. SI*), which may differ by $0.1\text{ to }0.3\%$ from older Keenan-Keyes tables used in legacy reviewers.
