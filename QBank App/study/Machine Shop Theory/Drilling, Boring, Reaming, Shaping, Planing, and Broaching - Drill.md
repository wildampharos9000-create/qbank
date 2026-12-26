---
type: drill-set
generated: drill_to_md
drill: mshop-drilling-boring-reaming-shaping
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Drilling, Boring, Reaming, Shaping, Planing, and Broaching"
companion: "[[Drilling, Boring, Reaming, Shaping, Planing, and Broaching - Reviewer]]"
tags:
  - drill
---
# Drilling, Boring, Reaming, Shaping, Planing, and Broaching - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Drilling, Boring, Reaming, Shaping, Planing, and Broaching - Reviewer]].

## Formulas from memory

> [!question]- DBRF1. Drilling spindle speed $N$ in SI and US customary units
> $$N = \frac{1000 V}{\pi D} \quad (\text{SI: } V \text{ in m/min, } D \text{ in mm}) \qquad \text{or} \qquad N = \frac{12 V}{\pi D} \quad (\text{US: } V \text{ in fpm, } D \text{ in in})$$

> [!question]- DBRF2. Drill cone approach allowance $A$ for point angle $\theta$ (and shop rule for $118^\circ$)
> $$A = \frac{D}{2\tan(\theta/2)}$$ For the standard $\theta = 118^\circ$ point ($\theta/2 = 59^\circ$), $A \approx 0.30\,D$.

> [!question]- DBRF3. Drilling machining time $t_m$ for a through-hole vs. a blind hole measured to the full-diameter shoulder
> $$t_{m,\text{through}} = \frac{L + A}{f N} \qquad \text{and} \qquad t_{m,\text{blind}} = \frac{L}{f N}$$ with $L$ and $A$ in mm, $f$ in mm/rev, $N$ in rpm, and $t_m$ in min.

> [!question]- DBRF4. Drilling material removal rate ($\text{MRR}$), cutting power ($P_c$), motor power ($P_m$), and spindle torque ($T$)
> $$\text{MRR} = \frac{\pi D^2}{4} f N, \quad P_c = u \cdot \text{MRR}, \quad P_m = \frac{P_c}{\eta_m}, \quad T = \frac{60 P_c}{2\pi N}$$ with $P_c$ in W, $N$ in rpm, and $T$ in $\text{N}\cdot\text{m}$.

> [!question]- DBRF5. Metric and US Unified ($60^\circ$) tap drill size ($\text{TDS}$) formulas
> $$\text{TDS}_{\text{metric}} \approx D - p \quad (\text{mm}) \qquad \text{and} \qquad \text{TDS}_{\text{US}} = D - \frac{n_{\%}}{76.98 \times \text{TPI}} \approx D - \frac{1}{\text{TPI}} \quad (\text{in, } n_{\%} = 75)$$

> [!question]- DBRF6. Forward internal tapping machining time $t_{\text{tap}}$
> $$t_{\text{tap}} = \frac{L}{p N}$$ where pitch $p$ is in mm ($p = 25.4/\text{TPI}$ for inch threads), $L$ is thread depth in mm, and $N$ is spindle speed in rpm.

> [!question]- DBRF7. Crank-and-slotted-lever quick-return angle $\alpha_r$ and cutting-to-return time ratio $R_t$
> $$\cos\!\left(\frac{\alpha_r}{2}\right) = \frac{r}{C}, \quad \alpha_c = 360^\circ - \alpha_r, \quad R_t = \frac{t_c}{t_r} = \frac{\alpha_c}{\alpha_r} = \frac{V_r}{V_c}$$ Standard shop shapers operate near $R_t = 3:2 = 1.5$.

> [!question]- DBRF8. Time per double stroke $t_{\text{stroke}}$ and stroke rate $N_s$ for a shaper or planer
> $$t_{\text{stroke}} = \frac{L_s}{V_c} + \frac{L_s}{V_r} = \frac{L_s}{V_c}\left(1 + \frac{1}{R_t}\right) \qquad \text{and} \qquad N_s = \frac{1}{t_{\text{stroke}}}$$ with $L_s = L_{\text{work}} + a + o$ in the same length unit as $V_c$ and $V_r$.

> [!question]- DBRF9. Shaping or planing pass machining time $t_m$ and cutting-stroke $\text{MRR}_c$
> $$t_m = \left(\frac{W_{\text{eff}}}{f}\right) t_{\text{stroke}} = \frac{W_{\text{eff}} L_s}{f V_c}\left(1 + \frac{V_c}{V_r}\right) \qquad \text{and} \qquad \text{MRR}_c = V_c f d$$ with $W_{\text{eff}}$ and cross-feed $f$ in the same length unit.

> [!question]- DBRF10. Empirical broach tooth pitch $p$ and simultaneously engaged teeth $n_e$
> $$p \approx 1.75\sqrt{L_w} \quad (\text{mm}) \qquad \text{or} \qquad p \approx 0.35\sqrt{L_w} \quad (\text{in}), \qquad n_{e,\max} = \left\lceil \frac{L_w}{p} \right\rceil$$ Keep $n_e \ge 2$ to $3$ teeth engaged at all times.

> [!question]- DBRF11. Peak broaching pulling force $F_{\max}$ and broaching power $P_b$
> $$F_{\max} = n_{e,\max}\, w\, t_c\, u \qquad \text{and} \qquad P_b = F_{\max} V_b$$ where $w$ is cut width, $t_c$ is rise per tooth, $u$ is specific cutting energy ($\text{J/mm}^3 = 1000\text{ N/mm}^2$), and $V_b$ is broaching speed.

> [!question]- DBRF12. Active broaching cutting stroke time $t_b$
> $$t_b = \frac{L_{\text{stroke}}}{V_b} = \frac{n_{\text{total}}\, p + L_w}{V_b}$$ where $L_{\text{toothed}} = n_{\text{total}} p$ and $L_w$ is the workpiece length of cut.


## Problems with fresh numbers

### DBRP1

A 28 mm diameter HSS twist drill with a 118$^\circ$ point drills into mild steel at a cutting speed of $V = 28$ m/min and feed $f = 0.25$ mm/rev (zero air-gap approach).

> [!question]- Part 1. Find the spindle speed $N$ in rpm and the cone approach allowance $A$ in mm.
> **Hint**
>
> $N = 1000V/(\pi D)$ and $A = D/[2\tan(\theta/2)]$.
>
> **Work**
>
> $N = 1000(28)/(\pi \times 28) = 318.3\text{ rpm}$; $A = 28/[2\tan(118/2^\circ)] = 8.41\text{ mm}$.
>
> **Answer:** $N = 318.3$ rpm; $A = 8.412$ mm

> [!question]- Part 2. Find the machining time in seconds for a 46 mm thick through-hole and for a 38 mm deep blind hole measured to the full-diameter shoulder.
> **Hint**
>
> Use $t_m = (L + A)/(fN)$ for the through-hole and $t_m = L/(fN)$ for the blind hole, then multiply minutes by $60$.
>
> **Work**
>
> $v_f = (0.25)(318.3) = 79.58\text{ mm/min}$; $t_{\text{through}} = 60(46 + 8.41)/79.58 = 41.0\text{ s}$; $t_{\text{blind}} = 60(38)/79.58 = 28.7\text{ s}$.
>
> **Answer:** $t_through = 41.03$ s; $t_blind = 28.65$ s

### DBRP2

A 32 mm diameter twist drill cuts steel at $V = 30$ m/min and feed $f = 0.32$ mm/rev. The specific cutting energy is $u = 2.5$ $\text{W}\cdot\text{s/mm}^3$ and machine drive efficiency is $\eta_m = 0.75$.

> [!question]- Part 1. Find the steady material removal rate $\text{MRR}$ in $\text{mm}^3/\text{s}$ and the spindle cutting power $P_c$ in kW.
> **Hint**
>
> $N = 1000V/(\pi D)$, $\text{MRR} = (\pi D^2/4)fN / 60$, and $P_c = u \cdot \text{MRR}$.
>
> **Work**
>
> $N = 298.42\text{ rpm}$; $\text{MRR} = [\pi(32)^2/4](0.32)(298.42)/60 = 1,280.0\text{ mm}^3/\text{s}$; $P_c = (2.5)(1,280.0)/1000 = 3.20\text{ kW}$.
>
> **Answer:** $MRR = 1,280.0$ mm^3/s; $P_c = 3.200$ kW

> [!question]- Part 2. Find the required motor power $P_m$ in kW and the spindle torque $T$ in $\text{N}\cdot\text{m}$.
> **Hint**
>
> $P_m = P_c / \eta_m$ and $T = 60 P_c / (2\pi N)$ with $P_c$ in W.
>
> **Work**
>
> $P_m = 3.20/0.75 = 4.27\text{ kW}$; $T = 60(3,200.0)/(2\pi \times 298.42) = 102.4\text{ N}\cdot\text{m}$.
>
> **Answer:** $P_m = 4.267$ kW; $T = 102.4$ N*m

### DBRP3

A 16.0 mm H7 through-hole is machine-reamed in a 55 mm thick steel plate. Base HSS drilling parameters are $V_{\text{drill}} = 36$ m/min and $f_{\text{drill}} = 0.25$ mm/rev. Use a 0.30 mm diameter reaming allowance, 65% of drilling speed, 2.0 times drilling feed, and a 1.5 mm reamer chamfer approach.

> [!question]- Part 1. Find the pre-drill diameter $D_{\text{pre}}$ in mm and the reaming spindle speed $N_{\text{ream}}$ in rpm.
> **Hint**
>
> $D_{\text{pre}} = D_{\text{ream}} - \text{allowance}$ and $N_{\text{ream}} = 1000 V_{\text{ream}} / (\pi D_{\text{ream}})$.
>
> **Work**
>
> $D_{\text{pre}} = 16.0 - 0.30 = 15.70\text{ mm}$; $V_{\text{ream}} = (0.65)(36) = 23.40\text{ m/min}$; $N_{\text{ream}} = 1000(23.40)/(\pi \times 16.0) = 465.5\text{ rpm}$.
>
> **Answer:** $D_pre = 15.70$ mm; $N_ream = 465.5$ rpm

> [!question]- Part 2. Find the reaming machining time $t_{\text{ream}}$ in seconds.
> **Hint**
>
> $t_{\text{ream}} = 60(L + A_{\text{ream}})/(f_{\text{ream}} N_{\text{ream}})$.
>
> **Work**
>
> $f_{\text{ream}} = (2.0)(0.25) = 0.50\text{ mm/rev}$; $t_{\text{ream}} = 60(55 + 1.5)/[(0.50)(465.5)] = 14.6\text{ s}$.
>
> **Answer:** $t_ream = 14.56$ s

### DBRP4

A shop prepares internal threads for two fasteners: a metric $\text{M}20 \times 2.50$ thread (tapped to a depth of 24 mm at 130 rpm) and a US Unified $0.500\text{-}9$ UNC thread at 75% thread engagement.

> [!question]- Part 1. Find the metric tap drill size $\text{TDS}_{\text{metric}}$ in mm and the forward tapping time $t_{\text{tap}}$ in seconds.
> **Hint**
>
> $\text{TDS}_{\text{metric}} = D - p$ and $t_{\text{tap}} = 60L/(pN)$.
>
> **Work**
>
> $\text{TDS}_{\text{metric}} = 20 - 2.50 = 17.50\text{ mm}$; $t_{\text{tap}} = 60(24)/[(2.50)(130)] = 4.43\text{ s}$.
>
> **Answer:** $TDS_metric = 17.50$ mm; $t_tap = 4.431$ s

> [!question]- Part 2. Find the US Unified tap drill size $\text{TDS}_{\text{US}}$ in inches (75% formula).
> **Hint**
>
> $\text{TDS}_{\text{US}} = D - 75/(76.98 \times \text{TPI})$.
>
> **Work**
>
> $\text{TDS}_{\text{US}} = 0.500 - 75/(76.98 \times 9) = 0.3917\text{ in}$.
>
> **Answer:** $TDS_US = 0.3917$ in

### DBRP5

A horizontal crank shaper has crank radius $r = 130$ mm and pivot-to-bull-gear center distance $C = 260$ mm. It shapes a cast-iron block 200 mm long and 240 mm wide with 30 mm total approach plus overtravel and 8 mm side clearance on each side. Cutting parameters are $V_c = 20$ m/min, $f = 0.50$ mm/stroke, $d = 2.0$ mm, $u = 1.4$ $\text{W}\cdot\text{s/mm}^3$, and $\eta_m = 0.80$.

> [!question]- Part 1. Find the bull-gear return angle $\alpha_r$ in degrees and the cutting-to-return time ratio $R_t$.
> **Hint**
>
> $\cos(\alpha_r/2) = r/C$, $\alpha_c = 360^\circ - \alpha_r$, and $R_t = \alpha_c/\alpha_r$.
>
> **Work**
>
> $\alpha_r = 2\arccos(130/260) = 120.00^\circ$; $\alpha_c = 360^\circ - 120.00^\circ = 240.00^\circ$; $R_t = 240.00/120.00 = 2.000$.
>
> **Answer:** $alpha_r = 120.0$ deg; $R_t = 2.000$

> [!question]- Part 2. Find the stroke rate $N_s$ in strokes/min and the one-pass machining time $t_m$ in min.
> **Hint**
>
> $V_r = R_t V_c$, $t_{\text{stroke}} = L_s/V_c + L_s/V_r$ (with $L_s$ in m), $N_s = 1/t_{\text{stroke}}$, and $t_m = (W_{\text{eff}}/f) t_{\text{stroke}}$.
>
> **Work**
>
> $V_r = 40.00\text{ m/min}$, $L_s = 0.230\text{ m}$, $t_{\text{stroke}} = 0.01725\text{ min/stroke}$, $N_s = 58.0\text{ strokes/min}$; $W_{\text{eff}} = 256\text{ mm}$, $n = 512.0$, $t_m = 8.83\text{ min}$.
>
> **Answer:** $N_s = 57.97$ strokes/min; $t_m = 8.832$ min

> [!question]- Part 3. Find the required drive motor power $P_m$ in kW during the cutting stroke.
> **Hint**
>
> Convert $V_c$ to mm/s, then $\text{MRR}_c = V_c f d$ and $P_m = u \cdot \text{MRR}_c / (1000\eta_m)$.
>
> **Work**
>
> $V_c = 333.3\text{ mm/s}$, $\text{MRR}_c = 333.3\text{ mm}^3/\text{s}$, $P_m = (1.4)(333.3)/(1000 \times 0.80) = 0.583\text{ kW}$.
>
> **Answer:** $P_m = 0.5833$ kW

### DBRP6

A cast-iron machine bed 3.5 ft long and 16 in wide is planed on a double-housing planer using a single tool head. Approach plus overtravel is 0.75 ft, side clearance is 1.0 in on each side, $V_c = 35$ fpm, $V_r = 90$ fpm, and cross-feed is $f = 0.0625$ in/stroke. Neglect reversal pause.

> [!question]- Part 1. Find the time per double stroke $t_{\text{stroke}}$ in min/stroke and the number of strokes per pass.
> **Hint**
>
> $t_{\text{stroke}} = L_s/V_c + L_s/V_r$ (with $L_s$ in ft) and $n_{\text{strokes}} = W_{\text{eff}}/f$ (both in in).
>
> **Work**
>
> $L_s = 4.25\text{ ft}$, $t_{\text{stroke}} = 4.25/35 + 4.25/90 = 0.1687\text{ min/stroke}$; $W_{\text{eff}} = 18.0\text{ in}$, $n_{\text{strokes}} = 18.0/0.0625 = 288.0$.
>
> **Answer:** $t_stroke = 0.1687$ min/stroke; $n_strokes = 288.0$ strokes

> [!question]- Part 2. Find the total machining time for 3 passes in minutes.
> **Hint**
>
> $t_{\text{total}} = \text{passes} \times n_{\text{strokes}} \times t_{\text{stroke}}$.
>
> **Work**
>
> $t_{1\text{ pass}} = (288.0)(0.1687) = 48.57\text{ min}$; $t_{\text{total}} = 3(48.57) = 145.7\text{ min}$.
>
> **Answer:** $t_total = 145.7$ min

### DBRP7

An internal keyway $w = 6$ mm wide and $H = 4.50$ mm deep is pull-broached through a steel hub of length $L_w = 100$ mm. Roughing teeth take rise per tooth $t_c = 0.080$ mm/tooth, followed by 2 semi-finishing teeth at 0.020 mm/tooth each and 3 finishing teeth at zero rise. Specific cutting energy is $u = 2.2$ $\text{J/mm}^3$ and broaching speed is $V_b = 5.5$ m/min.

> [!question]- Part 1. Find the empirical tooth pitch $p$ rounded up to the nearest mm and the maximum simultaneously engaged teeth $n_{e,\max}$.
> **Hint**
>
> $p = \lceil 1.75\sqrt{L_w} \rceil$ and $n_{e,\max} = \lceil L_w / p \rceil$.
>
> **Work**
>
> $p_{\text{calc}} = 1.75\sqrt{ 100 } = 17.50\text{ mm} \Rightarrow p = 18\text{ mm}$; $n_{e,\max} = \lceil 100/18 \rceil = 6\text{ teeth}$.
>
> **Answer:** $p = 18.00$ mm; $n_e,max = 6.000$ teeth

> [!question]- Part 2. Find the total number of teeth $n_{\text{total}}$ on the broach and the peak pulling force $F_{\max}$ in kN.
> **Hint**
>
> $n_{\text{rough}} = \lceil H_{\text{rough}}/t_c \rceil$, $n_{\text{total}} = n_{\text{rough}} + n_{\text{semi}} + n_{\text{fin}}$, and $F_{\max} = n_{e,\max} w t_c u$ (in kN when $u$ is in $\text{J/mm}^3$).
>
> **Work**
>
> $H_{\text{rough}} = 4.460\text{ mm}$, $n_{\text{rough}} = 56$, $n_{\text{total}} = 61\text{ teeth}$; $F_{\max} = (6)(6)(0.080)(2.2) = 6.34\text{ kN}$.
>
> **Answer:** $n_total = 61.00$ teeth; $F_max = 6.336$ kN

> [!question]- Part 3. Find the broaching cutting power $P_b$ in kW and the active cutting stroke time $t_b$ in seconds.
> **Hint**
>
> Convert $V_b$ to m/s ($\div 60$), then $P_b = F_{\max} V_b$ and $t_b = (n_{\text{total}} p + L_w)/(1000 V_b)$.
>
> **Work**
>
> $V_b = 0.0917\text{ m/s}$, $P_b = (6.34)(0.0917) = 0.58\text{ kW}$; $L_{\text{stroke}} = 1.198\text{ m}$, $t_b = 1.198/0.0917 = 13.07\text{ s}$.
>
> **Answer:** $P_b = 0.5808$ kW; $t_b = 13.07$ s


## Terms

> [!question]- DBRT1. Sensitive drill press
> A hand-fed drill press with no power feed, used for small holes ($\le 12$ mm) so the operator can feel cutting torque spikes and avoid snapping fragile drills.

> [!question]- DBRT2. Drift (in drilling machines)
> A tapered steel wedge driven through the spindle or sleeve slot above the tang to eject a Morse taper-shank drill without damaging the tool or spindle.

> [!question]- DBRT3. Margin and body clearance (on a twist drill)
> The margin is the narrow full-diameter cylindrical strip along each land that sizes and guides the hole; body clearance is the relieved smaller diameter behind it that prevents rubbing and overheating.

> [!question]- DBRT4. Chisel edge and web thinning
> The chisel edge is the flat center line at the tip of the drill web where cutting speed is zero; web thinning grinds a notch at the flute base after resharpening to keep the chisel edge narrow and limit axial thrust.

> [!question]- DBRT5. Counterboring vs. spotfacing vs. countersinking
> Counterboring cuts a deep flat-bottomed $90^\circ$ recess for a cap screw; spotfacing squares a thin flat bearing pad on a rough casting; countersinking cuts a conical bevel ($82^\circ$ US, $90^\circ$ metric, $60^\circ$ center).

> [!question]- DBRT6. Trepanning
> A rotary hole-making operation using a hollow cutter with peripheral teeth that cuts an annular groove for large holes ($> 50$ mm), leaving a solid salvageable center core.

> [!question]- DBRT7. Three-tap set (taper, plug, bottoming)
> Taper tap has 8 to 10 chamfered threads to start cuts easily; plug tap has 3 to 5 chamfered threads for general/through-holes; bottoming tap has 1 to 1.5 chamfered threads to finish blind holes to the bottom.

> [!question]- DBRT8. Clapper box
> A hinged toolholder block on a shaper or planer that locks solidly during the forward cut and pivots outward on the return stroke so the cutting edge lifts clear of the workpiece.

> [!question]- DBRT9. Divided-table planer
> A planer with two separate worktables on one bed so the operator can set up a second heavy casting while the first is being machined, cutting idle setup time.

> [!question]- DBRT10. Chip gullet and rise per tooth (RPT) on a broach
> Rise per tooth is the height step between consecutive broach teeth that sets uncut chip thickness; the chip gullet is the curved space between teeth that holds the curled chip across the full workpiece length.


## Theory check

> [!question]- DBRC1. A drilled hole is 0.5 mm off its blueprint centerline. Can a machine reamer correct its position?
> No. A multi-flute reamer is guided by the existing hole walls and improves only diameter, roundness, and finish (IT6 to IT7). Only single-point boring aligns the hole axis to the machine spindle.

> [!question]- DBRC2. Why do machine spiral-fluted reamers use left-hand spirals, and why must you never reverse the spindle on withdrawal?
> Left-hand spirals oppose right-hand rotation so the reamer does not corkscrew into the work and chatter. Reversing on withdrawal wedges chips under the land, chipping the edges and scoring the bore.

> [!question]- DBRC3. What hole defect results from unequal drill lip lengths or angles, and what fails first if spindle rpm is too high?
> Unequal lip lengths or angles shift the chisel edge off-center and sweep an oversize hole. Excessive rpm burns the outer corners of the lips first because peripheral speed $V = \pi D N/1000$ peaks at the outer diameter.

> [!question]- DBRC4. How are cutting torque and axial thrust distributed between a twist drill's main lips and chisel edge?
> The two main cutting lips generate roughly 80% to 85% of the cutting torque, while the blunt chisel edge produces only about 10% of the torque but 50% to 60% of the total axial thrust force.

> [!question]- DBRC5. How do primary cutting motion and feed motion differ between a horizontal shaper and a planer?
> In a shaper, the tool (ram) reciprocates and the workpiece (table) feeds transversely. In a planer, the heavy worktable reciprocates and the stationary tool head feeds transversely.

> [!question]- DBRC6. When does cross-feed occur on a shaper or planer, and how do their tool clearance angles compare to lathe tools?
> Cross-feed indexes strictly at the end of the return stroke while the tool is clear of the work. Shaper and planer tools use smaller front and side clearance ($3^\circ$ to $5^\circ$) to withstand intermittent entry impact.

> [!question]- DBRC7. Why are pull broaches preferred over push broaches for long internal cuts, and what is the rise per tooth of the finishing teeth?
> Pull broaches load the slender bar in tension, avoiding column buckling so they can be longer and take deeper cuts. Finishing (sizing) teeth have zero rise per tooth (identical height) to maintain final hole accuracy.

> [!question]- DBRC8. What happens if a coarse 6 TPI power saw blade is used to cut 1.5 mm thick steel tubing?
> It violates the 2-to-3 engaged teeth rule: the thin tube wall falls between adjacent teeth, catches, and strips the teeth off the blade. Use a fine 18 to 32 TPI blade (wavy set) for thin tubing.
