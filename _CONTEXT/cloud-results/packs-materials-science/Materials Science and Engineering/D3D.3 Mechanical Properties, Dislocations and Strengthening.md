---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Material properties & testing"
subtopic:
  - Mechanical properties
  - "Hardness & destructive testing"
concepts:
  - Engineering and true stress-strain, necking, ductility, resilience and toughness
  - Brinell, Rockwell, Vickers, Knoop, Shore and Mohs hardness
  - Charpy and Izod impact tests, ductile-to-brittle transition temperature
  - Ductile and brittle fracture, stress concentration, Griffith criterion, fracture toughness
  - Fatigue, S-N curve, endurance limit, Goodman relation, Paris law
  - Creep, Larson-Miller parameter, stress rupture
  - Slip systems, critical resolved shear stress, Schmid's law, twinning
  - Strengthening by grain size (Hall-Petch), solid solution, strain hardening
  - Recovery, recrystallization, grain growth, cold and hot working
sources:
  - "Callister and Rethwisch, Materials Science and Engineering: An Introduction, chapters on Mechanical Properties of Metals, Dislocations and Strengthening Mechanisms, and Failure"
  - "Askeland, The Science and Engineering of Materials, chapters on Mechanical Properties, Strain Hardening and Annealing, and Fracture, Fatigue and Creep"
  - "Smith and Hashemi, Foundations of Materials Science and Engineering"
  - "Faires, Design of Machine Elements, materials chapter"
status: unread
board-subject: MD
tags:
  - materials-science
  - mechanical-properties
  - hardness
  - fatigue
  - creep
  - strengthening
semester: 3rd Year - 2nd Semester
---

# Mechanical Properties, Dislocations and Strengthening

> [!abstract] Overview
> - **Section 1:** the tensile test read as a materials property: engineering and true stress and strain, necking, ductility, resilience and toughness, with the typical values the board quotes.
> - **Section 2:** hardness: Brinell, Rockwell, Vickers, Knoop, Shore and Mohs, and the hardness-to-strength relation.
> - **Sections 3 and 4:** impact testing and the ductile-to-brittle transition, then fracture: ductile and brittle surfaces, stress concentration, the Griffith criterion and fracture toughness.
> - **Sections 5 and 6:** fatigue (S-N curve, endurance limit, mean stress, crack growth) and creep (three stages, Arrhenius rate, Larson-Miller).
> - **Section 7:** plastic deformation at the crystal level: slip, slip systems, Schmid's law and twinning.
> - **Sections 8 and 9:** the strengthening mechanisms (grain size, solid solution, strain hardening) and what annealing does to a cold-worked metal (recovery, recrystallization, grain growth).
> - **Worked examples:** fourteen, every number recomputed in Python.

**Sources.** Callister and Rethwisch, *Materials Science and Engineering: An Introduction*, cited *(Callister, Mechanical Properties)*, *(Callister, Strengthening)* and *(Callister, Failure)* by chapter title. Askeland, *The Science and Engineering of Materials*, cited *(Askeland, Mechanical Properties)*, *(Askeland, Strain Hardening)* and *(Askeland, Fracture)*. Smith and Hashemi, *Foundations of Materials Science and Engineering*, cited *(Smith and Hashemi)*. Faires, *Design of Machine Elements*, materials chapter, cited *(Faires, Materials)* for the definitions the Philippine board follows. Chapter numbers and page numbers vary with the edition and are not given. Property values are commonly printed textbook values, rounded; the books differ in the third digit. Worked examples are board-style problems built on the relations of the section they sit in.

**How to read this pack.** Sections 1 to 4 are the mechanical tests and what they measure; Sections 5 and 6 cover failure under repeated and sustained load; Sections 7 to 9 explain why metals deform the way they do and how that is controlled. Most board items are identification (which test, which property, which treatment); the calculations fall into a few types, each collected in the Solving Guide: true stress and strain, hardness numbers, Charpy energy, critical flaw size, S-N and Goodman, creep rate and Larson-Miller, Schmid factor, Hall-Petch, percent cold work, and recrystallization temperature. The stress-strain basics (Hooke's law, offset yield, factor of safety) are in [[D3B.2 Stress, Strain and Mechanical Properties]]; this pack adds what the materials side needs on top of them. The dislocation itself is described in [[D3D.2 Imperfections and Diffusion in Solids]], and the heat treatments that use these mechanisms (hardening, tempering, precipitation hardening) are in [[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]].

**Assumed background.** Crystal structures, close-packed planes and directions, and Miller indices ([[D3D.1 Atomic Structure, Bonding and Crystallography]]); edge and screw dislocations, the Burgers vector, grain boundaries and the ASTM grain size number ([[D3D.2 Imperfections and Diffusion in Solids]]); stress, strain and Hooke's law ([[D3B.2 Stress, Strain and Mechanical Properties]]); the logarithm and exponential functions ([[M1C.0 Course Overview]] for the chemistry background).

---

## 1. The tensile test as a materials property

A standard specimen is pulled at a slow, steady rate while the load and the extension of a gauge length are recorded. The result is the engineering stress-strain curve; the definitions and the named points (proportional limit, elastic limit, yield, ultimate, rupture) are in [[D3B.2 Stress, Strain and Mechanical Properties#7. The tensile test and the stress-strain diagram|Section 7 of D3B.2]]. This section adds the **materials** viewpoint: why the curves differ between material classes, what the true curve is, and which numbers describe a material rather than a specimen.

![[4.3-02-material-curve-shapes.png|640]]
*Tensile curves of the four classes the board contrasts: a ductile steel with a yield point, an aluminium alloy with none, gray cast iron, and glass (schematic). Callister, Mechanical Properties; Askeland, Mechanical Properties.*

> [!tip] Quick fact
> - **Stiffness** (resistance to elastic deformation) is the modulus $E$, set by the **bonding**, not by heat treatment or alloying. Steel is stiff at 207 GPa whether it is soft or hardened *(Faires, Materials)*.
> - **Strength** (stress to cause plastic flow or fracture) is structure-sensitive: it changes with grain size, cold work, alloying and heat treatment.
> - **Ductility** is the plastic strain at fracture; **malleability** is the ability to be hammered or rolled into sheet; **plasticity** is permanent deformation without fracture; **brittleness** is fracture with no appreciable deformation.
> - **Elasticity** is the ability to return to the original shape on unloading; a material may be elastic but not linear (rubber).
> - A rule of thumb: a metal with **less than about 5 % elongation** in a tensile test is regarded as brittle *(Faires, Materials)*.

### 1.1 Typical elastic constants

| Material | $E$, GPa | $E$, $10^6$ psi | Poisson's ratio $\nu$ |
|---|---|---|---|
| Steel (all grades) | 207 | 30 | 0.30 |
| Gray cast iron | 70 to 140 | 10 to 20 | 0.25 to 0.27 |
| Copper | 110 | 16 | 0.34 |
| Brass (70-30) | 97 | 14 | 0.34 |
| Titanium | 107 | 15.5 | 0.34 |
| Aluminium | 69 | 10 | 0.33 |
| Magnesium | 45 | 6.5 | 0.29 |
| Tungsten | 407 | 59 | 0.28 |

*(rounded textbook values; Callister, Mechanical Properties; Faires, Materials)*

The board quotes the modulus of ordinary steel as 28 to 31 million psi (29 to 30 is the usual design value) and Poisson's ratio as 0.27 to 0.30 for steel, 0.25 to 0.27 for cast iron, 0.30 to 0.33 for aluminium and titanium, and 0.35 to 0.45 for materials such as lead and many polymers *(Faires, Materials)*. For an isotropic solid $\nu$ lies between 0 and 0.5; $\nu=0.5$ means no volume change in the elastic range.

### 1.2 Engineering and true stress and strain

The engineering quantities divide by the **original** area $A_0$ and length $L_0$. Once the specimen starts to neck, these no longer describe what the metal itself experiences, because the area at the neck is smaller than $A_0$. The **true** quantities use the instantaneous area $A$ and length $L$.

> [!info] True stress and true strain
> **True stress** is the load divided by the instantaneous cross-sectional area; **true strain** is the integral of $dL/L$:
>
> $$\sigma_T=\frac{F}{A}\qquad \varepsilon_T=\ln\frac{L}{L_0}=\ln\frac{A_0}{A}$$
>
> Up to the onset of necking the volume is constant ($A_0L_0=AL$), which gives
>
> $$\sigma_T=\sigma(1+e)\qquad \varepsilon_T=\ln(1+e)$$
>
> with $\sigma=F/A_0$ and $e=\Delta L/L_0$ the engineering stress and strain. These conversions fail after necking begins, because the strain is no longer uniform along the gauge length.
>
> *(Callister, Mechanical Properties)*

Two consequences are worth remembering. First, $\sigma_T>\sigma$ always, and $\varepsilon_T<e$ always, in tension. Second, the true stress keeps **rising** all the way to fracture, while the engineering stress falls after the ultimate point; the apparent "weakening" of the engineering curve is a result of dividing by the wrong area. For small strains (below about 0.02) the two sets of numbers agree within 2 %.

![[4.3-01-engineering-vs-true-curve.png|640]]
*Engineering and true curves of a ductile steel (schematic, $K$ = 900 MPa, $n$ = 0.22). The two curves separate as strain grows; the true stress rises monotonically while the engineering stress passes a maximum at the neck.*

In the plastic range up to necking, the true curve of many metals follows a power law:

$$\sigma_T=K\varepsilon_T^{\,n}$$

where $K$ is the **strength coefficient** (the true stress at $\varepsilon_T=1$) and $n$ is the **strain-hardening exponent**, typically 0.1 to 0.5 for metals. A high $n$ means the metal hardens rapidly as it is deformed. Setting the slope of the load curve to zero shows that **necking begins when the true strain equals $n$**:

$$\varepsilon_T(\text{at UTS})=n$$

> [!example] Worked Example 1. Engineering to true stress and strain (board-style, Callister Mechanical Properties relations)
> A round bar of 12.8 mm diameter and 50.0 mm gauge length carries 76 kN. The gauge length has increased to 53.0 mm and the bar has not yet necked. Find the engineering and true stress and strain, and the elastic strain recovered if the load is removed ($E=207$ GPa).
>
> **Basis:** volume constant before necking; the elastic recovery on unloading is $\sigma/E$ (unloading follows a line parallel to the elastic line).
>
> **Engineering values.**
>
> $A_0=\dfrac{\pi}{4}(12.8)^2=128.68\ \text{mm}^2$
>
> $\sigma=\dfrac{F}{A_0}=\dfrac{76\,000\ \text{N}}{128.68\ \text{mm}^2}=590.6\ \text{MPa}$
>
> $e=\dfrac{53.0-50.0}{50.0}=0.060$
>
> **True values.**
>
> $\sigma_T=\sigma(1+e)=590.6(1.060)=626.1\ \text{MPa}$
>
> $\varepsilon_T=\ln(1.060)=0.0583$
>
> Check by the area: $A=A_0L_0/L=128.68(50/53)=121.4\ \text{mm}^2$, $F/A=626.1$ MPa.
>
> **Elastic recovery.** $\varepsilon_{el}=\sigma/E=590.6/207\,000=0.00285$
>
> > [!success] Answer
> > $\sigma=590.6$ MPa, $e=0.060$; $\sigma_T=626.1$ MPa, $\varepsilon_T=0.0583$; elastic strain recovered 0.00285 (0.285 %), the rest of the extension is permanent.

> [!example] Worked Example 2. Necking and the ultimate strength from $K$ and $n$ (board-style)
> A steel has $K=900$ MPa and $n=0.22$. Find the true strain and the engineering strain at the onset of necking, the true and the engineering ultimate tensile strength, and the true stress at $\varepsilon_T=0.15$.
>
> **Basis:** $\sigma_T=K\varepsilon_T^{\,n}$ up to necking; necking at $\varepsilon_T=n$.
>
> $\varepsilon_T=n=0.22$
>
> $e=e^{\varepsilon_T}-1=e^{0.22}-1=0.246$
>
> $\sigma_{T}=K n^{\,n}=900(0.22)^{0.22}=900(0.7167)=645.0\ \text{MPa}$
>
> $\sigma_{UTS}=\dfrac{\sigma_T}{1+e}=\dfrac{645.0}{1.246}=517.6\ \text{MPa}$
>
> $\sigma_T(0.15)=900(0.15)^{0.22}=900(0.6588)=592.9\ \text{MPa}$
>
> > [!success] Answer
> > Necking at $\varepsilon_T=0.22$ ($e=24.6$ %); true UTS 645 MPa; engineering UTS **518 MPa**; $\sigma_T$ at $\varepsilon_T=0.15$ is 593 MPa.

### 1.3 Ductility, resilience and toughness

> [!info] Ductility
> **Ductility** is the degree of plastic deformation at fracture, measured two ways:
>
> $$\%EL=\frac{L_f-L_0}{L_0}\times100\qquad \%RA=\frac{A_0-A_f}{A_0}\times100$$
>
> $\%EL$ is the permanent extension of the gauge length after fracture (it depends on the gauge length used, so the gauge length is quoted: "20 % in 2 in."); $\%RA$ is the **reduction of area** at the fracture section and does not depend on gauge length. Cast iron has a $\%RA$ of about 0; mild steel's is over 50 %.
>
> *(Callister, Mechanical Properties; Faires, Materials)*

Elongation includes the local extension in the neck, which is why a short gauge length gives a larger percentage than a long one. Reduction of area is the better measure of the metal itself.

> [!info] Resilience and toughness
> **Resilience** is the capacity of a material to absorb energy when deformed **elastically** and to release it on unloading. The **modulus of resilience** is the strain energy per unit volume up to yield:
>
> $$U_r=\int_0^{\varepsilon_y}\sigma\,d\varepsilon=\frac{\sigma_y^2}{2E}$$
>
> **Toughness** is the energy per unit volume absorbed **up to fracture**, the whole area under the stress-strain curve. For a ductile metal it is approximately the average of yield and ultimate strength times the strain at fracture. A tough material is both strong and ductile; a brittle ceramic can be strong but is not tough.
>
> *(Callister, Mechanical Properties)*

"Toughness" is also used for the energy absorbed in an impact test (Section 3), which is a different quantity measured at a high strain rate on a notched specimen.

> [!example] Worked Example 3. Ductility and resilience (board-style)
> A 12.8 mm diameter steel specimen with 50.8 mm gauge length breaks with a final gauge length of 65.0 mm and a fracture diameter of 8.2 mm. Its yield strength is 350 MPa and $E=207$ GPa. Find $\%EL$, $\%RA$, the true fracture strain and the modulus of resilience.
>
> $\%EL=\dfrac{65.0-50.8}{50.8}\times100=27.95\ \%$
>
> $\%RA=\dfrac{12.8^2-8.2^2}{12.8^2}\times100=\dfrac{163.84-67.24}{163.84}\times100=58.96\ \%$
>
> $\varepsilon_{T,f}=\ln\dfrac{A_0}{A_f}=\ln\dfrac{12.8^2}{8.2^2}=0.891$
>
> $U_r=\dfrac{\sigma_y^2}{2E}=\dfrac{(350\ \text{MPa})^2}{2(207\,000\ \text{MPa})}=0.296\ \text{MJ/m}^3$
>
> > [!success] Answer
> > $\%EL=28.0$ %, $\%RA=59.0$ %, $\varepsilon_{T,f}=0.891$, $U_r=0.296$ MJ/m$^3$ (296 kJ/m$^3$). The true fracture strain (0.891) is far larger than the engineering elongation (0.28), because most of the plastic strain is concentrated in the neck.

> [!tip] Quick fact
> - Resilience $=\sigma_y^2/2E$: **raising the yield strength raises resilience**; raising $E$ lowers it. Spring steel is chosen for high $\sigma_y$.
> - Hardness, strength and ductility are **not** the same property; **hardened steel is strong but has lower ductility and toughness**.
> - Temperature and rate: lowering the temperature **raises** the yield and ultimate strength of most metals (0 to $-150$ deg C); a higher strain rate **raises** the ultimate strength of low-carbon steel *(Faires, Materials)*.
> - Ultimate **compressive** strength of ductile metals is not a meaningful value (the specimen bulges); of brittle metals (cast iron) it is **much larger** than the tensile strength, and a brittle prism fails by **shear along an oblique plane**.

---

## 2. Hardness

**Hardness** is the resistance of a material to localized plastic deformation, usually by an indenter. It is cheap to measure, nearly non-destructive, and tracks the tensile strength of steels closely, which is why it is the routine check on heat-treated parts. All the indentation tests press a hard indenter into the surface under a fixed load and measure either the size or the depth of the impression.

> [!tip] Quick fact
> - **Brinell** (HB or BHN): hardened steel or carbide **ball**, 10 mm, 3000 kgf for steel, 500 kgf for soft metals; read the **diameter** of the impression.
> - **Rockwell** (HR): **depth** of penetration under a major load after a minor load; read directly on a dial. Faster than Brinell and the usual commercial test. Scales: **B** (1/16 in ball, 100 kgf) for soft steel and brass; **C** (diamond cone, 150 kgf) for hardened steel.
> - **Vickers** (HV), also **diamond pyramid hardness (DPH)**: square diamond pyramid, **136 deg** between faces, loads 1 to 120 kgf; read the **diagonal**.
> - **Knoop** (HK): elongated rhombic diamond, **172.5 deg and 130 deg**, loads under 1 kgf; **microhardness**, thin layers, brittle materials.
> - **Shore scleroscope**: height of **rebound** of a diamond-tipped hammer dropped from a fixed height (drop and rebound method).
> - **Mohs scale**: scratch hardness of minerals, 1 (talc) to 10 (diamond): talc 1, gypsum 2, calcite 3, fluorite 4, **apatite 5**, orthoclase 6, quartz 7, topaz 8, corundum 9, diamond 10.
> - **Charpy and Izod are impact tests, not hardness tests.**

![[4.3-03-hardness-indenters.png|700]]
*Indenters and the quantity each test reads: Brinell (impression diameter $d$), Vickers (diagonals), Knoop (long diagonal), Rockwell (net depth $t$). Callister, Mechanical Properties.*

### 2.1 Brinell hardness

The Brinell number is the load divided by the **curved area** of the spherical impression:

$$HB=\frac{P}{\pi Dh}=\frac{2P}{\pi D\left(D-\sqrt{D^2-d^2}\right)}$$

with $P$ in kgf and $D$, $d$ in mm, so $HB$ is in kgf/mm$^2$ (the unit is usually dropped). The test is valid only if $d$ lies between $0.25D$ and $0.5D$; otherwise change the load. Standard practice holds the load 10 to 15 s for steel and about 30 s for soft metals, and the specimen thickness must be at least ten times the depth of the impression. The ball flattens on very hard steel, so Brinell is limited to about 450 HB with a steel ball (650 with carbide).

**Hardness and tensile strength.** For **steels**, the ultimate tensile strength is nearly proportional to the Brinell number:

$$\text{UTS (MPa)}\approx3.45\,HB\qquad \text{UTS (psi)}\approx500\,HB$$

*(Callister, Mechanical Properties; Faires, Materials)*. The relation is an empirical fit for steels and is not a law; other metals follow different constants.

![[4.3-04-hardness-tensile-strength.png|560]]
*Steel tensile strength from Brinell hardness with the two units of the relation; the marked point is Worked Example 4.*

> [!example] Worked Example 4. Brinell number and tensile strength (board-style)
> A 10 mm ball under a 3000 kgf load leaves an impression of 4.20 mm diameter on a steel part. Find the Brinell number, check that the test is valid, and estimate the tensile strength. What impression diameter corresponds to HB 250?
>
> **Basis:** $HB=2P/[\pi D(D-\sqrt{D^2-d^2})]$, UTS $\approx3.45\,HB$ MPa for steel.
>
> $d/D=4.20/10=0.42$, inside 0.25 to 0.5, valid.
>
> $\sqrt{D^2-d^2}=\sqrt{100-17.64}=9.0752\ \text{mm}$
>
> $HB=\dfrac{2(3000)}{\pi(10)(10-9.0752)}=\dfrac{6000}{29.05}=206.5$
>
> $\text{UTS}\approx3.45(206.5)=712.5\ \text{MPa}\qquad(500(206.5)=103\,300\ \text{psi})$
>
> For $HB=250$: $D-\sqrt{D^2-d^2}=\dfrac{2P}{\pi D\,HB}=\dfrac{6000}{\pi(10)(250)}=0.7639$, so $\sqrt{D^2-d^2}=9.2361$ and $d=\sqrt{100-85.31}=3.83$ mm.
>
> > [!success] Answer
> > $HB=206.5$ (valid, $d/D=0.42$); UTS $\approx$ **713 MPa** (103 ksi); $HB$ 250 corresponds to $d=3.83$ mm.

### 2.2 Rockwell, Vickers and Knoop

**Rockwell.** A minor load of 10 kgf seats the indenter and sets the zero; the major load is then applied and removed, and the **permanent increase in depth** $t$ under the minor load again is converted to a number. For the diamond-cone scales (A, C, D) $HR=100-t/0.002$ mm, and for the ball scales (B, F, G and the like) $HR=130-t/0.002$ mm; one Rockwell point is 0.002 mm of depth. The scale letters fix the indenter and the major load:

| Scale | Indenter | Major load, kgf | Typical use |
|---|---|---|---|
| A | diamond cone | 60 | cemented carbides, thin hard steel |
| B | 1/16 in ball | 100 | soft steel, brass, aluminium alloys |
| C | diamond cone | 150 | hardened steel, tempered martensite |
| D | diamond cone | 100 | thin hardened steel, case-hardened |
| E | 1/8 in ball | 100 | cast iron, aluminium, bearing metals |
| 15N, 30N, 45N | diamond cone | 15, 30, 45 (minor 3) | superficial: thin sheet, thin cases |

*(Callister, Mechanical Properties; ASTM E18)*

A Rockwell C reading is meaningful from about 20 to 70; below about HRC 20 use the B scale. Cases produced by carburizing are normally specified as HRC 55 to 60.

**Vickers.** $HV=1.854\,P/d^2$ with $P$ in kgf and $d$ the **mean of the two diagonals** in mm. The 136 degree angle was chosen so that the Vickers number agrees with Brinell for loads that give $d/D=0.375$; below about 350 the two numbers are nearly equal. The impression is geometrically similar at every load, so the number does not depend on load, and one scale spans soft and hard materials.

**Knoop.** $HK=14.229\,P/L^2$ with $P$ in kgf and $L$ the long diagonal in mm. The impression is shallow (depth about 1/30 of the long diagonal), suited to thin sections, coatings, case depth traverses and brittle materials.

> [!example] Worked Example 5. Vickers, Knoop and Rockwell numbers (board-style)
> (a) A 30 kgf Vickers load gives diagonals averaging 0.40 mm. (b) A 0.5 kgf Knoop load gives a long diagonal of 0.150 mm. (c) A Rockwell C test shows a permanent depth increase $t=0.080$ mm. (d) A Rockwell B test shows $t=0.100$ mm. (e) What mean diagonal does HV 300 give at 10 kgf?
>
> (a) $HV=\dfrac{1.854(30)}{(0.40)^2}=\dfrac{55.62}{0.16}=347.6$
>
> (b) $HK=\dfrac{14.229(0.5)}{(0.150)^2}=\dfrac{7.1145}{0.0225}=316.2$
>
> (c) $HRC=100-\dfrac{0.080}{0.002}=100-40=60$
>
> (d) $HRB=130-\dfrac{0.100}{0.002}=130-50=80$
>
> (e) $d=\sqrt{\dfrac{1.854(10)}{300}}=0.2486$ mm
>
> > [!success] Answer
> > $HV$ 347.6; $HK$ 316; HRC 60; HRB 80; $d=0.249$ mm.

### 2.3 Conversion and the hardness of microstructures

The scales are not related by formula but by empirical tables for each material class. Approximate conversions for non-austenitic steels *(ASTM E140, rounded)*:

| HRC | HV | HB (3000 kgf) |
|---|---|---|
| 20 | 238 | 226 |
| 30 | 302 | 286 |
| 40 | 392 | 371 |
| 50 | 513 | 481 |
| 60 | 697 | (beyond the Brinell range) |

The hardness of the steel microstructures rises in the order **ferrite < pearlite < bainite < tempered martensite < martensite**, and **martensite is the hardest of the structures obtained by heat treating steel** (about HRC 65 at high carbon). Cementite is harder than any of them but is brittle. The reasons, and how to produce each structure, are in [[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]].[^microhardness]

> [!question] Theory check
> A hardness value is a **composite** response: it measures resistance to indentation, which combines yield strength, strain hardening and elastic recovery, not any single property. That is why the rule UTS $\approx3.45\,HB$ holds for steels of similar work-hardening behaviour and fails for metals that harden differently.

---

## 3. Impact testing and the ductile-to-brittle transition

A slow tensile test misses two conditions that cause sudden failure in service: a **high strain rate** (impact) and a **sharp notch** (triaxial tension that suppresses shear yielding). Impact tests break a notched bar with a single blow from a heavy pendulum and measure the absorbed energy, which is **notch toughness** at the test temperature.

### 3.1 Charpy and Izod tests

A weighted pendulum of mass $m$ and arm length $L$ is released from angle $\alpha$ (height $h_0$) and swings through to angle $\beta$ (height $h_f$) after breaking the bar. Neglecting friction, the absorbed energy is:

$$E_{\text{impact}} = m g (h_0 - h_f) = m g L (\cos\beta - \cos\alpha)$$

![[4.3-05-charpy-izod-test.png|680]]
*Pendulum impact machine (left) and specimen mounting (right): Charpy simple beam struck opposite the 45-degree V-notch, and Izod upright cantilever struck on the notched side. Callister, Failure; Askeland, Mechanical Properties.*

| Feature | Charpy V-notch (CVN) | Izod |
|---|---|---|
| Support | simple beam, horizontal, supported at both ends | cantilever beam, clamped upright in a vise |
| Standard bar | 10 mm $\times$ 10 mm $\times$ 55 mm | 10 mm $\times$ 10 mm $\times$ 75 mm |
| Notch | central V-notch, 2 mm deep, **45 deg** angle | V-notch, 2 mm deep, **45 deg** angle |
| Strike point | **opposite** the notch (back face) | **same side** as notch, 22 mm above vise |
| Common use | metals, structural steels, DBTT testing | plastics and some metals |

*(Callister, Failure; ASTM E23)*

> [!tip] Quick fact
> - Charpy and Izod are **impact tests** (notch toughness), **not** hardness tests.
> - Both standard V-notches have a **45 deg** included angle *(board item)*.

### 3.2 Ductile-to-brittle transition temperature (DBTT)

Across a range of temperatures, Charpy energy divides metals by crystal structure:

1. **BCC metals (plain-carbon and ferritic steels, Mo, W):** show an S-curve. On the **upper shelf** (high $T$), the steel yields, absorbs high energy, and breaks with a fibrous dimpled surface. Below a narrow transition band, energy drops to a **lower shelf** (under 15 J) with flat cleavage. The transition is the **ductile-to-brittle transition temperature (DBTT)**, also called the **transition temperature** or **nil-ductility temperature (NDT)** when defined by a threshold such as 15 ft-lb (~20 J) or 27 J.
2. **FCC metals (Al, Cu, Ni, austenitic stainless steels):** have no sharp transition; impact energy stays high even at cryogenic temperatures.
3. **High-strength steels and ceramics:** stay at low impact energy at all temperatures.

![[4.3-06-dbtt-curves.png|560]]
*Charpy impact energy against temperature: sharp S-curve transition in low-strength BCC steel, flat low energy in high-strength steel, and continuously high energy in FCC metals. Callister, Failure.*

DBTT is defined by the **mid-energy** (average of upper and lower shelves), by a **fixed energy** such as **27 J (20 ft-lb)** or **20 J (15 ft-lb)** *(Callister, Failure; Faires, Materials)*, or by **50 % fibrous fracture (FATT)**. **Refining grain size**, **lowering carbon**, and adding **nickel** lower DBTT; coarse carbides, cold work, P, and S raise it.

> [!example] Worked Example 6. Charpy impact energy and DBTT (board-style)
> (a) A Charpy pendulum ($m=25.0$ kg, $L=0.80$ m) falls from $\alpha=140^\circ$ to $\beta=100^\circ$. Find the absorbed energy.
> (b) A steel gives Charpy energies: $(-80^\circ\text{C}, 8\text{ J})$, $(-60, 10)$, $(-40, 18)$, $(-20, 42)$, $(0, 74)$, $(+20, 110)$, $(+40, 120)$. Find the mid-energy DBTT and the 27 J DBTT.
>
> **Basis:** $E=mgL(\cos\beta-\cos\alpha)$; linear interpolation.
>
> **(a)** $E = (25.0)(9.81)(0.80)(\cos 100^\circ - \cos 140^\circ) = 196.2(-0.17365 + 0.76604) = 116.2\ \text{J}$.
>
> **(b)** Mid-energy $= (8+120)/2 = 64.0$ J, between $-20^\circ$C (42 J) and $0^\circ$C (74 J):
>
> $$\text{DBTT}_{\text{mid}} = -20 + \frac{64 - 42}{74 - 42}(20) = -6.25^\circ\text{C}$$
>
> For 27 J, between $-40^\circ$C (18 J) and $-20^\circ$C (42 J):
>
> $$\text{DBTT}_{27\text{J}} = -40 + \frac{27 - 18}{42 - 18}(20) = -32.5^\circ\text{C}$$
>
> > [!success] Answer
> > (a) **116.2 J**; (b) **$-6.3^\circ$C** (mid-energy) and **$-32.5^\circ$C** (27 J).

---

## 4. Fracture and fracture mechanics

### 4.1 Ductile against brittle fracture

![[4.3-07-fracture-modes.png|700]]
*Ductile cup-and-cone fracture (a to d: necking, microvoid nucleation, internal crack coalescence, 45-degree shear lips) contrasted with flat brittle cleavage fracture showing chevron markings. Callister, Failure.*

- **Ductile fracture** follows appreciable plastic deformation. In tension (mild steel, Cu, Al), necking creates triaxial tension at the center; microvoids nucleate and coalesce into an internal crack, and final separation shears at **45 deg** to form a **cup-and-cone** fracture with SEM **dimples**. Crack growth is slow and stable.
- **Brittle fracture** occurs with negligible deformation and rapid crack growth. The surface is flat and perpendicular to the load, showing **transgranular cleavage** facets and **chevron marks** that point back to the origin, or **intergranular** separation along embrittled grain boundaries.

> [!tip] Quick fact
> - **Cup-and-cone** fracture occurs in ductile metals such as **mild steel**.
> - **Embrittlement** is loss of ductility from physical or chemical change. **Cold shortness** is low-temperature brittleness (P in steel); **red shortness** is high-temperature brittleness (S in steel).

### 4.2 Stress concentration and the Griffith criterion

Microscopic flaws amplify local stress at the crack tip. For a crack of half-length $a$ (or edge depth $a$) and tip radius $\rho_t$ under nominal stress $\sigma_0$:

$$\sigma_{\max} = \sigma_0 \left(1 + 2\sqrt{\frac{a}{\rho_t}}\right) \approx 2\sigma_0\sqrt{\frac{a}{\rho_t}} \qquad K_t = \frac{\sigma_{\max}}{\sigma_0}$$

Griffith's energy balance for an ideally brittle solid (glass, ceramics) equates released elastic strain energy to surface energy $2\gamma_s$:

$$\sigma_f = \sqrt{\frac{2 E \gamma_s}{\pi a}}$$

In metals, plastic work $\gamma_p \gg \gamma_s$ dominates the crack-tip energy.

### 4.3 Linear elastic fracture mechanics and $K_{Ic}$

The **stress intensity factor** $K_I$ (Mode I tensile opening) is $K_I = Y \sigma \sqrt{\pi a}$, where $a$ is the half-length of an internal crack (or full depth of an edge crack) and $Y$ is a geometry factor ($Y\approx 1.0$ center, $1.12$ edge). In thick sections where plane-strain constraint applies ($B \ge 2.5\,(K_{Ic}/\sigma_y)^2$), unstable fracture occurs when $K_I$ reaches the **plane-strain fracture toughness** $K_{Ic}$ (units MPa$\sqrt{\text{m}}$):

$$\sigma_c = \frac{K_{Ic}}{Y\sqrt{\pi a}} \qquad a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2$$

![[4.3-08-fracture-stress-crack-length.png|580]]
*Fracture stress against crack length ($Y=1$) for 4340 steel tempered at 260 deg C ($K_{Ic}=50$ MPa$\sqrt{\text{m}}$, $\sigma_y=1640$ MPa) and 7075-T651 aluminium ($K_{Ic}=24$ MPa$\sqrt{\text{m}}$, $\sigma_y=495$ MPa), with the points of Worked Example 7 marked.*

| Material | $\sigma_y$ (MPa) | $K_{Ic}$ (MPa$\sqrt{\text{m}}$) | Character |
|---|---|---|---|
| Mild steel (A36 / 1020) | 250 to 300 | > 100 | yields before fracture |
| 4340 steel (tempered 260 deg C) | 1640 | 50 | ultra-high strength, small $a_c$ |
| 4340 steel (tempered 425 deg C) | 1420 | 87 | lower $\sigma_y$, much higher $K_{Ic}$ |
| 7075-T651 Al alloy | 495 | 24 | aerospace Al, moderate $K_{Ic}$ |
| Soda-lime glass / Al$_2$O$_3$ | (brittle) | 0.7 to 4 | flaw-sensitive |

*(rounded textbook values; Callister, Failure)*

> [!example] Worked Example 7. Stress concentration, Griffith and $K_{Ic}$ (board-style)
> (a) A crack has $a=0.50$ mm and $\rho_t=0.0050$ mm. Find $K_t$.
> (b) Glass ($E=70$ GPa, $\gamma_s=0.30$ J/m$^2$) has surface flaws of $a=1.0\ \mu$m and $10\ \mu$m. Find $\sigma_f$.
> (c) Compare 4340 steel ($K_{Ic}=50$ MPa$\sqrt{\text{m}}$, $\sigma_y=1640$ MPa) and 7075-T651 Al ($K_{Ic}=24$ MPa$\sqrt{\text{m}}$, $\sigma_y=495$ MPa) at $\sigma = 0.5\,\sigma_y$ ($Y=1.0$) to find $a_c$. Also find $\sigma_c$ for an edge crack $a=2.0$ mm ($Y=1.1$).
>
> **(a)** $K_t = 1 + 2\sqrt{0.50/0.0050} = 21.0$.
>
> **(b)** At $a=1.0\times 10^{-6}$ m: $\sigma_f = \sqrt{\dfrac{2(70\times 10^9)(0.30)}{\pi(1.0\times 10^{-6})}} = 115.6$ MPa. At $10\ \mu$m: $115.6/\sqrt{10} = 36.6$ MPa.
>
> **(c)** At $0.5\,\sigma_y$:
> - 4340 ($\sigma=820$ MPa): $a_c = \dfrac{1}{\pi}\left(\dfrac{50}{820}\right)^2 = 1.183\times 10^{-3}\text{ m} = 1.18\text{ mm}$.
> - 7075 ($\sigma=247.5$ MPa): $a_c = \dfrac{1}{\pi}\left(\dfrac{24}{247.5}\right)^2 = 2.993\times 10^{-3}\text{ m} = 2.99\text{ mm}$.
>
> With $a=0.0020$ m and $Y=1.1$: $\sigma_c = \dfrac{50}{1.1\sqrt{\pi(0.0020)}} = 573$ MPa (4340) and $\dfrac{24}{1.1\sqrt{\pi(0.0020)}} = 275$ MPa (7075).
>
> > [!success] Answer
> > (a) $K_t = 21$; (b) 115.6 MPa and 36.6 MPa; (c) $a_c = \mathbf{1.18\text{ mm}}$ (4340) vs $\mathbf{2.99\text{ mm}}$ (7075); at $a=2$ mm, $\sigma_c = 573$ MPa and $275$ MPa.

---

## 5. Fatigue

### 5.1 Cyclic stress parameters

A constant-amplitude cycle between $\sigma_{\max}$ and $\sigma_{\min}$ is defined by:

$$\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2} \qquad \sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2} \qquad \Delta\sigma = 2\sigma_a \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}}$$

Completely reversed bending has $\sigma_m=0$ and **$R=-1$**; repeated tension ($\sigma_{\min}=0$) has **$R=0$**.

![[4.3-10-stress-cycles.png|680]]
*Standard cyclic stress histories: (a) completely reversed ($R=-1$), (b) repeated tension ($R=0$), and (c) general fluctuating stress from Worked Example 8 ($\sigma_{\max}=210$ MPa, $\sigma_{\min}=-70$ MPa, $\sigma_m=70$ MPa, $\sigma_a=140$ MPa).*

### 5.2 S-N curve and endurance limit

![[4.3-09-sn-curves.png|580]]
*S-N curves on semi-log coordinates: ferrous alloys (steel) flatten at an endurance limit $S_e$ near $10^6$ to $10^7$ cycles, whereas nonferrous alloys (Al, Cu) slope downward continuously. The points $(10^4, 480)$ and $(10^6, 280)$ are from Worked Example 8.*

- **Ferrous alloys (steels) and Ti:** the S-N curve flattens at the **endurance limit** $S_e$ near $10^6$ to $10^7$ cycles. For wrought steels in rotating bending, $S_e' \approx 0.5\,S_{ut}$ up to $S_{ut} \approx 1400$ MPa (and $\approx 700$ MPa above).
- **Nonferrous alloys (Al, Cu, Mg):** no endurance limit; designers specify a **fatigue strength** at a stated cycle count (typically $5\times 10^8$ cycles).

In the finite high-cycle regime, Basquin's power law is $\sigma_a = \sigma_f'(2N_f)^b = C N_f^b$.

### 5.3 Mean stress, crack growth and surface factors

Tensile mean stress ($\sigma_m > 0$) lowers allowable $\sigma_a$:

| Criterion | Equation (factor of safety $n$) | Use |
|---|---|---|
| **Goodman** | $\dfrac{\sigma_a}{S_e} + \dfrac{\sigma_m}{S_{ut}} = \dfrac{1}{n}$ | linear to $S_{ut}$; standard for steels |
| **Gerber** | $\dfrac{n\sigma_a}{S_e} + \left(\dfrac{n\sigma_m}{S_{ut}}\right)^2 = 1$ | parabolic to $S_{ut}$; less conservative |
| **Soderberg** | $\dfrac{\sigma_a}{S_e} + \dfrac{\sigma_m}{S_y} = \dfrac{1}{n}$ | linear to $S_y$; most conservative |

Fatigue failure progresses through initiation, stable propagation (**beachmarks** macroscopically, one **striation** per load cycle microscopically), and final fast fracture at $a_c$. Stage II crack growth follows the **Paris law**:

$$\frac{da}{dN} = A\,(\Delta K)^m \qquad N_f = \frac{a_c^{1 - m/2} - a_0^{1 - m/2}}{(1 - m/2)\,A\,(Y\Delta\sigma\sqrt{\pi})^m} \quad (m\neq 2)$$

**Shot peening, carburizing, and nitriding** introduce compressive surface residual stresses and raise $S_e$; **coaxing** raises $S_e$ by stepped cycling below the limit; **decarburization** and notches lower $S_e$.

> [!example] Worked Example 8. Fatigue cycle, S-N, Goodman and Paris law (board-style)
> (a) A cycle has $\sigma_{\max}=210$ MPa and $\sigma_{\min}=-70$ MPa. Find $\sigma_m$, $\sigma_a$, $\Delta\sigma$, $R$.
> (b) A steel has $\sigma_a=480$ MPa at $N=10^4$ and $S_e=280$ MPa at $10^6$. Find $b$ and $N$ at $\sigma_a=350$ MPa.
> (c) Given $S_{ut}=800$ MPa, $S_y=600$ MPa, $S_e=300$ MPa, and $\sigma_m=200$ MPa, find allowable $\sigma_a$ ($n=1$) by Goodman, Gerber, and Soderberg, and find Goodman $n$ at $\sigma_a=150$ MPa.
> (d) With $K_{Ic}=50$ MPa$\sqrt{\text{m}}$, $Y=1.0$, $a_0=0.50$ mm, $R=0$, $\Delta\sigma=200$ MPa, $A=10^{-11}$, $m=3$, find $a_c$ and $N_f$.
>
> **(a)** $\sigma_m = (210-70)/2 = 70$ MPa; $\sigma_a = (210+70)/2 = 140$ MPa; $\Delta\sigma = 280$ MPa; $R = -70/210 = -0.333$.
>
> **(b)** $b = \dfrac{\ln(280/480)}{\ln(10^6/10^4)} = -0.1170$; $N = 10^4(350/480)^{1/(-0.1170)} = 1.486\times 10^5$ cycles.
>
> **(c)** Goodman: $300(1 - 200/800) = 225$ MPa. Gerber: $300[1-(200/800)^2] = 281.3$ MPa. Soderberg: $300(1-200/600) = 200$ MPa. At $\sigma_a=150$ MPa: $1/n = 150/300 + 200/800 = 0.75 \implies n = 1.33$.
>
> **(d)** $a_c = \dfrac{1}{\pi}\left(\dfrac{50}{200}\right)^2 = 0.01989\text{ m} = 19.89$ mm.
>
> $$N_f = \frac{(0.01989)^{-0.5} - (0.0005)^{-0.5}}{(-0.5)(10^{-11})(200\sqrt{\pi})^3} = 168\,954\ \text{cycles}$$
>
> > [!success] Answer
> > (a) $\sigma_m=70$ MPa, $\sigma_a=140$ MPa, $\Delta\sigma=280$ MPa, $R=-0.333$; (b) $b=-0.1170$, $N=\mathbf{1.49\times 10^5}$ cycles; (c) **225 MPa** (Goodman), **281 MPa** (Gerber), **200 MPa** (Soderberg), $n=1.33$; (d) $a_c=19.89$ mm, $N_f=\mathbf{169\,000}$ cycles.

---

## 6. Creep and stress relaxation

**Creep** is time-dependent permanent deformation under constant load at elevated temperature ($T > 0.4\,T_m$ in kelvins), even below room-temperature $\sigma_y$. **Stress relaxation** is the drop in stress over time when a part is held at constant strain (such as a high-temperature flange bolt).

### 6.1 The three stages of creep

![[4.3-11-creep-curves.png|680]]
*Typical creep curve at constant stress and temperature (left) showing instantaneous strain $\varepsilon_0$ and stages I, II, III; effect of raising stress or temperature (right): higher steady-state creep rate and shorter rupture life. Callister, Failure.*

After instantaneous strain $\varepsilon_0$: (I) **Primary** creep rate falls as strain hardening dominates; (II) **Secondary (steady-state)** creep runs at constant minimum rate $\dot{\varepsilon}_s$ where hardening balances recovery; (III) **Tertiary** creep accelerates by necking and grain-boundary void formation until rupture.

### 6.2 Stress, temperature and Larson-Miller

Steady-state creep rate follows the Norton power law and Arrhenius relation:

$$\dot{\varepsilon}_s = K_2\,\sigma^n \exp\left(-\frac{Q_c}{RT}\right)$$

where $T$ is in kelvins, $R = 8.314\ \text{J/(mol}\cdot\text{K)}$, $n$ is 3 to 8, and $Q_c$ is the activation energy for creep.

> [!example] Worked Example 9. Steady-state creep rate, $Q_c$ and $n$ (board-style)
> (a) At constant stress, $\dot{\varepsilon}_s$ rises 25-fold from 800 K to 900 K. Find $Q_c$.
> (b) At 900 K, $\dot{\varepsilon}_s = 1.0\times 10^{-7}\ \text{s}^{-1}$ at 100 MPa and $2.0\times 10^{-8}\ \text{s}^{-1}$ at 70 MPa. Find $n$.
> (c) How long does it take to reach 1.0 % strain at $\dot{\varepsilon}_s = 2.5\times 10^{-5}\ \text{h}^{-1}$?
>
> **(a)** $Q_c = \dfrac{8.314\ln 25}{1/800 - 1/900} = 192\,684\text{ J/mol} = 192.7\ \text{kJ/mol}$.
>
> **(b)** $n = \dfrac{\ln(1.0\times 10^{-7}/2.0\times 10^{-8})}{\ln(100/70)} = \dfrac{\ln 5}{\ln 1.4286} = 4.51$.
>
> **(c)** $t = 0.01 / (2.5\times 10^{-5}\ \text{h}^{-1}) = 400$ h.
>
> > [!success] Answer
> > (a) $Q_c = \mathbf{192.7\text{ kJ/mol}}$; (b) $n = \mathbf{4.51}$; (c) **400 h**.

To extrapolate short high-temperature tests to long service lives at constant stress, engineers use the **Larson-Miller parameter** ($T$ in K, $t_r$ in hours, $C \approx 20$):

$$\text{LMP} = T\,(C + \log_{10} t_r)$$

![[4.3-12-larson-miller.png|560]]
*Rupture time against temperature at constant stress for $\text{LMP} = T(20 + \log_{10} t_r) = 19\,800$. The marked points are Worked Example 10.*

> [!example] Worked Example 10. Larson-Miller rupture life (board-style)
> At 140 MPa, an alloy ruptures in $t_r = 100$ h at 900 K ($C=20$). Find $\text{LMP}$, the rupture life at 800 K, and the temperature for a 10,000 h life.
>
> $\text{LMP} = 900(20 + \log_{10} 100) = 900(22) = 19\,800\ \text{K}$.
>
> At 800 K: $\log_{10} t_r = 19\,800/800 - 20 = 4.75 \implies t_r = 10^{4.75} = 56\,234$ h ($6.42$ yr).
>
> For 10,000 h: $T = 19\,800 / (20 + 4) = 825$ K ($552^\circ$C).
>
> > [!success] Answer
> > $\text{LMP} = 19\,800$; $t_r(800\text{ K}) = \mathbf{56\,234\text{ h}}$; $T(10\,000\text{ h}) = \mathbf{825\text{ K}}$.

Creep resistance favors high $T_m$, alloying (Mo, W, Ti, $\gamma'$ precipitates), and **coarse grains** or single-crystal blades. Because grain boundaries slide above $0.4\,T_m$, **grain refinement lowers creep resistance** *(board item)*.

---

## 7. Plastic deformation: slip, Schmid's law and twinning

Crystals yield at stresses far below the theoretical rigid-lattice shear strength ($\tau_{\text{th}} \approx G/30$, about 1600 MPa for Cu vs measured $\tau_{\text{crss}} = 0.48$ MPa) because dislocations glide along slip planes by breaking and re-forming bonds one row at a time.

![[4.3-13-slip-and-dislocation-glide.png|680]]
*Plastic slip by one Burgers vector $b$ (a), successive positions of a moving dislocation core breaking one row of bonds at a time (b1 to b3), and the gap between $G/30$ and the measured $\tau_{\text{crss}}$ of copper (c). Callister, Strengthening.*

### 7.1 Slip systems

A **slip system** pairs the densest atomic plane (**slip plane**) with the closest-packed direction (**slip direction**, shortest $\mathbf{b}$):

![[4.3-14-slip-systems.png|680]]
*Primary slip systems: FCC $\{111\}\langle 110\rangle$ (12 systems), BCC $\{110\}\langle 111\rangle$ (plus $\{112\}$ and $\{123\}$, up to 48 systems), and HCP basal $(0001)\langle 11\bar{2}0\rangle$ (3 systems). Callister, Strengthening.*

| Structure | Primary slip plane | Slip direction | Systems | Behavior |
|---|---|---|---|---|
| **FCC** (Cu, Al, Ni, $\gamma$-Fe) | $\{111\}$ | $\langle 110\rangle$ | **12** | ductile at all $T$, no DBTT |
| **BCC** ($\alpha$-Fe, Cr, W) | $\{110\}$ ($\{112\}, \{123\}$) | $\langle 111\rangle$ | 12 (up to **48**) | not close-packed; high $\tau_{\text{crss}}$ at low $T$ $\implies$ DBTT |
| **HCP** (Mg, Zn, Ti) | $(0001)$ basal | $\langle 11\bar{2}0\rangle$ | **3** (room $T$) | limited slip (< 5 independent systems); twins easily |

*(Callister, Strengthening)*

### 7.2 Schmid's law and mechanical twinning

For a tensile stress $\sigma$ making angle $\phi$ with the slip-plane normal and $\lambda$ with the slip direction ($\phi + \lambda \ge 90^\circ$), the resolved shear stress is $\tau_R = \sigma\cos\phi\cos\lambda$. Slip starts when $\tau_R = \tau_{\text{crss}}$:

$$\sigma_y = \frac{\tau_{\text{crss}}}{\cos\phi\cos\lambda} = \frac{\tau_{\text{crss}}}{m}$$

The **Schmid factor** $m = \cos\phi\cos\lambda$ has a maximum of **$0.5$** at $\phi = \lambda = 45^\circ$, so $\sigma_{y,\min} = 2\tau_{\text{crss}}$.

![[4.3-15-schmid-geometry.png|660]]
*Geometry of resolved shear stress (left) and contour map of the Schmid factor $m=\cos\phi\cos\lambda$ (right). The maximum is 0.5 at $\phi=\lambda=45^\circ$, and $\phi+\lambda<90^\circ$ is geometrically impossible.*

> [!example] Worked Example 11. Schmid's law in single crystals (board-style)
> (a) A zinc crystal ($\tau_{\text{crss}} = 0.18$ MPa) is pulled with $\phi = 60^\circ$ and $\lambda = 35^\circ$. Find $m$ and $\sigma_y$.
> (b) Copper (FCC, $\tau_{\text{crss}} = 0.48$ MPa) is pulled along $[001]$. Find $m$ on $(111)[\bar{1}10]$ and $(111)[10\bar{1}]$, and find $\sigma_y$.
>
> **(a)** $m = \cos 60^\circ\cos 35^\circ = 0.4096$; $\sigma_y = 0.18/0.4096 = 0.439$ MPa.
>
> **(b)** Between $[001]$ and $[111]$: $\cos\phi = 1/\sqrt{3} = 0.5774$. Along $[\bar{1}10]$: $\cos\lambda = 0 \implies m = 0$. Along $[10\bar{1}]$: $\lvert\cos\lambda\rvert = 1/\sqrt{2} = 0.7071$, so $m = 1/\sqrt{6} = 0.4082$ and $\sigma_y = 0.48/0.4082 = 1.18$ MPa.
>
> > [!success] Answer
> > (a) $m = 0.4096$, $\sigma_y = \mathbf{0.439\text{ MPa}}$; (b) $m = 0$ and $\mathbf{0.4082}$, $\sigma_y = \mathbf{1.18\text{ MPa}}$.

In **mechanical twinning**, planes above the twin plane shear by a fraction of a lattice spacing to form a **mirror-image** lattice (unlike slip, which shifts blocks by whole multiples of $\mathbf{b}$). Twinning reorients HCP and low-$T$ BCC crystals so slip can continue.

![[4.3-16-slip-versus-twinning.png|680]]
*Slip (whole-lattice translation, steps on surface, orientation unchanged) compared with mechanical twinning (fractional shear per plane, mirror-image lattice). Callister, Strengthening.*

---

## 8. Strengthening mechanisms

Every strengthening mechanism hinders dislocation motion, which raises strength and hardness and usually lowers ductility. Dislocation entanglement follows the **Taylor relation** $\tau = \tau_0 + \alpha Gb\sqrt{\rho_d}$.

### 8.1 Grain-size reduction (Hall-Petch)

Grain boundaries block slip and cause dislocation pile-ups. Finer grains raise yield strength by the **Hall-Petch equation**:

$$\sigma_y = \sigma_0 + k_y\,d^{-1/2}$$

![[4.3-17-hall-petch.png|580]]
*Hall-Petch plot for a low-carbon steel ($\sigma_0 = 70$ MPa, $k_y = 0.74$ MPa$\cdot$m$^{1/2}$) with ASTM grain size numbers $G=4$ to $12$ marked.*

Grain refinement is the only mechanism that raises **both strength and toughness** (lowers DBTT), though it lowers high-temperature creep resistance.

> [!example] Worked Example 12. Hall-Petch and ASTM grain size (board-style)
> A steel has $\sigma_0 = 70$ MPa and $k_y = 0.74\ \text{MPa}\cdot\text{m}^{1/2}$. Find $\sigma_y$ at $d = 50\ \mu$m and $10\ \mu$m, and at ASTM $G = 8, 10, 12$ ($d = 0.254/\sqrt{2^{G-1}}$ mm). Also find $\sigma_y$ of brass ($\sigma_0=25$ MPa, $k_y=0.18\ \text{MPa}\cdot\text{m}^{1/2}$) at $d=50\ \mu$m.
>
> - Steel: $\sigma_y(50\ \mu\text{m}) = 70 + 0.74/\sqrt{50\times 10^{-6}} = 174.7$ MPa; at $10\ \mu$m: $304.0$ MPa.
> - ASTM $G=8$ ($d=22.45\ \mu$m): $226.2$ MPa; $G=10$ ($11.23\ \mu$m): $290.9$ MPa; $G=12$ ($5.61\ \mu$m): $382.4$ MPa.
> - Brass ($50\ \mu$m): $25 + 0.18/\sqrt{50\times 10^{-6}} = 50.5$ MPa.
>
> > [!success] Answer
> > Steel: **175 MPa** ($50\ \mu$m), **304 MPa** ($10\ \mu$m), **226 / 291 / 382 MPa** ($G=8, 10, 12$); brass: **50.5 MPa**.

### 8.2 Solid-solution strengthening and strain hardening

**Solid-solution strengthening** pins dislocations with lattice strain fields from solute atoms (compressive for larger substitutional atoms, tensile for smaller ones, asymmetric for interstitial C and N). It raises strength and lowers ductility and electrical conductivity.

![[4.3-18-solid-solution-strengthening.png|660]]
*Lattice strain fields around larger substitutional, smaller substitutional, and interstitial solute atoms (left), and trends in strength, ductility, and electrical conductivity with solute content (right).*

**Strain hardening** (**work hardening**, **cold working** below $T_r$) multiplies dislocations from $\sim 10^{10}$ to $\sim 10^{15}\ \text{m}^{-2}$ and elongates grains:

$$\%CW = \frac{A_0 - A_d}{A_0}\times 100 \qquad \varepsilon_T = \ln\left(\frac{1}{1 - CW}\right) \qquad \sigma_y \approx K\varepsilon_T^{\,n}$$

![[4.3-19-strain-hardening.png|680]]
*Strain hardening in 70-30 brass ($K=700$ MPa, $n=0.5$): (a) unloading and reloading raises yield strength to 331 MPa at 20 % CW; (b) yield strength against percent cold work for Worked Example 13.*

Cold work raises strength and hardness, lowers ductility, and elongates grains (grains do not become equiaxed). Low-temperature heating of cold-worked steel causes **strain aging** (C/N lock dislocations, so strength rises and ductility drops). Precipitation hardening is in [[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]].

> [!example] Worked Example 13. Percent cold work and flow stress (board-style)
> (a) A copper rod is drawn from $15.2$ mm to $12.2$ mm. Find $\%CW$.
> (b) A sheet is rolled from $4.0$ mm to $2.8$ mm. Find $\%CW$.
> (c) 70-30 brass follows $\sigma_T = 700\,\varepsilon_T^{\,0.5}$ MPa. Find $\sigma_y$ after 20 % CW, and find the $\%CW$ and final diameter $d_f$ from an $11.3$ mm rod to reach $\sigma_y = 400$ MPa.
>
> **(a)** $\%CW = [1 - (12.2/15.2)^2]\times 100 = 35.6\ \%$. **(b)** $\%CW = (4.0-2.8)/4.0\times 100 = 30.0\ \%$.
>
> **(c)** At 20 % CW: $\varepsilon_T = \ln(1/0.80) = 0.2231 \implies \sigma_y = 700(0.2231)^{0.5} = 330.7$ MPa.
>
> For 400 MPa: $\varepsilon_T = (400/700)^2 = 0.3265 \implies CW = 1 - e^{-0.3265} = 0.2786$ ($27.9\ \%$), and $d_f = 11.3\sqrt{1-0.2786} = 9.60$ mm.
>
> > [!success] Answer
> > (a) **35.6 %**; (b) **30.0 %**; (c) **331 MPa** at 20 % CW; **27.9 % CW** and **$d_f = 9.60$ mm** for 400 MPa.

---

## 9. Recovery, recrystallization and grain growth

Heating a cold-worked metal releases stored dislocation energy in three stages:

![[4.3-20-recovery-recrystallization-grain-growth.png|680]]
*Effect of annealing temperature (1-hour hold) on strength, hardness, ductility, and grain microstructure across recovery, recrystallization, and grain growth. Callister, Strengthening.*

1. **Recovery:** low-temperature diffusion relieves internal residual stresses (**stress-relief anneal**) and restores electrical conductivity; strength, hardness, and elongated grain shape barely change.
2. **Recrystallization:** above the **recrystallization temperature** $T_r \approx 0.3\text{ to }0.5\,T_m$ (typically **$0.4\,T_m$** in kelvins for pure metals, 1 h hold), new strain-free **equiaxed** grains replace the deformed grains; strength and hardness drop sharply and ductility rises sharply. More prior cold work lowers $T_r$ (minimum ~5 % CW required); alloying raises $T_r$.
   - **Cold working** is deformation **below $T_r$**; **hot working** is deformation **above $T_r$** (continuous recrystallization, no net strain hardening).
3. **Grain growth:** grains coarsen to reduce boundary energy according to $d^n - d_0^n = Kt$ ($n \approx 2$), with $K = K_0\exp(-Q/RT)$.

![[4.3-21-grain-growth.png|580]]
*Isothermal grain growth $d^2 - d_0^2 = Kt$ from $d_0 = 0.010$ mm at 873 K and 923 K (Worked Example 14).*

> [!example] Worked Example 14. Recrystallization and grain growth (board-style)
> (a) Estimate $T_r \approx 0.4\,T_m$ ($^\circ$C) for Cu (1357.8 K), Al (933.5 K), Pb (600.6 K), Fe (1811 K), and W (3695 K).
> (b) Brass with $d_0 = 0.010$ mm grows to $0.050$ mm in $40$ min at $600^\circ$C (873 K) ($n=2$). Find $K$, $d$ at $120$ min, and $t$ for $0.100$ mm.
> (c) If $Q = 130$ kJ/mol, by what factor does $K$ rise at $650^\circ$C (923 K)?
>
> **(a)** $0.4\,T_m - 273.15$: Cu $270^\circ$C, Al $100^\circ$C, Pb $-33^\circ$C (hot-worked at $25^\circ$C), Fe $451^\circ$C, W $1205^\circ$C.
>
> **(b)** $K = (0.050^2 - 0.010^2)/40 = 6.0\times 10^{-5}\ \text{mm}^2/\text{min}$. At $120$ min: $d = \sqrt{0.010^2 + 120K} = 0.0854$ mm. For $0.100$ mm: $t = (0.100^2 - 0.010^2)/K = 165$ min.
>
> **(c)** $K_{923}/K_{873} = \exp[(130\,000/8.314)(1/873 - 1/923)] = 2.64$.
>
> > [!success] Answer
> > (a) Cu $270^\circ$C, Al $100^\circ$C, Pb $-33^\circ$C, Fe $451^\circ$C, W $1205^\circ$C; (b) $K=6.0\times 10^{-5}$ mm$^2$/min, $d=0.0854$ mm, $t=165$ min; (c) factor of **2.64**.

---

## 10. Self-checks

> [!question]- 1. Why does the engineering stress-strain curve drop after UTS while the true stress keeps rising to fracture?
> > [!success]- Answer
> > Engineering stress divides load $F$ by original area $A_0$. After necking begins at $\varepsilon_T = n$, the neck area $A$ shrinks faster than the metal strain-hardens, so $F = \sigma_T A$ and $F/A_0$ fall even though $\sigma_T = F/A$ keeps rising.

> [!question]- 2. Why do plain-carbon (BCC) steels show a sharp DBTT while austenitic stainless steels and aluminium (FCC) do not?
> > [!success]- Answer
> > BCC $\{110\}$ slip planes are not close-packed, so $\tau_{\text{crss}}$ rises steeply as temperature drops until cleavage on $\{100\}$ occurs before yielding. FCC $\{111\}$ planes are close-packed with low, weakly temperature-dependent $\tau_{\text{crss}}$.

> [!question]- 3. A steel shaft is cycled between $+240$ MPa and $-80$ MPa ($S_{ut}=750$ MPa, $S_e=320$ MPa). Find $\sigma_m$, $\sigma_a$, $R$, and the Goodman factor of safety $n$.
> > [!success]- Answer
> > $\sigma_m = 80$ MPa, $\sigma_a = 160$ MPa, $R = -0.333$. By Goodman, $1/n = 160/320 + 80/750 = 0.607$, so $n = 1.65$.

> [!question]- 4. An alloy ruptures in 200 h at 950 K under 120 MPa. Using Larson-Miller ($C=20$), predict the rupture life at 850 K.
> > [!success]- Answer
> > $\text{LMP} = 950(20 + \log_{10} 200) = 21\,186$. At 850 K, $\log_{10} t_r = 21\,186/850 - 20 = 4.925$, so $t_r \approx 84\,100$ h (9.6 yr).

> [!question]- 5. A single crystal has $\tau_{\text{crss}} = 1.2$ MPa. Can it yield at $\sigma = 2.0$ MPa?
> > [!success]- Answer
> > No. Because $m_{\max} = 0.5$ ($\phi=\lambda=45^\circ$), the minimum tensile yield stress is $\sigma_{y,\min} = 2\tau_{\text{crss}} = 2.4$ MPa.

> [!question]- 6. Which strengthening mechanism raises $\sigma_y$ and lowers DBTT at room temperature, yet harms creep resistance above $0.4\,T_m$?
> > [!success]- Answer
> > **Grain-size refinement** (Hall-Petch). Grain boundaries block dislocations and arrest cleavage cracks at low $T$, but slide and speed up diffusion above $0.4\,T_m$.

> [!question]- 7. Contrast cold-worked copper annealed for 1 h at 150 deg C (recovery) versus 400 deg C (recrystallization).
> > [!success]- Answer
> > At 150 deg C, residual stresses are relieved but hardness stays high, ductility stays low, and grains stay elongated. At 400 deg C (above $T_r \approx 270^\circ$C), new strain-free equiaxed grains form, hardness drops sharply, and ductility rises sharply.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Most board items are identification (Pattern 11); numerical items fall into ten patterns:

1. **True stress-strain & resilience:** $\sigma_T = \sigma(1+e)$, $\varepsilon_T = \ln(1+e)$ before necking; necking at $\varepsilon_T = n$; $U_r = \sigma_y^2/(2E)$. Sanity: $\sigma_T > \sigma$, $\varepsilon_T < e$.
2. **Hardness & steel UTS:** $HB = 2P/[\pi D(D-\sqrt{D^2-d^2})]$ ($P$ in kgf, $0.25 \le d/D \le 0.50$); $\text{UTS (MPa)} \approx 3.45\,HB$ ($\approx 500\,HB$ psi); $HV = 1.854 P/d^2$; $HK = 14.229 P/L^2$; $HRC = 100 - t/0.002$, $HRB = 130 - t/0.002$.
3. **Charpy & DBTT:** $E = mgL(\cos\beta - \cos\alpha)$; interpolate $T$ at mid-energy or 27 J. Sanity: $\beta < \alpha$.
4. **Fracture ($K_{Ic}$, Griffith, $K_t$):** $a_c = (K_{Ic}/(Y\sigma))^2/\pi$ ($a$ in **metres**; half-length for internal crack); $\sigma_f = \sqrt{2E\gamma_s/(\pi a)}$; $K_t = 1 + 2\sqrt{a/\rho_t}$.
5. **Fatigue:** $\sigma_m = (\sigma_{\max}+\sigma_{\min})/2$, $\sigma_a = (\sigma_{\max}-\sigma_{\min})/2$, $R = \sigma_{\min}/\sigma_{\max}$; Goodman $\sigma_a/S_e + \sigma_m/S_{ut} = 1/n$ (Soderberg uses $S_y$); Paris $N_f$ integrates $da/dN = A(\Delta K)^m$ from $a_0$ to $a_c$ (metres).
6. **Creep & LMP:** $T$ in **kelvins**; $Q_c = R\ln(\dot{\varepsilon}_2/\dot{\varepsilon}_1)/(1/T_1 - 1/T_2)$; $\text{LMP} = T(20+\log_{10} t_r)$ with $t_r$ in hours.
7. **Schmid's law:** $m = \lvert\cos\phi\cos\lambda\rvert \le 0.5$; $\sigma_y = \tau_{\text{crss}}/m \ge 2\tau_{\text{crss}}$.
8. **Hall-Petch:** $\sigma_y = \sigma_0 + k_y d^{-1/2}$ ($d$ in metres when $k_y$ is MPa$\cdot$m$^{1/2}$).
9. **Cold work:** $CW = 1 - (d_f/d_0)^2$ (rod) or $(t_0-t_d)/t_0$ (sheet); $\varepsilon_T = \ln(1/(1-CW))$; $\sigma_y = K\varepsilon_T^{\,n}$.
10. **Recrystallization & grain growth:** $T_r \approx 0.4\,T_m$ (K); $d^2 - d_0^2 = Kt$.

**Pattern 11. Recognition of terms**

| The question describes | The answer is |
|---|---|
| Elastic energy per unit volume up to yield | **resilience** ($\sigma_y^2/2E$) |
| Total energy per unit volume up to fracture | **toughness** |
| Plastic deformation at fracture ($\%EL, \%RA$); < 5 % is brittle | **ductility**; **brittleness** |
| Ability to be rolled or hammered into thin sheets | **malleability** |
| Resistance to elastic deformation ($E$, set by bonding) | **stiffness** |
| Cup-and-cone fracture; flat cleavage fracture | **ductile fracture** (mild steel); **brittle fracture** |
| Drop-and-rebound hardness tester | **Shore scleroscope** |
| 136 deg diamond pyramid; dial depth test; mineral scale (5) | **Vickers**; **Rockwell**; **Mohs** (**apatite** = 5) |
| Impact tests (not hardness); 45 deg V-notch | **Charpy** (simple beam) and **Izod** (cantilever) |
| Temperature where impact energy drops (e.g., 15 ft-lb) | **DBTT** / **transition** / **nil-ductility temperature** |
| Stress for infinite fatigue life (steel); stepped cycling | **endurance limit**; **coaxing** |
| Time-dependent strain under load; stress drop at constant strain | **creep**; **stress relaxation** |
| Property harmed by grain refinement | **creep resistance** |
| Deformation below $T_r$; above $T_r$ | **cold working** (strain hardening); **hot working** |
| Low-$T$ heating after cold work raises strength, drops ductility | **strain aging** |
| Removing internal stresses without recrystallization | **stress relieving** (recovery) |
| High-$T$ brittleness (S); low-$T$ brittleness (P) | **red shortness**; **cold shortness** |

---

## Appendix A. Formula sheet

| Quantity | Relation | Symbols and units |
|---|---|---|
| True stress, strain | $\sigma_T = \sigma(1+e)$, $\varepsilon_T = \ln(1+e)$ (pre-necking); $\sigma_T = K\varepsilon_T^{\,n}$ | necking at $\varepsilon_T = n$ |
| Ductility, resilience | $\%EL = \frac{L_f-L_0}{L_0}\times 100$, $\%RA = \frac{A_0-A_f}{A_0}\times 100$, $U_r = \frac{\sigma_y^2}{2E}$ | $\varepsilon_{T,f} = \ln(A_0/A_f)$ |
| Hardness | $HB = \frac{2P}{\pi D(D-\sqrt{D^2-d^2})}$; $HV = \frac{1.854P}{d^2}$; $HK = \frac{14.229P}{L^2}$ | $P$ kgf; $D,d,L$ mm; UTS $\approx 3.45\,HB$ MPa |
| Rockwell | $HRC = 100 - t/0.002$; $HRB = 130 - t/0.002$ | $t$ net depth, mm |
| Impact, Griffith, $K_{Ic}$ | $E = mgL(\cos\beta-\cos\alpha)$; $\sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$; $K_I = Y\sigma\sqrt{\pi a}$ | $a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2$, $K_t = 1+2\sqrt{a/\rho_t}$ |
| Fatigue | $\frac{\sigma_a}{S_e}+\frac{\sigma_m}{S_{ut}}=\frac{1}{n}$ (Goodman); $\frac{da}{dN}=A(\Delta K)^m$ | $\sigma_m, \sigma_a, R=\sigma_{\min}/\sigma_{\max}$ |
| Creep & LMP | $\dot{\varepsilon}_s = K_2\sigma^n e^{-Q_c/RT}$; $\text{LMP} = T(C + \log_{10} t_r)$ | $T$ K, $t_r$ h, $C\approx 20$, $R=8.314$ |
| Slip & strengthening | $\tau_R = \sigma\cos\phi\cos\lambda$; $\sigma_y = \sigma_0 + k_y d^{-1/2}$ | $m_{\max}=0.5$; $\tau = \tau_0+\alpha Gb\sqrt{\rho_d}$ |
| Cold work & annealing | $\%CW = \frac{A_0-A_d}{A_0}\times 100$; $\varepsilon_T = \ln\frac{1}{1-CW}$; $T_r\approx 0.4\,T_m$ (K) | $d^2 - d_0^2 = Kt$ |

---

## Appendix B. Board traps

1. **Stiffness vs strength:** $E$ depends on bonding, not heat treatment or cold work (steel stays ~207 GPa).
2. **Pre-necking formulas:** $\sigma(1+e)$ and $\ln(1+e)$ fail after necking; use $F/A$ and $\ln(A_0/A)$.
3. **Brinell units & $d/D$:** $P$ is in kgf, $0.25 \le d/D \le 0.50$, and UTS $\approx 3.45\,HB$ MPa is for steels only.
4. **Charpy and Izod:** impact tests (45 deg V-notch), never hardness tests.
5. **Crack length $a$:** half-length for internal cracks, full depth for edge cracks; convert to metres for $K_{Ic}$.
6. **Endurance limit vs fatigue strength:** ferrous/Ti have $S_e$; Al/Cu keep sloping downward.
7. **Goodman vs Soderberg:** Goodman uses $S_{ut}$; Soderberg uses $S_y$.
8. **Grain size and creep:** fine grains raise $\sigma_y$ and lower DBTT, but hurt creep resistance.
9. **Kelvins:** use K in creep Arrhenius, Larson-Miller, and $T_r \approx 0.4\,T_m$.
10. **Cold work grain shape:** cold work elongates grains; equiaxed grains form only after recrystallization.

---

## Appendix C. Source index

The pack was written from standard materials-science textbooks, cited by chapter title. Page numbers were not checked in the cloud and none is given.

| Source | Part used | Section |
|---|---|---|
| Callister and Rethwisch, Mechanical Properties of Metals | tensile test, true stress-strain, resilience, hardness | 1, 2 |
| Callister and Rethwisch, Dislocations and Strengthening Mechanisms | slip systems, Schmid's law, twinning, Hall-Petch, solid solution, cold work, annealing | 7, 8, 9 |
| Callister and Rethwisch, Failure | Charpy/Izod, DBTT, fracture, Griffith, $K_{Ic}$, fatigue, creep, Larson-Miller | 3, 4, 5, 6 |
| Askeland, Mechanical Properties; Strain Hardening; Fracture, Fatigue and Creep | curve shapes, strain hardening, recrystallization, creep, fatigue | 1 to 9 |
| Smith and Hashemi, Foundations of Materials Science and Engineering | slip systems, strengthening, annealing | 7, 8, 9 |
| Faires, Design of Machine Elements, materials chapter | board definitions, elastic constants, hardness-strength, S-N, Goodman | 1 to 5 |
| ASTM E18, E23, E140 | Rockwell scales, Charpy/Izod geometry, hardness conversions | 2, 3 |

Data (elastic moduli, $K_{Ic}$, Hall-Petch constants, Hollomon $K$ and $n$, melting temperatures) are commonly printed textbook values, rounded; the books differ in the third digit.

[^microhardness]: Knoop and Vickers microhardness tests (loads below 1 kgf) can measure individual microstructural phases in steel. Typical textbook ranges are ferrite ~80 to 100 HB, pearlite ~200 to 300 HB, martensite ~600 to 700 HB (up to ~65 HRC), and cementite ~800 to 1400 HB depending on method and load. *(Callister, Mechanical Properties; reviewer convention)*
