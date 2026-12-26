---
type: drill-set
generated: drill_to_md
drill: wshop-bench-layout-marking-out-hand
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Workshop Theory and Practice
semester: 2nd Year - 2nd Semester
topic: "Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting"
companion: "[[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting - Reviewer]]"
tags:
  - drill
---
# Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting - Reviewer]].

## Formulas from memory

> [!question]- BL1F1. Centerline height $h_c$ of a cylindrical shaft of diameter $D$ resting in a V-block of included angle $\theta$ (and simplified form for a $90^\circ$ V-block)
> $$h_c = h_v + \frac{D}{2\sin(\theta/2)} \xrightarrow{\theta = 90^\circ} h_v + \frac{D}{\sqrt{2}} \approx h_v + 0.7071\,D$$ where $h_v$ is the height of the theoretical V-groove vertex above the surface plate.

> [!question]- BL1F2. Polar-to-Cartesian bolt-circle hole coordinates $(x_k, y_k)$ and adjacent divider chord check $c$ for $n$ equally spaced holes
> $$x_k = x_0 + R\cos\theta_k, \qquad y_k = y_0 + R\sin\theta_k, \qquad c = 2R\sin\!\left(\frac{180^\circ}{n}\right)$$ where $(x_0, y_0)$ is the bolt-circle center from the datum edges and $R = D_{\text{PCD}}/2$.

> [!question]- BL1F3. Relationship between thread lead $L$, pitch $P$, number of starts $m$, threads per inch $n$, and helix angle $\lambda$
> $$L = mP, \qquad P = \frac{1}{n}, \qquad \tan\lambda = \frac{L}{\pi d_2}$$ where $d_2$ is the thread pitch diameter.

> [!question]- BL1F4. Cutting tap drill size ($\text{TDS}_{\text{cut}}$) for $60^\circ$ ISO metric and Unified inch threads at target percent thread engagement $\%T$
> $$\text{TDS}_{\text{cut}} = D - 0.01299\,(\%T)\,P \quad (\text{metric, mm}), \qquad \text{TDS}_{\text{cut}} = D - \frac{0.01299\,(\%T)}{n} \quad (\text{Unified, in.})$$ Standard engagement is $\%T = 75\%$; metric quick rule $\text{TDS} \approx D - P$ gives $76.98\%$.

> [!question]- BL1F5. Actual percent thread engagement $\%T_{\text{cut}}$ produced by a given drill diameter $d_{\text{drill}}$ for a $60^\circ$ cutting tap
> $$ \%T_{\text{cut}} = \frac{D - d_{\text{drill}}}{1.29904\,P} \times 100 = \frac{n\,(D - d_{\text{drill}})}{1.29904} \times 100 $$ where $1.29904\,P$ is the $100\%$ basic double thread depth.

> [!question]- BL1F6. Thread-forming (roll / chipless) tap drill size ($\text{TDS}_{\text{form}}$) for ISO metric and Unified inch threads
> $$\text{TDS}_{\text{form}} = D - 0.0068\,(\%T)\,P \quad (\text{metric, mm}), \qquad \text{TDS}_{\text{form}} = D - \frac{0.0068\,(\%T)}{n} \quad (\text{Unified, in.})$$ Forming taps need a larger pilot hole than cutting taps because metal flows radially inward.

> [!question]- BL1F7. Whitworth ($55^\circ$) cutting tap drill size ($\text{TDS}_{\text{BSW}}$)
> $$\text{TDS}_{\text{BSW}} = D - \frac{0.01281\,(\%T)}{n}$$ derived from the $55^\circ$ basic double depth of $1.28065\,P$ ($H = 0.96049\,P$).

> [!question]- BL1F8. Blind-hole cylindrical drill depth $L_{\text{cyl}}$ and total drill-tip depth $L_{\text{tip}}$ for a standard $118^\circ$ twist drill
> $$L_{\text{cyl}} = L_{\text{full}} + L_{\text{chamfer}} + L_{\text{chip}}, \qquad L_{\text{tip}} = L_{\text{cyl}} + \frac{d_{\text{drill}}}{2\tan(59^\circ)} \approx L_{\text{cyl}} + 0.300\,d_{\text{drill}}$$

> [!question]- BL1F9. NPT and BSPT pipe thread taper diameter change $\Delta D$ over engagement length $L$ and taper half-angle $\alpha_{\text{taper}}$
> $$\Delta D = \frac{L}{16} = 0.0625\,L, \qquad \alpha_{\text{taper}} = \arctan\!\left(\frac{1}{32}\right) = 1.7899^\circ \approx 1^\circ 47'$$ corresponding to a $1:16$ taper on diameter ($3/4\text{ in./ft}$).

> [!question]- BL1F10. Taper-pin small-end diameter $D_{\text{small}}$ from large-end diameter $D_{\text{large}}$, length $L$, and taper ratio $T$
> $$D_{\text{small}} = D_{\text{large}} - T\,L$$ with $T = 1/50$ for ISO metric taper pins (ISO 2339) and $T = 1/48$ ($1/4\text{ in./ft}$) for American Standard taper pins (ASME B18.8.2).

> [!question]- BL1F11. Minimum and maximum diametral clearances ($C_{\min}$ and $C_{\max}$) for a clearance fit between hole limits $(H_{\min}, H_{\max})$ and shaft limits $(S_{\min}, S_{\max})$
> $$C_{\min} = H_{\min} - S_{\max}, \qquad C_{\max} = H_{\max} - S_{\min}$$ (both in mm or $\mu\text{m}$; tightest fit pairs smallest hole with largest shaft).

> [!question]- BL1F12. Minimum hand-scraping passes $N_{\text{passes}}$ and Prussian-blue bearing-contact area percentage $\%A_{\text{bearing}}$
> $$N_{\text{passes}} = \left\lceil \frac{e_{\text{flat}}}{t_{\text{pass}}} \right\rceil, \qquad \%A_{\text{bearing}} = \frac{n_{\text{spots}}\,A_{\text{spot}}}{A_{\text{grid}}} \times 100$$ where $t_{\text{pass}} \approx 0.005\text{ to }0.015\text{ mm}$ and standard metric grid $A_{\text{grid}} = 25 \times 25 = 625\text{ mm}^2$.


## Problems with fresh numbers

### BL1P1

A steel cover plate has two machined datum edges ($x = 0$ on the left, $y = 0$ on the bottom). A 12-hole equally spaced bolt circle of pitch circle diameter $D_{\text{PCD}} = 160\text{ mm}$ is centered at $(x_0, y_0) = (145.0\text{ mm}, 120.0\text{ mm})$, with Hole 1 located at $\theta_1 = 42^\circ$ above the $+x$ axis.

> [!question]- Part 1. Find the straight-line divider chord check $c$ between two adjacent holes in mm.
> **Hint**
>
> $R = D_{\text{PCD}}/2$ and $c = 2R\sin(180^\circ / n)$
>
> **Work**
>
> $R = 160/2 = 80.0\text{ mm}$; $c = 2(80.0)\sin(180^\circ/12) = 41.41\text{ mm}$
>
> **Answer:** $c = 41.41$ mm

> [!question]- Part 2. Find the Vernier height-gauge Cartesian coordinates $(x_1, y_1)$ of Hole 1 in mm.
> **Hint**
>
> $x_1 = x_0 + R\cos\theta_1$ and $y_1 = y_0 + R\sin\theta_1$
>
> **Work**
>
> $x_1 = 145.0 + 80.0\cos(42^\circ) = 204.45\text{ mm}$; $y_1 = 120.0 + 80.0\sin(42^\circ) = 173.53\text{ mm}$
>
> **Answer:** $x_1 = 204.45$ mm; $y_1 = 173.53$ mm

### BL1P2

A cylindrical steel shaft of diameter $D = 1.500\text{ in.}$ rests in a standard $90^\circ$ V-block whose theoretical V-groove vertex sits $h_v = 26.00\text{ mm}$ above a granite surface plate.

> [!question]- Part 1. Find the Vernier height-gauge setting $h_c$ in mm to scribe the horizontal centerline across the shaft end.
> **Hint**
>
> Convert $D$ to mm ($1\text{ in.} = 25.4\text{ mm}$), then $h_c = h_v + D/\sqrt{2}$.
>
> **Work**
>
> $D = 1.500 \times 25.4 = 38.10\text{ mm}$; $h_c = 26.00 + 38.10/\sqrt{2} = 52.94\text{ mm}$
>
> **Answer:** $h_c = 52.94$ mm

> [!question]- Part 2. Find the height $h_{\text{top}}$ of the shaft's top surface above the surface plate in mm.
> **Hint**
>
> $h_{\text{top}} = h_c + D/2$
>
> **Work**
>
> $h_{\text{top}} = 52.94 + 38.10/2 = 71.99\text{ mm}$
>
> **Answer:** $h_top = 71.99$ mm

### BL1P3

An ISO metric internal thread $\text{M}18 \times 1.25$ ($D = 18.0\text{ mm}$, $P = 1.25\text{ mm}$) is to be produced in mild steel. Target thread engagement is $80\%$ for a cutting tap and $60\%$ for a thread-forming (roll) tap.

> [!question]- Part 1. Find the exact cutting tap drill size $\text{TDS}_{\text{cut}}$ in mm.
> **Hint**
>
> $\text{TDS}_{\text{cut}} = D - 0.01299(\%T)P$
>
> **Work**
>
> $\text{TDS}_{\text{cut}} = 18.0 - 0.01299(80)(1.25) = 16.70\text{ mm}$
>
> **Answer:** $TDS_cut = 16.70$ mm

> [!question]- Part 2. Find the exact thread-forming (roll) tap drill size $\text{TDS}_{\text{form}}$ in mm.
> **Hint**
>
> $\text{TDS}_{\text{form}} = D - 0.0068(\%T)P$
>
> **Work**
>
> $\text{TDS}_{\text{form}} = 18.0 - 0.0068(60)(1.25) = 17.49\text{ mm}$
>
> **Answer:** $TDS_form = 17.49$ mm

### BL1P4

A Unified $60^\circ$ internal thread has nominal major diameter $D = 0.4375\text{ in.}$ and $n = 13\text{ TPI}$. The shop targets $80\%$ thread engagement with a cutting tap, and the nearest available standard drill bit measures $d_{\text{drill}} = 0.3536\text{ in.}$

> [!question]- Part 1. Find the theoretical cutting tap drill size $\text{TDS}$ in inches.
> **Hint**
>
> $\text{TDS} = D - 0.01299(\%T)/n$
>
> **Work**
>
> $\text{TDS} = 0.4375 - 0.01299(80)/13 = 0.3576\text{ in.}$
>
> **Answer:** $TDS = 0.3576$ in.

> [!question]- Part 2. Find the actual percent thread engagement $\%T$ produced by the $0.3536\text{ in.}$ drill.
> **Hint**
>
> $\%T = \frac{n(D - d_{\text{drill}})}{1.29904} \times 100$
>
> **Work**
>
> $\%T = \frac{ 13(0.4375 - 0.3536) }{1.29904} \times 100 = 84.0\%$
>
> **Answer:** $%T = 83.96$ %

### BL1P5

A blind $\text{M}20 \times 2.50$ hole requires $L_{\text{full}} = 26.0\text{ mm}$ of full thread using a tap with a $5P$ chamfer allowance and a $3P$ chip clearance pocket at the bottom. The pilot hole is drilled with a standard $118^\circ$-point twist drill of diameter $d_{\text{drill}} = 17.50\text{ mm}$.

> [!question]- Part 1. Find the required cylindrical drill depth $L_{\text{cyl}}$ in mm.
> **Hint**
>
> $L_{\text{cyl}} = L_{\text{full}} + L_{\text{chamfer}} + L_{\text{chip}}$
>
> **Work**
>
> $L_{\text{chamfer}} = 5(2.50) = 12.50\text{ mm}$, $L_{\text{chip}} = 3(2.50) = 7.50\text{ mm}$; $L_{\text{cyl}} = 26.0 + 12.50 + 7.50 = 46.00\text{ mm}$
>
> **Answer:** $L_cyl = 46.00$ mm

> [!question]- Part 2. Find the total drill-tip depth $L_{\text{tip}}$ in mm (including the $118^\circ$ drill point cone).
> **Hint**
>
> $L_{\text{cone}} = d_{\text{drill}} / (2\tan 59^\circ)$ and $L_{\text{tip}} = L_{\text{cyl}} + L_{\text{cone}}$
>
> **Work**
>
> $L_{\text{cone}} = 17.50 / (2\tan 59^\circ) = 5.26\text{ mm}$; $L_{\text{tip}} = 46.00 + 5.26 = 51.26\text{ mm}$
>
> **Answer:** $L_tip = 51.26$ mm

### BL1P6

(a) A mild-steel stud is to be externally threaded $\text{M}20 \times 3.00$ with a round split die using a $0.06\text{ mm}$ blank undersize. (b) Separately, a standard $1:16$ NPT steel pipe has an outside diameter $D_{\text{OD}} = 1.315\text{ in.}$ at the gauge plane and an effective external thread length $L_2 = 0.700\text{ in.}$

> [!question]- Part 1. For the $\text{M}20 \times 3.00$ stud, find the recommended blank rod diameter $d_{\text{blank}}$ and the external minor diameter $d_3$ (for the $45^\circ$ lead chamfer) in mm.
> **Hint**
>
> $d_{\text{blank}} = D - \text{undersize}$ and $d_3 = D - 1.2269\,P$
>
> **Work**
>
> $d_{\text{blank}} = 20.00 - 0.06 = 19.94\text{ mm}$; $d_3 = 20.00 - 1.2269(3.00) = 16.32\text{ mm}$
>
> **Answer:** $d_blank = 19.94$ mm; $d_3 = 16.32$ mm

> [!question]- Part 2. For the NPT pipe, find the total diameter reduction $\Delta D$ and the small-end diameter $d_{\text{small}}$ in inches.
> **Hint**
>
> $\Delta D = L_2 / 16$ and $d_{\text{small}} = D_{\text{OD}} - \Delta D$
>
> **Work**
>
> $\Delta D = 0.700/16 = 0.0437\text{ in.}$; $d_{\text{small}} = 1.315 - 0.0437 = 1.2712\text{ in.}$
>
> **Answer:** $Delta D = 0.04375$ in.; $d_small = 1.2712$ in.

### BL1P7

(a) A $20\text{ mm}$ hand-reamed locating bore has hole limits $20.000\text{ to }20.018\text{ mm}$ mating with a shaft of limits $19.971\text{ to }19.984\text{ mm}$. (b) An ISO $1:50$ metric taper pin has large-end diameter $D_{\text{large}} = 8.50\text{ mm}$ and length $L = 75.0\text{ mm}$.

> [!question]- Part 1. Find the minimum diametral clearance $C_{\min}$ and maximum diametral clearance $C_{\max}$ of the bore-shaft fit in mm.
> **Hint**
>
> $C_{\min} = H_{\min} - S_{\max}$ and $C_{\max} = H_{\max} - S_{\min}$
>
> **Work**
>
> $C_{\min} = 20.000 - 19.984 = 0.016\text{ mm}$; $C_{\max} = 20.018 - 19.971 = 0.047\text{ mm}$
>
> **Answer:** $C_min = 0.01600$ mm; $C_max = 0.04700$ mm

> [!question]- Part 2. Find the small-end diameter $D_{\text{small}}$ of the ISO $1:50$ taper pin in mm.
> **Hint**
>
> $D_{\text{small}} = D_{\text{large}} - (1/50)L$
>
> **Work**
>
> $D_{\text{small}} = 8.50 - 75.0/50 = 7.00\text{ mm}$
>
> **Answer:** $D_small = 7.000$ mm

### BL1P8

A cast-iron machine slideway measures $e_{\text{flat}} = 0.100\text{ mm}$ convex along its length against a master straightedge. Each hand-scraping pass removes an average depth of $t_{\text{pass}} = 0.009\text{ mm}$ from the high zone. After finishing, a standard $25\text{ mm} \times 25\text{ mm}$ inspection square shows $24$ Prussian-blue bearing spots with an average spot area of $12.5\text{ mm}^2$.

> [!question]- Part 1. Find the minimum whole number of full scraping passes $N_{\text{passes}}$ required to bring the way flat.
> **Hint**
>
> Divide $e_{\text{flat}}$ by $t_{\text{pass}}$ and round up to the next whole pass.
>
> **Work**
>
> $N_{\text{exact}} = 0.100/0.009 = 11.11 \implies N_{\text{passes}} = 12\text{ passes}$
>
> **Answer:** $N_passes = 12.00$ passes

> [!question]- Part 2. Find the Prussian-blue bearing-contact area percentage $\%A_{\text{bearing}}$ on the $25\text{ mm} \times 25\text{ mm}$ grid.
> **Hint**
>
> $A_{\text{grid}} = 625\text{ mm}^2$ and $\%A_{\text{bearing}} = (n_{\text{spots}} A_{\text{spot}} / A_{\text{grid}}) \times 100$
>
> **Work**
>
> $A_{\text{contact}} = 24 \times 12.5 = 300.0\text{ mm}^2$; $\%A_{\text{bearing}} = (300.0/625) \times 100 = 48.0\%$
>
> **Answer:** $%A_bearing = 48.00$ %


## Terms

> [!question]- BL1T1. Surface plate (and its three ASME B89.3.7 accuracy grades)
> A thick, stress-relieved cast-iron or black granite reference plane for layout and inspection. Grades from tightest to loosest: **Grade AA (Laboratory, $1\times$)**, **Grade A (Inspection, $2\times$)**, and **Grade B (Tool Room, $4\times$)**.

> [!question]- BL1T2. Layout medium (Dykem blue, copper sulfate, chalk/whitewash, soft lead pencil)
> A thin surface coating applied before marking out so scribed lines stand out clearly: layout dye on bright steel/brass, copper sulfate on clean steel/iron, chalk or whitewash on rough castings/forgings, and soft lead pencil on aluminum.

> [!question]- BL1T3. Witness circle
> A circle scribed with dividers centered on a prick-punch dimple, matching the final drill diameter so the operator can spot drill drift early before the twist drill cuts to full diameter.

> [!question]- BL1T4. Combination set (and its three interchangeable heads)
> A graduated steel blade fitted with a **square head** ($90^\circ$ and $45^\circ$), a **center head** (locating centers of round bars), and a **protractor head** ($180^\circ$ swivel). A dial gauge is not part of a combination set.

> [!question]- BL1T5. Trammel (beam compass) and hermaphrodite (odd-leg / Jenny) caliper
> A **trammel** uses sliding scriber heads on a rigid beam to scribe circles larger than spring dividers can reach ($R > 150\text{ mm}$). A **hermaphrodite caliper** pairs one bent leg and one scriber leg to scribe lines parallel to an edge or locate bar centers.

> [!question]- BL1T6. Pitch diameter ($d_2$ or $E$)
> The diameter of an imaginary coaxial cylinder passing through the thread flanks where groove width equals ridge width; it governs whether an external bolt fits its internal nut.

> [!question]- BL1T7. Spiral-point (gun) tap vs. spiral-flute tap
> A **spiral-point (gun) tap** has an angled shear at the point that pushes chips forward ahead of the tap (through-holes only); a **spiral-flute tap** has helical flutes that pull stringy chips upward and out (blind holes in ductile metals).

> [!question]- BL1T8. Round split (button) die vs. solid hexagonal die (die nut)
> A **round split die** has a radial split and adjusting screw ($\pm 0.1\text{ mm}$) to cut new external threads in rough and finish passes; a **solid hex die (die nut)** is non-adjustable and used only to chase or clean damaged threads.

> [!question]- BL1T9. Draw filing and safe-edge file
> **Draw filing** pulls a single-cut smooth file sideways perpendicular to its blade to remove cross-file ridges and finish a face flat to size. A **safe-edge file** (hand or pillar file) has one smooth toothless edge to protect an adjacent $90^\circ$ shoulder.

> [!question]- BL1T10. Frosting (flaking) in hand scraping
> Cutting shallow crescent-shaped pockets across scraped bearing islands after reaching target spot density ($20\text{ to }25+$ spots/in$^2$) so lubricating oil stays trapped and prevents stick-slip chatter.


## Theory check

> [!question]- BL1C1. Why must aluminum sheet or plate be marked out with a soft lead pencil instead of a hardened steel scriber?
> A steel scriber cuts through aluminum's protective oxide film and leaves sharp notch grooves that concentrate stress and trigger fatigue cracks or localized corrosion; a soft lead pencil marks clearly without scoring the metal.

> [!question]- BL1C2. Why do modern metrology and machine shops prefer black diabase granite surface plates over cast iron?
> Black granite does not rust, is non-magnetic, expands less with room temperature changes, and chips inward if struck instead of raising a metal burr that ruins flatness.

> [!question]- BL1C3. How do ISO metric, Unified inch, and Whitworth thread callouts differ in flank angle and internal/external fit letters?
> ISO metric and Unified threads use a **$60^\circ$** flank angle, while Whitworth (BSW/BSF/BSPT) uses **$55^\circ$** with rounded crests/roots. In Unified, **A = external** and **B = internal** (`2A/2B`); in ISO metric, **lowercase = external** (`6g`) and **uppercase = internal** (`6H`).

> [!question]- BL1C4. Why is $75\%$ thread engagement standard in shop tapping instead of $100\%$?
> Increasing thread height from $75\%$ to $100\%$ adds less than $5\%$ static stripping strength while roughly tripling tapping torque and tap breakage risk.

> [!question]- BL1C5. Why does a thread-forming (roll) tap require a significantly larger pilot hole than a cutting tap of the same nominal size?
> A cutting tap removes metal outward to cut grooves, whereas a chipless forming tap plastically displaces metal radially inward to raise the thread crests; a cutting-size hole leaves nowhere for metal to flow and shatters the tap.

> [!question]- BL1C6. What cutting fluid rules apply when hand tapping mild steel, aluminum, cast iron, and free-machining brass?
> Use sulfurized cutting oil (or lard oil) for mild steel, kerosene or aluminum tapping fluid for aluminum to prevent galling, and tap **cast iron and free-machining brass dry** (oil turns cast-iron dust into abrasive grinding paste).

> [!question]- BL1C7. Why should a round steel blank be turned $0.05\text{ to }0.15\text{ mm}$ undersize and chamfered at $45^\circ$ before threading with a hand die?
> Metal flows slightly outward toward the crests during die cutting, so undersizing prevents root crowding and torn crests; the $45^\circ$ chamfer acts as a conical pilot that centers the die's chamfered lead teeth squarely.

> [!question]- BL1C8. Why do quality hand reamers use left-hand spiral flutes for a clockwise cut, and why must you never rotate a hand reamer counterclockwise?
> Left-hand spiral flutes push gently backward against feed to prevent corkscrew self-feeding and chatter. Rotating a hand reamer backward wedges chips behind the margins, chipping the razor edges and scoring the finished bore.

> [!question]- BL1C9. Why does rubbing two cast-iron plates together fail to guarantee flatness, and how does Whitworth's three-plate method solve it (plus the lapping hardness rule)?
> Two plates can mate $100\%$ as matching concave and convex spheres ($\kappa_A = -\kappa_B$). Spotting all three pairs ($A\text{-}B$, $B\text{-}C$, $C\text{-}A$) enforces $\kappa_A = \kappa_B = \kappa_C = 0$ (a true plane). In bench lapping, the lap must always be **softer** than the workpiece so loose abrasive embeds in the lap and micro-cuts the harder part.
