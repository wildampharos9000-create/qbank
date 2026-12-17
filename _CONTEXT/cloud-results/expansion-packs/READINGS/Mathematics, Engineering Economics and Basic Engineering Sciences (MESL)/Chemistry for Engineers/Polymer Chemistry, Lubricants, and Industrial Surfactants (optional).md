---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
semester: 1st Year - 1st Semester
topic: "Chemistry"
subtopic:
  - "Organic & applied chemistry"
board-subject: MESL
status: unread
sources:
  - "Callister, W. D., & Rethwisch, D. G., Materials Science and Engineering: An Introduction (10th ed., Wiley, Ch. 14–15: Polymer Structures & Characteristics)"
  - "Odian, G., Principles of Polymerization (4th ed., Wiley, Ch. 1–2: Molecular Weight & Step Polymerization)"
  - "Mang, T., & Dresel, W. (Eds.), Lubricants and Lubrication (3rd ed., Wiley-VCH, Ch. 2–6: Base Oils, Additives, Viscosity, Greases)"
  - "API 1509 Annex E (Base Oil Interchangeability Guidelines), ASTM D2270-24 (Viscosity Index), ISO 3448 (ISO VG), ASTM D217 / NLGI Grease Grades"
  - "Rosen, M. J., & Kunjappu, J. T., Surfactants and Interfacial Phenomena (4th ed., Wiley, Ch. 1, 3, 8: Classification, Micellization, HLB & Emulsions)"
tags:
  - Chemistry
  - Polymers
  - Lubricants
  - Tribology
  - Surfactants
  - Optional
needs:
  - "[[Hydrocarbons, Engineering Materials, and Fuels]]"
---

# Polymer Chemistry, Lubricants, and Industrial Surfactants (optional)

> [!abstract] Overview
> - **Section 1** builds on the basic polymer concepts in [[Hydrocarbons, Engineering Materials, and Fuels]] to develop polymer molecular weight distributions ($\overline{M}_n$, $\overline{M}_w$, and dispersity $Đ$), step-growth polymerization control via the Carothers equation, chain tacticity and crystallinity, glass transition ($T_g$) versus melting temperature ($T_m$), the Fox copolymer equation, and Worked Example 1.
> - **Section 2** covers industrial lubricant chemistry: the Stribeck lubrication regimes, API Base Oil Groups I to V, kinematic viscosity and ISO 3448 viscosity grades, ASTM D2270 Viscosity Index calculations, functional additive packages, grease thickener chemistry with NLGI worked penetration grades (ASTM D217), and Worked Example 2.
> - **Section 3** develops industrial surfactant chemistry: amphiphilic structure, the four ionic and nonionic classes, interfacial tension and the Critical Micelle Concentration (CMC), Krafft temperature versus cloud point, the Griffin HLB scale and emulsifier blending for metalworking emulsions, industrial degreasing and froth flotation, and Worked Example 3.
> - **Section 4** provides six folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A–C.

**Sources.** W. D. Callister & D. G. Rethwisch, *Materials Science and Engineering: An Introduction* (10th ed., Ch. 14–15); G. Odian, *Principles of Polymerization* (4th ed., Ch. 1–2); T. Mang & W. Dresel, *Lubricants and Lubrication* (3rd ed., Ch. 2–6); API 1509 Annex E, ASTM D2270-24, ISO 3448, and ASTM D217 (NLGI); M. J. Rosen & J. T. Kunjappu, *Surfactants and Interfacial Phenomena* (4th ed., Ch. 1, 3, 8).

**How to read this pack.** This is an optional expanded-learning pack connecting organic chemistry to three major mechanical engineering material systems: structural polymers, tribological lubricants, and industrial surface-active agents. Each section pairs physical mechanisms with quantitative design calculations (Worked Examples 1–3). Work through the examples step by step before attempting the self-checks in Section 4.

**Assumed background.** Hydrocarbon homologous series (paraffins, olefins, naphthenes, aromatics), organic functional groups, addition versus condensation polymerization, repeat-unit molar mass $M_0$, basic degree of polymerization $DP = \overline{M}_n / M_0$, and thermoplastics versus thermosets from [[Hydrocarbons, Engineering Materials, and Fuels]].

---

## 1. Polymer Molecular Weight Distributions, Step-Growth Control, and Thermal Transitions

In [[Hydrocarbons, Engineering Materials, and Fuels]], a polymer was characterized by a single number-average molecular weight $\overline{M}_n$ and degree of polymerization $DP = \overline{M}_n / M_0$. Real synthetic polymerization never produces chains of identical length. A reactor batch of polyethylene or nylon contains a statistical distribution of chain lengths. Two batches can share the exact same $\overline{M}_n$ yet behave differently during injection molding or impact loading because a small fraction of very long chains entangles strongly and dominates melt viscosity and toughness *(Callister & Rethwisch, Ch. 14, pp. 495–505; Odian, Ch. 1, pp. 19–24)*.

### 1.1 Number-Average ($\overline{M}_n$), Weight-Average ($\overline{M}_w$), and Dispersity ($Đ$)

To capture both chain count and chain mass, polymer engineering uses two statistical averages over the molecular weight distribution, indexed by discrete size fractions $i$ with molar mass $M_i$, mole (number) fraction $x_i = N_i / \sum N_i$, and weight fraction $w_i = (N_i M_i) / \sum (N_i M_i)$ *(Callister & Rethwisch, Ch. 14, pp. 495–505; Odian, Ch. 1, pp. 19–24)*.

> [!info] Number-Average and Weight-Average Molecular Weight
> The **number-average molecular weight** ($\overline{M}_n$) weights every chain equally by count, whereas the **weight-average molecular weight** ($\overline{M}_w$) weights every chain by its mass contribution to the sample.
>
> Formulas:
> $$\overline{M}_n = \sum_i x_i M_i = \frac{\sum_i N_i M_i}{\sum_i N_i}, \qquad \overline{M}_w = \sum_i w_i M_i = \frac{\sum_i N_i M_i^2}{\sum_i N_i M_i}$$
>
> Units: $\text{g/mol}$ (or $\text{kg/mol}$, numerically equal to Daltons $\text{Da}$ or $\text{kDa}$).
>
> *(Callister & Rethwisch, Ch. 14, pp. 495–505; Odian, Ch. 1, pp. 19–24)*

Because heavier chains contribute quadratically ($M_i^2$) to the numerator of $\overline{M}_w$, the weight-average molecular weight is always greater than or equal to the number-average molecular weight ($\overline{M}_w \ge \overline{M}_n$). Their ratio defines the **dispersity** ($Đ$, formerly called the polydispersity index, $\text{PDI}$):

$$Đ = \frac{\overline{M}_w}{\overline{M}_n} \ge 1$$

Equality ($Đ = 1.0$) occurs only for a strictly monodisperse polymer where every chain has the exact same length (such as natural proteins). Commercial thermoplastics typically fall between $Đ = 1.5$ and $Đ = 5.0$, while Ziegler-Natta polyolefins can exceed $Đ = 10$ *(Odian, Ch. 1, pp. 20–24; Callister & Rethwisch, Ch. 14, pp. 497–500)*.

> [!tip] Quick fact
> For any real polymer sample, **$\overline{M}_w \ge \overline{M}_n$** and **$Đ = \overline{M}_w / \overline{M}_n \ge 1$**. Colligative methods (osmometry, end-group titration) measure **$\overline{M}_n$**, whereas light scattering measures **$\overline{M}_w$** and gel permeation chromatography (GPC) maps the full distribution. *(Odian, Ch. 1, pp. 21–24)*

![[poly-lub-01-polymer-mw-and-transitions.webp|520]]
*Left (A): Comparison of a broad commercial polymer molecular weight distribution ($Đ \approx 1.8$) showing $\overline{M}_w > \overline{M}_n$ against a narrow living-polymerization distribution ($Đ \approx 1.08$). Right (B): Specific volume versus temperature showing the slope change at $T_g$ for an amorphous polymer and the sharp first-order volume drop at $T_m$ for a semi-crystalline polymer. Adapted from Callister & Rethwisch Ch. 14–15.*

### 1.2 Step-Growth Polymerization and the Carothers Equation

In addition (chain-growth) polymerization, high-molecular-weight chains form almost immediately even at low monomer conversion because each active radical adds thousands of vinyl monomers in milliseconds. In condensation (step-growth) polymerization (such as Nylon 6,6 or PET), any two molecules with reactive functional ends can couple. Monomers first form dimers, then trimers and oligomers, so **high molecular weight appears only when fractional functional-group conversion $p$ approaches $1.0$** *(Odian, Ch. 2, pp. 40–82)*.

Let $N_0$ be the initial number of bifunctional monomer molecules and $N$ be the number of molecules remaining after a fraction $p = (N_0 - N)/N_0$ of functional groups have reacted. For an equimolar A-A plus B-B system (or an A-B monomer), the number-average degree of polymerization $\overline{X}_n$ follows the **Carothers equation**:

$$\overline{X}_n = \frac{1}{1 - p} \qquad (\text{equimolar, } r = 1)$$

At $p = 0.90$ ($90\%$ conversion), $\overline{X}_n$ is only $10$ monomer units (a brittle wax). Reaching $\overline{X}_n = 100$ requires $p = 0.990$ ($99.0\%$ conversion), and reaching $\overline{X}_n = 200$ requires $p = 0.995$. In industrial polycondensation reactors, vacuum is pulled in the finishing stage specifically to strip out byproduct $\text{H}_2\text{O}$ or $\text{CH}_3\text{OH}$ and drive equilibrium past $p = 0.99$ *(Odian, Ch. 2, pp. 40–82)*.

If one reactant is present in excess, let $r = N_{A,0} / N_{B,0} \le 1$ be the stoichiometric ratio (limiting group in the numerator). Excess B groups cap the chain ends and permanently halt growth once all A groups react. The general **imbalanced Carothers equation** is:

$$\overline{X}_n = \frac{1 + r}{1 + r - 2rp}, \qquad \lim_{p \to 1} \overline{X}_n = \frac{1 + r}{1 - r}$$

Manufacturers intentionally add a small controlled excess of one monomer (or a monofunctional chain stopper) to cap molecular weight and prevent the melt viscosity from climbing too high for extrusion. Under ideal step-growth statistics (Flory most-probable distribution), the weight-average degree of polymerization is $\overline{X}_w = (1 + p)/(1 - p)$, giving a theoretical dispersity of:

$$Đ = \frac{\overline{X}_w}{\overline{X}_n} = 1 + p \longrightarrow 2.0 \quad \text{as } p \to 1$$

> [!tip] Quick fact
> In step-growth polymerization, **even a $1\%$ stoichiometric imbalance ($r = 0.99$) caps the maximum possible degree of polymerization at $\overline{X}_n = (1 + 0.99)/(1 - 0.99) = 199$**, even at $100\%$ conversion ($p = 1$). *(Odian, Ch. 2, pp. 40–82)*

### 1.3 Tacticity, Crystallinity, Thermal Transitions ($T_g$ vs. $T_m$), and the Fox Equation

Whether a linear thermoplastic packs into ordered crystalline lamellae or freezes into a disordered glass depends on chain regularity *(Callister & Rethwisch, Ch. 14–15, pp. 506–560)*:

- **Tacticity (stereoregularity in vinyl polymers $-\text{CH}_2\text{CH(R)}-$):** **Isotactic** chains place all side groups $\text{R}$ on the same side of the backbone; **syndiotactic** chains alternate $\text{R}$ regularly from side to side; **atactic** chains place $\text{R}$ randomly. Isotactic polypropylene packs into dense crystals (high stiffness, $T_m \approx 165\ ^\circ\text{C}$), whereas atactic polypropylene cannot crystallize and remains a soft amorphous gum at room temperature.
- **Chain branching:** Linear **HDPE** packs closely ($70\text{–}90\%$ crystallinity, density $0.94\text{–}0.97\text{ g/cm}^3$), whereas heavily branched **LDPE** interferes with chain folding ($40\text{–}55\%$ crystallinity, density $0.91\text{–}0.93\text{ g/cm}^3$, flexible films).
- **Semi-crystalline versus amorphous polymers:** Even highly regular polymers never reach $100\%$ crystallinity because long entangled chains leave disordered amorphous tie zones between folded-chain crystallites (**spherulites**).

Two distinct thermal transitions govern the service temperature window of every thermoplastic *(Callister & Rethwisch, Ch. 15, pp. 548–560)*:

> [!info] Glass Transition Temperature ($T_g$) and Melting Temperature ($T_m$)
> The **glass transition temperature ($T_g$)** is the temperature below which large-scale cooperative rotation of backbone segments freezes in the **amorphous** regions, turning a soft rubbery polymer into a rigid, brittle glass (a second-order slope change in specific volume). The **melting temperature ($T_m$)** is the temperature at which ordered **crystalline** regions break down into a viscous liquid (a sharp first-order jump in specific volume and enthalpy).
>
> Typical rule of thumb for symmetrical semi-crystalline polymers: $T_g \approx (0.5 \text{ to } 0.8)\,T_m$ (in Kelvin).
>
> *(Callister & Rethwisch, Ch. 15, pp. 548–560)*

| Polymer | Morphology | Typical $T_g$ ($^\circ\text{C}$) | Typical $T_m$ ($^\circ\text{C}$) | Engineering Service Behavior at $25\ ^\circ\text{C}$ |
|---|---|---|---|---|
| **Polyethylene (HDPE)** | Semi-crystalline | $-110$ to $-125$ | $130$ to $137$ | Tough, ductile (above $T_g$, below $T_m$) |
| **Polypropylene (isotactic PP)** | Semi-crystalline | $-10$ to $-20$ | $160$ to $175$ | Rigid structural plastic; living hinges |
| **Polyvinyl chloride (rigid uPVC)** | Mostly amorphous | $80$ to $87$ | $212$ *(degrades near $T_m$)* | Stiff pipe material (below $T_g$); plasticizers lower $T_g$ below $0\ ^\circ\text{C}$ for cables |
| **Polystyrene (atactic PS)** | Fully amorphous | $95$ to $105$ | None | Rigid, transparent, brittle glass (below $T_g$) |
| **Polycarbonate (PC)** | Amorphous | $145$ to $150$ | None | High-impact transparent glazing (safety shields) |
| **Nylon 6,6 (PA 6,6)** | Semi-crystalline | $50$ to $60$ | $255$ to $265$ | High-strength gears and bearings (H-bonded crystals) |
| **PTFE (Teflon)** | Semi-crystalline | $-97$ *(or $126$ $\alpha$-transition)* | $327$ | Low-friction chemical seals and valve seats |

*(Callister & Rethwisch, Ch. 15, pp. 548–560)*

Bulky rigid side groups (such as the phenyl ring in polystyrene) and polar intermolecular forces (hydrogen bonds in Nylon 6,6) hinder backbone rotation and raise $T_g$. Adding low-molecular-weight **plasticizers** (such as phthalate or adipate esters in flexible PVC) pries chains apart to increase free volume and lower $T_g$.

When two monomers are copolymerized randomly (for example, styrene and 1,3-butadiene to make SBR tire rubber), the single $T_g$ of the homogeneous random copolymer is estimated by the **Fox equation** using **absolute temperatures in Kelvin**:

$$\frac{1}{T_g} = \frac{w_1}{T_{g,1}} + \frac{w_2}{T_{g,2}}$$

where $w_1$ and $w_2$ are the mass fractions of monomers 1 and 2 ($w_1 + w_2 = 1$), and $T_{g,1}$, $T_{g,2}$ are the glass transition temperatures of the respective homopolymers in $\text{K}$ *(Odian, Ch. 1, p. 29; Callister & Rethwisch, Ch. 15, pp. 552–556)*.

> [!example] Worked Example 1. Polymer Molecular Weight Distribution, Carothers Control, and Fox Copolymer $T_g$
> *(Engineering calculation based on Callister & Rethwisch Ch. 14–15 and Odian Ch. 1–2)*
>
> **(a)** A polymer sample consists of three discrete molar-mass fractions: $25\text{ mol}\%$ at $M_1 = 20,000\text{ g/mol}$, $50\text{ mol}\%$ at $M_2 = 50,000\text{ g/mol}$, and $25\text{ mol}\%$ at $M_3 = 100,000\text{ g/mol}$. Compute $\overline{M}_n$, $\overline{M}_w$, and dispersity $Đ$.
> **(b)** In a Nylon 6,6 step-growth reactor operated to $p = 0.990$ conversion, compare the number-average degree of polymerization $\overline{X}_n$ for an equimolar feed ($r = 1.00$) against a feed with a $2.0\text{ mol}\%$ excess of adipic acid. Also compute the theoretical maximum $\overline{X}_n$ at $p = 1.00$ for the imbalanced feed.
> **(c)** A random styrene-butadiene rubber (SBR) copolymer contains $25\text{ wt}\%$ styrene ($T_{g,\text{PS}} = 100\ ^\circ\text{C}$) and $75\text{ wt}\%$ butadiene ($T_{g,\text{PB}} = -90\ ^\circ\text{C}$). Estimate its glass transition temperature $T_g$ in $^\circ\text{C}$ using the Fox equation.
>
> **Basis:** Discrete mole fractions $x_i$; monomer-unit Carothers basis; $T(\text{K}) = T(^\circ\text{C}) + 273.15$.
>
> **Step 1 (Part a: Number-average molecular weight $\overline{M}_n$):**
> $$\overline{M}_n = \sum x_i M_i = (0.25)(20,000\text{ g/mol}) + (0.50)(50,000\text{ g/mol}) + (0.25)(100,000\text{ g/mol})$$
> $$\overline{M}_n = 5,000 + 25,000 + 25,000 = 55,000\text{ g/mol}$$
>
> **Step 2 (Part a: Weight-average molecular weight $\overline{M}_w$ and dispersity $Đ$):**
> $$\sum x_i M_i^2 = 0.25(20,000)^2 + 0.50(50,000)^2 + 0.25(100,000)^2 = 1.00 \times 10^8 + 1.25 \times 10^9 + 2.50 \times 10^9 = 3.85 \times 10^9\ \text{g}^2/\text{mol}^2$$
> $$\overline{M}_w = \frac{\sum x_i M_i^2}{\overline{M}_n} = \frac{3.85 \times 10^9\ \text{g}^2/\text{mol}^2}{55,000\text{ g/mol}} = 70,000\text{ g/mol}$$
> $$Đ = \frac{\overline{M}_w}{\overline{M}_n} = \frac{70,000\text{ g/mol}}{55,000\text{ g/mol}} = 1.273$$
>
> **Step 3 (Part b: Equimolar vs. $2.0\text{ mol}\%$ excess Carothers calculation):**
> $$\overline{X}_{n,\text{eq}} = \frac{1}{1 - p} = \frac{1}{1 - 0.990} = 100.0\text{ monomer units}$$
> For a $2.0\text{ mol}\%$ excess of adipic acid, $r = \dfrac{1.00}{1.02} = 0.98039$:
> $$\overline{X}_{n,\text{imb}} = \frac{1 + r}{1 + r - 2rp} = \frac{1 + 0.98039}{1 + 0.98039 - 2(0.98039)(0.990)} = \frac{1.98039}{0.03922} = 50.5\text{ monomer units}$$
> At complete conversion ($p \to 1$):
> $$\overline{X}_{n,\max} = \frac{1 + r}{1 - r} = \frac{1.98039}{0.01961} = 101.0\text{ monomer units}$$
> *(A $2\%$ weighing error cuts the chain length in half at $p = 0.99$.)*
>
> **Step 4 (Part c: Fox equation in Kelvin):**
> $$T_{g,\text{PS}} = 100 + 273.15 = 373.15\text{ K}, \qquad T_{g,\text{PB}} = -90 + 273.15 = 183.15\text{ K}$$
> $$\frac{1}{T_g} = \frac{0.25}{373.15\text{ K}} + \frac{0.75}{183.15\text{ K}} = 0.0006700\text{ K}^{-1} + 0.0040950\text{ K}^{-1} = 0.0047650\text{ K}^{-1}$$
> $$T_g = \frac{1}{0.0047650\text{ K}^{-1}} = 209.86\text{ K} = 209.86 - 273.15 = -63.3\ ^\circ\text{C}$$
> *(Because $T_g = -63.3\ ^\circ\text{C}$ is far below ambient temperature, SBR remains flexible and rubbery for tires.)*
>
> > [!success] Answer
> > **(a)** $\overline{M}_n = \mathbf{55,000\text{ g/mol}}$, $\overline{M}_w = \mathbf{70,000\text{ g/mol}}$, $Đ = \mathbf{1.273}$; **(b)** $\overline{X}_{n,\text{eq}} = \mathbf{100}$, $\overline{X}_{n,\text{imb}} = \mathbf{50.5}$ (capped at $\mathbf{101}$ as $p \to 1$); **(c)** $T_g = \mathbf{-63.3\ ^\circ\text{C}}$ ($\mathbf{209.9\text{ K}}$).

---

## 2. Lubricant Chemistry, Base Oil Classification, and Viscosity-Temperature Behavior

Even a ground steel shaft or gear tooth that looks mirror-smooth to the eye is covered with microscopic peaks called **asperities** ($0.1\text{–}2\ \mu\text{m}$ high). When two dry steel surfaces slide under load, real contact occurs only at these asperity tips, which drives extreme local contact pressures, frictional heating, and adhesive seizure. A **lubricant** sits between the mating surfaces to separate asperities, remove heat from the contact zone, suspend wear debris, and shield steel against moisture and acidic combustion byproducts *(Mang & Dresel, Ch. 2–3, pp. 9–52)*.

### 2.1 Lubrication Regimes and the Stribeck Curve

How a lubricant carries load depends on the dimensionless **bearing parameter** (Hersey number) $\mu N / p$, where $\mu$ is dynamic viscosity ($\text{Pa}\cdot\text{s}$), $N$ is rotational speed ($\text{rev/s}$), and $p$ is nominal bearing pressure ($\text{Pa}$). Plotting the coefficient of friction $f$ against $\mu N / p$ yields the **Stribeck curve** *(Mang & Dresel, Ch. 2, pp. 11–18)*:

1. **Boundary lubrication (low $\mu N / p$: startup, slow speed, shock load):** Oil film thickness $h$ is smaller than composite surface roughness, so opposing asperities touch directly. Bulk oil viscosity cannot prevent wear here; **polar anti-wear (AW) and extreme-pressure (EP) chemical additives** adsorb or react with hot iron to form sacrificial low-shear surface films.
2. **Mixed lubrication (intermediate $\mu N / p$):** Part of the load is carried by hydrodynamic fluid pressure and part by intermittent asperity contact. Friction drops steeply as speed rises and the oil wedge lifts the shaft.
3. **Hydrodynamic (full-film) lubrication (high $\mu N / p$):** A continuous pressurized fluid film completely separates the surfaces ($f$ reaches its minimum right after lift-off, typically $0.001\text{–}0.005$). Further increases in $\mu N / p$ raise friction gently due to viscous shearing inside the oil itself.

![[poly-lub-02-stribeck-and-viscosity-index.webp|520]]
*Left (A): Stribeck curve showing boundary, mixed, and hydrodynamic lubrication regimes versus bearing parameter $\mu N / p$. Right (B): ASTM D2270 viscosity-temperature behavior on a logarithmic scale for three oils sharing $Y = 12.0\text{ cSt}$ at $100\ ^\circ\text{C}$ ($VI = 0$ reference $L$, $VI = 100$ reference $H$, and synthetic PAO at $VI = 164$). Compiled from ASTM D2270-24 and Mang & Dresel Ch. 2–3.*

### 2.2 Base Oil Chemistry and API Groups I to V (API 1509)

A finished lubricating oil is typically **$75\text{–}95\%$ base oil** and **$5\text{–}25\%$ performance additives** by mass. Connecting back to the hydrocarbon families in [[Hydrocarbons, Engineering Materials, and Fuels]], mineral base oils come from vacuum distillation of crude petroleum ($\text{C}_{18}\text{–}\text{C}_{40}$ heavy oil cuts) and contain mixtures of three molecular types *(Mang & Dresel, Ch. 4, pp. 62–84; API 1509, Annex E)*:

- **Paraffins (branched iso-alkanes):** High viscosity index (viscosity changes slowly with temperature) and strong oxidation stability; straight-chain $n$-paraffins crystallize as wax at low temperature and must be dewaxed to lower the **pour point**.
- **Naphthenes (cycloalkanes):** Naturally low pour point and good additive solubility, but lower viscosity index than paraffins.
- **Aromatics (benzene-ring structures):** Poor viscosity index and rapid thermal oxidation (sludge formation); refining removes most aromatics while leaving small amounts or esters to keep elastomer seals swollen.

The **American Petroleum Institute (API 1509 Annex E)** classifies all lubricant base stocks into five groups based on refining severity, saturates content, sulfur limit, and viscosity index:

| API Group | Manufacturing Route | Saturates | Sulfur (wt%) | Viscosity Index (VI) | Typical Engineering Use |
|---|---|---|---|---|---|
| **Group I** | Solvent refining + solvent dewaxing | $< 90\%$ *(and/or)* | $> 0.03\%$ *(and/or)* | $80 \le VI < 120$ | Legacy industrial gear oils, marine trunk-piston oils, greases |
| **Group II** | Hydrocracking / hydrotreating | $\ge 90\%$ | $\le 0.03\%$ | $80 \le VI < 120$ | Modern hydraulic oils, turbine oils, conventional engine oils |
| **Group III** | Severe hydrocracking + catalytic hydroisomerization | $\ge 90\%$ | $\le 0.03\%$ | $\ge 120$ | Mainstream synthetic-labeled automotive and high-VI industrial oils |
| **Group IV** | Oligomerization of $\alpha$-olefins (typically 1-decene from ethylene) | $\sim 100\%$ *(PAO)* | $\approx 0\%$ | Typically $120\text{–}170+$ | **Polyalphaolefins (PAO):** wide-temperature synthetic gear, compressor, and wind-turbine oils |
| **Group V** | All base stocks outside Groups I–IV | Varies | Varies | Varies | **Synthetic esters** (jet turbines, biodegradable hydraulics), **PAGs** (worm gears, fire-resistant fluids), silicones, naphthenics (transformer oils) |

*(API 1509, Annex E; Mang & Dresel, Ch. 4, pp. 65–82)*

> [!tip] Quick fact
> Under **API 1509**, the numerical threshold separating **Group II** from **Group III** is **Viscosity Index ($VI \ge 120$ for Group III)** while both require $\ge 90\%$ saturates and $\le 0.03\%$ sulfur. **Group IV** is reserved strictly for **polyalphaolefins (PAO)**, and **Group V** holds all other base stocks including esters, PAGs, and naphthenics. *(API 1509 Annex E)*

### 2.3 Kinematic Viscosity, ISO 3448 Viscosity Grades, and ASTM D2270 Viscosity Index

Lubricant data sheets report **kinematic viscosity** $\nu$, measured by timing gravity flow through a calibrated glass capillary viscometer (ASTM D445):

$$\nu = \frac{\mu}{\rho}, \qquad 1\text{ cSt} = 1\text{ mm}^2/\text{s} = 10^{-6}\text{ m}^2/\text{s}$$

where $\mu$ is dynamic viscosity ($\text{Pa}\cdot\text{s}$; $1\text{ cP} = 1\text{ mPa}\cdot\text{s} = 10^{-3}\text{ Pa}\cdot\text{s}$) and $\rho$ is oil density ($\text{kg/m}^3$). Industrial liquid lubricants follow **ISO 3448**, which defines 20 **ISO Viscosity Grades (ISO VG)** by midpoint kinematic viscosity at **$40\ ^\circ\text{C}$** with a strict **$\pm 10\%$ tolerance band** (for example, grades 32, 46, 68, and 220 cover $28.8\text{–}35.2$, $41.4\text{–}50.6$, $61.2\text{–}74.8$, and $198\text{–}242\text{ cSt}$, respectively) *(ISO 3448, Sec. 4; Mang & Dresel, Ch. 3, pp. 38–42)*.

Because oil thins exponentially as temperature rises, two oils with the same ISO VG at $40\ ^\circ\text{C}$ can have very different film thicknesses at $100\ ^\circ\text{C}$. **ASTM D2270** (equivalent to ISO 2909) quantifies temperature stability as the **Viscosity Index (VI)** using measured kinematic viscosities $U$ at $40\ ^\circ\text{C}$ and $Y$ at $100\ ^\circ\text{C}$ (for $Y \ge 2.0\text{ mm}^2/\text{s}$) *(ASTM D2270-24, Sec. 5, pp. 1–4)*:

- Look up the $40\ ^\circ\text{C}$ viscosities $L$ (reference oil with $VI = 0$) and $H$ (reference oil with $VI = 100$) corresponding to the test oil's $100\ ^\circ\text{C}$ viscosity $Y$ in ASTM D2270 Table 1.
- **Case 1 ($U \ge H$, giving $VI \le 100$):**
  $$VI = \frac{L - U}{L - H} \times 100$$
- **Case 2 ($U < H$, giving $VI > 100$):**
  $$N = \frac{\log_{10} H - \log_{10} U}{\log_{10} Y}, \qquad VI = \frac{10^N - 1}{0.00715} + 100$$

A **higher VI** means a **flatter viscosity-temperature curve** (less thinning at high operating temperature and less thickening during cold starts).

### 2.4 Lubricant Additives and Grease Chemistry (ASTM D217 / NLGI)

Base oils alone oxidize rapidly above $60\text{–}80\ ^\circ\text{C}$ and fail under boundary contact. Formulators blend targeted chemical additives *(Mang & Dresel, Ch. 5–6, pp. 88–134)*:

- **Anti-wear (AW) additives:** **Zinc dialkyldithiophosphate (ZDDP)** decomposes thermally on sliding steel to form a glassy zinc polyphosphate tribofilm ($50\text{–}150\text{ nm}$ thick) that stops adhesive wear in hydraulic pumps and valve trains.
- **Extreme-pressure (EP) additives:** Active **sulfur-phosphorus** or chlorinated compounds react chemically with hot iron at high contact pressures (hypoid gears) to form low-shear iron sulfide ($\text{FeS}$) layers that prevent scuffing and welding.
- **Viscosity Index Improvers (VII):** High-molecular-weight oil-soluble polymers (olefin copolymers, polymethacrylates) that coil tightly when cold and uncoil when hot to offset base-oil thinning in multigrade oils (such as SAE 5W-30). High mechanical shear in gears can permanently shear long VII chains and drop viscosity.
- **Antioxidants:** Hindered phenols and aromatic amines interrupt free-radical autoxidation chains and slow oil thickening, varnish formation, and organic acid buildup.
- **Detergents and dispersants:** Overbased calcium or magnesium sulfonates/phenates neutralize combustion acids (maintaining **Total Base Number, TBN**), while ashless polyisobutylene succinimides keep soot and sludge suspended as sub-micron particles.

Where liquid oil would leak out of a housing (such as open rolling-element bearings or vertical shafts), engineers use **lubricating grease**, a semi-solid colloidal dispersion of **$75\text{–}90\%$ base oil**, **$5\text{–}20\%$ thickener**, and **$1\text{–}10\%$ additives**. The thickener forms a fibrous three-dimensional sponge that holds oil by capillary action and releases it into the contact under shear *(Mang & Dresel, Ch. 16, pp. 690–720)*.

Most industrial greases use **metal soap thickeners** formed by saponifying fatty acids (such as 12-hydroxystearic acid) with a metal hydroxide: **lithium soap** and **lithium complex** greases dominate general bearing service (good water resistance, dropping point $190\ ^\circ\text{C}$ for simple lithium and $>260\ ^\circ\text{C}$ for lithium complex); **calcium sulfonate complex** offers superior water washout and EP protection; **polyurea** (non-soap organic thickener) delivers long high-temperature life in sealed electric-motor bearings.

Grease stiffness is classified by the **National Lubricating Grease Institute (NLGI)** into nine grades based on **ASTM D217 worked cone penetration** at $25\ ^\circ\text{C}$ (after 60 double strokes in a standard grease worker), measured in tenths of a millimeter ($\text{dmm} = 0.1\text{ mm}$):

| NLGI Grade | ASTM D217 Worked Penetration ($\text{dmm}$ at $25\ ^\circ\text{C}$) | Consistency | Typical Mechanical Application |
|---|---|---|---|
| **000** | $445\text{–}475$ | Fluid | Enclosed gearboxes, cold centralized lubrication lines |
| **00** | $400\text{–}430$ | Semi-fluid | Centralized multi-line chassis and gear systems |
| **0** | $355\text{–}385$ | Very soft | Long-run centralized grease piping |
| **1** | $310\text{–}340$ | Soft | Low-temperature bearings, single-point autolubers |
| **2** | $265\text{–}295$ | Normal (butter-like) | **Default grade** for rolling-element bearings and manual grease guns |
| **3** | $220\text{–}250$ | Firm | Vertical shafts, vibrating housings, hot electric-motor bearings |
| **4** | $175\text{–}205$ | Very firm | Water-pump seals, slow high-vibration points |
| **5–6** | $130\text{–}160$ / $85\text{–}115$ | Hard / Block-hard | Slow open journal blocks |

*(ASTM D217, Sec. 4; NLGI; Mang & Dresel, Ch. 16, pp. 698–704)*

> [!tip] Quick fact
> **Higher NLGI numbers correspond to smaller worked penetration depths** (stiffer grease). **NLGI 2** ($265\text{–}295\text{ dmm}$) is the default industrial bearing grade, and **NLGI grade measures stiffness only**, never base-oil viscosity or upper temperature limit (which depend on base oil ISO VG and thickener dropping point). *(ASTM D217; NLGI)*

> [!example] Worked Example 2. ASTM D2270 Viscosity Index, ISO VG Grade, and Dynamic Viscosity
> *(Engineering calculation using ASTM D2270-24 Table 1 reference values)*
>
> Two candidate gear oils both have a kinematic viscosity of $Y = 12.0\text{ mm}^2/\text{s}$ ($\text{cSt}$) at $100\ ^\circ\text{C}$. At $40\ ^\circ\text{C}$, **Oil A** (Group I mineral oil) has $U_A = 115.0\text{ mm}^2/\text{s}$, whereas **Oil B** (Group IV PAO synthetic, density $\rho_B = 835\text{ kg/m}^3$ at $40\ ^\circ\text{C}$) has $U_B = 72.0\text{ mm}^2/\text{s}$. From ASTM D2270 Table 1 at $Y = 12.0\text{ mm}^2/\text{s}$, the reference values are $L = 201.9\text{ mm}^2/\text{s}$ and $H = 108.0\text{ mm}^2/\text{s}$.
> **(a)** Compute the Viscosity Index of Oil A.
> **(b)** Compute the Viscosity Index of Oil B.
> **(c)** Determine the ISO 3448 viscosity grade of Oil B and its dynamic viscosity $\mu_B$ at $40\ ^\circ\text{C}$ in $\text{mPa}\cdot\text{s}$ ($\text{cP}$).
>
> **Basis:** ASTM D2270-24 primary method; ISO 3448 $\pm 10\%$ midpoint band at $40\ ^\circ\text{C}$; $1\text{ mm}^2/\text{s} = 10^{-6}\text{ m}^2/\text{s}$.
>
> **Step 1 (Part a: Oil A: check $U_A$ vs. $H$ and compute $VI_A$):**
> Since $U_A = 115.0\text{ mm}^2/\text{s} \ge H = 108.0\text{ mm}^2/\text{s}$, Oil A has $VI \le 100$:
> $$VI_A = \frac{L - U_A}{L - H} \times 100 = \frac{201.9 - 115.0}{201.9 - 108.0} \times 100 = \frac{86.9}{93.9} \times 100 = 92.55 \approx 93$$
>
> **Step 2 (Part b: Oil B: check $U_B$ vs. $H$ and compute $N$ and $VI_B$):**
> Since $U_B = 72.0\text{ mm}^2/\text{s} < H = 108.0\text{ mm}^2/\text{s}$, Oil B has $VI > 100$ and requires the logarithmic branch:
> $$N = \frac{\log_{10}(H) - \log_{10}(U_B)}{\log_{10}(Y)} = \frac{\log_{10}(108.0) - \log_{10}(72.0)}{\log_{10}(12.0)} = \frac{2.03342 - 1.85733}{1.07918} = 0.16317$$
> $$10^N = 10^{0.16317} = 1.45603$$
> $$VI_B = \frac{10^N - 1}{0.00715} + 100 = \frac{1.45603 - 1}{0.00715} + 100 = 63.78 + 100 = 163.78 \approx 164$$
>
> **Step 3 (Part c: ISO VG band and dynamic viscosity $\mu_B$ at $40\ ^\circ\text{C}$):**
> Check ISO VG 68 limits at $40\ ^\circ\text{C}$: $68 \pm 10\% = [61.2,\ 74.8]\text{ mm}^2/\text{s}$. Since $72.0\text{ mm}^2/\text{s}$ sits inside $[61.2,\ 74.8]$, Oil B is **ISO VG 68**.
> $$\mu_B = \nu_B \rho_B = (72.0 \times 10^{-6}\text{ m}^2/\text{s})(835\text{ kg/m}^3) = 0.06012\text{ Pa}\cdot\text{s} = 60.12\text{ mPa}\cdot\text{s}\ (\text{cP})$$
>
> > [!success] Answer
> > **(a)** $VI_A = \mathbf{93}$; **(b)** $VI_B = \mathbf{164}$; **(c)** **ISO VG 68**, $\mu_B = \mathbf{60.12\text{ mPa}\cdot\text{s}}$ ($\mathbf{60.12\text{ cP}}$).

---

## 3. Industrial Surfactants, Interfacial Tension, Micellization, and Emulsion Formulation

Pure water molecules form a dense three-dimensional hydrogen-bond network. That cohesive network gives water a high surface tension ($\gamma = 72.0\text{ mN/m}$ at $25\ ^\circ\text{C}$). Nonpolar mineral oils interact only through weak London dispersion forces. When oil and water meet, water molecules pull away from the oil to maximize hydrogen bonding with one another. The resulting interfacial energy forces the two phases to separate. In a machine shop, that same polarity mismatch prevents plain water from wetting oily steel chips or cooling a cutting tool uniformly. **Surfactants** (surface-active agents) solve this mismatch by carrying both a nonpolar hydrocarbon tail and a polar head group on the same molecule *(Rosen & Kunjappu, Ch. 1, pp. 1–32)*.

### 3.1 Amphiphilic Structure and the Four Surfactant Classes

> [!info] Surfactant (Amphiphile)
> A **surfactant** is an amphiphilic molecule containing a **hydrophobic (lipophilic) tail** (typically a $\text{C}_{10}\text{–}\text{C}_{18}$ hydrocarbon or fluorocarbon chain) covalently bonded to a **hydrophilic head group** (ionic or polar nonionic). Because its two ends prefer opposite phases, the molecule concentrates spontaneously at air-water, oil-water, and solid-liquid interfaces.
>
> *(Rosen & Kunjappu, Ch. 1, pp. 1–32)*

Industrial surfactants are grouped into four classes by the electrical charge carried by the hydrophilic head in aqueous solution:

| Surfactant Class | Head-Group Charge in Water | Common Industrial Examples | Key Engineering Traits & Limitations |
|---|---|---|---|
| **Anionic** | Negative ($-$) | **Soaps** ($\text{RCOO}^-\text{Na}^+$), **LAS** (linear alkylbenzene sulfonate), **SLS** (sodium lauryl sulfate, $\text{C}_{12}\text{H}_{25}\text{OSO}_3^-\text{Na}^+$) | Highest-volume industrial cleaners and emulsifiers; carboxylate soaps precipitate as scum with hard-water $\text{Ca}^{2+}/\text{Mg}^{2+}$, whereas sulfonates and sulfates tolerate hard water much better |
| **Cationic** | Positive ($+$) | Quaternary ammonium salts (**quats**, $\text{R}_4\text{N}^+\text{Cl}^-$), fatty amine salts | Adsorb tightly onto negatively charged metal, silica, and bacterial surfaces; used as **acid-pickling corrosion inhibitors**, biocides in cooling water, and ore flotation collectors; **incompatible with anionics** (precipitate together) |
| **Nonionic** | Neutral ($0$) | **Fatty alcohol ethoxylates** ($\text{R(OCH}_2\text{CH}_2)_n\text{OH}$), **sorbitan esters** (Spans), **polysorbates** (Tweens) | Insensitive to water hardness and pH; compatible with both anionic and cationic surfactants; water solubility relies on ether-oxygen hydrogen bonding and drops above the **cloud point** |
| **Amphoteric (Zwitterionic)** | Both ($+$ and $-$) | Alkyl betaines, sulfobetaines, amino-acid derivatives | Charge shifts with pH (cationic in strong acid, zwitterionic near neutral, anionic in strong base); mild, hard-water stable, and compatible across classes |

*(Rosen & Kunjappu, Ch. 1, pp. 1–32)*

### 3.2 Surface Tension, Critical Micelle Concentration (CMC), Krafft Temperature, and Cloud Point

Adding small amounts of surfactant to water drives monomers to the air-water (or oil-water) interface with tails pointing out of the water and heads immersed. According to the **Gibbs adsorption isotherm**, this interfacial packing lowers surface tension $\gamma$ rapidly as $\ln C$ increases. Once the interface becomes saturated with a tightly packed monolayer, additional surfactant molecules can no longer escape water at the surface. Instead, they self-assemble inside the bulk liquid into spherical **micelles** (hydrophobic tails tucked inside an oil-like core; hydrophilic heads facing outward toward water) *(Rosen & Kunjappu, Ch. 3, pp. 123–145)*.

> [!info] Critical Micelle Concentration (CMC)
> The **Critical Micelle Concentration (CMC)** is the narrow concentration threshold at which surfactant monomers saturate the interface and begin forming **micelles** in bulk solution. Above the CMC, surface tension $\gamma$ stays nearly constant while oil-solubilizing capacity rises linearly with added surfactant.
>
> *(Rosen & Kunjappu, Ch. 3, pp. 123–145)*

![[poly-lub-03-surfactant-cmc-and-hlb.webp|520]]
*Left (A): Surface tension $\gamma$ versus $\log_{10}(\text{concentration})$ showing interfacial packing below the CMC and bulk micelle formation above the CMC. Right (B): Griffin Hydrophile-Lipophile Balance (HLB) 0–20 spectrum mapping surfactant polarity to industrial applications. Compiled from Rosen & Kunjappu Ch. 3, 8.*

Two temperature boundaries limit industrial surfactant selection *(Rosen & Kunjappu, Ch. 3–4, pp. 142–215)*:

- **Krafft temperature ($T_K$, ionic surfactants):** Below $T_K$, the solid ionic surfactant is too insoluble in water to reach its CMC, so no micelles form and detergency fails. Above $T_K$, solubility rises sharply and micellar cleaning works effectively.
- **Cloud point ($T_c$, ethoxylated nonionic surfactants):** Heating breaks hydrogen bonds between water and the polyoxyethylene ($-\text{OCH}_2\text{CH}_2-$) chain. Above $T_c$, the nonionic surfactant dehydrates and separates into a cloudy second phase. Industrial spray-wash cleaners often run **just above the cloud point** to suppress foaming while keeping degreasing active.

> [!tip] Quick fact
> **Krafft point** is a **lower** temperature limit for **ionic** surfactants (must operate *above* $T_K$ to form micelles). **Cloud point** is an **upper** solubility limit for **nonionic ethoxylated** surfactants (heating *above* $T_c$ causes phase separation and low foam). *(Rosen & Kunjappu, Ch. 3–4, pp. 142–215)*

### 3.3 The Griffin HLB Scale and Emulsion Formulation (O/W vs. W/O)

An **emulsion** is a kinetically stabilized dispersion of one immiscible liquid as microscopic droplets inside another: **oil-in-water (O/W)** puts oil droplets inside a continuous water phase (such as milky soluble cutting fluid), whereas **water-in-oil (W/O)** puts water droplets inside a continuous oil phase (such as invert fire-resistant hydraulic fluids). **Bancroft's rule** states that the phase in which the emulsifier is more soluble becomes the **continuous (external) phase**.

W. C. Griffin quantified this affinity on the **Hydrophile-Lipophile Balance (HLB)** scale from $0$ (completely oil-loving) to $20$ (completely water-loving) *(Rosen & Kunjappu, Ch. 8, pp. 336–365)*:

- **For nonionic polyoxyethylene (ethoxylated) surfactants:**
  $$HLB = 20 \left(\frac{M_h}{M}\right) = \frac{E}{5}$$
  where $M_h$ is the molar mass of the hydrophilic polyoxyethylene portion ($\text{g/mol}$), $M$ is the total surfactant molar mass ($\text{g/mol}$), and $E$ is the weight percentage of ethylene oxide ($-\text{CH}_2\text{CH}_2\text{O}-$, $44.053\text{ g/mol}$ per unit).
- **For polyhydric alcohol fatty acid esters (such as sorbitan esters):**
  $$HLB = 20 \left(1 - \frac{S}{A}\right)$$
  where $S$ is the saponification number of the ester and $A$ is the acid number of the fatty acid.
- **For ionic surfactants** (which can exceed $20$ on the extended scale, such as SLS at $HLB \approx 40$), **Davies' group-number method** sums empirical increments: $HLB = 7 + \sum(\text{hydrophilic numbers}) - \sum(\text{lipophilic numbers})$.

| HLB Range | Dominant Character | Primary Industrial Application | Representative Surfactants |
|---|---|---|---|
| **$1\text{–}3$** | Strongly lipophilic | **Antifoaming agents** | Sorbitan trioleate (Span 85, $1.8$) |
| **$3\text{–}6$** | Lipophilic | **W/O emulsifiers** (invert emulsions) | Sorbitan monooleate (Span 80, $4.3$), sorbitan monostearate (Span 60, $4.7$) |
| **$7\text{–}9$** | Balanced / transitional | **Wetting and spreading agents** | Sorbitan monolaurate (Span 20, $8.6$), low-EO alcohol ethoxylates |
| **$8\text{–}16$** | Hydrophilic | **O/W emulsifiers** (metalworking fluids, coatings) | Polysorbate 80 (Tween 80, $15.0$), $\text{C}_{12}\text{EO}_7$ ($12.5$) |
| **$13\text{–}15$** | Hydrophilic | **Industrial detergents and degreasers** | Fatty alcohol ethoxylates ($7\text{–}12\text{ EO}$) |
| **$15\text{–}18$** | Strongly hydrophilic | **Solubilizers and hydrotropes** | Polysorbate 20 (Tween 20, $16.7$) |

*(Rosen & Kunjappu, Ch. 8, pp. 336–365)*

Every oil phase has an empirical **Required HLB ($RHLB$)** for forming a stable O/W emulsion (for example, light mineral oil $RHLB = 10\text{–}11$; heavy mineral oil $RHLB = 10.5\text{–}12$; paraffin wax $RHLB = 10$). Because HLB values blend linearly by mass fraction, formulators pair a low-HLB lipophilic surfactant ($A$) with a high-HLB hydrophilic surfactant ($B$) to hit the exact target $RHLB$ while packing tightly at the droplet interface:

$$HLB_{\text{mix}} = w_A\,HLB_A + w_B\,HLB_B, \qquad w_A + w_B = 1$$

Solving for the mass fraction of the higher-HLB component $B$:

$$w_B = \frac{RHLB - HLB_A}{HLB_B - HLB_A}$$

### 3.4 Industrial Engineering Applications

1. **Metalworking (cutting) fluids:** High-speed machining needs both water's high specific heat ($4.18\text{ kJ/(kg}\cdot\text{K)}$) for chip cooling and oil's boundary lubricity for tool life. **Soluble-oil cutting fluids** use O/W emulsifiers ($HLB \approx 10\text{–}12$) to disperse $5\text{–}10\%$ mineral oil in water, along with alkanolamines for corrosion protection and biocides to prevent bacterial degradation.
2. **Alkaline degreasing and parts washing:** Micelles above the CMC solubilize nonpolar machining oils into their hydrophobic cores while lowering solid-liquid contact angle so water rolls oil droplets off steel surfaces (**roll-up mechanism**).
3. **Mineral froth flotation:** Linking back to extractive metallurgy in [[Hydrocarbons, Engineering Materials, and Fuels]] (Section 4.1), sulfide ore concentration uses short-chain **collectors** (such as potassium amyl xanthate) that selectively coat sulfide mineral grains to make them hydrophobic, paired with **frothers** (pine oil, methyl isobutyl carbinol) that stabilize air bubbles carrying the ore to the overflow launder.
4. **Industrial demulsifiers:** In crude-oil desalting and steam-turbine condensate separation, tight unwanted W/O or O/W emulsions cause pump cavitation and boiler foaming. Low-dosage polymeric **demulsifiers** (ethylene oxide/propylene oxide block copolymers) displace natural interfacial films so droplets coalesce and separate rapidly by gravity.

> [!example] Worked Example 3. Griffin HLB Calculation and Emulsifier Blending for a Metalworking Fluid
> *(Engineering formulation calculation based on Rosen & Kunjappu Ch. 8)*
>
> **(a)** Calculate the Griffin HLB value of a nonionic lauryl alcohol ethoxylate surfactant with 7 ethylene oxide units, $\text{C}_{12}\text{H}_{25}\text{O(CH}_2\text{CH}_2\text{O)}_7\text{H}$ ($\text{C}_{12}\text{EO}_7$), and identify its primary application window.
> **(b)** A soluble cutting-oil concentrate has an oil phase composed of $80\text{ wt}\%$ heavy mineral oil ($RHLB_{\text{O/W}} = 11.0$) and $20\text{ wt}\%$ paraffin wax ($RHLB_{\text{O/W}} = 10.0$). To stabilize an O/W emulsion using $4.00\text{ g}$ total emulsifier per $100\text{ g}$ of oil phase, calculate the required masses of **Span 80** ($HLB = 4.3$) and **Tween 80** ($HLB = 15.0$).
>
> **Basis:** IUPAC atomic weights $\text{C} = 12.011$, $\text{H} = 1.008$, $\text{O} = 15.999\text{ g/mol}$; Griffin ethoxylate convention $HLB = 20(M_{\text{EO}}/M_{\text{total}})$; linear HLB blending by mass fraction.
>
> **Step 1 (Part a: Molar masses of lauryl alcohol and 7 EO units):**
> $$M_{\text{alc}}\ (\text{C}_{12}\text{H}_{26}\text{O}) = 12(12.011) + 26(1.008) + 15.999 = 186.339\text{ g/mol}$$
> $$M_{\text{EO}}\ (-\text{CH}_2\text{CH}_2\text{O}-) = 2(12.011) + 4(1.008) + 15.999 = 44.053\text{ g/mol}$$
> $$M_{7\text{EO}} = 7(44.053\text{ g/mol}) = 308.371\text{ g/mol}$$
> $$M_{\text{total}} = 186.339 + 308.371 = 494.710\text{ g/mol}$$
>
> **Step 2 (Part a: Griffin HLB value):**
> $$HLB = 20 \times \frac{308.371\text{ g/mol}}{494.710\text{ g/mol}} = 20 \times 0.62334 = 12.47$$
> Since $12.47$ falls inside $8\text{–}16$, $\text{C}_{12}\text{EO}_7$ functions as an **O/W emulsifier** (near the lower edge of the $13\text{–}15$ detergent window).
>
> **Step 3 (Part b: Composite Required HLB of the oil phase):**
> $$RHLB_{\text{mix}} = (0.80)(11.0) + (0.20)(10.0) = 8.80 + 2.00 = 10.80$$
>
> **Step 4 (Part b: Mass fractions and masses of Tween 80 and Span 80):**
> $$w_{\text{Tween}} = \frac{RHLB_{\text{mix}} - HLB_{\text{Span}}}{HLB_{\text{Tween}} - HLB_{\text{Span}}} = \frac{10.80 - 4.3}{15.0 - 4.3} = \frac{6.50}{10.7} = 0.6075\ (60.75\%)$$
> $$w_{\text{Span}} = 1 - 0.6075 = 0.3925\ (39.25\%)$$
> $$m_{\text{Tween}} = (4.00\text{ g})(0.6075) = 2.43\text{ g}, \qquad m_{\text{Span}} = (4.00\text{ g})(0.3925) = 1.57\text{ g}$$
>
> > [!success] Answer
> > **(a)** $HLB = \mathbf{12.47}$ (**O/W emulsifier**); **(b)** $RHLB = \mathbf{10.80}$; blend $\mathbf{2.43\text{ g}}$ **Tween 80** ($60.75\%$) with $\mathbf{1.57\text{ g}}$ **Span 80** ($39.25\%$).

---

## 4. Self-checks

> [!question]- 1. Two batches of HDPE have the same number-average molecular weight $\overline{M}_n = 50,000\text{ g/mol}$, but Batch A has $Đ = 1.4$ and Batch B has $Đ = 4.2$. Which batch has the higher $\overline{M}_w$, and why can $Đ$ never be less than $1.0$?
> > [!success]- Answer
> > **Batch B** has the higher weight-average molecular weight ($\overline{M}_w = 4.2 \times 50,000 = 210,000\text{ g/mol}$ versus $70,000\text{ g/mol}$ for Batch A). By Cauchy-Schwarz inequality (variance of chain length $\ge 0$), $\overline{M}_w \ge \overline{M}_n$ for every distribution, so $Đ = \overline{M}_w / \overline{M}_n \ge 1.0$, with equality only when all chains have identical length.

> [!question]- 2. Why does a $2\%$ excess of one monomer severely limit chain length in Nylon 6,6 condensation polymerization, and why is vacuum applied near the end of the reactor batch?
> > [!success]- Answer
> > By the Carothers equation $\overline{X}_n = (1 + r)/(1 + r - 2rp)$, excess functional groups cap both ends of growing chains once the limiting monomer runs out, capping $\overline{X}_n$ at $(1 + r)/(1 - r) \approx 101$ even at $100\%$ conversion. Vacuum removes byproduct $\text{H}_2\text{O}$ vapor so reversible condensation shifts forward past $p = 0.99$.

> [!question]- 3. Why does unplasticized PVC ($T_g \approx 85\ ^\circ\text{C}$) work well for rigid drain pipes at room temperature, whereas adding phthalate plasticizer turns the same polymer into flexible wire insulation?
> > [!success]- Answer
> > At $25\ ^\circ\text{C}$, rigid uPVC sits far below its $T_g$, so amorphous chain segments are frozen in a stiff glassy state. Plasticizer molecules insert between PVC chains to increase free volume and weaken dipole-dipole attractions. That shift lowers $T_g$ below $0\ ^\circ\text{C}$ so the polymer becomes rubbery and flexible at ambient temperature.

> [!question]- 4. On the Stribeck curve, why do anti-wear (ZDDP) and extreme-pressure (EP) additives matter most during machine startup and shutdown rather than at steady high-speed cruising?
> > [!success]- Answer
> > At startup and shutdown, rotational speed $N$ is near zero, pushing the bearing parameter $\mu N / p$ into the **boundary lubrication** regime where the oil film drops below the composite surface roughness and metal asperities touch directly. Chemical AW/EP films prevent adhesive wear and welding until speed rises enough to establish a full hydrodynamic oil film.

> [!question]- 5. A maintenance technician sees that a bearing grease is labeled **NLGI 3** instead of **NLGI 2**. Does NLGI 3 automatically have a higher base-oil viscosity and higher operating temperature rating?
> > [!success]- Answer
> > **No.** The NLGI grade measures **worked cone penetration stiffness at $25\ ^\circ\text{C}$** (ASTM D217) only: NLGI 3 ($220\text{–}250\text{ dmm}$) is firmer than NLGI 2 ($265\text{–}295\text{ dmm}$), which helps prevent slinging in vertical or vibrating housings. Base-oil viscosity (ISO VG) and upper temperature limit (thickener dropping point and base-oil oxidation stability) are separate specifications.

> [!question]- 6. What happens if you mix an anionic surfactant (like SLS) with a cationic quaternary ammonium biocide in the same tank, and why do nonionic ethoxylates turn cloudy when heated past their cloud point?
> > [!success]- Answer
> > Oppositely charged anionic and cationic head groups attract electrostatically and **precipitate as an insoluble neutral salt** and cancel both cleaning and biocidal activity. Ethoxylated nonionics stay soluble via hydrogen bonds between water and ether oxygens ($-\text{OCH}_2\text{CH}_2-$); heating breaks those hydrogen bonds, dehydrating the hydrophilic chain so the surfactant phase-separates into a cloudy dispersion.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Polymer Molecular Weight Averages & Carothers Step-Growth
- **Spot it:** Gives discrete chain fractions ($x_i, M_i$ or $N_i, M_i$) or asks for step-growth degree of polymerization $\overline{X}_n$ from conversion $p$ and stoichiometric ratio $r$.
- **3-Minute Steps:**
  1. Compute $\overline{M}_n = \sum x_i M_i$, then $\overline{M}_w = (\sum x_i M_i^2) / \overline{M}_n$, then $Đ = \overline{M}_w / \overline{M}_n$.
  2. For equimolar step growth, use $\overline{X}_n = 1/(1 - p)$. For imbalanced feed, put the **smaller** molar count in the numerator ($r = N_{A,0}/N_{B,0} \le 1$) and apply $\overline{X}_n = (1 + r)/(1 + r - 2rp)$.
- **Traps & conventions:** Never put the excess reactant in the numerator ($r$ must satisfy $r \le 1$). Distinguish repeat-unit basis ($M_0$ of both monomers combined in Nylon 6,6) from monomer-unit basis ($\overline{X}_n$).
- **Sanity check:** Always verify $\overline{M}_w \ge \overline{M}_n$ ($Đ \ge 1$) and check that $\overline{X}_{n,\text{imb}} < \overline{X}_{n,\text{eq}}$ at the same conversion $p$.

### Pattern 2: Fox Equation for Random Copolymer $T_g$
- **Spot it:** Gives mass fractions $w_1, w_2$ and homopolymer $T_{g,1}, T_{g,2}$ (usually in $^\circ\text{C}$) and asks for copolymer $T_g$.
- **3-Minute Steps:**
  1. Convert both $T_{g,1}$ and $T_{g,2}$ to **Kelvin** ($+273.15$).
  2. Compute $1/T_g = w_1/T_{g,1} + w_2/T_{g,2}$, invert to get $T_g$ in $\text{K}$, then subtract $273.15$ for $^\circ\text{C}$.
- **Traps & conventions:** Plugging $^\circ\text{C}$ directly into the Fox equation fails catastrophically (especially when one homopolymer has a negative $T_g$ in $^\circ\text{C}$, like polybutadiene at $-90\ ^\circ\text{C}$).
- **Sanity check:** The resulting $T_g$ must lie strictly between $T_{g,1}$ and $T_{g,2}$, weighted slightly closer to the lower-$T_g$ component than a straight linear average.

### Pattern 3: ASTM D2270 Viscosity Index & ISO VG Conversion
- **Spot it:** Gives kinematic viscosities $U$ ($40\ ^\circ\text{C}$) and $Y$ ($100\ ^\circ\text{C}$) plus ASTM D2270 reference values $L$ and $H$, or asks for dynamic viscosity $\mu$ and ISO VG.
- **3-Minute Steps:**
  1. Compare $U$ against $H$: if $U \ge H$, use $VI = 100(L - U)/(L - H)$; if $U < H$, compute $N = (\log_{10} H - \log_{10} U)/\log_{10} Y$ and $VI = (10^N - 1)/0.00715 + 100$.
  2. Match $U$ (at $40\ ^\circ\text{C}$) to the ISO VG midpoint $\pm 10\%$.
  3. Convert kinematic to dynamic viscosity via $\mu = \nu \rho$ with $1\text{ cSt} = 10^{-6}\text{ m}^2/\text{s}$.
- **Traps & conventions:** Never apply the linear $(L - U)/(L - H)$ formula when $U < H$ (that gives the wrong number for $VI > 100$). Remember $1\text{ Pa}\cdot\text{s} = 1000\text{ mPa}\cdot\text{s} = 1000\text{ cP}$.
- **Sanity check:** Group I/II mineral oils typically score $VI = 85\text{–}115$; Group III and PAO synthetics score $VI = 120\text{–}170$.

### Pattern 4: Griffin HLB Calculation & Emulsifier Blending
- **Spot it:** Gives an ethoxylated alcohol formula ($\text{C}_m\text{EO}_n$), or asks for masses of two emulsifiers (Span/Tween) to match an oil's Required HLB.
- **3-Minute Steps:**
  1. For ethoxylates, compute $M_{\text{EO}} = 44.053\,n$ and $M_{\text{total}}$, then $HLB = 20(M_{\text{EO}}/M_{\text{total}})$.
  2. For a mixed oil phase, take the weighted average $RHLB_{\text{mix}} = \sum w_i\,RHLB_i$.
  3. Solve $w_{\text{high}} = (RHLB - HLB_{\text{low}})/(HLB_{\text{high}} - HLB_{\text{low}})$ and $w_{\text{low}} = 1 - w_{\text{high}}$.
- **Traps & conventions:** Keep $HLB$ between $0$ and $20$ for nonionic Griffin formulas; low HLB ($3\text{–}6$) makes W/O emulsions, whereas high HLB ($8\text{–}16$) makes O/W emulsions.
- **Sanity check:** $w_{\text{high}}$ must be between $0$ and $1$, and $w_{\text{low}} HLB_{\text{low}} + w_{\text{high}} HLB_{\text{high}}$ must reproduce $RHLB_{\text{mix}}$ exactly.

---

## Appendix A. Formula sheet

| Quantity / Law | Formula | Symbols & Units |
|---|---|---|
| **Number-average molecular weight** | $\overline{M}_n = \sum x_i M_i = \dfrac{\sum N_i M_i}{\sum N_i}$ | $\text{g/mol}$; $x_i$ mole fraction |
| **Weight-average molecular weight** | $\overline{M}_w = \sum w_i M_i = \dfrac{\sum N_i M_i^2}{\sum N_i M_i}$ | $\text{g/mol}$; $w_i$ mass fraction |
| **Dispersity (PDI)** | $Đ = \dfrac{\overline{M}_w}{\overline{M}_n} \ge 1$ | Dimensionless |
| **Carothers equation (equimolar)** | $\overline{X}_n = \dfrac{1}{1 - p}, \quad Đ = 1 + p$ | $p$ fractional group conversion ($0 \le p < 1$) |
| **Carothers equation (imbalanced)** | $\overline{X}_n = \dfrac{1 + r}{1 + r - 2rp}, \quad \overline{X}_{n,\max} = \dfrac{1 + r}{1 - r}$ | $r = N_{A,0}/N_{B,0} \le 1$ |
| **Fox copolymer $T_g$ equation** | $\dfrac{1}{T_g} = \dfrac{w_1}{T_{g,1}} + \dfrac{w_2}{T_{g,2}}$ | $T_g, T_{g,1}, T_{g,2}$ in **$\text{K}$**; $w_1 + w_2 = 1$ |
| **Kinematic and dynamic viscosity** | $\nu = \dfrac{\mu}{\rho}$ | $\nu$ in $\text{m}^2/\text{s}$ ($1\text{ cSt} = 10^{-6}\text{ m}^2/\text{s}$); $\mu$ in $\text{Pa}\cdot\text{s}$; $\rho$ in $\text{kg/m}^3$ |
| **ASTM D2270 VI ($VI \le 100$, $U \ge H$)** | $VI = \dfrac{L - U}{L - H} \times 100$ | $U, L, H$ in $\text{mm}^2/\text{s}$ ($\text{cSt}$) at $40\ ^\circ\text{C}$ |
| **ASTM D2270 VI ($VI > 100$, $U < H$)** | $N = \dfrac{\log_{10} H - \log_{10} U}{\log_{10} Y}, \quad VI = \dfrac{10^N - 1}{0.00715} + 100$ | $Y$ in $\text{mm}^2/\text{s}$ at $100\ ^\circ\text{C}$ ($Y \ge 2.0$) |
| **Griffin HLB (ethoxylated nonionic)** | $HLB = 20\left(\dfrac{M_h}{M}\right) = \dfrac{E}{5}$ | $M_h, M$ in $\text{g/mol}$; $E$ wt% ethylene oxide |
| **Griffin HLB (fatty acid ester)** | $HLB = 20\left(1 - \dfrac{S}{A}\right)$ | $S$ saponification number; $A$ acid number |
| **Linear HLB blending** | $w_B = \dfrac{RHLB - HLB_A}{HLB_B - HLB_A}, \quad w_A = 1 - w_B$ | $w_A, w_B$ mass fractions of emulsifiers |

---

## Appendix B. Board traps

1. **Inverting $\overline{M}_n$ and $\overline{M}_w$:** $\overline{M}_w$ is always greater than or equal to $\overline{M}_n$ because heavier chains carry more mass weight; $Đ = \overline{M}_w / \overline{M}_n$ is always at least $1.0$.
2. **Stoichiometric ratio $r > 1$ in Carothers equation:** Always define $r = N_{A,0}/N_{B,0} \le 1$ with the limiting functional group in the numerator; plugging $r > 1$ produces a negative or nonsensical $\overline{X}_n$.
3. **Using Celsius in the Fox equation:** $1/T_g = w_1/T_{g,1} + w_2/T_{g,2}$ requires **Kelvin**; using $^\circ\text{C}$ fails completely when a rubber component has a negative $T_g$.
4. **Assuming amorphous polymers have a $T_m$:** Fully amorphous polymers (such as atactic polystyrene and polycarbonate) exhibit only a glass transition $T_g$ and soften gradually without a sharp crystalline melting point $T_m$.
5. **Confusing high VI with high viscosity:** Viscosity Index measures **how little viscosity changes with temperature**, not how thick the oil is at $40\ ^\circ\text{C}$. A thin ISO VG 32 synthetic oil can have $VI = 160$ while a thick ISO VG 460 mineral oil has $VI = 95$.
6. **Using the linear VI formula when $U < H$:** Whenever an oil's $40\ ^\circ\text{C}$ viscosity $U$ is lower than the ASTM D2270 Table 1 $H$ value ($VI > 100$), you must switch to the logarithmic $N$ formula.
7. **Group III vs. Group IV base oils:** API Group III base oils are severely hydrocracked mineral oils ($VI \ge 120$), whereas Group IV is strictly chemically synthesized **polyalphaolefin (PAO)**; esters and PAGs belong to Group V.
8. **NLGI number direction:** Higher NLGI numbers mean **stiffer** grease and **smaller** ASTM D217 cone penetration depth (NLGI 2 is $265\text{–}295\text{ dmm}$; NLGI 3 is $220\text{–}250\text{ dmm}$).
9. **Mixing incompatible grease thickeners:** Switching a bearing directly from lithium complex to polyurea or calcium sulfonate without purging can soften or harden the thickener matrix and cause bearing failure.
10. **Mixing anionic and cationic surfactants:** Oppositely charged surfactants neutralize each other and precipitate out of solution and stop detergency and emulsification.
11. **Swapping Krafft point and cloud point:** Krafft temperature is a **minimum** operating temperature for **ionic** surfactants; cloud point is an **upper** solubility limit for **nonionic** ethoxylates.
12. **Swapping O/W and W/O HLB ranges:** Low HLB ($3\text{–}6$, oil-soluble) produces **water-in-oil (W/O)** emulsions; high HLB ($8\text{–}16$, water-soluble) produces **oil-in-water (O/W)** emulsions such as soluble cutting fluids.

---

## Appendix C. Source index

### Authoritative Engineering References

| Source | Chapters / Clauses Used | Pack Section |
|---|---|---|
| **Callister & Rethwisch**, *Materials Science and Engineering: An Introduction* (10th ed., Wiley) | Ch. 14 (Polymer Structures: $\overline{M}_n$, $\overline{M}_w$, tacticity, crystallinity); Ch. 15 ($T_g$, $T_m$, plasticizers) | Section 1.1, 1.3, Fig. 1, Ex. 1 |
| **G. Odian**, *Principles of Polymerization* (4th ed., Wiley) | Ch. 1 (Molecular Weight & Dispersity); Ch. 2 (Step Polymerization & Carothers Equation) | Section 1.1, 1.2, Ex. 1 |
| **T. Mang & W. Dresel**, *Lubricants and Lubrication* (3rd ed., Wiley-VCH) | Ch. 2 (Stribeck Curve); Ch. 3 (Rheology/Viscosity); Ch. 4 (Base Oils); Ch. 5–6 (Additives); Ch. 16 (Greases) | Section 2.1–2.4, Fig. 2 |
| **API 1509 Annex E**, **ISO 3448**, **ASTM D2270-24**, **ASTM D217 / NLGI** | Base Oil Groups I–V; ISO VG $\pm 10\%$ bands at $40\ ^\circ\text{C}$; Table 1 $L/H$ & VI formulas; NLGI 000–6 worked penetration | Section 2.2–2.4, Fig. 2, Ex. 2 |
| **M. J. Rosen & J. T. Kunjappu**, *Surfactants and Interfacial Phenomena* (4th ed., Wiley) | Ch. 1 (Surfactant Classes); Ch. 3–4 (CMC, Krafft Point, Cloud Point); Ch. 8 (Griffin HLB & Emulsions) | Section 3.1–3.4, Fig. 3, Ex. 3 |

### Figure Register

| Figure File (`.webp`) | Pack Section | Data Basis & Visual Content |
|---|---|---|
| `poly-lub-01-polymer-mw-and-transitions.webp` | Section 1.1 / 1.3 | Two-panel schematic plotted in Python: (A) lognormal polymer MW distribution comparing broad ($Đ \approx 1.8$) vs. narrow ($Đ \approx 1.08$) chains with $\overline{M}_n$ and $\overline{M}_w$; (B) specific volume vs. temperature comparing amorphous ($T_g$) and semi-crystalline ($T_g, T_m$) polymers |
| `poly-lub-02-stribeck-and-viscosity-index.webp` | Section 2.1 / 2.3 | Two-panel engineering plot: (A) Stribeck curve ($f$ vs. $\mu N / p$) across boundary, mixed, and hydrodynamic regimes; (B) Walther viscosity-temperature curves anchored at $Y = 12.0\text{ cSt}$ ($100\ ^\circ\text{C}$) using ASTM D2270 Table 1 values ($L = 201.9$, $H = 108.0$, $U = 72.0$ for $VI = 164$) |
| `poly-lub-03-surfactant-cmc-and-hlb.webp` | Section 3.2 / 3.3 | Two-panel diagram: (A) surface tension $\gamma$ vs. $\log_{10}(C)$ illustrating interfacial packing and the CMC break; (B) Griffin HLB 0–20 application spectrum |
