---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Workshop Theory and Practice
topic: "Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking"
subtopic:
  - Soldering, Brazing, and Capillary Bench Joining
  - Oxy-Acetylene Welding, Cutting, and Manual Arc Welding (SMAW)
  - Sheet-Metal Benchwork, Stakes, Edges, and Seams
  - Sheet-Metal Bending Mechanics and Flat-Pattern Calculations
  - Blacksmithing and Hand Forging
  - Patternmaking and Bench Foundry Practice
concepts:
  - capillary joining, joint clearance, and the 450 C vs 425 C soldering-brazing boundary
  - soft solders, fluxes, muriatic acid post-wash, sweating, wiping, and braze welding
  - oxy-acetylene cylinder safety, 15 psig acetylene limit, hose color/thread rules, and flame chemistry
  - oxy-fuel cutting kindling temperature, gas consumption, and lengthwise vs crosswise cut time
  - SMAW polarity (DCEP vs DCEN), AWS E-XX-Y-Z electrode coding, weld positions, and PSME weld defects
  - sheet vs plate thickness, MSG/USS vs B&S/AWG gauges, hand snips, punches, stakes, and folding bars
  - single/double hems, wired edges, grooved seams, Pittsburgh lock seams, double seams, and rivets
  - neutral-axis shift, K-factor, bend allowance, outside setback, bend deduction, and multi-bend flat blanks
  - smithy forge hearth, heating colors, forgeability, anvil anatomy, hammers, tongs, fullers, and swages
  - hand-forging upsetting, drawing out, swaging, punching, drifting, forge welding, and volume conservation
  - wood vs metal patterns, pattern types, woodworking tools, and pattern color coding
  - five pattern allowances (shrinkage, draft, machining, distortion, negative shake) and cast-steel shrinkage split
  - bench green-sand molding, cope/drag/cheek flasks, gating, risering, venting, and fettling
sources:
  - "Hajra Choudhury, Elements of Workshop Technology, Vol. 1, Ch. 5, 10, 14-17"
  - "Chapman, Workshop Technology, Part 1, Ch. 3, 5-7"
  - "Krar, Gill & Smid, Technology of Machine Tools, 8th ed., Sec. 1, 5"
  - "Oberg et al., Machinery's Handbook, 31st ed. (Sheet Gauges, Bend Allowance, Brazing)"
  - "Groover, Fundamentals of Modern Manufacturing, Ch. 11, 20, 30-31"
  - "Kalpakjian & Schmid, Manufacturing Engineering and Technology, Ch. 11, 16, 30, 32"
  - "Llovido, Machine Design Reviewer (Lecture), Sec. W / PSME Code 2008 Ch. 14 (pp. 100-103)"
  - "AERC Handouts, Day 25 (Machine Shop: Oxy-Acetylene Welding, pp. 5-6)"
status: unread
board-subject: MD
semester: 2nd Year - 2nd Semester
needs:
  - "[[Hand tools & bench work]]"
tags:
  - workshop-theory-and-practice
  - workshop-joining
  - sheet-metal
  - blacksmithing
  - patternmaking
  - reading-pack
---

# Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking

> [!abstract] Overview
> This pack expands the brief shop-craft survey at the end of [[Hand tools & bench work]] into a full workshop runway covering four manual trades tested in Machine Design, Materials and Shop Practice (MDSP): bench thermal joining (soldering, brazing, oxy-acetylene welding and cutting, and manual stick welding), sheet-metal benchwork and flat-pattern bending math, blacksmithing and hand forging, and wood patternmaking with bench green-sand foundry practice. Every section starts from the physical mechanism at the bench, states the board-tested rules and safety limits, and pairs the theory with worked calculations.

### How to read this pack

Work through the six sections in sequence. Sections 1 and 2 cover joining metals with heat, moving from non-melting capillary joints to fusion welding and thermal cutting. Sections 3 and 4 cover cold shaping of thin sheet stock, from manual stakes and mechanical seams to multi-bend flat-pattern geometry. Sections 5 and 6 shift to hot plastic shaping on the anvil and casting preparation in the pattern shop and bench foundry. Solve the folded self-checks in Section 7 before reviewing the Board-Exam Solving Guide and Appendices A through C.

### Assumed background

You should already know workshop PPE, fire classes, surface-plate layout, basic bench holding tools, and the introductory overview of sheet gauges, oxy-acetylene flames, and pattern allowances from [[Hand tools & bench work]]. This pack builds directly on those definitions and bridges forward to industrial presswork, advanced arc/beam welding, bulk metal forming, and solidification modeling in [[Sheet Metal Forming Processes]], [[Advanced Joining and Welding Processes]], [[Bulk Deformation and Metal Forming]], and [[Metal Casting Processes]].

## 1. Soldering, brazing, and capillary bench joining

Fusion welding melts the base plates so they solidify as one piece, which works well on thick structural steel but warps thin sheet, melts low-melting fittings, and creates brittle intermetallics when joining dissimilar metals such as copper to steel. Capillary joining solves that problem by keeping both base metals completely solid while drawing a lower-melting non-ferrous filler alloy into a tight gap between them. *(Hajra Choudhury Vol. 1, Ch. 17; Groover Ch. 31)*

### 1.1 Capillary mechanics, joint clearance, and the 450 °C / 425 °C threshold

Molten filler metal does not flow into a soldered or brazed joint by gravity alone; it is pulled in by **capillary attraction** between the liquid filler and the clean solid surfaces, even uphill against gravity. That upward pull grows stronger as the gap narrows, yet if the gap becomes too tight, flux cannot escape and the filler starves the center of the joint. For most bench brazing and soldering joints, shear strength peaks at a diametral or flat **joint clearance of $0.025\text{ to }0.20\text{ mm}$ ($0.001\text{ to }0.008\text{ in.}$)**. Beyond $0.25\text{ mm}$, capillary pull weakens and the thick cast filler layer drops toward the low bulk shear strength of the filler alloy itself. *(Groover Ch. 31; Kalpakjian & Schmid Ch. 32)*

> [!info] Soldering vs. brazing boundary
> **Soldering (soft soldering)** joins metals using a non-ferrous filler alloy whose liquidus temperature is **at or below $450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$)** under AWS A3.0 and ISO 857-2. **Brazing (hard soldering)** uses a non-ferrous filler alloy whose liquidus temperature is **above $450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$)** and below the solidus temperature of the base metals. In both processes, the base metals do not melt. Older US references and PSME Code 2008 Ch. 14 place this boundary at **$425\ ^\circ\text{C}$ ($800\ ^\circ\text{F}$)**.[^brazing-cutoff]
>
> *(Groover Ch. 31; Llovido Sec. W, pp. 100-101)*

Because filler alloys have much lower tensile strength than steel or copper, capillary joints are designed to load the filler in **shear** rather than pure tension. A butt joint offers only the cross-section of the sheet thickness $t$, whereas a **lap joint** with overlap length $L$ spreads the load across a large shear area $A_s = w L$ (for flat strips of width $w$) or $A_s = \pi D L$ (for cylindrical tube sleeves of outer diameter $D$). Standard shop practice sizes the overlap at **$L \ge 3t$** (typically $3t$ to $4t$) so the brazed seam is at least as strong as the thinner base member. *(Machinery's Handbook; Groover Ch. 31)*

![[wj-01-capillary-soldering-brazing.webp|480]]
*Figure 1. (a) Relative brazed joint shear strength versus joint clearance showing the optimal $0.025\text{ to }0.20\text{ mm}$ capillary zone; (b) cross-sections of a capillary lap/sweat joint, a cloth-wiped lead-pipe joint, and a non-capillary V-groove braze weld. (Groover Ch. 31; Kalpakjian & Schmid Ch. 32.)*

### 1.2 Soft soldering alloys, fluxes, soldering irons, sweating, and wiping

Soft solders are chosen by melting behavior and electrical or plumbing service:
- **63Sn-37Pb (eutectic tin-lead):** melts and freezes sharply at **$183\ ^\circ\text{C}$** with no pasty range, making it ideal for delicate electrical work where movement during cooling would crack a sluggish joint.
- **50Sn-50Pb and 60Sn-40Pb (general sheet-metal and plumbing solders):** melt over a moderate range ($183\text{ to }216\ ^\circ\text{C}$ for 50/50) and bridge small seam irregularities in galvanized iron and copper sheet.
- **30Sn-70Pb (plumber's wiping solder):** has a wide pasty freezing range ($183\text{ to }255\ ^\circ\text{C}$), allowing the plumber to mold a thick collar smoothly around a joint before it solidifies.
- **Lead-free SAC ($\text{Sn-Ag-Cu}$, typically 96.5Sn-3.0Ag-0.5Cu):** melts near **$217\text{ to }221\ ^\circ\text{C}$** and is required for potable-water plumbing and RoHS electronics. *(Kalpakjian & Schmid Ch. 32; Hajra Choudhury Vol. 1, Ch. 17)*

Molten solder cannot wet an oxidized metal surface. The operator first cleans the joint mechanically (emery cloth or wire brush) to remove grease, paint, and heavy scale, then applies a **flux** to dissolve thin oxide films, block re-oxidation during heating, and lower liquid surface tension. Flux chemistry splits into two shop groups:
1. **Non-corrosive (rosin) flux:** pine-resin based, mandatory for electrical and electronic wiring because leftover residue does not corrode fine copper conductors.
2. **Corrosive (acid / inorganic) flux:** **zinc chloride ($\text{ZnCl}_2$)**, ammonium chloride ($\text{NH}_4\text{Cl}$), and **muriatic acid (hydrochloric acid, $\text{HCl}$)** used on galvanized iron, brass, and heavy copper sheet. Any joint soldered with muriatic acid or zinc chloride must be **washed and neutralized thoroughly immediately after soldering** so residual acid does not continue eating the metal. *(Kalpakjian & Schmid Ch. 32; Hajra Choudhury Vol. 1, Ch. 17)*

Manual bench soldering uses a **copper soldering iron (bit)**, heated electrically or over a gas stove, because copper combines high thermal conductivity with easy solder wetting. Before work begins, the bit tip is filed bright, dipped in flux, and coated with a thin film of solder (**tinning**); an untinned, oxidized copper tip transfers heat poorly and refuses to carry solder. Two named shop soldering methods appear repeatedly on board exams:
- **Sweating:** tinning two mating surfaces separately with a thin film of solder, applying flux, clamping them tightly together, and heating the assembly until the pre-tinned layers melt and unite.
- **Wiping:** joining **lead pipes** or lead cable sheaths by pouring pasty wiping solder ($30\text{Sn-70Pb}$) over the prepared joint and shaping a smooth tapered collar with a tallow-greased moleskin or heavy cloth pad. *(Groover Ch. 31; Chapman Part 1, Ch. 7)*

> [!tip] Quick fact
> - **Copper bit tinning:** a soldering iron bit is made of **copper** for high thermal conductivity and must be **tinned** so heat conducts rapidly into the seam.
> - **Muriatic acid trap:** if muriatic acid ($\text{HCl}$) is used as soldering flux, wash the joint immediately so remaining acid does not corrode the metal.
> - **Sweating vs. wiping:** **sweating** fuses two pre-tinned clamped faces; **wiping** molds pasty solder around **lead pipes** with a greased cloth pad.

### 1.3 Brazing fillers, borax fluxes, torch brazing, and braze welding

Brazing operates between roughly $550\ ^\circ\text{C}$ and $1{,}100\ ^\circ\text{C}$, producing joints far stronger than soft solder and capable of joining steel, cast iron, copper, brass, and carbide tool tips. Common bench brazing fillers are **silver alloys ($\text{Ag-Cu-Zn}$, silver solder)** for high-strength low-temperature brazing ($620\text{ to }800\ ^\circ\text{C}$), **copper-zinc brass (spelter, $60\text{Cu-40Zn}$)** for steel and iron near $880\text{ to }900\ ^\circ\text{C}$, and **copper-phosphorus ($\text{Cu-P}$)** alloys that are **self-fluxing on pure copper** because phosphorus reduces copper oxide directly (never use $\text{Cu-P}$ on steel or iron, where phosphorus forms brittle iron phosphide). Standard brazing fluxes are **borax ($\text{Na}_2\text{B}_4\text{O}_7$)**, boric acid, and fluoride pastes matched to the filler melting band. *(Hajra Choudhury Vol. 1, Ch. 17; Groover Ch. 31)*

In **torch brazing**, the operator heats the heavier base part first with a slightly **reducing (carburizing) or neutral** oxy-acetylene flame until the flux turns clear and fluid, then touches the filler rod to the hot base metal rather than melting the rod directly in the flame. The hot joint melts the rod and pulls filler through the clearance by capillary action. By contrast, **braze welding** (bronze welding) deposits brass or bronze filler directly into an open beveled V-groove (Figure 1b) without relying on capillary draw; it is widely used to repair cracked gray cast-iron housings because it avoids melting the cast iron and reduces thermal cracking. *(Groover Ch. 31; Hajra Choudhury Vol. 1, Ch. 17)*

> [!example] Worked Example 1: Capillary lap-joint sizing for brazed tubing and soldered sheet
> **(a)** A $28\text{ mm}$ outer-diameter copper tube ($1.5\text{ mm}$ wall thickness) is brazed into a brass sleeve using a silver brazing alloy with an allowable shear stress of $\tau_{\text{allow}} = 35\text{ MPa}$. Find the minimum overlap length $L$ required to carry an axial tensile force of $8.5\text{ kN}$, and check the result against the $L \ge 3t$ shop rule.
> **(b)** Two $120\text{ mm}$ wide galvanized-iron strips ($20\text{ ga}$, $t = 0.91\text{ mm}$) are joined by a soft-soldered lap seam carrying $3.6\text{ kN}$ in tension. If the allowable shear stress of $60\text{Sn-40Pb}$ solder is $6.0\text{ MPa}$, find the required overlap length $L$.
>
> **Basis:** Uniform shear stress across the capillary filler film: $\tau = F / A_s$, with $A_s = \pi D L$ for a cylindrical sleeve and $A_s = w L$ for a flat lap seam.
>
> **Part (a): Brazed copper tube sleeve**
>
> Required shear area:
> $$A_s = \frac{F}{\tau_{\text{allow}}} = \frac{8{,}500\text{ N}}{35\text{ N/mm}^2} = 242.86\text{ mm}^2$$
>
> Minimum overlap from shear stress:
> $$L = \frac{A_s}{\pi D} = \frac{242.86\text{ mm}^2}{\pi (28\text{ mm})} = 2.76\text{ mm}$$
>
> Check against the $3t$ shop rule for $t = 1.5\text{ mm}$:
> $$L_{\text{shop}} = 3t = 3(1.5\text{ mm}) = 4.50\text{ mm}$$
>
> Because $4.50\text{ mm} > 2.76\text{ mm}$, specify at least $4.5\text{ mm}$ (commonly $5\text{ mm}$) overlap so the joint exceeds tube wall strength and tolerates minor flux voids.
>
> **Part (b): Soft-soldered sheet lap seam**
>
> $$L = \frac{F}{\tau_{\text{allow}}\,w} = \frac{3{,}600\text{ N}}{(6.0\text{ N/mm}^2)(120\text{ mm})} = 5.00\text{ mm}$$
>
> > [!success] Answer
> > - **(a)** Shear-limited overlap $L = \mathbf{2.76\text{ mm}}$; specify $\mathbf{4.5\text{ mm}}$ minimum to satisfy the $3t$ shop rule.
> > - **(b)** Required soldered lap overlap $L = \mathbf{5.00\text{ mm}}$.

## 2. Oxy-acetylene welding, cutting, and manual arc welding (SMAW)

When a joint must carry full structural load at high temperature or join thick steel plates, the workshop shifts from capillary fillers to **fusion welding**, where the base-metal edges melt and solidify into a continuous metallurgical bond. The two manual fusion processes taught in every mechanical workshop are **oxy-acetylene welding and cutting (OAW / OFC)** and **shielded metal arc welding (SMAW)**. *(Hajra Choudhury Vol. 1, Ch. 17; Krar Sec. 1)*

### 2.1 Oxy-acetylene station setup, cylinder safety, and regulator operation

An oxy-acetylene rig supplies pure oxygen ($\text{O}_2$) and acetylene ($\text{C}_2\text{H}_2$) from separate steel cylinders through pressure-reducing regulators, flashback arrestors, and color-coded hoses to a hand torch (Figure 2a). Every safety rule on the board exam traces back to two chemical hazards:
1. **Free acetylene instability:** pure gaseous acetylene decomposes violently at gauge pressures above **$15\text{ psig}$ ($103\text{ kPa}$ gauge)**. Never set the acetylene regulator above $15\text{ psig}$. Inside the cylinder, acetylene is dissolved in liquid **acetone** soaked into a porous monolithic filler (such as calcium silicate) so it can be stored safely around $250\text{ psig}$ ($1.7\text{ MPa}$); always store and use acetylene cylinders **upright** so liquid acetone does not enter the regulator.
2. **High-pressure oxygen ignition:** oxygen is stored in tall seamless steel cylinders near $2{,}200\text{ psig}$ ($\approx 15\text{ MPa}$). Pure high-pressure oxygen causes **oil, grease, or oily rags** to ignite spontaneously with explosive force, so oxygen valves, regulators, and gloves must stay strictly oil-free. *(Hajra Choudhury Vol. 1, Ch. 17; Krar Sec. 1)*

To make cross-connection physically impossible, US and Philippine shop rigs follow a strict hose and thread code: **oxygen hoses are green** (black in ISO) with **right-hand threads**, while **acetylene hoses are red** with **left-hand threads and notched hex coupling nuts**. **Flashback arrestors** and check valves sit between the regulators and hoses to stop a flame front from burning back into the cylinders. Light the torch only with a **friction spark lighter** (never a match or disposable butane lighter), opening the acetylene valve slightly first, lighting it, and then opening oxygen to tune the flame. When shutting down, close the acetylene valve first (or follow the torch manufacturer's manual) to extinguish the flame cleanly without popping soot back into the tip, then close oxygen, shut both cylinder valves, bleed the lines, and back out the regulator adjusting screws. *(Hajra Choudhury Vol. 1, Ch. 17; Krar Sec. 1)*

![[wj-02-oxyacetylene-rig-and-smaw.webp|480]]
*Figure 2. (a) Oxy-acetylene welding station showing cylinder storage media, $15\text{ psig}$ acetylene limit, hose colors/threads, and flashback arrestors; (b) Shielded Metal Arc Welding (SMAW) arc zone and DCEP versus DCEN polarity heat split. (Hajra Choudhury Vol. 1, Ch. 17; Groover Ch. 30.)*

### 2.2 Torch flame chemistry, welding techniques, and oxy-fuel cutting

Acetylene burns in two stages. In the **primary inner cone** ($\approx 3{,}150\text{ to }3{,}400\ ^\circ\text{C}$), cylinder oxygen partially oxidizes acetylene into carbon monoxide and hydrogen ($\text{C}_2\text{H}_2 + \text{O}_2 \rightarrow 2\text{CO} + \text{H}_2 + \text{heat}$), which creates a reducing zone that shields the molten weld pool. In the cooler **secondary outer envelope** ($\approx 1{,}260\text{ to }2{,}100\ ^\circ\text{C}$), atmospheric oxygen completes combustion into $\text{CO}_2$ and $\text{H}_2\text{O}$ while preheating the surrounding plate. *(Groover Ch. 30; Kalpakjian & Schmid Ch. 30)*

As introduced in [[Hand tools & bench work]], Section 7.2, tuning the $\text{O}_2:\text{C}_2\text{H}_2$ ratio sets three flame regimes:
- **Neutral flame ($1:1$ ratio, $\approx 3{,}150\text{ to }3{,}200\ ^\circ\text{C}$):** crisp rounded inner cone and pale outer envelope; neither oxidizes nor adds carbon; standard for **mild steel, stainless steel, cast iron, copper, and aluminum**.
- **Carburizing / reducing flame (excess $\text{C}_2\text{H}_2$, $\approx 3{,}000\ ^\circ\text{C}$):** three zones with a luminous white **acetylene feather** around the inner cone; adds carbon to steel and is used for **high-carbon steel, hardfacing (Stellite), and aluminum/lead**.
- **Oxidizing flame (excess $\text{O}_2$, $\approx 3{,}300\text{ to }3{,}500\ ^\circ\text{C}$):** short, sharply pointed inner cone with a harsh hissing sound; burns and embrittles steel, but is preferred for **brass and bronze** because a thin $\text{ZnO}$ skin suppresses toxic zinc fuming. *(Hajra Choudhury Vol. 1, Ch. 17; Groover Ch. 30)*

On the bench, thin steel sheets (up to $\approx 5\text{ mm}$) are welded by the **forehand (leftward) technique**, where the torch follows the filler rod from right to left so the flame preheats the joint ahead. Thicker plates ($> 5\text{ mm}$) use the **backhand (rightward) technique**, moving left to right with the torch leading the filler rod; the flame concentrates heat deeper into the V-groove, speeds travel, and slows cooling of the finished bead. *(Hajra Choudhury Vol. 1, Ch. 17)*

**Oxy-fuel cutting (OFC)** is rapid chemical oxidation rather than melting. A ring of preheat flames heats carbon steel to its **kindling (ignition) temperature ($\approx 815\text{ to }870\ ^\circ\text{C}$, bright red)**, far below steel's melting point ($\approx 1{,}500\ ^\circ\text{C}$). Depressing the cutting lever releases a high-velocity central jet of pure oxygen that oxidizes iron into molten iron oxide ($\text{Fe}_3\text{O}_4$) slag and blows it out the bottom kerf. Standard OFC **cannot cut stainless steel, cast iron, or aluminum cleanly** because chromium oxide ($\text{Cr}_2\text{O}_3$), graphite-rich cast-iron oxides, and aluminum oxide ($\text{Al}_2\text{O}_3$) melt at temperatures higher than the base metal and block the oxygen jet. *(Hajra Choudhury Vol. 1, Ch. 17; Groover Ch. 30)*

Board problems test two quantitative oxy-acetylene formulas:

$$V_{\text{total}} = (V_o + V_a)\,L, \qquad t = \frac{L}{v}$$

where $V_o$ and $V_a$ are oxygen and acetylene consumption per unit seam length ($\text{ft}^3/\text{ft}$ or $\text{L/m}$), $L$ is seam or cut length (note that a **lengthwise** cut on a $W \times L$ plate runs along the **longer** dimension $L$), and $v$ is welding or cutting travel speed. *(AERC Day 25, pp. 5-6)*

### 2.3 Shielded Metal Arc Welding (SMAW) bench practice

**Shielded Metal Arc Welding (SMAW, or stick welding)** maintains an electric arc ($\approx 5{,}500\ ^\circ\text{C}$) between a flux-coated consumable metal rod and the grounded workpiece (Figure 2b). As the arc melts both the core wire and base plate, the flux coating decomposes into a **shielding gas envelope** that blocks atmospheric nitrogen and oxygen, and melts into a floating **slag blanket** that slows cooling and floats impurities to the surface. Once the bead cools, the welder chips the brittle slag off with a **chipping hammer** and brushes the bead with a wire brush before laying a second pass. *(Hajra Choudhury Vol. 1, Ch. 17; Groover Ch. 30)*

Power-source polarity controls penetration and bead shape:
- **DCEP (Direct Current Electrode Positive, reverse polarity):** electrode connected to the positive terminal; roughly two-thirds of the arc heat concentrates for **deep penetration** and strong arc force (standard for `E6010` and `E7018`).
- **DCEN (Direct Current Electrode Negative, straight polarity):** electrode connected to the negative terminal; produces faster burn-off with **shallower penetration**, useful on thin sheet steel (`E6012`, `E6013`).
- **AC (Alternating Current):** eliminates magnetic **arc blow** on heavy corner joints and works with AC-rated rods (`E6011`, `E6013`, `E7018`). *(Groover Ch. 30; Kalpakjian & Schmid Ch. 30)*

Every SMAW rod carries an **AWS classification (`E XX Y Z`)**: `E` denotes arc electrode; `XX` (or `XXX`) gives minimum weld-metal tensile strength in **ksi** (`E7018` $= 70\text{ ksi} = 70{,}000\text{ psi}$); `Y` gives usable welding positions (`1` = all positions, `2` = flat and horizontal fillet only); and `Z` specifies the flux coating chemistry and current type (`0` = high-cellulose sodium, DCEP only; `1` = high-cellulose potassium, AC/DCEP; `3` = high-titania potassium, AC/DCEN/DCEP; `8` = low-hydrogen iron powder, AC/DCEP, stored in a rod oven to prevent moisture-induced hydrogen cracking). The five fundamental weld joints are **butt, lap, tee, corner, and edge**, welded in positions **1G/1F (flat), 2G/2F (horizontal), 3G/3F (vertical), and 4G/4F (overhead)** (`G` = groove, `F` = fillet). *(Groover Ch. 30; Llovido Sec. W, p. 102)*

The net linear heat input delivered to the workpiece per unit weld length is:

$$H_{\text{net}} = \frac{\eta\,V\,I}{v}$$

where $V$ is arc voltage ($\text{V}$), $I$ is welding current ($\text{A}$), $v$ is travel speed ($\text{mm/s}$), and $\eta$ is thermal efficiency (typically $0.75\text{ to }0.85$ for SMAW). *(Groover Ch. 30)*

| Weld defect (PSME Code 2008, Ch. 14) | Physical cause at the bench | Prevention |
|---|---|---|
| **Lack of penetration / fusion** | Current too low, travel too fast, oversize rod, or tight root gap | Raise amperage, slow travel, bevel thick plates |
| **Porosity & pinholes** | Trapped gas bubbles from damp electrodes, rust, oil, or paint | Bake low-hydrogen rods; grind base metal bright |
| **Slag inclusion** | Flux trapped between multi-pass beads or in sharp undercuts | Chip and wire-brush every pass clean before restarting |
| **Undercut** | Groove melted along weld toe without filling, caused by excessive current or steep rod angle | Lower amperage; pause briefly at weld toes |
| **Weld / HAZ cracks** | High residual tensile stress + brittle martensite or absorbed hydrogen | Preheat high-carbon steel; use dry `E7018` rods |

*(Llovido Sec. W, p. 102; Groover Ch. 30)*

> [!tip] Quick fact
> - **Acetylene pressure ceiling:** never exceed **$15\text{ psig}$ ($103\text{ kPa}$)** in free lines; red hose = left-hand notched nut; green hose = right-hand thread, zero oil.
> - **AWS `E7018` decode:** $70\text{ ksi}$ minimum tensile strength, `1` = all positions, `8` = low-hydrogen iron-powder coating (AC or DCEP).
> - **Lengthwise plate cut:** always cut along the **longer** side of a rectangular plate when a board problem says "lengthwise."

> [!example] Worked Example 2: Oxy-acetylene cutting time, gas consumption, and SMAW heat input
> **(a)** A $4\text{ ft} \times 8\text{ ft} \times 20\text{ mm}$ mild steel plate is cut **lengthwise** by an oxy-acetylene cutting torch moving at $320\text{ mm/min}$. Find the cutting time in minutes and seconds.
> **(b)** An oxy-acetylene weld joins a $4.5\text{ ft}$ seam in a $3/8\text{ in.}$ steel plate using $9\text{ ft}^3/\text{ft}$ of oxygen and $7\text{ ft}^3/\text{ft}$ of acetylene. Find the total combined gas consumption in $\text{ft}^3$ and in $\text{m}^3$. *(Adapted from AERC Day 25, p. 6)*
> **(c)** A single SMAW pass with an `E7018` electrode runs at $135\text{ A}$, $24\text{ V}$, and $180\text{ mm/min}$ travel speed with thermal efficiency $\eta = 0.80$. Compute the net heat input per millimeter of weld in $\text{kJ/mm}$.
>
> **Basis:** Lengthwise cut selects $L = 8\text{ ft}$ ($1\text{ ft} = 304.8\text{ mm}$); $1\text{ ft}^3 = (0.3048\text{ m})^3 = 0.028317\text{ m}^3$; SMAW net heat input $H_{\text{net}} = \eta V I / v$.
>
> **Part (a): Lengthwise cutting time**
> $$L = (8\text{ ft})(304.8\text{ mm/ft}) = 2{,}438.40\text{ mm}$$
> $$t = \frac{L}{v} = \frac{2{,}438.40\text{ mm}}{320\text{ mm/min}} = 7.62\text{ min} = 7.62 \times 60 = 457.2\text{ s}$$
>
> **Part (b): Total oxy-acetylene gas consumption**
> $$V_{\text{total}} = (V_o + V_a)\,L = (9 + 7)\,\text{ft}^3/\text{ft} \times 4.5\text{ ft} = 72.00\text{ ft}^3$$
> $$V_{\text{total, SI}} = (72.00\text{ ft}^3)(0.028317\text{ m}^3/\text{ft}^3) = 2.04\text{ m}^3$$
>
> **Part (c): SMAW net linear heat input**
> Convert travel speed to $\text{mm/s}$:
> $$v = \frac{180\text{ mm/min}}{60\text{ s/min}} = 3.00\text{ mm/s}$$
> Arc power:
> $$P_{\text{arc}} = V I = (24\text{ V})(135\text{ A}) = 3{,}240\text{ W} = 3{,}240\text{ J/s}$$
> Net linear heat input:
> $$H_{\text{net}} = \frac{\eta\,P_{\text{arc}}}{v} = \frac{(0.80)(3{,}240\text{ J/s})}{3.00\text{ mm/s}} = 864.0\text{ J/mm} = 0.864\text{ kJ/mm}$$
>
> > [!success] Answer
> > - **(a)** Cutting time $= \mathbf{7.62\text{ min}}$ ($\mathbf{457.2\text{ s}}$).
> > - **(b)** Combined gas consumption $= \mathbf{72.0\text{ ft}^3}$ ($\mathbf{2.04\text{ m}^3}$).
> > - **(c)** SMAW net heat input $= \mathbf{0.864\text{ kJ/mm}}$.

## 3. Sheet-metal benchwork: materials, cutting, stakes, and seams

Ductwork, machine guards, funnels, and electrical enclosures are fabricated from thin flat metal that is cut, folded, rolled, and locked together cold on the bench rather than cast or machined from solid bar. Because thin sheet buckles easily under careless hammering, sheet-metal benchwork relies on specialized gauges, shears, wooden mallets, bench stakes, and interlocking mechanical seams. *(Hajra Choudhury Vol. 1, Ch. 15; Chapman Part 1, Ch. 7)*

### 3.1 Sheet-metal stock, gauges, and bench layout rules

Shop practice separates **sheet metal** (thickness generally under $3\text{ mm}$, or under $1/4\text{ in.}$ in US presswork conventions; see [[Sheet Metal Forming Processes]]) from thicker **plate** and ultra-thin **foil** ($< 0.15\text{ mm}$). Common workshop sheet stocks are **galvanized iron (GI)** (mild steel hot-dip coated with zinc for corrosion protection in HVAC ducts and roofing), **black iron** (uncoated hot-rolled mild steel), **tinplate** (mild steel coated with pure tin for food cans and easy soldering), **aluminum**, **copper**, and **stainless steel**. *(Hajra Choudhury Vol. 1, Ch. 15)*

Thickness is ordered by **gauge number**, where **higher gauge numbers correspond to thinner sheets**:
- **Manufacturers' Standard Gauge (MSG) / US Standard Gauge (USS):** used for **ferrous sheets** (mild steel, galvanized steel, stainless steel). Because galvanizing adds zinc coating thickness, galvanized steel of a given gauge is slightly thicker than bare mild steel (for example, $16\text{ ga}$ mild steel $\approx 1.52\text{ mm}$, $16\text{ ga}$ galvanized steel $\approx 1.61\text{ mm}$, $20\text{ ga}$ mild steel $\approx 0.91\text{ mm}$, $24\text{ ga}$ mild steel $\approx 0.61\text{ mm}$).
- **Brown & Sharpe (B&S) / American Wire Gauge (AWG):** used for **non-ferrous sheets** (aluminum, copper, brass) and electrical wire. *(Machinery's Handbook; Hajra Choudhury Vol. 1, Ch. 15)*

An engineering **sheet-metal drawing** supplied by the draughtsman specifies the **dimensions of the finished component**; the fabricator develops the flat layout on the sheet and adds seam, hem, wiring, and bend allowances. Bench marking tools for sheet metal are the **try square**, **steel rule**, **scriber**, **divider**, **wing compass** (for arcs and stepping off circumferences), **trammel** (for large radii beyond divider reach), and **vernier caliper** (whereas sine bars, slip gauges, and optical comparators belong to precision metrology, not sheet-metal layout). On coated sheets such as GI or aluminum, use a soapstone pencil or light layout dye rather than deep scriber scratches that start fatigue cracks along bend lines. *(Hajra Choudhury Vol. 1, Ch. 15; Chapman Part 1, Ch. 7)*

### 3.2 Hand shearing, punching, and bench forming machines

Cutting thin sheet by hand uses **tin snips (hand shears)**: straight snips for straight cuts and outer curves, curved/hawk-bill snips for tight internal cuts, and **compound-leverage aviation snips** color-coded **Red** (left curves and straight), **Green** (right curves and straight), and **Yellow** (straight and gentle curves). General-purpose hand shears are rated for mild steel sheets up to about **$0.8\text{ mm}$** (roughly $22\text{ ga}$; heavy aviation snips reach $1.2\text{ mm}$). Round holes up to **$25\text{ mm}$ diameter** in thin sheet, gaskets, or leather are cut cleanly on a lead block or end-grain hardwood block with a **hollow punch**; smaller rivet holes use a **solid punch** over a steel die hole. *(Hajra Choudhury Vol. 1, Ch. 15; Krar Sec. 5)*

For longer cuts and uniform bends, the sheet-metal shop uses four bench machines and one essential striking rule:
- **Foot-operated squaring shears:** make long, straight, burr-free cuts square to a back gauge.
- **Box-and-pan (finger) brake:** clamps the sheet with removable steel fingers so four-sided trays and enclosures can be folded without earlier flanges colliding with the clamping bar.
- **Folding bars:** two heavy steel bars clamped in a bench vise to make **right-angle ($90^\circ$) folds** cleanly by hand.
- **Slip-roll forming machine:** three cylindrical rolls (two pinch rolls plus one adjustable rear bending roll) that curve flat blanks into cylinders and cones.
- **Mallet rule:** always strike sheet metal with a **wooden, rawhide, or rubber mallet** rather than a steel ball-peen hammer when bending or closing seams, because a steel hammer dents and stretches thin sheet. *(Hajra Choudhury Vol. 1, Ch. 15)*

### 3.3 Bench stakes, edge stiffening, mechanical seams, and shop riveting

**Stakes** are hardened steel shaping forms mounted into a heavy cast-iron **bench plate** so they act as specialized miniature anvils for hand forming (Figure 3a):
- **Blowhorn stake:** two unequal tapered horns (one slender, one stout) for forming and seaming cylindrical and tapered pipes.
- **Half-moon stake:** curved semicircular working edge used for **working edges and throwing flanges on circular discs**.
- **Funnel stake:** long conical horn used for **making funnels and other conical components**.
- **Hatchet stake:** sharp beveled straight edge used for sharp bends, folding hems, and setting seams.
- **Beakhorn and creasing stakes:** general bending, wiring, and grooving small rods or tubes. *(Hajra Choudhury Vol. 1, Ch. 15)*

![[wj-03-sheet-metal-stakes-and-seams.webp|480]]
*Figure 3. (a) Common sheet-metal bench stakes (blowhorn, half-moon, funnel, and hatchet); (b) edge stiffening treatments (single hem, double hem, wired edge) and mechanical seams (grooved lock, Pittsburgh lock, double seam). (Hajra Choudhury Vol. 1, Ch. 15.)*

Raw sheared sheet edges are razor-sharp and flimsy. Benchworkers stiffen edges by **single hemming** (folding the edge $180^\circ$ flat onto itself), **double hemming** (folding twice for added rigidity), or **wiring** (rolling the sheet edge completely around a reinforcing steel wire of diameter $d_w$, requiring an edge allowance of approximately **$2.5\,d_w$**, or $2.5\,d_w + t$ for heavier gauges). *(Hajra Choudhury Vol. 1, Ch. 15; Machinery's Handbook)*

Sheet panels are joined mechanically without welding using interlocking **seams** (Figure 3b) or rivets:
- **Grooved (flat lock) seam:** two opposing $180^\circ$ hooks interlocked and flattened with a **hand groover**; for a finished seam width $W$, the total blank allowance added to the girth is **$3W$** ($1.5W$ on each mating edge).
- **Pittsburgh lock seam:** a pocket fold on one panel receives a single $90^\circ$ flange from the mating panel, hammered shut to form the standard airtight corner on rectangular HVAC ducts.
- **Double seam:** folds a cylindrical body flange and a circular bottom disc together twice, used on cans, buckets, and tanks.
- **Shop riveting:** permanent mechanical fastening using **solid rivets** (drawn tight with a rivet set and headed with a ball-peen hammer) or **blind (pop) rivets** when only one side of an enclosure is accessible. *(Hajra Choudhury Vol. 1, Ch. 15)*

> [!tip] Quick fact
> - **Board-tested stakes:** **half-moon stake** = working edges on discs; **funnel stake** = conical components; **folding bars** = right-angle ($90^\circ$) folds only; **hollow punch** = small holes up to $25\text{ mm}$ diameter.
> - **Sheet-metal hammer:** use a **mallet** (wood, rawhide, or rubber) to avoid denting and stretching thin sheet.
> - **Blank allowances:** wired edge $\approx 2.5\,d_w$; grooved lock seam $= 3W$ total ($1.5W$ per side).

> [!example] Worked Example 3: Flat-blank sizing for a wired-edge cylindrical container
> A cylindrical galvanized-iron container has a finished diameter $D = 150\text{ mm}$ and finished height $H = 220\text{ mm}$. The vertical joint is a **grooved lock seam** of finished width $W = 6.0\text{ mm}$ (total seam allowance $3W$). The top rim is stiffened with a **wired edge** around a $d_w = 3.2\text{ mm}$ steel wire (allowance $2.5\,d_w$), and the bottom edge carries a $6.0\text{ mm}$ flange allowance for double-seaming to the base disc. Calculate (a) the required rectangular blank length $L_{\text{blank}}$ and height $H_{\text{blank}}$, and (b) the blank area in $\text{m}^2$.
>
> **Basis:** Cylinder circumference $C = \pi D$; grooved seam total allowance $= 3W$; wired-edge allowance $= 2.5\,d_w$.
>
> **Step 1. Blank length (circumference + grooved seam allowance)**
> $$C = \pi D = \pi(150\text{ mm}) = 471.24\text{ mm}$$
> $$\text{Seam allowance} = 3W = 3(6.0\text{ mm}) = 18.00\text{ mm}$$
> $$L_{\text{blank}} = 471.24\text{ mm} + 18.00\text{ mm} = 489.24\text{ mm}$$
>
> **Step 2. Blank height (finished height + wired-edge allowance + bottom flange)**
> $$\text{Wired-edge allowance} = 2.5\,d_w = 2.5(3.2\text{ mm}) = 8.00\text{ mm}$$
> $$H_{\text{blank}} = 220\text{ mm} + 8.00\text{ mm} + 6.00\text{ mm} = 234.00\text{ mm}$$
>
> **Step 3. Total blank area**
> $$A_{\text{blank}} = \frac{(489.24\text{ mm})(234.00\text{ mm})}{10^6\text{ mm}^2/\text{m}^2} = 0.1145\text{ m}^2$$
>
> > [!success] Answer
> > - **(a)** Blank dimensions $= \mathbf{489.24\text{ mm} \times 234.00\text{ mm}}$.
> > - **(b)** Blank area $= \mathbf{0.1145\text{ m}^2}$.

## 4. Sheet-metal bending mechanics and flat-pattern calculations

In [[Hand tools & bench work]], Section 7.1 introduced bend allowance for a single $90^\circ$ corner. Real workshop brackets, trays, and U-channels contain multiple bends at arbitrary angles, where cutting the flat blank to the sum of the outside dimensions produces an oversized part that fails assembly. Accurate flat-pattern math accounts for how metal stretches around every bend. *(Machinery's Handbook; Groover Ch. 20)*

### 4.1 Neutral-axis shift, K-factor, and minimum bend radius

When a flat strip of thickness $t$ is bent through a **bend angle $\theta$** (the angle through which the flange rotates from flat, equal to $180^\circ$ minus the included angle) around an **inside bend radius $R$**, the outer fibers stretch plastically in tension while the inner fibers compress (Figure 4a). Between them lies the unstretched **neutral axis**. Because sheet metal resists compression slightly more than tension, the neutral axis shifts inward from mid-thickness ($0.50\,t$) to a distance **$K\,t$** measured from the inside surface, where the **K-factor** is the dimensionless ratio $K = t_{\text{NA}} / t$:
- **Sharp bends ($R < t$):** $K \approx 0.33$ (air bending soft steel/aluminum).
- **Medium shop bends ($t \le R \le 2t$):** $K \approx 0.38\text{ to }0.42$ ($K = 0.40$ is the standard bench default).
- **Generous bends ($R > 2t$):** $K \approx 0.45\text{ to }0.50$. *(Machinery's Handbook; Groover Ch. 20)*

Two practical shop limits govern every bend on a box-and-pan brake:
1. **Minimum bend radius and grain direction:** if $R$ is too tight for the alloy's ductility, the outer surface cracks. Always lay out the **bend line perpendicular to the sheet's rolling (grain) direction**; bending parallel to the grain tears easily along elongated inclusions.
2. **Springback:** when the brake leaf releases the flange, elastic recovery slightly opens the bend angle and increases the final radius. The operator compensates by **overbending** by $2^\circ\text{ to }5^\circ$ (more for stainless steel and high-strength alloys than for dead-soft aluminum). *(Kalpakjian & Schmid Ch. 16; Groover Ch. 20)*

### 4.2 Bend allowance (BA), outside setback (OSSB), and bend deduction (BD)

For any bend angle $\theta$ in degrees, the arc length of the neutral axis through the bend is the **bend allowance ($BA$)**, and the distance from the tangent point of the bend to the sharp intersection of the outside mold lines is the **outside setback ($OSSB$)** (Figure 4a):

$$BA = \frac{\pi}{180}\,\theta\,(R + K\,t)$$

$$OSSB = (R + t)\,\tan\!\left(\frac{\theta}{2}\right)$$

Notice that for a $90^\circ$ bend, $\tan(45^\circ) = 1$, which recovers the special-case setback $SB = R + t$ used in [[Hand tools & bench work]]. Subtracting $BA$ from the two outside setbacks gives the **bend deduction ($BD$)**, which is the exact amount shorter the flat blank must be compared with the sum of the outside flange dimensions $A$ and $B$:

$$BD = 2\,OSSB - BA$$

Two equivalent formulas give the exact same flat-pattern length $L_{\text{flat}}$ for a single bend:
- **Bend Allowance method (straight flats + bend arc):** $L_{\text{flat}} = (A - OSSB) + (B - OSSB) + BA$
- **Bend Deduction method (outside lengths minus deduction):** $L_{\text{flat}} = A + B - BD$ *(Machinery's Handbook)*

![[wj-04-sheet-bending-geometry.webp|480]]
*Figure 4. (a) Bend cross-section showing outer tension, inner compression, neutral-axis shift $Kt$, bend allowance $BA$, and outside setback $OSSB = (R+t)\tan(\theta/2)$; (b) multi-bend bracket profile and developed flat pattern for Worked Example 4. (Machinery's Handbook; Groover Ch. 20.)*

### 4.3 Multi-bend U-channels and box-and-pan sequences

For a part with $n$ consecutive bends and outside segment lengths $L_1, L_2, \dots, L_{n+1}$ measured to the virtual sharp outside corners (mold-line intersections), the Bend Deduction formula generalizes cleanly:

$$L_{\text{flat}} = \sum_{i=1}^{n+1} L_i - \sum_{j=1}^{n} BD_j$$

Equivalently, using the Bend Allowance method, subtract the adjacent $OSSB$ from each end of every interior web (a middle web between two bends loses $OSSB_1$ on its left and $OSSB_2$ on its right) and add $\sum BA_j$. Both methods yield the identical flat blank length to full precision and give a built-in arithmetic check. On a manual brake, plan the **bend sequence** from outer flanges inward (or short flanges before deep return flanges) so no previously bent leg strikes the clamping bar before the final bend completes. *(Machinery's Handbook; Hajra Choudhury Vol. 1, Ch. 15)*

> [!tip] Quick fact
> - **Bend angle trap:** $\theta$ is the **bend angle** (angle bent through from flat), NOT the included angle between the flanges. A flange bent $60^\circ$ up from flat has $\theta = 60^\circ$ and an included angle of $120^\circ$.
> - **Sanity check:** for every positive-radius bend, $BD > 0$, so $L_{\text{flat}}$ is always **strictly less** than the sum of outside flange lengths.
> - **Grain rule:** align bend lines **perpendicular** to the rolling direction to prevent outer-surface cracking.

> [!example] Worked Example 4: Multi-bend sheet-metal bracket (90° and 60° bends)
> A $16\text{-gauge}$ mild steel bracket ($t = 1.52\text{ mm}$) has two bends of inside radius $R = 3.0\text{ mm}$ and $K = 0.40$ (Figure 4b). Measured to the outside mold-line intersections, the left flange is $A = 45.0\text{ mm}$ (bent $\theta_1 = 90^\circ$), the middle web is $B = 80.0\text{ mm}$, and the right flange is $C = 50.0\text{ mm}$ (bent $\theta_2 = 60^\circ$ up from flat, giving a $120^\circ$ included angle). Compute the required flat blank length $L_{\text{flat}}$ using both the Bend Allowance method and the Bend Deduction method.
>
> **Basis:** $BA = \frac{\pi}{180}\theta(R + Kt)$; $OSSB = (R + t)\tan(\theta/2)$; $BD = 2\,OSSB - BA$.
>
> **Step 1. Neutral-axis radius and outside bend radius**
> $$R_{\text{NA}} = R + K t = 3.0 + (0.40)(1.52) = 3.608\text{ mm}$$
> $$R + t = 3.0 + 1.52 = 4.520\text{ mm}$$
>
> **Step 2. Bend 1 ($\theta_1 = 90^\circ$)**
> $$BA_1 = \frac{\pi}{180}(90^\circ)(3.608\text{ mm}) = 5.667\text{ mm}$$
> $$OSSB_1 = (4.520\text{ mm})\tan(45^\circ) = 4.520\text{ mm}$$
> $$BD_1 = 2(4.520) - 5.667 = 3.373\text{ mm}$$
>
> **Step 3. Bend 2 ($\theta_2 = 60^\circ$)**
> $$BA_2 = \frac{\pi}{180}(60^\circ)(3.608\text{ mm}) = 3.778\text{ mm}$$
> $$OSSB_2 = (4.520\text{ mm})\tan(30^\circ) = (4.520)(0.57735) = 2.610\text{ mm}$$
> $$BD_2 = 2(2.610) - 3.778 = 1.441\text{ mm}$$
>
> **Step 4. Flat blank length by Bend Allowance method**
> Straight segments:
> $$f_1 = A - OSSB_1 = 45.0 - 4.520 = 40.480\text{ mm}$$
> $$f_2 = B - OSSB_1 - OSSB_2 = 80.0 - 4.520 - 2.610 = 72.870\text{ mm}$$
> $$f_3 = C - OSSB_2 = 50.0 - 2.610 = 47.390\text{ mm}$$
> $$L_{\text{flat}} = 40.480 + 72.870 + 47.390 + 5.667 + 3.778 = 170.19\text{ mm}$$
>
> **Step 5. Verification by Bend Deduction method**
> $$L_{\text{flat}} = A + B + C - BD_1 - BD_2 = 45.0 + 80.0 + 50.0 - 3.373 - 1.441 = 170.19\text{ mm}$$
>
> > [!success] Answer
> > Flat blank length $L_{\text{flat}} = \mathbf{170.19\text{ mm}}$ (verified identically by both methods).

## 5. Blacksmithing and hand forging

Machining cuts across a bar's internal grain fibers and leaves exposed grain ends that act as stress-corrosion and fatigue sites. **Forging** instead heats solid metal into its plastic range and shapes it by hammering or pressing, refining coarse cast grains and steering continuous grain flow along the part contour (bridging directly to industrial die forging in [[Bulk Deformation and Metal Forming]]). In the workshop, hand forging (blacksmithing) shapes hooks, chisels, tongs, brackets, and bolt heads using a hearth, anvil, and hand tools. *(Hajra Choudhury Vol. 1, Ch. 10; Chapman Part 1, Ch. 5)*

### 5.1 Smithy hearth, fuel, heating temperatures, and forgeability

The **blacksmith's hearth (forge)** consists of a brick or cast-iron firepot fed from below or the side by forced air through a **tuyere** (air nozzle), topped by a chimney **hood** to exhaust smoke, with a water **quenching trough (bosh)** alongside for cooling tongs and hardening tools. The preferred solid fuel is **metallurgical coke** or **low-sulfur bituminous smithy coal** (high sulfur makes hot steel brittle, a defect called **hot shortness**). Keep a deep, clean incandescent coke bed around the workpiece so free oxygen from the tuyere is consumed before reaching the steel and forms minimal iron-oxide **forging scale**. *(Hajra Choudhury Vol. 1, Ch. 10)*

A smith judges forging temperature visually by incandescence color:

| Heat color | Approximate temperature | Forging suitability (carbon steel) |
|---|---|---|
| **Dark red / cherry red** | $650\text{ to }800\ ^\circ\text{C}$ | Too cool for heavy forging; finishing blows or hardening range |
| **Bright red to orange** | $850\text{ to }1{,}000\ ^\circ\text{C}$ | Safe forging range for high-carbon tool steels (chisels, punches) |
| **Yellow to bright yellow** | $1{,}050\text{ to }1{,}150\ ^\circ\text{C}$ | Ideal heavy forging range for mild / low-carbon steel |
| **White (sparking)** | $1{,}250\text{ to }1{,}350\ ^\circ\text{C}$ | **Forge-welding heat** for mild steel; holding too long burns grain boundaries |

*(Hajra Choudhury Vol. 1, Ch. 10; Chapman Part 1, Ch. 5)*

Not all metals tolerate hot hammering. **Wrought iron** and **low-carbon (mild) steel** forge readily because their ductile austenite deforms plastically without cracking. By contrast, **cast iron cannot be forged**: its high carbon content ($> 2.1\%$, present as brittle graphite flakes or cementite) causes it to **shatter or crumble when heated and struck with a hammer**. *(Hajra Choudhury Vol. 1, Ch. 10)*

### 5.2 Anvil anatomy and blacksmithing hand tools

The **anvil** is the heavy forged-steel or cast-steel block that **absorbs the energy delivered by a sharp hammer blow** and supports the hot work (Figure 5a). Its six working features are:
- **Face:** flat, hardened high-carbon steel top plate where most hammering occurs.
- **Horn (bick):** tapered conical nose used for bending rings, hooks, and curved brackets.
- **Step (cutting table):** unhardened flat ledge between the face and horn used when cutting stock with a chisel so the chisel edge does not chip the hardened face.
- **Hardy hole:** **square** through-hole in the heel that holds the square shanks of bottom tools (hardy, bottom fuller, bottom swage) without letting them spin.
- **Pritchel hole:** **round** through-hole near the end of the heel that provides clearance for the punch tip and punched slug during hot punching.
- **Waist and base:** heavy mass mounted on a timber block or cast stand at knuckle height to damp recoil. *(Hajra Choudhury Vol. 1, Ch. 10)*

Supporting smithy tools divide into striking, holding, and shaping sets:
- **Hammers:** the smith swings a **cross-peen**, **straight-peen**, or **ball-peen** hand hammer ($0.7\text{ to }1.5\text{ kg}$), while the striker swings a heavy two-handed **sledge hammer** ($3\text{ to }7\text{ kg}$) for heavy blows on large billets.
- **Tongs:** long-reined jaws (**flat-jaw**, **hollow-bit** for rounds, **pickup** for irregular stock) that grip hot steel firmly; jaws must match the bar section so the piece cannot fly out under a blow.
- **Shaping tools (top and bottom pairs):** **fullers** have rounded edges that neck down stock and push metal lengthwise; **swages** have semicircular grooves that size and smooth round rods; **flatters** and **set hammers** have wide flat faces driven by a sledge to erase hammer marks and form sharp square shoulders; **hot/cold hardies** sit in the hardy hole to cut bars; **hot punches** and tapered **drifts** open and size holes. *(Hajra Choudhury Vol. 1, Ch. 10; Chapman Part 1, Ch. 5)*

![[wj-05-anvil-and-forging-ops.webp|480]]
*Figure 5. (a) Labeled blacksmith's anvil anatomy showing horn, step, hardened face, square hardy hole, and round pritchel hole; (b) four core hand-forging operations: upsetting, drawing out, swaging, and punching/drifting. (Hajra Choudhury Vol. 1, Ch. 10.)*

### 5.3 Core hand-forging operations and volume conservation

Seven core operations cover nearly all hand-forging tasks (Figure 5b):
1. **Upsetting (hot heading):** heating a localized section and hammering axially to **increase cross-sectional area while shortening length** (forming bolt heads, collars, and rivet heads). To avoid buckling, keep the unsupported heated length below $2.5\text{ to }3$ times the bar diameter.
2. **Drawing out:** hammering across a bar (often starting with top and bottom **fullers**) to **reduce cross-sectional area while increasing length** (forging chisel shanks and tapered points).
3. **Fullering and edging:** creating localized necks or gathering material between sections before final shaping.
4. **Swaging:** placing a heated round rod between **top and bottom swages** and rotating it while hammering to **remove bends, erase hammer marks, and size the bar to a true circle**.
5. **Bending:** curving bars cleanly over the anvil horn or right-angle face edge.
6. **Punching and drifting:** driving a hot punch halfway through from one side, flipping the bar to shear out the slug over the **pritchel hole**, and driving a tapered **drift** to enlarge and true the hole.
7. **Forge welding:** heating two mild-steel or wrought-iron scarfs to white heat ($\approx 1{,}300\ ^\circ\text{C}$), dusting with **silica sand or borax flux** to liquefy iron oxide scale, overlapping the scarfs, and hammering rapidly to squeeze out slag and fuse the surfaces in the solid/pasty state. *(Hajra Choudhury Vol. 1, Ch. 10; Llovido Sec. W, p. 101)*

Because plastic deformation of solid metal conserves mass and density, blank-length calculations follow **volume conservation**, adjusted by a small **scale-loss factor** ($k_s \approx 1.03\text{ to }1.05$, representing $3\text{ to }5\%$ metal lost as iron-oxide scale in the fire):

$$V_{\text{initial}} = k_s\,V_{\text{final}} \implies A_1 L_1 = k_s\,A_2 L_2$$

When a problem omits scale loss, set $k_s = 1.00$. *(Hajra Choudhury Vol. 1, Ch. 10)*

> [!tip] Quick fact
> - **Cast iron on the anvil:** cast iron **cannot be forged** because it shatters when heated and hammered.
> - **Anvil holes:** **hardy hole** is **square** (holds bottom tools); **pritchel hole** is **round** (punched slug clearance).
> - **Swaging definition:** hammering a round rod between top and bottom swages to remove bends and hammer marks and true the diameter.
> - **Sledge hammer:** the heavy two-handed hammer of the blacksmithy shop used by the striker for heavy blows.

> [!example] Worked Example 5: Hand-forging stock length by volume conservation
> **(a) Upsetting:** A $20\text{ mm}$ diameter mild-steel round bar is hot-upset at one end to form a cylindrical bolt head $36\text{ mm}$ in diameter and $18\text{ mm}$ tall, leaving an un-upset shank $90\text{ mm}$ long. Allowing $4\%$ forging scale loss on the heated upset head volume, find the total starting length of $20\text{ mm}$ bar required.
> **(b) Drawing out:** A $25\text{ mm} \times 25\text{ mm}$ square mild-steel billet $120\text{ mm}$ long is drawn out into a $16\text{ mm}$ diameter round rod. Neglecting scale loss, calculate the finished rod length.
>
> **Basis:** Constant plastic volume $V_1 = k_s V_2$, with $k_s = 1.04$ in part (a) and $k_s = 1.00$ in part (b).
>
> **Part (a): Upsetting a bolt head with 4% scale loss**
> Bar cross-sectional area:
> $$A_{\text{rod}} = \frac{\pi}{4}(20\text{ mm})^2 = 314.16\text{ mm}^2$$
> Finished head volume:
> $$V_{\text{head}} = \frac{\pi}{4}(36\text{ mm})^2(18\text{ mm}) = 18{,}321.77\text{ mm}^3$$
> Gross head volume including $4\%$ scale loss:
> $$V_{\text{gross}} = 1.04 \times 18{,}321.77\text{ mm}^3 = 19{,}054.64\text{ mm}^3$$
> Bar length consumed by the upset head:
> $$L_{\text{upset}} = \frac{V_{\text{gross}}}{A_{\text{rod}}} = \frac{19{,}054.64\text{ mm}^3}{314.16\text{ mm}^2} = 60.65\text{ mm}$$
> Total starting bar length (shank + upset allowance):
> $$L_{\text{total}} = 90\text{ mm} + 60.65\text{ mm} = 150.65\text{ mm}$$
>
> **Part (b): Drawing out a square billet into a round rod**
> Billet volume:
> $$V_{\text{billet}} = (25\text{ mm})(25\text{ mm})(120\text{ mm}) = 75{,}000\text{ mm}^3$$
> Finished round cross-sectional area:
> $$A_{\text{out}} = \frac{\pi}{4}(16\text{ mm})^2 = 201.06\text{ mm}^2$$
> Finished rod length:
> $$L_{\text{out}} = \frac{V_{\text{billet}}}{A_{\text{out}}} = \frac{75{,}000\text{ mm}^3}{201.06\text{ mm}^2} = 373.02\text{ mm}$$
>
> > [!success] Answer
> > - **(a)** Starting $20\text{ mm}$ bar length $= \mathbf{150.65\text{ mm}}$ (use $151\text{ mm}$).
> > - **(b)** Finished $16\text{ mm}$ round rod length $= \mathbf{373.02\text{ mm}}$.

## 6. Patternmaking and bench foundry practice

Complex hollow housings, engine blocks, valve bodies, and pulley hubs would waste huge amounts of metal and time if machined from solid steel billets. Casting pours molten metal into a sand cavity shaped by a **pattern**, then machines only the precision mating surfaces afterward. Because the final casting is bounded by the accuracy of its pattern and sand mold, patternmaking sits at the head of the foundry workflow (leading directly into solidification time and gating fluid mechanics in [[Metal Casting Processes]]). *(Hajra Choudhury Vol. 1, Ch. 5; Groover Ch. 11)*

### 6.1 Pattern materials, woodworking hand tools, and pattern types

A **pattern** is a full-scale replica of the exterior of the casting, modified with dimensional allowances and **core prints** (projections that form recesses in the sand mold to seat internal sand cores). For small to medium runs, patterns are built from well-seasoned, straight-grained **wood** (**white pine**, **mahogany**, **teak**, or **deodar**) because wood is light, inexpensive, and easy to shape by hand. For high-volume production, **metal patterns** (**aluminum**, **brass**, or **cast iron**) are machined from a master wood pattern (which requires **double shrinkage allowance**) because metal resists moisture warping and sand abrasion. *(Hajra Choudhury Vol. 1, Ch. 5; Groover Ch. 11)*

Wood patternmakers use classic bench woodworking tools that appear on MDSP terminology cards:
- **Hand cutting tools:** **rip saw** (cuts along the grain), **crosscut saw** (cuts across the grain), **tenon / back saw** and **dovetail saw** (fine joinery), **jack and smoothing planes**, **firmer and paring chisels**, and **gouges** (a **band saw** is a power machine saw).
- **Boring tools:** **bradawl**, **gimlet**, and **brace with auger bit** (for drilling dowel holes in split patterns).
- **Holding tools:** **carpenter's vise** and **C-clamp** (neither is a cutting or boring tool). *(Hajra Choudhury Vol. 1, Ch. 2 & 5)*

Common foundry pattern types match part geometry and production volume:

| Pattern type | Construction | Best shop application |
|---|---|---|
| **Solid (single-piece)** | One continuous block with at least one flat parting face | Simple shapes in small quantities |
| **Split (two-piece)** | Halved along the parting plane and aligned by **dowel pins** (Figure 6a) | Cylinders, bushings, pulleys, and contoured parts |
| **Match-plate** | Cope and drag halves mounted opposite on one plate with gating attached | High-volume machine molding |
| **Cope-and-drag** | Split halves mounted on two separate plates | Large castings molded simultaneously on two machines |
| **Sweep pattern** | Contoured wooden board rotated around a central spindle | Large symmetrical shapes (bells, kettles, wheels, cylinders) |
| **Skeleton & loose-piece** | Ribbed frame filled with sand (skeleton) or removable side pieces (loose-piece) | Huge one-off castings or external undercuts |

Internal holes and passages are formed by baked or chemically bonded **sand cores**, packed inside hollow wooden or metal **core boxes** and anchored inside the mold cavity by the recesses left by **core prints**. *(Hajra Choudhury Vol. 1, Ch. 5; Kalpakjian & Schmid Ch. 11)*

### 6.2 The five pattern allowances and pattern color coding

A pattern is never built to the exact finished drawing dimensions. Five **pattern allowances** bridge the gap between finished metal part and wood pattern:
1. **Shrinkage (contraction) allowance:** compensates for solid-state thermal contraction after the metal freezes. Patternmakers lay out dimensions directly with a **shrink rule** (a ruler whose graduations are stretched by the alloy's contraction rate).
2. **Draft (taper) allowance:** slight taper of **$0.5^\circ\text{ to }3^\circ$** ($1^\circ\text{ to }2^\circ$ typical on outer walls; steeper on deep internal pockets) added to vertical faces so the pattern withdraws cleanly without tearing the sand walls.
3. **Machining (finish) allowance:** extra metal stock ($1.5\text{ to }12\text{ mm}$, typically $2\text{ to }5\text{ mm}$ on bench castings) added to external faces and **subtracted** from cored internal bores so subsequent lathe or milling cuts leave clean, sound metal.
4. **Distortion (camber) allowance:** intentional counter-bend built into U-shaped, V-shaped, or thin ribbed castings that warp from uneven cooling rates.
5. **Shake (rapping) allowance:** the **only negative allowance**; a slight dimensional reduction on small-to-medium patterns to offset cavity enlargement when the molder taps (raps) the pattern sideways to loosen it from the sand. *(Hajra Choudhury Vol. 1, Ch. 5; Groover Ch. 11)*

| Cast alloy | Linear shrinkage ($\text{mm/m}$) | Linear shrinkage ($\text{in./ft}$) | Shop note |
|---|---|---|---|
| **Gray cast iron** | $8\text{ to }10$ ($\approx 1.0\%$) | $1/10\text{ to }1/8$ | Lowest among common cast metals |
| **Malleable cast iron** | $10\text{ to }13$ | $1/8$ | Cast white, then annealed |
| **Aluminum alloys** | $13$ ($\approx 1.3\%$) | $5/32$ | High thermal expansion |
| **Brass / Bronze** | $15\text{ to }16$ | $3/16$ | Brasses shrink slightly more than bronzes |
| **Cast steel** | $16\text{ to }21$ | $3/16\text{ to }1/4$ | **Handbook split flagged below**[^cast-steel-shrink] |
| **White cast iron** | $21$ ($\approx 2.1\%$) | $1/4$ | High contraction (no graphite expansion) |

*(Groover Ch. 11; Kalpakjian & Schmid Ch. 11; Hajra Choudhury Vol. 1, Ch. 5)*

> [!info] Pattern color coding (AFS / shop standard)
> Patterns are painted with shellac or lacquer to seal the wood against damp sand and tell the molder how each surface functions: **red or black** marks surfaces left rough (as-cast), **yellow** marks surfaces to be **machined**, **black** (or red-and-black stripes) marks **core prints**, and **green** marks loose pieces or seats. *(Hajra Choudhury Vol. 1, Ch. 5)*

![[wj-06-pattern-and-greensand-mold.webp|480]]
*Figure 6. (a) Split wood pattern showing parting line, alignment dowel pins, draft taper, and black core prints; (b) cross-section of a bench green-sand mold with cope, drag, gating path, sand core, riser, and vents. (Hajra Choudhury Vol. 1, Ch. 5; Groover Ch. 11.)*

### 6.3 Bench green-sand molding, gating, and fettling

In bench foundry practice, **green sand** ("green" means moist, not the color) is a mixture of **silica sand** ($\approx 70\text{ to }85\%$), **bentonite clay binder** ($\approx 8\text{ to }15\%$), **water** ($\approx 4\text{ to }8\%$), and small additives such as sea coal for smoother iron surfaces. Good molding sand balances **green strength** (holds cavity shape), **permeability** (lets steam and gases escape), **refractoriness** (resists melting), and **collapsibility** (yields as the casting shrinks so hot tears do not form). *(Hajra Choudhury Vol. 1, Ch. 5; Groover Ch. 11)*

The mold is rammed inside a two-part wooden or metal frame called a **flask** (Figure 6b): the top half is the **cope**, the bottom half is the **drag**, and an intermediate frame in a three-part flask is the **cheek**. Dry **parting sand** is dusted across the joint so the cope lifts cleanly off the drag. Bench molding tools include **peen and flat rammers** (packing sand), **strike-off bar** (leveling the flask), **vent wire** (pricking gas escape holes), **draw spike** (rapping and lifting the pattern), and **trowels, slicks, and lifters** (repairing damaged corners and lifting loose sand). *(Hajra Choudhury Vol. 1, Ch. 5)*

Molten metal flows from the ladle through the **gating system**: **pouring basin** $\rightarrow$ downward **tapered sprue** (tapered narrower at the bottom to prevent air aspiration) $\rightarrow$ horizontal **runner** $\rightarrow$ **ingate** into the mold cavity. A **riser** sits over the heaviest section to feed liquid metal during solidification shrinkage. After the casting cools, it is knocked free (**shakeout**), and **fettling** removes sprues, risers, fins, and adhering sand by sawing, chipping, and grinding. *(Hajra Choudhury Vol. 1, Ch. 5; Groover Ch. 11)*

> [!tip] Quick fact
> - **Flask parts:** top = **cope**, bottom = **drag**, middle (3-part flask) = **cheek**.
> - **Only negative allowance:** **shake (rapping) allowance** shrinks the pattern slightly; shrinkage, draft, machining, and distortion add stock or counter-camber.
> - **Internal bore trap:** machining allowance is **added** to external diameters ($D_{\text{rough}} = D_{\text{fin}} + 2m$) and **subtracted** from cored internal bores ($\text{ID}_{\text{rough}} = \text{ID}_{\text{fin}} - 2m$) BEFORE applying shrinkage $(1 + s)$.

> [!example] Worked Example 6: Patternmaking allowances and wood-sawing time
> **(a)** A gray cast-iron pulley hub has finished machined dimensions: outer diameter $\text{OD} = 160\text{ mm}$, cored bore $\text{ID} = 50\text{ mm}$, and height $H = 90\text{ mm}$. Machining allowance is $m = 3.0\text{ mm}$ per machined surface (applied to OD, bore, top, and bottom faces), linear shrinkage allowance is $s = 10\text{ mm/m}$ ($1.0\%$), and external draft is $2.0^\circ$ added radially outward toward the parting plane over the full height. Find the pattern base OD, parting-plane OD, core-box bore diameter, and pattern height.
> **(b)** Compare the pattern length for a $36\text{ in.}$ finished cast-steel bar under the $1/4\text{ in./ft}$ versus $3/16\text{ in./ft}$ handbook conventions.
> **(c)** Determine the time in minutes to saw through $5\text{ in.}$ of pattern wood with a saw advancing $0.010\text{ mm/rev}$ at $200\text{ rpm}$. *(Board bank, Woodworking & Patternmaking)*
>
> **Basis:** Apply machining allowance first (add $2m$ externally, subtract $2m$ on internal bores), then scale by $(1 + s)$, then add external draft $\Delta\text{OD} = 2 H_{\text{pat}} \tan\alpha$. For part (c), $1\text{ in.} = 25.4\text{ mm}$ and $t = L / (f \cdot N)$.
>
> **Part (a): Gray cast-iron hub pattern**
> Step 1. Rough casting dimensions (machining allowance $m = 3.0\text{ mm}$ per face):
> $$\text{OD}_{\text{rough}} = 160 + 2(3.0) = 166.0\text{ mm}$$
> $$\text{ID}_{\text{rough}} = 50 - 2(3.0) = 44.0\text{ mm}$$
> $$H_{\text{rough}} = 90 + 2(3.0) = 96.0\text{ mm}$$
>
> Step 2. Apply $10\text{ mm/m}$ ($s = 0.010$) linear shrinkage:
> $$\text{OD}_{\text{pat,base}} = 166.0(1 + 0.010) = 167.66\text{ mm}$$
> $$\text{ID}_{\text{core}} = 44.0(1 + 0.010) = 44.44\text{ mm}$$
> $$H_{\text{pat}} = 96.0(1 + 0.010) = 96.96\text{ mm}$$
>
> Step 3. Apply $2.0^\circ$ external draft over $H_{\text{pat}} = 96.96\text{ mm}$:
> $$\Delta\text{OD}_{\text{draft}} = 2(96.96\text{ mm})\tan(2.0^\circ) = 2(96.96)(0.034921) = 6.77\text{ mm}$$
> $$\text{OD}_{\text{pat,parting}} = 167.66 + 6.77 = 174.43\text{ mm}$$
>
> **Part (b): Cast-steel $36\text{ in.}$ ($3.0\text{ ft}$) pattern length comparison**
> $$L_{1/4} = 36\text{ in.} + (3.0\text{ ft})(1/4\text{ in./ft}) = 36.750\text{ in.}$$
> $$L_{3/16} = 36\text{ in.} + (3.0\text{ ft})(3/16\text{ in./ft}) = 36.5625\text{ in.}$$
>
> **Part (c): Wood-sawing time**
> $$L = (5\text{ in.})(25.4\text{ mm/in.}) = 127.0\text{ mm}$$
> $$\text{Advance rate} = (0.010\text{ mm/rev})(200\text{ rev/min}) = 2.00\text{ mm/min}$$
> $$t = \frac{127.0\text{ mm}}{2.00\text{ mm/min}} = 63.50\text{ min}$$
>
> > [!success] Answer
> > - **(a)** Pattern base $\text{OD} = \mathbf{167.66\text{ mm}}$, parting-plane $\text{OD} = \mathbf{174.43\text{ mm}}$, core-box diameter $= \mathbf{44.44\text{ mm}}$, pattern height $= \mathbf{96.96\text{ mm}}$.
> > - **(b)** Cast-steel bar pattern $= \mathbf{36.75\text{ in.}}$ (at $1/4\text{ in./ft}$) or $\mathbf{36.5625\text{ in.}}$ (at $3/16\text{ in./ft}$).
> > - **(c)** Sawing time $= \mathbf{63.5\text{ min}}$.

## 7. Self-checks

> [!question]- 1. Why must a galvanized-iron joint soldered with muriatic acid ($\text{HCl}$) flux be washed and neutralized immediately, whereas an electrical joint soldered with rosin flux does not require acid washing?
> > [!success]- Answer
> > Muriatic acid is a corrosive inorganic flux; any residue left on the joint continues reacting with moisture in the air to eat and corrode the base metal. Rosin is a non-corrosive organic flux that turns inert once cooled, so it does not corrode fine copper conductors.

> [!question]- 2. An oxy-acetylene weld joins a $6\text{ ft}$ seam in a $3/8\text{ in.}$ steel plate at $9\text{ ft}^3/\text{ft}$ of oxygen and $7\text{ ft}^3/\text{ft}$ of acetylene. Find the total combined gas consumption in $\text{ft}^3$ and $\text{m}^3$.
> > [!success]- Answer
> > $V_{\text{total}} = (9 + 7)(6) = \mathbf{96.0\text{ ft}^3}$. Converting to SI: $96.0 \times 0.028317 = \mathbf{2.72\text{ m}^3}$.

> [!question]- 3. Decode the SMAW electrode `E6010` and state its recommended polarity.
> > [!success]- Answer
> > `E` = arc welding electrode; `60` = $60\text{ ksi}$ ($60{,}000\text{ psi}$) minimum weld tensile strength; `1` = all welding positions (flat, horizontal, vertical, overhead); `0` = high-cellulose sodium flux coating used on **DCEP (reverse polarity)** for deep penetration.

> [!question]- 4. A $2.0\text{ mm}$ thick steel sheet is bent $90^\circ$ to an inside radius $R = 4.0\text{ mm}$ with $K = 0.40$ to form flanges of outside lengths $A = 60.0\text{ mm}$ and $B = 40.0\text{ mm}$. Compute $BA$, $OSSB$, $BD$, and the flat blank length $L_{\text{flat}}$.
> > [!success]- Answer
> > $BA = \frac{\pi}{2}(4.0 + 0.40 \times 2.0) = \mathbf{7.54\text{ mm}}$; $OSSB = R + t = \mathbf{6.00\text{ mm}}$; $BD = 2(6.00) - 7.54 = \mathbf{4.46\text{ mm}}$; $L_{\text{flat}} = 60.0 + 40.0 - 4.46 = \mathbf{95.54\text{ mm}}$.

> [!question]- 5. A $24\text{ mm}$ diameter mild-steel rod is hot-upset to form a $40\text{ mm}$ diameter cylindrical boss $20\text{ mm}$ tall. Neglecting scale loss, what length of the $24\text{ mm}$ rod is consumed in forming the boss?
> > [!success]- Answer
> > By volume conservation, $\frac{\pi}{4}(24)^2 L = \frac{\pi}{4}(40)^2 (20) \implies L = 20 \times (40/24)^2 = \mathbf{55.56\text{ mm}}$.

> [!question]- 6. An aluminum casting (shrinkage allowance $13\text{ mm/m}$) has a finished length of $250\text{ mm}$ with $2.5\text{ mm}$ machining allowance on each end. What length should the wood pattern be built to?
> > [!success]- Answer
> > Rough casting length $= 250 + 2(2.5) = 255.0\text{ mm}$. Applying $1.3\%$ shrinkage: $L_{\text{pat}} = 255.0(1 + 0.013) = \mathbf{258.32\text{ mm}}$.

> [!question]- 7. Match each shop tool to its primary job: (a) half-moon stake, (b) funnel stake, (c) top and bottom swages, (d) pritchel hole, (e) sweep pattern.
> > [!success]- Answer
> > (a) Working edges and flanges on circular discs; (b) forming conical sheet-metal parts; (c) sizing round forged rods and removing bends/hammer marks; (d) round anvil hole clearing the punch and slug during hot punching; (e) molding large symmetrical castings (bells, kettles, wheels) by rotating a board around a spindle.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Capillary Lap Joint & Brazing/Soldering Sizing
- **Spot it:** Keywords `brazing`, `soldering`, `overlap length`, `shear stress`, `capillary`, `copper tube`, `450 °C` or `425 °C`.
- **3-Minute Steps:**
  1. Compute required shear area $A_s = F / \tau_{\text{allow}}$.
  2. Divide by width $w$ (flat strip) or circumference $\pi D$ (tube sleeve) to get $L$.
  3. Check against $L \ge 3t$ if wall thickness $t$ is specified.
- **Traps & conventions:** AWS A3.0 puts the soldering-brazing boundary at **$450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$)**; PSME Code 2008 / Llovido cites **$425\ ^\circ\text{C}$ ($800\ ^\circ\text{F}$)**. Base metals never melt in either process.
- **Sanity check:** Typical bench lap overlaps run $3\text{ to }15\text{ mm}$; joint clearances run $0.025\text{ to }0.20\text{ mm}$.

### Pattern 2: Oxy-Acetylene Cutting Time, Gas Consumption & SMAW Heat Input
- **Spot it:** Keywords `oxyacetylene`, `lengthwise`, `cu. ft/ft`, `combined gas consumption`, `SMAW`, `heat input`, `E7018`.
- **3-Minute Steps:**
  1. For cutting time, convert plate length $L$ (longer side for "lengthwise") to match speed units ($1\text{ ft} = 304.8\text{ mm}$) and compute $t = L / v$.
  2. For gas consumption, sum rates $(V_o + V_a)$ and multiply by seam length $L$; multiply by $0.028317$ if $\text{m}^3$ is requested.
  3. For SMAW heat input, convert travel speed to $\text{mm/s}$ and compute $H_{\text{net}} = \eta V I / v$.
- **Traps & conventions:** Mixing up `ft` and `in.` or cutting across the width instead of the length; forgetting to convert $\text{mm/min}$ to $\text{mm/s}$ in $H_{\text{net}}$.
- **Sanity check:** Combined gas consumption for $3/8\text{ in.}$ steel is roughly $16\text{ ft}^3/\text{ft}$; typical SMAW heat input is $0.5\text{ to }2.5\text{ kJ/mm}$.

### Pattern 3: Sheet-Metal Bend Allowance, Bend Deduction & Seam Blanks
- **Spot it:** Keywords `bend allowance`, `K-factor`, `setback`, `bend deduction`, `flat length`, `wired edge`, `grooved seam`.
- **3-Minute Steps:**
  1. Confirm $\theta$ is the **bend angle** (angle bent from flat, equal to $180^\circ$ minus the included angle).
  2. Compute $BA = \frac{\pi}{180}\theta(R + Kt)$, $OSSB = (R+t)\tan(\theta/2)$, and $BD = 2\,OSSB - BA$.
  3. Sum outside flange lengths and subtract $\sum BD$ to obtain $L_{\text{flat}}$. For cylinders/cans, add $3W$ for grooved seam and $2.5\,d_w$ for wired edge.
- **Traps & conventions:** Using included angle instead of bend angle, or adding $BD$ instead of subtracting it.
- **Sanity check:** $L_{\text{flat}}$ is always **less** than the sum of outside flange lengths.

### Pattern 4: Hand-Forging Constant-Volume Stock Length
- **Spot it:** Keywords `upset`, `draw out`, `forging`, `billet`, `scale loss`, `starting length`.
- **3-Minute Steps:**
  1. Compute the final volume $V_{\text{final}}$ of the forged section.
  2. Multiply by $k_s = 1 + (\text{scale loss }\%)$ if a scale loss is stated.
  3. Divide by the starting bar cross-section $A_1$ to get consumed length $L_1$, then add any unforged shank length.
- **Traps & conventions:** Forgetting to add the un-upset shank length back to the consumed head length, or mixing diameter and radius in $\frac{\pi}{4}d^2$.
- **Sanity check:** Upsetting shortens length ($L_1 > h_{\text{head}}$); drawing out lengthens the bar ($L_2 > L_1$).

### Pattern 5: Patternmaking Allowances & Wood-Sawing Time
- **Spot it:** Keywords `pattern`, `shrinkage allowance`, `machining allowance`, `draft`, `core box`, `saw advancing`.
- **3-Minute Steps:**
  1. Add $2m$ to external dimensions (and height if both ends are machined) and **subtract** $2m$ from internal cored bores.
  2. Multiply every rough dimension by $(1 + s)$ (where $s = \text{mm/m} \div 1000$).
  3. Add external draft $\Delta D = 2 H_{\text{pat}} \tan\alpha$ toward the parting plane.
- **Traps & conventions:** Adding machining stock to an internal bore instead of subtracting it; cast-steel shrinkage split ($1/4\text{ in./ft}$ Starrett vs. $3/16\text{ in./ft}$ older handbooks).
- **Sanity check:** Pattern external dimensions are always larger than finished dimensions; a cored bore pattern (core box) starts smaller than the finished bore before shrinkage is applied.

## Appendix A. Formula Sheet

| Quantity | Formula | Symbols & Units |
|---|---|---|
| **Capillary lap shear overlap (flat)** | $L = \dfrac{F}{\tau_{\text{allow}}\,w}$ | $F$ load ($\text{N}$), $\tau_{\text{allow}}$ ($\text{MPa}$), $w$ width ($\text{mm}$) |
| **Capillary lap shear overlap (tube)** | $L = \dfrac{F}{\pi D\,\tau_{\text{allow}}}$, check $L \ge 3t$ | $D$ tube OD ($\text{mm}$), $t$ wall thickness ($\text{mm}$) |
| **Oxy-acetylene gas consumption** | $V_{\text{total}} = (V_o + V_a)\,L$ | $V_o, V_a$ ($\text{ft}^3/\text{ft}$), $L$ seam length ($\text{ft}$); $1\text{ ft}^3 = 0.028317\text{ m}^3$ |
| **Oxy-fuel cutting / welding time** | $t = \dfrac{L}{v}$ | $L$ cut length ($\text{mm}$), $v$ travel speed ($\text{mm/min}$ or $\text{mm/s}$) |
| **SMAW net linear heat input** | $H_{\text{net}} = \dfrac{\eta\,V\,I}{v}$ | $\eta$ efficiency ($0.75\text{ to }0.85$), $V$ ($\text{V}$), $I$ ($\text{A}$), $v$ ($\text{mm/s}$) |
| **Grooved seam & wired-edge blank** | $\text{Seam} = 3W, \quad \text{Wire} = 2.5\,d_w$ | $W$ finished seam width ($\text{mm}$), $d_w$ wire diameter ($\text{mm}$) |
| **Sheet-metal bend allowance** | $BA = \dfrac{\pi}{180}\,\theta\,(R + K\,t)$ | $\theta$ bend angle ($^\circ$), $R$ inside radius, $t$ thickness, $K$ factor |
| **Outside setback & bend deduction** | $OSSB = (R + t)\tan\!\left(\dfrac{\theta}{2}\right), \quad BD = 2\,OSSB - BA$ | $OSSB, BD$ ($\text{mm}$ or $\text{in.}$) |
| **Multi-bend flat blank length** | $L_{\text{flat}} = \sum L_i - \sum BD_j$ | $L_i$ outside mold-line lengths ($\text{mm}$) |
| **Forging volume conservation** | $A_1 L_1 = k_s\,A_2 L_2$ | $A$ cross-section ($\text{mm}^2$), $k_s = 1 + \text{scale loss}$ |
| **Pattern rough & shrink sizing** | $\text{OD}_{\text{pat}} = (\text{OD}_{\text{fin}} + 2m)(1 + s), \quad \text{ID}_{\text{core}} = (\text{ID}_{\text{fin}} - 2m)(1 + s)$ | $m$ machining per face ($\text{mm}$), $s$ linear shrinkage |
| **Pattern external draft** | $\Delta\text{OD}_{\text{draft}} = 2\,H_{\text{pat}}\tan\alpha$ | $H_{\text{pat}}$ pattern height ($\text{mm}$), $\alpha$ draft angle ($^\circ$) |

## Appendix B. Board Traps and Conventions

1. **Soldering vs. brazing temperature cutoff (convention split):** AWS A3.0 and ISO 857-2 define the boundary at **$450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$)**, while PSME Code 2008 Ch. 14 and Llovido cite **$425\ ^\circ\text{C}$ ($800\ ^\circ\text{F}$)**. Recognize both values and check the wording of the board item.
2. **Muriatic acid flux corrosion:** if muriatic acid ($\text{HCl}$) or zinc chloride is used for soft soldering, the joint must be washed and neutralized thoroughly right away so remaining acid does not eat the metal.
3. **Acetylene pressure and fittings:** free acetylene becomes unstable above **$15\text{ psig}$ ($103\text{ kPa}$)**. Acetylene hoses are **red** with **left-hand notched nuts**; oxygen hoses are **green** with **right-hand threads** and must never contact oil or grease.
4. **Oxy-fuel cutting limits:** OFC oxidizes carbon steel at its kindling temperature ($\approx 815\text{ to }870\ ^\circ\text{C}$); it **cannot** cleanly cut stainless steel, cast iron, or aluminum because their refractory oxides melt above the base metal.
5. **Sheet-metal gauge direction and system:** higher gauge number means **thinner** sheet; MSG/USS applies to ferrous sheets while B&S/AWG applies to non-ferrous sheets.
6. **Sheet-metal drawing vs. flat layout:** the draughtsman provides the **finished component dimensions** on the drawing; the fabricator develops the flat pattern with seam and bend allowances.
7. **Bend angle vs. included angle:** in $BA$ and $OSSB$, $\theta$ is the angle bent through from flat ($180^\circ - \text{included angle}$). For a $60^\circ$ bend, $\theta/2 = 30^\circ$, not $60^\circ$.
8. **Mallet vs. steel hammer on sheet metal:** use a wooden, rawhide, or rubber **mallet** in sheet-metal work so thin sheet is not dented or stretched.
9. **Cast iron cannot be forged:** cast iron breaks and crumbles if heated and hammered on an anvil.
10. **Hardy hole vs. pritchel hole:** the **hardy hole** is **square** (prevents bottom tools from rotating); the **pritchel hole** is **round** (punch clearance).
11. **Cast-steel shrinkage allowance (convention split):** Starrett and several US references list **$1/4\text{ in./ft}$ ($20.8\text{ mm/m}$)**, while older machinists' handbooks list **$3/16\text{ in./ft}$ ($15.6\text{ mm/m}$)**. Check casting restraint and answer choices before selecting.
12. **Internal bore machining allowance:** subtract $2m$ from cored bore diameters (leaving extra metal inside the hole to be bored out later), rather than adding $2m$.
13. **Shake (rapping) allowance sign:** shake allowance is the **only negative pattern allowance**; all others add stock or counter-camber.
14. **Woodworking tool classification:** a **band saw** is a machine (power) saw, not a hand cutting tool; a **carpenter's vise** and **C-clamp** are holding tools rather than cutting or boring tools.

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Chapters / Pages | Pack Sections |
|---|---|---|
| Hajra Choudhury, *Elements of Workshop Technology*, Vol. 1 | Ch. 2 (Carpentry), Ch. 5 (Foundry & Patternmaking), Ch. 10 (Forging), Ch. 15 (Sheet Metal), Ch. 17 (Welding) | Sections 1 to 6 |
| Chapman, *Workshop Technology*, Part 1 | Ch. 5 (Forging), Ch. 7 (Sheet Metal & Soldering) | Sections 1, 3, 5 |
| Krar, Gill & Smid, *Technology of Machine Tools* (8th ed.) | Sec. 1 (Shop Safety), Sec. 5 (Benchwork & Snips) | Sections 2, 3 |
| *Machinery's Handbook* (31st ed.) | Sheet Gauges, Bend Allowance/Deduction, Brazing Lap Design | Sections 1, 3, 4, Worked Examples 1, 4 |
| Groover, *Fundamentals of Modern Manufacturing* | Ch. 11 (Metal Casting), Ch. 20 (Sheet Metalworking), Ch. 30-31 (Welding, Brazing & Soldering) | Sections 1, 2, 4, 6 |
| Kalpakjian & Schmid, *Manufacturing Engineering and Technology* | Ch. 11 (Casting), Ch. 16 (Sheet Forming), Ch. 30 & 32 (Joining) | Sections 1, 2, 4, 6 |
| Llovido, *Machine Design Reviewer (Lecture)* | Sec. W / PSME Code 2008 Ch. 14 (pp. 100-103) | Sections 1.1, 2.3, 5.3 |
| AERC Handouts, Day 25 | Machine Shop: Oxy-Acetylene Welding (pp. 5-6) | Section 2.2, Worked Example 2 |

### Figure Specifications (`Images/`)

All six figures are stored as `.webp` files in `Images/`:

| Filename | Section | Content |
|---|---|---|
| `wj-01-capillary-soldering-brazing.webp` | Section 1.1 | (a) Brazed joint shear strength vs. joint clearance ($0.025\text{ to }0.20\text{ mm}$ optimal zone); (b) Capillary lap/sweat joint, wiped lead-pipe joint, and V-groove braze weld |
| `wj-02-oxyacetylene-rig-and-smaw.webp` | Section 2.1 | (a) Oxy-acetylene cylinder station, $15\text{ psig}$ acetylene limit, hose colors/threads, and flashback arrestors; (b) SMAW arc zone and DCEP vs. DCEN polarity |
| `wj-03-sheet-metal-stakes-and-seams.webp` | Section 3.3 | (a) Sheet-metal bench stakes (blowhorn, half-moon, funnel, hatchet); (b) Edge treatments (single hem, double hem, wired edge) and mechanical seams (grooved, Pittsburgh lock, double seam) |
| `wj-04-sheet-bending-geometry.webp` | Section 4.2 | (a) General-angle bend cross-section showing neutral-axis shift $Kt$, $BA$, and $OSSB$; (b) Multi-bend bracket and developed flat pattern for Worked Example 4 |
| `wj-05-anvil-and-forging-ops.webp` | Section 5.2 | (a) Labeled blacksmith's anvil anatomy (horn, step, face, hardy hole, pritchel hole); (b) Hand-forging operations (upsetting, drawing out, swaging, punching/drifting) |
| `wj-06-pattern-and-greensand-mold.webp` | Section 6.2 | (a) Split wood pattern with dowel pins, draft taper, and core prints; (b) Bench green-sand mold cross-section with cope, drag, gating system, core, riser, and vents |

[^brazing-cutoff]: AWS A3.0 and ISO 857-2 set the soldering-brazing threshold at **$450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$)**, whereas older US texts and PSME Code 2008 Ch. 14 *(Llovido Sec. W, p. 100)* cite **$425\ ^\circ\text{C}$ ($800\ ^\circ\text{F}$)**. Both appear in Philippine ME board questions; use $450\ ^\circ\text{C}$ as the current international standard and $425\ ^\circ\text{C}$ when a question explicitly references PSME Code 2008.

[^cast-steel-shrink]: Cast-steel pattern shrinkage allowance differs across references: Starrett and several US foundry manuals cite **$1/4\text{ in./ft}$ ($20.8\text{ mm/m}$)**, whereas older machinists' handbooks cite **$3/16\text{ in./ft}$ ($15.6\text{ mm/m}$)**, and heavily cored steel castings drop to $0.155\text{ to }0.19\text{ in./ft}$ due to mold restraint.
