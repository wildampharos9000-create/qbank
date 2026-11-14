# Basic Electrical Engineering

Electricity is charge in motion, and circuits are the plumbing network that directs it. The course builds the mechanical engineer's electrical literacy: charge, current, voltage, and resistance under Ohm's law; series and parallel networks with Kirchhoff's laws refereeing; electrical power and energy with their tariffs; and the capacitance, inductance, and alternating-current basics that make motors, transformers, and power factor intelligible.

The vocabulary is a roll call of its founders: Volta's pile (1800) gave the first steady current, Ohm published his law in 1827 to initial ridicule from his contemporaries, Kirchhoff generalized it to networks in 1845, and Joule tied the heat to the square of the current. For the plant engineer the subject is defensive as well as literate — reading a nameplate, sizing a feeder, interpreting a tripped breaker, and estimating an energy bill are all this course's arithmetic in work clothes, and every one of them has hurt someone who skipped it.

Board items are formula-direct and mercifully stable: Ohm's law in its dozen costumes, equivalent resistance, the power triangle of $P = VI = I^2R = V^2/R$, energy at peso-per-kilowatt-hour, resistivity and temperature effects, and the RMS-impedance-power-factor basics of AC.

## Electrical fundamentals and circuits

> [!summary]
> Voltage pushes, current flows, resistance resists — Ohm's law relates the three, Kirchhoff's laws extend them to any network, and power is their product. AC adds phase, and with it the reactance and power-factor story.

### Ohm's law and resistance

Current is charge flow, $I = \dfrac{Q}{t}$ (one ampere = one coulomb per second); voltage is energy per charge (one volt = one joule per coulomb). **Ohm's law** joins them through resistance:

$$V = IR$$

Resistance itself is geometry times material:

$$R = \rho\,\frac{L}{A}$$

— doubling length doubles it, doubling area halves it, with **resistivity** $\rho$ the material's contribution (copper $1.72 \times 10^{-8}$ Ω·m; aluminum ~1.6 times higher, the transmission-line compromise for its lightness). Temperature raises metal resistance nearly linearly, $R_2 = R_1[1 + \alpha(T_2 - T_1)]$ with $\alpha \approx 0.004/°C$ for copper — the effect that lets a motor winding's resistance rise report its own temperature, and a standard exam computation in both directions — resistance from temperature, or temperature from resistance.

> [!example] Resistance of a copper run
> A 100 m copper conductor of 2.5 mm² cross-section:
> $$R = \rho\frac{L}{A} = 1.72 \times 10^{-8} \times \frac{100}{2.5 \times 10^{-6}} = 0.69\ \Omega$$
> At 20 A the round-trip drop in a single-phase circuit is $2 \times 20 \times 0.69 = 27.5$ V — an eighth of a 230 V supply lost in the wire, which is why feeder sizing is a voltage-drop computation before it is a heating one.

### Circuits and network laws

**Series** elements share current and add resistance: $R_T = R_1 + R_2 + \cdots$; the voltage divides in proportion. **Parallel** elements share voltage and add conductance:

$$\frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots \qquad \text{two branches: } R_T = \frac{R_1R_2}{R_1 + R_2}$$

— always less than the smallest branch, the sanity check that catches inverted arithmetic. **Kirchhoff's current law**: currents into a node sum to zero (charge conservation); **voltage law**: voltages around any loop sum to zero (energy conservation) — together they solve what series-parallel reduction cannot, including the bridge and multi-source networks. Sources have internal resistance, so terminal voltage sags under load, $V_t = E - Ir$ — the battery's honesty clause — and cells stack in series for voltage, in parallel for capacity, exactly as their ampere-hour ratings suggest.

> [!example] Series-parallel reduction
> A 6 Ω resistor in series with the parallel pair 12 Ω and 4 Ω, across 24 V:
> $$R_{par} = \frac{12 \times 4}{12 + 4} = 3\ \Omega \qquad R_T = 6 + 3 = 9\ \Omega \qquad I = \frac{24}{9} = 2.67\ \text{A}$$
> The parallel pair drops $2.67 \times 3 = 8$ V, splitting as 0.67 A through the 12 Ω and 2 A through the 4 Ω — currents inverse to resistance, and KCL checks the sum.

### Electrical power and energy

The power family, interchangeable through Ohm's law:

$$P = VI = I^2R = \frac{V^2}{R}$$

The $I^2R$ form is **Joule heating** — the loss in every conductor, the principle of every electric heater, and the reason transmission current is kept low. **Energy** is power through time, billed in kilowatt-hours ($1\ \text{kWh} = 3.6\ \text{MJ}$):

$$\text{cost} = P\,[\text{kW}] \times t\,[\text{h}] \times \text{rate}\,[\text{\text{PHP}/kWh}]$$

— the appliance-bill computation the exam personalizes with aircon units, water heaters, and flat-irons. Efficiency chains multiply as always, and the heating cross-over to thermodynamics ($mc\,\Delta T$ from $I^2Rt$) supplies the electric-kettle problem family: energy in joules, water warmed by its specific heat, losses as the plot twist.

### Capacitance, inductance and AC basics

Two more passive elements complete the kit. The **capacitor** stores charge in a field, $Q = CV$, energy $\tfrac{1}{2}CV^2$; capacitors add directly in parallel and reciprocally in series — the mirror image of resistors. The **inductor** stores energy in its magnetic field, $\tfrac{1}{2}LI^2$, and opposes current *change*. Under alternating current both become frequency-dependent **reactances**:

$$X_L = 2\pi f L \qquad X_C = \frac{1}{2\pi f C} \qquad Z = \sqrt{R^2 + (X_L - X_C)^2}$$

with **impedance** $Z$ playing resistance in the AC Ohm's law $V = IZ$. AC quantities are quoted **RMS** — the effective value that heats like an equal DC, $V_{rms} = \dfrac{V_{peak}}{\sqrt{2}}$, so the 230 V wall supply actually peaks at 325 V. Current lags voltage in inductive circuits and leads in capacitive ones (ELI the ICE man carries the mnemonic), and the phase angle prices the **power triangle**: real power $P = VI\cos\theta$ (watts), reactive $Q = VI\sin\theta$ (VAR), apparent $S = VI$ (VA) — the power-factor accounting that the machinery course spends on motors and capacitor banks. At $X_L = X_C$ the circuit **resonates**, impedance collapsing to $R$ at $f = \dfrac{1}{2\pi\sqrt{LC}}$ — the tuning principle, met here as a definition item and met again wherever filters and surge phenomena surface. Magnetism supplies the remaining definitions — flux in webers, flux density in teslas, magnetomotive force and reluctance as the magnetic circuit's voltage and resistance — the vocabulary the machinery course immediately spends on motor fields and transformer cores.

> [!warning] RMS unless stated otherwise
> Every AC voltage and current on a nameplate, a meter, or an exam stem is RMS unless "peak" or "maximum" is said aloud. Mixing the two costs a factor of $\sqrt{2}$ — and the answer choices are built to receive exactly that error, in both directions.

> [!tip] The electrician's triangle, generalized
> Cover the wanted quantity in $V = IR$ (or $P = VI$) and the layout of the other two gives the formula — the schoolroom trick scales honestly to the twelve-formula wheel connecting $P, V, I, R$, and committing four of them to memory regenerates the rest faster than the wheel can be drawn.

### Wiring, protection and measurement

The practical residue the exam samples: conductors sized by ampacity tables and voltage drop (the 2-3% feeder allowance); **fuses** melting and **circuit breakers** tripping on overcurrent, each rated in amperes and interrupting capacity; **grounding** giving fault current a safe return so enclosures never wait at line potential; **RCDs/GFCIs** tripping on milliampere leakage — the shock protection, since 30 mA across the chest is already dangerous while the branch breaker dozes at 20 A. Instruments follow the connection rule: **ammeters in series** (low resistance, or they rob the circuit), **voltmeters in parallel** (high resistance, or they load it), wattmeters marrying both, and the **kilowatt-hour meter** on the service entrance doing the utility's bookkeeping. The multimeter's continuity beep is the technician's first diagnostic; the clamp ammeter's induction pickup is the second — and both appear as identification items.

> [!example] The energy bill
> A 1.5 hp aircon runs 8 hours nightly for a 30-day month at ₱12 per kWh, drawing its rated output at 80% overall efficiency:
> $$P_{in} = \frac{1.5 \times 0.746}{0.80} = 1.40\ \text{kW} \qquad E = 1.40 \times 8 \times 30 = 336\ \text{kWh} \qquad \text{cost} = 336 \times 12 = \text{PHP }4{,}032$$
> Horsepower to kilowatts, efficiency to input, hours to energy, rate to pesos — four conversions, one bill, and the most life-adjacent computation on the exam.

## Further study

Books, in the order a reviewer would reach for them:

- **Gussow, *Schaum's Basic Electricity*** — solved problems spanning exactly this syllabus.
- **Wildi, *Electrical Machines, Drives and Power Systems*** — the opening chapters ground the fundamentals in plant hardware.
- **Grob, *Basic Electronics*** — the classic fundamentals text, circuits half.
- **Rojas electrical reviewers** — board phrasing for the ME's electrical items.

Video, for topics that resist reading:

- **The Engineering Mindset** — current, circuits, and AC basics animated for practical people.
- **ElectroBOOM** — Ohm's law, RMS, and power factor made unforgettable.
- **Michel van Biezen** — circuit-solving playlists at exam pace.
- **Khan Academy electrical engineering** — patient fundamentals when starting cold.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
