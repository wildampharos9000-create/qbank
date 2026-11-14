# Control Engineering

Control is engineering's answer to a world that will not hold still: measure what a system is doing, compare it with what it should do, and feed the measured difference back as continuous correction. The course introduces feedback and its vocabulary — open against closed loops, block diagrams and transfer functions, the standard responses of first- and second-order systems, the PID controller that runs most of industry, and the stability question that finally separates a regulator from an oscillator.

The idea is old and the theory young. Watt's flyball governor (1788) closed a loop around engine speed without anyone writing an equation; Maxwell finally analyzed why governors hunted ("On Governors," 1868), founding stability theory in nine pages; and the wartime servomechanism work of the 1940s — Bode's plots, Nyquist's criterion — turned loop tuning from inherited craft into engineering calculation. The plant engineer inherits the result in every temperature controller, VFD, and boiler-drum level loop on the plant floor — hundreds of Maxwell's governors, humming quietly in cabinets.

Board coverage is light and definitional: name the loop type, identify the transfer-function's role, classify the response, match the PID terms to their effects — vocabulary that one honest reading pass secures for good.

## Control systems

> [!summary]
> A closed loop subtracts measurement from setpoint and acts on the error. The transfer function describes each block, first- and second-order responses describe the behavior, PID supplies the action, and stability limits how hard the loop may push.

### Open and closed loops

An **open-loop** system acts without checking results — the toaster, the timed sprinkler: simple, cheap, unconditionally stable, and completely blind to disturbance. A **closed-loop (feedback)** system measures the output and corrects: setpoint in, **error** = setpoint − measurement, controller action on the error, plant response, sensor closing the circle. Feedback buys disturbance rejection and accuracy at the price of components and the new possibility of instability — the fundamental trade the whole subject exists to manage. The block-diagram vocabulary: summing junction, forward path, feedback path, and the canonical closed-loop relation

$$\frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$$

— the forward gain over one-plus-loop-gain, with the denominator $1 + GH = 0$ defining the **characteristic equation** where stability lives.

> [!example] Closed-loop gain in one line
> A unity-feedback loop ($H = 1$) has forward gain $G = 20$ at some operating frequency:
> $$\frac{C}{R} = \frac{G}{1 + G} = \frac{20}{21} = 0.952$$
> The output tracks 95% of the setpoint — and pushing $G$ to 200 lifts tracking to 99.5% while spending the loop's stability margin to buy it. High loop gain is accuracy, purchased on credit from stability: the single sentence that summarizes feedback design, and the arithmetic behind why "just turn up the gain" eventually oscillates.

### Transfer functions and standard responses

The **transfer function** — output over input in Laplace's $s$-domain, zero initial conditions — turns each component into algebra; blocks in series multiply, and the loop formula above assembles them. Two response archetypes cover most hardware. The **first-order system**,

$$G(s) = \frac{K}{\tau s + 1}$$

answers a step with the exponential rise $1 - e^{-t/\tau}$: 63.2% of the change in one **time constant** $\tau$, essentially settled in four to five — the thermometer, the filling tank, the heating room — anything with one energy store and one leak. The **second-order system**,

$$G(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

adds a second energy store — inertia against springiness — and with it the **damping ratio** $\zeta$: underdamped below 1 (overshoot and ringing at the damped frequency), **critically damped** at 1 (fastest approach without overshoot — the classic instrument-pointer design target), overdamped above (sluggish certainty). Step-response vocabulary — rise time, **overshoot**, settling time, steady-state error — grades every loop, and the underdamped overshoot falling purely with $\zeta$ is the fact the exam asks most.

> [!example] Reading a time constant
> A temperature probe in stirred water climbs from 20°C toward 80°C, reading 58°C after 8 seconds. The 63.2% point of a 60-degree span is $20 + 37.9 = 57.9°C$ — so $\tau \approx 8$ s, and the probe needs $4\tau \approx 32$ s for a settled reading. Every "how long until the reading is trustworthy" question is this estimate.

### PID control

The industrial workhorse acts on the error three ways at once:

$$u(t) = K_p\,e(t) + K_i\int e\,dt + K_d\,\frac{de}{dt}$$

- **Proportional** — effort now, proportional to error now: strong and simple, but leaves a standing **offset** (some error must persist to hold output)
- **Integral** — effort accumulating while any error persists: erases the offset, but overdone it winds up during saturation and oscillates on recovery
- **Derivative** — effort against the error's *trend*: anticipates and damps, but amplifies noise

Tuning balances the three (Ziegler-Nichols rules being the classical recipe — ultimate gain and period measured, table applied), and the term-to-effect matching — which action removes offset, which adds anticipation, which can destabilize — is the exam's PID question in all its costumes. Simpler relatives persist where they suffice: on-off control with its deliberate hysteresis (the thermostat's swing), and P-only where offset is tolerable.

### The control hardware chain

Theory rides on hardware, and the loop's physical anatomy supplies its own identification items. The **sensor/transmitter** converts the process variable to a standard signal — the 4-20 mA loop inherited from instrumentation, 4 mA meaning "alive at zero" — and the **controller** (a panel PID module, a PLC block, or a DCS loop) computes the action; the **final control element** is nearly always a **control valve** (globe-bodied, pneumatically stroked through an I/P converter and positioner, chosen linear or equal-percentage by the process's own gain shape) or, increasingly, a **variable-frequency drive** throttling a pump or fan by speed instead of by strangling — the energy argument the fan-law chapters priced. Valve vocabulary earns its recall: fail-open against fail-closed selected by safety consequence on air loss, positioners as the valve's own local feedback loop, cavitation and flashing as the sizing hazards, and rangeability as the turndown the trim can honestly control. Around the single loop, industrial practice stacks structures the exam names at definition depth: **cascade** (a fast inner loop serving a slow outer one — furnace temperature commanding fuel flow), **feedforward** (measured disturbance corrected before it arrives, feedback trimming the remainder), and **ratio** control (one stream slaved proportionally to another — combustion air to fuel). Each is one sentence of purpose, and the sentence is the question.

### Stability and the loop's limits

A loop is **stable** when every root of the characteristic equation sits in the left half of the complex plane — responses that decay rather than grow. Raise the gain and roots migrate; cross the imaginary axis and the loop rings at constant amplitude, beyond it grows: the hunting Maxwell explained on Watt's own governors. The working criteria appear by name: **Routh-Hurwitz** (algebraic sign test on the characteristic polynomial's array), **root locus** (the roots' migration plotted against gain), and the frequency-domain pair — **Bode plots** with their gain and phase **margins** (how much extra gain or phase lag the loop tolerates before instability), and the **Nyquist criterion** encircling the critical point. The exam wants the names attached to their ideas and the physical sense: dead time and lag eat phase margin, which is why the slow, delayed thermal loop tolerates far less gain than the quick flow loop — and why the technician's symptom "it oscillates when I turn it up" is stability theory reporting for duty.

> [!warning] Steady-state error is a designed quantity
> A P-only level controller holding a tank *must* run offset under load — no error, no valve opening. Calling that a malfunction, or expecting integral action's zero offset from a proportional loop, is the subject's standard confusion; the controller does exactly what its terms allow, and the question "which mode is missing" answers most troubleshooting stems.

> [!tip] The plant's loops as flashcards
> Every loop on a plant floor names its own exam item: drum level (integrating process, slow), combustion air (fast, flow), hot-well temperature (dead time from transport). Matching each to first- or second-order behavior and to its natural controller mode converts the subject from abstraction to a walk through the powerhouse.

## Further study

Books, in the order a reviewer would reach for them:

- **Ogata, *Modern Control Engineering*** — the standard text; the first chapters carry this course.
- **Nise, *Control Systems Engineering*** — the friendlier alternative with strong examples.
- **Schaum's *Feedback and Control Systems*** — solved problems at recognition depth.
- **Liptak, *Instrument Engineers' Handbook*** — the industrial-practice reference where loops live.

Video, for topics that resist reading:

- **Brian Douglas (Control System Lectures)** — the clearest control pedagogy on the internet.
- **MATLAB Tech Talks (Control)** — PID and margins with working demonstrations.
- **RealPars** — industrial loops and PID from the plant-floor side.
- **The Efficient Engineer (governor and feedback essays)** — the mechanical origins animated.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
