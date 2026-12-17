---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Advanced Mathematics for ME
semester: 2nd Year - 2nd Semester
topic: "Wavelets, Fast Fourier Transform Algorithms, and Digital Signal Filtering (optional)"
subtopic:
  - "Fast Fourier Transform (FFT) algorithms and spectral analysis"
  - "Short-Time Fourier Transform (STFT) and wavelet analysis"
  - "Discrete Wavelet Transform (DWT) and multiresolution analysis"
  - "Digital signal filtering (FIR and IIR filter design)"
concepts:
  - radix-2 decimation-in-time (DIT) and decimation-in-frequency (DIF) FFT butterflies
  - twiddle-factor symmetry, bit-reversal permutation, and O(N log2 N) complexity
  - finite-record windowing, spectral leakage, scalloping loss, and coherent gain
  - Hann, Hamming, Blackman, and Kaiser window trade-offs and zero-padding interpolation
  - Welch overlapped segmented averaging for power spectral density (PSD)
  - Short-Time Fourier Transform (STFT), spectrograms, and the Heisenberg-Gabor uncertainty bound
  - Continuous Wavelet Transform (CWT), mother wavelet admissibility, and vanishing moments
  - Multiresolution Analysis (MRA), scaling functions, and Mallat's O(N) pyramidal DWT filter bank
  - Haar and Daubechies wavelets, Parseval energy conservation, and soft-threshold denoising
  - discrete-time LTI frequency response H(e^{i omega}), linear phase, and constant group delay
  - windowed-sinc FIR low-pass filter design and guaranteed BIBO stability
  - recursive IIR filter structures, Butterworth and Chebyshev prototypes, and bilinear transform pre-warping
  - mechanical vibration diagnostics, analog anti-aliasing, and zero-phase offline filtering
sources:
  - "Alan V. Oppenheim and Ronald W. Schafer, Discrete-Time Signal Processing (3rd ed., Pearson, 2010), Ch. 2, 7, 9, 10"
  - "John G. Proakis and Dimitris G. Manolakis, Digital Signal Processing: Principles, Algorithms, and Applications (4th ed., Pearson, 2007), Ch. 6, 8, 10"
  - "Stephane Mallat, A Wavelet Tour of Signal Processing: The Sparse Way (3rd ed., Academic Press, 2009), Ch. 2, 4, 7, 11"
  - "Gilbert Strang and Truong Nguyen, Wavelets and Filter Banks (Wellesley-Cambridge Press, 1996), Ch. 1, 4, 6"
  - "Robert Bond Randall, Vibration-based Condition Monitoring: Industrial, Aerospace and Automotive Applications (Wiley, 2011), Ch. 2, 3, 5"
status: unread
board-subject: MESL
tags:
  - advanced-mathematics
  - fft
  - wavelets
  - multiresolution-analysis
  - digital-filters
  - fir-filter
  - iir-filter
  - signal-processing
  - reading-pack
  - optional
needs:
  - "[[Fourier analysis, PDEs & numerical methods]]"
---

# Wavelets, Fast Fourier Transform Algorithms, and Digital Signal Filtering (optional)

> [!abstract] Overview
> - **Section 1 (Fast Fourier Transform algorithms):** radix-2 Decimation-in-Time (DIT) and Decimation-in-Frequency (DIF) factorizations, butterfly signal-flow graphs, bit-reversal ordering, and exact operation counts (Worked Example 1).
> - **Section 2 (Practical spectral analysis and windowing):** rectangular truncation, spectral leakage, scalloping loss, Hann/Hamming/Blackman/Kaiser window comparisons, zero-padding interpolation, and Welch power spectral density (Worked Example 2).
> - **Section 3 (Short-Time Fourier Transform and time-frequency limits):** why global Fourier transforms blur transient mechanical impacts, STFT spectrograms, and the Heisenberg-Gabor uncertainty inequality (Worked Example 3).
> - **Section 4 (Wavelets and Multiresolution Analysis):** mother wavelets, admissibility and vanishing moments, CWT scale-to-frequency mapping, Mallat's $O(N)$ pyramidal DWT filter bank, and wavelet denoising (Worked Example 4).
> - **Section 5 (Discrete-time LTI systems and FIR filter design):** unit-circle frequency response $H(e^{i\hat{\omega}})$, linear phase and group delay, FIR versus IIR trade-offs, and windowed-sinc FIR low-pass design (Worked Example 5).
> - **Section 6 (IIR filters, bilinear transform, and ME diagnostics):** Butterworth and Chebyshev prototypes, bilinear mapping with mandatory frequency pre-warping, analog anti-aliasing, and vibration envelope analysis (Worked Example 6).
> - **Practice and reference tools:** 7 folded self-checks (Section 7), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index).

**Sources.** Discrete-time systems, FFT factorizations, windowing, and FIR/IIR filter design follow Alan V. Oppenheim and Ronald W. Schafer, *Discrete-Time Signal Processing* (3rd ed., Pearson, 2010), cited as *(Oppenheim & Schafer Ch. 9)*, alongside John G. Proakis and Dimitris G. Manolakis, *Digital Signal Processing* (4th ed., Pearson, 2007), cited as *(Proakis & Manolakis Ch. 8)*. Time-frequency uncertainty, Continuous and Discrete Wavelet Transforms, and Multiresolution Analysis follow Stephane Mallat, *A Wavelet Tour of Signal Processing* (3rd ed., Academic Press, 2009), cited as *(Mallat Ch. 7)*, and Gilbert Strang and Truong Nguyen, *Wavelets and Filter Banks* (Wellesley-Cambridge Press, 1996), cited as *(Strang & Nguyen Ch. 4)*. Machinery condition monitoring and accelerometer filtering conventions follow Robert Bond Randall, *Vibration-based Condition Monitoring* (Wiley, 2011), cited as *(Randall Ch. 3)*.

**How to read this pack.** Sections 1 and 2 expand the Discrete Fourier Transform from [[Fourier analysis, PDEs & numerical methods]] into the actual algorithms and windowing corrections used inside spectrum analyzers. Sections 3 and 4 handle non-stationary signals where frequencies change over time. They move from windowed Fourier spectrograms to multiresolution wavelets. Sections 5 and 6 apply the Z-transform to design working FIR and IIR digital filters. Work through all 6 worked examples with a calculator; the notation stays continuous with the prerequisite pack, using $i = \sqrt{-1}$ throughout.[^ij-conv]

**Assumed background.** Continuous Fourier Transform pairs, DFT definition, Nyquist-Shannon sampling ($f_s > 2 f_{\max}$), and unilateral Z-transform pole stability ($|z_p| < 1$) from [[Fourier analysis, PDEs & numerical methods]]; complex exponentials and matrix algebra from [[Advanced math- matrices, vectors & complex numbers|Advanced math: matrices, vectors & complex numbers]]; continuous-time transfer functions from [[Laplace Transforms]]; and mechanical resonance and transducer basics from [[Vibrations]] and [[Sensors, encoders & signal conditioning]].

## 1. Fast Fourier Transform (FFT) algorithms

### 1.1 Divide-and-conquer structure: radix-2 DIT and DIF

In [[Fourier analysis, PDEs & numerical methods]], the $N$-point Discrete Fourier Transform (DFT) was defined as

$$X[k] = \sum_{n=0}^{N-1} x[n]\,W_N^{kn}, \qquad W_N = e^{-i 2\pi / N}, \qquad k = 0, 1, \dots, N-1$$

Evaluating this sum directly for all $N$ frequency bins requires $N^2$ complex multiplications and $N(N-1)$ complex additions. When a vibration data-acquisition system captures $N = 65{,}536$ samples from a gearbox accelerometer, direct evaluation demands roughly $4.3 \times 10^9$ complex multiplications, which is far too slow for real-time monitoring.

The **Fast Fourier Transform (FFT)** computes the exact same DFT result by exploiting three algebraic identities of the twiddle factor $W_N = e^{-i 2\pi / N}$ *(Oppenheim & Schafer Ch. 9, Sec. 9.3)*:
- **Periodicity:** $W_N^{k + N} = W_N^k$.
- **Half-period symmetry:** $W_N^{k + N/2} = -W_N^k$.
- **Scaling:** $W_N^{2kn} = e^{-i 2\pi (2kn)/N} = e^{-i 2\pi kn/(N/2)} = W_{N/2}^{kn}$.

> [!info] Radix-2 Decimation-in-Time (DIT) FFT
> **Radix-2 DIT** is a divide-and-conquer factorization for transform lengths $N = 2^m$ that splits $x[n]$ into even-indexed samples $x[2r]$ and odd-indexed samples $x[2r+1]$. This reduces one $N$-point DFT into two $(N/2)$-point DFTs.
>
> Formula: $X[k] = E[k] + W_N^k O[k]$ and $X[k + N/2] = E[k] - W_N^k O[k]$ for $k = 0, 1, \dots, \frac{N}{2} - 1$.
>
> *(Oppenheim & Schafer Ch. 9, Sec. 9.3)*

Separating the DFT summation into even indices ($n = 2r$) and odd indices ($n = 2r + 1$) gives the **Danielson-Lanczos lemma**:

$$X[k] = \sum_{r=0}^{N/2 - 1} x[2r]\,W_{N/2}^{kr} + W_N^k \sum_{r=0}^{N/2 - 1} x[2r+1]\,W_{N/2}^{kr} = E[k] + W_N^k O[k]$$

Because both $E[k]$ and $O[k]$ are periodic with period $N/2$, evaluating the upper half $k + N/2$ reuses the same two sums with a single sign flip from $W_N^{k + N/2} = -W_N^k$:

$$X[k + N/2] = E[k] - W_N^k O[k]$$

Each paired combination $(A, B) \mapsto (A + W_N^k B,\; A - W_N^k B)$ is a **radix-2 butterfly**. It computes two outputs using only **one** complex multiplication ($W_N^k B$) and two complex additions. Applying the split recursively across $m = \log_2 N$ stages reduces the input to $N$ trivial 1-point DFTs, then recombines them in $\log_2 N$ stages of $N/2$ butterflies each.

> [!tip] Quick fact
> **Radix-2 FFT operation count:** For $N = 2^m$, a radix-2 FFT requires exactly **$\frac{N}{2}\log_2 N$ complex multiplications** and **$N\log_2 N$ complex additions**, compared to $N^2$ complex multiplications for direct DFT. For $N = 1024$, the multiplication count drops from $1{,}048{,}576$ to $5{,}120$ (a $205\times$ reduction).

### 1.2 Bit-reversal ordering and non-power-of-2 FFTs

Splitting $x[n]$ repeatedly into even and odd subsets moves each sample to a new starting slot before Stage 1. The destination index is obtained by reversing the $m$-bit binary representation of $n$. For $N = 8$ ($m = 3$ bits), index $n = 1 = (001)_2$ moves to $(100)_2 = 4$, and $n = 3 = (011)_2$ moves to $(110)_2 = 6$. This gives the **bit-reversed input order** $[0, 4, 2, 6, 1, 5, 3, 7]$. With inputs placed in bit-reversed order, every butterfly overwrites its two input memory slots in place, requiring no auxiliary array, and the final outputs $X[0], \dots, X[N-1]$ emerge in natural order *(Proakis & Manolakis Ch. 8, Sec. 8.1)*.

The dual algorithm, **Decimation-in-Frequency (DIF)**, splits the output spectrum $X[k]$ into even and odd bins instead of splitting the input sequence. DIF accepts inputs in natural order, performs the subtraction before multiplying by the twiddle factor, and produces outputs in bit-reversed order; its butterfly count is identical to DIT.

When a measurement record length $N$ is not a power of 2, modern libraries (such as FFTW) factor $N$ into small prime radices (radix-2, radix-3, radix-4, radix-5) via the **mixed-radix Cooley-Tukey algorithm**, or convert prime-length DFTs into circular convolutions using **Bluestein's chirp-z algorithm**. Both approaches keep $O(N \log N)$ scaling for any $N$.

![[advmath-wavelets-01-radix2-butterfly-complexity.webp|480]]
*Left: 8-point Radix-2 DIT FFT signal-flow graph with bit-reversed inputs and twiddle factors $W_8^r = e^{-i 2\pi r / 8}$. Right: Complex multiplication count for direct DFT ($N^2$) versus Radix-2 FFT ($(N/2)\log_2 N$).*

> [!example] Worked Example 1. 8-Point Radix-2 DIT FFT by Hand *(Oppenheim & Schafer Ch. 9 method)*
> Compute the 8-point DFT of the discrete sequence $x[n] = [1, 2, 0, -1, 3, 1, -2, 0]$ using the 3-stage Radix-2 DIT FFT algorithm, verify Parseval's energy identity, and compare the multiplication count against direct DFT.
>
> **Basis.** Twiddle factors $W_8^0 = 1$, $W_8^1 = \frac{\sqrt{2}}{2}(1 - i) \approx 0.7071 - 0.7071i$, $W_8^2 = -i$, and $W_8^3 = \frac{\sqrt{2}}{2}(-1 - i) \approx -0.7071 - 0.7071i$.
>
> **Step 1: Bit-reverse the input indices ($m = 3$ bits).**
> Mapping $[0, 1, 2, 3, 4, 5, 6, 7] \to [0, 4, 2, 6, 1, 5, 3, 7]$ gives Stage 0:
> $$s^{(0)} = [x[0], x[4], x[2], x[6], x[1], x[5], x[3], x[7]] = [1, 3, 0, -2, 2, 1, -1, 0]$$
>
> **Step 2: Stage 1 (four 2-point butterflies with $W_2^0 = 1$).**
> Each adjacent pair $(a, b)$ updates to $(a + b,\; a - b)$:
> - $(1, 3) \to (4, -2)$
> - $(0, -2) \to (-2, 2)$
> - $(2, 1) \to (3, 1)$
> - $(-1, 0) \to (-1, -1)$
> $$s^{(1)} = [4, -2, -2, 2, 3, 1, -1, -1]$$
>
> **Step 3: Stage 2 (two 4-point butterflies with $W_4^0 = 1$ and $W_4^1 = W_8^2 = -i$).**
> Combining indices $(0,2)$ and $(1,3)$ in the upper half, and $(4,6)$ and $(5,7)$ in the lower half:
> - $s^{(2)}[0] = 4 + (1)(-2) = 2$, $\quad s^{(2)}[2] = 4 - (1)(-2) = 6$
> - $s^{(2)}[1] = -2 + (-i)(2) = -2 - 2i$, $\quad s^{(2)}[3] = -2 - (-i)(2) = -2 + 2i$
> - $s^{(2)}[4] = 3 + (1)(-1) = 2$, $\quad s^{(2)}[6] = 3 - (1)(-1) = 4$
> - $s^{(2)}[5] = 1 + (-i)(-1) = 1 + i$, $\quad s^{(2)}[7] = 1 - (-i)(-1) = 1 - i$
>
> **Step 4: Stage 3 (one 8-point butterfly with $W_8^0, W_8^1, W_8^2, W_8^3$).**
> Compute the four twiddle products first:
> - $W_8^0 \cdot s^{(2)}[4] = (1)(2) = 2$
> - $W_8^1 \cdot s^{(2)}[5] = \frac{\sqrt{2}}{2}(1 - i)(1 + i) = \frac{\sqrt{2}}{2}(2) = \sqrt{2} \approx 1.4142$
> - $W_8^2 \cdot s^{(2)}[6] = (-i)(4) = -4i$
> - $W_8^3 \cdot s^{(2)}[7] = \frac{\sqrt{2}}{2}(-1 - i)(1 - i) = \frac{\sqrt{2}}{2}(-2) = -\sqrt{2} \approx -1.4142$
>
> Add and subtract each product from $s^{(2)}[0..3]$:
> - $X[0] = 2 + 2 = 4$, $\quad X[4] = 2 - 2 = 0$
> - $X[1] = (-2 - 2i) + \sqrt{2} = (-2 + \sqrt{2}) - 2i \approx -0.5858 - 2i$
> - $X[5] = (-2 - 2i) - \sqrt{2} = (-2 - \sqrt{2}) - 2i \approx -3.4142 - 2i$
> - $X[2] = 6 + (-4i) = 6 - 4i$, $\quad X[6] = 6 - (-4i) = 6 + 4i$
> - $X[3] = (-2 + 2i) + (-\sqrt{2}) = (-2 - \sqrt{2}) + 2i \approx -3.4142 + 2i$
> - $X[7] = (-2 + 2i) - (-\sqrt{2}) = (-2 + \sqrt{2}) + 2i \approx -0.5858 + 2i$
>
> **Step 5: Verify Parseval's identity and complexity.**
> $$\sum_{n=0}^{7} |x[n]|^2 = 1^2 + 2^2 + 0^2 + (-1)^2 + 3^2 + 1^2 + (-2)^2 + 0^2 = 20$$
> $$\frac{1}{8}\sum_{k=0}^{7} |X[k]|^2 = \frac{1}{8}\left[16 + 4.3431 + 52 + 15.6569 + 0 + 15.6569 + 52 + 4.3431\right] = \frac{160}{8} = 20$$
> Direct DFT requires $8^2 = 64$ complex multiplications; radix-2 FFT requires $(8/2)\log_2(8) = 12$ complex multiplications (a $5.33\times$ reduction even at $N = 8$).
>
> > [!success] Answer
> > $X = [4,\; -0.5858 - 2i,\; 6 - 4i,\; -3.4142 + 2i,\; 0,\; -3.4142 - 2i,\; 6 + 4i,\; -0.5858 + 2i]$; discrete energy equals $20$ in both domains, and radix-2 FFT uses $12$ complex multiplications instead of $64$.

## 2. Practical spectral analysis and windowing

### 2.1 Finite observation windows and spectral leakage

The DFT implicitly assumes that the captured $N$-sample record repeats periodically forever. Truncating a continuous signal $x(t)$ to a finite duration $T_{\text{record}} = N / f_s$ is mathematically identical to multiplying $x[n]$ by a **rectangular window** $w_{\text{rect}}[n] = 1$ for $0 \le n \le N - 1$ and $0$ elsewhere. By the convolution property of the Fourier transform from [[Fourier analysis, PDEs & numerical methods]], multiplication in time becomes convolution in frequency:

$$X_w(\hat{\omega}) = \frac{1}{2\pi}\int_{-\pi}^{\pi} X(\theta)\,W(\hat{\omega} - \theta)\,d\theta$$

The spectrum of a rectangular window is a Dirichlet kernel whose central main lobe has width $2\Delta f$ and whose first sidelobe peaks at **$-13.3\text{ dB}$** (about $21.7\%$ of the main-lobe peak). If a pure sine wave completes an exact integer number of cycles inside $T_{\text{record}}$ (so its frequency lands directly on a DFT bin $f_k = k \Delta f$), every other DFT bin falls on a zero crossing of the Dirichlet kernel and reads zero. If the sine wave completes a non-integer number of cycles, the DFT samples the nonzero sidelobes and spreads energy across the entire spectrum, a distortion called **spectral leakage** *(Oppenheim & Schafer Ch. 10, Sec. 10.2)*.

> [!info] Spectral leakage and scalloping loss
> **Spectral leakage** is the smearing of energy from a tonal component into adjacent and distant frequency bins caused by sharp discontinuities at the edges of a finite sampling window. **Scalloping loss** is the worst-case drop in measured peak amplitude when a tone sits halfway between two adjacent DFT bins ($f = (k + 0.5)\Delta f$).
>
> Rectangular window half-bin amplitude: $|\operatorname{sinc}(0.5)| = \frac{2}{\pi} \approx 0.6366$ ($-3.92\text{ dB}$).
>
> *(Randall Ch. 2, Sec. 2.2; Oppenheim & Schafer Ch. 10)*

To suppress spectral leakage, engineers multiply the time record by a smooth **tapering window** $w[n]$ that falls smoothly to zero (or near zero) at both ends before computing the FFT. Tapering forces a fundamental trade-off: reducing sidelobe height always widens the main lobe, which lowers the ability to separate two closely spaced tones of similar amplitude.

| Window function ($0 \le n \le N-1$) | Peak sidelobe (dB) | Main-lobe width (null-to-null, bins) | Scalloping loss (dB) | Coherent gain $\text{CG}$ | ENBW (bins) | Typical engineering use |
|---|---|---|---|---|---|---|
| **Rectangular** ($w[n] = 1$) | $-13.3$ | $2$ | $-3.92$ | $1.000$ | $1.00$ | Impact/transient tests decaying to zero inside window |
| **Hann** ($0.5 - 0.5\cos\frac{2\pi n}{N-1}$) | $-31.5$ | $4$ | $-1.42$ | $0.500$ | $1.50$ | General-purpose vibration and machinery FFT spectra |
| **Hamming** ($0.54 - 0.46\cos\frac{2\pi n}{N-1}$) | $-42.7$ | $4$ | $-1.78$ | $0.540$ | $1.36$ | First-sidelobe cancellation near strong tones |
| **Blackman** ($0.42 - 0.5\cos\theta + 0.08\cos 2\theta$) | $-58.1$ | $6$ | $-1.10$ | $0.420$ | $1.73$ | Detecting weak harmonics beside a large fundamental |
| **Kaiser** ($I_0(\beta\sqrt{1 - (\frac{n-M/2}{M/2})^2})/I_0(\beta)$) | Tunable via $\beta$ | Tunable via $\beta$ | Tunable | Tunable | Tunable | Adjustable resolution vs. leakage (and FIR design) |

*(Values follow Oppenheim & Schafer Ch. 7 & 10; Randall Ch. 2. Here $\theta = 2\pi n / (N - 1)$, $\text{CG} = \frac{1}{N}\sum w[n]$, and ENBW is the Equivalent Noise Bandwidth in DFT bins.)*[^hann-name]

> [!tip] Quick fact
> **Amplitude correction after windowing:** Tapering attenuates the signal energy. To recover the true peak amplitude of a pure tone from a windowed FFT, divide the raw spectral peak by the window's **coherent gain** $\text{CG} = \frac{1}{N}\sum_{n=0}^{N-1} w[n]$ (for example, multiply a Hann-windowed peak by $1 / 0.5 = 2$). For broadband noise Power Spectral Density (PSD), divide instead by the window's squared-sum factor $\sum w[n]^2$.

### 2.2 Zero-padding and Welch PSD

Appending $L$ zeros to an $N$-sample record before taking an $(N + L)$-point FFT is called **zero-padding**. Zero-padding decreases the plotted bin spacing to $\Delta f_{\text{zp}} = f_s / (N + L)$, which interpolates the underlying continuous Discrete-Time Fourier Transform (DTFT) and reduces scalloping loss so peak frequencies can be read accurately. However, zero-padding adds no new physical data: the **true two-tone frequency resolution** (the minimum separation required to distinguish two adjacent sine waves as separate peaks) remains fixed by the actual observation time $T_{\text{record}} = N / f_s$ and the window's main-lobe width *(Proakis & Manolakis Ch. 7)*.

For any real-valued sensor signal $x[n] \in \mathbb{R}$, the DFT exhibits **Hermitian symmetry**: $X[N - k] = \overline{X[k]}$, so $|X[N - k]| = |X[k]|$. Bins $k = 0$ (DC) through $k = N/2$ (Nyquist frequency $f_N = f_s / 2$) contain all independent spectral information. In a **one-sided amplitude spectrum**, interior bins ($1 \le k \le N/2 - 1$) are multiplied by $2 / (N \cdot \text{CG})$ to combine positive and negative frequency energy, while DC ($k = 0$) and Nyquist ($k = N/2$) are divided by $N \cdot \text{CG}$ without the factor of $2$.

Single-record FFTs of random vibration or turbulent pressure noise suffer from $100\%$ relative variance at every bin regardless of $N$. **Welch's method** divides a long record into $K$ overlapping segments (typically $50\%$ overlap with a Hann window), computes the squared magnitude of each segment's FFT, and averages them bin by bin. Averaging $K$ independent segments reduces the spectral variance by a factor of $K$ and exposes steady machinery tones buried in broadband flow noise *(Randall Ch. 2, Sec. 2.2)*.

![[advmath-wavelets-02-windows-leakage.webp|480]]
*Left: Time-domain tapering profiles for Rectangular, Hann, Hamming, and Blackman windows ($N = 64$). Right: Normalized log-magnitude spectra showing the trade-off between main-lobe width and sidelobe attenuation.*

> [!example] Worked Example 2. Windowing, Leakage, and Zero-Padding on Shaft Vibration *(Randall Ch. 2 & Oppenheim & Schafer Ch. 10 conventions)*
> An accelerometer mounted on an electric-motor bearing housing samples at $f_s = 2048\text{ Hz}$ for $N = 1024$ samples. The shaft runs at $1800\text{ rpm}$ ($1\times$ synchronous speed), and an outer-race bearing defect excites a tone at $f_{\text{BPFO}} = 143.5\text{ Hz}$.
> (a) Find the record duration $T_{\text{record}}$, the DFT bin spacing $\Delta f$, and the bin indices of both tones. Which tone causes spectral leakage?
> (b) If the record is zero-padded to $N_{\text{zp}} = 4096$ samples, find the new bin spacing and bin index for $f_{\text{BPFO}}$. Does zero-padding improve the ability to separate two tones spaced $1.5\text{ Hz}$ apart?
> (c) After applying a Hann window ($\text{CG} = 0.5$), the raw one-sided peak at $30\text{ Hz}$ reads $1.85\text{ mm/s}$. Find the true vibration velocity amplitude.
>
> **Basis.** Uniform sampling $\Delta t = 1/f_s$; coherent gain $\text{CG}_{\text{Hann}} = 0.500$.
>
> **Step 1: Record duration, bin spacing, and leakage check.**
> $$T_{\text{record}} = \frac{N}{f_s} = \frac{1024}{2048\text{ Hz}} = 0.5000\text{ s}$$
> $$\Delta f = \frac{f_s}{N} = \frac{2048\text{ Hz}}{1024} = 2.000\text{ Hz/bin}$$
> Shaft synchronous frequency:
> $$f_{\text{shaft}} = \frac{1800\text{ rev/min}}{60\text{ s/min}} = 30.00\text{ Hz} \implies k_{\text{shaft}} = \frac{30.00\text{ Hz}}{2.000\text{ Hz}} = 15.00$$
> Bearing defect frequency:
> $$k_{\text{BPFO}} = \frac{143.5\text{ Hz}}{2.000\text{ Hz}} = 71.75$$
> Because $k_{\text{shaft}} = 15$ is an exact integer (15 complete cycles in $0.5\text{ s}$), the $30\text{ Hz}$ tone has **no leakage** under a rectangular window. Because $k_{\text{BPFO}} = 71.75$ is non-integer, it leaks across neighboring bins (peaking between $k = 71$ and $k = 72$).
>
> **Step 2: Zero-padding to $N_{\text{zp}} = 4096$.**
> $$\Delta f_{\text{zp}} = \frac{2048\text{ Hz}}{4096} = 0.5000\text{ Hz/bin}$$
> $$k_{\text{BPFO,zp}} = \frac{143.5\text{ Hz}}{0.5000\text{ Hz}} = 287.00$$
> Zero-padding places a plotted bin right at $143.5\text{ Hz}$ and removes scalloping error on its peak estimate. However, it **cannot** separate two tones spaced $1.5\text{ Hz}$ apart, because the true physical resolution is still governed by $T_{\text{record}} = 0.5\text{ s}$ ($\Delta f = 2.0\text{ Hz}$, widened further by any taper window).
>
> **Step 3: Hann window coherent-gain correction.**
> $$A_{\text{true}} = \frac{A_{\text{measured}}}{\text{CG}_{\text{Hann}}} = \frac{1.85\text{ mm/s}}{0.500} = 3.70\text{ mm/s}$$
>
> > [!success] Answer
> > (a) $T_{\text{record}} = 0.500\text{ s}$, $\Delta f = 2.00\text{ Hz}$, $k_{\text{shaft}} = 15$ (no leakage), $k_{\text{BPFO}} = 71.75$ (leaks). (b) $\Delta f_{\text{zp}} = 0.500\text{ Hz}$ ($k = 287$), which interpolates peaks without improving two-tone resolution. (c) $A_{\text{true}} = 3.70\text{ mm/s}$.

## 3. Time-frequency analysis: STFT and the uncertainty limit

### 3.1 Why global Fourier transforms miss mechanical transients

The Continuous Fourier Transform $\hat{f}(\omega) = \int_{-\infty}^{\infty} f(t)e^{-i\omega t}\,dt$ integrates over all time. Its complex exponential basis functions $e^{i\omega t}$ oscillate forever with constant amplitude. This global support makes Fourier analysis ideal for stationary rotating machinery running at constant speed, where the frequency content does not change over time.

Real mechanical failures rarely stay stationary. A cracked gear tooth produces a brief high-frequency ring once per shaft revolution; a turbine blade passing through a critical speed during run-up sweeps a chirp across resonance; a cavitation bubble collapse in a centrifugal pump creates a microsecond pressure spike. If you feed a signal containing a $50\text{ Hz}$ shaft tone plus a single $2\text{ ms}$ impact pulse at $t = 0.40\text{ s}$ into a global FFT, the spectrum shows that high frequencies exist somewhere in the record, yet **all information about when the impact happened is buried in the phase** and is unreadable from the magnitude spectrum *(Mallat Ch. 4, Sec. 4.1)*.

### 3.2 Short-Time Fourier Transform (STFT) and the Heisenberg-Gabor limit

To track *when* frequencies appear, Dennis Gabor introduced the **Short-Time Fourier Transform (STFT)**: multiply the signal by a real symmetric sliding window $w(t - \tau)$ centered at time $\tau$, then take the Fourier transform of that local slice:

$$S_f(\tau, \omega) = \int_{-\infty}^{\infty} f(t)\,w(t - \tau)\,e^{-i\omega t}\,dt$$

The squared magnitude $|S_f(\tau, \omega)|^2$ plotted as a 2D time-frequency heat map is the **spectrogram**.

Choosing the window duration $T_w$ exposes a hard physical barrier rooted in the Fourier time-scaling property from [[Fourier analysis, PDEs & numerical methods]]. Define the RMS time spread $\sigma_t$ and RMS angular-frequency spread $\sigma_\omega$ of a finite-energy window $w(t)$ centered at $(0, 0)$ by

$$\sigma_t^2 = \frac{\int_{-\infty}^{\infty} t^2 |w(t)|^2\,dt}{\int_{-\infty}^{\infty} |w(t)|^2\,dt}, \qquad \sigma_\omega^2 = \frac{\int_{-\infty}^{\infty} \omega^2 |\hat{w}(\omega)|^2\,d\omega}{\int_{-\infty}^{\infty} |\hat{w}(\omega)|^2\,d\omega}$$

> [!info] Heisenberg-Gabor uncertainty principle
> No nonzero signal or window function can be arbitrarily narrow in both time and frequency simultaneously. The product of its RMS time spread and RMS frequency spread has a strict lower bound:
>
> Formula: $\sigma_t\,\sigma_\omega \ge \dfrac{1}{2}$ (equivalently, $\sigma_t\,\sigma_f \ge \dfrac{1}{4\pi} \approx 0.0796$ in Hz).
>
> Equality holds **if and only if** $w(t)$ is a **Gaussian** function $w(t) = C e^{-t^2 / (2a^2)}$ (known as a Gabor atom).
>
> *(Mallat Ch. 2, Theorem 2.6, p. 45)*

> [!tip] Quick fact
> **Fixed tiling of the STFT:** Once you choose an STFT window length $N_w$, every cell in the time-frequency plane has the exact same width $\Delta t$ and height $\Delta f$. A short window pinpoints fast high-frequency impacts in time but blurs low-frequency shaft harmonics together; a long window separates low-frequency harmonics cleanly but smears transient impacts in time.

![[advmath-wavelets-03-time-frequency-tiling.webp|480]]
*Time-frequency tiling comparison. Left: STFT partitions the plane into uniform tiles of fixed $\Delta t$ and $\Delta f$. Right: Wavelet multiresolution tiling trades frequency width for sharp time localization at high frequencies and vice versa at low frequencies, while keeping tile area constant.*

> [!example] Worked Example 3. STFT Window Trade-Off and Gabor Uncertainty Bound *(Mallat Ch. 2 & 4 conventions)*
> A vibration analyzer samples a gearbox signal at $f_s = 1000\text{ Hz}$ containing two low-frequency shaft harmonics at $20\text{ Hz}$ and $28\text{ Hz}$ alongside a brief $15\text{ ms}$ tooth-impact burst near $350\text{ Hz}$.
> (a) Compare the time duration $T_w$ and DFT frequency spacing $\Delta f$ of two STFT windows: a short window ($N_w = 32$ samples) and a long window ($N_w = 256$ samples). Which window resolves the $20\text{ Hz}$ and $28\text{ Hz}$ tones, and which pinpoints the $15\text{ ms}$ impact?
> (b) If a Gaussian Gabor window is tuned to an RMS time spread of $\sigma_t = 10\text{ ms}$, compute the smallest possible RMS angular-frequency spread $\sigma_\omega$ (rad/s) and cyclic-frequency spread $\sigma_f$ (Hz).
>
> **Basis.** $T_w = N_w / f_s$, $\Delta f = f_s / N_w$, and Heisenberg-Gabor bound $\sigma_t \sigma_\omega \ge 1/2$.
>
> **Step 1: Evaluate the short STFT window ($N_w = 32$).**
> $$T_{w,1} = \frac{32}{1000\text{ Hz}} = 0.0320\text{ s} = 32.0\text{ ms}$$
> $$\Delta f_1 = \frac{1000\text{ Hz}}{32} = 31.25\text{ Hz}$$
> This window localizes the $15\text{ ms}$ tooth impact cleanly within a $32\text{ ms}$ slice, but its $31.25\text{ Hz}$ bin spacing merges the $20\text{ Hz}$ and $28\text{ Hz}$ tones (only $8\text{ Hz}$ apart) into a single blurred peak.
>
> **Step 2: Evaluate the long STFT window ($N_w = 256$).**
> $$T_{w,2} = \frac{256}{1000\text{ Hz}} = 0.2560\text{ s} = 256.0\text{ ms}$$
> $$\Delta f_2 = \frac{1000\text{ Hz}}{256} = 3.906\text{ Hz}$$
> Because $\Delta f_2 = 3.91\text{ Hz} < 8\text{ Hz}$, the long window separates the $20\text{ Hz}$ and $28\text{ Hz}$ tones clearly, but it smears the $15\text{ ms}$ impact across a $256\text{ ms}$ time window.
>
> **Step 3: Compute the minimum frequency spread for $\sigma_t = 10\text{ ms} = 0.010\text{ s}$.**
> $$\sigma_{\omega,\min} = \frac{1}{2\sigma_t} = \frac{1}{2(0.010\text{ s})} = 50.00\text{ rad/s}$$
> $$\sigma_{f,\min} = \frac{\sigma_{\omega,\min}}{2\pi} = \frac{50.00\text{ rad/s}}{2\pi} = 7.958\text{ Hz}$$
>
> > [!success] Answer
> > (a) $N_w = 32$ gives $T_w = 32.0\text{ ms}$, $\Delta f = 31.25\text{ Hz}$ (good for the impact, blurs the low tones); $N_w = 256$ gives $T_w = 256.0\text{ ms}$, $\Delta f = 3.91\text{ Hz}$ (resolves the low tones, smears the impact). (b) $\sigma_{\omega,\min} = 50.0\text{ rad/s}$ ($\sigma_{f,\min} = 7.96\text{ Hz}$).

## 4. Wavelet transforms and Multiresolution Analysis (MRA)

### 4.1 Mother wavelets and the CWT

Mechanical and physical signals typically combine slow, long-lived trends (low frequencies) with sharp, short-lived transients (high frequencies). Rather than forcing every frequency to share one fixed window duration like the STFT, the **wavelet transform** adapts the window duration automatically: it uses **short, compressed basis functions** to measure high-frequency transients and **long, stretched basis functions** to measure low-frequency oscillations.

Start with a single finite-energy oscillating waveform $\psi(t) \in L^2(\mathbb{R})$ called the **mother wavelet**. Scaling $\psi(t)$ by a dilation parameter $a > 0$ and shifting it by a translation parameter $b \in \mathbb{R}$ generates a two-parameter family of **daughter wavelets**:

$$\psi_{a,b}(t) = \frac{1}{\sqrt{a}}\,\psi\!\left(\frac{t - b}{a}\right)$$

The prefactor $1/\sqrt{a}$ keeps the $L^2$ norm (energy) identical at every scale: $\|\psi_{a,b}\|_2 = \|\psi\|_2$. The **Continuous Wavelet Transform (CWT)** computes the inner product of the signal $f(t)$ with each daughter wavelet *(Mallat Ch. 4, Sec. 4.3)*:

$$W_f(a, b) = \langle f, \psi_{a,b} \rangle = \frac{1}{\sqrt{a}}\int_{-\infty}^{\infty} f(t)\,\overline{\psi\!\left(\frac{t - b}{a}\right)}\,dt$$

The squared magnitude $|W_f(a, b)|^2$ is the **scalogram**. Small scale $a$ compresses $\psi$ in time and probes **high frequencies**; large scale $a$ stretches $\psi$ in time and probes **low frequencies**. For a mother wavelet with center frequency $f_c$ sampled at period $\Delta t$, the approximate **pseudo-frequency** at scale $a$ is $f_a = f_c / (a\,\Delta t)$.[^cwt-freq]

> [!info] Admissibility condition and vanishing moments
> For the CWT to be invertible (allowing exact reconstruction of $f(t)$ from $W_f(a, b)$), the mother wavelet must satisfy the **admissibility condition**:
>
> $$C_\psi = \int_{-\infty}^{\infty} \frac{|\hat{\psi}(\omega)|^2}{|\omega|}\,d\omega < \infty$$
>
> For any integrable wavelet, finiteness near $\omega = 0$ requires $\hat{\psi}(0) = \int_{-\infty}^{\infty} \psi(t)\,dt = 0$ (**zero mean**). A wavelet has **$p$ vanishing moments** if $\int_{-\infty}^{\infty} t^m \psi(t)\,dt = 0$ for $m = 0, 1, \dots, p - 1$, meaning it yields zero response to any polynomial trend of degree less than $p$.
>
> *(Mallat Ch. 4, Sec. 4.3; Ch. 7, Sec. 7.2)*

| Wavelet family | Compact support? | Orthogonal? | Symmetric? | Vanishing moments $p$ | Main engineering strength |
|---|---|---|---|---|---|
| **Haar (`db1`)** | Yes ($[0, 1]$) | Yes | Antisymmetric | $1$ | Simplest step-edge detector and hand-calculable DWT |
| **Daubechies (`dbN`)** | Yes ($2N - 1$) | Yes | No (except `db1`) | $N$ | Minimal support width for $N$ vanishing moments; data compression |
| **Symlets (`symN`)** | Yes ($2N - 1$) | Yes | Near-symmetric | $N$ | Lower phase distortion than `dbN` for signal denoising |
| **Coiflets (`coifN`)** | Yes ($6N - 1$) | Yes | Near-symmetric | $2N$ | Vanishing moments on both $\psi$ and scaling function $\phi$ |
| **Mexican Hat (Ricker)** | No (rapid decay) | No | Yes | $2$ | Second derivative of Gaussian; sharp peak and ridge detection in CWT |
| **Morlet** | No (Gaussian envelope) | No | Yes (real part) | $\approx 1$ (adjusted) | Complex Gaussian-modulated sine; bearing fault envelope CWT |

*(Compiled from Mallat Ch. 4 & 7; Strang & Nguyen Ch. 4 & 6.)*

### 4.2 Multiresolution Analysis (MRA) and Mallat's pyramidal DWT

Evaluating the CWT at all continuous $(a, b)$ is highly redundant. Sampling on a **dyadic grid** ($a = 2^j$, $b = k \cdot 2^j$ for integers $j, k$) constructs an orthonormal basis of $L^2(\mathbb{R})$ through **Multiresolution Analysis (MRA)**. MRA defines a ladder of nested closed subspaces $\dots \subset V_{-1} \subset V_0 \subset V_1 \subset \dots$ where moving from $V_j$ to $V_{j+1}$ doubles the resolution. The information added between consecutive scales lives in the orthogonal complement **detail subspace** $W_j$ such that $V_{j+1} = V_j \oplus W_j$ *(Strang & Nguyen Ch. 1 & 4)*.

Each coarse subspace $V_j$ is spanned by shifts of a low-pass **scaling function** $\phi(t)$ (unit integral, $\int \phi(t)\,dt = 1$), while each detail subspace $W_j$ is spanned by shifts of the band-pass **wavelet** $\psi(t)$ (zero integral). Because $V_0 \subset V_1$ and $W_0 \subset V_1$, both satisfy **two-scale dilation equations**:

$$\phi(t) = \sqrt{2}\sum_{k} h[k]\,\phi(2t - k), \qquad \psi(t) = \sqrt{2}\sum_{k} g[k]\,\phi(2t - k)$$

For an orthogonal compactly supported wavelet of filter length $L$, the high-pass filter $g[k]$ is the **Quadrature Mirror Filter (QMF)** of the low-pass filter $h[k]$:

$$g[k] = (-1)^k h[L - 1 - k], \qquad \sum_{k} h[k] = \sqrt{2}, \qquad \sum_{k} g[k] = 0$$

Stephane Mallat proved that you never need to evaluate integrals of $\phi(t)$ or $\psi(t)$ directly on discrete data. Instead, the **Discrete Wavelet Transform (DWT)** passes the discrete signal $x[n]$ through the low-pass filter $h$ and high-pass filter $g$, then **downsamples by 2** ($\downarrow 2$, keeping every second sample) to produce Level-1 **approximation coefficients** $A_1$ (band $[0, f_N/2]$) and **detail coefficients** $D_1$ (band $[f_N/2, f_N]$). Feeding $A_1$ recursively into the same filter pair generates $A_2, D_2$, then $A_3, D_3$, and so on.

> [!tip] Quick fact
> **DWT complexity and denoising:** Because each level halves the sample count ($N + N/2 + N/4 + \dots < 2N$), Mallat's pyramidal DWT runs in **$O(N)$ operations** (asymptotically faster than the FFT's $O(N \log_2 N)$). For denoising white Gaussian noise of standard deviation $\sigma$ in $N$ samples, the **Donoho-Johnstone universal threshold** is $\lambda = \sigma\sqrt{2\ln N}$, applied to detail coefficients via **soft thresholding** $\eta_S(d, \lambda) = \operatorname{sgn}(d)\max(|d| - \lambda, 0)$.

![[advmath-wavelets-04-wavelet-families-mra.webp|480]]
*Left: Haar, Mexican Hat, and real Morlet mother wavelets (all zero mean). Right: 3-level Mallat pyramidal DWT filter bank splitting the Nyquist band $[0, f_N]$ into dyadic octaves in $O(N)$ operations.*

> [!example] Worked Example 4. Two-Level Haar DWT, Exact Reconstruction, and Denoising *(Strang & Nguyen Ch. 1 & Mallat Ch. 11 method)*
> For the normalized Haar wavelet, the low-pass filter is $h = [1/\sqrt{2},\; 1/\sqrt{2}]$ and the high-pass filter is $g = [1/\sqrt{2},\; -1/\sqrt{2}]$. Given the 8-sample sensor record $x = [8, 6, 4, 4, 2, 10, 6, 2]$:
> (a) Compute the 2-level Haar DWT coefficients ($D_1$, $D_2$, and $A_2$).
> (b) Verify discrete energy conservation (Parseval's theorem for orthogonal wavelets).
> (c) Reconstruct $x$ exactly from $(A_2, D_2, D_1)$, then compute the denoised signal after soft-thresholding $D_1$ and $D_2$ with $\lambda = 2.0$.
>
> **Basis.** Orthonormal Haar pair: $a_j[k] = (a_{j-1}[2k] + a_{j-1}[2k+1])/\sqrt{2}$, $d_j[k] = (a_{j-1}[2k] - a_{j-1}[2k+1])/\sqrt{2}$; inverse step $a_{j-1}[2k] = (a_j[k] + d_j[k])/\sqrt{2}$, $a_{j-1}[2k+1] = (a_j[k] - d_j[k])/\sqrt{2}$.
>
> **Step 1: Level-1 Haar decomposition ($x \to A_1, D_1$).**
> Group $x$ into four pairs $(8,6), (4,4), (2,10), (6,2)$:
> $$A_1 = \frac{1}{\sqrt{2}}[8+6,\; 4+4,\; 2+10,\; 6+2] = \frac{1}{\sqrt{2}}[14,\; 8,\; 12,\; 8] \approx [9.8995,\; 5.6569,\; 8.4853,\; 5.6569]$$
> $$D_1 = \frac{1}{\sqrt{2}}[8-6,\; 4-4,\; 2-10,\; 6-2] = \frac{1}{\sqrt{2}}[2,\; 0,\; -8,\; 4] \approx [1.4142,\; 0.0000,\; -5.6569,\; 2.8284]$$
>
> **Step 2: Level-2 Haar decomposition ($A_1 \to A_2, D_2$).**
> Notice $\frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} = \frac{1}{2}$ gives exact integers:
> $$A_2 = \frac{1}{2}[14 + 8,\; 12 + 8] = [11,\; 10]$$
> $$D_2 = \frac{1}{2}[14 - 8,\; 12 - 8] = [3,\; 2]$$
>
> **Step 3: Verify Parseval energy conservation.**
> $$E_x = 8^2 + 6^2 + 4^2 + 4^2 + 2^2 + 10^2 + 6^2 + 2^2 = 64 + 36 + 16 + 16 + 4 + 100 + 36 + 4 = 276$$
> $$E_{\text{DWT}} = \|A_2\|_2^2 + \|D_2\|_2^2 + \|D_1\|_2^2 = (11^2 + 10^2) + (3^2 + 2^2) + \frac{2^2 + 0^2 + (-8)^2 + 4^2}{2} = 221 + 13 + 42 = 276$$
>
> **Step 4: Exact inverse reconstruction.**
> Level 2 to Level 1:
> $$A_1 = \frac{1}{\sqrt{2}}[11+3,\; 11-3,\; 10+2,\; 10-2] = \frac{1}{\sqrt{2}}[14,\; 8,\; 12,\; 8]$$
> Level 1 to $x$:
> $$x = \frac{1}{2}[14+2,\; 14-2,\; 8+0,\; 8-0,\; 12-8,\; 12+8,\; 8+4,\; 8-4] = [8,\; 6,\; 4,\; 4,\; 2,\; 10,\; 6,\; 2]$$
>
> **Step 5: Soft-threshold denoising ($\lambda = 2.0$) on details only (keep $A_2$ untouched).**
> Applying $\eta_S(d, 2.0) = \operatorname{sgn}(d)\max(|d| - 2.0, 0)$:
> $$D_{2,\text{th}} = [3 - 2,\; 2 - 2] = [1,\; 0]$$
> $$D_{1,\text{th}} = [0,\; 0,\; -5.6569 + 2.0,\; 2.8284 - 2.0] = [0,\; 0,\; -3.6569,\; 0.8284]$$
> Reconstructing from $(A_2, D_{2,\text{th}}, D_{1,\text{th}})$ gives $A_{1,\text{den}} = \frac{1}{\sqrt{2}}[12, 10, 10, 10]$ and
> $$x_{\text{den}} = [6.000,\; 6.000,\; 5.000,\; 5.000,\; 2.414,\; 7.586,\; 5.586,\; 4.414]$$
> Small fluctuations in the first half are smoothed flat while the large jump from $2$ to $10$ survives clearly.
>
> > [!success] Answer
> > (a) $A_2 = [11, 10]$, $D_2 = [3, 2]$, $D_1 = [\sqrt{2}, 0, -4\sqrt{2}, 2\sqrt{2}]$. (b) Energy $= 276$ in both domains. (c) Exact inverse recovers $x$; soft thresholding ($\lambda = 2.0$) yields $x_{\text{den}} = [6.00, 6.00, 5.00, 5.00, 2.41, 7.59, 5.59, 4.41]$.

## 5. Digital signal filtering: LTI systems and FIR filter design

### 5.1 Frequency response on the unit circle and linear phase

A causal linear time-invariant (LTI) digital filter maps an input sample stream $x[n]$ to an output stream $y[n]$ through a constant-coefficient difference equation:

$$y[n] + \sum_{k=1}^{N} a_k\,y[n - k] = \sum_{k=0}^{M} b_k\,x[n - k]$$

Taking the unilateral Z-transform from [[Fourier analysis, PDEs & numerical methods]] with zero initial conditions yields the rational **system transfer function**:

$$H(z) = \frac{Y(z)}{X(z)} = \frac{\sum_{k=0}^{M} b_k\,z^{-k}}{1 + \sum_{k=1}^{N} a_k\,z^{-k}}$$

When all poles of $H(z)$ lie strictly inside the unit circle $|z| < 1$ (so the system is BIBO stable), evaluating $H(z)$ on the unit circle $z = e^{i\hat{\omega}}$ gives the **discrete-time frequency response** $H(e^{i\hat{\omega}}) = |H(e^{i\hat{\omega}})|\,e^{i\phi(\hat{\omega})}$, where $\hat{\omega} = 2\pi f / f_s$ is the normalized digital angular frequency in radians per sample ($\hat{\omega} = \pi$ corresponds to the Nyquist frequency $f_N = f_s / 2$) *(Oppenheim & Schafer Ch. 2 & 5)*.

> [!info] Group delay and linear phase
> **Group delay** $\tau_g(\hat{\omega})$ measures how many samples the envelope of a narrowband component at frequency $\hat{\omega}$ is delayed as it passes through the filter:
>
> Formula: $\tau_g(\hat{\omega}) = -\dfrac{d\phi(\hat{\omega})}{d\hat{\omega}}$ (units: samples; multiply by $T_s = 1/f_s$ for seconds).
>
> A filter has **linear phase** when $\phi(\hat{\omega}) = -\alpha \hat{\omega}$ (or $-\alpha\hat{\omega} + \beta$), which makes $\tau_g = \alpha$ constant across all frequencies. Every harmonic of a mechanical impact pulse is delayed by the exact same time, so the waveform keeps its shape without phase dispersion.
>
> *(Oppenheim & Schafer Ch. 5, Sec. 5.7)*

Digital filters divide into two structural families based on whether feedback terms ($a_k$) are present:

| Property | Finite Impulse Response (FIR) | Infinite Impulse Response (IIR) |
|---|---|---|
| Feedback coefficients $a_k$ | None ($a_k = 0$ for all $k \ge 1$) | Present (at least one $a_k \ne 0$) |
| Poles of $H(z)$ | All poles sit at the origin $z = 0$ | Nonzero poles anywhere inside $|z| < 1$ |
| BIBO stability | **Always guaranteed** for finite taps | Must verify all $|z_p| < 1$ (sensitive to quantization) |
| Phase response | Exact **linear phase** easily achieved via tap symmetry | Nonlinear phase (except offline forward-backward `filtfilt`) |
| Order needed for sharp cutoff | High (often $M = 30$ to $200+$ taps) | Low (typically 2nd to 8th order) |
| Typical ME application | Waveform-preserving impact/strain filtering, phase-critical arrays | Real-time low-latency control loops, anti-drift high-pass, octave bands |

### 5.2 Windowed-sinc FIR low-pass design

Because an FIR filter has no feedback, its transfer function is a polynomial in $z^{-1}$ and its impulse response equals its coefficients: $h[n] = b_n$ for $0 \le n \le M$ (order $M$, containing $L = M + 1$ taps). If the impulse response is **symmetric** around its center ($h[n] = h[M - n]$), the filter has exact linear phase with constant group delay $\tau_g = M / 2$ samples. When $M$ is even ($L$ odd, known as a **Type I** linear-phase FIR), $\tau_g$ is an integer number of samples and the filter can realize low-pass, high-pass, band-pass, or band-stop responses without restriction *(Proakis & Manolakis Ch. 10, Sec. 10.2)*.

An ideal brick-wall low-pass filter with cutoff $\hat{\omega}_c = 2\pi f_c / f_s$ has an infinitely long, non-causal sinc impulse response. Shifting its center by $M / 2$ samples to make it causal and truncating to $0 \le n \le M$ yields the ideal windowed kernel:

$$h_d[n] = \frac{\sin\!\left[\hat{\omega}_c\,(n - M/2)\right]}{\pi\,(n - M/2)}, \qquad h_d[M/2] = \frac{\hat{\omega}_c}{\pi}$$

Hard truncation ($w[n] = 1$) leaves a fixed $\approx 9\%$ Gibbs overshoot in the passband and only $-21\text{ dB}$ stopband attenuation regardless of $M$. Multiplying $h_d[n]$ by a tapering window $w[n]$ (Section 2.1) suppresses those ripples:

$$h[n] = h_d[n]\,w[n], \qquad n = 0, 1, \dots, M$$

> [!tip] Quick fact
> **FIR window-method stopband attenuation and transition width:** A **Hann** window gives $-44\text{ dB}$ stopband attenuation with transition width $\Delta \hat{\omega} \approx 6.2\pi / M$; a **Hamming** window gives **$-53\text{ dB}$** with $\Delta \hat{\omega} \approx 6.6\pi / M$; a **Blackman** window gives **$-74\text{ dB}$** with $\Delta \hat{\omega} \approx 11\pi / M$. Normalize taps by dividing by $\sum_{n=0}^{M} h[n]$ to lock unity DC gain ($|H(e^{i0})| = 1$).

![[advmath-wavelets-05-fir-window-design.webp|480]]
*Left: 21-tap ($M = 20$) Type I linear-phase FIR low-pass impulse response comparing rectangular truncation against a Hamming window ($\tau_g = 10$ samples). Right: Resulting magnitude responses showing stopband rejection improving from $-21\text{ dB}$ to $-53\text{ dB}$.*

> [!example] Worked Example 5. Five-Tap Linear-Phase FIR Low-Pass Design *(Oppenheim & Schafer Ch. 7, Sec. 7.5 method)*
> Design a 5-tap ($M = 4$, Type I linear-phase) FIR low-pass filter with cutoff $f_c = 200\text{ Hz}$ at sampling rate $f_s = 1000\text{ Hz}$ using a Hamming window.
> (a) Compute all five normalized filter taps $h[0], \dots, h[4]$ for unity DC gain.
> (b) Compute the exact group delay in samples and milliseconds.
> (c) Evaluate the magnitude response $|H(e^{i\hat{\omega}})|$ at $f = 0\text{ Hz}$ (DC), $f = 200\text{ Hz}$ (cutoff), and $f = 500\text{ Hz}$ (Nyquist).
>
> **Basis.** $\hat{\omega}_c = 2\pi f_c / f_s = 2\pi(200)/1000 = 0.4\pi\text{ rad/sample}$; center tap $M/2 = 2$; Hamming window $w[n] = 0.54 - 0.46\cos(2\pi n / 4)$.
>
> **Step 1: Compute the ideal shifted sinc taps $h_d[n]$ for $n = 0, 1, 2, 3, 4$.**
> - $n = 2$ ($m = 0$): $h_d[2] = \frac{0.4\pi}{\pi} = 0.400000$
> - $n = 1, 3$ ($m = \pm 1$): $h_d[1] = h_d[3] = \frac{\sin(0.4\pi)}{\pi(1)} = \frac{0.951057}{3.141593} = 0.302731$
> - $n = 0, 4$ ($m = \pm 2$): $h_d[0] = h_d[4] = \frac{\sin(0.8\pi)}{2\pi} = \frac{0.587785}{6.283185} = 0.093549$
>
> **Step 2: Compute the Hamming window weights $w[n]$ and multiply.**
> - $w[0] = w[4] = 0.54 - 0.46\cos(0) = 0.0800$
> - $w[1] = w[3] = 0.54 - 0.46\cos(\pi/2) = 0.5400$
> - $w[2] = 0.54 - 0.46\cos(\pi) = 1.0000$
>
> Raw taps $h_{\text{raw}}[n] = h_d[n]\,w[n]$:
> - $h_{\text{raw}}[0] = h_{\text{raw}}[4] = (0.093549)(0.0800) = 0.007484$
> - $h_{\text{raw}}[1] = h_{\text{raw}}[3] = (0.302731)(0.5400) = 0.163475$
> - $h_{\text{raw}}[2] = (0.400000)(1.0000) = 0.400000$
>
> Sum of raw taps: $S = 2(0.007484) + 2(0.163475) + 0.400000 = 0.741917$. Dividing each tap by $S$ gives unity DC gain:
> $$h[0] = h[4] = 0.01009, \qquad h[1] = h[3] = 0.22034, \qquad h[2] = 0.53914$$
>
> **Step 3: Group delay.**
> Because $h[n] = h[4 - n]$ is symmetric, phase is strictly linear with
> $$\tau_g = \frac{M}{2} = \frac{4}{2} = 2\text{ samples} = 2 \times \frac{1}{1000\text{ Hz}} = 2.00\text{ ms}$$
>
> **Step 4: Evaluate $|H(e^{i\hat{\omega}})| = |h[2] + 2h[1]\cos\hat{\omega} + 2h[0]\cos(2\hat{\omega})|$** (factoring out $e^{-i 2\hat{\omega}}$):
> - At $f = 0\text{ Hz}$ ($\hat{\omega} = 0$): $|H| = 0.53914 + 2(0.22034)(1) + 2(0.01009)(1) = 1.0000$ ($0.00\text{ dB}$).
> - At $f = 200\text{ Hz}$ ($\hat{\omega} = 0.4\pi$): $|H| = |0.53914 + 2(0.22034)(0.30902) + 2(0.01009)(-0.80902)| = 0.6590$ ($-3.62\text{ dB}$).
> - At $f = 500\text{ Hz}$ ($\hat{\omega} = \pi$): $|H| = |0.53914 + 2(0.22034)(-1) + 2(0.01009)(1)| = 0.1186$ ($-18.52\text{ dB}$).
>
> > [!success] Answer
> > (a) $h = [0.01009,\; 0.22034,\; 0.53914,\; 0.22034,\; 0.01009]$. (b) $\tau_g = 2\text{ samples}$ ($2.00\text{ ms}$). (c) $|H| = 1.000$ ($0\text{ dB}$) at DC, $0.659$ ($-3.62\text{ dB}$) at $200\text{ Hz}$, and $0.119$ ($-18.52\text{ dB}$) at $500\text{ Hz}$.

## 6. Infinite Impulse Response (IIR) filters and ME applications

### 6.1 Recursive IIR prototypes

When a real-time embedded controller needs a sharp low-pass or band-pass cutoff with minimal delay and few multiplications per sample, **IIR filters** outperform FIR filters by an order of magnitude in computational efficiency. Rather than designing poles and zeros directly in the $z$-plane, standard practice starts from a classical continuous-time analog prototype $H_a(s)$ and maps it into $H(z)$ *(Oppenheim & Schafer Ch. 7, Sec. 7.1–7.2)*:

- **Butterworth:** maximally flat magnitude in both passband and stopband; squared magnitude $|H_a(i\Omega)|^2 = [1 + (\Omega/\Omega_c)^{2N}]^{-1}$; smooth roll-off of $-20N\text{ dB/decade}$ with the gentlest phase distortion among classical IIR families.
- **Chebyshev Type I:** sharper transition band than Butterworth of the same order $N$, achieved by allowing uniform ripple in the passband while keeping the stopband monotonic.
- **Chebyshev Type II (Inverse Chebyshev):** flat passband with equiripple zeros in the stopband.
- **Elliptic (Cauer):** steepest possible transition band for a given order $N$, trading equiripple behavior in both passband and stopband and stronger phase nonlinearity near cutoff.

### 6.2 The bilinear transform and frequency pre-warping

To convert $H_a(s)$ into a digital filter $H(z)$ without aliasing the analog tail, apply the **bilinear transform** (which corresponds to trapezoidal numerical integration of the underlying ODE):

$$s = \frac{2}{T_s}\,\frac{1 - z^{-1}}{1 + z^{-1}} = \frac{2}{T_s}\,\frac{z - 1}{z + 1}$$

This conformal map sends the entire left half of the $s$-plane ($\operatorname{Re}(s) < 0$) strictly inside the unit circle $|z| < 1$, so **every stable analog prototype maps to a guaranteed BIBO-stable digital IIR filter**. It compresses the entire analog imaginary axis $\Omega \in (-\infty, \infty)$ onto the unit circle $\hat{\omega} \in (-\pi, \pi)$ with zero aliasing *(Proakis & Manolakis Ch. 10, Sec. 10.3)*.

Setting $s = i\Omega$ and $z = e^{i\hat{\omega}}$ reveals the nonlinear compression between analog frequency $\Omega$ (rad/s) and digital frequency $\hat{\omega}$ (rad/sample):

$$\Omega = \frac{2}{T_s}\tan\!\left(\frac{\hat{\omega}}{2}\right) = 2 f_s \tan\!\left(\frac{\pi f}{f_s}\right), \qquad \hat{\omega} = 2\arctan\!\left(\frac{\Omega T_s}{2}\right)$$

Because $\tan(\hat{\omega}/2) > \hat{\omega}/2$ for $\hat{\omega} > 0$, substituting an unwarped analog cutoff $\Omega_c = 2\pi f_c$ shifts the actual digital cutoff downward. **Frequency pre-warping** cancels that shift completely: compute the pre-warped analog cutoff $\Omega_c = \frac{2}{T_s}\tan(\pi f_c / f_s)$ first, build $H_a(s)$ using $\Omega_c$, and then apply the bilinear substitution. The resulting digital filter hits the exact target $-3\text{ dB}$ gain at $f_c$.

> [!tip] Quick fact
> **Bilinear transform shortcut:** Defining the dimensionless constant $K = \tan(\pi f_c / f_s) = \Omega_c T_s / 2$, the 1st-order digital Butterworth low-pass filter simplifies directly to $H(z) = \dfrac{K(1 + z^{-1})}{(1 + K) + (K - 1)z^{-1}}$, with a zero at Nyquist ($z = -1$) and a single real pole at $z_p = \dfrac{1 - K}{1 + K} \in (-1, 1)$.

### 6.3 Mechanical engineering diagnostics: anti-aliasing and offline filtering

In machinery vibration and acoustic testing, digital filters operate inside a strict physical signal chain *(Randall Ch. 2 & 5)*:

1. **Analog anti-aliasing filter (before the ADC):** A digital low-pass filter **cannot** remove aliased frequencies after sampling, because once a high-frequency vibration component above $f_N = f_s / 2$ folds into the baseband during digitization, it is mathematically indistinguishable from a real low-frequency tone. Every instrumentation front end therefore places an analog low-pass filter (typically set near $0.4 f_s$) ahead of the analog-to-digital converter.
2. **Envelope analysis for rolling-element bearings:** Early spalling on a bearing race generates faint periodic impacts that excite high-frequency structural resonances (often $2\text{ kHz}$ to $10\text{ kHz}$), buried beneath strong low-frequency shaft unbalance ($1\times$ and $2\times$ RPM). Engineers apply a digital band-pass filter around the structural resonance band, demodulate the amplitude envelope (via Hilbert transform or rectification + low-pass filtering), and compute an FFT of the envelope to isolate the Ball Pass Frequency Outer (BPFO) or Inner (BPFI) race peaks.
3. **Zero-phase offline filtering (`filtfilt`):** When vibration or strain-gauge logs are analyzed offline rather than in a real-time feedback loop, running an IIR filter forward through the record and then backward through the time-reversed output yields transfer function $|H(e^{i\hat{\omega}})|^2$: the phase shift cancels to **exact zero** at every frequency while doubling the filter's roll-off steepness.

![[advmath-wavelets-06-iir-bilinear-warping.webp|480]]
*Left: Nonlinear frequency warping $\hat{\omega} = 2\arctan(\Omega T_s / 2)$ compressing $\Omega \in [0, \infty)$ into $[0, \pi]$. Right: Magnitude responses of pre-warped 1st-order (Worked Example 6) and 2nd-order digital Butterworth low-pass filters ($f_c = 100\text{ Hz}$, $f_s = 1000\text{ Hz}$).*

> [!example] Worked Example 6. First-Order Digital Butterworth IIR Filter via Bilinear Transform *(Oppenheim & Schafer Ch. 7, Sec. 7.2 method)*
> Design a 1st-order digital Butterworth low-pass filter with a $-3\text{ dB}$ cutoff frequency of $f_c = 100\text{ Hz}$ for an accelerometer sampled at $f_s = 1000\text{ Hz}$.
> (a) Compute the pre-warped analog cutoff $\Omega_c$ and compare it to the unwarped value $2\pi f_c$.
> (b) Derive $H(z)$, write the time-domain difference equation, and verify BIBO stability.
> (c) Verify the filter gain at $f = 0\text{ Hz}$, $f = 100\text{ Hz}$, and $f = 500\text{ Hz}$ (Nyquist).
>
> **Basis.** $T_s = 1 / f_s = 0.001\text{ s}$; 1st-order analog Butterworth prototype $H_a(s) = \dfrac{\Omega_c}{s + \Omega_c}$; bilinear map $s = \dfrac{2}{T_s}\dfrac{1 - z^{-1}}{1 + z^{-1}}$.
>
> **Step 1: Pre-warp the cutoff frequency.**
> $$\hat{\omega}_c = \frac{2\pi f_c}{f_s} = \frac{2\pi(100\text{ Hz})}{1000\text{ Hz}} = 0.2\pi\text{ rad/sample}$$
> $$K = \tan\!\left(\frac{\hat{\omega}_c}{2}\right) = \tan(0.1\pi) = \tan(18^\circ) = 0.324920$$
> $$\Omega_c = \frac{2}{T_s}\,K = \frac{2}{0.001\text{ s}}(0.324920) = 649.84\text{ rad/s}$$
> Compare against the unwarped value $2\pi(100) = 628.32\text{ rad/s}$: pre-warping raises $\Omega_c$ by $3.4\%$ so bilinear compression lands the digital $-3\text{ dB}$ point right on $100\text{ Hz}$.
>
> **Step 2: Substitute the bilinear map into $H_a(s)$ and simplify.**
> $$H(z) = \frac{\Omega_c}{\frac{2}{T_s}\frac{1 - z^{-1}}{1 + z^{-1}} + \Omega_c} = \frac{K(1 + z^{-1})}{(1 - z^{-1}) + K(1 + z^{-1})} = \frac{K + K z^{-1}}{(1 + K) + (K - 1)z^{-1}}$$
> Divide numerator and denominator by $1 + K = 1.324920$:
> $$b_0 = b_1 = \frac{0.324920}{1.324920} = 0.245237, \qquad a_1 = \frac{0.324920 - 1}{1.324920} = -0.509525$$
> $$H(z) = \frac{0.245237 + 0.245237 z^{-1}}{1 - 0.509525 z^{-1}}$$
> Time-domain difference equation:
> $$y[n] = 0.509525\,y[n - 1] + 0.245237\,x[n] + 0.245237\,x[n - 1]$$
> The single pole sits at $z_p = 0.509525$. Since $|z_p| = 0.5095 < 1$, the filter is **BIBO stable**.
>
> **Step 3: Check frequency response at DC, cutoff, and Nyquist.**
> - At $f = 0\text{ Hz}$ ($z = 1$): $H(1) = \dfrac{0.245237(2)}{1 - 0.509525} = \dfrac{0.490475}{0.490475} = 1.0000$ ($0.00\text{ dB}$).
> - At $f = 100\text{ Hz}$ ($z = e^{i 0.2\pi}$): $s = i\Omega_c$, so $|H(e^{i 0.2\pi})| = \left|\dfrac{\Omega_c}{i\Omega_c + \Omega_c}\right| = \dfrac{1}{\sqrt{2}} = 0.7071$ ($-3.01\text{ dB}$), phase $= -45.0^\circ$.
> - At $f = 500\text{ Hz}$ ($z = -1$): $H(-1) = \dfrac{0.245237(1 - 1)}{1 + 0.509525} = 0$ ($-\infty\text{ dB}$), which confirms a complete null at Nyquist.
>
> > [!success] Answer
> > (a) $\Omega_c = 649.84\text{ rad/s}$ (versus $628.32\text{ rad/s}$ unwarped). (b) $y[n] = 0.5095 y[n-1] + 0.2452 x[n] + 0.2452 x[n-1]$, pole at $z_p = 0.5095$ (BIBO stable). (c) $|H| = 1.000$ at DC, $0.7071$ ($-3.01\text{ dB}$) at $100\text{ Hz}$, and $0$ at $500\text{ Hz}$.

## 7. Self-checks

> [!question]- 1. A vibration analyzer increases its FFT block size from $N = 1024$ to $N = 4096$ at a fixed sampling rate $f_s = 4096\text{ Hz}$. By what factor do (a) the frequency resolution $\Delta f$ and (b) the radix-2 FFT multiplication count change?
> > [!success]- Answer
> > (a) $\Delta f = f_s / N$ improves by a factor of **4** (from $4\text{ Hz}$ to $1\text{ Hz}$), because the record duration $T_{\text{record}}$ quadruples from $0.25\text{ s}$ to $1.0\text{ s}$. (b) Multiplications grow from $(1024/2)(10) = 5{,}120$ to $(4096/2)(12) = 24{,}576$, a factor of **$4.8\times$** (far smaller than the $16\times$ increase a direct DFT would require).

> [!question]- 2. An engineer zero-pads a $0.25\text{ s}$ accelerometer capture ($f_s = 1024\text{ Hz}$, $N = 256$) with $768$ trailing zeros to take a $1024$-point FFT. Can this spectrum cleanly separate two constant-speed pump tones at $60\text{ Hz}$ and $62\text{ Hz}$?
> > [!success]- Answer
> > **No.** The true frequency resolution is set by the physical observation time $T_{\text{record}} = 0.25\text{ s}$, so $\Delta f = 1/0.25 = 4\text{ Hz}$ (wider still if a Hann or Hamming taper is applied). Two tones only $2\text{ Hz}$ apart overlap inside one main lobe; zero-padding only interpolates the merged lobe on a $1\text{ Hz}$ grid.

> [!question]- 3. Why can a non-negative Gaussian pulse $g(t) = e^{-t^2/2}$ work as an STFT window, yet fail as a mother wavelet for the Continuous Wavelet Transform?
> > [!success]- Answer
> > A Gaussian pulse has strictly positive integral $\int_{-\infty}^{\infty} e^{-t^2/2}\,dt = \sqrt{2\pi} \ne 0$, so $\hat{g}(0) \ne 0$ and the admissibility integral $C_g = \int |\hat{g}(\omega)|^2/|\omega|\,d\omega$ diverges at $\omega = 0$. A mother wavelet must oscillate with **zero mean** ($\hat{\psi}(0) = 0$) for exact CWT inversion.

> [!question]- 4. A 3-level Mallat DWT decomposes an accelerometer record sampled at $f_s = 3200\text{ Hz}$. What frequency band (in Hz) does each output subband ($D_1$, $D_2$, $D_3$, $A_3$) cover?
> > [!success]- Answer
> > The Nyquist frequency is $f_N = f_s / 2 = 1600\text{ Hz}$. Each level bisects the lower band: $D_1 \in [800, 1600]\text{ Hz}$, $D_2 \in [400, 800]\text{ Hz}$, $D_3 \in [200, 400]\text{ Hz}$, and $A_3 \in [0, 200]\text{ Hz}$.

> [!question]- 5. A 31-tap symmetric linear-phase FIR filter runs at $f_s = 2000\text{ Hz}$. What is its filter order $M$, its group delay in milliseconds, and can any choice of real finite tap weights make this filter unstable?
> > [!success]- Answer
> > With $L = 31$ taps, the order is $M = L - 1 = 30$. Its constant group delay is $\tau_g = M / 2 = 15\text{ samples} = 15 / 2000\text{ s} = 7.5\text{ ms}$. Because all poles lie at $z = 0$, an FIR filter with finite tap weights is **always BIBO stable**.

> [!question]- 6. If you skip frequency pre-warping when applying the bilinear transform to a low-pass analog prototype with cutoff $f_c = 350\text{ Hz}$ at $f_s = 1000\text{ Hz}$, will the actual digital $-3\text{ dB}$ cutoff fall above or below $350\text{ Hz}$?
> > [!success]- Answer
> > **Below $350\text{ Hz}$.** Bilinear compression maps $\Omega = 2\pi(350) = 2199.1\text{ rad/s}$ to $\hat{\omega} = 2\arctan(2199.1 \times 0.001 / 2) = 1.665\text{ rad/sample}$, which corresponds to $f = 1.665 \times 1000 / (2\pi) = 265.0\text{ Hz}$ instead of $350\text{ Hz}$.

> [!question]- 7. A rotating shaft has a $900\text{ Hz}$ gear-mesh tone, and an engineer samples it at $f_s = 1000\text{ Hz}$ without an analog anti-aliasing filter and plans to apply a digital $400\text{ Hz}$ low-pass filter afterward. Where does the gear-mesh tone appear, and does the digital filter remove it?
> > [!success]- Answer
> > Because $900\text{ Hz} > f_N = 500\text{ Hz}$, sampling aliases the $900\text{ Hz}$ tone down to $|1000 - 900| = \mathbf{100\text{ Hz}}$. Since $100\text{ Hz}$ lies inside the digital filter's $400\text{ Hz}$ passband, the digital filter passes the false tone untouched. Anti-aliasing must occur in analog hardware before the ADC.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: FFT operation count and frequency resolution
- **Spot it:** Given $f_s$ and block size $N = 2^m$, asking for frequency resolution $\Delta f$, Nyquist frequency $f_N$, sampling time $T_{\text{record}}$, or DFT vs. FFT speedup.
- **3-Minute Steps:**
  1. Compute $f_N = f_s / 2$, $T_{\text{record}} = N / f_s$, and $\Delta f = f_s / N = 1 / T_{\text{record}}$.
  2. Direct DFT complex multiplications $= N^2$; radix-2 FFT $= (N/2)\log_2 N$.
  3. Speedup ratio $= 2N / \log_2 N$.
- **Traps & conventions:** Confusing total butterfly count $(N/2)\log_2 N$ with total additions $N\log_2 N$; forgetting that zero-padding changes plotted bin spacing but not $T_{\text{record}}$.
- **Sanity check:** For $N = 1024$, $\log_2 N = 10$, so FFT uses $5{,}120$ multiplications (about $205\times$ fewer than $1.05 \times 10^6$).

### Pattern 2: Windowing and coherent gain
- **Spot it:** Tone frequency $f_0$ inside a finite capture $(f_s, N)$ asking whether leakage occurs or asking for the corrected peak amplitude after a Hann/Hamming/Blackman window.
- **3-Minute Steps:**
  1. Compute bin index $k = f_0 / \Delta f = f_0 T_{\text{record}}$. Integer $k$ means zero leakage under a rectangular window; fractional $k$ means leakage.
  2. Divide measured windowed peak amplitude by $\text{CG}$ ($0.50$ Hann, $0.54$ Hamming, $0.42$ Blackman).
- **Traps & conventions:** Multiplying by $\text{CG}$ instead of dividing; applying $\text{CG}$ to broadband PSD (which needs the power-sum normalization instead).
- **Sanity check:** A tapered window always reduces raw peak height, so the corrected amplitude must be larger than the raw windowed reading.

### Pattern 3: STFT uncertainty and dyadic wavelet bands / Haar DWT
- **Spot it:** Given $\sigma_t$ asking for minimum $\sigma_\omega$ or $\sigma_f$; or given $f_s$ and $J$-level DWT asking for band edges; or a short 4- or 8-sample vector asking for Haar $A_1, D_1$.
- **3-Minute Steps:**
  1. Uncertainty: $\sigma_{\omega,\min} = 1/(2\sigma_t)$ and $\sigma_{f,\min} = 1/(4\pi\sigma_t)$.
  2. DWT bands: start at $f_N = f_s/2$ and halve repeatedly ($D_j$ spans $[f_N/2^j,\; f_N/2^{j-1}]$, $A_J$ spans $[0,\; f_N/2^J]$).
  3. Orthonormal Haar: pairwise $(a + b)/\sqrt{2}$ for $A_1$ and $(a - b)/\sqrt{2}$ for $D_1$.
- **Traps & conventions:** Forgetting the $1/\sqrt{2}$ normalization in Haar (which breaks Parseval energy conservation); confusing $f_s$ with $f_N = f_s / 2$ at the top of $D_1$.
- **Sanity check:** Sum of squared Haar coefficients $\|A_J\|_2^2 + \sum \|D_j\|_2^2$ must equal $\sum x[n]^2$ exactly.

### Pattern 4: Linear-phase FIR taps and group delay
- **Spot it:** $L$-tap symmetric FIR filter asking for order $M$, group delay $\tau_g$, DC gain, or Hamming-windowed sinc tap values.
- **3-Minute Steps:**
  1. Order $M = L - 1$; group delay $\tau_g = M/2$ samples $= M / (2 f_s)$ seconds.
  2. Ideal taps $h_d[n] = \sin[\hat{\omega}_c(n - M/2)] / [\pi(n - M/2)]$ with $h_d[M/2] = \hat{\omega}_c / \pi$ and $\hat{\omega}_c = 2\pi f_c / f_s$.
  3. Multiply by window $w[n]$ and divide by $\sum h[n]$ for unity DC gain.
- **Traps & conventions:** Setting $\tau_g = L / 2$ instead of $(L - 1)/2$; leaving the calculator in DEG mode when evaluating $\sin[\hat{\omega}_c(n - M/2)]$.
- **Sanity check:** Symmetric taps must satisfy $h[n] = h[M - n]$ and $\sum h[n] = 1$ for a normalized low-pass filter.

### Pattern 5: Bilinear transform IIR design and pre-warping
- **Spot it:** Given analog prototype $H_a(s)$, desired digital cutoff $f_c$, and $f_s$, asking for pre-warped $\Omega_c$, $H(z)$, difference equation, or pole stability.
- **3-Minute Steps:**
  1. Compute $K = \tan(\pi f_c / f_s)$ and $\Omega_c = 2 f_s K$.
  2. Substitute $s = 2 f_s \frac{1 - z^{-1}}{1 + z^{-1}}$ into $H_a(s)$ and clear fractions.
  3. Normalize so the $z^0$ denominator coefficient is $1$, read off the difference equation, and confirm all poles satisfy $|z_p| < 1$.
- **Traps & conventions:** Using $\tan(2\pi f_c / f_s)$ instead of $\tan(\pi f_c / f_s)$ (forgetting the factor of $1/2$ inside $\tan(\hat{\omega}_c/2)$); skipping pre-warping.
- **Sanity check:** For a 1st-order low-pass bilinear Butterworth filter, $H(1) = 1$, $|H(e^{i\hat{\omega}_c})| = 1/\sqrt{2}$, and $H(-1) = 0$.

## Appendix A. Formula sheet

### FFT and practical spectral analysis
| Quantity / Relation | Formula | Notes / Units |
|---|---|---|
| Radix-2 DIT butterfly | $X[k] = E[k] + W_N^k O[k]$, $\; X[k + N/2] = E[k] - W_N^k O[k]$ | $W_N = e^{-i 2\pi / N}$ |
| Radix-2 FFT complexity | $\frac{N}{2}\log_2 N$ complex mults, $N\log_2 N$ complex adds | $N = 2^m$; vs. $N^2$ direct DFT |
| Frequency bin spacing | $\Delta f = \dfrac{f_s}{N} = \dfrac{1}{T_{\text{record}}}$ | Hz/bin; $f_N = f_s / 2$ |
| Hann window | $w[n] = 0.5 - 0.5\cos\!\left(\dfrac{2\pi n}{N - 1}\right)$ | $\text{CG} = 0.50$, $-31.5\text{ dB}$ sidelobe |
| Hamming window | $w[n] = 0.54 - 0.46\cos\!\left(\dfrac{2\pi n}{N - 1}\right)$ | $\text{CG} = 0.54$, $-42.7\text{ dB}$ sidelobe |
| Coherent gain correction | $A_{\text{true}} = \dfrac{A_{\text{measured}}}{\text{CG}}$, $\; \text{CG} = \dfrac{1}{N}\sum_{n=0}^{N-1} w[n]$ | For pure tonal peaks |

### STFT and wavelet transforms
| Quantity / Relation | Formula | Notes / Units |
|---|---|---|
| Continuous STFT | $S_f(\tau, \omega) = \int_{-\infty}^{\infty} f(t)\,w(t - \tau)\,e^{-i\omega t}\,dt$ | Spectrogram $= |S_f|^2$ |
| Heisenberg-Gabor bound | $\sigma_t\,\sigma_\omega \ge \dfrac{1}{2}$ $\;\Longleftrightarrow\;$ $\sigma_t\,\sigma_f \ge \dfrac{1}{4\pi}$ | Equality for Gaussian window |
| Continuous Wavelet Transform | $W_f(a, b) = \dfrac{1}{\sqrt{a}}\int_{-\infty}^{\infty} f(t)\,\overline{\psi\!\left(\dfrac{t - b}{a}\right)}\,dt$ | Scale $a > 0$; $f_a \approx f_c / (a \Delta t)$ |
| Admissibility condition | $C_\psi = \int_{-\infty}^{\infty} \dfrac{|\hat{\psi}(\omega)|^2}{|\omega|}\,d\omega < \infty$ | Implies $\int \psi(t)\,dt = 0$ |
| QMF high-pass relation | $g[k] = (-1)^k h[L - 1 - k]$ | Mallat DWT cost: $O(N)$ |
| Orthonormal Haar DWT | $a_1[k] = \dfrac{x[2k] + x[2k+1]}{\sqrt{2}}$, $\; d_1[k] = \dfrac{x[2k] - x[2k+1]}{\sqrt{2}}$ | Preserves $\ell^2$ energy |
| Donoho-Johnstone threshold | $\lambda = \sigma\sqrt{2\ln N}$; $\; \eta_S(d, \lambda) = \operatorname{sgn}(d)\max(|d|-\lambda, 0)$ | Soft thresholding on details |

### Digital signal filtering (FIR and IIR)
| Quantity / Relation | Formula | Notes / Units |
|---|---|---|
| LTI transfer function | $H(z) = \dfrac{\sum_{k=0}^{M} b_k z^{-k}}{1 + \sum_{k=1}^{N} a_k z^{-k}}$ | Frequency response at $z = e^{i\hat{\omega}}$ |
| Group delay | $\tau_g(\hat{\omega}) = -\dfrac{d\phi(\hat{\omega})}{d\hat{\omega}}$ | Constant $\tau_g = M/2$ for symmetric FIR |
| Windowed-sinc FIR kernel | $h[n] = w[n]\,\dfrac{\sin[\hat{\omega}_c(n - M/2)]}{\pi(n - M/2)}$, $\; h_d[M/2] = \dfrac{\hat{\omega}_c}{\pi}$ | $\hat{\omega}_c = 2\pi f_c / f_s$ |
| Bilinear transform | $s = \dfrac{2}{T_s}\dfrac{1 - z^{-1}}{1 + z^{-1}} = 2 f_s \dfrac{z - 1}{z + 1}$ | Maps $\operatorname{Re}(s) < 0 \to |z| < 1$ |
| Frequency pre-warping | $\Omega_c = \dfrac{2}{T_s}\tan\!\left(\dfrac{\hat{\omega}_c}{2}\right) = 2 f_s \tan\!\left(\dfrac{\pi f_c}{f_s}\right)$ | Exact cutoff placement |
| 1st-order digital Butterworth | $H(z) = \dfrac{K(1 + z^{-1})}{(1 + K) + (K - 1)z^{-1}}$, $\; K = \tan\!\left(\dfrac{\pi f_c}{f_s}\right)$ | Pole $z_p = (1 - K)/(1 + K)$ |

## Appendix B. Board traps

1. **Believing zero-padding improves two-tone frequency resolution:** Zero-padding shrinks plotted bin spacing $\Delta f_{\text{zp}}$ and lowers scalloping error, yet true frequency resolution remains fixed by the physical capture duration $T_{\text{record}} = N / f_s$.
2. **Forgetting coherent gain correction on windowed FFT peaks:** A Hann window halves the raw spectral peak of a pure sinusoid ($\text{CG} = 0.5$). Report $A_{\text{true}} = A_{\text{raw}} / \text{CG}$, never the uncorrected peak.
3. **Confusing the FFT multiplication count with total operations:** Radix-2 FFT requires $(N/2)\log_2 N$ complex multiplications and $N\log_2 N$ complex additions. Mixing the two misses by a factor of $2$.
4. **Assuming digital filtering can remove aliasing:** Once a signal above $f_N = f_s / 2$ is digitized, it folds into $[0, f_N]$ permanently. Anti-aliasing low-pass filtering must happen in analog circuitry before the ADC.
5. **Treating wavelet scale $a$ as directly proportional to frequency:** Scale $a$ is **inversely** proportional to frequency ($f_a \propto 1/a$). Large scales represent low frequencies; small scales represent high frequencies.
6. **Omitting the $1/\sqrt{2}$ factor in Haar DWT:** Using simple averages $(a+b)/2$ and differences $(a-b)/2$ works for visualization, but breaks orthonormality and Parseval energy conservation.
7. **Using the top-level DWT band $[f_s/2, f_s]$ instead of $[f_N/2, f_N]$:** The highest unique frequency in a real sampled signal is $f_N = f_s/2$, so Level-1 detail $D_1$ spans $[f_s/4,\; f_s/2]$.
8. **Confusing FIR tap count $L$ with filter order $M$:** A 5-tap filter has order $M = L - 1 = 4$ and group delay $\tau_g = M/2 = 2$ samples (not $2.5$ samples).
9. **Using degree mode in windowed-sinc or bilinear calculations:** Both $\hat{\omega}_c = 2\pi f_c / f_s$ and $\tan(\pi f_c / f_s)$ use **radians**. Leaving a calculator in DEG mode ruins every tap and pre-warped cutoff.
10. **Dropping the factor of $1/2$ in bilinear pre-warping:** Pre-warping uses $\tan(\hat{\omega}_c / 2) = \tan(\pi f_c / f_s)$, not $\tan(2\pi f_c / f_s)$.
11. **Assuming IIR filters have linear phase:** Causal IIR filters always exhibit nonlinear phase distortion near their cutoff frequency. Use symmetric FIR filters (real-time) or forward-backward `filtfilt` (offline) when pulse shape must be preserved.
12. **Forgetting the imaginary-unit convention split ($i$ vs. $j$):** Mathematics and physics texts write $i = \sqrt{-1}$, whereas electrical engineering and DSP texts (Oppenheim & Schafer, Proakis & Manolakis) write $j = \sqrt{-1}$. Both obey identical complex algebra.

## Appendix C. Source index

### Authoritative engineering references
| Source | Chapters / Sections | Pack section |
|---|---|---|
| Oppenheim & Schafer, *Discrete-Time Signal Processing* (3rd ed., 2010) | Ch. 2 (LTI systems), Ch. 5 (phase & group delay), Ch. 7 (FIR windowing & IIR bilinear transform), Ch. 9 (radix-2 DIT/DIF FFT), Ch. 10 (spectral windowing & leakage) | Sections 1, 2, 5, 6 (Worked Examples 1, 2, 5, 6) |
| Proakis & Manolakis, *Digital Signal Processing* (4th ed., 2007) | Ch. 6 & 7 (DFT properties, zero-padding), Ch. 8 (FFT butterflies & bit reversal), Ch. 10 (FIR/IIR filter design) | Sections 1, 2, 5, 6 |
| Mallat, *A Wavelet Tour of Signal Processing* (3rd ed., 2009) | Ch. 2 (Heisenberg uncertainty, Theorem 2.6), Ch. 4 (STFT & CWT admissibility), Ch. 7 (MRA & Mallat filter banks), Ch. 11 (wavelet thresholding) | Sections 3, 4 (Worked Examples 3, 4) |
| Strang & Nguyen, *Wavelets and Filter Banks* (1996) | Ch. 1 (Haar filter bank & QMF), Ch. 4 (two-scale dilation & orthogonality), Ch. 6 (Daubechies/Symlet/Coiflet properties) | Section 4 (Worked Example 4) |
| Randall, *Vibration-based Condition Monitoring* (2011) | Ch. 2 (sampling, anti-aliasing, windowing, Welch PSD), Ch. 3 & 5 (bearing fault envelope analysis, time-frequency diagnostics) | Sections 2, 3, 6.3 (Worked Example 2) |

### Figure inventory (`Images/`)
| Figure file | Pack section | Basis / description |
|---|---|---|
| `advmath-wavelets-01-radix2-butterfly-complexity.webp` | Section 1.2 | 8-point Radix-2 DIT FFT signal-flow graph with bit-reversed inputs and log-log complexity comparison ($N^2$ vs. $(N/2)\log_2 N$) |
| `advmath-wavelets-02-windows-leakage.webp` | Section 2.2 | Time-domain shapes and normalized log-magnitude spectra (dB) of Rectangular, Hann, Hamming, and Blackman windows ($N = 64$) |
| `advmath-wavelets-03-time-frequency-tiling.webp` | Section 3.2 | Constant-area time-frequency tiling diagram comparing fixed STFT tiles against dyadic multiresolution wavelet tiles |
| `advmath-wavelets-04-wavelet-families-mra.webp` | Section 4.2 | Haar, Mexican Hat, and real Morlet mother wavelets alongside a 3-level Mallat pyramidal DWT filter-bank tree |
| `advmath-wavelets-05-fir-window-design.webp` | Section 5.2 | 21-tap ($M = 20$) linear-phase FIR impulse response and dB magnitude response comparing rectangular vs. Hamming windows ($f_c = 200\text{ Hz}$, $f_s = 1000\text{ Hz}$) |
| `advmath-wavelets-06-iir-bilinear-warping.webp` | Section 6.3 | Bilinear frequency warping curve $\hat{\omega} = 2\arctan(\Omega T_s / 2)$ and pre-warped 1st- and 2nd-order digital Butterworth responses ($f_c = 100\text{ Hz}$, $f_s = 1000\text{ Hz}$) |

[^ij-conv]: Electrical engineering and DSP textbooks (such as Oppenheim & Schafer and Proakis & Manolakis) denote $\sqrt{-1}$ by $j$ to avoid confusion with electrical current $i(t)$. This pack keeps $i$ to maintain continuous notation with [[Fourier analysis, PDEs & numerical methods]] and [[Advanced math- matrices, vectors & complex numbers|Advanced math: matrices, vectors & complex numbers]].

[^hann-name]: Named after Austrian meteorologist Julius von Hann, the raised-cosine window is properly called the **Hann** window; older signal-processing literature often calls it the "Hanning" window by analogy with Richard Hamming's window.

[^cwt-freq]: Because a wavelet is band-pass rather than a single pure sinusoid, scale $a$ does not map to a single exact frequency. The pseudo-frequency $f_a = f_c / (a\,\Delta t)$ uses the frequency $f_c$ where $|\hat{\psi}(\omega)|$ peaks as a practical engineering conversion for scalograms.
