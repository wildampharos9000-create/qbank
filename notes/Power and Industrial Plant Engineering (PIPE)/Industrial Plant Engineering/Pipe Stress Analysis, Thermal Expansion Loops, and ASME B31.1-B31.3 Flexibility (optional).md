---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Steam distribution, piping & steam traps"
subtopic:
  - "Pipes & fittings"
  - "Pipe stress analysis & thermal flexibility"
  - "Expansion loops & pipe supports"
concepts:
  - Primary (load-controlled) vs. secondary (displacement-controlled) stresses and shakedown
  - Free thermal expansion, restrained axial thermal stress, and anchor thrust
  - ASME B31.1 and ASME B31.3 sustained, occasional, and displacement stress range equations
  - Basic and liberal allowable displacement stress range SA and stress range reduction factor f
  - Karman elbow ovalization, flexibility characteristic h, flexibility factor k, and SIFs ii and io
  - ASME B31.1 and B31.3 formal flexibility screening criterion DY/(L-U)^2
  - Guided cantilever method for L-bends, Z-offsets, and symmetric U-shaped expansion loops
  - Cold spring rules and bellows expansion joint pressure thrust
  - Pipe support types, continuous support span limits (2.5 mm sag vs. bending stress), variable and constant spring hangers (25% variability), and equipment nozzle load standards
sources:
  - "ASME B31.1, Power Piping (ASME Code for Pressure Piping, B31), Paras. 102.3, 104.8, 119, 121.5, and Mandatory Appendix D"
  - "ASME B31.3, Process Piping (ASME Code for Pressure Piping, B31), Paras. 302.3.5, 319.4, 320.2, Appendix C, and Appendix D Table D300"
  - "ASME B31J, Stress Intensification Factors (i-Factors), Flexibility Factors (k-Factors), and Their Determination for Metallic Piping Components"
  - "M. W. Kellogg Company, Design of Piping Systems, revised 2nd ed., John Wiley & Sons (1956), Ch. 2-4"
  - "Nayyar, M. L. (ed.), Piping Handbook, 7th ed., McGraw-Hill (2000), Part B Ch. B4 (Stress Analysis of Piping Systems)"
  - "Peng, L. C., and Peng, T. L., Pipe Stress Engineering, ASME Press (2009), Ch. 1-6"
  - "Markl, A. R. C., Fatigue Tests of Piping Components, Transactions of the ASME, Vol. 74 (1952), pp. 287-303"
status: unread
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - reading-pack
  - optional
  - pipe-stress-analysis
  - thermal-expansion-loops
  - asme-b31-1
  - asme-b31-3
semester: 4th Year - 2nd Semester
needs:
  - "[[Piping Systems]]"
  - "[[Combined Loadings and Thin-Walled Pressure Vessels]]"
---

# Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional)

> [!abstract] Overview
> - **Section 1 (Thermal growth and stress categories):** why pipes fail differently under load-controlled (primary) loads and displacement-controlled (secondary) thermal expansion, how elastic-plastic shakedown works, and how to compute free growth and restrained anchor thrust (Worked Example 1).
> - **Section 2 (ASME B31.1 and B31.3 code equations):** sustained longitudinal stress $S_L$, occasional stress limits, displacement stress range $S_E$, basic and liberal allowable stress range $S_A$, cyclic reduction factor $f$, and the structural differences between Power Piping (B31.1) and Process Piping (B31.3) (Worked Example 2).
> - **Section 3 (Elbow flexibility and stress intensification):** Karman ovalization in curved pipe bends, flexibility characteristic $h$, flexibility factor $k$, in-plane and out-of-plane stress intensification factors ($i_i$, $i_o$), and how schedule selection trades stiffness against local stress (Worked Example 3).
> - **Section 4 (Flexibility screening and expansion loops):** the ASME B31.1/B31.3 formal flexibility screening formula, the Kellogg guided-cantilever method for L-bends and symmetric U-loops, cold spring rules, and bellows pressure thrust (Worked Examples 4 and 5).
> - **Section 5 (Pipe supports, spans, spring hangers, and nozzle loads):** restraint degrees of freedom, continuous-span sag and weight-stress limits, variable versus constant spring hanger sizing at the 25 % variability cap, and equipment nozzle standards (Worked Examples 6 and 7).
> - **Section 6, Solving Guide, and Appendices:** six self-check questions, a 3-minute solving guide, and Appendices A to C (formula sheet, board traps, and source index).

**Sources.** Piping code rules follow **ASME B31.1** (*Power Piping*) and **ASME B31.3** (*Process Piping*), supplemented by **ASME B31J** for modern experimentally validated stress intensification and flexibility factors. Thermal flexibility theory and guided-cantilever sizing follow **M. W. Kellogg** (*Design of Piping Systems*, 2nd ed., Ch. 2 to 4), **Peng & Peng** (*Pipe Stress Engineering*, ASME Press, 2009), **Nayyar** (*Piping Handbook*, 7th ed., Ch. B4), and **Markl** (*Trans. ASME*, 1952). Pipe dimensions follow ASME B36.10M as tabulated in [[Piping Systems]].

**How to read this pack.** Sections 1 and 2 establish the stress-category framework and ASME B31.1/B31.3 code equations. Section 3 explains why elbows govern both flexibility and fatigue failure. Section 4 translates beam bending into practical expansion-loop sizing, and Section 5 connects pipe flexibility to supports, spring hangers, and rotating-equipment nozzles. Work the seven examples in order, then review the 3-Minute Solving Guide and Appendix A.

**Assumed background.** Nominal pipe size (NPS), schedules, corrosion allowance $C$, and hoop wall-thickness sizing ($t_m = PD/(2S + 2yP) + C$) are established in [[Piping Systems]] (Sections 1, 4, and 7). Thin-walled pressure-vessel hoop and longitudinal stresses ($\sigma_h = pr/t$, $\sigma_L = pr/(2t)$), combined bending plus torsion, and stress superposition sit in [[Combined Loadings and Thin-Walled Pressure Vessels]] (Sections 1, 2, and 7). Beam deflection and flexure mechanics come from [[Bending]].

**Notation.** $D$ is pipe outside diameter (mm), $t$ is nominal wall thickness (mm), $c$ is corrosion/mechanical allowance (mm), $d_i$ is inside diameter (mm), $r_2 = (D - t)/2$ is mean radius (mm), $A$ is pipe metal cross-sectional area ($\text{mm}^2$), $I$ is area moment of inertia ($\text{mm}^4$), and $Z = I/(D/2)$ is section modulus ($\text{mm}^3$). $P$ is internal design gauge pressure (MPa), $E_c$ and $E_h$ are cold and hot elastic moduli (GPa or MPa), $\alpha$ is mean coefficient of thermal expansion ($1/^\circ\text{C}$), and $S_c$ and $S_h$ are basic allowable stresses at minimum (cold) and maximum (hot) temperatures (MPa).

## 1. Why pipes fail: primary, secondary, and peak stresses

A high-pressure steam main leaves a boiler superheater header at 300 °C, runs 45 m along a steel pipe rack, and bolts onto the inlet nozzle of a steam turbine. At installation the steel sits at 25 °C; during startup the metal heats by 275 °C and tries to grow by nearly 160 mm. If the pipe were routed straight between two rigid anchors with no bends or loops, it could not expand. Instead, the wall would build up compressive stress well past the yield strength of carbon steel and push on the anchors with hundreds of metric tons of force and can crack the turbine casing or buckle the pipe rack.

Before writing a single ASME code equation, you must separate loads into two physical families that behave completely differently when the steel begins to yield *(ASME B31.3, Para. 302.3; Peng & Peng, Ch. 1)*.

> [!info] Primary (load-controlled) stress
> **Primary stress** is normal or shear stress developed by an imposed external force or internal pressure necessary to satisfy static equilibrium (internal pressure, pipe and fluid dead weight, wind, earthquake).
>
> Primary stresses are **not self-limiting**: if a primary stress exceeds yield across the full cross-section, the load does not drop, and the pipe suffers gross plastic collapse or rupture.
>
> Code limit: kept strictly below the material yield and ultimate limits ($S_L \le S_h$ for sustained loads; $S_L + S_{\text{occ}} \le k S_h$ for occasional loads).
>
> *(ASME B31.1, Para. 104.8; ASME B31.3, Para. 302.3.5)*

> [!info] Secondary (displacement-controlled) stress
> **Secondary stress** is stress developed by self-constraint of a structure or constraint of adjacent parts against a fixed deformation (thermal expansion or contraction, anchor movement, differential settlement).
>
> Secondary stresses are **self-limiting**: localized yielding or plastic flow relieves the locked-in strain, so a single cycle of thermal overload does not cause plastic collapse. Instead, repeated heating and cooling cycles cause **low-cycle fatigue cracking**.
>
> Code limit: evaluated as a **stress range** ($S_E \le S_A$) rather than a one-time peak stress.
>
> *(ASME B31.3, Para. 319.2; Peng & Peng, Ch. 2)*

A third category, **peak stress**, is a highly localized stress spike at a weld toe, notch, or sharp fillet that causes no noticeable distortion of the pipe but initiates fatigue cracks under cycling. In ASME B31 piping codes, peak stresses at fittings (elbows, tees, branch welds) are folded into the fatigue check through **stress intensification factors** (Section 3).

### 1.1 Thermal expansion, restrained thrust, and shakedown

When an unrestrained straight pipe of length $L$ heats from installation temperature $T_0$ to operating temperature $T_1$, it lengthens freely with zero axial thermal stress:

$$\Delta L = \alpha\,L\,(T_1 - T_0) = \alpha\,L\,\Delta T$$

If two rigid anchors block that growth completely, the pipe wall must absorb a compressive elastic strain $\varepsilon_{\text{th}} = -\alpha\,\Delta T$. As long as the steel stays elastic, Hooke's law gives the compressive axial stress and total anchor thrust:

$$\sigma_{\text{th}} = E\,\alpha\,\Delta T, \qquad F_{\text{th}} = \sigma_{\text{th}}\,A = E\,A\,\alpha\,\Delta T$$

Notice that $\sigma_{\text{th}}$ depends only on material properties and $\Delta T$, not on the pipe length $L$ or diameter $D$. Even a modest 200 °C temperature rise in carbon steel produces $\sigma_{\text{th}} \approx (190\times 10^3)(12.4\times 10^{-6})(200) \approx 471\ \text{MPa}$, which is nearly double the 241 MPa yield strength of ASTM A106 Grade B pipe.

What happens if a localized bend yields during its first startup? Trace the cycle in Figure 1(b). On first heat-up (O to A to B), the hot fiber compresses elastically to $-S_y$, then yields plastically at constant stress until the thermal strain is accommodated. When the plant shuts down and cools back to ambient (B to C), the pipe contracts elastically along a line of slope $E$ and leaves a residual **tensile** stress at point C (called **self-springing**). On every later startup and shutdown, the stress cycles purely elastically between C (cold tension) and B (hot compression), provided the total elastic stress range $\Delta \sigma$ does not exceed $2 S_y$. That self-adjusting return to elastic cycling is **shakedown**, and it is the physical reason ASME B31 allows displacement stress ranges $S_A$ up to roughly $1.5 S_c$ to $2.5 S_h$ without fearing static collapse *(Markl, 1952; Peng & Peng, Ch. 2)*.

![[psa-01-restrained-pipe-and-shakedown.webp|760]]
*Free thermal expansion versus restrained anchor thrust (a), and the elastic-plastic shakedown cycle showing why displacement-controlled thermal stress is governed by stress range rather than single-load yield (b). Drawn for this pack after Peng & Peng, Ch. 2.*

**Typical thermal expansion and modulus values for plant piping steels** *(ASME B31.3, Appendix C, Tables C-1 and C-6, rounded SI engineering values)*:

| Material | Mean $\alpha$ (20 to 200 °C), $10^{-6}/^\circ\text{C}$ | Mean $\alpha$ (20 to 300 °C), $10^{-6}/^\circ\text{C}$ | $E_c$ at 20 °C, GPa | $E_h$ at 300 °C, GPa |
|---|---|---|---|---|
| Carbon steel (ASTM A106 Gr. B) | 12.4 | 12.8 | 203.4 | 183.4 |
| Chrome-moly (ASTM A335 P11/P22) | 12.4 | 12.9 | 204.8 | 186.2 |
| Austenitic stainless (ASTM A312 TP304/316) | 16.9 | 17.5 | 195.1 | 176.5 |

Austenitic stainless steel expands roughly **35 to 40 % more** than carbon steel over the same temperature rise, so stainless steam and process lines require noticeably larger expansion loops than carbon-steel lines of the same size.

> [!tip] Quick fact
> - **Primary loads** (pressure, weight, wind) are load-controlled and cause plastic collapse if overstressed; **secondary loads** (thermal expansion) are displacement-controlled, self-limiting, and fail by cyclic fatigue.
> - **Shakedown limit:** elastic cycling survives repeated startups as long as the total stress range stays within roughly $2 S_y$.
> - **Austenitic stainless steel** (304/316) expands about **1.37 times** as much as carbon steel (A106 Gr. B) for the same $\Delta T$.

> [!example] Worked Example 1. Free thermal growth and restrained anchor thrust
> A straight 45 m horizontal steam main is built from NPS 8 Schedule 40 seamless carbon steel pipe (ASTM A106 Gr. B: $D = 219.1\ \text{mm}$, $t = 8.18\ \text{mm}$). It is installed at $T_0 = 25\ ^\circ\text{C}$ and operates at $T_1 = 300\ ^\circ\text{C}$. Take mean $\alpha = 12.8\times 10^{-6}\ /^\circ\text{C}$ and $E_h = 183.4\ \text{GPa}$ at $300\ ^\circ\text{C}$. Find (a) the free thermal expansion $\Delta L$, (b) the theoretical elastic axial stress if fully restrained between rigid anchors, and (c) the resulting anchor thrust force $F_{\text{th}}$.
>
> **Basis:** Elastic small-strain thermal expansion; ASME B36.10M nominal pipe dimensions ($d_i = D - 2t$); hot elastic modulus $E_h$ used to estimate hot anchor load.
>
> **Step 1. Temperature rise and free thermal expansion**
> $\Delta T = T_1 - T_0 = 300\ ^\circ\text{C} - 25\ ^\circ\text{C} = 275\ ^\circ\text{C}$
> $\Delta L = \alpha\,L\,\Delta T = (12.8\times 10^{-6}\ /^\circ\text{C})(45,000\ \text{mm})(275\ ^\circ\text{C}) = 158.40\ \text{mm}$
>
> **Step 2. Pipe metal cross-sectional area**
> $d_i = D - 2t = 219.1\ \text{mm} - 2(8.18\ \text{mm}) = 202.74\ \text{mm}$
> $A = \dfrac{\pi}{4}(D^2 - d_i^2) = \dfrac{\pi}{4}\left[(219.1\ \text{mm})^2 - (202.74\ \text{mm})^2\right] = 5,420.3\ \text{mm}^2$
>
> **Step 3. Fully restrained elastic stress and anchor thrust**
> $\sigma_{\text{th}} = E_h\,\alpha\,\Delta T = (183,400\ \text{N/mm}^2)(12.8\times 10^{-6}\ /^\circ\text{C})(275\ ^\circ\text{C}) = 645.57\ \text{MPa}$
> $F_{\text{th}} = \sigma_{\text{th}}\,A = (645.57\ \text{N/mm}^2)(5,420.3\ \text{mm}^2) = 3.499\times 10^6\ \text{N} = 3,499\ \text{kN}$
>
> > [!success] Answer
> > (a) $\Delta L = 158.4\ \text{mm}$; (b) $\sigma_{\text{th}} = 645.6\ \text{MPa}$ (well above the 241 MPa yield strength of A106 Gr. B, confirming the pipe would yield or buckle); (c) $F_{\text{th}} = 3,499\ \text{kN}$ (about 357 metric tons-force).

## 2. ASME B31.1 and B31.3 stress categories and code equations

In [[Piping Systems]] (Section 7), internal pressure sized the pipe wall against **hoop stress**. A real plant line also hangs between supports (dead-weight bending), faces wind or earthquakes (occasional bending), and pushes against anchors as it heats up (thermal bending and torsion). Rather than combining every load into a single von Mises stress that would over-penalize self-limiting thermal loads, ASME B31.1 (*Power Piping*, for power plants and boilers) and ASME B31.3 (*Process Piping*, for refineries and chemical plants) check three separate longitudinal stress envelopes *(ASME B31.1, Para. 104.8; ASME B31.3, Paras. 302.3.5, 319.4.4, and 320.2)*.

### 2.1 Sustained longitudinal stress ($S_L$)

Sustained loads act continuously throughout plant operation: internal design pressure $P$, dead weight of pipe, insulation, fluid contents, and inline valves. The combined longitudinal stress $S_L$ must not exceed the hot basic allowable stress $S_h$:

$$S_L \le S_h$$

In **ASME B31.1** (Para. 104.8.1), sustained longitudinal stress uses the **nominal** wall thickness $t$ and section modulus $Z$:

$$S_L = \dfrac{P\,D}{4\,t} + \dfrac{0.75\,i\,M_A}{Z} \le S_h \qquad (0.75\,i \ge 1.0)$$

where $M_A$ is the resultant bending moment from weight and other sustained loads, and $0.75\,i$ is the sustained stress index (capped below at $1.0$). The first term $PD/(4t)$ is the thin-wall longitudinal pressure stress derived in [[Combined Loadings and Thin-Walled Pressure Vessels]] (Section 2), written conservatively with outside diameter $D$ (codes also permit the exact area ratio $P d_i^2/(D^2 - d_i^2)$).

In **ASME B31.3** (Para. 320.2), sustained longitudinal stress uses the **corroded** wall thickness $\bar{T} = t - c$ (subtracting corrosion and mechanical allowance $c$) and splits bending into in-plane ($M_i$) and out-of-plane ($M_o$) components with separate sustained stress indices $I_i = \max(0.75\,i_i, 1.0)$ and $I_o = \max(0.75\,i_o, 1.0)$:

$$S_L = \dfrac{P\,D}{4\,(t - c)} + \dfrac{\sqrt{(I_i\,M_i)^2 + (I_o\,M_o)^2}}{Z_{\text{corr}}} \le S_h$$

### 2.2 Occasional stress ($S_L + S_{\text{occ}}$)

Short-duration events such as wind gusts, earthquakes, or safety-valve discharge thrusts add an occasional bending moment $M_B$ on top of sustained loads. Wind and earthquake are **not** assumed to occur simultaneously *(ASME B31.1, Para. 104.8.2; ASME B31.3, Para. 302.3.6)*:

$$S_L + S_{\text{occ}} \le k_{\text{occ}}\,S_h$$

- **ASME B31.1:** $k_{\text{occ}} = 1.15$ for events lasting less than 10 % of any 24-hour operating period (up to 800 h/yr), or $k_{\text{occ}} = 1.20$ for events lasting less than 1 % of any 24-hour period (up to 80 h/yr).
- **ASME B31.3:** $k_{\text{occ}} = 1.33$ for occasional loads (up to 10 h at any one time and 100 h/yr, or $1.20$ for up to 50 h at a time and 500 h/yr).

### 2.3 Thermal displacement stress range ($S_E \le S_A$)

Thermal expansion, contraction, and anchor movements create cyclic bending moments ($M_i$, $M_o$) and torsional moments ($M_t$) between the cold (installed) and hot (operating) states. Because piping flexibility analysis is evaluated using the **cold modulus of elasticity $E_c$**, the resulting moments represent the full elastic stress range across a complete thermal cycle.

In **ASME B31.3** (Para. 319.4.4), the computed displacement stress range $S_E$ combines intensified bending stress $S_b$ and torsional shear stress $S_t$ via the maximum shear stress (Tresca) relation from [[Combined Loadings and Thin-Walled Pressure Vessels]] (Section 7):

$$S_E = \sqrt{S_b^2 + 4\,S_t^2} \le S_A$$

where, using **nominal** section modulus $Z$ (not reduced by corrosion allowance, because fatigue develops over the pipe's life and nominal wall governs stiffness):

$$S_b = \dfrac{\sqrt{(i_i\,M_i)^2 + (i_o\,M_o)^2}}{Z}, \qquad S_t = \dfrac{M_t}{2\,Z}$$

In **ASME B31.1** (Para. 104.8.3), a simpler single-SIF resultant moment form is traditionally used:

$$S_E = \dfrac{i\,M_C}{Z} \le S_A, \qquad M_C = \sqrt{M_i^2 + M_o^2 + M_t^2}$$

The **allowable displacement stress range $S_A$** is anchored to A. R. C. Markl's cyclic fatigue tests on carbon-steel pipe fittings ($i\,S\,N^{0.2} = 245,000\ \text{psi}$) and appears identically in ASME B31.1 (Para. 102.3.2) and ASME B31.3 (Para. 302.3.5):

> [!info] Allowable displacement stress range ($S_A$)
> **Basic equation (Eq. 1a):**
>
> $$S_A = f\,(1.25\,S_c + 0.25\,S_h)$$
>
> **Liberal equation (Eq. 1b, permitted when $S_h > S_L$):**
>
> $$S_A = f\left[1.25\,(S_c + S_h) - S_L\right]$$
>
> **Stress range reduction factor ($f$):**
>
> $$f = 6.0\,N^{-0.2}$$
>
> $S_c$ = basic allowable stress at minimum (cold) temperature, MPa; $S_h$ = basic allowable stress at maximum (hot) temperature, MPa; $S_L$ = actual sustained longitudinal stress, MPa; $N$ = equivalent number of full displacement cycles over plant life. Cap: $f \le 1.0$ in ASME B31.1 (flat at $1.0$ for $N \le 7,000$); $f \le 1.2$ in ASME B31.3 for $N \le 3,125$ (standard ferrous metals with $S_u \le 517\ \text{MPa}$).
>
> *(ASME B31.1, Para. 102.3.2; ASME B31.3, Para. 302.3.5)*

Why does the **liberal equation** exist? The total shakedown envelope is $1.25(S_c + S_h)$. The basic equation conservatively reserves a full $1.0\,S_h$ for sustained loads ($1.25 S_c + 1.25 S_h - 1.0 S_h = 1.25 S_c + 0.25 S_h$). Whenever a well-supported pipe uses only a fraction of its sustained capacity ($S_L < S_h$), the unused sustained margin $(S_h - S_L)$ can be safely credited to the thermal stress range.

When a plant experiences cycles of different temperature ranges (for example, $N_E$ full-temperature startups plus $N_1, N_2, \dots$ smaller load-swing cycles at stress-range ratios $r_i = \Delta T_i / \Delta T_{\max}$), ASME B31 combines them by the fifth-power fatigue rule:

$$N = N_E + \sum r_i^5\,N_i$$

Because $r_i$ is raised to the fifth power, half-temperature swings ($r = 0.5$) contribute only $0.5^5 = 1/32 \approx 3.1\ \%$ as much fatigue damage per cycle as a full startup.

![[psa-02-asme-b31-stress-categories.webp|760]]
*Stress range reduction factor $f = 6N^{-0.2}$ versus equivalent full displacement cycles (a), and comparison of ASME B31.1 versus ASME B31.3 allowable stresses for ASTM A106 Gr. B at 300 °C (b). Drawn for this pack from ASME B31.1 and B31.3.*

### 2.4 ASME B31.1 vs. ASME B31.3 comparison

Power plants (40-year continuous steam duty) and process plants (20-to-30-year chemical/refinery duty with diverse fluids) apply different safety margins and modeling conventions *(ASME B31.1; ASME B31.3)*:

| Parameter | ASME B31.1 (Power Piping) | ASME B31.3 (Process Piping) |
|---|---|---|
| Primary application | Steam power plants, boilers, central heating | Chemical, petrochemical, refinery, industrial process |
| Basic allowable stress basis ($S_c, S_h$) | Lower of $S_u / 3.5$ or $2 S_y / 3$ (historically $S_u / 4$) | Lower of $S_u / 3$ or $2 S_y / 3$ (higher allowables) |
| A106 Gr. B allowable at 300 °C ($S_h$) | ~118 MPa (17.1 ksi) | ~125 MPa (18.1 ksi); $S_c = 138\ \text{MPa}$ (20 ksi) |
| Section modulus $Z$ for sustained $S_L$ | Nominal wall thickness $t$ | Corroded wall thickness $t - c$ |
| SIF approach | Single $i$ (or B31J); reducers up to $2.0$ | Separate in-plane $i_i$ and out-of-plane $i_o$ (or B31J) |
| Occasional stress limit ($k_{\text{occ}} S_h$) | $1.15\,S_h$ or $1.20\,S_h$ | $1.33\,S_h$ |
| Max cyclic factor $f$ | $1.0$ (for $N \le 7,000$) | $1.2$ (for $N \le 3,125$); $1.0$ at $N = 7,000$ |
| Support sag limit | 2.5 mm (0.1 in) basis in Table 121.5-1 | No fixed code sag limit (12 to 15 mm typical practice) |

> [!tip] Quick fact
> - **Basic $S_A$:** $S_A = f(1.25 S_c + 0.25 S_h)$; **Liberal $S_A$:** $S_A = f[1.25(S_c + S_h) - S_L]$.
> - **7,000 cycles** (about one full thermal cycle per day for 20 years) gives $f = 1.0$.
> - **ASME B31.3** allows higher basic stresses ($S_u/3$ vs. $S_u/3.5$) and higher occasional loads ($1.33\,S_h$ vs. $1.15\text{–}1.20\,S_h$) than **ASME B31.1**, but deducts corrosion allowance $c$ when computing sustained stress $S_L$.

> [!example] Worked Example 2. Sustained and displacement stress check (ASME B31.3 vs. B31.1)
> An NPS 6 Schedule 40 ASTM A106 Gr. B steam line ($D = 168.3\ \text{mm}$, $t = 7.11\ \text{mm}$, corrosion allowance $c = 1.5\ \text{mm}$) operates at $P = 2.5\ \text{MPa}$ and $300\ ^\circ\text{C}$. At a long-radius elbow ($i_i = 2.266$, $i_o = 1.889$, computed in Worked Example 3), structural analysis yields a sustained weight moment $M_A = 4.2\ \text{kN}\cdot\text{m}$ (in-plane) and thermal expansion moments $M_i = 12.5\ \text{kN}\cdot\text{m}$, $M_o = 6.0\ \text{kN}\cdot\text{m}$, and $M_t = 5.5\ \text{kN}\cdot\text{m}$. The plant expects one full startup-shutdown cycle per day for 25 years. Check compliance under (a) ASME B31.3 ($S_c = 138\ \text{MPa}$, $S_h = 125\ \text{MPa}$) and (b) ASME B31.1 ($S_c = S_h = 118\ \text{MPa}$).
>
> **Basis:** Nominal $Z = 139,230\ \text{mm}^3$ ($d_i = 154.08\ \text{mm}$); corroded $t_{\text{corr}} = 7.11 - 1.5 = 5.61\ \text{mm}$ gives $d_{i,\text{corr}} = 157.08\ \text{mm}$ and $Z_{\text{corr}} = 112,867\ \text{mm}^3$. Pressure stress uses $PD/(4t)$.
>
> **Step 1. Equivalent thermal cycles and reduction factor $f$**
> $N = (365\ \text{cycles/yr})(25\ \text{yr}) = 9,125\ \text{cycles}$
> $f = 6.0\,(9,125)^{-0.2} = 0.9685 \le 1.0$
>
> **Step 2. ASME B31.3 sustained stress $S_L$ (corroded wall)**
> $I_i = \max(0.75\,i_i,\, 1.0) = 0.75(2.2665) = 1.700$
> $S_{L,p} = \dfrac{P\,D}{4\,t_{\text{corr}}} = \dfrac{(2.5\ \text{MPa})(168.3\ \text{mm})}{4(5.61\ \text{mm})} = 18.75\ \text{MPa}$
> $S_{L,b} = \dfrac{I_i\,M_A}{Z_{\text{corr}}} = \dfrac{(1.700)(4.2\times 10^6\ \text{N}\cdot\text{mm})}{112,867\ \text{mm}^3} = 63.26\ \text{MPa}$
> $S_L = 18.75 + 63.26 = 82.01\ \text{MPa} \le S_h = 125\ \text{MPa} \quad \text{(PASS)}$
>
> **Step 3. ASME B31.3 displacement stress range $S_E$ (nominal wall) and $S_A$**
> $S_b = \dfrac{\sqrt{(2.2665 \times 12.5\times 10^6)^2 + (1.8888 \times 6.0\times 10^6)^2}}{139,230\ \text{mm}^3} = \dfrac{30.514\times 10^6\ \text{N}\cdot\text{mm}}{139,230\ \text{mm}^3} = 219.16\ \text{MPa}$
> $S_t = \dfrac{M_t}{2\,Z} = \dfrac{5.5\times 10^6\ \text{N}\cdot\text{mm}}{2(139,230\ \text{mm}^3)} = 19.75\ \text{MPa}$
> $S_E = \sqrt{(219.16)^2 + 4(19.75)^2} = 222.69\ \text{MPa}$
> $S_{A,\text{basic}} = 0.9685\left[1.25(138) + 0.25(125)\right] = 197.33\ \text{MPa} \quad (S_E > S_{A,\text{basic}})$
> $S_{A,\text{liberal}} = 0.9685\left[1.25(138 + 125) - 82.01\right] = 238.97\ \text{MPa} \quad (S_E \le S_{A,\text{liberal}}, \text{ PASS})$
>
> **Step 4. ASME B31.1 comparison (nominal wall, single SIF $i = 2.2665$)**
> $S_L = \dfrac{(2.5)(168.3)}{4(7.11)} + \dfrac{(1.700)(4.2\times 10^6)}{139,230} = 14.79 + 51.28 = 66.07\ \text{MPa} \le 118\ \text{MPa} \quad \text{(PASS)}$
> $M_C = \sqrt{12.5^2 + 6.0^2 + 5.5^2} = 14.916\ \text{kN}\cdot\text{m}$
> $S_E = \dfrac{(2.2665)(14.916\times 10^6\ \text{N}\cdot\text{mm})}{139,230\ \text{mm}^3} = 242.82\ \text{MPa}$
> $S_{A,\text{liberal}} = 0.9685\left[1.25(118 + 118) - 66.07\right] = 221.72\ \text{MPa} \quad (S_E > S_{A,\text{liberal}}, \text{ FAIL})$
>
> > [!success] Answer
> > (a) **ASME B31.3: PASS** ($S_L = 82.0\ \text{MPa} \le 125\ \text{MPa}$; $S_E = 222.7\ \text{MPa}$ fails basic $S_A = 197.3\ \text{MPa}$ but passes liberal $S_A = 239.0\ \text{MPa}$). (b) **ASME B31.1: FAIL** ($S_L = 66.1\ \text{MPa} \le 118\ \text{MPa}$, but $S_E = 242.8\ \text{MPa} > S_{A,\text{liberal}} = 221.7\ \text{MPa}$; the line needs added loop flexibility or a thicker elbow).

## 3. Flexibility factors ($k$) and stress intensification factors ($i$)

Take a thin-walled curved elbow and bend its two ends toward each other (an in-plane closing moment). A straight pipe resists bending strictly by stretching one side and compressing the other while keeping a round cross-section. A curved elbow does something completely different: because the outer arc (extrados) is in tension and the inner arc (intrados) is in compression, both arcs pull radially toward the pipe centerline and **flatten the circular cross-section into an oval** (the **Karman effect**, Figure 3a).

That ovalization has two opposite engineering consequences *(Kellogg, Ch. 2; Peng & Peng, Ch. 3)*:
1. **Higher flexibility ($k > 1$):** Because the cross-section flattens instead of staying rigid, the elbow rotates several times more easily than an equal length of straight pipe. That extra compliance absorbs thermal expansion and lowers anchor reaction forces.
2. **Higher local stress ($i > 1$):** Flattening the circular wall into an oval creates severe circumferential (hoop) bending stress right at the neutral-axis flanks of the elbow. Fatigue cracks in thermally cycled piping almost always open axially along the flanks of elbows or at branch-tee crotches, never in the middle of a straight run.

### 3.1 Flexibility characteristic ($h$), flexibility factor ($k$), and SIFs ($i_i$, $i_o$)

The single dimensionless geometry parameter controlling how easily a curved pipe ovalizes is the **flexibility characteristic $h$**:

> [!info] Flexibility characteristic ($h$) and flexibility factor ($k$)
> For a smooth pipe bend or welding elbow of nominal wall thickness $\bar{T}$, bend radius $R_1$, and mean cross-section radius $r_2 = (D - \bar{T})/2$:
>
> $$h = \dfrac{\bar{T}\,R_1}{r_2^2}, \qquad k = \dfrac{1.65}{h} \ge 1.0$$
>
> A small $h$ (thin wall, large diameter, tight bend radius) means easy ovalization and a high flexibility factor $k$. For a standard **long-radius (LR) elbow**, $R_1 = 1.5 \times \text{NPS}$ (in inches); for a **short-radius (SR) elbow**, $R_1 = 1.0 \times \text{NPS}$.
>
> *(ASME B31.3, Appendix D, Table D300)*

The corresponding **stress intensification factors** (SIFs) measure the ratio of the fatigue-failure moment of a straight girth butt weld to the fatigue-failure moment of the fitting. By definition, a standard girth butt weld in straight pipe has $i = 1.0$:

| Component (ASME B31.3 Table D300) | Flexibility characteristic $h$ | Flexibility factor $k$ | In-plane SIF $i_i$ | Out-of-plane SIF $i_o$ |
|---|---|---|---|---|
| Welding elbow or smooth pipe bend | $\dfrac{\bar{T}\,R_1}{r_2^2}$ | $\dfrac{1.65}{h} \ge 1.0$ | $\dfrac{0.9}{h^{2/3}} \ge 1.0$ | $\dfrac{0.75}{h^{2/3}} \ge 1.0$ |
| Welding tee (ASME B16.9) | $4.4\,\dfrac{\bar{T}}{r_2}$ | $1.0$ | $\dfrac{3}{4}\,i_o + \dfrac{1}{4} \ge 1.0$ | $\dfrac{0.9}{h^{2/3}} \ge 1.0$ |
| Unreinforced fabricated tee | $\dfrac{\bar{T}}{r_2}$ | $1.0$ | $\dfrac{3}{4}\,i_o + \dfrac{1}{4} \ge 1.0$ | $\dfrac{0.9}{h^{2/3}} \ge 1.0$ |
| Straight pipe girth butt weld | N/A | $1.0$ | $1.0$ | $1.0$ |

> [!note] Modern update: ASME B31J
> Traditional Appendix D formulas treat welding tees as rigid ($k = 1.0$) and use Markl's 1950s correlations. **ASME B31J** (*Stress Intensification Factors and Flexibility Factors*, now referenced by modern editions of B31.1 and B31.3) provides updated, experimentally validated SIFs and nonzero branch flexibility factors $k$ for tees and branch connections. For hand calculations and board-level checks, Appendix D Table D300 remains the standard closed-form reference.

Look closely at Figure 3(b): stepping up from Schedule 40 to Schedule 80 increases $\bar{T}$, which raises $h$ and drops $i_i$ and $i_o$ sharply, but **also drops the flexibility factor $k$**. A heavier elbow has lower local stress per unit moment, yet it makes the loop stiffer and raises the thermal bending moments and nozzle loads elsewhere in the system. Thickening pipe wall blindly often makes a thermal stress problem worse.

![[psa-03-elbow-ovalization-and-sif.webp|760]]
*Cross-sectional ovalization of a curved pipe elbow under in-plane bending (a), and variation of flexibility factor $k$ and SIFs ($i_i, i_o$) with flexibility characteristic $h$ across NPS 6 schedules (b). Drawn for this pack from ASME B31.3 Appendix D Table D300.*

> [!tip] Quick fact
> - **Long-radius (LR) elbow:** $R_1 = 1.5 \times \text{NPS}$ (for NPS 6, $R_1 = 9\ \text{in} = 228.6\ \text{mm}$).
> - **Thin-walled elbows** have low $h$, high flexibility ($k = 1.65/h$), and high SIFs ($i_i = 0.9/h^{2/3}$); all three factors have a lower floor of **$1.0$**.
> - **Thickening an elbow** lowers its SIF, but also lowers $k$ and raises $I$, which increases thermal thrust on equipment nozzles.

> [!example] Worked Example 3. Elbow flexibility factor and SIFs (Sch 40 vs. Sch 80)
> Compute the flexibility characteristic $h$, flexibility factor $k$, and ASME B31.3 in-plane and out-of-plane SIFs ($i_i$, $i_o$) for an NPS 6 long-radius 90° welding elbow ($D = 168.3\ \text{mm}$, $R_1 = 1.5 \times 6\ \text{in} = 228.6\ \text{mm}$) in (a) Schedule 40 ($\bar{T} = 7.11\ \text{mm}$) and (b) Schedule 80 ($\bar{T} = 10.97\ \text{mm}$).
>
> **Basis:** ASME B31.3 Appendix D, Table D300 closed-form equations; nominal wall thickness $\bar{T}$; no flanges welded directly to the elbow ends.
>
> **Step 1. Schedule 40 mean radius and flexibility characteristic**
> $r_2 = \dfrac{D - \bar{T}}{2} = \dfrac{168.3\ \text{mm} - 7.11\ \text{mm}}{2} = 80.595\ \text{mm}$
> $h = \dfrac{\bar{T}\,R_1}{r_2^2} = \dfrac{(7.11\ \text{mm})(228.6\ \text{mm})}{(80.595\ \text{mm})^2} = 0.2502$
>
> **Step 2. Schedule 40 flexibility factor and SIFs**
> $k = \dfrac{1.65}{h} = \dfrac{1.65}{0.2502} = 6.594$
> $h^{2/3} = (0.2502)^{2/3} = 0.3971$
> $i_i = \dfrac{0.9}{0.3971} = 2.266, \qquad i_o = \dfrac{0.75}{0.3971} = 1.889$
>
> **Step 3. Schedule 80 comparison**
> $r_2 = \dfrac{168.3\ \text{mm} - 10.97\ \text{mm}}{2} = 78.665\ \text{mm}$
> $h = \dfrac{(10.97\ \text{mm})(228.6\ \text{mm})}{(78.665\ \text{mm})^2} = 0.4053$
> $k = \dfrac{1.65}{0.4053} = 4.072$
> $i_i = \dfrac{0.9}{(0.4053)^{2/3}} = 1.644, \qquad i_o = \dfrac{0.75}{(0.4053)^{2/3}} = 1.370$
>
> > [!success] Answer
> > (a) **NPS 6 Sch 40 LR elbow:** $h = 0.250$, $k = 6.59$, $i_i = 2.27$, $i_o = 1.89$. (b) **NPS 6 Sch 80 LR elbow:** $h = 0.405$, $k = 4.07$, $i_i = 1.64$, $i_o = 1.37$ (SIF drops 27 %, while elbow flexibility drops 38 %).

## 4. Formal flexibility screening and thermal expansion loop sizing

Walk along any refinery or power-plant pipe rack and you will notice long steam mains stepping sideways out of the rack into big square U-shaped detours every 40 to 60 m. Those **expansion loops** (introduced in [[Piping Systems]], Section 4) convert impossible axial compression into gentle transverse bending across long perpendicular legs. Where the plant layout already turns corners naturally, an **L-bend** or **Z-offset** provides the same flexibility without extra fittings.

### 4.1 ASME B31.1 and B31.3 formal flexibility screening equation

Not every hot line needs a full computer finite-element stress model (such as CAESAR II or AutoPIPE). Under ASME B31.1 (Para. 119.7.1) and ASME B31.3 (Para. 319.4.1), a piping system requires **no formal flexibility analysis** if it meets one of three criteria: (1) it duplicates a successfully operating system, (2) it can be judged adequate by comparison with previously analyzed systems, or (3) it is of **uniform size**, has **no more than two anchor points**, has **no intermediate restraints**, does **not** fall under severe cyclic conditions, and satisfies the empirical screening inequality:

$$\dfrac{D\,Y}{(L - U)^2} \le K_1$$

where:
- $D$ = outside diameter of pipe, mm (or in),
- $Y$ = resultant total thermal displacement to be absorbed by the piping system, mm (or in), computed as $Y = \sqrt{\Delta_x^2 + \Delta_y^2 + \Delta_z^2} = \alpha\,U\,\Delta T$ for a uniform-temperature line with stationary anchors,
- $L$ = developed length of pipe along its centerline between anchors, m (or ft),
- $U$ = straight-line anchor-to-anchor distance, m (or ft),
- $K_1 = 208.3\ \text{mm/m}^2$ in SI units (mm and m), or $K_1 = 0.03\ \text{in/ft}^2$ in US customary units (in and ft).

Look at the denominator $(L - U)^2$: it is the **excess pipe length** beyond a straight line between anchors. For a dead-straight pipe, $L = U$, so $(L - U) = 0$ and the ratio blows up to infinity, immediately failing the screen. Adding an L-bend, Z-offset, or U-loop increases $L$ while keeping $U$ fixed and lowers the ratio rapidly because of the square on $(L - U)$.

### 4.2 Guided cantilever method for L-bends and U-loops

To size an expansion leg or U-loop by hand before computer modeling, engineers use the **M. W. Kellogg guided cantilever method** *(Kellogg, Ch. 4; Nayyar, Ch. B4)*. Model the perpendicular leg of length $L_{\text{leg}}$ as a beam fixed at one end and **guided** (zero rotation, free to translate sideways by $\Delta_{\text{leg}}$) at the other end, as shown in Figure 4(b).

From elementary beam bending ([[Bending]]), displacing the guided end of a uniform beam of length $L_{\text{leg}}$ and flexural rigidity $EI$ by $\Delta_{\text{leg}}$ creates an S-shaped deflection curve with an inflection point ($M = 0$) at mid-span, equal and opposite end moments, and a transverse shear reaction force:

$$M_{\max} = \dfrac{6\,E\,I\,\Delta_{\text{leg}}}{L_{\text{leg}}^2}, \qquad F = \dfrac{12\,E\,I\,\Delta_{\text{leg}}}{L_{\text{leg}}^3}$$

Substitute $I / Z = D / 2$ into the flexure formula $\sigma_b = M_{\max}/Z$:

$$\sigma_b = \dfrac{M_{\max}}{Z} = \dfrac{6\,E\,I\,\Delta_{\text{leg}}}{L_{\text{leg}}^2} \cdot \dfrac{D/2}{I} = \dfrac{3\,E\,D\,\Delta_{\text{leg}}}{L_{\text{leg}}^2}$$

Setting $\sigma_b \le S_A$ (the allowable displacement stress range, using cold modulus $E_c$) yields the minimum perpendicular leg length directly:

- **Single-leg L-bend** (one perpendicular leg absorbs the full axial expansion $\Delta L$):

$$L_{\text{leg}} = \sqrt{\dfrac{3\,E_c\,D\,\Delta L}{S_A}}$$

- **Symmetric U-shaped expansion loop** (two parallel legs of height $H$ share the total axial expansion equally, so each leg absorbs $\Delta_{\text{leg}} = \Delta L / 2$, Figure 4a):

$$H = \sqrt{\dfrac{3\,E_c\,D\,\Delta L}{2\,S_A}}$$

In field layout, symmetric U-loops are commonly proportioned with loop width **$W = H/2$** (a $2:1$ height-to-width rectangle, where total developed loop pipe is $2H + W = 2.5 H$) or **$W = H$** when rack width allows. Guides are placed along the straight run on both sides of the loop (typically at $4D$ and $14D$ from the loop elbows in standard guide spacing practice) to steer axial growth straight into the loop and stop the hot run from buckling sideways.

Notice the cubic power in the reaction force $F = 12 E I \Delta_{\text{leg}} / H^3$: **cutting an expansion loop height $H$ in half multiplies the bending stress by 4 and multiplies the anchor thrust force by 8**.

![[psa-04-expansion-loop-and-guided-cantilever.webp|760]]
*Symmetric U-shaped expansion loop showing anchor and guide placement with deflected hot profile (a), and the guided cantilever mechanical model with its reverse-curvature bending moment diagram (b). Drawn for this pack after M. W. Kellogg, Ch. 4.*

### 4.3 Cold spring and expansion joints

> [!info] Cold spring
> **Cold spring** is the intentional cutting of a pipe short by a fraction $C_s$ (typically $50\ \%$) of its expected thermal expansion and pulling the gap closed during welding at ambient temperature.
>
> Cold spring shifts the stress mean so that hot operating reaction forces on sensitive turbine or pump nozzles are reduced. Because the pipe starts in cold tension and ends in smaller hot compression, the **total stress range $S_E$ between cold and hot states is completely unchanged**. ASME B31.1 (Para. 119.10) and ASME B31.3 (Para. 319.2.4) therefore forbid taking any credit for cold spring in the displacement stress check $S_E \le S_A$, and allow at most a **$2/3$ credit** when estimating hot equipment reactions.
>
> *(ASME B31.1, Para. 119.10; ASME B31.3, Para. 319.2.4)*

When a congested boiler house has zero space for a 7 m U-loop, designers occasionally install a **corrugated metal bellows expansion joint** or packed **slip joint**. Unlike a self-contained pipe loop where axial pressure force stays inside the pipe wall, an unrestrained bellows cuts the axial wall continuity. Internal pressure $P$ pushes outward on the effective bellows area $A_{\text{eff}}$ (based on mean corrugation diameter) and transmits a huge **pressure thrust force** directly to the main anchors:

$$F_p = P\,A_{\text{eff}}$$

Even at a moderate 2.0 MPa steam pressure, an NPS 8 bellows creates over 90 kN of continuous pressure thrust on the anchors (on top of bellows spring force and guide friction), and thin bellows convolutions are vulnerable to corrosion, vibration fatigue, and water hammer. That is why plant engineers always prefer natural pipe geometry and expansion loops over bellows whenever rack space permits.

> [!tip] Quick fact
> - **Formal screening limit:** $D Y / (L - U)^2 \le 208.3\ \text{mm/m}^2$ (SI) or $\le 0.03\ \text{in/ft}^2$ (USCS); valid only for uniform size, $\le 2$ anchors, no intermediate restraints.
> - **Guided cantilever U-loop height:** $H = \sqrt{3 E_c D \Delta L / (2 S_A)}$; anchor reaction scales as $1/H^3$.
> - **Cold spring** lowers *hot* nozzle forces (max $2/3$ code credit) but **never** reduces the cyclic stress range $S_E$.

> [!example] Worked Example 4. ASME B31.3 formal flexibility screening on an L-bend
> An NPS 6 Schedule 40 carbon-steel line ($D = 168.3\ \text{mm}$) runs between two equipment anchors with no intermediate restraints in an L-bend: 24 m along the x-axis and 10 m along the y-axis. Installation temperature is $20\ ^\circ\text{C}$, operating temperature is $220\ ^\circ\text{C}$, and $\alpha = 12.4\times 10^{-6}\ /^\circ\text{C}$. (a) Check whether the line passes the ASME B31.3 Para. 319.4.1 flexibility screen. (b) Repeat if the short leg is cut from 10 m to 6 m.
>
> **Basis:** Uniform pipe size, two anchors, no intermediate restraints, non-severe cyclic service; SI screening constant $K_1 = 208.3\ \text{mm/m}^2$.
>
> **Step 1. Developed length $L$, anchor distance $U$, and thermal displacement $Y$ (Case a: 24 m by 10 m)**
> $L = 24\ \text{m} + 10\ \text{m} = 34.0\ \text{m}$
> $U = \sqrt{(24\ \text{m})^2 + (10\ \text{m})^2} = 26.00\ \text{m}$
> $\Delta T = 220\ ^\circ\text{C} - 20\ ^\circ\text{C} = 200\ ^\circ\text{C}$
> $\Delta_x = (12.4\times 10^{-6})(24,000\ \text{mm})(200) = 59.52\ \text{mm}, \qquad \Delta_y = (12.4\times 10^{-6})(10,000\ \text{mm})(200) = 24.80\ \text{mm}$
> $Y = \sqrt{(59.52\ \text{mm})^2 + (24.80\ \text{mm})^2} = 64.48\ \text{mm}$
>
> **Step 2. Evaluate screening inequality (Case a)**
> $\dfrac{D\,Y}{(L - U)^2} = \dfrac{(168.3\ \text{mm})(64.48\ \text{mm})}{(34.0\ \text{m} - 26.00\ \text{m})^2} = \dfrac{10,852}{64.00} = 169.6\ \text{mm/m}^2 \le 208.3\ \text{mm/m}^2 \quad \text{(PASS)}$
>
> **Step 3. Repeat for shortened 6 m leg (Case b: 24 m by 6 m)**
> $L = 24 + 6 = 30.0\ \text{m}, \qquad U = \sqrt{24^2 + 6^2} = 24.739\ \text{m}, \qquad L - U = 5.261\ \text{m}$
> $Y = \alpha\,U\,\Delta T = (12.4\times 10^{-6})(24,739\ \text{mm})(200) = 61.35\ \text{mm}$
> $\dfrac{D\,Y}{(L - U)^2} = \dfrac{(168.3\ \text{mm})(61.35\ \text{mm})}{(5.261\ \text{m})^2} = 373.0\ \text{mm/m}^2 > 208.3\ \text{mm/m}^2 \quad \text{(FAIL)}$
>
> > [!success] Answer
> > (a) **PASS** ($169.6 \le 208.3\ \text{mm/m}^2$): no formal flexibility analysis is required. (b) **FAIL** ($373.0 > 208.3\ \text{mm/m}^2$): shortening the offset leg by 4 m more than doubles the screening ratio, so formal flexibility analysis is mandatory.

> [!example] Worked Example 5. Guided-cantilever U-loop sizing and bellows thrust comparison
> For the 45 m NPS 8 Schedule 40 steam main of Worked Example 1 ($D = 219.1\ \text{mm}$, $t = 8.18\ \text{mm}$, $I = 3.019\times 10^7\ \text{mm}^4$, $\Delta L = 158.4\ \text{mm}$), size a symmetric U-shaped expansion loop using the guided cantilever method with $E_c = 203.4\ \text{GPa}$ and allowable displacement stress range $S_A = 195\ \text{MPa}$. Find (a) the required loop leg height $H$ and width $W = H/2$, (b) the guided-cantilever anchor reaction force $F$, and (c) the continuous anchor pressure thrust $F_p$ if a single untied bellows expansion joint ($D_{\text{eff}} = 240\ \text{mm}$) were installed instead at $P = 2.0\ \text{MPa}$.
>
> **Basis:** Symmetric U-loop splits $\Delta L$ equally between two parallel guided-cantilever legs ($\Delta_{\text{leg}} = \Delta L / 2 = 79.2\ \text{mm}$); conservative straight-leg guided cantilever model (ignoring extra elbow flexibility $k > 1$); cold modulus $E_c$.
>
> **Step 1. Required U-loop leg height $H$ and width $W$**
> $H = \sqrt{\dfrac{3\,E_c\,D\,\Delta L}{2\,S_A}} = \sqrt{\dfrac{3(203,400\ \text{N/mm}^2)(219.1\ \text{mm})(158.40\ \text{mm})}{2(195\ \text{N/mm}^2)}} = \sqrt{5.430\times 10^7\ \text{mm}^2} = 7,369\ \text{mm} = 7.37\ \text{m}$
> Specify $H = 7.4\ \text{m}$ and $W = H/2 = 3.7\ \text{m}$.
>
> **Step 2. Anchor reaction force from the U-loop**
> $F = \dfrac{12\,E_c\,I\,(\Delta L / 2)}{H^3} = \dfrac{12(203,400\ \text{N/mm}^2)(3.019\times 10^7\ \text{mm}^4)(79.20\ \text{mm})}{(7,369\ \text{mm})^3} = 14,580\ \text{N} = 14.58\ \text{kN}$
>
> **Step 3. Bellows pressure thrust comparison**
> $A_{\text{eff}} = \dfrac{\pi}{4}\,D_{\text{eff}}^2 = \dfrac{\pi}{4}(240\ \text{mm})^2 = 45,239\ \text{mm}^2$
> $F_p = P\,A_{\text{eff}} = (2.0\ \text{N/mm}^2)(45,239\ \text{mm}^2) = 90,478\ \text{N} = 90.48\ \text{kN}$
>
> > [!success] Answer
> > (a) **$H = 7.37\ \text{m}$** (specify $7.4\ \text{m}$ height by $3.7\ \text{m}$ width); (b) U-loop anchor force **$F = 14.6\ \text{kN}$** (a 99.6 % reduction from the 3,499 kN restrained thrust in Worked Example 1); (c) untied bellows anchor thrust **$F_p = 90.5\ \text{kN}$** (more than six times the U-loop anchor load).

## 5. Pipe supports, spans, spring hangers, and equipment nozzle loads

A piping system can pass every code stress check on paper and still wreck a plant if its supports fight its thermal movement. If a rigid rod hanger holds a vertical steam riser that wants to grow upward by 30 mm, the pipe lifts off the hanger when hot and dumps its entire dead weight onto the adjacent boiler nozzle. Conversely, if a horizontal run rests on rusty steel beams without low-friction slide plates, friction ($\mu \approx 0.3$ for steel-on-steel vs. $\mu \approx 0.1$ for PTFE slide plates) locks the pipe in place and creates unexpected anchor thrusts.

### 5.1 Support types and pipe span spacing

Engineers select each support to restrain only the degrees of freedom (DOF) needed for gravity, wind, or guidance while leaving thermal growth free (Figure 5a):
- **Anchor:** locks all 6 DOF (3 translations, 3 rotations); isolates expansion zones and carries full loop thrust.
- **Guide:** blocks lateral displacement perpendicular to the pipe axis while allowing free axial sliding; prevents Euler buckling of long straight runs and directs growth into loops.
- **Resting shoe / slide support:** blocks downward vertical movement only; pipe can lift off if thermal growth is upward and slides horizontally against friction $F_f = \mu F_N$.
- **Variable and constant spring hangers:** carry vertical dead weight while permitting vertical thermal travel.
- **Snubbers (hydraulic or mechanical):** allow slow thermal movement freely, then lock rigid during sudden dynamic shock (earthquake, relief-valve pop, or water hammer).

Between supports, a horizontal pipe behaves as a continuous multi-span beam carrying its own metal weight, fluid contents, and insulation ($w$, in N/m). **ASME B31.1 Table 121.5-1** establishes suggested maximum support spans from two simultaneous criteria:
1. **Mid-span sag limit ($\delta_{\max} \le 2.5\ \text{mm}$):** prevents low-point water pockets where condensate traps and triggers steam water hammer. For a continuous multi-span beam (intermediate between simply supported $5/384$ and fixed-fixed $1/384$):
   $$\delta_{\max} = \dfrac{w\,L^4}{185\,E\,I} \implies L_{\text{sag}} = \left(\dfrac{185\,E\,I\,\delta_{\max}}{w}\right)^{1/4}$$
2. **Sustained weight bending stress limit:** keeps dead-weight bending low (ASME B31.1 Table 121.5-1 uses a conservative $S_{b,\text{wt}} = 10.3\ \text{MPa}$ or $1,500\ \text{psi}$ basis) so plenty of $S_h$ remains for pressure and occasional loads. For a continuous span ($M_{\max} = w L^2 / 10$):
   $$S_{b,\text{wt}} = \dfrac{w\,L^2}{10\,Z} \implies L_{\text{stress}} = \sqrt{\dfrac{10\,S_{b,\text{wt}}\,Z}{w}}$$

The shorter of $L_{\text{sag}}$ and $L_{\text{stress}}$ governs the maximum support spacing.

### 5.2 Variable vs. constant spring hangers

When a pipe moves vertically by $\Delta_v$ between cold installation and hot operation, a rigid hanger cannot follow it. A **variable spring hanger** uses a calibrated helical coil of spring rate $k_s$ (N/mm) so the pipe stays supported throughout its travel. Because a coil spring obeys Hooke's law, the supporting force changes between the **hot (operating) load $F_H$** and the **cold (installed) load $F_C$**:

$$F_C = F_H + k_s\,\Delta_v \quad (\text{upward thermal travel}), \qquad F_C = F_H - k_s\,\Delta_v \quad (\text{downward thermal travel})$$

Think through the physics of the sign: if the pipe moves **upward** as it heats up, the spring decompresses from cold to hot, so the spring is compressed *more* when cold ($F_C > F_H$). If the pipe moves **downward** as it heats up, the spring compresses further when hot ($F_C < F_H$).

> [!info] Spring hanger variability factor ($V$)
> **Variability** is the percentage change in supporting force between hot and cold conditions, normalized by the hot operating load:
>
> $$V = \dfrac{|F_C - F_H|}{F_H} \times 100\% = \dfrac{k_s\,|\Delta_v|}{F_H} \times 100\%$$
>
> Industry standard (MSS SP-58 and ASME B31.1 practice) caps variability at **$V \le 25\ \%$** for general piping (and often **$10\ \%$** near sensitive rotating-equipment nozzles).
>
> *(MSS SP-58; Peng & Peng, Ch. 5)*

When vertical thermal travel exceeds roughly **50 mm** (2 in), or when no variable spring in the catalog can satisfy $V \le 25\ \%$, or when the hanger sits directly next to a steam turbine or centrifugal compressor nozzle, engineers specify a **constant-effort spring hanger**. A constant spring uses a lever-and-cam linkage to offset the coil spring's changing force and holds the supporting load within $\pm 6\ \%$ across the full travel range.

![[psa-05-supports-and-spring-hanger.webp|760]]
*Summary of pipe support degrees of freedom and plant roles (a), and variable spring hanger load-versus-travel comparison for Worked Example 7 showing the 25 % variability band (b). Drawn for this pack after MSS SP-58 and Peng & Peng, Ch. 5.*

### 5.3 Equipment nozzle load limits

Rotating machines and thin-walled heat exchangers are far more fragile than carbon-steel pipe. Even when $S_E$ in the pipe is well below $S_A$, excessive thermal forces and moments pushed into a nozzle can misalign pump shafts, rub steam-turbine labyrinth seals, or buckle a pressure-vessel shell. Pipe stress engineers verify equipment reactions against governing equipment standards *(Nayyar, Ch. B4; Peng & Peng, Ch. 6)*:
- **API 610:** allowable nozzle forces and moments for centrifugal pumps (Table 5 limits and 2x allowable-load checks).
- **NEMA SM 23:** strict combined force-and-moment limits on steam-turbine inlet and exhaust casings ($3 F_R + M_R \le 500 D_e$ in USCS form, with component caps).
- **WRC 107 / WRC 537:** local shell membrane and bending stresses around cylindrical and spherical pressure-vessel nozzles.

> [!tip] Quick fact
> - **ASME B31.1 support sag basis:** $\delta_{\max} \le 2.5\ \text{mm}$ ($0.1\ \text{in}$) to prevent condensate pockets.
> - **Variable spring hanger limit:** variability $V = k_s |\Delta_v| / F_H \le 25\ \%$ (switch to a **constant spring** if $V > 25\ \%$ or vertical travel $> 50\ \text{mm}$).
> - **Nozzle standards:** **API 610** (centrifugal pumps), **NEMA SM 23** (steam turbines), **WRC 107 / 537** (vessel nozzles).

> [!example] Worked Example 6. Pipe support span limited by sag and weight stress
> Find the maximum continuous support span for a horizontal NPS 6 Schedule 40 carbon-steel water line ($D = 168.3\ \text{mm}$, $t = 7.11\ \text{mm}$, $d_i = 154.08\ \text{mm}$, $I = 1.172\times 10^7\ \text{mm}^4$, $Z = 139,230\ \text{mm}^3$) carrying 50 mm of insulation and aluminum jacketing ($8.5\ \text{kg/m}$). Take steel density $\rho_s = 7,850\ \text{kg/m}^3$, water density $\rho_w = 1,000\ \text{kg/m}^3$, $E = 200\ \text{GPa}$, sag limit $\delta_{\max} = 2.5\ \text{mm}$, and ASME B31.1 weight-stress basis $S_{b,\text{wt}} = 10.3\ \text{MPa}$.
>
> **Basis:** Continuous multi-span beam ($\delta = w L^4 / (185 E I)$, $M_{\max} = w L^2 / 10$); $g = 9.81\ \text{m/s}^2$.
>
> **Step 1. Total linear weight $w$**
> $A_{\text{pipe}} = \dfrac{\pi}{4}(168.3^2 - 154.08^2) = 3,600.4\ \text{mm}^2 = 3.600\times 10^{-3}\ \text{m}^2$
> $m_{\text{pipe}} = (3.600\times 10^{-3}\ \text{m}^2)(7,850\ \text{kg/m}^3) = 28.26\ \text{kg/m}$
> $m_{\text{water}} = \dfrac{\pi}{4}(0.15408\ \text{m})^2(1,000\ \text{kg/m}^3) = 18.65\ \text{kg/m}$
> $m_{\text{tot}} = 28.26 + 18.65 + 8.50 = 55.41\ \text{kg/m}$
> $w = (55.41\ \text{kg/m})(9.81\ \text{m/s}^2) = 543.6\ \text{N/m} = 0.5436\ \text{N/mm}$
>
> **Step 2. Span limited by 2.5 mm sag**
> $L_{\text{sag}} = \left(\dfrac{185(200,000\ \text{N/mm}^2)(1.172\times 10^7\ \text{mm}^4)(2.5\ \text{mm})}{0.5436\ \text{N/mm}}\right)^{1/4} = 6,680\ \text{mm} = 6.68\ \text{m}$
>
> **Step 3. Span limited by 10.3 MPa weight bending stress**
> $L_{\text{stress}} = \sqrt{\dfrac{10(10.3\ \text{N/mm}^2)(139,230\ \text{mm}^3)}{0.5436\ \text{N/mm}}} = 5,136\ \text{mm} = 5.14\ \text{m}$
>
> > [!success] Answer
> > Governing maximum support span is **$L = 5.14\ \text{m}$** (controlled by the 10.3 MPa weight-stress criterion, closely matching the ASME B31.1 Table 121.5-1 suggested span of 5.2 m for NPS 6 water service).

> [!example] Worked Example 7. Variable spring hanger selection and variability check
> A vertical steam header moves **upward** by $\Delta_v = 32\ \text{mm}$ from cold to hot operation. The hot operating load at the hanger node is $F_H = 14.0\ \text{kN}$. Two catalog variable springs are available: Candidate 1 with $k_1 = 125\ \text{N/mm}$ and Candidate 2 with $k_2 = 80\ \text{N/mm}$. Find (a) the maximum allowable spring rate $k_{\max}$ to keep variability $V \le 25\ \%$, (b) the cold load $F_C$ and variability $V$ of each candidate, and (c) which spring passes.
>
> **Basis:** MSS SP-58 variability limit $V \le 25\ %$; upward thermal travel decompresses the spring from cold to hot ($F_C = F_H + k_s \Delta_v$).
>
> **Step 1. Maximum allowable spring rate $k_{\max}$**
> $k_{\max} = \dfrac{0.25\,F_H}{\Delta_v} = \dfrac{0.25(14,000\ \text{N})}{32\ \text{mm}} = 109.4\ \text{N/mm}$
>
> **Step 2. Candidate 1 ($k_1 = 125\ \text{N/mm}$)**
> $F_{C1} = 14,000\ \text{N} + (125\ \text{N/mm})(32\ \text{mm}) = 18,000\ \text{N} = 18.00\ \text{kN}$
> $V_1 = \dfrac{(125\ \text{N/mm})(32\ \text{mm})}{14,000\ \text{N}} \times 100\% = 28.57\% > 25\% \quad \text{(FAIL)}$
>
> **Step 3. Candidate 2 ($k_2 = 80\ \text{N/mm}$)**
> $F_{C2} = 14,000\ \text{N} + (80\ \text{N/mm})(32\ \text{mm}) = 16,560\ \text{N} = 16.56\ \text{kN}$
> $V_2 = \dfrac{(80\ \text{N/mm})(32\ \text{mm})}{14,000\ \text{N}} \times 100\% = 18.29\% \le 25\% \quad \text{(PASS)}$
>
> > [!success] Answer
> > (a) $k_{\max} = 109.4\ \text{N/mm}$; (b) Candidate 1 gives $F_{C1} = 18.00\ \text{kN}$, $V_1 = 28.6\ \%$ (FAIL); Candidate 2 gives $F_{C2} = 16.56\ \text{kN}$, $V_2 = 18.3\ \%$ (PASS); (c) select **Candidate 2** ($k_2 = 80\ \text{N/mm}$).

## 6. Self-checks

> [!question]- 1. Why does ASME B31 allow thermal displacement stress range $S_A$ to exceed the material's hot allowable stress $S_h$ (and even approach twice yield), while sustained longitudinal stress $S_L$ is capped strictly at $S_h$?
> > [!success]- Answer
> > Sustained loads (pressure and dead weight) are **load-controlled (primary)**: if the wall yields, the load remains and causes gross plastic collapse. Thermal expansion is **displacement-controlled (secondary)**: local yielding relieves the fixed thermal strain, and on cooldown the pipe self-springs into elastic shakedown as long as the cyclic stress range stays within roughly $2 S_y$.

> [!question]- 2. A steam pipe fails its thermal expansion stress check at a 90° elbow. A junior engineer proposes upgrading the entire line from Schedule 40 to Schedule 80 to lower the stress. Why can that change backfire?
> > [!success]- Answer
> > Raising wall thickness $\bar{T}$ increases $h = \bar{T} R_1 / r_2^2$, which lowers the elbow SIF $i$, but it **also lowers the flexibility factor $k = 1.65/h$ and raises the pipe moment of inertia $I$**. The stiffer line generates much higher thermal bending moments and anchor/nozzle reaction forces, which can overload pump or turbine nozzles even if elbow stress drops slightly.

> [!question]- 3. Two identical steam lines have the same anchor-to-anchor distance $U$ and temperature rise $\Delta T$, but Line B has a U-loop whose leg height $H$ is half that of Line A. By what factor do the guided-cantilever bending stress and anchor reaction force change on Line B?
> > [!success]- Answer
> > Since $\sigma_b = 3 E D \Delta / (2 H^2)$ and $F = 12 E I (\Delta/2) / H^3$, halving $H$ multiplies the bending stress by **$2^2 = 4$** and multiplies the anchor reaction force by **$2^3 = 8$**.

> [!question]- 4. A piping contractor applies 50 % cold spring during installation of a hot steam main. Does that reduce the ASME B31.3 calculated displacement stress range $S_E$?
> > [!success]- Answer
> > **No.** Cold spring shifts the mean stress (reducing hot reaction loads on equipment nozzles, up to a $2/3$ credit), but the peak-to-peak stress excursion from cold to hot is identical, so ASME B31.1 and B31.3 allow **zero credit** for cold spring in $S_E$.

> [!question]- 5. A pipe line passes the ASME B31.3 screening formula $D Y / (L - U)^2 \le 208.3\ \text{mm/m}^2$, but has a rigid intermediate guide mid-way along the run. Is formal flexibility analysis waived?
> > [!success]- Answer
> > **No.** The screening equation is valid only for uniform pipe size, at most two anchors, **no intermediate restraints**, and non-severe cyclic service. Any intermediate guide, stop, or branch voids the screening exemption.

> [!question]- 6. A vertical steam line grows **downward** by 40 mm when heated. Is the cold load $F_C$ on its variable spring hanger higher or lower than its hot operating load $F_H$?
> > [!success]- Answer
> > **Lower** ($F_C = F_H - k_s \Delta_v$). Downward thermal travel compresses the spring further as the pipe heats up, so the spring carries less load when cold and reaches $F_H$ when hot.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Free thermal expansion and restrained anchor thrust
- **Spot it:** Straight pipe length $L$, installation and operating temperatures $T_0, T_1$, pipe OD and wall thickness $D, t$, thermal expansion coefficient $\alpha$, elastic modulus $E$.
- **3-Minute Steps:**
  1. Compute $\Delta T = T_1 - T_0$ and free growth $\Delta L = \alpha L \Delta T$ (keep $L$ in mm to get $\Delta L$ in mm).
  2. Compute restrained stress $\sigma_{\text{th}} = E \alpha \Delta T$ (MPa when $E$ is in MPa).
  3. Compute steel area $A = \frac{\pi}{4}(D^2 - d_i^2)$ with $d_i = D - 2t$, then thrust $F_{\text{th}} = \sigma_{\text{th}} A / 1000$ (kN).
- **Traps & conventions:** Never confuse $d_i$ with $D$, and never use fluid flow area $\frac{\pi}{4}d_i^2$ instead of metal wall area $A$.
- **Sanity check:** Carbon steel grows roughly **1.2 to 1.3 mm per meter per 100 °C**; a 45 m line at $\Delta T = 275\ ^\circ\text{C}$ should grow around $45 \times 1.28 \times 2.75 \approx 158\ \text{mm}$.

### Pattern 2: ASME B31.1 / B31.3 allowable displacement stress range ($S_A$) and $S_E$ check
- **Spot it:** Given $S_c$, $S_h$, cycle count $N$, sustained stress $S_L$, and moments $M_i, M_o, M_t$ with SIFs $i_i, i_o$.
- **3-Minute Steps:**
  1. Compute $f = \min(1.0,\; 6 N^{-0.2})$ for B31.1 (or cap $1.2$ for B31.3 when $N \le 3,125$).
  2. Compute basic $S_A = f(1.25 S_c + 0.25 S_h)$; if $S_L < S_h$ is given, also check liberal $S_A = f[1.25(S_c + S_h) - S_L]$.
  3. Compute $S_b = \sqrt{(i_i M_i)^2 + (i_o M_o)^2}/Z$ and $S_t = M_t/(2Z)$ (using nominal $Z$), then $S_E = \sqrt{S_b^2 + 4 S_t^2}$ and compare $S_E \le S_A$.
- **Traps & conventions:** Do not forget the factor of **4** in $\sqrt{S_b^2 + 4 S_t^2}$ (it comes from Tresca maximum shear stress $\sqrt{\sigma^2 + 4\tau^2}$), and use **nominal** $Z$ for $S_E$ (corroded $Z_{\text{corr}}$ is only for B31.3 sustained $S_L$).
- **Sanity check:** For $N \le 7,000$, $f = 1.0$, and basic $S_A$ is roughly $1.5 S_c$ (around 175 to 205 MPa for carbon steel).

### Pattern 3: Elbow flexibility factor ($k$) and SIFs ($i_i$, $i_o$)
- **Spot it:** Pipe OD $D$, wall thickness $\bar{T}$, and bend radius $R_1$ (often given as "long-radius elbow" meaning $R_1 = 1.5 \times \text{NPS}$ in inches).
- **3-Minute Steps:**
  1. Mean radius $r_2 = (D - \bar{T})/2$.
  2. Flexibility characteristic $h = \bar{T} R_1 / r_2^2$.
  3. Compute $k = \max(1.0,\; 1.65/h)$, $i_i = \max(1.0,\; 0.9/h^{2/3})$, $i_o = \max(1.0,\; 0.75/h^{2/3})$.
- **Traps & conventions:** Convert $R_1 = 1.5 \times \text{NPS}$ from inches to mm ($\times 25.4$) before plugging into $h$. Never allow $k$, $i_i$, or $i_o$ to drop below $1.0$.
- **Sanity check:** Standard Sch 40 long-radius elbows typically have $h \approx 0.20\text{–}0.35$, $k \approx 4\text{–}8$, and $i_i \approx 1.8\text{–}2.6$.

### Pattern 4: Formal flexibility screening and U-loop leg sizing
- **Spot it:** Anchor-to-anchor layout with leg lengths, temperature rise, or request to size an L-bend or U-loop leg.
- **3-Minute Steps:**
  1. For screening: compute developed length $L$ (m), straight distance $U$ (m), and resultant growth $Y = \alpha U \Delta T$ (mm). Check $D Y / (L - U)^2 \le 208.3\ \text{mm/m}^2$.
  2. For guided cantilever sizing: use $L_{\text{leg}} = \sqrt{3 E_c D \Delta L / S_A}$ (single L-bend leg) or $H = \sqrt{3 E_c D \Delta L / (2 S_A)}$ (symmetric U-loop leg height, sharing $\Delta L/2$).
- **Traps & conventions:** In the screening equation, **$D$ and $Y$ are in mm while $L$ and $U$ are in meters** (mixed SI units give $208.3\ \text{mm/m}^2$). In the guided cantilever formula, keep all lengths in mm and $E_c, S_A$ in MPa.
- **Sanity check:** A 40 to 50 m hot steam main (NPS 6 to 8) typically needs a U-loop height $H$ of 5 to 8 m.

### Pattern 5: Variable spring hanger variability check
- **Spot it:** Hot load $F_H$, vertical thermal travel $\Delta_v$ (up or down), spring rate $k_s$.
- **3-Minute Steps:**
  1. Compute variability $V = (k_s |\Delta_v| / F_H) \times 100\%$ and check $V \le 25\%$.
  2. Compute cold load $F_C = F_H + k_s \Delta_v$ for upward thermal travel, or $F_C = F_H - k_s \Delta_v$ for downward travel.
- **Traps & conventions:** Always divide by the **hot load $F_H$** in the variability denominator, never by $F_C$.
- **Sanity check:** For $V \le 25\%$, $F_C$ must lie between $0.75 F_H$ and $1.25 F_H$.

## Appendix A. Formula sheet

### Thermal expansion and restrained stress
| Quantity | Formula | Units / Notes |
|---|---|---|
| Free thermal expansion | $\Delta L = \alpha\,L\,\Delta T$ | $\Delta L$ in mm if $L$ in mm |
| Fully restrained axial stress | $\sigma_{\text{th}} = E\,\alpha\,\Delta T$ | MPa ($E$ in MPa) |
| Fully restrained anchor thrust | $F_{\text{th}} = E\,A\,\alpha\,\Delta T$ | $A = \frac{\pi}{4}(D^2 - d_i^2)$ |

### ASME B31.1 and B31.3 stress equations
| Check | Formula | Notes |
|---|---|---|
| Sustained stress (B31.1) | $S_L = \dfrac{PD}{4t} + \dfrac{0.75\,i\,M_A}{Z} \le S_h$ | Nominal $t, Z$; $0.75\,i \ge 1.0$ |
| Sustained stress (B31.3) | $S_L = \dfrac{PD}{4(t-c)} + \dfrac{\sqrt{(I_i M_i)^2 + (I_o M_o)^2}}{Z_{\text{corr}}} \le S_h$ | Corroded $t-c$, $Z_{\text{corr}}$ |
| Occasional stress | $S_L + S_{\text{occ}} \le k_{\text{occ}}\,S_h$ | $k_{\text{occ}} = 1.15\text{–}1.20$ (B31.1), $1.33$ (B31.3) |
| Displacement stress range (B31.3) | $S_E = \sqrt{S_b^2 + 4 S_t^2} \le S_A$ | $S_b = \dfrac{\sqrt{(i_i M_i)^2 + (i_o M_o)^2}}{Z}$, $S_t = \dfrac{M_t}{2Z}$ |
| Displacement stress range (B31.1) | $S_E = \dfrac{i\,M_C}{Z} \le S_A$ | $M_C = \sqrt{M_i^2 + M_o^2 + M_t^2}$ |
| Basic allowable range | $S_A = f\,(1.25\,S_c + 0.25\,S_h)$ | Always valid |
| Liberal allowable range | $S_A = f\,[1.25\,(S_c + S_h) - S_L]$ | Valid when $S_L < S_h$ |
| Cyclic reduction factor | $f = 6.0\,N^{-0.2}$ | $f \le 1.0$ (B31.1), $f \le 1.2$ (B31.3) |
| Equivalent full cycles | $N = N_E + \sum r_i^5\,N_i$ | $r_i = \Delta T_i / \Delta T_{\max}$ |

### Elbow flexibility, expansion loops, and supports
| Quantity | Formula | Notes |
|---|---|---|
| Flexibility characteristic (elbow) | $h = \dfrac{\bar{T}\,R_1}{r_2^2}$ | $r_2 = (D - \bar{T})/2$ |
| Flexibility factor and SIFs (elbow) | $k = \dfrac{1.65}{h},\quad i_i = \dfrac{0.9}{h^{2/3}},\quad i_o = \dfrac{0.75}{h^{2/3}}$ | All floored at $1.0$ |
| Formal flexibility screen | $\dfrac{D\,Y}{(L - U)^2} \le K_1$ | $K_1 = 208.3\ \text{mm/m}^2$ (SI), $0.03\ \text{in/ft}^2$ (USCS) |
| Guided cantilever stress & force | $\sigma_b = \dfrac{3 E D \Delta_{\text{leg}}}{L_{\text{leg}}^2},\quad F = \dfrac{12 E I \Delta_{\text{leg}}}{L_{\text{leg}}^3}$ | Single leg: $\Delta_{\text{leg}} = \Delta L$; U-loop: $\Delta_{\text{leg}} = \Delta L/2$ |
| Symmetric U-loop leg height | $H = \sqrt{\dfrac{3 E_c D \Delta L}{2 S_A}}$ | Typical width $W = H/2$ or $H$ |
| Bellows pressure thrust | $F_p = P\,A_{\text{eff}}$ | Carried by main anchors |
| Continuous support span | $L_{\text{sag}} = \left(\dfrac{185 E I \delta_{\max}}{w}\right)^{1/4},\quad L_{\text{stress}} = \sqrt{\dfrac{10 S_{b,\text{wt}} Z}{w}}$ | $\delta_{\max} = 2.5\ \text{mm}$, $S_{b,\text{wt}} = 10.3\ \text{MPa}$ (B31.1) |
| Spring hanger variability | $V = \dfrac{|F_C - F_H|}{F_H} \times 100\% = \dfrac{k_s |\Delta_v|}{F_H} \times 100\%$ | Limit: $V \le 25\%$ |

## Appendix B. Board traps

1. **Treating thermal stress like primary stress.** Comparing $S_E$ against $S_h$ instead of $S_A$ over-designs piping unnecessarily; displacement stress is checked against the fatigue stress range $S_A$.
2. **Omitting the factor of 4 in $S_E$.** The ASME B31.3 formula is $S_E = \sqrt{S_b^2 + 4 S_t^2}$, not $\sqrt{S_b^2 + S_t^2}$, because it comes from maximum shear stress (Tresca) theory.
3. **Using corroded section modulus for thermal stress $S_E$.** ASME B31.3 uses corroded thickness $t - c$ for sustained stress $S_L$, but **nominal** $Z$ for displacement stress range $S_E$.
4. **Using hot modulus $E_h$ for $S_E$ calculation.** ASME B31.1 and B31.3 require the **cold modulus $E_c$** when computing displacement stress range $S_E$, because shakedown transfers the peak elastic stress to the cold state.
5. **Taking credit for cold spring in $S_E$.** Cold spring lowers hot equipment nozzle loads (up to $2/3$ credit), but never reduces the peak-to-peak displacement stress range $S_E$.
6. **Mixing units in the screening formula $D Y / (L - U)^2 \le 208.3$.** In SI, $D$ and $Y$ are in **mm** while $L$ and $U$ are in **meters**. Converting everything to meters gives a number off by $10^6$.
7. **Applying the screening formula when intermediate guides exist.** Any restraint between the two anchors invalidates the Para. 119.7.1 / 319.4.1 screening exemption.
8. **Forgetting the factor of 2 between an L-bend and a U-loop.** A single L-bend leg absorbs all of $\Delta L$ ($L = \sqrt{3 E D \Delta L / S_A}$), whereas a symmetric U-loop splits $\Delta L$ across two legs ($H = \sqrt{3 E D \Delta L / (2 S_A)}$).
9. **Assuming thicker pipe always fixes thermal stress.** Increasing pipe schedule lowers elbow SIF $i$ but stiffens the pipe ($I$ up, $k$ down), which raises thermal moments and equipment nozzle loads.
10. **Ignoring bellows pressure thrust.** An untied corrugated expansion joint puts $F_p = P A_{\text{eff}}$ directly onto the main anchors, which often exceeds the anchor load of a natural pipe loop several times over.
11. **Reversing the cold-load sign on a variable spring hanger.** Upward thermal travel decompresses the spring from cold to hot ($F_C = F_H + k_s \Delta_v > F_H$); downward travel compresses it ($F_C = F_H - k_s \Delta_v < F_H$).
12. **Dividing spring variability by cold load.** Variability is always $V = |F_C - F_H| / F_H$ (divided by the **hot** operating load).

## Appendix C. Source index

### Engineering standards and references
| Reference | Scope used in this pack | Sections |
|---|---|---|
| ASME B31.1, *Power Piping* (Paras. 102.3, 104.8, 119, 121.5, Appendix D) | Sustained/occasional/displacement stress limits, $f$ cap ($1.0$), support span sag/stress basis ($2.5\ \text{mm}$, $10.3\ \text{MPa}$), cold spring rules | Sections 1, 2, 4, 5 |
| ASME B31.3, *Process Piping* (Paras. 302.3.5, 319.4, 320.2, Appendix C, Appendix D Table D300) | Process piping allowables, corroded $S_L$, separate $i_i/i_o$, $f$ cap ($1.2$), thermal expansion and modulus tables, formal screening equation | Sections 1, 2, 3, 4 |
| ASME B31J | Modern experimentally validated SIFs and branch flexibility factors | Section 3 |
| M. W. Kellogg Co., *Design of Piping Systems* (2nd ed., Ch. 2 to 4) | Karman ovalization physics, guided cantilever method for L-bends and U-loops | Sections 3, 4 |
| Peng & Peng, *Pipe Stress Engineering* (ASME Press, 2009, Ch. 1 to 6) | Primary/secondary stress classification, shakedown, spring hangers, nozzle loads | Sections 1, 2, 5 |
| Nayyar, *Piping Handbook* (7th ed., McGraw-Hill, Ch. B4) | Loop proportions, bellows pressure thrust, API 610 / NEMA SM 23 / WRC 107 overview | Sections 4, 5 |
| Markl, A. R. C., *Trans. ASME* Vol. 74 (1952) | Cyclic fatigue correlation ($i S N^{0.2} = 245,000\ \text{psi}$) underlying $S_A$ and $f$ | Section 2 |
| MSS SP-58 | Pipe hanger and support standards, 25 % variable spring variability limit | Section 5 |

### Figure manifest
| Figure file | Section | Basis / drawing specification |
|---|---|---|
| `psa-01-restrained-pipe-and-shakedown.webp` | Section 1 | Drawn for this pack: (a) free growth vs. restrained anchor thrust; (b) elastic-plastic shakedown stress-strain cycle after Peng & Peng, Ch. 2 |
| `psa-02-asme-b31-stress-categories.webp` | Section 2 | Drawn for this pack: (a) $f = 6N^{-0.2}$ log plot for B31.1 vs. B31.3; (b) A106 Gr. B at 300 °C allowable stress bar comparison |
| `psa-03-elbow-ovalization-and-sif.webp` | Section 3 | Drawn for this pack: (a) Karman elbow ovalization cross-section; (b) computed $k$, $i_i$, $i_o$ vs. $h$ from ASME B31.3 Table D300 |
| `psa-04-expansion-loop-and-guided-cantilever.webp` | Section 4 | Drawn for this pack: (a) symmetric U-loop with guides and hot deflection; (b) guided cantilever beam and moment diagram after Kellogg, Ch. 4 |
| `psa-05-supports-and-spring-hanger.webp` | Section 5 | Drawn for this pack: (a) support types and DOF matrix; (b) variable spring hanger load vs. travel plot for Worked Example 7 |
