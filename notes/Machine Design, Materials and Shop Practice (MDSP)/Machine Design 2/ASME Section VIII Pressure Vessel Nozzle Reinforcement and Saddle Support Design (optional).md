---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Pressure vessels & thick cylinders"
subtopic:
  - Pressure vessels & thick cylinders
  - Vessel supports & design
concepts:
  - nozzle reinforcement and area replacement
  - ASME Section VIII Div. 1 UG-36 and UG-37
  - limits of reinforcement UG-40
  - nozzle neck minimum thickness UG-45
  - attachment weld strength paths UG-41 and UW-15
  - horizontal vessel saddle supports
  - L.P. Zick saddle analysis
  - longitudinal bending and tangential shear in saddles
  - circumferential horn bending and stiffening rings
sources:
  - "ASME Boiler and Pressure Vessel Code, Section VIII, Division 1, UG-36 to UG-45 and UW-15"
  - "L. P. Zick, Stresses in Large Horizontal Cylindrical Pressure Vessels on Two Saddle Supports, Welding Journal Research Supplement (1951, reprinted 1971)"
  - "Dennis R. Moss, Pressure Vessel Design Manual (3rd/4th ed.), Ch. 3 and Ch. 4"
  - "Eugene F. Megyesy, Pressure Vessel Handbook, Nozzle Reinforcement and Saddle Supports"
status: unread
board-subject: MD
tags:
  - machine-design-2
  - reading-pack
  - pressure-vessels
  - asme-viii
  - optional
needs:
  - "[[Pressure Vessels]]"
  - "[[Welded Joints]]"
---
# ASME Section VIII Pressure Vessel Nozzle Reinforcement and Saddle Support Design (optional)

> [!abstract] Overview
> - **Section 1** explains why cutting a nozzle opening creates a local stress peak in a pressurized shell and summarizes the ASME Section VIII Division 1 opening-exemption thresholds (UG-36).
> - **Section 2** covers minimum nozzle neck wall thickness under ASME UG-45, balancing internal pressure against pipe structural stiffness (Worked Example 1).
> - **Section 3** develops the UG-37 area-replacement method and UG-40 geometric reinforcement limits for radial nozzles with and without reinforcing pads (Worked Example 2).
> - **Section 4** verifies attachment weld load paths under UG-41 and UW-15 using fillet throat geometry and allowable weld stresses (Worked Example 3).
> - **Section 5** introduces horizontal vessel saddle supports and L.P. Zick's beam-and-ring mechanical model with overhang and contact-angle rules.
> - **Section 6** applies Zick's stress checks for longitudinal bending, tangential shear, horn bending, and bottom compression, along with stiffening-ring criteria (Worked Example 4).
> - **Section 7 and Appendices** provide six folded self-checks, the 3-Minute Solving Guide, Formula Sheet with Board Traps and Source Index.

**Sources.** ASME Boiler and Pressure Vessel Code, Section VIII, Division 1, Parts UG (UG-36 through UG-45) and UW (UW-15), cited as *(ASME VIII-1, para.)*; L. P. Zick, "Stresses in Large Horizontal Cylindrical Pressure Vessels on Two Saddle Supports," *Welding Journal Research Supplement* (1951, reprinted 1971), cited as *(Zick 1971, p. 959)*; Dennis R. Moss, *Pressure Vessel Design Manual*, Chapters 3 and 4, cited as *(Moss Ch. n)*; and Eugene F. Megyesy, *Pressure Vessel Handbook*, cited as *(Megyesy)*.

**How to read this pack.** Sections 1 through 4 extend membrane shell theory to openings and nozzle welds, while Sections 5 and 6 treat the horizontal drum as a thin-walled beam resting on discrete cradles. Each calculation builds directly on the thin-shell thickness equations and weld-throat mechanics you already know.

**Assumed background.** Thin-shell hoop stress $\sigma_{t1}$, longitudinal stress $\sigma_{t2}$, ASME shell thickness $t = P\,r_i/(S\,E - 0.6\,P) + C$, and corrosion allowance $C$ come from [[Pressure Vessels]]. Fillet weld throat thickness ($t_{\text{throat}} = 0.707\,s$) and weld shear/tension sizing come from [[Welded Joints]]. Notation note: ASME Section VIII writes $P$ for internal design pressure, $R$ for corroded inside radius, $S$ for allowable tensile stress, $E$ for joint efficiency, $t$ for corroded shell wall thickness, and $t_r$ for required seamless shell thickness (with $E = 1.0$).

## 1. Why openings weaken pressure vessels (UG-36 and UG-37)

Walk around any refinery separator or compressed-air receiver and you see flanged pipe stubs and manways protruding from the cylindrical shell. Each opening requires cutting a circular hole straight through the pressure-retaining plate. Because the removed steel no longer carries hoop tension $\sigma_{t1} = P\,R/t$, the force lines that used to cross that gap must detour around the hole edges. That detour raises the local peak stress to roughly 2.5 to 3.0 times the nominal membrane stress at the rim.

![[asme-nozzle-01-opening-stress-concentration.webp|480]]
*Hoop stress trajectories detouring around a circular shell cutout and the ASME UG-37 area-replacement balance. (Adapted from ASME VIII-1 UG-37 and Moss Ch. 4)*

> [!info] Area-replacement method
> The **area-replacement method** is the ASME Section VIII Division 1 design rule (UG-37) that restores load-carrying capacity around a vessel opening by ensuring that extra metal placed within a defined zone near the hole equals or exceeds the cross-sectional area of shell metal removed ($d \cdot t_r$). *(ASME VIII-1, UG-37, p. 34)*

Rather than requiring a full three-dimensional elastic stress concentration calculation for every standard nozzle, ASME Section VIII Division 1 relies on ductile yielding and plastic load redistribution. Provided the metal removed from the shell's required thickness is replaced nearby in the shell, nozzle neck, attachment welds, or a reinforcing pad, the vessel maintains its burst margin under static internal pressure.

> [!tip] Quick fact
> **Exempt openings (UG-36(c)(3)).** Single circular openings do not require reinforcement calculations if their finished diameter does not exceed **$89\text{ mm}$ ($3.5\text{ in.}$)** in shells or heads **$10\text{ mm}$ ($3/8\text{ in.}$) or less** thick, or **$60\text{ mm}$ ($2.375\text{ in.}$)** in shells or heads **greater than $10\text{ mm}$** thick, provided adjacent openings meet spacing rules. *(ASME VIII-1, UG-36(c)(3))*

## 2. Minimum nozzle neck thickness (UG-45)

A nozzle neck is a short pipe stub welded into the shell, and it faces two distinct threats. Internal fluid pressure tries to burst the pipe radially just like a small cylindrical shell, while connected external piping pulls and bends the stub during thermal expansion or maintenance. A thin-wall calculation alone could specify a paper-thin neck on a small-diameter high-pressure nozzle that would buckle or snap under a wrench or pipe flange bolt-up.

![[asme-nozzle-00-ug45-neck-thickness.webp|480]]
*ASME UG-45 decision logic comparing nozzle pressure thickness $t_a$ against the structural floor $t_b$. (ASME VIII-1, UG-45)*

> [!info] Minimum nozzle neck thickness ($t_{\text{UG-45}}$)
> Under **ASME UG-45**, the corroded wall thickness of a pressure-vessel nozzle neck must be at least the larger of two independent limits: the thickness required for internal/external pressure plus corrosion allowance ($t_a$), and a structural floor ($t_b$) tied to the vessel wall thickness or standard-wall pipe thickness. *(ASME VIII-1, UG-45)*

For general process nozzles (excluding access and inspection openings, which only require $t_a$), ASME UG-45 sets the governing thickness as:

$$t_{\text{UG-45}} = \max(t_a,\; t_b)$$

where:
- $t_a$ is the minimum thickness required for the nozzle neck under internal or external design pressure, plus corrosion allowance $C$.
- $t_b = \min\!\big[t_{b3},\; \max(t_{b1},\; t_{b2})\big]$
- $t_{b1}$ is the required thickness of the vessel shell or head for internal pressure (using $E = 1.0$) plus corrosion allowance $C$.
- $t_{b2}$ is the required thickness of the vessel shell or head for external pressure plus corrosion allowance $C$ ($0$ when no external pressure applies).
- $t_{b3}$ is the minimum thickness of standard-wall (STD) pipe from ASME Table UG-45 (equal to $0.875$ times nominal STD wall thickness per ASME B36.10M) plus corrosion allowance $C$.

> [!tip] Quick fact
> **Pipe mill tolerance trap.** Seamless and welded pipe manufactured to ASTM/ASME specifications carries an allowable **$-12.5\%$ under-tolerance** on wall thickness. Always multiply nominal pipe wall thickness by **$0.875$** before checking $t_{\text{UG-45}}$ or deducting corrosion allowance $C$ (ASME UG-16(d)). *(ASME VIII-1, UG-16(d) and UG-45)*

> [!example] Worked Example 1. Checking a nozzle neck under ASME UG-45
> **Problem.** A cylindrical pressure vessel made of SA-516 Gr. 70 ($S_v = 138\text{ MPa}$) has a new inside diameter of $1800\text{ mm}$ ($R_{\text{new}} = 900\text{ mm}$), design pressure $P = 1.50\text{ MPa}$, and corrosion allowance $C = 3.0\text{ mm}$. An NPS 12 radial nozzle ($OD = 323.85\text{ mm}$) made of SA-106 Gr. B seamless pipe ($S_n = 118\text{ MPa}$, $E = 1.0$) is proposed in three schedules: STD ($t_{\text{nom}} = 9.53\text{ mm}$), XS ($t_{\text{nom}} = 12.70\text{ mm}$), and Schedule 60 ($t_{\text{nom}} = 14.27\text{ mm}$). The ASME Table UG-45 standard-wall pipe thickness for NPS 12 (before corrosion) is $8.33\text{ mm}$. Determine which schedule satisfies UG-45. *(Basis: ASME VIII-1 UG-27 and UG-45, no external pressure, $12.5\%$ pipe mill tolerance deducted from nominal wall.)*
>
> **Step 1. Find the corroded shell inside radius and $t_{b1}$:**
> $$R = R_{\text{new}} + C = 900.0 + 3.0 = 903.0\text{ mm}$$
> $$t_{b1} = \frac{P\,R}{S_v\,E - 0.6\,P} + C = \frac{1.50(903.0)}{138(1.0) - 0.6(1.50)} + 3.0 = \frac{1354.5}{137.1} + 3.0 = 9.88 + 3.0 = 12.88\text{ mm}$$
>
> **Step 2. Find the structural floor $t_b$:**
> $$t_{b3} = 8.33 + C = 8.33 + 3.0 = 11.33\text{ mm}$$
> $$t_b = \min\!\big[t_{b3},\; \max(t_{b1},\; 0)\big] = \min(11.33,\; 12.88) = 11.33\text{ mm}$$
>
> **Step 3. Check available wall thickness ($0.875\,t_{\text{nom}}$) against $t_{\text{UG-45}} = \max(t_a, t_b)$:**
> - **STD ($t_{\text{nom}} = 9.53\text{ mm}$):** $t_{\text{avail}} = 0.875(9.53) = 8.34\text{ mm}$, $R_{n,\text{corr}} = (323.85 - 2 \times 9.53)/2 + 3.0 = 155.40\text{ mm}$, $t_a = \frac{1.50(155.40)}{118 - 0.90} + 3.0 = 4.99\text{ mm}$. Since $8.34\text{ mm} < 11.33\text{ mm}$, STD **fails**.
> - **XS ($t_{\text{nom}} = 12.70\text{ mm}$):** $t_{\text{avail}} = 0.875(12.70) = 11.11\text{ mm}$, $R_{n,\text{corr}} = 152.23\text{ mm}$, $t_a = 4.95\text{ mm}$. Since $11.11\text{ mm} < 11.33\text{ mm}$, XS **fails** narrowly.
> - **Schedule 60 ($t_{\text{nom}} = 14.27\text{ mm}$):** $t_{\text{avail}} = 0.875(14.27) = 12.49\text{ mm}$, $R_{n,\text{corr}} = 150.66\text{ mm}$, $t_a = 4.93\text{ mm}$. Since $12.49\text{ mm} \ge 11.33\text{ mm}$, Schedule 60 **passes**.
>
> > [!success] Answer
> > **Schedule 60 ($t_{\text{nom}} = 14.27\text{ mm}$)** is the lightest standard schedule that satisfies UG-45 ($12.49\text{ mm} \ge 11.33\text{ mm}$).

## 3. Area replacement method and reinforcement limits (UG-37 and UG-40)

Once the nozzle neck passes UG-45, you must verify that enough steel surrounds the opening to carry the interrupted shell hoop stress. Metal placed three meters away from the nozzle cannot help the hole rim, so ASME UG-40 draws a strict rectangular boundary around the opening. Only excess metal inside that box counts toward replacement.

![[asme-nozzle-02-ug37-limits-areas.webp|480]]
*ASME Section VIII Div. 1 Fig. UG-37.1 / UG-40 cross-section showing reinforcement limits ($L_{\mathrm{par}}, L_H$) and contributing areas ($A_1$ to $A_5$). (Adapted from ASME VIII-1 UG-37 and UG-40)*

### 3.1 Limits of reinforcement (UG-40)

For a circular radial nozzle, the reinforcement boundary is measured in the corroded condition from the centerline and surfaces of the shell:

- **Parallel to the shell surface (on each side of the nozzle centerline):**
  $$L_{\mathrm{par}} = \max\!\big(d,\; R_n + t_n + t\big)$$
  where $d$ is the finished corroded opening diameter, $R_n$ is the corroded inside radius of the nozzle, $t_n$ is the corroded nozzle wall thickness, and $t$ is the corroded shell thickness.
- **Normal to the shell surface (outward):**
  $$L_H = \min\!\big(2.5\,t,\; 2.5\,t_n + t_e\big)$$
  where $t_e$ is the thickness of any external reinforcing pad.
- **Normal to the shell surface (inward, for protruding nozzles):**
  $$L_I = \min\!\big(h,\; 2.5\,t,\; 2.5\,t_i\big)$$
  where $h$ is the inward projection length and $t_i$ is the corroded internal wall thickness.

### 3.2 Required and available areas (UG-37)

The total cross-sectional area of reinforcement **required** in the longitudinal plane of a cylindrical shell (where hoop stress governs) is:

$$A = d\,t_r\,F + 2\,t_n\,t_r\,F\,(1 - f_{r1})$$

where $F = 1.0$ for a plane parallel to the longitudinal axis of a cylinder, $t_r$ is the required seamless shell thickness ($E = 1.0$), and $f_{r1} = \min(1.0, S_n/S_v)$ is the strength-reduction factor when the nozzle material has a lower allowable stress than the shell (for set-on nozzles, $f_{r1} = 1.0$ if the nozzle does not extend through the shell).

> [!tip] Quick fact
> **Stress-reduction factors ($f_{r1}$ to $f_{r4}$).** When a nozzle or pad uses a weaker steel than the shell ($S_n < S_v$ or $S_p < S_v$), ASME UG-37 scales down its reinforcing credit by $f_{r2} = \min(1.0, S_n/S_v)$, $f_{r4} = \min(1.0, S_p/S_v)$, and $f_{r3} = \min(f_{r2}, f_{r4})$ for welds. If $S_n \ge S_v$, all factors equal $1.0$. *(ASME VIII-1, UG-37, p. 34)*

The **available** reinforcing areas inside the UG-40 limits are summed as $A_{\mathrm{avail}} = A_1 + A_2 + A_3 + A_{41} + A_{42} + A_{43} + A_5$:

1. **Excess thickness in vessel wall ($A_1$):**
   $$A_1 = \max\!\Big[d(E_1\,t - F\,t_r) - 2\,t_n(E_1\,t - F\,t_r)(1 - f_{r1}),\;\; 2(t + t_n)(E_1\,t - F\,t_r) - 2\,t_n(E_1\,t - F\,t_r)(1 - f_{r1}),\;\; 0\Big]$$
   where $E_1 = 1.0$ when the opening is in solid plate or a Category B butt weld (never multiply $E_1$ by the longitudinal seam efficiency unless the nozzle actually cuts a longitudinal weld).
2. **Excess thickness in outward nozzle wall ($A_2$):**
   $$A_2 = \min\!\Big[5\,(t_n - t_{rn})\,f_{r2}\,t,\;\; 2\,(t_n - t_{rn})\,(2.5\,t_n + t_e)\,f_{r2}\Big]$$
   (with $t_e = 0$ if there is no pad, and $t_{rn} = P\,R_n / (S_n - 0.6\,P)$).
3. **Inward nozzle projection ($A_3$):** $A_3 = \min(5\,t\,t_i\,f_{r2},\; 5\,t_i^2\,f_{r2},\; 2\,h\,t_i\,f_{r2})$ ($0$ for flush nozzles).
4. **Attachment welds ($A_{41}, A_{42}, A_{43}$):** For $45^\circ$ fillet welds of leg size $\ell$, cross-sectional area is $2 \times \frac{1}{2}\ell^2 = \ell^2$, scaled by the weld strength factor ($A_{41} = \ell_{41}^2 f_{r3}$ for nozzle-to-pad/shell outer fillet, $A_{42} = \ell_{42}^2 f_{r4}$ for pad-to-shell outer fillet, $A_{43} = \ell_{43}^2 f_{r2}$ for inner fillet).
5. **Reinforcing pad ($A_5$):**
   $$A_5 = (D_p - d - 2\,t_n)\,t_e\,f_{r4}$$
   where $D_p$ is the pad outside diameter (capped at $2\,L_{\mathrm{par}}$ if larger).

> [!example] Worked Example 2. Nozzle area replacement and reinforcing pad sizing (UG-37)
> **Problem.** Using the vessel and Schedule 60 NPS 12 nozzle from Worked Example 1 ($P = 1.50\text{ MPa}$, $R = 903.0\text{ mm}$, $S_v = 138\text{ MPa}$, $S_n = 118\text{ MPa}$, $C = 3.0\text{ mm}$, nozzle clear of seams $E_1 = 1.0$, flush inside $h = 0$), the shell has a nominal thickness of $16.0\text{ mm}$ ($t = 13.0\text{ mm}$ corroded). The nozzle-to-pad/shell fillet weld leg is $\ell_{41} = 10.0\text{ mm}$.
> (a) Check whether the opening is adequately reinforced without a pad.
> (b) If not, verify an SA-516 Gr. 70 ($S_p = 138\text{ MPa}$) reinforcing pad with $D_p = 460\text{ mm}$, $t_e = 16.0\text{ mm}$, and outer pad fillet leg $\ell_{42} = 12.0\text{ mm}$.
> *(Basis: ASME VIII-1 UG-37 and UG-40, corroded condition, $12.5\%$ pipe mill tolerance deducted from nozzle wall.)*
>
> **Step 1. Corroded dimensions and required thicknesses:**
> $$t_n = 0.875(14.27) - 3.0 = 12.49 - 3.0 = 9.49\text{ mm}$$
> $$d = OD - 2\,t_n = 323.85 - 2(9.49) = 304.88\text{ mm}, \qquad R_n = d/2 = 152.44\text{ mm}$$
> $$t_r = \frac{1.50(903.0)}{138(1.0) - 0.6(1.50)} = 9.88\text{ mm}, \qquad t_{rn} = \frac{1.50(152.44)}{118(1.0) - 0.6(1.50)} = 1.95\text{ mm}$$
>
> **Step 2. Strength reduction factors and required area $A$:**
> $$f_{r1} = f_{r2} = \frac{118}{138} = 0.8551, \qquad f_{r4} = 1.0, \qquad f_{r3} = \min(0.8551, 1.0) = 0.8551$$
> $$A = 304.88(9.88)(1.0) + 2(9.49)(9.88)(1.0)(1 - 0.8551) = 3012.2 + 27.2 = 3039.2\text{ mm}^2$$
>
> **Step 3. Check available area without a pad ($t_e = 0$):**
> $$A_1 = \max\!\big[304.88(13.0 - 9.88) - 2(9.49)(13.0 - 9.88)(1 - 0.8551),\;\; 2(13.0 + 9.49)(3.12) - 8.58\big] = 942.7\text{ mm}^2$$
> $$A_2 = \min\!\big[5(9.49 - 1.95)(0.8551)(13.0),\;\; 5(9.49 - 1.95)(0.8551)(9.49)\big] = \min(418.7,\; 305.5) = 305.5\text{ mm}^2$$
> $$A_{41} = (10.0)^2(0.8551) = 85.5\text{ mm}^2$$
> $$A_{\mathrm{avail,no\,pad}} = 942.7 + 305.5 + 85.5 = 1333.8\text{ mm}^2 < 3039.2\text{ mm}^2 \quad (\text{insufficient, } 43.9\%)$$
>
> **Step 4. Check UG-40 limit and available area with the $460 \times 16\text{ mm}$ pad:**
> $$L_{\mathrm{par}} = \max(304.88,\; 152.44 + 9.49 + 13.0) = 304.88\text{ mm} \implies 2\,L_{\mathrm{par}} = 609.75\text{ mm}$$
> Since $D_p = 460\text{ mm} \le 609.75\text{ mm}$, the entire pad width lies inside the reinforcement zone. With $t_e = 16.0\text{ mm}$:
> $$A_2 = \min\!\big[418.7,\;\; 2(9.49 - 1.95)(2.5 \times 9.49 + 16.0)(0.8551)\big] = \min(418.7,\; 512.0) = 418.7\text{ mm}^2$$
> $$A_{42} = (12.0)^2(1.0) = 144.0\text{ mm}^2$$
> $$A_5 = (460.0 - 304.88 - 2 \times 9.49)(16.0)(1.0) = (460.0 - 323.85)(16.0) = 2178.4\text{ mm}^2$$
> $$A_{\mathrm{avail}} = 942.7 + 418.7 + 85.5 + 144.0 + 2178.4 = 3769.4\text{ mm}^2 \ge 3039.2\text{ mm}^2 \quad (124.0\%)$$
>
> > [!success] Answer
> > (a) Without a pad, available area is **$1333.8\text{ mm}^2$**, which is insufficient ($3039.2\text{ mm}^2$ required).
> > (b) With the **$460 \times 16\text{ mm}$ SA-516 Gr. 70 pad**, total available area is **$3769.4\text{ mm}^2$** ($24.0\%$ margin), which satisfies UG-37.

## 4. Attachment weld strength paths (UG-41 and UW-15)

Adding a thick reinforcing pad on top of the shell does nothing if the attachment welds tear before the pad can pick up its share of the hoop load. ASME UG-41 treats the welds like links in a chain: you must prove that every possible fracture path through the nozzle and pad welds can carry the required reinforcement load $W$.

![[asme-nozzle-03-ug41-weld-paths.webp|480]]
*ASME UG-41 attachment weld strength paths (Path 1-1 and Path 2-2) across groove and fillet welds. (Adapted from ASME VIII-1 Fig. UG-41.1)*

Per ASME UW-15(c), the allowable stress in attachment welds (expressed as a fraction of the lesser allowable tensile stress $S$ of the joined parts) is:
- **Fillet weld in shear:** $S_{\text{fillet}} = 0.49\,S$ (applied over the full leg dimension $\ell$ along the half-circumference $\frac{\pi}{2}D$, because UW-15(c) already folds the $0.707$ throat factor from [[Welded Joints]] into the $0.49$ coefficient: $0.707 \times 0.70 \approx 0.49$).
- **Groove weld in tension:** $S_{\text{groove}} = 0.74\,S$ (applied over groove weld depth $t_w$ along $\frac{\pi}{2}D_{\text{OD}}$).
- **Nozzle wall in shear:** $S_{\text{shear}} = 0.70\,S_n$ (applied over corroded nozzle thickness $t_n$ along the mean nozzle half-circumference $\frac{\pi}{2}(OD - t_n)$).

For a pad-reinforced nozzle without inward projection, two primary load paths govern *(ASME VIII-1, UG-41(b))*:
1. **Path 1-1** (separates the pad and nozzle from the shell): resisted by the outer pad-to-shell fillet weld ($42$) plus nozzle-wall shear (or shell groove weld). Its capacity must reach $W_{\text{req}} = (A - A_1)\,S_v$.
2. **Path 2-2** (separates the nozzle neck from the shell and pad): resisted by the upper nozzle-to-pad fillet weld ($41$) plus the shell groove weld. Its capacity must reach $W_{\text{req}} = (A - A_1)\,S_v$.

> [!tip] Quick fact
> **Why UW-15(c) uses $0.49\,S$ on the weld leg.** In [[Welded Joints]], fillet strength is $0.707\,\ell \times \tau_{\text{allow}}$. ASME UW-15(c) sets $\tau_{\text{allow}} = 0.70\,S$ and multiplies $0.707 \times 0.70 = 0.495 \approx 0.49$, so you multiply $0.49\,S$ directly by the weld leg $\ell$ and half-circumference $\frac{\pi}{2}D$. *(ASME VIII-1, UW-15(c))*

> [!example] Worked Example 3. Checking attachment weld paths (UG-41)
> **Problem.** For the pad-reinforced nozzle in Worked Example 2 ($OD = 323.85\text{ mm}$, $D_p = 460\text{ mm}$, $t = 13.0\text{ mm}$, $t_n = 9.49\text{ mm}$, $S_v = 138\text{ MPa}$, $S_n = 118\text{ MPa}$, $A = 3039.2\text{ mm}^2$, $A_1 = 942.7\text{ mm}^2$), the nozzle is attached to the shell with a full-penetration groove weld ($t_w = t = 13.0\text{ mm}$), an upper nozzle-to-pad fillet ($\ell_{41} = 10.0\text{ mm}$), and an outer pad-to-shell fillet ($\ell_{42} = 12.0\text{ mm}$). Verify Paths 1-1 and 2-2 per UG-41. *(Basis: ASME VIII-1 UG-41 and UW-15(c).)*
>
> **Step 1. Required weld load $W_{\text{req}}$:**
> $$W_{\text{req}} = (A - A_1)\,S_v = (3039.2 - 942.7)\text{ mm}^2 \times 138\text{ N/mm}^2 = 289.3\text{ kN}$$
>
> **Step 2. Individual weld and wall capacities (half-circumference $\pi/2$):**
> $$F_{41} = \frac{\pi}{2}(323.85)(10.0)(0.49 \times 118) = 294.1\text{ kN}$$
> $$F_{42} = \frac{\pi}{2}(460.0)(12.0)(0.49 \times 138) = 586.3\text{ kN}$$
> $$F_{\text{groove}} = \frac{\pi}{2}(323.85)(13.0)(0.74 \times 118) = 577.5\text{ kN}$$
> $$F_{\text{nozzle shear}} = \frac{\pi}{2}(323.85 - 9.49)(9.49)(0.70 \times 118) = 386.9\text{ kN}$$
>
> **Step 3. Check Path 1-1 and Path 2-2 capacities:**
> $$W_{1\text{-}1} = F_{42} + F_{\text{nozzle shear}} = 586.3 + 386.9 = 973.2\text{ kN} \ge 289.3\text{ kN} \quad (\text{PASS})$$
> $$W_{2\text{-}2} = F_{41} + F_{\text{groove}} = 294.1 + 577.5 = 871.6\text{ kN} \ge 289.3\text{ kN} \quad (\text{PASS})$$
>
> > [!success] Answer
> > Both **Path 1-1 ($973.2\text{ kN}$)** and **Path 2-2 ($871.6\text{ kN}$)** exceed the required load of **$289.3\text{ kN}$**, so the attachment welds pass UG-41.

## 5. Horizontal vessel saddle supports and Zick analysis

Large horizontal storage drums and heat exchangers rest on two steel or concrete saddle cradles rather than hanging from lugs. A horizontal cylinder behaves like a hollow thin-walled beam spanning between the two saddles, yet right over each saddle horn the concentrated upward reaction $Q$ tries to crush and flatten the circular cross-section into an oval. In 1951, L. P. Zick published the semi-empirical stress equations adopted across ASME Section VIII Division 1 (Appendix G) and industrial design manuals to evaluate both behaviors without finite-element modeling.

![[asme-saddle-01-zick-geometry-loads.webp|480]]
*Horizontal cylindrical vessel on two saddle supports showing Zick geometry ($L, R, H, A, Q$) and the longitudinal bending moment diagram ($M_1, M_2$). (Adapted from Zick 1971 and Moss Ch. 3)*

> [!info] Zick saddle analysis
> **Zick analysis** is the standard engineering method for computing longitudinal bending, tangential shear, and circumferential ring stresses in a horizontal cylindrical pressure vessel supported on two symmetric saddles. *(Zick 1971, pp. 959-970; Moss Ch. 3, p. 139)*

Three geometric rules govern saddle placement before any stress equation is evaluated *(Zick 1971, p. 960; Megyesy, p. 94)*:
1. **Use two saddles only:** Adding a third middle saddle creates a statically indeterminate beam where slight foundation settlement can overload one cradle.
2. **Saddle overhang $A \le 0.2\,L$ (ideally $A \le 0.5\,R$ when heads are used as stiffeners):** Placing saddles near the vessel heads ($A \le 0.5\,R$) lets the stiff dished head prevent the cylindrical shell from ovaling. When $A > 0.5\,R$, the cylindrical shell must resist ovaling by itself unless stiffening rings are added.
3. **Minimum saddle contact angle $\theta \ge 120^\circ$:** Angles below $120^\circ$ concentrate the reaction $Q$ over a narrow bottom arc. That concentration spikes circumferential horn bending ($S_4$) and shear ($S_2$). Increasing $\theta$ to $150^\circ$ reduces local shell stresses when a vessel is close to its limit.

> [!tip] Quick fact
> **Effective shell bearing width ($b_{\text{eff}}$).** Even though the physical saddle plate has width $b$, shell flexural rigidity spreads the bearing load across an effective axial width of $b_{\text{eff}} = b + 1.56\sqrt{R\,t_s}$ when computing circumferential stresses ($S_4$ and $S_5$). *(Zick 1971, pp. 959-970; Moss Ch. 3, p. 139)*

## 6. Zick stress checks and stiffening rings

Each saddle reaction $Q$ (half of the total operating or hydrotest weight, $Q = W/2$) produces four distinct stress checks in an unstiffened cylindrical shell of corroded radius $R$, corroded thickness $t_s$, and tangent-to-tangent length $L$ with head depth $H$.

![[asme-saddle-02-zick-stresses-stiffener.webp|480]]
*Cross-section at the saddle support showing contact angle $\theta$, horn bending ($S_4$), bottom compression ($S_5$), and an optional internal stiffening ring. (Adapted from Zick 1971 and Moss Ch. 3)*

| Saddle Angle $\theta$ | $K_1$ | $K_2$ | $K_3$ | $K_4$ | $K_5$ | $K_7$ | $K_8$ | $K_9$ |
|---|---|---|---|---|---|---|---|---|
| $120^\circ$ | $0.335$ | $1.171$ | $0.880$ | $0.401$ | $0.760$ | $0.603$ | $0.340$ | $0.053$ |
| $150^\circ$ | $0.518$ | $0.781$ | $0.466$ | $0.278$ | $0.669$ | $0.894$ | $0.298$ | $0.031$ |

*Table 1. Zick stress coefficients for unstiffened shells at $\theta = 120^\circ$ and $\theta = 150^\circ$ ($K_6$ varies with $A/R$: for $\theta = 120^\circ$, $K_6 \approx 0.013$ at $A/R = 0.5$ and $0.053$ at $A/R \ge 1.0$). (Moss Ch. 3; Megyesy)*

### 6.1 Longitudinal bending stress ($S_1$)

Treating the vessel as a uniformly loaded beam with overhanging ends gives bending moments $M_1$ over each saddle and $M_2$ at midspan:

$$M_1 = -Q\,A\!\left[1 - \frac{1 - \frac{A}{L} + \frac{R^2 - H^2}{2\,A\,L}}{1 + \frac{4\,H}{3\,L}}\right], \qquad M_2 = \frac{Q\,L}{4}\!\left[\frac{1 + \frac{2(R^2 - H^2)}{L^2}}{1 + \frac{4\,H}{3\,L}} - \frac{4\,A}{L}\right]$$

For an unstiffened shell, ovaling reduces the effective section modulus over the saddle, so $K_1$ (top tension) and $K_7$ (bottom compression) replace $\pi$:

$$S_{1,\text{saddle,top}} = \frac{|M_1|}{K_1\,R^2\,t_s}, \qquad S_{1,\text{saddle,bot}} = \frac{|M_1|}{K_7\,R^2\,t_s}, \qquad S_{1,\text{midspan}} = \frac{M_2}{\pi\,R^2\,t_s}$$

Add the longitudinal pressure tension $S_p = P\,R/(2\,t_s)$ to tensile bending stresses: total tension must not exceed $S_a\,E_{\text{girth}}$. Under empty or unpressurized conditions ($P = 0$), compressive bending stress must not exceed the ASME external-pressure buckling limit (or $S_a$).

### 6.2 Tangential shear stress ($S_2$)

When saddles are placed away from the heads ($A > 0.5\,R$) and the shell is unstiffened, the maximum tangential shear stress in the shell near the saddle horn is:

$$S_2 = \frac{K_2\,Q}{R\,t_s}\left(\frac{L - 2\,A}{L + \frac{4}{3}\,H}\right) \le 0.8\,S_a$$

When saddles sit close to the heads ($A \le 0.5\,R$), the head shares the shear load: $S_2 = K_3\,Q/(R\,t_s)$ in the shell and $K_3\,Q/(R\,t_h)$ in the head.

### 6.3 Circumferential horn bending ($S_4$) and bottom compression ($S_5$)

At the saddle horn ($\pm\theta/2$ from bottom dead center), local circumferential bending combines with membrane compression. For long vessels ($L \ge 8\,R$) without stiffening rings:

$$S_4 = -\frac{Q}{4\,t_s\,(b + 1.56\sqrt{R\,t_s})} - \frac{3\,K_6\,Q}{2\,t_s^2}, \qquad |S_4| \le 1.5\,S_a$$

(For shorter vessels with $L < 8\,R$, replace the factor $3/2$ in the second term with $12\,R/L$.) At the bottom of the shell directly over the saddle, circumferential bearing compression is:

$$S_5 = -\frac{K_5\,Q}{t_s\,(b + 1.56\sqrt{R\,t_s})}, \qquad |S_5| \le 0.5\,S_y$$

> [!tip] Quick fact
> **When a stiffening ring or wear plate is needed.** If $|S_4|$ exceeds $1.5\,S_a$ or $|S_5|$ exceeds $0.5\,S_y$, you can add a **wear plate** welded to the shell (which increases effective $t_s$ locally for $S_4$ and $S_5$) or weld an internal/external **stiffening ring** in the plane of the saddle (which restores circularity so the full $\pi\,R^2\,t_s$ section modulus applies to $M_1$). *(Zick 1971, pp. 959-970; Moss Ch. 3, p. 139)*

> [!example] Worked Example 4. Zick analysis of a horizontal pressure vessel
> **Problem.** A horizontal SA-516 Gr. 70 drum ($S_a = 138\text{ MPa}$, $S_y = 260\text{ MPa}$, girth weld efficiency $E_{\text{girth}} = 0.85$) has corroded inside radius $R = 1200\text{ mm}$, tangent-to-tangent length $L = 9600\text{ mm}$, 2:1 ellipsoidal heads ($H = R/2 = 600\text{ mm}$), corroded shell thickness $t_s = 14.0\text{ mm}$, and internal design pressure $P = 1.20\text{ MPa}$. Total operating weight is $480\text{ kN}$ ($Q = 240\text{ kN}$ per saddle). The two saddles have $\theta = 120^\circ$, width $b = 250\text{ mm}$, and overhang $A = 1200\text{ mm}$ ($A/R = 1.0 > 0.5$, $L = 8\,R$, $K_6 = 0.053$). Check longitudinal bending, tangential shear, horn bending, and bottom compression. *(Basis: Zick 1971 unstiffened shell in operating condition.)*
>
> **Step 1. Longitudinal bending moments ($M_1, M_2$) and pressure stress ($S_p$):**
> $$1 + \frac{4\,H}{3\,L} = 1 + \frac{4(600)}{3(9600)} = 1.0833$$
> $$M_1 = -240(1.20)\left[1 - \frac{1 - \frac{1200}{9600} + \frac{1200^2 - 600^2}{2(1200)(9600)}}{1.0833}\right] = -288.0\left[1 - \frac{0.9219}{1.0833}\right] = -42.92\text{ kN}\cdot\text{m}$$
> $$M_2 = \frac{240(9.60)}{4}\left[\frac{1 + \frac{2(1200^2 - 600^2)}{9600^2}}{1.0833} - \frac{4(1200)}{9600}\right] = 576.0\left[\frac{1.0234}{1.0833} - 0.500\right] = 256.15\text{ kN}\cdot\text{m}$$
> $$S_p = \frac{P\,R}{2\,t_s} = \frac{1.20(1200)}{2(14.0)} = 51.43\text{ MPa}$$
>
> **Step 2. Longitudinal bending stresses ($S_1$):**
> $$S_{1,\text{saddle,top}} = \frac{42.92 \times 10^6}{0.335(1200)^2(14.0)} = 6.36\text{ MPa} \implies S_{\text{total,saddle}} = 51.43 + 6.36 = 57.78\text{ MPa} \le 138(0.85) = 117.3\text{ MPa} \quad (\text{PASS})$$
> $$S_{1,\text{midspan}} = \frac{256.15 \times 10^6}{\pi(1200)^2(14.0)} = 4.04\text{ MPa} \implies S_{\text{total,mid}} = 51.43 + 4.04 = 55.47\text{ MPa} \le 117.3\text{ MPa} \quad (\text{PASS})$$
>
> **Step 3. Tangential shear stress ($S_2$, since $A > 0.5\,R$):**
> $$S_2 = \frac{1.171(240{,}000)}{1200(14.0)}\left(\frac{9600 - 2400}{9600 + \frac{4}{3}(600)}\right) = 16.73\left(\frac{7200}{10{,}400}\right) = 11.58\text{ MPa} \le 0.8(138) = 110.4\text{ MPa} \quad (\text{PASS})$$
>
> **Step 4. Circumferential horn bending ($S_4$) and bottom compression ($S_5$):**
> $$b_{\text{eff}} = 250 + 1.56\sqrt{1200(14.0)} = 250 + 202.2 = 452.2\text{ mm}$$
> $$|S_4| = \frac{240{,}000}{4(14.0)(452.2)} + \frac{3(0.053)(240{,}000)}{2(14.0)^2} = 9.48 + 97.35 = 106.82\text{ MPa} \le 1.5(138) = 207.0\text{ MPa} \quad (\text{PASS})$$
> $$|S_5| = \frac{0.760(240{,}000)}{14.0(452.2)} = 28.81\text{ MPa} \le 0.5(260) = 130.0\text{ MPa} \quad (\text{PASS})$$
>
> > [!success] Answer
> > All four Zick stress checks pass without a wear plate or stiffening ring: longitudinal tension **$57.78\text{ MPa}$** ($\le 117.3\text{ MPa}$), tangential shear **$11.58\text{ MPa}$** ($\le 110.4\text{ MPa}$), horn bending **$106.82\text{ MPa}$** ($\le 207.0\text{ MPa}$), and bottom compression **$28.81\text{ MPa}$** ($\le 130.0\text{ MPa}$).

## 7. Self-checks

> [!question]- 1. Why does ASME UG-37 use $E = 1.0$ inside $t_r$ even when the vessel shell has a longitudinal weld efficiency $E = 0.85$?
> > [!success]- Answer
> > If the nozzle sits in solid plate away from any longitudinal weld seam ($E_1 = 1.0$), the shell material at the hole has full $100\%$ plate strength, so the required replacement area is $d\,t_r$ based on seamless thickness $t_r$ ($E = 1.0$). The actual shell thickness $t$ was already sized using $E = 0.85$, which leaves $(t - t_r)$ of extra thickness in the solid plate as free reinforcement ($A_1$).

> [!question]- 2. A designer specifies Schedule 40 pipe ($t_{\text{nom}} = 9.53\text{ mm}$) for an NPS 12 nozzle because $t_a = 4.99\text{ mm}$ for internal pressure. Why does UG-45 reject it?
> > [!success]- Answer
> > UG-45 enforces a structural minimum $t_b = \min[t_{b3}, \max(t_{b1}, t_{b2})] = 11.33\text{ mm}$ to resist external piping loads and handling. After deducting the $12.5\%$ pipe mill under-tolerance, Schedule 40 has only $0.875 \times 9.53 = 8.34\text{ mm} < 11.33\text{ mm}$.

> [!question]- 3. What happens if a reinforcing pad is made with $D_p = 700\text{ mm}$ when $2\,L_{\mathrm{par}} = 610\text{ mm}$?
> > [!success]- Answer
> > Only the portion of the pad inside the UG-40 parallel limit ($2\,L_{\mathrm{par}} = 610\text{ mm}$) contributes to $A_5$. Any pad metal beyond $L_{\mathrm{par}}$ from the nozzle centerline is ignored in the area balance.

> [!question]- 4. Why does a $120^\circ$ saddle give much higher horn bending ($S_4$) than a $150^\circ$ saddle?
> > [!success]- Answer
> > A smaller contact angle concentrates the upward reaction $Q$ over a narrower arc and increases the bending moment arm at the saddle tips. Widening the saddle to $150^\circ$ distributes $Q$ higher up the vessel flanks and lowers the circumferential coefficient $K_6$.

> [!question]- 5. Why is the longitudinal bending stress over an unstiffened saddle computed with $K_1 = 0.335$ instead of $\pi$?
> > [!success]- Answer
> > Under localized saddle bearing, the bottom of an unstiffened thin cylinder flattens slightly, shedding load away from the bottom fibers and forcing the upper crown to carry disproportionately higher bending stress. Using $K_1 = 0.335$ instead of $\pi$ reduces the effective section modulus to reflect that ovaling.

> [!question]- 6. Under which condition should a designer check the empty vessel ($P = 0$) in Zick analysis?
> > [!success]- Answer
> > Internal pressure $P$ creates axial tension $P\,R/(2\,t_s)$ that offsets longitudinal compressive bending stress at midspan top and saddle bottom. During hydrotest or unpressurized operation ($P = 0$), compressive bending stress reaches its maximum and must be checked against local shell buckling.

## Board-Exam Solving Guide (Under 3 Minutes)

**Pattern 1. UG-45 minimum nozzle neck thickness**
- **Spot it:** "nozzle neck thickness", "UG-45", "schedule pipe", "mill tolerance $12.5\%$".
- **3-Minute Steps:** 1) Compute shell $t_{b1} = P\,R/(S_v\,E - 0.6\,P) + C$ with $E = 1.0$. 2) Find $t_b = \min(t_{b3}, t_{b1})$ using Table UG-45 standard-wall thickness plus $C$. 3) Compute nozzle pressure thickness $t_a$ plus $C$. 4) Require $0.875\,t_{\text{nom}} \ge \max(t_a, t_b)$.
- **Traps & conventions:** Forgetting to multiply nominal pipe wall by $0.875$; forgetting to add $C$ to $R_{\text{new}}$ before finding $t_{b1}$.
- **Sanity check:** Required $t_{\text{UG-45}}$ must always be at least $t_a$, and never exceeds the standard-wall floor $t_{b3}$ unless $t_a$ itself exceeds $t_{b3}$.

**Pattern 2. UG-37 area replacement and pad sizing**
- **Spot it:** "reinforcing pad", "area replacement", "UG-37", "UG-40", "$A_1, A_2, A_5$".
- **3-Minute Steps:** 1) Convert all dimensions to corroded values ($t = t_{\text{nom}} - C$, $t_n = 0.875\,t_{n,\text{nom}} - C$, $d = OD - 2\,t_n$). 2) Compute $t_r$ ($E = 1.0$) and $A = d\,t_r + 2\,t_n\,t_r(1 - f_{r1})$. 3) Sum $A_1 + A_2 + A_{41}$. 4) Size pad area $A_5 = (D_p - OD)\,t_e\,f_{r4}$ to cover $A - (A_1 + A_2 + A_{41})$ while keeping $D_p \le 2\,L_{\mathrm{par}}$.
- **Traps & conventions:** Using $E = 0.85$ in $t_r$ instead of $1.0$; forgetting $f_{r1}, f_{r2}$ when $S_n < S_v$; forgetting to subtract $2\,t_n$ from $D_p - d$ (which equals $D_p - OD$).
- **Sanity check:** For a typical pad-reinforced nozzle in a thin shell, $A_5$ supplies $50\%$ to $75\%$ of the required reinforcement area.

**Pattern 3. UG-41 weld load path verification**
- **Spot it:** "weld strength path", "UG-41", "UW-15", "fillet leg", "groove weld".
- **3-Minute Steps:** 1) Find required weld load $W_{\text{req}} = (A - A_1)\,S_v$. 2) Compute half-circumference weld capacities using $0.49\,S$ for fillet legs, $0.74\,S$ for groove depth, and $0.70\,S_n$ for nozzle shear. 3) Verify both Path 1-1 ($F_{42} + F_{\text{nozzle shear}}$) and Path 2-2 ($F_{41} + F_{\text{groove}}$) exceed $W_{\text{req}}$.
- **Traps & conventions:** Multiplying fillet capacity by $0.707$ on top of $0.49\,S$ (double-counting the throat factor); using full circumference $\pi\,D$ instead of half-circumference $\frac{\pi}{2}D$.
- **Sanity check:** Full-penetration groove welds combined with $10\text{ mm}$ to $12\text{ mm}$ fillets routinely give $2\times$ to $3\times$ the required load $W_{\text{req}}$.

**Pattern 4. Zick saddle support stress checks**
- **Spot it:** "horizontal vessel", "saddle support", "Zick analysis", "contact angle $120^\circ$", "horn bending".
- **3-Minute Steps:** 1) Find $Q = W/2$, check $A > 0.5\,R$ vs. $A \le 0.5\,R$. 2) Compute $M_1, M_2$ and add $P\,R/(2\,t_s)$ to tensile $S_1$. 3) Compute tangential shear $S_2$ ($\le 0.8\,S_a$). 4) Compute $b_{\text{eff}} = b + 1.56\sqrt{R\,t_s}$, then check horn bending $|S_4|$ ($\le 1.5\,S_a$) and bottom compression $|S_5|$ ($\le 0.5\,S_y$).
- **Traps & conventions:** Using $\pi$ instead of $K_1$ at an unstiffened saddle; forgetting $L < 8\,R$ adjustment ($12\,R/L$ instead of $3/2$) in $S_4$; omitting $P\,R/(2\,t_s)$ in longitudinal tension.
- **Sanity check:** Horn bending $|S_4|$ is almost always the highest stress on an unstiffened horizontal drum and governs whether a wear plate or stiffening ring is needed.

## Appendix A. Formula sheet

| Quantity | Formula |
|---|---|
| UG-45 minimum nozzle neck thickness | $t_{\text{UG-45}} = \max(t_a,\; t_b)$, $t_b = \min[t_{b3},\; \max(t_{b1}, t_{b2})]$ |
| Pipe available thickness (mill tolerance) | $t_{\text{avail}} = 0.875\,t_{\text{nom}}$ (corroded: $0.875\,t_{\text{nom}} - C$) |
| UG-40 parallel limit (half-width) | $L_{\mathrm{par}} = \max(d,\; R_n + t_n + t)$ |
| UG-40 outward normal limit | $L_H = \min(2.5\,t,\; 2.5\,t_n + t_e)$ |
| UG-37 required area (cylinder, $F = 1$) | $A = d\,t_r\,F + 2\,t_n\,t_r\,F\,(1 - f_{r1})$ |
| UG-37 excess shell area $A_1$ | $\max[d(E_1 t - F t_r) - 2t_n(E_1 t - F t_r)(1 - f_{r1}),\; 2(t+t_n)(E_1 t - F t_r) - 2t_n(E_1 t - F t_r)(1 - f_{r1}),\; 0]$ |
| UG-37 excess nozzle neck area $A_2$ | $\min[5(t_n - t_{rn})f_{r2}t,\; 2(t_n - t_{rn})(2.5t_n + t_e)f_{r2}]$ |
| UG-37 pad area $A_5$ | $A_5 = (D_p - d - 2\,t_n)\,t_e\,f_{r4}$ |
| UW-15(c) weld allowable stresses | Fillet shear: $0.49\,S$; groove tension: $0.74\,S$; nozzle shear: $0.70\,S_n$ |
| UG-41 required weld load | $W_{\text{req}} = (A - A_1)\,S_v$ |
| Zick saddle moment $M_1$ (at saddle) | $M_1 = -Q\,A\left[1 - \frac{1 - A/L + (R^2 - H^2)/(2AL)}{1 + 4H/(3L)}\right]$ |
| Zick midspan moment $M_2$ | $M_2 = \frac{Q\,L}{4}\left[\frac{1 + 2(R^2 - H^2)/L^2}{1 + 4H/(3L)} - \frac{4A}{L}\right]$ |
| Zick longitudinal bending at saddle | $S_{1,\text{top}} = |M_1|/(K_1 R^2 t_s)$, $S_{1,\text{bot}} = |M_1|/(K_7 R^2 t_s)$ |
| Zick tangential shear ($A > 0.5\,R$) | $S_2 = \frac{K_2\,Q}{R\,t_s}\left(\frac{L - 2A}{L + 4H/3}\right) \le 0.8\,S_a$ |
| Zick effective bearing width | $b_{\text{eff}} = b + 1.56\sqrt{R\,t_s}$ |
| Zick horn bending ($L \ge 8\,R$) | $S_4 = -\frac{Q}{4\,t_s\,b_{\text{eff}}} - \frac{3\,K_6\,Q}{2\,t_s^2}$ ($|S_4| \le 1.5\,S_a$) |
| Zick bottom compression | $S_5 = -\frac{K_5\,Q}{t_s\,b_{\text{eff}}}$ ($|S_5| \le 0.5\,S_y$) |

## Appendix B. Board traps

1. **Corroded vs. new dimensions in UG-37:** Always add $C$ to inside radius $R$ and subtract $C$ from shell and nozzle wall thicknesses (including any pad) before running area replacement.
2. **Pipe $-12.5\%$ mill tolerance:** Standard seamless/welded pipe uses $0.875\,t_{\text{nom}}$ for both UG-45 and UG-37, whereas rolled plate ($t, t_e$) uses nominal thickness minus $C$ (plate under-tolerance is covered by UG-16(c)).
3. **Using $E = 0.85$ inside $t_r$:** Even if the shell has a spot-radiographed longitudinal seam ($E = 0.85$), $t_r$ in UG-37 is always computed with $E = 1.0$.
4. **Double-counting $0.707$ in UW-15(c) welds:** UW-15(c) sets fillet shear stress to $0.49\,S$ on the weld **leg** $\ell$, not on the $0.707\,\ell$ throat.
5. **Half-circumference vs. full circumference in UG-41:** Weld path loads act on one half of the nozzle opening ($\frac{\pi}{2}D$) because $A$ is a single-plane cross-section.
6. **Reinforcing pad diameter cap:** If $D_p > 2\,L_{\mathrm{par}}$, cap the effective pad OD at $2\,L_{\mathrm{par}}$ when computing $A_5$.
7. **Three saddles on a horizontal vessel:** Avoid three-saddle supports in Zick design because differential settlement makes reactions unpredictable.
8. **Saddle angle below $120^\circ$:** Zick coefficients degrade sharply below $120^\circ$; standard industrial practice sets $\theta = 120^\circ$ minimum.
9. **Omitting $P\,R/(2\,t_s)$ in longitudinal stress:** Operating tension combines $S_{1}$ bending with axial pressure tension $P\,R/(2\,t_s)$, whereas empty compression checks use $P = 0$.
10. **Short-vessel $S_4$ factor ($L < 8\,R$):** When $L < 8\,R$, replace $3/2$ in the second term of $S_4$ with $12\,R/L$.

## Appendix C. Source index

### 1. Authoritative references

| Source | Section / Clause | Pack section |
|---|---|---|
| ASME BPVC Section VIII Div. 1, UG-36(c)(3) | Opening exemption thresholds ($89\text{ mm}$ and $60\text{ mm}$) | 1 |
| ASME BPVC Section VIII Div. 1, UG-45 & UG-16(d) | Minimum nozzle neck thickness and $12.5\%$ pipe mill tolerance | 2 |
| ASME BPVC Section VIII Div. 1, UG-37 & UG-40 | Area replacement equations, strength factors, and reinforcement limits | 3 |
| ASME BPVC Section VIII Div. 1, UG-41 & UW-15(c) | Attachment weld strength paths and allowable weld stresses | 4 |
| L. P. Zick (1951, 1971 reprint); Moss Ch. 3; Megyesy | Horizontal vessel saddle geometry, $K_1$–$K_9$ constants, $S_1$–$S_5$ stresses, stiffening rings | 5, 6 |

### 2. Figure list (`.webp` in `Images/`)

| File | Source / basis | Pack section |
|---|---|---|
| `asme-nozzle-00-ug45-neck-thickness.webp` | Decision logic for minimum nozzle neck thickness $t_{\text{UG-45}}$ | 2 |
| `asme-nozzle-01-opening-stress-concentration.webp` | Schematic of hoop stress flow around circular cutout and UG-37 balance | 1 |
| `asme-nozzle-02-ug37-limits-areas.webp` | Cross-section of radial nozzle with pad per ASME Fig. UG-37.1 and UG-40 | 3 |
| `asme-nozzle-03-ug41-weld-paths.webp` | Half-section of attachment weld failure paths (Path 1-1 and Path 2-2) per UG-41 | 4 |
| `asme-saddle-01-zick-geometry-loads.webp` | Horizontal vessel on two saddles ($L, R, H, A, Q$) and bending moment diagram | 5 |
| `asme-saddle-02-zick-stresses-stiffener.webp` | Cross-section showing saddle contact angle $\theta$, $S_4$, $S_5$, and stiffening ring | 6 |
