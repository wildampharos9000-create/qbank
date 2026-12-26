---
type: drill-set
generated: drill_to_md
drill: mfg-bulk-deformation-and-metal-forming
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Bulk Deformation and Metal Forming"
companion: "[[Bulk Deformation and Metal Forming - Reviewer]]"
tags:
  - drill
---
# Bulk Deformation and Metal Forming - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Bulk Deformation and Metal Forming - Reviewer]].

## Formulas from memory

> [!question]- BD1F1. Approximate recrystallization temperature $T_R$ in terms of absolute melting temperature $T_m$, and the three homologous working bands
> $$T_R \approx 0.4\,T_m$$ (range $0.3\,T_m$ for pure metals to $0.4\text{--}0.5\,T_m$ for alloys, with $T_m$ in K or $^\circ\text{R}$). Cold working: $T < 0.3\,T_m$; warm working: $0.3\,T_m \le T < 0.5\,T_m$; hot working: $T > 0.5\,T_m$ (above $T_R$).

> [!question]- BD1F2. Hollomon instantaneous flow stress $Y_f$ and average flow stress $\bar{Y}_f$ in cold working
> $$Y_f = K\epsilon^n, \qquad \bar{Y}_f = \frac{K\epsilon^n}{1 + n} = \frac{Y_f}{1 + n}$$ with $Y_f, \bar{Y}_f, K$ in MPa (or psi) and dimensionless strain-hardening exponent $n$.

> [!question]- BD1F3. Hot-working flow stress as a function of strain rate $\dot{\epsilon}$
> $$Y_f = C\dot{\epsilon}^m$$ where $C$ is the strength constant ($\text{MPa}\cdot\text{s}^m$), $\dot{\epsilon}$ is strain rate ($\text{s}^{-1}$), and $m$ is the strain-rate sensitivity exponent.

> [!question]- BD1F4. Ideal plastic deformation work per unit volume $u$
> $$u = \bar{Y}_f \epsilon$$ in $\text{MJ/m}^3$ when $\bar{Y}_f$ is in MPa (since $1\text{ MPa} = 1\text{ MJ/m}^3$).

> [!question]- BD1F5. Flat rolling draft $d$, maximum possible draft $d_{\max}$, and projected contact length $L$
> $$d = t_0 - t_f, \qquad d_{\max} = \mu^2 R, \qquad L \approx \sqrt{R\,d} = \sqrt{R(t_0 - t_f)}$$ where $R = D/2$ is roll radius and $\mu$ is the roll-strip friction coefficient.

> [!question]- BD1F6. Flat rolling volume-constancy speed relation (no spread) and forward slip $s$
> $$t_0 v_0 = t_f v_f, \qquad s = \frac{v_f - v_r}{v_r}$$ where $v_0$ is entry speed, $v_f$ is exit speed, and $v_r$ is roll surface speed.

> [!question]- BD1F7. Flat rolling force $F$, torque per roll $T$, and total rolling power $P$ (SI and US customary)
> $$F = \bar{Y}_f w L, \qquad T = 0.5\,F\,L, \qquad P = 2\pi N F L$$ In SI: $P$ in W for $N$ in rev/s ($N_{\text{rpm}}/60$), $F$ in N, $L$ in m. In US customary: $\text{hp} = 2\pi N F L / 33{,}000$ for $N$ in rpm, $F$ in lbf, $L$ in ft.

> [!question]- BD1F8. Open-die cylindrical upsetting force $F$ and forging shape factor $K_f$
> $$F = K_f Y_f A, \qquad K_f = 1 + \frac{0.4\,\mu\,D}{h}$$ using instantaneous flow stress $Y_f = K\epsilon^n$ at final height $h_f$ and current area $A = V/h$.

> [!question]- BD1F9. Extrusion ratio $r_x$ and the Philippine board hot-extrusion pressure and force equations (using extrusion constant $K_e$)
> $$r_x = \frac{A_0}{A_f} = \left(\frac{D_0}{D_f}\right)^2, \qquad p = K_e \ln r_x, \qquad F = p A_0$$ where $A_0$ is the billet cross-sectional area and $K_e$ is in MPa or psi.

> [!question]- BD1F10. Groover's Johnson extrusion strain $\epsilon_x$, indirect extrusion pressure, and direct extrusion breakthrough pressure
> $$\epsilon_x = a + b\ln r_x, \qquad p_{\text{indirect}} = \bar{Y}_f \epsilon_x, \qquad p_{\text{direct}} = \bar{Y}_f\left(\epsilon_x + \frac{2L}{D_0}\right)$$ with $F = p A_0$ and remaining billet length $L$.

> [!question]- BD1F11. Wire drawing area reduction $r$, true strain $\epsilon$, and ideal frictionless perfectly plastic maximum reduction $r_{\max}$
> $$r = \frac{A_0 - A_f}{A_0} = 1 - \left(\frac{D_f}{D_0}\right)^2, \qquad \epsilon = \ln\left(\frac{A_0}{A_f}\right) = \ln\left(\frac{1}{1 - r}\right)$$ Ideal limit: $\epsilon_{\max} = 1 \implies r_{\max} = 1 - e^{-1} = 0.632 = 63.2\%$.

> [!question]- BD1F12. Schey's wire-drawing stress $\sigma_d$, redundant work factor $\phi$, die contact length $L_c$, drawing force $F$, and power $P$
> $$\sigma_d = \bar{Y}_f\left(1 + \frac{\mu}{\tan\alpha}\right)\phi\,\ln\left(\frac{A_0}{A_f}\right), \qquad \phi = \max\left(1,\; 0.88 + 0.12\frac{D}{L_c}\right)$$ with $D = (D_0 + D_f)/2$, $L_c = (D_0 - D_f)/(2\sin\alpha)$ ($\alpha$ = die half-angle), $F = \sigma_d A_f$, and $P = F v_f$.


## Problems with fresh numbers

### BD1P1

A cylindrical metal specimen of initial height $h_0 = 90$ mm is compressed cold in frictionless dies to $h_f = 52$ mm. Its Hollomon parameters are $K = 1275$ MPa and $n = 0.54$.

> [!question]- Part 1. Find the true strain magnitude $\epsilon$ and the percent height reduction ($\%\text{CW}$).
> **Hint**
>
> $\epsilon = \ln(h_0/h_f)$ and $\%\text{CW} = \frac{h_0 - h_f}{h_0} \times 100$
>
> **Work**
>
> $\epsilon = \ln(90/52) = 0.5486$; $\%\text{CW} = \frac{90 - 52}{90} \times 100 = 42.22\%$
>
> **Answer:** $eps = 0.5486$; $%CW = 42.22$ %

> [!question]- Part 2. Find the instantaneous flow stress $Y_f$ at $h_f$ and the average flow stress $\bar{Y}_f$ over the stroke, both in MPa.
> **Hint**
>
> $Y_f = K\epsilon^n$ and $\bar{Y}_f = Y_f / (1 + n)$
>
> **Work**
>
> $Y_f = (1275)(0.5486)^{0.54} = 921.92\text{ MPa}$; $\bar{Y}_f = 921.92 / (1 + 0.54) = 598.65\text{ MPa}$
>
> **Answer:** $Yf = 921.9$ MPa; $Yf_bar = 598.7$ MPa

> [!question]- Part 3. Find the ideal plastic work per unit volume $u$ in $\text{MJ/m}^3$.
> **Hint**
>
> $u = \bar{Y}_f \epsilon$ (with $\bar{Y}_f$ in MPa)
>
> **Work**
>
> $u = (598.65\text{ MPa})(0.5486) = 328.40\text{ MJ/m}^3$
>
> **Answer:** $u = 328.40$ MJ/m^3

### BD1P2

A 300 mm wide metal strip ($K = 450$ MPa, $n = 0.20$) is cold rolled in one pass from $t_0 = 28$ mm to $t_f = 23.0$ mm on a mill with roll diameter $D = 600$ mm turning at $N = 20$ rpm. The roll-strip friction coefficient is $\mu = 0.18$.

> [!question]- Part 1. Find the maximum possible draft $d_{\max}$ and the projected contact length $L$, both in mm.
> **Hint**
>
> Use radius $R = D/2$: $d_{\max} = \mu^2 R$ and $L = \sqrt{R d}$.
>
> **Work**
>
> $R = 600/2 = 300\text{ mm}$, $d = 28 - 23.0 = 5.0\text{ mm}$; $d_{\max} = (0.18)^2(300) = 9.72\text{ mm}$ ($\ge d$); $L = \sqrt{(300)(5.0)} = 38.73\text{ mm}$
>
> **Answer:** $d_max = 9.720$ mm; $L = 38.73$ mm

> [!question]- Part 2. Find the average flow stress $\bar{Y}_f$ (MPa) and the roll force $F$ (kN).
> **Hint**
>
> $\epsilon = \ln(t_0/t_f)$, $\bar{Y}_f = K\epsilon^n/(1+n)$, and $F = \bar{Y}_f w L$.
>
> **Work**
>
> $\epsilon = \ln(28/23.0) = 0.1967$, $\bar{Y}_f = (450)(0.1967)^{0.20}/(1+0.20) = 270.89\text{ MPa}$; $F = (270.89)(300)(38.73)/1000 = 3,147.5\text{ kN}$
>
> **Answer:** $Yf_bar = 270.9$ MPa; $F = 3,147.5$ kN

> [!question]- Part 3. Find the torque per roll $T$ ($\text{kN}\cdot\text{m}$) and total rolling power $P$ (kW) for both driven rolls.
> **Hint**
>
> $T = 0.5 F L$ (with $L$ in m) and $P = 2\pi(N/60) F L$ (already includes both rolls).
>
> **Work**
>
> $T = 0.5(3,147.5\text{ kN})(38.73/1000\text{ m}) = 60.95\text{ kN}\cdot\text{m}$; $P = 2\pi(20/60)(3,147.5)(38.73/1000) = 255.3\text{ kW}$
>
> **Answer:** $T = 60.95$ kN*m; $P = 255.3$ kW

### BD1P3

A cylindrical billet of initial diameter $D_0 = 70$ mm and height $h_0 = 60$ mm is cold upset in open dies to a final height $h_f = 33$ mm. The metal has $K = 530$ MPa and $n = 0.26$, with die-workpiece friction $\mu = 0.15$.

> [!question]- Part 1. Assuming constant volume and neglecting barreling curvature, find the final diameter $D_f$ (mm) and the forging shape factor $K_f$ at $h_f$.
> **Hint**
>
> $A_f = V/h_f = \frac{\pi}{4}D_0^2(h_0/h_f)$, $D_f = \sqrt{4A_f/\pi}$, and $K_f = 1 + 0.4\mu D_f/h_f$.
>
> **Work**
>
> $V = \frac{\pi}{4}(70)^2(60) = 230,907.1\text{ mm}^3$, $A_f = 6,997.2\text{ mm}^2$, $D_f = 94.39\text{ mm}$; $K_f = 1 + 0.4(0.15)(94.39)/33 = 1.172$
>
> **Answer:** $Df = 94.39$ mm; $Kf = 1.172$

> [!question]- Part 2. Find the instantaneous flow stress $Y_f$ (MPa) and the peak forging force $F$ (kN) at the end of the stroke.
> **Hint**
>
> Peak open-die forging uses instantaneous $Y_f = K[\ln(h_0/h_f)]^n$ and $F = K_f Y_f A_f$.
>
> **Work**
>
> $\epsilon = \ln(60/33) = 0.5978$, $Y_f = (530)(0.5978)^{0.26} = 463.65\text{ MPa}$; $F = (1.172)(463.65)(6,997.2)/1000 = 3,801.0\text{ kN}$
>
> **Answer:** $Yf = 463.6$ MPa; $F = 3,801.0$ kN

### BD1P4

A round metal billet of diameter $D_0 = 120$ mm is hot extruded to a round bar of diameter $D_f = 45$ mm. At the working temperature, the empirical extrusion constant is $K_e = 240$ MPa.

> [!question]- Part 1. Find the extrusion ratio $r_x$ and the extrusion pressure $p$ (MPa).
> **Hint**
>
> $r_x = (D_0/D_f)^2$ and $p = K_e \ln r_x$.
>
> **Work**
>
> $r_x = (120/45)^2 = 7.111$; $p = (240)\ln(7.111) = 470.80\text{ MPa}$
>
> **Answer:** $rx = 7.111$; $p = 470.8$ MPa

> [!question]- Part 2. Find the required ram force $F$ in MN.
> **Hint**
>
> Extrusion ram force acts on the initial billet area $A_0 = \frac{\pi}{4}D_0^2$: $F = p A_0$.
>
> **Work**
>
> $A_0 = \frac{\pi}{4}(120)^2 = 11,309.7\text{ mm}^2$; $F = (470.80\text{ N/mm}^2)(11,309.7\text{ mm}^2) / 10^6 = 5.325\text{ MN}$
>
> **Answer:** $F = 5.325$ MN

### BD1P5

A cold cylindrical billet ($K = 315$ MPa, $n = 0.20$) of diameter $D_0 = 90$ mm and length $L = 150$ mm is extruded to $D_f = 35$ mm. Use Groover's Johnson extrusion strain constants $a = 0.8$ and $b = 1.4$.

> [!question]- Part 1. Find the average flow stress $\bar{Y}_f$ (MPa) and the Johnson extrusion strain $\epsilon_x$.
> **Hint**
>
> $r_x = (D_0/D_f)^2$, $\epsilon = \ln r_x$, $\bar{Y}_f = K\epsilon^n/(1+n)$, and $\epsilon_x = a + b\ln r_x$.
>
> **Work**
>
> $r_x = (90/35)^2 = 6.61$, $\epsilon = 1.8889$, $\bar{Y}_f = (315)(1.8889)^{0.20}/(1+0.20) = 298.11\text{ MPa}$; $\epsilon_x = 0.8 + 1.4(1.8889) = 3.444$
>
> **Answer:** $Yf_bar = 298.1$ MPa; $eps_x = 3.444$

> [!question]- Part 2. Find the breakthrough ram force for direct extrusion $F_{\text{dir}}$ and indirect extrusion $F_{\text{ind}}$, both in MN.
> **Hint**
>
> $p_{\text{dir}} = \bar{Y}_f(\epsilon_x + 2L/D_0)$, $p_{\text{ind}} = \bar{Y}_f\epsilon_x$, and $F = p A_0$.
>
> **Work**
>
> $A_0 = 6,361.7\text{ mm}^2$; $p_{\text{dir}} = 2,020.5\text{ MPa} \implies F_{\text{dir}} = 12.854\text{ MN}$; $p_{\text{ind}} = 1,026.8\text{ MPa} \implies F_{\text{ind}} = 6.532\text{ MN}$
>
> **Answer:** $F_dir = 12.854$ MN; $F_ind = 6.532$ MN

### BD1P6

Annealed wire ($K = 550$ MPa, $n = 0.30$) is drawn from $D_0 = 4.0$ mm to $D_f = 3.2$ mm through a conical die with half-angle $\alpha = 10^\circ$ at exit speed $v_f = 3.0$ m/s. Take die friction $\mu = 0.08$.

> [!question]- Part 1. Find the percent area reduction $r$ (%) and the true strain $\epsilon$.
> **Hint**
>
> $r = [1 - (D_f/D_0)^2] \times 100\%$ and $\epsilon = \ln(A_0/A_f)$.
>
> **Work**
>
> $A_0 = 12.566\text{ mm}^2$, $A_f = 8.042\text{ mm}^2$; $r = 36.0\%$, $\epsilon = \ln(12.566/8.042) = 0.4463$
>
> **Answer:** $r = 36.00$ %; $eps = 0.4463$

> [!question]- Part 2. Using Schey's equation, find the redundant work factor $\phi$ and the drawing stress $\sigma_d$ (MPa).
> **Hint**
>
> $D = (D_0+D_f)/2$, $L_c = (D_0-D_f)/(2\sin\alpha)$, $\phi = \max(1, 0.88 + 0.12 D/L_c)$, and $\sigma_d = \bar{Y}_f(1 + \mu/\tan\alpha)\phi\epsilon$.
>
> **Work**
>
> $\bar{Y}_f = 332.13\text{ MPa}$, $D = 3.60\text{ mm}$, $L_c = 2.304\text{ mm}$, $\phi = 1.0675$; $\sigma_d = 230.03\text{ MPa}$ ($< Y_f = 431.8\text{ MPa}$, safe)
>
> **Answer:** $phi = 1.068$; $sigma_d = 230.0$ MPa

> [!question]- Part 3. Find the drawing force $F$ (kN) and drawing power $P$ (kW).
> **Hint**
>
> Drawing force acts on the exit area $A_f$: $F = \sigma_d A_f$ and $P = F v_f$.
>
> **Work**
>
> $F = (230.03\text{ N/mm}^2)(8.042\text{ mm}^2)/1000 = 1.85\text{ kN}$; $P = (1.85\text{ kN})(3.0\text{ m/s}) = 5.55\text{ kW}$
>
> **Answer:** $F = 1.850$ kN; $P = 5.550$ kW


## Terms

> [!question]- BD1T1. Bulk deformation
> Plastic metalworking applied to low surface-area-to-volume stock (billets, bars, slabs, blooms, rods) that produces large cross-sectional area or thickness changes via rolling, forging, extrusion, or drawing.

> [!question]- BD1T2. Sticking friction
> The high-pressure forming condition where Coulomb shear $\mu p$ reaches or exceeds the metal's shear flow strength $k$ ($Y_f/2$ Tresca or $Y_f/\sqrt{3}$ von Mises), causing the surface to adhere to the die and shear internally just beneath the interface at $\tau_f = k$.

> [!question]- BD1T3. Bloom, billet, and slab (primary rolled shapes)
> A bloom is a square section larger than $150 \times 150$ mm (for beams/rails); a billet is square from $40 \times 40$ mm to $150 \times 150$ mm (for bars/rods/forging stock); a slab is rectangular with width at least twice its thickness (rolled into plate $> 6$ mm or sheet/strip $\le 6$ mm).

> [!question]- BD1T4. Neutral point (no-slip point) in flat rolling
> The point along the roll-strip contact arc where strip velocity equals roll surface velocity $v_r$. Ahead of it ($v < v_r$), friction pulls the strip into the bite; past it ($v > v_r$), friction opposes exit.

> [!question]- BD1T5. Roll piercing (Mannesmann process)
> A specialty rolling process that forces a heated round billet between two skewed, barrel-shaped rolls rotating in the same direction, opening a central cavity smoothed over an internal mandrel to make seamless tubing.

> [!question]- BD1T6. Barreling in open-die forging
> Outward bulging at the mid-height of an upset cylinder caused by friction at the top and bottom die faces restricting outward radial flow at the ends (amplified in hot forging by die chilling).

> [!question]- BD1T7. Flash and trimming in impression-die forging
> Flash is excess metal squeezed into a thin gutter along the parting line to build cavity back-pressure; trimming is the subsequent shearing operation that cuts the flash away.

> [!question]- BD1T8. Heading (upset forging) and its buckling rule
> A forging operation (usually cold working) that gathers or upsets the unsupported end of a bar, rod, or wire to form bolt heads, rivets, or nails. Unsupported length must satisfy $L_0 \le 3 D_0$ to prevent buckling.

> [!question]- BD1T9. Drawing out (cogging), fullering, and edging
> Drawing out lengthens stock while reducing cross-sectional area via repeated blows along rotating stock; fullering uses convex dies to thin a localized section and push metal outward; edging uses concave dies to gather metal into a thicker region.

> [!question]- BD1T10. Centerburst, piping, and hot shortness (extrusion defects)
> Centerburst (chevron cracking) is internal arrowhead cracking from centerline hydrostatic tension; piping (tailpipe) draws surface oxides inward near the end of direct extrusion; hot shortness is transverse surface cracking from excessive ram speed and frictional heating.


## Theory check

> [!question]- BD1C1. Why is rolling pure lead ($T_m = 327\ ^\circ\text{C}$) at room temperature ($25\ ^\circ\text{C}$) classified as hot working, whereas forming tungsten at $1000\ ^\circ\text{C}$ is cold working?
> Always evaluate $T_R \approx 0.4\,T_m$ on the absolute scale: for lead, $T_m = 600$ K gives $T_R \approx 240$ K ($-33\ ^\circ\text{C}$), so $25\ ^\circ\text{C}$ ($298$ K) is above $T_R$ and dynamically recrystallizes. For tungsten ($T_m = 3695$ K, $T_R \approx 1200\ ^\circ\text{C}$), $1000\ ^\circ\text{C}$ is still below $T_R$.

> [!question]- BD1C2. When should you use average flow stress $\bar{Y}_f$ versus instantaneous flow stress $Y_f$ in bulk deformation calculations?
> Use $\bar{Y}_f = K\epsilon^n/(1+n)$ for continuous deformation zones spanning strains from $0$ to $\epsilon$ (flat rolling, extrusion, wire drawing). Use instantaneous $Y_f = K\epsilon^n$ for peak open-die forging force at the end of the stroke, where the entire workpiece reaches final strain simultaneously.

> [!question]- BD1C3. How does the role of friction in flat rolling differ from its role in forging, extrusion, and wire drawing?
> In forging, extrusion, and drawing, lower friction is always desirable. In flat rolling, entry friction is required to pinch and pull the strip into the roll gap ($\mu \ge \tan\alpha$, $d_{\max} = \mu^2 R$); without enough friction, the rolls skid.

> [!question]- BD1C4. Why do 4-high and cluster (Sendzimir) rolling mills use small-diameter work rolls backed by large backup rolls?
> Small work-roll radius $R$ reduces contact length $L = \sqrt{R d}$ and roll force $F = \bar{Y}_f w L$, cutting roll flattening and drive power. The large backup rolls supply bending stiffness so the slender work rolls do not bow across wide thin sheet.

> [!question]- BD1C5. Why do rolled screw threads have higher fatigue and tensile strength than cut threads?
> Thread rolling is a chipless cold-forming process that strain-hardens the metal, keeps continuous contoured grain flow along the thread roots (instead of cutting across fibers), and leaves beneficial compressive residual stresses at the roots.

> [!question]- BD1C6. Why does impression-die forging deliberately allow flash to form, and what strict requirement replaces flash in flashless forging?
> Thin flash cools rapidly against the die lands and creates high friction, choking radial outflow and building hydrostatic back-pressure to fill intricate die cavities. Flashless forging traps the billet with no gutter, so starting billet volume must be controlled within roughly $\pm 1\%$ to avoid underfilling or die fracture.

> [!question]- BD1C7. Compare direct, indirect, and hydrostatic extrusion in terms of container friction and material capability.
> Direct extrusion slides the billet along the container wall, creating high breakthrough friction pressure ($+2L/D_0$ term). Indirect extrusion keeps the billet stationary to eliminate wall friction ($25\%$ to $30\%$ lower pressure) at the cost of a less rigid hollow ram. Hydrostatic extrusion surrounds the billet with pressurized fluid, eliminating wall friction and suppressing cracking in brittle materials.

> [!question]- BD1C8. Why is ideal frictionless wire drawing of a perfectly plastic metal limited to $63.2\%$ area reduction per pass, and why is drawing force computed on $A_f$ instead of $A_0$?
> Because the exiting wire is pulled in tension through area $A_f$ ($F = \sigma_d A_f$), drawing stress $\sigma_d$ cannot exceed the exit yield strength $Y$. Setting $\sigma_d = Y\ln(A_0/A_f) = Y$ gives $\ln(A_0/A_f) = 1$, so $r_{\max} = 1 - e^{-1} = 63.2\%$; any larger reduction necks and snaps the wire.
