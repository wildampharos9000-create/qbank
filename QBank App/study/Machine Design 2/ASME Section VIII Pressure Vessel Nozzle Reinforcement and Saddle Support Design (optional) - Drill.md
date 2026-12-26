---
type: drill-set
generated: drill_to_md
drill: md2-asme-nozzle-saddle
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "ASME VIII-1 UG-36 to UG-45, UW-15, and Zick Saddle Analysis"
companion: "[[ASME Section VIII Pressure Vessel Nozzle Reinforcement and Saddle Support Design (optional)]]"
tags:
  - drill
---
# ASME Section VIII Pressure Vessel Nozzle Reinforcement and Saddle Support Design (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[ASME Section VIII Pressure Vessel Nozzle Reinforcement and Saddle Support Design (optional)]].

## Formulas from memory

> [!question]- ANF1. ASME UG-45 minimum nozzle neck thickness
> $t_{\text{UG-45}} = \max(t_a,\; t_b)$, where $t_b = \min[t_{b3},\; \max(t_{b1}, t_{b2})]$

> [!question]- ANF2. Available wall thickness of seamless/welded pipe after mill under-tolerance (UG-16(d))
> $t_{\text{avail}} = 0.875\,t_{\text{nom}}$ (corroded: $0.875\,t_{\text{nom}} - C$)

> [!question]- ANF3. UG-40 reinforcement limits parallel and outward normal to the shell
> $L_{\mathrm{par}} = \max(d,\; R_n + t_n + t)$; $L_H = \min(2.5\,t,\; 2.5\,t_n + t_e)$

> [!question]- ANF4. UG-37 required reinforcement area in a cylindrical shell ($F = 1$)
> $A = d\,t_r\,F + 2\,t_n\,t_r\,F\,(1 - f_{r1})$

> [!question]- ANF5. UG-37 reinforcing pad area $A_5$
> $A_5 = (D_p - d - 2\,t_n)\,t_e\,f_{r4}$

> [!question]- ANF6. UW-15(c) allowable stress factors for fillet shear, groove tension, and nozzle shear
> Fillet weld in shear: $0.49\,S$ (on leg $\ell$); groove weld in tension: $0.74\,S$; nozzle wall in shear: $0.70\,S_n$

> [!question]- ANF7. UG-41 required total weld load $W_{\text{req}}$
> $W_{\text{req}} = (A - A_1)\,S_v$

> [!question]- ANF8. Zick effective shell bearing width over a saddle
> $b_{\text{eff}} = b + 1.56\sqrt{R\,t_s}$

> [!question]- ANF9. Zick tangential shear stress in an unstiffened shell ($A > 0.5\,R$)
> $S_2 = \dfrac{K_2\,Q}{R\,t_s}\left(\dfrac{L - 2A}{L + 4H/3}\right) \le 0.8\,S_a$

> [!question]- ANF10. Zick circumferential horn bending stress ($L \ge 8\,R$)
> $S_4 = -\dfrac{Q}{4\,t_s\,b_{\text{eff}}} - \dfrac{3\,K_6\,Q}{2\,t_s^2}$, $|S_4| \le 1.5\,S_a$


## Problems with fresh numbers

### AN1

A cylindrical SA-516 Gr. 70 vessel ($S_v = 138$ MPa, $E = 1.0$) has new inside radius 1000 mm, design pressure 1.8 MPa, and corrosion allowance 3 mm. An NPS 12 nozzle has Table UG-45 standard-wall thickness 8.33 mm before corrosion.

> [!question]- Part 1. Find the shell required thickness $t_{b1}$ (including corrosion allowance).
> **Hint**
>
> $t_{b1} = P(R_{\text{new}} + C)/(S_v E - 0.6 P) + C$
>
> **Work**
>
> $R = 1,003.0$ mm; $t_{b1} = 16.19$ mm
>
> **Answer:** $t_{b1} = 16.19$ mm

> [!question]- Part 2. Find the UG-45 structural floor $t_b$.
> **Hint**
>
> $t_b = \min(t_{b3}, t_{b1})$ where $t_{b3} = 8.33 + C$
>
> **Work**
>
> $t_{b3} = 11.33$ mm; $t_b = 11.33$ mm
>
> **Answer:** $t_b = 11.33$ mm

### AN2

A cylindrical shell ($R = 903$ mm corroded, $S_v = 138$ MPa, $P = 1.8$ MPa) has a radial nozzle ($OD = 323.85$ mm, nominal wall 17.48 mm, $12.5\%$ mill tolerance, $C = 3$ mm, $S_n = 138$ MPa) with an SA-516 Gr. 70 reinforcing pad ($D_p = 460$ mm, corroded $t_e = 16$ mm).

> [!question]- Part 1. Find the required reinforcement area $A$ per UG-37.
> **Hint**
>
> $A = d\,t_r + 2\,t_n\,t_r(1 - f_{r1})$ with $E = 1.0$
>
> **Work**
>
> $t_n = 12.29$ mm, $d = 299.26$ mm, $t_r = 11.87$ mm, $A = 3,552.6$ mm$^2$
>
> **Answer:** $A = 3,552.6$ mm^2

> [!question]- Part 2. Find the pad reinforcement area $A_5$.
> **Hint**
>
> $A_5 = (D_p - d - 2\,t_n)\,t_e$
>
> **Work**
>
> $A_5 = 2,178.4$ mm$^2$
>
> **Answer:** $A_5 = 2,178.4$ mm^2

### AN3

A pad-reinforced nozzle ($S_v = 138$ MPa) has required area $A = 3400$ mm$^2$ and excess shell area $A_1 = 800$ mm$^2$. The outer pad-to-shell fillet weld ($D_p = 480$ mm) has leg size 12 mm.

> [!question]- Part 1. Find the required weld load $W_{\text{req}}$ per UG-41.
> **Hint**
>
> $W_{\text{req}} = (A - A_1)\,S_v$
>
> **Work**
>
> $W_{\text{req}} = 358.8$ kN
>
> **Answer:** $W_{\text{req}} = 358.8$ kN

> [!question]- Part 2. Find the shear capacity $F_{42}$ of the outer pad fillet weld.
> **Hint**
>
> $F_{42} = \frac{\pi}{2} D_p\, \ell_{42}\, (0.49\, S_v)$
>
> **Work**
>
> $F_{42} = 611.8$ kN
>
> **Answer:** $F_{42} = 611.8$ kN

### AN4

A horizontal vessel ($R = 1000$ mm, $L = 8000$ mm, $H = 600$ mm, $t_s = 12$ mm) rests on two $120^\circ$ saddles of width $b = 250$ mm with overhang $A = 1000$ mm. Each saddle carries $Q = 200$ kN.

> [!question]- Part 1. Find the tangential shear stress $S_2$ in the shell.
> **Hint**
>
> $S_2 = \frac{1.171\,Q}{R\,t_s}\left(\frac{L - 2A}{L + 4H/3}\right)$
>
> **Work**
>
> $S_2 = 13.31$ MPa
>
> **Answer:** $S_2 = 13.31$ MPa

> [!question]- Part 2. Find the circumferential bottom compression stress $|S_5|$ over the saddle.
> **Hint**
>
> $b_{\text{eff}} = b + 1.56\sqrt{R\,t_s}$; $|S_5| = 0.760\,Q / (t_s\,b_{\text{eff}})$
>
> **Work**
>
> $b_{\text{eff}} = 420.9$ mm; $|S_5| = 30.09$ MPa
>
> **Answer:** $|S_5| = 30.09$ MPa


## Terms

> [!question]- ANT1. Area-replacement method (ASME UG-37)
> Design rule ensuring extra metal within the UG-40 boundary around an opening equals or exceeds the shell metal area removed ($d \cdot t_r$).

> [!question]- ANT2. UG-36(c)(3) exempt openings
> Single circular openings up to 89 mm in shells $\le 10$ mm thick, or up to 60 mm in shells $> 10$ mm thick, that require no reinforcement calculation.

> [!question]- ANT3. Strength-reduction factors $f_{r1}, f_{r2}, f_{r4}$
> Ratios $\min(1.0, S_n/S_v)$ and $\min(1.0, S_p/S_v)$ that discount reinforcing credit when nozzle or pad material has lower allowable stress than the shell.

> [!question]- ANT4. UG-41 weld strength paths
> Possible fracture planes through attachment welds and nozzle wall (Path 1-1 and Path 2-2) that must each carry at least $W_{\text{req}} = (A - A_1)S_v$.

> [!question]- ANT5. Zick saddle analysis
> Semi-empirical beam-and-ring method for longitudinal bending, tangential shear, and circumferential stresses in horizontal vessels on two saddles.

> [!question]- ANT6. Saddle horn
> The upper edge of a saddle cradle at $\pm\theta/2$ from bottom dead center where peak local circumferential bending ($S_4$) occurs.


## Theory check

> [!question]- ANC1. Why does ASME UG-37 use $E = 1.0$ inside $t_r$ even when the shell has a spot-radiographed longitudinal weld ($E = 0.85$)?
> An opening in solid plate ($E_1 = 1.0$) has full plate strength, so $t_r$ uses $E = 1.0$ and the extra shell thickness $(t - t_r)$ counts as free reinforcement $A_1$.

> [!question]- ANC2. Why does UW-15(c) use $0.49\,S$ directly on the fillet weld leg $\ell$?
> It combines the $0.707$ fillet throat factor with the $0.70\,S$ shear allowable ($0.707 \times 0.70 \approx 0.49$).

> [!question]- ANC3. Why are horizontal vessels supported on two saddles rather than three?
> A third middle saddle creates a statically indeterminate beam where slight foundation settlement can overload one support.

> [!question]- ANC4. Why is the saddle contact angle $\theta$ kept at $120^\circ$ or larger?
> Angles below $120^\circ$ concentrate the reaction $Q$ over a narrow bottom arc, spiking circumferential horn bending ($S_4$) and shear ($S_2$).

> [!question]- ANC5. Why must longitudinal bending over an unstiffened saddle be checked with $P = 0$ as well as design pressure $P$?
> Internal pressure tension $P R/(2 t_s)$ offsets compressive bending; when $P = 0$ (empty/hydrotest), compressive buckling stress is highest.
