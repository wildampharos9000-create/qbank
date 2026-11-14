# DC and AC Machinery

Electric machines are energy converters built on one physical fact: a conductor moving through a magnetic field generates voltage, and a current-carrying conductor in a field feels force. Run the exchange one way and the machine is a **generator**; run it the other and it is a **motor** — most machines will do either, and the same equations describe both directions. The course covers DC machines and their connections, AC machines with the induction motor at the center, motor application and control, and the transformers and three-phase systems that move power from plant to load.

The hardware is Faraday's 1831 induction discovery industrialized: Edison's DC systems lit the first districts, but Tesla's induction motor and the transformer won the celebrated "war of the currents" in the 1890s because alternating current changes voltage cheaply — transmit high, use low — and the induction motor runs with no brushes to wear. The mechanical engineer meets these machines as the muscles of the plant: nearly every pump, fan, compressor, and conveyor in industry hangs on an induction motor, and sizing, starting, and protecting them is routine, examinable ME work.

Board items are formula-direct: synchronous speed and slip, the DC voltage-current relations, motor power and efficiency ladders, transformer turns ratios, and three-phase power — plus recognition of machine types and their applications.

## DC and AC machines

> [!summary]
> DC machines trade through commutators and excel at speed control; induction machines run the industrial world on slip; synchronous machines hold exact speed and fix power factor. Each type is a short formula set plus a personality.

### DC machines

The DC machine's parts: field (stationary magnets or windings), **armature** (rotating conductors), and the **commutator** — the mechanical rectifier that keeps torque one-way. Generated EMF and torque both follow flux and speed:

$$E = \frac{PZ\phi N}{60a} \propto \phi N \qquad T \propto \phi I_a$$

Connections set behavior: **shunt** (field parallel — nearly constant speed, the machine-tool motor), **series** (field carries armature current — enormous starting torque, runs away unloaded; the traction and starter motor, never belt-driven for that reason), **compound** (both, blending the traits). The working circuit relations:

$$\text{generator: } E = V + I_aR_a \qquad \text{motor: } E_b = V - I_aR_a$$

with the **back EMF** $E_b$ the motor's self-throttle: speed settles where back EMF balances the line. Speed control follows the EMF equation — armature voltage for below-base speed, field *weakening* for above (less flux, more speed, less torque), the trade every DC drive works.

> [!example] Back EMF and armature current
> A 230 V shunt motor has armature resistance 0.5 Ω and draws 40 A at load.
> $$E_b = 230 - 40(0.5) = 210\ \text{V}$$
> At the instant of starting, $E_b = 0$ and the armature would draw $230/0.5 = 460$ A — eleven times rated — which is why DC motors start through resistance and why the back EMF is called the motor's protection as much as its physics.

### AC machines

The **induction (asynchronous) motor** is industry's default: a stator's rotating field drags a squirrel-cage rotor that must slip behind to induce its own current. The two formulas that anchor every problem:

$$N_s = \frac{120f}{P} \qquad s = \frac{N_s - N}{N_s}$$

— synchronous speed from frequency and poles (60 Hz: 3600, 1800, 1200, 900 rpm for 2, 4, 6, 8 poles), slip typically 2-5% at full load. Rotor frequency is $sf$; torque peaks at the breakdown slip; starting torque and current are the squirrel cage's compromise (NEMA design letters grade it). Wound-rotor variants add external resistance for soft starting and speed adjustment. The **synchronous motor** locks to the field exactly — zero slip, constant speed — needs DC excitation and a starting method, and earns its keep by **power-factor correction**: overexcited, it draws leading current and cancels the plant's lagging induction load. Single-phase motors (split-phase, **capacitor-start**, shaded-pole, universal) power the fractional-horsepower world, each named by how it fakes the rotating field that one phase cannot make alone.

> [!example] Slip and rotor speed
> A 4-pole, 60 Hz induction motor runs at 1,740 rpm.
> $$N_s = \frac{120 \times 60}{4} = 1800\ \text{rpm} \qquad s = \frac{1800 - 1740}{1800} = 3.3\%$$
> Nameplate speeds just under a synchronous speed identify pole count on sight — 1,740 says four poles as surely as a label.

### Motor application and performance

The power ladder runs electrical to mechanical: input $P = VI\cos\theta$ (single-phase) or $\sqrt{3}\,V_LI_L\cos\theta$ (three-phase); output at the shaft $P = \dfrac{2\pi TN}{60}$; efficiency the quotient, 85-95% for integral machines. **Power factor** $\cos\theta$ — real power over apparent — is the utility's grievance with induction motors: low PF draws amperes without watts, and capacitor banks or synchronous condensers restore it. Application matching: torque-speed curves against load curves (fans and pumps need torque as speed squared, conveyors need it constant), duty cycles, service factors, insulation classes (A through H by temperature), and enclosures (ODP, TEFC) — the selection vocabulary of every motor schedule.

### Motor operation and control

Starting first: **direct-on-line** for small machines; reduced-voltage starts — wye-delta (each winding sees $1/\sqrt{3}$ voltage, a third the torque, the classic compressor start), autotransformer, soft-starter electronics — for large ones, because inrush runs 5-7 times rated current. Speed control belongs increasingly to the **variable-frequency drive**, which rewrites $N_s = 120f/P$ at will while holding volts-per-hertz for constant flux — and collects the fan-law cube savings that made VFDs the standard efficiency retrofit. Protection stack: overloads (thermal), short-circuit devices, undervoltage release; reversing a three-phase machine is two swapped leads, a DC machine one reversed winding.

> [!warning] The nameplate reads input, the shaft delivers output
> A "37 kW motor" is rated by *shaft output*; its electrical input is larger by the efficiency, and its apparent-power draw larger again by the power factor. Cable, breaker, and generator sizing all ride on the apparent kVA, not the mechanical kW — mixing the three ratings is the motor question's built-in ambush, and the ladder input → shaft → kVA must be walked in order every time.

> [!tip] Reading speed like a pole counter
> Synchronous speeds at 60 Hz form a short ladder — 3600, 1800, 1200, 900, 720 — and every induction nameplate sits a few percent under one rung. 3,450 rpm is a 2-pole machine; 1,150 rpm is 6 poles; 860 is 8. The habit converts half the machine-identification questions into instant reads.

## Power transmission and distribution

> [!summary]
> Transformers change voltage almost for free, which is the whole architecture of the grid: generate in kilovolts, transmit in hundreds of kilovolts, distribute down through substations to the 230/400 V the plant floor uses.

The **transformer** — two windings on a shared core, no moving parts — follows its turns ratio:

$$\frac{V_1}{V_2} = \frac{N_1}{N_2} = \frac{I_2}{I_1}$$

stepping voltage up exactly as it steps current down, at 95-99% efficiency (iron losses constant, copper losses with load²; kVA ratings because heating ignores power factor). Transmission at high voltage exists because line loss $I^2R$ falls with the square of the current saved: ten times the voltage, one hundredth the loss for the same power. **Three-phase** circuits carry it all — three sinusoids 120° apart delivering constant total power — with the two connections' bookkeeping:

$$\text{wye: } V_L = \sqrt{3}\,V_{ph},\ I_L = I_{ph} \qquad \text{delta: } V_L = V_{ph},\ I_L = \sqrt{3}\,I_{ph} \qquad P = \sqrt{3}\,V_LI_L\cos\theta$$

The Philippine chain in one line: generation ~13.8 kV, transmission 69-500 kV, distribution 13.2/23 kV, utilization 230/400 V at 60 Hz — the numbers behind every plant one-line diagram, with substations and their transformers, breakers, and buses as the punctuation. Distribution losses, voltage drop along feeders ($IR$ per conductor, doubled for the round trip in single-phase), and the copper-versus-aluminum conductor trade close the practical file — along with the grounding and protection coordination that the safety course picks up from the other side.

> [!example] Three-phase motor current
> A 37 kW motor runs at 400 V, 0.85 power factor, 90% efficiency. Line current:
> $$I_L = \frac{P_{in}}{\sqrt{3}\,V_L\cos\theta} = \frac{37{,}000/0.90}{\sqrt{3} \times 400 \times 0.85} = \frac{41{,}111}{588.9} = 69.8\ \text{A}$$
> Input power first (efficiency), then the three-phase denominator — cable and breaker sizing in two lines, and the $\sqrt{3}$ is the term the wrong answers omit.

## Further study

Books, in the order a reviewer would reach for them:

- **Fitzgerald, Kingsley and Umans, *Electric Machinery*** — the standard machines text.
- **Wildi, *Electrical Machines, Drives and Power Systems*** — the practical treatment closest to plant reality.
- **Rojas / Valenzona electrical reviewers** — the machinery items in board phrasing.
- **Siskind, *Electrical Machines*** — the older classic behind recycled questions.

Video, for topics that resist reading:

- **The Engineering Mindset** — motors, transformers, and three-phase power animated for technicians.
- **Lesics** — induction and synchronous machine internals visualized.
- **ElectroBOOM** — power factor and AC concepts made memorable the hard way.
- **Michel van Biezen** — worked machine-formula playlists.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
