---
type: drill-set
generated: drill_to_md
drill: mshop-milling-operations-dividing-head
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals"
companion: "[[Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals - Reviewer]]"
tags:
  - drill
---
# Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals - Reviewer]].

## Formulas from memory

> [!question]- MMGF1. Milling spindle speed $N$ in both SI ($V$ in m/min, $D$ in mm) and US customary ($V$ in fpm, $D$ in in.) units
> $$N = \frac{1000\,V}{\pi D} \quad (\text{SI}) \qquad\text{and}\qquad N = \frac{12\,V}{\pi D} \approx \frac{4V}{D} \quad (\text{US})$$ where $N$ is in rpm.

> [!question]- MMGF2. Milling table feed rate $f_m$ from feed per tooth $f_t$, cutter tooth count $n_t$, and spindle speed $N$
> $$f_m = f_t\,n_t\,N = f_{\text{rev}}\,N$$ in $\text{mm/min}$ (or $\text{in./min}$).

> [!question]- MMGF3. Approach distance $A$ for plain (slab) milling and for centered face milling ($A_{\min}$ for $W < D$ and $A_{\text{full}}$)
> Slab milling: $$A = \sqrt{d(D - d)}$$ Centered face milling: $$A_{\min} = \frac{1}{2}\left(D - \sqrt{D^2 - W^2}\right), \qquad A_{\text{full}} = \frac{D}{2}$$

> [!question]- MMGF4. Milling machining time $t_m$ for one pass across length $L$ with approach $A$ and overtravel $O$ (plus the board keyway shortcut)
> $$t_m = \frac{L + A + O}{f_m}$$ in minutes. For Philippine board keyway problems that omit cutter diameter $D$ and depth $d$, set $A = O = 0$ so $t_m = L / (f_t n_t N)$.

> [!question]- MMGF5. Milling material removal rate $\text{MRR}$, net cutting power $P_c$, and motor power $P_m$ in SI units
> $$\text{MRR} = W\,d\,f_m \quad (\text{mm}^3/\text{min}), \qquad P_c = u\left(\frac{\text{MRR}}{60}\right) \quad (\text{W}), \qquad P_m = \frac{P_c}{\eta_m}$$ with $u$ in $\text{J/mm}^3$ and machine efficiency $\eta_m$ (typically $0.75$ to $0.85$).

> [!question]- MMGF6. Simple indexing and angular indexing crank turns $T$ on a standard 40:1 universal dividing head
> Simple indexing: $$T = \frac{40}{N_{\text{div}}}$$ Angular indexing (1 full crank turn $= 9^\circ = 540'$): $$T = \frac{\theta^\circ}{9^\circ} = \frac{\theta'}{540'}$$

> [!question]- MMGF7. Differential indexing change-gear ratio $R$ and the idler-gear direction rule
> $$R = \frac{\text{Driver (on spindle)}}{\text{Driven (on worm shaft)}} = \frac{40(N' - N_{\text{div}})}{N'}$$ If $R > 0$ ($N' > N_{\text{div}}$), use 1 idler gear (plate rotates with crank). If $R < 0$ ($N' < N_{\text{div}}$), use 2 idler gears (plate rotates opposite to crank).

> [!question]- MMGF8. Helical (spiral) milling machine lead $L_m$, change-gear ratio, and table swivel angle $\psi$
> $$L_m = 40\,p_{\text{ls}} \; (\text{typically } 10\text{ in.}), \qquad \frac{\text{Driven}}{\text{Driver}} = \frac{L_w}{L_m}, \qquad \tan\psi = \frac{\pi D}{L_w}$$

> [!question]- MMGF9. Grinding wheel spindle speed $N_s$ (rpm) from peripheral surface speed $V_s$ (m/s) and wheel outside diameter $D_s$ (mm)
> $$N_s = \frac{60{,}000\,V_s}{\pi D_s}$$ (derived from $V_s = \pi D_s N_s / 60{,}000$).

> [!question]- MMGF10. Surface grinding material removal rate $\text{MRR}_g$ and dimensionless grinding ratio ($G$-ratio)
> $$\text{MRR}_g = b\,d\,(1000\,v_w) \quad (\text{mm}^3/\text{min}), \qquad G = \frac{V_{\text{work}}}{V_{\text{wheel}}}$$ where $b$ and $d$ are in mm and table speed $v_w$ is in m/min.

> [!question]- MMGF11. Centerless through-feed axial workpiece velocity $v_f$ from regulating wheel diameter $d_r$, speed $N_r$, and tilt angle $\alpha_r$
> $$v_f = \pi\,d_r\,N_r\,\sin\alpha_r$$ in $\text{mm/min}$ (when $d_r$ is in mm and $N_r$ is in rpm).

> [!question]- MMGF12. CNC Basic Length Unit ($\text{BLU}$) and required pulse frequency $f_p$ (Hz) for programmed table feed $f_m$ (mm/min)
> $$\text{BLU} = \frac{p_{\text{screw}}}{g_r \cdot n_s} \quad (\text{mm/pulse}), \qquad f_p = \frac{f_m}{60 \cdot \text{BLU}} \quad (\text{Hz})$$


## Problems with fresh numbers

### MMGP1

A mild steel block $L = 525$ mm long and $W = 70$ mm wide is slab-milled in one pass at depth $d = 6.0$ mm using a $D = 100$ mm diameter plain helical cutter with $n_t = 8$ teeth. Cutting speed is $V = 36$ m/min, feed per tooth is $f_t = 0.18$ mm/tooth, overtravel is $O = 10$ mm, specific cutting energy is $u = 2.8$ $\text{J/mm}^3$, and machine efficiency is $\eta_m = 75\%$.

> [!question]- Part 1. Find the spindle speed $N$ (rpm) and table feed rate $f_m$ (mm/min).
> **Hint**
>
> $N = 1000V/(\pi D)$ and $f_m = f_t n_t N$.
>
> **Work**
>
> $N = 1000(36)/(\pi \cdot 100) = 114.6\text{ rpm}$; $f_m = (0.18)(8)(114.59) = 165.0\text{ mm/min}$.
>
> **Answer:** $N = 114.6$ rpm; $f_m = 165.0$ mm/min

> [!question]- Part 2. Find the slab-milling approach distance $A$ (mm) and single-pass machining time $t_m$ (min).
> **Hint**
>
> $A = \sqrt{d(D - d)}$ and $t_m = (L + A + O)/f_m$.
>
> **Work**
>
> $A = \sqrt{(6.0)(100 - 6.0)} = 23.75\text{ mm}$; $t_m = (525 + 23.75 + 10)/165.01 = 3.39\text{ min}$.
>
> **Answer:** $A = 23.75$ mm; $t_m = 3.386$ min

> [!question]- Part 3. Find the required motor power $P_m$ (kW).
> **Hint**
>
> $\text{MRR} = W d f_m$, $P_c = u(\text{MRR}/60)/1000$, and $P_m = P_c / \eta_m$.
>
> **Work**
>
> $\text{MRR} = (70)(6.0)(165.01) = 69,305\text{ mm}^3/\text{min}$; $P_c = (2.8)(69,305/60)/1000 = 3.23\text{ kW}$; $P_m = 3.234/0.75 = 4.31\text{ kW}$.
>
> **Answer:** $P_m = 4.312$ kW

### MMGP2

A 12-tooth face milling cutter of diameter $D = 180$ mm runs centered over a steel block ($W = 120$ mm, $L = 300$ mm, $d = 2.0$ mm) at $N = 220$ rpm with feed $f_t = 0.275$ mm/tooth. Specific cutting energy is $u = 2.6$ $\text{J/mm}^3$ and drive efficiency is $\eta_m = 80\%$.

> [!question]- Part 1. Find the table feed rate $f_m$ (mm/min) and minimum centered approach $A_{\min}$ (mm).
> **Hint**
>
> $f_m = f_t n_t N$ and $A_{\min} = \frac{1}{2}(D - \sqrt{D^2 - W^2})$.
>
> **Work**
>
> $f_m = (0.275)(12)(220) = 726.0\text{ mm/min}$; $A_{\min} = 0.5(180 - \sqrt{(180)^2 - (120)^2}) = 22.92\text{ mm}$.
>
> **Answer:** $f_m = 726.0$ mm/min; $A_min = 22.92$ mm

> [!question]- Part 2. Find the full pass-through machining time $t_{m,\text{full}}$ (min) with $A = O = D/2$.
> **Hint**
>
> Total table travel is $L + D$, so $t_{m,\text{full}} = (L + D)/f_m$.
>
> **Work**
>
> $t_{m,\text{full}} = (300 + 180)/726.0 = 0.661\text{ min}$.
>
> **Answer:** $t_m,full = 0.6612$ min

> [!question]- Part 3. Find the required motor power $P_m$ in kW and in hp ($1\text{ hp} = 0.7457\text{ kW}$).
> **Hint**
>
> $\text{MRR}_s = W d f_m / 60$, $P_c = u \cdot \text{MRR}_s / 1000$, $P_m = P_c / \eta_m$.
>
> **Work**
>
> $\text{MRR}_s = (120)(2.0)(726.0)/60 = 2,904.0\text{ mm}^3/\text{s}$; $P_c = (2.6)(2,904.0)/1000 = 7.55\text{ kW}$; $P_m = 7.55/0.80 = 9.44\text{ kW} = 12.66\text{ hp}$.
>
> **Answer:** $P_m (kW) = 9.438$ kW; $P_m (hp) = 12.66$ hp

### MMGP3

A shaft keyway $L = 4.25$ in. long is milled in a single pass using a 12-tooth cutter running at $N = 150$ rpm with feed per tooth $f_t = 0.006$ in./tooth (using the standard board shortcut that neglects approach and overtravel).

> [!question]- Part 1. Find the table feed rate $f_m$ (in./min).
> **Hint**
>
> $f_m = f_t n_t N$.
>
> **Work**
>
> $f_m = (0.006)(12)(150) = 10.80\text{ in./min}$.
>
> **Answer:** $f_m = 10.80$ in./min

> [!question]- Part 2. Find the keyway milling time $t_m$ in seconds.
> **Hint**
>
> $t_m = (L / f_m) \times 60$.
>
> **Work**
>
> $t_m = (4.25 / 10.80) \times 60 = 23.6\text{ s}$.
>
> **Answer:** $t_m = 23.61$ s

### MMGP4

Two indexing jobs are set up on a standard 40:1 Brown & Sharpe universal dividing head: (a) an angular spacing of $\theta = 36^\circ 20'$ and (b) differential indexing of $N_{\text{div}} = 79$ divisions using a nearby indexable number $N' = 82$.

> [!question]- Part 1. For job (a), find the required number of index crank turns $T$ (as a decimal).
> **Hint**
>
> Convert $\theta$ to minutes ($60 \times \text{deg} + \text{min}$) and divide by $540'$ per crank turn.
>
> **Work**
>
> $\theta = (36)(60') + 20' = 2180'$; $T = 2180 / 540 = 4.037\text{ turns}$.
>
> **Answer:** $T = 4.037$ turns

> [!question]- Part 2. For job (b), find the signed change-gear ratio $R = 40(N' - N_{\text{div}})/N'$ (positive means plate rotates with crank; negative means opposite).
> **Hint**
>
> $R = 40(N' - N_{\text{div}})/N'$. Keep the sign.
>
> **Work**
>
> $R = 40(82 - 79) / 82 = 1.463$.
>
> **Answer:** $R = 1.463$ ratio

### MMGP5

A surface grinder uses an aluminum-oxide wheel of diameter $D_s = 400$ mm and face width $T_s = 50$ mm running at peripheral speed $V_s = 30$ m/s. It grinds steel at cross-feed width $b = 15$ mm, downfeed $d = 0.040$ mm, and table speed $v_w = 16$ m/min. After removing $V_{\text{work}} = 50000$ $\text{mm}^3$ of steel, the wheel diameter wears uniformly from $400.00$ mm to $399.92$ mm.

> [!question]- Part 1. Find the required wheel spindle speed $N_s$ (rpm).
> **Hint**
>
> $V_s$ is in m/s and $D_s$ is in mm, so $N_s = 60{,}000 V_s / (\pi D_s)$.
>
> **Work**
>
> $N_s = 60{,}000(30)/(\pi \cdot 400) = 1,432.4\text{ rpm}$.
>
> **Answer:** $N_s = 1,432.4$ rpm

> [!question]- Part 2. Find the surface grinding material removal rate $\text{MRR}_g$ ($\text{mm}^3/\text{min}$).
> **Hint**
>
> $\text{MRR}_g = b\,d\,(1000\,v_w)$.
>
> **Work**
>
> $\text{MRR}_g = (15)(0.040)(1000 \times 16) = 9,600\text{ mm}^3/\text{min}$.
>
> **Answer:** $MRR_g = 9,600$ mm^3/min

> [!question]- Part 3. Find the wheel wear volume $V_{\text{wheel}}$ ($\text{mm}^3$) and the grinding ratio $G$.
> **Hint**
>
> $V_{\text{wheel}} = (\pi/4)(D_s^2 - D_{s,\text{after}}^2)T_s$ and $G = V_{\text{work}}/V_{\text{wheel}}$.
>
> **Work**
>
> $V_{\text{wheel}} = (\pi/4)(400.00^2 - 399.92^2)(50) = 2,513.0\text{ mm}^3$; $G = 50000 / 2,513.0 = 19.9$.
>
> **Answer:** $V_wheel = 2,513.0$ mm^3; $G = 19.90$

### MMGP6

Hardened dowel pins $L_{\text{pin}} = 60$ mm long are finish-ground end-to-end on a through-feed centerless grinder with zero slip. The rubber-bonded regulating wheel has diameter $d_r = 300$ mm, rotates at $N_r = 30$ rpm, and is tilted at $\alpha_r = 2.0^\circ$. A batch of 40 pins is fed continuously.

> [!question]- Part 1. Find the axial through-feed velocity $v_f$ (mm/min).
> **Hint**
>
> $v_f = \pi\,d_r\,N_r\,\sin\alpha_r$.
>
> **Work**
>
> $v_f = \pi(300)(30)\sin(2.0^\circ) = 986.8\text{ mm/min}$.
>
> **Answer:** $v_f = 986.8$ mm/min

> [!question]- Part 2. Find the grinding time per pin $t_{\text{pin}}$ (s) and total batch time $t_{\text{batch}}$ (min).
> **Hint**
>
> $t_{\text{pin}} = (L_{\text{pin}}/v_f)\times 60$ s and $t_{\text{batch}} = N_{\text{batch}}(L_{\text{pin}}/v_f)$ min.
>
> **Work**
>
> $t_{\text{pin}} = (60/986.8)\times 60 = 3.65\text{ s}$; $t_{\text{batch}} = 40(60/986.8) = 2.43\text{ min}$.
>
> **Answer:** $t_pin = 3.648$ s; $t_batch = 2.432$ min

### MMGP7

A CNC vertical mill table is driven by a stepper motor with $n_s = 200$ steps/rev through a $g_r = 4$:1 gear reduction onto a ballscrew of pitch $p_{\text{screw}} = 10.0$ mm/rev. The cutter traces a closed rectangular contour of $L_x = 120$ mm by $L_y = 50$ mm with one corner replaced by a quarter-circle `G03` fillet of radius $R = 20$ mm at programmed feed $f_m = 360$ mm/min.

> [!question]- Part 1. Find the Basic Length Unit ($\text{BLU}$) in mm/pulse.
> **Hint**
>
> $\text{BLU} = p_{\text{screw}} / (g_r \cdot n_s)$.
>
> **Work**
>
> $\text{BLU} = 10.0 / (4 \times 200) = 0.0125\text{ mm/pulse}$.
>
> **Answer:** $BLU = 0.01250$ mm/pulse

> [!question]- Part 2. Find the required pulse frequency $f_p$ (Hz) and motor speed $N_{\text{motor}}$ (rpm).
> **Hint**
>
> $f_p = f_m / (60 \cdot \text{BLU})$ and $N_{\text{motor}} = (f_m / p_{\text{screw}}) g_r$.
>
> **Work**
>
> $f_p = 360 / (60 \times 0.0125) = 480.0\text{ Hz}$; $N_{\text{motor}} = (360/10.0)(4) = 144.0\text{ rpm}$.
>
> **Answer:** $f_p = 480.0$ Hz; $N_motor = 144.0$ rpm

> [!question]- Part 3. Find the total XY contour length $L_{\text{contour}}$ (mm) and contour cutting time $t_{\text{contour}}$ (s).
> **Hint**
>
> Sum the four straight sides plus quarter-circle arc $\pi R / 2$, then divide by $f_m$ and multiply by 60.
>
> **Work**
>
> $L_{\text{contour}} = 120 + (50 - 20) + \pi(20)/2 + (120 - 20) + 50 = 331.42\text{ mm}$; $t_{\text{contour}} = (331.42/360)\times 60 = 55.24\text{ s}$.
>
> **Answer:** $L_contour = 331.42$ mm; $t_contour = 55.24$ s


## Terms

> [!question]- MMGT1. Overarm (horizontal milling machine)
> A heavy beam sliding on dovetail ways atop the column that carries arbor supports to steady the outer end of the horizontal milling arbor against deflection and chatter.

> [!question]- MMGT2. Universal horizontal milling machine
> A horizontal column-and-knee mill whose work table can swivel up to $\pm 45^\circ$ in the horizontal plane so the feed aligns with the helix angle for cutting helical gears and spiral flutes.

> [!question]- MMGT3. Straddle milling vs. gang milling
> Straddle milling mounts two side milling cutters spaced by collars on one arbor to cut two parallel opposite vertical faces simultaneously; gang milling mounts a group of two or more different cutters on one arbor to machine a complex multi-stepped profile in one pass.

> [!question]- MMGT4. Form-relieved milling cutter
> A profiled cutter (such as an involute gear cutter) manufactured with eccentric relief behind each tooth so its cross-sectional contour stays constant when resharpened on the front face of the teeth.

> [!question]- MMGT5. Universal dividing head and sector arms
> A 40:1 worm-and-worm-wheel indexing attachment that rotates a workpiece through exact angular increments; adjustable sector arms bracket the required number of hole spaces on the index plate so the operator does not have to recount holes.

> [!question]- MMGT6. Glazing vs. loading of a grinding wheel
> Glazing is the shiny, smooth dulling of abrasive grain tips that causes rubbing and burn (from too hard a grade, too fine a grit, or too high a speed). Loading is the clogging of wheel pores with adhering chips of soft, ductile metal.

> [!question]- MMGT7. Dressing vs. truing of a grinding wheel
> Dressing cleans the wheel face to remove glazed grains and loaded metal and restore sharp cutting edges; truing reshapes the wheel periphery with a fixed diamond tool so it runs concentric with the spindle and holds the exact required profile.

> [!question]- MMGT8. Honing vs. lapping
> Honing uses bonded abrasive sticks rotating and reciprocating inside bores (removing $< 0.125$ mm) to produce tight tolerances and an oil-retaining cross-hatch lay. Lapping uses a loose abrasive slurry charged into a softer lap (cast iron, copper, or lead) for extreme flatness and size accuracy ($R_a < 0.1\ \mu\text{m}$).

> [!question]- MMGT9. Polishing vs. buffing
> Polishing uses fine abrasive glued to a flexible wheel to remove scratches and tool marks; buffing uses an ultra-fine compound (rouge, tripoli, lime) on a soft cotton or muslin wheel with virtually zero stock removal to produce a mirror-bright luster.

> [!question]- MMGT10. Jig vs. fixture (and slip bushings)
> A jig holds and locates the workpiece AND guides the cutting tool via hardened drill bushings (interchangeable slip bushings are used when multiple tools such as a drill and reamer pass through the same hole). A fixture holds and locates the workpiece rigidly without guiding the cutting tool.

> [!question]- MMGT11. Basic Length Unit (BLU) and Manual Data Input (MDI)
> BLU is the smallest programmable linear increment a CNC axis can move per motor pulse or encoder count. MDI is a CNC console mode that lets the operator type and execute short G/M-code blocks directly at the machine.


## Theory check

> [!question]- MMGC1. Why is down (climb) milling avoided on older manual milling machines that lack a backlash eliminator?
> In climb milling, the horizontal cutting force pulls the workpiece in the same direction as the table feed. Any leadscrew-nut backlash lets the cutter snatch the table forward into the teeth, causing sudden overload, gouging, or cutter breakage.

> [!question]- MMGC2. Compare up (conventional) milling and down (climb) milling in terms of chip thickness progression, vertical force direction, and chatter tendency.
> Up milling starts at zero chip thickness and peaks at exit, exerts an upward lifting force on the workpiece, and has the highest chatter tendency (especially with a straight-tooth cutter). Down milling enters at maximum chip thickness, tapers to zero at exit, pushes the workpiece downward onto the table, and yields smoother finish on backlash-free machines.

> [!question]- MMGC3. Which surface is ground when resharpening a form-relieved gear cutter versus a conventional profile-sharpened cutter, and on what machine?
> Form-relieved cutters are always resharpened strictly on the front face of the teeth so the profile stays unchanged, whereas conventional profile-sharpened cutters are sharpened on the clearance (flank) land behind each edge; both are sharpened on a tool and cutter grinder.

> [!question]- MMGC4. On a 40:1 dividing head, what angle is indexed by 3 holes on a 27-hole circle, and what is the common counting mistake?
> Because 1 full crank turn equals $9^\circ$, moving $3/27 = 1/9$ of a turn rotates the workpiece by $(1/9)(9^\circ) = 1^\circ$. Always count hole spaces (not holes): 3 spaces span 4 holes including the starting pin hole.

> [!question]- MMGC5. Decode `51A 46L 5V 23` and state when to choose aluminum oxide (`A`) versus silicon carbide (`C`).
> `51` is a factory prefix, `A` is aluminum oxide abrasive, `46` is medium grit, `L` is medium grade (bond hardness), `5` is structure (grain spacing), `V` is vitrified bond, and `23` is a factory record. Choose `A` for high-tensile steels and `C` for low-tensile materials (cast iron, brass, aluminum, carbides).

> [!question]- MMGC6. State the golden rule of grinding wheel grade selection and explain the physical reason behind it.
> Use a soft-grade wheel for hard materials and a hard-grade wheel for soft materials. Hard metals dull grains quickly, so a softer bond lets dulled grains fracture away to expose fresh sharp edges (self-sharpening) and prevent glazing or burn.

> [!question]- MMGC7. In centerless grinding, why is the workpiece set slightly above wheel centers, and in internal cylindrical grinding, how do the wheel and workpiece rotate?
> Elevating the workpiece slightly above the line of centers ensures high spots are progressively ground away for true roundness (on-center allows 3-lobed tri-lobing). In internal grinding, wheel and workpiece rotate in opposite directions so the wheel does not climb and grab inside the bore.

> [!question]- MMGC8. How does the 3-2-1 locating principle constrain a workpiece, and why can a gear shaper cut internal gears whereas a gear hobber cannot?
> 3 primary base pins constrain 3 DOF ($T_z, R_x, R_y$), 2 secondary side pins constrain 2 DOF ($T_y, R_z$), and 1 tertiary end pin constrains 1 DOF ($T_x$), locking all 6 DOF. A Fellows gear shaper uses a reciprocating pinion cutter that works inside a bore, whereas a rotating cylindrical hob needs axial overtravel and cannot fit inside an internal blank.

> [!question]- MMGC9. Contrast open-loop and closed-loop CNC control, state the Right-Hand Rule $+Z$ convention, and give the meaning of `G00`, `G01`, `G02`, `G03`, `G90`, `G91`, `M03`, `M06`, `M08`, and `M30`.
> Open-loop CNC uses stepper motors with no position feedback (missed steps go undetected); closed-loop CNC uses servo motors with encoders or glass scales for continuous error correction. $+Z$ always runs parallel to the main spindle and retracts the tool away from the work. `G00` rapid, `G01` linear cut, `G02` CW arc, `G03` CCW arc, `G90` absolute, `G91` incremental, `M03` spindle CW, `M06` tool change, `M08` coolant ON, `M30` end and rewind.
