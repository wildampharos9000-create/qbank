---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Control Engineering
topic: "Control systems"
drill: ctrl-control-systems
board-subject: PIPE
tags:
  - control-engineering
  - control-systems
  - reviewer
---

# Control systems - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish open-loop vs. closed-loop control, regulators vs. servomechanisms, feedback vs. feedforward, and scale $4\text{ to }20\text{ mA}$ or $3\text{ to }15\text{ psig}$ signals.
> - Derive transfer functions $G(s)=C(s)/R(s)$ for $RLC$, mechanical, hydraulic, thermal, and DC servomotor plants.
> - Reduce multi-loop block diagrams (reference and disturbance) and apply Mason's Gain Formula.
> - Compute first-order benchmarks ($\tau, t_r, t_s$) and second-order specs ($t_p, \%OS, t_r, t_s$), including reverse design.
> - Find System Type $N$, static error constants ($K_p, K_v, K_a$), steady-state errors $e_{ss}$, and sensitivities ($S_G^T, S_H^T$).
> - Screen BIBO stability from poles and polynomial signs, and compare on-off, P, PI, and PID actions.

Full treatment, derivations, and every worked step: [[Control systems]].

## 1. Terms

- **Plant, controlled variable, and manipulated variable:** The plant (process) is the equipment regulated; controlled variable $c(t)$ (PV) is the measured output; manipulated variable $m(t)$ is the actuator input steering the plant.
- **Setpoint, error, and disturbance:** Setpoint $r(t)$ is the target; actuating error is $e(t)=r(t)-b(t)$ ($r(t)-c(t)$ for unity feedback); disturbance $d(t)$ is an external upset pushing $c(t)$ off target.
- **Open-loop vs. closed-loop:** Open-loop has no output sensor (cheap, inherently stable if the plant is stable, no disturbance rejection). Closed-loop feeds output back to cut disturbance and plant-drift error by $1+GH$, at higher cost and risk of instability.

![[ce-01-open-vs-closed-loop.webp|420]]
*Open-loop vs. negative-feedback closed-loop architecture with disturbance $D(s)$ and $4\text{ to }20\text{ mA}$ signal. Section 1.1.*

- **Regulator vs. servomechanism:** A regulator holds a constant setpoint against disturbances (boiler pressure, thermostat). A servomechanism tracks a time-varying mechanical position or velocity (CNC axis, radar dish).
- **Feedback vs. feedforward:** Feedback corrects after error occurs. Feedforward measures an upstream disturbance and acts preemptively (paired with feedback in three-element boiler drum-level control).
- **Live zero:** Analog spans start above zero ($4\text{ to }20\text{ mA}$ DC, $1\text{ to }5\text{ V}$ across $250\ \Omega$, $3\text{ to }15\text{ psig}$) so $0\text{ mA}$ or $0\text{ psig}$ signals a broken wire or air failure. Current loops avoid cable voltage-drop attenuation by KCL.
- **Transfer function, poles, zeros, and order:** $G(s)=C(s)/R(s)$ for an LTI system with zero initial conditions. Numerator roots are zeros; denominator roots are poles; denominator $=0$ gives the characteristic equation of order $n$. Causal plants are proper ($m\le n$); DC gain is $G(0)$ if no pole lies at $s=0$.
- **System Type $N$:** Number of pure integrators ($1/s$) in open-loop $G(s)$; distinct from order $n$.
- **BIBO stability:** Every bounded input gives a bounded output iff all closed-loop poles lie strictly in the open LHP ($\text{Re}(p)<0$). Simple $j\omega$-axis poles are marginally stable (not BIBO stable); RHP or repeated $j\omega$-axis poles are unstable.
- **Control actions:** On-off snaps open/closed across a differential hysteresis gap to stop chatter. Proportional (P) scales error by $K_p$ and leaves Type 0 offset. Integral (I / reset) adds a pole at $s=0$ to remove step offset, adding phase lag. Derivative (D / rate) acts on $de/dt$ to damp overshoot, never runs alone, and amplifies noise.

## 2. Formulas

### Signals, physical models, and block diagrams

- **Linear scaling:** $I=4+16\dfrac{PV-PV_{\min}}{PV_{\max}-PV_{\min}}\text{ (mA)}$; $P=3+12\dfrac{PV-PV_{\min}}{PV_{\max}-PV_{\min}}\text{ (psig)}$.
- **$s$-domain impedances & analogies:** $Z_R=R$, $Z_L=sL$, $Z_C=1/(sC)$. Force-voltage maps $(f,v,x,m,b,k)\leftrightarrow(v,i,q,L,R,1/C)$; force-current maps $(f,v,m,b,k)\leftrightarrow(i,v,C,1/R,1/L)$.

![[ce-02-physical-analogies-rlc-mech.webp|420]]
*Series $RLC$ circuit, mass-spring-damper analog, and hydraulic tank models. Section 2.2.*

$$\frac{H(s)}{Q_i(s)}=\frac{R_h}{R_h A s+1}\ (\tau=R_h A),\qquad \frac{\Omega(s)}{E_a(s)}=\frac{K_t}{R_a J s+R_a B+K_t K_b}\ (L_a\approx 0)$$

- **Thermal lag & SI motor constants:** $\tau_t=R_t C_t=mc_p/(h_c A_s)$; $K_t\ (\text{N}\cdot\text{m/A})=K_b\ (\text{V}\cdot\text{s/rad})$.

$$T(s)=\frac{G(s)}{1\pm G(s)H(s)}\ (+\text{ neg.},\ -\text{ pos.}),\qquad T=\frac{1}{\Delta}\sum_{k=1}^{N}P_k\Delta_k$$

- **Mason & block reduction:** $\Delta=1-\sum L_i+\sum L_i L_j-\sum L_i L_j L_k+\dots$ (nontouching loops); $\Delta_k$ drops loops touching $P_k$. Series $=G_1G_2$; parallel $=G_1\pm G_2$; moving pickoff ahead of $G$ inserts $G$ (behind inserts $1/G$). For disturbance $D(s)$, set $R(s)=0$: forward path from $D$ to $C$ over $1+G_{\text{loop}}$.

![[ce-03-block-diagram-and-sfg.webp|420]]
*Multi-loop block diagram with disturbance $D(s)$ and six-node signal-flow graph. Section 3.1.*

### First- and second-order time response

- **First-order step ($G(s)=K/(\tau s+1)$):** $c(t)=K(1-e^{-t/\tau})$ ($0\%$ overshoot); $63.2\%K$ at $t=\tau$; $t_r(10\%\text{-}90\%)=\tau\ln 9\approx 2.2\tau$; $t_s(5\%)\approx 3\tau$; $t_s(2\%)=\tau\ln 50\approx 4\tau$.

$$T(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2},\qquad \sigma=\zeta\omega_n,\qquad \omega_d=\omega_n\sqrt{1-\zeta^2}$$

- **Regimes:** $\zeta=0$ undamped ($\pm j\omega_n$); $0<\zeta<1$ underdamped ($-\sigma\pm j\omega_d$); $\zeta=1$ critically damped ($-\omega_n,-\omega_n$); $\zeta>1$ overdamped (two real LHP poles).

$$t_p=\frac{\pi}{\omega_d},\qquad \%OS=100,e^{-\pi\zeta/\sqrt{1-\zeta^2}},\qquad \zeta=\frac{-\ln(\%OS/100)}{\sqrt{\pi^2+[\ln(\%OS/100)]^2}}$$

$$t_s(2\%)\approx\frac{4}{\sigma},\qquad t_s(5\%)\approx\frac{3}{\sigma},\qquad t_r(0\text{-}100\%)=\frac{\pi-\cos^{-1}\zeta}{\omega_d}\ (\text{radians})$$

> [!tip] Quick fact Sanity checks: $\zeta=0.5\implies\%OS=16.3\%$; $\zeta=0.707$ ($45^\circ$ pole angle) $\implies\%OS=4.32\%$.

![[ce-04-first-and-second-order-step.webp|420]]
*First-order step benchmarks and canonical second-order step-response family. Section 4.1.*

### Steady-state error, sensitivity, and PID

- **Static constants (stable unity feedback):** $K_p=\lim_{s\to 0}G(s)$, $K_v=\lim_{s\to 0}sG(s)$, $K_a=\lim_{s\to 0}s^2G(s)$.

| Type $N$ | Step $A,u(t)$ | Ramp $A,t$ | Parabola $\frac{1}{2}A,t^2$ |
| :---- | :---- | :---- | :---- |
| Type 0 | $A/(1+K_p)$ | $\infty$ | $\infty$ |
| Type 1 | $0$ | $A/K_v$ | $\infty$ |
| Type 2 | $0$ | $0$ | $A/K_a$ |

$$S_G^T=\frac{1}{1+GH},\qquad S_H^T=-\frac{GH}{1+GH},\qquad G_{\text{PID}}(s)=K_p+\frac{K_i}{s}+K_d s=K_p!\left(1+\frac{1}{T_i s}+T_d s\right)$$

- **Proportional band & sign test:** $PB=100\%/K_p$. Stability requires all polynomial coefficients $a_n\dots a_0$ nonzero with the same sign (necessary and sufficient for $n=1,2$).

![[ce-05-splane-poles-and-sensitivity.webp|420]]
*$s$-plane pole geometry and unit-ramp tracking for Type 0, 1, and 2 loops. Section 5.1.*

![[ce-06-splane-stability-and-pid-actions.webp|420]]
*$s$-plane stability regions and P-only offset vs. PI step response. Section 6.1.*

## 3. Worked answers

**1. Transmitter scaling ($4\text{ to }20\text{ mA}$).** Given: $0\text{ to }250\ ^\circ\text{C}$ span, $I=13.6\text{ mA}$. $$T=0+\frac{13.6-4.0}{20.0-4.0}(250-0)=0.60(250)=\boxed{150.0\ ^\circ\text{C}}$$

**2. Mass-spring-damper & DC servomotor.**

- **(a)** Given: $m=2\text{ kg}$, $b=4\text{ N}\cdot\text{s/m}$, $k=10\text{ N/m}$. $$G(s)=\frac{1}{2s^2+4s+10}=\boxed{\frac{0.5}{s^2+2s+5}},\quad G(0)=\boxed{0.100\text{ m/N}}$$ $$\omega_n=\sqrt{10/2}=\boxed{2.24\text{ rad/s}},\quad \zeta=\frac{4}{2\sqrt{20}}=\boxed{0.447},\quad s_{1,2}=\boxed{-1.00\pm j,2.00\text{ rad/s}}$$
- **(b)** Given: $L_a\approx 0$, $R_a=2.0\ \Omega$, $K_t=0.5\text{ N}\cdot\text{m/A}$, $K_b=0.5\text{ V}\cdot\text{s/rad}$, $J=0.02\text{ kg}\cdot\text{m}^2$, $B=0.05\text{ N}\cdot\text{m}\cdot\text{s/rad}$, $E_a=24\text{ V}$. $$R_a B+K_t K_b=(2.0)(0.05)+(0.5)(0.5)=0.35\ \Omega\cdot\text{N}\cdot\text{m}\cdot\text{s/rad}$$ $$K_m=\frac{0.5}{0.35}=\boxed{1.43\text{ rad/(s}\cdot\text{V)}},\quad \tau_m=\frac{(2.0)(0.02)}{0.35}=\boxed{0.114\text{ s}}$$ $$\omega_{ss}=(1.4286)(24)=\boxed{34.3\text{ rad/s}},\quad N_{ss}=\frac{34.2857\times 60}{2\pi}=\boxed{327.4\text{ rpm}}$$

**3. Multi-loop reduction & Mason's Gain Formula.**

- **(a)** Given: $G_1=5/s$, $G_2=4/(s+2)$, inner $H_1=0.5$, outer $H_2=1$. $$G_{\text{in}}=\frac{4/(s+2)}{1+0.5[4/(s+2)]}=\frac{4}{s+4},\quad G_{\text{eq}}=\frac{20}{s(s+4)}$$ $$T(s)=\boxed{\frac{20}{s^2+4s+20}},\quad T_d(s)=\boxed{\frac{4s}{s^2+4s+20}},\quad c_{ss,d}=\lim_{s\to 0}s,T_d(s)\frac{1}{s}=\boxed{0}$$
- **(b)** Given: $G_1=2,G_2=3,G_3=4,G_4=5,H_1=0.5,H_2=0.25,H_3=0.1$. $$P_1=24,\quad P_2=5,\quad L_1=-1.0,\quad L_2=-1.0,\quad L_3=-2.4,\quad L_1L_2=+1.0$$ $$\Delta=1-(-4.4)+1.0=6.4,\quad \Delta_1=1,\quad \Delta_2=1-L_2=2.0$$ $$T=\frac{(24)(1)+(5)(2.0)}{6.4}=\boxed{5.3125}$$

**4. First-order thermocouple lag.** Given: $\tau=8.0\text{ s}$, $T_0=25\ ^\circ\text{C}$, $T_f=225\ ^\circ\text{C}$. $$T(8.0\text{ s})=25+200(1-e^{-1})=\boxed{151.4\ ^\circ\text{C}},\quad T(20.0\text{ s})=25+200(1-e^{-2.5})=\boxed{208.6\ ^\circ\text{C}}$$ $$t(200\ ^\circ\text{C})=-8.0\ln(1-175/200)=-8.0\ln(0.125)=\boxed{16.64\text{ s}}$$ $$t_r=8.0\ln 9=\boxed{17.58\text{ s}},\quad t_s(2\%)=-8.0\ln(0.02)=\boxed{31.30\text{ s}}\ (4\tau=32.0\text{ s})$$

**5. Second-order specs & reverse design.**

- **(a)** Given: $T(s)=25/(s^2+6s+25)$. $$\omega_n=\boxed{5.00\text{ rad/s}},\quad \sigma=3.00\text{ s}^{-1},\quad \zeta=\boxed{0.600},\quad \omega_d=\boxed{4.00\text{ rad/s}}$$ $$t_p=\frac{\pi}{4.00}=\boxed{0.785\text{ s}},\quad \%OS=100,e^{-\pi(0.600)/0.800}=\boxed{9.48\%}$$ $$t_r=\frac{\pi-\cos^{-1}(0.600)}{4.00}=\boxed{0.554\text{ s}},\quad t_s(2\%)=\boxed{1.33\text{ s}},\quad t_s(5\%)=\boxed{1.00\text{ s}}$$
- **(b)** Given: $G(s)=K/[s(s+a)]$, unity feedback, $\%OS=10\%$, $t_s(2\%)=2.0\text{ s}$. $$\zeta=\frac{-\ln(0.10)}{\sqrt{\pi^2+[\ln(0.10)]^2}}=0.5912,\quad \sigma=\frac{4}{2.0}=2.00\text{ s}^{-1},\quad \omega_n=\frac{2.00}{0.5912}=3.383\text{ rad/s}$$ $$a=2\sigma=\boxed{4.00\text{ s}^{-1}},\quad K=\omega_n^2=\boxed{11.45\text{ s}^{-2}}$$

**6. Steady-state error, sensitivity, and P vs. PI offset.**

- **(a)** Given: stable unity-feedback $G(s)=20(s+3)/[s(s+2)(s+5)]$ (Type 1). $$K_p=\infty\implies e_{ss}(u)=\boxed{0},\quad K_v=\frac{20(3)}{(2)(5)}=\boxed{6.00\text{ s}^{-1}},\quad e_{ss}(5t)=\frac{5}{6.00}=\boxed{0.833}$$
- **(b)** Given: $G=50$, $H=0.2$ ($GH=10$), $G$ drops $10\%$ to $45$. $$S_G^T=\frac{1}{11}=\boxed{0.0909},\quad S_H^T=-\frac{10}{11}=\boxed{-0.909},\quad \left(\frac{\Delta T}{T}\right)_{\text{approx}}=\boxed{-0.91\%}\ (\text{exact }-1.00\%)$$
- **(c)** Given: $G_p(s)=2/(5s+1)$, unity feedback. P-only ($K_p=4$): $$PB=\frac{100\%}{4}=\boxed{25\%},\quad T(s)=\frac{8}{5s+9},\quad \tau_{cl}=\boxed{0.556\text{ s}},\quad e_{ss}=1-\frac{8}{9}=\boxed{0.111\ (11.1\%)}$$ PI ($G_c=4+2/s$): $5s^2+9s+4=0\implies s=\boxed{-0.80,\ -1.00}$ (LHP, Type 1), $e_{ss}=\boxed{0}$.

## 4. Traps

- **Feedback sign flip:** Negative feedback uses $1+GH$ (plus); positive feedback uses $1-GH$ (minus).
- **Unnormalized denominator:** In $G(s)=10/(5s+2)$, divide by $2$ to get $5/(2.5s+1)$, so $\tau=2.5\text{ s}$ and $K=5$, not $\tau=5\text{ s}$.
- **System Type vs. order:** $G(s)=10/[(s+1)(s+2)(s+3)]$ is order $n=3$ but Type $N=0$ (no pole at $s=0$).
- **FVT on an unstable loop:** Final Value Theorem returns a finite number even with RHP poles (true error is $\infty$). Check stability first.
- **Parabolic factor of $1/2$:** Unit parabola is $\frac{1}{2}t^2$; for $r(t)=t^2$, write $\frac{1}{2}(2)t^2$ so $A=2$ and $e_{ss}=2/K_a$.
- **Non-unity feedback ($H\ne 1$):** Convert to equivalent unity feedback or solve $E(s)$ directly before using $K_p,K_v,K_a$.
- **Forgetting live zero:** $12\text{ mA}$ is $50\%$ of $4\text{ to }20\text{ mA}$ ($(12-4)/16$), not $60\%$; $9\text{ psig}$ is $50\%$ of $3\text{ to }15\text{ psig}$.
- **Degrees in $t_r$:** Use radians for $\beta=\cos^{-1}\zeta$ in $t_r=(\pi-\beta)/\omega_d$.
- **Positive coefficients for $n\ge 3$:** Sufficient only for $n=1,2$; higher orders (e.g., $s^3+s^2+2s+24=0$) can be unstable.
- **Finite zeros in $\%OS$:** $100,e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ assumes no finite zeros; a nearby LHP zero raises overshoot.
- **Zero initial conditions:** Transfer functions assume zero initial energy; solve nonzero IVPs directly in the $s$-domain.
- **Sensor drift:** High loop gain suppresses plant drift ($S_G^T\approx 1/GH$), whereas sensor errors pass straight to the output ($S_H^T\approx -1$).
