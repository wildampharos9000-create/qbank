---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: Convection, radiation & combined heat transfer
subtopic:
  - Radiation
board-subject: PIPE
status: unread
needs:
  - "[[Steady-State Conduction and Thermal Resistance Networks]]"
concepts:
  - Electromagnetic mechanism of thermal radiation and spectral bands
  - Prevost's theory of heat exchange and surface vs. volumetric radiation
  - Blackbody idealization, Stefan-Boltzmann law, and Planck's distribution law
  - Wien's displacement law and blackbody radiation band function f_lambda
  - Surface radiative properties (emissivity, absorptivity, reflectivity, transmissivity)
  - Kirchhoff's law, gray-surface approximation, and spectral selectivity
  - Greenhouse effect and selective solar coatings
  - View factor definition, reciprocity, summation, superposition, and symmetry rules
  - Hottel's crossed-strings method for 2-D infinitely long enclosures
  - Radiation exchange in black enclosures
  - Radiosity, surface resistance, space resistance, and Oppenheim radiation networks
  - Two-surface and three-surface diffuse-gray enclosures and reradiating surfaces
  - Radiation shields and equal-emissivity N-shield reduction
  - Combined convection and radiation, linearized radiation coefficient h_rad, and thermocouple radiation error
sources:
  - "Çengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 15 (§15-1 to §15-9, pp. 655-714; PDF pp. 661-720)"
  - "Holman, Heat Transfer, 10th ed. (2009), Ch. 8 (§8-1 to §8-8, pp. 379-449; PDF pp. 404-474)"
  - "PIPE Reviewer Day 8: Heat Transfer (slide 9)"
  - "Conduction, Convection, Radiation and Heat Exchangers (existing Heat Transfer course pack, Section 5)"
tags:
  - heat-transfer
  - radiation
  - view-factors
  - pipe
  - reading-pack
---

# Thermal Radiation, Blackbody Laws, and View Factor Enclosures

> [!abstract] Overview
> Thermal radiation transfers energy by electromagnetic waves emitted because matter has a finite temperature above absolute zero, so it requires no intervening medium and scales with the fourth power of absolute temperature. In `[[Steady-State Conduction and Thermal Resistance Networks]]`, radiation entered only as a linearized boundary conductance $h_{\text{rad}}$ for a small object inside a large isothermal room. This pack builds the full machinery of radiation heat transfer from the electromagnetic spectrum and blackbody laws through real surface properties, view factor geometry, Oppenheim radiation resistance networks for black and diffuse-gray enclosures, radiation shields, and combined convection-radiation heat loss on bare pipes and thermocouples.

## 1. Physical Mechanism of Thermal Radiation and the Electromagnetic Spectrum

Unlike conduction and convection, thermal radiation requires no intervening matter to carry energy from a warmer region to a cooler one. Every atom and molecule at any temperature above $0\text{ K}$ vibrates and rotates, causing the electric charges inside the material to accelerate and emit electromagnetic waves (or, in the quantum description, discrete photons). Because electromagnetic waves propagate through a vacuum at the speed of light, $c_0 = 2.9979 \times 10^8\text{ m/s}$, radiation is the fastest mode of heat transfer and the only mode that operates across empty space, such as between the Sun and the Earth or inside a vacuum-jacketed cryogenic tank (Çengel §15-1, p. 656; Holman §8-1, p. 379).

An electromagnetic wave is characterized by its wavelength $\lambda$ (typically measured in micrometers, $1\ \mu\text{m} = 10^{-6}\text{ m}$) and frequency $\nu$ (in $\text{Hz} = \text{s}^{-1}$), linked by the wave speed $c$ in the medium:

$$c = \lambda \nu \qquad \text{with} \qquad c = \frac{c_0}{n}$$

where $n$ is the index of refraction of the medium ($n = 1$ in vacuum and $n \approx 1.0003$ in air, so $c \approx c_0$ for air and most gases). Photon energy is $e = h\nu = hc/\lambda$, where Planck's constant is $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$. Shorter wavelengths carry higher photon energy.

Although the electromagnetic spectrum spans from gamma rays ($<10^{-5}\ \mu\text{m}$) to radio waves ($>10^{5}\ \mu\text{m}$), **thermal radiation** occupies the band from **$0.1\ \mu\text{m}$ to $100\ \mu\text{m}$** because bodies at engineering and solar temperatures emit almost all of their thermal energy inside this range. That band splits into three sub-regions:

| Spectral sub-region | Wavelength range ($\mu\text{m}$) | Engineering and physical relevance |
| :--- | :---: | :--- |
| Ultraviolet (UV) | $0.1\text{ to }0.4$ | Present in solar radiation; most short-wave solar UV is absorbed by stratospheric ozone ($\text{O}_3$) before reaching the ground |
| Visible light | $0.40\text{ to }0.76$ | Violet ($0.40\ \mu\text{m}$) through red ($0.76\ \mu\text{m}$); peak of solar emission lies near $0.50\ \mu\text{m}$ |
| Infrared (IR) | $0.76\text{ to }100$ | Dominates emission from furnaces, steam pipes, engines, building walls, and room-temperature bodies |

Two physical principles govern how engineers model thermal radiation in solids and enclosures:

1. **Surface phenomenon in opaque solids and liquids.** Emission originates throughout the interior volume of a material, so radiation is physically a volumetric phenomenon. In opaque solids (metals, brick, painted steel) and most liquids, however, photons emitted more than a few micrometers below the surface are reabsorbed before they can escape. Only a thin skin of thickness on the order of $1\ \mu\text{m}$ communicates with the surroundings, so radiation in opaque solids and liquids is modeled as a **surface phenomenon** (Çengel §15-1, p. 656). By contrast, semitransparent solids (glass, quartz, salt crystals) and participating gases ($\text{CO}_2$, $\text{H}_2\text{O}$ vapor in boiler flues) emit and absorb throughout their volume.
2. **Prevost's theory of heat exchange.** Every body at a temperature above absolute zero ($T > 0\text{ K}$) continuously emits thermal radiation to its surroundings regardless of the temperature of neighboring bodies. When two bodies are at the same temperature, they do not stop radiating; each emits and absorbs radiation at equal rates so the net exchange is zero.

> [!tip] Quick fact
> Thermal radiation spans $0.1\text{ to }100\ \mu\text{m}$ (UV, visible, and IR), travels at $c_0 \approx 3.0 \times 10^8\text{ m/s}$ in vacuum, and is treated as a **surface phenomenon** for opaque solids and liquids because interior photons are reabsorbed within a few micrometers of the surface.

## 2. Blackbody Radiation Laws and Band Emission

Because real materials at the same temperature emit different amounts of radiation, radiation analysis establishes an upper benchmark using an idealized surface called a **blackbody** (Çengel §15-2, p. 658; Holman §8-2, p. 381). A blackbody has three defining properties:

- It absorbs all incident radiation at every wavelength and from every angle ($\alpha = 1$).
- At a given temperature $T$ and wavelength $\lambda$, no real surface can emit more energy than a blackbody ($\varepsilon = 1$).
- It is a **diffuse emitter**, meaning its emitted radiation intensity is independent of direction, even though it depends strongly on wavelength and temperature.

A real surface does not need to look black to behave close to a blackbody in the infrared: snow and white paint look bright in visible light yet absorb and emit roughly $90\%$ of long-wave infrared radiation. The closest laboratory realization of a blackbody is a large isothermal hollow cavity with a small opening; any ray entering the hole undergoes repeated internal reflections and absorptions before escaping, so the opening behaves as a near-perfect absorber and diffuse emitter at the cavity wall temperature.

### Stefan-Boltzmann Law

Integrating blackbody emission over all wavelengths and all directions in the hemisphere above a surface gives the total **blackbody emissive power** $E_b(T)$, established experimentally by Josef Stefan (1879) and derived thermodynamically by Ludwig Boltzmann (1884):

$$E_b(T) = \sigma T^4 \qquad (\text{W/m}^2)$$

where $T$ is the **absolute temperature** of the surface in kelvin ($\text{K}$) and $\sigma$ is the Stefan-Boltzmann constant:

$$\sigma = 5.670 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4 \qquad \left(\text{English units: } \sigma = 0.1714 \times 10^{-8}\text{ Btu/h}\cdot\text{ft}^2\cdot{}^\circ\text{R}^4\right)$$

Because $E_b$ scales with $T^4$, doubling the absolute temperature of a furnace wall increases its emitted flux by a factor of $2^4 = 16$. This fourth-power dependence makes radiation modest at room temperature compared with forced convection, yet dominant inside boilers, kilns, and high-temperature gas ducts.

> [!info] Convention flag: Board-exam Stefan-Boltzmann constant and temperature conversion
> Modern textbooks (Çengel §15-2, p. 659; Holman §1-4, p. 11) use $\sigma = 5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$ and $T(\text{K}) = T(^\circ\text{C}) + 273.15$. Older Philippine ME board reviewers and ALCO problem sets (PIPE Reviewer Day 8, slide 9) write the radiation equation in hourly joules as $\dot{Q}_R = 20{,}408.4 \times 10^{-8}\,F_e A(T_1^4 - T_2^4)\text{ J/h}$ and convert Celsius using $+273$. Dividing $20{,}408.4 \times 10^{-8}\text{ J/h}\cdot\text{m}^2\cdot\text{K}^4$ by $3600\text{ s/h}$ gives $\sigma = 5.669 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$, which agrees with $5.67 \times 10^{-8}$ to within $0.02\%$. Both conventions yield the same four-figure answer on standard problems; this pack uses $5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$ and notes any small rounding difference where reviewer solutions use $+273$.

### Planck's Distribution Law and Wien's Displacement Law

The Stefan-Boltzmann law gives total emission across the entire spectrum, but engineers often need to know *which wavelengths* carry the energy, for instance when computing the visible efficiency of an incandescent lamp or the fraction of solar energy passing through window glass. Max Planck (1900) derived the **spectral blackbody emissive power** $E_{b\lambda}(\lambda, T)$, the rate of radiation emitted per unit area and per unit wavelength interval around $\lambda$:

$$E_{b\lambda}(\lambda, T) = \frac{C_1}{\lambda^5 \left[\exp\!\left(\dfrac{C_2}{\lambda T}\right) - 1\right]} \qquad (\text{W/m}^2\cdot\mu\text{m})$$

where the first and second radiation constants are:

$$C_1 = 2\pi h c_0^2 = 3.74177 \times 10^8\text{ W}\cdot\mu\text{m}^4/\text{m}^2, \qquad C_2 = \frac{h c_0}{k_B} = 1.43878 \times 10^4\ \mu\text{m}\cdot\text{K}$$

with $\lambda$ in $\mu\text{m}$ and $T$ in $\text{K}$ (Çengel §15-2, p. 660).

Differentiating $E_{b\lambda}$ with respect to $\lambda$ at fixed $T$ and setting $\partial E_{b\lambda}/\partial \lambda = 0$ locates the wavelength $\lambda_{\max}$ where the emission curve reaches its peak. The result is **Wien's displacement law**:

$$(\lambda T)_{\max} = 2897.8\ \mu\text{m}\cdot\text{K}$$

As temperature rises, the emission curve rises at every wavelength and its peak shifts toward shorter wavelengths. At room temperature ($300\text{ K}$), the peak sits at $\lambda_{\max} = 2897.8 / 300 = 9.66\ \mu\text{m}$ in the far infrared, completely invisible to the human eye. At $800\text{ K}$, the peak shifts to $3.62\ \mu\text{m}$ with a small tail entering the red end of the visible band, so heated steel begins to glow dull red. At $2500\text{ K}$ (an incandescent filament), the peak reaches $1.16\ \mu\text{m}$ in the near infrared. At the Sun's effective surface temperature ($5780\text{ K}$), the peak lands at $0.501\ \mu\text{m}$, right in the green-yellow center of the visible band.

![[rad-01-em-spectrum-blackbody.webp|560]]
*Figure 1: Spectral blackbody emissive power $E_{b\lambda}(\lambda, T)$ at four temperatures from $300\text{ K}$ to $5780\text{ K}$, showing the thermal radiation bands and the Wien displacement locus $(\lambda T)_{\max} = 2897.8\ \mu\text{m}\cdot\text{K}$ shifting toward shorter wavelengths as temperature rises.*

### Blackbody Radiation Function $f_\lambda(\lambda T)$

Evaluating the fraction of blackbody radiation emitted inside a finite wavelength band $[\lambda_1, \lambda_2]$ requires integrating Planck's law, which has no closed-form elementary antiderivative. Because $E_{b\lambda}/(\sigma T^5)$ depends only on the product $\lambda T$, the cumulative fraction emitted from $\lambda = 0$ to $\lambda$ is tabulated once as the **blackbody radiation function** $f_\lambda(\lambda T)$:

$$f_\lambda(\lambda T) = \frac{\int_0^\lambda E_{b\lambda}(\lambda, T)\,d\lambda}{\sigma T^4}$$

The fraction of total blackbody emission falling inside any band from $\lambda_1$ to $\lambda_2$ at temperature $T$ is then a simple subtraction:

$$f_{\lambda_1\text{--}\lambda_2}(T) = f_\lambda(\lambda_2 T) - f_\lambda(\lambda_1 T)$$

| $\lambda T$ ($\mu\text{m}\cdot\text{K}$) | $f_\lambda$ | $\lambda T$ ($\mu\text{m}\cdot\text{K}$) | $f_\lambda$ | $\lambda T$ ($\mu\text{m}\cdot\text{K}$) | $f_\lambda$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $1000$ | $0.0003$ | $2600$ | $0.1831$ | $5600$ | $0.7010$ |
| $1200$ | $0.0021$ | $2800$ | $0.2279$ | $6000$ | $0.7378$ |
| $1400$ | $0.0078$ | $3000$ | $0.2732$ | $7000$ | $0.8081$ |
| $1600$ | $0.0197$ | $3200$ | $0.3181$ | $8000$ | $0.8562$ |
| $1800$ | $0.0393$ | $3600$ | $0.4036$ | $10000$ | $0.9142$ |
| $1900$ | $0.0521$ | $4000$ | $0.4809$ | $12000$ | $0.9451$ |
| $2000$ | $0.0667$ | $4500$ | $0.5643$ | $15000$ | $0.9689$ |
| $2200$ | $0.1009$ | $5000$ | $0.6337$ | $20000$ | $0.9856$ |
| $2400$ | $0.1403$ | | | | |

Notice that at the Wien peak ($\lambda T = 2897.8\ \mu\text{m}\cdot\text{K}$), only about $25\%$ of the total energy lies below $\lambda_{\max}$ while $75\%$ lies at longer wavelengths because the Planck curve has a long right-hand tail.

> [!example] Worked Example 1: Radiation Emission from a Black Ball (Çengel Ex. 15-1, p. 662)
> A $20\text{-cm}$-diameter spherical ball at $T = 800\text{ K}$ is suspended in air. Modeling the ball as a blackbody, determine (a) the total blackbody emissive power, (b) the total amount of radiation emitted by the ball in $5\text{ min}$, and (c) the spectral blackbody emissive power at a wavelength of $\lambda = 3\ \mu\text{m}$.
>
> **Solution:**
> **(a) Total emissive power:**
> $$E_b = \sigma T^4 = (5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4)(800\text{ K})^4 = 23{,}224.3\text{ W/m}^2 \approx 23.22\text{ kW/m}^2$$
>
> **(b) Total energy emitted in $5\text{ min}$:**
> The surface area of the sphere ($D = 0.20\text{ m}$) is $A = \pi D^2 = \pi(0.20\text{ m})^2 = 0.12566\text{ m}^2$. The emission rate is:
> $$\dot{Q} = E_b A = (23{,}224.3\text{ W/m}^2)(0.12566\text{ m}^2) = 2918.5\text{ W}$$
> Over $\Delta t = 5\text{ min} = 300\text{ s}$:
> $$Q = \dot{Q}\,\Delta t = (2918.5\text{ J/s})(300\text{ s}) = 875{,}540\text{ J} \approx 875.5\text{ kJ}$$
>
> **(c) Spectral emissive power at $\lambda = 3\ \mu\text{m}$:**
> Using Planck's law with $\lambda T = (3\ \mu\text{m})(800\text{ K}) = 2400\ \mu\text{m}\cdot\text{K}$:
> $$E_{b\lambda}(3\ \mu\text{m}, 800\text{ K}) = \frac{3.74177 \times 10^8}{(3)^5 \left[\exp(1.43878 \times 10^4 / 2400) - 1\right]} = \frac{3.74177 \times 10^8}{243 \times (401.38 - 1)} = 3845.9\text{ W/m}^2\cdot\mu\text{m}$$

> [!example] Worked Example 2: Visible Emission from an Incandescent Filament (Çengel Ex. 15-2, p. 665)
> The tungsten filament of an incandescent light bulb operates at $T = 2500\text{ K}$. Assuming the filament behaves as a blackbody, determine (a) the fraction of emitted radiation that falls in the visible range ($0.40\text{ to }0.76\ \mu\text{m}$) and (b) the wavelength at which emission peaks.
>
> **Solution:**
> **(a) Visible fraction:**
> Compute the $\lambda T$ products at both band edges:
> $$\lambda_1 T = (0.40\ \mu\text{m})(2500\text{ K}) = 1000\ \mu\text{m}\cdot\text{K} \implies f_\lambda(1000) = 0.0003$$
> $$\lambda_2 T = (0.76\ \mu\text{m})(2500\text{ K}) = 1900\ \mu\text{m}\cdot\text{K} \implies f_\lambda(1900) = 0.0521$$
> Subtracting gives the visible fraction:
> $$f_{\text{vis}} = f_\lambda(1900) - f_\lambda(1000) = 0.0521 - 0.0003 = 0.0518 \quad (5.18\%)$$
> Nearly $95\%$ of the radiation from an incandescent bulb is emitted as invisible infrared heat rather than visible light.
>
> **(b) Peak wavelength:**
> $$\lambda_{\max} = \frac{2897.8\ \mu\text{m}\cdot\text{K}}{2500\text{ K}} = 1.159\ \mu\text{m} \quad (\text{near-infrared})$$

> [!question]- Self-Check 1: Solar Peak Wavelength and Visible Fraction
> Modeling the Sun as a blackbody at $T = 5780\text{ K}$, find (a) its peak emission wavelength $\lambda_{\max}$ and (b) the fraction of solar radiation emitted in the visible range ($0.40\text{ to }0.76\ \mu\text{m}$), using linear interpolation in the $f_\lambda$ table above.
>
> > [!success]- Solution
> > **(a)** $\lambda_{\max} = 2897.8 / 5780 = 0.501\ \mu\text{m}$ (green-yellow visible light).
> >
> > **(b)** $\lambda_1 T = 0.40 \times 5780 = 2312\ \mu\text{m}\cdot\text{K}$. Interpolating between $2200$ ($0.1009$) and $2400$ ($0.1403$) gives $f_1 \approx 0.1230$.
> > $\lambda_2 T = 0.76 \times 5780 = 4392.8\ \mu\text{m}\cdot\text{K}$. Interpolating between $4000$ ($0.4809$) and $4500$ ($0.5643$) gives $f_2 \approx 0.5464$.
> > Exact integration gives $f_{\text{vis}} = 0.5479 - 0.1227 = 0.4252$ ($42.52\%$; linear table interpolation gives $42.34\%$, within $0.2$ percentage points).

## 3. Radiative Properties of Real Surfaces, Kirchhoff's Law, and Solar Selectivity

Real engineering surfaces emit less radiation than a blackbody at the same temperature and do not absorb all incident radiation. Four dimensionless surface properties describe how a real surface emits and interacts with incoming radiation (Çengel §15-3 and §15-4, pp. 667-676; Holman §8-3, p. 385).

### Emissivity

The **total hemispherical emissivity** $\varepsilon(T)$ is the ratio of the actual radiation emitted by a surface at temperature $T$ to the radiation emitted by a blackbody at the same temperature:

$$\varepsilon(T) = \frac{E(T)}{E_b(T)} = \frac{E(T)}{\sigma T^4} \qquad (0 \le \varepsilon \le 1)$$

Emissivity varies with material, surface finish (polishing, oxidation), temperature, direction, and wavelength. The **spectral emissivity** is $\varepsilon_\lambda(\lambda, T) = E_\lambda(\lambda, T) / E_{b\lambda}(\lambda, T)$. When $\varepsilon_\lambda$ is approximated as constant across wavelength, the surface is called a **gray surface**; when its radiative properties are also independent of direction, it is a **diffuse-gray surface**.

If $\varepsilon_\lambda$ is known as a piecewise-constant function over spectral bands (for example, $\varepsilon_1$ on $0\text{--}\lambda_1$, $\varepsilon_2$ on $\lambda_1\text{--}\lambda_2$, and $\varepsilon_3$ on $\lambda_2\text{--}\infty$), the average total emissivity at temperature $T$ is the band-weighted sum using $f_\lambda$:

$$\varepsilon(T) = \varepsilon_1 f_\lambda(\lambda_1 T) + \varepsilon_2\left[f_\lambda(\lambda_2 T) - f_\lambda(\lambda_1 T)\right] + \varepsilon_3\left[1 - f_\lambda(\lambda_2 T)\right]$$

Polished metals typically have low emissivities ($\varepsilon \approx 0.02\text{ to }0.10$), which makes polished aluminum foil effective as a radiation shield. Oxidation roughens the surface and raises $\varepsilon$ sharply ($0.6\text{ to }0.85$). Nonmetals (brick, concrete, wood, water, glass, and most paints regardless of color) have high infrared emissivities ($\varepsilon \approx 0.80\text{ to }0.96$).

### Irradiation, Absorptivity, Reflectivity, and Transmissivity

The total radiation flux incident on a surface from all directions and all wavelengths is called the **irradiation**, denoted $G$ ($\text{W/m}^2$). When irradiation $G$ strikes a surface, part is absorbed ($\alpha G$), part is reflected ($\rho G$), and part may pass through the material ($\tau G$). Conservation of energy requires:

$$\alpha + \rho + \tau = 1$$

where $\alpha$ is the **absorptivity**, $\rho$ is the **reflectivity**, and $\tau$ is the **transmissivity** (each between $0$ and $1$). Three special cases appear repeatedly:

- **Opaque surface** ($\tau = 0$): no radiation passes through, so $\alpha + \rho = 1$. Most metals, masonry, and painted surfaces are opaque to thermal radiation.
- **Blackbody** ($\alpha = 1, \rho = 0, \tau = 0$): absorbs all incident radiation.
- **White body** ($\rho = 1, \alpha = 0, \tau = 0$, and $\varepsilon_\lambda = 0$ at all $\lambda$ and $T$): an idealized perfect reflector that reflects all incident radiation diffusely and emits nothing.

Reflection from real surfaces lies between two geometric limits: **specular reflection** (mirror-like, where angle of reflection equals angle of incidence) and **diffuse reflection** (radiation scattered equally in all directions, typical of matte and rough surfaces).

### Kirchhoff's Law and Spectral Selectivity

Consider a small body inside a large isothermal blackbody enclosure at temperature $T$. At thermal equilibrium, the body is at temperature $T$, receives blackbody irradiation $G = E_b(T)$, absorbs $\alpha E_b(T)$, and emits $\varepsilon E_b(T)$. Because net heat transfer must be zero at equilibrium, $\alpha E_b(T) = \varepsilon E_b(T)$, yielding **Kirchhoff's law of thermal radiation**:

$$\varepsilon(T) = \alpha(T) \qquad \text{(total, when gray or irradiated by a blackbody at the same } T\text{)}$$

At any single wavelength $\lambda$ and temperature $T$, the spectral form holds without restriction:

$$\varepsilon_\lambda(\lambda, T) = \alpha_\lambda(\lambda, T)$$

> [!warning] Do not assume $\alpha = \varepsilon$ for solar irradiation
> Kirchhoff's total equality $\alpha = \varepsilon$ fails when the incoming radiation has a very different spectral distribution from the surface's own emission. Solar radiation arrives mostly at short wavelengths ($0.3\text{ to }2.5\ \mu\text{m}$), whereas a roof or collector at $300\text{ to }350\text{ K}$ emits in the far infrared ($5\text{ to }30\ \mu\text{m}$). White paint has low solar absorptivity ($\alpha_{\text{sol}} \approx 0.15$, reflecting $85\%$ of sunlight) but high infrared emissivity ($\varepsilon_{\text{IR}} \approx 0.90$, radiating heat away readily), so white roofs stay much cooler in sunlight than polished aluminum ($\alpha_{\text{sol}} \approx 0.15, \varepsilon_{\text{IR}} \approx 0.05$). Conversely, selective solar absorber coatings (such as black chrome) are engineered for high $\alpha_{\text{sol}} \approx 0.95$ and low $\varepsilon_{\text{IR}} \approx 0.10$ to capture sunlight while minimizing infrared heat loss.

The **greenhouse effect** relies on the same spectral separation. Ordinary window glass has high transmissivity ($\tau_\lambda \approx 0.85\text{ to }0.90$) across the short-wave solar band ($0.3\text{ to }3\ \mu\text{m}$) but drops to near zero ($\tau_\lambda \approx 0$) for wavelengths above $3\ \mu\text{m}$. Sunlight passes through the glass and warms interior surfaces; those room-temperature surfaces then radiate at wavelengths around $10\ \mu\text{m}$, which the glass absorbs and traps rather than transmitting back out.

![[rad-02-surface-properties-greenhouse.webp|580]]
*Figure 2: (a) Energy balance on a semitransparent layer ($\alpha + \rho + \tau = 1$). (b) Spectral separation between solar radiation ($5780\text{ K}$), room-temperature infrared emission ($300\text{ K}$), and the transmissivity cutoff of ordinary glass near $3\ \mu\text{m}$ that produces the greenhouse effect.*

> [!example] Worked Example 3: Average Emissivity from a Step Spectral Function (Çengel Ex. 15-3, p. 669)
> A diffuse surface at $T = 800\text{ K}$ has a spectral emissivity approximated by three constant bands: $\varepsilon_1 = 0.3$ for $0 \le \lambda < 3\ \mu\text{m}$, $\varepsilon_2 = 0.8$ for $3 \le \lambda < 7\ \mu\text{m}$, and $\varepsilon_3 = 0.1$ for $\lambda \ge 7\ \mu\text{m}$. Determine (a) the average total emissivity $\varepsilon$ and (b) the total emissive power $E$ of the surface.
>
> **Solution:**
> **(a) Average emissivity:**
> Compute $\lambda T$ at the two band boundaries:
> $$\lambda_1 T = (3\ \mu\text{m})(800\text{ K}) = 2400\ \mu\text{m}\cdot\text{K} \implies f_\lambda(2400) = 0.1403$$
> $$\lambda_2 T = (7\ \mu\text{m})(800\text{ K}) = 5600\ \mu\text{m}\cdot\text{K} \implies f_\lambda(5600) = 0.7010$$
> Weight each band emissivity by its blackbody energy fraction:
> $$\varepsilon = \varepsilon_1 f_1 + \varepsilon_2(f_2 - f_1) + \varepsilon_3(1 - f_2)$$
> $$\varepsilon = 0.3(0.1403) + 0.8(0.7010 - 0.1403) + 0.1(1 - 0.7010)$$
> $$\varepsilon = 0.04209 + 0.44856 + 0.02990 = 0.5206$$
>
> **(b) Total emissive power:**
> $$E = \varepsilon \sigma T^4 = (0.5206)(5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4)(800\text{ K})^4 = 12{,}090\text{ W/m}^2 = 12.09\text{ kW/m}^2$$

> [!example] Worked Example 4: Solar Collector Glass Cover and Absorber Plate
> Solar radiation strikes a flat-plate solar collector of area $A = 5\text{ m}^2$ at a flux of $G = 800\text{ W/m}^2$. The glass cover has reflectivity $\rho_g = 0.12$ and transmissivity $\tau_g = 0.85$. Underneath the glass sits an opaque absorber plate with solar absorptivity $\alpha_p = 0.90$. Neglecting multiple reflections between the plate and glass, determine (a) the absorptivity of the glass cover and the rate of solar energy absorbed by the glass, and (b) the rate of solar energy absorbed by the absorber plate.
>
> **Solution:**
> **(a) Glass cover:**
> From $\alpha_g + \rho_g + \tau_g = 1$:
> $$\alpha_g = 1 - 0.12 - 0.85 = 0.03$$
> $$\dot{Q}_{\text{abs,glass}} = \alpha_g G A = (0.03)(800\text{ W/m}^2)(5\text{ m}^2) = 120\text{ W}$$
>
> **(b) Absorber plate:**
> The flux transmitted through the glass to the absorber plate is:
> $$G_{\text{tr}} = \tau_g G = (0.85)(800\text{ W/m}^2) = 680\text{ W/m}^2$$
> The rate absorbed by the plate is:
> $$\dot{Q}_{\text{abs,plate}} = \alpha_p G_{\text{tr}} A = (0.90)(680\text{ W/m}^2)(5\text{ m}^2) = 3060\text{ W}$$

> [!question]- Self-Check 2: Equilibrium Temperature of a White-Painted Panel in Sunlight
> An insulated flat roof panel painted with white titanium-dioxide paint ($\alpha_{\text{sol}} = 0.15$, $\varepsilon_{\text{IR}} = 0.90$) receives solar irradiation $G_{\text{sol}} = 900\text{ W/m}^2$ while exchanging infrared radiation with surroundings at $T_{\text{surr}} = 300\text{ K}$. Neglecting convection, find the steady-state equilibrium temperature $T_{\text{eq}}$ of the panel.
>
> > [!success]- Solution
> > At steady state, absorbed solar flux equals net infrared emission:
> > $$\alpha_{\text{sol}} G_{\text{sol}} = \varepsilon_{\text{IR}} \sigma (T_{\text{eq}}^4 - T_{\text{surr}}^4)$$
> > $$T_{\text{eq}}^4 = T_{\text{surr}}^4 + \frac{\alpha_{\text{sol}} G_{\text{sol}}}{\varepsilon_{\text{IR}} \sigma} = 300^4 + \frac{0.15(900)}{0.90(5.67 \times 10^{-8})} = 8.100 \times 10^9 + 2.6455 \times 10^9 = 1.0746 \times 10^{10}\text{ K}^4$$
> > $$T_{\text{eq}} = (1.0746 \times 10^{10})^{1/4} = 321.96\text{ K} \approx 48.8^\circ\text{C}$$

## 4. The View Factor and View Factor Algebra

Radiation travels in straight lines, so how much radiation leaving surface $i$ actually reaches surface $j$ depends on their sizes, shapes, and relative orientation. That purely geometric fraction is the **view factor** (also called configuration factor or shape factor) $F_{ij}$ (Çengel §15-5, p. 678; Holman §8-4, p. 390):

$$F_{ij} = \text{fraction of the radiation leaving diffuse surface } i \text{ that strikes surface } j \text{ directly}$$

By definition, $0 \le F_{ij} \le 1$. If surface $i$ cannot see surface $j$ at all, $F_{ij} = 0$; if surface $j$ completely surrounds surface $i$, $F_{ij} = 1$. The view factor is a purely geometric quantity independent of surface temperature or emissivity.

Rather than evaluating the double area integral that defines $F_{ij}$, engineers determine view factors for almost all practical enclosures using five algebraic rules plus Hottel's crossed-strings method for 2-D geometries:

1. **Reciprocity relation:**
   $$A_i F_{ij} = A_j F_{ji}$$
   Note that $F_{ij} = F_{ji}$ holds *only* when $A_i = A_j$.
2. **Summation rule (closed enclosure of $N$ surfaces):**
   $$\sum_{j=1}^{N} F_{ij} = 1 \qquad (\text{for each surface } i = 1, 2, \dots, N)$$
   Every ray leaving surface $i$ must strike one of the $N$ surfaces forming the enclosure (including surface $i$ itself if it is concave).
3. **Self-viewing rule:**
   - $F_{ii} = 0$ for any **flat** or **convex** surface (no straight ray leaving the surface can strike it again).
   - $F_{ii} > 0$ for a **concave** surface (such as the inside of a cylinder or sphere).
4. **Superposition rule:** If a receiving surface $j$ is divided into non-overlapping sub-surfaces $j_1$ and $j_2$, then:
   $$F_{i \to (j_1 + j_2)} = F_{i \to j_1} + F_{i \to j_2}$$
   (Note that superposition applies to the *receiving* surface; if the *emitting* surface is split, you must weight by area using reciprocity.)
5. **Symmetry rule:** Two or more surfaces that are geometrically identical in their orientation relative to surface $i$ have equal view factors from $i$: $F_{ij} = F_{ik}$.

### Hottel's Crossed-Strings Method (2-D Infinitely Long Geometries)

When an enclosure or pair of surfaces is infinitely long in one direction (so its cross section is constant, such as long ducts, parallel strips, or furnace troughs), Hottel's crossed-strings method finds the exact view factor between any two surfaces $1$ and $2$ using only lengths measured in the 2-D cross section (Çengel §15-6, p. 685; Holman §8-4, p. 396). Stretch tight imaginary strings connecting the endpoints of surface $1$ to the endpoints of surface $2$: two strings cross each other ("crossed strings") and two do not ("uncrossed strings"). Then:

$$F_{1 \to 2} = \frac{\sum(\text{crossed strings}) - \sum(\text{uncrossed strings})}{2 L_1}$$

where $L_1$ is the cross-sectional width (or arc length) of surface $1$. For a closed three-surface 2-D duct with flat sides $L_1, L_2, L_3$ (such as a triangular duct), the crossed strings coincide with the other two walls and the uncrossed string connecting opposite vertices shrinks to the third wall, giving:

$$F_{12} = \frac{L_1 + L_2 - L_3}{2 L_1}$$

![[rad-03-view-factors-crossed-strings.webp|580]]
*Figure 3: Two workhorse view-factor techniques. (a) Concentric spheres solved by the self-viewing, summation, and reciprocity rules (Example 5). (b) Hottel's crossed-strings construction for offset parallel plates (Example 6), where red solid lines are crossed strings and blue dashed lines are uncrossed strings.*

> [!example] Worked Example 5: View Factors Between Concentric Spheres (Çengel Ex. 15-4, p. 680)
> Consider two concentric spheres of inner radius $r_1 = 0.20\text{ m}$ and outer radius $r_2 = 0.40\text{ m}$ forming a two-surface enclosure (outer surface of inner sphere is surface $1$; inner surface of outer sphere is surface $2$). Determine all four view factors $F_{11}, F_{12}, F_{21}, F_{22}$.
>
> **Solution:**
> Surface $1$ is convex, so it cannot see itself:
> $$F_{11} = 0$$
> By the summation rule on surface $1$ ($F_{11} + F_{12} = 1$):
> $$F_{12} = 1 - F_{11} = 1$$
> By reciprocity ($A_1 F_{12} = A_2 F_{21}$) with $A = 4\pi r^2$:
> $$F_{21} = \frac{A_1}{A_2} F_{12} = \frac{4\pi r_1^2}{4\pi r_2^2}(1) = \left(\frac{0.20}{0.40}\right)^2 = 0.25$$
> Finally, by the summation rule on the concave surface $2$ ($F_{21} + F_{22} = 1$):
> $$F_{22} = 1 - F_{21} = 1 - 0.25 = 0.75$$
> Notice that $75\%$ of the radiation leaving the inner wall of the outer sphere strikes another part of itself.

> [!example] Worked Example 6: Hottel's Crossed-Strings Method (Çengel Ex. 15-8, p. 686)
> Two infinitely long parallel plates of widths $a = 12\text{ cm}$ (surface $1$) and $b = 5\text{ cm}$ (surface $2$) are separated by a perpendicular distance $c = 6\text{ cm}$ and aligned along their left edges (Figure 3b). Determine the view factor $F_{1 \to 2}$.
>
> **Solution:**
> Place the left edge of surface $1$ at $(0,0)$ and its right edge at $(12,0)$; surface $2$ runs from $(0,6)$ to $(5,6)$.
>
> **Uncrossed strings** (connecting left-to-left and right-to-right):
> $$L_3 = 6.00\text{ cm}, \qquad L_4 = \sqrt{(12 - 5)^2 + 6^2} = \sqrt{49 + 36} = \sqrt{85} = 9.220\text{ cm}$$
>
> **Crossed strings** (connecting diagonals):
> $$L_5 = \sqrt{5^2 + 6^2} = \sqrt{61} = 7.810\text{ cm}, \qquad L_6 = \sqrt{12^2 + 6^2} = \sqrt{180} = 13.416\text{ cm}$$
>
> Applying Hottel's formula with $L_1 = a = 12\text{ cm}$:
> $$F_{1 \to 2} = \frac{(L_5 + L_6) - (L_3 + L_4)}{2 L_1} = \frac{(7.810 + 13.416) - (6.00 + 9.220)}{2(12)} = \frac{21.226 - 15.220}{24} = 0.250$$

> [!example] Worked Example 7: View Factors in an Infinitely Long Triangular Duct (Çengel Ex. 15-7, p. 684)
> An infinitely long duct has a triangular cross section with flat side lengths $L_1 = 3\text{ m}$, $L_2 = 4\text{ m}$, and $L_3 = 5\text{ m}$. Determine $F_{12}$ and $F_{13}$.
>
> **Solution:**
> All three walls are flat, so $F_{11} = F_{22} = F_{33} = 0$. Using the closed 3-surface triangular duct formula (which follows directly from summation + reciprocity on $A_i = L_i \times 1\text{ m}$):
> $$F_{12} = \frac{L_1 + L_2 - L_3}{2 L_1} = \frac{3 + 4 - 5}{2(3)} = \frac{2}{6} = \frac{1}{3} = 0.333$$
> $$F_{13} = 1 - F_{12} = 1 - \frac{1}{3} = \frac{2}{3} = 0.667$$
> Checking with the formula for $F_{13}$: $(L_1 + L_3 - L_2)/(2L_1) = (3 + 5 - 4)/6 = 4/6 = 0.667$.

> [!question]- Self-Check 3: Concentric Cylinders View Factors
> Two very long concentric cylinders have inner diameter $D_1 = 0.10\text{ m}$ and outer diameter $D_2 = 0.25\text{ m}$. Find $F_{12}$, $F_{21}$, and $F_{22}$.
>
> > [!success]- Solution
> > Surface $1$ is convex and completely enclosed by surface $2$, so $F_{11} = 0$ and $F_{12} = 1$.
> > By reciprocity with $A_i = \pi D_i L$:
> > $$F_{21} = \frac{A_1}{A_2} F_{12} = \frac{D_1}{D_2} = \frac{0.10}{0.25} = 0.40$$
> > By summation on surface $2$: $F_{22} = 1 - F_{21} = 0.60$. (Notice the ratio is $D_1/D_2$ for cylinders, whereas it is $(r_1/r_2)^2$ for spheres.)

## 5. Radiation Exchange in Black and Diffuse-Gray Enclosures

With surface properties and view factors established, we can compute net radiation heat transfer rates inside enclosures. Throughout this section, the medium filling the enclosure (such as air or vacuum) is treated as **nonparticipating** (it neither absorbs nor emits radiation), and each surface is isothermal with uniform radiosity.

### Black Enclosures

When every surface in an enclosure is a blackbody ($\varepsilon_i = \alpha_i = 1$), there are no reflections. All radiation leaving surface $i$ is pure emission $A_i E_{bi} = A_i \sigma T_i^4$, and the fraction striking surface $j$ is completely absorbed. Using reciprocity ($A_i F_{ij} = A_j F_{ji}$), the net rate of radiation heat transfer from black surface $i$ to black surface $j$ is:

$$\dot{Q}_{ij} = A_i F_{ij} \sigma (T_i^4 - T_j^4) \qquad (\text{W})$$

The net rate of radiation leaving black surface $i$ to the entire $N$-surface enclosure is the sum over all surfaces:

$$\dot{Q}_i = \sum_{j=1}^{N} \dot{Q}_{ij} = \sum_{j=1}^{N} A_i F_{ij} \sigma (T_i^4 - T_j^4)$$

A positive $\dot{Q}_i$ means surface $i$ loses net heat by radiation (heat must be supplied to maintain $T_i$); a negative $\dot{Q}_i$ means surface $i$ absorbs net radiation (heat must be removed to maintain $T_i$).

> [!example] Worked Example 8: Black Cubical Furnace (Çengel Ex. 15-9, p. 688)
> A $5\text{ m} \times 5\text{ m} \times 5\text{ m}$ cubical furnace has black interior surfaces. The base (surface $1$) is maintained at $T_1 = 800\text{ K}$, the top (surface $2$) is at $T_2 = 1500\text{ K}$, and all four side walls (combined as surface $3$) are at $T_3 = 500\text{ K}$. Determine the net rate of radiation heat transfer (a) between the base and the side surfaces, (b) between the base and the top surface, and (c) leaving the base surface overall.
>
> **Solution:**
> The base area is $A_1 = (5\text{ m})(5\text{ m}) = 25\text{ m}^2$. For two aligned parallel $5\text{ m} \times 5\text{ m}$ squares separated by $5\text{ m}$ (ratio $L/D = 1$), standard view-factor charts (Çengel Fig. 15-37, p. 681) give $F_{12} = 0.20$ (exact analytical value: $0.19982$). Because the base is flat ($F_{11} = 0$), summation gives $F_{13} = 1 - F_{12} = 0.80$.
>
> **(a) Net radiation from base to the four side walls:**
> $$\dot{Q}_{13} = A_1 F_{13} \sigma (T_1^4 - T_3^4) = (25)(0.80)(5.67 \times 10^{-8})(800^4 - 500^4)$$
> $$\dot{Q}_{13} = 1.134 \times 10^{-6}(4.096 \times 10^{11} - 6.250 \times 10^{10}) = 393{,}610\text{ W} \approx 393.6\text{ kW}$$
>
> **(b) Net radiation from base to the top surface:**
> $$\dot{Q}_{12} = A_1 F_{12} \sigma (T_1^4 - T_2^4) = (25)(0.20)(5.67 \times 10^{-8})(800^4 - 1500^4)$$
> $$\dot{Q}_{12} = 2.835 \times 10^{-7}(4.096 \times 10^{11} - 5.0625 \times 10^{12}) = -1{,}319{,}100\text{ W} \approx -1319.1\text{ kW}$$
> The negative sign means the hot top wall transfers $1319.1\text{ kW}$ *to* the base.
>
> **(c) Net radiation leaving the base:**
> $$\dot{Q}_1 = \dot{Q}_{12} + \dot{Q}_{13} = -1319.1 + 393.6 = -925.5\text{ kW}$$
> Heat must be removed from the base at $925.5\text{ kW}$ to hold it at $800\text{ K}$.[^1]

### Radiosity and the Oppenheim Radiation Network for Diffuse-Gray Enclosures

Because real surfaces are not black ($\varepsilon < 1$), radiation reflects back and forth repeatedly inside an enclosure before absorption, making it impractical to track individual bounces. Instead, A. K. Oppenheim introduced **radiosity** $J_i$ ($\text{W/m}^2$), defined as the *total* radiation flux leaving surface $i$ per unit area, equal to its emitted flux plus its reflected portion of the incoming irradiation $G_i$:

$$J_i = \varepsilon_i E_{bi} + \rho_i G_i = \varepsilon_i E_{bi} + (1 - \varepsilon_i) G_i \qquad (\text{opaque diffuse-gray surface, } \rho_i = 1 - \alpha_i = 1 - \varepsilon_i)$$

The net radiation heat transfer leaving surface $i$ is the difference between what leaves ($J_i$) and what arrives ($G_i$), multiplied by area $A_i$. Eliminating $G_i$ using the radiosity definition gives:

$$\dot{Q}_i = A_i(J_i - G_i) = \frac{E_{bi} - J_i}{\dfrac{1 - \varepsilon_i}{\varepsilon_i A_i}} = \frac{E_{bi} - J_i}{R_{si}}$$

Meanwhile, the net radiation exchanged through space between two surfaces $i$ and $j$ is the radiation leaving $i$ that hits $j$ minus the radiation leaving $j$ that hits $i$:

$$\dot{Q}_{ij} = A_i F_{ij}(J_i - J_j) = \frac{J_i - J_j}{\dfrac{1}{A_i F_{ij}}} = \frac{J_i - J_j}{R_{ij}}$$

These two equations have the exact structure of Ohm's law, extending the thermal resistance analogy from `[[Steady-State Conduction and Thermal Resistance Networks]]` directly into radiation (Çengel §15-8, pp. 691-694; Holman §8-6, pp. 405-412):

In this network, emissive power $E_{bi} = \sigma T_i^4$ and radiosity $J_i$ ($\text{W/m}^2$) play the role of voltage potentials, while the net radiation heat rates $\dot{Q}_i$ and $\dot{Q}_{ij}$ ($\text{W}$) play the role of currents. Each surface has a surface resistance $R_{si} = (1 - \varepsilon_i)/(\varepsilon_i A_i)$ ($\text{m}^{-2}$) between $E_{bi}$ and $J_i$ (which vanishes for a black surface where $\varepsilon_i = 1$ and $J_i = E_{bi}$), and each pair of surfaces shares a space resistance $R_{ij} = 1/(A_i F_{ij})$ ($\text{m}^{-2}$) between $J_i$ and $J_j$.

### Two-Surface Diffuse-Gray Enclosures

For any enclosure formed by two opaque diffuse-gray surfaces, the network is a single series chain of three resistances: $R_{s1}$, $R_{12}$, and $R_{s2}$ (Figure 4a). Summing the three resistances yields the master two-surface equation:

$$\dot{Q}_{12} = \frac{\sigma(T_1^4 - T_2^4)}{\dfrac{1 - \varepsilon_1}{\varepsilon_1 A_1} + \dfrac{1}{A_1 F_{12}} + \dfrac{1 - \varepsilon_2}{\varepsilon_2 A_2}}$$

Four standard engineering geometries reduce this formula to compact expressions:

| Two-surface geometry | Area and view factor | Simplified net radiation rate $\dot{Q}_{12}$ |
| :--- | :--- | :--- |
| Two infinitely large parallel plates | $A_1 = A_2 = A$, $F_{12} = 1$ | $\dot{Q}_{12} = \dfrac{A\sigma(T_1^4 - T_2^4)}{\dfrac{1}{\varepsilon_1} + \dfrac{1}{\varepsilon_2} - 1}$ |
| Two long concentric cylinders | $A_1/A_2 = r_1/r_2$, $F_{12} = 1$ | $\dot{Q}_{12} = \dfrac{A_1\sigma(T_1^4 - T_2^4)}{\dfrac{1}{\varepsilon_1} + \dfrac{1 - \varepsilon_2}{\varepsilon_2}\left(\dfrac{r_1}{r_2}\right)}$ |
| Two concentric spheres | $A_1/A_2 = (r_1/r_2)^2$, $F_{12} = 1$ | $\dot{Q}_{12} = \dfrac{A_1\sigma(T_1^4 - T_2^4)}{\dfrac{1}{\varepsilon_1} + \dfrac{1 - \varepsilon_2}{\varepsilon_2}\left(\dfrac{r_1}{r_2}\right)^2}$ |
| Small convex object ($1$) in large isothermal enclosure ($2$) | $A_1 / A_2 \to 0$, $F_{12} = 1$ | $\dot{Q}_{12} = \varepsilon_1 A_1 \sigma(T_1^4 - T_2^4)$ |

The fourth row explains why the emissivity of a large room's walls drops out completely when calculating radiation loss from a steam pipe or human body: because $A_1/A_2 \to 0$, the outer surface resistance $(1-\varepsilon_2)/(\varepsilon_2 A_2)$ vanishes, so any large enclosure behaves like a blackbody cavity at $T_2$.

### Three-Surface Enclosures and Reradiating Surfaces

In a three-surface enclosure, the three radiosity nodes $J_1, J_2, J_3$ form a triangle of space resistances $R_{12}, R_{13}, R_{23}$, each tied to its own $E_{bi}$ through $R_{si}$. An especially important practical case is a **reradiating surface** (also called an adiabatic or well-insulated refractory wall, such as the insulated floor or side wall of a furnace): its net heat transfer is zero ($\dot{Q}_3 = 0$).

Because zero current flows through $R_{s3}$, there is no potential drop across $R_{s3}$:

$$\dot{Q}_3 = \frac{E_{b3} - J_3}{R_{s3}} = 0 \implies J_3 = E_{b3} = \sigma T_3^4$$

This produces two powerful simplifications (Figure 4b):
1. The space resistances $R_{13}$ and $R_{23}$ sit in series with each other and in parallel with $R_{12}$, so the triangle reduces to a single series-parallel network with no simultaneous equations to solve.
2. Neither $\dot{Q}_{12}$ nor the equilibrium temperature $T_3$ of the reradiating wall depends on its emissivity $\varepsilon_3$!

![[rad-04-radiation-network-enclosures.webp|580]]
*Figure 4: Oppenheim radiation resistance networks. (a) General two-surface diffuse-gray enclosure with two surface resistances and one space resistance in series. (b) Three-surface triangular furnace with a black wall, a gray wall, and an insulated reradiating wall (Example 10).*

> [!example] Worked Example 9: Two Large Parallel Gray Plates (Çengel Ex. 15-10, p. 694)
> Two very large parallel plates are maintained at uniform temperatures $T_1 = 800\text{ K}$ and $T_2 = 500\text{ K}$ with emissivities $\varepsilon_1 = 0.2$ and $\varepsilon_2 = 0.7$. Determine the net rate of radiation heat transfer per unit surface area.
>
> **Solution:**
> Using the large parallel plates formula:
> $$q''_{12} = \frac{\dot{Q}_{12}}{A} = \frac{\sigma(T_1^4 - T_2^4)}{\dfrac{1}{\varepsilon_1} + \dfrac{1}{\varepsilon_2} - 1} = \frac{(5.67 \times 10^{-8})(800^4 - 500^4)}{\dfrac{1}{0.2} + \dfrac{1}{0.7} - 1}$$
> The denominator is $5.000 + 1.4286 - 1 = 5.4286$. Thus:
> $$q''_{12} = \frac{(5.67 \times 10^{-8})(4.096 \times 10^{11} - 6.250 \times 10^{10})}{5.4286} = \frac{19{,}680.6}{5.4286} = 3625.4\text{ W/m}^2 \approx 3.625\text{ kW/m}^2$$

> [!example] Worked Example 10: Three-Surface Furnace with a Reradiating Wall (Çengel Ex. 15-12, p. 698)
> A very long furnace has an equilateral triangular cross section of side length $L = 1\text{ m}$. The base (surface $1$) is diffuse-gray at $T_1 = 600\text{ K}$ with $\varepsilon_1 = 0.7$. The left wall (surface $2$) is black at $T_2 = 1000\text{ K}$. The right wall (surface $3$) is well insulated ($\dot{Q}_3 = 0$). Determine (a) the net rate of radiation heat transfer from surface $2$ to surface $1$ per meter of furnace length and (b) the equilibrium temperature $T_3$ of the insulated wall.
>
> **Solution:**
> Take unit length ($1\text{ m}$), so $A_1 = A_2 = A_3 = 1\text{ m}^2$. By symmetry of the equilateral triangle with flat walls ($F_{ii} = 0$), every pair has $F_{12} = F_{13} = F_{23} = 0.5$.
>
> **Resistances (Figure 4b):**
> - Surface $2$ is black ($\varepsilon_2 = 1$): $R_{s2} = 0 \implies J_2 = E_{b2}$.
> - Surface $1$: $R_{s1} = \dfrac{1 - \varepsilon_1}{\varepsilon_1 A_1} = \dfrac{1 - 0.7}{(0.7)(1)} = 0.4286\text{ m}^{-2}$.
> - Space resistances: $R_{12} = R_{13} = R_{23} = \dfrac{1}{(1)(0.5)} = 2.000\text{ m}^{-2}$.
>
> **Blackbody emissive powers:**
> $$E_{b1} = (5.67 \times 10^{-8})(600)^4 = 7348.3\text{ W/m}^2, \qquad E_{b2} = (5.67 \times 10^{-8})(1000)^4 = 56{,}700\text{ W/m}^2$$
>
> **(a) Net heat transfer per meter of length:**
> Because $\dot{Q}_3 = 0$, $R_{13}$ and $R_{23}$ are in series ($2.0 + 2.0 = 4.0\text{ m}^{-2}$), placed in parallel with $R_{12} = 2.0\text{ m}^{-2}$:
> $$R_{\text{space,eq}} = \left(\frac{1}{2.0} + \frac{1}{4.0}\right)^{-1} = \frac{4}{3} = 1.3333\text{ m}^{-2}$$
> Adding $R_{s1}$ in series gives the total resistance:
> $$R_{\text{tot}} = 0.4286 + 1.3333 = 1.7619\text{ m}^{-2}$$
> $$\dot{Q}_{21} = \frac{E_{b2} - E_{b1}}{R_{\text{tot}}} = \frac{56{,}700 - 7348.3}{1.7619} = 28{,}010\text{ W/m} \approx 28.01\text{ kW/m}$$
>
> **(b) Equilibrium temperature of the insulated wall:**
> First find $J_1$ from the drop across $R_{s1}$:
> $$J_1 = E_{b1} + \dot{Q}_{21} R_{s1} = 7348.3 + (28{,}010)(0.4286) = 19{,}353\text{ W/m}^2$$
> Because $R_{13} = R_{23} = 2.0\text{ m}^{-2}$, node $J_3$ sits exactly halfway between $J_1$ and $J_2 = E_{b2}$:
> $$E_{b3} = J_3 = \frac{J_1 + E_{b2}}{2} = \frac{19{,}353 + 56{,}700}{2} = 38{,}026\text{ W/m}^2$$
> $$T_3 = \left(\frac{E_{b3}}{\sigma}\right)^{1/4} = \left(\frac{38{,}026}{5.67 \times 10^{-8}}\right)^{1/4} = 905.0\text{ K}$$

> [!question]- Self-Check 4: Concentric Gray Spheres Exchange
> Two concentric gray spheres have inner radius $r_1 = 0.15\text{ m}$ ($\varepsilon_1 = 0.6$, $T_1 = 700\text{ K}$) and outer radius $r_2 = 0.30\text{ m}$ ($\varepsilon_2 = 0.4$, $T_2 = 400\text{ K}$). Compute the net radiation heat transfer rate $\dot{Q}_{12}$.
>
> > [!success]- Solution
> > $A_1 = 4\pi(0.15)^2 = 0.28274\text{ m}^2$, and $(r_1/r_2)^2 = (0.15/0.30)^2 = 0.25$.
> > The resistance factor in the denominator is:
> > $$\frac{1}{\varepsilon_1} + \frac{1 - \varepsilon_2}{\varepsilon_2}\left(\frac{r_1}{r_2}\right)^2 = \frac{1}{0.6} + \frac{0.6}{0.4}(0.25) = 1.6667 + 0.3750 = 2.0417$$
> > $$\dot{Q}_{12} = \frac{(0.28274)(5.67 \times 10^{-8})(700^4 - 400^4)}{2.0417} = \frac{3438.8}{2.0417} = 1684.3\text{ W} \approx 1.684\text{ kW}$$

## 6. Radiation Shields, Combined-Mode Heat Transfer, and Temperature Measurement Errors

### Radiation Shields

Inserting a thin, high-reflectivity (low-emissivity) metal sheet between two radiating surfaces cuts radiation heat transfer sharply without adding bulky insulation. In the Oppenheim network, each thin parallel shield (surface $3$, with emissivities $\varepsilon_{3,1}$ facing plate $1$ and $\varepsilon_{3,2}$ facing plate $2$) splits the single space resistance into two gaps and adds two surface resistances in series (Çengel §15-9, p. 700; Holman §8-7, p. 417):

$$q''_{12,\text{one shield}} = \frac{\sigma(T_1^4 - T_2^4)}{\left(\dfrac{1}{\varepsilon_1} + \dfrac{1}{\varepsilon_{3,1}} - 1\right) + \left(\dfrac{1}{\varepsilon_{3,2}} + \dfrac{1}{\varepsilon_2} - 1\right)} = \frac{\sigma(T_1^4 - T_2^4)}{\dfrac{1}{\varepsilon_1} + \dfrac{1}{\varepsilon_2} + \dfrac{1}{\varepsilon_{3,1}} + \dfrac{1}{\varepsilon_{3,2}} - 2}$$

In the special case where all plates and all $N$ shields share the exact same emissivity $\varepsilon$, the denominator grows by a factor of $(N + 1)$, giving the simple **equal-emissivity $N$-shield rule**:

$$\frac{\dot{Q}_{12,N\text{ shields}}}{\dot{Q}_{12,\text{no shield}}} = \frac{1}{N + 1}$$

Thus $1$ equal-emissivity shield cuts heat transfer by $50\%$, and $4$ equal-emissivity shields cut it by $80\%$. If the shield is made of polished aluminum foil ($\varepsilon_3 \approx 0.04$), a single shield achieves more than $90\%$ reduction because $2/\varepsilon_3 = 50$ dominates the resistance chain (Figure 5a).

### Combined Convection and Radiation

Most real surfaces in air, such as bare steam pipes, furnace casings, and boiler tubes, lose heat simultaneously by convection and radiation in parallel. As introduced in `[[Steady-State Conduction and Thermal Resistance Networks]]`, when the surrounding walls are at the same temperature as the ambient air ($T_{\text{surr}} = T_\infty$), the two parallel paths add directly:

$$\dot{Q}_{\text{tot}} = \dot{Q}_{\text{conv}} + \dot{Q}_{\text{rad}} = h_{\text{conv}} A(T_s - T_\infty) + \varepsilon A \sigma (T_s^4 - T_{\text{surr}}^4)$$

Factoring $(T_s^4 - T_{\text{surr}}^4) = (T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})(T_s - T_{\text{surr}})$ defines the **linearized radiation heat transfer coefficient** $h_{\text{rad}}$:

$$h_{\text{rad}} = \varepsilon \sigma (T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}}) \qquad \text{and} \qquad h_{\text{comb}} = h_{\text{conv}} + h_{\text{rad}}$$

Inside water-tube boilers, **pendant superheaters** (hanging near the furnace exit) are a classic plant example of combined-mode heat transfer: they absorb energy simultaneously by convection from hot flue gas and by direct radiation from the luminous furnace flame.

### Radiation Error in Temperature Measurement

When a bare thermocouple bead (temperature $T_{\text{tc}}$, emissivity $\varepsilon$) is inserted into a hot gas stream ($T_{\text{gas}}$, convection coefficient $h$) flowing inside a cooler duct whose walls are at $T_{\text{wall}}$, the bead loses heat by radiation to the cooler walls and must therefore read *lower* than the true gas temperature so that convective heating from the gas balances the radiative loss (Çengel §15-9, p. 703; Holman §8-12, p. 437). At steady state, neglecting conduction along the thermocouple leads:

$$h(T_{\text{gas}} - T_{\text{tc}}) = \varepsilon \sigma (T_{\text{tc}}^4 - T_{\text{wall}}^4) \implies T_{\text{gas}} = T_{\text{tc}} + \frac{\varepsilon \sigma}{h}(T_{\text{tc}}^4 - T_{\text{wall}}^4)$$

To minimize this measurement error, engineers enclose the thermocouple in a polished, low-emissivity radiation shield (lowering $\varepsilon$ and raising the effective wall temperature seen by the bead) or increase gas velocity over the bead using an aspiration pyrometer (raising $h$).

![[rad-05-shields-combined-mode.webp|580]]
*Figure 5: (a) Remaining radiation heat flux vs. number of parallel shields for equal-emissivity shields ($1/(N+1)$) compared against a single polished aluminum foil shield (Example 11). (b) Bare $70\text{-mm}$ steam pipe heat loss per meter showing radiation overtaking natural/mild convection above $260^\circ\text{C}$ (Example 12).*

> [!example] Worked Example 11: Polished Aluminum Radiation Shield (Holman Ex. 8-10, p. 418)
> Two large parallel plates with emissivities $\varepsilon_1 = 0.3$ and $\varepsilon_2 = 0.8$ are maintained at $T_1 = 800\text{ K}$ and $T_2 = 400\text{ K}$. A thin polished aluminum radiation shield with emissivity $\varepsilon_3 = 0.04$ on both sides is placed between them. Determine (a) the percentage reduction in radiation heat transfer and (b) the steady-state temperature $T_3$ of the shield.
>
> **Solution:**
> **(a) Percentage reduction:**
> Without the shield, the dimensionless resistance denominator is:
> $$R_{\text{no}} = \frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} - 1 = \frac{1}{0.3} + \frac{1}{0.8} - 1 = 3.3333 + 1.2500 - 1 = 3.5833$$
> With the aluminum shield ($\varepsilon_{3,1} = \varepsilon_{3,2} = 0.04$):
> $$R_{\text{with}} = \frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} + \frac{2}{\varepsilon_3} - 2 = 3.3333 + 1.2500 + 50.0000 - 2 = 52.5833$$
> The fraction of heat transfer remaining is:
> $$\frac{\dot{Q}_{\text{with}}}{\dot{Q}_{\text{no}}} = \frac{R_{\text{no}}}{R_{\text{with}}} = \frac{3.5833}{52.5833} = 0.06815 \quad (6.82\%)$$
> The single foil shield reduces radiation heat transfer by $1 - 0.06815 = 93.2\%$.
>
> **(b) Equilibrium shield temperature $T_3$:**
> At steady state, heat flux from plate $1$ to shield $3$ equals heat flux from shield $3$ to plate $2$:
> $$\frac{T_1^4 - T_3^4}{\dfrac{1}{\varepsilon_1} + \dfrac{1}{\varepsilon_3} - 1} = \frac{T_3^4 - T_2^4}{\dfrac{1}{\varepsilon_3} + \dfrac{1}{\varepsilon_2} - 1}$$
> The two gap resistances are $R_{13} = 3.3333 + 25 - 1 = 27.3333$ and $R_{32} = 25 + 1.2500 - 1 = 25.2500$. Solving for $T_3^4$:
> $$T_3^4 = \frac{R_{32} T_1^4 + R_{13} T_2^4}{R_{13} + R_{32}} = \frac{25.25(800^4) + 27.3333(400^4)}{52.5833} = 2.0999 \times 10^{11}\text{ K}^4$$
> $$T_3 = (2.0999 \times 10^{11})^{1/4} = 676.9\text{ K}$$

> [!example] Worked Example 12: Combined Convection and Radiation from a Bare Steam Pipe (ALCO No. 11 / ME Board Oct. 1985)
> A bare horizontal steam pipe of outside diameter $D = 70\text{ mm}$ ($0.070\text{ m}$) has a surface temperature of $T_s = 200^\circ\text{C}$ and emissivity $\varepsilon = 0.80$. It passes through a large room where both the air and walls are at $T_\infty = T_{\text{surr}} = 25^\circ\text{C}$, and the outer convection heat transfer coefficient is $h_{\text{conv}} = 15\text{ W/m}^2\cdot\text{K}$. Determine (a) the convective heat loss per meter of pipe, (b) the radiative heat loss per meter of pipe, (c) the total heat loss per meter and the percentage due to radiation, and (d) the linearized radiation coefficient $h_{\text{rad}}$.
>
> **Solution:**
> For $L = 1\text{ m}$, the outer surface area is $A = \pi D L = \pi(0.070\text{ m})(1\text{ m}) = 0.21991\text{ m}^2$. Convert temperatures to kelvin: $T_s = 200 + 273.15 = 473.15\text{ K}$ and $T_{\text{surr}} = 25 + 273.15 = 298.15\text{ K}$.
>
> **(a) Convective heat loss:**
> $$\frac{\dot{Q}_{\text{conv}}}{L} = h_{\text{conv}}(\pi D)(T_s - T_\infty) = (15)(0.21991)(200 - 25) = 577.3\text{ W/m}$$
>
> **(b) Radiative heat loss (small convex pipe in large room):**
> $$\frac{\dot{Q}_{\text{rad}}}{L} = \varepsilon(\pi D)\sigma(T_s^4 - T_{\text{surr}}^4) = (0.80)(0.21991)(5.67 \times 10^{-8})(473.15^4 - 298.15^4)$$
> $$\frac{\dot{Q}_{\text{rad}}}{L} = 9.9752 \times 10^{-9}(5.0118 \times 10^{10} - 7.9020 \times 10^{9}) = 421.1\text{ W/m}$$
> (Using $+273$ and the older ALCO constant $5.669 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$ gives $420.6\text{ W/m}$, within $0.1\%$.)
>
> **(c) Total heat loss and radiation share:**
> $$\frac{\dot{Q}_{\text{tot}}}{L} = 577.3 + 421.1 = 998.4\text{ W/m}, \qquad \text{Radiation share} = \frac{421.1}{998.4} = 42.2\%$$
>
> **(d) Linearized radiation coefficient:**
> $$h_{\text{rad}} = \frac{\dot{Q}_{\text{rad}}/L}{(\pi D)(T_s - T_\infty)} = \frac{421.1}{(0.21991)(175)} = 10.94\text{ W/m}^2\cdot\text{K}$$
> Notice that at $200^\circ\text{C}$, $h_{\text{rad}} = 10.94\text{ W/m}^2\cdot\text{K}$ is nearly three-quarters as large as $h_{\text{conv}} = 15\text{ W/m}^2\cdot\text{K}$. Dropping radiation on a bare steam pipe would underpredict heat loss by over $40\%$.

> [!question]- Self-Check 5: Thermocouple Radiation Error in a Hot Duct
> A bare thermocouple ($\varepsilon = 0.80$) inside a hot gas duct reads $T_{\text{tc}} = 600\text{ K}$ while the duct walls are at $T_{\text{wall}} = 400\text{ K}$. If the convection coefficient between the gas and thermocouple bead is $h = 60\text{ W/m}^2\cdot\text{K}$, determine the true gas temperature $T_{\text{gas}}$ and the magnitude of the measurement error.
>
> > [!success]- Solution
> > $$T_{\text{gas}} = T_{\text{tc}} + \frac{\varepsilon\sigma}{h}(T_{\text{tc}}^4 - T_{\text{wall}}^4) = 600 + \frac{(0.80)(5.67 \times 10^{-8})}{60}(600^4 - 400^4)$$
> > $$T_{\text{gas}} = 600 + (7.56 \times 10^{-10})(1.296 \times 10^{11} - 2.56 \times 10^{10}) = 600 + 78.6 = 678.6\text{ K}$$
> > The bare thermocouple underreads the true gas temperature by $78.6\text{ K}$.

## Board-Exam Solving Guide (Under 3 Minutes)

### Five-Step Decision Routine

1. **Identify the question class.** Check whether the problem asks for (a) spectral/band emission ($E_{b\lambda}$, $\lambda_{\max}$, $f_\lambda$), (b) surface energy balance ($\alpha + \rho + \tau = 1$, solar vs. IR), (c) geometry only (view factors $F_{ij}$), (d) multi-surface enclosure exchange (Oppenheim network), or (e) radiation shields / combined convection-radiation.
2. **Convert every temperature to absolute scale immediately.** Write $T(\text{K}) = T(^\circ\text{C}) + 273.15$ (or $T(^\circ\text{R}) = T(^\circ\text{F}) + 459.67$) before substituting into any $T^4$ or $\lambda T$ term.
3. **Check whether Kirchhoff's law applies.** Use $\alpha = \varepsilon$ only for gray surfaces or when the irradiation source has a similar temperature to the surface. Keep $\alpha_{\text{sol}}$ and $\varepsilon_{\text{IR}}$ strictly separate for sunlit surfaces.
4. **Build the view factors before the network.** Mark flat/convex surfaces ($F_{ii} = 0$), apply summation ($\sum F_{ij} = 1$) and reciprocity ($A_i F_{ij} = A_j F_{ji}$), and use Hottel's crossed-strings for any 2-D infinitely long geometry.
5. **Draw the Oppenheim network and spot shortcuts.** Set $R_{si} = 0$ ($J_i = E_{bi}$) on black surfaces, set $\dot{Q}_k = 0$ ($J_k = E_{bk}$) on insulated reradiating walls, and drop the outer surface resistance when a small convex object sits inside a large room ($A_1/A_2 \to 0$).

### Common Mistakes to Watch For

- Substituting Celsius temperatures into $T^4$ (such as $200^4 - 25^4$ instead of $473.15^4 - 298.15^4$) underestimates radiative flux by more than an order of magnitude.
- Writing $(T_1 - T_2)^4$ instead of $(T_1^4 - T_2^4)$ violates the Stefan-Boltzmann law, which always takes the difference of fourth powers.
- Setting $F_{ij} = F_{ji}$ when $A_i \ne A_j$ fails on concentric cylinders and spheres, where $F_{12} = 1$ while $F_{21} = A_1/A_2 < 1$. Always enforce $A_i F_{ij} = A_j F_{ji}$.
- Setting $J_i = E_{bi}$ on a gray surface with nonzero heat transfer omits the surface resistance $R_{si} = (1-\varepsilon_i)/(\varepsilon_i A_i)$. That equality holds only on a black surface ($\varepsilon_i = 1$) or a reradiating surface ($\dot{Q}_i = 0$).
- Trying to include $\varepsilon_3$ for an adiabatic reradiating wall is unnecessary because zero net current passes through $R_{s3}$, so $\varepsilon_3$ cancels out of both $\dot{Q}_{12}$ and $T_3$.

## Appendix A: Formula and Constant Reference Sheet

| Quantity / Law | Equation | Notes |
| :--- | :--- | :--- |
| Wave speed and photon energy | $c = \lambda\nu$, $e = h\nu = hc/\lambda$ | $c_0 = 2.998 \times 10^8\text{ m/s}$, $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$ |
| Stefan-Boltzmann law | $E_b = \sigma T^4$ | $\sigma = 5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$ ($0.1714 \times 10^{-8}\text{ Btu/h}\cdot\text{ft}^2\cdot{}^\circ\text{R}^4$) |
| Planck's distribution law | $E_{b\lambda} = \dfrac{C_1}{\lambda^5[\exp(C_2/\lambda T) - 1]}$ | $C_1 = 3.74177 \times 10^8\text{ W}\cdot\mu\text{m}^4/\text{m}^2$, $C_2 = 1.43878 \times 10^4\ \mu\text{m}\cdot\text{K}$ |
| Wien's displacement law | $(\lambda T)_{\max} = 2897.8\ \mu\text{m}\cdot\text{K}$ | Locates peak of $E_{b\lambda}$ |
| Band emission fraction | $f_{\lambda_1\text{--}\lambda_2} = f_\lambda(\lambda_2 T) - f_\lambda(\lambda_1 T)$ | Tabulated in Section 2 |
| Surface irradiation balance | $\alpha + \rho + \tau = 1$ | Opaque: $\tau = 0 \implies \alpha + \rho = 1$ |
| Kirchhoff's law | $\varepsilon_\lambda = \alpha_\lambda$ (always); $\varepsilon = \alpha$ (gray) | Fails between solar ($\alpha_{\text{sol}}$) and IR ($\varepsilon_{\text{IR}}$) |
| View factor algebra | $A_i F_{ij} = A_j F_{ji}$; $\sum_{j=1}^N F_{ij} = 1$ | $F_{ii} = 0$ (flat/convex); $F_{ii} > 0$ (concave) |
| Hottel's crossed-strings (2-D) | $F_{1\to 2} = \dfrac{\sum L_{\text{crossed}} - \sum L_{\text{uncrossed}}}{2 L_1}$ | Infinitely long constant-cross-section geometries |
| Black enclosure exchange | $\dot{Q}_{ij} = A_i F_{ij}\sigma(T_i^4 - T_j^4)$ | No reflections |
| Radiosity and resistances | $J_i = \varepsilon_i E_{bi} + (1-\varepsilon_i)G_i$; $R_{si} = \dfrac{1-\varepsilon_i}{\varepsilon_i A_i}$; $R_{ij} = \dfrac{1}{A_i F_{ij}}$ | $\dot{Q}_i = (E_{bi} - J_i)/R_{si}$; $\dot{Q}_{ij} = (J_i - J_j)/R_{ij}$ |
| Two-surface gray enclosure | $\dot{Q}_{12} = \dfrac{\sigma(T_1^4 - T_2^4)}{\frac{1-\varepsilon_1}{\varepsilon_1 A_1} + \frac{1}{A_1 F_{12}} + \frac{1-\varepsilon_2}{\varepsilon_2 A_2}}$ | Reduces to parallel plates, cylinders, spheres, small body |
| Parallel radiation shields | $q''_{12,\text{1 shield}} = \dfrac{\sigma(T_1^4 - T_2^4)}{\frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} + \frac{1}{\varepsilon_{3,1}} + \frac{1}{\varepsilon_{3,2}} - 2}$ | Equal $\varepsilon$: $\dot{Q}_N/\dot{Q}_0 = 1/(N+1)$ |
| Linearized radiation coefficient | $h_{\text{rad}} = \varepsilon\sigma(T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})$ | $h_{\text{comb}} = h_{\text{conv}} + h_{\text{rad}}$ when $T_{\text{surr}} = T_\infty$ |
| Thermocouple radiation error | $T_{\text{gas}} = T_{\text{tc}} + \dfrac{\varepsilon\sigma}{h}(T_{\text{tc}}^4 - T_{\text{wall}}^4)$ | Steady-state convection = radiation balance |

## Appendix B: Complete Symbol and Unit Glossary

| Symbol | Quantity | SI Units |
| :---: | :--- | :--- |
| $A_i$ | Surface area of surface $i$ | $\text{m}^2$ |
| $c, c_0$ | Speed of light in medium / in vacuum ($2.998 \times 10^8$) | $\text{m/s}$ |
| $C_1, C_2$ | First and second Planck radiation constants | $\text{W}\cdot\mu\text{m}^4/\text{m}^2$, $\mu\text{m}\cdot\text{K}$ |
| $E, E_b$ | Total emissive power / blackbody emissive power | $\text{W/m}^2$ |
| $E_{b\lambda}$ | Spectral blackbody emissive power | $\text{W/m}^2\cdot\mu\text{m}$ |
| $f_\lambda$ | Blackbody radiation function (fraction in $0\text{--}\lambda$) | dimensionless |
| $F_{ij}$ | View factor (configuration factor) from surface $i$ to $j$ | dimensionless |
| $G_i$ | Irradiation (total incident radiation flux on surface $i$) | $\text{W/m}^2$ |
| $h_{\text{conv}}, h_{\text{rad}}$ | Convection and linearized radiation heat transfer coefficients | $\text{W/m}^2\cdot\text{K}$ |
| $J_i$ | Radiosity (total emitted + reflected flux leaving surface $i$) | $\text{W/m}^2$ |
| $\dot{Q}, q''$ | Heat transfer rate and heat flux ($\dot{Q}/A$) | $\text{W}$, $\text{W/m}^2$ |
| $R_{si}, R_{ij}$ | Radiation surface resistance and space resistance | $\text{m}^{-2}$ |
| $T$ | Absolute temperature | $\text{K}$ |
| $\alpha, \rho, \tau$ | Absorptivity, reflectivity, and transmissivity | dimensionless |
| $\varepsilon, \varepsilon_\lambda$ | Total hemispherical and spectral emissivity | dimensionless |
| $\lambda, \nu$ | Wavelength and frequency | $\mu\text{m}$ (or $\text{m}$), $\text{Hz}$ |
| $\sigma$ | Stefan-Boltzmann constant ($5.67 \times 10^{-8}$) | $\text{W/m}^2\cdot\text{K}^4$ |

## Appendix C: Source Provenance and Reading Map

- **Çengel, *Introduction to Thermodynamics and Heat Transfer*, 2nd ed. (2008), Chapter 15 (pp. 655-714; PDF pp. 661-720):** Primary backbone for Sections 1 through 6; supplies Worked Examples 1 (Ex. 15-1), 2 (Ex. 15-2), 3 (Ex. 15-3), 5 (Ex. 15-4), 6 (Ex. 15-8), 7 (Ex. 15-7), 8 (Ex. 15-9), 9 (Ex. 15-10), and 10 (Ex. 15-12).
- **Holman, *Heat Transfer*, 10th ed. (2009), Chapter 8 (pp. 379-449; PDF pp. 404-474):** Cross-check for English-unit Stefan-Boltzmann constant, Oppenheim network formalism, radiation shields (Worked Example 11, Ex. 8-10), and thermocouple radiation error (§8-12).
- **PIPE Reviewer Day 8: Heat Transfer (slide 9) & existing Heat Transfer course pack (Section 5):** Basis for the Philippine ME board ALCO radiation constant convention flag and Worked Example 12 (ALCO Heat Transfer No. 11, ME Board Oct. 1985).
- **Prerequisite link:** `[[Steady-State Conduction and Thermal Resistance Networks]]` establishes the thermal resistance analogy, $\dot{Q}/q''$ notation, and $h_{\text{rad}}$ boundary linearization extended into multi-surface radiation networks here.

[^1]: Using the exact analytical view factor $F_{12} = 0.19982$ ($F_{13} = 0.80018$) gives $\dot{Q}_{13} = 393.7\text{ kW}$, $\dot{Q}_{12} = -1317.9\text{ kW}$, and $\dot{Q}_1 = -924.2\text{ kW}$, a $0.14\%$ difference from the rounded chart value $0.20$.
