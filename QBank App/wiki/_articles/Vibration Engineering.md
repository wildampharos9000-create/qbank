# Vibration Engineering

Everything with mass and springiness has a frequency it naturally wants to shake at, and vibration engineering is the study of that preference: free vibration and the natural frequency, damping's decay, forced vibration and the resonance that amplifies it, and the practical isolation and balancing practice that keeps rotating machines from destroying themselves and disturbing their neighbors. It is simple harmonic motion from the physics course, promoted to a design discipline with its own failure museum.

The subject earned its chair through failures: shafts that inexplicably whirled apart at critical speeds, the Tacoma Narrows bridge famously filmed twisting itself to pieces (1940), and generations of foundations that transmitted every engine pulse into offices above. Lord Rayleigh's energy method (1877) and the mass-spring-damper model gave the field its mathematics; the rotating machinery of the twentieth century gave it a permanent job — every turbine, compressor, and fan on a plant floor now carries written vibration limits, and condition monitoring now reads machine health from the vibration spectrum the way a physician reads a pulse.

Board items are few and formulaic: natural frequency of a mass-spring system, the resonance condition, damping vocabulary, critical speed of shafts, and isolation's frequency-ratio rule — one relation each, all descending from a single mass-spring equation.

## Vibrations

> [!summary]
> One model — mass, spring, damper — generates the whole subject: natural frequency from mass and stiffness, decay from damping, amplification from forcing near resonance, and isolation from forcing well above it.

### Free vibration and natural frequency

A mass $m$ on a spring of stiffness $k$, displaced and released, oscillates at its **natural frequency**:

$$\omega_n = \sqrt{\frac{k}{m}} \quad [\text{rad/s}] \qquad f_n = \frac{1}{2\pi}\sqrt{\frac{k}{m}} \quad [\text{Hz}]$$

— stiffer, faster; heavier, slower; and amplitude does not matter, the defining property of simple harmonic motion. The static-deflection form is the practical variant: if the mass sags $\delta$ under its own weight on the spring,

$$f_n = \frac{1}{2\pi}\sqrt{\frac{g}{\delta}} \approx \frac{15.76}{\sqrt{\delta\,[\text{mm}]}}\ \text{Hz}$$

— measure the sag, know the frequency, no stiffness catalog required. Springs combine exactly as in machine design (parallel add, series add reciprocals), torsional systems mirror the story with $\omega_n = \sqrt{k_t/J}$, and the pendulum's $\sqrt{g/L}$ closes the family.

> [!example] Natural frequency from static deflection
> A fan on isolators settles 6 mm under its own weight:
> $$f_n = \frac{15.76}{\sqrt{6}} = 6.4\ \text{Hz}$$
> One ruler measurement replaces the entire spring calculation — and immediately warns that any excitation near 6.4 Hz (or 386 rpm) is trouble.

### Damping and decay

Real oscillations die out; the **viscous damper** (force proportional to velocity, coefficient $c$) models why. The **damping ratio**

$$\zeta = \frac{c}{c_c}, \qquad c_c = 2\sqrt{km}$$

sorts the behavior met already in control: underdamped ($\zeta < 1$) rings at the slightly lowered damped frequency $\omega_d = \omega_n\sqrt{1 - \zeta^2}$; critical ($\zeta = 1$) returns fastest without overshoot — the door-closer's and gauge-pointer's design point; overdamped creeps. The **logarithmic decrement** $\delta_{log} = \ln\dfrac{x_1}{x_2}$ between successive peaks measures damping from a decay trace — the practical test, since $c$ is never printed on any nameplate and must be inferred from behavior. Structural and Coulomb (friction) damping join viscous at vocabulary depth.

### Forced vibration and resonance

Drive the system at frequency $\omega$ and the steady amplitude follows the **magnification factor** — near unity when driven slowly, peaking violently as $\omega \to \omega_n$ with only damping capping the peak, then falling below unity when driven fast. **Resonance** — forcing at the natural frequency — is the subject's central hazard: amplitudes grow cycle upon cycle until damping, nonlinearity, or fracture finally intervenes. Rotating machinery carries its own excitation in **unbalance** (a rotating force at once-per-rev), which is why the **critical speed** of a shaft — the rpm whose frequency matches the shaft's bending natural frequency — must be passed quickly or avoided: machines are classed stiff (running below first critical) or flexible (running above, hurrying through it at every startup, as large turbines do). **Whirling**, the shaft's bowed rotation at critical, is the same physics named for what it looks like from beside the machine.

> [!example] Critical speed of a shaft
> A rotor's bending natural frequency is 30 Hz. Critical speed:
> $$N_c = 60 f_n = 60 \times 30 = 1800\ \text{rpm}$$
> Running at 1,750 rpm parks the machine practically on its critical — the design answer is to stiffen the shaft (raising $f_n$), lighten the rotor, or change the operating speed; the exam's answer is recognizing that 1,800 was never an accident in the question.

### Multiple degrees of freedom, briefly

Real machines carry more than one mass, and each degree of freedom contributes a natural frequency and a **mode shape** — the pattern the system prefers at that frequency. Two masses on springs give two modes (swaying together, swaying opposed), found from the eigenvalue problem the advanced-mathematics course set up; continuous members — beams, shafts, blades — carry infinitely many, with the first few doing all the practical damage. Rayleigh's method estimates the fundamental from an assumed shape and an energy balance, usually within a few percent — the hand check run before any finite-element modal analysis is trusted. Mode thinking explains the field's otherwise puzzling advice: why stiffening one bearing can worsen a vibration (the mode reshapes), why a probe reads differently along the shaft (nodes and antinodes), and why balancing at one speed may not hold at another (different modes answering different criticals). At recognition depth the exam wants the vocabulary — degrees of freedom counted, modes as shapes, nodes as still points — and the sense that one-mass formulas are the first term of a longer story.

### Isolation, balancing and measurement

**Vibration isolation** exploits the high-frequency side of the resonance curve: mounted on springs soft enough that the forcing frequency exceeds the mount's natural frequency by a factor above $\sqrt{2}$, the machine transmits *less* than it generates — **transmissibility** below one, improving as the ratio grows (practice targets 3 or more). Below $\sqrt{2}$ the mounts amplify instead — the counterintuitive fact the exam loves most here, and the reason "stiffer mounts" is usually the wrong repair. Damping in the mounts, paradoxically, *raises* transmission in the isolation region while taming the pass through resonance at startup — the compromise every isolator embodies, met already in machine foundations.

**Balancing** removes the excitation at its source: static (single-plane) balance for disks, **dynamic (two-plane)** balance for rotors with length, correction masses sized and angularly placed from measured vibration phase and amplitude — the field balancer's trade. Grades and tolerances (ISO 1940) price how much residual unbalance a machine class tolerates. **Measurement and monitoring** close the loop: accelerometers (piezoelectric, the workhorse), velocity pickups and proximity probes (shaft-relative motion in journal-bearing machines), readings in displacement, velocity, or acceleration (velocity in mm/s the general-condition standard, ISO 10816 zones grading severity), and the **frequency spectrum** as diagnosis — once-per-rev signatures pointing to unbalance, twice-per-rev to misalignment, bearing-tone frequencies to specific rolling-element defects, blade-pass to flow. The **vibration absorber** — a small tuned mass-spring hung on the machine, splitting the resonance into two and quieting the original frequency — finishes the toolkit, the same principle inside skyscraper tuned-mass dampers and the two-mass eigenvalue problem of the advanced-mathematics course made into purchasable hardware.

> [!example] Transmissibility above the ratio
> A 1,760 rpm blower (29.3 Hz forcing) sits on the 6-mm-deflection mounts computed above ($f_n = 6.4$ Hz). The frequency ratio is $29.3/6.4 = 4.6$, comfortably past $\sqrt{2}$, and undamped transmissibility follows
> $$TR = \frac{1}{(\omega/\omega_n)^2 - 1} = \frac{1}{4.6^2 - 1} = \frac{1}{20.2} = 0.05$$
> — 95% of the shaking force stays out of the floor. Halve the speed and the ratio falls to 2.3, transmissibility rises to 0.23, and the same mounts do a fifth of the job: isolation is bought in frequency ratio, and the arithmetic shows exactly what a speed change costs.

> [!warning] Isolation is a frequency-ratio verdict
> Soft mounts under a slow machine can amplify rather than isolate: everything turns on $\omega/\omega_n > \sqrt{2}$, not on softness for its own sake. Check the ratio before prescribing mounts — the one computation this small subject insists on, and the distractor pattern in every isolation question.

## Further study

Books, in the order a reviewer would reach for them:

- **Rao, *Mechanical Vibrations*** — the standard text; the first chapters carry this entire course.
- **Thomson, *Theory of Vibration with Applications*** — the classical alternative.
- **Faires, *Design of Machine Elements* (vibration sections)** — the board-adjacent treatment.
- **ISO 10816/1940 condition-monitoring primers** — the severity and balance grades of practice.

Video, for topics that resist reading:

- **The Efficient Engineer (resonance and damping essays)** — the mass-spring-damper animated exactly right.
- **Practical Engineering (Tacoma Narrows and resonance)** — the failures that founded the field.
- **Mobius Institute clips** — vibration analysis and balancing from the condition-monitoring trade.
- **Michel van Biezen (vibrations playlist)** — worked natural-frequency and isolation problems.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
