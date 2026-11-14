# Physics for Engineers 2

The second physics course leaves particles and forces for the physics of oscillation and radiation: waves and the sound they carry, light and its optics, and the twentieth-century revisions — quanta and relativity — that reset the discipline's foundations. It is survey territory for the mechanical engineer, but a working survey nonetheless: vibration analysis, acoustics, optical instruments, and every non-contact sensor in a modern plant draw on exactly this survey's material.

The subject's history is physics' own greatest-hits reel: Newton and Huygens argued particle against wave for light; Young's double slit (1801) seemed to settle it for waves; Maxwell unified light with electromagnetism (1865); and then Planck's quanta (1900) and Einstein's photoelectric photons (1905) reopened the question permanently — light is both wave and particle, and the exam asks which experiment demonstrates which face. Sound's science matured alongside, from the organ-pipe harmonics onward to the Doppler shift (1842) that now measures everything from blood flow to highway speed.

Board items are definitional and single-formula: wave relations, sound intensity in decibels, Doppler cases, mirror-lens arithmetic, index of refraction and total internal reflection, and the marquee equations of modern physics — $E = hf$ and $E = mc^2$ — applied one computational step deep.

## Waves, light, sound and modern physics

> [!summary]
> One relation — $v = f\lambda$ — organizes all wave phenomena; sound and light are its two great cases; and modern physics begins where waves start behaving like particles.

### Waves and vibration

A wave carries energy without carrying medium. **Transverse** waves oscillate across their travel (strings, light); **longitudinal** waves along it (sound, compression pulses); the vocabulary — amplitude, wavelength $\lambda$, frequency $f$, period $T = 1/f$ — closes with the master relation:

$$v = f\,\lambda$$

**Simple harmonic motion** underlies it all: restoring force proportional to displacement gives sinusoidal oscillation with

$$T_{spring} = 2\pi\sqrt{\frac{m}{k}} \qquad T_{pendulum} = 2\pi\sqrt{\frac{L}{g}}$$

— the pendulum blind to its bob's mass, the spring blind to gravity, two contrasts the exam recycles. **Resonance** — driving at the natural frequency — grows amplitude until damping or destruction intervenes: the shattered wine glass, the marching soldiers broken step on a bridge, and the vibration-isolation practice already met in machine foundations. Standing waves on a string fixed at both ends select the harmonics $f_n = \dfrac{nv}{2L}$ — the string's length buying its pitch, which is stringed music and also the organ-pipe family — open pipes sounding all harmonics, closed pipes odd ones only, with the closed pipe's fundamental an octave below an open pipe of equal length: the classic contrast pair.

> [!example] Tuning by tension
> A 0.9 m string under tension sounds its fundamental at 220 Hz, so the wave speed is
> $$v = f\lambda = 220 \times (2 \times 0.9) = 396\ \text{m/s}$$
> Since $v = \sqrt{F/\mu}$ on a string, raising tension raises pitch as its square root — quadruple the pull for double the frequency, the tuner's diminishing return.

### Sound

Sound is longitudinal pressure waves, needing a medium (no sound in vacuum — the bell-jar demonstration) at speed $\approx 343$ m/s in ambient air, faster in water (~1,480) and steel (~5,000) — stiffness wins over density. Human hearing spans 20 Hz to 20 kHz, with infrasound below and **ultrasound** above (cleaning, thickness gauging, flaw detection — the NDT crossover). Loudness runs on the logarithmic **decibel** scale:

$$\beta = 10\log\frac{I}{I_0}, \qquad I_0 = 10^{-12}\ \text{W/m}^2$$

— every 10 dB is ten times the intensity, doubling intensity adds only 3 dB, and intensity falls with the inverse square of distance, so doubling distance drops 6 dB. The **Doppler effect** shifts frequency with relative motion:

$$f' = f\,\frac{v \pm v_o}{v \mp v_s}$$

— higher approaching, lower receding, the ambulance-siren signature, with the aircraft's sonic boom as the limit where source outruns wave. Beats — two close frequencies interfering at their difference $|f_1 - f_2|$ — finish the tuner's toolkit: a 2 Hz throb against a reference fork means the string sits 2 Hz off, direction found by tightening and listening. Acoustic practice adds reverberation — sound persisting by reflection, controlled with absorptive surfaces — and the echo arithmetic of sonar and ultrasonic gauging, distance from half the round-trip time at the medium's speed.

> [!example] Decibels add by logs
> One compressor registers 85 dB at the operator's station. Two identical compressors:
> $$\beta = 85 + 10\log 2 = 85 + 3 = 88\ \text{dB}$$
> Not 170 — intensities add, decibels do not, and the 3 dB doubling rule answers the whole question family. (It is also why halving exposure per the noise-control course pairs with 3 dB exchange rates.)

### Light and optics

Light is electromagnetic radiation at $c = 3 \times 10^8$ m/s in vacuum, the visible band 400-700 nm inside a spectrum running radio to gamma — frequency ordering asked directly. **Reflection** obeys equal angles; **refraction** bends by Snell's law across media of different **index** $n = c/v$:

$$n_1\sin\theta_1 = n_2\sin\theta_2$$

Into denser media light bends toward the normal; leaving, away — and beyond the **critical angle** $\sin\theta_c = n_2/n_1$ it cannot leave at all: **total internal reflection**, the principle of fiber optics and the diamond's fire (its 24.4° critical angle trapping light for extra bounces). Mirrors and thin lenses share one equation:

$$\frac{1}{f} = \frac{1}{d_o} + \frac{1}{d_i}, \qquad m = -\frac{d_i}{d_o}$$

with the sign bookkeeping (real positive, virtual negative; concave mirrors and convex lenses converge) selecting among the image cases the exam tabulates — object beyond the focal point giving real inverted images, inside it the virtual upright magnifier. Dispersion splits white light because $n$ varies with wavelength (the prism, the rainbow); interference and diffraction — Young's fringes, the single-slit spread, the thin-film colors of oil on water — are light behaving as the wave Maxwell said it was; polarization filters the transverse oscillation and cuts glare at Brewster's angle — the sunglasses physics that also polarizes stress patterns in photoelastic testing.

> [!example] The critical angle of water
> For water ($n = 1.33$) against air:
> $$\sin\theta_c = \frac{1}{1.33} \Rightarrow \theta_c = 48.8^\circ$$
> A diver's upward view compresses the whole sky into a 97.5° cone; beyond it the surface mirrors the bottom — total internal reflection observed from underneath.

Optical instruments assemble the lens equation into hardware: the **magnifying glass** working inside its focal length; the **compound microscope** stacking objective and eyepiece magnifications; the **telescope** trading aperture for resolution; the **camera** as a converging lens throwing real images on a sensor; and the human eye itself, with nearsightedness corrected by diverging lenses and farsightedness by converging — the sign conventions of the mirror-lens equation wearing spectacles. Instrument questions ask which lens type corrects which defect and how total magnification multiplies, both one-line reads once the single-lens cases are firm.

### Modern physics

The twentieth century's two revisions, at exam depth. **Quantum**: energy exchanges in packets $E = hf$ ($h = 6.626 \times 10^{-34}$ J·s); the **photoelectric effect** — electrons ejected only above a threshold frequency, instantly, regardless of intensity — is light behaving as particles, Einstein's Nobel and the exam's favorite evidence question; emission spectra fingerprint elements because atomic energy levels are discrete (Bohr's hydrogen). **Relativity**: nothing outruns $c$; moving clocks run slow and moving lengths contract (dilation and contraction at $\gamma = 1/\sqrt{1 - v^2/c^2}$); and mass is frozen energy:

$$E = mc^2$$

— a gram converting to $9 \times 10^{13}$ J, the bookkeeping behind nuclear power's fuel arithmetic met in the plant course. Radioactivity rounds out the survey: alpha (helium nuclei, paper-stopped), beta (electrons, aluminum), gamma (photons, lead), with **half-life** halving activity each period — $N = N_0(1/2)^{t/T}$ — the decay computation, and X-rays as the bremsstrahlung tool of weld radiography, closing the loop to NDT once more. Half-life problems compute cleanly in halvings — after three periods an eighth remains — and the exam rarely asks past the third.

> [!warning] Photon energy rides frequency, not brightness
> Doubling a lamp's intensity doubles the photon *count*, not any photon's energy; a dim ultraviolet source ejects photoelectrons that a blinding red floodlight cannot. Every photoelectric distractor is built on conflating the two — intensity with frequency, count with energy — and the effect was Nobel-worthy precisely because classical waves predicted the opposite.

## Further study

Books, in the order a reviewer would reach for them:

- **Halliday, Resnick and Walker, *Fundamentals of Physics*** — waves through modern physics in the standard treatment.
- **Serway and Jewett** — the alternative, strong optics chapters.
- **Schaum's *College Physics*** — drill problems across the whole span.
- **Tiong and Rojas reviewers** — the physics items in board phrasing.

Video, for topics that resist reading:

- **Michel van Biezen** — waves, optics, and Doppler worked in exam-sized pieces.
- **Flipping Physics** — SHM and wave fundamentals with rigor and patience.
- **Veritasium** — the photoelectric effect and relativity made vivid.
- **3Blue1Brown (light series)** — interference and polarization visualized properly.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
