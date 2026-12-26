---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Actuators, power electronics & drives"
drill: mech-actuators-power-electronics-and
board-subject: MD
tags:
  - mechatronics-engineering
  - actuators-power-electronics-drives
  - reviewer
---
# Actuators, power electronics & drives - Reviewer

> [!abstract] What this lesson asks for
> - Calculate power MOSFET conduction loss, switching loss, and maximum heatsink thermal resistance.
> - Find PWM H-bridge voltage, speed, current ripple, and efficiency (unipolar and bipolar).
> - Compute BLDC electrical/commutation frequencies, SI motor constants, bus current, and torque.
> - Size hybrid stepper linear resolution, pulse rate, full-step equivalent rate, and ball-screw torque.
> - Match servo inertia through a gearbox and compute cycle RMS torque including dwell time.
> - Compute hydraulic cylinder forces, speeds, power, and pneumatic free air delivery (FAD).
> - Calculate solenoid pull force and loaded piezoelectric stack displacement and force.

Full treatment, derivations and every worked step: [[Actuators, power electronics & drives]].

## 1. Terms

- **Hard switching vs. linear control:** Linear control burns excess voltage as heat in a partially conducting transistor; hard switching toggles rapidly between cutoff and saturation to minimize loss.
- **Power MOSFET and IGBT:** MOSFETs are voltage-controlled and fast (high frequency, low-to-medium voltage). IGBTs pair a MOSFET gate with a bipolar stage for higher voltage/current at lower speed.
- **Freewheeling diode:** Reverse-biased diode across an inductive load that carries current at turn-off to prevent $L\,di/dt$ voltage spikes.
- **Shoot-through and dead time:** Simultaneous conduction of high- and low-side switches in one H-bridge leg shorts the bus. Dead time keeps both switches off briefly during transitions.
- **Unipolar vs. bipolar PWM:** Unipolar applies $0$ to $+V_s$ (lower ripple). Bipolar (locked anti-phase) switches between $+V_s$ and $-V_s$, with zero speed at $D=0.50$.
- **BLDC vs. PMSM:** BLDC uses trapezoidal back-EMF and six-step commutation (two phases active via Hall sensors). PMSM uses sinusoidal back-EMF and continuous three-phase sinusoidal currents (SPWM/FOC) for lower ripple.
- **Stepper modes:** Wave (one phase), full-step (two phases, higher torque), half-step (alternating), and microstepping (sinusoidal current proportioning for smoother motion without raising holding torque).
- **Pull-in vs. pull-out torque:** Pull-in is the max torque to start/stop without step loss; pull-out is the higher max torque while already running.
- **Cascaded servo loops:** Nested feedback from fastest to slowest: current (torque), velocity, position.
- **Cylinder differential areas:** Cap-end area exceeds rod-end annular area, making retraction faster and weaker at fixed flow and pressure.
- **ISO 1219 valves:** In "5/2", first digit is ports (5), second is positions (2). Meter-out throttles exhaust to prevent overrunning loads and pneumatic stick-slip.
- **Relays:** Electromechanical relays wear and bounce; solid-state relays (SSRs) switch silently without moving parts.
- **Specialty actuators:** Solenoids deliver short-stroke magnetic pull (PWM hold lowers heat). Piezo stacks give micrometer motion at high force/stiffness; voice coils give direct linear force; SMAs contract slowly when heated.

## 2. Formulas

![[act-01-power-switches-and-thermal.webp|420]]
*Power switch frequency-power domains, switching overlap loss, and thermal resistance network.*

### Power electronics, PWM, and thermal sizing

$$P_{\text{cond}}=DI_a^2R_{DS(\text{on})}, \qquad P_{\text{sw}}=\frac{1}{2}V_sI_a(t_r+t_f)f_{\text{sw}}$$

$$T_J=T_A+P_{\text{tot}}(\theta_{JC}+\theta_{CS}+\theta_{SA}), \qquad \theta_{SA,\max}=\frac{T_{J,\max}-T_A}{P_{\text{tot}}}-\theta_{JC}-\theta_{CS}$$

- $P$ in W; $D=t_{\text{on}}/T_{\text{sw}}$; hot $R_{DS(\text{on})}$ in $\Omega$; $t_r,t_f$ in s; $f_{\text{sw}}$ in Hz; $T$ in $^\circ\text{C}$; $\theta$ in $^\circ\text{C/W}$.

![[act-02-pwm-hbridge-quadrants.webp|420]]
*Four-switch H-bridge path, unipolar PWM waveform and ripple current, and four-quadrant plane.*

$$V_{\text{avg}}=DV_s\ \text{(unipolar)}, \quad V_{\text{avg}}=(2D-1)V_s\ \text{(bipolar)}, \quad \Delta I_a=\frac{V_sD(1-D)}{L_af_{\text{sw}}}, \quad \tau_e=\frac{L_a}{R_a}$$

- Buck: $V_{\text{out}}=DV_{\text{in}}$. Boost: $V_{\text{out}}=V_{\text{in}}/(1-D)$. Three-phase SPWM: $V_{LL,\text{rms}}\approx0.612\,m_aV_{\text{dc}}$ (SVPWM max $0.707\,V_{\text{dc}}$).

### Electric motion drives (BLDC, stepper, and servo)

![[act-03-bldc-commutation-and-vsi.webp|420]]
*Three-phase six-switch VSI driving a Y-wound BLDC stator and six-step timing.*

$$f_e=\frac{PN}{120}, \qquad f_{\text{comm}}=6f_e, \qquad K_t=K_{e,\text{SI}}=\frac{K_{e,\text{V/krpm}}}{104.72}$$

![[act-04-stepper-modes-and-torque.webp|420]]
*Stepper excitation phasors and pull-in/pull-out torque-speed envelope.*

$$\theta_s=\frac{360^\circ}{mN_r}, \qquad \Delta x=\frac{p}{N_{\text{steps}}k_\mu}, \qquad T_{\text{req}}=\frac{F_ap}{2\pi\eta_s}$$

![[act-05-servo-cascade-and-inertia.webp|420]]
*Cascaded servo loops, PM DC torque-speed curve, and gear-ratio inertia matching.*

$$J_{\text{ref}}=\frac{J_L}{N_g^2}, \qquad N_g^*=\sqrt{\frac{J_L}{J_m}}, \qquad T_{\text{rms}}=\sqrt{\frac{\sum T_i^2t_i}{\sum t_i}}$$

- PM DC servo: $T=T_{\text{stall}}(1-\omega/\omega_{\text{nl}})$, $P_{\max}=\frac{1}{4}T_{\text{stall}}\omega_{\text{nl}}$.
- $p$: screw lead (m/rev for $T_{\text{req}}$, mm/rev for $\Delta x$); $k_\mu$: microstep factor; $t_i$: includes dwell time (s).

### Fluid power, solenoids, and specialty actuators

![[act-06-fluid-power-cylinders-valves.webp|420]]
*Double-acting cylinder differential areas and ISO 1219 5/2 and 4/3 valve symbols.*

$$A_{\text{cap}}=\frac{\pi}{4}D_p^2, \quad A_{\text{rod}}=\frac{\pi}{4}(D_p^2-d_r^2), \quad F=PA\eta_m, \quad v=\frac{Q}{A}, \quad P_{\text{hyd}}=PQ$$

$$Q_{\text{FAD}}=(A_{\text{cap}}+A_{\text{rod}})Ln\left(\frac{P_g+P_{\text{atm}}}{P_{\text{atm}}}\right)$$

$$B=\frac{\mu_0NI}{g}, \quad F=\frac{B^2A}{2\mu_0}, \quad \Delta L_0=nd_{33}V, \quad F_{\text{block}}=k_p\Delta L_0, \quad \Delta L=\Delta L_0\frac{k_p}{k_p+k_L}$$

- Conversions: $1\text{ m}^3\text{/s}=60{,}000\text{ L/min}$; $P_{\text{atm}}=1.013\text{ bar}$; $\mu_0=4\pi\times10^{-7}\text{ H/m}$.
- Hydraulic motor: $T=\frac{\Delta P\cdot V_d}{2\pi}\eta_m$, $N=\frac{Q\eta_v}{V_d}$.

## 3. Worked answers

**1. MOSFET loss & heatsink** ($V_s=48\text{ V}$, $I_a=15\text{ A}$, $D=0.60$, $f_{\text{sw}}=20\text{ kHz}$, $R_{DS(\text{on})}=0.040\ \Omega$, $t_r=60\text{ ns}$, $t_f=80\text{ ns}$, $\theta_{JC}=1.2$, $\theta_{CS}=0.5\,^\circ\text{C/W}$, $T_A=40\,^\circ\text{C}$, $T_{J,\max}=125\,^\circ\text{C}$)
- $P_{\text{cond}}=(0.60)(15)^2(0.040)=\boxed{5.40\text{ W}}$
- $P_{\text{sw}}=0.5(48)(15)(140\times10^{-9})(20\times10^3)=\boxed{1.01\text{ W}}$
- $P_{\text{tot}}=5.40+1.008=6.408\text{ W}$
- $\theta_{SA,\max}=\frac{125-40}{6.408}-1.2-0.5=\boxed{11.6\,^\circ\text{C/W}}$
- At $\theta_{SA}=8.0\,^\circ\text{C/W}$: $T_J=40+6.408(1.2+0.5+8.0)=\boxed{102.2\,^\circ\text{C}}$

**2. Unipolar H-bridge PWM** ($V_s=24\text{ V}$, $D=0.75$, $f_{\text{sw}}=10\text{ kHz}$, $R_a=0.80\ \Omega$, $L_a=2.4\text{ mH}$, $K_e=K_t=0.095\text{ SI}$, $T_L=0.38\text{ N}\cdot\text{m}$)
- $V_{\text{avg}}=(0.75)(24)=\boxed{18.0\text{ V}}$
- $I_a=0.38/0.095=\boxed{4.00\text{ A}}$
- $E_b=18.00-(4.00)(0.80)=14.80\text{ V}$
- $\omega=14.80/0.095=155.79\text{ rad/s}$; $N=60(155.79)/(2\pi)=\boxed{1488\text{ rpm}}$
- $\tau_e=2.4\times10^{-3}/0.80=\boxed{3.00\text{ ms}}$
- $\Delta I_a=\frac{(24)(0.75)(0.25)}{(2.4\times10^{-3})(10\times10^3)}=\boxed{0.188\text{ A}}$
- $\eta=\frac{59.20}{72.00}=\boxed{82.2\%}$

**3. Three-phase BLDC** ($P=8$, $V_{\text{bus}}=48\text{ V}$, $D=0.85$, $K_{e,LL}=12.0\text{ V/krpm}$, $R_{LL}=0.36\ \Omega$, $N=3000\text{ rpm}$)
- $f_e=(8)(3000)/120=\boxed{200\text{ Hz}}$; $f_{\text{comm}}=6(200)=\boxed{1200\text{ Hz}}$
- $t_{\text{step}}=1/1200=\boxed{0.833\text{ ms}}$
- $K_t=K_{e,\text{SI}}=12.0/104.72=\boxed{0.1146\text{ N}\cdot\text{m/A}}$
- $I_{\text{bus}}=\frac{(0.85)(48)-(12.0)(3)}{0.36}=\boxed{13.33\text{ A}}$
- $T_d=(0.1146)(13.33)=\boxed{1.53\text{ N}\cdot\text{m}}$; $P_d=T_d(314.16)=\boxed{480\text{ W}}$

**4. Stepper & ball screw** ($\theta_s=1.8^\circ$, $k_\mu=8$, $p=5.0\text{ mm/rev}$, $\eta_s=0.90$, $v=40\text{ mm/s}$, $F_a=420\text{ N}$, $\text{SF}=1.5$)
- $N_{\text{steps}}=360/1.8=200$; $N_\mu=200(8)=\boxed{1600\text{ microsteps/rev}}$
- $\Delta x=5.0/1600=\boxed{3.125\ \mu\text{m/microstep}}$
- $n=40/5.0=8.0\text{ rev/s}$; $N=\boxed{480\text{ rpm}}$
- $f_{\text{pulse}}=8.0(1600)=\boxed{12.8\text{ kHz}}$ ($f_{\text{full,eq}}=1600\text{ full steps/s}$)
- $T_{\text{req}}=\frac{(420)(0.0050)}{2\pi(0.90)}=\boxed{0.371\text{ N}\cdot\text{m}}$; $T_{\text{pull-out,min}}=1.5(0.3714)=\boxed{0.557\text{ N}\cdot\text{m}}$

**5. Servo inertia & RMS torque** ($J_L=0.036\text{ kg}\cdot\text{m}^2$, $T_f=1.2\text{ N}\cdot\text{m}$, $J_m=4.0\times10^{-4}\text{ kg}\cdot\text{m}^2$, $\eta_g=0.92$, $N_g=10$, cycle $0.2/0.8/0.2/0.8\text{ s}$ to $\omega_L=10\text{ rad/s}$)
- $N_g^*=\sqrt{0.036/(4.0\times10^{-4})}=\boxed{9.49}$
- $J_{\text{ref}}=0.036/10^2=\boxed{3.60\times10^{-4}\text{ kg}\cdot\text{m}^2}$; $R_J=0.90$
- $\alpha_L=10/0.20=50\text{ rad/s}^2$; $\alpha_m=500\text{ rad/s}^2$
- $T_{m1}=0.200+\frac{(0.036)(50)+1.2}{10(0.92)}=\boxed{0.526\text{ N}\cdot\text{m}}$
- $T_{m2}=\frac{1.2}{10(0.92)}=\boxed{0.130\text{ N}\cdot\text{m}}$
- $T_{m3}=-0.200+\frac{(1.2-1.8)(0.92)}{10}=\boxed{-0.255\text{ N}\cdot\text{m}}$; $T_{m4}=0$
- $T_{\text{rms}}=\sqrt{\frac{(0.5261)^2(0.2)+(0.1304)^2(0.8)+(-0.2552)^2(0.2)}{2.0}}=\boxed{0.203\text{ N}\cdot\text{m}}$

**6. Hydraulic cylinder & pneumatic FAD** (Hyd: $D_p=80\text{ mm}$, $d_r=40\text{ mm}$, $P=14\text{ MPa}$, $Q=24\text{ L/min}$; Pneu: $D=50\text{ mm}$, $d=20\text{ mm}$, $L=200\text{ mm}$, $P_g=6.0\text{ bar}$, $15\text{ cpm}$)
- $A_{\text{cap}}=\frac{\pi}{4}(0.080)^2=\boxed{50.27\text{ cm}^2}$; $A_{\text{rod}}=\frac{\pi}{4}(0.080^2-0.040^2)=\boxed{37.70\text{ cm}^2}$
- $F_{\text{ext}}=\boxed{70.4\text{ kN}}$; $F_{\text{ret}}=\boxed{52.8\text{ kN}}$
- $Q=24/60{,}000=4.00\times10^{-4}\text{ m}^3\text{/s}$
- $v_{\text{ext}}=\boxed{79.6\text{ mm/s}}$; $v_{\text{ret}}=\boxed{106.1\text{ mm/s}}$
- $P_{\text{hyd}}=(14\times10^6)(4.00\times10^{-4})=\boxed{5.60\text{ kW}}$
- $V_{\text{cyc}}=0.7226\text{ L/cycle}$; $Q_{\text{FAD}}=(0.7226)(15)\left(\frac{6.0+1.013}{1.013}\right)=\boxed{75.0\text{ L/min}}$

**7. Solenoid & piezo stack** (Sol: $A=4.0\text{ cm}^2$, $N=600$, $I=1.5\text{ A}$, $g=3.0\text{ mm}$; Piezo: $n=200$, $d_{33}=450\times10^{-12}\text{ m/V}$, $k_p=45\text{ N}/\mu\text{m}$, $V=120\text{ V}$, $k_L=15\text{ N}/\mu\text{m}$)
- $B=\frac{(4\pi\times10^{-7})(600)(1.5)}{3.0\times10^{-3}}=\boxed{0.377\text{ T}}$
- $F=\frac{(0.3770)^2(4.0\times10^{-4})}{2(4\pi\times10^{-7})}=\boxed{22.6\text{ N}}$
- $\Delta L_0=(200)(450\times10^{-12})(120)=\boxed{10.8\ \mu\text{m}}$; $F_{\text{block}}=45(10.80)=\boxed{486\text{ N}}$
- $\Delta L=10.80\left(\frac{45}{45+15}\right)=\boxed{8.10\ \mu\text{m}}$; $F_{\text{load}}=15(8.10)=\boxed{121.5\text{ N}}$

## 4. Traps

1. **Omitting $D$ in MOSFET conduction loss:** Use $DI_a^2R_{DS(\text{on})}$, not $I_a^2R_{DS(\text{on})}$; the diode conducts during $1-D$.
2. **Using $25\,^\circ\text{C}$ $R_{DS(\text{on})}$:** Hot resistance at $125\,^\circ\text{C}$ is roughly $1.7\times$ to $2.0\times$ higher.
3. **Mixing unipolar and bipolar PWM:** Unipolar gives $DV_s$; bipolar gives $(2D-1)V_s$ (zero at $D=0.50$).
4. **H-bridge shoot-through:** Never turn on both switches in one leg together; dead time is mandatory.
5. **Dropping $0.5$ in $P_{\text{sw}}$:** Overlap loss is $\frac{1}{2}V_sI_a(t_r+t_f)f_{\text{sw}}$.
6. **Mixing $K_e$ (V/krpm) with $K_t$ (SI):** Divide V/krpm by $104.72\text{ rad/s}$ before equating to $K_t$.
7. **Microstep rate on full-step curves:** Divide $f_{\text{pulse}}$ by $k_\mu$ before reading pull-out torque.
8. **Screw lead $p$ in mm:** Convert $p$ to meters in $T_{\text{req}}=F_ap/(2\pi\eta_s)$.
9. **Dividing inertia by $N_g$:** Reflected inertia scales as $J_L/N_g^2$, torque as $1/N_g$.
10. **Dropping dwell time from $T_{\text{rms}}$:** Include $t_{\text{dwell}}$ in $\sum t_i$.
11. **Equal cylinder speeds:** Retraction is faster and weaker by $A_{\text{cap}}/A_{\text{rod}}$.
12. **Gauge ratio in pneumatic FAD:** Use $(P_g+P_{\text{atm}})/P_{\text{atm}}$, never $P_g/P_{\text{atm}}$.
13. **ISO 1219 digit order:** Ports first, positions second (5/2 = 5 ports, 2 positions).
14. **Missing flyback diode:** Inductive loads produce destructive turn-off voltage spikes without one.
