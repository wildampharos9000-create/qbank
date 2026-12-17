---
type: reading-pack
status: draft
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Material properties & testing"
subtopic:
  - "Mechanical properties"
  - "Hardness & destructive testing"
  - "Fractography & failure analysis"
  - "Creep-rupture life assessment"
concepts:
  - Systematic failure investigation protocol and evidence preservation (ASTM E2332, ASM Vol. 11)
  - Macrofractography: beachmarks, ratchet marks, chevron patterns, shear lips, and shaft loading diagnosis
  - Microfractography (SEM): microvoid coalescence dimples, cleavage river patterns, intergranular facets, and fatigue striations
  - Metallographic preparation (ASTM E3), microetchants (ASTM E407), and in-situ field replication (ASTM E1351)
  - Microstructural failure signatures: decarburization, grinding burn, weld HAZ cracking, sensitization, SCC, hydrogen embrittlement, and Type IV creep
  - Ashby deformation mechanism maps: dislocation climb, Nabarro-Herring creep, and Coble creep
  - Creep cavitation (r-type voids, w-type wedge cracks) and Neubauer-Wedel field replication scale (Classes 1 to 5)
  - Creep-rupture life extrapolation: Larson-Miller, Orr-Sherby-Dorn, Manson-Haferd, and Monkman-Grant relations
  - Cumulative creep damage and remaining life assessment: Robinson life-fraction rule and API 579-1 MPC Omega method
sources:
  - "ASM Handbook, Vol. 11: Failure Analysis and Prevention (ASM International, 2021)"
  - "ASM Handbook, Vol. 12: Fractography (ASM International, 2024)"
  - "ASM Handbook, Vol. 9: Metallography and Microstructures (ASM International, 2004)"
  - "Hertzberg, Vinci, and Hertzberg, Deformation and Fracture Mechanics of Engineering Materials (5th ed.)"
  - "Dieter, Mechanical Metallurgy (3rd ed.), Ch. 7, 12, and 13"
  - "Viswanathan, Damage Mechanisms and Life Assessment of High-Temperature Components (ASM International)"
  - "ASTM E3, E112, E139, E407, E1351, E2332; API 579-1/ASME FFS-1 (Part 10)"
board-subject: MD
semester: 3rd Year - 2nd Semester
needs:
  - "[[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]]"
  - "[[Engineering Materials and Corrosion]]"
tags:
  - reading-pack
  - materials-science
  - fractography
  - failure-analysis
  - metallography
  - creep-rupture
  - optional
---

# Fractography, Metallographic Failure Analysis, and Creep-Rupture Life (optional)

> [!abstract] Overview
> - **Section 1:** systematic failure investigation protocol (ASTM E2332) and macroscopic fractography of shafts and plates (chevron markings, shear lips, beachmarks, ratchet marks, torsional planes).
> - **Section 2:** scanning electron microscopy (SEM) microfractography across the four primary fracture modes (microvoid coalescence dimples, cleavage river patterns, intergranular facets, and fatigue striations with Paris-law back-calculation).
> - **Section 3:** destructive metallographic preparation (ASTM E3), microetchant selection (ASTM E407), ASTM E112 grain-size intercept measurement, and non-destructive in-situ field replication (ASTM E1351).
> - **Section 4:** diagnostic microstructural failure signatures in ferrous and corrosion-exposed alloys (decarburization, grinding burn, weld HAZ cold cracking, sensitization, chloride SCC, hydrogen embrittlement, and Type IV creep cracking).
> - **Section 5:** high-temperature creep deformation mechanisms (Ashby maps, Nabarro-Herring vs. Coble diffusional creep, dislocation climb), cavity morphology ($r$-type and $w$-type), and the Neubauer-Wedel replication scale.
> - **Section 6:** creep-rupture life extrapolation comparing Larson-Miller, Orr-Sherby-Dorn, Manson-Haferd, and Monkman-Grant correlations on rotor and boiler steels.
> - **Section 7:** cumulative creep damage under variable temperature histories (Robinson's life-fraction rule) and tertiary-creep remaining life assessment via the API 579-1 MPC Omega method.
> - **Section 8 and Appendices:** seven folded self-checks, a 3-minute Solving Guide, Appendix A (formula sheet), Appendix B (board traps), and Appendix C (source index and figure manifest).

**Sources.** ASM Handbook, *Vol. 11: Failure Analysis and Prevention* *(ASM Vol. 11)*, *Vol. 12: Fractography* *(ASM Vol. 12)*, and *Vol. 9: Metallography and Microstructures* *(ASM Vol. 9)*; Hertzberg, Vinci, and Hertzberg, *Deformation and Fracture Mechanics of Engineering Materials*, 5th ed. *(Hertzberg)*; Dieter, *Mechanical Metallurgy*, 3rd ed. *(Dieter)*; Viswanathan, *Damage Mechanisms and Life Assessment of High-Temperature Components* *(Viswanathan)*; and ASTM E3, E112, E139, E407, E1351, E2332 plus API 579-1/ASME FFS-1 *(API 579-1)*. This is an optional further-reading pack extending the core materials curriculum into forensic failure investigation and high-temperature fitness-for-service.

**How to read this pack.** Sections 1 to 4 build forensic diagnostic skill from naked-eye fracture surfaces down to optical and SEM microstructures. Sections 5 to 7 extend high-temperature creep from physical mechanisms to quantitative remaining-life engineering.

**Assumed background.** Alloy designations, IIW carbon equivalent, stainless sensitization, and cast iron microstructures ([[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]]); electrochemical corrosion forms, stress-corrosion cracking, and hydrogen embrittlement ([[Engineering Materials and Corrosion]]); linear elastic fracture mechanics ($K_I = Y\sigma\sqrt{\pi a}$, $K_{Ic}$), Paris fatigue crack growth, and basic three-stage creep and Larson-Miller calculations ([[Mechanical Properties, Dislocations and Strengthening]]); and iron-carbon phase transformations and heat treatment ([[Phase Diagrams, Phase Transformations and Heat Treatment]]).

---

## 1. Failure investigation methodology and macrofractography

When a centrifugal pump shaft snaps at a keyway fillet or a superheater tube bursts in a power plant, the two broken halves hold a permanent physical record of the loading history, stress level, and environment that caused the break. If a maintenance technician washes the fracture face with solvent, touches the halves back together to see how they fit, or flame-cuts a sample too close to the break, fine oxide films and microscopic crack-tip features are destroyed before the failure analyst ever sees the part. Proper failure analysis therefore starts with preserving evidence and reading the macroscopic fracture surface before any destructive cut is made *(ASM Vol. 11; ASTM E2332)*.

> [!tip] Quick fact
> - **Never mate broken fracture halves together:** rubbing the two faces smears microscopic fatigue striations and crushes brittle cleavage facets *(ASTM E2332)*.
> - **Chevron (herringbone) markings** on a flat brittle plate fracture always point **back toward the crack origin** *(ASM Vol. 12)*.
> - **Beachmarks** (clamshell marks) are macroscopic fatigue arrest bands caused by load pauses or operating cycles; **ratchet marks** are step ridges between multiple adjacent fatigue origins around a high stress concentration ($K_t$) *(ASM Vol. 12; Hertzberg)*.
> - **Final fast-fracture zone size** diagnoses nominal stress: a small final zone (under 20 % of the cross-section) indicates **low nominal stress**, whereas a large final zone (over 50 %) indicates **high nominal stress** *(ASM Vol. 11)*.

### 1.1 Systematic failure investigation sequence (ASTM E2332)

An orderly forensic investigation moves from non-destructive documentation to destructive testing so that each step preserves evidence needed by later steps *(ASM Vol. 11; ASTM E2332)*:

1. **Background collection and preservation:** record service hours, operating temperature and pressure, maintenance or welding history, and environmental exposure. Photograph the failed part in situ before removal, and protect fracture faces from rust with dry desiccant or removable cellulose-acetate lacquer.
2. **Visual and macrofractographic inspection ($1\times$ to $50\times$):** examine the fracture with oblique lighting under a stereomicroscope to locate crack origins, propagation direction, shear lips, beachmarks, and secondary cracks.
3. **Non-destructive examination (NDE):** run dye penetrant (PT), magnetic particle (MT), or ultrasonic testing (UT) on adjacent unbroken regions to detect companion cracks at similar fillets or welds.
4. **Chemical and mechanical verification:** check alloy chemistry by optical emission spectroscopy (OES) and confirm hardness or tensile properties away from the fracture to verify that the specified grade and heat treatment were actually supplied.
5. **Microfractography (SEM) and metallography:** inspect the cleaned fracture face in the scanning electron microscope (Section 2), then section across the crack origin for optical metallography (Section 3) to identify metallurgical defects.
6. **Stress analysis and root-cause synthesis:** combine fractographic flaw size with fracture mechanics ($K_{Ic}$) or creep-life calculations to distinguish design overload, manufacturing defects, and operational excursions.

### 1.2 Reading macroscopic fracture surfaces

> [!info] Macrofractography
> **Macrofractography** is the visual and low-magnification ($1\times$ to $50\times$) examination of a fracture surface to identify crack initiation sites, crack propagation direction, loading mode, and relative stress intensity.
>
> Because macroscopic features reflect global stress state and part geometry, macrofractography establishes where the crack began before high-magnification microscopy identifies the local fracture mechanism.
>
> *(ASM Vol. 12)*

Four macroscopic features carry primary diagnostic weight *(ASM Vol. 12; Hertzberg)*:

- **Shear lips:** slanted $45^\circ$ rims along the free edges of a plate or shaft where the through-thickness stress drops to zero (**plane stress**), allowing ductile shear yielding even when the interior breaks flat under **plane strain** ($B \ge 2.5(K_{Ic}/\sigma_y)^2$, from [[Mechanical Properties, Dislocations and Strengthening]]). Wide shear lips indicate tough, ductile tearing; vanishing shear lips indicate brittle, plane-strain fracture.
- **Chevron markings:** V-shaped ridges formed on flat brittle fractures in plates, webs, and pipe walls as fast-running cleavage cracks advance ahead at the mid-thickness and trail near the surfaces. The apexes of the V's point **upstream toward the initiation site**.
- **Beachmarks and ratchet marks:** fatigue cracks leave smooth, velvety progression zones marked by concentric **beachmarks** (arrest lines from start-stop cycles or corrosion tinting during shutdowns). When a sharp shoulder fillet or keyway raises local stress around a perimeter, cracks start at several points on slightly different axial planes; where adjacent cracks merge, they form radial step ridges called **ratchet marks**. Numerous ratchet marks indicate **high stress concentration** ($K_t$).
- **Torsional fracture planes:** under pure torque, maximum shear stress $\tau_{\max}$ acts on the transverse ($90^\circ$) and longitudinal ($0^\circ$) planes, while maximum principal tensile stress $\sigma_1 = \tau_{\max}$ acts on $45^\circ$ helical planes. Ductile metals yield in shear and break flat on the **$90^\circ$ transverse plane**; brittle metals (gray cast iron, hardened tool steel, case-carburized shafts) fail in tension along a **$45^\circ$ helical spiral**.

![[mse-fail-01-shaft-macrofractography.webp|600]]
*Diagnostic macrofractographic atlas for cylindrical shafts under unidirectional bending, reversed bending, rotating bending, and torsional overload (ASM Vol. 11, pp. 333-342; ASM Vol. 12).*

> [!example] Worked Example 1. Macrofractographic stress back-calculation on a fractured AISI 4140 shaft
> A $60\ \text{mm}$ diameter quenched-and-tempered AISI 4140 pump shaft ($\sigma_y = 850\ \text{MPa}$, $K_{Ic} = 75\ \text{MPa}\sqrt{\text{m}}$) breaks in unidirectional bending at a shallow scratch. Macrofractography measures a smooth beachmarked fatigue zone extending to a depth $a_c = 12.5\ \text{mm}$ before transitioning to a rough, granular fast-fracture zone. Taking geometry factor $Y = 1.12$ for a surface edge crack, estimate:
> (a) the nominal bending stress $\sigma_{\text{nom}}$ acting at the instant of final rupture,
> (b) the corresponding bending moment $M$ on the shaft, and
> (c) whether plane-strain validity ($B \ge 2.5(K_{Ic}/\sigma_y)^2$) is satisfied by the $60\ \text{mm}$ shaft diameter.
>
> **Basis:** Linear elastic fracture mechanics at final fast fracture, $K_I = Y \sigma_{\text{nom}} \sqrt{\pi a_c} = K_{Ic}$; elastic bending section modulus $Z = \pi d^3 / 32$ for a solid round shaft.
>
> **(a) Nominal bending stress at final fracture.**
>
> $$\sigma_{\text{nom}} = \frac{K_{Ic}}{Y\sqrt{\pi a_c}}$$
>
> $$\sigma_{\text{nom}} = \frac{75\ \text{MPa}\sqrt{\text{m}}}{1.12 \sqrt{\pi (0.0125\ \text{m})}} = \frac{75}{1.12 (0.19817)} = 337.92\ \text{MPa}$$
>
> **(b) Bending moment on the $60\ \text{mm}$ shaft.**
>
> $$Z = \frac{\pi d^3}{32} = \frac{\pi (0.060\ \text{m})^3}{32} = 2.1206 \times 10^{-5}\ \text{m}^3$$
>
> $$M = \sigma_{\text{nom}} Z = (337.92 \times 10^6\ \text{Pa})(2.1206 \times 10^{-5}\ \text{m}^3) = 7165.8\ \text{N}\cdot\text{m} = 7.17\ \text{kN}\cdot\text{m}$$
>
> **(c) Plane-strain thickness check.**
>
> $$B_{\min} = 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 = 2.5\left(\frac{75\ \text{MPa}\sqrt{\text{m}}}{850\ \text{MPa}}\right)^2 = 0.01946\ \text{m} = 19.46\ \text{mm}$$
>
> Since the shaft diameter $d = 60\ \text{mm} \gg 19.46\ \text{mm}$, plane-strain constraint holds across the core of the fracture.
>
> > [!success] Answer
> > (a) $\sigma_{\text{nom}} = 338\ \text{MPa}$ ($0.40\,\sigma_y$, which confirms low-to-moderate nominal stress); (b) $M = 7.17\ \text{kN}\cdot\text{m}$; (c) plane-strain valid ($60\ \text{mm} > 19.46\ \text{mm}$).

---

## 2. Microfractography and scanning electron microscopy (SEM)

A hand lens or optical stereomicroscope runs out of depth of field above roughly $50\times$, so rough fracture surfaces go out of focus before individual crystal facets or fatigue ripples can be seen. A **scanning electron microscope (SEM)** scans a focused electron beam across the conductive fracture face in vacuum and collects low-energy **secondary electrons (SE)**, delivering sharp topographic images from $20\times$ up to $50{,}000\times$ with a depth of field hundreds of times greater than optical microscopy *(ASM Vol. 12)*. Paired with **energy-dispersive X-ray spectroscopy (EDS)**, the SEM also identifies corrosion deposits, slag inclusions, or embrittling films sitting directly on the crack face.

> [!tip] Quick fact
> - **Equiaxed dimples** form by microvoid coalescence under uniaxial tension; **elongated parabolic dimples** indicate shear or tearing *(ASM Vol. 12)*.
> - **Cleavage river patterns** are tear steps between parallel cleavage planes; they **merge in the direction of local crack propagation** (the opposite of macroscopic chevron arrows, which point back to the origin) *(Hertzberg)*.
> - **Intergranular ("rock-candy") facets** reveal a weakened grain boundary network caused by temper embrittlement, hydrogen embrittlement, sensitization, creep cavitation, or liquid-metal embrittlement *(ASM Vol. 11, pp. 333-342; ASM Vol. 12)*.
> - **Fatigue striations** are microscopic ridges where **one striation corresponds to one load cycle** (seen in SEM at $1000\times$ to $10{,}000\times$); macroscopic **beachmarks** contain thousands of striations *(Hertzberg)*.

### 2.1 Four primary microfractographic fracture modes

Nearly every metallic fracture surface examined in the SEM resolves into one (or a mixture) of four micromechanisms *(ASM Vol. 12; Dieter, Ch. 7)*:

1. **Microvoid coalescence (MVC, ductile dimple rupture):** plastic strain concentrates around second-phase particles and nonmetallic inclusions (such as $\text{MnS}$ stringers or carbides), which decoheres the particle-matrix interface and nucleates microscopic voids. Under continued load, the voids grow and link by internal necking and leave cup-like depressions called **dimples**. Under pure tension, dimples are round (**equiaxed**). Under shear (Mode II) or tearing (Mode III), dimples stretch into **parabolic** shapes; on shear fractures, the open ends of the parabolas point in opposite directions on the two mating halves, whereas on tearing fractures they point in the same direction on both halves.
2. **Transgranular cleavage (brittle):** in BCC metals (ferritic steels below their DBTT) and HCP metals (zinc, magnesium), rapid brittle cracks split crystal planes directly (the $\{100\}$ planes in BCC iron) with minimal plastic work. Because a crack crossing a slightly misoriented subgrain or screw dislocation splits onto parallel atomic planes, the steps joining those planes tear into branching **river patterns**. Unlike macroscopic chevron marks (which point backward toward the origin), microscopic river branches **join together downstream in the direction the crack traveled**.
3. **Intergranular fracture:** when grain boundaries become weaker than the grain interiors, the crack follows the three-dimensional polyhedral grain faces, creating a faceted **"rock-candy"** appearance with sharp secondary cracks branching along adjacent grain boundaries. Clean intergranular facets with micro-tears typically point to **hydrogen embrittlement** or **temper embrittlement** (phosphorus, tin, antimony, or arsenic segregation in alloy steels tempered at $375\text{ to }575\ ^\circ\text{C}$); facets covered in rounded pores indicate **high-temperature creep cavitation** (Section 5); corroded facets indicate **intergranular stress-corrosion cracking (IGSCC)** or weld sensitization (Section 4).
4. **Fatigue striations:** during Stage II stable fatigue crack growth in ductile metals (especially aluminum alloys and austenitic steels), each tensile load excursion blunts the crack tip by slip on alternating planes, and unloading resharpens the tip to leave a microscopic ripple called a **fatigue striation**. Measuring local striation spacing $s$ gives a direct physical measurement of the microscopic crack-growth rate $da/dN \approx s$, which links back to the local stress-intensity factor range $\Delta K$ through the **Paris law** introduced in [[Mechanical Properties, Dislocations and Strengthening]].

> [!info] Striation spacing and Paris-law inversion
> In Stage II fatigue crack propagation, the measured SEM striation spacing $s$ approximates the crack advance per cycle:
>
> $$s \approx \frac{da}{dN} = C(\Delta K)^m \qquad \Longrightarrow \qquad \Delta K = \left(\frac{s}{C}\right)^{1/m}$$
>
> where $C$ and $m$ are material constants for the alloy and environment, and $\Delta K = Y\,\Delta\sigma\sqrt{\pi a}$.
>
> *(Hertzberg, 5th ed.; ASM Vol. 12)*

![[mse-fail-02-sem-microfractography-modes.webp|580]]
*Schematic SEM topography of the four primary fracture modes: (a) equiaxed and parabolic dimples, (b) cleavage facets with river patterns, (c) intergranular rock-candy facets, and (d) widening fatigue striations. ASM Vol. 12; Hertzberg.*

> [!example] Worked Example 2. Fatigue stress range and remaining life from SEM striation spacing
> An aircraft-grade Al 7075-T6 clevis lug ($K_{Ic} = 24\ \text{MPa}\sqrt{\text{m}}$, Paris constants $C = 2.0 \times 10^{-11}\ (\text{m/cycle})/(\text{MPa}\sqrt{\text{m}})^{3.2}$ and $m = 3.2$) failed in pulsating tension ($R = 0$, so $\sigma_{\max} = \Delta\sigma$). SEM inspection at a crack depth of $a_i = 6.0\ \text{mm}$ measures an average fatigue striation spacing of $s = 0.45\ \mu\text{m/cycle}$. Taking geometry factor $Y = 1.12$, determine:
> (a) the local stress-intensity range $\Delta K$ at $a_i = 6.0\ \text{mm}$,
> (b) the applied cyclic stress range $\Delta\sigma$,
> (c) the critical crack depth $a_c$ at final fast fracture, and
> (d) the number of cycles $N_{\text{rem}}$ elapsed between $a_i = 6.0\ \text{mm}$ and final fracture.
>
> **Basis:** $s = da/dN = C(\Delta K)^m$; $\Delta K = Y\Delta\sigma\sqrt{\pi a}$; $a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma_{\max}}\right)^2$; Paris integral $N_{\text{rem}} = \dfrac{a_c^{1 - m/2} - a_i^{1 - m/2}}{(1 - m/2)\,C\,(Y\Delta\sigma\sqrt{\pi})^m}$ for $m \ne 2$.
>
> **(a) Local stress-intensity range $\Delta K$.**
>
> $$\Delta K = \left(\frac{s}{C}\right)^{1/m} = \left(\frac{0.45 \times 10^{-6}\ \text{m/cycle}}{2.0 \times 10^{-11}}\right)^{1/3.2} = (22{,}500)^{0.3125} = 22.91\ \text{MPa}\sqrt{\text{m}}$$
>
> **(b) Cyclic stress range $\Delta\sigma$.**
>
> $$\Delta\sigma = \frac{\Delta K}{Y\sqrt{\pi a_i}} = \frac{22.91\ \text{MPa}\sqrt{\text{m}}}{1.12 \sqrt{\pi (0.0060\ \text{m})}} = \frac{22.91}{0.15376} = 149.00\ \text{MPa}$$
>
> **(c) Critical crack depth $a_c$ (with $\sigma_{\max} = \Delta\sigma = 149.00\ \text{MPa}$).**
>
> $$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma_{\max}}\right)^2 = \frac{1}{\pi}\left(\frac{24\ \text{MPa}\sqrt{\text{m}}}{1.12 \times 149.00\ \text{MPa}}\right)^2 = 0.00658\ \text{m} = 6.58\ \text{mm}$$
>
> **(d) Remaining cycles from $a_i = 6.0\ \text{mm}$ to $a_c = 6.58\ \text{mm}$.**
>
> Exponent $1 - m/2 = 1 - 3.2/2 = -0.60$.
>
> $$N_{\text{rem}} = \frac{(0.00658\ \text{m})^{-0.60} - (0.0060\ \text{m})^{-0.60}}{(-0.60)(2.0 \times 10^{-11})\left[1.12(149.00)\sqrt{\pi}\right]^{3.2}}$$
>
> $$N_{\text{rem}} = \frac{20.388 - 21.551}{(-1.20 \times 10^{-11})(8.053 \times 10^7)} = \frac{-1.163}{-9.664 \times 10^{-4}} = 1204\ \text{cycles}$$
>
> > [!success] Answer
> > (a) $\Delta K = 22.9\ \text{MPa}\sqrt{\text{m}}$; (b) $\Delta\sigma = 149\ \text{MPa}$; (c) $a_c = 6.58\ \text{mm}$; (d) $N_{\text{rem}} \approx 1{,}204\ \text{cycles}$ (showing that at $a = 6.0\ \text{mm}$ the lug was already within 0.58 mm of rupture).

---

## 3. Metallographic preparation and field replication

Fractography identifies *how* a crack ran through a metal, while **metallography** reveals *why* the metal allowed it. Cutting a polished cross-section perpendicular to the crack origin and examining it under an optical microscope ($50\times$ to $1000\times$) exposes whether the alloy suffered from coarse prior-austenite grains, surface decarburization, untempered martensite, slag stringers, weld-zone carbide precipitation, or creep voids. In operating power plants and refineries where cutting a pressure-retaining steam header or turbine rotor is unacceptable, the same microstructural check is performed non-destructively on the component surface by **in-situ metallographic replication** *(ASTM E3; ASTM E407; ASTM E1351)*.

> [!tip] Quick fact
> - **Always examine as-polished (unetched) specimens first:** nonmetallic inclusions ($\text{MnS}$, oxides), porosity, graphite flakes/nodules, and creep voids are clearest before chemical etching *(ASTM E3; ASM Vol. 9)*.
> - **2% Nital** (2 mL $\text{HNO}_3$ in 98 mL ethanol) is the standard etchant for carbon and low-alloy steels; **4% Picral** reveals fine pearlite and spheroidized carbides without over-darkening ferrite grain boundaries *(ASTM E407)*.
> - **Field replication (ASTM E1351)** lifts a mirror-image microstructural impression onto softened cellulose-acetate tape so creep cavitation can be rated in the lab without cutting the boiler header or pipe *(Viswanathan; ASTM E1351)*.
> - **ASTM E112 grain size number $G$** increases as grains become finer: $G = -6.6439\log_{10}\bar{L} - 3.288$, with mean linear intercept $\bar{L}$ in millimeters *(ASTM E112)*.

### 3.1 Laboratory preparation (ASTM E3) and microetchants (ASTM E407)

Every step in **ASTM E3** preparation removes the deformed layer left by the previous abrasive without overheating the metal *(ASM Vol. 9; ASTM E3)*:

- **Sectioning:** cut with a flood-cooled abrasive saw or precision diamond wafering blade. Dry cutting heats steel above $A_1 = 727\ ^\circ\text{C}$ and creates artificial martensite ("cut burn") that mimics a service defect.
- **Mounting:** encapsulate small or irregular fracture sections in thermosetting phenolic/diallyl phthalate resin (or room-temperature epoxy if the sample is heat-sensitive) to hold edges flat. Hard mineral-filled resins prevent edge rounding when measuring thin decarburized or nitrided cases.
- **Grinding and polishing:** grind sequentially on silicon carbide (SiC) papers from 180 down to 1200 grit; rotate the specimen $90^\circ$ between grits until prior scratches vanish. Polish on napless cloths with $6\ \mu\text{m}$ and $1\ \mu\text{m}$ diamond suspension, then finish with $0.05\ \mu\text{m}$ colloidal silica or alumina for a scratch-free mirror.
- **Microetching (ASTM E407):** an etchant corrodes high-energy grain boundaries and specific phases faster than adjacent regions, turning microscopic height steps into dark-and-light contrast under reflected bright-field light.

| Alloy family | Standard etchant (ASTM E407) | Composition | Primary microstructural features revealed |
|---|---|---|---|
| **Plain-carbon & low-alloy steels** | **2% Nital** | $2\ \text{mL HNO}_3 + 98\ \text{mL}$ ethanol | Ferrite grain boundaries, pearlite, bainite, martensite, decarburized ferrite rims |
| **Pearlitic / spheroidized steels & cast irons** | **4% Picral** | $4\ \text{g}$ picric acid $+ 100\ \text{mL}$ ethanol | Cementite lamellae and fine carbides without attacking ferrite boundaries |
| **Martensitic & ferritic stainless steels** | **Vilella's reagent** | $1\ \text{g}$ picric acid $+ 5\ \text{mL HCl} + 100\ \text{mL}$ ethanol | Prior-austenite grain boundaries, tempered martensite, delta ferrite |
| **Austenitic stainless steels (304/316)** | **10% Oxalic acid (electrolytic)** or **Marble's** | $10\ \text{g}$ oxalic acid $+ 100\ \text{mL H}_2\text{O}$ (6 V DC) | Sensitized $\text{Cr}_{23}\text{C}_6$ grain-boundary ditching (ASTM A262 Practice A) |
| **Aluminum alloys (2xxx, 6xxx, 7xxx)** | **Keller's reagent** | $2.5\ \text{mL HNO}_3 + 1.5\ \text{mL HCl} + 1\ \text{mL HF} + 95\ \text{mL H}_2\text{O}$ | Grain boundaries, strengthening precipitates, intermetallic constituents |
| **Copper alloys (brasses & bronzes)** | **Ammonium persulfate** or **ferric chloride** | $10\ \text{g (NH}_4)_2\text{S}_2\text{O}_8 + 100\ \text{mL H}_2\text{O}$ | Annealing twins, $\alpha/\beta$ brass phases, dezincification fronts |

### 3.2 In-situ field replication (ASTM E1351)

> [!info] In-situ metallographic replication
> **Field replication** is a non-destructive inspection technique that grinds, polishes, and etches a small $20\ \text{mm} \times 20\ \text{mm}$ spot directly on an in-service component, presses an acetone-softened cellulose-acetate film onto the etched surface, and peels the dried replica onto a glass slide for laboratory microscopy.
>
> Sputter-coating the peeled replica with a thin carbon or gold layer allows high-resolution inspection up to $500\times$ optically or $2000\times$ in the SEM. This resolves grain-boundary creep cavities down to $0.5\ \mu\text{m}$ without removing metal from the pressure boundary.
>
> *(ASTM E1351; Viswanathan)*

![[mse-fail-03-metallography-and-replication-workflow.webp|600]]
*Comparison of ASTM E3/E407 destructive laboratory metallography and ASTM E1351 non-destructive field replication workflows. ASTM E3; ASTM E1351.*

> [!example] Worked Example 3. ASTM E112 grain-size intercept and surface decarburization check
> A quenched-and-tempered AISI 4140 helical gear tooth fractured in bending fatigue at the root fillet. A metallographic cross-section etched in 2% Nital is examined at $M = 200\times$ magnification. Five test lines of length $L_0 = 100\ \text{mm}$ each on the micrograph record a total of $P = 64$ grain-boundary intersections. Microhardness traverses show a core hardness equivalent to $320\ \text{HB}$ that drops to $180\ \text{HB}$ inside a $0.35\ \text{mm}$ white ferrite surface rim (decarburized during austenitizing).
> (a) Compute the mean linear intercept $\bar{L}$ and ASTM grain size number $G$.
> (b) Using the Brinell-to-UTS correlation ($\text{UTS} \approx 3.45\,\text{HB}$ in MPa from [[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]]) and the steel endurance relation ($S_e' \approx 0.5\,\text{UTS}$ from [[Mechanical Properties, Dislocations and Strengthening]]), calculate the percentage loss in local endurance limit at the decarburized root fillet.
>
> **Basis:** $\bar{L} = \dfrac{L_{\text{total}}}{M P}$; $G = -6.643856 \log_{10}(\bar{L}_{\text{mm}}) - 3.288$ (ASTM E112); $\text{UTS} = 3.45\,\text{HB}$ MPa; $S_e' = 0.5\,\text{UTS}$.
>
> **(a) Mean linear intercept and ASTM grain size number.**
>
> $$L_{\text{total}} = 5 \times 100\ \text{mm} = 500\ \text{mm}$$
>
> $$\bar{L} = \frac{500\ \text{mm}}{200 \times 64} = 0.03906\ \text{mm} = 39.1\ \mu\text{m}$$
>
> $$G = -6.643856 \log_{10}(0.03906) - 3.288 = -6.643856(-1.40824) - 3.288 = 6.07$$
>
> **(b) Local fatigue-strength drop at the decarburized root.**
>
> $$\text{UTS}_{\text{core}} = 3.45 (320) = 1104\ \text{MPa} \qquad S_{e,\text{core}}' = 0.5(1104) = 552\ \text{MPa}$$
>
> $$\text{UTS}_{\text{surf}} = 3.45 (180) = 621\ \text{MPa} \qquad S_{e,\text{surf}}' = 0.5(621) = 310.5\ \text{MPa}$$
>
> $$\text{Percent drop} = \left(1 - \frac{310.5\ \text{MPa}}{552\ \text{MPa}}\right) \times 100\% = 43.8\%$$
>
> > [!success] Answer
> > (a) $\bar{L} = 39.1\ \mu\text{m}$, ASTM grain size $G = 6.1$ (normal fine-to-medium grain size, ruling out overheating coarsening); (b) decarburization cut the local root-fillet endurance limit by $43.8\%$ (from $552\ \text{MPa}$ to $311\ \text{MPa}$), which explains the premature fatigue initiation.

---

## 4. Microstructural failure signatures in ferrous and corrosion-exposed alloys

Once a metallographic cross-section is etched, specific thermal, mechanical, and chemical failure mechanisms leave distinct microstructural fingerprints that directly link back to the alloy metallurgy in [[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]] and the electrochemical mechanisms in [[Engineering Materials and Corrosion]]. Recognizing these patterns separates a manufacturing error (such as grinding burn or weld cold cracking) from an in-service environmental or thermal attack (such as chloride stress-corrosion cracking or boiler-tube graphitization) *(ASM Vol. 11; Viswanathan)*.

> [!tip] Quick fact
> - **Grinding burn** on hardened gears or shafts shows a brittle **white layer** of re-austenitized untempered martensite (~65 HRC) directly above a soft **dark-etching overtempered zone** *(ASM Vol. 11)*.
> - **Chloride SCC** in austenitic stainless steels (304/316) above ~$60\ ^\circ\text{C}$ produces **lightning-bolt branching transgranular cracks** with almost no general rust *(Engineering Materials and Corrosion; ASM Vol. 11)*.
> - **Weld cold cracking** (hydrogen-induced underbead cracking) strikes the coarse-grained HAZ of steels with $\text{CE}_{\text{IIW}} > 0.45\text{ wt\%}$ hours after welding cools below $200\ ^\circ\text{C}$ *(ASM Vol. 11)*.
> - **Type IV creep cracking** localizes in the **fine-grained / intercritical HAZ** of Cr-Mo power-plant welds (T22, P91) and can form subsurface before any crack breaks the outer wall *(Viswanathan)*.

### 4.1 Heat-treatment and machining defects

- **Surface decarburization:** oxidizing furnace atmospheres above $750\ ^\circ\text{C}$ strip carbon from the outer $0.1\text{ to }1.0\ \text{mm}$ of steel parts and leave a soft white ferrite layer under 2% Nital. Because bending and torsional fatigue stresses peak at the free surface, decarburization slashes fatigue strength even when the core hardness passes inspection.
- **Grinding burn (temper burn and rehardening burn):** aggressive finish grinding with a glazed wheel or poor coolant locally heats hardened steel past its tempering temperature (dark-etching soft overtempered zone) or above $A_3$ followed by self-quenching from the cold substrate, forming a brittle **white untempered martensite layer** carrying high residual tensile stress that immediately nucleates craze cracks.
- **Quench cracking:** excessive quench severity or sharp section changes create transformation stresses between an expanding martensitic shell and a contracting core, yielding straight, oxide-lined intergranular cracks that contain decarburized scale if they formed before tempering.

### 4.2 Weld heat-affected zone (HAZ) failures

Fusion welding subjects the base metal beside the fusion line to a steep thermal gradient from the melting point down to ambient. That gradient creates three vulnerable failure zones *(ASM Vol. 11; Viswanathan)*:

- **Hydrogen-induced cold cracking (underbead cracking):** requires three simultaneous ingredients: a hard, brittle martensitic HAZ (driven by high carbon equivalent $\text{CE}_{\text{IIW}} > 0.45\text{ wt\%}$), diffusible hydrogen from damp electrode coatings or oil, and weld-shrinkage tensile restraint. Cracks appear delayed by hours after cooling below $200\ ^\circ\text{C}$. Prevention uses low-hydrogen electrodes (E7018), preheating to slow HAZ cooling, and post-weld heat treatment (PWHT).
- **Solidification hot cracking:** low-melting iron sulfide ($\text{FeS}$, melting near $988\ ^\circ\text{C}$) or phosphorus-rich liquid films along solidifying weld dendrites pull apart during cooling shrinkage. Maintaining a sufficient $\text{Mn/S}$ ratio ($\ge 20:1$ in carbon steels) ties up sulfur as high-melting $\text{MnS}$ globules.
- **Type IV creep cracking:** in ferritic Cr-Mo steam piping welds (such as $2.25\text{Cr-}1\text{Mo}$ T22 and $9\text{Cr-}1\text{Mo-V}$ P91), the **fine-grained and intercritical HAZ (FGHAZ/ICHAZ)** heated just around $A_1\text{ to }A_3$ suffers carbide coarsening and fine grain size, becoming softer and less creep-resistant than both the weld metal and the parent pipe. Creep voids nucleate and link into a continuous subsurface band parallel to the fusion boundary.

### 4.3 Environmentally assisted cracking and thermal degradation

- **Stress-corrosion cracking (SCC):** combines a susceptible alloy, a specific corrosive species, and sustained tensile stress (applied or residual). In austenitic stainless steels (304/316) exposed to hot aqueous chlorides ($> 60\ ^\circ\text{C}$), cracks cut **transgranularly** with heavy lightning-bolt branching. In sensitized stainless steels (heated $450\text{ to }850\ ^\circ\text{C}$, precipitating $\text{Cr}_{23}\text{C}_6$ along grain boundaries as covered in [[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]]) or carbon steel in hot caustic ($\text{NaOH}$), SCC runs **intergranularly**.
- **Hydrogen embrittlement (HE):** atomic hydrogen absorbed during electroplating, acid pickling, or sour ($\text{H}_2\text{S}$) service diffuses to high-triaxial-stress regions ahead of notches in high-strength steels ($\text{UTS} > 1000\ \text{MPa}$ or hardness $> 35\text{ HRC}$). The absorbed hydrogen causes delayed, brittle **intergranular** fracture with minimal branching. Baking plated fasteners at $190\text{ to }220\ ^\circ\text{C}$ within 4 hours drives hydrogen out.
- **High-temperature hydrogen attack (HTHA) and thermal graphitization:** above roughly $220\ ^\circ\text{C}$ under high partial pressures of hydrogen gas, atomic hydrogen diffuses into carbon steel and reacts with cementite ($\text{Fe}_3\text{C} + 2\text{H}_2 \rightarrow 3\text{Fe} + \text{CH}_4$), forming trapped high-pressure methane bubbles that blister and decarburize grain boundaries (screened using **API RP 941 Nelson curves**; Cr and Mo additions form stable carbides that resist attack). Separately, prolonged service of plain-carbon or C-0.5Mo boiler steels above $425\ ^\circ\text{C}$ causes cementite to decompose into **spheroidized carbides** (softening the steel) and eventually brittle **chain graphite** nodules along the weld HAZ (**graphitization**).

![[mse-fail-04-microstructural-failure-signatures.webp|600]]
*Diagnostic microstructural cross-sections comparing (a) branching transgranular chloride SCC, (b) weld-HAZ sensitization, (c) grinding burn white and dark layers, and (d) Type IV fine-grained HAZ creep cracking. ASM Vol. 11; Viswanathan.*

> [!example] Worked Example 4. Weld HAZ cold-cracking and corrosion-cracking root-cause audit
> A welded low-alloy pressure-vessel nozzle cracked along the HAZ 14 hours after welding without preheat. Ladle chemistry of the plate is $0.24\text{ wt\% C}$, $1.35\text{ wt\% Mn}$, $0.50\text{ wt\% Cr}$, $0.20\text{ wt\% Mo}$, $0.05\text{ wt\% V}$, $0.40\text{ wt\% Ni}$, and $0.15\text{ wt\% Cu}$.
> (a) Compute the IIW carbon equivalent ($\text{CE}_{\text{IIW}}$) and assess cold-cracking susceptibility.
> (b) In a separate AISI 304 stainless steam-condensate line welded nearby, metallography reveals intergranular corrosion restricted to a $4\ \text{mm}$ band parallel to the weld bead. Identify the mechanism and two metallurgical fixes.
>
> **Basis:** $\text{CE}_{\text{IIW}} = \text{C} + \dfrac{\text{Mn}}{6} + \dfrac{\text{Cr}+\text{Mo}+\text{V}}{5} + \dfrac{\text{Ni}+\text{Cu}}{15}$ ([[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]]); threshold $\text{CE}_{\text{IIW}} > 0.45\text{ wt\%}$ requires preheat and low-hydrogen consumables.
>
> **(a) IIW Carbon Equivalent.**
>
> $$\text{CE}_{\text{IIW}} = 0.24 + \frac{1.35}{6} + \frac{0.50 + 0.20 + 0.05}{5} + \frac{0.40 + 0.15}{15}$$
>
> $$\text{CE}_{\text{IIW}} = 0.2400 + 0.2250 + 0.1500 + 0.0367 = 0.6517\text{ wt\%}$$
>
> Because $\text{CE}_{\text{IIW}} = 0.65\text{ wt\%} \gg 0.45\text{ wt\%}$, the HAZ formed hard untempered martensite during unpreheated cooling; the 14-hour delay confirms **hydrogen-induced cold cracking**.
>
> **(b) Austenitic stainless weld-band failure.**
>
> Intergranular attack localized $3\text{ to }5\ \text{mm}$ away from the fusion line is **weld decay (sensitization)**: the HAZ held in the $450\text{ to }850\ ^\circ\text{C}$ range precipitated $\text{Cr}_{23}\text{C}_6$ along grain boundaries and dropped adjacent chromium below the $12\text{ wt\%}$ passivation threshold. Two metallurgical fixes are specifying a low-carbon grade (**AISI 304L**, $\le 0.03\text{ wt\% C}$) or a stabilized grade (**AISI 321** with Ti or **AISI 347** with Nb).
>
> > [!success] Answer
> > (a) $\text{CE}_{\text{IIW}} = 0.65\text{ wt\%}$ (severe cold-cracking risk; requires preheat, low-hydrogen electrodes, and PWHT); (b) **weld-HAZ sensitization**; fix with **304L** or stabilized **321/347** (or full solution annealing above $1050\ ^\circ\text{C}$ followed by rapid quench).

---

## 5. High-temperature creep mechanisms and deformation maps

A boiler superheater tube or gas-turbine blade operates continuously at $540\text{ to }1000\ ^\circ\text{C}$ under stresses well below its room-temperature yield strength, yet it slowly stretches and eventually ruptures. While [[Mechanical Properties, Dislocations and Strengthening]] introduced the three-stage creep curve and the empirical Norton power law ($\dot{\varepsilon}_s = K_2 \sigma^n \exp(-Q_c/RT)$), designing and inspecting high-temperature plant equipment requires knowing *which atomic transport mechanism* dominates at a given stress and homologous temperature $T/T_m$ (K/K), and how microscopic voids accumulate on grain boundaries before macroscopic cracking occurs *(Dieter, Ch. 13; Viswanathan)*.

> [!tip] Quick fact
> - **Power-law (dislocation-climb) creep** dominates at intermediate-to-high stress ($10^{-4} < \sigma/G < 10^{-2}$) with stress exponent $n = 3\text{ to }8$ and activation energy $Q_c \approx Q_{\text{sd}}$ (lattice self-diffusion) *(Dieter, Ch. 13)*.
> - **Diffusional creep** ($n = 1$, linear in stress) dominates at low stress ($\sigma/G < 10^{-4}$): **Nabarro-Herring creep** (lattice diffusion, high $T$) scales as $\dot{\varepsilon} \propto d^{-2}$, whereas **Coble creep** (grain-boundary diffusion, lower $T$) scales as $\dot{\varepsilon} \propto d^{-3}$ *(Dieter, Ch. 13; Hertzberg)*.
> - **Coarse grains, directional solidification (DS), and single-crystal (SX) blades** slow creep by eliminating transverse grain boundaries that slide and cavitate *(Viswanathan)*.
> - **Neubauer-Wedel Class 3** (oriented cavities) triggers short-interval reinspection; **Class 4** (microcracks) triggers planned repair; **Class 5** (macrocracks) demands immediate repair or replacement *(Viswanathan)*.

### 5.1 Ashby deformation mechanism maps

Michael Ashby mapped the dominant steady-state deformation mode of any crystalline solid onto axes of **homologous temperature** $T/T_m$ (using absolute temperatures in K) and **normalized shear stress** $\sigma/G$ (where $G$ is the shear modulus) *(Dieter, Ch. 13; Hertzberg)*:

1. **Dislocation glide ($\sigma/G > 10^{-2}$):** applied stress overcomes obstacle barriers directly and produces rapid, time-independent plastic yielding.
2. **Power-law (dislocation-climb) creep ($10^{-4} < \sigma/G < 10^{-2}$, $T > 0.4\,T_m$):** dislocations piled up against precipitates or tangles escape by thermally activated vacancy diffusion (**climb**) onto parallel slip planes. Because climb is controlled by bulk vacancy migration, the creep activation energy equals the lattice self-diffusion activation energy ($Q_c \approx Q_{\text{sd}}$), and the steady-state strain rate obeys the **Mukherjee-Bird-Dorn / Norton power law** with $n = 3\text{ to }8$ (commonly $n \approx 4\text{ to }5$ for pure metals and solid-solution alloys, and above $8$ in precipitation-hardened alloys).
3. **Nabarro-Herring creep ($\sigma/G < 10^{-4}$, high $T > 0.7\,T_m$):** vacancies diffuse **through the crystal lattice** from grain boundaries under tension to grain boundaries under compression, elongating grains without dislocation motion:
   $$\dot{\varepsilon}_{\text{NH}} = A_{\text{NH}} \frac{D_L \Omega_{\text{at}} \sigma}{d^2 k_B T} \propto \frac{\sigma}{d^2}$$
   where $D_L$ is the lattice diffusivity, $\Omega_{\text{at}}$ is atomic volume, $d$ is grain diameter, and $k_B$ is Boltzmann's constant.
4. **Coble creep ($\sigma/G < 10^{-4}$, intermediate $T \approx 0.4\text{ to }0.7\,T_m$):** at lower temperatures where lattice diffusion is sluggish, vacancies travel along the faster **grain-boundary path** (width $\delta_{\text{gb}}$, diffusivity $D_{\text{gb}}$ with $Q_{\text{gb}} \approx 0.5\text{ to }0.6\,Q_{\text{sd}}$):
   $$\dot{\varepsilon}_{\text{Coble}} = A_C \frac{\delta_{\text{gb}} D_{\text{gb}} \Omega_{\text{at}} \sigma}{d^3 k_B T} \propto \frac{\sigma}{d^3}$$

Because both diffusional creep rates scale inversely with $d^2$ or $d^3$ and grain-boundary sliding feeds cavity nucleation, **fine grains strengthen a metal at room temperature (Hall-Petch, $\sigma_y \propto d^{-1/2}$) but weaken it in high-temperature creep**. This trade-off explains why high-pressure steam piping uses coarse-grained normalized-and-tempered steels and gas-turbine first-stage blades are cast as **single crystals (SX)** with zero grain boundaries.

### 5.2 Creep cavitation and the Neubauer-Wedel replication scale

During Stage II and Stage III creep, damage concentrates along grain boundaries via two fracture geometries *(Dieter, Ch. 13; Viswanathan)*:

- **Wedge ($w$-type) cracks:** form at grain-boundary **triple junctions** under higher stresses and lower creep temperatures when grain-boundary sliding cannot be accommodated by local plasticity.
- **Round ($r$-type) cavities:** spherical or lenticular voids nucleate at grain-boundary carbides and inclusions on boundaries oriented **perpendicular to the maximum principal tensile stress $\sigma_1$** under lower stresses and longer service times (typical of power-plant boilers and headers).

In field life assessment (ASTM E1351), metallographic replicas taken from high-stress weld HAZs and bends are classified on the **Neubauer-Wedel (VGB/NORDTEST) five-class creep damage scale** *(Viswanathan)*:

| Neubauer Class | Microstructural state on replica | Typical life fraction consumed | Recommended plant action |
|---|---|---|---|
| **Class 1** | Undamaged; no creep cavities detected | $< 0.3$ | Normal routine inspection schedule |
| **Class 2** | **Isolated cavities** scattered on grain boundaries | $0.3\text{ to }0.5$ | Re-inspect at next major outage (3 to 5 years) |
| **Class 3** | **Oriented cavities** aligned on boundaries normal to $\sigma_1$ | $0.5\text{ to }0.75$ | Shortened inspection interval (1 to 3 years); plan repair |
| **Class 4** | **Microcracks** formed by cavity linkage across 1 to 2 grain facets | $0.75\text{ to }0.9$ | Repair or replace within 6 to 12 months (or at next outage) |
| **Class 5** | **Macrocracks** spanning multiple grain facets (NDE-detectable) | $> 0.9$ | Immediate weld repair or component replacement |

![[mse-fail-05-ashby-map-and-neubauer-cavitation.webp|600]]
*High-temperature creep mechanisms and inspection scale: (a) schematic Ashby deformation mechanism map ($\sigma/G$ vs. $T/T_m$), and (b) Neubauer-Wedel field replication cavitation classes 1 to 5. Dieter, Ch. 13; Viswanathan.*

> [!example] Worked Example 5. Grain-coarsening trade-off between room-temperature yield and diffusional creep
> A ferritic alloy ($\sigma_0 = 150\ \text{MPa}$, Hall-Petch slope $k_y = 0.60\ \text{MPa}\sqrt{\text{m}}$) is heat-treated to coarsen its average grain diameter from $d_1 = 25\ \mu\text{m}$ to $d_2 = 200\ \mu\text{m}$ for high-temperature service at low stress ($\sigma/G < 10^{-4}$).
> (a) By what factor does the steady-state creep rate drop if the alloy operates in the **Nabarro-Herring** regime versus the **Coble** regime?
> (b) How much room-temperature yield strength ($\sigma_y$) is sacrificed by this grain coarsening?
>
> **Basis:** $\dot{\varepsilon}_{\text{NH}} \propto d^{-2}$; $\dot{\varepsilon}_{\text{Coble}} \propto d^{-3}$; Hall-Petch relation $\sigma_y = \sigma_0 + k_y d^{-1/2}$ ([[Mechanical Properties, Dislocations and Strengthening]]).
>
> **(a) Diffusional creep-rate reduction factors.**
>
> Grain-size ratio: $d_2 / d_1 = 200\ \mu\text{m} / 25\ \mu\text{m} = 8$.
>
> Nabarro-Herring: $\dfrac{\dot{\varepsilon}_{\text{NH},2}}{\dot{\varepsilon}_{\text{NH},1}} = \left(\dfrac{d_1}{d_2}\right)^2 = \left(\dfrac{1}{8}\right)^2 = \dfrac{1}{64} = 0.0156$ ($64\times$ slower).
>
> Coble: $\dfrac{\dot{\varepsilon}_{\text{Coble},2}}{\dot{\varepsilon}_{\text{Coble},1}} = \left(\dfrac{d_1}{d_2}\right)^3 = \left(\dfrac{1}{8}\right)^3 = \dfrac{1}{512} = 0.00195$ ($512\times$ slower).
>
> **(b) Room-temperature Hall-Petch yield strength drop.**
>
> At $d_1 = 25 \times 10^{-6}\ \text{m}$: $\sigma_{y,1} = 150\ \text{MPa} + \dfrac{0.60\ \text{MPa}\sqrt{\text{m}}}{\sqrt{25 \times 10^{-6}\ \text{m}}} = 150 + 120.0 = 270.0\ \text{MPa}$.
>
> At $d_2 = 200 \times 10^{-6}\ \text{m}$: $\sigma_{y,2} = 150\ \text{MPa} + \dfrac{0.60\ \text{MPa}\sqrt{\text{m}}}{\sqrt{200 \times 10^{-6}\ \text{m}}} = 150 + 42.4 = 192.4\ \text{MPa}$.
>
> Strength loss: $\Delta\sigma_y = 270.0 - 192.4 = 77.6\ \text{MPa}$ ($28.7\%$ drop).
>
> > [!success] Answer
> > (a) Creep rate drops by a factor of **$64\times$** in Nabarro-Herring creep and **$512\times$** in Coble creep; (b) room-temperature yield strength drops by **$77.6\ \text{MPa}$** (from $270.0\ \text{MPa}$ to $192.4\ \text{MPa}$).

---

## 6. Creep-rupture life extrapolation and time-temperature parameters

Power-plant boilers and steam turbines are designed for $100{,}000\text{ to }250{,}000\ \text{hours}$ (11 to 28 years) of service, yet laboratory creep-rupture tests under **ASTM E139** typically run for only $100\text{ to }10{,}000\ \text{hours}$. To bridge that gap, engineers run accelerated tests at higher temperatures (at the same stress) and map temperature and rupture time onto a single **time-temperature parameter (TTP)** master curve *(Dieter, Ch. 13; Viswanathan; ASTM E139)*. Each parameter makes a different geometric assumption about how iso-stress lines behave when extrapolated from short tests to long service lives.

> [!tip] Quick fact
> - **Larson-Miller ($P_{\text{LM}}$):** $P_{\text{LM}} = T(C + \log_{10} t_r)$ assumes iso-stress lines converge at $1/T = 0$ and $\log_{10} t_r = -C$; $C = 20$ is the universal default for ferritic steels ($T$ in K or ${}^\circ\text{R}$, $t_r$ in hours) *(Viswanathan; Callister)*.
> - **Orr-Sherby-Dorn ($P_{\text{OSD}}$):** $P_{\text{OSD}} = \log_{10} t_r - \dfrac{Q_c}{2.303 R T}$ assumes **parallel** iso-stress lines on $\log_{10} t_r$ vs. $1/T$ with constant activation energy $Q_c$ *(Dieter, Ch. 13)*.
> - **Manson-Haferd ($P_{\text{MH}}$):** $P_{\text{MH}} = \dfrac{\log_{10} t_r - \log_{10} t_a}{T - T_a}$ uses **two** fitting constants ($T_a, \log_{10} t_a$) on linear temperature $T$, often matching long-term steel data more closely than single-constant LMP *(Viswanathan)*.
> - **Monkman-Grant relation:** $(\dot{\varepsilon}_s)^m t_r = C_{\text{MG}}$ (with $m \approx 1$) estimates rupture life directly from the measured steady-state creep rate $\dot{\varepsilon}_s$ *(Dieter, Ch. 13)*.

### 6.1 Comparing the three time-temperature parameters

Starting from the thermally activated creep rate $\dot{\varepsilon}_s \propto \exp(-Q_c/RT)$ and assuming rupture occurs at a roughly constant creep strain ($t_r \propto 1/\dot{\varepsilon}_s$), taking base-10 logarithms yields $\log_{10} t_r = \text{const} + \dfrac{Q_c}{2.303 R T}$. Different ways of assigning stress dependence to the intercept and slope produce the three industrial TTP models *(Dieter, Ch. 13; Viswanathan)*:

| Parameter | Equation ($T$ in K, $t_r$ in h) | Plot coordinates & iso-stress geometry | Fitting constants | Typical use and limitation |
|---|---|---|---|---|
| **Larson-Miller (LMP)** | $P_{\text{LM}}(\sigma) = T\,(C + \log_{10} t_r)$ | $\log_{10} t_r$ vs. $1/T$; lines **converge** at $(0, -C)$ | 1 constant ($C \approx 20$, or $15\text{ to }25$) | Simplest industrial standard (ASME, API); can overpredict very long lives if $C$ is fixed at 20 |
| **Orr-Sherby-Dorn (OSD)** | $P_{\text{OSD}}(\sigma) = \log_{10} t_r - \dfrac{Q_c}{2.303 R T}$ | $\log_{10} t_r$ vs. $1/T$; lines are **parallel** (slope $Q_c/2.303R$) | 1 constant ($Q_c$, J/mol) | Physically tied to diffusion activation energy; fails if $Q_c$ shifts with stress or phase precipitation |
| **Manson-Haferd (MHP)** | $P_{\text{MH}}(\sigma) = \dfrac{\log_{10} t_r - \log_{10} t_a}{T - T_a}$ | $\log_{10} t_r$ vs. linear $T$; lines **converge** at $(T_a, \log_{10} t_a)$ | 2 constants ($T_a, \log_{10} t_a$) | Better long-term fit for Cr-Mo and austenitic steels; needs more test data to fit two constants |

**Extrapolation guard:** never extrapolate a short-term test across a metallurgical phase boundary (such as carbide spheroidization, sigma-phase precipitation in 304/316 stainless, or overaging of $\gamma'$ in Ni superalloys). Industrial codes generally restrict TTP time extrapolation to **at most one order of magnitude** ($10\times$) beyond the longest test duration without microstructural verification *(Viswanathan; ASME BPVC)*.

### 6.2 The Monkman-Grant relation

> [!info] Monkman-Grant relation
> Because the same dislocation-climb and diffusion processes that govern Stage II creep strain also drive grain-boundary cavity growth, the product of steady-state creep rate and rupture time stays nearly constant for a given alloy family:
>
> $$(\dot{\varepsilon}_s)^m \, t_r = C_{\text{MG}}$$
>
> where $\dot{\varepsilon}_s$ is the minimum (secondary) creep rate ($\text{h}^{-1}$), $t_r$ is time to rupture ($\text{h}$), $m \approx 0.8\text{ to }1.2$ (often taken as $m = 1.0$), and $C_{\text{MG}}$ is the dimensionless Monkman-Grant constant (typically $0.02\text{ to }0.15$ when $m = 1$; it approximates the Stage II creep strain accumulated before rupture).
>
> *(Dieter, Ch. 13; Viswanathan)*

When rupture ductility $\varepsilon_f$ drops sharply at low stresses, the **Dobes-Milicka modified Monkman-Grant relation** normalizes by fracture strain: $(\dot{\varepsilon}_s)^m t_r / \varepsilon_f = C'_{\text{MG}}$, which aligns with the **creep damage tolerance parameter** $\lambda = \varepsilon_f / (\dot{\varepsilon}_s t_r)$ used in power-plant fitness-for-service (values $\lambda \ge 2.5$ indicate creep-ductile alloys that safely redistribute local stress concentrations before cracking) *(Viswanathan)*.

![[mse-fail-06-creep-rupture-extrapolation.webp|560]]
*Iso-stress rupture-life extrapolation for $1\text{Cr-}1\text{Mo-}0.25\text{V}$ steam turbine rotor steel at $\sigma = 100\ \text{MPa}$ comparing Larson-Miller, Orr-Sherby-Dorn, and Manson-Haferd predictions anchored at $750\ ^\circ\text{C}$, $20\ \text{h}$. Worked Example 6.*

> [!example] Worked Example 6. Comparing LMP, OSD, MHP, and Monkman-Grant rupture-life predictions
> A $1\text{Cr-}1\text{Mo-}0.25\text{V}$ steam-turbine rotor steel specimen tested at $\sigma = 100\ \text{MPa}$ and $T_1 = 750\ ^\circ\text{C}$ ($1023.15\ \text{K}$) ruptures in $t_{r,1} = 20\ \text{h}$. Estimate the time to rupture $t_{r,2}$ at the same stress and $T_2 = 650\ ^\circ\text{C}$ ($923.15\ \text{K}$) using:
> (a) Larson-Miller with $C = 22$,
> (b) Orr-Sherby-Dorn with $Q_c = 460\ \text{kJ/mol}$,
> (c) Manson-Haferd with $T_a = 311\ \text{K}$ and $\log_{10} t_a = 18.0$, and
> (d) Monkman-Grant if a short-term strain measurement at $650\ ^\circ\text{C}$ and $100\ \text{MPa}$ gives $\dot{\varepsilon}_s = 1.2 \times 10^{-5}\ \text{h}^{-1}$ (with $m = 1.0$, $C_{\text{MG}} = 0.08$).
>
> **Basis:** $R = 8.314\ \text{J/(mol}\cdot\text{K)}$; $\ln(10) = 2.302585$; all temperatures in K and rupture times in hours.
>
> **(a) Larson-Miller ($C = 22$).**
>
> $$P_{\text{LM}} = T_1(C + \log_{10} t_{r,1}) = (1023.15\ \text{K})(22 + \log_{10} 20) = 1023.15(23.30103) = 23{,}840.4\ \text{K}$$
>
> $$\log_{10} t_{r,2} = \frac{P_{\text{LM}}}{T_2} - C = \frac{23{,}840.4}{923.15} - 22 = 25.8251 - 22 = 3.8251$$
>
> $$t_{r,2} = 10^{3.8251} = 6{,}685\ \text{h} \ (0.76\ \text{yr})$$
>
> **(b) Orr-Sherby-Dorn ($Q_c = 460{,}000\ \text{J/mol}$).**
>
> $$P_{\text{OSD}} = \log_{10}(20) - \frac{460{,}000}{2.302585(8.314)(1023.15)} = 1.30103 - 23.4851 = -22.1841$$
>
> $$\log_{10} t_{r,2} = P_{\text{OSD}} + \frac{460{,}000}{2.302585(8.314)(923.15)} = -22.1841 + 26.0291 = 3.8450$$
>
> $$t_{r,2} = 10^{3.8450} = 6{,}999\ \text{h} \ (0.80\ \text{yr})$$
>
> **(c) Manson-Haferd ($T_a = 311\ \text{K}$, $\log_{10} t_a = 18.0$).**
>
> $$P_{\text{MH}} = \frac{\log_{10}(20) - 18.0}{1023.15 - 311.0} = \frac{-16.69897}{712.15} = -0.023449\ \text{K}^{-1}$$
>
> $$\log_{10} t_{r,2} = 18.0 + (-0.023449)(923.15 - 311.0) = 18.0 - 14.3541 = 3.6459$$
>
> $$t_{r,2} = 10^{3.6459} = 4{,}425\ \text{h} \ (0.51\ \text{yr})$$
>
> **(d) Monkman-Grant check ($m = 1.0$, $C_{\text{MG}} = 0.08$).**
>
> $$t_{r,2} = \frac{C_{\text{MG}}}{\dot{\varepsilon}_s} = \frac{0.08}{1.2 \times 10^{-5}\ \text{h}^{-1}} = 6{,}667\ \text{h} \ (0.76\ \text{yr})$$
>
> > [!success] Answer
> > (a) LMP: **$6{,}685\ \text{h}$**; (b) OSD: **$6{,}999\ \text{h}$**; (c) MHP: **$4{,}425\ \text{h}$** (most conservative); (d) Monkman-Grant: **$6{,}667\ \text{h}$**. Notice how a $100\ ^\circ\text{C}$ drop extends life by over $200\times$, while the three TTP models diverge by roughly $1.6\times$ across a $100\ ^\circ\text{C}$ extrapolation.

---

## 7. Cumulative creep damage and the API 579-1 MPC Omega method

A utility boiler superheater tube rarely stays at its exact design temperature for 20 years. Soot buildup, ash slagging, or uneven steam flow can push local tube-metal temperature up by $25\text{ to }40\ ^\circ\text{C}$ for months at a time. Because creep rupture life falls exponentially with temperature, a few thousand hours of overheating can consume as much creep life as ten years of normal operation. Plant engineers quantify this multi-temperature damage history using **Robinson's life-fraction rule** and evaluate aged components directly using the **API 579-1 / ASME FFS-1 MPC Omega method** *(Viswanathan; API 579-1)*.

> [!tip] Quick fact
> - **Robinson's life-fraction rule** sums the fraction of rupture life used at each temperature-stress step: $D_c = \sum (t_i / t_{r,i}) \le 1.0$, with remaining life $t_{\text{rem}} = (1 - D_c)\,t_{r,\text{future}}$ *(Viswanathan)*.
> - **Rule of thumb for boiler steels:** every **$15\text{ to }20\ ^\circ\text{C}$** rise in metal temperature cuts creep-rupture life roughly in **half** *(Viswanathan)*.
> - **API 579-1 MPC Omega method** models accelerating tertiary creep as $\dot{\varepsilon} = \dot{\varepsilon}_0 \exp(\Omega \varepsilon)$, giving rupture life $t_r = \dfrac{1}{\dot{\varepsilon}_0 \Omega}$ directly from current strain rate without needing virgin-material records *(API 579-1)*.
> - **Steam-side oxide scale thickness** inside boiler tubes is an archival thermometer: thicker magnetite ($\text{Fe}_3\text{O}_4$) scale confirms higher average metal temperature over service life *(Viswanathan)*.

### 7.1 Robinson's life-fraction rule (variable stress and temperature)

> [!info] Robinson's life-fraction rule
> **Robinson's rule** (1952) is the high-temperature creep analogue of Palmgren-Miner's rule in fatigue. If a component operates for durations $t_1, t_2, \dots, t_k$ at distinct stress-temperature states whose constant-condition rupture lives are $t_{r,1}, t_{r,2}, \dots, t_{r,k}$, cumulative creep damage $D_c$ is:
>
> $$D_c = \sum_{i=1}^{k} \frac{t_i}{t_{r,i}} \qquad \text{(rupture predicted at } D_c = 1.0\text{)}$$
>
> Remaining service life at a future operating condition with rupture life $t_{r,\text{future}}$ is:
>
> $$t_{\text{rem}} = (1 - D_c)\,t_{r,\text{future}}$$
>
> *(Viswanathan; Dieter, Ch. 13)*

Robinson's rule tracks temperature excursions accurately for ferritic Cr-Mo steels, though large stress changes can shift the actual rupture sum $D_c$ between $0.7$ and $1.3$. In power-plant boiler assessments, engineers pair Robinson's rule with **steam-side oxide-scale thickness** measurements (using parabolic oxidation kinetics to back-calculate the effective operating metal temperature when thermocouple logs are incomplete) and **ASTM E1351 field replication** (Section 5) to verify actual microstructural damage *(Viswanathan)*.

### 7.2 API 579-1 / ASME FFS-1 MPC Omega method

For aged refinery furnace tubes and steam headers whose early operating history is unknown, the **Materials Properties Council (MPC) Omega method** standardized in **API 579-1/ASME FFS-1 Part 10** avoids guessing past temperatures by modeling tertiary creep acceleration directly from the material's current strain-rate behavior *(API 579-1)*:

$$\dot{\varepsilon} = \dot{\varepsilon}_0 \exp(\Omega \varepsilon)$$

where $\dot{\varepsilon}_0$ is the reference initial creep strain rate ($\text{h}^{-1}$) at the current stress and temperature, $\varepsilon$ is accumulated true creep strain, and $\Omega$ is the dimensionless **creep damage acceleration parameter** (typically $\Omega \approx 15\text{ to }40$ for Cr-Mo and austenitic steels; higher $\Omega$ means faster tertiary acceleration and lower creep ductility).

Separating variables and integrating from $\varepsilon = 0$ at $t = 0$ to strain $\varepsilon$ at time $t$ gives:

$$\int_0^\varepsilon e^{-\Omega \varepsilon'}\,d\varepsilon' = \int_0^t \dot{\varepsilon}_0\,dt' \qquad \Longrightarrow \qquad t(\varepsilon) = \frac{1 - e^{-\Omega \varepsilon}}{\dot{\varepsilon}_0 \Omega}$$

Solving for strain as a function of time gives the tertiary creep curve:

$$\varepsilon(t) = -\frac{1}{\Omega}\ln\left(1 - \dot{\varepsilon}_0 \Omega t\right)$$

Because $e^{-\Omega \varepsilon_r} \ll 1$ at rupture (for instance, with $\Omega = 22$ and $\varepsilon_r = 0.20$, $e^{-4.4} = 0.012$), the **MPC Omega rupture life** simplifies to the closed-form asymptote:

$$t_r \approx \frac{1}{\dot{\varepsilon}_0 \Omega} \qquad \text{and remaining life after strain }\varepsilon\text{ is}\qquad t_{\text{rem}} = \frac{e^{-\Omega \varepsilon}}{\dot{\varepsilon}_0 \Omega} = t_r - t(\varepsilon)$$

![[mse-fail-07-robinson-and-omega-life.webp|600]]
*Quantitative high-temperature life assessment: (a) exponential drop in T22 superheater rupture life across a $+35\ ^\circ\text{C}$ overheat excursion (Robinson's rule), and (b) API 579-1 MPC Omega tertiary creep curve approaching the rupture asymptote $t_r = 1/(\dot{\varepsilon}_0 \Omega)$. Worked Example 7.*

> [!example] Worked Example 7. Superheater tube remaining life by Robinson's rule and MPC Omega
> **(a) Robinson's rule:** A $2.25\text{Cr-}1\text{Mo}$ (ASTM A213 T22) boiler superheater tube runs at constant hoop stress where its Larson-Miller parameter is $P_{\text{LM}} = 20{,}500\ \text{K}$ ($C = 20$). It operated at its normal design metal temperature of $540\ ^\circ\text{C}$ ($813.15\ \text{K}$) for $t_1 = 45{,}000\ \text{h}$, then suffered a firing upset at $575\ ^\circ\text{C}$ ($848.15\ \text{K}$) for $t_2 = 3{,}500\ \text{h}$ before sootblowers restored normal temperature. Compute the cumulative creep damage $D_c$ and remaining life $t_{\text{rem}}$ at $540\ ^\circ\text{C}$.
> **(b) MPC Omega check:** A companion refinery heater tube evaluated under API 579-1 has $\dot{\varepsilon}_0 = 8.0 \times 10^{-7}\ \text{h}^{-1}$ and $\Omega = 22.0$ at service conditions. Compute its rupture life $t_r$ and the operating time required to reach $2\%$ creep strain ($\varepsilon = 0.02$).
>
> **Basis:** $t_r = 10^{P_{\text{LM}}/T - C}$; $D_c = t_1/t_{r,1} + t_2/t_{r,2}$; $t_{\text{rem}} = (1 - D_c)t_{r,1}$; MPC Omega $t_r = 1/(\dot{\varepsilon}_0 \Omega)$ and $t(\varepsilon) = (1 - e^{-\Omega \varepsilon})/(\dot{\varepsilon}_0 \Omega)$.
>
> **(a) Rupture lives and Robinson life fractions.**
>
> At $540\ ^\circ\text{C}$ ($813.15\ \text{K}$):
>
> $$t_{r,1} = 10^{20{,}500 / 813.15 - 20} = 10^{5.2106} = 162{,}406\ \text{h} \ (18.54\ \text{yr})$$
>
> At $575\ ^\circ\text{C}$ ($848.15\ \text{K}$):
>
> $$t_{r,2} = 10^{20{,}500 / 848.15 - 20} = 10^{4.1702} = 14{,}800\ \text{h} \ (1.69\ \text{yr})$$
>
> Notice that a $+35\ ^\circ\text{C}$ excursion accelerates creep damage by $162{,}406 / 14{,}800 = 11.0\times$.
>
> $$D_1 = \frac{45{,}000\ \text{h}}{162{,}406\ \text{h}} = 0.2771 \qquad D_2 = \frac{3{,}500\ \text{h}}{14{,}800\ \text{h}} = 0.2365$$
>
> $$D_c = 0.2771 + 0.2365 = 0.5136$$
>
> $$t_{\text{rem}} = (1 - 0.5136)(162{,}406\ \text{h}) = 78{,}998\ \text{h} \ (9.02\ \text{yr})$$
>
> **(b) API 579-1 MPC Omega rupture life and time to 2% strain.**
>
> $$t_r = \frac{1}{\dot{\varepsilon}_0 \Omega} = \frac{1}{(8.0 \times 10^{-7}\ \text{h}^{-1})(22.0)} = 56{,}818\ \text{h} \ (6.49\ \text{yr})$$
>
> $$t(0.02) = \frac{1 - e^{-22.0(0.02)}}{(8.0 \times 10^{-7}\ \text{h}^{-1})(22.0)} = (1 - e^{-0.44})(56{,}818\ \text{h}) = 0.3560(56{,}818\ \text{h}) = 20{,}225\ \text{h}$$
>
> > [!success] Answer
> > (a) $D_c = 0.514$ (just $3{,}500\ \text{h}$ of $+35\ ^\circ\text{C}$ overheat consumed $23.7\%$ of total life, nearly equal to $45{,}000\ \text{h}$ of normal operation), so $t_{\text{rem}} = 79{,}000\ \text{h}$ ($9.0\ \text{yr}$) at $540\ ^\circ\text{C}$; (b) $t_r = 56{,}818\ \text{h}$ ($6.49\ \text{yr}$), and the tube reaches $2\%$ strain at $20{,}225\ \text{h}$ ($35.6\%$ of rupture life).

---

## 8. Self-checks

> [!question]- 1. A broken drive shaft shows 12 ratchet marks spaced around a sharp shoulder fillet and a circular rough final-fracture zone centered in the middle of the cross-section. What loading mode and stress condition caused this failure?
> > [!success]- Answer
> > **Rotating bending fatigue under high stress concentration ($K_t$)** (and moderate-to-high nominal stress, depending on the central zone diameter). Ratchet marks form where multiple perimeter origins coalesce, and a concentric central final-fracture zone is the signature of rotating bending with uniform circumferential stress concentration.

> [!question]- 2. On a brittle fractured steel plate, macroscopic chevron markings point to the left, while an SEM micrograph of a cleavage facet shows river patterns merging toward the right. Do these two clues agree or contradict each other?
> > [!success]- Answer
> > **They agree.** Macroscopic chevron V-apexes point **upstream (back toward the origin)**, placing the origin on the left; microscopic cleavage river steps merge **downstream (in the direction of crack propagation)**, which confirms that the crack traveled from left to right.

> [!question]- 3. Why must a metallographic specimen be inspected in the as-polished (unetched) condition before applying 2% Nital?
> > [!success]- Answer
> > Chemical etching attacks grain boundaries and widens micro-defects. Inspecting as-polished first allows clear identification of nonmetallic inclusions ($\text{MnS}$, oxides), graphite morphology in cast irons, microcracks, and fine creep voids without etching artifacts or over-darkening.

> [!question]- 4. A welded AISI 304 stainless piping spool develops leaking cracks $4\ \text{mm}$ parallel to the weld bead after exposure to mildly acidic condensate. Metallography shows continuous intergranular cracking only in that narrow band. Name the failure mechanism and why it did not occur in the weld metal itself.
> > [!success]- Answer
> > **Weld-HAZ sensitization (weld decay).** During welding, the band $3\text{ to }5\ \text{mm}$ from the fusion line cooled slowly through $450\text{ to }850\ ^\circ\text{C}$, precipitating $\text{Cr}_{23}\text{C}_6$ along grain boundaries and depleting adjacent Cr below $12\text{ wt\%}$. The weld metal cooled too fast (or contained controlled $\delta$-ferrite and low carbon) to sensitize.

> [!question]- 5. A ferritic steel component has $P_{\text{LM}} = 20{,}000\ \text{K}$ ($C = 20$) at its design stress. Compare its rupture life at $800\ \text{K}$ ($527\ ^\circ\text{C}$) versus $830\ \text{K}$ ($557\ ^\circ\text{C}$).
> > [!success]- Answer
> > At $800\ \text{K}$: $t_r = 10^{20{,}000/800 - 20} = 10^{5.00} = 100{,}000\ \text{h}$.
> > At $830\ \text{K}$: $t_r = 10^{20{,}000/830 - 20} = 10^{4.0964} = 12{,}485\ \text{h}$.
> > A $+30\ ^\circ\text{C}$ rise cuts creep life by a factor of **$8.0\times$** (consistent with halving every $10\text{ to }15\ ^\circ\text{C}$).

> [!question]- 6. A boiler tube runs $30{,}000\ \text{h}$ at a condition where $t_{r,1} = 100{,}000\ \text{h}$ and $2{,}000\ \text{h}$ at an overheat condition where $t_{r,2} = 5{,}000\ \text{h}$. How many hours remain if it returns to Condition 1?
> > [!success]- Answer
> > By Robinson's rule, $D_c = 30{,}000/100{,}000 + 2{,}000/5{,}000 = 0.30 + 0.40 = 0.70$. Remaining life at Condition 1 is $t_{\text{rem}} = (1 - 0.70)(100{,}000\ \text{h}) = \mathbf{30{,}000\ \text{h}}$.

> [!question]- 7. An API 579-1 MPC Omega evaluation gives $\dot{\varepsilon}_0 = 5.0 \times 10^{-7}\ \text{h}^{-1}$ and $\Omega = 25$. What is the estimated creep-rupture life $t_r$?
> > [!success]- Answer
> > $t_r = \dfrac{1}{\dot{\varepsilon}_0 \Omega} = \dfrac{1}{(5.0 \times 10^{-7}\ \text{h}^{-1})(25)} = \mathbf{80{,}000\ \text{h}}$ ($9.13\ \text{yr}$).

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Macro- and microfractography identification
- **Spot it:** asks to match fracture appearance (cup-and-cone, $45^\circ$ helix, $90^\circ$ flat shear, beachmarks, ratchet marks, chevron V's, dimples, river patterns, rock-candy facets, striations) to loading mode or fracture mechanism.
- **3-Minute Steps:**
  1. Separate **scale**: macroscopic (beachmarks, ratchet marks, chevrons, shear lips) vs. SEM microscopic (dimples, cleavage rivers, rock-candy intergranular, striations).
  2. Check **torsion ductility**: ductile = flat $90^\circ$ shear plane; brittle = $45^\circ$ helical tension plane.
  3. Check **directionality**: chevrons point *back* to origin; river steps merge *forward* with crack travel.
- **Traps & conventions:** beachmarks are NOT single load cycles (striations are); high ratchet-mark count indicates high $K_t$ rather than high nominal stress alone.
- **Sanity check:** a smooth zone covering 85 % of a shaft cross-section means low nominal stress, because the crack grew almost all the way through before $K_I$ reached $K_{Ic}$.

### Pattern 2: Forensic LEFM and Paris-law striation back-calculation
- **Spot it:** gives $K_{Ic}$, $Y$, and measured final-fracture crack depth $a_c$ (or SEM striation spacing $s$ with Paris $C, m$), asking for nominal stress $\sigma_{\text{nom}}$, $\Delta K$, or remaining cycles.
- **3-Minute Steps:**
  1. Convert $a_c$ or $a_i$ to **meters** and $s$ to **m/cycle** ($1\ \mu\text{m} = 10^{-6}\ \text{m}$).
  2. For fast-fracture stress: $\sigma_{\text{nom}} = K_{Ic} / (Y\sqrt{\pi a_c})$.
  3. For striation spacing: $\Delta K = (s/C)^{1/m}$, then $\Delta\sigma = \Delta K / (Y\sqrt{\pi a_i})$.
- **Traps & conventions:** forgetting $\pi$ inside the radical, or leaving $a$ in mm while $K_{Ic}$ is in $\text{MPa}\sqrt{\text{m}}$.
- **Sanity check:** $\sigma_{\text{nom}}$ for a fatigue failure must be below $\sigma_y$ (usually $0.2\,\sigma_y$ to $0.6\,\sigma_y$).

### Pattern 3: Creep mechanism and grain-size scaling
- **Spot it:** asks which creep regime applies at given $\sigma/G$ and $T/T_m$, or how changing grain diameter $d$ changes creep rate vs. yield strength.
- **3-Minute Steps:**
  1. Check homologous temperature $T/T_m$ in **kelvins** ($> 0.4$ for creep).
  2. Match exponent: dislocation climb ($n = 3\text{ to }8$, weak $d$ dependence), Nabarro-Herring ($n = 1$, $\dot{\varepsilon} \propto d^{-2}$), Coble ($n = 1$, $\dot{\varepsilon} \propto d^{-3}$).
  3. Ratio rates: $\dot{\varepsilon}_2 / \dot{\varepsilon}_1 = (d_1 / d_2)^p$ with $p = 2$ (NH) or $p = 3$ (Coble).
- **Traps & conventions:** using ${}^\circ\text{C}$ instead of K for $T/T_m$; confusing Hall-Petch (fine grains = stronger at low $T$) with creep (coarse grains = stronger at high $T$).
- **Sanity check:** doubling grain size cuts Nabarro-Herring rate by $4\times$ and Coble rate by $8\times$.

### Pattern 4: Time-temperature creep extrapolation
- **Spot it:** gives test temperature $T_1$ and rupture time $t_{r,1}$ (at fixed stress) and asks for rupture life $t_{r,2}$ at lower temperature $T_2$ (or vice versa).
- **3-Minute Steps:**
  1. Convert all temperatures to **K** ($T_{\text{K}} = T_{{}^\circ\text{C}} + 273.15$) and times to **hours**.
  2. Compute the constant parameter at state 1: $P_{\text{LM}} = T_1(C + \log_{10} t_{r,1})$ (or $P_{\text{OSD}}$ with $2.3026 R T$).
  3. Invert at state 2: $t_{r,2} = 10^{P_{\text{LM}}/T_2 - C}$.
  4. If $\dot{\varepsilon}_s$ is given instead of $T_1$, use Monkman-Grant: $t_r = C_{\text{MG}} / (\dot{\varepsilon}_s)^m$.
- **Traps & conventions:** mixing natural log ($\ln$) and base-10 log ($\log_{10}$); forgetting to add $273.15$ to ${}^\circ\text{C}$; using ${}^\circ\text{R}$ with a kelvin $P_{\text{LM}}$.
- **Sanity check:** lowering temperature by $15\text{ to }20\ ^\circ\text{C}$ should roughly double $t_r$; lowering by $100\ ^\circ\text{C}$ increases $t_r$ by $100\times$ to $500\times$.

### Pattern 5: Cumulative creep damage (Robinson's rule) and MPC Omega
- **Spot it:** gives two or more temperature-duration stages for a boiler tube or turbine rotor, or gives $\dot{\varepsilon}_0$ and $\Omega$ from API 579-1.
- **3-Minute Steps:**
  1. Find constant-condition rupture life $t_{r,i}$ for each temperature stage via LMP (or read from table).
  2. Sum life fractions $D_c = \sum t_i / t_{r,i}$.
  3. Remaining life at future stage $j$: $t_{\text{rem}} = (1 - D_c) t_{r,j}$.
  4. For MPC Omega: $t_r = 1/(\dot{\varepsilon}_0 \Omega)$ and $t(\varepsilon) = (1 - e^{-\Omega\varepsilon})/(\dot{\varepsilon}_0 \Omega)$.
- **Traps & conventions:** subtracting hours directly ($t_{r,1} - t_1 - t_2$) instead of summing dimensionless life fractions $t_i / t_{r,i}$; entering $\varepsilon$ as $2$ instead of $0.02$ in $e^{-\Omega\varepsilon}$.
- **Sanity check:** $D_c$ must lie between $0$ and $1$ for an unbroken component; if $D_c \ge 1$, rupture is already predicted.

---

## Appendix A. Formula sheet

| Quantity | Formula | Symbols and units |
|---|---|---|
| **Mode I stress intensity & critical flaw** | $K_I = Y\sigma\sqrt{\pi a}$, $\quad a_c = \dfrac{1}{\pi}\left(\dfrac{K_{Ic}}{Y\sigma}\right)^2$ | $K_I, K_{Ic}$ ($\text{MPa}\sqrt{\text{m}}$), $\sigma$ ($\text{MPa}$), $a$ ($\text{m}$), $Y$ (dimensionless) |
| **Plane-strain thickness criterion** | $B \ge 2.5\left(\dfrac{K_{Ic}}{\sigma_y}\right)^2$ | $B$ ($\text{m}$), $K_{Ic}$ ($\text{MPa}\sqrt{\text{m}}$), $\sigma_y$ ($\text{MPa}$) |
| **Paris law & SEM striation inversion** | $s \approx \dfrac{da}{dN} = C(\Delta K)^m$, $\quad \Delta K = \left(\dfrac{s}{C}\right)^{1/m}$ | $s$ ($\text{m/cycle}$), $\Delta K$ ($\text{MPa}\sqrt{\text{m}}$), $C, m$ (material constants) |
| **Paris remaining cycles ($m \ne 2$)** | $N_{\text{rem}} = \dfrac{a_c^{1-m/2} - a_i^{1-m/2}}{(1-m/2)\,C\,(Y\Delta\sigma\sqrt{\pi})^m}$ | $a_i, a_c$ ($\text{m}$), $\Delta\sigma$ ($\text{MPa}$), $N_{\text{rem}}$ (cycles) |
| **ASTM E112 grain size (intercept)** | $\bar{L} = \dfrac{L_{\text{total}}}{M P}$, $\quad G = -6.643856\log_{10}(\bar{L}_{\text{mm}}) - 3.288$ | $\bar{L}_{\text{mm}}$ ($\text{mm}$), $M$ (magnification), $P$ (intercepts), $G$ (ASTM no.) |
| **IIW carbon equivalent** | $\text{CE}_{\text{IIW}} = \text{C} + \dfrac{\text{Mn}}{6} + \dfrac{\text{Cr}+\text{Mo}+\text{V}}{5} + \dfrac{\text{Ni}+\text{Cu}}{15}$ | Element compositions in $\text{wt\%}$; $> 0.45\text{ wt\%}$ high cold-cracking risk |
| **Diffusional creep grain scaling** | $\dot{\varepsilon}_{\text{NH}} \propto \dfrac{\sigma}{d^2}$, $\quad \dot{\varepsilon}_{\text{Coble}} \propto \dfrac{\sigma}{d^3}$ | $\dot{\varepsilon}$ ($\text{s}^{-1}$ or $\text{h}^{-1}$), $d$ (grain diameter, $\text{m}$ or $\mu\text{m}$) |
| **Larson-Miller parameter (LMP)** | $P_{\text{LM}} = T\,(C + \log_{10} t_r)$ | $T$ ($\text{K}$), $t_r$ ($\text{h}$), $C \approx 20$ (steels) |
| **Orr-Sherby-Dorn parameter (OSD)** | $P_{\text{OSD}} = \log_{10} t_r - \dfrac{Q_c}{2.3026 R T}$ | $Q_c$ ($\text{J/mol}$), $R = 8.314\ \text{J/(mol}\cdot\text{K)}$, $T$ ($\text{K}$), $t_r$ ($\text{h}$) |
| **Manson-Haferd parameter (MHP)** | $P_{\text{MH}} = \dfrac{\log_{10} t_r - \log_{10} t_a}{T - T_a}$ | $T, T_a$ ($\text{K}$), $t_r, t_a$ ($\text{h}$) |
| **Monkman-Grant relation** | $(\dot{\varepsilon}_s)^m\,t_r = C_{\text{MG}}$ | $\dot{\varepsilon}_s$ ($\text{h}^{-1}$), $t_r$ ($\text{h}$), $m \approx 1.0$, $C_{\text{MG}}$ (strain) |
| **Robinson life-fraction rule** | $D_c = \sum_i \dfrac{t_i}{t_{r,i}} \le 1.0$, $\quad t_{\text{rem}} = (1 - D_c)t_{r,\text{future}}$ | $t_i, t_{r,i}, t_{\text{rem}}$ ($\text{h}$), $D_c$ (dimensionless) |
| **API 579-1 MPC Omega method** | $\dot{\varepsilon} = \dot{\varepsilon}_0 e^{\Omega \varepsilon}$, $\quad t_r \approx \dfrac{1}{\dot{\varepsilon}_0 \Omega}$, $\quad t(\varepsilon) = \dfrac{1 - e^{-\Omega \varepsilon}}{\dot{\varepsilon}_0 \Omega}$ | $\dot{\varepsilon}_0$ ($\text{h}^{-1}$), $\Omega$ (dimensionless), $\varepsilon$ (true strain, decimal) |

---

## Appendix B. Board traps

1. **Beachmarks vs. striations:** beachmarks are macroscopic arrest lines visible to the naked eye (each spanning thousands of cycles); striations are microscopic SEM ridges where one striation equals one load cycle.
2. **Chevron arrows vs. river patterns:** macroscopic chevron V's point *backward* toward the origin; microscopic cleavage river steps merge *forward* in the direction of crack propagation.
3. **Torsion fracture angle reversal:** a ductile shaft in torsion breaks flat at $90^\circ$ (maximum shear plane $\tau_{\max}$), whereas a brittle shaft breaks along a $45^\circ$ helix (maximum principal tensile plane $\sigma_1$).
4. **Mating broken halves:** pressing two fractured pieces together to check alignment smears striations, crushes cleavage facets, and ruins SEM evidence.
5. **Etching before unetched inspection:** etching first hides or distorts nonmetallic inclusions, porosity, graphite, and early creep voids; always examine as-polished first.
6. **Dry abrasive sectioning:** cutting a steel specimen without flood coolant creates artificial untempered martensite ("cut burn") that looks identical to service grinding burn.
7. **Grain size at low vs. high temperature:** fine grains improve room-temperature yield strength (Hall-Petch, $d^{-1/2}$) and toughness, but worsen high-temperature creep resistance (Nabarro-Herring $d^{-2}$, Coble $d^{-3}$, and grain-boundary sliding).
8. **Celsius vs. Kelvin in creep parameters:** homologous temperature $T/T_m$, Larson-Miller $P_{\text{LM}}$, Orr-Sherby-Dorn $P_{\text{OSD}}$, and Manson-Haferd $P_{\text{MH}}$ all require **absolute temperature** (K or ${}^\circ\text{R}$), never ${}^\circ\text{C}$.
9. **Natural log vs. base-10 log in LMP and OSD:** $P_{\text{LM}} = T(C + \log_{10} t_r)$ uses **base-10 logarithm** ($\log_{10}$); using $\ln$ produces errors of several orders of magnitude. Similarly, OSD divides $Q_c / (RT)$ by $\ln(10) \approx 2.3026$.
10. **Subtracting overheat hours directly:** under Robinson's rule, $3{,}500\ \text{h}$ at $+35\ ^\circ\text{C}$ does not simply subtract $3{,}500\ \text{h}$ from a $162{,}000\ \text{h}$ design life; it consumes a dimensionless life fraction $t_2/t_{r,2} = 0.237$ and erases nearly $38{,}400\ \text{h}$ of equivalent normal-temperature life.
11. **Percent vs. decimal strain in MPC Omega:** $\varepsilon$ in $e^{-\Omega\varepsilon}$ must be entered as a decimal ($2\% = 0.02$), not as $2.0$.
12. **Extrapolating across phase changes:** applying LMP or OSD across a temperature where carbides spheroidize, $\sigma$-phase precipitates, or $\gamma'$ dissolves invalidates the master curve.

---

## Appendix C. Source index

### Authoritative textbooks and standards

| Source | Scope in this reading pack | Sections |
|---|---|---|
| **ASM Handbook, Vol. 11: Failure Analysis and Prevention** (ASM International, 2021) | Failure investigation methodology, shaft fatigue macrofractography, grinding burn, weld HAZ cracking, SCC, hydrogen embrittlement | Sections 1, 4 |
| **ASM Handbook, Vol. 12: Fractography** (ASM International, 2024) | Macrofractography (chevrons, beachmarks, ratchet marks), SEM microfractography (MVC dimples, cleavage river patterns, intergranular facets, fatigue striations) | Sections 1, 2 |
| **ASM Handbook, Vol. 9: Metallography and Microstructures** (ASM International, 2004) | Specimen preparation, mounting, grinding, polishing, optical microscopy | Section 3 |
| **Hertzberg, Vinci, and Hertzberg**, *Deformation and Fracture Mechanics of Engineering Materials* (5th ed.) | LEFM back-calculation, Paris-law striation spacing, cleavage river steps, Ashby maps | Sections 1, 2, 5 |
| **Dieter**, *Mechanical Metallurgy* (3rd ed.), Ch. 7, 12, 13 | Fracture micromechanisms, dislocation climb, Nabarro-Herring and Coble creep, $w$- and $r$-type cavitation, TTP models, Monkman-Grant | Sections 2, 5, 6, 7 |
| **Viswanathan**, *Damage Mechanisms and Life Assessment of High-Temperature Components* (ASM International) | Field replication, Neubauer-Wedel Classes 1 to 5, Type IV HAZ creep, LMP/OSD/MHP extrapolation, Robinson's rule, oxide-scale thermometry | Sections 3, 4, 5, 6, 7 |
| **ASTM E3, E112, E139, E407, E1351, E2332** | Standard practices for metallographic preparation (E3), grain size (E112), creep-rupture testing (E139), microetching (E407), field replication (E1351), and failure investigation (E2332) | Sections 1, 3, 6 |
| **API 579-1 / ASME FFS-1 (Part 10) & API RP 941** | MPC Omega creep remaining-life method (API 579-1) and Nelson curves for high-temperature hydrogen attack (API RP 941) | Sections 4, 7 |

### Vault coherence links

- [[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]] (AISI-SAE grades 4140/4340, IIW carbon equivalent, Brinell-to-UTS correlation, stainless sensitization and Schaeffler map).
- [[Engineering Materials and Corrosion]] (eight forms of corrosion, chloride SCC, intergranular corrosion, hydrogen embrittlement, passivation).
- [[Mechanical Properties, Dislocations and Strengthening]] (LEFM $K_{Ic}$ and plane-strain criterion, Paris fatigue law, basic three-stage creep, Norton law, Hall-Petch strengthening, and introductory Larson-Miller).
- [[Phase Diagrams, Phase Transformations and Heat Treatment]] ($A_1/A_3$ critical temperatures, pearlite, bainite, martensite, tempering, and austenitizing).

### Figure manifest

| Figure | File in `Images/` | Section | Basis and content |
|---|---|---|---|
| Fig. 1 | `mse-fail-01-shaft-macrofractography.webp` | Section 1 | Six-panel diagnostic shaft macrofractography atlas (unidirectional/reversed/rotating bending, ratchet marks, ductile $90^\circ$ vs. brittle $45^\circ$ torsion). |
| Fig. 2 | `mse-fail-02-sem-microfractography-modes.webp` | Section 2 | Four-panel SEM microfractography atlas (equiaxed/parabolic dimples, cleavage river patterns, intergranular rock-candy facets, and fatigue striations). |
| Fig. 3 | `mse-fail-03-metallography-and-replication-workflow.webp` | Section 3 | Side-by-side workflow of ASTM E3/E407 laboratory metallography vs. ASTM E1351 non-destructive field replication. |
| Fig. 4 | `mse-fail-04-microstructural-failure-signatures.webp` | Section 4 | Four-panel cross-section schematic of chloride SCC, weld-HAZ sensitization, grinding burn white/dark layers, and Type IV HAZ creep cracking. |
| Fig. 5 | `mse-fail-05-ashby-map-and-neubauer-cavitation.webp` | Section 5 | Two-panel creep reference: schematic Ashby deformation mechanism map ($\sigma/G$ vs. $T/T_m$) and Neubauer-Wedel replication Classes 1 to 5. |
| Fig. 6 | `mse-fail-06-creep-rupture-extrapolation.webp` | Section 6 | Python-plotted iso-stress extrapolation ($550\text{ to }760\ ^\circ\text{C}$) comparing LMP, OSD, and MHP for $1\text{Cr-}1\text{Mo-}0.25\text{V}$ rotor steel (Worked Example 6). |
| Fig. 7 | `mse-fail-07-robinson-and-omega-life.webp` | Section 7 | Python-plotted T22 superheater temperature sensitivity (Robinson's rule) and API 579-1 MPC Omega tertiary creep curve (Worked Example 7). |
