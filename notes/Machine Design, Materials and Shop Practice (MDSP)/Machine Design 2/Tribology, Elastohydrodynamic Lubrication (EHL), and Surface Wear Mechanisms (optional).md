---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Bearings & lubrication"
subtopic:
  - "Tribology, EHL & surface wear"
concepts:
  - real area of contact and asperity yielding
  - Bowden-Tabor adhesive friction model
  - Greenwood-Williamson plasticity index
  - Hertzian line and point contact stress and subsurface shear
  - Barus and Roelands piezoviscosity equations
  - Dowson-Higginson line-contact EHL minimum film thickness
  - Hamrock-Dowson point-contact EHL minimum and central film thickness
  - Petrusevich pressure spike and exit constriction
  - ISO 281 viscosity ratio kappa and life modification factor a_ISO
  - Holm-Archard adhesive wear law and specific wear rate
  - two-body and three-body abrasive wear
  - surface fatigue spalling, micropitting, fretting, and corrosive wear
  - true brinelling vs false brinelling vs electrical fluting
  - PV limit for dry and boundary-lubricated bushings
sources:
  - "Hamrock, Schmid, and Jacobson, Fundamentals of Fluid Film Lubrication (2nd ed., Marcel Dekker, 2004), Ch. 18-22"
  - "Stachowiak and Batchelor, Engineering Tribology (4th ed., Butterworth-Heinemann, 2014), Ch. 7, 10-14"
  - "Budynas and Nisbett, Shigley's Mechanical Engineering Design (11th ed., McGraw-Hill, 2020), Ch. 3 and Ch. 12"
  - "Khurmi and Gupta, A Textbook of Machine Design, Ch. 26-27"
  - "ISO 281:2007, Rolling bearings - Dynamic load ratings and rating life"
status: unread
board-subject: MD
tags:
  - machine-design-2
  - reading-pack
  - tribology
  - ehl
  - wear
  - optional
needs:
  - "[[Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes]]"
  - "[[Sliding Contact Bearings]]"
  - "[[Rolling Contact Bearings]]"
---

# Tribology, Elastohydrodynamic Lubrication (EHL), and Surface Wear Mechanisms (optional)

> [!abstract] Overview
> - **Section 1** explains real surface contact, asperity yielding, the Bowden-Tabor friction law, the Greenwood-Williamson plasticity index, and Hertzian contact stress with subsurface shear depth (Worked Example 1).
> - **Section 2** develops elastohydrodynamic lubrication (EHL), covering Barus piezoviscosity, the Dowson-Higginson line-contact equation, and the Hamrock-Dowson point-contact equations (Worked Examples 2 and 3).
> - **Section 3** links the EHL film-to-roughness ratio $\Lambda$ to the ISO 281 viscosity ratio $\kappa$ and the bearing life modification factor $a_{\text{ISO}}$ (Worked Example 4).
> - **Section 4** covers the primary wear mechanisms (adhesive, abrasive, surface-fatigue, corrosive, and fretting), along with the Holm-Archard wear equation (Worked Example 5).
> - **Section 5** maps visual surface damage diagnostics alongside surface engineering treatments and the $pV$ limit for dry bushings (Worked Example 6).
> - **Section 6** provides six folded self-checks on contact mechanics, EHL, and wear.
> - **Board-Exam Solving Guide** and **Appendices A–C** collect formulas, board traps, and reference sources.

**Sources.** This optional enrichment pack draws on standard tribology and machine-design references: Hamrock, Schmid, and Jacobson, *Fundamentals of Fluid Film Lubrication* (2nd ed., Ch. 18–22); Stachowiak and Batchelor, *Engineering Tribology* (4th ed., Ch. 7, 10–14); Budynas and Nisbett, *Shigley's Mechanical Engineering Design* (11th ed., Ch. 3 and 12); and ISO 281:2007 for rolling-bearing life adjustment.

**How to read this pack.** Sections 1 through 3 extend hydrodynamic bearing theory into concentrated rolling and gear contacts where elastic deformation and pressure-driven viscosity spikes govern survival. Sections 4 and 5 shift from fluid films to solid-state wear laws and diagnostic failure patterns. Worked Examples 1 through 6 carry full unit conversions and Python-checked steps.

**Assumed background.** Lubricant viscosity units ($Z$ vs $\mu$), Saybolt conversions, and the Stribeck $\Lambda$ thresholds come from [[Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes]]. Conformal journal-bearing hydrodynamics and heat balance come from [[Sliding Contact Bearings]]. Rolling-element bearing geometry, basic load ratings ($C$, $C_0$), and Weibull life $L_{10}$ come from [[Rolling Contact Bearings]].

---

## 1. Real surface topography and contact mechanics

Press two ground steel gear teeth or a bearing roller against its raceway under load. Even when both parts feel mirror-smooth to the hand, a high-magnification profilometer reveals a jagged landscape of microscopic peaks (asperities) and valleys. Only the tallest asperities touch at first, so the entire normal force concentrates on a tiny fraction of the nominal area until those peaks yield plastically. Without either a pressurized lubricant film or hardened surface layers, the welded junctions shear apart during sliding and destroy the surface.

### Real area of contact and Bowden-Tabor friction

Because every real engineering surface has micro-roughness, the **real area of contact** $A_r$ is far smaller than the apparent (nominal) geometric contact area $A_n$. When asperity tips deform plastically under a normal load $W$, the local contact pressure equals the indentation hardness $H$ of the softer mating material:

$$A_r = \frac{W}{H}$$

> [!info] Real area of contact ($A_r$)
> **Real area of contact** is the sum of all microscopic asperity contact patches actually carrying the normal load between two bodies.
>
> For metals deforming plastically at asperity tips, $A_r$ depends only on load $W$ and softer-material hardness $H$, and is independent of the apparent area $A_n$.
>
> Formula: $A_r = W / H$
>
> Units: $\text{m}^2$ or $\text{mm}^2$ (with $W$ in $\text{N}$ and $H$ in $\text{Pa}$ or $\text{N/mm}^2$).

In the **Bowden-Tabor model** of dry adhesive friction, sliding must shear those welded asperity junctions. If the shear strength of the interfacial junction is $\tau_i$, the friction force is $F_f = \tau_i A_r$, giving a coefficient of friction *(Stachowiak & Batchelor, Ch. 10, p. 432)*:

$$\mu = \frac{F_f}{W} = \frac{\tau_i A_r}{H A_r} = \frac{\tau_i}{H}$$

This ratio explains Amontons' first two laws of friction: friction force is proportional to normal load and independent of apparent contact area. It also explains why soft, ductile metals like pure copper or aluminum gall severely against themselves ($\tau_i / H$ rises when junctions work-harden and grow), whereas thin soft-metal overlays on hard steel backings (such as babbitt on steel in [[Sliding Contact Bearings]]) keep $\tau_i$ low while the steel substrate supports the load to keep $A_r$ small.

> [!tip] Quick fact
> In clean dry metals, $\tau_i \approx H / 6$ for many materials, giving $\mu \approx 0.17$ before junction growth; contaminated or oxide-coated steel surfaces typically show $\mu \approx 0.15\text{--}0.40$, while vacuum-cleaned metals can weld to $\mu > 1.0$.

### Greenwood-Williamson plasticity index

Not all asperities yield plastically on first touch. Greenwood and Williamson defined a dimensionless **plasticity index** $\psi$ that predicts whether asperity contacts deform elastically (recoverable) or plastically (permanent flattening and wear risk):

$$\psi = \frac{E^*}{H} \sqrt{\frac{\sigma_s}{\beta}}$$

where $E^*$ is the reduced elastic modulus of the pair, $H$ is the softer material's hardness, $\sigma_s$ is the standard deviation of asperity peak heights, and $\beta$ is the mean asperity tip radius. When $\psi < 0.6$, asperities deform purely elastically under almost all practical loads; when $\psi > 1.0$, plastic flow occurs even at light loads.

### Hertzian contact stress and subsurface shear

In non-conformal contacts (ball-on-race, roller-on-race, meshing gear teeth), macroscopic elastic flattening creates a finite contact patch whose width and peak pressure follow **Hertzian contact theory**. Define the **reduced radius of curvature** $R_x$ in the rolling direction and the **reduced elastic modulus** $E^*$ (note that Hamrock's EHL notation uses $E' = 2E^*$):

$$\frac{1}{R_x} = \frac{1}{r_{1x}} + \frac{1}{r_{2x}}, \qquad \frac{1}{E^*} = \frac{1 - \nu_1^2}{E_1} + \frac{1 - \nu_2^2}{E_2}, \qquad E' = 2 E^*$$

Here $r_2$ is positive for a convex counterbody (external contact, such as two meshing gear teeth or a roller on an inner race) and negative for a concave counterbody (internal contact, such as a roller inside an outer raceway).

For **line contact** of two parallel cylinders of length $L$ under normal load $F$, the contact footprint is a narrow rectangle of half-width $b$ and elliptical pressure distribution with peak pressure $p_{\max}$:

$$b = \sqrt{\frac{4 F R_x}{\pi L E^*}} = \sqrt{\frac{8 F R_x}{\pi L E'}}, \qquad p_{\max} = \frac{2 F}{\pi b L} = \sqrt{\frac{F E^*}{\pi L R_x}}$$

For **circular point contact** of two spheres (radius $R_x = R_y = R$), the footprint is a circle of radius $a$ with parabolic-ellipsoidal pressure:

$$a = \left(\frac{3 F R}{4 E^*}\right)^{1/3}, \qquad p_{\max} = \frac{3 F}{2 \pi a^2}$$

Although compressive contact pressure peaks right at the surface ($z = 0$), all three principal stresses at the surface center are compressive, so the **maximum shear stress** $\tau_{\max}$ peaks **below the surface**:

* Line contact ($\nu = 0.30$): $\tau_{\max} \approx 0.300\,p_{\max}$ at depth $z = 0.786\,b$.
* Circular point contact ($\nu = 0.30$): $\tau_{\max} \approx 0.310\,p_{\max}$ at depth $z = 0.48\,a$.

Because rolling elements pass over the raceway millions of times, cyclic subsurface shear initiates microcracks at that $0.5a$ to $0.786b$ depth (typically $50\text{--}200\ \mu\text{m}$ below the surface), which propagate upward to cause spalling. That is why rolling-bearing steels (AISI 52100) are through-hardened or case-hardened deep enough to cover the subsurface $\tau_{\max}$ zone *(Shigley, Ch. 3, p. 122)*.

![[trib-01-hertz-subsurface-stress.webp|480]]
*Figure 1: Hertzian line-contact pressure profile $p(x)$ and subsurface normal and shear stresses vs. normalized depth $z/b$ for $\nu = 0.30$, showing $\tau_{\max} \approx 0.30\,p_{\max}$ at $z = 0.786\,b$.*

> [!example] Worked Example 1: Hertzian line contact stress and subsurface shear depth
> A cylindrical steel roller of diameter $d_1 = 16\ \text{mm}$ and effective length $L = 18\ \text{mm}$ presses against a convex inner raceway of diameter $d_2 = 60\ \text{mm}$ under a radial load $F = 4500\ \text{N}$. Both parts are hardened bearing steel ($E_1 = E_2 = 207\ \text{GPa}$, $\nu_1 = \nu_2 = 0.30$). Find the reduced modulus $E^*$, reduced radius $R_x$, contact half-width $b$, maximum Hertzian pressure $p_{\max}$, and the magnitude and depth of maximum subsurface shear stress $\tau_{\max}$.
>
> **Basis.** Smooth, frictionless elastic Hertzian line contact between two external parallel cylinders.
>
> **Step 1. Compute reduced elastic modulus $E^*$ and reduced radius $R_x$.**
> $$\frac{1}{E^*} = \frac{1 - 0.30^2}{207 \times 10^9\ \text{Pa}} + \frac{1 - 0.30^2}{207 \times 10^9\ \text{Pa}} = \frac{2(0.91)}{207 \times 10^9\ \text{Pa}} \implies E^* = 113.74\ \text{GPa}$$
> $$r_1 = 8\ \text{mm}, \quad r_2 = 30\ \text{mm} \implies R_x = \frac{r_1 r_2}{r_1 + r_2} = \frac{(8\ \text{mm})(30\ \text{mm})}{8\ \text{mm} + 30\ \text{mm}} = 6.316\ \text{mm}$$
>
> **Step 2. Compute contact half-width $b$.**
> $$b = \sqrt{\frac{4 F R_x}{\pi L E^*}} = \sqrt{\frac{4(4500\ \text{N})(6.316 \times 10^{-3}\ \text{m})}{\pi(0.018\ \text{m})(113.74 \times 10^9\ \text{Pa})}} = 1.330 \times 10^{-4}\ \text{m} = 0.1330\ \text{mm}\ (133.0\ \mu\text{m})$$
>
> **Step 3. Compute maximum Hertzian contact pressure $p_{\max}$.**
> $$p_{\max} = \frac{2 F}{\pi b L} = \frac{2(4500\ \text{N})}{\pi(1.330 \times 10^{-4}\ \text{m})(0.018\ \text{m})} = 1.197 \times 10^9\ \text{Pa} = 1197\ \text{MPa}\ (1.197\ \text{GPa})$$
>
> **Step 4. Compute subsurface maximum shear stress and its depth.**
> $$z_{\text{crit}} = 0.786\,b = 0.786(133.0\ \mu\text{m}) = 104.5\ \mu\text{m}$$
> $$\tau_{\max} = 0.30\,p_{\max} = 0.30(1197\ \text{MPa}) = 359.1\ \text{MPa}$$
>
> > [!success] Answer
> > $E^* = 113.7\ \text{GPa}$, $R_x = 6.32\ \text{mm}$, $b = 0.133\ \text{mm}$, $p_{\max} = 1.20\ \text{GPa}$, and $\tau_{\max} = 359\ \text{MPa}$ at $z = 104.5\ \mu\text{m}$ below the surface.

---

## 2. Piezoviscosity and elastohydrodynamic lubrication (EHL)

In a conformal journal bearing ([[Sliding Contact Bearings]]), peak oil pressure rarely exceeds $5\text{--}20\ \text{MPa}$, so the steel journal stays rigid and the oil's viscosity stays nearly constant across the pressure zone. In a rolling-element bearing or gear tooth mesh, however, the contact patch is only fractions of a millimeter wide and pressures reach $1\text{--}3\ \text{GPa}$. Classical rigid-isoviscous hydrodynamic theory predicts a film thickness of only a few nanometers under those loads, far thinner than ground surface roughness.

Two physical effects intervene to save the contact and create **elastohydrodynamic lubrication (EHL)**:
1. **Elastic flattening:** Under GPa pressure, the steel surfaces elastically flatten into a nearly parallel central plateau of width $2b$, which turns a sharp point or line into a miniature thrust pad.
2. **Piezoviscosity:** Squeezing mineral oil to $1\text{--}2\ \text{GPa}$ packs its hydrocarbon molecules tightly together, increasing dynamic viscosity by several orders of magnitude so the oil behaves almost like a glassy solid inside the high-pressure zone and cannot be squeezed out during the millisecond transit time.

### Barus and Roelands pressure-viscosity relations

The **Barus equation** models the exponential rise of dynamic viscosity $\eta$ with gauge pressure $p$:

$$\eta(p) = \eta_0\,e^{\alpha p}$$

where $\eta_0$ is the dynamic viscosity at atmospheric pressure (same quantity as $Z$ or $\mu$ in [[Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes]]) and $\alpha$ is the **pressure-viscosity coefficient** (typically $\alpha \approx 15\text{--}25\ \text{GPa}^{-1}$ for paraffinic/naphthenic mineral oils, and lower around $10\text{--}15\ \text{GPa}^{-1}$ for synthetic PAOs and esters). Because the Barus exponential overpredicts viscosity at extreme pressures above $1\text{ GPa}$, numerical EHL solvers often use the **Roelands equation**, which moderates the slope at high pressure, while keeping $\alpha$ as the standard input in engineering film-thickness correlations *(Hamrock, Schmid & Jacobson, Ch. 18, p. 412)*.

> [!tip] Quick fact
> At $p = 1.5\ \text{GPa}$ with $\alpha = 20\ \text{GPa}^{-1}$, the Barus factor is $e^{\alpha p} = e^{30} \approx 1.07 \times 10^{13}$. Even though real fluids deviate from pure exponential growth at that pressure, the oil in the contact center becomes orders of magnitude stiffer than ambient oil, which is why the film resists squeeze-out.

### Petrusevich pressure spike and exit constriction

In an EHL contact, oil enters the converging inlet wedge, builds pressure via piezoviscosity, and passes across the flattened Hertzian plateau at nearly constant **central film thickness** $h_c$. Because the oil pressure must drop rapidly back to ambient at the outlet while maintaining flow continuity, a sharp **Petrusevich pressure spike** forms just ahead of the exit, accompanied by a localized **exit constriction** where the film reaches its **minimum film thickness** $h_{\min}$ (roughly $70\text{--}80\%$ of $h_c$). For circular and low-ellipticity point contacts, this constriction forms two side lobes as well as an exit ridge.

![[trib-02-ehl-pressure-film.webp|480]]
*Figure 2: EHL pressure distribution showing the inlet hydrodynamic tail and exit Petrusevich spike compared to dry Hertzian pressure, paired with the flattened film plateau ($h_c$) and exit constriction ($h_{\min}$).*

### Dimensionless EHL parameters and film-thickness equations

Hamrock and Dowson grouped the EHL variables into four dimensionless parameters using $E' = 2E^*$ and entrainment speed $u = (u_1 + u_2)/2$:

$$U = \frac{\eta_0 u}{E' R_x} \quad (\text{speed}), \qquad G = \alpha E' \quad (\text{materials}), \qquad W = \frac{F}{E' R_x^2} \quad (\text{point load}), \qquad W_L = \frac{F}{E' L R_x} \quad (\text{line load})$$

For **line contacts** (rollers, spur/helical gear teeth), the Dowson-Higginson (1966) minimum film-thickness formula is:

$$H_{\min} = \frac{h_{\min}}{R_x} = 2.65\,U^{0.70}\,G^{0.54}\,W_L^{-0.13}$$

*(Some references cite the earlier 1961 coefficient $1.6\,G^{0.6}\,U^{0.7}\,W_L^{-0.13}$; the 1966 $2.65$ form is standard in modern Hamrock-Dowson texts.)*

For **elliptical and point contacts** (ball bearings, crowned rollers), define the ellipticity parameter $k = a/b \approx 1.03\,(R_y/R_x)^{0.64}$. The Hamrock-Dowson (1977) equations give both minimum and central film thickness:

$$H_{\min} = \frac{h_{\min}}{R_x} = 3.63\,U^{0.68}\,G^{0.49}\,W^{-0.073}\left(1 - e^{-0.68 k}\right)$$

$$H_c = \frac{h_c}{R_x} = 2.69\,U^{0.67}\,G^{0.53}\,W^{-0.067}\left(1 - 0.61\,e^{-0.73 k}\right)$$

Notice the exponents in both formulas: film thickness scales strongly with speed and viscosity ($U^{0.68}$) and piezoviscosity ($G^{0.49}$), but barely changes with load ($W^{-0.073}$). Doubling the load on a ball bearing cuts the EHL film thickness by only about $5\%$ because the extra load mostly widens the elastic contact area rather than squeezing out the trapped, high-viscosity film *(Hamrock, Schmid & Jacobson, Ch. 21, p. 512)*.

> [!example] Worked Example 2: EHL minimum film thickness and $\Lambda$ ratio in a ball bearing
> A deep-groove ball bearing uses $12.7\ \text{mm}$ steel balls ($r_{bx} = r_{by} = 6.35\ \text{mm}$) running on an inner raceway with circumferential radius $r_{rx} = 22.0\ \text{mm}$ (convex) and transverse groove radius $r_{ry} = -6.604\ \text{mm}$ (concave, $52\%$ conformity). The heaviest-loaded ball carries $F = 800\ \text{N}$ at entrainment speed $u = 5.5\ \text{m/s}$. Operating oil properties are $\eta_0 = 0.030\ \text{Pa}\cdot\text{s}$ and $\alpha = 20\ \text{GPa}^{-1}$. Both parts are steel ($E' = 2E^* = 227.47\ \text{GPa}$), with RMS roughness $R_{q1} = 0.05\ \mu\text{m}$ (ball) and $R_{q2} = 0.12\ \mu\text{m}$ (raceway). Find $h_{\min}$, $h_c$, and the specific film thickness $\Lambda$.
>
> **Basis.** Isothermal, fully flooded Hamrock-Dowson elliptical point-contact EHL.
>
> **Step 1. Compute reduced radii $R_x$, $R_y$, and ellipticity $k$.**
> $$\frac{1}{R_x} = \frac{1}{6.35} + \frac{1}{22.0} \implies R_x = 4.928\ \text{mm} = 4.928 \times 10^{-3}\ \text{m}$$
> $$\frac{1}{R_y} = \frac{1}{6.35} + \frac{1}{-6.604} \implies R_y = 165.10\ \text{mm}$$
> $$k = 1.03\left(\frac{R_y}{R_x}\right)^{0.64} = 1.03\left(\frac{165.10}{4.928}\right)^{0.64} = 9.75$$
>
> **Step 2. Compute dimensionless parameters $U$, $W$, and $G$.**
> $$U = \frac{(0.030\ \text{Pa}\cdot\text{s})(5.5\ \text{m/s})}{(227.47 \times 10^9\ \text{Pa})(4.928 \times 10^{-3}\ \text{m})} = 1.472 \times 10^{-10}$$
> $$W = \frac{800\ \text{N}}{(227.47 \times 10^9\ \text{Pa})(4.928 \times 10^{-3}\ \text{m})^2} = 1.448 \times 10^{-4}$$
> $$G = (20 \times 10^{-9}\ \text{Pa}^{-1})(227.47 \times 10^9\ \text{Pa}) = 4549.5$$
>
> **Step 3. Evaluate $H_{\min}$ and $H_c$, then convert to micrometers.**
> $$H_{\min} = 3.63\,(1.472 \times 10^{-10})^{0.68}\,(4549.5)^{0.49}\,(1.448 \times 10^{-4})^{-0.073}\,(1 - e^{-0.68(9.75)}) = 8.834 \times 10^{-5}$$
> $$h_{\min} = H_{\min} R_x = (8.834 \times 10^{-5})(4.928 \times 10^{-3}\ \text{m}) = 0.435\ \mu\text{m}$$
> $$H_c = 2.69\,(1.472 \times 10^{-10})^{0.67}\,(4549.5)^{0.53}\,(1.448 \times 10^{-4})^{-0.067}\,(1 - 0.61\,e^{-0.73(9.75)}) = 1.092 \times 10^{-4}$$
> $$h_c = H_c R_x = 0.538\ \mu\text{m}$$
>
> **Step 4. Compute composite roughness $R_q$ and $\Lambda$.**
> $$R_q = \sqrt{0.05^2 + 0.12^2} = 0.130\ \mu\text{m}, \qquad \Lambda = \frac{h_{\min}}{R_q} = \frac{0.435\ \mu\text{m}}{0.130\ \mu\text{m}} = 3.35$$
>
> > [!success] Answer
> > $h_{\min} = 0.435\ \mu\text{m}$, $h_c = 0.538\ \mu\text{m}$, and $\Lambda = 3.35$ (full-film EHL separation, since $\Lambda \ge 3$).

> [!example] Worked Example 3: Barus piezoviscosity amplification at peak Hertzian pressure
> Using the oil from Worked Example 2 ($\eta_0 = 0.030\ \text{Pa}\cdot\text{s}$, $\alpha = 20\ \text{GPa}^{-1}$), compute the Barus dynamic viscosity at a Hertzian peak pressure of $p = 1.50\ \text{GPa}$.
>
> **Basis.** Barus isothermal exponential pressure-viscosity relation.
>
> **Step 1. Evaluate the dimensionless exponent $\alpha p$ and viscosity $\eta(p)$.**
> $$\alpha p = (20\ \text{GPa}^{-1})(1.50\ \text{GPa}) = 30.0$$
> $$\eta(p) = \eta_0\,e^{\alpha p} = (0.030\ \text{Pa}\cdot\text{s})\,e^{30.0} = (0.030)(1.069 \times 10^{13}) = 3.21 \times 10^{11}\ \text{Pa}\cdot\text{s}$$
>
> > [!success] Answer
> > $\eta(1.50\ \text{GPa}) = 3.21 \times 10^{11}\ \text{Pa}\cdot\text{s}$ (theoretical Barus limit; real traction fluids cap lower due to shear-thinning and thermal heating).

---

## 3. EHL Film-to-Roughness Ratio ($\Lambda$) and ISO 281 Bearing Life

In [[Rolling Contact Bearings]], basic rating life $L_{10} = (C/W)^k \times 10^6\ \text{rev}$ assumes clean, well-lubricated operation at 90% reliability. In service, however, bearing fatigue life depends heavily on whether the EHL film separates the rolling elements from the raceways ($\Lambda \ge 3$) or lets asperities collide ($\Lambda < 1$).

### Viscosity ratio $\kappa$ and the $a_{\text{ISO}}$ life factor

Because field engineers rarely know the exact pressure-viscosity coefficient $\alpha$ or sub-micrometer roughness $R_q$ for every catalogue bearing, **ISO 281:2007** replaces $\Lambda$ with the **viscosity ratio** $\kappa$:

$$\kappa = \frac{\nu}{\nu_1}$$

where $\nu$ is the actual kinematic viscosity of the lubricant at the bearing operating temperature (in $\text{mm}^2/\text{s} = \text{cSt}$), and $\nu_1$ is the **reference kinematic viscosity** required for adequate EHL separation at mean bearing diameter $d_m = (d + D)/2$ and speed $N$ (rpm). For mineral oils:

$$\nu_1 = 45,000\,N^{-0.83}\,d_m^{-0.5} \quad (N < 1000\ \text{rpm}), \qquad \nu_1 = 4500\,N^{-0.5}\,d_m^{-0.5} \quad (N \ge 1000\ \text{rpm})$$

*(Note: $\kappa \approx 1$ corresponds roughly to $\Lambda \approx 1$, and $\kappa \approx 4$ corresponds to $\Lambda \ge 3$ full-film EHL separation.)*

ISO 281 combines $\kappa$, a **contamination factor** $e_C$ ($0.1$ for severe debris to $0.8\text{--}1.0$ for extreme cleanliness), and the bearing's **fatigue load limit** $C_u / P$ into the **life modification factor** $a_{\text{ISO}}$, giving the modified rating life:

$$L_{na} = a_1\,a_{\text{ISO}}\,L_{10}$$

where $a_1$ is the reliability factor from [[Rolling Contact Bearings]] ($a_1 = 1.0$ for 90% reliability) *(ISO 281:2007, Sec. 5)*.

> [!tip] Quick fact
> When $\kappa < 1$, metal-to-metal asperity contact accelerates surface-initiated micropitting and cuts $a_{\text{ISO}}$ well below $1.0$; raising viscosity toward $\kappa = 2\text{--}4$ in clean oil pushes $a_{\text{ISO}}$ above $1.0$ and can more than double fatigue life. Above $\kappa = 4$, ISO 281 caps calculations at $\kappa = 4$ because excessive viscosity raises churning heat without further film benefit.

![[trib-03-iso281-life-kappa.webp|480]]
*Figure 3: Conceptual variation of ISO 281 life modification factor $a_{\text{ISO}}$ with viscosity ratio $\kappa = \nu/\nu_1$ across three oil cleanliness levels ($e_C$), showing the boundary/mixed threshold at $\kappa = 1$ and the upper cap at $\kappa = 4$.*

### Starvation and thermal EHL losses

The Hamrock-Dowson formulas assume an abundant supply of oil at the inlet (**fully flooded**). If grease channeling, blocked oil jets, or excessive speed prevents oil from refilling the track between roller passes, the contact becomes **starved**, so $h_{\min}$ drops sharply even when bulk viscosity is high. Conversely, over-supplying oil or over-packing grease (beyond $30\text{--}50\%$ free housing space, noted in [[Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes]]) causes churning drag that heats the bearing, drops $\nu$, and lowers $\kappa$.

> [!example] Worked Example 4: ISO 281 viscosity ratio $\kappa$ check for a ball bearing
> A 6308 deep-groove ball bearing ($d = 40\ \text{mm}$, $D = 90\ \text{mm}$) runs at $N = 1800\ \text{rpm}$ and reaches a steady operating temperature of $70^\circ\text{C}$. The selected ISO VG 68 mineral oil has a kinematic viscosity of $\nu = 22.0\ \text{cSt}$ at $70^\circ\text{C}$. Compute the reference viscosity $\nu_1$ and viscosity ratio $\kappa$, and assess the EHL lubrication state.
>
> **Basis.** ISO 281:2007 reference viscosity correlation for $N \ge 1000\ \text{rpm}$.
>
> **Step 1. Compute mean bearing diameter $d_m$.**
> $$d_m = \frac{d + D}{2} = \frac{40 + 90}{2} = 65.0\ \text{mm}$$
>
> **Step 2. Compute required reference viscosity $\nu_1$ at $1800\ \text{rpm}$.**
> $$\nu_1 = 4500\,N^{-0.5}\,d_m^{-0.5} = 4500\,(1800)^{-0.5}\,(65.0)^{-0.5} = \frac{4500}{(42.426)(8.062)} = 13.16\ \text{cSt}$$
>
> **Step 3. Compute viscosity ratio $\kappa$.**
> $$\kappa = \frac{\nu}{\nu_1} = \frac{22.0\ \text{cSt}}{13.16\ \text{cSt}} = 1.67$$
>
> > [!success] Answer
> > $\nu_1 = 13.2\ \text{cSt}$ and $\kappa = 1.67$. Because $1.0 < \kappa < 4.0$, the bearing operates in mixed-to-EHL film conditions; anti-wear (AW) additives and good filtration ($e_C \ge 0.5$) are recommended, or stepping up to ISO VG 100 would push $\kappa$ closer to $2.5$ if temperatures stay low.

---

## 4. Surface wear mechanisms and Archard's wear law

When $\Lambda$ falls below $1$ or abrasive particles bridge the film gap, surfaces lose material by progressive mechanical or chemical removal. **Wear** is a system response governed by load, sliding distance, hardness, and lubrication conditions rather than a single intrinsic material property *(Stachowiak & Batchelor, Ch. 11, p. 485)*.

### The four primary wear mechanisms

1. **Adhesive wear:** Microscopic asperities cold-weld under high local pressure and shear off during sliding, transferring fragments from the softer surface to the harder one or forming loose metallic flakes. Under high speed and failed lubrication, adhesive wear escalates into **scuffing** or **galling** (macroscopic tearing and seizure).
2. **Abrasive wear:** Hard asperities on a rough counterface (**two-body abrasion**, such as a rough shaft scoring a bronze bushing) or hard foreign grit trapped between surfaces (**three-body abrasion**, such as airborne silica dust or wear debris in oil) plow and micro-cut grooves out of the softer material.
3. **Surface fatigue wear:** Repeated cyclic Hertzian contact stresses nucleate cracks near the subsurface $\tau_{\max}$ zone (or at surface dents and micropits), eventually detaching plate-like flakes (**spalling** in rolling bearings, **pitting** on gear pitch lines). Unlike adhesive or abrasive wear, fatigue wear occurs even under full-film EHL ($\Lambda \ge 3$).
4. **Corrosive (tribochemical) wear:** Acids, moisture, or active EP additives react chemically with bare metal to form a soft reaction layer (oxide or sulfide); sliding wipes that layer away, which exposes fresh metal to repeat the cycle. Controlled mild tribochemical wear is how EP additives prevent severe scuffing, whereas uncontrolled acid corrosion destroys surfaces rapidly.

![[trib-04-wear-mechanisms-map.webp|480]]
*Figure 4: Cross-sectional schematics of the four primary surface wear mechanisms: adhesive junction shear, abrasive plowing, subsurface-initiated fatigue spalling, and corrosive film removal.*

### Fretting wear and false brinelling

A specialized fifth mechanism, **fretting**, occurs when two tightly clamped or stationary surfaces (such as a press-fitted bearing ring on a shaft, a keyed hub, or a stationary rolling bearing on a vibrating floor) experience tiny oscillatory micro-slip ($10\text{--}100\ \mu\text{m}$ amplitude). Because the slip amplitude is too small to sweep fresh lubricant in or flush debris out, oxidized iron wear debris ($\alpha\text{-Fe}_2\text{O}_3$, reddish-brown "cocoa" powder) accumulates in the contact and behaves as a three-body abrasive *(Stachowiak & Batchelor, Ch. 14, p. 628)*. In stationary rolling bearings exposed to vibration, fretting carves depressions matching the ball or roller spacing, called **false brinelling**.

### Holm-Archard wear equation

For steady-state adhesive (and, empirically, abrasive) sliding wear, the **Holm-Archard wear law** states that the wear volume $V$ is proportional to normal load $W$ and total sliding distance $s$, and inversely proportional to the indentation hardness $H$ of the softer surface:

$$V = K \frac{W s}{H}$$

where $K$ is the dimensionless **Archard wear coefficient** (representing the probability that an asperity encounter produces a wear particle). Engineers also report the dimensional **specific wear rate** $k_s$:

$$k_s = \frac{V}{W s} = \frac{K}{H} \qquad \left[\frac{\text{mm}^3}{\text{N}\cdot\text{m}}\right]$$

| Wear regime | Typical dimensionless $K$ | Physical meaning |
|---|---|---|
| Full-film HD / EHL ($\Lambda \ge 3$) | $< 10^{-8}$ | Negligible sliding wear; fatigue governs life |
| Well-lubricated boundary ($\text{AW/EP}$) | $10^{-7}\text{ to }10^{-5}$ | Mild steady-state wear; sacrificial additive film |
| Unlubricated mild / oxide wear | $10^{-5}\text{ to }10^{-4}$ | Protective oxide layer forms faster than removal |
| Severe adhesive / dry metal-on-metal | $10^{-3}\text{ to }10^{-2}$ | Bare metallic welding, coarse debris, galling risk |

![[trib-05-archard-wear-regimes.webp|480]]
*Figure 5: Cumulative wear volume $V$ vs. sliding distance $s$, showing the initial running-in transient, the linear steady-state Archard slope ($KWs/H$), and the transition to severe galling.*

> [!example] Worked Example 5: Pin-on-disc Archard wear coefficient $K$ and specific wear rate $k_s$
> In an ASTM G99 pin-on-disc wear test, a stationary brass pin ($H = 950\ \text{MPa}$, density $\rho = 8500\ \text{kg/m}^3$) is pressed under a normal load $W = 50\ \text{N}$ against a rotating steel disc on a wear track diameter $D = 60\ \text{mm}$ at $N = 300\ \text{rpm}$ for $t = 2.0\ \text{hours}$ ($120\ \text{min}$). The measured mass loss of the brass pin is $\Delta m = 0.180\ \text{g}$. Calculate the total sliding distance $s$, wear volume $V$, dimensionless Archard wear coefficient $K$, and specific wear rate $k_s$.
>
> **Basis.** Steady-state Archard wear; uniform wear track diameter $D$.
>
> **Step 1. Compute total sliding distance $s$.**
> $$s = \pi D N t = \pi(0.060\ \text{m})(300\ \text{rev/min})(120\ \text{min}) = 6785.8\ \text{m}$$
>
> **Step 2. Convert mass loss $\Delta m$ to wear volume $V$.**
> $$V = \frac{\Delta m}{\rho} = \frac{0.180 \times 10^{-3}\ \text{kg}}{8500\ \text{kg/m}^3} = 2.118 \times 10^{-8}\ \text{m}^3 = 21.18\ \text{mm}^3$$
>
> **Step 3. Solve for dimensionless wear coefficient $K$ (consistent SI units).**
> $$K = \frac{V H}{W s} = \frac{(2.118 \times 10^{-8}\ \text{m}^3)(950 \times 10^6\ \text{Pa})}{(50\ \text{N})(6785.8\ \text{m})} = 5.93 \times 10^{-5}$$
>
> **Step 4. Compute specific wear rate $k_s$ in $\text{mm}^3/(\text{N}\cdot\text{m})$.**
> $$k_s = \frac{V_{\text{mm}^3}}{W s} = \frac{21.18\ \text{mm}^3}{(50\ \text{N})(6785.8\ \text{m})} = 6.24 \times 10^{-5}\ \frac{\text{mm}^3}{\text{N}\cdot\text{m}}$$
>
> > [!success] Answer
> > $s = 6786\ \text{m}$, $V = 21.18\ \text{mm}^3$, $K = 5.93 \times 10^{-5}$ (typical unlubricated mild wear), and $k_s = 6.24 \times 10^{-5}\ \text{mm}^3/(\text{N}\cdot\text{m})$.

---

## 5. Tribological failure diagnostics and surface engineering

### Field diagnostic taxonomy

When a bearing or gear fails in service, visual inspection of the worn track identifies the root cause and prevents repeat failures:

| Visual symptom | Primary mechanism | Root cause and corrective fix |
|---|---|---|
| Deep, sharp-edged craters with shiny bottom; $L < L_{10}$ | Subsurface fatigue spalling | Overload, misalignment, or $\kappa < 1$; check $C$, alignment, or increase $\nu$. |
| Frosted gray matte band with tiny shallow pits ($\sim 10\ \mu\text{m}$) | Surface-initiated micropitting | Low $\Lambda$ ($< 1.5$) on rough ground gear/roller teeth; superfinish or boost $\nu$. |
| Plastic dents at ball spacing, original grinding marks still intact | **True brinelling** | Static overload or hammer blow on bearing ($W_{0R} > C_0$); improve mounting practice. |
| Worn troughs at ball spacing with reddish-brown oxide debris; grinding marks erased | **False brinelling** (fretting) | External vibration while shaft is stationary; isolate vibration or use stiffer oil/grease bleed. |
| Parallel axial washboard ridges ("corrugation") with melt pits | **Electrical fluting** (EDM arcing) | Stray shaft currents from VFD motors discharging across thin EHL film; install shaft grounding brush or ceramic/insulated bearing. |
| Torn, smeared metal streaks along sliding direction | Adhesive scuffing / galling | Film breakdown + high flash temperature; add EP additives, reduce $pV$, or apply PVD/phosphate coating. |

### Surface engineering for tribological survival

When bulk material upgrades alone cannot stop wear or subsurface fatigue, engineers modify only the outer micrometers of the part:

* **Deep case hardening (carburizing, induction hardening, $0.5\text{--}2.0\ \text{mm}$ case):** Keeps a tough, shock-resistant core while placing hard martensite ($58\text{--}62\ \text{HRC}$) and compressive residual stress across the entire subsurface Hertzian $\tau_{\max}$ zone.
* **Nitriding ($0.1\text{--}0.5\ \text{mm}$ case, $65\text{--}70\ \text{HRC}$):** Low-temperature thermochemical diffusion that minimizes distortion on precision gears and increases resistance to adhesive scuffing and mild abrasion.
* **Superfinishing / isotropic finishing ($R_q < 0.05\ \mu\text{m}$):** Smooths asperity peaks without changing geometry, raising $\Lambda = h_{\min}/R_q$ directly without needing a thicker, higher-drag oil.
* **Thin hard coatings (DLC, TiN, CrN via PVD, $1\text{--}5\ \mu\text{m}$):** Cuts adhesive welding ($\tau_i / H$) and boundary friction in cams, piston pins, and cutting tools; too thin to carry heavy Hertzian subsurface $\tau_{\max}$ on soft substrates, so they must sit on hardened steel.

### Pressure-velocity ($pV$) limit for dry and boundary bushings

For self-lubricating polymer, PTFE-bronze, or oil-impregnated sintered bronze bushings running in boundary or dry contact, wear rate and frictional heat generation scale directly with the product of projected bearing pressure $p = W/(dL)$ and sliding speed $V = \pi d N / 60$:

$$pV = \left(\frac{W}{d L}\right) \left(\frac{\pi d N}{60}\right) = \frac{\pi W N}{60 L}$$

Notice that shaft diameter $d$ cancels out of the $pV$ product: enlarging diameter lowers $p$ but raises $V$ in the exact same proportion. Reducing $pV$ requires increasing bearing length $L$, lowering load $W$, or lowering speed $N$. Keeping $pV \le (pV)_{\max}$ prevents polymer melting and runaway adhesive wear.

> [!tip] Quick fact
> In the $pV$ formula $pV = \pi W N / (60 L)$, increasing shaft diameter $d$ does not lower $pV$ because projected area $dL$ rises linearly with $d$ while surface speed $\pi d N / 60$ also rises linearly with $d$. To lower $pV$ at a given load and rpm, lengthen the bushing $L$.

![[trib-06-pv-limit-envelope.webp|480]]
*Figure 6: Pressure-velocity ($pV$) operating envelope for a dry PTFE-bronze bushing showing the thermal failure limit ($1.8\ \text{MPa}\cdot\text{m/s}$), the conservative design curve ($0.9\ \text{MPa}\cdot\text{m/s}$), and Worked Example 6.*

> [!example] Worked Example 6: Pressure-velocity ($pV$) check for a dry PTFE-bronze bushing
> A dry PTFE-lined bronze sleeve bushing of bore diameter $d = 30\ \text{mm}$ and length $L = 25\ \text{mm}$ supports a radial load $W = 1200\ \text{N}$ at $N = 240\ \text{rpm}$. The manufacturer's maximum continuous rating is $(pV)_{\max} = 1.80\ \text{MPa}\cdot\text{m/s}$, with a recommended design factor of $2.0$ against thermal softening. Compute the operating $p$, $V$, and $pV$, and determine whether the bushing meets both the absolute limit and the recommended design margin.
>
> **Basis.** Steady uniform projected bearing pressure; dry boundary sliding.
>
> **Step 1. Compute projected bearing pressure $p$.**
> $$p = \frac{W}{d L} = \frac{1200\ \text{N}}{(30\ \text{mm})(25\ \text{mm})} = 1.60\ \text{N/mm}^2 = 1.60\ \text{MPa}$$
>
> **Step 2. Compute sliding speed $V$.**
> $$V = \frac{\pi d N}{60} = \frac{\pi(0.030\ \text{m})(240\ \text{rev/min})}{60\ \text{s/min}} = 0.3770\ \text{m/s}$$
>
> **Step 3. Compute $pV$ and compare against limits.**
> $$pV = (1.60\ \text{MPa})(0.3770\ \text{m/s}) = 0.603\ \text{MPa}\cdot\text{m/s}$$
> Recommended limit: $(pV)_{\text{des}} = \frac{1.80}{2.0} = 0.90\ \text{MPa}\cdot\text{m/s}$. Because $0.603 < 0.90 < 1.80\ \text{MPa}\cdot\text{m/s}$, the bushing passes both checks safely.
>
> > [!success] Answer
> > $p = 1.60\ \text{MPa}$, $V = 0.377\ \text{m/s}$, and $pV = 0.603\ \text{MPa}\cdot\text{m/s}$ (passes both the $1.80\ \text{MPa}\cdot\text{m/s}$ ceiling and the $0.90\ \text{MPa}\cdot\text{m/s}$ design limit).

---

## 6. Self-checks

> [!question]- 1. Why does doubling the radial load on a ball bearing barely reduce its EHL minimum film thickness $h_{\min}$, whereas doubling the load on a hydrodynamic journal bearing cuts $h_0$ noticeably?
> > [!success]- Answer
> > In a ball bearing, the Hamrock-Dowson load exponent is $W^{-0.073}$, so doubling load reduces $h_{\min}$ by only $1 - 2^{-0.073} \approx 4.9\%$. Extra load elastically widens the Hertzian footprint rather than squeezing out the piezoviscous oil. In a rigid conformal journal bearing, the geometry cannot flatten further, so extra load increases eccentricity $\varepsilon$ and cuts $h_0$ directly.

> [!question]- 2. Where does the maximum shear stress $\tau_{\max}$ occur in a smooth Hertzian line contact ($\nu = 0.30$), and why does that dictate case-hardening depth?
> > [!success]- Answer
> > $\tau_{\max} \approx 0.30\,p_{\max}$ occurs below the surface at depth $z = 0.786\,b$. If a hard surface coating or thin nitrided layer is shallower than $z = 0.786\,b$ over a soft core, subsurface shear yields the core beneath the hard skin and causes the case to crush and spall ("eggshell" failure).

> [!question]- 3. How can you distinguish true brinelling from false brinelling on a disassembled ball bearing raceway?
> > [!success]- Answer
> > True brinelling is plastic indentation from a static overload or impact ($W_{0R} > C_0$), so the original circumferential grinding marks remain visible inside the dent and there is no oxidation debris. False brinelling is vibration-driven fretting wear while stationary, which erases the grinding marks and leaves reddish-brown iron oxide debris around the trough.

> [!question]- 4. A bushing runs at $pV = 1.4\ \text{MPa}\cdot\text{m/s}$, exceeding a material limit of $1.0\ \text{MPa}\cdot\text{m/s}$ at fixed load $W$ and shaft speed $N$. Will doubling the shaft diameter $d$ solve the problem?
> > [!success]- Answer
> > No. Because $pV = \pi W N / (60 L)$, doubling $d$ halves $p$ and doubles $V$, so $pV$ stays unchanged. You must increase the bushing length $L$ (or switch to a higher-$pV$ material or hydrodynamic oil supply).

> [!question]- 5. In the Archard wear equation $V = KWs/H$, two unlubricated steel pins have identical hardness $H$, load $W$, and sliding distance $s$, yet Pin A has $K = 2 \times 10^{-5}$ and Pin B has $K = 4 \times 10^{-3}$. What changed physically between the two tests?
> > [!success]- Answer
> > Pin A ran in the mild oxidative wear regime where thin surface oxides prevented metallic welding, whereas Pin B crossed into severe adhesive wear / galling where oxide films broke down and bare metal junctions welded and tore.

> [!question]- 6. An oil analysis shows $\kappa = 0.6$ in a gearbox bearing operating at $85^\circ\text{C}$. Name two distinct engineering fixes that raise $\kappa$ toward $2.0$ without changing the bearing size.
> > [!success]- Answer
> > (1) Step up to a higher ISO VG viscosity grade (or higher-VI synthetic oil) so $\nu$ at $85^\circ\text{C}$ increases; or (2) add cooling to lower the operating oil temperature, which increases $\nu$ sharply.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Hertzian Line-Contact Stress and Subsurface Shear
- **Spot it:** Two parallel cylinders, roller-on-race, or gear teeth given $F$, $L$, $r_1$, $r_2$, $E$, $\nu$; asks for $b$, $p_{\max}$, or $\tau_{\max}$ depth.
- **3-Minute Steps:**
  1. Compute $1/E^* = (1-\nu_1^2)/E_1 + (1-\nu_2^2)/E_2$ and $1/R_x = 1/r_1 + 1/r_2$ (use $-r_2$ if concave).
  2. Calculate $b = \sqrt{4 F R_x / (\pi L E^*)}$ and $p_{\max} = 2F / (\pi b L)$.
  3. If asked for subsurface shear: $\tau_{\max} = 0.30\,p_{\max}$ at $z = 0.786\,b$.
- **Traps & conventions:** Do not confuse $E^*$ with Hamrock's $E' = 2E^*$. Check if the counterbody is concave (negative $r_2$).
- **Sanity check:** Steel bearing/gear $p_{\max}$ typically falls in $500\text{--}2500\ \text{MPa}$ ($0.5\text{--}2.5\ \text{GPa}$); $b$ is fractions of a millimeter ($0.05\text{--}0.5\ \text{mm}$).

### Pattern 2: EHL Film Thickness and $\Lambda$ / $\kappa$ Regime Check
- **Spot it:** Given $\eta_0$, $\alpha$, $u$, $F$, $R_x$, $E'$, and roughness $R_{q1}, R_{q2}$ (or $d_m, N, \nu$ for ISO 281).
- **3-Minute Steps:**
  1. Compute $E' = 2E^*$, then $U = \eta_0 u/(E' R_x)$, $G = \alpha E'$, and $W = F/(E' R_x^2)$ (or $W_L = F/(E' L R_x)$).
  2. Plug into Hamrock-Dowson (point) or Dowson-Higginson (line) to get $H_{\min}$, then $h_{\min} = H_{\min} R_x$.
  3. Compute $R_q = \sqrt{R_{q1}^2 + R_{q2}^2}$ and $\Lambda = h_{\min}/R_q$ (or $\kappa = \nu/\nu_1$).
- **Traps & conventions:** $\alpha$ is often given in $\text{GPa}^{-1}$; convert to $\text{Pa}^{-1}$ ($\times 10^{-9}$) before multiplying by $E'$ in $\text{Pa}$.
- **Sanity check:** Typical EHL $h_{\min}$ is $0.1\text{--}1.5\ \mu\text{m}$; $U$ is $10^{-12}\text{--}10^{-9}$, $G$ is $2000\text{--}6000$.

### Pattern 3: Archard Sliding Wear Volume, Coefficient $K$, or Mass Loss
- **Spot it:** Pin-on-disc or sliding block given load $W$, hardness $H$, sliding distance $s$ (or $D, N, t$), and wear volume $V$ or mass loss $\Delta m$.
- **3-Minute Steps:**
  1. Convert $\Delta m$ to volume $V = \Delta m / \rho$ and compute $s = \pi D N t$ (or $V_{\text{slide}} t$).
  2. Convert $H$ from $\text{MPa}$ (or Brinell/Vickers $\text{kgf/mm}^2 \times 9.81\ \text{MPa}$) to $\text{Pa}$ ($\text{N/m}^2$).
  3. Apply $V = K W s / H$ or $k_s = V/(W s)$.
- **Traps & conventions:** Never plug Brinell hardness HB directly into $V = KWs/H$ without converting HB ($\text{kgf/mm}^2$) to $\text{MPa}$ ($\approx 9.81 \times \text{HB}$).
- **Sanity check:** Dimensionless $K$ must lie between $10^{-8}$ and $10^{-2}$; if $K > 1$, check unit conversion between $\text{mm}^3$ and $\text{m}^3$ or $\text{MPa}$ and $\text{Pa}$.

### Pattern 4: Dry / Boundary Bushing $pV$ Check
- **Spot it:** Sleeve bushing given $W$, $d$, $L$, $N$, and $(pV)_{\max}$.
- **3-Minute Steps:**
  1. $p = W/(dL)$ in $\text{MPa}$ ($\text{N/mm}^2$) and $V = \pi d N / 60$ in $\text{m/s}$ ($d$ in $\text{m}$).
  2. Multiply $pV$ and compare to $(pV)_{\max}$ (and any safety factor).
- **Traps & conventions:** Keep $d$ in $\text{mm}$ for $p$ in $\text{MPa}$ and $d$ in $\text{m}$ for $V$ in $\text{m/s}$, or use $pV = \pi W N / (60 L)$ directly ($W$ in $\text{N}$, $L$ in $\text{m}$ gives $\text{Pa}\cdot\text{m/s}$; divide by $10^6$ for $\text{MPa}\cdot\text{m/s}$).
- **Sanity check:** Typical dry polymer/PTFE $pV$ limits range from $0.3$ to $2.0\ \text{MPa}\cdot\text{m/s}$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units & notes |
|---|---|---|
| Real contact area | $A_r = W / H$ | $W$ in $\text{N}$, $H$ in $\text{Pa}$ ($\text{N/m}^2$) |
| Bowden-Tabor friction | $\mu = \tau_i / H$ | Dimensionless; $\tau_i$ junction shear strength |
| Plasticity index | $\psi = (E^*/H)\sqrt{\sigma_s / \beta}$ | Elastic $< 0.6$; plastic $> 1.0$ |
| Reduced modulus | $\dfrac{1}{E^*} = \dfrac{1-\nu_1^2}{E_1} + \dfrac{1-\nu_2^2}{E_2}$; $E' = 2E^*$ | $E^*$ Hertz/Johnson; $E'$ Hamrock-Dowson |
| Reduced radius | $\dfrac{1}{R_x} = \dfrac{1}{r_{1x}} + \dfrac{1}{r_{2x}}$ | Negative $r_2$ for concave surface |
| Line contact half-width & peak pressure | $b = \sqrt{\dfrac{4 F R_x}{\pi L E^*}}$, $p_{\max} = \dfrac{2 F}{\pi b L}$ | $\tau_{\max} \approx 0.30\,p_{\max}$ at $z = 0.786\,b$ ($\nu = 0.3$) |
| Sphere contact radius & peak pressure | $a = \left(\dfrac{3 F R}{4 E^*}\right)^{1/3}$, $p_{\max} = \dfrac{3 F}{2\pi a^2}$ | $\tau_{\max} \approx 0.31\,p_{\max}$ at $z = 0.48\,a$ ($\nu = 0.3$) |
| Barus piezoviscosity | $\eta(p) = \eta_0\,e^{\alpha p}$ | $\alpha$ in $\text{Pa}^{-1}$ ($\approx 15\text{--}25\ \text{GPa}^{-1}$ mineral) |
| Dimensionless EHL groups | $U = \dfrac{\eta_0 u}{E' R_x}$, $G = \alpha E'$, $W = \dfrac{F}{E' R_x^2}$, $W_L = \dfrac{F}{E' L R_x}$ | $u = (u_1 + u_2)/2$ entrainment speed |
| Dowson-Higginson line EHL | $H_{\min} = \dfrac{h_{\min}}{R_x} = 2.65\,U^{0.70}\,G^{0.54}\,W_L^{-0.13}$ | Rollers, spur/helical gear teeth |
| Hamrock-Dowson point EHL | $H_{\min} = 3.63\,U^{0.68}\,G^{0.49}\,W^{-0.073}(1 - e^{-0.68 k})$ | $k \approx 1.03\,(R_y/R_x)^{0.64}$ |
| Hamrock-Dowson central film | $H_c = 2.69\,U^{0.67}\,G^{0.53}\,W^{-0.067}(1 - 0.61\,e^{-0.73 k})$ | $h_c = H_c R_x$ |
| Specific film thickness | $\Lambda = \dfrac{h_{\min}}{\sqrt{R_{q1}^2 + R_{q2}^2}}$ | $< 1$ boundary, $1\text{--}3$ mixed, $\ge 3$ full-film |
| ISO 281 viscosity ratio | $\kappa = \nu / \nu_1$; $L_{na} = a_1\,a_{\text{ISO}}\,L_{10}$ | $\kappa$ capped at $4.0$ in ISO 281 |
| Holm-Archard wear law | $V = K \dfrac{W s}{H}$, $k_s = \dfrac{V}{W s} = \dfrac{K}{H}$ | $V$ volume, $s$ sliding distance |
| Bushing $pV$ factor | $pV = \dfrac{W}{d L}\dfrac{\pi d N}{60} = \dfrac{\pi W N}{60 L}$ | Independent of diameter $d$ |

---

## Appendix B. Board traps

1. **$E^*$ vs. $E'$ factor of 2:** Hertzian texts (Johnson, Shigley) define $1/E^* = (1-\nu_1^2)/E_1 + (1-\nu_2^2)/E_2$, whereas Hamrock-Dowson EHL texts define $2/E' = (1-\nu_1^2)/E_1 + (1-\nu_2^2)/E_2$, so $E' = 2E^*$. Using $E^*$ inside Hamrock-Dowson's $U, G, W$ equations shifts $h_{\min}$ by about $2^{0.26} \approx 20\%$.
2. **Concave raceway sign error:** For a ball or roller inside an outer raceway (or internal gear), the outer raceway radius $r_2$ is concave and must enter $1/R = 1/r_1 + 1/r_2$ as a **negative** number. Treating it as positive underestimates $R_x$ and overpredicts contact stress.
3. **Peak pressure at surface vs. peak shear subsurface:** Maximum compressive pressure $p_{\max}$ occurs at the surface ($z = 0$), but maximum shear stress $\tau_{\max}$ peaks below the surface ($z = 0.786\,b$ for line contact, $0.48\,a$ for point contact).
4. **Hardness units in Archard's equation:** Brinell (HB) and Vickers (HV) numbers are in $\text{kgf/mm}^2$. Multiply by $9.807$ to get $\text{MPa}$ ($9.807 \times 10^6\ \text{Pa}$) before computing dimensionless $K = VH/(Ws)$.
5. **Mass loss vs. volume loss:** Archard's law outputs **volume** $V$, not mass $\Delta m$. Always divide measured mass loss by material density ($V = \Delta m / \rho$) first.
6. **Diameter cancellation in $pV$:** Doubling shaft diameter $d$ at fixed load $W$ and rpm $N$ does **not** reduce $pV$; it cuts $p$ by half and doubles $V$.
7. **False brinelling vs. true brinelling:** True brinelling leaves original machining marks intact at the bottom of the dent (impact overload); false brinelling erases machining marks and produces iron-oxide debris (stationary vibration fretting).
8. **Load insensitivity in EHL:** Doubling load on a rolling bearing cuts $h_{\min}$ by less than $5\%$ ($W^{-0.073}$), whereas cutting viscosity or speed by half cuts $h_{\min}$ by nearly $38\%$ ($U^{0.68}$).
9. **$\alpha$ unit slip:** Always convert $\alpha$ from $\text{GPa}^{-1}$ to $\text{Pa}^{-1}$ ($\times 10^{-9}$) so $G = \alpha E'$ is dimensionless (typically $2000\text{--}6000$).
10. **Electrical fluting vs. mechanical fatigue:** Washboard ridges across the entire raceway circumference with dark cratered pits indicate VFD shaft-current arcing, rather than insufficient oil viscosity.

---

## Appendix C. Source index

### Authoritative references
| Reference | Scope used in this pack |
|---|---|
| Hamrock, Schmid, & Jacobson, *Fundamentals of Fluid Film Lubrication* (2nd ed., 2004), Ch. 18–22 | Hertzian contact, Barus piezoviscosity, Dowson-Higginson line EHL, Hamrock-Dowson point EHL |
| Stachowiak & Batchelor, *Engineering Tribology* (4th ed., 2014), Ch. 7, 10–14 | Real area of contact, Greenwood-Williamson plasticity index, wear mechanisms, Holm-Archard law |
| Budynas & Nisbett, *Shigley's Mechanical Engineering Design* (11th ed., 2020), Ch. 3 & 12 | Hertzian line/point contact stresses and subsurface shear depth |
| ISO 281:2007, *Rolling bearings - Dynamic load ratings and rating life* | Viscosity ratio $\kappa$, reference viscosity $\nu_1$, contamination factor $e_C$, and $a_{\text{ISO}}$ |
| ASTM G99 / Stachowiak Ch. 11 | Pin-on-disc wear testing and $pV$ limit engineering |

### Embedded figures (`.webp` in `Images/`)
| Figure | Filename | Description |
|---|---|---|
| Figure 1 | `trib-01-hertz-subsurface-stress.webp` | Hertzian line-contact pressure $p(x)$ and subsurface stress profiles ($\sigma_z, \sigma_x, \tau_{\max}$) vs. $z/b$ |
| Figure 2 | `trib-02-ehl-pressure-film.webp` | EHL pressure profile with Petrusevich exit spike and flattened film profile ($h_c$, $h_{\min}$) |
| Figure 3 | `trib-03-iso281-life-kappa.webp` | ISO 281 life modification factor $a_{\text{ISO}}$ vs. viscosity ratio $\kappa$ across cleanliness levels |
| Figure 4 | `trib-04-wear-mechanisms-map.webp` | Cross-sectional schematics of adhesive, abrasive, surface-fatigue, and corrosive wear |
| Figure 5 | `trib-05-archard-wear-regimes.webp` | Cumulative wear volume vs. sliding distance showing running-in, Archard linear wear, and galling |
| Figure 6 | `trib-06-pv-limit-envelope.webp` | $pV$ operating envelope for dry PTFE-bronze bushings with Worked Example 6 plotted |
