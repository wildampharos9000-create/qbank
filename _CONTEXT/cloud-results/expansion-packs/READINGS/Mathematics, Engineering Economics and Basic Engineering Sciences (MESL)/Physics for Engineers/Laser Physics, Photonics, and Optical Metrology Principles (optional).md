---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Waves, sound, optics & modern physics"
subtopic:
  - "Laser physics & photonics"
  - "Optical metrology"
concepts:
  - "Stimulated emission and population inversion"
  - "Optical resonators and longitudinal modes"
  - "Gaussian beam propagation and laser safety"
  - "Optical fibers, numerical aperture, and waveguides"
  - "Semiconductor emitters and photodiodes"
  - "Laser interferometry, optical flats, and velocimetry"
board-subject: MESL
status: unread
optional: true
sources:
  - "Saleh & Teich, Fundamentals of Photonics, 3rd ed. (Wiley, 2019)"
  - "Hecht, Optics, 5th ed. (Pearson, 2017)"
  - "Silfvast, Laser Fundamentals, 2nd ed. (Cambridge, 2004)"
  - "Hariharan, Basics of Interferometry, 2nd ed. (Academic Press, 2007)"
  - "NIST Engineering Metrology Toolbox (Modified Edlen and Ciddor air refractive index models)"
  - "IEC 60825-1:2014 / ANSI Z136.1 (Safety of Laser Products)"
tags:
  - laser-physics
  - photonics
  - gaussian-beams
  - optical-fibers
  - photodiodes
  - optical-metrology
  - interferometry
  - ldv
  - optional
needs:
  - "[[Geometric and Physical Optics, Wave Interference, and Modern Physics]]"
---

# Laser Physics, Photonics, and Optical Metrology Principles (optional)

> [!abstract] Overview
> - **Laser physics and optical cavities:** absorption, spontaneous emission, and stimulated emission; Boltzmann thermal equilibrium and why population inversion requires 3-level or 4-level pumping; Fabry-Perot optical resonators, free spectral range, threshold gain, and cavity stability.
> - **Gaussian beams, coherence, and laser safety:** beam waist, Rayleigh range, far-field divergence, beam quality factor $M^2$, focused spot size in laser machining, temporal and spatial coherence, industrial laser families, pulsed peak power, and IEC 60825-1 / ANSI Z136.1 safety classes and optical density.
> - **Photonics, optical fibers, and optoelectronics:** step-index fiber guidance by total internal reflection, numerical aperture, V-number and single-mode cutoff, decibel link power budgets, modal and chromatic dispersion, semiconductor bandgaps, LEDs vs. laser diodes, and photodiode responsivity.
> - **Optical metrology:** Michelson and heterodyne laser displacement interferometry, environmental air-index compensation (Edlén/Ciddor sensitivities), Abbe offset error, optical flats and Newton's rings, time-of-flight LiDAR, and crossed-beam Laser Doppler Velocimetry (LDV).

**Sources.** B. E. A. Saleh and M. C. Teich, *Fundamentals of Photonics*, 3rd ed. (cited as Saleh & Teich); E. Hecht, *Optics*, 5th ed. (cited as Hecht); W. T. Silfvast, *Laser Fundamentals*, 2nd ed. (cited as Silfvast); P. Hariharan, *Basics of Interferometry*, 2nd ed. (cited as Hariharan); NIST Engineering Metrology Toolbox refractive index of air documentation (cited as NIST Edlén-Ciddor); and IEC 60825-1:2014 / ANSI Z136.1 laser safety standards (cited as IEC 60825-1).

**How to read this pack.** Sections 1 and 2 build the physics of laser light from quantized atomic transitions and standing waves inside an optical cavity, then track how a real laser beam focuses and propagates in space. Section 3 applies total internal reflection and semiconductor photon absorption to optical fibers and optoelectronic sensors. Section 4 puts coherent light to work in precision mechanical measurement, covering displacement interferometry, surface flatness inspection, and non-contact flow velocimetry. Worked examples follow each governing relation, followed by folded self-checks and a 3-minute solving guide.

**Assumed background.** Speed of light $c$, refractive index $n$, Snell's law, total internal reflection, double-slit and thin-film interference, diffraction, Rayleigh resolution, Planck photon energy $E = hf = hc/\lambda$, and quantized atomic energy levels from [[Geometric and Physical Optics, Wave Interference, and Modern Physics]]; standing waves and Doppler shifts from [[Oscillations, Mechanical Waves, and Sound]]; Boltzmann thermal energy $k_B T$ from [[Heat, Kinetic Theory, and Thermodynamics (Physics Level)]]; and logarithms and decibels from [[Algebra and Equations]].

---

## 1. Light-matter interaction, population inversion, and laser oscillation

### 1.1 Absorption, spontaneous emission, and stimulated emission

In [[Geometric and Physical Optics, Wave Interference, and Modern Physics]], atoms exchange energy with electromagnetic radiation in discrete packets of energy $\Delta E = E_2 - E_1 = hf = hc/\lambda_0$. When an optical wave of frequency $f$ passes through a medium whose atoms have two energy levels $E_1$ (lower) and $E_2$ (upper), three radiative transitions occur simultaneously *(Saleh & Teich, Ch. 14; Silfvast, Ch. 6)*:

- **Stimulated absorption:** an atom in $E_1$ absorbs a photon of energy $hf$ and jumps to $E_2$. The rate per unit volume is proportional to the lower-level population density $N_1$ and the spectral energy density $u(f)$, written as $R_{12} = B_{12} N_1 u(f)$.
- **Spontaneous emission:** an excited atom in $E_2$ drops to $E_1$ on its own after a mean radiative lifetime $\tau_{\text{sp}} = 1/A_{21}$. The emitted photon has random phase, polarization, and direction. Its rate is $R_{\text{sp}} = A_{21} N_2$. Ordinary incandescent lamps and LEDs operate in this regime.
- **Stimulated emission:** an incident photon of energy $hf$ perturbs an already-excited atom in $E_2$ and triggers it to drop to $E_1$, releasing a second photon that matches the incident photon in **frequency, phase, polarization, and propagation direction**. Its rate is $R_{21} = B_{21} N_2 u(f)$.

> [!info] Stimulated emission
> **Stimulated emission** is the coherent radiative transition in which an incoming photon of energy $hf = E_2 - E_1$ induces an excited atom to emit a second photon identical in wavelength, phase, polarization, and direction.
>
> Because one incoming photon leaves the interaction as two coherent photons, stimulated emission provides true optical amplification (Light Amplification by Stimulated Emission of Radiation, or LASER).
>
> Rate: $R_{21} = B_{21} N_2 u(f)$
>
> *(Saleh & Teich, Ch. 14)*

Albert Einstein showed from thermal-equilibrium blackbody balance that the Einstein coefficients for non-degenerate levels ($g_1 = g_2 = 1$) satisfy $B_{12} = B_{21}$ and:

$$\frac{A_{21}}{B_{21}} = \frac{8\pi h f^3}{c^3}$$

Because $B_{12} = B_{21}$, net optical amplification occurs only when stimulated emission outpaces absorption, meaning $R_{21} > R_{12}$, which requires **$N_2 > N_1$** (more generally, $N_2 / g_2 > N_1 / g_1$ when degeneracies differ).

In thermal equilibrium at absolute temperature $T$, the Boltzmann distribution sets the ratio of upper-level to lower-level populations *(Silfvast, Ch. 6)*:

$$\frac{N_2}{N_1} = \frac{g_2}{g_1} \exp\!\left(-\frac{E_2 - E_1}{k_B T}\right) = \frac{g_2}{g_1} \exp\!\left(-\frac{hf}{k_B T}\right)$$

where $k_B = 1.381 \times 10^{-23}\ \text{J/K} = 8.617 \times 10^{-5}\ \text{eV/K}$. For any visible or near-infrared optical transition ($hf \approx 1\ \text{to}\ 3\ \text{eV}$) at room temperature ($k_B T \approx 0.0259\ \text{eV}$), the ratio $hf/(k_B T)$ exceeds $40$, so $N_2 / N_1 < 10^{-17}$. A medium in thermal equilibrium always absorbs optical light rather than amplifying it.

> [!tip] Quick fact
> - **Boltzmann barrier:** at $T = 300\ \text{K}$, thermal energy is $k_B T \approx 0.0259\ \text{eV}$, whereas a visible or near-IR photon carries $1.1\ \text{to}\ 3.1\ \text{eV}$. Thermal equilibrium therefore gives $N_2 \ll N_1$, so optical amplification is impossible without external pumping *(Saleh & Teich, Ch. 14)*.
> - **Einstein $A/B$ scaling:** the ratio $A_{21}/B_{21} \propto f^3$ grows rapidly at short wavelengths, which makes ultraviolet and X-ray lasers far harder to pump than infrared lasers *(Silfvast, Ch. 6)*.

### 1.2 Population inversion and 3-level vs. 4-level pumping schemes

To achieve **$N_2 > N_1$** (a **population inversion**), an external energy source called a **pump** (electrical discharge, flashlamp, diode laser array, or chemical reaction) must drive atoms out of thermal equilibrium.

A pure **2-level** optical system cannot reach steady-state inversion under optical pumping. Once pumping pushes $N_2$ up to equal $N_1$, the pump's own stimulated emission rate equals its absorption rate ($B_{21} N_2 = B_{12} N_1$), so the medium becomes transparent and saturates at $N_2 = N_1$. Practical lasers resolve this by adding at least one extra energy level so that pumping and lasing occur on different transitions *(Hecht, Ch. 13; Silfvast, Ch. 9)*:

- **3-level laser (for example, ruby $\text{Cr}^{3+}:\text{Al}_2\text{O}_3$ at $694.3\ \text{nm}$):** the pump excites atoms from ground state $E_1$ to a short-lived upper band $E_3$. Atoms drop rapidly without radiation into a long-lived **metastable** upper laser level $E_2$ ($\tau \sim \text{ms}$), where they accumulate. Because the lower laser level is the heavily populated ground state $E_1$, more than $50\%$ of all active ions must be lifted out of $E_1$ just to reach $N_2 = N_1$. This forces a high pump threshold and normally restricts 3-level lasers to pulsed operation.
- **4-level laser (for example, Nd:YAG at $1064\ \text{nm}$ or He-Ne at $632.8\ \text{nm}$):** atoms are pumped from ground state $E_0$ to $E_3$, decay rapidly to the metastable upper laser level $E_2$, and lase down to an intermediate lower laser level $E_1$ that sits well above $E_0$ ($E_1 - E_0 \gg k_B T$). Because $E_1$ is thermally empty and drains rapidly back to $E_0$, $N_1 \approx 0$ at all times. Even a tiny population in $E_2$ produces $N_2 > N_1$. Continuous-wave (CW) operation then runs at low pump power.

### 1.3 Optical resonators, threshold gain, and longitudinal modes

An inverted gain medium alone acts only as a single-pass optical amplifier. To turn it into a self-sustaining oscillator with a narrow, directional beam, the medium is placed between two facing mirrors forming a **Fabry-Perot optical resonator** of length $L$ with power reflectances $R_1$ (typically $R_1 \ge 0.995$, the high reflector) and $R_2$ (the partially transmissive output coupler) *(Saleh & Teich, Ch. 11 and 16)*.

As a wave of intensity $I$ makes one round trip of length $2L$ through a medium with small-signal gain coefficient $\gamma$ ($\text{m}^{-1}$) and distributed internal loss coefficient $\alpha_i$ (scattering and host absorption, $\text{m}^{-1}$), its intensity multiplies by $R_1 R_2 \exp[2(\gamma - \alpha_i)L]$. Oscillation starts when round-trip gain equals round-trip loss, which defines the **threshold gain coefficient** $\gamma_{\text{th}}$:

$$R_1 R_2 \exp\!\left[2(\gamma_{\text{th}} - \alpha_i)L\right] = 1 \implies \gamma_{\text{th}} = \alpha_i + \frac{1}{2L}\ln\!\left(\frac{1}{R_1 R_2}\right)$$

Only wavelengths that form constructive standing waves inside the resonator survive repeated reflections. Just like the standing waves on a fixed string in [[Oscillations, Mechanical Waves, and Sound]], the round-trip optical path length $2nL$ must equal an integer multiple $q$ of the vacuum wavelength $\lambda_0$:

$$2nL = q\lambda_0 \implies f_q = q\,\frac{c}{2nL} \qquad (q = 1, 2, 3, \dots)$$

Adjacent **longitudinal modes** are equally spaced in frequency by the **free spectral range (FSR)**:

$$\Delta f_{\text{FSR}} = \frac{c}{2nL}, \qquad \Delta\lambda_{\text{FSR}} = \frac{\lambda_0^2}{2nL}$$

Any longitudinal mode whose frequency falls inside the gain medium's spectral bandwidth where $\gamma(f) > \gamma_{\text{th}}$ will oscillate.

For the bouncing beam to stay trapped inside the cavity without walking off the mirror edges, two spherical mirrors of radii of curvature $R_{c1}$ and $R_{c2}$ (positive for concave toward the cavity, $\infty$ for flat) must satisfy the **resonator stability criterion** *(Saleh & Teich, Ch. 11)*:

$$0 \le g_1 g_2 \le 1, \qquad g_1 = 1 - \frac{L}{R_{c1}}, \qquad g_2 = 1 - \frac{L}{R_{c2}}$$

![[phys2-laser-01-pumping-and-cavity.webp|580]]
*Population inversion and optical cavity modes. Panel (a) contrasts 3-level pumping (requiring over half of ground-state atoms to be excited) with 4-level pumping (where rapid draining of $E_1$ keeps $N_1 \approx 0$). Panel (b) shows discrete longitudinal Fabry-Perot modes spaced by $\Delta f_{\text{FSR}} = c/(2nL)$ oscillating wherever the gain profile exceeds $\gamma_{\text{th}}$.*

> [!tip] Quick fact
> - **Three ingredients of a laser:** an active gain medium capable of population inversion, an external pump source, and an optical resonator providing positive feedback *(Hecht, Ch. 13)*.
> - **Standing-wave cavity spacing:** doubling the cavity length $L$ halves the longitudinal mode spacing $\Delta f_{\text{FSR}} = c/(2nL)$ and fits twice as many modes under the same gain curve *(Saleh & Teich, Ch. 11)*.

> [!example] Worked Example 1. Thermal population ratio, cavity mode spacing, and threshold gain
> An Nd:YAG solid-state laser rod ($n = 1.82$, length $L = 15.0\ \text{cm}$) emits at vacuum wavelength $\lambda_0 = 1064\ \text{nm}$. Its internal loss coefficient is $\alpha_i = 0.005\ \text{cm}^{-1}$, the rear mirror has reflectance $R_1 = 0.998$, and the output coupler has reflectance $R_2 = 0.90$. (a) Find the Boltzmann population ratio $N_2 / N_1$ at $T = 300\ \text{K}$ assuming equal degeneracies ($g_1 = g_2$). (b) Find the longitudinal mode spacing $\Delta f_{\text{FSR}}$ and wavelength spacing $\Delta\lambda_{\text{FSR}}$. (c) Compute the threshold gain coefficient $\gamma_{\text{th}}$. *(Adapted from Saleh & Teich, Ch. 14 and 16)*
>
> **Basis:** $c = 2.998 \times 10^8\ \text{m/s}$, $h = 6.626 \times 10^{-34}\ \text{J}\cdot\text{s}$, $k_B = 1.381 \times 10^{-23}\ \text{J/K}$; uniform rod filling the cavity length $L$.
>
> **Step 1. Photon energy and thermal Boltzmann ratio.**
> $$E = \frac{hc}{\lambda_0} = \frac{(6.626 \times 10^{-34}\ \text{J}\cdot\text{s})(2.998 \times 10^8\ \text{m/s})}{1064 \times 10^{-9}\ \text{m}} = 1.867 \times 10^{-19}\ \text{J} = 1.165\ \text{eV}$$
> $$\frac{E}{k_B T} = \frac{1.867 \times 10^{-19}\ \text{J}}{(1.381 \times 10^{-23}\ \text{J/K})(300\ \text{K})} = 45.07$$
> $$\frac{N_2}{N_1} = e^{-45.07} = 2.66 \times 10^{-20}$$
>
> **Step 2. Longitudinal mode spacing (FSR).**
> $$\Delta f_{\text{FSR}} = \frac{c}{2nL} = \frac{2.998 \times 10^8\ \text{m/s}}{2(1.82)(0.150\ \text{m})} = 5.491 \times 10^8\ \text{Hz} = 549.1\ \text{MHz}$$
> $$\Delta\lambda_{\text{FSR}} = \frac{\lambda_0^2}{2nL} = \frac{(1064 \times 10^{-9}\ \text{m})^2}{2(1.82)(0.150\ \text{m})} = 2.073 \times 10^{-12}\ \text{m} = 2.073\ \text{pm}$$
>
> **Step 3. Threshold gain coefficient.**
> $$\gamma_{\text{th}} = \alpha_i + \frac{1}{2L}\ln\!\left(\frac{1}{R_1 R_2}\right) = 0.005\ \text{cm}^{-1} + \frac{1}{2(15.0\ \text{cm})}\ln\!\left(\frac{1}{(0.998)(0.90)}\right)$$
> $$\gamma_{\text{th}} = 0.005\ \text{cm}^{-1} + 0.00358\ \text{cm}^{-1} = 0.00858\ \text{cm}^{-1} = 0.858\ \text{m}^{-1}$$
>
> > [!success] Answer
> > (a) $N_2 / N_1 = 2.66 \times 10^{-20}$ (confirming zero thermal inversion); (b) $\Delta f_{\text{FSR}} = 549.1\ \text{MHz}$ ($\Delta\lambda_{\text{FSR}} = 2.073\ \text{pm}$); (c) $\gamma_{\text{th}} = 0.00858\ \text{cm}^{-1}$ ($0.858\ \text{m}^{-1}$).

---

## 2. Gaussian beam propagation, coherence, and laser types

### 2.1 Gaussian beam waist, Rayleigh range, and focusing

Unlike an idealized geometric ray from [[Geometric and Physical Optics, Wave Interference, and Modern Physics]], a real laser beam cannot focus to a zero-width point or stay collimated forever. Diffraction forces the beam to pinch down to a minimum radius called the **beam waist** $w_0$ and then spread smoothly along the propagation axis $z$.

For the fundamental transverse mode (**$\text{TEM}_{00}$**), the radial irradiance $I(r, z)$ follows a Gaussian bell curve *(Saleh & Teich, Ch. 3; Silfvast, Ch. 11)*:

$$I(r, z) = I_0(z)\exp\!\left(-\frac{2r^2}{w(z)^2}\right), \qquad P_{\text{total}} = \frac{\pi w_0^2}{2}\,I_0(0)$$

where $w(z)$ is the **beam radius** at which irradiance falls to $1/e^2 \approx 13.5\%$ of its on-axis peak $I_0(z)$ (and electric field amplitude falls to $1/e \approx 36.8\%$). A circle of radius $r = w(z)$ contains **$86.5\%$** of the total beam power.

As the beam travels away from its waist at $z = 0$, its radius expands hyperbolically according to:

$$w(z) = w_0\sqrt{1 + \left(\frac{z}{z_R}\right)^2}, \qquad z_R = \frac{\pi w_0^2}{\lambda}$$

Here **$z_R$** is the **Rayleigh range**, the distance from the waist where the beam radius grows by $\sqrt{2}$ (and the cross-sectional area doubles). The zone from $-z_R$ to $+z_R$ is the **confocal parameter** (depth of focus) $b = 2z_R$, inside which the beam stays nearly collimated. Far beyond the Rayleigh range ($z \gg z_R$), the beam spreads linearly with **far-field half-angle divergence**:

$$\theta_0 = \frac{\lambda}{\pi w_0} \qquad (\text{radians, ideal } \text{TEM}_{00})$$

Real industrial lasers carry higher-order transverse modes that diverge faster than a pure $\text{TEM}_{00}$ beam. The dimensionless **beam quality factor $M^2 \ge 1$** ($M^2 = 1$ for an ideal diffraction-limited Gaussian beam; $1.05\ \text{to}\ 1.3$ for single-mode fiber lasers; $2\ \text{to}\ 10+$ for high-power multimode lasers) scales divergence and focused spot diameter directly. When a collimated beam of diameter $D = 2w_{\text{lens}}$ passes through a focusing lens of focal length $f$, the **minimum focused spot diameter** $d_{\min} = 2w_0$ is *(Silfvast, Ch. 11)*:

$$d_{\min} = \frac{4 M^2 \lambda f}{\pi D}, \qquad z_R = \frac{\pi w_0^2}{M^2 \lambda}, \qquad \theta_0 = \frac{M^2 \lambda}{\pi w_0}$$

Notice the direct engineering trade-off in laser cutting and welding: a shorter wavelength ($\lambda = 1.064\ \mu\text{m}$ fiber laser vs. $10.6\ \mu\text{m}$ $\text{CO}_2$ laser) or a wider input beam $D$ focuses to a smaller spot $d_{\min}$ with much higher power density, at the cost of a shallower Rayleigh depth of focus $z_R \propto w_0^2 / \lambda$.

![[phys2-laser-02-gaussian-beam-profile.webp|580]]
*Gaussian $\text{TEM}_{00}$ beam geometry. Panel (a) shows the hyperbolic beam envelope $w(z)$, Rayleigh range $z_R$ where $w = \sqrt{2}\,w_0$, confocal parameter $b = 2z_R$, and far-field asymptote $\theta_0 = \lambda/(\pi w_0)$. Panel (b) plots the normalized radial irradiance profile $I(r)/I_0 = \exp(-2r^2/w^2)$, where $86.5\%$ of total power lies within $r \le w$.*

> [!tip] Quick fact
> - **Gaussian beam radius convention:** $w(z)$ is measured at the $1/e^2$ ($13.5\%$) irradiance contour and contains $86.5\%$ of the beam power; full width at half maximum is $\text{FWHM} = 1.177\,w$ *(Saleh & Teich, Ch. 3)*.
> - **Beam quality $M^2$:** $M^2 = 1$ is the theoretical diffraction limit; every real beam has $M^2 \ge 1$, and both focused spot diameter and divergence scale linearly with $M^2$ *(Silfvast, Ch. 11)*.

### 2.2 Temporal and spatial coherence

Section 3.1 of [[Geometric and Physical Optics, Wave Interference, and Modern Physics]] noted that interference fringes require coherent waves. Laser physics quantifies coherence along two independent axes *(Hecht, Ch. 12; Saleh & Teich, Ch. 12)*:

- **Temporal coherence** measures how long a wave maintains a predictable phase along its propagation direction. A source with spectral frequency width $\Delta f$ (or wavelength spread $\Delta\lambda$) has **coherence time** $\tau_c$ and **coherence length** $L_c$:
  $$\tau_c \approx \frac{1}{\Delta f}, \qquad L_c = c\tau_c \approx \frac{\lambda_0^2}{\Delta\lambda}$$
  Interference fringes remain visible in an interferometer only when the optical path difference $\Delta\text{OPD}$ stays smaller than $L_c$. White sunlight ($\Delta\lambda \approx 300\ \text{nm}$) has $L_c \approx 1\ \mu\text{m}$; an LED ($\Delta\lambda \approx 40\ \text{nm}$) has $L_c \approx 10\ \text{to}\ 20\ \mu\text{m}$; a frequency-stabilized He-Ne laser ($\Delta f \approx 1\ \text{MHz}$) reaches $L_c \approx 300\ \text{m}$.
- **Spatial coherence** measures phase correlation across the wavefront perpendicular to propagation. High spatial coherence lets a single-mode laser focus to a diffraction-limited spot $d_{\min} \sim \lambda$, whereas an extended filament lamp cannot be focused smaller than its geometric image.

### 2.3 Engineering laser families, pulsed power, and laser safety

Mechanical and manufacturing engineers encounter five main laser families *(Silfvast, Ch. 14–15; Saleh & Teich, Ch. 16)*:

| Laser type | Active medium | Wavelength $\lambda_0$ | Typical regime | Common engineering uses |
|---|---|---|---|---|
| **He-Ne** | Helium-neon gas (4-level) | $632.8\ \text{nm}$ (red) | CW, $0.5\ \text{to}\ 50\ \text{mW}$ | Laser interferometry, alignment, holography |
| **$\text{CO}_2$** | $\text{CO}_2$-$\text{N}_2$-He gas (4-level) | $10.6\ \mu\text{m}$ (far-IR) | CW or pulsed, $\text{W}$ to $20\ \text{kW}$ | Non-metal cutting (acrylic, wood), thick-plate cutting |
| **Nd:YAG** | $\text{Nd}^{3+}$ in YAG crystal (4-level) | $1064\ \text{nm}$ ($532\ \text{nm}$ doubled) | CW or Q-switched | Welding, marking, drilling, LDV ($532\ \text{nm}$) |
| **Yb-Fiber** | $\text{Yb}^{3+}$-doped silica fiber | $1060\ \text{to}\ 1080\ \text{nm}$ | CW or pulsed, up to $100\ \text{kW}$ | Sheet-metal cutting, additive manufacturing (SLM/DMLS) |
| **Diode (LD)** | GaAs / InGaAsP p-n junction | $405\ \text{nm}$ to $1650\ \text{nm}$ | CW or modulated | Fiber telecom, LiDAR, optical pumps, barcode scanners |

In **Q-switching** (quality-factor switching), an intra-cavity shutter blocks oscillation while the pump stores large energy in the upper level, then opens abruptly to dump the stored energy in a nanosecond pulse ($\tau_p \sim 1\ \text{to}\ 50\ \text{ns}$). For a pulse train of pulse energy $E_p$, pulse duration $\tau_p$, and repetition rate $f_{\text{rep}}$:

$$P_{\text{peak}} = \frac{E_p}{\tau_p}, \qquad P_{\text{avg}} = E_p f_{\text{rep}}, \qquad \text{Duty cycle} = \tau_p f_{\text{rep}}$$

Even a modest $100\ \text{W}$ average-power Q-switched laser reaches megawatt peak powers capable of vaporizing steel cleanly with minimal heat-affected zone.

Because a collimated visible or near-infrared laser ($400\ \text{to}\ 1400\ \text{nm}$, the **retinal hazard region**) is focused by the human eye's lens onto a $\sim 20\ \mu\text{m}$ retinal spot, ocular irradiance can exceed corneal irradiance by $10^5\times$. International standard **IEC 60825-1** (and US **ANSI Z136.1**) assigns laser safety classes by Accessible Emission Limit (AEL) *(IEC 60825-1)*:

| Class | CW visible limit ($400\ \text{to}\ 700\ \text{nm}$) | Hazard level & engineering controls |
|---|---|---|
| **Class 1 / 1M** | $\le 0.39\ \text{mW}$ (at $500\ \text{to}\ 700\ \text{nm}$) | Safe under normal use (enclosed machines); 1M hazardous only with binoculars/loupes |
| **Class 2 / 2M** | $\le 1\ \text{mW}$ (visible only) | Safe for brief accidental exposure ($\le 0.25\ \text{s}$ blink reflex); do not stare |
| **Class 3R** | $1\ \text{to}\ 5\ \text{mW}$ | Low-risk eye hazard on direct intrabeam viewing; alignment lasers and pointers |
| **Class 3B** | $5\ \text{to}\ 500\ \text{mW}$ (all $\lambda > 315\ \text{nm}$) | Direct beam and specular reflections cause immediate eye injury; protective eyewear required |
| **Class 4** | $> 500\ \text{mW}$ CW | Direct beam, diffuse reflections, skin burns, and fire hazard; interlocks, enclosures, eyewear |

Laser safety eyewear is rated by **Optical Density (OD)** at the specific operating wavelength $\lambda$, comparing incident beam irradiance $I_0$ against the Maximum Permissible Exposure ($\text{MPE}$):

$$\text{OD}(\lambda) = \log_{10}\!\left(\frac{I_0}{I_{\text{transmitted}}}\right), \qquad \text{OD}_{\text{req}} \ge \log_{10}\!\left(\frac{I_0}{\text{MPE}}\right)$$

An $\text{OD}\ 5$ filter attenuates beam irradiance by a factor of $10^5$ ($T = 10^{-5}$).

> [!example] Worked Example 2. Laser cutting spot size, Q-switched peak power, and safety eyewear OD
> A $12.0\ \text{mm}$ diameter collimated beam enters a $f = 150\ \text{mm}$ focusing lens. (a) Compare the minimum focused spot diameter $d_{\min}$ for a Yb-fiber laser ($\lambda = 1064\ \text{nm}$, $M^2 = 1.1$) and a $\text{CO}_2$ laser ($\lambda = 10.6\ \mu\text{m}$, $M^2 = 1.2$), and find the Rayleigh range $z_R$ of the focused fiber beam. (b) If the fiber laser is Q-switched at $f_{\text{rep}} = 20\ \text{kHz}$ with pulse energy $E_p = 5.0\ \text{mJ}$ and duration $\tau_p = 10\ \text{ns}$, find $P_{\text{peak}}$, $P_{\text{avg}}$, and peak irradiance over the focused spot. (c) For a $100\ \text{W}$ CW $1064\ \text{nm}$ beam of diameter $1.0\ \text{cm}$ and $\text{MPE} = 5.0\ \text{mW/cm}^2$, find the minimum eyewear Optical Density. *(Silfvast, Ch. 11; IEC 60825-1)*
>
> **Basis:** Diffraction-limited focusing formula $d_{\min} = 4M^2\lambda f / (\pi D)$; top-hat average irradiance over spot area $A = \pi w_0^2$ in part (b).
>
> **Step 1. Focused spot diameters and Rayleigh range.**
> $$d_{\min,\text{fiber}} = \frac{4(1.1)(1064 \times 10^{-9}\ \text{m})(0.150\ \text{m})}{\pi(0.0120\ \text{m})} = 1.863 \times 10^{-5}\ \text{m} = 18.63\ \mu\text{m}$$
> $$w_{0,\text{fiber}} = \frac{d_{\min,\text{fiber}}}{2} = 9.31\ \mu\text{m}$$
> $$z_{R,\text{fiber}} = \frac{\pi w_{0,\text{fiber}}^2}{M^2 \lambda} = \frac{\pi(9.31 \times 10^{-6}\ \text{m})^2}{(1.1)(1064 \times 10^{-9}\ \text{m})} = 2.33 \times 10^{-4}\ \text{m} = 0.233\ \text{mm}$$
> $$d_{\min,\text{CO}_2} = \frac{4(1.2)(10.6 \times 10^{-6}\ \text{m})(0.150\ \text{m})}{\pi(0.0120\ \text{m})} = 2.025 \times 10^{-4}\ \text{m} = 202.5\ \mu\text{m}$$
>
> **Step 2. Q-switched peak power, average power, and peak irradiance.**
> $$P_{\text{peak}} = \frac{E_p}{\tau_p} = \frac{5.0 \times 10^{-3}\ \text{J}}{10 \times 10^{-9}\ \text{s}} = 5.0 \times 10^5\ \text{W} = 500\ \text{kW}$$
> $$P_{\text{avg}} = E_p f_{\text{rep}} = (5.0 \times 10^{-3}\ \text{J})(20 \times 10^3\ \text{Hz}) = 100\ \text{W}$$
> $$I_{\text{peak}} = \frac{P_{\text{peak}}}{\pi w_0^2} = \frac{5.0 \times 10^5\ \text{W}}{\pi(9.31 \times 10^{-4}\ \text{cm})^2} = 1.84 \times 10^{11}\ \text{W/cm}^2$$
>
> **Step 3. Required Optical Density (OD).**
> $$I_{\text{CW}} = \frac{P_{\text{CW}}}{\pi (d/2)^2} = \frac{100\ \text{W}}{\pi(0.50\ \text{cm})^2} = 127.3\ \text{W/cm}^2$$
> $$\text{OD}_{\text{req}} = \log_{10}\!\left(\frac{127.3\ \text{W/cm}^2}{5.0 \times 10^{-3}\ \text{W/cm}^2}\right) = \log_{10}(25{,}465) = 4.41 \implies \text{specify } \text{OD}\ 5+$$
>
> > [!success] Answer
> > (a) $d_{\min,\text{fiber}} = 18.63\ \mu\text{m}$ ($z_R = 0.233\ \text{mm}$) vs. $d_{\min,\text{CO}_2} = 202.5\ \mu\text{m}$ (nearly $11\times$ wider); (b) $P_{\text{peak}} = 500\ \text{kW}$, $P_{\text{avg}} = 100\ \text{W}$, $I_{\text{peak}} = 1.84 \times 10^{11}\ \text{W/cm}^2$; (c) $\text{OD}_{\text{req}} = 4.41$, so specify eyewear rated at least **OD 5** at $1064\ \text{nm}$.

---

## 3. Photonics: optical fibers, waveguides, and optoelectronic devices

### 3.1 Step-index optical fibers, numerical aperture, and V-number

An optical fiber is a flexible dielectric waveguide made of a high-purity silica glass **core** of radius $a$ and refractive index $n_1$, surrounded by a lower-index glass **cladding** of index $n_2 < n_1$ (typically $n_1 - n_2 \approx 0.005\ \text{to}\ 0.02$). It applies **total internal reflection (TIR)** from Section 1.2 of [[Geometric and Physical Optics, Wave Interference, and Modern Physics]]: any ray inside the core that strikes the core-cladding boundary at an angle greater than the critical angle $\theta_c = \arcsin(n_2 / n_1)$ reflects with virtually $100\%$ efficiency down the fiber *(Saleh & Teich, Ch. 10; Hecht, Ch. 5)*.

Tracing the steepest guided ray backward out the flat entry face of the fiber (in surrounding medium $n_0$, normally air $n_0 = 1.00$) via Snell's law defines the **maximum acceptance half-angle** $\theta_a$ and the **Numerical Aperture (NA)**:

$$\text{NA} = n_0 \sin\theta_a = \sqrt{n_1^2 - n_2^2} \approx n_1 \sqrt{2\Delta}, \qquad \Delta = \frac{n_1 - n_2}{n_1}$$

where $\Delta$ is the fractional core-cladding index contrast (typically $0.3\%$ to $1\%$). Rays entering inside the cone $\theta \le \theta_a$ are guided; steeper rays refract into the cladding and leak out.

> [!info] Numerical Aperture (NA)
> **Numerical Aperture** is the dimensionless light-gathering capacity of an optical fiber or objective lens, equal to $n_0 \sin\theta_a$.
>
> For a step-index optical fiber, $\text{NA} = \sqrt{n_1^2 - n_2^2}$ depends solely on the core and cladding refractive indices, not on core diameter. A higher NA eases light coupling from an LED but increases modal pulse spreading.
>
> *(Saleh & Teich, Ch. 10)*

Just as a laser resonator allows only discrete standing-wave modes, wave interference inside the cylindrical core permits only discrete guided **spatial modes**. The dimensionless **normalized frequency (V-number)** determines how many modes a step-index fiber supports at vacuum wavelength $\lambda_0$ *(Saleh & Teich, Ch. 10)*:

$$V = \frac{2\pi a}{\lambda_0}\sqrt{n_1^2 - n_2^2} = \frac{2\pi a}{\lambda_0}\,\text{NA}$$

- **Single-mode fiber (SMF):** when **$V < 2.405$** (the first zero of the Bessel function $J_0$), only the fundamental $\text{LP}_{01}$ mode propagates. Standard telecom SMF-28 has core diameter $2a \approx 8.2\ \text{to}\ 9\ \mu\text{m}$ for single-mode operation at $1310\ \text{nm}$ and $1550\ \text{nm}$.
- **Multimode fiber (MMF):** when $V \gg 2.405$ (core diameters $50\ \mu\text{m}$ or $62.5\ \mu\text{m}$), the total number of guided modes (counting both polarizations) is approximately:
  $$M \approx \frac{V^2}{2} \quad \text{(step-index)}, \qquad M \approx \frac{V^2}{4} \quad \text{(parabolic graded-index)}$$

### 3.2 Fiber attenuation, decibel link budgets, and dispersion

As light travels a distance $L$ (in $\text{km}$) down a fiber, Rayleigh scattering from microscopic glass density fluctuations ($\propto \lambda^{-4}$) and infrared molecular absorption reduce optical power exponentially, $P(L) = P_{\text{in}} e^{-\alpha L}$. Engineers express attenuation in **decibels per kilometer ($\text{dB/km}$)** and optical power in **$\text{dBm}$** (decibels relative to $1\ \text{mW}$) so multiplicative losses turn into simple addition and subtraction *(Saleh & Teich, Ch. 10)*:

$$P\ (\text{dBm}) = 10\log_{10}\!\left(\frac{P\ (\text{mW})}{1\ \text{mW}}\right), \qquad \alpha_{\text{dB}} = \frac{10}{L}\log_{10}\!\left(\frac{P_{\text{in}}}{P_{\text{out}}}\right)$$

Silica optical fibers have three standard low-loss **transmission windows**:
- **$850\ \text{nm}$** ($\approx 2.0\ \text{to}\ 3.0\ \text{dB/km}$): short-reach multimode links using low-cost GaAs VCSELs and silicon photodiodes.
- **$1310\ \text{nm}$** ($\approx 0.35\ \text{dB/km}$): zero chromatic dispersion window of standard silica glass.
- **$1550\ \text{nm}$** ($\approx 0.20\ \text{dB/km}$): absolute minimum attenuation window for long-haul fiber links and erbium-doped fiber amplifiers (EDFAs).

In a step-index multimode fiber, an axial ray travels distance $L$ at speed $c/n_1$, while the steepest guided ray (at $\theta_c$) zigzags along a path of length $L / \sin\theta_c = L(n_1 / n_2)$. The resulting arrival-time spread (**intermodal dispersion**) limits maximum bit rate:

$$\Delta t_{\text{modal}} = \frac{L n_1}{c}\left(\frac{n_1 - n_2}{n_2}\right) \approx \frac{L n_1 \Delta}{c}$$

Eliminating intermodal dispersion by dropping to single-mode fiber ($V < 2.405$) leaves only **chromatic dispersion** (different wavelengths in the source's linewidth $\Delta\lambda$ travel at slightly different group velocities in silica), which is orders of magnitude smaller.

### 3.3 Semiconductor photonic emitters and photodetectors

Semiconductor photonic devices convert directly between electrical current and photons across a material's **bandgap energy $E_g$** *(Saleh & Teich, Ch. 17–18)*:

- **Emitters (LEDs and laser diodes):** require a **direct-bandgap** semiconductor (such as GaAs, InP, or InGaN) so an electron dropping from the conduction band to the valence band emits a photon of wavelength $\lambda \approx hc / E_g \approx 1240 / E_g(\text{eV})\ \text{nm}$ without needing a crystal lattice vibration (phonon). An LED emits broadband spontaneous light linearly with current; a **laser diode** adds cleaved crystal facet mirrors and emits narrow-band stimulated light once injection current exceeds its **threshold current $I_{\text{th}}$**.
- **Photodetectors (PIN and avalanche photodiodes):** operate in reverse bias so incident photons with $hf \ge E_g$ ($\lambda \le hc/E_g$) excite electron-hole pairs that are swept out as a photocurrent $I_p$. The **external quantum efficiency $\eta_{\text{ext}}$** is the fraction of incident photons that produce collected electrons ($0 < \eta_{\text{ext}} \le 1$). Multiplying the photon arrival rate $P_{\text{opt}} / (hf)$ by $\eta_{\text{ext}} e$ gives the **photodiode responsivity $\mathcal{R}$** ($\text{A/W}$):

$$\mathcal{R} = \frac{I_p}{P_{\text{opt}}} = \eta_{\text{ext}} \frac{e\lambda}{hc} \approx \eta_{\text{ext}} \frac{\lambda\ (\mu\text{m})}{1.2398}\ \text{A/W}$$

Because silicon has $E_g \approx 1.12\ \text{eV}$, its cutoff wavelength is $\lambda_{\text{cutoff}} \approx 1240 / 1.12 \approx 1107\ \text{nm}$; silicon photodiodes work well for visible and $850\ \text{nm}$ light, but are completely blind at $1310\ \text{nm}$ and $1550\ \text{nm}$, where **InGaAs** ($E_g \approx 0.75\ \text{eV}$, cutoff $\approx 1650\ \text{nm}$) is required.

![[phys2-laser-03-fiber-and-photodiode.webp|580]]
*Optical fiber guidance and photodiode response. Panel (a) shows total internal reflection at the core-cladding boundary ($\theta_c = \arcsin(n_2/n_1)$) and the external acceptance cone ($\text{NA} = n_0\sin\theta_a$). Panel (b) compares silicon and InGaAs photodiode responsivity against the ideal $\eta_{\text{ext}} = 100\%$ line; InGaAs covers $1310\ \text{nm}$ and $1550\ \text{nm}$ where silicon cuts off.*

> [!tip] Quick fact
> - **Single-mode cutoff:** a step-index fiber supports only one spatial mode when $V = \frac{2\pi a}{\lambda_0}\text{NA} < 2.405$ *(Saleh & Teich, Ch. 10)*.
> - **Decibel rule of thumb:** a $3\ \text{dB}$ loss cuts optical power in half ($50\%$); a $10\ \text{dB}$ loss reduces power by a factor of $10$ ($10\%$ remaining) *(Saleh & Teich, Ch. 10)*.
> - **Photodiode cutoff:** photons with $\lambda > hc/E_g$ carry less energy than the semiconductor bandgap and pass right through without generating photocurrent *(Saleh & Teich, Ch. 18)*.

> [!example] Worked Example 3. Optical fiber single-mode limit, dB power budget, and photodiode current
> A step-index silica fiber has core index $n_1 = 1.468$ and cladding index $n_2 = 1.462$. (a) Find its numerical aperture $\text{NA}$, acceptance half-angle $\theta_a$ in air, and maximum core diameter $2a$ for single-mode operation at $\lambda_0 = 1550\ \text{nm}$. (b) A $2.0\ \text{mW}$ laser diode launches light into $25.0\ \text{km}$ of this fiber ($\alpha_{\text{dB}} = 0.22\ \text{dB/km}$) with 2 connectors ($0.50\ \text{dB}$ each) and 4 fusion splices ($0.10\ \text{dB}$ each). Find the received optical power in $\text{dBm}$ and $\mu\text{W}$. (c) If an InGaAs photodiode at the receiver has external quantum efficiency $\eta_{\text{ext}} = 85\%$ at $1550\ \text{nm}$, find its responsivity $\mathcal{R}$ and output photocurrent $I_p$. *(Adapted from Saleh & Teich, Ch. 10 and 18)*
>
> **Basis:** Air surround $n_0 = 1.00$; $hc/e = 1.2398\ \text{eV}\cdot\mu\text{m}$.
>
> **Step 1. Numerical aperture, acceptance angle, and single-mode core diameter.**
> $$\text{NA} = \sqrt{n_1^2 - n_2^2} = \sqrt{1.468^2 - 1.462^2} = \sqrt{0.01758} = 0.1326$$
> $$\theta_a = \arcsin(\text{NA}) = \arcsin(0.1326) = 7.62^\circ$$
> $$V < 2.405 \implies a_{\max} = \frac{2.405\,\lambda_0}{2\pi\,\text{NA}} = \frac{2.405(1.550\ \mu\text{m})}{2\pi(0.1326)} = 4.47\ \mu\text{m}$$
> $$d_{\text{core,max}} = 2a_{\max} = 8.95\ \mu\text{m}$$
>
> **Step 2. Decibel optical link power budget.**
> $$P_{\text{tx}}\ (\text{dBm}) = 10\log_{10}(2.0\ \text{mW}) = +3.01\ \text{dBm}$$
> $$\text{Total loss} = (0.22\ \text{dB/km})(25.0\ \text{km}) + 2(0.50\ \text{dB}) + 4(0.10\ \text{dB}) = 5.50 + 1.00 + 0.40 = 6.90\ \text{dB}$$
> $$P_{\text{rx}}\ (\text{dBm}) = +3.01\ \text{dBm} - 6.90\ \text{dB} = -3.89\ \text{dBm}$$
> $$P_{\text{rx}} = 10^{-3.89/10}\ \text{mW} = 0.4083\ \text{mW} = 408.3\ \mu\text{W}$$
>
> **Step 3. Photodiode responsivity and photocurrent.**
> $$\mathcal{R} = \eta_{\text{ext}} \frac{\lambda\ (\mu\text{m})}{1.2398} = (0.85)\frac{1.550}{1.2398} = 1.063\ \text{A/W}$$
> $$I_p = \mathcal{R} P_{\text{rx}} = (1.063\ \text{A/W})(408.3 \times 10^{-6}\ \text{W}) = 433.9\ \mu\text{A}$$
>
> > [!success] Answer
> > (a) $\text{NA} = 0.1326$, $\theta_a = 7.62^\circ$, $d_{\text{core,max}} = 8.95\ \mu\text{m}$; (b) $P_{\text{rx}} = -3.89\ \text{dBm}$ ($408.3\ \mu\text{W}$); (c) $\mathcal{R} = 1.063\ \text{A/W}$, $I_p = 433.9\ \mu\text{A}$.

---

## 4. Optical metrology: interferometry, triangulation, and velocimetry

### 4.1 Michelson and heterodyne laser displacement interferometry

Because a frequency-stabilized laser provides a known, invariant wavelength traceable directly to the SI meter (via $c$ and the Cs-133 atomic second from Section 5.3 of [[Geometric and Physical Optics, Wave Interference, and Modern Physics]]), laser interferometers are the primary length standard for calibrating CNC machine tools, coordinate measuring machines (CMMs), and semiconductor wafer stages *(Hariharan, Ch. 5; Hecht, Ch. 9, p. 446)*.

In a **Michelson interferometer**, a $50/50$ beam splitter divides a collimated He-Ne laser beam ($\lambda_0 = 632.991\ \text{nm}$ in vacuum, $\lambda_{\text{air}} \approx 632.819\ \text{nm}$ in dry air at $20^\circ\text{C}$ and $101.325\ \text{kPa}$) into a fixed reference arm and a moving measurement arm carrying a corner-cube retroreflector. When the target moves by $\Delta d$, the round-trip optical path length changes by $2\Delta d$. One full bright-to-dark-to-bright fringe cycle passes the detector whenever $2\Delta d = \lambda_{\text{air}}$, so counting $m$ fringes gives:

$$\Delta d = m\,\frac{\lambda_{\text{air}}}{2} = m\,\frac{\lambda_0}{2 n_{\text{air}}}$$

A single intensity detector cannot tell whether the target is moving forward or backward. Industrial systems solve this in one of two ways:
- **Homodyne quadrature interferometry:** uses polarization optics to produce two detector signals $90^\circ$ out of phase ($\sin\phi$ and $\cos\phi$), enabling bidirectional counting and electronic fringe interpolation down to $\sim 1\ \text{nm}$.
- **Heterodyne (two-frequency) interferometry:** uses a Zeeman-split He-Ne laser emitting two orthogonal polarizations separated by a fixed beat frequency $f_1 - f_2 \approx 2\ \text{MHz}$. When the target moves at speed $v$, the measurement beam shifts in frequency by the optical **Doppler shift** $\Delta f_D = \pm 2v / \lambda_{\text{air}}$, which is immune to slow laser-power fluctuations.

Because the laser travels through shop-floor air rather than vacuum, any drift in air refractive index $n_{\text{air}}$ scales the measured distance directly. Under the **modified Edlén / Ciddor equations** near standard lab conditions ($20^\circ\text{C}$, $101.325\ \text{kPa}$, $50\%$ RH), the first-order environmental sensitivities are *(NIST Edlén-Ciddor)*:

$$\frac{\Delta n_{\text{air}}}{n_{\text{air}}} \approx (-0.93\ \text{ppm}/{}^\circ\text{C})\,\Delta T + (+2.68\ \text{ppm/kPa})\,\Delta P + (-0.0085\ \text{ppm/\% RH})\,\Delta\text{RH}$$

A $1^\circ\text{C}$ rise in air temperature or a $0.37\ \text{kPa}$ drop in barometric pressure lowers $n_{\text{air}}$ by roughly $1\ \text{ppm}$, lengthening $\lambda_{\text{air}}$ by $1\ \text{ppm}$ and causing an uncompensated interferometer to under-read by $1\ \mu\text{m}$ per meter of travel.

A second mechanical error source is **Abbe offset error**: if the laser beam axis is offset laterally by distance $h$ from the actual workpiece or tool-tip line of measurement, any angular pitch or yaw error $\theta$ of the guideway produces a first-order length error:

$$\Delta L_{\text{Abbe}} = h\sin\theta \approx h\theta \qquad (\theta\ \text{in radians})$$

### 4.2 Optical flats, Newton's rings, and Fizeau surface metrology

When a precision-ground **optical flat** (typically fused silica flat to $\lambda/20$) rests on a lapped gauge block or mechanical seal face under monochromatic light, the thin air wedge between the two surfaces acts exactly like the thin film analyzed in Section 3.2 of [[Geometric and Physical Optics, Wave Interference, and Modern Physics]] *(Hecht, Ch. 9; Hariharan, Ch. 3)*.

Light reflecting off the bottom of the glass flat sees a soft reflection (glass to air, $0$ phase shift), while light reflecting off the metal or glass workpiece below sees a hard reflection (air to denser medium, $\pi$ phase shift). With one net phase flip, dark interference fringes appear wherever the air-gap thickness $t$ satisfies:

$$2t = m\lambda \implies t = m\,\frac{\lambda}{2} \qquad (m = 0, 1, 2, \dots)$$

Adjacent dark fringes are topographic contour lines separated in height by exactly **$\lambda/2$** ($\approx 0.316\ \mu\text{m}$ for He-Ne red light). Equally spaced straight fringes indicate a flat surface tilted at a uniform wedge angle; curved fringes directly measure flatness error (if a fringe bows by $k$ fringe spacings across the part, the flatness deviation is $k\lambda/2$).

When a convex spherical lens of large radius of curvature $R$ rests on an optical flat, the radial air gap is $t(r) \approx r^2 / (2R)$. This wedge forms concentric circular fringes called **Newton's rings**. Dark rings occur at radii:

$$r_m = \sqrt{m\lambda R} \qquad (m = 0, 1, 2, \dots)$$

which lets optical shops measure lens curvature $R$ without touching the polished glass surface.

### 4.3 Laser triangulation, time-of-flight (LiDAR), and Laser Doppler Velocimetry (LDV)

Beyond interferometry, three non-contact optical methods dominate mechanical inspection and fluid-mechanics testing *(Hecht, Ch. 9; Hariharan, Ch. 11)*:

- **Laser triangulation sensors:** project a laser spot onto a diffuse workpiece and image the scattered spot onto a linear CMOS or PSD detector offset at a baseline angle. A target height shift $\Delta z$ shifts the image laterally on the sensor, giving micron-level profiling over ranges of millimeters to tens of centimeters.
- **Time-of-Flight (ToF) and phase-shift LiDAR:** measures the round-trip travel time $\Delta t$ of a short laser pulse (or phase shift $\Delta\phi$ of an amplitude-modulated beam at modulation frequency $f_m$) to a target at distance $d$:
  $$d = \frac{c\,\Delta t}{2}, \qquad d = \frac{c\,\Delta\phi}{4\pi f_m}$$
  Achieving $1.5\ \text{cm}$ range resolution in pulsed ToF requires timing precision of $\Delta t = 2(0.015\ \text{m}) / (3.00 \times 10^8\ \text{m/s}) = 100\ \text{ps}$.
- **Laser Doppler Velocimetry (LDV):** measures local fluid velocity inside wind tunnels, pipes, and turbomachinery without inserting a Pitot probe that disturbs the flow. Two coherent laser beams of equal wavelength $\lambda$ intersect at angle $\theta$ inside the flow, creating a small ellipsoidal probe volume filled with parallel bright and dark interference fringes spaced by:
  $$d_f = \frac{\lambda}{2\sin(\theta/2)}$$
  As a micron-sized seed particle carried by the fluid crosses the fringes at perpendicular velocity component $v_\perp$, it scatters bursts of light modulated at the **Doppler burst frequency** $f_D$:
  $$f_D = \frac{v_\perp}{d_f} = \frac{2 v_\perp \sin(\theta/2)}{\lambda} \implies v_\perp = f_D d_f$$

![[phys2-laser-04-interferometer-and-ldv.webp|580]]
*Coherent optical metrology schematics. Panel (a) shows a Michelson displacement interferometer where target motion $\Delta d$ shifts the detector signal by one fringe per $\lambda_{\text{air}}/2$. Panel (b) shows a crossed-beam LDV probe volume where a seed particle moving at $v_\perp$ across interference fringes of spacing $d_f$ scatters light at frequency $f_D = v_\perp / d_f$.*

> [!tip] Quick fact
> - **Half-wavelength fringe step:** in both Michelson displacement interferometers and optical-flat inspection, one full fringe shift equals **$\lambda / 2$** of physical motion or air-gap change, not $\lambda$, because light travels the gap twice *(Hariharan, Ch. 5)*.
> - **Edlén rule of thumb:** a $1^\circ\text{C}$ air temperature rise causes roughly $-0.93\ \text{ppm}$ change in $n_{\text{air}}$ (nearly $1\ \mu\text{m/m}$ length error if uncompensated) *(NIST Edlén-Ciddor)*.
> - **LDV calibration advantage:** LDV fringe spacing $d_f = \lambda / [2\sin(\theta/2)]$ depends solely on laser wavelength and crossing angle, not on fluid temperature, pressure, or density *(Hecht, Ch. 9)*.

> [!example] Worked Example 4. He-Ne interferometer compensation, Abbe error, and LDV pipe velocity
> (a) A CNC lathe axis is calibrated over a nominal $500\ \text{mm}$ travel using a vacuum-stabilized He-Ne laser ($\lambda_0 = 632.991\ \text{nm}$). The counter records $m = 1{,}580{,}234$ fringes. Assuming dry standard air ($n_{\text{std}} = 1.0002718$ at $20.0^\circ\text{C}$, $101.325\ \text{kPa}$), find the uncompensated displacement. Then compute the true displacement if the shop floor is actually at $T = 26.0^\circ\text{C}$ and $P = 100.125\ \text{kPa}$ (same humidity), and find the measurement error caused by omitting compensation. (b) If the laser beam runs $h = 80\ \text{mm}$ above the lathe spindle centerline and the carriage pitches by $15\ \text{arcsec}$, find the Abbe error. (c) A green Nd:YAG LDV ($\lambda = 532\ \text{nm}$, crossing angle $\theta = 12.0^\circ$) records a Doppler burst frequency $f_D = 4.20\ \text{MHz}$ from seed particles in an air duct. Find the fringe spacing $d_f$ and local flow velocity $v_\perp$. *(NIST Edlén-Ciddor; Hariharan, Ch. 5)*
>
> **Basis:** Linearized Edlén sensitivities $-0.93\ \text{ppm}/{}^\circ\text{C}$ and $+2.68\ \text{ppm/kPa}$; $1\ \text{arcsec} = 1/3600^\circ$.
>
> **Step 1. Uncompensated vs. environmentally compensated interferometer displacement.**
> $$\lambda_{\text{std}} = \frac{\lambda_0}{n_{\text{std}}} = \frac{632.991\ \text{nm}}{1.0002718} = 632.8190\ \text{nm}$$
> $$d_{\text{uncomp}} = m\,\frac{\lambda_{\text{std}}}{2} = (1{,}580{,}234)\frac{632.8190 \times 10^{-9}\ \text{m}}{2} = 0.50000105\ \text{m} = 500.00105\ \text{mm}$$
> For $\Delta T = +6.0^\circ\text{C}$ and $\Delta P = 100.125 - 101.325 = -1.20\ \text{kPa}$:
> $$\Delta n_{\text{ppm}} = (-0.93)(+6.0) + (+2.68)(-1.20) = -5.58 - 3.22 = -8.80\ \text{ppm}$$
> $$n_{\text{shop}} = 1.0002718 - 8.80 \times 10^{-6} = 1.0002630$$
> $$\lambda_{\text{shop}} = \frac{632.991\ \text{nm}}{1.0002630} = 632.8246\ \text{nm}$$
> $$d_{\text{comp}} = (1{,}580{,}234)\frac{632.8246 \times 10^{-9}\ \text{m}}{2} = 0.50000545\ \text{m} = 500.00545\ \text{mm}$$
> $$\text{Error if uncompensated} = 500.00545 - 500.00105 = 4.40\ \mu\text{m}$$
>
> **Step 2. Abbe offset error.**
> $$\theta = \frac{15}{3600}^\circ \times \frac{\pi}{180^\circ} = 7.272 \times 10^{-5}\ \text{rad}$$
> $$\Delta L_{\text{Abbe}} = h\theta = (80 \times 10^{-3}\ \text{m})(7.272 \times 10^{-5}\ \text{rad}) = 5.82 \times 10^{-6}\ \text{m} = 5.82\ \mu\text{m}$$
>
> **Step 3. LDV fringe spacing and flow velocity.**
> $$d_f = \frac{\lambda}{2\sin(\theta/2)} = \frac{532 \times 10^{-9}\ \text{m}}{2\sin(6.0^\circ)} = \frac{532 \times 10^{-9}\ \text{m}}{0.20906} = 2.545 \times 10^{-6}\ \text{m} = 2.545\ \mu\text{m}$$
> $$v_\perp = f_D d_f = (4.20 \times 10^6\ \text{Hz})(2.545 \times 10^{-6}\ \text{m}) = 10.69\ \text{m/s}$$
>
> > [!success] Answer
> > (a) $d_{\text{uncomp}} = 500.00105\ \text{mm}$, $d_{\text{comp}} = 500.00545\ \text{mm}$ (omitting compensation under-reads by $4.40\ \mu\text{m}$); (b) $\Delta L_{\text{Abbe}} = 5.82\ \mu\text{m}$; (c) $d_f = 2.545\ \mu\text{m}$, $v_\perp = 10.69\ \text{m/s}$.

---

## 5. Self-checks

> [!question]- 1. Compare the coherence length $L_c$ of a near-infrared LED ($\lambda_0 = 850\ \text{nm}$, $\Delta\lambda = 40\ \text{nm}$) against a frequency-stabilized He-Ne laser ($\Delta f = 1.0\ \text{MHz}$). Which source can run a $2\ \text{m}$ Michelson interferometer?
> > [!success]- Answer
> > For the LED, $L_c \approx \lambda_0^2 / \Delta\lambda = (850\ \text{nm})^2 / (40\ \text{nm}) = 18.06\ \mu\text{m}$, so fringes vanish if the two interferometer arms differ by more than a few microns. For the stabilized He-Ne laser, $L_c = c / \Delta f = (2.998 \times 10^8\ \text{m/s}) / (1.0 \times 10^6\ \text{Hz}) = 299.8\ \text{m}$, easily supporting a $2\ \text{m}$ path imbalance.

> [!question]- 2. Why can a 4-level laser such as Nd:YAG reach threshold at far lower pump power than a 3-level ruby laser?
> > [!success]- Answer
> > In a 3-level laser, the lower laser level is the ground state, so more than $50\%$ of all active ions must be pumped out of the ground state before $N_2$ exceeds $N_1$. In a 4-level laser, the lower laser level lies well above the ground state and empties rapidly. Because $N_1 \approx 0$, even a small population in $E_2$ produces inversion.

> [!question]- 3. A laser resonator of length $L = 0.50\ \text{m}$ uses two concave mirrors with radii of curvature $R_{c1} = 1.00\ \text{m}$ and $R_{c2} = 0.80\ \text{m}$. Is this cavity optically stable?
> > [!success]- Answer
> > $g_1 = 1 - L/R_{c1} = 1 - 0.50/1.00 = 0.500$ and $g_2 = 1 - L/R_{c2} = 1 - 0.50/0.80 = 0.375$. Their product is $g_1 g_2 = 0.1875$. Because $0 \le 0.1875 \le 1$, the resonator is **stable**.

> [!question]- 4. A step-index multimode fiber has core radius $a = 25\ \mu\text{m}$ ($50\ \mu\text{m}$ core diameter) and $\text{NA} = 0.20$. Find its V-number and approximate number of guided modes at $\lambda_0 = 850\ \text{nm}$.
> > [!success]- Answer
> > $V = \frac{2\pi a}{\lambda_0}\text{NA} = \frac{2\pi(25 \times 10^{-6}\ \text{m})}{850 \times 10^{-9}\ \text{m}}(0.20) = 36.96$. Because $V \gg 2.405$, the fiber is multimode with $M \approx V^2 / 2 = (36.96)^2 / 2 \approx 683$ guided modes.

> [!question]- 5. An optical flat rests on a lapped steel gauge block illuminated by He-Ne light ($\lambda = 632.8\ \text{nm}$). Counting from the line of contact across a $50\ \text{mm}$ width shows 8 straight dark fringes. What is the air-gap height at the far edge?
> > [!success]- Answer
> > Each fringe spacing represents $\lambda/2$ of air-gap increase, so $t = m(\lambda/2) = 8(632.8\ \text{nm}/2) = 2531\ \text{nm} = 2.531\ \mu\text{m}$.

> [!question]- 6. What timing resolution $\Delta t$ does a pulsed time-of-flight LiDAR need to resolve a $1.5\ \text{cm}$ difference in target range?
> > [!success]- Answer
> > Because the pulse travels to the target and back, $\Delta t = 2\Delta d / c = 2(0.015\ \text{m}) / (2.998 \times 10^8\ \text{m/s}) = 1.001 \times 10^{-10}\ \text{s} = 100.1\ \text{ps}$ ($0.100\ \text{ns}$).

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Cavity Modes, Threshold Gain, and Boltzmann Ratio
- **Spot it:** Given cavity length $L$, refractive index $n$, mirror reflectances $R_1, R_2$, or transition wavelength $\lambda_0$ and temperature $T$.
- **3-Minute Steps:**
  1. Convert $L$ to meters (or keep both $L$ and $\alpha_i$ in $\text{cm}$ for $\gamma_{\text{th}}$).
  2. Mode spacing: $\Delta f_{\text{FSR}} = c / (2nL)$ and $\Delta\lambda_{\text{FSR}} = \lambda_0^2 / (2nL)$.
  3. Threshold gain: $\gamma_{\text{th}} = \alpha_i + \frac{1}{2L}\ln[1/(R_1 R_2)]$.
  4. Stability check: compute $g_i = 1 - L/R_{ci}$ and verify $0 \le g_1 g_2 \le 1$.
- **Traps & conventions:** Do not drop the factor of $2$ in $2nL$ (round-trip path); use natural logarithm $\ln$, not $\log_{10}$, in $\gamma_{\text{th}}$.
- **Sanity check:** A $15\ \text{cm}$ cavity gives $\Delta f_{\text{FSR}}$ on the order of $0.5\ \text{to}\ 1.0\ \text{GHz}$.

### Pattern 2: Gaussian Beam Focusing, Pulsed Power, and Safety OD
- **Spot it:** Given collimated beam diameter $D$, focal length $f$, wavelength $\lambda$, $M^2$, pulse energy $E_p$ and duration $\tau_p$, or MPE.
- **3-Minute Steps:**
  1. Focused spot diameter: $d_{\min} = 4 M^2 \lambda f / (\pi D)$, then $w_0 = d_{\min}/2$.
  2. Rayleigh range: $z_R = \pi w_0^2 / (M^2 \lambda)$.
  3. Pulsed metrics: $P_{\text{peak}} = E_p / \tau_p$ and $P_{\text{avg}} = E_p f_{\text{rep}}$.
  4. Safety eyewear: compute beam irradiance $I_0 = P / (\pi d^2 / 4)$ in $\text{W/cm}^2$, then $\text{OD} = \log_{10}(I_0 / \text{MPE})$ and round up to the next integer OD.
- **Traps & conventions:** Keep diameter $D = 2w$ distinct from radius $w$; $\text{OD}$ uses base-10 logarithm $\log_{10}$.
- **Sanity check:** Shorter wavelength $\lambda$ always gives a smaller focused spot $d_{\min}$ for the same lens and input diameter.

### Pattern 3: Optical Fiber NA, V-Number, and dB Power Budget
- **Spot it:** Given core/cladding indices $n_1, n_2$, core radius $a$ (or diameter $2a$), fiber length $L$ in $\text{km}$, and $\text{dB/km}$ attenuation.
- **3-Minute Steps:**
  1. $\text{NA} = \sqrt{n_1^2 - n_2^2}$ and $\theta_a = \arcsin(\text{NA} / n_0)$.
  2. $V = (2\pi a / \lambda_0)\,\text{NA}$. If $V < 2.405$, single-mode; if $V \gg 2.405$, $M \approx V^2 / 2$.
  3. Convert launch power to $\text{dBm}$ via $10\log_{10}(P_{\text{mW}})$, subtract all $\text{dB}$ losses (fiber + connectors + splices), then convert back via $P_{\text{mW}} = 10^{P_{\text{dBm}}/10}$.
- **Traps & conventions:** $V$ uses core **radius** $a$, not diameter; check whether the problem gives $a$ or $d_{\text{core}} = 2a$.
- **Sanity check:** Silica single-mode fibers have $\text{NA} \approx 0.10\ \text{to}\ 0.14$ and core diameter $\approx 8\ \text{to}\ 10\ \mu\text{m}$ at $1550\ \text{nm}$.

### Pattern 4: Photodiode Responsivity and Bandgap Cutoff
- **Spot it:** Given optical power $P_{\text{opt}}$, wavelength $\lambda$, quantum efficiency $\eta_{\text{ext}}$, or semiconductor bandgap $E_g$.
- **3-Minute Steps:**
  1. Check cutoff: $\lambda_{\text{cutoff}}(\mu\text{m}) = 1.2398 / E_g(\text{eV})$. If $\lambda > \lambda_{\text{cutoff}}$, photocurrent is zero.
  2. Compute responsivity: $\mathcal{R} = \eta_{\text{ext}} \lambda(\mu\text{m}) / 1.2398$ in $\text{A/W}$.
  3. Photocurrent: $I_p = \mathcal{R} P_{\text{opt}}$.
- **Traps & conventions:** Keep $\lambda$ in $\mu\text{m}$ when dividing by $1.2398$ (or in $\text{nm}$ when dividing by $1239.8$).
- **Sanity check:** Typical silicon responsivity peaks near $0.5\ \text{to}\ 0.65\ \text{A/W}$ around $850\ \text{to}\ 900\ \text{nm}$; InGaAs peaks near $0.9\ \text{to}\ 1.1\ \text{A/W}$ at $1550\ \text{nm}$.

### Pattern 5: Laser Interferometry, Edlén Compensation, and LDV
- **Spot it:** Given fringe count $m$, He-Ne wavelength, air $\Delta T$ and $\Delta P$, Abbe offset $h$ and tilt $\theta$, or LDV crossing angle $\theta$ and Doppler frequency $f_D$.
- **3-Minute Steps:**
  1. Interferometer displacement: $\Delta d = m (\lambda_{\text{air}} / 2)$ where $\lambda_{\text{air}} = \lambda_0 / n_{\text{air}}$.
  2. Air index shift: $\Delta n_{\text{ppm}} \approx -0.93\,\Delta T + 2.68\,\Delta P$ ($\Delta T$ in ${}^\circ\text{C}$, $\Delta P$ in $\text{kPa}$).
  3. Abbe error: convert arcseconds to radians ($\times \pi / 648{,}000$), then $\Delta L_{\text{Abbe}} = h\theta$.
  4. LDV: $d_f = \lambda / [2\sin(\theta/2)]$, then $v_\perp = f_D d_f$.
- **Traps & conventions:** Never forget the half-wavelength factor $\lambda/2$ in Michelson interferometry and optical flats; use the **half-angle** $\theta/2$ in LDV.
- **Sanity check:** Warm air is less dense, so $n_{\text{air}}$ drops and $\lambda_{\text{air}}$ lengthens.

---

## Appendix A. Formula sheet

| Category | Equation | Symbols & units |
|---|---|---|
| Boltzmann & Einstein | $\frac{N_2}{N_1} = \frac{g_2}{g_1}\exp\!\left(-\frac{hf}{k_B T}\right)$, $\frac{A_{21}}{B_{21}} = \frac{8\pi h f^3}{c^3}$ | $k_B = 1.381 \times 10^{-23}\ \text{J/K}$; $k_B(300\ \text{K}) = 0.0259\ \text{eV}$ |
| Cavity modes & gain | $\Delta f_{\text{FSR}} = \frac{c}{2nL}$, $\Delta\lambda_{\text{FSR}} = \frac{\lambda_0^2}{2nL}$, $\gamma_{\text{th}} = \alpha_i + \frac{1}{2L}\ln\!\left(\frac{1}{R_1 R_2}\right)$ | $L$: cavity length ($\text{m}$); $R_1, R_2$: mirror reflectances |
| Cavity stability | $0 \le g_1 g_2 \le 1$, $g_i = 1 - \frac{L}{R_{ci}}$ | $R_{ci} > 0$ concave, $R_{ci} = \infty$ flat |
| Gaussian beam | $w(z) = w_0\sqrt{1+(z/z_R)^2}$, $z_R = \frac{\pi w_0^2}{M^2\lambda}$, $\theta_0 = \frac{M^2\lambda}{\pi w_0}$ | $w_0$: waist radius ($1/e^2$); $M^2 \ge 1$: beam quality |
| Focusing & pulses | $d_{\min} = \frac{4 M^2 \lambda f}{\pi D}$, $P_{\text{peak}} = \frac{E_p}{\tau_p}$, $P_{\text{avg}} = E_p f_{\text{rep}}$ | $D$: collimated diameter; $E_p$: pulse energy ($\text{J}$) |
| Coherence & safety | $\tau_c \approx \frac{1}{\Delta f}$, $L_c = c\tau_c \approx \frac{\lambda_0^2}{\Delta\lambda}$, $\text{OD} = \log_{10}\!\left(\frac{I_0}{\text{MPE}}\right)$ | $L_c$: coherence length ($\text{m}$); $\text{OD}$: dimensionless |
| Optical fiber | $\text{NA} = n_0\sin\theta_a = \sqrt{n_1^2 - n_2^2}$, $V = \frac{2\pi a}{\lambda_0}\text{NA}$ | Single-mode: $V < 2.405$; multimode: $M \approx V^2/2$ |
| Fiber loss & dispersion | $P_{\text{dBm}} = 10\log_{10}(P_{\text{mW}})$, $\alpha_{\text{dB}} = \frac{10}{L}\log_{10}\!\left(\frac{P_{\text{in}}}{P_{\text{out}}}\right)$, $\Delta t_{\text{modal}} \approx \frac{L n_1 \Delta}{c}$ | $L$: length ($\text{km}$ for $\alpha_{\text{dB}}$, $\text{m}$ for $\Delta t$); $\Delta = (n_1-n_2)/n_1$ |
| Photodiode | $\mathcal{R} = \eta_{\text{ext}}\frac{e\lambda}{hc} \approx \eta_{\text{ext}}\frac{\lambda(\mu\text{m})}{1.2398}$, $I_p = \mathcal{R} P_{\text{opt}}$, $\lambda_{\text{cutoff}} = \frac{hc}{E_g}$ | $\mathcal{R}$: $\text{A/W}$; $\eta_{\text{ext}}$: external quantum efficiency |
| Interferometry | $\Delta d = m\frac{\lambda_{\text{air}}}{2}$, $\lambda_{\text{air}} = \frac{\lambda_0}{n_{\text{air}}}$, $\Delta L_{\text{Abbe}} = h\theta$ | He-Ne $\lambda_0 = 632.991\ \text{nm}$; $\theta$ in $\text{rad}$ |
| Edlén sensitivities | $\Delta n_{\text{ppm}} \approx -0.93\,\Delta T({}^\circ\text{C}) + 2.68\,\Delta P(\text{kPa}) - 0.0085\,\Delta\text{RH}(\%)$ | Referenced to $20^\circ\text{C}$, $101.325\ \text{kPa}$, $50\%$ RH |
| Flats, ToF, LDV | $t = m\frac{\lambda}{2}$, $r_m = \sqrt{m\lambda R}$, $d = \frac{c\Delta t}{2}$, $d_f = \frac{\lambda}{2\sin(\theta/2)}$, $v_\perp = f_D d_f$ | $d_f$: LDV fringe spacing; $\theta$: full beam crossing angle |

---

## Appendix B. Board traps

1. **Expecting a 2-level system to lase optically:** Optical pumping of a 2-level atom saturates at $N_2 = N_1$ (transparency) because stimulated emission and absorption have equal Einstein $B$ coefficients. Steady-state inversion requires at least 3 levels.
2. **Omitting the factor of 2 in cavity mode spacing:** A Fabry-Perot standing wave completes a round trip of length $2nL$, so $\Delta f_{\text{FSR}} = c / (2nL)$, not $c / (nL)$.
3. **Using base-10 logarithm in threshold gain:** $\gamma_{\text{th}} = \alpha_i + \frac{1}{2L}\ln[1/(R_1 R_2)]$ uses the **natural logarithm $\ln$**, whereas optical density $\text{OD}$ and decibels ($\text{dB}$) use **base-10 logarithm $\log_{10}$**.
4. **Confusing Gaussian beam radius $w$ with diameter $2w$ or FWHM:** The standard parameter $w(z)$ is the $1/e^2$ **radius** (enclosing $86.5\%$ of beam power). The focused spot diameter is $d_{\min} = 2w_0 = 4 M^2 \lambda f / (\pi D)$.
5. **Assuming Class 3R invisible infrared lasers are as mild as visible pointers:** Class 3R is $5\times$ the Class 2 limit ($5\ \text{mW}$) for visible light, where the blink reflex helps, but invisible IR lasers ($1064\ \text{nm}$) trigger no blink reflex at all and can damage the retina silently.
6. **Plugging core diameter into the fiber V-number:** $V = (2\pi a / \lambda_0)\,\text{NA}$ requires the core **radius** $a$, not the core diameter $2a$. Doubling $a$ by mistake quadruples the estimated mode count $M \approx V^2/2$.
7. **Thinking higher fiber NA is always better:** A larger NA captures more light from an LED, but it also lets steeper zigzag rays propagate, worsening intermodal dispersion $\Delta t_{\text{modal}}$ and reducing bandwidth.
8. **Using a silicon photodiode at telecom $1310\ \text{nm}$ or $1550\ \text{nm}$:** Silicon's $1.12\ \text{eV}$ bandgap cuts off near $1107\ \text{nm}$, making silicon transparent (zero photocurrent) at $1310\ \text{nm}$ and $1550\ \text{nm}$; InGaAs is required.
9. **Using $\lambda$ instead of $\lambda/2$ per fringe in interferometry and optical flats:** Because the beam traverses the displacement or air gap twice (out and back), one full fringe shift equals **$\lambda/2$**, not $\lambda$.
10. **Getting the sign of temperature compensation backward in laser interferometry:** Warmer air is less dense, so $n_{\text{air}}$ **decreases** ($-0.93\ \text{ppm}/{}^\circ\text{C}$), $\lambda_{\text{air}} = \lambda_0/n_{\text{air}}$ **increases**, and an uncompensated interferometer **under-reads** the true distance.
11. **Forgetting to convert arcseconds to radians in Abbe error:** $1\ \text{arcsec} = 4.848 \times 10^{-6}\ \text{rad}$; plugging degrees or arcseconds directly into $\Delta L_{\text{Abbe}} = h\theta$ inflates the error by orders of magnitude.
12. **Using the full crossing angle $\theta$ instead of $\theta/2$ in LDV:** Crossed-beam LDV fringe spacing is $d_f = \lambda / [2\sin(\theta/2)]$. Using $\sin\theta$ instead of $\sin(\theta/2)$ cuts the calculated velocity nearly in half.

---

## Appendix C. Source index

**Authoritative engineering references (optional expanded topic)**

| Reference | Chapters / sections | Placed in |
|---|---|---|
| Saleh & Teich, *Fundamentals of Photonics*, 3rd ed. | Ch. 3 (Gaussian beams), Ch. 10 (Fiber optics), Ch. 11 (Resonator optics), Ch. 12 (Coherence), Ch. 14–16 (Light-matter & lasers), Ch. 17–18 (Semiconductor photonics) | §1.1–§1.3, §2.1–§2.3, §3.1–§3.3, Worked Examples 1 & 3, Appendix A |
| Hecht, *Optics*, 5th ed. | Ch. 5 (Fiber optics), Ch. 9 (Interferometry & optical flats, p. 446), Ch. 12 (Coherence), Ch. 13 (Lasers) | §1.2, §2.2, §3.1, §4.1–§4.3 |
| Silfvast, *Laser Fundamentals*, 2nd ed. | Ch. 6 (Einstein relations), Ch. 9 (3- and 4-level pumping), Ch. 11 (Gaussian beams & $M^2$), Ch. 14–15 (Laser systems) | §1.1–§1.2, §2.1, §2.3, Worked Example 2 |
| Hariharan, *Basics of Interferometry*, 2nd ed. | Ch. 3 (Optical flats & Fizeau), Ch. 5 (Length interferometry), Ch. 11 (Laser Doppler methods) | §4.1–§4.3, Worked Example 4 |
| NIST Engineering Metrology Toolbox | Modified Edlén and Ciddor air refractive index documentation (He-Ne $\lambda_0 = 632.991\ \text{nm}$, environmental sensitivities) | §4.1, Worked Example 4, Appendix A & B |
| IEC 60825-1:2014 / ANSI Z136.1 | Laser hazard classification (Class 1–4 AEL limits), MPE, and eyewear Optical Density | §2.3, Worked Example 2, Appendix B |

**Figure inventory (all saved in `Images/` as `.webp`)**

| File | Section | Content & drawing basis |
|---|---|---|
| `phys2-laser-01-pumping-and-cavity.webp` | §1.3 | 3-level vs. 4-level pumping energy diagrams and Fabry-Perot longitudinal modes under a Gaussian gain profile |
| `phys2-laser-02-gaussian-beam-profile.webp` | §2.1 | Normalized Gaussian beam radius $w(z)/w_0$, Rayleigh range $\pm z_R$, confocal parameter, and transverse $\text{TEM}_{00}$ irradiance curve |
| `phys2-laser-03-fiber-and-photodiode.webp` | §3.3 | Step-index fiber acceptance cone with TIR critical angle $\theta_c$, and silicon vs. InGaAs photodiode responsivity curves |
| `phys2-laser-04-interferometer-and-ldv.webp` | §4.3 | Michelson displacement interferometer schematic ($\lambda_{\text{air}}/2$ fringe step) and crossed-beam LDV probe volume |
