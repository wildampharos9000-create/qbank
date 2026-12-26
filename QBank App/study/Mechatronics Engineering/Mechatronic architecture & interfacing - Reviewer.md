---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Mechatronic architecture & interfacing"
drill: mech-mechatronic-architecture-and
board-subject: MDSP
tags:
  - mechatronics-engineering
  - reviewer
  - mdsp
---
# Mechatronic architecture & interfacing - Reviewer

> [!abstract] What this lesson asks for
> - Trace the 8-stage closed-loop signal chain; compute ADC resolution, gain, and PWM average voltage.
> - Find torsional natural frequency, control bandwidth, sampling rate, and zero-order hold (ZOH) phase lag.
> - Reflect inertia, damping, stiffness, and torque across a gearbox; pick $N_{\text{opt}}$ and size peak motor torque.
> - Size screws, timing belts, and rack-and-pinion drives for resolution, reflected mass, torque, and back-driving.
> - Compute two-mass anti-resonance/resonance frequencies, shaft windup, and linear backlash.
> - Size resistive loading error, optocoupler resistors, solenoid current, and flyback diodes.
> - Check CPU utilization against the Rate-Monotonic bound.

Full treatment and derivations: [[Mechatronic architecture & interfacing]].

## 1. Terms

- **Mechatronic system**: Concurrent co-design (often on a **V-model**) of mechanics, sensors, conditioning, drives, actuators, and embedded software.
- **8-stage signal chain**: Sensor, conditioning, ADC/counter, digital controller, DAC/PWM, power drive, actuator, and mechanical load feeding back to the sensor.
- **Open-loop vs. closed-loop**: Open-loop sends commands with no feedback; closed-loop corrects $e[k]=r[k]-y[k]$. **Feedforward** supplies expected acceleration torque while feedback trims residual error.
- **Reflected inertia ($J_{\text{ref}}$)**: Effective downstream load inertia seen at the motor shaft through ratio $N$.
- **Self-locking vs. back-driving**: A screw self-locks when $\lambda<\phi_f$ ($\eta_s<50\%$). Sliding Acme screws ($20\%$ to $45\%$) usually self-lock; ball screws ($85\%$ to $95\%$) always back-drive and need a power-off holding brake vertically.
- **Backlash**: Clearance deadband $2b$ on reversal, quoted in arcminutes ($1\text{ arcmin}=1/60^\circ$). Load-side encoders with integral action cause **limit-cycle hunting** across the deadband.
- **Stribeck friction**: Friction dips from stiction $F_s$ to Coulomb $F_c$ at low speed (negative damping), causing **stick-slip** motion.
- **NPN vs. PNP I/O**: PNP (sourcing) switches $+24\text{ V}$ into a sinking input; NPN (sinking) switches $0\text{ V}$ to pull current from a sourcing input.
- **Galvanic isolation**: An **optocoupler** or relay transfers signals without a copper path, breaking ground loops and blocking $2.5$ to $5\text{ kV}$ transients.
- **Hard vs. soft real-time**: Missing a hard deadline (current loop) causes instability or damage; missing a soft deadline (HMI) only lags the display.
- **Watchdog timer (WDT) and E-stop**: A WDT resets a hung CPU; emergency stops must cut motor power in hardware (safety relay or STO).

![[mechatronic-arch-01-system-loop.webp|420]]
*Canonical 8-stage mechatronic closed-loop signal chain across digital, power/mechanical, and sensing domains. Bolton Ch. 1; Alciatore & Histand Ch. 1.*

## 2. Formulas

### Signal chain, stiffness, and timing

$$\Delta V_{\text{ADC}}=\frac{V_{\text{ref}}}{2^n}, \qquad V_{\text{avg}}=D\,V_{\text{supply}}, \qquad \Delta\phi_{\text{ZOH}}=-180^\circ\left(\frac{f_{\text{bw}}}{f_s}\right)$$

$$f_n=\frac{1}{2\pi}\sqrt{\frac{K_t}{J_{\text{eq}}}}, \qquad f_{\text{bw}}\le\frac{f_n}{5}, \qquad f_s\ge 10\,f_{\text{bw}}\text{ to }20\,f_{\text{bw}}$$

$$U=\sum_{i=1}^{n}\frac{C_i}{T_i}\le U_{\text{RM}}(n)=n\left(2^{1/n}-1\right)$$

- $V_{\text{ref}}$: full-scale voltage ($\text{V}$), $n$: bits, $D=t_{\text{on}}/T_{\text{PWM}}$.
- $K_t$: torsional stiffness ($\text{N}\cdot\text{m/rad}$), $J_{\text{eq}}$: equivalent inertia ($\text{kg}\cdot\text{m}^2$).
- Loop order: PWM ($10$ to $20\text{ kHz}$), current ($0.5$ to $2\text{ kHz}$), velocity ($50$ to $200\text{ Hz}$), position ($5$ to $40\text{ Hz}$).
- RM bounds: $U_{\text{RM}}(2)=0.828$, $U_{\text{RM}}(3)=0.780$, $U_{\text{RM}}(\infty)\to 0.693$.

![[mechatronic-arch-02-bandwidth-hierarchy.webp|420]]
*Nested control-loop frequency separation and zero-order hold phase lag vs. sampling ratio. Cetinkunt Ch. 7.*

### Reflected inertia and gear ratio

$$J_{\text{ref}}=\frac{J_L}{N^2}, \qquad b_{\text{ref}}=\frac{b_L}{N^2}, \qquad K_{\text{ref}}=\frac{K_L}{N^2}, \qquad T_{\text{ref}}=\frac{T_L}{\eta N}, \qquad N_{\text{opt}}=\sqrt{\frac{J_L}{J_m}}$$

$$T_m=\left(J_m+J_g+\frac{J_L}{N^2}\right)\alpha_m+\left(b_m+\frac{b_L}{N^2}\right)\omega_m+\frac{T_L}{\eta N}$$

- $N=\omega_m/\omega_L=z_2/z_1>1$ for reduction; $\alpha_m=N\alpha_L$; $\eta\in(0,1]$.
- At $N_{\text{opt}}$, $J_{\text{ref}}=J_m$ ($1:1$ match). Target mismatch $R_J=J_{\text{ref}}/J_m\le 3:1$ to $5:1$ (up to $10:1$ general).

![[mechatronic-arch-03-inertia-matching.webp|420]]
*Gearbox reflection of inertia, damping, and load torque, with load acceleration peak at $N = N_{\text{opt}}$. Cetinkunt Ch. 2.*

### Rotary-to-linear drives and non-idealities

$$J_{\text{ref,lin (screw)}}=\frac{m}{N^2}\left(\frac{l}{2\pi}\right)^2, \qquad T_s=\frac{F_a\,l}{2\pi\eta_s}, \qquad T_{\text{back}}=\frac{F_g\,l\,\eta_{\text{back}}}{2\pi}$$

$$J_{\text{ref,lin (belt/rack)}}=\frac{m\,r_p^2}{N^2}, \qquad T_m=\frac{F_a\,r_p}{\eta N}, \qquad \Delta x=\frac{L_{\text{rev}}}{N\cdot N_{\text{steps}}}$$

$$f_{\text{ar}}=\frac{1}{2\pi}\sqrt{\frac{K_t}{J_L}}, \qquad f_r=f_{\text{ar}}\sqrt{1+\frac{J_L}{J_m}}, \qquad \Delta\theta=\frac{T}{K_t}$$

- Lead $l=n_{\text{starts}}\,p$ ($\text{m/rev}$). Belt/rack $L_{\text{rev}}=z_p p_b=2\pi r_p$.
- Quadrature encoders: $N_{\text{counts}}=4\times\text{PPR}$.

![[mechatronic-arch-04-rotary-linear-drives.webp|420]]
*Kinematic schematics and reflection formulas for screws, timing belts, and rack-and-pinion drives. Bolton Ch. 7; Cetinkunt Ch. 2.*

![[mechatronic-arch-05-backlash-stribeck.webp|420]]
*Mechanical backlash hysteresis loop ($2b$) and Stribeck friction curve with negative-slope stick-slip zone. Cetinkunt Ch. 2, Ch. 7.*

### Electrical interfacing

$$V_{\text{meas}}=V_s\left(\frac{R_{\text{in}}}{R_{\text{out}}+R_{\text{in}}}\right), \qquad R_{\text{LED}}=\frac{V_{\text{GPIO}}-V_f}{I_f}, \qquad v_L=L\frac{di}{dt}$$

- For $<1\%$ loading error, $R_{\text{in}}\ge 99 R_{\text{out}}$ ($\approx 100 R_{\text{out}}$). Flyback diode clamps inductive turn-off to $V_{\text{bus}}+0.7\text{ V}$.

![[mechatronic-arch-06-electrical-interfacing.webp|420]]
*Isolated low-side inductive actuator interface with optocoupler, MOSFET switch, flyback diode, and star grounding. Alciatore & Histand Ch. 9; Bolton Ch. 8.*

## 3. Worked answers

**1. Interface scaling** ($100\text{ mm}$, $0\text{–}2.5\text{ V}$ pot, $R_1=R_f=10\text{ k}\Omega$, 12-bit $5.0\text{ V}$ ADC, $24\text{ V}$ PWM $D=0.625$, count $1536$):
$G=1+10/10=2.0$, $V_{\text{ADC,fs}}=5.0\text{ V}$.
$\Delta V_{\text{ADC}}=5.0/4096=\boxed{1.221\text{ mV/LSB}}$; $\Delta x=100/4096=\boxed{24.41\ \mu\text{m/LSB}}$.
$x=(1536/4096)(100)=\boxed{37.50\text{ mm}}$; $V_{\text{sens}}=1.875/2.0=\boxed{0.9375\text{ V}}$.
$V_{\text{avg}}=0.625(24)=\boxed{15.0\text{ V}}$.

**2. Torsional resonance and ZOH** ($J_{\text{eq}}=0.0025\text{ kg}\cdot\text{m}^2$, $K_t=400\text{ N}\cdot\text{m/rad}$):
$\omega_n=\sqrt{400/0.0025}=400.0\text{ rad/s}$; $f_n=400.0/(2\pi)=\boxed{63.66\text{ Hz}}$.
$f_{\text{bw,max}}=63.66/5=\boxed{12.73\text{ Hz}}$; $f_s=\boxed{127.3\text{ to }254.6\text{ Hz}}$.
$\Delta\phi_{\text{ZOH}}(250\text{ Hz})=-180^\circ(12.73/250)=\boxed{-9.17^\circ}$; at $100\text{ Hz}$: $\boxed{-22.92^\circ}$.

**3. Gearbox inertia matching** ($J_L=0.080$, $J_m=0.0005$, $J_g=0.0001\text{ kg}\cdot\text{m}^2$, $N=10$, $\eta=0.90$, $T_L=18\text{ N}\cdot\text{m}$, $\alpha_L=12\text{ rad/s}^2$):
$J_{\text{ref}}=0.080/10^2=\boxed{0.00080\text{ kg}\cdot\text{m}^2}$; $J_{\text{tot}}=\boxed{0.00140\text{ kg}\cdot\text{m}^2}$.
$R_J=0.00080/0.0005=\boxed{1.60:1}$; $N_{\text{opt}}=\sqrt{0.080/0.0005}=\boxed{12.65}$.
$T_m=0.00140(120.0)+18/(0.90\times 10)=0.1680+2.000=\boxed{2.17\text{ N}\cdot\text{m}}$.

**4. Vertical ball screw** ($N=1$, $l=5\text{ mm}$, $\eta_s=\eta_{\text{back}}=0.90$, $J_s=0.00012$, $J_m=0.00025\text{ kg}\cdot\text{m}^2$, $400\text{ half-steps/rev}$, $m=40\text{ kg}$, $a=2.0\text{ m/s}^2$, $F_{\text{ext}}=150\text{ N}$):
$\Delta x=5/400=\boxed{12.5\ \mu\text{m/half-step}}$.
$J_{\text{ref,lin}}=40(0.005/2\pi)^2=\boxed{2.533\times 10^{-5}\text{ kg}\cdot\text{m}^2}$ (vs. $J_m+J_s=3.70\times 10^{-4}\text{ kg}\cdot\text{m}^2$).
$\alpha_m=(2\pi/0.005)(2.0)=2513.3\text{ rad/s}^2$; $F_{\text{static}}=392.4+150=542.4\text{ N}$.
$T_{m,\text{peak}}=\frac{542.4(0.005)}{2\pi(0.90)}+\frac{80(0.005)}{2\pi(0.90)}+0.00037(2513.3)=\boxed{1.48\text{ N}\cdot\text{m}}$.
$T_{\text{back}}=\frac{392.4(0.005)(0.90)}{2\pi}=\boxed{0.281\text{ N}\cdot\text{m}}$.

**5. Timing belt gantry** ($m=12\text{ kg}$, $z_p=24$, $p_b=5\text{ mm}$, $N=5$, $\eta=0.92$, $500\text{ PPR}$ quad, $F_f=25\text{ N}$, $a=4.0\text{ m/s}^2$, $v=1.2\text{ m/s}$):
$C=120.0\text{ mm}$; $r_p=\boxed{19.10\text{ mm}}$; $\Delta x=120.0/(5\times 2000)=\boxed{12.0\ \mu\text{m/count}}$.
$J_{\text{ref,motor}}=12(0.019099)^2/5^2=\boxed{1.751\times 10^{-4}\text{ kg}\cdot\text{m}^2}$.
$n_m=5(1.2/0.019099)(60/2\pi)=\boxed{3000\text{ rpm}}$.
$T_m=73.0(0.019099)/(0.92\times 5)=\boxed{0.303\text{ N}\cdot\text{m}}$.

**6. Two-mass resonance and backlash** ($J_m=0.0012$, $J_L=0.0048\text{ kg}\cdot\text{m}^2$, $K_t=320\text{ N}\cdot\text{m/rad}$, $T=8.0\text{ N}\cdot\text{m}$, $6\text{ arcmin}$ on $10\text{ mm}$ screw):
$f_{\text{ar}}=\frac{1}{2\pi}\sqrt{320/0.0048}=\boxed{41.09\text{ Hz}}$; $f_r=41.09\sqrt{5}=\boxed{91.89\text{ Hz}}$.
$\Delta\theta=8.0/320=0.0250\text{ rad}=\boxed{1.432^\circ}$.
$\Delta x_{\text{backlash}}=[(6/60)/360](10)=\boxed{2.78\ \mu\text{m}}$.

**7. Electrical interfacing** ($V_s=4.000\text{ V}$, $R_{\text{out}}=10\text{ k}\Omega$; $3.3\text{ V}$ GPIO, $V_f=1.2\text{ V}$, $I_f=10\text{ mA}$; $24\text{ V}$, $16\ \Omega$ solenoid):
Direct ($50\text{ k}\Omega$): $\boxed{3.333\text{ V}}$ ($\boxed{-16.67\%}$). Buffered ($10\text{ M}\Omega$): $\boxed{3.996\text{ V}}$ ($\boxed{-0.10\%}$).
$R_{\text{LED}}=(3.3-1.2)/0.010=\boxed{210\ \Omega}$ (use $220\ \Omega$).
$I_{\text{coil}}=24/16=\boxed{1.50\text{ A}}$; $P_{\text{coil}}=\boxed{36.0\text{ W}}$ (diode $\ge 1.5\text{ A}$, $\ge 24\text{ V}$).

**8. Rate-Monotonic scheduling** ($T_1=0.1\text{ ms}$, $C_1=35\ \mu\text{s}$; $T_2=1.0\text{ ms}$, $C_2=250\ \mu\text{s}$; $T_3=10.0\text{ ms}$, $C_3=1.2\text{ ms}$):
$U=0.35+0.25+0.12=\boxed{72.0\%}$; $U_{\text{RM}}(3)=3(2^{1/3}-1)=\boxed{77.98\%}$.
$\boxed{\text{Guaranteed schedulable}}$; Task 2 finishes at $335+55=\boxed{390\ \mu\text{s}}$.

## 4. Traps

1. Dividing reflected inertia by $N$ instead of $N^2$. Torque scales by $1/N$; $J$, $b$, and $K$ scale by $1/N^2$.
2. Double-counting carriage acceleration on screw drives. Putting $m a$ inside $F_a$ already accounts for it.
3. Confusing pitch $p$ with lead $l=n_{\text{starts}}\,p$ on multi-start screws.
4. Assuming ball screws self-lock ($\eta\approx 90\%$ always back-drives; fit a power-off brake vertically).
5. Putting $\eta$ in the denominator for back-driving ($T_{\text{back}}=F_g l\eta/2\pi$).
6. Using Nyquist ($2 f_{\text{bw}}$) for control loops instead of $10$ to $20\times f_{\text{bw}}$.
7. Forgetting $4\times$ quadrature decoding ($500\text{ PPR}=2000\text{ counts/rev}$).
8. Using maximum power transfer ($R_{\text{in}}=R_{\text{out}}$) on sensors; voltage transfer needs $R_{\text{in}}\gg R_{\text{out}}$.
9. Omitting flyback diodes across DC coils, or pairing PNP sensors with sourcing PLC inputs.
10. Relying on software E-stop instead of hardwired power removal.
11. Treating $U>U_{\text{RM}}$ as unschedulable. Only $U>1.0$ is strictly impossible.
