---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: Renewable Energy and Energy Management
semester: 3rd Year - 2nd Semester
topic: "Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines"
subtopic:
  - Facility utility billing and demand tariffs
  - Power factor correction and harmonic detuning
  - Thermal energy accounting and regression baselines
concepts:
  - Unbundled industrial electricity tariff anatomy (energy, demand, power factor adjustment)
  - Fixed-interval and rolling 15-minute demand metering
  - Demand ratchet clauses, contracted demand, load factor and Time-of-Use (TOU) load shifting
  - Displacement power factor vs. true power factor under harmonic distortion (THD)
  - Three-phase shunt capacitor bank sizing (Delta vs. Wye scaling and voltage derating)
  - Overexcited synchronous motors for combined mechanical drive and reactive power compensation
  - Economical power factor optimization (Theraja / EUAC synthesis) and transformer kVA capacity release
  - Parallel harmonic resonance order and 7% detuning reactors
  - Multi-fuel thermal energy accounting (GJ, kWh_eq, TOE), HHV vs. LHV, and site vs. source energy
  - Cost per delivered useful thermal GJ and facility thermal energy balance
  - Ordinary Least Squares (OLS) thermal baseline regression (baseload intercept and marginal slope)
  - Specific Energy Consumption (SEC) utilization fallacy, degree-days (CDD/HDD), ASHRAE Guideline 14 fit metrics, and CUSUM control charts
sources:
  - "Capehart, B. L., Turner, W. C. & Kennedy, W. J., Guide to Energy Management, 8th ed., Ch. 2, 4, 6"
  - "Turner, W. C. & Doty, S., Energy Management Handbook, 8th ed., Ch. 3, 5, 18"
  - "Theraja, B. L. & Theraja, A. K., A Textbook of Electrical Technology, Vol. III (23rd ed.), Ch. 50"
  - "ASHRAE Guideline 14-2014, Measurement of Energy, Demand, and Water Savings, Sec. 5"
  - "ISO 50001:2018 & ISO 50006:2014, Energy Baselines (EnB) and Energy Performance Indicators (EnPI)"
  - "Republic Act No. 11285 (Energy Efficiency and Conservation Act of 2019) & DOE DC2023-12-0037"
  - "Cengel, Y. A. & Boles, M. A., Thermodynamics: An Engineering Approach, 8e SI, Tables A-4 & A-5"
  - "Blank, L. & Tarquin, A., Engineering Economy, Ch. 5-6; Capote & Mandawe, Engineering Mathematics & Sciences, Ch. 12"
needs:
  - "[[Power transmission & distribution]]"
  - "[[Evaluating Engineering Alternatives]]"
  - "[[Introduction to Power Plants]]"
status: unread
board-subject: PIPE
tags:
  - renewable-energy
  - energy-management
  - utility-billing
  - power-factor-correction
  - thermal-baselines
  - reading-pack
---

# Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines

> [!abstract] Overview
> - **Section 1** dissects the industrial revenue meter and unbundled electricity bill, derives how 15-minute rolling demand intervals, ratchet clauses, and Time-of-Use (TOU) windows control monthly electrical cost, and evaluates a peak-shaving and load-shifting project (Worked Example 1).
> - **Section 2** builds the physics of reactive power compensation from shunt capacitor cabinets and harmonic distortion, compares Delta and Wye three-phase capacitor sizing with voltage derating (Worked Example 2), and solves overexcited synchronous motor compensation (Worked Example 3).
> - **Section 3** derives the most economical target power factor by combining utility demand tariffs with annualized capacitor cost (EUAC), quantifies transformer kVA capacity release and feeder $I^2R$ loss savings, and evaluates parallel harmonic resonance and 7% detuning reactors (Worked Example 4).
> - **Section 4** converts multi-fuel facility utility records into common energy units ($\text{GJ}$, $\text{kWh}_{\text{eq}}$, $\text{TOE}$), separates site energy from source energy and HHV from LHV boiler efficiency, and compares delivered useful thermal cost across fuels and heat pumps (Worked Example 5).
> - **Section 5** constructs Ordinary Least Squares (OLS) thermal energy baselines ($E = E_0 + m P_{\text{prod}}$), exposes the raw Specific Energy Consumption (SEC) utilization fallacy, introduces degree-day weather normalization and ASHRAE Guideline 14 statistical fit limits, and builds a post-retrofit CUSUM control chart (Worked Example 6).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** B. L. Capehart, W. C. Turner & W. J. Kennedy, *Guide to Energy Management* (8th ed., Ch. 2, 4, 6), cited as *(Capehart et al., Ch. n)*; W. C. Turner & S. Doty, *Energy Management Handbook* (8th ed., Ch. 3, 5, 18), cited as *(Turner & Doty, Ch. n)*; B. L. Theraja & A. K. Theraja, *A Textbook of Electrical Technology, Vol. III* (23rd ed., Ch. 50), cited as *(Theraja Ch. 50, p. x)*; ASHRAE Guideline 14-2014; ISO 50001:2018 / ISO 50006; Republic Act No. 11285 and DOE Department Circular DC2023-12-0037; Cengel & Boles, *Thermodynamics: An Engineering Approach* (8e SI, Tables A-4 and A-5); and Blank & Tarquin, *Engineering Economy* (Ch. 5 and 6).

**How to read this pack.** Sections 1 through 3 govern the electrical side of a plant's energy ledger: reading utility tariffs and sizing reactive compensation safely. Sections 4 and 5 govern the thermal side: converting fuel bills into useful heat and building statistical baselines that prove whether an efficiency project worked. Work through all six examples in order, because tariff demand rates from Section 1 feed the economical power factor derivation in Section 3, and thermal conversion units from Section 4 feed the regression baseline in Section 5.

**Assumed background.** Three-phase transmission losses, Kelvin's law, and the basic economical power factor relation from [[Power transmission & distribution]]; Simple Payback, Discounted Payback, Net Present Value, and Equivalent Uniform Annual Cost (EUAC) from [[Evaluating Engineering Alternatives]]; energy forms, heating values, and basic power-plant load definitions from [[Introduction to Power Plants]]. Broader audit procedures (ASHRAE 211 levels, RA 11285 compliance, building envelope OTTV, and motor/VFD retrofits) live in [[Energy management & auditing]].

---

## 1. Electrical utility billing and demand tariffs

At the main service entrance of an industrial plant, the utility installs a sealed steel metering cubicle downstream of the primary disconnect switch. Inside that cubicle, three **current transformers (CTs)** wrap around the incoming busbars to step high feeder currents down to a $5\text{ A}$ secondary signal, while three **potential transformers (PTs)** step line voltage down to $120\text{ V}$. A digital multifunction revenue meter samples those scaled voltage and current waveforms continuously to log cumulative active energy ($\text{kWh}$), cumulative reactive energy ($\text{kVARh}$), and peak power demand ($\text{kW}$ or $\text{kVA}$) over every 15-minute window of the billing cycle. If the plant starts two large chillers and a hydraulic press inside the same 15-minute window, that single spike can inflate the monthly utility bill by hundreds of thousands of pesos even if the factory runs lightly loaded for the remaining 29 days.

### 1.1 Anatomy of an unbundled industrial electricity bill

Utilities cannot store bulk AC electricity cheaply at the substation, so they must size generating stations and distribution transformers for the **highest coincident power draw** their customers impose. Industrial tariffs therefore split the monthly bill into distinct charges that mirror those utility costs *(Capehart et al., Ch. 2; Turner & Doty, Ch. 5)*:

1. **Energy charge ($\text{PHP/kWh}$):** Covers fuel burn, variable power-plant O&M, and grid losses proportional to total kilowatt-hours consumed over the month. Under Philippine Energy Regulatory Commission (ERC) unbundled billing (used by Meralco and electric cooperatives), the per-kWh charge separates into Generation, System Loss, Distribution Energy, Universal Charges (missionary electrification and environmental charge), Feed-in Tariff Allowance (FiT-All), and lifeline/senior-citizen subsidies.
2. **Demand charge ($\text{PHP/kW-month}$ or $\text{PHP/kVA-month}$):** Covers fixed capital investment in transmission lines and substation transformers reserved for the facility. On Philippine unbundled industrial bills, both **Transmission** and **Distribution Demand** are billed on the highest metered demand of the month.
3. **Power factor adjustment (penalty or bonus):** Adjusts billing demand (or total bill) when monthly average power factor falls below a contractual floor, typically **$0.85$ lagging** in Philippine industrial schedules. Some utilities avoid a separate penalty clause by billing peak demand directly on apparent power ($\text{kVA}$) instead of active power ($\text{kW}$), which automatically penalizes low power factor because $S = P / \text{PF}$.
4. **Fixed customer and metering charges ($\text{PHP/month}$):** Covers meter reading and service-drop maintenance regardless of consumption.

> [!tip] Quick fact
> **Monthly average power factor from a utility bill:** Utilities compute monthly average power factor from cumulative energy registers rather than instantaneous readings:
> $$\text{PF}_{\text{avg}} = \frac{\text{kWh}}{\sqrt{\text{kWh}^2 + \text{kVARh}^2}} = \cos\left[\arctan\left(\frac{\text{kVARh}}{\text{kWh}}\right)\right]$$
> A facility with $\text{kVARh} = 0.62 \times \text{kWh}$ sits right at the $0.85$ lagging threshold ($\tan(\arccos 0.85) = 0.6197$). *(Capehart et al., Ch. 2)*

### 1.2 Demand metering intervals and ratchet clauses

A revenue meter does not bill the instantaneous 1-second inrush current of a starting motor, because transformer windings have thermal mass and tolerate brief surges without overheating. Instead, the meter averages power over a **demand interval** $t_d$, almost universally **15 minutes** (occasionally 30 minutes) *(Capehart et al., Ch. 2)*:

$$P_d = \frac{1}{t_d}\int_{t_0}^{t_0 + t_d} P(t)\,dt = \frac{\Delta E_{\text{interval}}}{t_d}$$

Older block-interval meters reset strictly on clock boundaries (12:00, 12:15, 12:30). Modern digital revenue meters use a **sliding-window (rolling) demand interval** that updates every 1 or 5 minutes over the preceding 15-minute block. A sliding window eliminates the chance of straddling a clock boundary to hide a peak: any continuous 15-minute surge is captured in full.

> [!info] Demand ratchet clause
> A **demand ratchet clause** sets a minimum floor on monthly billing demand equal to a fixed percentage (typically $70\%$ to $85\%$) of the facility's highest measured peak demand during the preceding 11 months (or designated summer/peak season).
>
> Even if factory output drops sharply during a low-season month, the plant still pays demand charges on the ratcheted floor, because the utility had to dedicate substation transformer capacity to serve that earlier annual peak.
>
> Formula: $P_{\text{bill}} = \max\left(P_{\text{meas}},\; r_{\text{ratchet}}\, P_{\text{peak, 11-mo}},\; P_{\text{contract, min}}\right)$
>
> Units: $\text{kW}$ (or $\text{kVA}$)
>
> *(Capehart et al., Ch. 2; Turner & Doty, Ch. 5)*

Extending the load definitions introduced in [[Introduction to Power Plants]], two dimensionless ratios diagnose how efficiently a plant uses its electrical demand:

$$\text{Load Factor (LF)} = \frac{P_{\text{avg}}}{P_{\text{peak}}} = \frac{E_{\text{month}}}{P_{\text{peak}} \cdot t_{\text{month}}} \qquad \text{Demand Factor (DF)} = \frac{P_{\text{peak}}}{P_{\text{connected}}}$$

A facility with a low load factor (say $\text{LF} = 0.35$) pays a high average peso-per-kWh cost because heavy fixed demand charges are spread over relatively few kilowatt-hours. Raising load factor by capping the 15-minute peak (**peak shaving**) lowers the monthly demand charge without cutting production.

### 1.3 Time-of-Use (TOU) tariffs and declining-block schedules

Industrial utilities use two main energy pricing structures *(Capehart et al., Ch. 2)*:

- **Time-of-Use (TOU) tariffs:** Charge a higher $\text{PHP/kWh}$ rate during grid peak hours (typically daytime and early evening, when expensive oil or gas peaking units set the wholesale clearing price) and a lower rate during night and weekend off-peak hours (when baseload coal, geothermal, or hydro plants carry the grid). Moving deferrable loads such as ice storage, water pumping, or batch curing into off-peak hours is **load shifting**.
- **Declining-block (Wright or Hopkinson) tariffs:** Charge a higher rate for the first block of energy (often indexed to hours of use of billing demand, such as the first $200\ \text{kWh/kW}$) and progressively lower rates for subsequent blocks. Under a declining-block rate, energy savings from an efficiency project must be valued at the **marginal (tail-block) rate**, not the average bill rate ($\text{Total Bill} / \text{kWh}$), or the engineer will overstate financial savings.

> [!tip] Quick fact
> **Average rate vs. marginal rate trap:** Never multiply saved $\text{kWh}$ by the average unit cost ($\text{Total Bill} / \text{Total kWh}$) when evaluating an energy conservation measure. Saving energy at off-peak hours saves only the off-peak $\text{PHP/kWh}$ energy rate, while shaving a 15-minute peak saves the $\text{PHP/kW-month}$ demand rate (provided a ratchet clause is not binding!). *(Capehart et al., Ch. 2; Turner & Doty, Ch. 5)*

![[fub-01-utility-bill-demand-profile.webp|480]]
*Figure 1. Left: Daily 15-minute industrial load profile showing TOU peak pricing window and peak-shaving cap. Right: 12-month measured vs. billed demand under an 80% ratchet clause from Worked Example 1.*

> [!example] Worked Example 1. Industrial monthly bill with demand ratchet, PF penalty, and TOU load shifting
> A manufacturing plant operates on a 30-day ($720\text{-hour}$) billing cycle under a Philippine-style industrial TOU tariff:
> - Peak energy rate: $\text{PHP } 9.40/\text{kWh}$; Off-peak energy rate: $\text{PHP } 5.80/\text{kWh}$
> - Demand charge: $\text{PHP } 620.00/(\text{kW}\cdot\text{mo})$, subject to an **$80\%$ 11-month demand ratchet**
> - Power factor penalty: if $\text{PF}_{\text{avg}} < 0.85$, billing demand is multiplied by $0.85 / \text{PF}_{\text{avg}}$
> - Fixed metering and supply charge: $\text{PHP } 4{,}500/\text{mo}$
>
> During October (low season), the revenue meter records $165{,}000\ \text{kWh}$ peak energy, $255{,}000\ \text{kWh}$ off-peak energy, $336{,}000\ \text{kVARh}$ reactive energy, and a measured 15-minute peak demand of $860\text{ kW}$. The highest measured demand in the previous 11 months was $1{,}250\text{ kW}$ in May.
> Determine: (a) billing demand before and after the PF adjustment, (b) monthly average power factor and load factor (both measured and billed basis), (c) total October electrical bill and average cost per $\text{kWh}$, and (d) Simple Payback Period, Discounted Payback Period, and 5-year NPV at a $12\%$ MARR for a $\text{PHP } 3{,}200{,}000$ batch-scheduling system that shifts $45{,}000\ \text{kWh/mo}$ from peak to off-peak hours without changing the annual ratchet. *(Board-style synthesis on Capehart et al., Ch. 2 & 4; Blank & Tarquin, Ch. 5)*
>
> **Basis.** $720\text{ h/mo}$; uniform monthly TOU shift across 12 months; zero salvage value; end-of-year cash flows per [[Evaluating Engineering Alternatives]].
>
> **(a) Ratchet floor and base billing demand**
> $$P_{\text{ratchet}} = 0.80 \times P_{\text{peak, 11-mo}} = 0.80 \times 1{,}250\text{ kW} = 1{,}000.00\text{ kW}$$
> $$P_{\text{bill, base}} = \max(P_{\text{meas}},\; P_{\text{ratchet}}) = \max(860.00,\; 1{,}000.00) = 1{,}000.00\text{ kW}$$
>
> **(b) Monthly average power factor and load factor**
> $$E_{\text{total}} = 165{,}000\text{ kWh} + 255{,}000\text{ kWh} = 420{,}000\text{ kWh}$$
> $$S_{\text{energy}} = \sqrt{E_{\text{total}}^2 + Q_{\text{total}}^2} = \sqrt{(420{,}000)^2 + (336{,}000)^2} = 537{,}862.44\text{ kVAh}$$
> $$\text{PF}_{\text{avg}} = \frac{420{,}000\text{ kWh}}{537{,}862.44\text{ kVAh}} = 0.7809\ \text{lagging}$$
> $$P_{\text{avg}} = \frac{420{,}000\text{ kWh}}{720\text{ h}} = 583.33\text{ kW}$$
> $$\text{LF}_{\text{meas}} = \frac{583.33\text{ kW}}{860.00\text{ kW}} = 67.83\% \qquad \text{LF}_{\text{bill}} = \frac{583.33\text{ kW}}{1{,}000.00\text{ kW}} = 58.33\%$$
>
> **(c) Power factor adjusted demand and total October bill**
> Since $\text{PF}_{\text{avg}} = 0.7809 < 0.85$, the penalty multiplier applies:
> $$P_{\text{bill, adj}} = 1{,}000.00\text{ kW} \times \frac{0.85}{0.7809} = 1{,}088.53\text{ kW}$$
> $$\text{Demand Charge} = (1{,}088.53\text{ kW})(\text{PHP } 620.00/\text{kW}) = \text{PHP } 674{,}889.29$$
> (Base demand charge is $\text{PHP } 620{,}000.00$, so the PF penalty alone costs $\text{PHP } 54{,}889.29$ in October.)
> $$\text{Energy Charge} = (165{,}000\text{ kWh})(\text{PHP } 9.40/\text{kWh}) + (255{,}000\text{ kWh})(\text{PHP } 5.80/\text{kWh})$$
> $$\text{Energy Charge} = \text{PHP } 1{,}551{,}000.00 + \text{PHP } 1{,}479{,}000.00 = \text{PHP } 3{,}030{,}000.00$$
> $$\text{Total Bill} = \text{PHP } 674{,}889.29 + \text{PHP } 3{,}030{,}000.00 + \text{PHP } 4{,}500.00 = \text{PHP } 3{,}709{,}389.29$$
> $$\text{Average Unit Cost} = \frac{\text{PHP } 3{,}709{,}389.29}{420{,}000\text{ kWh}} = \text{PHP } 8.83/\text{kWh}$$
>
> **(d) TOU load-shifting savings and economic evaluation**
> $$S_{\text{mo}} = (45{,}000\text{ kWh/mo})(\text{PHP } 9.40 - \text{PHP } 5.80)/\text{kWh} = \text{PHP } 162{,}000.00/\text{mo}$$
> $$S_{\text{yr}} = 12 \times \text{PHP } 162{,}000.00 = \text{PHP } 1{,}944{,}000.00/\text{yr}$$
> $$\text{SPP} = \frac{C_0}{S_{\text{yr}}} = \frac{\text{PHP } 3{,}200{,}000}{\text{PHP } 1{,}944{,}000/\text{yr}} = 1.65\text{ yr}$$
> Using the exact discounted payback relation from [[Evaluating Engineering Alternatives]] at $i = 12\%$:
> $$n_{\text{DPB}} = -\frac{\ln\left(1 - \dfrac{C_0 \, i}{S_{\text{yr}}}\right)}{\ln(1 + i)} = -\frac{\ln\left(1 - \dfrac{3{,}200{,}000 \times 0.12}{1{,}944{,}000}\right)}{\ln(1.12)} = \frac{0.22007}{0.11333} = 1.94\text{ yr}$$
> $$(P/A,\,12\%,\,5) = \frac{1 - (1.12)^{-5}}{0.12} = 3.60478$$
> $$\text{NPV} = (\text{PHP } 1{,}944{,}000/\text{yr})(3.60478) - \text{PHP } 3{,}200{,}000 = \text{PHP } 3{,}807{,}685$$
>
> > [!success] Answer
> > (a) Base billing demand $= 1{,}000.0\text{ kW}$ (ratchet binds over $860\text{ kW}$), PF-adjusted billing demand $= 1{,}088.5\text{ kW}$; (b) $\text{PF}_{\text{avg}} = 0.781$ lagging, $\text{LF}_{\text{meas}} = 67.8\%$, $\text{LF}_{\text{bill}} = 58.3\%$; (c) Total bill $= \text{PHP } 3{,}709{,}389$ ($\text{PHP } 8.83/\text{kWh}$ average); (d) TOU shift saves $\text{PHP } 1{,}944{,}000/\text{yr}$, $\text{SPP} = 1.65\text{ yr}$, $\text{DPB} = 1.94\text{ yr}$, $\text{NPV} = \text{PHP } 3{,}807{,}685$ (economically attractive).

---

## 2. Power factor physics and capacitor bank sizing

In an industrial electrical room, an **Automatic Power Factor Correction (APFC) panel** stands beside the main low-voltage switchgear. Inside its ventilated steel enclosure sit modular cylindrical cans containing metallized polypropylene film capacitors, each wired with internal bleed resistors (which discharge stored DC voltage to below $50\text{ V}$ within one minute after de-energizing for maintenance safety), heavy-duty capacitor-switching contactors with pre-insertion damping resistors to limit inrush spikes, and a microprocessor relay wired to a busbar current transformer. As induction motors start and stop across the factory floor, the relay switches capacitor steps in and out automatically so reactive current circulates locally between the capacitors and the motors rather than traveling back through the plant transformer and utility feeder.

### 2.1 Displacement power factor vs. true power factor under harmonics

For purely sinusoidal AC voltages and currents, real power $P$, reactive power $Q$, and apparent power $S$ form a two-dimensional right triangle linked by phase angle $\phi$ ($S = \sqrt{P^2 + Q^2}$, $\text{PF} = \cos\phi = P/S$). Modern industrial facilities, however, run variable frequency drives (VFDs), DC rectifiers, switch-mode power supplies, and LED drivers. Those nonlinear loads draw non-sinusoidal current pulses containing odd harmonic multiples ($h = 5, 7, 11, 13$) of the fundamental $60\text{ Hz}$ frequency.

Harmonic currents produce zero average active power against a sinusoidal bus voltage, yet they still increase the root-mean-square (RMS) line current $I_{\text{rms}} = I_1\sqrt{1 + \text{THD}_I^2}$ and add a third orthogonal component called **distortion power ($D$)** *(Capehart et al., Ch. 6; Turner & Doty, Ch. 5)*:

$$S_{\text{true}} = \sqrt{P^2 + Q^2 + D^2}$$

> [!info] Displacement power factor vs. true power factor
> **Displacement Power Factor (DPF)** is the cosine of the phase angle $\phi$ between the fundamental ($60\text{ Hz}$) voltage and fundamental current ($\text{DPF} = \cos\phi$). **True (Total) Power Factor (TPF)** is the ratio of active power to total RMS apparent power, equal to the product of displacement power factor and the current distortion factor:
>
> $$\text{TPF} = \frac{P}{S_{\text{true}}} = \text{DPF} \times \text{DF}_{\text{dist}} = \frac{\cos\phi}{\sqrt{1 + \text{THD}_I^2}}$$
>
> where $\text{THD}_I = \dfrac{\sqrt{\sum_{h=2}^{\infty} I_h^2}}{I_1}$ is Total Harmonic Distortion of current.
>
> *(Capehart et al., Ch. 6; IEEE Std 519)*

> [!tip] Quick fact
> **Why capacitors cannot fix harmonic power factor:** Shunt capacitors supply fundamental-frequency leading reactive power to cancel $Q$ (improving DPF toward $1.0$), but they do not remove distortion power $D$. Even if $\text{DPF} = 1.00$, a VFD bus with $\text{THD}_I = 40\%$ ($0.40$) cannot exceed $\text{TPF} = 1 / \sqrt{1 + 0.40^2} = 0.928$ without harmonic filters or active front-end drives.

### 2.2 Three-phase capacitor sizing and voltage derating

To raise a lagging load of active power $P$ from initial displacement power factor $\cos\phi_1$ to target $\cos\phi_2$ without changing $P$, the capacitor bank must supply leading reactive power *(Theraja Ch. 50, p. 2005; Capehart et al., Ch. 6)*:

$$Q_c = P\left(\tan\phi_1 - \tan\phi_2\right)$$

How much capacitance per phase ($C$, in $\mu\text{F}$) delivers $Q_c$ depends directly on whether the three capacitor legs are wired in **Delta ($\Delta$)** or **Wye ($Y$)**:

- **Delta ($\Delta$) connection:** Each capacitor sits across full line-to-line voltage $V_L$, so each leg supplies $Q_{\text{leg}} = \omega C_\Delta V_L^2$; total three-phase output is $Q_c = 3\omega C_\Delta V_L^2$.
- **Wye ($Y$) connection:** Each capacitor sits across phase voltage $V_L / \sqrt{3}$, so each leg supplies $Q_{\text{leg}} = \omega C_Y (V_L/\sqrt{3})^2 = \frac{1}{3}\omega C_Y V_L^2$; total three-phase output is $Q_c = \omega C_Y V_L^2$.

Solving for capacitance per phase reveals a three-to-one hardware advantage *(Theraja Ch. 50, p. 2006)*:

$$C_\Delta = \frac{Q_c}{3\omega V_L^2} = \frac{Q_c}{6\pi f V_L^2} \qquad C_Y = \frac{Q_c}{\omega V_L^2} = 3\,C_\Delta$$

Low-voltage industrial capacitor banks ($230\text{ V}$ to $600\text{ V}$) are almost universally wired in **Delta** because each leg needs only one-third the capacitance of a Wye bank, which lowers dielectric area and cabinet cost. (High-voltage utility substation banks above $13.8\text{ kV}$ often use Wye to lower the voltage stress across each individual capacitor can.)

Because reactive output scales with the square of applied voltage and linearly with grid frequency ($Q = \omega C V^2$), operating a capacitor bank below its nameplate voltage or frequency derates its actual $\text{kVAR}$ output sharply *(Capehart et al., Ch. 6)*:

$$Q_{\text{actual}} = Q_{\text{rated}} \left(\frac{V_{\text{actual}}}{V_{\text{rated}}}\right)^2 \left(\frac{f_{\text{actual}}}{f_{\text{rated}}}\right)$$

> [!tip] Quick fact
> **480 V capacitors on a 440 V bus (common Philippine industrial practice):** Plant engineers routinely specify $480\text{ V}$-rated capacitor cans on a $440\text{ V}$ bus (or $525\text{ V}$ cans when using $7\%$ detuning reactors) to extend dielectric life against voltage swells. Because of the squared voltage law, a $480\text{ V}$-rated bank delivers only $(440/480)^2 = 84.0\%$ of its nameplate $\text{kVAR}$ on a $440\text{ V}$ bus. Always divide required bus $\text{kVAR}$ by $(V_{\text{bus}}/V_{\text{rated}})^2$ before ordering!

![[fub-02-pf-phasor-and-harmonics.webp|480]]
*Figure 2. Left: Power triangle before and after installing a 450 kVAR (480 V-rated) capacitor bank derated to 378.1 kVAR on a 440 V bus in Worked Example 2, with true power factor relation under harmonic distortion. Right: Three-phase Delta vs. Wye capacitor wiring showing why Delta requires one-third the capacitance per leg.*

> [!example] Worked Example 2. Three-phase Delta capacitor bank sizing and voltage derating
> A $440\text{ V}$, $60\text{ Hz}$ three-phase industrial plant draws $600\text{ kW}$ at $0.72$ lagging power factor. Management specifies $480\text{ V}$, $60\text{ Hz}$ heavy-duty metallized-film capacitor modules (available in $25\text{ kVAR}$ steps) to raise the plant power factor to at least $0.95$ lagging. Determine: (a) required reactive compensation $Q_c$ at $440\text{ V}$, (b) required $480\text{ V}$ nameplate rating and actual delivered $\text{kVAR}$ if a standard $450\text{ kVAR}$ ($480\text{ V}$-rated) bank is installed, (c) resulting actual power factor, (d) required capacitance per phase in $\mu\text{F}$ for Delta versus Wye connection at $440\text{ V}$, and (e) feeder line current reduction and percentage drop in feeder $I^2R$ losses. *(Board-style synthesis on Theraja Ch. 50, pp. 2005-2007; Capehart et al., Ch. 6)*
>
> **Basis.** Balanced three-phase sinusoidal steady state; constant active load $P = 600\text{ kW}$; $V_{\text{bus}} = 440\text{ V}$, $f = 60\text{ Hz}$.
>
> **(a) Required reactive compensation at $440\text{ V}$**
> $$\phi_1 = \arccos(0.72) = 43.946^\circ \implies \tan\phi_1 = 0.96385$$
> $$\phi_2 = \arccos(0.95) = 18.195^\circ \implies \tan\phi_2 = 0.32868$$
> $$Q_{c,\text{req}} = P(\tan\phi_1 - \tan\phi_2) = (600\text{ kW})(0.96385 - 0.32868) = 381.10\text{ kVAR}$$
>
> **(b) Required $480\text{ V}$ nameplate rating and actual output of a $450\text{ kVAR}$ bank**
> $$Q_{\text{nameplate, req}} = Q_{c,\text{req}}\left(\frac{V_{\text{rated}}}{V_{\text{bus}}}\right)^2 = (381.10\text{ kVAR})\left(\frac{480\text{ V}}{440\text{ V}}\right)^2 = 453.54\text{ kVAR}$$
> Choosing the nearest standard $450\text{ kVAR}$ ($480\text{ V}$-rated) bank:
> $$Q_{\text{actual}} = (450\text{ kVAR})\left(\frac{440\text{ V}}{480\text{ V}}\right)^2 = (450)(0.84028) = 378.12\text{ kVAR}$$
>
> **(c) Resulting actual power factor**
> $$Q_1 = P\tan\phi_1 = (600\text{ kW})(0.96385) = 578.31\text{ kVAR}$$
> $$Q_{2,\text{actual}} = Q_1 - Q_{\text{actual}} = 578.31 - 378.12 = 200.19\text{ kVAR}$$
> $$\text{PF}_{2,\text{actual}} = \cos\left[\arctan\left(\frac{200.19\text{ kVAR}}{600\text{ kW}}\right)\right] = \cos(18.452^\circ) = 0.9486\ \text{lagging}$$
>
> **(d) Capacitance per phase in Delta vs. Wye (for $Q_{\text{actual}} = 378.12\text{ kVAR}$ at $440\text{ V}$, $60\text{ Hz}$)**
> $$\omega = 2\pi f = 2\pi(60\text{ Hz}) = 376.991\text{ rad/s}$$
> $$C_\Delta = \frac{Q_{\text{actual}}}{3\omega V_L^2} = \frac{378{,}125\text{ VAR}}{3(376.991\text{ rad/s})(440\text{ V})^2} = 1.7269 \times 10^{-3}\text{ F} = 1{,}726.9\ \mu\text{F}$$
> $$C_Y = 3\,C_\Delta = 3(1{,}726.9\ \mu\text{F}) = 5{,}180.8\ \mu\text{F}$$
>
> **(e) Feeder line current and $I^2R$ loss reduction**
> $$I_1 = \frac{P}{\sqrt{3}\,V_L\,\text{PF}_1} = \frac{600{,}000\text{ W}}{\sqrt{3}(440\text{ V})(0.72)} = 1{,}093.47\text{ A}$$
> $$I_2 = \frac{600{,}000\text{ W}}{\sqrt{3}(440\text{ V})(0.9486)} = 829.96\text{ A} \implies \Delta I = 263.51\text{ A}$$
> $$\%\text{ Loss Reduction} = \left[1 - \left(\frac{\text{PF}_1}{\text{PF}_{2,\text{actual}}}\right)^2\right]\times 100\% = \left[1 - \left(\frac{0.72}{0.9486}\right)^2\right]\times 100\% = 42.39\%$$
>
> > [!success] Answer
> > (a) $Q_{c,\text{req}} = 381.1\text{ kVAR}$ at $440\text{ V}$; (b) $453.5\text{ kVAR}$ nameplate needed, and a $450\text{ kVAR}$ ($480\text{ V}$) bank delivers $378.1\text{ kVAR}$ at $440\text{ V}$; (c) $\text{PF}_{2,\text{actual}} = 0.949$ lagging (specify $475\text{ kVAR}$ if strict $\ge 0.950$ is required); (d) $C_\Delta = 1{,}727\ \mu\text{F}$ per leg vs. $C_Y = 5{,}181\ \mu\text{F}$ per leg; (e) Line current drops by $263.5\text{ A}$ ($1{,}093.5\text{ A} \to 830.0\text{ A}$) and cuts feeder $I^2R$ losses by **$42.4\%$**.

### 2.3 Overexcited synchronous motors and synchronous condensers

Large industrial plants that already need a constant-speed mechanical drive (such as a reciprocating air compressor, cement ball mill, or cooling-water pump above $150\text{ kW}$) can correct power factor without adding static capacitors by installing an **overexcited synchronous motor** *(Theraja Ch. 50, p. 2004)*. Raising the DC field excitation current on the synchronous rotor beyond the unity-PF point causes the motor to draw leading current from the bus. The machine simultaneously absorbs active electrical power $P_{m,\text{in}} = P_{\text{shaft}} / \eta_m$ to turn the compressor shaft and injects leading reactive power ($Q_m < 0$) to cancel the lagging $\text{kVAR}$ of existing induction motors. When an overexcited synchronous machine runs unloaded solely to supply reactive power to a substation, it is called a **synchronous condenser**.

> [!example] Worked Example 3. Combined plant load and overexcited synchronous motor
> An existing industrial facility carries a load of $500\text{ kW}$ at $0.75$ lagging power factor. Management adds a new reciprocating compressor requiring $150\text{ kW}$ of shaft power, driven by an overexcited synchronous motor with $92\%$ electrical-to-shaft efficiency. The combined plant power factor must reach $0.92$ lagging. Determine: (a) electrical input power to the synchronous motor and total plant active power, (b) leading reactive power required from the synchronous motor, and (c) required $\text{kVA}$ rating and operating power factor of the synchronous motor. *(Adapted from Theraja Ch. 50, pp. 2004-2005)*
>
> **Basis.** Lagging reactive power taken as positive ($+Q$), leading reactive power as negative ($-Q$).
>
> **(a) Synchronous motor electrical input and total plant active power**
> $$P_{m,\text{in}} = \frac{P_{\text{shaft}}}{\eta_m} = \frac{150\text{ kW}}{0.92} = 163.04\text{ kW}$$
> $$P_{\text{total}} = P_{\text{exist}} + P_{m,\text{in}} = 500.00\text{ kW} + 163.04\text{ kW} = 663.04\text{ kW}$$
>
> **(b) Reactive power balance**
> $$Q_{\text{exist}} = P_{\text{exist}}\tan(\arccos 0.75) = (500\text{ kW})(0.88192) = +440.96\text{ kVAR}$$
> $$Q_{\text{total, target}} = P_{\text{total}}\tan(\arccos 0.92) = (663.04\text{ kW})(0.42601) = +282.46\text{ kVAR}$$
> $$Q_m = Q_{\text{total, target}} - Q_{\text{exist}} = 282.46 - 440.96 = -158.50\text{ kVAR}\ \text{(leading)}$$
>
> **(c) Synchronous motor $\text{kVA}$ rating and operating power factor**
> $$S_m = \sqrt{P_{m,\text{in}}^2 + Q_m^2} = \sqrt{(163.04)^2 + (-158.50)^2} = 227.39\text{ kVA}$$
> $$\text{PF}_m = \frac{P_{m,\text{in}}}{S_m} = \frac{163.04\text{ kW}}{227.39\text{ kVA}} = 0.7170\ \text{leading}$$
>
> > [!success] Answer
> > (a) $P_{m,\text{in}} = 163.0\text{ kW}$, $P_{\text{total}} = 663.0\text{ kW}$; (b) $Q_m = 158.5\text{ kVAR}$ leading; (c) Specify at least a **$227.4\text{ kVA}$** synchronous motor operating at **$0.717$ leading** power factor.

---

## 3. Economical power factor and harmonic safety

Correcting a plant's power factor from $0.75$ to $0.90$ requires relatively small capacitor banks and yields steep drops in apparent power ($\text{kVA}$). Pushing further from $0.96$ to $1.00$, however, yields tiny $\text{kVA}$ reductions while demanding massive capacitor additions, because $\tan\phi$ approaches zero much faster than $\sec\phi$ approaches unity. In addition, placing large capacitor banks on a transformer bus fed by VFDs creates an LC circuit that can resonate at a harmonic frequency, blowing capacitor fuses and overheating transformer windings within hours of commissioning.

### 3.1 Deriving the most economical target power factor

Building directly on [[Power transmission & distribution]] *(Theraja Ch. 50, p. 2008)* and the Equivalent Uniform Annual Cost (EUAC) method from [[Evaluating Engineering Alternatives]], let a facility with constant peak active load $P$ ($\text{kW}$) pay an annual maximum-demand tariff of $A$ ($\text{PHP/kVA-yr}$, equal to $12 \times r_{\text{kVA, mo}}$). Let the annualized cost of owning and maintaining shunt capacitors be $C$ ($\text{PHP/kVAR-yr}$):

$$C = C_{\text{cap}}(A/P,\, i,\, n) + C_{\text{O\&M}} = C_{\text{cap}}\left[\frac{i(1+i)^n}{(1+i)^n - 1}\right] + C_{\text{O\&M}}$$

Improving power factor from $\cos\phi_1$ to $\cos\phi_2$ reduces apparent demand by $\Delta S = P(\sec\phi_1 - \sec\phi_2)$ while requiring $Q_c = P(\tan\phi_1 - \tan\phi_2)$ of capacitance. The net annual saving $S_{\text{net}}$ as a function of target phase angle $\phi_2$ is:

$$S_{\text{net}}(\phi_2) = A\,P\left(\sec\phi_1 - \sec\phi_2\right) - C\,P\left(\tan\phi_1 - \tan\phi_2\right)$$

Differentiating with respect to $\phi_2$ and setting $dS_{\text{net}}/d\phi_2 = 0$:

$$\frac{dS_{\text{net}}}{d\phi_2} = -A\,P\,\sec\phi_2\tan\phi_2 + C\,P\,\sec^2\phi_2 = 0 \implies \frac{\tan\phi_2}{\sec\phi_2} = \sin\phi_2 = \frac{C}{A}$$

> [!info] Most economical power factor
> The target power factor $\cos\phi_{2,\text{opt}}$ that maximizes net annual savings under a $\text{kVA}$ maximum-demand tariff depends strictly on the ratio of annualized capacitor cost $C$ ($\text{PHP/kVAR-yr}$) to annual demand tariff $A$ ($\text{PHP/kVA-yr}$), and is **independent of the starting power factor $\cos\phi_1$**:
>
> $$\sin\phi_{2,\text{opt}} = \frac{C}{A} \qquad \cos\phi_{2,\text{opt}} = \sqrt{1 - \left(\frac{C}{A}\right)^2}$$
>
> Valid whenever $\cos\phi_1 < \cos\phi_{2,\text{opt}}$ and $C < A$.
>
> *(Theraja Ch. 50, p. 2008)*

### 3.2 Transformer capacity release and capacitor placement trade-offs

When an existing substation transformer approaches its nameplate $\text{kVA}$ rating $S_{\text{rated}}$, raising power factor from $\text{PF}_1$ to $\text{PF}_2$ releases apparent capacity $\Delta S = P(1/\text{PF}_1 - 1/\text{PF}_2)$ without buying a new transformer. If the plant uses that freed capacity to add new active load $\Delta P$ at a constant target power factor $\text{PF}_2$ up to the original apparent load $S_1$, the maximum added active power is $\Delta P = S_1(\text{PF}_2 - \text{PF}_1)$.

Where capacitors are installed determines how much of the plant wiring benefits from lower current *(Capehart et al., Ch. 6)*:

| Placement level | Location | Feeder $I^2R$ loss benefit | Cost & control trade-off |
|---|---|---|---|
| **Individual (Point-of-use)** | Directly across large motor terminals | Maximum: cuts current in branch feeder, MCC, and main transformer | Highest cost per kVAR; must never exceed $90\%$ of motor no-load $\text{kVAR}$ to prevent **self-excitation** overvoltage during coast-down |
| **Group (MCC bus)** | Motor Control Center serving several machines | Moderate: cuts current in sub-feeder and main transformer | Balanced cost; shares capacitance across non-coincident motors |
| **Central (Main substation)** | Automatic APFC bank at main LV switchgear | Transformer and upstream utility line only (branch feeders unchanged) | Lowest cost per kVAR; easiest automatic step switching and harmonic detuning |

### 3.3 Parallel harmonic resonance and 7% detuning reactors

On a transformer bus, the utility supply and step-down transformer form a series inductance $X_s$ (with short-circuit capacity $S_{\text{sc}} = S_{\text{tx}} / Z_{\text{pu}}$), while the shunt capacitor bank presents a parallel capacitance $X_c$. Looking from any VFD harmonic current source, $X_s$ and $X_c$ sit in parallel and resonate at the **parallel harmonic resonance order $h_r$** *(IEEE Std 519; Turner & Doty, Ch. 5)*:

$$h_r = \sqrt{\frac{S_{\text{sc}}}{Q_c}} = \sqrt{\frac{S_{\text{tx}}}{Z_{\text{pu}}\,Q_c}}$$

If $h_r$ falls near a strong VFD harmonic ($5\text{th}$, $7\text{th}$, $11\text{th}$, or $13\text{th}$), bus impedance spikes sharply, magnifying harmonic voltages and driving destructive harmonic currents through the capacitor cans. To prevent resonance, engineers install a **detuning reactor** in series with every capacitor step with detuning factor $p = X_L / X_C$ (standard **$p = 7\%$**, or $p = 5.67\%$ where $3\text{rd}$ harmonics are minimal). The series LC branch tunes to order $h_t$:

$$h_t = \frac{1}{\sqrt{p}} \quad \text{so at } p = 0.07:\quad h_t = \frac{1}{\sqrt{0.07}} = 3.78 \quad (226.8\text{ Hz on a } 60\text{ Hz grid})$$

Because the branch becomes inductive at all frequencies above $h_t = 3.78$, parallel resonance with the upstream transformer is mathematically impossible at the $5\text{th}$ ($300\text{ Hz}$) and all higher harmonics!

> [!tip] Quick fact
> **Detuning voltage rise across capacitor cans:** Adding a $7\%$ series reactor raises the fundamental voltage across the capacitor terminals by a factor of $1 / (1 - p) = 1 / 0.93 = 1.075$ ($+7.5\%$). On a $440\text{ V}$ or $460\text{ V}$ Philippine industrial bus, detuned banks therefore use $525\text{ V}$-rated capacitor cans to handle the continuous reactor voltage boost safely.

![[fub-03-economical-pf-and-resonance.webp|480]]
*Figure 3. Left: Gross demand savings, annualized capacitor EUAC, and convex net annual savings peaking at $\cos\phi_{2,\text{opt}} = 0.963$ in Worked Example 4. Right: Bus parallel harmonic impedance showing a sharp resonance peak near the 7th harmonic for an undetuned 450 kVAR bank versus safe detuning below the 5th harmonic with a 7% reactor.*

> [!example] Worked Example 4. Economical PF optimization, over-correction penalty, and harmonic resonance check
> A factory fed by a $1{,}500\text{ kVA}$ transformer ($Z = 5.5\%$) has a peak active load of $800\text{ kW}$ at $0.76$ lagging power factor. Its utility bills maximum apparent demand at $\text{PHP } 400/(\text{kVA}\cdot\text{mo})$. A detuned APFC capacitor bank costs $\text{PHP } 6{,}200/\text{kVAR}$ installed, lasts $10\text{ years}$ with zero salvage value at a $12\%$ MARR, and requires $\text{PHP } 200/(\text{kVAR}\cdot\text{yr})$ in annual O&M. Determine: (a) annualized capacitor cost $C$ (EUAC) and annual demand tariff $A$, (b) the most economical target power factor $\cos\phi_{2,\text{opt}}$ and required $Q_{c,\text{opt}}$, (c) net annual savings at $\cos\phi_{2,\text{opt}}$ compared to over-correcting to $0.995$, and (d) whether an undetuned $450\text{ kVAR}$ bank risks harmonic resonance on this $60\text{ Hz}$ bus and how a $7\%$ detuning reactor resolves it. *(Synthesis of Theraja Ch. 50, p. 2008; Blank & Tarquin, Ch. 6; IEEE Std 519)*
>
> **Basis.** Constant peak load $P = 800\text{ kW}$; neglect secondary feeder $I^2R$ energy savings in part (b) per standard Theraja formulation; upstream grid impedance negligible compared to transformer $Z_{\text{pu}} = 0.055$.
>
> **(a) Annual demand tariff $A$ and annualized capacitor EUAC $C$**
> $$A = (\text{PHP } 400/(\text{kVA}\cdot\text{mo}))(12\text{ mo/yr}) = \text{PHP } 4{,}800.00/(\text{kVA}\cdot\text{yr})$$
> $$(A/P,\,12\%,\,10) = \frac{0.12(1.12)^{10}}{(1.12)^{10} - 1} = \frac{0.37270}{2.10585} = 0.17698$$
> $$C = (\text{PHP } 6{,}200/\text{kVAR})(0.17698) + \text{PHP } 200/(\text{kVAR}\cdot\text{yr}) = \text{PHP } 1{,}297.30/(\text{kVAR}\cdot\text{yr})$$
>
> **(b) Most economical target power factor and optimal bank size**
> $$\sin\phi_{2,\text{opt}} = \frac{C}{A} = \frac{1{,}297.30}{4{,}800.00} = 0.27027 \implies \phi_{2,\text{opt}} = 15.680^\circ$$
> $$\cos\phi_{2,\text{opt}} = \sqrt{1 - (0.27027)^2} = 0.9628\ \text{lagging}$$
> $$\phi_1 = \arccos(0.76) = 40.536^\circ \implies \tan\phi_1 = 0.85519; \qquad \tan\phi_{2,\text{opt}} = 0.28072$$
> $$Q_{c,\text{opt}} = P(\tan\phi_1 - \tan\phi_{2,\text{opt}}) = (800\text{ kW})(0.85519 - 0.28072) = 459.55\text{ kVAR}$$
>
> **(c) Net annual savings at $\cos\phi_{2,\text{opt}} = 0.9628$ vs. $\text{PF} = 0.995$**
> $$S_1 = \frac{800\text{ kW}}{0.76} = 1{,}052.63\text{ kVA} \qquad S_{2,\text{opt}} = \frac{800\text{ kW}}{0.9628} = 830.92\text{ kVA}$$
> $$\Delta S_{\text{opt}} = 1{,}052.63 - 830.92 = 221.71\text{ kVA}\ \text{(transformer capacity released)}$$
> $$S_{\text{net, opt}} = (\text{PHP } 4{,}800)(221.71) - (\text{PHP } 1{,}297.30)(459.55) = \text{PHP } 468{,}018/\text{yr}$$
> At $\text{PF} = 0.995$ ($\tan\phi = 0.10038$):
> $$Q_{c,0.995} = (800)(0.85519 - 0.10038) = 603.83\text{ kVAR} \qquad \Delta S_{0.995} = 1{,}052.63 - 804.02 = 248.61\text{ kVA}$$
> $$S_{\text{net},0.995} = (\text{PHP } 4{,}800)(248.61) - (\text{PHP } 1{,}297.30)(603.83) = \text{PHP } 409{,}988/\text{yr}$$
> Pushing from $0.963$ to $0.995$ adds $144.3\text{ kVAR}$ of hardware for only $26.9\text{ kVA}$ of demand relief, **destroying $\text{PHP } 58{,}030/\text{yr}$** in net annual value.
>
> **(d) Harmonic resonance check on the $1{,}500\text{ kVA}$ transformer (with standard $450\text{ kVAR}$ bank)**
> $$S_{\text{sc}} = \frac{S_{\text{tx}}}{Z_{\text{pu}}} = \frac{1{,}500\text{ kVA}}{0.055} = 27{,}272.73\text{ kVA} = 27.27\text{ MVA}$$
> $$h_r = \sqrt{\frac{S_{\text{sc}}}{Q_c}} = \sqrt{\frac{27{,}272.73\text{ kVA}}{450\text{ kVAR}}} = 7.78$$
> An undetuned bank resonates at $h_r = 7.78$ ($467\text{ Hz}$), dangerously close to the **$7\text{th}$ harmonic ($420\text{ Hz}$)** generated by 6-pulse VFDs; when partial capacitor steps switch in (say $350\text{ kVAR}$), $h_r$ shifts directly onto $h = 8.8$ or, at higher step counts ($550\text{ kVAR}$), lands directly on $h = 7.04$. Installing $7\%$ detuning reactors tunes the branch to $h_t = 1/\sqrt{0.07} = 3.78$ ($226.8\text{ Hz}$), keeping the bank safely inductive at the $5\text{th}$, $7\text{th}$, and all higher harmonics.
>
> > [!success] Answer
> > (a) $A = \text{PHP } 4{,}800/(\text{kVA}\cdot\text{yr})$, $C = \text{PHP } 1{,}297.30/(\text{kVAR}\cdot\text{yr})$; (b) $\cos\phi_{2,\text{opt}} = 0.963$ lagging, $Q_{c,\text{opt}} = 459.6\text{ kVAR}$ (select standard $450\text{ kVAR}$ bank and frees $221.7\text{ kVA}$); (c) Net savings $= \text{PHP } 468{,}018/\text{yr}$ at $0.963$ vs. $\text{PHP } 409{,}988/\text{yr}$ at $0.995$ (over-correction loses $\text{PHP } 58{,}030/\text{yr}$); (d) Undetuned $h_r = 7.78$ risks $7\text{th}$-harmonic amplification; $7\%$ detuning reactors shift tuning to $h_t = 3.78$ ($226.8\text{ Hz}$), safely below the $5\text{th}$ harmonic.

---

## 4. Facility thermal accounting and Sankey balances

Beyond the main electrical switchgear, every process factory has a thermal fuel boundary: bulk vertical storage tanks holding Bunker C (heavy fuel oil) or diesel, positive-displacement fuel flowmeters feeding rotary-cup or pressure-jet boiler burners, insulated steam headers carrying saturated steam to cookers and dryers, and a condensate return tank collecting hot water back to the boiler room. Unlike electricity, which arrives in one unit ($\text{kWh}$), thermal fuels arrive in liters, kilograms, cubic meters, or barrels. Before an engineer can benchmark plant performance, classify the facility under Philippine Republic Act No. 11285, or evaluate a fuel switch, every stream must be translated into a common energy basis and audited through a complete thermal balance.

### 4.1 Multi-fuel unit conversions and site vs. source energy

To aggregate electricity and liquid or gaseous fuels cleanly, energy audits convert all utility bills into **Gigajoules ($\text{GJ}$)**, **kilowatt-hours equivalent ($\text{kWh}_{\text{eq}}$)**, or **Tonnes of Oil Equivalent ($\text{TOE}$)** *(Capehart et al., Ch. 2; DOE DC2023-12-0037)*:

$$1\text{ kWh} = 3{,}600\text{ kJ} = 3.6\text{ MJ} = 0.0036\text{ GJ} \qquad 1\text{ TOE} = 41.868\text{ GJ} = 11{,}630\text{ kWh}_{\text{eq}}$$

$$E_{\text{fuel}}\ (\text{GJ}) = \frac{m_{\text{fuel}} \cdot \text{HHV}}{10^6\text{ kJ/GJ}} = \frac{(V_{\text{fuel}}\,\rho_{\text{fuel}})\cdot\text{HHV}}{10^6\text{ kJ/GJ}}$$

As established in [[Introduction to Power Plants]], combustion fuels carry two distinct heating values:
- **Higher Heating Value ($\text{HHV}$, gross calorific value):** Assumes all water vapor formed by burning fuel hydrogen condenses back to liquid water, releasing its latent heat of vaporization ($h_{fg} \approx 2{,}442\text{ kJ/kg}$ at $25^\circ\text{C}$).
- **Lower Heating Value ($\text{LHV}$, net calorific value):** Assumes water vapor leaves the stack uncondensed as gas ($\text{LHV} = \text{HHV} - m_{\text{H}_2\text{O}}\,h_{fg}$).

Because $\text{LHV} < \text{HHV}$, a boiler's efficiency calculated on an LHV basis is always **higher** than on an HHV basis ($\eta_{\text{LHV}} = \eta_{\text{HHV}} \times \text{HHV}/\text{LHV}$): roughly $10\%$ to $11\%$ higher for natural gas and $6\%$ to $7\%$ higher for diesel and Bunker C oil. North American and Philippine boiler testing (ASME PTC 4 and DOE energy audits) standardize on **HHV**, whereas European equipment brochures often quote **LHV**.

> [!info] Site energy vs. source (primary) energy
> **Site energy** is the energy metered directly at the facility boundary ($1\text{ kWh}_e = 3.6\text{ MJ}$). **Source (primary) energy** traces electricity back through transmission losses and power-plant thermal efficiency ($\eta_{\text{grid}} \approx 0.33$ to $0.40$) to capture the raw fuel burned to generate it:
>
> $$E_{\text{source}} = \frac{E_{\text{elec, site}}}{\eta_{\text{grid}}} + \sum E_{\text{fuel, site}}$$
>
> Under RA 11285 / DOE DC2023-12-0037, Philippine Designated Establishment (DE) thresholds (**Type 1:** $500{,}000$ to $4{,}000{,}000\ \text{kWh}_{\text{eq}}/\text{yr}$; **Type 2:** $\ge 4{,}000{,}000\ \text{kWh}_{\text{eq}}/\text{yr}$) are computed on a **site $\text{kWh}_{\text{eq}}$** basis *(see [[Energy management & auditing]])*.
>
> *(ASHRAE 211; DOE DC2023-12-0037)*

### 4.2 Delivered useful thermal cost and facility thermal balance

Comparing raw fuel prices per liter or per $\text{kWh}$ is meaningless until converted into **cost per delivered useful thermal GJ**, which accounts for both energy density and conversion efficiency $\eta_{\text{conv}}$ (or heating $\text{COP}$ for a heat pump) *(Turner & Doty, Ch. 3)*:

$$c_{\text{useful}} = \frac{c_{\text{fuel}}}{\text{HV}_{\text{unit}} \cdot \eta_{\text{conv}}} \qquad \left(\text{or } c_{\text{useful, HP}} = \frac{c_{\text{elec}}}{0.0036\ \text{GJ/kWh} \cdot \text{COP}}\right)$$

Once fuel enters the boiler, a **Sankey thermal energy balance** tracks every megajoule from the burner to the final process load:

$$E_{\text{fuel, HHV}} = Q_{\text{useful, process}} + Q_{\text{dry flue}} + Q_{\text{moisture/H}_2} + Q_{\text{blowdown}} + Q_{\text{radiation}} + Q_{\text{dist/traps/condensate}}$$

Even when a boiler achieves $81\%$ direct thermal efficiency at its steam nozzle, leaking steam traps and dumped hot condensate routinely strip another $10\%$ to $15\%$ before heat reaches the product. Measuring boiler efficiency alone misses those downstream losses; only a facility-wide thermal balance exposes them.

> [!tip] Quick fact
> **Direct vs. indirect boiler efficiency:** The **direct (input-output) method** computes $\eta_b = \dot{m}_s(h_s - h_{fw}) / (\dot{m}_f \cdot \text{HHV})$, which requires accurate steam and fuel flowmeters. The **indirect (heat-loss) method** measures flue-gas temperature, $\text{O}_2/\text{CO}_2$, and blowdown to sum individual percentage losses ($\eta_b = 100\% - \sum L_i$), pinpointing *where* fuel is wasted even when no steam flowmeter is installed *(Turner & Doty, Ch. 3)*.

![[fub-04-thermal-sankey-and-cost.webp|480]]
*Figure 4. Left: Facility thermal energy flow breakdown from 100% Bunker C HHV input through boiler boundary (81.1% steam output) to final useful process heat (69.5%) and losses in Worked Example 5. Right: Delivered useful thermal cost (PHP/GJ) across industrial heat pump, Bunker C boiler, diesel boiler, and electric resistance heating.*

> [!example] Worked Example 5. Multi-fuel thermal accounting, HHV vs. LHV efficiency, and delivered heat cost
> A Philippine food-processing facility logs the following monthly utility bills:
> - Electricity: $310{,}000\ \text{kWh/mo}$ at $\text{PHP } 9.20/\text{kWh}$
> - Bunker C (HFO) for process boiler: $42{,}000\ \text{L/mo}$ ($\rho = 0.96\text{ kg/L}$, $\text{HHV} = 42{,}800\text{ kJ/kg}$, $\text{LHV} = 40{,}200\text{ kJ/kg}$) at $\text{PHP } 44.00/\text{L}$
> - Diesel for forklifts and standby genset: $6{,}500\ \text{L/mo}$ ($\rho = 0.85\text{ kg/L}$, $\text{HHV} = 45{,}500\text{ kJ/kg}$) at $\text{PHP } 60.00/\text{L}$
>
> The Bunker C boiler generates $575\text{ tonnes/mo}$ of saturated steam at $0.8\text{ MPa}$ ($h_g = 2{,}769.1\text{ kJ/kg}$) from feedwater at $80^\circ\text{C}$ ($h_f = 334.97\text{ kJ/kg}$). Determine: (a) total monthly site energy in $\text{GJ}$, $\text{TOE}$, and $\text{kWh}_{\text{eq}}$, and the plant's RA 11285 classification, (b) total monthly source energy assuming $36\%$ grid efficiency, (c) boiler thermal efficiency on both HHV and LHV bases, and (d) delivered useful thermal cost ($\text{PHP/GJ}$) comparing the existing Bunker C boiler, a diesel boiler ($\eta_{\text{HHV}} = 84\%$), an electric resistance boiler ($\eta = 98\%$), and an industrial heat pump ($\text{COP} = 3.5$). *(Adapted from DOE DC2023-12-0037; Cengel & Boles, Tables A-4 & A-5; Capehart et al., Ch. 2)*
>
> **Basis.** $1\text{ kWh} = 0.0036\text{ GJ}$; $1\text{ TOE} = 41.868\text{ GJ}$; steady monthly consumption over 12 months; saturated steam and water enthalpies from Cengel & Boles 8e SI (Tables A-4 and A-5).
>
> **(a) Monthly site energy and RA 11285 tier**
> $$E_{\text{elec}} = (310{,}000\text{ kWh})(0.0036\text{ GJ/kWh}) = 1{,}116.00\text{ GJ}$$
> $$m_{\text{HFO}} = (42{,}000\text{ L})(0.96\text{ kg/L}) = 40{,}320.0\text{ kg}$$
> $$E_{\text{HFO}} = \frac{(40{,}320.0\text{ kg})(42{,}800\text{ kJ/kg})}{10^6\text{ kJ/GJ}} = 1{,}725.70\text{ GJ} \quad \left(479{,}360\text{ kWh}_{\text{eq}}\right)$$
> $$m_{\text{diesel}} = (6{,}500\text{ L})(0.85\text{ kg/L}) = 5{,}525.0\text{ kg}$$
> $$E_{\text{diesel}} = \frac{(5{,}525.0\text{ kg})(45{,}500\text{ kJ/kg})}{10^6\text{ kJ/GJ}} = 251.39\text{ GJ} \quad \left(69{,}830\text{ kWh}_{\text{eq}}\right)$$
> $$E_{\text{site, mo}} = 1{,}116.00 + 1{,}725.70 + 251.39 = 3{,}093.08\text{ GJ/mo}$$
> $$E_{\text{site, TOE}} = \frac{3{,}093.08\text{ GJ}}{41.868\text{ GJ/TOE}} = 73.88\text{ TOE/mo}$$
> $$E_{\text{site, kWh-eq}} = \frac{3{,}093.08\text{ GJ}}{0.0036\text{ GJ/kWh}} = 859{,}190\text{ kWh}_{\text{eq}}/\text{mo} \implies 10{,}310{,}278\text{ kWh}_{\text{eq}}/\text{yr}$$
> Since annual consumption exceeds $4{,}000{,}000\text{ kWh}_{\text{eq}}/\text{yr}$, the plant is a **Type 2 Designated Establishment** under RA 11285.
>
> **(b) Monthly source (primary) energy ($\eta_{\text{grid}} = 0.36$)**
> $$E_{\text{source}} = \frac{1{,}116.00\text{ GJ}}{0.36} + 1{,}725.70\text{ GJ} + 251.39\text{ GJ} = 3{,}100.00 + 1{,}977.08 = 5{,}077.08\text{ GJ/mo}$$
>
> **(c) Boiler efficiency on HHV vs. LHV basis**
> $$Q_{\text{steam}} = \frac{(575{,}000\text{ kg})(2{,}769.1 - 334.97\text{ kJ/kg})}{10^6\text{ kJ/GJ}} = \frac{(575{,}000)(2{,}434.13)}{10^6} = 1{,}399.62\text{ GJ/mo}$$
> $$\eta_{b,\text{HHV}} = \frac{1{,}399.62\text{ GJ}}{1{,}725.70\text{ GJ}} \times 100\% = 81.10\%$$
> $$E_{\text{HFO, LHV}} = \frac{(40{,}320.0\text{ kg})(40{,}200\text{ kJ/kg})}{10^6\text{ kJ/GJ}} = 1{,}620.86\text{ GJ}$$
> $$\eta_{b,\text{LHV}} = \frac{1{,}399.62\text{ GJ}}{1{,}620.86\text{ GJ}} \times 100\% = 86.35\%$$
>
> **(d) Cost per delivered useful thermal GJ**
> $$c_{\text{HFO, fuel}} = \frac{\text{PHP } 44.00/\text{L}}{(0.96\text{ kg/L})(0.0428\text{ GJ/kg})} = \text{PHP } 1{,}070.87/\text{GJ} \implies c_{\text{HFO, useful}} = \frac{1{,}070.87}{0.8110} = \text{PHP } 1{,}320.35/\text{GJ}$$
> $$c_{\text{diesel, fuel}} = \frac{\text{PHP } 60.00/\text{L}}{(0.85\text{ kg/L})(0.0455\text{ GJ/kg})} = \text{PHP } 1{,}551.39/\text{GJ} \implies c_{\text{diesel, useful}} = \frac{1{,}551.39}{0.84} = \text{PHP } 1{,}846.89/\text{GJ}$$
> $$c_{\text{elec, site}} = \frac{\text{PHP } 9.20/\text{kWh}}{0.0036\text{ GJ/kWh}} = \text{PHP } 2{,}555.56/\text{GJ}$$
> $$c_{\text{elec res, useful}} = \frac{2{,}555.56}{0.98} = \text{PHP } 2{,}607.71/\text{GJ} \qquad c_{\text{HP, useful}} = \frac{2{,}555.56}{3.5} = \text{PHP } 730.16/\text{GJ}$$
>
> > [!success] Answer
> > (a) Site energy $= 3{,}093.1\text{ GJ/mo} = 73.88\text{ TOE/mo} = 859{,}190\text{ kWh}_{\text{eq}}/\text{mo}$ ($10.31\text{ GWh}_{\text{eq}}/\text{yr}$, **RA 11285 Type 2 DE**); (b) Source energy $= 5{,}077.1\text{ GJ/mo}$; (c) $\eta_{b,\text{HHV}} = 81.1\%$, $\eta_{b,\text{LHV}} = 86.4\%$; (d) Delivered useful heat cost: **Heat Pump $\text{PHP } 730/\text{GJ}$** $<$ Bunker C boiler $\text{PHP } 1{,}320/\text{GJ}$ $<$ Diesel boiler $\text{PHP } 1{,}847/\text{GJ}$ $<$ Electric resistance $\text{PHP } 2{,}608/\text{GJ}$.

---

## 5. Thermal energy baselines and CUSUM tracking

Comparing this month's fuel bill directly against last month's fuel bill is one of the most common mistakes in plant management. If production falls by $20\%$ during a rainy month, boiler fuel drops even if three steam traps failed wide open and wasted $80\text{ GJ}$ of steam. Conversely, if a factory runs at peak holiday output, total fuel climbs even after a new flue-gas economizer cuts real energy intensity. To separate genuine equipment performance from swings in output or weather, ISO 50001 and ASHRAE Guideline 14 require a statistical **Energy Baseline (EnB)** model paired with a **CUSUM** tracking chart.

### 5.1 Linear energy-production regression and the SEC utilization fallacy

For a manufacturing plant whose fuel consumption is driven primarily by production output $P_{\text{prod}}$ (tonnes, cases, or units per month), plotting 12 months of baseline thermal energy $E$ against $P_{\text{prod}}$ yields a linear **Ordinary Least Squares (OLS)** regression model *(ISO 50006; Capehart et al., Ch. 4)*:

$$E_{\text{pred}} = E_0 + m \, P_{\text{prod}}$$

$$m = \frac{\sum (P_k - \bar{P})(E_k - \bar{E})}{\sum (P_k - \bar{P})^2} = \frac{S_{PE}}{S_{PP}} \qquad E_0 = \bar{E} - m\,\bar{P}$$

Each regression parameter has a direct physical meaning on the plant floor:
- **Intercept $E_0$ (fixed baseload energy, $\text{GJ/mo}$):** Fuel burned even at zero production to keep boiler headers pressurized, offset pipe and tank radiation losses, maintain hot standby, and run base HVAC or lighting. A high $E_0$ relative to average monthly consumption signals excessive standby waste or poor shutdown discipline.
- **Slope $m$ (marginal energy intensity, $\text{GJ/tonne}$):** The true incremental thermal energy required to process one additional tonne of product.

Dividing the baseline equation by production $P_{\text{prod}}$ exposes a classic audit trap:

$$\text{SEC} = \frac{E}{P_{\text{prod}}} = \frac{E_0}{P_{\text{prod}}} + m$$

Because fixed baseload $E_0$ is spread over more tonnes at high output, **raw Specific Energy Consumption ($\text{SEC}$) falls hyperbolically as production rises**, even when zero efficiency improvements have occurred! Judging a plant's energy manager by raw monthly $\text{SEC}$ rewards busy months and unfairly punishes slow months.

> [!tip] Quick fact
> **Avoid the raw SEC fallacy:** Never compare two months' raw $\text{SEC}$ ($\text{GJ/tonne}$) directly if production volume changed significantly and the plant carries a non-zero baseload $E_0$. Always compare actual monthly energy $E_{\text{actual}}$ against the **regression-predicted baseline energy** $E_{\text{pred}} = E_0 + m\,P_{\text{prod}}$ evaluated at the *same* production volume *(ISO 50006)*.

### 5.2 Weather normalization (CDD/HDD) and ASHRAE Guideline 14 fit criteria

For commercial buildings, hospitals and conditioned warehouses, thermal and cooling energy depends primarily on outdoor temperature rather than production tonnes. Engineers normalize weather using **Cooling Degree-Days ($\text{CDD}$)** in tropical climates like the Philippines and **Heating Degree-Days ($\text{HDD}$)** in cold climates *(ASHRAE Guideline 14; Turner & Doty, Ch. 18)*:

$$\text{CDD} = \sum_{d=1}^{N} \max\left(0,\; T_{\text{avg},d} - T_{\text{bal}}\right) \qquad \text{HDD} = \sum_{d=1}^{N} \max\left(0,\; T_{\text{bal}} - T_{\text{avg},d}\right)$$

where $T_{\text{avg},d} = (T_{\text{max},d} + T_{\text{min},d})/2$ is the daily mean dry-bulb temperature and $T_{\text{bal}}$ is the building **balance-point temperature** (historically $18.3^\circ\text{C}$ / $65^\circ\text{F}$ for standard weather tables, though internally loaded tropical buildings often switch to mechanical cooling at $T_{\text{bal}} = 20^\circ\text{C}$ to $22^\circ\text{C}$). When both production and weather drive energy use, a multivariable linear regression ($E = E_0 + m_1 P_{\text{prod}} + m_2\,\text{CDD}$) captures both drivers simultaneously.

To verify that a monthly regression baseline is statistically reliable for IPMVP Option C Measurement and Verification (M&V), **ASHRAE Guideline 14-2014** sets three goodness-of-fit criteria *(ASHRAE Guideline 14, Sec. 5.2)*:

$$R^2 = 1 - \frac{\sum (E_k - \hat{E}_k)^2}{\sum (E_k - \bar{E})^2} \qquad \text{CV(RMSE)} = \frac{1}{\bar{E}}\sqrt{\frac{\sum (E_k - \hat{E}_k)^2}{n - p}} \times 100\%$$

$$\text{NMBE} = \frac{\sum (E_k - \hat{E}_k)}{(n - p)\,\bar{E}} \times 100\%$$

where $n$ is the number of billing months (typically 12) and $p$ is the number of fitted parameters ($p = 2$ for a simple linear model $E_0 + m P$). For monthly utility models, ASHRAE Guideline 14 requires **$\text{CV(RMSE)} \le 15\%$** and **$\text{NMBE}$ within $\pm 5\%$** (and engineering practice generally seeks $R^2 \ge 0.75$). Note that OLS regression forces $\sum (E_k - \hat{E}_k) = 0$, so $\text{NMBE} = 0\%$ automatically on the baseline training dataset.

### 5.3 CUSUM (Cumulative Sum of Differences) control charts

Once the baseline model is validated, ongoing **Monitoring and Targeting (M&T)** computes the monthly energy residual $r_k = E_{\text{actual},k} - E_{\text{pred},k}$ and plots its running total, the **CUSUM** *(ISO 50006; Capehart et al., Ch. 4)*:

$$\text{CUSUM}_n = \sum_{k=1}^{n} \left(E_{\text{actual},k} - E_{\text{pred},k}\right)$$

> [!info] Reading a CUSUM chart
> A **CUSUM chart** turns noisy monthly residuals into crisp straight-line segments whose slope equals the **rate of energy waste or savings per month**:
> - **Horizontal line (slope $\approx 0$):** Plant is operating right on its baseline model.
> - **Downward slope ($r_k < 0$):** Plant is using *less* energy than predicted (verified ECM savings).
> - **Upward slope ($r_k > 0$):** Plant is using *more* energy than predicted (equipment fault, fouled heat exchanger, stuck steam trap, or poor operating discipline).
> - **Sharp bend (inflection point):** Pinpoints the exact month an ECM took effect or a hidden mechanical failure began.
>
> *(ISO 50006; Turner & Doty, Ch. 18)*

![[fub-05-baseline-regression-sec-cusum.webp|480]]
*Figure 5. Top left: 12-month OLS thermal baseline regression showing baseload intercept $E_0 = 594.2\text{ GJ/mo}$ and marginal slope $m = 2.192\text{ GJ/t}$ from Worked Example 6. Top right: Hyperbolic SEC curve illustrating why higher factory output lowers raw SEC without any real efficiency gain. Bottom: 6-month post-retrofit CUSUM chart separating verified economizer savings (Months 1-3) from a mid-year steam trap drift (Months 4-6).*

> [!example] Worked Example 6. OLS thermal baseline, SEC fallacy check, and post-retrofit CUSUM
> A chemical plant records 12 baseline months of production $P_{\text{prod}}$ ($\text{tonnes/mo}$) and boiler fuel consumption $E$ ($\text{GJ/mo}$):
>
> | Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|
> | $P_{\text{prod}}$ ($\text{t}$) | 420 | 480 | 550 | 610 | 680 | 740 | 790 | 720 | 640 | 580 | 510 | 450 |
> | $E$ ($\text{GJ}$) | 1540 | 1620 | 1835 | 1900 | 2115 | 2190 | 2360 | 2135 | 2020 | 1840 | 1740 | 1555 |
>
> From these 12 months: $\bar{P} = 597.50\text{ t/mo}$, $\bar{E} = 1{,}904.17\text{ GJ/mo}$, $S_{PP} = 158{,}425\text{ t}^2$, $S_{PE} = 347{,}325\text{ t}\cdot\text{GJ}$, $S_{EE} = 771{,}791.7\text{ GJ}^2$, and residual sum of squares $\text{SSE} = 10{,}329.43\text{ GJ}^2$.
> After installing a flue-gas economizer, 6 post-retrofit months record:
> - Month 1: $520\text{ t}$, $1{,}620\text{ GJ}$; Month 2: $600\text{ t}$, $1{,}795\text{ GJ}$; Month 3: $660\text{ t}$, $1{,}920\text{ GJ}$
> - Month 4: $630\text{ t}$, $2{,}035\text{ GJ}$; Month 5: $580\text{ t}$, $1{,}945\text{ GJ}$; Month 6: $690\text{ t}$, $2{,}215\text{ GJ}$
>
> Determine: (a) OLS baseline equation ($E_0$ and $m$), (b) $R^2$ and $\text{CV(RMSE)}$ against ASHRAE Guideline 14 limits, (c) predicted raw SEC at $420\text{ t}$ vs. $790\text{ t}$ to demonstrate the utilization fallacy, and (d) the 6-month CUSUM table and engineering diagnosis. *(Board-style synthesis on ISO 50006; ASHRAE Guideline 14, Sec. 5)*
>
> **Basis.** $n = 12$ baseline months; $p = 2$ regression parameters ($n - p = 10$ degrees of freedom).
>
> **(a) OLS baseline parameters**
> $$m = \frac{S_{PE}}{S_{PP}} = \frac{347{,}325\text{ t}\cdot\text{GJ}}{158{,}425\text{ t}^2} = 2.1924\text{ GJ/tonne}$$
> $$E_0 = \bar{E} - m\,\bar{P} = 1{,}904.17 - (2.1924)(597.50) = 594.23\text{ GJ/mo}$$
> $$E_{\text{pred}} = 594.23 + 2.1924\,P_{\text{prod}}\quad (\text{GJ/mo})$$
>
> **(b) Statistical goodness-of-fit (ASHRAE Guideline 14)**
> $$R^2 = 1 - \frac{\text{SSE}}{S_{EE}} = 1 - \frac{10{,}329.43}{771{,}791.67} = 0.9866\ \text{(strong linear fit, } \ge 0.75\text{)}$$
> $$\text{RMSE} = \sqrt{\frac{\text{SSE}}{n - 2}} = \sqrt{\frac{10{,}329.43}{10}} = 32.14\text{ GJ/mo}$$
> $$\text{CV(RMSE)} = \frac{32.14\text{ GJ/mo}}{1{,}904.17\text{ GJ/mo}} \times 100\% = 1.69\% \le 15\%\ \text{(passes ASHRAE Guideline 14)}$$
>
> **(c) Raw SEC at low vs. high production (utilization fallacy)**
> $$\text{SEC}(420\text{ t}) = \frac{594.23}{420} + 2.1924 = 1.4148 + 2.1924 = 3.607\text{ GJ/tonne}$$
> $$\text{SEC}(790\text{ t}) = \frac{594.23}{790} + 2.1924 = 0.7522 + 2.1924 = 2.945\text{ GJ/tonne}$$
> Raw SEC falls by $18.4\%$ purely because higher output dilutes the $594.2\text{ GJ/mo}$ fixed baseload, with zero change in boiler or process efficiency.
>
> **(d) Post-retrofit CUSUM table and diagnosis**
>
> | Post Mo | $P_{\text{prod}}$ ($\text{t}$) | $E_{\text{actual}}$ ($\text{GJ}$) | $E_{\text{pred}}$ ($\text{GJ}$) | Diff $r_k = E_{\text{act}} - E_{\text{pred}}$ ($\text{GJ}$) | $\text{CUSUM}$ ($\text{GJ}$) |
> |---|---|---|---|---|---|
> | 1 | 520 | 1,620.0 | 1,734.3 | $-114.3$ | $-114.3$ |
> | 2 | 600 | 1,795.0 | 1,909.6 | $-114.6$ | $-228.9$ |
> | 3 | 660 | 1,920.0 | 2,041.2 | $-121.2$ | **$-350.1$** |
> | 4 | 630 | 2,035.0 | 1,975.4 | $+59.6$ | $-290.5$ |
> | 5 | 580 | 1,945.0 | 1,865.8 | $+79.2$ | $-211.3$ |
> | 6 | 690 | 2,215.0 | 2,107.0 | $+108.0$ | $-103.3$ |
>
> > [!success] Answer
> > (a) $E_{\text{pred}} = 594.2 + 2.192\,P_{\text{prod}}$ ($\text{GJ/mo}$); (b) $R^2 = 0.987$, $\text{CV(RMSE)} = 1.69\%$ (passes ASHRAE Guideline 14 limit of $\le 15\%$); (c) Raw SEC drops from $3.607$ to $2.945\text{ GJ/t}$ purely from output dilution; (d) Months 1 to 3 verify economizer savings of **$116.7\text{ GJ/mo}$** ($-350.1\text{ GJ}$ cumulative), followed by a sharp upward reversal starting in **Month 4** averaging **$+82.3\text{ GJ/mo}$** above baseline (indicating a new fault such as failed steam traps or boiler tube fouling that erased $246.8\text{ GJ}$ of savings over Months 4 to 6).

---

## 6. Self-checks

> [!question]- 1. Why does a single 15-minute peak during a hot May afternoon continue inflating a factory's electricity bill in October?
> > [!success]- Answer
> > Under a **demand ratchet clause** (typically $70\%$ to $85\%$ of the highest peak in the preceding 11 months), the May peak locks in a minimum billing demand floor ($P_{\text{ratchet}} = r_{\text{ratchet}} P_{\text{May}}$). Even when October's measured peak drops below that floor, the utility still bills the higher ratcheted demand.

> [!question]- 2. A plant installs a bank of $480\text{ V}$-rated capacitors on a $400\text{ V}$, $60\text{ Hz}$ bus. What percentage of its nameplate $\text{kVAR}$ rating does the bank actually deliver?
> > [!success]- Answer
> > Reactive output scales with voltage squared: $Q_{\text{actual}} / Q_{\text{rated}} = (400/480)^2 = (5/6)^2 = 0.6944$, or only **$69.4\%$** of nameplate $\text{kVAR}$ (a $30.6\%$ derating loss).

> [!question]- 3. Why do low-voltage industrial capacitor banks use Delta ($\Delta$) wiring instead of Wye ($Y$) wiring?
> > [!success]- Answer
> > Each Delta leg sees full line-to-line voltage $V_L$ instead of $V_L / \sqrt{3}$. Because $Q \propto C V^2$, Delta delivers the same three-phase $\text{kVAR}$ using **one-third the capacitance per phase** ($C_\Delta = C_Y / 3$) and lowers hardware cost.

> [!question]- 4. A factory with heavy VFD loads achieves a displacement power factor of $0.99$ lagging using shunt capacitors, yet the revenue meter still shows a true power factor of $0.91$. Why can adding more capacitors not fix the remaining gap?
> > [!success]- Answer
> > True power factor is $\text{TPF} = \text{DPF} / \sqrt{1 + \text{THD}_I^2}$. Shunt capacitors cancel only fundamental reactive power $Q$ (raising DPF); they cannot remove harmonic distortion current ($\text{THD}_I \approx 43\%$ here). Fixing distortion requires harmonic filters, line reactors, or active front-end drives.

> [!question]- 5. In the economical power factor formula $\cos\phi_{2,\text{opt}} = \sqrt{1 - (C/A)^2}$, why does the starting power factor $\cos\phi_1$ disappear from the result?
> > [!success]- Answer
> > Because $\cos\phi_1$ enters the net savings function $S_{\text{net}}(\phi_2) = A P(\sec\phi_1 - \sec\phi_2) - C P(\tan\phi_1 - \tan\phi_2)$ only as an additive constant. Its derivative with respect to $\phi_2$ is zero, so the optimal marginal stopping point depends strictly on the cost-to-tariff ratio $C/A$ (provided $\cos\phi_1 < \cos\phi_{2,\text{opt}}$).

> [!question]- 6. A boiler brochure quotes $91\%$ efficiency on an LHV basis for a natural-gas boiler ($\text{HHV}/\text{LHV} = 1.11$). What is its efficiency on the Philippine / ASME HHV basis?
> > [!success]- Answer
> > $\eta_{\text{HHV}} = \eta_{\text{LHV}} \times (\text{LHV}/\text{HHV}) = 91\% / 1.11 = \mathbf{82.0\%}$. Always verify whether a vendor quote is on LHV or HHV before comparing bids.

> [!question]- 7. On a CUSUM chart ($r_k = E_{\text{actual},k} - E_{\text{pred},k}$), what does a sudden downward bend in Month 5 mean, and what does the steepness of that downward line measure?
> > [!success]- Answer
> > A downward bend means actual energy dropped *below* baseline prediction starting in Month 5 (an energy conservation measure or operational fix took effect). The slope ($\Delta\text{CUSUM}/\Delta t$) equals the **monthly rate of energy savings** in $\text{GJ/mo}$ or $\text{kWh/mo}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Industrial electrical bill with ratchet and TOU shift
- **Spot it:** Given monthly $\text{kWh}$ (peak/off-peak), $\text{kVARh}$, measured $\text{kW}$ peak, historical 11-month peak with a ratchet percentage, and a PF floor (usually $0.85$).
- **3-Minute Steps:**
  1. Compute $P_{\text{bill, base}} = \max(P_{\text{meas}},\; r_{\text{ratchet}} P_{\text{11-mo}})$.
  2. Compute $\text{PF}_{\text{avg}} = \text{kWh} / \sqrt{\text{kWh}^2 + \text{kVARh}^2}$.
  3. If $\text{PF}_{\text{avg}} < \text{PF}_{\text{floor}}$, multiply $P_{\text{bill, base}}$ by $(\text{PF}_{\text{floor}} / \text{PF}_{\text{avg}})$ (or apply the exact tariff penalty clause stated).
  4. Sum Demand Charge + Peak Energy Charge + Off-Peak Energy Charge + Fixed Charge.
  5. For TOU load shifting, multiply shifted $\text{kWh}$ by $(r_{\text{peak}} - r_{\text{offpeak}})$ only; never multiply by the average bill rate.
- **Traps & conventions:** Forgetting to check whether the ratchet floor exceeds measured peak; using average bill $\text{PHP/kWh}$ instead of marginal rate spread for TOU savings.
- **Sanity check:** $\text{LF}_{\text{bill}} \le \text{LF}_{\text{meas}} \le 1.0$; Philippine industrial average bill rates typically land between $\text{PHP } 7$ and $\text{PHP } 12/\text{kWh}$.

### Pattern 2: Capacitor bank sizing and voltage derating
- **Spot it:** Given $P$ ($\text{kW}$), $\text{PF}_1$, target $\text{PF}_2$, bus voltage $V_L$, frequency $f$, and possibly a different capacitor nameplate voltage $V_{\text{rated}}$.
- **3-Minute Steps:**
  1. Compute $Q_c = P(\tan(\arccos\text{PF}_1) - \tan(\arccos\text{PF}_2))$.
  2. If $V_{\text{rated}} \neq V_{\text{bus}}$, scale required nameplate rating: $Q_{\text{nameplate}} = Q_c (V_{\text{rated}}/V_{\text{bus}})^2$.
  3. For per-phase capacitance ($\omega = 2\pi f$): $C_\Delta = Q_c / (3\omega V_L^2)$ and $C_Y = 3 C_\Delta$.
  4. For feeder loss reduction: $\%\Delta P_{\text{loss}} = [1 - (\text{PF}_1/\text{PF}_2)^2]\times 100\%$.
- **Traps & conventions:** Using $V_{\text{phase}}$ instead of $V_L$ in $C_\Delta$; forgetting to square the voltage ratio $(V_{\text{bus}}/V_{\text{rated}})^2$; mixing $\text{kVAR}$ and $\text{VAR}$ (factor of $10^3$) when computing $\mu\text{F}$.
- **Sanity check:** $C_Y$ must be exactly $3 \times C_\Delta$; raising PF from $0.75$ to $0.95$ cuts $I^2R$ losses by roughly $38\%$.

### Pattern 3: Overexcited Synchronous Motor Compensation
- **Spot it:** Existing plant load ($P_1$, $\text{PF}_1$) plus a new synchronous motor delivering shaft power $P_{\text{shaft}}$ at efficiency $\eta_m$ to bring total plant PF to $\text{PF}_{\text{tot}}$.
- **3-Minute Steps:**
  1. Find motor electrical input $P_{m,\text{in}} = P_{\text{shaft}} / \eta_m$, then $P_{\text{tot}} = P_1 + P_{m,\text{in}}$.
  2. Compute $Q_1 = P_1 \tan(\arccos\text{PF}_1)$ and $Q_{\text{tot}} = P_{\text{tot}} \tan(\arccos\text{PF}_{\text{tot}})$.
  3. Find $Q_m = Q_{\text{tot}} - Q_1$ (negative means leading).
  4. Compute $S_m = \sqrt{P_{m,\text{in}}^2 + Q_m^2}$ and $\text{PF}_m = P_{m,\text{in}} / S_m$ (leading if $Q_m < 0$).
- **Traps & conventions:** Adding shaft power directly to $P_1$ without dividing by $\eta_m$; forgetting to label $\text{PF}_m$ as **leading**.
- **Sanity check:** $S_m > P_{m,\text{in}}$ and $S_m > |Q_m|$.

### Pattern 4: Economical PF Optimization and Harmonic Resonance Order
- **Spot it:** Given annual $\text{kVA}$ demand charge $A$, capacitor cost + MARR + life (or annual cost $C$), or transformer $\text{kVA}$ + $\%Z$ + capacitor $\text{kVAR}$.
- **3-Minute Steps:**
  1. Convert monthly $\text{kVA}$ charge to annual $A = 12 r_{\text{kVA, mo}}$ and installed capacitor cost to EUAC $C = C_{\text{cap}}(A/P, i, n) + C_{\text{O\&M}}$.
  2. Compute $\sin\phi_{2,\text{opt}} = C/A$, then $\cos\phi_{2,\text{opt}} = \sqrt{1 - (C/A)^2}$.
  3. Compute $Q_{c,\text{opt}} = P(\tan\phi_1 - \tan\phi_{2,\text{opt}})$ and $\Delta S = P(1/\text{PF}_1 - 1/\text{PF}_{2,\text{opt}})$.
  4. For harmonic resonance: $S_{\text{sc}} = S_{\text{tx}} / Z_{\text{pu}}$, then $h_r = \sqrt{S_{\text{sc}} / Q_c}$; compare against odd VFD harmonics ($5, 7, 11, 13$).
- **Traps & conventions:** Mixing monthly $r_{\text{kVA}}$ with annual $C$ (must both be per year); entering $Z = 5.5\%$ as $5.5$ instead of $0.055$.
- **Sanity check:** Typical industrial $\cos\phi_{2,\text{opt}}$ lands between $0.92$ and $0.98$; $7\%$ detuning always gives $h_t = 3.78$.

### Pattern 5: Multi-fuel accounting and baseline CUSUM
- **Spot it:** Multiple utility fuels (L, kg, kWh), HHV/LHV boiler efficiency, delivered heat cost ($\text{PHP/GJ}$), or regression baseline ($E_0, m$) + monthly CUSUM.
- **3-Minute Steps:**
  1. Convert all fuels to $\text{GJ}$ ($m \cdot \text{HHV}/10^6$; $\text{kWh} \times 0.0036$); divide by $41.868$ for $\text{TOE}$ or by $0.0036$ for $\text{kWh}_{\text{eq}}$.
  2. Delivered useful cost: $c_{\text{useful}} = c_{\text{fuel, GJ}} / \eta_{\text{conv}}$ (or $c_{\text{elec, GJ}} / \text{COP}$).
  3. OLS baseline: $m = S_{PE}/S_{PP}$, $E_0 = \bar{E} - m\bar{P}$; check $\text{CV(RMSE)} \le 15\%$.
  4. CUSUM: $r_k = E_{\text{act},k} - (E_0 + m P_k)$, then sum $r_k$ cumulatively.
- **Traps & conventions:** Forgetting fuel density $\rho$ when fuel is billed in liters; reversing the sign of CUSUM ($E_{\text{act}} - E_{\text{pred}}$ means negative = savings, positive = waste).
- **Sanity check:** $\eta_{\text{LHV}} > \eta_{\text{HHV}}$ always; source energy $>$ site energy whenever electricity is used.

---

## Appendix A. Formula Sheet

### Electrical billing and demand tariffs
- **15-minute demand:** $P_d = \Delta E_{\text{15-min}} / (0.25\text{ h})$ [$\text{kW}$]
- **Ratcheted billing demand:** $P_{\text{bill}} = \max(P_{\text{meas}},\; r_{\text{ratchet}} P_{\text{peak, 11-mo}},\; P_{\text{contract, min}})$ [$\text{kW}$ or $\text{kVA}$]
- **Monthly average power factor:** $\text{PF}_{\text{avg}} = \dfrac{\text{kWh}}{\sqrt{\text{kWh}^2 + \text{kVARh}^2}}$ [dimensionless]
- **Load factor & Demand factor:** $\text{LF} = \dfrac{E_{\text{period}}}{P_{\text{peak}}\,t_{\text{period}}}$, $\quad \text{DF} = \dfrac{P_{\text{peak}}}{P_{\text{connected}}}$ [dimensionless]

### Power factor correction and harmonics
- **True power factor with harmonics:** $\text{TPF} = \dfrac{\cos\phi}{\sqrt{1 + \text{THD}_I^2}}$, $\quad S_{\text{true}} = \sqrt{P^2 + Q^2 + D^2}$ [$\text{kVA}$]
- **Required capacitor bank:** $Q_c = P(\tan\phi_1 - \tan\phi_2)$ [$\text{kVAR}$]
- **Voltage & frequency derating:** $Q_{\text{actual}} = Q_{\text{rated}}\left(\dfrac{V_{\text{actual}}}{V_{\text{rated}}}\right)^2 \left(\dfrac{f_{\text{actual}}}{f_{\text{rated}}}\right)$ [$\text{kVAR}$]
- **Three-phase capacitance per phase:** $C_\Delta = \dfrac{Q_c}{3\omega V_L^2}$, $\quad C_Y = \dfrac{Q_c}{\omega V_L^2} = 3\,C_\Delta$ [$\text{F}$]
- **Feeder $I^2R$ loss reduction:** $\dfrac{\Delta P_{\text{loss}}}{P_{\text{loss},1}} = 1 - \left(\dfrac{\text{PF}_1}{\text{PF}_2}\right)^2$ [dimensionless]
- **Most economical target PF:** $\sin\phi_{2,\text{opt}} = \dfrac{C}{A}$, $\quad \cos\phi_{2,\text{opt}} = \sqrt{1 - \left(\dfrac{C}{A}\right)^2}$
- **Parallel harmonic resonance order:** $h_r = \sqrt{\dfrac{S_{\text{sc}}}{Q_c}} = \sqrt{\dfrac{S_{\text{tx}}}{Z_{\text{pu}}\,Q_c}}$, $\quad$ **Detuning order:** $h_t = \dfrac{1}{\sqrt{p}}$

### Thermal energy accounting and baselines
- **Unit conversions:** $1\text{ kWh} = 3{,}600\text{ kJ} = 0.0036\text{ GJ}$; $\quad 1\text{ TOE} = 41.868\text{ GJ} = 11{,}630\text{ kWh}_{\text{eq}}$
- **Source (primary) energy:** $E_{\text{source}} = E_{\text{elec, site}}/\eta_{\text{grid}} + \sum E_{\text{fuel, site}}$ [$\text{GJ}$]
- **Delivered useful thermal cost:** $c_{\text{useful}} = \dfrac{c_{\text{fuel, GJ}}}{\eta_{\text{conv}}}$ (or $\dfrac{c_{\text{elec, GJ}}}{\text{COP}}$) [$\text{PHP/GJ}$]
- **OLS linear baseline:** $E_{\text{pred}} = E_0 + m\,P_{\text{prod}}$, $\quad m = \dfrac{S_{PE}}{S_{PP}}$, $\quad E_0 = \bar{E} - m\bar{P}$ [$\text{GJ/mo}$]
- **SEC hyperbola:** $\text{SEC} = \dfrac{E_0}{P_{\text{prod}}} + m$ [$\text{GJ/tonne}$]
- **Degree-days:** $\text{CDD} = \sum \max(0, T_{\text{avg},d} - T_{\text{bal}})$, $\quad \text{HDD} = \sum \max(0, T_{\text{bal}} - T_{\text{avg},d})$ [${}^\circ\text{C}\cdot\text{day}$]
- **ASHRAE 14 fit metrics:** $\text{CV(RMSE)} = \dfrac{1}{\bar{E}}\sqrt{\dfrac{\text{SSE}}{n - p}} \times 100\%$ ($\le 15\%$ monthly); $\quad \text{NMBE} = \dfrac{\sum (E_k - \hat{E}_k)}{(n - p)\bar{E}} \times 100\%$ ($\pm 5\%$ monthly)
- **CUSUM:** $\text{CUSUM}_n = \sum_{k=1}^{n} (E_{\text{actual},k} - E_{\text{pred},k})$ [$\text{GJ}$ or $\text{kWh}$]

---

## Appendix B. Board Traps

1. **Valuing kWh savings at the average bill rate:** Under demand + energy or TOU tariffs, multiplying saved $\text{kWh}$ by $\text{Total Bill}/\text{kWh}$ double-counts fixed demand charges and overstates savings. Always use the marginal energy rate for the specific time window.
2. **Ignoring a binding demand ratchet:** Peak-shaving savings disappear during low-season months if an earlier annual peak locked in a higher ratchet floor; you must shave the *annual* peak to lower the ratchet.
3. **Mixing kW demand billing with kVA demand billing:** Under $\text{kVA}$ billing, improving PF directly cuts demand charges even above $0.85$. Under $\text{kW}$ billing with a $0.85$ penalty floor, raising PF from $0.90$ to $0.98$ earns zero demand-charge reduction unless the tariff includes a PF bonus clause.
4. **Forgetting the squared voltage derating on capacitors:** Installing $480\text{ V}$ cans on a $440\text{ V}$ bus delivers $(440/480)^2 = 84.0\%$ of nameplate $\text{kVAR}$, not $440/480 = 91.7\%$.
5. **Confusing Delta and Wye capacitance formulas:** $C_Y = 3\,C_\Delta$, not $C_\Delta / 3$. Delta puts full $V_L$ across each leg and therefore needs one-third the capacitance.
6. **Over-correcting a motor past its no-load magnetizing kVAR:** Switching a fixed capacitor larger than $90\%$ of an induction motor's no-load $\text{kVAR}$ directly at the motor terminals causes **self-excitation** and destructive overvoltage when the breaker opens while the rotor coasts down.
7. **Assuming capacitors fix True Power Factor on VFD buses:** Capacitors reduce $Q$ (displacement angle) only; high $\text{THD}_I$ caps True Power Factor at $1/\sqrt{1 + \text{THD}_I^2}$.
8. **Mixing monthly and annual units in $\sin\phi_{2,\text{opt}} = C/A$:** Both $C$ ($\text{PHP/kVAR-yr}$) and $A$ ($\text{PHP/kVA-yr}$) must be annualized on the same time basis.
9. **Adding synchronous motor shaft power directly to plant electrical kW:** Always divide shaft output by motor efficiency ($P_{m,\text{in}} = P_{\text{shaft}}/\eta_m$) before summing active powers.
10. **Comparing HHV and LHV boiler efficiencies directly:** LHV efficiency is $6\%$ to $11\%$ higher than HHV efficiency for the exact same boiler performance. Convert both bids to HHV (ASME / Philippine standard) before comparing.
11. **Forgetting fuel density when fuel is billed in liters:** Heating values are quoted per kilogram ($\text{kJ/kg}$), whereas Bunker C and diesel are billed per liter; multiply volume by $\rho$ ($\text{kg/L}$) before multiplying by $\text{HHV}$.
12. **Claiming efficiency gains from lower raw SEC during high-output months:** Because $\text{SEC} = E_0/P_{\text{prod}} + m$, higher production dilutes fixed baseload $E_0$ automatically. Always verify savings against a normalized regression baseline and CUSUM chart.

---

## Appendix C. Source Index

### Source Index

| Source | Chapters / Sections Used | Mapped Reading Pack Sections |
|---|---|---|
| Capehart, Turner & Kennedy, *Guide to Energy Management* (8th ed.) | Ch. 2 (Utility Rates & Energy Units), Ch. 4 (Economic Analysis & M&V), Ch. 6 (Electrical Systems & PF) | Sections 1, 2, 3, 4, 5 |
| Turner & Doty, *Energy Management Handbook* (8th ed.) | Ch. 3 (Boilers & Thermal Systems), Ch. 5 (Electrical Energy Management), Ch. 18 (M&V / Baselines) | Sections 1, 2, 3, 4, 5 |
| Theraja & Theraja, *A Textbook of Electrical Technology*, Vol. III (23rd ed.) | Ch. 50 (Economics of Power Generation & PF Improvement, pp. 1998-2008) | Sections 2, 3 (bridge from [[Power transmission & distribution]]) |
| ASHRAE Guideline 14-2014 | Sec. 5 (Whole-Building Regression, Degree-Days, CV(RMSE) & NMBE) | Section 5 |
| ISO 50001:2018 & ISO 50006:2014 | Clauses on Energy Baselines (EnB), EnPIs, and CUSUM M&T | Section 5 |
| Republic Act No. 11285 & DOE DC2023-12-0037 | Designated Establishment (DE) Site $\text{kWh}_{\text{eq}}$ Thresholds | Section 4 |
| Cengel & Boles, *Thermodynamics* (8e SI) | Tables A-4 & A-5 (Saturated Water and Steam Properties) | Section 4 (Worked Example 5) |
| Blank & Tarquin, *Engineering Economy*; Capote & Mandawe, Ch. 12 | Payback, Discounted Payback, NPV, and EUAC $(A/P, i, n)$ | Sections 1, 3 (bridge from [[Evaluating Engineering Alternatives]]) |

### Figure Specifications (`Images/`)

| Figure | File (`Images/`) | Section | Description & Data Basis |
|---|---|---|---|
| Figure 1 | `fub-01-utility-bill-demand-profile.webp` | Section 1 | Two-panel plot: 24-h industrial 15-min load profile with TOU window and peak-shaving cap; 12-month measured vs. 80% ratcheted billing demand (Worked Example 1). |
| Figure 2 | `fub-02-pf-phasor-and-harmonics.webp` | Section 2 | Two-panel diagram: Power triangle before/after 378.1 kVAR compensation with true PF harmonic distortion callout; 3-phase Delta vs. Wye capacitor wiring and 3x capacitance scaling (Worked Example 2). |
| Figure 3 | `fub-03-economical-pf-and-resonance.webp` | Section 3 | Two-panel plot: Economical PF optimization curve peaking at $\cos\phi_{2,\text{opt}} = 0.963$; bus parallel harmonic impedance showing undetuned $h_r = 7.78$ peak vs. 7% detuned $h_t = 3.78$ curve (Worked Example 4). |
| Figure 4 | `fub-04-thermal-sankey-and-cost.webp` | Section 4 | Two-panel chart: Facility thermal energy balance from 100% Bunker C HHV input to 69.5% useful process heat and component losses; delivered useful heat cost ($\text{PHP/GJ}$) across four technologies (Worked Example 5). |
| Figure 5 | `fub-05-baseline-regression-sec-cusum.webp` | Section 5 | Three-panel diagnostic dashboard: 12-month OLS baseline regression ($E = 594.2 + 2.192\,P$); hyperbolic SEC utilization fallacy curve; 6-month post-retrofit CUSUM chart showing economizer savings and Month-4 drift (Worked Example 6). |
