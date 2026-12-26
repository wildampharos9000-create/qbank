---
type: drill-set
generated: drill_to_md
drill: dcm-single-phase-and-three-phase
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: DC and AC Machinery
semester: 3rd Year - 1st Semester
topic: "Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency"
companion: "[[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency - Reviewer]]"
tags:
  - drill
---
# Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency - Reviewer]].

## Formulas from memory

> [!question]- TXF1. Transformer RMS EMF equation in terms of frequency $f$, turns $N$, peak flux $\Phi_m$, peak flux density $B_m$, and net iron area $A_c$
> $$E = 4.44\, f N \Phi_m = 4.44\, f N B_m A_c$$ with $E$ in V, $f$ in Hz, $\Phi_m$ in Wb, $B_m$ in T, and $A_c = k_s A_{\text{gross}}$ in $\text{m}^2$.

> [!question]- TXF2. Ideal transformer turns ratio $a$, voltage/current scaling, and secondary impedance referred to primary $\mathbf{Z}_2'$
> $$a = \frac{N_1}{N_2} = \frac{E_1}{E_2} = \frac{V_1}{V_2} = \frac{I_2}{I_1}, \qquad \mathbf{Z}_2' = a^2 \mathbf{Z}_2$$ (Note: Theraja defines $K = N_2/N_1 = 1/a$, so $\mathbf{Z}_2' = \mathbf{Z}_2/K^2$; HV-side impedance is always larger.)

> [!question]- TXF3. No-load current decomposition into core-loss current $I_w$ and magnetizing current $I_\mu$
> $$I_w = I_0 \cos\phi_0 = \frac{P_0}{V_1}, \qquad I_\mu = I_0 \sin\phi_0 = \sqrt{I_0^2 - I_w^2}, \qquad I_0 = \sqrt{I_w^2 + I_\mu^2}$$ with currents in A, $P_0$ in W, and $V_1$ in V.

> [!question]- TXF4. Equivalent series resistance and reactance referred to primary ($R_{e1}, X_{e1}$) and secondary ($R_{e2}, X_{e2}$)
> $$R_{e1} = R_1 + a^2 R_2, \qquad X_{e1} = X_1 + a^2 X_2, \qquad Z_{e1} = \sqrt{R_{e1}^2 + X_{e1}^2}$$ $$R_{e2} = R_2 + \frac{R_1}{a^2} = \frac{R_{e1}}{a^2}, \qquad X_{e2} = X_2 + \frac{X_1}{a^2} = \frac{X_{e1}}{a^2}, \qquad Z_{e2} = \frac{Z_{e1}}{a^2}$$

> [!question]- TXF5. Open-circuit (OC) and short-circuit (SC) test parameter formulas, plus scaling $P_{sc}$ to full-load copper loss $P_{\text{cu,FL}}$
> OC test (LV side): $$P_i = P_{oc}, \quad \cos\phi_0 = \frac{P_{oc}}{V_{oc} I_{oc}}, \quad R_c = \frac{V_{oc}^2}{P_{oc}}, \quad X_m = \frac{V_{oc}}{I_{oc}\sin\phi_0}$$ SC test (HV side): $$Z_e = \frac{V_{sc}}{I_{sc}}, \quad R_e = \frac{P_{sc}}{I_{sc}^2}, \quad X_e = \sqrt{Z_e^2 - R_e^2}, \quad P_{\text{cu,FL}} = P_{sc}\left(\frac{I_{\text{FL}}}{I_{sc}}\right)^2$$

> [!question]- TXF6. Percentage resistance $\%R$, reactance $\%X$, impedance $\%Z$, and symmetrical bolted short-circuit fault current $I_{\text{fault}}$
> $$\%R = \frac{I_1 R_{e1}}{V_1}\times 100\%, \quad \%X = \frac{I_1 X_{e1}}{V_1}\times 100\%, \quad \%Z = \sqrt{(\%R)^2 + (\%X)^2}$$ $$I_{\text{fault}} = \frac{I_{\text{FL}}}{Z_{\text{pu}}} = I_{\text{FL}} \cdot \frac{100}{\%Z}$$

> [!question]- TXF7. Approximate voltage regulation (at load fraction $x$) and conditions for maximum regulation $\text{VR}_{\max}$ and zero regulation $\text{VR} = 0$
> $$\text{VR} \approx x(\%R\cos\phi \pm \%X\sin\phi) = \frac{I_2(R_{e2}\cos\phi \pm X_{e2}\sin\phi)}{V_2}\times 100\%$$ ($+$ for lagging PF, $-$ for leading PF). Maximum VR: $\text{VR}_{\max} = \%Z$ at lagging $\tan\phi_{\max} = X_e/R_e$ ($\cos\phi_{\max} = R_e/Z_e$). Zero VR: leading $\tan\phi_{\text{zero}} = R_e/X_e$ ($\cos\phi_{\text{zero}} = X_e/Z_e$).

> [!question]- TXF8. Core-loss separation into hysteresis loss $P_h$ and eddy-current loss $P_e$ at constant peak flux density $B_m$
> $$P_i = P_h + P_e = k_h f B_m^{1.6} + k_e f^2 B_m^2 t^2$$ At constant $B_m$ (constant $V/f$): $$P_i = A f + B f^2 \implies \frac{P_i}{f} = A + B f$$ with $A$ in W/Hz and $B$ in $\text{W/Hz}^2$.

> [!question]- TXF9. Commercial efficiency $\eta$, load fraction $x_{\max}$ and kVA $S_{\max}$ for maximum efficiency, and maximum efficiency $\eta_{\max}$
> $$\eta = \frac{x S_{\text{rated}}\cos\phi}{x S_{\text{rated}}\cos\phi + P_i + x^2 P_{\text{cu,FL}}}\times 100\%$$ $$x_{\max} = \sqrt{\frac{P_i}{P_{\text{cu,FL}}}}, \qquad S_{\max} = x_{\max} S_{\text{rated}}, \qquad \eta_{\max} = \frac{S_{\max}\cos\phi}{S_{\max}\cos\phi + 2 P_i}\times 100\%$$

> [!question]- TXF10. 24-hour all-day (energy) efficiency $\eta_{\text{all-day}}$ of a distribution transformer
> $$\eta_{\text{all-day}} = \frac{\sum P_k t_k}{\sum P_k t_k + 24 P_i + \sum x_k^2 P_{\text{cu,FL}} t_k}\times 100\%$$ where $\sum t_k = 24\text{ h}$, $x_k = S_k/S_{\text{rated}} = P_k/(S_{\text{rated}}\text{PF}_k)$, and energies are in kWh.

> [!question]- TXF11. Autotransformer kVA boost $S_{\text{auto}}$ from a two-winding unit $S_{2\text{w}}$, conductive/inductive power split, and copper saving
> $$S_{\text{auto}} = S_{2\text{w}}\left(\frac{V_H}{V_H - V_L}\right), \qquad S_{\text{cond}} = \frac{V_L}{V_H} S_{\text{auto}}, \qquad S_{\text{ind}} = \left(1 - \frac{V_L}{V_H}\right) S_{\text{auto}} = S_{2\text{w}}$$ $$\text{Copper saving} = \frac{V_L}{V_H}\times 100\%$$

> [!question]- TXF12. Parallel transformer complex load sharing (on a common kVA base) and open-delta ($V$-$V$) bank rating and unit load
> Parallel sharing (same turns ratio): $$\mathbf{S}_A = \mathbf{S}_L\left(\frac{\mathbf{Z}_B}{\mathbf{Z}_A + \mathbf{Z}_B}\right)^*, \qquad \%Z_{\text{new}} = \%Z_{\text{old}}\frac{S_{\text{base}}}{S_{\text{unit}}}$$ Open-delta ($V$-$V$): $$S_{V\text{-}V} = \sqrt{3}\, S_{\text{unit}} = 0.5774\, S_{\Delta\text{-}\Delta}, \qquad S_{\text{unit}} = \frac{S_L}{\sqrt{3}}$$


## Problems with fresh numbers

### TXP1

A single-phase transformer has $N_1 = 300$ primary turns, $N_2 = 800$ secondary turns, and a net silicon-steel core cross-sectional area $A_c = 60\text{ cm}^2$. The primary is energized at $V_1 = 520\text{ V}$, $f = 50\text{ Hz}$ on no-load, drawing $I_0 = 1.15\text{ A}$ and $P_0 = 110\text{ W}$. Assume $E_1 \approx V_1$.

> [!question]- Part 1. Calculate the induced secondary voltage $E_2$ (V) and peak core flux density $B_m$ (T).
> **Hint**
>
> Use $a = N_1/N_2$, $E_2 = E_1/a$, and $E_1 = 4.44 f N_1 B_m A_c$ with $A_c$ converted to $\text{m}^2$.
>
> **Work**
>
> $a = 300/800 = 0.3750$, so $E_2 = 520/0.3750 = 1,386.7\text{ V}$. With $A_c = 60\times 10^{-4}\text{ m}^2$, $B_m = 520/(4.44\times 50\times 300\times 60\times 10^{-4}) = 1.301\text{ T}$.
>
> **Answer:** $E_2 = 1,386.7$ V; $B_m = 1.301$ T

> [!question]- Part 2. Find the core-loss current $I_w$ (A), magnetizing current $I_\mu$ (A), and no-load power factor $\cos\phi_0$.
> **Hint**
>
> $I_w = P_0/V_1$, $\cos\phi_0 = I_w/I_0$, and $I_\mu = \sqrt{I_0^2 - I_w^2}$.
>
> **Work**
>
> $I_w = 110/520 = 0.212\text{ A}$, $\cos\phi_0 = 0.212/1.15 = 0.184$, and $I_\mu = \sqrt{1.15^2 - 0.212^2} = 1.130\text{ A}$.
>
> **Answer:** $I_w = 0.2115$ A; $I_\mu = 1.130$ A; $\cos\phi_0 = 0.1839$

### TXP2

A $230/920\text{ V}$, $50\text{ Hz}$ single-phase step-up transformer gives the following test readings: OC test on the LV primary side: $V_{oc} = 230\text{ V}$, $I_{oc} = 1.20\text{ A}$, $P_{oc} = 120\text{ W}$; SC test on the HV secondary side: $V_{sc} = 16\text{ V}$, $I_{sc} = 8\text{ A}$, $P_{sc} = 60\text{ W}$.

> [!question]- Part 1. Find the shunt core parameters $R_c$ and $X_m$ (in $\Omega$) referred to the LV primary side.
> **Hint**
>
> Compute $\cos\phi_0 = P_{oc}/(V_{oc}I_{oc})$, then $I_w = I_{oc}\cos\phi_0$, $I_\mu = I_{oc}\sin\phi_0$, $R_c = V_{oc}/I_w$, $X_m = V_{oc}/I_\mu$.
>
> **Work**
>
> $\cos\phi_0 = 120/(230\times 1.20) = 0.4348$, $\sin\phi_0 = 0.9005$, $I_w = 0.5217\text{ A}$, $I_\mu = 1.0806\text{ A}$, giving $R_c = 230/0.5217 = 440.8\ \Omega$ and $X_m = 230/1.0806 = 212.8\ \Omega$.
>
> **Answer:** $R_c = 440.8$ ohm; $X_m = 212.8$ ohm

> [!question]- Part 2. Find the equivalent series parameters $R_{e1}$ and $X_{e1}$ (in $\Omega$) referred to the LV primary side.
> **Hint**
>
> Compute $Z_{e2} = V_{sc}/I_{sc}$, $R_{e2} = P_{sc}/I_{sc}^2$, $X_{e2} = \sqrt{Z_{e2}^2 - R_{e2}^2}$, then multiply by $a^2 = (V_1/V_2)^2$.
>
> **Work**
>
> $Z_{e2} = 16/8 = 2.000\ \Omega$, $R_{e2} = 60/8^2 = 0.9375\ \Omega$, $X_{e2} = 1.7667\ \Omega$. With $a = 230/920 = 0.2500$, $R_{e1} = a^2 R_{e2} = 0.0586\ \Omega$ and $X_{e1} = a^2 X_{e2} = 0.1104\ \Omega$.
>
> **Answer:** $R_{e1} = 0.05859$ ohm; $X_{e1} = 0.1104$ ohm

> [!question]- Part 3. Estimate the secondary terminal voltage $V_2$ (V) when supplying a $7.0\text{ kW}$ load at $0.75$ lagging PF with $V_1 = 230\text{ V}$.
> **Hint**
>
> Use $I_2 \approx P_{\text{load}}/(E_2\cos\phi_2)$ with $E_2 = 920\text{ V}$, then $V_2 = E_2 - I_2(R_{e2}\cos\phi_2 + X_{e2}\sin\phi_2)$.
>
> **Work**
>
> $I_2 = (7.0\times 1000)/(920\times 0.75) = 10.145\text{ A}$, $\Delta V_2 = 10.145[(0.9375)(0.75) + (1.7667)(0.6614)] = 18.99\text{ V}$, so $V_2 = 920 - 18.99 = 901.0\text{ V}$.
>
> **Answer:** $V_2 = 901.0$ V

### TXP3

A single-phase transformer has a full-load percentage resistance drop $\%R = 1.25\%$ and percentage reactance drop $\%X = 4.5\%$.

> [!question]- Part 1. Find the full-load voltage regulation (%) at $0.75$ lagging PF and at $0.75$ leading PF.
> **Hint**
>
> Use $\text{VR} = \%R\cos\phi \pm \%X\sin\phi$ ($+$ lag, $-$ lead).
>
> **Work**
>
> With $\sin\phi = \sqrt{1 - 0.75^2} = 0.6614$, $\text{VR}_{\text{lag}} = (1.25)(0.75) + (4.5)(0.6614) = 3.91\%$ and $\text{VR}_{\text{lead}} = (1.25)(0.75) - (4.5)(0.6614) = -2.04\%$.
>
> **Answer:** $\text{VR}_{\text{lag}} = 3.914$ %; $\text{VR}_{\text{lead}} = -2.039$ %

> [!question]- Part 2. Find the maximum full-load voltage regulation $\text{VR}_{\max}$ (%) and the lagging power factor at which it occurs.
> **Hint**
>
> $\text{VR}_{\max} = \%Z = \sqrt{(\%R)^2 + (\%X)^2}$ at lagging $\cos\phi_{\max} = \%R/\%Z$.
>
> **Work**
>
> $\text{VR}_{\max} = \sqrt{1.25^2 + 4.5^2} = 4.67\%$ at lagging $\text{PF}_{\max} = 1.25/4.670 = 0.268$.
>
> **Answer:** $\text{VR}_{\max} = 4.670$ %; $\text{PF}_{\max} = 0.2676$

> [!question]- Part 3. Find the leading power factor that produces zero voltage regulation.
> **Hint**
>
> Zero VR occurs at leading $\tan\phi_{\text{zero}} = \%R/\%X$, so $\cos\phi_{\text{zero}} = \%X/\%Z$.
>
> **Work**
>
> $\text{PF}_{\text{zero}} = \%X/\%Z = 4.5/4.670 = 0.964$ leading.
>
> **Answer:** $\text{PF}_{\text{zero}} = 0.9635$

### TXP4

A $300\text{ kVA}$, $60\text{ Hz}$ single-phase transformer has a full-load copper loss $P_{\text{cu,FL}} = 2.2\text{ kW}$. At constant peak flux density $B_m$, its core loss measures $1,188.0\text{ W}$ at $45\text{ Hz}$ and $2,132.0\text{ W}$ at $65\text{ Hz}$.

> [!question]- Part 1. Separate the core loss at $60\text{ Hz}$ into hysteresis loss $P_h$ (W) and eddy-current loss $P_e$ (W).
> **Hint**
>
> Use $P_i/f = A + Bf$ at both frequencies to solve for $A$ and $B$, then $P_h = A f_3$ and $P_e = B f_3^2$.
>
> **Work**
>
> $B = (2,132.0/65 - 1,188.0/45)/(65 - 45) = 0.32\text{ W/Hz}^2$ and $A = 1,188.0/45 - B(45) = 12.0\text{ W/Hz}$. At $60\text{ Hz}$, $P_h = (12.0)(60) = 720.0\text{ W}$ and $P_e = (0.32)(60)^2 = 1,152.0\text{ W}$ (total $P_i = 1.872\text{ kW}$).
>
> **Answer:** $P_h = 720.0$ W; $P_e = 1,152.0$ W

> [!question]- Part 2. Using the $60\text{ Hz}$ core loss $P_i$, find the kVA load for maximum efficiency $S_{\max}$ (kVA) and maximum efficiency $\eta_{\max}$ (%) at unity PF.
> **Hint**
>
> $S_{\max} = S_{\text{rated}}\sqrt{P_i/P_{\text{cu,FL}}}$, and total loss at peak efficiency is $2 P_i$.
>
> **Work**
>
> $x_{\max} = \sqrt{1.872/2.2} = 0.9224$, $S_{\max} = (0.9224)(300) = 276.73\text{ kVA}$, and $\eta_{\max} = 276.73/(276.73 + 2\times 1.872)\times 100\% = 98.67\%$.
>
> **Answer:** $S_{\max} = 276.73$ kVA; $\eta_{\max} = 98.67$ %

> [!question]- Part 3. Find the commercial efficiency $\eta$ (%) at load fraction $x = 0.75$ and $0.85$ PF.
> **Hint**
>
> $P_{\text{out}} = x S_{\text{rated}}\cos\phi$ and $P_{\text{cu}} = x^2 P_{\text{cu,FL}}$.
>
> **Work**
>
> $P_{\text{out}} = (0.75)(300)(0.85) = 191.25\text{ kW}$, $P_{\text{cu}} = (0.75)^2(2.2) = 1.238\text{ kW}$, so $\eta = 191.25/(191.25 + 1.872 + 1.238)\times 100\% = 98.40\%$.
>
> **Answer:** $\eta = 98.40$ %

### TXP5

A $400\text{ kVA}$ distribution transformer has full-load copper loss $P_{\text{cu,FL}} = 6.0\text{ kW}$ and constant core loss $P_i = 2.5\text{ kW}$. Over 24 hours it serves: $288.0\text{ kW}$ at $0.80$ PF for $6\text{ h}$; $225.0\text{ kW}$ at $0.75$ PF for $9\text{ h}$; $102.0\text{ kW}$ at $0.85$ PF for $4\text{ h}$; and no-load for $5\text{ h}$.

> [!question]- Part 1. Find the 24-hour output energy $E_{\text{out}}$ (kWh) and 24-hour copper energy loss $E_{\text{cu}}$ (kWh).
> **Hint**
>
> Convert each block from kW to kVA ($S_k = P_k/\text{PF}_k$, $x_k = S_k/S_{\text{rated}}$) before computing $E_{\text{cu}} = \sum t_k x_k^2 P_{\text{cu,FL}}$.
>
> **Work**
>
> $E_{\text{out}} = (6)(288.0) + (9)(225.0) + (4)(102.0) = 4,161.0\text{ kWh}$. Load fractions are $x_1 = 0.90$, $x_2 = 0.75$, $x_3 = 0.30$, giving $E_{\text{cu}} = 6.0[(6)(0.90)^2 + (9)(0.75)^2 + (4)(0.30)^2] = 61.69\text{ kWh}$.
>
> **Answer:** $E_{\text{out}} = 4,161.0$ kWh; $E_{\text{cu}} = 61.69$ kWh

> [!question]- Part 2. Compute the 24-hour all-day efficiency $\eta_{\text{all-day}}$ (%).
> **Hint**
>
> Core loss runs for all 24 hours: $E_{\text{iron}} = 24 P_i$, and $\eta_{\text{all-day}} = E_{\text{out}}/(E_{\text{out}} + E_{\text{iron}} + E_{\text{cu}})\times 100\%$.
>
> **Work**
>
> $E_{\text{iron}} = 24(2.5) = 60.0\text{ kWh}$, so $\eta_{\text{all-day}} = 4,161.0/(4,161.0 + 60.0 + 61.69)\times 100\% = 97.16\%$.
>
> **Answer:** $\eta_{\text{all-day}} = 97.16$ %

### TXP6

A $110\text{ kVA}$, $6900/2300\text{ V}$ two-winding transformer is reconnected as an additive step-down autotransformer supplying $6900\text{ V}$ from a $9,200\text{ V}$ line.

> [!question]- Part 1. Find the new autotransformer kVA rating $S_{\text{auto}}$ (kVA) and the percentage copper saving relative to a two-winding unit of the same rating.
> **Hint**
>
> $S_{\text{auto}} = S_{2\text{w}} \cdot V_H/(V_H - V_L)$ and copper saving $= (V_L/V_H)\times 100\%$.
>
> **Work**
>
> $S_{\text{auto}} = (110)(9,200/2300) = 440.0\text{ kVA}$ and copper saving $= (6900/9,200)\times 100\% = 75.00\%$.
>
> **Answer:** $S_{\text{auto}} = 440.0$ kVA; $\text{Cu saving} = 75.00$ %

> [!question]- Part 2. Find the conductively transferred power $S_{\text{cond}}$ (kVA) and inductively transferred power $S_{\text{ind}}$ (kVA).
> **Hint**
>
> $S_{\text{cond}} = (V_L/V_H)S_{\text{auto}}$ and $S_{\text{ind}} = S_{\text{auto}} - S_{\text{cond}} = S_{2\text{w}}$.
>
> **Work**
>
> $S_{\text{cond}} = (6900/9,200)(440.0) = 330.0\text{ kVA}$ and $S_{\text{ind}} = 440.0 - 330.0 = 110.0\text{ kVA}$.
>
> **Answer:** $S_{\text{cond}} = 330.0$ kVA; $S_{\text{ind}} = 110.0$ kVA

### TXP7

A $2.5\text{ MVA}$, $33.0/4.16\text{ kV}$, $\Delta$-$Y$ three-phase transformer has primary winding resistance $R_1 = 4.0\ \Omega/\text{phase}$ (HV $\Delta$ side), secondary winding resistance $R_2 = 0.16\ \Omega/\text{phase}$ (LV $Y$ side), and percentage impedance $\%Z = 8.5\%$. It operates at full load and $0.85$ lagging PF.

> [!question]- Part 1. Find the per-phase winding turns ratio $a_{\text{ph}}$ and full-load secondary line current $I_{L2}$ (A).
> **Hint**
>
> On the $\Delta$ primary, $V_{\text{ph1}} = V_{L1}$; on the $Y$ secondary, $V_{\text{ph2}} = V_{L2}/\sqrt{3}$. Then $a_{\text{ph}} = V_{\text{ph1}}/V_{\text{ph2}}$ and $I_{L2} = S_{3\phi}/(\sqrt{3} V_{L2})$.
>
> **Work**
>
> $V_{\text{ph2}} = 4.16\times 10^3/\sqrt{3} = 2,401.8\text{ V}$, $a_{\text{ph}} = 33,000/2,401.8 = 13.740$, and $I_{L2} = (2.5\times 10^6)/(\sqrt{3}\times 4.16\times 10^3) = 346.97\text{ A}$.
>
> **Answer:** $a_{\text{ph}} = 13.740$; $I_{L2} = 346.97$ A

> [!question]- Part 2. Find the equivalent resistance $R_{e2}$ and reactance $X_{e2}$ per phase (in $\Omega$) referred to the secondary.
> **Hint**
>
> $R_{e2} = R_2 + R_1/a_{\text{ph}}^2$, $Z_{e2} = (\%Z/100)(V_{\text{ph2}}/I_{L2})$, and $X_{e2} = \sqrt{Z_{e2}^2 - R_{e2}^2}$.
>
> **Work**
>
> $R_{e2} = 0.16 + 4.0/13.740^2 = 0.1812\ \Omega$, $Z_{e2} = (8.5/100)(2,401.8/346.97) = 0.5884\ \Omega$, so $X_{e2} = \sqrt{0.5884^2 - 0.1812^2} = 0.5598\ \Omega$.
>
> **Answer:** $R_{e2} = 0.1812$ ohm; $X_{e2} = 0.5598$ ohm

> [!question]- Part 3. Calculate the loaded secondary line voltage $V_{L2,\text{load}}$ (kV) and full-load percentage voltage regulation $\text{VR}$ (%).
> **Hint**
>
> $\Delta V_{\text{ph2}} = I_{L2}(R_{e2}\cos\phi + X_{e2}\sin\phi)$, $V_{L2,\text{load}} = \sqrt{3}(V_{\text{ph2}} - \Delta V_{\text{ph2}})$, and $\text{VR} = (\Delta V_{\text{ph2}}/V_{\text{ph2}})\times 100\%$.
>
> **Work**
>
> $\Delta V_{\text{ph2}} = 346.97[(0.1812)(0.85) + (0.5598)(0.5268)] = 155.8\text{ V}$, $V_{L2,\text{load}} = \sqrt{3}(2,401.8 - 155.8)/1000 = 3.890\text{ kV}$, and $\text{VR} = (155.8/2,401.8)\times 100\% = 6.48\%$.
>
> **Answer:** $V_{L2,\text{load}} = 3.890$ kV; $\text{VR} = 6.485$ %

### TXP8

A $\Delta$-$\Delta$ bank of three identical $37.5\text{ kVA}$ single-phase transformers supplies a balanced $92.3\text{ kVA}$ three-phase load. One unit is removed for maintenance and the remaining two continue operating in open-delta ($V$-$V$).

> [!question]- Part 1. Find the kVA carried by each remaining unit $S_{\text{unit},V\text{-}V}$ (kVA) and its percentage of rated load (%).
> **Hint**
>
> In open-delta ($V$-$V$), each unit supplies $S_L/\sqrt{3}$ (not $S_L/2$).
>
> **Work**
>
> $S_{\text{unit},V\text{-}V} = 92.3/\sqrt{3} = 53.29\text{ kVA}$, which is $(53.29/37.5)\times 100\% = 142.1\%$ of rated load.
>
> **Answer:** $S_{\text{unit},V\text{-}V} = 53.29$ kVA; $\%\text{ rated load} = 142.1$ %

> [!question]- Part 2. Find the safe kVA rating of the $V$-$V$ bank $S_{V\text{-}V,\text{rated}}$ (kVA) and the percentage overload on each remaining unit (%).
> **Hint**
>
> $S_{V\text{-}V,\text{rated}} = \sqrt{3} S_{\text{unit}}$ and $\%\text{ overload} = \%\text{ rated load} - 100\%$.
>
> **Work**
>
> $S_{V\text{-}V,\text{rated}} = \sqrt{3}(37.5) = 64.95\text{ kVA}$, and each unit is overloaded by $142.1\% - 100\% = 42.1\%$.
>
> **Answer:** $S_{V\text{-}V,\text{rated}} = 64.95$ kVA; $\%\text{ overload} = 42.11$ %


## Terms

> [!question]- TXT1. Core-type vs. shell-type transformer construction
> Core-type has two limbs, one closed flux loop, and concentric cylindrical LV/HV coils (easier cooling and repair at high voltage). Shell-type has three limbs (center limb double area), interleaved pancake coils on the center limb, and two parallel flux paths ($\Phi_m/2$ each outer limb) for stronger short-circuit bracing.

> [!question]- TXT2. Silicon-steel laminations and stacking factor ($k_s$)
> Adding $3\%$ to $4\%$ silicon narrows the hysteresis loop to cut hysteresis loss, while thin varnished laminations ($0.30$ to $0.50\text{ mm}$) cut eddy-current loss ($P_e \propto t^2$). Because varnish occupies part of the stack, net iron area is $A_c = k_s A_{\text{gross}}$ with $k_s \approx 0.90$.

> [!question]- TXT3. Turns ratio ($a$) vs. Theraja's transformation ratio ($K$)
> IEEE/ANSI defines turns ratio as $a = N_1/N_2 = V_1/V_2$ (so $\mathbf{Z}_2' = a^2\mathbf{Z}_2$), whereas Theraja defines $K = N_2/N_1 = 1/a$ (so $\mathbf{Z}_2' = \mathbf{Z}_2/K^2$). Regardless of notation, impedances referred to the HV side are always larger than on the LV side.

> [!question]- TXT4. No-load exciting current ($I_0$) and its two components
> Typically $2\%$ to $5\%$ of full-load current at a low lagging power factor ($\cos\phi_0 \approx 0.15$ to $0.35$). It decomposes into core-loss current $I_w$ (in phase with $V_1$) and magnetizing current $I_\mu$ (in phase with $\Phi_m$, lagging $V_1$ by $90^\circ$).

> [!question]- TXT5. Open-circuit (OC) test vs. short-circuit (SC) test
> The OC test applies rated voltage at rated frequency to the LV side (HV open) to measure core loss $P_i = P_{oc}$, $R_c$, and $X_m$. The SC test applies reduced voltage ($3\%$ to $10\%$) to the HV side (LV shorted) at rated current to measure full-load copper loss $P_{\text{cu,FL}} = P_{sc}$, $R_e$, and $X_e$.

> [!question]- TXT6. Percentage impedance ($\%Z$) of a transformer
> The percentage of rated voltage needed in a short-circuit test to circulate rated full-load current: $\%Z = (I_{\text{FL}} Z_e / V_{\text{rated}})\times 100\% = \sqrt{(\%R)^2 + (\%X)^2}$. It is identical from either side and directly sets bolted fault current ($I_{\text{fault}} = I_{\text{FL}}/Z_{\text{pu}}$).

> [!question]- TXT7. Voltage regulation (VR): IEEE 'regulation up' vs. British/Theraja 'regulation down'
> Percentage change in secondary voltage from no-load to full-load at constant $V_1$ and PF. IEEE uses full-load voltage $V_{2,\text{FL}}$ in the denominator; Theraja uses no-load voltage $E_2$. Both yield the same approximate expression $x(\%R\cos\phi \pm \%X\sin\phi)$.

> [!question]- TXT8. Commercial efficiency vs. all-day (energy) efficiency
> Commercial efficiency is the instantaneous power ratio $P_{\text{out}}/P_{\text{in}}$ at steady load. All-day efficiency is the 24-hour energy ratio (kWh out / kWh in) used for distribution transformers whose primaries remain energized continuously all day.

> [!question]- TXT9. Autotransformer (common winding, series winding, and conductive/inductive transfer)
> A single tapped winding providing no galvanic isolation, where the common winding carries the difference current $I_2 - I_1$. Part of the kVA flows conductively ($V_L/V_H$) and only the remainder ($1 - V_L/V_H$) is transformed inductively, saving copper and reducing losses.

> [!question]- TXT10. Instrument transformers: Potential Transformer (PT) vs. Current Transformer (CT)
> PTs connect in parallel across high-voltage lines to step voltage down to $110\text{ V}$ or $120\text{ V}$ for meters and relays. CTs connect in series with power lines to step high current down to $5\text{ A}$ or $1\text{ A}$.


## Theory check

> [!question]- TXC1. What happens if a $60\text{ Hz}$ transformer is connected to a $50\text{ Hz}$ supply at the same rated voltage, or to steady DC?
> Since $B_m \propto V/f$, dropping frequency from $60\text{ Hz}$ to $50\text{ Hz}$ at fixed $V$ raises peak flux density by $60/50 = 1.20$ ($+20\%$), pushing the core into saturation with excessive magnetizing current and heating. On steady DC ($f = 0$), induced counter-EMF is zero, so current is limited only by tiny $R_1$ and burns out the winding.

> [!question]- TXC2. Why are transformers rated in kVA rather than kW?
> Core loss depends on voltage ($V^2/R_c$) and copper loss depends on current ($I^2R$). Neither loss depends on load power factor $\cos\phi$, so total heat generation and temperature rise are governed by apparent power $S = VI$ (kVA).

> [!question]- TXC3. Why is the OC test normally performed on the LV side and the SC test on the HV side?
> The OC test requires rated voltage, which is safer to supply and produces a larger, easier-to-read no-load current on the LV side. The SC test requires rated current at low voltage ($3\%$ to $10\%$), which gives a smaller, easier-to-control current and measurable voltage drop on the HV side.

> [!question]- TXC4. When can transformer voltage regulation become zero or negative?
> Only at a leading (capacitive) power factor. Zero regulation occurs when $\tan\phi_{\text{lead}} = R_e/X_e$ ($\cos\phi = X_e/Z_e$), and any more-capacitive leading PF gives negative regulation, meaning secondary terminal voltage rises above no-load voltage under load.

> [!question]- TXC5. Why are distribution transformers designed for peak efficiency near $50\%$ to $60\%$ load, unlike power transformers ($75\%$ to $85\%$)?
> Distribution transformers stay energized 24 hours a day even during light overnight demand, so constant core loss accumulates as $24 P_i$. Designing them with low core loss ($P_i < P_{\text{cu,FL}}$) places $x_{\max} = \sqrt{P_i/P_{\text{cu,FL}}}$ near $50\%$ to $60\%$ load and maximizes all-day energy efficiency.

> [!question]- TXC6. Why are autotransformers restricted to near-unity voltage ratios ($V_L/V_H \ge 0.5$)?
> Because primary and secondary share a direct metallic connection with no galvanic isolation. If the common winding opens on a high-ratio step-down autotransformer, the full high-side voltage $V_H$ appears directly across the low-voltage load.

> [!question]- TXC7. What are the two essential and two desirable conditions for parallel operation of single-phase transformers?
> Essential: (1) same polarity (opposite polarity causes a dead-short $2E_2$ circulating current) and (2) same no-load voltage ratio (unequal ratios drive continuous no-load circulating current). Desirable: (3) same $\%Z$ on each unit's own kVA base (proportional kVA sharing) and (4) same $X/R$ ratio (same operating PF).

> [!question]- TXC8. Why must an energized CT secondary never be open-circuited, and what capacity ratios govern an open-delta ($V$-$V$) bank?
> Opening an energized CT secondary removes opposing secondary demagnetizing MMF so full feeder current magnetizes and violently saturates the core, inducing lethal voltage spikes across the open terminals. In an open-delta ($V$-$V$) bank, bank capacity drops to $1/\sqrt{3} = 57.74\%$ of the $\Delta$-$\Delta$ rating, the two remaining units run at $86.60\%$ utilization ($\cos 30^\circ$), and removing one unit from a $\Delta$-$\Delta$ bank increases load per remaining unit by $73.2\%$.
