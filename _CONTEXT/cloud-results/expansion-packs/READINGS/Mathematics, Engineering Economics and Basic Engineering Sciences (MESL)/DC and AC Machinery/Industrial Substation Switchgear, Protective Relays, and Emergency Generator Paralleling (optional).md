---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "Industrial Substation Switchgear, Protective Relays, and Emergency Generator Paralleling (optional)"
subtopic:
  - "Industrial substation switchgear and circuit breakers"
  - "Instrument transformers and protective relaying"
  - "Emergency generator paralleling and load sharing"
concepts:
  - secondary-selective main-tie-main substation busbar architecture and interlocking
  - metal-clad (IEEE C37.20.2) vs. metal-enclosed (IEEE C37.20.3) switchgear construction
  - arc extinction physics in vacuum, SF6, and air circuit breakers vs. no-load disconnect switches
  - per-unit short-circuit fault analysis, symmetrical breaking capacity, and peak making current
  - current transformer (CT) open-circuit hazard, burden loop impedance, C-class saturation limits, and tap derating
  - protective relay loop architecture, dedicated DC trip battery, ANSI/IEEE C37.2 device numbers, and protection zones
  - IEEE C37.112 and IEC 60255-151 inverse-time overcurrent (51) curves and radial coordination time intervals (CTI)
  - percentage differential protection (87T) dual-slope restraint, delta-wye phase compensation, and second-harmonic inrush blocking
  - directional overcurrent (67) and reverse-power anti-motoring (32) protection
  - NFPA 110 emergency standby power systems, open/delayed/closed-transition ATS, and four-condition generator synchronization
  - ANSI 25 synchronism-check tolerances, breaker closing lead angle, and out-of-phase transient surge currents
  - parallel generator governor speed droop, house-diagram active power sharing, and AVR reactive power droop
sources:
  - "J. L. Blackburn & T. J. Domin, Protective Relaying: Principles and Applications, 4th ed. (CRC Press, 2014), Ch. 1, 5, 8, 9, 10"
  - "J. D. Glover, T. J. Overbye & M. S. Sarma, Power System Analysis and Design, 6th ed. (Cengage, 2017), Ch. 7, 10, 12"
  - "B. L. Theraja & A. K. Theraja, A Textbook of Electrical Technology, Vol. III (S. Chand, 23rd ed.), Ch. 44-49"
  - "IEEE Std C37.2 (Device Numbers), IEEE Std C37.112 (Overcurrent Curves), IEC 60255-151, IEEE Std 242 (Buff Book)"
  - "IEEE Std C37.20.2 & C37.20.3 (Medium-Voltage Switchgear), IEEE Std C57.13 (Instrument Transformers)"
  - "IEEE Std C37.102, IEEE Std C50.13, IEEE Std 1547, NFPA 110 (Emergency Power Supply Systems), Philippine Electrical Code (PEC)"
status: unread
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - substation-switchgear
  - protective-relays
  - generator-paralleling
  - optional
  - reading-pack
semester: 3rd Year - 1st Semester
needs:
  - "[[Power transmission & distribution]]"
---

# Industrial Substation Switchgear, Protective Relays, and Emergency Generator Paralleling (optional)

> [!abstract] Overview
> - **Section 1** maps the physical layout of an industrial receiving substation, contrasts metal-clad (`IEEE C37.20.2`) and metal-enclosed (`IEEE C37.20.3`) switchgear, explains arc extinction in vacuum, $\text{SF}_6$, and air breakers, and derives per-unit short-circuit breaking and making currents (Worked Example 1).
> - **Section 2** covers current and voltage instrument transformers (CTs and VTs), explains the physical danger of an open-circuited CT secondary, and verifies `IEEE C57.13` C-class burden saturation and multi-ratio tap derating (Worked Example 2).
> - **Section 3** builds the protective relaying loop from CT secondary to dedicated DC trip battery, tabulates standard `ANSI/IEEE C37.2` device numbers, and coordinates radial `51` inverse-time overcurrent relays using `IEEE C37.112` and `IEC 60255-151` curves (Worked Example 3).
> - **Section 4** develops unit protection via percentage differential relaying (`87T`), covering $\Delta$-$Y$ phase compensation, dual-slope restraint against external through-faults, second-harmonic inrush blocking, directional overcurrent (`67`), and generator reverse-power (`32`) protection (Worked Example 4).
> - **Section 5** examines `NFPA 110` emergency standby systems, open-, delayed-, and closed-transition automatic transfer switches (ATS), the four mandatory conditions for synchronizing a generator to a live bus, `ANSI 25` tolerances, breaker closing lead angle, and out-of-phase surge currents (Worked Example 5).
> - **Section 6** derives active power sharing via governor speed droop using the house diagram, explains why isochronous units fight without a load-sharing link, and separates prime-mover active power control from AVR reactive power control (Worked Example 6).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** J. L. Blackburn & T. J. Domin, *Protective Relaying: Principles and Applications* (4th ed., CRC Press), cited as *(Blackburn & Domin, Ch. n)*; J. D. Glover, T. J. Overbye & M. S. Sarma, *Power System Analysis and Design* (6th ed., Cengage), cited as *(Glover et al., Ch. n)*; B. L. Theraja & A. K. Theraja, *A Textbook of Electrical Technology, Vol. III* (23rd ed., S. Chand), cited as *(Theraja Ch. n)*; IEEE Standards C37.2, C37.112, C37.20.2, C37.20.3, C57.13, C50.13, C37.102, and Std 242 (*Buff Book*); IEC 60255-151; NFPA 110; and Philippine Electrical Code (PEC) practice.

**How to read this pack.** Sections 1 and 2 establish the heavy hardware inside a plant substation (switchgear cabinets, circuit breakers, and instrument transformers). Sections 3 and 4 build the protection logic that senses faults and trips only the affected breaker. Sections 5 and 6 shift to the standby powerhouse, covering how emergency diesel generators start, synchronize cleanly to a live bus, and share plant kW and kVAR loads without tripping. Work through the six examples in order because per-unit impedance, secondary loop voltage, and droop slope calculations recur across industrial plant design and maintenance.

**Assumed background.** Philippine grid voltage tiers ($138\text{ kV}$, $69\text{ kV}$, $34.5\text{ kV}$, $13.8\text{ kV}$, and $400/230\text{ V}$ or $480\text{ V}$), feeders vs. distributors, and three-phase line-to-phase conversions from [[Power transmission & distribution]]; synchronous alternator operation, excitation, and transformer turns ratios from [[DC & AC machinery]]; three-phase phasors and complex power from [[Electrical fundamentals & circuits]].

## 1. Industrial substation layout and medium-voltage switchgear

### 1.1 Physical anatomy of an industrial receiving substation

Where a utility $34.5\text{ kV}$ or $13.8\text{ kV}$ primary feeder arrives at a factory, hospital, or commercial campus, the conductors terminate on porcelain or polymer bushings inside a fenced outdoor yard or a dedicated concrete electrical room. The incoming power passes first through surge arresters (which shunt lightning and switching overvoltages to the buried copper ground grid) and a visible-blade disconnect switch, then enters a lineup of steel medium-voltage switchgear cubicles housing drawout vacuum circuit breakers. From the switchgear, armored medium-voltage cables feed one or more oil-filled or cast-resin dry-type step-down transformers that drop the voltage to $480\text{ V}$ or $400/230\text{ V}$ for the plant's low-voltage main switchboard *(Glover et al., Ch. 10; PEC)*.

Without this substation interface, a single short circuit on a plant chiller motor could propagate backward onto the utility feeder. That fault could weld switchgear contacts and trip neighboring utility customers offline. Conversely, a utility feeder outage would halt the entire plant if the substation busbar lacked a secondary path or an emergency standby tie.

![[iss-01-substation-single-line.webp|480]]
*Single-line diagram of a secondary-selective (Main-Tie-Main) industrial substation stepping 13.8 kV down to 480 V, showing surge arresters (SA), isolators (89), vacuum circuit breakers (52), overcurrent (50/51) and differential (87T) protection zones, and an interlocked tie breaker (52T). Adapted from IEEE Std 242 and PEC industrial practice.*

Industrial plants choose their busbar arrangement by balancing capital cost against the cost of unplanned downtime:

| Busbar configuration | Hardware layout | Fault / maintenance resilience | Typical industrial use |
|---|---|---|---|
| **Single bus (radial)** | One incoming transformer feeds one busbar | Lowest cost; any transformer or bus fault shuts down the whole plant | Small workshops, non-critical warehouses |
| **Secondary-selective (Main-Tie-Main)** | Two transformers feed Bus A and Bus B separated by a normally open (NO) tie breaker `52T` | Loss of one utility line or transformer leaves both buses powered once `52T` closes; interlocked so only 2 of 3 breakers close simultaneously | Manufacturing plants, hospitals, commercial high-rises |
| **Ring bus** | Breakers connected in a closed loop with one feeder between each pair | Any single breaker can be maintained without dropping any feeder | Utility switching stations ($69\text{ kV}$ to $230\text{ kV}$) |
| **Breaker-and-a-half** | Two main buses linked by rungs of three breakers serving two circuits | Highest reliability; survives a bus fault plus a stuck breaker | Bulk transmission substations ($230\text{ kV}$ to $500\text{ kV}$) |

> [!tip] Quick fact
> In a **Main-Tie-Main** substation, the two main breakers (`52-1`, `52-2`) and the tie breaker (`52T`) carry a mechanical or electrical **2-of-3 interlock** (often using trapped Kirk keys). Preventing all three breakers from closing at once keeps the two transformers from paralleling and doubling the available short-circuit current on the $480\text{ V}$ busbar.

### 1.2 Metal-clad vs. metal-enclosed switchgear

Medium-voltage indoor cabinets ($2.4\text{ kV}$ to $38\text{ kV}$) are frequently confused in specifications, even though IEEE standards draw a strict safety line between them *(IEEE Std C37.20.2; IEEE Std C37.20.3)*:

> [!info] Metal-clad switchgear (IEEE C37.20.2)
> **Metal-clad switchgear** is a medium-voltage assembly in which every major primary section (circuit breaker, main busbar, cable terminations, and control instruments) is segregated by **grounded metal barriers**, the main switching device is a **drawout circuit breaker** with Connected, Test, and Disconnected positions, automatic grounded shutters cover the live bus stabs when the breaker is racked out, and all primary busbars are fully insulated.
>
> *(IEEE Std C37.20.2)*

By contrast, **metal-enclosed interrupter switchgear** (`IEEE C37.20.3`) houses fixed load-interrupter switches and power fuses inside an outer grounded steel shell without full grounded metal barriers between every internal compartment. Metal-enclosed gear costs less and fits tighter electrical rooms for moderate switching duty, whereas metal-clad gear is specified wherever technicians must rack out and service individual feeders safely while the main bus stays energized *(IEEE Std C37.20.2; C37.20.3)*.

### 1.3 Arc extinction and switching devices

Opening a live AC circuit carrying thousands of amperes does not stop current instantaneously. As metallic contacts part, the local current density spikes. The resulting heat vaporizes contact metal into a conductive ionized plasma arc. An AC circuit breaker exploits the **natural current zero** occurring twice every cycle ($120\text{ times/s}$ at $60\text{ Hz}$). During the brief microsecond window at current zero, the interrupting chamber cools, stretches, or de-ionizes the plasma faster than the system **transient recovery voltage (TRV)** builds across the open gap. If the dielectric strength of the gap beats the rising TRV, the arc stays extinguished; if not, the arc restrikes for another half-cycle *(Theraja Ch. 46; Glover et al., Ch. 10)*.

Different voltage classes rely on different interrupting media:

| Breaker type | Typical voltage class | Arc-quenching medium and mechanism | Primary industrial / utility role |
|---|---|---|---|
| **Molded-Case / Air Circuit Breaker (MCCB / ACB)** | $\le 600\text{ V}$ (LV) | Atmospheric air; magnetic blowout drives arc into steel splitter plates (arc chutes) to cool and divide the voltage | Low-voltage plant switchboards ($480\text{ V}$, $400\text{ V}$, $230\text{ V}$) |
| **Vacuum Circuit Breaker (VCB)** | $4.16\text{ kV}$ to $38\text{ kV}$ (MV) | Contacts sealed inside a ceramic bottle at $10^{-6}\text{ torr}$; metal vapor condenses on an internal vapor shield within microseconds of current zero | Dominant standard for modern industrial $13.8\text{ kV}$ and $34.5\text{ kV}$ substations; minimal maintenance, long contact life |
| **$\text{SF}_6$ (Sulfur Hexafluoride) Breaker** | $69\text{ kV}$ to $500\text{ kV}$ (HV) | Pressurized electronegative $\text{SF}_6$ gas blasted through a nozzle traps free electrons to form heavy, slow negative ions | High-voltage utility transmission and subtransmission yards |
| **Oil Circuit Breaker (OCB)** | Legacy MV / HV | Arc decomposes mineral oil into a high-pressure hydrogen bubble that cools the arc | Mostly retired in new plants due to fire hazard and oil maintenance |

A fatal switching error on plant floors is confusing a circuit breaker with a disconnect switch:

> [!info] Circuit breaker vs. disconnect switch (isolator)
> A **circuit breaker (`52`)** is engineered with an arc-extinguishing chamber and stored-energy spring mechanism capable of **making and breaking both normal load current and full short-circuit fault current**.
>
> A **disconnect switch or isolator (`89`)** has bare air-break blades with **no arc-quenching chamber**. It provides a visible physical air gap for lockout/tagout maintenance and must be operated **only under no-load (zero-current) conditions**, after the series circuit breaker has already opened.
>
> A **load-interrupter switch** sits between the two: it includes a quick-break puffer or auxiliary interrupter blade that can break normal rated load current, though it cannot interrupt short-circuit fault currents (a series current-limiting fuse clears faults instead).
>
> *(Theraja Ch. 46; IEEE Std 242)*

> [!tip] Quick fact
> Memorize the mandatory switching sequence for isolating a substation feeder: **Open the circuit breaker (`52`) first, then open the isolator (`89`).** When re-energizing, reverse the order: **Close the isolator (`89`) first, then close the circuit breaker (`52`).** Opening an isolator under load draws an uncontrolled open-air arc flash.

### 1.4 Short-circuit fault current and breaker ratings

Before specifying a circuit breaker's Ampere Interrupting Capacity (AIC), an engineer must compute the maximum **bolted three-phase symmetrical fault current** at the busbar. Because transformer impedances are printed on nameplates as percentages on their own MVA base, the cleanest method converts the utility source and transformer to a common MVA base $S_{\text{base}}$ *(Glover et al., Ch. 7; Theraja Ch. 44)*:

$$Z_{\text{grid,pu}} = \frac{S_{\text{base}}}{S_{\text{sc,grid}}}$$

$$Z_{\text{total,pu}} = Z_{\text{grid,pu}} + Z_{T,\text{pu}}$$

The base current at line-to-line voltage $V_L$ and the symmetrical three-phase RMS fault current are:

$$I_{\text{base}} = \frac{S_{\text{base}}}{\sqrt{3}\,V_L}, \qquad I_{\text{sym}} = \frac{I_{\text{base}}}{Z_{\text{total,pu}}}, \qquad S_{\text{sc}} = \frac{S_{\text{base}}}{Z_{\text{total,pu}}}$$

In the first half-cycle after a fault initiates, an inductive circuit cannot change current instantaneously, so an exponentially decaying **DC offset component** adds to the AC sine wave. The breaker must withstand the peak electromagnetic crushing forces of this asymmetrical first peak if it closes onto an existing fault. Standard IEC and textbook practice relates the **peak making current** to the symmetrical RMS breaking current by a factor of $1.8\sqrt{2} \approx 2.55$ *(Theraja Ch. 46; IEC 62271-100)*:

$$I_{\text{making,peak}} = 1.8\sqrt{2}\,I_{\text{sym}} \approx 2.55\,I_{\text{sym}}$$

> [!example] Worked Example 1. Industrial Substation Fault Current and Breaker Sizing
> A manufacturing plant receives power from a $13.8\text{ kV}$, $60\text{ Hz}$ utility feeder whose available three-phase short-circuit capacity at the plant boundary is $S_{\text{sc,grid}} = 250\text{ MVA}$. A $2.5\text{ MVA}$, $13.8\text{ kV} / 480\text{ V}$ step-down transformer with nameplate impedance $Z_T = 5.75\%$ feeds the plant's main $480\text{ V}$ switchboard. Neglecting cable resistance and motor backfeed, determine:
> (a) the bolted three-phase symmetrical RMS fault current $I_{\text{sym}}$ and short-circuit MVA at the $480\text{ V}$ main bus,
> (b) the peak making current $I_{\text{making,peak}}$ the $480\text{ V}$ main breaker must withstand,
> (c) the fault current seen on the $13.8\text{ kV}$ primary side during this $480\text{ V}$ bus fault, and
> (d) the difference if the engineer had used the infinite-bus shortcut ($Z_{\text{grid}} = 0$).
>
> **Basis.** Common base $S_{\text{base}} = 2.5\text{ MVA}$; $X/R$ is high so reactances add arithmetically; $I_{\text{making,peak}} = 2.55\,I_{\text{sym}}$.
>
> **1. Convert utility source and transformer to per-unit on $2.5\text{ MVA}$ base.**
> $$Z_{\text{grid,pu}} = \frac{S_{\text{base}}}{S_{\text{sc,grid}}} = \frac{2.5\text{ MVA}}{250\text{ MVA}} = 0.0100\text{ pu}$$
> $$Z_{\text{total,pu}} = Z_{\text{grid,pu}} + Z_{T,\text{pu}} = 0.0100 + 0.0575 = 0.0675\text{ pu}$$
>
> **2. Compute base currents on the $480\text{ V}$ and $13.8\text{ kV}$ sides.**
> $$I_{\text{base,LV}} = \frac{S_{\text{base}}}{\sqrt{3}\,V_{\text{LV}}} = \frac{2.5 \times 10^6\text{ VA}}{\sqrt{3}(480\text{ V})} = 3007.03\text{ A}$$
> $$I_{\text{base,HV}} = \frac{S_{\text{base}}}{\sqrt{3}\,V_{\text{HV}}} = \frac{2.5 \times 10^6\text{ VA}}{\sqrt{3}(13{,}800\text{ V})} = 104.59\text{ A}$$
>
> **3. Part (a): Symmetrical RMS fault current and short-circuit MVA at $480\text{ V}$.**
> $$I_{\text{sym,LV}} = \frac{I_{\text{base,LV}}}{Z_{\text{total,pu}}} = \frac{3007.03\text{ A}}{0.0675} = 44{,}548.6\text{ A} = 44.55\text{ kA}$$
> $$S_{\text{sc,LV}} = \frac{S_{\text{base}}}{Z_{\text{total,pu}}} = \frac{2.5\text{ MVA}}{0.0675} = 37.04\text{ MVA}$$
>
> **4. Part (b): Peak making current at $480\text{ V}$.**
> $$I_{\text{making,LV}} = 2.55\,I_{\text{sym,LV}} = 2.55(44.55\text{ kA}) = 113.6\text{ kA}_{\text{peak}}$$
>
> **5. Part (c): Primary ($13.8\text{ kV}$) fault current for the same $480\text{ V}$ fault.**
> $$I_{\text{sym,HV}} = \frac{I_{\text{base,HV}}}{Z_{\text{total,pu}}} = \frac{104.59\text{ A}}{0.0675} = 1549.5\text{ A} = 1.55\text{ kA}$$
>
> **6. Part (d): Infinite-bus shortcut ($Z_{\text{grid}} = 0$).**
> $$I_{\text{sym,inf}} = \frac{I_{\text{base,LV}}}{Z_{T,\text{pu}}} = \frac{3007.03\text{ A}}{0.0575} = 52{,}296\text{ A} = 52.30\text{ kA}$$
>
> > [!success] Answer
> > (a) $I_{\text{sym,LV}} = \mathbf{44.55\text{ kA}}$ ($S_{\text{sc,LV}} = \mathbf{37.04\text{ MVA}}$), requiring at least a standard $50\text{ kA}$ or $65\text{ kA}$ AIC $480\text{ V}$ main breaker;
> > (b) $I_{\text{making,LV}} = \mathbf{113.6\text{ kA}_{\text{peak}}}$;
> > (c) $I_{\text{sym,HV}} = \mathbf{1.55\text{ kA}}$ on the $13.8\text{ kV}$ side;
> > (d) Neglecting utility impedance yields a conservative upper bound of $\mathbf{52.30\text{ kA}}$ ($17.4\%$ higher than the actual $44.55\text{ kA}$).

## 2. Instrument transformers (CTs and VTs) and burden limits

### 2.1 Instrument transformer roles and the CT open-circuit hazard

Protective relays and panel meters are compact electronic or electromechanical instruments rated for $5\text{ A}$ (or $1\text{ A}$) and $120\text{ V}$ (or $115\text{ V}$). Wiring them directly to a $13.8\text{ kV}$, $1200\text{ A}$ copper busbar would destroy the electronics and bring lethal medium voltage onto the control room panel door. Substations therefore insert **instrument transformers** between the primary power circuit and the control wiring *(Blackburn & Domin, Ch. 5; Theraja Ch. 47)*:

- **Current Transformer (CT):** A doughnut-shaped (window/toroidal) laminated silicon-steel core slipped directly around the primary cable or busbar (which is a single primary turn, $N_1 = 1$), wound with many fine secondary turns ($N_2$). Standard secondary rating is $5\text{ A}$ in North American and Philippine practice ($1\text{ A}$ in long-run European/IEC substations to cut lead $I^2R$ burden).
- **Voltage Transformer (VT or PT):** A precision miniature step-down transformer connected in parallel across the line to step $13.8\text{ kV}$ down to $120\text{ V}$ (ratio $120:1$ or $115:1$). Unlike a CT, a VT operates at nearly constant flux and behaves like a tiny power transformer: its secondary must **never be short-circuited** (protected by secondary fuses).

A CT obeys the exact opposite safety rule. Its primary current $I_p$ is dictated entirely by the power system load or fault, not by the CT's secondary load. Under normal closed-loop operation, the secondary current $I_s \approx I_p / n$ creates an opposing magnetomotive force ($N_2 I_s \approx N_1 I_p$) that cancels almost all of the primary mmf. Only a tiny net magnetizing current $I_e$ remains to sustain normal core flux.

If a technician opens the CT secondary wiring while primary current is flowing ($I_s = 0$), the demagnetizing mmf disappears completely. The entire primary current $I_p$ becomes magnetizing current. This drives the iron core deep into magnetic saturation twice per cycle. The resulting steep, square-wave flux reversal ($d\Phi/dt$ spikes at every zero crossing) induces **peak voltages of several kilovolts** across the open secondary terminals, creating an immediate electrocution hazard and burning out the CT insulation *(Blackburn & Domin, Ch. 5, p. 158; IEEE Std C57.13)*.

> [!tip] Quick fact
> **Never open-circuit the secondary of an energized CT, and never short-circuit the secondary of an energized VT.** Every CT panel uses a dedicated **shorting terminal block** so technicians insert a shorting screw across the CT secondary terminals before disconnecting a relay or meter for calibration.

### 2.2 CT burden and saturation checks

During a heavy short circuit, the CT secondary current can surge to $20\times$ rated current ($100\text{ A}$ for a $5\text{ A}$ CT). To push $100\text{ A}$ through the secondary circuit, the CT core must generate an internal excitation voltage $V_{\text{sec}}$ equal to the voltage drop across its own winding resistance $R_{\text{CT}}$, the go-and-return copper lead resistance $R_{\text{leads}}$, and the relay impedance $Z_{\text{relay}}$ *(Blackburn & Domin, Ch. 5, p. 158; IEEE Std C57.13)*:

$$V_{\text{sec}} = I_{\text{f,sec}}\,(R_{\text{CT}} + R_{\text{leads}} + Z_{\text{relay}})$$

![[iss-02-ct-saturation-burden.webp|480]]
*Left: CT secondary equivalent circuit showing magnetizing core branch $Z_e$ diverting excitation current $I_e$ away from relay burden $Z_{\text{relay}}$. Right: Log-log excitation curves for a 600:5 C200 CT (full winding) vs. its 300:5 tap (effective C100). The plotted points mark linear operation and deep saturation from Worked Example 2.*

If the required $V_{\text{sec}}$ exceeds the knee point of the core's $B$-$H$ curve, the core saturates: the magnetizing impedance $Z_e$ drops sharply, most of $I_p / n$ diverts into $I_e$ instead of the relay, and the relay sees a severely flattened, distorted waveform. Saturated CTs cause **delayed or failed overcurrent tripping** and **false differential (`87`) trips** during external faults.

> [!info] IEEE C57.13 C-class relaying accuracy
> An ANSI/IEEE relaying class such as **C100, C200, C400, or C800** states the secondary terminal voltage (in volts) that the CT can deliver to a standard burden at **$20\times$ rated secondary current** ($100\text{ A}$ for a $5\text{ A}$ CT) without exceeding **$10\%$ ratio error** *(IEEE Std C57.13)*.
>
> Standard full-winding burdens correspond directly to the C-rating divided by $100\text{ A}$: C100 supports $1.0\ \Omega$, C200 supports $2.0\ \Omega$, C400 supports $4.0\ \Omega$, and C800 supports $8.0\ \Omega$.
>
> *(IEEE Std C57.13; Blackburn & Domin, Ch. 5, p. 158)*

In European/IEC equipment, the equivalent protection designation is written as **5P20** (or **10P20**): maximum $5\%$ composite error at an Accuracy Limit Factor (ALF) of $20\times$ rated current under rated VA burden *(IEC 61869-2)*.

A frequent field mistake occurs with **multi-ratio CTs** (for example, a $600:5$ CT with taps at $300:5$, $400:5$, and $500:5$). The nameplate C-class applies **only to the full winding**. Connecting to a lower tap uses fewer secondary turns $N_{\text{tap}}$, which proportionally reduces the maximum voltage the core can induce before saturating *(IEEE Std C57.13)*:

$$C_{\text{tap}} = C_{\text{full}} \left(\frac{N_{\text{tap}}}{N_{\text{full}}}\right)$$

> [!example] Worked Example 2. CT Burden Loop and Multi-Ratio Tap Saturation Check
> A $13.8\text{ kV}$ industrial feeder is protected by a multi-ratio $600:5$, **C200** current transformer with full-winding internal resistance $R_{\text{CT}} = 0.25\ \Omega$. The CT is wired to a digital overcurrent relay ($Z_{\text{relay}} = 0.40\ \Omega$) located $60\text{ m}$ away using $4\text{ mm}^2$ copper control cable ($R_{\text{cu}} = 4.61\ \Omega/\text{km} = 0.00461\ \Omega/\text{m}$ at $20^\circ\text{C}$). The maximum symmetrical primary fault current on the feeder is $I_{\text{f,pri}} = 12\text{ kA}$.
> (a) Verify whether the CT avoids saturation when wired on its full **$600:5$ tap**.
> (b) Determine what happens if a technician moves the wiring to the **$300:5$ tap** to gain higher low-current sensitivity.
>
> **Basis.** Resistive loop addition (conservative scalar sum of $R_{\text{CT}}$, go-and-return $R_{\text{leads}}$, and $Z_{\text{relay}}$); steady-state symmetrical fault check against ANSI C-class voltage ceiling.
>
> **1. Calculate two-way (go-and-return) lead resistance.**
> $$R_{\text{leads}} = 2\,L\,r_{\text{cu}} = 2(60\text{ m})(0.00461\ \Omega/\text{m}) = 0.5532\ \Omega$$
>
> **2. Part (a): Full $600:5$ tap ($\text{CTR} = 120$, $C_{\text{full}} = 200\text{ V}$).**
> $$I_{\text{f,sec}} = \frac{I_{\text{f,pri}}}{\text{CTR}} = \frac{12{,}000\text{ A}}{120} = 100.0\text{ A}$$
> $$Z_{\text{total}} = R_{\text{CT}} + R_{\text{leads}} + Z_{\text{relay}} = 0.25\ \Omega + 0.5532\ \Omega + 0.40\ \Omega = 1.2032\ \Omega$$
> $$V_{\text{sec}} = I_{\text{f,sec}}\,Z_{\text{total}} = (100.0\text{ A})(1.2032\ \Omega) = 120.32\text{ V}$$
> Since $120.32\text{ V} \le 200\text{ V}$ (C200 rating), the CT stays in its linear region and reproduces the $12\text{ kA}$ fault cleanly.
>
> **3. Part (b): Half-winding $300:5$ tap ($\text{CTR} = 60$).**
> $$C_{\text{tap}} = C_{\text{full}}\left(\frac{300}{600}\right) = 200\text{ V}(0.5) = 100\text{ V}\quad(\text{effective C100})$$
> $$R_{\text{CT,tap}} = 0.25\ \Omega(0.5) = 0.125\ \Omega$$
> $$I_{\text{f,sec,tap}} = \frac{12{,}000\text{ A}}{60} = 200.0\text{ A}$$
> $$Z_{\text{total,tap}} = 0.125\ \Omega + 0.5532\ \Omega + 0.40\ \Omega = 1.0782\ \Omega$$
> $$V_{\text{sec,tap}} = (200.0\text{ A})(1.0782\ \Omega) = 215.64\text{ V}$$
>
> > [!success] Answer
> > (a) On the **$600:5$ tap**, $V_{\text{sec}} = \mathbf{120.3\text{ V}} \le 200\text{ V}$ (**acceptable; no saturation**).
> > (b) On the **$300:5$ tap**, the effective rating drops to **C100** while secondary current doubles and requires $V_{\text{sec}} = \mathbf{215.6\text{ V}} > 100\text{ V}$ (**severe saturation**; the $300:5$ tap must not be used for this fault level).

## 3. Protective relaying and overcurrent coordination

### 3.1 The protection loop and why tripping runs on DC batteries

A protective relay does not interrupt fault current directly; it is the decision-making sensor that commands a circuit breaker to open. Every substation protection circuit forms a closed four-part loop: **CTs/VTs** scale the primary current and voltage down to safe levels, the **microprocessor relay** compares those measurements against programmed thresholds, the relay closes an output contact to energize the breaker's **trip coil**, and the trip coil unlatches a pre-charged mechanical spring that snaps the breaker contacts apart in $30\text{ ms}$ to $80\text{ ms}$ ($2$ to $5\text{ cycles}$ at $60\text{ Hz}$) *(Blackburn & Domin, Ch. 1; Glover et al., Ch. 10)*.

Notice one vital physical detail: **substation trip coils are powered by a dedicated $125\text{ V DC}$ or $48\text{ V DC}$ station battery bank**, never by the AC busbar being protected. During a close-in bolted three-phase short circuit, the AC bus voltage drops toward zero. If the trip coil depended on AC control power, the breaker would lose its tripping energy at the exact millisecond a fault occurred.

Every protection scheme is evaluated against five engineering attributes *(Blackburn & Domin, Ch. 1)*:

1. **Selectivity (Discrimination):** Trip *only* the breaker(s) closest to the fault so healthy feeders keep running.
2. **Speed:** Clear faults fast enough to prevent equipment thermal damage ($I^2 t$ stress), arc-flash energy escalation, and motor/generator loss of synchronism.
3. **Sensitivity:** Detect minimum fault currents (such as high-impedance ground faults) reliably above maximum normal load current.
4. **Reliability:** Split into two opposing halves: **dependability** (certainty of tripping when a real fault occurs) and **security** (certainty of *not* mis-tripping during normal loads or external faults).
5. **Simplicity and Economics:** Keep protection hardware proportional to the value and criticality of the protected asset.

### 3.2 Standard ANSI/IEEE C37.2 device numbers

Single-line diagrams worldwide label protective functions using `ANSI/IEEE Std C37.2` device numbers rather than spelling out long names:

| ANSI No. | Official device function | Primary substation or generator application |
|---|---|---|
| **25** | Synchronism-check relay | Supervises generator or tie-breaker closure ($\Delta V$, $\Delta f$, $\Delta\theta$ within limits) |
| **27** | Undervoltage relay | Detects utility outage to initiate ATS transfer or shed motor loads |
| **32** | Directional (reverse) power relay | Anti-motoring protection on paralleled generators when prime mover fails |
| **40** | Loss-of-field relay | Trips a synchronous generator if DC exciter fails (prevents pole slipping) |
| **46** | Negative-sequence current relay | Detects phase unbalance or open-phase conditions that overheat generator rotors |
| **49** | Thermal overload relay | Tracks $I^2 t$ heating in motors, cables, and dry-type transformers |
| **50** | Instantaneous overcurrent relay | Trips with zero intentional time delay for very high close-in faults |
| **51** | AC inverse-time overcurrent relay | Trips faster as fault current rises; backbone of radial feeder coordination |
| **52** | AC circuit breaker | Main fault-interrupting switching device |
| **59** | Overvoltage relay | Protects insulation against load-rejection voltage spikes or AVR runaway |
| **67** | Directional overcurrent relay | Trips only when overcurrent flows in a specified direction (ring mains, dual feeds) |
| **81** | Frequency relay (`81O` / `81U`) | Over/under-frequency protection and automatic load shedding on islanded buses |
| **86** | Lockout relay | Hand-reset auxiliary relay that trips and blocks reclosing after severe internal faults (`87`) |
| **87** | Differential protective relay | Instantaneous unit protection (`87T` transformer, `87B` busbar, `87G` generator) |

> [!tip] Quick fact
> A `50/51` relay combines an **instantaneous overcurrent (`50`)** element with an **inverse-time overcurrent (`51`)** element in one device. Adding a suffix identifies the protected circuit: `51G` or `51N` denotes ground/neutral time overcurrent, `87T` denotes transformer differential, and `86` is a manual-reset lockout relay requiring physical inspection before re-energizing.

### 3.3 Inverse-time overcurrent (`51`) equations and radial coordination

A **time-overcurrent relay (`51`)** starts timing once the measured current $I_{\text{fault}}$ exceeds its **pickup current** $I_{\text{pickup}}$. Defining the dimensionless **current multiple** (or plug setting multiplier) $M = I_{\text{fault}} / I_{\text{pickup}}$ (with $M > 1$), the two global mathematical standards are *(IEEE Std C37.112; IEC 60255-151)*:

- **IEEE C37.112 (North American / Philippine industrial relays):**

$$t = \text{TD}\left(\frac{A}{M^p - 1} + B\right)$$

- **IEC 60255-151 (International / European relays):**

$$t = \text{TMS}\left(\frac{k}{M^\alpha - 1}\right)$$

where $\text{TD}$ is the IEEE Time Dial (typically $0.5$ to $15$) and $\text{TMS}$ is the IEC Time Multiplier Setting (typically $0.05$ to $1.0$).

| Standard | Curve family | Constants | Typical industrial use |
|---|---|---|---|
| **IEEE C37.112** | Moderately Inverse (MI) | $A = 0.0515,\; B = 0.114,\; p = 0.02$ | General-purpose feeder backup where fault level varies little |
| **IEEE C37.112** | Very Inverse (VI) | $A = 19.61,\; B = 0.491,\; p = 2$ | Industrial feeders where fault current drops sharply with cable distance |
| **IEEE C37.112** | Extremely Inverse (EI) | $A = 28.2,\; B = 0.1217,\; p = 2$ | Transformer primaries and coordinating with downstream $I^2 t$ fuses |
| **IEC 60255-151** | Standard Inverse (SI) | $k = 0.14,\; \alpha = 0.02$ | General-purpose radial distribution feeders |
| **IEC 60255-151** | Very Inverse (VI) | $k = 13.5,\; \alpha = 1$ | Overhead lines and feeders with strong source-to-line impedance drop |
| **IEC 60255-151** | Extremely Inverse (EI) | $k = 80,\; \alpha = 2$ | Fuse coordination and cold-load pickup tolerance |

To achieve selectivity on a radial system (downstream feeder `51` backed up by upstream main `51`), the upstream relay must always wait longer than the downstream relay at the **maximum fault current** seen by both devices. The required time gap is the **Coordination Time Interval (CTI)** *(IEEE Std 242)*:

$$\text{CTI} = t_{\text{upstream}} - t_{\text{downstream}} \ge \text{CTI}_{\text{req}}$$

Per `IEEE Std 242` (*Buff Book*), practical minimum CTI values (which already embed circuit breaker interrupting time, relay overtravel, and CT/timing tolerances) are **$0.20\text{ s}$** for microprocessor-to-microprocessor pairs, **$0.30\text{ s}$** for mixed pairs, and **$0.40\text{ s}$** for legacy electromechanical disc relays.

![[iss-03-tcc-coordination.webp|480]]
*Left: IEC 60255 inverse-time curve families plotted on log-log axes at TMS = 1.0. Very Inverse and Extremely Inverse curves drop much faster at high multiples. Right: Coordinated IEEE C37.112 Very Inverse TCC curves from Worked Example 3 maintaining a 0.318 s CTI at the 4800 A maximum fault.*

> [!example] Worked Example 3. Radial Overcurrent Relay Coordination (IEEE C37.112)
> A $13.8\text{ kV}$ industrial switchgear lineup uses microprocessor `51` relays set to the **IEEE C37.112 Very Inverse** curve ($A = 19.61$, $B = 0.491$, $p = 2$). A downstream feeder relay has primary pickup $I_{\text{pu,feeder}} = 400\text{ A}$ and time dial $\text{TD}_{\text{feeder}} = 1.0$. The upstream main incoming relay has primary pickup $I_{\text{pu,main}} = 800\text{ A}$. The maximum three-phase fault current on the feeder bus is $I_{\text{fault}} = 4800\text{ A}$.
> (a) Compute the operating time of the downstream feeder relay at $4800\text{ A}$.
> (b) Determine the minimum Time Dial $\text{TD}_{\text{main}}$ (rounded up to the nearest $0.05$ dial step) required to guarantee a Coordination Time Interval $\text{CTI} \ge 0.30\text{ s}$.
> (c) Compute the resulting actual CTI at $4800\text{ A}$.
>
> **Basis.** IEEE C37.112 Very Inverse equation $t = \text{TD}\left(\frac{19.61}{M^2 - 1} + 0.491\right)$; $\text{TD}$ steps of $0.05$.
>
> **1. Part (a): Downstream feeder relay operating time.**
> $$M_{\text{feeder}} = \frac{I_{\text{fault}}}{I_{\text{pu,feeder}}} = \frac{4800\text{ A}}{400\text{ A}} = 12.0$$
> $$t_{\text{feeder}} = 1.0\left(\frac{19.61}{12.0^2 - 1} + 0.491\right) = 1.0\left(\frac{19.61}{143} + 0.491\right) = 0.1371 + 0.491 = 0.6281\text{ s}$$
>
> **2. Part (b): Required upstream main relay operating time and minimum $\text{TD}_{\text{main}}$.**
> $$t_{\text{main,req}} = t_{\text{feeder}} + \text{CTI}_{\text{req}} = 0.6281\text{ s} + 0.30\text{ s} = 0.9281\text{ s}$$
> $$M_{\text{main}} = \frac{I_{\text{fault}}}{I_{\text{pu,main}}} = \frac{4800\text{ A}}{800\text{ A}} = 6.0$$
> $$t_{\text{unit,main}} = \frac{19.61}{6.0^2 - 1} + 0.491 = \frac{19.61}{35} + 0.491 = 0.5603 + 0.491 = 1.0513\text{ s}$$
> $$\text{TD}_{\text{main,min}} = \frac{t_{\text{main,req}}}{t_{\text{unit,main}}} = \frac{0.9281\text{ s}}{1.0513\text{ s}} = 0.8829$$
> Rounding up to the next $0.05$ step gives $\text{TD}_{\text{main}} = 0.90$.
>
> **3. Part (c): Actual upstream trip time and actual CTI.**
> $$t_{\text{main,actual}} = 0.90(1.0513\text{ s}) = 0.9462\text{ s}$$
> $$\text{CTI}_{\text{actual}} = t_{\text{main,actual}} - t_{\text{feeder}} = 0.9462\text{ s} - 0.6281\text{ s} = 0.3181\text{ s}$$
>
> > [!success] Answer
> > (a) Downstream feeder relay trips in **$t_{\text{feeder}} = 0.628\text{ s}$**;
> > (b) Select **$\text{TD}_{\text{main}} = 0.90$** (giving $t_{\text{main}} = 0.946\text{ s}$);
> > (c) Actual $\text{CTI} = \mathbf{0.318\text{ s}} \ge 0.30\text{ s}$ (selectivity confirmed).

## 4. Unit protection: percentage differential (`87`) and directional (`67` / `32`) schemes

### 4.1 Why time-graded overcurrent fails at the substation transformer

Time-graded `51` coordination has an inherent flaw: as you stack more protection levels moving upstream toward the utility source, each upstream relay must add another $0.30\text{ s}$ delay. Consequently, the **highest fault currents** (at the main substation transformer and main busbar) receive the **longest clearing times**, exposing expensive transformers to severe $I^2 t$ thermal and mechanical winding forces.

**Unit protection (`87`)** solves this by abandoning time grading completely. Instead, it bounds a single asset (a power transformer `87T`, busbar `87B`, or generator `87G`) with CTs at every entry and exit terminal and enforces Kirchhoff's Current Law: whatever current enters the protected zone must leave it. Because the relay responds only to faults *inside* its CT boundary, it can trip **instantaneously** (in $15\text{ ms}$ to $35\text{ ms}$) without waiting for any downstream feeder relay *(Blackburn & Domin, Ch. 8; Glover et al., Ch. 10)*.

### 4.2 Percentage differential (`87T`) restraint and inrush blocking

In a real substation, even during normal load or a heavy **external through-fault**, the secondary currents $\mathbf{I}_1$ and $\mathbf{I}_2$ entering the differential relay never cancel to exact zero because of discrete standard CT ratios, on-load tap changer (OLTC) voltage steps ($\pm 10\%$), and unequal CT saturation at high fault currents. A simple fixed-pickup differential relay would mis-trip on external faults.

Modern **percentage differential relays** therefore compute two quantities (in per-unit of rated current, using the through-current sign convention where $\mathbf{I}_1 = \mathbf{I}_2$ for an ideal external through-fault) *(Blackburn & Domin, Ch. 8)*:

$$I_{\text{op}} = |\mathbf{I}_1 - \mathbf{I}_2|, \qquad I_{\text{res}} = \frac{|\mathbf{I}_1| + |\mathbf{I}_2|}{2}$$

The relay trips only when the operating current exceeds both a small minimum pickup $I_{\min}$ (typically $0.15$ to $0.30\text{ pu}$) and a fixed percentage slope $k$ (typically $20\%$ to $40\%$ for Slope 1, rising to $50\%$ to $80\%$ for Slope 2 at high through-currents) of the restraint current:

$$I_{\text{op}} > \max(I_{\min},\; k\,I_{\text{res}})$$

![[iss-04-differential-87-characteristic.webp|480]]
*Left: Transformer percentage differential (87T) protection zone with Y-connected HV CTs and Delta-connected LV CTs compensating the 30-degree phase shift. Right: Operate/Restrain plane showing Worked Example 4's external through-fault safely inside the restrain region and internal fault deep inside the trip region.*

Two practical transformer phenomena must also be handled in every `87T` scheme *(Blackburn & Domin, Ch. 8; Theraja Ch. 47)*:

1. **$\Delta$-$Y$ $30^\circ$ phase-angle shift:** A $\Delta$-$Y$ power transformer shifts line currents by $30^\circ$ between primary and secondary. Traditional wiring connects CTs in **Wye on the Delta side** and in **Delta on the Wye side** (which also traps zero-sequence ground current from external wye-side ground faults so it never causes a false differential trip). Modern microprocessor `87T` relays perform this $30^\circ$ phase compensation and zero-sequence filtering mathematically in software using Wye-connected CTs on both sides.
2. **Magnetizing inrush restraint:** When a transformer is energized, residual core flux can draw an asymmetric magnetizing inrush spike of $6\times$ to $10\times$ rated current on the primary side only ($I_2 = 0$), which looks like an internal fault to `87T`. Because the asymmetrical inrush waveform is rich in **second-harmonic ($120\text{ Hz}$) current**, the `87T` relay blocks tripping whenever the second-harmonic content $I_{2f} / I_{1f}$ exceeds $15\%$ to $20\%$.

> [!tip] Quick fact
> **Rule of thumb for electromechanical transformer differential (`87T`) CT wiring:** Connect CTs in **Wye** on the transformer's **Delta** side, and in **Delta** on the transformer's **Wye** side (remember: Delta-side CT current entering the relay is multiplied by $\sqrt{3}$). Microprocessor relays handle both ratio matching and $30^\circ$ phase compensation internally.

### 4.3 Directional overcurrent (`67`) and reverse power (`32`)

Radial feeders carry power in one direction only, so nondirectional `51` relays work fine. In a **ring main**, **parallel transformer bank**, or **facility with on-site generation**, fault current can flow in either direction through a breaker. A **directional overcurrent relay (`67`)** uses a reference VT polarizing voltage to measure the phase angle of the fault current and permits tripping only when current flows in the forward (into-the-fault) direction *(Blackburn & Domin, Ch. 9)*.

For synchronous generators running in parallel with a utility or another genset, a **reverse-power relay (`32`)** provides essential mechanical protection. If a diesel engine runs out of fuel or a steam turbine's main stop valve slams shut while the generator breaker stays closed, the busbar continues spinning the alternator as a **synchronous motor**. Typical `32` trip settings are **$5\%$ to $10\%$ of rated kW** for diesel generators (to prevent engine seizure and unburned fuel explosions in the exhaust manifold) and **$1\%$ to $3\%$ of rated kW** for steam turbines (where windage friction in stagnant exhaust blades rapidly overheats the low-pressure rotor) *(IEEE Std C37.102; Blackburn & Domin, Ch. 8, p. 276)*.

> [!example] Worked Example 4. Transformer Percentage Differential (`87T`) Verification
> A $5\text{ MVA}$, $13.8\text{ kV} / 4.16\text{ kV}$ ($\Delta$-$Y$) industrial substation transformer is protected by a microprocessor percentage differential relay (`87T`) configured with minimum pickup $I_{\min} = 0.20\text{ pu}$ and a $25\%$ restraint slope ($k = 0.25$).
> (a) Compute the rated full-load line currents on the $13.8\text{ kV}$ and $4.16\text{ kV}$ sides, and verify the relay input currents if $250:5$ Wye-connected CTs are used on the HV ($\Delta$) side and $1200:5$ Delta-connected CTs are used on the LV ($Y$) side.
> (b) After internal software tap matching normalizes both sides to $1.00\text{ pu}$ at rated load, check whether the relay trips or restrains during an **external $4.16\text{ kV}$ feeder through-fault** where HV CT reads $I_1 = 6.00\text{ pu}$ and partial LV CT saturation drops $I_2$ to $5.40\text{ pu}$.
> (c) Check the relay response during an **internal transformer winding fault** fed by $I_1 = 5.00\text{ pu}$ from the utility and $1.20\text{ pu}$ backfeed from plant motors ($I_2 = -1.20\text{ pu}$ in through-current convention).
>
> **Basis.** $I_{\text{op}} = |I_1 - I_2|$; $I_{\text{res}} = \frac{1}{2}(|I_1| + |I_2|)$; trip if $I_{\text{op}} > \max(0.20,\; 0.25\,I_{\text{res}})$.
>
> **1. Part (a): Rated full-load currents and CT secondary relay inputs.**
> $$I_{\text{FL,HV}} = \frac{5 \times 10^6\text{ VA}}{\sqrt{3}(13{,}800\text{ V})} = 209.18\text{ A}, \qquad I_{\text{FL,LV}} = \frac{5 \times 10^6\text{ VA}}{\sqrt{3}(4160\text{ V})} = 693.93\text{ A}$$
> $$I_{\text{relay,HV}} = \frac{209.18\text{ A}}{250/5} = 4.184\text{ A}$$
> $$I_{\text{relay,LV}} = \sqrt{3}\left(\frac{693.93\text{ A}}{1200/5}\right) = \sqrt{3}(2.891\text{ A}) = 5.008\text{ A}$$
> (The $16.5\%$ natural mismatch between $4.184\text{ A}$ and $5.008\text{ A}$ is removed by the relay's software tap settings before differential comparison.)
>
> **2. Part (b): External through-fault ($I_1 = 6.00\text{ pu}$, $I_2 = 5.40\text{ pu}$).**
> $$I_{\text{op}} = |6.00 - 5.40| = 0.60\text{ pu}$$
> $$I_{\text{res}} = \frac{6.00 + 5.40}{2} = 5.70\text{ pu}$$
> $$I_{\text{thresh}} = \max(0.20,\; 0.25 \times 5.70) = 1.425\text{ pu}$$
> Because $I_{\text{op}} = 0.60\text{ pu} < 1.425\text{ pu}$, the relay **restrains**.
>
> **3. Part (c): Internal winding fault ($I_1 = 5.00\text{ pu}$, $I_2 = -1.20\text{ pu}$).**
> $$I_{\text{op}} = |5.00 - (-1.20)| = 6.20\text{ pu}$$
> $$I_{\text{res}} = \frac{|5.00| + |-1.20|}{2} = 3.10\text{ pu}$$
> $$I_{\text{thresh}} = \max(0.20,\; 0.25 \times 3.10) = 0.775\text{ pu}$$
> Because $I_{\text{op}} = 6.20\text{ pu} > 0.775\text{ pu}$, the relay **trips instantaneously** (and triggers `86` lockout).
>
> > [!success] Answer
> > (a) $I_{\text{FL,HV}} = \mathbf{209.2\text{ A}}$ ($4.184\text{ A}$ relay), $I_{\text{FL,LV}} = \mathbf{693.9\text{ A}}$ ($5.008\text{ A}$ relay);
> > (b) External through-fault: $I_{\text{op}} = \mathbf{0.60\text{ pu}} < 1.425\text{ pu}$ (**RESTRAIN**);
> > (c) Internal winding fault: $I_{\text{op}} = \mathbf{6.20\text{ pu}} > 0.775\text{ pu}$ (**TRIP**).

## 5. Emergency standby systems and generator synchronization

### 5.1 NFPA 110 standby architecture and ATS transition modes

When a storm knocks down the utility's $13.8\text{ kV}$ feeder outside a hospital or semiconductor plant, the facility's undervoltage sensor (`27`) detects the outage. After a brief **engine-start delay** (typically $1\text{ s}$ to $3\text{ s}$ to ignore harmless momentary utility sags), the control panel cranks the standby diesel generator(s). Once the engine reaches rated speed ($1800\text{ rpm}$ for a 4-pole, $60\text{ Hz}$ alternator) and voltage stabilizes, the **Automatic Transfer Switch (ATS)** disconnects the dead utility source and connects the emergency bus *(NFPA 110)*.

> [!info] NFPA 110 Emergency Power Supply System (EPSS) classifications
> **NFPA 110** classifies standby systems by three codes:
> - **Level 1:** Failure could result in loss of human life or serious injury (hospitals, fire pumps, emergency egress lighting). **Level 2:** Less critical to life safety.
> - **Type (maximum outage duration in seconds):** **Type 10** requires full power restoration to the load terminals within **$10\text{ seconds}$** of utility failure (the mandatory benchmark for hospital life-safety branches).
> - **Class (minimum fuel runtime in hours at rated load):** e.g., **Class 48** ($48\text{ h}$) or **Class 96** ($96\text{ h}$) without refueling.
>
> *(NFPA 110, Ch. 4)*

Because even a Type 10 diesel generator takes up to $10\text{ s}$ to crank and transfer, zero-interruption loads (ICU ventilators, servers, PLC racks) sit behind an **online double-conversion UPS** whose battery bridges the 10-second gap seamlessly.

Industrial facilities select among three ATS switching mechanisms:

| ATS transition type | Switching action | Typical application |
|---|---|---|
| **Open transition (break-before-make)** | Opens utility contacts completely before closing generator contacts (typically $50\text{ ms}$ to $100\text{ ms}$ dead time) | Standard general standby loads; utility and generator are never paralleled |
| **Delayed transition (center-off)** | Pauses in an open neutral position for $1\text{ s}$ to $5\text{ s}$ before closing onto the alternate source | Large induction motors and transformers, allowing spinning rotor **residual back-EMF** to decay so reclosing does not cause an out-of-phase torque shock |
| **Closed transition (make-before-break)** | Synchronizes the generator to the live utility and briefly parallels both sources ($< 100\text{ ms}$ overlap) before opening the utility breaker | Zero-blink re-transfer back to utility or routine monthly load tests; requires an `ANSI 25` synchronism-check relay and utility interconnection approval |

> [!tip] Quick fact
> Running a standby diesel generator lightly loaded during monthly tests causes **wet stacking** (unburned diesel fuel and carbon slobbering into the exhaust manifold and turbocharger). `NFPA 110` requires monthly exercise at **$\ge 30\%$ of nameplate kW** (or an annual load-bank test reaching $50\%$ to $75\%$ load) to burn off deposits.

### 5.2 Four mandatory conditions for synchronizing to a live bus

Whenever a second emergency generator joins an energized standby bus, or a closed-transition ATS parallels with the utility, four electrical conditions must match *at the exact instant the breaker contacts touch* *(Theraja Ch. 37; IEEE Std C50.13; IEEE Std 1547)*:

1. **Equal voltage magnitude:** $\Delta V \le \pm 5\%$ of rated bus voltage (prevents high circulating reactive current that overheats stator windings and dips bus voltage).
2. **Equal frequency:** $\Delta f \le \pm 0.067\text{ Hz}$ (`IEEE C50.13`) to $\pm 0.10\text{ Hz}$ (`IEEE 1547`), with the incoming generator intentionally tuned **slightly fast** ($+0.03\text{ Hz}$ to $+0.05\text{ Hz}$) so it immediately picks up a small positive load rather than motoring and tripping its `32` reverse-power relay.
3. **Zero phase angle difference:** $\Delta\theta \le \pm 10^\circ$ at contact closure (prevents violent electromagnetic shaft torque shock).
4. **Identical phase sequence:** `ABC = ABC` (verified permanently during commissioning; closing with reversed phase sequence is equivalent to a severe short circuit across two phases).

An automatic synchronizer continuously samples bus and generator VTs, sends raise/lower pulses to the engine governor and AVR, and issues the breaker close command **ahead of $0^\circ$** by a **lead angle $\theta_{\text{adv}}$** to compensate for the breaker's mechanical closing time $t_{\text{close}}$ *(IEEE Std C37.102; Blackburn & Domin, Ch. 8, p. 276)*:

$$\theta_{\text{adv}} = 360^\circ \cdot \Delta f \cdot t_{\text{close}}$$

An independent passive **synchronism-check relay (`ANSI 25`)** wires its permissive contact in series with the close coil so a malfunctioning synchronizer or distracted operator cannot force an out-of-phase closure.

### 5.3 Physics of an out-of-phase closure

If a breaker closes with phase angle error $\Delta\theta$ between equal per-unit voltages ($E = V_{\text{bus}} = 1.0\text{ pu}$), the vector voltage difference driving current across the generator's subtransient reactance $X_d''$ and the system reactance $X_{\text{sys}}$ is *(Glover et al., Ch. 7; IEEE Std C37.102)*:

$$\Delta V = |\mathbf{E}_{\text{gen}} - \mathbf{V}_{\text{bus}}| = 2 V \sin\left(\frac{\Delta\theta}{2}\right)$$

$$I_{\text{surge,pu}} = \frac{2\sin(\Delta\theta/2)}{X_d'' + X_{\text{sys}}}$$

At the worst-case $180^\circ$ opposition, $\Delta V = 2.0\text{ pu}$: the transient surge current is **twice** the current of a bolted three-phase terminal fault, generating electromagnetic forces ($F \propto I^2$) **four times** larger and capable of shearing generator shaft couplings and tearing stator end-windings apart.

![[iss-05-synchronizing-phasors-ats.webp|480]]
*Left: Incoming generator vs. bus voltage phasors showing voltage difference $\Delta V = 2V\sin(\Delta\theta/2)$ at 60 degrees mismatch alongside the green ANSI 25 permissive window ($\pm 10^\circ$). Right: Symmetrical surge current vs. closing angle error for Worked Example 5 ($X_d'' + X_{\text{sys}} = 0.18\text{ pu}$).*

> [!example] Worked Example 5. Synchronizer Lead Angle and Out-of-Phase Closing Surge
> A $1000\text{ kVA}$, $480\text{ V}$, $60\text{ Hz}$ emergency diesel generator (subtransient reactance $X_d'' = 0.14\text{ pu}$) is being synchronized to a live plant emergency bus whose equivalent system reactance is $X_{\text{sys}} = 0.04\text{ pu}$ on the same $1000\text{ kVA}$ base. The generator breaker has a mechanical closing time of $t_{\text{close}} = 85\text{ ms}$.
> (a) If the incoming generator is running slightly fast at $60.05\text{ Hz}$ against a $60.00\text{ Hz}$ bus, at what lead angle $\theta_{\text{adv}}$ before $0^\circ$ must the automatic synchronizer issue the close command?
> (b) If the `ANSI 25` check relay were bypassed and the breaker closed accidentally at $\Delta\theta = 60^\circ$ out of phase (with $E = V_{\text{bus}} = 1.0\text{ pu}$), compute the initial symmetrical surge current in per-unit and compare it against the worst-case $180^\circ$ closure.
>
> **Basis.** $\Delta f = 60.05 - 60.00 = 0.05\text{ Hz}$; neglect stator and bus resistance relative to $X_d'' + X_{\text{sys}}$.
>
> **1. Part (a): Required breaker closing lead angle.**
> $$\theta_{\text{adv}} = 360^\circ \cdot \Delta f \cdot t_{\text{close}} = 360^\circ(0.05\text{ Hz})(0.085\text{ s}) = 1.53^\circ$$
> (On a synchroscope rotating slowly clockwise at 1 revolution every $20\text{ s}$, the synchronizer initiates closure $1.53^\circ$ before 12 o'clock.)
>
> **2. Part (b): Out-of-phase surge at $\Delta\theta = 60^\circ$ and $\Delta\theta = 180^\circ$.**
> $$\Delta V_{60^\circ} = 2(1.0\text{ pu})\sin\left(\frac{60^\circ}{2}\right) = 2\sin(30^\circ) = 1.000\text{ pu}$$
> $$I_{\text{surge},60^\circ} = \frac{\Delta V_{60^\circ}}{X_d'' + X_{\text{sys}}} = \frac{1.000\text{ pu}}{0.14\text{ pu} + 0.04\text{ pu}} = 5.56\text{ pu}$$
> $$I_{\text{surge},180^\circ} = \frac{2\sin(90^\circ)}{0.14 + 0.04} = \frac{2.000\text{ pu}}{0.18\text{ pu}} = 11.11\text{ pu}$$
>
> > [!success] Answer
> > (a) Lead angle $\theta_{\text{adv}} = \mathbf{1.53^\circ}$ before $0^\circ$;
> > (b) Accidental $60^\circ$ closure drives **$5.56\text{ pu}$** symmetrical surge current (comparable to a full terminal short circuit), while a $180^\circ$ closure drives **$11.11\text{ pu}$** ($2\times$ fault current and $4\times$ peak magnetic force).

## 6. Parallel generator operation and droop load sharing

### 6.1 Active power ($P$) sharing: governor speed droop and the house diagram

Once two emergency generators are closed onto the same isolated plant bus, both rotors are magnetically locked to the exact same electrical frequency $f_{\text{sys}}$. How do they divide the plant's active power demand $P_{\text{load}}$ stably without fighting?

Suppose both engines used **isochronous (zero-droop)** governors trying to hold exactly $60.00\text{ Hz}$ independently with no communication link between them. Because no two physical speed sensors agree to infinite precision, Unit A might measure $59.99\text{ Hz}$ while Unit B measures $60.01\text{ Hz}$. Unit A opens its fuel rack toward $100\%$ load to raise speed while Unit B closes its fuel rack toward $0\%$ to lower speed, slamming Unit A into overload and tripping Unit B on reverse power (`32`) *(Glover et al., Ch. 12)*.

To share load stably without a communication link, prime-mover governors intentionally introduce **percentage speed droop** ($s_P$, typically $3\%$ to $5\%$): as active power rises from zero to full rated load $P_{\text{rated}}$, the governor allows frequency to slope linearly downward from its **no-load frequency setpoint** $f_{\text{nl}}$ to its **full-load frequency** $f_{\text{fl}}$ *(Glover et al., Ch. 12)*:

$$s_P = \frac{f_{\text{nl}} - f_{\text{fl}}}{f_{\text{rated}}} \times 100\%$$

Defining each unit's linear **governor slope** $s_{p,i}$ (in $\text{kW/Hz}$ or $\text{MW/Hz}$) gives its active power output at any system frequency $f_{\text{sys}}$:

$$s_{p,i} = \frac{P_{\text{rated},i}}{f_{\text{nl},i} - f_{\text{fl},i}} = \frac{P_{\text{rated},i}}{s_{P,i}\,f_{\text{rated}}}, \qquad P_i = s_{p,i}\,(f_{\text{nl},i} - f_{\text{sys}})$$

For two (or $N$) paralleled generators supplying an isolated plant load $P_{\text{load}} = \sum P_i$, solving for the common bus frequency yields:

$$f_{\text{sys}} = \frac{\sum s_{p,i}\,f_{\text{nl},i} - P_{\text{load}}}{\sum s_{p,i}}$$

Plotting Generator A's droop line from left to right and Generator B's droop line from right to left across a horizontal span equal to $P_{\text{load}}$ forms the classic **house diagram**: the single intersection point simultaneously gives $f_{\text{sys}}$, $P_A$, and $P_B$.

![[iss-06-governor-droop-sharing.webp|480]]
*House diagram for Worked Example 6 showing two unequal emergency generators (1000 kW at 4% droop and 600 kW at 3% droop) sharing a 1200 kW isolated hospital load at 59.77 Hz (solid lines), and after raising both governor setpoints to restore 60.00 Hz with proportional 75% sharing (dashed lines).*

Modern digital paralleling switchgear can also run multiple generators in **isochronous load-sharing mode** by linking their electronic governors over a dedicated analog or CAN-bus load-sharing network. The network continuously compares each unit's percentage kW loading and biases fuel commands so all units hold exact $60.00\text{ Hz}$ while sharing kW proportionally.

### 6.2 Reactive power ($Q$) sharing and infinite-bus vs. isolated-bus control

A central operating rule of synchronous machinery is the **decoupling of active and reactive power**:

- **Governor (fuel rack / steam valve) controls active power $P$ and frequency $f$.**
- **Automatic Voltage Regulator (AVR / DC field excitation) controls reactive power $Q$ and terminal voltage $V$.**

Just as governors use frequency droop to share kW, AVRs use **reactive voltage droop** (typically $2\%$ to $5\%$ voltage drop from zero to full lagging kVAR) or **cross-current compensation (CCC)** to share kVAR. Without reactive droop, a slight voltage setpoint mismatch forces the higher-excited unit to supply heavy lagging kVAR while the lower-excited unit absorbs it, creating wasteful circulating stator currents that trip thermal overload relays even when kW load is modest *(Glover et al., Ch. 12; IEEE Std C37.102)*.

| Control adjustment on Gen A | Parallel with an **infinite utility bus** ($f$ and $V$ fixed) | Parallel with Gen B on an **isolated plant bus** ($P_{\text{load}}$ and $Q_{\text{load}}$ fixed) |
|---|---|---|
| **Raise Gen A governor setpoint** (more fuel) | Gen A exports more **kW** ($P_A \uparrow$); bus frequency $f$ stays fixed | System frequency $f_{\text{sys}}$ rises; Gen A takes more **kW** while Gen B sheds an equal amount ($P_A \uparrow$, $P_B \downarrow$) |
| **Raise Gen A field excitation** (AVR up) | Gen A exports more lagging **kVAR** ($Q_A \uparrow$, power factor becomes more lagging); bus voltage $V$ stays fixed | Bus voltage $V_{\text{sys}}$ rises; Gen A takes more lagging **kVAR** while Gen B sheds an equal amount ($Q_A \uparrow$, $Q_B \downarrow$) |

> [!tip] Quick fact
> Increasing the **field excitation** of a generator synchronized to an infinite bus does **not** increase its kW output (active power requires more prime-mover torque from the governor). Raising excitation increases its **lagging reactive power (kVAR)** output and makes its operating power factor more lagging.

> [!example] Worked Example 6. Parallel Emergency Generator Droop Load Sharing
> Two $60\text{ Hz}$ standby diesel generators operate in parallel in droop mode on an isolated hospital emergency bus supplying a total load of $P_{\text{load}} = 1200\text{ kW}$:
> - **Generator A:** $P_{\text{rated},A} = 1000\text{ kW}$, speed droop $s_{P,A} = 4\%$, no-load setpoint $f_{\text{nl},A} = 61.50\text{ Hz}$.
> - **Generator B:** $P_{\text{rated},B} = 600\text{ kW}$, speed droop $s_{P,B} = 3\%$, no-load setpoint $f_{\text{nl},B} = 61.20\text{ Hz}$.
>
> Determine:
> (a) the system bus frequency $f_{\text{sys}}$,
> (b) the active power $P_A$ and $P_B$ carried by each generator,
> (c) the percentage loading of each unit (checking for overload), and
> (d) the new no-load frequency setpoints $f_{\text{nl},A}'$ and $f_{\text{nl},B}'$ required to restore bus frequency to exactly $60.00\text{ Hz}$ while sharing the $1200\text{ kW}$ load proportionally ($75\%$ of each unit's rating).
>
> **Basis.** Linear governor droop; $f_{\text{rated}} = 60.0\text{ Hz}$; $P_A + P_B = 1200\text{ kW}$.
>
> **1. Compute governor droop slopes $s_{p,A}$ and $s_{p,B}$ in $\text{kW/Hz}$.**
> $$\Delta f_{\text{fl},A} = s_{P,A}\,f_{\text{rated}} = 0.04(60.0\text{ Hz}) = 2.40\text{ Hz} \implies s_{p,A} = \frac{1000\text{ kW}}{2.40\text{ Hz}} = 416.67\text{ kW/Hz}$$
> $$\Delta f_{\text{fl},B} = s_{P,B}\,f_{\text{rated}} = 0.03(60.0\text{ Hz}) = 1.80\text{ Hz} \implies s_{p,B} = \frac{600\text{ kW}}{1.80\text{ Hz}} = 333.33\text{ kW/Hz}$$
>
> **2. Part (a): Solve for system bus frequency $f_{\text{sys}}$.**
> $$f_{\text{sys}} = \frac{s_{p,A} f_{\text{nl},A} + s_{p,B} f_{\text{nl},B} - P_{\text{load}}}{s_{p,A} + s_{p,B}}$$
> $$f_{\text{sys}} = \frac{(416.67\text{ kW/Hz})(61.50\text{ Hz}) + (333.33\text{ kW/Hz})(61.20\text{ Hz}) - 1200\text{ kW}}{416.67\text{ kW/Hz} + 333.33\text{ kW/Hz}}$$
> $$f_{\text{sys}} = \frac{25{,}625 + 20{,}400 - 1200}{750.0} = \frac{44{,}825}{750.0} = 59.7667\text{ Hz} \approx 59.77\text{ Hz}$$
>
> **3. Parts (b) and (c): Individual generator outputs and percentage loading.**
> $$P_A = s_{p,A}(f_{\text{nl},A} - f_{\text{sys}}) = (416.67\text{ kW/Hz})(61.50 - 59.7667\text{ Hz}) = 722.22\text{ kW}\quad(72.2\%\text{ of }1000\text{ kW})$$
> $$P_B = s_{p,B}(f_{\text{nl},B} - f_{\text{sys}}) = (333.33\text{ kW/Hz})(61.20 - 59.7667\text{ Hz}) = 477.78\text{ kW}\quad(79.6\%\text{ of }600\text{ kW})$$
> Check: $722.22 + 477.78 = 1200.00\text{ kW}$; neither unit is overloaded.
>
> **4. Part (d): New setpoints for exact $60.00\text{ Hz}$ and proportional $75\%$ sharing.**
> $$P_A' = 0.75(1000\text{ kW}) = 750\text{ kW}, \qquad P_B' = 0.75(600\text{ kW}) = 450\text{ kW}$$
> $$f_{\text{nl},A}' = 60.00\text{ Hz} + \frac{750\text{ kW}}{416.67\text{ kW/Hz}} = 60.00 + 1.80 = 61.80\text{ Hz}$$
> $$f_{\text{nl},B}' = 60.00\text{ Hz} + \frac{450\text{ kW}}{333.33\text{ kW/Hz}} = 60.00 + 1.35 = 61.35\text{ Hz}$$
>
> > [!success] Answer
> > (a) $f_{\text{sys}} = \mathbf{59.77\text{ Hz}}$;
> > (b) $P_A = \mathbf{722.2\text{ kW}}$, $P_B = \mathbf{477.8\text{ kW}}$;
> > (c) Loading is **$72.2\%$** (Gen A) and **$79.6\%$** (Gen B) (neither unit is overloaded);
> > (d) Raise setpoints to **$f_{\text{nl},A}' = 61.80\text{ Hz}$** and **$f_{\text{nl},B}' = 61.35\text{ Hz}$** to hold $60.00\text{ Hz}$ at $750\text{ kW} / 450\text{ kW}$.

## 7. Self-checks

> [!question]- 1. Why must a substation's Main-Tie-Main low-voltage switchboard interlock its three main/tie breakers so at most two can close at the same time?
> > [!success]- Answer
> > Closing both main breakers and the tie breaker simultaneously parallels the two step-down transformers onto a single bus, roughly halving the source impedance and **doubling the available short-circuit fault current**, which can exceed the Ampere Interrupting Capacity (AIC) of downstream feeder breakers.

> [!question]- 2. A technician needs to isolate a $13.8\text{ kV}$ transformer feeder for annual maintenance. Should the circuit breaker (`52`) or the air-break disconnect switch (`89`) be opened first, and why?
> > [!success]- Answer
> > Always **open the circuit breaker (`52`) first**, then open the disconnect switch (`89`). The circuit breaker contains a vacuum or $\text{SF}_6$ arc-quenching chamber designed to interrupt load and fault current; opening the no-load disconnect switch while current is flowing produces an uncontrolled open-air arc flash.

> [!question]- 3. Why does opening the secondary circuit of an energized CT create dangerous kilovolt spikes, whereas opening the secondary of a VT is completely normal?
> > [!success]- Answer
> > A CT's primary current is forced by the main power line regardless of secondary load. Opening the CT secondary removes the opposing demagnetizing mmf ($N_2 I_s = 0$), so the entire primary current drives the iron core into hard saturation twice per cycle. Those steep $d\Phi/dt$ flux reversals induce kilovolt spikes across the open terminals. A VT is connected in parallel across a constant voltage source, so its core flux stays fixed whether its secondary is open or loaded.

> [!question]- 4. Why do industrial substations power protective relay trip coils from a dedicated $125\text{ V DC}$ or $48\text{ V DC}$ battery bank instead of the substation's AC auxiliary bus?
> > [!success]- Answer
> > During a severe close-in short circuit, the AC bus voltage drops toward zero. A dedicated DC station battery supplies full tripping energy to unlatch the circuit breaker even during a dead bus fault.

> [!question]- 5. In a transformer differential (`87T`) scheme, how does the relay tell the difference between an internal winding fault and heavy magnetizing inrush current when the transformer is first energized?
> > [!success]- Answer
> > Magnetizing inrush is a highly asymmetric waveform rich in **second-harmonic ($120\text{ Hz}$) current**, whereas an internal short-circuit fault is predominantly fundamental ($60\text{ Hz}$). The `87T` relay monitors the $I_{2f}/I_{1f}$ ratio and blocks tripping when second-harmonic content exceeds roughly $15\%$ to $20\%$.

> [!question]- 6. An operator tries to synchronize an incoming $60\text{ Hz}$ generator to a live utility bus with its frequency set $0.05\text{ Hz}$ *slower* than the bus ($59.95\text{ Hz}$). What happens immediately after the breaker closes?
> > [!success]- Answer
> > Because the incoming rotor lags the bus, the bus immediately drives electrical power *into* the generator, causing it to **motor** and potentially trip its `ANSI 32` reverse-power relay. Incoming generators are intentionally synchronized slightly fast ($+0.03$ to $+0.05\text{ Hz}$) so they immediately pick up a small positive load.

> [!question]- 7. Generator A is running in parallel with a large utility grid (infinite bus). If the operator increases Generator A's DC field excitation while leaving the diesel governor untouched, what changes?
> > [!success]- Answer
> > Active power (kW) remains essentially unchanged because prime-mover fuel/torque has not changed. Raising excitation increases Generator A's internal EMF $E_a$, causing it to export more **lagging reactive power (kVAR)** and shifting its power factor to be more lagging.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Substation per-unit short-circuit current and breaker AIC
- **Spot it:** Given utility short-circuit MVA ($S_{\text{sc,grid}}$), transformer MVA rating and $\%Z_T$, and secondary voltage $V_{\text{LV}}$; asks for symmetrical fault current $I_{\text{sym}}$, fault MVA, or peak making current.
- **3-Minute Steps:**
  1. Choose $S_{\text{base}} = S_{\text{transformer}}$ so $Z_{T,\text{pu}} = \%Z_T / 100$ directly.
  2. Convert utility source: $Z_{\text{grid,pu}} = S_{\text{base}} / S_{\text{sc,grid}}$, then add $Z_{\text{total,pu}} = Z_{\text{grid,pu}} + Z_{T,\text{pu}}$.
  3. Compute $I_{\text{base}} = S_{\text{base}} / (\sqrt{3}\,V_L)$ at the faulted bus voltage and divide: $I_{\text{sym}} = I_{\text{base}} / Z_{\text{total,pu}}$.
  4. Multiply by $2.55$ (or $1.8\sqrt{2}$) if peak making current is requested.
- **Traps & conventions:** Never divide by $Z_T$ alone when utility fault MVA is given (that assumes an infinite bus and overstates fault current). Always match $V_L$ to the bus where the fault occurs.
- **Sanity check:** For a $5\%$ to $6\%$ transformer, $I_{\text{sym}}$ is roughly $15\times$ to $18\times$ the transformer's rated full-load current.

### Pattern 2: CT burden and C-class saturation verification
- **Spot it:** Given CT ratio, ANSI C-rating (C100/C200/C400), $R_{\text{CT}}$, one-way cable length $L$, wire resistance per meter, relay burden $Z_{\text{relay}}$, and primary fault current $I_{\text{f,pri}}$.
- **3-Minute Steps:**
  1. Compute secondary fault current $I_{\text{f,sec}} = I_{\text{f,pri}} / \text{CTR}$.
  2. Double the one-way lead length for go-and-return loop resistance: $R_{\text{leads}} = 2\,L\,r_{\text{cu}}$.
  3. Sum total loop impedance $Z_{\text{total}} = R_{\text{CT}} + R_{\text{leads}} + Z_{\text{relay}}$ and compute $V_{\text{sec}} = I_{\text{f,sec}}\,Z_{\text{total}}$.
  4. If using a lower tap on a multi-ratio CT, scale the C-rating down: $C_{\text{tap}} = C_{\text{full}}(N_{\text{tap}}/N_{\text{full}})$. Compare $V_{\text{sec}} \le C_{\text{eff}}$.
- **Traps & conventions:** Forgetting the factor of $2$ for go-and-return CT leads cuts lead drop in half and can hide saturation. Forgetting to derate C-class on a lower tap is the classic multi-ratio trap.
- **Sanity check:** Secondary current at $20\times$ rated is $100\text{ A}$ for a $5\text{ A}$ CT; total burden under $1\ \Omega$ stays below $100\text{ V}$ (C100).

### Pattern 3: Radial `51` overcurrent relay coordination (IEEE / IEC)
- **Spot it:** Given upstream and downstream pickup currents, curve family (IEEE MI/VI/EI or IEC SI/VI/EI), downstream TD/TMS, maximum fault current, and required CTI.
- **3-Minute Steps:**
  1. Compute downstream multiple $M_1 = I_{\text{fault}} / I_{\text{pu},1}$ and operating time $t_1$ from the matching IEEE or IEC formula.
  2. Add required margin: $t_{2,\text{req}} = t_1 + \text{CTI}_{\text{req}}$.
  3. Compute upstream multiple $M_2 = I_{\text{fault}} / I_{\text{pu},2}$ and unit curve time $t_{\text{unit},2}$ (at $\text{TD}=1$ or $\text{TMS}=1$).
  4. Solve $\text{TD}_2 = t_{2,\text{req}} / t_{\text{unit},2}$ (round up to next standard dial increment).
- **Traps & conventions:** Never plug IEC TMS values into an IEEE C37.112 equation (IEEE includes the additive $+B$ floor term, whereas IEC does not). Always evaluate coordination at the **maximum** shared fault current.
- **Sanity check:** Typical feeder trip times at max fault are $0.2\text{ s}$ to $0.8\text{ s}$, with upstream CTI between $0.20\text{ s}$ and $0.40\text{ s}$.

### Pattern 4: Percentage differential (`87`) operate vs. restraint test
- **Spot it:** Given two terminal currents $I_1$ and $I_2$ (with directions), minimum pickup $I_{\min}$, and percentage slope $k$.
- **3-Minute Steps:**
  1. Check current sign convention: for through-current ($I_1$ in, $I_2$ out), $I_{\text{op}} = |I_1 - I_2|$ and $I_{\text{res}} = \frac{1}{2}(|I_1| + |I_2|)$. For an internal fault fed from both ends ($I_2$ reverses), $I_1$ and $I_2$ add in $I_{\text{op}}$.
  2. Compute threshold $I_{\text{thresh}} = \max(I_{\min},\; k\,I_{\text{res}})$.
  3. Trip if $I_{\text{op}} > I_{\text{thresh}}$; restrain if $I_{\text{op}} \le I_{\text{thresh}}$.
- **Traps & conventions:** Do not subtract magnitudes blindly during a dual-fed internal fault; opposite-direction currents reverse sign and **add** to produce a large $I_{\text{op}}$.
- **Sanity check:** External faults with $5\%$ to $15\%$ CT error stay safely below a $25\%$ slope; internal faults typically have $I_{\text{op}} = 2\,I_{\text{res}}$, well above any slope.

### Pattern 5: Parallel generator governor droop load sharing
- **Spot it:** Given two generators with ratings $P_{\text{rated},A}, P_{\text{rated},B}$, percentage droops $s_{P,A}, s_{P,B}$, no-load frequencies $f_{\text{nl},A}, f_{\text{nl},B}$, and total isolated load $P_{\text{load}}$.
- **3-Minute Steps:**
  1. Find each unit's droop slope: $s_{p,i} = P_{\text{rated},i} / (s_{P,i}\,f_{\text{rated}})$ in $\text{kW/Hz}$.
  2. Solve for common frequency: $f_{\text{sys}} = \frac{s_{p,A} f_{\text{nl},A} + s_{p,B} f_{\text{nl},B} - P_{\text{load}}}{s_{p,A} + s_{p,B}}$.
  3. Substitute back: $P_A = s_{p,A}(f_{\text{nl},A} - f_{\text{sys}})$ and $P_B = s_{p,B}(f_{\text{nl},B} - f_{\text{sys}})$.
  4. To find a new no-load setpoint for target $(f_{\text{target}}, P_i')$: $f_{\text{nl},i}' = f_{\text{target}} + P_i' / s_{p,i}$.
- **Traps & conventions:** Make sure $s_{P,i}$ is converted from percent to decimal (e.g., $4\% = 0.04$). If a computed $P_i$ comes out negative, that unit is motoring (absorbing power from the other unit).
- **Sanity check:** $P_A + P_B$ must equal $P_{\text{load}}$ exactly, and $f_{\text{sys}}$ must lie below the highest $f_{\text{nl}}$.

## Appendix A. Formula Sheet

### Short-circuit and switchgear ratings
- Per-unit utility source impedance: $Z_{\text{grid,pu}} = \frac{S_{\text{base}}}{S_{\text{sc,grid}}}$
- Base line current: $I_{\text{base}} = \frac{S_{\text{base}}}{\sqrt{3}\,V_L}$ ($\text{A}$)
- Symmetrical 3-phase RMS fault current: $I_{\text{sym}} = \frac{I_{\text{base}}}{Z_{\text{total,pu}}}$ ($\text{A}$), $\;S_{\text{sc}} = \frac{S_{\text{base}}}{Z_{\text{total,pu}}}$ ($\text{MVA}$)
- Peak making current (standard IEC / textbook factor): $I_{\text{making,peak}} = 1.8\sqrt{2}\,I_{\text{sym}} \approx 2.55\,I_{\text{sym}}$ ($\text{A}_{\text{peak}}$)

### Instrument transformers (CTs)
- Secondary fault current: $I_{\text{f,sec}} = \frac{I_{\text{f,pri}}}{\text{CTR}}$ ($\text{A}$)
- Go-and-return lead resistance: $R_{\text{leads}} = 2\,L\,r_{\text{cu}}$ ($\Omega$)
- Required CT secondary excitation voltage: $V_{\text{sec}} = I_{\text{f,sec}}\,(R_{\text{CT}} + R_{\text{leads}} + Z_{\text{relay}})$ ($\text{V}$)
- Multi-ratio CT tap C-rating derating: $C_{\text{tap}} = C_{\text{full}}\left(\frac{N_{\text{tap}}}{N_{\text{full}}}\right)$ ($\text{V}$)

### Protective relaying (`51` and `87`)
- Current multiple (plug setting multiplier): $M = \frac{I_{\text{fault}}}{I_{\text{pickup}}}$ (dimensionless, $M > 1$)
- IEEE C37.112 inverse-time curve: $t = \text{TD}\left(\frac{A}{M^p - 1} + B\right)$ ($\text{s}$)
- IEC 60255-151 inverse-time curve: $t = \text{TMS}\left(\frac{k}{M^\alpha - 1}\right)$ ($\text{s}$)
- Coordination Time Interval: $\text{CTI} = t_{\text{upstream}} - t_{\text{downstream}} \ge \text{CTI}_{\text{req}}$ ($\text{s}$)
- Percentage differential (`87`) trip criterion: $I_{\text{op}} = |\mathbf{I}_1 - \mathbf{I}_2| > \max\!\left(I_{\min},\; k\,\frac{|\mathbf{I}_1| + |\mathbf{I}_2|}{2}\right)$

### Generator synchronization and parallel droop
- Synchronizer close-command lead angle: $\theta_{\text{adv}} = 360^\circ \cdot \Delta f \cdot t_{\text{close}}$ ($\text{deg}$)
- Out-of-phase voltage difference and surge current: $\Delta V = 2V\sin(\Delta\theta/2)$, $\;I_{\text{surge,pu}} = \frac{2\sin(\Delta\theta/2)}{X_d'' + X_{\text{sys}}}$ ($\text{pu}$)
- Percentage governor speed droop: $s_P = \frac{f_{\text{nl}} - f_{\text{fl}}}{f_{\text{rated}}}\times 100\%$
- Governor droop slope and unit power: $s_{p,i} = \frac{P_{\text{rated},i}}{s_{P,i}\,f_{\text{rated}}}$ ($\text{kW/Hz}$), $\;P_i = s_{p,i}(f_{\text{nl},i} - f_{\text{sys}})$ ($\text{kW}$)
- Common isolated bus frequency: $f_{\text{sys}} = \frac{\sum s_{p,i} f_{\text{nl},i} - P_{\text{load}}}{\sum s_{p,i}}$ ($\text{Hz}$)

## Appendix B. Board Traps

1. **Breaking a load with a disconnect switch (`89`):** Disconnect switches have no arc-quenching chamber. Always open `52` first, then `89`; reverse when closing.
2. **Opening an energized CT secondary:** Unlike a VT (which tolerates open circuits and must never be shorted), an open-circuited CT secondary induces lethal kilovolt spikes and destroys the core insulation.
3. **One-way vs. two-way CT lead length:** Control cable runs from the CT to the relay and back; forgetting the factor of $2$ halves $R_{\text{leads}}$ and underestimates CT saturation voltage.
4. **Full-winding C-rating on a lower tap:** A $600:5$ C200 CT wired on its $300:5$ tap drops to C100 while doubling secondary fault current.
5. **Forgetting the $\sqrt{3}$ factor in Delta-connected CTs:** When `87T` CTs on the transformer Wye side are wired in Delta, the current entering the relay coil is $\sqrt{3}\,I_{\text{CT,sec}}$, not $I_{\text{CT,sec}}$.
6. **Mixing IEEE TD and IEC TMS curves:** IEEE C37.112 includes a definite-time floor constant $B$; IEC 60255-151 omits that additive constant.
7. **Infinite-bus fault shortcut when utility MVA is given:** Ignoring $Z_{\text{grid,pu}} = S_{\text{base}}/S_{\text{sc,grid}}$ inflates calculated fault current above the true bus value.
8. **Symmetrical RMS vs. peak making current:** Circuit breaker breaking capacity is stated in RMS symmetrical kA, while making capacity is stated in peak asymmetrical kA ($\approx 2.55\,I_{\text{sym}}$).
9. **AC-powered trip coils:** Substation trip coils must run on a dedicated DC battery ($48\text{ V}$ or $125\text{ V DC}$) because AC bus voltage drops near zero during a bolted fault.
10. **Changing field excitation to shift kW:** On a synchronized alternator, AVR excitation shifts **kVAR** (reactive power), whereas the prime-mover governor shifts **kW** (active power).
11. **Paralleling two unlinked isochronous governors:** Two zero-droop units with no load-sharing communication link will drift until one unit hits overload and the other trips on reverse power (`32`).
12. **Synchronizing slightly slow:** Closing an incoming generator slower than bus frequency causes immediate motoring and a `32` reverse-power trip; always synchronize slightly fast ($+0.03$ to $+0.05\text{ Hz}$).

## Appendix C. Source Index and Figure Specifications

### Authoritative reference mapping

| Reference / Standard | Scope covered | Reading pack section |
|---|---|---|
| IEEE Std C37.20.2 & C37.20.3 | Metal-clad vs. metal-enclosed MV switchgear construction, barriers, drawout shutters | Section 1.2 |
| Glover, Overbye & Sarma, Ch. 7, 10, 12 | Per-unit short-circuit fault analysis, busbar topologies, governor droop & load sharing | Sections 1.1, 1.4, 6.1, 6.2 (Worked Examples 1 & 6) |
| Theraja & Theraja, Vol. III, Ch. 44-49 | Circuit breaker arc extinction (VCB, $\text{SF}_6$, ACB), symmetrical vs. making ratings, instrument transformers | Sections 1.3, 1.4, 2.1 |
| IEEE Std C57.13 & Blackburn & Domin, Ch. 5 | CT equivalent circuit, open-circuit hazard, C100-C800 accuracy classes, burden & tap derating | Sections 2.1, 2.2 (Worked Example 2) |
| IEEE Std C37.2, C37.112, IEC 60255-151, IEEE Std 242 | ANSI device numbers, inverse-time overcurrent equations, CTI grading margins | Sections 3.1, 3.2, 3.3 (Worked Example 3) |
| Blackburn & Domin, Ch. 8-9 & IEEE Std C37.102 | Percentage differential (`87T`), $\Delta$-$Y$ CT compensation, 2nd-harmonic inrush, `67` & `32` relays | Sections 4.1, 4.2, 4.3 (Worked Example 4) |
| NFPA 110, IEEE Std C50.13, IEEE Std 1547 | Emergency Power Supply Systems (Level 1, Type 10), ATS transitions, synchronizing tolerances, lead angle, out-of-phase surge | Sections 5.1, 5.2, 5.3 (Worked Example 5) |
| Philippine Electrical Code (PEC) | Philippine $60\text{ Hz}$ industrial substation voltage tiers ($34.5\text{ kV}$, $13.8\text{ kV}$, $480\text{ V}$, $400/230\text{ V}$) | Section 1.1 |

### Figure inventory (`Images/`)

| Filename | Description | Placement |
|---|---|---|
| `iss-01-substation-single-line.webp` | Secondary-selective (Main-Tie-Main) $13.8\text{ kV}/480\text{ V}$ industrial substation single-line diagram with ANSI protection zones | Section 1.1 |
| `iss-02-ct-saturation-burden.webp` | CT secondary equivalent circuit and C200 vs. C100 log-log excitation curves illustrating Worked Example 2 | Section 2.2 |
| `iss-03-tcc-coordination.webp` | IEC 60255 curve family comparison and Worked Example 3 radial IEEE Very Inverse TCC coordination plot | Section 3.3 |
| `iss-04-differential-87-characteristic.webp` | Transformer `87T` protection zone schematic and dual-slope percentage differential operate/restrain plane (Worked Example 4) | Section 4.2 |
| `iss-05-synchronizing-phasors-ats.webp` | Out-of-phase synchronizing phasor diagram with ANSI 25 window and peak symmetrical surge current curve (Worked Example 5) | Section 5.3 |
| `iss-06-governor-droop-sharing.webp` | House diagram for parallel emergency generator governor droop active power sharing (Worked Example 6) | Section 6.1 |
