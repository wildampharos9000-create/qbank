# Physics for Engineers

Physics opens the engineering curriculum by settling what everything else will be measured in. The course's working core, and the board's entire demand on it, is the measurement system itself: the SI base units and their prefixes, the English gravitational units still embedded in industrial practice, the discipline of unit conversion, and the mass-force-gravity triangle where more exam answers go wrong than anywhere else in the basics.

The course itself spans far more than measurement: classical mechanics in full — kinematics and dynamics of particles and rigid bodies, work, energy and power, momentum and impulse, rotation, gravitation, oscillations, and mechanical waves. On the board, each of those territories is examined under its own banner and treated there in depth: force systems and equilibrium under [[Statics of Rigid Bodies]], motion, energy, and momentum under [[Dynamics of Rigid Bodies]], oscillations under [[Vibration Engineering]], and waves with sound and light under [[Physics for Engineers 2]]. What remains under the Physics 1 banner is the measurement foundation those subjects stand on — and the exam questions filed here are measurement questions, which is why the treatment that follows gives units, conversions, and the mass-force distinction the full attention they repay.

Measurement standardization is a young achievement. The meter was born of the French Revolution as one ten-millionth of the pole-to-equator quadrant; the SI system was formalized only in 1960; and since 2019 every base unit has been defined from fixed constants of nature — the kilogram from Planck's constant, retiring the last physical artifact. Engineering practice, meanwhile, remains bilingual: plants buy pumps in horsepower, pipe in inches, and steam tables in kilojoules, so the working engineer converts fluently or fails quietly.

Board items from this territory are direct: name the SI unit or prefix, convert the quantity, distinguish mass from weight, and apply $W = mg$ with the right $g$ in the right system. They are quick points — and reliable traps, because the slug, the pound-mass, and $g_c$ punish half-remembered rules.

## Units, dimensions and conversions

> [!summary]
> Seven SI base units generate every derived unit; prefixes scale them; dimensional homogeneity polices every equation. Conversions are multiplications by one, and the mass-weight distinction is the chapter's honest difficulty.

### SI and English units

The **seven SI base units**: meter (length), kilogram (mass), second (time), ampere (current), kelvin (temperature), mole (amount), candela (luminous intensity). Everything else is derived, and the named derivatives are the exam's vocabulary list:

- **newton** $= \text{kg}\cdot \text{m/s}^2$ (force) — **pascal** $= \text{N/m}^2$ (pressure) — **joule** $= \text{N}\cdot \text{m}$ (energy) — **watt** $= \text{J/s}$ (power)
- hertz (1/s), coulomb (A·s), volt (W/A), ohm (V/A) — the electrical set met again in the electrical courses

Prefixes ladder by thousands: kilo ($10^3$), mega, giga, tera upward; milli ($10^{-3}$), micro, nano, pico downward — with centi ($10^{-2}$) the odd survivor. The **English gravitational system** runs on foot, second, and **pound-force**, with mass in **slugs** ($1$ slug accelerates at $1\ \text{ft/s}^2$ under $1$ lbf); industrial usage adds the **pound-mass**, equal in magnitude to the pound-force only where $g$ is standard — the ambiguity that keeps $g_c = 32.174\ \dfrac{\text{lbm}\cdot \text{ft}}{\text{lbf}\cdot \text{s}^2}$ in older formulas as the bookkeeping constant.

**Dimensional analysis** is the free error-check: every term of a legitimate equation carries the same dimensions, so a candidate formula that adds meters to seconds is wrong before any numbers enter — and the technique reverse-engineers forgotten formulas (period of a pendulum from $\sqrt{L/g}$ up to a constant) often enough to earn its exam slot.

> [!info] Scalars, vectors, and the opening toolkit
> The course's other opening ideas travel with the units. A **scalar** carries magnitude alone (mass, energy, temperature); a **vector** carries direction too (force, velocity, acceleration), adding by components as the statics chapter formalizes. **Fundamental** quantities are the seven the SI chooses to define; **derived** quantities are built from them — pressure is not fundamental, however often it is measured. The classification questions sample exactly these contrasts.

Temperature scales complete the measurement set: Celsius and Fahrenheit related by $T_F = \tfrac{9}{5}T_C + 32$, crossing at $-40$ (a perennial trick answer), with kelvin and Rankine as their absolute partners offset by 273.15 and 460. A *change* of one Celsius degree equals a change of 1.8 Fahrenheit degrees — differences convert by the slope alone, absolute values need the intercept, and the exam asks both to see whether the distinction is held.

### Conversions

A conversion is multiplication by a fraction equal to one, chained until the units cancel:

$$25\ \frac{\text{m}}{\text{s}} \times \frac{3600\ \text{s}}{1\ \text{h}} \times \frac{1\ \text{km}}{1000\ \text{m}} = 90\ \frac{\text{km}}{\text{h}}$$

The working list worth cold memory: $1\ \text{in} = 25.4\ \text{mm}$ exactly; $1\ \text{ft} = 0.3048\ \text{m}$; $1\ \text{lb} = 0.4536\ \text{kg}$; $1\ \text{mile} = 1.609\ \text{km}$; $1\ \text{hp} = 0.746\ \text{kW}$ (metric horsepower 0.7355); $1\ \text{BTU} = 1.055\ \text{kJ}$; $1\ \text{kcal} = 4.187\ \text{kJ}$; $1\ \text{bar} = 100\ \text{kPa}$; $1\ \text{psi} = 6.895\ \text{kPa}$; $1\ \text{gallon (US)} = 3.785\ \text{L}$. Areas and volumes convert by the *power* of the length factor — the $1\ \text{cm}^3 = 1000\ \text{mm}^3$ rule that the mensuration chapter's marble problem already weaponized.

> [!example] A chained conversion
> Express 500 gallons per minute in liters per second:
> $$500\ \frac{\text{gal}}{\text{min}} \times \frac{3.785\ \text{L}}{1\ \text{gal}} \times \frac{1\ \text{min}}{60\ \text{s}} = 31.5\ \text{L/s}$$
> Write the fractions so units cancel on the diagonal and the arithmetic cannot be set up backwards — the rail-guided method that survives exam pressure.

> [!warning] Squared and cubed units
> Converting $\text{ft}^2$ to $\text{m}^2$ uses $(0.3048)^2 = 0.0929$, not $0.3048$. Every area, volume, moment of inertia, and flow conversion repeats this exposure, and the distractor choices are always the unsquared versions.

### Mass, force and gravity

**Mass** measures inertia and quantity of matter; **weight** is the gravitational *force* on that mass:

$$W = m\,g, \qquad g = 9.81\ \text{m/s}^2 = 32.2\ \text{ft/s}^2\ \text{(standard)}$$

Mass is invariant; weight varies with location — on the Moon ($g \approx 1.62$) a 60 kg astronaut weighs 97 N instead of 589 N while remaining 60 kg. A spring scale reads force and lies about mass off-Earth; a beam balance compares masses and tells the truth anywhere. The distinction runs deeper than vocabulary: **density** ($\text{kg/m}^3$) versus **specific weight** ($\text{N/m}^3 = \rho g$) inherit it, as do pound-mass versus pound-force, and every formula imported from an English-unit reference must declare which pound it means. Standard gravity also defines the kilogram-force ($1\ \text{kgf} = 9.81\ \text{N}$) still printed on pressure gauges as $\text{kg/cm}^2$ ($\approx 98.1$ kPa — within a percent of one bar, and the exam knows it).

> [!example] Weight, mass, and the two systems
> A machine part weighs 322 lbf where $g = 32.2\ \text{ft/s}^2$. Its mass:
> $$m = \frac{W}{g} = \frac{322}{32.2} = 10\ \text{slugs} \quad (= 322\ \text{lbm at standard } g)$$
> In SI: $322\ \text{lbf} \times 4.448 = 1432\ \text{N}$, so $m = 1432/9.81 = 146\ \text{kg}$. One physical object, four correct numbers — the labels, not the arithmetic, are the entire question.

Precision vocabulary rounds out the chapter: **accuracy** (closeness to the true value) versus **precision** (repeatability), significant figures carried through calculations, and systematic versus random error — the measurement-theory garnish the exam samples once per sitting.

> [!example] Which weighs more?
> A kilogram of steel and a kilogram of feathers weigh the same — but a *pound-mass* of steel at standard gravity weighs one pound-force, while the same pound-mass on a mountain where $g = 31.0\ \text{ft/s}^2$ weighs
> $$W = \frac{m\,g}{g_c} = \frac{1 \times 31.0}{32.174} = 0.964\ \text{lbf}$$
> The $g_c$ constant exists precisely to keep lbm and lbf from colliding; SI dodges the whole affair by never letting mass and force share a unit name.

> [!tip] Anchor values beat derivations
> Atmospheric pressure in five costumes — $101.325$ kPa, $1.013$ bar, $14.7$ psi, $760$ mm Hg, $10.33$ m of water — and the horsepower, BTU, and inch conversions above answer entire questions alone. Ten minutes of deliberate memorization here pays better than anywhere else in the syllabus, because these numbers recur inside every later subject's problems.

### The measurement habits that carry forward

Two working habits from the physics laboratory outlast the course. First, **carry units through every step** rather than attaching them at the end — an answer that arrives in newtons when pascals were wanted has diagnosed its own setup error, and the habit converts the dimensional check from a formality into a running audit. Second, **estimate before computing**: a pump's power should land in kilowatts not megawatts, a bolt's mass in grams not kilograms, and the order-of-magnitude reflex catches calculator slips that no amount of careful keying prevents. The board's answer choices are engineered around exactly these failure modes — one choice off by a factor of 1000 (a prefix slip), one by 9.81 (mass-weight confusion), one by 2.2 or 25.4 (a conversion applied backwards) — so the habits are not study advice but scoring strategy, and they are the reason this smallest of subject areas repays disproportionate attention.

## Further study

Books, in the order a reviewer would reach for them:

- **Halliday, Resnick and Walker, *Fundamentals of Physics*** — the standard opening chapters on units, measurement, and vectors.
- **Serway and Jewett, *Physics for Scientists and Engineers*** — the alternative standard.
- **Schaum's *College Physics*** — solved conversion and mechanics drills at board tempo.
- **Tiong and Rojas / Capote and Mandawe reviewers** — the units-and-conversions items in local phrasing.

Video, for topics that resist reading:

- **The Organic Chemistry Tutor** — dimensional-analysis and conversion drills, dozens per video.
- **Michel van Biezen** — units and measurement playlists at exam granularity.
- **Veritasium** — the kilogram redefinition story, making the 2019 constants memorable.
- **Flipping Physics** — mass-versus-weight taught with unusual clarity.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*

---

# Part II: Electricity, Magnetism, Waves, Optics & Modern Physics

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
