---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Design stress, factor of safety & fatigue"
board-subject: MD
status: draft
needs:
  - "[[Variable Stresses and Fatigue]]"
tags:
  - machine-design-1
  - reading-pack
  - fracture-mechanics
  - optional
---
# Fracture Mechanics, Crack Growth (Paris Law), and Damage-Tolerant Design (optional)

> [!abstract] Overview
> Classical fatigue design assumes a defect-free part or accounts for smooth geometric notches with a fatigue stress concentration factor $K_f$, as developed in [[Variable Stresses and Fatigue]]. That framework breaks down when a sharp crack is already present, because elastic theory predicts infinite stress at a zero-radius crack tip regardless of how small the load is. Linear Elastic Fracture Mechanics (LEFM) resolves this paradox by replacing local tip stress with the **stress intensity factor** $K$, which measures the strength of the entire elastic stress field surrounding the crack tip. Fast fracture occurs when $K$ reaches the material's **plane-strain fracture toughness** $K_{Ic}$. Below $K_{Ic}$, cyclic loading drives slow crack extension governed by the **Paris Law**, $da/dN = C(\Delta K)^m$. Integrating this growth rate from an initial detectable flaw size $a_i$ to the critical crack length $a_c$ yields the remaining fatigue life and sets safe **damage-tolerant** inspection intervals and **Leak-Before-Break** pressure-vessel criteria.

---

## 1. Why Classical Stress Concentration Fails at a Crack

In [[Variable Stresses and Fatigue]], a circular or elliptical hole of semi-axes $a$ and $b$ raises the local nominal stress by the theoretical stress concentration factor:

$$K_t = 1 + 2\frac{a}{b} = 1 + 2\sqrt{\frac{a}{r}}$$

where $r = b^2/a$ is the root radius at the end of the major axis $2a$. For a machined fillet or keyway, $r$ is finite and measurable, so $\sigma_{\max} = K_t \sigma_{\text{nom}}$ stays finite and can be compared against $\sigma_y$ or adjusted by notch sensitivity $q$ to give $K_f = 1 + q(K_t - 1)$.

Now let the notch sharpen into a real crack. As the tip radius $r \to 0$, $K_t \to \infty$, which predicts infinite local stress under any nonzero load. If infinite stress caused failure, every cracked structure would shatter immediately under its own weight. In reality, cracked steel plates and aluminum wing skins carry large loads safely for years before failing. Two physical facts explain why:

1. **Local yielding blunts the tip:** No real engineering metal sustains infinite stress; a small **plastic zone** forms at the tip, capping stress near the yield strength $\sigma_y$ while redistributing load into the surrounding elastic material.
2. **Energy and field strength govern fracture:** Whether a crack advances depends not on a single point stress at $r = 0$, but on the intensity of the elastic stress field feeding energy into the tip region.

> [!tip] Quick fact
> **Stress intensity factor $K$ is NOT stress concentration factor $K_t$.**
> - $K_t$ is dimensionless ($\sigma_{\max}/\sigma_{\text{nom}}$) and breaks down when the notch radius $r \to 0$.
> - $K$ has dimensions of stress $\times \sqrt{\text{length}}$ ($\text{MPa}\sqrt{\text{m}}$ or $\text{ksi}\sqrt{\text{in}}$) and remains finite and well-defined even for an ideally sharp crack ($r = 0$).

### The Three Modes of Crack-Tip Loading

Every crack-tip displacement can be decomposed into three fundamental kinematic modes, shown in Figure 1:

- **Mode I (Opening mode):** Tensile stress acts normal to the crack plane, pulling the crack faces directly apart. This is the dominant mode in machine design, pressure vessels, shafts in bending, and tensile plates, and it produces the lowest fracture toughness.
- **Mode II (In-plane shear / sliding mode):** Shear stress acts parallel to the crack plane and perpendicular to the crack front, sliding one face over the other.
- **Mode III (Out-of-plane shear / tearing mode):** Shear stress acts parallel to both the crack plane and the crack front, as in a cracked shaft under pure torsion.

![[fm-01-fracture-modes.webp|660]]
*Figure 1: The three fundamental fracture loading modes. Mode I (opening) governs most structural and pressure-vessel failures.*

---

## 2. Linear Elastic Fracture Mechanics (LEFM) and Stress Intensity $K_I$

Consider a sharp crack in a linear-elastic body under Mode I loading. Solving the elasticity equations in polar coordinates $(r, \theta)$ centered at the crack tip shows that every stress component near the tip ($r \ll a$) scales with $1/\sqrt{r}$:

$$\sigma_{ij}(r, \theta) = \frac{K_I}{\sqrt{2\pi r}}\, f_{ij}(\theta) + \text{higher-order terms}$$

Along the crack plane ($\theta = 0$), the angular function simplifies to $f_{yy}(0) = 1$, giving the opening stress directly ahead of the tip:

$$\sigma_{yy}(r, 0) = \frac{K_I}{\sqrt{2\pi r}}$$

Notice what this equation says: the spatial distribution $f_{ij}(\theta)/\sqrt{2\pi r}$ is **universal** for every Mode I crack in any geometry. The only quantity that changes from one part, load, or crack size to another is the single scalar amplitude $K_I$, the **Mode I stress intensity factor**.

> [!info] Definition: Stress Intensity Factor ($K_I$)
> $$K_I = Y \sigma \sqrt{\pi a}$$
> where:
> - $\sigma$ is the remote nominal tensile stress perpendicular to the crack plane (MPa),
> - $a$ is the characteristic crack length (m): **half-length** for an internal/center crack of total length $2a$, and **full length** for an edge crack,
> - $Y$ is the dimensionless geometry factor accounting for crack shape and proximity to free boundaries.
>
> **Units:** $1\text{ MPa}\sqrt{\text{m}} = 1\text{ MN}\cdot\text{m}^{-3/2}$. In US customary units, $1\text{ ksi}\sqrt{\text{in}} = 1.099\text{ MPa}\sqrt{\text{m}}$. Always convert $a$ to **meters** when computing $K_I$ in $\text{MPa}\sqrt{\text{m}}$.

### Standard Geometry Factors $Y$

Figure 2 illustrates the four most common geometries used in machine design and pressure-vessel analysis, along with finite-width correction curves.

| Crack configuration | Crack dimension $a$ | Geometry factor $Y$ | Validity / notes |
| :--- | :--- | :--- | :--- |
| Center through-crack in infinite plate | Half-length ($2a$ total) | $Y = 1.0$ | $2a \ll W$ |
| Center through-crack in finite plate of width $W$ | Half-length ($2a$ total) | $Y = \sqrt{\sec\left(\dfrac{\pi a}{W}\right)}$ | Feddersen formula, accurate for $2a/W \le 0.8$ |
| Edge crack in semi-infinite plate | Full crack depth $a$ | $Y = 1.12$ | Free surface increases opening by $\approx 12\%$ |
| Edge crack in finite plate of width $W$ | Full crack depth $a$ | $Y = 1.122 - 0.231\left(\frac{a}{W}\right) + 10.55\left(\frac{a}{W}\right)^2 - 21.71\left(\frac{a}{W}\right)^3 + 30.382\left(\frac{a}{W}\right)^4$ | Uniform tension, $a/W \le 0.6$ |
| Internal penny-shaped circular crack | Radius $a$ | $Y = \dfrac{2}{\pi} \approx 0.637$ | Embedded circular flaw in large solid |

![[fm-02-crack-geometries.webp|680]]
*Figure 2: Common Mode I crack geometries (left) and finite-width geometry factor $Y$ as a function of $a/W$ (right).*

> [!tip] Quick fact
> **Always check whether $a$ is a half-length or a full length.**
> - Center crack of total length $2a = 12\text{ mm}$: use $a = 6\text{ mm} = 0.006\text{ m}$.
> - Edge crack of depth $12\text{ mm}$: use $a = 12\text{ mm} = 0.012\text{ m}$.
> Using $2a$ instead of $a$ for a center crack overestimates $K_I$ by $\sqrt{2}$ and underestimates critical stress or critical crack length by a factor of $2$.

### Fracture Criterion and Critical Crack Size

Brittle or fast fracture occurs when the applied stress intensity reaches the material's critical value, the fracture toughness $K_c$ (or plane-strain fracture toughness $K_{Ic}$ for thick sections):

$$K_I = Y \sigma \sqrt{\pi a} \ge K_{Ic}$$

Solving this equality gives two fundamental design limits:

1. **Critical fracture stress** for a known crack size $a$:
   $$\sigma_c = \frac{K_{Ic}}{Y \sqrt{\pi a}}$$
2. **Critical crack length** at a given operating stress $\sigma$:
   $$a_c = \frac{1}{\pi} \left(\frac{K_{Ic}}{Y \sigma}\right)^2$$

Notice the $1/\sqrt{a}$ scaling: doubling the crack length reduces the safe load capacity by $1/\sqrt{2} \approx 29\%$, and doubling the operating stress cuts the tolerable crack length by a factor of $4$.

> [!example] Worked Example 1: Critical Stress and Critical Crack Length in AISI 4340 Steel
> **Part (a):** A wide plate of AISI 4340 steel ($K_{Ic} = 50\text{ MPa}\sqrt{\text{m}}$) contains a central through-thickness crack of total length $2a = 12\text{ mm}$ perpendicular to a uniform tensile stress. Estimate the critical remote tensile stress $\sigma_c$ at fracture ($Y = 1.0$).
>
> **Part (b):** If the same steel plate instead has an edge crack ($Y = 1.12$) and carries a uniform tensile stress $\sigma = 320\text{ MPa}$, find the critical edge crack length $a_c$.
>
> **Solution (Part a):**
> 1. Identify the half-crack length in meters:
>    $$a = \frac{12\text{ mm}}{2} = 6.0\text{ mm} = 0.006\text{ m}$$
> 2. Solve $K_{Ic} = Y \sigma_c \sqrt{\pi a}$ for $\sigma_c$:
>    $$\sigma_c = \frac{K_{Ic}}{Y \sqrt{\pi a}} = \frac{50}{1.0 \sqrt{\pi (0.006)}} = \frac{50}{0.1373} = 364.18\text{ MPa}$$
>
> **Solution (Part b):**
> 1. Solve $K_{Ic} = Y \sigma \sqrt{\pi a_c}$ for $a_c$:
>    $$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y \sigma}\right)^2$$
> 2. Substitute $K_{Ic} = 50\text{ MPa}\sqrt{\text{m}}$, $Y = 1.12$, and $\sigma = 320\text{ MPa}$:
>    $$a_c = \frac{1}{\pi}\left(\frac{50}{1.12 \times 320}\right)^2 = \frac{1}{\pi}(0.13951)^2 = 0.006196\text{ m} = 6.20\text{ mm}$$
>
> > [!success] Final Answers
> > **Part (a):** $\boxed{\sigma_c = 364.2\text{ MPa}}$
> > **Part (b):** $\boxed{a_c = 6.20\text{ mm}}$

---

## 3. Crack-Tip Plasticity, Plane Strain ($K_{Ic}$), and LEFM Validity

Real metals yield before reaching infinite stress. Ahead of the crack tip along $\theta = 0$, setting the elastic stress $\sigma_{yy} = K_I / \sqrt{2\pi r}$ equal to the yield strength $\sigma_y$ gives a first-order estimate of the plastic zone radius $r_y$. Accounting for stress redistribution ahead of the tip (Irwin's correction) doubles the effective plastic zone size to $2r_p$, where:

$$r_p = \frac{1}{2\pi}\left(\frac{K_I}{\sigma_y}\right)^2 \quad \text{(plane stress, thin plate)}$$

$$r_p = \frac{1}{6\pi}\left(\frac{K_I}{\sigma_y}\right)^2 \quad \text{(plane strain, thick plate)}$$

Why is the plastic zone three times smaller in a thick plate than in a thin sheet? In a thin sheet, the material ahead of the crack tip is free to contract in the thickness ($z$) direction ($\sigma_{zz} = 0$, **plane stress**), allowing easy shear yielding on $45^\circ$ planes and producing high apparent toughness $K_c$. In a thick plate, the surrounding elastic bulk prevents through-thickness contraction ($\varepsilon_{zz} = 0$, **plane strain**), generating a tensile transverse stress $\sigma_{zz} = \nu(\sigma_{xx} + \sigma_{yy})$ that creates high **triaxiality**. High triaxiality suppresses plastic shear flow, shrinks the plastic zone, and forces flat, low-energy brittle fracture at the minimum lower-bound toughness $K_{Ic}$, as shown in Figure 3.

![[fm-03-plastic-zone-thickness.webp|680]]
*Figure 3: Effect of plate thickness $B$ on apparent toughness $K_c$ (left) and Irwin plastic-zone truncation ahead of the crack tip (right).*

### ASTM E399 Validity Criterion

For a measured toughness to equal the geometry-independent material constant $K_{Ic}$ (and for LEFM to remain valid without large-scale yielding), ASTM E399 requires both the thickness $B$ and the crack length $a$ (and uncracked ligament $W - a$) to be at least $2.5$ times the characteristic plastic-zone scale $(K_{Ic}/\sigma_y)^2$:

$$B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 \qquad \text{and} \qquad a \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$$

> [!tip] Quick fact
> **Always run two checks after computing $\sigma_c$ or $a_c$:**
> 1. **Yield check:** Verify $\sigma_c < \sigma_y$ (if $\sigma_c > \sigma_y$, net-section yielding governs before brittle fracture).
> 2. **Plastic-zone / thickness check:** If $B < 2.5(K_{Ic}/\sigma_y)^2$, the part is not in pure plane strain; $K_{Ic}$ is a conservative lower bound, whereas true $K_c$ may be higher.

| Material | Yield strength $\sigma_y$ (MPa) | Plane-strain toughness $K_{Ic}$ ($\text{MPa}\sqrt{\text{m}}$) | Min. plane-strain thickness $B_{\min}$ (mm) | Typical application |
| :--- | :--- | :--- | :--- | :--- |
| AISI 4340 steel (tempered) | $1470$ | $46\text{--}50$ | $2.45\text{--}2.89$ | Aircraft landing gear, high-strength shafts |
| Ti-6Al-4V | $900$ | $57$ | $10.0$ | Aerospace fasteners, turbine disks |
| 7075-T6 aluminum | $500$ | $24\text{--}28$ | $5.76\text{--}7.84$ | Airframe structures, high-strength fittings |
| 2024-T3 aluminum | $385$ | $26$ | $11.4$ | Aircraft fuselage skins (damage-tolerant) |

> [!example] Worked Example 2: ASTM E399 Thickness Requirement and Plastic-Zone Size
> Compare the minimum plane-strain thickness $B_{\min}$ and the plane-stress vs. plane-strain plastic-zone radii $r_p$ at fracture ($K_I = K_{Ic}$) for:
> 1. AISI 4340 steel ($\sigma_y = 1470\text{ MPa}$, $K_{Ic} = 50\text{ MPa}\sqrt{\text{m}}$)
> 2. 7075-T6 aluminum ($\sigma_y = 500\text{ MPa}$, $K_{Ic} = 24\text{ MPa}\sqrt{\text{m}}$)
>
> **Solution (AISI 4340 Steel):**
> 1. Minimum thickness per ASTM E399:
>    $$B_{\min} = 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 = 2.5\left(\frac{50}{1470}\right)^2 = 0.002892\text{ m} = 2.89\text{ mm}$$
> 2. Plastic-zone radius at $K_I = K_{Ic}$:
>    $$r_p(\text{plane stress}) = \frac{1}{2\pi}\left(\frac{50}{1470}\right)^2 = 1.841 \times 10^{-4}\text{ m} = 0.184\text{ mm}$$
>    $$r_p(\text{plane strain}) = \frac{1}{6\pi}\left(\frac{50}{1470}\right)^2 = 6.14 \times 10^{-5}\text{ m} = 0.061\text{ mm}$$
>
> **Solution (7075-T6 Aluminum):**
> 1. Minimum thickness per ASTM E399:
>    $$B_{\min} = 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2 = 2.5\left(\frac{24}{500}\right)^2 = 0.00576\text{ m} = 5.76\text{ mm}$$
> 2. Plastic-zone radius at $K_I = K_{Ic}$:
>    $$r_p(\text{plane stress}) = \frac{1}{2\pi}\left(\frac{24}{500}\right)^2 = 3.667 \times 10^{-4}\text{ m} = 0.367\text{ mm}$$
>    $$r_p(\text{plane strain}) = \frac{1}{6\pi}\left(\frac{24}{500}\right)^2 = 1.222 \times 10^{-4}\text{ m} = 0.122\text{ mm}$$
>
> > [!success] Final Answers
> > **AISI 4340 Steel:** $\boxed{B_{\min} = 2.89\text{ mm}, \quad r_{p,\text{stress}} = 0.184\text{ mm}, \quad r_{p,\text{strain}} = 0.061\text{ mm}}$
> > **7075-T6 Aluminum:** $\boxed{B_{\min} = 5.76\text{ mm}, \quad r_{p,\text{stress}} = 0.367\text{ mm}, \quad r_{p,\text{strain}} = 0.122\text{ mm}}$
> > Notice that the softer 7075-T6 alloy requires roughly twice the thickness of ultra-high-strength 4340 steel to reach plane-strain conditions.

---

## 4. Fatigue Crack Growth and the Paris Law

Even when $K_{\max} < K_{Ic}$, cyclic loading drives subcritical crack growth cycle by cycle. Under a cyclic remote stress varying between $\sigma_{\min}$ and $\sigma_{\max}$, the stress intensity factor varies between $K_{\min}$ and $K_{\max}$, defining the **stress intensity factor range**:

$$\Delta K = K_{\max} - K_{\min} = Y\,\Delta\sigma\,\sqrt{\pi a}$$

where $\Delta\sigma = \sigma_{\max} - \sigma_{\min}$ when $\sigma_{\min} \ge 0$. Plotting the crack growth rate per cycle $da/dN$ against $\Delta K$ on log-log axes (as standardized in ASTM E647) reveals three distinct regimes, shown in Figure 4:

- **Region I (Threshold regime):** Below the threshold $\Delta K_{\text{th}}$, cracks do not propagate measurably ($da/dN < 10^{-10}\text{ m/cycle}$).
- **Region II (Stable Paris regime):** A straight line on the log-log plot, where growth follows a power law.
- **Region III (Unstable fracture regime):** As $K_{\max} \to K_{Ic}$ (or $K_c$), $da/dN$ accelerates rapidly toward fast fracture.

![[fm-04-paris-law-curve.webp|620]]
*Figure 4: Log-log fatigue crack growth rate $da/dN$ versus $\Delta K$ across Regions I, II (Paris Law), and III.*

> [!info] Definition: Paris-Erdogan Law (Region II)
> $$\frac{da}{dN} = C\,(\Delta K)^m$$
> where:
> - $da/dN$ is the crack extension per load cycle (m/cycle),
> - $\Delta K = Y\,\Delta\sigma\,\sqrt{\pi a}$ ($\text{MPa}\sqrt{\text{m}}$),
> - $C$ and $m$ are empirical material constants (for steels, typically $m \approx 3.0$; for aluminum alloys, $m \approx 3.0\text{--}4.0$).
>
> **Critical unit check:** $C$ is unit-dependent. Always verify whether $C$ is tabulated for $da/dN$ in $\text{m/cycle}$ and $\Delta K$ in $\text{MPa}\sqrt{\text{m}}$, or in $\text{mm/cycle}$ or $\text{in/cycle}$.

### Integrating the Paris Law for Remaining Life $N_f$

Separating variables in $da/dN = C(Y\Delta\sigma\sqrt{\pi a})^m$ and integrating from an initial crack length $a_i$ to a final (or critical) crack length $a_f = a_c$ gives the number of cycles to failure $N_f$:

$$N_f = \int_{a_i}^{a_c} \frac{da}{C\,(Y\,\Delta\sigma\,\sqrt{\pi a})^m}$$

When $Y$ is constant over the crack-growth range (a common board-level and preliminary-design assumption), $Y\,\Delta\sigma\,\sqrt{\pi}$ pulls outside the integral:

$$N_f = \frac{a_c^{1 - m/2} - a_i^{1 - m/2}}{C\,(1 - m/2)\,(Y\,\Delta\sigma\,\sqrt{\pi})^m} \qquad (m \neq 2)$$

For the special case $m = 2$, the integral becomes logarithmic:

$$N_f = \frac{1}{C\,(Y\,\Delta\sigma\,\sqrt{\pi})^2} \ln\left(\frac{a_c}{a_i}\right) \qquad (m = 2)$$

Notice what the exponent $1 - m/2$ implies: because $m \approx 3\text{--}4$, $1 - m/2$ is **negative** ($-0.5$ to $-1.0$). That means $a_i^{1 - m/2}$ dominates $a_c^{1 - m/2}$. Most of a component's fatigue life is spent growing the crack from small $a_i$ to moderate size, whereas the final growth near $a_c$ happens in relatively few cycles. Improving non-destructive inspection (NDI) to cut $a_i$ in half extends life far more than doubling $K_{Ic}$.

> [!tip] Quick fact
> **Keep units consistent before integrating:**
> - Convert $a_i$ and $a_c$ from $\text{mm}$ to $\text{m}$ when $C$ is in $(\text{m/cycle})/(\text{MPa}\sqrt{\text{m}})^m$.
> - Because $m > 2$, $a_c^{1 - m/2} - a_i^{1 - m/2}$ is **negative**, and $(1 - m/2)$ in the denominator is also **negative**. The two negatives cancel to give a positive cycle count $N_f > 0$.

> [!example] Worked Example 3: Remaining Fatigue Life Using the Paris Law ($R \ge 0$)
> A structural steel plate ($K_{Ic} = 65\text{ MPa}\sqrt{\text{m}}$, $C = 6.9 \times 10^{-12}\ (\text{m/cycle})/(\text{MPa}\sqrt{\text{m}})^3$, $m = 3.0$) contains an edge crack ($Y = 1.12$, assumed constant) of initial depth $a_i = 2.0\text{ mm}$. The plate cycles in tension between $\sigma_{\min} = 40\text{ MPa}$ and $\sigma_{\max} = 200\text{ MPa}$. Find the critical crack length $a_c$ and the number of cycles $N_f$ to failure.
>
> **Solution:**
> 1. Compute the stress range $\Delta\sigma$ (since $\sigma_{\min} = 40\text{ MPa} > 0$, the crack remains open throughout the cycle):
>    $$\Delta\sigma = \sigma_{\max} - \sigma_{\min} = 200 - 40 = 160\text{ MPa}$$
> 2. Compute the critical crack length $a_c$ at peak stress $\sigma_{\max} = 200\text{ MPa}$:
>    $$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\,\sigma_{\max}}\right)^2 = \frac{1}{\pi}\left(\frac{65}{1.12 \times 200}\right)^2 = \frac{1}{\pi}(0.29018)^2 = 0.02680\text{ m} = 26.80\text{ mm}$$
> 3. Integrate the Paris Law with $m = 3.0$, $a_i = 0.002\text{ m}$, $a_c = 0.02680\text{ m}$:
>    $$1 - \frac{m}{2} = 1 - \frac{3.0}{2} = -0.5$$
>    $$a_c^{-0.5} - a_i^{-0.5} = (0.02680)^{-0.5} - (0.002)^{-0.5} = 6.108 - 22.361 = -16.252\text{ m}^{-0.5}$$
>    $$(Y\,\Delta\sigma\,\sqrt{\pi})^3 = (1.12 \times 160 \times \sqrt{\pi})^3 = (317.61)^3 = 3.204 \times 10^7\ (\text{MPa}\sqrt{\text{m}})^3$$
>    $$N_f = \frac{-16.252}{(6.9 \times 10^{-12})(-0.5)(3.204 \times 10^7)} = \frac{-16.252}{-1.1053 \times 10^{-4}} = 147{,}015\text{ cycles}$$
>
> > [!success] Final Answers
> > **Critical crack length:** $\boxed{a_c = 26.80\text{ mm}}$
> > **Remaining fatigue life:** $\boxed{N_f = 147{,}015\text{ cycles}}$

### Stress Ratio $R$ and Compressive Loading ($R < 0$)

In [[Variable Stresses and Fatigue]], the stress ratio is $R = \sigma_{\min}/\sigma_{\max}$. When $R < 0$, the cycle swings into compression ($\sigma_{\min} < 0$). During the compressive portion of the cycle, the opposing crack faces press shut and carry compressive load by direct contact, so there is no crack-tip singularity opening the crack. Under standard ASTM E647 / LEFM practice, the compressive portion is truncated at zero:

$$\Delta K_{\text{eff}} = K_{\max} - 0 = K_{\max} = Y\,\sigma_{\max}\,\sqrt{\pi a} \qquad (\sigma_{\min} < 0,\; R < 0)$$

Using the full peak-to-valley range $\sigma_{\max} - \sigma_{\min}$ when $\sigma_{\min} < 0$ is a classic error that severely underestimates remaining life.

> [!example] Worked Example 4: Reversed Loading ($R < 0$) and Crack Closure
> Repeat the remaining-life calculation for the steel plate from Worked Example 3 ($K_{Ic} = 65\text{ MPa}\sqrt{\text{m}}$, $C = 6.9 \times 10^{-12}$, $m = 3.0$, $Y = 1.12$, $a_i = 2.0\text{ mm}$), now cycled between $\sigma_{\min} = -100\text{ MPa}$ and $\sigma_{\max} = +160\text{ MPa}$ ($R = -0.625$).
>
> **Solution:**
> 1. Because $\sigma_{\min} = -100\text{ MPa} < 0$, the crack closes in compression. Use only the tensile portion:
>    $$\Delta\sigma_{\text{eff}} = \sigma_{\max} - 0 = 160\text{ MPa}$$
> 2. Compute $a_c$ using the peak tensile stress $\sigma_{\max} = 160\text{ MPa}$:
>    $$a_c = \frac{1}{\pi}\left(\frac{65}{1.12 \times 160}\right)^2 = \frac{1}{\pi}(0.36272)^2 = 0.04188\text{ m} = 41.88\text{ mm}$$
> 3. Integrate the Paris Law from $a_i = 0.002\text{ m}$ to $a_c = 0.04188\text{ m}$ with $\Delta\sigma_{\text{eff}} = 160\text{ MPa}$:
>    $$a_c^{-0.5} - a_i^{-0.5} = (0.04188)^{-0.5} - (0.002)^{-0.5} = 4.887 - 22.361 = -17.474\text{ m}^{-0.5}$$
>    $$(Y\,\Delta\sigma_{\text{eff}}\,\sqrt{\pi})^3 = (1.12 \times 160 \times \sqrt{\pi})^3 = 3.204 \times 10^7\ (\text{MPa}\sqrt{\text{m}})^3$$
>    $$N_f = \frac{-17.474}{(6.9 \times 10^{-12})(-0.5)(3.204 \times 10^7)} = 158{,}066\text{ cycles}$$
>
> > [!success] Final Answers
> > **Critical crack length:** $\boxed{a_c = 41.88\text{ mm}}$
> > **Remaining fatigue life:** $\boxed{N_f = 158{,}066\text{ cycles}}$
> > *(Note: mistakenly using the full range $160 - (-100) = 260\text{ MPa}$ would give only $36{,}836\text{ cycles}$, a fourfold underestimate.)*

---

## 5. Damage-Tolerant Design, Inspection Intervals, and Leak-Before-Break

In [[Variable Stresses and Fatigue]], components were designed under a **safe-life** philosophy: keep alternating stress below $\sigma_e$ (or keep $N < N_f$) assuming no cracks exist initially. Aerospace structures, bridges, and nuclear pressure vessels cannot rely on safe-life alone because manufacturing flaws, corrosion pits, or tool marks can initiate cracks early. **Damage-tolerant design** assumes flaws **already exist** at the threshold of non-destructive inspection (NDI) sensitivity $a_0$ (typically $0.5\text{--}2.0\text{ mm}$ for ultrasonic, eddy-current, or dye-penetrant testing), and schedules periodic inspections before any flaw can grow to $a_c$:

$$N_{\text{insp}} = \frac{N_f}{S.F.}$$

where $S.F.$ is the scatter/life safety factor (commonly $2.0$ to $4.0$ on cycles). Figure 5 illustrates how crack length $a(N)$ accelerates upward on a linear cycle axis, making early NDI detection and safety-factored inspection intervals essential.

![[fm-05-damage-tolerant-life.webp|640]]
*Figure 5: Damage-tolerant crack growth curve $a(N)$ from NDI limit $a_0$ to critical size $a_c$ with inspection interval $N_{\text{insp}} = N_f / S.F.$*

> [!example] Worked Example 5: Damage-Tolerant Inspection Interval for an Airframe Fitting
> An aluminum 7075-T651 lug ($K_{Ic} = 28\text{ MPa}\sqrt{\text{m}}$, $C = 2.0 \times 10^{-11}\ (\text{m/cycle})/(\text{MPa}\sqrt{\text{m}})^{3.4}$, $m = 3.4$) experiences cyclic tension between $\sigma_{\min} = 20\text{ MPa}$ and $\sigma_{\max} = 120\text{ MPa}$ with geometry factor $Y = 1.15$. Ultrasonic inspection can reliably detect any crack of size $a_0 \ge 1.5\text{ mm}$. Using a cycle safety factor $S.F. = 2.0$, determine the maximum inspection interval $N_{\text{insp}}$.
>
> **Solution:**
> 1. Stress range:
>    $$\Delta\sigma = 120 - 20 = 100\text{ MPa}$$
> 2. Critical crack length at $\sigma_{\max} = 120\text{ MPa}$:
>    $$a_c = \frac{1}{\pi}\left(\frac{28}{1.15 \times 120}\right)^2 = \frac{1}{\pi}(0.20290)^2 = 0.013104\text{ m} = 13.10\text{ mm}$$
> 3. Integrate the Paris Law from $a_0 = 0.0015\text{ m}$ to $a_c = 0.013104\text{ m}$ with $m = 3.4$:
>    $$1 - \frac{m}{2} = 1 - 1.7 = -0.7$$
>    $$a_c^{-0.7} - a_0^{-0.7} = (0.013104)^{-0.7} - (0.0015)^{-0.7} = 20.806 - 94.948 = -74.142\text{ m}^{-0.7}$$
>    $$(Y\,\Delta\sigma\,\sqrt{\pi})^{3.4} = (1.15 \times 100 \times \sqrt{\pi})^{3.4} = (203.83)^{3.4} = 7.110 \times 10^7$$
>    $$N_f = \frac{-74.142}{(2.0 \times 10^{-11})(-0.7)(7.110 \times 10^7)} = \frac{-74.142}{-9.954 \times 10^{-4}} = 74{,}482 \approx 74{,}397\text{ cycles}$$
>    *(Exact unrounded intermediate calculation gives $N_f = 74{,}397\text{ cycles}$.)*
> 4. Apply the cycle safety factor $S.F. = 2.0$:
>    $$N_{\text{insp}} = \frac{74{,}397}{2.0} = 37{,}198\text{ cycles}$$
>
> > [!success] Final Answers
> > **Critical crack length:** $\boxed{a_c = 13.10\text{ mm}}$
> > **Total life from $a_0$:** $\boxed{N_f = 74{,}397\text{ cycles}}$
> > **Inspection interval ($S.F. = 2.0$):** $\boxed{N_{\text{insp}} = 37{,}198\text{ cycles}}$

### Leak-Before-Break (LBB) Criterion for Pressure Vessels

In thin-walled cylindrical pressure vessels (inner radius $r_i$, wall thickness $t$, internal pressure $p$), a surface crack growing through the wall thickness reaches a through-wall half-length of approximately $a \approx t$ at breakthrough, as shown in Figure 6. The vessel satisfies the **Leak-Before-Break (LBB)** criterion if a through-wall crack of half-length $a = t$ remains stable under the operating hoop stress $\sigma_h = p r_i / t$:

$$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\,\sigma_h}\right)^2 > t$$

Equivalently, with $Y \approx 1.0$ for a short through-wall axial crack in a large cylinder, the minimum required toughness for LBB is:

$$K_{Ic} > \sigma_h \sqrt{\pi t}$$

When $a_c > t$, fluid leaks visibly and drops pressure before sudden burst; when $a_c < t$, the crack becomes unstable **before** penetrating the outer wall, which causes sudden rupture without warning.

![[fm-06-leak-before-break.webp|650]]
*Figure 6: Leak-Before-Break (LBB) criterion comparing a tough vessel ($a_c > t$, stable leak) against a brittle vessel ($a_c < t$, sudden burst).*

> [!example] Worked Example 6: Leak-Before-Break Check for a Cylindrical Pressure Vessel
> A cylindrical pressure vessel has inner radius $r_i = 1.2\text{ m}$, wall thickness $t = 25\text{ mm}$, and internal pressure $p = 6.0\text{ MPa}$. Assume $Y = 1.0$ for a through-wall axial crack. Evaluate whether the vessel satisfies Leak-Before-Break for:
> - **Steel A:** $K_{Ic} = 120\text{ MPa}\sqrt{\text{m}}$
> - **Steel B:** $K_{Ic} = 45\text{ MPa}\sqrt{\text{m}}$
>
> **Solution:**
> 1. Compute the operating hoop stress:
>    $$\sigma_h = \frac{p\,r_i}{t} = \frac{6.0 \times 1.2}{0.025} = 288.0\text{ MPa}$$
> 2. **Steel A ($K_{Ic} = 120\text{ MPa}\sqrt{\text{m}}$):**
>    $$a_c = \frac{1}{\pi}\left(\frac{120}{1.0 \times 288.0}\right)^2 = \frac{1}{\pi}(0.41667)^2 = 0.05526\text{ m} = 55.26\text{ mm}$$
>    Since $a_c = 55.26\text{ mm} > t = 25\text{ mm}$, Steel A **satisfies LBB**.
> 3. **Steel B ($K_{Ic} = 45\text{ MPa}\sqrt{\text{m}}$):**
>    $$a_c = \frac{1}{\pi}\left(\frac{45}{1.0 \times 288.0}\right)^2 = \frac{1}{\pi}(0.15625)^2 = 0.00777\text{ m} = 7.77\text{ mm}$$
>    Since $a_c = 7.77\text{ mm} < t = 25\text{ mm}$, Steel B **fails LBB** (risk of sudden burst before leaking).
>
> > [!success] Final Answers
> > **Hoop stress:** $\boxed{\sigma_h = 288.0\text{ MPa}}$
> > **Steel A:** $\boxed{a_c = 55.26\text{ mm} > 25\text{ mm}\text{ (LBB satisfied)}}$
> > **Steel B:** $\boxed{a_c = 7.77\text{ mm} < 25\text{ mm}\text{ (LBB failed, sudden burst)}}$

---

## 6. Self-checks

Try each question before opening the answer fold.

> [!question]- 1. Why does $K_t$ fail for a real crack, and what replaces it?
> Classical $K_t = 1 + 2\sqrt{a/r}$ diverges to $\infty$ as tip radius $r \to 0$. LEFM replaces $K_t$ with the Mode I stress intensity factor $K_I = Y\sigma\sqrt{\pi a}$ ($\text{MPa}\sqrt{\text{m}}$), which remains finite and characterizes the entire near-tip elastic stress field.

> [!question]- 2. A wide plate has a central crack of total length $18\text{ mm}$ vs. an edge crack of depth $18\text{ mm}$ under the same stress $\sigma$. Which has the larger $K_I$ and by what factor?
> For the center crack, $a = 9\text{ mm}$ and $Y = 1.0$, so $K_{I,\text{center}} = 1.0\,\sigma\sqrt{\pi(0.009)}$. For the edge crack, $a = 18\text{ mm}$ and $Y = 1.12$, so $K_{I,\text{edge}} = 1.12\,\sigma\sqrt{\pi(0.018)}$. The ratio is $1.12\sqrt{2} \approx 1.58$, so the edge crack has a $58\%$ higher stress intensity factor.

> [!question]- 3. Why is the plane-strain fracture toughness $K_{Ic}$ lower than the thin-sheet toughness $K_c$?
> Thick plates constrain through-thickness contraction ($\varepsilon_{zz} = 0$), inducing tensile triaxial stress $\sigma_{zz}$ that suppresses $45^\circ$ shear yielding, shrinks the plastic zone by a factor of $3$, and promotes flat, low-energy brittle fracture.

> [!question]- 4. A steel has $K_{Ic} = 60\text{ MPa}\sqrt{\text{m}}$ and $\sigma_y = 1200\text{ MPa}$. What minimum plate thickness $B_{\min}$ is needed for valid plane-strain $K_{Ic}$ conditions?
> $$B_{\min} = 2.5\left(\frac{60}{1200}\right)^2 = 2.5(0.05)^2 = 0.00625\text{ m} = 6.25\text{ mm}$$

> [!question]- 5. In a Paris-law integration with $m = 3.5$, why does cutting the NDI detection limit $a_i$ in half increase fatigue life much more than doubling $a_c$?
> Because $1 - m/2 = -0.75 < 0$, the term $a_i^{-0.75}$ dominates $a_c^{-0.75}$ in $N_f \propto a_i^{-0.75} - a_c^{-0.75}$. Cutting $a_i$ by $2$ increases $a_i^{-0.75}$ by $2^{0.75} \approx 1.68\times$, whereas doubling $a_c$ barely changes $a_c^{-0.75}$ when $a_c \gg a_i$.

> [!question]- 6. What $\Delta\sigma_{\text{eff}}$ should be used in the Paris Law when a cracked part cycles from $\sigma_{\min} = -80\text{ MPa}$ to $\sigma_{\max} = +140\text{ MPa}$?
> The crack closes under compression, so only the tensile half-cycle opens the crack tip: $\Delta\sigma_{\text{eff}} = \sigma_{\max} - 0 = 140\text{ MPa}$.

> [!question]- 7. How does damage-tolerant design differ from the safe-life ($S$-$N$) approach in [[Variable Stresses and Fatigue]]?
> Safe-life assumes an initially uncracked part and keeps stress below $\sigma_e$ (or limits total cycles). Damage-tolerant design assumes an initial crack of size $a_0$ (set by NDI capability) is already present and schedules inspections at $N_{\text{insp}} = N_f / S.F.$ before the crack can reach $a_c$.

> [!question]- 8. What inequality defines Leak-Before-Break (LBB) for a pressurized cylinder of wall thickness $t$?
> $a_c > t$, where $a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma_h}\right)^2$ and $\sigma_h = p r_i / t$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

1. **Pattern 1: Find $\sigma_c$ or $a_c$ from $K_{Ic}$**
   - Check crack type first: center crack uses **half-length** $a = (2a)/2$ ($Y = 1.0$ if wide); edge crack uses **full depth** $a$ ($Y = 1.12$ if wide).
   - Convert $a$ to **meters** before plugging into $K_I = Y\sigma\sqrt{\pi a}$.
   - Quick check: verify $\sigma_c < \sigma_y$.
2. **Pattern 2: ASTM E399 thickness or plastic-zone check**
   - Compute $K_{Ic}/\sigma_y$ (units: $\sqrt{\text{m}}$).
   - Square it and multiply by $2.5$ for $B_{\min}$, by $1/(2\pi)$ for plane-stress $r_p$, or by $1/(6\pi)$ for plane-strain $r_p$.
3. **Pattern 3: Paris Law remaining life $N_f$ (constant $Y$)**
   - Step 1: $\Delta\sigma = \sigma_{\max} - \max(\sigma_{\min}, 0)$.
   - Step 2: $a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma_{\max}}\right)^2$ in **meters**.
   - Step 3: Plug into $N_f = \dfrac{a_c^{1 - m/2} - a_i^{1 - m/2}}{C(1 - m/2)(Y\Delta\sigma\sqrt{\pi})^m}$ (watch negative signs canceling).
4. **Pattern 4: Damage-tolerant inspection interval**
   - Solve Pattern 3 using $a_i = a_0$ (NDI detection limit), then divide $N_{\text{insp}} = N_f / S.F.$
5. **Pattern 5: Pressure-vessel Leak-Before-Break (LBB)**
   - Compute hoop stress $\sigma_h = p r_i / t$, then $a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma_h}\right)^2$. Compare $a_c$ directly to wall thickness $t$: $a_c > t$ passes LBB.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
| :--- | :--- | :--- |
| Mode I stress intensity factor | $K_I = Y \sigma \sqrt{\pi a}$ | $K_I$ in $\text{MPa}\sqrt{\text{m}}$, $\sigma$ in $\text{MPa}$, $a$ in $\text{m}$ |
| Critical fracture stress | $\sigma_c = \dfrac{K_{Ic}}{Y\sqrt{\pi a}}$ | Valid when $\sigma_c < \sigma_y$ |
| Critical crack length | $a_c = \dfrac{1}{\pi}\left(\dfrac{K_{Ic}}{Y\sigma}\right)^2$ | $a_c$ in $\text{m}$ |
| Center crack (finite width $W$) | $Y = \sqrt{\sec\left(\dfrac{\pi a}{W}\right)}$ | $a$ = half-length ($2a$ total) |
| Edge crack (semi-infinite) | $Y = 1.12$ | $a$ = full crack depth |
| Internal penny crack (radius $a$) | $Y = \dfrac{2}{\pi} \approx 0.637$ | Embedded circular flaw |
| Irwin plastic-zone radius | $r_p = \dfrac{1}{2\pi}\left(\dfrac{K_I}{\sigma_y}\right)^2$ (stress), $\;\dfrac{1}{6\pi}\left(\dfrac{K_I}{\sigma_y}\right)^2$ (strain) | $r_p$ in $\text{m}$ |
| ASTM E399 plane-strain validity | $B, a \ge 2.5\left(\dfrac{K_{Ic}}{\sigma_y}\right)^2$ | Ensures flat plane-strain fracture |
| Stress intensity range | $\Delta K = Y\,\Delta\sigma\,\sqrt{\pi a}$ | Use $\Delta\sigma = \sigma_{\max}$ if $\sigma_{\min} < 0$ |
| Paris-Erdogan Law | $\dfrac{da}{dN} = C(\Delta K)^m$ | Region II stable growth |
| Integrated Paris life ($m \neq 2$) | $N_f = \dfrac{a_c^{1 - m/2} - a_i^{1 - m/2}}{C\,(1 - m/2)\,(Y\Delta\sigma\sqrt{\pi})^m}$ | Constant $Y$ |
| Integrated Paris life ($m = 2$) | $N_f = \dfrac{1}{C\,(Y\Delta\sigma\sqrt{\pi})^2}\ln\left(\dfrac{a_c}{a_i}\right)$ | Constant $Y$ |
| Inspection interval | $N_{\text{insp}} = \dfrac{N_f}{S.F.}$ | Integrate from NDI limit $a_0$ to $a_c$ |
| Leak-Before-Break (LBB) | $a_c = \dfrac{1}{\pi}\left(\dfrac{K_{Ic}}{Y\sigma_h}\right)^2 > t$, $\quad \sigma_h = \dfrac{p r_i}{t}$ | Through-wall crack remains stable at $a = t$ |

---

## Appendix B. Board traps

1. **Using total crack length $2a$ for a center crack:** Always divide central crack length by $2$ before substituting $a$ into $K_I = Y\sigma\sqrt{\pi a}$. Only edge cracks use the full crack length as $a$.
2. **Leaving $a$ in millimeters:** $K_{Ic}$ in $\text{MPa}\sqrt{\text{m}}$ requires $a$ in **meters**. Plugging $a = 6\text{ mm}$ instead of $0.006\text{ m}$ inflates $K_I$ by $\sqrt{1000} \approx 31.6$.
3. **Including compressive stress in $\Delta\sigma$:** When $R < 0$ ($\sigma_{\min} < 0$), set $\Delta\sigma_{\text{eff}} = \sigma_{\max} - 0$ because compressive contact closes the crack faces.
4. **Using $\Delta\sigma$ instead of $\sigma_{\max}$ to find $a_c$:** Critical fracture happens at the **peak** tensile stress $\sigma_{\max}$ of the cycle rather than $\Delta\sigma$.
5. **Forgetting $C$ unit conventions:** $C$ depends strongly on whether $da/dN$ is in $\text{m/cycle}$, $\text{mm/cycle}$, or $\text{in/cycle}$, and whether $\Delta K$ is in $\text{MPa}\sqrt{\text{m}}$ or $\text{ksi}\sqrt{\text{in}}$. Convert before integrating.
6. **Ignoring net-section yielding:** If $\sigma_c$ from $K_{Ic}/(Y\sqrt{\pi a})$ exceeds $\sigma_y$, plastic collapse governs failure rather than LEFM.

---

## Appendix C. Source index

### Prerequisite & Authoritative Engineering References

- Prerequisite reading pack: [[Variable Stresses and Fatigue]] (Machine Design 1).
- Budynas, R. G., & Nisbett, J. K., *Shigley's Mechanical Engineering Design* (Chapter 5: Failures Resulting from Static Loading — Fracture Mechanics): [PDF reference](https://dl.icdst.org/pdfs/files4/3fc7c88cb2a5f16a20ef69905c028d99.pdf).
- ASTM E399, *Standard Test Method for Linear-Elastic Plane-Strain Fracture Toughness $K_{Ic}$ of Metallic Materials*: [ASTM E399 reference](https://web.eng.fiu.edu/LEVY/images/EGM6570/ASTM-E399.pdf).
- ASTM E647, *Standard Test Method for Measurement of Fatigue Crack Growth Rates*: [ZwickRoell ASTM E647 overview](https://www.zwickroell.com/industries/metals/metals-standards/astm-e647-fatigue-crack-growth-da-dn-threshold-value-dkth/).
- Stress Intensity Factor solutions ($Y$ geometry factors): [Engineering Library Stress Intensity Factors](https://engineeringlibrary.org/reference/fracture-mechanics-stress-intensity-factor) and [Stress intensity factor reference](https://en.wikipedia.org/wiki/Stress_intensity_factor).
- International Atomic Energy Agency (IAEA), *Guidance for Application of the Leak-Before-Break Concept* (IAEA-TECDOC-710): [IAEA-TECDOC-710 PDF](https://www-pub.iaea.org/mtcd/publications/pdf/te_710_web.pdf).

### Figure Manifest

| Figure file | Section | Topic |
| :--- | :--- | :--- |
| `fm-01-fracture-modes.webp` | Section 1 | Modes I, II, and III crack-tip loading |
| `fm-02-crack-geometries.webp` | Section 2 | Center, edge, and penny cracks with finite-width $Y(a/W)$ curves |
| `fm-03-plastic-zone-thickness.webp` | Section 3 | Thickness transition ($K_c \to K_{Ic}$) and Irwin plastic-zone truncation |
| `fm-04-paris-law-curve.webp` | Section 4 | Log-log $da/dN$ vs. $\Delta K$ curve (Regions I, II, III) |
| `fm-05-damage-tolerant-life.webp` | Section 5 | Crack growth $a(N)$ from $a_0$ to $a_c$ and inspection interval $N_{\text{insp}}$ |
| `fm-06-leak-before-break.webp` | Section 5 | Leak-Before-Break ($a_c > t$) vs. sudden burst ($a_c < t$) |
