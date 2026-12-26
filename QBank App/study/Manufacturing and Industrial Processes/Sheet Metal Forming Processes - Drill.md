---
type: drill-set
generated: drill_to_md
drill: mfg-sheet-metal-forming-processes
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Sheet Metal Forming Processes"
companion: "[[Sheet Metal Forming Processes - Reviewer]]"
tags:
  - drill
---
# Sheet Metal Forming Processes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Sheet Metal Forming Processes - Reviewer]].

## Formulas from memory

> [!question]- SMF1. Radial die clearance $c$ and diametral clearance in sheet-metal shearing
> $$c = a \cdot t$$ with total diametral clearance $2c$, where $t$ is sheet thickness (mm or in) and $a$ is the clearance allowance ($0.045$ soft aluminum, $0.060$ cold-rolled steel/brass/soft stainless, $0.075$ hard stainless).

> [!question]- SMF2. Punch and die diameter sizing rules for blanking (target $D_b$) versus piercing (target $D_h$)
> **Blanking (slug kept):** $$D_{\text{die}} = D_b, \qquad D_{\text{punch}} = D_b - 2c$$ **Piercing (hole kept):** $$D_{\text{punch}} = D_h, \qquad D_{\text{die}} = D_h + 2c$$

> [!question]- SMF3. Shearing (cutting) force $F$ for perimeter $L$, plus the fallback estimate from tensile strength $TS$
> $$F = S \cdot t \cdot L = \tau_{\text{ult}} \cdot t \cdot L$$ where $L = \pi d$ (round), $4s$ (square), $2(a+b)$ (rectangle), or $w$ (straight shear). When only $TS$ is given, use $S \approx 0.7\,TS$.

> [!question]- SMF4. Cleveland Steel Tool shop rule for mild-steel round-hole punching force in short tons (when no $\tau_{\text{ult}}$ is given)
> $$F_{\text{tons}} = 80 \cdot d \cdot t$$ with $d$ and $t$ in inches and $F_{\text{tons}}$ in short tons ($2,000\text{ lb}$); implies $\tau_{\text{ult}} = 160,000/\pi \approx 50.93\text{ ksi}$.

> [!question]- SMF5. Maximum number of identical holes $n_{\max}$ punched in one press stroke
> $$n_{\max} = \left\lfloor \frac{F_{\text{press}}}{F_1} \right\rfloor$$ Always truncate down to a whole integer, and exclude any decoy factor of safety from $F_1$.

> [!question]- SMF6. Punching energy per cut $E$ (board triangular model and textbook penetration model) and average press power $P$
> $$E = \frac{1}{2} F_{\max} t = \frac{1}{2} \tau_{\text{ult}} L t^2 \quad (\text{textbook: } E = c_p F_{\max} t)$$ $$P = \frac{E \cdot n}{60}$$ with $t$ in m for $E$ in J, $n$ in holes/min, and $P$ in W (or kW when $E$ is in kJ).

> [!question]- SMF7. Bend allowance $BA$ and the threshold for selecting neutral-axis shift factor $K_{ba}$
> $$BA = 2\pi \frac{A}{360}(R + K_{ba} t)$$ where $A$ is bend angle in degrees, $R$ is inside bend radius, $K_{ba} = 0.33$ when $R < 2t$, and $K_{ba} = 0.50$ when $R \ge 2t$.

> [!question]- SMF8. Cubic springback radius ratio $R_i/R_f$ (Kalpakjian & Schmid) and Groover springback ratio $SB$
> $$\frac{R_i}{R_f} = 4\left(\frac{R_i Y}{E t}\right)^3 - 3\left(\frac{R_i Y}{E t}\right) + 1, \qquad SB = \frac{\alpha'_b - \alpha_b}{\alpha_b}$$

> [!question]- SMF9. Maximum bending force $F_b$ and die factor $K_{bf}$ values for V-bending, edge bending, and U-bending
> $$F_b = K_{bf} \frac{TS \cdot w \cdot t^2}{D}$$ where $w$ is bend width, $D$ is die opening span, $K_{bf} = 1.33$ (V-bending), $K_{bf} = 0.33$ (edge/wiping bending), and $K_{bf} = 0.67$ (U-bending).

> [!question]- SMF10. Cylindrical cup blank diameter $D_b$, Drawing Ratio $DR$, Reduction $r$, and single-stage feasibility limits
> $$D_b = \sqrt{D_p^2 + 4 D_p h}, \qquad DR = \frac{D_b}{D_p} \le 2.0, \qquad r = 1 - \frac{1}{DR} \le 0.50, \qquad \frac{t}{D_b} \ge 0.01$$

> [!question]- SMF11. Maximum deep-drawing punch force $F_{\max}$ and blank-holder force $F_h$
> $$F_{\max} = \pi D_p t (TS)\left(\frac{D_b}{D_p} - 0.7\right)$$ $$F_h = 0.015\,Y \pi \left[D_b^2 - (D_p + 2.2 t + 2 R_d)^2\right]$$

> [!question]- SMF12. Sine law for final wall thickness $t_f$ in shear spinning (power spinning)
> $$t_f = t_0 \sin \alpha$$ where $t_0$ is initial blank thickness and $\alpha$ is the cone half-angle measured from the spindle axis.


## Problems with fresh numbers

### SMP1

A flat washer of outside diameter $D_b = 48.0\text{ mm}$ and inside hole diameter $D_h = 30.0\text{ mm}$ is stamped from $3.0\text{ mm}$ thick sheet with clearance allowance $a = 0.075$.

> [!question]- Part 1. Find the radial die clearance $c$ in mm.
> **Hint**
>
> $c = a \cdot t$
>
> **Work**
>
> $c = (0.075)(3.0\text{ mm}) = 0.225\text{ mm}$
>
> **Answer:** $c = 0.2250$ mm

> [!question]- Part 2. Find the blanking punch diameter in mm (blanking die $= D_b$).
> **Hint**
>
> For blanking, the die gets $D_b$ and the punch gets $D_b - 2c$.
>
> **Work**
>
> $D_{\text{punch, blank}} = 48.0 - 2(0.225) = 47.550\text{ mm}$
>
> **Answer:** $D_punch = 47.550$ mm

> [!question]- Part 3. Find the piercing die diameter in mm (piercing punch $= D_h$).
> **Hint**
>
> For piercing, the punch gets $D_h$ and the die gets $D_h + 2c$.
>
> **Work**
>
> $D_{\text{die, pierce}} = 30.0 + 2(0.225) = 30.450\text{ mm}$
>
> **Answer:** $D_die = 30.450$ mm

### SMP2

A $1.50\text{ in}$ diameter hole is punched through a $0.625\text{ in}$ thick plate whose ultimate shearing stress is $\tau_{\text{ult}} = 180\text{ MPa}$. A factor of safety of $3$ is stated in the problem (use $1\text{ MPa} = 145.0377\text{ psi}$).

> [!question]- Part 1. Find the punching force required in lb.
> **Hint**
>
> Convert $\tau_{\text{ult}}$ to psi and compute $F = \tau_{\text{ult}} \pi d t$. Exclude the decoy $FS$.
>
> **Work**
>
> $\tau_{\text{ult}} = (180)(145.0377) = 26,106.79\text{ psi}$; $F = (26,106.79)(\pi)(1.50)(0.625) = 76,891\text{ lb}$
>
> **Answer:** $F = 76,891$ lb

> [!question]- Part 2. Express the required punching force in short tons ($1\text{ ton} = 2,000\text{ lb}$).
> **Hint**
>
> Divide force in lb by $2,000$.
>
> **Work**
>
> $F_{\text{tons}} = 76,891 / 2,000 = 38.45\text{ tons}$
>
> **Answer:** $F_tons = 38.45$ tons

### SMP3

Using the Cleveland Steel Tool shop rule (no shear stress specified), a press punches $2$ identical holes of $3.00\text{ in}$ diameter simultaneously through a $0.500\text{ in}$ thick mild steel plate in one stroke.

> [!question]- Part 1. Find the press force required per hole in short tons.
> **Hint**
>
> $F_1 = 80 d t$ with $d$ and $t$ in inches.
>
> **Work**
>
> $F_1 = 80(3.00)(0.500) = 120.00\text{ tons/hole}$
>
> **Answer:** $F_1 = 120.00$ tons

> [!question]- Part 2. Find the total press tonnage required for all $2$ holes in one stroke.
> **Hint**
>
> $F_{\text{total}} = N \cdot F_1$
>
> **Work**
>
> $F_{\text{total}} = (2)(120.00) = 240.00\text{ tons}$
>
> **Answer:** $F_total = 240.00$ tons

### SMP4

A $60\text{ ton}$ press punches $0.875\text{ in}$ diameter holes in one motion through a $0.1875\text{ in}$ thick steel plate with ultimate shear stress $\tau_{\text{ult}} = 54\text{ ksi}$. A factor of safety of $2$ is also mentioned ($1\text{ ton} = 2,000\text{ lb}$).

> [!question]- Part 1. Find the punching force required for one hole in lb (ignoring $FS$).
> **Hint**
>
> $F_1 = \tau_{\text{ult}} \pi d t$ with $\tau_{\text{ult}}$ in psi.
>
> **Work**
>
> $F_1 = (54,000)(\pi)(0.875)(0.1875) = 27,832.55\text{ lb}$
>
> **Answer:** $F_1 = 27,832.55$ lb

> [!question]- Part 2. Find the maximum number of whole holes that can be punched in one stroke.
> **Hint**
>
> Compute $F_{\text{press}}/F_1$ and truncate down to an integer.
>
> **Work**
>
> $n_{\text{raw}} = 120,000 / 27,832.55 = 4.311 \implies n_{\max} = 4\text{ holes}$
>
> **Answer:** $n_max = 4.000$ holes

### SMP5

A flywheel press punches $24\text{ holes/min}$ of $20\text{ mm}$ diameter from a $15\text{ mm}$ thick steel plate with ultimate shear stress $\tau_{\text{ult}} = 440\text{ MPa}$.

> [!question]- Part 1. Find the punching force per hole in kN.
> **Hint**
>
> $F = \tau_{\text{ult}} \pi d t$ (in N when $\tau_{\text{ult}}$ is in MPa and $d, t$ are in mm).
>
> **Work**
>
> $F = (440)(\pi)(20)(15) / 1000 = 414.69\text{ kN}$
>
> **Answer:** $F = 414.69$ kN

> [!question]- Part 2. Find the punching energy per hole in kJ using the board triangular model ($E = \frac{1}{2} F t$).
> **Hint**
>
> Convert $t$ to meters before multiplying by $F$ in kN.
>
> **Work**
>
> $E = 0.5(414.69\text{ kN})(15/1000\text{ m}) = 3.11\text{ kJ}$
>
> **Answer:** $E = 3.110$ kJ

> [!question]- Part 3. Find the average flywheel power required in kW.
> **Hint**
>
> $P = E \cdot n / 60$
>
> **Work**
>
> $P = (3.11)(24) / 60 = 1.24\text{ kW}$
>
> **Answer:** $P = 1.244$ kW

### SMP6

A steel plate has ultimate shear stress $\tau_{\text{ult}} = 460\text{ MPa}$. Using the board energy model $E = \frac{1}{2} \tau_{\text{ult}} L t^2$, evaluate two energy-limited punching jobs.

> [!question]- Part 1. Find the maximum side $s$ (in mm) of a square hole punched in a $25\text{ mm}$ thick plate when $6\text{ kJ}$ of energy is available.
> **Hint**
>
> For a square hole $L = 4s$, so $E = 2 \tau_{\text{ult}} s t^2$ and $s = E / (2 \tau_{\text{ult}} t^2)$.
>
> **Work**
>
> $s = 6,000 / [2(460 \times 10^6)(25/1000)^2] \times 1000 = 10.43\text{ mm}$
>
> **Answer:** $s = 10.43$ mm

> [!question]- Part 2. Find the maximum plate thickness $t$ (in mm) for punching a $25\text{ mm}$ round hole with $8\text{ kJ}$ of kinetic energy.
> **Hint**
>
> For a round hole $L = \pi d$, so $t = \sqrt{2 E / (\tau_{\text{ult}} \pi d)}$.
>
> **Work**
>
> $t = \sqrt{2(8,000) / [(460 \times 10^6)(\pi)(25/1000)]} \times 1000 = 21.04\text{ mm}$
>
> **Answer:** $t = 21.04$ mm

### SMP7

A steel bracket of width $w = 200\text{ mm}$ and thickness $t = 4.0\text{ mm}$ is bent $A = 60^\circ$ in a V-die of opening $D = 25\text{ mm}$ using punch radius $R_i = 4.2\text{ mm}$. Two straight legs of $40\text{ mm}$ and $45\text{ mm}$ extend from the bend tangent lines. Properties: $TS = 400\text{ MPa}$, $Y = 260\text{ MPa}$, $E = 207\text{ GPa}$.

> [!question]- Part 1. Find the bend allowance $BA$ and required flat blank length $L_{\text{blank}}$ in mm.
> **Hint**
>
> Check $R_i / t < 2$ ($K_{ba} = 0.33$), then compute $BA = 2\pi(A/360)(R_i + K_{ba} t)$ and $L_{\text{blank}} = L_1 + L_2 + BA$.
>
> **Work**
>
> $R_i/t < 2 \implies K_{ba} = 0.33$; $BA = 2\pi(60/360)[4.2 + 0.33(4.0)] = 5.78\text{ mm}$; $L_{\text{blank}} = 40 + 45 + 5.78 = 90.78\text{ mm}$
>
> **Answer:** $BA = 5.781$ mm; $L_blank = 90.78$ mm

> [!question]- Part 2. Find the V-bending force $F_b$ in kN ($K_{bf} = 1.33$).
> **Hint**
>
> $F_b = K_{bf} (TS \cdot w \cdot t^2) / D$
>
> **Work**
>
> $F_b = 1.33(400)(200)(4.0)^2 / 25 / 1000 = 68.10\text{ kN}$
>
> **Answer:** $F_b = 68.10$ kN

> [!question]- Part 3. Find the unloaded inner bend radius $R_f$ in mm due to springback.
> **Hint**
>
> Compute $u = R_i Y / (E t)$, then $R_i / R_f = 4 u^3 - 3 u + 1$.
>
> **Work**
>
> $u = (4.2)(260)/[(207,000)(4.0)] = 0.001319$; $R_i/R_f = 0.99604$; $R_f = 4.2/0.99604 = 4.217\text{ mm}$
>
> **Answer:** $R_f = 4.217$ mm

### SMP8

A cylindrical cup of inside diameter $D_p = 70\text{ mm}$ and height $h = 50\text{ mm}$ is deep drawn from annealed steel sheet of thickness $t = 2.0\text{ mm}$ ($Y = 150\text{ MPa}$, $TS = 380\text{ MPa}$) with die corner radius $R_d = 8.0\text{ mm}$.

> [!question]- Part 1. Find the starting blank diameter $D_b$ (mm) and Drawing Ratio $DR$.
> **Hint**
>
> $D_b = \sqrt{D_p^2 + 4 D_p h}$ and $DR = D_b / D_p$.
>
> **Work**
>
> $D_b = \sqrt{ 70^2 + 4(70)(50)} = 137.48\text{ mm}$; $DR = 137.48/70 = 1.964$
>
> **Answer:** $D_b = 137.48$ mm; $DR = 1.964$

> [!question]- Part 2. Find the maximum drawing force $F_{\max}$ in kN.
> **Hint**
>
> $F_{\max} = \pi D_p t (TS)(DR - 0.7)$
>
> **Work**
>
> $F_{\max} = \pi(70)(2.0)(380)(1.964 - 0.7) / 1000 = 211.25\text{ kN}$
>
> **Answer:** $F_max = 211.25$ kN

> [!question]- Part 3. Find the blank-holder force $F_h$ in kN.
> **Hint**
>
> $F_h = 0.015 Y \pi [D_b^2 - (D_p + 2.2 t + 2 R_d)^2]$
>
> **Work**
>
> $D_p + 2.2 t + 2 R_d = 90.40\text{ mm}$; $F_h = 0.015(150)(\pi)[137.48^2 - 90.40^2] / 1000 = 75.83\text{ kN}$
>
> **Answer:** $F_h = 75.83$ kN


## Terms

> [!question]- SMT1. Sheet vs. plate vs. foil thickness limits
> **Foil** is thinner than about $0.15\text{ mm}$ ($0.006\text{ in}$); **sheet** runs from roughly $0.4\text{ mm}$ ($\frac{1}{64}\text{ in}$) up to $6\text{ mm}$ ($\frac{1}{4}\text{ in}$); **plate** is thicker than $6\text{ mm}$ ($\frac{1}{4}\text{ in}$).

> [!question]- SMT2. Compound die vs. combination die vs. progressive die
> A **compound die** performs two or more cutting operations at one station in one stroke (best concentricity, e.g., washers). A **combination die** combines a cutting and a non-cutting (forming) operation at one station. A **progressive die** has multiple stations along a feeding strip aligned by pilots, producing one finished part per stroke at high volume.

> [!question]- SMT3. Blanking vs. piercing (punching)
> **Blanking** cuts a closed contour where the cut-out piece (the blank) is kept and the surrounding sheet is scrap. **Piercing** cuts a closed contour where the surrounding sheet with the hole is kept and the pushed-out slug is scrap.

> [!question]- SMT4. Parting vs. cutoff vs. slitting
> **Parting** separates a sheet into two or more pieces by removing a scrap bridge between them. **Cutoff** separates a part along a single open line with zero scrap between consecutive parts. **Slitting** makes long straight cuts with rotary circular blades to divide wide coil into narrower strips.

> [!question]- SMT5. Lancing vs. notching vs. shaving
> **Lancing** partially cuts a sheet and bends the tab out of plane without detaching it (such as cooling louvers). **Notching** removes material from the edge of a strip. **Shaving** is a secondary finishing cut with tight clearance (removing about $10\%$ of $t$) to smooth an already-sheared edge.

> [!question]- SMT6. Fine blanking
> A precision shearing process that uses a V-shaped impingement ring, a counter-pressure pad, and very tight die clearance ($\approx 1\%$ of $t$) to produce a fully burnished, square cut edge in a single press stroke.

> [!question]- SMT7. Die land and angular clearance
> The **die land** is the short straight vertical wall at the top of a die opening that maintains cut size during regrinding, followed below by **angular clearance** (a $0.25^\circ$ to $1.5^\circ$ draft taper per side) so cut slugs or blanks drop freely without jamming.

> [!question]- SMT8. Hemming vs. seaming vs. curling
> **Hemming** folds a sheet edge $180^\circ$ onto itself to stiffen it and hide sharp burrs. **Seaming** interlocks two folded edges to join ductwork or containers. **Curling** rolls a sheet edge into a hollow rounded bead.

> [!question]- SMT9. Ironing vs. embossing vs. coining
> **Ironing** pulls a drawn cup through a tight clearance ($c < t$) to thin and equalize the wall while lengthening the cup. **Embossing** creates shallow raised ribs or lettering at nearly constant thickness. **Coining** squeezes metal in a closed die to produce sharp surface relief with intentional local thickness variation.

> [!question]- SMT10. Stretcher strains (Luders bands) and how they are prevented
> Worm-like surface markings on formed low-carbon steel caused by sharp yield-point elongation; prevented by giving the annealed sheet a light cold **temper pass (skin pass)** of $0.5\%$ to $1.5\%$ thickness reduction before forming.


## Theory check

> [!question]- SMC1. Why is a stated Factor of Safety ($FS$) excluded when calculating punching force?
> Punching intentionally fractures the sheet through its full shear area, so the metal resists at its actual ultimate shear strength $\tau_{\text{ult}}$ rather than an allowable working stress. Dividing by $FS$ underpredicts press force; multiplying by $FS$ applies only to sizing the punch shank structurally.

> [!question]- SMC2. What happens to the sheared edge and punch force when die clearance $c$ is too small versus too large?
> When $c$ is **too small**, cracks from punch and die miss each other, causing secondary shear (double burnish) and higher punch force. When $c$ is **too large**, the metal bends into the gap, creating heavy rollover and large sharp burrs.

> [!question]- SMC3. If plate thickness $t$ doubles while hole diameter $d$ and $\tau_{\text{ult}}$ stay constant, how do punching force and punching energy change?
> Punching force ($F = \tau_{\text{ult}} \pi d t$) scales linearly with $t$, so it **doubles** ($2\times$). Punching energy ($E = \frac{1}{2}\tau_{\text{ult}} \pi d t^2$) scales with $t^2$, so it **quadruples** ($4\times$).

> [!question]- SMC4. How does grinding a bevel (shear angle) on a punch face affect peak punching force versus total work energy?
> A beveled punch shears gradually along the perimeter instead of all at once, significantly lowering **peak press force** $F_{\max}$, while **total shearing energy** stays nearly unchanged because the punch must travel a longer stroke.

> [!question]- SMC5. What increases springback in sheet bending, and what are three shop methods to compensate for it?
> Springback increases with higher yield-to-modulus ratio ($Y/E$, such as spring steel, stainless, or titanium) and larger bend-radius-to-thickness ratio ($R_i/t$). Shops compensate by **overbending**, **bottoming/coining** the bend radius, or **stretch bending**.

> [!question]- SMC6. What is the blank-holder force ($F_h$) trade-off in deep drawing, and how does deep-drawing clearance compare to shearing clearance?
> Too low an $F_h$ lets hoop compression buckle (wrinkle) the flange, whereas too high an $F_h$ adds flange friction and tears the cup wall. Deep drawing uses a wide clearance $c \approx 1.1 t$ ($110\%$ of $t$) to avoid pinching the wall, compared with $4.5\%$ to $7.5\%$ of $t$ in shearing.

> [!question]- SMC7. Distinguish the primary causes of flange wrinkling, wall tearing, and earing in deep drawing
> **Flange wrinkling** comes from hoop compression with insufficient $F_h$ or $t/D_b < 1\%$. **Wall tearing** comes from excessive axial wall tension ($DR > \text{LDR}$, excessive $F_h$, sharp $R_d/R_p$, or poor lubrication). **Earing** (wavy rim peaks) is caused by **planar anisotropy ($\Delta R$)** in rolled sheet.

> [!question]- SMC8. Contrast conventional spinning vs. shear spinning, and state the key material requirement for electromagnetic forming
> **Conventional spinning** forms axisymmetric parts over multiple passes while keeping wall thickness nearly constant ($t_f \approx t_0$); **shear spinning** intentionally thins the wall in one pass per the sine law ($t_f = t_0 \sin\alpha$). **Electromagnetic forming** relies on Lorentz forces from induced eddy currents, so the workpiece must have **high electrical conductivity** (such as aluminum or copper).
