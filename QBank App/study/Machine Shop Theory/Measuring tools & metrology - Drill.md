---
type: drill-set
generated: drill_to_md
drill: mshop-measuring-tools-and-metrology
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Measuring tools & metrology"
companion: "[[Measuring tools & metrology - Reviewer]]"
tags:
  - drill
---
# Measuring tools & metrology - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Measuring tools & metrology - Reviewer]].

## Formulas from memory

> [!question]- MT1F1. Abbe alignment error $e_{\text{Abbe}}$ for a caliper jaw offset $d$ and tilt angle $\theta$ (in radians)
> $$e_{\text{Abbe}} = d\tan\theta \approx d\,\theta$$ with $d$ in mm (or in.) and $\theta$ in radians. Micrometers have $d = 0$, eliminating first-order Abbe error.

> [!question]- MT1F2. Cosine error for a tilted caliper/micrometer ($L_m$) and for an inclined plunger dial indicator ($\Delta y_m$)
> $$L_m = \frac{L}{\cos\phi} \quad \text{(reads high)}, \qquad \Delta y_m = \Delta y\cos\phi \quad \text{(reads low)}$$ where $\phi$ is the angular misalignment from the true measuring axis.

> [!question]- MT1F3. Actual workpiece length $L_p(T)$ and apparent reading $L_{\text{app}}$ measured with a gauge of CTE $\alpha_g$ relative to ISO 1 reference temperature $T_{\text{ref}}$
> $$L_p(T) = L_0\left[1 + \alpha_p(T - T_{\text{ref}})\right], \qquad L_{\text{app}} = L_0\left[1 + (\alpha_p - \alpha_g)(T - T_{\text{ref}})\right]$$ with $T_{\text{ref}} = 20\ {}^\circ\text{C}$ ($68\ {}^\circ\text{F}$) and $\alpha$ in $/{}^\circ\text{C}$.

> [!question]- MT1F4. General Vernier scale least count ($\text{LC}$) when $n$ Vernier divisions span $m$ main-scale divisions (and standard case $m = n - 1$)
> $$\text{LC} = \text{MSD} - \text{VSD} = \text{MSD}\left(\frac{n - m}{n}\right)$$ For standard $m = n - 1$: $\text{LC} = \frac{\text{MSD}}{n}$ (e.g., $1.0\text{ mm}/50 = 0.02\text{ mm}$; $0.025\text{ in.}/25 = 0.001\text{ in.}$).

> [!question]- MT1F5. True reading of a Vernier caliper or micrometer with observed scale readings and signed zero error $\text{ZE}$
> $$R_{\text{true}} = \text{MSR} + (\text{VSR} \times \text{LC}) - \text{ZE}$$ Subtract positive zero error ($+\text{ZE}$); subtracting a negative zero error ($-\text{ZE}$) adds its magnitude.

> [!question]- MT1F6. Micrometer least count ($\text{LC}_{\text{mic}}$) from screw pitch $p$ and thimble divisions $N_{\text{thimble}}$
> $$\text{LC}_{\text{mic}} = \frac{p}{N_{\text{thimble}} }$$ Standard metric: $0.50\text{ mm}/50 = 0.01\text{ mm}$. Standard imperial ($40\text{ TPI}$): $0.025\text{ in.}/25 = 0.001\text{ in.}$

> [!question]- MT1F7. Least count of a universal Vernier bevel protractor ($1^\circ$ main dial, $12$ Vernier divisions spanning $23^\circ$)
> $$\text{LC}_{\text{protractor}} = 2^\circ - \frac{23^\circ}{12} = \frac{1^\circ}{12} = 5'\text{ (arc-minutes)}$$

> [!question]- MT1F8. Sine bar gauge-block stack height $h$ and angular sensitivity error $\Delta\theta$ for roller center distance $L$
> $$h = L\sin\theta, \qquad \Delta\theta = \frac{\Delta h}{L\cos\theta}\text{ (rad)}$$ where $L$ is the hypotenuse and $\theta \le 45^\circ$.

> [!question]- MT1F9. Taper per foot ($\text{TPF}$) and half-taper angle ($\alpha/2$) for large diameter $D$, small diameter $d$, and length $L$
> $$\text{TPF} = \frac{D - d}{L}\times 12\text{ in./ft}, \qquad \tan\left(\frac{\alpha}{2}\right) = \frac{D - d}{2L}$$ with $D, d, L$ in inches for $\text{TPF}$.

> [!question]- MT1F10. Unilateral workshop limit plug gauge limits (GO and NOT-GO) for a hole $[H_{\min}, H_{\max}]$ with gauge tolerance $T_g$ and GO wear allowance $W$
> $$\text{GO}_{\min} = H_{\min} + W, \quad \text{GO}_{\max} = H_{\min} + W + T_g$$ $$\text{NOT-GO}_{\min} = H_{\max} - T_g, \quad \text{NOT-GO}_{\max} = H_{\max}$$ Typically $T_g = 0.10\,T_w$ and $W = 0.05\text{ to }0.10\,T_w$ (GO only).

> [!question]- MT1F11. Discrete arithmetic average roughness ($R_a$) and root-mean-square roughness ($R_q$) from $n$ deviations $y_i$ about the mean line
> $$R_a = \frac{1}{n}\sum_{i=1}^{n}|y_i|, \qquad R_q = \sqrt{\frac{1}{n}\sum_{i=1}^{n}y_i^2}$$ with $1\ \mu\text{m} = 39.37\ \mu\text{in.}$ ($1\ \mu\text{in.} = 0.0254\ \mu\text{m}$); for a sine wave, $R_q/R_a \approx 1.11$.

> [!question]- MT1F12. Optical flat flatness error $\Delta h$ from fringe curvature count $N$ and monochromatic wavelength $\lambda$
> $$\Delta h = N\left(\frac{\lambda}{2}\right)$$ For helium light, $\lambda = 0.5876\ \mu\text{m}$, giving $\lambda/2 = 0.2938\ \mu\text{m} \approx 11.6\ \mu\text{in.}$ per fringe.


## Problems with fresh numbers

### MT1P1

A non-ferrous metal part has a specified length of 25.000 mm at the ISO 1 reference temperature ($20\ {}^\circ\text{C}$). It is inspected with a steel gauge ($\alpha_{\text{steel}} = 10.8\ \mu\text{m}/(\text{m}\cdot{}^\circ\text{C})$) in a warm shop at 31 $^\circ\text{C}$. The part's linear thermal expansion coefficient is $\alpha_p = 19.0\ \mu\text{m}/(\text{m}\cdot{}^\circ\text{C})$.

> [!question]- Part 1. Find the actual physical length of the part at 31 $^\circ\text{C}$ in mm.
> **Hint**
>
> $L_p(T) = L_0[1 + \alpha_p(T - 20)]$
>
> **Work**
>
> $\Delta T = 31 - 20 = 11\ {}^\circ\text{C}$. $L_p = (25.000)[1 + (19.0\times 10^{-6})(11)] = 25.005\text{ mm}$.
>
> **Answer:** $L_p = 25.005$ mm

> [!question]- Part 2. Find the apparent length indicated by the steel gauge at 31 $^\circ\text{C}$ in mm, and the differential thermal error in $\mu\text{m}$.
> **Hint**
>
> $L_{\text{app}} = L_0[1 + (\alpha_p - \alpha_g)\Delta T]$; error $= (L_{\text{app}} - L_0)\times 1000$.
>
> **Work**
>
> $L_{\text{app}} = (25.000)[1 + (19.0 - 10.8)\times 10^{-6}(11)] = 25.002\text{ mm}$. Differential error $= (25.0023 - 25.000)\times 1000 = 2.26\ \mu\text{m}$.
>
> **Answer:** $L_app = 25.002$ mm; $Error = 2.255$ um

### MT1P2

A metric Vernier caliper has $1.0\text{ mm}$ main-scale divisions and 50 Vernier divisions spanning 49 mm. With the jaws closed, it exhibits a signed zero error of 0.02 mm. When measuring a steel shaft, the Vernier zero lies just past 38 mm and the 10th Vernier division aligns with a main-scale mark.

> [!question]- Part 1. Find the observed reading in mm.
> **Hint**
>
> $\text{LC} = 1.0/n$; $\text{Observed} = \text{MSR} + \text{VSR}\times\text{LC}$.
>
> **Work**
>
> $\text{LC} = 1.0/50 = 0.02\text{ mm}$. $\text{Observed} = 38 + (10)(0.02) = 38.20\text{ mm}$.
>
> **Answer:** $Observed = 38.20$ mm

> [!question]- Part 2. Find the true shaft diameter after zero-error correction in mm.
> **Hint**
>
> $D_{\text{true}} = \text{Observed} - \text{ZE}$ (keep the sign of $\text{ZE}$).
>
> **Work**
>
> $D_{\text{true}} = 38.20 - (0.02) = 38.18\text{ mm}$.
>
> **Answer:** $D_true = 38.18$ mm

### MT1P3

(a) A metric outside micrometer ($0.50\text{ mm}$ pitch, $50$ thimble divisions) has a signed zero error of -0.03 mm. Measuring a pin gives a sleeve reading of 18.5 mm with thimble division 26 on the datum line. (b) An imperial outside micrometer ($40\text{ TPI}$, $25$ thimble divisions, zero error $= 0$) shows 5 numbered tenths plus 0 additional $0.025\text{ in.}$ barrel marks, with thimble mark 17 on the datum line.

> [!question]- Part 1. Find the true pin diameter from the metric micrometer in mm.
> **Hint**
>
> $\text{LC} = 0.01\text{ mm}$; $D_{\text{true}} = \text{Sleeve} + (\text{Thimble}\times 0.01) - \text{ZE}$.
>
> **Work**
>
> $\text{Observed} = 18.5 + (26)(0.01) = 18.76\text{ mm}$. $D_{\text{true}} = 18.76 - (-0.03) = 18.79\text{ mm}$.
>
> **Answer:** $D_metric = 18.79$ mm

> [!question]- Part 2. Find the total reading from the imperial micrometer in inches.
> **Hint**
>
> Each numbered tenth is $0.100\text{ in.}$, each barrel subdivision is $0.025\text{ in.}$, and each thimble mark is $0.001\text{ in.}$
>
> **Work**
>
> $\text{Sleeve} = 5(0.100) + 0(0.025) = 0.500\text{ in.}$. $\text{Total} = 0.500 + 17(0.001) = 0.517\text{ in.}$
>
> **Answer:** $Reading_imp = 0.5170$ in.

### MT1P4

A 250 mm sine bar is set on a precision surface plate to inspect a workpiece taper angle of $\theta = 13.0^\circ$. A small gauge-block stack height error of $\Delta h = 4\ \mu\text{m}$ is present.

> [!question]- Part 1. Compute the required gauge-block stack height $h$ in mm.
> **Hint**
>
> $h = L\sin\theta$ ($L$ is the hypotenuse).
>
> **Work**
>
> $h = (250)\sin(13.0^\circ) = 56.238\text{ mm}$.
>
> **Answer:** $h = 56.238$ mm

> [!question]- Part 2. Compute the resulting angular error $\Delta\theta$ in arc-seconds.
> **Hint**
>
> $\Delta\theta = \Delta h / (L\cos\theta)$ in radians; multiply by $(180/\pi)\times 3600$ to get arc-seconds.
>
> **Work**
>
> $\Delta\theta = \frac{ 4\times 10^{-3}}{(250)\cos(13.0^\circ)} \times \frac{180}{\pi} \times 3600 = 3.39''$.
>
> **Answer:** $dtheta = 3.387$ arc-sec

### MT1P5

A tapered steel shaft is 6.5 in. long, with a large-end diameter $D = 2.000\text{ in.}$ and a small-end diameter $d = 1.125\text{ in.}$

> [!question]- Part 1. Calculate the taper per foot (TPF) in in./ft.
> **Hint**
>
> $\text{TPF} = \frac{D - d}{L}\times 12$
>
> **Work**
>
> $\text{TPF} = \frac{ 2.000 - 1.125 }{ 6.5 } \times 12 = 1.62\text{ in./ft}$.
>
> **Answer:** $TPF = 1.615$ in./ft

> [!question]- Part 2. Calculate the half-taper angle $\alpha/2$ in degrees.
> **Hint**
>
> $\tan(\alpha/2) = \frac{D - d}{2L}$
>
> **Work**
>
> $\frac{\alpha}{2} = \arctan\left(\frac{ 2.000 - 1.125 }{2(6.5)}\right) = 3.85^\circ$.
>
> **Answer:** $alpha/2 = 3.851$ deg

### MT1P6

Design unilateral workshop GO and NOT-GO plain plug gauges to inspect a hole specified as $30.000^{+0.040 }_{-0.000}\text{ mm}$. Use a gauge tolerance $T_g = 10\%$ of the workpiece tolerance and a GO wear allowance $W = 10\%$ of the workpiece tolerance.

> [!question]- Part 1. Find the minimum and maximum limits of the GO plug gauge in mm.
> **Hint**
>
> $\text{GO}_{\min} = H_{\min} + W$; $\text{GO}_{\max} = \text{GO}_{\min} + T_g$.
>
> **Work**
>
> $T_w = 0.040\text{ mm}$, $T_g = W = 0.004\text{ mm}$. $\text{GO}_{\min} = 30.000 + 0.004 = 30.004\text{ mm}$, $\text{GO}_{\max} = 30.004 + 0.004 = 30.008\text{ mm}$.
>
> **Answer:** $GO_min = 30.004$ mm; $GO_max = 30.008$ mm

> [!question]- Part 2. Find the minimum and maximum limits of the NOT-GO plug gauge in mm.
> **Hint**
>
> No wear allowance on NOT-GO: $\text{NOT-GO}_{\max} = H_{\max}$ and $\text{NOT-GO}_{\min} = H_{\max} - T_g$.
>
> **Work**
>
> $\text{NOT-GO}_{\min} = 30.040 - 0.004 = 30.036\text{ mm}$, $\text{NOT-GO}_{\max} = 30.040\text{ mm}$.
>
> **Answer:** $NOT-GO_min = 30.036$ mm; $NOT-GO_max = 30.040$ mm

### MT1P7

A stylus profilometer records 6 equally spaced height deviations from the mean line (in $\mu\text{m}$): $+0.4,\ +2.0,\ +1.2,\ -1.0,\ -1.2,\ -1.4$.

> [!question]- Part 1. Compute the arithmetic average roughness $R_a$ in $\mu\text{m}$ and in $\mu\text{in.}$ ($1\ \mu\text{in.} = 0.0254\ \mu\text{m}$).
> **Hint**
>
> $R_a = \frac{1}{6}\sum |y_i|$; divide by $0.0254$ to convert $\mu\text{m}$ to $\mu\text{in.}$
>
> **Work**
>
> $R_a = (0.4 + 2.0 + 1.2 + 1.0 + 1.2 + 1.4)/6 = 1.20\ \mu\text{m} = 47.2\ \mu\text{in.}$
>
> **Answer:** $R_a (um) = 1.200$ um; $R_a (uin) = 47.24$ uin

> [!question]- Part 2. Compute the root-mean-square roughness $R_q$ in $\mu\text{m}$ and in $\mu\text{in.}$
> **Hint**
>
> $R_q = \sqrt{\frac{1}{6}\sum y_i^2}$
>
> **Work**
>
> $R_q = \sqrt{(0.4^2 + 2.0^2 + 1.2^2 + 1.0^2 + 1.2^2 + 1.4^2)/6} = 1.29\ \mu\text{m} = 50.8\ \mu\text{in.}$
>
> **Answer:** $R_q (um) = 1.291$ um; $R_q (uin) = 50.83$ uin

### MT1P8

A lapped mechanical seal face is inspected under an optical flat using monochromatic light of wavelength $\lambda = 0.6328\ \mu\text{m}$. The interference bands curve by $N = 3.5$ fringe widths across the face.

> [!question]- Part 1. Calculate the flatness error $\Delta h$ in $\mu\text{m}$ and in $\mu\text{in.}$ ($1\ \mu\text{in.} = 0.0254\ \mu\text{m}$).
> **Hint**
>
> $\Delta h = N(\lambda / 2)$
>
> **Work**
>
> $\Delta h = (3.5)(0.6328 / 2) = 1.107\ \mu\text{m} = 43.6\ \mu\text{in.}$
>
> **Answer:** $dh (um) = 1.107$ um; $dh (uin) = 43.60$ uin


## Terms

> [!question]- MT1T1. Accuracy vs. Repeatability (precision)
> **Accuracy** is closeness of a measured value to the true size (limited by systematic bias). **Repeatability (precision)** is the capability to give the same reading repeatedly under identical conditions.

> [!question]- MT1T2. Resolution (least count) and the Rule of 10 (10:1 Rule)
> **Least count** is the smallest readable increment on an instrument. The **Rule of 10** states that an instrument's resolution should be at least 10 times finer than the workpiece tolerance.

> [!question]- MT1T3. Line standard vs. End standard
> **Line standards** define length between engraved lines (steel rule, Vernier; parallax error, no contact wear). **End standards** define length between flat parallel end faces (gauge blocks, pin gauges; highest accuracy, no parallax, wear with use).

> [!question]- MT1T4. Abbe's Alignment Principle
> The measuring scale axis must be **collinear** with the dimension being measured ($d = 0$). Micrometers obey it; Vernier calipers violate it.

> [!question]- MT1T5. Ratchet stop and anvil surface finish on an outside micrometer
> The **ratchet stop** slips at a fixed torque to apply **uniform measuring pressure** independent of operator grip. Micrometer anvils are carbide-tipped and lapped to **$1\ \mu\text{in.}$ rms**.

> [!question]- MT1T6. Wringing and proper cleaning of Johansson gauge blocks (slip gauges)
> **Wringing** joins two lapped gauge blocks by sliding and twisting so molecular attraction and atmospheric pressure lock them with virtually zero film thickness. Clean only with **chamois leather or lint-free linen cloth**.

> [!question]- MT1T7. Limit gauge, Tolerance, and Allowance
> A **limit gauge** is a fixed pass/fail inspection tool machined to max/min limits without giving a numeric reading. **Tolerance** is total permissible variation on one part; **allowance** is the intentional tightest fit ($H_{\min} - S_{\max}$) between mating parts.

> [!question]- MT1T8. Taylor's Principle of Gauge Design
> The **GO gauge** checks Maximum Material Condition (MMC: $H_{\min}$ or $S_{\max}$) over the **full length of engagement** (size plus form). The **NOT-GO gauge** checks Least Material Condition (LMC: $H_{\max}$ or $S_{\min}$) locally at a **short length**.

> [!question]- MT1T9. Roughness, Waviness, Lay, and Flaws (ASME B46.1)
> **Roughness** is finely spaced tool/abrasive marks; **waviness** is wider-spaced undulations from vibration or deflection; **lay** is the predominant pattern direction; **flaws** are random scratches or cracks.

> [!question]- MT1T10. Optical flat vs. Profilometer
> An **optical flat** is a polished quartz/glass disc that checks flatness to tenths of thousandths of a cm using monochromatic light interference fringes. A **profilometer** drags a diamond stylus to measure surface roughness in $\mu\text{in.}$ rms or $\mu\text{m}$ $R_a$.


## Theory check

> [!question]- MT1C1. Why is repeatability (precision) considered the most critical characteristic of a measuring instrument in shop inspection?
> A consistent systematic bias (accuracy error) can be calibrated out or subtracted as zero error, whereas erratic scatter (poor repeatability) cannot be corrected.

> [!question]- MT1C2. Why is an outside micrometer inherently more accurate than a Vernier caliper even when both read to $0.01\text{ mm}$?
> A micrometer obeys **Abbe's principle** (screw axis collinear with the workpiece, $d = 0$) and uses a ratchet stop for uniform pressure. A caliper has a jaw offset $d$, so any jaw tilt $\theta$ introduces first-order error $e = d\tan\theta$.

> [!question]- MT1C3. A steel part and an aluminum part are both checked with a steel micrometer in a $30\ {}^\circ\text{C}$ shop. Which has the larger thermal error relative to the $20\ {}^\circ\text{C}$ ISO 1 drawing, and why?
> The **aluminum part** has the larger error. Steel-on-steel expansions cancel ($\alpha_p = \alpha_g$), while aluminum ($\alpha \approx 24.7\times 10^{-6}/{}^\circ\text{C}$) expands over twice as fast as steel ($10.8\times 10^{-6}/{}^\circ\text{C}$) and reads oversize.

> [!question]- MT1C4. Which micrometer has no anvil, and what reading trap catches students on its sleeve?
> The **depth micrometer** has no anvil (its flat base bridges the hole). Its sleeve graduations run in **reverse** as the thimble covers the barrel, so you must read the last mark *covered* by the thimble edge.

> [!question]- MT1C5. Why should a sine bar never be used directly for angles above $45^\circ$, and how do you set a $65^\circ$ angle instead?
> Since $\Delta\theta = \Delta h / (L\cos\theta)$, small height errors blow up rapidly as $\cos\theta$ shrinks past $45^\circ$. Clamp the part to a $90^\circ$ angle plate and set the **complement angle** ($90^\circ - 65^\circ = 25^\circ$).

> [!question]- MT1C6. Why is wear allowance applied only to the GO gauge and never to the NOT-GO gauge?
> The **GO gauge** slides through every acceptable part and wears down in service, so wear allowance shifts it into the work tolerance. The **NOT-GO gauge** should not enter good parts and experiences negligible wear.

> [!question]- MT1C7. Why is grey cast iron historically chosen for surface plates, and what key advantage does granite offer?
> **Grey cast iron** contains free graphite flakes that make the datum surface **self-lubricating** and vibration-damping. **Granite** is rust-proof, non-magnetic, thermally stable, and **does not raise a burr** when nicked.

> [!question]- MT1C8. Resolve five classic shop traps: (a) pipe vs. tubing sizing, (b) wire gauge #25 vs. #20, (c) try square size, (d) angle iron vs. bevel protractor, and (e) internal vs. external thread gauges.
> (a) **Pipe** uses nominal ID; **tubing** uses exact OD. (b) Higher wire gauge is thinner (**#25 < #20**). (c) **Try square** size runs from inner edge of stock to blade end. (d) **Angle iron** is a $90^\circ$ workholding fixture, not a measuring tool. (e) Internal threads use a **thread plug gauge**; external threads use a **thread ring gauge**.
