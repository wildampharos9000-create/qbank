---
type: drill-set
generated: drill_to_md
drill: def-transverse-shear
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Mechanics of Deformable Bodies
semester: 3rd Year - 1st Semester
topic: "Transverse Shear"
companion: "[[Transverse Shear - Reviewer]]"
tags:
  - drill
---
# Transverse Shear - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Transverse Shear - Reviewer]].

## Formulas from memory

> [!question]- TSF1. General transverse shear stress formula in a beam
> $$\tau = \frac{VQ}{It}$$ where $V$ is internal shear force, $Q$ is first moment of area beyond the cut about the neutral axis, $I$ is whole-section moment of inertia, and $t$ is width at the cut.

> [!question]- TSF2. First moment of area $Q$ for a section cut
> $$Q = A'\bar{y}'$$ where $A'$ is the area lying on one side beyond the cut and $\bar{y}'$ is the distance from the whole-section neutral axis to the centroid of $A'$.

> [!question]- TSF3. Shear stress distribution at height $y$ from the neutral axis in a rectangular beam ($b \times h$)
> $$\tau = \frac{V}{2I}\left(\frac{h^2}{4} - y^2\right)$$ which is parabolic, zero at $y = \pm h/2$, and maximum at $y = 0$.

> [!question]- TSF4. Maximum shear stress in a rectangular cross-section ($b \times h$)
> $$\tau_{\max} = \frac{3V}{2bh} = \frac{3}{2}\tau_{\text{avg}}$$ occurring at the neutral axis.

> [!question]- TSF5. Maximum shear stress in a solid circular cross-section of diameter $d$
> $$\tau_{\max} = \frac{16V}{3\pi d^2} = \frac{4}{3}\tau_{\text{avg}}$$ occurring at the neutral axis.

> [!question]- TSF6. Maximum shear stress in a thin-walled circular tube and in a thick-walled tube ($r_o, r_i$)
> Thin-walled tube: $$\tau_{\max} \approx \frac{2V}{A}$$ Thick-walled tube: $$\tau_{\max} = \frac{4}{3}\frac{V}{A}\cdot\frac{r_o^2 + r_o r_i + r_i^2}{r_o^2 + r_i^2}$$

> [!question]- TSF7. Web-to-flange shear stress jump ratio at the junction of an I-section (flange width $B$, web thickness $b$)
> $$\frac{\tau_{\text{web}}}{\tau_{\text{flange}}} = \frac{B}{b}$$ since $V$, $Q$, and $I$ are identical on both sides of the junction and only width $t$ changes.

> [!question]- TSF8. Shear flow $q$ along a longitudinal joint or thin-walled section
> $$q = \tau t = \frac{VQ}{I}$$ with units of force per unit length (N/mm, kN/m, or lb/in.).

> [!question]- TSF9. Allowable fastener spacing $s$ in a built-up beam ($n$ fasteners per row, allowable load $F$ each)
> $$s \le \frac{nF}{q} = \frac{nFI}{VQ}$$ Always round the spacing down to a practical value.

> [!question]- TSF10. Fillet weld throat thickness and required leg size $a$ for a flange-web joint welded on both sides
> Each weld carries $q_{\text{weld}} = q/2$. Throat thickness is $t_e = 0.707a = q_{\text{weld}}/\tau_{\text{allow}}$, so $$a = \frac{q}{2(0.707)\tau_{\text{allow}}}$$

> [!question]- TSF11. Shear center distance $e$ from the web centerline for a uniform-thickness channel (centerline flange width $b$, web depth $h$)
> $$e = \frac{b^2 h^2 t}{4I} = \frac{3b^2}{h + 6b}$$ measured outside the section on the side of the web away from the flanges.

> [!question]- TSF12. Ratio $\sigma_{\max}/\tau_{\max}$ for a rectangular beam under uniform load, midspan point load, and cantilever end load
> Simply supported uniform load: $L/h$. Simply supported midspan point load: $2L/h$. Cantilever with end point load: $4L/h$.


## Problems with fresh numbers

### TSP1

A rectangular beam with width $b = 120$ mm and depth $h = 240$ mm carries a transverse shear force $V = 120$ kN.

> [!question]- Part 1. Find the maximum shear stress $\tau_{\max}$ at the neutral axis in MPa.
> **Hint**
>
> For a rectangle, $\tau_{\max} = 3V/(2bh)$.
>
> **Work**
>
> $\tau_{\max} = \frac{3(120000)}{2(120)(240)} = 6.25\text{ MPa}$
>
> **Answer:** $tau_max = 6.250$ MPa

> [!question]- Part 2. Find the shear stress $\tau$ at $y = 60.0$ mm above the neutral axis in MPa.
> **Hint**
>
> Use $Q = \frac{b}{2}(h^2/4 - y^2)$ and $\tau = VQ/(Ib)$.
>
> **Work**
>
> $I = \frac{(120)(240)^3}{12} = 138,240,000\text{ mm}^4$, $Q = \frac{120}{2}\left(\frac{240^2}{4} - 60.0^2\right) = 648,000\text{ mm}^3$, $\tau = \frac{(120000)(648,000)}{(138,240,000)(120)} = 4.69\text{ MPa}$
>
> **Answer:** $tau_y = 4.688$ MPa

### TSP2

Consider two circular members in transverse shear: (a) a solid round bar of diameter $d = 110$ mm carrying $V_1 = 70$ kN, and (b) a hollow tube of outside diameter $d_o = 80$ mm and wall thickness $t_w = 4$ mm carrying $V_2 = 20$ kN.

> [!question]- Part 1. Find the maximum shear stress in the solid round bar in MPa.
> **Hint**
>
> For a solid circle, $\tau_{\max} = 16V/(3\pi d^2) = 4V/(3A)$.
>
> **Work**
>
> $\tau_{\max} = \frac{16(70000)}{3\pi(110)^2} = 9.82\text{ MPa}$
>
> **Answer:** $tau_solid = 9.821$ MPa

> [!question]- Part 2. Find the exact maximum shear stress at the neutral axis of the hollow tube in MPa using $\tau = VQ/(It)$.
> **Hint**
>
> $d_i = d_o - 2t_w$, $I = \frac{\pi}{64}(d_o^4 - d_i^4)$, $Q = (d_o^3 - d_i^3)/12$, and $t = 2t_w$.
>
> **Work**
>
> $d_i = 72\text{ mm}$, $I = 691,452\text{ mm}^4$, $Q = 11,563\text{ mm}^3$, $t = 8\text{ mm}$, $\tau_{\max} = \frac{(20000)(11,563)}{(691,452)(8)} = 41.81\text{ MPa}$
>
> **Answer:** $tau_tube = 41.81$ MPa

### TSP3

A symmetric I-beam has overall depth $H = 400$ mm, flange width $B = 200$ mm, flange thickness $t_f = 15$ mm, and web thickness $b = 15$ mm. It carries a shear force $V = 375$ kN.

> [!question]- Part 1. Find the maximum shear stress at the neutral axis in MPa (using the exact moment of inertia $I$).
> **Hint**
>
> Compute $h = H - 2t_f$, $I = [BH^3 - (B - b)h^3]/12$, and $Q_{\text{NA}} = \frac{B}{8}(H^2 - h^2) + \frac{bh^2}{8}$.
>
> **Work**
>
> $h = 370\text{ mm}$, $I = 285,766,250\text{ mm}^4$, $Q_{\text{NA}} = 834,188\text{ mm}^3$, $\tau_{\max} = \frac{(375000)(834,188)}{(285,766,250)(15)} = 72.98\text{ MPa}$
>
> **Answer:** $tau_max = 72.98$ MPa

> [!question]- Part 2. Find the shear stress at the web-flange junction in the web and in the flange, in MPa.
> **Hint**
>
> Use $Q_j = \frac{B}{8}(H^2 - h^2)$, with $t = b$ for the web and $t = B$ for the flange.
>
> **Work**
>
> $Q_j = 577,500\text{ mm}^3$, $\tau_{\text{web}} = 50.52\text{ MPa}$, $\tau_{\text{flange}} = 3.79\text{ MPa}$
>
> **Answer:** $tau_web = 50.52$ MPa; $tau_flange = 3.789$ MPa

### TSP4

A T-section beam has a top flange of width $b_f = 200$ mm and thickness $t_f = 20$ mm on top of a web of width $b_w = 20$ mm and height $h_w = 180$ mm. It carries a shear force $V = 60$ kN.

> [!question]- Part 1. Find the maximum shear stress at the neutral axis in MPa.
> **Hint**
>
> Locate $\bar{y}$ from the bottom, find $I$ about the neutral axis, and take $Q_{\text{NA}} = b_w \bar{y}(\bar{y}/2)$ from the web below the neutral axis.
>
> **Work**
>
> $\bar{y} = 142.63\text{ mm}$, $I = 28,800,702\text{ mm}^4$, $Q_{\text{NA}} = 203,438\text{ mm}^3$, $\tau_{\text{NA}} = \frac{(60000)(203,438)}{(28,800,702)(20)} = 21.19\text{ MPa}$
>
> **Answer:** $tau_NA = 21.19$ MPa

> [!question]- Part 2. Find the shear stress in the web just below the flange and in the flange just above the web, in MPa.
> **Hint**
>
> Use $Q_j = b_f t_f (y_f - \bar{y})$ with $t = b_w$ in the web and $t = b_f$ in the flange.
>
> **Work**
>
> $Q_j = 189,474\text{ mm}^3$, $\tau_{\text{web}} = 19.74\text{ MPa}$, $\tau_{\text{flange}} = 1.97\text{ MPa}$
>
> **Answer:** $tau_web = 19.74$ MPa; $tau_flange = 1.974$ MPa

### TSP5

A wooden I-beam is built from three boards: a web 2.0 in. thick and 10 in. deep, with top and bottom flanges each 7 in. wide and 1.0 in. thick, nailed to the web with one row of nails per flange. The shear force is $V = 1100$ lb, and each nail can carry $F = 200$ lb.

> [!question]- Part 1. Find the shear flow $q$ at the flange-web interface in lb/in.
> **Hint**
>
> Compute $I$ of the assembled I-section and $Q_f$ of one flange alone, then $q = VQ_f/I$.
>
> **Work**
>
> $H = 12.0\text{ in.}$, $I = 591.33\text{ in.}^4$, $Q_f = 38.50\text{ in.}^3$, $q = \frac{(1100)(38.50)}{591.33} = 71.62\text{ lb/in.}$
>
> **Answer:** $q = 71.62$ lb/in.

> [!question]- Part 2. Find the maximum allowable nail spacing $s$ in inches and the shear stress if the flange were glued across its full width (in psi).
> **Hint**
>
> Use $s = F/q$ and $\tau_{\text{glue}} = q/b_f$.
>
> **Work**
>
> $s = \frac{200}{71.62} = 2.79\text{ in.}$, $\tau_{\text{glue}} = \frac{71.62}{7} = 10.23\text{ psi}$
>
> **Answer:** $s = 2.793$ in.; $tau_glue = 10.23$ psi

### TSP6

A welded plate girder has two flanges 180 mm wide by 20 mm thick and a web 10 mm thick by 500 mm deep. Each flange is joined to the web by two continuous fillet welds (one on each side of the web). The shear force is $V = 250$ kN and the allowable shear stress on the weld throat is 100 MPa.

> [!question]- Part 1. Find the total shear flow $q$ at the flange-web joint in N/mm.
> **Hint**
>
> Find $I$ of the assembled girder and $Q_f$ of one flange, then $q = VQ_f/I$.
>
> **Work**
>
> $H = 540\text{ mm}$, $I = 591,126,667\text{ mm}^4$, $Q_f = 936,000\text{ mm}^3$, $q = \frac{(250000)(936,000)}{591,126,667} = 395.85\text{ N/mm}$
>
> **Answer:** $q = 395.85$ N/mm

> [!question]- Part 2. Find the required fillet weld leg size $a$ in mm (taking throat $= 0.707a$).
> **Hint**
>
> Each of the two welds carries $q/2$, so throat $= (q/2)/\tau_{\text{allow}}$ and $a = \text{throat}/0.707$.
>
> **Work**
>
> $q_{\text{weld}} = 197.93\text{ N/mm}$, $\text{throat} = \frac{197.93}{100} = 1.979\text{ mm}$, $a = \frac{1.979}{0.707} = 2.80\text{ mm}$
>
> **Answer:** $a = 2.800$ mm

### TSP7

A thin-walled channel has uniform wall thickness $t = 6$ mm, centerline flange width $b = 80$ mm, and centerline web depth $h = 120$ mm. It carries a vertical shear force $V = 10$ kN through its shear center.

> [!question]- Part 1. Find the shear flow at the flange-web corner $q_{\text{corner}}$ and at the neutral axis of the web $q_{\text{NA}}$, in N/mm.
> **Hint**
>
> Use $I = th^3/12 + 2bt(h/2)^2$, $q_{\text{corner}} = Vbth/(2I)$, and $Q_{\text{NA}} = bt(h/2) + t(h/2)^2/2$.
>
> **Work**
>
> $I = 4,320,000\text{ mm}^4$, $q_{\text{corner}} = 66.67\text{ N/mm}$, $Q_{\text{NA}} = 39,600\text{ mm}^3$, $q_{\text{NA}} = 91.67\text{ N/mm}$
>
> **Answer:** $q_corner = 66.67$ N/mm; $q_NA = 91.67$ N/mm

> [!question]- Part 2. Find the distance $e$ of the shear center from the web centerline in mm.
> **Hint**
>
> For a uniform-thickness channel, $e = 3b^2/(h + 6b)$.
>
> **Work**
>
> $e = \frac{3(80)^2}{120 + 6(80)} = 32.00\text{ mm}$
>
> **Answer:** $e = 32.00$ mm

### TSP8

A simply supported rectangular timber beam of width $b = 100$ mm and depth $h = 240$ mm spans $L = 3.00$ m under a uniform load $w$. The allowable bending stress is $\sigma_{\text{allow}} = 10$ MPa and the allowable shear stress parallel to the grain is $\tau_{\text{allow}} = 0.9$ MPa.

> [!question]- Part 1. Find the allowable uniform load from bending ($w_{\text{bend}}$) and from shear ($w_{\text{shear}}$), both in kN/m.
> **Hint**
>
> With $Z = bh^2/6$, $w_{\text{bend}} = 8\sigma_{\text{allow}}Z/L^2$. With $V_{\text{allow}} = \frac{2}{3}\tau_{\text{allow}}bh$, $w_{\text{shear}} = 2V_{\text{allow}}/L$. (1 N/mm = 1 kN/m.)
>
> **Work**
>
> $Z = 960,000\text{ mm}^3$, $w_{\text{bend}} = 8.53\text{ kN/m}$; $V_{\text{allow}} = 14,400\text{ N}$, $w_{\text{shear}} = 9.60\text{ kN/m}$
>
> **Answer:** $w_bend = 8.533$ kN/m; $w_shear = 9.600$ kN/m

> [!question]- Part 2. State the governing maximum uniform load $w_{\max}$ in kN/m.
> **Hint**
>
> The smaller of the two limits controls.
>
> **Work**
>
> $w_{\max} = \min(8.53, 9.60) = 8.53\text{ kN/m}$
>
> **Answer:** $w_max = 8.533$ kN/m


## Terms

> [!question]- TST1. Transverse shear stress
> Shear stress acting on a beam cross-section (and equally on horizontal longitudinal planes) to resist the internal transverse shear force $V$.

> [!question]- TST2. Complementary shear stress
> The equal-magnitude shear stresses acting on perpendicular faces of a stress element ($\tau_{xy} = \tau_{yx}$), which makes horizontal shear stress in a beam equal to vertical shear stress at the same point.

> [!question]- TST3. First moment of area ($Q$)
> The product $A'\bar{y}'$ of the cross-sectional area lying beyond the cut plane and the distance from the whole-section neutral axis to that area's centroid.

> [!question]- TST4. Shear flow ($q$)
> The longitudinal shear force transmitted per unit length of a beam across a cut or joint, equal to $q = \tau t = VQ/I$ (units: N/mm or lb/in.).

> [!question]- TST5. Built-up member
> A beam assembled from separate boards, plates, or rolled shapes joined by nails, bolts, rivets, glue, or welds so they act together against longitudinal sliding.

> [!question]- TST6. Fastener pitch (spacing $s$)
> The center-to-center distance along the length of a built-up beam between consecutive rows of nails, bolts, or rivets resisting shear flow.

> [!question]- TST7. Thin-walled open section
> A cross-section (such as a channel, angle, tee, or Z-section) whose wall thickness is small compared with its other dimensions and whose centerline does not form a closed loop.

> [!question]- TST8. Shear center ($S$)
> The point in or near a beam cross-section through which a transverse load must pass so that the beam bends without twisting.

> [!question]- TST9. Web-flange junction jump
> The abrupt change in shear stress where section width $t$ steps from flange width $B$ to web thickness $b$ at the same $Q$, scaling $\tau$ by the ratio $B/b$.

> [!question]- TST10. Pure shear at the neutral axis
> The stress state at the neutral axis of a beam under bending and shear, where bending stress $\sigma = 0$ and shear stress $\tau$ is maximum, producing principal stresses $\pm\tau$ at $45^\circ$.


## Theory check

> [!question]- TSC1. Why is the transverse shear stress always zero at the top and bottom surfaces of a beam?
> No area lies beyond the top or bottom edge so $Q = 0$, and the top and bottom faces are free surfaces that cannot carry horizontal shear stress (so complementary vertical shear is also zero).

> [!question]- TSC2. A rectangular beam and a solid circular beam have the same cross-sectional area $A$ and carry the same shear force $V$. Which has the higher $\tau_{\max}$, and by what ratio?
> The rectangle has the higher maximum shear stress: $1.5V/A$ versus $(4/3)V/A$ for the circle, a ratio of $1.5 / (4/3) = 9/8 = 1.125$.

> [!question]- TSC3. In a rectangular beam of depth $h$, what fraction of $\tau_{\max}$ acts at $y = h/4$ (halfway from the neutral axis to the top edge)?
> Three-fourths ($3/4$, or 75%) of $\tau_{\max}$, not one-half, because the distribution is parabolic: $1 - (y/(h/2))^2 = 1 - (1/2)^2 = 3/4$.

> [!question]- TSC4. In an I-beam, which part carries most of the transverse shear force and which part carries most of the bending moment?
> The web carries about 90% to 98% of the transverse shear force (making $\tau_{\max} \approx V/A_{\text{web}}$ a good shortcut), while the flanges carry most of the bending moment.

> [!question]- TSC5. For a built-up beam with a flange nailed to a web, which area enters $Q$ when computing the nail spacing, and how does spacing vary along a uniformly loaded simple beam?
> Only the attached flange area beyond the nailed interface enters $Q$ (not the entire upper half). Under a uniform load, $V$ drops linearly from the supports to zero at midspan, so spacing is tightest at the supports and can widen toward midspan.

> [!question]- TSC6. Where does the shear center lie for (a) a doubly symmetric section, (b) a channel, and (c) an angle or T-section?
> (a) At the centroid; (b) on the axis of symmetry outside the section, on the side of the web away from the flanges; (c) at the intersection point of the centerlines of the two legs.

> [!question]- TSC7. What happens if a vertical load is applied through the centroid of a thin-walled channel section?
> The channel both bends and twists, because the centroid is not the shear center; the load is equivalent to the same load through $S$ plus a torque equal to $V$ times the distance from $S$ to the centroid.

> [!question]- TSC8. Why does horizontal shear often govern the design of short timber beams even though bending governs most long steel beams?
> For a rectangular beam, $\sigma_{\max}/\tau_{\max}$ scales with $L/h$, so short beams have high shear relative to bending, and timber's allowable shear parallel to the grain is a very small fraction of its allowable bending stress.

> [!question]- TSC9. Name two situations where the shear formula $\tau = VQ/(It)$ becomes unreliable.
> Wide, shallow sections (where shear stress is not uniform across the width) and outstanding flange tips or re-entrant corners (where flow is horizontal or stress concentrations dominate).
