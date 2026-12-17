---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional)"
subtopic:
  - Adhesive bonding and shear-lag mechanics
  - Interference and shrink-fit Lame stress analysis
  - Friction torque and thermal assembly
  - Cantilever, annular, and torsional snap-fit design
concepts:
  - Volkersen shear-lag and Goland-Reissner peel stress
  - effective overlap length and adhesive joint geometry
  - anaerobic retaining compounds
  - Lame thick-walled cylinder contact pressure
  - hub hoop stress, von Mises bore check, and friction torque
  - shrink-fit heating and cryogenic cooling
  - cantilever snap-fit strain, tapered arms, and mating force
  - annular and torsional snap-fits
sources:
  - "Budynas and Nisbett, Shigley's Mechanical Engineering Design (11th ed.), Ch. 3 (Press and Shrink Fits) and Ch. 9 (Adhesive Bonding)"
  - "DIN 7190-1:2017 Interference Fits - Calculation and Design Rules"
  - "Covestro / Bayer MaterialScience, Snap-Fit Joints for Plastics: A Design Guide"
  - "Volkersen (1938) and Goland & Reissner (1944) lap-joint shear-lag and peel models"
  - "Mallare, Chapter 2 Tolerance and Manufacturing Allowance; Chapter 4 Keys and Coupling"
status: unread
board-subject: MD
tags:
  - machine-design-1
  - reading-pack
  - optional
needs:
  - "[[Tolerances and Manufacturing Allowances]]"
  - "[[Keys and Couplings]]"
---
# Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional)

> [!abstract] Overview
> - **Section 1** compares adhesive bonding, interference shrink fits, and snap-fit joints against keyed and bolted connections for machine design.
> - **Section 2** covers structural adhesives and anaerobic retaining compounds, derives Volkersen shear-lag concentration and Goland-Reissner peel effects in lap joints, and works Example 1.
> - **Section 3** extends [[Tolerances and Manufacturing Allowances]] and [[Keys and Couplings]] to Lame thick-walled cylinder contact pressure, hub bore von Mises and brittle hoop checks, friction torque capacity, and shrink-fit heating in Examples 2 and 3.
> - **Section 4** develops cantilever, annular, and torsional snap-fit design using Bayer/Covestro strain limits, tapered-beam deflection, and friction-modified mating forces in Example 4.
> - **Section 5** provides six folded self-checks, followed by the 3-Minute Solving Guide and Appendices A through C.

**Sources.** Budynas and Nisbett, *Shigley's Mechanical Engineering Design in SI Units* (11th ed.), Section 3-16 (*Press and Shrink Fits*, pp. 139-140) and Section 9-9 (*Adhesive Bonding*, pp. 508-515), cited as *(Shigley 11e, Sec. 3-16, p. 139 / Sec. 9-9, p. 508)*; DIN 7190-1:2017 (*Interference Fits*), cited as *(DIN 7190-1)*; Covestro / Bayer MaterialScience, *Snap-Fit Joints for Plastics: A Design Guide*, cited as *(Bayer Snap-Fit Guide)*; Volkersen (1938) and Goland & Reissner (1944) lap-joint mechanics; Mallare, *Chapter 2* and *Chapter 4*, cited via [[Tolerances and Manufacturing Allowances]] and [[Keys and Couplings]].

**How to read this pack.** Section 1 frames the selection trade-offs among the three keyless joining methods. Sections 2, 3, and 4 each pair physical behavior with working equations and complete numerical examples. Section 5 tests conceptual traps, and the Solving Guide condenses all four calculation workflows for rapid exam execution.

**Assumed background.** Limit arithmetic, ISO 286 fit codes (such as `50 H7/s6`), and linear thermal expansion ($\Delta d = \alpha\,d\,\Delta T$) come from [[Tolerances and Manufacturing Allowances]]. Shaft torsion ($S_s = 16T/(\pi d^3)$), keyway strength loss (H. F. Moore's factor and the ASME 25 % rule), and keyed hub connections come from [[Keys and Couplings]] and [[Shaft Design]]. Distortion-energy (von Mises) and maximum-shear-stress (Tresca) failure criteria come from [[Introduction to Machine Design]].

## 1. Non-threaded, keyless joining in machine design

Every bolt hole or keyseat carved into a structural member removes cross-sectional area and introduces a sharp stress concentration. In [[Keys and Couplings]], cutting a standard keyway into a shaft reduces its torsional strength by roughly 25 % under the ASME rule and concentrates fatigue cracks at the keyseat corners. When a designer needs to join thin sheet panels, lock a high-speed rotor hub without unbalance, or snap a molded polymer cover onto an instrument housing in two seconds without screws, mechanical fasteners give way to **keyless, non-threaded joints**.

![[adv-01-keyless-joints-overview.webp|520]]
*Three keyless joining families: (a) continuous shear across an adhesive bondline, (b) radial contact pressure in an interference shrink fit, and (c) elastic deflection of a molded cantilever snap-fit.*

Each of the three methods carries load through a distinct physical mechanism:

- **Adhesive bonding** bridges two surfaces with a thin cured polymer layer that transfers load continuously in shear over a broad area rather than at discrete bolt holes.
- **Interference and shrink fits** trap elastic radial compression between an oversized shaft and an undersized bore. The resulting contact pressure $p$ resists slip by dry or boundary friction.
- **Snap-fit joints** mold a compliant beam, ring, or torsion bar directly into one part so it deflects elastically over a ramp during assembly and returns to a zero-strain undercut.

| Feature | Adhesive bonding | Interference / shrink fit | Snap-fit joint |
|---|---|---|---|
| Primary load path | Bondline shear | Interface radial pressure and friction | Elastic hook interlock |
| Keyway or hole needed | No | No | No |
| Typical materials | Metals, composites, plastics | Metals (steel, cast iron, aluminum, bronze) | Thermoplastics (ABS, PC, PA, POM, PP) |
| Disassembly | Difficult (solvent or heat destroys bond) | Difficult (hydraulic press or thermal puller) | Easy if $\beta < 90^\circ$; permanent if $\beta = 90^\circ$ |
| Main failure risk | Peel or cleavage at overlap ends | Hub bore yielding or brittle hoop fracture | Root bending strain exceeding $\varepsilon_{\text{all}}$ |

> [!tip] Quick fact
> Interference shrink fits transmit torque around the full $360^\circ$ circumference without cutting a keyway, avoiding the ASME 25 % keyway strength penalty and eliminating backlash under reversing loads.

## 2. Structural adhesive bonding

Picture two steel brackets glued face to face with a 0.15 mm film of two-part epoxy. Unlike a single bolt that squeezes all of its load through two small hole walls, the cured polymer wets microscopic peaks and valleys across the entire overlap and spreads the force over square centimeters of surface. That continuous load path makes adhesive bonding valuable for thin skins, dissimilar metals (such as aluminum to steel, where galvanic corrosion would attack a bare fastener), and sealed enclosures. *(Shigley 11e, Sec. 9-9, p. 508)*

### 2.1 Adhesive families in mechanical design

Selecting an adhesive starts with the substrate, service temperature, gap size, and cure mechanism:

| Adhesive family | Typical shear strength (MPa) | Gap filling | Service temperature | Primary machine-design use |
|---|---|---|---|---|
| Two-part epoxy | 15 to 35 | Good (up to 1.5 mm) | $-50\ ^\circ\text{C}$ to $150\ ^\circ\text{C}$ | Structural metal-to-metal and composite lap joints |
| Toughened acrylic / methacrylate | 15 to 28 | Good (up to 1.0 mm) | $-40\ ^\circ\text{C}$ to $120\ ^\circ\text{C}$ | Structural joints on lightly oiled metals; higher peel resistance |
| Anaerobic retaining compound | 15 to 30 | Tight (0.05 to 0.25 mm) | $-55\ ^\circ\text{C}$ to $175\ ^\circ\text{C}$ | Cylindrical shaft-hub joints (augmenting slip or press fits) |
| Cyanoacrylate | 10 to 20 | Very small ($< 0.05\text{ mm}$) | $-40\ ^\circ\text{C}$ to $80\ ^\circ\text{C}$ | Fast fixturing of small elastomers and plastics; poor peel |
| Polyurethane | 5 to 15 | High (flexible) | $-40\ ^\circ\text{C}$ to $90\ ^\circ\text{C}$ | Dissimilar expansion joints needing high peel and impact tolerance |

> [!info] Anaerobic retaining compound
> An **anaerobic retaining compound** is a liquid methacrylate resin that stays liquid in the presence of air and cures into a hard thermoset plastic only when confined between close-fitting metal surfaces (which supply metal-ion catalysis and exclude oxygen).
>
> Application: augments cylindrical press fits or converts a sliding `H7/g6` fit into a rigid shaft-hub lock without thermal distortion.
>
> *(Shigley 11e, Sec. 9-9, p. 509)*

> [!tip] Quick fact
> Anaerobic adhesives require **both** oxygen exclusion and active metal contact (steel, brass, copper) to cure rapidly. Passive metals such as stainless steel, anodized aluminum, or zinc dichromate require a chemical activator.

### 2.2 Shear-lag and peel stress in lap joints

A common beginner mistake is to divide the applied tensile load $F$ by the overlap area $b L$ and assume the adhesive carries a uniform average shear stress:

$$\tau_{\text{avg}} = \frac{F}{b\,L}$$

where $b$ is the bond width and $L$ is the overlap length. Because real adherends stretch elastically under load while the opposite adherend carries zero load at its free tip, **differential strain forces almost all of the shear transfer into the two ends of the overlap**. Volkersen (1938) modeled both adherends as elastic bars and the adhesive as a pure shear layer, obtaining the shear-lag parameter $\omega$:

$$\omega = \sqrt{\frac{G_a}{t_a}\left(\frac{1}{E_1\,t_1} + \frac{1}{E_2\,t_2}\right)}$$

where $G_a$ is the adhesive shear modulus, $t_a$ is the bondline thickness, and $E_1, t_1$ and $E_2, t_2$ are the elastic moduli and thicknesses of the two adherends. The reciprocal $1/\omega$ has units of length and defines the **characteristic shear-lag length** over which load transfers between adherends. For identical adherends ($E_1 t_1 = E_2 t_2 = E t$), the peak shear stress at both ends ($x = \pm L/2$) is:

$$\tau_{\max} = \frac{F\,\omega}{2\,b}\,\coth\!\left(\frac{\omega\,L}{2}\right)$$

Notice what happens as the overlap length $L$ grows large ($\omega L / 2 > 2.5$, so $\coth(\omega L/2) \approx 1.01$): $\tau_{\max}$ approaches a floor of $F \omega / (2 b)$ and **becomes independent of $L$**. Doubling an already long overlap barely raises joint strength because the middle of the bondline sits nearly unloaded.

![[adv-02-adhesive-shear-lag-peel.webp|480]]
*Volkersen shear stress and eccentricity-driven peel stress along a single-lap joint: both peak sharply at the overlap ends ($x = \pm L/2$) while the center carries little load.*

On top of shear lag, a single-lap joint has an **eccentric load path** because the two plates are offset by $t + t_a$. As load $F$ increases, the joint bends locally to align the forces, creating **transverse peel tension** $\sigma_{\text{peel}}$ at the overlap ends (analyzed by Goland and Reissner, 1944). Structural adhesives tolerate shear well but fail readily in peel or cleavage. *(Shigley 11e, Ch. 9)*

> [!tip] Quick fact
> Beyond an effective overlap length of roughly $L \approx 4/\omega$ to $5/\omega$, a longer single-lap joint adds almost no load capacity. To raise capacity, **increase bond width $b$** or switch to a **double-lap, stepped-lap, or scarf joint** to eliminate bending peel.

### 2.3 Joint geometry and surface preparation rules

1. **Design for shear, eliminate peel:** Use double-lap joints (symmetric load path, zero net eccentricity), scarf joints (tapered adherends keep shear nearly uniform), or beveled overlap ends (reduces local stiffness jump at $x = \pm L/2$).
2. **Control bondline thickness ($t_a \approx 0.05\text{ to }0.25\text{ mm}$):** Too thin ($< 0.02\text{ mm}$) starves the joint and drives $\omega$ higher; too thick ($> 0.5\text{ mm}$) traps air voids and lowers shear strength. Glass spacer beads or machined shoulders hold $t_a$ uniform.
3. **Prepare the surface:** Degrease with solvent, abrade or grit-blast to remove weak oxide layers and create mechanical interlocking, and bond before re-oxidation.

> [!example] Worked Example 1. Single-lap shear-lag peak stress and effective length
> Two 3.0 mm thick steel plates ($E = 200\ \text{GPa}$) of width $b = 25\ \text{mm}$ are bonded in a single-lap joint with overlap $L = 40\ \text{mm}$ using a structural epoxy ($G_a = 800\ \text{MPa}$, bondline thickness $t_a = 0.15\ \text{mm}$). The joint carries a tensile load $F = 12\ \text{kN}$. Find (a) the nominal average shear stress $\tau_{\text{avg}}$, (b) the Volkersen shear-lag parameter $\omega$ and characteristic transfer length $1/\omega$, and (c) the peak end shear stress $\tau_{\max}$ and stress concentration ratio $\tau_{\max}/\tau_{\text{avg}}$. *(Research problem built on Volkersen 1938 and Shigley 11e, Ch. 9)*
>
> **Basis.** Linear-elastic adherends and adhesive under Volkersen pure-shear-lag assumptions ($E_1 t_1 = E_2 t_2$); peel bending ignored for this shear-lag check.
>
> **Part (a): Nominal average shear stress**
>
> $\tau_{\text{avg}} = \dfrac{F}{b\,L}$
>
> $\tau_{\text{avg}} = \dfrac{12\,000\ \text{N}}{(25\ \text{mm})(40\ \text{mm})} = 12.00\ \text{MPa}$
>
> **Part (b): Shear-lag parameter $\omega$ and characteristic length**
>
> $\omega = \sqrt{\dfrac{G_a}{t_a}\left(\dfrac{1}{E_1 t_1} + \dfrac{1}{E_2 t_2}\right)}$
>
> $\omega = \sqrt{\dfrac{800\ \text{MPa}}{0.15\ \text{mm}}\left(\dfrac{2}{200\,000\ \text{MPa} \times 3.0\ \text{mm}}\right)} = \sqrt{5333.33 \times 3.3333 \times 10^{-6}} = 0.1333\ \text{mm}^{-1}$
>
> $\dfrac{1}{\omega} = \dfrac{1}{0.1333\ \text{mm}^{-1}} = 7.50\ \text{mm}$
>
> **Part (c): Peak end shear stress and concentration ratio**
>
> $\dfrac{\omega L}{2} = \dfrac{0.1333\ \text{mm}^{-1} \times 40\ \text{mm}}{2} = 2.667$
>
> $\tau_{\max} = \dfrac{F\,\omega}{2\,b}\,\coth\!\left(\dfrac{\omega L}{2}\right) = \dfrac{(12\,000\ \text{N})(0.1333\ \text{mm}^{-1})}{2(25\ \text{mm})}\,\coth(2.667) = (32.00\ \text{MPa})(1.0097) = 32.31\ \text{MPa}$
>
> $K_{\text{lag}} = \dfrac{\tau_{\max}}{\tau_{\text{avg}}} = \dfrac{32.31\ \text{MPa}}{12.00\ \text{MPa}} = 2.69$
>
> > [!success] Answer
> > (a) $\tau_{\text{avg}} = \mathbf{12.00\ \text{MPa}}$; (b) $\omega = \mathbf{0.1333\ \text{mm}^{-1}}$, characteristic length $1/\omega = \mathbf{7.50\ \text{mm}}$; (c) peak end shear stress $\tau_{\max} = \mathbf{32.31\ \text{MPa}}$ (**2.69 times** the average stress; because $\coth(2.667) = 1.0097$, any $L$ beyond 40 mm lowers $\tau_{\max}$ by less than 1 %).

## 3. Interference and shrink-fit mechanics

Picture a steel turbine disc or gear hub heated in an induction coil until its bore expands by a few hundredths of a millimeter, slid onto a room-temperature steel shaft, and left to cool. As the hub contracts back toward its machined bore diameter, the rigid shaft blocks it. The hub bore stays stretched in hoop tension while the shaft outer surface is squeezed in radial compression, locking the two parts together across the entire contact band with zero keyway and zero backlash.

In [[Tolerances and Manufacturing Allowances]], we computed the **diametral interference** $\delta$ from ISO 286 limits ($\delta_{\min} = \text{LL}_{\text{shaft}} - \text{UL}_{\text{hole}}$ and $\delta_{\max} = \text{UL}_{\text{shaft}} - \text{LL}_{\text{hole}}$) and found the heating temperature $\Delta T$ needed to assemble the joint. Here we convert that interference $\delta$ into **contact pressure $p$**, **hub and shaft stresses**, and **transmissible torque $T$**.

### 3.1 Lame contact pressure from interference

Treating the outer hub (inner bore $d$, outer diameter $d_o$, modulus $E_o$, Poisson's ratio $\nu_o$) as a thick-walled cylinder under internal pressure $p$, and the inner shaft (outer diameter $d$, inner bore $d_i$ or $0$ if solid, modulus $E_i$, Poisson's ratio $\nu_i$) as a cylinder under external pressure $p$, the sum of the hub bore radial expansion and shaft surface radial compression must equal the radial interference $\delta/2$. Solving Lame's thick-walled cylinder equations gives the **general interference contact pressure**: *(Shigley 11e, Sec. 3-16, pp. 139-140; DIN 7190-1)*

$$p = \frac{\delta}{d\left[\dfrac{1}{E_o}\left(\dfrac{d_o^2 + d^2}{d_o^2 - d^2} + \nu_o\right) + \dfrac{1}{E_i}\left(\dfrac{d^2 + d_i^2}{d^2 - d_i^2} - \nu_i\right)\right]}$$

where $\delta$ is the **diametral** interference (shaft OD minus hub bore ID, in mm) and $d$ is the nominal interface diameter (mm). Be careful not to plug radial interference ($\delta/2$) into a formula written for diametral interference ($\delta$).

When **both hub and shaft are the same material** ($E_o = E_i = E$, $\nu_o = \nu_i = \nu$) and the **shaft is solid** ($d_i = 0$), the Poisson terms cancel and the equation simplifies cleanly to:

$$p = \frac{E\,\delta}{2\,d}\left(1 - \frac{d^2}{d_o^2}\right) = \frac{E\,\delta}{2\,d}\left(\frac{d_o^2 - d^2}{d_o^2}\right)$$

> [!info] Diametral interference ($\delta$)
> **Diametral interference** is the difference between the shaft outside diameter and the hub bore diameter before assembly: $\delta = d_{\text{shaft}} - d_{\text{hole}}$.
>
> For an ISO interference fit, $\delta_{\min} = \text{LL}_{\text{shaft}} - \text{UL}_{\text{hole}}$ governs minimum torque capacity, while $\delta_{\max} = \text{UL}_{\text{shaft}} - \text{LL}_{\text{hole}}$ governs hub yielding and assembly heating.
>
> Units: mm (or µm divided by 1000).

> [!tip] Quick fact
> In a same-material solid-shaft shrink fit, $p = \dfrac{E\,\delta}{2\,d}\left(1 - \dfrac{d^2}{d_o^2}\right)$ is independent of Poisson's ratio $\nu$. For dissimilar materials (such as a steel shaft in a cast-iron or aluminum hub), use the full two-term compliance formula.

### 3.2 Hub and shaft stress distribution and failure checks

Once $p$ is known, Lame's equations give the tangential (hoop) stress $\sigma_\theta$ and radial stress $\sigma_r$ at the mating interface ($r = d/2$):

- **Outer hub at the bore ($r = d/2$):**

$$\sigma_{\theta,o} = p\,\frac{d_o^2 + d^2}{d_o^2 - d^2} \quad (\text{tension}), \qquad \sigma_{r,o} = -p \quad (\text{compression})$$

- **Inner shaft at its outer surface ($r = d/2$):**

$$\sigma_{\theta,i} = -p\,\frac{d^2 + d_i^2}{d^2 - d_i^2} \quad (\text{compression}), \qquad \sigma_{r,i} = -p \quad (\text{compression})$$

For a solid shaft ($d_i = 0$), $\sigma_{\theta,i} = \sigma_{r,i} = -p$ (pure hydrostatic compression in the plane, which carries zero shear stress in-plane). **The critical point in a shrink fit is almost always the inner bore of the outer hub**, where hoop tension $\sigma_{\theta,o}$ combines with radial compression $\sigma_{r,o} = -p$. *(Shigley 11e, Ch. 3; DIN 7190-1)*

![[adv-03-lame-shrink-fit-stresses.webp|480]]
*Normalized Lame stress profile across a thick-walled hub ($d = 50$ mm, $d_o = 90$ mm): hoop tension $\sigma_{\theta,o}$, radial compression $\sigma_{r,o}$, and von Mises equivalent stress $\sigma'_o$ all peak at the inner bore.*

Check the hub bore against the material's failure mode ([[Introduction to Machine Design]]):

- **Ductile hub (steel, ductile iron, wrought aluminum):** check **von Mises (distortion-energy) equivalent stress** against yield strength $S_y$:

$$\sigma'_{o} = \sqrt{\sigma_{\theta,o}^2 - \sigma_{\theta,o}\sigma_{r,o} + \sigma_{r,o}^2} = \sqrt{\sigma_{\theta,o}^2 + \sigma_{\theta,o}\,p + p^2} \le \frac{S_{y,\text{hub}}}{n}$$

(Under Tresca maximum shear stress theory, $\tau_{\max,o} = \dfrac{\sigma_{\theta,o} - \sigma_{r,o}}{2} = p\,\dfrac{d_o^2}{d_o^2 - d^2} \le \dfrac{S_{y,\text{hub}}}{2n}$.)

- **Brittle hub (gray cast iron):** cast iron is weak in tension and fails by brittle fracture at the bore, so check maximum principal tensile stress directly against ultimate tensile strength $S_{ut}$:

$$\sigma_{\theta,o} \le \frac{S_{ut,\text{hub}}}{n}$$

### 3.3 Torque capacity, press force, and thermal assembly

Across an engagement length $L$, the cylindrical contact area is $A = \pi d L$ and the total radial normal force is $N = p\,(\pi d L)$. Multiplying by the static friction coefficient $\mu$ gives the **axial slip force** $F_a$ and **transmissible torque** $T$: *(Shigley 11e, Sec. 3-16, p. 140)*

$$F_a = \mu\,p\,(\pi\,d\,L), \qquad T = F_a\,\frac{d}{2} = \frac{1}{2}\,\pi\,\mu\,p\,d^2\,L$$

Typical static friction coefficients $\mu$ are **0.10 to 0.15** for hydraulic press fits (lubricated assembly) and **0.15 to 0.20** for dry thermal shrink fits. For **thermal shrink-fit assembly**, heat the hub (or chill the shaft) using $\Delta d = \alpha\,d\,\Delta T$ from [[Tolerances and Manufacturing Allowances]] to clear the maximum interference $\delta_{\max}$ plus an assembly clearance $c_{\text{asm}}$ (typically $0.015\text{ to }0.030\text{ mm}$):

$$\Delta T_{\text{heat}} = \frac{\delta_{\max} + c_{\text{asm}}}{\alpha_{\text{hub}}\,d}$$

### 3.4 Design pitfalls: fretting fatigue, centrifugal loosening, and relief grooves

1. **Stress concentration and fretting fatigue at hub edges:** The rigid hub edge pinches the bending shaft. This creates a local stress concentration ($K_t \approx 1.5\text{ to }2.5$) and micro-slip (fretting corrosion) that can halve the shaft's fatigue endurance limit. Designers machine **stress-relief grooves** in the hub face or **raise the shaft seat diameter** slightly above the adjacent shaft shoulder with generous fillets.
2. **Centrifugal loosening at high speed:** On high-speed rotors, centrifugal hoop expansion of the hub ($\Delta d_{\text{cent}} \propto \rho \omega^2 d^3 / E$) opens the bore faster than the solid shaft expands, so contact pressure $p$ drops as $\omega^2$ increases.
3. **Differential thermal expansion in service:** As shown in [[Tolerances and Manufacturing Allowances]], heating an aluminum hub around a steel shaft reduces interference by $\Delta = (\alpha_{\text{Al}} - \alpha_{\text{steel}})\,d\,\Delta T$, which can drop $p$ and $T$ to zero at operating temperature.

> [!example] Worked Example 2. Steel-on-steel shrink fit (50 H7/s6): torque, bore check, and heating
> A steel gear hub ($d_o = 90\ \text{mm}$, $L = 60\ \text{mm}$, $E = 207\ \text{GPa}$, $S_y = 380\ \text{MPa}$, $\alpha = 12 \times 10^{-6}\ /^\circ\text{C}$) is shrink-fitted onto a solid steel shaft of nominal diameter $d = 50\ \text{mm}$ using an ISO `50 H7/s6` fit (hole `50 H7`: $50.000$ to $50.025\ \text{mm}$; shaft `50 s6`: $50.043$ to $50.059\ \text{mm}$). Take $\mu = 0.15$ for a dry shrink fit and reference temperature $20\ ^\circ\text{C}$. Find (a) the minimum and maximum contact pressures $p_{\min}$ and $p_{\max}$, (b) the minimum guaranteed torque $T_{\min}$, (c) the hub bore von Mises stress and safety factor at $\delta_{\max}$, and (d) the hub heating temperature for a $0.025\ \text{mm}$ diametral assembly clearance. *(Research problem aligned with Shigley 11e, Ch. 3 and ISO 286 limits)*
>
> **Basis.** Same-material solid-shaft Lame equations; dry shrink-fit friction $\mu = 0.15$; distortion-energy (von Mises) yield check at hub bore.
>
> **Step 1: Diametral interference limits**
>
> $\delta_{\min} = \text{LL}_{\text{shaft}} - \text{UL}_{\text{hole}} = 50.043 - 50.025 = 0.018\ \text{mm}$
>
> $\delta_{\max} = \text{UL}_{\text{shaft}} - \text{LL}_{\text{hole}} = 50.059 - 50.000 = 0.059\ \text{mm}$
>
> **Part (a): Contact pressures**
>
> $p = \dfrac{E\,\delta}{2\,d}\left(1 - \dfrac{d^2}{d_o^2}\right), \quad \text{where } 1 - \dfrac{50^2}{90^2} = 1 - 0.3086 = 0.6914$
>
> $p_{\min} = \dfrac{(207\,000\ \text{MPa})(0.018\ \text{mm})}{2(50\ \text{mm})}(0.6914) = 25.76\ \text{MPa}$
>
> $p_{\max} = \dfrac{(207\,000\ \text{MPa})(0.059\ \text{mm})}{2(50\ \text{mm})}(0.6914) = 84.44\ \text{MPa}$
>
> **Part (b): Minimum guaranteed torque capacity**
>
> $T_{\min} = \dfrac{1}{2}\,\pi\,\mu\,p_{\min}\,d^2\,L$
>
> $T_{\min} = 0.5\,\pi\,(0.15)(25.76\ \text{N/mm}^2)(50\ \text{mm})^2(60\ \text{mm}) = 910\,400\ \text{N}\cdot\text{mm} = 910.4\ \text{N}\cdot\text{m}$
>
> **Part (c): Hub bore stresses and von Mises safety factor at $\delta_{\max}$**
>
> $\sigma_{\theta,o} = p_{\max}\,\dfrac{d_o^2 + d^2}{d_o^2 - d^2} = (84.44\ \text{MPa})\,\dfrac{90^2 + 50^2}{90^2 - 50^2} = (84.44)(1.8929) = 159.82\ \text{MPa}$
>
> $\sigma_{r,o} = -p_{\max} = -84.44\ \text{MPa}$
>
> $\sigma'_o = \sqrt{\sigma_{\theta,o}^2 + \sigma_{\theta,o}\,p_{\max} + p_{\max}^2} = \sqrt{159.82^2 + (159.82)(84.44) + 84.44^2} = 214.87\ \text{MPa}$
>
> $n = \dfrac{S_y}{\sigma'_o} = \dfrac{380\ \text{MPa}}{214.87\ \text{MPa}} = 1.77$
>
> **Part (d): Required hub heating temperature**
>
> $\Delta T_{\text{heat}} = \dfrac{\delta_{\max} + c_{\text{asm}}}{\alpha\,d} = \dfrac{0.059\ \text{mm} + 0.025\ \text{mm}}{(12 \times 10^{-6}\ /^\circ\text{C})(50\ \text{mm})} = 140.0\ ^\circ\text{C}$
>
> $T_{\text{heat}} = 20\ ^\circ\text{C} + 140.0\ ^\circ\text{C} = 160.0\ ^\circ\text{C}$
>
> > [!success] Answer
> > (a) $p_{\min} = \mathbf{25.76\ \text{MPa}}$, $p_{\max} = \mathbf{84.44\ \text{MPa}}$; (b) $T_{\min} = \mathbf{910.4\ \text{N}\cdot\text{m}}$; (c) $\sigma'_o = \mathbf{214.87\ \text{MPa}}$ ($n = \mathbf{1.77}$ against yield); (d) heat the hub to **$160.0\ ^\circ\text{C}$**.

> [!example] Worked Example 3. Dissimilar materials: solid steel shaft pressed into a cast-iron hub
> A solid steel shaft ($d = 60\ \text{mm}$, $E_i = 207\ \text{GPa}$, $\nu_i = 0.30$) is press-fitted into a gray cast-iron pulley hub ($d_o = 110\ \text{mm}$, $L = 75\ \text{mm}$, $E_o = 100\ \text{GPa}$, $\nu_o = 0.25$, $S_{ut} = 200\ \text{MPa}$) with a diametral interference $\delta = 0.050\ \text{mm}$. Taking lubricated press-fit friction $\mu = 0.12$, find (a) the contact pressure $p$, (b) the hub bore hoop stress $\sigma_{\theta,o}$ and brittle safety factor against $S_{ut}$, and (c) the press-fit assembly force $F_{\text{press}}$ and torque capacity $T$. *(Research problem after Shigley 11e, Ch. 3)*
>
> **Basis.** General two-material Lame equation for solid shaft ($d_i = 0$); maximum normal stress criterion for brittle cast iron.
>
> **Part (a): Contact pressure**
>
> $C_{\text{hub}} = \dfrac{1}{E_o}\left(\dfrac{d_o^2 + d^2}{d_o^2 - d^2} + \nu_o\right) = \dfrac{1}{100\,000\ \text{MPa}}\left(\dfrac{110^2 + 60^2}{110^2 - 60^2} + 0.25\right) = 2.0971 \times 10^{-5}\ \text{MPa}^{-1}$
>
> $C_{\text{shaft}} = \dfrac{1 - \nu_i}{E_i} = \dfrac{1 - 0.30}{207\,000\ \text{MPa}} = 3.3816 \times 10^{-6}\ \text{MPa}^{-1}$
>
> $p = \dfrac{\delta}{d\,(C_{\text{hub}} + C_{\text{shaft}})} = \dfrac{0.050\ \text{mm}}{(60\ \text{mm})(2.0971 \times 10^{-5} + 3.3816 \times 10^{-6})\ \text{MPa}^{-1}} = 34.22\ \text{MPa}$
>
> **Part (b): Cast-iron hub hoop stress and safety factor**
>
> $\sigma_{\theta,o} = p\,\dfrac{d_o^2 + d^2}{d_o^2 - d^2} = (34.22\ \text{MPa})\,\dfrac{110^2 + 60^2}{110^2 - 60^2} = (34.22)(1.8471) = 63.21\ \text{MPa}$
>
> $n = \dfrac{S_{ut}}{\sigma_{\theta,o}} = \dfrac{200\ \text{MPa}}{63.21\ \text{MPa}} = 3.16$
>
> **Part (c): Press-fit assembly force and torque capacity**
>
> $F_{\text{press}} = \mu\,p\,(\pi\,d\,L) = (0.12)(34.22\ \text{N/mm}^2)(\pi \times 60\ \text{mm} \times 75\ \text{mm}) = 58\,050\ \text{N} = 58.05\ \text{kN}$
>
> $T = F_{\text{press}}\,\dfrac{d}{2} = (58\,050\ \text{N})(30\ \text{mm}) = 1\,741\,600\ \text{N}\cdot\text{mm} = 1741.6\ \text{N}\cdot\text{m}$
>
> > [!success] Answer
> > (a) $p = \mathbf{34.22\ \text{MPa}}$; (b) $\sigma_{\theta,o} = \mathbf{63.21\ \text{MPa}}$ ($n = \mathbf{3.16}$ against cast-iron fracture); (c) $F_{\text{press}} = \mathbf{58.05\ \text{kN}}$, $T = \mathbf{1741.6\ \text{N}\cdot\text{m}}$.

## 4. Snap-fit joint design

Picture the molded plastic battery door on a handheld multimeter. A flexible tab extends from the cover with a wedge-shaped hook at its tip; as you slide the door shut, the sloped front face of the hook rides up the housing edge, bends the tab inward by 1.5 mm, and then snaps back flat into a pocket so the cover stays latched. **A snap-fit relies on brief, reversible elastic deflection during assembly followed by zero strain once seated.** *(Bayer Snap-Fit Guide)*

### 4.1 Cantilever, annular, and torsional snap-fits

Three geometries cover nearly all industrial snap-fit designs:

- **Cantilever snap-fit:** A straight or tapered beam with a hook at the free end. Easiest to mold, predict, and service.
- **Annular (cylindrical) snap-fit:** A $360^\circ$ mating ridge on a cylinder or cap (such as a snap-on bottle lid or round housing bezel). The mating rim expands in hoop tension $\varepsilon_{\text{hoop}} = y / d$ as it passes the mating bead.
- **Torsional snap-fit:** A rocker arm whose restoring force comes from twisting a short circular or rectangular torsion bar rather than bending a beam. Useful for push-button release latches.

![[adv-04-cantilever-snap-fit.webp|480]]
*Tapered cantilever snap-fit nomenclature: root thickness $h$, arm length $L$, undercut $y$, root fillet $R \ge 0.5h$, lead angle $\alpha$, and return angle $\beta$.*

### 4.2 Cantilever strain, tapering, and mating forces

For a **constant-section rectangular cantilever** of length $L$, thickness $h$, and width $b$ deflected by an undercut $y$ at its tip, elementary beam bending ($\sigma_{\max} = 6 F L / (b h^2)$ and $y = 4 F L^3 / (E_s b h^3)$) gives the peak surface strain at the root: *(Bayer Snap-Fit Guide)*

$$\varepsilon_{\max} = 1.5\,\frac{y\,h}{L^2} \quad \Longleftrightarrow \quad y_{\text{all}} = 0.67\,\frac{\varepsilon_{\text{all}}\,L^2}{h}$$

Because a constant-section cantilever concentrates all bending curvature at the root, the outer half of the beam barely works. **Tapering the beam thickness linearly from $h$ at the root to $h/2$ at the hook** distributes strain more evenly along the arm and raises the allowable deflection by about 63 % for the same peak strain: *(Bayer Snap-Fit Guide)*

$$y_{\text{all, tapered}} = 1.09\,\frac{\varepsilon_{\text{all}}\,L^2}{h} \quad \Longleftrightarrow \quad \varepsilon_{\max,\text{ tapered}} = \frac{y\,h}{1.09\,L^2}$$

The **deflection force** $P$ needed to bend a constant-section arm by $y$ is:

$$P = \frac{E_s\,b\,h^3\,y}{4\,L^3} = \frac{b\,h^2\,E_s\,\varepsilon_{\max}}{6\,L}$$

where $E_s$ is the polymer's **secant modulus** at the operating strain (polymers exhibit nonlinear stress-strain curves above ~1 % strain, so $E_s$ is slightly lower than initial tangent modulus $E$). Pushing the sloped hook past the mating edge also has to overcome sliding friction $\mu$, giving the **mating (insertion) force** $W_{\text{in}}$ for lead angle $\alpha$: *(Bayer Snap-Fit Guide)*

$$W_{\text{in}} = P\,\frac{\mu + \tan\alpha}{1 - \mu\,\tan\alpha}$$

Replacing $\alpha$ with the **return angle** $\beta$ gives the **pull-out (retention) force** $W_{\text{out}}$. When $\mu \tan\beta \ge 1$ (or $\beta = 90^\circ$), the denominator vanishes and the joint becomes **non-releasable (permanent)** unless the hook is manually pried open.

> [!tip] Quick fact
> Keep cantilever aspect ratio $L/h \ge 10$ so transverse shear does not add unexpected root strain, and always add a **root fillet radius $R \ge 0.5\,h$** (minimum 0.38 mm) to avoid brittle notch cracking.

### 4.3 Polymer strain limits and creep rule

Unlike steels, thermoplastics suffer **creep and stress relaxation**: if a snap-fit remains deflected after assembly, the holding force gradually decays over weeks. Always dimension the pocket so the hook returns to **zero residual strain** once latched. Typical permissible short-term strain limits $\varepsilon_{\text{all}}$ at $23\ ^\circ\text{C}$ are: *(Bayer Snap-Fit Guide)*

| Polymer | Single assembly $\varepsilon_{\text{all}}$ | Frequent disassembly (~60 % rule) | Friction coeff. $\mu$ (on steel) |
|---|---|---|---|
| ABS / PC-ABS blend | 2.5 % to 3.5 % | 1.5 % to 2.1 % | 0.35 to 0.45 |
| Polycarbonate (PC) | 3.5 % to 4.0 % | 2.1 % to 2.4 % | 0.45 to 0.55 |
| Acetal (POM) / Nylon (PA 6/66) | 4.0 % to 6.0 % | 2.4 % to 3.6 % | 0.20 to 0.40 |
| Polypropylene (PP) | 4.0 % to 6.0 % | 2.4 % to 3.6 % | 0.25 to 0.30 |

> [!example] Worked Example 4. Cantilever snap-fit enclosure latch (PC/ABS)
> A PC/ABS instrument cover uses a cantilever snap-fit arm of length $L = 18\ \text{mm}$, root thickness $h = 1.6\ \text{mm}$, width $b = 8.0\ \text{mm}$, undercut $y = 2.0\ \text{mm}$, lead angle $\alpha = 30^\circ$, and return angle $\beta = 60^\circ$. Material properties are secant modulus $E_s = 2200\ \text{MPa}$, friction coefficient $\mu = 0.35$, and repeated-use permissible strain $\varepsilon_{\text{all}} = 1.5\ \%$ ($0.015$). Find (a) the peak root strain for a constant-section arm against a tapered arm ($h_{\text{tip}} = h/2$), (b) the deflection force $P$ for the constant-section arm, and (c) the insertion force $W_{\text{in}}$ and pull-out retention force $W_{\text{out}}$. *(Research problem using Bayer Snap-Fit Guide equations)*
>
> **Basis.** Euler-Bernoulli cantilever bending ($L/h = 18/1.6 = 11.25 \ge 10$); rigid-body wedge equilibrium for mating forces.
>
> **Part (a): Peak root strain (constant-section vs. tapered)**
>
> $\varepsilon_{\text{const}} = 1.5\,\dfrac{y\,h}{L^2} = 1.5\,\dfrac{(2.0\ \text{mm})(1.6\ \text{mm})}{(18\ \text{mm})^2} = 0.01481 = 1.48\ \% < 1.50\ \%$
>
> $\varepsilon_{\text{taper}} = \dfrac{y\,h}{1.09\,L^2} = \dfrac{(2.0\ \text{mm})(1.6\ \text{mm})}{1.09\,(18\ \text{mm})^2} = 0.00906 = 0.91\ \% \ll 1.50\ \%$
>
> **Part (b): Deflection force $P$ (constant section)**
>
> $P = \dfrac{E_s\,b\,h^3\,y}{4\,L^3} = \dfrac{(2200\ \text{MPa})(8.0\ \text{mm})(1.6\ \text{mm})^3(2.0\ \text{mm})}{4\,(18\ \text{mm})^3} = 6.18\ \text{N}$
>
> **Part (c): Insertion force and pull-out retention force**
>
> $W_{\text{in}} = P\,\dfrac{\mu + \tan\alpha}{1 - \mu\,\tan\alpha} = (6.18\ \text{N})\,\dfrac{0.35 + \tan 30^\circ}{1 - 0.35\,\tan 30^\circ} = (6.18)(1.162) = 7.18\ \text{N}$
>
> $W_{\text{out}} = P\,\dfrac{\mu + \tan\beta}{1 - \mu\,\tan\beta} = (6.18\ \text{N})\,\dfrac{0.35 + \tan 60^\circ}{1 - 0.35\,\tan 60^\circ} = (6.18)(5.288) = 32.68\ \text{N}$
>
> > [!success] Answer
> > (a) Constant-section strain $\varepsilon_{\text{const}} = \mathbf{1.48\ \%}$ (just under the 1.5 % repeated limit); tapering to $h/2$ drops peak strain to **0.91 %**; (b) $P = \mathbf{6.18\ \text{N}}$; (c) insertion force $W_{\text{in}} = \mathbf{7.18\ \text{N}}$, pull-out force $W_{\text{out}} = \mathbf{32.68\ \text{N}}$.

## 5. Self-checks

> [!question]- 1. Why does doubling the overlap length of a long single-lap adhesive joint fail to double its load capacity?
> > [!success]- Answer
> > Under Volkersen shear-lag mechanics, differential stretching of the two adherends concentrates shear stress within a characteristic distance $1/\omega$ of both overlap ends. Once $\omega L / 2 > 2.5$, $\coth(\omega L/2) \approx 1$ and peak end stress $\tau_{\max} \approx F\omega/(2b)$ becomes independent of $L$. Increasing bond width $b$ or switching to a double-lap or scarf geometry raises capacity instead.

> [!question]- 2. A student writes $\tau_{\text{avg}} = F/(b L)$ for a single-lap joint and uses a safety factor of 1.5 against the epoxy datasheet shear strength. Why is this joint likely to fail early?
> > [!success]- Answer
> > Datasheet lap-shear values are averages on a standard specimen, whereas a real single-lap joint experiences both Volkersen shear-lag peaking (often $2\times$ to $4\times$ $\tau_{\text{avg}}$) and eccentricity-induced peel tension $\sigma_{\text{peel}}$ at the overlap ends, which initiates cleavage cracks in brittle epoxies.

> [!question]- 3. Why does a shrink-fit shaft-hub joint transmit more fatigue torque than a keyed joint on the same shaft diameter?
> > [!success]- Answer
> > Cutting a keyseat reduces shaft torsional strength by roughly 25 % (ASME rule / H. F. Moore factor in [[Keys and Couplings]]) and introduces sharp stress concentrations. A shrink fit keeps the shaft cross-section intact and distributes torque around the full $360^\circ$ circumference, though hub-edge fretting fatigue still requires relief grooves or raised seats.

> [!question]- 4. Which stress and failure criterion govern a gray cast-iron hub pressed onto a solid steel shaft?
> > [!success]- Answer
> > Maximum hoop tension at the hub bore, $\sigma_{\theta,o} = p\,(d_o^2 + d^2)/(d_o^2 - d^2)$, checked against the cast iron's ultimate tensile strength $S_{ut}$ rather than von Mises yield. Cast iron is brittle and weak in tension.

> [!question]- 5. A cantilever snap-fit arm breaks at the root during assembly even though the beam is made thicker to "strengthen" it. Why did thickening make it break?
> > [!success]- Answer
> > For a fixed undercut $y$ and arm length $L$, bending strain scales linearly with thickness: $\varepsilon_{\max} = 1.5\,y\,h/L^2$. Doubling $h$ doubles the root strain for the same deflection $y$ and pushes the polymer past its strain limit $\varepsilon_{\text{all}}$.

> [!question]- 6. Why must a snap-fit hook pocket be sized so the arm returns completely to $y = 0$ after latching?
> > [!success]- Answer
> > Thermoplastics undergo stress relaxation and creep when held under sustained strain. Any residual deflection after assembly causes the clamping force to decay over time and can warp the housing.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Interference / shrink-fit pressure and torque capacity
- **Spot it:** Given shaft/hub diameters ($d$, $d_o$), ISO fit or interference $\delta$, length $L$, modulus $E$, friction $\mu$; asked for contact pressure $p$, torque $T$, or press force $F_{\text{press}}$.
- **3-Minute Steps:**
  1. Compute diametral interference $\delta$ (if ISO limits are given, $\delta_{\min} = \text{LL}_{\text{shaft}} - \text{UL}_{\text{hole}}$ governs minimum torque; $\delta_{\max} = \text{UL}_{\text{shaft}} - \text{LL}_{\text{hole}}$ governs stress).
  2. For same-material solid shaft: $p = \dfrac{E\,\delta}{2\,d}\left(1 - \dfrac{d^2}{d_o^2}\right)$. For dissimilar materials or hollow shaft, use the two-term compliance formula $p = \dfrac{\delta}{d\,(C_{\text{hub}} + C_{\text{shaft}})}$.
  3. Compute $F_a = \mu\,p\,(\pi d L)$ and $T = \frac{1}{2}\pi \mu p d^2 L$.
- **Traps & conventions:** Do not divide $\delta$ by 2 when using the diametral interference formulas above. Convert N·mm to N·m by dividing by $10^3$.
- **Sanity check:** Typical steel-on-steel interference pressures run $20$ to $120\ \text{MPa}$; if $p$ exceeds $S_y$, check whether $\delta$ was entered in mm vs. µm.

### Pattern 2: Hub bore yield / fracture and shrink-fit heating
- **Spot it:** Asked for safety factor of the hub, or temperature $T_{\text{heat}}$ to assemble with clearance $c_{\text{asm}}$.
- **3-Minute Steps:**
  1. Compute hoop tension $\sigma_{\theta,o} = p_{\max}\dfrac{d_o^2 + d^2}{d_o^2 - d^2}$ and $\sigma_{r,o} = -p_{\max}$.
  2. For ductile hubs, compute $\sigma'_o = \sqrt{\sigma_{\theta,o}^2 + \sigma_{\theta,o}p_{\max} + p_{\max}^2}$ and $n = S_y/\sigma'_o$. For cast iron, $n = S_{ut}/\sigma_{\theta,o}$.
  3. For heating: $\Delta T = \dfrac{\delta_{\max} + c_{\text{asm}}}{\alpha_{\text{hub}}\,d}$, then $T_{\text{heat}} = 20\ ^\circ\text{C} + \Delta T$.
- **Traps & conventions:** Never ignore $\sigma_{r,o} = -p$ inside von Mises; ignoring it underestimates $\sigma'_o$ substantially.

### Pattern 3: Adhesive lap-joint shear lag
- **Spot it:** Given overlap $b, L$, adherend thicknesses $t_1, t_2$, moduli $E_1, E_2$, adhesive $G_a, t_a$, load $F$.
- **3-Minute Steps:**
  1. $\tau_{\text{avg}} = F/(b L)$.
  2. $\omega = \sqrt{\dfrac{G_a}{t_a}\left(\dfrac{1}{E_1 t_1} + \dfrac{1}{E_2 t_2}\right)}$.
  3. For identical adherends, $\tau_{\max} = \dfrac{F \omega}{2 b}\coth(\omega L/2)$.
- **Sanity check:** $\tau_{\max}$ is always strictly greater than $\tau_{\text{avg}}$ (typically $1.5\times$ to $4\times$).

### Pattern 4: Cantilever snap-fit strain and mating force
- **Spot it:** Plastic latch with $L, h, b, y, E_s, \mu, \alpha, \beta$.
- **3-Minute Steps:**
  1. Check strain: $\varepsilon_{\max} = 1.5\,y\,h/L^2$ (constant) or $y\,h/(1.09\,L^2)$ (tapered to $h/2$).
  2. Deflection force: $P = E_s b h^3 y / (4 L^3)$.
  3. Mating force: $W = P(\mu + \tan\alpha)/(1 - \mu\tan\alpha)$ (use $\beta$ for pull-out).
- **Traps & conventions:** Use the 60 % reduced $\varepsilon_{\text{all}}$ if the latch will be opened repeatedly.

## Appendix A. Formula sheet

| Quantity | Formula | Units |
|---|---|---|
| Nominal lap shear stress | $\tau_{\text{avg}} = \dfrac{F}{b\,L}$ | MPa |
| Volkersen shear-lag parameter | $\omega = \sqrt{\dfrac{G_a}{t_a}\left(\dfrac{1}{E_1 t_1} + \dfrac{1}{E_2 t_2}\right)}$ | $\text{mm}^{-1}$ |
| Balanced-lap peak shear stress | $\tau_{\max} = \dfrac{F\,\omega}{2\,b}\,\coth\!\left(\dfrac{\omega L}{2}\right)$ | MPa |
| General Lame contact pressure | $p = \dfrac{\delta}{d\left[\frac{1}{E_o}\left(\frac{d_o^2+d^2}{d_o^2-d^2}+\nu_o\right)+\frac{1}{E_i}\left(\frac{d^2+d_i^2}{d^2-d_i^2}-\nu_i\right)\right]}$ | MPa |
| Same-material solid-shaft pressure | $p = \dfrac{E\,\delta}{2\,d}\left(1 - \dfrac{d^2}{d_o^2}\right)$ | MPa |
| Hub bore hoop and radial stress | $\sigma_{\theta,o} = p\,\dfrac{d_o^2 + d^2}{d_o^2 - d^2}, \quad \sigma_{r,o} = -p$ | MPa |
| Hub bore von Mises stress | $\sigma'_o = \sqrt{\sigma_{\theta,o}^2 + \sigma_{\theta,o}\,p + p^2}$ | MPa |
| Shrink-fit axial slip force and torque | $F_a = \mu\,p\,(\pi d L), \quad T = \dfrac{1}{2}\,\pi\,\mu\,p\,d^2\,L$ | N, N·mm |
| Shrink-fit heating temperature rise | $\Delta T_{\text{heat}} = \dfrac{\delta_{\max} + c_{\text{asm}}}{\alpha_{\text{hub}}\,d}$ | $^\circ\text{C}$ |
| Cantilever snap-fit root strain (constant / tapered) | $\varepsilon_{\text{const}} = 1.5\,\dfrac{y\,h}{L^2}, \quad \varepsilon_{\text{taper}} = \dfrac{y\,h}{1.09\,L^2}$ | dimensionless |
| Cantilever deflection force | $P = \dfrac{E_s\,b\,h^3\,y}{4\,L^3} = \dfrac{b\,h^2\,E_s\,\varepsilon_{\max}}{6\,L}$ | N |
| Snap-fit insertion / pull-out force | $W = P\,\dfrac{\mu + \tan\alpha}{1 - \mu\,\tan\alpha}$ | N |

## Appendix B. Board traps

1. **Diametral vs. radial interference:** Every Lame pressure formula in this pack uses **diametral** interference $\delta = d_{\text{shaft}} - d_{\text{hole}}$ rather than radial interference $\delta_r = \delta/2$.
2. **Minimum vs. maximum interference:** Use $\delta_{\min}$ to verify guaranteed **torque capacity** and $\delta_{\max}$ to check **hub yielding** and **assembly temperature**.
3. **Omitting $\sigma_{r,o} = -p$ in von Mises:** At the hub bore, radial compression acts perpendicular to hoop tension, making von Mises stress $\sigma'_o$ significantly higher than $\sigma_{\theta,o}$ alone.
4. **Ductile vs. brittle hub criteria:** Use von Mises ($\sigma'_o \le S_y/n$) for steel hubs, but use maximum hoop tension ($\sigma_{\theta,o} \le S_{ut}/n$) for gray cast-iron hubs.
5. **Dissimilar thermal expansion in service:** An aluminum housing ($\alpha \approx 23 \times 10^{-6}\ /^\circ\text{C}$) around a steel shaft or bearing ($\alpha \approx 12 \times 10^{-6}\ /^\circ\text{C}$) loses interference as temperature rises (see [[Tolerances and Manufacturing Allowances]]).
6. **Lubricated vs. dry friction:** Press-fit assembly with oil or anti-seize ($\mu \approx 0.10\text{ to }0.12$) lowers press force and torque capacity compared to a dry thermal shrink fit ($\mu \approx 0.15\text{ to }0.20$).
7. **Single-lap adhesive average stress myth:** Dividing $F/(bL)$ hides $2\times$ to $4\times$ Volkersen shear-lag peaking and Goland-Reissner peel tension at the overlap ends.
8. **Excess overlap length:** Making $L$ longer than $\sim 4/\omega$ wastes adhesive and adds weight without increasing joint capacity.
9. **Anaerobic cure on passive metals:** Stainless steel, zinc-plated fasteners, and anodized aluminum lack free copper/iron ions and will not cure anaerobic retaining compounds reliably without a primer/activator.
10. **Thickening a breaking snap-fit:** Increasing beam thickness $h$ raises strain $\varepsilon \propto h$ for a fixed undercut $y$; lengthen $L$ or taper $h$ instead.
11. **Single-use vs. repeated-use snap-fit strain:** Frequent opening requires reducing $\varepsilon_{\text{all}}$ to about 60 % of the single-assembly limit.
12. **Self-locking return angle:** If $\mu \tan\beta \ge 1$, the snap-fit cannot be pulled apart by tension alone and functions as a permanent joint.

## Appendix C. Source index

This is an optional expanded-curriculum pack synthesized from authoritative engineering references and aligned with [[Tolerances and Manufacturing Allowances]] and [[Keys and Couplings]].

| Figure file | Section | Content and engineering basis |
|---|---|---|
| `adv-01-keyless-joints-overview.webp` | Section 1 | Three-panel schematic comparing adhesive lap joint, interference shrink fit, and cantilever snap-fit |
| `adv-02-adhesive-shear-lag-peel.webp` | Section 2 | Volkersen shear-lag and eccentricity peel stress distribution along normalized overlap $x/(L/2)$ |
| `adv-03-lame-shrink-fit-stresses.webp` | Section 3 | Lame thick-walled hub hoop, radial, and von Mises stress profiles across wall radius ($d=50$ mm, $d_o=90$ mm) |
| `adv-04-cantilever-snap-fit.webp` | Section 4 | Tapered cantilever snap-fit nomenclature showing $L, h, y, R \ge 0.5h$, lead angle $\alpha$, return angle $\beta$, and insertion force $W$ |
