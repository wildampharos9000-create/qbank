---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Waves, sound, optics & modern physics"
subtopic:
  - "Geometric & physical optics"
  - "Modern physics"
concepts:
  - "Reflection and refraction"
  - "Mirrors and thin lenses"
  - "Photometry and optical absorption"
  - "Wave interference and diffraction"
  - "Special relativity"
  - "Quantum physics and nuclear radiation"
board-subject: MESL
status: unread
sources:
  - "Lesson 14 Physics Reviewer Deck (slides 20, 27, 39, 40, 100, 137)"
  - "ES Mechanical Engineering Review Conversion & Constants Tables (pp. 5, 9, 24)"
  - "University Physics / MESL Roadmap Sections 8.13-8.14 (calculus-based optics and modern physics)"
tags:
  - geometric-optics
  - physical-optics
  - wave-interference
  - diffraction
  - photometry
  - special-relativity
  - quantum-physics
  - modern-physics
needs:
  - "[[Oscillations, Mechanical Waves, and Sound]]"
---

# Geometric and Physical Optics, Wave Interference, and Modern Physics

> [!abstract] Overview
> - **Light, refraction, and photometry:** speed of light $c$, optical energy balance ($\alpha + \rho + \tau = 1$), laws of reflection and Snell's law, total internal reflection, and point-source photometry (luminous flux, candela, and lux).
> - **Mirrors, thin lenses, and optical instruments:** paraxial spherical mirrors, the lensmaker's equation, thin-lens imaging and sign conventions, optical power in diopters, and angular magnification for magnifiers, microscopes, and telescopes.
> - **Physical optics:** Young's double-slit interference, thin-film boundary phase shifts, single-slit diffraction, diffraction gratings, Rayleigh resolution, Malus's law, and Brewster's polarizing angle.
> - **Special relativity:** Einstein's postulates, the Lorentz factor $\gamma$, time dilation, length contraction, relativistic velocity addition, relativistic momentum, kinetic energy, and mass-energy equivalence ($E = mc^2$).
> - **Quantum physics, atomic standards, and nuclear radiation:** blackbody radiation, Planck quanta, the photoelectric effect, Compton scattering, de Broglie matter waves, Heisenberg uncertainty, Bohr hydrogen transitions, Kr-86 and Cs-133 metrological standards, exponential radioactive decay, scintillation detectors, and tokamak plasma confinement.

**Sources.** *Lesson 14 Physics Reviewer Deck*, slides 20, 27, 39, 40, 100, and 137 (cited as Lesson 14); *ES Mechanical Engineering Review Conversion & Constants Tables*, pp. 5, 9, and 24 (cited as ES Tables); and standard calculus-based university physics covering Sections 8.13 and 8.14 of the MESL curriculum (cited as MESL 8.13 and MESL 8.14).

**How to read this pack.** Sections 1 and 2 treat light in the short-wavelength ray limit (geometric optics and photometry). Section 3 restores the full wave nature of light by extending the superposition and boundary phase rules of [[Oscillations, Mechanical Waves, and Sound]] to electromagnetic waves. Sections 4 and 5 cover high-speed mechanics (special relativity) and microscopic energy quantization (quantum and nuclear physics). Worked examples sit immediately below the relations they apply, followed by folded self-checks and a 3-minute board solving guide.

**Assumed background.** Traveling waves, frequency invariance across boundaries, superposition, fixed-end vs. free-end phase shifts, and the inverse-square intensity law from [[Oscillations, Mechanical Waves, and Sound]]; SI/English unit conversions from [[Units, Dimensions, Conversions, and Measurement]]; kinetic energy and conservation of energy from [[Work, Energy, Power, and Linear Momentum]]; Stefan-Boltzmann thermal radiation from [[Heat, Kinetic Theory, and Thermodynamics (Physics Level)]]; and trigonometric identities from [[Plane and Spherical Trigonometry]].

---

## 1. Nature of light, reflection, refraction, and photometry

### 1.1 Electromagnetic waves, speed of light, and optical energy balance

Visible light is a narrow band of transverse electromagnetic waves with vacuum wavelengths $\lambda_0$ from roughly $400\ \text{nm}$ (violet) to $700\ \text{nm}$ (red). Unlike the mechanical waves on strings and sound waves in [[Oscillations, Mechanical Waves, and Sound]], electromagnetic waves need no material medium because a time-varying electric field induces a magnetic field and vice versa *(MESL 8.13)*.

In vacuum, every electromagnetic wave from radio waves to gamma rays travels at the same universal speed $c$:

$$c = 2.99792458 \times 10^8\ \text{m/s} \approx 2.998 \times 10^8\ \text{m/s} \approx 3.00 \times 10^5\ \text{km/s}$$

When light enters a transparent dielectric medium such as glass or water, interactions with bound electrons reduce the phase velocity to $v = c/n$, where $n \ge 1$ is the **index of refraction** of the medium *(MESL 8.13)*. Just as a mechanical wave crossing a string junction keeps its incident frequency $f$ fixed, light crossing an optical boundary preserves $f$ while its wavelength contracts:

$$v = \frac{c}{n}, \qquad \lambda_n = \frac{\lambda_0}{n}, \qquad f = \frac{c}{\lambda_0} = \frac{v}{\lambda_n}$$

> [!info] Index of refraction ($n$)
> The **index of refraction** of an optical medium is the dimensionless ratio of the speed of light in vacuum to the speed of light in the medium.
>
> Formula: $n = \dfrac{c}{v} = \dfrac{\lambda_0}{\lambda_n}$
>
> Units: dimensionless ($n = 1$ in vacuum; $n \approx 1.0003$ in air; $n \approx 1.333$ in water; $n \approx 1.50\text{ to }1.52$ in crown glass)
>
> Example: yellow sodium light ($\lambda_0 = 589\ \text{nm}$) entering glass ($n = 1.52$) slows to $v = 1.972 \times 10^8\ \text{m/s}$ and shortens to $\lambda_n = 387.5\ \text{nm}$.
>
> *(MESL 8.13)*

When incident radiant power strikes a surface or slab, conservation of energy splits the beam into three fractions: the **absorptance** $\alpha$ (fraction absorbed as internal energy), the **reflectance** $\rho$ (fraction reflected), and the **transmittance** $\tau$ (fraction transmitted through the body) *(MESL 8.13)*:

$$\alpha + \rho + \tau = 1$$

For an opaque body, $\tau = 0$ and $\alpha + \rho = 1$. For a transparent glazing or filter that transmits $80\%$ and reflects $10\%$, the absorbed fraction is $\alpha = 1 - 0.80 - 0.10 = 0.10$ ($10\%$).

> [!tip] Quick fact
> - **Speed of light in vacuum:** $c = 2.998 \times 10^8\ \text{m/s} \approx 3 \times 10^5\ \text{km/s}$ *(Lesson 14, slide 137; MESL 8.13)*.
> - **Wavelength conversion:** $1\ \text{m} = 10^{10}\ \text{\AA}$ (angstroms), so $1\ \text{\AA} = 0.1\ \text{nm} = 10^{-10}\ \text{m}$ *(ES Tables p. 5)*.
> - **Optical energy balance:** $\alpha + \rho + \tau = 1$ always holds for any surface or slab *(MESL 8.13)*.
> - **Actinic rays** are the ultraviolet-rich portion of sunlight that produces strong photochemical effects on photographic plates and polymer coatings; a **fadometer** tests material resistance to fading under controlled artificial sunlight or UV exposure; and the color of a lubricating oil viewed by reflected light (as opposed to transmitted light) is called its **bloom** *(MESL 8.13)*.

### 1.2 Laws of reflection, Snell's law, and total internal reflection

When apertures and obstacles are much larger than the wavelength ($\lambda \ll d$), diffraction is negligible and light travels in straight lines called **rays** perpendicular to the wavefronts. Ray directions at a smooth interface follow **Fermat's principle of least time**: light takes the path between two points that makes travel time stationary *(MESL 8.13)*.

Minimizing travel time across a mirror gives the **law of reflection**, and minimizing travel time across a boundary between media $n_1$ and $n_2$ gives **Snell's law of refraction**:

$$\theta_r = \theta_i \quad \text{(reflection)}, \qquad n_1 \sin\theta_1 = n_2 \sin\theta_2 \quad \text{(Snell's law)}$$

All angles $\theta_i$, $\theta_r$, $\theta_1$, and $\theta_2$ are measured **from the surface normal**, never from the surface tangent. When light enters a denser medium ($n_2 > n_1$), the ray bends **toward** the normal ($\theta_2 < \theta_1$). When light passes into a rarer medium ($n_2 < n_1$), it bends **away** from the normal ($\theta_2 > \theta_1$).

Because $\sin\theta_2$ cannot exceed $1$, a ray traveling from a denser medium into a rarer medium ($n_1 > n_2$) reaches a grazing exit angle ($\theta_2 = 90^\circ$) at the **critical angle** $\theta_c$:

$$\sin\theta_c = \frac{n_2}{n_1} \qquad (n_1 > n_2)$$

For any incident angle $\theta_1 > \theta_c$, no refracted ray exists and $100\%$ of the incident power reflects back into medium 1. This phenomenon is **total internal reflection (TIR)**, which confines laser pulses inside optical fibers and turns $45^\circ\text{--}90^\circ\text{--}45^\circ$ glass prisms into lossless mirrors *(MESL 8.13)*.

When a ray passes through a flat parallel-sided glass plate of thickness $t$ in air, it exits parallel to its original direction ($\theta_{\text{out}} = \theta_1$) but shifted sideways by the **lateral displacement** $d$:

$$d = t\,\frac{\sin(\theta_1 - \theta_2)}{\cos\theta_2}$$

In real glasses, $n$ decreases slightly with increasing wavelength (normal **dispersion**), so violet light bends more strongly than red light and a prism fans white light into its spectrum.

![[phys2-optics-01-refraction-tir-photometry.webp|580]]
*Geometric optics at an interface and point-source photometry. Panel (a) shows refraction ($\theta_1 < \theta_c$), the grazing critical ray ($\theta_1 = \theta_c$), and total internal reflection ($\theta_1 > \theta_c$) for glass ($n_1 = 1.52$) into air ($n_2 = 1.00$). Panel (b) defines distance $r$, incidence angle $\phi$, and illuminance $E_v = I_v \cos\phi / r^2$ on a horizontal workbench.*

### 1.3 Photometry: luminous flux, luminous intensity, and illuminance

Radiometry measures raw electromagnetic power in watts across all wavelengths. **Photometry** weights that power by the human eye's sensitivity curve (peaking at $555\ \text{nm}$ in green-yellow light) to quantify perceived brightness for lighting engineering *(MESL 8.13)*.

> [!info] Illuminance ($E_v$)
> **Illuminance** is the luminous flux incident per unit surface area. It quantifies how brightly a surface is lit.
>
> Formula: $E_v = \dfrac{\Phi_v}{A} = \dfrac{I_v \cos\phi}{r^2}$
>
> Units: $\text{lux}\ (\text{lx}) = \text{lm/m}^2$; English unit: $\text{foot-candle}\ (\text{fc}) = \text{lm/ft}^2 \approx 10.764\ \text{lx}$
>
> Example: a $150\ \text{cd}$ lamp $2.0\ \text{m}$ directly above a desk produces $E_v = 150 / 2.0^2 = 37.5\ \text{lx}$.
>
> *(Lesson 14, slide 20; MESL 8.13)*

Because a full sphere subtends a solid angle of $\Omega = 4\pi\ \text{sr}$ around a point source, an isotropic point source of **luminous intensity** $I_v$ (in **candelas**, $\text{cd}$, historically called **candlepower**) radiates total **luminous flux** $\Phi_v$ (in **lumens**, $\text{lm}$) at the rate:

$$\Phi_v = 4\pi I_v$$

A one-candlepower ($1\ \text{cd}$) isotropic source therefore emits exactly $4\pi\ \text{lm} \approx 12.57\ \text{lm}$ *(MESL 8.13)*. At a distance $r$ from the source, the flux spreads over a spherical area $4\pi r^2$, recovering the same inverse-square geometry used for sound intensity in [[Oscillations, Mechanical Waves, and Sound]]. If the receiving surface is tilted so its normal makes an angle $\phi$ with the incoming ray, the projected area perpendicular to the beam drops by $\cos\phi$, giving **Lambert's cosine law of illuminance**:

$$E_v = \frac{I_v \cos\phi}{r^2}$$

| Photometric quantity | Symbol | SI unit | Definition / relation |
|---|---|---|---|
| Luminous flux | $\Phi_v$ | lumen ($\text{lm}$) | Total visible light power emitted per second |
| Luminous intensity | $I_v$ | candela ($\text{cd} = \text{lm/sr}$) | Flux per unit solid angle; $\Phi_v = 4\pi I_v$ (isotropic) |
| Illuminance | $E_v$ | lux ($\text{lx} = \text{lm/m}^2$) | Incident flux per unit surface area; $E_v = I_v\cos\phi/r^2$ |
| Luminance | $L_v$ | $\text{cd/m}^2$ ($\text{nit}$) | Intensity per unit projected area of an emitting surface |

> [!tip] Quick fact
> - **Illuminance** is luminous flux incident per unit area ($\text{lm/m}^2 = \text{lux}$), distinct from **luminance** ($\text{cd/m}^2$) and **luminous intensity** ($\text{cd} = \text{lm/sr}$) *(Lesson 14, slide 20)*.
> - A **$1$-candlepower ($1\ \text{cd}$)** isotropic source radiates total luminous flux $\Phi_v = 4\pi\ \text{lm}$ *(MESL 8.13)*.

> [!example] Worked Example 1. Snell's law, glass slab lateral shift, and critical angle
> A beam of yellow sodium light ($\lambda_0 = 589\ \text{nm}$) in air ($n_{\text{air}} = 1.000$) strikes a flat crown-glass plate ($n_{\text{glass}} = 1.52$, thickness $t = 15.0\ \text{mm}$) at an angle of incidence $\theta_1 = 40.0^\circ$. Determine: (a) the angle of refraction $\theta_2$, speed $v$, and wavelength $\lambda_n$ inside the glass; (b) the lateral displacement $d$ of the emerging beam; and (c) the critical angle $\theta_c$ if the glass plate is submerged in water ($n_{\text{water}} = 1.333$). *(MESL 8.13)*
>
> **Basis:** Smooth parallel interfaces; $c = 2.998 \times 10^8\ \text{m/s}$; all angles measured from the normal.
>
> **Step 1. Refracted angle $\theta_2$, wave speed, and wavelength in glass.**
> $$n_{\text{air}}\sin\theta_1 = n_{\text{glass}}\sin\theta_2$$
> $$\sin\theta_2 = \frac{1.000 \times \sin 40.0^\circ}{1.52} = \frac{0.6428}{1.52} = 0.4229$$
> $$\theta_2 = \arcsin(0.4229) = 25.02^\circ$$
> $$v = \frac{c}{n_{\text{glass}}} = \frac{2.998 \times 10^8\ \text{m/s}}{1.52} = 1.972 \times 10^8\ \text{m/s}$$
> $$\lambda_n = \frac{\lambda_0}{n_{\text{glass}}} = \frac{589\ \text{nm}}{1.52} = 387.5\ \text{nm}$$
>
> **Step 2. Lateral displacement through the $15.0\ \text{mm}$ plate.**
> $$d = t\,\frac{\sin(\theta_1 - \theta_2)}{\cos\theta_2}$$
> $$d = (15.0\ \text{mm})\frac{\sin(40.0^\circ - 25.02^\circ)}{\cos 25.02^\circ} = (15.0\ \text{mm})\frac{0.2585}{0.9062} = 4.28\ \text{mm}$$
>
> **Step 3. Critical angle for the glass-to-water interface ($n_1 = 1.52 > n_2 = 1.333$).**
> $$\sin\theta_c = \frac{n_{\text{water}}}{n_{\text{glass}}}$$
> $$\sin\theta_c = \frac{1.333}{1.52} = 0.8770$$
> $$\theta_c = \arcsin(0.8770) = 61.28^\circ$$
>
> > [!success] Answer
> > (a) $\boxed{\theta_2 = 25.02^\circ}$, $\boxed{v = 1.972 \times 10^8\ \text{m/s}}$, $\boxed{\lambda_n = 387.5\ \text{nm}}$; (b) $\boxed{d = 4.28\ \text{mm}}$; (c) $\boxed{\theta_c = 61.28^\circ}$.

> [!example] Worked Example 2. Optical absorption balance and workbench illuminance
> (a) A glass filter transmits $80\%$ and reflects $10\%$ of incident light. What fraction is absorbed? (b) An isotropic $150\ \text{cd}$ shop lamp hangs $h = 2.0\ \text{m}$ above a horizontal inspection bench. Calculate the total luminous flux emitted by the lamp, the illuminance directly beneath it, and the illuminance at a point $P$ located $x = 1.5\ \text{m}$ horizontally from the point directly below the lamp. *(Lesson 14, slide 20; MESL 8.13)*
>
> **Basis:** Point-source isotropic lamp; flat horizontal bench; negligible reflections from room walls.
>
> **Step 1. Absorbed fraction from optical energy balance.**
> $$\alpha = 1 - \tau - \rho$$
> $$\alpha = 1 - 0.80 - 0.10 = 0.10\ (10\%)$$
>
> **Step 2. Total luminous flux and direct-below illuminance ($\phi = 0^\circ$, $r = h = 2.0\ \text{m}$).**
> $$\Phi_v = 4\pi I_v = 4\pi(150\ \text{cd}) = 1885.0\ \text{lm}$$
> $$E_{v,0} = \frac{I_v}{h^2} = \frac{150\ \text{cd}}{(2.0\ \text{m})^2} = 37.50\ \text{lx}$$
>
> **Step 3. Slant distance $r$, incidence cosine $\cos\phi$, and illuminance at point $P$.**
> $$r = \sqrt{h^2 + x^2} = \sqrt{(2.0\ \text{m})^2 + (1.5\ \text{m})^2} = 2.50\ \text{m}$$
> $$\cos\phi = \frac{h}{r} = \frac{2.0\ \text{m}}{2.50\ \text{m}} = 0.80$$
> $$E_{v,P} = \frac{I_v \cos\phi}{r^2} = \frac{(150\ \text{cd})(0.80)}{(2.50\ \text{m})^2} = 19.20\ \text{lx}$$
>
> > [!success] Answer
> > (a) $\boxed{\alpha = 0.10\ (10\%)}$; (b) $\boxed{\Phi_v = 1885.0\ \text{lm}}$, $\boxed{E_{v,0} = 37.50\ \text{lx}}$, $\boxed{E_{v,P} = 19.20\ \text{lx}}$.

---

## 2. Mirrors, thin lenses, and optical instruments

### 2.1 Plane and spherical mirrors

A **plane mirror** reflects diverging rays from an object at distance $s$ in front of the mirror so they appear to diverge from a **virtual, upright, unmagnified image** at equal distance behind the mirror ($s' = -s$, $m = +1$).

Curving a mirror into a spherical cap of radius $R$ bends parallel rays toward or away from a single **focal point** $F$ as long as the rays stay close to the optical axis (**paraxial approximation**, $\sin\theta \approx \theta$). By geometry of the reflection law on a sphere, the focal length is half the radius of curvature *(MESL 8.13)*:

$$f = \frac{R}{2}$$

Tracing two rays from an object of height $h$ at distance $s$ to an image of height $h'$ at distance $s'$ yields the **mirror equation** and **lateral magnification** $m$:

$$\frac{1}{s} + \frac{1}{s'} = \frac{1}{f} = \frac{2}{R}, \qquad m = \frac{h'}{h} = -\frac{s'}{s}$$

> [!info] Real vs. virtual image
> A **real image** forms where actual reflected or refracted light rays physically intersect; it can be projected onto a screen and has $s' > 0$. A **virtual image** forms where backward extensions of diverging rays appear to meet; it cannot be caught on a screen and has $s' < 0$.
>
> Sign check: for a single mirror or thin lens with a real object ($s > 0$), a real image ($s' > 0$) is always **inverted** ($m < 0$), and a virtual image ($s' < 0$) is always **upright** ($m > 0$).
>
> *(MESL 8.13)*

Consistency with signs solves every mirror and lens problem cleanly. Under the standard **real-is-positive sign convention** used in university physics:

| Quantity | Positive ($+$) | Negative ($-$) |
|---|---|---|
| Object distance $s$ | Real object (on incoming-light side) | Virtual object (only in multi-element systems) |
| Image distance $s'$ | Real image (on outgoing-light side) | Virtual image (opposite outgoing-light side) |
| Focal length $f$ | Converging (concave mirror, convex lens) | Diverging (convex mirror, concave lens) |
| Radius of curvature $R$ | Center of curvature $C$ on outgoing side | Center of curvature $C$ on incoming side |
| Magnification $m$ | Upright image | Inverted image |

A **convex mirror** ($f < 0$) always produces a virtual ($s' < 0$), upright ($m > 0$), reduced ($|m| < 1$) image for any real object, which is why wide-angle vehicle side mirrors and blind-spot mirrors use convex surfaces.

> [!tip] Quick fact
> - **Concave mirror** = converging ($f = +R/2 > 0$); **convex mirror** = diverging ($f = -|R|/2 < 0$).
> - **Sign flip at $s = f$:** for a concave mirror or converging lens, moving a real object inside the focal point ($s < f$) flips the image from real and inverted ($s' > 0, m < 0$) to virtual, upright, and magnified ($s' < 0, m > +1$) *(MESL 8.13)*.

### 2.2 Refraction at spherical surfaces and thin lenses

When light refracts across a single spherical boundary of radius $R$ separating medium $n_1$ from medium $n_2$, Snell's law in the paraxial limit gives:

$$\frac{n_1}{s} + \frac{n_2}{s'} = \frac{n_2 - n_1}{R}$$

A **thin lens** consists of two spherical surfaces of radii $R_1$ (front) and $R_2$ (back) separated by a thickness negligible compared to $R_1$, $R_2$, $s$, and $s'$. Applying the single-surface refraction equation twice in series (using the first surface's image as the second surface's object) gives the **lensmaker's equation** for a lens of index $n_{\text{lens}}$ immersed in a surrounding medium of index $n_{\text{med}}$ *(MESL 8.13)*:

$$\frac{1}{f} = \left(\frac{n_{\text{lens}}}{n_{\text{med}}} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$$

In air ($n_{\text{med}} = 1.00$), this simplifies to $\frac{1}{f} = (n - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$. Because the bending strength depends on the **ratio** $n_{\text{lens}}/n_{\text{med}}$, submerging a glass lens in water reduces $(n_{\text{lens}}/n_{\text{med}} - 1)$ and lengthens its focal length by roughly a factor of four for crown glass ($n = 1.50$).

Once $f$ is known, thin-lens imaging follows the **exact same algebraic equations** as spherical mirrors:

$$\frac{1}{s} + \frac{1}{s'} = \frac{1}{f}, \qquad m = \frac{h'}{h} = -\frac{s'}{s}$$

Optometrists and optical engineers often specify lens strength by its **optical power** $P$ in **diopters** ($\text{D} = \text{m}^{-1}$):

$$P = \frac{1}{f\ \text{(in meters)}}$$

For two thin lenses placed in direct contact, their optical powers add directly: $P_{\text{eff}} = P_1 + P_2$, or $\frac{1}{f_{\text{eff}}} = \frac{1}{f_1} + \frac{1}{f_2}$. If the lenses are separated by distance $L$, solve sequentially: compute $s_1'$ from lens 1, set $s_2 = L - s_1'$ (negative if the first image falls past lens 2, creating a virtual object), and compute $s_2'$ from lens 2; total magnification is $m_{\text{total}} = m_1 m_2$ *(MESL 8.13)*.

![[phys2-optics-02-mirrors-lenses-ray-diagrams.webp|580]]
*Principal ray constructions for converging optics with $s > f$. Panel (a) traces the parallel-to-focal and focal-to-parallel rays for a concave spherical mirror ($f = 20\ \text{cm}$, $s = 30\ \text{cm}$, $s' = 60\ \text{cm}$, $m = -2$). Panel (b) traces the parallel, central, and focal rays through a converging thin lens forming a real inverted image on the outgoing side.*

### 2.3 Optical instruments and angular magnification

How large an object looks depends on the **angular size** $\theta$ it subtends at the eye, not its linear height alone. With the unaided eye, the closest comfortable viewing distance is the **near point** $N \approx 25\ \text{cm}$. Optical instruments increase angular size by forming a virtual image that subtends a larger angle $\theta'$, defined by **angular magnification** $M = \theta'/\theta$ *(MESL 8.13)*:

- **Simple magnifier (single converging lens of focal length $f$):**
  - Relaxed eye (image at infinity, $s = f$): $M = \dfrac{N}{f} = \dfrac{25\ \text{cm}}{f}$.
  - Maximum magnification (virtual image at the near point, $s' = -N$): $M = \dfrac{N}{f} + 1$.
- **Compound microscope (objective $f_o$, eyepiece $f_e$, tube length $L$):** the objective forms a real magnified intermediate image ($m_o \approx -L/f_o$), and the eyepiece is a magnifier ($M_e = N/f_e$). Their product gives:
  $$M_{\text{microscope}} = m_o M_e \approx -\frac{L}{f_o}\frac{N}{f_e}$$
- **Astronomical refracting telescope (objective $f_o$, eyepiece $f_e$):** for distant objects viewed with a relaxed eye, the lenses sit at separation $L = f_o + f_e$ and give:
  $$M_{\text{telescope}} = -\frac{f_o}{f_e}$$

> [!example] Worked Example 3. Concave spherical mirror imaging
> A concave spherical mirror has a radius of curvature $R = 40.0\ \text{cm}$. A $4.0\ \text{cm}$ tall object is placed on the optical axis at: (a) $s = 30.0\ \text{cm}$ and (b) $s = 12.0\ \text{cm}$ in front of the mirror. For each position, find the image distance $s'$, lateral magnification $m$, and image character (real/virtual, upright/inverted). *(MESL 8.13)*
>
> **Basis:** Paraxial rays; concave mirror has $R > 0$ and $f = +R/2$.
>
> **Step 1. Focal length of the concave mirror.**
> $$f = \frac{R}{2} = \frac{40.0\ \text{cm}}{2} = +20.0\ \text{cm}$$
>
> **Step 2. Part (a): object at $s = 30.0\ \text{cm}$ ($s > f$).**
> $$\frac{1}{s'} = \frac{1}{f} - \frac{1}{s} = \frac{1}{20.0\ \text{cm}} - \frac{1}{30.0\ \text{cm}} = \frac{3 - 2}{60.0\ \text{cm}} = \frac{1}{60.0\ \text{cm}}$$
> $$s' = +60.0\ \text{cm}$$
> $$m = -\frac{s'}{s} = -\frac{60.0\ \text{cm}}{30.0\ \text{cm}} = -2.00, \qquad h' = m h = (-2.00)(4.0\ \text{cm}) = -8.0\ \text{cm}$$
> Because $s' > 0$ and $m < 0$, the image is **real, inverted, and magnified** ($8.0\ \text{cm}$ tall).
>
> **Step 3. Part (b): object at $s = 12.0\ \text{cm}$ ($s < f$).**
> $$\frac{1}{s'} = \frac{1}{20.0\ \text{cm}} - \frac{1}{12.0\ \text{cm}} = \frac{3 - 5}{60.0\ \text{cm}} = -\frac{2}{60.0\ \text{cm}} = -\frac{1}{30.0\ \text{cm}}$$
> $$s' = -30.0\ \text{cm}$$
> $$m = -\frac{-30.0\ \text{cm}}{12.0\ \text{cm}} = +2.50$$
> Because $s' < 0$ and $m > 0$, the image is **virtual, upright, and magnified** ($2.5\times$ behind the mirror).
>
> > [!success] Answer
> > (a) $\boxed{s' = +60.0\ \text{cm}}$, $\boxed{m = -2.00}$ (real, inverted, $h' = -8.0\ \text{cm}$); (b) $\boxed{s' = -30.0\ \text{cm}}$, $\boxed{m = +2.50}$ (virtual, upright).

> [!example] Worked Example 4. Symmetric biconvex thin lens in air vs. water
> A symmetric biconvex glass lens ($n_{\text{lens}} = 1.50$) has surface radii $|R_1| = |R_2| = 20.0\ \text{cm}$. Calculate: (a) its focal length and optical power in air ($n_{\text{air}} = 1.00$), (b) its focal length and optical power when submerged in water ($n_{\text{water}} = 1.333$), and (c) the image location and magnification in air for an object placed at $s = 30.0\ \text{cm}$. *(MESL 8.13)*
>
> **Basis:** Thin-lens paraxial approximation; for a biconvex lens, the front surface curves away from incoming light ($R_1 = +20.0\ \text{cm}$) and the back surface curves toward incoming light ($R_2 = -20.0\ \text{cm}$).
>
> **Step 1. Focal length and power in air.**
> $$\frac{1}{f_{\text{air}}} = \left(\frac{n_{\text{lens}}}{n_{\text{air}}} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$$
> $$\frac{1}{f_{\text{air}}} = (1.50 - 1)\left(\frac{1}{20.0\ \text{cm}} - \frac{1}{-20.0\ \text{cm}}\right) = (0.50)\left(\frac{2}{20.0\ \text{cm}}\right) = 0.0500\ \text{cm}^{-1}$$
> $$f_{\text{air}} = +20.00\ \text{cm} = +0.2000\ \text{m}, \qquad P_{\text{air}} = \frac{1}{0.2000\ \text{m}} = +5.00\ \text{D}$$
>
> **Step 2. Focal length and power in water.**
> $$\frac{1}{f_{\text{water}}} = \left(\frac{1.50}{1.333} - 1\right)\left(\frac{2}{20.0\ \text{cm}}\right) = (0.12528)(0.1000\ \text{cm}^{-1}) = 0.012528\ \text{cm}^{-1}$$
> $$f_{\text{water}} = +79.82\ \text{cm} = +0.7982\ \text{m}, \qquad P_{\text{water}} = \frac{1}{0.7982\ \text{m}} = +1.25\ \text{D}$$
>
> **Step 3. Image distance and magnification in air for $s = 30.0\ \text{cm}$.**
> $$\frac{1}{s'} = \frac{1}{20.00\ \text{cm}} - \frac{1}{30.0\ \text{cm}} = \frac{1}{60.00\ \text{cm}} \implies s' = +60.00\ \text{cm}$$
> $$m = -\frac{s'}{s} = -\frac{60.00\ \text{cm}}{30.0\ \text{cm}} = -2.00$$
>
> > [!success] Answer
> > (a) $\boxed{f_{\text{air}} = +20.00\ \text{cm}}$, $\boxed{P_{\text{air}} = +5.00\ \text{D}}$; (b) $\boxed{f_{\text{water}} = +79.82\ \text{cm}}$, $\boxed{P_{\text{water}} = +1.25\ \text{D}}$; (c) $\boxed{s' = +60.00\ \text{cm}}$, $\boxed{m = -2.00}$ (real, inverted).

---

## 3. Physical optics: wave interference, diffraction, and polarization

### 3.1 Coherence and Young's double-slit interference

When light passes through slits or apertures whose dimensions approach the wavelength $\lambda$, rays no longer tell the full story. The electric fields of overlapping waves add algebraically by the **principle of superposition** introduced in Section 4.1 of [[Oscillations, Mechanical Waves, and Sound]] *(MESL 8.13)*.

To produce a stationary interference pattern on a screen, the overlapping light waves must be **coherent**: they must share the same frequency and maintain a constant phase relationship over time. Two ordinary incandescent bulbs are incoherent because their atoms emit independent random wave trains; splitting a single monochromatic beam through two narrow slits separated by distance $d$ guarantees coherence.

At a distant screen ($L \gg d$) at angle $\theta$ from the centerline, the path-length difference between the two slits is $\Delta r = d\sin\theta$, so the phase difference is $\Delta\phi = \frac{2\pi}{\lambda} d\sin\theta$. Directly matching the interference conditions from [[Oscillations, Mechanical Waves, and Sound]]:

- **Bright fringes (constructive interference):** $d\sin\theta = m\lambda \qquad (m = 0, \pm 1, \pm 2, \dots)$
- **Dark fringes (destructive interference):** $d\sin\theta = \left(m + \frac{1}{2}\right)\lambda \qquad (m = 0, \pm 1, \pm 2, \dots)$

For small angles ($\sin\theta \approx \tan\theta = y/L$), bright fringes sit at $y_m = m\lambda L / d$, so adjacent bright (or adjacent dark) fringes are equally spaced by:

$$\Delta y = \frac{\lambda L}{d}$$

Because optical intensity is proportional to the square of electric field amplitude ($I \propto E_0^2$), two equal-intensity slits ($I_0$ each) produce a double-slit intensity distribution:

$$I = 4 I_0 \cos^2\!\left(\frac{\Delta\phi}{2}\right) = I_{\max} \cos^2\!\left(\frac{\pi d \sin\theta}{\lambda}\right)$$

### 3.2 Thin-film interference and boundary phase shifts

Soap bubbles, oil slicks on wet pavement, and anti-reflective coatings on camera lenses all work by interference between light reflected from the **top surface** and light reflected from the **bottom surface** of a thin transparent film of thickness $t$ and index $n_f$.

The governing phase rule is the exact optical counterpart of the string-boundary rule in Section 4.2 of [[Oscillations, Mechanical Waves, and Sound]] *(MESL 8.13)*:

- **Hard reflection ($n_{\text{next}} > n_{\text{prev}}$):** entering an optically denser medium acts like a fixed string end and inverts the reflected electric field by **$\pi\ \text{rad}$** (equivalent to an extra half-wavelength $\lambda/2$ of path difference).
- **Soft reflection ($n_{\text{next}} < n_{\text{prev}}$):** reflecting off an optically rarer medium acts like a free string end and produces **$0\ \text{rad}$ phase shift**.

For near-normal incidence, the round-trip optical path difference inside the film is $2 n_f t$. Always count the number of hard reflections (0, 1, or 2) before picking the constructive/destructive formula:

| Relative phase shifts at the two surfaces | Constructive (bright reflection) | Destructive (anti-reflective) | Typical example |
|---|---|---|---|
| **Same** (0 shifts or 2 shifts) | $2 n_f t = m\lambda_0$ | $2 n_f t = \left(m + \frac{1}{2}\right)\lambda_0$ | $\text{MgF}_2$ ($1.38$) on glass ($1.52$) in air ($1.00$) |
| **Opposite** (exactly 1 shift) | $2 n_f t = \left(m + \frac{1}{2}\right)\lambda_0$ | $2 n_f t = m\lambda_0$ | Soap film ($1.33$) in air ($1.00$ on both sides) |

> [!tip] Quick fact
> - **Boundary phase rule:** light reflecting from a higher-index medium ($n_2 > n_1$) undergoes a $\pi\ \text{rad}$ ($\lambda/2$) phase flip; reflecting from a lower-index medium ($n_2 < n_1$) has zero phase flip *(MESL 8.13)*.
> - **Quarter-wave anti-reflective coating:** when $n_{\text{air}} < n_f < n_{\text{glass}}$, both reflections flip by $\pi$, so the minimum non-reflecting thickness is $t_{\min} = \lambda_0 / (4 n_f)$ *(MESL 8.13)*.

### 3.3 Single-slit diffraction, diffraction gratings, and Rayleigh resolution

Even a **single slit** of width $a$ produces bright and dark bands because different parts of the same wavefront act as secondary sources (the **Huygens-Fresnel principle**) and interfere with one another. Pairing the top half of the slit against the bottom half shows that complete destructive interference occurs whenever the path difference across the full slit width $a$ is a nonzero integer number of wavelengths *(MESL 8.13)*:

$$a\sin\theta = m\lambda \qquad (m = \pm 1, \pm 2, \pm 3, \dots) \quad \text{(single-slit dark fringes)}$$

Notice the critical trap: $a\sin\theta = m\lambda$ locates **dark** fringes for a single slit (with $m = 0$ excluded, because $m = 0$ is the wide central bright maximum of full width $W_{\text{central}} = 2\lambda L / a$), whereas $d\sin\theta = m\lambda$ locates **bright** fringes for a double slit or grating.

A **diffraction grating** with $N$ evenly spaced slits (slit spacing $d = 1 / (\text{lines per unit length})$) sharpens the bright maxima into narrow spectral lines located at:

$$d\sin\theta = m\lambda \qquad (m = 0, \pm 1, \pm 2, \dots)$$

Because $|\sin\theta| < 1$, the highest observable spectral order is the greatest integer strictly less than $d/\lambda$.

For a **circular aperture** of diameter $D$ (such as a camera lens, telescope, or human pupil), diffraction blurs every point star into an Airy disk whose first dark ring sits at $\sin\theta = 1.22\,\lambda / D$. Under **Rayleigh's criterion**, two point sources are just barely resolved when the central maximum of one falls on the first dark ring of the other *(MESL 8.13)*:

$$\theta_{\min} \approx 1.22\,\frac{\lambda}{D} \qquad (\theta_{\min}\ \text{in radians})$$

### 3.4 Polarization of light

Because light is a **transverse** electromagnetic wave (unlike longitudinal sound waves in air), its electric field vector $\vec{E}$ can oscillate in any direction perpendicular to the propagation direction. Unpolarized light (sunlight or a filament bulb) contains all transverse orientations equally; passing it through a linear polarizing sheet cuts its intensity strictly in half:

$$I_1 = \frac{1}{2} I_0 \qquad \text{(unpolarized light through an ideal polarizer)}$$

When linearly polarized light of intensity $I_1$ strikes a second polarizer (an **analyzer**) whose transmission axis makes an angle $\theta$ with the incoming polarization direction, only the electric-field component $E_1\cos\theta$ passes through. Squaring the field amplitude gives **Malus's law** *(MESL 8.13)*:

$$I = I_1 \cos^2\theta$$

Reflected light from a flat dielectric surface (water, road asphalt, glass) becomes **completely polarized parallel to the surface** when the reflected and refracted rays are perpendicular ($\theta_p + \theta_2 = 90^\circ$). Substituting $\sin\theta_2 = \cos\theta_p$ into Snell's law yields **Brewster's law** for the polarizing angle $\theta_p$:

$$\tan\theta_p = \frac{n_2}{n_1}$$

![[phys2-optics-03-interference-diffraction-polarization.webp|580]]
*Wave interference, diffraction modulation, and linear polarization. Panel (a) plots double-slit fringes inside the single-slit diffraction envelope for $d = 4a$; order $m = 4$ is missing because it coincides with the first diffraction minimum. Panel (b) shows Malus's law $I = I_1\cos^2\theta$, which falls to $0.75 I_1$ at $30^\circ$ and zero at $90^\circ$.*

> [!example] Worked Example 5. Young's double-slit fringes and anti-reflective thin-film coating
> (a) Red He-Ne laser light ($\lambda = 632.8\ \text{nm}$) passes through two slits separated by $d = 0.25\ \text{mm}$ onto a screen $L = 2.00\ \text{m}$ away. Find the fringe spacing $\Delta y$, the position of the 3rd-order bright fringe ($m = 3$), and the position of the 2nd dark fringe from the center. (b) Find the minimum thickness of a magnesium fluoride coating ($n_f = 1.38$) on crown glass ($n_g = 1.52$) to eliminate reflection of green light ($\lambda_0 = 550\ \text{nm}$) in air. *(MESL 8.13)*
>
> **Basis:** Small-angle approximation ($L \gg d$) for part (a); normal incidence in air ($n_{\text{air}} = 1.00$) for part (b).
>
> **Step 1. Double-slit fringe spacing and positions.**
> $$\Delta y = \frac{\lambda L}{d} = \frac{(632.8 \times 10^{-9}\ \text{m})(2.00\ \text{m})}{0.25 \times 10^{-3}\ \text{m}} = 5.062 \times 10^{-3}\ \text{m} = 5.062\ \text{mm}$$
> $$y_{3,\text{bright}} = 3\,\Delta y = 3(5.062\ \text{mm}) = 15.19\ \text{mm}$$
> The 1st dark fringe corresponds to $m = 0$ ($0.5\,\Delta y$), so the 2nd dark fringe corresponds to $m = 1$ ($1.5\,\Delta y$):
> $$y_{2\text{nd dark}} = \left(1 + \frac{1}{2}\right)\Delta y = 1.5(5.062\ \text{mm}) = 7.59\ \text{mm}$$
>
> **Step 2. Count boundary phase shifts for the $\text{MgF}_2$ coating.**
> Air ($1.00$) $\to$ $\text{MgF}_2$ ($1.38$): $n_f > n_{\text{air}}$, so reflection adds a $\pi$ phase shift.
> $\text{MgF}_2$ ($1.38$) $\to$ glass ($1.52$): $n_g > n_f$, so reflection adds a second $\pi$ phase shift.
> Because both reflected beams undergo the same shift, the relative boundary shift is $0$.
>
> **Step 3. Minimum thickness for destructive interference ($m = 0$).**
> $$2 n_f t_{\min} = \left(0 + \frac{1}{2}\right)\lambda_0 \implies t_{\min} = \frac{\lambda_0}{4 n_f}$$
> $$t_{\min} = \frac{550\ \text{nm}}{4(1.38)} = 99.6\ \text{nm}$$
>
> > [!success] Answer
> > (a) $\boxed{\Delta y = 5.062\ \text{mm}}$, $\boxed{y_{3,\text{bright}} = 15.19\ \text{mm}}$, $\boxed{y_{2\text{nd dark}} = 7.59\ \text{mm}}$; (b) $\boxed{t_{\min} = 99.6\ \text{nm}}$.

> [!example] Worked Example 6. Diffraction grating, Malus's law, and Brewster's angle
> (a) Monochromatic green light ($\lambda = 520\ \text{nm}$) strikes a diffraction grating ruled with $500\ \text{lines/mm}$. Find the angles of the first-order ($m = 1$) and second-order ($m = 2$) bright lines and the highest observable order $m_{\max}$. (b) Unpolarized light of intensity $I_0 = 80.0\ \text{W/m}^2$ passes through two ideal polarizers whose axes are set $30.0^\circ$ apart; find the transmitted intensity $I_2$, and compute Brewster's angle for light in air reflecting off glass ($n = 1.52$). *(MESL 8.13)*
>
> **Basis:** Normal incidence on grating; ideal polarizers with zero absorption loss along the pass axis.
>
> **Step 1. Grating spacing $d$, order angles, and maximum order.**
> $$d = \frac{1\ \text{mm}}{500} = 2.00 \times 10^{-3}\ \text{mm} = 2.00 \times 10^{-6}\ \text{m} = 2000\ \text{nm}$$
> $$\sin\theta_1 = \frac{1 \times 520\ \text{nm}}{2000\ \text{nm}} = 0.2600 \implies \theta_1 = \arcsin(0.2600) = 15.07^\circ$$
> $$\sin\theta_2 = \frac{2 \times 520\ \text{nm}}{2000\ \text{nm}} = 0.5200 \implies \theta_2 = \arcsin(0.5200) = 31.33^\circ$$
> $$m_{\max} = \left\lfloor \frac{d}{\lambda} \right\rfloor = \left\lfloor \frac{2000\ \text{nm}}{520\ \text{nm}} \right\rfloor = \lfloor 3.846 \rfloor = 3$$
>
> **Step 2. Transmitted intensity through the polarizer-analyzer pair.**
> $$I_1 = \frac{1}{2} I_0 = \frac{80.0\ \text{W/m}^2}{2} = 40.0\ \text{W/m}^2$$
> $$I_2 = I_1 \cos^2 30.0^\circ = (40.0\ \text{W/m}^2)(0.8660)^2 = (40.0\ \text{W/m}^2)(0.7500) = 30.0\ \text{W/m}^2$$
>
> **Step 3. Brewster's polarizing angle for air-to-glass reflection.**
> $$\theta_p = \arctan\!\left(\frac{n_2}{n_1}\right) = \arctan\!\left(\frac{1.52}{1.00}\right) = 56.66^\circ$$
>
> > [!success] Answer
> > (a) $\boxed{\theta_1 = 15.07^\circ}$, $\boxed{\theta_2 = 31.33^\circ}$, $\boxed{m_{\max} = 3}$; (b) $\boxed{I_2 = 30.0\ \text{W/m}^2}$, $\boxed{\theta_p = 56.66^\circ}$.

---

## 4. Special relativity

### 4.1 Einstein's two postulates and the Lorentz factor

Classical Newtonian mechanics assumes that time ticks identically for every observer and that velocities add linearly ($u = u' + v$). That picture breaks down when speeds approach $c$, because Maxwell's equations predict a fixed vacuum light speed $c$ regardless of source or observer motion. In 1905, Einstein resolved the contradiction by building **special relativity** on two postulates *(MESL 8.14)*:

1. **Principle of relativity:** the laws of physics have the same mathematical form in all inertial (non-accelerating) reference frames.
2. **Constancy of the speed of light:** the speed of light in vacuum has the same value $c = 2.998 \times 10^8\ \text{m/s}$ in every inertial frame, independent of the motion of the source or observer.

A direct consequence of the second postulate is that **no signal, particle, or energy can be transmitted faster than $c$** *(MESL 8.14)*. Every relativistic transformation scales through the dimensionless speed ratio $\beta = v/c$ and the **Lorentz factor** $\gamma$:

$$\beta = \frac{v}{c}, \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}} = \frac{1}{\sqrt{1 - \beta^2}} \ge 1$$

At everyday engineering speeds ($v \ll c$), $\gamma \approx 1 + \frac{1}{2}\beta^2 \approx 1$ and the relativistic formulas reduce to Newtonian mechanics. As $v \to c$, $\gamma \to \infty$.

> [!tip] Quick fact
> - **Special vs. general relativity:** time dilation, length contraction, and relativistic momentum/energy increase are direct consequences of **special relativity** (inertial frames, flat spacetime). **Space warping (gravitational curvature of spacetime)** belongs to **general relativity**, not special relativity *(MESL 8.14)*.
> - **Cosmic speed limit:** the postulate that no signal or energy can travel faster than $c$ is part of **Einstein's law (special relativity)** *(MESL 8.14)*.

### 4.2 Time dilation, length contraction, and relativistic velocity addition

Because every observer measures the same light speed $c$, a light pulse bouncing vertically inside a moving train travels a longer diagonal path as seen from the ground. For the speed to remain $c$ on the longer path, the ground clock must record a longer time interval.

- **Time dilation:** let $\Delta t_0$ be the **proper time** measured by a single clock at rest relative to two events occurring at the same location. Any observer moving at speed $v$ relative to that clock measures a longer (dilated) time interval:
  $$\Delta t = \gamma \Delta t_0 = \frac{\Delta t_0}{\sqrt{1 - v^2/c^2}}$$
- **Length contraction:** let $L_0$ be the **proper length** of an object measured in the frame where it is at rest. An observer moving at speed $v$ parallel to that dimension measures a shorter (contracted) length:
  $$L = \frac{L_0}{\gamma} = L_0 \sqrt{1 - \frac{v^2}{c^2}}$$
  Dimensions perpendicular to the velocity vector are unchanged.
- **Relativistic velocity addition:** if frame $S'$ moves at speed $v$ along $+x$ relative to frame $S$, and an object moves at $u_x'$ in $S'$, its speed $u_x$ in $S$ is:
  $$u_x = \frac{u_x' + v}{1 + u_x' v / c^2}$$
  Even if $u_x' = c$, this formula returns $u_x = (c + v)/(1 + v/c) = c$, which satisfies the second postulate directly.

### 4.3 Relativistic momentum, kinetic energy, and mass-energy equivalence

To preserve conservation of momentum and energy in high-speed collisions across all inertial frames, linear momentum and energy must include $\gamma$ *(Lesson 14, slides 100 and 137; MESL 8.14)*:

$$\vec{p} = \gamma m \vec{v}, \qquad E = \gamma m c^2, \qquad E_0 = m c^2, \qquad K = E - E_0 = (\gamma - 1) m c^2$$

> [!info] Rest energy and mass-energy equivalence ($E = mc^2$)
> **Rest energy** $E_0 = mc^2$ is the intrinsic energy a body possesses solely by virtue of its mass $m$ when at rest. Mass and energy are interconvertible, with $m$ directly proportional to energy $E$ and inversely proportional to $c^2$ ($m = E/c^2$).
>
> Formula: $E_0 = m c^2$, $\quad E^2 = (pc)^2 + (mc^2)^2$
>
> Units: $E$ in $\text{J}$ or $\text{MeV}$ ($1\ \text{eV} = 1.602 \times 10^{-19}\ \text{J}$); electron rest energy $m_e c^2 = 0.5110\ \text{MeV}$
>
> Example: converting $1.00\ \text{g}$ of mass completely into energy releases $E = (1.00 \times 10^{-3}\ \text{kg})(2.998 \times 10^8\ \text{m/s})^2 = 8.99 \times 10^{13}\ \text{J} \approx 25.0\ \text{GWh}$.
>
> *(Lesson 14, slides 100 and 137; ES Tables p. 9; MESL 8.14)*

Eliminating $v$ between $p = \gamma m v$ and $E = \gamma m c^2$ gives the **energy-momentum invariant** valid for both massive particles and massless photons ($m = 0 \implies E = pc$):

$$E^2 = (pc)^2 + (mc^2)^2$$

Note a terminology distinction between older board reviewers and modern university physics: older texts sometimes write "relativistic mass" $m_{\text{rel}} = \gamma m_0$ and speak of "mass increase" with speed, whereas modern physics keeps $m$ strictly as the invariant **rest mass** and attributes the $\gamma$ factor to momentum $p = \gamma m v$ and total energy $E = \gamma m c^2$.[^rel-mass]

![[phys2-optics-04-special-relativity-gamma-energy.webp|580]]
*Relativistic scaling with speed ratio $\beta = v/c$. Panel (a) plots the Lorentz factor $\gamma = 1/\sqrt{1-\beta^2}$ approaching the vertical asymptote at $v = c$. Panel (b) compares relativistic kinetic energy $(\gamma - 1)mc^2$ against the classical $\frac{1}{2}mv^2$ approximation; the two curves diverge rapidly above $0.5c$.*

> [!example] Worked Example 7. Muon time dilation and atmospheric length contraction
> Cosmic-ray muons created in the upper atmosphere travel toward Earth at $v = 0.98c$. A muon at rest has a proper mean lifetime $\Delta t_0 = 2.20\ \mu\text{s}$. Calculate: (a) the Lorentz factor $\gamma$, (b) the mean lifetime $\Delta t$ measured by an observer on Earth, (c) the distance $L_{\text{Earth}}$ the muon travels in Earth's frame during one mean lifetime, and (d) that same atmospheric thickness $L_{\text{muon}}$ as measured in the muon's own rest frame. *(MESL 8.14)*
>
> **Basis:** Inertial frames; constant speed $v = 0.98c$; $c = 2.998 \times 10^8\ \text{m/s}$.
>
> **Step 1. Lorentz factor $\gamma$.**
> $$\gamma = \frac{1}{\sqrt{1 - \beta^2}} = \frac{1}{\sqrt{1 - (0.98)^2}} = \frac{1}{\sqrt{0.0396}} = 5.0252$$
>
> **Step 2. Dilated lifetime in Earth's frame.**
> $$\Delta t = \gamma \Delta t_0 = (5.0252)(2.20 \times 10^{-6}\ \text{s}) = 11.06 \times 10^{-6}\ \text{s} = 11.06\ \mu\text{s}$$
>
> **Step 3. Distance traveled in Earth's frame and contracted distance in the muon's frame.**
> $$L_{\text{Earth}} = v \Delta t = (0.98)(2.998 \times 10^8\ \text{m/s})(11.06 \times 10^{-6}\ \text{s}) = 3249\ \text{m} = 3.25\ \text{km}$$
> $$L_{\text{muon}} = \frac{L_{\text{Earth}}}{\gamma} = \frac{3249\ \text{m}}{5.0252} = 646.4\ \text{m} = 0.646\ \text{km}$$
> Sanity check: in the muon's rest frame, $v \Delta t_0 = (0.98)(2.998 \times 10^8\ \text{m/s})(2.20 \times 10^{-6}\ \text{s}) = 646.4\ \text{m}$, so both frames agree the muon reaches the ground.
>
> > [!success] Answer
> > (a) $\boxed{\gamma = 5.025}$; (b) $\boxed{\Delta t = 11.06\ \mu\text{s}}$; (c) $\boxed{L_{\text{Earth}} = 3.25\ \text{km}}$; (d) $\boxed{L_{\text{muon}} = 0.646\ \text{km}}$.

> [!example] Worked Example 8. Relativistic electron energy, momentum, and $E = mc^2$
> (a) An electron ($m_e = 9.109 \times 10^{-31}\ \text{kg}$, rest energy $E_0 = 0.5110\ \text{MeV}$) is accelerated to $v = 0.80c$. Find its Lorentz factor $\gamma$, total energy $E$, relativistic kinetic energy $K$ (comparing with the classical formula $\frac{1}{2}m_e v^2$), and relativistic momentum $p$. (b) How much energy in joules and gigawatt-hours is equivalent to $1.00\ \text{g}$ of rest mass? *(Lesson 14, slides 100 and 137; MESL 8.14)*
>
> **Basis:** $c = 2.998 \times 10^8\ \text{m/s}$; $1\ \text{kWh} = 3.6 \times 10^6\ \text{J}$.
>
> **Step 1. Lorentz factor and energies at $v = 0.80c$.**
> $$\gamma = \frac{1}{\sqrt{1 - (0.80)^2}} = \frac{1}{\sqrt{0.36}} = \frac{1}{0.60} = 1.6667$$
> $$E = \gamma E_0 = (1.6667)(0.5110\ \text{MeV}) = 0.8517\ \text{MeV}$$
> $$K_{\text{rel}} = (\gamma - 1) E_0 = (0.6667)(0.5110\ \text{MeV}) = 0.3407\ \text{MeV}$$
> Classical comparison: $K_{\text{classical}} = \frac{1}{2} E_0 \beta^2 = 0.5(0.5110\ \text{MeV})(0.80)^2 = 0.1635\ \text{MeV}$, which underestimates the true kinetic energy by more than $50\%$.
>
> **Step 2. Relativistic momentum.**
> $$p = \gamma m_e v = (1.6667)(9.109 \times 10^{-31}\ \text{kg})(0.80 \times 2.998 \times 10^8\ \text{m/s}) = 3.641 \times 10^{-22}\ \text{kg}\cdot\text{m/s}$$
>
> **Step 3. Rest energy of $1.00\ \text{g}$ ($1.00 \times 10^{-3}\ \text{kg}$).**
> $$E = m c^2 = (1.00 \times 10^{-3}\ \text{kg})(2.9979 \times 10^8\ \text{m/s})^2 = 8.988 \times 10^{13}\ \text{J} = 89.88\ \text{TJ}$$
> $$E_{\text{GWh}} = \frac{8.988 \times 10^{13}\ \text{J}}{3.6 \times 10^{12}\ \text{J/GWh}} = 24.97\ \text{GWh}$$
>
> > [!success] Answer
> > (a) $\boxed{\gamma = 1.667}$, $\boxed{E = 0.8517\ \text{MeV}}$, $\boxed{K = 0.3407\ \text{MeV}}$, $\boxed{p = 3.641 \times 10^{-22}\ \text{kg}\cdot\text{m/s}}$; (b) $\boxed{E = 8.988 \times 10^{13}\ \text{J} = 24.97\ \text{GWh}}$.

---

## 5. Quantum physics, atomic structure, and nuclear radiation

### 5.1 Blackbody radiation, Planck's quanta, and the photoelectric effect

A **blackbody** is an idealized body that absorbs $100\%$ of incident radiation ($\alpha = 1$, emissivity $\varepsilon = 1$) and, when heated to incandescence, emits a continuous thermal spectrum determined solely by its absolute temperature $T$ *(ES Tables p. 24; MESL 8.14)*. As covered in [[Heat, Kinetic Theory, and Thermodynamics (Physics Level)]], its total radiated power per unit area follows the **Stefan-Boltzmann law**, while its peak emission wavelength shifts toward shorter wavelengths with rising temperature by **Wien's displacement law**:

$$I = \sigma T^4 \quad \left(\sigma = 5.67 \times 10^{-8}\ \frac{\text{W}}{\text{m}^2\cdot\text{K}^4}\right), \qquad \lambda_{\max} T = 2.898 \times 10^{-3}\ \text{m}\cdot\text{K}$$

Classical electromagnetism predicted infinite ultraviolet emission from a hot cavity (the ultraviolet catastrophe). In 1900, Max Planck resolved the discrepancy by proposing that electromagnetic energy is exchanged with matter in discrete packets called **quanta** (later named **photons** by Einstein) *(MESL 8.14)*:

$$E = hf = \frac{hc}{\lambda}$$

where Planck's constant is $h = 6.626 \times 10^{-34}\ \text{J}\cdot\text{s} = 4.136 \times 10^{-15}\ \text{eV}\cdot\text{s}$, and the engineering shortcut for photon energy in electron-volts is:

$$E\ (\text{eV}) = \frac{1239.8\ \text{eV}\cdot\text{nm}}{\lambda\ (\text{nm})} \approx \frac{1240}{\lambda\ (\text{nm})}$$

In the **photoelectric effect**, shining high-frequency light on a clean metal surface ejects electrons. Classical wave theory failed because increasing light intensity at low frequency never ejects a single electron, whereas even dim ultraviolet light ejects electrons instantaneously. Einstein explained this with a one-photon-to-one-electron energy balance: an electron requires a minimum escape energy called the **work function** $\phi$ to leave the metal surface *(MESL 8.14)*:

$$K_{\max} = hf - \phi = \frac{hc}{\lambda} - \phi = e V_0$$

where $V_0$ is the **stopping potential** (in volts) required to halt the fastest photoelectrons, and the **threshold frequency** $f_0 = \phi/h$ (or cutoff wavelength $\lambda_0 = hc/\phi$) sets the emission boundary:

- If $hf < \phi$ (or $\lambda > \lambda_0$), **no electron is ejected**, no matter how bright the light is.
- If $hf > \phi$, electrons are ejected with maximum kinetic energy $K_{\max} = hf - \phi$; increasing intensity increases the **number** of ejected electrons (photocurrent) but does not change $K_{\max}$.

> [!tip] Quick fact
> - **Wave-particle duality:** light propagates as a wave (interference, diffraction) but exchanges energy with matter in discrete **quanta** (photons) of energy $E = hf$ *(MESL 8.14)*.
> - **Photoelectric cutoff:** if the incident photon energy is less than the work function ($hf < \phi$), **an electron will not be ejected** *(MESL 8.14)*.
> - **Blackbody:** a theoretical body ($\varepsilon = 1$) that absorbs all incident radiation and emits a continuous light-ray spectrum when heated to incandescence *(ES Tables p. 24; MESL 8.14)*.

### 5.2 Compton scattering, de Broglie matter waves, and Heisenberg uncertainty

Because a photon has zero rest mass ($m = 0$), the relativistic invariant $E^2 = (pc)^2 + (mc^2)^2$ gives a photon linear momentum:

$$p = \frac{E}{c} = \frac{h}{\lambda}$$

When an X-ray photon collides elastically with a loosely bound electron (**Compton scattering**), it transfers energy and momentum to the electron, so the scattered photon emerges at angle $\theta$ with a longer wavelength shifted by:

$$\Delta\lambda = \lambda' - \lambda = \frac{h}{m_e c}(1 - \cos\theta) = (2.426\ \text{pm})(1 - \cos\theta)$$

Louis de Broglie reversed the photon momentum relation and proposed that material particles of momentum $p = mv$ (or $\gamma mv$) also exhibit wave behavior with **de Broglie wavelength**:

$$\lambda = \frac{h}{p} = \frac{h}{mv}$$

This matter-wave diffraction is the operating principle of electron microscopes, which achieve sub-nanometer resolution because accelerated electrons have far shorter wavelengths than visible light.

Because localized particles are built from wave packets spanning a range of wavelengths, position and momentum cannot both be sharp simultaneously. **Heisenberg's uncertainty principle** states the fundamental quantum limits ($\hbar = h / 2\pi = 1.055 \times 10^{-34}\ \text{J}\cdot\text{s}$) *(MESL 8.14)*:

$$\Delta x\,\Delta p_x \ge \frac{\hbar}{2}, \qquad \Delta E\,\Delta t \ge \frac{\hbar}{2}$$

### 5.3 Bohr atom, line spectra, and SI atomic standards

In the **Bohr model** of the hydrogen atom, an electron orbits the proton only in discrete stationary orbits where angular momentum is quantized ($L = n\hbar$, $n = 1, 2, 3, \dots$). The allowed energy levels and emitted/absorbed photon energies during a transition from $n_i$ to $n_f$ are *(MESL 8.14)*:

$$E_n = -\frac{13.6\ \text{eV}}{n^2}, \qquad \frac{1}{\lambda} = R_H \left(\frac{1}{n_f^2} - \frac{1}{n_i^2}\right) \quad (R_H = 1.097 \times 10^7\ \text{m}^{-1})$$

Transitions terminating at $n_f = 1$ produce the ultraviolet **Lyman series**; transitions terminating at $n_f = 2$ produce the visible **Balmer series**; and transitions terminating at $n_f = 3$ produce the infrared **Paschen series**.

Because atomic transition frequencies are invariant everywhere in the universe, modern metrology anchors SI base units to atomic radiation *(Lesson 14, slides 39 and 40)*:

- **Standard second (current SI definition):** the duration of **$9{,}192{,}631{,}770$ periods** of the radiation corresponding to the transition between the two hyperfine levels of the ground state of the **cesium-133** atom *(Lesson 14, slide 40)*.
- **Historical Kr-86 standard meter (1960–1983):** defined as **$1{,}650{,}763.73$ wavelengths** in vacuum of the orange-red emission line of **krypton-86** *(Lesson 14, slide 39)*.[^kr86-meter]

### 5.4 Nuclear radiation, radioactive decay, detectors, and fusion confinement

Unstable atomic nuclei release energy through three primary forms of **nuclear radiation** *(Lesson 14, slide 27; MESL 8.14)*:

| Radiation type | Composition | Charge | Penetration & shielding |
|---|---|---|---|
| Alpha ($\alpha$) | Helium-4 nucleus (${}^4_2\text{He}$, 2 protons + 2 neutrons) | $+2e$ | Stopped by paper or outer skin |
| Beta ($\beta^-, \beta^+$) | High-speed electron or positron | $-e$ or $+e$ | Stopped by thin aluminum sheet |
| Gamma ($\gamma$) | High-energy electromagnetic photons (non-material) | $0$ | Requires thick lead or concrete |

> [!info] Gamma radiation
> **Gamma radiation** is high-energy, short-wavelength **electromagnetic radiation** emitted from an excited atomic nucleus. Unlike alpha and beta particles, gamma rays have zero rest mass and zero electric charge, so they are a **non-material** form of nuclear radiation.
>
> *(Lesson 14, slide 27; MESL 8.14)*

Radioactive decay is a random first-order process in which the decay rate (activity $A = |dN/dt| = \lambda N$, in **becquerels**, $1\ \text{Bq} = 1\ \text{decay/s}$, or **curies**, $1\ \text{Ci} = 3.7 \times 10^{10}\ \text{Bq}$) is proportional to the number of undecayed nuclei $N$ *(MESL 8.14)*:

$$N(t) = N_0 e^{-\lambda t} = N_0 \left(\frac{1}{2}\right)^{t/T_{1/2}}, \qquad A(t) = A_0 e^{-\lambda t}, \qquad T_{1/2} = \frac{\ln 2}{\lambda} \approx \frac{0.6931}{\lambda}$$

Nuclear reactions release energy because the mass of a bound nucleus is smaller than the sum of its free constituent nucleons by the **mass defect** $\Delta m$, giving nuclear **binding energy** $E_B = \Delta m\,c^2$ ($1\ \text{u} \approx 931.5\ \text{MeV}$). Heavy nuclei (like U-235) release energy by **fission**; light nuclei (deuterium and tritium) release energy by **fusion** at extreme temperatures where matter exists as ionized **plasma**.

Two nuclear-engineering instruments appear regularly in ME board questions *(MESL 8.14)*:

- **Scintillation counter:** detects ionizing radiation including **beta rays, X-rays, and gamma rays** by converting absorbed radiation inside a phosphor crystal into tiny flashes of visible light amplified by a photomultiplier tube.
- **Tokamak:** the most highly developed toroidal device for confining hot fusion **plasma** using strong helical magnetic fields so the plasma never touches the reactor wall.

![[phys2-optics-05-quantum-photoelectric-decay.webp|580]]
*Quantum energy threshold and exponential nuclear decay. Panel (a) plots maximum photoelectron kinetic energy $K_{\max} = hf - \phi$ against frequency $f$ for sodium ($\phi = 2.30\ \text{eV}$) and aluminum ($\phi = 4.28\ \text{eV}$); both lines share slope $h$ with metal-specific cutoffs $f_0$. Panel (b) tracks exponential radioactive decay $N(t)/N_0 = e^{-\lambda t}$ across four half-lives.*

> [!example] Worked Example 9. Photoelectric work function, stopping potential, and de Broglie wavelength
> Ultraviolet light of wavelength $\lambda = 250.0\ \text{nm}$ illuminates a clean sodium surface whose work function is $\phi = 2.30\ \text{eV}$. Calculate: (a) the incident photon energy in $\text{eV}$, (b) the maximum kinetic energy $K_{\max}$ and stopping potential $V_0$ of the ejected photoelectrons, (c) the threshold wavelength $\lambda_0$ of sodium, and (d) the de Broglie wavelength of the fastest ejected electron. *(ES Tables p. 9; MESL 8.14)*
>
> **Basis:** $hc = 1239.84\ \text{eV}\cdot\text{nm}$; $1\ \text{eV} = 1.6022 \times 10^{-19}\ \text{J}$; $m_e = 9.109 \times 10^{-31}\ \text{kg}$; non-relativistic electron speed verified below.
>
> **Step 1. Incident photon energy.**
> $$E_{\text{photon}} = \frac{hc}{\lambda} = \frac{1239.84\ \text{eV}\cdot\text{nm}}{250.0\ \text{nm}} = 4.959\ \text{eV}$$
>
> **Step 2. Maximum kinetic energy, stopping potential, and threshold wavelength.**
> $$K_{\max} = E_{\text{photon}} - \phi = 4.959\ \text{eV} - 2.30\ \text{eV} = 2.659\ \text{eV}$$
> $$V_0 = \frac{K_{\max}}{e} = 2.659\ \text{V}$$
> $$\lambda_0 = \frac{hc}{\phi} = \frac{1239.84\ \text{eV}\cdot\text{nm}}{2.30\ \text{eV}} = 539.1\ \text{nm}$$
>
> **Step 3. Electron maximum speed and de Broglie wavelength.**
> $$K_{\max,\text{J}} = (2.659\ \text{eV})(1.6022 \times 10^{-19}\ \text{J/eV}) = 4.260 \times 10^{-19}\ \text{J}$$
> $$v_{\max} = \sqrt{\frac{2 K_{\max,\text{J}}}{m_e}} = \sqrt{\frac{2(4.260 \times 10^{-19}\ \text{J})}{9.109 \times 10^{-31}\ \text{kg}}} = 9.672 \times 10^5\ \text{m/s}$$
> Because $v_{\max}/c = 0.0032 \ll 1$, non-relativistic momentum $p = m_e v_{\max}$ is accurate to five digits:
> $$\lambda_{\text{dB}} = \frac{h}{m_e v_{\max}} = \frac{6.626 \times 10^{-34}\ \text{J}\cdot\text{s}}{(9.109 \times 10^{-31}\ \text{kg})(9.672 \times 10^5\ \text{m/s})} = 7.521 \times 10^{-10}\ \text{m} = 0.752\ \text{nm}$$
>
> > [!success] Answer
> > (a) $\boxed{E_{\text{photon}} = 4.959\ \text{eV}}$; (b) $\boxed{K_{\max} = 2.659\ \text{eV}}$, $\boxed{V_0 = 2.659\ \text{V}}$; (c) $\boxed{\lambda_0 = 539.1\ \text{nm}}$; (d) $\boxed{\lambda_{\text{dB}} = 0.752\ \text{nm}}$.

> [!example] Worked Example 10. Bohr hydrogen transition and Cobalt-60 radioactive decay
> (a) An electron in a hydrogen atom drops from $n_i = 3$ to $n_f = 2$ (the red Balmer-alpha line). Find the energy (in $\text{eV}$) and wavelength (in $\text{nm}$) of the emitted photon. (b) An industrial weld-inspection gamma source uses Cobalt-60 ($T_{1/2} = 5.27\ \text{yr}$) with initial activity $A_0 = 400\ \text{GBq}$. Determine its decay constant $\lambda$, its activity after $15.81\ \text{yr}$, and the time required for the activity to fall to $10\%$ of $A_0$. *(MESL 8.14)*
>
> **Basis:** Bohr hydrogen ground-state energy $E_1 = -13.6\ \text{eV}$; $hc = 1239.84\ \text{eV}\cdot\text{nm}$; pure first-order exponential decay.
>
> **Step 1. Photon energy and wavelength for $n = 3 \to 2$.**
> $$\Delta E = 13.6\ \text{eV}\left(\frac{1}{2^2} - \frac{1}{3^2}\right) = (13.6\ \text{eV})\left(\frac{1}{4} - \frac{1}{9}\right) = (13.6\ \text{eV})\left(\frac{5}{36}\right) = 1.889\ \text{eV}$$
> $$\lambda = \frac{hc}{\Delta E} = \frac{1239.84\ \text{eV}\cdot\text{nm}}{1.889\ \text{eV}} = 656.4\ \text{nm}$$
>
> **Step 2. Decay constant and activity after $15.81\ \text{yr}$.**
> $$\lambda_{\text{dec}} = \frac{\ln 2}{T_{1/2}} = \frac{0.69315}{5.27\ \text{yr}} = 0.1315\ \text{yr}^{-1}$$
> Note that $t = 15.81\ \text{yr} = 3(5.27\ \text{yr}) = 3 T_{1/2}$:
> $$A(15.81\ \text{yr}) = A_0 \left(\frac{1}{2}\right)^3 = \frac{400\ \text{GBq}}{8} = 50.0\ \text{GBq}$$
>
> **Step 3. Time to decay to $10\%$ of initial activity ($A/A_0 = 0.10$).**
> $$0.10 = e^{-\lambda_{\text{dec}} t} \implies t = \frac{\ln(1/0.10)}{\lambda_{\text{dec}}} = \frac{\ln 10}{0.1315\ \text{yr}^{-1}} = \frac{2.3026}{0.1315\ \text{yr}^{-1}} = 17.51\ \text{yr}$$
>
> > [!success] Answer
> > (a) $\boxed{\Delta E = 1.889\ \text{eV}}$, $\boxed{\lambda = 656.4\ \text{nm}}$; (b) $\boxed{\lambda_{\text{dec}} = 0.1315\ \text{yr}^{-1}}$, $\boxed{A = 50.0\ \text{GBq}}$, $\boxed{t_{10\%} = 17.51\ \text{yr}}$.

---

## 6. Self-checks

> [!question]- 1. A laser beam travels from water ($n = 1.333$) toward air ($n = 1.000$). At what minimum angle of incidence from the normal will total internal reflection occur, and can TIR ever occur for a ray going from air into water?
> > [!success]- Answer
> > $\sin\theta_c = n_2 / n_1 = 1.000 / 1.333 = 0.7502$, so $\theta_c = 48.61^\circ$. TIR can **never** occur from air into water because $n_1 < n_2$ makes $n_2/n_1 > 1$, which has no real arcsine; the ray always bends toward the normal.

> [!question]- 2. A $1\ \text{cd}$ isotropic point lamp illuminates a flat wall $2.0\ \text{m}$ directly in front of it. What is the lamp's total luminous flux, and what is the illuminance on the wall directly facing the lamp?
> > [!success]- Answer
> > Total luminous flux is $\Phi_v = 4\pi(1\ \text{cd}) = 4\pi\ \text{lm} \approx 12.57\ \text{lm}$. Directly facing the lamp ($\phi = 0^\circ$), the illuminance is $E_v = I_v / r^2 = 1 / 2.0^2 = 0.25\ \text{lx}$.

> [!question]- 3. An object stands $30.0\ \text{cm}$ in front of a convex security mirror of focal length $f = -15.0\ \text{cm}$. Where is the image formed, and what is its magnification?
> > [!success]- Answer
> > $1/s' = 1/(-15.0) - 1/30.0 = -3/30.0 = -1/10.0\ \text{cm}^{-1}$, so $s' = -10.0\ \text{cm}$ (virtual, $10\ \text{cm}$ behind the mirror). Magnification is $m = -(-10.0)/30.0 = +0.333$ (upright and one-third size).

> [!question]- 4. Light of wavelength $500\ \text{nm}$ passes through a single slit of width $a = 0.10\ \text{mm}$ onto a screen $L = 2.0\ \text{m}$ away. What is the full width of the central bright maximum?
> > [!success]- Answer
> > The first dark fringes ($m = \pm 1$) sit at $y_1 = \pm \lambda L / a = \pm (500 \times 10^{-9})(2.0)/(0.10 \times 10^{-3}) = \pm 10.0\ \text{mm}$. The full central bright width between them is $W_{\text{central}} = 2 y_1 = 20.0\ \text{mm}$.

> [!question]- 5. A spacecraft with proper length $L_0 = 100\ \text{m}$ passes a stationary beacon at $v = 0.60c$. What length does the beacon observer measure?
> > [!success]- Answer
> > At $\beta = 0.60$, $\gamma = 1/\sqrt{1 - 0.36} = 1/0.80 = 1.25$. The contracted length is $L = L_0 / \gamma = 100\ \text{m} / 1.25 = 80.0\ \text{m}$.

> [!question]- 6. Violet light ($\lambda = 400\ \text{nm}$) strikes a tungsten surface with work function $\phi = 4.50\ \text{eV}$. If you quadruple the intensity of the violet beam, what happens to the photoelectrons?
> > [!success]- Answer
> > Each $400\ \text{nm}$ photon carries $E = 1240 / 400 = 3.10\ \text{eV}$, which is less than $\phi = 4.50\ \text{eV}$. No electrons are ejected regardless of how high the intensity is raised.

> [!question]- 7. A radioactive isotope has a half-life of $20\ \text{days}$. What percentage of the original sample remains undecayed after $60\ \text{days}$?
> > [!success]- Answer
> > $60\ \text{days}$ equals $3$ half-lives, so the remaining fraction is $(1/2)^3 = 1/8 = 12.5\%$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Refraction, TIR, and optical energy balance
- **Spot it:** Givens include refractive indices $n_1, n_2$, angles, critical angle, wavelength in a medium, or percentages reflected/transmitted/absorbed.
- **3-Minute Steps:**
  1. For energy balance, apply $\alpha + \rho + \tau = 1$ directly (convert percentages to decimals or keep all three in percent).
  2. For refraction, confirm angles are measured from the **normal** ($90^\circ - \text{surface angle}$ if given from the surface) and solve $n_1\sin\theta_1 = n_2\sin\theta_2$.
  3. For critical angle, verify light goes from denser to rarer ($n_1 > n_2$), then compute $\theta_c = \arcsin(n_2/n_1)$.
  4. For wave speed or wavelength in medium $n$, divide vacuum values by $n$: $v = c/n$, $\lambda_n = \lambda_0/n$ ($f$ stays unchanged).
- **Traps & conventions:** Never put the larger $n$ in the numerator of $\arcsin(n_2/n_1)$. Frequency $f$ never changes during refraction.
- **Sanity check:** Entering a denser medium ($n_2 > n_1$) always gives $\theta_2 < \theta_1$ and $\lambda_n < \lambda_0$.

### Pattern 2: Photometry (flux, intensity, illuminance)
- **Spot it:** Keywords `candela`, `candlepower`, `lumen`, `lux`, `illuminance`, lamp height $h$, horizontal offset $x$.
- **3-Minute Steps:**
  1. If total flux is asked from an isotropic source, compute $\Phi_v = 4\pi I_v$.
  2. Find slant distance $r = \sqrt{h^2 + x^2}$ and incidence cosine $\cos\phi = h/r$.
  3. Compute $E_v = I_v \cos\phi / r^2$ in $\text{lx}$ ($\text{lm/m}^2$).
- **Traps & conventions:** Confusing illuminance ($\text{lm/m}^2 = \text{lx}$) with luminance ($\text{cd/m}^2$) or intensity ($\text{cd}$). Forgetting $\cos\phi$ at an off-axis point drops accuracy by a factor of $h/r$.
- **Sanity check:** Off-axis illuminance must be strictly less than direct-below illuminance $I_v / h^2$.

### Pattern 3: Spherical mirrors and thin lenses
- **Spot it:** Givens include $R$, $f$, $s$, $s'$, magnification $m$, diopters $P$, or lens radii $R_1, R_2$ with refractive index $n$.
- **3-Minute Steps:**
  1. Assign signs first: converging ($f > 0$), diverging ($f < 0$); mirror $f = R/2$; biconvex lens $R_1 > 0, R_2 < 0$.
  2. If $f$ is not given, compute it from $1/f = (n_{\text{lens}}/n_{\text{med}} - 1)(1/R_1 - 1/R_2)$ or $f = 1/P$ (meters).
  3. Solve $s' = \left(\frac{1}{f} - \frac{1}{s}\right)^{-1}$ and $m = -s'/s$.
- **Traps & conventions:** Forgetting the minus sign on $R_2$ for a biconvex lens yields $1/f = 0$. Diopters require $f$ in **meters** rather than centimeters.
- **Sanity check:** For a real object ($s > 0$), $s' > 0$ must pair with $m < 0$ (real, inverted), and $s' < 0$ must pair with $m > 0$ (virtual, upright).

### Pattern 4: Interference, diffraction, and polarization
- **Spot it:** Double slit ($d, L, \Delta y$), thin film ($n_f, t$), single slit ($a$), grating (`lines/mm`), or polarizers ($\theta$, Brewster angle).
- **3-Minute Steps:**
  1. Double slit: $\Delta y = \lambda L / d$; bright $m\Delta y$, dark $(m + 0.5)\Delta y$.
  2. Thin film: count hard reflections ($n_{\text{next}} > n_{\text{prev}}$). Even count (0 or 2) $\implies$ destructive at $2n_f t = (m+0.5)\lambda_0$; odd count (1) $\implies$ constructive at $2n_f t = (m+0.5)\lambda_0$.
  3. Grating: $d = 1 / (\text{lines/m})$, then $\sin\theta = m\lambda/d$ and $m_{\max} = \lfloor d/\lambda \rfloor$.
  4. Polarizers: cut unpolarized $I_0$ by $1/2$ at the first polarizer, then multiply by $\cos^2\theta$ at each subsequent analyzer.
- **Traps & conventions:** Single-slit $a\sin\theta = m\lambda$ gives **dark** fringes, opposite to double-slit/grating **bright** fringes.
- **Sanity check:** $\sin\theta$ must stay strictly below $1$; Malus intensity cannot exceed $I_1$.

### Pattern 5: Special relativity ($\gamma$, dilation, contraction, $E = mc^2$)
- **Spot it:** Speed as a fraction of $c$ ($0.6c, 0.8c, 0.98c$), proper time/length, relativistic kinetic energy, or mass-energy conversion.
- **3-Minute Steps:**
  1. Compute $\gamma = 1/\sqrt{1 - \beta^2}$ first (memorize $0.6c \to 1.25$, $0.8c \to 5/3 \approx 1.667$).
  2. Time gets **longer** ($\Delta t = \gamma \Delta t_0$); length gets **shorter** ($L = L_0/\gamma$).
  3. Energies: $E_0 = mc^2$, $E = \gamma E_0$, $K = (\gamma - 1)E_0$.
- **Traps & conventions:** Using $K = \frac{1}{2}mv^2$ at high speed; swapping which frame holds proper time $\Delta t_0$ or proper length $L_0$.
- **Sanity check:** Always verify $\gamma \ge 1$, $\Delta t \ge \Delta t_0$, $L \le L_0$, and $K_{\text{rel}} > \frac{1}{2}mv^2$.

### Pattern 6: Photoelectric effect, Bohr atom, and radioactive decay
- **Spot it:** Wavelength in $\text{nm}$, work function $\phi$ in $\text{eV}$, stopping potential $V_0$, hydrogen levels $n_i \to n_f$, or half-life $T_{1/2}$.
- **3-Minute Steps:**
  1. Convert photon wavelength straight to $\text{eV}$ using $E = 1239.8 / \lambda_{\text{nm}}$.
  2. Compare $E$ with $\phi$: if $E < \phi$, stop and answer zero emission; otherwise $K_{\max} = E - \phi$ and $V_0 = K_{\max}$ (numerically equal in $\text{V}$ and $\text{eV}$).
  3. For decay, check if $t / T_{1/2}$ is an integer $k$ (use $N = N_0 / 2^k$); otherwise use $\lambda_{\text{dec}} = \ln 2 / T_{1/2}$ and $N = N_0 e^{-\lambda_{\text{dec}} t}$.
- **Traps & conventions:** Mixing joules and electron-volts without $1\ \text{eV} = 1.602 \times 10^{-19}\ \text{J}$, or confusing decay constant $\lambda_{\text{dec}}$ with optical wavelength $\lambda$.
- **Sanity check:** Photoelectric $K_{\max}$ must be positive and less than $E_{\text{photon}}$; decayed quantity $N(t)$ must be smaller than $N_0$.

---

## Appendix A. Formula sheet

| Category | Equation | Symbols & units |
|---|---|---|
| Wave & medium | $c = 2.998 \times 10^8\ \text{m/s}$, $v = c/n$, $\lambda_n = \lambda_0/n$ | $n$: refractive index (dimensionless); $1\ \text{\AA} = 10^{-10}\ \text{m}$ |
| Energy balance | $\alpha + \rho + \tau = 1$ | $\alpha$: absorptance, $\rho$: reflectance, $\tau$: transmittance |
| Refraction & TIR | $n_1\sin\theta_1 = n_2\sin\theta_2$, $\sin\theta_c = n_2/n_1\ (n_1 > n_2)$ | $\theta$: angle from surface normal |
| Slab shift | $d = t\sin(\theta_1 - \theta_2)/\cos\theta_2$ | $t$: plate thickness ($\text{mm}$ or $\text{m}$) |
| Photometry | $\Phi_v = 4\pi I_v$, $E_v = \Phi_v/A = I_v\cos\phi/r^2$ | $\Phi_v$: $\text{lm}$; $I_v$: $\text{cd}$; $E_v$: $\text{lx} = \text{lm/m}^2$ |
| Mirrors & thin lenses | $\frac{1}{s} + \frac{1}{s'} = \frac{1}{f}$, $m = -\frac{s'}{s}$, $f_{\text{mirror}} = \frac{R}{2}$, $P = \frac{1}{f\text{ (m)}}$ | $s, s', f, R$: $\text{m}$ or $\text{cm}$; $P$: diopters ($\text{D}$) |
| Lensmaker's eq. | $\frac{1}{f} = \left(\frac{n_{\text{lens}}}{n_{\text{med}}} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$ | $R_1 > 0, R_2 < 0$ for biconvex lens |
| Instruments | $M_{\text{mag}} = \frac{N}{f}$ (or $\frac{N}{f}+1$), $M_{\text{mic}} \approx -\frac{LN}{f_o f_e}$, $M_{\text{tel}} = -\frac{f_o}{f_e}$ | $N = 25\ \text{cm}$ near point |
| Double slit & grating | $d\sin\theta = m\lambda$ (bright), $\Delta y = \frac{\lambda L}{d}$, $I = I_{\max}\cos^2(\Delta\phi/2)$ | $d$: slit spacing; $L$: screen distance |
| Thin film | $2 n_f t = m\lambda_0$ or $(m+\frac{1}{2})\lambda_0$ (per phase-shift count) | $n_f$: film index; $t$: film thickness |
| Single slit & Rayleigh | $a\sin\theta = m\lambda$ (dark, $m\ne 0$), $\theta_{\min} = 1.22\lambda/D$ | $a$: slit width; $D$: circular aperture diameter |
| Polarization | $I_1 = \frac{1}{2}I_0$, $I = I_1\cos^2\theta$, $\tan\theta_p = n_2/n_1$ | $\theta$: analyzer angle; $\theta_p$: Brewster angle |
| Special relativity | $\gamma = (1-\beta^2)^{-1/2}$, $\Delta t = \gamma\Delta t_0$, $L = L_0/\gamma$ | $\beta = v/c$; $\Delta t_0, L_0$: proper time, proper length |
| Relativistic dynamics | $p = \gamma mv$, $E = \gamma mc^2$, $E_0 = mc^2$, $K = (\gamma - 1)mc^2$ | $E^2 = (pc)^2 + (mc^2)^2$; $m_e c^2 = 0.5110\ \text{MeV}$ |
| Blackbody & photons | $I = \sigma T^4$, $\lambda_{\max}T = 2.898\times 10^{-3}\ \text{m}\cdot\text{K}$, $E = hf = \frac{hc}{\lambda}$ | $\sigma = 5.67\times 10^{-8}\ \text{W/(m}^2\cdot\text{K}^4)$; $hc = 1239.8\ \text{eV}\cdot\text{nm}$ |
| Photoelectric | $K_{\max} = hf - \phi = eV_0$, $f_0 = \phi/h$, $\lambda_0 = hc/\phi$ | $1\ \text{eV} = 1.602\times 10^{-19}\ \text{J}$; $V_0$: stopping potential ($\text{V}$) |
| Compton & matter waves | $\Delta\lambda = \frac{h}{m_e c}(1-\cos\theta)$, $\lambda = \frac{h}{p}$, $\Delta x\,\Delta p_x \ge \frac{\hbar}{2}$ | $h/(m_e c) = 2.426\ \text{pm}$; $\hbar = 1.055\times 10^{-34}\ \text{J}\cdot\text{s}$ |
| Bohr & nuclear decay | $E_n = -\frac{13.6\ \text{eV}}{n^2}$, $N = N_0 e^{-\lambda t}$, $T_{1/2} = \frac{\ln 2}{\lambda}$ | $R_H = 1.097\times 10^7\ \text{m}^{-1}$; $1\ \text{Ci} = 3.7\times 10^{10}\ \text{Bq}$ |

---

## Appendix B. Board traps

1. **Measuring refraction angles from the surface instead of the normal:** Snell's law and the law of reflection always use angles measured from the **perpendicular normal**. If a beam strikes a surface at $30^\circ$ to the glass face, $\theta_1 = 60^\circ$, not $30^\circ$.
2. **Thinking light frequency changes in glass or water:** Frequency $f$ is fixed by the source and never changes across a boundary. Only speed ($v = c/n$) and wavelength ($\lambda_n = \lambda_0/n$) change.
3. **Mixing up illuminance, luminance, and luminous intensity:** Illuminance ($E_v$) is flux per unit area in $\text{lm/m}^2$ ($\text{lux}$); luminous intensity ($I_v$) is flux per solid angle in $\text{cd}$; luminance ($L_v$) is $\text{cd/m}^2$.
4. **Forgetting the $4\pi$ factor in isotropic flux:** A $1$-candlepower ($1\ \text{cd}$) point source radiates $4\pi\ \text{lm}$ into full space, not $1\ \text{lm}$ or $\pi\ \text{lm}$.
5. **Sign error on $R_2$ in a biconvex lens:** In the lensmaker's equation, a symmetric biconvex lens has $R_1 = +R$ and $R_2 = -R$, so $\frac{1}{R_1} - \frac{1}{R_2} = \frac{2}{R}$, never zero.
6. **Using centimeters in optical power $P = 1/f$:** Diopters ($\text{D}$) strictly equal $\text{m}^{-1}$; a $20\ \text{cm}$ focal length is $+5.0\ \text{D}$, not $+0.05\ \text{D}$.
7. **Swapping single-slit and double-slit fringe formulas:** $a\sin\theta = m\lambda$ ($m \ne 0$) gives **dark** fringes for a single slit, whereas $d\sin\theta = m\lambda$ gives **bright** fringes for a double slit or grating.
8. **Ignoring boundary phase flips in thin films:** Always count whether $n$ increases across each reflection boundary before choosing $2n_f t = m\lambda_0$ vs. $(m+\frac{1}{2})\lambda_0$.
9. **Forgetting the $1/2$ factor for unpolarized light:** Unpolarized light passing through a first polarizer loses $50\%$ of its intensity before Malus's law ($\cos^2\theta$) is applied at the second polarizer.
10. **Confusing special relativity with general relativity:** Time dilation, length contraction, and relativistic momentum/energy increase belong to **special relativity**; gravitational **space warping** belongs to **general relativity**.
11. **Applying classical kinetic energy at relativistic speeds:** At $v = 0.80c$, $\frac{1}{2}mv^2$ underestimates the true kinetic energy $(\gamma - 1)mc^2$ by more than a factor of two.
12. **Thinking brighter light overcomes the photoelectric threshold:** If $hf < \phi$, raising light intensity increases photon count, not individual photon energy, so **no electron is ejected**.
13. **Confusing gamma rays with charged particles:** Gamma radiation is **non-material** high-energy electromagnetic radiation (photons), whereas alpha and beta rays are massive charged particles.

---

## Appendix C. Source index

**Lesson 14 Physics Reviewer Deck (optics and modern physics slides)**

| Slides | Content | Placed in |
|---|---|---|
| 20 | Illuminance defined as luminous flux incident per unit area ($\text{lm/m}^2$) | §1.3, Worked Example 2, Appendix B |
| 27 | Gamma radiation as a non-material form of nuclear radiation | §5.4, Appendix B |
| 39 | Historical Kr-86 standard meter ($1{,}650{,}763.73$ vacuum wavelengths) | §5.3; footnote `kr86-meter` |
| 40 | SI second defined via $9{,}192{,}631{,}770$ periods of Cs-133 radiation | §5.3 |
| 100 | Rest energy defined as energy by virtue of an object's mass | §4.3, Worked Example 8 |
| 137 | $c$ identified as speed of light in $E = mc^2$ | §1.1, §4.3, Worked Example 8 |
| 1–19, 21–26, 28–38, 41–99, 101–136, 138–163 | Mechanics, fluids, waves/sound, thermo, and E&M items covered in Packs 1–8 | Not used (outside optics and modern physics scope) |

**ES Mechanical Engineering Review Conversion & Constants Tables (relevant pages)**

| Pages | Content | Placed in |
|---|---|---|
| 5 | $1\ \text{m} = 10^{10}\ \text{\AA}$ wavelength conversion | §1.1, Appendix A |
| 9 | $1\ \text{eV} = 1.602 \times 10^{-19}\ \text{W}\cdot\text{s}$ ($\text{J}$) | §4.3, §5.1, Worked Example 9, Appendix A |
| 24 | Blackbody emissivity $\varepsilon = 1$ and Stefan-Boltzmann constant $\sigma = 5.67 \times 10^{-8}\ \text{W/(m}^2\cdot\text{K}^4)$ | §5.1, Appendix A |

**MESL Roadmap Sections 8.13–8.14 (calculus-based optics and modern physics spine)**

| Topic | Content | Placed in |
|---|---|---|
| Geometric optics & photometry | $c$, $n$, $\alpha+\rho+\tau=1$, Snell's law, TIR, photometry, mirrors, lenses, instruments | §1.1–§2.3, Worked Examples 1–4 |
| Physical optics | Young's double slit, thin-film phase shifts, single slit, gratings, Rayleigh, Malus, Brewster | §3.1–§3.4, Worked Examples 5–6 |
| Special relativity | Postulates, $\gamma$, time dilation, length contraction, velocity addition, $p$, $K$, $E=mc^2$ | §4.1–§4.3, Worked Examples 7–8 |
| Quantum & nuclear physics | Blackbody, quanta, photoelectric, Compton, de Broglie, uncertainty, Bohr, decay, scintillation, tokamak | §5.1–§5.4, Worked Examples 9–10 |

**Figure inventory (all generated as `.webp` in `Images/`)**

| File | Section | Content / basis |
|---|---|---|
| `phys2-optics-01-refraction-tir-photometry.webp` | §1.2–§1.3 | Snell's law refraction & TIR ($n_1=1.52 \to n_2=1.00$); point-source photometry geometry |
| `phys2-optics-02-mirrors-lenses-ray-diagrams.webp` | §2.1–§2.2 | Principal ray diagrams for concave mirror ($s=30\ \text{cm}, f=20\ \text{cm}$) and converging thin lens |
| `phys2-optics-03-interference-diffraction-polarization.webp` | §3.1–§3.4 | Double-slit fringes modulated by single-slit envelope ($d=4a$); Malus's law $\cos^2\theta$ curve |
| `phys2-optics-04-special-relativity-gamma-energy.webp` | §4.1–§4.3 | Lorentz factor $\gamma(\beta)$ asymptote and relativistic vs. classical kinetic energy |
| `phys2-optics-05-quantum-photoelectric-decay.webp` | §5.1–§5.4 | Photoelectric $K_{\max}(f)$ for Na and Al; exponential radioactive decay across four half-lives |

---

[^rel-mass]: Modern textbooks (Young & Freedman, Halliday & Resnick) define $m$ strictly as the invariant rest mass and write $p = \gamma m v$ and $E = \gamma m c^2$. Older Philippine ME board reviewers occasionally refer to "mass increase" ($\gamma m_0$) as a consequence of special relativity; both formulations produce identical momentum and energy values, while gravitational space warping belongs to general relativity.

[^kr86-meter]: Lesson 14, slide 39 quotes the 1960–1983 SI definition of the meter ($1{,}650{,}763.73$ vacuum wavelengths of krypton-86 orange-red light). Since 1983, the SI meter has been defined as the distance light travels in vacuum in $1/299{,}792{,}458\ \text{s}$, which sets $c = 299{,}792{,}458\ \text{m/s}$ as an exact constant. Board questions that specifically ask for the krypton-86 wavelength count expect $1{,}650{,}763.73$.
