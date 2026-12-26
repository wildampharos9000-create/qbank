---
type: drill-set
generated: drill_to_md
drill: wshop-workshop-joining-sheet-metal
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Workshop Theory and Practice
semester: 2nd Year - 2nd Semester
topic: "Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking"
companion: "[[Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking - Reviewer]]"
tags:
  - drill
---
# Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking - Reviewer]].

## Formulas from memory

> [!question]- WJ1F1. Required overlap length $L$ for a flat capillary soldered or brazed lap joint under axial load $F$
> $$L = \frac{F}{\tau_{\text{allow}}\,w}$$ where $F$ is axial load ($\text{N}$), $\tau_{\text{allow}}$ is allowable filler shear stress ($\text{MPa}$), and $w$ is strip width ($\text{mm}$).

> [!question]- WJ1F2. Required overlap length $L$ and shop minimum rule for a brazed cylindrical tube sleeve of outer diameter $D$ and wall thickness $t$
> $$L = \frac{F}{\pi D\,\tau_{\text{allow}}}, \qquad L_{\text{shop}} \ge 3t$$ where $D$ is tube OD ($\text{mm}$) and $t$ is wall thickness ($\text{mm}$).

> [!question]- WJ1F3. Total combined oxy-acetylene gas consumption $V_{\text{total}}$ for a weld seam of length $L$
> $$V_{\text{total}} = (V_o + V_a)\,L$$ where $V_o$ and $V_a$ are oxygen and acetylene rates ($\text{ft}^3/\text{ft}$ or $\text{L/m}$), with $1\text{ ft}^3 = 0.028317\text{ m}^3$.

> [!question]- WJ1F4. Oxy-fuel cutting or welding travel time $t$ for cut length $L$ at travel speed $v$
> $$t = \frac{L}{v}$$ with consistent length and speed units (for a lengthwise plate cut, use the longer plate side; $1\text{ ft} = 304.8\text{ mm}$).

> [!question]- WJ1F5. Net linear heat input $H_{\text{net}}$ in Shielded Metal Arc Welding (SMAW)
> $$H_{\text{net}} = \frac{\eta\,V\,I}{v}$$ where $\eta$ is thermal efficiency ($0.75$ to $0.85$), $V$ is arc voltage ($\text{V}$), $I$ is current ($\text{A}$), and $v$ is travel speed ($\text{mm/s}$, giving $\text{J/mm}$).

> [!question]- WJ1F6. Sheet-metal blank allowances for a grooved lock seam (finished width $W$) and a wired edge (wire diameter $d_w$)
> $$\text{Grooved seam allowance} = 3W \quad (1.5W \text{ per side}), \qquad \text{Wired-edge allowance} \approx 2.5\,d_w$$

> [!question]- WJ1F7. Sheet-metal bend allowance $BA$ for bend angle $\theta$ (degrees), inside radius $R$, thickness $t$, and neutral-axis factor $K$
> $$BA = \frac{\pi}{180}\,\theta\,(R + K\,t)$$ where $\theta = 180^\circ - \text{included angle}$ and $K = t_{\text{NA}}/t$.

> [!question]- WJ1F8. Outside setback $OSSB$ and bend deduction $BD$ for a sheet-metal bend of angle $\theta$ (degrees)
> $$OSSB = (R + t)\tan\!\left(\frac{\theta}{2}\right), \qquad BD = 2\,OSSB - BA$$ For a $90^\circ$ bend, $\tan(45^\circ) = 1$, so $OSSB = R + t$.

> [!question]- WJ1F9. Multi-bend sheet-metal flat blank length $L_{\text{flat}}$ from outside mold-line lengths $L_i$ and bend deductions $BD_j$
> $$L_{\text{flat}} = \sum_{i=1}^{n+1} L_i - \sum_{j=1}^{n} BD_j$$ Equivalently, sum the straight flats (each minus its adjacent setbacks) plus $\sum BA_j$.

> [!question]- WJ1F10. Hand-forging volume conservation relation with scale-loss factor $k_s$
> $$V_{\text{initial}} = k_s\,V_{\text{final}} \implies A_1 L_1 = k_s\,A_2 L_2$$ where $k_s = 1 + \text{scale loss}$ (typically $1.03$ to $1.05$, or $1.00$ when neglected).

> [!question]- WJ1F11. Pattern external OD and core-box internal bore ID with machining allowance $m$ per face and linear shrinkage $s$
> $$\text{OD}_{\text{pat}} = (\text{OD}_{\text{fin}} + 2m)(1 + s), \qquad \text{ID}_{\text{core}} = (\text{ID}_{\text{fin}} - 2m)(1 + s)$$ with $s = (\text{mm/m})/1000$.

> [!question]- WJ1F12. Total external diameter increase $\Delta\text{OD}_{\text{draft}}$ due to external draft angle $\alpha$ over pattern height $H_{\text{pat}}$
> $$\Delta\text{OD}_{\text{draft}} = 2\,H_{\text{pat}}\tan\alpha$$ added radially outward toward the parting plane.


## Problems with fresh numbers

### WJ1P1

A 40 mm outer-diameter copper tube (1.8 mm wall thickness) is brazed into a brass sleeve using a silver filler with an allowable shear stress of $\tau_{\text{allow}} = 35$ MPa. The joint carries an axial tensile load of 11.5 kN.

> [!question]- Part 1. Find the minimum overlap length $L_{\text{shear}}$ required by shear stress alone (in mm).
> **Hint**
>
> $A_s = F / \tau_{\text{allow}}$ and $L_{\text{shear}} = A_s / (\pi D)$.
>
> **Work**
>
> $A_s = (11.5 \times 1000)/35 = 328.57\text{ mm}^2$; $L_{\text{shear}} = 328.57 / (\pi \times 40) = 2.61\text{ mm}$.
>
> **Answer:** $L_shear = 2.615$ mm

> [!question]- Part 2. Find the governing minimum overlap length $L_{\text{gov}}$ after checking the $L \ge 3t$ shop rule (in mm).
> **Hint**
>
> Compare $L_{\text{shear}}$ with $L_{\text{shop}} = 3t$ and take the larger value.
>
> **Work**
>
> $L_{\text{shop}} = 3(1.8) = 5.40\text{ mm}$; $L_{\text{gov}} = \max(2.61, 5.40) = 5.40\text{ mm}$.
>
> **Answer:** $L_gov = 5.400$ mm

### WJ1P2

In a welding shop, a $4\text{ ft} \times 6\text{ ft}$ mild-steel plate is cut lengthwise by an oxy-acetylene torch moving at 260 mm/min. Separately, a 3.5 ft weld seam uses 8 $\text{ft}^3/\text{ft}$ of oxygen and 7 $\text{ft}^3/\text{ft}$ of acetylene.

> [!question]- Part 1. Find the lengthwise cutting time $t$ in minutes.
> **Hint**
>
> A lengthwise cut runs along the longer side ($1\text{ ft} = 304.8\text{ mm}$); $t = L / v$.
>
> **Work**
>
> $L = 6 \times 304.8 = 1,828.80\text{ mm}$; $t = 1,828.80 / 260 = 7.03\text{ min}$.
>
> **Answer:** $t = 7.034$ min

> [!question]- Part 2. Find the total combined gas consumption for the weld seam in $\text{ft}^3$ and in $\text{m}^3$.
> **Hint**
>
> $V_{\text{total}} = (V_o + V_a)L$ and $1\text{ ft}^3 = 0.028317\text{ m}^3$.
>
> **Work**
>
> $V = (8 + 7)(3.5) = 52.50\text{ ft}^3$; $V_{\text{SI}} = 52.50 \times 0.028317 = 1.49\text{ m}^3$.
>
> **Answer:** $V_ft3 = 52.50$ ft^3; $V_m3 = 1.487$ m^3

### WJ1P3

A single SMAW pass with an E7018 electrode runs at 105 A, 26 V, and a travel speed of 165 mm/min, with thermal efficiency $\eta = 0.75$.

> [!question]- Part 1. Find the total arc power $P_{\text{arc}}$ in W.
> **Hint**
>
> $P_{\text{arc}} = V I$.
>
> **Work**
>
> $P_{\text{arc}} = (26)(105) = 2,730\text{ W}$.
>
> **Answer:** $P_arc = 2,730$ W

> [!question]- Part 2. Compute the net linear heat input $H_{\text{net}}$ in $\text{kJ/mm}$.
> **Hint**
>
> Convert travel speed to $\text{mm/s}$, then $H_{\text{net}} = \eta V I / v$ (divide $\text{J/mm}$ by $1000$).
>
> **Work**
>
> $v = 165/60 = 2.75\text{ mm/s}$; $H_{\text{net}} = (0.75)(2,730) / (2.75 \times 1000) = 0.745\text{ kJ/mm}$.
>
> **Answer:** $H_net = 0.7445$ kJ/mm

### WJ1P4

A cylindrical galvanized-iron container has finished diameter $D = 150$ mm and finished height $H = 280$ mm. Its vertical joint is a grooved lock seam of finished width $W = 5.0$ mm (total allowance $3W$). The top rim has a wired edge around a $d_w = 3.2$ mm wire (allowance $2.5\,d_w$), and the bottom has a 5.0 mm flange allowance.

> [!question]- Part 1. Find the required rectangular blank length $L_{\text{blank}}$ and height $H_{\text{blank}}$ in mm.
> **Hint**
>
> $L_{\text{blank}} = \pi D + 3W$ and $H_{\text{blank}} = H + 2.5\,d_w + f_b$.
>
> **Work**
>
> $L_{\text{blank}} = \pi(150) + 3(5.0) = 486.24\text{ mm}$; $H_{\text{blank}} = 280 + 2.5(3.2) + 5.0 = 293.00\text{ mm}$.
>
> **Answer:** $L_blank = 486.24$ mm; $H_blank = 293.00$ mm

> [!question]- Part 2. Find the total blank area $A_{\text{blank}}$ in $\text{m}^2$.
> **Hint**
>
> Multiply $L_{\text{blank}}$ by $H_{\text{blank}}$ and divide by $10^6$.
>
> **Work**
>
> $A_{\text{blank}} = (486.24 \times 293.00) / 10^6 = 0.1425\text{ m}^2$.
>
> **Answer:** $A_blank = 0.1425$ m^2

### WJ1P5

A mild-steel bracket of thickness $t = 2.00$ mm has two bends of inside radius $R = 3.0$ mm and $K = 0.38$. Measured to the outside mold-line intersections, the left flange is $A = 50$ mm (bent $\theta_1 = 90^\circ$), the middle web is $B = 110$ mm, and the right flange is $C = 55$ mm (bent $\theta_2 = 45^\circ$ from flat, giving a $135^\circ$ included angle).

> [!question]- Part 1. Compute the bend deduction $BD_1$ for the $90^\circ$ bend and $BD_2$ for the $45^\circ$ bend (in mm).
> **Hint**
>
> $BA = (\pi/180)\theta(R + Kt)$, $OSSB = (R+t)\tan(\theta/2)$, and $BD = 2\,OSSB - BA$.
>
> **Work**
>
> $BA_1 = 5.906\text{ mm}$, $OSSB_1 = 5.000\text{ mm}$, $BD_1 = 4.094\text{ mm}$; $BA_2 = 2.953\text{ mm}$, $OSSB_2 = 2.071\text{ mm}$, $BD_2 = 1.189\text{ mm}$.
>
> **Answer:** $BD_1 = 4.094$ mm; $BD_2 = 1.189$ mm

> [!question]- Part 2. Find the required flat blank length $L_{\text{flat}}$ in mm.
> **Hint**
>
> $L_{\text{flat}} = A + B + C - BD_1 - BD_2$.
>
> **Work**
>
> $L_{\text{flat}} = 50 + 110 + 55 - 4.094 - 1.189 = 209.72\text{ mm}$.
>
> **Answer:** $L_flat = 209.72$ mm

### WJ1P6

A 24 mm diameter mild-steel round bar is hot-upset at one end to form a cylindrical bolt head 40 mm in diameter and 14 mm tall, leaving an un-upset shank 120 mm long. Allow 4% forging scale loss on the heated upset head volume.

> [!question]- Part 1. Find the length of 24 mm bar consumed by the upset head $L_{\text{upset}}$ (in mm).
> **Hint**
>
> Use $A_{\text{bar}} L_{\text{upset}} = k_s A_{\text{head}} h_{\text{head}}$, so $L_{\text{upset}} = k_s (d_{\text{head}}/d_{\text{bar}})^2 h_{\text{head}}$.
>
> **Work**
>
> $L_{\text{upset}} = 1.04 \times (40/24)^2 \times 14 = 40.44\text{ mm}$.
>
> **Answer:** $L_upset = 40.44$ mm

> [!question]- Part 2. Find the total starting bar length $L_{\text{total}}$ required (in mm).
> **Hint**
>
> Add the un-upset shank length to $L_{\text{upset}}$.
>
> **Work**
>
> $L_{\text{total}} = 120 + 40.44 = 160.44\text{ mm}$.
>
> **Answer:** $L_total = 160.44$ mm

### WJ1P7

A $30\text{ mm} \times 30\text{ mm}$ square mild-steel billet 130 mm long is hand-forged (drawn out) into a 18 mm diameter round rod. Neglect forging scale loss.

> [!question]- Part 1. Find the finished length $L_{\text{out}}$ of the 18 mm round rod (in mm).
> **Hint**
>
> Equate billet volume $a^2 L_{\text{bil}}$ to round-rod volume $(\pi/4) d_{\text{out}}^2 L_{\text{out}}$.
>
> **Work**
>
> $V = 30^2(130) = 117,000\text{ mm}^3$; $A_{\text{out}} = (\pi/4)(18)^2 = 254.47\text{ mm}^2$; $L_{\text{out}} = 117,000 / 254.47 = 459.78\text{ mm}$.
>
> **Answer:** $L_out = 459.78$ mm

### WJ1P8

A cast pulley hub has finished machined dimensions: $\text{OD} = 200$ mm, cored bore $\text{ID} = 60$ mm, and height $H = 120$ mm. Machining allowance is $m = 2.5$ mm per machined surface (OD, bore, top, and bottom), linear shrinkage allowance is 16 mm/m, and external draft is $1.5^\circ$ added radially outward toward the parting plane over the full pattern height.

> [!question]- Part 1. Find the pattern base outer diameter $\text{OD}_{\text{pat}}$ and the core-box bore diameter $\text{ID}_{\text{core}}$ (in mm).
> **Hint**
>
> Add $2m$ externally and subtract $2m$ from the cored bore, then multiply both by $(1 + s)$.
>
> **Work**
>
> $\text{OD}_{\text{pat}} = (200 + 2\times2.5)(1 + 0.016) = 208.28\text{ mm}$; $\text{ID}_{\text{core}} = (60 - 2\times2.5)(1 + 0.016) = 55.88\text{ mm}$.
>
> **Answer:** $OD_pat = 208.28$ mm; $ID_core = 55.88$ mm

> [!question]- Part 2. Find the pattern height $H_{\text{pat}}$ and parting-plane outer diameter $\text{OD}_{\text{part}}$ including external draft (in mm).
> **Hint**
>
> $H_{\text{pat}} = (H + 2m)(1 + s)$ and $\text{OD}_{\text{part}} = \text{OD}_{\text{pat}} + 2 H_{\text{pat}} \tan\alpha$.
>
> **Work**
>
> $H_{\text{pat}} = (120 + 2\times2.5)(1 + 0.016) = 127.00\text{ mm}$; $\Delta\text{OD} = 2(127.00)\tan(1.5^\circ) = 6.65\text{ mm}$; $\text{OD}_{\text{part}} = 208.28 + 6.65 = 214.93\text{ mm}$.
>
> **Answer:** $H_pat = 127.00$ mm; $OD_part = 214.93$ mm


## Terms

> [!question]- WJ1T1. Capillary joining (soldering vs. brazing temperature boundary)
> Joining solid base metals by drawing molten non-ferrous filler into a tight gap ($0.025$ to $0.20\text{ mm}$). Soldering uses filler melting $\le 450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$) and brazing uses filler $> 450\ ^\circ\text{C}$ under AWS A3.0 (PSME Code 2008 cites $425\ ^\circ\text{C}$ / $800\ ^\circ\text{F}$).

> [!question]- WJ1T2. Sweating vs. wiping in soft soldering
> Sweating pre-tins two mating faces, clamps them together, and reheats until the films unite. Wiping pours pasty 30Sn-70Pb solder around lead pipes and shapes a tapered collar with a greased cloth pad.

> [!question]- WJ1T3. Braze welding (bronze welding)
> Depositing brass or bronze filler directly into an open beveled V-groove without capillary draw or melting the base metal; widely used to repair cracked gray cast-iron housings.

> [!question]- WJ1T4. Oxy-acetylene neutral, carburizing, and oxidizing flames
> Neutral ($1:1$ ratio) is standard for mild/stainless steel, cast iron, Cu, and Al; carburizing (excess $\text{C}_2\text{H}_2$, white feather) suits high-carbon steel and hardfacing; oxidizing (excess $\text{O}_2$, pointed cone) suits brass and bronze to suppress zinc fuming.

> [!question]- WJ1T5. AWS SMAW electrode designation `E XX Y Z`
> `E` = arc electrode; `XX` = minimum weld tensile strength in ksi (e.g., `70` = $70\text{ ksi}$); `Y` = welding position (`1` all positions, `2` flat/horizontal fillet); `Z` = flux coating chemistry and current type (`0` cellulose Na/DCEP, `8` low-H iron powder/AC-DCEP).

> [!question]- WJ1T6. MSG/USS vs. B&S/AWG sheet-metal gauges
> Thickness numbering systems where higher gauge numbers mean thinner sheets: MSG/USS is used for ferrous sheets (mild, galvanized, stainless steel) while B&S/AWG is used for non-ferrous sheets (aluminum, copper, brass) and wire.

> [!question]- WJ1T7. Sheet-metal bench stakes (blowhorn, half-moon, funnel, hatchet)
> Hardened steel anvil forms in a bench plate: blowhorn forms tapered pipes, half-moon works edges and flanges on circular discs, funnel forms cones, and hatchet makes sharp bends and hems.

> [!question]- WJ1T8. Grooved lock seam, Pittsburgh lock seam, and double seam
> Mechanical sheet joints: grooved seam interlocks two $180^\circ$ hooks flattened with a hand groover ($3W$ allowance); Pittsburgh lock joins rectangular HVAC duct corners; double seam folds a cylindrical body and circular bottom disc together twice.

> [!question]- WJ1T9. Anvil hardy hole vs. pritchel hole
> The hardy hole is the square through-hole in the anvil heel that holds bottom-tool shanks without spinning; the pritchel hole is the round through-hole that gives clearance for hot-punched slugs.

> [!question]- WJ1T10. Upsetting, drawing out, and swaging in hand forging
> Upsetting hammers axially to thicken and shorten heated stock (bolt heads); drawing out hammers across stock to thin and lengthen it; swaging rotates a heated round rod between grooved top and bottom swages to remove bends and true the diameter.

> [!question]- WJ1T11. Cope, drag, cheek, and core print in bench molding
> In a foundry flask, the cope is the top half, the drag is the bottom half, and the cheek is the middle frame of a three-part flask. Core prints are projections on a pattern that leave seats in the sand to anchor internal cores.

> [!question]- WJ1T12. Fettling and shakeout in foundry practice
> Shakeout knocks the cooled casting free from the sand mold; fettling cleans the rough casting by cutting off sprues, risers, and fins and removing adhering sand by chipping and grinding.


## Theory check

> [!question]- WJ1C1. Why must a sheet-metal joint soldered with muriatic acid ($\text{HCl}$) or zinc chloride flux be washed immediately, whereas a rosin-fluxed electrical joint does not?
> Muriatic acid and zinc chloride are corrosive inorganic fluxes whose residue continues reacting with atmospheric moisture and eating the metal; rosin is a non-corrosive organic flux that turns inert on cooling.

> [!question]- WJ1C2. Why is free acetylene capped at $15\text{ psig}$ ($103\text{ kPa}$), why are acetylene cylinders kept upright, and why must oxygen fittings stay oil-free?
> Free gaseous acetylene decomposes explosively above $15\text{ psig}$; cylinders dissolve it in liquid acetone inside a porous filler so upright storage keeps acetone out of the regulator; high-pressure pure oxygen causes oil or grease to ignite explosively.

> [!question]- WJ1C3. Why can oxy-fuel cutting (OFC) slice carbon steel cleanly below its melting point, yet fail on stainless steel, cast iron, and aluminum?
> OFC oxidizes heated carbon steel at its kindling temperature ($815$ to $870\ ^\circ\text{C}$) into low-melting $\text{Fe}_3\text{O}_4$ slag blown out by the oxygen jet; $\text{Cr}_2\text{O}_3$, graphite-rich cast-iron oxides, and $\text{Al}_2\text{O}_3$ melt above the base metal and block the jet.

> [!question]- WJ1C4. How do DCEP (reverse polarity), DCEN (straight polarity), and AC differ in SMAW bench work?
> DCEP gives deep penetration and strong arc force (`E6010`, `E7018`); DCEN gives faster burn-off with shallower penetration for thin sheet (`E6012`, `E6013`); AC eliminates magnetic arc blow on heavy corner joints.

> [!question]- WJ1C5. Why must a bend line be oriented perpendicular to the sheet's rolling (grain) direction, and how is springback compensated?
> Bending parallel to the rolling direction tears the outer surface along elongated inclusions; springback (elastic recovery that opens the bend angle on release) is compensated by overbending $2^\circ$ to $5^\circ$.

> [!question]- WJ1C6. Why does sheet-metal benchwork use a wooden, rawhide, or rubber mallet instead of a steel hammer, and what is a sheet-metal drawing dimensioned to?
> A soft mallet bends and closes seams without denting or stretching thin sheet; an engineering sheet-metal drawing specifies finished component dimensions, and the fabricator adds seam, hem, and bend allowances to the flat layout.

> [!question]- WJ1C7. Why can mild steel and wrought iron be hand-forged while cast iron cannot?
> Wrought iron and low-carbon steel form ductile austenite that deforms plastically under hammer blows, whereas cast iron's high carbon content ($> 2.1\%$, brittle graphite flakes or cementite) makes it shatter and crumble when heated and hammered.

> [!question]- WJ1C8. Why must low-sulfur coke or smithy coal be used in a blacksmith's hearth, and what is the purpose of the anvil's unhardened step?
> High-sulfur fuel causes hot shortness (brittleness at forging heat); the unhardened step provides a cutting table for hot chisels so the chisel edge does not chip the hardened anvil face.

> [!question]- WJ1C9. Which of the five pattern allowances is negative, and why is machining allowance subtracted from cored internal bores?
> Shake (rapping) allowance is the only negative allowance (shrinking the pattern slightly to offset cavity widening when rapped loose). Machining allowance is subtracted from cored bore diameters so extra metal remains inside the hole to be bored out to finished size.

> [!question]- WJ1C10. What do standard pattern paint colors signify, and what is the cast-steel shrinkage handbook split?
> Red or black marks as-cast surfaces, yellow marks surfaces to be machined, black (or red-and-black stripes) marks core prints, and green marks loose pieces. For cast steel, Starrett and modern US manuals cite $1/4\text{ in./ft}$ ($20.8\text{ mm/m}$) while older handbooks cite $3/16\text{ in./ft}$ ($15.6\text{ mm/m}$).
