---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "DC & AC machinery"
drill: dcm-three-phase-induction-and
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - induction-motors
  - synchronous-machines
  - motor-starting
  - motor-selection
  - reviewer
---
# Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection - Reviewer

> [!abstract] What this lesson asks for
> - Determine induction motor circuit parameters from DC, no-load, and blocked-rotor tests, then compute power stages, torque, and efficiency.
> - Calculate breakdown torque, voltage-dip torque loss, external rotor resistance for standstill peak torque, and NEMA Design A to D selection.
> - Compare DOL, primary resistor, autotransformer, Wye-Delta, wound-rotor, and VFD starters, and size an autotransformer tap.
> - Compute alternator winding factors, harmonic pitch, OCC/SCC synchronous impedance, voltage regulation, power-angle limit, and parallel governor droop sharing.
> - Size an over-excited synchronous motor for plant power factor correction, and select frames by load profile, enclosure, thermal class, altitude derating, and RMS duty cycle.

Full treatment, derivations, and every worked step: [[Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection]].

## 1. Terms

- **Synchronous speed ($N_s$) and slip ($s$):** The stator field rotates at $N_s = 120f/P$; the rotor lags by slip $s = (N_s - N_r)/N_s$, inducing rotor current at $f_r = sf$.
- **IEEE induction equivalent circuit:** Keeps shunt magnetizing reactance $jX_m$ in the middle of the T-network (air-gap $I_m$ is $25\%$ to $45\%$ of rated current), splits rotor resistance into $R_2'$ (copper loss) plus $R_2'(1-s)/s$ (mechanical load), and lumps core loss with friction and windage into $P_{\text{rot}}$.
- **Breakdown torque ($T_{\max}$):** Peak torque at slip $s_{\max}$. Scales with $V^2$ and is independent of $R_2'$; adding external rotor resistance increases $s_{\max}$ without changing peak height.
- **NEMA Design Classes (MG 1):** **A** (high inrush $6$ to $8\,I_{\text{FL}}$, high $T_{\max}$, low slip); **B** (general-purpose standard, $5$ to $6\,I_{\text{FL}}$, $2\%$ to $5\%$ slip: pumps, fans); **C** (double-cage, high $T_{\text{st}}$ $2.0$ to $2.5\,T_{\text{FL}}$, low slip: conveyors, compressors); **D** (high-resistance cage, $T_{\text{st}} \ge 2.75\,T_{\text{FL}}$, $5\%$ to $13\%$ slip: punch presses, hoists).
- **VFD operating regions:** Below base frequency ($f \le 60\text{ Hz}$), constant $V/f$ holds rated flux and torque (constant-torque region). Above base frequency, voltage caps at $V_{\text{rated}}$; flux and torque drop as $1/f$ at constant power (field-weakening region).
- **Alternator rotors and winding factors:** High-speed turbines use 2- or 4-pole cylindrical rotors; low-speed hydro and diesel units use multi-pole salient-pole rotors. Short-pitching ($k_p$) and distributing coils ($k_d$) suppress harmonics.
- **OCC, SCC, and SCR:** OCC plots $E_{\text{oc,L}}$ vs. $I_f$; SCC plots $I_{\text{sc}}$ vs. $I_f$ as a straight line (demagnetizing armature reaction prevents saturation). $\text{SCR} \approx 1/X_{s,\text{pu}}$; higher SCR improves voltage regulation and stability.
- **Damper windings and V-curves:** Short-circuited copper pole-face bars start a synchronous motor as an induction motor to $\sim 95\%\,N_s$ and damp hunting. Plotting $I_a$ vs. $I_f$ yields V-curves: under-excited draws lagging current, normal excitation runs at unity PF (minimum $I_a$), and over-excited draws leading current (supplying reactive power; unloaded = synchronous condenser).
- **Load profiles:** Constant-torque ($T = \text{const}$, $P \propto N$: conveyors, reciprocating compressors), quadratic ($T \propto N^2$, $P \propto N^3$: centrifugal pumps, fans), and constant-power ($T \propto 1/N$: lathe spindles).
- **Enclosures, insulation, and SF:** ODP (IP22, clean dry indoor); TEFC (IP54 to IP55, dusty/outdoor standard); XP (hazardous gas/dust). Hot-spot limits at $40^\circ\text{C}$ ambient: Class A ($105^\circ\text{C}$), B ($130^\circ\text{C}$), F ($155^\circ\text{C}$, standard), H ($180^\circ\text{C}$); $+10^\circ\text{C}$ over limit halves life. SF (typically $1.15$) is brief-overload margin; run continuously at $75\%$ to $95\%$ rated load.

## 2. Formulas

### Induction motors and starters
$$N_s=\frac{120f}{P}, \quad s=\frac{N_s-N_r}{N_s}, \quad f_r=sf, \quad \omega_s=\frac{2\pi N_s}{60}$$
$$R_1=\frac{V_{\text{dc}}}{2I_{\text{dc}}}, \quad R_{\text{br}}=\frac{P_{\text{br}}}{3I_{\text{br}}^2}=R_1+R_2', \quad X_{\text{br}}(f)=X_{\text{br}}(f_{\text{br}})\frac{f}{f_{\text{br}}}$$
$$P_{\text{rot}}=P_{\text{nl}}-3I_{\text{nl}}^2R_1, \quad X_m=X_{\text{nl}}-X_1, \quad P_{\text{ag}}:P_{\text{RCL}}:P_{\text{conv}}=1:s:(1-s)$$
- IEEE 112 split ($X_1/X_2'$): $50/50\%$ (Design A, D, wound rotor), $40/60\%$ (Design B), $30/70\%$ (Design C).
$$P_{\text{sh}}=P_{\text{conv}}-P_{\text{rot}}, \quad T_d=\frac{P_{\text{ag}}}{\omega_s}=\frac{P_{\text{conv}}}{\omega_r}, \quad T_{\text{sh}}=\frac{P_{\text{sh}}}{\omega_r}$$

![[acmach-01-induction-equiv-and-tests.webp|420]]
*IEEE per-phase induction motor circuit and power-stage flow at $s=3.5\%$. Theraja Ch. 34; Chapman Ch. 6.*

$$\mathbf{V}_{\text{th}}=\mathbf{V}_1\frac{jX_m}{R_1+j(X_1+X_m)}, \quad \mathbf{Z}_{\text{th}}=\frac{jX_m(R_1+jX_1)}{R_1+j(X_1+X_m)}$$
$$T_d(s)=\frac{3V_{\text{th}}^2(R_2'/s)}{\omega_s\left[(R_{\text{th}}+R_2'/s)^2+(X_{\text{th}}+X_2')^2\right]}, \quad s_{\max}=\frac{R_2'}{D}, \quad T_{\max}=\frac{3V_{\text{th}}^2}{2\omega_s(R_{\text{th}}+D)}$$
where $D=\sqrt{R_{\text{th}}^2+(X_{\text{th}}+X_2')^2}$. Kloss ratio ($R_{\text{th}}\ll X_{\text{th}}+X_2'$): $T/T_{\max}=2/(s/s_{\max}+s_{\max}/s)$; $T\propto V^2$.

![[acmach-02-torque-speed-nema-classes.webp|420]]
*Torque-speed curves for rated voltage, $10\%$ dip, and added $R_{\text{ext}}'$, plus NEMA Design A to D. Theraja Ch. 34; Chapman Ch. 6.*

$$\frac{T_{\text{DOL}}}{T_{\text{FL}}}=\left(\frac{I_{\text{DOL}}}{I_{\text{FL}}}\right)^2 s_{\text{FL}}$$

| Starter | Motor voltage | Line current ($I_{\text{line,st}}$) | Starting torque ($T_{\text{st}}$) |
|---|---|---|---|
| DOL | $V_1$ | $I_{\text{DOL}}$ | $T_{\text{DOL}}$ |
| Primary resistor ($x<1$) | $xV_1$ | $xI_{\text{DOL}}$ | $x^2 T_{\text{DOL}}$ |
| Autotransformer ($k<1$) | $kV_1$ | $k^2 I_{\text{DOL}}$ (motor: $kI_{\text{DOL}}$) | $k^2 T_{\text{DOL}}$ |
| Wye-Delta ($\Delta$-rated) | $V_1/\sqrt{3}$ | $\frac{1}{3}I_{\text{DOL}}$ | $\frac{1}{3}T_{\text{DOL}}$ |

![[acmach-03-motor-starting-comparison.webp|420]]
*Starting current and torque (% of DOL) across starters, and VFD torque/power envelopes. Theraja Ch. 35.*

### Synchronous machines and motor selection
$$E_{\text{ph}}=4.44f\Phi T_{\text{ph}}k_pk_d, \quad k_p=\cos\frac{\alpha}{2}, \quad k_d=\frac{\sin(m\beta/2)}{m\sin(\beta/2)}, \quad \alpha_{\text{elim},n}=\frac{180^\circ}{n}$$
$$Z_s=\frac{E_{\text{oc,L}}/\sqrt{3}}{I_{\text{sc}}}, \quad X_s=\sqrt{Z_s^2-R_a^2}, \quad E_0=\sqrt{(V_p\cos\phi+I_aR_a)^2+(V_p\sin\phi\pm I_aX_s)^2}$$
$$\text{VR}=\frac{E_0-V_p}{V_p}\times 100\%\text{ ($+$ lag, $-$ lead)}, \quad P=\frac{3V_pE_0}{X_s}\sin\delta, \quad P=s_P(f_{\text{nl}}-f_{\text{sys}})$$

![[acmach-04-alternator-occscc-and-power-angle.webp|420]]
*Alternator OCC/SCC test curves and cylindrical-rotor power-angle stability curve. Theraja Ch. 37; Chapman Ch. 4.*

$$P_{\text{sm}}=\frac{P_{\text{sh,sm}}}{\eta_{\text{sm}}}, \quad Q_{\text{sm}}=Q_{\text{tot}}-Q_1, \quad S_{\text{sm}}=\sqrt{P_{\text{sm}}^2+Q_{\text{sm}}^2}, \quad \text{PF}_{\text{sm}}=\frac{P_{\text{sm}}}{S_{\text{sm}}}\text{ (lead)}$$

![[acmach-05-sync-motor-vcurves-and-pfc.webp|420]]
*Synchronous motor V-curves and industrial plant PF-correction triangle. Theraja Ch. 38.*

$$P_{\text{rms}}=\sqrt{\frac{\sum P_i^2 t_i}{t_{\text{eff}}}}, \quad t_{\text{eff}}=t_{\text{run}}+c\,t_{\text{rest}}\quad (c=1/2\text{ TEFC},\ 1/3\text{ ODP})$$
- Peak check: $P_{\text{peak}}\le 2.0\,P_{\text{rated}}$ (NEMA B). Altitude derating (board rule): $1\%$ per $100\text{ m}$ above $1000\text{ m}$.

![[acmach-06-load-matching-and-rms-duty.webp|420]]
*Load torque profiles and $90\text{ s}$ intermittent duty-cycle TEFC $P_{\text{rms}}$ sizing.*

*Units:* $V,E$ (V/phase), $I$ (A), $R,X,Z$ ($\Omega$/phase), $f$ (Hz), $N$ (rpm), $\omega$ (rad/s), $P$ (W or kW), $Q$ (VAR or kVAR), $S$ (VA or kVA), $T$ ($\text{N}\cdot\text{m}$), $s_P$ (MW/Hz), $t$ (s).

## 3. Worked answers

### 1. Induction motor shop tests and full-load run
**Given:** $460\text{ V}$, $60\text{ Hz}$, 4-pole Y NEMA B; DC $12.0\text{ V}$, $25.0\text{ A}$; NL ($60\text{ Hz}$, $460\text{ V}$) $18.5\text{ A}$, $1650\text{ W}$; BR ($15\text{ Hz}$) $60.3\text{ V}$ L-L, $60.0\text{ A}$, $4536\text{ W}$; $s=0.035$.
- $V_1=460/\sqrt{3}=265.58\text{ V}$, $N_s=1800\text{ rpm}$, $\omega_s=188.50\text{ rad/s}$
- $R_1=\frac{1}{2}(12.0/25.0)=\boxed{0.240\ \Omega}$
- $Z_{\text{br}}=(60.3/\sqrt{3})/60.0=0.5802\ \Omega$, $R_{\text{br}}=4536/[3(60.0)^2]=0.4200\ \Omega$, $R_2'=0.4200-0.2400=\boxed{0.180\ \Omega}$
- $X_{\text{br}}(15\text{ Hz})=\sqrt{0.5802^2-0.4200^2}=0.4003\ \Omega$, $X_{\text{br}}(60\text{ Hz})=0.4003(4)=1.601\ \Omega$
- Design B ($40/60$): $X_1=\boxed{0.641\ \Omega}$, $X_2'=\boxed{0.961\ \Omega}$
- $P_{\text{rot}}=1650-3(18.5)^2(0.240)=\boxed{1403.6\text{ W}}$
- $Z_{\text{nl}}=265.58/18.5=14.356\ \Omega$, $R_{\text{nl}}=1.607\ \Omega$, $X_{\text{nl}}=14.266\ \Omega$, $X_m=14.266-0.641=\boxed{13.63\ \Omega}$
- At $s=0.035$: $\mathbf{Z}_r=5.143+j0.961\ \Omega$, $\mathbf{Z}_f=j13.625\parallel\mathbf{Z}_r=3.991+j2.305\ \Omega$
- $\mathbf{Z}_{\text{in}}=4.231+j2.945=5.156\angle 34.84^\circ\ \Omega \implies I_1=265.58/5.156=\boxed{51.51\text{ A}}$, $\text{PF}=\boxed{0.821\text{ lag}}$
- $P_{\text{in}}=3(265.58)(51.51)(0.8207)=33.69\text{ kW}$, $P_{\text{SCL}}=1.91\text{ kW}$, $P_{\text{ag}}=31.77\text{ kW}$
- $P_{\text{RCL}}=1.11\text{ kW}$, $P_{\text{conv}}=30.66\text{ kW}$, $P_{\text{sh}}=30.66-1.40=\boxed{29.26\text{ kW}}$
- $\omega_r=181.90\text{ rad/s}$, $T_d=31,770/188.50=\boxed{168.57\text{ N}\cdot\text{m}}$, $T_{\text{sh}}=29,260/181.90=\boxed{160.85\text{ N}\cdot\text{m}}$, $\eta=\boxed{86.86\%}$

### 2. Breakdown torque, $10\%$ voltage dip, and external rotor resistance
**Given:** Problem 1 motor parameters ($V_1=265.58\text{ V}$, $\omega_s=188.50\text{ rad/s}$).
- $V_{\text{th}}=|265.58(j13.625)/(0.240+j14.266)|=\boxed{253.62\text{ V}}$, $\mathbf{Z}_{\text{th}}=\boxed{0.219+j0.616\ \Omega}$
- $D=\sqrt{0.2189^2+(0.6155+0.9608)^2}=1.5914\ \Omega$, $s_{\max}=0.1800/1.5914=\boxed{11.31\%}$
- $T_{\max}=\frac{3(253.62)^2}{2(188.50)(0.2189+1.5914)}=\boxed{282.76\text{ N}\cdot\text{m}}$, $T_{\text{st}}=\frac{3(253.62)^2(0.1800)}{188.50(0.3989^2+1.5763^2)}=\boxed{69.70\text{ N}\cdot\text{m}}$
- $10\%$ dip: $T_{\max,\text{dip}}=0.90^2(282.76)=\boxed{229.03\text{ N}\cdot\text{m}}$, $T_{\text{st},\text{dip}}=0.90^2(69.70)=\boxed{56.46\text{ N}\cdot\text{m}}$
- For $s_{\max}=1$: $R_{\text{ext}}'=1.5914-0.1800=\boxed{1.411\ \Omega}$

### 3. Starter comparison and autotransformer tap
**Given:** $460\text{ V}$, $50\text{ hp}$ $\Delta$-rated motor; $I_{\text{FL}}=62.0\text{ A}$, $s_{\text{FL}}=0.040$, $I_{\text{DOL}}=6.0\,I_{\text{FL}}$.
- DOL: $I_{\text{DOL}}=6.0(62.0)=\boxed{372.0\text{ A}}$, $T_{\text{DOL}}=6.0^2(0.040)\,T_{\text{FL}}=\boxed{1.44\,T_{\text{FL}}}$
- Wye-Delta: $I_{\text{line}}=372.0/3=\boxed{124.0\text{ A}}$, $T_{\text{st}}=1.44/3=\boxed{0.48\,T_{\text{FL}}}$
- $70\%$ Auto ($k=0.70$): $I_{\text{line}}=0.70^2(372.0)=\boxed{182.3\text{ A}}$ (motor $260.4\text{ A}$), $T_{\text{st}}=0.70^2(1.44)=\boxed{0.706\,T_{\text{FL}}}$
- $70\%$ Resistor ($x=0.70$): $I_{\text{line}}=0.70(372.0)=\boxed{260.4\text{ A}}$, $T_{\text{st}}=0.70^2(1.44)=\boxed{0.706\,T_{\text{FL}}}$
- Tap for $1.20\,T_{\text{FL}}$: $k_{\min}=\sqrt{1.20/1.44}=\boxed{91.3\%}$, $I_{\text{line}}=(1.20/1.44)(372.0)=\boxed{310.0\text{ A}}$

### 4. Alternator regulation, power angle, and parallel droop
**Given:** $1500\text{ kVA}$, $6600\text{ V}$, $60\text{ Hz}$ Y alternator, $R_a=0.50\ \Omega$; at $I_f=40\text{ A}$, $E_{\text{oc,L}}=4200\text{ V}$, $I_{\text{sc}}=210\text{ A}$. Parallel $P_L=2.50\text{ MW}$: Gen A ($61.5\text{ Hz}$, $1.0\text{ MW/Hz}$), Gen B ($61.0\text{ Hz}$, $1.5\text{ MW/Hz}$).
- $V_p=6600/\sqrt{3}=3810.5\text{ V}$, $I_a=1,500,000/[\sqrt{3}(6600)]=131.22\text{ A}$
- $Z_s=(4200/\sqrt{3})/210=\boxed{11.55\ \Omega}$, $X_s=\sqrt{11.547^2-0.50^2}=\boxed{11.54\ \Omega}$
- $0.80$ lag: $E_0=\sqrt{3114.0^2+3800.1^2}=4913.0\text{ V} \implies \text{VR}=\boxed{+28.93\%}$
- $0.80$ lead: $E_0=\sqrt{3114.0^2+772.5^2}=3208.4\text{ V} \implies \text{VR}=\boxed{-15.80\%}$
- Lossless ($0.80$ lag): $\mathbf{E}_0=4718.8+j1211.0\text{ V}$ ($4871.7\text{ V}$), $\delta=\boxed{14.39^\circ}$, $P_{\max}=3(3810.5)(4871.7)/11.536=\boxed{4.83\text{ MW}}$
- Droop: $1.0(61.5-f_{\text{sys}})+1.5(61.0-f_{\text{sys}})=2.50 \implies f_{\text{sys}}=\boxed{60.20\text{ Hz}}$, $P_A=\boxed{1.30\text{ MW}}$, $P_B=\boxed{1.20\text{ MW}}$

### 5. Synchronous motor PF correction
**Given:** Plant $500\text{ kW}$, $0.75$ lag, $460\text{ V}$ 3-phase; add sync motor $150\text{ kW}$ shaft, $\eta=0.92$; target $\text{PF}_{\text{tot}}=0.95$ lag.
- $Q_1=500\tan(\arccos 0.75)=440.96\text{ kVAR}$, $I_{L,\text{old}}=(500,000/0.75)/[\sqrt{3}(460)]=\boxed{836.7\text{ A}}$
- $P_{\text{sm}}=150/0.92=\boxed{163.04\text{ kW}}$, $P_{\text{tot}}=663.04\text{ kW}$, $Q_{\text{tot}}=663.04\tan(\arccos 0.95)=217.93\text{ kVAR}$
- $Q_{\text{sm}}=217.93-440.96=\boxed{-223.03\text{ kVAR (lead)}}$, $S_{\text{sm}}=\sqrt{163.04^2+223.03^2}=\boxed{276.3\text{ kVA}}$, $\text{PF}_{\text{sm}}=\boxed{0.590\text{ lead}}$
- $S_{\text{tot}}=663.04/0.95=697.94\text{ kVA} \implies I_{L,\text{new}}=697,940/[\sqrt{3}(460)]=\boxed{876.0\text{ A}}$

### 6. RMS duty sizing and altitude derating
**Given:** (a) TEFC NEMA B: $45\text{ kW}$ ($15\text{ s}$), $20\text{ kW}$ ($30\text{ s}$), $10\text{ kW}$ ($15\text{ s}$), rest ($30\text{ s}$). (b) Pump at $2000\text{ m}$, $38.0\text{ kW}$ shaft, $460\text{ V}$, $\eta=0.93$, $\text{PF}=0.88$ lag.
- $\sum P_i^2 t_i=45^2(15)+20^2(30)+10^2(15)=43,875\text{ kW}^2\cdot\text{s}$, $t_{\text{eff}}=60+0.5(30)=75.0\text{ s}$
- $P_{\text{rms}}=\sqrt{43,875/75.0}=\boxed{24.19\text{ kW}} \implies \boxed{30\text{ kW}}$ frame ($45/30=1.50<2.0$, safe)
- $2000\text{ m}$ derating ($10\%$): $P_{\text{req,sea}}=38.0/0.90=42.22\text{ kW} \implies \boxed{45\text{ kW}}$ frame
- $P_{\text{in}}=38.0/0.93=40.86\text{ kW}$, $I_L=40,860/[\sqrt{3}(460)(0.88)]=\boxed{58.28\text{ A}}$

## 4. Traps

1. **Dividing $P_{\text{ag}}$ by $\omega_r$:** Use $T_d = P_{\text{ag}}/\omega_s = P_{\text{conv}}/\omega_r$; dividing $P_{\text{ag}}$ by $\omega_r$ overstates torque by $1/(1-s)$.
2. **Dropping $1/2$ in the DC stator test:** Line-to-line $V_{\text{dc}}/I_{\text{dc}}$ on a Y stator measures $2R_1$, not $R_1$.
3. **Not scaling $15\text{ Hz}$ blocked-rotor reactance:** Multiply $X_{\text{br}}(15\text{ Hz})$ by $60/15 = 4$ before solving at $60\text{ Hz}$.
4. **Expecting higher $R_2'$ to raise $T_{\max}$:** Added rotor resistance increases $s_{\max}$ and $T_{\text{st}}$, while $T_{\max}$ stays constant.
5. **Scaling torque linearly with $V$:** Torque scales with $V^2$; a $10\%$ dip cuts torque by $19\%$, not $10\%$.
6. **Using $x^2$ for primary resistor line current:** A resistor cuts line current by $x$ and torque by $x^2$; only an autotransformer cuts both by $k^2$ (motor current is $kI_{\text{DOL}}$).
7. **Wye-Delta starting a Y-rated motor:** Requires a 6-lead stator rated for full line voltage in Delta ($\Delta$).
8. **Using line-to-line $E_{\text{oc,L}}$ in $Z_s$:** Divide $E_{\text{oc,L}}$ by $\sqrt{3}$ before dividing by $I_{\text{sc}}$.
9. **Assuming synchronous motor speed droops:** Speed stays strictly at $N_s$ up to pull-out; only power angle $\delta$ increases.
10. **Swapping motor and alternator excitation:** Over-excited synchronous motors draw leading current (supply lagging kVAR); over-excited alternators supply lagging current.
11. **Adding shaft kW directly to plant kW:** Divide synchronous motor shaft kW by $\eta_{\text{sm}}$ before adding to $P_1$.
12. **Using total clock time in RMS sizing:** Discount standstill rest time by $1/2$ (TEFC) or $1/3$ (ODP) for reduced cooling.
