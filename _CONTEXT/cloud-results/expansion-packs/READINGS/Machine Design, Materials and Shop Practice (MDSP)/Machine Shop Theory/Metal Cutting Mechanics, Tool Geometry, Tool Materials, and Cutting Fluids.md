---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Machine tools & operations"
subtopic:
  - "Cutting tools & tool geometry"
  - "Speeds, feeds & machining time"
concepts:
  - orthogonal cutting wedge, rake, lip and clearance angles, primary, secondary and tertiary shear zones
  - chip thickness ratio, shear plane angle, shear strain and cutting velocity triangle
  - continuous, discontinuous, built-up edge and serrated chips and chip breakers
  - Merchant force circle, dynamic shear stress, tool-chip friction and cutting energy balance
  - ASA 7-element single-point tool signature, lead angle vs. SCEA, positive, zero and negative rake and nose-radius surface roughness
  - cutting tool materials, red hardness, hardness-toughness trade-off and CVD/PVD coatings
  - flank wear, crater wear, ISO 3685 tool-life criteria, Taylor tool-life equation and machining economics
  - cutting speed, spindle rpm, feed rate, material removal rate, specific cutting energy, motor power and B1112 machinability rating
  - cutting heat partition, cutting fluid functions, straight oils, emulsions, synthetics and dry machining of cast iron
sources:
  - "Groover, M. P., Fundamentals of Modern Manufacturing, 7th ed., Ch. 20 (Theory of Metal Machining) & Ch. 22 (Cutting-Tool Technology)"
  - "Kalpakjian, S. & Schmid, S. R., Manufacturing Engineering and Technology, 8th ed., Ch. 21 (Fundamentals of Machining) & Ch. 22 (Cutting-Tool Materials and Cutting Fluids)"
  - "Krar, S. F., Gill, A. R. & Smid, P., Technology of Machine Tools, 8th ed., Sec. 6 (Cutting Tools) & Sec. 7 (Cutting Fluids)"
  - "Oberg, E. et al., Machinery's Handbook, 31st ed. (Speeds and Feeds, Single-Point Tool Nomenclature, Cutting Fluids, Machinability)"
  - "Shaw, M. C., Metal Cutting Principles, 2nd ed., Ch. 2-4 (Orthogonal Cutting, Forces, Temperatures and Tool Wear)"
  - "Chapman, W. A. J., Workshop Technology, Part 2 (Cutting Tools, Angles and Coolants)"
  - "ISO 3685 (Tool-Life Testing with Single-Point Turning Tools) & ASME B94.55M (Tool Life Testing)"
  - "Machine Design with Machine Shop Practice References, Lec24 (Machine Shop Practice, p. 62)"
status: unread
board-subject: MD
tags:
  - machine-shop-theory
  - metal-cutting
  - tool-geometry
  - tool-materials
  - cutting-fluids
  - taylor-tool-life
  - reading-pack
needs:
  - "[[Tolerances, fits & standards]]"
  - "[[Mechanical Properties, Dislocations and Strengthening]]"
---

# Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids

> [!abstract] Overview
> Every machining operation, whether turning a shaft on a lathe, drilling a bolt hole, milling a slot, or grinding a bearing journal, removes metal by forcing a hard wedge through a softer workpiece until the metal yields in concentrated shear. This pack builds the mechanics behind that wedge: how chips form and why their geometry sets cutting forces, how the seven angles of a single-point tool control chip flow and surface finish, how cutting tool materials trade toughness for hot hardness, how flank and crater wear lead to Taylor's tool-life law, how cutting speeds and feeds translate into material removal rate and motor power, and how cutting fluids manage heat and friction at the tool-chip interface. It is the foundation for all machine-specific operations in turning, holemaking, reciprocating cutting, milling, grinding, and CNC machining.

**Sources.** Drawn from Groover (*Fundamentals of Modern Manufacturing*, Ch. 20 and 22), Kalpakjian and Schmid (*Manufacturing Engineering and Technology*, Ch. 21 and 22), Krar, Gill, and Smid (*Technology of Machine Tools*, Sec. 6 and 7), *Machinery's Handbook* (31st ed.), Shaw (*Metal Cutting Principles*), Chapman (*Workshop Technology*, Part 2), ISO 3685, and standard machine shop practice references.

**How to read.** Read Sections 1 and 2 together as one physical picture: Section 1 tracks the geometry and velocities of the shearing chip, and Section 2 places forces onto that same geometry using Merchant's circle. Section 3 translates the 2D wedge into a 3D single-point lathe tool. Sections 4 and 5 link material properties to wear and tool life, Section 6 ties shop speeds and feeds to machine power, and Section 7 closes the thermal loop with heat partition and cutting fluids. Work every example in order and test yourself on the folded checks in Section 8.

**Assumed background.** You should already be comfortable with engineering and true stress-strain, shear stress, strain hardening, hardness scales (Brinell, Rockwell, Vickers), and dislocation slip from [[Mechanical Properties, Dislocations and Strengthening]], as well as limits, surface roughness, and shop tolerances from [[Tolerances, fits & standards]].

---

## 1. Chip formation and the mechanics of orthogonal cutting

Metal cutting does not slice metal the way a knife splits butter or a wedge splits wood along a grain. A sharp cutting tool cannot pry metal apart in tension ahead of its edge without first building up enormous compressive stress. Instead, as the tool advances into the workpiece at cutting speed $V$, the layer of metal ahead of the tool is compressed until the resolved shear stress along a narrow inclined band exceeds the dynamic shear flow stress $\tau_s$ of the workpiece material. Once that threshold is reached, metal slips plastically along that narrow band, turning the uncut layer of thickness $t_0$ into a deformed chip of thickness $t_c$ that slides up the rake face of the tool.

This mechanism links directly to [[Mechanical Properties, Dislocations and Strengthening]]: chip formation is extreme plastic deformation by dislocation glide at very high strain rates ($10^3$ to $10^6\text{ s}^{-1}$) and large shear strains ($\gamma_s \approx 1.5$ to $4.0$). Because metal is nearly incompressible during plastic flow, the chip cannot compress in volume; instead, it slows down and thickens ($t_c > t_0$) as it crosses the shear band.

### 1.1 Orthogonal cutting and the cutting wedge

Most shop operations (turning, drilling, milling) are **oblique cutting**, where the cutting edge is inclined to the velocity vector and the chip flows sideways at an angle. To analyze the physics cleanly without 3D trigonometry, we study the idealized **orthogonal cutting** model: a straight cutting edge perpendicular to the cutting velocity $V$, removing a flat ribbon of uncut thickness $t_0$ and width $w$ under plane-strain conditions ($w \gg t_0$).

Every metal cutting tool, from a single-point lathe bit to a twist drill lip or a milling cutter tooth, operates on the same fundamental **cutting wedge** geometry. Looking at the tool cross-section perpendicular to the cutting edge, three angles sit around the tool tip and add to a right angle:

> [!info] Orthogonal cutting wedge identity
> $$\alpha + \beta + \gamma = 90^\circ$$
> where $\alpha$ is the **rake angle** (measured between the tool rake face and a normal to the cut surface), $\beta$ is the **lip angle** (also called the wedge or tool angle, enclosed by the solid tool body between face and flank), and $\gamma$ is the **clearance angle** (or relief angle, between the tool flank and the newly machined surface).
>
> The **cutting angle** (the total angle from the machined surface up to the rake face) is:
> $$\theta_{\text{cut}} = \beta + \gamma = 90^\circ - \alpha$$

Notice the built-in trade-off in $\alpha + \beta + \gamma = 90^\circ$. Increasing the rake angle $\alpha$ makes the wedge sharper and reduces cutting force, but it steals degrees from the lip angle $\beta$, leaving a thinner, weaker cutting edge that chips easily and conducts heat poorly. Increasing the clearance angle $\gamma$ prevents the flank from rubbing against the freshly cut surface, but excessive $\gamma$ also weakens $\beta$.

Heat and plastic deformation are concentrated in three distinct zones around this wedge:

1. **Primary shear zone:** The narrow band inclined at the **shear plane angle** $\phi$ from the cutting velocity vector, where the workpiece undergoes intense plastic shear to become the chip. Roughly $70\%$ to $75\%$ of the total cutting energy is converted to heat here.
2. **Secondary deformation zone:** The interface where the freshly sheared underside of the chip slides under high normal pressure across the tool rake face. Intense sliding and sticking friction here generates roughly $20\%$ to $25\%$ of total cutting heat and drives crater wear on the rake face.
3. **Tertiary deformation zone:** The contact region where the tool flank rubs against the newly generated, elastically rebounding machined surface. It consumes little power when the tool is sharp, but it dominates surface finish, residual stress, and flank wear as the edge dulls.

![[mcm-01-orthogonal-cutting-chip-zones.webp|560]]
*Figure 1.1: Orthogonal cutting geometry showing the primary, secondary, and tertiary deformation zones, the cutting wedge identity $\alpha + \beta + \gamma = 90^\circ$, and the closed cutting velocity triangle relating $V$, $V_c$, and $V_s$.*

> [!tip] Quick fact
> The metal cutting wedge ($\alpha + \beta + \gamma = 90^\circ$) is fundamental to the geometry of all cutting tools. The primary workpiece property that sets the energy required to shear the chip is its dynamic **shear stress** $\tau_s$.

### 1.2 Chip thickness ratio, shear angle, and velocities

Because the chip thickens as it shears, the ratio of uncut thickness to deformed chip thickness is always less than unity in metal cutting.

> [!info] Kinematic equations of orthogonal cutting
> **Chip thickness ratio** (also called cutting ratio $r < 1$) and **chip compression ratio** ($r_c > 1$):
> $$r = \frac{t_0}{t_c} = \frac{l_c}{l_0} = \frac{V_c}{V} < 1 \qquad\text{and}\qquad r_c = \frac{1}{r} = \frac{t_c}{t_0} > 1$$
> **Shear plane angle** $\phi$ from geometry of the shear plane length $l_s = t_0/\sin\phi = t_c/\cos(\phi - \alpha)$:
> $$\tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha}$$
> **Shear strain** $\gamma_s$ experienced by metal crossing the shear plane:
> $$\gamma_s = \cot\phi + \tan(\phi - \alpha) = \frac{\cos\alpha}{\sin\phi\cos(\phi - \alpha)}$$
> **Velocity triangle** ($\vec{V}_c = \vec{V} + \vec{V}_s$):
> $$V_c = V\,r = \frac{V\sin\phi}{\cos(\phi - \alpha)} \qquad\text{and}\qquad V_s = \frac{V\cos\alpha}{\cos(\phi - \alpha)}$$
> where $V$ is the cutting velocity (workpiece relative to tool), $V_c$ is the chip velocity along the rake face (chip relative to tool), and $V_s$ is the shear velocity along the shear plane (chip relative to workpiece).

A larger shear plane angle $\phi$ means a shorter shear plane, a thinner chip (higher $r$ closer to $1$), lower shear strain $\gamma_s$, and less energy wasted deforming the chip. Typical values of $r$ for steel sit around $0.3$ to $0.6$ (board problems often quote $r \approx 0.50$ as a representative value).

> [!example] Worked Example 1: Orthogonal wedge, shear angle, strain, and velocities
> In an orthogonal cutting test on mild steel, the uncut chip thickness is $t_0 = 0.25\text{ mm}$, the measured deformed chip thickness is $t_c = 0.55\text{ mm}$, the width of cut is $w = 4.0\text{ mm}$, and the cutting speed is $V = 120\text{ m/min}$. The tool has a clearance angle $\gamma = 6^\circ$ and a lip angle $\beta = 74^\circ$. Determine: (a) the rake angle $\alpha$ and cutting angle, (b) the chip thickness ratio $r$ and chip compression ratio $r_c$, (c) the shear plane angle $\phi$, (d) the shear strain $\gamma_s$, and (e) the chip velocity $V_c$ and shear velocity $V_s$.
>
> **Solution:**
>
> **(a) Rake angle and cutting angle** from the wedge identity $\alpha + \beta + \gamma = 90^\circ$:
> $$\alpha = 90^\circ - \beta - \gamma = 90^\circ - 74^\circ - 6^\circ = 10^\circ$$
> $$\theta_{\text{cut}} = \beta + \gamma = 74^\circ + 6^\circ = 80^\circ$$
>
> **(b) Chip thickness ratio and chip compression ratio:**
> $$r = \frac{t_0}{t_c} = \frac{0.25\text{ mm}}{0.55\text{ mm}} = 0.4545$$
> $$r_c = \frac{1}{r} = \frac{0.55\text{ mm}}{0.25\text{ mm}} = 2.20$$
>
> **(c) Shear plane angle $\phi$:**
> $$\tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha} = \frac{0.4545\cos 10^\circ}{1 - 0.4545\sin 10^\circ} = \frac{0.4476}{0.9211} = 0.4860$$
> $$\phi = \arctan(0.4860) = 25.92^\circ$$
>
> **(d) Shear strain $\gamma_s$:**
> $$\gamma_s = \cot(25.92^\circ) + \tan(25.92^\circ - 10^\circ) = 2.058 + 0.285 = 2.343$$
>
> **(e) Chip velocity $V_c$ and shear velocity $V_s$:**
> $$V_c = V\,r = (120\text{ m/min})(0.4545) = 54.55\text{ m/min}$$
> $$V_s = \frac{V\cos\alpha}{\cos(\phi - \alpha)} = \frac{(120\text{ m/min})\cos 10^\circ}{\cos(25.92^\circ - 10^\circ)} = \frac{118.18}{0.9616} = 122.89\text{ m/min}$$
>
> **Physical check:** $V_c < V$ because the chip thickened by a factor of $2.2$, while $V_s$ is slightly above $V$ because the positive rake tilts the shear vector favorably. A shear strain of $2.34$ exceeds the fracture strain of a standard tensile test many times over; the metal survives without cracking only because of the high hydrostatic compression in the primary shear zone.
>
> > [!success] Answer
> > (a) $\alpha = 10^\circ$, $\theta_{\text{cut}} = 80^\circ$; (b) $r = 0.455$, $r_c = 2.20$; (c) $\phi = 25.9^\circ$; (d) $\gamma_s = 2.34$; (e) $V_c = 54.6\text{ m/min}$, $V_s = 122.9\text{ m/min}$.

### 1.3 Types of chips and chip control

The shape of the chip coming off the tool is a direct diagnostic of the cutting conditions and workpiece ductility.

| Chip type | Typical workpiece & conditions | Physical mechanism | Surface finish & shop impact |
|---|---|---|---|
| **Continuous** | Ductile metals (low-carbon steel, aluminum, copper); high cutting speed, small feed, large positive rake, good lubrication | Steady plastic shear without fracture along the shear plane | Best surface finish and steady cutting force, but long ribbons tangle around chucks and cut operators unless broken |
| **Discontinuous (segmented)** | Brittle materials (gray cast iron, cast bronze); or ductile metals at very low speed, heavy feed, and small/negative rake | Shear strain exceeds the material's fracture limit, breaking the chip into short segments | Easy chip disposal; fair finish on brittle metals, poor finish on ductile metals; fluctuating cutting forces |
| **Continuous with built-up edge (BUE)** | Ductile metals (mild steel, aluminum) at low-to-medium cutting speeds with high tool-chip friction | Workpiece metal pressure-welds to the rake face near the tip, strain-hardens, grows, and periodically breaks off onto both chip and machined surface | Rough, torn surface finish; BUE temporarily protects the tip but pulls out tool particles when it detaches, accelerating wear |
| **Serrated (shear-localized)** | Low-thermal-conductivity, high-strength alloys (titanium, nickel superalloys, hardened steels) at high speed | Alternating bands of intense localized thermal softening (adiabatic shear) and low-strain segments | Saw-tooth profile; high cyclic force and vibration on the cutting edge |

To eliminate a **built-up edge**, either raise the cutting speed (above the BUE temperature window so the welded layer softens and sweeps away), increase the positive rake angle, use a sharper/smoother coated tool, or apply an effective lubricating cutting fluid.

For ductile steels machined at high speed, long continuous ribbons are a serious safety hazard and can scratch the finished part. A **chip breaker** is a step or groove ground into the tool face (or molded into an indexable carbide insert) that forces the flowing chip into a tight radius of curvature until it hits the workpiece or tool flank and snaps into short, manageable "6" or "9" curls.

---

## 2. Cutting forces and Merchant's circle

Knowing the geometry of the shear plane lets us resolve the force acting on the chip into three distinct orthogonal pairs. In the shop, a **dynamometer** mounted beneath the tool holder can only measure two external components directly: the **cutting force** $F_c$ (acting in the direction of cutting velocity $V$, which does the mechanical work) and the **thrust force** (or feed force) $F_t$ (acting perpendicular to $V$ to push the tool away from the workpiece).

Inside the cut, however, two other force pairs govern the physics:
1. On the **shear plane**, the **shear force** $F_s$ drives plastic slip along the plane, while the **normal force** $F_n$ compresses the shear plane.
2. On the **tool rake face**, the **friction force** $F$ resists chip sliding up the face, while the **normal force** $N$ presses the chip against the rake face.

### 2.1 Merchant's force circle

Because the chip is in static force equilibrium (its acceleration across the thin shear zone contributes a negligible inertial force compared to cutting loads), the resultant force $R$ exerted by the workpiece on the chip along the shear plane must be equal in magnitude and opposite in direction to the resultant force $R'$ exerted by the tool on the chip across the rake face. Eugene Merchant (1945) noticed that if you draw the resultant vector $R$ as the **diameter of a circle**, then by Thales' theorem every right-angled pair of components has its right-angle vertex sitting right on the circumference of that circle.

![[mcm-02-merchant-force-circle.webp|480]]
*Figure 2.1: Merchant's force circle showing how the measured pair $(F_c, F_t)$, the shear-plane pair $(F_s, F_n)$, and the tool-chip friction pair $(F, N)$ all share the same resultant force $R$ as diameter.*

From the geometry of Merchant's circle, every internal force can be calculated directly from dynamometer readings $F_c$, $F_t$, rake angle $\alpha$, and shear angle $\phi$:

> [!info] Merchant's force, stress, friction, and shear-angle equations
> **Resultant force magnitude:**
> $$R = \sqrt{F_c^2 + F_t^2} = \sqrt{F_s^2 + F_n^2} = \sqrt{F^2 + N^2}$$
> **Shear-plane forces and dynamic shear stress** (with shear plane area $A_s = \frac{t_0 w}{\sin\phi}$):
> $$F_s = F_c\cos\phi - F_t\sin\phi \qquad\text{and}\qquad F_n = F_c\sin\phi + F_t\cos\phi$$
> $$\tau_s = \frac{F_s}{A_s} = \frac{F_s\sin\phi}{t_0 w}$$
> **Tool-chip friction forces, friction coefficient $\mu$, and friction angle $\beta_f$:**
> $$F = F_c\sin\alpha + F_t\cos\alpha \qquad\text{and}\qquad N = F_c\cos\alpha - F_t\sin\alpha$$
> $$\mu = \tan\beta_f = \frac{F}{N} = \frac{F_t + F_c\tan\alpha}{F_c - F_t\tan\alpha}$$
> **Merchant's minimum-energy shear angle** (assuming $\tau_s$ is constant and choosing $\phi$ to minimize $F_c$):
> $$\phi = 45^\circ + \frac{\alpha}{2} - \frac{\beta_f}{2}$$

Notice what Merchant's shear-angle equation predicts physically: raising the rake angle $\alpha$ or lowering the tool-chip friction angle $\beta_f$ (via a coated insert or lubricating fluid) increases $\phi$. A higher $\phi$ shortens the shear plane, reduces $F_s$ and $F_c$, and cuts power consumption. In real metals, $\tau_s$ rises slightly with compressive normal stress and strain hardening, so measured $\phi$ values usually sit a few degrees below Merchant's idealized prediction (Lee and Shaffer's slip-line bound $\phi = 45^\circ + \alpha - \beta_f$ sets a lower bracket).

### 2.2 Power balance and specific cutting energy

In orthogonal cutting, the thrust force $F_t$ has zero velocity in its own direction, so all external mechanical power enters through $F_c$:

> [!info] Cutting power balance and specific cutting energy
> **Total cutting power:**
> $$P_c = F_c V = P_s + P_f$$
> where **shear power** is $P_s = F_s V_s$ and **friction power** is $P_f = F V_c$.
>
> **Specific cutting energy** $u$ (energy required per unit volume of metal removed, equal to the ratio of cutting power to material removal rate $\text{MRR} = V t_0 w$):
> $$u = \frac{P_c}{\text{MRR}} = \frac{F_c V}{V t_0 w} = \frac{F_c}{t_0 w}$$
> Notice the units: $\text{W}\cdot\text{s/mm}^3 = \text{J/mm}^3 = \text{N}\cdot\text{mm/mm}^3 = \text{N/mm}^2 = \text{MPa}$. In US customary units, **unit horsepower** $P_u$ is expressed in $\text{hp}/(\text{in}^3/\text{min})$.

Because $u = F_c / (t_0 w)$ is simply the cutting force per unit uncut chip area, $u$ is not strictly constant for a given metal: it rises at very small uncut chip thicknesses $t_0$ (the **size effect**, because the tool edge radius plows rather than shears cleanly when $t_0$ shrinks toward the edge radius).

> [!example] Worked Example 2: Merchant's force circle, shear stress, friction, and power balance
> An orthogonal turning test on AISI 1020 steel uses $t_0 = 0.20\text{ mm}$, $w = 3.0\text{ mm}$, rake angle $\alpha = 12^\circ$, and cutting speed $V = 150\text{ m/min}$. The chip thickness ratio is $r = 0.48$, and the dynamometer records $F_c = 820\text{ N}$ and $F_t = 340\text{ N}$. Find: (a) the shear plane angle $\phi$ and shear plane area $A_s$, (b) the resultant force $R$, shear force $F_s$, normal force $F_n$, and dynamic shear stress $\tau_s$, (c) the friction force $F$, normal force $N$, coefficient of friction $\mu$, and friction angle $\beta_f$, (d) Merchant's theoretical shear angle compared with measured $\phi$, and (e) the total cutting power $P_c$, friction power $P_f$, shear power $P_s$, and specific cutting energy $u$.
>
> **Solution:**
>
> **(a) Shear plane angle and shear plane area:**
> $$\tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha} = \frac{0.48\cos 12^\circ}{1 - 0.48\sin 12^\circ} = \frac{0.4695}{0.9002} = 0.5216 \implies \phi = 27.54^\circ$$
> $$A_s = \frac{t_0 w}{\sin\phi} = \frac{(0.20\text{ mm})(3.0\text{ mm})}{\sin 27.54^\circ} = 1.297\text{ mm}^2$$
>
> **(b) Resultant force, shear-plane forces, and dynamic shear stress:**
> $$R = \sqrt{F_c^2 + F_t^2} = \sqrt{(820\text{ N})^2 + (340\text{ N})^2} = 887.7\text{ N}$$
> $$F_s = F_c\cos\phi - F_t\sin\phi = 820\cos 27.54^\circ - 340\sin 27.54^\circ = 727.0 - 157.2 = 569.8\text{ N}$$
> $$F_n = F_c\sin\phi + F_t\cos\phi = 820\sin 27.54^\circ + 340\cos 27.54^\circ = 379.2 + 301.5 = 680.7\text{ N}$$
> $$\tau_s = \frac{F_s}{A_s} = \frac{569.8\text{ N}}{1.297\text{ mm}^2} = 439.2\text{ MPa}$$
>
> **(c) Rake-face friction force, normal force, $\mu$, and $\beta_f$:**
> $$F = F_c\sin\alpha + F_t\cos\alpha = 820\sin 12^\circ + 340\cos 12^\circ = 170.5 + 332.6 = 503.1\text{ N}$$
> $$N = F_c\cos\alpha - F_t\sin\alpha = 820\cos 12^\circ - 340\sin 12^\circ = 802.1 - 70.7 = 731.4\text{ N}$$
> $$\mu = \frac{F}{N} = \frac{503.1\text{ N}}{731.4\text{ N}} = 0.688 \implies \beta_f = \arctan(0.688) = 34.52^\circ$$
>
> **(d) Merchant's theoretical shear angle:**
> $$\phi_{\text{Merchant}} = 45^\circ + \frac{\alpha}{2} - \frac{\beta_f}{2} = 45^\circ + \frac{12^\circ}{2} - \frac{34.52^\circ}{2} = 33.74^\circ$$
> The measured $\phi = 27.54^\circ$ sits $6.2^\circ$ below Merchant's ideal prediction, which is standard for strain-hardening steels.
>
> **(e) Power balance and specific cutting energy:**
> Convert $V = 150\text{ m/min} = 2.50\text{ m/s}$. Then:
> $$V_c = V r = (2.50\text{ m/s})(0.48) = 1.200\text{ m/s}$$
> $$V_s = \frac{V\cos\alpha}{\cos(\phi - \alpha)} = \frac{(2.50\text{ m/s})\cos 12^\circ}{\cos(27.54^\circ - 12^\circ)} = 2.538\text{ m/s}$$
> $$P_c = F_c V = (820\text{ N})(2.50\text{ m/s}) = 2050\text{ W} = 2.05\text{ kW}$$
> $$P_f = F V_c = (503.1\text{ N})(1.200\text{ m/s}) = 603.7\text{ W} \quad (29.4\%\text{ of } P_c)$$
> $$P_s = F_s V_s = (569.8\text{ N})(2.538\text{ m/s}) = 1446.3\text{ W} \quad (70.6\%\text{ of } P_c)$$
> Check: $P_s + P_f = 1446.3 + 603.7 = 2050.0\text{ W} = P_c$.
> $$\text{MRR} = (2500\text{ mm/s})(0.20\text{ mm})(3.0\text{ mm}) = 1500\text{ mm}^3/\text{s}$$
> $$u = \frac{P_c}{\text{MRR}} = \frac{2050\text{ W}}{1500\text{ mm}^3/\text{s}} = 1.367\text{ J/mm}^3 = 1.367\text{ N/mm}^2$$
>
> > [!success] Answer
> > (a) $\phi = 27.5^\circ$, $A_s = 1.30\text{ mm}^2$; (b) $R = 888\text{ N}$, $F_s = 570\text{ N}$, $F_n = 681\text{ N}$, $\tau_s = 439\text{ MPa}$; (c) $F = 503\text{ N}$, $N = 731\text{ N}$, $\mu = 0.688$, $\beta_f = 34.5^\circ$; (d) $\phi_{\text{Merchant}} = 33.7^\circ$ vs. measured $27.5^\circ$; (e) $P_c = 2.05\text{ kW}$ ($70.6\%$ shear, $29.4\%$ friction), $u = 1.37\text{ J/mm}^3$.

---

## 3. Single-point tool geometry and nomenclature

A real single-point lathe, shaper, or boring tool moves in three dimensions: it cuts tangentially, feeds axially, and penetrates radially. Describing its cutting wedge therefore requires seven geometric parameters instead of the two angles ($\alpha$ and $\gamma$) of 2D orthogonal cutting.

### 3.1 Tool anatomy and the ASA 7-element signature

Before naming angles, fix the five physical parts of a single-point tool bit:
1. **Shank:** The main body gripped in the tool post or holder.
2. **Face (rake face):** The top surface over which the chip slides.
3. **Flank:** The ground side or end surface adjacent to and below the cutting edge.
4. **Cutting edge:** The intersection of the face and flank that shears the metal (split into the **side cutting edge**, which does the main turning cut, and the **end cutting edge**, which trails behind the nose).
5. **Nose:** The rounded cutting end where the side and end cutting edges meet.

In the **ASA (American Standards Association / ASME)** system, the complete geometry of a single-point tool is written as a fixed 7-number string called the **tool signature**:

> [!info] ASA 7-element single-point tool signature
> $$\alpha_b \text{ - } \alpha_s \text{ - } \theta_e \text{ - } \theta_s \text{ - } C_e \text{ - } C_s \text{ - } r_n$$
> In strict order:
> 1. **Back rake angle ($\alpha_b$):** Slope of the face from the nose toward the shank, viewed from the side. Controls chip curl direction and shearing action ("top rake").
> 2. **Side rake angle ($\alpha_s$):** Slope of the face sideways away from the side cutting edge, viewed from the end. This is the primary angle controlling chip flow and cutting force in straight turning.
> 3. **End relief angle ($\theta_e$):** Ground under the end cutting edge to keep the end flank from rubbing the newly machined surface.
> 4. **Side relief angle ($\theta_s$):** Ground under the side cutting edge so the tool can feed sideways into the workpiece without rubbing.
> 5. **End cutting edge angle ($C_e$, ECEA):** Keeps the trailing end cutting edge clear of the freshly turned surface (typically $8^\circ$ to $15^\circ$).
> 6. **Side cutting edge angle ($C_s$, SCEA):** Angles the main cutting edge relative to the shank axis (typically $0^\circ$ to $30^\circ$). Increasing $C_s$ thins the chip over a wider edge length, reduces edge shock on entry, and improves heat dissipation, but increases radial force (which can chatter slender shafts).
> 7. **Nose radius ($r_n$):** Radius rounding the tool tip (in inches or millimeters). Strengthens the weakest point of the tool and smooths feed marks on the machined surface.

![[mcm-03-asa-single-point-tool-geometry.webp|560]]
*Figure 3.1: Three-view ASA nomenclature for a right-hand single-point cutting tool showing the seven signature elements in order.*

> [!tip] Quick fact
> **Lead angle vs. SCEA convention split:** In *Machinery's Handbook*, the **lead angle** is defined as the angle between the side cutting edge and a plane perpendicular to the direction of feed travel (the same geometric angle as the side cutting edge angle $C_s$ for a perpendicular tool holder, or its complement $90^\circ - \kappa_r$ relative to ISO's entering/approach angle $\kappa_r$). Always read the exact reference plane stated in an exam question before choosing between SCEA, lead angle, and entering angle.

In modern international catalogs (ISO 3002), tools are specified in the **orthogonal rake system (ORS)** using inclination angle $\lambda_s$, orthogonal rake $\gamma_o$, clearance $\alpha_o$, and **cutting edge (entering) angle** $\kappa_r = 90^\circ - C_s$. A $15^\circ$ ASA SCEA therefore corresponds to a $75^\circ$ ISO entering angle $\kappa_r$.

### 3.2 Practical selection of tool angles

Choosing tool angles is a direct exercise in balancing edge strength against cutting force for a given tool-workpiece pair:

- **Positive rake ($+5^\circ$ to $+35^\circ$):** Reduces cutting force, lowers power, and suppresses built-up edge on ductile metals. Used for **HSS tools** on steels ($8^\circ$ to $15^\circ$) and soft, gummy metals like aluminum (up to $20^\circ$ to $35^\circ$ for HSS turning tools; $10^\circ$ to $15^\circ$ for taps on aluminum or stainless steel, versus $5^\circ$ to $7^\circ$ for general-purpose taps).
- **Zero rake ($0^\circ$):** Used on **free-cutting brass** and bronze with HSS tools so the tool does not "dig in" or hog into the work (brass shears cleanly with almost no chip curl, and a positive rake pulls the tool into the cut). Also common for single-crystal diamond tools finishing aluminum.
- **Negative rake ($-5^\circ$ to $-10^\circ$):** Tilts the face forward so the cutting edge is loaded in **compression** rather than bending/tension. Mandatory for brittle tool materials (**cemented carbides, ceramics, CBN**) and for heavy interrupted cuts or hard/brittle workpieces (such as cast iron on a shaper). Cutting force and heat increase, so the machine must be rigid and run at high speed.
- **Relief (clearance) angles:** Typically **$5^\circ$ to $7^\circ$** for HSS on mild steel and cast iron (some shop references quote $8^\circ$ to $12^\circ$ for softer steels and nonferrous metals). **Workpiece diameter effect:** When turning a small-diameter shaft on a lathe, the cylindrical surface curves sharply away below the centerline, requiring a larger front (end) clearance; for **large-diameter** work, the surface is flatter, so front clearance can be **smaller**.
- **Edge preparation (blunting/honing):** Carbide and ceramic edges are often given a tiny rounded hone or chamfer ($0.02$ to $0.10\text{ mm}$) to prevent micro-chipping on impact.

### 3.3 Nose radius and theoretical surface roughness

Every pass of a rounded tool nose of radius $r_n$ advancing at feed $f$ per revolution leaves a series of circular scallops (cusps) on the turned shaft. Connecting directly to the surface finish limits in [[Tolerances, fits & standards]], the ideal geometric roughness from tool marks alone is:

> [!info] Ideal turning surface roughness
> **Peak-to-valley roughness ($R_{\max}$ or $R_t$):**
> $$R_{\max} \approx \frac{f^2}{8 r_n}$$
> **Arithmetic average roughness ($R_a$):**
> $$R_a \approx \frac{f^2}{32 r_n}$$
> Notice that feed $f$ enters **squared**: cutting the feed in half cuts the theoretical roughness by a factor of $4$. Enlarging $r_n$ also smooths the surface, but an excessively large nose radius increases radial thrust force and triggers chatter on slender shafts.

> [!example] Worked Example 3: Interpreting an ASA tool signature and predicting surface finish
> A right-hand HSS single-point lathe tool carries the ASA signature `8-14-6-6-10-15-1.2` (with nose radius in millimeters). It finishes a $40\text{ mm}$ diameter mild steel shaft at a feed of $f = 0.20\text{ mm/rev}$. (a) Identify all seven elements of the signature. (b) State the equivalent ISO entering angle $\kappa_r$. (c) Calculate the ideal peak-to-valley roughness $R_{\max}$ and average roughness $R_a$ in micrometers.
>
> **Solution:**
>
> **(a) Seven ASA elements in order:**
> - Back rake $\alpha_b = 8^\circ$
> - Side rake $\alpha_s = 14^\circ$
> - End relief $\theta_e = 6^\circ$
> - Side relief $\theta_s = 6^\circ$
> - End cutting edge angle (ECEA) $C_e = 10^\circ$
> - Side cutting edge angle (SCEA) $C_s = 15^\circ$
> - Nose radius $r_n = 1.2\text{ mm}$
>
> **(b) Equivalent ISO entering angle:**
> $$\kappa_r = 90^\circ - C_s = 90^\circ - 15^\circ = 75^\circ$$
>
> **(c) Ideal surface roughness:**
> $$R_{\max} = \frac{f^2}{8 r_n} = \frac{(0.20\text{ mm})^2}{8(1.2\text{ mm})} = \frac{0.04}{9.6} = 0.00417\text{ mm} = 4.17\,\mu\text{m}$$
> $$R_a = \frac{f^2}{32 r_n} = \frac{(0.20\text{ mm})^2}{32(1.2\text{ mm})} = \frac{0.04}{38.4} = 0.00104\text{ mm} = 1.04\,\mu\text{m}$$
> Real turned surfaces typically run $1.3$ to $2.0$ times the ideal value due to built-up edge, vibration, and tool wear. That places this pass around $R_a \approx 1.4$ to $2.0\,\mu\text{m}$ (well within standard finish-turning capability from [[Tolerances, fits & standards]]).
>
> > [!success] Answer
> > (a) $\alpha_b = 8^\circ$, $\alpha_s = 14^\circ$, $\theta_e = 6^\circ$, $\theta_s = 6^\circ$, $C_e = 10^\circ$, $C_s = 15^\circ$, $r_n = 1.2\text{ mm}$; (b) $\kappa_r = 75^\circ$; (c) $R_{\max} = 4.17\,\mu\text{m}$, $R_a = 1.04\,\mu\text{m}$.

---

## 4. Cutting tool materials and coatings

A cutting tool must simultaneously do three incompatible jobs at the cutting edge: stay much harder than the workpiece at temperatures exceeding $600{}^\circ\text{C}$ to $1000{}^\circ\text{C}$ (**red hardness** or **hot hardness**), survive sudden impact and interrupted cuts without snapping (**toughness**), and resist chemical dissolution into the hot sliding chip (**chemical stability**). No single material maximizes all three. Across the entire family of cutting tool materials, **hardness and allowable cutting speed rise as toughness falls**.

![[mcm-04-tool-materials-hardness-toughness.webp|560]]
*Figure 4.1: Left: hot hardness (red hardness) versus cutting temperature showing where carbon steel, HSS, and cast cobalt soften compared to carbides, ceramics, and CBN. Right: the fundamental hardness-versus-toughness trade-off governing tool selection.*

### 4.1 The spectrum of cutting tool materials

| Tool material | Composition / structure | Max cutting temp (red hardness) | Typical hardness | Key properties & primary applications |
|---|---|---|---|---|
| **Plain carbon tool steel** | $0.8\%$ to $1.3\%$ C steel | $\sim 200$ to $250{}^\circ\text{C}$ | $\sim 60$ to $64\text{ HRC}$ (cold) | Cheap and easy to sharpen, but loses temper immediately if heated; restricted to hand files, woodworking, and very low-speed taps/dies |
| **High-speed steel (HSS)** | **T-series** (tungsten-based, classic **18-4-1**: $18\%$ W, $4\%$ Cr, $1\%$ V) and **M-series** (molybdenum-based, e.g., M2, M42 with cobalt) | $\sim 600{}^\circ\text{C}$ | **$\sim 62\text{ HRC}$** (60 to 67 HRC) | High toughness and shock resistance; standard for twist drills, taps, reamers, broaches, end mills, gear hobs, and interrupted cuts |
| **Cast cobalt alloys (Stellite)** | Co ($40\%$ to $55\%$), Cr ($25\%$ to $35\%$), W ($10\%$ to $20\%$), C; cast to shape (cannot be heat-treated) | $\sim 800{}^\circ\text{C}$ | $\sim 58$ to $64\text{ HRC}$ | Bridges HSS and carbide; retains hardness better than HSS on deep, continuous roughing cuts in cast iron and alloy steel |
| **Cemented (sintered) carbides** | Hard carbide grains (**WC** for cast iron/nonferrous; **WC + TiC/TaC** for steel to resist cratering) sintered in a **cobalt (Co)** binder via powder metallurgy | $\sim 900$ to $1000{}^\circ\text{C}$ | $\sim 90$ to $95\text{ HRA}$ ($\sim 1500$ to $1800\text{ HV}$) | Workhorse of modern production; runs **$2\times$ to $5\times$ HSS speeds**; raising Co binder increases toughness but lowers hardness |
| **Coated carbides** | Tough cemented carbide substrate with thin ($2$ to $15\,\mu\text{m}$) **CVD** or **PVD** layers of TiN, TiC, $\text{Al}_2\text{O}_3$, or TiAlN | $\sim 1000$ to $1100{}^\circ\text{C}$ | Surface $> 2000\text{ HV}$ | Combines a tough shock-resistant core with a hard, low-friction, chemically inert skin; accounts for the majority of modern turning/milling inserts |
| **Cermets** | Titanium carbide (TiC) or titanium carbonitride (TiCN) particles in a nickel/cobalt binder | $\sim 1000$ to $1100{}^\circ\text{C}$ | $\sim 1700$ to $2000\text{ HV}$ | Higher speed and better surface finish than WC carbide on light finishing cuts in steel; less tough for heavy roughing |
| **Ceramics** | Aluminum oxide ($\text{Al}_2\text{O}_3$) or silicon nitride ($\text{Si}_3\text{N}_4$, SiAlON) | $\sim 1200{}^\circ\text{C}+$ | $\sim 2000$ to $2200\text{ HV}$ | Chemically inert with steel, extreme hot hardness, very high speed; brittle and sensitive to thermal shock (often run dry with negative rake) |
| **Cubic boron nitride (CBN / PCBN)** | Polycrystalline cubic boron nitride (second hardest known material) | **$> 1000{}^\circ\text{C}$ ($> 1800{}^\circ\text{F}$)** | $\sim 3500$ to $4500\text{ HV}$ | Chemically inert with iron at high temperature; replaces grinding for **hard turning** of hardened steels ($> 45\text{ HRC}$) and nickel superalloys |
| **Diamond (single-crystal & PCD)** | Polycrystalline diamond sintered on carbide substrate, or natural single-crystal | $\sim 700{}^\circ\text{C}$ (graphitizes/oxidizes in air) | $\sim 7000$ to $10000\text{ HV}$ | Hardest known material; gives mirror finishes on **nonferrous metals** (Al-Si alloys, copper, brass) and composites. **Never used on steel or cast iron** because carbon rapidly dissolves into hot iron |

> [!tip] Quick fact
> Two board-exam favorites live in that table: (1) **Tungsten** is the primary alloying element in classic 18-4-1 T-series HSS (giving red hardness up to $\sim 600{}^\circ\text{C}$ and hardness around **$62\text{ HRC}$** for end mills), while molybdenum dominates the M-series; (2) **Cubic boron nitride (CBN)** withstands temperatures above **$1800{}^\circ\text{F}$ ($\sim 1000{}^\circ\text{C}$)** on ferrous alloys where diamond fails chemically by diffusing into iron.

### 4.2 Tool coatings: CVD vs. PVD

Modern carbide inserts rarely run uncoated. Two deposition processes dominate:
- **CVD (Chemical Vapor Deposition, $\sim 900$ to $1050{}^\circ\text{C}$):** Produces thicker, tightly bonded multilayer coatings (for example, $\text{TiCN}$ for flank wear resistance + $\text{Al}_2\text{O}_3$ as a thermal barrier + gold-colored $\text{TiN}$ for low friction and easy wear detection). Ideal for high-speed continuous turning.
- **PVD (Physical Vapor Deposition, $\sim 400$ to $550{}^\circ\text{C}$):** Runs cooler, preserving sharp edges and leaving compressive residual stresses in the coating (such as $\text{TiAlN}$ or $\text{AlTiN}$). Preferred for sharp-edged milling cutters, drills, taps, and interrupted cuts.

---

## 5. Tool wear and Taylor's tool-life equation

Cutting tools do not last forever, and they rarely fail by sudden fracture when properly selected. Instead, high contact stresses and temperatures gradually wear away the cutting edge until either surface finish deteriorates, part dimensions drift outside the tolerance band from [[Tolerances, fits & standards]], or cutting forces spike.

### 5.1 Tool wear mechanisms and failure modes

Four physical mechanisms act together at the cutting edge:
1. **Abrasive wear:** Hard carbides, oxides, or inclusions in the workpiece mechanically scratch and plow material off the tool flank (dominant at lower cutting speeds).
2. **Adhesive wear:** Microscopic junctions weld between chip and tool, then tear out tiny tool fragments as the chip moves away (linked closely to BUE).
3. **Diffusive wear:** At elevated temperatures ($> 800{}^\circ\text{C}$), atoms from the tool dissolve directly into the hot chip flowing across the rake face (exponentially sensitive to temperature; drives crater wear).
4. **Oxidation and chemical wear:** Hot tool surfaces react with atmospheric oxygen or active cutting fluid additives at the depth-of-cut boundary and form weak oxides that flake off (**notch wear**).

These mechanisms produce two primary measurable wear scars:
- **Flank wear ($V_B$):** A flat wear land worn along the tool flank just below the cutting edge. It increases friction, raises cutting temperature, and causes the machined diameter to grow oversize. Flank wear progresses through three stages: rapid **break-in** (rounding of the fresh micro-edge), a long **steady-state linear** zone, and **rapid accelerated failure** once friction heat spikes. Under **ISO 3685**, standard tool life $T$ is defined as the cutting time until uniform flank wear reaches **$V_B = 0.30\text{ mm}$** (or maximum localized flank wear reaches $V_{B,\max} = 0.60\text{ mm}$).
- **Crater wear ($K_T$):** A concave depression hollowed out on the rake face behind the cutting edge where tool-chip temperature peaks. Driven primarily by diffusion and adhesion; if left unchecked, the crater weakens the wedge until the cutting edge fractures.

![[mcm-05-tool-wear-taylor-life-curve.webp|560]]
*Figure 5.1: Left: flank wear progression $V_B$ versus cutting time at three speeds, showing the three wear stages and the ISO 3685 $V_B = 0.30\text{ mm}$ criterion. Right: Taylor's tool-life equation plotted on log-log axes, where the slope equals $-n$ and the intercept at $T = 1\text{ min}$ equals $C$.*

### 5.2 Taylor's tool-life equation

In 1907, Frederick W. Taylor published the empirical power law relating cutting speed $V$ and tool life $T$ (in minutes of active cutting) for a fixed feed, depth of cut, and tool-workpiece pair:

> [!info] Taylor's tool-life equation (basic and extended)
> **Basic Taylor equation:**
> $$V T^n = C \qquad\Longleftrightarrow\qquad V_1 T_1^n = V_2 T_2^n$$
> where $V$ is cutting speed ($\text{m/min}$ or $\text{fpm}$), $T$ is tool life ($\text{min}$), $n$ is the **Taylor exponent** (depends mainly on tool material), and $C$ is the **Taylor constant** (physically, the cutting speed that produces a $1\text{ min}$ tool life, since $V = C$ when $T = 1\text{ min}$).
>
> **Solving $n$ from two test points $(V_1, T_1)$ and $(V_2, T_2)$:**
> $$n = \frac{\ln(V_2 / V_1)}{\ln(T_1 / T_2)} = \frac{\log_{10}(V_2 / V_1)}{\log_{10}(T_1 / T_2)}$$
> **Extended Taylor equation** (incorporating feed $f$ and depth of cut $d$):
> $$V T^n f^a d^b = K$$
> Typical exponent hierarchy: **$1 > a > b$** (for example, $V T^{0.25} f^{0.6} d^{0.15} = K$). Rewriting for $T$ gives $T \propto V^{-1/n} f^{-a/n} d^{-b/n}$, which proves quantitatively why **cutting speed $V$ affects tool life far more strongly than feed $f$, and feed affects tool life more strongly than depth of cut $d$**.

Typical Taylor exponents $n$ by tool material:
- **High-speed steel (HSS):** $n \approx 0.08$ to $0.20$ (standard textbook value $0.125$).
- **Cemented carbide:** $n \approx 0.20$ to $0.35$ (standard value $0.25$).
- **Ceramics:** $n \approx 0.40$ to $0.70$ (standard value $0.50$).

A smaller $n$ means steeper sensitivity of tool life to speed changes: for HSS ($n = 0.125$, so $1/n = 8$), doubling cutting speed cuts tool life by a factor of $2^8 = 256$!

> [!example] Worked Example 4: Two-point Taylor tool-life calibration
> In a turning test with a cemented carbide insert on alloy steel, the tool lasts $T_1 = 80\text{ min}$ at a cutting speed of $V_1 = 30\text{ m/min}$, and $T_2 = 8\text{ min}$ at $V_2 = 60\text{ m/min}$. Find: (a) the Taylor exponent $n$ and constant $C$, (b) the cutting speed $V_3$ that yields a $4\text{ min}$ tool life, and (c) the percentage drop in tool life if cutting speed is increased by $25\%$ above $V_1$.
>
> **Solution:**
>
> **(a) Exponent $n$ and constant $C$:**
> $$n = \frac{\ln(V_2 / V_1)}{\ln(T_1 / T_2)} = \frac{\ln(60 / 30)}{\ln(80 / 8)} = \frac{\ln 2}{\ln 10} = \frac{0.69315}{2.30259} = 0.3010$$
> $$C = V_1 T_1^n = (30\text{ m/min})(80)^{0.3010} = (30)(3.740) = 112.2\text{ m/min}$$
> Check with point 2: $V_2 T_2^n = (60)(8)^{0.3010} = (60)(1.870) = 112.2\text{ m/min}$.
>
> **(b) Cutting speed for $T_3 = 4\text{ min}$:**
> $$V_3 = \frac{C}{T_3^n} = \frac{112.2\text{ m/min}}{(4)^{0.3010}} = \frac{112.2}{1.5179} = 73.92\text{ m/min}$$
>
> **(c) Tool life when speed rises by $25\%$ ($V_{\text{new}} = 1.25 \times 30 = 37.5\text{ m/min}$):**
> $$T_{\text{new}} = \left(\frac{C}{V_{\text{new}}}\right)^{1/n} = \left(\frac{112.2}{37.5}\right)^{1/0.3010} = (2.992)^{3.322} = 38.12\text{ min}$$
> $$\text{Reduction} = \frac{80 - 38.12}{80} \times 100\% = 52.3\%$$
> A modest $25\%$ speed increase cuts tool life more than in half.
>
> > [!success] Answer
> > (a) $n = 0.301$, $C = 112.2\text{ m/min}$; (b) $V_3 = 73.9\text{ m/min}$; (c) tool life drops to $38.1\text{ min}$ (a $52.3\%$ reduction).

### 5.3 Machining economics: minimum cost vs. maximum production rate

Running too slowly wastes expensive machine-hour overhead; running too fast burns through inserts and wastes downtime changing edges. Differentiating total cost per part and total time per part with respect to cutting speed yields two classic optimum tool lives (Gilbert's economic model):

> [!info] Optimum tool life and cutting speed
> **Minimum cost per piece:**
> $$T_{\min} = \left(\frac{1}{n} - 1\right)\left(t_c + \frac{C_t}{C_o}\right) \qquad\text{and}\qquad V_{\min} = \frac{C}{T_{\min}^n}$$
> **Maximum production rate (minimum time per piece):**
> $$T_{\max} = \left(\frac{1}{n} - 1\right) t_c \qquad\text{and}\qquad V_{\max} = \frac{C}{T_{\max}^n}$$
> where $t_c$ is the tool-change time ($\text{min}$), $C_t$ is the cost per cutting edge (or regrind cost), and $C_o$ is the machine-plus-operator cost rate ($\text{currency/min}$). Because $C_t / C_o > 0$, we always have $T_{\min} > T_{\max}$ and $V_{\min} < V_{\max}$; the practical **high-efficiency operating range** lies between $V_{\min}$ and $V_{\max}$.

> [!example] Worked Example 5: Minimum-cost and maximum-production cutting speeds
> An HSS turning tool has Taylor parameters $n = 0.125$ and $C = 70\text{ m/min}$. Changing and resetting the tool takes $t_c = 3.0\text{ min}$, the machine and operator rate is $C_o = 600\text{ PHP/hr}$ ($10\text{ PHP/min}$), and each regrind costs $C_t = 120\text{ PHP}$. Find the tool life and cutting speed for (a) minimum cost per piece and (b) maximum production rate.
>
> **Solution:**
>
> Note $\frac{1}{n} - 1 = \frac{1}{0.125} - 1 = 7$.
>
> **(a) Minimum cost per piece:**
> $$T_{\min} = (7)\left(3.0\text{ min} + \frac{120\text{ PHP}}{10\text{ PHP/min}}\right) = 7(3.0 + 12.0) = 105.0\text{ min}$$
> $$V_{\min} = \frac{70\text{ m/min}}{(105.0)^{0.125}} = \frac{70}{1.789} = 39.12\text{ m/min}$$
>
> **(b) Maximum production rate:**
> $$T_{\max} = (7)(3.0\text{ min}) = 21.0\text{ min}$$
> $$V_{\max} = \frac{70\text{ m/min}}{(21.0)^{0.125}} = \frac{70}{1.463} = 47.84\text{ m/min}$$
>
> > [!success] Answer
> > (a) Minimum cost: $T_{\min} = 105\text{ min}$, $V_{\min} = 39.1\text{ m/min}$; (b) Maximum production rate: $T_{\max} = 21.0\text{ min}$, $V_{\max} = 47.8\text{ m/min}$.

---

## 6. Speeds, feeds, and machining power

Every machine-tool calculation starts by converting a handbook cutting speed $V$ into a spindle speed $N$, combining it with feed $f$ and depth of cut $d$ to find the material removal rate $\text{MRR}$, and checking that the machine's drive motor has enough power to push the cut.

### 6.1 Cutting speed and spindle rpm

In rotating operations (turning, boring, drilling, milling), the cutting speed $V$ is the peripheral linear speed at the largest active diameter $D$ (workpiece diameter in turning; cutter or drill diameter in milling and drilling):

> [!info] Cutting speed, spindle rpm, and feed velocity
> **SI units** ($V$ in $\text{m/min}$, $D$ in $\text{mm}$, $N$ in $\text{rpm}$):
> $$V = \frac{\pi D N}{1000} \qquad\Longleftrightarrow\qquad N = \frac{1000 V}{\pi D}$$
> **US customary units** ($V$ in $\text{fpm}$ or $\text{sfpm}$, $D$ in $\text{in}$, $N$ in $\text{rpm}$):
> $$V = \frac{\pi D N}{12} \qquad\Longleftrightarrow\qquad N = \frac{12 V}{\pi D} \approx \frac{4 V}{D}$$
> (The shop shortcut $N \approx 4V/D$ approximates $12/\pi = 3.8197$ by $4$, which reads $4.7\%$ high.)
>
> **Linear feed velocity ($v_f$ or $f_m$):**
> - Turning / drilling (feed $f$ in $\text{mm/rev}$ or $\text{in/rev}$): $v_f = f N$
> - Milling (chip load $f_t$ per tooth, $n_t$ teeth): $f_m = f_t n_t N$

Notice an important physical consequence of $V = \pi D N / 1000$: for a fixed spindle rpm $N$, increasing the diameter $D$ of a twist drill or workpiece **increases** the cutting speed $V$ proportionally. Conversely, maintaining a constant recommended $V$ requires **lowering** the rpm on larger diameters.

### 6.2 Material removal rate and power

In turning (and analogously across other processes with their respective cross-sectional cut areas), the volume of metal removed per unit time is:

> [!info] Material removal rate (MRR) and machine motor power
> **Turning MRR** (valid when $d \ll D$; using mean diameter $D_{\text{avg}} = D - d$ for deep cuts):
> $$\text{MRR} = V f d \quad\text{(in consistent length and time units)}$$
> **Cutting power at the spindle ($P_c$) and required motor power ($P_m$):**
> $$P_c = F_c V = u \cdot \text{MRR} \qquad\text{and}\qquad P_m = \frac{P_c}{\eta_m}$$
> where $\eta_m$ is the mechanical efficiency of the machine drive train (typically $0.75$ to $0.85$).

The table below compiles representative turning cutting speeds (with HSS and uncoated cemented carbide) and specific cutting energies $u$ across common engineering alloys. Recommended cutting speed is modified downward whenever **depth of cut**, feed, workpiece hardness, or tool overhang increases, or when cutting dry.

| Workpiece material | Turning speed, HSS ($\text{m/min}$ / $\text{fpm}$) | Turning speed, Carbide ($\text{m/min}$ / $\text{fpm}$) | Specific cutting energy $u$ ($\text{J/mm}^3$ or $\text{W}\cdot\text{s/mm}^3$) | Unit power $P_u$ ($\text{hp}/(\text{in}^3/\text{min})$) |
|---|---|---|---|---|
| **Low-carbon / mild steel** (AISI 1020) | $25$ to $35$ ($80$ to $115$) | $100$ to $180$ ($330$ to $600$) | $1.8$ to $2.4$ | $0.65$ to $0.88$ |
| **Medium-carbon / alloy steel** (AISI 1045, 4140) | $18$ to $25$ ($60$ to $85$) | $80$ to $140$ ($260$ to $460$) | $2.2$ to $3.0$ | $0.80$ to $1.10$ |
| **Stainless steel** (austenitic 304) | $15$ to $22$ ($50$ to $75$) | $70$ to $120$ ($230$ to $400$) | $2.5$ to $3.4$ | $0.90$ to $1.25$ |
| **Gray cast iron** (soft to medium) | $20$ to $30$ ($65$ to $100$) | $90$ to $150$ ($300$ to $500$) | $1.1$ to $1.8$ | $0.40$ to $0.65$ |
| **Free-cutting brass** | $60$ to $100$ ($200$ to $330$) | $180$ to $300$ ($600$ to $1000$) | $0.8$ to $1.2$ | $0.30$ to $0.45$ |
| **Bronze** (bearing / phosphor) | $45$ to $75$ ($150$ to $250$) | $150$ to $240$ ($500$ to $800$) | $1.1$ to $1.6$ | $0.40$ to $0.60$ |
| **Aluminum alloys** | $90$ to $150$ ($300$ to $500$) | $250$ to $500$ ($800$ to $1600$) | $0.4$ to $0.8$ | $0.15$ to $0.30$ |

> [!example] Worked Example 6: Spindle rpm, MRR, cutting force, and motor power (SI and US units)
> **Part A (SI):** A $75\text{ mm}$ diameter AISI 1045 steel bar is rough-turned at $V = 95\text{ m/min}$, feed $f = 0.30\text{ mm/rev}$, and depth of cut $d = 2.5\text{ mm}$. Take specific cutting energy $u = 2.4\text{ W}\cdot\text{s/mm}^3$ and machine drive efficiency $\eta_m = 0.80$. Find: (a) spindle rpm $N$ and linear feed rate $v_f$, (b) material removal rate $\text{MRR}$, (c) cutting power $P_c$ and tangential cutting force $F_c$, and (d) required motor power $P_m$ in kW and hp.
>
> **Part B (US customary):** A $2.5\text{ in}$ diameter bronze rod is turned at $V = 225\text{ fpm}$. Compare the exact spindle speed $N = 12V/(\pi D)$ with the shop shortcut $N \approx 4V/D$.
>
> **Solution:**
>
> **Part A (a) Spindle rpm and linear feed rate:**
> $$N = \frac{1000 V}{\pi D} = \frac{1000(95\text{ m/min})}{\pi(75\text{ mm})} = 403.2\text{ rpm}$$
> $$v_f = f N = (0.30\text{ mm/rev})(403.2\text{ rev/min}) = 121.0\text{ mm/min}$$
>
> **Part A (b) Material removal rate:**
> Convert $V = 95\text{ m/min} = 95\,000\text{ mm/min}$.
> $$\text{MRR} = V f d = (95\,000\text{ mm/min})(0.30\text{ mm})(2.5\text{ mm}) = 71\,250\text{ mm}^3/\text{min} = 71.25\text{ cm}^3/\text{min}$$
> $$\text{MRR} = \frac{71\,250\text{ mm}^3/\text{min}}{60\text{ s/min}} = 1187.5\text{ mm}^3/\text{s}$$
>
> **Part A (c) Cutting power and tangential cutting force:**
> $$P_c = u \cdot \text{MRR} = (2.4\text{ W}\cdot\text{s/mm}^3)(1187.5\text{ mm}^3/\text{s}) = 2850\text{ W} = 2.85\text{ kW}$$
> With $V = 95 / 60 = 1.5833\text{ m/s}$:
> $$F_c = \frac{P_c}{V} = \frac{2850\text{ W}}{1.5833\text{ m/s}} = 1800\text{ N}$$
>
> **Part A (d) Required motor power:**
> $$P_m = \frac{P_c}{\eta_m} = \frac{2.85\text{ kW}}{0.80} = 3.56\text{ kW} = \frac{3562.5\text{ W}}{745.7\text{ W/hp}} = 4.78\text{ hp}$$
>
> **Part B (US customary comparison):**
> $$N_{\text{exact}} = \frac{12 V}{\pi D} = \frac{12(225\text{ fpm})}{\pi(2.5\text{ in})} = 343.8\text{ rpm}$$
> $$N_{\text{shop}} = \frac{4 V}{D} = \frac{4(225)}{2.5} = 360.0\text{ rpm} \quad (+4.7\%\text{ higher})$$
>
> > [!success] Answer
> > Part A: (a) $N = 403\text{ rpm}$, $v_f = 121\text{ mm/min}$; (b) $\text{MRR} = 71.25\text{ cm}^3/\text{min}$ ($1188\text{ mm}^3/\text{s}$); (c) $P_c = 2.85\text{ kW}$, $F_c = 1800\text{ N}$; (d) $P_m = 3.56\text{ kW}$ ($4.78\text{ hp}$). Part B: $N_{\text{exact}} = 344\text{ rpm}$ vs. $N_{\text{shop}} = 360\text{ rpm}$ ($+4.7\%$).

![[mcm-07-machinability-and-cutting-speeds.webp|560]]
*Figure 6.1: Left: typical turning speeds for HSS versus cemented carbide across common alloys. Right: relative machinability ratings referenced to AISI B1112 free-machining steel (100%).*

### 6.3 Machinability and the AISI B1112 baseline

**Machinability** is a practical system rating that combines tool life, surface finish, cutting power, and chip disposability rather than a single intrinsic constant. To compare alloys on a common scale, standard tables define the **machinability rating (MR)** relative to cold-drawn **AISI B1112** free-machining resulfurized steel, assigned **$100\%$** (machined at $180\text{ fpm}$ with HSS for a standard tool life):

$$\text{Machinability Rating} = \frac{V_{60,\text{workpiece}}}{V_{60,\text{B1112}}} \times 100\%$$

Materials with ratings above $100\%$ (such as free-cutting brass at $\sim 200\%$ to $300\%$ or aluminum alloys at $\sim 300\%$+) cut faster and easier than B1112; materials below $100\%$ (such as AISI 1045 at $\sim 60\%$, austenitic stainless steel 304 at $\sim 40\%$ to $45\%$, or titanium Ti-6Al-4V at $\sim 20\%$) require lower speeds and stiffer setups.

Free-machining additives improve machinability by altering shear behavior: **sulfur** (forming manganese sulfide, MnS, inclusions in steel) and **lead** (forming soft, low-melting microscopic pockets in leaded steel and free-cutting brass) act as internal chip breakers and solid lubricants at the tool-chip interface. They lower $\mu$, raise $\phi$, and suppress BUE.

---

## 7. Cutting heat and cutting fluids

Nearly $98\%$ to $99\%$ of the mechanical cutting power $P_c$ converts directly into heat (the remaining $1\%$ to $2\%$ is stored as dislocation strain energy in the deformed chip). Where that heat goes determines whether the tool softens, whether the workpiece warps out of tolerance, and what kind of cutting fluid is needed.

### 7.1 Heat generation and partition

As established in Section 1.1, roughly **$70\%$ to $75\%$** of the heat originates in the primary shear zone, while **$20\%$ to $25\%$** originates from tool-chip friction in the secondary zone (board questions frequently cite **$25\%$** as the friction share). Once generated, that heat divides among three sinks: the chip, the cutting tool, and the workpiece.

Crucially, the heat partition shifts strongly with cutting speed $V$. At low HSS speeds, heat has time to conduct back into the workpiece and tool (roughly $50\%$ chip, $25\%$ tool, $25\%$ workpiece). At high carbide or high-speed machining (HSM) speeds, the chip leaves the shear zone so rapidly that heat cannot conduct backward: **$75\%$ to $85\%$** of total heat is carried away by the hot chip, **$10\%$ to $15\%$** enters the tool, and only **$5\%$ to $10\%$** enters the workpiece.

![[mcm-06-cutting-heat-partition-and-fluids.webp|560]]
*Figure 7.1: Left: shift in heat partition between chip, tool, and workpiece as cutting speed rises. Right: cooling versus lubrication trade-off across the four main classes of cutting fluids.*

### 7.2 Functions and classes of cutting fluids

Cutting fluids (coolants and cutting oils) serve four distinct functions on the shop floor:
1. **Cooling:** Removing heat from the cutting zone to preserve tool red hardness and limit thermal expansion of the workpiece (critical for holding tight IT tolerances from [[Tolerances, fits & standards]]).
2. **Lubrication:** Reducing tool-chip friction $\mu$, which lowers cutting force, cuts power, suppresses BUE, and improves surface finish (most effective at low-to-medium speeds where fluid can penetrate the tool-chip interface).
3. **Chip flushing:** Washing chips out of deep holes, milling pockets, and grinding zones so chips are not re-cut.
4. **Corrosion protection:** Forming a protective film that keeps freshly exposed steel surfaces and machine ways from rusting.

Water has the highest specific heat ($4.18\text{ kJ/(kg}\cdot\text{K)}$) and thermal conductivity of any common liquid, making it the **best heat remover**, but plain water offers almost no lubrication and causes rapid rusting of iron and steel. Adding **sal soda (washing soda / sodium carbonate, $\text{Na}_2\text{CO}_3$)** to water creates an inexpensive, rust-inhibiting coolant historically used for rough grinding and turning, though modern shops rely on four engineered classes:

| Fluid class | Composition | Cooling vs. lubrication | Typical dilution & shop applications |
|---|---|---|---|
| **Straight (neat) cutting oils** | Mineral petroleum oil blended with fatty oils (lard, cottonseed, rapeseed) and **EP (extreme-pressure)** additives (sulfur, chlorine, phosphorus) | Best lubrication, weakest cooling; zero rust risk | Used undiluted ($100\%$ oil). Low-speed, heavy-pressure operations where friction dominates: **tapping, thread cutting, broaching, gear hobbing, deep-hole gun drilling** |
| **Soluble oils (emulsions)** | Mineral oil + emulsifying agents dispersed in water (milky white emulsion) | Balanced good cooling + good lubrication; rust inhibited | Standard general-purpose machine shop coolant. Typical turning/drilling/milling ratio: **1 part oil to 10–20 parts water** (commonly quoted as **1:20**; full shop range spans **1:4 to 1:80** depending on lubrication vs. grinding cooling need) |
| **Semi-synthetic fluids** | Low mineral oil content ($5\%$ to $30\%$) + chemical coolants + emulsifiers in water | Higher cooling than soluble oil, moderate lubrication, cleaner and longer sump life | High-speed CNC turning, milling, and general machining centers |
| **Synthetic (chemical) fluids** | Zero mineral oil; water-soluble organic/inorganic rust inhibitors and surface-active agents | Highest cooling capacity, lowest lubrication, transparent for visibility | High-speed grinding and light high-speed cutting where heat removal dominates |

> [!tip] Quick fact
> **Why cast iron is normally machined dry:** Gray cast iron contains free graphite flakes that provide built-in solid lubrication and produce short discontinuous chips. Flooding cast iron with coolant turns fine iron dust and graphite into an abrasive, gritty paste that clogs machine ways, scores slides, and accelerates wear. Dry cutting or compressed-air chip clearing is standard unless specialized filtration is installed.

**Thermal shock warning:** Brittle ceramic and some carbide inserts run at high intermittent speeds (such as face milling) can crack from rapid heating-and-quenching cycles if flooded intermittently with water-based coolant. Either run **dry** (letting the hot chip carry away $80\%$+ of the heat), use **MQL (minimum quantity lubrication)** (an atomized oil mist in compressed air), or maintain uninterrupted flood coverage.

> [!example] Worked Example 7: Cutting heat partition and coolant temperature rise
> A continuous carbide turning cut draws $P_c = 4.2\text{ kW}$ at the cutting edge. Heat partitions $75\%$ into the chip, $15\%$ into the tool, and $10\%$ into the workpiece. A water-based emulsion ($c_p = 4.18\text{ kJ/(kg}\cdot\text{K)}$, $\rho = 1.0\text{ kg/L}$) is flooded over the cutting zone at $Q = 4.0\text{ L/min}$ and absorbs $60\%$ of the total cutting heat. Find: (a) the heat rates entering the chip, tool, and workpiece in watts, and (b) the bulk temperature rise $\Delta T$ of the coolant stream.
>
> **Solution:**
>
> **(a) Heat rates into chip, tool, and workpiece** ($P_c = 4200\text{ W}$):
> $$\dot{Q}_{\text{chip}} = 0.75(4200\text{ W}) = 3150\text{ W}$$
> $$\dot{Q}_{\text{tool}} = 0.15(4200\text{ W}) = 630\text{ W}$$
> $$\dot{Q}_{\text{work}} = 0.10(4200\text{ W}) = 420\text{ W}$$
>
> **(b) Bulk temperature rise of the coolant:**
> Heat absorbed by the fluid:
> $$\dot{Q}_{\text{cool}} = 0.60(4200\text{ W}) = 2520\text{ W} = 2520\text{ J/s}$$
> Coolant mass flow rate:
> $$\dot{m} = \frac{(4.0\text{ L/min})(1.0\text{ kg/L})}{60\text{ s/min}} = 0.06667\text{ kg/s}$$
> From $\dot{Q}_{\text{cool}} = \dot{m} c_p \Delta T$:
> $$\Delta T = \frac{\dot{Q}_{\text{cool}}}{\dot{m} c_p} = \frac{2520\text{ J/s}}{(0.06667\text{ kg/s})(4180\text{ J/(kg}\cdot\text{K)})} = 9.04\text{ K} \quad (9.04{}^\circ\text{C})$$
>
> > [!success] Answer
> > (a) $\dot{Q}_{\text{chip}} = 3150\text{ W}$, $\dot{Q}_{\text{tool}} = 630\text{ W}$, $\dot{Q}_{\text{work}} = 420\text{ W}$; (b) coolant bulk temperature rise $\Delta T = 9.0{}^\circ\text{C}$.

---

## 8. Self-checks

Work each check on paper before opening the answer.

> [!question]- Check 1: Orthogonal cutting wedge
> If a cutting edge has a clearance (relief) angle of $5^\circ$ and a lip (wedge) angle of $75^\circ$, what are its rake angle and cutting angle?
>
> > [!success] Answer
> > From $\alpha + \beta + \gamma = 90^\circ$, the rake angle is $\alpha = 90^\circ - 75^\circ - 5^\circ = 10^\circ$. The cutting angle is $\beta + \gamma = 75^\circ + 5^\circ = 80^\circ$.

> [!question]- Check 2: Velocity and chip thickness ratio
> Why is the deformed chip thickness $t_c$ always larger than the uncut chip thickness $t_0$ in metal cutting, and what does that imply for chip velocity $V_c$ relative to cutting speed $V$?
>
> > [!success] Answer
> > Metal undergoes intense plastic shear along the shear plane while conserving volume (plastic incompressibility). Because the chip width $w$ stays nearly constant in orthogonal cutting, mass continuity $V t_0 w = V_c t_c w$ requires $V_c / V = t_0 / t_c = r < 1$. The chip thickens and moves more slowly than the workpiece cutting speed.

> [!question]- Check 3: Positive, zero, and negative rake
> Match each cutting scenario to the correct rake angle polarity (positive, zero, or negative): (a) HSS tool turning aluminum, (b) HSS tool turning free-cutting brass, (c) ceramic insert rough-turning hardened alloy steel.
>
> > [!success] Answer
> > (a) **Positive rake** (large, $20^\circ$ to $35^\circ$) to shear soft, gummy aluminum cleanly with low force. (b) **Zero rake ($0^\circ$)** to prevent the tool from digging or hogging into brass. (c) **Negative rake** ($-5^\circ$ to $-8^\circ$) to keep the brittle ceramic edge in compression.

> [!question]- Check 4: Why diamond is banned on steel
> Diamond is far harder than cubic boron nitride (CBN), yet hard turning of hardened steel ($> 50\text{ HRC}$) uses CBN instead of diamond. Explain why.
>
> > [!success] Answer
> > Carbon has high chemical affinity and solubility in iron at cutting temperatures ($> 700{}^\circ\text{C}$). A diamond edge cutting steel suffers rapid chemical/diffusive wear (graphitization and dissolution into the iron chip). CBN is chemically inert with iron even above $1000{}^\circ\text{C}$ ($1800{}^\circ\text{F}$).

> [!question]- Check 5: Taylor's exponent hierarchy
> In an extended Taylor tool-life relation $V T^n f^a d^b = K$, you want to increase the material removal rate $\text{MRR} = V f d$ by $20\%$ while sacrificing as little tool life as possible. Should you increase $V$, $f$, or $d$ by $20\%$?
>
> > [!success] Answer
> > Increase **depth of cut $d$** first and feed $f$ second while holding cutting speed $V$ down. Because $1 > a > b$, the tool-life penalty scales as $V^{-1/n} f^{-a/n} d^{-b/n}$, so $d$ has the smallest exponent and the weakest effect on cutting temperature and wear.

> [!question]- Check 6: Front clearance and workpiece diameter
> When turning a round bar on a lathe, should the front (end) clearance angle be smaller for a small-diameter shaft or a large-diameter shaft?
>
> > [!success] Answer
> > **Smaller for a large-diameter shaft.** A small-diameter bar curves away rapidly below the tool tip and needs more clearance to avoid rubbing against the flank; a large-diameter bar is flatter at the contact point.

> [!question]- Check 7: Feed and surface roughness
> A finish turning pass at $f = 0.24\text{ mm/rev}$ gives an ideal roughness $R_a = 1.5\,\mu\text{m}$. If you keep the same insert nose radius and drop the feed to $f = 0.12\text{ mm/rev}$, what is the new ideal $R_a$?
>
> > [!success] Answer
> > Because $R_a \approx f^2 / (32 r_n)$, halving the feed divides $R_a$ by $2^2 = 4$, so $R_a = 1.5 / 4 = 0.375\,\mu\text{m}$.

> [!question]- Check 8: Cutting fluid selection
> Choose the best coolant strategy for: (a) general-purpose turning of mild steel, (b) slow-speed internal tapping of alloy steel, and (c) turning gray cast iron.
>
> > [!success] Answer
> > (a) **Soluble oil emulsion** (water + soluble oil at $1:10$ to $1:20$) for balanced cooling and lubrication. (b) **Straight (neat) cutting oil with EP additives** because slow, high-pressure tapping demands maximum lubrication. (c) **Dry machining** (or compressed air) because cast iron's graphite self-lubricates and coolant forms an abrasive slurry.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Orthogonal Wedge & Chip Mechanics
1. **Trigger:** Given two of ($\alpha, \beta, \gamma$) or ($t_0, t_c, \alpha, V$).
2. **Equations:** $\alpha + \beta + \gamma = 90^\circ$; cutting angle $= \beta + \gamma = 90^\circ - \alpha$; $r = t_0 / t_c < 1$; $\tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha}$; $V_c = V r$; $V_s = \frac{V\cos\alpha}{\cos(\phi - \alpha)}$.
3. **Check:** Verify $r < 1$, $\phi$ lies between $15^\circ$ and $40^\circ$ for metals, and $V_c < V$.

### Pattern 2: Merchant's Circle Forces & Specific Energy
1. **Trigger:** Given dynamometer forces $F_c, F_t$ along with $\alpha$, $\phi$ (or $r$), $t_0, w, V$.
2. **Equations:** $F_s = F_c\cos\phi - F_t\sin\phi$, $\tau_s = F_s\sin\phi/(t_0 w)$; $F = F_c\sin\alpha + F_t\cos\alpha$, $N = F_c\cos\alpha - F_t\sin\alpha$, $\mu = F/N = \tan\beta_f$; $P_c = F_c V = u\cdot\text{MRR}$.
3. **Check:** Verify $P_s + P_f = P_c$ and $F_s^2 + F_n^2 = F^2 + N^2 = F_c^2 + F_t^2$.

### Pattern 3: Taylor's Tool-Life Equation & Economics
1. **Trigger:** Two speed-life data pairs $(V_1, T_1)$ and $(V_2, T_2)$ asking for $n$, $C$, or a third speed/life; or $n, C, t_c, C_t, C_o$ asking for $T_{\min}$ or $T_{\max}$.
2. **Equations:** $n = \frac{\ln(V_2/V_1)}{\ln(T_1/T_2)}$, $C = V_1 T_1^n$, then $V_3 = C / T_3^n$ or $T_3 = (C/V_3)^{1/n}$. For economics: $T_{\min} = (\frac{1}{n} - 1)(t_c + C_t/C_o)$ and $T_{\max} = (\frac{1}{n} - 1) t_c$.
3. **Check:** Higher speed MUST produce shorter tool life ($V_2 > V_1 \implies T_2 < T_1$), and $T_{\min} > T_{\max}$ always.

### Pattern 4: Spindle RPM and Motor Power
1. **Trigger:** Given $D$, $V$, $f$, $d$, $u$, and efficiency $\eta_m$ (SI or US customary).
2. **Equations:** SI: $N = 1000 V / (\pi D)$, $\text{MRR} = (1000 V) f d$ ($\text{mm}^3/\text{min}$), $P_c = u\cdot\text{MRR}$ (watch $\text{min}\to\text{s}$ conversion!), $P_m = P_c/\eta_m$. US: $N = 12 V / (\pi D) \approx 4V/D$.
3. **Check:** Keep all lengths in the same unit before multiplying $V f d$, and divide by $\eta_m$ (never multiply) to get motor input power $P_m > P_c$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / notes |
|---|---|---|
| Wedge angle identity | $\alpha + \beta + \gamma = 90^\circ$ | $\alpha$ rake, $\beta$ lip, $\gamma$ clearance |
| Cutting angle | $\theta_{\text{cut}} = \beta + \gamma = 90^\circ - \alpha$ | degrees |
| Chip thickness ratio | $r = \frac{t_0}{t_c} = \frac{V_c}{V} < 1$ | dimensionless ($r_c = 1/r > 1$) |
| Shear plane angle | $\tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha}$ | degrees |
| Shear strain | $\gamma_s = \cot\phi + \tan(\phi - \alpha)$ | dimensionless |
| Chip & shear velocities | $V_c = V r$; $V_s = \frac{V\cos\alpha}{\cos(\phi - \alpha)}$ | $\text{m/min}$ or $\text{m/s}$ |
| Resultant force | $R = \sqrt{F_c^2 + F_t^2} = \sqrt{F_s^2 + F_n^2} = \sqrt{F^2 + N^2}$ | $\text{N}$ or $\text{lbf}$ |
| Shear & normal forces | $F_s = F_c\cos\phi - F_t\sin\phi$; $F_n = F_c\sin\phi + F_t\cos\phi$ | $\text{N}$ |
| Dynamic shear stress | $\tau_s = \frac{F_s}{A_s} = \frac{F_s\sin\phi}{t_0 w}$ | $\text{MPa}$ ($\text{N/mm}^2$) |
| Tool-chip friction | $F = F_c\sin\alpha + F_t\cos\alpha$; $N = F_c\cos\alpha - F_t\sin\alpha$; $\mu = \tan\beta_f = F/N$ | dimensionless |
| Merchant's shear angle | $\phi = 45^\circ + \frac{\alpha}{2} - \frac{\beta_f}{2}$ | ideal minimum-energy bound |
| Cutting power balance | $P_c = F_c V = F_s V_s + F V_c = u \cdot \text{MRR}$ | $\text{W}$ or $\text{kW}$ |
| Specific cutting energy | $u = \frac{P_c}{\text{MRR}} = \frac{F_c}{t_0 w}$ | $\text{J/mm}^3 = \text{W}\cdot\text{s/mm}^3 = \text{MPa}$ |
| Ideal turning roughness | $R_{\max} \approx \frac{f^2}{8 r_n}$; $R_a \approx \frac{f^2}{32 r_n}$ | same length unit as $f, r_n$ |
| Taylor's tool-life law | $V T^n = C$; $n = \frac{\ln(V_2/V_1)}{\ln(T_1/T_2)}$ | $T$ in $\text{min}$ |
| Minimum-cost / max-prod life | $T_{\min} = (\frac{1}{n} - 1)(t_c + \frac{C_t}{C_o})$; $T_{\max} = (\frac{1}{n} - 1) t_c$ | $\text{min}$ |
| Spindle rpm (SI / US) | $N = \frac{1000 V}{\pi D}$ (SI); $N = \frac{12 V}{\pi D} \approx \frac{4V}{D}$ (US) | $\text{rpm}$ |
| Feed rate & turning MRR | $v_f = f N$; $\text{MRR} = V f d$; $P_m = P_c / \eta_m$ | $\eta_m \approx 0.75$ to $0.85$ |

---

## Appendix B. Board traps

1. **Inverting the Taylor logarithm ratio:** In $n = \frac{\ln(V_2/V_1)}{\ln(T_1/T_2)}$, the speeds and tool lives are **inverted** relative to each other ($V_2/V_1$ over $T_1/T_2$). Writing $\ln(T_2/T_1)$ in the denominator gives a negative $n$ and blows up the rest of the problem.
2. **Mixing minutes and seconds in $P_c = u \cdot \text{MRR}$:** Handbook cutting speed $V$ is in $\text{m/min}$, while specific cutting energy $u$ is in $\text{W}\cdot\text{s/mm}^3$ ($\text{J/mm}^3$). Always divide $\text{MRR}$ ($\text{mm}^3/\text{min}$) by $60$ before multiplying by $u$ to get watts.
3. **Confusing lead angle, SCEA, and ISO entering angle:** *Machinery's Handbook* defines lead angle as the angle between the side cutting edge and a plane perpendicular to the feed direction (matching ASA SCEA $C_s$), whereas ISO uses the complementary entering angle $\kappa_r = 90^\circ - C_s$. Read the reference plane carefully.
4. **Assuming positive rake works for every material:** Free-cutting brass requires **$0^\circ$ rake** (positive rake digs in), and cemented carbide/ceramic tools normally use **negative rake** to keep the brittle edge in compression.
5. **Picking diamond for hardened steel:** Diamond is the hardest material, but it dissolves chemically into hot iron. Hardened steel ($> 45\text{ HRC}$) requires **CBN**, while diamond is strictly for nonferrous alloys and composites.
6. **Forgetting the soluble oil dilution range:** General turning/drilling/milling on mild steel uses **1 part soluble oil to 10–20 parts water** (often keyed as **1:20**), while broader handbook tables cite **1 oil to 4–80 water** across heavy-to-grinding operations. Plain water cools best but rusts iron unless sal soda or emulsified oil is added.
7. **Confusing front clearance for small vs. large diameters:** Small-diameter shafts curve away sharply and need **more** front clearance; large-diameter shafts allow **smaller** front clearance.
8. **Multiplying instead of dividing by $\eta_m$:** Cutting power $P_c$ is the useful output at the tool tip; motor input power is always larger, $P_m = P_c / \eta_m$.

---

## Appendix C. Source index and figure specifications

### Source Index

- **Groover, M. P., *Fundamentals of Modern Manufacturing*, 7th ed., Ch. 20 & 22:** Orthogonal cutting mechanics, Merchant's circle, heat partition, tool wear, Taylor's equation, tool materials, coatings, and cutting fluids.
- **Kalpakjian, S. & Schmid, S. R., *Manufacturing Engineering and Technology*, 8th ed., Ch. 21 & 22:** Chip formation types, shear strain, temperature distribution, red hardness curves, machinability, and coolant selection.
- **Krar, S. F., Gill, A. R. & Smid, P., *Technology of Machine Tools*, 8th ed., Sec. 6 & 7:** ASA single-point tool nomenclature, rake and relief guidelines, HSS and carbide speeds, and shop cutting fluid practice.
- **Oberg, E. et al., *Machinery's Handbook*, 31st ed.:** Single-point tool lead angle and nomenclature, speeds and feeds for steels, brass, bronze, and aluminum, unit power, and AISI B1112 machinability ratings.
- **Shaw, M. C., *Metal Cutting Principles*, 2nd ed., Ch. 2–4:** Velocity triangle, energy balance ($P_c = P_s + P_f$), size effect in specific cutting energy, and thermal modeling.
- **Chapman, W. A. J., *Workshop Technology*, Part 2:** Cutting wedge angles, chip breakers, and shop coolants (sal soda and emulsions).
- **ISO 3685 / ASME B94.55M:** Standard flank wear tool-life criteria ($V_B = 0.30\text{ mm}$ uniform, $0.60\text{ mm}$ max) and single-point tool-life testing.
- **Machine Design with Machine Shop Practice References, Lec24 (p. 62):** Philippine mechanical engineering board-exam summary formulas for cutting speed, rpm, and shop practice.

### Figure Specifications (`Images/`)

1. `mcm-01-orthogonal-cutting-chip-zones.webp`: Two-panel schematic of orthogonal cutting: left panel shows the cutting wedge ($\alpha + \beta + \gamma = 90^\circ$), uncut thickness $t_0$, chip thickness $t_c$, shear plane angle $\phi$, and primary/secondary/tertiary deformation zones; right panel shows the closed cutting velocity triangle ($\vec{V}_c = \vec{V} + \vec{V}_s$).
2. `mcm-02-merchant-force-circle.webp`: Scaled Merchant's force circle for orthogonal cutting illustrating the three orthogonal force pairs $(F_c, F_t)$, $(F_s, F_n)$, and $(F, N)$ sharing resultant $R$ as diameter, with angles $\phi$, $\alpha$, and $\beta_f$.
3. `mcm-03-asa-single-point-tool-geometry.webp`: Three-view (top, side, end) engineering schematic of a right-hand single-point cutting tool identifying the shank, face, flanks, nose radius, and all seven ASA signature angles in order.
4. `mcm-04-tool-materials-hardness-toughness.webp`: Two-panel materials map: left panel plots hot hardness (Vickers HV) versus cutting temperature from $20{}^\circ\text{C}$ to $1200{}^\circ\text{C}$; right panel maps the hardness/speed versus toughness trade-off across HSS, cast cobalt, carbides, cermets, ceramics, CBN, and PCD.
5. `mcm-05-tool-wear-taylor-life-curve.webp`: Two-panel tool-life diagram: left panel plots flank wear $V_B$ versus time across three cutting speeds with the ISO $0.30\text{ mm}$ limit and three wear stages; right panel shows log-log Taylor curves ($V T^n = C$) for HSS, carbide, and ceramic.
6. `mcm-06-cutting-heat-partition-and-fluids.webp`: Two-panel thermal/fluid summary: left panel shows stacked heat partition percentages (chip, tool, workpiece) across low, medium, and high cutting speeds; right panel compares cooling capacity versus lubricating ability across straight oils, emulsions, semi-synthetics, and synthetics.
7. `mcm-07-machinability-and-cutting-speeds.webp`: Two-panel shop reference chart: left panel compares typical HSS versus cemented carbide turning speeds across seven engineering alloys; right panel plots relative machinability ratings against the AISI B1112 (100%) baseline.
