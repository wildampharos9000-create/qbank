---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electronics
topic: "Electronics & instrumentation devices"
drill: belec-operational-amplifiers-thyristors
lesson: "Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates"
board-subject: MESL
tags:
  - basic-electronics
  - reviewer
  - mesl
  - op-amps
  - thyristors
  - scr
  - triac
  - digital-logic
---

# Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates - Reviewer

> [!abstract] What this lesson asks for
> - Linear op-amp gain, summing, instrumentation, integrator, and Schmitt-trigger calculations with $\pm V_{\text{sat}}$ rail-clipping checks.
> - Practical op-amp limits: CMRR, input offset voltage, bias compensation, GBW bandwidth, and slew-rate limit.
> - SCR latching physics ($I_L > I_H$), gate resistor sizing, and DC/AC commutation.
> - SCR and TRIAC phase-angle voltage and power calculations, plus UJT relaxation-oscillator timing.
> - TTL versus CMOS noise margins, basic/universal logic gates, De Morgan's theorems, and Gray-code K-maps.
> - Adders, multiplexers, decoders, SR/JK/D/T flip-flops, and MOD-$N$ ripple counter sizing.

Full treatment and complete worked examples: [[Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates]].

## 1. Terms

- **Operational amplifier (op-amp):** High-gain differential IC amplifier with differential input, high-gain voltage, and class-AB push-pull output stages.
- **Negative feedback:** Returning part of $v_{\text{out}}$ to the inverting ($-$) pin so gain depends only on external resistors.
- **Virtual short / virtual ground:** With negative feedback and $|v_{\text{out}}|<V_{\text{sat}}$, $v_+=v_-$ and $i_+=i_-=0$; if $v_+=0$, then $v_-=0\text{ V}$.
- **Schmitt trigger:** Comparator with positive feedback to the $+$ pin, splitting the threshold into $V_{\text{UTP}}$ and $V_{\text{LTP}}$ to stop noise chatter.
- **CMRR:** Ratio of differential gain $A_d$ to common-mode gain $A_{cm}$, measuring rejection of noise shared by both inputs.
- **Gain-bandwidth product (GBW / $f_T$):** Constant product $|A_{CL}|\cdot f_{3\text{dB}}$ along the $-20\text{ dB/decade}$ roll-off slope.
- **Slew rate (SR):** Maximum output voltage rate of change ($dv_{\text{out}}/dt|_{\max}$).
- **Silicon-Controlled Rectifier (SCR):** Four-layer ($p$-$n$-$p$-$n$), unidirectional latching switch (A, K, G) latched ON by a brief gate pulse until external commutation drops $I_A<I_H$.
- **Latching ($I_L$) vs. holding ($I_H$) current:** $I_L$ is the minimum current to latch ON after gate removal; $I_H$ is the minimum current to stay ON during conduction. Always $I_L>I_H$.
- **Commutation:** Turning an SCR OFF by holding $I_A<I_H$ for at least $t_q$ (natural at AC zero crossing, forced in DC).
- **Unijunction Transistor (UJT):** Negative-resistance trigger device that fires sharp pulses into an SCR gate.
- **DIAC and TRIAC:** A DIAC is a two-terminal bidirectional breakover diode ($V_{BO}\approx28\text{–}36\text{ V}$); a TRIAC is a bidirectional switch equivalent to two anti-parallel SCRs.
- **Noise margin ($\text{NM}_H,\text{NM}_L$):** Gap between guaranteed output levels and required input thresholds ($0.4\text{ V}$ for 5 V TTL; $1.45\text{ V}$ for 5 V CMOS).
- **Universal gates:** NAND and NOR alone can construct any Boolean function.
- **Flip-flop vs. latch:** Latches are level-sensitive; flip-flops are edge-triggered.

## 2. Formulas

![[be-otd-01-opamp-feedback-and-topologies.webp|420]]
*Open-loop saturation versus closed-loop transfer curve and the four core linear op-amp topologies. Reading pack Fig. 1.*

### Linear, calculus, and comparator op-amps

$$A_{CL}=\frac{A_{OL}}{1+A_{OL}\beta}, \qquad A_{v,\text{inv}}=-\frac{R_f}{R_1}, \qquad A_{v,\text{non-inv}}=1+\frac{R_f}{R_1}$$

- Follower: $v_{\text{out}}=v_{\text{in}}$. Input resistance: $R_{\text{in}}=R_1$ (inverting), $R_{\text{in}}\to\infty$ (non-inverting).
- Summer: $v_{\text{out}}=-R_f\sum(v_i/R_i)$. Matched difference ($R_2/R_1=R_4/R_3$): $v_{\text{out}}=(R_2/R_1)(v_2-v_1)$.
- Three-op-amp INA: $A_v=(1+2R_1/R_{\text{gain}})(R_3/R_2)$.
- Integrator: $v_{\text{out}}=-\frac{1}{R_1 C}\int v_{\text{in}},dt$. Differentiator: $v_{\text{out}}=-R_f C\frac{dv_{\text{in}}}{dt}$.
- Schmitt trigger ($V_H=V_{\text{UTP}}-V_{\text{LTP}}$, symmetric $V_{\text{LTP}}=-V_{\text{UTP}}$): inverting $V_{\text{UTP}}=\frac{R_1}{R_1+R_2}V_{\text{sat}}$; non-inverting $V_{\text{UTP}}=\frac{R_1}{R_2}V_{\text{sat}}$.

### Practical op-amp limits

![[be-otd-03-opamp-bode-and-slewrate.webp|420]]
*LM741 Bode magnitude plots ($\text{GBW}=1\text{ MHz}$) and slew-rate distortion above full-power bandwidth. Reading pack Fig. 3.*

$$\text{CMRR}_{\text{dB}}=20\log_{10}\left(\frac{A_d}{A_{cm}}\right), \qquad |A_{CL}|\cdot f_{3\text{dB}}=\text{GBW}, \qquad f_{\max}=\frac{\text{SR}}{2\pi V_p}$$

- Offset: $V_{\text{out(offset)}}=(1+R_f/R_1)V_{IO}$. Compensation: $R_{\text{comp}}=R_1\parallel R_f$. Convert $\text{SR}$ from $\text{V}/\mu\text{s}$ to $\text{V/s}$ ($\times10^6$).

### Thyristors, phase control, and UJT triggering

![[be-otd-04-scr-structure-and-vi.webp|420]]
*Four-layer SCR structure, two-transistor model, and $V$-$I$ curve with $I_L$ and $I_H$. Reading pack Fig. 4.*

$$I_A=\frac{\alpha_2 I_G+I_{CBO1}+I_{CBO2}}{1-(\alpha_1+\alpha_2)}, \qquad \eta=\frac{R_{B1}}{R_{B1}+R_{B2}}, \qquad V_P=\eta V_{BB}+V_D, \qquad T\approx R_E C\ln\left(\frac{1}{1-\eta}\right)$$

- Typical $\eta=0.5\text{–}0.8$, $V_D\approx0.7\text{ V}$. Conduction angle $\theta=180^\circ-\alpha$, peak voltage $V_m=\sqrt{2},V_{\text{rms}}$.

![[be-otd-05-phase-control-and-triac.webp|420]]
*Half-wave SCR and bidirectional TRIAC waveforms at $\alpha=60^\circ$, plus normalized voltage and power curves. Reading pack Fig. 5.*

$$V_{\text{dc,HW}}=\frac{V_m}{2\pi}(1+\cos\alpha), \qquad V_{\text{dc,FW}}=\frac{V_m}{\pi}(1+\cos\alpha)$$

$$V_{\text{rms,TRIAC/FW}}=V_m\sqrt{\frac{1}{2\pi}\left[(\pi-\alpha)+\frac{\sin 2\alpha}{2}\right]} \qquad (\alpha\text{ in rad; HW uses }\frac{1}{4\pi})$$

### Digital logic, Boolean algebra, adders, and counters

![[be-otd-06-logic-gates-and-kmap.webp|420]]
*5 V TTL versus 5 V CMOS noise margins and 3-variable Gray-code K-map for $F=C+AB$. Reading pack Fig. 6.*

- Noise margins: $\text{NM}_H=V_{OH}-V_{IH}$, $\text{NM}_L=V_{IL}-V_{OL}$.
- De Morgan: $\overline{A+B}=\overline{A}\cdot\overline{B}$, $\overline{A\cdot B}=\overline{A}+\overline{B}$. XOR: $A\oplus B=\overline{A}B+A\overline{B}$.
- Full adder: $S=A\oplus B\oplus C_{\text{in}}$, $C_{\text{out}}=AB+C_{\text{in}}(A\oplus B)$ (half adder sets $C_{\text{in}}=0$).
- Counters: natural $n$-bit $\text{MOD}=2^n$, max count $2^n-1$, $f_{\text{out}}=f_{\text{clk}}/2^n$. Truncated MOD-$N$: $n=\lceil\log_2 N\rceil$, skipped states $2^n-N$, $f_{\text{out}}=f_{\text{clk}}/N$.

![[be-otd-07-adder-and-counter-timing.webp|420]]
*Full-adder block, 3-bit MOD-8 ripple counter, and falling-edge timing waveforms ($f/2,f/4,f/8$). Reading pack Fig. 7.*

## 3. Worked answers

**1. Op-amp gain, clipping, summer** ($\pm V_{\text{sat}}=\pm10.5\text{ V}$):

- (a) Inv ($R_1=4.7\text{ k}\Omega,R_f=47\text{ k}\Omega,v_{\text{in}}=+0.85\text{ V},A_{OL}=200,000$): $A_v=-47/4.7=-10.00$; $v_{\text{out}}=\boxed{-8.50\text{ V}}$; $\beta=4.7/51.7=0.09091$; error $=\boxed{0.0055\%}$.
- (b) Non-inv ($R_1=5\text{ k}\Omega,R_f=20\text{ k}\Omega,v_{\text{in}}=+2.5\text{ V}$): $A_v=1+20/5=+5.00$; $v_{\text{out,ideal}}=+12.50\text{ V}>10.5\text{ V}\implies\boxed{+10.50\text{ V}}$.
- (c) Summer ($R_f=100\text{ k}\Omega$; branches $1.2/20,-2.0/50,0.5/100\text{ mA}$): $i_f=60-40+5=25.0\ \mu\text{A}$; $v_{\text{out}}=-(100\text{ k}\Omega)(25.0\ \mu\text{A})=\boxed{-2.50\text{ V}}$.

**2. INA, integrator, Schmitt trigger**:

- (a) INA ($R_1=25\text{ k}\Omega,R_{\text{gain}}=10\text{ k}\Omega,R_2=10\text{ k}\Omega,R_3=50\text{ k}\Omega,v_d=12\text{ mV}$): $A_v=(1+50/10)(50/10)=\boxed{30.00}$; $v_{\text{out}}=\boxed{0.360\text{ V}}$.
- (b) Integrator ($R_1=100\text{ k}\Omega,C=0.01\ \mu\text{F},\pm5\text{ V},500\text{ Hz}$ square): $R_1C=1.00\text{ ms}$; slope $=\boxed{-5.00\text{ V/ms}}$; $T/2=1.00\text{ ms}$; $V_{\text{pp}}=\boxed{5.00\text{ V}}$.
- (c) Non-inv Schmitt ($\pm V_{\text{sat}}=\pm12\text{ V},R_1=10\text{ k}\Omega,R_2=40\text{ k}\Omega$): $V_{\text{UTP}}=+(10/40)(12\text{ V})=\boxed{+3.00\text{ V}}$; $V_{\text{LTP}}=\boxed{-3.00\text{ V}}$; $V_H=\boxed{6.00\text{ V}}$.

**3. LM741 limits** ($\text{GBW}=1\text{ MHz},\text{SR}=0.5\text{ V}/\mu\text{s},\text{CMRR}=90\text{ dB},V_{IO}=2\text{ mV},A_{CL}=25,R_1=1\text{ k}\Omega,R_f=24\text{ k}\Omega,V_p=8\text{ V},v_{cm}=2\text{ V}_{\text{rms}}$):

- $f_{3\text{dB}}=10^6/25=\boxed{40.0\text{ kHz}}$; $f_{\max}=0.5\times10^6/(2\pi\cdot8.0)=\boxed{9.95\text{ kHz}}$.
- $\text{CMRR}=10^{4.5}=31,623$; $v_{cm,\text{out}}=(25/31,623)(2.0\text{ V}_{\text{rms}})=\boxed{1.58\text{ mV}_{\text{rms}}}$.
- $V_{\text{out(offset)}}=25(2\text{ mV})=\boxed{50.0\text{ mV}}$; $R_{\text{comp}}=24/25\text{ k}\Omega=\boxed{960,\Omega}$.

**4. SCR DC latch and gate resistor** ($V_S=48\text{ V},V_{\text{on}}=1.2\text{ V},R_L=120,\Omega,I_L=40\text{ mA},I_H=15\text{ mA},V_{G,\text{src}}=12\text{ V},V_{GT}=0.8\text{ V},I_G=50\text{ mA}$):

- $I_A=(48-1.2)/120=\boxed{390\text{ mA}}$; $P_{\text{SCR}}=1.2(0.390)=\boxed{0.468\text{ W}}$; $P_L=(0.390)^2(120)=\boxed{18.25\text{ W}}$.
- $R_{L,\max(\text{latch})}=46.8/0.040=\boxed{1.17\text{ k}\Omega}$; $R_{L,\max(\text{hold})}=46.8/0.015=\boxed{3.12\text{ k}\Omega}$; $R_G=(12-0.8)/0.050=\boxed{224,\Omega}$.

**5. Phase control and UJT** ($220\text{ V}_{\text{rms}},60\text{ Hz},R_L=44,\Omega,\alpha=60^\circ=\pi/3\text{ rad}$):

- $V_m=\sqrt{2}(220)=\boxed{311.13\text{ V}}$; $\theta=180^\circ-60^\circ=\boxed{120^\circ}$; $t_\alpha=(60/360)(1/60)=\boxed{2.78\text{ ms}}$.
- Half-wave: $V_{\text{dc,HW}}=\frac{311.13}{2\pi}(1.5)=\boxed{74.28\text{ V}}$; $V_{\text{rms,HW}}=\boxed{139.53\text{ V}}$; $P_{\text{HW}}=\boxed{442.5\text{ W}}$.
- TRIAC/FW: $V_{\text{rms,TRIAC}}=\boxed{197.33\text{ V}}$; $P_{\text{TRIAC}}=\boxed{884.9\text{ W}}$ ($80.45\%$ of $1100.0\text{ W}$); $V_{\text{dc,FW}}=\boxed{148.55\text{ V}}$.
- UJT ($V_{BB}=20\text{ V},\eta=0.65,V_D=0.7\text{ V},R_E=10\text{ k}\Omega,C=0.22\ \mu\text{F}$): $V_P=\boxed{13.70\text{ V}}$; $T=\boxed{2.31\text{ ms}}$.

**6. K-map and NAND-only** ($F(A,B,C)=\sum m(1,3,5,6,7)$):

- Quad $(1,3,5,7)\to C$; pair $(6,7)\to AB\implies\boxed{F=C+AB}$.
- NAND-only: $\boxed{F=\overline{\overline{C}\cdot\overline{AB}}}$ (3 two-input NAND gates).

**7. Full adder and MOD-60 counter**:

- Full adder $(1,1,1)$: $S=\boxed{1}$, $C_{\text{out}}=\boxed{1}$ ($11_2=3_{10}$).
- 4-bit counter at $16\text{ kHz}$: $\boxed{\text{MOD-16}}$, max count $\boxed{15}$, $f(Q_3)=\boxed{1.00\text{ kHz}}$.
- MOD-60 at $60\text{ Hz}$: $2^5<60\le2^6\implies\boxed{n=6}$, skipped states $\boxed{4}$, reset at $\boxed{111100_2}$ ($60_{10}$), $f_{\text{out}}=\boxed{1.00\text{ Hz}}$.

## 4. Traps

1. **Virtual short on a Schmitt trigger or clipped op-amp:** $v_+=v_-$ holds only under negative feedback inside $\pm V_{\text{sat}}$.
2. **Skipping the rail check:** Ideal outputs beyond $\pm V_{\text{sat}}$ clip at the saturation rail.
3. **Dropping $+1$ in non-inverting gain:** Non-inverting gain is $1+R_f/R_1$, always $\ge+1$.
4. **Using $10\log_{10}$ for CMRR:** Voltage-gain ratios use $20\log_{10}(A_d/A_{cm})$.
5. **Wrong voltage in slew rate:** Use peak $V_p$ (not $V_{\text{pp}}$ or $V_{\text{rms}}$) and $\text{SR}$ in $\text{V/s}$.
6. **Expecting gate removal to turn off an SCR:** A latched SCR ignores the gate until $I_A<I_H$.
7. **Swapping $I_L$ and $I_H$:** Latching current (turn-on) always exceeds holding current (turn-off): $I_L>I_H$.
8. **Mixing $\alpha$ and $\theta$:** $\theta=180^\circ-\alpha$, and standalone $\alpha$ in the RMS radical must be in radians.
9. **Using one SCR for full AC control:** An SCR is unidirectional; full AC control needs a TRIAC (usually driven by a DIAC).
10. **Binary K-map headers:** Always use Gray code ($00,01,11,10$), never binary.
11. **Confusing $S=R=1$ with $J=K=1$:** $S=R=1$ is invalid; $J=K=1$ toggles $Q_{n+1}=\overline{Q}_n$.
12. **Decoding $N-1$ instead of $N$:** Decoding $N-1$ resets a MOD-$N$ counter one count early.
