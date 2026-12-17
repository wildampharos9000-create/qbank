---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Workshop Theory and Practice
topic: "Tool Sharpening, Drill-Point Grinding, and Hand-Tool Restoration (optional)"
subtopic:
  - Cutting-Edge Physics, Abrasive Wheels & Bench Grinder Safety
  - Twist Drill Anatomy & Offhand Drill-Point Grinding
  - Sharpening Hand Tools & Bench Honing Stones
  - Single-Point HSS Lathe & Shaper Toolbit Grinding
  - Rust Removal Chemistry & Electrolytic Derusting
  - Hand-Tool Restoration, Re-Handling & Corrosion Prevention
concepts:
  - orthogonal cutting-edge angles (rake, wedge, clearance) and temper-color softening
  - ANSI B74.13 grinding wheel marking system (abrasive, grit, grade, structure, bond)
  - OSHA 29 CFR 1910.215 bench grinder clearances, ring test, and maximum peripheral speed
  - twist drill point angles (118 and 135 deg), lip relief, chisel-edge angle, and DIN 1412 Form C split point
  - unequal lip length hole-oversizing mechanics and brass zero-rake lip dubbing
  - cold chisel bevel angles, convex crown, mushroomed head dressing, and parallel screwdriver tips
  - bench sharpening stones (India, Crystolon, Arkansas, waterstones, diamond), hollow-grind depth, and micro-bevels
  - ASA 7-element single-point HSS tool signature and 60-degree threading bit center-gauge check
  - iron oxide rust states, chelation, hydrogen embrittlement, and electrolytic derusting polarity
  - Faraday's law of electrolysis for oxide reduction and hexavalent chromium anode hazard
  - cast-iron plane sole lapping, hickory/ash handle grain orientation, cross-wedging, and VCI storage
sources:
  - "Krar, Gill & Smid, Technology of Machine Tools, 8th ed., Sec. 5, 6, 13"
  - "Oberg et al., Machinery's Handbook, 31st ed. (Grinding Wheels, Twist Drills, Single-Point Tools, Heat Treating)"
  - "Chapman, Workshop Technology, Part 1, Ch. 3, 4, 8"
  - "Hajra Choudhury, Elements of Workshop Technology, Vol. 1 & 2 (Tool Grinding, Drills, Abrasives)"
  - "OSHA 29 CFR 1910.215 (Abrasive Wheel Machinery) & ANSI B74.13 (Grinding Wheel Markings)"
  - "DIN 1412 / ASME B94.11M (Twist Drill Point Geometry)"
  - "ASM Handbook, Vol. 4 & 13A (Tool Steel Tempering & Corrosion / Rust Removal)"
status: unread
board-subject: MD
tags:
  - workshop-theory-and-practice
  - tool-sharpening
  - drill-point-grinding
  - hand-tool-restoration
  - optional-topic
  - reading-pack
semester: 2nd Year - 2nd Semester
needs:
  - "[[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]]"
---
# Tool Sharpening, Drill-Point Grinding, and Hand-Tool Restoration (optional)

> [!abstract] Overview
> - **Section 1** builds the physics of a sharp edge ($\alpha + \beta + \gamma = 90^\circ$), explains carbon-steel temper colors versus high-speed steel (HSS) red hardness, decodes the ANSI B74.13 grinding wheel marking system, and covers OSHA 29 CFR 1910.215 bench grinder clearances and wheel surface speeds (Worked Example 1).
> - **Section 2** covers **twist drill anatomy and offhand point grinding**: $118^\circ$ versus $135^\circ$ point angles, lip relief, chisel-edge geometry, hole-oversizing mechanics from unequal lip lengths ($\Delta D = \Delta L \sin\kappa$), DIN 1412 Form C split-point web thinning, and zero-rake lip dubbing for brass (Worked Example 2).
> - **Section 3** treats **sharpening bench hand tools and honing on stones**: cold chisel bevels and mushroomed-head dressing, parallel slotted screwdriver tips, flat hand scrapers, tin snips, oilstones versus waterstones and diamond plates, hollow-grind concavity geometry, and micro-bevels (Worked Example 3).
> - **Section 4** develops **single-point HSS lathe and shaper toolbit grinding**: the 7-element ASA tool signature ($\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$), material-specific angles, offhand grinding sequence, and $60^\circ$ threading-bit verification with a center gauge and helix-angle relief compensation (Worked Example 4).
> - **Section 5** examines **rust removal chemistry and electrolytic derusting**: iron oxide states, mechanical versus acid versus neutral chelation methods, hydrogen embrittlement risks on hardened steel, and electrolytic tank setup with Faraday's law and the stainless-steel anode hazard (Worked Example 5).
> - **Section 6** covers **mechanical restoration, wooden handle re-hanging, and storage**: freeing seized bench vises, lapping cast-iron plane soles flat on granite plates, hickory/ash grain alignment and cross-wedging for hammers, and oil, wax, and VCI corrosion barriers.
> - **Section 7** provides seven folded self-checks, followed by the **Board-Exam Solving Guide (Under 3 Minutes)** and Appendices A through C.

**Sources.** Krar, Gill & Smid, *Technology of Machine Tools* (8th ed., Sections 5, 6, and 13), cited as *(Krar Sec. n)*; Oberg et al., *Machinery's Handbook* (31st ed., Grinding Wheels, Twist Drills, Single-Point Tools, and Tool Steel Tempering sections), cited as *(Machinery's Handbook)*; Chapman, *Workshop Technology* (Part 1, Chapters 3, 4, and 8), cited as *(Chapman Pt. 1, Ch. n)*; Hajra Choudhury, *Elements of Workshop Technology* (Vol. 1 and 2), cited as *(Hajra Choudhury Vol. n)*; OSHA 29 CFR 1910.215 and ANSI B74.13, cited as *(OSHA 1910.215)* and *(ANSI B74.13)*; DIN 1412 and ASME B94.11M, cited as *(DIN 1412)*; and ASM Handbook, Vols. 4 and 13A, cited as *(ASM Vol. n)*.

**How to read this pack.** Sections 1.3, 2.3, 3.3, 4.1 to 4.3, and 5.2 pair bench mechanics with direct calculations (wheel peripheral speed, drill hole oversizing, point cone length, hollow-grind concavity depth, tool-signature wedge angles, thread-tool helix compensation, and Faraday electrolysis rates). Sections 1.1 to 1.2, 2.1 to 2.2, 3.1 to 3.2, 5.1, and 6 build the physical failure mechanisms, safety limits, and shop practices tested in workshop practice and machine shop problems.

**Assumed background.** Surface-plate flatness, bench lapping, hand scrapers, cold chisel classification, and blind-hole drill cone allowances from [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]] and [[Hand tools & bench work]]; unit conversions from [[Units, Dimensions, Conversions, and Measurement]]. Powered lathe turning, cylindrical grinding, and tool wear life curves continue in [[Machine tools & operations]].

## 1. Cutting-edge physics, abrasive wheels, and bench grinder safety

A dull chisel or drill bit sitting on a shop bench looks nearly identical to a sharp one from arm's length, yet under a magnifier its apex has rounded from a sub-micrometer intersection of two planes into a flat wear land. When a machinist forces that rounded edge into steel, the metal stops shearing cleanly into a chip and begins ploughing and rubbing under high normal pressure. Friction heats the contact zone within seconds, softens the hardened steel at the tip, and ruins both the tool and the workpiece finish. *(Krar Sec. 5; Chapman Pt. 1, Ch. 8)*

> [!tip] Quick fact
> - **Fundamental cutting-edge identity:** In orthogonal cutting, the rake angle $\alpha$, wedge (lip) angle $\beta$, and clearance (relief) angle $\gamma$ always satisfy $\alpha + \beta + \gamma = 90^\circ$. *(Hajra Choudhury Vol. 2; Krar Sec. 6)*
> - **OSHA bench grinder gaps:** Keep the **work rest** within **$1/8\text{ in.}$ ($3\text{ mm}$)** of the wheel face and the upper **tongue guard** within **$1/4\text{ in.}$ ($6\text{ mm}$)** of the wheel periphery. *(OSHA 1910.215)*
> - **Grinding wheel hardness rule:** Grind **hard** tool steels with a **soft-grade** wheel (open, friable grains that shed when dull) and **soft** ductile metals with a **hard-grade** wheel. *(ANSI B74.13; Machinery's Handbook, 31st ed., p. 1289)*

### 1.1 Edge geometry and thermal softening (temper colors vs. red hardness)

Every cutting edge is a steel wedge defined by three angles measured in a plane perpendicular to the edge: the **rake angle** $\alpha$ (inclination of the chip-flowing face from the normal to the cut surface), the **wedge angle** $\beta$ (the solid metal included between the rake face and the flank), and the **clearance (relief) angle** $\gamma$ (the gap between the tool flank and the freshly cut workpiece surface). Because the workpiece surface and its normal form a $90^\circ$ right angle, these three angles sum to $90^\circ$:

$$\alpha + \beta + \gamma = 90^\circ$$

Increasing $\alpha$ reduces cutting force and power by making the chip shear more easily, while increasing $\gamma$ prevents the tool flank from rubbing on the machined surface. Both increases subtract directly from the wedge angle $\beta$, thinning the metal that conducts heat away from the apex and supports impact loads. Soft, ductile metals like aluminum accept large rake and relief angles (small $\beta$), whereas brittle or hard materials like cast iron and hardened steel require a thick, blunt wedge $\beta$ with small or zero rake to prevent micro-chipping. *(Chapman Pt. 1, Ch. 8; Machinery's Handbook)*

![[ts-01-edge-geometry-and-bench-grinder.webp|480]]
*(a) Orthogonal cutting-edge angles satisfying $\alpha + \beta + \gamma = 90^\circ$; (b) Bench grinder guard enclosure, $D/3$ flange ratio, $1/8\text{ in.}$ work-rest gap, and $1/4\text{ in.}$ tongue-guard clearance. (OSHA 1910.215; Krar Sec. 5.)*

The second constraint during sharpening is **grinding heat**. A dry abrasive grain sliding at $30\text{ m/s}$ generates localized flash temperatures exceeding $800^\circ\text{C}$ if the tool is pressed heavily against a glazed wheel. On polished steel, thin iron-oxide interference films form at predictable temperatures called **temper colors**:

| Oxide Temper Color | Approx. Temperature ($^\circ\text{C}$) | Approx. Temperature ($^\circ\text{F}$) | Typical Plain-Carbon Tool Service |
|---|---|---|---|
| **Pale yellow / light straw** | $220\text{ to }230$ | $430\text{ to }450$ | Hand scrapers, scribers, razor-edge cutters |
| **Dark straw / golden** | $240\text{ to }245$ | $460\text{ to }475$ | Carbon twist drills, reamers, taps, dies |
| **Brown / bronze** | $250\text{ to }260$ | $480\text{ to }500$ | Wood chisels, punches, shears |
| **Purple / violet** | $270\text{ to }285$ | $520\text{ to }545$ | Cold chisels, axes, impact drift punches |
| **Bright to dark blue** | $290\text{ to }310$ | $555\text{ to }590$ | Screwdrivers, springs, wood saws |

*(Machinery's Handbook; ASM Vol. 4)*

Plain high-carbon tool steel (such as W1 or 1095) loses its working martensitic hardness permanently if the apex turns blue (above roughly $290^\circ\text{C}$) during grinding. Dip carbon-steel chisels, punches, and woodworking irons into clean water every few seconds to keep the edge cool enough to touch with bare fingers. By contrast, **high-speed steel (HSS)** such as M2 or M42 contains tungsten, molybdenum, vanadium, and cobalt carbides that retain **red hardness** up to $550\text{ to }600^\circ\text{C}$. While HSS resists temper softening far better than carbon steel, plunging a glowing-hot HSS bit or a brazed carbide tip into cold water causes severe thermal shock and microscopic surface craze cracks that chip off during the first cut. Grind HSS with light pressure and cool it in air, or dip it frequently before it gets hot enough to steam. *(ASM Vol. 4; Krar Sec. 13)*

### 1.2 Grinding wheel selection, ANSI B74.13 markings, and wheel dressing

A grinding wheel consists of thousands of sharp abrasive grains held together by a bonding matrix with controlled air pores (structure) for chip clearance. Under **ANSI B74.13** (aligned with ISO 525), a standard 5-position alphanumeric code printed on the wheel blotter specifies every mechanical property of the wheel:

> [!info] ANSI B74.13 Grinding Wheel Marking System
> Example specification: **`A 60 K 8 V`** (or with manufacturer prefix/suffix: `38A 60-K8VBE`).
> 1. **Abrasive type (`A` or `C`):** `A` = aluminum oxide ($\text{Al}_2\text{O}_3$, tough blocky grains for steel, HSS, and ferritic irons); `WA` or `38A` = friable white aluminum oxide (runs cooler on hardened tool steels); `C` = silicon carbide ($\text{SiC}$, sharper and more brittle, for cast iron, brass, aluminum, and `GC` green silicon carbide for cemented carbide).
> 2. **Grit size (`36`, `60`, `80`, `120`):** Mesh count per linear inch of sieve; $24\text{ to }36$ is coarse (fast rough shaping of chisels and lathe bits), $60\text{ to }80$ is medium-fine (finishing drill points and toolbits), and $100+$ is fine.
> 3. **Grade (`A` through `Z`):** Bond strength holding the grains, from `A` (very soft) through `I–P` (medium) to `Z` (very hard).
> 4. **Structure (`1` through `16`):** Grain spacing, from `1` (dense) to `16` (very open pores for cool grinding and soft gummy metals).
> 5. **Bond type (`V`, `B`, `R`, `E`, `S`):** `V` = vitrified (ceramic glass, rigid, unaffected by water/oil, standard for bench grinders); `B` = resinoid (organic resin, tough, high-speed cutoff and snagging wheels); `R` = rubber; `E` = shellac; `S` = silicate.
>
> *(ANSI B74.13; Machinery's Handbook, 31st ed., p. 1289)*

The grade choice follows an inverse mechanical rule that catches many students off guard: **hard workpiece materials require a soft-grade wheel**, and **soft workpiece materials require a hard-grade wheel**. On hardened HSS or tool steel, abrasive grains dull quickly; a soft bond (`H` to `K`) lets those dulled grains fracture free under rising grinding force so fresh sharp points appear automatically (**self-sharpening**). A hard-grade wheel holds dull flat grains against hardened steel, which produces rubbing, glazing, and burned edges. On soft mild steel, grains stay sharp much longer, so a harder bond (`M` to `P`) prevents the wheel from wearing away wastefully before each grain finishes its work. *(Krar Sec. 13; Machinery's Handbook)*

Two distinct maintenance operations keep a bench wheel cutting cool and true:
- **Truing** restores concentricity and a flat, square peripheral face (eliminating out-of-round wobble or deep grooves worn by drill grinding), usually performed with a rigid **single-point diamond dresser** or multi-point diamond cluster supported squarely on the work rest.
- **Dressing** cleans metal particles clogged in the pores (**loading**) and fractures dulled, shiny grains (**glazing**) to re-expose sharp abrasive edges, performed with a star-wheel mechanical dresser, silicon-carbide dressing stick, or diamond nib. *(Krar Sec. 13)*

### 1.3 Bench grinder safety, ring testing, and peripheral wheel speed

A vitrified grinding wheel is a brittle ceramic disk spinning at high rotational speed. Centrifugal tensile stress in the rim scales with the square of the peripheral velocity ($V^2$), so an invisible internal hairline crack or an overspeed motor can burst the wheel violently into projectiles. Before mounting any vitrified wheel, perform a **ring test**: suspend the dry, clean wheel through its arbor hole on a finger or wooden dowel and tap it gently $45^\circ$ on either side of the vertical centerline with a non-metallic handle (wood or plastic screwdriver handle). A sound vitrified wheel emits a clear metallic ring; a cracked wheel gives a dead thud and must be discarded immediately. *(OSHA 1910.215; Krar Sec. 13)*

Mount the wheel with compressible paper **blotters** on both sides between matched recessed steel **flanges** whose diameter is at least **$1/3$ of the wheel diameter** ($D_{\text{flange}} \ge D/3$). Tighten the spindle nut just enough to hold the wheel firmly without crushing the ceramic hub. Never grind on the side face of a straight Type 1 wheel unless the wheel is explicitly rated for side grinding, because lateral pressure bends the thin disk and cracks it. *(OSHA 1910.215)*

The peripheral surface speed $V$ of a wheel of diameter $D$ spinning at rotational speed $N$ (in rpm) is:

$$V = \frac{\pi D N}{60} \quad (\text{SI: } D\text{ in m, } V\text{ in m/s}) \qquad\text{or}\qquad V_{\text{SFPM}} = \frac{\pi D_{\text{in}} N}{12} \quad (\text{US: } D_{\text{in}}\text{ in in., } V\text{ in ft/min})$$

Solving for the maximum permissible spindle speed $N_{\max}$ from the wheel's maximum rated surface speed $V_{\max}$ (typically $30\text{ to }35\text{ m/s}$, or $6{,}000\text{ to }6{,}500\text{ SFPM}$ for standard vitrified bench wheels):

$$N_{\max} = \frac{60\,V_{\max}}{\pi D}$$

Never mount a wheel whose printed maximum RPM rating is lower than the grinder's no-load spindle RPM. *(OSHA 1910.215; Machinery's Handbook)*

> [!example] Worked Example 1. Bench Grinder Wheel Speed, Flange Check, and Edge Angles
> A workshop receives a new $200\text{ mm}$ diameter vitrified aluminum-oxide wheel (`WA 60 J 8 V`) rated for a maximum peripheral speed of $V_{\max} = 35\text{ m/s}$. Two bench grinders are available: Grinder A runs at $2{,}950\text{ rpm}$ and Grinder B runs at $3{,}450\text{ rpm}$.
> (a) Determine the maximum safe RPM for this wheel and state which grinder(s) can safely run it.
> (b) Calculate the minimum OSHA flange diameter for this $200\text{ mm}$ wheel.
> (c) If an HSS cutting edge is ground with a rake angle $\alpha = 12^\circ$ and a clearance angle $\gamma = 8^\circ$, determine the resulting wedge angle $\beta$.
>
> **Basis:** Standard vitrified wheel peripheral speed formula $V = \pi D N / 60$; OSHA 29 CFR 1910.215 flange rule ($D_{\text{flange}} \ge D/3$); orthogonal cutting-edge identity $\alpha + \beta + \gamma = 90^\circ$.
>
> **Step 1. Maximum safe RPM for the $200\text{ mm}$ wheel.**
> $$N_{\max} = \frac{60\,V_{\max}}{\pi D}$$
> $$N_{\max} = \frac{60 \times 35\text{ m/s}}{\pi \times 0.200\text{ m}} = 3{,}342.25\text{ rpm}$$
>
> **Step 2. Check peripheral speed on Grinder A ($2{,}950\text{ rpm}$) and Grinder B ($3{,}450\text{ rpm}$).**
> $$V_A = \frac{\pi (0.200\text{ m})(2{,}950\text{ rpm})}{60\text{ s/min}} = 30.89\text{ m/s} \quad (< 35\text{ m/s, safe})$$
> $$V_B = \frac{\pi (0.200\text{ m})(3{,}450\text{ rpm})}{60\text{ s/min}} = 36.13\text{ m/s} \quad (> 35\text{ m/s, unsafe})$$
>
> **Step 3. Minimum OSHA flange diameter.**
> $$D_{\text{flange,min}} = \frac{D}{3} = \frac{200\text{ mm}}{3} = 66.67\text{ mm}$$
>
> **Step 4. Cutting-edge wedge angle.**
> $$\beta = 90^\circ - \alpha - \gamma = 90^\circ - 12^\circ - 8^\circ = 70^\circ$$
>
> > [!success] Answer
> > (a) $N_{\max} = 3{,}342\text{ rpm}$; **only Grinder A ($2{,}950\text{ rpm}$, $30.89\text{ m/s}$)** is safe. Grinder B ($3{,}450\text{ rpm}$, $36.13\text{ m/s}$) overspeeds the wheel and must not be used.
> > (b) Minimum flange diameter $D_{\text{flange,min}} = 66.7\text{ mm}$ (with paper blotters on both faces).
> > (c) Wedge angle $\beta = 70^\circ$.

## 2. Twist drill anatomy and offhand drill-point grinding

A standard jobber-length twist drill is a two-flute rotary end-cutting tool that works blind inside a confined hole with almost no room for chips to escape. Two spiral cutting lips shear the bulk of the metal near the outer circumference, while the short central **chisel edge** connecting the two flutes sits directly on the rotational axis where tangential cutting speed is zero. When the drill point wears dull or is ground asymmetrically, the chisel edge refuses to penetrate, thrust force climbs steeply, the drill walks off the center-punch mark, and the finished hole comes out oversized and out-of-round. *(Krar Sec. 6; Machinery's Handbook)*

> [!tip] Quick fact
> - **Standard general-purpose drill point:** **$118^\circ$ included point angle** ($59^\circ$ per side) with **$8^\circ\text{ to }12^\circ$ lip relief (clearance) angle** and **$125^\circ\text{ to }135^\circ$ chisel-edge angle**. *(Krar Sec. 6; Machinery's Handbook)*
> - **Hard steel / stainless drill point:** **$135^\circ$ included point angle** ($67.5^\circ$ per side) with **$6^\circ\text{ to }9^\circ$ lip relief** and a **DIN 1412 Form C split point** for self-centering and lower thrust. *(DIN 1412; Machinery's Handbook)*
> - **Chisel-edge thrust share:** On a conventional unthinned twist drill, the negative-rake chisel edge generates **$50\ \%\text{ to }60\ \%$** of the total axial thrust force. *(Machinery's Handbook; Hajra Choudhury Vol. 2)*

### 2.1 Twist drill point geometry by workpiece material

Four geometric parameters at the drill tip govern cutting performance:
1. **Point angle ($2\kappa$):** The included angle between the two cutting lips. A flatter point ($135^\circ$) shortens the cutting lips, puts more steel behind the outer corners, and enters tough work-hardening alloys faster. A sharper point ($90^\circ\text{ to }100^\circ$) lowers axial thrust and reduces cracking or breakout in plastics, fiber, and soft nonferrous metals.
2. **Lip relief (clearance) angle ($\alpha_r$):** The slope ground behind each cutting lip toward the heel, measured at the outer periphery. Without positive relief, the heel behind the cutting edge rubs on the bottom of the hole and blocks feed. Too much relief weakens the cutting lip so it chips immediately on entry.
3. **Chisel-edge angle:** The angle between the chisel edge and either cutting lip seen in the end view (normally $125^\circ\text{ to }135^\circ$, equivalent to a $45^\circ\text{ to }55^\circ$ web angle). Because this angle emerges directly from the lip relief slope, checking the chisel-edge angle in the end view gives an immediate visual check of whether lip relief is correct: an angle under $120^\circ$ signals insufficient clearance, while an angle above $135^\circ$ signals excessive clearance.
4. **Web thickness:** The central solid spine separating the two flutes. Manufacturers taper the web thicker toward the shank to preserve torsional rigidity; as a drill is reground shorter over its life, the exposed web at the tip grows wider and must be thinned. *(Krar Sec. 6; Chapman Pt. 1, Ch. 8)*

| Workpiece Material | Included Point Angle ($2\kappa$) | Half-Angle ($\kappa$) | Lip Relief Angle ($\alpha_r$) | Point Modification |
|---|---|---|---|---|
| **Mild steel, cast iron (general)** | $118^\circ$ | $59^\circ$ | $8^\circ\text{ to }12^\circ$ | Standard conical relief |
| **Hard alloy / stainless steel** | $135^\circ$ | $67.5^\circ$ | $6^\circ\text{ to }9^\circ$ | Split point (DIN 1412 Form C) |
| **Soft brass, bronze** | $118^\circ$ | $59^\circ$ | $10^\circ\text{ to }12^\circ$ | Zero-rake flattened ("dubbed") lip |
| **Aluminum alloys** | $118^\circ$ (or $135^\circ$) | $59^\circ$ | $12^\circ\text{ to }15^\circ$ | High helix, polished flutes |
| **Plastics, Bakelite, hard rubber** | $90^\circ\text{ to }100^\circ$ | $45^\circ\text{ to }50^\circ$ | $12^\circ\text{ to }15^\circ$ | Zero-rake dubbing prevents grabbing |
| **Wood, fiber, soft copper** | $60^\circ\text{ to }90^\circ$ | $30^\circ\text{ to }45^\circ$ | $12^\circ\text{ to }15^\circ$ | Thin web, sharp outer spurs |

*(Krar Sec. 6; Machinery's Handbook; DIN 1412)*

![[ts-02-drill-point-geometry-and-errors.webp|480]]
*(a) Standard $118^\circ$ twist drill point angles, lip relief, and end-view chisel-edge angle; (b) Hole oversizing ($\Delta D = 2e = \Delta L \sin\kappa$) caused by unequal cutting-lip lengths. (Krar Sec. 6; Chapman Pt. 1, Ch. 8.)*

### 2.2 Offhand drill-point grinding technique and gauge checks

Offhand drill sharpening uses a clean, freshly trued medium-grit aluminum-oxide wheel (`WA 60 J 8 V` or `A 60 K V`) with the work rest set within $3\text{ mm}$ of the wheel face. Hold the drill near the point with the left hand (acting as a pivot on the work rest) and grip the shank with the right hand:

1. **Set the half-point angle ($\kappa = 59^\circ$ for a $118^\circ$ drill):** Present the horizontal cutting lip flat against the wheel face with the drill axis angled $59^\circ$ to the face of the wheel (many shops scribe a $59^\circ$ reference line directly on the work rest).
2. **Generate conical lip relief:** Touch the cutting lip lightly to the wheel just above the wheel centerline, then **drop the shank downward** while rotating the drill slightly clockwise (about $15^\circ\text{ to }20^\circ$) to sweep the flank from the cutting lip back to the heel. Never roll the drill counterclockwise or lift the cutting lip above horizontal, or the clearance becomes negative.
3. **Match the second lip:** Lift straight off, rotate the drill exactly $180^\circ$ without changing hand grip, and take an identical light pass on the opposite lip.
4. **Verify with a drill-point gauge:** Place the drill flute against a $59^\circ$ **drill-point gauge** (graduated scale angled at $59^\circ$ to a straight rule) against a bright background. Confirm zero light gap along the angle bevel and read both lip lengths $L_1$ and $L_2$ directly on the graduated scale. *(Krar Sec. 6; Chapman Pt. 1, Ch. 8)*

### 2.3 Point-grinding errors and hole-oversizing mechanics

Three geometric errors account for nearly all failed hand-ground drills:

- **Equal angles, unequal lip lengths ($L_1 \ne L_2$):** The drill point vertex shifts off the spindle axis by an eccentricity $e$. Because the drill point forces itself into the bottom of the hole along the shifted point axis while the outer margin of the longer lip sweeps a larger circle, the hole enlarges symmetrically to $D_{\text{hole}} = D + 2e$. By right-triangle trigonometry on the half-point angle $\kappa$, a lip-length mismatch $\Delta L = |L_1 - L_2|$ shifts the vertex by $e = \frac{\Delta L}{2}\sin\kappa$, giving a hole diameter oversize of:

$$\Delta D = 2e = \Delta L \sin\kappa$$

  For a standard $118^\circ$ drill ($\sin 59^\circ = 0.8572$), a seemingly tiny $0.5\text{ mm}$ difference in lip length drills a hole $0.43\text{ mm}$ oversize and throws nearly all cutting load onto the longer lip and breaks down its outer corner rapidly. *(Krar Sec. 6; Machinery's Handbook)*
- **Unequal point angles ($\kappa_1 \ne \kappa_2$):** Even if the vertex stays centered, only the lip with the steeper angle (closer to the workpiece surface) contacts the hole bottom first. That single lip carries the entire feed load, pushes the drill sideways against the hole wall, and produces a bell-mouthed, rough, oversized bore.
- **Relief-angle errors:** Zero or negative relief makes the heel rub, squeal, and turn blue with no chip formation; excessive relief ($> 15^\circ$) leaves an unsupported knife-edge lip that chatters and fractures under axial feed. *(Krar Sec. 6)*

In blind-hole tapping (covered in [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]]), the drill point cone length $L_{\text{cone}}$ below the full-diameter cylinder depends directly on the point angle $2\kappa$:

$$L_{\text{cone}} = \frac{D}{2\tan\kappa}$$

Switching from a $118^\circ$ point ($L_{\text{cone}} \approx 0.300\,D$) to a flatter $135^\circ$ point ($L_{\text{cone}} \approx 0.207\,D$) reduces the wasted cone depth at the bottom of a blind hole by roughly $31\ \%$. *(Machinery's Handbook)*

### 2.4 Web thinning, split points (DIN 1412 Form C), and brass lip-dubbing

As repeated regrinding shortens a drill, the thicker web widens the chisel edge. Because the chisel edge has a steep negative rake angle (around $-55^\circ$), it extrudes metal sideways instead of shearing it. As a result, the drill skates across smooth steel and axial thrust doubles. Two remedies restore free cutting:

- **Standard web thinning (DIN 1412 Form A):** Using the rounded corner of a narrow grinding wheel, grind a short, symmetrical flute-front notch along each side of the web at the point until the chisel-edge width returns to roughly $10\ \%\text{ to }12\ \%$ of the drill diameter $D$.
- **Split-point grinding (DIN 1412 Form C):** Grind a steep secondary notch into the back of each heel all the way to the center axis, splitting the chisel edge into two sharp secondary cutting edges that meet at a true geometric point. A Form C split point cuts all the way to the center, cuts axial thrust by $30\ \%\text{ to }50\ \%$, and self-centers on curved or hard steel surfaces without a center punch. *(DIN 1412; Machinery's Handbook)*

When drilling **soft brass, bronze, or acrylic plastic** with a standard high-helix twist drill, the positive flute rake angle ($25^\circ\text{ to }32^\circ$) pulls the drill violently forward into the work as the tip breaks through (**hogging** or **grabbing**), often snapping the drill or ripping the workpiece out of the vise. The bench remedy is **lip flattening (dubbing)**: touch the leading face of each cutting lip lightly against the side corner of a fine wheel or flat oilstone to grind a narrow $0.5\text{ to }1.0\text{ mm}$ flat parallel to the drill axis, creating a **$0^\circ$ rake angle** right at the cutting edge while keeping the flutes intact for chip evacuation. *(Krar Sec. 6; Chapman Pt. 1, Ch. 8)*

> [!example] Worked Example 2. Twist Drill Hole Oversizing and Blind-Hole Cone Reduction
> A machinist offhand-grinds a $12.0\text{ mm}$ diameter HSS twist drill to a standard $118^\circ$ point ($\kappa = 59^\circ$). A check with the drill-point gauge shows both half-angles are $59^\circ$, but lip 1 measures $0.60\text{ mm}$ longer than lip 2 ($\Delta L = 0.60\text{ mm}$).
> (a) Calculate the point eccentricity $e$, the resulting hole oversize $\Delta D$, and the actual drilled hole diameter.
> (b) Compute the point cone length $L_{\text{cone}}$ for a properly centered $12.0\text{ mm}$ drill with a $118^\circ$ point versus a $135^\circ$ point ($\kappa = 67.5^\circ$), and find how much blind-hole depth is saved by switching to $135^\circ$.
>
> **Basis:** Equal-angle, unequal-lip geometry $e = (\Delta L / 2)\sin\kappa$ and $\Delta D = 2e = \Delta L\sin\kappa$; cone length $L_{\text{cone}} = D / (2\tan\kappa)$.
>
> **Step 1. Point eccentricity and hole oversize.**
> $$e = \frac{\Delta L}{2}\sin\kappa = \frac{0.60\text{ mm}}{2}\sin(59^\circ) = 0.30 \times 0.85717 = 0.2572\text{ mm}$$
> $$\Delta D = 2e = 2(0.2572\text{ mm}) = 0.5143\text{ mm}$$
> $$D_{\text{hole}} = D + \Delta D = 12.0\text{ mm} + 0.514\text{ mm} = 12.514\text{ mm}$$
>
> **Step 2. Point cone lengths for $118^\circ$ and $135^\circ$ points.**
> $$L_{\text{cone},118} = \frac{12.0\text{ mm}}{2\tan(59^\circ)} = \frac{12.0}{2 \times 1.66428} = 3.605\text{ mm}$$
> $$L_{\text{cone},135} = \frac{12.0\text{ mm}}{2\tan(67.5^\circ)} = \frac{12.0}{2 \times 2.41421} = 2.485\text{ mm}$$
>
> **Step 3. Depth saved at the bottom of a blind hole.**
> $$\Delta L_{\text{cone}} = 3.605\text{ mm} - 2.485\text{ mm} = 1.120\text{ mm}$$
>
> > [!success] Answer
> > (a) Eccentricity $e = 0.257\text{ mm}$, hole oversize $\Delta D = 0.514\text{ mm}$, giving an oversized hole of **$12.51\text{ mm}$** (well outside a standard clearance tolerance).
> > (b) $L_{\text{cone},118} = 3.61\text{ mm}$ versus $L_{\text{cone},135} = 2.49\text{ mm}$, saving **$1.12\text{ mm}$** of blind-hole cone depth.

## 3. Sharpening bench hand tools: chisels, punches, screwdrivers, scrapers, and shears

Impact tools, layout punches, scraping blades, and sheet-metal shears live at the bench vise (introduced in [[Hand tools & bench work]] and [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]]) and fail in distinct mechanical ways. A cold chisel chips at the corners or mushrooms at the struck head; a slotted screwdriver wears into a slippery taper that cams out of screw slots; a pair of tin snips loses its crisp shearing corner and begins folding thin sheet steel between the blades. Sharpening each tool restores the exact geometry that matches its contact mechanics. *(Krar Sec. 5; Chapman Pt. 1, Ch. 3–4)*

> [!tip] Quick fact
> - **Cold chisel cutting-edge angles:** **$60^\circ$** mild steel, **$65^\circ$** cast iron and cast steel, **$50^\circ$** brass, **$45^\circ$** copper, and **$30^\circ\text{ to }35^\circ$** aluminum or lead. *(Hajra Choudhury Vol. 1, Ch. 16; Krar Sec. 5)*
> - **Mushroomed head rule:** Never strike a cold chisel or punch with a flared (**mushroomed**) head; grind the upset metal back to a smooth **$45^\circ$ chamfer** before use so brittle steel splinters cannot fly off on hammer impact. *(Krar Sec. 1 & 5)*
> - **Tin snips rule:** Sharpen sheet-metal shears **strictly on the outer beveled edge** (typically $80^\circ\text{ to }85^\circ$ included); never grind the flat inner mating faces, which opens a clearance gap between the blades. *(Krar Sec. 5)*

### 3.1 Cold chisels and layout punches

A **flat cold chisel** is forged from medium-high carbon steel ($0.75\ \%\text{ to }0.85\ \%\text{ C}$), hardened and tempered at the cutting end to a purple temper color ($\sim 275^\circ\text{C}$, $54\text{ to }58\text{ HRC}$) while leaving the struck shank softer and tougher so it absorbs hammer blows without shattering. When regrinding the cutting edge on a bench grinder, hold the blade lightly against the wheel and quench frequently in water so the edge never blues. Give a flat cold chisel a **slight convex crown** (about $1\text{ mm}$ higher at the center than at the outer corners) rather than a dead-straight edge. That subtle crown keeps the sharp outer corners from digging into the steel and snapping off under heavy hammer blows, and makes it easier to steer the cut along a scribed layout line. *(Chapman Pt. 1, Ch. 3; Krar Sec. 5)*

For **center punches ($90^\circ$ included)** and **prick punches ($30^\circ\text{ to }60^\circ$ included)**, rest the punch against the work rest at half the included angle ($45^\circ$ for a center punch, $15^\circ\text{ to }30^\circ$ for a prick punch) and spin the shank steadily between thumb and fingers while keeping the tip cool. Spinning avoids grinding flat facets onto the cone and keeps the point coaxial with the body so punched witness marks land squarely on layout intersections. *(Krar Sec. 4–5)*

![[ts-03-hand-tool-edges-and-hollow-grind.webp|480]]
*(a) Properly dressed cold chisel (chamfered head and crowned $60^\circ$ edge) versus an unsafe mushroomed head, alongside parallel versus wedged slotted screwdriver tips; (b) Hollow-grind arc concavity ($h \approx b^2 / 8R_w$) and micro-bevel honing geometry. (Krar Sec. 5; Chapman Pt. 1, Ch. 3.)*

### 3.2 Screwdrivers, flat hand scrapers, and tin snips

A **slotted (flat-blade) screwdriver** transmits pure torque to the vertical walls of a screw slot. If its worn tip is reground into a sharp V-shaped chisel wedge, the inclined planes resolve the turning torque into an upward axial force that drives the tip straight out of the slot (**cam-out**) and chews up the screw head. Dress a worn screwdriver by first squaring the end flat across the wheel face so the tip thickness matches the screw slot width, then lightly touching both broad faces against the periphery of the wheel so the tip sides are **parallel** (or faintly hollow-ground) for the full depth of the screw slot. *(Krar Sec. 5)*

A **flat hand scraper** (used for Prussian-blue way scraping in [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]]) cuts with a zero or slightly negative rake ($-3^\circ\text{ to }-5^\circ$) and a gently curved cutting edge. Grind the end squarely on a fine wheel with a slight arc, then stone both broad flats and the end face on a fine oilstone so the intersection forms a crisp, burr-free $90^\circ$ shearing corner. **Tin snips and bench shears** rely on zero-clearance metal-to-metal scissor contact between their flat inner faces. Clamp one blade in a vise and draw a smooth mill file or fine honing stone strictly along the **outer factory bevel** (around $80^\circ\text{ to }85^\circ$ from the flat face) until a light wire burr rises on the flat side; then lay the flat face dead flat on a fine stone for two light strokes solely to shear off the burr without beveling the inside face. *(Krar Sec. 5; Chapman Pt. 1, Ch. 4)*

### 3.3 Bench sharpening stones, hollow-grinding, and micro-bevels

Bench grinding shapes the primary bevel quickly, but a 60-grit wheel leaves microscopic sawtooth grooves along the apex. For woodworking chisels, plane irons, hand scrapers, and fine layout scribers, **honing** on flat abrasive bench stones refines the apex to a continuous, keen edge:

| Bench Stone Type | Abrasive Mineral | Lubricant | Grit / Cutting Character | Typical Role |
|---|---|---|---|---|
| **India stone** | Aluminum oxide ($\text{Al}_2\text{O}_3$) | Honing oil | Coarse–Medium–Fine (100–400 ANSI) | Fast bevel setting on steel chisels, scrapers, HSS |
| **Crystolon stone** | Silicon carbide ($\text{SiC}$) | Honing oil | Very fast cutting, sharper friable grit | Rapid stock removal, nick repair, rough shaping |
| **Arkansas stone** | Natural novaculite ($\text{SiO}_2$) | Light honing oil | Fine (Soft/Hard) to Ultra-fine (Black/Translucent) | Mirror-polishing keen edges; wears very slowly |
| **Japanese waterstone** | Synthetic $\text{Al}_2\text{O}_3$ in soft clay/resin | Water | 1,000 to 8,000+ JIS; fast slurry cutting | Rapid mirror polishing; dishes quickly, requires frequent flattening |
| **Diamond plate** | Monocrystalline diamond on steel plate | Water or glass cleaner | 300 to 1,200+ mesh; stays permanently flat | Fast honing of hard alloy/carbide tools and flattening waterstones |

*(Machinery's Handbook; Krar Sec. 5)*

A dished bench stone rounds the flat back of a chisel or plane iron so the back and bevel cannot meet in a straight apex. Flatten dished oilstones and waterstones periodically by rubbing them in figure-eight strokes with loose silicon-carbide grit and water on a float-glass plate or scrap granite surface plate (applying the same loose-abrasive lapping mechanics covered in [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]]), or directly against a coarse diamond lapping plate.

Grinding a primary bevel on a circular bench wheel of radius $R_w$ produces a concave **hollow grind** across the bevel length $b = t / \sin\beta$ (where $t$ is the blade thickness and $\beta$ is the primary bevel angle). By circular segment geometry, the maximum concavity depth $h_{\text{hollow}}$ at the center of the bevel is:

$$h_{\text{hollow}} = R_w - \sqrt{R_w^2 - \left(\frac{b}{2}\right)^2} \approx \frac{b^2}{8\,R_w}$$

This hollow is mechanically useful during honing: when the machinist lays the bevel on a flat bench stone, only the heel and the cutting tip touch the stone. Those two contact lines register the angle consistently across every stroke. Raising the blade angle by **$2^\circ\text{ to }5^\circ$** creates a narrow **$0.3\text{ to }0.5\text{ mm}$ micro-bevel** (secondary bevel) right at the apex. Honing a micro-bevel takes seconds instead of minutes because almost no steel is removed, strengthens the delicate tip against rolling, and raises a faint tactile **burr (wire edge)** along the flat back that confirms both planes have met. Laying the back flat on the finest stone and finishing on a leather **strop** charged with chromium-oxide ($0.5\ \mu\text{m}$) compound removes the burr completely. *(Chapman Pt. 1, Ch. 3; Machinery's Handbook)*

> [!example] Worked Example 3. Hollow-Grind Concavity Depth on $150\text{ mm}$ vs. $200\text{ mm}$ Wheels
> A bench chisel blade of thickness $t = 3.2\text{ mm}$ is ground to a primary bevel angle of $\beta = 25^\circ$.
> (a) Calculate the chord length $b$ of the primary bevel face.
> (b) Compute the exact hollow-grind concavity depth $h_{\text{hollow}}$ produced by a $150\text{ mm}$ diameter bench grinder wheel ($R_w = 75\text{ mm}$) versus a $200\text{ mm}$ wheel ($R_w = 100\text{ mm}$), and explain which wheel produces a stronger edge backing.
>
> **Basis:** Right-triangle bevel length $b = t / \sin\beta$; circular sagitta formula $h_{\text{hollow}} = R_w - \sqrt{R_w^2 - (b/2)^2}$.
>
> **Step 1. Primary bevel length $b$.**
> $$b = \frac{t}{\sin\beta} = \frac{3.2\text{ mm}}{\sin(25^\circ)} = \frac{3.2\text{ mm}}{0.42262} = 7.572\text{ mm}$$
>
> **Step 2. Hollow-grind depth on the $150\text{ mm}$ wheel ($R_w = 75\text{ mm}$).**
> $$h_{150} = 75\text{ mm} - \sqrt{(75\text{ mm})^2 - (3.786\text{ mm})^2} = 75 - \sqrt{5625 - 14.334} = 0.0956\text{ mm}$$
>
> **Step 3. Hollow-grind depth on the $200\text{ mm}$ wheel ($R_w = 100\text{ mm}$).**
> $$h_{200} = 100\text{ mm} - \sqrt{(100\text{ mm})^2 - (3.786\text{ mm})^2} = 100 - \sqrt{10000 - 14.334} = 0.0717\text{ mm}$$
>
> > [!success] Answer
> > (a) Primary bevel chord length $b = 7.57\text{ mm}$.
> > (b) $h_{150} = 0.096\text{ mm}$ ($96\ \mu\text{m}$) versus $h_{200} = 0.072\text{ mm}$ ($72\ \mu\text{m}$). The larger **$200\text{ mm}$ wheel** leaves a shallower hollow ($25\ \%$ less concavity) and more solid steel backing directly behind the cutting apex.

## 4. Grinding single-point HSS lathe and shaper toolbits

Before indexable carbide inserts became standard in production shops, every machinist shaped raw square bars of hardened M2 or M42 high-speed steel ($10\text{ mm}\times 10\text{ mm}$ or $3/8\text{ in.}\times 3/8\text{ in.}$) into custom turning, facing, boring, parting, and threading tools on a bench grinder. Even in modern CNC shops, ground HSS toolbits remain indispensable for small-diameter shafts, low-rigidity manual lathes, nonferrous finishing, and one-off custom profiles because an HSS edge can be honed far keener than a pressed carbide insert. *(Krar Sec. 6 & 10; Machinery's Handbook)*

> [!tip] Quick fact
> - **ASA 7-element tool signature order:** **$\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$** (Back rake, Side rake, End relief, Side relief, End cutting-edge angle, Side cutting-edge angle, Nose radius). *(ANSI B94.50; Hajra Choudhury Vol. 2)*
> - **Brass and bronze turning rake:** Grind **$0^\circ$ back and side rake** on HSS turning bits for free-machining brass so the tool does not dig into the workpiece. *(Krar Sec. 10)*
> - **Thread-cutting toolbit check:** Verify a $60^\circ$ external threading bit against a **center gauge (fishtail gauge)** against a bright light until zero light gap appears on both flanks, and stone a tip flat of $f = P/8$ for ISO/Unified threads. *(Krar Sec. 10; Machinery's Handbook)*

### 4.1 ASA / ANSI B94.50 seven-element tool signature

To communicate the exact three-dimensional geometry of a single-point tool without ambiguity, the American Standards Association (ASA / ANSI B94.50) lists seven angles and dimensions in a fixed sequence:

> [!info] ASA Single-Point Tool Signature ($\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$)
> 1. **Back rake angle ($\alpha_b$):** Top-face slope from the nose back toward the shank; directs chip flow away from the machined shoulder and reduces cutting force.
> 2. **Side rake angle ($\alpha_s$):** Top-face slope away from the primary cutting edge toward the opposite side; governs shear-plane angle and curls the chip smoothly off the workpiece.
> 3. **End relief angle ($\theta_e$):** Front-flank clearance below the nose; prevents the end of the tool from rubbing against the newly cut diameter.
> 4. **Side relief angle ($\theta_s$):** Side-flank clearance below the primary cutting edge; prevents the flank from rubbing against the feed shoulder as the carriage advances.
> 5. **End cutting-edge angle ($C_e$):** Angle in the top view between the end cutting edge and a line perpendicular to the shank; prevents the trailing edge from dragging across the finished surface (typically $8^\circ\text{ to }20^\circ$).
> 6. **Side cutting-edge angle ($C_s$, lead angle):** Angle in the top view between the primary cutting edge and the shank side; distributes cutting load over a wider, thinner chip when positive ($10^\circ\text{ to }15^\circ$), or sits at $0^\circ$ for square-shoulder turning.
> 7. **Nose radius ($r$):** Rounded arc blending the side and end cutting edges (typically $0.4\text{ to }1.2\text{ mm}$); strengthens the fragile tip and improves machined surface roughness, though an oversized radius increases radial chatter on slender shafts.
>
> *(ANSI B94.50; Hajra Choudhury Vol. 2; Machinery's Handbook)*

![[ts-04-hss-toolbit-signature-and-grinding.webp|480]]
*(a) Three orthographic views of a right-hand single-point HSS turning toolbit showing the 7-element ASA signature ($\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$); (b) Checking a $60^\circ$ HSS threading bit with a fishtail center gauge and tip flat $f = P/8$. (Krar Sec. 10; Machinery's Handbook.)*

### 4.2 Material-specific angles and offhand grinding sequence

Matching rake and relief angles to workpiece ductility prevents built-up edge, chatter, and premature nose failure:

| Workpiece Material | Back Rake ($\alpha_b$) | Side Rake ($\alpha_s$) | End & Side Relief ($\theta_e, \theta_s$) | Practical Note |
|---|---|---|---|---|
| **Mild steel (1018, 1045)** | $8^\circ\text{ to }12^\circ$ | $10^\circ\text{ to }14^\circ$ | $8^\circ\text{ to }10^\circ$ | Balanced chip curling and nose strength |
| **Stainless / tough alloy steel** | $6^\circ\text{ to }10^\circ$ | $8^\circ\text{ to }12^\circ$ | $7^\circ\text{ to }9^\circ$ | Keep edge razor-honed to prevent work hardening |
| **Gray cast iron** | $0^\circ\text{ to }5^\circ$ | $6^\circ\text{ to }10^\circ$ | $6^\circ\text{ to }8^\circ$ | Discontinuous chips; sturdy wedge resists abrasive skin |
| **Free-machining brass / bronze** | $0^\circ$ | $0^\circ$ | $8^\circ\text{ to }10^\circ$ | Zero rake stops the bit from digging in |
| **Aluminum alloys** | $15^\circ\text{ to }25^\circ$ | $15^\circ\text{ to }20^\circ$ | $10^\circ\text{ to }12^\circ$ | High rake and honed top face prevent built-up edge |

*(Krar Sec. 10; Machinery's Handbook)*

A disciplined five-step sequence avoids chasing angles around the blank:
1. **Grind the side cutting-edge angle ($C_s$) and side relief ($\theta_s$) together** by tilting the blank downward at $\theta_s$ against the wheel face.
2. **Grind the end cutting-edge angle ($C_e$) and end relief ($\theta_e$)** on the nose end so the two cutting edges intersect cleanly.
3. **Grind the combined back and side rake ($\alpha_b, \alpha_s$)** on the top face, stopping just short of erasing the sharp cutting-edge height (never lower the tip far below center height).
4. **Blend the nose radius ($r$)** gently with a smooth rolling motion across the wheel face while preserving full relief beneath the arc.
5. **Hone the flanks and top face** with a fine India or Arkansas oilstone. Removing microscopic grinding-wheel serrations from the cutting edge eliminates micro-notch stress risers and can double HSS edge life between regrinds. *(Krar Sec. 10)*

### 4.3 Grinding $60^\circ$ threading toolbits and helix-angle compensation

An external $60^\circ$ ISO Metric or Unified threading bit (matching the basic $60^\circ$ thread geometry in [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]]) is ground with **$0^\circ$ top rake** so the V-profile projected onto the workpiece stays strictly $60^\circ$ without trigonometric distortion. Grind the left and right flanks symmetrically while tilting the blank downward for $8^\circ\text{ to }10^\circ$ relief, checking repeatedly against a **$60^\circ$ center gauge (fishtail gauge)** held in front of a white card until zero light leaks along either flank. Finish the point by stoning a small flat of width $f = P/8$ (where $P$ is the thread pitch) across the nose so the thread root clears the mating nut crest and resists chipping.

On coarse-pitch or multi-start threads, the thread groove spirals forward at the **lead (helix) angle** $\lambda = \arctan\left(\frac{L}{\pi d_2}\right)$ (where $L$ is the lead and $d_2$ is the pitch diameter). As the tool advances into a right-hand external thread, the inclined helix tilts the workpiece groove toward the **leading (left) flank** of the toolbit and reduces its effective clearance by $\lambda$. To prevent the leading flank from rubbing and tearing the thread wall, the ground side relief on the leading flank must satisfy:

$$\theta_{s,\text{lead}} \ge \theta_{s,\text{min}} + \lambda$$

where $\theta_{s,\text{min}}$ is the desired net working clearance (typically $6^\circ\text{ to }8^\circ$). *(Machinery's Handbook; Krar Sec. 10)*

> [!example] Worked Example 4. ASA Tool Signature Wedge Angles and M20$\times$2.5 Threading Bit Geometry
> (a) A right-hand HSS turning toolbit carries the ASA signature `10 - 14 - 8 - 8 - 15 - 15 - 0.8 mm`. Identify each element and compute the tool's wedge angle in both the back plane and the side plane.
> (b) A $60^\circ$ HSS external threading bit is being ground to cut a single-start $\text{M20}\times 2.5$ metric thread (pitch diameter $d_2 = D - 0.6495\,P$). Calculate the required nose flat width $f = P/8$, the thread helix angle $\lambda$, and the minimum ground side relief on the leading flank if a net working clearance of $8^\circ$ is required.
>
> **Basis:** ASA signature order $\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$; orthogonal wedge relation $\beta = 90^\circ - \alpha - \theta$; ISO pitch diameter $d_2 = D - 0.649519\,P$; helix angle $\tan\lambda = L / (\pi d_2)$ with $L = P$ for single-start.
>
> **Step 1. Decode ASA signature and compute wedge angles.**
> $\alpha_b = 10^\circ$, $\alpha_s = 14^\circ$, $\theta_e = 8^\circ$, $\theta_s = 8^\circ$, $C_e = 15^\circ$, $C_s = 15^\circ$, $r = 0.8\text{ mm}$.
> $$\beta_{\text{back}} = 90^\circ - \alpha_b - \theta_e = 90^\circ - 10^\circ - 8^\circ = 72^\circ$$
> $$\beta_{\text{side}} = 90^\circ - \alpha_s - \theta_s = 90^\circ - 14^\circ - 8^\circ = 68^\circ$$
>
> **Step 2. Nose flat width and pitch diameter for $\text{M20}\times 2.5$.**
> $$f = \frac{P}{8} = \frac{2.5\text{ mm}}{8} = 0.3125\text{ mm}$$
> $$d_2 = 20.0\text{ mm} - 0.649519(2.5\text{ mm}) = 18.376\text{ mm}$$
>
> **Step 3. Helix angle and leading-flank side relief.**
> $$\lambda = \arctan\!\left(\frac{2.5\text{ mm}}{\pi \times 18.376\text{ mm}}\right) = \arctan(0.043305) = 2.48^\circ$$
> $$\theta_{s,\text{lead}} = 8^\circ + 2.48^\circ = 10.48^\circ$$
>
> > [!success] Answer
> > (a) Back-plane wedge angle $\beta_{\text{back}} = 72^\circ$; side-plane wedge angle $\beta_{\text{side}} = 68^\circ$.
> > (b) Nose flat $f = 0.313\text{ mm}$; helix angle $\lambda = 2.48^\circ$; grind at least **$10.5^\circ$** side relief on the leading flank (trailing flank needs $8^\circ - 2.48^\circ \approx 5.5^\circ$ minimum).

## 5. Rust removal, surface chemistry, and electrolytic derusting

Vintage cast-iron bench vises, hand planes, micrometers, and machinist squares often arrive from humid workshops or salvage yards seized solid under a crust of orange iron oxide. Reaching immediately for a coarse steel wire wheel or a jug of strong muriatic acid removes the rust quickly, yet it also rounds off precision reference edges, erases graduation marks, etches machined mating fits out of tolerance, and can cause hardened springs to snap weeks later. Matching the derusting mechanism to the tool's metallurgy and tolerance class restores function without destroying base metal. *(ASM Vol. 13A)*

> [!tip] Quick fact
> - **Electrolytic polarity rule:** Connect the **rusty workpiece strictly to the NEGATIVE $(-)$ cathode** and the sacrificial mild-steel scrap to the **POSITIVE $(+)$ anode**. Reversing polarity dissolves the workpiece rapidly. *(ASM Vol. 13A)*
> - **Never use stainless steel as an anode:** Anodic dissolution of chromium in stainless steel releases toxic, carcinogenic **hexavalent chromium ($\text{Cr(VI)}$)** into the bath. Use plain mild steel or iron rebar only. *(ASM Vol. 13A)*
> - **Acid embrittlement risk:** Strong mineral acids (hydrochloric/muriatic) and prolonged acid soaks diffuse atomic hydrogen into hardened high-carbon steels (springs, files, taps) and trigger delayed brittle fracture (**hydrogen embrittlement**). *(ASM Vol. 13A)*

### 5.1 Corrosion states and comparing four shop derusting methods

Not all dark oxide on steel is harmful. Loose, flaky orange-red **hydrated ferric oxide** ($\text{Fe}_2\text{O}_3 \cdot n\text{H}_2\text{O}$) is porous, traps atmospheric moisture, and expands to roughly six times the volume of the iron it consumed. That expansion seizes threads and lifts sliding fits. By contrast, a thin, tight dark-gray or black film of **magnetite** ($\text{Fe}_3\text{O}_4$) is stable and mildly protective (**patina**); on non-critical exterior surfaces of cast-iron tools, light oil over intact black oxide protects better than stripping down to bare reactive steel. *(ASM Vol. 13A)*

| Derusting Method | Active Mechanism | Base-Metal Loss | Hydrogen Embrittlement Risk | Best Shop Use |
|---|---|---|---|---|
| **Mechanical** (brass brush, razor scraper, Scotch-Brite, plastic media) | Physical abrasion/shearing of loose scale | Low (brass/razor) to High (steel wire wheel / coarse grit) | None | Surface flash rust, flat plane soles, quick prep before chemical soak |
| **Mild organic / phosphoric acid** (citric acid, vinegar, phosphoric converter) | Dissolves oxide; phosphoric converts rust to $\text{FePO}_4$ | Moderate (etches bare steel if left too long) | Moderate to High on hardened springs/files | Heavy scale on low-carbon brackets, castings, non-precision hardware |
| **Neutral chelation** (e.g., Evapo-Rust, EDTA-based) | Selective organic ligand binds $\text{Fe}^{3+}$ in oxide only | Virtually zero | None | Precision gauges, taps, hardened springs, intricate assemblies with tight fits |
| **Electrolytic reduction** ($\text{Na}_2\text{CO}_3$ bath + DC current) | Cathodic reduction of $\text{Fe}_2\text{O}_3$ + $\text{H}_2$ scrubbing | Zero on cathode (strictly additive/reductive) | Low to Moderate on high-hardness spring steels[^electrolytic-he] | Large seized cast-iron vises, anvil bases, heavily encrusted castings |

*(ASM Vol. 13A)*

### 5.2 Electrolytic rust removal and Faraday's law of electrolysis

Electrolytic derusting uses a non-conductive plastic tank filled with water and **sodium carbonate** ($\text{Na}_2\text{CO}_3$, washing soda) at roughly $4\text{ g/L}$ (about one tablespoon per $4\text{ L}$) as a safe alkaline electrolyte. Baking soda ($\text{NaHCO}_3$) works more slowly; table salt ($\text{NaCl}$) must **never** be used because chloride ions evolve toxic chlorine gas ($\text{Cl}_2$) at the anode and trigger aggressive pitting corrosion afterward.

![[ts-05-electrolytic-derusting-circuit.webp|480]]
*Electrolytic rust-removal tank setup showing negative cathode connection to the rusty tool, sacrificial plain mild-steel anodes on both sides for line-of-sight current distribution, $\text{H}_2$ ventilation, and the strict prohibition against stainless-steel anodes. (ASM Vol. 13A.)*

When a $12\text{ V}$ manual DC power supply (typically $2\text{ to }6\text{ A}$) energizes the circuit, electrons flow into the **workpiece (cathode, $-$)**, reducing red ferric oxide into loose black magnetite sludge and metallic iron while splitting water into fine bubbles of hydrogen gas ($\text{H}_2$) that lift scale mechanically off the steel. Because ionic current travels mainly along **line-of-sight** paths through the bath, surrounding the workpiece with two or more sacrificial mild-steel rebar anodes produces uniform cleaning. Run the tank outdoors or under exhaust ventilation to disperse flammable hydrogen gas, and brush off the loose black sludge afterward before immediately drying and oiling the bare steel to prevent flash rust. *(ASM Vol. 13A)*

The theoretical mass $m$ of oxide reduced (or metal/gas reacted) by a steady current $I$ over time $t$ follows **Faraday's law of electrolysis**:

$$m = \frac{Q\,M}{n\,F} = \frac{I\,t\,M}{n\,F}$$

where $Q = I t$ is total electric charge ($\text{C}$), $M$ is molar mass ($\text{g/mol}$), $n$ is the number of electrons transferred per mole of reacting species ($n = 6$ for reducing $1\text{ mol}$ of $\text{Fe}_2\text{O}_3$ completely to $2\text{ Fe}$; $n = 2$ for evolving $1\text{ mol}$ of $\text{H}_2$ gas), and $F = 96{,}485\text{ C/mol}$ is the Faraday constant. Because water electrolysis competes with rust reduction at the cathode, actual oxide-reduction current efficiency (Faradaic efficiency $\eta_F$) is typically $30\ \%\text{ to }50\ \%$, with the remainder generating $\text{H}_2$ bubbles. *(ASM Vol. 13A)*

> [!example] Worked Example 5. Electrolytic Derusting Tank Sizing and Faraday Reduction Rate
> A corroded cast-iron bench vise jaw is submerged in a $15.0\text{ L}$ plastic tank containing sodium carbonate ($\text{Na}_2\text{CO}_3$) at $4.0\text{ g/L}$ and connected to the negative terminal of a DC power supply running steadily at $I = 4.0\text{ A}$ for $t = 2.0\text{ hours}$. Assume $40\ \%$ of the current reduces ferric oxide ($\text{Fe}_2\text{O}_3$, $M = 159.69\text{ g/mol}$, $n = 6\text{ e}^-$) and the remaining $60\ \%$ evolves hydrogen gas ($\text{H}_2$, $n = 2\text{ e}^-$).
> (a) Calculate the mass of washing soda needed to mix the $15.0\text{ L}$ bath.
> (b) Compute the total electric charge passed and the mass of $\text{Fe}_2\text{O}_3$ reduced.
> (c) Calculate the volume of $\text{H}_2$ gas evolved at $25^\circ\text{C}$ and $1\text{ atm}$ (molar volume $V_m = 24.465\text{ L/mol}$).
>
> **Basis:** Faraday constant $F = 96{,}485\text{ C/mol}$; $m = \eta_F I t M / (n F)$; $n_{\text{H}_2} = (1 - \eta_F) I t / (2 F)$.
>
> **Step 1. Washing soda mass for the $15.0\text{ L}$ tank.**
> $$m_{\text{soda}} = (15.0\text{ L})(4.0\text{ g/L}) = 60\text{ g}$$
>
> **Step 2. Total electric charge $Q$ and mass of $\text{Fe}_2\text{O}_3$ reduced.**
> $$Q = I\,t = (4.0\text{ A})(2.0\text{ h} \times 3{,}600\text{ s/h}) = 28{,}800\text{ C}$$
> $$m_{\text{Fe}_2\text{O}_3,\text{max}} = \frac{(28{,}800\text{ C})(159.69\text{ g/mol})}{(6)(96{,}485\text{ C/mol})} = 7.944\text{ g}$$
> $$m_{\text{Fe}_2\text{O}_3} = 0.40 \times 7.944\text{ g} = 3.18\text{ g}$$
>
> **Step 3. Hydrogen gas evolved at the cathode.**
> $$n_{\text{H}_2} = \frac{0.60 \times 28{,}800\text{ C}}{(2)(96{,}485\text{ C/mol})} = 0.08955\text{ mol}$$
> $$V_{\text{H}_2} = (0.08955\text{ mol})(24.465\text{ L/mol}) = 2.19\text{ L}$$
>
> > [!success] Answer
> > (a) Dissolve **$60\text{ g}$** of washing soda ($\text{Na}_2\text{CO}_3$) in $15.0\text{ L}$ of warm water.
> > (b) Total charge $Q = 28{,}800\text{ C}$; at $40\ \%$ Faradaic efficiency, **$3.18\text{ g}$** of $\text{Fe}_2\text{O}_3$ is reduced.
> > (c) **$2.19\text{ L}$** of flammable $\text{H}_2$ gas is evolved, so open ventilation is mandatory.

## 6. Mechanical hand-tool restoration, handle re-hanging, and preservation

Removing rust is only half of restoring a worn workshop tool. Seized leadscrews, twisted cast-iron plane soles, cracked wooden hammer handles, and pinned files all have mechanical failure modes that must be corrected systematically before the tool returns to accurate service. *(Krar Sec. 5; Chapman Pt. 1, Ch. 3–4)*

> [!tip] Quick fact
> - **Hammer handle grain orientation:** Orient wood growth rings **parallel to the plane of the hammer swing** (front-to-back through the eye); perpendicular grain splits along the rings under bending shock. *(Chapman Pt. 1, Ch. 3)*
> - **Plane sole lapping rule:** Always lap a cast-iron hand plane sole with the **blade retracted slightly above the sole and the lever cap clamped under normal working tension** so clamping distortion is lapped out flat. *(Krar Sec. 5)*
> - **Corrosion threshold:** Bare carbon steel and cast iron resist atmospheric rusting when storage relative humidity stays **below $50\ \%$** and surfaces carry a thin oil, wax, or VCI vapor barrier. *(ASM Vol. 13A)*

### 6.1 Restoring bench vises, hand planes, and clogged files

When disassembling a seized bench vise or adjustable wrench, avoid shearing off corroded screws with a long cheater bar. Apply penetrating oil (or a 50/50 acetone and automatic transmission fluid mix) to the thread root, tap the fastener head axially with a brass hammer to break the brittle rust bond, and apply moderate localized heat ($150\text{ to }200^\circ\text{C}$) to the surrounding female housing so thermal expansion opens the thread clearance. Once apart, inspect the vise leadscrew (typically Acme or square thread) for burrs, clean out hardened grease, lap any raised nicks on the sliding beam flat with a fine oilstone, and re-grease with heavy NLGI #2 lithium or molybdenum-disulfide grease. Replace badly worn serrated jaw plates rather than welding over hardened cast iron. *(Krar Sec. 5)*

For a vintage cast-iron **bench hand plane**, a warped sole rocks on the wood and prevents thin, continuous shavings. Applying the surface-plate reference principles from [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]], stick pressure-sensitive adhesive (PSA) abrasive rolls ($120\text{ grit}$ stepping up to $220\text{ and }320\text{ grit}$) onto a Grade B granite surface plate or thick float glass. Assemble the frog, retract the blade slightly inside the mouth, and clamp the lever cap down to normal working tension (clamping stresses flex thin cast-iron soles by $0.05\text{ to }0.15\text{ mm}$). Cross-hatch the sole with a permanent marker and take long, even strokes with light pressure until the three critical coplanar contact zones (the **toe**, the **area immediately ahead of the mouth**, and the **heel**) shine continuously.

For **files**, steel or soft aluminum chips wedged between the teeth (**pinning**) scratch workpieces and stop the file from biting. Clean pinned teeth promptly with a **file card** (short stiff wire brush) drawn strictly parallel to the tooth angle, and pry out stubborn aluminum pins with a soft brass or hardwood pick (never a hardened scriber, which chips the file teeth). Rubbing dry chalk across a file before filing soft aluminum reduces pinning. *(Krar Sec. 5; Hajra Choudhury Vol. 1, Ch. 16)*

![[ts-06-handle-rehanging-and-restoration.webp|480]]
*(a) Hammer handle re-hanging showing hourglass eye taper, wood grain oriented parallel to the strike plane, $2/3$-eye kerf, hardwood wedge, and diagonal steel cross-wedge; (b) Lapping a cast-iron hand-plane sole under normal lever-cap tension across toe, mouth, and heel on a granite surface plate. (Chapman Pt. 1, Ch. 3; Krar Sec. 5.)*

### 6.2 Wooden handle re-hanging for hammers, chisels, and files

A loose hammer head is one of the most dangerous hazards in a workshop. Replacement hammer handles are turned from straight-grained, kiln-dried **American hickory** or **ash** because their long, tough fibers absorb shock waves without snapping abruptly. Before fitting a new handle, check the end grain: the annual growth rings must run **parallel to the plane of the hammer swing** (along the long axis of the oval eye). If the grain runs crosswise (side-to-side), bending stresses on an overstrike split the handle cleanly along the growth-ring boundary.

The eye of a forged hammer head is machined with a double-tapered **hourglass cross-section** (narrowest at the waist, flaring outward at the top). Follow four mechanical steps to lock the head permanently:
1. **Rasp and fit the tongue** slowly until the head seats firmly down onto the shoulder with $0.5\text{ to }1.0\text{ mm}$ of wood protruding above the top of the eye (avoid gaps around the lower waist).
2. **Cut a central kerf** along the long axis of the eye to roughly **$2/3$ of the eye depth**.
3. **Drive a dry hardwood wedge** (coated with a dab of wood glue or boiled linseed oil) straight into the kerf to flare the wood outward into the upper hourglass taper.
4. **Drive a steel step-wedge diagonally** across the wooden wedge (never strictly perpendicular, which can shear the tongue in half) to lock the wood wedge against backing out. Trim flush and wipe the handle with **boiled linseed oil** to seal out workshop humidity swings.

Never use a bare file without a fitted wooden or plastic **file handle** driven onto the tang; an exposed pointed tang driven backward into the palm during a snag causes severe puncture wounds. *(Chapman Pt. 1, Ch. 3; Krar Sec. 5)*

### 6.3 Corrosion prevention and long-term tool storage

Freshly lapped, honed, or derusted bare steel oxidizes within hours in humid tropical air (such as Philippine workshop ambient humidity of $70\ \%\text{ to }85\ \%$ RH). Three layered barriers keep restored tools bright without gumming up moving mechanisms:
- **Thin oil films:** Wipe bare steel squares, calipers, drill bits, and chisels with **light machine oil** (ISO VG 32), **camellia oil** (non-drying, acid-free, ideal for woodworking edges), or a commercial corrosion-preventive fluid.
- **Paste wax:** Buff a thin coat of silicone-free **paste wax** (microcrystalline or carnauba wax) onto cast-iron plane soles, surface-gauge bases, and table-saw tops. Wax seals microscopic pores against sweat and humidity while lowering sliding friction without transferring oil stains onto wood or layout dye.
- **VCI (Vapor Corrosion Inhibitor) paper and desiccants:** Line enclosed steel tool-chest drawers with VCI kraft paper. VCI compounds sublimate slowly inside closed drawers and form an invisible monomolecular passivating film over every exposed ferrous surface so intricate gears, micrometers, and files stay rust-free without greasy residue. Combine with rechargeable **silica gel** packs to keep drawer relative humidity below the $50\ \%$ corrosion threshold. *(ASM Vol. 13A)*

## 7. Self-checks

> [!question]- 1. A shop has a $150\text{ mm}$ diameter vitrified grinding wheel rated for $V_{\max} = 30\text{ m/s}$. Can it be mounted safely on a $3{,}550\text{ rpm}$ bench grinder?
> > [!success]- Answer
> > Compute the peripheral speed at $3{,}550\text{ rpm}$: $V = \frac{\pi(0.150\text{ m})(3{,}550)}{60} = 27.88\text{ m/s}$. Since $27.88\text{ m/s} < 30\text{ m/s}$ ($N_{\max} = 3{,}820\text{ rpm}$), the wheel is within its rated speed, provided it passes a ring test and uses blotters and flanges of at least $50\text{ mm}$ diameter.

> [!question]- 2. Why should a machinist choose a *soft-grade* grinding wheel (such as `J` or `K`) for sharpening hardened M2 HSS lathe toolbits instead of a hard-grade (`P` or `Q`) wheel?
> > [!success]- Answer
> > Hardened HSS dulls abrasive grains rapidly. A soft bond lets dulled grains fracture away under moderate pressure so fresh, sharp grains expose themselves (self-sharpening) and keep grinding temperature low. A hard bond traps dull grains in place, which produces glazing, rubbing, and heat-damaged edges.

> [!question]- 3. A $10.0\text{ mm}$ twist drill with a $118^\circ$ point ($\kappa = 59^\circ$) is offhand-ground with equal $59^\circ$ half-angles, but one lip is $0.40\text{ mm}$ longer than the other. What diameter hole will it drill?
> > [!success]- Answer
> > $\Delta D = \Delta L \sin\kappa = (0.40\text{ mm})\sin(59^\circ) = 0.343\text{ mm}$. The drill will cut an oversized hole of **$10.34\text{ mm}$**, while overloading the longer lip.

> [!question]- 4. What happens if you drill soft brass with a standard sharp high-helix HSS twist drill, and how do you modify the drill point to prevent it?
> > [!success]- Answer
> > The positive flute rake angle ($25^\circ\text{ to }32^\circ$) pulls the drill aggressively into soft brass (**hogging / grabbing**) and can snap the bit or spin the workpiece. Prevent it by **dubbing (flattening)** a narrow $0.5\text{ to }1.0\text{ mm}$ land parallel to the drill axis on the front face of each lip to create a **$0^\circ$ rake angle**.

> [!question]- 5. Why must you never grind the flat inner mating faces of tin snips or shears when sharpening them?
> > [!success]- Answer
> > Shears rely on zero-clearance scissor contact between their flat inner faces. Grinding the inside faces opens a gap between the blades so thin sheet metal folds between them instead of shearing cleanly. Sharpen strictly on the outer factory bevel and stone the flat face dead flat only to remove the wire burr.

> [!question]- 6. During electrolytic rust removal of a cast-iron bench vise, a student accidentally clamps a scrap stainless-steel plate to the positive $(+)$ terminal as the anode. What two hazards or defects occur?
> > [!success]- Answer
> > Anodic dissolution of chromium from the stainless steel generates toxic, carcinogenic **hexavalent chromium ($\text{Cr(VI)}$)** in the electrolyte, which poses severe skin, inhalation, and hazardous-waste risks. (Only plain mild steel or iron rebar should be used as sacrificial anodes, and the workpiece must stay strictly on the negative cathode.)

> [!question]- 7. Why must a cast-iron hand plane sole be lapped with the blade retracted and the lever cap clamped under normal working tension?
> > [!success]- Answer
> > Clamping the lever cap puts bending stress into the thin cast-iron body and flexes the sole by $0.05\text{ to }0.15\text{ mm}$. Lapping with the lever cap tensioned removes that distortion in the plane's actual working state so the toe, mouth, and heel remain coplanar during use.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Grinding Wheel Peripheral Speed & OSHA Safety Checks
- **Spot it:** Keywords `bench grinder`, `vitrified wheel`, `SFPM`, `m/s`, `maximum RPM`, `work rest`, `tongue guard`, `flange`, `ANSI B74.13`.
- **3-Minute Steps:**
  1. Convert wheel diameter $D$ to meters (or inches): $V = \frac{\pi D N}{60}$ ($\text{m/s}$) or $V_{\text{SFPM}} = \frac{\pi D_{\text{in}} N}{12}$.
  2. Maximum safe RPM: $N_{\max} = \frac{60 V_{\max}}{\pi D}$ (typical vitrified limit $30\text{ to }35\text{ m/s}$).
  3. OSHA clearances: work rest $\le 1/8\text{ in.}$ ($3\text{ mm}$), tongue guard $\le 1/4\text{ in.}$ ($6\text{ mm}$), flange diameter $\ge D/3$.
- **Traps & conventions:** Forgetting to divide by $60$ ($\text{rpm}\to\text{rps}$) or $12$ ($\text{in.}\to\text{ft}$); reversing the wheel-grade rule (remember: **hard steel = soft wheel**).
- **Sanity check:** A $200\text{ mm}$ ($8\text{ in.}$) wheel at $3{,}000\text{ rpm}$ runs near $31.4\text{ m/s}$ ($6{,}180\text{ SFPM}$).

### Pattern 2: Twist Drill Point Errors & Blind-Hole Cone Depth
- **Spot it:** Keywords `twist drill`, `118 deg`, `135 deg`, `unequal lip`, `oversize hole`, `eccentricity`, `cone length`, `chisel edge`, `split point`.
- **3-Minute Steps:**
  1. Half-point angle $\kappa = \frac{2\kappa}{2}$ ($59^\circ$ for $118^\circ$; $67.5^\circ$ for $135^\circ$).
  2. Equal angles, unequal lips ($\Delta L$): eccentricity $e = \frac{\Delta L}{2}\sin\kappa$; hole oversize $\Delta D = 2e = \Delta L\sin\kappa$; actual hole $D_{\text{hole}} = D + \Delta D$.
  3. Point cone length: $L_{\text{cone}} = \frac{D}{2\tan\kappa}$ ($\approx 0.300\,D$ for $118^\circ$; $\approx 0.207\,D$ for $135^\circ$).
- **Traps & conventions:** Using full point angle $2\kappa$ instead of half-angle $\kappa$ inside $\sin\kappa$ or $\tan\kappa$; forgetting to double $e$ when finding diameter oversize $\Delta D$.
- **Sanity check:** For a $118^\circ$ drill, $\Delta D \approx 0.857\,\Delta L$ (always slightly less than the lip-length difference).

### Pattern 3: Hollow-Grind Depth, ASA Tool Signature & Threading-Bit Relief
- **Spot it:** Keywords `hollow grind`, `bevel length`, `ASA signature`, `wedge angle`, `threading toolbit`, `center gauge`, `helix angle`, `side relief`.
- **3-Minute Steps:**
  1. Orthogonal wedge angle: $\beta = 90^\circ - \alpha - \gamma$ (check both back plane $\alpha_b, \theta_e$ and side plane $\alpha_s, \theta_s$).
  2. Hollow-grind sagitta: $b = t/\sin\beta$, then $h_{\text{hollow}} = R_w - \sqrt{R_w^2 - (b/2)^2} \approx \frac{b^2}{8 R_w}$.
  3. Threading bit: tip flat $f = P/8$; helix angle $\lambda = \arctan\left(\frac{L}{\pi d_2}\right)$; leading side relief $\ge \theta_{s,\text{min}} + \lambda$.
- **Traps & conventions:** Mixing up ASA order ($\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$); using wheel diameter $D_w$ instead of radius $R_w$ in $b^2/(8R_w)$.
- **Sanity check:** A typical $25^\circ$ chisel hollow-ground on a $200\text{ mm}$ wheel has $h_{\text{hollow}} < 0.10\text{ mm}$.

### Pattern 4: Electrolytic Derusting & Faraday's Law
- **Spot it:** Keywords `electrolytic rust removal`, `cathode`, `anode`, `washing soda`, `Faraday`, `current`, `hydrogen gas`, `hexavalent chromium`.
- **3-Minute Steps:**
  1. Charge $Q = I t$ (convert hours to seconds: $\times 3{,}600$).
  2. Mass reduced: $m = \frac{\eta_F Q M}{n F}$ with $F = 96{,}485\text{ C/mol}$ ($n = 6$ for $\text{Fe}_2\text{O}_3$, $M = 159.69\text{ g/mol}$).
  3. Hydrogen moles: $n_{\text{H}_2} = \frac{(1-\eta_F) Q}{2 F}$; volume at $25^\circ\text{C}, 1\text{ atm}$: $V_{\text{H}_2} = 24.465\,n_{\text{H}_2}$ ($\text{L}$).
- **Traps & conventions:** Connecting the tool to the positive terminal (destroys the tool); using stainless steel as an anode (toxic $\text{Cr(VI)}$); using table salt $\text{NaCl}$ (toxic $\text{Cl}_2$ gas).
- **Sanity check:** At $4\text{ A}$ for $2\text{ h}$, expect only a few grams ($2\text{ to }5\text{ g}$) of dense ferric oxide reduced and roughly $2\text{ L}$ of $\text{H}_2$ gas.

## Appendix A. Formula Sheet

| Quantity | Formula | Symbols & Units |
|---|---|---|
| **Orthogonal cutting-edge identity** | $\alpha + \beta + \gamma = 90^\circ$ | $\alpha$ rake, $\beta$ wedge, $\gamma$ clearance/relief ($^\circ$) |
| **Grinding wheel peripheral speed (SI)** | $V = \dfrac{\pi D N}{60}, \quad N_{\max} = \dfrac{60\,V_{\max}}{\pi D}$ | $D$ wheel dia. ($\text{m}$), $N$ speed ($\text{rpm}$), $V$ ($\text{m/s}$) |
| **Grinding wheel surface speed (US)** | $V_{\text{SFPM}} = \dfrac{\pi D_{\text{in}} N}{12}$ | $D_{\text{in}}$ wheel dia. ($\text{in.}$), $V_{\text{SFPM}}$ ($\text{ft/min}$) |
| **OSHA wheel clearances & flanges** | $g_{\text{rest}} \le \tfrac{1}{8}\text{ in. } (3\text{ mm}),\ g_{\text{tongue}} \le \tfrac{1}{4}\text{ in. } (6\text{ mm}),\ D_{\text{flange}} \ge \tfrac{D}{3}$ | Bench grinder safety limits (OSHA 29 CFR 1910.215) |
| **Drill unequal-lip hole oversize** | $e = \dfrac{\Delta L}{2}\sin\kappa, \quad \Delta D = 2e = \Delta L\sin\kappa$ | $\Delta L = |L_1 - L_2|$ ($\text{mm}$), $\kappa$ half-point angle ($^\circ$) |
| **Drill point cone length** | $L_{\text{cone}} = \dfrac{D}{2\tan\kappa}$ | $118^\circ$: $0.300\,D$; $135^\circ$: $0.207\,D$ ($\text{mm}$) |
| **Primary bevel length & hollow depth** | $b = \dfrac{t}{\sin\beta}, \quad h_{\text{hollow}} = R_w - \sqrt{R_w^2 - (b/2)^2} \approx \dfrac{b^2}{8 R_w}$ | $t$ blade thickness, $R_w$ wheel radius ($\text{mm}$) |
| **ASA single-point tool signature** | $\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$ | Back/side rake, end/side relief, end/side cutting edge ($^\circ$), nose radius ($\text{mm}$) |
| **Threading bit tip flat & helix relief** | $f = \dfrac{P}{8}, \quad \lambda = \arctan\!\left(\dfrac{L}{\pi d_2}\right), \quad \theta_{s,\text{lead}} \ge \theta_{s,\text{min}} + \lambda$ | $P$ pitch, $L$ lead, $d_2$ pitch dia. ($\text{mm}$) |
| **Faraday's law of electrolysis** | $m = \dfrac{\eta_F\,I\,t\,M}{n\,F}, \quad n_{\text{H}_2} = \dfrac{(1-\eta_F)\,I\,t}{2\,F}$ | $I$ ($\text{A}$), $t$ ($\text{s}$), $F = 96{,}485\text{ C/mol}$, $M$ ($\text{g/mol}$) |

## Appendix B. Board Traps

1. **Grinding wheel grade paradox:** Always pair **hard** tool steels with a **soft-grade** wheel (`H`–`K`) so dull grains shed cleanly; pair **soft** steels with a **hard-grade** wheel (`M`–`P`).
2. **Aluminum oxide vs. silicon carbide:** Use **aluminum oxide (`A`/`WA`)** for steel and HSS; use **silicon carbide (`C`/`GC`)** for cast iron, nonferrous metals, and cemented carbide tips.
3. **OSHA work-rest vs. tongue-guard gaps:** The **work rest** gap is **$1/8\text{ in.}$ ($3\text{ mm}$)** maximum; the upper **tongue guard** gap is **$1/4\text{ in.}$ ($6\text{ mm}$)** maximum. Do not swap them.
4. **Quenching glowing HSS or carbide:** Dip plain carbon steel frequently in water to prevent blueing, but **never plunge glowing-hot HSS or brazed carbide into cold water**, which causes thermal-shock craze cracking.
5. **Twist drill point angles:** **$118^\circ$** is the general-purpose mild-steel point; **$135^\circ$** (usually Form C split point) is for hard alloys and stainless steel; **$90^\circ\text{ to }100^\circ$** is for plastics and soft materials.
6. **Unequal lip lengths vs. unequal lip angles:** Equal angles with unequal lip lengths drill an **oversized hole** ($\Delta D = \Delta L\sin\kappa$) and overload the longer lip; unequal angles force the steeper lip to do all the work and bell-mouth the bore.
7. **Drilling brass and plastics:** Flatten (**dub**) a narrow **$0^\circ$-rake land** on the front of each drill lip so the positive flute helix cannot hog or pull the drill into soft brass.
8. **Mushroomed chisel heads:** Always grind upset steel off a mushroomed cold-chisel or punch head to a **$45^\circ$ chamfer** before striking it; never use a mushroomed impact tool.
9. **Slotted screwdriver tip profile:** Grind slotted screwdrivers with **parallel (or slightly hollow-ground) flats**, never a sharp chisel wedge that cams out of screw slots.
10. **Sharpening tin snips and shears:** Grind **strictly the outer factory bevel**; grinding the flat inner mating faces destroys scissor clearance.
11. **ASA signature sequence:** The first two numbers are **back rake, then side rake**; the next two are **end relief, then side relief**; the next two are **end cutting-edge angle, then side cutting-edge angle**; the seventh is **nose radius**.
12. **Electrolytic polarity:** The rusty tool MUST be on the **negative $(-)$ cathode**. Connecting it to the positive $(+)$ terminal rapidly dissolves and pits the tool.
13. **Electrolytic anode & electrolyte hazards:** Never use **stainless steel** as an anode (creates toxic **hexavalent chromium $\text{Cr(VI)}$**) and never use **table salt ($\text{NaCl}$)** as the electrolyte (evolves toxic **chlorine gas $\text{Cl}_2$**).
14. **Hammer handle wood grain:** Growth rings must run **parallel to the plane of the strike**, never perpendicular, and the steel cross-wedge is driven **diagonally** across the wooden wedge.

## Appendix C. Source Index and Figure Specifications

### Source Index

| Source | Sections / Chapters / Standards | Pack Sections |
|---|---|---|
| Krar, Gill & Smid, *Technology of Machine Tools* (8th ed.) | Sec. 1 (Safety), Sec. 5 (Benchwork & Hand Tools), Sec. 6 (Drilling & Drill Grinding), Sec. 10 (Single-Point Lathe Tools), Sec. 13 (Grinding Wheels) | Sections 1–4, 6; Worked Examples 1, 2, 4 |
| Oberg et al., *Machinery's Handbook* (31st ed.) | Grinding Wheels & Speeds (p. 1289), Twist Drill Point Geometry, Single-Point Tool Angles, Tool Steel Tempering | Sections 1–4; Worked Examples 1–4 |
| Chapman, *Workshop Technology*, Part 1 | Ch. 3 (Hand Tools, Chisels, Hammers), Ch. 4 (Scrapers & Fitting), Ch. 8 (Cutting Tool Geometry & Drills) | Sections 1–3, 6; Worked Example 3 |
| Hajra Choudhury, *Elements of Workshop Technology*, Vols. 1 & 2 | Vol. 1 Ch. 16 (Bench Tools, Chisels, Files); Vol. 2 (Tool Signature, Drills, Grinding) | Sections 1–4, 6 |
| OSHA 29 CFR 1910.215 & ANSI B74.13 | Abrasive Wheel Machinery Guards/Flanges/Speeds; Grinding Wheel Marking System | Section 1; Worked Example 1 |
| DIN 1412 / ASME B94.11M | Twist Drill Point Forms (Form A Web Thinning, Form C Split Point) & Tolerances | Section 2; Worked Example 2 |
| ASM Handbook, Vols. 4 & 13A | Heat Treating (Tempering Colors & Red Hardness); Corrosion (Rust States, Chelation, Hydrogen Embrittlement, Electrolysis, VCI) | Sections 1, 5, 6; Worked Example 5 |

### Figure Specifications (`Images/`)

All six figures are saved as `.webp` files in `Images/`:

| Filename | Section | Content & Drawing Specification |
|---|---|---|
| `ts-01-edge-geometry-and-bench-grinder.webp` | Section 1.1 | (a) Orthogonal cutting-edge angles ($\alpha + \beta + \gamma = 90^\circ$) with sheared chip; (b) Bench grinder OSHA 29 CFR 1910.215 safety clearances ($1/8\text{ in.}$ work rest, $1/4\text{ in.}$ tongue guard, $D/3$ flange, $\ge 75\ \%$ guard) |
| `ts-02-drill-point-geometry-and-errors.webp` | Section 2.1 | (a) Standard $118^\circ$ twist drill point geometry ($59^\circ$ half-angle, $8^\circ\text{–}12^\circ$ lip relief, end-view $125^\circ\text{–}135^\circ$ chisel-edge angle); (b) Unequal lip lengths producing eccentricity $e$ and hole oversize $\Delta D = 2e = \Delta L\sin\kappa$ |
| `ts-03-hand-tool-edges-and-hollow-grind.webp` | Section 3.1 | (a) Dressed cold chisel ($45^\circ$ head chamfer, convex $60^\circ$ crown) vs. mushroomed head hazard, plus parallel vs. wedged slotted screwdriver tips; (b) Hollow-grind arc sagitta ($h \approx b^2 / 8R_w$) and micro-bevel honing |
| `ts-04-hss-toolbit-signature-and-grinding.webp` | Section 4.1 | (a) Three orthographic views of a right-hand single-point HSS turning toolbit showing all 7 ASA signature elements ($\alpha_b - \alpha_s - \theta_e - \theta_s - C_e - C_s - r$); (b) $60^\circ$ threading bit checked in a fishtail center gauge with tip flat $f = P/8$ |
| `ts-05-electrolytic-derusting-circuit.webp` | Section 5.2 | Electrolytic rust-removal tank schematic showing DC power supply polarity (workpiece = negative cathode, mild-steel rebar = positive anodes), $\text{Na}_2\text{CO}_3$ bath, $\text{H}_2$ ventilation, and no-stainless-steel $\text{Cr(VI)}$ safety rule |
| `ts-06-handle-rehanging-and-restoration.webp` | Section 6.1 | (a) Hammer handle re-hanging showing hourglass eye, wood grain parallel to strike plane, $2/3$-eye kerf, hardwood wedge, and diagonal steel cross-wedge; (b) Cast-iron hand-plane sole lapping under lever-cap tension on a granite plate |

[^electrolytic-he]: Because cathodic electrolysis evolves atomic hydrogen on the steel surface before it pairs into $\text{H}_2$ gas bubbles, high-hardness spring steels ($> 55\text{ HRC}$, such as clock springs, thin feeler blades, or hardened files) can absorb hydrogen during prolonged electrolytic runs. Use neutral chelation instead for thin high-hardness springs, or bake parts at $190\text{ to }200^\circ\text{C}$ for 2 to 4 hours after electrolytic cleaning where temper permits. *(ASM Vol. 13A)*
