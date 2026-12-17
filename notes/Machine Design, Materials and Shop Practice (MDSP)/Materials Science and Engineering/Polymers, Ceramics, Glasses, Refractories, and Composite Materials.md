---
type: reading-pack
area: Machine Design, Materials and Shop Practice
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Nonmetallic & engineering materials"
subtopic:
  - "Plastics & polymers"
  - "Ceramics & refractories"
  - "Ceramics, glass & composites"
concepts:
  - Polymer repeat units, addition and condensation polymerization, Mn, Mw, PDI, and DP
  - Polymer chain architectures, tacticity, copolymers, thermoplastics, thermosets, and elastomers
  - Semicrystalline polymers, density-based crystallinity, Tg versus Tm, viscoelasticity, and stress relaxation
  - Polymer additives, plasticizers, recycling codes, and machining/molding considerations
  - Ceramic ionic and covalent bonding, silicate networks, flexural strength, and porosity scaling
  - Glasses, viscosity reference points, thermal shock resistance, tempering, sagging, and laminated glass
  - Refractories (acid, basic, neutral, special), calcination, abrasives, grit, and natural mineral silicates
  - Particle-reinforced, fiber-reinforced, and structural composites; cermets, cemented carbides, and whiskers
  - Longitudinal and transverse rule of mixtures, load sharing, critical fiber length, and random fiber efficiency
  - Engineering material selection across metals, polymers, ceramics, glasses, refractories, and composites
needs:
  - "[[Atomic Structure, Bonding and Crystallography]]"
  - "[[Mechanical Properties, Dislocations and Strengthening]]"
sources:
  - "Callister and Rethwisch, Materials Science and Engineering: An Introduction, chapters 12, 13, 14, 15, and 16 (cited by chapter only)"
  - "Askeland, The Science and Engineering of Materials, chapters 14, 15, 16, and 17 (cited by chapter only)"
  - "Smith and Hashemi, Foundations of Materials Science and Engineering, chapters 10, 11, and 12 (cited by chapter only)"
  - "Faires, Design of Machine Elements, engineering materials chapter (cited by chapter only)"
  - "[[Atomic Structure, Bonding and Crystallography]]"
  - "[[Mechanical Properties, Dislocations and Strengthening]]"
  - "[[Engineering Materials and Corrosion]]"
status: unread
board-subject: MD
tags:
  - reading-pack
  - materials-science
  - polymers
  - ceramics
  - glasses
  - refractories
  - composites
  - mdsp
---

# Polymers, Ceramics, Glasses, Refractories, and Composite Materials

> [!abstract] What this pack covers
> Metals handle most shaft, gear, and frame loads in mechanical design, yet pumps, seals, furnace linings, cutting inserts, pressure vessels, and aircraft panels depend on nonmetallic solids and engineered mixtures whose behavior follows different microscopic rules. This pack builds directly on the bonding and crystal geometry in [[Atomic Structure, Bonding and Crystallography]] and the deformation and fracture mechanics in [[Mechanical Properties, Dislocations and Strengthening]] to explain how polymers, ceramics, glasses, refractories, and composites are structured, tested, processed, and selected. For ferrous alloys, nonferrous metals, and corrosion chemistry, see the companion pack [[Engineering Materials and Corrosion]].

## 1. Bonding and why nonmetals behave differently

A metallic bar bends permanently before it breaks because non-directional metallic bonding lets close-packed atomic planes slide past one another through dislocation motion, as developed in [[Mechanical Properties, Dislocations and Strengthening]]. Once you replace metallic bonds with covalent backbones, weak intermolecular forces, or rigid ionic-covalent lattices, that single deformation mechanism disappears.

In **polymers**, strong primary covalent bonds hold atoms along the length of a long hydrocarbon or heteroatom chain, while weak secondary van der Waals or hydrogen bonds (introduced in [[Atomic Structure, Bonding and Crystallography]]) hold neighboring chains together. Pulling a thermoplastic stretches and slides chains past one another against those weak secondary forces, which produces low elastic modulus ($0.01$ to $4\text{ GPa}$), low density ($0.9$ to $2.2\text{ g/cm}^3$), thermal expansion near $10\times$ that of metals, and strong temperature sensitivity.

In **ceramics** and **glasses**, primary ionic and directional covalent bonds extend in three dimensions. Moving a dislocation in an ionic crystal would push like-charged ions into contact, creating severe electrostatic repulsion; moving a dislocation in a covalent network requires breaking and reforming stiff directional bonds. Because slip is blocked at room temperature, ceramics exhibit high elastic modulus ($70$ to $450\text{ GPa}$), high hardness, chemical stability, and high compressive strength, yet they fail abruptly in tension when microcracks or pores concentrate stress.

**Composites** combine two or more chemically distinct phases separated by an interface to obtain stiffness, strength, toughness, or thermal performance that neither constituent achieves alone. A stiff, brittle fiber carries the applied tensile load, while a softer continuous matrix binds the fibers, transfers shear stress across the interface, and blunts cracks that form in individual filaments.

![[pcgrc-01-material-classes-comparison.webp|520]]
*Figure 1. Representative specific stiffness, density, thermal expansion, and room-temperature deformation behavior across metals, polymers, ceramics, glasses, and structural composites.*

> [!tip] Quick fact
> At room temperature, plastics expand thermally at roughly $10\times$ the rate of metals and conduct heat poorly. During machining, heat concentrates at the cutting edge rather than diffusing into the workpiece, so sharp tools, low feed heat, and proper cooling are required to avoid gumming or melting.

| Material class | Dominant bonding | Typical density ($\text{g/cm}^3$) | Typical modulus $E$ ($\text{GPa}$) | Typical failure mode at $25^\circ\text{C}$ | Primary engineering niche |
| --- | --- | --- | --- | --- | --- |
| Metals | Metallic | $2.7$ to $8.9$ | $45$ to $210$ | Ductile yielding by dislocation slip | Shafts, gears, frames, springs |
| Polymers | Covalent in-chain; secondary between chains | $0.9$ to $2.2$ | $0.001$ to $4.0$ | Viscoelastic creep, drawing, or crazing | Seals, housings, bearings, pipes |
| Ceramics & refractories | Ionic and directional covalent | $2.3$ to $6.0$ | $150$ to $450$ | Brittle fracture from surface flaws or pores | Furnace linings, insulators, cutting tools |
| Glasses | Amorphous covalent silicate network | $2.2$ to $2.6$ | $60$ to $75$ | Brittle fracture; viscous flow above $T_g$ | Windows, optics, chemical ware |
| Fiber composites | Combined matrix and reinforcement | $1.4$ to $2.1$ | $20$ to $180$ (longitudinal) | Fiber fracture, matrix cracking, delamination | Aircraft structures, pressure vessels, shafts |

## 2. Polymer chemistry and molecular architecture

The word **polymer** comes from the Greek *poly* (many) and *meros* (part). A polymer is a macromolecule built by linking hundreds to tens of thousands of small repeating chemical groups called **repeat units** (derived from **monomers**). In industrial usage, synthetic organic polymers compounded with processing additives are commonly called **plastics**.

> [!info] ASTM definition of a plastic
> ASTM defines a plastic as a material that contains as an essential ingredient one or more organic polymeric substances of large molecular weight, is solid in its finished state, and at some stage in its manufacture or processing into finished articles can be shaped by flow.

### 2.1 Addition and condensation polymerization

Polymers are synthesized by two primary mechanisms:

1. **Addition (chain-growth) polymerization**: Monomers containing carbon-carbon double bonds open their double bonds sequentially in three kinetic stages (initiation, propagation, termination) without producing any chemical byproduct. The repeat unit has the exact same atomic composition as the monomer. Common examples include polyethylene (PE), polypropylene (PP), polyvinyl chloride (PVC), polystyrene (PS), and polytetrafluoroethylene (PTFE, trade name Teflon).
2. **Condensation (step-growth) polymerization**: Difunctional or multifunctional monomers react chemically to form covalent linkages while expelling a small molecule byproduct, usually water ($\text{H}_2\text{O}$) or $\text{HCl}$. Examples include polyamides (Nylon 6,6), polyesters (PET and unsaturated polyester resins), polycarbonates, and phenol-formaldehyde (Bakelite).

### 2.2 Molecular weight distributions and degree of polymerization

Synthetic polymerization never yields chains of a single uniform length. Instead, a polymer batch contains a distribution of chain lengths described by two statistical averages:

- **Number-average molecular weight ($\bar{M}_n$)**: weights each molecular-weight fraction $M_i$ by its number (mole) fraction $x_i$:
$$\bar{M}_n = \sum_i x_i M_i$$
- **Weight-average molecular weight ($\bar{M}_w$)**: weights each fraction $M_i$ by its mass fraction $w_i = \frac{x_i M_i}{\sum_j x_j M_j}$:
$$\bar{M}_w = \sum_i w_i M_i$$

Because heavier chains contribute more to mass than to count, $\bar{M}_w \ge \bar{M}_n$ always holds, with equality only for a perfectly monodisperse sample. The breadth of the distribution is measured by the **polydispersity index (PDI)**:
$$\text{PDI} = \frac{\bar{M}_w}{\bar{M}_n} \ge 1$$

The average number of repeat units per chain is the **degree of polymerization ($\text{DP}$)**, computed by dividing the average molecular weight by the repeat-unit molar mass $m$:
$$\text{DP}_n = \frac{\bar{M}_n}{m}, \qquad \text{DP}_w = \frac{\bar{M}_w}{m}$$

Longer chains (higher $\bar{M}_n$ and $\text{DP}$) entangle more heavily like longer strands of cooked spaghetti, raising melt viscosity, tensile strength, impact toughness, and melting temperature up to an asymptotic plateau.

> [!example] Worked Example 1: Molecular Weight, PDI, and Degree of Polymerization
> A batch of polypropylene ($\text{C}_3\text{H}_6$) has the following mole-fraction distribution of chain molecular weights:
>
> | Fraction $i$ | $M_i$ ($\text{g/mol}$) | Mole fraction $x_i$ |
> | --- | --- | --- |
> | 1 | $15{,}000$ | $0.06$ |
> | 2 | $30{,}000$ | $0.16$ |
> | 3 | $45{,}000$ | $0.28$ |
> | 4 | $60{,}000$ | $0.24$ |
> | 5 | $75{,}000$ | $0.18$ |
> | 6 | $90{,}000$ | $0.08$ |
>
> **(a)** Compute $\bar{M}_n$, $\bar{M}_w$, $\text{PDI}$, $\text{DP}_n$, and $\text{DP}_w$ for this polypropylene batch using atomic weights $\text{C} = 12.011$, $\text{H} = 1.008$, $\text{N} = 14.007$, and $\text{O} = 15.999\text{ g/mol}$.
> **(b)** Determine $\text{DP}_n$ for a Nylon 6,6 polyamide ($\text{C}_{12}\text{H}_{22}\text{N}_2\text{O}_2$) with $\bar{M}_n = 45{,}000\text{ g/mol}$.
>
> **Solution**
>
> **Part (a):** Repeat-unit molar mass of polypropylene ($\text{C}_3\text{H}_6$):
> $$m_{\text{PP}} = 3(12.011) + 6(1.008) = 42.081\text{ g/mol}$$
>
> Compute $\bar{M}_n = \sum x_i M_i$:
> $$\bar{M}_n = 0.06(15{,}000) + 0.16(30{,}000) + 0.28(45{,}000) + 0.24(60{,}000) + 0.18(75{,}000) + 0.08(90{,}000) = 53{,}400\text{ g/mol}$$
>
> Convert each mole fraction to a weight fraction $w_i = x_i M_i / \bar{M}_n$:
> - $w_1 = 900 / 53{,}400 = 0.01685$, $w_2 = 4{,}800 / 53{,}400 = 0.08989$, $w_3 = 12{,}600 / 53{,}400 = 0.23596$
> - $w_4 = 14{,}400 / 53{,}400 = 0.26966$, $w_5 = 13{,}500 / 53{,}400 = 0.25281$, $w_6 = 7{,}200 / 53{,}400 = 0.13483$ (sum $= 1.0000$)
>
> Compute $\bar{M}_w = \sum w_i M_i$:
> $$\bar{M}_w = 0.01685(15{,}000) + 0.08989(30{,}000) + 0.23596(45{,}000) + 0.26966(60{,}000) + 0.25281(75{,}000) + 0.13483(90{,}000) = 60{,}842.7\text{ g/mol}$$
>
> Polydispersity index and degrees of polymerization:
> $$\text{PDI} = \frac{60{,}842.7}{53{,}400} = 1.1394$$
> $$\text{DP}_n = \frac{53{,}400}{42.081} = 1{,}269, \qquad \text{DP}_w = \frac{60{,}842.7}{42.081} = 1{,}446$$
>
> **Part (b):** Repeat-unit molar mass of Nylon 6,6 ($\text{C}_{12}\text{H}_{22}\text{N}_2\text{O}_2$):
> $$m_{\text{nylon}} = 12(12.011) + 22(1.008) + 2(14.007) + 2(15.999) = 226.320\text{ g/mol}$$
> $$\text{DP}_n = \frac{45{,}000}{226.320} = 198.8 \approx 199$$
>
> **Physical check:** $\bar{M}_w > \bar{M}_n$ so $\text{PDI} > 1$, and Nylon 6,6 needs far fewer repeat units than polypropylene to reach a similar molecular weight because its condensation repeat unit is more than $5\times$ heavier.

### 2.3 Chain architecture and stereoisomerism

Polymer properties depend as heavily on how chains are shaped and connected as on their chemical formula:

- **Linear chains** pack closely and slide past each other when heated (HDPE, PVC, Nylon, PMMA).
- **Branched chains** carry side branches that hinder close packing, which lowers density and crystallinity (LDPE).
- **Cross-linked chains** have covalent bridges linking adjacent chains at intervals, preventing viscous flow while permitting elastic recoil when light (vulcanized elastomers).
- **Network polymers** form dense three-dimensional covalent webs from trifunctional or higher monomers (epoxies, phenolics, melamine-formaldehyde).

For asymmetric vinyl monomers ($\text{CH}_2\text{-CHR}$ such as polypropylene), **stereoisomerism (tacticity)** governs whether chains can fold into crystals:
- **Isotactic**: all side groups $\text{R}$ sit on the same side of the backbone (produced by stereospecific catalysts; packs regularly and crystallizes readily).
- **Syndiotactic**: side groups alternate regularly from side to side (also crystallizable).
- **Atactic**: side groups sit randomly along both sides (steric clutter blocks regular packing, so the polymer stays amorphous).

When two different monomers are polymerized together, the resulting **copolymer** can be arranged as random, alternating, block, or graft sequences. For example, styrene-butadiene rubber (SBR) is a random copolymer used in tires, whereas ABS combines acrylonitrile (chemical and heat resistance), butadiene (impact toughness), and styrene (stiffness and surface gloss).

![[pcgrc-02-polymer-architectures-tacticity.webp|520]]
*Figure 2. Polymer molecular architectures (linear, branched, cross-linked, network) and stereoisomeric tacticity (isotactic, syndiotactic, atactic).*

### 2.4 Thermoplastics, thermosets, elastomers, and additives

Mechanical response to heat divides commercial polymers into three engineering families:

1. **Thermoplastics** consist of linear or branched chains held together only by secondary bonds. Heating weakens those secondary bonds so the polymer softens and flows reversibly without chemical change; cooling restores rigidity. They are shaped rapidly by injection molding, extrusion, blow molding, and thermoforming, and they can be remelted and recycled.
2. **Thermosets** cure through irreversible primary covalent cross-linking into a rigid 3D network. Once cured, reheating cannot melt them; excessive heat causes charring and thermal degradation. Typical thermosets include phenolics (Bakelite), melamine-formaldehyde, epoxies, and unsaturated polyester resins. They are formed by compression molding, transfer molding, or resin transfer molding.
3. **Elastomers** are lightly cross-linked amorphous polymers operating above their glass transition temperature ($T_g$). Under load, coiled chains uncoil to large elastic extensions (typically $>200\%$), and the sparse covalent cross-links (introduced in natural rubber by sulfur vulcanization) pull the chains back to their original coiled state upon unloading. Natural rubber is harvested from the milky sap called **latex**; **Neoprene** (polychloroprene, synthesized via monovinyl acetylene chemistry) is an oil- and weather-resistant synthetic elastomer.

> [!warning] Polyester classification trap
> In polymer chemistry, "polyester" refers to any polymer with ester linkages. **Polyethylene terephthalate (PET)** used in beverage bottles is a linear **thermoplastic**, whereas **unsaturated polyester resins** cured with styrene in fiberglass hulls are cross-linked **thermosets**. When a board question lists "polyester" among thermosetting plastics alongside phenolics, epoxies, and melamines, it refers to thermosetting unsaturated polyester resin.

Raw polymer resins are rarely used pure. Compounders add **plasticizers** (small organic molecules that wedge between chains, lowering $T_g$ and increasing flexibility, as in flexible PVC tubing), **fillers** (wood flour, talc, glass spheres, or carbon black to raise stiffness, abrasion resistance, or cut cost), **stabilizers** (UV absorbers and antioxidants), **flame retardants**, and **colorants**.

> [!tip] Quick fact
> Standard resin identification codes pair directly with everyday mechanical and packaging roles:
> - **1 (PET / PETE)**: clear beverage bottles, synthetic fibers
> - **2 (HDPE)**: milk jugs, detergent and motor-oil bottles, molded toys (linear, high crystallinity)
> - **3 (PVC)**: rigid pipe, clear chemical bottles, flexible wire insulation (when plasticized)
> - **4 (LDPE)**: grocery bags, squeeze bottles, food wraps (branched, lower density)
> - **5 (PP)**: labels, bottle caps, automotive battery cases, housewares
> - **6 (PS)**: rigid packaging, expanded foam (Styrofoam) cups and clamshells

## 3. Polymer crystallinity and viscoelasticity

Unlike metals, which crystallize nearly $100\%$, polymers never crystallize completely because entangled chain segments get trapped in disordered amorphous zones between folded-chain crystalline lamellae (organized into radiating **spherulites**).

### 3.1 Degree of crystallinity from density

Because folded chains in crystalline lamellae pack more tightly than tangled amorphous coils ($\rho_c > \rho_a$), a specimen's measured bulk density $\rho_s$ determines its **weight percent crystallinity**:
$$\%\text{crystallinity (by weight)} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)} \times 100\%$$
By contrast, the **volume percent crystallinity** follows a linear volume rule:
$$\%\text{crystallinity (by volume)} = \frac{\rho_s - \rho_a}{\rho_c - \rho_a} \times 100\%$$

Higher crystallinity increases density, elastic modulus (rigidity), tensile strength, and chemical resistance, while lowering optical clarity (spherulites scatter light) and impact ductility.

> [!example] Worked Example 2: Degree of Crystallinity of PTFE from Density
> Polytetrafluoroethylene (PTFE) has a fully crystalline density $\rho_c = 2.301\text{ g/cm}^3$ and a fully amorphous density $\rho_a = 2.000\text{ g/cm}^3$.
> **(a)** A sintered PTFE bushing has a measured density of $\rho_s = 2.185\text{ g/cm}^3$. Compute both its weight percent crystallinity and its volume percent crystallinity.
> **(b)** What bulk density $\rho_s$ is required to achieve $80.0\text{ wt\%}$ crystallinity?
>
> **Solution**
>
> **Part (a):** Weight percent crystallinity:
> $$\%\text{cryst}_{\text{wt}} = \frac{2.301(2.185 - 2.000)}{2.185(2.301 - 2.000)} \times 100\% = \frac{2.301(0.185)}{2.185(0.301)} \times 100\% = \frac{0.42569}{0.65769} \times 100\% = 64.72\%$$
>
> Volume percent crystallinity:
> $$\%\text{cryst}_{\text{vol}} = \frac{2.185 - 2.000}{2.301 - 2.000} \times 100\% = \frac{0.185}{0.301} \times 100\% = 61.46\%$$
>
> **Part (b):** Let $W_c = 0.800$. Solving $W_c = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)}$ for $\rho_s$:
> $$\frac{1}{\rho_s} = \frac{W_c}{\rho_c} + \frac{1 - W_c}{\rho_a} = \frac{0.800}{2.301} + \frac{0.200}{2.000} = 0.347675 + 0.100000 = 0.447675\text{ cm}^3/\text{g}$$
> $$\rho_s = \frac{1}{0.447675} = 2.2338\text{ g/cm}^3$$
>
> **Physical check:** Weight crystallinity ($64.72\%$) always exceeds volume crystallinity ($61.46\%$) because the crystalline phase is denser than the amorphous phase.

### 3.2 Glass transition ($T_g$) vs. melting ($T_m$)

Semicrystalline polymers undergo two distinct thermal transitions:

- **Glass transition temperature ($T_g$)**: occurs in the **amorphous** regions. Below $T_g$, chain segments are frozen in place and the polymer is hard and glassy. Above $T_g$, secondary bonds loosen enough for cooperative chain-segment motion, and the amorphous phase turns leathery or rubbery.
- **Melting temperature ($T_m$)**: occurs only in the **crystalline** regions, where ordered folded-chain lamellae lose their long-range lattice order and become a viscous liquid. Completely amorphous polymers (such as atactic polystyrene or PMMA) have a $T_g$ but **no $T_m$**.

For most semicrystalline polymers, $T_g$ lies roughly between $0.5 T_m$ and $0.8 T_m$ when both are measured in Kelvin. Stiff backbone rings (as in polycarbonate or PET), bulky side groups (polystyrene), hydrogen bonding (Nylon), and cross-linking all restrict chain rotation and raise $T_g$.

![[pcgrc-03-polymer-modulus-stress-strain.webp|520]]
*Figure 3. Left: log relaxation modulus versus temperature for amorphous, semicrystalline, and cross-linked polymers showing $T_g$ and $T_m$. Right: contrasting stress-strain curves of brittle, plastic (with cold drawing), and elastomeric polymers.*

### 3.3 Viscoelasticity and stress relaxation

At ordinary service temperatures, polymers behave neither as purely elastic Hookean solids nor as purely viscous Newtonian fluids; they exhibit **viscoelasticity**, so their stress-strain response depends on both time and temperature. Rubber, plastics, and heated glass display strong viscoelasticity, whereas structural metals at room temperature behave as elastoplastic solids (elastic up to yield, then time-independent plastic slip).

Two standard mechanical tests quantify viscoelastic behavior:

- **Creep**: hold stress $\sigma_0$ constant and measure strain $\varepsilon(t)$ increasing over time.
- **Stress relaxation**: hold strain $\varepsilon_0$ constant (as in a bolted polymer flange gasket) and measure stress $\sigma(t)$ decaying over time. The **relaxation modulus** is defined as:
$$E_r(t) = \frac{\sigma(t)}{\varepsilon_0}$$

In the simplest **Maxwell model** (an elastic spring of modulus $E$ in series with a viscous dashpot of viscosity $\eta$), stress decays exponentially with a **relaxation time** $\tau_r = \eta / E$:
$$\sigma(t) = \sigma_0 \exp\!\left(-\frac{t}{\tau_r}\right)$$

> [!example] Worked Example 3: Viscoelastic Stress Relaxation in a Polymer Gasket
> A polymer flange gasket is compressed to a constant strain $\varepsilon_0 = 0.05$, at an initial clamping stress $\sigma_0 = 6.0\text{ MPa}$. After $t_1 = 30\text{ days}$, the measured clamping stress has relaxed to $3.8\text{ MPa}$. Assuming Maxwell exponential relaxation:
> **(a)** Find the relaxation time $\tau_r$ in days.
> **(b)** Compute the remaining stress $\sigma(90\text{ days})$ and the relaxation modulus $E_r(90\text{ days})$.
> **(c)** If the flange requires at least $2.0\text{ MPa}$ to prevent leakage, after how many days must the bolts be retightened?
>
> **Solution**
>
> **Part (a):** From $\sigma(t_1) = \sigma_0 \exp(-t_1 / \tau_r)$:
> $$\tau_r = -\frac{t_1}{\ln(\sigma(t_1)/\sigma_0)} = -\frac{30}{\ln(3.8 / 6.0)} = -\frac{30}{-0.45676} = 65.68\text{ days}$$
>
> **Part (b):** Stress and relaxation modulus at $t = 90\text{ days}$:
> $$\sigma(90) = 6.0 \exp\!\left(-\frac{90}{65.68}\right) = 6.0(0.2540) = 1.524\text{ MPa}$$
> $$E_r(90) = \frac{\sigma(90)}{\varepsilon_0} = \frac{1.524\text{ MPa}}{0.05} = 30.48\text{ MPa}$$
>
> **Part (c):** Time to decay to $\sigma_{\min} = 2.0\text{ MPa}$:
> $$t = -\tau_r \ln\!\left(\frac{\sigma_{\min}}{\sigma_0}\right) = -65.68 \ln\!\left(\frac{2.0}{6.0}\right) = -65.68(-1.09861) = 72.16\text{ days}$$
>
> **Physical check:** At $90\text{ days}$ the stress ($1.524\text{ MPa}$) is already below the $2.0\text{ MPa}$ sealing limit, which matches the earlier retightening deadline of $72.16\text{ days}$.

## 4. Crystalline ceramics and brittle mechanics

A **ceramic** is an inorganic, nonmetallic compound formed between metallic and nonmetallic elements (oxides, nitrides, carbides, and silicates). In [[Atomic Structure, Bonding and Crystallography]], we saw how the cation-to-anion radius ratio ($r_C / r_A$) and electrical neutrality dictate crystal structures such as rock salt ($\text{MgO}$, $\text{NaCl}$), cesium chloride ($\text{CsCl}$), zinc blende ($\text{SiC}$), fluorite ($\text{UO}_2$, $\text{ZrO}_2$), and corundum ($\text{Al}_2\text{O}_3$).

### 4.1 Silicate structures and natural mineral ceramics

Most earth-crust ceramics and traditional refractories are built from the **silica tetrahedron ($\text{SiO}_4^{4-}$)**, a silicon cation bonded covalently and ionically to four oxygen anions at the corners of a tetrahedron. Sharing $0, 1, 2, 3,$ or $4$ corner oxygens produces distinct mineral architectures:

- **3D framework (all 4 corners shared)**: crystalline **quartz** ($\text{SiO}_2$), **flint** (cryptocrystalline silica known for sharp conchoidal fracture), and **feldspar** (mixed aluminosilicates making up roughly $60\%$ of the Earth's crust).
- **2D layered sheets (3 corners shared)**: **clays** (such as kaolinite, which gain plasticity when water lubricates the sheets) and **mica** (thin cleavage sheets possessing the highest dielectric strength among common solid insulators such as glass, porcelain, and quartz).
- **1D chains/fibers**: **asbestos** (naturally fibrous, chemically inert, incombustible silicate minerals, now strictly restricted due to respiratory hazards).

For high-voltage electrical insulators and spark-plug bodies, **high-alumina porcelain ($\text{Al}_2\text{O}_3$)** and **steatite** (magnesium silicate) are chosen for their high dielectric strength, low dielectric loss, and thermal stability.

### 4.2 Flexural testing (modulus of rupture)

Uniaxial tension testing of ceramics is difficult because grips crush the brittle ends and minor misalignment introduces bending stress that shatters the bar prematurely. Instead, engineers measure ceramic fracture strength in **three-point bending**, reporting the **flexural strength** (also called the **modulus of rupture**, $\sigma_{fs}$), which is the maximum tensile stress on the bottom outer fiber at fracture load $F_f$ over support span $L$:

- **Rectangular cross section** (width $b$, height/depth $d$):
$$\sigma_{fs} = \frac{3 F_f L}{2 b d^2}$$
- **Circular cross section** (radius $R$):
$$\sigma_{fs} = \frac{F_f L}{\pi R^3}$$

Because only the small volume near the bottom surface under the center load experiences peak tension, $\sigma_{fs}$ is typically slightly higher than uniaxial tensile strength (fewer critical flaws fall inside the peak-stress zone), while ceramic compressive strength is commonly $5\times$ to $10\times$ larger than tensile strength because compression closes microcracks rather than opening them.

> [!example] Worked Example 4: Three-Point Bending Flexural Strength of Alumina
> A rectangular bar of sintered $\text{Al}_2\text{O}_3$ with width $b = 12\text{ mm}$ and thickness $d = 8\text{ mm}$ is tested in three-point bending across a support span $L = 60\text{ mm}$. Fracture occurs at $F_f = 2{,}450\text{ N}$.
> **(a)** Compute the flexural strength $\sigma_{fs}$ in $\text{MPa}$.
> **(b)** Predict the fracture load $F_f$ for a circular rod of the same alumina having radius $R = 6\text{ mm}$ tested across an $80\text{ mm}$ span.
>
> **Solution**
>
> **Part (a):** Using consistent units ($\text{N}$ and $\text{mm}$, which give $\text{N/mm}^2 = \text{MPa}$):
> $$\sigma_{fs} = \frac{3 F_f L}{2 b d^2} = \frac{3(2{,}450)(60)}{2(12)(8)^2} = \frac{441{,}000}{1{,}536} = 287.11\text{ MPa}$$
>
> **Part (b):** Solve $\sigma_{fs} = \frac{F_f L}{\pi R^3}$ for $F_f$:
> $$F_f = \frac{\sigma_{fs} \pi R^3}{L} = \frac{(287.11)\pi(6)^3}{80} = \frac{194{,}825}{80} = 2{,}435.3\text{ N}$$
>
> **Physical check:** Make sure $d$ is always the dimension parallel to the applied load (vertical height), never the horizontal width $b$, because $d$ is squared in the denominator.

### 4.3 Effect of porosity on elastic modulus and strength

Ceramics are typically fabricated by compacting powders and firing (**sintering**) at high temperature so solid-state diffusion bonds the particles. Residual pores shrink the solid cross section and concentrate local tensile stress. For volume fraction porosity $P$:

- **Elastic modulus degradation**:
$$E = E_0 \left(1 - 1.9 P + 0.9 P^2\right)$$
- **Flexural strength degradation** (exponential, where $n \approx 4$ to $7$ is an empirical constant):
$$\sigma_{fs} = \sigma_0 \exp(-n P)$$

![[pcgrc-04-ceramic-flexural-porosity.webp|520]]
*Figure 4. Left: three-point bending setup and stress distribution for ceramic flexural strength. Right: rapid degradation of ceramic elastic modulus and flexural strength with increasing pore volume fraction $P$.*

> [!example] Worked Example 5: Porosity Limits in Sintered Alumina
> Fully dense $\text{Al}_2\text{O}_3$ has $E_0 = 393\text{ GPa}$, $\sigma_0 = 400\text{ MPa}$, and porosity exponent $n = 4.0$.
> **(a)** Compute $E$ and $\sigma_{fs}$ at $8\%$ porosity ($P = 0.08$).
> **(b)** What is the maximum allowable porosity $P_{\max}$ if the part must maintain $\sigma_{fs} \ge 320\text{ MPa}$, and what is $E$ at that limit?
>
> **Solution**
>
> **Part (a):** At $P = 0.08$:
> $$E = 393\left[1 - 1.9(0.08) + 0.9(0.08)^2\right] = 393(1 - 0.152 + 0.00576) = 393(0.85376) = 335.53\text{ GPa}$$
> $$\sigma_{fs} = 400 \exp(-4.0 \times 0.08) = 400(0.72615) = 290.46\text{ MPa}$$
>
> **Part (b):** Solving $320 = 400 \exp(-4.0 P_{\max})$:
> $$P_{\max} = -\frac{\ln(320 / 400)}{4.0} = -\frac{-0.22314}{4.0} = 0.0558 \quad (5.58\%)$$
> $$E(P_{\max}) = 393\left[1 - 1.9(0.0558) + 0.9(0.0558)^2\right] = 393(0.8968) = 352.45\text{ GPa}$$
>
> **Physical check:** Just $8\%$ porosity drops flexural strength by more than $27\%$ while cutting modulus by about $15\%$, so strength degrades faster with porosity than stiffness does.

## 5. Glasses, viscosity control, and thermal shock

A **glass** is a noncrystalline (amorphous) ceramic produced by fusing silica ($\text{SiO}_2$) with basic oxides and cooling the melt quickly enough that the $\text{SiO}_4^{4-}$ tetrahedra freeze into a disordered network rather than crystallizing into quartz.

Pure fused silica has an ultra-low thermal expansion coefficient and superb thermal shock resistance, but its melting viscosity is so high that shaping it requires temperatures above $1600^\circ\text{C}$. Adding **network modifiers** such as soda ($\text{Na}_2\text{O}$, the most common basic oxide flux in commercial glassmaking) and lime ($\text{CaO}$, which restores chemical durability against water) breaks $\text{Si-O-Si}$ bridges, creating non-bridging oxygens that drop the working temperature by hundreds of degrees. Adding boron oxide ($\text{B}_2\text{O}_3$) produces **borosilicate glass** (Pyrex), which keeps thermal expansion low for laboratory ware and ovenware.

### 5.1 Viscosity reference points

Because glass lacks a sharp melting point, its processing windows are defined by standard viscosity thresholds (in $\text{Pa}\cdot\text{s}$):

| Reference point | Viscosity ($\text{Pa}\cdot\text{s}$) | Physical and manufacturing meaning |
| --- | --- | --- |
| Melting point | $10$ | Fluid enough for refining and gas bubble removal |
| Working point | $10^3$ | Easily shaped by blowing, pressing, or drawing |
| Softening point | $4 \times 10^6$ | Maximum temperature glass can hold without sagging under its own weight |
| Annealing point | $10^{12}$ | Internal thermal stresses relax in roughly $15\text{ min}$ |
| Strain point | $3 \times 10^{13}$ | Below this temperature, fracture occurs before plastic flow; safe cooling threshold |

### 5.2 Glass forming and safety strengthening

Sheet glass is made by the **float process** (molten glass floats across a bath of molten tin to produce parallel, fire-polished faces). Shallow dish-shaped or lightly embossed glass articles are formed by **sagging**, in which a heated glass sheet settles under gravity over a contoured refractory mold.

Because glass fails from microscopic surface flaws loaded in tension, two safety strengthening methods are standard in automotive and architectural engineering:

- **Thermal tempering**: heat glass above $T_g$ (below softening) and quench both surfaces rapidly with cold air jets. The outer skin solidifies first while the interior is still hot and expanded. When the interior later cools and contracts, it pulls the already-rigid surface into **residual compression** while placing the core in tension. An external tensile load must first cancel the surface compressive prestress before any surface crack can open. If broken, tempered glass shatters into small, blunt cubes.
- **Laminated glass**: bonds a tough polymeric interlayer (typically polyvinyl butyral, PVB) between two glass sheets under heat and pressure. Upon impact, the glass may crack, but the sandwiched interlayer holds the fragments in place and prevents penetration (standard for automobile windshields).

![[pcgrc-05-glass-viscosity-tempering.webp|520]]
*Figure 5. Left: viscosity-temperature curves for fused silica, borosilicate, and soda-lime glasses with standard processing points. Right: residual compressive-surface / tensile-core stress profile in thermally tempered glass.*

### 5.3 Thermal shock resistance

Rapid cooling of a hot ceramic or glass contracts the surface faster than the hot interior can follow, generating a biaxial surface tensile stress $\sigma_{\text{th}} = \frac{E \alpha \Delta T}{1 - \nu}$ (or $\sigma_{\text{th}} = E \alpha \Delta T$ for a 1D constrained rod). Fracture occurs when $\sigma_{\text{th}}$ reaches $\sigma_f$, defining the maximum quench temperature drop:
$$\Delta T_{\max} = \frac{\sigma_f (1 - \nu)}{E \alpha} \quad (\text{biaxial plate}), \qquad \Delta T_{\max} = \frac{\sigma_f}{E \alpha} \quad (\text{uniaxial bar})$$

More generally, the **thermal shock resistance parameter** including heat conduction is $\text{TSR} = \frac{\sigma_f k}{E \alpha}$. Low thermal expansion $\alpha$ and low modulus $E$ raise the safe quench temperature drop $\Delta T_{\max}$.

> [!example] Worked Example 6: Thermal Shock Resistance of Three Commercial Glasses
> Compare the maximum safe quench temperature drop $\Delta T_{\max}$ (both biaxial plate and uniaxial bar) for three glasses using the following properties:
>
> | Glass type | $E$ ($\text{GPa}$) | $\alpha$ ($10^{-6}/^\circ\text{C}$) | $\nu$ | $\sigma_f$ ($\text{MPa}$) |
> | --- | --- | --- | --- | --- |
> | Soda-lime | $69$ | $9.0$ | $0.23$ | $69$ |
> | Borosilicate (Pyrex) | $64$ | $3.3$ | $0.20$ | $69$ |
> | Fused silica | $73$ | $0.55$ | $0.17$ | $104$ |
>
> **Solution**
>
> Convert $E$ to $\text{MPa}$ ($1\text{ GPa} = 10^3\text{ MPa}$) so units cancel cleanly:
>
> **1. Soda-lime glass:**
> $$\Delta T_{\max,\text{biax}} = \frac{69(1 - 0.23)}{(69 \times 10^3)(9.0 \times 10^{-6})} = \frac{53.13}{0.621} = 85.6^\circ\text{C}, \qquad \Delta T_{\max,\text{uni}} = \frac{69}{0.621} = 111.1^\circ\text{C}$$
>
> **2. Borosilicate (Pyrex) glass:**
> $$\Delta T_{\max,\text{biax}} = \frac{69(1 - 0.20)}{(64 \times 10^3)(3.3 \times 10^{-6})} = \frac{55.20}{0.2112} = 261.4^\circ\text{C}, \qquad \Delta T_{\max,\text{uni}} = \frac{69}{0.2112} = 326.7^\circ\text{C}$$
>
> **3. Fused silica:**
> $$\Delta T_{\max,\text{biax}} = \frac{104(1 - 0.17)}{(73 \times 10^3)(0.55 \times 10^{-6})} = \frac{86.32}{0.04015} = 2{,}149.9^\circ\text{C}, \qquad \Delta T_{\max,\text{uni}} = \frac{104}{0.04015} = 2{,}590.3^\circ\text{C}$$
>
> **Physical check:** Pouring boiling water ($100^\circ\text{C}$) into a chilled soda-lime glass ($\Delta T_{\max,\text{biax}} = 85.6^\circ\text{C}$) cracks it, whereas Pyrex ($261^\circ\text{C}$) handles kitchen thermal swings with wide margin because its $\alpha$ is nearly $3\times$ smaller.

## 6. Refractories and industrial abrasives

### 6.1 Refractories and slag compatibility

**Refractories** are nonmetallic ceramic materials engineered to withstand extreme temperatures without melting or decomposing, while resisting chemical attack from molten metals, slags, and furnace gases. They line blast furnaces, boilers, kilns, and crucibles, and serve as thermal insulation.

Refractories are classified chemically so the furnace lining matches the slag chemistry (acid linings resist acid slags; basic linings resist basic slags):

- **Fireclay refractories** ($25\%$ to $45\%$ $\text{Al}_2\text{O}_3$, balance $\text{SiO}_2$): economical general-purpose bricks for moderate furnace temperatures.
- **Silica (acid) refractories** (primarily $\text{SiO}_2$): high hot compressive strength up to $1650^\circ\text{C}$; used in glass-tank roofs and acid-slag steel furnaces, but attacked by basic lime slags.
- **Basic refractories** (rich in magnesia $\text{MgO}$, often combined with chromite or dolomite): resist basic slags containing $\text{CaO}$ and $\text{MgO}$ in basic oxygen steelmaking (BOS) furnaces.
- **High-alumina and neutral/special refractories** ($\text{Al}_2\text{O}_3 > 50\%$, $\text{SiC}$, $\text{ZrO}_2$, carbon/graphite): resist both acid and basic slags or serve extreme-temperature crucibles and kiln furniture.

In refractory and ceramic powder processing, **calcination** is the thermal treatment of raw minerals or ores below their fusion temperature to drive off moisture, $\text{CO}_2$, or other volatile constituents, achieve phase stabilization, or render the raw solid friable for crushing.

### 6.2 Abrasives and industrial hard minerals

**Abrasives** are hard, wear-resistant ceramic materials used to grind, cut, lap, and polish softer workpieces. They must combine extreme hardness with enough controlled friability (fracturing to expose fresh sharp edges) and refractoriness to survive grinding heat.

- **Bonded and coated abrasive grains**: crushed to controlled particle sizes called **grit** (higher grit number means finer particles; in abrasive jet machining, typical abrasive particle sizes range from $10$ to $50\ \mu\text{m}$).
- **Synthetic industrial abrasives**: aluminum oxide ($\text{Al}_2\text{O}_3$, tough for steels), silicon carbide ($\text{SiC}$, sharper and harder for cast iron and nonferrous metals), cubic boron nitride ($\text{cBN}$, for hardened steels), and synthetic diamond (measured in carats, where **$1\text{ carat} = 200\text{ mg}$**).
- **Natural mineral abrasives**: **emery** (natural mixture of corundum $\text{Al}_2\text{O}_3$ and magnetite), **corundum**, **garnet**, and **novaculite** (fine-grained microcrystalline silica rock used as an oilstone for sharpening edge tools).

## 7. Composite materials and micromechanics

A **composite** is a multiphase material artificially made from two or more chemically distinct constituents (typically a continuous **matrix** and a dispersed **reinforcement**) separated by a distinct interface. Composites fall into three structural families:

1. **Particle-reinforced composites**:
   - *Large-particle composites*: particles restrain matrix deformation (for example, concrete uses aggregate in a cement paste; adding an **air-entraining agent** to concrete improves workability and freeze-thaw resistance, but the entrained air voids **decrease** compressive strength).
   - **Cermets** (ceramic-metal composites): hard ceramic particles bonded inside a tough metallic matrix. The classic cutting-tool cermet is **cemented carbide** (tungsten carbide $\text{WC}$ or titanium carbide $\text{TiC}$ particles sintered with a ductile **cobalt** binder), which retains cutting hardness up to roughly $1000^\circ\text{C}$.
   - *Dispersion-strengthened composites*: ultra-fine ($10$ to $100\text{ nm}$) inert oxide particles (such as $\text{ThO}_2$ in nickel) block dislocation motion even at elevated temperatures.
2. **Fiber-reinforced composites**: high-strength fibers (E-glass, carbon/graphite, aramid/Kevlar) embedded in a polymer (epoxy, polyester), metal, or ceramic matrix. **Graphite fibers** are carbon strands converted to the stiff graphitic crystal form to carry the main structural load. **Kevlar-epoxy** offers outstanding tensile strength-to-weight and impact toughness for aerospace structures and armor. **Whiskers** are ultra-thin, nearly defect-free single-crystal filaments grown by vapor deposition, with strengths near the theoretical bond limit.
3. **Structural composites**:
   - **Laminates**: stacked plies oriented at varying angles ($0^\circ / \pm 45^\circ / 90^\circ$) to reduce anisotropy. **Clad metals** (such as Alclad aluminum or copper-clad stainless steel) bond two or three metal layers by rolling, welding, or casting to combine surface corrosion or thermal properties with core strength.
   - **Sandwich panels**: two thin, stiff face sheets bonded to a thick, lightweight foam or honeycomb core, to maximize bending stiffness ($EI$) at low weight.

### 7.1 Rule of mixtures for continuous aligned fibers

Consider a unidirectional composite containing fiber volume fraction $V_f$ and matrix volume fraction $V_m = 1 - V_f$.

**Longitudinal loading (parallel to fibers, isostrain condition $\varepsilon_c = \varepsilon_f = \varepsilon_m$):**
Both phases stretch equally, so total force is $F_c = F_f + F_m$, giving the **upper-bound longitudinal modulus** and **composite density**:
$$E_{cl} = E_f V_f + E_m V_m, \qquad \rho_c = \rho_f V_f + \rho_m V_m$$

Because both phases share the same strain, the load carried by the fibers relative to the matrix scales with stiffness times volume fraction:
$$\frac{F_f}{F_m} = \frac{E_f V_f}{E_m V_m}, \qquad \frac{F_f}{F_c} = \frac{E_f V_f}{E_{cl}}$$

When the stiffer, more brittle fibers reach their fracture strain $\varepsilon_f^* = \sigma_f^* / E_f$, the matrix carries stress $\sigma_m' = E_m \varepsilon_f^*$ (below its own ultimate strength). For $V_f$ above the minimum reinforcement threshold, the **longitudinal tensile strength** is:
$$\sigma_{cl}^* = \sigma_f^* V_f + \sigma_m' (1 - V_f)$$

**Transverse loading (perpendicular to fibers, isostress condition $\sigma_c = \sigma_f = \sigma_m$):**
Strains add in series ($\varepsilon_c = \varepsilon_f V_f + \varepsilon_m V_m$), giving the **lower-bound transverse modulus**:
$$\frac{1}{E_{ct}} = \frac{V_f}{E_f} + \frac{V_m}{E_m} \quad \Longrightarrow \quad E_{ct} = \frac{E_f E_m}{V_f E_m + V_m E_f}$$

Because the soft matrix dominates series compliance, $E_{ct}$ stays close to $E_m$, so unidirectional composites are strongly anisotropic.

> [!example] Worked Example 7: Unidirectional Carbon-Epoxy Composite vs. Aluminum and Steel
> A unidirectional carbon-fiber / epoxy composite has $V_f = 0.60$ and $V_m = 0.40$ with:
> - Carbon fiber: $E_f = 230\text{ GPa}$, $\sigma_f^* = 3{,}500\text{ MPa}$, $\rho_f = 1.78\text{ g/cm}^3$
> - Epoxy matrix: $E_m = 3.5\text{ GPa}$, $\rho_m = 1.20\text{ g/cm}^3$
>
> **(a)** Compute $E_{cl}$, $E_{ct}$, $\rho_c$, $\sigma_{cl}^*$, the load ratio $F_f / F_m$, and the fraction of load carried by the fibers $F_f / F_c$.
> **(b)** Compare its longitudinal specific modulus ($E_{cl}/\rho_c$) against Aluminum 6061 ($E = 69\text{ GPa}$, $\rho = 2.70\text{ g/cm}^3$) and structural steel ($E = 207\text{ GPa}$, $\rho = 7.85\text{ g/cm}^3$).
>
> **Solution**
>
> **Part (a):** Longitudinal modulus, transverse modulus, and density:
> $$E_{cl} = 230(0.60) + 3.5(0.40) = 138.0 + 1.4 = 139.40\text{ GPa}$$
> $$E_{ct} = \frac{(230)(3.5)}{(0.60)(3.5) + (0.40)(230)} = \frac{805}{2.10 + 92.0} = 8.55\text{ GPa}$$
> $$\rho_c = 1.78(0.60) + 1.20(0.40) = 1.068 + 0.480 = 1.548\text{ g/cm}^3$$
>
> Fiber fracture strain and matrix stress at fiber fracture:
> $$\varepsilon_f^* = \frac{3{,}500\text{ MPa}}{230{,}000\text{ MPa}} = 0.01522, \qquad \sigma_m' = (3{,}500\text{ MPa})(0.01522) = 53.26\text{ MPa}$$
> $$\sigma_{cl}^* = 3{,}500(0.60) + 53.26(0.40) = 2{,}100 + 21.3 = 2{,}121.3\text{ MPa}$$
>
> Load sharing:
> $$\frac{F_f}{F_m} = \frac{230(0.60)}{3.5(0.40)} = \frac{138.0}{1.4} = 98.57, \qquad \frac{F_f}{F_c} = \frac{138.0}{139.40} = 0.9900 \quad (99.00\%)$$
>
> **Part (b):** Specific modulus $E / \rho$:
> - Carbon-epoxy (longitudinal): $139.40 / 1.548 = 90.1\text{ GPa}/(\text{g/cm}^3)$
> - Aluminum 6061: $69 / 2.70 = 25.6\text{ GPa}/(\text{g/cm}^3)$
> - Structural steel: $207 / 7.85 = 26.4\text{ GPa}/(\text{g/cm}^3)$
>
> **Physical check:** Carbon-epoxy carries $99\%$ of the axial load in the fibers and delivers roughly $3.4\times$ the specific stiffness of steel or aluminum, yet its transverse stiffness ($8.55\text{ GPa}$) is $16\times$ lower than its longitudinal stiffness, which is why multi-angle laminates are required for multiaxial loads.

### 7.2 Critical fiber length and short fibers

In a **short-fiber (discontinuous)** composite, load enters each fiber only through interfacial shear stress $\tau_c$ along its sides, so tensile stress starts at zero at the fiber ends and ramps linearly inward. For the fiber midpoint to reach its full fracture strength $\sigma_f^*$, its length $l$ must equal or exceed the **critical fiber length ($l_c$)**:
$$l_c = \frac{\sigma_f^* d}{2 \tau_c}$$
where $d$ is the fiber diameter and $\tau_c$ is the fiber-matrix interfacial shear strength (or matrix shear yield strength, whichever is smaller).

- When $l > l_c$ (long enough to carry full fiber strength in the middle), the aligned discontinuous tensile strength is:
$$\sigma_{cd}^* = \sigma_f^* V_f \left(1 - \frac{l_c}{2 l}\right) + \sigma_m' (1 - V_f)$$
- When $l < l_c$ (too short for fibers to fracture; fibers pull out of the matrix instead):
$$\sigma_{cd}' = \frac{l \tau_c}{d} V_f + \sigma_m' (1 - V_f)$$
- For **randomly oriented** short fibers, the modulus uses a **fiber efficiency parameter $K$** ($K = 1$ aligned longitudinal, $K = 3/8 = 0.375$ for 2D planar random mats, $K = 1/5 = 0.20$ for 3D random injection-molded parts):
$$E_c = K E_f V_f + E_m V_m$$

![[pcgrc-06-composite-rom-fiber-length.webp|520]]
*Figure 6. Left: longitudinal (isostrain) versus transverse (isostress) rule-of-mixtures modulus bounds against fiber volume fraction. Right: axial stress profile along fibers shorter than, equal to, and longer than the critical fiber length $l_c$.*

> [!example] Worked Example 8: Critical Fiber Length and Short-Fiber E-Glass / Nylon 6,6
> Injection-molded Nylon 6,6 ($E_m = 2.8\text{ GPa}$, $\sigma_m' = 45\text{ MPa}$) is reinforced with $V_f = 0.35$ E-glass fibers ($\sigma_f^* = 3{,}400\text{ MPa}$, $d = 12\ \mu\text{m} = 0.012\text{ mm}$, $E_f = 72.5\text{ GPa}$). The interfacial shear strength is $\tau_c = 25\text{ MPa}$.
> **(a)** Find the critical fiber length $l_c$ in $\text{mm}$.
> **(b)** Compute the aligned composite tensile strength for $l = 4.0\text{ mm}$ ($l > l_c$) and for $l = 0.50\text{ mm}$ ($l < l_c$).
> **(c)** Compute the elastic modulus if the fibers are randomly oriented in a 2D plane ($K = 0.375$) versus 3D random ($K = 0.20$).
>
> **Solution**
>
> **Part (a):** Critical fiber length:
> $$l_c = \frac{\sigma_f^* d}{2 \tau_c} = \frac{(3{,}400\text{ MPa})(0.012\text{ mm})}{2(25\text{ MPa})} = \frac{40.8}{50} = 0.816\text{ mm}$$
>
> **Part (b):** Aligned strength for $l = 4.0\text{ mm} > l_c$:
> $$\sigma_{cd}^* = (3{,}400)(0.35)\left(1 - \frac{0.816}{2 \times 4.0}\right) + 45(0.65) = 1{,}190(0.8980) + 29.25 = 1{,}097.9\text{ MPa}$$
>
> Aligned strength for $l = 0.50\text{ mm} < l_c$:
> $$\sigma_{cd}' = \frac{(0.50)(25)}{0.012}(0.35) + 45(0.65) = 364.58 + 29.25 = 393.8\text{ MPa}$$
>
> **Part (c):** Random-fiber modulus:
> $$E_{2\text{D}} = 0.375(72.5)(0.35) + 2.8(0.65) = 9.516 + 1.820 = 11.34\text{ GPa}$$
> $$E_{3\text{D}} = 0.20(72.5)(0.35) + 2.8(0.65) = 5.075 + 1.820 = 6.89\text{ GPa}$$
>
> **Physical check:** Dropping fiber length below $l_c$ cuts strength by nearly $3\times$ because fibers pull out before reaching their fracture stress.

### 7.3 Engineering selection across nonmetallic classes

Choosing between polymers, ceramics, glasses, refractories, and composites starts by identifying the governing service constraint: operating temperature, chemical/slag environment, tensile vs. compressive load, weight budget, and optical or electrical needs.

![[pcgrc-07-nonmetallic-selection-decision.webp|520]]
*Figure 7. Engineering selection workflow for matching service temperature, load state, and functional requirements to polymers, ceramics, glasses, refractories, and composites.*

## 8. Self-checks

> [!question]- Self-Check 1: Thermoplastic vs. Thermoset Reheating
> Why can an injection-molded HDPE housing be remelted and reshaped, whereas a cured Bakelite electrical switch body chars instead of melting?
>
> > [!success]- Answer
> > HDPE is a linear thermoplastic whose chains are held together only by weak secondary van der Waals bonds; heating overcomes these secondary bonds reversibly so chains slide and flow without breaking primary covalent backbones. Bakelite (phenol-formaldehyde) is a thermoset with dense 3D primary covalent cross-links connecting the entire network; thermal energy cannot slide chains past one another until it becomes high enough to break covalent bonds and chemically decompose (char) the polymer.

> [!question]- Self-Check 2: Polydispersity Index Bounds
> A student reports $\bar{M}_n = 82{,}000\text{ g/mol}$ and $\bar{M}_w = 74{,}000\text{ g/mol}$ for a commercial polypropylene batch. Without checking the raw table, how do you know an arithmetic error occurred?
>
> > [!success]- Answer
> > Because $\bar{M}_w$ weights heavier chains more strongly than $\bar{M}_n$, $\bar{M}_w \ge \bar{M}_n$ (and $\text{PDI} = \bar{M}_w / \bar{M}_n \ge 1$) is a mathematical identity for every molecular-weight distribution. Getting $\bar{M}_w < \bar{M}_n$ guarantees that the two averages were swapped or miscomputed.

> [!question]- Self-Check 3: Amorphous vs. Semicrystalline Thermal Transitions
> Does atactic polystyrene display a sharp melting point $T_m$? Explain in terms of chain packing.
>
> > [!success]- Answer
> > No. In atactic polystyrene, bulky phenyl side groups sit randomly along both sides of the backbone, which stops chains from folding into ordered crystalline lamellae. Because no crystalline phase exists, atactic polystyrene exhibits a glass transition temperature ($T_g \approx 100^\circ\text{C}$) where it softens from a rigid glass into a viscous liquid, but it has no melting temperature $T_m$.

> [!question]- Self-Check 4: Rectangular Beam Orientation in Three-Point Bending
> A rectangular ceramic bar of cross section $10\text{ mm} \times 5\text{ mm}$ is tested in three-point bending. How does the fracture load $F_f$ change if the bar is placed on edge ($b = 5\text{ mm}, d = 10\text{ mm}$) compared with lying flat ($b = 10\text{ mm}, d = 5\text{ mm}$)?
>
> > [!success]- Answer
> > From $F_f = \frac{2 \sigma_{fs} b d^2}{3 L}$, the load capacity scales with $b d^2$. On edge, $b d^2 = 5(10)^2 = 500\text{ mm}^3$; lying flat, $b d^2 = 10(5)^2 = 250\text{ mm}^3$. Placing the bar on edge doubles the fracture load $F_f$.

> [!question]- Self-Check 5: Thermal Tempering Mechanism
> Why does thermal tempering raise the apparent bending strength of soda-lime glass even though the glass composition is unchanged?
>
> > [!success]- Answer
> > Rapid air quenching solidifies the glass surface before the hotter interior contracts, which puts the outer surface into permanent residual compression. Since glass fractures only when surface microcracks experience net tension, an applied bending load must first overcome that surface compression before any crack can open and propagate.

> [!question]- Self-Check 6: Refractory Slag Matching
> Why would a steelmaker avoid lining a basic oxygen steelmaking (BOS) furnace with silica ($\text{SiO}_2$) bricks?
>
> > [!success]- Answer
> > BOS steelmaking produces a basic slag rich in lime ($\text{CaO}$) and magnesia ($\text{MgO}$). Silica is an acid refractory that reacts chemically with basic slags at furnace temperatures to form low-melting silicates, rapidly eroding the lining. Basic refractories such as magnesia ($\text{MgO}$) or magnesia-chromite are used instead.

> [!question]- Self-Check 7: Composite Anisotropy and Load Transfer
> A unidirectional glass-epoxy rod ($V_f = 0.50$, $E_f = 70\text{ GPa}$, $E_m = 3.5\text{ GPa}$) is loaded longitudinally. What percentage of the applied tensile load is carried by the fibers?
>
> > [!success]- Answer
> > Using $F_f / F_c = \frac{E_f V_f}{E_f V_f + E_m V_m} = \frac{70(0.50)}{70(0.50) + 3.5(0.50)} = \frac{35.0}{36.75} = 0.9524$, or $95.2\%$.

> [!question]- Self-Check 8: Concrete Admixture Trade-Off
> How does adding an air-entraining agent affect the compressive strength and durability of Portland cement concrete?
>
> > [!success]- Answer
> > Entraining microscopic air bubbles improves workability and provides expansion relief against freeze-thaw cracking, but the added air voids reduce the solid concrete cross section and lower compressive strength.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Polymer molecular weight and DP
- **Spot it**: Table of chain molecular weights $M_i$ with mole fractions $x_i$ or weight fractions $w_i$, plus a chemical repeat unit.
- **3-Minute Steps**:
  1. Check whether the column gives $x_i$ (mole fraction) or $w_i$ (weight fraction). If $x_i$ is given, compute $\bar{M}_n = \sum x_i M_i$, then $w_i = x_i M_i / \bar{M}_n$, then $\bar{M}_w = \sum w_i M_i$.
  2. If $w_i$ is given, compute $\bar{M}_w = \sum w_i M_i$ directly and $\bar{M}_n = 1 / \sum (w_i / M_i)$.
  3. Compute repeat-unit molar mass $m$ from atomic weights and divide: $\text{DP}_n = \bar{M}_n / m$, $\text{PDI} = \bar{M}_w / \bar{M}_n$.
- **Traps & conventions**: Never compute $\bar{M}_w = \sum x_i M_i$ or forget to subtract the expelled $\text{H}_2\text{O}$ when finding $m$ of a condensation polymer.
- **Sanity check**: Verify $\sum x_i = 1$, $\sum w_i = 1$, and $\bar{M}_w \ge \bar{M}_n$ ($\text{PDI} \ge 1$).

### Pattern 2: Polymer crystallinity from density
- **Spot it**: Given $\rho_c$, $\rho_a$, and either $\rho_s$ or target weight percent crystallinity.
- **3-Minute Steps**:
  1. Confirm whether the question asks for **weight percent** (standard default in Callister) or **volume percent**.
  2. Plug into $\%\text{cryst}_{\text{wt}} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)} \times 100\%$.
  3. To invert for $\rho_s$ given $W_c$, use $\frac{1}{\rho_s} = \frac{W_c}{\rho_c} + \frac{1 - W_c}{\rho_a}$.
- **Traps & conventions**: Do not confuse weight crystallinity with the simpler volume formula $(\rho_s - \rho_a)/(\rho_c - \rho_a)$.
- **Sanity check**: $\rho_s$ must lie strictly between $\rho_a$ and $\rho_c$, and weight crystallinity must be slightly larger than volume crystallinity.

### Pattern 3: Ceramic three-point bending and porosity
- **Spot it**: Rectangular ($b, d$) or circular ($R$) ceramic bar on span $L$ breaking at load $F_f$, or porosity $P$ reducing $E$ and $\sigma_{fs}$.
- **3-Minute Steps**:
  1. Work in $\text{N}$ and $\text{mm}$ so stress lands directly in $\text{MPa}$.
  2. Apply $\sigma_{fs} = \frac{3 F_f L}{2 b d^2}$ (rectangular) or $\sigma_{fs} = \frac{F_f L}{\pi R^3}$ (circular).
  3. For porosity, convert percent to decimal ($8\% \to 0.08$) before evaluating $E = E_0(1 - 1.9 P + 0.9 P^2)$ and $\sigma_{fs} = \sigma_0 e^{-nP}$.
- **Traps & conventions**: Putting diameter $D$ into $R^3$ instead of $R = D/2$ causes an $8\times$ error; swapping $b$ and $d$ mis-squares the wrong dimension.
- **Sanity check**: Typical sintered alumina $\sigma_{fs}$ falls between $200$ and $400\text{ MPa}$.

### Pattern 4: Glass thermal shock ($\Delta T_{\max}$)
- **Spot it**: Glass or ceramic quenched from high temperature, given $E, \alpha, \sigma_f$ (and sometimes $\nu$).
- **3-Minute Steps**:
  1. Put $E$ and $\sigma_f$ in the same stress unit ($\text{MPa}$ or $\text{Pa}$).
  2. If $\nu$ is provided (plate or surface quench), use $\Delta T_{\max} = \frac{\sigma_f(1 - \nu)}{E \alpha}$; if $\nu$ is omitted (1D constrained bar), use $\Delta T_{\max} = \frac{\sigma_f}{E \alpha}$.
- **Traps & conventions**: Forgetting the $10^3$ factor between $\text{GPa}$ and $\text{MPa}$, or forgetting $10^{-6}$ in $\alpha$.
- **Sanity check**: Soda-lime $\Delta T_{\max}$ is near $80$ to $110^\circ\text{C}$; borosilicate is $250$ to $330^\circ\text{C}$; fused silica exceeds $2{,}000^\circ\text{C}$.

### Pattern 5: Composite rule of mixtures and critical length
- **Spot it**: Fiber and matrix properties ($E_f, E_m, \sigma_f^*, V_f$) with longitudinal, transverse, or short-fiber loading.
- **3-Minute Steps**:
  1. Confirm $V_m = 1 - V_f$ (if weight fractions are given instead, convert using densities first).
  2. Longitudinal: $E_{cl} = E_f V_f + E_m V_m$; transverse: $E_{ct} = \frac{E_f E_m}{V_f E_m + V_m E_f}$.
  3. For strength, compute $\varepsilon_f^* = \sigma_f^* / E_f$ and $\sigma_m' = E_m \varepsilon_f^*$ (do not plug matrix ultimate strength $\sigma_m^*$ unless told the matrix yields first).
  4. For short fibers, compute $l_c = \sigma_f^* d / (2\tau_c)$ first to branch between $l > l_c$ and $l < l_c$.
- **Traps & conventions**: Using $E_{cl}$ for transverse loading or forgetting $K$ ($0.375$ for 2D random, $0.20$ for 3D random) for chopped-fiber mats.
- **Sanity check**: $E_m < E_{ct} \ll E_{cl} < E_f$ always holds for stiff fibers in a soft matrix.

### Pattern 6: Rapid nonmetal and composite identification
- **Spot it**: One-line conceptual or terminology question on plastics, glass forming, refractories, minerals, or composite types.
- **3-Minute Steps**:
  1. Match polymer keywords: polyamide $\to$ Nylon; PTFE $\to$ Teflon; chloroprene $\to$ Neoprene; milky rubber sap $\to$ latex; softens reversibly $\to$ thermoplastic; covalent 3D cure $\to$ thermoset; flexibility additive $\to$ plasticizer.
  2. Match ceramic/glass keywords: heating below fusion to expel volatiles $\to$ calcination; shallow dish glass forming $\to$ sagging; highest dielectric strength mineral $\to$ mica; $1\text{ carat} = 200\text{ mg}$; abrasive particle size $\to$ grit; fine silica oilstone $\to$ novaculite; natural corundum abrasive $\to$ emery.
  3. Match composite keywords: ceramic + metal $\to$ cermet (WC + Co cemented carbide up to $1000^\circ\text{C}$); vapor-grown single crystal $\to$ whisker; bonded 2–3 metal sheets $\to$ clad metal.
- **Traps & conventions**: Distinguish thermoplastic PET from thermoset unsaturated polyester, and remember that air-entraining agents decrease concrete strength.
- **Sanity check**: Tie every term back to its bonding or microstructure rather than relying on word similarity alone.

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
| --- | --- | --- |
| Number-average MW | $\bar{M}_n = \sum_i x_i M_i$ | $\text{g/mol}$; $x_i =$ mole fraction |
| Weight-average MW | $\bar{M}_w = \sum_i w_i M_i$, $w_i = x_i M_i / \bar{M}_n$ | $\text{g/mol}$; $\bar{M}_w \ge \bar{M}_n$ |
| Polydispersity index | $\text{PDI} = \bar{M}_w / \bar{M}_n$ | Dimensionless ($\ge 1$) |
| Degree of polymerization | $\text{DP}_n = \bar{M}_n / m$, $\text{DP}_w = \bar{M}_w / m$ | $m =$ repeat-unit molar mass |
| Weight % crystallinity | $\%\text{cryst}_{\text{wt}} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)} \times 100\%$ | $\rho_a < \rho_s < \rho_c$ |
| Volume % crystallinity | $\%\text{cryst}_{\text{vol}} = \frac{\rho_s - \rho_a}{\rho_c - \rho_a} \times 100\%$ | Linear volume fraction |
| Relaxation modulus | $E_r(t) = \sigma(t) / \varepsilon_0$ | $\text{MPa}$ at constant $\varepsilon_0$ |
| Maxwell stress relaxation | $\sigma(t) = \sigma_0 \exp(-t / \tau_r)$, $\tau_r = \eta / E$ | Exponential decay |
| Ceramic flexural strength (rect.) | $\sigma_{fs} = \frac{3 F_f L}{2 b d^2}$ | $d =$ height parallel to load |
| Ceramic flexural strength (circ.) | $\sigma_{fs} = \frac{F_f L}{\pi R^3}$ | $R = D / 2$ |
| Porosity effect on $E$ | $E = E_0 (1 - 1.9 P + 0.9 P^2)$ | $P =$ decimal pore fraction |
| Porosity effect on $\sigma_{fs}$ | $\sigma_{fs} = \sigma_0 \exp(-n P)$ | $n \approx 4$ to $7$ |
| Thermal shock $\Delta T_{\max}$ | $\Delta T_{\max} = \frac{\sigma_f(1 - \nu)}{E \alpha}$ (biaxial); $\frac{\sigma_f}{E \alpha}$ (uniaxial) | $\text{TSR} = \frac{\sigma_f k}{E \alpha}$ |
| Longitudinal composite $E$ | $E_{cl} = E_f V_f + E_m V_m$ | Upper bound (isostrain) |
| Transverse composite $E$ | $E_{ct} = \frac{E_f E_m}{V_f E_m + V_m E_f}$ | Lower bound (isostress) |
| Composite density | $\rho_c = \rho_f V_f + \rho_m V_m$ | $V_f + V_m = 1$ |
| Fiber-to-matrix load ratio | $\frac{F_f}{F_m} = \frac{E_f V_f}{E_m V_m}$ | Longitudinal elastic loading |
| Longitudinal strength | $\sigma_{cl}^* = \sigma_f^* V_f + \sigma_m'(1 - V_f)$ | $\sigma_m' = E_m(\sigma_f^* / E_f)$ |
| Critical fiber length | $l_c = \frac{\sigma_f^* d}{2 \tau_c}$ | Minimum length for full load |
| Discontinuous aligned ($l > l_c$) | $\sigma_{cd}^* = \sigma_f^* V_f \left(1 - \frac{l_c}{2 l}\right) + \sigma_m'(1 - V_f)$ | Ends carry reduced stress |
| Discontinuous aligned ($l < l_c$) | $\sigma_{cd}' = \frac{l \tau_c}{d} V_f + \sigma_m'(1 - V_f)$ | Fiber pull-out regime |
| Random-fiber modulus | $E_c = K E_f V_f + E_m V_m$ | $K = 0.375$ (2D), $0.20$ (3D) |

## Appendix B. Board traps

1. **Swapping $\bar{M}_n$ and $\bar{M}_w$**: $\bar{M}_w$ is always greater than or equal to $\bar{M}_n$; a $\text{PDI} < 1$ is mathematically impossible.
2. **Polyester classification ambiguity**: PET beverage-bottle resin is a linear thermoplastic, while unsaturated polyester resin used in fiberglass composites is a cross-linked thermoset; check the question context before classifying "polyester".
3. **Viscoelasticity vs. elastoplasticity**: Plastics, rubber, and glass exhibit viscoelasticity; metals at room temperature behave as elastoplastic solids.
4. **Weight vs. volume crystallinity**: The standard Callister formula includes the $\rho_c / \rho_s$ factor for weight percent crystallinity; omitting it gives volume percent crystallinity instead.
5. **Amorphous polymers have no $T_m$**: Only semicrystalline polymers exhibit a melting temperature $T_m$; fully amorphous polymers (atactic PS, PMMA) show only $T_g$.
6. **Crystallization and rigidity**: Increasing polymer crystallinity increases rigidity (modulus) and density, while adding plasticizers decreases $T_g$ and increases flexibility.
7. **Thermal expansion of plastics**: Plastics expand at roughly $10\times$ the rate of metals, creating clearance and warpage issues in metal-plastic assemblies and high localized heat during machining.
8. **Three-point bend dimension swap**: In $\sigma_{fs} = 3 F_f L / (2 b d^2)$, $d$ is always the thickness parallel to the applied load; in $\sigma_{fs} = F_f L / (\pi R^3)$, substitute radius $R$ instead of diameter $D$.
9. **Biaxial vs. uniaxial thermal shock**: Surface quenching of plates or vessels creates biaxial tension ($\Delta T_{\max} = \frac{\sigma_f(1 - \nu)}{E \alpha}$), whereas a 1D constrained rod omits $(1 - \nu)$.
10. **Calcination vs. sintering**: Calcination heats raw minerals below fusion to expel volatiles ($\text{H}_2\text{O}$, $\text{CO}_2$) or make them friable; sintering bonds compacted ceramic powders by solid-state diffusion at high temperature.
11. **Tempered vs. laminated glass**: Tempered glass resists fracture through surface compressive prestress and breaks into small blunt cubes; laminated glass uses a polymeric interlayer to hold broken fragments together.
12. **Air-entraining agent in concrete**: Improves workability and freeze-thaw durability, but **decreases** compressive strength because air voids reduce the solid cross-sectional area.
13. **Using $\sigma_m^*$ instead of $\sigma_m'$ in composites**: In $\sigma_{cl}^* = \sigma_f^* V_f + \sigma_m'(1 - V_f)$, $\sigma_m'$ is the matrix stress at the fiber fracture strain $\varepsilon_f^*$, which is much smaller than the matrix's own ultimate strength.
14. **Mixing weight fraction and volume fraction in Rule of Mixtures**: Rule of mixtures formulas require **volume** fractions $V_f$ and $V_m$, never weight fractions, unless densities are equal.

## Appendix C. Source index

- **Callister and Rethwisch**, *Materials Science and Engineering: An Introduction*, chapters 12 (Structures and Properties of Ceramics), 13 (Applications and Processing of Ceramics), 14 (Polymer Structures), 15 (Characteristics, Applications, and Processing of Polymers), and 16 (Composites).
- **Askeland**, *The Science and Engineering of Materials*, chapters 14 (Ceramic Materials), 15 (Polymers), 16 (Composites: Teamwork and Synergy in Materials), and 17 (Construction Materials).
- **Smith and Hashemi**, *Foundations of Materials Science and Engineering*, chapters 10 (Polymeric Materials), 11 (Ceramic Materials), and 12 (Composite Materials).
- **Faires**, *Design of Machine Elements*, engineering materials chapter (nonmetallic machine elements, plastics, and refractory/abrasive applications).
- **Prerequisite and companion packs**: [[Atomic Structure, Bonding and Crystallography]], [[Mechanical Properties, Dislocations and Strengthening]], and [[Engineering Materials and Corrosion]].
- **Generated figures in `Images/`**:
  - `pcgrc-01-material-classes-comparison.webp` (Section 1: nonmetallic vs. metallic property comparison)
  - `pcgrc-02-polymer-architectures-tacticity.webp` (Section 2: polymer chain architectures and tacticity)
  - `pcgrc-03-polymer-modulus-stress-strain.webp` (Section 3: $E_r$ vs. $T$ transitions and polymer stress-strain regimes)
  - `pcgrc-04-ceramic-flexural-porosity.webp` (Section 4: 3-point bending and porosity degradation curves)
  - `pcgrc-05-glass-viscosity-tempering.webp` (Section 5: glass viscosity-temperature curves and tempered residual stress)
  - `pcgrc-06-composite-rom-fiber-length.webp` (Section 7: longitudinal/transverse ROM bounds and critical fiber length)
  - `pcgrc-07-nonmetallic-selection-decision.webp` (Section 7: engineering material selection decision map)
