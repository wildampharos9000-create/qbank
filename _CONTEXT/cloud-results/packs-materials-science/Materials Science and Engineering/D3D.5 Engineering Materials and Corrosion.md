---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Metals, alloys & steel classification"
subtopic:
  - Ferrous and non-ferrous alloys
  - Ceramics, glasses, polymers and composites
  - Corrosion and degradation
concepts:
  - Plain-carbon, alloy, tool, stainless steels and AISI/SAE numbering
  - Cast irons (gray, ductile, white, malleable, compacted graphite) and wrought iron
  - Non-ferrous alloys (aluminum, copper, magnesium, titanium, nickel superalloys)
  - Ceramics, silicate structures, glass transition and tempering
  - Polymers, molecular weight, crystallinity, viscoelasticity
  - Composites and the rule of mixtures
  - Electrochemical cells, EMF and galvanic series, polarization, passivation, forms of corrosion and cathodic protection
sources:
  - "Callister and Rethwisch, Materials Science and Engineering: An Introduction, chapters on Applications and Processing of Metal Alloys, Structures and Properties of Ceramics, Polymer Structures, Composites, and Corrosion and Degradation of Materials"
  - "Askeland, The Science and Engineering of Materials, chapters on Ferrous and Nonferrous Alloys, Ceramics, Polymers, Composites, and Corrosion"
  - "Smith and Hashemi, Foundations of Materials Science and Engineering"
  - "Faires, Design of Machine Elements, materials chapter and AISI tables"
  - "ASM Handbook, Properties and Selection"
status: unread
board-subject: MD
tags:
  - materials-science
  - ferrous-alloys
  - nonferrous-alloys
  - ceramics
  - polymers
  - composites
  - corrosion
semester: 3rd Year - 2nd Semester
---

# Engineering Materials and Corrosion

> [!abstract] Overview
> - **Sections 1 to 2:** ferrous alloys (ironmaking, carbon steels, AISI/SAE codes, alloying, tool and stainless steels, cast and wrought irons) and non-ferrous alloys (Al, Cu brasses and bronzes, Mg, Ti, Ni superalloys, refractory and noble metals).
> - **Section 3:** ceramics and glasses (AX and silicate structures, properties, glass transition, tempering, refractories and abrasives).
> - **Section 4:** polymers (polymerization, molecular weight, chain architecture, crystallinity, $T_g$ vs $T_m$, thermoplastics, thermosets, elastomers, viscoelasticity).
> - **Section 5:** composites (particle, fiber and structural composites; rule of mixtures).
> - **Section 6:** corrosion and degradation (electrochemical cells, EMF and galvanic series, CPR, polarization, passivation, corrosion forms, cathodic protection, coatings).
> - **Worked examples:** ten, every number recomputed in Python.

**Sources.** Callister and Rethwisch, *Materials Science and Engineering: An Introduction*, cited *(Callister, Metal Alloys)*, *(Callister, Ceramics)*, *(Callister, Polymers)*, *(Callister, Composites)* and *(Callister, Corrosion)*. Askeland, *The Science and Engineering of Materials*, cited *(Askeland, Ferrous)*, *(Askeland, Nonferrous)*, *(Askeland, Ceramics)*, *(Askeland, Polymers)*, *(Askeland, Composites)* and *(Askeland, Corrosion)*. Smith and Hashemi, cited *(Smith and Hashemi)*. Faires, *Design of Machine Elements*, materials chapter, cited *(Faires, Materials)*. ASM Handbook, cited *(ASM Handbook)*. Chapter and page numbers vary across editions and are omitted; reference values are rounded to three digits.

**How to read this pack.** Sections 1 to 5 survey the five engineering material classes with emphasis on designation codes, microstructure-property links and board recognition. Section 6 develops electrochemistry, corrosion rates and protection methods. Every numerical problem reduces to one of ten patterns in the Solving Guide.

**Assumed background.** Crystal structures ([[D3D.1 Atomic Structure, Bonding and Crystallography]]); diffusion and case hardening ([[D3D.2 Imperfections and Diffusion in Solids]]); mechanical properties and strengthening ([[D3D.3 Mechanical Properties, Dislocations and Strengthening]]); $\text{Fe-Fe}_3\text{C}$ and heat treatment ([[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]]); stoichiometry ([[M1C.0 Course Overview]]); axial and thermal stress ([[D3B.2 Stress, Strain and Mechanical Properties]]).

---

## 1. Ferrous alloys

Ferrous alloys have iron as the base constituent and account for roughly 90 % of all metal tonnage used in mechanical engineering. Their dominance rests on three facts: iron ores are abundant, iron-carbon alloys can be shaped economically by casting, rolling and machining, and their mechanical properties span a wide range through alloying and heat treatment *(Callister, Metal Alloys; Faires, Materials)*.

### 1.1 Ironmaking and steelmaking flow

Engineering ferrous metals begin as iron ore mined from the earth's crust. Four ore minerals appear on board exams:

| Iron ore | Chemical formula | Theoretical Fe (pure) | Typical mined Fe / notes |
|---|---|---|---|
| **Magnetite** | $\text{Fe}_3\text{O}_4$ | ~72.4 % (72.5 %) | Magnetic black ore; highest pure iron content |
| **Hematite** | $\text{Fe}_2\text{O}_3$ | ~70.0 % | Red ore; ~50 % Fe as mined; principal commercial ore |
| **Limonite** | $2\text{Fe}_2\text{O}_3 \cdot 3\text{H}_2\text{O}$ | ~59.8 % | "Brown hematite"; yellowish-brown hydrated ferric oxide |
| **Siderite** | $\text{FeCO}_3$ | ~48.3 % | Carbonate ore; lowest iron content, more impurities |

*(Faires, Materials; board convention)*

![[4.5-20-ironmaking-and-steelmaking-flow.png|640]]
*Fig. 1. Primary extraction and refining routes from iron ore through blast furnace pig iron to cast iron, steel and wrought iron. Schematic. (Faires, Materials; Callister, Metal Alloys)*

Iron ore is mixed with **coke** (fuel and reducing agent) and **limestone** ($\text{CaCO}_3$ flux to bind silica gangue into slag) in a **blast furnace** *(Faires, Materials)*. Burning coke forms $\text{CO}$, which reduces iron oxides to molten **pig iron** (~3.5 to 4.5 % C plus Si, Mn, S, P). Pig iron is brittle and feeds three refining routes:

1. **Cast iron:** pig iron is remelted with scrap iron and coke in a **cupola furnace** (or induction furnace) to adjust carbon to 2 to 4 % and silicon to 1 to 3 % *(Callister, Metal Alloys)*.
2. **Steel:** pig iron and scrap are refined by oxidizing carbon below 2.14 % (usually $<1.0\%$) in a **basic oxygen furnace (BOF)** or **electric arc furnace (EAF)** with graphite electrodes (historically also in an **open-hearth furnace** or **Bessemer converter**) *(Faires, Materials)*.
3. **Wrought iron:** pig iron was refined in a **puddling furnace** (often spelled *paddling furnace* in older board items), oxidizing carbon below 0.10 % and rolling the pasty iron with silicate slag into fibrous bars *(Faires, Materials)*.

> [!info] Killed steel vs. rimmed steel
> During steel solidification, dissolved oxygen reacts with carbon to evolve $\text{CO}$ gas bubbles.
> - **Killed steel** is strongly deoxidized with **silicon** or **aluminum** (often as ferrosilicon or aluminum shot) so no gas evolves in the ingot mold, yielding a uniform, sound structure with low porosity.
> - **Rimmed steel** is incompletely deoxidized low-carbon steel that evolves $\text{CO}$ during freezing; rising gas sweeps impurities toward the center, leaving a clean, ductile, low-carbon outer skin for deep-drawn sheet.
>
> *(Faires, Materials; ASM Handbook)*

### 1.2 Carbon ranges in steels and cast irons

On the iron-iron carbide ($\text{Fe-Fe}_3\text{C}$) equilibrium diagram ([[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]]), the maximum solubility of carbon in $\alpha$-ferrite is 0.022 wt% at 727 deg C, the eutectoid composition is 0.76 wt% C (often rounded to 0.80 % in board questions), the maximum solubility in $\gamma$-austenite is 2.14 wt% C at 1147 deg C, and the eutectic sits at 4.30 wt% C *(Callister, Metal Alloys)*.

![[4.5-01-carbon-ranges-steel-cast-iron.png|640]]
*Fig. 2. Carbon weight-percent ranges separating steels from cast irons, with textbook low, medium and high carbon boundaries and $\text{Fe-Fe}_3\text{C}$ invariant compositions. Schematic. (Callister, Metal Alloys)*

- **Steels** contain up to 2.14 wt% C (many older texts and board questions cite 1.7 % or 2.0 % as the practical ceiling; commercial carbon steels rarely exceed 1.0 to 1.4 % C).
- **Cast irons** contain 2.14 to 6.67 wt% C, with commercial grades clustered between **2.0 and 4.0 wt% C** (and 1 to 3 wt% Si).

> [!warning] Carbon cut-off conventions
> Standard textbooks (Callister) and older machine-design texts (Faires) draw the low/medium/high-carbon boundaries at slightly different percentages:
> - **Callister:** low carbon $<0.25\text{ wt\% C}$ (dead mild $<0.15\%$); medium carbon $0.25$ to $0.60\text{ wt\% C}$; high carbon $0.60$ to $1.4\text{ wt\% C}$.
> - **Board / Faires variants:** low carbon $0.05$ to $0.30\%$; medium carbon $0.30$ to $0.60\%$ (or $0.30$ to $0.45\%$); high carbon $0.60$ to $1.30\%$ (or $0.70$ to $1.5\%$); and very high carbon $0.75$ to $1.7\%$.
>
> Always match the application clue in the stem: *cold formability, sheet, rivets, wire* points to low-carbon mild steel; *shafts, axles, gears, connecting rods* (heat-treatable) points to medium-carbon steel; *springs, cutting edges, dies, music wire, ball bearings* points to high-carbon steel.

### 1.3 AISI / SAE steel numbering system

The American Iron and Steel Institute (AISI) and Society of Automotive Engineers (SAE) use a four-digit (or five-digit) code `X Y ZZ` *(Faires, Materials; Callister, Metal Alloys)*: `X` gives the principal alloy family, `Y` gives the approximate percentage of the principal alloying element (`0` for plain-carbon `10xx`), and `ZZ` (or three digits in `52100`) gives the nominal carbon content in **points** ($0.01\text{ wt\%}$ per point, so `40` means $0.40\text{ wt\% C}$, range $0.38$ to $0.43\%$, and `52100` has $1.00\text{ wt\% C}$).

![[4.5-02-aisi-sae-decoding.png|640]]
*Fig. 3. Decoding the four-digit (and five-digit) AISI/SAE steel designation, with prefix and suffix conventions. Schematic. (Faires, Materials; Callister, Metal Alloys)*

| Series | Steel class | Typical alloying content | Typical uses / board notes |
|---|---|---|---|
| **10xx** | Plain-carbon | $\le 1.0\%\text{ Mn}$ | `1006-1015`: cold formability; `1018/1020`: general structural, carburizing; `1040/1045`: shafts, gears; `1095`: springs, blades |
| **11xx** | Free-machining (resulfurized) | Elevated S ($0.08$ to $0.33\%$) | `C1112`: automatic screw-machine stock (MnS chips break cleanly) |
| **12xx** | Resulfurized + rephosphorized | Elevated S and P | Free-cutting bar stock (some `12Lxx` add Pb) |
| **13xx** | Manganese steel | ~$1.75\%\text{ Mn}$ | `1320`, `1340`: higher strength and hardenability |
| **23xx / 25xx** | Nickel steels | ~$3.5\%\text{ Ni}$ (`23xx`), ~$5\%\text{ Ni}$ (`25xx`) | `2317`, `2330`, `2340` (~3.25-3.75 % Ni): bolts, studs, shafts, low-temp toughness |
| **31xx / 33xx** | Nickel-chromium steels | Ni + Cr | High-toughness forged parts |
| **40xx / 44xx** | Molybdenum steels | ~$0.25\%\text{ Mo}$ (`40xx`), ~$0.40-0.52\%\text{ Mo}$ (`44xx`) | Automotive gears, shafts |
| **41xx** | Chromium-molybdenum (chromoly) | ~$1\%\text{ Cr}$, $0.20\%\text{ Mo}$ | `4130`, `4140`: aircraft tubing, structural bolts, shafts |
| **43xx / 47xx** | Ni-Cr-Mo steels | Ni + Cr + Mo | `4340`: heavy-duty aircraft landing gear, crankshafts |
| **46xx / 48xx** | Ni-Mo steels | ~$1.8\%\text{ Ni}$ (`46xx`), ~$3.5\%\text{ Ni}$ (`48xx`) + Mo | Case-hardened bearings and gears |
| **50xx / 51xx** | Chromium steels | ~$0.4\%\text{ Cr}$ (`50xx`), ~$0.8-1.0\%\text{ Cr}$ (`51xx`) | Springs, gears; `514xx` / `515xx` heat/corrosion resistant |
| **52100** | High-carbon chromium | ~$1.5\%\text{ Cr}$, $1.00\%\text{ C}$ | Ball and roller bearings |
| **61xx** | Chromium-vanadium | ~$1\%\text{ Cr}$, $0.15\%\text{ V}$ | `6150`: springs, hand tools, high fatigue strength |
| **86xx / 87xx** | Triple-alloy (Ni-Cr-Mo) | ~$0.55\%\text{ Ni}$, $0.5\%\text{ Cr}$, $0.2\%\text{ Mo}$ | `8620`: carburized gears; `8640`: shafts |
| **92xx** | Silicon-manganese | ~$2.0\%\text{ Si}$, $0.8\%\text{ Mn}$ | `9260`: leaf and coil springs (high resilience) |
| **93xx / 94xx** | Ni-Cr-Mo steels | High Ni-Cr-Mo (`93xx`), low Ni-Cr-Mo (`94xx`) | Heavy-section gears (`9310`), general alloy (`94xx`) |

*(Faires, Materials; ASM Handbook)*

Old AISI prefix letters denote the melting furnace: **C** = basic open-hearth carbon, **E** = electric furnace, **B** = acid Bessemer. Suffix **H** denotes guaranteed hardenability bands; **L** denotes lead addition for machinability; **B** denotes boron addition. Note that in the Unified Numbering System (UNS), carbon and alloy steels carry a **G** prefix (for example, `G10400` corresponds to AISI `1040`, and `S30200` corresponds to AISI `302` stainless).

> [!tip] Quick fact: Alloying element effects in steel
> - **Manganese (Mn):** deoxidizes molten steel, binds S into MnS (preventing hot shortness) and raises hardenability above ~0.6 % (`13xx`). At 12 to 14 % Mn with ~1.2 % C (**Hadfield manganese steel**), it is **non-magnetic** and work-hardens under impact.
> - **S, P, Pb, Se:** S and P are harmful impurities in general steel (S causes hot shortness; P causes cold brittleness), but controlled additions improve **machinability** (`11xx`/`12xx`).
> - **Nickel (Ni):** strengthens ferrite without losing ductility, lowers DBTT (toughness down to $-320^\circ\text{F}$ / $-196^\circ\text{C}$) and stabilizes austenite.
> - **Chromium (Cr):** raises hardenability, wear resistance, high-temperature strength and provides stainless corrosion resistance above ~10.5 to 12 %.
> - **Molybdenum (Mo) & Tungsten (W):** raise hardenability, creep strength and **red hardness** (retaining hardness up to ~590 deg C / 1100 deg F in HSS); **cobalt (Co)** further boosts red hardness.
> - **Vanadium (V):** refines grain size, deoxidizes and raises endurance-to-UTS ratio.
> - **Silicon (Si):** deoxidizes, promotes fine grain, boosts spring resilience (`92xx`) and lowers hysteresis loss in **silicon sheet steel**.
> - **Copper (Cu):** improves atmospheric corrosion resistance. **Titanium (Ti) & Niobium (Nb):** tie up carbon to stabilize austenitic stainless steel against weld decay. **Boron (B):** raises hardenability in trace amounts (~0.001 %) without changing UTS.

### 1.4 Weldability and the carbon equivalent

High carbon and alloy content raise hardenability, increasing the risk of brittle martensite and hydrogen cold cracking in the heat-affected zone (HAZ) of a weld. The **International Institute of Welding (IIW) carbon equivalent** estimates weldability from weight percentages *(ASM Handbook)*:

$$CE_{\text{IIW}} = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \frac{\%\text{Ni} + \%\text{Cu}}{15}$$

A steel with $CE_{\text{IIW}} < 0.35$ generally welds readily without preheat; $0.35$ to $0.50$ requires controlled preheat and low-hydrogen electrodes; above $0.50$ (such as `4140`), preheat and post-weld stress relief are mandatory.

> [!example] Worked Example 1. AISI decoding and carbon equivalent (board-style, Faires / IIW)
> (a) Decode AISI `4140` and `C1095`. (b) Compute the IIW carbon equivalent for `4140` (0.40 % C, 0.85 % Mn, 0.95 % Cr, 0.20 % Mo) and compare it with `1020` (0.20 % C, 0.45 % Mn).
>
> **Step 1. Decode designations.**
> - `4140`: `4` = molybdenum-alloy family (specifically Cr-Mo), `1` = roughly 1 % Cr, `40` = 0.40 wt% nominal C (range 0.38 to 0.43 %).
> - `C1095`: `C` = basic open-hearth furnace, `10` = plain-carbon steel (no intentional alloy), `95` = 0.95 wt% C.
>
> **Step 2. Carbon equivalent for 4140.**
> $$CE_{\text{IIW}} = 0.40 + \frac{0.85}{6} + \frac{0.95 + 0.20}{5} + 0 = 0.40 + 0.142 + 0.230 = 0.772$$
>
> **Step 3. Carbon equivalent for 1020.**
> $$CE_{\text{IIW}} = 0.20 + \frac{0.45}{6} = 0.20 + 0.075 = 0.275$$
>
> > [!success] Answer
> > `4140` has $CE_{\text{IIW}} = 0.772$ ($> 0.50$, poor weldability without preheat and post-weld heat treatment), whereas `1020` has $CE_{\text{IIW}} = 0.275$ ($< 0.35$, readily weldable).

### 1.5 Structural and tool steels

**High-Strength Low-Alloy (HSLA) steels** achieve yield strengths of 290 to 700 MPa using low carbon ($\le 0.25\%$), microalloying additions (Nb, V, Ti, Cu) and controlled rolling to refine grain size, preserving weldability *(Callister, Metal Alloys)*. Standard structural steel **ASTM A36** has a minimum yield strength of 250 MPa (36 ksi). In Philippine construction, **PNS 49:2002** specifies deformed rebar by yield strength and weldability: **Grade 230R** (~230 MPa regular), **Grade 280W** (~280 MPa weldable), **Grade 420W** (~420 MPa weldable) and **Grade 520R** (~520 MPa), often made by **Temcore** (in-line quenching and self-tempering). Pressure-vessel castings follow **ASTM A216** (such as **WCB**, Wrought Carbon Steel Grade B).

**Tool steels** are high-carbon or alloy steels engineered for cutting, forming, shearing and measuring (scribes, punches, dies) *(Callister, Metal Alloys; ASM Handbook)*. Carbon tool steels (`W` water-hardening) hold a keen edge below 200 to 315 deg C (400 to 600 deg F), above which they temper and soften. To cut metal at high speeds, **high-speed steels (HSS)** add tungsten, molybdenum, chromium and vanadium so the tool retains **red hardness** up to ~590 deg C (1100 deg F). The classic **18-4-1 HSS** (`T1`) contains **18 % W, 4 % Cr, 1 % V**, with ~0.7 % C and the balance **iron** (~76 %). Cobalt additions further raise hot hardness.

| Tool steel prefix | Class / quench medium | Characteristic / application |
|---|---|---|
| **W** | Water-hardening | Plain high-carbon; shallow hardenability; punches, chisels, files |
| **O** | Oil-hardening | Low distortion; blanking and forming dies |
| **A / D** | Air-hardening / High-C, high-Cr | Minimum distortion, high wear resistance; stamping dies |
| **S** | Shock-resisting | Lower C (~0.5 %); high toughness for chisels, pneumatic tools |
| **H** | Hot-work | Cr, W, Mo base; forging and die-casting dies |
| **T / M** | High-speed (W-base / Mo-base) | Red hardness up to ~590 deg C; drills, milling cutters, lathe tools |

> [!tip] Quick fact: Spark test and non-ferrous tool relatives
> Held against an emery grinding wheel, **mild steel** throws long **light straw-colored sparks**; **tool steel** throws **white sparks with stars (bursts)** at the ends; **cast iron** throws short **red sparks**. For cutting speeds beyond HSS, **Stellite** (a cast non-ferrous cobalt-chromium-tungsten alloy) operates up to ~925 deg C (1700 deg F), and **cemented carbides** (sintered WC particles in a Co binder, a **cermet**) operate up to ~1000 deg C.

### 1.6 Stainless steels

**Stainless steels** are iron-based alloys containing at least **10.5 to 12 wt% chromium** (board items commonly quote 10 %, 11 % or 12 % minimum). Chromium forms a thin, adherent, self-healing passive film of $\text{Cr}_2\text{O}_3$ on the surface *(Callister, Metal Alloys)*. Five families exist:

![[4.5-03-stainless-family-map.png|560]]
*Fig. 4. Nominal chromium and nickel contents of common austenitic, ferritic, martensitic, duplex and precipitation-hardening stainless steels. Schematic. (ASM Handbook; Callister, Metal Alloys)*

| Family | Typical AISI grades | Composition & crystal structure | Magnetic? | Heat-treatable (quench)? | Key characteristics |
|---|---|---|---|---|---|
| **Austenitic** | `201`, `302`, `304`, `316`, `310` | 16-26 % Cr, 6-22 % Ni (or Mn in `2xx`); **FCC** | **No** (annealed) | No (cold work only) | Most corrosion resistant and ductile; `302/304` = **18-8** (18 % Cr, 8 % Ni); `316` adds Mo for chloride pitting |
| **Ferritic** | `405`, `409`, `430`, `446` | 11-27 % Cr, low C ($\le 0.12\%$), no Ni; **BCC** | **Yes** | No | Lower cost than 300 series; good elevated-temperature oxidation resistance; automotive trim, heat exchangers |
| **Martensitic** | `403`, `410`, `416`, `420`, `440C` | 11.5-18 % Cr, higher C (0.15-1.2 %), $\le 2.5\%$ Ni; **BCT** (quenched) | **Yes** | **Yes** | Highest strength and hardness; cutlery, surgical instruments, valve stems, bearings (`440C`) |
| **Duplex** | `2205` | ~22 % Cr, 5-6 % Ni, 3 % Mo; **50% BCC + 50% FCC** | Yes | No | Twice the yield strength of `304`/`316` plus superior resistance to chloride stress-corrosion cracking |
| **Precipitation-hardening (PH)** | `17-4PH` | ~17 % Cr, 4 % Ni, 4 % Cu + Nb; martensitic/semi-austenitic | Yes | **Age-hardenable** | High strength (up to ~1300 MPa) with good corrosion resistance; aerospace shafts, turbine parts |

### 1.7 Cast irons and wrought iron

**Cast irons** contain **2.14 to 4.0 wt% carbon** and **1 to 3 wt% silicon**. Because silicon is a strong **graphitizer**, it destabilizes cementite ($\text{Fe}_3\text{C}$) and promotes decomposition into iron plus free **graphite** ($\text{Fe}_3\text{C} \to 3\text{Fe} + \text{C}_{\text{graphite}}$) during slow cooling *(Callister, Metal Alloys)*. The **carbon equivalent** for cast iron measures proximity to the eutectic composition (4.3 wt% C):

$$CE_{\text{cast}} = \%\text{C} + \frac{\%\text{Si} + \%\text{P}}{3}$$

![[4.5-04-cast-iron-microstructures.png|640]]
*Fig. 5. Schematic graphite morphologies in the five engineering cast irons: flakes (gray), spheres (ductile/nodular), carbide network (white), temper-carbon rosettes (malleable) and blunt worm-like particles (compacted graphite). (Callister, Metal Alloys)*

1. **Gray cast iron:** slow cooling with 1 to 3 % Si precipitates graphite **flakes**, giving a gray fracture. Flakes concentrate tensile stress, making gray iron brittle in tension (~140 to 420 MPa; ASTM A48 `Class 20` to `Class 60` = minimum tensile strength in ksi) while delivering high **compressive strength** (~500 to 700 MPa or 5 to 7 tons/cm$^2$), high **vibration damping**, good thermal conductivity and easy machining (machine beds, cylinder blocks, liners, piston rings).
2. **Ductile (nodular) cast iron:** adding **magnesium or cerium** before pouring turns flakes into **spheroids (nodules)**, giving steel-like strength (400 to 900 MPa), ductility (2 to 18 %) and shock resistance. **Austempered ductile iron (ADI)** adds a bainitic-austenitic heat treatment for gears and heavy machinery.
3. **White cast iron:** low Si ($<1\%$) and **rapid cooling** retain carbon as massive **cementite ($\text{Fe}_3\text{C}$)** (white under microscope and fracture); very hard, brittle and unmachinable (mill liners, wear plates). **Chilled iron** has a white-iron surface over a gray core; **mottled iron** is the transition zone.
4. **Malleable cast iron:** white iron annealed at 800 to 900 deg C so cementite decomposes into **temper-carbon rosettes** in ferrite or pearlite, approaching mild-steel ductility.
5. **Compacted graphite iron (CGI):** controlled Mg/Ti/Ce forms blunt **worm-shaped graphite**, bridging gray and ductile iron for diesel engine blocks.

**Alloy cast irons** such as **Ni-Resist** (~14 % Ni, 1.5 % Si, 1 % Mn, 3 % C) have an austenitic matrix for heat and corrosion resistance. **Wrought iron** is nearly pure iron ($<0.10\%$ C, often $<0.01\%$ C) with 1 to 3 % stringy silicate slag fibers, giving high ductility, shock resistance (crane hooks, chains) and corrosion resistance *(Faires, Materials)*.

> [!example] Worked Example 2. Weight of steel and cast-iron plates (board-style, Faires / US and SI units)
> Use steel $\gamma_s = 0.2836\text{ lb/in}^3$ ($490\text{ lb/ft}^3$) and cast iron $\gamma_{ci} = 640\text{ lb/ft}^3$ (or $\text{SG} = 7.2$). Find:
> (a) Weight (lb) of A36 steel plate $3/16\text{ in} \times 6\text{ ft} \times 20\text{ ft}$.
> (b) Weight (kg) of steel plate $1/2\text{ in} \times 4\text{ ft} \times 8\text{ ft}$.
> (c) Weight (lb) of cast-iron block $14\text{ in} \times 12\text{ in} \times 18\text{ in}$ ($\gamma = 640\text{ lb/ft}^3$).
> (d) Weight (lb) of cast-iron plate $1/2\text{ in} \times 2\text{ ft} \times 6\text{ ft}$ ($\text{SG} = 7.2$).
>
> - **(a)** $V = 0.1875 \times 72 \times 240 = 3240\text{ in}^3 \implies W = 3240(0.2836) = 918.9\text{ lb} \approx 919\text{ lb}$.
> - **(b)** $V = 0.5 \times 48 \times 96 = 2304\text{ in}^3 \implies W = 2304(0.2836) = 653.4\text{ lb} = 296.4\text{ kg}$ (297 kg with $0.284\text{ lb/in}^3$).
> - **(c)** $V = (14 \times 12 \times 18)/1728 = 1.75\text{ ft}^3 \implies W = 1.75(640) = 1120\text{ lb}$.
> - **(d)** $\gamma = 7.2(62.4) = 449.3\text{ lb/ft}^3$; $V = (0.5 \times 24 \times 72)/1728 = 0.50\text{ ft}^3 \implies W = 0.50(449.3) = 224.6 \approx 225\text{ lb}$.
>
> > [!success] Answer
> > (a) **919 lb**; (b) **296 kg** (297 kg); (c) **1,120 lb**; (d) **225 lb**.

> [!example] Worked Example 3. Hardness-to-UTS correlation and brass density (board-style, Callister)
> (a) A medium-carbon steel has a Brinell hardness $\text{HB} = 300$. Estimate its ultimate tensile strength in ksi and MPa.
> (b) Estimate the theoretical density of cartridge brass (70 wt% Cu, 30 wt% Zn) using $\rho_{\text{Cu}} = 8.96\text{ g/cm}^3$ and $\rho_{\text{Zn}} = 7.13\text{ g/cm}^3$, and convert 30 wt% Zn to atom percent ($A_{\text{Cu}} = 63.55$, $A_{\text{Zn}} = 65.38\text{ g/mol}$).
>
> **Step 1. Hardness to UTS.**
> For steels, $\text{UTS (ksi)} \approx 0.50 \times \text{HB}$ and $\text{UTS (MPa)} \approx 3.45 \times \text{HB}$:
> $\text{UTS} \approx 0.50(300) = 150\text{ ksi}$, or $3.45(300) = 1035\text{ MPa}$.
>
> **Step 2. Alloy density (inverse rule of mixtures by weight).**
> $$\rho_{\text{alloy}} = \frac{1}{\dfrac{w_{\text{Cu}}}{\rho_{\text{Cu}}} + \dfrac{w_{\text{Zn}}}{\rho_{\text{Zn}}}} = \frac{1}{\dfrac{0.70}{8.96} + \dfrac{0.30}{7.13}} = \frac{1}{0.078125 + 0.042076} = 8.32\text{ g/cm}^3$$
>
> **Step 3. Weight percent to atom percent.**
> In 100 g of brass: $n_{\text{Cu}} = 70 / 63.55 = 1.1015\text{ mol}$, $n_{\text{Zn}} = 30 / 65.38 = 0.4589\text{ mol}$.
> $$\text{at\% Zn} = \frac{0.4589}{1.1015 + 0.4589} \times 100 = 29.4\text{ at\%}$$
>
> > [!success] Answer
> > (a) **150 ksi** (**1,035 MPa**); (b) $\rho \approx \mathbf{8.32\text{ g/cm}^3}$, **29.4 at% Zn**.

---

## 2. Non-ferrous alloys

Non-ferrous alloys contain no iron as the base metal (and no carbon-iron steel matrix). They are chosen where low density, high electrical or thermal conductivity, corrosion resistance, non-magnetic behavior or elevated-temperature creep resistance outweighs the lower cost of steel *(Callister, Metal Alloys)*.

### 2.1 Aluminum and its alloys

Aluminum ($\text{FCC}$, $\rho = 2.70\text{ g/cm}^3$, $T_m = 660\text{ deg C}$) is extracted from **bauxite** ore. It is the second most abundant structural metal after steel and offers roughly one-third the density of steel, high electrical and thermal conductivity, and excellent atmospheric corrosion resistance due to a tight, self-healing $\text{Al}_2\text{O}_3$ oxide film *(Callister, Metal Alloys)*. Because its modulus is also one-third that of steel ($E \approx 69\text{ GPa}$ vs $207\text{ GPa}$), an aluminum wire stretches three times as much as an identical steel wire under the same load.

![[4.5-06-aluminum-alloy-series.png|620]]
*Fig. 6. Four-digit wrought aluminum alloy designation series (`1xxx` through `8xxx`) showing principal alloying elements and heat-treatability. Schematic. (Callister, Metal Alloys; ASM Handbook)*

**Wrought aluminum designations** use a four-digit code (`XXXX`):

| Series | Principal alloy | Heat-treatable? | Representative alloys and uses |
|---|---|---|---|
| `1xxx` | $\ge 99.0\%$ Al | No (strain-hardened) | `1100`: sheet, electrical conductors |
| `2xxx` | Copper | Yes (age-hardened) | **Duralumin** (`2017`/`2024`, ~94 % Al, 4 % Cu, Mg, Mn), **Y-alloy** (92.5 % Al, 4 % Cu, 2 % Ni, 1.5 % Mg), **Hiduminium**: aircraft structures, pistons |
| `3xxx` | Manganese | No | `3003`/`3004`: beverage cans, heat exchangers |
| `4xxx` | Silicon | No (mostly) | Brazing alloys, welding wire |
| `5xxx` | Magnesium | No | `5052`, `5083`: marine hulls, welded tanks |
| `6xxx` | Mg + Si | Yes ($\text{Mg}_2\text{Si}$) | `6061`, `6063`: architectural extrusions, frames |
| `7xxx` | Zinc | Yes | `7075`: highest-strength Al, aircraft wing skins |
| `8xxx` | Li, Fe, Sn | Varies | Aerospace Al-Li, bearing alloys |

**Cast aluminum alloys** use a three-digit plus decimal code (`XXX.X`), such as `356.0` (Al-Si-Mg). Adding small amounts of **lead and bismuth** improves **machinability** by breaking up gummy chips.

**Temper designations** follow a hyphen after the alloy number: `-F` (as fabricated), `-O` (annealed, softest), `-H` (strain-hardened, e.g., `H32`), `-W` (solution heat-treated, unstable) and `-T` (thermally treated to stable tempers, e.g., `T4` naturally aged, `T6` artificially aged).

### 2.2 Copper alloys: brasses and bronzes

Copper ($\text{FCC}$, $\rho = 8.96\text{ g/cm}^3$, $T_m = 1085\text{ deg C}$) has electrical and thermal conductivity second only to silver among pure metals, along with high ductility and corrosion resistance. Pure copper and single-phase copper alloys cannot be hardened by quenching; they are strengthened by **cold working** and solid-solution alloying *(Callister, Metal Alloys)*.

- **Brasses** are alloys of **copper and zinc** ($\text{Cu-Zn}$). Adding up to 30 to 35 % Zn (single-phase $\alpha$-brass) increases both strength and ductility. Above ~35 % Zn, a harder $\beta$-phase appears ($\alpha + \beta$ duplex brasses).
- **Bronzes** are alloys of **copper and tin** ($\text{Cu-Sn}$), or copper with aluminum, silicon, or beryllium (excluding zinc as the primary alloy).

![[4.5-05-copper-zinc-alloy-ladder.png|620]]
*Fig. 7. Copper-zinc brasses ordered by nominal zinc content, showing the $\alpha$ to $\alpha+\beta$ transition near 35 wt% Zn and tin-modified marine grades. Schematic. (Callister, Metal Alloys; Faires, Materials)*

| Alloy | Nominal composition | Key properties and board applications |
|---|---|---|
| **Gilding metal** | 80-95 % Cu, 5-20 % Zn | Coins, jewelry, decorative trim |
| **Red brass** | 85 % Cu, 15 % Zn | Plumbing pipe, condenser and radiator tubing (resists dezincification) |
| **Cartridge brass** | 70 % Cu, 30 % Zn | Maximum ductility + high strength; shell casings, deep drawing |
| **Yellow brass** | 65 % Cu, 35 % Zn | Screws, rivets, springs, radiator cores, electrical fixtures |
| **Admiralty metal** | ~71 % Cu, 28 % Zn, 1 % Sn | Tin inhibits dezincification; **condenser and heat-exchanger tubes** in saltwater |
| **Muntz metal** | 60 % Cu, 40 % Zn | $\alpha+\beta$ hot-working brass; ship sheathing, valve stems |
| **Naval brass** | ~59 % Cu, 40 % Zn, 0.75 % Sn | Muntz metal + Sn for marine corrosion resistance; propeller shafts |
| **Manganese bronze** | ~58-60 % Cu, 40 % Zn, ~1 % Mn (+ Fe/Sn) | Actually a high-strength brass; clutch disks, pump rods, valve stems |
| **Engraver's brass** | High-leaded brass (~63 Cu, 35 Zn, 2 Pb) | Free-machining; clock, watch, lock and instrument parts |
| **Phosphor bronze** | Cu + 4-10 % Sn + <0.3 % P | P deoxidizes and increases strength/wear resistance; springs, light-load bearings |
| **Gun metal** | 88 % Cu, 10 % Sn, 2 % Zn (5-10 % Sn) | Pressure-tight castings, valves, gears, bearings |
| **Bell metal** | ~78-80 % Cu, 20-22 % Sn | High tin gives acoustic resonance; bells |
| **Silicon bronze (Everdur)** | Cu + 1-4 % Si (+ Mn/Zn) | High strength, weldability, chemical corrosion resistance |
| **Beryllium copper** | Cu + ~2 % Be | **Precipitation-hardenable**; highest-strength Cu alloy; non-sparking tools, springs |

*(Faires, Materials; Callister, Metal Alloys)*

### 2.3 Light metals and nickel superalloys

**Magnesium** ($\text{HCP}$, $\rho = 1.74\text{ g/cm}^3$, $T_m = 650\text{ deg C}$) is the **lightest commercial structural metal** (two-thirds the density of aluminum). Because HCP has few slip systems, it is mostly cast or hot-worked (`AZ91`, **Elektron**). It machines easily with good surface finish, though fine chips pose a fire hazard *(Callister, Metal Alloys; Askeland, Nonferrous)*.

**Titanium** ($\text{HCP}$ $\alpha$ below 882 deg C, $\text{BCC}$ $\beta$ above; $\rho = 4.51\text{ g/cm}^3$, $T_m = 1668\text{ deg C}$) has the **highest specific strength** among structural metals, retains strength to ~500 deg C and resists seawater and chloride corrosion via a passive $\text{TiO}_2$ film. **`Ti-6Al-4V`** ($\alpha+\beta$) is the standard aerospace and biomedical alloy *(Callister, Metal Alloys)*.

**Nickel alloys and superalloys** ($\text{FCC}$, $\rho = 8.90\text{ g/cm}^3$) resist oxidation, acids and high-temperature creep *(ASM Handbook; Faires, Materials)*:

| Alloy | Nominal composition | Key property and service |
|---|---|---|
| **Monel / K-Monel** | ~67 % Ni, 30 % Cu (+ 3 % Al in K-Monel) | Marine/chemical corrosion; K-Monel is age-hardenable |
| **Inconel** | ~76-80 % Ni, 14-16 % Cr, 6-10 % Fe | Heat/oxidation resistance; gas turbines (`Inconel 718`) |
| **Nimonic** | ~80 % Ni, 20 % Cr (+ Ti, Al) | Age-hardenable gas-turbine blades under thermal cycling |
| **Nichrome** | ~65-80 % Ni, 15-20 % Cr (+ Fe) | High resistivity, oxidation-resistant heating elements |
| **Hastelloy** | Ni-Mo (+ Cr, Fe) | Resists strong reducing acids ($\text{HCl}$, $\text{H}_2\text{SO}_4$) |
| **Invar / Elinvar** | ~36 % Ni-Fe (+ 12 % Cr in Elinvar) | Near-zero thermal expansion (Invar); constant modulus (Elinvar) |
| **Mu-metal** | ~77 % Ni, 16 % Fe, Cu, Cr | Very high magnetic permeability for shielding |
| **Chromel / Alumel** | 90 Ni-10 Cr / 95 Ni-2.5 Mn-2 Al-1 Si | Type K thermocouple pair |

**Refractory metals** have melting points above ~2000 deg C: **tungsten** ($T_m = 3410\text{ deg C} / 6170\text{ deg F}$, highest of all metals; lamp filaments, electrical contacts, TIG electrodes), **molybdenum** ($2620\text{ deg C}$), **tantalum** ($3017\text{ deg C}$) and **niobium** ($2468\text{ deg C}$). They oxidize rapidly in air above ~500 deg C unless coated or used in vacuum.

**Noble (precious) metals** resist oxidation and chemical attack: **silver** (best electrical and thermal conductor of all metals), **gold** ($\rho = 19.3\text{ g/cm}^3$, $0.697\text{ lb/in}^3$) and **platinum** (catalysts, corrosion-proof electrodes).

**Bearing and low-melting alloys:** **Babbitt metal** (tin-base ~60-89 % Sn with Sb and Cu, or lead-base such as **Magnolia metal** ~78-80 % Pb, 15 % Sb, 5 % Sn) embeds hard intermetallic particles in a soft matrix for journal bearings; **Pewter** (~89 % Sn, 7 % Sb, 2 % Cu, 2 % Pb); **Zamak 3** (~96 % Zn, 4 % Al), the standard zinc die-casting alloy.

---

## 3. Ceramics and glasses

**Ceramics** are inorganic, non-metallic compounds of metallic and non-metallic elements (oxides, carbides, nitrides, silicates) held together by strong **ionic and covalent bonds** *(Callister, Ceramics)*.

### 3.1 Crystal structures (AX and silicates)

Because ionic bonds require **charge neutrality**, cations ($\text{M}^{m+}$) and anions ($\text{X}^{n-}$) pack according to the radius ratio $r_C/r_A$ ([[D3D.1 Atomic Structure, Bonding and Crystallography]]). In **$\text{AX}$ structures** (equal cation and anion counts), **rock salt ($\text{NaCl}$)** has $r_C/r_A \in [0.414, 0.732]$ and $\text{CN} = 6$ ($\text{MgO}$, $\text{FeO}$); **cesium chloride ($\text{CsCl}$)** has $r_C/r_A > 0.732$ and $\text{CN} = 8$; and **zinc blende ($\text{ZnS}$)** has $r_C/r_A \in [0.225, 0.414]$ and $\text{CN} = 4$ ($\text{SiC}$). In **silicate structures**, the building block is the **$\text{SiO}_4^{4-}$ tetrahedron**, which links through shared oxygen corners into chains (asbestos), sheets (clays, talc, mica) or 3D networks (quartz, **feldspar** at ~60 % of the earth's crust, and **flint**) *(Callister, Ceramics)*.

![[4.5-07-silica-tetrahedron-and-glass-network.png|640]]
*Fig. 8. The $\text{SiO}_4^{4-}$ tetrahedron (left), a regular crystalline silica ring network (center) and an amorphous silica glass random network (right). Schematic. (Callister, Ceramics)*

### 3.2 Mechanical and thermal properties

High bond energies give ceramics high melting points, high hardness, chemical inertness, low thermal and electrical conductivity (high dielectric strength, e.g., **mica** and porcelain insulators), and high elastic modulus. However, ionic and covalent crystals lack easy slip systems: moving an ion brings like charges adjacent, causing electrostatic repulsion and **brittle fracture** before plastic yielding *(Callister, Ceramics)*.

- Ceramics are **strong in compression** (often 10 times stronger than in tension) because compressive loads close microcracks rather than opening them.
- Tensile strength is measured in bending via the **flexural strength (modulus of rupture, $\sigma_{fs}$)**:

$$\sigma_{fs} = \frac{3 F_f L}{2 b d^2} \quad (\text{rectangular bar, 3-point bend})$$

where $F_f$ is the fracture load, $L$ the support span, $b$ the width and $d$ the thickness.

**Thermal shock resistance (TSR)** measures a ceramic's ability to survive sudden temperature changes without cracking from differential thermal expansion:

$$\text{TSR} \propto \frac{\sigma_f k}{E \alpha}$$

Low thermal expansion $\alpha$ (as in **fused silica** or **borosilicate glass**), high thermal conductivity $k$, and high fracture strength $\sigma_f$ improve thermal shock resistance.

### 3.3 Glasses and tempering

**Glasses** are non-crystalline (amorphous) silicates fused with basic oxides (network modifiers like $\text{Na}_2\text{O}$ and $\text{CaO}$ that lower the melting/working range). Common **soda-lime glass** (~70 % $\text{SiO}_2$, 15 % $\text{Na}_2\text{O}$, 10 % $\text{CaO}$) is used for windows and bottles; **borosilicate glass (Pyrex)** replaces soda with $\text{B}_2\text{O}_3$ to lower $\alpha$ for labware and cookware *(Callister, Ceramics)*.

![[4.5-08-specific-volume-vs-temperature.png|540]]
*Fig. 9. Specific volume against temperature for crystalline (discontinuous jump at $T_m$), amorphous/glassy (slope change at $T_g$) and semicrystalline solids. Schematic. (Callister, Ceramics; Callister, Polymers)*

Upon cooling, a crystalline solid freezes abruptly at **$T_m$** with a sharp drop in specific volume. A glass-forming melt cools as a supercooled liquid until molecular rearrangement freezes at the **glass transition temperature ($T_g$)**, marked by a change in slope rather than a volume jump.

In **thermal tempering**, a glass plate is heated above $T_g$ and quenched with air jets. The surface cools and contracts first; as the hot interior cools later, it pulls the rigid skin into **residual compressive stress** (balanced by interior tension). Because surface cracks cannot open until applied tension overcomes this prestress, tempered glass is 3 to 4 times stronger than annealed glass and shatters into small, blunt dice *(Callister, Ceramics)*. **Laminated glass** bonds two panes with a tough PVB interlayer that traps fragments on cracking, while **sagging** forms shallow glass dishes by draping heated flat glass over a mold.

### 3.4 Refractories and advanced ceramics

**Refractories** withstand high temperatures ($>1500\text{ deg C}$) without melting or reacting with furnace slags: **acid refractories** ($\text{SiO}_2$, fireclay), **basic refractories** ($\text{MgO}$, dolomite, for basic steelmaking slags) and **neutral refractories** ($\text{Al}_2\text{O}_3$, chromite) for furnace linings and **crucibles**. **Abrasives** wear away softer materials and are graded by sieve grit size; natural abrasives include **diamond** (hardest known material, 1 carat = 200 mg), corundum and **emery**, while synthetic abrasives include **fused alumina ($\text{Al}_2\text{O}_3$)**, **silicon carbide ($\text{SiC}$)** and **cubic boron nitride (CBN)**, commonly held in grinding wheels by **vitrified bonds** (clay and water fired to glass) *(Callister, Ceramics)*. **Advanced ceramics** include **cemented carbides** ($\text{WC-Co}$ cermets), **alumina/silicon nitride cutting tools** (operating at 2 to 3 times carbide speeds) and **piezoelectric ceramics** (**quartz**, $\text{BaTiO}_3$, PZT).

---

## 4. Polymers

**Polymers** (*poly* = many, *meros* = part) are long-chain organic macromolecules built from repeating structural units (**mers** or monomers) bonded covalently along the chain backbone, with secondary (van der Waals or hydrogen) bonds between chains *(Callister, Polymers)*.

### 4.1 Polymerization and chain structures

1. **Addition (chain-growth) polymerization:** unsaturated monomers (containing $\text{C}=\text{C}$ double bonds, such as ethylene $\text{C}_2\text{H}_4$, vinyl chloride, styrene, propylene, tetrafluoroethylene) open their double bonds and join sequentially through initiation, propagation and termination with **no by-product** *(Callister, Polymers)*.
2. **Condensation (step-growth) polymerization:** two different bifunctional monomers react end-to-end, releasing a small **by-product molecule** (usually $\text{H}_2\text{O}$ or $\text{HCl}$). Examples: **nylon (polyamide)**, **polyesters**, **polycarbonate** and **phenolics/epoxies**.

![[4.5-09-polymer-chain-structures.png|640]]
*Fig. 10. Four polymer chain architectures: linear, branched, lightly cross-linked and 3D network (thermoset). Schematic. (Callister, Polymers)*

- **Linear polymers** (HDPE, PVC, PS, nylon): flexible chains held together only by secondary bonds; soften and melt when heated.
- **Branched polymers** (LDPE): side branches prevent tight chain packing, lowering density and crystallinity.
- **Cross-linked polymers** (vulcanized rubber/elastomers): occasional primary covalent bridges link adjacent chains, allowing large elastic stretch while preventing viscous flow.
- **Network polymers** (epoxies, phenolics, melamine): dense 3D covalent networks formed by trifunctional or higher monomers; rigid, insoluble and do not melt upon reheating.

In substituted vinyl chains ($-\text{CH}_2-\text{CHR}-$), **stereoisomerism (tacticity)** governs packing: **isotactic** (all $R$ groups on the same side, high regularity and crystallinity), **syndiotactic** (alternating sides), and **atactic** (random sides, amorphous).

### 4.2 Molecular weight and crystallinity

Because polymer chains vary in length, molecular weight is reported as two statistical averages across size fractions $i$ *(Callister, Polymers)*:

$$M_n = \sum x_i M_i, \qquad M_w = \sum w_i M_i = \frac{\sum x_i M_i^2}{\sum x_i M_i}$$

where $x_i$ is the number fraction and $w_i$ is the weight fraction of chains with molecular weight $M_i$. The **polydispersity index** is $\text{PDI} = M_w / M_n \ge 1.0$, and the **degree of polymerization** is $DP_n = M_n / m$ (where $m$ is the mer molecular weight).

> [!example] Worked Example 4. Polymer molecular weight and degree of polymerization (Callister, Polymers)
> A polyvinyl chloride (PVC, mer $-\text{CH}_2-\text{CHCl}-$) sample has the number fractions $x_i$ below. Find $M_n$, $M_w$, PDI, $DP_n$ and $DP_w$. Atomic weights: $\text{C} = 12.011$, $\text{H} = 1.008$, $\text{Cl} = 35.45\text{ g/mol}$.
>
> | $M_i$ (g/mol) | $10{,}000$ | $20{,}000$ | $30{,}000$ | $40{,}000$ | $50{,}000$ | $60{,}000$ |
> |---|---|---|---|---|---|---|
> | $x_i$ | $0.05$ | $0.15$ | $0.25$ | $0.25$ | $0.20$ | $0.10$ |
>
> **Step 1. Number-average molecular weight $M_n$.**
> $$M_n = 0.05(10{,}000) + 0.15(20{,}000) + 0.25(30{,}000) + 0.25(40{,}000) + 0.20(50{,}000) + 0.10(60{,}000) = 37{,}000\text{ g/mol}$$
>
> **Step 2. Weight fractions $w_i = x_i M_i / M_n$ and $M_w$.**
> $w_i = [0.0135,\, 0.0811,\, 0.2027,\, 0.2703,\, 0.2703,\, 0.1622]$ (sum $= 1.000$).
> $$M_w = \sum w_i M_i = 41{,}892\text{ g/mol} \approx 41{,}900\text{ g/mol}$$
>
> **Step 3. Polydispersity index and degrees of polymerization.**
> $$\text{PDI} = \frac{41{,}892}{37{,}000} = 1.13$$
> Mer weight $m = 2(12.011) + 3(1.008) + 35.45 = 62.50\text{ g/mol}$.
> $$DP_n = \frac{37{,}000}{62.50} = 592, \qquad DP_w = \frac{41{,}892}{62.50} = 670$$
>
> > [!success] Answer
> > $M_n = \mathbf{37{,}000\text{ g/mol}}$, $M_w = \mathbf{41{,}900\text{ g/mol}}$, $\text{PDI} = \mathbf{1.13}$, $DP_n = \mathbf{592}$, $DP_w = \mathbf{670}$.

**Percent crystallinity** increases polymer stiffness, strength and density, because folded chains pack more tightly in crystallites ($\rho_c$) than in amorphous tangles ($\rho_a$). From a measured sample density $\rho_s$:

$$\%\text{ crystallinity} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)} \times 100$$

> [!example] Worked Example 5. Percent crystallinity of polyethylene (Callister, Polymers)
> A polyethylene sample has density $\rho_s = 0.965\text{ g/cm}^3$. Given $\rho_c = 1.000\text{ g/cm}^3$ and $\rho_a = 0.870\text{ g/cm}^3$, find the percent crystallinity.
>
> $$\%\text{ crystallinity} = \frac{1.000(0.965 - 0.870)}{0.965(1.000 - 0.870)} \times 100 = \frac{0.095}{0.12545} \times 100 = 75.7\%$$
>
> > [!success] Answer
> > **75.7 %** crystalline (typical of high-density polyethylene, HDPE).

### 4.3 Polymer classes and viscoelasticity

Polymers fall into three engineering categories *(Callister, Polymers)*:

1. **Thermoplastics:** linear or branched chains; soften reversibly on heating and harden on cooling; commonly processed by **injection molding** and extrusion. Examples: **HDPE** (milk jugs, detergent bottles), **LDPE** (grocery bags, film), **polypropylene (PP)** (bottles, housewares, automotive parts), **PVC** (pipe, clear bottles), **polystyrene (PS)** (foam cups, clamshells), **PTFE (Teflon)** (low friction, chemical inertness), **polyamide (nylon)** (gears, fibers). Adding **plasticizers** lowers $T_g$ and increases flexibility. Note that plastics have thermal expansion coefficients roughly **10 times higher than metals**, requiring careful clearance and heat control during machining.
2. **Thermosetting plastics (thermosets):** cross-linked or 3D network chains formed irreversibly by heat/pressure or chemical curing; they do not melt on reheating and instead char at high temperature. Examples: **epoxies**, **phenolics (Bakelite)**, **melamine**, **unsaturated polyesters**.
3. **Elastomers (rubbers):** lightly cross-linked amorphous polymers above $T_g$ that stretch elastically to **>200 % strain** and snap back upon unloading *(Callister, Polymers)*. **Natural rubber** (polyisoprene from milky **latex** sap) is cross-linked with sulfur via **vulcanization**. **Neoprene** (polychloroprene) is a synthetic rubber with superior oil, heat and oxidation resistance.

![[4.5-10-polymer-modulus-vs-temperature.png|540]]
*Fig. 11. Log relaxation modulus against temperature for amorphous, semicrystalline and cross-linked polymers, showing the glassy region, glass transition $T_g$, rubbery plateau and melting $T_m$. Schematic. (Callister, Polymers)*

![[4.5-11-polymer-stress-strain-types.png|540]]
*Fig. 12. Three polymer stress-strain responses: brittle (thermosets and glassy thermoplastics), plastic with necking and cold drawing (semicrystalline thermoplastics) and elastomeric (large recoverable nonlinear strain). Schematic. (Callister, Polymers)*

At intermediate temperatures, polymers display **viscoelasticity**, combining Hookean elastic spring behavior with Newtonian viscous dashpot flow, so stiffness depends on both time and temperature ($E_r(t)$, creep and stress relaxation). Below $T_g$, chains are frozen in a **glassy** state ($E \sim 3\text{ GPa}$); above $T_g$, amorphous thermoplastics enter a **rubbery plateau** and then a viscous melt above $T_m$, whereas semicrystalline polymers retain stiffness between $T_g$ and $T_m$ thanks to crystalline tie regions.

---

## 5. Composites

A **composite** is a multiphase material formed by combining two or more chemically distinct constituents (a continuous **matrix** and a dispersed **reinforcement**) to achieve properties neither constituent offers alone *(Callister, Composites)*.

![[4.5-12-composite-classification.png|640]]
*Fig. 13. Classification of engineering composites into particle-reinforced, fiber-reinforced and structural types. Schematic. (Callister, Composites)*

### 5.1 Particle-reinforced and structural composites

**Large-particle composites** share load directly between matrix and coarse reinforcement, as in **concrete** (gravel and sand in cement paste) and **cermets** (hard $\text{WC}$ or $\text{TiC}$ particles in a tough Co or Ni matrix). **Dispersion-strengthened composites** use 10 to 100 nm oxide particles (such as $\text{ThO}_2$ in Ni) to impede dislocation motion. **Structural composites** include **laminates** (stacked fiber plies at varied angles, or bonded **clad metals**) and **sandwich panels** (thin, stiff Al or CFRP face sheets bonded to a thick, lightweight **honeycomb** or foam core for high bending stiffness per unit weight). Natural **wood** is an **orthotropic** biological composite of **cellulose** fibers bonded by **lignin**.

### 5.2 Fiber-reinforced composites and the rule of mixtures

Continuous or discontinuous fibers of **glass** (E-glass, S-glass), **carbon/graphite**, or **aramid (Kevlar)** are embedded in a polymer (usually **epoxy** or polyester), metal or ceramic matrix. For effective load transfer from matrix to fiber, the fiber length $l$ must exceed the **critical fiber length** $l_c$ *(Callister, Composites)*:

$$l_c = \frac{\sigma_f^* \, d}{2 \, \tau_c}$$

where $\sigma_f^*$ is the fiber tensile strength, $d$ is the fiber diameter, and $\tau_c$ is the lesser of the fiber-matrix bond strength or matrix shear yield strength. Fibers with $l \gg l_c$ behave as continuous reinforcement.

For **continuous, aligned fibers** (volume fraction $V_f$, matrix fraction $V_m = 1 - V_f$):
1. **Density:** $\rho_c = \rho_f V_f + \rho_m V_m$.
2. **Longitudinal loading (isostrain, upper bound):** both phases stretch equally ($\varepsilon_c = \varepsilon_f = \varepsilon_m$), giving:
   $$E_{cl} = E_f V_f + E_m V_m$$
   The fraction of total longitudinal load carried by the fibers is:
   $$\frac{F_f}{F_c} = \frac{E_f V_f}{E_f V_f + E_m V_m}$$
3. **Transverse loading (isostress, lower bound):** both phases carry the same stress ($\sigma_c = \sigma_f = \sigma_m$), giving:
   $$E_{ct} = \left(\frac{V_f}{E_f} + \frac{V_m}{E_m}\right)^{-1} = \frac{E_f E_m}{V_m E_f + V_f E_m}$$
4. **Discontinuous, randomly oriented fibers:** an orientation efficiency factor $K$ ($K = 0.2$ for 3D random, $K = 0.375$ for 2D planar random) scales the fiber term: $E_{cd} = K E_f V_f + E_m V_m$.

![[4.5-13-rule-of-mixtures-bounds.png|540]]
*Fig. 14. Longitudinal (isostrain upper bound) and transverse (isostress lower bound) composite modulus as a function of fiber volume fraction $V_f$ for glass fiber ($E_f = 69\text{ GPa}$) in epoxy ($E_m = 3.4\text{ GPa}$). Computed.*

> [!example] Worked Example 6. Composite rule of mixtures (board-style, Callister, Composites)
> Continuous aligned glass fibers ($E_f = 69.0\text{ GPa}$, $\rho_f = 2.50\text{ g/cm}^3$, $\sigma_f^* = 2000\text{ MPa}$, $d = 0.010\text{ mm}$) reinforce an epoxy matrix ($E_m = 3.4\text{ GPa}$, $\rho_m = 1.20\text{ g/cm}^3$, $\tau_c = 20\text{ MPa}$) at $V_f = 0.30$. Compute: (a) composite density $\rho_c$, (b) longitudinal modulus $E_{cl}$ and fiber load fraction $F_f/F_c$, (c) transverse modulus $E_{ct}$, (d) critical fiber length $l_c$, and (e) modulus if the fibers are 3D randomly oriented ($K = 0.20$).
>
> **Step 1. Density ($V_m = 0.70$).**
> $\rho_c = 2.50(0.30) + 1.20(0.70) = 0.75 + 0.84 = 1.59\text{ g/cm}^3$.
>
> **Step 2. Longitudinal modulus and load fraction.**
> $E_{cl} = 69.0(0.30) + 3.4(0.70) = 20.70 + 2.38 = 23.08\text{ GPa} \approx 23.1\text{ GPa}$.
> $\dfrac{F_f}{F_c} = \dfrac{20.70}{23.08} = 0.897$ (89.7 % of the load is carried by the 30 % fiber volume).
>
> **Step 3. Transverse modulus.**
> $E_{ct} = \left(\dfrac{0.30}{69.0} + \dfrac{0.70}{3.4}\right)^{-1} = (0.004348 + 0.20588)^{-1} = 4.76\text{ GPa}$.
>
> **Step 4. Critical fiber length.**
> $l_c = \dfrac{\sigma_f^* d}{2\tau_c} = \dfrac{2000\text{ MPa} \times 0.010\text{ mm}}{2(20\text{ MPa})} = 0.50\text{ mm}$.
>
> **Step 5. 3D random discontinuous modulus.**
> $E_{cd} = 0.20(69.0)(0.30) + 3.4(0.70) = 4.14 + 2.38 = 6.52\text{ GPa}$.
>
> > [!success] Answer
> > $\rho_c = \mathbf{1.59\text{ g/cm}^3}$, $E_{cl} = \mathbf{23.1\text{ GPa}}$ (fibers carry **89.7 %** of load), $E_{ct} = \mathbf{4.76\text{ GPa}}$, $l_c = \mathbf{0.50\text{ mm}}$, $E_{cd} = \mathbf{6.52\text{ GPa}}$.

---

## 6. Corrosion and degradation

**Corrosion** is the destructive electrochemical (or chemical) attack of a metal by its environment; for iron and steel, the familiar oxide product is **rusting** *(Callister, Corrosion)*.

### 6.1 Electrochemical cells and the Nernst equation

Aqueous metallic corrosion requires four connected elements: an **anode** (site of oxidation, metal dissolution: $\text{M} \to \text{M}^{n+} + ne^-$), a **cathode** (site of reduction, consuming electrons, e.g., $\text{O}_2 + 2\text{H}_2\text{O} + 4e^- \to 4\text{OH}^-$ in neutral aerated water, or $2\text{H}^+ + 2e^- \to \text{H}_2$ in acid), an **electrolyte** carrying ions, and an **electrical path** carrying electrons *(Callister, Corrosion)*.

![[4.5-14-zn-cu-galvanic-cell.png|560]]
*Fig. 15. Standard $\text{Zn-Cu}$ electrochemical cell: zinc oxidizes at the anode, copper ions reduce at the cathode, electrons flow through the external wire and the salt bridge completes the ionic circuit. Schematic. (Callister, Corrosion)*

The **standard electromotive force (EMF) series** ranks half-cell **reduction potentials** $E^\circ$ at 25 deg C and $1\text{ M}$ ion concentration against the standard hydrogen electrode ($\text{SHE}$, $E^\circ = 0.000\text{ V}$). Metals with more negative $E^\circ$ are more **active (anodic)**; metals with more positive $E^\circ$ are more **noble (cathodic)**.

![[4.5-15-standard-emf-series.png|520]]
*Fig. 16. Standard EMF reduction potentials at 25 deg C versus SHE: active metals sit at negative potentials and noble metals at positive potentials. (Callister, Corrosion)*

For any galvanic couple, the more positive half-cell is the **cathode** and the more negative half-cell oxidizes as the **anode**:

$$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} > 0, \qquad \Delta G^\circ = -n F E^\circ_{\text{cell}}$$

where $F = 96{,}485\text{ C/mol}$ is Faraday's constant and $n$ is the number of electrons transferred. Under non-standard ion concentrations at 25 deg C (298 K), the **Nernst equation** gives the cell potential:

$$E_{\text{cell}} = E^\circ_{\text{cell}} - \frac{0.05916}{n} \log_{10} \left(\frac{[\text{anode ion}]^a}{[\text{cathode ion}]^c}\right)$$

> [!example] Worked Example 7. Galvanic cell potential and Nernst equation (Callister, Corrosion)
> A $\text{Zn-Cu}$ cell operates at 25 deg C with $[\text{Zn}^{2+}] = 0.10\text{ M}$ and $[\text{Cu}^{2+}] = 0.0010\text{ M}$. Given $E^\circ_{\text{Cu}} = +0.340\text{ V}$ and $E^\circ_{\text{Zn}} = -0.763\text{ V}$, find (a) $E^\circ_{\text{cell}}$ and $\Delta G^\circ$, and (b) the actual cell voltage $E_{\text{cell}}$.
>
> **Step 1. Standard cell potential and free energy.**
> $E^\circ_{\text{cell}} = 0.340 - (-0.763) = 1.103\text{ V}$ (Zn is anode, Cu is cathode, $n = 2$).
> $\Delta G^\circ = -2(96{,}485\text{ C/mol})(1.103\text{ V}) = -212{,}846\text{ J/mol} = -212.8\text{ kJ/mol}$.
>
> **Step 2. Nernst equation ($n = 2$).**
> $$E_{\text{cell}} = 1.103 - \frac{0.05916}{2}\log_{10}\left(\frac{0.10}{0.0010}\right) = 1.103 - 0.02958 \times 2 = 1.044\text{ V}$$
>
> > [!success] Answer
> > $E^\circ_{\text{cell}} = \mathbf{1.103\text{ V}}$, $\Delta G^\circ = \mathbf{-212.8\text{ kJ/mol}}$, $E_{\text{cell}} = \mathbf{1.044\text{ V}}$.

### 6.2 Galvanic series in seawater

Because engineering alloys sit in complex solutions (like seawater) and often form passive oxide films, the thermodynamic EMF series does not predict real couples reliably. The **galvanic series** ranks actual alloys in flowing seawater by measured potential *(Callister, Corrosion)*:

![[4.5-16-galvanic-series-seawater.png|480]]
*Fig. 17. Galvanic series of commercial metals and alloys in flowing seawater, showing the separation between passive and active stainless steels. (Callister, Corrosion)*

Notice two critical board points: **graphite** sits near the top (noble), so graphite flakes in gray cast iron drive **graphitic corrosion** of the surrounding iron matrix; and **304/316 stainless steels** appear **twice** (high up when **passive**, and down near iron/steel when **active** in stagnant, oxygen-depleted crevices).

### 6.3 Corrosion rates and Faraday's law

The uniform **corrosion penetration rate (CPR)** converts mass loss $W$ (mg) over exposed area $A$ and time $t$ (h) using metal density $\rho$ ($\text{g/cm}^3$):

$$\text{CPR (mm/yr)} = \frac{87.6 \, W}{\rho \, A \, t} \quad (A\text{ in cm}^2), \qquad \text{CPR (mpy)} = \frac{534 \, W}{\rho \, A \, t} \quad (A\text{ in in}^2)$$

where $1\text{ mm/yr} = 39.37\text{ mpy}$ (mils per year; $1\text{ mil} = 0.001\text{ in}$). Values below $\sim 0.5\text{ mm/yr}$ ($20\text{ mpy}$) are generally acceptable for engineering service. By **Faraday's law**, the corrosion mass flux $\dot{m}''$ relates directly to the anodic **corrosion current density** $i$ ($\text{A/m}^2$):

$$i = \frac{n F \, \dot{m}''}{M} = \frac{n F \, (\rho \cdot \text{CPR})}{M}$$

> [!example] Worked Example 8. Corrosion penetration rate and Faraday current (Callister, Corrosion)
> Carbon steel ($\rho = 7.87\text{ g/cm}^3$, $M = 55.85\text{ g/mol}$, $n = 2$) of area $100\text{ cm}^2$ loses $2500\text{ mg}$ in $1000\text{ h}$. Find CPR (mm/yr and mpy) and current density $i$ ($\text{A/m}^2$).
>
> - **CPR:** $\dfrac{87.6(2500)}{7.87(100)(1000)} = 0.278\text{ mm/yr}$; $\text{mpy} = 0.278 / 0.0254 = 10.95\text{ mpy}$ (or $534(2500)/(7.87 \times 15.50 \times 1000) = 10.94\text{ mpy}$).
> - **Current density:** $\dot{m}'' = \dfrac{0.278 \times 10^{-3}\text{ m/yr}}{3.1536 \times 10^7\text{ s/yr}}(7870\text{ kg/m}^3) = 6.938 \times 10^{-8}\text{ kg/(m}^2\cdot\text{s)}$; $i = \dfrac{2(96{,}485)(6.938 \times 10^{-8})}{0.05585} = 0.240\text{ A/m}^2$.
>
> > [!success] Answer
> > $\text{CPR} = \mathbf{0.278\text{ mm/yr}}$ (**10.9 mpy**), $i = \mathbf{0.240\text{ A/m}^2}$.

### 6.4 Polarization and passivation

Real corrosion rates are limited by **polarization** (departure from equilibrium potential due to slow reaction kinetics or ion diffusion). **Passivation** occurs when an active metal (Cr, Ti, Al, stainless steel) forms a thin, adherent, protective oxide film above a critical potential, dropping the corrosion current density by orders of magnitude *(Callister, Corrosion)*.

![[4.5-18-active-passive-polarization.png|520]]
*Fig. 18. Schematic active-passive polarization curve: corrosion rate rises in the active region, drops sharply at the active-passive transition to a low passive rate, and rises again only in the transpassive region.*

In high-temperature dry oxidation, whether an oxide scale is protective depends on the **Pilling-Bedworth Ratio (PBR)**, the ratio of oxide volume to consumed metal volume *(Callister, Corrosion)*:

$$\text{PBR} = \frac{M_{\text{ox}} \, \rho_m}{n \, M_m \, \rho_{\text{ox}}}$$

where $M_{\text{ox}}, \rho_{\text{ox}}$ are the molar mass and density of the oxide, $M_m, \rho_m$ are those of the metal, and $n$ is the number of metal atoms per oxide formula unit. Films with $\text{PBR} < 1$ are porous and non-protective (e.g., $\text{MgO}$ on Mg); films with $1 \le \text{PBR} \le 2$ are continuous and protective ($\text{Al}_2\text{O}_3$ on Al, $\text{TiO}_2$ on Ti); and films with $\text{PBR} > 2$ experience compressive spalling ($\text{Cr}_2\text{O}_3$ sits near $2.0$, while $\text{Fe}_2\text{O}_3$ flakes off).

> [!example] Worked Example 9. Pilling-Bedworth ratio and galvanic area ratio (Callister, Corrosion)
> (a) Find PBR for Al ($\text{Al}_2\text{O}_3$: $M_{\text{ox}} = 101.96$, $\rho_{\text{ox}} = 3.97$, $M_{\text{Al}} = 26.98$, $\rho_{\text{Al}} = 2.70$, $n=2$) and Mg ($\text{MgO}$: $M_{\text{ox}} = 40.30$, $\rho_{\text{ox}} = 3.58$, $M_{\text{Mg}} = 24.31$, $\rho_{\text{Mg}} = 1.74$, $n=1$).
> (b) Compare the anode current density of a $1\text{ cm}^2$ steel rivet in a $10\text{ cm}^2$ Cu plate vs a $1\text{ cm}^2$ Cu rivet in a $10\text{ cm}^2$ steel plate.
>
> - **(a)** $\text{PBR}_{\text{Al}} = \dfrac{101.96(2.70)}{2(26.98)(3.97)} = 1.29$ (protective); $\text{PBR}_{\text{Mg}} = \dfrac{40.30(1.74)}{1(24.31)(3.58)} = 0.81$ (porous).
> - **(b)** Since $i_a = i_c (A_c/A_a)$, the steel rivet in Cu sees $10\times$ concentrated attack (rapid failure), while the Cu rivet in steel spreads attack to $0.1\times$.
>
> > [!success] Answer
> > (a) $\text{PBR}_{\text{Al}} = \mathbf{1.29}$ (protective), $\text{PBR}_{\text{Mg}} = \mathbf{0.81}$ (non-protective). (b) Avoid a **small anode coupled to a large cathode** (100-fold difference in anode current density).

### 6.5 Forms of corrosion

Board exams test recognition of the nine classic corrosion mechanisms *(Callister, Corrosion)*:

![[4.5-17-forms-of-corrosion.png|640]]
*Fig. 19. Six localized corrosion mechanisms: pitting, crevice corrosion, galvanic corrosion, intergranular attack (weld decay), selective leaching (dezincification) and stress-corrosion cracking. Schematic. (Callister, Corrosion)*

1. **Uniform attack:** even electrochemical dissolution across a surface (rusting of bare steel); easiest to predict.
2. **Galvanic corrosion:** accelerated attack on the less noble metal when two dissimilar metals touch in an electrolyte.
3. **Crevice corrosion:** localized attack in tight gaps (gaskets, washers, lap joints) where stagnant, **oxygen-depleted** solution makes the crevice anodic to the exterior.
4. **Pitting:** intense, localized perforation forming deep pits with little total weight loss, triggered by chloride breakdown of passive films on stainless steel or Al.
5. **Intergranular corrosion (weld decay):** grain-boundary attack in unstabilized austenitic stainless steel (`304`) heated to 500 to 800 deg C, where **chromium carbides ($\text{Cr}_{23}\text{C}_6$)** precipitate and deplete adjacent Cr below 12 %. Prevented by `304L`, solution annealing or **Ti/Nb stabilization** (`321`, `347`).
6. **Selective leaching (dealloying):** preferential removal of one element, such as **dezincification** of brass (leaving porous copper) or **graphitic corrosion** of gray iron.
7. **Erosion-corrosion (and cavitation):** combined chemical attack and mechanical wear in turbulent or high-velocity fluids. **Fretting corrosion** occurs at loaded interfaces under minute oscillatory slip.
8. **Stress-corrosion cracking (SCC):** brittle cracking under simultaneous **tensile stress** and a **specific environment** ($\text{Cl}^-$ on austenitic stainless; **ammonia $\text{NH}_3$** on brass).
9. **Hydrogen embrittlement:** atomic hydrogen diffuses into high-strength steel (during plating, pickling or welding) and causes delayed brittle fracture under stress.

### 6.6 Corrosion prevention and coatings

Five engineering strategies control corrosion *(Callister, Corrosion; Faires, Materials)*:

1. **Material selection and design:** pair compatible metals, avoid small-anode/large-cathode joints, eliminate crevices (weld rather than bolt/rivet where possible, use drainage holes), and specify `316` or `304L` stainless steel where chlorides or welding are present.
2. **Cathodic protection:** force the structure (e.g., buried steel pipeline or ship hull) to become the **cathode** of an electrochemical cell so it cannot oxidize. A **sacrificial (galvanic) anode** connects a more active metal (**magnesium** or **zinc**) directly to the steel so the anode corrodes instead of the pipe without external power, whereas **impressed current** connects an inert anode (graphite or high-silicon cast iron) to the positive terminal of a DC rectifier and the steel pipe to the negative terminal.

![[4.5-19-cathodic-protection.png|640]]
*Fig. 20. Cathodic protection of a buried steel pipe using a sacrificial magnesium anode (left) and an impressed-current DC rectifier with an inert anode (right). Schematic. (Callister, Corrosion)*

> [!example] Worked Example 10. Sacrificial zinc anode service life (Callister, Corrosion)
> A $10\text{ kg}$ zinc anode ($M = 65.38\text{ g/mol}$, $n = 2$) protects a steel tank by supplying a constant $0.20\text{ A}$ protective current. How long will it last at (a) 100 % efficiency and (b) 90 % anode efficiency?
>
> **Step 1. Total charge capacity.**
> $$Q = \frac{m}{M} n F = \frac{10{,}000\text{ g}}{65.38\text{ g/mol}} (2)(96{,}485\text{ C/mol}) = 2.952 \times 10^7\text{ C}$$
>
> **Step 2. Time at 100 % and 90 % efficiency ($1\text{ yr} = 3.1536 \times 10^7\text{ s}$).**
> $$t_{100\%} = \frac{2.952 \times 10^7\text{ C}}{0.20\text{ A}} = 1.476 \times 10^8\text{ s} = 4.68\text{ years}$$
> $$t_{90\%} = 0.90 \times 4.68 = 4.21\text{ years}$$
>
> > [!success] Answer
> > **4.68 years** at 100 % efficiency (**4.21 years** at 90 % efficiency).

3. **Protective coatings:** **galvanizing** coats steel with **zinc** (hot-dip, electroplating, or **sherardizing** by tumbling in zinc dust at high temperature), protecting steel both as a barrier and sacrificially when scratched; **tin-plating** provides a barrier only (scratched steel becomes anodic to tin and rusts rapidly); **parkerizing** applies a thin **phosphate** conversion layer as a rust-proofing paint base; **anodizing** thickens the protective oxide on **aluminum** or **magnesium** in an acid bath (workpiece as anode); and **organic coatings** (paints, epoxies) act as barriers whose UV binder breakdown is called **chalking**.
4. **Inhibitors:** chemical additives dissolved in closed fluid systems (cooling towers, boilers) that adsorb onto the metal surface to slow anodic or cathodic reactions.
5. **Environmental modification:** deaeration (removing dissolved $\text{O}_2$ from boiler feedwater), lowering temperature, or dehumidifying air.

---

## 7. Self-checks

> [!question]- 1. Why does gray cast iron have much higher damping capacity and compressive strength than tensile strength, and how does magnesium change it?
> > [!success]- Answer
> > Graphite **flakes** concentrate tensile stress like internal cracks, causing brittle tension failure; under compression, load transfers across closed flakes (3 to 4 times higher compressive strength), and flake friction damps vibration. Adding **magnesium** (or cerium) grows graphite as **spheroids (nodules)**, removing sharp stress concentrators to yield ductile iron.

> [!question]- 2. Which stainless steel family is non-magnetic when annealed, and why does welding `304` stainless risk weld decay?
> > [!success]- Answer
> > **Austenitic** stainless steels (`200`/`300` series, FCC) are non-magnetic when annealed. Welding heats the HAZ to 500 to 800 deg C, precipitating **chromium carbides ($\text{Cr}_{23}\text{C}_6$)** at grain boundaries and depleting adjacent Cr below 12 %, causing intergranular attack unless `304L` or Ti/Nb-stabilized (`321`/`347`) grades are used.

> [!question]- 3. Why is thermally tempered glass three to four times stronger in bending than annealed glass?
> > [!success]- Answer
> > Air quenching puts the outer skin in **residual compressive stress** balanced by interior tension; applied bending must overcome this prestress before surface microcracks see net tension.

> [!question]- 4. A polymer has $M_n = 37{,}000\text{ g/mol}$ and $M_w = 41{,}900\text{ g/mol}$. Find its PDI and explain why $M_w \ge M_n$.
> > [!success]- Answer
> > $\text{PDI} = 41{,}900 / 37{,}000 = 1.13$. Because $M_w$ weights each chain by its mass ($\propto M_i^2$) rather than count, heavier chains pull $M_w$ above $M_n$ whenever chain lengths vary.

> [!question]- 5. In a continuous aligned glass-epoxy composite ($E_f = 69\text{ GPa}$, $E_m = 3.4\text{ GPa}$, $V_f = 0.30$), why is $E_{cl} = 23.1\text{ GPa}$ nearly five times $E_{ct} = 4.76\text{ GPa}$?
> > [!success]- Answer
> > Under longitudinal tension (isostrain), stiff fibers carry 89.7 % of the load in parallel ($E_f V_f + E_m V_m$). Under transverse tension (isostress), load passes in series through the compliant epoxy matrix.

> [!question]- 6. If zinc-coated steel and tin-coated steel are both scratched in aerated water, which steel core corrodes faster?
> > [!success]- Answer
> > **Tin-plated** steel corrodes faster. **Zinc is anodic to steel** and sacrifices itself to protect exposed steel; **tin is cathodic to steel**, turning the scratch into a small steel anode coupled to a large tin cathode.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Numeric problems on engineering materials and corrosion fall into ten standard patterns; recognition items (the majority of board questions) are grouped in Pattern 11.

| Pattern | Spot it | 3-Minute Steps | Sanity check |
|---|---|---|---|
| **1. AISI / SAE & $CE$** | 4- or 5-digit steel code (`4140`, `52100`) or weldability | 1st digit = family (`1` C/Mn, `2` Ni, `3` Ni-Cr, `4` Mo, `5` Cr, `6` Cr-V, `8` Ni-Cr-Mo, `9` Si-Mn); last 2 (or 3) $\div 100 = \%\text{C}$. $CE_{\text{IIW}} = \%\text{C} + \%\text{Mn}/6 + (\%\text{Cr}+\%\text{Mo}+\%\text{V})/5 + (\%\text{Ni}+\%\text{Cu})/15$. Cast iron: $CE = \%\text{C} + (\%\text{Si}+\%\text{P})/3$. | `1020` $CE \approx 0.28$; `4140` $CE \approx 0.77$ |
| **2. Plate weight** | $t \times w \times L$ of steel or cast-iron plate | Convert to in (or ft); $V = t w L$. Steel $\gamma = 0.2836\text{ lb/in}^3$ ($490\text{ lb/ft}^3$); cast iron $640\text{ lb/ft}^3$ or $\text{SG}\times 62.4$. $W = \gamma V$; $\text{lb}\times 0.45359 = \text{kg}$. | $1\text{ in}$ steel plate = $40.8\text{ lb/ft}^2$ |
| **3. Hardness & alloy $\rho$** | "BHN = 300, find UTS" or "density of 70Cu-30Zn" | Steel: $\text{UTS (ksi)} \approx 0.50\,\text{HB}$, $\text{UTS (MPa)} \approx 3.45\,\text{HB}$. Alloy: $\rho = 1/\sum(w_i/\rho_i)$. | $\rho_{\text{alloy}}$ lies between pure metals |
| **4. Polymer MW** | Table of $M_i$ with $x_i$ or $w_i$ | $M_n = \sum x_i M_i$; $w_i = x_i M_i/M_n$; $M_w = \sum w_i M_i$; $\text{PDI}=M_w/M_n$; $DP_n = M_n/m_{\text{mer}}$. | $M_w \ge M_n$ always |
| **5. Crystallinity** | $\rho_c$, $\rho_a$, $\rho_s$ given | $\%\text{ cryst} = 100 \cdot \dfrac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)}$. | $\rho_a < \rho_s < \rho_c$; 0 to 100 % |
| **6. Composites** | $E_f, E_m, V_f$, longitudinal/transverse, $l_c$ | $V_m = 1 - V_f$; $E_{cl} = E_f V_f + E_m V_m$; $F_f/F_c = E_f V_f / E_{cl}$; $E_{ct} = (V_f/E_f + V_m/E_m)^{-1}$; $l_c = \sigma_f^* d / (2\tau_c)$. | $E_{ct} \ll E_{cl}$ |
| **7. Cell EMF & Nernst** | Two $E^\circ$ values, concentrations | Larger $E^\circ$ = cathode; $E^\circ_{\text{cell}} = E^\circ_c - E^\circ_a$; $E = E^\circ - \frac{0.05916}{n}\log_{10}([\text{anode}]^a/[\text{cathode}]^c)$; $\Delta G^\circ = -nFE^\circ$. | $\Delta G^\circ < 0$ for spontaneous cell |
| **8. CPR & Faraday** | Mass loss $W$ (mg), area $A$, time $t$ (h) | $\text{CPR (mm/yr)} = 87.6 W/(\rho A_{\text{cm}^2} t)$; $\text{mpy} = \text{mm/yr}/0.0254 = 534 W/(\rho A_{\text{in}^2} t)$. | $1\text{ mm/yr} \approx 39.4\text{ mpy}$ |
| **9. Anode life** | Anode mass $m$, current $I$, efficiency $\eta$ | $Q = (m/M)nF$ ($m$ in g); $t = \eta Q / I$ ($\div 3.1536\times 10^7\text{ s/yr}$). | 2 to 10 yr typical |
| **10. PBR** | Oxide formula, $\rho_m, \rho_{\text{ox}}, M_m, M_{\text{ox}}$ | $\text{PBR} = \dfrac{M_{\text{ox}}\rho_m}{n M_m \rho_{\text{ox}}}$ ($n$ = metal atoms per oxide). | $1 \le \text{PBR} \le 2$ protective |

**Pattern 11. Recognition of materials, grades, and corrosion terms**

| The question describes | The answer is |
|---|---|
| Product of blast furnace (~4 % C); raw iron | **pig iron** |
| Furnace used to remelt pig iron + scrap for cast iron | **cupola furnace** |
| Puddling furnace product, $<0.10\%$ C, slag fibers, shock-resistant | **wrought iron** |
| Strongly deoxidized steel (Si or Al), quiet in mold | **killed steel** |
| Incompletely deoxidized low-C steel with clean skin | **rimmed steel** |
| Highest-Fe iron ore (~72.5 % pure) / chief commercial ore (~70 % pure) | **magnetite** / **hematite** (brown = **limonite**, poorest = **siderite**) |
| `10xx` / `11xx` / `13xx` / `23xx` / `40xx-41xx` / `43xx` / `5xxx` / `92xx` | plain-C / free-cutting / Mn / Ni / Mo & Cr-Mo / Ni-Cr-Mo / Cr / Si-Mn |
| `18-8` stainless steel (`302`/`304`) | **18 % Cr, 8 % Ni** (austenitic, non-magnetic) |
| Minimum Cr for stainless steel | **10.5 to 12 % Cr** (board: 10, 11 or 12 %) |
| Red hardness in HSS (`18-4-1`) | **tungsten** (18 % W, 4 % Cr, 1 % V) + **cobalt** |
| Non-magnetic manganese steel (12 % Mn, 1.2 % C) | **Hadfield austenitic manganese steel** |
| Cast iron: flakes / spheres (Mg or Ce) / cementite / temper rosettes / wormy | **gray** / **ductile (nodular)** / **white** / **malleable** / **CGI** |
| Wrought Al series: `1xxx`, `2xxx`, `3xxx`, `4xxx`, `5xxx`, `6xxx`, `7xxx` | pure, Cu, Mn, Si, Mg, Mg+Si, Zn |
| Brass vs bronze | **Cu-Zn** vs **Cu-Sn** |
| `70-30` brass / `60-40` brass / seawater condenser brass (+1 % Sn) | **cartridge brass** / **Muntz metal** / **admiralty metal** |
| Lightest commercial structural metal | **magnesium** (Al is 2nd lightest) |
| Highest specific strength structural alloy / highest $T_m$ metal | **titanium alloys** / **tungsten** |
| Ni-Cu alloy / Ni-Cr-Fe / Ni-Mo / low-expansion Ni-Fe | **Monel** / **Inconel** / **Hastelloy** / **Invar** |
| Basic building block of silicate ceramics; 60 % of crust | **$\text{SiO}_4^{4-}$ tetrahedron**; **feldspar** |
| Polymers: linear/branched (melt on heating) vs 3D network vs >200 % strain | **thermoplastic** vs **thermoset** vs **elastomer** |
| Synthetic oil-resistant rubber / PTFE trade name / polyamide | **neoprene** / **Teflon** / **nylon** |
| Single-crystal vapor-grown fiber | **whisker** |
| Corrosion in tight gap / Cr-carbide grain-boundary attack / brass Zn loss | **crevice** / **intergranular (weld decay)** / **dezincification** |
| Zinc coating on steel / zinc dust tumbling / phosphate coating / Al oxide bath | **galvanizing** / **sherardizing** / **parkerizing** / **anodizing** |

---

## Appendix A. Formula sheet

**Alloying, weight, and hardness**

| Quantity | Relation | Symbols and units |
|---|---|---|
| IIW Carbon Equivalent | $CE_{\text{IIW}} = \%\text{C} + \dfrac{\%\text{Mn}}{6} + \dfrac{\%\text{Cr}+\%\text{Mo}+\%\text{V}}{5} + \dfrac{\%\text{Ni}+\%\text{Cu}}{15}$ | wt% of elements; $<0.35$ weldable |
| Cast iron CE | $CE_{\text{cast}} = \%\text{C} + \dfrac{\%\text{Si}+\%\text{P}}{3}$ | eutectic at 4.30 |
| Steel UTS from Brinell | $\text{UTS (ksi)} \approx 0.50\,\text{HB}$; $\text{UTS (MPa)} \approx 3.45\,\text{HB}$ | HB Brinell hardness |
| Alloy density (from wt%) | $\rho_{\text{alloy}} = \left(\sum w_i/\rho_i\right)^{-1}$ | $w_i$ weight fraction |

**Ceramics, polymers, and composites**

| Quantity | Relation | Symbols and units |
|---|---|---|
| Flexural strength (3-pt) | $\sigma_{fs} = \dfrac{3 F_f L}{2 b d^2}$ | $F_f$ fracture load, $L$ span, $b,d$ width, depth |
| Molecular weights | $M_n = \sum x_i M_i$; $M_w = \sum w_i M_i$; $\text{PDI} = M_w/M_n$ | $x_i$ number frac, $w_i$ weight frac |
| Degree of polymerization | $DP_n = M_n / m$ | $m$ mer molar mass |
| Percent crystallinity | $\%\text{ cryst} = \dfrac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)}\times 100$ | $\rho_c, \rho_a, \rho_s$ densities |
| Composite density | $\rho_c = \rho_f V_f + \rho_m V_m$ | $V_f + V_m = 1$ |
| Longitudinal modulus | $E_{cl} = E_f V_f + E_m V_m$; $\dfrac{F_f}{F_c} = \dfrac{E_f V_f}{E_{cl}}$ | isostrain upper bound |
| Transverse modulus | $E_{ct} = \left(\dfrac{V_f}{E_f} + \dfrac{V_m}{E_m}\right)^{-1}$ | isostress lower bound |
| Critical fiber length | $l_c = \dfrac{\sigma_f^* d}{2\tau_c}$ | $\sigma_f^*$ fiber UTS, $d$ dia, $\tau_c$ shear limit |

**Electrochemistry and corrosion**

| Quantity | Relation | Symbols and units |
|---|---|---|
| Cell potential & $\Delta G^\circ$ | $E^\circ_{\text{cell}} = E^\circ_c - E^\circ_a$; $\Delta G^\circ = -n F E^\circ_{\text{cell}}$ | $F = 96{,}485\text{ C/mol}$ |
| Nernst equation (25 deg C) | $E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{0.05916}{n}\log_{10}\dfrac{[\text{anode}]^a}{[\text{cathode}]^c}$ | molar concentrations |
| Corrosion penetration rate | $\text{CPR (mm/yr)} = \dfrac{87.6 W}{\rho A t}$ ($A\text{ cm}^2$); $\text{mpy} = \dfrac{534 W}{\rho A_{\text{in}^2} t}$ | $W$ mg, $\rho$ g/cm$^3$, $t$ h |
| Faraday's law | $Q = \dfrac{m}{M} n F$; $i = \dfrac{n F \dot{m}''}{M}$ | $m$ g, $i$ A/m$^2$ |
| Pilling-Bedworth ratio | $\text{PBR} = \dfrac{M_{\text{ox}}\rho_m}{n M_m \rho_{\text{ox}}}$ | $n$ metal atoms per oxide |

---

## Appendix B. Board traps

1. **Steel vs. cast iron carbon.** Steels sit below ~2.14 % C (1.7 % in older reviewers); cast irons sit above (commercial 2 to 4 % C). `1020` has 0.20 % C, not 20 % C.
2. **AISI `52100` has 5 digits.** Last three digits (`100`) give 1.00 % C; `2` denotes ~1.5 % Cr.
3. **Austenitic vs. ferritic/martensitic stainless.** `304`/`316` (FCC) are non-magnetic when annealed and not quench-hardenable; `410`/`420`/`440C` and `430` are magnetic.
4. **Manganese bronze is a brass.** (~60 Cu, 40 Zn, 1 Mn) is Cu-Zn, rather than Cu-Sn.
5. **White vs. malleable cast iron.** White iron is as-cast cementite; malleable iron is annealed white iron (temper-carbon rosettes).
6. **Magnesium vs. aluminum.** Magnesium ($\text{SG} = 1.74$) is lightest; aluminum ($\text{SG} = 2.70$) is second lightest.
7. **$M_w \ge M_n$ always.** If $M_w < M_n$, you swapped $x_i$ and $w_i$.
8. **Isostrain vs. isostress.** Longitudinal uses $E_f V_f + E_m V_m$; transverse uses $(V_f/E_f + V_m/E_m)^{-1}$.
9. **Stainless steel in seawater.** Active stainless sits near mild steel; passive stainless sits near the noble end.
10. **Galvanic area ratio.** Small anode + large cathode fails fast; large anode + small cathode is safe.

---

## Appendix C. Source index

The pack was written from standard materials-science and machine-design textbooks, cited by chapter title. Page numbers were not checked in the cloud and none is given.

| Source | Part used | Section |
|---|---|---|
| Callister and Rethwisch, Applications and Processing of Metal Alloys | ferrous/non-ferrous classification, AISI/SAE, stainless, cast irons, Al/Cu/Ti/Mg | 1, 2 |
| Callister and Rethwisch, Structures and Properties of Ceramics | AX/silicate structures, glass transition, tempering, refractories, abrasives | 3 |
| Callister and Rethwisch, Polymer Structures & Characteristics | polymerization, $M_n/M_w$, crystallinity, $T_g/T_m$, viscoelasticity | 4 |
| Callister and Rethwisch, Composites | particle/fiber/structural composites, rule of mixtures, $l_c$ | 5 |
| Callister and Rethwisch, Corrosion and Degradation | EMF/galvanic series, Nernst, CPR, Faraday, PBR, forms of corrosion, CP | 6 |
| Askeland, The Science and Engineering of Materials | cast irons, superalloys, ceramics, polymers, composites, corrosion | 1 to 6 |
| Faires, Design of Machine Elements (Materials chapter) | ironmaking/steelmaking, AISI codes, brasses/bronzes, Ni alloys, tool steels | 1, 2 |
| ASM Handbook | IIW carbon equivalent, stainless grades, tool steels | 1, 2 |

Data (densities, atomic weights, standard potentials, moduli) are standard textbook values rounded to three significant figures.
