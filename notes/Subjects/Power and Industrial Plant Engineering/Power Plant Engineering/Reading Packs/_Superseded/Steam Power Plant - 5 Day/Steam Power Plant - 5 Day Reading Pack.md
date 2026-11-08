---
type: reading-pack
area: Power Plant Engineering
topic: Steam Power Plant
subtopic:
  - Rankine cycle
  - Reheat
  - Regeneration
  - Feedwater heaters
  - Steam generator
source: Mallare, 01_Introduction to Power Plant Engineering v1.3 and 02_Steam Power Plant v1.1
days: 5
status: unread
board-subject: PIPE
figures: external
---

# Steam Power Plant: Five-Day Reading Pack

**Sources extracted:** `01_Introduction to Power Plant Engineering_v1.3.pdf` (136 slides) and `02_Steam Power Plant_v1.1.pdf` (60 slides), both by Engr. Darren Efren D.C. Mallare, RMP.

**What this document is.** Every technical statement, formula, worked example and diagram from those two decks, transcribed in full, reorganised into the five-day sequence, with teaching notes written around it. Where a formula in the source was rendered as broken glyphs by the PDF, it has been re-typeset in LaTeX. Where a number in the source appears to be wrong or rests on an unstated assumption, that is flagged in a note rather than silently corrected.

**How to read a day.** Each day has four parts:

1. **What this day is for**: the specific competence being built, and why it comes where it does.
2. **The teaching**: the physics and the reasoning, written to be read once slowly rather than skimmed.
3. **Source material**: the extracted slide content, marked with its slide numbers so you can go back to the original.
4. **Worked problems and self-checks**: full solutions, with the failure mode each step guards against.

---

## The five-day map

| Day | Competence being built | Source slides | Worked problems |
|---|---|---|---|
| 1 | Property fluency: fixing a state, reading and interpolating steam tables, quality, the pump-work shortcut | Deck 1: 25–30, 41–50, 55 | Drills D1.1–D1.6 |
| 2 | The four-state simple Rankine cycle, cold | Deck 1: 36–37, 51–56 | Example 1 (full) |
| 3 | Reheat, and one open feedwater heater. The mass-fraction idea | Deck 1: 57–60, 62–64 | Examples 2, 3, 4 (full) |
| 4 | Closed feedwater heaters: drains cascaded backward, drains pumped forward | Deck 1: 61, 65–79 | Balance derivations |
| 5 | The four reheat-regenerative configurations, and assembling a full case | Deck 1: 80–117 | Cases 1–4 (full ladders) |
| Appendix A | Steam generator: circuits, components, draught, heat recovery, performance, energy audit | Deck 2: all 60 slides | Examples A1–A4 (full) |

Day 5 realistically becomes "cases 1 through 4," with the two closed-heater cases pushed to a sixth working session. Cases 1 and 4 are the simplest of the six and can be started as soon as Day 3 is finished, in parallel with Day 4 study.

---

## The master method

Slide 117 of Deck 1 states the procedure in four steps. Everything in this pack is in service of one of them.

> **Step 1:** Sketch the T–s diagram and schematic and label all states in the cycle.
> **Step 2:** Fix the states (determine enthalpies). You must use steam tables to find the enthalpy $h$ at every state in the cycle.
> **Step 3:** Perform energy balances for each component.
> **Step 4:** Calculate work, efficiency and any other parameters asked.

Step 2 is where almost all lost marks come from, which is the reason Day 1 exists and contains no cycle analysis at all. A wrong table read at state 2 propagates through the extraction fraction, the turbine work, the heat input and both efficiencies, so a single early error can take out an entire case. Steps 3 and 4 are bookkeeping once the enthalpies are trustworthy.

A useful discipline: before computing anything, write the state table with columns for $P$, $T$, $x$, $h$, $s$, $v$, and the mass fraction carried through that state. Fill it completely. Only then start on energy balances.

---

## Notation used throughout

| Symbol | Meaning | Usual units |
|---|---|---|
| $h$ | specific enthalpy | kJ/kg |
| $s$ | specific entropy | kJ/kg·K |
| $v$ | specific volume | m³/kg |
| $x$ | quality (mass fraction vapour in a wet mixture) | dimensionless, 0 to 1 |
| $h_f,\ h_g,\ h_{fg}$ | saturated liquid, saturated vapour, and latent enthalpy | kJ/kg |
| $s_f,\ s_g,\ s_{fg}$ | corresponding entropies | kJ/kg·K |
| $q_A$ | heat added (boiler plus reheater) | kJ/kg |
| $q_R$ | heat rejected in the condenser | kJ/kg |
| $w_T$ | total turbine work output | kJ/kg |
| $w_P$ | total pump work input | kJ/kg |
| $w_{net}$ | net cycle work, $w_T - w_P$ | kJ/kg |
| $\eta_{th},\ \eta_I$ | thermal (first law) efficiency | % |
| $\eta_{II}$ | second law efficiency, $\eta_{th}/\eta_{Carnot}$ | % |
| $m,\ y,\ y_1,\ y_2,\ m_1,\ m_2,\ m_3$ | extraction mass fractions per kg of boiler steam | dimensionless |

The decks use $m$ and $y$ interchangeably for extraction fraction. Case 1 uses $m$; the general reheat-regenerative treatment on slides 62–64 uses $y$; Cases 2 to 4 use $m_1,\ m_2,\ m_3$. They mean the same thing.

**Basis convention.** Unless stated otherwise, every cycle quantity is per kilogram of steam leaving the boiler. This is what makes the mass fractions work: 1 kg goes through the boiler, $m$ kg is bled, $(1-m)$ kg continues. Multiply through by $\dot m$ at the very end if a total power is asked for.

---

## Reference constants used by these decks

| Quantity | Value |
|---|---|
| Latent heat of vaporisation at 100 °C, atmospheric | 2257 kJ/kg |
| Specific heat of liquid water | 4.187 kJ/kg·°C |
| 1 boiler horsepower | 35,322 kJ/hr (equivalently 33,475 Btu/hr) |
| Rated boiler hp, water tube | heating surface in m² divided by 0.91 |
| Rated boiler hp, fire tube | heating surface in m² divided by 1.1 |
| 1 kcal | 4.1868 kJ (Deck 2 Example 3 uses 4.184) |
| 1 Btu/lbm | 2.326 kJ/kg |
| 1 Btu | 778.17 lbf·ft |
| Heat rate conversion | 3600 kJ/kWh, or 3412 Btu/kWh |
| Ideal steam rate conversion | 3600 kg/kWh basis, or 2545 lbm/hp·h |
| Critical pressure of water | 22.1 MPa |

Two of these are definitions rather than derived physical quantities, and it is worth being clear about which. The boiler horsepower is a rating convention fixed by the evaporation of 34.5 lb/hr of water "from and at 212 °F," and the 0.91 m² per rated boiler hp is a manufacturer's sizing rule, not a thermodynamic result. The 2257 kJ/kg is a genuine property value, read at one atmosphere and 100 °C.

---

# Day 1: Fixing States and Reading Steam Tables

## 1.1 What this day is for

No cycle analysis today. The single competence being built is this: given any two independent properties of water, produce $h$, $s$, $v$ and $x$ without hesitation and without ambiguity about which table you are in.

The reason for spending a whole day on it is structural. In the six cases you will eventually write up, roughly nine to fifteen states have to be fixed per case, and every one of them is fixed by exactly one of four moves. If those four moves are automatic, a case takes an hour of bookkeeping. If they are not, each state becomes a small decision problem, and the arithmetic in Steps 3 and 4 sits on top of values you are not sure about.

## 1.2 The two independent properties rule

A pure substance in a single phase has two degrees of freedom. Fix any two independent intensive properties and every other property is determined. This is the whole logic of the steam table.

The qualifier "independent" matters, and it is where the two-phase region misbehaves. Inside the vapour dome, $P$ and $T$ are **not** independent: at 1.2 MPa the mixture sits at 187.99 °C whether it is 10 % vapour or 90 % vapour, so knowing both tells you nothing you did not already know. Inside the dome, the second property must be one that varies across the dome: $x$, $v$, $u$, $h$ or $s$.

Outside the dome, in compressed liquid or superheated vapour, $P$ and $T$ are independent again and the pair is sufficient.

## 1.3 The four moves

Every state you will ever fix in this problem set is one of these four.

### Move 1: Given P and T, in the superheated region

Go to the superheated table at that pressure, find the temperature row, read $h$, $s$, $v$ directly. Interpolate between rows if $T$ falls between listed temperatures.

This is how turbine inlets and reheater exits are fixed. Deck 1 Example 1: $P_1 = 10$ MPa, $T_1 = 600$ °C gives $h_1 = 3625.8$ kJ/kg and $s_1 = 6.9045$ kJ/kg·K, read directly.

Before you use it, confirm you are actually superheated: check that $T > T_{sat}$ at that pressure. At 10 MPa, $T_{sat} \approx 311$ °C, and 600 °C is comfortably above it.

### Move 2: Given P and s, after an isentropic expansion

This is the move you will make most often, and it is the one that requires a decision. After an ideal turbine stage, $s$ is carried forward unchanged and the new pressure is known. The state could be either wet or superheated, and the two require completely different arithmetic.

**The test.** Look up $s_g$ at the new pressure and compare.

- If $s < s_g$ (and $s > s_f$), the state is a wet mixture. Solve for quality:
  $$x = \frac{s - s_f}{s_{fg}}, \qquad h = h_f + x\,h_{fg}$$
- If $s > s_g$, the state is superheated. The quality formula does not apply at all; go into the superheated table at that pressure and interpolate on $s$ to get $h$.
- If $s < s_f$, the state is compressed liquid. For a turbine exit this should not happen, and if it does, something upstream is wrong.

Both branches appear inside a single problem in this deck. Example 1 exits at 0.2 MPa with $s = 6.9045$; there $s_g = 7.1271$, so $s < s_g$ and the state is wet with $x = 0.9602$. Example 2 exits the HP turbine at 0.84 MPa with $s = 6.7022$; there $s_g = 6.6575$, so $s > s_g$ and the state is superheated, and the deck notes it corresponds to roughly 177.8 °C.

Getting this test wrong is the single most damaging error available in this assignment, because the quality formula will happily return a number greater than 1 and, if you do not notice, you will carry a fabricated enthalpy through nine states.

### Move 3: Given P and saturated liquid

Condenser outlets, open feedwater heater outlets, and closed feedwater heater shell drains are all specified as saturated liquid at a stated pressure. Read $h_f$ and $v_f$ from the saturation table. That is the entire operation.

Example 3: at 1.2 MPa, the OFWH outlet is saturated liquid, so $h_6 = h_f = 798.3$ kJ/kg and $v_6 = v_f = 0.001138$ m³/kg.

This is a modelling assumption, not a law. A real open heater delivers water slightly subcooled, and a real condenser hotwell can be several degrees below saturation. The ideal-cycle convention is that it leaves exactly on the saturated liquid line, and every problem in these decks uses that convention.

### Move 4: Given P after a pump, starting from a known liquid

Liquid water is very nearly incompressible, so the pump work is computed from the volume-times-pressure-rise shortcut rather than from a table lookup:

$$w_P \approx v_{in}\,(P_{out} - P_{in}), \qquad h_{out} = h_{in} + w_P$$

with $v_{in}$ in m³/kg and pressures in kPa, giving kJ/kg. This is the correct move for every pump exit in the assignment. Do not go looking for a compressed liquid table.

Example 1: $v_3 = 0.001061$ m³/kg, pumping from 200 kPa to 10,000 kPa gives
$$w_P = 0.001061 \times (10000 - 200) = 10.40 \text{ kJ/kg}, \qquad h_4 = 504.70 + 10.40 = 515.10 \text{ kJ/kg}$$

Note the size of that number relative to the 1006.7 kJ/kg the turbine produces. Pump work in a Rankine cycle is around 1 % of turbine work, which is why the back work ratio is small and why an error in pump work barely moves the efficiency. It still has to be right, because the boiler inlet enthalpy $h_4$ sits in the denominator of the efficiency through $q_A = h_1 - h_4$.

## 1.4 Interpolation

Almost no state in this assignment lands exactly on a table row, so linear interpolation is a constant background activity.

Given two bracketing rows and a target value of some property $\phi$ lying between $\phi_1$ and $\phi_2$, form the fraction

$$f = \frac{\phi - \phi_1}{\phi_2 - \phi_1}$$

and apply the **same** $f$ to every other property in those two rows:

$$\psi = \psi_1 + f\,(\psi_2 - \psi_1)$$

Two practical points.

**Find the missing row before extrapolating.** If a target value appears to fall below the lowest listed row, check whether your table has an intermediate row you skipped. At 4 MPa, the superheated table typically lists 300 °C between the saturation line at 250.40 °C and the 350 °C row. Extrapolating past the end of a table is a last resort and usually signals a misread rather than a genuine gap.

**Interpolate on the property you were given.** If you were given $s$, form $f$ from the entropy column and use it to get $h$ and $T$. Do not form $f$ from temperature and use it on entropy; the answer will be close but the logic is backwards, and in steep regions near saturation it will not be close.

## 1.5 What the properties actually represent

Worth having straight, because it makes the energy balances read as physics rather than as symbol manipulation.

**Enthalpy** is $h = u + Pv$. The internal energy $u$ is the energy stored in the substance itself; the $Pv$ term is the flow work, the energy required to push that unit of mass across the control surface against the local pressure. Enthalpy is the right property for open, steady-flow devices precisely because the flow work is automatically included, so the steady-flow energy equation reduces to differences in $h$ alone. In a closed system with no flow work, $u$ is the right property instead, which is why the closed-system first law reads $Q - W = \Delta U$.

**Entropy** in this context is best treated as the property that tells you what an ideal, frictionless, adiabatic device does. For such a device $\Delta s = 0$, which is what makes an isentropic expansion a vertical line on the T–s diagram and gives you the second property needed to fix the turbine exit state. Real devices produce entropy, so their exit states sit to the right of the vertical, at higher enthalpy, which is exactly the statement that they produce less work.

**Quality** $x$ is a mass fraction, not a volume fraction. At $x = 0.9$, 90 % of the mass is vapour, but because vapour is far less dense, the vapour occupies the overwhelming majority of the volume. Any property of the mixture is the mass-weighted blend of the two endpoints:

$$\phi = \phi_f + x\,\phi_{fg} = (1-x)\phi_f + x\,\phi_g$$

which works for $v$, $u$, $h$ and $s$ alike.

---

## 1.6 Source material: Deck 1, slides 25 to 30

![[vapor_dome.jpeg]]
*Deck 1, slide 43. The vapour dome with the saturated liquid line (x = 0) on the left, the saturated vapour line (x = 1) on the right, and the critical point at the peak.*

### Slide 25–26: Steady Flow Energy Equation

> For a steady-flow open system (which applies to most power plant components like turbines, pumps, and boilers), the most useful form of the First Law is the Steady Flow Energy Equation (SFEE).

In the form used throughout these decks, with kinetic and potential terms neglected:

$$q - w = \Delta h$$
![[Pasted image 20260815053155.png]]
![[Pasted image 20260815053128.png]]
### Slide 27: Thermodynamic processes

> - **Isobaric Process:** Constant pressure (P = C). Typical for boilers and condensers.
> - **Isochoric / Isometric Process:** Constant volume (v = C). Typical for heat addition in Otto cycles or certain valve behaviors.
> - **Isothermal Process:** Constant temperature (T = C).
> - **Isentropic Process:** Reversible and adiabatic; constant entropy (s = C). The ideal model for turbines, pumps, and compressors.
> - **Isenthalpic Process:** Constant enthalpy (h = C). Typical for throttling valves and expansion valves.
> - **Polytropic Process:** Actual expansion/compression where heat transfer and work both occur, governed by $Pv^n = C$ (where n is the polytropic index).
> - **Adiabatic Process:** No heat transfer occurs (Q = 0).

The isenthalpic entry is the one to hold onto for Day 4. A steam trap throttling a closed-heater drain backward to a lower pressure is isenthalpic, which is why $h_{12} = h_{11}$ appears in the cascaded-backward balance without any calculation.

### Slide 28: Enthalpy

> Enthalpy is a composite thermodynamic property combining internal energy (u) and the product of pressure and specific volume (Pv).
>
> **Vdp work (Steady Flow Work):** This integral represents the reversible shaft work involved in an open, steady-flow device (like a turbine, pump, or compressor).

$$h = u + Pv, \qquad w_{rev} = -\int v\,dP$$

For an incompressible liquid, $v$ comes out of the integral and this collapses directly to the pump-work shortcut of Move 4.

### Slide 29: Specific heats

> **Constant Volume Specific Heat:** The amount of energy required to raise the temperature of a unit mass by one degree while holding the volume constant. It represents the change in internal energy (u) with respect to temperature.
>
> **Constant Pressure Specific Heat:** The amount of energy required to raise the temperature of a unit mass by one degree while holding the pressure constant. It represents the change in enthalpy (h) with respect to temperature. For gases, $c_p$ is always greater than $c_v$ because extra energy is needed to perform boundary work as the gas expands.
>
> **Gas Constant Relation:** For an ideal gas, the difference between the constant pressure and constant volume specific heats is exactly equal to the specific gas constant (R).

$$c_v = \left(\frac{\partial u}{\partial T}\right)_v, \qquad c_p = \left(\frac{\partial h}{\partial T}\right)_P, \qquad c_p - c_v = R$$

### Slide 30: Polytropic processes

> A polytropic process is a general expansion or compression process where $Pv^n = C$. The table summarizes how the value of the polytropic index (n) defines specific thermodynamic paths.

| $n$ | Process |
|---|---|
| $0$ | Isobaric, $P = C$ |
| $1$ | Isothermal (ideal gas), $Pv = C$ |
| $k = c_p/c_v$ | Isentropic, $Pv^k = C$ |
| $\infty$ | Isochoric, $v = C$ |

Not directly needed for the Rankine assignment, since water is not an ideal gas, but it belongs to the review.

---

## 1.7 Source material: Deck 1, slides 41 to 44 (pure substances)

### Slide 41: What is a pure substance

> **Definition:** A pure substance is one that has a fixed, uniform chemical composition throughout.
>
> **Context:** It does not have to be a single chemical element or compound. For example, liquid water, a mixture of liquid water and water vapor (steam), and nitrogen are all pure substances. Even air is treated as a pure substance as long as it remains a gas (since its chemical composition remains homogeneous).

### Slide 42: Phase definitions

> These states are relative to saturation, which is the exact point where a phase change (boiling or condensing) occurs.
>
> - **Subcooled Liquid (or Compressed Liquid):** A liquid that is not about to vaporize. Its temperature is lower than the saturation temperature ($T_{sat}$) for its given pressure, or its pressure is higher than the saturation pressure ($P_{sat}$) for its given temperature.
> - **Saturated Liquid:** A liquid that is at the exact temperature and pressure where it is about to vaporize. Any addition of heat will cause some of the liquid to turn into vapor.
> - **Saturated Vapor:** A vapor that is at the exact temperature and pressure where it is about to condense. Any loss of heat will cause some of the vapor to turn into liquid.
> - **Superheated Vapor:** A vapor that is not about to condense. Its temperature is higher than the saturation temperature for its given pressure.

Note the two equivalent statements of subcooling in the first bullet. Both are used in these decks: a pump exit is described as subcooled because its pressure now exceeds $P_{sat}$ at its temperature, while a feedwater heater inlet is described as subcooled because its temperature is below $T_{sat}$ at its pressure.

### Slide 43: The vapour dome

> - **Definition:** The bell-shaped curve on property diagrams that separates the single-phase regions (solid, liquid, gas) from the two-phase mixture region.
> - **The Saturated Liquid Line:** The left side of the dome. All states on this line are 100% saturated liquid (Quality, x = 0).
> - **The Saturated Vapor Line:** The right side of the dome. All states on this line are 100% saturated vapor (Quality, x = 1).
> - **Critical Point:** The very peak of the dome where the saturated liquid and saturated vapor lines meet. Above this point, there is no distinct phase change process; the fluid seamlessly transitions from a dense fluid to a gas without a boiling phase.

### Slide 44: Isobars and isotherms on the property diagrams

> **T–s Diagram:** The Constant Pressure Lines (Isobars) slope upward in the subcooled liquid region (steeply), become perfectly horizontal as they cross through the vapor dome (because boiling happens at constant temperature and pressure), and then slope upward again in the superheated vapor region.
>
> **P–v Diagram:** The Constant Temperature Lines (Isotherms) slope downward in the subcooled liquid region (steeply, because liquids are nearly incompressible), become perfectly horizontal as they cross through the vapor dome, and then curve downward again in the superheated vapor region following the ideal gas behavior.

The horizontal segment inside the dome on the T–s diagram is worth pausing on, because it explains why the regenerative cycle works at all. Heat added inside the dome all goes in at one temperature, $T_{sat}$. Heat added to bring subcooled feedwater up to $T_{sat}$ goes in at temperatures below that, which drags the average heat-addition temperature down and pulls the cycle away from Carnot. Preheating the feedwater with bled steam removes that low-temperature portion from the boiler's duty, and that is the entire thermodynamic case for regeneration.

---

## 1.8 Source material: Deck 1, slides 45 to 50 (second law, entropy, isentropic efficiency)

![[ideal_vs_actual_ts.jpeg]]
*Deck 1, slide 50. Ideal isentropic paths are vertical; actual paths slant to the right.*

### Slide 45: Clausius statement

> **Clausius Statement:** It is impossible for any system to operate in such a way that the sole result would be an energy transfer by heat from a cooler body to a hotter body.
>
> **Takeaway:** Heat naturally flows from hot to cold. To make it go the other way (like in a refrigerator), you have to input work.

### Slide 46: Carnot engine and Kelvin–Planck

> The Carnot Engine: The ultimate benchmark for power cycles. It is a completely theoretical, perfectly reversible heat engine that operates between two thermal reservoirs ($T_H$ and $T_L$). According to the Kelvin–Planck Statement it is impossible to build a cyclically operating heat engine that converts all absorbed heat into an equivalent amount of work.
>
> **Carnot Efficiency:** The maximum possible thermal efficiency any heat engine can achieve operating between those two temperatures.
> $$\eta_{th,max} = 1 - \frac{T_L}{T_H}$$
> (Reminder that temperatures must be in absolute scales like Kelvin or Rankine.)

Every second-law efficiency in this deck uses this expression with $T_H$ taken as the maximum cycle temperature in kelvin and $T_L$ as the condenser saturation temperature in kelvin. That is a convention choice worth naming explicitly: a real Rankine cycle does not add heat isothermally at $T_{max}$, so this Carnot benchmark is optimistic. The deck applies it consistently, so apply it consistently too.

### Slide 47: Reversibility

> **Reversible Process:** An idealized process that can be reversed without leaving any trace on the system or the surroundings.
>
> **Irreversibilities:** The real-world factors that prevent a process from being reversible. For power plants, the two biggest culprits:
> 1. **Friction:** Fluid friction as steam or gas rushes through turbine blades, pipes, and valves causes pressure drops and turns useful mechanical energy into wasted heat.
> 2. **Heat Transfer:** Any heat transfer across a finite temperature difference is inherently irreversible.

### Slide 48: Entropy

> **Definition:** While often described in physics as a measure of "disorder," in engineering thermodynamics, it is a property used to quantify irreversibilities and the quality of energy.
>
> **The Increase of Entropy Principle:** For any actual process in an isolated system (or the system + surroundings), the total entropy must increase.
> $$ds \geq \frac{\delta q}{T}$$
> For a perfectly reversible, adiabatic process (no heat transfer, no friction), the change in entropy is zero ($\Delta s = 0$). This is an isentropic process.

| Component | Entropy change |
|---|---|
| Boiler | increases |
| Turbine (ideal isentropic) | constant |
| Turbine (real) | slightly increases |
| Condenser | decreases |
| Feedwater pump (ideal) | constant |
| Pump (real) | slightly increases |

### Slide 49: Isentropic efficiency of turbines and pumps

> Since real turbines and pumps have friction, they are not perfectly isentropic. We measure how close they get to the ideal with isentropic efficiency.
>
> **Isentropic Turbine Efficiency:** Turbines produce work. A real turbine produces less work than an ideal one. It is the ratio of actual work output to the ideal (isentropic) work output.
> $$\eta_T = \frac{w_a}{w_s} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}}$$
>
> **Isentropic Pump/Compressor Efficiency:** Pumps consume work. A real pump consumes more work than an ideal one. It is the ratio of the ideal (isentropic) work input to the actual work input.
> $$\eta_P = \frac{w_s}{w_a} = \frac{h_{2s} - h_1}{h_{2a} - h_1}$$
> (Where state 1 is the inlet, 2s is the ideal exit state, and 2a is the actual exit state.)

The two definitions are inverted relative to each other, and that is not arbitrary. Efficiency is always the ratio that comes out less than one, so for a work-producing device the actual goes on top and for a work-consuming device the ideal goes on top. If you ever get an isentropic efficiency above 100 %, you have inverted one of them.

### Slide 50: Ideal versus actual on the T–s diagram

> **The Ideal Path (Isentropic):** Because entropy is constant, the ideal expansion through a turbine or compression through a pump is drawn as a perfectly straight vertical line on the T–s diagram.
>
> **The Actual Path:** Because real processes involve friction and internal irreversibilities, entropy must increase.
> - For a **Turbine**, the actual expansion path starts at the same top pressure but slants downwards and to the right to reach the bottom pressure. The exit temperature and enthalpy ($h_{2a}$) will be higher than the ideal exit enthalpy ($h_{2s}$).
> - For a **Pump/Compressor**, the actual compression path starts at the bottom pressure and slants upwards and to the right to reach the top pressure.

**A consequence worth noting for the reheat discussion on Day 3.** A real turbine exit sits at higher enthalpy than the ideal exit, which inside the dome means higher quality. So turbine irreversibility, purely on its own, leaves the exhaust drier than the ideal calculation predicts. That does not make it harmless, because it also means less work.

### Slide 55: Supplementary equations (property-related portions)

> **Pump Work Approximation (Incompressible Liquid Assumption):** Since liquid water is virtually incompressible, pump work is often calculated using specific volume $v_3$ and pressure rise $(P_4 - P_3)$:
> $$w_P \approx v_3\,(P_4 - P_3)$$
>
> **Steam Quality at Turbine Exhaust ($x_2$):** Used to determine liquid moisture content entering the condenser to protect turbine blades:
> $$x_2 = \frac{s_2 - s_f}{s_{fg}}, \qquad h_2 = h_f + x_2 h_{fg}$$
>
> **Component Isentropic Efficiencies:**
> $$\eta_T = \frac{h_1 - h_2}{h_1 - h_{2s}}, \qquad \eta_P = \frac{h_{4s} - h_3}{h_4 - h_3} = \frac{v_3(P_4 - P_3)}{h_4 - h_3}$$
>
> **Mass Flow Rate and Total Power Output:**
> $$\dot W_{net} = \dot m \cdot w_{net}, \qquad \dot Q_{in} = \dot m \cdot q_A$$

---

## 1.9 Drills

Work these with your own tables. The answers are values that appear in the deck's own worked solutions, so if your table disagrees by more than rounding, it is worth finding out why before Day 2.

**D1.1** At $P = 4$ MPa you are given $s = 6.5$ kJ/kg·K. Decide mixture or superheated, then find $h$ and $T$.
*Answer: $s_g = 6.0701$ at 4 MPa, so $s > s_g$ and the state is superheated. Interpolating between the 300 °C and 350 °C rows gives $T \approx 328$ °C and $h \approx 3039$ kJ/kg.*

**D1.2** Same pressure, but $s = 5.5$ kJ/kg·K. Mixture or superheated, and if a mixture, what is $x$?
*This is the branch you did not take in D1.1. Compare against $s_f$ and $s_g$ at 4 MPa and use $x = (s - s_f)/s_{fg}$.*

**D1.3** At 0.2 MPa with $s = 6.9045$ kJ/kg·K, find $x$ and $h$.
*Answer: $s_f = 1.5301$, $s_{fg} = 5.5970$, $h_f = 504.70$, $h_{fg} = 2202.0$. Therefore $x = 0.9602$ and $h = 2619.1$ kJ/kg.*

**D1.4** At 10 kPa with $s = 6.6796$ kJ/kg·K, find $x$ and $h$.
*Answer: $T_{sat} = 45.81$ °C, $s_f = 0.6492$, $s_{fg} = 7.4996$, $h_f = 191.81$, $h_{fg} = 2392.1$. Therefore $x = 0.8041$ and $h = 2115.3$ kJ/kg. Note how wet this is; it is the reason reheat exists.*

**D1.5** Saturated liquid at 10 kPa is pumped to 1.2 MPa. Find the pump work and the exit enthalpy.
*Answer: $v_f = 0.001010$ m³/kg, so $w_P = 0.001010(1200 - 10) = 1.20$ kJ/kg and $h = 191.81 + 1.20 = 193.0$ kJ/kg.*

**D1.6** Saturated liquid at 1.2 MPa is pumped to 15 MPa. Find the pump work and the exit enthalpy.
*Answer: $h_f = 798.33$, $v_f = 0.001138$ m³/kg, so $w_P = 0.001138(15000 - 1200) = 15.70$ kJ/kg and $h = 814.0$ kJ/kg.*

**Self-check before moving on.** D1.5 and D1.6 are the two pumps of a single-extraction regenerative cycle, and D1.3 and D1.4 are two possible turbine exits. If all four came out cleanly, Day 2 will be assembly rather than discovery.

---

# Day 2: The Simple Rankine Cycle

## 2.1 What this day is for

Four states, four components, four processes, and a single closed loop. By the end of the day the sequence $q_A$, $w_T$, $q_R$, $w_P$, $w_{net}$, $\eta_{th}$ should be something you can narrate without looking anything up, because every configuration on Days 3 to 5 is this loop with extra branches attached.

The state numbering used in Deck 1 for the simple cycle is worth memorising, because it is not the only convention in circulation and mixing conventions is a reliable way to lose a problem:

- **State 1**: turbine inlet (boiler exit), the highest-energy point in the cycle
- **State 2**: turbine exit, condenser inlet
- **State 3**: condenser exit, pump inlet, saturated liquid
- **State 4**: pump exit, boiler inlet

![[simple_rankine_schematic.jpeg]]
*Deck 1, slide 52. Boiler, turbine, condenser, pump.*

![[simple_rankine_ts.jpeg]]
*Deck 1, slide 56.*

## 2.2 Reading the loop as physics

Walk it as an energy accounting rather than as four formulas.

**4 to 1, in the boiler.** Heat goes in at constant pressure. The water arrives subcooled, is warmed to $T_{sat}$, boils across the dome at constant temperature, and is then superheated. All three of those stages are one number, $q_A = h_1 - h_4$, because enthalpy already contains everything the constant-pressure process does. No work crosses this boundary, so the whole of $q_A$ shows up as enthalpy rise.

**1 to 2, in the turbine.** Adiabatic, so no heat crosses. Every joule of work comes out of the enthalpy of the steam: $w_T = h_1 - h_2$. The ideal machine is also reversible, which fixes $s_2 = s_1$ and gives the second property needed to find $h_2$. This is the step where Move 2 from Day 1 is used.

**2 to 3, in the condenser.** Heat out at constant pressure and, because the fluid is inside the dome the whole way, at constant temperature: $q_R = h_2 - h_3$. The purpose of the condenser is not primarily to reject heat. It is to collapse the vapour into liquid, which reduces the volume by roughly three orders of magnitude and thereby holds a deep vacuum at the turbine exhaust. That vacuum is what allows the expansion to continue far below atmospheric pressure and is where a substantial fraction of the turbine work is actually produced.

**3 to 4, in the pump.** Work in, no heat: $w_P = h_4 - h_3$. Because the fluid is a liquid, the same pressure rise that took 1006 kJ/kg out of the steam in the turbine costs only about 10 kJ/kg to restore. That asymmetry is the reason vapour power cycles are practical at all, and it is exactly what the back work ratio measures.

**Why the cycle is closed by the condenser.** A common early question is why the plant condenses the steam at all rather than feeding it back to the boiler as vapour. The answer is the pump work. Compressing a vapour from condenser pressure back to boiler pressure would consume a large fraction of the turbine output, in the way a gas turbine's compressor does. Condensing first, then pumping a liquid, moves that compression into the cheap regime.

---

## 2.3 Source material: Deck 1, slides 36 to 37

![[cycle_areas_pv_ts.jpeg]]
*Deck 1, slide 36.*

### Slide 36: Thermodynamic cycles

> **P–v Diagram (Pressure vs. Specific Volume):** The area enclosed by the cycle path represents the net work of the cycle $W_{net} = \oint P\,dV$.
>
> **T–s Diagram (Temperature vs. Specific Entropy):** The area enclosed by the cycle path represents the net heat transfer of the cycle $Q_{net} = \oint T\,ds$.
>
> **The Golden Rule:** For a complete thermodynamic cycle, the First Law dictates that the net heat added equals the net work produced: $Q_{net} = W_{net}$. Therefore, the enclosed areas on both diagrams are identical in magnitude.

This gives a free check on every case you solve. Compute $w_{net}$ two ways, once as $w_T - w_P$ and once as $q_A - q_R$. They must agree. The deck itself uses this check in Example 2, where it writes "Verification: $w_{net} = q_A - q_R = 3695.4 - 2331.7 = 1363.7$ kJ/kg" against the 1363.7 obtained from the work terms. Run that check on every case in your problem set; it catches a mis-set mass fraction immediately, because a wrong $y$ will unbalance the two routes.

### Slide 37: The ideal Rankine cycle on both diagrams

![[rankine_pv_ts_ideal.jpeg]]
*Deck 1, slide 37.*

> This cycle operates using a condensable working fluid (water/steam), so both diagrams must feature the vapor dome (saturation curve).
>
> **1–2: Isentropic Expansion (Turbine):** Superheated steam expands, doing work and dropping in pressure and temperature.
> - P–v: A curve dropping downwards and to the right.
> - T–s: A straight vertical line dropping downward, usually terminating just inside the vapor dome (high-quality mixture).
>
> **2–3: Isobaric Heat Rejection (Condenser):** The mixture is condensed back into a saturated liquid at constant pressure.
> - P–v: A horizontal line moving left, back to the specific volume of the saturated liquid.
> - T–s: A horizontal line moving left inside the vapor dome, terminating exactly on the saturated liquid line.
>
> **3–4: Isentropic Compression (Pump):** Liquid water is pumped from low condenser pressure to high boiler pressure.
> - P–v: A tiny, almost vertical line on the far left (liquids are incompressible, so $\Delta v$ is negligible).
> - T–s: A short vertical line moving up from the saturated liquid line.
>
> **4–1: Isobaric Heat Addition (Boiler):** Heat is added at constant pressure to turn liquid into superheated steam.
> - P–v: A horizontal line moving right, crossing through the vapor dome.
> - T–s: Follows the constant pressure line: rising up to the saturation temperature, moving horizontally across the dome (boiling), and then curving upward into the superheated region.

---

## 2.4 Source material: Deck 1, slides 51 to 56

### Slide 51: Definitions

> - **Simple Rankine Cycle:** The fundamental, idealized thermodynamic cycle that describes the operation of vapor power plants (like steam power plants).
> - **Working Fluid:** Typically water, which undergoes complete phase changes (liquid to vapor and back) to transfer energy.
> - **Closed-Loop System:** The same working fluid is continuously circulated through the four main components, meaning no mass crosses the overall system boundary.

### Slide 52: Cycle processes and schematic

> To accompany a standard block diagram (Boiler → Turbine → Condenser → Pump), the four ideal processes:
>
> - **Process 4-1 (Boiler / Steam Generator):** Isobaric heat addition. High-pressure subcooled liquid enters the boiler and is heated at constant pressure to become a saturated or superheated vapor.
> - **Process 1-2 (Turbine):** Isentropic expansion. The high-energy steam expands reversibly and adiabatically through the turbine, generating mechanical work and dropping in both temperature and pressure.
> - **Process 2-3 (Condenser):** Isobaric heat rejection. The low-pressure "wet" steam enters the condenser, where heat is removed at constant pressure until the fluid is completely condensed into a saturated liquid.
> - **Process 3-4 (Pump):** Isentropic compression. The saturated liquid is pumped reversibly and adiabatically back up to the high operating pressure of the boiler.

### Slide 53: Primary cycle energy and work equations

> (State 1 = Turbine Inlet, State 2 = Condenser Inlet, State 3 = Pump Inlet, State 4 = Boiler Inlet)

$$q_A = h_1 - h_4 \quad \text{[kJ/kg or Btu/lbm]}$$
$$w_T = h_1 - h_2$$
$$q_R = h_2 - h_3$$
$$w_P = h_4 - h_3$$
$$w_{net} = w_T - w_P = (h_1 - h_2) - (h_4 - h_3)$$
$$\eta_{th} = \frac{w_{net}}{q_A} = \frac{(h_1 - h_2) - (h_4 - h_3)}{h_1 - h_4}$$

### Slide 54: Performance analysis parameters

> **Back Work Ratio (BWR):** The fraction of turbine work consumed to power the feed pump. (Rankine cycles typically have a very low BWR, usually under 1–2 %.)
> $$BWR = \frac{w_P}{w_T}$$
>
> **Specific Steam Consumption (SSC):** The mass flow rate of steam required per unit of net power output.
> $$SSC = \frac{3600}{w_{net}}\ \text{[kg/kWh]} \qquad \text{or} \qquad \frac{2545}{w_{net}}\ \text{[lbm/hp·h]}$$
>
> **Work Ratio (WR):** The proportion of turbine work converted to net work output.
> $$WR = \frac{w_{net}}{w_T} = 1 - BWR$$
>
> **Heat Rate (HR):** The amount of heat input needed to produce a unit of net electrical output. It measures overall plant heat efficiency (lower is better).
> $$HR = \frac{3600}{\eta_{th}}\ \text{[kJ/kWh]} \qquad \text{or} \qquad \frac{3412}{\eta_{th}}\ \text{[Btu/kWh]}$$
>
> **Second Law Efficiency:** Compares the actual thermal efficiency to the theoretical maximum (Carnot) efficiency between the upper temperature ($T_H$) and lower temperature ($T_L$) reservoirs.
> $$\eta_{II} = \frac{\eta_{th}}{\eta_{Carnot}} = \frac{\eta_{th}}{1 - T_L/T_H}$$

Note that the specific steam consumption and the ideal steam rate are the same quantity computed the same way, $3600/w_{net}$. Deck 1 Example 4 asks for "ideal steam rate" and computes exactly this. In the heat rate formula, $\eta_{th}$ is used as a decimal fraction, so an efficiency of 0.32 gives a heat rate of 11,250 kJ/kWh.

### Slide 55: Supplementary equations

Reproduced in full on Day 1, section 1.8.

### Slide 56: Tracing the T–s diagram

> 1. **State 1:** Located at the top, typically outside to the right of the vapor dome (superheated) or exactly on the saturated vapor line.
> 2. **State 1 to 2:** A perfectly straight vertical line dropping downward into the two-phase region (wet mixture).
> 3. **State 2 to 3:** A horizontal line moving left across the two-phase region, terminating exactly on the saturated liquid line (State 3).
> 4. **State 3 to 4:** A very short, straight vertical line moving upward from the saturated liquid line into the subcooled liquid region. (Visually, states 3 and 4 are often very close together on a T–s diagram.)
> 5. **State 4 to 1:** Follows the constant-pressure isobar curve upward to the saturation temperature, travels horizontally across the dome (boiling), and curves upward into the superheated region to close the cycle back at State 1.

Draw this by hand for every case in your problem set before you compute anything. It takes two minutes and it is the cheapest available protection against putting a state on the wrong pressure line, which is the error that survives longest undetected.

---

## 2.5 Worked Example 1: simple Rankine, extracted in full

### Statement (Deck 1, slide 118)

> A turbine receives steam at 10.0 MPa, 600 °C and exhausts it at 0.2 MPa. Draw a schematic diagram and plot the condition of the steam in the T–S diagram. Also determine the following:
> a. Enthalpies at all points, kJ/kg
> b. $Q_A$ and $Q_R$, kcal/kg
> c. $W_P$ and $W_T$, Btu/lbm
> d. Net cycle work, lbf·ft/lbm
> e. First and second law efficiencies of the cycle, %

![[ex1_ts_schematic.jpeg]]
*Deck 1, slide 119.*

### State properties (slide 120)

**State 1: Turbine inlet.** $P_1 = 10.0$ MPa, $T_1 = 600$ °C. From superheated steam tables:
$$h_1 = 3625.8\ \text{kJ/kg}, \qquad s_1 = 6.9045\ \text{kJ/kg·K}$$

**State 2: Turbine outlet / condenser inlet.** $P_2 = 0.2$ MPa. Isentropic, so $s_2 = s_1 = 6.9045$ kJ/kg·K. From saturated steam tables at 0.2 MPa:
$$T_{sat} = 120.21\ \text{°C} = 393.36\ \text{K}$$
$$h_f = 504.70,\quad h_g = 2706.7,\quad h_{fg} = 2202.0\ \text{kJ/kg}$$
$$s_f = 1.5301,\quad s_g = 7.1271,\quad s_{fg} = 5.5970\ \text{kJ/kg·K}$$

Since $s_2 = 6.9045 < s_g = 7.1271$, the state is a wet mixture. Quality:
$$x_2 = \frac{s_2 - s_f}{s_{fg}} = \frac{6.9045 - 1.5301}{5.5970} = 0.9602$$
$$h_2 = h_f + x_2 h_{fg} = 504.70 + 0.9602 \times 2202.0 = 2619.1\ \text{kJ/kg}$$

**State 3: Condenser outlet / pump inlet.** $P_3 = 0.2$ MPa, saturated liquid, $x_3 = 0$.
$$h_3 = h_f = 504.70\ \text{kJ/kg}, \qquad v_3 = v_f = 0.001061\ \text{m³/kg}$$

**State 4: Pump outlet / boiler inlet.** $P_4 = 10.0$ MPa.
$$w_P = v_3(P_4 - P_3) = 0.001061 \times (10000 - 200) = 10.40\ \text{kJ/kg}$$
$$h_4 = h_3 + w_P = 504.70 + 10.40 = 515.10\ \text{kJ/kg}$$

### Calculations (slide 121)

**a. Enthalpies at all points**

| State | $h$ (kJ/kg) |
|---|---|
| 1 | 3625.8 |
| 2 | 2619.1 |
| 3 | 504.7 |
| 4 | 515.1 |

**b. Heat added and heat rejected** (1 kcal = 4.1868 kJ)

$$q_A = h_1 - h_4 = 3625.8 - 515.1 = 3110.7\ \text{kJ/kg} = \frac{3110.7}{4.1868} = \mathbf{743.0\ \text{kcal/kg}}$$
$$q_R = h_2 - h_3 = 2619.1 - 504.7 = 2114.4\ \text{kJ/kg} = \frac{2114.4}{4.1868} = \mathbf{505.0\ \text{kcal/kg}}$$

**c. Turbine work and pump work** (1 Btu/lbm = 2.326 kJ/kg)

$$w_T = h_1 - h_2 = 3625.8 - 2619.1 = 1006.7\ \text{kJ/kg} = \frac{1006.7}{2.326} = \mathbf{432.8\ \text{Btu/lbm}}$$
$$w_P = h_4 - h_3 = 10.40\ \text{kJ/kg} = \frac{10.40}{2.326} = \mathbf{4.47\ \text{Btu/lbm}}$$

**d. Net cycle work** (1 Btu = 778.17 lbf·ft)

$$w_{net} = w_T - w_P = 432.8 - 4.47 = 428.33\ \text{Btu/lbm}$$
$$w_{net} = 428.33 \times 778.17 = \mathbf{333{,}314\ \text{lbf·ft/lbm}}$$

*(The deck's bolded answer for this part did not survive PDF text extraction. The value above is the product recomputed; carrying full precision from the SI chain gives 333,308 lbf·ft/lbm, so report it to about four significant figures as $3.333 \times 10^5$ lbf·ft/lbm.)*

**e. First and second law efficiencies**

$$\eta_I = \frac{w_{net}}{q_A} = \frac{996.3\ \text{kJ/kg}}{3110.7\ \text{kJ/kg}} = \mathbf{32.03\ \%}$$

Carnot benchmark between $T_{max} = 600$ °C = 873.15 K and the condenser saturation temperature $T_{min} = 120.21$ °C = 393.36 K:

$$\eta_{Carnot} = 1 - \frac{393.36}{873.15} = 54.95\ \%$$
$$\eta_{II} = \frac{32.03\ \%}{54.95\ \%} = \mathbf{58.29\ \%}$$

### Notes on this solution

**The 996.3 in part (e).** That is $w_{net}$ back in SI: $1006.7 - 10.40 = 996.3$ kJ/kg. The deck switched units in part (d) for the answer and then switched back for part (e). Both are consistent; just be careful not to divide a Btu/lbm work by a kJ/kg heat.

**Cross-check with the golden rule.** $q_A - q_R = 3110.7 - 2114.4 = 996.3$ kJ/kg, which matches $w_T - w_P$ exactly. Good.

**On the exhaust quality.** $x_2 = 0.9602$, so the exhaust carries about 4 % moisture. That is acceptable; the usual design limit quoted for turbine blade erosion is roughly 10 % moisture, meaning $x \geq 0.90$ at exhaust. Compare this to what happens in Example 3, where dropping the condenser to 10 kPa without reheat pushes the exhaust to $x = 0.804$, which is 20 % moisture and unacceptable in a real machine. That contrast is the entire motivation for Day 3.

**On the condenser pressure.** Note that this problem exhausts at 0.2 MPa, which is above atmospheric. A real utility condenser runs at 5 to 15 kPa. Raising the condenser pressure here is what keeps the exhaust dry, and it is also why the efficiency is only 32 %.

---

## 2.6 Self-check for Day 2

Before moving to Day 3, you should be able to answer these without the notes open.

1. Which two of the four processes are isentropic, and what does that give you computationally?
		Work input and output are isentropic. Entropy on both ends of the state are equal
2. Which two are isobaric, and which one of those two is also isothermal? Why is the other one not?
3. If you are told $q_A$, $q_R$ and $w_P$, can you get $\eta_{th}$ without knowing any enthalpy? Write the expression.
4. State 4 is subcooled liquid at boiler pressure. Why do you never look it up in a compressed liquid table in this assignment?
5. The back work ratio in Example 1 is $10.40/1006.7 \approx 1.0\ \%$. In a gas turbine it is typically 40 to 60 %. What is the physical difference that produces that gap?
6. Sketch the T–s diagram from memory and mark which area represents $q_A$, which represents $q_R$, and which represents $w_{net}$.

---

# Day 3: Reheat, and the Open Feedwater Heater

## 3.1 What this day is for

Two modifications, and one idea that is harder than either of them.

The modifications are reheat and regeneration. Reheat takes the steam out of the turbine partway down, sends it back through a second bank of boiler tubes, and returns it hot to finish expanding. Regeneration bleeds a fraction of the steam out of the turbine and uses it to warm the feedwater before it reaches the boiler.

The hard idea is the mass fraction. Up to now, one kilogram entered every component and one kilogram left. From this point on, different components see different masses, and the whole of the bookkeeping in Days 4 and 5 consists of keeping track of which. If the mass-fraction reasoning does not click today, everything after it will feel like memorising formulas.

---

## 3.2 Reheat: what problem it solves

Return to the observation at the end of Day 2. Efficiency improves when you raise the boiler pressure or lower the condenser pressure, because both widen the temperature range the cycle works across. But both moves push the turbine exit further into the wet region.

The mechanism is visible on the T–s diagram. The expansion is a vertical line. Raising the starting pressure moves state 1 to the left along the top; lowering the exhaust pressure extends the line further down. Either way the line ends deeper inside the dome, at lower quality.

Wet steam in a turbine is a mechanical problem, not a thermodynamic one. Water droplets travelling at blade-tip speeds erode the trailing edges of the low-pressure blades, and moisture also depresses stage efficiency. The usual working limit is about 10 % moisture at exhaust, so $x \geq 0.90$.

Reheat resolves the conflict by interrupting the expansion. The steam is expanded partway, then reheated at constant pressure back to a high temperature, then expanded the rest of the way. Because the second expansion starts much further to the right on the T–s diagram, it ends at higher quality even though it ends at the same condenser pressure.

There is a secondary effect on efficiency, and the deck is careful to call it secondary. Reheat adds heat at a lower average temperature than the primary superheat does, so its effect on thermal efficiency is modest and depends on the reheat pressure chosen. Choosing the reheat pressure too low actually reduces efficiency. The reliable gain from reheat is dryness at exhaust and additional net work.

![[reheat_schematic.jpeg]]
*Deck 1, slide 58.*

![[reheat_ts.jpeg]]
*Deck 1, slide 58.*

---

## 3.3 Regeneration: what problem it solves

A different defect, visible on the same diagram. Feedwater leaves the pump as subcooled liquid, well below saturation temperature. The boiler therefore has to spend the first part of its duty raising that water from, say, 46 °C to 342 °C before any boiling starts. All of that heat is added at temperatures far below the peak, which drags the average heat-addition temperature down.

Carnot's result says the efficiency of any cycle is governed by the average temperature at which heat enters relative to the average temperature at which it leaves. Low-temperature heat addition is therefore the thing to eliminate.

Regeneration eliminates it by transferring the job to steam already inside the cycle. A fraction of steam is bled from an intermediate turbine stage, where it has already produced work, and used to warm the feedwater. The boiler then receives water that is already hot, and its heat-addition duty starts at a higher temperature.

The apparent paradox is that you are removing steam from the turbine, which reduces work output. The resolution is in the ratio. You lose work, but you lose proportionally more heat input, so the ratio $w_{net}/q_A$ rises. Regeneration always reduces net work per kilogram of boiler steam, and always raises efficiency, and modern plants use six to eight stages of it.

![[regenerative_schematic.jpeg]]
*Deck 1, slide 59.*

![[regenerative_ts.jpeg]]
*Deck 1, slide 59.*

---

## 3.4 The mass fraction, derived rather than quoted

This is the section to slow down on.

**Set the basis.** Everything is per kilogram of steam leaving the boiler. So 1 kg passes through the boiler and enters the turbine at state 1.

**Split at the extraction point.** At the bleed point, a fraction $y$ is drawn off and sent to the feedwater heater. The remainder, $(1 - y)$, stays in the turbine and continues expanding. From the bleed point down to the condenser, every component sees $(1 - y)$ kg, not 1 kg. That includes the lower turbine stages, the condenser, and the condensate pump.

**Rejoin at the heater.** The bled steam and the pumped condensate meet in the open feedwater heater and mix. The heater receives $y$ kg of steam plus $(1 - y)$ kg of liquid and discharges $y + (1 - y) = 1$ kg. Full flow is restored, which is exactly what has to happen for the boiler to receive its 1 kg again.

**Now the energy balance.** The heater is adiabatic, does no work, and operates at steady state. So the enthalpy entering equals the enthalpy leaving:

$$y\,h_{bled} + (1-y)\,h_{liquid\ in} = 1 \cdot h_{out}$$

Expand and collect $y$:

$$y\,h_{bled} + h_{liquid\ in} - y\,h_{liquid\ in} = h_{out}$$
$$y\,(h_{bled} - h_{liquid\ in}) = h_{out} - h_{liquid\ in}$$
$$\boxed{\ y = \frac{h_{out} - h_{liquid\ in}}{h_{bled} - h_{liquid\ in}}\ }$$

That is the whole thing. Every mass-fraction formula on Days 4 and 5 is this same balance applied to a different heater, with different labels, and sometimes with a coefficient in front because the flow arriving at that heater is not 1 kg.

**Reading the result.** The numerator is the enthalpy rise the feedwater actually needs. The denominator is the enthalpy each kilogram of bled steam is able to deliver. The fraction is therefore "how much steam do I need to supply the required heating," which is what a mass fraction ought to mean.

**The requirement that the pressures match.** An open heater is a direct-contact mixing chamber. Two streams cannot mix unless they are at the same pressure, so the bleed pressure, the condensate pump discharge pressure, and the heater outlet pressure are all one pressure. This is why every open heater forces an extra pump into the layout: the mixture leaves at the intermediate heater pressure and something has to take it the rest of the way to the boiler. Count the heaters, and you know the number of pumps: $n$ open heaters means $n + 1$ pumps.

**The heater outlet condition.** The ideal-cycle convention is that the mixture leaves as saturated liquid at the heater pressure, so $h_{out} = h_f$ at that pressure. That is Move 3 from Day 1, and it is the single lookup that makes the whole balance solvable.

**A sanity check on $y$.** It must come out between 0 and 1, and in practice for a single heater it usually lands between 0.1 and 0.3. If it comes out negative, the heater outlet enthalpy you used is below the pump discharge enthalpy, which means you have the wrong state. If it comes out greater than 1, you are asking for more steam than the boiler produces, which usually means the bleed enthalpy and the outlet enthalpy have been swapped.

![[ofwh_detail.jpeg]]
*Deck 1, slide 60.*

---

## 3.5 Source material: Deck 1, slides 57 to 64

### Slide 57: Overview of configurations

> While the simple Rankine cycle works in theory, modern power plants require higher thermal efficiencies and must protect their mechanical equipment. The two primary ways to improve the cycle are by modifying how heat is added (Reheat) and how the feedwater is preheated before entering the boiler (Regeneration).
>
> Configurations of Rankine cycle available in the computer program of this work: (1) Basic Rankine Cycle, (2) Regenerative Rankine Cycle; (3) Rankine Cycle with Reheating; (4) Rankine Cycle with Reheating and Regeneration on the Low-Pressure Turbine; (5) Rankine Cycle with Reheating and Regeneration on the High-Pressure Turbine; (6) Rankine Cycle with Reheating and Regeneration on both turbines.

That list of six is worth noting, because configurations (4), (5) and (6) correspond directly to Cases 3, 1 and 2/4 respectively in the reheat-regenerative treatment on Day 5. The distinction between them is only where the extraction is taken relative to the reheater.

### Slide 58: Reheat Rankine cycle

> **Definition:** Instead of a single continuous expansion, the steam is expanded partially in a High-Pressure (HP) turbine. It is then routed back to the boiler, reheated at constant pressure to a high temperature, and sent to a Low-Pressure (LP) turbine to finish expanding.
>
> **Primary Purpose:** To increase the steam quality (x) at the turbine exit. If steam expands too far in a single stage, it becomes too "wet" (high moisture content), and water droplets will cause severe erosion to the turbine blades.
>
> **Secondary Purpose:** It increases the net work output and generally increases the thermal efficiency of the cycle.

With 1 = HP inlet, 2 = HP exit, 3 = LP inlet, 4 = LP exit, 5 = condenser exit, 6 = pump exit:

$$q_A = \underbrace{(h_1 - h_6)}_{\text{primary boiler}} + \underbrace{(h_3 - h_2)}_{\text{reheat section}}$$
$$w_T = \underbrace{(h_1 - h_2)}_{\text{HP work}} + \underbrace{(h_3 - h_4)}_{\text{LP work}}$$
$$\eta_{th} = \frac{w_T - w_P}{q_A} = \frac{[(h_1 - h_2) + (h_3 - h_4)] - (h_6 - h_5)}{(h_1 - h_6) + (h_3 - h_2)}$$

### Slide 59: Regenerative Rankine cycle

> **Definition:** The process of extracting (or "bleeding") a fraction of the steam from intermediate stages of the turbine and using it to heat the liquid water (feedwater) leaving the pump before it enters the boiler.
>
> **Primary Purpose:** To increase the cycle's thermal efficiency. By preheating the feedwater, the average temperature at which heat is added in the boiler is raised, bringing the cycle closer to the ideal Carnot efficiency.
>
> **Mass Fraction (y):** In cycle analysis, you must track the extracted mass. If y is the fraction of steam extracted, then (1 − y) is the remaining fraction that continues through the turbine to the condenser.
>
> $$\text{Extracted steam} = y, \qquad \text{Condenser steam} = (1 - y)$$

### Slide 60: Open feedwater heater

> Regeneration is physically accomplished using feedwater heaters. You must understand the difference in how they mix fluids and manage pressure.
>
> **1. Open Feedwater Heater (OFWH):**
> - **Operation:** A direct-contact mixing chamber. The extracted steam and the subcooled feedwater are mixed together directly.
> - **Requirement:** Both fluid streams entering the OFWH must be at the exact same pressure. The mixture ideally leaves as a saturated liquid at that pressure.
> - **Pros/Cons:** Very simple, inexpensive, and offers excellent heat transfer. However, because the pressure is intermediate, an additional feedwater pump is required immediately after every OFWH to boost the liquid up to boiler pressure.
> - **Energy Balance:**
> $$\sum \dot m_i h_i = \sum \dot m_e h_e$$

The deaerator in a real plant is an open feedwater heater. Deck 2, slide 23, makes the connection explicitly: heating the feedwater to exactly its boiling point drives dissolved oxygen and carbon dioxide out of solution, so the same component does regenerative heating and corrosion protection at once. That is why the deaerator sits at a specific intermediate pressure in a real heater train rather than wherever is thermodynamically optimal.

### Slide 62: Reheat and regeneration combined

![[reheat_regen_ts.jpeg]]
*Deck 1, slide 62.*

> **Definition:** Modern, large-scale utility power plants utilize both reheat and multiple stages of regeneration simultaneously to maximize efficiency and equipment lifespan.
>
> **Dual Advantage:** Combines reheating (to eliminate low-pressure turbine blade erosion and boost work output) with regeneration (to increase the average heat-addition temperature and overall thermal efficiency).
>
> **Industrial Standard:** Used in virtually all modern, large-scale fossil-fuel and nuclear power plants.
>
> **Net work equation (one extraction $y$, one reheat):**
> $$w_{net} = \left[(h_1 - h_2) + (1-y)(h_3 - h_4)\right] - \left[y\,w_{P2} + (1-y)\,w_{P1}\right]$$

### Slide 63: Mass flow breakdown

> - **HP Turbine and Boiler (1 to 2, and 8 to 1):** 1 kg
> - **Extracted Steam to OFWH (2 to 7):** $y$ kg
> - **Reheater, LP Turbine, Condenser, LP Pump (2 → 3 → 4 → 5 → 6):** $(1 - y)$ kg
> - **OFWH Outlet and HP Pump (7 to 8):** $y + (1 - y) = 1$ kg

### Slide 64: Extraction mass fraction

> Derived from an energy balance across the Open Feedwater Heater (mixing State 2 and State 6 to form State 7):
> $$y\,h_2 + (1-y)\,h_6 = 1 \cdot h_7 \quad\Longrightarrow\quad y = \frac{h_7 - h_6}{h_2 - h_6}$$

---

## 3.6 Worked Example 2: ideal reheat cycle, extracted in full

### Statement (Deck 1, slide 122)

> In an ideal reheat cycle, steam is generated at 6.30 MPa, 450 °C and partially expands to 0.84 MPa. At this point, the steam is withdrawn and passed through a reheater. It enters the turbine at 0.84 MPa and 480 °C. Complete expansion now occurs to the condenser pressure of 0.02 MPa. Find the following:
> a. Enthalpies
> b. Total heat added and rejected
> c. Total turbine work and pump work
> d. Net cycle work
> e. First and second law efficiency

![[ex2_ts_schematic.jpeg]]
*Deck 1, slide 123.*

### State properties (slide 124)

**State 1: HP turbine inlet.** $P_1 = 6.30$ MPa, $T_1 = 450$ °C. From superheated steam tables:
$$h_1 = 3296.8\ \text{kJ/kg}, \qquad s_1 = 6.7022\ \text{kJ/kg·K}$$

**State 2: HP turbine exit / reheater inlet.** $P_2 = 0.84$ MPa, $s_2 = s_1 = 6.7022$ kJ/kg·K.

At 0.84 MPa, $s_g = 6.6575$ kJ/kg·K. Since $s_2 > s_g$, **the steam at state 2 is superheated vapour**, at approximately 177.8 °C. From the superheated tables (or interpolation near saturation):
$$h_2 = 2781.9\ \text{kJ/kg}$$

**State 3: LP turbine inlet (reheated).** $P_3 = 0.84$ MPa, $T_3 = 480$ °C:
$$h_3 = 3438.3\ \text{kJ/kg}, \qquad s_3 = 7.8286\ \text{kJ/kg·K}$$

**State 4: LP turbine exit / condenser inlet.** $P_4 = 0.02$ MPa (20 kPa), $s_4 = s_3 = 7.8286$ kJ/kg·K.

At 20 kPa: $T_{sat} = 60.06$ °C = 333.21 K, $s_f = 0.8320$, $s_{fg} = 7.0765$ kJ/kg·K, $h_f = 251.40$, $h_{fg} = 2358.3$ kJ/kg.

$$x_4 = \frac{7.8286 - 0.8320}{7.0765} = 0.9887\ (98.87\ \%)$$
$$h_4 = 251.40 + 0.9887 \times 2358.3 = 2583.1\ \text{kJ/kg}$$

**State 5: Condenser exit / pump inlet.** $P_5 = 0.02$ MPa, saturated liquid:
$$h_5 = h_f = 251.4\ \text{kJ/kg}, \qquad v_5 = v_f = 0.001017\ \text{m³/kg}$$

**State 6: Boiler inlet (pump exit).** $P_6 = 6.30$ MPa:
$$w_P = v_5(P_6 - P_5) = 0.001017 \times (6300 - 20) = 6.39\ \text{kJ/kg}$$
$$h_6 = 251.40 + 6.39 = 257.8\ \text{kJ/kg}$$

### Calculations (slide 125)

**a. Enthalpies**

| State | $h$ (kJ/kg) |
|---|---|
| 1 | 3296.8 |
| 2 | 2781.9 |
| 3 | 3438.3 |
| 4 | 2583.1 |
| 5 | 251.4 |
| 6 | 257.8 |

**b. Total heat added and rejected**

$$q_A = q_{boiler} + q_{reheat} = (h_1 - h_6) + (h_3 - h_2)$$
$$q_A = (3296.8 - 257.8) + (3438.3 - 2781.9) = 3039.0 + 656.4 = \mathbf{3695.4\ \text{kJ/kg}}$$
$$q_R = h_4 - h_5 = 2583.1 - 251.4 = \mathbf{2331.7\ \text{kJ/kg}}$$

**c. Total turbine work and pump work**

$$w_{T1} = h_1 - h_2 = 3296.8 - 2781.9 = 514.9\ \text{kJ/kg}$$
$$w_{T2} = h_3 - h_4 = 3438.3 - 2583.1 = 855.2\ \text{kJ/kg}$$
$$w_T = 514.9 + 855.2 = \mathbf{1370.1\ \text{kJ/kg}}$$
$$w_P = \mathbf{6.39\ \text{kJ/kg}}$$

**d. Net cycle work**

$$w_{net} = 1370.1 - 6.39 = \mathbf{1363.7\ \text{kJ/kg}}$$

Verification via the golden rule: $q_A - q_R = 3695.4 - 2331.7 = 1363.7$ kJ/kg. Agreement.

**e. First and second law efficiencies**

$$\eta_I = \frac{1363.7}{3695.4} = \mathbf{36.90\ \%}$$

With $T_{max} = T_3 = 480$ °C = 753.15 K and $T_{min} = T_{sat}$ at 0.02 MPa = 60.06 °C = 333.21 K:

$$\eta_{Carnot} = 1 - \frac{333.21}{753.15} = 55.76\ \%$$
$$\eta_{II} = \frac{36.90}{55.76} = \mathbf{66.18\ \%}$$

### Notes on this solution

**The state 2 branch is the teaching point.** This is the case where the quality formula does not apply. If you had assumed a wet mixture at 0.84 MPa and computed $x_2 = (6.7022 - 2.0946)/4.5629 \approx 1.01$, the answer above 1 would have been the warning. The deck instead checks $s$ against $s_g$ first, which is the discipline to copy.

**Note the LP turbine work.** After reheating, the LP stage produces 855.2 kJ/kg against the HP stage's 514.9. Most of the work in a reheat cycle comes out after the reheater.

**Note the exhaust quality.** $x_4 = 0.9887$, so under 2 % moisture at exhaust despite the condenser sitting at 20 kPa. Compare with Example 3, where a 10 kPa condenser without reheat gives $x = 0.804$. That single comparison is the case for reheat.

**On the choice of $T_{max}$ for the Carnot benchmark.** The deck uses $T_3 = 480$ °C, the reheat exit, not $T_1 = 450$ °C. That is the correct choice here because 480 °C really is the highest temperature the cycle reaches. Check which is higher in your own cases before assuming it is the main steam temperature.

---

## 3.7 Worked Example 3: one open feedwater heater, extracted in full

### Statement (Deck 1, slide 126)

> A Rankine steam power plant operates with one steam bleed for feedwater heating. Steam enters the turbine at 15 MPa and 600 °C. It is condensed at a pressure of 10 kPa. Steam bled out from the turbine at a pressure of 1.2 MPa for feedwater heating then the rest is routed through the condenser. Draw the T–S diagram and schematic diagram. Find the following:
> a. Enthalpy at all points
> b. Mass of steam bled, $m$
> c. $q_A$ and $q_R$
> d. $w_T$, $w_P$, Work Ratio
> e. $\eta_{th}$ and $\eta_{II}$

![[ex3_ts_schematic.jpeg]]
*Deck 1, slide 127.*

### State properties (slide 128)

**State 1: Turbine inlet.** $P_1 = 15.0$ MPa, $T_1 = 600$ °C:
$$h_1 = 3583.1\ \text{kJ/kg}, \qquad s_1 = 6.6796\ \text{kJ/kg·K}$$

**State 2: Steam bleed point (extraction).** $P_2 = 1.2$ MPa, $s_2 = s_1 = 6.6796$ kJ/kg·K.

At 1.2 MPa, $s_g = 6.5217$ kJ/kg·K. Since $s_2 > s_g$, state 2 is superheated, at approximately 213 °C. Interpolating in the superheated table at 1.2 MPa:
$$h_2 = 2844.8\ \text{kJ/kg}$$

**State 3: Condenser inlet.** $P_3 = 10$ kPa, $s_3 = s_1 = 6.6796$ kJ/kg·K.

At 10 kPa: $T_{sat} = 45.81$ °C = 318.96 K, $s_f = 0.6492$, $s_{fg} = 7.4996$ kJ/kg·K, $h_f = 191.81$, $h_{fg} = 2392.1$ kJ/kg.

$$x_3 = \frac{6.6796 - 0.6492}{7.4996} = 0.8041$$
$$h_3 = 191.81 + 0.8041 \times 2392.1 = 2115.3\ \text{kJ/kg}$$

**State 4: Condenser outlet / LP pump inlet.** $P_4 = 10$ kPa, saturated liquid:
$$h_4 = h_f = 191.8\ \text{kJ/kg}, \qquad v_4 = v_f = 0.001010\ \text{m³/kg}$$

**State 5: OFWH inlet (LP pump outlet).** $P_5 = 1.2$ MPa:
$$w_{P1} = v_4(P_5 - P_4) = 0.001010 \times (1200 - 10) = 1.20\ \text{kJ/kg}$$
$$h_5 = 191.81 + 1.20 = 193.0\ \text{kJ/kg}$$

**State 6: OFWH outlet / HP pump inlet.** $P_6 = 1.2$ MPa, saturated liquid:
$$h_6 = h_f = 798.3\ \text{kJ/kg}, \qquad v_6 = v_f = 0.001138\ \text{m³/kg}$$

**State 7: Boiler inlet (HP pump outlet).** $P_7 = 15.0$ MPa:
$$w_{P2} = v_6(P_7 - P_6) = 0.001138 \times (15000 - 1200) = 15.70\ \text{kJ/kg}$$
$$h_7 = 798.33 + 15.70 = 814.0\ \text{kJ/kg}$$

### Calculations (slides 129–130)

**a. Enthalpies at all points**

| State | $h$ (kJ/kg) | Mass fraction through it |
|---|---|---|
| 1 | 3583.1 | 1 |
| 2 | 2844.8 | 1 arriving, $m$ bled |
| 3 | 2115.3 | $(1-m)$ |
| 4 | 191.8 | $(1-m)$ |
| 5 | 193.0 | $(1-m)$ |
| 6 | 798.3 | 1 |
| 7 | 814.0 | 1 |

**b. Mass of steam bled**

Energy balance on the open feedwater heater:
$$m\,h_2 + (1-m)\,h_5 = 1 \cdot h_6$$
$$m\,(h_2 - h_5) = h_6 - h_5 \quad\Longrightarrow\quad m = \frac{h_6 - h_5}{h_2 - h_5}$$
$$m = \frac{798.33 - 193.01}{2844.83 - 193.01} = \frac{605.32}{2651.82} = \mathbf{0.2283\ \text{kg per kg of boiler steam}}$$

**c. Heat added and heat rejected**

$$q_A = h_1 - h_7 = 3583.1 - 814.0 = \mathbf{2769.1\ \text{kJ/kg}}$$
$$q_R = (1-m)(h_3 - h_4) = (1 - 0.2283)(2115.3 - 191.8) = 0.7717 \times 1923.5 = \mathbf{1484.5\ \text{kJ/kg}}$$

**d. Turbine work, pump work, and work ratio**

$$w_T = (h_1 - h_2) + (1-m)(h_2 - h_3)$$
$$w_T = (3583.1 - 2844.8) + 0.7717\,(2844.8 - 2115.3) = 738.3 + 562.98 = \mathbf{1301.3\ \text{kJ/kg}}$$
$$w_P = (1-m)\,w_{P1} + w_{P2} = 0.7717 \times 1.20 + 15.70 = 0.93 + 15.70 = \mathbf{16.63\ \text{kJ/kg}}$$
$$w_{net} = 1301.28 - 16.63 = 1284.65\ \text{kJ/kg}$$
$$WR = \frac{w_{net}}{w_T} = \frac{1284.65}{1301.28} = \mathbf{0.9872\ (98.72\ \%)}$$

**e. Thermal and second law efficiencies**

$$\eta_{th} = \frac{1284.65}{2769.07} = \mathbf{46.39\ \%}$$

With $T_{max} = 600$ °C = 873.15 K and $T_{min} = T_{sat}$ at 10 kPa = 45.81 °C = 318.96 K:

$$\eta_{Carnot} = 1 - \frac{318.96}{873.15} = 63.47\ \%$$
$$\eta_{II} = \frac{46.39}{63.47} = \mathbf{73.09\ \%}$$

### Notes on this solution

**Where the mass fractions appear, and where they do not.** Look carefully at part (d):

- $(h_1 - h_2)$ carries **no** coefficient. The full 1 kg passes through the upper turbine stage before anything is bled off.
- $(h_2 - h_3)$ carries $(1-m)$. Only the unbled remainder expands through the lower stage.
- $w_{P1}$ carries $(1-m)$. The condensate pump only handles what came out of the condenser.
- $w_{P2}$ carries **no** coefficient. Full flow has been restored by the heater, so the main feed pump handles 1 kg.
- $q_A = h_1 - h_7$ carries **no** coefficient, for the same reason.
- $q_R$ carries $(1-m)$. Only the unbled steam reaches the condenser.

Getting a coefficient wrong here is the most common way to fail one of these cases, and the golden-rule check catches it: $q_A - q_R = 2769.07 - 1484.47 = 1284.60$, against $w_T - w_P = 1284.65$. The small residual is rounding.

**Compare with a simple cycle at the same conditions.** At 15 MPa, 600 °C, 10 kPa with no bleed, the thermal efficiency would be roughly 45 % and the exhaust quality about 0.804. The single open heater raises efficiency to 46.39 %. Modest per stage, which is precisely why real plants stack six to eight of them.

**The exhaust quality is still unacceptable.** $x_3 = 0.804$ means 20 % moisture. This cycle has regeneration but no reheat, and regeneration does nothing for exhaust dryness. That is the reason both modifications appear together in every one of the Day 5 cases.

---

## 3.8 Worked Example 4: reheat plus one open feedwater heater, extracted in full

### Statement (Deck 1, slide 131)

> Steam at 5 MPa and 365 °C enters a turbine and expands until it becomes saturated. The steam is withdrawn and reheated to 330 °C and 1.25 MPa. After expansion in the turbine to 130 °C, $m_1$ kg is extracted for feedwater heating. The remaining steam expands to the condenser pressure at 0.016 MPa. For 1 kg of steam, find
> a. $w_{net}$
> b. $\eta_{th}$
> c. $\eta_{II}$
> d. ideal steam rate

![[ex4_ts_schematic.jpeg]]
*Deck 1, slide 132.*

### State properties (slides 133–134)

**State 1: Boiler exit / main turbine inlet.** $P_1 = 5.0$ MPa, $T_1 = 365$ °C:
$$h_1 = 3111.05\ \text{kJ/kg}, \qquad s_1 = 6.6002\ \text{kJ/kg·K}$$

**State 2: HP turbine exit / reheater inlet.** $P_2 = 1.25$ MPa, saturated vapour ($x_2 = 1.0$):
$$h_2 = h_g = 2784.80\ \text{kJ/kg}$$

**State 3: Reheater exit / LP turbine inlet.** $P_3 = 1.25$ MPa, $T_3 = 330$ °C:
$$h_3 = 3111.24\ \text{kJ/kg}, \qquad s_3 = 7.1371\ \text{kJ/kg·K}$$

**State 4: Extraction (bleed) point for feedwater heating.** $T_4 = 130$ °C, and the expansion from state 3 is isentropic so $s_4 = s_3 = 7.1371$ kJ/kg·K:
$$h_4 = 2725.2\ \text{kJ/kg}$$

**State 5: LP turbine exit / condenser inlet.** $P_5 = 0.016$ MPa (16 kPa), $s_5 = s_3 = 7.1371$ kJ/kg·K.

At 16 kPa: $T_{sat} = 55.32$ °C = 328.47 K, $s_f = 0.7720$, $s_{fg} = 7.2140$ kJ/kg·K, $h_f = 231.56$, $h_{fg} = 2369.80$ kJ/kg.

$$x_5 = \frac{7.1371 - 0.7720}{7.2140} = 0.8823$$
$$h_5 = 231.56 + 0.8823 \times 2369.80 = 2322.50\ \text{kJ/kg}$$

**State 6: Condenser exit / LP pump inlet.** $P_6 = 0.016$ MPa, saturated liquid:
$$h_6 = h_f = 231.56\ \text{kJ/kg}, \qquad v_6 = v_f = 0.0010147\ \text{m³/kg}$$

**State 7: LP pump exit / feedwater heater inlet.** $P_7 = 0.2701$ MPa (270.1 kPa, which is $P_{sat}$ at 130 °C):
$$w_{P1} = 0.0010147 \times (270.1 - 16.0) = 0.26\ \text{kJ/kg}$$
$$h_7 = 231.56 + 0.26 = 231.82\ \text{kJ/kg}$$

**State 8: Feedwater heater exit / HP pump inlet.** $P_8 = 0.2701$ MPa, saturated liquid at 130 °C:
$$h_8 = h_f = 546.30\ \text{kJ/kg}, \qquad v_8 = v_f = 0.001070\ \text{m³/kg}$$

**State 9: HP pump exit / boiler inlet.** $P_9 = 5.0$ MPa:
$$w_{P2} = 0.001070 \times (5000.0 - 270.1) = 5.06\ \text{kJ/kg}$$
$$h_9 = 546.30 + 5.06 = 551.36\ \text{kJ/kg}$$

### Calculations (slide 135)

**Extraction mass fraction**

$$m_1 h_4 + (1 - m_1) h_7 = 1 \cdot h_8 \quad\Longrightarrow\quad m_1 = \frac{h_8 - h_7}{h_4 - h_7}$$
$$m_1 = \frac{546.30 - 231.82}{2725.20 - 231.82} = \frac{314.48}{2493.38} = \mathbf{0.1261\ \text{kg/kg steam}}$$

**Total turbine work**

$$w_T = (h_1 - h_2) + (h_3 - h_4) + (1 - m_1)(h_4 - h_5)$$
$$w_T = (3111.05 - 2784.80) + (3111.24 - 2725.20) + (1 - 0.1261)(2725.20 - 2322.50)$$
$$w_T = 326.25 + 386.04 + 0.8739 \times 402.70 = 326.25 + 386.04 + 351.92 = \mathbf{1064.21\ \text{kJ/kg}}$$

**Total pump work**

$$w_P = (1 - m_1)\,w_{P1} + w_{P2} = 0.8739 \times 0.26 + 5.06 = \mathbf{5.29\ \text{kJ/kg}}$$

**Total heat added**

$$q_A = (h_1 - h_9) + (h_3 - h_2) = (3111.05 - 551.36) + (3111.24 - 2784.80)$$
$$q_A = 2559.69 + 326.44 = \mathbf{2886.13\ \text{kJ/kg}}$$

**a. Net cycle work**
$$w_{net} = 1064.21 - 5.29 = \mathbf{1058.92\ \text{kJ/kg}}$$

**b. Thermal efficiency**
$$\eta_{th} = \frac{1058.92}{2886.13} = \mathbf{36.69\ \%}$$

**c. Second law efficiency**, using $T_{max} = T_1 = 365$ °C = 638.15 K and $T_{min} = T_{sat}$ at 16 kPa = 55.32 °C = 328.47 K:
$$\eta_{Carnot} = 1 - \frac{328.47}{638.15} = 48.53\ \%$$
$$\eta_{II} = \frac{36.69}{48.53} = \mathbf{75.60\ \%}$$

**d. Ideal steam rate**
$$ISR = \frac{3600}{w_{net}} = \frac{3600}{1058.92} = \mathbf{3.400\ \text{kg/kWh}}$$

### Notes on this solution

**This is the closest of the four examples to your problem set.** It has a reheater and a post-reheat extraction feeding one open heater, which is structurally the layout of Case 4 with one extraction removed. Study the mass-fraction placement here carefully:

- $(h_1 - h_2)$: no coefficient, 1 kg through the HP stage.
- $(h_3 - h_4)$: no coefficient, because the extraction happens **at** state 4, not before it. The full 1 kg passes through the reheater and the upper LP stage.
- $(h_4 - h_5)$: carries $(1 - m_1)$.
- $q_{reheat} = (h_3 - h_2)$: no coefficient, since nothing was bled before the reheater in this problem.

Contrast that last point with Case 1 on Day 5, where the extraction **is** taken before the reheater and the reheat term therefore carries $(1 - m)$. Which side of the reheater the extraction sits on is the single distinction that separates the six problem-set cases from one another.

**Two honest flags on this problem.**

*First, the state 2 specification is not strictly self-consistent.* The problem says the steam "expands until it becomes saturated," and the solution then places state 2 at 1.25 MPa as saturated vapour. But an isentropic expansion from state 1 with $s_1 = 6.6002$ kJ/kg·K reaches the saturated vapour line at a pressure somewhat below 1.25 MPa, since $s_g$ at 1.25 MPa is roughly 6.52 kJ/kg·K. The deck resolves this by reading state 2 as $h_g$ at 1.25 MPa and moving on. Worth knowing you are working with a slightly idealised state rather than a strictly isentropic one; if you meet the same wording in your problem set, follow the deck's convention but say what you assumed.

*Second, state 4 is very slightly superheated, not saturated.* At 130 °C, $s_g \approx 7.03$ kJ/kg·K, and the entropy carried down from state 3 is 7.1371, so state 4 sits just outside the dome. The quoted $h_4 = 2725.2$ kJ/kg is consistent with that, being a little above $h_g$ at 130 °C. The extraction pressure of 270.1 kPa is $P_{sat}$ at 130 °C, which is what lets the open heater discharge saturated liquid at exactly 130 °C.

**Cross-check.** $q_R = (1 - m_1)(h_5 - h_6) = 0.8739 \times (2322.50 - 231.56) = 1827.3$ kJ/kg. Then $q_A - q_R = 2886.13 - 1827.3 = 1058.8$ kJ/kg, against $w_{net} = 1058.92$. Agreement to rounding.

---

## 3.9 Self-check for Day 3

1. Write the OFWH energy balance from scratch and solve it for $y$. Do not look it up.
2. In Example 3, why does $(h_1 - h_2)$ have no mass-fraction coefficient while $(h_2 - h_3)$ has $(1-m)$?
3. Why does every open feedwater heater force an additional pump into the layout?
4. Reheat is described as having a primary and a secondary purpose. Which is which, and why is the efficiency benefit the secondary one?
5. Regeneration reduces net work per kilogram but raises efficiency. Explain in one sentence why those are consistent.
6. If an extraction is taken upstream of the reheater, what coefficient does the reheat heat term carry? What if it is taken downstream?

---

# Day 4: Closed Feedwater Heaters

## 4.1 What this day is for

The open heater of Day 3 mixes two streams, which forces both to the same pressure and forces a pump after every heater. The closed heater avoids that by keeping the streams separated in a shell-and-tube exchanger, so the feedwater can stay at full boiler pressure through the whole heater train while the shell side sits at whatever pressure the extraction happens to be.

That separation creates a new problem. The extracted steam condenses on the shell side and has to go somewhere, and wherever it goes it is at extraction pressure while the feedwater line is at boiler pressure. There are exactly two answers, and they are your problem-set Cases 5 and 6:

- **Drains cascaded backward.** Throttle the drain down to a lower-pressure destination, either the next heater down or the condenser. Cheap, no extra pump, but the throttling is a pure irreversibility.
- **Drains pumped forward.** Put a small drip pump on the drain and inject it into the feedwater line just downstream of the heater. No throttling loss, but a pump per heater.

Once you understand what a drain is and which direction it goes, the rest of the day is bookkeeping.

---

## 4.2 Source material: Deck 1, slide 61

![[cfwh_detail.jpeg]]
*Deck 1, slide 61.*

> **2. Closed Feedwater Heater (CFWH):**
> - **Operation:** A shell-and-tube heat exchanger. The extracted steam and the feedwater do not mix. The extracted steam flows over tubes containing the feedwater, condensing as it transfers its heat.
> - **Requirement:** The two streams can (and usually do) operate at completely different pressures. The feedwater typically remains at the high boiler pressure.
> - **Handling the Condensate:** The condensed extraction steam must be managed. It is either pumped forward into the main feedwater line using a drip pump, or it is throttled backwards to a lower-pressure heater or the condenser using a trap (a process that is isenthalpic, $h_{in} = h_{out}$).
> - **Pros/Cons:** More complex and expensive with slightly lower heat transfer effectiveness than an OFWH. However, it does not require a separate main feedwater pump for every heating stage.

### The trade, stated plainly

| | Open (OFWH) | Closed (CFWH) |
|---|---|---|
| Contact | direct mixing | separated by tubes |
| Pressure requirement | all streams at one pressure | streams at different pressures |
| Heat transfer effectiveness | excellent, no terminal difference | slightly lower, finite terminal difference |
| Pumps required | one after every heater | one main pump, plus drip pumps if drains are pumped forward |
| Cost and complexity | low | higher |
| Secondary function | deaeration | none |

A real plant uses both. The deaerator is an open heater placed at a mid-pressure point in the train because it has to be, for oxygen removal, and everything above and below it is closed. That mixed arrangement is why an actual heater train diagram has one direct-contact vessel among six or seven shell-and-tube units.

---

## 4.3 Configuration A: drains cascaded backward

![[cfwh_backward_schematic.jpeg]]
*Deck 1, slide 66. Two closed heaters, one main pump, drains routed downward.*

![[cfwh_backward_ts.jpeg]]
*Deck 1, slide 66.*

### Slide 65: Definition

> - **Definition:** In this configuration, the steam extracted from the turbine condenses in the shell of the closed heater, transferring its thermal energy to the high-pressure feedwater flowing through the tubes.
> - **Cascading Backward:** Instead of using a separate, expensive drip pump to force this condensed water (the "drain") forward into the higher-pressure feedwater line, the drain is routed backward to a lower-pressure region of the cycle.
> - **The Destination:** The drain is typically cascaded to the next lowest-pressure feedwater heater or directly into the main condenser.
> - **The Component (Steam Trap / Throttling Valve):** To move the fluid from the higher-pressure heater shell to the lower-pressure destination without losing the pressure boundary, the liquid must pass through a steam trap or a throttling valve.

### Slide 66: Turbine expansion and extractions

> - **1 → 2 (HP Turbine Stage):** High-pressure, high-temperature superheated steam from the boiler enters the turbine at State 1 and expands down to State 2. A fraction of this steam ($y_1$) is extracted at pressure $P_2$ and sent to the High-Pressure Closed Feedwater Heater (HP CFWH).
> - **2 → 3 (Intermediate Turbine Stage):** The remaining steam continues expanding through the turbine down to State 3. Another fraction ($y_2$) is extracted at pressure $P_3$ and sent to the Low-Pressure Closed Feedwater Heater (LP CFWH).
> - **3 → 4 (LP Turbine Exhaust):** The remaining steam $(1 - y_1 - y_2)$ expands fully down to the low condenser pressure $P_4$ at State 4.

### Slide 67: Main feedwater line (tube side)

> - **4 and 10 → 5 (Main Condenser):** The turbine exhaust (State 4) and the throttled drain from the LP heater (State 10) mix and condense fully at constant pressure $P_4$. Saturated liquid condensate leaves the condenser hotwell at State 5.
> - **5 → 6 (Condensate / Boiler Feed Pump):** The feed pump compresses the liquid isentropically from condenser pressure $P_4$ all the way up to boiler operating pressure $P_{boiler}$ at State 6 (subcooled liquid).
> - **6 → 7 (Isobaric) (LP Feedwater Heater):** The cold feedwater flows inside the tubes of the LP heater and absorbs heat from the condensing extraction steam on the shell side. Its temperature rises to State 7.
> - **7 → 8 (HP Feedwater Heater):** The feedwater enters the tubes of the HP heater, absorbing more heat to reach State 8 before entering the steam generator.
> - **8 → 1 (Boiler):** The feedwater enters the boiler to be evaporated into steam to State 1 before entering the turbine.

**The point to notice in slide 67.** Both drains eventually arrive at the condenser, so the condenser receives $(1 - y_1 - y_2)$ of turbine exhaust plus $(y_1 + y_2)$ of drain, which is 1 kg. The main feed pump therefore handles the full 1 kg, and there is only one pump in the entire cycle. That is the structural advantage of cascading backward, and it is why the pump work term on slide 69 carries a coefficient of 1.

### Slide 68: Pressure levels and mass flow summary

> This configuration operates across 4 pressure levels and uses a single main feedwater pump:
> - **Boiler Operating Pressure** ($P_1 = P_6 = P_7 = P_8$): High-pressure feedwater side (1 kg).
> - **HP CFWH Extraction Pressure** ($P_2 = P_{11}$): First extraction stage ($y_1$).
> - **LP CFWH Extraction Pressure** ($P_3 = P_9 = P_{12}$): Second extraction stage ($y_2$).
> - **Condenser Pressure** ($P_4 = P_5 = P_{10}$): Lowest cycle pressure, $(1 - y_1 - y_2)$ turbine exhaust.

State roles, collected for reference:

| State | Role | Pressure | Condition |
|---|---|---|---|
| 1 | Boiler exit, turbine inlet | boiler | superheated |
| 2 | HP extraction | $P_2$ | isentropic from 1 |
| 3 | LP extraction | $P_3$ | isentropic from 2 |
| 4 | Turbine exhaust | condenser | isentropic from 3 |
| 5 | Condenser outlet | condenser | saturated liquid |
| 6 | Main feed pump exit | boiler | subcooled |
| 7 | LP heater tube outlet | boiler | subcooled |
| 8 | HP heater tube outlet, boiler inlet | boiler | subcooled |
| 9 | LP heater shell drain | $P_3$ | saturated liquid |
| 10 | Drain throttled into condenser | condenser | $h_{10} = h_9$ |
| 11 | HP heater shell drain | $P_2$ | saturated liquid |
| 12 | HP drain throttled into LP heater shell | $P_3$ | $h_{12} = h_{11}$ |

### Slide 69: Governing equations

$$w_T = \underbrace{1 \cdot (h_1 - h_2)}_{\text{Stage 1}} + \underbrace{(1 - y_1)(h_2 - h_3)}_{\text{Stage 2}} + \underbrace{(1 - y_1 - y_2)(h_3 - h_4)}_{\text{Stage 3}}$$
$$q_A = 1 \cdot (h_1 - h_8)$$
$$w_P = 1 \cdot (h_6 - h_5) \approx v_5\,(P_1 - P_4)$$

### Slide 70: Mass fraction balances

> Applying First-Law energy balances to each closed feedwater heater:
>
> **HP CFWH mass fraction ($y_1$):**
> $$y_1 h_2 + 1 \cdot h_7 = 1 \cdot h_8 + y_1 h_{11}$$
> $$y_1 = \frac{h_8 - h_7}{h_2 - h_{11}}$$
>
> **LP CFWH mass fraction ($y_2$):**
> $$y_2 h_3 + y_1 h_{12} + 1 \cdot h_6 = 1 \cdot h_7 + (y_1 + y_2) h_9$$
> (Note: since throttling 11 → 12 is isenthalpic, $h_{12} = h_{11}$)
> $$y_2 (h_3 - h_9) = (h_7 - h_6) - y_1 (h_{11} - h_9)$$
> $$y_2 = \frac{(h_7 - h_6) - y_1 (h_{11} - h_9)}{h_3 - h_9}$$

### Reading those two balances

**The HP balance is the simple case.** In goes $y_1$ of steam at $h_2$ and 1 kg of feedwater at $h_7$; out comes 1 kg of feedwater at $h_8$ and $y_1$ of drain at $h_{11}$. Rearranged, it says that the heat given up by the steam equals the heat absorbed by the feedwater:

$$y_1(h_2 - h_{11}) = 1 \cdot (h_8 - h_7)$$

which is the form worth remembering, because it reads as a heat exchanger rather than as an algebraic identity.

**The LP balance has an extra inlet, and that is the whole difficulty.** The LP heater shell receives not only its own extraction $y_2$ at $h_3$, but also the cascaded drain from the HP heater above it, $y_1$ arriving at $h_{12}$. Both leave together as $(y_1 + y_2)$ of saturated liquid at $h_9$. Meanwhile the tube side takes 1 kg from $h_6$ to $h_7$.

So the LP heater is doing less work than it appears, because part of its heating duty has already been supplied by the drain arriving from above. That is what the subtracted term $y_1(h_{11} - h_9)$ represents. Drop it and you will overestimate $y_2$.

**Why $h_{12} = h_{11}$.** The steam trap is a throttling device. No work, no significant heat transfer, and no change in kinetic energy, so the steady-flow energy equation reduces to $h_{in} = h_{out}$. The pressure falls, some of the liquid flashes to vapour, and the enthalpy is unchanged. This is the same isenthalpic process as an expansion valve in a refrigeration system, and it is a pure irreversibility: entropy rises, no work is recovered.

**Solve in order.** $y_1$ first, since its balance involves only $y_1$. Then $y_2$, which needs $y_1$. In a three-heater cascade you would work top down for the same reason.

---

## 4.4 Configuration B: drains pumped forward

![[cfwh_forward_schematic.jpeg]]
*Deck 1, slide 72. Two closed heaters, three pumps.*

![[cfwh_forward_ts.jpeg]]
*Deck 1, slide 72.*

### Slide 71: Definition

> - **Definition:** In this configuration, the steam extracted from the turbine condenses in the shell of the closed heater, transferring its thermal energy to the high-pressure feedwater flowing through the tubes.
> - **Drains Pumped Forward:** Instead of throttling the condensed water backward to a lower-pressure region, a dedicated drain pump (or drip pump) raises the pressure of the condensate and forces it forward directly into the higher-pressure feedwater line.
> - **The Destination:** The pressurized drain is injected into the main feedwater line immediately downstream (after) the heater, where it mixes directly with the outgoing feedwater heading toward the boiler.
> - **The Component (Drain / Drip Pump):** Because the condensate inside the heater shell is at extraction pressure while the feedwater line is at full boiler pressure, a pump is required to bridge this pressure gap, eliminating the thermodynamic throttling losses associated with steam traps.

### Slide 72: Turbine expansion processes

> - **1 → 2 | HP Turbine Expansion Stage.** Isentropic expansion ($s_1 = s_2$). Main superheated steam at State 1 expands through the high-pressure turbine to extraction pressure $P_2$. Mass fraction $y_1$ is extracted to power the High-Pressure Closed Feedwater Heater.
> - **2 → 3 | Intermediate Turbine Expansion Stage.** Isentropic expansion ($s_2 = s_3$). Remaining steam $(1 - y_1)$ expands down to intermediate pressure $P_3$. Mass fraction $y_2$ is extracted to power the Low-Pressure Closed Feedwater Heater.
> - **3 → 4 | LP Turbine Expansion Stage.** Isentropic expansion ($s_3 = s_4$). Final remaining steam fraction $(1 - y_1 - y_2)$ expands to condenser pressure $P_4$ at the turbine exhaust.

### Slide 73: Condenser and primary pump

> - **4 → 5 | Condenser Heat Rejection.** Isobaric and isothermal heat rejection. Exhaust steam condenses into a saturated liquid at State 5 on the saturated liquid line inside the condenser hotwell.
> - **5 → 6 | Main Feedwater Pump.** Isentropic compression ($s_5 = s_6$). The main condensate pump compresses the liquid water from low condenser pressure $P_4$ all the way up to full boiler operating pressure at State 6.

### Slide 74: Low-pressure heater and drain circuit

> - **3 → 13 | LP Heater Shell Side (Condensation).** Isobaric heat rejection. Extracted steam ($y_2$) transfers its heat across tubes to the feedwater, fully condensing to saturated liquid at State 13 ($P_{13} = P_3$).
> - **13 → 14 | LP Drain Pump (Drip Pump).** Isentropic compression ($s_{13} = s_{14}$). A dedicated drain pump takes the condensed drain at State 13 and compresses it up to boiler pressure at State 14.
> - **6 → 7 | LP Heater Tube Side (Feedwater Heating).** Isobaric heat addition. Cold feedwater flowing inside the tubes absorbs heat from the condensing steam on the shell side, rising in temperature from State 6 to State 7.
> - **7 and 14 → 8 | LP Drain Injection and Mixing.** Isobaric direct mixing at constant boiler pressure. Main feedwater (State 7) mixes with the pumped-forward drain (State 14), resulting in a mixed stream at State 8.

### Slide 75: High-pressure heater and drain circuit

> - **2 → 11 | HP Heater Shell Side (Condensation).** Isobaric heat rejection. Extracted steam ($y_1$) condenses on the shell side at pressure $P_2$, exiting as saturated liquid at State 11.
> - **11 → 12 | HP Drain Pump (Drip Pump).** Isentropic compression ($s_{11} = s_{12}$). The HP drain pump raises the pressure of State 11 condensate up to boiler pressure at State 12.
> - **8 → 9 | HP Heater Tube Side (Feedwater Heating).** Isobaric heat addition. Mixed feedwater at State 8 flows through the HP heater tubes, absorbing heat to reach State 9.
> - **9 and 12 → 10 | HP Drain Injection and Mixing.** Isobaric direct mixing at boiler pressure. Outgoing feedwater (State 9) mixes with the pumped-forward HP drain (State 12), yielding the final feedwater state at State 10.

### Slide 76: Boiler heat addition

> - **10 → 1 | Steam Generator / Boiler.** Isobaric heat addition. Preheated feedwater enters the boiler at State 10, undergoes sensible heating, phase change (boiling), and superheating to return to main steam conditions at State 1.

### Slide 77: Pressure levels and mass flow summary

> This configuration uses 3 pumps (1 main condensate pump + 2 forward drain pumps) operating across 4 pressure levels:
> - **Boiler Operating Pressure** ($P_1 = P_6 = P_7 = P_8 = P_9 = P_{10} = P_{12} = P_{14}$): All tube-side and pumped-forward lines are elevated to full main pressure.
> - **HP CFWH Extraction Pressure** ($P_2 = P_{11}$): First extraction stage ($y_1$).
> - **LP CFWH Extraction Pressure** ($P_3 = P_{13}$): Second extraction stage ($y_2$).
> - **Condenser Pressure** ($P_4 = P_5$): Lowest cycle pressure, $(1 - y_1 - y_2)$ turbine exhaust.

State roles, collected for reference:

| State | Role | Pressure | Mass through it |
|---|---|---|---|
| 1 | Boiler exit, turbine inlet | boiler | 1 |
| 2 | HP extraction | $P_2$ | 1 arriving, $y_1$ bled |
| 3 | LP extraction | $P_3$ | $(1-y_1)$ arriving, $y_2$ bled |
| 4 | Turbine exhaust | condenser | $(1-y_1-y_2)$ |
| 5 | Condenser outlet, saturated liquid | condenser | $(1-y_1-y_2)$ |
| 6 | Main pump exit | boiler | $(1-y_1-y_2)$ |
| 7 | LP heater tube outlet | boiler | $(1-y_1-y_2)$ |
| 8 | After LP drain mixing | boiler | $(1-y_1)$ |
| 9 | HP heater tube outlet | boiler | $(1-y_1)$ |
| 10 | After HP drain mixing, boiler inlet | boiler | 1 |
| 11 | HP shell drain, saturated liquid | $P_2$ | $y_1$ |
| 12 | HP drain pump exit | boiler | $y_1$ |
| 13 | LP shell drain, saturated liquid | $P_3$ | $y_2$ |
| 14 | LP drain pump exit | boiler | $y_2$ |

The mass-flow column is the thing to internalise. Flow builds back up to 1 kg in two steps as the drains rejoin, which means three different mass fractions appear on the feedwater line between the condenser and the boiler. The cascaded-backward arrangement has none of this, since flow is 1 kg on the feedwater line the whole way.

### Slide 78: Governing equations

$$w_T = \underbrace{1 \cdot (h_1 - h_2)}_{\text{Stage 1}} + \underbrace{(1-y_1)(h_2 - h_3)}_{\text{Stage 2}} + \underbrace{(1-y_1-y_2)(h_3 - h_4)}_{\text{Stage 3}}$$
$$q_A = 1 \cdot (h_1 - h_{10})$$
$$w_P = \underbrace{(1-y_1-y_2)(h_6 - h_5)}_{\text{main pump}} + \underbrace{y_2 (h_{14} - h_{13})}_{\text{LP drain pump}} + \underbrace{y_1 (h_{12} - h_{11})}_{\text{HP drain pump}}$$

Notice that the turbine work expression is identical to the cascaded-backward case. Both configurations extract the same fractions at the same pressures, so the turbine sees the same thing. The differences are entirely on the water side: the pump work has three terms instead of one, and the boiler inlet enthalpy is $h_{10}$ instead of $h_8$.

### Slide 79: Mass fraction balances

> Applying First-Law energy balances to each closed feedwater heater and mixing junction:
>
> **HP CFWH mass fraction ($y_1$)**: shell/tube heat balance:
> $$y_1 (h_2 - h_{11}) = (1 - y_1)(h_9 - h_8)$$
> $$y_1 = \frac{h_9 - h_8}{(h_2 - h_{11}) + (h_9 - h_8)}$$
> **HP mixing junction (9 + 12 → 10):**
> $$(1 - y_1) h_9 + y_1 h_{12} = 1 \cdot h_{10}$$
>
> **LP CFWH mass fraction ($y_2$)**: shell/tube heat balance:
> $$y_2 (h_3 - h_{13}) = (1 - y_1 - y_2)(h_7 - h_6)$$
> $$y_2 = \frac{(1 - y_1)(h_7 - h_6)}{(h_3 - h_{13}) + (h_7 - h_6)}$$
> **LP mixing junction (7 + 14 → 8):**
> $$(1 - y_1 - y_2) h_7 + y_2 h_{14} = (1 - y_1) h_8$$

### Reading those balances

**Why $y_1$ appears on both sides in the pumped-forward case.** The tube-side flow through the HP heater is $(1 - y_1)$, not 1 kg, because the HP drain has not yet rejoined. So the unknown $y_1$ sits in the coefficient of the feedwater side as well as in the coefficient of the steam side, and the balance has to be solved for it rather than read off. Working through:

$$y_1(h_2 - h_{11}) = (1 - y_1)(h_9 - h_8)$$
$$y_1(h_2 - h_{11}) + y_1(h_9 - h_8) = (h_9 - h_8)$$
$$y_1 = \frac{h_9 - h_8}{(h_2 - h_{11}) + (h_9 - h_8)}$$

The same manipulation with $(1 - y_1 - y_2)$ on the feedwater side gives the $y_2$ result, with the $(1 - y_1)$ appearing in the numerator.

**The mixing junctions are separate equations, and they matter.** In the cascaded-backward case the feedwater enthalpy going into the boiler was simply $h_8$, read straight off the last heater. Here, the boiler inlet is $h_{10}$, which is the result of a mixing calculation, not a heater outlet. If you skip the mixing junction and use $h_9$ as the boiler inlet, $q_A$ will be wrong and every downstream quantity with it.

**The thermodynamic comparison between the two.** Pumping forward is the better cycle. The throttling in the cascaded-backward arrangement destroys availability with no recovery, and it also dumps the drain heat into the condenser, where it is rejected to cooling water rather than returned to the boiler. Pumping forward keeps all the drain enthalpy inside the feedwater line. Against that, it needs a drip pump on every heater, and small pumps handling near-saturated liquid are prone to cavitation and are a maintenance item. Real plants cascade backward through most of the train and pump forward only where the economics justify it.

---

## 4.5 A common trap in both configurations

The terminal temperature difference. In an ideal analysis the deck treats the feedwater as leaving the heater at the saturation temperature corresponding to the shell pressure, and the drain as leaving as saturated liquid at that same pressure. A real closed heater cannot do this, because heat transfer requires a finite temperature difference, so the feedwater leaves a few degrees below shell saturation temperature.

If a problem gives you a terminal temperature difference, the feedwater outlet enthalpy is read at $T_{sat,shell}$ minus that difference, at boiler pressure. If no terminal difference is stated, use the ideal assumption, and say so.

---

## 4.6 Self-check for Day 4

1. What is a "drain," physically? What state is it in when it leaves the heater shell?
2. Why does throttling a drain leave enthalpy unchanged? Write the reduced steady-flow energy equation that gives that result.
3. In the cascaded-backward arrangement, why does the main feed pump handle 1 kg rather than $(1 - y_1 - y_2)$?
4. In the pumped-forward arrangement, why does the HP heater tube side carry $(1 - y_1)$ rather than 1 kg?
5. Write the HP heater balance for both configurations and identify the one structural difference between them.
6. Which configuration gives the higher thermal efficiency, and what is the mechanism? Which is cheaper, and why?
7. In the cascaded-backward LP balance, what does the term $y_1(h_{11} - h_9)$ represent, and what happens to your answer if you leave it out?

---

# Day 5: The Four Reheat-Regenerative Configurations

## 5.1 What this day is for

Everything from Days 1 to 4 is now assembled. These four cases are the same cycle, and the only thing that varies between them is **where the extractions sit relative to the reheater** and **how many there are**. Reading them as four unrelated problems is the mistake to avoid; reading them as one problem with a dial turned to four settings is what makes Day 5 finishable.

The organising question for each case is a single one:

> Of the steam that is bled off, how much of it was bled **before** the reheater, and how much **after**?

Steam bled before the reheater never gets reheated, so the reheater processes a reduced mass and its heat term carries a coefficient. Steam bled after the reheater has already been reheated, so the reheater processes full flow and its heat term carries no coefficient. Every difference in the governing equations follows from that one distinction.

| Case | Heaters | Pumps | Extractions | Where | Reheater processes |
|---|---|---|---|---|---|
| 1 | 1 open | 2 | 1 ($m$) | pre-reheat | $(1-m)$ |
| 2 | 3 open | 4 | 3 ($m_1$, $m_2$, $m_3$) | $m_1$ pre-reheat, $m_2$ and $m_3$ post | $(1-m_1)$ |
| 3 | 3 open | 4 | 3 ($m_1$, $m_2$, $m_3$) | all post-reheat | 1 kg (100 %) |
| 4 | 2 open | 3 | 2 ($m_1$, $m_2$) | $m_1$ pre-reheat, $m_2$ post | $(1-m_1)$ |

The heater and pump counts follow the rule from Day 3: $n$ open heaters means $n + 1$ pumps.

---

## 5.2 The universal procedure for these cases

Whatever the case, the sequence is the same.

**One. Draw the schematic and the T–s diagram, and number every state.** Use the deck's numbering for the case you are on, so your work can be checked against the deck's equations directly.

**Two. List the pressure levels and assign every state to one.** This is the step that prevents the most damaging class of error. Write out the equalities explicitly, as the deck does: for Case 1, $P_1 = P_9$, $P_2 = P_7 = P_8$, $P_3 = P_4$, $P_5 = P_6$. Every state now has a known pressure before you touch a table.

**Three. Fix the states in dependency order.** Turbine inlet from $P$ and $T$. Each extraction and exhaust from $P$ and the entropy carried down. Each heater outlet as saturated liquid at its heater pressure. Each pump exit by $h_{in} + v_{in}\Delta P$. Note that the pump exits depend on the heater outlets, so work up the feedwater line from the condenser.

**Four. Solve the mass fractions in dependency order.** In a multi-heater open-heater train, the highest-pressure heater balance is the only one that involves a single unknown, so solve it first and work down. The deck sometimes lists the balances in the opposite order on the slide; do not let that dictate your solving order.

**Five. Assemble $w_T$, $q_A$, $w_P$, and check.** Compute $q_R$ independently and confirm $q_A - q_R = w_T - w_P$. If they disagree, a mass fraction coefficient is misplaced.

**Six. Report $w_{net}$, $\eta_{th}$, $\eta_{II}$ and whatever else is asked**, with the exhaust quality stated so the reheat choice can be justified.

### Slide 117: Steps in problem solving, as the deck states it

> **Step 1:** Sketch the T–s Diagram and Schematic and label all states in the cycle.
> **Step 2:** Fix the States (Determine Enthalpies): You must use steam tables to find the enthalpy (h) at every state in the cycle.
> **Step 3:** Perform Energy Balances for each component.
> **Step 4:** Calculate Work, Efficiency and any other parameters asked.

---

## 5.3 Case 1: The Baseline Cycle

![[case1_schematic.jpeg]]
*Deck 1, slide 81. One open heater, two pumps, single extraction before the reheater.*

![[case1_ts.jpeg]]
*Deck 1, slide 81.*

### Slide 80: Overview

> - **Hardware Setup:** 1 Open Heater, 2 Pumps
> - **Extraction Point:** Single extraction ($m$) occurs before the reheater
> - **Reheater Load:** Processes reduced mass of $(1 - m)$
> - **Key Characteristic:** Simplest configuration; prioritizes early feedwater heating over maximizing reheater mass flow.

### Slide 81: Pressure levels and mass flow summary

> - **Boiler Pressure** ($P_1 = P_9$): Peak operating pressure (Mass flow = 1 kg).
> - **Extraction / Heater Pressure** ($P_2 = P_8 = P_7$): Intermediate pressure where steam is extracted for the Open Feedwater Heater (Mass flow = $m$).
> - **Reheat Pressure** ($P_3 = P_4$): Pressure at which steam leaves the HP turbine section to be reheated (Mass flow = $1 - m$).
> - **Condenser Pressure** ($P_5 = P_6$): Lowest cycle pressure (Mass flow = $1 - m$).

Note that this configuration has **three** distinct turbine pressures on the way down: boiler, extraction, reheat, then condenser. The extraction pressure sits above the reheat pressure, which is what "extraction before the reheater" means physically.

### Slides 82 to 86: Process ladder

> **1 → 2 | Primary HP Expansion (to Extraction Point).** Isentropic expansion ($s_1 = s_2$). Mass flow 1. Main superheated steam at State 1 enters the HP turbine and expands down to extraction pressure $P_2$. A mass fraction $m$ is bled off at State 2 and sent directly to the Open Feedwater Heater.
>
> **2 → 3 | Secondary HP Expansion (to Reheater Inlet).** Isentropic expansion ($s_2 = s_3$). Mass flow $(1-m)$. The remaining steam continues expanding through the lower stages of the HP turbine from $P_2$ down to reheat pressure $P_3$ at State 3.
>
> **3 → 4 | Reheater Heat Addition.** Isobaric heat addition ($P_3 = P_4$). Mass flow $(1-m)$. Steam leaving the HP turbine at State 3 is sent back to the boiler's reheater section, absorbing heat ($q_{RH}$) at constant pressure to reach superheated State 4.
>
> **4 → 5 | LP Turbine Expansion.** Isentropic expansion ($s_4 = s_5$). Mass flow $(1-m)$. Reheated steam expands through the LP turbine down to condenser pressure $P_5$ at State 5, producing additional mechanical work.
>
> **5 → 6 | Condenser Heat Rejection.** Isobaric and isothermal heat rejection. Mass flow $(1-m)$. Exhaust steam condenses, rejecting waste heat ($q_R$) into cooling water until it becomes a saturated liquid at State 6.
>
> **6 → 7 | Condensate Pump ($W_{P1}$).** Isentropic compression ($s_6 = s_7$). Mass flow $(1-m)$. The low-pressure pump raises the condensate pressure from $P_6$ up to open heater pressure $P_7 = P_2$, delivering compressed subcooled liquid at State 7.
>
> **7 + 2 → 8 | Open Heater Direct Mixing.** Isobaric direct-contact mixing ($P_7 = P_2 = P_8$). Inflows: $(1-m)$ subcooled liquid at State 7 plus $m$ extracted steam at State 2. Outflow: 1 kg saturated liquid at State 8.
>
> **8 → 9 | Main Feedwater Pump ($W_{P2}$).** Isentropic compression ($s_8 = s_9$). Mass flow 1. The high-pressure pump compresses the saturated liquid from $P_8$ up to full boiler operating pressure $P_9 = P_1$ at State 9.
>
> **9 → 1 | Steam Boiler Heat Addition.** Isobaric heat addition ($P_9 = P_1$). Mass flow 1. Preheated feedwater enters the steam generator at State 9, absorbing primary heat input ($q_A$) through sensible heating, evaporation, and superheating to return to main steam conditions at State 1.

### Slide 87: Governing equations

> **OFWH extraction fraction:**
> $$m = \frac{h_8 - h_7}{h_2 - h_7}$$
>
> **Total turbine work:**
> $$w_T = 1 \cdot (h_1 - h_2) + (1-m)(h_2 - h_3) + (1-m)(h_4 - h_5)$$
>
> **Total heat input:**
> $$q_A = \underbrace{(h_1 - h_9)}_{\text{boiler heat}} + \underbrace{(1-m)(h_4 - h_3)}_{\text{reheat heat}}$$
>
> **Total pump work:**
> $$w_P = (1-m)(h_7 - h_6) + 1 \cdot (h_9 - h_8)$$

### State summary for Case 1

| State | Role | Pressure | How it is fixed | Mass |
|---|---|---|---|---|
| 1 | Boiler exit, HP turbine inlet | $P_{boiler}$ | given $P$, $T$; superheated table | 1 |
| 2 | Extraction to OFWH | $P_{ext}$ | $s_2 = s_1$; check against $s_g$ | 1 in, $m$ out |
| 3 | HP turbine exit, reheater inlet | $P_{RH}$ | $s_3 = s_1$; check against $s_g$ | $(1-m)$ |
| 4 | Reheater exit, LP turbine inlet | $P_{RH}$ | given $T$; superheated table | $(1-m)$ |
| 5 | LP turbine exhaust | $P_{cond}$ | $s_5 = s_4$; usually wet, find $x$ | $(1-m)$ |
| 6 | Condenser outlet | $P_{cond}$ | saturated liquid, $h_f$ | $(1-m)$ |
| 7 | Condensate pump exit | $P_{ext}$ | $h_6 + v_6(P_2 - P_6)$ | $(1-m)$ |
| 8 | OFWH outlet | $P_{ext}$ | saturated liquid, $h_f$ | 1 |
| 9 | Feed pump exit, boiler inlet | $P_{boiler}$ | $h_8 + v_8(P_1 - P_8)$ | 1 |

**On state 3.** Both states 2 and 3 lie on the same isentropic line down from state 1, so $s_3 = s_2 = s_1$. You do not carry entropy from state 2 as though state 2 were a new starting point; it is the same expansion, sampled at two pressures.

---

## 5.4 Case 2: Advanced Pre-Reheat Extraction

![[case2_schematic.jpeg]]
*Deck 1, slide 89. Three open heaters, four pumps.*

![[case2_ts.jpeg]]
*Deck 1, slide 89.*

### Slide 88: Overview

> - **Hardware Setup:** 3 Open Heaters, 4 Pumps
> - **Extraction Strategy:** 3 total stages. Stage 1 ($m_1$): Pre-reheat. Stages 2 and 3 ($m_2$, $m_3$): Post-reheat.
> - **Reheater Load:** Processes reduced mass of $(1 - m_1)$
> - **Key Characteristic:** Aggressive multi-stage feedwater heating while pulling the highest-pressure steam before reheating.

### Slide 89: Pressure levels and mass flow summary

> This complex layout operates across 5 distinct pressure levels:
> - **Boiler Operating Pressure** ($P_1 = P_{15}$): Mass flow = 1 kg
> - **OH1 Pressure** ($P_2 = P_{14} = P_{13}$): Pre-reheat extraction $m_1$ (Mass flow after OH1 = 1 kg)
> - **Reheater Pressure** ($P_3 = P_4$): Mass flow = $(1 - m_1)$
> - **OH2 Pressure** ($P_5 = P_{12} = P_{11}$): Post-reheat extraction $m_2$ (Mass flow after OH2 = $1 - m_1$)
> - **OH3 Pressure** ($P_6 = P_{10} = P_9$): Post-reheat extraction $m_3$ (Mass flow after OH3 = $1 - m_1 - m_2$)
> - **Condenser Pressure** ($P_7 = P_8$): Lowest cycle pressure (Mass flow = $1 - m_1 - m_2 - m_3$)

### Slides 90 to 96: Process ladder

> **1 → 2 | Primary HP Expansion.** Isentropic ($s_1 = s_2$). Mass flow 1 kg. Steam expands to extraction pressure $P_2$; fraction $m_1$ is bled to OH1.
>
> **2 → 3 | Secondary HP Expansion.** Isentropic ($s_2 = s_3$). Mass flow $(1 - m_1)$. Remaining steam expands to reheat pressure $P_3$ at State 3.
>
> **3 → 4 | Reheater Heat Addition.** Isobaric ($P_3 = P_4$). Mass flow $(1 - m_1)$. Steam absorbs $q_{RH}$ and exits superheated at State 4.
>
> **4 → 5 | LP Expansion to first post-reheat extraction.** Isentropic ($s_4 = s_5$). Mass flow $(1-m_1)$. Fraction $m_2$ bled at State 5 to OH2.
>
> **5 → 6 | LP Expansion to second post-reheat extraction.** Isentropic ($s_5 = s_6$). Mass flow $(1-m_1-m_2)$. Fraction $m_3$ bled at State 6 to OH3.
>
> **6 → 7 | LP Expansion to condenser exhaust.** Isentropic ($s_6 = s_7$). Mass flow $(1-m_1-m_2-m_3)$.
>
> **7 → 8 | Condenser Heat Rejection.** Exhaust steam condenses into saturated liquid at State 8.
>
> **8 → 9 | Condensate Pump 1.** Isentropic. Mass flow $(1-m_1-m_2-m_3)$. Raises pressure from $P_8$ to OH3 pressure $P_9 = P_6$.
>
> **9 + 6 → 10 | OH3 Direct Mixing.** Isobaric direct-contact mixing. Inflows: subcooled liquid at State 9 plus bleed steam $m_3$ at State 6. Outflow: saturated liquid at State 10, mass flow $(1-m_1-m_2)$.
>
> **10 → 11 | Pump 2.** Isentropic. Mass flow $(1-m_1-m_2)$. Compresses from OH3 pressure to OH2 pressure $P_{11} = P_5$.
>
> **11 + 5 → 12 | OH2 Direct Mixing.** Inflows: subcooled liquid at State 11 plus bleed steam $m_2$ at State 5. Outflow: saturated liquid at State 12, mass flow $(1-m_1)$.
>
> **12 → 13 | Pump 3.** Isentropic. Mass flow $(1-m_1)$. Compresses from OH2 pressure to pre-reheat OH1 pressure $P_{13} = P_2$.
>
> **13 + 2 → 14 | OH1 Direct Mixing.** Inflows: subcooled liquid at State 13 plus bleed steam $m_1$ at State 2. Outflow: saturated liquid at State 14, full mass flow restored = 1 kg.
>
> **14 → 15 | Main Boiler Feedwater Pump 4.** Isentropic. Mass flow 1. Raises from OH1 pressure to full boiler pressure $P_{15} = P_1$.
>
> **15 → 1 | Steam Boiler Heat Addition.** Isobaric. Mass flow 1.

### Slide 97: Mass fraction balances

> **OH3 extraction ($m_3$):**
> $$m_3 = \frac{(1 - m_1 - m_2)(h_{10} - h_9)}{h_6 - h_9}$$
>
> **OH2 extraction ($m_2$):**
> $$m_2 = \frac{(1 - m_1)(h_{12} - h_{11})}{h_5 - h_{11}}$$
>
> **OH1 extraction ($m_1$):**
> $$m_1 = \frac{h_{14} - h_{13}}{h_2 - h_{13}}$$

**Solve these in the reverse of the order listed.** $m_1$ has no other unknown in it, so it goes first. $m_2$ needs $m_1$. $m_3$ needs both. The slide lists them top down by heater number, which is the opposite of the dependency order.

**Where each formula comes from.** Take OH2 as the worked instance. Inflows are $m_2$ of bleed steam at $h_5$ and $(1 - m_1 - m_2)$ of pumped liquid at $h_{11}$. Outflow is $(1 - m_1)$ of saturated liquid at $h_{12}$:

$$m_2 h_5 + (1 - m_1 - m_2) h_{11} = (1 - m_1) h_{12}$$
$$m_2 h_5 + (1-m_1)h_{11} - m_2 h_{11} = (1-m_1)h_{12}$$
$$m_2 (h_5 - h_{11}) = (1-m_1)(h_{12} - h_{11})$$

which is the quoted result. OH3 follows identically with $(1-m_1-m_2)$ in place of $(1-m_1)$, and OH1 has coefficient 1 because full flow is restored there.

### Slide 98: Governing equations

> **1. Total turbine work output:**
> $$w_T = \underbrace{1 \cdot (h_1 - h_2) + (1-m_1)(h_2 - h_3)}_{\text{HP turbine}} + \underbrace{(1-m_1)(h_4 - h_5) + (1-m_1-m_2)(h_5 - h_6) + (1-m_1-m_2-m_3)(h_6 - h_7)}_{\text{LP turbine}}$$
>
> **2. Total heat input:**
> $$q_A = \underbrace{1 \cdot (h_1 - h_{15})}_{\text{primary boiler}} + \underbrace{(1-m_1)(h_4 - h_3)}_{\text{reheater section}}$$
>
> **3. Total pump work input:**
> $$w_P = (1-m_1-m_2-m_3)(h_9 - h_8) + (1-m_1-m_2)(h_{11} - h_{10}) + (1-m_1)(h_{13} - h_{12}) + 1 \cdot (h_{15} - h_{14})$$

Notice the pattern in the pump work: each pump carries exactly the mass fraction that is flowing through the section of feedwater line it sits in, and those fractions build back up to 1 as the heaters restore flow. The same pattern runs backwards through the turbine terms.

---

## 5.5 Case 3: Maximizing Reheat Output

![[case3_schematic.jpeg]]
*Deck 1, slide 100. Three open heaters, four pumps, all extractions after the reheater.*

![[case3_ts.jpeg]]
*Deck 1, slide 100.*

### Slide 99: Overview

> - **Hardware Setup:** 3 Open Heaters, 4 Pumps
> - **Extraction Strategy:** 3 total stages, all post-reheat
> - **Reheater Load:** Processes full steam mass of 1 kg (100 %)
> - **Key Characteristic:** Prioritizes turbine work output from the reheated steam; uses lower-pressure steam for all regeneration.

### Slide 100: Pressure levels and mass flow summary

> This configuration operates across 6 distinct pressure levels:
> - **Boiler Operating Pressure** ($P_1 = P_{15}$): Mass flow = 1 kg
> - **Reheat / HP Exhaust Pressure** ($P_2 = P_3$): Full mass flow = 1 kg (reheats 100 % of steam)
> - **OH1 Pressure** ($P_4 = P_{13} = P_{14}$): Post-reheat extraction $m_1$ (Mass flow after OH1 = 1 kg)
> - **OH2 Pressure** ($P_5 = P_{11} = P_{12}$): Post-reheat extraction $m_2$ (Mass flow after OH2 = $1 - m_1$)
> - **OH3 Pressure** ($P_6 = P_9 = P_{10}$): Post-reheat extraction $m_3$ (Mass flow after OH3 = $1 - m_1 - m_2$)
> - **Condenser Pressure** ($P_7 = P_8$): Lowest pressure (Mass flow = $1 - m_1 - m_2 - m_3$)

### Slides 101 to 105: Process ladder

> **1 → 2 | Full HP Turbine Expansion.** Isentropic ($s_1 = s_2$). Mass flow 1. Main superheated steam expands through the HP turbine to pressure $P_2$. Unlike Case 1 and Case 2, **no steam is bled before reheating**.
>
> **2 → 3 | Reheater Heat Addition.** Isobaric ($P_2 = P_3$). Mass flow 1 (100 % full mass). The entire steam flow enters the reheater at State 2 and absorbs $q_{RH}$ to exit superheated at State 3, maximizing total reheat work output.
>
> **3 → 4 | LP Expansion to first post-reheat extraction.** Isentropic. Mass flow 1. Fraction $m_1$ bled at State 4 to OH1.
>
> **4 → 5 | LP Expansion to second extraction.** Isentropic. Mass flow $(1-m_1)$. Fraction $m_2$ bled at State 5 to OH2.
>
> **5 → 6 | LP Expansion to third extraction.** Isentropic. Mass flow $(1-m_1-m_2)$. Fraction $m_3$ bled at State 6 to OH3.
>
> **6 → 7 | LP Expansion to condenser exhaust.** Isentropic. Mass flow $(1-m_1-m_2-m_3)$.
>
> **7 → 8 | Condenser Heat Rejection.** Condenses to saturated liquid at State 8.
>
> **8 → 9 | Condensate Pump 1.** Raises pressure from $P_8$ to OH3 pressure $P_9 = P_6$.
>
> **9 + 6 → 10 | OH3 Direct Mixing.** Outflow saturated liquid at State 10, mass flow $(1-m_1-m_2)$.
>
> **10 → 11 | Pump 2.** From OH3 pressure to OH2 pressure $P_{11} = P_5$.
>
> **11 + 5 → 12 | OH2 Direct Mixing.** Outflow saturated liquid at State 12, mass flow $(1-m_1)$.
>
> **12 → 13 | Pump 3.** From OH2 pressure to OH1 pressure $P_{13} = P_4$.
>
> **13 + 4 → 14 | OH1 Direct Mixing.** Outflow saturated liquid at State 14, full mass flow restored = 1.
>
> **14 → 15 | Main Boiler Feedwater Pump 4.** From OH1 pressure to boiler pressure $P_{15} = P_1$.
>
> **15 → 1 | Steam Boiler Heat Addition.** Isobaric, mass flow 1.

### Slide 106: Governing equations

> **Total turbine work output:**
> $$w_T = \underbrace{1 \cdot (h_1 - h_2)}_{\text{HP turbine}} + \underbrace{1 \cdot (h_3 - h_4) + (1-m_1)(h_4 - h_5) + (1-m_1-m_2)(h_5 - h_6) + (1-m_1-m_2-m_3)(h_6 - h_7)}_{\text{LP turbine}}$$
>
> **Total heat input:**
> $$q_A = \underbrace{1 \cdot (h_1 - h_{15})}_{\text{primary boiler}} + \underbrace{1 \cdot (h_3 - h_2)}_{\text{reheater section}}$$
>
> **Total pump work input:**
> $$w_P = (1-m_1-m_2-m_3)(h_9 - h_8) + (1-m_1-m_2)(h_{11} - h_{10}) + (1-m_1)(h_{13} - h_{12}) + 1 \cdot (h_{15} - h_{14})$$

### Slide 107: Mass fraction balances

> Applying First-Law energy balances to each open feedwater heater (where incoming enthalpy equals outgoing enthalpy):
>
> **OH1 ($m_1$):**
> $$m_1 = \frac{h_{14} - h_{13}}{h_4 - h_{13}}$$
>
> **OH2 ($m_2$):**
> $$m_2 = \frac{(1-m_1)(h_{12} - h_{11})}{h_5 - h_{11}}$$
>
> **OH3 ($m_3$):**
> $$m_3 = \frac{(1-m_1-m_2)(h_{10} - h_9)}{h_6 - h_9}$$

### What distinguishes Case 3 from Case 2

Structurally the two cases are nearly identical: three open heaters, four pumps, fifteen states, the same feedwater line. The differences are all upstream:

- Case 2 bleeds $m_1$ **before** the reheater, so the reheat term is $(1-m_1)(h_4-h_3)$ and the HP turbine has two stages, $1\cdot(h_1-h_2)$ and $(1-m_1)(h_2-h_3)$.
- Case 3 bleeds nothing before the reheater, so the reheat term is $1\cdot(h_3-h_2)$ and the HP turbine has one stage, $1\cdot(h_1-h_2)$.
- Case 2 has 5 pressure levels; Case 3 has 6, because the reheat pressure is no longer shared with an extraction.
- In Case 2, OH1 draws from the pre-reheat extraction at $h_2$; in Case 3, OH1 draws from the first post-reheat extraction at $h_4$.

The physical trade is worth naming. Case 3 sends 100 % of the flow through the reheater, so it recovers the most work from reheated steam and it produces the driest exhaust. Case 2 takes its highest-quality regenerative heating from the highest-pressure available steam, which heats the feedwater to the highest temperature and therefore raises the average heat-addition temperature the most. Which wins on efficiency depends on the specific pressures chosen, which is exactly what the comparative study in your problem set is asking you to find out.

---

## 5.6 Case 4: The Balanced Approach

![[case4_schematic.jpeg]]
*Deck 1, slide 109. Two open heaters, three pumps.*

![[case4_ts.jpeg]]
*Deck 1, slide 109.*

### Slide 108: Overview

> - **Hardware Setup:** 2 Open Heaters, 3 Pumps
> - **Extraction Strategy:** 2 total stages. Stage 1 ($m_1$): Pre-reheat. Stage 2 ($m_2$): Post-reheat.
> - **Reheater Load:** Processes reduced mass of $(1 - m_1)$
> - **Key Characteristic:** A middle-ground design balancing hardware costs with efficient, two-stage regenerative heating.

### Slide 109: Pressure levels and mass flow summary

> This configuration operates across 4 distinct pressure levels:
> - **Boiler Operating Pressure** ($P_1 = P_{11}$): Mass flow = 1
> - **OH1 / Reheat Pressure** ($P_2 = P_3 = P_9 = P_{10}$): Pre-reheat extraction $m_1$ (Mass flow after OH1 = 1, mass flow through reheater = $1 - m_1$)
> - **OH2 Pressure** ($P_4 = P_7 = P_8$): Post-reheat extraction $m_2$ (Mass flow after OH2 = $1 - m_1$)
> - **Condenser Pressure** ($P_5 = P_6$): Lowest cycle pressure (Mass flow = $1 - m_1 - m_2$)

**The structural feature of Case 4.** The extraction pressure and the reheat pressure are the **same** pressure, $P_2 = P_3$. The HP turbine exhausts once, at that pressure, and the flow splits there: $m_1$ goes to OH1 and $(1-m_1)$ goes to the reheater. This is why Case 4 has only one HP turbine stage while Case 2 has two, and why it needs only 4 pressure levels against Case 2's 5.

### Slides 110 to 114: Process ladder

> **1 → 2 | HP Turbine Expansion (to Pre-Reheat Extraction / Reheater Inlet).** Isentropic ($s_1 = s_2$). Mass flow 1. Main superheated steam expands through the HP turbine down to pressure $P_2$. Extraction fraction $m_1$ is bled off at State 2 and routed directly to OH1. The remaining fraction $(1-m_1)$ is routed to the reheater.
>
> **2 → 3 | Reheater Heat Addition.** Isobaric ($P_2 = P_3$). Mass flow $(1-m_1)$. Steam enters the reheater section at State 2 and absorbs $q_{RH}$ at constant pressure to exit as superheated steam at State 3.
>
> **3 → 4 | LP Expansion (to Post-Reheat Extraction).** Isentropic ($s_3 = s_4$). Mass flow $(1-m_1)$. Extraction fraction $m_2$ is bled off at State 4 to power OH2.
>
> **4 → 5 | LP Expansion (to Condenser Exhaust).** Isentropic ($s_4 = s_5$). Mass flow $(1-m_1-m_2)$.
>
> **5 → 6 | Condenser Heat Rejection.** Exhaust steam condenses into saturated liquid at State 6.
>
> **6 → 7 | Condensate Pump 1.** Isentropic. Mass flow $(1-m_1-m_2)$. Raises pressure from $P_6$ up to OH2 pressure $P_7 = P_4$.
>
> **7 + 4 → 8 | OH2 Direct Mixing.** Isobaric direct-contact mixing. Inflows: subcooled liquid at State 7 plus bleed steam $m_2$ at State 4. Outflow: saturated liquid at State 8, mass flow $(1-m_1)$.
>
> **8 → 9 | Pump 2.** Isentropic. Mass flow $(1-m_1)$. Compresses from OH2 pressure $P_8$ up to OH1 pressure $P_9 = P_2$.
>
> **9 + 2 → 10 | OH1 Direct Mixing.** Isobaric direct-contact mixing. Inflows: subcooled liquid at State 9 plus bleed steam $m_1$ at State 2. Outflow: saturated liquid at State 10, full mass flow restored = 1.
>
> **10 → 11 | Main Boiler Feedwater Pump 3.** Isentropic. Mass flow 1. Raises from OH1 pressure $P_{10}$ up to boiler pressure $P_{11} = P_1$.
>
> **11 → 1 | Steam Boiler Heat Addition.** Isobaric, mass flow 1.

### Slide 115: Governing equations

> **Total turbine work output:**
> $$w_T = \underbrace{1 \cdot (h_1 - h_2)}_{\text{HP turbine}} + \underbrace{(1-m_1)(h_3 - h_4) + (1-m_1-m_2)(h_4 - h_5)}_{\text{LP turbine}}$$
>
> **Total heat input:**
> $$q_A = \underbrace{1 \cdot (h_1 - h_{11})}_{\text{primary boiler}} + \underbrace{(1-m_1)(h_3 - h_2)}_{\text{reheater section}}$$
>
> **Total pump work input:**
> $$w_P = (1-m_1-m_2)(h_7 - h_6) + (1-m_1)(h_9 - h_8) + 1 \cdot (h_{11} - h_{10})$$

### Slide 116: Mass fraction balances

> **OH1 mass fraction ($m_1$, pre-reheat extraction):**
> $$m_1 h_2 + (1-m_1) h_9 = 1 \cdot h_{10}$$
> $$m_1 = \frac{h_{10} - h_9}{h_2 - h_9}$$
>
> **OH2 mass fraction ($m_2$, post-reheat extraction):**
> $$m_2 h_4 + (1-m_1-m_2) h_7 = (1-m_1) h_8$$
> $$m_2 = (1-m_1)\,\frac{h_8 - h_7}{h_4 - h_7}$$

Case 4 is the natural place to start your write-ups, alongside Case 1. It has the fewest states of the multi-extraction configurations, it exercises both the pre-reheat and post-reheat balance forms, and its structure generalises directly to Case 2 by adding a third heater.

---

## 5.7 Mapping the deck's cases onto your six problem-set cases

Your problem set uses the deck's own configurations with different pressures. The method is transferable; the numbers are not.

| PS Case | Configuration | Deck reference | Governing equations at |
|---|---|---|---|
| 1 | Single open FWH, extraction pre-reheat | Case 1 – The Baseline Cycle | Slides 80–87 |
| 2 | Three open FWH, early (pre-reheat) extraction | Case 2 – Advanced Pre-Reheat Extraction | Slides 88–98 |
| 3 | Three open FWH, all extractions post-reheat | Case 3 – Maximizing Reheat Output | Slides 99–107 |
| 4 | Two open FWH, one pre and one post-reheat | Case 4 – The Balanced Approach | Slides 108–116 |
| 5 | Closed FWH, drains cascaded backward | Closed Feedwater Heater with Drains Cascaded Backward | Slides 65–70 (Day 4) |
| 6 | Closed FWH, drains pumped forward | Closed Feedwater Heater with Drains Pumped Forward | Slides 71–79 (Day 4) |

Every state-numbering convention, mass-fraction formula and governing equation you need is already in those slide ranges. What is not there is your set of pressures, so the enthalpies must be looked up fresh for each case. Use the deck as the method reference and the tables as the number source, and never the reverse.

**Suggested write-up order.** Case 1 first, because it is a direct extension of Example 4 on Day 3. Then Case 4, which adds one heater. Then Case 2, which adds one more. Then Case 3, which is Case 2 with the pre-reheat extraction moved. Cases 5 and 6 last, since they are the only ones that change the heater type.

**One efficiency check across all six.** All six should land in a similar band, roughly 40 to 48 % thermal efficiency, since they operate between the same peak and condenser conditions. If one case falls far outside the others, look for a misplaced mass fraction coefficient before you look for anything else. The comparative discussion your report wants is about the differences between them, which will be a percentage point or two, not about large gaps.

---

## 5.8 Self-check for Day 5

1. Without looking, state the one question that distinguishes all four cases from each other.
2. In Case 1 the reheat term carries $(1-m)$. In Case 3 it carries 1. Explain the physical reason in one sentence.
3. Why does Case 4 need only 4 pressure levels while Case 2 needs 5, when both have a pre-reheat extraction?
4. In Case 2, in what order must $m_1$, $m_2$ and $m_3$ be solved, and why?
5. Write the OH2 balance for Case 2 from first principles, then compare with slide 97.
6. In every case, the last pump before the boiler carries a coefficient of 1. Why is this always true for an open-heater train?
7. Both Case 2 and Case 3 have three heaters. Which produces drier exhaust, and which raises the feedwater to a higher temperature?

---

# Appendix A: The Steam Generator

*Complete extraction of `02_Steam Power Plant_v1.1.pdf`, all 60 slides.*

## A.0 How this connects to the five days

This deck covers the component that supplies $q_A$ in every cycle on Days 2 through 5. In the cycle analysis, the boiler is a single number, $h_1 - h_9$, with no internal structure at all. This deck opens that number up: where the heat comes from, what fraction of the fuel energy actually reaches the water, and where the rest goes.

Two links back to the cycle work are worth making explicitly before starting.

**The economizer and the regenerative heater do the same job at different points.** Both raise feedwater temperature before evaporation begins, and both do it by recovering energy that would otherwise be rejected. The regenerative heater recovers it from steam already inside the cycle; the economizer recovers it from flue gas on its way to the stack. They are complementary, and a real plant has both.

**The deaerator is an open feedwater heater.** Slide 23 of this deck says so directly. When you write up a case with an open heater, you are describing a deaerator.

**A distinction to keep clean.** Cycle thermal efficiency and boiler efficiency are different quantities with different denominators. Cycle efficiency is $w_{net}/q_A$, and it treats the heat entering the water as free. Boiler efficiency is $q_A/(m_f \times HHV)$, and it asks how much of the fuel's chemical energy reached the water at all. Overall plant efficiency is the product of the two, plus generator and auxiliary losses, and typically lands near 33 to 40 % for a modern coal unit.

---

## A.1 Introduction and plant layout

![[boiler_plant_layout.jpeg]]
*Deck 2, slide 3.*

### Slide 2: Introduction to steam power plants

> - **Core Principle:** Converts the chemical energy of a fossil fuel (like coal) into thermal energy, then to mechanical work, and finally into electrical energy.
> - **Thermodynamic Basis:** Operates on the Modified Rankine Cycle.
> - **Key Conversions:**
>   - Fuel + Air → Heat (Combustion)
>   - Water + Heat → High-pressure steam (Boiler)
>   - Steam energy → Rotational mechanical energy (Turbine)
>   - Mechanical energy → Electrical energy (Generator)

### Slide 3: Typical layout

> - **Overview:** A steam power plant is a complex network of interconnected systems designed to maximize heat transfer and minimize energy loss.
> - **The Big Picture:** The continuous loop of feedwater/steam is supported by external inputs (fuel, air) and outputs (exhaust gas, cooling water).

---

## A.2 Section 1: The four main circuits

### Slide 5: Overview

> Break down the complex plant into four manageable, interconnected loops.
>
> - **Coal and Ash Circuit:** From coal delivery and pulverization to combustion and ash disposal.
> - **Air and Gas Circuit:** Forced draft fans push air in, induced draft fans pull flue gases out through the chimney.
> - **Feedwater and Steam Circuit:** The core Rankine cycle loop (Pump → Boiler → Turbine → Condenser).
> - **Cooling Water Circuit:** Cold water condenses the steam in the condenser, then takes the rejected heat to the cooling tower or river.

### Slide 6: Circuit 1, coal and ash

> - **Purpose:** To deliver combustible fuel to the furnace and safely remove the incombustible byproducts.
> - **Flow Path (Coal):** Coal delivery → Coal bunker/storage → Coal feeders → Pulverizing mills (grinds coal to fine powder for better combustion) → Boiler furnace.
> - **Flow Path (Ash):** Bottom ash falls to the ash hopper below the furnace → Fly ash is caught by electrostatic precipitators (ESPs) → Ash handling system → Ash disposal/storage.

### Slide 7: Circuit 2, air and gas (draught)

> - **Purpose:** To provide sufficient oxygen for complete fuel combustion and safely exhaust hazardous flue gases.
> - **Flow Path (Air):** Atmosphere → Forced Draught (FD) Fan → Air Preheater (APH) → Furnace.
> - **Flow Path (Gas):** Furnace combustion → Passes over superheaters, economizer, and APH (exchanging heat) → Induced Draught (ID) Fan → Chimney (Stack) → Atmosphere.

### Slide 8: Circuit 3, feedwater and steam

> - **Purpose:** The core thermodynamic working fluid loop (the Rankine Cycle).
> - **Flow Path (Feedwater):** Condenser hotwell → Condensate extraction pump → Low-pressure heaters → Deaerator → Boiler Feed Pump (BFP) → High-pressure heaters → Economizer → Boiler Drum.
> - **Flow Path (Steam):** Boiler → Superheater → High-Pressure/Low-Pressure Steam Turbines → Exhaust to Condenser.

That feedwater flow path is exactly the heater train of Days 4 and 5, in the order a real plant arranges it: low-pressure closed heaters, then the deaerator as the single open heater, then the main feed pump, then high-pressure closed heaters, then the economizer.

### Slide 9: Circuit 4, cooling water

> - **Purpose:** To continuously remove latent heat from the exhaust steam in the condenser, maintaining the vital vacuum at the turbine exhaust.
> - **Flow Path:** Cooling Water Pump → Condenser tubes (absorbs heat from steam) → Cooling Tower or natural heat sink (river/lake/ocean) → Returns to pump.

---

## A.3 Section 2: Main components

### Slide 11: Component 1, the boiler (steam generator)

> **Types:**
> - **Fire-Tube:** Hot gases pass inside the tubes, water surrounds them outside. Used mostly for older or smaller, low-pressure applications.
> - **Water-Tube:** Water flows inside the tubes, hot combustion gases surround them outside. The standard for all modern, high-pressure utility power plants.
> - **Subcritical vs. Supercritical:** Supercritical boilers operate above the critical pressure of water (22.1 MPa). There is no distinct boiling phase (water flashes directly to steam), resulting in significantly higher efficiency.
>
> **Operation:** Radiant heat from the furnace fireball boils water in the wall tubes. Steam collects in the drum and passes to the superheater.

The supercritical entry connects back to Day 1. Above the critical point there is no vapour dome to cross, so there is no horizontal segment on the T–s diagram and no drum to separate water from steam. Heat addition proceeds continuously up the isobar, which raises the average heat-addition temperature and is where the efficiency gain comes from.

### Slide 12: Component 2, the steam prime mover

> **Definition:** The machine that converts the thermal/pressure energy of steam into mechanical work.
>
> **Historical Context: Steam Engine:**
> - Type: Reciprocating motion.
> - Operation: Steam pressure physically pushes a piston back and forth within a cylinder, connected to a crankshaft.
> - Limitation: Uses potential/pressure energy primarily. Bulky, heavy, lower efficiency, and speed limitations make it unsuitable for modern massive power generation.
>
> **Modern Standard: Steam Turbine:**
> - Type: Rotary motion.
> - Operation: Converts thermal energy into kinetic energy (high-velocity steam jets), which then impinges on curved rotor blades, causing continuous, high-speed rotation.

### Slide 13: Steam turbine types and operation

> **Types:**
> - **Impulse Turbine:** Steam hits bucket-shaped blades at high velocity (like a water wheel). The pressure drop occurs only in the stationary nozzles, not across the moving blades.
> - **Reaction Turbine:** Steam expands through airfoil-shaped blades. The pressure drops continuously across both the fixed (stator) and moving (rotor) blades, creating a reactive force.
>
> **Operation:** High-pressure steam enters the HP turbine, is often extracted and reheated, and passes through Intermediate (IP) and Low-Pressure (LP) stages to maximize energy extraction before exhausting.
>
> **Performance Metric:** Isentropic Efficiency ($\eta_T$).

The phrase "is often extracted and reheated" is the physical hardware behind everything on Day 5. The extraction points in your cases are real tappings between turbine stages.

### Slide 14: Component 3, generator

> **Types:**
> - 2-Pole (3600 RPM for 60 Hz grid) vs. 4-Pole (1800 RPM for 60 Hz grid).
> - **Cooling types:**
>   - Air-cooled: Smaller units.
>   - Hydrogen-cooled: Used in mid-to-large units. Hydrogen has lower density (less windage friction) and higher thermal conductivity than air.
>   - Water-cooled: Used for massive units above 500 MW, where liquid cooling of the stator windings is necessary.
>
> **Operation:** The turbine directly drives the highly magnetized rotor inside the stationary stator coils, inducing AC electrical current via Faraday's Law of Electromagnetic Induction.

The pole-speed relation is $N = 120f/p$, so at 60 Hz a two-pole machine turns at 3600 rpm and a four-pole at 1800 rpm.

### Slide 15: Component 4, condenser

> **Types:**
> - **Surface Condenser:** Steam and cooling water do not mix. Steam condenses on the outside of hundreds of cold water tubes. (The standard in modern power plants, as it allows pure condensate to be recovered and reused.)
> - **Jet Condenser:** Steam and cooling water are sprayed together and mix directly. Rarely used today due to water purity issues.
>
> **Operation:** Exhaust steam from the LP turbine hits the cold tubes and collapses into liquid. This massive volume reduction (water takes up drastically less space than steam) creates a deep vacuum, forcefully pulling more steam through the turbine.
>
> **Performance Metric:** Condenser Efficiency (actual cooling water temperature rise divided by maximum possible rise).

$$\eta_{cond} = \frac{T_{cw,out} - T_{cw,in}}{T_{sat} - T_{cw,in}}$$

Note that a surface condenser is a closed heat exchanger and a jet condenser is a direct-contact mixer, which is the same distinction as closed versus open feedwater heaters, applied to a different component.

### Slide 16: Component 5, cooling tower

> **Types:**
> - **Natural Draft:** The iconic tall, hyperbolic concrete shell. Relies on the chimney effect (hot, moist air naturally rises, pulling cool air in at the base). Very high capital cost but zero fan-power cost.
> - **Mechanical Draft:** Uses massive motorized fans (forced at the base, or induced at the top) to move air through the water. Lower capital cost but draws auxiliary power.
>
> **Operation:** Warm water from the condenser is sprayed over "fill" (baffles) to maximize surface area. Air flows past, evaporating a small fraction of the water, which removes the latent heat of vaporization, cooling the remaining water pool.
>
> **Performance Metrics:** Cooling Range (hot water temperature minus cold water temperature) and Approach (cold water temperature minus ambient wet-bulb temperature).

$$\text{Range} = T_{hot} - T_{cold}, \qquad \text{Approach} = T_{cold} - T_{WB}$$

The approach is bounded below by zero, because the wet-bulb temperature is the thermodynamic floor an evaporative device can reach. A tower with a small approach is large and expensive; typical design approach is 3 to 8 °C.

### Slide 17: Component 6, boiler feed pump

> **Types:** Almost exclusively multi-stage centrifugal pumps. They are either motor-driven (MDBFP) or driven by their own dedicated, smaller steam turbine (TDBFP).
>
> **Operation:** Impellers spin water outward, converting kinetic energy into massive pressure head across multiple cascading stages, forcing water back into the highly pressurized boiler drum.
>
> **Performance Metric:** Pump Work ($W_P = v\,\Delta P$). This is often the largest single auxiliary power drain in the entire power plant.

Worth reconciling with Day 2. The back work ratio of a Rankine cycle is around 1 %, which sounds negligible, and yet the feed pump is the largest auxiliary load in the plant. Both are true: 1 % of a 600 MW turbine output is 6 MW, which is a very large pump.

---

## A.4 Section 3: The draught system

![[draft_fans.jpeg]]
*Deck 2, slide 19.*

### Slide 19: Fan types and operation

> **Forced Draught (FD):**
> - Type: Usually Centrifugal (backward-curved blades for high efficiency).
> - Operation: Located before the boiler. Pushes clean, cold ambient air into the furnace. Puts the system under positive pressure.
>
> **Induced Draught (ID):**
> - Type: Centrifugal (radial/forward-curved) or Axial fans. Built robustly to handle hot, dirty, and corrosive exhaust gas.
> - Operation: Located near the base of the stack. Sucks combustion gases out of the boiler. Puts the system under negative pressure.
>
> **Balanced Draught:** The modern standard for large plants. Uses both FD and ID fans together. The fans are tuned to maintain the furnace pressure just slightly below atmospheric pressure (−1 to −5 mm of water). This prevents dangerous flames or toxic gases from leaking out into the plant through doors or cracks.

The reason the FD fan can use high-efficiency backward-curved blades while the ID fan cannot is the gas it handles. Backward-curved blades are efficient but foul readily; the ID fan is in dirty, ash-laden, hot gas, so it is built for robustness instead. This is a maintenance-driven design choice rather than a thermodynamic one.

---

## A.5 Section 4: Heat recovery components

### Slide 21: The economizer

> **Types:**
> - **Bare Tube:** Plain steel tubes. Used when burning dirty fuels like coal, as plain tubes are less likely to clog with ash and are easier to clean with sootblowers.
> - **Finned Tube:** Tubes with extended metallic fins to dramatically increase heat transfer surface area. Used primarily for clean fuels like natural gas (combined cycle plants).
>
> **Operation:** Intercepts exiting flue gases to pre-heat incoming boiler feedwater. This reduces the sensible heat required inside the main furnace.
>
> **Impact:** Roughly 1 % overall boiler efficiency gain for every 6 °C rise in feedwater temperature.

### Slide 22: Air preheater (APH)

> **Types:**
> - **Recuperative (Tubular):** Hot exhaust gas flows inside tubes, cold combustion air flows outside. Heat transfers across the tube wall. No moving parts.
> - **Regenerative (Rotary / Ljungström):** A massive, slowly rotating corrugated metal wheel. Half the wheel sits in the hot gas stream (absorbing heat), and rotates over into the cold air stream (releasing heat). Highly compact and efficient.
>
> **Operation:** Recovers the final residual heat after the economizer to heat the incoming combustion air before it hits the furnace.
>
> **Impact:** Accelerates combustion, dries wet pulverized coal, and significantly boosts overall efficiency by reducing stack loss.

There is a lower limit on how much heat these two can recover, and it is the acid dew point of the flue gas. If the metal surface falls below roughly 120 to 150 °C, sulphuric acid condenses out of the gas and corrodes the cold end of the air preheater. That is why stack temperatures are not driven down to ambient even though $L_1$, the dry flue gas loss, is the largest single loss in the audit.

### Slide 23: Deaerator

> **Types:**
> - **Spray Type:** Feedwater is atomized into a steam environment.
> - **Tray Type:** Feedwater cascades down a series of staggered trays, breaking into a thin film while steam flows upward.
>
> **Operation:** Acts as an **open feedwater heater**. It mixes extracted turbine steam directly with the condensate. Heating the water to exactly its boiling point lowers gas solubility to zero, safely venting off dissolved oxygen ($O_2$) and carbon dioxide ($CO_2$).
>
> **Impact:** Dual purpose. Provides a crucial stage of regenerative thermodynamic heating (improving efficiency) and prevents catastrophic boiler tube corrosion.

The mechanism is Henry's law: the solubility of a gas in water falls as temperature rises and reaches zero at the boiling point. Heating the condensate to exactly $T_{sat}$ at deaerator pressure therefore drives the dissolved oxygen out, and the small vent at the top of the vessel carries it away. This is the reason the ideal-cycle assumption "leaves the open heater as saturated liquid" is not merely a convenient idealisation; a real deaerator is designed to hit that condition.

---

## A.6 Section 5: Boiler performance analysis

### Slide 25: Heat input

> **Concept:** The total thermal energy introduced into the boiler system by burning fuel.
>
> **1. Heat supplied by fuel ($Q_s$):**
> $$Q_s = m_f \cdot q_h$$
> where $m_f$ = mass of fuel, $q_h$ = higher heating value of fuel (HHV).
>
> **Context:** This is the raw energy available before any losses occur.

### Slide 26: Output metrics, part 1

> **2. Boiler Heating Surface (HS):** The total area in m² through which the heated water and hot gases exchange heat.
>
> **Formula (Horizontal Return Fire Tube Boiler, HRT):**
> $$HS = \tfrac{1}{2}(A_1 + A_2) + \tfrac{2}{3}(A_3 - A_4)$$
> where
> - $A_1 = \pi D L$ (area of shell; $D$ = diameter of shell, $L$ = length)
> - $A_2 = \pi d_i L N$ (inside area of all tubes; $d_i$ = inside diameter, $N$ = number of tubes)
> - $A_3 = \dfrac{\pi D^2}{4}$ (area of the rear head)
> - $A_4 = \dfrac{\pi d_o^2 N}{4}$ (cross-sectional area of tube section; $d_o$ = outside diameter)
>
> **3. Rated Boiler Horsepower:** The manufacturer's rating, equivalent to the heating surface in m² divided by a standard constant.
> $$\text{Rated Bo. HP} = \frac{HS\ \text{[m²]}}{0.91} \quad \text{(water tube)}$$
> $$\text{Rated Bo. HP} = \frac{HS\ \text{[m²]}}{1.1} \quad \text{(fire tube)}$$

The one-half and two-thirds coefficients in the HS formula are empirical allowances for the fraction of each surface that is actually effective, not geometric factors. They are a code convention.

### Slide 27: Output metrics, part 2

> **4. Developed Boiler Horsepower:**
> $$\text{Developed Bo. HP} = \frac{m_s (h_s - h_f)}{35{,}322}$$
> where $m_s$ = mass of steam in kg/hr, $h_s$ = enthalpy of steam in kJ/kg, $h_f$ = enthalpy of feedwater in kJ/kg.
>
> **Context:** This represents the actual heat absorption by the fluid, converted into horsepower (1 Bo. HP = 35,322 kJ/hr).
>
> **5. Percent Rating:**
> $$\%\ \text{Rating} = \frac{\text{Developed Boiler HP}}{\text{Rated Boiler HP}}$$
>
> **Context:** Shows how hard the boiler is being pushed compared to its manufacturer's design rating.
>
> **6. ASME Evaporation Units:**
> $$\text{ASME Evaporation Units} = m_s (h_s - h_f)$$
>
> **Context:** This is the raw heat output, or the rate at which heat is transformed within the boiler.

**A board trap lives here.** Rated boiler horsepower comes from geometry, developed boiler horsepower comes from actual steam production, and they can differ by a factor of two or more. Example A1 below gives a percent rating of 266 %, meaning the boiler is producing more than two and a half times its nameplate rating. That is not an error in the calculation; it reflects that the 0.91 m² per horsepower sizing rule is conservative.

### Slide 28: Factor of evaporation and equivalent evaporation

> **7. Factor of Evaporation (FE):**
> $$FE = \frac{h_s - h_f}{2257}$$
>
> **Context:** The actual heat absorption per kg of steam divided by the latent heat of vaporization of water at 100 °C (2257 kJ/kg). It provides a standard basis for comparing boilers operating at different pressures.
>
> **8. Equivalent Evaporation:**
> $$\text{Equivalent Evaporation} = m_s \cdot FE$$
>
> **Context:** The mass of water that would be evaporated if the heat transferred were applied to water at 100 °C and atmospheric pressure.

### Slide 29: Economy and efficiency

> **9. Actual Specific Evaporation (Boiler Economy):**
> $$\text{Bo. Economy} = \frac{m_s}{m_f} \quad \left[\frac{\text{kg steam}}{\text{kg fuel}}\right]$$
>
> **10. Equivalent Specific Evaporation:**
> $$\text{Equivalent Specific Evaporation} = \text{Bo. Economy} \times FE = \frac{m_s}{m_f} \times FE$$
>
> **11. Boiler Efficiency (Overall Thermal Efficiency), no reheater or blowdown:**
> $$\eta_B = \frac{m_s (h_s - h_f)}{m_f\, q_h}$$
>
> **Context:** The most critical performance metric. It is the ratio of useful heat output (energy added to the steam) to the total heat input from the fuel. It measures the ability of the boiler to transfer heat from the furnace to the water/steam.

### Slide 30: Advanced efficiencies

> **12. Net Boiler Efficiency:**
> $$\eta_{B,net} = \frac{m_s(h_s - h_f) - \text{Energy consumed by accessories}}{m_f\, q_h}$$
>
> **Context:** Accounts for the parasitic load (auxiliary power) required to run the boiler's own equipment (fans, pumps, pulverizers).
>
> **13. Boiler and Furnace Efficiency:**
> $$\eta_{BF} = \frac{m_s(h_s - h_f)}{m_f\, q_h - m_{ash}\, q_{h,ash}}$$
>
> **Context:** A more refined efficiency that accounts for unburned carbon lost in the ash.
>
> **14. Grate Efficiency:**
> $$\eta_{grate} = 1 - \frac{q_{ash}}{q_h}$$
>
> **Context:** Specifically measures the effectiveness of the combustion process on a stoker grate, highlighting losses due to combustible material remaining in the ash.

**Reading the three refinements.** Each of the last three moves a different loss out of the "boiler's fault" column. The net efficiency charges the boiler for its own auxiliaries. The boiler-and-furnace efficiency excuses the boiler for fuel that never burned, by removing that energy from the denominator. The grate efficiency isolates the combustion equipment. Which one a problem wants is determined by which denominator it hands you, so read the given data before choosing a formula.

---

## A.7 Section 6: Boiler energy balance (energy audit)

![[indirect_method.jpeg]]
*Deck 2, slide 35.*

### Slide 32: Introduction

> - **The Goal:** To understand exactly where every unit of heat energy from the fuel goes.
> - **The Principle:** Based on the First Law of Thermodynamics (Conservation of Energy).
>   - Heat In (Fuel) = Heat Out (Useful Steam) + Total Heat Losses

### Slide 33: Two approaches

> To conduct an energy audit, engineers calculate boiler efficiency using two distinctly different methods:
> - The Direct Method (Input-Output Method)
> - The Indirect Method (Heat Loss Method)

### Slide 34: The direct method

> **Concept:** Simply measures what you put in versus what you get out. It treats the boiler as a "black box."
>
> $$\eta_{direct} = \frac{m_s(h_s - h_f)}{m_f \cdot GCV} \times 100$$
>
> **Parameters Required:**
> - $m_s$: quantity of steam generated (kg/hr)
> - $m_f$: quantity of fuel consumed (kg/hr)
> - $h_s$, $h_f$: enthalpies of steam and feedwater
> - $GCV$: gross calorific value of fuel
>
> **Pros and Cons:** Quick and simple, but provides zero diagnostic value (tells you if you are losing efficiency, but not why).

### Slide 35: The indirect method

> **Concept:** Instead of measuring the useful output, this method measures all the individual energy losses and subtracts them from 100 %.
>
> $$\eta_{indirect} = 100\ \% - (L_1 + L_2 + L_3 + L_4 + L_5 + L_6 + L_7 + L_8)$$
>
> **The Power of the Indirect Method:** It forces the engineer to identify and quantify exactly where the thermal energy is escaping, directly highlighting areas for maintenance or operational tuning.

### Slides 36 to 39: The eight losses in full

> **$L_1$: Heat loss due to dry flue gas** (the greatest boiler loss)
> $$L_1 = \frac{m \times C_p \times (T_f - T_a)}{GCV\ \text{of fuel}} \times 100$$
> where $m$ is mass of dry flue gas, $C_p$ is specific heat of flue gas, $T_f$ is flue gas temperature, $T_a$ is ambient temperature.
>
> **$L_2$: Heat loss due to evaporation of water formed from $H_2$ in fuel**
> $$L_2 = \frac{9 \times H_2 \times \left[584 + C_p (T_f - T_a)\right]}{GCV\ \text{of fuel}} \times 100$$
> where $H_2$ is kg of hydrogen in fuel, $C_p$ is specific heat of superheated steam, 584 is latent heat of vaporization.
>
> **$L_3$: Heat loss due to moisture present in fuel**
> $$L_3 = \frac{M \times \left[584 + C_p(T_f - T_a)\right]}{GCV\ \text{of fuel}} \times 100$$
> where $M$ is kg of moisture in fuel.
>
> **$L_4$: Heat loss due to moisture present in air**
> $$L_4 = \frac{AAS \times \text{humidity factor} \times C_p \times (T_f - T_a)}{GCV\ \text{of fuel}} \times 100$$
> where $AAS$ is actual mass of air supplied per kg of fuel, and the humidity factor is kg of water per kg of dry air.
>
> **$L_5$: Heat loss due to incomplete combustion (carbon to CO)**
> $$L_5 = \frac{\%CO \times C}{\%CO + \%CO_2} \times \frac{5744}{GCV\ \text{of fuel}} \times 100$$
> where $C$ is carbon content (kg/kg of fuel). If using ppm: $L_5 = CO_{ppm} \times 5744$.
>
> **$L_6$: Heat loss due to radiation and convection**
> Rule-of-thumb assumptions: power station boilers 0.4 to 1 %; industrial water tube 2 to 3 %.
> $$L_6 = 0.548\left[\left(\frac{T_s}{55.55}\right)^4 - \left(\frac{T_a}{55.55}\right)^4\right] + 1.957\,(T_s - T_a)^{1.25} \times \sqrt{\frac{196.85\,V_m + 68.9}{68.9}}$$
> where $V_m$ is wind velocity (m/s), $T_s$ is surface temperature (K), $T_a$ is ambient temperature (K). Result in W/m².
>
> **$L_7$: Heat loss due to unburnt in fly ash (%)**
> $$L_7 = \frac{\text{Total ash collected per kg of fuel burnt} \times \text{GCV of fly ash}}{GCV\ \text{of fuel}} \times 100$$
>
> **$L_8$: Heat loss due to unburnt in bottom ash (%)**
> $$L_8 = \frac{\text{Total ash collected per kg of fuel burnt} \times \text{GCV of bottom ash}}{GCV\ \text{of fuel}} \times 100$$
>
> **If heat loss to radiation is not given:**
> $$\text{Unaccounted Loss} = \text{HHV of fuel} - (\text{Useful Heat Output} + \text{Calculated Losses})$$

**Note on the 584.** That is the latent heat of vaporisation in kcal/kg, not kJ/kg. The $L_2$ and $L_3$ formulas are written in kcal units throughout, which is consistent with GCV being quoted in kcal/kg in the worked example. Do not mix a kJ/kg GCV into these two expressions. The first term inside the bracket accounts for evaporating the water; the second accounts for superheating that vapour up to flue gas temperature.

**Note on $L_2$ and the factor of 9.** Burning 1 kg of hydrogen produces 9 kg of water, from the stoichiometry $2H_2 + O_2 \rightarrow 2H_2O$ with molar masses 4 and 36. This loss is unavoidable in any hydrogen-containing fuel and is precisely the difference between the higher and lower heating values.

### Slide 40: Conclusion and plant optimization

> **The Engineer's Job:** A plant engineer conducts regular energy audits using the Indirect Method to monitor $L_1$ through $L_8$.
>
> **Practical Examples:**
> - If $L_1$ (flue gas loss) is too high → Clean the Air Preheater or Economizer tubes to improve heat transfer.
> - If $L_8$ (unburnt bottom ash) is too high → Tune the coal pulverizing mills for a finer grind to ensure complete combustion in suspension.

---

## A.8 Worked Example A1: boiler rating and equivalent evaporation

### Statement (Deck 2, slide 41)

> A steam generator having 153.4 m² of heating surface has a steaming capacity of 6800 kg/hr. Steam is generated at 1.75 MPa and 250 °C from 138 °C feedwater. Determine:
> a. manufacturer's rated boiler horsepower
> b. operating boiler horsepower
> c. percentage rating
> d. equivalent evaporation

### Solution (slides 42–43)

**Given.** $HS = 153.4$ m², $m_s = 6800$ kg/hr, steam at 1.75 MPa and 250 °C, feedwater at 138 °C.

**Properties.**
- Enthalpy of feedwater at 138 °C: $h_1 \approx 580.5$ kJ/kg (from steam tables)
- Enthalpy of superheated steam at 1.75 MPa and 250 °C: $h_2 = 2913.8$ kJ/kg (from REFPROP)
- Latent heat of evaporation from and at 100 °C: $h_{fg} = 2257$ kJ/kg
- Standard heat rate for 1 boiler horsepower: 35,322 kJ/hr

**a. Manufacturer's rated boiler horsepower.** Using the metric equivalent of 0.91 m² per boiler hp:
$$\text{Rated BoHP} = \frac{153.4}{0.91} = \mathbf{168.57\ \text{hp}}$$

**b. Operating (developed) boiler horsepower.** Total heat absorbed by the steam per hour:
$$Q_s = m_s(h_2 - h_1) = 6800 \times (2913.8 - 580.5) = 15{,}866{,}440\ \text{kJ/hr}$$
$$\text{Operating BoHP} = \frac{15{,}866{,}440}{35{,}322} = \mathbf{449.19\ \text{hp}}$$

**c. Percentage rating.**
$$\%\ \text{Rating} = \frac{449.19}{168.57} \times 100 = \mathbf{266.47\ \%}$$

**d. Equivalent evaporation.**
$$\text{Equivalent Evaporation} = \frac{Q_s}{2257} = \frac{15{,}866{,}440}{2257} = \mathbf{7029.88\ \text{kg/hr}}$$

### Notes

**The 138 °C feedwater enthalpy.** The deck uses 580.5 kJ/kg. The compressed-liquid approximation $h \approx c_p T = 4.187 \times 138 = 577.8$ kJ/kg is close, and $h_f$ at 138 °C from the saturation table is about 580.4 kJ/kg. Either route gets you within half a percent. This is the standard approximation "compressed liquid enthalpy equals $h_f$ at the same temperature," which is accurate for water at moderate pressures.

**Reading the 266 % rating.** The boiler is developing 449 hp against a nameplate of 169 hp. The equivalent evaporation of 7030 kg/hr against an actual steaming rate of 6800 kg/hr means the factor of evaporation is $7029.88/6800 = 1.034$, so each kilogram of steam absorbed slightly more heat than the reference 2257 kJ/kg. Both of those cross-checks are worth running when the numbers look surprising.

---

## A.9 Worked Example A2: heating surface contributions

### Statement (Deck 2, slide 44)

> A steam generator equipped with a superheater and economizer received feedwater at 141 °C. After temperature rise to 163 °C in the economizer the water entered the boiler and was evaporated at 4.5 MPa, 97 % dry. It passes through a superheater at 480 °C and 4.4 MPa. What percent of the total heat did each of the surfaces contribute?

### Solution (slides 45–46)

**Property estimations.** Using $h \approx c_p T$ for compressed liquid, with $c_p = 4.187$ kJ/kg·°C.

**State 1 (entering economizer):** feedwater at 141 °C
$$h_1 \approx 4.187 \times 141 = 590.37\ \text{kJ/kg}$$

**State 2 (entering boiler):** feedwater at 163 °C
$$h_2 \approx 4.187 \times 163 = 682.48\ \text{kJ/kg}$$

**State 3 (leaving boiler):** wet steam at 4.5 MPa, 97 % dry ($x = 0.97$). From steam tables, $h_f = 1087.5$ kJ/kg, $h_{fg} = 1712.9$ kJ/kg:
$$h_3 = h_f + x\,h_{fg} = 1087.5 + 0.97(1712.9) = 2749.0\ \text{kJ/kg}$$

**State 4 (leaving superheater):** superheated steam at 4.4 MPa, 480 °C:
$$h_4 \approx 3396.3\ \text{kJ/kg}$$

**Heat per kg of steam.**
$$q_{total} = h_4 - h_1 = 3396.3 - 590.37 = 2805.93\ \text{kJ/kg}$$
$$q_{econ} = h_2 - h_1 = 682.48 - 590.37 = 92.11\ \text{kJ/kg}$$
$$q_{boiler} = h_3 - h_2 = 2749.0 - 682.48 = 2066.52\ \text{kJ/kg}$$
$$q_{super} = h_4 - h_3 = 3396.3 - 2749.0 = 647.30\ \text{kJ/kg}$$

**Percentage contributions.**
$$\text{Economizer} = \frac{92.11}{2805.93} \times 100 = \mathbf{3.28\ \%}$$
$$\text{Boiler} = \frac{2066.52}{2805.93} \times 100 = \mathbf{73.65\ \%}$$
$$\text{Superheater} = \frac{647.30}{2805.93} \times 100 = \mathbf{23.07\ \%}$$

### Notes

**On the compressed-liquid approximation used here.** The deck uses $h = c_p T$ rather than $h_f$ at the stated temperature. At 141 °C the saturation table gives $h_f \approx 593.7$ kJ/kg against the approximation's 590.37, a difference of about 0.6 %. Because the economizer contribution is a small difference between two large numbers, that approximation has a proportionally larger effect on the economizer percentage than on the others. If your problem set asks for this style of calculation, using $h_f$ from the table is the more defensible choice, and worth stating either way.

**On the small pressure drop.** The problem drops from 4.5 MPa in the boiler to 4.4 MPa at the superheater outlet, which is a realistic frictional pressure loss across the superheater tubes. It has almost no effect on enthalpy but it is a detail worth noticing, since an ideal-cycle analysis would have treated the boiler as strictly isobaric.

**The result is the useful takeaway.** Roughly three-quarters of the heat goes into evaporation, roughly a quarter into superheating, and only about 3 % into the economizer. The economizer is a small heat duty that nonetheless pays for itself, because its heat comes from flue gas that was otherwise going up the stack.

---

## A.10 Worked Example A3: coal consumption from factor of evaporation

### Statement (Deck 2, slide 47)

> Two boilers are operating steadily on 91,000 kg of coal contained in a bunker. One boiler is producing 1591 kg of steam per hour at 1.2 factor of evaporation and an efficiency of 65 %, and another boiler produces 1364 kg of steam per hour at 1.15 factor of evaporation and an efficiency of 60 %. How many hours will the coal in the bunker run the boilers if the heating value of coal is 7590 kcal/kg?

### Solution (slides 47–49)

**Given.** Total coal = 91,000 kg; heating value $HV = 7590$ kcal/kg.

Conversion: $7590 \times 4.184 = 31{,}756.56$ kJ/kg. Latent heat baseline at 100 °C = 2257 kJ/kg.

**Boiler 1.** $m_{s1} = 1591$ kg/hr, $FE = 1.2$, $\eta = 0.65$.

Heat absorbed by steam:
$$Q_{s1} = m_{s1} \times FE \times 2257 = 1591 \times 1.2 \times 2257 = 4{,}309{,}015.2\ \text{kJ/hr}$$

Total heat input required:
$$Q_{in1} = \frac{4{,}309{,}015.2}{0.65} = 6{,}629{,}254.15\ \text{kJ/hr}$$

Coal rate:
$$m_{f1} = \frac{6{,}629{,}254.15}{31{,}756.56} = 208.75\ \text{kg/hr}$$

**Boiler 2.** $m_{s2} = 1364$ kg/hr, $FE = 1.15$, $\eta = 0.60$.

$$Q_{s2} = 1364 \times 1.15 \times 2257 = 3{,}540{,}329.8\ \text{kJ/hr}$$
$$Q_{in2} = \frac{3{,}540{,}329.8}{0.60} = 5{,}900{,}549.67\ \text{kJ/hr}$$
$$m_{f2} = \frac{5{,}900{,}549.67}{31{,}756.56} = 185.81\ \text{kg/hr}$$

**Total time to exhaust the bunker.**
$$m_{f,total} = 208.75 + 185.81 = 394.56\ \text{kg/hr}$$
$$\text{Time} = \frac{91{,}000}{394.56} = \mathbf{230.64\ \text{hours}}$$

### Notes

**Why the factor of evaporation shortcut works.** $FE = (h_s - h_f)/2257$ by definition, so $m_s \times FE \times 2257 = m_s(h_s - h_f)$, which is the heat absorbed. Being given $FE$ instead of the steam and feedwater enthalpies is equivalent information, and it lets you skip the table lookup entirely. Recognising that equivalence is the point of the problem.

**A small arithmetic slip in the source.** The deck prints $Q_{s1} = 1591 \times 1.2 \times 2257 = 4{,}309{,}015.2$ kJ/hr. The product is actually 4,309,064.4 kJ/hr. The error is about one part in ninety thousand and does not change the coal rate to two decimals, so the final answer of 230.64 hours stands. Worth noting only so you are not confused if your calculator disagrees with the slide.

**On the kcal conversion.** The deck uses 4.184 kJ/kcal here but 4.1868 in Deck 1 Example 1. Both are in circulation; the difference is about 0.07 % and will not change a board answer. Pick one and stay with it inside a single problem.

**Sanity check.** The boiler economy for boiler 1 is $1591/208.75 = 7.6$ kg steam per kg coal, which is a plausible figure for a high-heating-value coal at 65 % efficiency.

---

## A.11 Worked Example A4: boiler efficiency by the indirect method

### Statement (Deck 2, slide 50)

> **Boiler Efficiency Calculation (Coal Fired).** Find the boiler efficiency in %.
>
> | Parameter | Value |
> |---|---|
> | Fuel firing rate | 5599.17 kg/hr |
> | Steam generation rate | 21,937.5 kg/hr |
> | Steam pressure | 43 kg/cm² (g) |
> | Steam temperature | 377 °C |
> | Feedwater temperature | 96 °C |
> | %CO₂ in flue gas | 14 % |
> | %CO in flue gas | 0.55 % |
> | Average flue gas temperature | 190 °C |
> | Ambient temperature | 31 °C |
> | Humidity in ambient air | 0.0204 kg/kg dry air |
> | Surface temperature of boiler | 70 °C |
> | Wind velocity around the boiler | 3.5 m/s |
> | Total surface area of boiler | 90 m² |
> | GCV of bottom ash | 800 kcal/kg |
> | GCV of fly ash | 452.5 kcal/kg |
> | Ratio of bottom ash to fly ash | 90:10 |
>
> **Fuel analysis (%):** Ash 8.63, Moisture 31.6, Carbon 41.65, Hydrogen 2.0413, Nitrogen 1.6, Oxygen 14.48. GCV of coal = 3501 kcal/kg.

### Solution (slides 51–59)

#### Step 1: Theoretical air requirement

$$\text{Theoretical air} = \frac{(11.6 \times C) + 34.8 \times (H_2 - O_2/8) + (4.35 \times S)}{100}\ \left[\frac{\text{kg}}{\text{kg coal}}\right]$$

$$= \frac{(11.6 \times 41.65) + 34.8 \times (2.0413 - 14.48/8) + (4.35 \times 0)}{100} = \mathbf{4.91\ \text{kg/kg coal}}$$

#### Step 2: Theoretical $CO_2$ percentage

$$(CO_2)_t = \frac{\text{Moles of C}}{\text{Moles of } N_2 + \text{Moles of C}}$$

Moles of $N_2$:
$$= \frac{\text{Wt of } N_2 \text{ in theoretical air}}{\text{Mol. wt of } N_2} + \frac{\text{Wt of } N_2 \text{ in fuel}}{\text{Mol. wt of } N_2} = \frac{4.91 \times 77/100}{28} + \frac{0.016}{28} = 0.1356$$

Moles of C:
$$= \frac{0.4165}{12} = 0.0347$$

$$(CO_2)_t = \frac{0.0347}{0.1356 + 0.0347} = \mathbf{20.38\ \%}$$

#### Step 3: Excess air supplied

Actual $CO_2$ measured in flue gas = 14.0 %.

$$\%\ EA = \frac{7900 \times \left[(CO_2)_t - (CO_2)_a\right]}{(CO_2)_a \times \left[100 - (CO_2)_t\right]} = \frac{7900 \times (20.38 - 14)}{14 \times (100 - 20.38)} = \mathbf{45.22\ \%}$$

#### Step 4: Actual mass of air supplied

$$AAS = (1 + EA/100) \times \text{theoretical air} = (1 + 0.4522) \times 4.91 = \mathbf{7.13\ \text{kg/kg coal}}$$

#### Step 5: Actual mass of dry flue gas

$$m = \text{mass of } CO_2 + \text{mass of } N_2 \text{ in fuel} + \text{mass of } N_2 \text{ in combustion air} + \text{mass of } O_2 \text{ in flue gas}$$

$$m = \frac{0.4165 \times 44}{12} + 0.016 + \frac{7.13 \times 77}{100} + \frac{(7.13 - 4.91) \times 23}{100} = \mathbf{7.54\ \text{kg/kg coal}}$$

#### Step 6: The eight losses

**$L_1$, dry flue gas** (with $C_p$ of flue gas = 0.23 kcal/kg·°C):
$$L_1 = \frac{7.54 \times 0.23 \times (190 - 31)}{3501} \times 100 = \mathbf{7.88\ \%}$$

**$L_2$, water formed from $H_2$ in fuel:**
$$L_2 = \frac{9 \times 0.02041 \times \left[584 + 0.45(190 - 31)\right]}{3501} \times 100 = \mathbf{3.44\ \%}$$

**$L_3$, moisture in fuel:**
$$L_3 = \frac{0.316 \times \left[584 + 0.45(190 - 31)\right]}{3501} \times 100 = \mathbf{5.92\ \%}$$

**$L_4$, moisture in air:**
$$L_4 = \frac{7.13 \times 0.0204 \times 0.45 \times (190 - 31)}{3501} \times 100 = \mathbf{0.30\ \%}$$

**$L_5$, partial conversion of C to CO:**
$$L_5 = \frac{0.55 \times 0.4165}{0.55 + 14} \times \frac{5744}{3501} \times 100 = \mathbf{2.58\ \%}$$

**$L_6$, radiation and convection.** With $T_s = 343$ K and $T_a = 304$ K:
$$= 0.548 \left[(343/55.55)^4 - (304/55.55)^4\right] + 1.957(343 - 304)^{1.25} \times \sqrt{\frac{196.85 \times 3.5 + 68.9}{68.9}}$$
$$= 305.45\ \text{W/m² (radiation)} + 632.41\ \text{W/m² (convection)} = 937.86\ \text{W/m²}$$
$$= 937.86 \times 0.86 = 806.56\ \text{kcal/hr·m²}$$

Total radiation and convection loss per hour:
$$= 806.56 \times 90 = 72{,}590.4\ \text{kcal/hr}$$

As a percentage:
$$L_6 = \frac{72{,}590.4 \times 100}{3501 \times 5599.17} = \mathbf{0.37\ \%}$$

**$L_7$, unburnt in fly ash.** Ash in coal = 8.63 %, bottom-to-fly ratio 90:10, GCV of fly ash 452.5 kcal/kg:
$$\text{Fly ash per kg coal} = 0.1 \times 0.0863 = 0.00863\ \text{kg}$$
$$\text{Heat loss} = 0.00863 \times 452.5 = 3.905\ \text{kcal/kg coal}$$
$$L_7 = \frac{3.905 \times 100}{3501} = \mathbf{0.11\ \%}$$

**$L_8$, unburnt in bottom ash.** GCV of bottom ash 800 kcal/kg:
$$\text{Bottom ash per kg coal} = 0.9 \times 0.0863 = 0.07767\ \text{kg}$$
$$\text{Heat loss} = 0.07767 \times 800 = 62.136\ \text{kcal/kg coal}$$
$$L_8 = \frac{62.136 \times 100}{3501} = \mathbf{1.77\ \%}$$

#### Final efficiency (slide 58)

$$\eta_{indirect} = 100 - (7.88 + 3.44 + 5.92 + 0.30 + 2.58 + 0.37 + 0.11 + 1.77)$$
$$= 100 - 22.37 = \mathbf{77.63\ \%}$$

#### Summary table (slide 59)

| Input / Output Parameter | kcal per kg of coal | % |
|---|---|---|
| **Heat input** | 3501 | 100 |
| 1. Dry flue gas, $L_1$ | 275.88 | 7.88 |
| 2. Loss due to hydrogen in fuel, $L_2$ | 120.43 | 3.44 |
| 3. Loss due to moisture in fuel, $L_3$ | 207.26 | 5.92 |
| 4. Loss due to moisture in air, $L_4$ | 10.50 | 0.30 |
| 5. Partial combustion of C to CO, $L_5$ | 90.33 | 2.58 |
| 6. Surface heat losses, $L_6$ | 12.96 | 0.37 |
| 7. Loss due to unburnt in fly ash, $L_7$ | 3.91 | 0.11 |
| 8. Loss due to unburnt in bottom ash, $L_8$ | 62.14 | 1.77 |
| **Boiler efficiency** | | **77.63** |

### Notes on Example A4

**Constants the deck uses without stating them.** Four values appear in the arithmetic that are not in the given data:
- $C_p$ of dry flue gas = 0.23 kcal/kg·°C (used in $L_1$)
- $C_p$ of superheated steam = 0.45 kcal/kg·°C (used in $L_2$, $L_3$, $L_4$)
- Latent heat of vaporisation = 584 kcal/kg (used in $L_2$, $L_3$)
- Air composition by mass: 77 % nitrogen, 23 % oxygen

Write these down as part of your method; a problem that omits them expects you to supply them.

**On the 7900 in the excess air formula.** That constant is $79 \times 100$, where 79 is the volumetric percentage of nitrogen in air. The expression is a standard Orsat-based correlation for excess air from measured $CO_2$, and it is worth recognising rather than deriving under time pressure.

**On the 5744 in $L_5$.** That is the heat released, in kcal, when 1 kg of carbon burns to CO rather than to $CO_2$; equivalently it is the energy still locked up in the CO. Complete combustion of carbon releases about 8080 kcal/kg, and combustion to CO only about 2430 kcal/kg, so the shortfall is roughly 5650 to 5744 kcal/kg depending on the reference used.

**On the 0.86 conversion in $L_6$.** That converts W/m² to kcal/hr·m². Since 1 W = 0.86 kcal/hr, the factor is correct.

**A duplication in the source.** Slides 52 and 53 of Deck 2 are the same slide, with slide 52 truncated mid-calculation and slide 53 completing it. Nothing is missing; the content above is the complete version.

**What the audit tells you.** The largest single loss is $L_1$, the dry flue gas at 7.88 %, which is the general case and the reason air preheaters and economizers exist. The second largest is $L_3$, moisture in fuel at 5.92 %, driven by this coal's 31.6 % moisture content, which is very high. That is a fuel-quality problem, not an equipment problem, and no amount of tuning will fix it. Distinguishing losses you can act on from losses you cannot is the practical purpose of running the audit.

### Slide 60: What comes next in the course

> To be continued. Next topic: Steam Turbine/Engine, Condenser, Feedwater Pump and Draft System.

---

# Appendix B: Plant Types and Course Context

*Deck 1, slides 1 to 24, extracted. Background rather than problem-set material, but it is the framing the course opens with and it is worth having in one place.*

## B.1 Why study power plants (slide 2)

> Every light switch, every air conditioner, every electric vehicle charger traces back to a power plant. In the Philippines, the Sual Power Station (Pangasinan) and Masinloc Thermal Plant (Zambales) supply megawatts to Luzon daily.
>
> Power plant engineering is the capstone of mechanical engineering. It unifies everything you've studied into one real-world system.

## B.2 The industrial revolution (slides 3 to 5)

> **The Shift from Muscle to Machine:** Before the 18th century, energy was limited to human, animal, wind, and basic water power. The Industrial Revolution changed everything with the advent of the steam engine.
>
> **Birth of Centralized Power:** Early factories generated their own mechanical power, which eventually evolved into the concept of centralized electricity generation in the late 19th century (e.g., Thomas Edison's Pearl Street Station).
>
> **The Engineering Evolution:** Studying this history shows the transition from inefficient, localized coal burning to the highly complex, optimized, and diverse grid systems we use today.

## B.3 Powering Central Luzon (slides 6 to 9)

> **Pantabangan-Masiway Hydroelectric Power Plant (Nueva Ecija):** This 132-MW complex is a perfect local example because it serves a dual purpose: generating renewable energy and providing crucial irrigation to the vast rice fields of Central Luzon.
>
> **Limay and Mariveles Power Plants (Bataan):** Both are massive 600-MW coal-fired thermal plants utilizing modern Circulating Fluidized Bed (CFB) technology to generate electricity.
>
> **Arayat and Mexico Solar Farms (Pampanga):** Existing solar farms generating 115 MW and 42 MW respectively, highlighting the shift toward clean energy in the region.
>
> **Bataan Nuclear Power Plant (Morong, Bataan):** Completed in 1984 for over US$2.3 billion, it was never fueled or commissioned due to safety concerns following the Chernobyl disaster and political controversies. It remains a fascinating engineering case study in site selection (as it was built near Mount Natib, a caldera volcano) and national energy policy.

## B.4 Grading and final project (slide 10)

> **Power Plant Simulation and Comparative Analysis**
>
> **Objective:** To bridge theoretical thermodynamics with applied engineering software. Your group will model an assigned power plant cycle, establish baseline manual calculations, simulate the identical cycle in DWSIM, and analyze the variances between theoretical and simulated performance.
>
> **Key Deliverables:**
> 1. A working DWSIM simulation file (.dwsim)
> 2. A formal engineering report adhering strictly to the required format
> 3. A documentation of manual calculations
> 4. Final oral presentation
>
> **Grading System:** Quiz 40 %, Problem Sets 30 %, Exam/Final Project 30 %. Passing grade 70 %.

The final project asks for manual calculations first and simulation second, and for an analysis of the variance between them. That ordering matters: the hand calculation is the reference against which the simulation is checked, not the other way around, and the five days of work in this pack are what produce the reference.

## B.5 Conventional power plants (slides 12 to 17)

> Power plants can be classified into two: **Non-Renewable (Conventional)** and **Renewable**.
>
> **1. Steam Power Plant (Thermal):** Operates on the Rankine cycle. This base-load plant burns fossil fuels (coal, heavy fuel oil) to heat water in a boiler, producing high-pressure, high-temperature superheated steam. This steam expands through a steam turbine to generate work before being condensed back into liquid water and pumped back to the boiler.
>
> **2. Diesel Power Plant:** Operates on the Diesel cycle using internal combustion engines. They are highly responsive and can be brought online quickly, making them ideal for peaking power, emergency standby generation, or supplying power to isolated off-grid areas.
>
> **3. Gas Turbine Power Plant:** Operates on the Brayton cycle. Ambient air is drawn in and compressed, mixed with fuel (typically natural gas), and ignited in a combustion chamber. The resulting high-temperature, high-pressure exhaust gases expand through a gas turbine. These are often used for peaking plants due to their rapid start-up capabilities.
>
> **4. Combined Cycle Power Plant (CCPP):** A high-efficiency system that couples two thermodynamic cycles. It uses a gas turbine (Brayton cycle) as the topping cycle. The high-temperature exhaust gas from the turbine is then routed through a Heat Recovery Steam Generator (HRSG) to produce steam, which drives a steam turbine (Rankine cycle) as the bottoming cycle.
>
> **5. Nuclear Power Plant (Conventional):** Functions similarly to a standard thermal plant operating on a Rankine cycle, but the heat source is nuclear fission (typically Uranium-235) in a reactor core rather than the chemical combustion of fossil fuels.

## B.6 Renewable power plants (slides 18 to 24)

> **6. Hydro-Electric Power Plant:** Converts the potential and kinetic energy of moving water into mechanical shaft work. High-head plants utilize impulse turbines (like Pelton wheels) governed by high fluid velocity, while low-to-medium-head plants use reaction turbines (like Francis or Kaplan) which rely on pressure drops across the turbine blades.
>
> **7. Geothermal Power Plant:** Utilizes natural thermal energy from the earth's crust. Depending on the resource temperature and fluid state, these plants can operate as dry steam, flash steam (where high-pressure hot water is vaporized by a drop in pressure), or binary cycle plants (where lower-temperature geothermal fluid heats a secondary working fluid with a lower boiling point via an organic Rankine cycle).
>
> **8. Solar Power Plant:**
> - **Solar Photovoltaic (PV):** Converts sunlight directly into electricity using semiconductor materials via the photoelectric effect.
> - **Concentrated Solar Power (CSP):** Uses mirrors or lenses to concentrate a large area of sunlight onto a receiver, generating heat to drive a standard thermal power cycle (often Rankine).
>
> **9. Wind Power Plant:** Converts the kinetic energy of wind into mechanical energy. The rotor blades act as airfoils, utilizing aerodynamic lift and drag forces (governed by fluid mechanics principles) to turn a rotor connected to a generator.
>
> **10. Tidal Power Plant:** Harnesses energy from the natural rise and fall of ocean tides. This can be achieved through tidal barrages (utilizing the potential energy difference across a dam) or tidal stream generators (functioning similarly to underwater wind turbines, capturing kinetic energy).
>
> **11. Biomass Power Plant:** Generates power by combusting organic matter (wood, agricultural waste) or converting it into biogas. The thermal energy produced is typically used to boil water and drive a steam turbine in a standard Rankine cycle.
>
> **12. OTEC (Ocean Thermal Energy Conversion):** Exploits the temperature gradient between warmer surface ocean water and colder deep seawater. It typically operates on a closed-loop organic Rankine cycle, using a low-boiling-point working fluid (like ammonia) to drive a turbine.

**A pattern worth noticing across that list.** Of the twelve plant types, seven ultimately run a Rankine cycle: steam, nuclear, geothermal binary, CSP, biomass, OTEC, and the bottoming half of a combined cycle. What varies is the heat source and, in the low-temperature cases, the working fluid. That is the reason the Rankine cycle carries so much weight in this course and in the board exam.

## B.7 Thermodynamic review, systems (Deck 1, slides 31 to 35)

### Slide 31: Open systems

> **Definition:** An open system, often referred to as a Control Volume, is a specifically defined region in space chosen for thermodynamic analysis.
>
> **The Key Distinction:** Unlike a closed system (where only energy can cross the boundary), in an open system, both mass and energy (in the form of heat and work) can cross the system boundary (the control surface).

### Slide 32: Examples of open systems in power plants

> **Pumps (feedwater pumps, condensate pumps):** They do work on a liquid working fluid to increase its pressure. Mass flows continuously in at a low pressure and out at a high pressure.
> $$-w_{in} = h_e - h_i \quad \text{(adiabatic, neglecting } \Delta KE \text{ and } \Delta PE)$$
>
> **Compressors:** Similar to pumps, but they operate on gases (like the air intake in a gas turbine power plant). They require a significant amount of work input to compress the gas.
>
> **Condensers:** A heat exchanger acting as a heat sink. Exhaust steam from the turbine enters the condenser, where it releases heat to a cooling medium (like river water or a cooling tower loop) and exits as liquid condensate.
> $$q_{out} = h_e - h_i \quad (w = 0)$$
>
> **Throttling Valves (Expansion Valves):** Used to control flow or drop the pressure of a fluid without extracting any work or transferring heat.
> $$h_e = h_i \quad \text{(isenthalpic)}$$
>
> **Nozzles:** Specially shaped passages (often found just before the turbine blades) designed to accelerate the working fluid to a high velocity, converting the fluid's enthalpy into kinetic energy.
> $$h_i = h_e + \frac{V_e^2}{2} \quad \text{(inlet velocity negligible)}$$

### Slides 34 to 35: Closed systems

> **Definition:** A closed system, also known as a control mass, consists of a fixed amount of mass.
>
> **The Key Distinction:** In a closed system, energy (in the form of heat and work) can cross the system boundary, but mass cannot. The volume of a closed system does not have to be fixed; the boundary can move or deform (like a piston moving in a cylinder).
>
> **First Law Application:** Because mass does not flow in or out, there is no flow work ($Pv$) to account for. The First Law simplifies significantly to focus on internal energy ($U$):
> $$Q - W = \Delta U$$
>
> **Examples in Power Generation:** While large-scale power plant components (turbines, boilers) are analyzed as open, steady-flow systems, closed systems are still highly relevant, particularly when looking at specific cycles or testing equipment. **Piston-Cylinder Assembly (Diesel Power Plant):** During the compression and expansion (power) strokes of an internal combustion engine, both the intake and exhaust valves are completely shut. The trapped air-fuel mixture acts as a perfect closed system while it undergoes compression and combustion.

### Slides 38 to 39: The other two cycles, for contrast

**Ideal Brayton cycle (gas turbine).** Uses an ideal gas, so no vapour dome. Two isentropic and two isobaric processes.

> - **1-2 Isentropic Compression (Compressor):** Air is drawn in and compressed. P–v: a steep curve up and to the left. T–s: a vertical line moving upward.
> - **2-3 Isobaric Heat Addition (Combustion Chamber):** Fuel is burned, adding heat at constant pressure. P–v: horizontal to the right. T–s: an upward curve to the right along a constant-pressure line.
> - **3-4 Isentropic Expansion (Turbine):** Hot gases expand, providing work to drive the compressor and the generator. P–v: a curve sweeping down and to the right. T–s: a vertical line downward.
> - **4-1 Isobaric Heat Rejection (Exhaust):** Hot exhaust is vented to atmosphere. P–v: horizontal left back to state 1. T–s: a downward curve moving left.

**Ideal Diesel cycle (diesel plant).** An internal combustion cycle, modelled as a closed system using air-standard assumptions.

> - **1-2 Isentropic Compression (Compression Stroke):** The piston compresses the air, significantly raising its temperature.
> - **2-3 Isobaric Heat Addition (Fuel Injection / Power Stroke Part 1):** Fuel is injected and auto-ignites. The piston begins expanding just fast enough to keep pressure constant while heat is added.
> - **3-4 Isentropic Expansion (Power Stroke Part 2):** The hot gases continue pushing the piston down, doing work.
> - **4-1 Isometric/Isochoric Heat Rejection (Exhaust Stroke):** The exhaust valve opens, and pressure drops instantly while volume is briefly held constant. On a T–s diagram, constant volume lines are steeper than constant pressure lines.

---

# Appendix C: Consolidated Formula Sheet

## C.1 Fixing states

$$x = \frac{s - s_f}{s_{fg}} = \frac{h - h_f}{h_{fg}} = \frac{v - v_f}{v_{fg}}, \qquad \phi = \phi_f + x\,\phi_{fg}$$

Superheated versus wet test at a given pressure: compare $s$ against $s_g$. If $s > s_g$, superheated. If $s_f < s < s_g$, wet.

Interpolation: $\psi = \psi_1 + \dfrac{\phi - \phi_1}{\phi_2 - \phi_1}(\psi_2 - \psi_1)$

Pump work: $w_P \approx v_{in}(P_{out} - P_{in})$, with $v$ in m³/kg and $P$ in kPa, giving kJ/kg. Then $h_{out} = h_{in} + w_P$.

## C.2 Simple Rankine

$$q_A = h_1 - h_4, \quad w_T = h_1 - h_2, \quad q_R = h_2 - h_3, \quad w_P = h_4 - h_3$$
$$w_{net} = w_T - w_P = q_A - q_R, \qquad \eta_{th} = \frac{w_{net}}{q_A}$$
$$BWR = \frac{w_P}{w_T}, \quad WR = 1 - BWR, \quad SSC = ISR = \frac{3600}{w_{net}}, \quad HR = \frac{3600}{\eta_{th}}$$
$$\eta_{II} = \frac{\eta_{th}}{\eta_{Carnot}}, \qquad \eta_{Carnot} = 1 - \frac{T_L}{T_H}\ \text{[K]}$$

## C.3 Reheat

$$q_A = (h_1 - h_6) + (h_3 - h_2), \qquad w_T = (h_1 - h_2) + (h_3 - h_4)$$

## C.4 Open feedwater heater

General balance: $\sum \dot m_i h_i = \sum \dot m_e h_e$

Single heater, full flow restored: $\displaystyle y = \frac{h_{out} - h_{liq,in}}{h_{bled} - h_{liq,in}}$

Heater receiving flow $F$ and discharging flow $F'$, with $F' = F + y$:
$$y\,h_{bled} + F\,h_{liq,in} = F'\,h_{out} \quad\Longrightarrow\quad y = \frac{F\,(h_{out} - h_{liq,in})}{h_{bled} - h_{liq,in}}$$

## C.5 Closed feedwater heater

**Drains cascaded backward, two heaters:**
$$y_1 = \frac{h_8 - h_7}{h_2 - h_{11}}, \qquad y_2 = \frac{(h_7 - h_6) - y_1(h_{11} - h_9)}{h_3 - h_9}, \qquad h_{12} = h_{11}$$
$$w_T = (h_1 - h_2) + (1-y_1)(h_2-h_3) + (1-y_1-y_2)(h_3-h_4)$$
$$q_A = h_1 - h_8, \qquad w_P = h_6 - h_5$$

**Drains pumped forward, two heaters:**
$$y_1 = \frac{h_9 - h_8}{(h_2 - h_{11}) + (h_9 - h_8)}, \qquad y_2 = \frac{(1-y_1)(h_7 - h_6)}{(h_3 - h_{13}) + (h_7 - h_6)}$$
$$(1-y_1)h_9 + y_1 h_{12} = h_{10}, \qquad (1-y_1-y_2)h_7 + y_2 h_{14} = (1-y_1)h_8$$
$$q_A = h_1 - h_{10}, \qquad w_P = (1-y_1-y_2)(h_6-h_5) + y_2(h_{14}-h_{13}) + y_1(h_{12}-h_{11})$$

## C.6 The four reheat-regenerative cases

**Case 1** (1 OFWH, extraction pre-reheat):
$$m = \frac{h_8 - h_7}{h_2 - h_7}$$
$$w_T = (h_1-h_2) + (1-m)(h_2-h_3) + (1-m)(h_4-h_5)$$
$$q_A = (h_1-h_9) + (1-m)(h_4-h_3), \qquad w_P = (1-m)(h_7-h_6) + (h_9-h_8)$$

**Case 2** (3 OFWH, $m_1$ pre-reheat):
$$m_1 = \frac{h_{14}-h_{13}}{h_2-h_{13}}, \quad m_2 = \frac{(1-m_1)(h_{12}-h_{11})}{h_5-h_{11}}, \quad m_3 = \frac{(1-m_1-m_2)(h_{10}-h_9)}{h_6-h_9}$$
$$w_T = (h_1-h_2) + (1-m_1)(h_2-h_3) + (1-m_1)(h_4-h_5) + (1-m_1-m_2)(h_5-h_6) + (1-m_1-m_2-m_3)(h_6-h_7)$$
$$q_A = (h_1-h_{15}) + (1-m_1)(h_4-h_3)$$
$$w_P = (1-m_1-m_2-m_3)(h_9-h_8) + (1-m_1-m_2)(h_{11}-h_{10}) + (1-m_1)(h_{13}-h_{12}) + (h_{15}-h_{14})$$

**Case 3** (3 OFWH, all post-reheat):
$$m_1 = \frac{h_{14}-h_{13}}{h_4-h_{13}}, \quad m_2 = \frac{(1-m_1)(h_{12}-h_{11})}{h_5-h_{11}}, \quad m_3 = \frac{(1-m_1-m_2)(h_{10}-h_9)}{h_6-h_9}$$
$$w_T = (h_1-h_2) + (h_3-h_4) + (1-m_1)(h_4-h_5) + (1-m_1-m_2)(h_5-h_6) + (1-m_1-m_2-m_3)(h_6-h_7)$$
$$q_A = (h_1-h_{15}) + (h_3-h_2)$$
$$w_P = \text{same four-term expression as Case 2}$$

**Case 4** (2 OFWH, $m_1$ pre-reheat at the reheat pressure):
$$m_1 = \frac{h_{10}-h_9}{h_2-h_9}, \qquad m_2 = (1-m_1)\frac{h_8-h_7}{h_4-h_7}$$
$$w_T = (h_1-h_2) + (1-m_1)(h_3-h_4) + (1-m_1-m_2)(h_4-h_5)$$
$$q_A = (h_1-h_{11}) + (1-m_1)(h_3-h_2)$$
$$w_P = (1-m_1-m_2)(h_7-h_6) + (1-m_1)(h_9-h_8) + (h_{11}-h_{10})$$

## C.7 Boiler performance

$$\text{Rated Bo.HP} = \frac{HS\ [\text{m²}]}{0.91}\ \text{(water tube)}\ \ \text{or}\ \ \frac{HS}{1.1}\ \text{(fire tube)}$$
$$\text{Developed Bo.HP} = \frac{m_s(h_s - h_f)}{35{,}322}, \qquad \%\text{Rating} = \frac{\text{Developed}}{\text{Rated}}$$
$$FE = \frac{h_s - h_f}{2257}, \qquad \text{Equiv. Evap.} = m_s \cdot FE$$
$$\text{Bo. Economy} = \frac{m_s}{m_f}, \qquad \eta_B = \frac{m_s(h_s-h_f)}{m_f q_h}$$
$$\eta_{indirect} = 100 - \sum_{i=1}^{8} L_i$$
$$HS_{HRT} = \tfrac{1}{2}(A_1 + A_2) + \tfrac{2}{3}(A_3 - A_4)$$
$$\text{Theoretical air} = \frac{11.6C + 34.8(H_2 - O_2/8) + 4.35S}{100}$$
$$\%EA = \frac{7900\left[(CO_2)_t - (CO_2)_a\right]}{(CO_2)_a\left[100 - (CO_2)_t\right]}, \qquad AAS = (1 + EA/100)\times\text{theoretical air}$$

## C.8 Auxiliary components

$$\eta_{cond} = \frac{T_{cw,out} - T_{cw,in}}{T_{sat} - T_{cw,in}}$$
$$\text{Cooling Range} = T_{hot} - T_{cold}, \qquad \text{Approach} = T_{cold} - T_{WB}$$
$$N = \frac{120 f}{p} \quad \text{(generator speed, rpm)}$$

---

# Appendix D: Error Register

The failure modes that actually cost marks in this material, ordered roughly by how often they occur.

**1. Using the quality formula on a superheated state.** After an isentropic expansion, always compare $s$ against $s_g$ at the new pressure before reaching for $x = (s-s_f)/s_{fg}$. A quality above 1 is the warning sign; a quality of 0.999 is the dangerous case, because it looks plausible. Deck 1 Examples 2 and 3 both contain states where the quality formula does not apply.

**2. Putting a mass fraction on the wrong term.** The rule: a term carries the mass fraction that is actually flowing through the component being described. Before the first extraction, that is 1. Between extractions it is $(1 - \sum \text{upstream fractions})$. After a heater restores flow, it steps back up. The reliable check is $q_A - q_R = w_T - w_P$.

**3. Forgetting that the reheat term takes a coefficient when the extraction is upstream of it.** Case 1, Case 2 and Case 4 all bleed before the reheater, so the reheat term carries $(1-m_1)$. Case 3 does not, so it carries 1. Deck 1 Example 4 also carries no coefficient, since its extraction is post-reheat.

**4. Solving multi-heater mass fractions in the wrong order.** Start with the highest-pressure heater, which is the only balance with a single unknown, and work down. The deck's slides sometimes list them in the opposite order.

**5. Skipping a mixing junction in the pumped-forward configuration.** The boiler inlet there is $h_{10}$, the result of a mixing calculation, not $h_9$, the heater tube outlet.

**6. Dropping the cascaded drain term in the backward configuration.** The lower heater's balance includes the drain arriving from the heater above it, $y_1$ at $h_{12} = h_{11}$. Leaving it out overstates $y_2$.

**7. Reading the wrong entropy source in a multi-stage expansion.** Both state 2 and state 3 in Case 1 lie on the same isentrope descending from state 1. Do not treat state 2 as a fresh starting point.

**8. Using gauge pressure in a thermodynamic relation.** Deck 2 Example A4 quotes steam pressure as 43 kg/cm² gauge. Convert before any table lookup. Default to absolute in every thermodynamic relation.

**9. Mixing kcal-based and kJ-based formulas.** The eight-loss boiler audit is written in kcal throughout, including the 584 kcal/kg latent heat and the 0.23 and 0.45 kcal/kg·°C specific heats. Do not substitute a GCV in kJ/kg into those expressions.

**10. Confusing rated and developed boiler horsepower.** Rated comes from heating surface geometry; developed comes from actual steam production. They routinely differ by a factor of two or more.

**11. Choosing the wrong $T_{max}$ for the Carnot benchmark.** In a reheat cycle the highest temperature may be at the reheater exit rather than the main steam inlet. Deck 1 Example 2 uses the reheat exit at 480 °C; Example 4 uses the main steam inlet at 365 °C. Check which is larger.

**12. Inverting an isentropic efficiency.** For a turbine, actual over ideal. For a pump, ideal over actual. If the result exceeds 100 %, one of them is upside down.

**13. Treating a pump exit as needing a compressed liquid table.** Use $h_{out} = h_{in} + v_{in}\Delta P$. Every pump exit in this assignment is fixed that way.

**14. Reporting an efficiency without stating the exhaust quality.** Every one of these configurations exists to manage exhaust moisture as well as efficiency. A report that gives $\eta_{th}$ and not $x$ at exhaust has left out half the reason the configuration was chosen.

---

# Appendix E: Source Index

Which slide of which deck each section of this pack came from.

| Pack section | Source |
|---|---|
| Day 1, sections 1.6–1.8 | Deck 1, slides 25–30, 41–50, 55 |
| Day 2, sections 2.3–2.4 | Deck 1, slides 36–37, 51–56 |
| Day 2, section 2.5 | Deck 1, slides 118–121 (Example 1) |
| Day 3, section 3.5 | Deck 1, slides 57–64 |
| Day 3, section 3.6 | Deck 1, slides 122–125 (Example 2) |
| Day 3, section 3.7 | Deck 1, slides 126–130 (Example 3) |
| Day 3, section 3.8 | Deck 1, slides 131–135 (Example 4) |
| Day 4, sections 4.2–4.3 | Deck 1, slides 61, 65–70 |
| Day 4, section 4.4 | Deck 1, slides 71–79 |
| Day 5, section 5.3 | Deck 1, slides 80–87 (Case 1) |
| Day 5, section 5.4 | Deck 1, slides 88–98 (Case 2) |
| Day 5, section 5.5 | Deck 1, slides 99–107 (Case 3) |
| Day 5, section 5.6 | Deck 1, slides 108–116 (Case 4) |
| Day 5, section 5.2 | Deck 1, slide 117 |
| Appendix A | Deck 2, slides 1–60 (complete) |
| Appendix B | Deck 1, slides 1–24, 31–35, 38–39 |

Slides not reproduced: Deck 1 slides 11, 40, 136 and Deck 2 slides 1, 4, 10, 18, 20, 24, 31 are section dividers, title slides, or image-only slides carrying no text content. Deck 1 slide 33 is an image-only continuation of slide 32. Deck 2 slides 52 and 53 are duplicates of one another and appear once, in their complete form.

---

*Prepared from `01_Introduction to Power Plant Engineering_v1.3.pdf` and `02_Steam Power Plant_v1.1.pdf`, Engr. Darren Efren D.C. Mallare, RMP. All slide content reproduced verbatim inside block quotes; equations re-typeset in LaTeX where the source PDF rendered them as broken glyphs. Teaching notes, derivations, cross-checks and error flags outside the block quotes are additions.*
