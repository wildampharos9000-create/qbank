---
type: drill-set
generated: drill_to_md
drill: wshop-hand-tools-and-bench-work
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Workshop Theory and Practice
semester: 2nd Year - 2nd Semester
topic: "Hand tools & bench work"
companion: "[[Hand tools & bench work - Reviewer]]"
tags:
  - drill
---
# Hand tools & bench work - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Hand tools & bench work - Reviewer]].

## Formulas from memory

> [!question]- HT1F1. Bolt-circle radius $R$ and direct divider chord $c$ between $n$ equally spaced holes on pitch circle diameter $D$
> $$R = \frac{D}{2}, \qquad c = 2R\sin\!\left(\frac{180^\circ}{n}\right) = D\sin\!\left(\frac{180^\circ}{n}\right)$$ with $D, R, c$ in $\text{mm}$ (or $\text{in.}$). For $n = 6$, $c = R$ exactly.

> [!question]- HT1F2. Torque wrench conversion formulas for a straight in-line extension adapter of length $E$ on a wrench of effective length $L$
> $$T_{\text{actual}} = T_{\text{set}}\,\frac{L + E}{L}, \qquad T_{\text{set}} = T_{\text{actual}}\,\frac{L}{L + E}, \qquad F = \frac{T_{\text{set}}}{L}$$ where $L$ is drive-center to grip-center length. At $90^\circ$ to the handle, $T_{\text{set}} = T_{\text{actual}}$.

> [!question]- HT1F3. Hacksaw 3-tooth rule for minimum blade pitch $\text{TPI}_{\min}$ given workpiece wall thickness $t$, and relation between TPI and tooth pitch $p$
> $$\text{TPI}_{\min} = \frac{3}{t_{\text{in.}}} = \frac{76.2}{t_{\text{mm}}}, \qquad \text{TPI} = \frac{25.4}{p_{\text{mm}}}$$ Choose the next standard blade pitch ($14, 18, 24,$ or $32\text{ TPI}$) above $\text{TPI}_{\min}$.

> [!question]- HT1F4. Power hacksaw linear cutting rate $v_f$ and cutting time $t$ for cut length $L$, speed $N$, and average feed $f$
> $$v_f = N \times f, \qquad t = \frac{L}{N \times f}$$ with $t$ in $\text{min}$, $N$ in $\text{strokes/min}$ ($\text{rev/min}$, 1 cutting stroke per rev), and $L, f$ in matching length units.

> [!question]- HT1F5. Cold chisel cutting-edge angle identity and axis inclination angle $\theta$ in terms of rake ($\alpha$), point ($\beta$), and clearance ($\gamma$) angles
> $$\alpha + \beta + \gamma = 90^\circ, \qquad \theta = \gamma + \frac{\beta}{2}$$ where clearance angle $\gamma$ is typically $5^\circ$ to $10^\circ$.

> [!question]- HT1F6. ISO metric tap drill size ($\text{TDS}$) shop rule and exact percent-thread formula for major diameter $D$, pitch $P$, and engagement $\%T$
> $$\text{TDS}_{\text{rule}} \approx D - P, \qquad \text{TDS} = D - 0.01299\,(\%T)\,P$$ in $\text{mm}$ for $60^\circ$ ISO metric threads (standard $\%T = 75\%$; shop rule gives $\approx 77\%$).

> [!question]- HT1F7. Unified inch ($60^\circ$ UNC/UNF) tap drill size ($\text{TDS}$) and actual percent thread engagement $\%T$ for major diameter $D$ and $n$ threads per inch
> $$\text{TDS} = D - \frac{0.01299\,(\%T)}{n}, \qquad \%T = \frac{D - d_{\text{drill}}}{1.2990 / n} \times 100$$ with $D, \text{TDS}, d_{\text{drill}}$ in $\text{in.}$ and $n$ in $\text{TPI}$ (at $75\%$, $0.01299 \times 75 = 0.9743$).

> [!question]- HT1F8. Sheet-metal bend allowance $BA$ for bend angle $\theta$ (degrees), inside bend radius $R$, sheet thickness $t$, and neutral-axis K-factor $K$
> $$BA = \frac{\pi}{180}\,\theta\,(R + K\,t)$$ where $K$ typically ranges from $0.33$ (sharp bends, $R < t$) to $0.45$ (generous bends, $R > 2t$).

> [!question]- HT1F9. Outside setback $SB$ and flat blank length $L_{\text{flat}}$ for a $90^\circ$ sheet-metal bend with outside flange lengths $A$ and $B$
> $$SB = R + t, \qquad L_{\text{flat}} = (A - SB) + (B - SB) + BA = A + B - 2(R + t) + BA$$ with all dimensions in $\text{mm}$ (or $\text{in.}$).

> [!question]- HT1F10. Oxy-acetylene total combined gas consumption $V_{\text{total}}$ and welding time $t_{\text{weld}}$ for a seam of length $L$
> $$V_{\text{total}} = (V_o + V_a)\,L, \qquad t_{\text{weld}} = \frac{L}{v_{\text{weld}}}$$ where $V_o$ and $V_a$ are oxygen and acetylene consumption rates per unit seam length ($\text{ft}^3/\text{ft}$ or $\text{L/m}$).


## Problems with fresh numbers

### HT1P1

A steel pipe flange requires 12 equally spaced bolt holes laid out with dividers on a pitch circle diameter of $D = 120\text{ mm}$.

> [!question]- Part 1. Find the divider radius setting $R$ in $\text{mm}$ for scribing the pitch circle.
> **Hint**
>
> $R = D / 2$
>
> **Work**
>
> $R = 120 / 2 = 60.0\text{ mm}$
>
> **Answer:** $R = 60.00$ mm

> [!question]- Part 2. Find the direct divider chord setting $c$ between adjacent bolt holes in $\text{mm}$.
> **Hint**
>
> $c = D\sin(180^\circ / n)$
>
> **Work**
>
> $c = 120\sin(180^\circ / 12) = 120\sin(15.00^\circ) = 31.06\text{ mm}$
>
> **Answer:** $c = 31.06$ mm

### HT1P2

A cylinder-head stud requires a final tightening torque of $T_{\text{actual}} = 50\text{ N}\cdot\text{m}$. A mechanic attaches a $75\text{ mm}$ straight crowfoot adapter in-line ($0^\circ$) with a torque wrench of effective length $L = 300\text{ mm}$ (drive center to grip center).

> [!question]- Part 1. Find the required dial setting $T_{\text{set}}$ on the torque wrench in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $T_{\text{set}} = T_{\text{actual}} \cdot L / (L + E)$
>
> **Work**
>
> $T_{\text{set}} = 50 \times \frac{ 300 }{ 300 + 75 } = 40.00\text{ N}\cdot\text{m}$
>
> **Answer:** $T_set = 40.00$ N*m

> [!question]- Part 2. Find the perpendicular hand force $F$ applied at the grip center in $\text{N}$.
> **Hint**
>
> $F = T_{\text{set}} / L$ with $L$ in meters.
>
> **Work**
>
> $F = 40.00 / 0.300 = 133.3\text{ N}$
>
> **Answer:** $F = 133.3$ N

### HT1P3

A machinist must hand-saw a steel tube whose wall thickness is $t = 3.8\text{ mm}$.

> [!question]- Part 1. Using the 3-tooth rule, compute the theoretical minimum blade pitch $\text{TPI}_{\min}$ in teeth per inch.
> **Hint**
>
> $\text{TPI}_{\min} = 3 / (t_{\text{mm}} / 25.4) = 76.2 / t_{\text{mm}}$
>
> **Work**
>
> $t = 3.8 / 25.4 = 0.1496\text{ in.}$; $\text{TPI}_{\min} = 3 / 0.1496 = 20.05\text{ TPI}$
>
> **Answer:** $TPI_min = 20.05$ TPI

> [!question]- Part 2. If a coarse $14\text{ TPI}$ blade were used by mistake on this wall, how many teeth would be in contact with the wall thickness?
> **Hint**
>
> $N_{\text{teeth}} = \text{TPI} \times t_{\text{in.}}$
>
> **Work**
>
> $N_{\text{teeth}} = 14 \times 0.1496 = 2.09\text{ teeth} < 3$ (snags and strips teeth)
>
> **Answer:** $N_teeth = 2.094$ teeth

### HT1P4

A crank-driven power hacksaw cuts through an aluminum plate with a length of cut $L = 10.5\text{ in.}$ The saw runs at $N = 130\text{ rev/min}$ (1 cutting stroke per revolution) with an average feed per stroke of $f = 0.0080\text{ in./stroke}$.

> [!question]- Part 1. Find the linear cutting rate $v_f$ in $\text{in./min}$.
> **Hint**
>
> $v_f = N \times f$
>
> **Work**
>
> $v_f = (130)(0.0080) = 1.0400\text{ in./min}$
>
> **Answer:** $v_f = 1.0400$ in./min

> [!question]- Part 2. Find the total cutting time $t$ in minutes.
> **Hint**
>
> $t = L / (N \times f)$
>
> **Work**
>
> $t = 10.5 / 1.0400 = 10.10\text{ min}$
>
> **Answer:** $t = 10.10$ min

### HT1P5

A machinist is preparing to tap an ISO metric $60^\circ$ internal thread with nominal major diameter $D = 14\text{ mm}$ and pitch $P = 2.00\text{ mm}$ at a target thread engagement of $70\%$. A standard metric drill of diameter $d_{\text{drill}} = 12.3\text{ mm}$ is selected from the rack.

> [!question]- Part 1. Compute the shop-rule tap drill size ($D - P$) and the exact tap drill size at $70\%$ thread engagement, both in $\text{mm}$.
> **Hint**
>
> $\text{TDS}_{\text{rule}} = D - P$ and $\text{TDS}_{\text{exact}} = D - 0.01299(\%T)P$
>
> **Work**
>
> $\text{TDS}_{\text{rule}} = 14 - 2.00 = 12.00\text{ mm}$; $\text{TDS}_{\text{exact}} = 14 - 0.01299(70)(2.00) = 12.181\text{ mm}$
>
> **Answer:** $TDS_rule = 12.00$ mm; $TDS_exact = 12.181$ mm

> [!question]- Part 2. Compute the actual percent thread engagement $\%T_{\text{actual}}$ produced by the $12.3\text{ mm}$ drill.
> **Hint**
>
> $\%T = \frac{D - d_{\text{drill}}}{1.2990\,P} \times 100$
>
> **Work**
>
> $\%T_{\text{actual}} = \frac{ 14 - 12.3 }{ 1.2990(2.00) } \times 100 = 65.4\%$
>
> **Answer:** $%T_actual = 65.43$ %

### HT1P6

A $60^\circ$ Unified inch internal thread has major diameter $D = 0.8750\text{ in.}$ and $n = 11\text{ TPI}$, with a target thread engagement of $70\%$. The shop uses a fractional drill bit of decimal diameter $d_{\text{drill}} = 0.7812\text{ in.}$

> [!question]- Part 1. Find the exact tap drill size $\text{TDS}$ at $70\%$ thread engagement in $\text{in.}$
> **Hint**
>
> $\text{TDS} = D - 0.01299(\%T)/n$
>
> **Work**
>
> $\text{TDS} = 0.8750 - \frac{ 0.01299(70) }{ 11 } = 0.7923\text{ in.}$
>
> **Answer:** $TDS = 0.7923$ in.

> [!question]- Part 2. Find the actual percent thread engagement $\%T_{\text{actual}}$ obtained with the $0.7812\text{ in.}$ drill.
> **Hint**
>
> $\%T = \frac{D - d_{\text{drill}}}{1.2990 / n} \times 100$
>
> **Work**
>
> $\%T_{\text{actual}} = \frac{ 0.8750 - 0.7812 }{ 1.2990 / 11 } \times 100 = 79.4\%$
>
> **Answer:** $%T_actual = 79.39$ %

### HT1P7

An oxy-acetylene welder joins a steel seam of length $L = 7.5\text{ ft}$ at specific gas consumption rates of $V_o = 10.0\text{ ft}^3/\text{ft}$ of weld for oxygen and $V_a = 9.5\text{ ft}^3/\text{ft}$ for acetylene, traveling at a steady welding rate of $11.0\text{ ft/h}$.

> [!question]- Part 1. Find the total combined gas consumption $V_{\text{total}}$ in $\text{ft}^3$.
> **Hint**
>
> $V_{\text{total}} = (V_o + V_a)\,L$
>
> **Work**
>
> $V_{\text{total}} = (10.0 + 9.5)(7.5) = 146.25\text{ ft}^3$
>
> **Answer:** $V_total = 146.25$ ft^3

> [!question]- Part 2. Find the total welding time $t_{\text{weld}}$ in minutes.
> **Hint**
>
> $t_{\text{weld}} = (L / v_{\text{weld}}) \times 60$
>
> **Work**
>
> $t_{\text{weld}} = (7.5 / 11.0) \times 60 = 40.9\text{ min}$
>
> **Answer:** $t_weld = 40.91$ min

### HT1P8

A mild steel sheet of thickness $t = 1.52\text{ mm}$ is bent to a $90^\circ$ L-bracket with an inside bend radius $R = 2.0\text{ mm}$, neutral-axis factor $K = 0.45$, and outside flange lengths $A = 40\text{ mm}$ and $B = 35\text{ mm}$.

> [!question]- Part 1. Find the bend allowance $BA$ in $\text{mm}$.
> **Hint**
>
> $BA = (\pi/180)\theta(R + Kt)$ with $\theta = 90^\circ$
>
> **Work**
>
> $BA = \frac{\pi}{180}(90)[2.0 + (0.45)(1.52)] = 4.22\text{ mm}$
>
> **Answer:** $BA = 4.216$ mm

> [!question]- Part 2. Find the outside setback $SB$ and the required flat blank length $L_{\text{flat}}$, both in $\text{mm}$.
> **Hint**
>
> $SB = R + t$ and $L_{\text{flat}} = (A - SB) + (B - SB) + BA$
>
> **Work**
>
> $SB = 2.0 + 1.52 = 3.52\text{ mm}$; $L_{\text{flat}} = (40 - 3.52) + (35 - 3.52) + 4.22 = 72.18\text{ mm}$
>
> **Answer:** $SB = 3.520$ mm; $L_flat = 72.18$ mm


## Terms

> [!question]- HT1T1. Lockout/Tagout (LOTO)
> Formal procedure of isolating a machine from all energy sources (electrical, pneumatic, hydraulic, gravitational, or stored spring), securing the disconnect with a personal padlock and ID tag, and testing the start control to verify zero energy. Only the installer may remove the lock.

> [!question]- HT1T2. The five steps of Japanese 5S workshop housekeeping
> 1S **Seiri** (Sort), 2S **Seiton** (Set in order), 3S **Seiso** (Shine), 4S **Seiketsu** (Standardize), and 5S **Shitsuke** (Sustain).

> [!question]- HT1T3. NFPA / Philippine fire classes (A, B, C, D, K) and the PASS method
> Class A: ordinary combustibles (water/foam/ABC); Class B: flammable liquids/gases ($\text{CO}_2$/foam/dry chem); Class C: energized electrical ($\text{CO}_2$/dry chem, never water); Class D: combustible metals (Class D dry powder); Class K: cooking oils (wet chemical). **PASS:** Pull, Aim, Squeeze, Sweep.

> [!question]- HT1T4. Prick punch vs. center punch (included point angles and uses)
> A **prick punch** has a sharp $30^\circ$ to $60^\circ$ point for light witness dots along scribed lines and seating divider legs. A **center punch** has a blunter $90^\circ$ point to enlarge the mark into a conical seat that guides a $118^\circ$ twist drill.

> [!question]- HT1T5. Hermaphrodite (odd-leg / Jenny) caliper and combination square heads
> A **hermaphrodite caliper** has one bent heel leg and one scriber leg to scribe lines parallel to an edge and locate round-bar centers. A **combination square** pairs a graduated blade with a **square head** ($90^\circ/45^\circ$), **center head**, and **protractor head**.

> [!question]- HT1T6. Hacksaw kerf and the three tooth-set patterns (alternate, raker, wavy)
> **Kerf** is the slot cut by the saw, widened beyond blade thickness by **tooth set** so the blade does not bind. **Alternate set** (14 to 18 TPI) is for soft metals; **raker set** (14 to 24 TPI, left-right-straight) is for steel and cast iron; **wavy set** (24 to 32 TPI) is for thin sheet and tubing.

> [!question]- HT1T7. File cut patterns, coarseness grades, safe edge, and pinning
> Cuts: single-cut ($65^\circ$ to $85^\circ$, smooth/draw-filing), double-cut (overcut $\approx 70^\circ$, upcut $\approx 51^\circ$, fast removal), rasp-cut, and curved-tooth. Grades (coarsest to finest): Rough, Coarse, Bastard, Second-Cut, Smooth, Dead-Smooth. A **safe edge** has no teeth to protect shoulders; **pinning** is clogged chips cleared with a **file card** and prevented with chalk.

> [!question]- HT1T8. The four standard cold-chisel types and their bench applications
> **Flat chisel** (broad slightly convex edge for general chipping and rivet heads), **cape chisel** (narrow edge for keyways and slots), **diamond-point chisel** (squares sharp internal corners and V-grooves), and **round-nose chisel** (oil grooves and correcting off-center drill starts).

> [!question]- HT1T9. Three-piece hand tap set (taper, plug, bottoming) by chamfer length
> **Taper (starting) tap:** 7 to 10 threads chamfered to start and align easily. **Plug (second) tap:** 3 to 5 threads chamfered for general/through-hole work. **Bottoming (finishing) tap:** 1 to 2 threads chamfered, used last to carry full threads to the bottom of a blind hole.

> [!question]- HT1T10. Soldering vs. brazing temperature cutoff and capillary action
> Both keep base metals solid and draw molten non-ferrous filler into narrow clearances by **capillary action** using flux. **Soldering** melts below $450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$ per AWS A3.0; $425\ ^\circ\text{C}$ in PSME Code 2008), while **brazing** melts above $450\ ^\circ\text{C}$ ($425\ ^\circ\text{C}$ in PSME Code).

> [!question]- HT1T11. Three oxy-acetylene flame regimes (neutral, carburizing, oxidizing)
> **Neutral** ($1:1$ $\text{O}_2:\text{C}_2\text{H}_2$, $\approx 3{,}150$ to $3{,}200\ ^\circ\text{C}$, two zones): mild/stainless steel, cast iron, copper, aluminum. **Carburizing/reducing** (excess $\text{C}_2\text{H}_2$, $\approx 3{,}000\ ^\circ\text{C}$, luminous acetylene feather): hard-facing and high-carbon steel. **Oxidizing** (excess $\text{O}_2$, $\approx 3{,}300$ to $3{,}500\ ^\circ\text{C}$, short pointed cone): brass and bronze.

> [!question]- HT1T12. AWS SMAW electrode code `E XX Y Z` (example: `E7018`)
> `E` = electrode; `XX` = minimum tensile strength in ksi (`70` = $70{,}000\text{ psi}$); `Y` = welding position (`1` = all positions, `2` = flat and horizontal fillet); `Z` = flux coating and current type (`8` = low-hydrogen iron powder, AC/DCEP).


## Theory check

> [!question]- HT1C1. Why are gloves, loose sleeves, and jewelry forbidden near rotating spindles, and why must compressed air never be used to blow chips off skin or clothing?
> Fabric and jewelry snag on rotating spindles, chucks, or drills and pull hands into the machine. High-pressure compressed air can drive metal splinters into eyes or force air bubbles into the bloodstream (air embolism); use a brush instead.

> [!question]- HT1C2. Why is a black granite surface plate preferred over a cast-iron surface plate when a heavy tool is dropped on it?
> Black granite does not rust, is non-magnetic, has lower thermal expansion, and chips **inward** when nicked so the surrounding datum plane stays flat. Cast iron raises a **burr** around a dent that spoils flatness until scraped down.

> [!question]- HT1C3. How are bench vises and hammers specified, and which way must you pull an adjustable (Crescent) wrench?
> Bench vises are sized by **jaw width** (mounted at elbow height, with soft jaws for finished parts), and hammers are sized by **head weight**. Pull an adjustable wrench **toward the movable jaw** so the tip load bears on the strong fixed jaw.

> [!question]- HT1C4. What happens to the required torque-wrench dial setting $T_{\text{set}}$ when a crowfoot extension is mounted at $90^\circ$ to the handle instead of straight in-line ($0^\circ$)?
> $T_{\text{set}} = T_{\text{actual}}$ (no correction needed). At $90^\circ$, the perpendicular lever arm from the hand force at the grip center to the fastener center remains $L$, whereas a straight forward extension lengthens the arm to $L + E$.

> [!question]- HT1C5. How is hacksaw blade length measured, why should you never force a new blade into an old kerf, and what happens if fewer than 3 teeth span a thin wall?
> Blade length is measured **center-to-center between mounting pin holes**. A worn blade cuts a narrower kerf, so a fresh blade binds and snaps in an old cut (start from the opposite side). With fewer than 3 teeth on the wall, thin metal drops into the gullet and strips teeth off.

> [!question]- HT1C6. How is nominal file length measured, why is the tang left soft, and why do both files and hacksaws cut only on the forward stroke?
> File length is measured from **heel to point**, excluding the tang. The blade is hardened ($60$ to $65\text{ HRC}$) while the tang stays soft so it does not snap when fitted into a handle. Both cut only on the forward push; dragging back under pressure dulls and chips the tooth crests.

> [!question]- HT1C7. What happens in cold chiseling if the clearance angle $\gamma$ is too small vs. too large, and why is a mushroomed chisel head hazardous?
> Too small a $\gamma$ makes the chisel slip across the surface without biting; too large a $\gamma$ makes it dig downward and stall. A mushroomed striking head can shear off high-speed steel fragments under a glancing hammer blow and must be ground back to a chamfered crown.

> [!question]- HT1C8. Contrast the rotation rule for hand tapping versus hand reaming, and state how a screw extractor removes a broken right-hand stud.
> Hand taps advance $1/2$ to $3/4$ turn clockwise and back off $1/4$ turn counterclockwise to break chips. Hand reamers must **never** be turned backward (even during withdrawal) because chips wedge behind cutting lands and chip the edges. A left-hand fluted screw extractor bites deeper when turned counterclockwise to back out a right-hand stud.

> [!question]- HT1C9. State the safe pressure limit for free acetylene, the oxygen vs. acetylene hose conventions, and why oxy-fuel cutting fails on stainless steel or cast iron.
> Never use free acetylene above **$15\text{ psig}$ ($103\text{ kPa}$)** (cylinders dissolve it in acetone). Oxygen hoses are **green** with **right-hand threads** (never allow oil/grease on fittings); acetylene hoses are **red** with **left-hand notched threads**. Oxy-fuel cutting is rapid oxidation at kindling temperature ($815$ to $870\ ^\circ\text{C}$); stainless steel and cast iron form refractory oxides that melt hotter than the base metal and block oxidation.

> [!question]- HT1C10. How do sheet-metal gauge numbers, foundry shake allowance, and steel pipe schedules (NPS $\le 12$) behave as their numbers increase or are applied?
> Higher sheet-metal gauge numbers mean **thinner** sheets (US Standard Gauge for steel; B&S/AWG for non-ferrous). **Shake (rapping) allowance** is the only **negative** pattern allowance (reduces size). For NPS $\le 12$, higher pipe schedule (e.g., Sch 40 to Sch 80) keeps **OD constant** and thickens the wall by **reducing ID**.
