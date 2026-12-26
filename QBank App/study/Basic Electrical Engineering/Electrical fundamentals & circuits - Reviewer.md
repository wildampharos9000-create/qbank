---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electrical Engineering
topic: "Electrical fundamentals & circuits"
drill: bee-electrical-fundamentals-and-circuits
board-subject: MESL
tags:
  - basic-electrical-engineering
  - reviewer
---

# Electrical fundamentals & circuits - Reviewer

> [!abstract] What this lesson asks for
> - Compute charge, current, voltage, wire resistance, diameter scaling, and temperature rise in copper conductors.
> - Solve DC networks using KCL, KVL, series-parallel reduction, voltage and current dividers, Wye-Delta transforms, Thevenin/Norton equivalents, and maximum power transfer.
> - Calculate DC power, energy bills, Joule heating of water, hoist motor efficiency, and basic battery/direct-conversion behavior.
> - Evaluate Coulomb's law, series and parallel capacitors, stored energy, and first-order RC/RL transients.
> - Analyze magnetic circuits, flux density, hysteresis loops, Faraday's law, and self-inductance.
> - Solve single-phase AC RLC circuits, power triangles, shunt-capacitor power factor correction, and resonance.
> - Apply balanced three-phase Wye and Delta relations and the two-wattmeter method.

Full treatment, derivations, and every worked step: [[Electrical fundamentals & circuits]].

## 1. Terms

- **Electric current ($I$)**: Rate of charge flow past a cross-section ($1\text{ A} = 1\text{ C/s}$). Conventional current flows opposite to electron drift in metals.
- **Voltage ($V$ or $E$)**: Energy required per unit positive charge ($1\text{ V} = 1\text{ J/C}$). A positive drop $V_{ab}$ means point $a$ is higher in potential than $b$.
- **Resistance ($R$) and conductance ($G$)**: $R$ opposes current and dissipates heat ($\Omega$); $G = 1/R$ measures ease of conduction in Siemens ($\text{S}$).
- **Temperature coefficient ($\alpha_1$)**: Fractional resistance change per $^\circ\text{C}$ above $T_1$. Pure metals have positive $\alpha$; carbon and semiconductors have negative $\alpha$.
- **KCL and KVL**: KCL conserves charge at every node ($\sum I_{\text{in}} = \sum I_{\text{out}}$); KVL conserves energy around every closed loop ($\sum V = 0$).
- **Thevenin and Norton equivalents**: Linear two-terminal reductions replacing a network with $V_{\text{th}}$ in series with $R_{\text{th}}$, or $I_N = V_{\text{th}}/R_{\text{th}}$ in parallel with $R_N = R_{\text{th}}$.
- **Electrochemical cells and direct converters**: Primary cells (carbon-zinc, alkaline, mercury-oxide) are single-use; secondary cells (lead-acid with $\text{H}_2\text{SO}_4$, Ni-Cd, Li-ion) recharge. Lead-acid state of charge is checked with a hydrometer ($1.26$ to $1.28$ charged; $0.5\%$ to $1\%$ daily self-discharge). Fuel cells convert chemical energy to electricity continuously; photovoltaic cells convert light; thermionic converters convert heat.
- **Dielectric**: An insulator where deposited charge stays confined where placed because free electrons are absent.
- **Magnetic flux ($\Phi$) and flux density ($B$)**: $\Phi$ is total field ($\text{Wb}$); $B = \Phi/A$ is flux per unit area in teslas ($\text{T} = \text{Wb/m}^2$). Magnetic field lines form closed loops and never cross.
- **Hysteresis loop**: Lag of $B$ behind $H$ in ferromagnetic cores. Retentivity ($B_r$) is residual flux at $H = 0$; coercivity ($H_c$) is reverse $H$ needed to bring $B$ to zero. Loop area equals core energy loss per unit volume per cycle.
- **Phasor and power factor ($\text{PF}$)**: An RMS phasor $\mathbf{V} = V_{\text{rms}}\angle\phi$ converts steady-state AC sinusoids into complex algebra. $\text{PF} = P/S = \cos\theta$ measures the fraction of apparent power doing real work.
- **Resonance**: Frequency where $X_L = X_C$ ($\theta = 0^\circ$, $\text{PF} = 1$). Series resonance minimizes $Z = R$ and maximizes $I$; parallel resonance maximizes $Z$ and minimizes line current.

![[bee-01-ohms-law-and-resistance-temp.webp|420]]
*Linear ohmic vs. non-ohmic $I$-$V$ curves and annealed copper $R$-$T$ line with $-234.5^\circ\text{C}$ intercept. Theraja Ch. 1, Figs. 1.6-1.7, p. 11.*

## 2. Formulas

**DC basics, resistance, and temperature** ($Q$ C, $t$ s, $W$ J, $L$ m, $A$ $\text{m}^2$, $d$ m, $\rho$ $\Omega\cdot\text{m}$, $T$ $^\circ\text{C}$): $$I = \frac{Q}{t}, \qquad V = \frac{W}{Q}, \qquad V = IR, \qquad G = \frac{1}{R}$$ $$R = \rho\frac{L}{A} = \frac{4\rho L}{\pi d^2}, \qquad \frac{R_1}{R_2} = \left(\frac{d_2}{d_1}\right)^2, \qquad R_2 = R_1[1 + \alpha_1(T_2 - T_1)]$$ For annealed copper, $T_0 = -234.5^\circ\text{C}$: $\frac{R_2}{R_1} = \frac{234.5 + T_2}{234.5 + T_1}$ and $\alpha_T = \frac{1}{234.5 + T}$.

**DC networks and power** ($P$ W, $c_p = 4187\text{ J/(kg}\cdot\text{K)}$ for water, $g = 9.81\text{ m/s}^2$, $1\text{ hp} = 746\text{ W}$): $$R_s = \sum R_i, \qquad \frac{1}{R_p} = \sum \frac{1}{R_i}, \qquad R_p = \frac{R_1 R_2}{R_1 + R_2}$$ $$V_k = V_s\frac{R_k}{R_{\text{tot}}}, \qquad I_1 = I_T\frac{R_2}{R_1 + R_2}, \qquad V_t = E - Ir$$ $$R_1 = \frac{R_b R_c}{\sum R_\Delta}, \qquad R_a = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_1}, \qquad R_\Delta = 3R_Y\text{ (identical)}$$ $$P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}\text{ at } R_L = R_{\text{th}}\ (\eta = 50\%)$$ $$P = VI = I^2 R = \frac{V^2}{R} = \frac{QV}{t}, \qquad \eta_{\text{th}} I^2 R t = m c_p \Delta T, \qquad \eta = \frac{mgv}{VI}$$

![[bee-02-dc-network-thevenin-wye-delta.webp|420]]
*Wye-Delta resistor equivalence and maximum power transfer curve peaking at $R_L = R_{\text{th}} = 8\ \Omega$ ($\eta = 50\%$). Theraja Ch. 2, pp. 119-140.*

**Electrostatics, capacitance, and RC transients** ($\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, $C$ F, $\tau$ s): $$F = \frac{q_1 q_2}{4\pi\varepsilon_0\varepsilon_r d^2}, \qquad C = \frac{\varepsilon_0\varepsilon_r A}{d}, \qquad Q = CV, \qquad W_C = \frac{1}{2}CV^2$$ $$C_p = \sum C_i, \qquad \frac{1}{C_s} = \sum \frac{1}{C_i}, \qquad \tau_{RC} = RC$$ Charging: $v_C(t) = V_s(1 - e^{-t/\tau})$. Discharging: $v_C(t) = V_0 e^{-t/\tau}$.

![[bee-03-rc-rl-transient-response.webp|420]]
*First-order RC charging and discharging curves for $\tau = 0.50\text{ s}$, $V_s = 100\text{ V}$. Theraja Ch. 5, pp. 244-248.*

**Magnetism, induction, and RL transients** ($\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$, $\mathcal{F}$ A-t, $\ell$ m, $L$ H): $$\mathcal{F} = NI, \qquad \mathcal{R}_m = \frac{\ell}{\mu_0\mu_r A}, \qquad \Phi = \frac{\mathcal{F}}{\mathcal{R}_m}, \qquad B = \frac{\Phi}{A}, \qquad H = \frac{NI}{\ell}$$ $$e = -N\frac{d\Phi}{dt} = -L\frac{di}{dt}, \qquad L = \frac{N^2}{\mathcal{R}_m}, \qquad W_L = \frac{1}{2}LI^2, \qquad \tau_{RL} = \frac{L}{R}$$

![[bee-04-magnetic-circuit-and-bh-loop.webp|420]]
*Toroidal iron-core magnetic circuit analogy and ferromagnetic $B$-$H$ hysteresis loop. Theraja Ch. 6, pp. 266-269; Ch. 8, p. 318.*

**Single-phase AC and three-phase circuits** ($f$ Hz, $\omega = 2\pi f$ rad/s, $V, I$ RMS): $$V_{\text{rms}} = \frac{V_m}{\sqrt{2}}, \qquad V_{\text{avg}} = \frac{2V_m}{\pi}, \qquad K_f = 1.11, \qquad K_p = 1.414$$ $$X_L = \omega L, \qquad X_C = \frac{1}{\omega C}, \qquad Z = \sqrt{R^2 + (X_L - X_C)^2}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}$$ $$P = VI\cos\theta, \qquad Q = VI\sin\theta, \qquad S = VI, \qquad C_{\text{corr}} = \frac{P(\tan\theta_1 - \tan\theta_2)}{\omega V^2}$$ Balanced $3\phi$: $Y$ uses $V_L = \sqrt{3}V_p$, $I_L = I_p$; $\Delta$ uses $V_L = V_p$, $I_L = \sqrt{3}I_p$; both use $P = \sqrt{3}V_L I_L \cos\theta$ and $P_\Delta = 3P_Y$. Two-wattmeter: $P_T = W_1 + W_2$, $\tan\theta = \sqrt{3}\frac{W_1 - W_2}{W_1 + W_2}$.

![[bee-05-ac-phasor-impedance-power-triangle.webp|420]]
*220 $\text{V}_{\text{rms}}$ mains waveform, series RLC impedance triangle, and power triangle with PF correction. Theraja Ch. 11, p. 462; Ch. 13, pp. 522-527.*

![[bee-06-three-phase-wye-delta.webp|420]]
*Balanced Wye and Delta connections with ABC-sequence phasor diagram ($\mathbf{V}_{AB} = \sqrt{3}V_p\angle+30^\circ$). Theraja Ch. 19, pp. 672-676.*

## 3. Worked answers

**1. Charge, voltage, wire scaling, and temperature (copper)** (a) $Q = 1200\text{ C}$, $I = 5.0\text{ A}$ ($10\ \Omega$ unused): $t = \frac{1200\text{ C}}{5.0\text{ C/s}} = 240\text{ s} = \boxed{4.00\text{ min}}$ (b) $W = -30\text{ J}$, $Q = 2\text{ C}$: $V_{ab} = \frac{-30\text{ J}}{2\text{ C}} = \boxed{-15\text{ V}}$ (c) $R_A = 10\ \Omega$, $R_B = 8\ \Omega$, $d_A = 5\text{ mm}$: $d_B = (5\text{ mm})\sqrt{\frac{10\ \Omega}{8\ \Omega}} = \boxed{5.59\text{ mm}}$ (d) $R_1 = 40.0\ \Omega$ at $20^\circ\text{C}$, $T_2 = 75^\circ\text{C}$: $R_2 = (40.0\ \Omega)\frac{234.5 + 75}{234.5 + 20} = \boxed{48.64\ \Omega}$

**2. Voltage divider, series-parallel, and battery** (a) $2\ \Omega$ and $10\ \Omega$ across $440\text{ V}$: $V_1 = (440\text{ V})\frac{2\ \Omega}{2 + 10\ \Omega} = \boxed{73.33\text{ V}}$ (b) $(7\ \Omega \parallel 11\ \Omega) + 15\ \Omega$ across $110\text{ V}$: $R_{\text{par}} = \frac{7 \times 11}{18} = 4.2778\ \Omega$; $R_{\text{eq}} = \boxed{19.28\ \Omega}$; $I_T = \frac{110\text{ V}}{19.2778\ \Omega} = \boxed{5.71\text{ A}}$; $I_7 = (5.7061\text{ A})\frac{11}{18} = \boxed{3.49\text{ A}}$ (c) $E = 1.5\text{ V}$, $r = 0.2\ \Omega$, $R_L = 300\ \Omega$: $I = \frac{1.5\text{ V}}{300.2\ \Omega} = \boxed{4.997\text{ mA}}$; $V_t = (0.004997\text{ A})(300\ \Omega) = \boxed{1.499\text{ V}}$

**3. Thevenin equivalent and maximum power** Given $24\text{ V}$ source, $6\ \Omega$ to node $A$, $12\ \Omega$ from $A$ to $b$, $4\ \Omega$ from $A$ to $a$: $V_{\text{th}} = (24\text{ V})\frac{12}{6 + 12} = \boxed{16.00\text{ V}}$ $R_{\text{th}} = \frac{6 \times 12}{6 + 12} + 4 = \boxed{8.00\ \Omega}$ At $R_L = 12\ \Omega$: $I_L = \frac{16.00\text{ V}}{20.00\ \Omega} = \boxed{0.800\text{ A}}$; $P_L = (0.800\text{ A})^2(12\ \Omega) = \boxed{7.68\text{ W}}$ Max power: $R_{L,\text{opt}} = \boxed{8.00\ \Omega}$; $P_{\max} = \frac{(16.00\text{ V})^2}{4(8.00\ \Omega)} = \boxed{8.00\text{ W}}$

**4. DC power, Joule heating, and hoist efficiency** (a) $97{,}000\text{ C}$, $50\text{ V}$, $1\text{ h}$: $P = \frac{(97{,}000\text{ C})(50\text{ V})}{3600\text{ s}} = \boxed{1.35\text{ kW}}$ (b) $I = 7\text{ A}$, $R = 12\ \Omega$: $P = (7\text{ A})^2(12\ \Omega) = 588\text{ W} = \frac{588}{746} = \boxed{0.788\text{ hp}}$ (c) $1.0\text{ kg}$ water, $\Delta T = 100\text{ K}$, $50\ \Omega$, $3\text{ h}$: $Q_{\text{heat}} = (1.0\text{ kg})(4187\text{ J/(kg}\cdot\text{K)})(100\text{ K}) = 418{,}700\text{ J}$; $I = \sqrt{\frac{418{,}700\text{ J}}{(50\ \Omega)(10{,}800\text{ s})}} = \boxed{0.881\text{ A}}$ (d) Hoist $240\text{ V}$, $12\text{ A}$, $1{,}000\text{ kg}$ at $0.25\text{ m/s}$: $P_{\text{in}} = 2{,}880\text{ W}$; $P_{\text{out}} = (1{,}000)(9.81)(0.25) = 2{,}452.5\text{ W}$; $\eta = \frac{2{,}452.5}{2{,}880} = \boxed{85.16\%}$

**5. Electrostatics, series capacitors, and RC transient** (a) $4\ \mu\text{C}$, $6\ \mu\text{C}$, $d = 0.20\text{ m}$: $F_{\text{air}} = (8.988 \times 10^9)\frac{(4 \times 10^{-6})(6 \times 10^{-6})}{0.20^2} = \boxed{5.39\text{ N}}$; $F_{\text{oil}} = \frac{5.3925}{2.5} = \boxed{2.16\text{ N}}$ (b) Series $C_{\text{eq}} = 7.3\ \mu\text{F}$, $C_1 = 9.6\ \mu\text{F}$, $V = 200\text{ V}$: $C_2 = \left(\frac{1}{7.3} - \frac{1}{9.6}\right)^{-1} = \boxed{30.5\ \mu\text{F}}$; $W = \frac{1}{2}(7.3 \times 10^{-6}\text{ F})(200\text{ V})^2 = \boxed{0.146\text{ J}}$ (c) $R = 10\text{ k}\Omega$, $C = 50\ \mu\text{F}$, $V_s = 100\text{ V}$: $\tau = (10^4)(5 \times 10^{-5}) = \boxed{0.500\text{ s}}$; $v_C(\tau) = 100(1 - e^{-1}) = \boxed{63.21\text{ V}}$; $t_{90\%} = -0.500\ln(0.10) = \boxed{1.15\text{ s}}$

**6. Magnetic circuit and self-inductance** $\ell = 0.40\text{ m}$, $A = 4.0 \times 10^{-4}\text{ m}^2$, $\mu_r = 800$, $N = 500$, $I = 1.2\text{ A}$: $\mathcal{F} = 500(1.2) = \boxed{600\text{ A-t}}$; $\mathcal{R}_m = \frac{0.40}{(4\pi \times 10^{-7})(800)(4.0 \times 10^{-4})} = \boxed{9.95 \times 10^5\text{ A-t/Wb}}$ $\Phi = \frac{600}{994{,}718} = \boxed{0.603\text{ mWb}}$; $B = \frac{6.032 \times 10^{-4}}{4.0 \times 10^{-4}} = \boxed{1.51\text{ T}}$; $H = \frac{600}{0.40} = \boxed{1{,}500\text{ A-t/m}}$ $L = \frac{500^2}{994{,}718} = \boxed{0.251\text{ H}}$; $W_L = \frac{1}{2}(0.2513)(1.2)^2 = \boxed{0.181\text{ J}}$; $e_{\text{avg}} = (0.2513)\frac{1.2}{0.02} = \boxed{15.08\text{ V}}$

**7. Series RLC, power triangle, PF correction, and resonance** $220\text{ V}$, $60\text{ Hz}$, $R = 15\ \Omega$, $L = 80\text{ mH}$, $C = 150\ \mu\text{F}$: $\omega = 2\pi(60) = 376.99\text{ rad/s}$; $X_L = \boxed{30.16\ \Omega}$; $X_C = \boxed{17.68\ \Omega}$; $X_{\text{net}} = 12.48\ \Omega$ $Z = \sqrt{15^2 + 12.475^2} = \boxed{19.51\ \Omega}$; $\theta = \tan^{-1}(12.475/15) = \boxed{39.75^\circ}$ lagging; $I = \frac{220}{19.510} = \boxed{11.28\text{ A}}$; $\text{PF} = \boxed{0.769}$ lagging $S = 220(11.276) = \boxed{2.48\text{ kVA}}$; $P = \boxed{1.91\text{ kW}}$; $Q = \boxed{1.59\text{ kVAR}}$ $f_0 = \frac{1}{2\pi\sqrt{(0.080)(150 \times 10^{-6})}} = \boxed{45.94\text{ Hz}}$ For $\text{PF}_2 = 0.95$ lagging: $Q_c = 1{,}907.3(\tan 39.75^\circ - \tan 18.19^\circ) = 959.4\text{ VAR}$; $C_{\text{corr}} = \frac{959.4}{(376.99)(220^2)} = \boxed{52.6\ \mu\text{F}}$

**8. Balanced three-phase Wye and Delta** $V_L = 400\text{ V}$, $\mathbf{Z}_p = 12 + j9\ \Omega$ ($Z_p = 15.00\ \Omega$, $\cos\theta = 0.80$ lagging, $\sin\theta = 0.60$): (a) Wye: $V_p = \frac{400}{\sqrt{3}} = \boxed{230.9\text{ V}}$; $I_p = I_L = \frac{230.94}{15.00} = \boxed{15.40\text{ A}}$; $S_Y = \boxed{10.67\text{ kVA}}$; $P_Y = \boxed{8.53\text{ kW}}$; $Q_Y = \boxed{6.40\text{ kVAR}}$ (b) Delta: $V_p = \boxed{400\text{ V}}$; $I_p = \frac{400}{15.00} = \boxed{26.67\text{ A}}$; $I_L = \sqrt{3}(26.667) = \boxed{46.19\text{ A}}$; $S_\Delta = \boxed{32.00\text{ kVA}}$; $P_\Delta = \boxed{25.60\text{ kW}}$; $Q_\Delta = \boxed{19.20\text{ kVAR}}$

## 4. Traps

- **Series and parallel capacitors reverse the resistor rules.** Series capacitors always yield $C_{\text{eq}}$ smaller than the smallest branch capacitor.
- **Nameplate AC ratings are RMS.** A $220\text{ V}$ mains rating has $V_{\text{rms}} = 220\text{ V}$ and $V_m = 311.1\text{ V}$. Never divide $220\text{ V}$ by $\sqrt{2}$ again for power.
- **Current divider takes the opposite resistor.** For two parallel branches, $I_1 = I_T R_2/(R_1 + R_2)$. The larger current enters the smaller resistance.
- **Superposition cannot add powers.** Combine branch currents or voltages first, then compute $P = I^2 R$ or $V^2/R$ once.
- **Killing sources for $R_{\text{th}}$.** Voltage sources become short circuits ($V = 0$); current sources become open circuits ($I = 0$).
- **Stretching a wire multiplies $R$ by $n^2$.** Doubling length at constant volume halves cross-sectional area, giving $4R$.
- **Electrical horsepower uses $746\text{ W}$.** Mechanical thermodynamics texts sometimes use $745.7\text{ W}$; on $588\text{ W}$ both round to $0.79\text{ hp}$.[^1]
- **Joule heating unit slips.** Water $c_p = 4.187\text{ kJ/(kg}\cdot\text{K)} = 4187\text{ J/(kg}\cdot\text{K)}$. Convert $\text{kJ}$ to $\text{J}$ and hours to seconds before equating to $I^2 Rt$.
- **Conductance unit is Siemens ($\text{S}$).** Older texts print mho ($\mho$).
- **Magnetic field lines never cross.** Any statement claiming field lines intersect at right angles is false.
- **Three-phase $\cos\theta$ uses the phase impedance angle.** Never use the $30^\circ$ shift between $V_L$ and $V_p$.
- **Utility meters measure energy ($\text{kWh}$), not power ($\text{kW}$).**

[^1]: Electrical references define $1\text{ electrical hp} = 746\text{ W}$ exactly; mechanical references often use $745.7\text{ W}$ ($550\text{ ft}\cdot\text{lbf/s}$). *(Theraja Ch. 3, p. 176)*
