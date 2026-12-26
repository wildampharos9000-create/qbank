---
type: drill-set
generated: drill_to_md
drill: mech-sensors-encoders-and-signal
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechatronics Engineering
semester: 4th Year - 1st Semester
topic: "Sensors, encoders & signal conditioning"
companion: "[[Sensors, encoders & signal conditioning - Reviewer]]"
tags:
  - drill
---
# Sensors, encoders & signal conditioning - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Sensors, encoders & signal conditioning - Reviewer]].

## Formulas from memory

> [!question]- SENF1. Static sensitivity $K$, root-sum-square (RSS) combined error $e_{\text{RSS}}$, and worst-case error $e_{\text{wc}}$
> $$K = \frac{\Delta y}{\Delta x}, \qquad e_{\text{RSS}} = \sqrt{e_1^2 + e_2^2 + \dots + e_m^2}, \qquad e_{\text{wc}} = \sum_{i=1}^{m} |e_i|$$ with all $e_i$ in the same engineering unit or $\%\,\text{FS}$.

> [!question]- SENF2. First-order sensor step response $T(t)$ and settling time $t_p$ to reach fraction $p$ of the step
> $$T(t) = T_0 + (T_\infty - T_0)\left(1 - e^{-t/\tau}\right), \qquad t_p = -\tau\ln(1 - p)$$ with time constant $\tau$ in s and $p \in (0, 1)$ ($63.2\%$ at $1\tau$, $95.0\%$ at $3\tau$, $99.3\%$ at $5\tau$).

> [!question]- SENF3. Second-order sensor sinusoidal magnitude ratio $|G(j\omega)|$ and flat passband rule for lightly damped accelerometers
> $$|G(j\omega)| = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad r = \frac{f}{f_n}$$ Keep lightly damped piezoelectric accelerometers at $f \le 0.2\,f_n$ (under $4.2\%$ amplitude distortion); oil-damped/MEMS units near $\zeta \approx 0.65\text{ to }0.70$ stay flat to roughly $0.5\,f_n$.

> [!question]- SENF4. Incremental quadrature encoder ($4\times$) counts per revolution, angular resolution $\Delta\theta$, channel frequency $f_{\text{ch}}$, and edge rate $f_{\text{edge}}$
> $$\text{CPR} = 4\,\text{PPR}, \qquad \Delta\theta = \frac{360^\circ}{\text{CPR}}, \qquad f_{\text{ch}} = \frac{\text{PPR}\cdot N}{60}, \qquad f_{\text{edge}} = 4\,f_{\text{ch}}$$ with shaft speed $N$ in rpm and frequencies in Hz (edges/s).

> [!question]- SENF5. Encoder digital velocity estimation: M-method speed $N_M$ and quantization error $\Delta N_M$, plus T-method relative error
> $$N_M = \frac{60\,M}{\text{CPR}\cdot T_s}, \qquad \Delta N_M = \frac{60}{\text{CPR}\cdot T_s}, \qquad \text{Relative error}_T \approx \frac{1}{m} = \frac{1}{f_{\text{clk}}\,T_{\text{edge}}}$$ with $T_s$ in s, $f_{\text{clk}}$ in Hz, and $T_{\text{edge}} = 60/(\text{CPR}\cdot N)$ in s.

> [!question]- SENF6. Absolute encoder angular resolution $\Delta\theta$ and bitwise Binary-to-Gray and Gray-to-Binary conversion rules
> $$\Delta\theta = \frac{360^\circ}{2^n}, \qquad g_i = b_{i+1} \oplus b_i \text{ (Bin to Gray)}, \qquad b_i = b_{i+1} \oplus g_i \text{ (Gray to Bin)}$$ with MSB unchanged ($b_{n-1} = g_{n-1}$) and $i = n-2$ down to $0$.

> [!question]- SENF7. Strain-gauge factor $GF$, linearized Wheatstone bridge output $V_{\text{out}}$, and exact quarter-bridge output $V_{\text{out,q}}$
> $$GF = \frac{\Delta R / R}{\varepsilon} = 1 + 2\nu + \frac{\Delta\rho / \rho}{\varepsilon}, \qquad V_{\text{out}} = \frac{k}{4}\,V_{\text{ex}}\,GF\,\varepsilon, \qquad V_{\text{out,q}} = \frac{V_{\text{ex}}\,GF\,\varepsilon}{4 + 2\,GF\,\varepsilon}$$ with $k = 1$ (quarter), $2$ (bending half), or $4$ (bending full), and rated output $\text{mV/V} = 1000\,V_{\text{out}}/V_{\text{ex}}$.

> [!question]- SENF8. Ultrasonic time-of-flight distance $d$ with dry-air sound speed $c(T)$, and 2D machine-vision pinhole focal length $f$ and pixel resolution $\Delta x_{\text{px}}$
> $$d = \frac{c\,\Delta t}{2}, \quad c \approx 331.3 + 0.606\,T\text{ m/s}; \qquad f = \frac{Z\,W_s}{\text{FOV}}, \quad \Delta x_{\text{px}} = \frac{\text{FOV}}{N_{\text{px}}}$$ with $T$ in ${}^\circ\text{C}$, $\Delta t$ in s, and $f, Z, W_s, \text{FOV}$ in mm.

> [!question]- SENF9. Three-op-amp instrumentation amplifier gain $G$, $\text{CMRR}_{\text{dB}}$, and common-mode output error $V_{\text{err,cm}}$
> $$G = \left(1 + \frac{2R_1}{R_G}\right)\frac{R_3}{R_2}, \qquad \text{CMRR}_{\text{dB}} = 20\log_{10}\left(\frac{A_d}{A_{\text{cm}}}\right), \qquad V_{\text{err,cm}} = \frac{G}{\text{CMRR}}\,V_{\text{cm}}$$ When $R_3 = R_2$, $R_G = 2R_1/(G - 1)$ and $\text{CMRR} = 10^{\text{CMRR}_{\text{dB}}/20}$.

> [!question]- SENF10. $n$-th order Butterworth anti-aliasing filter magnitude $|H(f)|$, stopband roll-off, and equal-component Sallen-Key cutoff $f_c$
> $$|H(f)| = \frac{1}{\sqrt{1 + (f/f_c)^{2n}}}, \qquad f_c = \frac{1}{2\pi R C}$$ Stopband roll-off is $-20n\text{ dB/decade}$, and $\frac{1}{2}\,\text{LSB}$ suppression at $f_{\text{stop}} = f_s - f_{\text{sig}}$ requires $|H(f_{\text{stop}})| \le 1/2^{n_{\text{bits}} + 1}$.

> [!question]- SENF11. Industrial 4-20 mA current-loop linear engineering scaling and loop compliance voltage inequality
> $$x = x_{\min} + \frac{I - 4}{16}(x_{\max} - x_{\min}), \qquad V_{\text{supply}} \ge V_{\text{tx,min}} + I_{\max}(R_{\text{wire}} + R_{\text{shunt}})$$ Use $I$ in mA for scaling and $I_{\max} = 0.020\text{ A}$ in Ohm's law.

> [!question]- SENF12. Aliasing frequency folding $f_{\text{alias}}$, ADC LSB step $\Delta V$, RMS quantization noise $e_{q,\text{rms}}$, ideal $\text{SQNR}_{\text{dB}}$, $\text{ENOB}$, and oversampling gain $\Delta n$
> $$f_{\text{alias}} = |f_{\text{sig}} - k f_s|, \quad \Delta V = \frac{V_{\text{ref}}}{2^n}, \quad e_{q,\text{rms}} = \frac{\Delta V}{\sqrt{12}}$$ $$\text{SQNR}_{\text{dB}} = 6.02n + 1.76, \quad \text{ENOB} = \frac{\text{SINAD}_{\text{dB}} - 1.76}{6.02}, \quad \Delta n = \frac{1}{2}\log_2(\text{OSR})$$


## Problems with fresh numbers

### SENP1

A hydraulic pressure transducer rated for $0\text{ to }15.0\text{ MPa}$ has datasheet errors of $\pm 0.20\%\text{ FS}$ nonlinearity, $\pm 0.15\%\text{ FS}$ hysteresis, $\pm 0.15\%\text{ FS}$ repeatability, and $\pm 0.020\%\text{ FS}/{}^\circ\text{C}$ thermal drift. It is calibrated at $20\,{}^\circ\text{C}$ and operates in oil at $40\,{}^\circ\text{C}$. A sheathed RTD in the same manifold has first-order time constant $\tau = 4.5\text{ s}$ and experiences a step from $20\,{}^\circ\text{C}$ to $155\,{}^\circ\text{C}$.

> [!question]- Part 1. Find the combined RSS accuracy $e_{\text{RSS}}$ and worst-case error $e_{\text{wc}}$ in MPa.
> **Hint**
>
> Convert each $\%\text{ FS}$ to MPa (multiplying thermal drift by $\Delta T = 20\,{}^\circ\text{C}$), then use $e_{\text{RSS}} = \sqrt{\sum e_i^2}$ and $e_{\text{wc}} = \sum |e_i|$.
>
> **Work**
>
> $e_{\text{nl}} = 0.0300$, $e_{\text{hys}} = 0.0225$, $e_{\text{rep}} = 0.0225$, $e_{\text{th}} = 0.0600\text{ MPa}$; $e_{\text{RSS}} = 0.0742\text{ MPa}$, $e_{\text{wc}} = 0.1350\text{ MPa}$.
>
> **Answer:** $e_RSS = 0.07425$ MPa; $e_wc = 0.1350$ MPa

> [!question]- Part 2. Find the indicated RTD temperature at $t = 12.0\text{ s}$ and the time $t_p$ required to reach $99\%$ of the step.
> **Hint**
>
> $T(t) = T_0 + (T_\infty - T_0)(1 - e^{-t/\tau})$ and $t_p = -\tau\ln(1 - p)$.
>
> **Work**
>
> $T(12.0) = 20 + (155 - 20)(1 - e^{-12.0/4.5}) = 145.62\,{}^\circ\text{C}$; $t_p = -(4.5)\ln(1 - 99/100) = 20.72\text{ s}$.
>
> **Answer:** $T(t) = 145.62$ degC; $t_p = 20.72$ s

### SENP2

A servomotor carries a $2000\text{ PPR}$ incremental optical encoder decoded in $4\times$ quadrature mode. Maximum shaft speed is $1500\text{ rpm}$. At a slow creep speed of $30\text{ rpm}$, velocity is estimated either by the M-method ($T_s = 5\text{ ms}$) or by the T-method over one quadrature edge interval using a $10\text{ MHz}$ timer clock.

> [!question]- Part 1. Find the $4\times$ angular resolution $\Delta\theta$ in deg/count and the maximum $4\times$ edge rate $f_{\text{edge}}$ in kHz.
> **Hint**
>
> $\text{CPR} = 4\,\text{PPR}$, $\Delta\theta = 360^\circ/\text{CPR}$, and $f_{\text{edge}} = 4\,\text{PPR}\cdot N_{\max}/60$.
>
> **Work**
>
> $\text{CPR} = 8000$, $\Delta\theta = 360/8000 = 0.04500^\circ/\text{count}$; $f_{\text{ch}} = 50.00\text{ kHz}$, $f_{\text{edge}} = 200.00\text{ kHz}$.
>
> **Answer:** $dtheta = 0.04500$ deg/count; $f_edge = 200.00$ kHz

> [!question]- Part 2. At $30\text{ rpm}$, find the relative quantization error of the M-method and of the T-method in percent.
> **Hint**
>
> $\Delta N_M = 60/(\text{CPR}\cdot T_s)$, $\text{err}_M = (\Delta N_M/N)\times 100\%$; $m = f_{\text{clk}}/f_{\text{edge,low}}$, $\text{err}_T \approx (1/m)\times 100\%$.
>
> **Work**
>
> $\Delta N_M = 1.5000\text{ rpm} \implies \text{err}_M = 5.00\%$; $f_{\text{edge,low}} = 4,000.0\text{ Hz}$, $m = 2,500.0 \implies \text{err}_T = 0.0400\%$.
>
> **Answer:** $err_M = 5.000$ %; $err_T = 0.04000$ %

### SENP3

(a) A robotic joint uses a $10$-bit single-turn absolute Gray-code encoder. After Gray-to-binary conversion at power-up, the register decodes to decimal sector $840$ (with $0^\circ$ at sector $0$). (b) On the same robot, a vibration accelerometer with natural frequency $f_n = 10\text{ kHz}$ and damping ratio $\zeta = 0.65$ measures a sinusoidal vibration at $f = 4.00\text{ kHz}$.

> [!question]- Part 1. Compute the decoded shaft angle $\theta$ in degrees from the $10$-bit absolute encoder resolution and sector count.
> **Hint**
>
> $N_{\text{pos}} = 2^n$, $\Delta\theta = 360^\circ/2^n$ (multiply by $60$ for arcminutes), and $\theta = \text{sector} \times \Delta\theta$.
>
> **Work**
>
> $N_{\text{pos}} = 1024$, $\Delta\theta = 0.35156^\circ = 21.094\text{ arcmin}$; $\theta = 840 \times 0.35156^\circ = 295.312^\circ$.
>
> **Answer:** $theta = 295.312$ deg

> [!question]- Part 2. Find the accelerometer's dynamic magnitude ratio $|G(j\omega)|$ and its signed percentage amplitude error $(|G|-1)\times 100\%$ at $f = 4.00\text{ kHz}$.
> **Hint**
>
> $r = f/f_n = 0.40$, $|G(j\omega)| = 1/\sqrt{(1-r^2)^2 + (2\zeta r)^2}$.
>
> **Work**
>
> $|G| = 1/\sqrt{(1 - 0.40^2)^2 + (2\cdot0.65\cdot0.40)^2} = 1.0122$, error $= (1.0122 - 1)\times 100\% = 1.22\%$.
>
> **Answer:** $|G| = 1.0122$ -; $amp_err = 1.222$ %

### SENP4

A rectangular cantilever load cell ($E = 70\text{ GPa}$, width $b = 30\text{ mm}$, thickness $h = 13\text{ mm}$) carries a maximum vertical load $F_{\max} = 325\text{ N}$ at distance $L = 170\text{ mm}$ from a full-bridge foil strain-gauge array ($GF = 2.05$, $V_{\text{ex}} = 12.0\text{ V}$, two gauges on top and two on bottom).

> [!question]- Part 1. Find the bending stress $\sigma$ in MPa and surface strain $\varepsilon$ in microstrain ($\mu\varepsilon$).
> **Hint**
>
> $\sigma = 6 F L / (b h^2)$ and $\varepsilon = \sigma / E$.
>
> **Work**
>
> $\sigma = 6(325)(170)/((30)(13)^2) = 65.38\text{ MPa}$; $\varepsilon = 65.38/(70\times 10^3) = 934.1\ \mu\varepsilon$.
>
> **Answer:** $sigma = 65.38$ MPa; $eps = 934.1$ u-strain

> [!question]- Part 2. Find the full-bridge output voltage $V_{\text{out,full}}$ in mV and the load cell's rated output in mV/V.
> **Hint**
>
> $V_{\text{out,full}} = V_{\text{ex}}\,GF\,\varepsilon$ and $\text{mV/V} = V_{\text{out,full}}/V_{\text{ex}}$.
>
> **Work**
>
> $V_{\text{out,full}} = (12.0)(2.05)(934.1\times 10^{-6})\times 10^3 = 22.98\text{ mV}$; rated output $= 1.915\text{ mV/V}$.
>
> **Answer:** $V_out,full = 22.98$ mV; $Rated = 1.915$ mV/V

> [!question]- Part 3. If only one active gauge were wired in a quarter-bridge at this same strain, find the exact output $V_{\text{out,q}}$ in mV and the percentage nonlinearity error relative to the linearized output.
> **Hint**
>
> $V_{\text{out,q,exact}} = V_{\text{ex}}\,GF\,\varepsilon/(4 + 2\,GF\,\varepsilon)$ and $V_{\text{out,q,lin}} = V_{\text{out,full}}/4$.
>
> **Work**
>
> $V_{\text{out,q,lin}} = 5.7445\text{ mV}$, $V_{\text{out,q,exact}} = 5.7390\text{ mV}$, nonlinearity error $= 0.096\%$.
>
> **Answer:** $V_out,q = 5.7390$ mV; $NL_err = 0.09565$ %

### SENP5

(a) An ultrasonic ToF sensor measures a round-trip echo time $\Delta t = 7.60\text{ ms}$ in dry air at $10\,{}^\circ\text{C}$, while its controller assumes a fixed $25\,{}^\circ\text{C}$ calibration. (b) A 2D vision station inspects brackets across a horizontal $\text{FOV} = 60\text{ mm}$ from working distance $Z = 650\text{ mm}$ using a camera with $2448$ horizontal pixels and sensor width $W_s = 6.40\text{ mm}$.

> [!question]- Part 1. Find the true target distance $d_{\text{true}}$ and the signed error $d_{\text{true}} - d_{\text{uncomp}}$ in mm.
> **Hint**
>
> $c(T) = 331.3 + 0.606\,T\text{ m/s}$ and $d = c\,\Delta t / 2$.
>
> **Work**
>
> $c(10) = 337.36\text{ m/s}$, $c(25) = 346.45\text{ m/s}$; $d_{\text{true}} = 1,281.97\text{ mm}$, $d_{\text{uncomp}} = 1,316.51\text{ mm}$, error $= -34.54\text{ mm}$.
>
> **Answer:** $d_true = 1,281.97$ mm; $err = -34.54$ mm

> [!question]- Part 2. Find the required lens focal length $f$ in mm, spatial pixel resolution $\Delta x_{\text{px}}$ in $\mu\text{m/px}$, and the number of pixels spanning a $0.15\text{ mm}$ crack.
> **Hint**
>
> $f = Z W_s / \text{FOV}$, $\Delta x_{\text{px}} = \text{FOV}/N_{\text{px}}$, and $\text{pixels} = d_{\text{defect}}/\Delta x_{\text{px}}$.
>
> **Work**
>
> $f = (650)(6.40)/60 = 69.33\text{ mm}$; $\Delta x_{\text{px}} = 24.51\ \mu\text{m/px}$; pixels across defect $= 6.12$.
>
> **Answer:** $f = 69.33$ mm; $dx_px = 24.51$ um/px; $px = 6.120$ px

### SENP6

(a) A load cell outputs $20.0\text{ mV}$ full scale riding on a $3.0\text{ V}$ common-mode voltage. A three-op-amp In-Amp ($R_1 = 30.0\text{ k}\Omega$, $R_3/R_2 = 1$, $\text{CMRR} = 100\text{ dB}$) amplifies full scale to $5.0\text{ V}$. (b) A two-wire 4-20 mA pressure transmitter ($0\text{ to }25.0\text{ MPa}$, $V_{\text{tx,min}} = 10.0\text{ V}$) runs on a $24.0\text{ V}$ supply with a $250\ \Omega$ shunt resistor and currently reads $13.6\text{ mA}$.

> [!question]- Part 1. Find the required In-Amp gain resistor $R_G$ in $\Omega$ and the common-mode output error $V_{\text{err,cm}}$ in mV.
> **Hint**
>
> $G = V_{\text{out,fs}}/V_{\text{in,fs}}$, $R_G = 2R_1/(G-1)$, and $V_{\text{err,cm}} = (G/10^{\text{CMRR}_{\text{dB}}/20})V_{\text{cm}}$.
>
> **Work**
>
> $G = 250.0$, $R_G = 2(30.0\times 10^3)/(250.0 - 1) = 240.96\ \Omega$; $\text{CMRR} = 100,000$, $V_{\text{err,cm}} = 7.50\text{ mV}$.
>
> **Answer:** $R_G = 240.96$ Ohm; $V_err,cm = 7.500$ mV

> [!question]- Part 2. Find the maximum allowable loop wire resistance $R_{\text{wire,max}}$ at $20\text{ mA}$ in $\Omega$, the measured pressure $P$ in MPa, and the shunt voltage $V_{\text{shunt}}$ in V.
> **Hint**
>
> $R_{\text{wire,max}} = (V_{\text{supply}} - V_{\text{tx,min}})/0.020 - R_{\text{shunt}}$, $P = \frac{I - 4}{16}P_{\max}$, and $V_{\text{shunt}} = I R_{\text{shunt}}$.
>
> **Work**
>
> $R_{\text{wire,max}} = (24.0 - 10.0)/0.020 - 250 = 450.0\ \Omega$; $P = 15.00\text{ MPa}$; $V_{\text{shunt}} = 3.40\text{ V}$.
>
> **Answer:** $R_wire,max = 450.0$ Ohm; $P = 15.00$ MPa; $V_shunt = 3.400$ V

### SENP7

A sensor signal with useful bandwidth $f_{\text{sig}} = 100\text{ Hz}$ is sampled at $f_s = 2,400\text{ Hz}$ by a $14$-bit ADC behind an $n$-th order Butterworth anti-aliasing filter with cutoff $f_c = 150\text{ Hz}$. Each equal-component Sallen-Key stage uses $C = 47.0\text{ nF}$.

> [!question]- Part 1. Find the exact continuous minimum Butterworth order $n_{\min}$ needed to attenuate full-scale noise at $f_{\text{stop}} = f_s - f_{\text{sig}}$ below $\frac{1}{2}\,\text{LSB}$ ($1/2^{n_{\text{bits}}+1}$), and the actual stopband attenuation in dB after rounding up to the next integer order $n$.
> **Hint**
>
> $n \ge \ln(2^{2(n_{\text{bits}}+1)} - 1) / (2\ln(f_{\text{stop}}/f_c))$, then round up to an integer and evaluate $-20\log_{10}|H(f_{\text{stop}})|$.
>
> **Work**
>
> $f_{\text{stop}} = 2,300\text{ Hz}$, $n_{\min} = 3.81 \implies n = 4$; $|H(f_{\text{stop}})|$ gives $94.85\text{ dB}$ attenuation.
>
> **Answer:** $n_min = 3.808$ -; $Att = 94.85$ dB

> [!question]- Part 2. For that integer order $n$, find the passband amplitude droop $(1 - |H(f_{\text{sig}})|)\times 100\%$ at $f_{\text{sig}}$ and the equal-RC resistor $R$ in $\text{k}\Omega$.
> **Hint**
>
> $|H(f_{\text{sig}})| = 1/\sqrt{1 + (f_{\text{sig}}/f_c)^{2n}}$ and $R = 1/(2\pi f_c C)$.
>
> **Work**
>
> $|H(100)| = 0.98104 \implies \text{droop} = 1.896\%$; $R = 1/(2\pi(150)(47.0\times 10^{-9})) = 22.58\text{ k}\Omega$.
>
> **Answer:** $Droop = 1.896$ %; $R = 22.58$ kOhm

### SENP8

(a) A pump bearing vibrating at $f_{\text{vib}} = 175\text{ Hz}$ is sampled at $f_s = 120\text{ Hz}$ without an anti-aliasing filter. (b) A $14$-bit SAR ADC ($V_{\text{ref}} = 5.0\text{ V}$, $\text{SINAD} = 73.0\text{ dB}$) digitizes a $0\text{ to }250\text{ N}$ load-cell amplifier scaled to $0\text{ to }5.0\text{ V}$, and reads integer code `9,011`.

> [!question]- Part 1. Find the aliased frequency $f_{\text{alias}}$ displayed by the logger in Hz.
> **Hint**
>
> $k = \text{round}(f_{\text{vib}}/f_s)$, then $f_{\text{alias}} = |f_{\text{vib}} - k f_s|$.
>
> **Work**
>
> $k = \text{round}(175/120) = 1$, so $f_{\text{alias}} = |175 - 1(120)| = 55.0\text{ Hz}$.
>
> **Answer:** $f_alias = 55.00$ Hz

> [!question]- Part 2. Find the ADC LSB step $\Delta V$ in $\mu\text{V}$, RMS quantization noise $e_{q,\text{rms}}$ in $\mu\text{V}$, and true $\text{ENOB}$ in bits.
> **Hint**
>
> $\Delta V = V_{\text{ref}}/2^n$, $e_{q,\text{rms}} = \Delta V/\sqrt{12}$, and $\text{ENOB} = (\text{SINAD}_{\text{dB}} - 1.76)/6.02$.
>
> **Work**
>
> $\Delta V = 5.0/16,384 = 305.18\ \mu\text{V}$, $e_{q,\text{rms}} = 88.10\ \mu\text{V}$, $\text{ENOB} = (73.0 - 1.76)/6.02 = 11.83\text{ bits}$.
>
> **Answer:** $dV = 305.18$ uV; $e_q,rms = 88.10$ uV; $ENOB = 11.83$ bits

> [!question]- Part 3. For ADC code `9,011`, find the measured force $F$ in N and the force resolution $\Delta F_{\text{LSB}}$ in N/LSB.
> **Hint**
>
> $F = (\text{code}/2^n) F_{\max}$ and $\Delta F_{\text{LSB}} = F_{\max}/2^n$.
>
> **Work**
>
> $V_{\text{ADC}} = 2.7499\text{ V} \implies F = 137.50\text{ N}$; $\Delta F_{\text{LSB}} = 250/16,384 = 0.0153\text{ N/LSB}$.
>
> **Answer:** $F = 137.50$ N; $dF_LSB = 0.01526$ N/LSB


## Terms

> [!question]- SENT1. Static sensitivity ($K$)
> The slope of a sensor's steady-state input-output calibration curve ($\Delta y / \Delta x$); constant for linear sensors and local ($dy/dx$) for nonlinear sensors.

> [!question]- SENT2. Range vs. span (full scale, FS)
> Range states the minimum and maximum measurand limits (for example, $-20\,{}^\circ\text{C}$ to $120\,{}^\circ\text{C}$); span (full scale) is their algebraic difference ($140\,{}^\circ\text{C}$).

> [!question]- SENT3. Nonlinearity, hysteresis, and deadband
> Nonlinearity is the maximum deviation from a reference straight line; hysteresis is the output gap between upscale and downscale approaches to the same input; deadband is the input zone producing zero output change.

> [!question]- SENT4. Accuracy vs. precision (repeatability)
> Accuracy is closeness to the true physical value (limited by bias and calibration error), whereas precision (repeatability) is closeness among repeated readings under identical conditions from the same direction.

> [!question]- SENT5. Time constant ($\tau$) and flat passband
> For first-order sensors, $\tau$ is the time to reach $63.2\%$ of a step change ($95\%$ at $3\tau$). For second-order sensors, the flat passband is the frequency region well below $f_n$ where magnitude distortion stays negligible.

> [!question]- SENT6. Incremental quadrature encoder (A, B, Z) and RS-422 differential line drivers
> Channels A and B are shifted $90^\circ$ to give direction and $1\times/2\times/4\times$ edge counting, while index Z marks home once per revolution. RS-422 sends complementary pairs ($A, \bar{A}$) so common-mode EMI cancels over long cables.

> [!question]- SENT7. Absolute encoder and Gray code
> An absolute encoder outputs a unique $n$-bit word per angular sector so position survives power loss without homing. Gray code ensures adjacent sectors differ by exactly one bit to eliminate multi-bit transition glitches.

> [!question]- SENT8. Resolver and LVDT
> Rugged brushless AC inductive transducers: a resolver measures rotary angle via $90^\circ$ sine/cosine stator windings read by an RDC, while an LVDT measures linear stroke via two series-opposed secondaries whose output flips $180^\circ$ across null.

> [!question]- SENT9. Strain gauge, gauge factor ($GF$), and Wheatstone bridge
> A bonded conductor whose fractional resistance change per unit strain is $GF = (\Delta R/R)/\varepsilon$ ($\approx 2.0$ for metal foil). Wiring gauges into a Wheatstone bridge nulls baseline resistance and enables thermal compensation.

> [!question]- SENT10. Industrial non-contact proximity switches (inductive, capacitive, Hall-effect, photoelectric, ultrasonic ToF)
> Inductive senses metals via eddy currents; capacitive senses any dielectric; Hall senses magnets; photoelectric uses modulated light (through-beam, retro-reflective, diffuse); ultrasonic times acoustic echoes and ignores target color or transparency.

> [!question]- SENT11. Instrumentation amplifier (In-Amp) and Common-Mode Rejection Ratio (CMRR)
> A three-op-amp differential stage with ultra-high input impedance ($>10^9\ \Omega$) and single-resistor gain $R_G$. CMRR is the ratio of differential gain to common-mode gain ($20\log_{10}(A_d/A_{\text{cm}})$), measuring rejection of equal noise on both inputs.

> [!question]- SENT12. Live-zero 4-20 mA loop, cold-junction compensation (CJC), and major ADC architectures
> A 4-20 mA loop resists wire drop and uses $<3.6\text{ mA}$ to flag open-wire faults; CJC adds the terminal-block Seebeck voltage for thermocouples. Major ADCs: Flash (fastest, 6-8 bit), SAR (MCU control, 10-16 bit), Dual-Slope (DMMs, rejects 50/60 Hz), and Sigma-Delta (load cells/temp, 16-24 bit).


## Theory check

> [!question]- SENC1. Why does a sensor rated at $\pm 0.5\%\text{ FS}$ suffer a much larger percentage-of-reading error at low load?
> A $\%\text{ FS}$ specification sets a fixed absolute error band across the entire span (for example, $\pm 0.05\text{ MPa}$ on a $10\text{ MPa}$ sensor). Measuring at $10\%$ of full scale ($1\text{ MPa}$) turns that fixed band into a $\pm 5\%$ relative error.

> [!question]- SENC2. Why must a lightly damped piezoelectric accelerometer operate at $f \le 0.2\,f_n$, whereas an oil-damped sensor near $\zeta = 0.70$ works up to $0.5\,f_n$?
> With very low damping ($\zeta \approx 0.01\text{ to }0.15$), the second-order magnitude response develops a sharp resonant peak near $f_n$; staying below $0.2\,f_n$ keeps gain error under $4.2\%$. Damping near $\zeta \approx 0.65\text{ to }0.70$ suppresses the resonant peak and flattens magnitude up to about $0.5\,f_n$.

> [!question]- SENC3. Why do absolute optical encoders use Gray code instead of natural binary on the code disk?
> In natural binary, transitions such as `0111` to `1000` flip multiple tracks at once; tiny mechanical skew causes gross false angle glitches. Gray code changes only one bit between adjacent sectors so any transition ambiguity stays within $\pm 1$ sector.

> [!question]- SENC4. When does the M-method fail for encoder velocity estimation, and how do the T-method and M/T-method fix it?
> At low creep speeds, very few edges arrive inside a fixed window $T_s$, so a $\pm 1$ edge quantization error creates huge relative speed error. The T-method times one edge interval with a fast clock for high low-speed precision, and the M/T-method synchronizes edge counts with exact clock duration across all speeds.

> [!question]- SENC5. How does a full-bridge bending load cell automatically reject both uniform temperature drift and axial tension?
> Because $V_{\text{out}} \approx \frac{V_{\text{ex}}}{4}(\delta_1 - \delta_2 + \delta_3 - \delta_4)$, any uniform thermal expansion or axial pull adds the exact same $\delta$ to all four arms and cancels to zero, while pure bending gives $+\varepsilon$ on opposite top arms and $-\varepsilon$ on opposite bottom arms for $4\times$ sensitivity.

> [!question]- SENC6. Why does an inductive proximity switch lose sensing range on aluminum targets, and why must ultrasonic ToF sensors measure air temperature?
> Inductive switches rely on eddy-current loss rated for mild steel ($1.0$); non-ferrous metals like aluminum have lower magnetic permeability and reduce sensing distance to roughly $0.40\,S_n$. Ultrasonic sound speed shifts with air temperature ($c \approx 331.3 + 0.606\,T\text{ m/s}$), causing about $0.17\%/{}^\circ\text{C}$ distance drift if uncompensated.

> [!question]- SENC7. Why can a digital low-pass filter never undo aliasing after an ADC samples a signal?
> Once a frequency component above $f_s/2$ is sampled, it folds irreversibly into the baseband $[0, f_s/2]$ and becomes mathematically indistinguishable from a true low-frequency signal. An analog anti-aliasing filter must attenuate frequencies above $f_s/2$ before sampling.

> [!question]- SENC8. Why should an analog sensor cable shield be grounded at the controller end only, and how does ratiometric excitation eliminate bridge supply drift?
> Grounding a shield at both ends creates a ground loop between different earth potentials that injects 50/60 Hz hum directly into the cable. Powering both the Wheatstone bridge and the ADC $V_{\text{ref}}$ from the same regulator cancels $V_{\text{ex}}$ algebraically because $\text{code} \propto V_{\text{out}}/V_{\text{ref}} = GF\,\varepsilon$.
