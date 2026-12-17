---
type: reading-pack
status: draft
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Metals, alloys & steel classification"
subtopic:
  - "Steel grades & classification"
  - "Alloying elements & effects"
  - "Cast & wrought irons"
  - "Nonferrous metals & alloys"
concepts:
  - Blast furnace pig iron, BOF/EAF steelmaking, cupola cast iron, puddled wrought iron
  - AISI-SAE four- and five-digit steel designations, UNS cross-reference, plain-carbon steel brackets
  - Austenite vs. ferrite stabilizers, eutectoid shifts, hot shortness (S/MnS), cold shortness (P)
  - IIW carbon equivalent weldability, Brinell-to-UTS correlation, steel density and modulus invariance
  - Cast iron carbon equivalent, silicon graphitization, gray, ductile (SG), white, malleable, and CGI microstructures
  - AISI tool-steel letter classes, secondary hardening, hot (red) hardness, 18-4-1 T1 vs. M2 HSS, tungsten equivalent
  - Stainless steel passivation (Cr2O3), austenitic, ferritic, martensitic, duplex, PH families, sensitization, Schaeffler diagram
  - Copper brasses and bronzes, AA aluminum 1xxx-7xxx series and tempers, Mg, Ti, Ni superalloys, Babbitt bearings, specific strength
sources:
  - "Callister and Rethwisch, Materials Science and Engineering: An Introduction (10th ed.), Ch. 11, pp. 402-438"
  - "Askeland and Wright, The Science and Engineering of Materials (7th ed.), Ch. 13-14"
  - "Budynas and Nisbett, Shigley's Mechanical Engineering Design (11th ed.), Ch. 2, pp. 42-68"
  - "ASM Handbook Vol. 1 and Vol. 2; ASTM A48, A240, A536; SAE J403, J404; IIW Doc. IX-535-67"
board-subject: MD
semester: 3rd Year - 2nd Semester
needs:
  - "[[Phase Diagrams, Phase Transformations and Heat Treatment]]"
tags:
  - reading-pack
  - materials-science
  - ferrous-alloys
  - non-ferrous-alloys
  - aisi-sae
  - cast-iron
  - tool-steels
  - stainless-steels
---

# Ferrous and Non-Ferrous Alloys: AISI-SAE Steel Numbering, Cast Irons, and Tool Steels

> [!abstract] Reading Pack Scope and Roadmap
> **Core Question:** Given an alloy designation (such as AISI 4140H, ASTM Class 30 gray iron, M2 high-speed steel, AISI 316L stainless, or Al 7075-T6), how do its chemistry and crystal phases determine its strength, ductility, weldability, hot hardness, and mass in service?
> **Prerequisites:** [[Phase Diagrams, Phase Transformations and Heat Treatment]] (iron allotropes $\alpha$, $\gamma$, $\delta$; critical points $A_1 = 727^\circ\text{C}$ at $0.76\text{ wt\% C}$, eutectic $1147^\circ\text{C}$ at $4.30\text{ wt\% C}$, cementite $\text{Fe}_3\text{C}$ at $6.70\text{ wt\% C}$; pearlite, bainite, martensite, and tempering).
> **Companion Note:** [[Engineering Materials and Corrosion]] introduces broad material families and electrochemical corrosion mechanisms. This reading pack goes deeper into ferrous metallurgy, AISI-SAE and UNS code decoding, alloying element shifts, cast iron graphite control, tool and stainless steels, and quantitative non-ferrous alloy selection.

---

## 1. Iron-carbon smelting and commercial boundaries

Every steel shaft, gray-iron machine bed, and wrought-iron railing starts from the same raw reduction step: stripping oxygen out of iron ore ($\text{Fe}_2\text{O}_3$ or $\text{Fe}_3\text{O}_4$) inside a blast furnace (Callister, 10th ed., Ch. 11, p. 402). Coke supplies both the heat and the carbon monoxide ($\text{CO}$) gas that reduces the ore, while limestone ($\text{CaCO}_3$) is a flux that binds silica impurities into molten slag. Because the liquid iron sits in direct contact with incandescent coke at the hearth, the tapped product (**pig iron**) leaves the blast furnace saturated with $3.5\text{ to }4.5\text{ wt\% C}$, along with $1\text{ to }3\text{ wt\% Si}$ plus variable manganese, phosphorus, and sulfur. Pig iron is too brittle for direct structural use; every commercial ferrous alloy is defined by how much carbon and silicon the subsequent refining furnace removes or adjusts.

> [!info] Primary Ferrous Refining Routes
> - **Steelmaking (BOF and EAF):** A **Basic Oxygen Furnace (BOF)** blows high-purity oxygen through molten pig iron and scrap to oxidize carbon below $2.14\text{ wt\%}$ (typically below $1.0\text{ wt\%}$ for structural and machinery steels). An **Electric Arc Furnace (EAF)** melts scrap steel and direct-reduced iron using graphite electrodes, giving tight chemical control for alloy, tool, and stainless steels.
> - **Foundry Remelting (Cupola and Induction Furnaces):** A **cupola furnace** remelts pig iron, cast-iron scrap, and steel scrap with coke and limestone to produce gray, white, or base iron for ductile castings. **Induction furnaces** melt cleaner charges with exact carbon and silicon control.
> - **Puddling (Wrought Iron):** Molten pig iron is decarburized in a reverberatory puddling furnace until carbon drops below $0.08\text{ to }0.10\text{ wt\%}$. As carbon leaves, the melting point rises above the furnace temperature, leaving a pasty ball of nearly pure ferrite interlaced with $1\text{ to }3\text{ wt\%}$ fibrous iron-silicate slag.

From [[Phase Diagrams, Phase Transformations and Heat Treatment]], the metallurgical boundary between **steel** and **cast iron** is the maximum solubility of carbon in FCC austenite ($\gamma$-Fe): **$2.14\text{ wt\% C}$ at $1147^\circ\text{C}$** (Callister, 10th ed., Ch. 9, p. 333).[^1] Any iron-carbon alloy below $2.14\text{ wt\% C}$ can be heated into a single-phase austenite field and hot-worked by rolling or forging. Above $2.14\text{ wt\% C}$, liquid iron solidifies through a eutectic reaction at $1147^\circ\text{C}$ ($4.30\text{ wt\% C}$), which lowers the melting temperature by roughly $390^\circ\text{C}$ compared to pure iron ($1538^\circ\text{C}$) and produces high fluidity for intricate sand castings.

> [!tip] Quick fact
> **Wrought iron** differs from ultra-low-carbon steel because it contains $1\text{ to }3\text{ wt\%}$ mechanically entrained iron-silicate slag stretched into directional stringers during rolling. Those slag fibers give wrought iron high ductility, easy forge-welding, and good atmospheric corrosion resistance, though modern mild steel has replaced it in almost all structural work.

![[mse-alloys-01-ferrous-production-and-carbon-map.webp|540]]
*Figure 1. Primary ferrous smelting routes from blast-furnace pig iron to BOF/EAF steels, cupola cast irons, and puddled wrought iron (top), paired with the commercial carbon-content classification scale anchored to the Fe-Fe3C critical compositions (bottom).*

---

## 2. Plain-carbon steels and AISI-SAE numbering

Carbon is the single most potent and economical strengthening element in iron (Callister, 10th ed., Ch. 11, pp. 403-408). When carbon increases from $0.10\text{ wt\%}$ to the eutectoid $0.76\text{ wt\%}$ in annealed plain-carbon steel, hard lamellar pearlite ($\alpha + \text{Fe}_3\text{C}$) progressively replaces soft BCC ferrite ($\alpha$). Tensile strength climbs steadily from roughly $365\text{ MPa}$ to $760\text{ MPa}$, while elongation drops by more than half. Past $0.76\text{ wt\% C}$, a continuous network of brittle proeutectoid cementite forms along prior austenite grain boundaries in slowly cooled steel, so annealed tensile strength levels off or dips slightly even though hardness and wear resistance continue to climb.

Engineers group plain-carbon steels into three main carbon brackets:[^2]

| Category | Typical Carbon Range (wt% C) | Representative Grades | Heat-Treatment Response | Typical Mechanical Applications |
| :--- | :--- | :--- | :--- | :--- |
| **Low-carbon (mild) steel** | $< 0.25\text{ (or }0.30\text{)}$ | AISI 1008, 1018, 1020, ASTM A36 | Cannot be hardened effectively by quench-and-temper; strengthened by cold working or carburizing | Structural shapes, sheet metal, rivets, pipes, carburized gears and pins |
| **Medium-carbon steel** | $0.25\text{ to }0.60$ | AISI 1035, 1040, 1045, 1050 | Responds well to quenching and tempering in thin sections; good strength-toughness balance | Shafts, axles, connecting rods, crankshafts, gears, couplings |
| **High-carbon steel** | $0.60\text{ to }1.40$ | AISI 1080, 1095 | High hardness and wear resistance after quenching; low weldability and ductility | Springs, cutting blades, chisels, files, high-strength wire, dies |

To specify exact chemistry without writing out a full assay on every drawing, mechanical engineers use the **AISI-SAE four-digit numbering system** (SAE J403, SAE J404; Shigley, 11th ed., Ch. 2, p. 51) and its cross-reference, the **Unified Numbering System (UNS)**.

> [!info] AISI-SAE Four-Digit and Five-Digit Steel Code Structure
> In an AISI-SAE code **`XXYY`** (or **`XXYYY`** for carbon $\ge 1.00\text{ wt\%}$):
> - **First digit (`X`):** Identifies the principal alloy family (`1` = plain carbon / resulfurized / manganese, `2` = nickel, `3` = nickel-chromium, `4` = molybdenum, `5` = chromium, `6` = chromium-vanadium, `7` = tungsten-chromium, `8` = nickel-chromium-molybdenum, `9` = silicon-manganese or triple-alloy).
> - **Second digit (`X`):** Indicates the subclass or approximate percentage of the main alloying element (for example, `23xx` contains roughly $3.5\%\text{ Ni}$, whereas `41xx` is Cr-Mo and `43xx` is Ni-Cr-Mo).
> - **Last two digits (`YY`):** Give the **nominal carbon content in hundredths of a percent ("points")**. Thus `1045` averages $0.45\text{ wt\% C}$, and `52100` (five digits) averages $1.00\text{ wt\% C}$ with roughly $1.45\text{ wt\% Cr}$.
> - **Optional letters:** Prefix letters denote historical steelmaking furnaces (`B` = acid Bessemer, `C` = basic open-hearth, `E` = electric furnace). Mid-code letters indicate special additions (`L` = leaded for machinability, such as `12L14`; `B` = boron for hardenability, such as `50B60`). Suffix **`H`** (such as `4140H`) specifies guaranteed Jominy hardenability band limits.

| AISI-SAE Series | Alloy Family | Nominal Alloying Chemistry | Signature Engineering Uses |
| :--- | :--- | :--- | :--- |
| **10xx** | Plain carbon | $\le 1.0\%\text{ Mn}$, low S and P | General structural, shafts, springs |
| **11xx / 12xx** | Free-machining carbon | Resulfurized (`11xx`); resulfurized + rephosphorized (`12xx`) | Screw-machine parts, bushings, fasteners |
| **13xx** | Manganese | $\sim 1.75\%\text{ Mn}$ | Heavy-duty axles, bolts, gears |
| **23xx / 25xx** | Nickel | $3.5\%\text{ Ni}$ (`23xx`); $5.0\%\text{ Ni}$ (`25xx`) | High-toughness shafts, low-temperature parts |
| **31xx / 33xx** | Nickel-chromium | $1.25\%\text{ Ni}, 0.65\%\text{ Cr}$ (`31xx`); $3.5\%\text{ Ni}, 1.5\%\text{ Cr}$ (`33xx`) | Heavy-section forgings, armor, large gears |
| **40xx / 41xx** | Molybdenum / Cr-Mo | $0.25\%\text{ Mo}$ (`40xx`); $0.95\%\text{ Cr}, 0.20\%\text{ Mo}$ (`41xx`) | Aircraft tubing, high-strength shafts, drill collars (`4140`) |
| **43xx** | Ni-Cr-Mo | $1.8\%\text{ Ni}, 0.8\%\text{ Cr}, 0.25\%\text{ Mo}$ | Deep-hardening aircraft landing gear, heavy shafts (`4340`) |
| **46xx / 48xx** | Ni-Mo | $1.8\%\text{ Ni}, 0.25\%\text{ Mo}$ (`46xx`); $3.5\%\text{ Ni}, 0.25\%\text{ Mo}$ (`48xx`) | Carburized roller bearings and transmission gears |
| **51xx / 52xxx** | Chromium | $0.8\text{ to }1.05\%\text{ Cr}$ (`51xx`); $1.45\%\text{ Cr}, 1.0\%\text{ C}$ (`52100`) | Leaf springs (`5160`), ball and roller bearings (`52100`) |
| **61xx** | Chromium-vanadium | $0.8\text{ to }0.95\%\text{ Cr}, 0.10\text{ to }0.15\%\text{ V}$ | High-fatigue coil springs, hand tools (`6150`) |
| **86xx / 87xx** | Triple alloy (Ni-Cr-Mo) | $0.55\%\text{ Ni}, 0.50\%\text{ Cr}, 0.20\%\text{ Mo}$ | Case-hardened gears (`8620`), universal joints |
| **92xx** | Silicon-manganese | $\sim 2.0\%\text{ Si}, 0.85\%\text{ Mn}$ | Heavy leaf and coil springs (`9260`) |

The **UNS** cross-references AISI-SAE steels with a single letter plus five digits: **`G`** for carbon and alloy steels (so `UNS G41400` equals `AISI 4140`, and `UNS H41400` equals `AISI 4140H`), **`S`** for stainless steels, **`T`** for tool steels, **`F`** for cast irons, **`A`** for aluminum alloys, **`C`** for copper alloys, and **`N`** for nickel alloys.

> [!tip] Quick fact
> In the `11xx` and `12xx` free-machining series, added sulfur forms soft manganese sulfide ($\text{MnS}$) inclusions that break chips cleanly and lubricate the tool face. That gain in machinability comes at the cost of lower transverse toughness and weldability.

![[mse-alloys-02-aisi-sae-decoding-and-properties.webp|540]]
*Figure 2. Anatomy of an AISI-SAE steel designation and its UNS cross-reference (left), alongside the strength-versus-ductility trade-off of annealed plain-carbon steels across the 0.76 wt% C eutectoid composition (right).*

> [!example] Worked Example 1: Decoding AISI-SAE and UNS Steel Designations
> **Problem:** Decode the alloy family, special chemistry or process notes, and nominal carbon content of each designation: (a) `AISI 1020`, (b) `AISI C1112`, (c) `SAE 1320`, (d) `SAE 2340`, (e) `AISI 4140H`, (f) `AISI 52100`, (g) `SAE 9260`, and (h) `UNS G10400`.
>
> **Solution:**
> Read the first two digits for the alloy family, the last two (or three) digits for nominal carbon in points ($0.01\text{ wt\% C}$ per point), and any prefix or suffix letter for process or hardenability controls:
> - **(a) `AISI 1020`:** `10` = plain-carbon steel; `20` = $0.20\text{ wt\% C}$ nominal (low-carbon mild steel).
> - **(b) `AISI C1112`:** Prefix `C` = basic open-hearth furnace steel; `11` = resulfurized free-machining carbon steel; `12` = $0.12\text{ wt\% C}$ nominal.
> - **(c) `SAE 1320`:** `13` = manganese alloy steel ($\sim 1.75\text{ wt\% Mn}$); `20` = $0.20\text{ wt\% C}$ nominal.
> - **(d) `SAE 2340`:** `23` = nickel steel ($\sim 3.5\text{ wt\% Ni}$); `40` = $0.40\text{ wt\% C}$ nominal.
> - **(e) `AISI 4140H`:** `41` = chromium-molybdenum alloy steel ($\sim 0.95\%\text{ Cr}, 0.20\%\text{ Mo}$); `40` = $0.40\text{ wt\% C}$ nominal; suffix `H` = guaranteed Jominy hardenability band.
> - **(f) `AISI 52100`:** Five-digit bearing steel; `52` = high-chromium steel ($\sim 1.45\text{ wt\% Cr}$); `100` = $1.00\text{ wt\% C}$ nominal.
> - **(g) `SAE 9260`:** `92` = silicon-manganese spring steel ($\sim 2.0\text{ wt\% Si}, 0.85\text{ wt\% Mn}$); `60` = $0.60\text{ wt\% C}$ nominal.
> - **(h) `UNS G10400`:** Prefix `G` = AISI-SAE carbon/alloy steel; middle four digits `1040` = AISI 1040 plain-carbon steel with $0.40\text{ wt\% C}$ nominal (standard allowable range $0.37\text{ to }0.44\text{ wt\% C}$).
>
> > [!success] Answer
> > `1020`: plain C, $0.20\%\text{ C}$; `C1112`: basic open-hearth resulfurized free-machining, $0.12\%\text{ C}$; `1320`: Mn steel ($\sim 1.75\%\text{ Mn}$), $0.20\%\text{ C}$; `2340`: Ni steel ($\sim 3.5\%\text{ Ni}$), $0.40\%\text{ C}$; `4140H`: Cr-Mo with H-band hardenability, $0.40\%\text{ C}$; `52100`: Cr bearing steel ($\sim 1.45\%\text{ Cr}$), $1.00\%\text{ C}$; `9260`: Si-Mn spring steel ($\sim 2\%\text{ Si}$), $0.60\%\text{ C}$; `UNS G10400`: AISI 1040 plain C, $0.40\%\text{ C}$.

---

## 3. Alloying elements and hardenability

Plain-carbon steels harden completely only in thin sections because their pearlite nose on the TTT diagram sits at roughly $1\text{ second}$. Quenching a $75\text{ mm}$ diameter AISI 1045 shaft in oil leaves a soft pearlitic core, while quenching it in water risks quench cracking. Engineers add alloying elements to shift the TTT pearlite and bainite noses to the right so thick sections through-harden in oil or air with minimal distortion (Askeland, 7th ed., Ch. 13, pp. 490-496).

Every substitutional alloying element modifies the iron-carbon phase diagram in two coupled ways:
1. **Eutectoid temperature ($A_1$) shift:** **Austenite stabilizers** ($\text{Ni}, \text{Mn}$, plus interstitial $\text{C}, \text{N}$) expand the FCC $\gamma$ field and **lower** $A_1$ below $727^\circ\text{C}$. **Ferrite stabilizers** ($\text{Cr}, \text{Mo}, \text{W}, \text{V}, \text{Si}, \text{Ti}$) expand the BCC $\alpha$ field and **raise** $A_1$ above $727^\circ\text{C}$.
2. **Eutectoid carbon shift:** Regardless of whether an element stabilizes austenite or ferrite, **all common alloying elements lower the eutectoid carbon content** below $0.76\text{ wt\% C}$. A steel with $0.50\text{ wt\% C}$ and $5\text{ wt\% Cr}$ behaves as a eutectoid or slightly hypereutectoid steel rather than a hypoeutectoid one.

| Element | Phase Role | Primary Metallurgical Effects in Steel |
| :--- | :--- | :--- |
| **Manganese (Mn)** | Austenite stabilizer | Increases hardenability; binds sulfur as harmless $\text{MnS}$ instead of low-melting $\text{FeS}$ to prevent **hot shortness** (red shortness during hot rolling). |
| **Nickel (Ni)** | Austenite stabilizer | Strengthens ferrite without forming carbides; sharply lowers the ductile-to-brittle transition temperature (DBTT) for cryogenic toughness. |
| **Chromium (Cr)** | Ferrite stabilizer, carbide former | Strongly increases hardenability and wear resistance; forms passive $\text{Cr}_2\text{O}_3$ corrosion film above $10.5\text{ wt\%}$ (stainless steel). |
| **Molybdenum (Mo)** | Ferrite stabilizer, strong carbide former | Raises hardenability and high-temperature creep strength; suppresses **temper embrittlement** in Ni-Cr steels; promotes secondary hardening. |
| **Vanadium (V)** | Ferrite stabilizer, strong carbide former | Forms fine $\text{VC}$ precipitates that pin austenite grain boundaries, keeping grains fine during heat treatment; boosts fatigue strength and red hardness. |
| **Tungsten (W)** | Ferrite stabilizer, strong carbide former | Forms dense, hard carbides that resist softening at red heat; key element in T-series high-speed tool steels. |
| **Silicon (Si)** | Ferrite stabilizer, deoxidizer | Deoxidizes molten steel ("killed" steel); raises elastic limit in spring steels (`9260`); raises electrical resistivity in transformer laminations; promotes graphitization in cast irons. |
| **Boron (B)** | Interstitial / grain-boundary segregant | Trace additions ($0.0005\text{ to }0.003\text{ wt\%}$) strongly boost hardenability in low- and medium-carbon steels without hurting formability. |
| **Sulfur (S)** | Impurity / machinability additive | Forms brittle, low-melting $\text{FeS}$ grain-boundary films (**hot shortness**) unless countered by Mn; intentional addition with Mn improves machinability. |
| **Phosphorus (P)** | Ferrite stabilizer / impurity | Dissolves in ferrite and causes **cold shortness** (brittleness at room temperature); kept below $0.04\text{ wt\%}$ except in `12xx` free-machining and weathering steels. |
| **Aluminum (Al), Ti, Nb** | Grain refiners / stabilizers | Form fine nitrides or carbides ($\text{AlN}, \text{TiC}, \text{NbC}$) that restrict grain growth; Ti and Nb stabilize stainless steels against intergranular corrosion. |

> [!tip] Quick fact
> Memorize the two classic impurity traps: **Sulfur causes hot shortness** (cracking during hot working due to liquid $\text{FeS}$ at grain boundaries, cured by manganese), whereas **phosphorus causes cold shortness** (brittle fracture at ambient or low temperature).

### Weldability and density invariance

The same alloying elements that boost hardenability also encourage brittle untempered martensite in the heat-affected zone (HAZ) beside a weld. Welding engineers quantify this risk using the **International Institute of Welding (IIW) Carbon Equivalent** (IIW Doc. IX-535-67):

$$\text{CE}_{\text{IIW}} = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \frac{\%\text{Ni} + \%\text{Cu}}{15}$$

- $\text{CE}_{\text{IIW}} \le 0.35\%$: Readily weldable; preheat is normally unnecessary in thin-to-moderate sections.
- $0.35\% < \text{CE}_{\text{IIW}} \le 0.45\%$: Moderate weldability; low-hydrogen electrodes and modest preheat are recommended for thicker sections.
- $\text{CE}_{\text{IIW}} > 0.45\%$: Poor weldability; high risk of HAZ hydrogen-induced cold cracking unless strict preheat, interpass control, and post-weld heat treatment (PWHT) are applied.

Two practical workshop relationships appear repeatedly in machine-design problems (Shigley, 11th ed., Ch. 2, pp. 47-52):
1. **Brinell hardness to ultimate tensile strength (for steels):**
   $$\text{UTS}\;(\text{MPa}) \approx 3.45 \times \text{HB} \qquad \text{or} \qquad \text{UTS}\;(\text{ksi}) \approx 0.50 \times \text{HB}$$
2. **Elastic modulus and density invariance across steels:** Adding $1\text{ to }3\text{ wt\%}$ alloying elements or quenching and tempering a steel can triple its yield strength, yet its Young's modulus ($E \approx 200\text{ to }207\text{ GPa}$) and density ($\rho \approx 7850\text{ kg/m}^3 \approx 0.284\text{ lb/in}^3$) change by less than $1\%$. Replacing an AISI 1030 shaft with an AISI 4340 shaft of the exact same dimensions leaves its weight and stiffness unchanged while raising its yield capacity.

![[mse-alloys-03-alloying-effects-eutectoid-shift.webp|540]]
*Figure 3. Influence of alloying element concentration on eutectoid temperature A1 (left, splitting ferrite stabilizers above 727 °C from austenite stabilizers below 727 °C) and eutectoid carbon content (right, lowered below 0.76 wt% C by every common alloying element).*

> [!example] Worked Example 2: Weldability ($\text{CE}_{\text{IIW}}$), Brinell-to-UTS, and Shaft Mass
> **Problem:**
> (a) Compute $\text{CE}_{\text{IIW}}$ and assess weldability for three steels: AISI 1018 ($0.18\%\text{ C}, 0.75\%\text{ Mn}$), ASTM A36 ($0.25\%\text{ C}, 0.90\%\text{ Mn}$), and AISI 4340 ($0.40\%\text{ C}, 0.70\%\text{ Mn}, 0.80\%\text{ Cr}, 0.25\%\text{ Mo}, 1.80\%\text{ Ni}$).
> (b) A quenched-and-tempered AISI 4140 gear blank measures $\text{HB} = 280$. Estimate its ultimate tensile strength in MPa and ksi.
> (c) A $6\text{ in}$ diameter by $24\text{ in}$ long shaft machined from AISI 4340 weighs $195\text{ lb}$. What is the mass in kilograms if the exact same shaft is machined from plain-carbon AISI 1030?
>
> **Solution:**
> **(a) IIW Carbon Equivalent:**
> $$\text{CE}_{\text{IIW}}(1018) = 0.18 + \frac{0.75}{6} = 0.18 + 0.125 = 0.305\% \quad (\le 0.35\%: \text{readily weldable})$$
> $$\text{CE}_{\text{IIW}}(\text{A36}) = 0.25 + \frac{0.90}{6} = 0.25 + 0.150 = 0.400\% \quad (0.35\text{--}0.45\%: \text{moderate; preheat thick sections})$$
> $$\text{CE}_{\text{IIW}}(4340) = 0.40 + \frac{0.70}{6} + \frac{0.80 + 0.25}{5} + \frac{1.80}{15} = 0.40 + 0.1167 + 0.210 + 0.120 = 0.847\% \quad (> 0.45\%: \text{poor; strict preheat and PWHT})$$
>
> **(b) Brinell Hardness to UTS:**
> $$\text{UTS} \approx 3.45 \times 280 = 966\text{ MPa}, \qquad \text{UTS} \approx 0.50 \times 280 = 140\text{ ksi}\;(965.3\text{ MPa})$$
>
> **(c) Shaft Mass in AISI 1030:**
> Because plain-carbon and low-alloy steels share essentially the same density ($\rho \approx 7850\text{ kg/m}^3 \approx 0.2836\text{ lb/in}^3$), the weight of the shaft does not change when switching from AISI 4340 to AISI 1030:
> $$m = 195\text{ lb} \times 0.45359\text{ kg/lb} = 88.45\text{ kg}$$
> *(Sanity check on cylinder geometry: $V = \frac{\pi}{4}(6)^2(24) = 678.6\text{ in}^3 \implies W = 678.6 \times 0.2836 = 192.5\text{ lb} \approx 87.3\text{ kg}$, confirming the stated $195\text{ lb}$ is consistent with a solid steel shaft plus minor flange/shoulder allowance.)*
>
> > [!success] Answer
> > (a) $\text{CE}_{\text{IIW}} = 0.305\%$ (1018, good), $0.400\%$ (A36, moderate), $0.847\%$ (4340, poor, requires preheat and PWHT).
> > (b) $\text{UTS} \approx 966\text{ MPa}$ ($140\text{ ksi}$).
> > (c) $m \approx 88.5\text{ kg}$ (unchanged from the $195\text{ lb}$ AISI 4340 shaft).

---

## 4. Cast irons and wrought iron

In [[Phase Diagrams, Phase Transformations and Heat Treatment]], the metastable $\text{Fe}-\text{Fe}_3\text{C}$ diagram shows cementite as the carbon-rich phase. In real cast irons ($2.14\text{ to }4.5\text{ wt\% C}$, commercially $2.5\text{ to }4.0\text{ wt\% C}$), cementite is thermodynamically unstable relative to pure **graphite** (Callister, 10th ed., Ch. 11, pp. 412-419). Whether a solidified casting contains hard, brittle cementite or soft graphite depends on two competing knobs: **silicon content** (typically $1.0\text{ to }3.0\text{ wt\% Si}$, a strong graphitizer) and **cooling rate** (slower cooling in thicker sand-cast sections gives carbon time to nucleate as graphite).

Because silicon and phosphorus shift the eutectic composition to lower carbon levels, foundry metallurgists evaluate the **Cast Iron Carbon Equivalent ($\text{CE}_{\text{cast}}$)** (Askeland, 7th ed., Ch. 13, p. 513):

$$\text{CE}_{\text{cast}} = \%\text{C} + \frac{\%\text{Si} + \%\text{P}}{3}$$

Compare $\text{CE}_{\text{cast}}$ against the eutectic benchmark of **$4.30\%$**:
- $\text{CE}_{\text{cast}} < 4.30\%$: **Hypoeutectic** cast iron (solidifies primary austenite dendrites first; higher strength).
- $\text{CE}_{\text{cast}} = 4.30\%$: **Eutectic** cast iron (lowest melting point, highest fluidity, minimal shrinkage).
- $\text{CE}_{\text{cast}} > 4.30\%$: **Hypereutectic** cast iron (precipitates coarse primary kish graphite first; lower strength, high thermal conductivity).

Equivalently, the shifted eutectic carbon concentration for a given silicon and phosphorus level is:

$$C_{\text{eut}} = 4.30 - \frac{\%\text{Si} + \%\text{P}}{3}$$

Once carbon precipitates as graphite, **the shape of the graphite particles** governs mechanical behavior far more than the total carbon weight percent. Sharp, interconnected graphite flakes act as internal cracks under tension and cause brittle fracture, yet those same flakes absorb elastic strain energy and provide unmatched vibration damping and machinability. Rounding the graphite into isolated spheres eliminates internal stress concentrators and raises tensile strength and elongation to steel-like levels.

| Cast Iron Type | Graphite / Carbide Form | How It Is Produced | Typical Tensile Strength & Elongation | Signature Applications |
| :--- | :--- | :--- | :--- | :--- |
| **Gray Cast Iron** | Sharp, interconnected **graphite flakes** | Slow-to-moderate cooling with $1.0\text{ to }2.8\%\text{ Si}$ | $140\text{ to }415\text{ MPa}$; $< 1\%$ elong. (compressive strength $3\text{ to }4\times$ tensile) | Lathe beds, machine frames, engine blocks, brake rotors, flywheels |
| **Ductile (Nodular / SG) Iron** | Isolated **graphite spheres (nodules)** | Add trace **magnesium ($0.03\text{ to }0.05\%$)** or **cerium** to low-sulfur melt just before pouring | $415\text{ to }825\text{ MPa}$; $2\text{ to }18\%$ elong. | Crankshafts, heavy gears, pressure pipes, pump housings, automotive steering knuckles |
| **White Cast Iron** | **No free graphite**; hard cementite ($\text{Fe}_3\text{C}$) + pearlite | Low silicon ($< 1.0\%\text{ Si}$) and/or rapid chill cooling | Very hard ($400\text{ to }600\text{ HB}$), extremely brittle, virtually unmachinable | Slurry pump liners, crusher jaws, grinding balls, rolling-mill rolls |
| **Malleable Cast Iron** | Irregular **temper-carbon rosettes** | Cast as **white iron** first, then long graphitizing anneal ($800\text{ to }950^\circ\text{C}$ for $24\text{ to }50\text{ h}$) | $345\text{ to }725\text{ MPa}$; $2\text{ to }18\%$ elong. | Pipe fittings, transmission yokes, heavy-duty flanges, hardware |
| **Compacted Graphite Iron (CGI)** | Short, stubby, rounded **vermicular worms** | Controlled Mg/Ti inoculation intermediate between gray and ductile | $300\text{ to }500\text{ MPa}$; $1\text{ to }5\%$ elong. | High-output diesel engine blocks, exhaust manifolds, heavy brake discs |

> [!tip] Quick fact
> Know the two ASTM cast-iron grade codes on sight:
> - **ASTM A48 (Gray Iron):** Single number = minimum tensile strength in **ksi** (`Class 30` $\ge 30\text{ ksi} \approx 207\text{ MPa}$).
> - **ASTM A536 (Ductile Iron):** Three-number code **`UTS-YS-Elong`** in ksi, ksi, and % (`65-45-12` = $65\text{ ksi}$ min UTS, $45\text{ ksi}$ min yield strength, $12\%$ min elongation).

![[mse-alloys-04-cast-iron-silicon-cooling-map.webp|540]]
*Figure 4. Composition map relating carbon and silicon contents to white, mottled, and gray/ductile iron regimes at medium cooling rates (left), paired with schematic microstructures of the five commercial cast iron families (right).*

> [!example] Worked Example 3: Cast Iron Carbon Equivalent and Bed Weight
> **Problem:**
> (a) A foundry melts two cast iron batches: Melt A ($3.30\%\text{ C}, 2.10\%\text{ Si}, 0.15\%\text{ P}$) and Melt B ($3.60\%\text{ C}, 2.40\%\text{ Si}, 0.06\%\text{ P}$). Compute $\text{CE}_{\text{cast}}$ for both melts, classify each as hypoeutectic or hypereutectic, and determine the shifted eutectic carbon percentage for Melt A.
> (b) A solid ASTM Class 30 gray cast iron machine bed measures $1.50\text{ m} \times 0.60\text{ m} \times 0.12\text{ m}$. Using $\rho = 7200\text{ kg/m}^3$, calculate its mass (kg) and weight (kN).
>
> **Solution:**
> **(a) Cast Iron Carbon Equivalent:**
> $$\text{CE}_{\text{cast, A}} = 3.30 + \frac{2.10 + 0.15}{3} = 3.30 + 0.750 = 4.050\% < 4.30\% \quad (\text{hypoeutectic})$$
> $$C_{\text{eut, A}} = 4.30 - \frac{2.10 + 0.15}{3} = 4.30 - 0.750 = 3.550\text{ wt\% C}$$
> $$\text{CE}_{\text{cast, B}} = 3.60 + \frac{2.40 + 0.06}{3} = 3.60 + 0.820 = 4.420\% > 4.30\% \quad (\text{hypereutectic})$$
>
> **(b) Machine Bed Mass and Weight:**
> $$V = 1.50 \times 0.60 \times 0.12 = 0.1080\text{ m}^3$$
> $$m = \rho V = 7200\text{ kg/m}^3 \times 0.1080\text{ m}^3 = 777.6\text{ kg}$$
> $$W = m g = 777.6\text{ kg} \times 9.81\text{ m/s}^2 = 7628\text{ N} = 7.63\text{ kN}$$
> *(Note that gray cast iron has lower density, $7100\text{ to }7300\text{ kg/m}^3$, than steel at $7850\text{ kg/m}^3$ because low-density graphite flakes occupy roughly $10\%$ of its volume.)*
>
> > [!success] Answer
> > (a) Melt A: $\text{CE}_{\text{cast}} = 4.05\%$ (hypoeutectic; shifted eutectic at $3.55\%\text{ C}$). Melt B: $\text{CE}_{\text{cast}} = 4.42\%$ (hypereutectic).
> > (b) $m = 777.6\text{ kg}$, $W = 7.63\text{ kN}$.

---

## 5. Tool steels and high-speed steels

When a lathe tool cuts steel at high surface speed, friction at the chip-tool interface drives the cutting edge above $500^\circ\text{C}$, where the tip glows dull red. A quenched plain-carbon tool steel (such as W1 or AISI 1095) starts at $65\text{ HRC}$, yet its iron carbide ($\text{Fe}_3\text{C}$) coarsens rapidly above $200^\circ\text{C}$, dropping hardness below $40\text{ HRC}$ and ruining the cutting edge in seconds.

**High-speed steels (HSS)** solve this failure through **secondary hardening** (Askeland, 7th ed., Ch. 13, pp. 506-508; ASM Handbook Vol. 1). Heavy additions of tungsten, molybdenum, chromium, and vanadium remain dissolved in martensite after quenching from a high austenitizing temperature ($1200\text{ to }1280^\circ\text{C}$). When tempered near $540\text{ to }560^\circ\text{C}$ (typically two or three tempering cycles to convert retained austenite), fine coherent alloy carbides ($\text{M}_2\text{C}$ and $\text{MC}$) precipitate inside the martensite matrix and raise hardness back up to $64\text{ to }66\text{ HRC}$. Because those alloy carbides require slow substitutional diffusion of heavy tungsten, molybdenum, and vanadium atoms to coarsen, HSS retains cutting-edge **red hardness (hot hardness)** up to roughly **$590^\circ\text{C}$ ($1100^\circ\text{F}$)**.

> [!info] AISI Tool Steel Classification Letters
> - **`W` (Water-hardening):** Plain high-carbon ($0.6\text{ to }1.4\%\text{ C}$); shallow hardening, cheapest, loses hardness above $200^\circ\text{C}$ (files, chisels, short-run punches).
> - **`S` (Shock-resisting):** Medium carbon ($\sim 0.50\%\text{ C}$) with Si, Cr, Mo, or W; maximum impact toughness (pneumatic chisels, rivet sets, shear blades).
> - **`O` (Oil-hardening, cold-work):** Medium alloy (Mn, Cr, W); low quench distortion compared to W-series (taps, gauges, cold-work dies; `O1`).
> - **`A` (Air-hardening, medium-alloy cold-work):** $\sim 5\%\text{ Cr}, 1\%\text{ Mo}$; minimal distortion in complex dies (`A2`).
> - **`D` (High-carbon, high-chromium cold-work):** $\sim 1.5\text{ to }2.2\%\text{ C}, 12\%\text{ Cr}$; extreme abrasive wear resistance for long-run stamping and lamination dies (`D2`).
> - **`H` (Hot-work):** Lower carbon ($0.35\text{ to }0.50\%\text{ C}$) with Cr (`H11`–`H13`), W (`H21`), or Mo (`H42`); resists thermal fatigue cracking in die-casting and forging dies (`H13`).
> - **`T` (Tungsten high-speed steel):** Classic **`T1` ("18-4-1" HSS)** contains $18\%\text{ W}, 4\%\text{ Cr}, 1\%\text{ V}$ (plus $\sim 0.75\%\text{ C}$).
> - **`M` (Molybdenum high-speed steel):** Modern workhorse **`M2` ("6-5-4-2" HSS)** contains $6\%\text{ W}, 5\%\text{ Mo}, 4\%\text{ Cr}, 2\%\text{ V}$ ($\sim 0.85\%\text{ C}$). Cobalt-bearing **`M42`** ($8\%\text{ Co}$) boosts red hardness further for cutting superalloys.
> - **`P` (Mold steels), `L` (Low-alloy special purpose), `F` (Carbon-tungsten finishing).**

Because molybdenum has roughly half the atomic mass of tungsten ($95.95$ vs. $183.84\text{ g/mol}$), $1\text{ wt\% Mo}$ delivers roughly the same carbide volume fraction as $2\text{ wt\% W}$. Tool metallurgists compare HSS grades using the **Tungsten Equivalent ($\text{W}_{\text{eq}}$)**:

$$\text{W}_{\text{eq}} = \%\text{W} + 2\,\%\text{Mo}$$

Beyond HSS, two non-steel cutting-tool families push red hardness even higher: **cast cobalt alloys (Stellite)**, which contain Co-Cr-W with zero iron and need no heat treatment, retain hardness to roughly $800^\circ\text{C}$; **cemented carbides (WC-Co)**, powder-metallurgy composites of tungsten carbide particles bonded in a cobalt matrix, cut smoothly above $900\text{ to }1000^\circ\text{C}$.

> [!tip] Quick fact
> **18-4-1 high-speed steel (AISI T1)** is one of the most frequent board-exam memory items: **$18\%\text{ W}$, $4\%\text{ Cr}$, $1\%\text{ V}$** (with $\sim 0.70\text{ to }0.75\%\text{ C}$). Molybdenum HSS (`M2`) replaced `T1` in most shops because Mo gives twice the carbide effect per unit weight at lower cost and higher toughness.

![[mse-alloys-05-tool-steel-red-hardness-secondary-hardening.webp|540]]
*Figure 5. Tempering curves contrasting monotonic softening in plain-carbon tool steel against the 540–560 °C secondary hardening peak in HSS (left), and hot (red) hardness versus cutting-edge temperature across carbon tool steel, HSS, Stellite, and cemented carbide (right).*

> [!example] Worked Example 4: HSS Tungsten Equivalent and Tool-Steel Selection
> **Problem:**
> (a) Calculate the tungsten equivalent ($\text{W}_{\text{eq}}$) of `T1` ($18.0\%\text{ W}, 0\%\text{ Mo}$), `M2` ($6.0\%\text{ W}, 5.0\%\text{ Mo}$), and `M42` ($1.5\%\text{ W}, 9.5\%\text{ Mo}, 8.0\%\text{ Co}$).
> (b) Recommend the appropriate AISI tool-steel letter class for: (i) an aluminum die-casting mold exposed to repeated molten-metal thermal shock, (ii) a pneumatic jackhammer chisel, and (iii) an intricate cold-stamping die requiring minimum quench distortion and maximum abrasive wear life.
>
> **Solution:**
> **(a) Tungsten Equivalent ($\text{W}_{\text{eq}} = \%\text{W} + 2\,\%\text{Mo}$):**
> $$\text{W}_{\text{eq}}(\text{T1}) = 18.0 + 2(0) = 18.0\%$$
> $$\text{W}_{\text{eq}}(\text{M2}) = 6.0 + 2(5.0) = 16.0\%$$
> $$\text{W}_{\text{eq}}(\text{M42}) = 1.5 + 2(9.5) = 20.5\% \quad (\text{plus }8\%\text{ Co solid-solution red-hardness boost})$$
>
> **(b) Tool-Steel Class Selection:**
> - (i) **Hot-work (`H` series, specifically `H13`):** Low carbon ($0.40\%$) with Cr-Mo-V resists thermal-fatigue cracking ("heat checking") under cyclic molten-aluminum contact.
> - (ii) **Shock-resisting (`S` series, such as `S7`):** Medium carbon ($\sim 0.50\%$) avoids brittle carbide networks under heavy impact blows.
> - (iii) **High-carbon, high-chromium cold-work (`D` series, such as `D2`):** Air-hardening keeps distortion low while massive $\text{M}_7\text{C}_3$ chromium carbides deliver extreme cold-stamping wear resistance.
>
> > [!success] Answer
> > (a) $\text{W}_{\text{eq}} = 18.0\%$ (`T1`), $16.0\%$ (`M2`), and $20.5\%$ (`M42`).
> > (b) (i) `H` series (`H13`), (ii) `S` series (`S7`), (iii) `D` series (`D2`).

---

## 6. Stainless steels and the Schaeffler map

Stainless steels resist rust because dissolved chromium reacts with oxygen before iron can, forming a self-healing, invisible, adherent **chromium oxide ($\text{Cr}_2\text{O}_3$)** passive film only a few nanometers thick (Callister, 10th ed., Ch. 11, pp. 409-411; ASTM A240). Under modern ASTM and ISO standards, a steel qualifies as stainless at a minimum of **$10.5\text{ wt\% Cr}$** (older handbooks and board questions frequently quote $11\text{ to }12\text{ wt\% Cr}$).[^3]

Because chromium is a strong ferrite stabilizer, adding $12\text{ to }25\text{ wt\% Cr}$ alone produces a BCC ferritic alloy unless nickel (or manganese/nitrogen) is added to stabilize FCC austenite down to room temperature. That balance splits stainless steels into **five families**:

| Family | Typical Grades | Crystal Structure | Magnetic? | Heat-Treatable (Quench)? | Key Characteristics & Uses |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Austenitic (300 / 200 series)** | `304` (18-8), `304L`, `316` (+2–3% Mo), `316L`, `321`, `347` | FCC ($\gamma$) | **No** (annealed; weakly after cold work) | **No** (work-hardened only) | Best corrosion resistance, cryogenic toughness, weldability; chemical tanks, food plants, marine (`316`) |
| **Ferritic (400 series)** | `409`, `430` (17% Cr), `446` | BCC ($\alpha$) | **Yes** | **No** | Lower cost (no Ni), resists chloride stress-corrosion cracking; automotive exhausts (`409`), kitchen trim (`430`) |
| **Martensitic (400 series)** | `410` (12% Cr), `420`, `440C` (1.0% C) | BCT martensite | **Yes** | **Yes** (quench & temper) | Highest hardness and strength among standard grades, lower corrosion resistance; cutlery, surgical blades, turbine blades, valve stems |
| **Duplex** | `2205` (22% Cr, 5% Ni, 3% Mo) | $\sim 50\%$ BCC $\alpha$ + $50\%$ FCC $\gamma$ | **Yes** | **No** | Nearly $2\times$ yield strength of `304`/`316`, strong pitting and chloride-SCC resistance; offshore oil/gas piping, desalination |
| **Precipitation-Hardening (PH)** | `17-4 PH` (`630`), `17-7 PH` | Martensitic or semi-austenitic + precipitates | **Yes** | **Yes** (aging) | High strength ($> 1000\text{ MPa}$) with minimal distortion and good corrosion resistance; aerospace shafts, valve actuators |

### Weld decay and the Schaeffler diagram

When an unstabilized austenitic stainless steel like `304` is held between **$450^\circ\text{C}$ and $850^\circ\text{C}$** (as happens in the weld heat-affected zone), carbon diffuses to grain boundaries and precipitates chromium carbide ($\text{Cr}_{23}\text{C}_6$). This strips chromium below $10.5\text{ wt\%}$ right next to the grain boundaries, leaving narrow paths vulnerable to rapid **intergranular corrosion ("weld decay")**. Engineers prevent sensitization in three ways:
1. Lower carbon below $0.03\text{ wt\%}$ (**`L` grades**: `304L`, `316L`).
2. Add titanium (`321`) or niobium (`347`), which tie up carbon as harmless $\text{TiC}$ or $\text{NbC}$ before $\text{Cr}_{23}\text{C}_6$ can form.
3. Solution-anneal above $1050^\circ\text{C}$ and water-quench to redissolve carbides.

To predict whether a stainless composition or weld deposit solidifies as austenite, ferrite, martensite, or duplex, metallurgists compute the **Schaeffler equivalents**:

$$\text{Cr}_{\text{eq}} = \%\text{Cr} + \%\text{Mo} + 1.5\,\%\text{Si} + 0.5\,\%\text{Nb}$$

$$\text{Ni}_{\text{eq}} = \%\text{Ni} + 30\,\%\text{C} + 0.5\,\%\text{Mn}$$

> [!tip] Quick fact
> Adding **$2\text{ to }3\text{ wt\% Mo}$** turns `AISI 304` into **`AISI 316`**, substantially improving resistance to **chloride pitting and crevice corrosion** in seawater and coastal atmospheres.

![[mse-alloys-06-schaeffler-stainless-map.webp|540]]
*Figure 6. Schaeffler constitution diagram mapping chromium equivalent against nickel equivalent across the austenite, martensite, ferrite, and duplex stainless fields, plotting four reference stainless grades (AISI 304, 410, 430, and Duplex 2205).*

> [!example] Worked Example 5: Predicting Stainless Steel Microstructure via Schaeffler Equivalents
> **Problem:** Calculate $\text{Cr}_{\text{eq}}$ and $\text{Ni}_{\text{eq}}$ and identify the stainless steel family for:
> (a) `AISI 304` ($18.5\%\text{ Cr}, 0.5\%\text{ Si}, 9.0\%\text{ Ni}, 0.06\%\text{ C}, 1.5\%\text{ Mn}$),
> (b) `AISI 430` ($17.0\%\text{ Cr}, 0.5\%\text{ Si}, 0.3\%\text{ Ni}, 0.08\%\text{ C}, 0.6\%\text{ Mn}$), and
> (c) `Duplex 2205` ($22.0\%\text{ Cr}, 3.0\%\text{ Mo}, 0.5\%\text{ Si}, 5.5\%\text{ Ni}, 0.025\%\text{ C}, 1.5\%\text{ Mn}$).
>
> **Solution:**
> **(a) `AISI 304`:**
> $$\text{Cr}_{\text{eq}} = 18.5 + 0 + 1.5(0.5) + 0 = 19.25\%$$
> $$\text{Ni}_{\text{eq}} = 9.0 + 30(0.06) + 0.5(1.5) = 9.0 + 1.80 + 0.75 = 11.55\%$$
> Plotting $(19.25, 11.55)$ on Figure 6 places `AISI 304` inside the **Austenitic (A)** region (FCC, non-magnetic, non-hardenable by quenching).
>
> **(b) `AISI 430`:**
> $$\text{Cr}_{\text{eq}} = 17.0 + 0 + 1.5(0.5) + 0 = 17.75\%$$
> $$\text{Ni}_{\text{eq}} = 0.3 + 30(0.08) + 0.5(0.6) = 0.3 + 2.40 + 0.30 = 3.00\%$$
> Plotting $(17.75, 3.00)$ lands right on the ferritic weld border ($\text{F} / \text{M+F}$): annealed wrought `430` is **Ferritic (BCC, magnetic)**, while rapid weld cooling can form traces of brittle grain-boundary martensite unless post-weld annealed.
>
> **(c) `Duplex 2205`:**
> $$\text{Cr}_{\text{eq}} = 22.0 + 3.0 + 1.5(0.5) + 0 = 25.75\%$$
> $$\text{Ni}_{\text{eq}} = 5.5 + 30(0.025) + 0.5(1.5) = 5.5 + 0.75 + 0.75 = 7.00\%$$
> Plotting $(25.75, 7.00)$ lands inside the **Duplex (A + F)** field (balanced austenite-ferrite microstructure).
>
> > [!success] Answer
> > (a) `304`: $\text{Cr}_{\text{eq}} = 19.25\%$, $\text{Ni}_{\text{eq}} = 11.55\%$ (Austenitic).
> > (b) `430`: $\text{Cr}_{\text{eq}} = 17.75\%$, $\text{Ni}_{\text{eq}} = 3.00\%$ (Ferritic in annealed wrought form; F/M+F border in rapid welds).
> > (c) `2205`: $\text{Cr}_{\text{eq}} = 25.75\%$, $\text{Ni}_{\text{eq}} = 7.00\%$ (Duplex A + F).

---

## 7. Non-ferrous alloys

Steels dominate general machine design because iron is cheap, stiff ($E \approx 205\text{ GPa}$), and heat-treatable. Engineers switch to non-ferrous alloys whenever steel hits a physical ceiling: excessive weight, poor electrical or thermal conductivity, corrosion in seawater or chemicals, non-sparking safety requirements, or high-temperature oxidation above $600^\circ\text{C}$ (Callister, 10th ed., Ch. 11, pp. 420-430).

### Copper alloys

Copper (FCC, $\rho = 8940\text{ kg/m}^3$) offers electrical and thermal conductivity second only to silver, paired with easy formability and natural marine biofouling resistance.
- **Brass ($\text{Cu}-\text{Zn}$):** Zinc dissolves in FCC $\alpha$-copper up to $\sim 35\text{ wt\%}$ (**alpha brass**, ductile for cold drawing; **Cartridge brass** is $70\%\text{ Cu} - 30\%\text{ Zn}$). At $35\text{ to }45\text{ wt\% Zn}$, BCC $\beta$-phase appears (**alpha-beta brass**, hot-workable; **Muntz metal** is $60\%\text{ Cu} - 40\%\text{ Zn}$). Adding $\sim 1\%\text{ Sn}$ yields **Admiralty brass** ($71\text{Cu}-28\text{Zn}-1\text{Sn}$, condenser tubes) or **Naval brass** ($60\text{Cu}-39\text{Zn}-1\text{Sn}$, marine shafts).
- **Bronze ($\text{Cu}-\text{Sn}$ and non-zinc copper alloys):** Classic **tin bronze** ($\text{Cu}-\text{Sn}$) and **phosphor bronze** ($\text{Cu}-\text{Sn}-\text{P}$) provide low-friction wear resistance for worm gears and bushings. Specialty bronzes replace tin with aluminum (**aluminum bronze**, marine propellers), silicon (**silicon bronze**, corrosion-resistant fasteners), or beryllium (**beryllium copper**, precipitation-hardenable to steel-like strength for non-sparking tools and springs).

> [!tip] Quick fact
> Watch out for three historical naming traps in copper alloys:[^4]
> 1. **Commercial bronze** ($90\%\text{ Cu} - 10\%\text{ Zn}$) is a zinc **brass** by chemistry.
> 2. **Manganese bronze** ($\sim 58.5\%\text{ Cu} - 39\%\text{ Zn}$ with small Fe, Sn, Mn) is a **high-tensile brass**.
> 3. **German silver (nickel silver)** ($\sim 60\%\text{ Cu} - 20\%\text{ Ni} - 20\%\text{ Zn}$) contains **zero silver**.

### Aluminum alloys and temper codes

Aluminum (FCC, $\rho = 2700\text{ kg/m}^3$, roughly one-third the density of steel; $E \approx 70\text{ GPa}$) forms a protective $\text{Al}_2\text{O}_3$ film and dominates aircraft, transport, and heat-exchanger structures. The Aluminum Association (AA) classifies wrought alloys by a **four-digit code**:

| AA Series | Major Alloying Element | Heat-Treatable? | Benchmark Grades & Uses |
| :--- | :--- | :--- | :--- |
| **1xxx** | Pure Al ($\ge 99.0\%$) | No | `1100` (electrical busbars, foil, chemical tanks) |
| **2xxx** | Copper ($\text{Cu}$) | **Yes** | `2024-T3` ("Duralumin" lineage; aircraft fuselage skins, rivets) |
| **3xxx** | Manganese ($\text{Mn}$) | No | `3003` (beverage cans, cooking utensils, ductwork) |
| **4xxx** | Silicon ($\text{Si}$) | No (except with Mg/Cu) | `4043` (welding filler wire, brazing sheet) |
| **5xxx** | Magnesium ($\text{Mg}$) | No | `5052`, `5083` (marine hulls, welded pressure vessels) |
| **6xxx** | Magnesium + Silicon ($\text{Mg}_2\text{Si}$) | **Yes** | `6061-T6` (structural extrusions, bicycle frames, CNC parts) |
| **7xxx** | Zinc ($\text{Zn}$, + Mg/Cu) | **Yes** | `7075-T6` (highest-strength commercial Al; aircraft spars, gears) |

Temper suffixes tell you how the alloy reached its strength: **`O`** = annealed, **`F`** = as-fabricated, **`H`** = strain-hardened (non-heat-treatable `1xxx`, `3xxx`, `5xxx`), and **`T`** = thermally precipitation-hardened (**`T4`** = solution-treated and naturally aged; **`T6`** = solution-treated and artificially aged to peak strength).

### Magnesium, titanium, nickel, and bearing alloys

- **Magnesium alloys ($\rho \approx 1740\text{ to }1810\text{ kg/m}^3$, HCP):** The **lightest commercial structural metal** (note: lithium at $530\text{ kg/m}^3$ is the lightest elemental metal overall, but is too reactive for structural use).[^5] Examples include `AZ91D` die-cast housings and `AZ31B` sheet (`A` = Al, `Z` = Zn). Limited cold formability (HCP slip systems) and low elastic modulus ($E \approx 45\text{ GPa}$).
- **Titanium alloys ($\rho \approx 4430\text{ kg/m}^3$, $E \approx 114\text{ GPa}$):** High **specific strength** ($\sigma_y / \rho$) and corrosion resistance via passive $\text{TiO}_2$ up to $\sim 550^\circ\text{C}$. The flagship alloy **`Ti-6Al-4V`** ($\alpha + \beta$ two-phase) accounts for over half of all titanium production (jet-engine compressor blades, airframe forgings, biomedical implants).
- **Nickel alloys and superalloys ($\rho \approx 8200\text{ to }8900\text{ kg/m}^3$, FCC):** **Monel** ($\sim 67\%\text{ Ni} - 30\%\text{ Cu}$) excels in seawater and hydrofluoric acid; **Inconel** ($\text{Ni}-\text{Cr}-\text{Fe}$, such as `Inconel 718`) and **Hastelloy** ($\text{Ni}-\text{Mo}-\text{Cr}$) retain creep strength and oxidation resistance above $700\text{ to }1000^\circ\text{C}$ in gas-turbine hot sections; **Nichrome** ($\sim 80\%\text{ Ni} - 20\%\text{ Cr}$) serves as electrical heating elements.
- **Bearing and low-melting alloys:** **Babbitt metal** (tin-base or lead-base with antimony and copper) embeds hard $\text{SbSn}$ cuboids in a soft matrix to conform to journal shafts and trap dirt particles without scoring the steel journal. **Zamak** ($\text{Zn}-\text{Al}-\text{Mg}-\text{Cu}$) enables precision die castings, while **Pb-Sn** (or lead-free $\text{Sn}-\text{Ag}-\text{Cu}$) provides electrical solders.

### Specific strength and lightweight selection

When designing a tension member of length $L$ carrying load $F$ with safety factor $\text{FS}$, the required cross-sectional area is $A = \frac{F \cdot \text{FS}}{\sigma_y}$, so the rod mass is:

$$m = \rho A L = (F \cdot \text{FS} \cdot L) \left(\frac{\rho}{\sigma_y}\right)$$

Minimizing mass under a yield-strength constraint means **maximizing specific yield strength ($\sigma_y / \rho$)**. Minimizing mass under an axial-deflection constraint ($\delta = \frac{FL}{AE}$) means **maximizing specific stiffness ($E / \rho$)**. Steel, aluminum, magnesium, and titanium all cluster tightly around $E / \rho \approx 25\text{ to }26\text{ MN}\cdot\text{m/kg}$: switching from steel to aluminum saves substantial weight in strength-limited parts (or bending-stiffness-limited beams where thickness can grow), yet saves almost no weight in pure axial-stiffness-limited tie rods.

![[mse-alloys-07-nonferrous-specific-strength-comparison.webp|540]]
*Figure 7. Specific yield strength across seven engineering alloys (left) and the resulting equal-load tension-rod mass for four structural candidates (right).*

> [!example] Worked Example 6: Specific Strength and Equal-Load Tension-Rod Mass
> **Problem:** A $1.80\text{ m}$ long tension tie rod must carry a steady axial load $F = 120\text{ kN}$ with a safety factor $\text{FS} = 2.0$ against yielding. Compare four candidate alloys:
> - `AISI 4140 Q&T`: $\sigma_y = 655\text{ MPa}$, $\rho = 7850\text{ kg/m}^3$, $E = 205\text{ GPa}$
> - `Al 7075-T6`: $\sigma_y = 503\text{ MPa}$, $\rho = 2810\text{ kg/m}^3$, $E = 71.7\text{ GPa}$
> - `Mg AZ91D`: $\sigma_y = 160\text{ MPa}$, $\rho = 1810\text{ kg/m}^3$, $E = 45.0\text{ GPa}$
> - `Ti-6Al-4V`: $\sigma_y = 880\text{ MPa}$, $\rho = 4430\text{ kg/m}^3$, $E = 114\text{ GPa}$
>
> Compute $\sigma_y/\rho$, $E/\rho$, required cross-sectional area $A$, and rod mass $m$ for each candidate.
>
> **Solution:**
> Design load is $F_{\text{des}} = F \cdot \text{FS} = 120 \times 2.0 = 240\text{ kN} = 2.40 \times 10^5\text{ N}$. For each alloy, $A = F_{\text{des}}/\sigma_y$ and $m = \rho A L$:
>
> 1. **`AISI 4140 Q&T`:**
>    $$\frac{\sigma_y}{\rho} = \frac{655 \times 10^6}{7850} = 83.4\text{ kN}\cdot\text{m/kg}, \quad \frac{E}{\rho} = \frac{205 \times 10^9}{7850} = 26.11\text{ MN}\cdot\text{m/kg}$$
>    $$A = \frac{2.40 \times 10^5}{655 \times 10^6} = 366.4\text{ mm}^2, \quad m = 7850(366.4 \times 10^{-6})(1.80) = 5.18\text{ kg}$$
> 2. **`Al 7075-T6`:**
>    $$\frac{\sigma_y}{\rho} = \frac{503 \times 10^6}{2810} = 179.0\text{ kN}\cdot\text{m/kg}, \quad \frac{E}{\rho} = \frac{71.7 \times 10^9}{2810} = 25.52\text{ MN}\cdot\text{m/kg}$$
>    $$A = \frac{2.40 \times 10^5}{503 \times 10^6} = 477.1\text{ mm}^2, \quad m = 2810(477.1 \times 10^{-6})(1.80) = 2.41\text{ kg}$$
> 3. **`Mg AZ91D`:**
>    $$\frac{\sigma_y}{\rho} = \frac{160 \times 10^6}{1810} = 88.4\text{ kN}\cdot\text{m/kg}, \quad \frac{E}{\rho} = \frac{45.0 \times 10^9}{1810} = 24.86\text{ MN}\cdot\text{m/kg}$$
>    $$A = \frac{2.40 \times 10^5}{160 \times 10^6} = 1500\text{ mm}^2, \quad m = 1810(1500 \times 10^{-6})(1.80) = 4.89\text{ kg}$$
> 4. **`Ti-6Al-4V`:**
>    $$\frac{\sigma_y}{\rho} = \frac{880 \times 10^6}{4430} = 198.6\text{ kN}\cdot\text{m/kg}, \quad \frac{E}{\rho} = \frac{114 \times 10^9}{4430} = 25.73\text{ MN}\cdot\text{m/kg}$$
>    $$A = \frac{2.40 \times 10^5}{880 \times 10^6} = 272.7\text{ mm}^2, \quad m = 4430(272.7 \times 10^{-6})(1.80) = 2.17\text{ kg}$$
>
> Notice that despite being the lowest-density alloy, `Mg AZ91D` yields a heavier rod ($4.89\text{ kg}$) than both `Al 7075-T6` ($2.41\text{ kg}$) and `Ti-6Al-4V` ($2.17\text{ kg}$) because its yield strength is low. Meanwhile, all four alloys have nearly identical $E/\rho$ ($24.9\text{ to }26.1\text{ MN}\cdot\text{m/kg}$).
>
> > [!success] Answer
> > Lightest rod: **`Ti-6Al-4V`** ($2.17\text{ kg}$, $\sigma_y/\rho = 198.6\text{ kN}\cdot\text{m/kg}$), closely followed by **`Al 7075-T6`** ($2.41\text{ kg}$, $179.0\text{ kN}\cdot\text{m/kg}$), then **`Mg AZ91D`** ($4.89\text{ kg}$, $88.4\text{ kN}\cdot\text{m/kg}$), and **`AISI 4140 Q&T`** ($5.18\text{ kg}$, $83.4\text{ kN}\cdot\text{m/kg}$).

---

## 8. Self-checks

> [!question]- Self-Check 1: AISI-SAE Decoding and Hardenability Suffix
> Decode `AISI 8620H` (alloy family, nominal carbon content, and suffix meaning) and state its UNS equivalent.
>
> > [!success]- Solution
> > - `86` = Nickel-chromium-molybdenum triple-alloy steel ($\sim 0.55\%\text{ Ni}, 0.50\%\text{ Cr}, 0.20\%\text{ Mo}$), widely used for carburized gears.
> > - `20` = $0.20\text{ wt\% C}$ nominal.
> > - `H` = Guaranteed Jominy hardenability band limits.
> > - UNS equivalent: **`UNS H86200`** (for the H-band grade; `UNS G86200` for standard `AISI 8620`).

> [!question]- Self-Check 2: IIW Carbon Equivalent Weldability Check
> A structural plate contains $0.22\%\text{ C}, 1.35\%\text{ Mn}, 0.15\%\text{ Cr}$, and $0.05\%\text{ V}$. Compute $\text{CE}_{\text{IIW}}$ and state whether preheating is advised for heavy welded sections.
>
> > [!success]- Solution
> > $$\text{CE}_{\text{IIW}} = 0.22 + \frac{1.35}{6} + \frac{0.15 + 0.05}{5} = 0.22 + 0.225 + 0.040 = 0.485\%$$
> > Since $\text{CE}_{\text{IIW}} > 0.45\%$, the plate has high HAZ martensite cracking risk; **preheat and low-hydrogen welding consumables** are required for heavy sections.

> [!question]- Self-Check 3: Cast Iron Carbon Equivalent and Classification
> A gray cast iron melt assays $3.10\%\text{ C}, 1.80\%\text{ Si}$, and $0.10\%\text{ P}$. Compute $\text{CE}_{\text{cast}}$ and classify the melt as hypoeutectic, eutectic, or hypereutectic.
>
> > [!success]- Solution
> > $$\text{CE}_{\text{cast}} = 3.10 + \frac{1.80 + 0.10}{3} = 3.10 + 0.633 = 3.733\%$$
> > Because $3.733\% < 4.30\%$, the melt is **hypoeutectic** (it solidifies primary austenite dendrites before the eutectic reaction, which yields higher tensile strength).

> [!question]- Self-Check 4: Ductile vs. Malleable Cast Iron Production
> Both ductile iron and malleable iron exhibit far higher ductility than gray cast iron. Explain the key processing difference that creates nodular graphite in ductile iron versus temper-carbon rosettes in malleable iron.
>
> > [!success]- Solution
> > - **Ductile (nodular / SG) iron** forms spherical graphite **directly during solidification** by inoculating a low-sulfur molten iron with trace **magnesium or cerium** just before pouring.
> > - **Malleable iron** is cast first as brittle **white cast iron** (all carbon locked in $\text{Fe}_3\text{C}$), then held at $800\text{ to }950^\circ\text{C}$ for $24\text{ to }50\text{ hours}$ in a solid-state graphitizing anneal that decomposes cementite into irregular temper-carbon rosettes.

> [!question]- Self-Check 5: High-Speed Steel Composition and Red Hardness
> Why does `AISI M2` high-speed steel ($6\%\text{ W}, 5\%\text{ Mo}, 4\%\text{ Cr}, 2\%\text{ V}$) maintain cutting hardness near $550^\circ\text{C}$, whereas `AISI W1` plain-carbon tool steel softens rapidly above $200^\circ\text{C}$?
>
> > [!success]- Solution
> > In `W1`, martensite decomposes into iron carbide ($\text{Fe}_3\text{C}$), which coarsens rapidly above $200^\circ\text{C}$ via fast interstitial carbon diffusion. In `M2`, tempering near $540\text{ to }560^\circ\text{C}$ precipitates fine **alloy carbides ($\text{M}_2\text{C}, \text{MC}$)** containing heavy W, Mo, and V atoms (**secondary hardening**). Substitutional diffusion of those heavy solute atoms stays sluggish even at dull red heat, so `M2` retains cutting hardness up to $\sim 590^\circ\text{C}$.

> [!question]- Self-Check 6: Stainless Steel Selection and Weld Decay
> A coastal chemical plant needs a welded storage tank exposed to warm chloride-bearing brine. Explain why `AISI 316L` is chosen over both `AISI 304` and `AISI 410`.
>
> > [!success]- Solution
> > - Over **`AISI 304`**: `316L` adds $2\text{ to }3\%\text{ Mo}$ to resist **chloride pitting**, and its low carbon ($\le 0.03\%\text{ C}$, the `L` suffix) prevents $\text{Cr}_{23}\text{C}_6$ precipitation (**sensitization / weld decay**) in the weld HAZ.
> > - Over **`AISI 410`**: `410` is a $12\%\text{ Cr}$ martensitic grade with much lower corrosion resistance and poor weldability due to brittle HAZ martensite.

> [!question]- Self-Check 7: Weight Percent to Atomic Percent in Muntz Metal
> Muntz metal brass contains $60.0\text{ wt\% Cu}$ and $40.0\text{ wt\% Zn}$. Given atomic weights $A_{\text{Cu}} = 63.55\text{ g/mol}$ and $A_{\text{Zn}} = 65.38\text{ g/mol}$, compute the atomic percent of zinc.
>
> > [!success]- Solution
> > Take a $100\text{ g}$ basis:
> > $$n_{\text{Cu}} = \frac{60.0}{63.55} = 0.9441\text{ mol}, \qquad n_{\text{Zn}} = \frac{40.0}{65.38} = 0.6118\text{ mol}$$
> > $$\text{at\% Zn} = \frac{0.6118}{0.9441 + 0.6118} \times 100\% = 39.32\text{ at\% Zn}$$

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Instant AISI-SAE / UNS Steel Decoding
- **Spot it:** Four- or five-digit steel code (`1045`, `4140H`, `52100`, `UNS G43400`).
- **3-Minute Steps:**
  1. Strip any UNS prefix (`G` = carbon/alloy, `H` = H-band) and trailing zero.
  2. Read the first two digits for alloy family (`10` plain C, `11/12` free-machining, `13` Mn, `23` Ni, `41` Cr-Mo, `43` Ni-Cr-Mo, `52` Cr bearing, `61` Cr-V, `86` Ni-Cr-Mo, `92` Si-Mn).
  3. Divide the last two digits (or last three in five-digit codes like `52100`) by $100$ for nominal wt% C.
- **Traps & conventions:** `11xx` is resulfurized carbon steel (whereas `13xx` is manganese steel); `52100` is $1.00\%\text{ C}$ rather than $0.10\%\text{ C}$.
- **Sanity check:** Structural and shaft steels sit in $0.15\text{ to }0.50\%\text{ C}$; springs and bearings sit in $0.55\text{ to }1.05\%\text{ C}$.

### Pattern 2: Alloying Element Effect and Impurity Matching
- **Spot it:** Questions asking which element raises toughness, prevents hot shortness, prevents temper embrittlement, or stabilizes austenite.
- **3-Minute Steps:**
  1. Separate **austenite stabilizers** ($\text{Ni}, \text{Mn}$ lower $A_1$) from **ferrite stabilizers** ($\text{Cr}, \text{Mo}, \text{W}, \text{V}, \text{Si}, \text{Ti}$ raise $A_1$).
  2. Match signature jobs: Mn cures S hot shortness ($\text{MnS}$); P causes cold shortness; Mo suppresses temper embrittlement and chloride pitting; Ni lowers DBTT; V refines grain size; Si boosts spring elastic limit and cast-iron graphitization.
- **Traps & conventions:** Every common alloying element lowers eutectoid carbon below $0.76\%\text{ C}$, even ferrite stabilizers.
- **Sanity check:** Does the element form a strong carbide ($\text{Cr}, \text{Mo}, \text{W}, \text{V}, \text{Ti}$) or stay in solid solution ($\text{Ni}, \text{Si}$)?

### Pattern 3: Cast Iron Family and Carbon Equivalent
- **Spot it:** Cast iron weight/CE calculation, graphite shape question, or ASTM `Class 30` / `65-45-12` code.
- **3-Minute Steps:**
  1. Compute $\text{CE}_{\text{cast}} = \%\text{C} + (\%\text{Si} + \%\text{P})/3$ and compare to $4.30\%$ (below = hypoeutectic, above = hypereutectic).
  2. Match graphite morphology to process: flakes = gray (damping, brittle); spheres = ductile/SG (Mg/Ce inoculation); rosettes = malleable (annealed white iron); cementite = white (low Si, rapid chill).
- **Traps & conventions:** Do not confuse $\text{CE}_{\text{cast}}$ (divides $\text{Si}+\text{P}$ by $3$, benchmark $4.30\%$) with $\text{CE}_{\text{IIW}}$ for steel welding (benchmark $0.35\text{ to }0.45\%$).
- **Sanity check:** Commercial cast irons fall in $2.5\text{ to }4.0\%\text{ C}$ with $\rho \approx 7100\text{ to }7300\text{ kg/m}^3$ (lighter than steel at $7850\text{ kg/m}^3$).

### Pattern 4: Tool Steel & Stainless Steel Identification
- **Spot it:** `18-4-1`, `T1`/`M2`, red hardness, `304`/`316L`/`410`/`430`, magnetism, or sensitization.
- **3-Minute Steps:**
  1. Tool steels: `W` water, `S` shock, `O` oil, `A` air, `D` high-C/Cr wear, `H` hot-work, `T` tungsten HSS (`18-4-1`), `M` molybdenum HSS (`6-5-4-2`). Compute $\text{W}_{\text{eq}} = \%\text{W} + 2\,\%\text{Mo}$ if comparing HSS.
  2. Stainless steels: `300`-series = austenitic (non-magnetic, non-quench-hardenable, `L` = low C for welds, `316` = +Mo for chlorides); `430` = ferritic (magnetic, non-quench-hardenable); `410/420/440C` = martensitic (magnetic, quench-hardenable).
- **Traps & conventions:** "Non-magnetic stainless" applies only to annealed austenitic (`300`-series); ferritic, martensitic, and duplex grades are magnetic.
- **Sanity check:** Check chromium $\ge 10.5\%$ (or $11\text{ to }12\%$ in older texts) before calling any alloy stainless.

### Pattern 5: Non-Ferrous Designation and Lightweight Selection
- **Spot it:** AA `2024`/`6061`/`7075`, brass vs. bronze naming, lightest metal, or minimum-mass rod/beam selection.
- **3-Minute Steps:**
  1. Check copper naming traps (commercial bronze and manganese bronze are brasses; German silver has no silver).
  2. For AA aluminum: heat-treatable series are **`2xxx` (Cu), `6xxx` (Mg-Si), `7xxx` (Zn)** (`T` tempers); non-heat-treatable are `1xxx, 3xxx, 5xxx` (`H` tempers).
  3. For equal-load tension mass, rank by **$\sigma_y/\rho$** (highest $\sigma_y/\rho$ gives lowest mass); never pick solely by lowest density $\rho$.
- **Traps & conventions:** Switching steel grades (e.g., `1030` to `4340`) at fixed geometry leaves mass and elastic modulus unchanged.
- **Sanity check:** Units of $\sigma_y/\rho$: $\text{MPa}/(\text{kg/m}^3) \times 10^3 = \text{kN}\cdot\text{m/kg}$; `Ti-6Al-4V` ($\sim 200$) and `Al 7075-T6` ($\sim 180$) beat `AISI 4140` ($\sim 83$).

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
| :--- | :--- | :--- |
| **IIW Carbon Equivalent (Steel Weldability)** | $\text{CE}_{\text{IIW}} = \%\text{C} + \dfrac{\%\text{Mn}}{6} + \dfrac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \dfrac{\%\text{Ni} + \%\text{Cu}}{15}$ | $\le 0.35\%$ good; $0.35\text{--}0.45\%$ moderate; $> 0.45\%$ preheat/PWHT |
| **Brinell Hardness to Steel UTS** | $\text{UTS}\;(\text{MPa}) \approx 3.45 \times \text{HB}$, $\quad \text{UTS}\;(\text{ksi}) \approx 0.50 \times \text{HB}$ | Empirical for carbon and low-alloy steels ($\text{HB} \le 500$) |
| **Cast Iron Carbon Equivalent** | $\text{CE}_{\text{cast}} = \%\text{C} + \dfrac{\%\text{Si} + \%\text{P}}{3}$ | Compare to $4.30\%$ eutectic ($< 4.30\%$ hypoeutectic) |
| **Shifted Cast Iron Eutectic Carbon** | $C_{\text{eut}} = 4.30 - \dfrac{\%\text{Si} + \%\text{P}}{3}$ | $\text{wt\% C}$ |
| **HSS Tungsten Equivalent** | $\text{W}_{\text{eq}} = \%\text{W} + 2\,\%\text{Mo}$ | $\text{wt\%}$ equivalent tungsten |
| **Schaeffler Chromium Equivalent** | $\text{Cr}_{\text{eq}} = \%\text{Cr} + \%\text{Mo} + 1.5\,\%\text{Si} + 0.5\,\%\text{Nb}$ | $\text{wt\%}$ (x-axis of Schaeffler diagram) |
| **Schaeffler Nickel Equivalent** | $\text{Ni}_{\text{eq}} = \%\text{Ni} + 30\,\%\text{C} + 0.5\,\%\text{Mn}$ | $\text{wt\%}$ (y-axis of Schaeffler diagram) |
| **Specific Yield Strength / Specific Stiffness** | $\dfrac{\sigma_y}{\rho}$ and $\dfrac{E}{\rho}$ | $\text{kN}\cdot\text{m/kg}$ and $\text{MN}\cdot\text{m/kg}$ |
| **Equal-Load Tension Rod Mass** | $m = \rho A L = (F \cdot \text{FS} \cdot L)\left(\dfrac{\rho}{\sigma_y}\right)$ | $\text{kg}$ ($F$ in N, $L$ in m, $\sigma_y$ in Pa, $\rho$ in $\text{kg/m}^3$) |
| **Weight Percent to Atomic Percent (Binary)** | $\text{at\% B} = \dfrac{w_B / A_B}{w_A / A_A + w_B / A_B} \times 100\%$ | $w_i$ in wt%, $A_i$ in g/mol |

---

## Appendix B. Board traps

1. **Steel vs. cast iron carbon cutoff ($2.14\%$ vs. $2.0\%$):** Modern phase diagrams set the maximum carbon solubility in austenite at $2.14\text{ wt\% C}$, whereas older handbooks and PRC board keys frequently quote $2.0\text{ wt\% C}$ (or $1.7\%$ in very old texts), so pick $2.0\%$ whenever $2.14\%$ is absent from the choices.
2. **Minimum chromium for stainless steel ($10.5\%$ vs. $11\text{ to }12\%$):** ASTM/ISO define stainless steel at $\ge 10.5\text{ wt\% Cr}$, whereas older textbooks and board questions often list $11\%$ or $12\%\text{ Cr}$.
3. **All stainless steels are non-magnetic (FALSE):** Only annealed **austenitic (`300`-series)** stainless steels are non-magnetic. Ferritic (`430`), martensitic (`410`, `420`), and duplex (`2205`) stainless steels are ferromagnetic.
4. **Austenitic stainless steel (`304`, `316`) can be hardened by quenching (FALSE):** Because it stays FCC down to room temperature, it has no austenite-to-martensite transformation and can only be strengthened by **cold working**.
5. **Switching steel grades changes shaft weight or stiffness (FALSE):** `AISI 1030`, `4140`, and `4340` all have $\rho \approx 7850\text{ kg/m}^3$ and $E \approx 205\text{ GPa}$, so alloying and heat treatment alter yield strength and hardenability while leaving density and Young's modulus essentially constant.
6. **Hot shortness vs. cold shortness:** **Sulfur** causes **hot shortness** (cracking during hot rolling via low-melting $\text{FeS}$, neutralized by Mn); **phosphorus** causes **cold shortness** (brittleness at ambient temperature).
7. **Five-digit AISI codes (`52100`):** In five-digit bearing-steel codes, the last **three** digits give carbon in points ($1.00\text{ wt\% C}$).
8. **Mixing up $\text{CE}_{\text{IIW}}$ and $\text{CE}_{\text{cast}}$:** Steel weldability uses $\text{CE}_{\text{IIW}}$ (thresholds $0.35\%$ and $0.45\%$); cast iron solidification uses $\text{CE}_{\text{cast}} = \%\text{C} + (\%\text{Si} + \%\text{P})/3$ (threshold $4.30\%$).
9. **Ductile iron vs. malleable iron route:** Ductile (SG) iron is inoculated **in the ladle** with Mg or Ce; malleable iron is cast as **white iron** and graphitized by a long solid-state anneal.
10. **Gray iron compressive vs. tensile strength:** Gray cast iron is weak and brittle in tension because flakes open as cracks, yet its compressive strength is **$3\text{ to }4$ times** its tensile strength because flakes close under compression.
11. **`18-4-1` HSS (`T1`) order:** Always **$18\%\text{ W} - 4\%\text{ Cr} - 1\%\text{ V}$** (do not confuse with `18-8` stainless steel `304`, which has $18\%\text{ Cr}$ and $8\%\text{ Ni}$).
12. **Copper alloy naming traps:** **Commercial bronze** ($90\text{Cu}-10\text{Zn}$) and **manganese bronze** are brasses; **German/nickel silver** ($\text{Cu}-\text{Ni}-\text{Zn}$) contains zero silver.
13. **Lightest metal vs. lightest structural metal:** **Lithium** ($\rho = 0.53\text{ g/cm}^3$) is the lightest elemental metal; **magnesium** ($\rho = 1.74\text{ g/cm}^3$) is the lightest commercial structural metal; **aluminum** ($\rho = 2.70\text{ g/cm}^3$) is the most widely used lightweight structural metal.
14. **Lowest density equals lightest part (FALSE):** In strength-limited tension members, mass scales with $\rho/\sigma_y$. `Ti-6Al-4V` ($\rho = 4.43\text{ g/cm}^3$) produces a lighter tension rod than `Mg AZ91D` ($\rho = 1.81\text{ g/cm}^3$) because its yield strength is over five times higher.

---

## Appendix C. Source index

### Core textbooks and standards
- Callister, W. D., & Rethwisch, D. G. *Materials Science and Engineering: An Introduction* (10th ed.), Ch. 11, pp. 402-438 (Applications and Processing of Metal Alloys: ferrous alloys, AISI-SAE codes, cast irons, stainless steels, non-ferrous alloys).
- Askeland, D. R., & Wright, W. J. *The Science and Engineering of Materials* (7th ed.), Ch. 13-14, pp. 485-558 (Ferrous and Nonferrous Alloys, eutectoid shifts, cast iron solidification, tool steels).
- Budynas, R. G., & Nisbett, J. K. *Shigley's Mechanical Engineering Design* (11th ed.), Ch. 2, pp. 42-68 (Materials: AISI-SAE numbering, Brinell-to-UTS correlation, steel density and modulus invariance).
- ASM Handbook, Volume 1 (*Properties and Selection: Irons, Steels, and High-Performance Alloys*) & Volume 2 (*Properties and Selection: Nonferrous Alloys and Special-Purpose Materials*); ASTM A48, ASTM A240, ASTM A536, SAE J403, SAE J404, IIW Doc. IX-535-67.

### Vault coherence links
- Prerequisite: [[Phase Diagrams, Phase Transformations and Heat Treatment]]
- Companion overview: [[Engineering Materials and Corrosion]]
- Subject hub: [[Materials Science and Engineering Overview]]

### Figure manifest
- `Images/mse-alloys-01-ferrous-production-and-carbon-map.webp`: Primary ferrous smelting routes and commercial Fe-C carbon classification scale.
- `Images/mse-alloys-02-aisi-sae-decoding-and-properties.webp`: AISI-SAE / UNS code anatomy and annealed plain-carbon steel strength-ductility curves.
- `Images/mse-alloys-03-alloying-effects-eutectoid-shift.webp`: Alloying element shifts on eutectoid temperature $A_1$ and eutectoid carbon content.
- `Images/mse-alloys-04-cast-iron-silicon-cooling-map.webp`: Cast iron C-Si composition map and five schematic graphite/carbide morphologies.
- `Images/mse-alloys-05-tool-steel-red-hardness-secondary-hardening.webp`: HSS secondary hardening tempering curve and hot (red) hardness comparison across cutting-tool alloys.
- `Images/mse-alloys-06-schaeffler-stainless-map.webp`: Schaeffler constitution diagram with AISI 304, 410, 430, and Duplex 2205 plotted.
- `Images/mse-alloys-07-nonferrous-specific-strength-comparison.webp`: Specific yield strength across engineering alloys and equal-load tension-rod mass comparison.

[^1]: Modern phase diagrams (Callister, ASM) place maximum carbon solubility in austenite at **$2.14\text{ wt\% C}$**. Many older handbooks and Philippine PRC ME board questions use **$2.0\text{ wt\% C}$** (or occasionally $1.7\text{ wt\% C}$ from pre-1960 texts) as the dividing line between steel and cast iron.
[^2]: Plain-carbon steel cutoffs vary slightly across references: Callister uses $< 0.25\%$ (low), $0.25\text{ to }0.60\%$ (medium), and $0.60\text{ to }1.40\%$ (high), while many machine-design and board reviewers use $< 0.30\%$ (low), $0.30\text{ to }0.60\%$ (medium), and $> 0.60\%$ (high).
[^3]: ASTM A240 and EN 10088 define stainless steel at a minimum of **$10.5\text{ wt\% Cr}$**. Older textbooks (and many PRC board MCQs) cite **$11\text{ wt\% Cr}$** or **$12\text{ wt\% Cr}$**.
[^4]: Commercial bronze ($90\%\text{ Cu}, 10\%\text{ Zn}$) and architectural/manganese bronzes are brasses by chemistry despite the word "bronze" in their trade names; German silver (nickel silver, $\text{Cu}-\text{Ni}-\text{Zn}$) contains no elemental silver.
[^5]: In board questions asking for the "lightest metal," check the choices carefully: **lithium** ($0.53\text{ g/cm}^3$) is the lightest elemental metal, **magnesium** ($1.74\text{ g/cm}^3$) is the lightest commercial structural metal, and **aluminum** ($2.70\text{ g/cm}^3$) is sometimes keyed when magnesium and lithium are omitted.
