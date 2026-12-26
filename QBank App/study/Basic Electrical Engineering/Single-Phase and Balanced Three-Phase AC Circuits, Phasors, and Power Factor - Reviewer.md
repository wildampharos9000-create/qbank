---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electrical Engineering
topic: "Electrical fundamentals & circuits"
drill: bee-single-phase-and-balanced-three
board-subject: MESL
tags:
  - basic-electrical-engineering
  - ac-circuits
  - reviewer
---

# Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor - Reviewer

> [!abstract] What this lesson asks for
> - Convert between instantaneous sinusoids, RMS/average values, form and peak factors, multi-harmonic RMS values, and RMS phasors.
> - Solve series and parallel $RLC$ circuits using complex impedance $\mathbf{Z}$ and admittance $\mathbf{Y}$, including coil DC/AC tests.
> - Compute series resonance ($f_0$, $Q_0$, $BW$, voltage magnification), parallel tank anti-resonance ($f_r$, $Z_D$), and AC maximum power transfer.
> - Sum bus loads via Boucherot's theorem, construct the power triangle, and size single-phase shunt capacitors for power factor correction.
> - Apply balanced three-phase $Y$ and $\Delta$ relations, the $3\times$ power rule, three-phase capacitor bank sizing, and Blondel's two-wattmeter method.

Full treatment, derivations, and every worked step: [[Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor]].

## 1. Terms

- **Average value ($V_{\text{avg}}$):** Arithmetic mean over one positive half-cycle ($0$ to $\pi$). Governs rectified DC outputs and electrolytic charge transfer.
- **RMS (effective) value ($V_{\text{rms}}$, $I_{\text{rms}}$):** Steady DC value producing the same average heat in a resistor $R$ over one period $T$. Standard AC voltmeters and nameplates report RMS unless labeled peak.
- **Form factor ($K_f$) and peak factor ($K_p$):** $K_f = V_{\text{rms}}/V_{\text{avg}}$ converts average-responding meter readings to RMS; $K_p = V_m/V_{\text{rms}}$ sizes insulation against peak stress. For a pure sine wave, $K_f = 1.111$ and $K_p = 1.414$; half-wave rectified, $K_f = 1.571$, $K_p = 2.000$; square, $1.000$, $1.000$; triangular, $1.155$, $1.732$.
- **RMS phasor ($\mathbf{V} = V\angle\phi$):** Stationary complex vector representing $v(t) = \sqrt{2}V\sin(\omega t + \phi)$. Multiplying by $+j$ rotates $90^\circ$ counterclockwise (leading); $-j$ rotates $90^\circ$ clockwise (lagging).
- **Impedance ($\mathbf{Z}$) and admittance ($\mathbf{Y}$):** $\mathbf{Z} = R + j(X_L - X_C)$ opposes AC current ($\Omega$). $\mathbf{Y} = 1/\mathbf{Z} = G + jB$ ($\text{S}$) simplifies parallel branches into direct addition.
- **Resonance:** Condition where net reactance or susceptance vanishes, giving unity power factor. Series resonance (acceptor) minimizes $Z = R$ and maximizes $I$; parallel tank resonance (rejector) maximizes $Z_D = L/(CR)$ and minimizes line current.
- **Quality factor ($Q_0$) and bandwidth ($BW$):** $Q_0$ measures reactive energy stored relative to dissipation and equals voltage magnification at series resonance. $BW = f_2 - f_1$ separates the $-3\text{ dB}$ half-power frequencies where $I = I_0/\sqrt{2}$.
- **Complex power ($\mathbf{S}$):** $\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$ (IEEE convention). Active power $P$ ($\text{W}$) does net work; reactive power $Q$ ($\text{VAR}$) oscillates between source and field ($Q > 0$ lagging, $Q < 0$ leading); apparent power $S$ ($\text{VA}$) sets conductor and equipment sizing.
- **Boucherot's theorem:** Across any AC network, $P_{\text{tot}} = \sum P_k$ and $Q_{\text{tot}} = \sum Q_k$ add algebraically. Apparent powers $S_k$ do not add directly unless all loads share one phase angle.
- **Balanced three-phase system:** Three equal-magnitude sinusoids shifted by $120^\circ$. Instantaneous power is constant in time, giving smooth motor torque and $25\%$ less conductor copper than an equivalent single-phase line.
- **Two-wattmeter method (Blondel's theorem):** Uses two wattmeters ($N - 1$ for a 3-wire system) to read total active power $P = W_1 + W_2$ for any balanced or unbalanced 3-wire load.

![[ac-3ph-01-sinusoids-phasor-diagram.webp|420]]
*Time-domain waveforms with $30^\circ$ leading shift and corresponding RMS phasor diagram. Theraja Ch. 13, Ex. 13.2, p. 512.*

## 2. Formulas

Sinusoids, RMS, and harmonics ($V_m, I_m$ peak; $f$ Hz; $\omega$ rad/s; $I_{\text{DC}}$ A): $$v(t) = V_m\sin(\omega t + \phi), \qquad \omega = 2\pi f = \frac{2\pi}{T}, \qquad V_{\text{rms}} = \frac{V_m}{\sqrt{2}}, \qquad V_{\text{avg}} = \frac{2V_m}{\pi}$$ $$I_{\text{rms}} = \sqrt{I_{\text{DC}}^2 + \frac{I_{m1}^2 + I_{m2}^2 + \dots}{2}}, \qquad \cos\alpha = \sin(\alpha + 90^\circ)$$

Impedance and admittance ($R, X, Z$ $\Omega$; $L$ H; $C$ F; $G, B, Y$ S): $$X_L = 2\pi f L, \qquad X_C = \frac{1}{2\pi f C}, \qquad \mathbf{Z} = R + j(X_L - X_C), \qquad Z = \sqrt{R^2 + (X_L - X_C)^2}$$ $$\mathbf{Y} = \frac{1}{\mathbf{Z}} = G + jB, \qquad G = \frac{R}{R^2 + X^2} = \frac{R}{Z^2}, \qquad B = \frac{-X}{R^2 + X^2} = \frac{-X}{Z^2}$$

![[ac-3ph-02-impedance-admittance-triangles.webp|420]]
*Branch impedance triangles and parallel current phasors summing to total current. Theraja Ch. 14, Ex. 14.1, p. 561.*

Resonance and AC maximum power transfer ($f_0, f_r, BW$ Hz; $Q_0$ dimensionless): $$f_0 = \frac{1}{2\pi\sqrt{LC}}, \qquad Q_0 = \frac{\omega_0 L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}}, \qquad V_{L0} = V_{C0} = Q_0 V, \qquad BW = \frac{f_0}{Q_0} = \frac{R}{2\pi L}$$ $$f_r = \frac{1}{2\pi}\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}, \qquad Z_D = \frac{L}{CR}, \qquad I_{\min} = \frac{V}{Z_D}$$

- Conjugate match ($\mathbf{Z}_L$ unconstrained): $\mathbf{Z}L = \mathbf{Z}{\text{th}}^* = R_{\text{th}} - jX_{\text{th}}$, $P_{\max} = \frac{|V_{\text{th}}|^2}{4R_{\text{th}}}$ ($\eta = 50\%$).
- Magnitude match (fixed load angle $\phi_L$, including pure $R_L$): $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{th}}| = \sqrt{R_{\text{th}}^2 + X_{\text{th}}^2}$.

![[ac-3ph-03-rlc-resonance-selectivity.webp|420]]
*Series RLC selectivity curves for varying $Q_0$ and parallel tank impedance magnitude $|Z(f)|$. Theraja Ch. 13, Ex. 13.58, p. 547; Ch. 14, pp. 588-591.*

Single-phase power and PF correction ($P$ W; $Q$ VAR; $S$ VA; $\theta = \phi_v - \phi_i$): $$\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ, \qquad P = VI\cos\theta, \qquad Q = VI\sin\theta = P\tan\theta, \qquad S = VI = \sqrt{P^2 + Q^2}$$ $$Q_C = P(\tan\theta_1 - \tan\theta_2), \qquad C = \frac{Q_C}{2\pi f V^2}, \qquad \text{Loss reduction} = 1 - \left(\frac{\text{PF}_1}{\text{PF}_2}\right)^2$$

![[ac-3ph-04-power-triangle-pf-correction.webp|420]]
*Power triangle reduction by shunt capacitance and instantaneous power pulsating at $2f$. Theraja Ch. 19, Ex. 19.26-19.27, pp. 691-692.*

Balanced three-phase systems and two-wattmeter method ($V_L, V_{\text{ph}}$ V; $I_L, I_{\text{ph}}$ A; $\theta =$ phase angle):

- Wye ($Y$): $V_L = \sqrt{3}V_{\text{ph}}$, $I_L = I_{\text{ph}}$, $I_N = 0$.
- Delta ($\Delta$): $V_L = V_{\text{ph}}$, $I_L = \sqrt{3}I_{\text{ph}}$, $\mathbf{Z}_\Delta = 3\mathbf{Z}Y$, $P\Delta = 3P_Y$. $$P = \sqrt{3}V_L I_L \cos\theta, \qquad Q = \sqrt{3}V_L I_L \sin\theta, \qquad S = \sqrt{3}V_L I_L$$ $$C_\Delta = \frac{Q_{C,\text{tot}}}{3\omega V_L^2}, \qquad C_Y = \frac{Q_{C,\text{tot}}}{\omega V_L^2} = 3C_\Delta$$ $$P = W_1 + W_2, \qquad Q = \sqrt{3}(W_1 - W_2), \qquad \tan\theta = \sqrt{3}\left(\frac{W_1 - W_2}{W_1 + W_2}\right)$$

![[ac-3ph-05-wye-delta-two-wattmeter.webp|420]]
*Balanced Wye phase-to-line phasor construction ($ABC$) and normalized two-wattmeter readings vs. lagging $\theta$. Theraja Ch. 19, pp. 665-712.*

## 3. Worked answers

**1. Sinusoids, impedance, and composite RMS** *(Theraja Ex. 13.2, p. 512; Ex. 11.7, p. 466)* Given: $v(t) = 141.4\sin(314t - 2\pi/3)\text{ V}$, $i(t) = 7.07\sin(314t - \pi/2)\text{ A}$; (b) $v(t) = 200\sin\omega t + 100\sin 3\omega t + 50\sin 5\omega t\text{ V}$. $$\mathbf{V} = \frac{141.4}{\sqrt{2}}\angle -120^\circ\text{ V} = 99.98\angle -120^\circ\text{ V}, \qquad \mathbf{I} = \frac{7.07}{\sqrt{2}}\angle -90^\circ\text{ A} = 4.999\angle -90^\circ\text{ A}$$ $$\mathbf{Z} = \frac{99.98\angle -120^\circ\text{ V}}{4.999\angle -90^\circ\text{ A}} = 20.00\angle -30^\circ\ \Omega = 17.32 - j10.00\ \Omega\text{ (capacitive)}$$ $$P = (99.98\text{ V})(4.999\text{ A})\cos(-30^\circ) = 432.9\text{ W}, \qquad \text{PF} = 0.8660\text{ leading}$$ $$p(0) = [141.4\sin(-120^\circ)\text{ V}][7.07\sin(-90^\circ)\text{ A}] = (-122.46\text{ V})(-7.07\text{ A}) = 865.8\text{ W}$$ $$V_{\text{rms}} = \sqrt{\frac{(200)^2 + (100)^2 + (50)^2}{2}}\text{ V} = \boxed{162.0\text{ V}}$$ Answer (a): $\boxed{\mathbf{Z} = 17.32 - j10.00\ \Omega,\ \text{PF} = 0.8660\text{ lead},\ P = 432.9\text{ W},\ p(0) = 865.8\text{ W}}$.

**2. Coil DC and AC tests** *(Theraja Ex. 13.3, p. 512)* Given: $9\text{ A}$ at $4.5\text{ V}$ DC; $9\text{ A}$ at $24\text{ V}$, $25\text{ Hz}$ AC; run on $50\text{ V}$, $50\text{ Hz}$. $$R = \frac{4.5\text{ V}}{9\text{ A}} = 0.500\ \Omega, \qquad Z_{25} = \frac{24\text{ V}}{9\text{ A}} = 2.667\ \Omega$$ $$X_{L,25} = \sqrt{(2.667)^2 - (0.500)^2}\ \Omega = 2.619\ \Omega, \qquad L = \frac{2.619\ \Omega}{2\pi(25\text{ Hz})} = 16.68\text{ mH}$$ $$X_{L,50} = 2\pi(50\text{ Hz})(0.01668\text{ H}) = 5.239\ \Omega, \qquad Z_{50} = \sqrt{0.500^2 + 5.239^2}\ \Omega = 5.263\ \Omega$$ $$I_{50} = \frac{50\text{ V}}{5.263\ \Omega} = 9.50\text{ A}, \qquad \text{PF} = \frac{0.500}{5.263} = 0.0950\text{ lag}, \qquad P = (9.50\text{ A})^2(0.500\ \Omega) = 45.14\text{ W}$$ Answer: $\boxed{R = 0.500\ \Omega,\ L = 16.68\text{ mH},\ I_{50} = 9.50\text{ A},\ \text{PF} = 0.0950\text{ lag},\ P = 45.14\text{ W}}$.

**3. Parallel circuit by admittance** *(Theraja Ex. 14.1, p. 561)*[^1] Given: $\mathbf{Z}_1 = 10 + j15\ \Omega$, $\mathbf{Z}_2 = 6 - j8\ \Omega$ in parallel; $\mathbf{I} = 15\angle 0^\circ\text{ A}$. $$\mathbf{Y}_1 = \frac{10 - j15}{325} = 0.03077 - j0.04615\text{ S}, \qquad \mathbf{Y}2 = \frac{6 + j8}{100} = 0.06000 + j0.08000\text{ S}$$ $$\mathbf{Y}{\text{eq}} = 0.09077 + j0.03385\text{ S} = 0.09687\angle +20.45^\circ\text{ S}, \qquad \mathbf{Z}_{\text{eq}} = 10.323\angle -20.45^\circ\ \Omega$$ $$\mathbf{V} = (15\angle 0^\circ\text{ A})(10.323\angle -20.45^\circ\ \Omega) = 154.84\angle -20.45^\circ\text{ V}$$ $$\mathbf{I}_1 = \frac{154.84\angle -20.45^\circ}{18.028\angle +56.31^\circ} = 8.59\angle -76.76^\circ\text{ A}, \qquad \mathbf{I}_2 = \frac{154.84\angle -20.45^\circ}{10.00\angle -53.13^\circ} = 15.48\angle +32.68^\circ\text{ A}$$ $$P_1 = (8.59\text{ A})^2(10\ \Omega) = 737.7\text{ W}, \qquad P_2 = (15.48\text{ A})^2(6\ \Omega) = 1438.5\text{ W}$$ Answer: $\boxed{\mathbf{V} = 154.84\angle -20.45^\circ\text{ V},\ \text{PF} = 0.9370\text{ lead},\ P_{\text{tot}} = 2176.2\text{ W}}$.

**4. Series and parallel resonance** *(Theraja Ex. 13.58, p. 547; Ch. 14, pp. 588-591)*[^2] Given: (a) $R = 1000\ \Omega$, $L = 100\text{ mH}$, $C = 10\text{ pF}$, $V = 100\text{ V}$; (b) coil $20\ \Omega$, $0.2\text{ H}$ parallel with $100\ \mu\text{F}$ at $230\text{ V}$. $$\omega_0 = \frac{1}{\sqrt{(0.100)(10\times 10^{-12})}} = 1000.0\text{ krad/s}, \qquad f_0 = \frac{1000.0\text{ krad/s}}{2\pi} = 159.15\text{ kHz}$$ $$Q_0 = \frac{(1.000\times 10^6)(0.100)}{1000} = 100, \qquad V_{C0} = 100(100\text{ V}) = 10.0\text{ kV}, \qquad BW = \frac{159.15\text{ kHz}}{100} = 1.592\text{ kHz}$$ $$f_r = \frac{1}{2\pi}\sqrt{\frac{1}{(0.2)(100\times 10^{-6})} - \frac{20^2}{0.2^2}} = 31.83\text{ Hz}$$ $$Z_D = \frac{0.2\text{ H}}{(100\times 10^{-6}\text{ F})(20\ \Omega)} = 100.0\ \Omega, \qquad I_{\min} = \frac{230\text{ V}}{100.0\ \Omega} = 2.30\text{ A}$$ Answer: (a) $\boxed{f_0 = 159.15\text{ kHz},\ Q_0 = 100,\ V_{C0} = 10.0\text{ kV},\ BW = 1.592\text{ kHz}}$; (b) $\boxed{f_r = 31.83\text{ Hz},\ Z_D = 100.0\ \Omega,\ I_{\min} = 2.30\text{ A}}$.

**5. AC maximum power transfer** *(Theraja Ex. 15.21, pp. 622-623)* Given: $\mathbf{V}_{\text{th}} = 120\angle 0^\circ\text{ V}$, $\mathbf{Z}_{\text{th}} = 3 + j5\ \Omega$.

- (a) Conjugate: $\mathbf{Z}_L = 3 - j5\ \Omega \implies I = \frac{120\text{ V}}{6\ \Omega} = 20.0\text{ A} \implies P_{\max} = (20.0\text{ A})^2(3\ \Omega) = \boxed{1200.0\text{ W}\ (\eta = 50.0\%)}$.
- (b) Fixed $0.8$ lag: $|\mathbf{Z}_L| = \sqrt{3^2 + 5^2} = 5.831\ \Omega \implies \mathbf{Z}_L = 4.665 + j3.499\ \Omega$. $$|\mathbf{Z}_{\text{tot}}| = |7.665 + j8.499| = 11.444\ \Omega, \qquad I = \frac{120\text{ V}}{11.444\ \Omega} = 10.485\text{ A}$$ $$P_L = (10.485\text{ A})^2(4.665\ \Omega) = 512.9\text{ W}, \qquad \eta = \frac{4.665}{4.665 + 3} = \boxed{60.86\%}$$

**6. Single-phase bus summation and PF correction** *(Theraja Ex. 19.29, p. 694)* Given: $400\text{ V}$, $50\text{ Hz}$; loads $(30 + j16)$, $(4 - j6)$, $(36 + j12)\text{ kVA}$. $$P_{\text{tot}} = 30 + 4 + 36 = 70.0\text{ kW}, \qquad Q_{\text{tot}} = 16 - 6 + 12 = +22.0\text{ kVAR (lag)}$$ $$S_{\text{tot}} = \sqrt{70.0^2 + 22.0^2} = 73.38\text{ kVA}, \qquad \text{PF}_1 = \frac{70.0}{73.38} = 0.9540\text{ lag}, \qquad I_1 = \frac{73{,}380\text{ VA}}{400\text{ V}} = 183.4\text{ A}$$ $$C = \frac{22{,}000\text{ VAR}}{2\pi(50\text{ Hz})(400\text{ V})^2} = 437.7\ \mu\text{F}, \qquad I_2 = \frac{70{,}000\text{ W}}{400\text{ V}} = \boxed{175.0\text{ A}}$$

**7. Balanced 3-phase $Y$/$\Delta$ and motor PF correction** *(Theraja Ex. 19.1, p. 674; Ex. 19.26-19.27, pp. 691-692)*[^3]

- (a) Three coils $8 + j6\ \Omega$ ($Z_{\text{ph}} = 10.0\ \Omega$, $\text{PF} = 0.80\text{ lag}$) on $400\text{ V}$: $$I_{L,Y} = \frac{400/\sqrt{3}\text{ V}}{10.0\ \Omega} = 23.09\text{ A}, \qquad P_Y = \sqrt{3}(400)(23.094)(0.80) = \boxed{12.8\text{ kW}}$$ $$I_{L,\Delta} = 3 I_{L,Y} = 69.28\text{ A}, \qquad P_\Delta = 3 P_Y = \boxed{38.4\text{ kW}}$$
- (b) $440\text{ V}$, $50\text{ Hz}$ motor, $37.3\text{ kW}$ output, $\eta = 0.89$, $\text{PF}_1 = 0.85 \to \text{PF}2 = 0.95$ lag: $$P{\text{in}} = \frac{37.3\text{ kW}}{0.89} = 41.91\text{ kW}, \qquad Q_{C,\text{tot}} = 41.91(\tan 31.79^\circ - \tan 18.19^\circ) = 12.20\text{ kVAR}$$ $$C_\Delta = \frac{12{,}200\text{ VAR}}{3(2\pi)(50\text{ Hz})(440\text{ V})^2} = \boxed{66.85\ \mu\text{F}}, \qquad C_Y = 3C_\Delta = \boxed{200.6\ \mu\text{F}}$$ $$\text{Loss reduction} = 1 - \left(\frac{0.85}{0.95}\right)^2 = \boxed{19.94\%}$$

**8. Two-wattmeter readings** *(Theraja Ex. 19.42-19.43, p. 709)*[^4]

- (a) $30\text{ kW}$ at $0.4$ lag ($\theta = +66.42^\circ$, $\tan\theta = 2.2913$): $$W_1 - W_2 = \frac{30.00(2.2913)}{\sqrt{3}} = 39.69\text{ kW}, \qquad W_1 + W_2 = 30.00\text{ kW}$$ $$W_1 = \boxed{+34.84\text{ kW}}, \qquad W_2 = \boxed{-4.84\text{ kW (down-scale)}}$$
- (b) $100\text{ kW}$ at $0.66$ lead ($\theta = -48.70^\circ$, $\tan\theta = -1.1383$): $$W_1 - W_2 = \frac{100.00(-1.1383)}{\sqrt{3}} = -65.72\text{ kW}, \qquad W_1 + W_2 = 100.00\text{ kW}$$ $$W_1 = \boxed{+17.14\text{ kW}}, \qquad W_2 = \boxed{+82.86\text{ kW}}$$

## 4. Traps

- **Peak vs. RMS:** Using $V_m, I_m$ directly in $P = VI\cos\theta$ doubles the power. Always divide sinusoidal peaks by $\sqrt{2}$ first.
- **Mixing sine and cosine:** Convert both waveforms to the same function ($\cos\alpha = \sin(\alpha + 90^\circ)$) before subtracting phase angles.
- **Composite RMS DC term:** Do not divide $I_{\text{DC}}^2$ by $2$. Only sinusoidal peak terms $I_{mk}^2$ are divided by $2$.
- **Adding series AC voltages arithmetically:** $V_L$ and $V_C$ are $180^\circ$ apart, so $V = \sqrt{V_R^2 + (V_L - V_C)^2}$.
- **Series-branch admittance:** For $\mathbf{Z} = R + jX$, $G = R/Z^2$ and $B = -X/Z^2$. Writing $G = 1/R$ is valid only for pure parallel branches.
- **Lossy parallel tank resonance:** Setting $X_C = X_L$ does not produce unity PF with coil resistance $R$. Match susceptances instead: $X_C = (R^2 + X_L^2)/X_L$.
- **Pure-resistance maximum power transfer:** When the load is purely resistive ($X_L = 0$), set $R_L = |\mathbf{Z}_{\text{th}}|$, not $R_{\text{th}}$.
- **Adding apparent powers:** Never compute $S_{\text{tot}} = S_1 + S_2$ for different power factors. Sum $P$ and signed $Q$ separately, then take $\sqrt{P^2 + Q^2}$.
- **Motor shaft output vs. electrical input:** Divide rated kW or hp output by efficiency $\eta$ before sizing $Q_C = P_{\text{in}}(\tan\theta_1 - \tan\theta_2)$.
- **Line vs. phase voltage:** Utility 3-phase ratings ($400\text{ V}$, $440\text{ V}$, $480\text{ V}$) are line-to-line unless marked "per phase."
- **Swapping $C_\Delta$ and $C_Y$:** A Delta capacitor bank sees $\sqrt{3}$ higher voltage, so $C_\Delta = C_Y/3$ (smaller unit capacitance in $\Delta$).
- **Down-scale wattmeter sign:** When $\text{PF} < 0.5$, $W_2$ is negative. Keep the minus sign in both $P = W_1 + W_2$ and $\tan\theta = \sqrt{3}(W_1 - W_2)/(W_1 + W_2)$.

[^1]: Theraja Ch. 14, Ex. 14.1 (p. 561) rounds $\mathbf{Z}_1$ to $18\angle 57^\circ\ \Omega$ and reports $P_1 = 736\text{ W}$, $P_2 = 1432\text{ W}$. Unrounded arithmetic gives $737.7\text{ W}$ and $1438.5\text{ W}$.

[^2]: Theraja Ch. 13, Ex. 13.58 (p. 547) omits the $10^3$ factor and prints $\omega_1 = 994.969\text{ rad/s}$, $\omega_2 = 1004.969\text{ rad/s}$ instead of krad/s.

[^3]: Theraja Ch. 19, Ex. 19.26 (p. 691) misprints $37.3/0.89$ as $41.191\text{ kW}$ in the first line before using $41.91\text{ kW}$.

[^4]: Theraja Ch. 19, Ex. 19.42 (p. 709) rounds $W_1 - W_2 = 39.69$ to $40\text{ kW}$ and prints $W_1 = 45\text{ kW}$, $W_2 = -5\text{ kW}$ (sum $40 \neq 30\text{ kW}$). Exact: $34.84\text{ kW}$ and $-4.84\text{ kW}$.
