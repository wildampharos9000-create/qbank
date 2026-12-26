---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
topic: "Tolerances, fits & standards"
drill: mshop-tolerances-fits-and-standards
board-subject: MD
tags:
  - machine-shop-theory
  - tolerances
  - fits-and-standards
  - reviewer
---

# Tolerances, fits & standards - Reviewer

> [!abstract] What this lesson asks for
> - Define nominal size, basic size, limits, deviations, tolerance, MMC, LMC, and allowance.
> - Classify clearance, transition, and interference fits, compute fit extremes, and run the fit-spread check.
> - Calculate shrink-fit heating temperatures and dissimilar-metal clearance changes.
> - Contrast hole-basis (`H`) and shaft-basis (`h`), compute ISO 286 tolerance unit $i$ and IT grades, and decode ANSI B4.1 fits, Unified/Metric thread classes, and Renard numbers.
> - Perform worst-case and RSS stack-ups, and compute GD&T bonus tolerance and virtual condition at MMC.

Full treatment, derivations, and every worked step: [[Tolerances, fits & standards]].

## 1. Terms

- **Interchangeability:** Assembling any finished shaft with any mating hole without hand-fitting or rework.
- **Nominal size:** Rounded name for stock identification (for example, 1/2 in Schedule 40 pipe has an actual OD of 0.840 in).
- **Basic size ($B$ or $D$):** Theoretical size from which deviations establish limits; drawn as the **zero line**.
- **Actual size:** Measured dimension at the ISO 1 reference temperature of $20\ {}^{\circ}\text{C}$.
- **Limits of size:** Extreme permissible sizes ($H_{\max}, H_{\min}$ for hole; $S_{\max}, S_{\min}$ for shaft).
- **Deviation:** Signed difference from basic size ($ES, EI$ uppercase for holes; $es, ei$ lowercase for shafts). **Fundamental deviation** lies closest to the zero line.
- **Tolerance ($T$):** Permissible variation on one part, always positive (unsigned). **Unilateral** (one deviation zero) is preferred for fits because widening it does not shift MMC; **bilateral** varies both ways; **limit dimensioning** prints both extremes directly.
- **MMC / LMC:** Maximum Material Condition is $H_{\min}$ (hole) or $S_{\max}$ (shaft). Least Material Condition is $H_{\max}$ (hole) or $S_{\min}$ (shaft).
- **Allowance:** Intentional MMC difference between mating parts ($H_{\min}-S_{\max}$), signed ($+$ clearance, $-$ interference).
- **Selective assembly:** Sorting wide-tolerance parts into graded bins and mating bin-for-bin to achieve tight clearances cheaply, trading away field interchangeability.

![[tf-01-limits-deviations-and-allowance.webp|420]]
*Limits, signed deviations ($ES, EI, es, ei$), tolerance zones, MMC/LMC, and allowance at $40.000\ \text{mm}$. (ISO 286-1; Jain Ch. 3).*

- **Fit classes:** **Clearance** ($H_{\min}\ge S_{\max}$, free motion: journal bearings, pistons); **Transition** (zones overlap, light mallet centering: dowel pins, hubs); **Interference** ($S_{\min}>H_{\max}$, press or shrink: gears, liners, bearing rings).
- **Hole-basis (`H`) vs. shaft-basis (`h`):** Hole-basis fixes $EI=0$ ($H_{\min}=B$) and varies shafts; it dominates shops because drills, reamers, broaches, and plug gauges are fixed-size tools. Shaft-basis fixes $es=0$ ($S_{\max}=B$) and suits cold-drawn bar stock carrying multiple hubs.

![[tf-03-hole-basis-vs-shaft-basis.webp|420]]
*Hole-basis (`H7` fixed) versus shaft-basis (`h6` fixed) at $50\ \text{mm}$. (ISO 286-1; Jain Ch. 3).*

- **ANSI/ASME B4.1 inch fits:** `RC` running/sliding (`RC1`–`RC9`), `LC` locational clearance (`LC1`–`LC11`), `LT` locational transition (`LT1`–`LT6`), `LN` locational interference (`LN1`–`LN3`), `FN` force/shrink (`FN1`–`FN5`).
- **Screw thread classes:** Unified (`A` = external bolt, `B` = internal nut): `1A/1B` loose with largest allowance, `2A/2B` commercial with moderate allowance on `2A`, `3A/3B` tightest with **zero allowance**. ISO metric `6g/6H`: lowercase `g`/`h` external, uppercase `H`/`G` internal.
- **GD&T Rule #1 and categories:** Rule #1 requires perfect form at MMC for size-only features. **Form** (straightness, flatness, circularity, cylindricity) uses **no datum**. **Orientation**, **Location**, and **Runout** (dial indicator FIM between centers) always require a datum; **Profile** is optional.

![[tf-07-gdt-feature-control-frame-and-symbols.webp|420]]
*ASME Y14.5 Feature Control Frame and tolerance zones for flatness, perpendicularity, and runout. (ASME Y14.5; Krar Sec. 5).*

## 2. Formulas

**Limits, tolerance, and allowance** ($\text{mm}$, $\mu\text{m}$, or $\text{in}$): $$ES=H_{\max}-B,\quad EI=H_{\min}-B,\quad es=S_{\max}-B,\quad ei=S_{\min}-B$$ $$T_H=H_{\max}-H_{\min}=ES-EI,\quad T_S=S_{\max}-S_{\min}=es-ei,\quad \text{Allowance}=H_{\min}-S_{\max}$$

**Fit extremes and spread check:** $$C_{\max}=H_{\max}-S_{\min},\quad C_{\min}=H_{\min}-S_{\max},\quad I_{\max}=S_{\max}-H_{\min},\quad I_{\min}=S_{\min}-H_{\max}$$ Universal check for all three classes (transition uses $C_{\max}$ and $I_{\max}$): $$(H_{\max}-S_{\min})-(H_{\min}-S_{\max})=T_H+T_S$$

![[tf-02-clearance-transition-interference-fits.webp|420]]
*Zones at $50\ \text{mm}$ for clearance (`50 H7/f7`), transition (`50 H7/k6`), and interference (`50 H7/s6`). (ISO 286-1; Jain Ch. 3).*

**Shrink fits and dissimilar metals** ($\alpha$ in $/{}^{\circ}\text{C}$, $\Delta T$ in ${}^{\circ}\text{C}$): $$\Delta T=\frac{I_{\max}+c_{\text{assy}}}{\alpha_{\text{hub}},d},\qquad T_{\text{hub}}=T_0+\Delta T,\qquad \Delta C=(\alpha_{\text{hole}}-\alpha_{\text{shaft}}),d,\Delta T$$

**ISO 286 and Renard series** ($D$ in $\text{mm}$, $i$ in $\mu\text{m}$ for $1<D\le500\ \text{mm}$): $$D=\sqrt{D_{\min},D_{\max}},\qquad i=0.45\sqrt[3]{D}+0.001,D,\qquad q=10^{1/n}$$ IT widths: $\text{IT5}=7i$, $\text{IT6}=10i$, $\text{IT7}=16i$, $\text{IT8}=25i$, $\text{IT9}=40i$, $\text{IT10}=64i$, $\text{IT11}=100i$. With hole `H`, shafts `a`–`h` clear, `js`–`n` transition, `p`–`zc` interfere (`I, L, O, Q, W` omitted). Renard: R5 $=1.5849$, R10 $=1.2589$, R20 $=1.1220$, R40 $=1.0593$.

![[tf-04-iso286-fundamental-deviations-and-it-grades.webp|420]]
*ISO 286 shaft zones `a` to `zc` and IT5 to IT12 widths for $30\text{–}50\ \text{mm}$. (ISO 286-1; Jain Ch. 3).*

**Stack-up and GD&T at MMC:** $$t_{\text{WC}}=\sum_{j=1}^{k}t_j,\qquad t_{\text{RSS}}=\sqrt{\sum_{j=1}^{k}t_j^2},\qquad G=G_{\text{nom}}\pm t$$ $$t_{\text{bonus}}=|\text{Actual}-\text{MMC}|,\qquad t_{\text{total}}=t_{\text{MMC}}+t_{\text{bonus}}$$ $$\text{VC}_{\text{hole}}=H_{\min}-t_{\text{MMC}},\qquad \text{VC}_{\text{shaft}}=S_{\max}+t_{\text{MMC}}$$

## 3. Worked answers

**1. Limits, deviations, and allowance.** Hole $40.000^{+0.025}_{-0.000}\ \text{mm}$, shaft $39.960\pm0.012\ \text{mm}$, $B=40.000\ \text{mm}$.

- $H=40.000\text{–}40.025\ \text{mm}$; $S=39.948\text{–}39.972\ \text{mm}$
- $ES=+0.025$, $EI=0.000$, $es=-0.028$, $ei=-0.052\ \text{mm}$
- $T_H=40.025-40.000=\boxed{0.025\ \text{mm}}$; $T_S=39.972-39.948=\boxed{0.024\ \text{mm}}$
- Allowance $=40.000-39.972=\boxed{+0.028\ \text{mm}}$ (min. clearance)

**2. Fits ($50\ \text{H7}$: $50.000\text{–}50.025\ \text{mm}$, $T_H=0.025\ \text{mm}$).**

- `H7/f7` ($49.950\text{–}49.975$): clearance; $C_{\max}=\boxed{0.075\ \text{mm}}$, $C_{\min}=\boxed{0.025\ \text{mm}}$ (check: $0.050=0.025+0.025$)
- `H7/k6` ($50.002\text{–}50.018$): transition; $C_{\max}=\boxed{0.023\ \text{mm}}$, $I_{\max}=\boxed{0.018\ \text{mm}}$ (check: $0.041=0.025+0.016$)
- `H7/s6` ($50.043\text{–}50.059$): interference; $I_{\max}=\boxed{0.059\ \text{mm}}$, $I_{\min}=\boxed{0.018\ \text{mm}}$ (check: $0.041=0.025+0.016$)

**3. Shrink fit.** $d=50.0\ \text{mm}$, $I_{\max}=0.059\ \text{mm}$, $c_{\text{assy}}=0.040\ \text{mm}$, $\alpha=11.7\times10^{-6}\ /{}^{\circ}\text{C}$, $T_0=20.0\ {}^{\circ}\text{C}$.

- $\Delta d_{\text{req}}=0.059+0.040=0.099\ \text{mm}$
- $\Delta T=0.099/[(11.7\times10^{-6})(50.0)]=169.23\ {}^{\circ}\text{C}$
- $T_{\text{hub}}=20.0+169.23=\boxed{189.2\ {}^{\circ}\text{C}}$

**4. ISO 286 ($30\text{–}50\ \text{mm}$ step).**

- $D=\sqrt{30\times50}=38.7298\ \text{mm}$
- $i=0.45\sqrt[3]{38.7298}+0.001(38.7298)=\boxed{1.5612\ \mu\text{m}}$
- $\text{IT6}=10i\approx\boxed{16\ \mu\text{m}}$; $\text{IT7}=16i\approx\boxed{25\ \mu\text{m}}$; $\text{IT8}=25i\approx\boxed{39\ \mu\text{m}}$

**5. Stack-up.** $A=15.00\pm0.05$, $B=20.00\pm0.08$, $C=10.00\pm0.04$ inside $D=45.30\pm0.06\ \text{mm}$.

- $G_{\text{nom}}=45.30-(15.00+20.00+10.00)=\boxed{0.300\ \text{mm}}$
- $t_{\text{WC}}=0.06+0.05+0.08+0.04=0.230\ \text{mm}\implies G_{\text{WC}}=\boxed{0.070\text{–}0.530\ \text{mm}}$
- $t_{\text{RSS}}=\sqrt{0.06^2+0.05^2+0.08^2+0.04^2}=0.1187\ \text{mm}\implies G_{\text{RSS}}=\boxed{0.181\text{–}0.419\ \text{mm}}$

**6. GD&T MMC bonus.** Hole $\varnothing12.00^{+0.16}_{-0.04}\ \text{mm}$, Position $\varnothing0.10\ \text{(M)}$, actual $12.10\ \text{mm}$.

- $\text{MMC}=H_{\min}=\boxed{11.96\ \text{mm}}$; $\text{LMC}=H_{\max}=\boxed{12.16\ \text{mm}}$; $\text{VC}=11.96-0.10=\boxed{11.86\ \text{mm}}$
- $t_{\text{bonus}}=12.10-11.96=\boxed{0.14\ \text{mm}}$; $t_{\text{total}}=0.10+0.14=\boxed{\varnothing0.24\ \text{mm}}$
- At LMC: $t_{\max}=0.10+(12.16-11.96)=\boxed{\varnothing0.30\ \text{mm}}$

## 4. Traps

1. **Swapping tolerance and allowance.** Tolerance is for one part (unsigned); allowance is for two mating parts ($H_{\min}-S_{\max}$, signed).
2. **Signed tolerance.** Deviations carry $+$ or $-$; tolerances are always positive magnitudes.
3. **Inverting hole MMC.** Hole MMC is its **smallest** diameter ($H_{\min}$); shaft MMC is its largest ($S_{\max}$).
4. **Calling transition fits defective.** They are intentional locating fits; report $C_{\max}$ and $I_{\max}$, not $C_{\min}$.
5. **Interference signs.** $I=-C$; a minimum clearance of $-0.059\ \text{mm}$ equals **maximum** interference $I_{\max}=0.059\ \text{mm}$.
6. **ISO 286 units.** $D$ is entered in $\text{mm}$ and $i$ exits in $\mu\text{m}$; divide by $1000$ before adding to mm.
7. **ISO letter case.** Uppercase = hole (`H`); lowercase = shaft (`g`).
8. **ANSI B4.1 codes.** `RC` moving clearance, `LC` stationary clearance, `LT` transition, `LN` locating interference, `FN` force/shrink.
9. **Unified Class `3A/3B` allowance.** `1A/2A` carry positive allowance; `3A/3B` has **zero allowance**. `A` = bolt, `B` = nut.
10. **Subtracting stack-up tolerances.** Tolerances always add even when nominal dimensions subtract ($G=D-A-B-C$).
11. **Forgetting $T_0$ in shrink fits.** $\Delta d/(\alpha d)$ gives $\Delta T$; add $T_0$ for final hub temperature.
12. **Datums on form tolerances.** Straightness, flatness, circularity, and cylindricity never reference a datum.
