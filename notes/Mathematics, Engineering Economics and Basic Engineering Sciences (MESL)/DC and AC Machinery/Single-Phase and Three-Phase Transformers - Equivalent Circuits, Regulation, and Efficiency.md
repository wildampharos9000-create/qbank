---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "Transformers"
subtopic:
  - "Single-phase transformer theory & EMF equation"
  - "Equivalent circuit, OC/SC tests & voltage regulation"
  - "Losses, commercial efficiency & all-day efficiency"
  - "Autotransformers & parallel operation"
  - "Three-phase transformer banks, open-delta & instrument transformers"
concepts:
  - laminated silicon-steel core construction, core-type vs. shell-type geometry and stacking factor
  - Faraday induction, transformer EMF equation and ideal turns-ratio scaling
  - no-load exciting current decomposition into core-loss and magnetizing components
  - winding resistance, leakage reactance, exact T-circuit and approximate cantilever equivalent circuit
  - impedance referral across turns ratio and open-circuit vs. short-circuit shop tests
  - percentage resistance, reactance, impedance and symmetrical short-circuit fault current
  - on-load phasor diagrams, approximate vs. exact voltage regulation, zero-regulation and maximum-regulation power factors
  - core-loss separation (hysteresis vs. eddy current), commercial efficiency, maximum-efficiency load and 24-hour all-day efficiency
  - autotransformer conductive vs. inductive power split, copper saving and two-winding reconnection
  - parallel transformer conditions and complex inverse-impedance load sharing
  - three-phase Y-Y, Delta-Delta, Y-Delta, Delta-Y connections, open-delta (V-V) derating and CT/PT safety rules
sources:
  - "B.L. Theraja & A.K. Theraja, A Textbook of Electrical Technology, Vol. II: AC & DC Machines (23rd ed.), Ch. 32 (pp. 1116-1208) and Ch. 33 (pp. 1212-1242)"
  - "John Bird, Electrical and Electronic Principles and Technology (2nd ed., 2004), Ch. 21 (pp. 303-325)"
  - "Prerequisite and sibling packs: [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], [[DC & AC machinery]], [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]]"
status: unread
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - transformers
  - reading-pack
semester: 3rd Year - 1st Semester
needs:
  - "[[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]"
---
# Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency

> [!abstract] Overview
> - **Section 1** covers physical core-type and shell-type construction, the transformer EMF equation, ideal voltage/current/impedance ratios, and no-load exciting current components (Worked Example 1).
> - **Section 2** develops the practical equivalent circuit, primary/secondary impedance referral, open-circuit (OC) and short-circuit (SC) shop tests, and percentage impedance (Worked Example 2).
> - **Section 3** builds on-load phasor diagrams and voltage regulation across lagging, unity, and leading power factors, deriving the exact conditions for maximum and zero regulation (Worked Example 3).
> - **Section 4** separates hysteresis and eddy-current core losses, derives commercial efficiency and the maximum-efficiency load condition, and evaluates 24-hour all-day energy efficiency (Worked Examples 4 and 5).
> - **Section 5** analyzes autotransformer conductive-inductive power transfer, two-winding reconnection, and parallel transformer load sharing by inverse impedance (Worked Example 6).
> - **Section 6** extends transformer analysis to balanced three-phase banks ($Y$-$Y$, $\Delta$-$\Delta$, $Y$-$\Delta$, $\Delta$-$Y$), open-delta ($V$-$V$) derating, and instrument transformers (Worked Examples 7 and 8).
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume II: AC & DC Machines* (S. Chand, 23rd ed.), cited by chapter and book page as *(Theraja Ch. n, p. x)*, supplemented by John Bird, *Electrical and Electronic Principles and Technology* (Newnes, 2004), cited as *(Bird Ch. 21, p. x)*. This pack expands the transformer overview in [[DC & AC machinery]] and builds directly on [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]].

**How to read this pack.** Sections 1 and 2 establish physical construction, ideal scaling, and how shop tests yield the equivalent circuit. Sections 3 and 4 handle the core board calculations (voltage regulation, core-loss separation, commercial efficiency, and 24-hour all-day efficiency). Sections 5 and 6 cover autotransformers, parallel banks, three-phase per-phase reduction, and open-delta emergency operation.

**Assumed background.** Phasor algebra, complex impedance, complex power ($\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$), and balanced three-phase Wye ($Y$) and Delta ($\Delta$) line-to-phase conversions from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], plus magnetic flux, MMF, and Faraday's law from [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]].

## 1. Core construction and the ideal transformer

A power transformer sits inside a welded steel tank filled with insulating mineral oil, with porcelain bushings protruding from the cover to carry high-voltage and low-voltage cables safely into the windings. Inside the tank, insulated copper or aluminum coils wrap tightly around a closed stack of thin, varnished grain-oriented silicon-steel laminations ($0.30\text{ mm}$ to $0.50\text{ mm}$ thick). Its job is to step AC voltage up for long-distance transmission (cutting line $I^2R$ losses) and step it back down for safe industrial and residential distribution without any rotating shaft, bearings, or mechanical friction *(Theraja Ch. 32, pp. 1116-1120)*.

Two mechanical core geometries dominate industrial practice *(Theraja Ch. 32, pp. 1118-1120; Bird Ch. 21, p. 311)*:
- **Core-type construction:** The steel forms a rectangular closed frame with two vertical limbs. Both limbs carry concentric cylindrical coils (low-voltage winding placed next to the steel core to minimize insulation thickness, with the high-voltage winding wrapped over it). Flux travels around a single closed magnetic loop. Core-type units are easier to repair and cool at high voltages.
- **Shell-type construction:** The steel forms three limbs, with the central limb having twice the cross-sectional area of each outer limb. Both primary and secondary coils are wound as interleaved (sandwiched) pancake discs on the central limb, so the iron core surrounds the copper and provides two parallel flux paths ($\Phi_m/2$ in each outer limb). Shell-type cores give stronger mechanical bracing against short-circuit forces in high-current, low-voltage units.

> [!tip] Quick fact
> **Why silicon-steel laminations?** Adding $3\%$ to $4\%$ silicon raises electrical resistivity and narrows the hysteresis loop to reduce **hysteresis loss**. Slicing the core into thin insulated sheets perpendicular to the induced eddy paths cuts **eddy-current loss** because eddy power scales with lamination thickness squared ($P_e \propto t^2$). Because varnish and air gaps occupy part of the stack, the **net iron area** $A_c$ equals the gross area times the **stacking factor** $k_s \approx 0.90$. *(Theraja Ch. 32, pp. 1117-1118)*

### 1.1 Faraday induction and the transformer EMF equation

When a sinusoidal AC voltage at frequency $f$ energizes the primary winding ($N_1$ turns), it establishes an alternating core flux $\phi(t) = \Phi_m \sin(\omega t)$, where $\omega = 2\pi f$ and $\Phi_m = B_m A_c$. By Faraday's law, the instantaneous EMF induced in any winding of $N$ turns linking that mutual flux is *(Theraja Ch. 32, p. 1122)*:

$$e(t) = -N\frac{d\phi}{dt} = -N\omega\Phi_m\cos(\omega t) = 2\pi f N \Phi_m \sin\!\left(\omega t - \frac{\pi}{2}\right)$$

Notice two physical consequences directly from this derivative. First, the induced EMF lags the core flux by exactly $90^\circ$. Second, dividing the peak EMF $E_m = 2\pi f N \Phi_m$ by $\sqrt{2}$ yields the RMS **transformer EMF equation** *(Theraja Ch. 32, p. 1122)*:

$$E_1 = \frac{2\pi}{\sqrt{2}} f N_1 \Phi_m = 4.44\, f N_1 \Phi_m = 4.44\, f N_1 B_m A_c, \qquad E_2 = 4.44\, f N_2 \Phi_m$$

where $4.44 = \sqrt{2}\,\pi \approx 4.4429$ applies strictly to a pure sinusoidal waveform.

> [!info] Voltage-to-frequency ratio ($V/f$) and core saturation
> Rearranging the EMF equation gives $\Phi_m = E_1 / (4.44 f N_1) \propto V_1 / f$. Peak core flux density $B_m$ is fixed by the **applied voltage-to-frequency ratio**, not by the load current. Running a $60\text{ Hz}$ transformer on a $50\text{ Hz}$ supply at the same rated voltage increases $B_m$ by $60/50 = 1.20$ ($+20\%$), pushing the silicon steel into magnetic saturation and causing excessive magnetizing current and core heating. Connecting a transformer to steady DC ($f = 0$) produces zero counter-EMF, so current is limited only by the tiny winding resistance $R_1$ and destroys the coil. *(Theraja Ch. 32, p. 1123)*

### 1.2 Ideal transformer ratios and impedance reflection

An **ideal transformer** assumes zero winding resistance, zero leakage flux, zero core loss, and infinite core permeability. Because the same mutual flux links both windings, the induced EMFs equal the terminal voltages ($V_1 = E_1$, $V_2 = E_2$), and input apparent power equals output apparent power ($V_1 I_1 = V_2 I_2$). Defining the **turns ratio** $a = N_1 / N_2$ gives the ideal scaling laws[^turns-ratio] *(Theraja Ch. 32, pp. 1121-1123; Bird Ch. 21, p. 304)*:

$$a = \frac{N_1}{N_2} = \frac{E_1}{E_2} = \frac{V_1}{V_2} = \frac{I_2}{I_1}$$

If a load impedance $\mathbf{Z}_2 = \mathbf{V}_2 / \mathbf{I}_2$ connects across the secondary, the source looking into the primary sees an **equivalent referred impedance** $\mathbf{Z}_2'$:

$$\mathbf{Z}_2' = \frac{\mathbf{V}_1}{\mathbf{I}_1} = \frac{a\mathbf{V}_2}{\mathbf{I}_2 / a} = a^2 \mathbf{Z}_2$$

Stepping voltage down ($a > 1$) steps current up by $a$ and makes secondary impedances appear $a^2$ times larger when viewed from the high-voltage side.

> [!tip] Quick fact
> **Convention split on turns ratio ($a$ vs. $K$):** IEEE/ANSI texts and [[DC & AC machinery]] define the turns ratio as $a = N_1 / N_2 = V_1 / V_2$, so $\mathbf{Z}_2' = a^2 \mathbf{Z}_2$. B.L. Theraja defines the **voltage transformation ratio** as $K = N_2 / N_1 = V_2 / V_1 = 1/a$, so in Theraja's notation $\mathbf{Z}_2' = \mathbf{Z}_2 / K^2$. Always check which side is high-voltage: impedances referred to the **HV side** are always **larger** than on the LV side (multiply by $(V_{\text{HV}}/V_{\text{LV}})^2$). *(Theraja Ch. 32, p. 1123)*

### 1.3 Practical transformer on no-load

Even with the secondary open-circuited ($I_2 = 0$), a real transformer draws a small **no-load primary current** $I_0$ (typically $2\%$ to $5\%$ of rated full-load current) at a very low lagging power factor ($\cos\phi_0 \approx 0.15$ to $0.35$). This current decomposes into two orthogonal phasor components *(Theraja Ch. 32, pp. 1126-1127; Bird Ch. 21, p. 305)*:
- **Core-loss (working) component $I_w$:** In phase with applied voltage $V_1$, supplying hysteresis and eddy-current power $P_0 = V_1 I_0 \cos\phi_0 = V_1 I_w$.
- **Magnetizing component $I_\mu$:** In phase with core flux $\Phi_m$ (lagging $V_1$ by $90^\circ$). This component establishes the alternating magnetic field in the iron core.

$$I_w = I_0 \cos\phi_0 = \frac{P_0}{V_1}, \qquad I_\mu = I_0 \sin\phi_0 = \sqrt{I_0^2 - I_w^2}, \qquad I_0 = \sqrt{I_w^2 + I_\mu^2}$$

![[tx-01-core-shell-and-no-load-phasor.webp|480]]
*Figure 1.1: (a) Core-type single-loop construction vs. shell-type twin-loop construction; (b) no-load phasor diagram for Worked Example 1(b) showing core-loss current $I_w$ in phase with $V_1$ and magnetizing current $I_\mu$ in phase with flux $\Phi_m$. (Theraja Ch. 32, pp. 1118-1120, 1126)*

> [!example] Worked Example 1. EMF equation, peak flux density, and no-load current components
> **Problem.** (a) A single-phase transformer has $N_1 = 400$ primary turns and $N_2 = 1000$ secondary turns, with a net iron core cross-sectional area $A_c = 60\text{ cm}^2$. If the primary connects to a $520\text{ V}$, $50\text{ Hz}$ supply, calculate the induced secondary voltage $E_2$ and the peak flux density $B_m$ in the core *(Theraja Ch. 32, Ex. 32.3, pp. 1123-1124)*. (b) A $2200/200\text{ V}$ single-phase transformer draws a no-load primary current $I_0 = 0.60\text{ A}$ and absorbs $P_0 = 400\text{ W}$. Find the core-loss current $I_w$, magnetizing current $I_\mu$, and no-load power factor $\cos\phi_0$ *(Theraja Ch. 32, Ex. 32.9a, p. 1126)*.
>
> **Basis.** Pure sinusoidal supply ($E = 4.44 f N B_m A_c$); negligible no-load primary impedance drop ($E_1 \approx V_1$).
>
> **Step 1. Part (a) turns ratio and secondary induced EMF.**
> $$a = \frac{N_1}{N_2} = \frac{400}{1000} = 0.4000$$
> $$E_2 = \frac{E_1}{a} = \frac{520\text{ V}}{0.4000} = 1300\text{ V}$$
>
> **Step 2. Part (a) peak core flux density.**
> Convert net core area to square meters: $A_c = 60\text{ cm}^2 \times 10^{-4}\text{ m}^2/\text{cm}^2 = 6.0 \times 10^{-3}\text{ m}^2$.
> $$B_m = \frac{E_1}{4.44\, f N_1 A_c} = \frac{520\text{ V}}{(4.44)(50\text{ Hz})(400)(6.0 \times 10^{-3}\text{ m}^2)} = 0.9760\text{ T}$$
>
> **Step 3. Part (b) core-loss current and no-load power factor.**
> $$I_w = \frac{P_0}{V_1} = \frac{400\text{ W}}{2200\text{ V}} = 0.1818\text{ A}$$
> $$\cos\phi_0 = \frac{I_w}{I_0} = \frac{0.1818\text{ A}}{0.60\text{ A}} = 0.3030\text{ lagging} \quad (\phi_0 = 72.36^\circ)$$
>
> **Step 4. Part (b) magnetizing current.**
> $$I_\mu = \sqrt{I_0^2 - I_w^2} = \sqrt{(0.60\text{ A})^2 - (0.1818\text{ A})^2} = 0.5718\text{ A}$$
>
> > [!success] Answer
> > (a) $E_2 = 1300\text{ V}$, $B_m = 0.976\text{ T}$ ($\text{Wb/m}^2$). (b) $I_w = 0.182\text{ A}$, $I_\mu = 0.572\text{ A}$, $\cos\phi_0 = 0.303\text{ lagging}$.

## 2. Equivalent circuit and OC/SC shop tests

An ideal transformer cannot predict terminal voltage drop under load or winding heating. In a physical unit, copper windings have ohmic resistances ($R_1, R_2$), and a small fraction of flux created by each winding closes through air or oil rather than linking the other coil. That **leakage flux** acts like an uncoupled series inductance on each side, modeled as **leakage reactances** ($X_1, X_2$). Meanwhile, the finite core loss and magnetizing current sit in a shunt excitation branch consisting of core-loss resistance $R_c = V_1 / I_w$ in parallel with magnetizing reactance $X_m = V_1 / I_\mu$ *(Theraja Ch. 32, pp. 1134-1139; Bird Ch. 21, p. 312)*.

### 2.1 Exact T-circuit vs. approximate cantilever equivalent circuit

To eliminate the ideal transformer symbol and solve the network with ordinary AC circuit algebra from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], refer all secondary quantities to the primary side using $a = N_1 / N_2$ *(Theraja Ch. 32, pp. 1143-1145)*:

$$V_2' = a V_2, \qquad I_2' = \frac{I_2}{a}, \qquad R_2' = a^2 R_2, \qquad X_2' = a^2 X_2$$

In the exact T-equivalent circuit, the shunt branch ($R_c \parallel jX_m$) sits between $R_1 + jX_1$ and $R_2' + jX_2'$. Because $I_0$ is only $2\%$ to $5\%$ of rated current, moving the shunt branch directly to the input terminals introduces less than $0.1\%$ error in voltage drop while allowing $R_1$ and $R_2'$ (and $X_1$ and $X_2'$) to combine into a single series impedance *(Theraja Ch. 32, p. 1145)*:

$$R_{e1} = R_1 + a^2 R_2, \qquad X_{e1} = X_1 + a^2 X_2, \qquad Z_{e1} = \sqrt{R_{e1}^2 + X_{e1}^2}$$

Equivalently, referring primary quantities to the secondary side divides impedances by $a^2$:

$$R_{e2} = R_2 + \frac{R_1}{a^2} = \frac{R_{e1}}{a^2}, \qquad X_{e2} = X_2 + \frac{X_1}{a^2} = \frac{X_{e1}}{a^2}, \qquad Z_{e2} = \frac{Z_{e1}}{a^2}$$

### 2.2 Open-circuit (OC) and short-circuit (SC) tests

Testing a $500\text{ kVA}$ transformer at full physical load requires a $500\text{ kVA}$ load bank and wastes huge energy. Instead, two low-power shop tests isolate the shunt core parameters and series winding parameters separately *(Theraja Ch. 32, pp. 1146-1151)*:

1. **Open-circuit (no-load) test:** Leave the HV winding open and apply **rated voltage at rated frequency** to the LV winding (safer metering voltage and larger, easier-to-read no-load current). Because $I_0$ is tiny, primary copper loss $I_0^2 R_1$ is negligible, so the wattmeter reading $P_{oc}$ equals the **rated core (iron) loss** $P_i$:
   $$\cos\phi_0 = \frac{P_{oc}}{V_{oc} I_{oc}}, \qquad R_c = \frac{V_{oc}^2}{P_{oc}}, \qquad X_m = \frac{V_{oc}}{I_{oc}\sin\phi_0}$$
   *(These values are referenced to whichever side was energized, normally the LV side.)*

2. **Short-circuit test:** Short-circuit the LV winding with a thick, low-resistance jumper and apply a reduced voltage ($3\%$ to $10\%$ of rated HV voltage) to the HV winding until **rated HV current** flows (HV current is smaller and easier to control than LV current). Because core flux scales with voltage ($B_m \propto V$), core loss at $5\%$ voltage drops to roughly $0.05^2 = 0.25\%$ of rated core loss and vanishes. Thus $P_{sc}$ equals **full-load copper loss** $P_{\text{cu,FL}}$ (when $I_{sc} = I_{\text{FL}}$):
   $$Z_e = \frac{V_{sc}}{I_{sc}}, \qquad R_e = \frac{P_{sc}}{I_{sc}^2}, \qquad X_e = \sqrt{Z_e^2 - R_e^2}$$
   *(These values are referenced to whichever side held the meters, normally the HV side. If $I_{sc} \neq I_{\text{FL}}$, scale copper loss quadratically: $P_{\text{cu,FL}} = P_{sc}(I_{\text{FL}}/I_{sc})^2$.)*

> [!tip] Quick fact
> **Percentage (per-unit) impedance and short-circuit fault current:** Nameplates state equivalent resistance, reactance, and impedance as percentages of rated voltage at full load: $\%R = \frac{I_1 R_{e1}}{V_1}\times 100\%$, $\%X = \frac{I_1 X_{e1}}{V_1}\times 100\%$, and $\%Z = \sqrt{(\%R)^2 + (\%X)^2} = \frac{V_{sc,\text{FL}}}{V_{\text{rated}}}\times 100\%$. Percentage values are identical whether referred to primary or secondary! If a dead short occurs at the secondary terminals with stiff supply voltage, the steady-state symmetrical fault current is $I_{\text{fault}} = I_{\text{FL}} / Z_{\text{pu}} = I_{\text{FL}} \times (100 / \%Z)$. A $5\%$ impedance transformer allows $20\times$ rated current during a bolted fault. *(Theraja Ch. 32, pp. 1163-1165)*

![[tx-02-equivalent-circuit-oc-sc.webp|480]]
*Figure 2.1: (a) Approximate equivalent circuit referred to the LV primary side for Worked Example 2; (b) summary of Open-Circuit (LV) and Short-Circuit (HV) test conditions and parameter formulas. (Theraja Ch. 32, pp. 1146-1152)*

> [!example] Worked Example 2. Equivalent circuit parameters and loaded terminal voltage from OC and SC tests
> **Problem.** A $200/400\text{ V}$, $50\text{ Hz}$ single-phase step-up transformer yields the following shop test data: OC test on the LV (primary) side: $V_{oc} = 200\text{ V}$, $I_{oc} = 0.70\text{ A}$, $P_{oc} = 70\text{ W}$; SC test on the HV (secondary) side: $V_{sc} = 15\text{ V}$, $I_{sc} = 10\text{ A}$, $P_{sc} = 85\text{ W}$. (a) Determine the approximate equivalent circuit parameters referred to the LV primary side. (b) Estimate the secondary terminal voltage $V_2$ when supplying a $5\text{ kW}$ load at $0.80$ lagging power factor with $V_1 = 200\text{ V}$ *(Theraja Ch. 32, Ex. 32.36, p. 1152)*.
>
> **Basis.** Approximate cantilever equivalent circuit; primary is the $200\text{ V}$ LV side and secondary is the $400\text{ V}$ HV side, so $a = N_1/N_2 = 200/400 = 0.50$.
>
> **Step 1. Shunt core branch from OC test (already on LV primary side).**
> $$\cos\phi_0 = \frac{P_{oc}}{V_{oc} I_{oc}} = \frac{70\text{ W}}{(200\text{ V})(0.70\text{ A})} = 0.5000 \implies \sin\phi_0 = \sqrt{1 - 0.5^2} = 0.8660$$
> $$I_w = I_{oc}\cos\phi_0 = (0.70\text{ A})(0.5000) = 0.3500\text{ A}, \qquad I_\mu = I_{oc}\sin\phi_0 = (0.70\text{ A})(0.8660) = 0.6062\text{ A}$$
> $$R_c = \frac{V_{oc}}{I_w} = \frac{200\text{ V}}{0.3500\text{ A}} = 571.4\ \Omega, \qquad X_m = \frac{V_{oc}}{I_\mu} = \frac{200\text{ V}}{0.6062\text{ A}} = 329.9\ \Omega$$
>
> **Step 2. Series winding impedance from SC test (measured on HV secondary side).**
> $$Z_{e2} = \frac{V_{sc}}{I_{sc}} = \frac{15\text{ V}}{10\text{ A}} = 1.500\ \Omega$$
> $$R_{e2} = \frac{P_{sc}}{I_{sc}^2} = \frac{85\text{ W}}{(10\text{ A})^2} = 0.8500\ \Omega$$
> $$X_{e2} = \sqrt{Z_{e2}^2 - R_{e2}^2} = \sqrt{(1.500\ \Omega)^2 - (0.8500\ \Omega)^2} = 1.236\ \Omega$$
>
> **Step 3. Refer series parameters to the LV primary side ($a = 0.50$).**
> $$R_{e1} = a^2 R_{e2} = (0.50)^2(0.8500\ \Omega) = 0.2125\ \Omega$$
> $$X_{e1} = a^2 X_{e2} = (0.50)^2(1.236\ \Omega) = 0.3090\ \Omega$$
> $$Z_{e1} = a^2 Z_{e2} = (0.50)^2(1.500\ \Omega) = 0.3750\ \Omega$$
>
> **Step 4. Secondary terminal voltage at $5\text{ kW}$, $0.80$ lagging PF ($\sin\phi_2 = 0.60$).**
> Using nominal $E_2 = 400\text{ V}$ to find load current:
> $$I_2 \approx \frac{P_{\text{load}}}{E_2 \cos\phi_2} = \frac{5000\text{ W}}{(400\text{ V})(0.80)} = 15.625\text{ A}$$
> $$\Delta V_2 \approx I_2(R_{e2}\cos\phi_2 + X_{e2}\sin\phi_2) = 15.625\text{ A}\left[(0.8500\ \Omega)(0.80) + (1.236\ \Omega)(0.60)\right] = 22.21\text{ V}$$
> $$V_2 = E_2 - \Delta V_2 = 400\text{ V} - 22.21\text{ V} = 377.8\text{ V}$$
>
> > [!success] Answer
> > (a) Referred to LV primary: $R_c = 571.4\ \Omega$, $X_m = 329.9\ \Omega$, $R_{e1} = 0.2125\ \Omega$, $X_{e1} = 0.3090\ \Omega$. (b) $V_2 = 377.8\text{ V}$.

## 3. Phasor diagrams and voltage regulation

When a transformer picks up load current $I_2$, internal voltage drops across $R_{e2}$ and $jX_{e2}$ cause the secondary terminal voltage $V_2$ to differ from its no-load value $E_2 = V_{2,\text{NL}}$. Applying KVL around the secondary-referred loop yields the exact phasor equation *(Theraja Ch. 32, pp. 1140-1141)*:

$$\mathbf{E}_2 = \mathbf{V}_2 + \mathbf{I}_2(R_{e2} + jX_{e2})$$

Taking terminal voltage $\mathbf{V}_2 = V_2\angle 0^\circ$ as reference and letting $\mathbf{I}_2 = I_2\angle(-\phi_2)$ for a lagging load ($\phi_2 > 0$) or $\mathbf{I}_2 = I_2\angle(+\phi_2)$ for a leading load, the exact magnitude of no-load voltage is *(Theraja Ch. 32, p. 1141)*:

$$E_2 = \sqrt{(V_2 + I_2 R_{e2}\cos\phi_2 \pm I_2 X_{e2}\sin\phi_2)^2 + (I_2 X_{e2}\cos\phi_2 \mp I_2 R_{e2}\sin\phi_2)^2}$$

Because the quadrature (vertical) term is small compared to $V_2$ in power transformers, projecting $\mathbf{E}_2$ onto the $\mathbf{V}_2$ axis gives the standard **approximate voltage drop**:

$$\Delta V_2 = E_2 - V_2 \approx I_2(R_{e2}\cos\phi_2 \pm X_{e2}\sin\phi_2)$$

Use the **$+$ sign for lagging (inductive) power factors** and the **$-$ sign for leading (capacitive) power factors**.

> [!info] Voltage regulation (VR)
> **Voltage regulation** measures the fractional change in secondary terminal voltage from no-load to full-load (at constant primary voltage and fixed load power factor), expressed as a percentage. Under the **IEEE/ANSI standard**[^vr-convention] ("regulation up", denominator = rated full-load voltage $V_{2,\text{FL}}$):
> $$\text{VR}_{\text{IEEE}} = \frac{V_{2,\text{NL}} - V_{2,\text{FL}}}{V_{2,\text{FL}}} \times 100\%$$
> Under the **British/Theraja convention** ("regulation down", denominator = no-load voltage $E_2 = V_{2,\text{NL}}$):
> $$\text{VR}_{\text{down}} = \frac{E_2 - V_2}{E_2} \times 100\%$$
> For typical transformers ($\text{VR} = 1\%$ to $6\%$), the two definitions differ by less than $0.15$ percentage points, and the approximate formula in percentage resistance and reactance is identical in form[^vr-convention]:
> $$\text{VR} \approx x(\%R \cos\phi_2 \pm \%X \sin\phi_2) = \frac{I_2(R_{e2}\cos\phi_2 \pm X_{e2}\sin\phi_2)}{V_2} \times 100\%$$
> *(Theraja Ch. 32, pp. 1157-1158, 1163; Bird Ch. 21, p. 313)*

### 3.1 Conditions for maximum and zero voltage regulation

Differentiating $\text{VR}(\phi) = \%R\cos\phi + \%X\sin\phi$ (where $\phi > 0$ is lagging and $\phi < 0$ is leading) with respect to $\phi$ reveals two critical operating points *(Theraja Ch. 32, pp. 1141-1142, 1163)*:

1. **Maximum positive voltage regulation** occurs at a **lagging** power factor where $d(\text{VR})/d\phi = -\%R\sin\phi + \%X\cos\phi = 0$:
   $$\tan\phi_{\max} = \frac{X_{e2}}{R_{e2}} = \frac{\%X}{\%R}, \qquad \cos\phi_{\max} = \frac{R_{e2}}{Z_{e2}}\text{ (lagging)}, \qquad \text{VR}_{\max} = \%Z = \sqrt{(\%R)^2 + (\%X)^2}$$
   Physically, maximum drop occurs when the load phase angle matches the transformer's own internal impedance angle, aligning the voltage drop phasor $\mathbf{I}_2\mathbf{Z}_{e2}$ directly with $\mathbf{V}_2$.

2. **Zero voltage regulation** ($\text{VR} = 0$, so $V_{2,\text{FL}} = V_{2,\text{NL}}$) occurs only at a **leading** power factor where $\%R\cos\phi - \%X\sin\phi = 0$:
   $$\tan\phi_{\text{zero}} = \frac{R_{e2}}{X_{e2}} = \frac{\%R}{\%X}, \qquad \cos\phi_{\text{zero}} = \frac{X_{e2}}{Z_{e2}}\text{ (leading)}$$
   At any leading power factor more capacitive than $\cos\phi_{\text{zero}}$ (larger leading angle $\phi$), the voltage regulation turns **negative**, meaning the secondary terminal voltage actually rises above no-load voltage under load.

> [!tip] Quick fact
> **Quick check on $\text{VR}_{\max}$ vs. $\text{VR} = 0$:** Notice that $\cos\phi_{\max} = \%R/\%Z$ (lagging) and $\cos\phi_{\text{zero}} = \%X/\%Z$ (leading) are complementary angles ($\phi_{\max} + \phi_{\text{zero}} = 90^\circ$). Because power transformers have $X_e \gg R_e$, maximum drop occurs at a low lagging PF (around $0.2$ to $0.5$), whereas zero regulation occurs at a high leading PF (around $0.85$ to $0.98$). *(Theraja Ch. 32, pp. 1142, 1163)*

![[tx-03-phasor-and-regulation-vs-pf.webp|480]]
*Figure 3.1: (a) On-load phasor diagram for a lagging load showing the geometric projection $\Delta V \approx I_2(R_{e2}\cos\phi_2 + X_{e2}\sin\phi_2)$; (b) full-load voltage regulation versus load phase angle for Worked Example 3 ($\%R = 2.5\%$, $\%X = 5.0\%$). (Theraja Ch. 32, pp. 1140-1142)*

> [!example] Worked Example 3. Voltage regulation across power factors, maximum VR, and zero VR
> **Problem.** A single-phase transformer has a full-load percentage resistance drop $\%R = 2.5\%$ and percentage reactance drop $\%X = 5.0\%$. Determine: (a) full-load voltage regulation at $0.80$ lagging PF, unity PF, and $0.80$ leading PF; (b) the lagging power factor at which regulation is maximum and the value of $\text{VR}_{\max}$; and (c) the leading power factor that produces zero voltage regulation *(Theraja Ch. 32, Ex. 32.23, pp. 1141-1142, extended)*.
>
> **Basis.** Approximate full-load voltage regulation formula $\text{VR} = \%R\cos\phi \pm \%X\sin\phi$.
>
> **Step 1. Part (a) regulation at $0.80$ lagging, unity, and $0.80$ leading PF.**
> For $\cos\phi = 0.80$, $\sin\phi = \sqrt{1 - 0.80^2} = 0.60$.
> $$\text{VR}_{0.8\text{ lag}} = (2.5\%)(0.80) + (5.0\%)(0.60) = 2.00\% + 3.00\% = +5.00\%$$
> $$\text{VR}_{\text{unity}} = (2.5\%)(1.00) + (5.0\%)(0) = +2.50\%$$
> $$\text{VR}_{0.8\text{ lead}} = (2.5\%)(0.80) - (5.0\%)(0.60) = 2.00\% - 3.00\% = -1.00\%$$
>
> **Step 2. Part (b) maximum regulation and its lagging power factor.**
> $$\tan\phi_{\max} = \frac{\%X}{\%R} = \frac{5.0\%}{2.5\%} = 2.000 \implies \phi_{\max} = \arctan(2.000) = 63.43^\circ$$
> $$\text{PF}_{\max} = \cos(63.43^\circ) = 0.4472\text{ lagging}$$
> $$\text{VR}_{\max} = \%Z = \sqrt{(2.5\%)^2 + (5.0\%)^2} = 5.590\%$$
>
> **Step 3. Part (c) zero voltage regulation power factor.**
> $$\tan\phi_{\text{zero}} = \frac{\%R}{\%X} = \frac{2.5\%}{5.0\%} = 0.5000 \implies \phi_{\text{zero}} = \arctan(0.5000) = 26.57^\circ$$
> $$\text{PF}_{\text{zero}} = \cos(26.57^\circ) = 0.8944\text{ leading}$$
>
> > [!success] Answer
> > (a) $\text{VR} = +5.00\%$ ($0.80$ lag), $+2.50\%$ (unity), $-1.00\%$ ($0.80$ lead). (b) $\text{VR}_{\max} = 5.59\%$ at $\text{PF} = 0.447$ lagging. (c) Zero regulation occurs at $\text{PF} = 0.894$ leading.

## 4. Transformer losses and efficiency

Because a transformer has no rotating shaft, its losses are purely electromagnetic and thermal and fall into two groups *(Theraja Ch. 32, pp. 1169-1170)*:

1. **Core (iron) loss $P_i$ (constant loss):** Occurs in the silicon-steel core whenever the primary is energized at rated voltage and frequency, regardless of load current. It sums **hysteresis loss** and **eddy-current loss** *(Theraja Ch. 32, pp. 1148-1149)*:
   $$P_i = P_h + P_e = k_h f B_m^{1.6} + k_e f^2 B_m^2 t^2$$
   At constant peak flux density $B_m$ (meaning $V/f$ is held constant), $P_i = A f + B f^2$, so dividing by frequency gives a straight line: $P_i / f = A + B f$. Measuring core loss at two frequencies separates hysteresis ($Af$) from eddy-current loss ($Bf^2$).

2. **Copper (winding $I^2R$) loss $P_{\text{cu}}$ (variable loss):** Occurs in the primary and secondary conductors and scales with the **square of load current**, hence with the square of the load fraction $x = S / S_{\text{rated}}$:
   $$P_{\text{cu}}(x) = I_1^2 R_{e1} = I_2^2 R_{e2} = x^2 P_{\text{cu,FL}}$$

> [!tip] Quick fact
> **Why are transformers rated in kVA instead of kW?** Copper loss depends on current ($I^2 R$), and core loss depends on voltage ($V^2 / R_c$). Neither loss depends on the load power factor $\cos\phi$. Because total heat generation (and insulation temperature rise) is governed by apparent power $S = VI$, manufacturers rate transformers in **kVA** rather than kW. *(Theraja Ch. 32, p. 1151)*

### 4.1 Commercial efficiency and the condition for maximum efficiency

At any fractional load $x = S / S_{\text{rated}}$ and load power factor $\cos\phi$, the **commercial (ordinary) efficiency** is *(Theraja Ch. 32, p. 1170)*:

$$\eta = \frac{P_{\text{out}}}{P_{\text{in}}} = \frac{x S_{\text{rated}} \cos\phi}{x S_{\text{rated}} \cos\phi + P_i + x^2 P_{\text{cu,FL}}} \times 100\%$$

Dividing numerator and denominator by $x$ puts the loss ratio in the form $\frac{P_i}{x} + x P_{\text{cu,FL}}$. Differentiating with respect to $x$ and setting the derivative to zero shows that efficiency peaks when **variable copper loss equals constant core loss** *(Theraja Ch. 32, p. 1170)*:

$$-\frac{P_i}{x^2} + P_{\text{cu,FL}} = 0 \implies x_{\max} = \sqrt{\frac{P_i}{P_{\text{cu,FL}}}}, \qquad S_{\max} = S_{\text{rated}}\sqrt{\frac{P_i}{P_{\text{cu,FL}}}}$$

At $x = x_{\max}$, total loss is simply $2 P_i$, so:

$$\eta_{\max} = \frac{S_{\max}\cos\phi}{S_{\max}\cos\phi + 2 P_i} \times 100\%$$

Notice that $x_{\max}$ depends **only** on the loss ratio $P_i / P_{\text{cu,FL}}$, not on power factor, whereas the peak value $\eta_{\max}$ is highest at unity power factor ($\cos\phi = 1$).

### 4.2 All-day (energy) efficiency of distribution transformers

Power transformers in generating stations operate near full load and are switched out during low-demand periods, so designers tune them for maximum efficiency near $75\%$ to $85\%$ load. Distribution transformers, by contrast, stay energized $24\text{ hours}$ a day even when residential demand drops near zero overnight. Their economic performance is judged by **all-day (energy) efficiency** *(Theraja Ch. 32, pp. 1181-1182; Bird Ch. 21, p. 316)*:

$$\eta_{\text{all-day}} = \frac{\text{Output energy over 24 h (kWh)}}{\text{Output energy (kWh)} + 24 P_i + \sum_{k} P_{\text{cu},k}\, t_k} \times 100\%$$

Because $24 P_i$ accumulates continuously all day, distribution transformers are built with low core loss ($P_i < P_{\text{cu,FL}}$) so that peak efficiency occurs around $50\%$ to $60\%$ of full load.

![[tx-04-losses-and-efficiency-curves.webp|480]]
*Figure 4.1: (a) Commercial efficiency versus fraction of full load at $\text{PF} = 1.0, 0.80, 0.60$ for Worked Example 4(b), which peaks at $x_{\max} = 93.5\%$ where $P_{\text{cu}} = P_i$; (b) 24-hour core and copper energy-loss breakdown for Worked Example 5. (Theraja Ch. 32, pp. 1170-1182)*

> [!example] Worked Example 4. Core-loss separation, maximum efficiency, and part-load efficiency
> **Problem.** (a) At constant peak flux density, a transformer has a core loss of $52\text{ W}$ at $40\text{ Hz}$ and $90\text{ W}$ at $60\text{ Hz}$. Compute the hysteresis loss and eddy-current loss at $50\text{ Hz}$ *(Theraja Ch. 32, Ex. 32.29, p. 1148)*. (b) A $150\text{ kVA}$, $11000/230\text{ V}$, $50\text{ Hz}$ single-phase transformer has a core loss $P_i = 1.4\text{ kW}$ and full-load copper loss $P_{\text{cu,FL}} = 1.6\text{ kW}$. Find (i) the kVA load for maximum efficiency and $\eta_{\max}$ at unity PF, and (ii) the efficiency at half full load and $0.80$ leading PF[^ex32-61] *(Theraja Ch. 32, Ex. 32.61, pp. 1170-1171)*.
>
> **Basis.** Constant $B_m$ implies $P_i/f = A + Bf$; commercial efficiency uses $P_{\text{cu}}(x) = x^2 P_{\text{cu,FL}}$.
>
> **Step 1. Part (a) linear separation of core losses.**
> At $40\text{ Hz}$: $P_i / f = 52\text{ W} / 40\text{ Hz} = 1.30\text{ W/Hz} = A + 40 B$.
> At $60\text{ Hz}$: $P_i / f = 90\text{ W} / 60\text{ Hz} = 1.50\text{ W/Hz} = A + 60 B$.
> Subtracting the two equations:
> $$20 B = 1.50 - 1.30 = 0.20 \implies B = 0.0100\text{ W/Hz}^2$$
> $$A = 1.30 - 40(0.0100) = 0.9000\text{ W/Hz}$$
> At $f = 50\text{ Hz}$:
> $$P_h = A f = (0.9000\text{ W/Hz})(50\text{ Hz}) = 45.0\text{ W}$$
> $$P_e = B f^2 = (0.0100\text{ W/Hz}^2)(50\text{ Hz})^2 = 25.0\text{ W}$$
>
> **Step 2. Part (b)(i) load and value of maximum efficiency at unity PF.**
> $$x_{\max} = \sqrt{\frac{P_i}{P_{\text{cu,FL}}}} = \sqrt{\frac{1.4\text{ kW}}{1.6\text{ kW}}} = 0.9354$$
> $$S_{\max} = x_{\max} S_{\text{rated}} = (0.9354)(150\text{ kVA}) = 140.31\text{ kVA}$$
> $$\eta_{\max} = \frac{(140.31\text{ kVA})(1.0)}{(140.31\text{ kVA})(1.0) + 2(1.4\text{ kW})} \times 100\% = \frac{140.31\text{ kW}}{143.11\text{ kW}} \times 100\% = 98.04\%$$
>
> **Step 3. Part (b)(ii) efficiency at half full load ($x = 0.50$) and $0.80$ leading PF.**
> $$P_{\text{out}} = (0.50)(150\text{ kVA})(0.80) = 60.00\text{ kW}$$
> $$P_{\text{cu}} = (0.50)^2(1.6\text{ kW}) = 0.40\text{ kW}$$
> $$\eta = \frac{60.00\text{ kW}}{60.00\text{ kW} + 1.40\text{ kW} + 0.40\text{ kW}} \times 100\% = \frac{60.00}{61.80} \times 100\% = 97.09\%$$
>
> > [!success] Answer
> > (a) At $50\text{ Hz}$: $P_h = 45.0\text{ W}$, $P_e = 25.0\text{ W}$ ($P_i = 70.0\text{ W}$). (b) $S_{\max} = 140.3\text{ kVA}$ with $\eta_{\max} = 98.04\%$ at unity PF; at half load and $0.80$ leading PF, $\eta = 97.09\%$.

> [!example] Worked Example 5. 24-hour all-day efficiency of a distribution transformer
> **Problem.** Find the all-day efficiency of a $500\text{ kVA}$ distribution transformer with full-load copper loss $P_{\text{cu,FL}} = 4.5\text{ kW}$ and constant core loss $P_i = 3.5\text{ kW}$ serving the following 24-hour duty cycle: $400\text{ kW}$ at $0.80$ PF for $6\text{ h}$; $300\text{ kW}$ at $0.75$ PF for $10\text{ h}$; $100\text{ kW}$ at $0.80$ PF for $4\text{ h}$; and no-load for $4\text{ h}$ *(Theraja Ch. 32, Ex. 32.78, pp. 1181-1182)*.
>
> **Basis.** Copper loss scales with **kVA** squared (not kW squared), so convert each block's kW to kVA via $S = P / \text{PF}$ first; iron loss runs for all $24\text{ h}$.
>
> **Step 1. Convert each load block to kVA and compute copper loss.**
> - Block 1 ($6\text{ h}$): $S_1 = 400 / 0.80 = 500\text{ kVA}$ ($x_1 = 1.00$), $P_{\text{cu},1} = 4.5(1.00)^2 = 4.500\text{ kW}$, $E_{\text{cu},1} = (6\text{ h})(4.500\text{ kW}) = 27.00\text{ kWh}$.
> - Block 2 ($10\text{ h}$): $S_2 = 300 / 0.75 = 400\text{ kVA}$ ($x_2 = 0.80$), $P_{\text{cu},2} = 4.5(0.80)^2 = 2.880\text{ kW}$, $E_{\text{cu},2} = (10\text{ h})(2.880\text{ kW}) = 28.80\text{ kWh}$.
> - Block 3 ($4\text{ h}$): $S_3 = 100 / 0.80 = 125\text{ kVA}$ ($x_3 = 0.25$), $P_{\text{cu},3} = 4.5(0.25)^2 = 0.2813\text{ kW}$, $E_{\text{cu},3} = (4\text{ h})(0.2813\text{ kW}) = 1.125\text{ kWh}$.
> - Block 4 ($4\text{ h}$): $S_4 = 0\text{ kVA}$, $E_{\text{cu},4} = 0\text{ kWh}$.
>
> **Step 2. Sum 24-hour output energy and energy losses.**
> $$E_{\text{out}} = (6)(400) + (10)(300) + (4)(100) + 0 = 2400 + 3000 + 400 = 5800\text{ kWh}$$
> $$E_{\text{cu}} = 27.00 + 28.80 + 1.125 = 56.925\text{ kWh}$$
> $$E_{\text{iron}} = (24\text{ h})(3.5\text{ kW}) = 84.00\text{ kWh}$$
>
> **Step 3. Compute all-day efficiency.**
> $$\eta_{\text{all-day}} = \frac{5800\text{ kWh}}{5800\text{ kWh} + 84.00\text{ kWh} + 56.925\text{ kWh}} \times 100\% = \frac{5800}{5940.925} \times 100\% = 97.63\%$$
>
> > [!success] Answer
> > $\eta_{\text{all-day}} = 97.63\%$ ($E_{\text{out}} = 5800\text{ kWh}$, $E_{\text{iron}} = 84.0\text{ kWh}$, $E_{\text{cu}} = 56.93\text{ kWh}$).

## 5. Autotransformers and parallel operation of single-phase transformers

### 5.1 Autotransformers: conductive vs. inductive power and copper saving

An **autotransformer** replaces two electrically isolated windings with a single continuous tapped winding wound on one laminated core. Part of the winding (the **common winding**) is shared by both input and output circuits, carrying only the difference current $I_2 - I_1$ (for a step-down unit with $V_H > V_L$). Because the primary and secondary are wired together, power flows to the load by two mechanisms simultaneously *(Theraja Ch. 32, pp. 1187-1189; Bird Ch. 21, pp. 319-320)*:

$$S_{\text{cond}} = \frac{V_L}{V_H}\, S_{\text{auto}}, \qquad S_{\text{ind}} = \left(1 - \frac{V_L}{V_H}\right) S_{\text{auto}}$$

Only the **inductively transferred** fraction $S_{\text{ind}}$ passes through magnetic transformation in the core; the conductive fraction flows directly through copper conductors. As a result, compared to a two-winding transformer of the same kVA rating and voltage ratio, an autotransformer requires less copper, has lower losses, and exhibits lower voltage regulation:

$$\frac{\text{Weight of copper in autotransformer}}{\text{Weight of copper in 2-winding transformer}} = 1 - \frac{V_L}{V_H}, \qquad \text{Copper saving} = \frac{V_L}{V_H} \times 100\%$$

When converting an existing two-winding transformer (rated $S_{2\text{w}}$ with winding voltages $V_a, V_b$) into an **additive-polarity autotransformer** ($V_H = V_a + V_b$), its windings can still carry their full original rated currents and increase total kVA capacity by the ratio $V_H / (V_H - V_L)$:

$$S_{\text{auto}} = S_{2\text{w}} \left(\frac{V_H}{V_H - V_L}\right) = S_{2\text{w}} \left(1 + \frac{V_L}{V_{\text{series}}}\right)$$

> [!warning] Autotransformer safety limitation
> Because primary and secondary share a direct metallic path, an autotransformer provides **no galvanic isolation**. If the common winding opens accidentally on a high-ratio step-down autotransformer, the full high-side voltage $V_H$ appears directly across the low-voltage load terminals. For this reason, autotransformers are restricted to near-unity voltage ratios ($V_L / V_H \ge 0.5$, such as substation tie transformers, voltage regulators, and reduced-voltage motor starters). *(Theraja Ch. 32, p. 1189; Bird Ch. 21, p. 320)*

### 5.2 Parallel operation of single-phase transformers

Industrial substations routinely connect two or more transformers in parallel to share growing loads or provide $N-1$ redundancy. Four conditions govern safe parallel operation *(Theraja Ch. 32, pp. 1194-1197)*:
1. **Same polarity (essential):** Connecting opposite polarities puts the two secondary EMFs in series around a closed dead-short loop ($2E_2$). That dead short drives severe circulating current that trips protection or damages windings.
2. **Same no-load voltage ratio (essential):** Unequal turns ratios drive a continuous no-load circulating current $I_c = (E_A - E_B) / (\mathbf{Z}_A + \mathbf{Z}_B)$ that heats both units even with zero external load.
3. **Same per-unit (percentage) impedance on each unit's own kVA base (desirable):** Ensures each transformer shares load strictly in proportion to its kVA rating so neither overloads before the other reaches full load.
4. **Same $X/R$ ratio (desirable):** Ensures both units operate at the same power factor as the load so no extra reactive current circulates between them.

When two parallel units share the **same voltage ratio** ($E_A = E_B$), they experience identical terminal voltage drops ($\mathbf{I}_A \mathbf{Z}_A = \mathbf{I}_B \mathbf{Z}_B$), so load currents divide **inversely with impedance** ($\mathbf{I}_A / \mathbf{I}_B = \mathbf{Z}_B / \mathbf{Z}_A$). Under the IEEE complex power convention ($\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$), the complex kVA carried by each unit is *(Theraja Ch. 32, pp. 1196-1199)*:

$$\mathbf{S}_A = \mathbf{S}_L \left(\frac{\mathbf{Z}_B}{\mathbf{Z}_A + \mathbf{Z}_B}\right)^*, \qquad \mathbf{S}_B = \mathbf{S}_L \left(\frac{\mathbf{Z}_A}{\mathbf{Z}_A + \mathbf{Z}_B}\right)^*$$

where $\mathbf{Z}_A$ and $\mathbf{Z}_B$ must be expressed in ohms on the same voltage side, or in percentage/per-unit values converted to a **common kVA base** via $\%Z_{\text{new}} = \%Z_{\text{old}} \times (S_{\text{base}} / S_{\text{unit}})$.

![[tx-05-autotransformer-and-parallel.webp|480]]
*Figure 5.1: (a) Step-down autotransformer ($13.8/11.5\text{ kV}$, $600\text{ kVA}$) showing series and common winding currents from Worked Example 6(a); (b) parallel equivalent impedance network for Worked Example 6(b) showing inverse-impedance sharing. (Theraja Ch. 32, pp. 1191-1192, 1199)*

> [!example] Worked Example 6. Autotransformer reconnection and parallel transformer load sharing
> **Problem.** (a) A $100\text{ kVA}$, $11500/2300\text{ V}$ two-winding transformer is reconnected as a step-down additive autotransformer supplying $11500\text{ V}$ from a $13800\text{ V}$ line. Find its new kVA rating, conductive power, inductive power, and percentage copper saving *(Theraja Ch. 32, Ex. 32.94, pp. 1191-1192)*. (b) A $500\text{ kVA}$ transformer A with impedance $(1 + j5)\%$ is connected in parallel with a $250\text{ kVA}$ transformer B with impedance $(1.5 + j4)\%$. Both have the same no-load voltage ratio ($400\text{ V}$ secondary). Find the kVA and power factor supplied by each unit to a $750\text{ kVA}$ load at $0.80$ lagging PF[^ex32-102] *(Theraja Ch. 32, Ex. 32.102, p. 1199)*.
>
> **Basis.** Part (a): winding rated currents remain unchanged from the two-winding ratings. Part (b): convert both percentage impedances to a common $500\text{ kVA}$ base and apply complex current division under IEEE $\mathbf{S} = P + jQ$.
>
> **Step 1. Part (a) original winding currents and autotransformer kVA.**
> $$I_{2.3\text{kV}} = \frac{100,000\text{ VA}}{2300\text{ V}} = 43.48\text{ A}, \qquad I_{11.5\text{kV}} = \frac{100,000\text{ VA}}{11,500\text{ V}} = 8.70\text{ A}$$
> In the $13800/11500\text{ V}$ step-down connection, the $2300\text{ V}$ winding is the series winding carrying input current $I_1 = 43.48\text{ A}$:
> $$S_{\text{auto}} = V_H I_1 = (13.8\text{ kV})(43.48\text{ A}) = 600.0\text{ kVA}$$
> $$S_{\text{cond}} = \frac{V_L}{V_H} S_{\text{auto}} = \left(\frac{11,500\text{ V}}{13,800\text{ V}}\right)(600.0\text{ kVA}) = 500.0\text{ kVA}$$
> $$S_{\text{ind}} = S_{\text{auto}} - S_{\text{cond}} = 600.0 - 500.0 = 100.0\text{ kVA} \quad (\text{equals original } S_{2\text{w}})$$
> $$\text{Copper saving} = \frac{11,500}{13,800} \times 100\% = 83.33\%$$
>
> **Step 2. Part (b) convert impedances to a common $500\text{ kVA}$ base.**
> $$\mathbf{Z}_A = (1.0 + j5.0)\% = 5.099\angle 78.69^\circ\%$$
> $$\mathbf{Z}_B = \left(\frac{500\text{ kVA}}{250\text{ kVA}}\right)(1.5 + j4.0)\% = (3.0 + j8.0)\% = 8.544\angle 69.44^\circ\%$$
> $$\mathbf{Z}_A + \mathbf{Z}_B = (4.0 + j13.0)\% = 13.601\angle 72.90^\circ\%$$
>
> **Step 3. Part (b) complex kVA shared by each unit ($\mathbf{S}_L = 750\angle +36.87^\circ\text{ kVA}$).**
> $$\mathbf{S}_A = (750\angle 36.87^\circ)\left(\frac{8.544\angle 69.44^\circ}{13.601\angle 72.90^\circ}\right)^* = (750\angle 36.87^\circ)(0.6282\angle +3.45^\circ) = 471.1\angle 40.32^\circ\text{ kVA}$$
> $$\text{PF}_A = \cos(40.32^\circ) = 0.7624\text{ lagging} \qquad (P_A = 359.2\text{ kW},\ Q_A = 304.9\text{ kVAR})$$
> $$\mathbf{S}_B = (750\angle 36.87^\circ)\left(\frac{5.099\angle 78.69^\circ}{13.601\angle 72.90^\circ}\right)^* = (750\angle 36.87^\circ)(0.3749\angle -5.79^\circ) = 281.2\angle 31.08^\circ\text{ kVA}$$
> $$\text{PF}_B = \cos(31.08^\circ) = 0.8565\text{ lagging} \qquad (P_B = 240.8\text{ kW},\ Q_B = 145.1\text{ kVAR})$$
> Notice that unit B ($250\text{ kVA}$ rating) carries $281.2\text{ kVA}$ ($12.5\%$ overloaded) because its percentage impedance ($4.27\%$) is smaller than unit A's ($5.10\%$).
>
> > [!success] Answer
> > (a) $S_{\text{auto}} = 600\text{ kVA}$ ($500\text{ kVA}$ conductive, $100\text{ kVA}$ inductive; $83.3\%$ copper saving). (b) Unit A carries $471.1\text{ kVA}$ at $0.762$ lagging PF; Unit B carries $281.2\text{ kVA}$ at $0.857$ lagging PF.

## 6. Three-phase banks and instrument transformers

Three-phase power transformation uses either a single three-limb core unit (smaller footprint, lower cost, lighter weight) or a **bank of three identical single-phase transformers** (easier spare-unit replacement). Every balanced three-phase calculation builds directly on the line-to-phase rules from [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]]: $V_L = \sqrt{3}V_{\text{ph}}$ and $I_L = I_{\text{ph}}$ in Wye ($Y$), and $V_L = V_{\text{ph}}$ and $I_L = \sqrt{3}I_{\text{ph}}$ in Delta ($\Delta$), with total apparent power $S_{3\phi} = \sqrt{3} V_L I_L = 3 V_{\text{ph}} I_{\text{ph}}$ *(Theraja Ch. 33, pp. 1212-1217)*.

### 6.1 The four standard three-phase connections

Let $a_{\text{ph}} = N_1 / N_2 = V_{\text{ph1}} / V_{\text{ph2}}$ be the **per-phase (winding) turns ratio** of each phase leg. The **line-to-line voltage ratio** $V_{L1} / V_{L2}$ depends on how the windings are wired *(Theraja Ch. 33, pp. 1214-1217; Bird Ch. 21, pp. 321-322)*:

| Connection | Line Voltage Ratio $V_{L1}/V_{L2}$ | Phase Shift | Key Electrical Property | Primary Application |
| :--- | :--- | :--- | :--- | :--- |
| $Y$-$Y$ | $a_{\text{ph}}$ | $0^\circ$ | Neutral shifts on unbalanced loads; third harmonics distort voltage unless neutral is grounded or tertiary $\Delta$ added | High-voltage, small-kVA balanced loads |
| $\Delta$-$\Delta$ | $a_{\text{ph}}$ | $0^\circ$ | No neutral; circulates third harmonics cleanly; can run in **open-delta ($V$-$V$)** if one unit fails | Large low-voltage industrial loads |
| $\Delta$-$Y$ | $a_{\text{ph}} / \sqrt{3}$ | $\pm 30^\circ$ | $\Delta$ primary traps third harmonics; $Y$ secondary provides a grounded neutral for 4-wire service | Generator step-up and distribution step-down ($13.8\text{ kV}$ to $400/230\text{ V}$) |
| $Y$-$\Delta$ | $\sqrt{3}\, a_{\text{ph}}$ | $\pm 30^\circ$ | $Y$ primary lowers HV insulation stress ($V_L/\sqrt{3}$); $\Delta$ secondary traps third harmonics | Substation step-down at end of HV transmission lines |

> [!tip] Quick fact
> **Per-phase analysis rule for 3-phase transformers:** Never plug line-to-line voltages directly into a mixed $\Delta$-$Y$ or $Y$-$\Delta$ turns ratio! Always step down to **one phase winding** first: find $V_{\text{ph1}}$ and $V_{\text{ph2}}$ (dividing by $\sqrt{3}$ only on the $Y$ side), compute the true winding ratio $a_{\text{ph}} = V_{\text{ph1}} / V_{\text{ph2}}$, solve voltage drop and copper loss per phase, then multiply $P_{\text{cu,ph}}$ by $3$ for total 3-phase copper loss and convert $V_{\text{ph2}}$ back to $V_{L2}$. *(Theraja Ch. 33, pp. 1217-1219)*

### 6.2 Open-delta ($V$-$V$) connection

If one single-phase unit in a three-unit $\Delta$-$\Delta$ bank fails, the remaining two transformers can stay energized to deliver balanced three-phase voltages in an **open-delta ($V$-$V$) connection**. However, removing the third winding forces the remaining two windings to carry the full line current ($I_{\text{ph}} = I_L$) instead of $I_L / \sqrt{3}$. Because each unit's maximum rated current $I_{\text{rated}}$ cannot be exceeded without overheating, the maximum safe 3-phase bank kVA drops to *(Theraja Ch. 33, pp. 1222-1225)*:

$$S_{V\text{-}V} = \sqrt{3}\, V_L I_{\text{rated}} = \sqrt{3}\, S_{\text{unit}}$$

Comparing this to the original three-unit $\Delta$-$\Delta$ bank ($S_{\Delta\text{-}\Delta} = 3 S_{\text{unit}}$) and to the combined rating of the two remaining units ($2 S_{\text{unit}}$) gives two classic board-exam ratios:
- **Bank capacity ratio:** $\dfrac{S_{V\text{-}V}}{S_{\Delta\text{-}\Delta}} = \dfrac{\sqrt{3}\, S_{\text{unit}}}{3 S_{\text{unit}}} = \dfrac{1}{\sqrt{3}} = 57.74\%$ of the original $\Delta$-$\Delta$ rating.
- **Utilization factor (utility factor) of the two remaining units:** $\dfrac{S_{V\text{-}V}}{2 S_{\text{unit}}} = \dfrac{\sqrt{3}}{2} = 86.60\%$. Even at unity load PF, the two units operate at $\cos 30^\circ = 0.866$ (one lagging, one leading by $30^\circ$).

### 6.3 Instrument transformers (CTs and PTs)

High-voltage switchgear cannot wire $13.8\text{ kV}$ or $2000\text{ A}$ busbars straight into panel meters or protective relays. **Instrument transformers** isolate and scale those signals to standardized low-energy ranges *(Theraja Ch. 33, pp. 1239-1241; Bird Ch. 21, pp. 323-324)*:
- **Potential (voltage) transformers (PTs / VTs):** Connected in parallel across the line, stepping high voltage down to a standard $110\text{ V}$ or $120\text{ V}$ secondary for voltmeters and wattmeter potential coils.
- **Current transformers (CTs):** Connected in series with the power line, stepping high current down to a standard $5\text{ A}$ (or $1\text{ A}$) secondary for ammeters and wattmeter current coils.

> [!warning] Never open-circuit a CT secondary while primary current flows
> In a power transformer, primary current adjusts to match secondary load. In a CT, primary current is forced by the main plant feeder load. Opening the CT secondary removes all opposing secondary demagnetizing MMF, so the entire feeder current acts as magnetizing current. The core saturates violently, inducing lethal peak voltages across the open secondary terminals and overheating the core. Always close the shorting block across a CT secondary before removing an ammeter. *(Theraja Ch. 33, p. 1240; Bird Ch. 21, p. 324)*

![[tx-06-three-phase-and-open-delta.webp|480]]
*Figure 6.1: (a) Three-phase $\Delta$-$Y$ step-down connection from Worked Example 7 showing per-phase voltages and grounded secondary neutral; (b) $\Delta$-$\Delta$ vs. Open-Delta ($V$-$V$) bank rating comparison for Worked Example 8 showing the $57.7\%$ capacity factor and $15.5\%$ overload. (Theraja Ch. 33, pp. 1218-1219, 1224-1225)*

> [!example] Worked Example 7. Three-phase $\Delta$-$Y$ transformer regulation and loaded line voltage
> **Problem.** A $2\text{ MVA}$, $33/6.6\text{ kV}$, $\Delta$-$Y$ three-phase transformer has a primary winding resistance $R_1 = 8.0\ \Omega/\text{phase}$ (HV $\Delta$ side) and secondary winding resistance $R_2 = 0.08\ \Omega/\text{phase}$ (LV $Y$ side). Its percentage impedance is $\%Z = 7.0\%$. Calculate the secondary line voltage and percentage voltage regulation at full load and $0.75$ lagging power factor *(Theraja Ch. 33, Ex. 33.5, pp. 1218-1219)*.
>
> **Basis.** Solve per phase on the LV $Y$ secondary side; rated primary voltage maintained constant; approximate voltage drop formula.
>
> **Step 1. Per-phase rated voltages, winding turns ratio, and full-load secondary current.**
> $$V_{\text{ph1}} = V_{L1} = 33,000\text{ V} \quad (\Delta\text{ primary})$$
> $$V_{\text{ph2}} = \frac{V_{L2}}{\sqrt{3}} = \frac{6600\text{ V}}{\sqrt{3}} = 3810.5\text{ V} \quad (Y\text{ secondary})$$
> $$a_{\text{ph}} = \frac{V_{\text{ph1}}}{V_{\text{ph2}}} = \frac{33,000\text{ V}}{3810.5\text{ V}} = 8.6603 \quad (= 5\sqrt{3})$$
> $$I_{2,\text{ph}} = I_{L2} = \frac{S_{3\phi}}{\sqrt{3}\, V_{L2}} = \frac{2.0 \times 10^6\text{ VA}}{\sqrt{3}(6600\text{ V})} = 174.95\text{ A}$$
>
> **Step 2. Equivalent resistance, impedance, and reactance per phase referred to secondary.**
> $$R_{e2} = R_2 + \frac{R_1}{a_{\text{ph}}^2} = 0.08\ \Omega + \frac{8.0\ \Omega}{(8.6603)^2} = 0.08 + 0.1067 = 0.1867\ \Omega/\text{phase}$$
> $$Z_{e2} = \frac{\%Z}{100} \cdot \frac{V_{\text{ph2}}}{I_{2,\text{ph}}} = (0.070)\frac{3810.5\text{ V}}{174.95\text{ A}} = 1.5246\ \Omega/\text{phase}$$
> $$X_{e2} = \sqrt{Z_{e2}^2 - R_{e2}^2} = \sqrt{(1.5246\ \Omega)^2 - (0.1867\ \Omega)^2} = 1.5131\ \Omega/\text{phase}$$
>
> **Step 3. Per-phase voltage drop, loaded line voltage, and percentage regulation.**
> For $\cos\phi = 0.75$ lagging, $\sin\phi = \sqrt{1 - 0.75^2} = 0.6614$:
> $$\Delta V_{\text{ph2}} = I_{2,\text{ph}}(R_{e2}\cos\phi + X_{e2}\sin\phi) = 174.95\text{ A}\left[(0.1867\ \Omega)(0.75) + (1.5131\ \Omega)(0.6614)\right] = 199.6\text{ V}$$
> $$V_{\text{ph2,load}} = 3810.5\text{ V} - 199.6\text{ V} = 3610.9\text{ V}$$
> $$V_{L2,\text{load}} = \sqrt{3}\, V_{\text{ph2,load}} = \sqrt{3}(3610.9\text{ V}) = 6254\text{ V}\ (6.25\text{ kV})$$
> $$\text{VR} = \frac{199.6\text{ V}}{3810.5\text{ V}} \times 100\% = 5.24\%$$
>
> > [!success] Answer
> > Secondary line voltage $= 6.25\text{ kV}$ ($6254\text{ V}$); full-load voltage regulation $= 5.24\%$.

> [!example] Worked Example 8. $\Delta$-$\Delta$ to open-delta ($V$-$V$) bank derating and unit overload
> **Problem.** A $\Delta$-$\Delta$ bank of three $20\text{ kVA}$, $2300/230\text{ V}$ single-phase transformers supplies a balanced $40\text{ kVA}$ three-phase load. If one unit is removed for maintenance and the remaining two operate in open-delta ($V$-$V$), find: (a) the kVA carried by each remaining unit, (b) the percentage of rated load (and overload) on each unit, (c) the safe kVA rating of the $V$-$V$ bank and its ratio to the $\Delta$-$\Delta$ rating, and (d) the percentage increase in load per unit when switching from $\Delta$-$\Delta$ to $V$-$V$[^ex33-13] *(Theraja Ch. 33, Ex. 33.13, pp. 1224-1225)*.
>
> **Basis.** Balanced three-phase load $S_L = 40\text{ kVA}$; in $V$-$V$, each of the two units supplies $S_L / \sqrt{3}$ (not $S_L / 2$).
>
> **Step 1. Part (a) and (b) kVA per unit and overload in $V$-$V$ mode.**
> $$S_{\text{unit,}V\text{-}V} = \frac{S_L}{\sqrt{3}} = \frac{40\text{ kVA}}{\sqrt{3}} = 23.09\text{ kVA}$$
> $$\%\text{ rated load} = \frac{23.09\text{ kVA}}{20\text{ kVA}} \times 100\% = 115.5\% \quad (\text{overloaded by } 15.5\%)$$
>
> **Step 2. Part (c) safe $V$-$V$ bank rating and capacity ratio.**
> $$S_{V\text{-}V,\text{rated}} = \sqrt{3}\, S_{\text{unit}} = \sqrt{3}(20\text{ kVA}) = 34.64\text{ kVA}$$
> $$\frac{S_{V\text{-}V,\text{rated}}}{S_{\Delta\text{-}\Delta,\text{rated}}} = \frac{34.64\text{ kVA}}{3 \times 20\text{ kVA}} \times 100\% = 57.74\%$$
>
> **Step 3. Part (d) percentage increase in load per unit.**
> In the original $\Delta$-$\Delta$ bank, each unit carried $S_{\text{unit,}\Delta\text{-}\Delta} = 40\text{ kVA} / 3 = 13.33\text{ kVA}$.
> $$\%\text{ increase} = \frac{S_{\text{unit,}V\text{-}V} - S_{\text{unit,}\Delta\text{-}\Delta}}{S_{\text{unit,}\Delta\text{-}\Delta}} \times 100\% = \frac{23.09 - 13.33}{13.33} \times 100\% = 73.2\%$$
> *(Each remaining unit now carries $173.2\%$ of its previous $\Delta$-$\Delta$ load, a $73.2\%$ increase.)*
>
> > [!success] Answer
> > (a) $23.09\text{ kVA/unit}$; (b) $115.5\%$ of rating ($15.5\%$ overload); (c) $34.64\text{ kVA}$ ($57.7\%$ of the $60\text{ kVA}$ $\Delta$-$\Delta$ bank); (d) $73.2\%$ increase in load per unit.

## 7. Self-checks

> [!question]- Self-Check 1: Operating a 60 Hz transformer at 50 Hz
> A $240\text{ V}$, $60\text{ Hz}$ single-phase transformer is connected to a $240\text{ V}$, $50\text{ Hz}$ supply. By what percentage does its peak core flux density $B_m$ change, and what happens to its magnetizing current?
>
> > [!success]- Answer
> > From $E = 4.44 f N B_m A_c$, $B_m \propto V/f$. Keeping $V$ fixed at $240\text{ V}$ while dropping $f$ from $60\text{ Hz}$ to $50\text{ Hz}$ raises $B_m$ by $60/50 = 1.20$ ($+20\%$). Because silicon steel operates near the knee of its $B$-$H$ curve, a $20\%$ flux increase drives the core into saturation and causes a large jump in magnetizing current and core heating.

> [!question]- Self-Check 2: Impedance referral across turns ratio
> An ideal transformer has turns ratio $a = N_1 / N_2 = 4$. If a $10\ \Omega$ resistor connects across the secondary, what resistance does the primary source see?
>
> > [!success]- Answer
> > $$R_2' = a^2 R_2 = (4)^2(10\ \Omega) = 160\ \Omega$$

> [!question]- Self-Check 3: Leading power factor for zero voltage regulation
> A transformer has $\%R = 1.5\%$ and $\%X = 4.5\%$. At what power factor does its full-load voltage regulation equal zero?
>
> > [!success]- Answer
> > Zero regulation requires a leading PF with $\tan\phi = \%R / \%X = 1.5 / 4.5 = 0.3333$. That yields $\phi = 18.43^\circ$ and $\text{PF} = \cos(18.43^\circ) = 0.9487$ leading.

> [!question]- Self-Check 4: Load kVA for maximum efficiency
> A $100\text{ kVA}$ transformer has a constant core loss of $900\text{ W}$ and a full-load copper loss of $1600\text{ W}$. At what kVA load does its efficiency reach a maximum?
>
> > [!success]- Answer
> > $$S_{\max} = S_{\text{rated}}\sqrt{\frac{P_i}{P_{\text{cu,FL}}}} = (100\text{ kVA})\sqrt{\frac{900\text{ W}}{1600\text{ W}}} = (100\text{ kVA})(0.75) = 75.0\text{ kVA}$$

> [!question]- Self-Check 5: Two-winding to autotransformer kVA boost
> A $50\text{ kVA}$, $2400/240\text{ V}$ two-winding transformer is reconnected as a $2640/2400\text{ V}$ additive autotransformer. What is its new kVA rating?
>
> > [!success]- Answer
> > $$S_{\text{auto}} = S_{2\text{w}}\left(\frac{V_H}{V_H - V_L}\right) = (50\text{ kVA})\left(\frac{2640\text{ V}}{2640\text{ V} - 2400\text{ V}}\right) = (50)(11) = 550\text{ kVA}$$

> [!question]- Self-Check 6: Three-phase $\Delta$-$Y$ per-phase turns ratio and secondary current
> A $300\text{ kVA}$, $13.8\text{ kV}/480\text{ V}$, $\Delta$-$Y$ three-phase transformer operates at full load. Find the secondary phase voltage $V_{\text{ph2}}$, the per-phase turns ratio $a_{\text{ph}}$, and the secondary line current $I_{L2}$.
>
> > [!success]- Answer
> > $$V_{\text{ph2}} = \frac{480\text{ V}}{\sqrt{3}} = 277.1\text{ V}, \qquad a_{\text{ph}} = \frac{13,800\text{ V}}{277.1\text{ V}} = 49.80, \qquad I_{L2} = \frac{300,000\text{ VA}}{\sqrt{3}(480\text{ V})} = 360.8\text{ A}$$

> [!question]- Self-Check 7: Sizing single-phase units for an open-delta ($V$-$V$) load
> Two identical single-phase transformers wired in open-delta ($V$-$V$) must supply a continuous balanced $100\text{ kVA}$ three-phase load without overloading. What is the minimum kVA rating of each transformer?
>
> > [!success]- Answer
> > $$S_{\text{unit,min}} = \frac{S_{V\text{-}V}}{\sqrt{3}} = \frac{100\text{ kVA}}{\sqrt{3}} = 57.74\text{ kVA}$$

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: OC and SC test data to equivalent parameters
- **Spot it:** Given transformer kVA, $V_1/V_2$, plus OC test ($V_{oc}, I_{oc}, P_{oc}$) and SC test ($V_{sc}, I_{sc}, P_{sc}$).
- **3-Minute Steps:**
  1. Check which side each test used (OC is usually LV; SC is usually HV).
  2. From OC: $P_i = P_{oc}$, $R_c = V_{oc}^2 / P_{oc}$, $I_w = P_{oc}/V_{oc}$, $I_\mu = \sqrt{I_{oc}^2 - I_w^2}$, $X_m = V_{oc}/I_\mu$.
  3. From SC: $Z_e = V_{sc}/I_{sc}$, $R_e = P_{sc}/I_{sc}^2$, $X_e = \sqrt{Z_e^2 - R_e^2}$. Scale to full-load copper loss via $P_{\text{cu,FL}} = P_{sc}(I_{\text{FL}}/I_{sc})^2$ if $I_{sc} \neq I_{\text{FL}}$.
  4. Plug into $\text{VR} = I_{\text{FL}}(R_e\cos\phi \pm X_e\sin\phi)/V_{\text{rated}} \times 100\%$ and $\eta = (xS\cos\phi)/(xS\cos\phi + P_i + x^2 P_{\text{cu,FL}})$.
- **Traps & conventions:** Never mix LV-side $R_c$ with HV-side $R_e$ without multiplying/dividing by $a^2$. Remember $+$ for lagging PF and $-$ for leading PF.
- **Sanity check:** Typical power-transformer $\eta$ is $95\%$ to $99\%$, and $\text{VR}$ at $0.8$ lagging PF is $1\%$ to $6\%$.

### Pattern 2: Maximum efficiency and 24-hour all-day efficiency
- **Spot it:** Given $S_{\text{rated}}$, $P_i$, $P_{\text{cu,FL}}$ (or $\eta_{\max}$ at a stated load) and a 24-hour load schedule in kW and PF.
- **3-Minute Steps:**
  1. For peak efficiency: $x_{\max} = \sqrt{P_i / P_{\text{cu,FL}}}$, $S_{\max} = x_{\max} S_{\text{rated}}$, and total loss at peak is $2 P_i$.
  2. For all-day efficiency: convert every kW block to kVA using $S_k = P_k / \text{PF}_k$, compute $x_k = S_k / S_{\text{rated}}$, then $E_{\text{cu}} = \sum t_k x_k^2 P_{\text{cu,FL}}$.
  3. Always multiply $P_i$ by $24\text{ h}$ (even during no-load hours) and compute $\eta_{\text{all-day}} = E_{\text{out}} / (E_{\text{out}} + 24 P_i + E_{\text{cu}})$.
- **Traps & conventions:** Scaling copper loss by $(P_k / S_{\text{rated}})^2$ instead of $(S_k / S_{\text{rated}})^2$ ignores power factor and underestimates copper loss.
- **Sanity check:** All-day efficiency is always slightly lower than commercial full-load efficiency because iron loss runs during light-load and no-load hours.

### Pattern 3: Autotransformer reconnection and copper saving
- **Spot it:** A two-winding $S_{2\text{w}}$, $V_a/V_b$ unit reconnected as an autotransformer, or asked for conductive/inductive power split.
- **3-Minute Steps:**
  1. Identify $V_H$ and $V_L$ of the autotransformer (additive gives $V_H = V_a + V_b$).
  2. Compute $S_{\text{auto}} = S_{2\text{w}} \cdot V_H / (V_H - V_L)$.
  3. Split power: $S_{\text{cond}} = (V_L / V_H) S_{\text{auto}}$ and $S_{\text{ind}} = S_{2\text{w}}$.
- **Traps & conventions:** Make sure $V_H - V_L$ equals the voltage of the **series** winding (the winding not shared by the load).
- **Sanity check:** Inductive power $S_{\text{ind}}$ must always equal the original two-winding kVA rating $S_{2\text{w}}$.

### Pattern 4: Three-phase banks and open-delta ($V$-$V$)
- **Spot it:** Given 3-phase MVA/kVA, line voltages, connection type, or one unit removed from a $\Delta$-$\Delta$ bank.
- **3-Minute Steps:**
  1. For $\Delta$-$Y$ or $Y$-$\Delta$: convert line voltages to phase voltages ($V_{\text{ph}} = V_L / \sqrt{3}$ on the $Y$ side; $V_{\text{ph}} = V_L$ on the $\Delta$ side) before taking $a_{\text{ph}} = V_{\text{ph1}} / V_{\text{ph2}}$.
  2. Compute $I_L = S_{3\phi} / (\sqrt{3} V_L)$ and solve per-phase voltage drop or copper loss, then multiply per-phase copper loss by $3$.
  3. For open-delta ($V$-$V$): bank rating $= \sqrt{3} S_{\text{unit}} = 0.5774 S_{\Delta\text{-}\Delta}$; load per unit $= S_L / \sqrt{3}$.
- **Traps & conventions:** Never divide a $V$-$V$ load by $2$ to get kVA per unit; divide by $\sqrt{3}$ ($57.7\%$ per unit, not $50\%$).
- **Sanity check:** Removing one unit from a fully loaded $\Delta$-$\Delta$ bank overloads each remaining unit by $73.2\%$ ($173.2\%$ of rated load).

## Appendix A. Formula Sheet

| Topic | Equation | Variables and SI Units |
| :--- | :--- | :--- |
| EMF equation | $E = 4.44\, f N \Phi_m = 4.44\, f N B_m A_c$ | $E$ ($\text{V}$), $f$ ($\text{Hz}$), $\Phi_m$ ($\text{Wb}$), $B_m$ ($\text{T}$), $A_c$ ($\text{m}^2$) |
| Ideal ratios | $a = \frac{N_1}{N_2} = \frac{V_1}{V_2} = \frac{I_2}{I_1}$, $\mathbf{Z}_2' = a^2\mathbf{Z}_2$ | $a$ (turns ratio; Theraja $K = 1/a$), $\mathbf{Z}$ ($\Omega$) |
| No-load current | $I_w = I_0\cos\phi_0 = \frac{P_0}{V_1}$, $I_\mu = \sqrt{I_0^2 - I_w^2}$ | $I_0, I_w, I_\mu$ ($\text{A}$), $P_0$ ($\text{W}$) |
| Equivalent impedance | $R_{e1} = R_1 + a^2 R_2$, $X_{e1} = X_1 + a^2 X_2$, $Z_{e2} = Z_{e1}/a^2$ | $R, X, Z$ ($\Omega$) |
| OC test (LV side) | $P_i = P_{oc}$, $R_c = \frac{V_{oc}^2}{P_{oc}}$, $X_m = \frac{V_{oc}}{I_{oc}\sin\phi_0}$ | $P_i$ ($\text{W}$), $R_c, X_m$ ($\Omega$) |
| SC test (HV side) | $Z_e = \frac{V_{sc}}{I_{sc}}$, $R_e = \frac{P_{sc}}{I_{sc}^2}$, $X_e = \sqrt{Z_e^2 - R_e^2}$ | $V_{sc}$ ($\text{V}$), $I_{sc}$ ($\text{A}$), $P_{sc}$ ($\text{W}$) |
| Per-unit impedance | $\%R = \frac{I_1 R_{e1}}{V_1}\times 100\%$, $\%Z = \sqrt{(\%R)^2 + (\%X)^2}$, $I_{\text{fault}} = \frac{I_{\text{FL}}}{Z_{\text{pu}}}$ | $\%R, \%X, \%Z$ ($\%$), $I_{\text{fault}}$ ($\text{A}$) |
| Voltage regulation | $\text{VR} \approx x(\%R\cos\phi \pm \%X\sin\phi)$ ($+$ lag, $-$ lead) | $x = S/S_{\text{rated}}$, $\cos\phi$ (load PF) |
| Max & zero VR | $\text{VR}_{\max} = \%Z$ at $\tan\phi_{\text{lag}} = \frac{X_e}{R_e}$; $\text{VR} = 0$ at $\tan\phi_{\text{lead}} = \frac{R_e}{X_e}$ | $\phi$ (rad or deg) |
| Core-loss separation | $P_i = P_h + P_e = Af + Bf^2$ (constant $B_m$) | $A$ ($\text{W/Hz}$), $B$ ($\text{W/Hz}^2$) |
| Commercial efficiency | $\eta = \frac{x S_{\text{rated}}\cos\phi}{x S_{\text{rated}}\cos\phi + P_i + x^2 P_{\text{cu,FL}}} \times 100\%$ | $S_{\text{rated}}$ ($\text{VA}$ or $\text{kVA}$), $P$ ($\text{W}$ or $\text{kW}$) |
| Max efficiency | $x_{\max} = \sqrt{\frac{P_i}{P_{\text{cu,FL}}}}$, $S_{\max} = x_{\max} S_{\text{rated}}$, $\eta_{\max} = \frac{S_{\max}\cos\phi}{S_{\max}\cos\phi + 2P_i}$ | $P_{\text{cu}} = P_i$ at peak |
| All-day efficiency | $\eta_{\text{all-day}} = \frac{\sum P_k t_k}{\sum P_k t_k + 24 P_i + \sum x_k^2 P_{\text{cu,FL}} t_k} \times 100\%$ | Energy in $\text{kWh}$, $\sum t_k = 24\text{ h}$ |
| Autotransformer | $S_{\text{auto}} = S_{2\text{w}}\frac{V_H}{V_H - V_L}$, $S_{\text{cond}} = \frac{V_L}{V_H} S_{\text{auto}}$, $\text{Cu saving} = \frac{V_L}{V_H}$ | $V_H > V_L$ ($\text{V}$) |
| Parallel sharing | $\mathbf{S}_A = \mathbf{S}_L\left(\frac{\mathbf{Z}_B}{\mathbf{Z}_A + \mathbf{Z}_B}\right)^*$, $\%Z_{\text{base}} = \%Z_{\text{unit}}\frac{S_{\text{base}}}{S_{\text{unit}}}$ | Common kVA base required |
| Open-delta ($V$-$V$) | $S_{V\text{-}V} = \sqrt{3}\, S_{\text{unit}} = 0.5774\, S_{\Delta\text{-}\Delta}$, $S_{\text{unit}} = \frac{S_L}{\sqrt{3}}$ | Utilization $= 86.6\%$ |

## Appendix B. Board Traps

1. **Confusing turns ratio $a = N_1/N_2$ with Theraja's $K = N_2/N_1$:** Multiplying by $K^2$ instead of $1/K^2$ flips impedances by a factor of $a^4$. Always verify direction: impedance on the **HV side** is always larger than on the LV side.
2. **Using gross core area instead of net iron area in the EMF equation:** When a stacking factor (iron factor) $k_s \approx 0.90$ is given, multiply gross area by $k_s$ before solving $E = 4.44 f N B_m A_c$.
3. **Forgetting to scale SC test copper loss when $I_{sc} \neq I_{\text{FL}}$:** The wattmeter reading $P_{sc}$ equals full-load copper loss **only** when the SC test runs at exact rated current. Otherwise, compute $P_{\text{cu,FL}} = P_{sc}(I_{\text{FL}}/I_{sc})^2$.
4. **Mixing OC (LV) and SC (HV) parameters in the same circuit without referral:** OC values normally live on the LV side while SC values live on the HV side. Refer one set through $a^2$ before drawing a single equivalent circuit.
5. **Using the $+$ sign in voltage regulation for a leading power factor:** Capacitive loads use the $-$ sign ($\%R\cos\phi - \%X\sin\phi$), which can make regulation zero or negative.
6. **Assuming maximum efficiency occurs at full load ($x = 1$):** Peak efficiency occurs at $x_{\max} = \sqrt{P_i / P_{\text{cu,FL}}}$, which is typically $50\%$ to $90\%$ of full load depending on core-to-copper loss design.
7. **Computing copper loss from kW instead of kVA in all-day efficiency:** Current depends on apparent power $S = P / \text{PF}$. At $400\text{ kW}$ and $0.80$ PF, a $500\text{ kVA}$ transformer is at $100\%$ full load ($x = 1.0$), not $80\%$ load.
8. **Forgetting that core loss runs for all 24 hours in all-day efficiency:** Even when a distribution transformer sits at zero load for $4\text{ h}$, its primary remains energized, so $E_{\text{iron}} = 24 P_i$.
9. **Forgetting to convert parallel transformer percentage impedances to a common kVA base:** A $250\text{ kVA}$ unit with $4\%$ impedance has $8\%$ impedance on a $500\text{ kVA}$ base. Adding raw percentage impedances from different kVA ratings gives completely wrong load shares.
10. **Using line-to-line voltage ratio as the turns ratio in $\Delta$-$Y$ or $Y$-$\Delta$ banks:** In a $33/6.6\text{ kV}$ $\Delta$-$Y$ transformer, the line ratio is $5$, but the actual winding turns ratio is $a_{\text{ph}} = 33,000 / (6600/\sqrt{3}) = 5\sqrt{3} = 8.660$.
11. **Dividing an open-delta ($V$-$V$) load by 2 instead of $\sqrt{3}$:** Two units in $V$-$V$ carry $S_L / \sqrt{3} = 0.5774 S_L$ each (not $0.50 S_L$), because their phase currents are displaced from the load currents by $30^\circ$.
12. **Assuming a CT secondary can be left open like a voltage transformer:** Open-circuiting an energized CT secondary causes core saturation and dangerous high-voltage spikes; always short-circuit CT terminals before disconnecting meters.

## Appendix C. Source Index and Figure Specifications

### Source Index
- **Primary textbook:** B.L. Theraja & A.K. Theraja, *A Textbook of Electrical Technology, Volume II: AC & DC Machines* (S. Chand, 23rd ed.):
  - Ch. 32 Transformer (pp. 1116-1208): construction and core/shell geometry (pp. 1116-1120), EMF equation and Ex. 32.3 (pp. 1122-1124), no-load operation and Ex. 32.9 (pp. 1126-1127), equivalent circuit and Ex. 32.36 (pp. 1138-1152), OC/SC tests and core-loss separation Ex. 32.29 (pp. 1146-1151), voltage regulation and Ex. 32.23 (pp. 1140-1142, 1157-1165), commercial efficiency and Ex. 32.61 (pp. 1169-1171), all-day efficiency and Ex. 32.78 (pp. 1181-1182), autotransformers and Ex. 32.94 (pp. 1187-1192), parallel operation and Ex. 32.102 (pp. 1194-1199).
  - Ch. 33 Transformer: Three Phase (pp. 1212-1242): three-phase connections $Y$-$Y$, $\Delta$-$\Delta$, $Y$-$\Delta$, $\Delta$-$Y$ and Ex. 33.5 (pp. 1212-1219), open-delta ($V$-$V$) connection and Ex. 33.13 (pp. 1222-1225), instrument transformers CTs and PTs (pp. 1239-1241).
- **Secondary textbook:** John Bird, *Electrical and Electronic Principles and Technology* (2nd ed., Newnes, 2004), Ch. 21 Transformers (pp. 303-325): ideal ratios, construction, equivalent circuit, regulation, efficiency, autotransformers, three-phase transformers, and CT/PT safety.
- **Coherent prerequisite and sibling packs:** [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]], [[DC & AC machinery]], and [[DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits]].

### Figure Specifications
- `tx-01-core-shell-and-no-load-phasor.webp` (Section 1): Two-panel diagram showing core-type vs. shell-type magnetic flux paths alongside the no-load phasor diagram for Worked Example 1(b).
- `tx-02-equivalent-circuit-oc-sc.webp` (Section 2): Two-panel diagram showing the approximate equivalent circuit referred to the LV primary side for Worked Example 2 alongside the OC (LV) and SC (HV) test summaries.
- `tx-03-phasor-and-regulation-vs-pf.webp` (Section 3): Two-panel plot showing the lagging-PF voltage drop phasor construction alongside voltage regulation (%) vs. load phase angle for Worked Example 3.
- `tx-04-losses-and-efficiency-curves.webp` (Section 4): Two-panel plot showing commercial efficiency vs. fractional load at three power factors for Worked Example 4(b) alongside the 24-hour energy-loss bar chart for Worked Example 5.
- `tx-05-autotransformer-and-parallel.webp` (Section 5): Two-panel schematic showing step-down autotransformer winding currents and conductive/inductive split for Worked Example 6(a) alongside the parallel impedance network for Worked Example 6(b).
- `tx-06-three-phase-and-open-delta.webp` (Section 6): Two-panel diagram showing the $\Delta$-$Y$ connection of Worked Example 7 alongside the $\Delta$-$\Delta$ vs. Open-Delta ($V$-$V$) bank derating chart for Worked Example 8.

[^turns-ratio]: Standard IEEE/ANSI references and [[DC & AC machinery]] define turns ratio as $a = N_1/N_2 = V_1/V_2$. B.L. Theraja Ch. 32 (p. 1123) defines transformation ratio as $K = N_2/N_1 = V_2/V_1 = 1/a$. This pack uses $a = N_1/N_2$ consistently to match the rest of the vault.
[^vr-convention]: IEEE/ANSI C57.12.00 defines voltage regulation with full-load terminal voltage $V_{2,\text{FL}}$ in the denominator ("regulation up"). Theraja Ch. 32 (p. 1157) defines "regulation down" with no-load voltage $E_2$ in the denominator. Both reduce to the same approximate expression $\%R\cos\phi \pm \%X\sin\phi$.
[^ex32-61]: In Theraja Ch. 32, Ex. 32.61 (pp. 1170-1171), the problem states a $150\text{ kVA}$ transformer with $P_i = 1.4\text{ kW}$ and $P_{\text{cu,FL}} = 1.6\text{ kW}$, but the printed solution misprints $150$ as $250$ and inverts the square-root ratio as $\sqrt{1.6/1.4}$ to obtain $160\text{ kVA}$ and $98.2\%$. The exact values are $S_{\max} = 150\sqrt{1.4/1.6} = 140.31\text{ kVA}$ and $\eta_{\max} = 98.04\%$.
[^ex32-102]: In Theraja Ch. 32, Ex. 32.102 (p. 1199), intermediate rounding of $\mathbf{Z}_A = 5.1\angle 78.7^\circ$, $\mathbf{Z}_B = 8.55\angle 69.4^\circ$, and $\mathbf{Z}_A + \mathbf{Z}_B = 13.6\angle 72.9^\circ$ gives $S_A = 470\text{ kVA}$ and $S_B = 280\text{ kVA}$, and the textbook uses negative angles for lagging complex power. Exact complex arithmetic under IEEE $\mathbf{S} = P + jQ$ gives $S_A = 471.1\text{ kVA}$ at $0.762$ lagging and $S_B = 281.2\text{ kVA}$ at $0.857$ lagging.
[^ex33-13]: In Theraja Ch. 33, Ex. 33.13(v) (p. 1225), the printed solution computes the ratio $23.1 / 13.33 = 173.2\%$ and labels it "percentage increase." Because $23.09\text{ kVA}$ is $173.2\%$ *of* the original $13.33\text{ kVA}$, the actual percentage *increase* is $(23.09 - 13.33)/13.33 = 73.2\%$.
