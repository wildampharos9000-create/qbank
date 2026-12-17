---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional)"
subtopic:
  - "2-DOF/MDOF, vibration absorbers & isolation"
  - "Machinery fault diagnostics (FFT, unbalance, bearings)"
concepts:
  - experimental modal analysis (EMA), FRF forms (receptance, mobility, accelerance), and Betti-Maxwell reciprocity
  - impact hammer excitation (tip stiffness, force spectrum roll-off, double-hit rejection, force and exponential windows) vs. electrodynamic shaker excitation (stingers, burst random, mass loading)
  - FRF estimators (H1, H2, Hv) and ordinary coherence function interpretation
  - SDOF and MDOF modal parameter extraction (half-power bandwidth, Nyquist circle-fit, exponential-window damping correction, PolyMAX stabilization diagrams, ODS vs. EMA)
  - Modal Assurance Criterion (MAC) for experimental-to-FEA mode-shape correlation
  - piezoelectric accelerometer construction (shear vs. compression, charge-mode vs. IEPE/ICP), mounting stiffness, mounted resonance, and usable flat bandwidth
  - advanced accelerometer signal processing (window ACF/ECF/ENBW corrections, Welch overlap averaging, time-synchronous averaging, frequency-domain integration and ski-slope noise amplification, Hilbert transform envelope demodulation, cepstrum, spectral kurtosis)
  - acoustic emission (AE) stress-wave physics, Kaiser effect, Felicity ratio, P/S/Rayleigh/Lamb wave modes, and Hsu-Nielsen pencil-lead break calibration
  - AE hit parameters (dB_AE, counts, rise time, duration, MARSE energy, RA value, average frequency AF), 1D/2D time-of-arrival source localization, and integrated condition monitoring
sources:
  - "Ewins, D. J., Modal Testing: Theory, Practice and Application (2nd ed., Research Studies Press / Wiley, 2000), Ch. 2-5 (pp. 27-415)"
  - "Avitabile, P., Modal Testing: A Practitioner's Guide (John Wiley & Sons, 2018), Ch. 3-7 (pp. 71-295)"
  - "Brandt, A., Noise and Vibration Analysis: Signal Analysis and Experimental Procedures (John Wiley & Sons, 2011), Ch. 9-14 (pp. 185-355)"
  - "Randall, R. B., Vibration-based Condition Monitoring: Industrial, Automotive and Aerospace Applications (2nd ed., John Wiley & Sons, 2021), Ch. 3-5 (pp. 61-195)"
  - "Grosse, C. U., Ohtsu, M., Aggelis, D. G., & Shiotani, T. (eds.), Acoustic Emission Testing: Basics for Research - Applications in Engineering (2nd ed., Springer, 2022), Ch. 2-5 (pp. 17-145)"
  - "ISO 7626-1:2011, ISO 7626-2:2015, and ISO 7626-5:2019, Mechanical vibration and shock - Experimental determination of mechanical mobility"
  - "ISO 22096:2007, Condition monitoring and diagnostics of machines - Acoustic emission; ASTM E976 and ASTM E1316"
status: unread
board-subject: MD
tags:
  - vibration-engineering
  - experimental-modal-analysis
  - frf
  - accelerometer
  - signal-processing
  - envelope-demodulation
  - acoustic-emission
  - condition-monitoring
  - optional
  - reading-pack
needs:
  - "[[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]]"
---

# Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional)

> [!abstract] Overview
> - **Section 1 (Experimental modal analysis and FRF forms):** receptance $H(\omega)$, mobility $Y(\omega)$, and accelerance $A(\omega)$; modal expansion with $M$-orthonormal mode shapes; Betti-Maxwell reciprocity ($H_{jk} = H_{kj}$); roving-hammer vs. roving-accelerometer test geometry (Worked Example 1).
> - **Section 2 (Excitation hardware, FRF estimators, and coherence):** impact hammer tip dynamics, contact time, force-spectrum cutoff, and double-hit rejection; electrodynamic shakers and stingers; $H_1$, $H_2$, and $H_v$ estimators; ordinary coherence $\gamma_{xf}^2(\omega)$ (Worked Example 2).
> - **Section 3 (Modal parameter extraction and MAC validation):** peak-picking half-power bandwidth, exponential-window damping correction, Nyquist circle-fit, MDOF curve fitting and stabilization diagrams, ODS vs. EMA, and Modal Assurance Criterion (MAC) correlation (Worked Example 3).
> - **Section 4 (Piezoelectric accelerometer physics and mounting dynamics):** shear vs. compression crystals, charge-mode vs. IEPE/ICP conditioning, mounted SDOF resonance $f_{\text{mount}}$, stud vs. adhesive vs. magnet bandwidth limits, and IEPE saturation/overload (Worked Example 4).
> - **Section 5 (Advanced accelerometer signal processing):** Hann/Flat-top ACF, ECF, and ENBW window corrections; Welch overlap averaging and time-synchronous averaging (TSA); frequency-domain integration and low-frequency $1/f^2$ ski-slope noise blow-up; Hilbert transform envelope demodulation for bearing faults (Worked Example 5).
> - **Section 6 (Acoustic emission physics and instrumentation):** transient elastic stress waves ($20\ \text{kHz}$ to $1\ \text{MHz}$), Kaiser effect and Felicity ratio, longitudinal P-waves, shear S-waves, Rayleigh surface waves, and Lamb plate waves; resonant vs. wideband AE sensors and ASTM E976 Hsu-Nielsen calibration (Worked Example 6).
> - **Section 7 (AE parameters, source localization, and integrated monitoring):** burst vs. continuous AE, $\text{dB}_{\text{AE}}$, rise time, duration, counts, MARSE energy, RA-vs.-AF crack-mode classification, 1D/2D time-of-arrival localization, and deploying AE alongside vibration under ISO 22096:2007 (Worked Example 7).
> - **Section 8 and Guides:** seven folded self-checks, a 3-minute Board-Exam Solving Guide, grouped formula sheet (Appendix A), board traps (Appendix B), and source index with figure inventory (Appendix C).

**Sources.** D. J. Ewins, *Modal Testing: Theory, Practice and Application* (2nd ed., Research Studies Press / Wiley, 2000), Chapters 2 to 5, cited as *(Ewins, Sec. n.m, pp. a to b)*; P. Avitabile, *Modal Testing: A Practitioner's Guide* (John Wiley & Sons, 2018), Chapters 3 to 7, cited as *(Avitabile, Ch. n, pp. a to b)*; A. Brandt, *Noise and Vibration Analysis* (John Wiley & Sons, 2011), Chapters 9 to 14, cited as *(Brandt, Ch. n, pp. a to b)*; R. B. Randall, *Vibration-based Condition Monitoring* (2nd ed., John Wiley & Sons, 2021), Chapters 3 to 5, cited as *(Randall, Ch. n, pp. a to b)*; C. U. Grosse et al. (eds.), *Acoustic Emission Testing* (2nd ed., Springer, 2022), Chapters 2 to 5, cited as *(Grosse et al., Ch. n, pp. a to b)*; ISO 7626-1:2011, ISO 7626-2:2015, and ISO 7626-5:2019 for experimental mobility testing; and ISO 22096:2007, ASTM E976, and ASTM E1316 for acoustic emission monitoring.

**How to read this pack.** Sections 1 through 3 build experimental modal analysis directly on top of the analytical MDOF modal theory from the prerequisite pack, showing how to measure FRFs, evaluate coherence, extract damping, and validate FEA models. Sections 4 and 5 deepen vibration measurement from basic FFT setup into accelerometer mounting mechanics, window correction factors, numerical integration hazards, and Hilbert envelope demodulation. Sections 6 and 7 introduce acoustic emission testing as an ultrasonic complement to vibration analysis for early crack detection, slow-speed bearings, and pressure-vessel integrity.

**Assumed background.** Matrix equations of motion $[M]\ddot{\mathbf{x}} + [C]\dot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{f}(t)$, $M$-orthonormal modal matrix $[P]$, driving-point vs. transfer FRFs, basic piezoelectric accelerometer operation, Nyquist sampling ($f_s = 2.56 F_{\max}$), frequency resolution $\Delta f = 1/T$, ISO 20816-3:2022 velocity zones, and rolling-element bearing fault frequencies (BPFO, BPFI, BSF, FTF) from [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]].

## 1. Experimental modal analysis (EMA) fundamentals, FRF forms, and reciprocity

Analytical MDOF models predict natural frequencies from assumed mass and stiffness matrices $[M]$ and $[K]$, yet real industrial structures rarely match those textbook matrices. Bolted flanges slip slightly under load, welded frames carry residual stresses, and foundation grouting introduces unknown boundary stiffness and joint damping that finite element models cannot predict from drawings alone. **Experimental Modal Analysis (EMA)** solves this inverse problem on the actual hardware: you strike or shake the structure with a measured input force $f_k(t)$ at coordinate $k$, record the resulting motion $x_j(t)$ (or acceleration $\ddot{x}_j(t)$) at coordinate $j$, and divide their Fourier spectra to obtain the measured Frequency Response Function (FRF) matrix $[H(\omega)]$. *(Ewins, Sec. 1.1 to 1.3, pp. 1 to 14; ISO 7626-1:2011)*

### 1.1 FRF forms: receptance, mobility, and accelerance

Because most modal tests measure response with piezoelectric accelerometers while analytical formulas are written in displacement, engineers convert routinely between three equivalent FRF representations linked by factors of $j\omega$ *(Ewins, Sec. 2.2, pp. 31 to 36; ISO 7626-1:2011)*:

| FRF name | Symbol & definition | Relation to receptance | SI units | Inverse quantity |
|---|---|---|---|---|
| **Receptance** (Dynamic compliance) | $H_{jk}(\omega) = \dfrac{X_j(\omega)}{F_k(\omega)}$ | $H_{jk}(\omega)$ | $\text{m/N}$ | Dynamic stiffness $K_{jk} = F_k/X_j$ |
| **Mobility** | $Y_{jk}(\omega) = \dfrac{V_j(\omega)}{F_k(\omega)}$ | $j\omega\,H_{jk}(\omega)$ | $(\text{m/s})/\text{N}$ | Mechanical impedance $Z_{jk} = F_k/V_j$ |
| **Accelerance** (Inertance) | $A_{jk}(\omega) = \dfrac{A_j(\omega)}{F_k(\omega)}$ | $-\omega^2\,H_{jk}(\omega)$ | $(\text{m/s}^2)/\text{N}$ | Apparent mass $M_{jk} = F_k/A_j$ |

> [!info] Accelerance (inertance)
> **Accelerance** $A_{jk}(\omega)$ is the complex ratio of Fourier-transformed acceleration response at degree of freedom $j$ to the applied harmonic force at degree of freedom $k$.
>
> Multiplying receptance by $-\omega^2$ shifts the phase by $+180^\circ$ (or $-180^\circ$) and tilts a log-log magnitude plot upward by $+40\ \text{dB/decade}$ relative to receptance, so high-frequency modes stand out clearly while low-frequency stiffness lines drop toward zero.
>
> Formula: $A_{jk}(\omega) = -\omega^2 H_{jk}(\omega) = j\omega\,Y_{jk}(\omega)$
>
> Units: $(\text{m/s}^2)/\text{N} = \text{kg}^{-1}$
>
> *(Ewins, Sec. 2.2, p. 33; ISO 7626-1:2011)*

On a log-log plot, the stiffness asymptote ($1/k$) is horizontal for receptance, slopes upward at $+20\ \text{dB/decade}$ for mobility, and slopes upward at $+40\ \text{dB/decade}$ for accelerance. Conversely, the mass asymptote ($1/(\omega^2 m)$) slopes downward at $-40\ \text{dB/decade}$ for receptance, slopes downward at $-20\ \text{dB/decade}$ for mobility, and sits flat at $1/m$ for accelerance.

### 1.2 Modal expansion, reciprocity, and roving-test geometry

Using the $M$-orthonormal mode shapes $\phi_{jr}$ from [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]], the receptance between response coordinate $j$ and force coordinate $k$ for a proportionally damped $n$-DOF structure expands as a sum of $n$ single-degree-of-freedom modal terms *(Ewins, Sec. 2.4, pp. 50 to 56; Avitabile, Ch. 3, pp. 78 to 88)*:

$$H_{jk}(\omega) = \sum_{r=1}^{n} \frac{\phi_{jr}\,\phi_{kr}}{\omega_r^2 - \omega^2 + j\,2\zeta_r\omega_r\omega} = \sum_{r=1}^{n} \frac{R_{jk,r}}{\omega_r^2 - \omega^2 + j\,2\zeta_r\omega_r\omega}$$

where $R_{jk,r} = \phi_{jr}\phi_{kr}$ is the **modal constant (residue)** for mode $r$. Two structural consequences govern every modal test:

1. **Betti-Maxwell reciprocity ($H_{jk}(\omega) = H_{kj}(\omega)$):** Because the numerator $\phi_{jr}\phi_{kr}$ is symmetric in $j$ and $k$, any linear, time-invariant structure with symmetric $[M]$, $[C]$, and $[K]$ matrices yields the exact same FRF whether you strike at $k$ and measure at $j$, or strike at $j$ and measure at $k$. Measuring $H_{jk}$ and $H_{kj}$ back-to-back is the standard field test for structural linearity; disagreement signals loose joints, friction, or rattling nonlinearities *(ISO 7626-5:2019, Sec. 9)*.
2. **One row or one column suffices:** You do not need to measure all $n^2$ entries of $[H(\omega)]$. Because every entry in column $k$ shares the common factor $\phi_{kr}$, measuring a single column (fixed shaker at $k$, **roving accelerometer** moved across $j = 1, \dots, n$) or a single row (fixed accelerometer at $j$, **roving impact hammer** moved across $k = 1, \dots, n$) recovers every natural frequency $\omega_r$, damping ratio $\zeta_r$, and complete mode shape vector $\boldsymbol{\phi}_r$, provided the fixed reference point does not sit on a **nodal point** ($\phi_{kr} = 0$) of any mode of interest.
3. **Driving-point antiresonance rule:** At a driving point ($j = k$), every modal constant $R_{jj,r} = \phi_{jr}^2 \ge 0$ is strictly positive. Between any two adjacent resonances $\omega_r$ and $\omega_{r+1}$, the low-frequency mode responds in opposite phase to the high-frequency mode. This phase opposition produces a deep **antiresonance** (zero) between every pair of resonant peaks. At a transfer location ($j \ne k$), $\phi_{jr}\phi_{kr}$ can flip sign between modes; when adjacent modes have opposite residue signs, their responses add in phase between resonances and no antiresonance appears.

> [!tip] Quick fact
> In a roving-hammer modal test, keeping the accelerometer fixed at one point avoids shifting transducer mass across the structure. Moving an accelerometer around a light plate or blade changes the local mass matrix $[M]$ from point to point and shifts natural frequencies between FRF measurements and breaks the single-structure assumption.

![[ema-01-frf-forms-and-reciprocity.webp|480]]
*(a) Log-log magnitude comparison of receptance $|H_{11}|$, mobility $|Y_{11}|$, and accelerance $|A_{11}|$ for a 2-DOF system with modes at $40\ \text{Hz}$ and $110\ \text{Hz}$; (b) driving-point receptance $|H_{11}|$ exhibiting a sharp antiresonance between modes versus transfer receptance $|H_{21}| = |H_{12}|$ with opposite-sign modal residues and no intermediate antiresonance.*

> [!example] Worked Example 1. FRF conversion, reciprocity, and modal residue evaluation (Ewins, Sec. 2.2 to 2.4)
> During an impact test on a gearbox housing, an accelerometer records a transfer accelerance at $f = 45.0\ \text{Hz}$ of $|A_{21}| = 12.5\ (\text{m/s}^2)/\text{N}$ with phase $\angle A_{21} = +115.0^\circ$. In a separate 2-DOF modal model of the same structure, Mode 1 has natural frequency $f_1 = 40.0\ \text{Hz}$, damping ratio $\zeta_1 = 0.020$, and $M$-orthonormal mode-shape entries $\phi_{11} = 0.35\ \text{kg}^{-1/2}$ and $\phi_{21} = -0.50\ \text{kg}^{-1/2}$. Determine: (a) the corresponding receptance $H_{21}$ and mobility $Y_{21}$ (magnitude and phase) at $45.0\ \text{Hz}$, and (b) the single-mode resonant receptances $H_{11}(\omega_1)$ and $H_{21}(\omega_1)$ at $\omega = \omega_1$, noting what reciprocity predicts for $H_{12}(\omega_1)$.
>
> **Basis.** Harmonic frequency relations $Y = A/(j\omega)$ and $H = -A/\omega^2$; single-mode resonant dominance ($\omega = \omega_1$) for lightly damped modes ($\zeta_1 = 0.02$).
>
> **Step 1. Convert accelerance to receptance and mobility at $f = 45.0\ \text{Hz}$.**
> $$\omega = 2\pi f = 2\pi(45.0\ \text{Hz}) = 282.74\ \text{rad/s}, \qquad \omega^2 = 79{,}944\ \text{rad}^2/\text{s}^2$$
> $$|H_{21}| = \frac{|A_{21}|}{\omega^2} = \frac{12.5\ (\text{m/s}^2)/\text{N}}{79{,}944\ \text{rad}^2/\text{s}^2} = 1.564 \times 10^{-4}\ \text{m/N} = 156.4\ \mu\text{m/N}$$
> $$\angle H_{21} = \angle A_{21} - 180^\circ = 115.0^\circ - 180.0^\circ = -65.0^\circ$$
> $$|Y_{21}| = \frac{|A_{21}|}{\omega} = \frac{12.5\ (\text{m/s}^2)/\text{N}}{282.74\ \text{rad/s}} = 4.421 \times 10^{-2}\ (\text{m/s})/\text{N} = 44.21\ (\text{mm/s})/\text{N}$$
> $$\angle Y_{21} = \angle A_{21} - 90^\circ = 115.0^\circ - 90.0^\circ = +25.0^\circ$$
>
> **Step 2. Evaluate the driving-point and transfer receptances at Mode 1 resonance ($\omega = \omega_1$).**
> $$\omega_1 = 2\pi(40.0\ \text{Hz}) = 251.33\ \text{rad/s}$$
> $$2\zeta_1 \omega_1^2 = 2(0.020)(251.33\ \text{rad/s})^2 = 2526.6\ \text{rad}^2/\text{s}^2$$
> $$H_{11}(\omega_1) \approx \frac{\phi_{11}^2}{j\,2\zeta_1\omega_1^2} = -j\,\frac{(0.35\ \text{kg}^{-1/2})^2}{2526.6\ \text{s}^{-2}} = -j\,4.848 \times 10^{-5}\ \text{m/N} = -j\,48.48\ \mu\text{m/N}$$
> $$H_{21}(\omega_1) \approx \frac{\phi_{21}\phi_{11}}{j\,2\zeta_1\omega_1^2} = -j\,\frac{(-0.50)(0.35)\ \text{kg}^{-1}}{2526.6\ \text{s}^{-2}} = +j\,6.926 \times 10^{-5}\ \text{m/N} = +j\,69.26\ \mu\text{m/N}$$
> By Betti-Maxwell reciprocity, $H_{12}(\omega_1) = H_{21}(\omega_1) = +j\,69.26\ \mu\text{m/N}$. The opposite sign of the imaginary part relative to $H_{11}(\omega_1)$ confirms that Coordinate 2 moves $180^\circ$ out of phase with Coordinate 1 in Mode 1.
>
> > [!success] Answer
> > (a) $H_{21} = 156.4\ \mu\text{m/N}\ \angle -65.0^\circ$; $Y_{21} = 44.21\ (\text{mm/s})/\text{N}\ \angle +25.0^\circ$.
> > (b) $H_{11}(\omega_1) = -j\,48.5\ \mu\text{m/N}$ ($\angle -90^\circ$); $H_{21}(\omega_1) = H_{12}(\omega_1) = +j\,69.3\ \mu\text{m/N}$ ($\angle +90^\circ$).

## 2. Excitation hardware, FRF estimators ($H_1$, $H_2$, $H_v$), and coherence

An FRF is only as trustworthy as the force put into the structure and the statistical estimator used to reject background noise. In practice, modal tests use either a handheld **instrumented impact hammer** or an attached **electrodynamic shaker**. Each exciter shapes the force spectrum differently and requires its own windowing and noise-estimation strategy. *(Ewins, Sec. 3.3 to 3.7, pp. 176 to 220; Avitabile, Ch. 4, pp. 115 to 170; ISO 7626-2:2015; ISO 7626-5:2019)*

### 2.1 Impact hammer testing vs. electrodynamic shaker testing

An **instrumented impact hammer** consists of a rigid metal head, a piezoelectric force transducer screwed into its striking face, and an interchangeable impact tip (rubber, vinyl, nylon, aluminum, or steel). When the hammer strikes the structure, the tip compresses elastically and rebounds over a short contact duration $t_c$. The physics follows the time-frequency uncertainty relation: **a shorter, sharper impact pulse puts energy out to a higher cutoff frequency** *(ISO 7626-5:2019, Sec. 6; Avitabile, Ch. 4, pp. 122 to 132)*.

Modeling the impact force pulse as a half-sine wave $f(t) = F_0 \sin(\pi t / t_c)$ over $0 \le t \le t_c$, its Fourier magnitude spectrum rolls off smoothly with frequency and hits its first spectral zero at $f_{\text{zero}} = 1.5 / t_c$:
- **$-3\ \text{dB}$ roll-off:** $f_{-3\ \text{dB}} \approx 0.59 / t_c$
- **$-10\ \text{dB}$ usable limit (standard EMA rule):** $f_{-10\ \text{dB}} \approx 1.02 / t_c \approx 1 / t_c$
- **$-20\ \text{dB}$ absolute ceiling:** $f_{-20\ \text{dB}} \approx 1.30 / t_c$

Selecting a tip that is too hard spreads limited impact energy over an unnecessarily wide bandwidth, starving low-frequency modes of signal-to-noise ratio (SNR) and risking accelerometer overload. Selecting a tip that is too soft drops the force spectrum below $-10\ \text{dB}$ before the highest mode of interest, causing wild noise spikes when the analyzer divides response by near-zero force. Two field hazards dominate impact testing:
1. **Double hits (hammer bounce):** If the structure rebounds into the hammer tip a second time after delay $\tau_d$, the force spectrum develops periodic notches (comb filtering) at odd multiples of $1/(2\tau_d)$. Always inspect the time waveform and reject any double-hit average before accepting it.
2. **Windowing for transient capture:** Never apply a Hann window to an impact test because it zeroes the start of the record where the impact sits. Instead, apply a **force window** to the force channel (unity over the short impact duration $t_c$, zero for the remaining quiet record to strip out sensor noise) and an **exponential window** $w(t) = e^{-t/\tau}$ to the response channel when a lightly damped structure has not finished ringing by the end of capture time $T$. Because the exponential window forces artificial decay at rate $\sigma_w = 1/\tau$, it inflates the measured damping ratio of every mode by $\Delta\zeta_r = \sigma_w / \omega_r = 1 / (\tau \omega_r)$, which must be subtracted after extraction *(Brandt, Sec. 13.4, pp. 316 to 322)*.

An **electrodynamic shaker** drives the structure continuously through a **stinger** (a thin, slender steel or nylon pushrod, typically $1.5\text{ to }3\ \text{mm}$ diameter and $50\text{ to }150\ \text{mm}$ long) connected to a force transducer bolted directly onto the structure *(ISO 7626-2:2015, Sec. 5)*. The stinger is stiff axially so it transmits pure translational force, but flexible in bending so it isolates the structure from the shaker armature's lateral mass and rotational inertia. Common shaker excitation signals include:
- **Burst random:** Random noise switched on for the first $50\%\text{ to }70\%$ of the capture block $T$ and switched off for the remainder so the response decays to zero before the block ends. Burst random eliminates spectral leakage completely (rectangular window) while linearizing small friction nonlinearities through averaging.
- **Pure random:** Continuous broadband noise requiring a Hann window and $50\%$ overlap averaging; suffers leakage near sharp lightly damped resonances.
- **Periodic chirp (fast sine sweep):** Sweeps cleanly across the band within one block $T$ with high energy concentration and zero leakage, though it does not average out nonlinearities as well as burst random.
- **Stepped sine:** Steps one pure sinusoid at a time for maximum SNR on heavily damped or nonlinear aerospace structures, at the cost of long test time.

### 2.2 FRF estimators ($H_1$, $H_2$, $H_v$) and ordinary coherence

Real measurements always contain extraneous noise $n(t)$ on the output (accelerometer electrical noise, floor vibration) or $m(t)$ on the input (force-cell noise, unmeasured ambient forces). Dividing a single raw FFT pair $X(f)/F(f)$ amplifies noise wildly. Instead, analyzers average $N_d$ blocks of one-sided auto-spectral densities $G_{ff}(f)$ and $G_{xx}(f)$ and cross-spectral densities $G_{fx}(f) = E[F^*(f)X(f)]$ and $G_{xf}(f) = G_{fx}^*(f)$ *(Brandt, Ch. 13, pp. 301 to 312; Ewins, Sec. 3.6, pp. 201 to 212)*:

$$H_1(f) = \frac{G_{fx}(f)}{G_{ff}(f)}, \qquad H_2(f) = \frac{G_{xx}(f)}{G_{xf}(f)}, \qquad |H_v(f)| = \sqrt{|H_1(f)|\,|H_2(f)|}\ \text{(equal-SNR form)}$$

> [!info] Ordinary coherence function $\gamma_{xf}^2(f)$
> **Ordinary coherence** is the real, dimensionless fraction ($0 \le \gamma_{xf}^2 \le 1$) of the measured output power spectrum $G_{xx}(f)$ that is linearly caused by the measured input force $G_{ff}(f)$ at frequency $f$.
>
> Because $H_1(f) / H_2(f) = \gamma_{xf}^2(f)$, coherence immediately reveals the gap between the two estimators: at $\gamma_{xf}^2 = 1.0$, $H_1$ and $H_2$ coincide; as coherence drops, $|H_1|$ forms a strict lower bound and $|H_2|$ forms a strict upper bound around the true FRF.
>
> Formula: $\gamma_{xf}^2(f) = \dfrac{|G_{fx}(f)|^2}{G_{ff}(f)\,G_{xx}(f)} = \dfrac{H_1(f)}{H_2(f)}$
>
> Units: dimensionless (0 to 1)
>
> *(Brandt, Sec. 13.2, p. 305; Ewins, Sec. 3.6, p. 206)*

| Estimator | Noise assumption | Bias behavior | Best frequency region |
|---|---|---|---|
| **$H_1(f) = G_{fx}/G_{ff}$** | Uncorrelated noise on **output** only | Underestimates $|H|$ when input noise exists | **Antiresonances** (where response $X$ is tiny and output noise dominates) and general roving-hammer testing |
| **$H_2(f) = G_{xx}/G_{xf}$** | Uncorrelated noise on **input** only | Overestimates $|H|$ when output noise exists | **Resonance peaks** in shaker testing (where force drops due to shaker-structure interaction and input SNR falls) |
| **$H_v(f)$** | Noise on **both** input and output | Minimizes perpendicular (total least-squares) error in $[G_{ff}, G_{fx}; G_{xf}, G_{xx}]$ | Broadband modal estimation when both channels carry comparable noise |

Always inspect the coherence plot alongside the FRF. A sharp drop in $\gamma_{xf}^2$ right at an **antiresonance** is normal and harmless because the physical response is nearly zero there. A drop in $\gamma_{xf}^2$ at a **resonance peak** is a red flag caused by one of four issues: spectral leakage (frequency resolution $\Delta f$ too coarse), structural nonlinearity (loose bolt or rattling component), unmeasured external vibration (nearby running machinery), or a double hit during impact testing.

> [!tip] Quick fact
> Coherence computed from a single average ($N_d = 1$) is identically $1.000$ at every frequency bin regardless of noise, because $|F^* X|^2 = |F|^2 |X|^2$ algebraically. Always collect at least $N_d = 5$ averages for impact hammer tests and $N_d = 20\text{ to }50$ averages for random shaker tests before trusting $\gamma_{xf}^2$.

![[ema-02-hammer-tips-and-coherence.webp|480]]
*(a) Normalized half-sine force spectra for hard steel ($t_c = 0.4\ \text{ms}$), medium nylon ($t_c = 1.2\ \text{ms}$), and soft rubber ($t_c = 3.0\ \text{ms}$) hammer tips showing the $-10\ \text{dB}$ usable cutoff rule; (b) comparison of $H_1$ and $H_2$ FRF estimators alongside ordinary coherence $\gamma_{xf}^2$, showing the normal antiresonance SNR dip and the peak separation caused by input noise at resonance.*

> [!example] Worked Example 2. FRF estimators, coherence, and impact hammer setup (Brandt, Ch. 13; ISO 7626-5:2019)
> During an impact modal test on a cantilevered pump bracket, an analyst averages $N_d = 8$ hammer hits with a medium nylon tip that produces a half-sine contact duration of $t_c = 1.20\ \text{ms}$. The capture window is $T = 2.00\ \text{s}$, and an exponential response window decaying to $1\%$ ($0.01$) at $t = T$ is applied. At the dominant resonance $f_r = 120.0\ \text{Hz}$, the measured spectral densities are $G_{ff} = 2.40\ \text{N}^2/\text{Hz}$, $G_{xx} = 1.85 \times 10^{-9}\ \text{m}^2/\text{Hz}$, and $G_{fx} = 6.32 \times 10^{-5}\ \angle -88.0^\circ\ \text{N}\cdot\text{m}/\text{Hz}$. Determine: (a) $|H_1|$, $|H_2|$, $|H_v|$ (geometric mean), and ordinary coherence $\gamma_{xf}^2$ at $120.0\ \text{Hz}$, (b) the hammer tip's $-10\ \text{dB}$ usable frequency limit and first spectral zero, and (c) the artificial damping ratio $\Delta\zeta$ added by the exponential window at $120.0\ \text{Hz}$.
>
> **Basis.** Standard spectral density estimators; half-sine force pulse spectrum ($f_{-10\ \text{dB}} \approx 1.02/t_c$, $f_{\text{zero}} = 1.5/t_c$); exponential window $w(t) = e^{-t/\tau}$.
>
> **Step 1. Compute $H_1$, $H_2$, $\gamma_{xf}^2$, and $H_v$ at $120.0\ \text{Hz}$.**
> $$H_1 = \frac{G_{fx}}{G_{ff}} = \frac{6.32 \times 10^{-5}\ \angle -88.0^\circ\ \text{N}\cdot\text{m}/\text{Hz}}{2.40\ \text{N}^2/\text{Hz}} = 2.633 \times 10^{-5}\ \text{m/N}\ \angle -88.0^\circ = 26.33\ \mu\text{m/N}\ \angle -88.0^\circ$$
> Note that $G_{xf} = G_{fx}^* = 6.32 \times 10^{-5}\ \angle +88.0^\circ\ \text{N}\cdot\text{m}/\text{Hz}$, so:
> $$H_2 = \frac{G_{xx}}{G_{xf}} = \frac{1.85 \times 10^{-9}\ \text{m}^2/\text{Hz}}{6.32 \times 10^{-5}\ \angle +88.0^\circ\ \text{N}\cdot\text{m}/\text{Hz}} = 2.927 \times 10^{-5}\ \text{m/N}\ \angle -88.0^\circ = 29.27\ \mu\text{m/N}\ \angle -88.0^\circ$$
> $$\gamma_{xf}^2 = \frac{|G_{fx}|^2}{G_{ff}\,G_{xx}} = \frac{(6.32 \times 10^{-5})^2}{(2.40)(1.85 \times 10^{-9})} = \frac{3.994 \times 10^{-9}}{4.440 \times 10^{-9}} = 0.8996 \approx 0.900$$
> (Sanity check: $|H_1|/|H_2| = 26.33 / 29.27 = 0.8996 = \gamma_{xf}^2$.)
> $$|H_v| = \sqrt{|H_1|\,|H_2|} = \sqrt{(26.33\ \mu\text{m/N})(29.27\ \mu\text{m/N})} = 27.76\ \mu\text{m/N}$$
>
> **Step 2. Check hammer tip bandwidth for $t_c = 1.20\ \text{ms}$.**
> $$f_{-10\ \text{dB}} \approx \frac{1.02}{t_c} = \frac{1.02}{1.20 \times 10^{-3}\ \text{s}} = 850\ \text{Hz}$$
> $$f_{\text{zero}} = \frac{1.50}{t_c} = \frac{1.50}{1.20 \times 10^{-3}\ \text{s}} = 1250\ \text{Hz}$$
> Because $120\ \text{Hz} \ll 850\ \text{Hz}$, the nylon tip excites the $120\ \text{Hz}$ mode well inside its flat force band.
>
> **Step 3. Compute the exponential-window artificial damping bias $\Delta\zeta$.**
> $$w(T) = e^{-T/\tau} = 0.01 \implies \tau = \frac{-T}{\ln(0.01)} = \frac{-2.00\ \text{s}}{-4.6052} = 0.4343\ \text{s}$$
> $$\sigma_w = \frac{1}{\tau} = \frac{1}{0.4343\ \text{s}} = 2.3026\ \text{s}^{-1}, \qquad \omega_r = 2\pi(120.0\ \text{Hz}) = 753.98\ \text{rad/s}$$
> $$\Delta\zeta = \frac{\sigma_w}{\omega_r} = \frac{2.3026\ \text{s}^{-1}}{753.98\ \text{rad/s}} = 0.00305\ (0.305\%)$$
>
> > [!success] Answer
> > (a) $|H_1| = 26.33\ \mu\text{m/N}$, $|H_2| = 29.27\ \mu\text{m/N}$, $|H_v| = 27.76\ \mu\text{m/N}$ (all at $\angle -88.0^\circ$), and $\gamma_{xf}^2 = 0.900$.
> > (b) Nylon tip $-10\ \text{dB}$ limit is $850\ \text{Hz}$; first spectral zero is $1250\ \text{Hz}$.
> > (c) Exponential window adds $\Delta\zeta = 0.00305$ ($0.305\%$) to the measured damping ratio at $120\ \text{Hz}$.

## 3. Modal parameter extraction, damping estimation, and MAC validation

Once clean FRFs sit in the analyzer, **modal parameter extraction (curve fitting)** converts those frequency curves into a compact modal model: natural frequencies $f_r$, modal damping ratios $\zeta_r$, and mode shapes $\boldsymbol{\psi}_r$. Choosing between quick SDOF graphical methods and global MDOF curve fitters depends on how closely spaced the structural modes are. *(Ewins, Ch. 4, pp. 287 to 368; Avitabile, Ch. 5 to 6, pp. 175 to 255)*

### 3.1 SDOF extraction: half-power bandwidth and Nyquist circle-fit

When modes are well separated in frequency and lightly damped ($\zeta_r < 0.05$), the FRF right around resonance $\omega_r$ is dominated by mode $r$ alone:

1. **Peak-picking and half-power ($-3\ \text{dB}$) bandwidth:** Identify the resonant frequency $f_r$ at the magnitude peak $|H(f_r)|$ (or where $\text{Re}[H(f)]$ crosses zero and $\text{Im}[H(f)]$ reaches an extremum). Locate the lower and upper frequencies $f_1$ and $f_2$ where $|H(f)| = |H(f_r)| / \sqrt{2}$ ($-3.01\ \text{dB}$ below the peak). For light damping, the measured damping ratio is:
   $$\zeta_{\text{meas}} = \frac{f_2 - f_1}{2 f_r} = \frac{\Delta f_{-3\ \text{dB}}}{2 f_r}$$
   If an exponential window with decay rate $\sigma_w = 1/\tau$ was used during capture, subtract the window's artificial damping to recover the true structural damping:
   $$\zeta_{\text{true}} = \zeta_{\text{meas}} - \frac{\sigma_w}{\omega_r}$$
   **Resolution rule:** Half-power bandwidth requires at least $4\text{ to }5$ FFT lines inside the $-3\ \text{dB}$ bandwidth ($\Delta f \le \Delta f_{-3\ \text{dB}} / 5$). If $\Delta f$ is too coarse, the sharp peak is clipped between bins and $\zeta_{\text{meas}}$ is severely overestimated.
2. **Nyquist (Argand) circle-fit:** Plotting $\text{Im}[H(\omega)]$ against $\text{Re}[H(\omega)]$ in the complex plane traces a nearly exact circle for each isolated mode (exact for structural/hysteretic damping; exact for mobility under viscous damping). The resonant frequency $\omega_r$ sits where the **angular sweep rate** $d\theta/d\omega$ is maximum (the largest arc spacing between equal-$\Delta f$ spectral bins), the half-power points sit $90^\circ$ on either side of resonance, and the circle diameter directly yields the modal constant magnitude:
   $$D_r = \frac{|R_{jk,r}|}{2\zeta_r\omega_r^2} \implies |R_{jk,r}| = 2\zeta_r\omega_r^2 D_r$$
   Because background modes only translate the circle away from the origin without changing its diameter, circle-fit handles moderate modal overlap far better than raw peak-picking *(Ewins, Sec. 4.3, pp. 305 to 322)*.

### 3.2 MDOF curve fitting, stabilization diagrams, and ODS vs. EMA

Industrial structures such as turbine casings, automotive frames, and symmetric plates often have **closely spaced or repeated modes** whose resonant peaks overlap. SDOF methods fail here because adjacent modes distort both the peak height and the half-power width. Modern modal software solves all FRFs simultaneously using global MDOF curve fitters such as **Rational Fraction Polynomial (RFP)** or **PolyMAX (Poly-reference Least-Squares Complex Frequency, pLSCF)**.

Because the number of modes inside a frequency band is unknown beforehand, MDOF fitters solve the curve fit repeatedly at increasing model orders ($N_{\text{order}} = 2, 4, 6, \dots, 40$) and plot every extracted pole on a **stabilization diagram** (frequency on the horizontal axis, model order on the vertical axis). **Physical structural modes** appear as crisp vertical columns of poles whose frequency, damping, and mode vector remain stable across successive model orders, whereas **mathematical (computational) poles** that fit random noise scatter randomly across the diagram and are discarded.

Do not confuse an **Operational Deflection Shape (ODS)** with a mode shape from EMA:
- An **ODS** shows how a machine actually vibrates at a specific running frequency (for example, $1\times$ shaft speed) under its real operating forces, measured using accelerometers alone with no measured force input. An ODS is a forced superposition of all modes excited at that frequency and depends on where the operating forces act.
- An **EMA mode shape** is an intrinsic structural property (an eigenvector of $[M]^{-1}[K]$) extracted from measured FRFs that holds regardless of the applied force pattern.

### 3.3 Modal Assurance Criterion (MAC)

To compare an experimentally measured mode shape $\boldsymbol{\psi}_A$ against a finite element prediction $\boldsymbol{\psi}_B$ (or to check whether two experimental modes are distinct rather than spatially aliased), engineers compute the **Modal Assurance Criterion (MAC)** *(Ewins, Sec. 5.5, pp. 422 to 428; Avitabile, Ch. 6, pp. 240 to 248)*:

$$\text{MAC}(\boldsymbol{\psi}_A, \boldsymbol{\psi}_B) = \frac{\left|\boldsymbol{\psi}_A^H \boldsymbol{\psi}_B\right|^2}{\left(\boldsymbol{\psi}_A^H \boldsymbol{\psi}_A\right)\left(\boldsymbol{\psi}_B^H \boldsymbol{\psi}_B\right)}$$

where superscript $H$ denotes the complex-conjugate transpose (for real normal modes, $\boldsymbol{\psi}_A^H \boldsymbol{\psi}_B = \boldsymbol{\psi}_A^T \boldsymbol{\psi}_B$). MAC behaves like the squared cosine of the angle between two vectors:
- $\text{MAC} = 1.00$: the two mode shapes are perfectly collinear (identical up to a scalar multiplier). In practice, $\text{MAC} \ge 0.90$ indicates strong experimental-to-FEA correlation, and $\text{MAC} \ge 0.80$ is generally acceptable on complex welded assemblies.
- $\text{MAC} \approx 0.00$ (typically $< 0.10$ off-diagonal): the two mode shapes are linearly independent. Large off-diagonal MAC values ($> 0.25$) in an Auto-MAC matrix (comparing experimental modes against themselves) indicate **spatial aliasing**, meaning too few accelerometer locations were measured to distinguish two different mode shapes.

> [!tip] Quick fact
> MAC is a purely geometric vector correlation and does **not** include the mass matrix $[M]$. Two truly $M$-orthogonal mode shapes can have a small non-zero MAC if mass is unevenly distributed across the measured DOFs; full mass-weighted orthogonality requires the Pseudo-Orthogonality Check ($\boldsymbol{\psi}_{\text{exp}}^T [M_{\text{FEA}}] \boldsymbol{\psi}_{\text{FEA}}$).

![[ema-03-nyquist-circle-and-mac.webp|480]]
*(a) Nyquist modal circle of a lightly damped SDOF receptance showing maximum bin spacing at resonance $\omega_r$, half-power points $\omega_1$ and $\omega_2$, and circle diameter $D_r$; (b) $3 \times 3$ MAC matrix heatmap showing strong diagonal correlation ($\text{MAC} > 0.91$) and low off-diagonal cross-talk ($< 0.04$) between experimental and FEA modes.*

> [!example] Worked Example 3. Damping correction and MAC validation (Avitabile, Ch. 5 to 6)
> An impact modal test on a four-station beam uses capture duration $T = 1.60\ \text{s}$ with an exponential window decaying to $2\%$ ($0.02$) at $t = T$. Around Mode 1 ($f_r = 82.50\ \text{Hz}$), the $-3\ \text{dB}$ half-power frequencies are $f_1 = 81.18\ \text{Hz}$ and $f_2 = 83.82\ \text{Hz}$. The extracted real mode-shape vector at the four stations is $\boldsymbol{\psi}_{\text{exp}} = [0.42,\ 0.98,\ 0.94,\ 0.39]^T$. An FEA model predicts Mode 1 as $\boldsymbol{\psi}_{\text{FEA},1} = [0.45,\ 1.00,\ 1.00,\ 0.45]^T$ and Mode 2 as $\boldsymbol{\psi}_{\text{FEA},2} = [0.85,\ 0.50,\ -0.50,\ -0.85]^T$. Determine: (a) the measured damping ratio $\zeta_{\text{meas}}$ and the true window-corrected damping ratio $\zeta_{\text{true}}$, and (b) $\text{MAC}(\boldsymbol{\psi}_{\text{exp}}, \boldsymbol{\psi}_{\text{FEA},1})$ and $\text{MAC}(\boldsymbol{\psi}_{\text{exp}}, \boldsymbol{\psi}_{\text{FEA},2})$.
>
> **Basis.** Half-power bandwidth relation for light damping; exponential window bias correction $\zeta_{\text{true}} = \zeta_{\text{meas}} - \sigma_w/\omega_r$; real-mode MAC formula.
>
> **Step 1. Compute measured half-power damping and subtract exponential-window damping.**
> $$\zeta_{\text{meas}} = \frac{f_2 - f_1}{2 f_r} = \frac{83.82\ \text{Hz} - 81.18\ \text{Hz}}{2(82.50\ \text{Hz})} = \frac{2.64}{165.0} = 0.01600\ (1.600\%)$$
> $$\tau = \frac{-T}{\ln(0.02)} = \frac{-1.60\ \text{s}}{-3.9120} = 0.4090\ \text{s}, \qquad \sigma_w = \frac{1}{\tau} = 2.4450\ \text{s}^{-1}$$
> $$\omega_r = 2\pi(82.50\ \text{Hz}) = 518.36\ \text{rad/s}$$
> $$\Delta\zeta = \frac{\sigma_w}{\omega_r} = \frac{2.4450\ \text{s}^{-1}}{518.36\ \text{rad/s}} = 0.00472\ (0.472\%)$$
> $$\zeta_{\text{true}} = \zeta_{\text{meas}} - \Delta\zeta = 0.01600 - 0.00472 = 0.01128\ (1.128\%)$$
> Notice that failing to remove the exponential window would overstate structural damping by $42\%$.
>
> **Step 2. Compute MAC against FEA Mode 1 and FEA Mode 2.**
> $$\boldsymbol{\psi}_{\text{exp}}^T \boldsymbol{\psi}_{\text{exp}} = 0.42^2 + 0.98^2 + 0.94^2 + 0.39^2 = 0.1764 + 0.9604 + 0.8836 + 0.1521 = 2.1725$$
> $$\boldsymbol{\psi}_{\text{FEA},1}^T \boldsymbol{\psi}_{\text{FEA},1} = 0.45^2 + 1.00^2 + 1.00^2 + 0.45^2 = 2.4050$$
> $$\boldsymbol{\psi}_{\text{exp}}^T \boldsymbol{\psi}_{\text{FEA},1} = (0.42)(0.45) + (0.98)(1.00) + (0.94)(1.00) + (0.39)(0.45) = 2.2845$$
> $$\text{MAC}(\boldsymbol{\psi}_{\text{exp}}, \boldsymbol{\psi}_{\text{FEA},1}) = \frac{(2.2845)^2}{(2.1725)(2.4050)} = \frac{5.2189}{5.2249} = 0.9989$$
> For FEA Mode 2:
> $$\boldsymbol{\psi}_{\text{FEA},2}^T \boldsymbol{\psi}_{\text{FEA},2} = 0.85^2 + 0.50^2 + (-0.50)^2 + (-0.85)^2 = 1.9450$$
> $$\boldsymbol{\psi}_{\text{exp}}^T \boldsymbol{\psi}_{\text{FEA},2} = (0.42)(0.85) + (0.98)(0.50) + (0.94)(-0.50) + (0.39)(-0.85) = 0.0455$$
> $$\text{MAC}(\boldsymbol{\psi}_{\text{exp}}, \boldsymbol{\psi}_{\text{FEA},2}) = \frac{(0.0455)^2}{(2.1725)(1.9450)} = \frac{0.00207}{4.2255} = 0.0005$$
>
> > [!success] Answer
> > (a) $\zeta_{\text{meas}} = 1.600\%$; after subtracting $\Delta\zeta = 0.472\%$, the true structural damping is $\zeta_{\text{true}} = 1.128\%$.
> > (b) $\text{MAC}(\boldsymbol{\psi}_{\text{exp}}, \boldsymbol{\psi}_{\text{FEA},1}) = 0.9989$ (confirmed match); $\text{MAC}(\boldsymbol{\psi}_{\text{exp}}, \boldsymbol{\psi}_{\text{FEA},2}) = 0.0005$ (orthogonal mode).

## 4. Piezoelectric accelerometer physics, mounting dynamics, and signal conditioning

Inside every industrial piezoelectric accelerometer sits a small seismic mass preloaded against a quartz or lead-zirconate-titanate (PZT) ceramic crystal sealed inside a stainless-steel housing. When the machine casing accelerates, the seismic mass applies an inertial force $F = m_{\text{seismic}} a$ to the crystal. That force displaces an electric charge $q = d\,F$ proportional to acceleration. Although the prerequisite pack introduced the accelerometer's internal SDOF band, field measurements frequently fail not because of the crystal itself, but because of how the sensor is wired, mounted to the housing, or driven into electrical saturation. *(Brandt, Ch. 6, pp. 117 to 132; Randall, Sec. 2.2, pp. 24 to 34)*

### 4.1 Crystal geometry and charge-mode vs. IEPE/ICP conditioning

Piezoelectric accelerometers use two main internal geometries:
- **Shear-mode design:** The seismic mass is bonded to the side of a piezoelectric crystal mounted on a center post, so axial acceleration puts the crystal in pure shear. Shear-mode sensors strongly reject **base strain** (housing bending under thermal or bolt loads) and **thermal transients** (pyroelectric drift from sudden airflow or hot oil splashes). That immunity makes shear-mode designs the industrial standard.
- **Compression-mode design:** The seismic mass sits directly atop a crystal disc bolted to the sensor base. Compression designs offer very high stiffness and ruggedness for shock testing, though they are more sensitive to base bending and temperature swings.

Conditioning the tiny picocoulomb charge separates accelerometers into two electrical classes:

| Feature | Charge-mode accelerometer | IEPE / ICP accelerometer |
|---|---|---|
| **Internal electronics** | None (pure passive crystal) | Built-in MOSFET impedance converter inside sensor |
| **Excitation supply** | None at sensor; requires external charge amplifier | Constant-current DC supply ($2\text{ to }20\ \text{mA}$, $18\text{ to }30\ \text{V}$ compliance) |
| **Output impedance & cable** | Very high ($> 10^9\ \Omega$); needs expensive low-noise coaxial cable (triboelectric noise if cable whips) | Low ($< 100\ \Omega$); standard coaxial or twisted-pair cable up to hundreds of meters |
| **Temperature ceiling** | Very high ($250^\circ\text{C}\text{ to }650^\circ\text{C}$, turbine casings, exhaust manifolds) | Limited by internal silicon electronics (typically $120^\circ\text{C}$, special grades to $175^\circ\text{C}$) |
| **Typical industrial sensitivity** | $10\text{ to }100\ \text{pC/}g$ | $100\ \text{mV/}g$ (general machinery), $10\ \text{mV/}g$ (high-shock/gearbox), $500\ \text{mV/}g$ (low-speed) |

> [!info] IEPE (Integrated Electronics Piezo-Electric)
> **IEPE** (also sold under trade names ICP, DeltaTron, and Isotron) places a micro-amplifier inside the accelerometer housing powered over the same two-wire cable that carries the AC vibration signal riding on a DC bias voltage (typically $8\text{ to }12\ \text{V}$).
>
> Monitoring the DC bias voltage gives instant built-in diagnostics: $0\ \text{V}$ indicates a shorted cable, full supply voltage ($24\ \text{V}$) indicates an open circuit, and steady $12\ \text{V}$ confirms a healthy sensor.
>
> *(Brandt, Sec. 6.3, pp. 122 to 126)*

### 4.2 Mounting stiffness, mounted resonance, and usable bandwidth

An accelerometer's published natural frequency ($25\text{ to }50\ \text{kHz}$) applies **only** when the sensor is bolted rigidly onto a flat, smooth, machined steel surface with a threaded stud and a thin film of silicone grease. Any softer attachment introduces an interface stiffness $k_{\text{mount}}$ in series with the housing, turning the whole accelerometer mass $m_{\text{acc}}$ into a new SDOF oscillator whose **mounted natural frequency** drops sharply *(Brandt, Sec. 6.4, pp. 127 to 130; Randall, Sec. 2.2.2, pp. 26 to 28)*:

$$f_{\text{mount}} = \frac{1}{2\pi}\sqrt{\frac{k_{\text{mount}}}{m_{\text{acc}}}}$$

Because piezoelectric crystals and steel mounts have very low damping ($\zeta \approx 0.01\text{ to }0.05$), the SDOF transmissibility $M(r) = 1/\sqrt{(1-r^2)^2 + (2\zeta r)^2}$ climbs rapidly as frequency ratio $r = f / f_{\text{mount}}$ approaches $1$:
- **$\pm 5\%$ flat accuracy ($+0.42\ \text{dB}$):** $1/(1-r^2) \le 1.05 \implies r \le 0.218 \approx 0.22$, so $f_{\max,5\%} \approx 0.22\,f_{\text{mount}}$.
- **$\pm 10\%$ flat accuracy ($+0.83\ \text{dB}$):** $1/(1-r^2) \le 1.10 \implies r \le 0.302 \approx 0.30$, so $f_{\max,10\%} \approx 0.30\,f_{\text{mount}}$.

| Mounting method | Typical $f_{\text{mount}}$ (35 g sensor) | Usable $\pm 10\%$ upper frequency | Engineering trade-off |
|---|---|---|---|
| **Threaded stud + thin grease** | $20\text{ to }30\ \text{kHz}$ | $6\text{ to }10\ \text{kHz}+$ | Permanent; highest repeatability and high-frequency bearing/gear reach |
| **Cyanoacrylate / structural epoxy** | $10\text{ to }15\ \text{kHz}$ | $3\text{ to }5\ \text{kHz}$ | Good semi-permanent option where drilling/tapping is forbidden |
| **Flat rare-earth magnet (smooth surface)** | $4\text{ to }7\ \text{kHz}$ | $1.2\text{ to }2.2\ \text{kHz}$ | Fast route collection; paint or rust cuts $k_{\text{mount}}$ in half |
| **Dual-rail (2-pole) magnet (curved housing)** | $2\text{ to }3.5\ \text{kHz}$ | $600\text{ to }1000\ \text{Hz}$ | Rocks on curved bearing caps; avoid for high-frequency gear/bearing spectra |
| **Handheld stinger probe** | $0.8\text{ to }1.5\ \text{kHz}$ | $250\text{ to }500\ \text{Hz}$ | Unrepeatable hand pressure; acceptable only for quick low-frequency screening |

### 4.3 Practical field distortions: transverse sensitivity and IEPE overload

Two non-ideal effects frequently corrupt field spectra:
1. **Transverse (cross-axis) sensitivity:** Imperfect crystal alignment produces a small output ($1\%\text{ to }5\%$ of axial sensitivity) from vibration perpendicular to the sensor axis. On a machine with severe vertical vibration, a horizontal sensor can pick up fake cross-talk unless aligned carefully.
2. **IEPE saturation and "ski-slope" overload:** A standard $100\ \text{mV/}g$ IEPE sensor with a $\pm 5\ \text{V}$ linear output swing clips at $50\ g$ peak. Even if the steady-state $1\times$ vibration is tiny, sharp metal-to-metal bearing impacts or gear tooth slaps can hit $80\text{ to }200\ g$ at the sensor's $25\ \text{kHz}$ internal resonance and saturate the internal MOSFET amplifier. As the AC coupling capacitor discharges back to its $12\ \text{V}$ bias, it injects a huge slow exponential recovery transient into the time record. In the FFT, that transient appears as a massive fake ramp rising steeply toward $0\ \text{Hz}$ called the **ski-slope effect** (amplified further if integrated to velocity). Fixing IEPE saturation requires switching to a lower-sensitivity sensor ($10\ \text{mV/}g$, linear to $500\ g$) or adding a mechanical low-pass filter pad.

> [!tip] Quick fact
> A steep, smooth ramp rising toward $0\ \text{Hz}$ in a bearing-housing FFT (the **ski-slope effect**) is almost never real low-frequency machine vibration. It signals either IEPE amplifier saturation from high-frequency impacts, a thermal transient on the crystal, or numerical integration of low-frequency sensor noise.

![[ema-04-accelerometer-mounting-frf.webp|480]]
*Frequency response deviation (dB vs. frequency) for a $35\ \text{g}$ piezoelectric accelerometer under four mounting methods, showing the $\pm 10\%$ flat bandwidth band and the $+76\%$ ($+4.9\ \text{dB}$) amplification error produced when a flat magnet measures a $2.8\ \text{kHz}$ gear-mesh harmonic.*

> [!example] Worked Example 4. Accelerometer mounting resonance and IEPE headroom audit (Brandt, Ch. 6)
> A $35\ \text{g}$ industrial IEPE accelerometer ($S = 100\ \text{mV/}g$, linear output swing $\pm 5.0\ \text{V}$, mounting damping $\zeta = 0.03$) is used to monitor a high-speed gearbox with a gear-mesh frequency of $\text{GMF} = 2800\ \text{Hz}$. Contact mechanics tests give an effective interface stiffness of $k_{\text{stud}} = 8.5 \times 10^8\ \text{N/m}$ for a threaded stud and $k_{\text{mag}} = 2.5 \times 10^7\ \text{N/m}$ for a flat magnet on painted steel. Determine: (a) the mounted natural frequency $f_{\text{mount}}$ and $\pm 10\%$ usable upper frequency for both mounts, (b) the percentage amplitude error at $\text{GMF} = 2800\ \text{Hz}$ for each mount, and (c) whether this $100\ \text{mV/}g$ sensor will clip during a $65\ g$ peak impact spike, and what sensitivity should replace it.
>
> **Basis.** SDOF mounting model $f_{\text{mount}} = \frac{1}{2\pi}\sqrt{k_{\text{mount}}/m_{\text{acc}}}$; exact SDOF magnification $M(r) = 1/\sqrt{(1-r^2)^2 + (2\zeta r)^2}$; IEPE linear swing $\pm 5.0\ \text{V}$.
>
> **Step 1. Compute mounted natural frequencies and $\pm 10\%$ flat limits.**
> $$m_{\text{acc}} = 35\ \text{g} = 0.035\ \text{kg}$$
> $$f_{\text{mount,stud}} = \frac{1}{2\pi}\sqrt{\frac{8.5 \times 10^8\ \text{N/m}}{0.035\ \text{kg}}} = 24{,}803\ \text{Hz} = 24.80\ \text{kHz}$$
> $$f_{10\%,\text{stud}} = 0.3015\,f_{\text{mount,stud}} = 0.3015(24{,}803\ \text{Hz}) = 7478\ \text{Hz} = 7.48\ \text{kHz}$$
> $$f_{\text{mount,mag}} = \frac{1}{2\pi}\sqrt{\frac{2.5 \times 10^7\ \text{N/m}}{0.035\ \text{kg}}} = 4254\ \text{Hz} = 4.25\ \text{kHz}$$
> $$f_{10\%,\text{mag}} = 0.3015\,f_{\text{mount,mag}} = 0.3015(4254\ \text{Hz}) = 1283\ \text{Hz} = 1.28\ \text{kHz}$$
>
> **Step 2. Evaluate amplitude error at $\text{GMF} = 2800\ \text{Hz}$.**
> For the stud mount ($r_{\text{stud}} = 2800 / 24{,}803 = 0.1129$):
> $$M_{\text{stud}} = \frac{1}{\sqrt{(1 - 0.1129^2)^2 + (2 \times 0.03 \times 0.1129)^2}} = 1.0129\ (+1.29\%\ \text{error})$$
> For the flat magnet ($r_{\text{mag}} = 2800 / 4254 = 0.6583$):
> $$M_{\text{mag}} = \frac{1}{\sqrt{(1 - 0.6583^2)^2 + (2 \times 0.03 \times 0.6583)^2}} = 1.760\ (+76.0\%\ \text{error})$$
> The magnet exaggerates the true gear-mesh amplitude by $+76\%$ because $2800\ \text{Hz}$ rides partway up the magnet's $4.25\ \text{kHz}$ resonance skirt.
>
> **Step 3. Check IEPE linear voltage headroom during a $65\ g$ impact.**
> $$V_{\text{pk}} = S \cdot a_{\text{pk}} = (0.100\ \text{V/}g)(65\ g) = 6.50\ \text{V} > 5.0\ \text{V}$$
> The $100\ \text{mV/}g$ sensor saturates and clips above $50\ g$ and triggers ski-slope distortion. Switching to a $10\ \text{mV/}g$ high-shock IEPE accelerometer reduces the peak swing to $(0.010\ \text{V/}g)(65\ g) = 0.65\ \text{V}$ (full linear range $500\ g$).
>
> > [!success] Answer
> > (a) Stud mount: $f_{\text{mount}} = 24.80\ \text{kHz}$, $f_{10\%} = 7.48\ \text{kHz}$. Flat magnet: $f_{\text{mount}} = 4.25\ \text{kHz}$, $f_{10\%} = 1.28\ \text{kHz}$.
> > (b) At $2800\ \text{Hz}$, stud error is $+1.29\%$ (acceptable); magnet error is $+76.0\%$ (unacceptable).
> > (c) The $100\ \text{mV/}g$ sensor clips ($6.50\ \text{V} > 5.0\ \text{V}$); replace with a $10\ \text{mV/}g$ sensor ($0.65\ \text{V}$ peak).

## 5. Advanced accelerometer signal processing: windowing, averaging, integration, and envelope demodulation

The prerequisite pack established the baseline FFT parameters ($f_s = 2.56 F_{\max}$, $\Delta f = 1/T$, Hanning windowing, and Parseval RMS summation). In real rotating machinery diagnostics, raw FFT spectra still miss two critical problems: window functions attenuate spectral amplitudes unless scaled with the correct factor, and early bearing-fault impacts sit buried under $20\text{ to }40\ \text{dB}$ of stronger shaft unbalance and gear-mesh vibration. Four advanced DSP tools solve these problems directly. *(Brandt, Ch. 9 to 10, pp. 185 to 252; Randall, Ch. 3 to 4, pp. 61 to 165)*

### 5.1 Window correction factors (ACF, ECF, ENBW) and averaging

Multiplying a time block $x[n]$ by a tapered window $w[n]$ suppresses spectral leakage, but it also removes part of the signal's amplitude and energy near both ends of the block. You must restore the true physical scale using **two different correction factors** depending on whether you are reading a discrete periodic tone or broadband random noise *(Brandt, Sec. 9.3, pp. 196 to 204)*:

1. **Amplitude Correction Factor ($\text{ACF}$):** Restores the true peak amplitude of a single narrowband sinusoidal tone (such as $1\times$ shaft unbalance or GMF):
   $$\text{ACF} = \frac{1}{\bar{w}} = \frac{N}{\sum_{n=0}^{N-1} w[n]}$$
2. **Energy Correction Factor ($\text{ECF}$):** Restores the true total RMS energy and Power Spectral Density (PSD, in $g^2/\text{Hz}$) of broadband random noise or multi-line RMS integration:
   $$\text{ECF} = \frac{1}{w_{\text{rms}}} = \sqrt{\frac{N}{\sum_{n=0}^{N-1} w[n]^2}}$$
3. **Equivalent Noise Bandwidth ($\text{ENBW}$):** Measures how much wider the window's main lobe is compared to an ideal rectangular bin of width $\Delta f$:
   $$\text{ENBW} = \frac{\text{ACF}^2}{\text{ECF}^2} = \frac{N \sum w[n]^2}{\left(\sum w[n]\right)^2}\quad (\text{in bins})$$

| Window type | $\text{ACF}$ (tones) | $\text{ECF}$ (broadband RMS) | $\text{ENBW}$ (bins) | Highest sidelobe | Primary use |
|---|---|---|---|---|---|
| **Rectangular (Uniform)** | $1.000$ | $1.000$ | $1.000$ | $-13\ \text{dB}$ | Transients decaying inside $T$, burst random, order-tracked synchronous signals |
| **Hann (Hanning)** | $2.000$ | $1.633$ ($\sqrt{8/3}$) | $1.500$ | $-32\ \text{dB}$ | General-purpose rotating machinery FFT and random PSD |
| **Flat-top** | $4.639$ (5-term) | $2.390$ | $3.770$ | $-93\ \text{dB}$ | Precision single-tone amplitude calibration (worst frequency resolution) |

To reduce random variance in broadband spectra without wasting the data tapered out at window edges, **Welch's method** divides a long recording into overlapping blocks ($50\%$ overlap for Hann recovers nearly all edge data; $67\%$ overlap gives maximum variance reduction) and averages their power spectra.

When isolating a specific gear or rotor in a noisy multi-shaft gearbox, **Time-Synchronous Averaging (TSA)** resamples the vibration waveform using a once-per-revolution tachometer pulse so every block spans exactly one shaft revolution, then averages $M$ revolutions directly in the **time domain** *(Randall, Sec. 3.4, pp. 81 to 88)*. Uncorrelated noise and vibration from other shafts (running at non-integer speed ratios) average toward zero, boosting the synchronous signal-to-noise ratio by $\sqrt{M}$ ($10\log_{10} M\ \text{dB}$).

### 5.2 Frequency-domain integration and low-frequency noise blow-up

Because ISO 20816-3:2022 rates machinery in RMS **velocity** ($\text{mm/s}$) while industrial sensors measure **acceleration** ($\text{m/s}^2$), analyzers integrate acceleration numerically in the frequency domain:

$$V(f) = \frac{A(f)}{j\,2\pi f}, \qquad X(f) = \frac{A(f)}{-(2\pi f)^2}$$

Look at the denominator as $f \to 0$: dividing by $2\pi f$ (or $4\pi^2 f^2$ for displacement) **massively amplifies any tiny DC offset or low-frequency accelerometer noise floor**. A harmless $0.002\ \text{m/s}^2$ noise floor at $1\ \text{Hz}$ integrates to $0.32\ \text{mm/s}$ velocity and $50.7\ \mu\text{m}$ displacement, whereas the exact same noise at $10\ \text{Hz}$ produces only $0.032\ \text{mm/s}$ and $0.51\ \mu\text{m}$ ($100\times$ smaller displacement error). Every industrial analyzer therefore applies a steep **high-pass filter** (typically $f_{\text{hp}} = 2\ \text{Hz}$ for slow machines or $10\ \text{Hz}$ for standard $>600\ \text{rpm}$ machines) before integrating acceleration to velocity or displacement.

### 5.3 Hilbert transform envelope demodulation, cepstrum, and spectral kurtosis

When a rolling element strikes a microscopic Stage 2 spall on a bearing outer race at rate $\text{BPFO}$, the impact pulse is razor-thin in time and tiny in energy. In a standard low-frequency FFT ($0\text{ to }1\ \text{kHz}$), that tiny BPFO line sits buried beneath shaft unbalance and electrical noise. However, each sharp impact rings the bearing housing's high-frequency **structural resonance** (typically $2\text{ to }20\ \text{kHz}$, where low-frequency machine noise is absent), producing an amplitude-modulated (AM) high-frequency burst repeating at $\text{BPFO}$.

**Envelope demodulation** strips away the high-frequency carrier and exposes the hidden low-frequency fault repetition rate in four steps *(Randall, Sec. 3.6, pp. 96 to 112)*:
1. **Bandpass filter:** Filter the raw acceleration around the excited high-frequency structural resonance (chosen via **Spectral Kurtosis / Kurtogram**, which automatically locates the frequency band with the sharpest impulsive spikes). The filter bandwidth $B$ must be at least $6\times$ to $8\times$ the target fault frequency (to pass $\pm 3\text{ to }4$ modulation harmonics cleanly) while staying well above strong gear-mesh harmonics.
2. **Analytic signal via Hilbert transform:** Compute the $90^\circ$-phase-shifted Hilbert transform $\hat{x}_{\text{bp}}(t) = \mathcal{H}\{x_{\text{bp}}(t)\}$ and form the complex analytic signal $z(t) = x_{\text{bp}}(t) + j\,\hat{x}_{\text{bp}}(t)$.
3. **Envelope extraction:** Take the instantaneous magnitude $e(t) = |z(t)| = \sqrt{x_{\text{bp}}(t)^2 + \hat{x}_{\text{bp}}(t)^2}$ (or squared envelope $e^2(t) = |z(t)|^2$, which avoids square-root nonlinear harmonics) and remove its DC mean.
4. **Envelope FFT (Squared Envelope Spectrum, SES):** Take the FFT of $e(t)$ or $e^2(t)$. Sharp peaks immediately emerge at $\text{BPFO}$ (or $\text{BPFI}$ with $1\times$ shaft-speed sidebands due to load-zone passage) and its harmonics.

> [!info] Power cepstrum (quefrency analysis)
> The **power cepstrum** is the inverse Fourier transform of the logarithm of the power spectrum, $C_p(\tau) = \left|\mathcal{F}^{-1}\{\ln G_{xx}(f)\}\right|^2$, plotted against **quefrency** $\tau$ (in seconds).
>
> Because taking the logarithm turns a product of sidebands into a periodic ripple across the spectrum, the cepstrum combines an entire family of equally spaced gearbox sidebands (spaced by $\Delta f = f_{\text{shaft}}$) into a single sharp peak ("rahmonic") at $\tau = 1/f_{\text{shaft}}$, making it ideal for spotting early gear tooth cracks in multi-stage gearboxes.
>
> *(Randall, Sec. 3.5, pp. 88 to 95)*

> [!tip] Quick fact
> For an inner-race bearing defect ($\text{BPFI}$), the spall rotates in and out of the radial load zone once per shaft revolution, amplitude-modulating the impacts at $1\times f_r$. In the envelope spectrum, **$\text{BPFO}$ appears as clean harmonics with no sidebands**, whereas **$\text{BPFI}$ appears flanked by $\pm 1\times f_r$ sidebands**.

![[ema-05-envelope-demodulation-pipeline.webp|480]]
*Four-stage Hilbert envelope demodulation pipeline on a simulated bearing outer-race defect ($\text{BPFO} = 107.4\ \text{Hz}$): (a) raw acceleration dominated by $30\ \text{Hz}$ shaft vibration and broadband noise; (b) $5.0\text{ to }8.0\ \text{kHz}$ bandpass-filtered signal isolating the $6.5\ \text{kHz}$ resonant bursts; (c) Hilbert analytic envelope $e(t)$; (d) envelope spectrum clearly exposing $1\times$ through $4\times\ \text{BPFO}$.*

> [!example] Worked Example 5. Window scaling, integration noise floor, and envelope filter sizing (Brandt, Ch. 9; Randall, Ch. 3)
> An analyst acquires an accelerometer signal using a Hann window ($\text{ACF} = 2.000$, $\text{ECF} = 1.633$) with frequency resolution $\Delta f = 0.50\ \text{Hz}$. (a) An uncorrected FFT bin at a pure $50\ \text{Hz}$ tone reads $0.420\ g\ \text{pk}$, and an uncorrected broadband random noise bin reads mean-square $2.50 \times 10^{-5}\ g^2$; compute the true corrected tone peak amplitude and the true broadband PSD (in $g^2/\text{Hz}$). (b) If the accelerometer has a flat noise floor of $a_{\text{noise}} = 0.0020\ \text{m/s}^2\ \text{rms}$ per bin, compare the fake velocity and displacement errors created by integrating that noise at $f = 1.0\ \text{Hz}$ versus $f = 10.0\ \text{Hz}$. (c) For a bearing with $\text{BPFO} = 107.4\ \text{Hz}$ exciting a $6.5\ \text{kHz}$ housing resonance, determine the minimum bandpass filter width $B_{\min}$ needed to pass up to the $3\text{rd}$ BPFO harmonic sidebands cleanly.
>
> **Basis.** Hann window $\text{ACF} = 2.000$ (applied to narrowband amplitude) and $\text{ECF} = \sqrt{8/3} = 1.633$ (applied to broadband RMS, so $\text{ECF}^2 = 8/3$ scales mean-square power); frequency-domain integration $v = a/\omega$ and $x = a/\omega^2$.
>
> **Step 1. Apply Hann ACF and ECF corrections.**
> $$a_{\text{true,pk}} = a_{\text{raw,pk}} \times \text{ACF} = (0.420\ g)(2.000) = 0.840\ g\ \text{pk}$$
> $$\text{PSD}_{\text{true}} = \frac{(\text{MS}_{\text{raw}}) \times \text{ECF}^2}{\Delta f} = \frac{(2.50 \times 10^{-5}\ g^2)(8/3)}{0.50\ \text{Hz}} = 1.333 \times 10^{-4}\ g^2/\text{Hz}$$
>
> **Step 2. Compare integration noise amplification at $1.0\ \text{Hz}$ vs. $10.0\ \text{Hz}$.**
> At $f = 1.0\ \text{Hz}$ ($\omega = 2\pi(1.0) = 6.283\ \text{rad/s}$):
> $$v_{\text{err}}(1\ \text{Hz}) = \frac{0.0020\ \text{m/s}^2}{6.283\ \text{rad/s}} = 3.183 \times 10^{-4}\ \text{m/s} = 0.318\ \text{mm/s}$$
> $$x_{\text{err}}(1\ \text{Hz}) = \frac{0.0020\ \text{m/s}^2}{(6.283\ \text{rad/s})^2} = 5.066 \times 10^{-5}\ \text{m} = 50.7\ \mu\text{m}$$
> At $f = 10.0\ \text{Hz}$ ($\omega = 2\pi(10.0) = 62.83\ \text{rad/s}$):
> $$v_{\text{err}}(10\ \text{Hz}) = \frac{0.0020\ \text{m/s}^2}{62.83\ \text{rad/s}} = 0.0318\ \text{mm/s} \quad (10\times\ \text{smaller})$$
> $$x_{\text{err}}(10\ \text{Hz}) = \frac{0.0020\ \text{m/s}^2}{(62.83\ \text{rad/s})^2} = 0.507\ \mu\text{m} \quad (100\times\ \text{smaller})$$
>
> **Step 3. Size the envelope bandpass filter width.**
> Amplitude modulation at $3\times \text{BPFO}$ creates upper and lower sidebands spanning $\pm 3\,\text{BPFO}$ around the $6.5\ \text{kHz}$ carrier:
> $$B_{\min} = 2 \times (3\,\text{BPFO}) = 6(107.4\ \text{Hz}) = 644.4\ \text{Hz}$$
> A practical bandpass filter from $5.0\ \text{kHz}$ to $8.0\ \text{kHz}$ ($B = 3000\ \text{Hz}$) comfortably captures the $6.5\ \text{kHz}$ resonance and its first four BPFO harmonics while rejecting low-frequency shaft noise.
>
> > [!success] Answer
> > (a) Corrected tone amplitude $= 0.840\ g\ \text{pk}$; corrected broadband $\text{PSD} = 1.333 \times 10^{-4}\ g^2/\text{Hz}$.
> > (b) At $1.0\ \text{Hz}$, noise integrates to $0.318\ \text{mm/s}$ and $50.7\ \mu\text{m}$; at $10.0\ \text{Hz}$, it drops to $0.032\ \text{mm/s}$ and $0.51\ \mu\text{m}$ (showing why a $10\ \text{Hz}$ high-pass filter is essential).
> > (c) $B_{\min} = 644.4\ \text{Hz}$ (practical selection: $5.0\text{ to }8.0\ \text{kHz}$).

## 6. Acoustic emission (AE) physics, stress-wave propagation, and instrumentation

Vibration accelerometers measure bulk macroscopic shaking of a machine casing between $1\ \text{Hz}$ and $20\ \text{kHz}$. By the time a bearing raceway or pressure-vessel wall shakes strongly enough to show up in an ISO 20816 velocity spectrum, a macroscopic crack or spall has already formed. **Acoustic Emission (AE)** operates on a completely different physical scale: when a stressed metal or composite experiences localized irreversible deformation (micro-crack advance, dislocation pile-up breakaway, metal-to-metal asperity rubbing, cavitation bubble collapse, or turbulent leak jetting), stored elastic strain energy snaps free in microseconds, launching high-frequency **transient elastic stress waves** ($20\ \text{kHz}$ to $1\ \text{MHz}$, typically $100\text{ to }300\ \text{kHz}$ in industrial steel hardware) outward through the solid material. A passive piezoelectric AE sensor clamped to the surface listens directly to those stress waves, far above the frequency range of mechanical vibration. *(Grosse et al., Ch. 2, pp. 17 to 42; ISO 22096:2007; ASTM E1316)*

### 6.1 Kaiser effect and Felicity ratio

Because AE comes from irreversible local plastic deformation or crack growth, a sound structure remembers its prior maximum stress history *(Grosse et al., Sec. 2.2, pp. 24 to 28; ASTM E1316)*:
- **Kaiser effect:** If an undamaged metallic specimen is loaded to stress or pressure $P_{\max,\text{prev}}$, unloaded, and reloaded, **little or no new AE occurs until the reload exceeds $P_{\max,\text{prev}}$**. The localized high-stress sites already yielded on the first cycle and remain quiet until new unyielded material is pushed past its threshold.
- **Felicity effect and Felicity ratio ($F_R$):** In damaged metals with active fatigue cracks or in fiber-reinforced polymer (FRP) pressure vessels with delaminations, significant AE resumes **below** the previous peak load. The **Felicity ratio** quantifies this breakdown of the Kaiser effect:
  $$F_R = \frac{P_{\text{AE,onset}}}{P_{\max,\text{prev}}}$$
  A value $F_R \ge 1.0$ obeys the Kaiser effect (undamaged); $F_R < 0.95$ signals structural degradation or active flaw growth and is an explicit rejection criterion in ASME Section V Article 11/12 pressure-vessel AE proof tests.

> [!info] Acoustic emission (AE)
> **Acoustic emission** is the class of phenomena whereby transient elastic stress waves are generated by the rapid release of energy from localized sources within or on the surface of a material under stress, friction, impact, or leakage.
>
> Unlike ultrasonic NDT (which actively pulses sound into a part and looks for echoes from static flaws), AE is strictly **passive** and detects only **active** growing defects, leaks, or rubbing contacts under operating or proof load.
>
> *(ISO 22096:2007, Sec. 3.1; ASTM E1316)*

### 6.2 Elastic stress-wave modes, wave speeds, and attenuation

Acoustic emission energy travels through solids in distinct elastic wave modes whose velocities depend on Young's modulus $E$, Poisson's ratio $\nu$, and density $\rho$ *(Grosse et al., Ch. 3, pp. 45 to 68)*:

1. **Longitudinal (P-wave / compressional wave):** Particle motion is parallel to wave propagation; fastest mode (arrives first at the sensor):
   $$c_L = \sqrt{\frac{E(1-\nu)}{\rho(1+\nu)(1-2\nu)}}$$
2. **Transverse (S-wave / shear wave):** Particle motion is perpendicular to propagation; travels at roughly $53\%$ of $c_L$ in steel:
   $$c_S = \sqrt{\frac{G}{\rho}} = \sqrt{\frac{E}{2\rho(1+\nu)}}$$
3. **Rayleigh (surface) wave:** Travels along free surfaces of thick walls ($h \gg \lambda$) with elliptical particle motion and carries the majority of energy detected by surface-mounted AE sensors. Using Viktorov's standard approximation:
   $$c_R \approx c_S\left(\frac{0.87 + 1.12\,\nu}{1 + \nu}\right) \approx 0.92\,c_S \quad (\text{for steel, }\nu \approx 0.30)$$
4. **Lamb (plate) waves:** In thin-walled pipes, storage tanks, and pressure vessels where wall thickness $h$ is comparable to wavelength $\lambda$, P- and S-waves reflect repeatedly between the inner and outer walls and combine into dispersive guided waves: a faster **symmetric (extensional) mode $S_0$** and a slower, higher-amplitude **antisymmetric (flexural) mode $A_0$** whose velocity varies with the frequency-thickness product $f \cdot h$.

As AE waves spread outward, amplitude drops due to geometric spreading ($1/\sqrt{r}$ in plates, $1/r$ in bulk 3D solids), material absorption, and **mechanical interfaces**. Every bolted flange, grease-filled bearing clearance, or gasketed joint reflects and attenuates $100\text{ to }300\ \text{kHz}$ stress waves by $10\text{ to }30\ \text{dB}$. Always mount AE sensors as close to the load-carrying path as possible (for example, directly on the bearing housing load zone, never across two bolted brackets).

### 6.3 AE sensors, preamplifiers, and Hsu-Nielsen calibration

An AE measurement chain consists of a piezoelectric AE sensor, a thin layer of **acoustic couplant** (silicone grease, vacuum grease, or ultrasonic gel to expel microscopic air gaps that would reflect $99.9\%$ of ultrasonic energy), a low-noise **preamplifier** ($40\ \text{dB}$ or $60\ \text{dB}$ gain, $100\times$ or $1000\times$ voltage amplification), a bandpass filter (typically $100\text{ to }300\ \text{kHz}$ to block mechanical vibration below $20\ \text{kHz}$), and a high-speed digitizer ($1\text{ to }10\ \text{MS/s}$).
- **Resonant AE sensors** (e.g., $150\ \text{kHz}$ peak) deliberately exploit crystal resonance to maximize sensitivity ($+15\text{ to }20\ \text{dB}$ higher output) for field condition monitoring and leak detection.
- **Wideband (flat) AE sensors** ($100\text{ kHz}$ to $1\ \text{MHz}$) add heavy backing damping to flatten the frequency response for laboratory waveform and modal-AE research, at lower sensitivity.

Before every test, technicians verify sensor coupling and channel sensitivity using the standardized **Hsu-Nielsen source (pencil-lead break)** defined in **ASTM E976** and **ISO 22096:2007**: a $0.5\ \text{mm}$ diameter **2H** graphite mechanical-pencil lead, extended $3.0 \pm 0.5\ \text{mm}$ through a Teflon guide ring (Nielsen shoe), is pressed against the steel surface at roughly $30^\circ$ until it snaps cleanly. The brittle fracture releases a sharp, repeatable step force that generates a reproducible reference AE burst (typically $85\text{ to }95\ \text{dB}_{\text{AE}}$ close to the sensor) to confirm coupling quality and measure the actual wave speed $c$ on the structure.

> [!tip] Quick fact
> AE peak amplitude is standardized in **$\text{dB}_{\text{AE}}$ referenced to $1\ \mu\text{V}$ at the preamplifier input** (sensor output): $A_{\text{dB}} = 20\log_{10}(V_{\text{peak,in}} / 1\ \mu\text{V}) = 20\log_{10}(V_{\text{peak,out}} / 1\ \mu\text{V}) - G_{\text{dB}}$. A $1\ \text{mV}$ sensor peak equals $60\ \text{dB}_{\text{AE}}$, and a $10\ \text{mV}$ sensor peak equals $80\ \text{dB}_{\text{AE}}$.

![[ema-06-ae-wave-and-kaiser-effect.webp|480]]
*(a) Anatomy of a discrete AE burst waveform showing the detection threshold, rise time (RT), peak amplitude ($A$ in $\text{dB}_{\text{AE}}$), and duration ($D$); (b) cumulative AE hits versus applied pressure illustrating the Kaiser effect ($F_R = 1.00$, undamaged) compared to early AE resumption on a damaged pressure vessel ($F_R = 0.86$, Worked Example 6).*

> [!example] Worked Example 6. Elastic wave speeds, $\text{dB}_{\text{AE}}$ conversion, and Felicity ratio (Grosse et al., Ch. 2 to 3; ISO 22096:2007)
> A carbon-steel pressure vessel ($E = 207\ \text{GPa}$, $\nu = 0.30$, $\rho = 7850\ \text{kg/m}^3$) is monitored with a $150\ \text{kHz}$ resonant AE sensor connected to a $40\ \text{dB}$ preamplifier. During a reload proof test after a previous maximum pressure of $P_{\max,\text{prev}} = 4.50\ \text{MPa}$, significant AE bursts resume at $P_{\text{AE,onset}} = 3.87\ \text{MPa}$, with one burst producing a peak voltage of $V_{\text{out}} = 0.316\ \text{V}$ at the preamplifier output. Determine: (a) the longitudinal ($c_L$), shear ($c_S$), and Rayleigh ($c_R$) elastic wave speeds in the steel wall, (b) the burst amplitude in $\text{dB}_{\text{AE}}$, and (c) the Felicity ratio $F_R$ and its structural interpretation.
>
> **Basis.** Linear isotropic elasticity wave speeds; Viktorov Rayleigh approximation; $\text{dB}_{\text{AE}}$ reference $V_{\text{ref}} = 1\ \mu\text{V}$ at preamplifier input.
>
> **Step 1. Compute $c_L$, $c_S$, and $c_R$ for carbon steel.**
> $$c_L = \sqrt{\frac{E(1-\nu)}{\rho(1+\nu)(1-2\nu)}} = \sqrt{\frac{(207 \times 10^9\ \text{Pa})(0.70)}{(7850\ \text{kg/m}^3)(1.30)(0.40)}} = \sqrt{\frac{1.449 \times 10^{11}}{4082}} = 5958\ \text{m/s}$$
> $$c_S = \sqrt{\frac{E}{2\rho(1+\nu)}} = \sqrt{\frac{207 \times 10^9\ \text{Pa}}{2(7850\ \text{kg/m}^3)(1.30)}} = \sqrt{1.0142 \times 10^7} = 3185\ \text{m/s}$$
> $$c_R \approx c_S\left(\frac{0.87 + 1.12\,\nu}{1 + \nu}\right) = (3185\ \text{m/s})\left(\frac{0.87 + 1.12(0.30)}{1.30}\right) = (3185)(0.9277) = 2954\ \text{m/s}$$
>
> **Step 2. Convert preamplifier output voltage to $\text{dB}_{\text{AE}}$.**
> A $40\ \text{dB}$ preamplifier multiplies voltage by $10^{40/20} = 100$:
> $$V_{\text{in}} = \frac{V_{\text{out}}}{10^{G_{\text{dB}}/20}} = \frac{0.316\ \text{V}}{100} = 3.16 \times 10^{-3}\ \text{V} = 3160\ \mu\text{V}$$
> $$A_{\text{dB}} = 20\log_{10}\left(\frac{3160\ \mu\text{V}}{1\ \mu\text{V}}\right) = 20(3.4997) = 70.0\ \text{dB}_{\text{AE}}$$
>
> **Step 3. Evaluate the Felicity ratio.**
> $$F_R = \frac{P_{\text{AE,onset}}}{P_{\max,\text{prev}}} = \frac{3.87\ \text{MPa}}{4.50\ \text{MPa}} = 0.860$$
> Because $F_R = 0.860 < 0.95$, the Kaiser effect has broken down, indicating active flaw growth or structural damage that requires follow-up ultrasonic or radiographic NDT before returning the vessel to service.
>
> > [!success] Answer
> > (a) $c_L = 5958\ \text{m/s}$, $c_S = 3185\ \text{m/s}$, $c_R = 2954\ \text{m/s}$.
> > (b) Peak burst amplitude $= 70.0\ \text{dB}_{\text{AE}}$ ($V_{\text{in}} = 3.16\ \text{mV}$).
> > (c) $F_R = 0.860 < 0.95$ (Kaiser effect violated; active damage warning).

## 7. AE hit parameters, source localization, and integrated condition monitoring

Capturing raw waveforms at $5\ \text{MS/s}$ across multiple channels generates gigabytes of data in minutes. Industrial AE analyzers therefore extract compact **hit parameters** in real time whenever a signal crosses a preset detection threshold, classify the damage mechanism from waveform shape, and triangulate the flaw's physical coordinates from arrival-time differences across sensor arrays. *(Grosse et al., Ch. 4 to 5, pp. 75 to 145; ISO 22096:2007)*

### 7.1 Burst vs. continuous AE and RA-AF crack classification

Industrial AE falls into two waveform classes *(ISO 22096:2007, Sec. 3.5)*:
- **Burst-type AE:** Distinct, separable transient pulses (microseconds to milliseconds long) caused by discrete crack growth increments, bearing spall impacts, or fiber breaks. Tracked using threshold-based hit parameters:
  - **Hit:** A single detected AE event above threshold on one channel.
  - **Counts ($N$):** Number of times the oscillating signal crosses the threshold during one hit.
  - **Rise Time ($\text{RT}$):** Elapsed time from first threshold crossing to peak amplitude ($\mu\text{s}$).
  - **Duration ($D$):** Elapsed time from first to last threshold crossing ($\mu\text{s}$).
  - **MARSE (Measured Area under the Rectified Signal Envelope):** Integrated energy proxy proportional to true acoustic energy.
- **Continuous-type AE:** Overlapping, unresolvable high-frequency emissions that lift the baseline noise floor continuously, caused by pressurized valve leakage, pump cavitation, or dry mechanical-seal rubbing. Tracked using **AE RMS** (voltage) or **Average Signal Level (ASL, in $\text{dB}_{\text{AE}}$)** rather than discrete hit counts.

To separate **tensile (Mode I) opening cracks** from **shear (Mode II) cracking or frictional rubbing**, AE analysts plot **Average Frequency ($\text{AF}$)** against the **RA value** (JCMS-III B5706 / RILEM classification) *(Grosse et al., Ch. 5, pp. 122 to 132)*:

$$\text{AF} = \frac{\text{Counts}}{D}\quad (\text{kHz}), \qquad \text{RA} = \frac{\text{RT}}{V_{\text{peak,in}}}\quad (\text{ms/V or }\mu\text{s/mV})$$

- **High AF, low RA:** Sharp, fast-rising, high-frequency burst dominated by direct P-waves $\implies$ **tensile (Mode I) crack opening**.
- **Low AF, high RA:** Slow-rising, long-duration, lower-frequency waveform dominated by slower S- and Rayleigh waves $\implies$ **shear (Mode II) cracking, sliding friction, or seal rubbing**.

### 7.2 Time-of-arrival (TOA) source localization

When an active flaw emits a stress wave on a pipe, shaft, or pressure vessel, the wave reaches the nearest AE sensor first (at time $t_1$) and more distant sensors later ($t_2, t_3, \dots$). Knowing the measured wave velocity $c$ (calibrated on site with a Hsu-Nielsen lead break) lets you pinpoint the defect:
- **1D linear localization (pipes, headers, beams):** Two sensors sit at $x = 0$ and $x = L$ along the pipe axis. Let $\Delta t = t_2 - t_1$. Since $t_1 = x_1/c$ and $t_2 = (L - x_1)/c$, subtracting gives $\Delta t = (L - 2x_1)/c$, which solves directly for the source distance $x_1$ from Sensor 1:
  $$x_1 = \frac{1}{2}\left(L - c\,\Delta t\right)$$
  Check the sign: if Sensor 1 is hit first, $t_2 > t_1$ ($\Delta t > 0$) and $x_1 < L/2$ (closer to Sensor 1); if $|\Delta t| > L/c$, the hit originated outside the sensor pair (or from a reflection) and is rejected.
- **2D planar localization (pressure-vessel shells, storage tank floors):** Three or more non-collinear sensors measure arrival differences $\Delta t_{i1} = t_i - t_1$. Each pair defines a hyperbola of constant path difference $r_i - r_1 = c\,\Delta t_{i1}$; the intersection of at least two hyperbolas (three sensors, with a fourth sensor resolving mirror ambiguity) fixes the $(x, y)$ flaw coordinates.

### 7.3 Integrated condition monitoring: AE vs. vibration

AE does not replace vibration analysis; the two technologies cover complementary frequency bands and fault stages *(ISO 22096:2007; Randall, Ch. 5, pp. 170 to 186)*:

| Monitoring technology | Typical frequency band | Primary physical source | Strongest industrial niche |
|---|---|---|---|
| **Broadband velocity (ISO 20816-3)** | $10\text{ Hz}$ to $1\ \text{kHz}$ | Bulk rotor/casing motion | Unbalance, misalignment, looseness, Stage 3 to 4 bearing wear, overall severity grading |
| **HF accelerometer + envelope** | $2\text{ kHz}$ to $20\ \text{kHz}$ | Structural ringing from periodic impacts | Stage 2 to 3 rolling-element bearing spalls (BPFO/BPFI) and gear tooth pitting ($> 300\ \text{rpm}$) |
| **Acoustic emission (ISO 22096)** | $100\text{ kHz}$ to $300\ \text{kHz}$ | Subsurface micro-cracking, asperity rubbing, leaks | **Slow-speed bearings ($< 60\ \text{rpm}$)**, Stage 1 subsurface fatigue, dry-running mechanical seals, internal valve leakage, pressure-vessel proof testing |

On a very slow-speed machine such as a $24\ \text{rpm}$ cement-kiln trunnion or slewing crane bearing, impact acceleration scales with $\omega^2$ and becomes too feeble to rise above an accelerometer's electrical noise floor. Stress-wave friction and micro-cracking at the bearing contact still emit strong $150\ \text{kHz}$ AE bursts independent of shaft speed, making AE the preferred early-warning tool for ultra-low-speed rotating equipment.

> [!tip] Quick fact
> In 1D AE localization $x_1 = \frac{1}{2}(L - c\,\Delta t)$, always verify the **physical travel-time bound** $|\Delta t| \le L/c$. Any event with $|\Delta t| > L/c$ is physically impossible between the two sensors and comes from an external noise source beyond the array or a bounced echo.

![[ema-07-ae-localization-and-monitoring.webp|480]]
*(a) 1D linear AE source localization along the $6.00\ \text{m}$ steam header of Worked Example 7 showing arrival times $t_1$, $t_2$ and flaw position $x_1 = 1.98\ \text{m}$; (b) bearing degradation lead-time comparison showing AE alerting in Stage 1, high-frequency accelerometer envelope alerting in Stage 2, and ISO 20816 broadband velocity rising in Stages 3 to 4.*

> [!example] Worked Example 7. 1D AE source localization and RA-AF burst classification (Grosse et al., Ch. 4 to 5; ISO 22096:2007)
> Two $150\ \text{kHz}$ AE sensors are mounted $L = 6.00\ \text{m}$ apart along a carbon-steel high-pressure steam header. A Hsu-Nielsen pencil-lead break confirms an effective surface/Lamb wave velocity of $c = 3000\ \text{m/s}$. During thermal ramp-up, an AE event reaches Sensor 1 before Sensor 2 with arrival-time difference $\Delta t = t_2 - t_1 = +0.68\ \text{ms}$. Separately, two AE bursts are logged on a boiler feedpump mechanical seal:
> - **Burst A:** $\text{RT} = 18\ \mu\text{s}$, $D = 140\ \mu\text{s}$, $\text{Counts} = 28$, $A = 62.0\ \text{dB}_{\text{AE}}$.
> - **Burst B:** $\text{RT} = 165\ \mu\text{s}$, $D = 420\ \mu\text{s}$, $\text{Counts} = 32$, $A = 54.0\ \text{dB}_{\text{AE}}$.
> Determine: (a) whether the steam-header event sits inside the sensor span and its exact distance $x_1$ from Sensor 1, and (b) the $\text{AF}$ (in $\text{kHz}$) and $\text{RA}$ (in $\text{ms/V}$) for Bursts A and B, identifying which burst indicates tensile cracking versus seal rubbing/shear.
>
> **Basis.** 1D linear TOA formula $x_1 = \frac{1}{2}(L - c\,\Delta t)$; $V_{\text{peak,in}} = 10^{A_{\text{dB}}/20}\ \mu\text{V}$; note that $1\ \mu\text{s/mV} = 1\ \text{ms/V}$.
>
> **Step 1. Verify travel-time bound and locate the steam-header flaw.**
> $$\Delta t_{\max} = \frac{L}{c} = \frac{6.00\ \text{m}}{3000\ \text{m/s}} = 2.00\ \text{ms}$$
> Since $|\Delta t| = 0.68\ \text{ms} \le 2.00\ \text{ms}$, the source lies inside the sensor span.
> $$x_1 = \frac{1}{2}\left(L - c\,\Delta t\right) = \frac{1}{2}\left[6.00\ \text{m} - (3000\ \text{m/s})(0.68 \times 10^{-3}\ \text{s})\right] = \frac{1}{2}(6.00 - 2.04) = 1.98\ \text{m}$$
> $$x_2 = L - x_1 = 6.00 - 1.98 = 4.02\ \text{m}\ \text{from Sensor 2}$$
> (Sanity check: $(x_2 - x_1)/c = (4.02 - 1.98)/3000 = 0.68\ \text{ms} = \Delta t$.)
>
> **Step 2. Compute AF and RA for Burst A and Burst B.**
> For Burst A ($A = 62.0\ \text{dB}_{\text{AE}}$):
> $$V_{\text{in},A} = 10^{62.0/20}\ \mu\text{V} = 1258.9\ \mu\text{V} = 1.259\ \text{mV}$$
> $$\text{AF}_A = \frac{28\ \text{counts}}{0.140\ \text{ms}} = 200.0\ \text{kHz}, \qquad \text{RA}_A = \frac{18\ \mu\text{s}}{1.259\ \text{mV}} = 14.3\ \text{ms/V}$$
> For Burst B ($A = 54.0\ \text{dB}_{\text{AE}}$):
> $$V_{\text{in},B} = 10^{54.0/20}\ \mu\text{V} = 501.2\ \mu\text{V} = 0.501\ \text{mV}$$
> $$\text{AF}_B = \frac{32\ \text{counts}}{0.420\ \text{ms}} = 76.2\ \text{kHz}, \qquad \text{RA}_B = \frac{165\ \mu\text{s}}{0.501\ \text{mV}} = 329.2\ \text{ms/V}$$
> Burst A has high AF ($200\ \text{kHz}$) and very low RA ($14.3\ \text{ms/V}$), matching **tensile (Mode I) cracking** (e.g., thermal shock cracking of a brittle SiC seal face). Burst B has much lower AF ($76.2\ \text{kHz}$) and $23\times$ higher RA ($329.2\ \text{ms/V}$), matching **shear/rubbing contact** (dry-running seal faces).
>
> > [!success] Answer
> > (a) Valid internal event ($0.68\ \text{ms} \le 2.00\ \text{ms}$); source is $x_1 = 1.98\ \text{m}$ from Sensor 1 ($4.02\ \text{m}$ from Sensor 2).
> > (b) Burst A: $\text{AF} = 200.0\ \text{kHz}$, $\text{RA} = 14.3\ \text{ms/V}$ (**tensile Mode I crack**). Burst B: $\text{AF} = 76.2\ \text{kHz}$, $\text{RA} = 329.2\ \text{ms/V}$ (**shear / rubbing contact**).

## 8. Self-checks

> [!question]- 1. Why does a roving-hammer modal test keep the accelerometer fixed instead of moving the accelerometer around a lightweight turbine blade?
> > [!success]- Answer
> > Moving an accelerometer across a lightweight structure changes the local mass matrix $[M]$ from point to point (mass loading), causing the natural frequencies to drift between FRF rows and corrupting the global modal fit. By Betti-Maxwell reciprocity ($H_{jk} = H_{kj}$), roving the impact hammer while keeping one fixed accelerometer fills one complete row of $[H(\omega)]$ with constant structural mass.

> [!question]- 2. At a resonance peak, an analyzer reports $|H_1| = 18.0\ \mu\text{m/N}$ and $|H_2| = 20.0\ \mu\text{m/N}$. What is the ordinary coherence $\gamma_{xf}^2$ at that frequency, and which estimator is preferred if input force-cell noise dominates?
> > [!success]- Answer
> > $\gamma_{xf}^2 = |H_1| / |H_2| = 18.0 / 20.0 = 0.90$. When input noise dominates (common at sharp resonance peaks during shaker testing), $H_2 = G_{xx}/G_{xf}$ is unbiased and preferred over $H_1$.

> [!question]- 3. Why must you subtract $\sigma_w/\omega_r$ from the half-power damping ratio after using an exponential response window?
> > [!success]- Answer
> > Multiplying the free-decay response by $w(t) = e^{-t/\tau}$ adds an artificial decay rate $\sigma_w = 1/\tau$ to the structure's physical decay rate $\zeta_r\omega_r$. This broadens every resonant peak and inflates the measured damping ratio by $\Delta\zeta_r = \sigma_w/\omega_r$, which must be subtracted to recover the true structural damping.

> [!question]- 4. A $35\ \text{g}$ accelerometer is mounted on a painted bearing cap with a dual-rail magnet ($f_{\text{mount}} = 2.5\ \text{kHz}$). Can it accurately measure a $1.8\ \text{kHz}$ bearing-resonance band within $\pm 10\%$?
> > [!success]- Answer
> > No. The $\pm 10\%$ flat upper limit is $f_{10\%} \approx 0.30\,f_{\text{mount}} = 0.30(2500) = 750\ \text{Hz}$. At $1800\ \text{Hz}$ ($r = 0.72$), the mounting resonance amplifies the true signal by $1/(1 - 0.72^2) \approx 2.08\ (+108\%)$. A stud or epoxy mount is required instead.

> [!question]- 5. Why does an analyst use $\text{ACF} = 2.00$ for a $1\times$ unbalance peak under a Hann window, but $\text{ECF} = 1.633$ when computing broadband RMS or PSD?
> > [!success]- Answer
> > A pure sinusoid concentrates its amplitude coherently into a single bin attenuated by the window mean $\bar{w} = 0.50$ ($\text{ACF} = 1/\bar{w} = 2.00$). Broadband random noise spreads incoherently across bins, so its total power is attenuated by the window mean-square $w_{\text{rms}}^2 = 3/8$ ($\text{ECF} = 1/w_{\text{rms}} = \sqrt{8/3} = 1.633$).

> [!question]- 6. During a hydrotest reload of an FRP storage tank (prior max pressure $2.00\ \text{MPa}$), AE hits resume strongly at $1.72\ \text{MPa}$. What is the Felicity ratio and what does it mean?
> > [!success]- Answer
> > $F_R = 1.72 / 2.00 = 0.86$. Because $F_R < 0.95$, the Kaiser effect is violated, signaling active delamination or matrix cracking below the previous maximum load.

> [!question]- 7. Why is Acoustic Emission preferred over standard velocity vibration for monitoring a $15\ \text{rpm}$ slewing-ring bearing?
> > [!success]- Answer
> > At $15\ \text{rpm}$ ($0.25\ \text{Hz}$), bearing impacts have very low kinetic energy and acceleration scales with $\omega^2$. Those weak peaks disappear below the accelerometer noise floor. Friction, micro-spalling, and crack-tip release still emit high-frequency ($100\text{ to }300\ \text{kHz}$) elastic stress waves independent of shaft speed, which AE detects cleanly.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: FRF conversion ($H$, $Y$, $A$) and modal residue check
- **Spot it:** Given accelerance $A(\omega)$ (or mobility $Y$) at frequency $f$, asked for receptance $H(\omega)$ or phase; or given $M$-orthonormal mode entries $\phi_{jr}, \phi_{kr}$, asked for resonant FRF.
- **3-Minute Steps:**
  1. Compute $\omega = 2\pi f$ and $\omega^2$.
  2. Divide magnitude: $|Y| = |A|/\omega$, $|H| = |A|/\omega^2$.
  3. Shift phase: $\angle Y = \angle A - 90^\circ$, $\angle H = \angle A - 180^\circ$.
  4. At resonance $\omega = \omega_r$, $H_{jk}(\omega_r) \approx -j\,\phi_{jr}\phi_{kr}/(2\zeta_r\omega_r^2)$; check $H_{kj} = H_{jk}$.
- **Traps & conventions:** Forgetting $2\pi$ when converting $f$ (Hz) to $\omega$ (rad/s); dropping the minus sign in $A = -\omega^2 H$ (which causes a $180^\circ$ phase error).
- **Sanity check:** For $f > 1\ \text{Hz}$, $\omega > 6.28\ \text{rad/s}$, so numerically $|H| \ll |Y| \ll |A|$ in SI units.

### Pattern 2: FRF estimators ($H_1$, $H_2$, $H_v$) and coherence
- **Spot it:** Given auto-spectra $G_{ff}, G_{xx}$ and cross-spectrum $G_{fx}$ at a frequency, asked for $H_1$, $H_2$, $H_v$, and $\gamma_{xf}^2$.
- **3-Minute Steps:**
  1. Compute $|H_1| = |G_{fx}| / G_{ff}$ (phase equals $\angle G_{fx}$).
  2. Compute $|H_2| = G_{xx} / |G_{fx}|$ (phase also equals $\angle G_{fx}$ since $G_{xf} = G_{fx}^*$).
  3. Compute $\gamma_{xf}^2 = |G_{fx}|^2 / (G_{ff} G_{xx}) = |H_1| / |H_2|$.
  4. Compute $|H_v| = \sqrt{|H_1|\,|H_2|}$.
- **Traps & conventions:** Writing $\gamma_{xf}^2 > 1$ (impossible; indicates an algebra slip or swapping $H_1$ and $H_2$); forgetting to take the complex conjugate $G_{xf} = G_{fx}^*$ so $\angle H_2$ flips sign.
- **Sanity check:** Always confirm $|H_1| \le |H_v| \le |H_2|$ and $0 \le \gamma_{xf}^2 \le 1$.

### Pattern 3: Half-power damping, exponential window correction, and MAC
- **Spot it:** Given $f_r$, $-3\ \text{dB}$ frequencies $f_1, f_2$, capture time $T$ with end-of-window decay fraction $w_T$, or two mode vectors $\boldsymbol{\psi}_A, \boldsymbol{\psi}_B$.
- **3-Minute Steps:**
  1. Compute $\zeta_{\text{meas}} = (f_2 - f_1)/(2 f_r)$.
  2. Compute $\tau = -T / \ln(w_T)$, $\sigma_w = 1/\tau$, and $\Delta\zeta = \sigma_w / (2\pi f_r)$.
  3. Subtract: $\zeta_{\text{true}} = \zeta_{\text{meas}} - \Delta\zeta$.
  4. For MAC, compute dot products $\boldsymbol{\psi}_A^T\boldsymbol{\psi}_B$, $\boldsymbol{\psi}_A^T\boldsymbol{\psi}_A$, $\boldsymbol{\psi}_B^T\boldsymbol{\psi}_B$, and square the numerator: $\text{MAC} = (\boldsymbol{\psi}_A^T\boldsymbol{\psi}_B)^2 / [(\boldsymbol{\psi}_A^T\boldsymbol{\psi}_A)(\boldsymbol{\psi}_B^T\boldsymbol{\psi}_B)]$.
- **Traps & conventions:** Adding $\Delta\zeta$ instead of subtracting it; forgetting to square the dot product in MAC; dividing $f_2 - f_1$ by $f_r$ instead of $2 f_r$ (which gives loss factor $\eta = 2\zeta$, not $\zeta$).
- **Sanity check:** $\zeta_{\text{true}}$ must be positive and smaller than $\zeta_{\text{meas}}$; MAC must lie in $[0, 1]$.

### Pattern 4: Accelerometer mounted resonance and IEPE headroom
- **Spot it:** Given accelerometer mass $m_{\text{acc}}$, mounting stiffness $k_{\text{mount}}$, operating frequency $f$, or sensitivity $S$ (mV/$g$) and peak shock $a_{\text{pk}}$.
- **3-Minute Steps:**
  1. Convert $m_{\text{acc}}$ to kg and compute $f_{\text{mount}} = \frac{1}{2\pi}\sqrt{k_{\text{mount}}/m_{\text{acc}}}$.
  2. Flat limits: $f_{5\%} = 0.218\,f_{\text{mount}}$, $f_{10\%} = 0.302\,f_{\text{mount}}$.
  3. Error at $f$: $r = f / f_{\text{mount}}$, $M(r) = 1/\sqrt{(1-r^2)^2 + (2\zeta r)^2}$, error $= (M - 1) \times 100\%$.
  4. IEPE check: $V_{\text{pk}} = S \cdot a_{\text{pk}}$; compare against linear swing (typically $\pm 5\ \text{V}$).
- **Traps & conventions:** Leaving $m_{\text{acc}}$ in grams instead of kilograms (causes a $\sqrt{1000} \approx 31.6\times$ error in $f_{\text{mount}}$); using $\pm 5\%$ limit ($0.22 f_n$) when the problem asks for $\pm 10\%$ ($0.30 f_n$).
- **Sanity check:** Stud-mounted $f_{\text{mount}}$ sits near $20\text{ to }30\ \text{kHz}$; flat magnet sits near $4\text{ to }7\ \text{kHz}$.

### Pattern 5: Window scaling, integration noise, and envelope bandwidth
- **Spot it:** Given uncorrected Hann FFT values, low-frequency noise floor $a_{\text{noise}}$, or bearing fault frequency (BPFO/BPFI).
- **3-Minute Steps:**
  1. Tone amplitude: multiply by $\text{ACF}$ ($2.00$ for Hann). Broadband PSD: multiply mean-square by $\text{ECF}^2$ ($8/3$ for Hann) and divide by $\Delta f$.
  2. Integration at frequency $f$: $\omega = 2\pi f$, $v = a/\omega$, $x = a/\omega^2$.
  3. Minimum envelope bandpass width for $k$ harmonics: $B_{\min} = 2k\,f_{\text{fault}}$.
- **Traps & conventions:** Using ACF on broadband PSD or ECF on a single sine peak; forgetting to convert $\text{m/s}$ to $\text{mm/s}$ ($\times 10^3$) or $\text{m}$ to $\mu\text{m}$ ($\times 10^6$).
- **Sanity check:** Dropping frequency by $10\times$ multiplies velocity noise by $10\times$ and displacement noise by $100\times$.

### Pattern 6: AE wave speeds, $\text{dB}_{\text{AE}}$, Felicity ratio, and 1D localization
- **Spot it:** Given $E, \nu, \rho$ for a wall, preamp gain $G_{\text{dB}}$ and $V_{\text{out}}$, reload onset pressure, or two-sensor arrival delay $\Delta t = t_2 - t_1$.
- **3-Minute Steps:**
  1. Wave speeds: $c_L = \sqrt{\frac{E(1-\nu)}{\rho(1+\nu)(1-2\nu)}}$, $c_S = \sqrt{\frac{E}{2\rho(1+\nu)}}$, $c_R \approx c_S\frac{0.87 + 1.12\nu}{1+\nu}$.
  2. $\text{dB}_{\text{AE}}$: $V_{\text{in}} = V_{\text{out}} / 10^{G_{\text{dB}}/20}$, then $A_{\text{dB}} = 20\log_{10}(V_{\text{in}} / 10^{-6}\ \text{V})$.
  3. Felicity ratio: $F_R = P_{\text{AE,onset}} / P_{\max,\text{prev}}$ (flag damage if $< 0.95$).
  4. 1D location: verify $|\Delta t| \le L/c$, then $x_1 = \frac{1}{2}(L - c\,\Delta t)$.
- **Traps & conventions:** Using $V_{\text{out}}$ directly in $20\log_{10}(V/1\ \mu\text{V})$ without subtracting preamp gain $G_{\text{dB}}$ (overstates $\text{dB}_{\text{AE}}$ by $40\text{ to }60\ \text{dB}$); flipping the sign of $\Delta t = t_2 - t_1$.
- **Sanity check:** In steel, $c_L \approx 5900\text{ to }6000\ \text{m/s}$, $c_S \approx 3200\ \text{m/s}$, $c_R \approx 2950\ \text{m/s}$. If Sensor 1 triggers first ($\Delta t > 0$), $x_1$ must be less than $L/2$.

## Appendix A. Formula sheet

### 1. Experimental modal analysis and FRFs
| Relation | Formula | Symbols & SI units |
|---|---|---|
| FRF conversions | $Y_{jk}(\omega) = j\omega H_{jk}(\omega)$, $A_{jk}(\omega) = -\omega^2 H_{jk}(\omega)$ | $H$ ($\text{m/N}$), $Y$ ($(\text{m/s})/\text{N}$), $A$ ($(\text{m/s}^2)/\text{N}$), $\omega$ ($\text{rad/s}$) |
| Modal receptance | $H_{jk}(\omega) = \sum_{r=1}^n \dfrac{\phi_{jr}\phi_{kr}}{\omega_r^2 - \omega^2 + j 2\zeta_r\omega_r\omega}$ | $\phi_{jr}$ ($M$-orthonormal mode entry, $\text{kg}^{-1/2}$), $\zeta_r$ (damping ratio) |
| Reciprocity | $H_{jk}(\omega) = H_{kj}(\omega)$ | Linear time-invariant structure with symmetric $[M],[C],[K]$ |
| Half-sine hammer limits | $f_{-10\ \text{dB}} \approx 1.02 / t_c$, $f_{\text{zero}} = 1.50 / t_c$ | $t_c$ (hammer contact duration, $\text{s}$) |
| FRF estimators | $H_1 = G_{fx}/G_{ff}$, $H_2 = G_{xx}/G_{xf}$, $|H_v| = \sqrt{|H_1||H_2|}$ | $G_{ff}, G_{xx}$ (auto-spectra), $G_{fx}$ (cross-spectrum) |
| Ordinary coherence | $\gamma_{xf}^2(f) = \dfrac{|G_{fx}|^2}{G_{ff} G_{xx}} = \dfrac{H_1(f)}{H_2(f)}$ | $0 \le \gamma_{xf}^2 \le 1$ (dimensionless) |
| Half-power damping | $\zeta_{\text{meas}} = \dfrac{f_2 - f_1}{2 f_r}$ | $f_1, f_2$ ($-3\ \text{dB}$ frequencies, $\text{Hz}$), $f_r$ (resonance, $\text{Hz}$) |
| Exp. window correction | $\zeta_{\text{true}} = \zeta_{\text{meas}} - \dfrac{\sigma_w}{\omega_r}$, $\sigma_w = \dfrac{-\ln w(T)}{T}$ | $w(T)$ (window value at end of capture $T$, e.g. $0.01$) |
| Nyquist circle diameter | $D_r = \dfrac{|R_{jk,r}|}{2\zeta_r\omega_r^2}$ | $D_r$ ($\text{m/N}$), $R_{jk,r} = \phi_{jr}\phi_{kr}$ ($\text{kg}^{-1}$) |
| Modal Assurance Criterion | $\text{MAC}(\boldsymbol{\psi}_A, \boldsymbol{\psi}_B) = \dfrac{|\boldsymbol{\psi}_A^H \boldsymbol{\psi}_B|^2}{(\boldsymbol{\psi}_A^H \boldsymbol{\psi}_A)(\boldsymbol{\psi}_B^H \boldsymbol{\psi}_B)}$ | $0 \le \text{MAC} \le 1$ ($\ge 0.90$ strong match) |

### 2. Accelerometer dynamics and DSP
| Relation | Formula | Symbols & SI units |
|---|---|---|
| Mounted natural frequency | $f_{\text{mount}} = \dfrac{1}{2\pi}\sqrt{\dfrac{k_{\text{mount}}}{m_{\text{acc}}}}$ | $k_{\text{mount}}$ ($\text{N/m}$), $m_{\text{acc}}$ ($\text{kg}$) |
| Flat bandwidth limits | $f_{5\%} \approx 0.218\,f_{\text{mount}}$, $f_{10\%} \approx 0.302\,f_{\text{mount}}$ | Lightly damped mount ($\zeta \le 0.05$) |
| Window correction factors | $\text{ACF} = 1/\bar{w}$, $\text{ECF} = 1/w_{\text{rms}}$, $\text{ENBW} = \text{ACF}^2/\text{ECF}^2$ | Hann: $\text{ACF}=2.0$, $\text{ECF}=1.633$, $\text{ENBW}=1.5$ |
| TSA SNR improvement | $\Delta\text{SNR} = \sqrt{M}$ ($10\log_{10} M\ \text{dB}$) | $M$ (number of synchronous shaft revolutions averaged) |
| Spectral integration | $V(f) = \dfrac{A(f)}{j 2\pi f}$, $X(f) = \dfrac{A(f)}{-(2\pi f)^2}$ | Requires high-pass filter ($2\text{ to }10\ \text{Hz}$) |
| Analytic signal & envelope | $z(t) = x_{\text{bp}}(t) + j\mathcal{H}\{x_{\text{bp}}(t)\}$, $e(t) = |z(t)|$ | $\mathcal{H}\{\cdot\}$ (Hilbert transform), $e(t)$ (envelope) |

### 3. Acoustic emission (AE)
| Relation | Formula | Symbols & SI units |
|---|---|---|
| Elastic wave speeds | $c_L = \sqrt{\dfrac{E(1-\nu)}{\rho(1+\nu)(1-2\nu)}}$, $c_S = \sqrt{\dfrac{E}{2\rho(1+\nu)}}$, $c_R \approx c_S\dfrac{0.87+1.12\nu}{1+\nu}$ | $E$ ($\text{Pa}$), $\rho$ ($\text{kg/m}^3$), $\nu$ (Poisson's ratio), $c$ ($\text{m/s}$) |
| AE amplitude ($\text{dB}_{\text{AE}}$) | $A_{\text{dB}} = 20\log_{10}\left(\dfrac{V_{\text{peak,out}}}{1\ \mu\text{V}}\right) - G_{\text{dB}}$ | $V_{\text{ref}} = 1\ \mu\text{V}$ at preamp input, $G_{\text{dB}}$ (preamp gain) |
| Felicity ratio | $F_R = \dfrac{P_{\text{AE,onset}}}{P_{\max,\text{prev}}}$ | $F_R \ge 1.0$ (Kaiser effect); $F_R < 0.95$ (damage warning) |
| Crack-mode parameters | $\text{AF} = \dfrac{\text{Counts}}{D}$, $\text{RA} = \dfrac{\text{RT}}{V_{\text{peak,in}}}$ | $\text{AF}$ ($\text{kHz}$), $\text{RA}$ ($\text{ms/V} = \mu\text{s/mV}$) |
| 1D linear localization | $x_1 = \dfrac{1}{2}\left(L - c\,\Delta t\right)$, $\Delta t = t_2 - t_1$ | $L$ (sensor spacing, $\text{m}$), valid when $|\Delta t| \le L/c$ |

## Appendix B. Board traps

1. **Missing the $180^\circ$ phase flip between accelerance and receptance:** Because $A(\omega) = -\omega^2 H(\omega)$, converting accelerance to receptance subtracts $180^\circ$ from the phase, not $0^\circ$.
2. **Trusting coherence on a single average:** With $N_d = 1$, $\gamma_{xf}^2 \equiv 1.0$ identically by algebra regardless of noise. Never evaluate coherence without ensemble averaging ($N_d \ge 5$).
3. **Applying a Hann window to an impact hammer test:** A Hann window zeroes out $t = 0$ where the hammer pulse occurs and destroys the force measurement. Always use Force (input) and Exponential (output) windows for impact tests.
4. **Forgetting to subtract exponential-window damping:** An exponential window adds $\Delta\zeta = \sigma_w/\omega_r$ to every mode; omitting the subtraction can overstate light structural damping by $30\%$ to $100\%$.
5. **Confusing loss factor $\eta$ with damping ratio $\zeta$:** The half-power ratio $(f_2 - f_1)/f_r$ equals the structural loss factor $\eta = 2\zeta$, not $\zeta$. Always divide by $2 f_r$ for $\zeta$.
6. **Treating an ODS as a mode shape:** An Operational Deflection Shape depends on the operating forces and mixes multiple modes at the running frequency; only FRF-based EMA yields true mode shapes.
7. **Using MAC as a mass-orthogonality proof:** MAC is purely geometric and ignores $[M]$; two $M$-orthogonal modes can still show a modest non-zero MAC if mass is unevenly distributed.
8. **Measuring high-frequency gear or bearing bands with a magnet mount:** A flat magnet's $4\text{ to }5\ \text{kHz}$ mounted resonance amplifies $2\text{ to }3\ \text{kHz}$ signals by $+50\%$ to $+100\%$; use a threaded stud for frequencies above $2\ \text{kHz}$.
9. **Mixing up Hann ACF ($2.00$) and ECF ($1.633$):** Multiply discrete sine-peak amplitudes by ACF and broadband RMS/PSD by ECF (or $\text{ECF}^2$ for power), never the reverse.
10. **Integrating unfiltered acceleration down to $0\ \text{Hz}$:** Low-frequency noise blows up as $1/f$ in velocity and $1/f^2$ in displacement (ski-slope artifact); always apply a $2\text{ to }10\ \text{Hz}$ high-pass filter first.
11. **Forgetting to subtract preamplifier gain in $\text{dB}_{\text{AE}}$:** $\text{dB}_{\text{AE}}$ is referenced to $1\ \mu\text{V}$ at the **preamplifier input**, not the output. Failing to subtract a $40\ \text{dB}$ preamp gain inflates every amplitude reading by $40\ \text{dB}$.
12. **Mounting AE sensors across bolted joints without couplant:** Dry air gaps and bolted flanges attenuate $150\ \text{kHz}$ stress waves by $20\text{ to }30\ \text{dB}$; always apply acoustic couplant directly on the continuous load-carrying metal path.

## Appendix C. Source index

### Primary engineering references and standards

| Source | Chapters / Clauses Used | Mapped Pack Sections |
|---|---|---|
| Ewins, D. J., *Modal Testing: Theory, Practice and Application* (2nd ed., 2000) | Ch. 1 (pp. 1 to 14), Ch. 2 (pp. 31 to 56), Ch. 3 (pp. 176 to 220), Ch. 4 (pp. 287 to 368), Ch. 5 (pp. 422 to 428) | Sec. 1, Sec. 2, Sec. 3, Worked Examples 1 and 3 |
| Avitabile, P., *Modal Testing: A Practitioner's Guide* (2018) | Ch. 3 (pp. 78 to 88), Ch. 4 (pp. 115 to 170), Ch. 5 to 6 (pp. 175 to 255) | Sec. 1, Sec. 2, Sec. 3, Worked Example 3 |
| Brandt, A., *Noise and Vibration Analysis* (2011) | Ch. 6 (pp. 117 to 132), Ch. 9 to 10 (pp. 185 to 252), Ch. 13 (pp. 301 to 322) | Sec. 2, Sec. 4, Sec. 5, Worked Examples 2, 4, and 5 |
| Randall, R. B., *Vibration-based Condition Monitoring* (2nd ed., 2021) | Ch. 2 (pp. 24 to 34), Ch. 3 to 5 (pp. 61 to 186) | Sec. 4, Sec. 5, Sec. 7, Worked Example 5 |
| Grosse, C. U. et al. (eds.), *Acoustic Emission Testing* (2nd ed., 2022) | Ch. 2 to 5 (pp. 17 to 145) | Sec. 6, Sec. 7, Worked Examples 6 and 7 |
| ISO 7626-1:2011, ISO 7626-2:2015, ISO 7626-5:2019 | Mobility definitions, attached-exciter stinger guidelines, impact excitation QA and reciprocity | Sec. 1, Sec. 2, Worked Example 2 |
| ISO 22096:2007, ASTM E976, ASTM E1316 | AE terminology, Hsu-Nielsen pencil-lead break ($0.5\ \text{mm}$ 2H, $3.0\ \text{mm}$), machinery condition monitoring | Sec. 6, Sec. 7, Worked Examples 6 and 7 |

### Figure inventory (`Images/`)

| File | Section | Description |
|---|---|---|
| `ema-01-frf-forms-and-reciprocity.webp` | Sec. 1 | Log-log receptance, mobility, and accelerance magnitude plots and driving-point vs. transfer antiresonance behavior |
| `ema-02-hammer-tips-and-coherence.webp` | Sec. 2 | Half-sine force spectra for steel, nylon, and rubber hammer tips ($-10\ \text{dB}$ limit) and $H_1$ vs. $H_2$ with coherence $\gamma_{xf}^2$ |
| `ema-03-nyquist-circle-and-mac.webp` | Sec. 3 | Nyquist modal circle showing resonance, half-power points, and diameter $D_r$ alongside a $3 \times 3$ MAC correlation matrix |
| `ema-04-accelerometer-mounting-frf.webp` | Sec. 4 | Accelerometer frequency response curves (dB vs. frequency) for stud, epoxy, flat magnet, and handheld probe mounts with Ex. 4 GMF marker |
| `ema-05-envelope-demodulation-pipeline.webp` | Sec. 5 | Four-panel Hilbert envelope demodulation pipeline isolating $107.4\ \text{Hz}$ BPFO and harmonics from buried raw acceleration |
| `ema-06-ae-wave-and-kaiser-effect.webp` | Sec. 6 | Annotated AE burst waveform parameters (threshold, RT, peak $\text{dB}_{\text{AE}}$, duration) and Kaiser vs. Felicity ratio curves (Ex. 6) |
| `ema-07-ae-localization-and-monitoring.webp` | Sec. 7 | 1D linear AE localization schematic along a $6.00\ \text{m}$ steam header (Ex. 7) and Stage 1 to 4 bearing fault detection lead-time comparison |
