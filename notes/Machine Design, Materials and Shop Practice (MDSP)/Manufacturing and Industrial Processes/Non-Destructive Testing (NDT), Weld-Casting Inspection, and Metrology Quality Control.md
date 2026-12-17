---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control"
subtopic:
  - "NDT Principles, Discontinuities, and Qualification Codes"
  - "Surface and Near-Surface NDT (VT, PT, MT, ET)"
  - "Volumetric NDT (RT, UT) and Proof-Leak Testing"
  - "Weld and Casting Inspection Practice"
  - "Metrology Quality Control, Gage R&R, and Acceptance Sampling"
concepts:
  - indication, discontinuity, flaw, and defect under acceptance codes
  - ASNT SNT-TC-1A Levels I, II, and III; ASME Sec. V, ASME Sec. VIII, AWS D1.1
  - visual testing (VT) illumination and weld profile gauges
  - liquid penetrant testing (PT) capillary action and six-step sequence
  - magnetic particle testing (MT) flux leakage, circular vs. longitudinal magnetization, AC vs. DC
  - eddy current testing (ET) standard depth of penetration (skin depth) and lift-off
  - radiographic testing (RT) exponential attenuation, HVL, geometric unsharpness, IQI, and inverse-square safety
  - ultrasonic testing (UT) acoustic impedance, reflection coefficient, couplant, straight-beam depth, and angle-beam skip distance
  - acoustic emission (AE) and hydrostatic proof testing
  - weld and casting defect inspection selection and coarse-grain UT attenuation
  - coordinate measuring machines (CMM), 10:1 gagemaker's rule, and Measurement System Analysis (Gage R&R)
  - lot-by-lot acceptance sampling, Operating Characteristic (OC) curves, AQL, LTPD, producer's risk, consumer's risk, and AOQL
sources:
  - "Groover, Fundamentals of Modern Manufacturing, Ch. 10, 29, 36 (cited by chapter)"
  - "Kalpakjian & Schmid, Manufacturing Engineering and Technology, Ch. 10, 30, 36 (cited by chapter)"
  - "DeGarmo, Black & Kohser, Materials and Processes in Manufacturing, inspection and NDT chapters (cited by chapter)"
  - "Montgomery, Introduction to Statistical Quality Control, Ch. 8, 15, 16 (cited by chapter)"
  - "ASME Boiler and Pressure Vessel Code, Section V (Nondestructive Examination) and Section VIII Div. 1"
  - "AWS Welding Handbook and AWS D1.1 (Structural Welding Code - Steel)"
  - "ASNT SNT-TC-1A (Personnel Qualification and Certification in Nondestructive Testing)"
  - "AIAG Measurement Systems Analysis (MSA) Reference Manual, 4th ed."
status: unread
board-subject: MD
tags:
  - manufacturing-processes
  - ndt
  - weld-inspection
  - casting-inspection
  - metrology-qc
  - gage-rr
  - acceptance-sampling
  - reading-pack
needs:
  - "[[Advanced Joining and Welding Processes]]"
  - "[[Metal Casting Processes]]"
  - "[[Measuring tools & metrology]]"
---

# Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control

> [!abstract] Overview
> - **Section 1** separates indications, discontinuities, and code-rejectable defects, contrasts NDT against destructive and compositional testing, and maps the ASNT/ASME/AWS qualification framework (Figure 1).
> - **Section 2** develops the physical mechanics of surface and near-surface NDT: Visual Testing (VT), Liquid Penetrant Testing (PT), Magnetic Particle Testing (MT) magnetization direction rules, and Eddy Current Testing (ET) skin depth (Worked Example 1, Figure 2).
> - **Section 3** covers volumetric NDT and proof testing: Radiographic Testing (RT) attenuation, geometric unsharpness, IQI sensitivity, and radiation safety (Worked Example 2); Ultrasonic Testing (UT) acoustic impedance, couplant necessity, straight-beam depth, and angle-beam skip geometry (Worked Example 3, Figure 3); plus Acoustic Emission (AE) and hydrostatic leak testing.
> - **Section 4** bridges weld and casting metallurgy to inspection practice, defect severity rules, coarse-grain casting limitations, and multi-method NDT selection (Worked Example 4, Figure 4).
> - **Section 5** connects shop metrology to quality control: CMMs, the 10:1 gagemaker's rule, Gage R&R variance decomposition (Worked Example 5), and lot-by-lot acceptance sampling with OC and AOQ curves (Worked Example 6, Figure 5).
> - **Section 6** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Process inspection and NDT fundamentals follow Mikell P. Groover, *Fundamentals of Modern Manufacturing* (Ch. 10, 29, 36), cited as *(Groover Ch. n)*; Serope Kalpakjian and Steven R. Schmid, *Manufacturing Engineering and Technology* (Ch. 10, 30, 36), cited as *(Kalpakjian & Schmid Ch. n)*; and E. Paul DeGarmo, J. T. Black, and Ronald A. Kohser, *Materials and Processes in Manufacturing* (inspection and NDT chapters), cited as *(DeGarmo)*. Measurement system analysis and acceptance sampling follow Douglas C. Montgomery, *Introduction to Statistical Quality Control* (Ch. 8, 15, 16), cited as *(Montgomery Ch. n)*, and the *AIAG Measurement Systems Analysis (MSA) Reference Manual* (4th ed.), cited as *(AIAG MSA)*. Code thresholds follow *ASME Boiler and Pressure Vessel Code Section V and Section VIII Div. 1*, *AWS D1.1 / AWS Welding Handbook*, and *ASNT SNT-TC-1A*.

**How to read this pack.** Sections 1 and 4 establish terminology, code frameworks, and method-selection rules heavily tested in board multiple-choice items. Sections 2, 3, and 5 pair physical mechanisms with quantitative calculations (eddy current skin depth, radiographic attenuation and unsharpness, inverse-square radiation distance, ultrasonic impedance reflection and angle-beam skip distance, Gage R&R percentages, and binomial OC/AOQ curves). Work through the six examples with a calculator; the Solving Guide condenses every calculation into calculator-ready steps.

**Assumed background.** Weld joint geometry, HAZ cracking, and the introductory six-method NDT table from [[Advanced Joining and Welding Processes]]; casting solidification shrinkage, foundry defects, and spectrometer melt testing from [[Metal Casting Processes]]; accuracy, repeatability, limit gauges, Taylor's principle, and surface roughness from [[Measuring tools & metrology]]; Shewhart control charts and process capability ($C_p, C_{pk}$) from [[Surface Engineering, Automation, and Quality Systems]]; weld stress sizing from [[Welded Joints]]; and course placement in [[Manufacturing and Industrial Processes Overview|Manufacturing and Industrial Processes]].

---

## 1. Inspection philosophy, discontinuity versus defect, and qualification codes

A welded steam drum or a cast pump housing leaves the shop looking solid on the outside. Beneath the painted shell, a 2 mm lack-of-fusion ribbon along the bevel or a buried shrinkage cavity at a thick flange junction can propagate under cyclic pressure until the vessel ruptures. Testing every finished part to destruction would verify strength while leaving zero parts to ship. **Non-Destructive Testing (NDT)**, also called **Non-Destructive Examination (NDE)** in ASME codes, interrogates a component with light, capillary dye, magnetic fields, eddy currents, sound waves, or ionizing radiation so that conforming parts enter service intact *(Groover Ch. 36; ASME Sec. V)*.

### 1.1 Indication, discontinuity, flaw, and defect

Engineering codes never use the words *indication*, *discontinuity*, and *defect* as synonyms. Every metal part contains microscopic voids, inclusions, or grain-boundary irregularities; rejecting every discontinuity would scrap every casting and weld ever made. An inspector follows a strict three-step evaluation sequence *(AWS Welding Handbook; ASME Sec. V)*:

> [!info] Indication, discontinuity, and defect
> - An **indication** is any response or visual mark produced by an NDT method (a dye bleed-out, a cluster of iron particles, a dark spot on film, or an echo spike on a UT screen). Indications are classified as **false** (improper cleaning or surface artifact), **non-relevant** (caused by intentional geometry such as a keyway, fillet, or metallurgical boundary), or **relevant** (caused by a real material discontinuity).
> - A **discontinuity** is an interruption in the physical structure or configuration of a part (a pore, slag pocket, undercut, or crack).
> - A **defect** is a discontinuity whose size, shape, orientation, or location exceeds the **acceptance criteria** of the governing code or drawing; the part is rejected unless it is repaired and re-inspected.
>
> *(AWS Welding Handbook; ASME Sec. V; DeGarmo)*

> [!tip] Quick fact
> - Every **defect** is a **discontinuity**, but not every discontinuity is a defect: the governing code acceptance criteria draw the line.
> - **Chemical analysis** (such as an optical emission **spectrometer** on a cast steel sample, covered in [[Metal Casting Processes]]) is **compositional testing rather than NDT**.
> - **Destructive testing** (tensile, guided bend, Charpy impact, macro-etch) qualifies procedures and welders on test coupons; **NDT** verifies production parts without impairing serviceability.

### 1.2 Personnel qualification and governing standards

Because an ultrasonic echo or radiographic film requires skilled interpretation, NDT reliability depends as much on operator qualification as on instrument calibration. Under **ASNT SNT-TC-1A** (the American Society for Nondestructive Testing recommended practice adopted across power plants, refineries, and fabrication shops), personnel are certified in each specific method at three levels *(ASNT SNT-TC-1A)*:

| Certification Level | Operational Authority | Typical Role on Shop Floor |
|---|---|---|
| **Level I** | Performs specific calibrations, tests, and recordings under written instructions | Runs routine scans under Level II or III supervision; cannot independently accept/reject parts |
| **Level II** | Sets up and calibrates equipment, interprets and evaluates indications against codes, signs inspection reports | Primary production inspector who accepts or rejects welds and castings |
| **Level III** | Establishes techniques, writes and approves NDT procedures, interprets codes, trains and examines Level I/II staff | Chief NDT engineer responsible for program compliance |

Method procedures and acceptance rules come from paired standards: **ASME Boiler and Pressure Vessel Code (BPVC) Section V** defines *how* to perform each NDT method (equipment, calibration, sensitivity), while construction codes such as **ASME Section VIII** (pressure vessels), **ASME B31.3** (process piping), **AWS D1.1** (structural steel welding), and **API 1104** (cross-country pipelines) define *what* discontinuity sizes are acceptable *(ASME Sec. V; AWS D1.1)*.

![[ndt-01-discontinuity-vs-defect-method-map.webp|540]]
*Figure 1. Cross-section of a butt weld showing surface-breaking, near-surface, internal planar, and internal volumetric discontinuities mapped to the interrogation depth of VT, PT, MT, ET, UT, and RT.*

---

## 2. Surface and near-surface NDT methods (VT, PT, MT, ET)

Cracks caused by bending, torsion, and fatigue almost always initiate at a free surface where tensile stress peaks. Surface NDT methods screen the outer skin rapidly and cheaply before expensive volumetric scans are scheduled.

### 2.1 Visual Testing (VT)

**Visual Testing (VT)** is the oldest, fastest, and lowest-cost NDT method, and codes require it before any other test because gross surface defects (undercut, overlap, crater cracks, incomplete fill, arc strikes) can be rejected immediately *(AWS Welding Handbook; ASME Sec. V)*.

- **Direct VT** requires eye access within $600\text{ mm}$ ($24\text{ in.}$) of the surface at an angle not less than $30^\circ$, with a minimum surface illumination of **$1000\text{ lx}$ ($100\text{ fc}$)** per ASME Section V Article 9.
- **Remote VT** uses rigid **borescopes**, flexible fiber-optic **fiberscopes**, or miniature camera **videoscopes** to inspect boiler tubes, turbine blades, and internal casting passages without disassembly.
- **Weld profile gauges** (fillet weld gauge, bridge cam gauge, Hi-Lo internal alignment gauge) quantify throat thickness, leg length, reinforcement height, root gap, and undercut depth directly on the joint.

### 2.2 Liquid Penetrant Testing (PT)

**Liquid Penetrant Testing (PT)** amplifies hairline surface-breaking cracks that are invisible to the naked eye. A low-viscosity, high-wetting liquid dye is drawn into open surface flaws by **capillary action** against gravity *(Groover Ch. 36; ASME Sec. V Art. 6)*. The capillary driving pressure in a tight crack of effective radius $r$ depends on surface tension $\gamma$ and contact angle $\theta$:

$$\Delta P = \frac{2\gamma \cos\theta}{r}$$

Because wetting requires $\theta < 90^\circ$ ($\cos\theta > 0$), any grease, oil, paint, weld slag, or scale inside the crack blocks capillary entry and causes a missed defect. Therefore, PT strictly follows **six sequential steps** *(ASME Sec. V Art. 6; Kalpakjian & Schmid Ch. 36)*:

1. **Surface pre-cleaning and drying:** Remove oil, scale, rust, and moisture with solvent or vapor degreasing; avoid wire-brushing soft aluminum or grit-blasting that can smear metal shut over fine cracks.
2. **Penetrant application and dwell time:** Spray, brush, or dip the dye onto the part and hold for the specified **dwell time** (typically $5\text{ to }30\text{ min}$) so capillary forces fill tight cracks.
3. **Excess surface penetrant removal:** Wipe or rinse away excess dye from the sound surface without washing dye out of the flaws (never spray solvent directly onto the part; wipe with a solvent-dampened lint-free cloth).
4. **Developer application:** Apply a thin, uniform coat of absorbent white powder (dry, wet aqueous, or non-aqueous spray). The developer pulls trapped penetrant back out onto the surface (**reverse capillary bleed-out**) and provides high visual contrast.
5. **Inspection and evaluation:** Examine under white light ($\ge 1000\text{ lx}$) for **visible dye** (red on white) or under **ultraviolet (UV-A, $365\text{ nm}$)** black light in a darkened booth for **fluorescent dye** (bright yellow-green glow, highest sensitivity).
6. **Post-cleaning:** Remove residual developer and penetrant to prevent corrosion or interference with subsequent welding or painting.

> [!tip] Quick fact
> - **PT works on any non-porous material** (aluminum, titanium, copper, **304/316 austenitic stainless steel**, carbon steel, ceramics, plastics).
> - **PT detects ONLY discontinuities open to the surface**; it cannot detect buried subsurface flaws and fails on porous materials (such as unsealed powder-metallurgy compacts or rough unmachined sand-cast skins) because background porosity traps dye everywhere.

### 2.3 Magnetic Particle Testing (MT)

When a **ferromagnetic** part (carbon steel, low-alloy steel, ferritic/martensitic stainless steel, cast iron) is magnetized, magnetic flux lines travel smoothly through the high-permeability metal ($\mu_r \gg 1$). If the flux encounters a surface or shallow subsurface discontinuity ($\le 3\text{ mm}$ deep) that cuts across the field, the air or slag inside the flaw has $\mu_r \approx 1$. Flux cannot easily cross the high-reluctance gap, so it arches out into the air above the part as a **magnetic flux leakage field** and forms local North and South poles along the crack edges. Fine ferromagnetic iron particles (dry powder or wet suspension, visible or fluorescent) dusted or flowed over the surface cluster tightly at the leakage field and mark the flaw outline *(DeGarmo; ASME Sec. V Art. 7)*.

**The orientation rule (most-tested MT principle).** Flux leakage is strongest when the discontinuity lies **perpendicular ($90^\circ$)** to the magnetic flux lines, remains detectable down to about $45^\circ$, and drops to **zero** when a crack runs **parallel** to the flux lines (Figure 2a). Because real welds and shafts can crack in any direction, complete MT requires **two perpendicular magnetizations**:

- **Circular magnetization** (passing high current directly through the part via **head shot** clamping, local **prods**, or a **central conductor** bar threaded through hollow rings/pipes): generates concentric circular flux lines around the current path (right-hand rule), which cross and detect **longitudinal** discontinuities parallel to the current axis.
- **Longitudinal magnetization** (placing the part inside an energizing **coil** or bridging it with an electromagnetic **yoke**): drives flux along the part axis, which crosses and detects **transverse** discontinuities perpendicular to the axis.

**Magnetizing current choice.** **Alternating current (AC)** concentrates near the surface due to the electromagnetic **skin effect**, giving maximum sensitivity to fine surface fatigue cracks while offering the easiest demagnetization. **Half-wave rectified DC (HWDC)** and **full-wave rectified DC (FWDC)** penetrate deeper into the metal, enabling detection of **subsurface** inclusions and cracks up to roughly $3\text{ mm}$ below the surface *(ASME Sec. V Art. 7)*. Parts that will undergo subsequent machining, arc welding (where residual magnetism causes **arc blow**, see [[Advanced Joining and Welding Processes]]), or bearing service must be **demagnetized** after MT by passing them through a decaying AC field.

> [!tip] Quick fact
> - **MT works ONLY on ferromagnetic materials.** It **cannot** inspect aluminum, copper, brass, titanium, or **304/316 austenitic stainless steel** (FCC austenite is non-ferromagnetic).
> - **Circular magnetization** detects **longitudinal** flaws; **longitudinal magnetization** (coil/yoke) detects **transverse** flaws. Always magnetize in two perpendicular directions.

### 2.4 Eddy Current Testing (ET)

**Eddy Current Testing (ET)** uses a probe coil driven by alternating current ($f = 100\text{ Hz}$ to several $\text{MHz}$) to induce circulating **eddy currents** inside an **electrically conductive** test piece via Faraday's law of induction. Those eddy currents create a secondary magnetic field that opposes the primary coil field (Lenz's law). Any surface or near-surface crack, wall thinning, alloy mix-up, heat-treatment change, or non-conductive coating alters the eddy current path and shifts the probe coil's electrical **impedance** ($Z = R + j X_L$), displayed as a trajectory on an impedance-plane screen *(Groover Ch. 36; ASME Sec. V Art. 8)*.

Because eddy currents self-shield the interior of the conductor, their density decays exponentially with depth $z$ below the surface: $J(z) = J_0 e^{-z/\delta}$. The depth at which current density drops to $1/e \approx 36.8\%$ of its surface value defines the **standard depth of penetration (skin depth)** $\delta$:

> [!info] Standard depth of penetration (Eddy current skin depth)
> **Standard depth of penetration** $\delta$ is the depth below the surface of a conductor where induced eddy current density falls to $36.8\%$ ($1/e$) of its surface amplitude. Raising excitation frequency $f$, electrical conductivity $\sigma$, or relative magnetic permeability $\mu_r$ pushes eddy currents closer to the surface.
>
> Formula: $\delta = \frac{1}{\sqrt{\pi f \mu_0 \mu_r \sigma}} \approx \frac{503}{\sqrt{f \mu_r \sigma}}$ (with $\delta$ in $\text{mm}$, $f$ in $\text{Hz}$, $\sigma$ in $\text{S/m}$)
>
> Units: $\text{m}$ or $\text{mm}$ (where $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$)
>
> *(ASME Sec. V Art. 8; Groover Ch. 36)*

In practical inspection, high frequencies isolate tiny surface cracks and thin coatings, while low frequencies push deeper to detect subsurface corrosion or back-wall thinning in heat-exchanger tubes. **Lift-off** (the air gap between the probe face and the metal surface) strongly shifts probe impedance, which is an interference during crack testing but becomes a direct non-contact gauge for measuring **paint or anodized coating thickness** on conductive substrates *(Kalpakjian & Schmid Ch. 36)*.

![[ndt-02-surface-ndt-physics-mt-et.webp|560]]
*Figure 2. (a) Magnetic Particle Testing flux-to-crack orientation rules for circular versus longitudinal magnetization; (b) Eddy Current standard depth of penetration $\delta$ versus frequency for 304 stainless steel, 6061-T6 aluminum, and AISI 1020 carbon steel, showing Worked Example 1 operating points.*

> [!example] Worked Example 1. Eddy current skin depth and frequency selection (Board-Format Problem)
> An inspector uses Eddy Current Testing (ET) at $f = 10\text{ kHz}$ on two components: (a) a 6061-T6 aluminum aircraft skin ($\sigma = 2.50 \times 10^7\ \text{S/m}$, $\mu_r = 1.0$) and (b) an AISI 1020 carbon steel plate ($\sigma = 6.0 \times 10^6\ \text{S/m}$, $\mu_r = 150$). Compute the standard depth of penetration $\delta$ in each material. (c) What excitation frequency is required to obtain $\delta = 2.0\text{ mm}$ in the aluminum plate?
>
> **Basis:** Standard plane-wave skin-depth relation with $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$ ($1\ \text{H/m} = 1\ \Omega\cdot\text{s/m}$).
>
> **Step 1. Skin depth in 6061-T6 aluminum at $10\text{ kHz}$**
> $$\delta_{\text{Al}} = \frac{1}{\sqrt{\pi f \mu_0 \mu_r \sigma}}$$
> $$\delta_{\text{Al}} = \frac{1}{\sqrt{\pi (10 \times 10^3\ \text{s}^{-1})(4\pi \times 10^{-7}\ \text{H/m})(1.0)(2.50 \times 10^7\ \text{S/m})}}$$
> $$\delta_{\text{Al}} = \frac{1}{\sqrt{9.8696 \times 10^5\ \text{m}^{-2}}} = 1.0066 \times 10^{-3}\ \text{m} = 1.01\text{ mm}$$
>
> **Step 2. Skin depth in AISI 1020 carbon steel at $10\text{ kHz}$**
> $$\delta_{\text{steel}} = \frac{1}{\sqrt{\pi (10 \times 10^3\ \text{s}^{-1})(4\pi \times 10^{-7}\ \text{H/m})(150)(6.0 \times 10^6\ \text{S/m})}}$$
> $$\delta_{\text{steel}} = \frac{1}{\sqrt{3.5531 \times 10^7\ \text{m}^{-2}}} = 1.6776 \times 10^{-4}\ \text{m} = 0.168\text{ mm}$$
>
> *Physical insight:* Even though carbon steel is four times less conductive than aluminum, its high magnetic permeability ($\mu_r = 150$) shrinks the penetration depth by a factor of $6.0$. That is why conventional ET is largely confined to the immediate surface skin on ferromagnetic steels unless magnetic saturation is applied.
>
> **Step 3. Frequency for $\delta = 2.0\text{ mm}$ in 6061-T6 aluminum**
> $$f = \frac{1}{\pi \mu_0 \mu_r \sigma \delta^2}$$
> $$f = \frac{1}{\pi (4\pi \times 10^{-7}\ \text{H/m})(1.0)(2.50 \times 10^7\ \text{S/m})(2.0 \times 10^{-3}\ \text{m})^2}$$
> $$f = \frac{1}{3.9478 \times 10^{-4}\ \text{s}} = 2533\text{ Hz} \approx 2.53\text{ kHz}$$
>
> > [!success] Answer
> > (a) $\delta_{\text{Al}} = \mathbf{1.01\text{ mm}}$; (b) $\delta_{\text{steel}} = \mathbf{0.168\text{ mm}}$; (c) $f = \mathbf{2.53\text{ kHz}}$ (halving frequency does not double depth; doubling depth requires cutting frequency by $4\times$).

---

## 3. Volumetric NDT methods (RT and UT) and proof-leak testing

Surface tests cannot see a buried slag stringer, a centerline shrinkage pipe, or lack of root fusion inside a 40 mm boiler seam. Inspecting the full interior volume requires **Radiographic Testing (RT)** or **Ultrasonic Testing (UT)**.

### 3.1 Radiographic Testing (RT)

**Radiographic Testing (RT)** passes short-wavelength electromagnetic radiation (X-rays or gamma rays) through a weld or casting onto a radiographic film or digital flat-panel detector placed on the opposite face *(Groover Ch. 36; ASME Sec. V Art. 2)*. As photons traverse thickness $x$ of a uniform material with linear attenuation coefficient $\mu$, beam intensity decays exponentially according to the **Beer-Lambert attenuation law**:

$$I = I_0 e^{-\mu x}$$

Thickness attenuation is commonly expressed in terms of the **Half-Value Layer (HVL)**, the thickness of absorber that cuts beam intensity exactly in half ($I / I_0 = 0.5$):

$$\text{HVL} = \frac{\ln 2}{\mu} \approx \frac{0.693}{\mu}, \qquad \frac{I}{I_0} = \left(\frac{1}{2}\right)^{x / \text{HVL}}$$

**Film density contrast (how to read a radiograph).** When radiation passes through a gas pore, shrinkage void, or low-density slag pocket, less metal absorbs the beam, so **more radiation** reaches the film and produces a **darker** spot on the developed radiograph (Figure 3a). Conversely, a high-density inclusion (such as a **tungsten inclusion** from a dipped GTAW electrode) or thick weld reinforcement absorbs more radiation and appears as a **brighter (lighter)** spot on the film *(AWS Welding Handbook)*.

**X-ray tubes versus gamma-ray isotopes.** Industrial radiography chooses between two radiation sources based on portability and wall thickness *(Kalpakjian & Schmid Ch. 36; ASME Sec. V Art. 2)*:

| Feature | X-Ray Tube (Electrical) | Gamma-Ray Source (Radioisotope) |
|---|---|---|
| **Energy generation** | High-voltage electron beam striking tungsten anode (Bremsstrahlung) | Continuous nuclear decay: **Iridium-192** ($t_{1/2} = 74\text{ d}$, steel $10\text{–}75\text{ mm}$), **Cobalt-60** ($t_{1/2} = 5.27\text{ yr}$, steel $50\text{–}200\text{ mm}$) |
| **Power & portability** | Needs external high-voltage power; best for shop bays | Self-powered compact exposure camera; ideal for field pipelines and vessels |
| **Control & safety** | Adjustable kV/mA for high contrast; **turns completely off** when power is cut | Fixed photon energy; **cannot be turned off** (must retract into depleted-uranium shield) |

**Geometric unsharpness and Image Quality Indicators (IQIs).** Because a real source has a finite focal spot width $F$, edges of an internal flaw cast a blurred penumbra onto the film called **geometric unsharpness $U_g$**:

$$U_g = \frac{F \cdot t}{d_0}$$

where $F$ is the source focal spot size, $t$ is the distance from the source-side of the object to the film (approximately specimen thickness when the film sits tight against the back face), and $d_0$ is the distance from the source to the source-side of the object ($d_0 = \text{SFD} - t$). ASME Section V Article 2 limits $U_g$ to **$\le 0.51\text{ mm}$ ($0.020\text{ in.}$)** for material thickness under $50\text{ mm}$ ($2\text{ in.}$). To verify radiographic contrast and resolution on every exposure, a small reference plaque or wire set called an **Image Quality Indicator (IQI)** or **penetrameter** (of radiographically similar alloy) is placed on the source side. The classic ASME **`2-2T`** quality level means the plaque thickness is **$2\%$ of weld thickness** and the **$2T$-diameter hole** (twice the plaque thickness) must be clearly visible on the finished film *(ASME Sec. V Art. 2)*.

**Radiation protection (ALARA: Time, Distance, Shielding).** Radiation exposure is minimized by reducing exposure **time**, maximizing **distance** via the **inverse-square law**, and interposing dense **shielding** (lead, concrete, or steel):

$$I_1 d_1^2 = I_2 d_2^2$$

> [!tip] Quick fact
> - On a developed radiograph, **porosity and slag** appear **darker** (less metal absorbs photons); **tungsten inclusions** and excess reinforcement appear **brighter** (higher density absorbs more photons).
> - **RT requires two-sided access** (source on one side, film/detector on the other) and radiation exclusion zones; it detects **volumetric flaws** best and can miss tight **planar cracks** oriented perpendicular to the radiation beam.

> [!example] Worked Example 2. Radiographic attenuation, unsharpness, and safe exclusion distance (Board-Format Problem)
> A field crew radiographs a $t = 38.1\text{ mm}$ ($1.50\text{ in.}$) thick carbon-steel pressure-vessel butt weld using an **Iridium-192** source ($\text{HVL}_{\text{steel}} = 12.7\text{ mm}$, focal spot $F = 2.5\text{ mm}$) placed at a source-to-film distance $\text{SFD} = 750\text{ mm}$ with the film tight against the back wall. The unshielded dose rate at $d_1 = 1.0\text{ m}$ is $I_1 = 160\text{ mSv/h}$.
> (a) Compute the linear attenuation coefficient $\mu$ and the fraction of incident radiation transmitted through the weld.
> (b) Compute the geometric unsharpness $U_g$ and check compliance with the ASME Section V limit ($U_g \le 0.51\text{ mm}$ for $t < 50\text{ mm}$).
> (c) Find the minimum unshielded barricade radius $d_2$ to keep the boundary dose rate at or below $I_2 = 0.02\text{ mSv/h}$ ($20\ \mu\text{Sv/h}$).
>
> **Basis:** Beer-Lambert narrow-beam attenuation; ASME Sec. V Art. 2 geometric unsharpness; point-source inverse-square law.
>
> **Step 1. Linear attenuation coefficient and transmission fraction**
> $$\mu = \frac{\ln 2}{\text{HVL}} = \frac{0.69315}{12.7\text{ mm}} = 0.05458\text{ mm}^{-1}$$
> $$n_{\text{HVL}} = \frac{t}{\text{HVL}} = \frac{38.1\text{ mm}}{12.7\text{ mm}} = 3.00\text{ HVLs}$$
> $$\frac{I}{I_0} = e^{-\mu t} = \left(\frac{1}{2}\right)^{3.00} = 0.1250 = 12.50\%$$
>
> **Step 2. Geometric unsharpness $U_g$**
> $$d_0 = \text{SFD} - t = 750\text{ mm} - 38.1\text{ mm} = 711.9\text{ mm}$$
> $$U_g = \frac{F \cdot t}{d_0} = \frac{(2.5\text{ mm})(38.1\text{ mm})}{711.9\text{ mm}} = 0.134\text{ mm}$$
> Since $0.134\text{ mm} \le 0.51\text{ mm}$, the setup **passes** the ASME Section V sharpness requirement.
>
> **Step 3. Safe exclusion barrier radius**
> $$I_1 d_1^2 = I_2 d_2^2 \implies d_2 = d_1 \sqrt{\frac{I_1}{I_2}}$$
> $$d_2 = (1.0\text{ m}) \sqrt{\frac{160\text{ mSv/h}}{0.02\text{ mSv/h}}} = (1.0\text{ m})\sqrt{8000} = 89.44\text{ m}$$
>
> > [!success] Answer
> > (a) $\mu = \mathbf{0.0546\text{ mm}^{-1}}$, transmitted fraction $= \mathbf{12.50\%}$; (b) $U_g = \mathbf{0.134\text{ mm}}$ (**PASS** $\le 0.51\text{ mm}$); (c) barricade radius $d_2 = \mathbf{89.4\text{ m}}$.

### 3.2 Ultrasonic Testing (UT)

**Ultrasonic Testing (UT)** fires short bursts of high-frequency mechanical sound waves ($0.5\text{ to }10\text{ MHz}$) from a **piezoelectric transducer** (which converts electrical voltage pulses into mechanical vibrations and echoes back into voltage) into the test part *(Groover Ch. 36; ASME Sec. V Art. 4)*. Unlike radiography, UT requires **access to only one side**, carries zero radiation hazard, excels at detecting tight **internal planar cracks and lack of fusion**, and directly measures **flaw depth**.

**Acoustic impedance and why a liquid couplant is mandatory.** Every medium resists acoustic wave motion according to its **specific acoustic impedance**:

$$Z = \rho c$$

where $\rho$ is density ($\text{kg/m}^3$) and $c$ is sound velocity ($\text{m/s}$), giving $Z$ in $\text{Rayl}$ ($\text{kg}/(\text{m}^2\cdot\text{s})$) or $\text{MRayl}$ ($10^6\ \text{Rayl}$). When a normal-incidence sound wave hits the boundary between Medium 1 and Medium 2, the fraction of acoustic intensity reflected ($R$) and transmitted ($T$) is:

$$R = \left(\frac{Z_2 - Z_1}{Z_2 + Z_1}\right)^2, \qquad T = 1 - R$$

Because air has $Z_{\text{air}} \approx 0.00041\text{ MRayl}$ while carbon steel has $Z_{\text{steel}} \approx 46.3\text{ MRayl}$, a microscopic dry air gap between the probe and the steel reflects **$99.996\%$** of the sound energy back before it ever enters the plate! Applying a thin film of liquid **couplant** (water, oil, glycerin, or cellulose gel, $Z \approx 1.5\text{ MRayl}$) replaces the air gap and raises energy transmission by over three orders of magnitude. For the exact same physical reason, an internal air-filled crack inside steel reflects nearly $100\%$ of the beam back to the transducer and sends back a crisp flaw echo.

**Straight-beam versus angle-beam inspection.**
- **Straight-beam (normal incidence, longitudinal wave, $c_L \approx 5900\text{ m/s}$ in carbon steel):** Sends sound straight down to the back wall. Ideal for plate lamination checks, wall-thickness gauging (corrosion monitoring), and forging inspection. Because the pulse travels down to the reflector and back up, the round-trip time of flight $t$ gives the reflector depth:

$$d = \frac{c \cdot t}{2}$$

- **Angle-beam (shear/transverse wave, $c_S \approx 3230\text{ m/s}$ in carbon steel):** Butt welds have a rough raised weld crown that prevents placing a straight-beam probe directly on top, and lack-of-fusion flaws lie along angled bevel walls. Mounting the crystal on an acrylic wedge refracts the beam into the steel at a standard angle ($\theta = 45^\circ, 60^\circ, \text{or } 70^\circ$) via **Snell's law**:

$$\frac{\sin\theta_1}{c_1} = \frac{\sin\theta_2}{c_2}$$

In a plate of thickness $T$, the shear wave bounces off the bottom wall and returns to the top surface along a **V-path** (Figure 3b):
  - **Half-skip distance (1st leg):** $S_{1/2} = T \tan\theta$, with 1st-leg sound path $P_1 = T / \cos\theta$.
  - **Full-skip distance (full V-path):** $S = 2 T \tan\theta$, with full-skip sound path $P_{\text{full}} = 2 T / \cos\theta$.
  - For an indication at measured sound path $P$: horizontal surface distance from the probe index point is $x = P \sin\theta$. Depth from the top surface is $d = P \cos\theta$ on the **1st leg** ($P \le T/\cos\theta$), and $d = 2T - P\cos\theta$ on the **2nd leg** ($T/\cos\theta < P \le 2T/\cos\theta$).

**Data display modes.** An **A-scan** plots echo amplitude versus time/distance (standard flaw-detector trace); a **B-scan** stacks A-scans along a line to show a cross-sectional depth profile; a **C-scan** maps echo amplitude in a top-down plan view (widely used for composite laminates and corrosion mapping). Modern **Phased Array UT (PAUT)** fires arrays of 16 to 128 miniature elements with electronically timed delays to steer and focus beams across multiple angles simultaneously, while **Time-of-Flight Diffraction (TOFD)** uses weak diffracted signals from crack tips for highly accurate crack-height sizing *(ASME Sec. V Art. 4)*.

![[ndt-03-rt-ut-volumetric-geometry.webp|580]]
*Figure 3. (a) Radiographic attenuation, focal-spot unsharpness $U_g = F t / d_0$, and film density contrast for porosity versus tungsten inclusions; (b) Ultrasonic $60^\circ$ angle-beam V-path geometry on a $25\text{ mm}$ butt weld from Worked Example 3.*

> [!example] Worked Example 3. Ultrasonic acoustic impedance, straight-beam depth, and angle-beam skip geometry (Board-Format Problem)
> (a) Carbon steel has $\rho = 7850\text{ kg/m}^3$ and longitudinal wave speed $c_L = 5900\text{ m/s}$. Compare the normal-incidence acoustic intensity reflection $R$ and transmission $T$ at a steel-air interface ($\rho_{\text{air}} = 1.2\text{ kg/m}^3$, $c_{\text{air}} = 343\text{ m/s}$) against a steel-water couplant interface ($\rho_w = 1000\text{ kg/m}^3$, $c_w = 1480\text{ m/s}$).
> (b) In a straight-beam pulse-echo scan of a carbon-steel plate, a flaw echo arrives at $t_{\text{flaw}} = 10.5\ \mu\text{s}$ and the back-wall echo arrives at $t_{\text{bw}} = 17.0\ \mu\text{s}$. Find the flaw depth and plate thickness.
> (c) A $60^\circ$ shear-wave angle-beam probe inspects a $T = 25.0\text{ mm}$ butt weld. Compute the half-skip distance, full-skip distance, and 1st-leg sound path. If an indication appears at sound path $P = 64.0\text{ mm}$, find its surface distance $x$ and depth $d$ below the top surface.
>
> **Basis:** Normal-incidence acoustic impedance $Z = \rho c$; carbon steel $c_L = 5900\text{ m/s}$; geometric V-path trigonometry.
>
> **Step 1. Acoustic impedances and steel-air versus steel-water transmission**
> $$Z_{\text{steel}} = (7850\text{ kg/m}^3)(5900\text{ m/s}) = 4.6315 \times 10^7\ \text{Rayl} = 46.32\text{ MRayl}$$
> $$Z_{\text{air}} = (1.2\text{ kg/m}^3)(343\text{ m/s}) = 411.6\text{ Rayl} = 0.000412\text{ MRayl}$$
> $$Z_{\text{water}} = (1000\text{ kg/m}^3)(1480\text{ m/s}) = 1.480 \times 10^6\ \text{Rayl} = 1.480\text{ MRayl}$$
> $$R_{\text{steel-air}} = \left(\frac{46.315 - 0.000412}{46.315 + 0.000412}\right)^2 = 0.999964 = 99.9964\% \implies T_{\text{steel-air}} = 0.0036\%$$
> $$R_{\text{steel-water}} = \left(\frac{46.315 - 1.480}{46.315 + 1.480}\right)^2 = 0.8800 = 88.00\% \implies T_{\text{steel-water}} = 12.00\%$$
>
> **Step 2. Straight-beam flaw depth and plate thickness**
> $$d_{\text{flaw}} = \frac{c_L t_{\text{flaw}}}{2} = \frac{(5900\text{ m/s})(10.5 \times 10^{-6}\ \text{s})}{2} = 0.030975\text{ m} = 30.98\text{ mm}$$
> $$T_{\text{plate}} = \frac{c_L t_{\text{bw}}}{2} = \frac{(5900\text{ m/s})(17.0 \times 10^{-6}\ \text{s})}{2} = 0.05015\text{ m} = 50.15\text{ mm}$$
>
> **Step 3. $60^\circ$ angle-beam skip distances and 2nd-leg flaw location**
> $$S_{1/2} = T \tan 60^\circ = (25.0\text{ mm})(1.7321) = 43.30\text{ mm}$$
> $$S_{\text{full}} = 2 T \tan 60^\circ = 2(25.0\text{ mm})(1.7321) = 86.60\text{ mm}$$
> $$P_1 = \frac{T}{\cos 60^\circ} = \frac{25.0\text{ mm}}{0.500} = 50.00\text{ mm}, \qquad P_{\text{full}} = 2 P_1 = 100.0\text{ mm}$$
> Because $50.0\text{ mm} < P = 64.0\text{ mm} < 100.0\text{ mm}$, the flaw lies on the **2nd leg** (after bouncing off the back wall):
> $$x = P \sin 60^\circ = (64.0\text{ mm})(0.8660) = 55.43\text{ mm}$$
> $$d = 2T - P\cos 60^\circ = 2(25.0\text{ mm}) - (64.0\text{ mm})(0.500) = 50.0\text{ mm} - 32.0\text{ mm} = 18.00\text{ mm}$$
>
> > [!success] Answer
> > (a) Steel-air $T = \mathbf{0.0036\%}$ vs. steel-water $T = \mathbf{12.00\%}$ (over $3300\times$ higher energy transmission with couplant); (b) $d_{\text{flaw}} = \mathbf{30.98\text{ mm}}$, $T_{\text{plate}} = \mathbf{50.15\text{ mm}}$; (c) $S_{1/2} = \mathbf{43.30\text{ mm}}$, $S_{\text{full}} = \mathbf{86.60\text{ mm}}$, $P_1 = \mathbf{50.0\text{ mm}}$; flaw on 2nd leg at $x = \mathbf{55.43\text{ mm}}$, $d = \mathbf{18.00\text{ mm}}$ below top surface.

### 3.3 Acoustic Emission (AE) and proof/leak testing

- **Acoustic Emission (AE)** is a **passive** NDT method: piezoelectric sensors bonded to a pressure vessel, storage tank, or composite structure listen for transient high-frequency elastic stress waves emitted when a **crack actively grows**, fibers break, or corrosion spalls under load. Unlike UT, AE detects only *growing (active)* flaws and monitors an entire vessel simultaneously during a proof test *(ASME Sec. V Art. 12)*.
- **Hydrostatic and pneumatic proof/leak testing:** Newly fabricated pressure vessels undergo a **hydrostatic proof test** filled with incompressible water (typically at **$1.3 \times \text{MAWP}$** under modern ASME Section VIII Div. 1, or $1.5 \times \text{MAWP}$ in older editions and piping codes) to verify structural integrity and check for through-wall weeping. Pneumatic testing with compressed gas stores massive explosive expansion energy and is permitted only when water cannot be tolerated, with strict NDT pre-screening. For vacuum chambers and refrigerant coils, **bubble leak testing** (soap solution) and **helium mass-spectrometer leak testing** detect microscopic through-wall pinholes *(ASME Sec. V Art. 10; ASME Sec. VIII)*.

---

## 4. Weld and casting inspection practice, defect signatures, and code acceptance

[[Advanced Joining and Welding Processes]] catalogued the seven primary weld defects and [[Metal Casting Processes]] catalogued the nine foundry defects. In practice, quality control does not wait until fabrication finishes; it pairs process-stage checks with targeted NDT matched to the alloy, grain structure, and expected flaw geometry.

### 4.1 Three-stage weld inspection and planar versus volumetric severity

Under **AWS D1.1** and **ASME Section VIII**, weld quality control operates across three gates *(AWS D1.1; AWS Welding Handbook)*:

1. **Before welding:** Verify base-metal mill test reports (MTRs), qualified Welding Procedure Specification (WPS) and welder certificates, joint bevel angle and root gap (Hi-Lo gauge), electrode baking/low-hydrogen oven storage (`E7018`), and preheat temperature (tempilstiks or infrared pyrometer).
2. **During welding:** Check polarity (DCEP/DCEN), amperage, voltage, travel speed (heat input), interpass temperature, shielding gas flow rate, and inter-pass slag removal.
3. **After welding:** Perform $100\%$ VT first, followed by surface NDT (MT on carbon steel, PT on non-magnetic alloys) and volumetric NDT (RT and/or UT). For high-strength steels susceptible to delayed **hydrogen-induced cold cracking (HIC)** (see [[Advanced Joining and Welding Processes]]), codes mandate a **24 to 48 hour waiting period** after cooling before final MT/UT inspection.

**Why planar defects carry stricter rejection rules than volumetric voids.** Fracture mechanics governs code acceptance criteria. Rounded gas **porosity** or isolated globular **slag** produces a moderate stress concentration factor ($K_t \approx 2\text{ to }3$), so codes often tolerate small isolated pores below specified diameter and spacing thresholds. By contrast, sharp **planar discontinuities** (cracks, **incomplete fusion**, **incomplete joint penetration**) act as atomically sharp notches where local stress intensity $K_I = Y \sigma \sqrt{\pi a}$ drives rapid brittle fracture or fatigue growth. Consequently, **AWS D1.1 and ASME Section VIII reject all cracks, incomplete fusion, and incomplete penetration regardless of length** in full-penetration pressure-retaining or cyclically loaded welds *(AWS D1.1; ASME Sec. VIII)*.

| Weld / Casting Discontinuity | Geometry Type | Best NDT Method(s) | Key Inspection Signature |
|---|---|---|---|
| **Surface crack / toe crack / undercut** | Surface planar | VT, MT (ferro), PT (non-ferro) | Sharp linear bleed-out (PT) or tight iron-powder line (MT) |
| **Hydrogen cold crack (HAZ)** | Surface or buried planar | MT (after 24–48 h delay), Angle-beam UT | Delayed linear HAZ indication; inspect after cool-down hold |
| **Incomplete fusion (LOF) / incomplete penetration** | Internal planar | **Angle-beam UT** (primary); RT (if aligned with beam) | High-amplitude sharp A-scan echo on bevel/root leg; RT straight dark line at root |
| **Porosity / gas blowholes** | Internal volumetric | **RT** (primary); UT (secondary) | Smooth round **dark** spots on radiograph (isolated or clustered) |
| **Slag inclusion** | Internal volumetric | **RT** (primary); UT | Elongated irregular **dark** patches along weld pass boundaries |
| **Tungsten inclusion (GTAW)** | Internal dense volumetric | **RT** (primary) | Distinct **bright (white)** irregular spots on radiograph |
| **Casting shrinkage cavity / hot tear** | Internal void / surface tear | **RT** (internal shrinkage); **PT/MT** (surface hot tear) | Branching jagged **dark** sponge/dendritic pattern on RT film |

### 4.2 Casting inspection and the coarse-grain UT limitation

Castings present two inspection challenges that wrought steel plates do not *(Kalpakjian & Schmid Ch. 10; DeGarmo)*:

1. **Coarse-grain acoustic scattering:** Sand castings in **gray cast iron** (filled with graphite flakes) and **austenitic stainless steel** (large columnar dendritic grains) severely scatter and attenuate $2\text{–}5\text{ MHz}$ ultrasonic waves so background "grass" noise hides small flaw echoes. For complex sand castings, **Radiographic Testing (RT)** is usually preferred over UT for internal shrinkage cavities and blowholes, while lower-frequency UT ($0.5\text{–}2.25\text{ MHz}$) is reserved for simpler, finer-grained steel and ductile-iron castings.
2. **Rough as-cast surfaces:** Unmachined sand-cast skins trap liquid penetrant in surface sand roughness and causes heavy false background glow during PT. Castings inspected by PT or UT often require local grinding, blasting (followed by acid etching to reopen smeared cracks), or machining of critical bosses first.
3. **Melt verification versus final NDT:** As noted in [[Metal Casting Processes]], foundry quality control pairs **optical emission spectroscopy (OES)** on chilled melt coupons (verifying carbon, silicon, and alloy chemistry) and tensile/hardness test bars poured from the same ladle with post-shakeout NDT (VT, PT/MT on fillets and hot spots, RT on critical pressure walls, and hydrostatic proof testing on valve bodies and pump casings).

![[ndt-04-weld-casting-ndt-decision-matrix.webp|580]]
*Figure 4. NDT method selection matrix comparing VT, PT, MT, ET, UT, and RT across ferromagnetic and non-ferromagnetic alloys, discontinuity depth, planar versus volumetric geometry, and coarse-grained sand castings.*

> [!example] Worked Example 4. Multi-stage NDT inspection plan selection (Board-Format Problem)
> Specify the proper non-destructive inspection sequence (surface method + volumetric method + special precautions) for two industrial components:
> (a) A $45\text{ mm}$ thick **SA-516 Gr. 70 carbon-steel** boiler steam drum full-penetration longitudinal butt weld, where the primary concern is buried lack of fusion along the bevel and delayed HAZ cold cracking.
> (b) A **CF8M (cast 316L austenitic stainless steel)** centrifugal pump casing with thick flange-to-volute junctions, where the primary concerns are surface hot tears and internal centerline shrinkage porosity.
>
> **Basis:** Material ferromagnetism, grain structure, discontinuity geometry, and ASME Section V/VIII practice.
>
> **Part (a): SA-516 Gr. 70 Carbon-Steel Butt Weld ($T = 45\text{ mm}$)**
> 1. **100% Visual Testing (VT):** Check bead profile, undercut, and reinforcement under $\ge 1000\text{ lx}$ illumination before further NDT.
> 2. **Surface / Near-Surface NDT (Magnetic Particle Testing, MT):** Carbon steel is ferromagnetic, so MT (using an AC/DC yoke in two perpendicular orientations) rapidly detects surface and shallow subsurface toe/HAZ cracks. Wait **24 to 48 hours** after weld cooling (or post-weld heat treatment) before final MT to catch delayed hydrogen-induced cold cracking.
> 3. **Volumetric NDT (Angle-Beam Ultrasonic Testing, UT) (paired with RT if code requires):** Angle-beam UT ($45^\circ/60^\circ$ shear waves) is superior for detecting tight **planar lack of fusion** along the bevel and gives exact through-thickness depth from one side. (RT can complement UT to verify volumetric porosity and slag.)
>
> **Part (b): Cast 316L (CF8M) Austenitic Stainless Steel Pump Casing**
> 1. **100% Visual Testing (VT):** Inspect fillets, risers, and machined flange faces for gross cold shuts, sand wash, and surface tears.
> 2. **Surface NDT (Liquid Penetrant Testing, PT):** **MT is excluded** because austenitic stainless steel is **non-ferromagnetic**. Use fluorescent or visible **PT** (with halogen- and sulfur-free nuclear-grade consumables to avoid chloride stress-corrosion cracking) on dressed fillets and hot-spot junctions to detect surface-breaking hot tears.
> 3. **Volumetric NDT (Radiographic Testing, RT) + Hydrostatic Proof Test:** **Conventional UT is poorly suited** because coarse austenitic cast grains scatter ultrasonic waves. Use **RT** ($\text{Ir-192}$ or X-ray) on critical flange/volute hot spots to detect internal **volumetric shrinkage cavities and gas blowholes**, followed by a **hydrostatic proof test** to verify pressure-boundary leaktightness.
>
> > [!success] Answer
> > (a) **VT $\rightarrow$ MT (two perpendicular directions, after 24–48 h HIC hold) $\rightarrow$ Angle-beam UT** (optionally paired with RT); (b) **VT $\rightarrow$ PT (MT fails on non-magnetic 316L) $\rightarrow$ RT (UT scattered by coarse cast grains) + Hydrostatic proof test**.

---

## 5. Metrology quality control, Measurement System Analysis (MSA), and acceptance sampling

Even a crack-free weld or sound casting fails assembly if its bore diameters, bolt-circle positions, or flange flatness drift outside drawing tolerances. [[Measuring tools & metrology]] established individual shop instruments (Verniers, micrometers, sine bars, limit gauges, surface profilometers), and [[Surface Engineering, Automation, and Quality Systems]] developed Statistical Process Control ($\bar{X}, R, p, c$ charts and $C_p, C_{pk}$). This section bridges the two: ensuring the **measurement system itself** is trustworthy and managing **lot-level inspection economics**.

### 5.1 Automated metrology (CMM) and the 10:1 Gagemaker's Rule

When a cast pump housing or machined gearbox casing has dozens of interrelated bores, datum planes, and Geometric Dimensioning and Tolerancing (GD&T) callouts (position, perpendicularity, concentricity), hand gauges become slow and error-prone. A **Coordinate Measuring Machine (CMM)** drives a precision **touch-trigger or continuous-scanning ruby stylus** along three orthogonal granite/air-bearing axes ($X, Y, Z$) with glass-scale optical encoders resolving $0.1\text{ to }1\ \mu\text{m}$ *(Groover Ch. 36; Kalpakjian & Schmid Ch. 36)*. The CMM computer fits mathematical planes, cylinders, and datum reference frames directly to the probed point cloud and compares them against the 3D CAD model. Non-contact **optical/laser scanners** and **vision systems** extend 3D metrology to fragile, soft, or complex freeform surfaces.

**The 10:1 Gagemaker's Rule (Rule of Ten).** Before trusting any micrometer, dial indicator, or CMM on a tolerance zone, its **resolution** (and ideally its expanded measurement uncertainty) should be **at most one-tenth ($1/10$) of the part's total tolerance band**:

$$\text{Instrument resolution} \le \frac{\text{Tolerance}}{10} = \frac{\text{USL} - \text{LSL}}{10}$$

For example, inspecting a bore with tolerance $\pm 0.05\text{ mm}$ ($\text{Tol} = 0.10\text{ mm}$) requires an instrument resolving at least $0.01\text{ mm}$ (an inside micrometer or bore gauge); a $0.02\text{ mm}$ Vernier caliper is too coarse. Calibration links every shop gauge back through an unbroken **traceability chain** (shop gauge $\rightarrow$ working gauge blocks $\rightarrow$ lab master blocks $\rightarrow$ national metrology institute such as NIST or DOST-ITDI in the Philippines $\rightarrow$ SI meter).

### 5.2 Measurement System Analysis (Gage R&R)

Every recorded shop measurement $x_{\text{obs}}$ is the sum of the true part size and random measurement error. Because independent variances add, the total observed variance $\sigma_{\text{total}}^2$ decomposes into true part-to-part variation and measurement-system (**gage**) variation *(Montgomery Ch. 8; AIAG MSA)*:

$$\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{gage}}^2, \qquad \sigma_{\text{gage}}^2 = \sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2$$

> [!info] Repeatability (EV) versus Reproducibility (AV)
> - **Repeatability (Equipment Variation, $\sigma_{\text{EV}}$):** Variation obtained when **one operator** measures the **same part** repeatedly with the **same instrument** under identical conditions. High EV points to a worn gauge, loose spindle, dirt, or insufficient instrument resolution.
> - **Reproducibility (Appraiser Variation, $\sigma_{\text{AV}}$):** Variation between the **average readings of different operators** measuring the **same parts** with the **same instrument**. High AV points to inconsistent technique (different micrometer clamping force, inconsistent part seating, or lack of standard operating procedure).
> - **Combined Gage R&R:** $\sigma_{\text{GRR}} = \sigma_{\text{gage}} = \sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2}$.
>
> *(Montgomery Ch. 8; AIAG MSA 4th ed.)*

To judge whether a measurement system is capable of sorting good parts from bad parts (or running SPC charts), AIAG evaluates two metrics plus the **Number of Distinct Categories ($\text{ndc}$)**:

$$\%\text{Tolerance} = \frac{6\sigma_{\text{gage}}}{\text{USL} - \text{LSL}} \times 100\%, \qquad \%\text{StudyVar} = \frac{\sigma_{\text{gage}}}{\sigma_{\text{total}}} \times 100\%, \qquad \text{ndc} = \left\lfloor 1.41 \frac{\sigma_{\text{part}}}{\sigma_{\text{gage}}} \right\rfloor$$

| Gage R&R Metric ($\%\text{Tolerance}$ or $\%\text{StudyVar}$) | AIAG Disposition | Engineering Action |
|---|---|---|
| **$< 10\%$** | **Acceptable** | Measurement system approved for inspection and SPC |
| **$10\% \text{ to } 30\%$** | **Marginal / Conditional** | Acceptable only if part criticality is low or repair cost is prohibitive; prioritize improvement |
| **$> 30\%$** | **Unacceptable** | Do not rely on data; repair/upgrade gauge, standardize operator fixture, or switch to CMM |

In addition, AIAG requires **$\text{ndc} \ge 5$** so the measurement system can resolve at least five distinct data intervals across the natural part variation *(AIAG MSA 4th ed.)*.

> [!tip] Quick fact
> - **Repeatability (EV)** = within-operator (instrument) scatter; **Reproducibility (AV)** = between-operator (appraiser) scatter.
> - **AIAG Gage R&R thresholds:** **$< 10\%$ acceptable**, **$10\text{–}30\%$ marginal**, **$> 30\%$ unacceptable**; and **$\text{ndc} \ge 5$**.
> - **10:1 Gagemaker's Rule:** Instrument resolution should be $\le \text{Tolerance} / 10$.

> [!example] Worked Example 5. Gage R&R evaluation for a machined shaft diameter (Board-Format Problem)
> A machined pump shaft has diameter specification $50.00 \pm 0.15\text{ mm}$ ($\text{Tolerance} = 0.30\text{ mm}$). A Gage R&R study across 3 inspectors and 10 shafts yields repeatability $\sigma_{\text{EV}} = 0.0040\text{ mm}$, reproducibility $\sigma_{\text{AV}} = 0.0030\text{ mm}$, and true part-to-part standard deviation $\sigma_{\text{part}} = 0.0350\text{ mm}$.
> Compute (a) combined $\sigma_{\text{gage}}$ and $\sigma_{\text{total}}$, (b) $\%\text{Tolerance}$ and $\%\text{StudyVar}$, (c) $\text{ndc}$, and (d) the AIAG disposition.
>
> **Basis:** AIAG MSA 4th ed. $6\sigma$ study-variation basis (99.73% spread).
>
> **Step 1. Combined Gage R&R and total observed standard deviation**
> $$\sigma_{\text{gage}} = \sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2} = \sqrt{(0.0040\text{ mm})^2 + (0.0030\text{ mm})^2} = 0.00500\text{ mm}$$
> $$\sigma_{\text{total}} = \sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{gage}}^2} = \sqrt{(0.0350\text{ mm})^2 + (0.00500\text{ mm})^2} = 0.03536\text{ mm}$$
>
> **Step 2. $\%\text{Tolerance}$ and $\%\text{StudyVar}$**
> $$\%\text{Tolerance} = \frac{6 \sigma_{\text{gage}}}{\text{Tolerance}} \times 100\% = \frac{6(0.00500\text{ mm})}{0.30\text{ mm}} \times 100\% = \frac{0.0300\text{ mm}}{0.30\text{ mm}} \times 100\% = 10.00\%$$
> $$\%\text{StudyVar} = \frac{\sigma_{\text{gage}}}{\sigma_{\text{total}}} \times 100\% = \frac{0.00500\text{ mm}}{0.03536\text{ mm}} \times 100\% = 14.14\%$$
>
> **Step 3. Number of Distinct Categories ($\text{ndc}$)**
> $$\text{ndc} = \left\lfloor 1.41 \frac{\sigma_{\text{part}}}{\sigma_{\text{gage}}} \right\rfloor = \left\lfloor 1.41 \times \frac{0.0350\text{ mm}}{0.00500\text{ mm}} \right\rfloor = \lfloor 9.87 \rfloor = 9$$
>
> **Step 4. AIAG disposition**
> Because $\%\text{Tolerance} = 10.0\%$ sits right on the acceptable boundary, $\%\text{StudyVar} = 14.1\%$ falls in the $10\text{–}30\%$ marginal band, and $\text{ndc} = 9 \ge 5$, the measurement system is **conditionally acceptable (marginal)** for SPC process monitoring and **borderline acceptable** for tolerance conformance. Reducing repeatability ($\sigma_{\text{EV}} = 0.0040\text{ mm}$, the larger error term) through a higher-resolution micrometer or rigid V-block fixture will bring both metrics safely below $10\%$.
>
> > [!success] Answer
> > (a) $\sigma_{\text{gage}} = \mathbf{0.00500\text{ mm}}$, $\sigma_{\text{total}} = \mathbf{0.03536\text{ mm}}$; (b) $\%\text{Tolerance} = \mathbf{10.0\%}$, $\%\text{StudyVar} = \mathbf{14.1\%}$; (c) $\text{ndc} = \mathbf{9}$ ($\ge 5$); (d) **Marginal / conditionally acceptable** (improve repeatability $\sigma_{\text{EV}}$ first).

### 5.3 Acceptance sampling and Operating Characteristic (OC) curves

When a plant receives a shipment of $N = 5000$ cast iron valve bodies or high-strength bolts, $100\%$ inspection is often slow, fatiguing (manual $100\%$ visual inspection typically misses $10\text{–}20\%$ of defects due to human fatigue), or physically impossible when testing is destructive. **Lot-by-lot attribute acceptance sampling** (standardized in **ANSI/ASQ Z1.4** and **ISO 2859-1**, descended from MIL-STD-105E) draws a random sample of size $n$ from the lot of size $N$. If the number of defective units $d$ in the sample satisfies $d \le c$ (the **acceptance number**), the entire lot is accepted; if $d > c$, the lot is rejected (returned or $100\%$ screened) *(Montgomery Ch. 15; Groover Ch. 36)*.

For a large lot ($N \ge 10 n$), the probability $P_a$ of accepting a lot whose true fraction defective is $p$ follows the **binomial distribution** (approximated by the **Poisson distribution** with $\lambda = np$ when $p < 0.1$ and $n$ is large):

$$P_a(p) = \sum_{d=0}^{c} \binom{n}{d} p^d (1-p)^{n-d} \approx \sum_{d=0}^{c} \frac{(np)^d e^{-np}}{d!}$$

Plotting $P_a$ against incoming fraction defective $p$ yields the **Operating Characteristic (OC) curve** (Figure 5b), which quantifies the two unavoidable statistical risks of sampling *(Montgomery Ch. 15)*:

> [!info] AQL, LTPD, Producer's risk ($\alpha$), and Consumer's risk ($\beta$)
> - **Acceptable Quality Level (AQL, $p_1$):** The poorest level of incoming lot quality that the consumer considers satisfactory as a process average.
> - **Producer's risk ($\alpha = 1 - P_a(\text{AQL})$):** The probability of wrongly **rejecting a good lot** whose quality equals the AQL (Type I error; typically $\alpha \approx 5\%$).
> - **Lot Tolerance Percent Defective (LTPD / RQL, $p_2$):** The poor lot quality level that the consumer wants to reject almost every time.
> - **Consumer's risk ($\beta = P_a(\text{LTPD})$):** The probability of wrongly **accepting a bad lot** whose quality equals the LTPD (Type II error; typically $\beta \approx 10\%$).
>
> *(Montgomery Ch. 15)*

Under **rectifying inspection**, every rejected lot is $100\%$ screened and all defective units found are replaced with good units, while accepted lots ship with their uninspected defectives intact. The long-run **Average Outgoing Quality (AOQ)** for $N \gg n$ is:

$$\text{AOQ} \approx P_a(p) \cdot p$$

At very low $p$, few defects exist to begin with ($\text{AOQ} \approx 0$). At very high $p$, almost all lots are rejected and $100\%$ screened, so outgoing defects again drop toward zero. Between those extremes lies a worst-case peak called the **Average Outgoing Quality Limit (AOQL)**, the upper bound on average defective fraction shipped to the customer regardless of how bad incoming lots become *(Montgomery Ch. 15)*.

![[ndt-05-gage-rr-and-oc-curve.webp|580]]
*Figure 5. (a) Gage R&R $6\sigma$ spread as a percentage of tolerance from Worked Example 5 against AIAG $10\%$ and $30\%$ limits; (b) Exact binomial Operating Characteristic (OC) curve and Average Outgoing Quality (AOQ) curve for the single sampling plan $(n = 50, c = 1)$ from Worked Example 6.*

> [!example] Worked Example 6. Single acceptance sampling plan, producer/consumer risk, and AOQ (Board-Format Problem)
> Incoming lots of $N = 4000$ investment-cast brackets are inspected under a single attribute sampling plan with sample size $n = 50$ and acceptance number $c = 1$. The contract defines $\text{AQL} = 1.0\%$ ($p_1 = 0.01$) and $\text{LTPD} = 8.0\%$ ($p_2 = 0.08$).
> (a) Using the exact binomial distribution, compute the probability of acceptance $P_a$ and **producer's risk $\alpha$** at the AQL.
> (b) Compute the **consumer's risk $\beta$** at the LTPD.
> (c) If rejected lots are $100\%$ screened and defectives replaced, compute the **Average Outgoing Quality (AOQ)** when incoming lots average $p = 3.0\%$ defective.
>
> **Basis:** $N = 4000 \gg n = 50$, so binomial probabilities apply accurately; rectifying inspection approximation $\text{AOQ} \approx P_a \cdot p$.
>
> **Step 1. Probability of acceptance and producer's risk at AQL ($p_1 = 0.01$)**
> $$P_a(0.01) = \binom{50}{0}(0.01)^0(0.99)^{50} + \binom{50}{1}(0.01)^1(0.99)^{49}$$
> $$P_a(0.01) = (1)(0.60501) + (50)(0.01)(0.61112) = 0.60501 + 0.30556 = 0.9106 = 91.06\%$$
> $$\alpha = 1 - P_a(0.01) = 1 - 0.9106 = 0.0894 = 8.94\%$$
>
> **Step 2. Consumer's risk at LTPD ($p_2 = 0.08$)**
> $$P_a(0.08) = \binom{50}{0}(0.08)^0(0.92)^{50} + \binom{50}{1}(0.08)^1(0.92)^{49}$$
> $$P_a(0.08) = (1)(0.01549) + (50)(0.08)(0.01683) = 0.01549 + 0.06733 = 0.0828 \approx 8.27\%$$
> $$\beta = P_a(0.08) = 8.27\%$$
>
> **Step 3. Average Outgoing Quality (AOQ) at $p = 0.03$**
> $$P_a(0.03) = (0.97)^{50} + 50(0.03)(0.97)^{49} = 0.21807 + 0.33722 = 0.5553$$
> $$\text{AOQ} \approx P_a(0.03) \cdot p = (0.5553)(0.03) = 0.01666 = 1.67\%$$
> *(Note: Evaluating across all $p$ gives the peak $\text{AOQL} = 1.67\%$ near $p = 3.18\%$, shown in Figure 5b.)*
>
> > [!success] Answer
> > (a) $P_a(\text{AQL}) = \mathbf{91.1\%}$, producer's risk $\alpha = \mathbf{8.94\%}$; (b) consumer's risk $\beta = \mathbf{8.27\%}$; (c) $\text{AOQ}(3\%) = \mathbf{1.67\%}$.

---

## 6. Self-checks

> [!question]- 1. An inspector detects a 1.2 mm isolated rounded gas pore inside a structural butt weld on a radiograph. Is this automatically a defect?
> > [!success]- Answer
> > No. It is a relevant **indication** corresponding to a **discontinuity** (porosity). It becomes a **defect** only if its size, spacing, or location violates the **acceptance criteria** of the governing code (such as AWS D1.1 or ASME Section VIII). By contrast, a crack or lack of fusion of any length is almost universally a rejectable defect.

> [!question]- 2. Why does Magnetic Particle Testing (MT) require magnetizing a cylindrical steel shaft in two perpendicular directions, and which flaw orientation does a head-shot (circular) magnetization detect?
> > [!success]- Answer
> > Flux leakage occurs only when magnetic flux lines intersect a discontinuity at an angle (ideally $90^\circ$, effective down to $\sim 45^\circ$); a crack parallel to the flux produces no leakage. A **head-shot (circular magnetization)** passes current along the shaft axis, creating concentric circumferential flux that crosses and detects **longitudinal** cracks. A coil or yoke (longitudinal magnetization) is then added to detect **transverse** cracks.

> [!question]- 3. Why does a $10\text{ kHz}$ eddy current probe penetrate six times shallower into AISI 1020 carbon steel than into 6061-T6 aluminum, even though aluminum has four times higher electrical conductivity?
> > [!success]- Answer
> > Standard depth of penetration follows $\delta = 1 / \sqrt{\pi f \mu_0 \mu_r \sigma}$. Although steel's conductivity $\sigma$ is lower (which by itself would increase $\delta$ by $2\times$), its relative magnetic permeability ($\mu_r \approx 150$) is $150\times$ larger than aluminum's ($\mu_r = 1$) and shrinks $\delta$ by $\sqrt{150/4} \approx 6\times$.

> [!question]- 4. On an industrial X-ray radiograph of a GTAW stainless-steel weld, a welder sees one small bright white spot and a cluster of dark round dots. Identify both discontinuities and explain the density physics.
> > [!success]- Answer
> > The **bright white spot** is a **tungsten inclusion** (from touching the tungsten electrode to the puddle): tungsten's very high density absorbs far more radiation than steel and leaves the film underexposed (bright). The **dark round dots** are **gas porosity**: the voids contain gas instead of metal and attenuate less radiation, so more photons strike and darken the film.

> [!question]- 5. Why is a liquid couplant required between an ultrasonic transducer and a steel plate, and why is RT often chosen over UT for coarse-grained austenitic stainless-steel sand castings?
> > [!success]- Answer
> > Because of the extreme acoustic impedance mismatch between steel ($46.3\text{ MRayl}$) and air ($0.00041\text{ MRayl}$), a microscopic air gap reflects **$99.996\%$** of ultrasonic energy; a liquid couplant ($Z \approx 1.5\text{ MRayl}$) bridges the gap and boosts transmission over $3000\times$. In coarse-grained austenitic sand castings, large dendritic grain boundaries scatter and attenuate high-frequency sound waves into noise, whereas RT passes straight through grain boundaries to image internal shrinkage and blowholes.

> [!question]- 6. A Gage R&R study reports $\sigma_{\text{EV}} = 0.002\text{ mm}$ and $\sigma_{\text{AV}} = 0.009\text{ mm}$ with $\%\text{Tolerance} = 28\%$. Should the plant buy a more expensive micrometer or retrain the inspectors?
> > [!success]- Answer
> > **Retrain the inspectors and standardize the holding/clamping procedure.** Repeatability ($\sigma_{\text{EV}} = 0.002\text{ mm}$, the instrument scatter) is small, whereas **reproducibility** ($\sigma_{\text{AV}} = 0.009\text{ mm}$, operator-to-operator variation) dominates $\sigma_{\text{gage}}$. Buying a new micrometer will not fix inconsistent operator technique.

> [!question]- 7. In a single acceptance sampling plan $(n, c)$, what is the physical meaning of producer's risk $\alpha$ and consumer's risk $\beta$, and why does Average Outgoing Quality (AOQ) drop back toward zero when incoming lots become extremely bad ($p \to 1$)?
> > [!success]- Answer
> > **Producer's risk $\alpha$** is the probability of wrongly rejecting a good lot at the AQL ($\alpha = 1 - P_a(\text{AQL})$). **Consumer's risk $\beta$** is the probability of wrongly accepting a bad lot at the LTPD ($\beta = P_a(\text{LTPD})$). Under rectifying inspection, when incoming lots are very bad, $P_a \to 0$, so nearly every lot is rejected, $100\%$ screened, and cleared of defects so $\text{AOQ} = P_a \cdot p$ drops back toward zero.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: NDT Method Selection & Material Restrictions (MCQ)
- **Spot it:** Stems naming a specific alloy (aluminum, 304/316 austenitic stainless steel, carbon steel, cast iron) and flaw type (surface crack, subsurface, internal porosity, lack of fusion).
- **3-Minute Steps:**
  1. Check **flaw location**: Surface-breaking only $\rightarrow$ VT or PT; Surface + shallow subsurface ($\le 3\text{ mm}$) $\rightarrow$ MT or ET; Full internal volume $\rightarrow$ UT or RT.
  2. Check **material restriction**: Non-ferromagnetic (Al, Cu, Ti, 304/316 SS) $\rightarrow$ **eliminate MT immediately** (use PT or ET for surface). Non-conductive (ceramics, plastics) $\rightarrow$ **eliminate ET and MT** (use PT).
  3. Split **internal flaws**: Planar crack / lack of fusion / one-sided access / exact depth needed $\rightarrow$ **UT**. Volumetric porosity / slag / tungsten / coarse sand casting $\rightarrow$ **RT**.
- **Traps & conventions:** Optical emission **spectrometer** is chemical composition testing, **not** NDT. **MT circular magnetization** finds **longitudinal** flaws; **longitudinal magnetization** finds **transverse** flaws.
- **Sanity check:** Does the chosen method physically interact with both the material property (magnetic, conductive, non-porous) and the flaw depth?

### Pattern 2: Eddy Current Skin Depth ($\delta$)
- **Spot it:** Givens include frequency $f$ ($\text{Hz}$ or $\text{kHz}$), electrical conductivity $\sigma$ ($\text{S/m}$), and relative permeability $\mu_r$.
- **3-Minute Steps:**
  1. Convert $f$ to $\text{Hz}$ and $\sigma$ to $\text{S/m}$; use $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$.
  2. Compute $\delta = 1 / \sqrt{\pi f \mu_0 \mu_r \sigma}$ (result in $\text{m}$; multiply by $1000$ for $\text{mm}$).
  3. For target depth $\delta$, invert directly: $f = 1 / (\pi \mu_0 \mu_r \sigma \delta^2)$.
- **Traps & conventions:** Forgetting $\mu_r$ on ferromagnetic steel causes a $10\times$ to $20\times$ overestimate of $\delta$. Depth scales as $1/\sqrt{f}$, not $1/f$.
- **Sanity check:** At $10\text{ kHz}$, $\delta$ is roughly $1\text{ mm}$ in aluminum and $0.1\text{–}0.2\text{ mm}$ in carbon steel.

### Pattern 3: Radiographic Attenuation, Unsharpness, and Inverse-Square Safety
- **Spot it:** Givens include HVL or $\mu$, plate thickness $x$, focal spot $F$, SFD, or radiation dose rate at distance $d_1$.
- **3-Minute Steps:**
  1. Attenuation: $n_{\text{HVL}} = x / \text{HVL}$ and $I/I_0 = (1/2)^{n_{\text{HVL}}} = e^{-\mu x}$ with $\mu = \ln 2 / \text{HVL}$.
  2. Geometric unsharpness: compute $d_0 = \text{SFD} - t$, then $U_g = F \cdot t / d_0$.
  3. Safe barrier distance: $d_2 = d_1 \sqrt{I_1 / I_2}$.
- **Traps & conventions:** Using $\text{SFD}$ instead of $d_0 = \text{SFD} - t$ in $U_g$ underestimates blur on thick plates. Dropping the square root in the inverse-square law gives an absurdly large distance.
- **Sanity check:** Every $1\text{ HVL}$ halves intensity ($3\text{ HVLs} \rightarrow 12.5\%$). Doubling distance quarters dose rate.

### Pattern 4: Ultrasonic Acoustic Impedance, Straight-Beam Depth, and Angle-Beam Skip
- **Spot it:** Givens include $\rho, c$ for two media, echo transit time $t$ ($\mu\text{s}$), or angle-beam $\theta$ ($45^\circ, 60^\circ, 70^\circ$) on plate thickness $T$.
- **3-Minute Steps:**
  1. Impedance & reflection: $Z = \rho c$, $R = [(Z_2 - Z_1)/(Z_2 + Z_1)]^2$, $T = 1 - R$.
  2. Straight-beam depth: $d = c \cdot t / 2$ (divide by $2$ for round trip!).
  3. Angle-beam: $S_{1/2} = T\tan\theta$, $S_{\text{full}} = 2T\tan\theta$, $P_1 = T/\cos\theta$. If $P \le P_1$ (1st leg): $d = P\cos\theta$. If $P_1 < P \le 2P_1$ (2nd leg): $d = 2T - P\cos\theta$. Surface distance is always $x = P\sin\theta$.
- **Traps & conventions:** Forgetting the factor of $2$ in $d = ct/2$ doubles the calculated thickness. Confusing longitudinal speed ($c_L \approx 5900\text{ m/s}$) with shear-wave speed ($c_S \approx 3230\text{ m/s}$) in steel.
- **Sanity check:** Flaw depth $d$ must always satisfy $0 \le d \le T$; if $P\cos\theta > T$, the beam has already bounced onto the 2nd leg!

### Pattern 5: Gage R&R and Acceptance Sampling (OC / AOQ)
- **Spot it:** Givens include $\sigma_{\text{EV}}, \sigma_{\text{AV}}, \sigma_{\text{part}}$, tolerance, or sampling plan $(n, c)$ with AQL / LTPD.
- **3-Minute Steps:**
  1. Gage R&R: $\sigma_{\text{gage}} = \sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2}$, $\%\text{Tol} = (6\sigma_{\text{gage}}/\text{Tol})\times 100\%$, $\text{ndc} = \lfloor 1.41\,\sigma_{\text{part}}/\sigma_{\text{gage}}\rfloor$.
  2. Sampling: sum binomial terms $P_a = \sum_{d=0}^{c} \binom{n}{d} p^d (1-p)^{n-d}$.
  3. Risks & AOQ: $\alpha = 1 - P_a(\text{AQL})$, $\beta = P_a(\text{LTPD})$, $\text{AOQ} \approx P_a(p)\cdot p$.
- **Traps & conventions:** Adding $\sigma_{\text{EV}} + \sigma_{\text{AV}}$ linearly instead of in quadrature ($\sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2}$). Swapping $\alpha$ ($1 - P_a$ at AQL) and $\beta$ ($P_a$ at LTPD).
- **Sanity check:** $P_a$ must decrease monotonically as $p$ increases; $\text{AOQ}$ is always strictly less than $p$.

---

## Appendix A. Formula Sheet

| Quantity | Formula | Symbols and Units |
|---|---|---|
| **Capillary pressure (PT)** | $\Delta P = \dfrac{2\gamma\cos\theta}{r}$ | $\gamma$: surface tension ($\text{N/m}$), $\theta$: contact angle, $r$: crack radius ($\text{m}$) |
| **ET standard depth of penetration** | $\delta = \dfrac{1}{\sqrt{\pi f \mu_0 \mu_r \sigma}}$ | $f$: frequency ($\text{Hz}$), $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$, $\mu_r$: rel. perm., $\sigma$: conductivity ($\text{S/m}$) |
| **RT exponential attenuation** | $I = I_0 e^{-\mu x} = I_0 \left(\dfrac{1}{2}\right)^{x/\text{HVL}}$ | $\mu$: linear attenuation coeff. ($\text{mm}^{-1}$), $\text{HVL} = \ln 2 / \mu$ ($\text{mm}$) |
| **RT geometric unsharpness** | $U_g = \dfrac{F \cdot t}{d_0}$ | $F$: focal spot ($\text{mm}$), $t$: object-to-film ($\text{mm}$), $d_0 = \text{SFD} - t$ ($\text{mm}$) |
| **RT inverse-square law** | $I_1 d_1^2 = I_2 d_2^2$ | $I$: dose rate ($\text{mSv/h}$), $d$: distance from source ($\text{m}$) |
| **UT acoustic impedance** | $Z = \rho c$ | $\rho$: density ($\text{kg/m}^3$), $c$: wave speed ($\text{m/s}$), $Z$: $\text{Rayl}$ |
| **UT reflection & transmission** | $R = \left(\dfrac{Z_2 - Z_1}{Z_2 + Z_1}\right)^2,\quad T = 1 - R$ | Dimensionless intensity ratios (normal incidence) |
| **UT straight-beam depth** | $d = \dfrac{c t}{2}$ | $c$: wave speed ($\text{m/s}$), $t$: round-trip time of flight ($\text{s}$) |
| **UT Snell's law** | $\dfrac{\sin\theta_1}{c_1} = \dfrac{\sin\theta_2}{c_2}$ | $\theta_1, \theta_2$: incident/refracted angles; $c_1, c_2$: wave speeds |
| **UT angle-beam skip & depth** | $S_{1/2} = T\tan\theta,\quad S = 2T\tan\theta,\quad x = P\sin\theta$ | 1st leg: $d = P\cos\theta$; 2nd leg: $d = 2T - P\cos\theta$ |
| **10:1 Gagemaker's rule** | $\text{Resolution} \le \dfrac{\text{USL} - \text{LSL}}{10}$ | Same length units as drawing tolerance |
| **Gage R&R variance & metrics** | $\sigma_{\text{gage}} = \sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2},\quad \%\text{Tol} = \dfrac{6\sigma_{\text{gage}}}{\text{Tol}}\times 100\%$ | $\text{ndc} = \lfloor 1.41\,\sigma_{\text{part}}/\sigma_{\text{gage}}\rfloor$; $\sigma_{\text{total}} = \sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{gage}}^2}$ |
| **Acceptance probability (OC)** | $P_a(p) = \displaystyle\sum_{d=0}^{c} \binom{n}{d} p^d (1-p)^{n-d}$ | $n$: sample size, $c$: acceptance number, $p$: fraction defective |
| **Risks & outgoing quality** | $\alpha = 1 - P_a(\text{AQL}),\quad \beta = P_a(\text{LTPD}),\quad \text{AOQ} \approx P_a \cdot p$ | $\alpha$: producer's risk, $\beta$: consumer's risk, $\text{AOQL} = \max(\text{AOQ})$ |

---

## Appendix B. Board Traps

1. **Equating discontinuity with defect:** A discontinuity is any structural interruption; it is a **defect** only when it exceeds governing code acceptance criteria.
2. **Classifying a spectrometer as NDT:** Optical emission spectrometry is **chemical composition testing**, not an NDT method (standard NDT methods are VT, PT, MT, ET, UT, RT, AE, LT).
3. **Selecting MT on aluminum or 304/316 austenitic stainless steel:** MT works **only on ferromagnetic materials**; austenitic stainless steels (300-series) are non-magnetic, so use **PT** or **ET** for surface cracks.
4. **Using PT for buried subsurface flaws:** Liquid penetrant requires capillary entry and detects **only surface-breaking discontinuities** in non-porous materials.
5. **Reversing MT magnetization-to-crack orientation:** Circular magnetization (head shot/central conductor) detects **longitudinal** cracks; longitudinal magnetization (coil/yoke) detects **transverse** cracks.
6. **Reversing radiograph film density:** Low-density voids (**porosity, slag**) appear **darker** on film; high-density inclusions (**tungsten**) and thick weld crowns appear **brighter**.
7. **Choosing RT over UT for tight planar cracks perpendicular to the beam:** RT excels at **volumetric voids** (porosity, slag), whereas **UT** excels at **internal planar defects** (cracks, lack of fusion) and measures depth from one side.
8. **Forgetting the factor of 2 in UT pulse-echo depth:** The sound wave travels down to the reflector and back to the transducer, so $d = c t / 2$, not $c t$.
9. **Assuming conventional UT works cleanly on coarse-grained sand castings:** Coarse dendritic grains in cast austenitic stainless steel or graphite flakes in gray cast iron scatter ultrasonic waves; use **RT** for internal volumetric casting inspection.
10. **Adding $\sigma_{\text{EV}}$ and $\sigma_{\text{AV}}$ linearly in Gage R&R:** Independent error components combine in **quadrature** ($\sigma_{\text{gage}} = \sqrt{\sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2}$) instead of linear addition.
11. **Confusing repeatability with reproducibility:** **Repeatability (EV)** is within-operator instrument variation; **reproducibility (AV)** is between-operator variation.
12. **Swapping producer's risk $\alpha$ and consumer's risk $\beta$:** Producer's risk is rejecting a good lot ($\alpha = 1 - P_a$ at AQL); consumer's risk is accepting a bad lot ($\beta = P_a$ at LTPD).

---

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Articles Used | Sections in This Pack | Coverage Notes |
|---|---|---|---|
| **Groover, *Fundamentals of Modern Manufacturing*** | Ch. 10 (Casting), Ch. 29 (Welding), Ch. 36 (Inspection & QC) | Sections 1–5 | Cited by chapter; NDT classification, CMMs, acceptance sampling |
| **Kalpakjian & Schmid, *Manufacturing Engineering and Technology*** | Ch. 10, 30, 36 | Sections 1–5 | Cited by chapter; PT/MT/ET/RT/UT mechanics, casting grain attenuation, CMMs |
| **DeGarmo, Black & Kohser, *Materials and Processes in Manufacturing*** | Inspection & NDT chapters | Sections 1, 2, 4 | Cited by chapter; discontinuity definitions, MT flux leakage, foundry QC |
| **Montgomery, *Introduction to Statistical Quality Control*** | Ch. 8 (MSA), Ch. 15–16 (Acceptance Sampling) | Section 5, Worked Ex. 5–6 | Cited by chapter; Gage R&R variance decomposition, binomial/Poisson OC & AOQ curves |
| **ASME BPVC Sec. V & Sec. VIII Div. 1** | Sec. V Art. 2, 4, 6, 7, 8, 9, 10, 12; Sec. VIII | Sections 1–4, Worked Ex. 2–4 | VT $1000\text{ lx}$, PT 6 steps, MT AC/DC, RT $U_g \le 0.51\text{ mm}$ & `2-2T` IQI, UT, hydro test $1.3\times$ MAWP |
| **AWS *Welding Handbook* & AWS D1.1** | Weld inspection & NDT acceptance criteria | Sections 1, 3, 4 | Discontinuity vs. defect, 3-stage weld inspection, planar crack/LOF rejection |
| **ASNT SNT-TC-1A** | Personnel qualification | Section 1.2 | Levels I, II, and III certification roles |
| **AIAG *MSA Reference Manual* (4th ed.)** | Gage R&R guidelines | Section 5.2, Worked Ex. 5 | $10\%$ / $30\%$ acceptance limits and $\text{ndc} \ge 5$ |

### Figure Specifications (`Images/`)

| Figure | File (`Images/`) | Section | Description & Data Basis |
|---|---|---|---|
| **Figure 1** | `ndt-01-discontinuity-vs-defect-method-map.webp` | Section 1 | Weld wall cross-section showing surface, near-surface, internal planar, and internal volumetric flaws mapped to VT, PT, MT, ET, UT, and RT depth coverage |
| **Figure 2** | `ndt-02-surface-ndt-physics-mt-et.webp` | Section 2 | (a) MT circular vs. longitudinal magnetization vs. crack orientation; (b) Computed log-log ET skin depth $\delta$ vs. frequency $f$ for 304 SS, 6061-T6 Al, and AISI 1020 steel with Worked Example 1 points |
| **Figure 3** | `ndt-03-rt-ut-volumetric-geometry.webp` | Section 3 | (a) RT focal-spot unsharpness $U_g = F t / d_0$ and film density contrast (porosity dark vs. tungsten bright); (b) UT $60^\circ$ angle-beam V-path ($T = 25\text{ mm}$, $S_{1/2} = 43.3\text{ mm}$, $S = 86.6\text{ mm}$, 2nd-leg flaw at $P = 64\text{ mm}$) from Worked Example 3 |
| **Figure 4** | `ndt-04-weld-casting-ndt-decision-matrix.webp` | Section 4 | Color-coded capability matrix comparing VT, PT, MT, ET, UT, and RT across 6 ferromagnetic, non-ferromagnetic, planar, volumetric, and sand-casting scenarios |
| **Figure 5** | `ndt-05-gage-rr-and-oc-curve.webp` | Section 5 | (a) Gage R&R $6\sigma$ $\%$-Tolerance bar breakdown vs. AIAG $10\%/30\%$ limits (Worked Example 5); (b) Exact binomial OC curve and AOQ curve for $(n = 50, c = 1)$ marking AQL, LTPD, $\alpha$, $\beta$, and AOQL (Worked Example 6) |
