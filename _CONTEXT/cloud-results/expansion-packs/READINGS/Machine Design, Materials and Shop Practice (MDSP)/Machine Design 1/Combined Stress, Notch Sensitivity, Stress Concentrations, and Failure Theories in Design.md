---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Design stress, factor of safety & fatigue"
subtopic:
  - Combined loading and critical points
  - Geometric stress concentration
  - Notch sensitivity and fatigue concentration
  - Ductile static failure theories
  - Brittle static failure theories
  - Integrated static, fatigue, and fracture design
concepts:
  - combined axial, bending, torsional, and transverse shear stress
  - critical-point screening on a cross-section
  - theoretical stress concentration factor Kt and Kts
  - net-section nominal stress convention
  - localized yielding in ductile static parts
  - Neuber and Peterson notch sensitivity q and qs
  - fatigue stress concentration factor Kf, Kfs, and mean-stress factor Kfm
  - Maximum Shear Stress (Tresca) vs Distortion Energy (von Mises)
  - proportional load-line factor of safety
  - Maximum Normal Stress (Rankine), Brittle Coulomb-Mohr, and Modified Mohr
  - Ductile Coulomb-Mohr for uneven tension and compression yield strengths
  - Modified Goodman, ASME-elliptic, Langer first-cycle yield, and LEFM override
sources:
  - "Budynas & Nisbett, Shigley's Mechanical Engineering Design (11th ed.), Ch. 3 Load and Stress Analysis, Ch. 5 Failures Resulting from Static Loading, Ch. 6 Fatigue Failure Resulting from Variable Loading (cited by chapter)"
  - "Khurmi & Gupta, A Textbook of Machine Design (14th ed.), Ch. 5 Torsional and Bending Stresses in Machine Parts (pp. 145-179) and Ch. 6 Variable Stresses in Machine Parts (pp. 181-223)"
  - "Mallare, Lesson 01 Introduction to Machine Design v1.5 and Lesson 03 Shaft Loading and Combined Stress Design (cited by lesson)"
  - "Pilkey & Pilkey, Peterson's Stress Concentration Factors (3rd ed.), stepped shafts and flat plates (cited by reference)"
status: unread
board-subject: MD
tags:
  - machine-design-1
  - reading-pack
  - combined-stress
  - stress-concentration
  - notch-sensitivity
  - failure-theories
semester: 4th Year - 1st Semester
needs:
  - "[[Introduction to Machine Design]]"
  - "[[Stress and Strain Transformation]]"
---

# Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design

> [!abstract] Overview
> Real machine elements rarely fail under a single textbook load on a smooth uniform bar. A rotating shaft carries bending, torsion, axial thrust, and transverse shear at the same time, and every shoulder fillet, keyway, groove, or oil hole amplifies the local stress above the nominal value. This pack bridges stress transformation from [[Stress and Strain Transformation]] and elementary design stress from [[Introduction to Machine Design]] into a complete component-design workflow: locating candidate critical points under 3D combined loads, applying geometric stress concentration factors ($K_t$, $K_{ts}$) and notch sensitivity ($q$, $q_s$, $K_f$, $K_{fs}$) correctly for static versus cyclic service, choosing the governing ductile or brittle static failure theory, and linking static yielding with fluctuating fatigue and fracture checks.

**Sources.** Budynas & Nisbett, *Shigley's Mechanical Engineering Design* (11th ed.), Ch. 3, Ch. 5, and Ch. 6; Khurmi & Gupta, *A Textbook of Machine Design* (14th ed.), Ch. 5 (pp. 145-179) and Ch. 6 (pp. 181-223); Mallare, Lesson 01 and Lesson 03; Pilkey & Pilkey, *Peterson's Stress Concentration Factors*. Where *Shigley* and *Khurmi* follow different conventions (such as whether $K_f$ multiplies stress or divides $S_e$, or whether $K_t$ is omitted in ductile static sizing), both conventions are stated explicitly.

**How to read this pack.** Read Sections 1 to 5 in order: each step feeds the next, from external loads to nominal stresses, to local concentrated stresses, to equivalent failure stress and safety factor. Section 6 assembles the complete decision workflow that carries directly into [[Variable Stresses and Fatigue]], [[Shaft Design]], and [[Finite Element Stress Analysis (FEA) Verification, Mesh Convergence, and Singularity Pitfalls (optional)]]. Work the seven examples with a calculator, test yourself on Section 7, and drill the Board-Exam Solving Guide for rapid recognition.

**Assumed background.** You should already be comfortable computing plane-stress principal stresses and Mohr's circle from [[Stress and Strain Transformation]] and simple axial, bending, torsional, and working-stress relations from [[Introduction to Machine Design]].

## 1. Combined 3D loading and critical-point selection

A machine component almost always resists several internal resultants simultaneously at a given cross-section: an axial force $F_a$, a transverse shear force $V$, a bending moment $M$ (often in two orthogonal planes, $M_y$ and $M_z$), and a torque $T$. Before any failure theory can be applied, you must identify the exact point on the cross-section where those individual stress distributions combine into the most severe 3D stress state.

The central geometric fact of combined loading is that **different stress components peak at different locations on the cross-section**. On a solid circular shaft of diameter $d$:
- Axial stress $\sigma_a = F_a / A$ is uniform across the entire section.
- Bending stress $\sigma_b = M c / I = 32M / (\pi d^3)$ peaks at the outermost fibers farthest from the neutral axis and drops to zero along the neutral axis.
- Torsional shear stress $\tau_t = T r / J = 16T / (\pi d^3)$ peaks everywhere around the outer circumference and drops to zero at the center.
- Transverse shear stress $\tau_v = V Q / (I t)$ drops to zero at the top and bottom outer fibers and peaks at the neutral axis, where $\tau_{v,\max} = \frac{4}{3}(V/A)$ for a solid circle and $\frac{3}{2}(V/A)$ for a rectangle.

Because bending and transverse shear peak at orthogonal positions around the circumference, a single check at the top fiber is not guaranteed to find the governing point. On a slender shaft ($L/d > 3$), bending stress is much larger than transverse shear, so the top or bottom fiber almost always governs. On a short, stubby pin or clevis ($L/d \le 1$), transverse shear adds directly to torsional shear on one side of the neutral axis (and subtracts on the opposite side), so the neutral-axis side element can govern instead.

![[14.2-01-combined-loading-critical-points.webp|580]]
*Cantilever circular shaft under combined axial tension, transverse load, and torque, showing the distinct 2D stress states at the top fiber (Point A) and the neutral-axis side fiber (Point B).*

### 1.1 Superposition at candidate critical points

Provided the material remains linearly elastic and deflections are small, the individual stress components acting on the same face and in the same direction add algebraically by superposition. For a solid circular cross-section of diameter $d$ carrying axial force $F_x$, downward transverse shear $V_y$, bending moment $M_z$, and torque $T_x$, two outer-surface points must be screened at the critical axial section:

| Candidate point | Normal stress $\sigma_x$ | Shear stress $\tau$ | When this point governs |
|---|---|---|---|
| **Point A** (outer fiber, max bending) | $\sigma_a \pm \sigma_b = \dfrac{4F_x}{\pi d^2} \pm \dfrac{32M_z}{\pi d^3}$ | $\tau_t = \dfrac{16T_x}{\pi d^3}$ | Slender shafts and brackets ($L/d \gtrsim 2$) where bending dominates |
| **Point B** (neutral axis, additive shear side) | $\sigma_a = \dfrac{4F_x}{\pi d^2}$ | $\tau_t + \tau_v = \dfrac{16T_x}{\pi d^3} + \dfrac{4}{3}\dfrac{V_y}{A}$ | Short pins, stub shafts, and axles with large shear and small moment arm |

> [!tip] Quick fact
> At the outer surface of a shaft, the sign of $\sigma_b$ reverses between the top fiber (tension) and the bottom fiber (compression). When an axial load $F_x$ is present, choose the fiber where $\sigma_a$ and $\sigma_b$ have the **same sign** so their magnitudes add rather than cancel. For brittle materials with $S_{uc} \gg S_{ut}$, check the **tensile** fiber first even if its magnitude is slightly smaller than the compressive fiber.

For thin-walled cylindrical pressure vessels of mean radius $r$ and wall thickness $t$ ($r/t \ge 10$) subjected to internal pressure $p$, axial load $F_x$, bending moment $M$, and torque $T$, the hoop stress $\sigma_h = pr/t$ acts perpendicular to the axial direction while the longitudinal pressure stress $\sigma_l = pr/(2t)$ adds directly to $\sigma_a$ and $\sigma_b$:

$$\sigma_x = \frac{pr}{2t} + \frac{F_x}{2\pi r t} \pm \frac{M}{\pi r^2 t}, \qquad \sigma_y = \frac{pr}{t}, \qquad \tau_{xy} = \frac{T}{2\pi r^2 t}$$

> [!example] Example 1. Critical-Point Screening on a Cantilever Shaft
> A solid circular steel cantilever shaft of diameter $d = 40\text{ mm}$ and length $L = 250\text{ mm}$ carries a downward vertical load $F_y = 3.2\text{ kN}$ at its free end, an axial tensile load $F_x = 18\text{ kN}$, and a steady torque $T = 420\text{ N}\cdot\text{m}$. Determine the principal stresses, maximum in-plane shear stress, and von Mises stress at **Point A** (top fiber at the fixed support) and **Point B** (neutral-axis side fiber at the fixed support where torsional and transverse shear act in the same direction). Which point governs?
>
> **Given:** $d = 40\text{ mm}$, $L = 250\text{ mm}$, $F_y = 3200\text{ N}$, $F_x = 18\,000\text{ N}$, $T = 420 \times 10^3\text{ N}\cdot\text{mm}$.
>
> **Step 1. Section properties and internal loads at the fixed support ($x = 0$):**
>
> $$A = \frac{\pi d^2}{4} = \frac{\pi (40)^2}{4} = 1256.64\text{ mm}^2$$
>
> $$M = F_y L = (3200\text{ N})(250\text{ mm}) = 800 \times 10^3\text{ N}\cdot\text{mm} = 800.0\text{ N}\cdot\text{m}$$
>
> **Step 2. Individual nominal stress components:**
>
> $$\sigma_a = \frac{F_x}{A} = \frac{18\,000}{1256.64} = 14.32\text{ MPa}$$
>
> $$\sigma_b = \frac{32M}{\pi d^3} = \frac{32(800 \times 10^3)}{\pi (40)^3} = 127.32\text{ MPa}$$
>
> $$\tau_t = \frac{16T}{\pi d^3} = \frac{16(420 \times 10^3)}{\pi (40)^3} = 33.42\text{ MPa}$$
>
> $$\tau_v = \frac{4}{3}\frac{F_y}{A} = \frac{4}{3}\left(\frac{3200}{1256.64}\right) = 3.40\text{ MPa}$$
>
> **Step 3. Stress state at Point A (top fiber: tension from both axial and bending, zero transverse shear):**
>
> $$\sigma_{x,A} = \sigma_a + \sigma_b = 14.32 + 127.32 = 141.65\text{ MPa}, \qquad \sigma_{y,A} = 0, \qquad \tau_A = \tau_t = 33.42\text{ MPa}$$
>
> $$\sigma_{1,2} = \frac{\sigma_{x,A}}{2} \pm \sqrt{\left(\frac{\sigma_{x,A}}{2}\right)^2 + \tau_A^2} = 70.82 \pm \sqrt{70.82^2 + 33.42^2} = 70.82 \pm 78.31\text{ MPa}$$
>
> $$\sigma_{1,A} = 149.14\text{ MPa}, \qquad \sigma_{2,A} = -7.49\text{ MPa}, \qquad \tau_{\max,A} = 78.31\text{ MPa}$$
>
> $$\sigma'_A = \sqrt{\sigma_{x,A}^2 + 3\tau_A^2} = \sqrt{141.65^2 + 3(33.42)^2} = 153.02\text{ MPa}$$
>
> **Step 4. Stress state at Point B (neutral-axis side: zero bending, additive shear):**
>
> $$\sigma_{x,B} = \sigma_a = 14.32\text{ MPa}, \qquad \sigma_{y,B} = 0, \qquad \tau_B = \tau_t + \tau_v = 33.42 + 3.40 = 36.82\text{ MPa}$$
>
> $$\sigma_{1,2} = 7.16 \pm \sqrt{7.16^2 + 36.82^2} = 7.16 \pm 37.51\text{ MPa}$$
>
> $$\sigma_{1,B} = 44.67\text{ MPa}, \qquad \sigma_{2,B} = -30.35\text{ MPa}, \qquad \tau_{\max,B} = 37.51\text{ MPa}$$
>
> $$\sigma'_B = \sqrt{\sigma_{x,B}^2 + 3\tau_B^2} = \sqrt{14.32^2 + 3(36.82)^2} = 65.36\text{ MPa}$$
>
> > [!success] Answer
> > **Point A (top fiber)** governs decisively: $\boxed{\sigma'_A = 153.0\text{ MPa}}$ ($\sigma_1 = 149.1\text{ MPa}$, $\sigma_2 = -7.5\text{ MPa}$, $\tau_{\max} = 78.3\text{ MPa}$) versus $\boxed{\sigma'_B = 65.4\text{ MPa}}$ at Point B. Because $L/d = 250/40 = 6.25$, bending stress ($127.3\text{ MPa}$) dwarfs transverse shear ($3.4\text{ MPa}$).

## 2. Geometric stress concentration ($K_t$ and $K_{ts}$)

Elementary stress formulas ($\sigma = F/A$, $\sigma = Mc/I$, $\tau = Tr/J$) assume a prism with a constant cross-section far from any load application point (Saint-Venant's principle). Whenever a machine part changes cross-section abruptly at a shoulder fillet, retaining-ring groove, keyway, oil hole, or thread root, the internal force lines must detour around the geometric discontinuity. Where those force lines crowd tightly together at the root of the notch or fillet, the local stress rises sharply above the nominal stress computed by elementary formulas.

> [!info] Theoretical (Geometric) Stress Concentration Factor
> The **theoretical stress concentration factor** is the ratio of the true maximum elastic stress at a discontinuity to the nominal stress computed on the **minimum (net) cross-section**:
>
> $$K_t = \frac{\sigma_{\max}}{\sigma_{\text{nom}}} \quad (\text{normal stress: axial or bending}), \qquad K_{ts} = \frac{\tau_{\max}}{\tau_{\text{nom}}} \quad (\text{shear stress: torsion})$$
>
> Both $K_t$ and $K_{ts}$ depend **only on the geometry of the part and the mode of loading**, not on the material (as long as the material stays linearly elastic, isotropic, and homogeneous).

The classical analytical benchmark is **Inglis's solution** for an elliptical hole of semi-axes $a$ (perpendicular to the tensile load) and $b$ (parallel to the tensile load) in an infinite plate under uniform tension $\sigma_0$:

$$\sigma_{\max} = \sigma_0 \left(1 + \frac{2a}{b}\right) \implies K_t = 1 + \frac{2a}{b} = 1 + 2\sqrt{\frac{a}{\rho}}$$

where $\rho = b^2 / a$ is the tip radius of curvature at the ends of the major axis. Two physical lessons follow immediately from this formula:
1. For a **circular hole** ($a = b$) in a very wide plate, $K_t = 1 + 2(1) = 3.0$.
2. As an elliptical hole flattens into a **sharp crack** perpendicular to the load ($b \to 0$, $\rho \to 0$), $K_t \to \infty$. A sharp re-entrant corner with zero fillet radius produces a mathematical stress singularity in linear elasticity, which is why real machine drawings never specify a "sharp corner" on a loaded shoulder.

![[14.2-02-stress-flow-and-kt-curves.webp|600]]
*Left: force-flow lines crowding into the root of a stepped-shaft shoulder fillet while leaving a low-stress dead corner on the larger shoulder. Right: theoretical stress concentration curves $K_t$ (bending) and $K_{ts}$ (torsion) versus fillet radius ratio $r/d$, plotted from Peterson/Shigley power-law fits.*

### 2.1 Nominal stress convention and loading-mode dependence

Two rules prevent the most common calculation errors with $K_t$ charts and tables:

1. **Always check how $\sigma_{\text{nom}}$ is defined on the chart.** Almost all *Peterson* and *Shigley* charts define $\sigma_{\text{nom}}$ on the **net (smallest) cross-section**: $(w - d)t$ for a tension plate with a central hole of diameter $d$, and the smaller diameter $d$ for a stepped shaft ($32M/(\pi d^3)$ in bending, $16T/(\pi d^3)$ in torsion). Computing $\sigma_{\text{nom}}$ on the gross width $wt$ or the larger shaft diameter $D$ understates $\sigma_{\max}$ severely.
2. **Use a separate factor for each loading mode.** For the exact same stepped-shaft shoulder fillet ($D/d = 1.5$, $r/d = 0.05$), the stress concentration factor is highest in tension ($K_t \approx 2.25$), slightly lower in bending ($K_t \approx 2.03$), and lowest in torsion ($K_{ts} \approx 1.65$). Never apply a bending $K_t$ to a torsional shear stress.

Representative benchmark values for common machine-design geometries (*Shigley* Table A-15 and *Peterson*):

| Geometry and loading mode | Nominal stress $\sigma_{\text{nom}}$ or $\tau_{\text{nom}}$ | Typical $K_t$ or $K_{ts}$ range | Key geometric ratios |
|---|---|---|---|
| Plate with central circular hole (tension) | $F / [(w - d)t]$ | $2.0$ to $3.0$ ($K_t = 3.00 - 3.13\frac{d}{w} + 3.66(\frac{d}{w})^2 - 1.53(\frac{d}{w})^3$) | $d/w$ |
| Stepped round shaft with shoulder fillet (bending) | $32M / (\pi d^3)$ | $1.3$ to $2.8$ | $D/d$ and $r/d$ |
| Stepped round shaft with shoulder fillet (torsion) | $16T / (\pi d^3)$ | $1.1$ to $2.2$ | $D/d$ and $r/d$ |
| Round shaft with U-groove (bending) | $32M / (\pi d^3)$ | $1.4$ to $3.0$ | $D/d$ and $r/d$ |
| Profile-milled keyway (bending / torsion) | $32M/(\pi d^3)$, $16T/(\pi d^3)$ | $K_t \approx 2.14$, $K_{ts} \approx 3.00$ (for $r/d = 0.02$) | $r/d$ at keyway root |
| Retaining-ring groove (sharp shoulder) | $32M/(\pi d^3)$, $16T/(\pi d^3)$ | $K_t \approx 5.0$, $K_{ts} \approx 3.0$ | Groove depth and root $r$ |

### 2.2 Static ductile versus static brittle treatment of $K_t$

How you use $K_t$ under a **purely static** load depends completely on whether the material is ductile or brittle:

- **Ductile material under static loading (elongation $\varepsilon_f \ge 5\%$):** As the local peak stress $\sigma_{\max} = K_t \sigma_{\text{nom}}$ reaches the yield strength $S_y$, the tiny volume of material right at the notch root yields plastically and strain-hardens. Because the surrounding elastic material constrains it, the load sheds smoothly to adjacent lower-stressed fibers until the net cross-section carries the load almost uniformly. Under standard *Shigley* static design practice, **$K_t$ is omitted for static yielding checks of ductile parts** ($n = S_y / \sigma_{\text{nom}}$), unless even microscopic local yielding would ruin a precision fit or seal.
- **Brittle material under static loading ($\varepsilon_f < 5\%$):** Brittle materials (gray cast iron, ceramics, hardened tool steels) cannot yield locally to redistribute stress. Once the local peak stress $\sigma_{\max} = K_t \sigma_{\text{nom}}$ reaches $S_{ut}$, a crack initiates and snaps across the section immediately. **Always multiply static nominal stresses by the full $K_t$ (or $K_{ts}$) for brittle materials.** (The one classic exception is gray cast iron in tension, where internal graphite flakes already act as severe built-in notches, so external geometric notches produce an effective factor closer to $K_f$ than full $K_t$; even so, applying full $K_t$ in static brittle design is standard conservative practice unless test data are given.)
Under **cyclic (fatigue) loading**, repeated local plastic cycling at a notch root nucleates a fatigue crack even in highly ductile steel. **Never omit stress concentration in fatigue.** Instead, reduce $K_t$ to the fatigue stress concentration factor $K_f$ using notch sensitivity (Section 3).

> [!warning] Static Ductile Convention Split
> In *Shigley* (11th ed., Ch. 5), $K_t$ is omitted in static ductile strength checks because localized yielding is harmless. Some *Khurmi* board problems, however, explicitly instruct you to "account for stress concentration" on a statically loaded ductile part, or ask for the load to cause **first local yielding at the notch**. Read the problem wording carefully: if it asks for the load at first local yielding, use $\sigma_{\max} = K_t \sigma_{\text{nom}} = S_y$; if it asks for general static safety of a ductile member with no mention of local yielding, omit $K_t$.

### 2.3 Practical ways to reduce stress concentration

Because $K_t$ is driven by abrupt curvature of the force-flow lines, four geometric strategies lower $K_t$ without adding weight:
1. **Increase the fillet radius $r$:** Raising $r/d$ from $0.02$ to $0.10$ on a $D/d = 1.5$ stepped shaft cuts bending $K_t$ from $2.58$ down to $1.70$.
2. **Use an undercut (recessed) fillet:** When a bearing inner race needs a flat seating shoulder and blocks a large fillet radius, cut a shallow relief groove into the shoulder face so the fillet radius can be much larger without interfering with the bearing.
3. **Add stress-relief grooves or auxiliary holes:** Placing smaller relief holes on either side of a large hole, or machining a gentle relief groove next to a sharp thread runout, guides force lines gradually around the discontinuity.
4. **Induce compressive residual surface stress:** Shot peening, cold rolling of fillets and threads, and case hardening (carburizing, nitriding) do not change $K_t$, but they pre-compress the notch surface so applied tensile loads must first overcome the residual compression before opening a crack.

> [!example] Example 2. Static Stress Concentration in a Ductile Plate vs. a Brittle Plate
> A flat tension bar of width $w = 80\text{ mm}$ and thickness $t = 12\text{ mm}$ contains a central circular hole of diameter $d = 20\text{ mm}$ and carries a steady axial tensile load $F = 45\text{ kN}$.
> (a) Compute the nominal stress on the net section, the theoretical stress concentration factor $K_t$, and the peak elastic stress $\sigma_{\max}$.
> (b) Compute the static factor of safety if the plate is made of ductile AISI 1020 hot-rolled steel ($S_y = 210\text{ MPa}$), and check whether local yielding even occurs.
> (c) Compute the static factor of safety if the plate is made of brittle ASTM Class 30 gray cast iron ($S_{ut} = 214\text{ MPa}$).
>
> **Given:** $w = 80\text{ mm}$, $t = 12\text{ mm}$, $d = 20\text{ mm}$, $F = 45\,000\text{ N}$, $S_y = 210\text{ MPa}$ (1020 HR), $S_{ut} = 214\text{ MPa}$ (Class 30 CI).
>
> **Step 1. Net cross-sectional area and nominal stress:**
>
> $$A_{\text{net}} = (w - d)t = (80 - 20)(12) = 720.0\text{ mm}^2$$
>
> $$\sigma_{\text{nom}} = \frac{F}{A_{\text{net}}} = \frac{45\,000\text{ N}}{720.0\text{ mm}^2} = 62.50\text{ MPa}$$
>
> (Note the gross-area trap: $F/(wt) = 45\,000/960 = 46.88\text{ MPa}$, which would understate stress by $25\%$.)
>
> **Step 2. Theoretical stress concentration factor and peak stress:**
>
> $$\frac{d}{w} = \frac{20}{80} = 0.250$$
>
> $$K_t = 3.00 - 3.13(0.250) + 3.66(0.250)^2 - 1.53(0.250)^3 = 3.00 - 0.7825 + 0.2288 - 0.0239 = 2.422$$
>
> $$\sigma_{\max} = K_t \sigma_{\text{nom}} = (2.422)(62.50) = 151.40\text{ MPa}$$
>
> **Step 3. Static safety factor for ductile AISI 1020 HR steel:**
> Under static loading, localized yielding protects the ductile plate, so gross static safety uses $\sigma_{\text{nom}}$:
>
> $$n_{\text{ductile}} = \frac{S_y}{\sigma_{\text{nom}}} = \frac{210}{62.50} = 3.36$$
>
> Checking local yielding at the hole edge: $S_y / \sigma_{\max} = 210 / 151.40 = 1.39 > 1$, so the hole edge remains completely elastic at $F = 45\text{ kN}$.
>
> **Step 4. Static safety factor for brittle ASTM Class 30 gray cast iron:**
> Full $K_t$ applies directly because brittle material cannot yield to relieve the peak:
>
> $$n_{\text{brittle}} = \frac{S_{ut}}{\sigma_{\max}} = \frac{214}{151.40} = 1.41$$
>
> > [!success] Answer
> > (a) $\boxed{\sigma_{\text{nom}} = 62.50\text{ MPa}}$, $\boxed{K_t = 2.42}$, $\boxed{\sigma_{\max} = 151.4\text{ MPa}}$.
> > (b) Ductile AISI 1020 steel: $\boxed{n_{\text{ductile}} = 3.36}$ (no local yielding, $n_{\text{local}} = 1.39$).
> > (c) Brittle Class 30 cast iron: $\boxed{n_{\text{brittle}} = 1.41}$ (less than half the safety margin despite almost identical tensile strength).

## 3. Notch sensitivity and fatigue stress concentration

Experimental rotating-beam fatigue tests on notched bars reveal a consistent physical fact: **under cyclic loading, most engineering metals suffer a smaller endurance-limit penalty than the theoretical elastic factor $K_t$ predicts**. The reason lies in the steep stress gradient right behind a sharp notch. Fatigue crack initiation does not happen at a mathematical point; it requires cyclic plastic slip across a finite microstructural volume (one or several grains). Because the stress drops rapidly over a fraction of a millimeter away from a small fillet, the average stress across that critical grain volume is lower than the theoretical surface peak $K_t \sigma_{\text{nom}}$.

> [!info] Fatigue Stress Concentration Factor and Notch Sensitivity
> The **fatigue stress concentration factor** $K_f$ (or $K_{fs}$ in shear) is the experimentally observed ratio of the endurance limit of a smooth, notch-free specimen to the endurance limit of a notched specimen of the same net section:
>
> $$K_f = \frac{S_{e,\text{notch-free}}}{S_{e,\text{notched}}}$$
>
> **Notch sensitivity** $q$ (or $q_s$ in shear) measures how closely the material's actual fatigue penalty approaches the full theoretical elasticity penalty, on a scale from $q = 0$ (totally insensitive, $K_f = 1$) to $q = 1$ (fully sensitive, $K_f = K_t$):
>
> $$q = \frac{K_f - 1}{K_t - 1} \iff K_f = 1 + q(K_t - 1)$$
>
> $$q_s = \frac{K_{fs} - 1}{K_{ts} - 1} \iff K_{fs} = 1 + q_s(K_{ts} - 1)$$

### 3.1 Neuber and Peterson equations for $q$

Two empirical models give $q$ directly as a function of the notch radius $r$ and a material constant that shrinks as the material gets stronger and finer-grained:

1. **Neuber's equation** (*Shigley* 11th ed., Eq. 6-34 and 6-35, standard for steels and wrought aluminum):
   $$q = \frac{1}{1 + \dfrac{\sqrt{a}}{\sqrt{r}}}$$
   where $\sqrt{a}$ is the **Neuber constant**. For steels (with $S_{ut}$ in $\text{kpsi}$ and $\sqrt{a}$ in $\sqrt{\text{in}}$; multiply by $\sqrt{25.4} = 5.0398$ to convert to $\sqrt{\text{mm}}$):
   - **Bending or axial loading** ($50 \le S_{ut} \le 250\text{ kpsi}$, i.e., $340 \le S_{ut} \le 1720\text{ MPa}$):
     $$\sqrt{a}_{\text{in}} = 0.246 - 3.08 \times 10^{-3} S_{ut} + 1.51 \times 10^{-5} S_{ut}^2 - 2.67 \times 10^{-8} S_{ut}^3$$
   - **Torsion (shear loading)** ($50 \le S_{ut} \le 220\text{ kpsi}$, i.e., $340 \le S_{ut} \le 1520\text{ MPa}$):
     $$\sqrt{a}_{\text{in}} = 0.190 - 2.51 \times 10^{-3} S_{ut} + 1.35 \times 10^{-5} S_{ut}^2 - 2.67 \times 10^{-8} S_{ut}^3$$

2. **Peterson's equation** (simpler linear-radius form often cited alongside Neuber):
   $$q = \frac{1}{1 + \dfrac{\alpha}{r}}$$
   where $\alpha$ is a material length parameter ($\alpha \approx 0.25\text{ mm}$ for low-strength annealed steels, $\alpha \approx 0.064\text{ mm}$ for quenched-and-tempered alloy steels, and $\alpha \approx 0.51\text{ mm}$ for aluminum alloys).

![[14.2-03-notch-sensitivity-neuber.webp|560]]
*Neuber notch sensitivity $q$ (solid curves, bending/axial) and $q_s$ (dashed curve, torsion at $S_{ut} = 1000\text{ MPa}$) versus notch radius $r$ for steels, with Example 3 points marked for AISI 4140 and AISI 1020 at $r = 3.0\text{ mm}$.*

Three physical trends in the notch-sensitivity curves govern material selection in real machine design:
- **Stronger steels are far more notch-sensitive.** Raising $S_{ut}$ from $400\text{ MPa}$ to $1400\text{ MPa}$ shrinks the Neuber grain-averaging length $\sqrt{a}$ sharply and pushes $q$ close to $1.0$. Upgrading a sharply notched shaft from mild steel to high-strength quenched-and-tempered steel often produces a disappointingly small fatigue gain unless the fillet radius is also enlarged.
- **Larger notch radii have higher $q$ (even though $K_t$ drops).** A large fillet has a gentler stress gradient, so more grains sit near peak stress and $q \to 1$. The net effect of increasing $r$ is still strongly beneficial because $K_t$ falls much faster than $q$ rises.
- **Gray cast iron has very low external notch sensitivity ($q \approx 0.20$).** Its microstructure is already riddled with sharp graphite flakes that act as internal stress risers, so adding an external machined notch causes relatively little extra fatigue degradation.

### 3.2 Mean-stress concentration factor and textbook conventions

Under fluctuating loading ($\sigma_m \neq 0$ and $\sigma_a \neq 0$), $K_f$ always multiplies the **alternating** stress component ($\sigma_a = K_f \sigma_{a,\text{nom}}$). How should you treat the **mean** stress component $\sigma_m$?

**Dowling / Shigley rule for $K_{fm}$:**
- If the local peak stress stays elastic, $K_f |\sigma_{\max,\text{nom}}| < S_y$, then $K_{fm} = K_f$.
- If the local peak exceeds yield on the first load cycle, $K_f |\sigma_{\max,\text{nom}}| > S_y$, localized yielding caps the maximum local stress at $S_y$ and lowers the effective mean-stress concentration factor to:
  $$K_{fm} = \frac{S_y - K_f \sigma_{a,\text{nom}}}{|\sigma_{m,\text{nom}}|}$$
- If $K_f |\sigma_{\max,\text{nom}} - \sigma_{\min,\text{nom}}| > 2S_y$ (reversed yielding on every cycle), $K_{fm} = 0$.

In conservative board-exam and introductory *Shigley* fatigue calculations, designers routinely apply $K_f$ to both $\sigma_a$ and $\sigma_m$ (i.e., $K_{fm} = K_f$) and then run a separate first-cycle yield check (Langer line).

> [!warning] Where $K_f$ Goes: Shigley vs. Khurmi Convention
> In *Shigley* (11th ed., Ch. 6), **$K_f$ multiplies the nominal stress** ($\sigma_a = K_f \sigma_{a,\text{nom}}$) and the endurance limit $S_e$ does not contain $K_f$. In *Khurmi* (Ch. 6) and some older board solutions, the stress concentration modifying factor $k_e = 1/K_f$ **divides the endurance limit** ($S_e' = S_e / K_f$) while stresses remain nominal. For a purely alternating load with zero mean stress, both methods give the exact same factor of safety. **Never do both at once**, or you double-count the notch penalty! When a mean stress is present, multiplying $\sigma_a$ by $K_f$ (Shigley) is physically cleaner because each loading mode (bending $K_f$ vs. torsion $K_{fs}$) can have its own concentration factor.

> [!example] Example 3. Neuber Notch Sensitivity, $K_f$, $K_{fs}$, and $K_{fm}$ on a Stepped Shaft
> A stepped shaft reduces from $D = 50\text{ mm}$ to $d = 32\text{ mm}$ with a shoulder fillet radius $r = 3.0\text{ mm}$. From Peterson's charts, the theoretical factors at this fillet are $K_t = 1.82$ (bending) and $K_{ts} = 1.48$ (torsion).
> (a) For AISI 4140 Q&T steel ($S_{ut} = 950\text{ MPa}$, $S_y = 780\text{ MPa}$), compute the Neuber notch sensitivities $q$ and $q_s$ and the fatigue stress concentration factors $K_f$ and $K_{fs}$.
> (b) Repeat for mild AISI 1020 steel ($S_{ut} = 420\text{ MPa}$) and compare.
> (c) If the AISI 4140 shaft carries a nominal fluctuating bending stress with $\sigma_{m,\text{nom}} = 260\text{ MPa}$ and $\sigma_{a,\text{nom}} = 240\text{ MPa}$, find the mean-stress concentration factor $K_{fm}$.
>
> **Given:** $r = 3.0\text{ mm}$, $K_t = 1.82$, $K_{ts} = 1.48$, $S_{ut,4140} = 950\text{ MPa} = 137.79\text{ kpsi}$, $S_{y,4140} = 780\text{ MPa}$, $S_{ut,1020} = 420\text{ MPa} = 60.92\text{ kpsi}$.
>
> **Step 1. AISI 4140 Q&T steel ($S_{ut} = 137.79\text{ kpsi}$):**
>
> $$\sqrt{a}_{b,\text{in}} = 0.246 - 3.08 \times 10^{-3}(137.79) + 1.51 \times 10^{-5}(137.79)^2 - 2.67 \times 10^{-8}(137.79)^3 = 0.03846\text{ in}^{1/2}$$
>
> $$\sqrt{a}_b = 0.03846 \times \sqrt{25.4} = 0.1938\text{ mm}^{1/2}$$
>
> $$q = \frac{1}{1 + 0.1938/\sqrt{3.0}} = \frac{1}{1 + 0.1119} = 0.899$$
>
> $$K_f = 1 + q(K_t - 1) = 1 + 0.899(1.82 - 1) = 1.737$$
>
> For torsion ($\sqrt{a}_t$):
>
> $$\sqrt{a}_{t,\text{in}} = 0.190 - 2.51 \times 10^{-3}(137.79) + 1.35 \times 10^{-5}(137.79)^2 - 2.67 \times 10^{-8}(137.79)^3 = 0.03062\text{ in}^{1/2}$$
>
> $$\sqrt{a}_t = 0.03062 \times \sqrt{25.4} = 0.1543\text{ mm}^{1/2}$$
>
> $$q_s = \frac{1}{1 + 0.1543/\sqrt{3.0}} = 0.918, \qquad K_{fs} = 1 + 0.918(1.48 - 1) = 1.441$$
>
> **Step 2. Mild AISI 1020 steel ($S_{ut} = 60.92\text{ kpsi}$):**
>
> $$\sqrt{a}_{b,\text{in}} = 0.246 - 3.08 \times 10^{-3}(60.92) + 1.51 \times 10^{-5}(60.92)^2 - 2.67 \times 10^{-8}(60.92)^3 = 0.1084\text{ in}^{1/2}$$
>
> $$\sqrt{a}_b = 0.1084 \times \sqrt{25.4} = 0.5462\text{ mm}^{1/2}$$
>
> $$q = \frac{1}{1 + 0.5462/\sqrt{3.0}} = 0.760, \qquad K_f = 1 + 0.760(1.82 - 1) = 1.623$$
>
> Similarly for torsion: $\sqrt{a}_t = 0.4090\text{ mm}^{1/2}$, $q_s = 0.809$, $K_{fs} = 1.388$.
>
> **Step 3. Mean-stress concentration factor $K_{fm}$ for AISI 4140:**
> Check whether the peak concentrated stress exceeds $S_y$:
>
> $$K_f (\sigma_{m,\text{nom}} + \sigma_{a,\text{nom}}) = 1.737(260 + 240) = 868.7\text{ MPa} > S_y = 780\text{ MPa}$$
>
> Localized first-cycle yielding occurs, so $K_{fm}$ drops below $K_f$:
>
> $$K_{fm} = \frac{S_y - K_f \sigma_{a,\text{nom}}}{\sigma_{m,\text{nom}}} = \frac{780 - 1.737(240)}{260} = \frac{780 - 416.9}{260} = 1.396$$
>
> > [!success] Answer
> > (a) AISI 4140 Q&T: $\boxed{q = 0.90}$, $\boxed{K_f = 1.74}$, $\boxed{q_s = 0.92}$, $\boxed{K_{fs} = 1.44}$.
> > (b) AISI 1020: $\boxed{q = 0.76}$, $\boxed{K_f = 1.62}$, $\boxed{q_s = 0.81}$, $\boxed{K_{fs} = 1.39}$. The higher-strength alloy steel feels nearly $90\%$ of the full bending concentration, versus $76\%$ for mild steel.
> > (c) Because local yielding caps the first-cycle peak at $S_y$, $\boxed{K_{fm} = 1.40}$ (instead of $1.74$).

## 4. Static failure theories for ductile materials

A tensile test gives only one yield number: the uniaxial yield strength $S_y$ (measured with $\sigma_1 = S_y$ and $\sigma_2 = \sigma_3 = 0$). A real machine component sits in a multiaxial stress state ($\sigma_1 \ge \sigma_2 \ge \sigma_3$). A **static failure theory** converts any multiaxial stress state into a single equivalent scalar stress that can be compared directly against $S_y$.

Ductile metals (steels, aluminum alloys, brass, titanium with $\varepsilon_f \ge 5\%$) yield by **dislocation slip along shear planes**. Hydrostatic pressure ($\sigma_1 = \sigma_2 = \sigma_3 = -p$) changes volume without producing shear stress on any plane and therefore cannot cause yielding of a solid metal. Both modern ductile failure theories respect this physical fact: they depend strictly on **stress differences** ($\sigma_1 - \sigma_2$, $\sigma_2 - \sigma_3$, $\sigma_3 - \sigma_1$).

### 4.1 Maximum shear stress theory (MSS / Tresca)

**Physical hypothesis:** Yielding begins when the **absolute maximum shear stress** in the component reaches the maximum shear stress at yielding in a uniaxial tensile test ($\tau_y = S_y / 2$).

$$\tau_{\max,\text{abs}} = \frac{\sigma_1 - \sigma_3}{2} \le \frac{S_y}{2n} \iff \sigma_1 - \sigma_3 \le \frac{S_y}{n} \implies n_{\text{MSS}} = \frac{S_y}{\sigma_1 - \sigma_3}$$

where the three 3D principal stresses are strictly ordered as $\sigma_1 \ge \sigma_2 \ge \sigma_3$.

> [!warning] The 3D Zero-Principal-Stress Trap in Plane Stress
> For a plane-stress element ($\sigma_z = 0$), compute the two in-plane principal stresses $\sigma_A$ and $\sigma_B$, then **insert $\sigma_C = 0$ and sort all three** before applying Tresca:
> - If $\sigma_A$ and $\sigma_B$ have **opposite signs** ($\sigma_A > 0 > \sigma_B$), then $\sigma_1 = \sigma_A$, $\sigma_2 = 0$, $\sigma_3 = \sigma_B$, so $\sigma_1 - \sigma_3 = \sigma_A - \sigma_B$ (in-plane shear governs).
> - If $\sigma_A$ and $\sigma_B$ have the **same sign** (both positive: $\sigma_A \ge \sigma_B > 0$), then $\sigma_1 = \sigma_A$, $\sigma_2 = \sigma_B$, $\sigma_3 = 0$, so $\sigma_1 - \sigma_3 = \sigma_A$ (out-of-plane shear governs!). Using $\sigma_A - \sigma_B$ when both are positive seriously overestimates the factor of safety.

For the common shaft or beam plane-stress case where $\sigma_y = 0$ (uniaxial normal stress $\sigma_x$ plus shear $\tau_{xy}$), $\sigma_A$ and $\sigma_B$ always have opposite signs (or one is zero), so Tresca simplifies directly to:

$$\sigma_{\text{Tresca}} = \sqrt{\sigma_x^2 + 4\tau_{xy}^2}, \qquad n_{\text{MSS}} = \frac{S_y}{\sqrt{\sigma_x^2 + 4\tau_{xy}^2}}$$

### 4.2 Distortion energy theory (DE / von Mises / Hencky)

**Physical hypothesis:** Total strain energy per unit volume splits into a hydrostatic volume-change part (which does not cause yielding) and a **distortion (shape-change) energy** part. Yielding begins when the distortion energy per unit volume reaches the distortion energy at yielding in a uniaxial tensile test. Defining the **von Mises equivalent stress** $\sigma'$:

$$\sigma' = \sqrt{\frac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}}, \qquad n_{\text{DE}} = \frac{S_y}{\sigma'}$$

In **plane stress** ($\sigma_3 = 0$), you do not even need to compute principal stresses first:

$$\sigma' = \sqrt{\sigma_A^2 - \sigma_A \sigma_B + \sigma_B^2} = \sqrt{\sigma_x^2 - \sigma_x \sigma_y + \sigma_y^2 + 3\tau_{xy}^2}$$

And for a shaft or beam element with $\sigma_y = 0$:

$$\sigma' = \sqrt{\sigma_x^2 + 3\tau_{xy}^2}, \qquad n_{\text{DE}} = \frac{S_y}{\sqrt{\sigma_x^2 + 3\tau_{xy}^2}}$$

### 4.3 Yield envelopes and the load-line factor of safety

Plotting $\sigma_A / S_y$ versus $\sigma_B / S_y$ in plane stress places the **Tresca hexagon strictly inside the von Mises ellipse**. The two theories agree identically at all six vertices of the hexagon (uniaxial tension/compression and equibiaxial tension/compression) and diverge most along the **pure-shear line** ($\sigma_B = -\sigma_A$):
Tresca predicts shear yield at $S_{sy} = 0.500\,S_y$, whereas von Mises predicts $S_{sy} = S_y / \sqrt{3} = 0.577\,S_y$.

Thus **Tresca is always equal to or more conservative than von Mises**, with a maximum difference of $(0.577 - 0.500)/0.500 = 15.5\%$ in pure shear. Experimental yield data for ductile steels, aluminum, and brass cluster tightly along the **von Mises ellipse**, which is why von Mises is the default yield contour in FEA and modern *Shigley* design, while Tresca remains popular for conservative hand calculations and ASME shaft equations.

![[14.2-04-ductile-failure-envelopes.webp|500]]
*Ductile static yield envelopes in plane stress showing the Tresca hexagon inscribed inside the von Mises ellipse, the 15.5% pure-shear conservatism gap, and the proportional load-line factor of safety $n = OB/OA$ for Example 4a.*

**Proportional vs. non-proportional loading:** The scalar ratio $n = S_y / \sigma'$ assumes **proportional loading**, meaning every applied load scales upward together by the same multiplier $n$ along a straight ray from the origin ($O \to A \to B$) so that $n = OB/OA$. If one load is fixed (such as dead weight or bolt preload) while another load varies, you must find the multiplier on the varying load only, rather than scaling the entire stress tensor uniformly.

### 4.4 Uneven-strength ductile materials (Ductile Coulomb-Mohr)

When a ductile material has noticeably different yield strengths in tension and compression ($S_{yt} \neq S_{yc}$, as in certain magnesium alloys or cold-worked polymers), Tresca generalizes to **Ductile Coulomb-Mohr (DCM)**:

$$\frac{\sigma_1}{S_{yt}} - \frac{\sigma_3}{S_{yc}} = \frac{1}{n} \quad (\text{for } \sigma_1 \ge 0 \ge \sigma_3)$$

When $S_{yt} = S_{yc} = S_y$, DCM reduces immediately to Tresca.

> [!example] Example 4. Ductile Static Failure: Tresca vs. von Mises and the 3D Principal-Stress Trap
> A ductile steel link ($S_y = 360\text{ MPa}$) is checked under two plane-stress states:
> - **Case (a):** $\sigma_x = +140\text{ MPa}$, $\sigma_y = +80\text{ MPa}$, $\tau_{xy} = +45\text{ MPa}$.
> - **Case (b):** Pure torsion $\tau_{xy} = 110\text{ MPa}$ ($\sigma_x = \sigma_y = 0$).
> Compute the static factor of safety under Maximum Shear Stress (Tresca) and Distortion Energy (von Mises) for both cases.
>
> **Case (a):**
>
> **Step 1. In-plane principal stresses:**
>
> $$\sigma_{A,B} = \frac{140 + 80}{2} \pm \sqrt{\left(\frac{140 - 80}{2}\right)^2 + 45^2} = 110 \pm \sqrt{30^2 + 45^2} = 110 \pm 54.08\text{ MPa}$$
>
> $$\sigma_A = 164.08\text{ MPa}, \qquad \sigma_B = 55.92\text{ MPa}$$
>
> **Step 2. Order all three 3D principal stresses ($\sigma_z = 0$):**
>
> $$\sigma_1 = 164.08\text{ MPa}, \qquad \sigma_2 = 55.92\text{ MPa}, \qquad \sigma_3 = 0$$
>
> **Step 3. Tresca (MSS) factor of safety:**
>
> $$\tau_{\max,\text{abs}} = \frac{\sigma_1 - \sigma_3}{2} = \frac{164.08 - 0}{2} = 82.04\text{ MPa}$$
>
> $$n_{\text{MSS}} = \frac{S_y}{\sigma_1 - \sigma_3} = \frac{360}{164.08} = 2.19$$
>
> *(Trap check: using the in-plane shear $\tau_{\text{in-plane}} = 54.08\text{ MPa}$ would give a dangerously wrong $n = 180/54.08 = 3.33$!)*
>
> **Step 4. von Mises (DE) factor of safety:**
>
> $$\sigma' = \sqrt{\sigma_A^2 - \sigma_A \sigma_B + \sigma_B^2} = \sqrt{164.08^2 - (164.08)(55.92) + 55.92^2} = 144.48\text{ MPa}$$
>
> $$n_{\text{DE}} = \frac{S_y}{\sigma'} = \frac{360}{144.48} = 2.49$$
>
> **Case (b) Pure torsion ($\tau_{xy} = 110\text{ MPa}$):**
>
> $$n_{\text{MSS}} = \frac{0.500\,S_y}{\tau_{xy}} = \frac{180}{110} = 1.64$$
>
> $$n_{\text{DE}} = \frac{S_y / \sqrt{3}}{\tau_{xy}} = \frac{207.85}{110} = 1.89$$
>
> Percentage gap: $(1.890 - 1.636)/1.636 = 15.5\%$.
>
> > [!success] Answer
> > - Case (a): $\boxed{n_{\text{MSS}} = 2.19}$, $\boxed{n_{\text{DE}} = 2.49}$ (out-of-plane shear governs Tresca).
> > - Case (b): $\boxed{n_{\text{MSS}} = 1.64}$, $\boxed{n_{\text{DE}} = 1.89}$ (von Mises is $15.5\%$ higher than Tresca in pure shear).

## 5. Static failure theories for brittle materials

Brittle materials (gray cast iron, concrete, glass, ceramics, hardened steels with $\varepsilon_f < 5\%$) fracture by **cleavage along planes of maximum tensile stress** rather than plastic shear slip, and their ultimate compressive strength is typically **3 to 4 times larger** than their ultimate tensile strength ($S_{uc} \gg S_{ut}$). Because of this asymmetry, ductile theories (which assume $S_{yc} = S_{yt}$) fail completely for brittle parts.

Three brittle static theories appear in *Shigley* and *Khurmi*, ordered from least accurate to most accurate against ASTM gray cast-iron fracture data:

### 5.1 Maximum normal stress theory (MNS / Rankine)

Fracture occurs when the largest principal tensile stress reaches $S_{ut}$ or the largest principal compressive stress reaches $-S_{uc}$:

$$n_{\text{MNS}} = \min\!\left(\frac{S_{ut}}{\sigma_A}\text{ if }\sigma_A > 0,\;\; \frac{S_{uc}}{|\sigma_B|}\text{ if }\sigma_B < 0\right)$$

On the $\sigma_A$–$\sigma_B$ plane, Rankine forms a simple rectangle bounded by $\sigma_A = S_{ut}$, $\sigma_B = S_{ut}$, $\sigma_A = -S_{uc}$, and $\sigma_B = -S_{uc}$. **Critical design flaw:** In Quadrants II and IV (combined tension and compression, including pure torsion where $\sigma_A = -\sigma_B = \tau$), real cast-iron test data fall **inside** the Rankine rectangle. Rankine therefore overpredicts safety in Quadrant IV and is **unsafe for design** whenever tension and compression act together.

### 5.2 Brittle Coulomb-Mohr theory (BCM)

BCM connects the tensile failure limit $(S_{ut}, 0)$ linearly to the compressive failure limit $(0, -S_{uc})$ in Quadrants II and IV, producing a straight-line interaction between tension and compression:

| Stress quadrant ($\sigma_A \ge \sigma_B$) | Brittle Coulomb-Mohr (BCM) equation | Modified Mohr (MM) equation |
|---|---|---|
| **Quadrant I** ($\sigma_A \ge \sigma_B \ge 0$) | $\dfrac{\sigma_A}{S_{ut}} = \dfrac{1}{n}$ | $\dfrac{\sigma_A}{S_{ut}} = \dfrac{1}{n}$ |
| **Quadrant IV** ($\sigma_A > 0 > \sigma_B$), with $\left|\dfrac{\sigma_B}{\sigma_A}\right| \le 1$ | $\dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ | $\dfrac{\sigma_A}{S_{ut}} = \dfrac{1}{n}$ |
| **Quadrant IV** ($\sigma_A > 0 > \sigma_B$), with $\left|\dfrac{\sigma_B}{\sigma_A}\right| > 1$ | $\dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ | $\dfrac{S_{uc} - S_{ut}}{S_{uc} S_{ut}}\sigma_A - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ |
| **Quadrant III** ($0 \ge \sigma_A \ge \sigma_B$) | $-\dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ | $-\dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ |

### 5.3 Modified Mohr theory (MM)

Cast-iron fracture experiments show that a moderate compressive stress ($|\sigma_B| \le \sigma_A$, including pure torsion) does **not** reduce the tensile fracture strength below $S_{ut}$, whereas a large compressive stress ($|\sigma_B| > \sigma_A$) does. **Modified Mohr** keeps the vertical boundary $\sigma_A = S_{ut}$ down to the point $(S_{ut}, -S_{ut})$ and then slopes linearly to $(0, -S_{uc})$. In Quadrant IV with $|\sigma_B/\sigma_A| > 1$, Modified Mohr sits cleanly between conservative BCM and non-conservative Rankine, making it the **preferred static design theory for brittle materials** in *Shigley*.

![[14.2-05-brittle-failure-envelopes.webp|520]]
*Brittle static failure envelopes for ASTM Class 30 gray cast iron ($S_{ut} = 210\text{ MPa}$, $S_{uc} = 750\text{ MPa}$) comparing Rankine (MNS), Brittle Coulomb-Mohr (BCM), and Modified Mohr (MM), with the Example 5 stress state and proportional load line plotted in Quadrant IV.*

> [!tip] Quick fact
> Two older failure theories still appear occasionally in *Khurmi* Ch. 5 board-exam questions: **Maximum Principal Strain (Saint-Venant)**, which checks $\sigma_1 - \nu(\sigma_2 + \sigma_3) \le S_y/n$, and **Maximum Total Strain Energy (Haigh)**, which checks $\sqrt{\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu(\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1)} \le S_y/n$. Neither is used in modern design because both wrongly predict failure under high hydrostatic pressure, so memorize them strictly for recognition when a board question names them explicitly.

> [!example] Example 5. Brittle Cast-Iron Housing Under Quadrant IV Combined Stress
> An ASTM Class 30 gray cast-iron housing ($S_{ut} = 210\text{ MPa}$, $S_{uc} = 750\text{ MPa}$) experiences a critical plane-stress state (already including geometric stress concentration) of $\sigma_x = +60\text{ MPa}$, $\sigma_y = -180\text{ MPa}$, and $\tau_{xy} = 85\text{ MPa}$. Determine the static factor of safety using (a) Maximum Normal Stress (Rankine), (b) Brittle Coulomb-Mohr (BCM), and (c) Modified Mohr (MM).
>
> **Given:** $S_{ut} = 210\text{ MPa}$, $S_{uc} = 750\text{ MPa}$, $\sigma_x = 60\text{ MPa}$, $\sigma_y = -180\text{ MPa}$, $\tau_{xy} = 85\text{ MPa}$.
>
> **Step 1. In-plane principal stresses:**
>
> $$\sigma_{A,B} = \frac{60 + (-180)}{2} \pm \sqrt{\left(\frac{60 - (-180)}{2}\right)^2 + 85^2} = -60 \pm \sqrt{120^2 + 85^2} = -60 \pm 147.05\text{ MPa}$$
>
> $$\sigma_A = +87.05\text{ MPa}, \qquad \sigma_B = -207.05\text{ MPa}$$
>
> Since $\sigma_A > 0 > \sigma_B$, the stress state lies in **Quadrant IV**. Check the magnitude ratio:
>
> $$\left|\frac{\sigma_B}{\sigma_A}\right| = \frac{207.05}{87.05} = 2.38 > 1$$
>
> **Step 2. Maximum Normal Stress (Rankine):**
>
> $$n_{\text{MNS}} = \min\!\left(\frac{210}{87.05},\;\frac{750}{207.05}\right) = \min(2.41,\; 3.62) = 2.41$$
>
> **Step 3. Brittle Coulomb-Mohr (BCM):**
>
> $$\frac{1}{n_{\text{BCM}}} = \frac{\sigma_A}{S_{ut}} - \frac{\sigma_B}{S_{uc}} = \frac{87.05}{210} - \frac{-207.05}{750} = 0.4145 + 0.2761 = 0.6906 \implies n_{\text{BCM}} = 1.45$$
>
> **Step 4. Modified Mohr (MM), using the $|\sigma_B/\sigma_A| > 1$ branch:**
>
> $$\frac{1}{n_{\text{MM}}} = \frac{S_{uc} - S_{ut}}{S_{uc} S_{ut}}\sigma_A - \frac{\sigma_B}{S_{uc}} = \frac{750 - 210}{(750)(210)}(87.05) - \frac{-207.05}{750}$$
>
> $$\frac{1}{n_{\text{MM}}} = (0.003429)(87.05) + 0.2761 = 0.2985 + 0.2761 = 0.5746 \implies n_{\text{MM}} = 1.74$$
>
> > [!success] Answer
> > $\boxed{n_{\text{MNS}} = 2.41}$ (unsafe in Q4), $\boxed{n_{\text{BCM}} = 1.45}$ (conservative), $\boxed{n_{\text{MM}} = 1.74}$ (recommended for brittle design).

## 6. Integrated design workflow

When you size or verify a real component in Machine Design 1, combined stresses, stress concentrations, notch sensitivity, and failure theories operate together as a single decision chain rather than isolated textbook chapters.

![[14.2-06-design-decision-and-goodman-langer.webp|600]]
*Left: complete design decision map selecting static ductile, static brittle, fluctuating fatigue, and LEFM fracture checks. Right: Modified Goodman, ASME-elliptic, and Langer first-cycle yield lines plotted for Example 7.*

### 6.1 Closed-form ductile static sizing with axial thrust

For a solid circular shaft of diameter $d$ carrying steady bending moment $M$ and steady torque $T$ (with $\sigma_y = 0$, zero axial thrust):
Under Distortion Energy (von Mises):

$$d = \left[\frac{32n}{\pi S_y}\sqrt{M^2 + \frac{3}{4}T^2}\right]^{1/3}$$

Under Maximum Shear Stress (Tresca), with equivalent twisting moment $T_e = \sqrt{M^2 + T^2}$:

$$d = \left[\frac{32n}{\pi S_y}\sqrt{M^2 + T^2}\right]^{1/3} = \left[\frac{16n}{\pi (S_y/2)}T_e\right]^{1/3}$$

When an **axial thrust** $F_a$ is also present, $\sigma_a = 4F_a / (\pi d^2)$ scales as $1/d^2$ while bending and torsion scale as $1/d^3$, so no simple cube-root closed form exists. The clean two-step design procedure is: (1) compute a trial diameter $d_0$ neglecting $F_a$ using the closed-form equation above, then (2) bump $d$ up to the next standard millimeter size and verify $n_{\text{DE}}$ or $n_{\text{MSS}}$ directly with $\sigma_x = \sigma_a + \sigma_b$.

> [!example] Example 6. Solid Shaft Sizing Under Steady Bending, Torsion, and Axial Thrust
> A solid circular AISI 1045 cold-drawn steel shaft ($S_y = 530\text{ MPa}$) transmits a steady torque $T = 1.8\text{ kN}\cdot\text{m}$, a steady bending moment $M = 1.4\text{ kN}\cdot\text{m}$, and a steady axial tensile thrust $F_a = 35\text{ kN}$. Determine the minimum required shaft diameter $d$ for a static factor of safety $n = 2.5$ using (a) Distortion Energy (von Mises) and (b) Maximum Shear Stress (Tresca).
>
> **Given:** $S_y = 530\text{ MPa}$, $n = 2.5$, $T = 1.8 \times 10^6\text{ N}\cdot\text{mm}$, $M = 1.4 \times 10^6\text{ N}\cdot\text{mm}$, $F_a = 35\,000\text{ N}$.
>
> **Step 1. Trial diameters neglecting axial thrust ($F_a = 0$):**
>
> $$d_{\text{DE},0} = \left[\frac{32(2.5)}{\pi (530)}\sqrt{(1.4 \times 10^6)^2 + 0.75(1.8 \times 10^6)^2}\right]^{1/3} = \left[0.04805 \times 2.0952 \times 10^6\right]^{1/3} = 46.52\text{ mm}$$
>
> $$d_{\text{MSS},0} = \left[\frac{32(2.5)}{\pi (530)}\sqrt{(1.4 \times 10^6)^2 + (1.8 \times 10^6)^2}\right]^{1/3} = \left[0.04805 \times 2.2804 \times 10^6\right]^{1/3} = 47.85\text{ mm}$$
>
> **Step 2. Include axial thrust $F_a = 35\text{ kN}$ and verify standard sizes:**
> Solving $\sqrt{\left(\frac{4F_a}{\pi d^2} + \frac{32M}{\pi d^3}\right)^2 + 3\left(\frac{16T}{\pi d^3}\right)^2} = \frac{530}{2.5} = 212\text{ MPa}$ numerically gives $d_{\text{DE}} = 47.56\text{ mm}$.
>
> Check standard $d = 48\text{ mm}$ for DE:
>
> $$\sigma_a = \frac{4(35\,000)}{\pi (48)^2} = 19.34\text{ MPa}, \qquad \sigma_b = \frac{32(1.4 \times 10^6)}{\pi (48)^3} = 128.94\text{ MPa}$$
>
> $$\sigma_x = 19.34 + 128.94 = 148.29\text{ MPa}, \qquad \tau = \frac{16(1.8 \times 10^6)}{\pi (48)^3} = 82.89\text{ MPa}$$
>
> $$\sigma' = \sqrt{148.29^2 + 3(82.89)^2} = 206.40\text{ MPa} \implies n_{\text{DE}} = \frac{530}{206.40} = 2.57 \ge 2.5$$
>
> For Tresca (MSS), solving with $4\tau^2$ gives $d_{\text{MSS}} = 48.79\text{ mm}$. Check standard $d = 50\text{ mm}$:
>
> $$\sigma_a = 17.83\text{ MPa}, \qquad \sigma_b = 114.08\text{ MPa}, \qquad \sigma_x = 131.91\text{ MPa}, \qquad \tau = 73.34\text{ MPa}$$
>
> $$2\tau_{\max} = \sqrt{131.91^2 + 4(73.34)^2} = 197.27\text{ MPa} \implies n_{\text{MSS}} = \frac{530}{197.27} = 2.69 \ge 2.5$$
>
> > [!success] Answer
> > (a) Distortion Energy (von Mises): exact minimum $\boxed{d_{\text{DE}} = 47.6\text{ mm}}$ (select **$48\text{ mm}$**, $n_{\text{DE}} = 2.57$).
> > (b) Maximum Shear Stress (Tresca): exact minimum $\boxed{d_{\text{MSS}} = 48.8\text{ mm}}$ (select **$50\text{ mm}$**, $n_{\text{MSS}} = 2.69$).

### 6.2 Combined fluctuating loading with Goodman and Langer checks

When a notched ductile shaft carries combined fluctuating bending and torsion, apply the appropriate fatigue stress concentration factor ($K_f$ to bending/axial, $K_{fs}$ to torsion) to the alternating and mean components, then combine them separately into a **von Mises alternating stress** $\sigma'_a$ and a **von Mises mean stress** $\sigma'_m$ (*Shigley* Ch. 6 & Ch. 7, feeding directly into [[Variable Stresses and Fatigue]] and [[Shaft Design]]):

$$\sigma'_a = \sqrt{\sigma_{a}^2 + 3\tau_a^2}, \qquad \sigma'_m = \sqrt{\sigma_{m}^2 + 3\tau_m^2}$$

Next, check **both** infinite-life fatigue and first-cycle static yielding:
1. **Modified Goodman fatigue factor of safety:**
   $$\frac{1}{n_f} = \frac{\sigma'_a}{S_e} + \frac{\sigma'_m}{S_{ut}}$$
2. **ASME-elliptic fatigue factor of safety** (less conservative, tracks experimental shaft data closer):
   $$\frac{1}{n_f} = \sqrt{\left(\frac{\sigma'_a}{S_e}\right)^2 + \left(\frac{\sigma'_m}{S_y}\right)^2}$$
3. **Langer first-cycle yield check:**
   $$n_y = \frac{S_y}{\sigma'_a + \sigma'_m}$$
   (The Langer line is a conservative linear bound on first-cycle yielding because it sums $\sigma'_a + \sigma'_m$ directly; the exact peak von Mises yield check is $n_{y,\text{exact}} = S_y / \sqrt{(\sigma_a + \sigma_m)^2 + 3(\tau_a + \tau_m)^2}$.)

### 6.3 Linear elastic fracture mechanics (LEFM) override

Yield and ultimate strength theories assume a continuous, crack-free solid. If a component is thick, made of a high-strength low-toughness alloy (such as maraging steel or 7075-T6 aluminum), or contains a known manufacturing or inspection flaw of half-length $a$, brittle fracture can occur well below $S_y$. In that regime, **LEFM overrides static yield theories**:

$$K_I = \beta \sigma \sqrt{\pi a} \le \frac{K_{Ic}}{n}$$

where $K_I$ is the Mode I stress intensity factor ($\text{MPa}\sqrt{\text{m}}$), $\beta$ is the dimensionless geometry factor ($\beta = 1.0$ for a central crack in an infinite plate; $\beta \approx 1.12$ for an edge crack), and $K_{Ic}$ is the plane-strain fracture toughness (introduced in [[Introduction to Machine Design]]).

> [!example] Example 7. Integrated Design Check: Stepped Shaft Under Reversed Bending and Steady Torsion
> A rotating stepped shaft of AISI 1045 CD steel ($S_{ut} = 625\text{ MPa}$, $S_y = 530\text{ MPa}$, corrected endurance limit $S_e = 215\text{ MPa}$) has a critical fillet of diameter $d = 35\text{ mm}$ with fatigue stress concentration factors $K_f = 1.68$ (bending) and $K_{fs} = 1.38$ (torsion). It transmits a steady torque $T_m = 450\text{ N}\cdot\text{m}$ ($T_a = 0$) while carrying a completely reversed bending moment $M_a = 320\text{ N}\cdot\text{m}$ ($M_m = 0$). Using the conservative Shigley convention ($K_{fm} = K_f$, $K_{fsm} = K_{fs}$), compute $\sigma'_a$, $\sigma'_m$, the Modified Goodman factor of safety $n_f$, the ASME-elliptic factor of safety, and the Langer first-cycle yield factor of safety $n_y$. Which failure mode governs?
>
> **Given:** $d = 35\text{ mm}$, $S_{ut} = 625\text{ MPa}$, $S_y = 530\text{ MPa}$, $S_e = 215\text{ MPa}$, $K_f = 1.68$, $K_{fs} = 1.38$, $M_a = 320 \times 10^3\text{ N}\cdot\text{mm}$, $T_m = 450 \times 10^3\text{ N}\cdot\text{mm}$.
>
> **Step 1. Nominal and concentrated alternating and mean stresses:**
>
> $$\sigma_{a,\text{nom}} = \frac{32M_a}{\pi d^3} = \frac{32(320 \times 10^3)}{\pi (35)^3} = 76.02\text{ MPa}$$
>
> $$\sigma_a = K_f \sigma_{a,\text{nom}} = (1.68)(76.02) = 127.72\text{ MPa}, \qquad \sigma_m = 0$$
>
> $$\tau_{m,\text{nom}} = \frac{16T_m}{\pi d^3} = \frac{16(450 \times 10^3)}{\pi (35)^3} = 53.45\text{ MPa}$$
>
> $$\tau_m = K_{fs}\tau_{m,\text{nom}} = (1.38)(53.45) = 73.77\text{ MPa}, \qquad \tau_a = 0$$
>
> **Step 2. von Mises equivalent alternating and mean stresses:**
>
> $$\sigma'_a = \sqrt{\sigma_a^2 + 3\tau_a^2} = 127.72\text{ MPa}$$
>
> $$\sigma'_m = \sqrt{\sigma_m^2 + 3\tau_m^2} = \sqrt{3}(73.77) = 127.77\text{ MPa}$$
>
> **Step 3. Fatigue safety factors (Modified Goodman and ASME-elliptic):**
>
> $$\frac{1}{n_f} = \frac{\sigma'_a}{S_e} + \frac{\sigma'_m}{S_{ut}} = \frac{127.72}{215} + \frac{127.77}{625} = 0.5940 + 0.2044 = 0.7985 \implies n_{f,\text{Goodman}} = 1.25$$
>
> $$\frac{1}{n_{f,\text{ASME}}} = \sqrt{\left(\frac{127.72}{215}\right)^2 + \left(\frac{127.77}{530}\right)^2} = \sqrt{0.3529 + 0.0581} = 0.6411 \implies n_{f,\text{ASME}} = 1.56$$
>
> **Step 4. First-cycle static yield check (Langer and exact von Mises):**
>
> $$n_{y,\text{Langer}} = \frac{S_y}{\sigma'_a + \sigma'_m} = \frac{530}{127.72 + 127.77} = 2.07$$
>
> $$n_{y,\text{exact}} = \frac{S_y}{\sqrt{\sigma_a^2 + 3\tau_m^2}} = \frac{530}{\sqrt{127.72^2 + 3(73.77)^2}} = \frac{530}{180.66} = 2.93$$
>
> > [!success] Answer
> > $\boxed{\sigma'_a = 127.7\text{ MPa}}$, $\boxed{\sigma'_m = 127.8\text{ MPa}}$, $\boxed{n_{f,\text{Goodman}} = 1.25}$ ($n_{f,\text{ASME}} = 1.56$), $\boxed{n_{y,\text{Langer}} = 2.07}$ ($n_{y,\text{exact}} = 2.93$). **Infinite-life fatigue governs** over first-cycle yielding.

## 7. Self-checks

> [!question]- 1. Why does a solid circular shaft under vertical bending and torsion sometimes require checking a point on the neutral axis as well as the top fiber?
> > [!success]- Answer
> > Bending stress peaks at the top and bottom fibers where transverse shear is zero, whereas transverse shear $\tau_v = \frac{4}{3}(V/A)$ peaks at the neutral axis where bending stress is zero. Torsional shear $\tau_t$ is maximum everywhere on the outer surface, so on one side of the neutral axis $\tau_t$ and $\tau_v$ add directly. On short, stubby pins ($L/d \le 1$) where bending moment is small, the neutral-axis side element can govern over the top fiber.

> [!question]- 2. Two identical tension plates with a central hole ($K_t = 2.4$) are loaded statically to the same stress. One is ductile AISI 1020 steel ($S_y = 210\text{ MPa}$) and the other is brittle ASTM Class 30 cast iron ($S_{ut} = 214\text{ MPa}$). Why does the cast-iron plate have less than half the static safety factor?
> > [!success]- Answer
> > In the ductile steel plate, if local stress at the hole edge reaches $S_y$, the tiny yielded zone plastically deforms and sheds load to neighboring fibers, so static failure depends on the nominal net-section stress $\sigma_{\text{nom}}$. The brittle cast-iron plate cannot yield to relieve the peak; fracture begins as soon as the local peak $K_t \sigma_{\text{nom}}$ reaches $S_{ut}$.

> [!question]- 3. A designer replaces a mild-steel stepped shaft ($S_{ut} = 420\text{ MPa}$) with a quenched-and-tempered alloy steel ($S_{ut} = 1100\text{ MPa}$) without enlarging a sharp shoulder fillet ($r = 0.5\text{ mm}$). Why does the fatigue life improve far less than the $2.6\times$ increase in $S_{ut}$?
> > [!success]- Answer
> > Two penalties compound at high strength: (1) Neuber notch sensitivity $q$ rises sharply with $S_{ut}$, pushing $K_f$ almost all the way up to the full theoretical $K_t$, and (2) the surface finish factor $k_a$ drops more steeply for higher-strength machined steels. Enlarging the fillet radius $r$ and improving surface finish are essential to realize the benefit of a stronger steel.

> [!question]- 4. A ductile steel plate is in equibiaxial tension ($\sigma_A = \sigma_B = +200\text{ MPa}$, $\sigma_z = 0$) with $S_y = 300\text{ MPa}$. A student computes $\tau_{\max} = (\sigma_A - \sigma_B)/2 = 0$ and concludes that Tresca gives an infinite safety factor. What went wrong?
> > [!success]- Answer
> > The student forgot the third principal stress $\sigma_3 = \sigma_z = 0$. The ordered 3D principal stresses are $(200, 200, 0)\text{ MPa}$, so the absolute maximum shear stress is out-of-plane: $\tau_{\max,\text{abs}} = (200 - 0)/2 = 100\text{ MPa}$. Both Tresca and von Mises give the exact same factor of safety: $n = 300/200 = 1.50$.

> [!question]- 5. Why is the Maximum Normal Stress (Rankine) theory acceptable for gray cast iron in Quadrant I (biaxial tension) yet dangerous in Quadrant IV (tension plus compression)?
> > [!success]- Answer
> > In Quadrant I, experimental brittle fracture points follow $\sigma_A = S_{ut}$ closely, so Rankine, BCM, and Modified Mohr all agree. In Quadrant IV, a large transverse compressive stress lowers the tensile stress required for cleavage fracture, so real fracture data fall well inside the Rankine corner $(S_{ut}, -S_{uc})$. Modified Mohr or Brittle Coulomb-Mohr must be used instead.

> [!question]- 6. In a rotating shaft carrying steady torque $T_m$ and completely reversed bending $M_a$, why is the bending stress placed in $\sigma'_a$ while the torsional shear stress is placed in $\sigma'_m$?
> > [!success]- Answer
> > As the shaft rotates $180^\circ$, a fixed point on the outer surface moves from the tensile side of the bending moment to the compressive side on every revolution, so bending is completely reversed ($\sigma_a \neq 0, \sigma_m = 0$). A steady transmitted torque produces a constant shear stress in the same direction on that rotating surface element at all angles, so torsion is purely mean ($\tau_m \neq 0, \tau_a = 0$).

## Board-Exam Solving Guide (Under 3 Minutes)

| Problem pattern | Cue in the problem stem | Fast equation / move | Primary trap to avoid |
|---|---|---|---|
| **1. Combined stress screening** | Cantilever bracket, shaft with $F_a + M + T$, or thin-walled tank with pressure + torque | Compute $\sigma_a, \sigma_b, \tau_t, \tau_v$; screen Point A ($\sigma_a + \sigma_b$, $\tau_t$) and Point B ($\sigma_a$, $\tau_t + \tau_v$) | Pick the fiber where $\sigma_a$ and $\sigma_b$ have the same sign |
| **2. Notch & stress concentration** | Stepped fillet, plate with hole, $K_t$, $q$, or $K_f$ given | Compute $\sigma_{\text{nom}}$ on the **net/smaller** section; use $K_t$ for static brittle, $K_f = 1 + q(K_t - 1)$ for fatigue | Using gross area $wt$ instead of $(w-d)t$, or double-counting $K_f$ on both $\sigma_a$ and $S_e$ |
| **3. Ductile static check** | Steel or aluminum with $S_y$ given, asking for $n$ or minimum $d$ | For $\sigma_y = 0$, skip Mohr's circle: $\sigma' = \sqrt{\sigma_x^2 + 3\tau^2}$ (DE) and $2\tau_{\max} = \sqrt{\sigma_x^2 + 4\tau^2}$ (MSS) | Forgetting $\sigma_3 = 0$ in Tresca when $\sigma_A$ and $\sigma_B$ have the same sign |
| **4. Brittle static check** | Cast iron with $S_{ut}$ and $S_{uc}$ given, especially in Quadrant IV | Use $n = S_{ut}/\sigma_A$ in Q1; in Q4 use BCM ($\sigma_A/S_{ut} - \sigma_B/S_{uc} = 1/n$) or Modified Mohr | Dropping the minus sign on $\sigma_B < 0$ (both terms must add in $1/n$) |
| **5. Fluctuating shaft check** | Rotating shaft with reversed $M_a$, steady $T_m$, $S_e, S_{ut}, S_y, K_f, K_{fs}$ | Set $\sigma'_a = K_f\sigma_{a,\text{nom}}$ and $\sigma'_m = \sqrt{3}\,K_{fs}\tau_{m,\text{nom}}$; check Goodman $n_f$ and Langer $n_y$ | Omitting $\sqrt{3}$ when converting steady torsional shear $\tau_m$ into $\sigma'_m$ |

## Appendix A. Formula sheet

### Combined stress components for a solid circular shaft

| Quantity | Formula | Units / notes |
|---|---|---|
| Axial normal stress | $\sigma_a = \dfrac{4F_a}{\pi d^2}$ | MPa ($F_a$ in N, $d$ in mm) |
| Bending normal stress | $\sigma_b = \dfrac{32M}{\pi d^3}$ | MPa ($M$ in N$\cdot$mm, $d$ in mm) |
| Torsional shear stress | $\tau_t = \dfrac{16T}{\pi d^3}$ | MPa ($T$ in N$\cdot$mm, $d$ in mm) |
| Transverse shear stress (max at NA) | $\tau_{v,\max} = \dfrac{4}{3}\dfrac{V}{A} = \dfrac{16V}{3\pi d^2}$ | MPa (for rectangle, $\frac{3}{2}V/A$) |
| Thin-walled cylinder ($r/t \ge 10$) | $\sigma_h = \dfrac{pr}{t},\;\; \sigma_l = \dfrac{pr}{2t}$ | MPa ($p$ internal pressure) |

### Stress concentration and notch sensitivity

| Quantity | Formula | Notes |
|---|---|---|
| Theoretical concentration | $K_t = \dfrac{\sigma_{\max}}{\sigma_{\text{nom}}},\;\; K_{ts} = \dfrac{\tau_{\max}}{\tau_{\text{nom}}}$ | $\sigma_{\text{nom}}$ on net/minimum section |
| Elliptical hole (Inglis) | $K_t = 1 + \dfrac{2a}{b} = 1 + 2\sqrt{\dfrac{a}{\rho}}$ | $K_t = 3$ for circle in infinite plate |
| Fatigue concentration factor | $K_f = 1 + q(K_t - 1),\;\; K_{fs} = 1 + q_s(K_{ts} - 1)$ | $0 \le q \le 1$ |
| Neuber notch sensitivity | $q = \dfrac{1}{1 + \sqrt{a}/\sqrt{r}}$ | $\sqrt{a}$ from Shigley Eq. 6-35 |
| Peterson notch sensitivity | $q = \dfrac{1}{1 + \alpha/r}$ | $\alpha$ material length (mm) |
| Mean-stress factor (local yield) | $K_{fm} = \dfrac{S_y - K_f \sigma_{a,\text{nom}}}{|\sigma_{m,\text{nom}}|}$ | When $K_f|\sigma_{\max,\text{nom}}| > S_y$ |

### Static failure theories and integrated checks

| Theory | Criterion / Equivalent Stress | Safety Factor $n$ |
|---|---|---|
| Tresca (MSS, 3D ordered $\sigma_1 \ge \sigma_2 \ge \sigma_3$) | $\tau_{\max,\text{abs}} = \dfrac{\sigma_1 - \sigma_3}{2}$ | $n = \dfrac{S_y}{\sigma_1 - \sigma_3}$ |
| von Mises (DE, 3D) | $\sigma' = \sqrt{\dfrac{(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2}{2}}$ | $n = \dfrac{S_y}{\sigma'}$ |
| von Mises (DE, plane stress) | $\sigma' = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}$ | $n = \dfrac{S_y}{\sigma'}$ |
| Ductile Coulomb-Mohr ($S_{yt} \neq S_{yc}$) | $\dfrac{\sigma_1}{S_{yt}} - \dfrac{\sigma_3}{S_{yc}} = \dfrac{1}{n}$ | Q2/Q4 ($\sigma_1 \ge 0 \ge \sigma_3$) |
| Rankine (MNS, brittle) | $\max(\sigma_A/S_{ut},\; -\sigma_B/S_{uc})$ | Unsafe in Q2/Q4 |
| Brittle Coulomb-Mohr (BCM, Q4) | $\dfrac{\sigma_A}{S_{ut}} - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ | $\sigma_A > 0 > \sigma_B$ |
| Modified Mohr (MM, Q4, $|\sigma_B/\sigma_A| > 1$) | $\dfrac{S_{uc} - S_{ut}}{S_{uc} S_{ut}}\sigma_A - \dfrac{\sigma_B}{S_{uc}} = \dfrac{1}{n}$ | Preferred brittle theory |
| Combined fluctuating (von Mises + Goodman) | $\dfrac{1}{n_f} = \dfrac{\sigma'_a}{S_e} + \dfrac{\sigma'_m}{S_{ut}}$ | $\sigma'_a = \sqrt{\sigma_a^2+3\tau_a^2}$, $\sigma'_m = \sqrt{\sigma_m^2+3\tau_m^2}$ |
| Langer first-cycle yield check | $n_y = \dfrac{S_y}{\sigma'_a + \sigma'_m}$ | Conservative static check |
| LEFM fracture override | $K_I = \beta \sigma \sqrt{\pi a} \le \dfrac{K_{Ic}}{n}$ | Crack half-length $a$ in m |

## Appendix B. Board traps

1. **Forgetting $\sigma_3 = 0$ in Tresca for same-sign plane stress.** When $\sigma_A > 0$ and $\sigma_B > 0$, $\tau_{\max,\text{abs}} = \sigma_A / 2$, not $(\sigma_A - \sigma_B)/2$.
2. **Computing $\sigma_{\text{nom}}$ on the gross cross-section instead of the net cross-section.** For a plate with a hole, $\sigma_{\text{nom}} = F/[(w-d)t]$; for a stepped shaft, $\sigma_{\text{nom}}$ uses the smaller diameter $d$.
3. **Double-counting $K_f$ between Shigley and Khurmi conventions.** Either multiply nominal stress by $K_f$ (Shigley) or divide $S_e$ by $K_f$ (Khurmi), never both.
4. **Using bending $K_t$ on a torsional shear stress.** Always use $K_{ts}$ and $q_s$ for torsion; $K_{ts}$ is significantly lower than bending $K_t$ for the same fillet geometry.
5. **Omitting $K_t$ on a static brittle part.** Ductile parts redistribute local peaks by yielding; brittle cast-iron parts fracture immediately at $\sigma_{\max} = K_t \sigma_{\text{nom}}$.
6. **Using Rankine (MNS) in Quadrant IV for cast iron.** Pure torsion and combined tension-compression fall inside the Rankine boundary; use Modified Mohr or Brittle Coulomb-Mohr.
7. **Sign error on $\sigma_B$ in BCM and Modified Mohr.** Because $\sigma_B < 0$ in Quadrant IV, the term $-\sigma_B / S_{uc}$ is **positive** and increases $1/n$ (lowering the safety factor).
8. **Mixing up the $3\tau^2$ and $4\tau^2$ coefficients.** In $\sigma_y = 0$ plane stress, von Mises is $\sqrt{\sigma_x^2 + 3\tau^2}$ ($S_{sy} = 0.577 S_y$) while Tresca is $\sqrt{\sigma_x^2 + 4\tau^2}$ ($S_{sy} = 0.500 S_y$).
9. **Forgetting $\sqrt{3}$ when putting steady torsion into Goodman.** Mean torsional shear $\tau_m$ enters $\sigma'_m$ as $\sqrt{3}\,\tau_m$, not $\tau_m$.
10. **Assuming a stronger steel always fixes a notched fatigue failure.** Higher $S_{ut}$ raises $q$ toward $1.0$ and lowers the machined surface factor $k_a$; enlarging the fillet radius $r$ often gives a larger safety gain.
11. **Scaling fixed loads in non-proportional loading.** The formula $n = S_y / \sigma'$ assumes every load increases proportionally; if gravity or preload is fixed, solve for the multiplier on the varying load alone.
12. **Checking only the top fiber on short stubby pins.** When $L/d \le 1$, transverse shear $\tau_v = \frac{4}{3}(V/A)$ adds to $\tau_t$ on one side of the neutral axis and can govern over bending.

## Appendix C. Source index

### Source coverage mapping

| Source | Chapters / sections | Covered in this pack |
|---|---|---|
| Budynas & Nisbett, *Shigley's Mechanical Engineering Design* (11th ed.) | Ch. 3 (Combined stresses, $K_t$), Ch. 5 (Tresca, von Mises, DCM, BCM, MM, LEFM), Ch. 6 (Neuber $q$, $K_f$, $K_{fm}$, Goodman, ASME-elliptic, Langer) | Sections 1-6, Examples 1-7, Appendices A-B |
| Khurmi & Gupta, *A Textbook of Machine Design* (14th ed.) | Ch. 5 Arts. 5.6-5.14 (pp. 145-179, combined stresses and 5 failure theories), Ch. 6 (pp. 181-223, stress concentration, $K_t$, $q$, $K_f$, combined variable stresses) | Sections 1-6, convention flags, Appendix B |
| Mallare, *Machine Design 1* Lecture Decks | Lesson 01 (static failure theories, working stress), Lesson 03 (combined shaft loading, $T_e$, $M_e$, ASME) | Sections 1, 4, 6; bridged to [[Introduction to Machine Design]] and [[Shaft Design]] |
| Pilkey & Pilkey, *Peterson's Stress Concentration Factors* (3rd ed.) | Finite-width plate with hole; stepped round shaft with shoulder fillet (bending and torsion) | Section 2, Example 2, Example 3, Figure 14.2-02 |

### Figure Manifest (`.webp` assets)

| File | Section | Content / data basis |
|---|---|---|
| `14.2-01-combined-loading-critical-points.webp` | Section 1 | Cantilever shaft under $F_x, F_y, T$ with Point A and Point B stress elements |
| `14.2-02-stress-flow-and-kt-curves.webp` | Section 2 | Force-flow lines at a shoulder fillet and Peterson/Shigley $K_t, K_{ts}$ curves |
| `14.2-03-notch-sensitivity-neuber.webp` | Section 3 | Neuber $q$ and $q_s$ vs. notch radius $r$ for steels ($S_{ut} = 400$ to $1400\text{ MPa}$) |
| `14.2-04-ductile-failure-envelopes.webp` | Section 4 | Plane-stress von Mises ellipse vs. Tresca hexagon with Example 4a load line |
| `14.2-05-brittle-failure-envelopes.webp` | Section 5 | Rankine, BCM, and Modified Mohr envelopes for ASTM Class 30 cast iron + Example 5 |
| `14.2-06-design-decision-and-goodman-langer.webp` | Section 6 | Failure-theory selection map and Example 7 Goodman / ASME / Langer plot |
