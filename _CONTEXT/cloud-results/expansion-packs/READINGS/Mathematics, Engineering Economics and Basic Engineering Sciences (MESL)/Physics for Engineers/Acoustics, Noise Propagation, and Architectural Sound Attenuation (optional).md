---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Acoustics, Noise Propagation, and Architectural Sound Attenuation (optional)"
subtopic:
  - "Acoustic Impedance, Levels, and Frequency Weighting"
  - "Outdoor Noise Propagation and Acoustic Barriers"
  - "Indoor Sound Fields and Room Constant"
  - "Reverberation Time and Sound Absorption"
  - "Architectural Sound Transmission Loss and Noise Reduction"
concepts:
  - "Specific acoustic impedance and normal-incidence boundary reflection"
  - "Sound power level (Lw), sound pressure level (Lp), and decibel arithmetic"
  - "Octave bands, A-weighting (dBA), and occupational noise dose"
  - "ISO 9613-2 outdoor sound propagation and Maekawa barrier diffraction"
  - "Direct and reverberant indoor fields, room constant, and critical distance"
  - "Sabine and Norris-Eyring reverberation time (T60) and NRC"
  - "Single-leaf Mass Law, coincidence frequency, double-leaf walls, and STC"
  - "Composite partition transmission loss and room-to-room noise reduction"
board-subject: MESL
status: unread
sources:
  - "Kinsler, Frey, Coppens & Sanders, Fundamentals of Acoustics (4th ed., Wiley, 2000), Ch. 5, 6, 12"
  - "Bies, Hansen & Howard, Engineering Noise Control: Theory and Practice (5th ed., CRC Press, 2018), Ch. 1, 2, 5, 6, 7"
  - "Beranek & Ver, Noise and Vibration Control Engineering (2nd ed., Wiley, 2006), Ch. 5, 7, 11"
  - "Egan, Architectural Acoustics (J. Ross Publishing, 2007), Ch. 1, 2, 4"
  - "ISO 9613-2:1996 Acoustics - Attenuation of sound during propagation outdoors - Part 2"
  - "ISO 3382-2:2008 Acoustics - Measurement of room acoustic parameters - Part 2"
  - "ASTM E90 / E413 Sound Transmission Loss and Sound Transmission Class (STC)"
  - "Philippine DOLE Occupational Safety and Health Standards (OSHS), Rule 1074.02 (Table 8b) and NPCC Memorandum Circular No. 002 (1980)"
tags:
  - physics-for-engineers
  - acoustics
  - noise-propagation
  - architectural-acoustics
  - sound-attenuation
  - reverberation
  - optional-topic
  - reading-pack
needs:
  - "[[Oscillations, Mechanical Waves, and Sound]]"
---

# Acoustics, Noise Propagation, and Architectural Sound Attenuation (optional)

> [!abstract] Overview
> - **Section 1** extends the longitudinal sound wave mechanics of [[Oscillations, Mechanical Waves, and Sound]] into engineering acoustics: specific acoustic impedance $Z_0 = \rho c$, normal-incidence boundary reflection, sound power vs. sound pressure levels ($L_W$ and $L_p$), decibel addition and background-noise correction, octave-band A-weighting ($\text{dBA}$), and Philippine occupational/environmental noise limits (Worked Examples 1 and 2).
> - **Section 2** models outdoor noise propagation under ISO 9613-2: spherical vs. cylindrical spreading, source directivity $Q$, atmospheric absorption, ground effects, and acoustic barrier diffraction via Maekawa's Fresnel-number method (Worked Examples 3 and 4).
> - **Section 3** analyzes indoor sound fields inside mechanical rooms and halls: surface absorption coefficients, total room absorption $A$ (metric sabins), Noise Reduction Coefficient (NRC), room constant $R$, the combined direct-plus-reverberant SPL equation, and critical distance $r_c$ (Worked Example 5).
> - **Section 4** develops reverberation time ($T_{60}$) from energy decay, contrasting Sabine's live-room formula against Norris-Eyring's dead-room formula, adding high-frequency air absorption ($4mV$), and sizing acoustic panels to hit speech or music targets (Worked Example 6).
> - **Section 5** covers architectural sound insulation through walls and partitions: Sound Transmission Loss ($TL$), single-leaf normal and field-incidence Mass Law, the four frequency regions (stiffness, resonance, mass, coincidence dip), double-leaf decoupling, Sound Transmission Class (STC), composite walls with doors or windows, and room-to-room Noise Reduction $NR$ (Worked Examples 7 and 8).
> - **Section 6 and Guides** supply six folded self-checks, a 3-minute Board-Exam Solving Guide, a grouped formula sheet (Appendix A), twelve engineering and board traps (Appendix B), and an authoritative source index with figure specifications (Appendix C).

**Sources.** L. E. Kinsler, A. R. Frey, A. B. Coppens, and J. V. Sanders, *Fundamentals of Acoustics* (4th ed., Wiley, 2000), cited as *(Kinsler & Frey Ch. n)*; D. A. Bies, C. H. Hansen, and C. Q. Howard, *Engineering Noise Control: Theory and Practice* (5th ed., CRC Press, 2018), cited as *(Bies & Hansen Ch. n)*; L. L. Beranek and I. L. Ver, *Noise and Vibration Control Engineering* (2nd ed., Wiley, 2006), cited as *(Beranek & Ver Ch. n)*; M. D. Egan, *Architectural Acoustics* (J. Ross Publishing, 2007), cited as *(Egan Ch. n)*; *ISO 9613-2:1996* and *ISO 3382-2:2008*; *ASTM E90 / E413*; and Philippine *DOLE OSHS Rule 1074.02 (Table 8b)* and *NPCC Memorandum Circular No. 002 (1980)*.

**How to read this pack.** This is an optional applied-physics continuation of Section 5 of [[Oscillations, Mechanical Waves, and Sound]]. Sections 1 and 2 establish acoustic impedance, decibel level accounting, and outdoor noise prediction for plant equipment and highway barriers. Sections 3 and 4 move indoors to separate direct sound from reverberant buildup and control room decay time. Section 5 explains how walls, windows, and composite partitions block sound between spaces. Worked examples sit directly beneath the governing equations, followed by self-checks and the 3-minute solving guide.

**Assumed background.** Longitudinal pressure waves, speed of sound $c$ (denoted $v$ in introductory mechanics), sound intensity $I = P_{\text{avg}}/(4\pi r^2) = \Delta p_{\max}^2/(2\rho c)$, and the basic decibel scale from [[Oscillations, Mechanical Waves, and Sound]]; unit conversions from [[Units, Dimensions, Conversions, and Measurement]]; and common/natural logarithms from [[Logarithms, Exponents, Binomial Theorem, and Number Theory]].

---

## 1. Acoustic impedance and sound levels

### 1.1 Specific acoustic impedance and boundary reflection

In [[Oscillations, Mechanical Waves, and Sound]], we showed that a plane harmonic sound wave carries pressure amplitude $\Delta p_{\max} = \rho c \omega s_{\max}$, where $\omega s_{\max} = u_{\max}$ is the peak longitudinal particle velocity. Rearranging that relation reveals a material property that controls how strongly a medium resists being set into acoustic motion: the ratio of acoustic pressure to particle velocity equals $\rho c$ *(Kinsler & Frey Ch. 5)*.

> [!info] Specific acoustic impedance ($Z_0$)
> **Characteristic specific acoustic impedance** $Z_0$ of a fluid or elastic medium is the ratio of acoustic pressure fluctuation $p$ to particle velocity $u$ in a progressive plane wave.
>
> Formula: $Z_0 = \dfrac{p}{u} = \rho c$
>
> Units: $\text{Pa}\cdot\text{s/m} = \text{kg/(m}^2\cdot\text{s)} = \text{rayl}$ (MKS rayl)
>
> Example: dry air at $20^\circ\text{C}$ ($\rho = 1.21\ \text{kg/m}^3$, $c = 343\ \text{m/s}$) has $Z_0 = 415\ \text{Pa}\cdot\text{s/m}$; water has $Z_0 \approx 1.48 \times 10^6\ \text{Pa}\cdot\text{s/m}$.
>
> *(Kinsler & Frey Ch. 5; Bies & Hansen Ch. 1)*

When a plane sound wave strikes a flat boundary between medium 1 ($Z_1$) and medium 2 ($Z_2$) at normal incidence, both acoustic pressure and normal particle velocity must remain continuous across the interface. Satisfying both continuity conditions fixes the fraction of incident acoustic intensity reflected ($R_I$) and transmitted ($T_I$) *(Kinsler & Frey Ch. 6)*:

$$R_I = \left(\frac{Z_2 - Z_1}{Z_2 + Z_1}\right)^2, \qquad T_I = 1 - R_I = \frac{4 Z_1 Z_2}{(Z_1 + Z_2)^2}$$

Because solid building materials have densities thousands of times higher than air and wave speeds roughly ten times faster, their acoustic impedance exceeds that of air by four orders of magnitude ($Z_{\text{concrete}}/Z_{\text{air}} \approx 1.9 \times 10^4$). Consequently, over $99.9\%$ of airborne sound energy bounces off a heavy concrete wall at the first interface. Real walls transmit more sound than this single-interface model predicts because a finite-thickness slab also flexes as a whole under oscillating pressure, a mechanism analyzed in Section 5.

> [!tip] Quick fact
> - At standard room conditions ($20^\circ\text{C}$, $101.325\ \text{kPa}$), dry air has $\rho c = 415\ \text{Pa}\cdot\text{s/m}$ (often rounded to $400\ \text{Pa}\cdot\text{s/m}$ in quick architectural estimates, since $p_{\text{ref}}^2/(\rho c) = (20\times 10^{-6})^2 / 400 = 10^{-12}\ \text{W/m}^2$ exactly) *(Bies & Hansen Ch. 1)*.
> - Impedance mismatch works identically in both directions: swapping $Z_1$ and $Z_2$ leaves both $R_I$ and $T_I$ unchanged *(Kinsler & Frey Ch. 6)*.

### 1.2 Sound power level ($L_W$) vs. sound pressure level ($L_p$)

A mechanical engineer selecting a cooling fan or diesel generator must separate **what the machine emits** from **what a listener hears at a given spot**. A machine's acoustic output is an intrinsic source property called **sound power** ($W$, in watts), analogous to a heater's wattage. The resulting **sound pressure** ($p_{\text{rms}}$, in pascals) at a worker's ear depends on distance, room reflections, and barriers, just as room temperature depends on insulation and distance from the heater *(Bies & Hansen Ch. 1)*.

> [!info] Sound power level ($L_W$) and sound pressure level ($L_p$)
> **Sound power level** $L_W$ rates total acoustic power $W$ radiated by a source relative to $W_0 = 10^{-12}\ \text{W}$. **Sound pressure level** $L_p$ (SPL) rates root-mean-square acoustic pressure $p_{\text{rms}}$ relative to the human hearing threshold $p_0 = 20\ \mu\text{Pa} = 2.0 \times 10^{-5}\ \text{Pa}$.
>
> Formula: $L_W = 10\log_{10}\!\left(\dfrac{W}{W_0}\right), \qquad L_p = 10\log_{10}\!\left(\dfrac{p_{\text{rms}}^2}{p_0^2}\right) = 20\log_{10}\!\left(\dfrac{p_{\text{rms}}}{p_0}\right)$
>
> Units: $L_W$ and $L_p$ in $\text{dB}$ (dimensionless); $W$ in $\text{W}$; $p_{\text{rms}}$ in $\text{Pa}$
>
> Example: a chiller radiating $W = 0.010\ \text{W}$ has $L_W = 10\log_{10}(10^{-2}/10^{-12}) = 100\ \text{dB}$; a room pressure of $p_{\text{rms}} = 0.20\ \text{Pa}$ gives $L_p = 20\log_{10}(0.20 / 2\times 10^{-5}) = 80\ \text{dB}$.
>
> *(Bies & Hansen Ch. 1; Beranek & Ver Ch. 1)*

Notice the factor of $20$ in $L_p$ vs. $10$ in $L_W$ and $L_I$: acoustic intensity scales as pressure squared ($I = p_{\text{rms}}^2/(\rho c)$), so $\log_{10}(p_{\text{rms}}^2/p_0^2) = 2\log_{10}(p_{\text{rms}}/p_0)$. In a free progressive wave at standard air conditions ($\rho c \approx 400\text{–}415\ \text{rayl}$), $L_p$ and sound intensity level $L_I = 10\log_{10}(I/10^{-12})$ are numerically equal within $0.16\ \text{dB}$ *(Kinsler & Frey Ch. 5)*.

Because decibels are logarithmic, uncorrelated sources combine by summing mean-square pressures (or intensities) rather than adding dB values directly. Likewise, isolating a single machine's noise in a running plant requires subtracting the background energy *(Bies & Hansen Ch. 1)*:

$$L_{p,\text{total}} = 10\log_{10}\!\left(\sum_{i=1}^{N} 10^{L_{p,i}/10}\right), \qquad L_{p,\text{source}} = 10\log_{10}\!\left(10^{L_{p,\text{total}}/10} - 10^{L_{p,\text{bg}}/10}\right)$$

Field acoustic measurements use a practical threshold for background interference: if $L_{p,\text{total}} - L_{p,\text{bg}} \ge 10\ \text{dB}$, the background contributes less than $0.4\ \text{dB}$ and is ignored. If the difference lies between $3\ \text{dB}$ and $10\ \text{dB}$, apply the subtraction formula above. If the difference is under $3\ \text{dB}$, the background is louder than the machine itself and the reading is unreliable *(Bies & Hansen Ch. 1; Egan Ch. 1)*.

### 1.3 Octave bands and A-weighting ($\text{dBA}$)

Engineering noise control cannot treat a $63\ \text{Hz}$ transformer hum and a $4000\ \text{Hz}$ compressed-air hiss identically: low-frequency sound bends around barriers easily and passes through thin walls, whereas high-frequency sound is strongly absorbed by air and porous panels. Acoustic spectra are therefore divided into **octave bands**, where each band's upper cutoff frequency is twice its lower cutoff ($f_u = 2 f_l$) and its center frequency is the geometric mean $f_c = \sqrt{f_l f_u}$. Standard engineering octave center frequencies are $63, 125, 250, 500, 1000, 2000, 4000,$ and $8000\ \text{Hz}$ *(Bies & Hansen Ch. 1)*.

Human hearing is far less sensitive below $500\ \text{Hz}$ than between $1000\ \text{Hz}$ and $4000\ \text{Hz}$. Sound level meters apply **A-weighting** (IEC 61672) to match the ear's loudness response at moderate levels; the weighted reading is reported in **$\text{dBA}$** (or $\text{dB(A)}$). **C-weighting** ($\text{dBC}$) stays nearly flat down to $31.5\ \text{Hz}$ and is used for peak impulsive noise and low-frequency machinery rumble, while **Z-weighting** ($\text{dBZ}$) is unweighted flat response *(Bies & Hansen Ch. 2)*.

| Octave Center $f_c$ (Hz) | 63 | 125 | 250 | 500 | 1000 | 2000 | 4000 | 8000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **A-weighting (dB)** | $-26.2$ | $-16.1$ | $-8.6$ | $-3.2$ | $0.0$ | $+1.2$ | $+1.0$ | $-1.1$ |
| **C-weighting (dB)** | $-0.8$ | $-0.2$ | $0.0$ | $0.0$ | $0.0$ | $-0.2$ | $-0.8$ | $-3.0$ |

![[acoustics-01-impedance-and-a-weighting.webp|560]]
*Acoustic impedance boundary reflection and IEC 61672 frequency-weighting curves. Panel (a) shows normal-incidence intensity reflection and transmission vs. impedance ratio $Z_2/Z_1$. Panel (b) compares A-, C-, and Z-weighting across standard octave bands. Basis: Kinsler & Frey Ch. 6; IEC 61672-1.*

In Philippine industrial plants, occupational noise exposure is governed by **DOLE Occupational Safety and Health Standards (OSHS), Rule 1074.02, Table 8b**, which sets an 8-hour permissible exposure limit (PEL) of **$90\ \text{dBA}$** with a **$5\ \text{dB}$ exchange rate** (every $+5\ \text{dB}$ halves the allowable daily duration) and a ceiling of $140\ \text{dB}$ peak for impulsive noise *(DOLE OSHS Rule 1074.02, p. 249)*.[^dole-vs-niosh]

| Sound Level (dBA, slow) | 90 | 92 | 95 | 97 | 100 | 102 | 105 | 110 | 115 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Permissible Duration $T_i$ (h/day)** | 8 | 6 | 4 | 3 | 2 | 1.5 | 1 | 0.5 | 0.25 |

When a worker moves between zones of different noise levels during a shift, compliance is checked by the cumulative **noise dose fraction** $D$:

$$D = \sum_{i} \frac{C_i}{T_i} \le 1.0 \quad (\text{or } 100\%)$$

where $C_i$ is actual exposure time at level $L_i$ and $T_i$ is the permissible time at that level. At property boundaries outdoors, **NPCC Memorandum Circular No. 002 (1980)** sets maximum allowable environmental noise levels by land-use class (for example, Class A residential daytime $55\ \text{dBA}$ / nighttime $45\ \text{dBA}$; Class C light industrial daytime $70\ \text{dBA}$ / nighttime $60\ \text{dBA}$; Class D heavy industrial daytime $75\ \text{dBA}$ / nighttime $65\ \text{dBA}$) *(NPCC MC 002)*.

> [!tip] Quick fact
> - Under Philippine DOLE OSHS Rule 1074.02 (Table 8b), the 8-hour occupational limit is **$90\ \text{dBA}$** and halving exposure time allows $+5\ \text{dB}$ ($95\ \text{dBA}$ for $4\ \text{h}$, $100\ \text{dBA}$ for $2\ \text{h}$, $105\ \text{dBA}$ for $1\ \text{h}$) *(DOLE OSHS Rule 1074.02, p. 249)*.
> - Combining two equal uncorrelated levels always adds $+3.01\ \text{dB}$; if two levels differ by $10\ \text{dB}$ or more, the louder source dominates and the sum adds less than $0.4\ \text{dB}$ *(Bies & Hansen Ch. 1)*.

> [!example] Worked Example 1. Boundary impedance mismatch and background-noise correction
> (a) A plane sound wave in dry air at $20^\circ\text{C}$ ($\rho_1 = 1.21\ \text{kg/m}^3$, $c_1 = 343\ \text{m/s}$) strikes a semi-infinite solid concrete wall ($\rho_2 = 2300\ \text{kg/m}^3$, $c_2 = 3400\ \text{m/s}$) at normal incidence. Find the specific acoustic impedances $Z_1$ and $Z_2$, the reflected and transmitted intensity fractions $R_I$ and $T_I$, and the single-interface transmission loss. (b) Two independent pumps produce $84.0\ \text{dB}$ and $81.0\ \text{dB}$ at an operator station; find their combined level. (c) A sound level meter reads $78.5\ \text{dB}$ with a chiller running and $72.5\ \text{dB}$ with the chiller shut off; find the chiller's standalone SPL.
>
> **Basis.** Normal-incidence boundary equations from *Kinsler & Frey Ch. 6*; incoherent decibel addition/subtraction from *Bies & Hansen Ch. 1*.
>
> **Step 1: Specific acoustic impedances**
> $$Z_1 = \rho_1 c_1 = (1.21\ \text{kg/m}^3)(343\ \text{m/s}) = 415.0\ \text{Pa}\cdot\text{s/m}$$
> $$Z_2 = \rho_2 c_2 = (2300\ \text{kg/m}^3)(3400\ \text{m/s}) = 7.820 \times 10^6\ \text{Pa}\cdot\text{s/m}$$
>
> **Step 2: Intensity reflection, transmission, and interface loss**
> $$R_I = \left(\frac{7.820 \times 10^6 - 415.0}{7.820 \times 10^6 + 415.0}\right)^2 = 0.999788 \quad (99.98\%)$$
> $$T_I = 1 - R_I = 2.123 \times 10^{-4} \quad (0.0212\%)$$
> $$TL_{\text{interface}} = 10\log_{10}\!\left(\frac{1}{2.123 \times 10^{-4}}\right) = 36.73\ \text{dB}$$
>
> **Step 3: Combined level of two pumps**
> $$L_{p,\text{comb}} = 10\log_{10}\!\left(10^{84.0/10} + 10^{81.0/10}\right) = 10\log_{10}(2.512 \times 10^8 + 1.259 \times 10^8) = 85.76\ \text{dB}$$
>
> **Step 4: Background-noise subtraction for the chiller**
> $$\Delta L = 78.5 - 72.5 = 6.0\ \text{dB} \quad (\text{valid range: } 3\ \text{dB} \le \Delta L < 10\ \text{dB})$$
> $$L_{p,\text{chiller}} = 10\log_{10}\!\left(10^{78.5/10} - 10^{72.5/10}\right) = 10\log_{10}(7.079 \times 10^7 - 1.778 \times 10^7) = 77.24\ \text{dB}$$
>
> > [!success] Answer
> > (a) $Z_1 = 415\ \text{Pa}\cdot\text{s/m}$, $Z_2 = 7.82 \times 10^6\ \text{Pa}\cdot\text{s/m}$, $R_I = 99.98\%$, $T_I = 0.0212\%$, $TL_{\text{interface}} = 36.7\ \text{dB}$. (b) $L_{p,\text{comb}} = 85.8\ \text{dB}$. (c) $L_{p,\text{chiller}} = 77.2\ \text{dB}$ (a $-1.26\ \text{dB}$ background correction).

> [!example] Worked Example 2. Octave-band A-weighting and DOLE OSHS daily noise dose
> (a) An industrial compressor room has the unweighted octave-band SPLs listed below. Compute the overall unweighted level $L_Z$ and the overall A-weighted level $L_A$. (b) During an 8-hour shift, a technician spends $2.0\ \text{h}$ at $95\ \text{dBA}$, $3.0\ \text{h}$ at $92\ \text{dBA}$, $0.5\ \text{h}$ at $100\ \text{dBA}$, and $2.5\ \text{h}$ in an $80\ \text{dBA}$ control room. Check compliance under Philippine DOLE OSHS Rule 1074.02 (Table 8b).
>
> | Octave Band (Hz) | 63 | 125 | 250 | 500 | 1000 | 2000 | 4000 | 8000 |
> |---|---:|---:|---:|---:|---:|---:|---:|---:|
> | Unweighted $L_p$ (dB) | 86.0 | 88.0 | 89.0 | 90.0 | 91.0 | 87.0 | 82.0 | 75.0 |
>
> **Basis.** IEC 61672 A-weighting corrections from Section 1.3; DOLE OSHS Rule 1074.02 Table 8b ($T = 4\ \text{h}$ at $95\ \text{dBA}$, $6\ \text{h}$ at $92\ \text{dBA}$, $2\ \text{h}$ at $100\ \text{dBA}$; exposures below $90\ \text{dBA}$ do not enter Table 8b).
>
> **Step 1: Apply A-weighting to each octave band**
> $$L_{pA,63} = 86.0 - 26.2 = 59.8\ \text{dBA}, \quad L_{pA,125} = 88.0 - 16.1 = 71.9\ \text{dBA}$$
> $$L_{pA,250} = 89.0 - 8.6 = 80.4\ \text{dBA}, \quad L_{pA,500} = 90.0 - 3.2 = 86.8\ \text{dBA}$$
> $$L_{pA,1000} = 91.0 + 0.0 = 91.0\ \text{dBA}, \quad L_{pA,2000} = 87.0 + 1.2 = 88.2\ \text{dBA}$$
> $$L_{pA,4000} = 82.0 + 1.0 = 83.0\ \text{dBA}, \quad L_{pA,8000} = 75.0 - 1.1 = 73.9\ \text{dBA}$$
>
> **Step 2: Sum energies across all eight bands**
> $$L_Z = 10\log_{10}\!\left(10^{8.6}+10^{8.8}+10^{8.9}+10^{9.0}+10^{9.1}+10^{8.7}+10^{8.2}+10^{7.5}\right) = 96.79\ \text{dB}$$
> $$L_A = 10\log_{10}\!\left(10^{5.98}+10^{7.19}+10^{8.04}+10^{8.68}+10^{9.10}+10^{8.82}+10^{8.30}+10^{7.39}\right) = 94.39\ \text{dBA}$$
>
> **Step 3: Compute DOLE OSHS daily noise dose**
> $$D = \frac{2.0\ \text{h}}{4.0\ \text{h}} + \frac{3.0\ \text{h}}{6.0\ \text{h}} + \frac{0.5\ \text{h}}{2.0\ \text{h}} = 0.50 + 0.50 + 0.25 = 1.25 \quad (125\%)$$
>
> > [!success] Answer
> > (a) $L_Z = 96.8\ \text{dB}$ unweighted; $L_A = 94.4\ \text{dBA}$ A-weighted. (b) $D = 1.25$ ($125\% > 100\%$), which **exceeds** the DOLE OSHS Rule 1074.02 limit; engineering controls, administrative rotation, or hearing protection are mandatory.

---

## 2. Outdoor noise propagation and barriers (ISO 9613-2)

### 2.1 Point vs. line sources and directivity ($Q$)

Outdoors in free space, a compact noise source (a rooftop chiller, generator exhaust, or cooling tower whose largest dimension is small compared with distance $d$) radiates spherical wavefronts. In [[Oscillations, Mechanical Waves, and Sound]], we established the inverse-square law $I = W/(4\pi d^2)$, which drops $L_p$ by **$6.02\ \text{dB}$ per doubling of distance**.

When a machine sits on a hard reflecting surface (a concrete pad or beside a rigid building wall), acoustic energy cannot travel into the solid surface; instead, it concentrates into a smaller solid angle. We quantify this directional concentration with the **directivity factor** $Q$ and **directivity index** $DI = 10\log_{10} Q$ *(Bies & Hansen Ch. 5; Egan Ch. 1)*:

- **Full sphere (free space, away from surfaces):** $Q = 1$, $DI = 0\ \text{dB}$.
- **Hemisphere (on a hard flat ground or floor):** $Q = 2$, $DI = +3.01\ \text{dB}$.
- **Quarter-sphere (junction of floor and one hard wall):** $Q = 4$, $DI = +6.02\ \text{dB}$.
- **Eighth-sphere (trihedral corner of floor and two walls):** $Q = 8$, $DI = +9.03\ \text{dB}$.

By contrast, an extended continuous source such as a busy highway or a long steam pipeline radiates **cylindrical** wavefronts of area $2\pi d L$ (at distances $d \ll L/\pi$). Intensity then falls as $1/d$ rather than $1/d^2$, so a line source loses only **$3.01\ \text{dB}$ per doubling of distance**:

$$\Delta L_{p,\text{point}} = 20\log_{10}\!\left(\frac{d_1}{d_2}\right), \qquad \Delta L_{p,\text{line}} = 10\log_{10}\!\left(\frac{d_1}{d_2}\right)$$

### 2.2 The ISO 9613-2 outdoor attenuation budget

Real outdoor propagation loses more energy than geometrical spreading alone because air molecules absorb high-frequency vibrations, soft soil interferes with ground-reflected rays, and solid walls or terrain block line of sight. **ISO 9613-2:1996** organizes outdoor downwind sound pressure prediction into an additive decibel budget per octave band *(ISO 9613-2; Bies & Hansen Ch. 5)*:

$$L_p(d) = L_W + D_c - A, \qquad A = A_{\text{div}} + A_{\text{atm}} + A_{\text{gr}} + A_{\text{bar}} + A_{\text{misc}}$$

where $D_c = DI$ (or $D_I + D_\Omega$) is the directivity correction and the attenuation terms (all in $\text{dB}$) are:

1. **Geometrical divergence ($A_{\text{div}}$):** spherical spreading from a point source at distance $d$ (in meters, $d_0 = 1\ \text{m}$), where $10\log_{10}(4\pi) = 10.992 \approx 11\ \text{dB}$:
   $$A_{\text{div}} = 20\log_{10}\!\left(\frac{d}{1\ \text{m}}\right) + 11\ \text{dB}$$
2. **Atmospheric absorption ($A_{\text{atm}}$):** viscous friction, thermal conduction, and molecular relaxation of $\text{O}_2$ and $\text{N}_2$ (sensitive to temperature and relative humidity):
   $$A_{\text{atm}} = \frac{\alpha_{\text{atm}}\, d}{1000}$$
   where $\alpha_{\text{atm}}$ is the atmospheric attenuation coefficient in $\text{dB/km}$. At $20^\circ\text{C}$ and $70\%$ relative humidity (typical tropical/Philippine ambient air), ISO 9613-2 Table 2 gives $\alpha_{\text{atm}} = 0.1, 0.3, 1.1, 2.8, 5.0, 9.0, 22.9,$ and $76.6\ \text{dB/km}$ for $63\ \text{Hz}$ through $8000\ \text{Hz}$ respectively *(ISO 9613-2 Table 2)*. High frequencies die out rapidly over hundreds of meters, which is why distant thunder or plant noise sounds like a low rumble.
3. **Ground effect ($A_{\text{gr}}$):** interference between the direct ray and the ground-reflected ray. Hard ground (concrete, asphalt, water) has ground factor $G = 0$ (minimal attenuation, or slight amplification from reflection); porous ground (grass, soil, vegetation) has $G = 1$ and can add $3\text{–}8\ \text{dB}$ of mid-frequency attenuation over long paths *(ISO 9613-2)*.
4. **Barrier attenuation ($A_{\text{bar}}$):** diffraction loss when a solid wall, building, or earth berm breaks the line of sight between source and receiver.
5. **Miscellaneous effects ($A_{\text{misc}}$):** propagation through dense foliage, industrial pipe racks, or built-up housing clusters.

### 2.3 Barrier diffraction and Maekawa's equation

A noise barrier does not work by absorbing sound; it forces sound waves to bend (**diffract**) over its top edge into the **acoustic shadow zone**. Longer wavelengths bend more easily around obstacles than shorter wavelengths, so barriers block high-frequency machinery whine far better than low-frequency diesel exhaust rumble.

> [!info] Path-length difference ($\delta$) and Fresnel number ($N$)
> When a solid, impervious barrier breaks the direct line of sight $d$ between source $S$ and receiver $R$, sound must travel distance $A$ from $S$ to the barrier top and distance $B$ from the barrier top to $R$. The **path-length difference** $\delta$ and dimensionless **Fresnel number** $N$ measure how many half-wavelengths longer the diffracted path is:
>
> Formula: $\delta = A + B - d, \qquad N = \dfrac{2\delta}{\lambda} = \dfrac{2 f \delta}{c}$
>
> Units: $\delta, A, B, d, \lambda$ in $\text{m}$; $N$ dimensionless
>
> Example: if $\delta = 1.01\ \text{m}$ at $500\ \text{Hz}$ ($\lambda = 0.686\ \text{m}$), then $N = 2(1.01)/0.686 = 2.95$.
>
> *(Bies & Hansen Ch. 5; Egan Ch. 1)*

For a thin, rigid, infinitely long barrier with line-of-sight blocked ($N \ge 0$), **Maekawa's empirical diffraction formula** gives the barrier attenuation $A_{\text{bar}}$ *(Bies & Hansen Ch. 5; Beranek & Ver Ch. 5)*:

$$A_{\text{bar}} = 10\log_{10}(3 + 20 N) \quad (\text{for } N \ge 0)$$

Even when the barrier top just grazes the line of sight ($\delta = 0, N = 0$), diffraction already yields $A_{\text{bar}} = 10\log_{10}(3) \approx 4.8\ \text{dB}$ (often cited as $5\ \text{dB}$ at grazing incidence). In practice, atmospheric turbulence and skyward scattering limit a single outdoor barrier's real-world performance to **$20\ \text{dB}$** (and $25\ \text{dB}$ for double diffraction over a wide building), as capped in ISO 9613-2. Furthermore, to prevent sound from leaking straight through the wall instead of going over it, the barrier's own Sound Transmission Loss ($TL$) should exceed $A_{\text{bar}}$ by at least $10\ \text{dB}$, and the barrier should be placed **as close as possible to either the source or the receiver** to maximize $\delta$ *(Bies & Hansen Ch. 5)*.

![[acoustics-02-outdoor-spreading-and-barrier.webp|560]]
*Outdoor spreading curves and barrier diffraction geometry. Panel (a) contrasts cylindrical line-source decay ($-3\ \text{dB}$ per doubling) against spherical point-source decay ($-6\ \text{dB}$ per doubling) with atmospheric absorption at $1\ \text{kHz}$ and $4\ \text{kHz}$. Panel (b) defines the diffracted path $A + B$, blocked direct path $d$, and shadow zone in Maekawa's model. Basis: ISO 9613-2; Bies & Hansen Ch. 5.*

> [!tip] Quick fact
> - Point source outdoors: **$-6\ \text{dB}$** per doubling of distance. Line source (highway, pipeline): **$-3\ \text{dB}$** per doubling of distance *(Bies & Hansen Ch. 5)*.
> - Moving an acoustic barrier close to the noise source (or close to the receiver) maximizes path difference $\delta = A + B - d$; placing it halfway between gives the **worst** attenuation for a given wall height *(Egan Ch. 1)*.
> - ISO 9613-2 caps single-edge outdoor barrier attenuation at **$20\ \text{dB}$** regardless of how large $N$ becomes *(ISO 9613-2)*.

> [!example] Worked Example 3. Outdoor chiller noise prediction (ISO 9613-2)
> An outdoor air-cooled chiller sits on a flat concrete pad ($Q = 2$, hard ground $A_{\text{gr}} = 0$) and radiates a $1000\ \text{Hz}$ octave-band sound power level of $L_W = 104.0\ \text{dB}$. Ambient air is at $20^\circ\text{C}$ and $70\%$ relative humidity ($\alpha_{\text{atm}} = 5.0\ \text{dB/km}$ at $1000\ \text{Hz}$). With no barrier present, compute the $1000\ \text{Hz}$ sound pressure level at a property boundary (a) $d_1 = 80.0\ \text{m}$ away and (b) $d_2 = 160.0\ \text{m}$ away.
>
> **Basis.** ISO 9613-2 point-source propagation: $L_p = L_W + D_c - (A_{\text{div}} + A_{\text{atm}} + A_{\text{gr}})$, with $D_c = 10\log_{10} Q$ and $A_{\text{div}} = 20\log_{10}(d/1\ \text{m}) + 11\ \text{dB}$.
>
> **Step 1: Directivity correction for hemispherical radiation ($Q = 2$)**
> $$D_c = 10\log_{10}(2) = +3.01\ \text{dB}$$
>
> **Step 2: Attenuation and SPL at $d_1 = 80.0\ \text{m}$**
> $$A_{\text{div},1} = 20\log_{10}(80.0) + 11.0 = 38.06 + 11.0 = 49.06\ \text{dB}$$
> $$A_{\text{atm},1} = \frac{(5.0\ \text{dB/km})(80.0\ \text{m})}{1000\ \text{m/km}} = 0.40\ \text{dB}$$
> $$L_{p,1} = 104.0 + 3.01 - (49.06 + 0.40 + 0) = 57.55\ \text{dB}$$
>
> **Step 3: Attenuation and SPL at $d_2 = 160.0\ \text{m}$**
> $$A_{\text{div},2} = 20\log_{10}(160.0) + 11.0 = 44.08 + 11.0 = 55.08\ \text{dB}$$
> $$A_{\text{atm},2} = \frac{(5.0\ \text{dB/km})(160.0\ \text{m})}{1000\ \text{m/km}} = 0.80\ \text{dB}$$
> $$L_{p,2} = 104.0 + 3.01 - (55.08 + 0.80 + 0) = 51.13\ \text{dB}$$
>
> > [!success] Answer
> > (a) $L_{p,1} = 57.6\ \text{dB}$ at $80.0\ \text{m}$. (b) $L_{p,2} = 51.1\ \text{dB}$ at $160.0\ \text{m}$ (a total drop of $6.42\ \text{dB}$: $6.02\ \text{dB}$ from spherical spreading plus $0.40\ \text{dB}$ from extra air absorption).

> [!example] Worked Example 4. Acoustic barrier insertion loss via Maekawa's model
> A generator exhaust at height $h_s = 1.5\ \text{m}$ stands $30.0\ \text{m}$ horizontally from a residential receiver at height $h_r = 1.5\ \text{m}$. A solid masonry barrier wall of height $h_b = 4.5\ \text{m}$ is erected $5.0\ \text{m}$ from the generator ($25.0\ \text{m}$ from the receiver). Taking $c = 343\ \text{m/s}$, calculate the barrier diffraction attenuation $A_{\text{bar}}$ at (a) $500\ \text{Hz}$ and (b) $2000\ \text{Hz}$, and note the ISO 9613-2 practical limit.
>
> **Basis.** Maekawa's diffraction equation $A_{\text{bar}} = 10\log_{10}(3 + 20N)$ with $N = 2\delta/\lambda$ (*Bies & Hansen Ch. 5*); ISO 9613-2 single-barrier cap of $20\ \text{dB}$.
>
> **Step 1: Path lengths and path-length difference $\delta$**
> $$d = \sqrt{(30.0\ \text{m})^2 + (1.5 - 1.5)^2} = 30.000\ \text{m}$$
> $$A = \sqrt{(5.0\ \text{m})^2 + (4.5 - 1.5)^2} = \sqrt{25.0 + 9.0} = 5.831\ \text{m}$$
> $$B = \sqrt{(25.0\ \text{m})^2 + (4.5 - 1.5)^2} = \sqrt{625.0 + 9.0} = 25.179\ \text{m}$$
> $$\delta = A + B - d = 5.831 + 25.179 - 30.000 = 1.010\ \text{m}$$
>
> **Step 2: Fresnel number and attenuation at $500\ \text{Hz}$**
> $$\lambda_{500} = \frac{c}{f} = \frac{343\ \text{m/s}}{500\ \text{Hz}} = 0.6860\ \text{m}$$
> $$N_{500} = \frac{2\delta}{\lambda_{500}} = \frac{2(1.010\ \text{m})}{0.6860\ \text{m}} = 2.946$$
> $$A_{\text{bar},500} = 10\log_{10}(3 + 20 \times 2.946) = 10\log_{10}(61.92) = 17.92\ \text{dB}$$
>
> **Step 3: Fresnel number and attenuation at $2000\ \text{Hz}$**
> $$\lambda_{2000} = \frac{343\ \text{m/s}}{2000\ \text{Hz}} = 0.1715\ \text{m}$$
> $$N_{2000} = \frac{2(1.010\ \text{m})}{0.1715\ \text{m}} = 11.78$$
> $$A_{\text{bar},2000} = 10\log_{10}(3 + 20 \times 11.78) = 10\log_{10}(238.6) = 23.78\ \text{dB}$$
>
> > [!success] Answer
> > (a) At $500\ \text{Hz}$, $A_{\text{bar}} = 17.9\ \text{dB}$. (b) At $2000\ \text{Hz}$, Maekawa predicts $23.8\ \text{dB}$, which is capped at **$20.0\ \text{dB}$** under ISO 9613-2 for a single thin outdoor barrier.

---

## 3. Indoor sound fields and the room constant

### 3.1 Sound absorption coefficient ($\alpha$) and NRC

Walk into an empty concrete warehouse and clap your hands: the sound rings loudly from every direction because hard walls reflect almost all incident acoustic energy back into the room. Hang mineral-wool baffles from the ceiling and the room sounds quieter immediately. Inside any enclosed space, sound energy at a listener's ear is the sum of two physically distinct fields: the **direct field** (waves arriving straight from the source before hitting any wall) and the **reverberant field** (waves that have bounced one or more times off the room boundaries) *(Beranek & Ver Ch. 7; Egan Ch. 2)*.

> [!info] Sound absorption coefficient ($\alpha$) and total absorption ($A$)
> The **sound absorption coefficient** $\alpha$ of a surface is the fraction of incident random-incidence sound energy that is **not** reflected (whether dissipated as heat inside porous fibers or transmitted out through an open window), bounded by $0 \le \alpha \le 1$. **Total room absorption** $A$ is the area-weighted sum of $\alpha_i$ over all boundary surfaces $S_i$ (plus discrete absorbers such as seats or occupants).
>
> Formula: $A = \sum_{i} S_i \alpha_i = S \bar{\alpha}, \qquad \bar{\alpha} = \dfrac{A}{S}$
>
> Units: $\alpha$ dimensionless; $A$ in $\text{m}^2\text{ sabin}$ (metric sabins) or $\text{ft}^2\text{ sabin}$ (Imperial sabins)
>
> Example: a $100\ \text{m}^2$ ceiling of mineral-fiber tiles ($\alpha = 0.70$) provides $A = 70\ \text{m}^2\text{ sabin}$, equivalent to a $70\ \text{m}^2$ open window ($\alpha = 1.0$).
>
> *(Egan Ch. 2; Kinsler & Frey Ch. 12)*

Manufacturers summarize a material's broadband absorption with a single number called the **Noise Reduction Coefficient (NRC)**, defined as the arithmetic average of $\alpha$ at $250, 500, 1000,$ and $2000\ \text{Hz}$, rounded to the nearest $0.05$ *(ASTM C423; Egan Ch. 2)*.

| Material | 125 Hz | 250 Hz | 500 Hz | 1000 Hz | 2000 Hz | 4000 Hz | NRC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Poured concrete (unpainted) | 0.01 | 0.01 | 0.02 | 0.02 | 0.02 | 0.03 | 0.00 |
| Painted gypsum board on studs | 0.10 | 0.08 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 |
| Plate glass (window, 6 mm) | 0.18 | 0.06 | 0.04 | 0.03 | 0.02 | 0.02 | 0.05 |
| Heavy carpet on concrete | 0.02 | 0.06 | 0.14 | 0.37 | 0.60 | 0.65 | 0.30 |
| Acoustic mineral-fiber ceiling tile (19 mm) | 0.25 | 0.45 | 0.65 | 0.75 | 0.80 | 0.75 | 0.65 |
| Fabric-wrapped fiberglass panel (50 mm) | 0.22 | 0.65 | 0.85 | 0.95 | 0.95 | 0.90 | 0.85 |

Notice that porous absorbers (carpet, fiberglass, mineral wool) convert acoustic particle velocity into heat through viscous drag inside tiny air pores. Because particle velocity is zero at a rigid wall and reaches a maximum a quarter-wavelength ($\lambda/4$) away, thin porous sheets absorb high frequencies well but absorb low frequencies poorly unless made thicker or mounted with an air cavity behind them *(Bies & Hansen Ch. 6)*.

### 3.2 Room constant ($R$) and critical distance ($r_c$)

In steady state, a source radiating acoustic power $W$ feeds energy into the room at rate $W$. On its very first reflection from the boundaries, a fraction $\bar{\alpha}$ is absorbed and the remaining power $W(1 - \bar{\alpha})$ enters the diffuse reverberant field. Balancing that input power against continuous reverberant absorption at the walls ($\frac{1}{4} c \varepsilon_{\text{rev}} S \bar{\alpha}$, where $\varepsilon_{\text{rev}} = p_{\text{rev}}^2/(\rho c^2)$ is reverberant energy density) yields the reverberant mean-square pressure $p_{\text{rev}}^2 = 4 \rho c W / R$, where $R$ is the **room constant** *(Kinsler & Frey Ch. 12; Bies & Hansen Ch. 6)*:

$$R = \frac{S \bar{\alpha}}{1 - \bar{\alpha}} = \frac{A}{1 - \bar{\alpha}}$$

Adding the direct-field intensity $QW/(4\pi r^2)$ and the diffuse reverberant contribution $4W/R$ gives the **classic indoor sound pressure level equation** (SI units, $r$ in $\text{m}$, $R$ in $\text{m}^2$) *(Beranek & Ver Ch. 7; Bies & Hansen Ch. 6)*:[^indoor-imperial]

$$L_p = L_W + 10\log_{10}\!\left(\frac{Q}{4\pi r^2} + \frac{4}{R}\right)$$

Look at the two terms inside the logarithm as you walk away from a running compressor:
- **Close to the machine ($r \ll r_c$):** $Q/(4\pi r^2) \gg 4/R$. The direct field dominates, and $L_p$ drops at $-6\ \text{dB}$ per doubling of distance, just as it would outdoors.
- **Far from the machine ($r \gg r_c$):** $4/R \gg Q/(4\pi r^2)$. The sound level flattens onto a constant **reverberant floor** $L_{p,\text{rev}} = L_W + 10\log_{10}(4/R)$, independent of distance $r$.

The crossover radius where direct and reverberant energy densities are exactly equal ($Q/(4\pi r_c^2) = 4/R$) is the **critical distance** $r_c$:

$$r_c = \sqrt{\frac{Q R}{16\pi}} \approx 0.141\sqrt{Q R}$$

At $r = r_c$, the total SPL sits exactly $3.01\ \text{dB}$ above either component alone.

### 3.3 Noise reduction by room absorption and its physical ceiling

Adding acoustic panels to walls or ceilings increases the room constant from $R_1$ to $R_2$ (or total absorption from $A_1$ to $A_2$ in live rooms where $\bar{\alpha} \ll 1$). Far from the source ($r \gg r_c$), the reverberant noise reduction is *(Egan Ch. 2; Bies & Hansen Ch. 6)*:

$$\Delta L_{p,\text{rev}} = 10\log_{10}\!\left(\frac{R_2}{R_1}\right) \approx 10\log_{10}\!\left(\frac{A_2}{A_1}\right)$$

This formula exposes two vital design rules for industrial noise control:
1. **Diminishing returns:** doubling total absorption ($A_2 = 2 A_1$) drops reverberant noise by only $3.0\ \text{dB}$; achieving a $10\ \text{dB}$ drop requires increasing absorption by a factor of $10$.
2. **Direct-field limit:** adding ceiling baffles **never** reduces the direct field $Q/(4\pi r^2)$. An operator standing $0.5\ \text{m}$ from a loud stamping press ($r < r_c$) will hear almost no improvement from room wall panels and instead needs a close-fitting acoustic enclosure or vibration isolation.

![[acoustics-03-indoor-direct-reverberant.webp|520]]
*Indoor sound pressure level relative to sound power ($L_p - L_W$) vs. distance $r$ for a hemispherical source ($Q = 2$) in three rooms of increasing room constant $R$. Markers show the critical distance $r_c$ where direct and reverberant fields match. Basis: Bies & Hansen Ch. 6; Beranek & Ver Ch. 7.*

> [!tip] Quick fact
> - **Absorption is not soundproofing:** porous fiberglass panels absorb reflections inside the same room (reducing reverberation and far-field noise by typically $3\text{–}10\ \text{dB}$), whereas blocking sound from entering an adjacent room requires heavy, airtight barriers (Section 5) *(Egan Ch. 2)*.
> - Inside the critical distance ($r < r_c$), adding room absorption has little effect on the operator's SPL because direct sound dominates *(Bies & Hansen Ch. 6)*.

> [!example] Worked Example 5. Compressor-room sound field, critical distance, and ceiling treatment
> A mechanical compressor room measures $12.0\ \text{m} \times 10.0\ \text{m} \times 4.5\ \text{m}$ high. Initially, all surfaces are hard: concrete floor ($\alpha = 0.02$), bare concrete ceiling ($\alpha = 0.03$), and painted concrete walls ($\alpha = 0.06$). A compressor placed near the center of the floor ($Q = 2$) radiates $L_W = 98.0\ \text{dB}$ at $500\ \text{Hz}$. (a) Find the untreated total absorption $A_1$, room constant $R_1$, critical distance $r_{c1}$, and total SPL at an inspection desk $r = 4.0\ \text{m}$ away. (b) If the entire ceiling is treated with mineral-wool baffles ($\alpha_{\text{ceil}} = 0.75$), find the new $R_2$, $r_{c2}$, total SPL at $r = 4.0\ \text{m}$, and the total noise reduction achieved at the desk.
>
> **Basis.** Diffuse-field room constant $R = S\bar{\alpha}/(1-\bar{\alpha})$ and $L_p = L_W + 10\log_{10}(Q/(4\pi r^2) + 4/R)$ (*Bies & Hansen Ch. 6*).
>
> **Step 1: Room surface areas**
> $$S_{\text{floor}} = S_{\text{ceil}} = (12.0\ \text{m})(10.0\ \text{m}) = 120.0\ \text{m}^2$$
> $$S_{\text{walls}} = 2(12.0 + 10.0)(4.5) = 198.0\ \text{m}^2, \qquad S_{\text{tot}} = 120.0 + 120.0 + 198.0 = 438.0\ \text{m}^2$$
>
> **Step 2: Untreated room absorption, room constant, and critical distance**
> $$A_1 = 120.0(0.02) + 120.0(0.03) + 198.0(0.06) = 2.40 + 3.60 + 11.88 = 17.88\ \text{m}^2\text{ sabin}$$
> $$\bar{\alpha}_1 = \frac{17.88}{438.0} = 0.04082, \qquad R_1 = \frac{17.88}{1 - 0.04082} = 18.64\ \text{m}^2$$
> $$r_{c1} = \sqrt{\frac{Q R_1}{16\pi}} = \sqrt{\frac{2(18.64\ \text{m}^2)}{16\pi}} = 0.861\ \text{m}$$
>
> **Step 3: Untreated SPL at $r = 4.0\ \text{m}$**
> $$\frac{Q}{4\pi r^2} = \frac{2}{4\pi(4.0\ \text{m})^2} = 0.009947\ \text{m}^{-2}, \qquad \frac{4}{R_1} = \frac{4}{18.64\ \text{m}^2} = 0.21459\ \text{m}^{-2}$$
> $$L_{p,1} = 98.0 + 10\log_{10}(0.009947 + 0.21459) = 98.0 + 10\log_{10}(0.22454) = 91.51\ \text{dB}$$
>
> **Step 4: Treated room constant, critical distance, and new SPL at $r = 4.0\ \text{m}$**
> $$A_2 = 120.0(0.02) + 120.0(0.75) + 198.0(0.06) = 2.40 + 90.00 + 11.88 = 104.28\ \text{m}^2\text{ sabin}$$
> $$\bar{\alpha}_2 = \frac{104.28}{438.0} = 0.2381, \qquad R_2 = \frac{104.28}{1 - 0.2381} = 136.87\ \text{m}^2$$
> $$r_{c2} = \sqrt{\frac{2(136.87\ \text{m}^2)}{16\pi}} = 2.334\ \text{m}$$
> $$L_{p,2} = 98.0 + 10\log_{10}\!\left(0.009947 + \frac{4}{136.87}\right) = 98.0 + 10\log_{10}(0.03917) = 83.93\ \text{dB}$$
> $$\Delta L_p = 91.51 - 83.93 = 7.58\ \text{dB}$$
>
> > [!success] Answer
> > (a) $A_1 = 17.9\ \text{m}^2\text{ sabin}$, $R_1 = 18.6\ \text{m}^2$, $r_{c1} = 0.86\ \text{m}$, $L_{p,1} = 91.5\ \text{dB}$. (b) $R_2 = 136.9\ \text{m}^2$, $r_{c2} = 2.33\ \text{m}$, $L_{p,2} = 83.9\ \text{dB}$; the total reduction at $4.0\ \text{m}$ is **$7.6\ \text{dB}$** (less than the pure reverberant drop $10\log_{10}(R_2/R_1) = 8.66\ \text{dB}$ because the unchanged direct field of $78.0\ \text{dB}$ now contributes meaningfully).

---

## 4. Reverberation time and sound absorption

### 4.1 Exponential decay and definition of $T_{60}$

When a steady sound source inside a room is suddenly turned off at $t = 0$, acoustic energy does not vanish instantly; waves continue bouncing across the room and lose a fraction of energy at each wall collision. Because the rate of energy loss is proportional to the energy still present, reverberant energy density decays exponentially: $\varepsilon(t) = \varepsilon_0 e^{-t/\tau}$, which plots as a straight downward line on a decibel-vs.-time graph *(Kinsler & Frey Ch. 12)*.

> [!info] Reverberation time ($T_{60}$ or $RT_{60}$)
> **Reverberation time** $T_{60}$ is the time required for the reverberant sound pressure level in an enclosure to decay by **$60\ \text{dB}$** (corresponding to an energy density drop by a factor of $10^{-6}$) after the sound source stops.
>
> Formula (Sabine, SI): $T_{60} = \dfrac{0.161\, V}{A} = \dfrac{0.161\, V}{S \bar{\alpha}}$
>
> Units: $T_{60}$ in $\text{s}$; $V$ in $\text{m}^3$; $A, S$ in $\text{m}^2$
>
> Example: a $504\ \text{m}^3$ classroom with $A = 107.7\ \text{m}^2\text{ sabin}$ has $T_{60} = 0.161(504)/107.7 = 0.75\ \text{s}$.
>
> *(Kinsler & Frey Ch. 12; ISO 3382-2)*

### 4.2 Sabine vs. Norris-Eyring formulas

Where does the constant $0.161\ \text{s/m}$ come from? From kinetic theory applied to sound rays in a diffuse room, the **mean free path** between successive wall reflections is $\ell_{\text{mfp}} = 4V/S$, so a ray strikes surfaces at an average rate of $cS/(4V)$ reflections per second. Setting the continuous absorption rate equal to $\frac{1}{4} c \varepsilon S \bar{\alpha}$ gives $e^{-(c S \bar{\alpha}/4V) T_{60}} = 10^{-6}$, whence *(Kinsler & Frey Ch. 12)*:

$$T_{60,\text{Sabine}} = \frac{4 V \ln(10^6)}{c A} = \frac{24 \ln(10)}{c}\,\frac{V}{A} = \frac{0.161\, V}{A} \quad (\text{SI, } c = 343\ \text{m/s})$$

In Imperial units ($V$ in $\text{ft}^3$, $A$ in $\text{ft}^2\text{ sabin}$, $c = 1125\ \text{ft/s}$), $24\ln(10)/1125 = 0.0491 \approx 0.049\ \text{s/ft}$:[^sabine-const]

$$T_{60,\text{Sabine}} = \frac{0.049\, V}{A} \quad (\text{Imperial: } V\text{ in ft}^3,\ A\text{ in ft}^2\text{ sabin})$$

Sabine's equation treats absorption as a continuous trickle, which works accurately in **live rooms** ($\bar{\alpha} \le 0.20$). Test it at the extreme limit of an anechoic chamber where every wall absorbs $100\%$ of incident sound ($\bar{\alpha} = 1.0$): physically, there are zero reflections so $T_{60}$ must be $0\ \text{s}$, yet Sabine predicts a non-zero $0.161 V/S$. Carl Eyring and R. F. Norris fixed this defect by tracking discrete energy multiplication $(1 - \bar{\alpha})$ at each reflection. That derivation gives the **Norris-Eyring formula** *(Kinsler & Frey Ch. 12; ISO 3382-2 Annex A)*:

$$T_{60,\text{Eyring}} = \frac{0.161\, V}{-S \ln(1 - \bar{\alpha})} \quad (\text{SI}), \qquad T_{60,\text{Eyring}} = \frac{0.049\, V}{-S \ln(1 - \bar{\alpha})} \quad (\text{Imperial})$$

By Taylor expansion, $-\ln(1 - \bar{\alpha}) = \bar{\alpha} + \bar{\alpha}^2/2 + \bar{\alpha}^3/3 + \dots$, so Norris-Eyring reduces to Sabine when $\bar{\alpha} \ll 1$, stays strictly shorter than Sabine for all $\bar{\alpha} > 0$, and correctly reaches $0\ \text{s}$ as $\bar{\alpha} \to 1$. Use Norris-Eyring whenever **$\bar{\alpha} > 0.20$** (heavily treated studios, lecture halls, or dead rooms).

### 4.3 Air absorption in large halls and target $T_{60}$ ranges

In large auditoriums, gymnasiums, or industrial bays ($V > 2000\ \text{m}^3$), sound rays travel tens of meters between wall bounces, so molecular absorption in the air itself accelerates decay at $2000\ \text{Hz}$ and above. Adding the volumetric air attenuation term $4mV$ (where $m$ is the energy attenuation coefficient of air in $\text{Np/m}$, with $4m \approx 0.0014, 0.0042, 0.0148,$ and $0.0484\ \text{m}^{-1}$ at $500, 1000, 2000,$ and $4000\ \text{Hz}$ at $20^\circ\text{C}$, $50\%$ RH) gives *(Kinsler & Frey Ch. 12; ISO 9613-1)*:

$$T_{60} = \frac{0.161\, V}{A + 4 m V} \quad (\text{Sabine}), \qquad T_{60} = \frac{0.161\, V}{-S\ln(1 - \bar{\alpha}) + 4 m V} \quad (\text{Norris-Eyring})$$

Different room functions demand different reverberation times: speech requires short $T_{60}$ so one syllable does not smear into the next, whereas symphonic music benefits from longer $T_{60}$ to blend orchestral tone *(Egan Ch. 2; Beranek & Ver Ch. 7)*:

| Room Type | Typical Target $T_{60}$ at 500–1000 Hz (s) | Acoustic Priority |
|---|---|---|
| Recording / broadcast studio | $0.25\text{–}0.45$ | Tight articulation, minimal coloration |
| Classroom / conference room | $0.45\text{–}0.70$ | High speech intelligibility |
| Lecture hall / auditorium (speech) | $0.70\text{–}1.00$ | Clear speech without vocal fatigue |
| Multipurpose hall | $1.00\text{–}1.40$ | Compromise between speech and music |
| Concert hall / symphony | $1.60\text{–}2.10$ | Rich musical warmth and envelopment |

![[acoustics-04-sabine-vs-eyring.webp|560]]
*Sabine vs. Norris-Eyring reverberation time and sound decay curves. Panel (a) plots $T_{60}$ vs. mean absorption $\bar{\alpha}$ for a $504\ \text{m}^3$ room with the live-room agreement zone ($\bar{\alpha} \le 0.20$) shaded. Panel (b) shows $60\ \text{dB}$ linear decibel decay for classroom, lecture hall, and concert hall targets. Basis: Kinsler & Frey Ch. 12; ISO 3382-2.*

> [!tip] Quick fact
> - Sabine ($0.161V/A$) and Norris-Eyring ($0.161V/[-S\ln(1-\bar{\alpha})]$) agree within roughly $10\%$ for live rooms ($\bar{\alpha} \le 0.20$), but Sabine overpredicts $T_{60}$ in dead rooms and fails completely at $\bar{\alpha} = 1$ *(Kinsler & Frey Ch. 12)*.
> - Doubling every linear dimension of a room multiplies $V$ by $8$ and $S$ by $4$, which **doubles** $T_{60}$ if surface materials stay unchanged *(Egan Ch. 2)*.

> [!example] Worked Example 6. Classroom reverberation time and acoustic panel sizing
> A university lecture room measures $14.0\ \text{m} \times 10.0\ \text{m} \times 3.6\ \text{m}$ high. At $500\ \text{Hz}$, its surfaces are: vinyl tile floor ($140.0\ \text{m}^2$, $\alpha = 0.03$), acoustic mineral-fiber ceiling ($140.0\ \text{m}^2$, $\alpha = 0.65$), painted gypsum walls ($142.8\ \text{m}^2$, $\alpha = 0.05$), and glass windows ($30.0\ \text{m}^2$, $\alpha = 0.18$). (a) Compute $T_{60}$ at $500\ \text{Hz}$ using both Sabine and Norris-Eyring equations and compare them. (b) Using Sabine's formula, find the area $S_{\text{panel}}$ of fabric-wrapped fiberglass wall panels ($\alpha = 0.85$) that must replace painted gypsum ($\alpha = 0.05$) to reduce $T_{60}$ to $0.60\ \text{s}$.
>
> **Basis.** $V = LWH$, $A = \sum S_i \alpha_i$, $T_{60,\text{Sabine}} = 0.161V/A$, $T_{60,\text{Eyring}} = 0.161V/[-S\ln(1-\bar{\alpha})]$ (*Egan Ch. 2; ISO 3382-2*).
>
> **Step 1: Room volume, surface area, and total absorption**
> $$V = (14.0\ \text{m})(10.0\ \text{m})(3.6\ \text{m}) = 504.0\ \text{m}^3$$
> $$S = 140.0 + 140.0 + 142.8 + 30.0 = 452.8\ \text{m}^2$$
> $$A = 140.0(0.03) + 140.0(0.65) + 142.8(0.05) + 30.0(0.18) = 4.20 + 91.00 + 7.14 + 5.40 = 107.74\ \text{m}^2\text{ sabin}$$
> $$\bar{\alpha} = \frac{107.74\ \text{m}^2}{452.8\ \text{m}^2} = 0.2379$$
>
> **Step 2: Sabine vs. Norris-Eyring reverberation time**
> $$T_{60,\text{Sabine}} = \frac{(0.161\ \text{s/m})(504.0\ \text{m}^3)}{107.74\ \text{m}^2} = 0.753\ \text{s}$$
> $$T_{60,\text{Eyring}} = \frac{(0.161\ \text{s/m})(504.0\ \text{m}^3)}{-(452.8\ \text{m}^2)\ln(1 - 0.2379)} = \frac{81.144}{123.16} = 0.659\ \text{s}$$
>
> **Step 3: Required wall panel area for $T_{60,\text{Sabine}} = 0.60\ \text{s}$**
> $$A_{\text{req}} = \frac{(0.161\ \text{s/m})(504.0\ \text{m}^3)}{0.60\ \text{s}} = 135.24\ \text{m}^2\text{ sabin}$$
> $$\Delta A = A_{\text{req}} - A = 135.24 - 107.74 = 27.50\ \text{m}^2\text{ sabin}$$
> $$S_{\text{panel}} = \frac{\Delta A}{\alpha_{\text{panel}} - \alpha_{\text{gypsum}}} = \frac{27.50\ \text{m}^2}{0.85 - 0.05} = 34.38\ \text{m}^2$$
>
> > [!success] Answer
> > (a) $T_{60,\text{Sabine}} = 0.75\ \text{s}$ vs. $T_{60,\text{Eyring}} = 0.66\ \text{s}$ (Sabine sits $14.2\%$ higher because $\bar{\alpha} = 0.238 > 0.20$). (b) Install **$34.4\ \text{m}^2$** of fiberglass panels over the gypsum walls (never forget to subtract the replaced gypsum's $\alpha = 0.05$; with this added absorption, $\bar{\alpha} = 0.299$ and Norris-Eyring checks at $0.51\ \text{s}$).

---

## 5. Architectural sound transmission loss and noise reduction

### 5.1 Sound Transmission Loss ($TL$) and the Mass Law

When airborne sound strikes a wall separating a noisy mechanical room from an adjacent office, the oscillating pressure pushes the wall back and forth like a driven diaphragm and radiates a weaker wave into the receiving room. The wall's insulating performance is quantified by its **Sound Transmission Loss ($TL$)** (also called Sound Reduction Index $R$ in ISO standards) *(ASTM E90; Beranek & Ver Ch. 11)*:

> [!info] Sound transmission coefficient ($\tau$) and Sound Transmission Loss ($TL$)
> The **sound transmission coefficient** $\tau = W_{\text{trans}} / W_{\text{inc}}$ is the fraction of incident sound power passing through a partition. **Sound Transmission Loss** $TL$ expresses this attenuation in decibels.
>
> Formula: $TL = 10\log_{10}\!\left(\dfrac{1}{\tau}\right) = -10\log_{10}(\tau)$
>
> Units: $\tau$ dimensionless; $TL$ in $\text{dB}$
>
> Example: a wall with $TL = 50\ \text{dB}$ transmits only $\tau = 10^{-5}$ ($0.001\%$) of incident acoustic power.
>
> *(ASTM E90; Bies & Hansen Ch. 7)*

Treating an infinite limp single-leaf wall of surface density $m_s = \rho_{\text{wall}} h$ ($\text{kg/m}^2$) as a pure inertial mass driven by an incident sound wave gives the **Mass Law**. At normal incidence ($\theta = 0^\circ$), $TL_0 = 10\log_{10}\!\left[1 + (\pi f m_s / (\rho c))^2\right] \approx 20\log_{10}(f m_s) - 42.4\ \text{dB}$ in standard air ($\rho c = 415\ \text{rayl}$). In real rooms, waves arrive from all angles (diffuse field); integrating across incidence angles up to $78^\circ$ lowers the performance by roughly $5\ \text{dB}$. This gives the standard **Field-Incidence Mass Law** *(Beranek & Ver Ch. 11; Bies & Hansen Ch. 7)*:[^mass-law-const]

$$TL_{\text{field}} \approx 20\log_{10}(f m_s) - 47.4\ \text{dB} \quad (\text{SI: } f\text{ in Hz},\ m_s\text{ in kg/m}^2)$$

$$TL_{\text{field}} \approx 20\log_{10}(f w_s) - 33.5\ \text{dB} \quad (\text{Imperial: } f\text{ in Hz},\ w_s\text{ in lb/ft}^2)$$

The Mass Law yields a famous rule of thumb: **doubling either frequency $f$ (one octave) or wall surface mass $m_s$ adds $+6.0\ \text{dB}$** theoretically (typically $4.5\text{–}5.5\ \text{dB}$ in real walls due to finite stiffness and damping).

Real architectural partitions do not follow the Mass Law at every frequency. Across the audible spectrum, a single-leaf panel exhibits **four distinct frequency regions** *(Beranek & Ver Ch. 11; Egan Ch. 4)*:

1. **Region I (stiffness-controlled, very low frequencies):** below the panel's fundamental bending resonance, wall stiffness resists motion and $TL$ drops at $-6\ \text{dB}$ per octave as frequency increases.
2. **Region II (resonance-controlled):** near the panel's natural bending modes, $TL$ suffers sharp dips limited only by structural damping.
3. **Region III (mass-controlled):** well above fundamental resonance, inertia dominates and $TL$ rises along the Mass Law slope ($+6\ \text{dB/octave}$).
4. **Region IV (coincidence-controlled, high frequencies):** bending waves in a plate are dispersive ($c_B \propto \sqrt{f}$). At the **critical (coincidence) frequency** $f_c$, the plate's free bending wave speed matches the speed of sound in air ($c_B = c$), so oblique sound waves trace along the wall in exact spatial phase with its natural bending wavelength ($\lambda_{\text{bend}} = \lambda_{\text{air}}/\sin\theta$). The wall becomes nearly transparent to sound, creating a severe **$10\text{–}15\ \text{dB}$ coincidence dip** *(Beranek & Ver Ch. 11)*:

$$f_c = \frac{c^2}{2\pi}\sqrt{\frac{m_s}{B_{\text{bend}}}} = \frac{c^2}{2\pi h}\sqrt{\frac{12 \rho (1 - \nu^2)}{E}}$$

where $B_{\text{bend}} = E h^3 / [12(1 - \nu^2)]$ is plate flexural rigidity, $E$ is Young's modulus, and $\nu$ is Poisson's ratio. Thick stiff slabs (like $150\ \text{mm}$ concrete) have a low $f_c$ ($\approx 129\ \text{Hz}$), while thin flexible sheets (like $12.7\ \text{mm}$ gypsum) push $f_c$ up near $2800\ \text{Hz}$. Designers avoid materials whose $f_c$ lands in the middle of the speech band ($500\text{–}2000\ \text{Hz}$).

![[acoustics-05-transmission-loss-regions.webp|540]]
*Frequency regions of Sound Transmission Loss ($TL$) for a single-leaf partition ($12.7\ \text{mm}$ gypsum) compared with an insulated double-leaf decoupled partition. Region III follows the $+6\ \text{dB/octave}$ Mass Law; Region IV shows the coincidence dip at $f_c$. Basis: Beranek & Ver Ch. 11; Egan Ch. 4.*

### 5.2 Double-leaf partitions and Sound Transmission Class (STC)

Because Mass Law gives only $+5\text{–}6\ \text{dB}$ per doubling of wall thickness, a $60\ \text{dB}$ single concrete wall becomes prohibitively heavy. Splitting the same mass into **two separate leaves** separated by an air gap filled with porous mineral wool breaks the structural path and can achieve $+12\text{–}18\ \text{dB/octave}$ above the **mass-air-mass resonance frequency** $f_0$ *(Bies & Hansen Ch. 7)*:

$$f_0 = \frac{1}{2\pi}\sqrt{\frac{\rho_{\text{air}} c^2}{d_{\text{gap}}}\left(\frac{1}{m_1} + \frac{1}{m_2}\right)} \approx 60\sqrt{\frac{1}{d_{\text{gap}}}\left(\frac{1}{m_1} + \frac{1}{m_2}\right)} \quad (\text{SI: } d_{\text{gap}}\text{ in m},\ m_1, m_2\text{ in kg/m}^2)$$

Using unequal leaf thicknesses (for example, $12.7\ \text{mm}$ and $16\ \text{mm}$ gypsum) staggers their coincidence dips so both leaves never lose isolation at the same frequency. Rigidly bolting both leaves to common wooden or heavy steel studs creates structural sound bridges that short-circuit the air cavity; resilient channels or staggered studs preserve decoupling.

To compare assemblies with one rating, **ASTM E413** fits the measured 1/3-octave $TL$ curve from $125\ \text{Hz}$ to $4000\ \text{Hz}$ against a standard reference contour to assign the **Sound Transmission Class (STC)**. As rough architectural benchmarks: STC 30 lets normal speech be understood easily, STC 45 renders loud speech barely audible, and STC 55–60 isolates mechanical rooms or cinemas *(ASTM E413; Egan Ch. 4)*. Even an STC 60 wall fails if sound bypasses it through **flanking paths**: unsealed perimeter cracks, continuous ceiling plenums, back-to-back electrical outlets, or shared HVAC ducts.

### 5.3 Composite partitions and room-to-room Noise Reduction ($NR$)

Real walls almost always contain doors, windows, or louvers with much lower $TL$ than the surrounding masonry. Because acoustic power passes through each element in parallel, we compute the **area-weighted average transmission coefficient** $\bar{\tau}$ first, then convert back to decibels *(Bies & Hansen Ch. 7; Egan Ch. 4)*:

$$\bar{\tau} = \frac{\sum_{i} S_i \tau_i}{\sum_{i} S_i} = \frac{\sum_{i} S_i \, 10^{-TL_i / 10}}{\sum_{i} S_i}, \qquad TL_{\text{comp}} = 10\log_{10}\!\left(\frac{1}{\bar{\tau}}\right)$$

A small low-$TL$ weak link dominates $\bar{\tau}$ exponentially: a $1\%$ open air gap ($\tau = 1, TL = 0\ \text{dB}$) inside a $50\ \text{dB}$ wall caps the entire composite wall at $TL_{\text{comp}} \le 20\ \text{dB}$!

Finally, the actual sound pressure difference measured between a diffuse source room ($L_{p1}$) and a diffuse receiving room ($L_{p2}$) is the **Noise Reduction ($NR$)**. It depends not only on the partition's $TL$ and area $S$, but also on the total sound absorption $A_2$ inside the receiving room *(Beranek & Ver Ch. 11; Egan Ch. 4)*:

$$NR = L_{p1} - L_{p2} = TL - 10\log_{10}\!\left(\frac{S}{A_2}\right) = TL + 10\log_{10}\!\left(\frac{A_2}{S}\right)$$

Notice the physical sense of the correction term: a larger common wall area $S$ lets more total watts leak into the receiving room (lowering $NR$), while a more absorbent receiving room ($A_2 > S$) soaks up that leaked energy before it builds up (raising $NR$ above $TL$).

> [!tip] Quick fact
> - **Mass Law shortcut:** doubling wall mass per unit area or doubling frequency adds **$+6\ \text{dB}$** theoretically ($+5\ \text{dB}$ field rule of thumb) *(Beranek & Ver Ch. 11)*.
> - **Weak-link rule:** a $1\%$ unsealed gap ($\tau = 1$) caps any partition at **$TL_{\text{comp}} \le 20\ \text{dB}$**, no matter how thick the concrete wall is *(Egan Ch. 4)*.
> - Do not confuse $TL$ (a wall property) with $NR = TL - 10\log_{10}(S/A_2)$ (a room-pair result that includes receiving-room absorption $A_2$) *(Bies & Hansen Ch. 7)*.

> [!example] Worked Example 7. Single-leaf concrete wall Mass Law and coincidence frequency
> A solid normal-weight concrete partition wall has thickness $h = 150\ \text{mm}$, density $\rho = 2300\ \text{kg/m}^3$, Young's modulus $E = 25.0\ \text{GPa}$, and Poisson's ratio $\nu = 0.20$. Take $c = 343\ \text{m/s}$ in air. (a) Compute its surface mass density $m_s$ and predict its field-incidence Mass Law transmission loss at $500\ \text{Hz}$ and $1000\ \text{Hz}$. (b) Calculate its coincidence (critical) frequency $f_c$ and compare it with a $12.7\ \text{mm}$ gypsum sheet ($\rho = 780\ \text{kg/m}^3$, $E = 2.5\ \text{GPa}$, $\nu = 0.25$).
>
> **Basis.** Field Mass Law $TL_{\text{field}} = 20\log_{10}(f m_s) - 47.4\ \text{dB}$; critical frequency $f_c = \frac{c^2}{2\pi}\sqrt{m_s/B_{\text{bend}}}$ (*Beranek & Ver Ch. 11*).
>
> **Step 1: Surface mass density and field Mass Law $TL$**
> $$m_s = \rho h = (2300\ \text{kg/m}^3)(0.150\ \text{m}) = 345.0\ \text{kg/m}^2$$
> $$TL_{\text{field}}(500\ \text{Hz}) = 20\log_{10}(500 \times 345.0) - 47.4 = 20(5.2368) - 47.4 = 57.34\ \text{dB}$$
> $$TL_{\text{field}}(1000\ \text{Hz}) = 57.34 + 6.02 = 63.36\ \text{dB}$$
>
> **Step 2: Flexural rigidity and coincidence frequency of concrete**
> $$B_{\text{bend}} = \frac{E h^3}{12(1 - \nu^2)} = \frac{(25.0 \times 10^9\ \text{Pa})(0.150\ \text{m})^3}{12(1 - 0.20^2)} = 7.324 \times 10^6\ \text{N}\cdot\text{m}$$
> $$f_{c,\text{conc}} = \frac{(343\ \text{m/s})^2}{2\pi}\sqrt{\frac{345.0\ \text{kg/m}^2}{7.324 \times 10^6\ \text{N}\cdot\text{m}}} = (18{,}724)(6.863 \times 10^{-3}) = 128.5\ \text{Hz}$$
>
> **Step 3: Coincidence frequency of $12.7\ \text{mm}$ gypsum board**
> $$m_{s,\text{gyp}} = (780\ \text{kg/m}^3)(0.0127\ \text{m}) = 9.906\ \text{kg/m}^2$$
> $$B_{\text{gyp}} = \frac{(2.5 \times 10^9)(0.0127)^3}{12(1 - 0.25^2)} = 455.2\ \text{N}\cdot\text{m}$$
> $$f_{c,\text{gyp}} = (18{,}724)\sqrt{\frac{9.906}{455.2}} = 2762\ \text{Hz}$$
>
> > [!success] Answer
> > (a) $m_s = 345\ \text{kg/m}^2$; Mass Law predicts $TL_{\text{field}} = 57.3\ \text{dB}$ at $500\ \text{Hz}$ and $63.4\ \text{dB}$ at $1000\ \text{Hz}$. (b) Concrete has $f_c = 129\ \text{Hz}$ (low-frequency dip; actual $TL$ above $f_c$ is reduced from pure Mass Law by coincidence effects), whereas $12.7\ \text{mm}$ gypsum has $f_c = 2.76\ \text{kHz}$ (high speech-band dip).

> [!example] Worked Example 8. Composite partition with a door and room-to-room Noise Reduction
> A $4.0\ \text{m} \times 3.0\ \text{m}$ common wall ($S = 12.0\ \text{m}^2$) separates a mechanical pump room ($L_{p1} = 94.0\ \text{dB}$ at $500\ \text{Hz}$) from an adjacent office having total receiving-room absorption $A_2 = 24.0\ \text{m}^2\text{ sabin}$. The wall consists of $10.0\ \text{m}^2$ of grouted concrete block ($TL_w = 50.0\ \text{dB}$) and a $2.0\ \text{m}^2$ hollow-core door ($TL_d = 22.0\ \text{dB}$). (a) Find the composite $TL_{\text{comp}}$, the room-to-room Noise Reduction $NR$, and the office SPL $L_{p2}$. (b) Recompute $TL_{\text{comp}}$, $NR$, and $L_{p2}$ if the door is upgraded to a gasketed steel acoustic door rated at $TL_{d2} = 42.0\ \text{dB}$.
>
> **Basis.** Area-weighted transmittance $\bar{\tau} = \sum S_i \tau_i / S$ and $NR = TL_{\text{comp}} - 10\log_{10}(S/A_2)$ (*Egan Ch. 4; Bies & Hansen Ch. 7*).
>
> **Step 1: Composite $TL$ with hollow-core door ($22.0\ \text{dB}$)**
> $$\tau_w = 10^{-50.0/10} = 1.000 \times 10^{-5}, \qquad \tau_d = 10^{-22.0/10} = 6.310 \times 10^{-3}$$
> $$\bar{\tau}_1 = \frac{(10.0\ \text{m}^2)(1.000 \times 10^{-5}) + (2.0\ \text{m}^2)(6.310 \times 10^{-3})}{12.0\ \text{m}^2} = \frac{0.00010 + 0.01262}{12.0} = 1.060 \times 10^{-3}$$
> $$TL_{\text{comp},1} = 10\log_{10}\!\left(\frac{1}{1.060 \times 10^{-3}}\right) = 29.75\ \text{dB}$$
>
> **Step 2: Original $NR$ and office SPL**
> $$NR_1 = TL_{\text{comp},1} - 10\log_{10}\!\left(\frac{12.0\ \text{m}^2}{24.0\ \text{m}^2}\right) = 29.75 - (-3.01) = 32.76\ \text{dB}$$
> $$L_{p2,1} = 94.0 - 32.76 = 61.24\ \text{dB}$$
>
> **Step 3: Upgraded acoustic door ($42.0\ \text{dB}$)**
> $$\tau_{d2} = 10^{-42.0/10} = 6.310 \times 10^{-5}$$
> $$\bar{\tau}_2 = \frac{(10.0)(1.000 \times 10^{-5}) + (2.0)(6.310 \times 10^{-5})}{12.0} = \frac{2.262 \times 10^{-4}}{12.0} = 1.885 \times 10^{-5}$$
> $$TL_{\text{comp},2} = 10\log_{10}\!\left(\frac{1}{1.885 \times 10^{-5}}\right) = 47.25\ \text{dB}$$
> $$NR_2 = 47.25 - (-3.01) = 50.26\ \text{dB}, \qquad L_{p2,2} = 94.0 - 50.26 = 43.74\ \text{dB}$$
>
> > [!success] Answer
> > (a) The hollow-core door drags the $50\ \text{dB}$ wall down to $TL_{\text{comp}} = 29.8\ \text{dB}$; the resulting $NR$ is $32.8\ \text{dB}$ and the office level reaches $L_{p2} = 61.2\ \text{dB}$. (b) Upgrading only the door restores $TL_{\text{comp}} = 47.3\ \text{dB}$ and $NR = 50.3\ \text{dB}$, which cuts office noise by $17.5\ \text{dB}$ down to **$43.7\ \text{dB}$**.

---

## 6. Self-checks

> [!question]- 1. A sound level meter placed near a pump reads $82.0\ \text{dB}$ with the pump running and $80.5\ \text{dB}$ with the pump turned off. Can you reliably report the pump's standalone SPL from this test?
> > [!success]- Answer
> > No. The difference is only $82.0 - 80.5 = 1.5\ \text{dB}$, which is below the $3\ \text{dB}$ minimum threshold: background noise carries more acoustic energy than the pump itself, so small meter fluctuations cause large errors in the subtracted value.

> [!question]- 2. Why does a $3\ \text{m}$ tall concrete highway barrier reduce tire whine at $2000\ \text{Hz}$ much more effectively than diesel exhaust rumble at $125\ \text{Hz}$?
> > [!success]- Answer
> > Barrier attenuation depends on the Fresnel number $N = 2\delta/\lambda = 2f\delta/c$. At $2000\ \text{Hz}$, the wavelength ($0.17\ \text{m}$) is $16$ times shorter than at $125\ \text{Hz}$ ($2.74\ \text{m}$), making $N$ sixteen times larger and preventing high-frequency waves from diffracting easily into the shadow zone.

> [!question]- 3. A factory supervisor lines the walls and ceiling of a press shop with fiberglass baffles so that total room absorption increases by a factor of $4$. Why does an operator standing $0.6\ \text{m}$ from a press ($r_c = 1.8\ \text{m}$ after treatment) see much less than a $6\ \text{dB}$ drop in ear-level noise?
> > [!success]- Answer
> > At $r = 0.6\ \text{m} < r_c$, the operator stands inside the **direct field**, where sound arriving straight from the press dominates over reflected room sound. Room absorption lowers only the reverberant term $4/R$ and leaves the direct term $Q/(4\pi r^2)$ unchanged.

> [!question]- 4. A room has mean absorption coefficient $\bar{\alpha} = 0.45$. Does Sabine's equation overestimate or underestimate the true reverberation time compared with Norris-Eyring?
> > [!success]- Answer
> > Sabine overestimates $T_{60}$. Because $-\ln(1 - \bar{\alpha}) > \bar{\alpha}$ for all $\bar{\alpha} \in (0, 1)$, the Norris-Eyring denominator is larger ($-\ln(0.55) = 0.598$ vs. $\bar{\alpha} = 0.45$), so the true reverberation time is shorter than Sabine's value.

> [!question]- 5. A designer proposes stapling $25\ \text{mm}$ open-cell acoustic foam onto a thin drywall partition to stop conversation from leaking into the next office. Why will this largely fail?
> > [!success]- Answer
> > Lightweight porous foam is a **sound absorber**, not a sound barrier. It adds almost no surface mass $m_s$ and is air-permeable, so it raises $TL$ by less than $1\text{–}2\ \text{dB}$ even though it reduces echoes inside the room. Blocking transmission requires mass, airtightness, or a decoupled double-leaf cavity.

> [!question]- 6. If you double the receiving-room absorption $A_2$ without changing the common partition wall ($TL, S$ fixed), by how many decibels does the room-to-room Noise Reduction $NR$ increase?
> > [!success]- Answer
> > Since $NR = TL - 10\log_{10}(S/A_2) = TL + 10\log_{10}(A_2/S)$, doubling $A_2$ increases $NR$ by exactly $+10\log_{10}(2) = +3.01\ \text{dB}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Decibel arithmetic and occupational noise dose
- **Spot it:** asks for combined SPL of multiple machines, standalone machine SPL with background present, A-weighted sum from octave bands, or DOLE OSHS shift compliance.
- **3-Minute Steps:**
  1. Convert each dB level to relative energy $10^{L_i/10}$, add (or subtract $10^{L_{\text{tot}}/10} - 10^{L_{\text{bg}}/10}$), and take $10\log_{10}(\cdot)$.
  2. For A-weighting, add the band correction ($-26.2, -16.1, -8.6, -3.2, 0, +1.2, +1.0, -1.1\ \text{dB}$) to each octave band first, then energy-sum.
  3. For DOLE OSHS Rule 1074.02, compute $D = \sum C_i / T_i$ using $T = 8 / 2^{(L-90)/5}$ (or Table 8b: $90\to 8\ \text{h}$, $95\to 4\ \text{h}$, $100\to 2\ \text{h}$, $105\to 1\ \text{h}$); $D > 1$ fails.
- **Traps & conventions:** never add decibels linearly; check $L_{\text{tot}} - L_{\text{bg}} \ge 3\ \text{dB}$ before subtracting; DOLE OSHS uses a $5\ \text{dB}$ exchange rate (not the ISO/NIOSH $3\ \text{dB}$ rate).
- **Sanity check:** combining two levels always lands between the louder level and louder $+ 3.0\ \text{dB}$.

### Pattern 2: Outdoor point/line spreading and Maekawa barrier diffraction
- **Spot it:** gives source $L_W$, distance $d$, ground/directivity $Q$, air absorption $\alpha_{\text{atm}}$, or barrier height $h_b$ and distances $d_s, d_r$.
- **3-Minute Steps:**
  1. Compute $D_c = 10\log_{10} Q$ ($Q = 2$ on flat ground gives $+3.0\ \text{dB}$), $A_{\text{div}} = 20\log_{10}(d) + 11$, and $A_{\text{atm}} = \alpha_{\text{atm}} d / 1000$.
  2. For a barrier, compute $A, B, d$ by Pythagoras, then $\delta = A + B - d$, $\lambda = c/f$, $N = 2\delta/\lambda$, and $A_{\text{bar}} = 10\log_{10}(3 + 20N)$ (cap at $20\ \text{dB}$ per ISO 9613-2).
  3. Assemble $L_p = L_W + D_c - (A_{\text{div}} + A_{\text{atm}} + A_{\text{gr}} + A_{\text{bar}})$.
- **Traps & conventions:** use $-6\ \text{dB}$ per doubling for point sources and $-3\ \text{dB}$ per doubling for line sources; remember $\alpha_{\text{atm}}$ is in $\text{dB/km}$ so divide $d$ (in $\text{m}$) by $1000$.
- **Sanity check:** a grazing barrier ($\delta = 0$) gives $4.8\ \text{dB}$; higher frequency always yields larger $A_{\text{bar}}$.

### Pattern 3: Indoor sound field and critical distance
- **Spot it:** gives room dimensions, surface $\alpha_i$, source $L_W, Q$, and distance $r$, asking for indoor $L_p$, $r_c$, or noise reduction from added absorption.
- **3-Minute Steps:**
  1. Compute $S = \sum S_i$, $A = \sum S_i \alpha_i$, $\bar{\alpha} = A/S$, and $R = A/(1 - \bar{\alpha})$.
  2. Compute $r_c = \sqrt{QR/(16\pi)}$ to see whether the listener is in the direct ($r < r_c$) or reverberant ($r > r_c$) zone.
  3. Evaluate $L_p = L_W + 10\log_{10}\!\left(\frac{Q}{4\pi r^2} + \frac{4}{R}\right)$.
- **Traps & conventions:** when replacing an existing wall finish ($\alpha_{\text{old}}$) with acoustic panels ($\alpha_{\text{new}}$), the added absorption is $\Delta A = S_{\text{panel}}(\alpha_{\text{new}} - \alpha_{\text{old}})$, not $S_{\text{panel}}\alpha_{\text{new}}$.
- **Sanity check:** $R$ is always slightly larger than $A$; at $r = r_c$, $L_p$ exceeds the free-field level by $3.0\ \text{dB}$.

### Pattern 4: Reverberation time ($T_{60}$) via Sabine and Norris-Eyring
- **Spot it:** asks for $T_{60}$ of a room/hall or area of acoustic panels required to reach a target $T_{60}$.
- **3-Minute Steps:**
  1. Find room volume $V$, total surface area $S$, total absorption $A = \sum S_i \alpha_i$, and $\bar{\alpha} = A/S$.
  2. Pick the formula: Sabine $T_{60} = 0.161V/A$ (SI) or $0.049V/A$ (Imperial) when $\bar{\alpha} \le 0.20$; Norris-Eyring $T_{60} = 0.161V/[-S\ln(1 - \bar{\alpha})]$ when $\bar{\alpha} > 0.20$.
  3. For panel sizing, solve $A_{\text{req}} = 0.161V/T_{\text{target}}$, then $S_{\text{panel}} = (A_{\text{req}} - A_{\text{init}})/(\alpha_{\text{new}} - \alpha_{\text{old}})$.
- **Traps & conventions:** never mix SI ($0.161$) with $\text{ft}^3/\text{ft}^2$ ($0.049$); check whether the problem asks for Sabine or Norris-Eyring when $\bar{\alpha} > 0.20$.
- **Sanity check:** classrooms sit near $0.5\text{–}0.8\ \text{s}$; untreated concrete halls sit near $2\text{–}6\ \text{s}$; Norris-Eyring is always strictly less than Sabine.

### Pattern 5: Mass Law and composite-partition Noise Reduction ($NR$)
- **Spot it:** gives wall thickness/density (Mass Law), a wall with a door/window (composite $TL$), or asks for receiving-room SPL $L_{p2}$ given $L_{p1}, S, A_2$.
- **3-Minute Steps:**
  1. Single-leaf Mass Law: $m_s = \rho h$, then $TL_{\text{field}} = 20\log_{10}(f m_s) - 47.4\ \text{dB}$ (SI).
  2. Composite wall: convert each $TL_i$ to $\tau_i = 10^{-TL_i/10}$, compute $\bar{\tau} = (\sum S_i \tau_i)/(\sum S_i)$, and convert back $TL_{\text{comp}} = 10\log_{10}(1/\bar{\tau})$.
  3. Room-to-room level: $NR = TL_{\text{comp}} - 10\log_{10}(S/A_2)$ and $L_{p2} = L_{p1} - NR$.
- **Traps & conventions:** never area-average $TL$ in decibels directly; verify the sign in $NR = TL - 10\log_{10}(S/A_2)$ (higher $A_2$ increases $NR$).
- **Sanity check:** $TL_{\text{comp}}$ must lie strictly between the lowest and highest element $TL_i$, pulled sharply toward the weakest element.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units (SI / Imperial) | Source |
|---|---|---|---|
| Specific acoustic impedance | $Z_0 = p/u = \rho c$ | $\text{Pa}\cdot\text{s/m}$ (MKS rayl) | Kinsler & Frey Ch. 5 |
| Normal-incidence reflection & transmission | $R_I = \left(\dfrac{Z_2 - Z_1}{Z_2 + Z_1}\right)^2$; $T_I = 1 - R_I = \dfrac{4Z_1 Z_2}{(Z_1+Z_2)^2}$ | dimensionless | Kinsler & Frey Ch. 6 |
| Sound power & pressure levels | $L_W = 10\log_{10}(W/10^{-12})$; $L_p = 20\log_{10}(p_{\text{rms}}/20\times 10^{-6})$ | $\text{dB}$ | Bies & Hansen Ch. 1 |
| Decibel addition & background subtraction | $L_{\text{tot}} = 10\log_{10}\sum 10^{L_i/10}$; $L_s = 10\log_{10}(10^{L_{\text{tot}}/10}-10^{L_{\text{bg}}/10})$ | $\text{dB}$ | Bies & Hansen Ch. 1 |
| DOLE OSHS noise dose | $D = \sum (C_i / T_i) \le 1.0$; $T_i = 8 / 2^{(L_i - 90)/5}$ | dimensionless, $\text{h}$ | DOLE OSHS Rule 1074.02 |
| Outdoor propagation (ISO 9613-2) | $L_p = L_W + D_c - (A_{\text{div}} + A_{\text{atm}} + A_{\text{gr}} + A_{\text{bar}} + A_{\text{misc}})$ | $\text{dB}$ | ISO 9613-2 |
| Geometrical divergence & air absorption | $A_{\text{div}} = 20\log_{10}(d/1\ \text{m}) + 11$; $A_{\text{atm}} = \alpha_{\text{atm}} d / 1000$ | $\text{dB}$, $\text{m}$, $\text{dB/km}$ | ISO 9613-2 |
| Maekawa barrier diffraction | $\delta = A + B - d$; $N = 2\delta/\lambda$; $A_{\text{bar}} = 10\log_{10}(3 + 20N)$ ($\le 20\ \text{dB}$) | $\text{m}$, dimensionless, $\text{dB}$ | Bies & Hansen Ch. 5 |
| Total absorption & room constant | $A = \sum S_i \alpha_i = S\bar{\alpha}$; $R = \dfrac{S\bar{\alpha}}{1 - \bar{\alpha}} = \dfrac{A}{1 - \bar{\alpha}}$ | $\text{m}^2\text{ sabin}$, $\text{m}^2$ | Kinsler & Frey Ch. 12 |
| Indoor SPL & critical distance | $L_p = L_W + 10\log_{10}\!\left(\dfrac{Q}{4\pi r^2} + \dfrac{4}{R}\right)$; $r_c = \sqrt{\dfrac{QR}{16\pi}}$ | $\text{dB}$, $\text{m}$ | Beranek & Ver Ch. 7 |
| Sabine reverberation time | $T_{60} = \dfrac{0.161\, V}{A + 4mV}$ (SI); $T_{60} = \dfrac{0.049\, V}{A}$ (Imperial) | $\text{s}$, $\text{m}^3$, $\text{m}^2$ / $\text{ft}^3$, $\text{ft}^2$ | Kinsler & Frey Ch. 12 |
| Norris-Eyring reverberation time | $T_{60} = \dfrac{0.161\, V}{-S\ln(1 - \bar{\alpha}) + 4mV}$ (use when $\bar{\alpha} > 0.20$) | $\text{s}$ | ISO 3382-2 Annex A |
| Transmission Loss & Field Mass Law | $TL = 10\log_{10}(1/\tau)$; $TL_{\text{field}} \approx 20\log_{10}(f m_s) - 47.4$ (SI) | $\text{dB}$, $\text{Hz}$, $\text{kg/m}^2$ | Beranek & Ver Ch. 11 |
| Coincidence (critical) frequency | $f_c = \dfrac{c^2}{2\pi}\sqrt{\dfrac{m_s}{B_{\text{bend}}}} = \dfrac{c^2}{2\pi h}\sqrt{\dfrac{12\rho(1-\nu^2)}{E}}$ | $\text{Hz}$ | Beranek & Ver Ch. 11 |
| Double-leaf mass-air-mass resonance | $f_0 \approx 60\sqrt{\dfrac{1}{d_{\text{gap}}}\left(\dfrac{1}{m_1} + \dfrac{1}{m_2}\right)}$ | $\text{Hz}$, $\text{m}$, $\text{kg/m}^2$ | Bies & Hansen Ch. 7 |
| Composite $TL$ & Room Noise Reduction | $\bar{\tau} = \dfrac{\sum S_i \tau_i}{\sum S_i}$; $TL_{\text{comp}} = 10\log_{10}(1/\bar{\tau})$; $NR = TL - 10\log_{10}(S/A_2)$ | $\text{dB}$ | Egan Ch. 4 |

Constants: standard air at $20^\circ\text{C}$, $c = 343\ \text{m/s}$, $\rho = 1.21\ \text{kg/m}^3$, $Z_0 = 415\ \text{Pa}\cdot\text{s/m}$; $W_0 = 10^{-12}\ \text{W}$; $I_0 = 10^{-12}\ \text{W/m}^2$; $p_0 = 20\ \mu\text{Pa} = 2.0 \times 10^{-5}\ \text{Pa}$.

---

## Appendix B. Board traps

1. **Using $10\log_{10}$ for sound pressure:** $L_p$ uses **$20\log_{10}(p_{\text{rms}}/p_0)$** because intensity scales as $p_{\text{rms}}^2$; $10\log_{10}$ applies to power $W$ and intensity $I$.
2. **Confusing $L_W$ and $L_p$:** $L_W$ is a source property independent of room or distance; $L_p$ depends on distance, directivity $Q$, and room constant $R$.
3. **Subtracting background noise when $\Delta L < 3\ \text{dB}$:** if total SPL is less than $3\ \text{dB}$ above background, the measurement is dominated by background noise and cannot yield a reliable machine SPL.
4. **Point source ($-6\ \text{dB}$) vs. line source ($-3\ \text{dB}$):** applying $-6\ \text{dB}$ per doubling to a continuous highway or long steam header overestimates outdoor distance attenuation by a factor of two in dB.
5. **Forgetting the $20\ \text{dB}$ outdoor barrier cap:** Maekawa's formula grows unbounded with $N$, but ISO 9613-2 caps single-edge outdoor barrier attenuation at $20\ \text{dB}$ due to atmospheric scattering.
6. **Treating absorption panels as soundproofing:** porous baffles lower indoor reverberation and far-field SPL, but they do almost nothing to stop sound from passing through a wall into an adjacent room.
7. **Forgetting to subtract $\alpha_{\text{old}}$ when installing panels:** covering $S_{\text{panel}}$ of painted gypsum ($\alpha = 0.05$) with fiberglass ($\alpha = 0.85$) adds $S_{\text{panel}}(0.85 - 0.05) = 0.80 S_{\text{panel}}$, not $0.85 S_{\text{panel}}$.
8. **Using Sabine in dead rooms ($\bar{\alpha} > 0.20$):** Sabine stays non-zero even at $\bar{\alpha} = 1$; switch to Norris-Eyring when $\bar{\alpha} > 0.20$.
9. **Mixing SI and Imperial Sabine constants:** $0.161$ requires $V$ in $\text{m}^3$ and $A$ in $\text{m}^2\text{ sabin}$; $0.049$ requires $V$ in $\text{ft}^3$ and $A$ in $\text{ft}^2\text{ sabin}$.
10. **Area-averaging $TL$ in decibels:** for a composite wall with a door or window, always convert to linear transmittance $\tau_i = 10^{-TL_i/10}$ before area-averaging.
11. **Flipping the sign in $NR = TL - 10\log_{10}(S/A_2)$:** more receiving-room absorption $A_2$ makes the receiving room quieter and **increases** $NR$; larger common wall area $S$ lets more energy through and **decreases** $NR$.
12. **Confusing DOLE OSHS ($5\ \text{dB}$ exchange rate) with ISO/NIOSH ($3\ \text{dB}$):** Philippine DOLE OSHS Rule 1074.02 uses $90\ \text{dBA}$ for $8\ \text{h}$ with a $5\ \text{dB}$ exchange rate ($95\ \text{dBA}$ for $4\ \text{h}$), whereas NIOSH/ISO 1999 uses $85\ \text{dBA}$ with a $3\ \text{dB}$ equal-energy rate.

---

## Appendix C. Source index

**Authoritative engineering references and standards**

| Reference | Chapters / Clauses Used | Placed in |
|---|---|---|
| Kinsler, Frey, Coppens & Sanders, *Fundamentals of Acoustics* (4th ed., 2000) | Ch. 5 (plane waves, $Z_0$), Ch. 6 (boundary reflection/transmission), Ch. 12 (room acoustics, Sabine, Eyring, air absorption) | §1.1, §3.1–§3.2, §4.1–§4.3, Appendix A |
| Bies, Hansen & Howard, *Engineering Noise Control* (5th ed., 2018) | Ch. 1–2 (levels, decibels, weighting), Ch. 5 (outdoor propagation, Maekawa), Ch. 6 (room sound fields), Ch. 7 (partitions, double-leaf, composite $TL$) | §1.2–§1.3, §2.1–§2.3, §3.2–§3.3, §5.1–§5.3, Worked Examples 1–5, 8 |
| Beranek & Ver, *Noise and Vibration Control Engineering* (2nd ed., 2006) | Ch. 5 (barriers), Ch. 7 (indoor fields, $r_c$), Ch. 11 (Mass Law, coincidence frequency $f_c$, $NR$) | §2.3, §3.2, §5.1, §5.3, Worked Example 7 |
| Egan, *Architectural Acoustics* (2007) | Ch. 1 (directivity, barriers), Ch. 2 (absorption tables, NRC, $T_{60}$ targets), Ch. 4 (STC, composite walls, $NR$) | §1.3, §3.1, §4.3, §5.2–§5.3, Worked Examples 6, 8 |
| ISO 9613-2:1996 & ISO 3382-2:2008 | Outdoor attenuation budget ($A_{\text{div}}, A_{\text{atm}}, A_{\text{gr}}, A_{\text{bar}}$); Table 2 air absorption; Annex A Norris-Eyring | §2.2–§2.3, §4.2, Worked Examples 3, 4, 6 |
| ASTM E90 / E413 & ASTM C423 | Sound Transmission Loss ($TL$), Sound Transmission Class (STC), Noise Reduction Coefficient (NRC) | §3.1, §5.1–§5.2 |
| Philippine DOLE OSHS Rule 1074.02 (Table 8b) & NPCC MC 002 (1980) | Permissible occupational noise exposure ($90\ \text{dBA}$ / $8\ \text{h}$, $5\ \text{dB}$ exchange rate); outdoor community noise limits | §1.3, Worked Example 2, Appendix B |

**Figure index and specifications (`.webp` files in `Images/`)**

| Filename | Section | Content & Basis |
|---|---|---|
| `acoustics-01-impedance-and-a-weighting.webp` | §1.3 | Two-panel plot: (a) normal-incidence $R_I, T_I$ vs. $Z_2/Z_1$ marking Air/Water and Air/Concrete; (b) IEC 61672 A-, C-, and Z-weighting curves ($20\ \text{Hz}$ to $16\ \text{kHz}$). |
| `acoustics-02-outdoor-spreading-and-barrier.webp` | §2.3 | Two-panel figure: (a) outdoor distance attenuation for line vs. point sources with $1\ \text{kHz}$ and $4\ \text{kHz}$ air absorption; (b) Maekawa barrier diffraction schematic showing $A, B, d, \delta$, and shadow zone. |
| `acoustics-03-indoor-direct-reverberant.webp` | §3.3 | Semi-log plot of $L_p - L_W$ vs. distance $r$ for $Q = 2$ across untreated ($R = 18.6\ \text{m}^2$), treated ($R = 137\ \text{m}^2$), and highly absorbent ($R = 600\ \text{m}^2$) rooms, marking $r_{c1}, r_{c2}$, and free-field asymptote. |
| `acoustics-04-sabine-vs-eyring.webp` | §4.3 | Two-panel plot: (a) Sabine vs. Norris-Eyring $T_{60}$ vs. $\bar{\alpha}$ for $V = 504\ \text{m}^3, S = 453\ \text{m}^2$ showing live-room zone and anechoic limit; (b) $60\ \text{dB}$ decay curves for classroom, lecture hall, and concert hall targets. |
| `acoustics-05-transmission-loss-regions.webp` | §5.1 | Log-frequency $TL$ curve showing Regions I–IV (stiffness, resonance, Mass Law $+6\ \text{dB/octave}$, coincidence dip at $f_c$) for $12.7\ \text{mm}$ gypsum vs. a decoupled double-leaf wall with mass-air-mass resonance $f_0$. |

---

[^dole-vs-niosh]: Philippine DOLE OSHS Rule 1074.02 (modeled on OSHA 29 CFR 1910.95) sets a $90\ \text{dBA}$ 8-hour PEL with a $5\ \text{dB}$ exchange rate. International occupational standards (ISO 1999 and NIOSH) use an $85\ \text{dBA}$ 8-hour limit with a $3\ \text{dB}$ equal-energy exchange rate ($88\ \text{dBA}$ for $4\ \text{h}$, $91\ \text{dBA}$ for $2\ \text{h}$). Always apply DOLE OSHS Table 8b for Philippine statutory compliance and board-exam questions unless a problem explicitly specifies ISO/NIOSH.

[^indoor-imperial]: In Imperial units ($r$ in $\text{ft}$, $R$ in $\text{ft}^2$), the indoor SPL equation adds $+10.3\ \text{dB}$ (from $10\log_{10}(10.764\ \text{ft}^2/\text{m}^2) = 10.32\ \text{dB}$): $L_p = L_W + 10\log_{10}\!\left(\frac{Q}{4\pi r^2} + \frac{4}{R}\right) + 10.3\ \text{dB}$.

[^sabine-const]: Some older handbooks round the Sabine SI constant to $0.16\ \text{s/m}$ (from $c = 345\ \text{m/s}$) or $0.162\ \text{s/m}$ (from $c = 340\ \text{m/s}$), and the Imperial constant to $0.05\ \text{s/ft}$. Using $0.161$ (SI) and $0.049$ (Imperial) matches ISO 3382-2 and modern acoustics textbooks at $20^\circ\text{C}$ ($c = 343\ \text{m/s}$).

[^mass-law-const]: Normal-incidence Mass Law uses $-42.4\ \text{dB}$ in SI ($-28.5\ \text{dB}$ in Imperial); field-incidence Mass Law (diffuse room sound, integrated to $78^\circ$) subtracts $5\ \text{dB}$ to give $-47.4\ \text{dB}$ in SI ($-33.5\ \text{dB}$ in Imperial). Some textbooks quote $-47.3\ \text{dB}$ or $-48\ \text{dB}$ depending on the assumed air density $\rho c$ ($400$ vs. $415\ \text{rayl}$).
