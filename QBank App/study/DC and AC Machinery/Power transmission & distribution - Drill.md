---
type: drill-set
generated: drill_to_md
drill: dcm-power-transmission-and-distribution
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: DC and AC Machinery
semester: 3rd Year - 1st Semester
topic: "Power transmission & distribution"
companion: "[[Power transmission & distribution - Reviewer]]"
tags:
  - drill
---
# Power transmission & distribution - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Power transmission & distribution - Reviewer]].

## Formulas from memory

> [!question]- PTDF1. Three-phase line current $I$ and conductor copper volume scaling with $V_L$ and $\cos\phi$ under (a) fixed percentage power loss and (b) fixed current density
> $$I = \frac{P}{\sqrt{3}\,V_L\cos\phi}$$ Fixed percentage power loss: $\mathcal{V} \propto \frac{1}{V_L^2\cos^2\phi}$ (doubling $V_L$ saves 75% copper). Fixed current density: $\mathcal{V} \propto \frac{1}{V_L\cos\phi}$ (doubling $V_L$ saves 50% copper).

> [!question]- PTDF2. Kelvin's law optimum conductor area $A_{\text{opt}}$ and economical target power factor $\cos\phi_{2,\text{opt}}$
> $$A_{\text{opt}} = \sqrt{\frac{C_2}{C_1}}, \qquad \sin\phi_{2,\text{opt}} = \frac{C}{A}, \qquad \cos\phi_{2,\text{opt}} = \sqrt{1 - \left(\frac{C}{A}\right)^2}$$ where $C_1 A$ is annual capital charge, $C_2/A$ is annual $I^2R$ loss cost, $A$ is demand tariff per kVA-yr, and $C$ is capacitor cost per kVAR-yr.

> [!question]- PTDF3. Three-phase overhead line inductance $L$ and capacitance $C$ per phase per meter (with GMD $D_{\text{eq}}$ and solid-wire GMR $r'$)
> $$L = 2\times 10^{-7}\ln\left(\frac{D_{\text{eq}}}{r'}\right)\ \text{H/m}, \qquad C = \frac{2\pi\varepsilon_0}{\ln(D_{\text{eq}}/r)} = \frac{0.0556\times 10^{-9}}{\ln(D_{\text{eq}}/r)}\ \text{F/m}$$ where $D_{\text{eq}} = \sqrt[3]{D_{12}D_{23}D_{31}}$ and $r' = 0.7788\,r$ (use $r'$ for $L$, actual outer radius $r$ for $C$).

> [!question]- PTDF4. Short transmission line sending-end phase voltage (exact phasor and approximate lagging/leading forms)
> $$\mathbf{V}_S = \mathbf{V}_R + \mathbf{I}(R + jX_L), \qquad V_S \approx V_R + I(R\cos\phi_R \pm X_L\sin\phi_R)$$ Use $+$ for lagging PF and $-$ for leading PF, with $V_R = V_{L,R}/\sqrt{3}$ per phase.

> [!question]- PTDF5. Transmission line percentage voltage regulation and three-phase transmission efficiency
> $$\text{\%Reg} = \frac{V_{R0} - V_R}{V_R}\times 100\%, \qquad \eta_{\text{tx}} = \frac{P_R}{P_R + 3I^2R}\times 100\%$$ where $V_{R0} = V_S$ for a short line and $V_{R0} = V_S/|A|$ for a medium or long line.

> [!question]- PTDF6. Generalized two-port $ABCD$ transmission equations, reciprocity relation, and approximate no-load Ferranti voltage rise
> $$\mathbf{V}_S = A\mathbf{V}_R + B\mathbf{I}_R, \qquad \mathbf{I}_S = C\mathbf{V}_R + D\mathbf{I}_R, \qquad AD - BC = 1$$ For a symmetrical line $A = D$. Approximate no-load Ferranti rise: $\Delta V = V_R - V_S \approx \frac{1}{2}\omega^2 L C l^2 V_S$.

> [!question]- PTDF7. Air density factor $\delta$ and corona disruptive critical voltage $V_c$ per phase
> $$\delta = \frac{3.92\,b}{273 + t}, \qquad V_c = 21.1\,m_0\delta r \ln\left(\frac{D}{r}\right)\ \text{kV}_{\text{rms}}/\text{phase}$$ with $b$ in cm Hg, $t$ in $^\circ\text{C}$, and conductor radius $r$ and spacing $D$ in cm (foul weather: $V_{c,\text{foul}} \approx 0.80\,V_c$).

> [!question]- PTDF8. Corona visual critical voltage $V_v$ and Peek's corona power loss $P_c$ per phase
> $$V_v = 21.1\,m_v\delta r\left(1 + \frac{0.3}{\sqrt{\delta r}}\right)\ln\left(\frac{D}{r}\right)\ \text{kV}_{\text{rms}}/\text{phase}$$ $$P_c = \frac{241}{\delta}(f + 25)\sqrt{\frac{r}{D}}(V - V_c)^2\times 10^{-5}\ \text{kW/km/phase}$$ Multiply $P_c$ by 3 for total three-phase corona loss.

> [!question]- PTDF9. Suspension insulator string efficiency and recursive disc voltages $V_2, V_3, V_4$ in terms of $V_1$ and $m = C_s/C_m$
> $$\eta_{\text{string}} = \frac{V}{n\,V_n}\times 100\%$$ $$V_2 = V_1(1 + m), \quad V_3 = V_1(1 + 3m + m^2), \quad V_4 = V_1(1 + 6m + 5m^2 + m^3)$$ where $V = V_L/\sqrt{3}$ is total phase voltage and $V_n$ is the voltage across the bottom disc nearest the live line.

> [!question]- PTDF10. Level-span parabolic sag $d$ and unequal-level support lowest-point distance $x_1$ and sag $d_1$
> Level span ($L$ full span, $l = L/2$): $$d = \frac{wL^2}{8T} = \frac{wl^2}{2T}$$ Unequal supports (height difference $h = h_2 - h_1$): $$x_1 = \frac{L}{2} - \frac{Th}{wL}, \qquad x_2 = \frac{L}{2} + \frac{Th}{wL}, \qquad d_1 = \frac{wx_1^2}{2T}$$

> [!question]- PTDF11. Ice weight $w_i$, wind load $w_w$, resultant load $w_t$, slant sag, and vertical sag for an overhead conductor
> $$w_i = \rho_i \pi t_i(D_c + t_i), \qquad w_w = p_w(D_c + 2t_i), \qquad w_t = \sqrt{(w + w_i)^2 + w_w^2}$$ $$d_{\text{slant}} = \frac{w_t L^2}{8T}, \qquad d_v = d_{\text{slant}}\cos\theta = \frac{(w + w_i)L^2}{8T}$$

> [!question]- PTDF12. Single-core cable insulation resistance $R_{\text{ins}}$, maximum radial stress $g_{\max}$, optimum ratio, 3-core belted $C_n$, and uniform 2-wire DC distributor max drops
> Cable: $$R_{\text{ins}} = \frac{\rho}{2\pi l}\ln\left(\frac{r_2}{r_1}\right), \qquad g_{\max} = \frac{V}{r_1\ln(r_2/r_1)}, \qquad \left(\frac{r_2}{r_1}\right)_{\text{opt}} = e, \qquad C_n = C_s + 3C_1$$ Uniform 2-wire DC distributor: $\Delta V_{\text{one end}} = \frac{1}{2}IR_{\text{loop}}$ and $\Delta V_{\text{both ends}} = \frac{1}{8}IR_{\text{loop}}$.


## Problems with fresh numbers

### PTDP1

A DC 2-wire feeder transmits a constant power $P$ over a fixed distance $l$. The sending-end voltage is raised from 230 V to 400 V.

> [!question]- Part 1. Find the percentage saving in conductor copper volume assuming constant current density.
> **Hint**
>
> At constant current density, $\mathcal{V} \propto 1/V$, so $\%\text{ saving} = (1 - V_1/V_2)\times 100\%$.
>
> **Work**
>
> $\%\text{ saving} = (1 - 230/400)\times 100\% = 42.50\%$
>
> **Answer:** $Saving (const. J) = 42.50$ %

> [!question]- Part 2. Find the percentage saving in conductor copper volume assuming constant percentage line power loss.
> **Hint**
>
> At constant percentage loss, $\mathcal{V} \propto 1/V^2$, so $\%\text{ saving} = [1 - (V_1/V_2)^2]\times 100\%$.
>
> **Work**
>
> $\%\text{ saving} = [1 - (230/400)^2]\times 100\% = 66.94\%$
>
> **Answer:** $Saving (const. loss) = 66.94$ %

### PTDP2

A balanced three-phase, 30 km short transmission line delivers 6 MW at 33.0 kV (line-to-line) and 0.800 lagging power factor at the receiving end. Each conductor has resistance 0.12 $\Omega$/km and inductive reactance 0.24 $\Omega$/km.

> [!question]- Part 1. Calculate the percentage voltage regulation using exact per-phase phasor addition.
> **Hint**
>
> Use $V_R = V_{L,R}/\sqrt{3}$, $I = P/(\sqrt{3}V_{L,R}\cos\phi_R)$, and $V_S = |V_R + \mathbf{I}(R+jX_L)|$.
>
> **Work**
>
> $V_R = 19,052.56\text{ V}$, $R = 3.60\ \Omega$, $X_L = 7.20\ \Omega$, $I = 131.22\text{ A}$, $V_S = \sqrt{(19,052.56 + 944.75)^2 + (472.38)^2} = 20,002.89\text{ V}$, $\%\text{Reg} = (20,002.89 - 19,052.56)/19,052.56 \times 100\% = 4.99\%$
>
> **Answer:** $Voltage regulation = 4.988$ %

> [!question]- Part 2. Calculate the three-phase transmission efficiency.
> **Hint**
>
> $P_{\text{loss}} = 3I^2R$ and $\eta = P_R / (P_R + P_{\text{loss}}) \times 100\%$.
>
> **Work**
>
> $P_{\text{loss}} = 3(131.22)^2(3.60)/1000 = 185.95\text{ kW}$, $\eta = \frac{ 6 \times 1000}{ 6 \times 1000 + 185.95}\times 100\% = 96.99\%$
>
> **Answer:** $Efficiency = 96.99$ %

### PTDP3

A three-phase, 60 Hz overhead line operates at 161 kV (line-to-line) with conductor diameter 2.3 cm and equilateral phase spacing 3.8 m. Ambient temperature is 30 $^\circ\text{C}$, barometric pressure is 76.0 cm Hg, and the surface irregularity factor is $m_0 = 0.80$. Take foul-weather disruptive critical voltage as $0.80\,V_c$.

> [!question]- Part 1. Find the fair-weather disruptive critical voltage $V_c$ per phase in kV (rms).
> **Hint**
>
> Use $r = d/2$ in cm, $\delta = 3.92b/(273+t)$, and $V_c = 21.1\,m_0\delta r\ln(D/r)$.
>
> **Work**
>
> $r = 1.15\text{ cm}$, $\delta = 3.92(76.0)/(273 + 30) = 0.9832$, $V_c = 21.1(0.80)(0.9832)(1.15)\ln(380/1.15) = 110.71\text{ kV/phase}$
>
> **Answer:** $V_c (phase) = 110.71$ kV

> [!question]- Part 2. Calculate the total three-phase foul-weather corona power loss per km using Peek's formula.
> **Hint**
>
> Compute $V_{\text{ph}} = V_L/\sqrt{3}$ and $V_{c,\text{foul}} = 0.80\,V_c$, then multiply per-phase Peek's loss by 3.
>
> **Work**
>
> $V_{\text{ph}} = 92.95\text{ kV}$, $V_{c,\text{foul}} = 88.57\text{ kV}$, $P_c = \frac{241}{ 0.9832}(85)\sqrt{\frac{ 1.15}{ 380}}(92.95 - 88.57)^2\times 10^{-5} = 0.220\text{ kW/km/phase}$, $P_{c,3\phi} = 3(0.220) = 0.66\text{ kW/km}$
>
> **Answer:** $3-phase corona loss = 0.6613$ kW/km

### PTDP4

A suspension insulator string on a three-phase, 69 kV transmission line consists of 4 identical discs. The mutual capacitance of each disc is 10.5 times the shunt capacitance between each metal link pin and the grounded tower ($k = C_m/C_s = 10.5$).

> [!question]- Part 1. Find the voltage across the bottom disc nearest the live conductor ($V_4$) in kV.
> **Hint**
>
> Set $m = 1/k$, express $V_2, V_3, V_4$ in terms of $V_1$, solve $V_1 = V_{\text{ph}}/\sum c_i$, then $V_4 = c_4 V_1$.
>
> **Work**
>
> $V_{\text{ph}} = 69/\sqrt{3} = 39.837\text{ kV}$, $m = 0.0952$, $c_2 = 1.095$, $c_3 = 1.295$, $c_4 = 1.618$, $\sum c_i = 5.008$, $V_1 = 7.96\text{ kV}$, $V_4 = 1.618(7.96) = 12.87\text{ kV}$
>
> **Answer:** $V_4 = 12.87$ kV

> [!question]- Part 2. Calculate the string efficiency in percent.
> **Hint**
>
> $\eta_{\text{string}} = \frac{V_{\text{ph}}}{4\,V_4}\times 100\%$.
>
> **Work**
>
> $\eta_{\text{string}} = \frac{ 39.837}{4(12.87)}\times 100\% = 77.39\%$
>
> **Answer:** $String efficiency = 77.39$ %

### PTDP5

A level overhead transmission span has length $L = 250$ m. The conductor has cross-sectional area 1.1 $\text{cm}^2$, weighs 1700 kgf/km, and has an ultimate breaking stress of 4200 $\text{kgf/cm}^2$. A horizontal wind pressure of 120 $\text{kgf/m}^2$ acts on its projected diameter (no ice), and the factor of safety is 4.

> [!question]- Part 1. Find the slant sag $d_{\text{slant}}$ in meters.
> **Hint**
>
> Find $T = (\sigma_{\text{ult}}/\text{FS})A$, equivalent diameter $D_c = \sqrt{4A/\pi}$, $w_w = p_w D_c$, $w_t = \sqrt{w^2 + w_w^2}$, and $d_{\text{slant}} = w_t L^2/(8T)$.
>
> **Work**
>
> $T = 1,155.00\text{ kgf}$, $w = 1.700\text{ kgf/m}$, $D_c = 0.01183\text{ m}$, $w_w = 1.4201\text{ kgf/m}$, $w_t = 2.2151\text{ kgf/m}$, $d_{\text{slant}} = \frac{(2.2151)(250)^2}{8(1,155.00)} = 14.98\text{ m}$
>
> **Answer:** $Slant sag = 14.98$ m

> [!question]- Part 2. Find the vertical sag $d_v$ in meters.
> **Hint**
>
> $d_v = d_{\text{slant}}\cos\theta = d_{\text{slant}}(w/w_t) = wL^2/(8T)$.
>
> **Work**
>
> $d_v = (14.98)(1.700/2.2151) = 11.50\text{ m}$
>
> **Answer:** $Vertical sag = 11.50$ m

### PTDP6

Two river-crossing towers of heights 25 m and 50 m above water level support a transmission conductor across a horizontal span of 400 m. The working tension is 2400 kgf and the conductor weighs 1.4 kgf/m.

> [!question]- Part 1. Find the minimum clearance of the conductor above water level in meters.
> **Hint**
>
> Locate the lowest point $x_1 = L/2 - Th/(wL)$ from the lower tower, compute $d_1 = wx_1^2/(2T)$, then subtract from $h_1$.
>
> **Work**
>
> $h = 25\text{ m}$, $x_1 = 400/2 - (2400)(25)/(1.4 \times 400) = 92.86\text{ m}$, $d_1 = (1.4)(92.86)^2/(2\times2400) = 2.51\text{ m}$, $\text{Min clearance} = 25 - 2.51 = 22.49\text{ m}$
>
> **Answer:** $Min clearance = 22.49$ m

> [!question]- Part 2. Find the conductor clearance above water midway between the two towers in meters.
> **Hint**
>
> Distance from lowest point to mid-span is $x_{\text{mid}} = L/2 - x_1$; add $y_{\text{mid}} = wx_{\text{mid}}^2/(2T)$ to the minimum clearance.
>
> **Work**
>
> $x_{\text{mid}} = 107.14\text{ m}$, $y_{\text{mid}} = (1.4)(107.14)^2/(2\times2400) = 3.35\text{ m}$, $\text{Mid-span clearance} = 22.49 + 3.35 = 25.83\text{ m}$
>
> **Answer:** $Mid-span clearance = 25.83$ m

### PTDP7

A uniform 2-wire DC distributor 200 m long is uniformly loaded at 3.0 A/m. The resistance of a single conductor is 0.40 $\Omega$/km.

> [!question]- Part 1. Find the maximum 2-wire voltage drop when the distributor is fed from one end.
> **Hint**
>
> Find $I = i l$, double the single-wire resistance to get $R_{\text{loop}}$, then compute $\Delta V = \frac{1}{2}IR_{\text{loop}}$.
>
> **Work**
>
> $I = (3.0)(200) = 600.0\text{ A}$, $R_{\text{loop}} = 2(0.40)(200/1000) = 0.1600\ \Omega$, $\Delta V_{\text{one}} = \frac{1}{2}(600.0)(0.1600) = 48.00\text{ V}$
>
> **Answer:** $Max drop (one end) = 48.00$ V

> [!question]- Part 2. Find the maximum 2-wire voltage drop when fed from both ends at equal voltages.
> **Hint**
>
> For equal voltages at both ends, minimum potential occurs at the midpoint with $\Delta V = \frac{1}{8}IR_{\text{loop}}$ (one-fourth of single-end feed).
>
> **Work**
>
> $\Delta V_{\text{both}} = \frac{1}{8}(600.0)(0.1600) = 12.00\text{ V}$
>
> **Answer:** $Max drop (both ends) = 12.00$ V


## Terms

> [!question]- PTDT1. Feeder, distributor, and service mains
> A **feeder** links a substation to a distribution center with no intermediate tappings and is sized for ampacity. A **distributor** has tapped consumer loads along its length and is sized for permissible voltage drop ($\pm 5\%$ to $\pm 6\%$). **Service mains** connect the distributor to the consumer's meter.

> [!question]- PTDT2. Philippine 60 Hz grid voltage tiers (NGCP and PEC)
> Generation: 11 to 24 kV; bulk transmission: 500 kV and 230 kV; subtransmission: 138 kV and 69 kV; primary feeders: 34.5 kV and 13.8 kV; secondary distribution: 230 V (1-phase) and 400/230 V (3-phase).

> [!question]- PTDT3. ACSR (Aluminum Conductor Steel Reinforced)
> A stranded overhead conductor with a central galvanized steel core for high tensile strength and outer aluminum strands carrying nearly all the AC current; its larger diameter than equal-resistance copper raises corona inception voltage.

> [!question]- PTDT4. Skin effect and proximity effect
> **Skin effect** is the crowding of AC current toward the outer surface of a conductor due to higher internal inductive reactance, raising $R_{\text{AC}} > R_{\text{DC}}$. **Proximity effect** is additional current crowding caused by the alternating magnetic field of an adjacent parallel conductor.

> [!question]- PTDT5. Line transposition
> Periodically rotating the physical positions of unsymmetrically spaced three-phase conductors along a transmission route so all three phases have equal average inductance and capacitance based on $D_{\text{eq}} = \sqrt[3]{D_{12}D_{23}D_{31}}$.

> [!question]- PTDT6. Short, medium, and long transmission line classes (50/60 Hz)
> **Short** ($< 80$ km): shunt capacitance neglected, lumped series $Z = R + jX_L$. **Medium** (80 to 240 km): lumped shunt capacitance in Nominal-T or Nominal-$\pi$ circuits. **Long** ($> 240$ km): distributed hyperbolic parameters ($\cosh\gamma l, \sinh\gamma l$).

> [!question]- PTDT7. Ferranti effect
> The rise in receiving-end voltage above sending-end voltage ($V_R > V_S$) on an unloaded or lightly loaded medium-to-long AC line, caused by leading capacitive charging current flowing through series inductive reactance; countered by switching in shunt reactors.

> [!question]- PTDT8. Corona discharge
> Localized air ionization around high-voltage conductors when surface potential gradient exceeds air breakdown strength ($21.1\ \text{kV}_{\text{rms}}/\text{cm}$ or $30\ \text{kV}_{\text{max}}/\text{cm}$ at $25^\circ\text{C}$, 76 cm Hg), producing violet glow, hissing, ozone, power loss, and radio interference.

> [!question]- PTDT9. Overhead insulator types (pin, suspension, strain, shackle)
> **Pin**: rigidly mounted up to 33 kV. **Suspension**: hanging string of ~11 kV discs for 33 to 500+ kV. **Strain**: horizontal suspension strings at dead-ends, sharp corners, or river crossings. **Shackle**: low-voltage ($< 1$ kV) secondary dead-ends and turns.

> [!question]- PTDT10. Distribution topologies (radial, ring-main, interconnected) and pantograph collector
> **Radial**: single path, lowest cost, upstream fault drops all downstream loads. **Ring-main**: closed loop with two feed paths, lower voltage drop, and fault isolation. **Interconnected**: ring mains fed by multiple substations. A **pantograph** is a pneumatically raised roof framework on electric railcars that collects current from overhead contact wire.


## Theory check

> [!question]- PTDC1. Why does doubling transmission voltage save 75% copper at fixed percentage power loss, but only 50% at fixed current density?
> At fixed $P$, halving current cuts $I^2R$ loss by 4 for the same wire, so area can shrink to $1/4$ (75% saving) to keep the same percentage loss. At fixed current density $\sigma = I/A$, halving current halves area $A$ directly (50% saving).

> [!question]- PTDC2. Why is correcting an industrial plant's power factor all the way to unity ($\cos\phi = 1$) rarely economical?
> Economical target PF satisfies $\sin\phi_{2,\text{opt}} = C/A$, depending only on the capacitor-to-demand-tariff cost ratio. Approaching unity requires disproportionately large capacitor kVAR banks for very small extra kVA demand reductions.

> [!question]- PTDC3. How do increasing phase spacing $D$ and increasing conductor radius $r$ affect line inductance $L$, capacitance $C$, and corona critical voltage $V_c$?
> Increasing spacing $D$ increases $L$, decreases $C$, and raises $V_c$. Increasing radius $r$ decreases $L$, increases $C$, and lowers surface electric field stress, which raises $V_c$.

> [!question]- PTDC4. When can a short transmission line have negative voltage regulation, and how do utilities control nighttime Ferranti overvoltage on long lines?
> A sufficiently leading power factor load makes the $-IX_L\sin\phi_R$ term outweigh $+IR\cos\phi_R$, giving $V_S < V_R$ (negative regulation). At light nighttime load, utilities switch in **shunt reactors** to absorb excess leading capacitive charging current.

> [!question]- PTDC5. How do hot weather, high altitude, and heavy rain affect corona $V_c$, and how do bundled conductors suppress corona?
> High temperature and low barometric pressure at altitude reduce air density $\delta$, and rain cuts $V_c$ to about $0.80\,V_c$, so all three worsen corona. Bundled conductors increase effective GMR and surface radius, lowering surface electric field gradient and also reducing line inductance $L$.

> [!question]- PTDC6. Why is AC suspension string efficiency always less than 100%, which disc is most stressed, and what three methods improve it?
> Pin-to-tower shunt capacitances $C_s$ add charging currents downward along the string, so the **bottom disc nearest the live conductor** carries the largest current and highest voltage ($V_n > V/n$). Improve efficiency with **longer cross-arms**, **capacitance grading**, or a **guard (grading) ring**.

> [!question]- PTDC7. Why is sag required in overhead lines, how does doubling the span affect sag, and why do wind and ice loads combine vectorially?
> Sag keeps working tension within safe limits during cold thermal contraction, wind, and ice loading. Because $d = wL^2/(8T) \propto L^2$, doubling span quadruples sag. Ice adds vertically to conductor weight while wind acts horizontally, so they combine at $90^\circ$ as $w_t = \sqrt{(w+w_i)^2 + w_w^2}$.

> [!question]- PTDC8. Why does underground cable insulation resistance decrease when cable length increases, and where is dielectric stress highest?
> Leakage current flows radially through the insulation wall, so a longer cable adds more parallel leakage paths and makes $R_{\text{ins}} \propto 1/l$ (opposite to conductor resistance $R \propto l$). Radial electric stress $g(r) = V/[r\ln(r_2/r_1)]$ is always highest at the **conductor surface** ($r = r_1$).
