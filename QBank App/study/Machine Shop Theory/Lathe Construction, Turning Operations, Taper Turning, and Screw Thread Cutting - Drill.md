---
type: drill-set
generated: drill_to_md
drill: mshop-lathe-construction-turning
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting"
companion: "[[Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting - Reviewer]]"
tags:
  - drill
---
# Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting - Reviewer]].

## Formulas from memory

> [!question]- LTT1F1. Engine lathe swing over bed in terms of center height $H_c$
> $$\text{Swing} = 2 H_c$$ where $H_c$ is the vertical distance from the bed ways to the spindle centerline.

> [!question]- LTT1F2. Radial depth of cut $d_{\text{cut}}$ from initial diameter $D_1$ and final diameter $D_2$
> $$d_{\text{cut}} = \frac{D_1 - D_2}{2}$$ Radial depth of cut is always half the diameter reduction.

> [!question]- LTT1F3. Angular shift $\theta$ and effective rake and clearance when a turning tool is set above center by $+h$
> $$\theta = \arcsin\left(\frac{2h}{D}\right), \quad \alpha_{\text{eff}} = \alpha_0 + \theta, \quad \gamma_{\text{eff}} = \gamma_0 - \theta$$ Setting below center ($-h$) reverses the signs.

> [!question]- LTT1F4. Taper per unit length $T$, taper per foot ($\text{TPF}$), and taper half-angle $\alpha$
> $$T = \frac{D - d}{l}, \quad \text{TPF} = 12\left(\frac{D - d}{l}\right), \quad \tan\alpha = \frac{D - d}{2l} = \frac{T}{2} = \frac{\text{TPF}}{24}$$ Included angle is $2\alpha$.

> [!question]- LTT1F5. Tailstock set-over $S$ (standard small-angle formula and exact formula)
> $$S = \frac{L(D - d)}{2l} = \frac{L \cdot \text{TPF}}{24} \quad (\text{exact: } S = L\sin\alpha)$$ where $L$ is the total workpiece length between centers.

> [!question]- LTT1F6. Standard Jarno taper #$N$ dimensions ($D$, $d$, $l$) and taper per foot
> $$D = \frac{N}{8}, \quad d = \frac{N}{10}, \quad l = \frac{N}{2}$$ all in inches, with $\text{TPF} = 0.600\text{ in/ft}$ ($1:20$) for every Jarno number.

> [!question]- LTT1F7. Screw thread lead $L_t$ for a $k$-start thread and helix (lead) angle $\lambda$ at pitch diameter $D_p$
> $$L_t = k p, \qquad \tan\lambda = \frac{L_t}{\pi D_p}$$ where $p$ is pitch and $k$ is the number of starts.

> [!question]- LTT1F8. ISO $60^\circ$ external thread depth $h_{\text{ext}}$, pitch diameter $D_p$, and compound rest infeed $d_{\text{comp}}$ at $29.5^\circ$
> $$h_{\text{ext}} = 0.61343\,p, \quad D_p = D - 0.64952\,p, \quad d_{\text{comp}} = \frac{h_{\text{ext}}}{\cos 29.5^\circ} \approx 1.149\,h_{\text{ext}}$$

> [!question]- LTT1F9. Lathe change-gear ratio for inch-on-inch threading and metric-on-inch threading (127-tooth gear)
> $$\frac{\text{Drivers}}{\text{Driven}} = \frac{L_t}{L_{\text{ls}}} = \frac{\text{TPI}_{\text{ls}}}{\text{TPI}_{\text{work}}} \text{ (single-start inch)}, \qquad \frac{\text{Drivers}}{\text{Driven}} = \frac{5\,L_t\,\text{TPI}_{\text{ls}}}{127} \text{ (metric } L_t \text{ in mm)}$$

> [!question]- LTT1F10. Turning/boring time $t_m$, multi-pass count $n_p$, and solid-bar facing time $t_{\text{face}}$ at constant rpm
> $$t_m = \frac{L + A + O}{f N}, \qquad n_p = \left\lceil \frac{D_1 - D_2}{2 d_{\max}} \right\rceil, \qquad t_{\text{face}} = \frac{D/2 + A}{f N}$$

> [!question]- LTT1F11. Exact vs. approximate turning MRR and cutting/motor power ($P_c$, $P_m$)
> $$\text{MRR}_{\text{exact}} = \pi D_{\text{avg}} d_{\text{cut}} f N, \quad \text{MRR}_{\text{approx}} = 1000 V f d_{\text{cut}} \text{ (mm}^3/\text{min)}$$ Convert to $\text{mm}^3/\text{s}$ (divide by $60$), then $P_c = u \cdot \text{MRR}$ (W) and $P_m = P_c / \eta_m$.

> [!question]- LTT1F12. Ideal peak-to-valley roughness $R_{\max}$ and arithmetic average roughness $R_a$ in turning
> $$R_{\max} \approx \frac{f^2}{8 r_n}, \qquad R_a \approx \frac{f^2}{32 r_n}$$ with feed $f$ and tool nose radius $r_n$ in the same length unit.


## Problems with fresh numbers

### LTT1P1

A solid steel shaft ($E = 205\text{ GPa}$) of diameter $D = 35\text{ mm}$ and unsupported length $L = 480\text{ mm}$ experiences a radial turning force $F_r = 225\text{ N}$.

> [!question]- Part 1. Calculate the slenderness ratio $L/D$.
> **Hint**
>
> Divide unsupported length $L$ by shaft diameter $D$.
>
> **Work**
>
> $L/D = 480 / 35 = 13.71$
>
> **Answer:** $L/D = 13.71$

> [!question]- Part 2. Find the maximum radial deflection if held as a cantilever in a chuck ($\delta_{\text{cant}}$) and if mounted between centers ($\delta_{\text{ss}}$), both in mm.
> **Hint**
>
> $I = \pi D^4 / 64$, $\delta_{\text{cant}} = F_r L^3 / (3EI)$, and $\delta_{\text{ss}} = F_r L^3 / (48EI)$.
>
> **Work**
>
> $I = \pi(35)^4 / 64 = 73,661.8\text{ mm}^4$; $\delta_{\text{cant}} = (225)(480)^3 / (3 \cdot 205000 \cdot 73,661.8) = 0.549\text{ mm}$; $\delta_{\text{ss}} = \delta_{\text{cant}} / 16 = 0.034\text{ mm}$
>
> **Answer:** $d_cant = 0.5493$ mm; $d_ss = 0.03433$ mm

> [!question]- Part 3. Find the maximum radial deflection $\delta_{\text{rest}}$ in mm when a steady rest is added at midspan (effective span $L/2$).
> **Hint**
>
> Halving the unsupported span divides cubic deflection by $2^3 = 8$.
>
> **Work**
>
> $\delta_{\text{rest}} = \delta_{\text{ss}} / 8 = 0.0343 / 8 = 0.0043\text{ mm}$
>
> **Answer:** $d_rest = 0.004291$ mm

### LTT1P2

A single-point turning tool ground with back rake $\alpha_0 = 8^\circ$ and end clearance $\gamma_0 = 6^\circ$ is mounted $h = 2.6\text{ mm}$ off center while turning a $D = 60\text{ mm}$ shaft.

> [!question]- Part 1. Compute the angular shift $\theta$ of the tangent plane in degrees.
> **Hint**
>
> $\theta = \arcsin(2h/D)$.
>
> **Work**
>
> $\theta = \arcsin(2 \times 2.6 / 60) = 4.97^\circ$
>
> **Answer:** $theta = 4.972$ deg

> [!question]- Part 2. Find the effective back rake $\alpha_{\text{eff}}$ and effective end clearance $\gamma_{\text{eff}}$ in degrees when the tool is set $2.6\text{ mm}$ above center.
> **Hint**
>
> Above center ($+h$) increases effective rake ($\alpha_0 + \theta$) and decreases effective clearance ($\gamma_0 - \theta$).
>
> **Work**
>
> $\alpha_{\text{eff}} = 8 + 4.97 = 12.97^\circ$; $\gamma_{\text{eff}} = 6 - 4.97 = 1.03^\circ$
>
> **Answer:** $alpha_eff = 12.97$ deg; $gamma_eff = 1.028$ deg

### LTT1P3

A steel shaft of total length $L = 300\text{ mm}$ mounted between centers requires an external tapered section of length $l = 130\text{ mm}$ reducing from $D = 48\text{ mm}$ to $d = 36\text{ mm}$.

> [!question]- Part 1. Calculate the taper half-angle $\alpha$ in degrees.
> **Hint**
>
> $\tan\alpha = (D - d)/(2l)$.
>
> **Work**
>
> $\alpha = \arctan((48 - 36) / (2 \times 130)) = 2.64^\circ$
>
> **Answer:** $alpha = 2.643$ deg

> [!question]- Part 2. Find the required tailstock set-over using the standard shop formula ($S_{\text{std}}$) and the exact formula ($S_{\text{exact}} = L\sin\alpha$), in mm.
> **Hint**
>
> Use total bar length $L$ in the numerator: $S_{\text{std}} = L(D - d)/(2l)$.
>
> **Work**
>
> $S_{\text{std}} = 300(48 - 36) / (2 \times 130) = 13.85\text{ mm}$; $S_{\text{exact}} = 300\sin(2.643^\circ) = 13.83\text{ mm}$
>
> **Answer:** $S_std = 13.85$ mm; $S_exact = 13.83$ mm

### LTT1P4

A shop drawing calls for a standard **Jarno No. 9** self-holding taper (constant $\text{TPF} = 0.600\text{ in/ft}$).

> [!question]- Part 1. Determine the large diameter $D$, small diameter $d$, and taper length $l$ in inches.
> **Hint**
>
> For Jarno #$N$: $D = N/8$, $d = N/10$, and $l = N/2$ (all in inches).
>
> **Work**
>
> $D = 9/8 = 1.125\text{ in}$; $d = 9/10 = 0.900\text{ in}$; $l = 9/2 = 4.500\text{ in}$
>
> **Answer:** $D = 1.125$ in; $d = 0.9000$ in; $l = 4.500$ in

### LTT1P5

An ISO metric single-start external thread `M22 x 3.50` (major diameter $D = 22\text{ mm}$, pitch $p = 3.50\text{ mm}$) is cut on a lathe with a $4\text{ TPI}$ inch lead screw using a $127$-tooth driven transposing gear and a compound rest set to $29.5^\circ$.

> [!question]- Part 1. Find the external thread depth $h_{\text{ext}}$ and required compound rest infeed reading $d_{\text{comp}}$ in mm.
> **Hint**
>
> $h_{\text{ext}} = 0.61343\,p$ and $d_{\text{comp}} = h_{\text{ext}} / \cos 29.5^\circ$.
>
> **Work**
>
> $h_{\text{ext}} = 0.61343(3.50) = 2.147\text{ mm}$; $d_{\text{comp}} = 2.147 / \cos 29.5^\circ = 2.467\text{ mm}$
>
> **Answer:** $h_ext = 2.147$ mm; $d_comp = 2.467$ mm

> [!question]- Part 2. Compute the helix angle $\lambda$ at the pitch diameter ($D_p = D - 0.64952\,p$) in degrees.
> **Hint**
>
> $\tan\lambda = p / (\pi D_p)$ for a single-start thread.
>
> **Work**
>
> $D_p = 22 - 0.64952(3.50) = 19.727\text{ mm}$; $\lambda = \arctan(3.50 / (\pi \times 19.727)) = 3.23^\circ$
>
> **Answer:** $lambda = 3.232$ deg

> [!question]- Part 3. Determine the required driver gear teeth paired with the $127$-tooth driven gear.
> **Hint**
>
> $\text{Drivers}/\text{Driven} = (5\,L_t\,\text{TPI}_{\text{ls}}) / 127$.
>
> **Work**
>
> $\text{Driver} = 5(3.50)(4) = 70\text{ teeth}$
>
> **Answer:** $Driver = 70.00$ teeth

### LTT1P6

A solid steel bar of initial diameter $D_1 = 56\text{ mm}$ is turned down to $D_2 = 44.0\text{ mm}$ in two equal radial passes ($d_{\text{cut}} = 3.0\text{ mm}$ each) over length $L = 180\text{ mm}$ with combined approach and overtravel $A + O = 10\text{ mm}$. Cutting speed is maintained at $V = 70\text{ m/min}$ at the start diameter of each pass, with feed $f = 0.20\text{ mm/rev}$.

> [!question]- Part 1. Compute the Pass 1 spindle speed $N_1$ (rpm) and total two-pass turning time $t_{\text{turn}}$ (min).
> **Hint**
>
> $N_i = 1000V/(\pi D_i)$ with $D_{\text{mid}} = D_1 - 2 d_{\text{cut}}$ for Pass 2; sum $t_1 + t_2$.
>
> **Work**
>
> $N_1 = 1000(70)/(\pi \cdot 56) = 397.89\text{ rpm}$; $N_2 = 1000(70)/(\pi \cdot 50.0) = 445.63\text{ rpm}$; $t_{\text{turn}} = 2.388 + 2.132 = 4.52\text{ min}$
>
> **Answer:** $N_1 = 397.9$ rpm; $t_turn = 4.519$ min

> [!question]- Part 2. Find the time $t_{\text{face}}$ in seconds to face one end of the finished $44.0\text{ mm}$ bar at constant rpm ($V = 70\text{ m/min}$ at OD, approach $A_{\text{face}} = 3\text{ mm}$).
> **Hint**
>
> Radial travel for a solid bar is $D_2/2 + A_{\text{face}}$; multiply minutes by $60$ for seconds.
>
> **Work**
>
> $N_{\text{face}} = 1000(70)/(\pi \cdot 44.0) = 506.40\text{ rpm}$; $t_{\text{face}} = 60(44.0/2 + 3)/(0.20 \cdot 506.40) = 14.8\text{ s}$
>
> **Answer:** $t_face = 14.81$ s

### LTT1P7

A steel bar ($u = 2.2\text{ J/mm}^3$) of diameter $D_1 = 48\text{ mm}$ is turned with radial depth of cut $d_{\text{cut}} = 2.5\text{ mm}$ at cutting speed $V = 70\text{ m/min}$ (at $D_1$) and feed $f = 0.25\text{ mm/rev}$. The carbide insert has nose radius $r_n = 0.4\text{ mm}$ and lathe drive efficiency is $\eta_m = 0.75$.

> [!question]- Part 1. Compute the exact material removal rate $\text{MRR}_{\text{exact}}$ in $\text{mm}^3/\text{s}$.
> **Hint**
>
> $D_{\text{avg}} = D_1 - d_{\text{cut}}$ and $\text{MRR}_{\text{exact}} = \pi D_{\text{avg}} d_{\text{cut}} f N_1 / 60$.
>
> **Work**
>
> $N_1 = 464.20\text{ rpm}$, $D_{\text{avg}} = 45.5\text{ mm}$; $\text{MRR} = \pi(45.5)(2.5)(0.25)(464.20)/60 = 691.2\text{ mm}^3/\text{s}$
>
> **Answer:** $MRR = 691.2$ mm^3/s

> [!question]- Part 2. Find the required drive motor power $P_m$ in kW.
> **Hint**
>
> $P_c = u \cdot \text{MRR} / 1000$ (kW) and $P_m = P_c / \eta_m$.
>
> **Work**
>
> $P_c = (2.2)(691.2)/1000 = 1.52\text{ kW}$; $P_m = 1.52 / 0.75 = 2.03\text{ kW}$
>
> **Answer:** $P_m = 2.027$ kW

> [!question]- Part 3. Calculate the ideal arithmetic average surface roughness $R_a$ in $\mu\text{m}$.
> **Hint**
>
> $R_a \approx f^2 / (32 r_n)$ in mm; multiply by $1000$ to convert to $\mu\text{m}$.
>
> **Work**
>
> $R_a = 1000(0.25)^2 / (32 \times 0.4) = 4.88\ \mu\text{m}$
>
> **Answer:** $R_a = 4.883$ um


## Terms

> [!question]- LTT1T1. Lathe bed and ways
> The heavy ribbed gray cast-iron frame that supports all assemblies; its precision-ground inverted-V and flat ways guide the carriage and tailstock while shedding chips.

> [!question]- LTT1T2. Headstock back gear
> A reduction countershaft gear train inside the headstock that disconnects direct drive to lower spindle rpm and multiply torque for heavy cuts, large diameters, or threading.

> [!question]- LTT1T3. Feed rod vs. lead screw
> The feed rod (keyed smooth shaft) drives routine longitudinal and cross power feeds; the lead screw (precision Acme-threaded shaft) engages via the split half-nut exclusively for thread cutting.

> [!question]- LTT1T4. Lathe size specification (e.g., $14 \times 40$)
> Specified by swing over bed ($= 2H_c$, largest diameter clearing the ways) and maximum distance between centers: $14 \times 40$ means $14\text{ in}$ swing and $40\text{ in}$ between centers.

> [!question]- LTT1T5. Turret (saddle) lathe vs. capstan (ram-type) lathe
> Both replace the tailstock with a 6-station hexagonal turret; a saddle turret rides directly on the bed ways for heavy batch work, while a capstan turret slides on a light ram atop a clamped saddle for fast bar work.

> [!question]- LTT1T6. 3-jaw universal chuck vs. 4-jaw independent chuck
> A 3-jaw universal chuck uses a spiral scroll to self-center round or hex stock rapidly ($0.05$ to $0.10\text{ mm}$ runout); a 4-jaw independent chuck moves each jaw separately for irregular parts, eccentric setups, or $< 0.01\text{ mm}$ truing.

> [!question]- LTT1T7. Dead center, live center, half center, and pipe center
> Dead center is a stationary $60^\circ$ point (requires lubrication); live center rotates on bearings; half center has a ground flat for facing clearance; pipe center has a wide rotating cone for hollow tubes.

> [!question]- LTT1T8. Lathe mandrel (definition, standard taper, and valid types)
> A hardened shaft with a slight standard taper ($\sim 0.0005\text{ in/in}$ or $1:2000$) pressed into a finished bore to turn the OD concentric between centers. Valid types: solid (plain), expanding, gang, and taper.

> [!question]- LTT1T9. Steady rest vs. follower rest
> Steady rest has 3 adjustable jaws and bolts stationary to the bed ways; follower rest has 2 jaws and bolts to the carriage saddle so it travels continuously with the cutting tool on slender shafts ($L/D > 10$).

> [!question]- LTT1T10. Boring vs. reaming, and knurling
> Boring enlarges an existing hole with a single-point bar and corrects axis drift (unlike reaming, which follows the existing hole). Knurling is cold plastic forming (no chips) that raises a grip pattern and slightly increases OD.

> [!question]- LTT1T11. Self-holding taper vs. self-releasing (steep) taper
> Self-holding tapers (Morse, B&S, Jarno; half-angle $< 3^\circ$) lock by friction without a drawbar; self-releasing steep tapers (ASA/NMTB/CAT at $3.5\text{ in/ft}$ or $7:24$) use a drawbar and release immediately when unclamped.


## Theory check

> [!question]- LTT1C1. Why is an engine lathe bed cast from gray cast iron rather than welded from mild steel plate?
> Gray cast iron's flake-graphite microstructure gives high vibration damping capacity, compressive strength, and wear resistance on ground ways, whereas welded mild steel rings and transmits chatter to the tool.

> [!question]- LTT1C2. What happens to effective rake and clearance when a turning tool is set above center ($+h$) vs. below center ($-h$)?
> Above center tilts the tangent plane by $\theta = \arcsin(2h/D)$, increasing effective rake ($\alpha_0 + \theta$) and decreasing effective clearance ($\gamma_0 - \theta$), risking flank rubbing. Below center decreases rake and increases clearance.

> [!question]- LTT1C3. Why does the tailstock set-over formula use total workpiece length $L$ instead of tapered length $l$, and what are its limits?
> Because the centers support the extreme ends of the entire bar separated by $L$, tilting the axis by $\alpha$ requires $S = L\sin\alpha \approx L(D-d)/(2l)$. It works only for shallow ($\alpha \lesssim 8^\circ$) external tapers between centers.

> [!question]- LTT1C4. When should you choose the compound rest, taper attachment, tailstock set-over, or broad-nose form tool for taper turning?
> Compound rest: short, steep external or internal tapers (hand-fed). Taper attachment: accurate production external or internal tapers up to $10^\circ$ to $12^\circ$. Tailstock set-over: long shallow external tapers between centers. Form tool: very short chamfers/tapers ($< 25\text{ mm}$).

> [!question]- LTT1C5. Why is the compound rest swiveled to $29^\circ$ to $29.5^\circ$ when cutting a $60^\circ$ V-thread instead of plunging radially at $0^\circ$?
> Angled infeed at $29^\circ$ to $29.5^\circ$ makes the leading edge do nearly all the cutting while the trailing edge takes a light skimming shave; $0^\circ$ radial plunge cuts on both flanks at once, causing colliding chips, high radial force, and chatter.

> [!question]- LTT1C6. State the thread chasing dial engagement rules for inch threads and the rule for cutting metric threads on an inch lead screw.
> On an even-TPI inch lead screw: even TPI engages on any line, odd TPI on any numbered line, and half-threads ($11\frac{1}{2}$ TPI) on opposite numbered lines. For metric threads on an inch lead screw, never open the half-nut; retract the tool and reverse the spindle.

> [!question]- LTT1C7. Why does a 127-tooth transposing gear allow exact metric thread cutting on an inch lead screw?
> Because $1\text{ in} = 25.4\text{ mm} = 127/5\text{ mm}$ is an exact identity, so $\text{Drivers}/\text{Driven} = (5\,L_t\,\text{TPI}_{\text{ls}})/127$ reproduces the exact metric lead without pitch error.

> [!question]- LTT1C8. Why does the shop formula $\text{MRR}_{\text{approx}} = 1000 V f d_{\text{cut}}$ overestimate exact turning MRR?
> Because $V$ is evaluated at the outer diameter $D_1$, which is larger than the mean diameter $D_{\text{avg}} = D_1 - d_{\text{cut}}$ of the removed annulus; the overestimate fraction is $d_{\text{cut}} / (D_1 - d_{\text{cut}})$.

> [!question]- LTT1C9. Match four common turning defects to their primary root causes: unintended taper, chatter, facing center pip, and torn ductile finish.
> Unintended taper: misaligned tailstock or shaft bending. Chatter: excess overhang or loose gibs. Facing center pip: tool set off center height. Torn ductile finish: built-up edge at low speed or dull cutting edge.
