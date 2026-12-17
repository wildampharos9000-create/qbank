---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Refrigerant controls & accessories"
subtopic:
  - Expansion devices
  - Controls & switches
  - Valves & piping accessories
  - System practice & servicing
concepts:
  - isenthalpic throttling and flash-gas vapor quality after expansion
  - automatic expansion valve (AEV) constant-pressure diaphragm balance
  - thermostatic expansion valve (TXV) constant-superheat balance, external equalizer, cross-charge and gas-charged MOP fade-out
  - low-side and high-side float valves for flooded evaporators
  - capillary tube Fanno-line two-phase acceleration and length sizing
  - control differential, short-cycling, thermostats, HP/LP/oil-pressure cutouts and automatic pump-down circuits
  - evaporator pressure regulators (EPR), suction/crankcase pressure regulators (SPR/CPR) and head-pressure control
  - single-phase hermetic motor starting torque and thermal overload protection
  - receivers, oil separators, filter-driers, sight glasses, suction accumulators and ASHRAE 15 relief valve sizing
  - halocarbon vs ammonia piping materials, liquid-line lift subcooling, suction oil-return velocity and lubricants
  - commissioning sequence (nitrogen pressure test, deep vacuum dehydration, charging, pump-down and purging)
  - systematic field troubleshooting using gauge pressures, superheat, subcooling and sight glass
sources:
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed., Sec. 4.24-4.25 (Piping and Lubricants, pp. 201-208), Ch. 8 (Expansion Devices, pp. 303-317), Sec. 10.6 (Installation, Service and Maintenance, pp. 359-365), Sec. 23.4-23.5 (Motors and Controls in Refrigeration Equipment, pp. 775-783)"
  - "R. S. Capote and J. A. Mandawe, Industrial Plant Engineering Reviewer, Ch. 5 (Refrigeration, pp. V-3 to V-97)"
  - "ASHRAE Standard 15 / Philippine Mechanical Engineering (PSME) Code, Refrigeration Safety and Relief Valve Provisions"
status: unread
board-subject: PIPE
tags:
  - refrigeration-systems
  - reading-pack
  - expansion-devices
  - refrigerant-controls
  - system-servicing
semester: 3rd Year - 2nd Semester
needs:
  - "[[Vapor Compression Refrigeration]]"
  - "[[Refrigeration Compressors, Condensers, and Evaporators]]"
---

# Expansion Devices, Refrigerant Controls, Valves, and System Servicing

> [!abstract] Overview
> A vapor-compression plant cannot run on a compressor, condenser, and evaporator alone. Something must hold back high-pressure liquid so the evaporator stays cold, meter flow as the cooling load swings, protect the compressor from liquid slugging and oil starvation, keep moisture and non-condensable air out of the loop, and allow technicians to open, evacuate, and recharge the circuit safely. This pack develops the mechanics of expansion devices, electrical and pressure controls, system valves, piping and oil return, commissioning procedures, and field fault diagnosis.

**Sources.** Primary derivations and worked numerical data follow C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (Sec. 4.24-4.25, Ch. 8, Sec. 10.6, and Sec. 23.4-23.5), supplemented by R. S. Capote and J. A. Mandawe, *Industrial Plant Engineering Reviewer* (Ch. 5), and ASHRAE Standard 15 / PSME Code safety provisions.

**How to read this pack.** Read Section 1 for the force balances and two-phase flow equations that govern every expansion device. Section 2 links those devices to the switches, solenoid valves, and pressure regulators that keep the plant inside safe operating limits. Section 3 maps the valves, vessels, piping velocities, and lubricants around the commercial circuit. Sections 4 and 5 cover commissioning and field troubleshooting, followed by self-checks, a three-minute board-exam solving guide, and reference appendices.

**Assumed background.** You should already be comfortable with the standard vapor-compression cycle on $p$-$h$ and $T$-$s$ diagrams from [[Vapor Compression Refrigeration]], and with compressor volumetric efficiency, condenser subcooling, and DX versus flooded evaporators from [[Refrigeration Compressors, Condensers, and Evaporators]]. This pack starts where those two packs stop: at the metering device exit of the condenser, through the controls and piping, and into field service.

---

## 1. Expansion devices and throttling mechanics

An expansion device sits between the high-pressure liquid line and the low-pressure evaporator. It performs **two simultaneous jobs**: it drops refrigerant pressure from condensing pressure $p_k$ to evaporating pressure $p_0$, and it meters liquid flow rate $\dot{m}$ to match the instantaneous boiling rate inside the evaporator.

### 1.1 Isenthalpic throttling and flash gas

Because flow through a valve orifice or capillary tube is adiabatic, involves no shaft work, and shows negligible net kinetic-energy change between the upstream liquid line and the evaporator header, the steady-flow energy equation reduces to **constant enthalpy**:

$$h_4 = h_3 = h_{f3}$$

where state 3 is liquid entering the expansion device and state 4 is the wet liquid-vapor mixture entering the evaporator. Because the enthalpy of saturated liquid at $p_0$ ($h_{f4}$) is lower than $h_{f3}$, the excess sensible energy vaporizes a fraction of the liquid immediately upon pressure drop. That instantaneously formed vapor is **flash gas**, and its mass fraction (quality $x_4$) is:

$$x_4 = \frac{h_3 - h_{f4}}{h_{g4} - h_{f4}} = \frac{h_3 - h_{f4}}{h_{fg4}}$$

Flash gas does zero cooling inside the evaporator because it has already vaporized, yet it occupies large specific volume and adds pressure drop through the distributor and coil. **Subcooling the liquid before the expansion valve** lowers $h_3$, cuts $x_4$, and delivers more usable liquid per kilogram circulated.

> [!tip] Quick fact
> Throttling is an **irreversible, constant-enthalpy** process ($h_4 = h_3$, $s_4 > s_3$). It is never isentropic. Subcooling liquid upstream of the metering device reduces flash-gas quality $x_4$ and prevents premature flashing inside the liquid line.

> [!example] Worked Example 1: Flash-Gas Quality and the Effect of Liquid Subcooling
> **Problem.** (a) Saturated liquid ammonia at $26^\circ\text{C}$ ($h_f = 303.6\text{ kJ/kg}$) expands isenthalpically into an evaporator at $2^\circ\text{C}$ ($h_f = 190.4\text{ kJ/kg}$, $h_g = 1445.6\text{ kJ/kg}$). Find the flash-gas quality entering the evaporator. (b) Liquid R-134a from a $40^\circ\text{C}$ condenser ($h_{f,\text{sat}} = 108.25\text{ kJ/kg}$) expands to $-10^\circ\text{C}$ ($h_f = 38.55\text{ kJ/kg}$, $h_g = 244.51\text{ kJ/kg}$). Compare the flash-gas fraction when saturated versus when subcooled to $32^\circ\text{C}$ ($h_f = 96.36\text{ kJ/kg}$).
>
> **Solution.**
>
> Part (a): Compute the latent heat of vaporization at $2^\circ\text{C}$:
> $$h_{fg4} = h_{g4} - h_{f4} = 1445.6\text{ kJ/kg} - 190.4\text{ kJ/kg} = 1255.20\text{ kJ/kg}$$
> Substitute into the isenthalpic quality relation ($h_4 = h_3 = 303.6\text{ kJ/kg}$):
> $$x_4 = \frac{303.6\text{ kJ/kg} - 190.4\text{ kJ/kg}}{1255.20\text{ kJ/kg}} = \frac{113.2\text{ kJ/kg}}{1255.20\text{ kJ/kg}} = 0.0902 \text{ (or } 9.02\%)$$
>
> Part (b): Latent heat of R-134a at $-10^\circ\text{C}$:
> $$h_{fg4} = 244.51\text{ kJ/kg} - 38.55\text{ kJ/kg} = 205.96\text{ kJ/kg}$$
> Saturated liquid entering at $40^\circ\text{C}$:
> $$x_{\text{sat}} = \frac{108.25\text{ kJ/kg} - 38.55\text{ kJ/kg}}{205.96\text{ kJ/kg}} = \frac{69.70\text{ kJ/kg}}{205.96\text{ kJ/kg}} = 0.3384 \text{ (or } 33.84\%)$$
> Subcooled liquid entering at $32^\circ\text{C}$:
> $$x_{\text{sub}} = \frac{96.36\text{ kJ/kg} - 38.55\text{ kJ/kg}}{205.96\text{ kJ/kg}} = \frac{57.81\text{ kJ/kg}}{205.96\text{ kJ/kg}} = 0.2807 \text{ (or } 28.07\%)$$
> Relative reduction in flash gas:
> $$\frac{x_{\text{sat}} - x_{\text{sub}}}{x_{\text{sat}}} \times 100\% = \frac{0.3384 - 0.2807}{0.3384} \times 100\% = 17.06\%$$
>
> **Check.** Ammonia has a much larger latent heat ($1255.2\text{ kJ/kg}$) than R-134a ($205.96\text{ kJ/kg}$), so its flash-gas fraction ($9.02\%$) is far smaller than R-134a ($33.84\%$). Eight degrees of subcooling trims R-134a flash gas by $17.1\%$.

### 1.2 Hand-operated expansion valve

The **hand-operated expansion valve** is a manually adjusted needle valve with a tapered plug and fine-pitch stem thread. Opening the stem widens the annular flow area; closing it restricts flow. Because its opening stays fixed once set, it cannot follow load changes: if cooling load drops, liquid floods the evaporator and slugs the compressor; if load rises, the evaporator starves. Modern plants use hand expansion valves only on **bypass lines around automatic valves** (for emergency manual operation during service) or on constant-load industrial brine tanks with full-time operators.

### 1.3 Automatic expansion valve (AEV)

An **automatic expansion valve (AEV)** holds **evaporator pressure $p_0$ constant** regardless of load swings. Look at the left panel of Figure 1. Two forces push downward to open the valve needle: atmospheric pressure $F_7$ and an adjustable regulating spring $F_5$. Two forces push upward to close the valve: evaporator pressure $F_0$ acting under the diaphragm (or bellows) and an internal closing spring $F_{14}$. At equilibrium:

$$F_7 + F_5 = F_0 + F_{14}$$

When cooling load drops, boiling slows and the compressor pulls $p_0$ down. Because $F_0$ falls while $F_5$ is fixed, the diaphragm moves downward and **opens the valve wider** to restore $p_0$. When load rises, $p_0$ rises and the valve **closes down**. That response is **backwards for variable-load evaporators**: at low load the AEV feeds more liquid and risks compressor floodback, while at high load it starves the coil.

Consequently, AEVs fit only **small, constant-load systems with critical charges** (domestic refrigerators, small ice-cream cabinets, drinking-water coolers) where the coil cannot hold enough liquid to slug the compressor. Because it caps suction pressure at $p_0$, an AEV inherently protects the compressor motor from pull-down overload, and it requires a **critical refrigerant charge** rather than a large liquid receiver.

### 1.4 Thermostatic expansion valve (TXV)

The **thermostatic expansion valve (TXV)** is the standard metering device for commercial and industrial direct-expansion (DX) evaporators. Instead of holding pressure constant, it holds **constant superheat $\Delta T_{\text{sh}}$ at the evaporator outlet**, which guarantees two things at once: the full coil length stays active with boiling liquid, and only dry vapor enters the suction line.

#### Force balance and superheat setting

A remote **feeler (sensing) bulb** is strapped tightly to the suction line right at the evaporator outlet and insulated from room air. The bulb is partially filled with a power fluid (usually the same refrigerant as the system) connected via a thin capillary to the top of the TXV diaphragm. Because the bulb sits at suction-line temperature $t_0' = t_0 + \Delta T_{\text{sh}}$, its saturation pressure $p_0'$ exceeds the evaporator saturation pressure $p_0$.

As shown in Figure 1 (Panel A, right), the bulb force $F_0'$ pushes downward to open the valve, opposed by the evaporator pressure force $F_0$ and the adjustable **superheat spring** force $F_{14}$ pushing upward:

$$F_0' = F_0 + F_{14}$$

Dividing by effective diaphragm area $A_d$ gives the pressure balance:

$$p_0' = p_0 + f_{14}$$

where $f_{14} = F_{14}/A_d$ is the spring pressure equivalent. If cooling load increases, liquid finishes boiling earlier in the coil, exit vapor gets hotter ($t_0'$ rises), bulb pressure $p_0'$ climbs above $p_0 + f_{14}$, and the valve opens wider to feed more liquid. If load falls, exit superheat shrinks, $p_0'$ drops, and the valve throttles back. Typical factory superheat settings are **$4^\circ\text{C}$ to $7^\circ\text{C}$ ($7^\circ\text{F}$ to $12^\circ\text{F}$)**.

![[refrig-exp-01-aev-txv-force-balance.webp|560]]
*Figure 1. Left: Opening and closing diaphragm force balances for an AEV (constant pressure) versus a TXV (constant superheat). Right: Effect of a 0.30 bar evaporator pressure drop on an internally equalized TXV (raising superheat from 7.0 °C to 10.4 °C) and the flatter $p$-$T$ slope of a cross-charged bulb fluid.*

#### Internal vs. external equalizer

In a short, single-circuit coil with negligible pressure drop, evaporator inlet pressure $p_{01}$ equals outlet pressure $p_{02}$, so an **internally equalized TXV** (sensing $p_{01}$ through an internal passage) works accurately. In multi-circuit coils with a **refrigerant distributor** or long serpentine circuits, friction drop $\Delta p_{\text{coil}} = p_{01} - p_{02}$ can reach $0.2\text{ to }0.5\text{ bar}$.

With an internal equalizer, the diaphragm still senses the higher inlet pressure $p_{01}$ while the bulb sits at the lower outlet saturation temperature $t_{02}$. The bulb must warm up far enough to overcome both $f_{14}$ and $\Delta p_{\text{coil}}$:

$$p_0' = p_{01} + f_{14} = p_{02} + \Delta p_{\text{coil}} + f_{14}$$

That extra pressure term inflates the actual superheat. That extra superheat starves the evaporator and cuts capacity. An **externally equalized TXV** seals off the internal passage and runs a $1/4\text{-in}$ copper **external equalizer line** from beneath the diaphragm to the suction line **immediately downstream of the sensing bulb** (so any packing-gland bleed through the equalizer cannot chill the bulb). Now the diaphragm senses $p_{02}$ directly and restores $p_0' = p_{02} + f_{14}$.

> [!tip] Quick fact
> Install an **external equalizer** whenever evaporator pressure drop exceeds about $0.14\text{ bar}$ ($2\text{ psi}$) or whenever a **refrigerant distributor** is fitted. Tap the equalizer line **downstream of the sensing bulb** and on the upper half of the suction pipe so oil does not plug it.

> [!example] Worked Example 2: TXV Superheat Shift and External Equalizer Recovery (Arora Ex. 8.1)
> **Problem.** An R-134a TXV with a straight-charged bulb is factory-set for $7^\circ\text{C}$ superheat at $0^\circ\text{C}$ evaporating temperature ($p_{\text{sat}}(0^\circ\text{C}) = 2.928\text{ bar}$, $p_{\text{sat}}(7^\circ\text{C}) = 3.748\text{ bar}$). The valve is installed on an evaporator entering at $-5^\circ\text{C}$ ($p_{01} = 2.435\text{ bar}$) with a $0.300\text{ bar}$ coil pressure drop ($t_{\text{sat}}$ at $2.135\text{ bar}$ is $-7.9^\circ\text{C}$). Find: (a) the spring pressure equivalent $f_{14}$, (b) the actual exit superheat if the valve is internally equalized, and (c) the exit superheat if an external equalizer is fitted.
>
> **Solution.**
>
> Part (a): At the $0^\circ\text{C}$ factory setting ($t_0' = 0^\circ\text{C} + 7^\circ\text{C} = 7^\circ\text{C}$):
> $$f_{14} = p_0' - p_{01} = 3.748\text{ bar} - 2.928\text{ bar} = 0.820\text{ bar}$$
>
> Part (b): Internally equalized valve senses inlet pressure $p_{01} = 2.435\text{ bar}$, so the bulb must reach:
> $$p_0' = p_{01} + f_{14} = 2.435\text{ bar} + 0.820\text{ bar} = 3.255\text{ bar}$$
> From the R-134a saturation table, $p_0' = 3.255\text{ bar}$ corresponds to $t_0' = 2.47^\circ\text{C}$.[^arora-r134a-table] Meanwhile the actual evaporator exit pressure is:
> $$p_{02} = p_{01} - \Delta p_{\text{coil}} = 2.435\text{ bar} - 0.300\text{ bar} = 2.135\text{ bar} \implies t_{02} = -7.9^\circ\text{C}$$
> Actual superheat at the coil exit:
> $$\Delta T_{\text{sh,int}} = t_0' - t_{02} = 2.47^\circ\text{C} - (-7.9^\circ\text{C}) = 10.37^\circ\text{C}$$
>
> Part (c): With an external equalizer sensing $p_{02} = 2.135\text{ bar}$:
> $$p_0' = p_{02} + f_{14} = 2.135\text{ bar} + 0.820\text{ bar} = 2.955\text{ bar}$$
> Interpolating near $0^\circ\text{C}$ ($\Delta p/\Delta T = 0.820\text{ bar}/7^\circ\text{C} = 0.1171\text{ bar}/^\circ\text{C}$):
> $$t_0' = 0^\circ\text{C} + \frac{2.955\text{ bar} - 2.928\text{ bar}}{0.1171\text{ bar}/^\circ\text{C}} = 0.23^\circ\text{C}$$
> $$\Delta T_{\text{sh,ext}} = 0.23^\circ\text{C} - (-7.9^\circ\text{C}) = 8.13^\circ\text{C}$$
>
> **Check.** Removing the $0.300\text{ bar}$ coil-drop bias cuts the superheat from $10.37^\circ\text{C}$ down to $8.13^\circ\text{C}$. Notice that even with the external equalizer, superheat rose slightly from $7.0^\circ\text{C}$ to $8.13^\circ\text{C}$ because the saturation curve $dp/dT$ is flatter at $-7.9^\circ\text{C}$ than at $0^\circ\text{C}$, so the bulb needs more degrees of superheat to generate the same $0.820\text{ bar}$ spring pressure.

#### Bulb charge types (straight, cross-charge and gas-charged)

Because the vapor-pressure curve flattens at low temperatures, a **straight-charged** bulb (filled with the same refrigerant as the system) develops wider superheat as evaporating temperature drops, as just demonstrated in Worked Example 2. Two specialized bulb charges fix specific operating problems:

1. **Cross-charged bulb:** Filled with a **different refrigerant or fluid having a flatter $p$-$T$ slope** than the system refrigerant (dashed teal curve in Figure 1, Panel B). Its pressure rises more slowly with temperature, keeping superheat nearly constant across a wide evaporating-temperature range and providing inherent hunting stability.
2. **Gas-charged (limited-charge) bulb:** Charged with a small, measured mass of liquid refrigerant that **completely evaporates at a predetermined maximum operating pressure (MOP)**, called the **fade-out point**. Above the fade-out temperature, the bulb holds only superheated vapor, whose pressure follows the ideal-gas law ($p \propto T$) instead of the steep vapor-pressure curve. Bulb pressure stops climbing, the TXV throttles shut, and the compressor motor is protected against high suction-pressure overload during hot pull-down or defrost recovery. The trade-off: **the bulb must always remain the coldest part of the power element**; if the valve head gets colder than the bulb, the tiny liquid charge migrates to the diaphragm head and the valve loses control.

> [!example] Worked Example 3: Gas-Charged TXV Fade-Out Mass
> **Problem.** A gas-charged R-134a TXV has a total internal power-element volume (bulb, capillary, and diaphragm chamber) of $V = 15\text{ cm}^3$. The valve is designed to fade out (all liquid just vaporized to dry saturated vapor) at an MOP of $p_{\text{fade}} = 3.50\text{ bar}$, where the saturated vapor specific volume of R-134a is $v_g = 0.0582\text{ m}^3/\text{kg}$. Calculate the required charge mass in grams.
>
> **Solution.**
>
> Convert power-element volume to cubic meters:
> $$V = 15\text{ cm}^3 \times 10^{-6}\text{ m}^3/\text{cm}^3 = 1.50 \times 10^{-5}\text{ m}^3$$
> At the exact fade-out point, the entire volume $V$ is filled with saturated vapor of specific volume $v_g$:
> $$m = \frac{V}{v_g} = \frac{1.50 \times 10^{-5}\text{ m}^3}{0.0582\text{ m}^3/\text{kg}} = 2.577 \times 10^{-4}\text{ kg} = 0.2577\text{ g} \text{ (} 257.7\text{ mg)}$$
>
> **Check.** Less than a third of a gram controls the entire valve, which explains why even minor charge migration to a cold valve body or a microscopic capillary leak disables a gas-charged TXV immediately.

#### Electronic expansion valve (EEV)

An **electronic expansion valve (EEV)** replaces the mechanical bulb and spring with a **suction temperature thermistor**, a **suction pressure transducer**, a microprocessor controller, and a **stepper motor** (or pulse-width-modulated solenoid) driving the valve needle. Because the controller computes $\Delta T_{\text{sh}} = T_{\text{suct}} - T_{\text{sat}}(p_{\text{suct}})$ directly, an EEV holds tight superheat ($2^\circ\text{C}$ to $4^\circ\text{C}$) at very low head pressures without hunting, works cleanly on variable-speed inverter compressors, and can close completely on shutdown in place of a separate liquid-line solenoid.

### 1.5 Low-side and high-side float valves

Flooded evaporators (shell-and-tube chillers, ammonia brine tanks, large centrifugal chillers) do not superheat vapor inside the coil; they boil liquid around submerged tubes and separate vapor in a surge drum. They use **float valves** rather than TXVs.

- **Low-side float valve:** Placed in a float chamber on the **low-pressure (evaporator) side**. As liquid boils away, the float drops and **opens** the needle valve to admit more liquid; as level rises, the float rises and closes it. It maintains a **constant liquid level in the evaporator**, tolerates non-critical system charges (excess liquid sits in the high-side receiver), and supports **multiple evaporators in parallel** on one compressor.
- **High-side float valve:** Placed in a float chamber on the **high-pressure (condenser) side**. As condensed liquid drains from the condenser into the float chamber, the float **rises and opens** the valve to push liquid straight into the evaporator at the exact rate it condenses. Because the condenser stays drained of liquid, no separate liquid receiver is used, the system requires a **critical refrigerant charge** (overcharging floods the evaporator and slugs the compressor; undercharging starves the coil), and it can serve only **one evaporator**.

### 1.6 Capillary tube and short-tube restrictor

Domestic refrigerators, window air conditioners, and small packaged units up to roughly $10\text{ kW}$ ($3\text{ TR}$) use a **capillary tube**: a fixed-bore copper tube typically **$0.5\text{ to }2.25\text{ mm}$ inside diameter** and **$0.5\text{ to }5\text{ m}$ long**. It has no moving parts, costs almost nothing, and allows high-side and low-side pressures to **equalize during the off-cycle**, letting the compressor restart under zero differential pressure with a low-starting-torque motor. Because a capillary tube cannot close at light load, the system must carry a **critical charge** and no receiver.

#### Fanno-line physics and length sizing

Flow through an adiabatic constant-area capillary tube follows a **Fanno line**: as friction drops the pressure along the tube, saturated liquid flashes into two-phase vapor, specific volume $v$ expands by an order of magnitude, and velocity $u = Gv$ accelerates sharply toward the sonic (choked) limit near the exit. For any short finite length $\Delta L$ between states $i$ and $i+1$, the steady-flow momentum balance equates total pressure drop $\Delta p$ to the sum of **momentum acceleration drop** $\Delta p_A$ and **friction drop** $\Delta p_F$:

$$\Delta p = \Delta p_A + \Delta p_F = G(u_{i+1} - u_i) + \frac{G}{2D} f_m u_m \Delta L$$

where $G = \dot{m}/A$ is the constant mass flux ($\text{kg}/(\text{s}\cdot\text{m}^2)$), $A = \pi D^2/4$ is the bore cross-sectional area, $u_m = (u_i + u_{i+1})/2$ is the mean section velocity, and $f_m$ is the mean Darcy friction factor evaluated from the two-phase Reynolds number $\text{Re} = DG/\mu$. Defining $Y = G/(2D)$ and $Z = DG$, the section length is:

$$\Delta L = \frac{\Delta p - G(u_{i+1} - u_i)}{Y f_m u_m}$$

A **short-tube restrictor** (common in residential split ACs and automotive systems) applies the same fixed-orifice concept in a $10\text{ to }25\text{ mm}$ brass orifice with chamfered inlet; its pressure drop is dominated by entrance contraction and choked two-phase discharge rather than wall friction.

![[refrig-exp-02-capillary-fanno-profile.webp|560]]
*Figure 2. Two-phase Fanno-line behavior along a 2.66 m, 2.3 mm bore R-22 capillary tube (Worked Example 4). Left: Fluid velocity jumps from 5.3 m/s to 64.7 m/s as flash vapor quality climbs to 26.2%. Right: Friction dominates the liquid-rich upstream sections, while momentum acceleration absorbs 76% of the pressure drop in the flashing exit section.*

> [!example] Worked Example 4: Capillary Tube Length by Finite-Difference Momentum Balance (Arora Ex. 8.2)
> **Problem.** Size the length of a $D = 2.3\text{ mm}$ bore capillary tube for a $1\text{ TR}$ R-22 air conditioner circulating $\dot{m} = 0.02417\text{ kg/s}$ from saturated liquid at $48^\circ\text{C}$ ($p_k = 18.543\text{ bar}$) to an evaporating temperature of $5^\circ\text{C}$ ($p_5 = 5.836\text{ bar}$), using the five-step thermodynamic velocities and friction factors in the table below.
>
> **Solution.**
>
> Compute bore area $A$, mass flux $G$, and geometry constants $Y$ and $Z$:
> $$A = \frac{\pi D^2}{4} = \frac{\pi (0.0023\text{ m})^2}{4} = 4.1548 \times 10^{-6}\text{ m}^2$$
> $$G = \frac{\dot{m}}{A} = \frac{0.02417\text{ kg/s}}{4.1548 \times 10^{-6}\text{ m}^2} = 5817.4\text{ kg}/(\text{s}\cdot\text{m}^2)$$
> $$Y = \frac{G}{2D} = \frac{5817.4\text{ kg}/(\text{s}\cdot\text{m}^2)}{2(0.0023\text{ m})} = 1.2647 \times 10^6\text{ kg}/(\text{s}\cdot\text{m}^3)$$
>
> For section `k-1` ($48^\circ\text{C} \to 40^\circ\text{C}$, $p_k = 18.543\text{ bar}$, $p_1 = 15.331\text{ bar}$, $u_k = 5.317\text{ m/s}$, $u_1 = 10.474\text{ m/s}$, $f_m = 0.0200$):
> $$\Delta p = 18.543\text{ bar} - 15.331\text{ bar} = 3.212\text{ bar} = 3.212 \times 10^5\text{ Pa}$$
> $$\Delta p_A = G(u_1 - u_k) = 5817.4\text{ kg}/(\text{s}\cdot\text{m}^2) \times (10.474 - 5.317)\text{ m/s} = 3.000 \times 10^4\text{ Pa} = 0.300\text{ bar}$$
> $$\Delta p_F = \Delta p - \Delta p_A = 3.212\text{ bar} - 0.300\text{ bar} = 2.912\text{ bar} = 2.912 \times 10^5\text{ Pa}$$
> $$u_m = \frac{5.317 + 10.474}{2} = 7.896\text{ m/s}$$
> $$\Delta L_{k\text{-}1} = \frac{2.912 \times 10^5\text{ Pa}}{(1.2647 \times 10^6\text{ kg}/(\text{s}\cdot\text{m}^3))(0.0200)(7.896\text{ m/s})} = 1.458\text{ m}$$
>
> Repeating the same steps across all five intervals yields:
>
> | Section | $T$ range ($^\circ\text{C}$) | $\Delta p$ (bar) | $u_{\text{in}} \to u_{\text{out}}$ (m/s) | $\Delta p_A$ (bar) | $\Delta p_F$ (bar) | $f_m$ | $\Delta L$ (m) |
> | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
> | `k-1` | $48 \to 40$ | $3.212$ | $5.317 \to 10.474$ | $0.300$ | $2.912$ | $0.0200$ | $1.458$ |
> | `1-2` | $40 \to 30$ | $3.416$ | $10.474 \to 19.525$ | $0.527$ | $2.889$ | $0.0200$ | $0.762$ |
> | `2-3` | $30 \to 20$ | $2.818$ | $19.525 \to 32.773$ | $0.771$ | $2.047$ | $0.01985$ | $0.312$ |
> | `3-4` | $20 \to 10$ | $2.292$ | $32.773 \to 51.990$ | $1.118$ | $1.174$ | $0.01970$ | $0.111$ |
> | `4-5` | $10 \to 5$ | $0.969$ | $51.990 \to 64.655$ | $0.737$ | $0.232$ | $0.01975$ | $0.016$ |
> | **Total** | $48 \to 5$ | **$12.707$** | $5.317 \to 64.655$ | **$3.453$** | **$9.254$** | | **$2.659\text{ m}$** |
>
> The required capillary tube length is **$2.66\text{ m}$**.[^arora-capillary]
>
> **Check.** Notice how the first $8^\circ\text{C}$ drop takes $1.46\text{ m}$ ($55\%$ of the tube), while the final $5^\circ\text{C}$ drop takes only $1.6\text{ cm}$ ($0.6\%$ of the tube) because velocity has surged past $64\text{ m/s}$ and momentum acceleration consumes $76\%$ of the available pressure drop.

### 1.7 Expansion device selection summary

| Device | Variable Held Constant | Evaporator Type | Charge Critical? | Off-Cycle Equalizes? | Typical Application |
| :--- | :--- | :--- | :---: | :---: | :--- |
| Hand valve | Fixed orifice area | DX or flooded | No | No | Bypass lines, constant-load industrial tanks |
| AEV | Evaporator pressure $p_0$ | Small DX | Yes | No | Constant-load domestic units, water coolers |
| TXV | Outlet superheat $\Delta T_{\text{sh}}$ | DX (variable load) | No | No | Commercial AC, cold rooms, display cases |
| EEV | Digital superheat $\Delta T_{\text{sh}}$ | DX (variable speed) | No | Programmable | Inverter VRF, precision chillers |
| Low-side float | Evaporator liquid level | Flooded | No | No | Multi-evaporator flooded chillers, NH$_3$ plants |
| High-side float | Condenser drain level | Flooded (single) | Yes | No | Single-evaporator centrifugal/industrial chillers |
| Capillary tube | Fixed $L/D$ friction path | Small DX | Yes | Yes | Domestic fridges, window/small split ACs ($\le 3\text{ TR}$) |

---

## 2. Refrigerant controls and motor protection

Expansion devices meter refrigerant, but **controls and switches** decide when the compressor starts, stops, modulates capacity, or trips off on a fault.

### 2.1 Control differential and short-cycling

Every on-off thermostat or pressure switch operates between two setpoints: **cut-in** (contacts close to start the machine) and **cut-out** (contacts open to stop it). The gap between them is the **control differential**:

$$\text{Differential} = |\text{Cut-in} - \text{Cut-out}|$$

For a cooling thermostat or low-pressure (LP) operating switch, cut-in is higher than cut-out ($p_{\text{cut-in}} > p_{\text{cut-out}}$). Setting the differential **too narrow causes short-cycling**: the compressor starts and stops every minute, overheating motor windings from repeated locked-rotor inrush currents while also burning contactor tips and starving bearings of oil. Widening the differential cures short-cycling at the expense of a wider room-temperature swing.

### 2.2 Operating controls and safety cutouts

- **Room and remote-bulb thermostats:** Sense cooled-space air temperature or evaporator surface temperature using a bimetallic strip or vapor-filled sensing bulb acting on a bellows and snap-action microswitch. **Snap-action contacts** prevent slow contact arcing.
- **High-pressure (HP) cutout:** Connected to the compressor discharge side. It is a **safety switch** that opens the motor control circuit when head pressure rises dangerously (condenser fan failure, closed water valve, fouled tubes, overcharge, or air in the condenser). On large commercial and ammonia plants, HP cutouts use **manual reset** so an operator must diagnose the fault before restarting.
- **Low-pressure (LP) cutout:** Connected to the compressor suction side. It serves either as a **safety cutout** (stopping the compressor if refrigerant leaks out, an evaporator freezes, or a liquid line clogs, preventing vacuum air ingress and motor overheating) or as the **primary operating switch** in a pump-down cycle. A **dual pressurestat** combines HP and LP switches in one housing.
- **Oil-pressure safety switch (differential oil cutout):** Installed on forced-lubrication reciprocating and screw compressors. Because crankcase pressure equals suction pressure $p_{\text{suct}}$, the oil pump must deliver a **net oil pressure** $\Delta p_{\text{oil}} = p_{\text{oil}} - p_{\text{suct}}$ above the manufacturer minimum (typically $1.0\text{ to }2.0\text{ bar}$). A built-in **time-delay heater (30 to 120 seconds)** ignores zero oil pressure during startup, then trips the compressor to manual lockout if net oil pressure fails to build or drops during operation.

### 2.3 Solenoid valves and the automatic pump-down cycle

A **liquid-line solenoid valve** is an electrically actuated, two-position (open/closed) shutoff valve installed directly upstream of the TXV. On small capacities it is direct-acting; on commercial lines it is **pilot-operated** (the solenoid opens a small pilot port, using line pressure difference to lift the main piston). Always mount a solenoid valve **upright (coil on top)** and strictly in the arrow direction so gravity seats the plunger cleanly.

Pairing a room thermostat, a liquid-line solenoid valve, and an LP cutout creates the **automatic pump-down cycle** (Figure 3, Panel A):

1. When the refrigerated space reaches setpoint, the **thermostat opens** and de-energizes the **liquid-line solenoid valve** and stops liquid feed to the evaporator. The compressor keeps running.
2. The compressor pumps the remaining refrigerant vapor out of the evaporator and stores it as liquid in the condenser and receiver.
3. Suction pressure falls to the **LP cut-out setting** (set slightly above atmospheric pressure, around $0.05\text{ to }0.2\text{ bar g}$), and the LP switch stops the compressor.
4. When the space warms up, the thermostat re-opens the solenoid valve; liquid flashes into the evaporator, suction pressure rises to LP cut-in, and the compressor restarts.

**Why pump down?** It keeps liquid refrigerant out of the evaporator and suction line during the off-cycle, preventing off-cycle refrigerant migration into the cold crankcase, oil dilution, and **liquid slugging on startup**. In a **non-recycling (single) pump-down** circuit, a latching relay keeps the compressor off even if a leaking solenoid lets suction pressure creep back up.

![[refrig-exp-03-pumpdown-and-controls.webp|560]]
*Figure 3. Left: Wiring and flow logic of an automatic pump-down cycle linking a room thermostat, liquid-line solenoid valve, and LP cutout. Right: Cut-in, cut-out, and control differential relationships for LP operating controls versus HP safety cutouts.*

### 2.4 Modulating pressure regulators

Unlike on-off switches, pressure regulators throttle vapor or cooling water continuously:

- **Evaporator Pressure Regulator (EPR / Back-Pressure Regulator):** Mounted in the **suction line at the evaporator outlet**. It senses **upstream (evaporator) pressure** and closes down whenever evaporator pressure tries to fall below its setpoint. EPRs prevent freezing in water chillers and allow **multiple evaporators at different temperatures** (for example, a $2^\circ\text{C}$ produce room and a $-18^\circ\text{C}$ freezer) to run on one shared compressor.
- **Suction Pressure Regulator (SPR / Crankcase Pressure Regulator, CPR):** Mounted in the **suction line near the compressor inlet**. It senses **downstream (compressor suction) pressure** and throttles shut whenever suction pressure exceeds its setpoint, protecting the compressor motor from overload during warm pull-down or hot-gas defrost.
- **Hot-Gas Bypass Regulator:** Bleeds high-pressure discharge vapor directly into the evaporator inlet (or suction line via a desuperheating TXV) when suction pressure drops at low load so the compressor stays above minimum capacity without short-cycling.
- **Head-Pressure and Condenser Water-Regulating Valves:** A **pressure-actuated water-regulating valve** sits in the cooling-water line of a water-cooled condenser and modulates water flow directly from condensing pressure $p_k$ (opening wider as $p_k$ rises and throttling back to save water when $p_k$ drops). On air-cooled condensers in cold ambient air, a **flooded-condenser head-pressure control valve** backs liquid into the condenser to hold enough pressure difference across the TXV.

> [!tip] Quick fact
> Keep EPR and SPR straight by which side they sense: an **EPR** senses **upstream** pressure to keep the evaporator from dropping too low (preventing freeze-up); an **SPR/CPR** senses **downstream** pressure to keep compressor suction from rising too high (preventing motor overload).

### 2.5 Single-phase hermetic motors and thermal overload

Small hermetic compressors ($< 2\text{ kW}$) run on single-phase AC power and rely on auxiliary starting windings to produce a rotating magnetic field. Starting torque is proportional to the sine of the electrical phase angle $\phi$ between main and auxiliary winding currents:

$$T \propto I_m I_a \sin\phi$$

- **Split-phase (RSIR) motors** use a high-resistance auxiliary winding ($\phi \approx 30^\circ\text{ to }35^\circ$), giving **low starting torque** suitable only for capillary-tube systems that equalize off-cycle.
- **Capacitor-start (CSIR) motors** insert an electrolytic starting capacitor in series with the auxiliary winding to push $\phi$ near $90^\circ$, nearly doubling starting torque for TXV systems that restart against pressure difference.
- **Permanent-split-capacitor (PSC)** and **capacitor-start, capacitor-run (CSR)** motors keep a running capacitor in circuit to raise power factor and running efficiency.

A **starting relay** (current-type magnetic relay, potential voltage relay, or solid-state **PTC thermistor**) disconnects the start winding once the rotor reaches roughly $75\%$ of synchronous speed. A **thermal overload protector** (Klixon bimetallic disc carrying a heater element in series with the motor current, clamped directly to the compressor shell) breaks the circuit on either **excessive current** (locked rotor) or **excessive dome temperature** (loss of suction-gas cooling).

> [!example] Worked Example 5: Starting-Torque Upgrade from Split-Phase to Capacitor-Start (Arora Ex. 23.1)
> **Problem.** A hermetic reciprocating compressor with swept volume $V_p = 5.48\text{ cm}^3$ originally ran R-12 ($p_k = 13.61\text{ bar}$, $p_0 = 1.24\text{ bar}$) on a split-phase motor with phase shift $\phi_0 = 33.3^\circ$. Converting to a capacitor-start motor shifts the phase angle to $\phi = 90^\circ$ at the same winding currents. Using the approximate starting-torque demand $T_{\text{req}} = \frac{1}{2} V_p (p_k - p_0)$, determine whether the upgraded motor can start the compressor under R-134a ($p_k = 14.92\text{ bar}$, $p_0 = 1.0685\text{ bar}$) and R-152a ($p_k = 13.32\text{ bar}$, $p_0 = 0.9765\text{ bar}$).
>
> **Solution.**
>
> Torque multiplication factor from phase shift:
> $$\frac{T_{\text{new}}}{T_0} = \frac{\sin 90^\circ}{\sin 33.3^\circ} = \frac{1.000}{0.5490} = 1.821$$
>
> Original starting torque developed for R-12 ($V_p = 5.48 \times 10^{-6}\text{ m}^3$):
> $$T_{\text{R-12}} = \frac{1}{2} (5.48 \times 10^{-6}\text{ m}^3)(13.61 - 1.24) \times 10^5\text{ Pa} = 3.389\text{ N}\cdot\text{m}$$
>
> Upgraded capacitor-start motor torque:
> $$T_{\text{new}} = 1.821 \times 3.389\text{ N}\cdot\text{m} = 6.173\text{ N}\cdot\text{m}$$
>
> Starting torque required by the replacement refrigerants:
> $$T_{\text{R-134a}} = \frac{1}{2} (5.48 \times 10^{-6}\text{ m}^3)(14.92 - 1.0685) \times 10^5\text{ Pa} = 3.795\text{ N}\cdot\text{m}$$
> $$T_{\text{R-152a}} = \frac{1}{2} (5.48 \times 10^{-6}\text{ m}^3)(13.32 - 0.9765) \times 10^5\text{ Pa} = 3.382\text{ N}\cdot\text{m}$$
>
> **Check.** Because $T_{\text{new}} = 6.173\text{ N}\cdot\text{m}$ exceeds both $3.795\text{ N}\cdot\text{m}$ (R-134a) and $3.382\text{ N}\cdot\text{m}$ (R-152a) with ample margin, the capacitor-start upgrade easily starts the compressor on either drop-in refrigerant.

---

## 3. System valves, piping design and lubricants

Every commercial refrigeration circuit adds dedicated vessels, protective valves, and carefully pitched piping around the four core components. Figure 4 maps the exact flow order of each component across the high-pressure and low-pressure sides.

![[refrig-exp-04-accessories-and-piping.webp|600]]
*Figure 4. Complete commercial vapor-compression circuit showing the sequence of high-side and low-side valves, auxiliary vessels, TXV sensing bulb, external equalizer tap, and oil-return piping geometry.*

### 3.1 Auxiliary vessels and line accessories

- **Liquid receiver:** A steel storage tank immediately downstream of the condenser on TXV and low-side float systems. It absorbs charge swings between full and partial load and stores the entire plant charge during pump-down service. Under ASHRAE Standard 15 / PSME safety rules, a receiver must **never be filled above $90\%$ liquid volume at $90^\circ\text{F}$ ($32.2^\circ\text{C}$)** so liquid thermal expansion cannot rupture the vessel hydraulically.
- **Oil separator (oil trap):** Placed in the **discharge line between the compressor and condenser**, where refrigerant is superheated vapor and oil travels as fine mist droplets. Baffles, impingement screens, and a sudden drop in velocity coalesce the oil to the bottom, where an internal float valve returns it to the compressor crankcase. Oil separators are **mandatory on ammonia plants** (where oil is immiscible and coats evaporator tubes) and on low-temperature halocarbon systems.
- **Filter-drier (dehydrator):** Placed in the **liquid line upstream of the sight glass and expansion valve**. It combines a fine strainer screen with solid desiccant beads (**molecular sieve, activated alumina, or silica gel**) to trap moisture and acid. Moisture freezes inside the cold TXV orifice (blocking flow) and hydrolyzes halocarbon refrigerants into corrosive hydrochloric/hydrofluoric acids. After a **hermetic motor burnout**, technicians install an oversized **suction-line burnout filter-drier** ahead of the replacement compressor to capture acid and carbon sludge.
- **Sight glass (bull's eye) with moisture indicator:** Mounted in the **liquid line just downstream of the filter-drier and ahead of the TXV**. A **clear, solid liquid stream** confirms full liquid feed; **vapor bubbles** indicate undercharge, a clogged filter-drier, or excessive liquid-line pressure drop. A central chemical dot shifts color (typically green = dry, yellow = wet) to flag moisture.
- **Suction accumulator (surge drum):** Installed in the **suction line ahead of the compressor** on heat pumps, low-temperature freezers, and flooded systems. It catches any slug of liquid refrigerant escaping the evaporator so only dry vapor enters the suction manifold, while a tiny metered oil-bleed orifice at the bottom of its U-tube returns trapped oil slowly to the crankcase.
- **Liquid-suction heat exchanger (precooler):** Transfers heat from warm liquid leaving the receiver to cool suction vapor leaving the evaporator, subcooling the liquid (cutting flash gas) and boiling off stray liquid droplets before they reach the compressor.

### 3.2 System valves and pressure relief protection

- **Compressor service valves (suction and discharge):** Three-port, back-seating manual valves mounted directly on the compressor ports. They have three positions: **back-seated** (stem turned all the way out, isolating the gauge port for normal operation), **front-seated** (stem turned all the way in, isolating the compressor from the system for overhaul), and **mid-seated** (cracked off the back seat to connect manifold gauges or charge refrigerant).
- **King valve (liquid-line receiver outlet valve):** The master shutoff valve mounted right at the liquid receiver outlet. Closing the king valve is the first step in a manual pump-down.
- **Check valve:** Allows refrigerant flow in one direction only. Installed in discharge lines of parallel compressors (preventing high-pressure backflow into an idle cylinder) and on cold-side lines of multi-evaporator racks.
- **Pressure-relief valve and fusible plug:** Required on every pressure vessel (receiver, condenser, oil separator) exceeding code volume limits. A **spring-loaded relief valve** opens automatically at design overpressure and reseats when pressure drops; a **fusible plug** melts its low-melting-point alloy core (around $70^\circ\text{C}$ to $100^\circ\text{C}$) during an external fire and dumps the charge permanently. Never install a shutoff valve between a vessel and its relief device unless it is a three-way dual-relief changeover valve.

Under **ASHRAE Standard 15 / PSME Code**, the minimum required discharge capacity $C$ (in $\text{kg/s}$ of air) of a pressure-relief device protecting a cylindrical vessel of outside diameter $D$ (m) and length $L$ (m) is:

$$C = f D L$$

where $f$ is a refrigerant-dependent factor ($\text{kg}/(\text{s}\cdot\text{m}^2)$): $f = 0.041$ for ammonia (R-717), $f = 0.131$ for R-22 / R-134a / R-404A, and $f = 0.204$ for R-410A / CO$_2$.[^ashrae-relief]

### 3.3 Piping materials and oil-return velocities

- **Materials:** Halocarbon systems (R-134a, R-22, R-410A, R-404A) use **dehydrated Type L or Type K refrigeration-grade copper tubing** with silver-alloy brazing (flowing dry nitrogen through the pipe while brazing prevents black copper-oxide scale inside the bore). **Ammonia attacks copper and brass** in the presence of even trace moisture, so NH$_3$ plants strictly use **schedule-40 or schedule-80 steel or wrought-iron pipe** with welded or flanged joints. Avoid natural rubber gaskets on halocarbons (they swell and disintegrate); use neoprene, PTFE, or chloroprene gaskets.
- **Liquid-line sizing and vertical lift:** Keep liquid velocity moderate ($0.5\text{ to }1.5\text{ m/s}$) to avoid water hammer when solenoid valves slam shut. Whenever liquid must rise vertically from a basement receiver to a rooftop TXV, **static head drop plus friction drop** reduces liquid pressure; if pressure falls to saturation, flash gas forms inside the liquid line and starves the TXV. Sufficient condenser subcooling must cover the entire static plus friction pressure drop.
- **Suction-line sizing and oil return:** Halocarbon oils circulate with the refrigerant and must be swept back to the compressor by vapor drag. Pitch horizontal suction lines **downward toward the compressor** (at least $1:200$) and maintain minimum vapor velocities of **$3.8\text{ m/s}$ ($750\text{ fpm}$) in horizontal runs** and **$7.6\text{ m/s}$ ($1500\text{ fpm}$) in vertical suction risers**. On variable-capacity systems whose low-load flow drops below minimum riser velocity, install a **double-suction riser** (a small-bore oil riser carrying low-load flow in parallel with a larger main riser equipped with an oil trap at the bottom that seals off at low load and clears at full load).
- **Discharge-line design:** Include a **vibration eliminator** (flexible bronze hose on copper lines) near the compressor, a **discharge muffler** if gas pulsations are audible, and an **inverted U-loop (hot-gas loop)** at the top of vertical discharge risers to stop condensed oil and liquid from draining back onto the discharge valves during shutdown.

### 3.4 Refrigeration lubricants

Refrigeration oil must have a **low pour point and low floc point** (wax-separation temperature well below the lowest evaporator temperature), high **dielectric strength** (necessary in hermetic compressors where oil touches motor windings), and chemical stability at high discharge temperatures.

- **Mineral oils (naphthenic):** Standard for CFCs, HCFCs (R-22), and ammonia (R-717). Immiscible with HFCs.
- **Polyolester (POE) and Polyalkylene Glycol (PAG) synthetic oils:** Required for HFC refrigerants (R-134a, R-404A, R-410A) because mineral oil will not mix with HFCs and gets stranded in the evaporator. Both POE and PAG are **highly hygroscopic** (they absorb ambient moisture rapidly), so oil containers and open compressors must never sit exposed to air.
- **Crankcase heater and foaming:** During a cold off-cycle, refrigerant migrates into the crankcase oil. On startup, the sudden suction-pressure drop flashes dissolved refrigerant out of the oil, causing **violent oil foaming** that pumps oil out into the discharge line and starves bearings. An electric **crankcase heater** stays energized whenever the compressor is off, keeping the sump $5^\circ\text{C}\text{ to }10^\circ\text{C}$ warmer than ambient to boil refrigerant out of the oil before startup.

> [!example] Worked Example 6: ASHRAE 15 Relief Capacity and Liquid-Line Static-Lift Subcooling
> **Problem.** (a) An ammonia liquid receiver has an outside diameter of $29.53\text{ in}$ and an overall length of $39.37\text{ in}$. Using the ASHRAE 15 / PSME factor $f = 0.041\text{ kg}/(\text{s}\cdot\text{m}^2)$ for NH$_3$, find the minimum required relief-valve discharge capacity in $\text{kg/s}$ and $\text{kg/h}$ of air. (b) An R-22 liquid line rises $10\text{ m}$ vertically from a $38^\circ\text{C}$ condenser to a rooftop TXV through $40\text{ m}$ of equivalent pipe length with a friction drop of $0.05\text{ bar per }100\text{ m}$. Using the R-22 static-head gradient of $0.1275\text{ bar per }1.11\text{ m}$ lift and local saturation slope $0.9^\circ\text{C per }0.20\text{ bar}$ (Arora Sec. 4.24.5), calculate the minimum condenser subcooling needed to prevent liquid-line flashing.
>
> **Solution.**
>
> Part (a): Convert receiver dimensions to meters ($1\text{ in} = 0.0254\text{ m}$):
> $$D = 29.53\text{ in} \times 0.0254\text{ m/in} = 0.7501\text{ m}$$
> $$L = 39.37\text{ in} \times 0.0254\text{ m/in} = 1.0000\text{ m}$$
> Relief-valve discharge capacity:
> $$C = f D L = 0.041\text{ kg}/(\text{s}\cdot\text{m}^2) \times 0.7501\text{ m} \times 1.0000\text{ m} = 0.03075\text{ kg/s}$$
> $$C = 0.03075\text{ kg/s} \times 3600\text{ s/h} = 110.71\text{ kg/h of air}$$
>
> Part (b): Static head pressure drop across the $10\text{ m}$ vertical rise:
> $$\Delta p_{\text{static}} = \frac{10\text{ m}}{1.11\text{ m}} \times 0.1275\text{ bar} = 1.149\text{ bar}$$
> Friction pressure drop across $40\text{ m}$ equivalent length:
> $$\Delta p_{\text{fric}} = \frac{40\text{ m}}{100\text{ m}} \times 0.05\text{ bar} = 0.020\text{ bar}$$
> Total liquid-line pressure drop:
> $$\Delta p_{\text{tot}} = 1.149\text{ bar} + 0.020\text{ bar} = 1.169\text{ bar}$$
> Minimum subcooling required to keep the liquid below saturation at the TXV inlet:
> $$\Delta T_{\text{sub,min}} = 1.169\text{ bar} \times \frac{0.9^\circ\text{C}}{0.20\text{ bar}} = 5.26^\circ\text{C}$$
>
> **Check.** Static head ($1.149\text{ bar}$) accounts for $98\%$ of the total drop in a $10\text{ m}$ riser, and the $5.3^\circ\text{C}$ subcooling requirement matches typical commercial condenser design practice ($5^\circ\text{C}\text{ to }8^\circ\text{C}$).

---

## 4. Installation and system servicing

Most premature refrigeration failures trace back to **air, moisture, or dirt left in the circuit during commissioning**. Figure 5 shows why deep vacuum dehydration works and outlines the five-step commissioning sequence.

![[refrig-exp-05-vacuum-boiling-and-service-flow.webp|560]]
*Figure 5. Left: Boiling and sublimation curve of water under vacuum, explaining why pulling 1 mm Hg (Arora target) or 500 microns (modern HVAC standard) boils off trapped liquid moisture at ambient temperature. Right: Five-step commissioning sequence from dry-nitrogen pressure testing to final operating checks.*

### 4.1 Pressure testing and leak detection

Before pulling vacuum or adding refrigerant, prove the piping is mechanically tight:

1. **Pressurize with dry nitrogen (N$_2$)** through a pressure regulator to the specified test pressure (Arora cites $12\text{ to }14\text{ atm}$ on halocarbon high sides, or the design test pressure for the specific refrigerant). **Never use oxygen (O$_2$) or compressed air**: oxygen reacts explosively with compressor lubricating oil under pressure, and shop air injects moisture.
2. **Soap-bubble test** every brazed, flared and flanged joint, then hold a **24-hour standing pressure test** while compensating for ambient temperature swings via $p_2/T_2 = p_1/T_1$.
3. **Trace-refrigerant leak detectors:** Once charged (or with a small trace of refrigerant plus nitrogen), locate microscopic leaks using an **electronic halogen leak detector** (all halocarbons) or **ultrasonic detector**. Historical methods still asked on board exams include the **halide torch** (copper reaction plate burns **green to bright blue-purple** in the presence of chlorinated CFC/HCFC vapors, though ineffective on non-chlorinated HFCs like R-134a) and **sulfur candles / litmus paper** for ammonia (ammonia reacts with burning sulfur dioxide fumes to form dense white ammonium sulfite smoke, and turns moist red litmus paper blue).

> [!tip] Quick fact
> **Never pressure-test a refrigeration system with oxygen** (explosive reaction with oil). Always use **dry nitrogen** with a regulator. For leak detection, a halide torch turns **green/blue** on chlorinated refrigerants, while a **sulfur taper** produces **white smoke** on ammonia leaks.

### 4.2 Deep evacuation (degassing and dehydration)

After venting the nitrogen test charge, connect a **two-stage rotary vacuum pump** to both high and low service ports with all internal solenoid and hand valves wide open. Evacuation removes both non-condensable gases (**degassing**) and trapped liquid water (**dehydration**).

As Figure 5 (Panel A) illustrates, water boils at $100^\circ\text{C}$ at $760\text{ mm Hg}$, at $25^\circ\text{C}$ at $23.8\text{ mm Hg}$, and reaches its triple point ($0^\circ\text{C}$) at $4.58\text{ mm Hg}$. Pulling down to **$1\text{ to }2\text{ mm Hg}$ absolute** (Arora Sec. 10.6 target) drops the sublimation point to $-17^\circ\text{C}$; modern HVAC practice specifies **$\le 500\text{ microns}$ ($0.5\text{ mm Hg}$)** using an electronic micron gauge, followed by a decay test (pressure must hold steady after isolating the pump).

**Critical rule on pump shutdown:** Always **close the vacuum isolation valve FIRST, then switch off the vacuum pump**. Turning off the pump while open to the vacuum sucks vacuum-pump oil straight into the refrigeration circuit. Do not rely on the system compressor as a deep vacuum pump on hermetic units: running a hermetic motor under deep vacuum causes high-voltage arcing across the glass-sealed terminal pins and burns out the windings due to zero suction-gas cooling.

### 4.3 Charging, pump-down and purging

- **Vapor charging (low side):** Standard for small systems and topping up a running plant. Connect the upright refrigerant cylinder to the **suction service port** through a manifold gauge set so only **vapor** enters the compressor suction (never feed liquid into a running compressor's suction port or you will break the valves). Store and transport refrigerant cylinders **upright** so the safety relief valve stays in the vapor space.
- **Liquid charging (high side):** Used for initial charging of large evacuated commercial plants and for **zeotropic blends** (such as R-407C, R-404A, or R-410A, which fractionate if drawn as vapor). Invert the cylinder (or use its liquid dip-tube port) and charge liquid into the **liquid-line king valve or receiver** while the compressor is **off** and the system is under vacuum.
- **Manual pump-down for servicing:** Close the **king valve**, run the compressor until the low-side gauge drops to **$1\text{ to }2\text{ psig}$ (just above atmospheric pressure, never into a vacuum)**, then stop the compressor and close the discharge service valve. Stopping slightly above $0\text{ psig}$ guarantees that when you crack open a fitting, any minor seep pushes refrigerant out rather than pulling moist air in.
- **Purging and recovery:** Non-condensable air collects in the coolest high-pressure vapor pocket (**top of the condenser or receiver**) and raises both head pressure and discharge temperature. A **purge valve** sits at the highest point of the condenser. Modern environmental regulations (Clean Air Act / Montreal Protocol) strictly forbid venting CFC, HCFC, or HFC refrigerants to the atmosphere; technicians must use a **certified refrigerant recovery machine** and recovery cylinder. On legacy ammonia plants, operators purge NH$_3$ vapor slowly through a hose submerged in a **bucket of water** (water absorbs ammonia readily while insoluble air bubbles escape to the surface).

---

## 5. Systematic field troubleshooting

Guessing parts wastes refrigerant and burns out replacement compressors. Effective field diagnosis reads **four measurements together**: suction pressure $p_0$, head pressure $p_k$, suction-line superheat $\Delta T_{\text{sh}}$ (plus liquid-line subcooling $\Delta T_{\text{sub}}$), and the sight glass. Figure 6 organizes the four gauge quadrants around the normal design point.

![[refrig-exp-06-troubleshooting-matrix.webp|600]]
*Figure 6. Four-quadrant diagnostic matrix mapping abnormal suction and head pressures against superheat, subcooling, and sight-glass observations to isolate root faults.*

### 5.1 Fault-diagnosis matrix

| Observed Symptom | Primary Root Causes | Confirming Measurements | Corrective Action |
| :--- | :--- | :--- | :--- |
| **Low suction + Low head** | Refrigerant **undercharge**; TXV closed too far or moisture freeze-up; dirty air filter / iced evaporator coil | **High superheat**, bubbles in sight glass, cool condenser, compressor runs nonstop | Leak-test, repair leak, replace drier, evacuate and weigh in charge; clean filter / defrost coil |
| **High suction + High head** | Refrigerant **overcharge**; fouled condenser or cooling-water failure; **non-condensable air** in condenser; excessive cooling load | Overcharge gives **high subcooling** and full sight glass; air gives high head with normal subcooling and hot discharge | Recover excess charge; clean/descale condenser tubes; purge air from condenser top |
| **Low suction + High head** | **Liquid-line restriction** (clogged filter-drier, kinked line, partially closed king valve) combined with high-side backing up | **High superheat**, noticeable temperature drop or frost spot directly across the clogged drier/strainer | Pump down, replace filter-drier/strainer, clear restriction |
| **High suction + Low head** | **Worn or broken compressor valves** / blown head gasket; **TXV stuck wide open** or loose sensing bulb | Broken valves: compressor fails to pump down; stuck TXV: **very low superheat**, frosted suction line and crankcase (**liquid floodback / slugging**) | Replace valve plate / overhaul compressor; re-clamp and insulate TXV bulb or replace TXV |
| **Compressor short-cycling** | Narrow thermostat/LP differential; dirty condenser tripping auto-reset HP cutout; leaking solenoid valve during pump-down | Rapid on-off intervals ($< 3\text{ min}$); warm motor casing | Widen control differential; clean condenser; repair/replace leaking solenoid valve |

### 5.2 Field tests and condenser maintenance

- **Quick TXV field test:** With the system running, unclamp the sensing bulb and warm it in your hand: suction pressure should rise as the valve opens. Next, dip the bulb in ice water: suction pressure should fall as the valve throttles shut. If suction pressure ignores both tests, the power element has lost its charge (valve stuck closed) or debris/moisture has jammed the needle.
- **Condenser scale removal:** Mineral scale on water-cooled condenser tubes cuts overall heat-transfer coefficient $U$ and drives up head pressure. Brush tubes mechanically first; for hard carbonate scale, circulate an inhibited **5% hydrochloric acid (HCl)** solution until fizzing stops, then flush thoroughly and neutralize with sodium carbonate. Replace **sacrificial zinc anodes (zinc rods)** inside cast-iron water boxes regularly to prevent galvanic corrosion of the tube sheets.

---

## 6. Self-checks

> [!question]- 1. Why does an automatic expansion valve (AEV) respond poorly to variable cooling loads?
> An AEV holds evaporator pressure $p_0$ constant. What happens to liquid feed when cooling load suddenly drops, and what hazard does that create?

> [!success]- Answer 1
> When cooling load drops, boiling slows and the compressor pulls $p_0$ down. Because $F_0$ falls while the opening spring force $F_5$ stays fixed, the AEV **opens wider** and feeds *more* liquid into an evaporator that needs *less*, which risks liquid floodback and compressor slugging. At high load, $p_0$ rises and the AEV closes down to starve the coil.

> [!question]- 2. Where must the external equalizer line of a TXV be connected relative to the sensing bulb, and why?
> Suppose a technician taps the external equalizer upstream of the TXV sensing bulb on the suction line. What goes wrong?

> [!success]- Answer 2
> The external equalizer must be tapped **immediately downstream of the sensing bulb**. If tapped upstream, any tiny internal refrigerant bleed past the TXV pushrod packing gland flashes inside the equalizer line, chills the suction pipe right under the bulb, and tricks the TXV into throttling shut and starving the evaporator.

> [!question]- 3. Why can a high-side float valve serve only one evaporator and require a critical refrigerant charge?
> Compare the charge sensitivity of a high-side float system versus a low-side float system.

> [!success]- Answer 3
> A high-side float valve drains all liquid out of the condenser immediately into the evaporator because there is no liquid receiver to absorb excess charge. Overcharging pushes liquid straight into the suction line (slugging), while undercharging leaves the evaporator starved. Because it meters total condenser outflow rather than individual coil level, it cannot split flow across multiple evaporators.

> [!question]- 4. During deep evacuation, why must you close the vacuum isolation valve before turning off the vacuum pump?
> What physical pressure gradient drives the failure if you switch off the pump first?

> [!success]- Answer 4
> When the pump stops, atmospheric pressure acts on the pump's oil reservoir while the refrigeration system sits near $0.5\text{ to }1\text{ mm Hg}$ absolute. That $1\text{ atm}$ pressure difference immediately sucks vacuum-pump oil backward through the open manifold hose into the system and contaminates the refrigerant and oil charge.

> [!question]- 5. A commercial R-22 cold room shows low suction pressure, normal-to-high head pressure, high superheat, and frost forming right on the outlet side of the liquid-line filter-drier. What is the fault?
> Why does frost appear on a high-pressure liquid line?

> [!success]- Answer 5
> A **clogged liquid-line filter-drier** is acting as a premature expansion device. Liquid flashes across the restriction inside the drier, dropping its temperature below $0^\circ\text{C}$ (causing frost at the drier outlet) and sending flash vapor to the TXV, which starves the evaporator and produces low suction pressure with high superheat.

> [!question]- 6. Why must ammonia plants use steel piping and oil separators, whereas halocarbon plants use copper piping and minimum suction velocities?
> Contrast the chemical and oil-miscibility behavior of NH$_3$ versus R-134a.

> [!success]- Answer 6
> Ammonia corrodes copper and brass in the presence of moisture, so NH$_3$ plants require steel or iron piping. In addition, mineral oil is immiscible with liquid ammonia and heavier than NH$_3$, so oil settles in evaporators unless captured by a discharge oil separator. Halocarbons are compatible with copper, and their matched lubricants (mineral oil for R-22, POE for R-134a) circulate with the refrigerant and rely on minimum suction vapor velocities ($3.8\text{ m/s}$ horizontal, $7.6\text{ m/s}$ vertical riser) to sweep oil back to the crankcase.

> [!question]- 7. A technician pumps down an R-134a system to change a filter-drier. Should they stop the compressor at $-10\text{ in Hg}$ vacuum or at $+1\text{ psig}$?
> Explain what happens when the flare nut is loosened in each case.

> [!success]- Answer 7
> Stop at **$+1\text{ to }+2\text{ psig}$** (slightly above atmospheric pressure). Cracking a fitting under vacuum immediately sucks humid air and non-condensables into the circuit; cracking at $+1\text{ psig}$ maintains a slight positive outward pressure while leaving negligible refrigerant in the isolated section.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Flash-Gas Quality After Expansion
- **Spot it:** Given liquid enthalpy $h_3$ (or saturated/subcooled temperature) entering an expansion valve and evaporator saturation properties ($h_f$, $h_g$ or $h_{fg}$); asks for flash-gas percentage, quality $x_4$, or percentage reduction from subcooling.
- **3-Minute Steps:**
  1. Set $h_4 = h_3 = h_{f3}$ (isenthalpic throttling).
  2. Compute $h_{fg4} = h_{g4} - h_{f4}$ if not given directly.
  3. Evaluate $x_4 = (h_3 - h_{f4})/h_{fg4}$ and multiply by $100\%$ for percentage.
- **Traps & conventions:** Never use $s_4 = s_3$ (expansion valves are irreversible, not turbines). If subcooled liquid temperature $t_{\text{sub}}$ is given without tables, approximate $h_3 = h_{f,\text{cond}} - c_{p,l}(t_k - t_{\text{sub}})$.
- **Sanity check:** Expect $x_4 \approx 8\%\text{ to }15\%$ for NH$_3$ and $20\%\text{ to }38\%$ for halocarbons (R-134a, R-22).

### Pattern 2: TXV Force/Pressure Balance and External Equalizer
- **Spot it:** Given TXV factory superheat setting at one evaporating temperature and a new evaporating temperature plus coil pressure drop $\Delta p_{\text{coil}}$; asks for spring pressure $f_{14}$ or actual exit superheat.
- **3-Minute Steps:**
  1. Find $f_{14} = p_{\text{sat}}(t_0 + \Delta T_{\text{set}}) - p_{\text{sat}}(t_0)$ at the factory calibration point.
  2. Internally equalized: $p_0' = p_{01} + f_{14}$. Externally equalized: $p_0' = p_{02} + f_{14}$ where $p_{02} = p_{01} - \Delta p_{\text{coil}}$.
  3. Look up $t_0' = T_{\text{sat}}(p_0')$ and $t_{02} = T_{\text{sat}}(p_{02})$; compute $\Delta T_{\text{sh}} = t_0' - t_{02}$.
- **Traps & conventions:** Always subtract $t_{02}$ (exit saturation temperature), not $t_{01}$, when computing actual exit superheat.
- **Sanity check:** An internal equalizer on a coil with pressure drop *always* raises actual superheat above the factory setting.

### Pattern 3: Gas-Charged TXV Fade-Out Mass or Capillary Tube Section Length
- **Spot it:** Asks for charge mass inside a gas-charged TXV power element of volume $V$, or length $\Delta L$ of a capillary tube interval given $D$, $\dot{m}$, $\Delta p$, velocities $u$, and friction factor $f$.
- **3-Minute Steps:**
  1. Gas-charged TXV: convert $V$ from $\text{cm}^3$ to $\text{m}^3$ ($\times 10^{-6}$) and divide by saturated vapor specific volume $v_g$ at fade-out pressure: $m = V/v_g$.
  2. Capillary section: compute $A = \pi D^2/4$, $G = \dot{m}/A$, $\Delta p_A = G(u_2 - u_1)$, $\Delta p_F = \Delta p - \Delta p_A$, and $\Delta L = 2D\Delta p_F/(G f_m u_m)$.
- **Traps & conventions:** Convert $\Delta p$ from bar to Pa ($\times 10^5$) before subtracting $G\Delta u$ (which is in Pa).
- **Sanity check:** TXV bulb charge is well under $1\text{ g}$; capillary exit sections are much shorter than inlet sections because $u_m$ and $\Delta p_A$ surge near the exit.

### Pattern 4: ASHRAE 15 Relief Valve Capacity and Liquid-Line Lift Subcooling
- **Spot it:** Given receiver diameter $D$ and length $L$ (often in inches) with refrigerant type; or given vertical liquid-line lift and friction rate.
- **3-Minute Steps:**
  1. Relief valve: convert $D$ and $L$ to meters, select $f$ ($0.041$ for NH$_3$, $0.131$ for R-22/R-134a), compute $C = fDL$ ($\text{kg/s}$ of air).
  2. Liquid-line lift: sum $\Delta p_{\text{tot}} = \rho_l g \Delta z + \Delta p_{\text{fric}}$ (convert Pa to bar), then multiply by $(dT/dp)_{\text{sat}}$ at condenser temperature to get $\Delta T_{\text{sub,min}}$.
- **Traps & conventions:** Do not mix inches and meters inside $C = fDL$ when $f$ is in $\text{kg}/(\text{s}\cdot\text{m}^2)$.
- **Sanity check:** A $10\text{ m}$ vertical halocarbon lift needs roughly $1.1\text{ to }1.2\text{ bar}$ ($5^\circ\text{C}\text{ to }6^\circ\text{C}$ subcooling).

### Pattern 5: Conceptual controls and servicing questions
- **Spot it:** Multiple-choice questions on valve placement, fault symptoms, piping materials, leak detection, or evacuation rules.
- **3-Minute Steps:**
  1. Trace the fluid state (high-pressure liquid, low-pressure two-phase, low-pressure vapor, high-pressure vapor) at the named component.
  2. Apply the four-quadrant gauge map (Figure 6) for troubleshooting items.
  3. Check hard safety rules (dry N$_2$ only, receiver $\le 90\%$ at $90^\circ\text{F}$, steel for NH$_3$, isolate vacuum pump before power-off, pump down to $+1\text{ psig}$).
- **Traps & conventions:** Distinguish **EPR** (holds evaporator pressure *up*) from **SPR/CPR** (holds compressor suction pressure *down*), and **low-side float** (non-critical charge, multi-evaporator) from **high-side float** (critical charge, single evaporator).
- **Sanity check:** Any answer suggesting oxygen for pressure testing, copper for ammonia, or venting HFCs to air is immediately wrong.

---

## Appendix A. Formula Sheet

| Quantity | Formula | Units / Notes |
| :--- | :--- | :--- |
| Isenthalpic throttling | $h_4 = h_3 = h_{f3}$ | $\text{kJ/kg}$; irreversible ($s_4 > s_3$) |
| Flash-gas vapor quality | $x_4 = \dfrac{h_3 - h_{f4}}{h_{g4} - h_{f4}}$ | Dimensionless ($0 < x_4 < 1$) |
| AEV diaphragm balance | $F_7 + F_5 = F_0 + F_{14}$ | Holds $p_0 = \text{const}$ |
| TXV pressure balance (ext. eq.) | $p_0' = p_{02} + f_{14}$ | Holds $\Delta T_{\text{sh}} = t_0' - t_{02}$ |
| TXV pressure balance (int. eq.) | $p_0' = p_{02} + \Delta p_{\text{coil}} + f_{14}$ | Coil $\Delta p$ inflates superheat |
| Gas-charged TXV fade-out mass | $m = \dfrac{V}{v_g(p_{\text{fade}})}$ | $\text{kg}$; $V$ in $\text{m}^3$, $v_g$ in $\text{m}^3/\text{kg}$ |
| Capillary mass flux & length | $G = \dfrac{\dot{m}}{\pi D^2/4}, \quad \Delta L = \dfrac{2D[\Delta p - G(u_2 - u_1)]}{G f_m u_m}$ | $\Delta p$ in Pa, $D$ in m, $u$ in m/s |
| Control differential | $\text{Diff} = |\text{Cut-in} - \text{Cut-out}|$ | Narrow diff $\implies$ short-cycling |
| Single-phase starting torque | $T \propto I_m I_a \sin\phi, \quad T_{\text{req}} \approx \dfrac{1}{2} V_p (p_k - p_0)$ | $\text{N}\cdot\text{m}$; $V_p$ in $\text{m}^3$, $p$ in Pa |
| Net oil pressure | $\Delta p_{\text{oil}} = p_{\text{oil}} - p_{\text{suct}}$ | Must exceed cutout setting after time delay |
| ASHRAE 15 relief capacity | $C = f D L$ | $\text{kg/s}$ air; $f_{\text{NH}_3} = 0.041$, $f_{\text{R-22/134a}} = 0.131$ |
| Receiver max liquid fill | $\le 90\%$ of internal volume at $90^\circ\text{F}$ ($32.2^\circ\text{C}$) | Prevents hydrostatic rupture |
| Suction oil-return velocities | $u_{\text{horiz}} \ge 3.8\text{ m/s}$ ($750\text{ fpm}$); $u_{\text{riser}} \ge 7.6\text{ m/s}$ ($1500\text{ fpm}$) | Halocarbon oil-return floor |

---

## Appendix B. Board Traps

1. **Treating expansion as isentropic:** Expansion valves and capillary tubes are constant-enthalpy ($h_4 = h_3$), never constant-entropy.
2. **Confusing AEV and TXV response to low load:** An AEV *opens* when load drops (floodback risk); a TXV *closes* when load drops (protecting the compressor).
3. **Tapping the TXV external equalizer upstream of the bulb:** Always connect the equalizer **downstream** of the bulb so pushrod bleed does not falsely chill the bulb.
4. **Confusing EPR and SPR/CPR:** An EPR senses *upstream* pressure to prevent low evaporator temperature (freeze-up); an SPR/CPR senses *downstream* pressure to prevent high suction pressure (motor overload).
5. **Swapping low-side and high-side float charge rules:** High-side floats require a **critical charge** and serve only one evaporator; low-side floats allow a receiver and multiple evaporators.
6. **Using oxygen or compressed air for pressure testing:** Oxygen explodes on contact with compressor oil; always use **dry nitrogen** through a regulator.
7. **Shutting off the vacuum pump before closing the isolation valve:** Always close the valve first or atmospheric pressure drives vacuum-pump oil into the system.
8. **Pumping down into a vacuum before opening piping:** Stop at **$+1\text{ to }+2\text{ psig}$** so moist air cannot rush in when fittings are opened.
9. **Using copper tubing or brass fittings on ammonia:** Ammonia corrodes copper and brass; use steel or iron piping only.
10. **Charging vapor from a zeotropic blend cylinder or liquid into a running suction port:** Zeotropic blends (R-407C, R-404A, R-410A) must be charged as liquid to avoid fractionation; never feed liquid directly into a running compressor suction port.
11. **Ignoring POE oil hygroscopicity:** POE and PAG synthetic oils absorb ambient moisture rapidly; keep cans sealed and minimize compressor open-to-air time.
12. **Assuming bubbles in a sight glass always mean undercharge:** A clogged filter-drier or excessive vertical liquid-line lift without enough subcooling also flashes liquid and shows bubbles even when total charge is normal.
13. **Expecting a halide torch to detect R-134a:** Halide torches react only with chlorine (CFCs/HCFCs) and do not turn green on chlorine-free HFCs.

---

## Appendix C. Source Index

### Text Sources

- **C. P. Arora**, *Refrigeration and Air Conditioning*, 3rd ed. (Tata McGraw-Hill):
  - Sec. 4.24-4.25 (pp. 201-208): Refrigerant piping materials, liquid-line static lift, suction oil-return velocities, double-suction risers, lubricants, and foaming.
  - Ch. 8 (pp. 303-317): Expansion devices, AEV and TXV force balances, Example 8.1 (TXV external equalizer), cross-charge and gas-charged MOP fade-out, float valves, and Example 8.2 (capillary tube Fanno-line sizing).
  - Sec. 10.6 (pp. 359-365): Installation, nitrogen pressure testing, leak detection, deep evacuation dehydration ($1\text{ to }2\text{ mm Hg}$), charging, and maintenance.
  - Sec. 23.4-23.5 (pp. 775-783): Single-phase hermetic motors, Example 23.1 (split-phase to capacitor-start torque), starting relays, thermal overload, and pressure/temperature controls.
- **R. S. Capote and J. A. Mandawe**, *Industrial Plant Engineering Reviewer*, Ch. 5 (Refrigeration, pp. V-3 to V-97): Philippine ME board conventions on expansion valves, receivers, oil separators, filter-driers, servicing, and troubleshooting.
- **ASHRAE Standard 15 / PSME Code**: Receiver $90\%$ at $90^\circ\text{F}$ fill limit and pressure-relief valve sizing formula $C = fDL$.

### Figure Index

- `refrig-exp-01-aev-txv-force-balance.webp`: AEV vs. TXV diaphragm force balance and $p$-$T$ superheat / cross-charge shift (Section 1.4).
- `refrig-exp-02-capillary-fanno-profile.webp`: Two-phase velocity surge, quality rise, and friction vs. acceleration drop along a 2.66 m R-22 capillary tube (Section 1.6).
- `refrig-exp-03-pumpdown-and-controls.webp`: Automatic pump-down control circuit and LP/HP cut-in, cut-out, and differential diagram (Section 2.3).
- `refrig-exp-04-accessories-and-piping.webp`: Commercial vapor-compression circuit showing valve, accessory, TXV bulb, external equalizer, and piping placement (Section 3).
- `refrig-exp-05-vacuum-boiling-and-service-flow.webp`: Water boiling/sublimation curve under vacuum and five-step commissioning workflow (Section 4).
- `refrig-exp-06-troubleshooting-matrix.webp`: Four-quadrant gauge, superheat, and sight-glass troubleshooting matrix (Section 5).

---

[^arora-r134a-table]: Arora (3rd ed., Ex. 8.1, p. 308) reads $t_0' = 2.47^\circ\text{C}$ at $p_0' = 3.255\text{ bar}$ from his R-134a property table. Linear interpolation strictly between the two stated endpoints ($2.928\text{ bar}$ at $0^\circ\text{C}$ and $3.748\text{ bar}$ at $7^\circ\text{C}$) gives $2.79^\circ\text{C}$ ($\Delta T_{\text{sh}} = 10.69^\circ\text{C}$); the text retains Arora's tabulated $2.47^\circ\text{C}$ so the worked example matches his published answer ($10.37^\circ\text{C}$).
[^arora-capillary]: Recomputed directly from Arora's Table 8.2-8.3 velocities and pressures using exact $G = 5817.4\text{ kg}/(\text{s}\cdot\text{m}^2)$ and $u_m = (u_i + u_{i+1})/2$, which gives $L = 2.659\text{ m}$ ($\approx 2.66\text{ m}$). Arora (3rd ed., Ex. 8.2, p. 316-317) prints $2.466\text{ m}$ because in section `k-1` he printed $\Delta p_A = 0.328\text{ bar}$ instead of $5817.4 \times 5.157 = 0.300\text{ bar}$ and $u_m = 7.82\text{ m/s}$ instead of $7.896\text{ m/s}$, with similar rounding across downstream steps.
[^ashrae-relief]: In IP units, ASHRAE Standard 15 writes $C = f D L$ in $\text{lb/min}$ of air with $D$ and $L$ in feet ($f = 0.5$ for NH$_3$, $1.6$ for R-22/R-134a, $2.5$ for R-410A). Converting $0.5\text{ lb}/(\text{min}\cdot\text{ft}^2)$ to SI gives $0.0407 \approx 0.041\text{ kg}/(\text{s}\cdot\text{m}^2)$.
