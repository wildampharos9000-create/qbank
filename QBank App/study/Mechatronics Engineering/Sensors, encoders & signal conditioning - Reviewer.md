---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Sensors, encoders & signal conditioning"
drill: mech-sensors-encoders-and-signal
board-subject: MD
tags:
  - mechatronics-engineering
  - sensors-encoders-signal-conditioning
  - reviewer
---

# Sensors, encoders & signal conditioning - Reviewer

> [!abstract] What this lesson asks for
> - Static errors (sensitivity, RSS uncertainty) and first-order lag or settling time.
> - Incremental encoders ($4\times$ resolution, pulse/edge rates, M- vs T-method error) and Gray-code decoding.
> - Bending-beam strain gauges, bridge output ($\text{mV/V}$), and quarter-bridge nonlinearity.
> - Inductive proximity factors, compensated ultrasonic ToF, and 2D vision lens sizing.
> - Instrumentation amplifiers, CMRR error, Butterworth anti-aliasing order, and 4-20 mA loops.
> - Aliasing, ADC step size, quantization noise, SQNR, ENOB, and code scaling.

Full treatment, derivations and every worked step: [[Sensors, encoders & signal conditioning]].

## 1. Terms

- **Static sensitivity ($K$):** Calibration-curve slope ($\Delta y/\Delta x$); constant when linear, local ($dy/dx$) when nonlinear.
- **Range, span, nonlinearity, hysteresis, deadband:** Range sets limits; span (FS) is their difference. Nonlinearity is max deviation from best-fit line, hysteresis is upscale-vs-downscale gap, deadband is zero-response input zone.
- **Time constant ($\tau$) and flat passband:** First-order sensors hit $63.2\%$ at $1\tau$, $95\%$ at $3\tau$, $98.2\%$ at $4\tau$. Lightly damped second-order sensors stay flat below $0.2,f_n$.
- **Incremental quadrature encoder:** Channels A and B shifted $90^\circ$ give direction and $1\times/2\times/4\times$ decoding; index Z marks home once/rev. RS-422 differential lines reject noise.
- **Absolute encoder and Gray code:** Unique word per sector survives power loss. Gray code flips one bit between adjacent sectors to prevent glitch readings.
- **Velocity methods:** M-method counts edges per fixed window (high speed); T-method counts clock ticks between edges (creep speed); M/T combines both.
- **Resolver and LVDT:** Rugged AC inductive sensors: resolvers read rotary angle (sine/cosine windings), LVDTs read linear stroke.
- **Strain gauge and Wheatstone bridge:** Converts strain to $\Delta R/R$; half/full bridges boost gain and cancel thermal drift when gauges share temperature.
- **Proximity switches:** Inductive senses metals (steel $1.0$, stainless $\approx0.7$, aluminum $\approx0.4$); capacitive senses any material; Hall senses magnets; photoelectric uses light; ultrasonic uses sound ToF.
- **Instrumentation amplifier (In-Amp):** Three-op-amp differential stage with high input impedance, single resistor $R_G$, and high CMRR.
- **Anti-aliasing filter and 4-20 mA loop:** Analog low-pass filter *before* the ADC blocks $>f_s/2$. A 4-20 mA loop resists wire drop; $0\ \text{mA}$ flags a broken wire.
- **ADC types:** SAR (medium-high speed, 12-18 bit), sigma-delta (slow, 16-24 bit, load cells/temp), dual-slope (slow, rejects 50/60 Hz hum), flash (fastest, 6-8 bit).

## 2. Formulas

### Static and dynamic sensor performance

![[sensors-cond-01-static-dynamic.webp|420]]
*Static calibration errors and second-order dynamic flat passband. Bolton Ch. 2; Doebelin & Manik Ch. 3.*

$$K=\frac{\Delta y}{\Delta x}, \quad e_{\text{RSS}}=\sqrt{\sum e_i^2}, \quad e_{\text{wc}}=\sum|e_i|, \quad t_p=-\tau\ln(1-p)$$

$$T(t)=T_0+(T_\infty-T_0)(1-e^{-t/\tau}), \quad |G(j\omega)|=\frac{1}{\sqrt{(1-r^2)^2+(2\zeta r)^2}}$$

$e_i$ in same unit or $\%,\text{FS}$; $\tau$ ($\text{s}$); $p\in(0,1)$; $r=f/f_n$; $\zeta$ damping ratio.

### Encoders, strain gauges, proximity, and vision

![[sensors-cond-02-encoders-quadrature.webp|420]]
*Quadrature channels A, B, Z ($4\times$) and 4-bit Gray-code disk. Bolton Ch. 2; Cetinkunt Ch. 5.*

$$\text{CPR}=4,\text{PPR}, \quad \Delta\theta=\frac{360^\circ}{\text{CPR}}, \quad f_{\text{ch}}=\frac{\text{PPR}\cdot N}{60}, \quad f_{\text{edge}}=4f_{\text{ch}}, \quad \Delta N_M=\frac{60}{\text{CPR}\cdot T_s}$$

- T-method relative error: $\approx1/(f_{\text{clk}}T_{\text{edge}})$.
- Gray-binary: $g_i=b_{i+1}\oplus b_i$; $b_i=b_{i+1}\oplus g_i$ (MSB unchanged).

![[sensors-cond-03-wheatstone-strain.webp|420]]
*Cantilever full-bridge load cell and bridge sensitivity curves. Alciatore & Histand Ch. 9; Bolton Ch. 3.*

$$GF=\frac{\Delta R/R}{\varepsilon}=1+2\nu+\frac{\Delta\rho/\rho}{\varepsilon}, \quad V_{\text{out}}=\frac{k}{4}V_{\text{ex}},GF,\varepsilon, \quad V_{\text{out,q}}=\frac{V_{\text{ex}},GF,\varepsilon}{4+2,GF,\varepsilon}$$

- $GF\approx2.0$ (foil); $k=1$ (quarter), $2$ (half), $4$ (full); rated output $\text{mV/V}=1000,V_{\text{out}}/V_{\text{ex}}$; cantilever $\sigma=6FL/(bh^2)$, $\varepsilon=\sigma/E$.

![[sensors-cond-04-proximity-vision.webp|420]]
*Inductive material factors and 2D pinhole vision geometry. Bolton Ch. 2; Cetinkunt Ch. 5.*

$$d=\frac{c,\Delta t}{2}, \quad c\approx331.3+0.606,T, \quad f=\frac{Z,W_s}{\text{FOV}}, \quad \Delta x_{\text{px}}=\frac{\text{FOV}}{N_{\text{px}}}$$

- $T$ (${}^\circ\text{C}$); $c$ ($\text{m/s}$); $f,Z,W_s,\text{FOV}$ ($\text{mm}$).

### Signal conditioning, filtering, and ADC sampling

![[sensors-cond-05-inamp-filter.webp|420]]
*Three-op-amp In-Amp and Butterworth roll-off ($n=1,2,4$). Bolton Ch. 3; Alciatore & Histand Ch. 5, 8.*

$$G=\left(1+\frac{2R_1}{R_G}\right)\frac{R_3}{R_2}, \quad \text{CMRR}_{\text{dB}}=20\log_{10}!\left(\frac{A_d}{A_{\text{cm}}}\right), \quad V_{\text{err,cm}}=\frac{G}{10^{\text{CMRR}_{\text{dB}}/20}}V_{\text{cm}}$$

$$|H(f)|=\frac{1}{\sqrt{1+(f/f_c)^{2n}}}, \quad f_c=\frac{1}{2\pi RC}, \quad x=x_{\min}+\frac{I-4}{16}(x_{\max}-x_{\min})$$

- Butterworth order ($\frac{1}{2}\text{LSB}$, $A_{\text{req}}=2^{n_{\text{bits}}+1}$): $n=\lceil\ln(A_{\text{req}}^2-1)/(2\ln(f_{\text{stop}}/f_c))\rceil$.
- Loop compliance: $V_{\text{supply}}\ge V_{\text{tx,min}}+0.020(R_w+R_s)$.

![[sensors-cond-06-aliasing-adc.webp|420]]
*Aliasing of $175\ \text{Hz}$ at $f_s=100\ \text{Hz}$ and 3-bit quantization staircase. Alciatore & Histand Ch. 8; Bolton Ch. 3.*

$$f_{\text{alias}}=|f_{\text{sig}}-kf_s|;\bigl(k=\operatorname{round}(f_{\text{sig}}/f_s)\bigr), \quad \Delta V=\frac{V_{\text{ref}}}{2^n}, \quad e_{q,\text{rms}}=\frac{\Delta V}{\sqrt{12}}$$

$$\text{SQNR}_{\text{dB}}=6.02n+1.76, \quad \text{ENOB}=\frac{\text{SINAD}_{\text{dB}}-1.76}{6.02}, \quad \Delta n=\frac{1}{2}\log_2(\text{OSR})$$

## 3. Worked answers

**1. Static RSS and RTD lag** ($0\text{–}10\text{ MPa}$, nl $0.25\%$, hys $0.15\%$, rep $0.10\%$, drift $0.015\%/{}^\circ\text{C}$, $\Delta T=20^\circ\text{C}$; $\tau=4.0\text{ s}$, $25\to125^\circ\text{C}$):

- $e_{\text{nl}}=0.0250$, $e_{\text{hys}}=0.0150$, $e_{\text{rep}}=0.0100$, $e_{\text{th}}=0.00015(10.0)(20)=0.0300\text{ MPa}$
- $e_{\text{RSS}}=\sqrt{0.0250^2+0.0150^2+0.0100^2+0.0300^2}=\boxed{\pm0.0430\text{ MPa},(0.430\%,\text{FS})}$; $e_{\text{wc}}=\boxed{\pm0.0800\text{ MPa}}$
- $T(6.0\text{ s})=25+100(1-e^{-6/4})=\boxed{102.69^\circ\text{C}}$; $t_{98}=-4.0\ln(0.02)=\boxed{15.65\text{ s}}$

**2. Incremental encoder** ($1024\text{ PPR}$, $4\times$, $3000\text{ rpm}$, creep $15\text{ rpm}$, $T_s=10\text{ ms}$, $f_{\text{clk}}=10\text{ MHz}$):

- $\text{CPR}=4(1024)=4096$; $\Delta\theta=360^\circ/4096=\boxed{0.08789^\circ,(5.273\text{ arcmin})}$
- $f_{\text{ch}}=1024(3000)/60=\boxed{51.20\text{ kHz}}$; $f_{\text{edge}}=4(51.20)=\boxed{204.80\text{ kHz}}$
- $\Delta N_M=60/(4096\times0.010)=1.4648\text{ rpm}\implies\text{err}_M=\boxed{9.77\%}$
- $T_{\text{edge}}=60/(4096\times15)=976.56,\mu\text{s}$; $m=9765.6$; $\text{err}_T=1/9765.6=\boxed{0.0102\%}$

**3. 12-bit Gray encoder** (`101101001101`):

- $N_{\text{pos}}=2^{12}=4096$; $\Delta\theta=360^\circ/4096=\boxed{0.08789^\circ}$
- Binary: `110110001001`$_2=3465$; $\theta=3465(360^\circ/4096)=\boxed{304.541^\circ}$

**4. Full-bridge load cell** ($E=70\text{ GPa}$, $b=25\text{ mm}$, $h=10\text{ mm}$, $L=120\text{ mm}$, $F=250\text{ N}$, $GF=2.05$, $V_{\text{ex}}=10\text{ V}$):

- $M=250(0.120)=30.00\text{ N}\cdot\text{m}$; $I=(0.025)(0.010)^3/12=2.0833\times10^{-9}\text{ m}^4$
- $\sigma=30.00(0.005)/I=\boxed{72.00\text{ MPa}}$; $\varepsilon=72/70000=\boxed{1028.6,\mu\varepsilon}$
- $V_{\text{out,full}}=10.0(2.05)(1.0286\times10^{-3})=\boxed{21.09\text{ mV}}$ ($\boxed{2.109\text{ mV/V}}$)
- Quarter-bridge: $V_{\text{lin}}=5.2714\text{ mV}$, $V_{\text{exact}}=21.086/(4+2(2.05)(1.0286\times10^{-3}))=5.2659\text{ mV}$; error $=\boxed{0.105\%}$

**5. Ultrasonic ToF and 2D vision** ($\Delta t=4.20\text{ ms}$, $30^\circ\text{C}$ vs $20^\circ\text{C}$; $\text{FOV}=120\text{ mm}$, $Z=450\text{ mm}$, $W_s=7.04\text{ mm}$, $N_{\text{px}}=1920$):

- $c(30)=349.48\text{ m/s}$, $c(20)=343.42\text{ m/s}$
- $d_{\text{true}}=349.48(0.00420)/2=\boxed{733.91\text{ mm}}$; $d_{\text{uncomp}}=721.18\text{ mm}$; error $=\boxed{12.73\text{ mm},(1.73\%)}$
- $f=450(7.04)/120=\boxed{26.40\text{ mm}}$ (use $25\text{ mm}$ lens); $\Delta x_{\text{px}}=120/1920=\boxed{62.50,\mu\text{m/px}}$ ($0.25\text{ mm}=\boxed{4.0\text{ px}}$)

**6. In-Amp and 4-20 mA loop** ($V_{\text{in}}=20\text{ mV}$, $V_{\text{out}}=4\text{ V}$, $R_1=25\text{ k}\Omega$, $\text{CMRR}=100\text{ dB}$, $V_{\text{cm}}=5\text{ V}$; $0\text{–}10\text{ MPa}$, $V_s=24\text{ V}$, $V_{\text{tx,min}}=12\text{ V}$, $R_s=250,\Omega$, $I=13.6\text{ mA}$):

- $G=4.0/0.020=200$; $R_G=2(25000)/(200-1)=\boxed{251.26,\Omega}$
- $V_{\text{err,cm}}=(200/10^5)(5.0)=\boxed{10.0\text{ mV},(0.250\%,\text{FS})}$
- $R_{\text{wire,max}}=(24-12)/0.020-250=\boxed{350.0,\Omega}$
- $P=\frac{13.6-4.0}{16.0}(10.0)=\boxed{6.00\text{ MPa}}$; $V_{\text{shunt}}=0.0136(250)=\boxed{3.40\text{ V}}$

**7. Butterworth AAF** ($f_{\text{sig}}=50\text{ Hz}$, $f_s=1200\text{ Hz}$, $f_c=100\text{ Hz}$, 12-bit, $C=10\text{ nF}$):

- $f_{\text{stop}}=1200-50=1150\text{ Hz}$; $A_{\text{req}}=20\log_{10}(2^{13})=78.27\text{ dB}$
- $n\ge\ln(2^{26}-1)/(2\ln11.5)=3.69\implies\boxed{n=4}$
- $|H(1150)|=5.718\times10^{-5},(\boxed{84.86\text{ dB}})$; $|H(50)|=0.99805,(\boxed{0.195\%\text{ droop}})$
- $R=1/(2\pi(100)(10\times10^{-9}))=\boxed{159.15\text{ k}\Omega}$

**8. Aliasing and 14-bit ADC** ($f_{\text{vib}}=175\text{ Hz}$, $f_s=100\text{ Hz}$, $V_{\text{ref}}=5\text{ V}$, $0\text{–}250\text{ N}$, $\text{SINAD}=74\text{ dB}$, code `11469`):

- $k=\operatorname{round}(175/100)=2$; $f_{\text{alias}}=|175-2(100)|=\boxed{25.0\text{ Hz}}$
- $\Delta V=5.0/2^{14}=\boxed{305.18,\mu\text{V}}$; $e_{q,\text{rms}}=305.18/\sqrt{12}=\boxed{88.10,\mu\text{V}}$
- $\text{SQNR}=6.02(14)+1.76=\boxed{86.04\text{ dB}}$; $\text{ENOB}=(74.0-1.76)/6.02=\boxed{12.00\text{ bits}}$
- $V_{\text{ADC}}=11469(305.18\times10^{-6})=\boxed{3.5001\text{ V}}$; $F=\boxed{175.00\text{ N}}$; $\Delta F_{\text{LSB}}=250/16384=\boxed{0.0153\text{ N/LSB}}$

## 4. Traps

- **Treating $\%,\text{FS}$ as percent of reading:** Fixed across full scale, so $\pm0.5\%,\text{FS}$ becomes $\pm5\%$ error at $10\%$ load.
- **Exceeding accelerometer passband:** Above $0.2,f_n$, piezo resonance distorts readings regardless of sample rate.
- **Confusing PPR with CPR:** Confirm whether the problem gives per-channel pulses ($\text{PPR}$) or $4\times$ counts ($\text{CPR}=4,\text{PPR}$).
- **M-method at creep speed:** Fixed-window counting explodes in relative error at low RPM; use T- or M/T-method.
- **XORing adjacent Gray bits:** Use the *previous binary bit* with the current Gray bit ($b_i=b_{i+1}\oplus g_i$).
- **Dropping microstrain ($10^{-6}$):** Using $\varepsilon=1000$ instead of $10^{-3}$ inflates voltage by $10^6$.
- **Aluminum on inductive switches:** Apply the material factor ($\approx0.40$), not the mild-steel range.
- **Uncompensated ultrasonic ToF:** Sound shifts $0.606\text{ m/s}$ per ${}^\circ\text{C}$, causing $\approx2\%$ error over $10^\circ\text{C}$.
- **Dividing by 20 instead of 16 in 4-20 mA:** Subtract $4\text{ mA}$ first, then divide by span $16\text{ mA}$.
- **Digital anti-aliasing:** Aliasing locks permanently upon sampling; filter in analog hardware *before* the ADC.
- **Grounding shields at both ends:** Dual grounding forms a 50/60 Hz ground loop; terminate at controller end only.
- **Equating nominal bits to usable bits:** Real noise caps precision at $\text{ENOB}$, usually 1 to 2 bits lower.
