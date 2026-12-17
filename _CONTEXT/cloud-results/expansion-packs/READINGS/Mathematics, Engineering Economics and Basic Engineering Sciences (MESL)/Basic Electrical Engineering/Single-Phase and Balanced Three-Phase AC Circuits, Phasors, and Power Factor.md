---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electrical Engineering
topic: "Electrical fundamentals & circuits"
subtopic:
  - "AC circuits & phasors"
  - "Resonance & AC network theorems"
  - "AC power, power factor & three-phase systems"
concepts:
  - sinusoidal waveforms, RMS value, average value, form factor and peak factor
  - composite multi-harmonic RMS calculation and phasor representation
  - complex impedance, admittance, conductance and susceptance
  - series and parallel RLC steady-state AC analysis
  - series resonance, quality factor, bandwidth and parallel tank anti-resonance
  - AC Thevenin equivalent and AC Maximum Power Transfer (conjugate vs. magnitude match)
  - instantaneous AC power, complex power, Boucherot's theorem and power triangle
  - shunt-capacitor power factor correction and feeder I^2R loss reduction
  - balanced three-phase Wye and Delta line-phase relations and the 3x power rule
  - three-phase capacitor bank sizing (Delta vs. Wye) and the two-wattmeter method
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. I (23rd ed.), Ch. 11 (pp. 453-496), Ch. 12 (pp. 497-506), Ch. 13 (pp. 507-556), Ch. 14 (pp. 557-598), Ch. 15 (pp. 599-626), Ch. 19 (pp. 665-752)"
  - "Prerequisite packs: [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]], [[Plane and Spherical Trigonometry]], [[Electrical fundamentals & circuits]]"
status: unread
board-subject: MESL
tags:
  - basic-electrical-engineering
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]]"
  - "[[Plane and Spherical Trigonometry]]"
---
# Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor

> [!abstract] Overview
> - **Section 1** establishes sinusoidal waveforms, effective (RMS) and average values, form and peak factors, multi-harmonic RMS summation, and the phasor transform that converts differential equations into complex algebra (Worked Example 1).
> - **Section 2** builds complex impedance and admittance for series, parallel, and series-parallel $RLC$ circuits, linking coil DC/AC tests to branch-current phasor diagrams (Worked Examples 2 and 3).
> - **Section 3** analyzes series resonance, quality factor, selectivity, parallel tank anti-resonance, and AC network theorems culminating in conjugate and magnitude-matched Maximum Power Transfer (Worked Examples 4 and 5).
> - **Section 4** develops instantaneous AC power, complex power, the power triangle, Boucherot's theorem, and shunt-capacitor power factor correction (Worked Example 6).
> - **Section 5** extends AC analysis to balanced three-phase Wye ($Y$) and Delta ($\Delta$) systems, the $3\times$ power rule, three-phase capacitor banks, and Blondel's two-wattmeter method (Worked Examples 7 and 8).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume I: Basic Electrical Engineering* (S. Chand, 23rd ed.), cited by chapter and book page as *(Theraja Ch. n, p. x)*. This pack builds directly on [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]], [[Plane and Spherical Trigonometry]], and [[Electrical fundamentals & circuits]].

**How to read this pack.** Sections 1 and 2 replace time-domain calculus with phasor algebra so that every DC theorem you already know carries over to steady-state AC. Section 3 examines frequency-dependent resonance and maximum power transfer. Section 4 introduces real, reactive, and apparent power alongside capacitor sizing. Section 5 generalizes the entire framework to balanced three-phase power distribution and two-wattmeter measurements. Work through the eight examples in order because the three-phase motor and wattmeter calculations in Section 5 rely directly on the complex-power conventions set in Section 4.

**Assumed background.** Kirchhoff's laws, mesh and nodal analysis, Thevenin/Norton equivalents, Star-Delta ($Y$-$\Delta$) transformations, and capacitor/inductor $v$-$i$ relations from [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]]; sinusoidal functions, phase shifts, and triangle identities from [[Plane and Spherical Trigonometry]]; and basic circuit units from [[Electrical fundamentals & circuits]].

---

## 1. Sinusoidal waveforms, average and RMS values, and phasor representation

Direct current holds a constant value once transients decay, so a single real number specifies a DC voltage or current. Alternating current reverses direction periodically, driven by rotating synchronous generators whose coils cut a sinusoidal magnetic flux distribution. A pure sinusoid is uniquely shaped by three physical parameters: its peak amplitude, its angular frequency, and its phase shift relative to a chosen time origin. *(Theraja Ch. 11, pp. 453-458)*

> [!tip] Quick fact
> - **Sinusoidal standard form:** $v(t) = V_m \sin(\omega t + \phi)$ where $\omega = 2\pi f = 2\pi / T$ in $\text{rad/s}$, $f$ is frequency in $\text{Hz}$, and $T$ is period in $\text{s}$.
> - **RMS (effective) value of a sine wave:** $V_{\text{rms}} = V_m / \sqrt{2} \approx 0.7071\,V_m$. Every standard AC voltmeter, nameplate rating, and phasor in power engineering reports RMS unless labeled "peak" or "max."
> - **Leading vs. lagging:** When two sinusoids of the same frequency are written as $\sin(\omega t + \phi_1)$ and $\sin(\omega t + \phi_2)$, the one with the larger algebraically positive phase angle reaches its peak earlier in time and therefore **leads** the other.

### Instantaneous, average, and RMS values

Over one full cycle, a symmetric sine wave has equal positive and negative areas, so its full-cycle average is zero. To compare alternating waveforms against DC on an equal footing, engineers define two summary numbers.

1. **Half-cycle average value ($V_{\text{avg}}$ or $I_{\text{avg}}$):** The arithmetic mean over one positive half-cycle ($0$ to $\pi$), which governs electrolytic charge transfer and rectified DC outputs:
$$V_{\text{avg}} = \frac{1}{\pi} \int_0^\pi V_m \sin(\omega t)\,d(\omega t) = \frac{2 V_m}{\pi} \approx 0.6366\,V_m$$
2. **Root-Mean-Square (RMS) or effective value ($V_{\text{rms}}$ or $I_{\text{rms}}$):** The steady DC current that produces the same average heat in a resistor $R$ over one period $T$. Equating average power $\frac{1}{T}\int_0^T i(t)^2 R\,dt = I_{\text{rms}}^2 R$ gives:
$$I_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T i(t)^2\,dt}$$
For a pure sinusoid $i(t) = I_m \sin(\omega t)$, using $\sin^2\alpha = \frac{1}{2}(1 - \cos 2\alpha)$ from [[Plane and Spherical Trigonometry]] yields $I_{\text{rms}} = I_m / \sqrt{2}$. *(Theraja Ch. 11, pp. 460-465)*

Two dimensionless ratios characterize waveform shape: the **form factor** $K_f = V_{\text{rms}} / V_{\text{avg}}$ (used to convert average-responding meter readings to RMS) and the **peak (crest) factor** $K_p = V_m / V_{\text{rms}}$ (used to size dielectric insulation against peak voltage stress).

| Waveform (amplitude $V_m$) | $V_{\text{rms}}$ | $V_{\text{avg}}$ | Form factor $K_f = V_{\text{rms}}/V_{\text{avg}}$ | Peak factor $K_p = V_m/V_{\text{rms}}$ |
| :--- | :---: | :---: | :---: | :---: |
| Pure sine wave (half-cycle avg) | $V_m/\sqrt{2} \approx 0.707\,V_m$ | $2V_m/\pi \approx 0.637\,V_m$ | $\pi/(2\sqrt{2}) \approx 1.111$ | $\sqrt{2} \approx 1.414$ |
| Full-wave rectified sine | $V_m/\sqrt{2} \approx 0.707\,V_m$ | $2V_m/\pi \approx 0.637\,V_m$ | $1.111$ | $1.414$ |
| Half-wave rectified sine | $V_m/2 = 0.500\,V_m$ | $V_m/\pi \approx 0.318\,V_m$ | $\pi/2 \approx 1.571$ | $2.000$ |
| Symmetric square wave | $V_m$ | $V_m$ | $1.000$ | $1.000$ |
| Triangular / sawtooth wave | $V_m/\sqrt{3} \approx 0.577\,V_m$ | $V_m/2 = 0.500\,V_m$ | $2/\sqrt{3} \approx 1.155$ | $\sqrt{3} \approx 1.732$ |

### RMS value of composite and non-sinusoidal waveforms

Non-linear loads such as rectifiers and variable-frequency drives draw currents made of a DC offset plus integer harmonics. Because sinusoids of different integer frequencies are orthogonal over a fundamental period (their cross-product integrates to zero), the total RMS value is the square root of the sum of the squared RMS values of each independent frequency component:
$$I_{\text{rms}} = \sqrt{I_{\text{DC}}^2 + I_{1,\text{rms}}^2 + I_{2,\text{rms}}^2 + \dots} = \sqrt{I_{\text{DC}}^2 + \frac{I_{m1}^2 + I_{m2}^2 + \dots}{2}}$$
Notice that the DC term $I_{\text{DC}}^2$ is **not** divided by $2$, whereas every sinusoidal peak amplitude $I_{mk}^2$ is divided by $2$ to convert peak to RMS. *(Theraja Ch. 11, pp. 466-467)*

### Phasors and complex-number algebra

Adding two phase-shifted sinusoids in the time domain requires tedious trigonometric expansions, and solving an $RLC$ loop requires second-order differential equations. The **phasor transform** removes time $t$ from steady-state single-frequency calculations by mapping each sinusoid onto a stationary complex vector in the complex plane (imagined as rotating counterclockwise at angular speed $\omega$ and frozen at $t = 0$).

> [!info] Definition: RMS Phasor and Euler's Relation
> Using Euler's identity $e^{j\theta} = \cos\theta + j\sin\theta$ (where $j = \sqrt{-1}$ so it is not confused with current $i$), a sinusoidal voltage $v(t) = \sqrt{2}\,V\sin(\omega t + \phi)$ is represented by the RMS phasor:
> $$\mathbf{V} = V\angle\phi = V e^{j\phi} = V\cos\phi + j V\sin\phi$$
> Because all voltages and currents in a linear single-frequency circuit rotate at the same $\omega$, the factor $e^{j\omega t}$ cancels out of every KVL and KCL equation.

Two practical arithmetic rules govern all phasor calculations *(Theraja Ch. 12, pp. 497-504)*:
- **Addition and subtraction:** Convert to rectangular form $a + jb$, then add or subtract real parts and imaginary parts separately.
- **Multiplication and division:** Keep in polar form $r\angle\theta$, multiply or divide the magnitudes, and add or subtract the angles:
$$(r_1\angle\theta_1)(r_2\angle\theta_2) = (r_1 r_2)\angle(\theta_1 + \theta_2), \qquad \frac{r_1\angle\theta_1}{r_2\angle\theta_2} = \left(\frac{r_1}{r_2}\right)\angle(\theta_1 - \theta_2)$$
- **Phase-operator shortcut:** Multiplying a phasor by $+j = 1\angle +90^\circ$ rotates it $90^\circ$ counterclockwise (leading); multiplying by $-j = 1\angle -90^\circ$ rotates it $90^\circ$ clockwise (lagging).

![[ac-3ph-01-sinusoids-phasor-diagram.webp|480]]
*Figure 1.1: (a) Time-domain waveforms for Worked Example 1(a), showing current $i(t)$ crossing zero $30^\circ$ earlier than voltage $v(t)$ (capacitive leading load). (b) Corresponding RMS phasor diagram with $\mathbf{V} = 100\angle -120^\circ\text{ V}$ and $\mathbf{I} = 5\angle -90^\circ\text{ A}$ rotating counterclockwise at $\omega$.*

> [!example] Worked Example 1: Sinusoidal Phasors, Impedance, and Multi-Harmonic RMS
> *(Theraja Ch. 13, Ex. 13.2, p. 512; Ch. 11, Ex. 11.7, p. 466)*
>
> **(a)** The voltage across and current through a single-phase circuit are $v(t) = 141.4\sin(314t - 2\pi/3)\text{ V}$ and $i(t) = 7.07\sin(314t - \pi/2)\text{ A}$. Find (i) the RMS phasors $\mathbf{V}$ and $\mathbf{I}$, (ii) the complex impedance $\mathbf{Z}$ and circuit character, (iii) the power factor and active power, and (iv) the instantaneous power at $t = 0$.
> **(b)** A distorted feeder voltage is $v(t) = 200\sin\omega t + 100\sin 3\omega t + 50\sin 5\omega t\text{ V}$. Find its RMS value.
>
> **Solution (a):**
> 1. Convert peak amplitudes and radian phase angles to RMS phasors (noting $2\pi/3\text{ rad} = 120^\circ$ and $\pi/2\text{ rad} = 90^\circ$):
>    $$V_{\text{rms}} = \frac{141.4\text{ V}}{\sqrt{2}} = 99.98\text{ V} \approx 100.0\text{ V}, \qquad \mathbf{V} = 99.98\angle -120^\circ\text{ V}$$
>    $$I_{\text{rms}} = \frac{7.07\text{ A}}{\sqrt{2}} = 4.999\text{ A} \approx 5.00\text{ A}, \qquad \mathbf{I} = 4.999\angle -90^\circ\text{ A}$$
> 2. Compute complex impedance by polar division:
>    $$\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}} = \frac{99.98\angle -120^\circ\text{ V}}{4.999\angle -90^\circ\text{ A}} = 20.00\angle -30^\circ\ \Omega$$
>    $$\mathbf{Z} = 20.00\cos(-30^\circ) + j\,20.00\sin(-30^\circ) = 17.32 - j10.00\ \Omega$$
>    Because the reactive part is negative ($-j10.00\ \Omega$), current leads voltage by $30^\circ$, so the load is **capacitive** (equivalent to $R = 17.32\ \Omega$ in series with $X_C = 10.00\ \Omega$).
> 3. Power factor and active power:
>    $$\text{PF} = \cos(-30^\circ) = 0.8660\text{ leading}$$
>    $$P = V_{\text{rms}} I_{\text{rms}} \cos\theta = (99.98\text{ V})(4.999\text{ A})(0.8660) = 432.9\text{ W}$$
>    *(Using the rounded values $100\text{ V}$ and $5\text{ A}$ gives $433.0\text{ W}$.)*
> 4. Instantaneous power at $t = 0$:
>    $$v(0) = 141.4\sin(-120^\circ) = -122.46\text{ V}$$
>    $$i(0) = 7.07\sin(-90^\circ) = -7.07\text{ A}$$
>    $$p(0) = v(0)\,i(0) = (-122.46\text{ V})(-7.07\text{ A}) = 865.8\text{ W}$$
>
> **Solution (b):**
> The three terms have distinct integer frequencies ($\omega, 3\omega, 5\omega$), so their squared RMS values add directly:
> $$V_{\text{rms}} = \sqrt{\frac{(200\text{ V})^2 + (100\text{ V})^2 + (50\text{ V})^2}{2}} = \sqrt{\frac{40{,}000 + 10{,}000 + 2{,}500}{2}\text{ V}^2} = \sqrt{26{,}250\text{ V}^2} = 162.0\text{ V}$$
>
> > [!success] Answer
> > **(a)** $\mathbf{V} = 100.0\angle -120^\circ\text{ V}$, $\mathbf{I} = 5.00\angle -90^\circ\text{ A}$; $\mathbf{Z} = 20.00\angle -30^\circ\ \Omega = 17.32 - j10.00\ \Omega$ (capacitive); $\text{PF} = 0.8660\text{ leading}$, $P = 432.9\text{ W}$; $p(0) = 865.8\text{ W}$.
> > **(b)** $V_{\text{rms}} = 162.0\text{ V}$.

---

## 2. Complex impedance, admittance, and series-parallel AC circuits

In the time domain, an inductor's voltage is proportional to the derivative of current ($v = L\,di/dt$), and a capacitor's current is proportional to the derivative of voltage ($i = C\,dv/dt$), as derived in [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]]. Differentiating a sinusoid $e^{j\omega t}$ simply multiplies it by $j\omega$. That single property converts every inductor and capacitor into an algebraic complex resistance called **impedance**. *(Theraja Ch. 13, pp. 507-516)*

> [!tip] Quick fact
> - **Pure resistor ($R$):** $\mathbf{Z}_R = R\angle 0^\circ$. Current and voltage are **in phase** ($\theta = 0^\circ$).
> - **Pure inductor ($L$):** $\mathbf{Z}_L = j\omega L = j X_L = X_L\angle +90^\circ$, where $X_L = 2\pi f L$. Current **lags** voltage by $90^\circ$ ("ELI").
> - **Pure capacitor ($C$):** $\mathbf{Z}_C = \frac{1}{j\omega C} = -j X_C = X_C\angle -90^\circ$, where $X_C = \frac{1}{2\pi f C}$. Current **leads** voltage by $90^\circ$ ("ICE").

### Series RLC impedance and voltage triangles

In a series $RLC$ circuit, the same current phasor $\mathbf{I}$ flows through all three elements. Applying KVL in phasor form gives:
$$\mathbf{V} = \mathbf{V}_R + \mathbf{V}_L + \mathbf{V}_C = \mathbf{I}\left(R + j X_L - j X_C\right) = \mathbf{I}\,\mathbf{Z}$$
The total complex impedance is $\mathbf{Z} = R + j(X_L - X_C) = R + jX$, with magnitude and phase angle:
$$Z = |\mathbf{Z}| = \sqrt{R^2 + (X_L - X_C)^2}, \qquad \theta = \tan^{-1}\!\left(\frac{X_L - X_C}{R}\right)$$
Because $\mathbf{V}_L$ and $\mathbf{V}_C$ point in exact opposite directions ($+90^\circ$ and $-90^\circ$ relative to $\mathbf{I}$), the total voltage magnitude is $V = \sqrt{V_R^2 + (V_L - V_C)^2}$, never the arithmetic sum $V_R + V_L + V_C$. In a series $RLC$ circuit, $V_L$ and $V_C$ can each exceed the supply voltage $V$ when $X_L$ and $X_C$ nearly cancel.

### Admittance, conductance, and susceptance for parallel circuits

When branches sit in parallel across a common voltage $\mathbf{V}$, adding reciprocal impedances $\frac{1}{\mathbf{Z}_1} + \frac{1}{\mathbf{Z}_2}$ becomes awkward in rectangular form. Defining **complex admittance** $\mathbf{Y} = 1/\mathbf{Z}$ (in siemens, $\text{S}$) turns parallel combination into direct addition: $\mathbf{Y}_{\text{eq}} = \mathbf{Y}_1 + \mathbf{Y}_2 + \dots$ and $\mathbf{I} = \mathbf{V}\mathbf{Y}_{\text{eq}}$. *(Theraja Ch. 14, pp. 557-562)*

Rationalizing the reciprocal of $\mathbf{Z} = R + jX$ gives the exact rectangular components of admittance:
$$\mathbf{Y} = \frac{1}{R + jX} = \frac{R - jX}{R^2 + X^2} = G + jB$$
where:
- **Conductance** $G = \frac{R}{R^2 + X^2} = \frac{R}{Z^2}$ (always positive; note $G \neq 1/R$ unless $X = 0$).
- **Susceptance** $B = \frac{-X}{R^2 + X^2} = \frac{-X}{Z^2}$ (inductive branches have $X > 0 \implies B < 0$; capacitive branches have $X < 0 \implies B > 0$).

For two parallel branches fed by a total current $\mathbf{I}$, the phasor current divider holds identically to the DC rule:
$$\mathbf{I}_1 = \mathbf{I}\frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2} = \mathbf{I}\frac{\mathbf{Y}_1}{\mathbf{Y}_1 + \mathbf{Y}_2}$$

![[ac-3ph-02-impedance-admittance-triangles.webp|480]]
*Figure 2.1: (a) Complex impedance triangles for the inductive branch $\mathbf{Z}_1 = 10 + j15\ \Omega$ and capacitive branch $\mathbf{Z}_2 = 6 - j8\ \Omega$ of Worked Example 3. (b) Parallel branch current phasors summing to $\mathbf{I} = 15\angle 0^\circ\text{ A}$ while the common terminal voltage lags $\mathbf{I}$ by $20.45^\circ$.*

> [!example] Worked Example 2: Separating Coil Resistance and Inductance via DC and AC Tests
> *(Theraja Ch. 13, Ex. 13.3, p. 512)*
>
> A coil draws $9\text{ A}$ from a $4.5\text{ V}$ DC supply. When connected to a $24\text{ V}$, $25\text{ Hz}$ AC supply, it again draws $9\text{ A}$. Calculate (a) the resistance $R$ and inductance $L$ of the coil, and (b) the current, power factor, and power absorbed when the coil is connected to a $50\text{ V}$, $50\text{ Hz}$ supply.
>
> **Solution:**
> 1. **DC test ($f = 0 \implies X_L = 0$):** Only winding resistance opposes steady DC current:
>    $$R = \frac{V_{\text{DC}}}{I_{\text{DC}}} = \frac{4.5\text{ V}}{9\text{ A}} = 0.500\ \Omega$$
> 2. **AC test at $25\text{ Hz}$:** Find impedance, then isolate $X_{L,25}$ and $L$:
>    $$Z_{25} = \frac{V_{25}}{I_{25}} = \frac{24\text{ V}}{9\text{ A}} = 2.667\ \Omega$$
>    $$X_{L,25} = \sqrt{Z_{25}^2 - R^2} = \sqrt{(2.667\ \Omega)^2 - (0.500\ \Omega)^2} = 2.619\ \Omega$$
>    $$L = \frac{X_{L,25}}{2\pi f_{25}} = \frac{2.619\ \Omega}{2\pi(25\text{ Hz})} = 0.01668\text{ H} = 16.68\text{ mH}$$
> 3. **Operation at $50\text{ V}$, $50\text{ Hz}$:** Doubling frequency doubles inductive reactance while $R$ stays constant:
>    $$X_{L,50} = 2\pi(50\text{ Hz})(0.01668\text{ H}) = 5.239\ \Omega$$
>    $$Z_{50} = \sqrt{R^2 + X_{L,50}^2} = \sqrt{(0.500\ \Omega)^2 + (5.239\ \Omega)^2} = 5.263\ \Omega$$
>    $$I_{50} = \frac{V_{50}}{Z_{50}} = \frac{50\text{ V}}{5.263\ \Omega} = 9.50\text{ A}$$
>    $$\text{PF} = \frac{R}{Z_{50}} = \frac{0.500\ \Omega}{5.263\ \Omega} = 0.0950\text{ lagging} \quad (\theta = 84.55^\circ)$$
>    $$P = I_{50}^2 R = (9.50\text{ A})^2(0.500\ \Omega) = 45.14\text{ W}$$
>
> > [!success] Answer
> > **(a)** $R = 0.500\ \Omega$, $L = 16.68\text{ mH}$.
> > **(b)** $I_{50} = 9.50\text{ A}$, $\text{PF} = 0.0950\text{ lagging}$, $P = 45.14\text{ W}$.

> [!example] Worked Example 3: Parallel AC Circuit by the Admittance Method
> *(Theraja Ch. 14, Ex. 14.1, p. 561)*[^ex14-1]
>
> Two impedances $\mathbf{Z}_1 = 10 + j15\ \Omega$ and $\mathbf{Z}_2 = 6 - j8\ \Omega$ are connected in parallel across an AC supply delivering a total current of $15\text{ A}$. Taking total current as the reference phasor ($\mathbf{I} = 15\angle 0^\circ\text{ A}$), find (a) the branch admittances and combined impedance, (b) the supply voltage $\mathbf{V}$, (c) each branch current and power, and (d) the combined power factor and total active power.
>
> **Solution:**
> 1. **Branch admittances:**
>    $$Z_1^2 = (10\ \Omega)^2 + (15\ \Omega)^2 = 325\ \Omega^2 \implies \mathbf{Y}_1 = \frac{10 - j15}{325} = 0.03077 - j0.04615\text{ S}$$
>    $$Z_2^2 = (6\ \Omega)^2 + (-8\ \Omega)^2 = 100\ \Omega^2 \implies \mathbf{Y}_2 = \frac{6 + j8}{100} = 0.06000 + j0.08000\text{ S}$$
> 2. **Total admittance and equivalent impedance:**
>    $$\mathbf{Y}_{\text{eq}} = \mathbf{Y}_1 + \mathbf{Y}_2 = (0.03077 + 0.06000) + j(-0.04615 + 0.08000) = 0.09077 + j0.03385\text{ S}$$
>    $$\mathbf{Y}_{\text{eq}} = \sqrt{0.09077^2 + 0.03385^2}\angle\tan^{-1}\!\left(\frac{0.03385}{0.09077}\right) = 0.09687\angle +20.45^\circ\text{ S}$$
>    $$\mathbf{Z}_{\text{eq}} = \frac{1}{\mathbf{Y}_{\text{eq}}} = 10.323\angle -20.45^\circ\ \Omega = 9.672 - j3.607\ \Omega$$
> 3. **Supply voltage:**
>    $$\mathbf{V} = \mathbf{I}\,\mathbf{Z}_{\text{eq}} = (15\angle 0^\circ\text{ A})(10.323\angle -20.45^\circ\ \Omega) = 154.84\angle -20.45^\circ\text{ V}$$
> 4. **Branch currents and active powers** (using $\mathbf{Z}_1 = 18.028\angle +56.31^\circ\ \Omega$ and $\mathbf{Z}_2 = 10.00\angle -53.13^\circ\ \Omega$):
>    $$\mathbf{I}_1 = \frac{\mathbf{V}}{\mathbf{Z}_1} = \frac{154.84\angle -20.45^\circ\text{ V}}{18.028\angle +56.31^\circ\ \Omega} = 8.59\angle -76.76^\circ\text{ A}$$
>    $$P_1 = I_1^2 R_1 = (8.59\text{ A})^2(10\ \Omega) = 737.7\text{ W}$$
>    $$\mathbf{I}_2 = \frac{\mathbf{V}}{\mathbf{Z}_2} = \frac{154.84\angle -20.45^\circ\text{ V}}{10.00\angle -53.13^\circ\ \Omega} = 15.48\angle +32.68^\circ\text{ A}$$
>    $$P_2 = I_2^2 R_2 = (15.48\text{ A})^2(6\ \Omega) = 1438.5\text{ W}$$
> 5. **Combined power factor and total active power:**
>    Because $\mathbf{I}$ leads $\mathbf{V}$ by $20.45^\circ$ (net capacitive susceptance $+j0.03385\text{ S}$):
>    $$\text{PF} = \cos(20.45^\circ) = 0.9370\text{ leading}$$
>    $$P_{\text{tot}} = P_1 + P_2 = 737.7\text{ W} + 1438.5\text{ W} = 2176.2\text{ W}$$
>    *Check:* $V I \cos\theta = (154.84\text{ V})(15\text{ A})(0.9370) = 2176.2\text{ W}$ (exact match).
>
> > [!success] Answer
> > **(a)** $\mathbf{Y}_{\text{eq}} = 0.09687\angle +20.45^\circ\text{ S}$, $\mathbf{Z}_{\text{eq}} = 9.672 - j3.607\ \Omega$.
> > **(b)** $\mathbf{V} = 154.84\angle -20.45^\circ\text{ V}$.
> > **(c)** $\mathbf{I}_1 = 8.59\angle -76.76^\circ\text{ A}$ ($P_1 = 737.7\text{ W}$); $\mathbf{I}_2 = 15.48\angle +32.68^\circ\text{ A}$ ($P_2 = 1438.5\text{ W}$).
> > **(d)** $\text{PF} = 0.9370\text{ leading}$, $P_{\text{tot}} = 2176.2\text{ W}$.

---

## 3. AC resonance, quality factor, and AC network theorems

Inductive reactance grows linearly with frequency ($X_L = \omega L$) while capacitive reactance falls inversely with frequency ($X_C = 1/(\omega C)$). At one specific frequency, their opposing reactive effects cancel completely. At that frequency, the entire energy exchange occurs internally between the inductor's magnetic field and the capacitor's electric field, so the external source sees a purely resistive load at unity power factor. *(Theraja Ch. 13, pp. 537-549; Ch. 14, pp. 585-592)*

> [!tip] Quick fact
> - **Series resonance (acceptor circuit):** Impedance is **minimum** ($Z_{\min} = R$), current is **maximum** ($I_0 = V/R$), and $V_{L0} = V_{C0} = Q_0 V$ can far exceed the supply voltage.
> - **Parallel tank resonance (rejector circuit):** Impedance is **maximum** ($Z_D = L/(CR)$), line current is **minimum** ($I_{\min} = V/Z_D$), and branch currents $I_L \approx I_C \approx Q_0 I_{\min}$ circulate internally.
> - **AC Maximum Power Transfer:** When both $R_L$ and $X_L$ can be chosen freely, set $\mathbf{Z}_L = \mathbf{Z}_{\text{th}}^*$ (conjugate match). When only magnitude $|\mathbf{Z}_L|$ can vary at a fixed load angle (such as a pure resistor $R_L$), set $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}|$.

### Series RLC resonance, quality factor, and bandwidth

Setting the net reactance $X_L - X_C = 0$ gives the series resonant frequency:
$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}$$
The **quality factor** $Q_0$ measures the ratio of reactive energy stored per cycle to energy dissipated in $R$, which equals the voltage magnification factor at resonance:
$$Q_0 = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 C R} = \frac{1}{R}\sqrt{\frac{L}{C}}, \qquad V_{L0} = V_{C0} = Q_0 V$$
Moving away from $f_0$, current drops. The two **half-power (cutoff or $-3\text{ dB}$) frequencies** $f_1$ and $f_2$ occur where power drops to half its resonant peak, which means $I = I_0/\sqrt{2} = 0.7071\,I_0$ and $|X_L - X_C| = R$. Solving that quadratic yields the exact **bandwidth**:
$$BW = f_2 - f_1 = \frac{R}{2\pi L} = \frac{f_0}{Q_0}, \qquad \Delta\omega = \omega_2 - \omega_1 = \frac{R}{L}$$
The exact geometric relation is $f_0 = \sqrt{f_1 f_2}$. For high-selectivity circuits ($Q_0 \ge 10$), the response curve is nearly symmetric around $f_0$, so $f_1 \approx f_0 - BW/2$ and $f_2 \approx f_0 + BW/2$.

### Practical parallel tank resonance (anti-resonance)

A real coil with winding resistance $R$ and inductance $L$ placed in parallel with a capacitor $C$ reaches unity power factor when the total susceptance vanishes:
$$B_{\text{tot}} = \omega C - \frac{\omega L}{R^2 + \omega^2 L^2} = 0 \implies f_r = \frac{1}{2\pi}\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$$
If $R \ge \sqrt{L/C}$, the radicand is zero or negative and parallel resonance cannot occur. When resonance does occur, the remaining purely real admittance is $G = \frac{R}{R^2 + \omega_r^2 L^2} = \frac{CR}{L}$, giving the purely resistive **dynamic impedance**:
$$Z_D = \frac{L}{CR}, \qquad I_{\min} = \frac{V}{Z_D}$$
Note that for a lossy tank coil, the frequency of unity power factor ($f_r$) sits slightly below the frequency of absolute maximum $|Z(f)|$ and below the ideal lossless frequency $f_0 = 1/(2\pi\sqrt{LC})$, as shown in Figure 3.1(b).

![[ac-3ph-03-rlc-resonance-selectivity.webp|480]]
*Figure 3.1: (a) Normalized current curves for series $RLC$ resonance showing how higher $Q_0$ narrows the $-3\text{ dB}$ bandwidth (Worked Example 4a: $Q_0 = 100$, $BW = 1.59\text{ kHz}$). (b) Input impedance magnitude $|Z(f)|$ of the practical parallel tank circuit in Worked Example 4(b) with the unity-PF point at $f_r = 31.83\text{ Hz}$ and $Z_D = 100\ \Omega$.*

### AC network theorems and Maximum Power Transfer

Every linear DC theorem from [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]] extends directly to steady-state single-frequency AC circuits by replacing $R$ with $\mathbf{Z}$ and scalar $V, I$ with RMS phasors $\mathbf{V}, \mathbf{I}$ *(Theraja Ch. 15, pp. 599-625)*:
- **Mesh and Nodal analysis:** Identical matrix structure using complex impedances $\mathbf{Z}$ or admittances $\mathbf{Y}$.
- **Superposition:** Turn off independent sources one at a time (short voltage sources, open current sources). If two sources operate at **different frequencies**, compute impedances separately at each frequency, find the time-domain currents, and combine RMS values via the orthogonal square-root sum from Section 1 (never add phasors of different frequencies).
- **AC Thevenin and Norton equivalents:** Any linear single-frequency two-terminal network reduces to an open-circuit phasor voltage $\mathbf{V}_{\text{th}}$ in series with $\mathbf{Z}_{\text{th}} = R_{\text{th}} + j X_{\text{th}}$.

For a load $\mathbf{Z}_L = R_L + j X_L$ connected to an AC Thevenin source $(\mathbf{V}_{\text{th}}, \mathbf{Z}_{\text{th}})$, the active power delivered to the load is:
$$P_L = I^2 R_L = \frac{|V_{\text{th}}|^2 R_L}{(R_{\text{th}} + R_L)^2 + (X_{\text{th}} + X_L)^2}$$
Maximizing $P_L$ depends on which parameters of $\mathbf{Z}_L$ are adjustable:
1. **Unconstrained complex load ($\mathbf{Z}_L$ fully adjustable):** First set $X_L = -X_{\text{th}}$ to cancel total reactance, then set $R_L = R_{\text{th}}$. Thus $\mathbf{Z}_L = \mathbf{Z}_{\text{th}}^* = R_{\text{th}} - j X_{\text{th}}$ (conjugate match), giving $P_{\max} = \frac{|V_{\text{th}}|^2}{4 R_{\text{th}}}$ at $50\%$ efficiency.
2. **Fixed load power factor ($\mathbf{Z}_L = Z_L\angle\phi_L$ with fixed $\phi_L$, including pure resistance $\phi_L = 0^\circ$):** Differentiating $P_L$ with respect to $Z_L$ yields the magnitude-match condition $Z_L = |\mathbf{Z}_{\text{th}}| = \sqrt{R_{\text{th}}^2 + X_{\text{th}}^2}$.

> [!example] Worked Example 4: Series Resonance Selectivity and Parallel Tank Anti-Resonance
> *(Theraja Ch. 13, Ex. 13.58, p. 547; Ch. 14, pp. 588-591)*[^ex13-58]
>
> **(a)** A series $RLC$ circuit with $R = 1000\ \Omega$, $L = 100\text{ mH}$, and $C = 10\text{ pF}$ is connected across a $100\text{ V}$ variable-frequency supply. Find $f_0$, $Q_0$, the capacitor voltage at resonance, the bandwidth $BW$, and the half-power frequencies $f_1, f_2$ (and $\omega_1, \omega_2$).
> **(b)** A coil of $R = 20\ \Omega$ and $L = 0.2\text{ H}$ is connected in parallel with a $100\ \mu\text{F}$ capacitor across a $230\text{ V}$ supply. Find the unity-PF resonant frequency $f_r$, the dynamic impedance $Z_D$, and the supply current at resonance.
>
> **Solution (a):**
> 1. Resonant angular frequency and frequency:
>    $$\omega_0 = \frac{1}{\sqrt{(0.100\text{ H})(10 \times 10^{-12}\text{ F})}} = \frac{1}{\sqrt{10^{-12}\text{ s}^2}} = 1.000 \times 10^6\text{ rad/s} = 1000.0\text{ krad/s}$$
>    $$f_0 = \frac{\omega_0}{2\pi} = \frac{1.000 \times 10^6\text{ rad/s}}{2\pi} = 159.15\text{ kHz}$$
> 2. Quality factor, resonant current, and capacitor voltage magnification:
>    $$Q_0 = \frac{\omega_0 L}{R} = \frac{(1.000 \times 10^6\text{ rad/s})(0.100\text{ H})}{1000\ \Omega} = 100$$
>    $$I_0 = \frac{V}{R} = \frac{100\text{ V}}{1000\ \Omega} = 0.100\text{ A} = 100\text{ mA}$$
>    $$V_{C0} = Q_0 V = (100)(100\text{ V}) = 10{,}000\text{ V} = 10.0\text{ kV}$$
> 3. Bandwidth and half-power frequencies (since $Q_0 = 100 \gg 10$, exact and symmetric formulas agree to four figures):
>    $$\Delta\omega = \frac{R}{L} = \frac{1000\ \Omega}{0.100\text{ H}} = 10.00 \times 10^3\text{ rad/s} = 10.00\text{ krad/s}$$
>    $$BW = \frac{f_0}{Q_0} = \frac{159.15\text{ kHz}}{100} = 1.592\text{ kHz}$$
>    $$\omega_1 = \omega_0 - \frac{\Delta\omega}{2} = 1000.0 - 5.0 = 995.0\text{ krad/s}, \qquad \omega_2 = 1000.0 + 5.0 = 1005.0\text{ krad/s}$$
>    $$f_1 = \frac{995.0\text{ krad/s}}{2\pi} = 158.36\text{ kHz}, \qquad f_2 = \frac{1005.0\text{ krad/s}}{2\pi} = 159.95\text{ kHz}$$
>
> **Solution (b):**
> 1. Parallel unity-PF resonant frequency:
>    $$f_r = \frac{1}{2\pi}\sqrt{\frac{1}{(0.2\text{ H})(100 \times 10^{-6}\text{ F})} - \frac{(20\ \Omega)^2}{(0.2\text{ H})^2}} = \frac{1}{2\pi}\sqrt{50{,}000 - 10{,}000} = \frac{200}{2\pi} = 31.83\text{ Hz}$$
>    *(Notice how coil resistance pulls $f_r = 31.83\text{ Hz}$ well below the lossless value $1/(2\pi\sqrt{LC}) = 35.59\text{ Hz}$.)*
> 2. Dynamic impedance and minimum supply current:
>    $$Z_D = \frac{L}{CR} = \frac{0.2\text{ H}}{(100 \times 10^{-6}\text{ F})(20\ \Omega)} = 100.0\ \Omega$$
>    $$I_{\min} = \frac{V}{Z_D} = \frac{230\text{ V}}{100.0\ \Omega} = 2.30\text{ A}$$
>
> > [!success] Answer
> > **(a)** $f_0 = 159.15\text{ kHz}$, $Q_0 = 100$, $V_{C0} = 10.0\text{ kV}$, $BW = 1.592\text{ kHz}$, $f_1 = 158.36\text{ kHz}$ ($\omega_1 = 995.0\text{ krad/s}$), $f_2 = 159.95\text{ kHz}$ ($\omega_2 = 1005.0\text{ krad/s}$).
> > **(b)** $f_r = 31.83\text{ Hz}$, $Z_D = 100.0\ \Omega$, $I_{\min} = 2.30\text{ A}$.

> [!example] Worked Example 5: AC Maximum Power Transfer (Conjugate Match vs. Fixed Power Factor)
> *(Theraja Ch. 15, Ex. 15.21, pp. 622-623)*
>
> An AC network has a Thevenin equivalent of $\mathbf{V}_{\text{th}} = 120\angle 0^\circ\text{ V}$ and $\mathbf{Z}_{\text{th}} = 3 + j5\ \Omega$. Determine the load impedance $\mathbf{Z}_L$, maximum load power $P_{\max}$, and transmission efficiency $\eta$ when:
> **(a)** Both $R_L$ and $X_L$ can be adjusted freely.
> **(b)** The load has a fixed power factor of $0.8$ lagging, and only its impedance magnitude $|\mathbf{Z}_L|$ can be adjusted.
>
> **Solution (a) (conjugate match):**
> 1. Set $\mathbf{Z}_L = \mathbf{Z}_{\text{th}}^* = 3 - j5\ \Omega$. Total loop impedance is purely resistive: $\mathbf{Z}_{\text{tot}} = (3 + j5) + (3 - j5) = 6\ \Omega$.
> 2. Current, maximum power, and efficiency:
>    $$I = \frac{120\text{ V}}{6\ \Omega} = 20.0\text{ A}$$
>    $$P_{\max} = I^2 R_L = (20.0\text{ A})^2(3\ \Omega) = 1200.0\text{ W}$$
>    $$\eta = \frac{R_L}{R_{\text{th}} + R_L} = \frac{3\ \Omega}{3\ \Omega + 3\ \Omega} = 50.0\%$$
>
> **Solution (b) (fixed 0.8 lagging PF magnitude match):**
> 1. Match magnitudes:
>    $$|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}| = \sqrt{(3\ \Omega)^2 + (5\ \Omega)^2} = \sqrt{34}\ \Omega = 5.831\ \Omega$$
> 2. Resolve $\mathbf{Z}_L$ at $\cos\phi_L = 0.8$ ($\sin\phi_L = +0.6$ for lagging):
>    $$R_L = (5.831\ \Omega)(0.8) = 4.665\ \Omega, \qquad X_L = (5.831\ \Omega)(0.6) = 3.499\ \Omega$$
>    $$\mathbf{Z}_L = 4.665 + j3.499\ \Omega$$
> 3. Total loop impedance, current, load power, and efficiency:
>    $$\mathbf{Z}_{\text{tot}} = (3 + 4.665) + j(5 + 3.499) = 7.665 + j8.499\ \Omega$$
>    $$|\mathbf{Z}_{\text{tot}}| = \sqrt{(7.665\ \Omega)^2 + (8.499\ \Omega)^2} = 11.445\ \Omega$$
>    $$I = \frac{120\text{ V}}{11.445\ \Omega} = 10.485\text{ A}$$
>    $$P_L = I^2 R_L = (10.485\text{ A})^2(4.665\ \Omega) = 512.9\text{ W}$$
>    $$P_{\text{src}} = I^2 R_{\text{th}} = (10.485\text{ A})^2(3\ \Omega) = 329.8\text{ W}$$
>    $$\eta = \frac{P_L}{P_L + P_{\text{src}}} = \frac{4.665\ \Omega}{4.665\ \Omega + 3\ \Omega} = 60.86\%$$
>
> > [!success] Answer
> > **(a)** $\mathbf{Z}_L = 3 - j5\ \Omega$, $P_{\max} = 1200.0\text{ W}$, $\eta = 50.0\%$.
> > **(b)** $\mathbf{Z}_L = 4.665 + j3.499\ \Omega$, $P_L = 512.9\text{ W}$, $\eta = 60.86\%$.

---

## 4. AC power, complex power, and power factor correction

In a DC circuit, $P = VI$ always equals the power converted into heat or mechanical work. In an AC circuit, inductors and capacitors absorb energy during two quarter-cycles and return that exact energy back to the generator during the other two quarter-cycles. Multiplying $V_{\text{rms}}$ by $I_{\text{rms}}$ therefore gives the total volt-ampere traffic on the wires, not the net work done. *(Theraja Ch. 13, pp. 518-524; Ch. 19, pp. 688-695)*

> [!tip] Quick fact
> - **Complex power (IEEE standard):** $\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$, where $\mathbf{I}^*$ is the complex conjugate of current. Under this convention, **inductive (lagging) loads absorb positive reactive power ($Q > 0$)** and **capacitive (leading) loads supply reactive power ($Q < 0$)**.[^q-sign]
> - **Boucherot's theorem:** Across any AC network (series, parallel, or mixed), total $P = \sum P_k$ and total $Q = \sum Q_k$ add algebraically; apparent powers $S_k$ do **not** add directly unless all loads share the same phase angle.
> - **Shunt capacitor sizing:** Adding a shunt capacitor leaves load $P$ unchanged and reduces net $Q$ from $P\tan\theta_1$ to $P\tan\theta_2$, so $Q_C = P(\tan\theta_1 - \tan\theta_2)$.

### Instantaneous power and the power triangle

Take $v(t) = \sqrt{2}\,V\sin(\omega t)$ and $i(t) = \sqrt{2}\,I\sin(\omega t - \theta)$ (current lagging voltage by $\theta$). Multiplying them via the product-to-sum identity from [[Plane and Spherical Trigonometry]] produces:
$$p(t) = v(t)i(t) = VI\cos\theta\,(1 - \cos 2\omega t) - VI\sin\theta\,\sin 2\omega t$$
Two physical facts stand out immediately (see Figure 4.1(b)):
1. Instantaneous power pulsates at **twice the supply frequency** ($2f$).
2. The average value over a cycle is $P = VI\cos\theta$ (in watts, $\text{W}$), because $\cos 2\omega t$ and $\sin 2\omega t$ average to zero. Whenever $\theta \neq 0$, $p(t)$ dips negative twice per cycle as reactive energy flows back to the source.

Defining **reactive power** $Q = VI\sin\theta$ ($\text{VAR}$) and **apparent power** $S = VI$ ($\text{VA}$) forms the right-angled **power triangle**:
$$S = \sqrt{P^2 + Q^2}, \qquad \text{PF} = \frac{P}{S} = \cos\theta, \qquad Q = P\tan\theta$$
Using the conjugate definition $\mathbf{S} = \mathbf{V}\mathbf{I}^* = (V\angle\phi_v)(I\angle -\phi_i) = VI\angle(\phi_v - \phi_i) = VI\angle\theta$ ensures that the angle of $\mathbf{S}$ equals the impedance angle $\theta = \phi_v - \phi_i$.

### Power factor penalties and shunt-capacitor correction

Industrial plants run induction motors, welding transformers, and fluorescent ballasts, all of which draw magnetizing current and operate at lagging power factors ($0.65$ to $0.85$). For a fixed real power $P$ and bus voltage $V$, the line current is:
$$I = \frac{P}{V\,\text{PF}}$$
Halving the power factor doubles the line current and **quadruples** feeder copper losses ($P_{\text{loss}} = I^2 R_{\text{line}} \propto 1/\text{PF}^2$). It also increases voltage drop along cables and consumes kVA capacity in transformers and generators that could otherwise serve additional real load.

Connecting a **shunt capacitor** across the load supplies the magnetizing reactive current locally so it no longer travels back and forth through the utility feeder. Because the capacitor sits in parallel across constant voltage $V$, the load's real power $P$ stays unchanged while net reactive power drops from $Q_1 = P\tan\theta_1$ to $Q_2 = P\tan\theta_2$:
$$Q_C = Q_1 - Q_2 = P(\tan\theta_1 - \tan\theta_2)$$
For a single-phase capacitor rated at voltage $V$ and angular frequency $\omega = 2\pi f$:
$$Q_C = \frac{V^2}{X_C} = \omega C V^2 \implies C = \frac{Q_C}{\omega V^2} = \frac{Q_C}{2\pi f V^2}$$
The fractional reduction in feeder copper loss when improving from $\text{PF}_1$ to $\text{PF}_2$ at constant $P$ and $V$ is:
$$\text{Loss reduction} = 1 - \left(\frac{I_2}{I_1}\right)^2 = 1 - \left(\frac{\text{PF}_1}{\text{PF}_2}\right)^2$$

![[ac-3ph-04-power-triangle-pf-correction.webp|480]]
*Figure 4.1: (a) Power triangle for Worked Example 7(b) where a $12.20\text{ kVAR}$ capacitor bank shrinks apparent power from $49.3\text{ kVA}$ to $44.1\text{ kVA}$ while active power $P = 41.91\text{ kW}$ remains fixed. (b) Instantaneous power $p(t)/(VI)$ for a $\theta = 45^\circ$ lagging load oscillating at $2f$, with pink regions showing reactive energy returned to the source.*

> [!example] Worked Example 6: Multi-Load Bus Summation and Single-Phase PF Correction
> *(Theraja Ch. 19, Ex. 19.29, p. 694)*
>
> A $400\text{ V}$, $50\text{ Hz}$ single-phase bus supplies three parallel loads:
> - Load 1: $30\text{ kW}$ and $16\text{ kVAR}$ lagging
> - Load 2: $4\text{ kW}$ and $6\text{ kVAR}$ leading
> - Load 3: $36\text{ kW}$ and $12\text{ kVAR}$ lagging
>
> Find (a) total $P$, $Q$, $S$, combined power factor, and line current $I_1$, and (b) the capacitance $C$ needed in parallel to bring the bus to unity power factor, along with the new line current $I_2$.
>
> **Solution:**
> 1. **Sum $P$ and $Q$ algebraically** (IEEE convention: lagging $Q > 0$, leading $Q < 0$):
>    $$P_{\text{tot}} = 30\text{ kW} + 4\text{ kW} + 36\text{ kW} = 70.0\text{ kW}$$
>    $$Q_{\text{tot}} = (+16\text{ kVAR}) + (-6\text{ kVAR}) + (+12\text{ kVAR}) = +22.0\text{ kVAR (lagging)}$$
> 2. **Apparent power, combined PF, and initial current:**
>    $$S_{\text{tot}} = \sqrt{(70.0\text{ kW})^2 + (22.0\text{ kVAR})^2} = \sqrt{5384}\text{ kVA} = 73.38\text{ kVA}$$
>    $$\text{PF}_1 = \frac{P_{\text{tot}}}{S_{\text{tot}}} = \frac{70.0\text{ kW}}{73.38\text{ kVA}} = 0.9540\text{ lagging} \quad (\theta_1 = 17.45^\circ)$$
>    $$I_1 = \frac{S_{\text{tot}}}{V} = \frac{73{,}380\text{ VA}}{400\text{ V}} = 183.4\text{ A}$$
> 3. **Unity-PF shunt capacitor and reduced current:**
>    To cancel the net $+22.0\text{ kVAR}$ lagging reactive power, the capacitor must supply $Q_C = 22.0\text{ kVAR}$:
>    $$C = \frac{Q_C}{2\pi f V^2} = \frac{22{,}000\text{ VAR}}{2\pi(50\text{ Hz})(400\text{ V})^2} = 4.377 \times 10^{-4}\text{ F} = 437.7\ \mu\text{F}$$
>    At unity power factor ($\text{PF}_2 = 1.0$), $S_2 = P_{\text{tot}} = 70.0\text{ kVA}$:
>    $$I_2 = \frac{70{,}000\text{ W}}{400\text{ V}} = 175.0\text{ A}$$
>
> > [!success] Answer
> > **(a)** $P = 70.0\text{ kW}$, $Q = +22.0\text{ kVAR}$ (lagging), $S = 73.38\text{ kVA}$, $\text{PF}_1 = 0.9540\text{ lagging}$, $I_1 = 183.4\text{ A}$.
> > **(b)** $Q_C = 22.0\text{ kVAR}$, $C = 437.7\ \mu\text{F}$, $I_2 = 175.0\text{ A}$.

---

## 5. Balanced three-phase systems, power measurement, and three-phase PF correction

A single-phase AC supply delivers pulsating power that hits zero twice every cycle (Figure 4.1(b)), which causes vibration in large motors and demands a full return conductor for every phase. Generating three equal-amplitude sinusoids shifted by $120^\circ$ solves both problems at once. The sum of three balanced instantaneous powers is strictly constant in time, $p_{3\phi}(t) = \sqrt{3}\,V_L I_L \cos\theta$, giving smooth shaft torque on generators and induction motors while using $25\%$ less conductor copper than an equivalent single-phase line. *(Theraja Ch. 19, pp. 665-675)*

> [!tip] Quick fact
> - **Balanced Wye ($Y$):** $I_L = I_{\text{ph}}$ and $V_L = \sqrt{3}\,V_{\text{ph}}$ (line voltage leads phase voltage by $30^\circ$ in $ABC$ sequence). Neutral current $I_N = 0$.
> - **Balanced Delta ($\Delta$):** $V_L = V_{\text{ph}}$ and $I_L = \sqrt{3}\,I_{\text{ph}}$ (line current lags phase current by $30^\circ$ in $ABC$ sequence).
> - **The $3\times$ rule:** Reconnecting three identical impedances from $Y$ to $\Delta$ on the same line voltage triples line current and triples total power ($P_\Delta = 3 P_Y$). Conversely, a $\Delta$-connected capacitor bank needs only one-third the per-phase capacitance of a $Y$-connected bank ($C_\Delta = C_Y / 3$).

### Wye ($Y$) and Delta ($\Delta$) phase-to-line relations

In a positive-sequence ($ABC$) balanced source, the three phase-to-neutral voltages are $\mathbf{V}_{an} = V_{\text{ph}}\angle 0^\circ$, $\mathbf{V}_{bn} = V_{\text{ph}}\angle -120^\circ$, and $\mathbf{V}_{cn} = V_{\text{ph}}\angle +120^\circ$. Their sum is zero ($\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn} = 0$).

- **Wye ($Y$) connection:** Each line voltage is the phasor difference of two phase voltages:
  $$\mathbf{V}_{ab} = \mathbf{V}_{an} - \mathbf{V}_{bn} = V_{\text{ph}}\angle 0^\circ - V_{\text{ph}}\angle -120^\circ = \sqrt{3}\,V_{\text{ph}}\angle +30^\circ$$
  Each line carries the same current as its attached phase winding ($I_L = I_{\text{ph}}$). In a balanced 4-wire $Y$ system, the neutral current $\mathbf{I}_N = \mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 0$.
- **Delta ($\Delta$) connection:** Each phase winding sits directly across two lines ($V_{\text{ph}} = V_L$). Applying KCL at node $a$ gives:
  $$\mathbf{I}_a = \mathbf{I}_{ab} - \mathbf{I}_{ca} = \sqrt{3}\,I_{\text{ph}}\angle(\theta_{ab} - 30^\circ)$$
- **Balanced $Y$-$\Delta$ impedance conversion:** From [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]], three equal impedances convert via $\mathbf{Z}_\Delta = 3\mathbf{Z}_Y$. Converting a balanced $\Delta$ load to its equivalent $Y$ allows single-phase per-phase analysis on phase $a$ alone ($\mathbf{I}_a = \mathbf{V}_{an}/\mathbf{Z}_Y$), then multiplying power by $3$.

### Unified three-phase power and three-phase capacitor banks

Total three-phase power is three times the single-phase power, $P = 3 V_{\text{ph}} I_{\text{ph}} \cos\theta$. Substituting $V_{\text{ph}} = V_L/\sqrt{3}$ and $I_{\text{ph}} = I_L$ for $Y$, or $V_{\text{ph}} = V_L$ and $I_{\text{ph}} = I_L/\sqrt{3}$ for $\Delta$, reduces both connections to one common set of equations:
$$P = \sqrt{3}\,V_L I_L \cos\theta, \qquad Q = \sqrt{3}\,V_L I_L \sin\theta, \qquad S = \sqrt{3}\,V_L I_L$$
Here $\theta$ is **always the phase impedance angle** between phase voltage and phase current, never the angle between $V_L$ and $I_L$.

When correcting a three-phase load from $\text{PF}_1$ to $\text{PF}_2$, total required reactive power is $Q_{C,\text{tot}} = P(\tan\theta_1 - \tan\theta_2)$, split equally among the three capacitors ($Q_{C,\text{ph}} = Q_{C,\text{tot}}/3$). Because each $\Delta$-connected capacitor sees full line voltage $V_L$ whereas each $Y$-connected capacitor sees $V_L/\sqrt{3}$:
$$C_\Delta = \frac{Q_{C,\text{ph}}}{\omega V_L^2} = \frac{Q_{C,\text{tot}}}{3\omega V_L^2}, \qquad C_Y = \frac{Q_{C,\text{ph}}}{\omega (V_L/\sqrt{3})^2} = \frac{Q_{C,\text{tot}}}{\omega V_L^2} = 3 C_\Delta$$
Industry standard three-phase capacitor banks are normally wired in $\Delta$ because the one-third capacitance per unit lowers physical size and cost. *(Theraja Ch. 19, pp. 690-693)*

### Two-wattmeter method (Blondel's theorem)

By Blondel's theorem, an $N$-wire system requires at most $N - 1$ wattmeters to measure total active power. A 3-phase, 3-wire system therefore needs only **two wattmeters**, with their current coils in lines $a$ and $c$ and their voltage coils tied to the common third line $b$. Total active power $P = W_1 + W_2$ holds for **any** 3-wire load, balanced or unbalanced. *(Theraja Ch. 19, pp. 705-712)*

For a **balanced** load with lagging phase angle $\theta > 0$ (in $ABC$ sequence), the individual readings are:
$$W_1 = V_L I_L \cos(30^\circ - \theta), \qquad W_2 = V_L I_L \cos(30^\circ + \theta)$$
Adding and subtracting these two equations yields:
$$P = W_1 + W_2 = \sqrt{3}\,V_L I_L \cos\theta, \qquad Q = \sqrt{3}(W_1 - W_2) = \sqrt{3}\,V_L I_L \sin\theta$$
$$\tan\theta = \sqrt{3}\left(\frac{W_1 - W_2}{W_1 + W_2}\right), \qquad \text{PF} = \cos\theta$$

| Load phase angle $\theta$ (lagging) | Power factor $\cos\theta$ | Wattmeter relationship | Physical interpretation |
| :---: | :---: | :--- | :--- |
| $\theta = 0^\circ$ | $1.00$ (unity) | $W_1 = W_2 = P/2$ | Both meters read equal positive values |
| $0^\circ < \theta < 60^\circ$ | $0.50 < \text{PF} < 1.00$ | $W_1 > W_2 > 0$ | Both meters read positive; $W_1$ reads larger |
| $\theta = 60^\circ$ | $0.50$ | $W_1 = P$, $W_2 = 0$ | One meter reads all the power; the other reads zero |
| $60^\circ < \theta < 90^\circ$ | $0 < \text{PF} < 0.50$ | $W_1 > 0$, $W_2 < 0$ | $W_2$ kicks down-scale; reverse its coil leads and record negative |
| $\theta = 90^\circ$ | $0.00$ (purely reactive) | $W_1 = -W_2$ | Equal and opposite readings; total $P = 0$ |

For a **leading** load ($\theta < 0$), $W_1$ and $W_2$ swap roles ($W_2 > W_1$), so $\tan\theta$ changes sign; if the problem does not tell you which meter is $W_1$, the formula gives the magnitude of $\text{PF}$ and you state leading or lagging from the load description.

![[ac-3ph-05-wye-delta-two-wattmeter.webp|480]]
*Figure 5.1: (a) Balanced Wye ($Y$) phase-to-line phasor construction for $ABC$ sequence, showing $\mathbf{V}_{ab} = \mathbf{V}_{an} - \mathbf{V}_{bn} = \sqrt{3}\,V_{\text{ph}}\angle +30^\circ$. (b) Normalized two-wattmeter readings vs. lagging phase angle $\theta$ with markers at unity PF ($W_1 = W_2$), $\text{PF} = 0.5$ ($W_2 = 0$), and the down-scale region ($\theta > 60^\circ$, with Worked Example 8a marked at $\theta = 66.4^\circ$).*

> [!example] Worked Example 7: Balanced $Y$ vs. $\Delta$ Power and Three-Phase Motor PF Correction
> *(Theraja Ch. 19, Ex. 19.1, p. 674; Ex. 19.26-19.27, pp. 691-692)*[^ex19-26]
>
> **(a)** Three identical coils, each with $R = 8\ \Omega$ and $X_L = 6\ \Omega$, are connected in Wye ($Y$) across a $400\text{ V}$, 3-phase supply. Find line current, active power, and apparent power. Then find the new line current and active power if the same three coils are reconnected in Delta ($\Delta$) across the same $400\text{ V}$ supply.
> **(b)** A $440\text{ V}$, $50\text{ Hz}$, 3-phase induction motor delivers $37.3\text{ kW}$ mechanical output at $89\%$ efficiency and $0.85$ lagging power factor. A 3-phase capacitor bank raises the power factor to $0.95$ lagging. Find (i) total kVAR of the bank, (ii) capacitance per phase if wired in $\Delta$ vs. $Y$, and (iii) the percentage reduction in feeder $I^2R$ copper loss.
>
> **Solution (a):**
> 1. Per-phase impedance:
>    $$Z_{\text{ph}} = \sqrt{(8\ \Omega)^2 + (6\ \Omega)^2} = 10.0\ \Omega, \qquad \text{PF} = \frac{R}{Z_{\text{ph}}} = \frac{8\ \Omega}{10.0\ \Omega} = 0.80\text{ lagging}$$
> 2. **Wye ($Y$) connection:**
>    $$V_{\text{ph}} = \frac{V_L}{\sqrt{3}} = \frac{400\text{ V}}{\sqrt{3}} = 230.94\text{ V}$$
>    $$I_{L,Y} = I_{\text{ph},Y} = \frac{230.94\text{ V}}{10.0\ \Omega} = 23.09\text{ A}$$
>    $$S_Y = \sqrt{3}\,V_L I_{L,Y} = \sqrt{3}(400\text{ V})(23.094\text{ A}) = 16{,}000\text{ VA} = 16.0\text{ kVA}$$
>    $$P_Y = S_Y \cos\theta = (16{,}000\text{ VA})(0.80) = 12{,}800\text{ W} = 12.8\text{ kW}$$
> 3. **Delta ($\Delta$) connection on $400\text{ V}$:**
>    $$V_{\text{ph},\Delta} = V_L = 400\text{ V}, \qquad I_{\text{ph},\Delta} = \frac{400\text{ V}}{10.0\ \Omega} = 40.0\text{ A}$$
>    $$I_{L,\Delta} = \sqrt{3}\,I_{\text{ph},\Delta} = \sqrt{3}(40.0\text{ A}) = 69.28\text{ A} = 3 I_{L,Y}$$
>    $$P_\Delta = \sqrt{3}(400\text{ V})(69.282\text{ A})(0.80) = 38{,}400\text{ W} = 38.4\text{ kW} = 3 P_Y$$
>
> **Solution (b):**
> 1. Electrical input power to the motor (divide shaft output by efficiency):
>    $$P_{\text{in}} = \frac{P_{\text{out}}}{\eta} = \frac{37.3\text{ kW}}{0.89} = 41.91\text{ kW}$$
> 2. Reactive power before and after correction:
>    $$\theta_1 = \cos^{-1}(0.85) = 31.79^\circ \implies \tan\theta_1 = 0.6197$$
>    $$\theta_2 = \cos^{-1}(0.95) = 18.19^\circ \implies \tan\theta_2 = 0.3287$$
>    $$Q_1 = (41.91\text{ kW})(0.6197) = 25.97\text{ kVAR}, \qquad Q_2 = (41.91\text{ kW})(0.3287) = 13.78\text{ kVAR}$$
>    $$Q_{C,\text{tot}} = Q_1 - Q_2 = 25.97\text{ kVAR} - 13.78\text{ kVAR} = 12.20\text{ kVAR}$$
> 3. Per-phase capacitance ($\Delta$ vs. $Y$), with $Q_{C,\text{ph}} = 12.20\text{ kVAR} / 3 = 4.066\text{ kVAR}$:
>    $$C_\Delta = \frac{4{,}066\text{ VAR}}{2\pi(50\text{ Hz})(440\text{ V})^2} = 66.85\ \mu\text{F}$$
>    $$C_Y = 3 C_\Delta = 3(66.85\ \mu\text{F}) = 200.6\ \mu\text{F}$$
> 4. Line current and feeder $I^2R$ loss reduction:
>    $$I_{L1} = \frac{41{,}910\text{ W}}{\sqrt{3}(440\text{ V})(0.85)} = 64.70\text{ A}, \qquad I_{L2} = \frac{41{,}910\text{ W}}{\sqrt{3}(440\text{ V})(0.95)} = 57.89\text{ A}$$
>    $$\text{Loss reduction} = 1 - \left(\frac{0.85}{0.95}\right)^2 = 1 - 0.8006 = 0.1994 = 19.94\%$$
>
> > [!success] Answer
> > **(a)** Wye: $I_{L,Y} = 23.09\text{ A}$, $P_Y = 12.8\text{ kW}$, $S_Y = 16.0\text{ kVA}$. Delta: $I_{L,\Delta} = 69.28\text{ A}$, $P_\Delta = 38.4\text{ kW}$ ($3 P_Y$).
> > **(b)** $Q_{C,\text{tot}} = 12.20\text{ kVAR}$; $C_\Delta = 66.85\ \mu\text{F}$ vs. $C_Y = 200.6\ \mu\text{F}$; feeder $I^2R$ loss reduction $= 19.94\%$.

> [!example] Worked Example 8: Two-Wattmeter Readings for Low Lagging and Leading Power Factors
> *(Theraja Ch. 19, Ex. 19.42-19.43, p. 709)*[^ex19-42]
>
> Calculate the two wattmeter readings $W_1$ and $W_2$ for a balanced 3-phase load drawing:
> **(a)** $P = 30\text{ kW}$ at $\text{PF} = 0.4$ lagging.
> **(b)** $P = 100\text{ kW}$ at $\text{PF} = 0.66$ leading.
>
> **Solution (a):**
> 1. Phase angle and tangent:
>    $$\theta = \cos^{-1}(0.4) = +66.42^\circ \implies \tan\theta = 2.2913$$
> 2. Set up the sum and difference equations:
>    $$W_1 + W_2 = P = 30.00\text{ kW}$$
>    $$W_1 - W_2 = \frac{P \tan\theta}{\sqrt{3}} = \frac{(30.00\text{ kW})(2.2913)}{\sqrt{3}} = 39.69\text{ kW}$$
> 3. Solve simultaneously:
>    $$W_1 = \frac{30.00 + 39.69}{2} = +34.84\text{ kW}$$
>    $$W_2 = \frac{30.00 - 39.69}{2} = -4.84\text{ kW}$$
>    Because $\text{PF} = 0.4 < 0.5$, $W_2$ is negative (down-scale) and requires reversing its potential or current coil connections.
>
> **Solution (b):**
> 1. Leading load has negative phase angle $\theta$:
>    $$\theta = -\cos^{-1}(0.66) = -48.70^\circ \implies \tan\theta = -1.1383$$
> 2. Sum and difference equations:
>    $$W_1 + W_2 = 100.00\text{ kW}$$
>    $$W_1 - W_2 = \frac{(100.00\text{ kW})(-1.1383)}{\sqrt{3}} = -65.72\text{ kW}$$
> 3. Solve simultaneously:
>    $$W_1 = \frac{100.00 - 65.72}{2} = +17.14\text{ kW}$$
>    $$W_2 = \frac{100.00 + 65.72}{2} = +82.86\text{ kW}$$
>
> > [!success] Answer
> > **(a)** $W_1 = +34.84\text{ kW}$, $W_2 = -4.84\text{ kW}$ (down-scale).
> > **(b)** $W_1 = +17.14\text{ kW}$, $W_2 = +82.86\text{ kW}$.

---

## 6. Self-checks

> [!question]- Self-Check 1: Composite DC + AC RMS Current
> A conductor carries a steady DC current of $12\text{ A}$ simultaneously with a sinusoidal AC current of peak amplitude $16\text{ A}$. What reading will a true-RMS ammeter display?
>
> > [!success]- Answer
> > $$I_{\text{rms}} = \sqrt{I_{\text{DC}}^2 + \frac{I_m^2}{2}} = \sqrt{(12\text{ A})^2 + \frac{(16\text{ A})^2}{2}} = \sqrt{144 + 128}\text{ A} = \sqrt{272}\text{ A} = 16.49\text{ A}$$

> [!question]- Self-Check 2: Shunt Capacitor for Unity Power Factor via Susceptance
> A coil of impedance $\mathbf{Z}_1 = 6 + j8\ \Omega$ is connected across an AC supply. What capacitive reactance $X_C$ placed in parallel with the coil brings the total circuit to unity power factor?
>
> > [!success]- Answer
> > Compute the coil's inductive susceptance:
> > $$B_L = \frac{-X_L}{R^2 + X_L^2} = \frac{-8\ \Omega}{(6\ \Omega)^2 + (8\ \Omega)^2} = -0.080\text{ S}$$
> > For unity power factor, the parallel capacitor must provide $B_C = +0.080\text{ S}$, so:
> > $$X_C = \frac{1}{B_C} = \frac{1}{0.080\text{ S}} = 12.50\ \Omega$$
> > *(Common trap: setting $X_C = X_L = 8\ \Omega$ works only in series resonance, not in parallel with a lossy coil.)*

> [!question]- Self-Check 3: Voltage Magnification at Series Resonance
> A series $RLC$ circuit with $R = 5\ \Omega$ and $X_L = X_C = 250\ \Omega$ at resonance is connected to a $10\text{ V}$ AC source. Find $Q_0$ and the voltage across the capacitor.
>
> > [!success]- Answer
> > $$Q_0 = \frac{X_L}{R} = \frac{250\ \Omega}{5\ \Omega} = 50, \qquad V_C = Q_0 V = (50)(10\text{ V}) = 500\text{ V}$$

> [!question]- Self-Check 4: Quick PF Correction kVAR
> A single-phase load draws $100\text{ kW}$ at $0.7071$ lagging power factor ($\theta_1 = 45^\circ$). How many kVAR of shunt capacitance are required to raise the power factor to unity?
>
> > [!success]- Answer
> > $$Q_C = P(\tan 45^\circ - \tan 0^\circ) = (100\text{ kW})(1.000 - 0) = 100.0\text{ kVAR}$$

> [!question]- Self-Check 5: Balanced $Y$-to-$\Delta$ Reconnection Ratio
> Three identical resistive heaters wired in Wye ($Y$) dissipate $9\text{ kW}$ on a $400\text{ V}$, 3-phase line. If rewired in Delta ($\Delta$) on the same $400\text{ V}$ line, what total power do they dissipate?
>
> > [!success]- Answer
> > $$P_\Delta = 3 P_Y = 3(9\text{ kW}) = 27.0\text{ kW}$$

> [!question]- Self-Check 6: Power Factor from Two Wattmeter Readings
> Two wattmeters measuring a balanced 3-phase inductive load read $W_1 = 80\text{ kW}$ and $W_2 = 40\text{ kW}$. Find total active power $P$, phase angle $\theta$, and power factor.
>
> > [!success]- Answer
> > $$P = W_1 + W_2 = 80\text{ kW} + 40\text{ kW} = 120.0\text{ kW}$$
> > $$\tan\theta = \sqrt{3}\left(\frac{80 - 40}{80 + 40}\right) = \frac{\sqrt{3}}{3} = 0.5774 \implies \theta = 30.0^\circ, \qquad \text{PF} = \cos 30.0^\circ = 0.8660\text{ lagging}$$

> [!question]- Self-Check 7: Half-Wave Rectified Sine Wave Factors
> A half-wave rectified sinusoidal voltage has a peak value $V_m = 100\text{ V}$. Find its RMS value, average value, and form factor.
>
> > [!success]- Answer
> > $$V_{\text{rms}} = \frac{V_m}{2} = 50.0\text{ V}, \qquad V_{\text{avg}} = \frac{V_m}{\pi} = 31.83\text{ V}, \qquad K_f = \frac{50.0\text{ V}}{31.83\text{ V}} = 1.571$$

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Instantaneous equation to power and impedance (under 90 s):** Read $V_m, I_m$ and phase angles $\phi_v, \phi_i$ directly from $\sin(\omega t + \phi)$. Convert any $\cos(\omega t + \alpha)$ to $\sin(\omega t + \alpha + 90^\circ)$ first. Divide peaks by $\sqrt{2}$ for RMS, get $\theta = \phi_v - \phi_i$, then compute $Z = V/I$, $\text{PF} = \cos\theta$ (lag if $\theta > 0$, lead if $\theta < 0$), and $P = VI\cos\theta$.
2. **Parallel AC branches without matrix algebra (under 2 min):** Convert each branch impedance $\mathbf{Z}_k = R_k + jX_k$ into admittance $\mathbf{Y}_k = \frac{R_k}{Z_k^2} - j\frac{X_k}{Z_k^2}$, sum $\mathbf{Y}_{\text{eq}} = \sum G_k + j\sum B_k$, and invert once. If a shunt capacitor is added for unity PF, simply set $B_C = -\sum B_k$ and $X_C = 1/B_C$.
3. **Motor PF correction and capacitor sizing (under 2 min):** Always check whether the stated kW or hp is **shaft output** or **electrical input**. Convert output first: $P_{\text{in}} = P_{\text{out}}/\eta$ (using $1\text{ hp} = 746\text{ W}$). Then run $Q_C = P_{\text{in}}(\tan\theta_1 - \tan\theta_2)$. For a 3-phase bank, divide by $3$ for per-phase kVAR, then use $V_L$ for $\Delta$ ($C_\Delta = Q_{C,\text{tot}}/(3\omega V_L^2)$) or multiply $C_\Delta$ by $3$ for $Y$.
4. **Two-wattmeter quick check (under 60 s):** Before punching buttons, check the sign and ratio of $W_1, W_2$. Equal readings mean $\text{PF} = 1$; one zero reading means $\text{PF} = 0.5$; one negative reading means $\text{PF} < 0.5$. Then apply $P = W_1 + W_2$ and $\tan\theta = \sqrt{3}(W_1 - W_2)/(W_1 + W_2)$.
5. **Balanced 3-phase $Y$/$\Delta$ shortcuts (under 60 s):** Always anchor on $P = \sqrt{3}V_L I_L \cos\theta$ first, because it works identically for $Y$ and $\Delta$. Only step down to phase quantities ($V_{\text{ph}}, I_{\text{ph}}$) when asked for per-phase impedance or winding ratings. If the problem asks what happens when switching a load from $Y$ to $\Delta$ on the same line voltage, multiply $I_L$ and $P$ directly by $3$.

---

## Appendix A. Formula Sheet

| Topic | Equation | Variables and SI Units |
| :--- | :--- | :--- |
| Sinusoid & RMS | $v(t) = V_m\sin(\omega t + \phi)$, $\omega = 2\pi f$, $V_{\text{rms}} = V_m/\sqrt{2}$ | $V_m, V_{\text{rms}}$ ($\text{V}$), $f$ ($\text{Hz}$), $\omega$ ($\text{rad/s}$) |
| Composite RMS | $I_{\text{rms}} = \sqrt{I_{\text{DC}}^2 + \frac{1}{2}(I_{m1}^2 + I_{m2}^2 + \dots)}$ | $I_{\text{DC}}, I_{mk}$ ($\text{A}$) |
| Reactance & impedance | $X_L = 2\pi f L$, $X_C = \frac{1}{2\pi f C}$, $\mathbf{Z} = R + j(X_L - X_C)$ | $R, X, Z$ ($\Omega$), $L$ ($\text{H}$), $C$ ($\text{F}$) |
| Admittance | $\mathbf{Y} = \frac{1}{\mathbf{Z}} = G + jB$, $G = \frac{R}{Z^2}$, $B = \frac{-X}{Z^2}$ | $Y, G, B$ ($\text{S}$) |
| Series resonance | $f_0 = \frac{1}{2\pi\sqrt{LC}}$, $Q_0 = \frac{\omega_0 L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}}$, $BW = \frac{f_0}{Q_0} = \frac{R}{2\pi L}$ | $f_0, BW$ ($\text{Hz}$), $Q_0$ (dimensionless) |
| Parallel tank resonance | $f_r = \frac{1}{2\pi}\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$, $Z_D = \frac{L}{CR}$, $I_{\min} = \frac{V}{Z_D}$ | $f_r$ ($\text{Hz}$), $Z_D$ ($\Omega$), $I_{\min}$ ($\text{A}$) |
| AC Max Power Transfer | Unconstrained: $\mathbf{Z}_L = \mathbf{Z}_{\text{th}}^*$, $P_{\max} = \frac{|V_{\text{th}}|^2}{4 R_{\text{th}}}$; fixed $\phi_L$: $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}|$ | $\mathbf{Z}_L, \mathbf{Z}_{\text{th}}$ ($\Omega$), $P_{\max}$ ($\text{W}$) |
| Complex power (1-ph) | $\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$, $P = VI\cos\theta$, $Q = VI\sin\theta$, $S = VI$ | $P$ ($\text{W}$), $Q$ ($\text{VAR}$), $S$ ($\text{VA}$) |
| PF correction (1-ph) | $Q_C = P(\tan\theta_1 - \tan\theta_2)$, $C = \frac{Q_C}{2\pi f V^2}$, $\Delta P_{\text{loss}}\% = \left[1 - (\text{PF}_1/\text{PF}_2)^2\right]\times 100\%$ | $Q_C$ ($\text{VAR}$), $C$ ($\text{F}$) |
| Balanced 3-ph $Y$ & $\Delta$ | $Y$: $V_L = \sqrt{3}V_{\text{ph}}, I_L = I_{\text{ph}}$; $\Delta$: $V_L = V_{\text{ph}}, I_L = \sqrt{3}I_{\text{ph}}$; $\mathbf{Z}_\Delta = 3\mathbf{Z}_Y$ | $V_L, V_{\text{ph}}$ ($\text{V}$), $I_L, I_{\text{ph}}$ ($\text{A}$) |
| Balanced 3-ph power | $P = \sqrt{3}V_L I_L \cos\theta$, $Q = \sqrt{3}V_L I_L \sin\theta$, $S = \sqrt{3}V_L I_L$ | $\theta =$ phase impedance angle |
| 3-ph capacitor bank | $C_\Delta = \frac{Q_{C,\text{tot}}}{3\omega V_L^2}$, $C_Y = \frac{Q_{C,\text{tot}}}{\omega V_L^2} = 3 C_\Delta$ | $Q_{C,\text{tot}}$ ($\text{VAR}$), $V_L$ ($\text{V}$) |
| Two-wattmeter method | $P = W_1 + W_2$, $Q = \sqrt{3}(W_1 - W_2)$, $\tan\theta = \sqrt{3}\frac{W_1 - W_2}{W_1 + W_2}$ | $W_1, W_2$ ($\text{W}$ or $\text{kW}$) |

---

## Appendix B. Board Traps

1. **Forgetting to convert peak to RMS:** Using $V_m$ and $I_m$ directly in $P = VI\cos\theta$ overstates power by a factor of $2$. Always divide peak amplitudes by $\sqrt{2}$ first (or use $P = \frac{1}{2}V_m I_m \cos\theta$).
2. **Mixing sine and cosine when reading phase difference:** Subtracting phase angles from $v = V_m\cos(\omega t + 20^\circ)$ and $i = I_m\sin(\omega t + 20^\circ)$ gives $0^\circ$ instead of the true $90^\circ$ shift. Convert both to the same function ($\cos\alpha = \sin(\alpha + 90^\circ)$) before comparing angles.
3. **Dividing the DC term by 2 in composite RMS:** In $i = I_0 + I_{m1}\sin\omega t$, $I_{\text{rms}} = \sqrt{I_0^2 + I_{m1}^2/2}$. The DC term is already an RMS value and must not be divided by $2$.
4. **Adding series AC voltages arithmetically:** $V_R + V_L + V_C \neq V$. In a series $RLC$ circuit, $V_L$ and $V_C$ are $180^\circ$ apart, so $V = \sqrt{V_R^2 + (V_L - V_C)^2}$.
5. **Writing $G = 1/R$ and $B = 1/X$ for a series-branch admittance:** For $\mathbf{Z} = R + jX$, $G = R/(R^2 + X^2)$ and $B = -X/(R^2 + X^2)$. Setting $G = 1/R$ is valid only when $R$ and $X$ are pure parallel branches.
6. **Using series resonance $X_C = X_L$ on a parallel lossy coil:** Placing $X_C = X_L$ in parallel with $R + jX_L$ does not give unity PF; you must match susceptances ($B_C = X_L/(R^2 + X_L^2)$), which gives $X_C = (R^2 + X_L^2)/X_L > X_L$.
7. **Applying conjugate match when the load is purely resistive:** If the problem specifies a variable resistor $R_L$ (no load reactance), setting $R_L = R_{\text{th}}$ is wrong. The optimum pure resistance is $R_L = |\mathbf{Z}_{\text{th}}| = \sqrt{R_{\text{th}}^2 + X_{\text{th}}^2}$.
8. **Adding apparent powers ($S_1 + S_2$) of loads with different power factors:** Apparent power is a vector magnitude. Always sum $P_{\text{tot}} = \sum P_k$ and $Q_{\text{tot}} = \sum Q_k$ (with opposite signs for lag vs. lead), then compute $S_{\text{tot}} = \sqrt{P_{\text{tot}}^2 + Q_{\text{tot}}^2}$.
9. **Using shaft output power instead of electrical input power in motor PF correction:** Motor kW or hp ratings are mechanical shaft outputs. Divide by motor efficiency $\eta$ first to get $P_{\text{in}}$ before computing $Q_C = P_{\text{in}}(\tan\theta_1 - \tan\theta_2)$.
10. **Using $V_{\text{ph}}$ instead of $V_L$ in $P = \sqrt{3}V_L I_L \cos\theta$ (or vice versa):** Three-phase utility voltages (e.g., $400\text{ V}$, $440\text{ V}$, $480\text{ V}$) are always line-to-line unless explicitly stated "per phase."
11. **Swapping $C_\Delta$ and $C_Y$ by a factor of 3:** A Delta bank sees $\sqrt{3}$ higher voltage per capacitor, so each capacitor stores $3\times$ more VAR per microfarad; therefore $C_\Delta = C_Y / 3$ (smaller capacitance in $\Delta$, larger in $Y$).
12. **Forgetting the minus sign on a down-scale wattmeter:** When $\text{PF} < 0.5$, $W_2$ is negative. If you add $|W_2|$ instead of subtracting it in $P = W_1 + W_2$, both $P$ and $\tan\theta$ come out completely wrong.

---

## Appendix C. Source Index and Figure Specifications

### Source Index
- **Primary textbook:** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume I: Basic Electrical Engineering* (S. Chand, 23rd ed.):
  - Ch. 11 A.C. Fundamentals (pp. 453-496): sinusoidal generation, RMS/average values, form/peak factors, Ex. 11.7 (p. 466).
  - Ch. 12 Complex Numbers (pp. 497-506): $j$-operator, polar/rectangular phasor arithmetic.
  - Ch. 13 Series A.C. Circuits (pp. 507-556): pure $R, L, C$, impedance triangle, Ex. 13.2-13.3 (p. 512), series resonance, $Q$-factor, bandwidth, Ex. 13.58 (p. 547).
  - Ch. 14 Parallel A.C. Circuits (pp. 557-598): admittance/conductance/susceptance, Ex. 14.1 (p. 561), parallel tank resonance and dynamic impedance (pp. 585-592).
  - Ch. 15 A.C. Network Analysis (pp. 599-626): phasor KVL/KCL, Thevenin/Norton, AC Maximum Power Transfer, Ex. 15.21 (pp. 622-623).
  - Ch. 19 Polyphase Circuits (pp. 665-752): balanced $Y/\Delta$ relations, Ex. 19.1 (p. 674), power factor correction and Boucherot's theorem, Ex. 19.26-19.27 (pp. 691-692), Ex. 19.29 (p. 694), two-wattmeter method, Ex. 19.42-19.43 (p. 709).
- **Coherent prerequisite packs:** [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]], [[Plane and Spherical Trigonometry]], and [[Electrical fundamentals & circuits]].

### Figure Specifications
- `ac-3ph-01-sinusoids-phasor-diagram.webp` (Section 1): Two-panel plot of Worked Example 1(a) showing time-domain $v(t), i(t)$ with $30^\circ$ leading phase shift alongside the RMS phasor diagram.
- `ac-3ph-02-impedance-admittance-triangles.webp` (Section 2): Two-panel plot of Worked Example 3 showing inductive and capacitive impedance triangles alongside the parallel branch current phasor sum.
- `ac-3ph-03-rlc-resonance-selectivity.webp` (Section 3): Two-panel plot of Worked Example 4 showing normalized series $RLC$ selectivity curves ($Q = 10, 40, 100$) with $-3\text{ dB}$ bandwidth alongside the parallel tank $|Z(f)|$ peak and unity-PF point.
- `ac-3ph-04-power-triangle-pf-correction.webp` (Section 4): Two-panel plot showing the power triangle and $12.20\text{ kVAR}$ capacitor correction of Worked Example 7(b) alongside normalized instantaneous power $p(t)/(VI)$ at $\theta = 45^\circ$ lagging.
- `ac-3ph-05-wye-delta-two-wattmeter.webp` (Section 5): Two-panel plot showing balanced $Y$ phase-to-line phasor construction ($ABC$ sequence) alongside normalized two-wattmeter readings vs. lagging phase angle $\theta$.

---

[^ex14-1]: In Theraja Ch. 14, Ex. 14.1 (p. 561), the textbook rounds $\mathbf{Z}_1 = 10 + j15\ \Omega$ to $18\angle 57^\circ\ \Omega$ instead of $18.028\angle 56.31^\circ\ \Omega$ and obtains $P_1 = 736\text{ W}$ and $P_2 = 1432\text{ W}$. Exact unrounded complex arithmetic gives $P_1 = 737.7\text{ W}$, $P_2 = 1438.5\text{ W}$, and $P_{\text{tot}} = 2176.2\text{ W}$.
[^ex13-58]: In Theraja Ch. 13, Ex. 13.58 (p. 547), the printed solution omits the $10^3$ scaling factor on the half-power angular frequencies and prints $\omega_1 = 994.969\text{ rad/s}$ and $\omega_2 = 1004.969\text{ rad/s}$ instead of $995.0\text{ krad/s}$ and $1005.0\text{ krad/s}$ (consistent with $\omega_0 = 1000\text{ krad/s}$).
[^q-sign]: Under the IEEE standard convention ($\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$), inductive (lagging) reactive power is positive and capacitive (leading) reactive power is negative. Theraja Ch. 19 is internally inconsistent on this sign: p. 674 defines inductive coil reactive power as positive, while Ex. 19.27 (p. 692) and Ex. 19.29 (p. 694) assign negative signs to lagging kVAR. This pack uses the IEEE standard consistently throughout.
[^ex19-26]: In Theraja Ch. 19, Ex. 19.26 (p. 691), the first line misprints $37.3/0.89$ as $41.191\text{ kW}$ before using the correct value $41.91\text{ kW}$ in all subsequent steps.
[^ex19-42]: In Theraja Ch. 19, Ex. 19.42 (p. 709), the textbook approximates $W_1 - W_2 = 39.69\text{ kW}$ as $40\text{ kW}$, then mis-solves $W_1 + W_2 = 30$ and $W_1 - W_2 = 40$ as $W_1 = 45\text{ kW}$ and $W_2 = -5\text{ kW}$ (which sum to $40\text{ kW}$ instead of $30\text{ kW}$). The exact solution is $W_1 = 34.84\text{ kW}$ and $W_2 = -4.84\text{ kW}$.
