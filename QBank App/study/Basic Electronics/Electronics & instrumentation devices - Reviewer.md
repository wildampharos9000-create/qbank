---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Basic Electronics
topic: "Electronics & instrumentation devices"
drill: belec-electronics-and-instrumentation
lesson: "Electronics & instrumentation devices"
board-subject: MESL
tags:
  - basic-electronics
  - reviewer
  - mesl
---

# Electronics & instrumentation devices - Reviewer

> [!abstract] What this lesson asks for
> - Quantum numbers, energy bands, doping ($n$-type, $p$-type), and semiconductor temperature behavior.
> - Half-wave and full-wave rectifier DC output, efficiency, PIV, ripple frequency, and Zener regulation.
> - BJT gains ($\alpha,\beta$), CB/CE/CC stages, voltage-divider bias, and DC load line.
> - JFET Shockley current and transconductance, thyristors (SCR, DIAC, TRIAC, UJT), and RC oscillators.
> - Ideal op-amp gains, CMRR in dB, and rail clipping.
> - Base conversions, Boolean/De Morgan simplification, universal gates, and SR vs. JK flip-flops.
> - PMMC shunts, multipliers, Wheatstone bridge null, and CRO Lissajous ratios.
> - Thermocouple EMF, Pt100 RTD, 4-20 mA scaling, and Bourdon-tube steam siphons.

Full treatment and complete derivations: [[Electronics & instrumentation devices]].

## 1. Terms

- **Quantum numbers ($n,l,m_l,m_s$):** $n$ sets shell/energy; $l$ sets orbital angular momentum magnitude; $m_l$ sets orbital direction; $m_s$ sets spin.
- **Extrinsic semiconductor:** Donors (P, As) yield $n$-type (electron majority); acceptors (B, Ga, In) yield $p$-type (hole majority). Both stay electrically neutral.
- **Zener diode:** A $p$-$n$ junction operated in reverse breakdown to clamp load voltage at $V_Z$ while $I_Z\ge 0$.
- **BJT:** Current-controlled device (E, B, C) where $I_B$ governs $I_C$.
- **JFET / MOSFET:** Voltage-controlled device (G, D, S) where $V_{GS}$ shapes channel conductance with negligible gate current.
- **Thyristors:** SCR is a unidirectional latch held ON until $I_A<I_H$; DIAC is a two-terminal bidirectional breakover trigger; TRIAC behaves like two anti-parallel SCRs for AC control; UJT produces negative-resistance trigger pulses.
- **Op-amp:** High-gain differential IC with negative feedback enforcing $v_+=v_-$ and $i_+=i_-=0$.
- **Universal gates:** NAND and NOR alone build any Boolean function.
- **Flip-flop vs. latch:** Latches are level-triggered; flip-flops are edge-triggered. SR forbids $S=R=1$; JK toggles at $J=K=1$.
- **PMMC movement:** Permanent-magnet moving-coil meter for DC only; moving-iron and dynamometer meters read AC.
- **Transducer / transmitter:** A transducer converts a physical quantity to an electrical signal; a transmitter sends it over a standard loop (4-20 mA).
- **Temperature sensors:** Thermocouples use the Seebeck effect; RTDs (Pt100) rise linearly with $T$; NTC thermistors drop sharply with $T$; pyrometers read high temperatures without contact.
- **Bourdon siphon:** A condensate-filled pigtail loop protecting a steam gauge from direct live-steam heat.

## 2. Formulas

![[be-02-diode-vi-and-rectifiers.webp|420]]
*Silicon and germanium diode $V$-$I$ curves with Zener breakdown, and half-wave, full-wave bridge, and filtered waveforms. Based on Theraja Ch. 52, p. 2068 and Ch. 55, p. 2141.*

### Semiconductors, diodes and rectifiers

$$K_{\max}=hf-\phi, \qquad n\cdot p=n_i^2, \qquad I_D=I_S\left(e^{V_D/(\eta V_T)}-1\right)$$

$$V_{\text{dc,HW}}=\frac{V_{Lm}}{\pi}, \qquad V_{\text{dc,FW}}=\frac{2V_{Lm}}{\pi}, \qquad V_{r(\text{pp}),\text{FW}}\approx\frac{I_{\text{dc}}}{2fC}$$

- $h=6.626\times 10^{-34}\text{ J}\cdot\text{s}$, $V_T\approx 26\text{ mV}$ ($300\text{ K}$).
- HW: $V_{\text{rms}}=V_{Lm}/2$, $\gamma=1.21$, $\eta_{\max}=40.6\%$, $\text{PIV}=V_{sm}$, $f_r=f$.
- FW: $V_{\text{rms}}=V_{Lm}/\sqrt{2}$, $\gamma=0.482$, $\eta_{\max}=81.2\%$, $f_r=2f$; $\text{PIV}=2V_{sm}$ (CT) or $V_{sm}$ (bridge).
- $I_{Lm}=(V_{sm}-kV_B)/(R_s+kr_d+R_L)$ with $k=1$ (HW, CT) or $2$ (bridge).
- Zener: $I_{\text{total}}=(V_{\text{in}}-V_Z)/R_s=I_Z+V_Z/R_L$, $P_Z=V_ZI_Z$.

### Transistors, oscillators and op-amps

![[be-03-bjt-characteristics-loadline.webp|420]]
*Common-emitter $I_C$ versus $V_{CE}$ curves with DC load line, cutoff, saturation, and Q-point. Based on Theraja Ch. 58, pp. 2221-2229.*

$$I_E=I_B+I_C, \qquad \alpha=\frac{I_C}{I_E}, \qquad \beta=\frac{I_C}{I_B}=\frac{\alpha}{1-\alpha}$$

$$V_{\text{th}}=V_{CC}\frac{R_2}{R_1+R_2}, \qquad R_{\text{th}}=\frac{R_1R_2}{R_1+R_2}, \qquad I_B=\frac{V_{\text{th}}-V_{BE}}{R_{\text{th}}+(\beta+1)R_E}$$

- Load line: $V_{CE(\text{cutoff})}=V_{CC}$, $I_{C(\text{sat})}=V_{CC}/(R_C+R_E)$. Silicon $V_{BE}\approx 0.7\text{ V}$.

![[be-04-fet-transfer-and-scr-vi.webp|420]]
*N-channel JFET Shockley transfer curve and SCR $V$-$I$ curve showing holding current $I_H$. Based on Theraja Ch. 63, p. 2370 and Ch. 64, p. 2398.*

$$I_D=I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2, \qquad g_{mo}=-\frac{2I_{DSS}}{V_P}, \qquad g_m=g_{mo}\left(1-\frac{V_{GS}}{V_P}\right)$$

- Wien bridge: $f_0=1/(2\pi RC)$; RC phase-shift: $f_0=1/(2\pi RC\sqrt{6})$ ($\text{Hz},\Omega,\text{F}$).

![[be-05-opamp-configurations.webp|420]]
*Core negative-feedback op-amp configurations: inverting, non-inverting, voltage follower, and summing amplifier. Based on Theraja Ch. 68, pp. 2507-2509.*

$$A_{v,\text{inv}}=-\frac{R_f}{R_1}, \qquad A_{v,\text{non-inv}}=1+\frac{R_f}{R_1}, \qquad v_{\text{out,sum}}=-R_f\sum\frac{v_i}{R_i}$$

- Follower: $v_{\text{out}}=v_{\text{in}}$. $\text{CMRR}_{\text{dB}}=20\log_{10}(A_d/A_{cm})$.

### Measuring instruments and plant sensors

![[be-07-pmmc-shunt-multiplier-bridge.webp|420]]
*PMMC shunt and multiplier range extensions, balanced Wheatstone bridge, and CRO Lissajous patterns. Based on Theraja Ch. 10, p. 390 and Ch. 73, p. 2724.*

$$R_{sh}=\frac{I_mR_m}{I-I_m}, \qquad R_{\text{mult}}=\frac{V-V_m}{I_m}, \qquad S_v=\frac{1}{I_m}, \qquad R_x=\frac{P}{Q}S$$

- Lissajous: $f_y/f_x=N_h/N_v$ (horizontal to vertical tangencies).

![[be-08-industrial-sensors-and-bourdon.webp|420]]
*Thermocouple Seebeck circuit, Bourdon-tube gauge with condensate siphon, and 4-20 mA linear scaling curve.*

$$E=S(T_1-T_0), \qquad R_T=R_0[1+\alpha(T-T_0)], \qquad X=X_{\min}+\frac{I-4\text{ mA}}{16\text{ mA}}(X_{\max}-X_{\min})$$

- Pt100: $R_0=100\ \Omega$ at $0,^\circ\text{C}$, $\alpha=0.00385\ /{}^\circ\text{C}$.

## 3. Worked answers

**1. Full-wave bridge rectifier** ($24\text{ V}_{\text{rms}}$, $60\text{ Hz}$, $R_s=0.2\ \Omega$, $V_B=0.7\text{ V}$, $r_d=0.5\ \Omega$, $R_L=100\ \Omega$)

- $V_{sm}=\sqrt{2}(24\text{ V})=\boxed{33.94\text{ V}}$
- $I_{Lm}=(33.941-1.4)\text{ V}/(0.2+1.0+100)\ \Omega=\boxed{321.6\text{ mA}}$
- $I_{\text{dc}}=2(321.55\text{ mA})/\pi=\boxed{204.7\text{ mA}}$, $V_{\text{dc}}=(0.20471\text{ A})(100\ \Omega)=\boxed{20.47\text{ V}}$
- $I_{\text{rms}}=321.55\text{ mA}/\sqrt{2}=\boxed{227.4\text{ mA}}$
- $\eta=\frac{(0.20471)^2(100)}{(0.22737)^2(101.2)}\times 100\%=\boxed{80.10\%}$
- $\text{PIV}=\boxed{33.94\text{ V}}$, $f_r=2(60\text{ Hz})=\boxed{120\text{ Hz}}$

**2. Zener shunt regulator** ($V_Z=12\text{ V}$, $R_L=400\ \Omega$, $R_s=120\ \Omega$, $V_{\text{in}}=18\text{ to }24\text{ V}$)

- $I_L=12\text{ V}/400\ \Omega=\boxed{30.0\text{ mA}}$
- $I_{Z,\min}=(18-12)\text{ V}/120\ \Omega-30.0\text{ mA}=\boxed{20.0\text{ mA}}$, $P_{Z,\min}=(12\text{ V})(0.020\text{ A})=\boxed{240\text{ mW}}$
- $I_{Z,\max}=(24-12)\text{ V}/120\ \Omega-30.0\text{ mA}=\boxed{70.0\text{ mA}}$, $P_{Z,\max}=(12\text{ V})(0.070\text{ A})=\boxed{840\text{ mW}}$
- $R_{L,\min}=12\text{ V}/0.050\text{ A}=\boxed{240\ \Omega}$

**3. BJT voltage-divider bias** ($\beta=100$, $V_{BE}=0.7\text{ V}$, $V_{CC}=16\text{ V}$, $R_1=62\text{ k}\Omega$, $R_2=9.1\text{ k}\Omega$, $R_C=3.9\text{ k}\Omega$, $R_E=680\ \Omega$)

- $V_{\text{th}}=(16\text{ V})(9.1/71.1)=2.048\text{ V}$, $R_{\text{th}}=(62)(9.1)/71.1=7.935\text{ k}\Omega$
- $I_B=(2.0478-0.7)\text{ V}/[7935.3+101(680)]\ \Omega=\boxed{17.6\ \mu\text{A}}$
- $I_C=100(17.59\ \mu\text{A})=\boxed{1.76\text{ mA}}$, $I_E=101(17.59\ \mu\text{A})=\boxed{1.78\text{ mA}}$
- $V_{CE}=16-(1.759)(3.9)-(1.777)(0.68)=\boxed{7.93\text{ V}}$
- $V_{CE(\text{cutoff})}=\boxed{16.0\text{ V}}$, $I_{C(\text{sat})}=16\text{ V}/4.58\text{ k}\Omega=\boxed{3.49\text{ mA}}$

**4. JFET Shockley** ($I_{DSS}=8.7\text{ mA}$, $V_P=-3\text{ V}$, $V_{GS}=-1\text{ V}$)

- $u=1-(-1/-3)=2/3$, $I_D=(8.7\text{ mA})(2/3)^2=\boxed{3.87\text{ mA}}$
- $g_{mo}=-2(8.7\text{ mA})/(-3\text{ V})=\boxed{5.80\text{ mS}}$, $g_m=(5.80\text{ mS})(2/3)=\boxed{3.87\text{ mS}}$

**5. Op-amp circuits and CMRR**

- (a) Inverting ($R_1=1\text{ k}\Omega,R_f=1\text{ M}\Omega$): $A_v=\boxed{-1000}$, $R_{\text{in}}=\boxed{1\text{ k}\Omega}$
- (b) Summing ($R_f=1\text{ M}\Omega$, $R_{1,2,3}=250,500,1000\text{ k}\Omega$, $v_{1,2,3}=-3,+3,+2\text{ V}$): $v_{\text{out}}=-[4(-3)+2(3)+1(2)]\text{ V}=\boxed{+4.0\text{ V}}$
- (c) Non-inverting ($R_1=2\text{ k}\Omega,R_f=18\text{ k}\Omega,v_{\text{in}}=0.5\text{ V}$): $v_{\text{out}}=(1+9)(0.5\text{ V})=\boxed{5.0\text{ V}}$
- (d) CMRR ($A_d=10,000,A_{cm}=0.2$): $\text{CMRR}=\boxed{50,000}$, $\text{CMRR}_{\text{dB}}=20\log_{10}(50,000)=\boxed{93.98\text{ dB}}$

**6. Number-base conversion and Boolean simplification**

- $213_{10}$ divided by 2 (remainders bottom to top): $\boxed{11010101_2}$
- Octal $(011)(010)(101)_2=\boxed{325_8}$; Hex $(1101)(0101)_2=\boxed{\text{D}5_{16}}$
- $F=\overline{A+B}+\overline{A}B=\overline{A}\cdot\overline{B}+\overline{A}B=\overline{A}(\overline{B}+B)=\boxed{\overline{A}}$

**7. PMMC shunt, multiplier and Wheatstone bridge** ($V_m=50\text{ mV},I_m=10\text{ mA},I=10\text{ A},V=250\text{ V}$; $P=100\ \Omega,Q=1000\ \Omega,S=452\ \Omega$)

- $R_m=0.050\text{ V}/0.010\text{ A}=\boxed{5.0\ \Omega}$
- $R_{sh}=(0.010\text{ A})(5.0\ \Omega)/9.99\text{ A}=\boxed{5.01\text{ m}\Omega}$[^1]
- $R_{\text{mult}}=(250-0.050)\text{ V}/0.010\text{ A}=\boxed{24.995\text{ k}\Omega}$, $S_v=\boxed{100\ \Omega/\text{V}}$
- $R_x=(100/1000)(452\ \Omega)=\boxed{45.2\ \Omega}$

**8. Thermocouple, Pt100 RTD and 4-20 mA scaling**

- Type K ($S=41\ \mu\text{V}/{}^\circ\text{C}$, $425-25,^\circ\text{C}$): $E=(41\times 10^{-6})(400)\text{ V}=\boxed{16.40\text{ mV}}$
- Pt100 ($R_T=157.75\ \Omega$): $T=[(157.75/100)-1]/0.00385=\boxed{150.0,^\circ\text{C}}$
- 4-20 mA ($0\text{ to }300,^\circ\text{C},I=12.8\text{ mA}$): $T=[(12.8-4.0)/16.0](http://300,^\circ\text{C})=\boxed{165.0,^\circ\text{C}}$

## 4. Traps

- **Quantum numbers:** $l$ sets orbital angular momentum magnitude; $m_l$ sets direction.
- **Temperature coefficient:** Intrinsic semiconductors and NTC thermistors have a negative temperature coefficient, opposite to metals.
- **Doped silicon charge:** Both $n$-type and $p$-type silicon are electrically neutral.
- **Rectifier RMS and PIV:** Multiply $V_{\text{rms}}$ by $\sqrt{2}$ before using $V_{\text{dc}}=2V_m/\pi$. Center-tap PIV is $2V_{sm}$; bridge PIV is $V_{sm}$.
- **Zener bias:** Operate in reverse bias; forward bias makes it act like a $0.7\text{ V}$ diode.
- **BJT vs. FET:** BJT is current-controlled ($I_B$); FET is voltage-controlled ($V_{GS}$).
- **Phase shift:** Only CE BJT and inverting op-amp stages invert by $180^\circ$.
- **CMRR dB:** Use $20\log_{10}(A_d/A_{cm})$, not $10\log_{10}$.
- **SR vs. JK:** $S=R=1$ is forbidden; $J=K=1$ toggles.
- **PMMC on AC:** PMMC reads DC only; use moving-iron or rectifier meters for AC.
- **Shunt / multiplier:** Ammeter shunt is parallel (divide by $I-I_m$); voltmeter multiplier is series.
- **4-20 mA span:** Divide by $16\text{ mA}$ ($20-4$), never $20\text{ mA}$.
- **Steam gauge siphon:** Always place a condensate-filled siphon loop before a Bourdon gauge on steam lines.

[^1]: Theraja Vol. I, Example 10.10, p. 391 prints $0.0005\ \Omega$ (off by a factor of 10). Exact value is $0.05/9.99=0.005005\ \Omega$ ($5.01\text{ m}\Omega$).
