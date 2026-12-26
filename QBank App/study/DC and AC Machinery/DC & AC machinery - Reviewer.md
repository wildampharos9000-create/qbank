---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: DC and AC Machinery
topic: "DC & AC machinery"
drill: dcm-dc-and-ac-machinery
board-subject: MESL
tags:
  - dc-and-ac-machinery
  - electrical-machines
  - reviewer
---

# DC & AC machinery - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish DC windings (lap vs. wave), excitation, build-up conditions, armature reaction, and efficiency.
> - Solve DC generator EMF, DC motor back EMF, torque, speed, and voltage-dip current.
> - Apply transformer ratios, OC/SC test parameters, regulation, max efficiency, and open-delta capacity.
> - Compute induction motor speed, slip, power stages ($1:s:1-s$), starting cuts, and alternator winding factors, regulation, and V-curves.
> - Convert motor and generator nameplates into torque, rim speed, drive output, and fuel heat input.

Full treatment, derivations and every worked step: [[DC & AC machinery]].

## 1. Terms

- **Air gap:** Radial clearance between stator and rotor; magnetic energy density is $\mu_r$ times higher than in steel, so it stores most coupling energy.
- **Pole pitch ($Y_p$):** Armature span per pole ($Z/P$ conductors or $S/P$ slots), always $180^\circ$ electrical.
- **Commutator and brushes:** Hard-drawn copper segments with mica insulation rectify AC to DC; soft carbon brushes ride on top. Use rosin flux on solder joints, never acid flux.
- **Lap vs. wave winding:** Simplex lap gives $A=P$ parallel paths (low voltage, high current); simplex wave gives $A=2$ (high voltage, low current).
- **DC excitation:** Separately excited (external field), shunt (parallel $R_{sh}$), series (series $R_{se}$), and compound (short-shunt bridges armature only; long-shunt bridges armature plus series field). Cumulative aids shunt flux; differential opposes it.
- **Voltage build-up:** Needs residual magnetism, correct field polarity, shunt resistance below critical $R_c$, and speed above critical $N_c$.
- **Armature reaction and commutation:** Load current shifts the MNA forward in generators (backward in motors) and demagnetizes the poles. Series interpoles and compensating windings counter both and reduce sparking.
- **DC starting and braking:** A 3-point or 4-point starter limits standstill inrush ($E_b=0$). Braking modes: dynamic (resistor dump), plugging (reversed leads, $V+E_b$), and regenerative ($E_b>V$).
- **Transformer tests:** Open-circuit (LV side, rated $V$) reads core loss $P_i=P_{oc}$; short-circuit (HV side, rated $I$) reads full-load copper loss $P_{\text{cu,FL}}=P_{sc}$.
- **Autotransformer and CT/PT:** Autotransformer shares one winding (copper saving $V_L/V_H$, no isolation). CTs step current to $5\text{ A}$ or $1\text{ A}$ (never open under load); PTs step voltage to $110\text{ V}$ or $120\text{ V}$.
- **Slip ($s$):** Fractional lag of an induction rotor behind the rotating stator field $N_s$.
- **NEMA classes:** B (standard, $s<5\%$), A (higher start current), C (double-cage, high start torque), D (high $R_2$, $s=5\%$ to $13\%$).
- **Single-phase and universal motors:** Single-phase induction motors have zero start torque and need split-phase, capacitor, or shaded-pole windings. Universal motors run on AC or DC.
- **Alternator rotors:** Cylindrical (2 or 4 poles) for high-speed steam/gas turbines; salient-pole ($6$ to $60+$ poles) for low-speed hydro/diesel units.
- **Synchronizing conditions:** Equal voltage, equal frequency, same phase sequence, and zero phase angle. On an infinite bus, governor controls $P$ and field $I_f$ controls $Q$.
- **Synchronous motor and V-curve:** Runs at $N_s$; starts on damper bars. Normal excitation gives minimum $I_a$ at unity PF; under-excited lags; over-excited leads (synchronous condenser at no load).
- **Nameplates and dynamometers:** Motor ratings state shaft output $P_{\text{sh}}$; generator ratings state electrical output ($S$ in kVA at rated PF). Speed uses tachometers or stroboscopes; brake power uses Prony, rope, eddy-current, or hydraulic dynamometers.

![[mach-01-dc-construction-and-emf.webp|420]]
*4-pole DC machine cross-section and air-gap vs. core energy density. Theraja Ch. 25 p. 877; Ch. 26 p. 889.*

## 2. Formulas

**Electromechanical conversion and DC machines** ($P$ poles, $\Phi$ in Wb, $Z$ conductors, $N$ in rpm, $A$ paths, $\omega=2\pi N/60$):

$$u=\frac{B^2}{2\mu_0\mu_r},\qquad E=\frac{P\Phi Z N}{60A}=K_a\Phi\omega$$

$$E_g=V+I_aR_a+V_{\text{brush}},\qquad E_b=V-I_aR_a-V_{\text{brush}}$$

Shunt KCL: $I_a=I_L+I_{sh}$ (gen), $I_a=I_L-I_{sh}$ (motor). Max motor power at $E_b=V/2$; max generator efficiency at $I_a^2R_a=W_c$.

$$T_a=\frac{P\Phi Z I_a}{2\pi A}=\frac{9.549,E_bI_a}{N},\qquad T_{\text{sh}}=\frac{9.549,P_{\text{out}}}{N},\qquad N\propto\frac{V-I_aR_a}{\Phi},\qquad \text{VR}=\frac{V_{NL}-V_{FL}}{V_{FL}}\times100\%$$

![[mach-03-dc-motor-characteristics.webp|420]]
*DC shunt, compound, and series motor $T$-$I_a$ and $N$-$T$ curves. Theraja Ch. 29 pp. 1007-1010.*

**Transformers** ($x=S/S_{\text{rated}}$, $+$ lag / $-$ lead; board uses $a=N_1/N_2$, Theraja uses $K=N_2/N_1$):

$$E=4.44,fN\Phi_m=4.44,fNB_mA_c,\qquad a=\frac{N_1}{N_2}=\frac{V_1}{V_2}=\frac{I_2}{I_1},\qquad Z_1'=a^2Z_2$$

$$\text{VR}=\frac{I_1(R_{e1}\cos\phi\pm X_{e1}\sin\phi)}{V_1}\times100\%,\qquad \eta=\frac{xS\cos\phi}{xS\cos\phi+P_i+x^2P_{\text{cu,FL}}}\times100\%$$

Max efficiency at $x_{\max}=\sqrt{P_i/P_{\text{cu,FL}}}$ (total loss $=2P_i$). Open-delta: $S_{VV}=S_{\Delta\Delta}/\sqrt{3}=0.577,S_{\Delta\Delta}$.

![[mach-04-transformer-equiv-and-efficiency.webp|420]]
*Primary-referred equivalent circuit and efficiency curve peaking at copper loss = core loss. Theraja Ch. 32 pp. 1142, 1161.*

**AC rotating machines** ($f$ in Hz, $P$ even, $T_{\text{ph}}=Z_{\text{ph}}/2$, $\alpha$ short-pitch, $\beta$ slot angle, $m$ slots/pole/phase):

$$N_s=\frac{120f}{P},\qquad s=\frac{N_s-N_r}{N_s},\qquad f_r=sf$$

$$P_{\text{ag}}=P_{\text{in}}-P_{\text{SCL}}-P_{\text{core}},\qquad P_{\text{ag}}:P_{\text{RCL}}:P_{\text{conv}}=1:s:(1-s),\qquad T_d=\frac{P_{\text{ag}}}{\omega_s}$$

VFD keeps $V/f$ constant. $Y$-$\Delta$ starting cuts current and torque to $1/3$ of DOL. Torque $\propto V^2$.

![[mach-05-induction-motor-power-and-torque.webp|420]]
*Induction motor power-stage waterfall and torque-speed curves. Theraja Ch. 34 pp. 1265-1273.*

$$E_{\text{ph}}=4.44,f\Phi T_{\text{ph}}k_pk_d,\qquad k_p=\cos\frac{\alpha}{2},\qquad k_d=\frac{\sin(m\beta/2)}{m\sin(\beta/2)}$$

$$E_0=\sqrt{(V_p\cos\phi+I_aR_a)^2+(V_p\sin\phi\pm I_aX_s)^2},\qquad \text{VR}=\frac{E_0-V_p}{V_p}\times100\%$$

![[mach-06-synchronous-phasor-and-vcurve.webp|420]]
*Alternator lagging-PF phasor diagram and synchronous motor V-curves. Theraja Ch. 37 p. 1424; Ch. 38 p. 1503.*

**Drives and plant chain** ($1\text{ hp}=745.7\text{ W}=33,000\text{ ft}\cdot\text{lb/min}$):

$$T,[\text{N}\cdot\text{m}]=\frac{9549.3,P_{\text{kW}}}{N},\qquad T,[\text{lb}\cdot\text{ft}]=\frac{5252.1,P_{\text{hp}}}{N},\qquad T,[\text{lb}\cdot\text{in}]=\frac{63,025,P_{\text{hp}}}{N}$$

$$N_2=\frac{N_1}{\text{VR}},\qquad v=\pi D\frac{N_2}{60},\qquad F_t=\frac{T}{D/2}=\frac{P_{\text{out}}}{v},\qquad P_e=S\cos\phi,\qquad P_b=\frac{P_e}{\eta_{\text{gen}}},\qquad \dot{Q}_{\text{fuel}}=\frac{P_e}{\eta_{\text{plant}}}$$

![[mach-07-motor-drive-and-plant-chain.webp|420]]
*Motor-gear-blade drive schematic and engine-generator power chain. Board synthesis.*

## 3. Worked answers

**1. DC EMF and air-gap energy.** $P=4$, $Z=600$, $\Phi=0.025\text{ Wb}$, $N=1200\text{ rpm}$; $B=1.20\text{ T}$, $V_{\text{gap}}=6.3\text{ cm}^3$, $V_{\text{core}}=1250\text{ cm}^3$, $\mu_r=1000$. $$E_{\text{lap}}=\frac{(4)(0.025)(600)(1200)}{60(4)}=\boxed{300.00\text{ V}},\qquad E_{\text{wave}}=\frac{(4)(0.025)(600)(1200)}{60(2)}=\boxed{600.00\text{ V}}$$ $$W_{\text{gap}}=\frac{1.20^2}{2(4\pi\times10^{-7})}(6.3\times10^{-6})=\boxed{3.610\text{ J}},\qquad W_{\text{core}}=\frac{572,957.8}{1000}(1250\times10^{-6})=\boxed{0.716\text{ J}}$$

**2. Short-shunt compound generator.** $I_L=30\text{ A}$, $V=220\text{ V}$, $R_a=0.05,\Omega$, $R_{se}=0.30,\Omega$, $R_{sh}=200,\Omega$, $V_{\text{brush}}=2.0\text{ V}$, $P_{\text{rot}}=450\text{ W}$. $$V_{sh}=220+(30)(0.30)=229.00\text{ V},\qquad I_{sh}=229/200=1.145\text{ A},\qquad I_a=31.145\text{ A}$$ $$E_g=229+(31.145)(0.05)+2=\boxed{232.56\text{ V}},\qquad \eta_e=\frac{6600}{7243}\times100\%=\boxed{91.12\%},\qquad \eta_c=\frac{6600}{7693}\times100\%=\boxed{85.79\%}$$

**3. DC shunt motor.** 4-pole, $220\text{ V}$, lap ($A=4$), $Z=540$, $R_a=0.09,\Omega$, $\Phi=0.030\text{ Wb}$, $I_L=32\text{ A}$, $I_{sh}=1.0\text{ A}$, $P_{\text{out}}=5595\text{ W}$. $$I_a=31.0\text{ A},\qquad E_b=220-(31.0)(0.09)=\boxed{217.21\text{ V}},\qquad N=\frac{60(4)(217.21)}{(4)(0.030)(540)}=\boxed{804.48\text{ rpm}}$$ $$T_a=\frac{(217.21)(31.0)}{84.245}=\boxed{79.93\text{ N}\cdot\text{m}},\qquad T_{\text{sh}}=\frac{5595}{84.245}=\boxed{66.41\text{ N}\cdot\text{m}},\qquad I_{L,90\%}=\frac{7040}{198}=\boxed{35.56\text{ A}}$$

**4. Single-phase transformer.** $25\text{ kVA}$, $2400/240\text{ V}$, $P_i=160\text{ W}$, $P_{\text{cu,FL}}=320\text{ W}$, $V_{sc}=72\text{ V}$, $0.80$ lag PF. $$I_{1,\text{FL}}=\frac{25,000}{2400}=10.417\text{ A},\qquad R_{e1}=\frac{320}{10.417^2}=\boxed{2.949,\Omega},\qquad X_{e1}=\sqrt{\left(\frac{72}{10.417}\right)^2-2.949^2}=\boxed{6.251,\Omega}$$ $$\text{VR}=\frac{10.417[2.949(0.80)+6.251(0.60)]}{2400}\times100\%=\boxed{2.65\%},\qquad \eta_{\text{FL}}=\frac{20,000}{20,480}\times100\%=\boxed{97.66\%}$$ $$x_{\max}=\sqrt{160/320}=0.7071,\qquad S_{\max}=\boxed{17.68\text{ kVA}},\qquad \eta_{\max}=\frac{14,142.1}{14,462.1}\times100\%=\boxed{97.79\%}$$

**5. Three-phase induction motor.** 4-pole, $60\text{ Hz}$, $N_r=1728\text{ rpm}$, $P_{\text{in}}=32.0\text{ kW}$, $P_{\text{SCL}}=1.1\text{ kW}$, $P_{\text{core}}=0.9\text{ kW}$, $P_{\text{fw}}=0.8\text{ kW}$. $$N_s=\frac{120(60)}{4}=\boxed{1800\text{ rpm}},\qquad s=\frac{1800-1728}{1800}=\boxed{0.0400},\qquad f_r=0.04(60)=\boxed{2.40\text{ Hz}}$$ $$P_{\text{ag}}=30.00\text{ kW},\qquad P_{\text{RCL}}=1.20\text{ kW},\qquad P_{\text{conv}}=28.80\text{ kW},\qquad P_{\text{sh}}=\boxed{28.00\text{ kW}}$$ $$T_d=\frac{30,000}{188.496}=\boxed{159.15\text{ N}\cdot\text{m}},\qquad T_{\text{sh}}=\frac{28,000}{180.956}=\boxed{154.73\text{ N}\cdot\text{m}},\qquad \eta=\frac{28.00}{32.00}\times100\%=\boxed{87.50\%}$$

**6. Three-phase Y-connected alternator.** $1000\text{ kVA}$, $4160\text{ V}$, $R_a=0.40,\Omega$/ph, $X_s=4.50,\Omega$/ph, $0.80$ lag PF. $$V_p=\frac{4160}{\sqrt{3}}=2401.78\text{ V},\qquad I_a=\frac{10^6}{\sqrt{3}(4160)}=138.79\text{ A}$$ $$E_0=\sqrt{(2401.78\cdot0.80+138.79\cdot0.40)^2+(2401.78\cdot0.60+138.79\cdot4.50)^2}=\boxed{2859.19\text{ V}}$$ $$\text{VR}=\frac{2859.19-2401.78}{2401.78}\times100\%=\boxed{19.04\%}$$

**7. Drive and plant chain.** (a) $12\text{ V}$, $15\text{ A}$, $10\text{ min}$: $W=(12)(15)(600)=\boxed{108.0\text{ kJ}}$. (b) $1800\text{ rpm}$, $\text{VR}=1.8$, $D=0.800\text{ m}$: $N_2=1000\text{ rpm}$, $v=\pi(0.800)(1000/60)=\boxed{41.89\text{ m/s}}$ ($\boxed{137.43\text{ ft/s}}$). (c) $400\text{ hp}$, $3600\text{ rpm}$, $48\text{ in}$ sprocket, $\eta_{\text{tr}}=85\%$: $P_{\text{out}}=\boxed{340.0\text{ hp}}$, $T=496.03\text{ lb}\cdot\text{ft}$, $F_t=496.03/2.00=\boxed{248.02\text{ lb}}$. (d) $9000\text{ kVA}$, $0.85$ PF, $\eta_{\text{gen}}=90\%$, $\eta_{\text{plant}}=28\%$: $$P_e=9000(0.85)=\boxed{7650.0\text{ kW}},\qquad P_b=\frac{7650}{0.90}=\boxed{8500.0\text{ kW}},\qquad \dot{Q}_{\text{fuel}}=\frac{7650}{0.28}=\boxed{27,321.43\text{ kW}}$$

## 4. Traps

1. **Nameplate ratings:** Motor kW/hp is shaft output ($P_{\text{in}}=P_{\text{rated}}/\eta$); generator kVA/kW is electrical output ($P_b=P_e/\eta_{\text{gen}}$).
2. **Speed units:** $N_s=120f/P$ uses rpm; multiply rps by $60$ first ($5\text{ rps}=300\text{ rpm}$, $P=24$ at $60\text{ Hz}$).
3. **Lap vs. wave paths:** Lap $A=P$; wave $A=2$ always.
4. **KVL sign and brush drop:** Generator $E_g=V+I_aR_a+V_{\text{brush}}$; motor $E_b=V-I_aR_a-V_{\text{brush}}$. Double "per brush" drops.
5. **Unloaded DC series motor:** $\Phi\to0$ causes runaway overspeed; never belt-drive it.
6. **Transformer current and DC:** $I_2/I_1=N_1/N_2$ (inverse of voltage). DC burns the primary.
7. **Open CT secondary:** Saturation induces hazardous voltages; short the secondary before disconnecting meters.
8. **3-phase motor reversal:** Swap any **two** leads; cycling all three leaves direction unchanged.
9. **Induction motor $T_d$ and $Y$-$\Delta$:** Divide $P_{\text{ag}}$ by $\omega_s$ (not $\omega_r$), and apply $s$ to $P_{\text{ag}}$ (not $P_{\text{in}}$). $Y$-$\Delta$ cuts current and torque to $1/3$, not $1/\sqrt{3}$.
10. **Overall plant efficiency:** $\dot{Q}_{\text{fuel}}=P_e/\eta_{\text{plant}}$ directly; never divide by $\eta_{\text{gen}}$ again.
11. **50 Hz vs. 60 Hz:** British/Indian texts list $3000/1500\text{ rpm}$ ($50\text{ Hz}$); Philippine $60\text{ Hz}$ equivalents are $3600/1800\text{ rpm}$.
12. **Tangential force radius:** Use $r=D/2$ in $F_t=T/r$, and match $5252.1$ ($\text{lb}\cdot\text{ft}$) vs. $63,025$ ($\text{lb}\cdot\text{in}$).
