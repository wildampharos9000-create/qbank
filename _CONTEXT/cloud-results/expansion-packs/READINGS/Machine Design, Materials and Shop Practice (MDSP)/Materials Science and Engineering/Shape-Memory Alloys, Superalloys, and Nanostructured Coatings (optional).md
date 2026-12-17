---
type: reading-pack
area: Machine Design, Materials and Shop Practice
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Nonferrous metals & alloys"
subtopic:
  - "Shape-memory alloys"
  - "Superalloys & high-temperature metallurgy"
  - "Nanostructured & thermal barrier coatings"
concepts:
  - Thermoelastic martensitic transformation, B2 austenite to B19' martensite, and transformation temperatures (Ms, Mf, As, Af, Md)
  - One-way and two-way shape-memory effect, detwinning, superelasticity, and Clausius-Clapeyron stress-temperature slope
  - NiTi (Nitinol), Cu-based, and Fe-based shape-memory alloys; actuator work density and functional fatigue
  - Nickel-base, cobalt-base, and iron-nickel-base superalloys; gamma matrix, L1_2 gamma-prime, and D0_22 gamma-double-prime precipitates
  - Anomalous yield strength of gamma-prime (Kear-Wilsdorf locking), lattice misfit, rafting, and equiaxed vs. DS vs. single-crystal casting
  - High-temperature creep (Larson-Miller parameter), chromia vs. alumina oxidation scales, and Type I/II hot corrosion
  - Hall-Petch breakdown, inverse Hall-Petch softening, and Veprek superhard nanocomposite coatings (nc-TiN/a-Si3N4)
  - Thermal barrier coatings (TBCs): 7YSZ top coat, thermally grown oxide (TGO), MCrAlY bond coat, EB-PVD vs. APS, and thermal drop
  - PVD, CVD, ALD, DLC, and superlattice coatings; Oliver-Pharr nanoindentation, Stoney residual stress, and H/E ratios
needs:
  - "[[Engineering Materials and Corrosion]]"
  - "[[Polymers, Ceramics, Glasses, Refractories, and Composite Materials]]"
sources:
  - "Otsuka and Wayman, Shape Memory Materials, Cambridge University Press, 1998 (pp. 1-48, 117-148)"
  - "Lagoudas, Shape Memory Alloys: Modeling and Engineering Applications, Springer, 2008 (pp. 1-52)"
  - "Reed, The Superalloys: Fundamentals and Applications, Cambridge University Press, 2006 (pp. 1-32, 33-120, 121-216)"
  - "Donachie and Donachie, Superalloys: A Technical Guide, 2nd ed., ASM International, 2002 (pp. 1-60)"
  - "Padture, Gell, and Jordan, Thermal Barrier Coatings for Gas-Turbine Engine Applications, Science 296(5566), 2002 (pp. 280-284)"
  - "Ohring, Materials Science of Thin Films, 2nd ed., Academic Press, 2002 (pp. 711-768)"
  - "Veprek et al., Superhard Nanocomposites, Surface and Coatings Technology / J. Vac. Sci. Technol. A (pp. 1-24)"
  - "Callister and Rethwisch, Materials Science and Engineering: An Introduction, 10th ed. (ch. 11, 16, 17)"
  - "[[Engineering Materials and Corrosion]]"
  - "[[Polymers, Ceramics, Glasses, Refractories, and Composite Materials]]"
status: unread
board-subject: MD
tags:
  - reading-pack
  - materials-science
  - shape-memory-alloys
  - superalloys
  - nanostructured-coatings
  - thermal-barrier-coatings
  - optional
  - mdsp
---

# Shape-Memory Alloys, Superalloys, and Nanostructured Coatings (optional)

> [!abstract] Overview
> - **Section 1:** Why conventional alloys hit thermal, functional, and surface ceilings, and how homologous temperature frames advanced material design.
> - **Section 2:** Shape-memory alloys (SMAs): thermoelastic martensite, transformation temperatures ($M_s, M_f, A_s, A_f, M_d$), one-way and two-way SME, superelasticity, the Clausius-Clapeyron relation, and actuator sizing.
> - **Section 3:** Superalloy metallurgy: Ni-, Co-, and Fe-Ni-base alloys, $\gamma/\gamma'/\gamma''$ strengthening, Kear-Wilsdorf cross-slip locking, lattice misfit $\delta$, and rafting.
> - **Section 4:** Superalloy casting (equiaxed, directionally solidified, single-crystal), Larson-Miller creep-rupture scaling, oxidation scales, and hot corrosion.
> - **Section 5:** Nanostructured coatings: Hall-Petch breakdown, inverse Hall-Petch softening, Veprek superhard nanocomposites (`nc-TiN/a-Si3N4`), multilayer superlattices, PVD/CVD/ALD routes, and DLC tribology.
> - **Section 6:** Thermal barrier coatings (7YSZ, TGO, MCrAlY bond coat, EB-PVD vs. APS), 1D thermal drop, Oliver-Pharr nanoindentation, and Stoney residual film stress.
> - **Section 7, Section 8, and Appendices:** Engineering selection envelope, seven folded self-checks, three-minute Solving Guide, formula sheet (Appendix A), board traps (Appendix B), and source index (Appendix C).
> - **Worked examples:** Seven verified calculations covering Clausius-Clapeyron stress shift, SMA wire actuator sizing, superalloy lattice misfit, Larson-Miller creep sensitivity, Hall-Petch scaling, 7YSZ thermal drop, and Stoney residual stress with nanoindentation limits.

**Sources.** Otsuka and Wayman, *Shape Memory Materials* (1998, pp. 1–48, 117–148); Lagoudas, *Shape Memory Alloys* (2008, pp. 1–52); Reed, *The Superalloys: Fundamentals and Applications* (2006, pp. 1–216); Donachie and Donachie, *Superalloys: A Technical Guide* (2nd ed., 2002, pp. 1–60); Padture, Gell, and Jordan, *Science* 296(5566) (2002, pp. 280–284); Ohring, *Materials Science of Thin Films* (2nd ed., 2002, pp. 711–768); Veprek et al. on superhard nanocomposites; and Callister and Rethwisch (10th ed., ch. 11, 16, 17).

**How to read this pack.** This is an optional further-reading pack extending the core materials curriculum. Sections 2, 3, and 5 build physical mechanisms; Sections 2.4, 3.3, 4.2, 5.1, 6.2, and 6.3 carry the quantitative models and worked examples.

**Assumed background.** [[Engineering Materials and Corrosion]] (nonferrous alloys, nickel alloys, oxidation, Pilling-Bedworth ratio), [[Polymers, Ceramics, Glasses, Refractories, and Composite Materials]] (ceramics, thermal shock, composites), [[Phase Diagrams, Phase Transformations and Heat Treatment]] (martensite, precipitation hardening), and [[Mechanical Properties, Dislocations and Strengthening]] (Hall-Petch, creep, Larson-Miller parameter).

---

## 1. Why conventional alloys hit a ceiling

Most structural machines use carbon steels, alloy steels, aluminum alloys, or titanium alloys covered in [[Engineering Materials and Corrosion]]. Those alloys perform well when loads stay below yield, temperatures remain modest, and surfaces face mild wear. Three engineering regimes break those assumptions at once:

1. **Large recoverable actuation or elastic strain:** Conventional metals deform elastically to roughly $0.2\text{–}0.5\%$ strain before dislocations glide permanently. A vascular stent crushed into a catheter or a solid-state thermal actuator needs $4\text{–}8\%$ recoverable strain without yielding.
2. **Sustained load near the melting point:** Inside the first-stage turbine of a jet engine or combined-cycle gas turbine, centrifugal stress pulls on blades bathed in gas above $1350\ ^\circ\text{C}$. Plain steels soften above $500\ ^\circ\text{C}$, and Ti-6Al-4V loses creep strength and oxidizes rapidly above $550\ ^\circ\text{C}$.
3. **Extreme surface wear, friction, or thermal flux:** Bulk alloys with high fracture toughness rarely possess the hardness of a ceramic cutting edge or the thermal insulation of zirconia. Making the whole component out of ceramic invites brittle fracture, as explained in [[Polymers, Ceramics, Glasses, Refractories, and Composite Materials]].

A single dimensionless ratio governs high-temperature survival: the **homologous temperature** $T_H = T / T_m$, where both service temperature $T$ and absolute melting temperature $T_m$ are in kelvin *(Reed, p. 4)*. Once $T_H > 0.4\text{–}0.5$, thermally activated vacancy diffusion allows dislocations to climb around obstacles and drives steady-state creep. Single-crystal nickel superalloys operate continuously at $T_H \approx 0.80\text{–}0.85$, and adding an internally cooled ceramic **thermal barrier coating (TBC)** lets the surrounding gas exceed the melting point of the metal itself *(Padture et al., p. 280)*.

> [!tip] Quick fact
> - **Conventional metal elastic limit:** $\sim 0.2\text{–}0.5\%$ strain; **NiTi shape-memory alloy** recovers up to **$6\text{–}8\%$ strain**.
> - **Creep threshold:** Diffusion-controlled creep becomes significant above $T_H = T/T_m \approx 0.4$ (in kelvin).
> - **Ni-base single-crystal superalloys** operate up to $T_H \approx 0.85$ ($\sim 1100\ ^\circ\text{C}$ metal temperature); with 7YSZ TBCs and internal cooling, gas-stream temperatures exceed $1400\ ^\circ\text{C}$.

![[smasc-01-temperature-capability-map.webp|480]]
*Maximum continuous service temperature of conventional structural alloys compared against superalloys and TBC-protected single-crystal turbine blades (data from Reed, pp. 4–12; Padture et al., p. 280).*

---

## 2. Shape-memory alloys: thermoelastic martensite and recovery

A nickel-titanium (NiTi) wire bent into a tight loop at room temperature looks permanently deformed. Drop that wire into warm water ($60\ ^\circ\text{C}$), and it snaps back to a straight rod with enough force to lift a weight hundreds of times its own mass. Unlike the brittle martensite formed by quenching steel in [[Phase Diagrams, Phase Transformations and Heat Treatment]], the martensite in a **shape-memory alloy (SMA)** transforms reversibly without creating permanent dislocation tangles.

### 2.1 Thermoelastic martensitic transformation

In quenched carbon steel, martensite forms with a large volume change and high interfacial energy, locking in dense dislocation networks so reheating decomposes it into ferrite and cementite rather than reversing the lattice shear. In an SMA such as equiatomic **NiTi (Nitinol, $\sim 50\text{ at.}\%\text{ Ni}$ or $55\text{ wt.}\%\text{ Ni}$)**, the transformation is **diffusionless** and **thermoelastic** *(Otsuka & Wayman, pp. 1–18)*:

- **High-temperature parent phase (austenite, $A$):** Ordered cubic **B2** ($\text{CsCl}$-type) crystal structure. High symmetry gives it high stiffness ($E_A \approx 70\text{–}83\text{ GPa}$ in NiTi).
- **Low-temperature product phase (martensite, $M$):** Lower-symmetry **B19' monoclinic** structure ($E_M \approx 28\text{–}41\text{ GPa}$).

Because the monoclinic lattice has lower symmetry than the cubic parent, cooling without external load creates multiple crystallographic orientations (**variants**) arranged in self-accommodating **twins**. The macroscopic shape stays unchanged during cooling because the twin shear strains cancel out. When an external stress is applied to twinned martensite, mobile twin boundaries sweep through the crystal so variants aligned with the load grow at the expense of others (**detwinning**). Because detwinning rearranges atoms by coordinated twinning shear rather than breaking bonds via dislocation slip, the atomic neighborhood order is preserved. Heating above the reverse transformation temperature restores every atom to its original B2 lattice site and recovers the parent shape *(Lagoudas, pp. 4–12)*.

> [!info] Thermoelastic martensite
> **Thermoelastic martensite** is a diffusionless, crystallographically reversible solid-state phase transformation in which the driving chemical free-energy change balances elastic strain energy stored at coherent twin and habit-plane interfaces.
>
> Unlike ferrous martensite, it grows or shrinks continuously as temperature or stress changes, without permanent slip when strain remains below the detwinning limit.
>
> *(Otsuka & Wayman, pp. 12–18)*

### 2.2 Transformation temperatures and thermal hysteresis

Four characteristic zero-stress temperatures define the transformation window of any SMA, measured by **Differential Scanning Calorimetry (DSC)** per **ASTM F2004** or **Bend and Free Recovery (BFR)** per **ASTM F2082** *(Lagoudas, pp. 8–10)*:

| Symbol | Name | Physical meaning |
|---|---|---|
| $M_s$ | Martensite start | Temperature where $A \rightarrow M$ begins on cooling |
| $M_f$ | Martensite finish | Temperature where cooling conversion to $M$ completes ($100\%$ martensite) |
| $A_s$ | Austenite start | Temperature where $M \rightarrow A$ begins on heating |
| $A_f$ | Austenite finish | Temperature where heating conversion to $A$ completes ($100\%$ austenite) |
| $M_d$ | Martensite desist | Maximum temperature at which stress can still induce martensite before plastic slip occurs |

Because moving phase interfaces dissipates frictional energy, the heating path lags the cooling path by a **thermal hysteresis** $\Delta T_h$:

$$\Delta T_h = A_f - M_s \quad \text{(or } A_p - M_p \text{ from DSC peaks)}$$

For binary NiTi, $\Delta T_h$ is typically **$20\text{–}40\ ^\circ\text{C}$** *(Otsuka & Wayman, p. 51)*. Adding small amounts of copper ($\text{NiTiCu}$) narrows hysteresis to $10\text{–}15\ ^\circ\text{C}$ for faster actuators, while adding niobium ($\text{NiTiNb}$) widens hysteresis above $100\ ^\circ\text{C}$ so pipe couplings stay locked across wide ambient temperature swings. An intermediate rhombohedral **R-phase** can also appear in cold-worked or aged NiTi with a very narrow hysteresis of $2\text{–}5\ ^\circ\text{C}$, though its recoverable strain is limited to $\sim 1\%$ *(Otsuka & Wayman, pp. 62–66)*.

> [!tip] Quick fact
> - **Ordering of transformation temperatures:** Usually $M_f < M_s < A_s < A_f < M_d$ (for narrow-hysteresis alloys, $A_s$ can sit slightly below $M_s$, but $A_f > M_s$ always holds).
> - **Composition sensitivity of NiTi:** Shifting nickel content by just **$0.1\text{ at.}\%$** above $50\text{ at.}\%\text{ Ni}$ drops $M_s$ by roughly **$10\ ^\circ\text{C}$**. Tight vacuum induction melting (VIM) or vacuum arc remelting (VAR) is mandatory *(ASTM F2063)*.

### 2.3 Shape-memory effect versus superelasticity

An SMA exhibits two distinct mechanical responses depending on where the operating temperature $T$ sits relative to $M_f$, $A_f$, and $M_d$ *(Lagoudas, pp. 10–18)*:

1. **One-Way Shape-Memory Effect (OWSME, $T < M_f$):** Start in twinned martensite. Applying stress above the detwinning plateau ($\sim 100\text{–}150\text{ MPa}$ in NiTi) reorients twins up to $6\text{–}8\%$ strain. Unloading leaves a large apparent residual strain. Heating above $A_f$ converts detwinned martensite back to B2 austenite and recovers the original shape. Cooling back below $M_f$ forms self-accommodating twins again with no further shape change.
2. **Two-Way Shape-Memory Effect (TWSME):** After thermomechanical "training" (repeated stress-assisted cycling that introduces oriented internal dislocation stress fields), the alloy remembers both a hot shape (austenite) and a cold shape (preferred martensite variants) without an external bias spring. Recoverable strain is smaller ($\sim 2\text{–}3\%$), and recovery force on cooling is weak.
3. **Superelasticity / Pseudoelasticity ($A_f < T < M_d$):** The alloy starts as stable B2 austenite. Applying stress above a critical threshold induces **stress-induced martensite (SIM)** across a flat loading plateau out to $6\text{–}8\%$ strain. Because austenite is the thermodynamically stable phase at $T > A_f$, simply removing the load reverses martensite back to austenite along a lower unloading plateau. No heating is required, and the enclosed stress-strain area dissipates mechanical vibration energy.

If $T > M_d$, the stress required to induce martensite exceeds the critical slip stress of austenite; the alloy yields permanently by ordinary dislocation glide and loses superelasticity.

![[smasc-02-sma-hysteresis-superelasticity.webp|480]]
*Thermal hysteresis of martensite fraction $\xi(T)$ during cooling and heating (left) and stress-strain comparison between superelasticity ($A_f < T < M_d$) and detwinning shape-memory recovery ($T < M_f$) (right) (adapted from Lagoudas, pp. 11–17).*

### 2.4 Clausius-Clapeyron relation and actuator mechanics

Stress stabilizes martensite because the transformation shear strain $\varepsilon_{\text{tr}}$ does mechanical work $\sigma \varepsilon_{\text{tr}}$ along the loading axis. Equating the Gibbs free-energy change across the $A \leftrightarrow M$ phase boundary yields the uniaxial **Clausius-Clapeyron relation** for SMAs *(Otsuka & Wayman, p. 29; Lagoudas, p. 21)*:

$$\frac{d\sigma}{dT} = -\frac{\Delta H_{\text{vol}}}{T_0 \varepsilon_{\text{tr}}} = -\frac{\rho \Delta H_{\text{mass}}}{T_0 \varepsilon_{\text{tr}}} = C_M$$

where:
- $\frac{d\sigma}{dT} = C_M$ is the **stress-influence coefficient** (typically **$5\text{–}8\text{ MPa/K}$** for NiTi),
- $\Delta H_{\text{vol}}$ is the latent heat of the exothermic $A \rightarrow M$ transformation per unit volume (negative on cooling, so $-\Delta H_{\text{vol}} > 0$, in $\text{J/m}^3$ or $\text{MJ/m}^3$),
- $\rho$ is density ($\approx 6450\text{ kg/m}^3$ for NiTi) and $\Delta H_{\text{mass}}$ is specific transformation enthalpy ($\approx -15\text{ to }-25\text{ kJ/kg}$),
- $T_0$ is the equilibrium transformation temperature ($\text{K}$), approximated by $\frac{1}{2}(M_s + A_f)$,
- $\varepsilon_{\text{tr}}$ is the maximum uniaxial transformation strain (dimensionless, $\sim 0.05\text{–}0.07$ in polycrystalline NiTi).

Because $C_M > 0$, raising the operating temperature $T$ increases the critical stress needed to form stress-induced martensite linearly:

$$\sigma_{\text{crit}}(T_2) = \sigma_{\text{crit}}(T_1) + C_M (T_2 - T_1)$$

For an SMA wire actuator of cross-sectional area $A$ and active length $L_0$ working against a constant recovery stress $\sigma_{\text{rec}}$ over a cyclic recoverable strain $\varepsilon_{\text{rec}}$ (kept to $3\text{–}4\%$ for $> 10^5$ cycles to limit **functional fatigue**), the actuation force, stroke, mechanical work, and volumetric work density are:

$$F = \sigma_{\text{rec}} A, \qquad \Delta L = \varepsilon_{\text{rec}} L_0, \qquad W = F \Delta L, \qquad u_w = \frac{W}{A L_0} = \sigma_{\text{rec}} \varepsilon_{\text{rec}}$$

NiTi delivers work densities of **$5\text{–}10\text{ MJ/m}^3$**, far exceeding piezoelectric ceramics ($\sim 0.05\text{ MJ/m}^3$) and electromagnetic solenoids ($\sim 0.1\text{ MJ/m}^3$), though actuation frequency is limited by convective cooling time *(Lagoudas, pp. 42–46)*.

> [!example] Worked Example 1. Clausius-Clapeyron stress shift in a superelastic NiTi stent
> A superelastic NiTi biomedical wire ($A_f = 15\ ^\circ\text{C}$, $T_0 = 285\text{ K}$, $\rho = 6450\text{ kg/m}^3$, $\varepsilon_{\text{tr}} = 0.065$) has a stress-influence coefficient $C_M = 6.5\text{ MPa/K}$. At room temperature ($T_1 = 22\ ^\circ\text{C}$), the forward transformation plateau begins at $\sigma_1 = 360\text{ MPa}$. Calculate (a) the plateau stress at human body temperature ($T_2 = 37\ ^\circ\text{C}$) and (b) the corresponding specific latent heat $|\Delta H_{\text{mass}}|$. *(Adapted from Lagoudas, ch. 1)*
>
> **Basis:** Linear Clausius-Clapeyron slope valid for $A_f < T < M_d$; $1\text{ MPa} = 1\text{ MJ/m}^3$.
>
> **Step 1. Temperature shift**
> $$\Delta T = T_2 - T_1 = 37\ ^\circ\text{C} - 22\ ^\circ\text{C} = 15.0\text{ K}$$
>
> **Step 2. Critical transformation stress at $37\ ^\circ\text{C}$**
> $$\sigma_2 = \sigma_1 + C_M \Delta T$$
> $$\sigma_2 = 360\text{ MPa} + (6.5\text{ MPa/K})(15.0\text{ K}) = 360 + 97.5 = 457.5\text{ MPa}$$
>
> **Step 3. Volumetric and specific transformation enthalpy**
> $$|\Delta H_{\text{vol}}| = C_M T_0 \varepsilon_{\text{tr}} = (6.5\text{ MJ/(m}^3\cdot\text{K)})(285\text{ K})(0.065) = 120.41\text{ MJ/m}^3$$
> $$|\Delta H_{\text{mass}}| = \frac{|\Delta H_{\text{vol}}|}{\rho} = \frac{120.41 \times 10^6\text{ J/m}^3}{6450\text{ kg/m}^3} = 18{,}668\text{ J/kg} = 18.67\text{ kJ/kg}$$
>
> > [!success] Answer
> > (a) $\sigma_2 = 457.5\text{ MPa}$ at $37\ ^\circ\text{C}$ (a $27\%$ rise over room temperature); (b) $|\Delta H_{\text{mass}}| = 18.7\text{ kJ/kg}$ (within the typical $15\text{–}25\text{ kJ/kg}$ DSC range for NiTi).

> [!example] Worked Example 2. Sizing a NiTi wire actuator
> A NiTi actuator wire has diameter $d = 0.50\text{ mm}$ and initial length $L_0 = 200\text{ mm}$. To achieve long cyclic life, design strain is limited to $\varepsilon_{\text{rec}} = 4.0\%$ against a constant bias load corresponding to $\sigma_{\text{rec}} = 180\text{ MPa}$. Find (a) cross-sectional area $A$, (b) actuation force $F$, (c) stroke $\Delta L$, and (d) mechanical work output $W$ and work density $u_w$.
>
> **Basis:** Uniaxial tension, uniform wire cross-section, $1\text{ MPa} = 1\text{ N/mm}^2$.
>
> **Step 1. Cross-sectional area and actuation force**
> $$A = \frac{\pi d^2}{4} = \frac{\pi (0.50\text{ mm})^2}{4} = 0.1963\text{ mm}^2$$
> $$F = \sigma_{\text{rec}} A = (180\text{ N/mm}^2)(0.1963\text{ mm}^2) = 35.34\text{ N}$$
>
> **Step 2. Stroke**
> $$\Delta L = \varepsilon_{\text{rec}} L_0 = (0.04)(200\text{ mm}) = 8.00\text{ mm}$$
>
> **Step 3. Work output and volumetric work density**
> $$W = F \Delta L = (35.34\text{ N})(0.00800\text{ m}) = 0.2827\text{ J}$$
> $$u_w = \sigma_{\text{rec}} \varepsilon_{\text{rec}} = (180\text{ MJ/m}^3)(0.04) = 7.20\text{ MJ/m}^3$$
>
> > [!success] Answer
> > $A = 0.196\text{ mm}^2$, $F = 35.3\text{ N}$, $\Delta L = 8.00\text{ mm}$, $W = 0.283\text{ J}$, and $u_w = 7.20\text{ MJ/m}^3$.

### 2.5 Commercial SMA families

| Alloy family | Recoverable strain | Max operating $T$ | Hysteresis $\Delta T_h$ | Key trade-offs and uses |
|---|---|---|---|---|
| **NiTi (Nitinol)** | $6\text{–}8\%$ | $\sim 100\ ^\circ\text{C}$ | $20\text{–}40\ ^\circ\text{C}$ | Best fatigue life, ductility, and corrosion resistance ($\text{TiO}_2$ film); medical stents (ASTM F2063), orthodontic archwires, micro-actuators |
| **Cu-Zn-Al / Cu-Al-Ni** | $4\text{–}5\%$ | $100\text{–}200\ ^\circ\text{C}$ | $10\text{–}25\ ^\circ\text{C}$ | Much lower cost than NiTi, higher thermal conductivity; brittle in coarse-grained polycrystalline form and prone to martensite stabilization |
| **Fe-Mn-Si** | $2\text{–}4\%$ | $200\text{–}300\ ^\circ\text{C}$ | $> 100\ ^\circ\text{C}$ | Low cost, good weldability; poor superelasticity, mainly one-shot pipe couplings and civil prestressing bars |
| **High-temp SMAs (NiTiHf, NiTiPd)** | $3\text{–}4\%$ | $200\text{–}400\ ^\circ\text{C}$ | $30\text{–}60\ ^\circ\text{C}$ | Expensive; aerospace variable-geometry chevrons and high-temperature seals |

*(Otsuka & Wayman, pp. 117–148; Lagoudas, pp. 34–40)*

---

## 3. Superalloys: phase chemistry and high-temperature strengthening

Section 3.4 of [[Engineering Materials and Corrosion]] introduced **Monel**, **Inconel**, **Nimonic**, and **Hastelloy** as corrosion- and heat-resistant nickel alloys. A **superalloy** is a specialized Group VIIIA-base alloy (nickel, cobalt, or iron-nickel) engineered to carry high mechanical stress at elevated homologous temperatures ($T_H = 0.65\text{–}0.85$) while resisting creep, fatigue, and surface oxidation *(Reed, pp. 1–12; Donachie & Donachie, pp. 1–14)*.

### 3.1 Three superalloy classes

| Class | Base matrix | Primary strengthening mechanism | Typical max $T$ | Representative alloys and parts |
|---|---|---|---|---|
| **Fe-Ni-base** | FCC Fe-Ni ($\gamma$) | $\gamma''$ ($\text{Ni}_3\text{Nb}$) or $\gamma'$ ($\text{Ni}_3(\text{Al,Ti})$) + solid solution | $\sim 650\ ^\circ\text{C}$ | **Inconel 718**, **A-286**, **Incoloy 901**; turbine disks, shafts, compressor casings, rocket turbopumps |
| **Ni-base** | FCC Ni ($\gamma$) | Coherent $\gamma'$ ($\text{Ni}_3(\text{Al,Ti})$) up to $65\text{–}70\text{ vol.}\%$ + refractory solid solution (W, Mo, Re) | $1050\text{–}1120\ ^\circ\text{C}$ | **Waspaloy**, **Rene 80**, **Inconel 738**, **CMSX-4**, **Rene N5**; high-pressure turbine (HPT) blades and disks |
| **Co-base** | FCC Co ($\gamma$) | Solid-solution hardening (W, Cr, Mo) + carbide networks ($MC, M_{23}C_6$) | $950\text{–}1000\ ^\circ\text{C}$ | **Haynes 188**, **Mar-M 509**, **Stellite**; static nozzle guide vanes, combustor liners (superior hot-corrosion and thermal-fatigue resistance, easily welded) |

*(Donachie & Donachie, pp. 12–28; Reed, pp. 14–26)*

> [!tip] Quick fact
> - **Inconel 718** accounts for over half of all wrought superalloy tonnage produced worldwide because its sluggish $\gamma''$ ($\text{Ni}_3\text{Nb}$) precipitation resists strain-age cracking during welding. However, $\gamma''$ transforms to brittle orthorhombic $\delta$-phase ($\text{Ni}_3\text{Nb}$) above **$650\ ^\circ\text{C}$**, which sets its upper service limit.
> - **Co-base superalloys** lack a stable high-volume $\gamma'$ phase, so their yield strength below $900\ ^\circ\text{C}$ is lower than Ni-base grades, yet they resist sulfidation hot corrosion better and excel in stationary turbine vanes.

### 3.2 Microstructure of nickel-base superalloys

Why is nickel the base metal for the highest-temperature rotating blades? Nickel remains **FCC** from room temperature to its melting point ($1455\ ^\circ\text{C}$) with no allotropic phase transformation to trigger thermal volume changes, has low diffusivity for heavy refractory solutes, and dissolves high levels of Cr, Co, Al, Ti, Mo, W, Ta, and Re *(Reed, pp. 33–54)*.

Four microstructural constituents control properties in a Ni-base superalloy:

1. **Gamma matrix ($\gamma$):** Continuous disordered FCC nickel solid solution strengthened by heavy slow-diffusing atoms (**W, Mo, Re, Ru, Cr, Co**) that impede dislocation climb and lower stacking-fault energy.
2. **Gamma-prime precipitates ($\gamma'$, $\text{Ni}_3(\text{Al, Ti, Ta})$):** Coherent, ordered cubic **$\text{L1}_2$** intermetallic (Al/Ti atoms on unit-cell corners, Ni atoms on face centers). Modern single-crystal alloys contain **$60\text{–}70\text{ vol.}\%$** cuboidal $\gamma'$ separated by narrow ($30\text{–}60\text{ nm}$) $\gamma$ channels.
3. **Gamma-double-prime ($\gamma''$, $\text{Ni}_3\text{Nb}$):** Coherent body-centered tetragonal (**$\text{D0}_{22}$**) disk-shaped precipitates in Nb-bearing Fe-Ni alloys like Inconel 718; produces high coherency strain strengthening below $650\ ^\circ\text{C}$.
4. **Carbides and borides ($MC, M_{23}C_6, M_6C$):** In polycrystalline alloys, discrete blocky $M_{23}C_6$ carbides ($\text{Cr}_{23}\text{C}_6$) pin grain boundaries against sliding. Continuous grain-boundary carbide films, however, embrittle the alloy.
5. **Topologically Close-Packed (TCP) phases ($\sigma, \mu, P$, Laves):** Hard, brittle plate-like intermetallics that precipitate during long high-temperature exposure if Cr, Mo, W, or Re exceed solubility limits. TCP phases deplete the surrounding matrix of strengthening solutes and act as crack initiation sites *(Reed, pp. 50–58)*.

> [!info] Antiphase boundary (APB) and Kear-Wilsdorf lock
> When a single matrix dislocation ($\frac{a}{2}\langle 110\rangle$) enters an ordered $\text{L1}_2$ $\gamma'$ precipitate, it shifts Ni atoms onto Al sites and creates a high-energy **antiphase boundary (APB)**. To restore chemical order, dislocations must travel in pairs (**superdislocations**).
>
> As temperature rises toward $750\text{–}800\ ^\circ\text{C}$, thermal activation lets screw segments of these superdislocations cross-slip from close-packed $\{111\}$ slip planes onto $\{001\}$ cube planes where APB energy is lower; the locked segments are **Kear-Wilsdorf locks**. This causes the yield strength of $\gamma'$ to **increase** with temperature up to $\sim 750\ ^\circ\text{C}$ before cube slip activates and strength drops.
>
> *(Reed, pp. 74–88)*

### 3.3 Lattice misfit and directional coarsening (rafting)

The coherency strain between the $\gamma$ matrix and $\gamma'$ precipitates is quantified by the unconstrained **lattice misfit** $\delta$ *(Reed, p. 42)*:

$$\delta = \frac{2(a_{\gamma'} - a_\gamma)}{a_{\gamma'} + a_\gamma}$$

where $a_{\gamma'}$ and $a_\gamma$ are the lattice parameters of the $\gamma'$ and $\gamma$ phases at the temperature of interest.

- When $|\delta|$ is very small ($< 0.2\%$), $\gamma'$ particles remain **spherical** to minimize interfacial area.
- At moderate misfit ($|\delta| \approx 0.2\text{–}0.6\%$), elastic strain energy aligns $\gamma'$ into regular **cuboids** along the elastically soft $\langle 001 \rangle$ directions.
- Most modern single-crystal alloys (such as **CMSX-4**) are designed with a small **negative misfit** ($\delta \approx -0.1\%$ to $-0.4\%$ at $950\text{–}1050\ ^\circ\text{C}$). Under uniaxial **tensile creep** along $[001]$, negative misfit drives directional coarsening (**N-type rafting**), merging $\gamma'$ cuboids into continuous flat plates perpendicular to the tensile axis that force climbing dislocations to cut across them rather than bypass through vertical channels *(Reed, pp. 96–104)*.

![[smasc-03-superalloy-microstructure-yield.webp|480]]
*Anomalous yield-strength retention of $\text{Ni}_3\text{Al}$ and CMSX-4 compared with Ti-6Al-4V and 316L stainless steel (left), alongside the coherent cuboidal $\gamma/\gamma'$ microstructure (right) (data from Reed, pp. 75–85; Donachie & Donachie, p. 22).*

> [!example] Worked Example 3. Lattice misfit and rafting behavior in a Ni-base superalloy
> High-temperature X-ray diffraction of a single-crystal Ni-base superalloy at $950\ ^\circ\text{C}$ measures lattice parameters $a_\gamma = 0.3602\text{ nm}$ for the matrix and $a_{\gamma'} = 0.3591\text{ nm}$ for the $\gamma'$ precipitates. Compute the lattice misfit $\delta$ (in percent) and predict the precipitate morphology and rafting orientation under $[001]$ tensile creep.
>
> **Basis:** Unconstrained lattice misfit definition from Reed (p. 42).
>
> **Step 1. Compute lattice misfit $\delta$**
> $$\delta = \frac{2(a_{\gamma'} - a_\gamma)}{a_{\gamma'} + a_\gamma}$$
> $$\delta = \frac{2(0.3591\text{ nm} - 0.3602\text{ nm})}{0.3591\text{ nm} + 0.3602\text{ nm}} = \frac{-0.0022}{0.7193} = -0.003059$$
>
> **Step 2. Express in percent and interpret**
> $$\delta = -0.306\%$$
> Because $|\delta| \approx 0.31\%$ sits inside the $0.2\text{–}0.6\%$ cuboidal window and $\delta < 0$, the precipitates form coherent cuboids aligned with $\langle 001 \rangle$ and undergo **N-type rafting** (plates normal to the tensile stress axis) during high-temperature tensile creep.
>
> > [!success] Answer
> > $\delta = -0.306\%$; cuboidal $\gamma'$ morphology with N-type rafting perpendicular to tensile load.

---

## 4. Superalloy processing, creep life, and environmental attack

High-temperature strength inside each grain is wasted if the blade rips apart along grain boundaries. At $T_H > 0.5$, grain boundaries act as fast vacancy diffusion paths (**Coble creep**) and slide past each other so cavities nucleate perpendicular to the centrifugal stress axis.

### 4.1 Casting evolution: equiaxed, directionally solidified, and single-crystal

Turbine-blade metallurgy progressed through three investment-casting generations *(Reed, pp. 121–150; Donachie & Donachie, pp. 38–52)*:

1. **Equiaxed (EQ) polycrystalline casting:** Random 3D grain orientation. Transverse grain boundaries (normal to blade centrifugal load) open first under creep.
2. **Directionally Solidified (DS) columnar casting:** Molten metal solidifies upward off a water-cooled copper chill plate inside a withdrawal furnace, aligning columnar grains parallel to the blade axis along the low-modulus $\langle 001 \rangle$ direction. Removing transverse grain boundaries doubles creep-rupture life and improves thermal-fatigue resistance because lower Young's modulus along $\langle 001 \rangle$ ($E_{\langle 001 \rangle} \approx 125\text{ GPa}$ vs. $E_{\langle 111 \rangle} \approx 300\text{ GPa}$) cuts thermal stress $\sigma_{\text{th}} = E \alpha \Delta T$.
3. **Single-Crystal (SX) casting:** A helical **pigtail grain selector** (or seed crystal) above the chill plate allows only one $\langle 001 \rangle$-oriented grain to grow into the blade mold. With **zero grain boundaries**, alloy designers can strip out grain-boundary strengtheners (**B, C, Zr, Hf**) that otherwise depress the **incipient melting temperature**. Removing those melting-point depressants raises the solution heat-treatment window by $50\text{–}80\ ^\circ\text{C}$, which enables full $\gamma'$ solutioning and higher operating temperatures.

| Generation | Representative alloy | Key alloying addition | Approx. temperature capability gain |
|---|---|---|---|
| **1st-gen SX** | Rene N4, PWA 1480, SRR99 | No Re; B/C/Zr removed | Baseline SX ($\sim +30\ ^\circ\text{C}$ over DS) |
| **2nd-gen SX** | **CMSX-4**, Rene N5, PWA 1484 | $\sim 3\text{ wt.}\%$ **Re** (slows diffusion/coarsening) | $+30\ ^\circ\text{C}$ over 1st-gen SX |
| **3rd-gen SX** | CMSX-10, Rene N6 | $\sim 6\text{ wt.}\%$ **Re** | $+30\ ^\circ\text{C}$ over 2nd-gen SX (higher TCP risk) |
| **4th-gen SX** | MC-NG, EPM-102 | **Ru** ($2\text{–}3\text{ wt.}\%$) + Re | Suppresses TCP precipitation |

*(Reed, pp. 21–24, 128–138)*

### 4.2 Creep-rupture life and the Larson-Miller parameter

As developed in [[Mechanical Properties, Dislocations and Strengthening]], time-temperature equivalence for creep rupture follows the **Larson-Miller Parameter ($P_{LM}$)**:

$$P_{LM} = T (C + \log_{10} t_r)$$

where $T$ is absolute temperature ($\text{K}$ or ${}^\circ\text{R}$), $t_r$ is rupture time in hours, and $C$ is a material constant (conventionally **$C = 20$** for Ni-base superalloys when $t_r$ is in hours) *(Callister, ch. 8; Reed, p. 17)*. Because $t_r$ sits inside a base-10 logarithm, small increases in metal temperature produce exponential drops in blade life.

![[smasc-04-casting-creep-larson-miller.webp|480]]
*Creep strain-time curves comparing equiaxed, directionally solidified, and single-crystal blades (left) and Larson-Miller rupture-stress master curves (right) (adapted from Reed, pp. 17–20).*

> [!example] Worked Example 4. Larson-Miller creep life penalty from a $25\ ^\circ\text{C}$ overheat
> A single-crystal Ni-base superalloy turbine blade carries a centrifugal stress of $200\text{ MPa}$. From its Larson-Miller master curve ($C = 20$, $T$ in K, $t_r$ in hours), $200\text{ MPa}$ corresponds to $P_{LM} = 28.5 \times 10^3\text{ K}$. Calculate the rupture life at (a) normal design metal temperature $T_1 = 975\ ^\circ\text{C}$ and (b) an overheated condition $T_2 = 1000\ ^\circ\text{C}$, and determine the life reduction factor.
>
> **Basis:** $P_{LM} = T(20 + \log_{10} t_r)$ with $T(\text{K}) = T(^\circ\text{C}) + 273.15$.
>
> **Step 1. Convert temperatures to kelvin**
> $$T_1 = 975 + 273.15 = 1248.15\text{ K}$$
> $$T_2 = 1000 + 273.15 = 1273.15\text{ K}$$
>
> **Step 2. Rupture life at $975\ ^\circ\text{C}$**
> $$\log_{10} t_{r1} = \frac{P_{LM}}{T_1} - 20 = \frac{28{,}500\text{ K}}{1248.15\text{ K}} - 20 = 22.8338 - 20 = 2.8338$$
> $$t_{r1} = 10^{2.8338} = 682.0\text{ h}$$
>
> **Step 3. Rupture life at $1000\ ^\circ\text{C}$ and reduction factor**
> $$\log_{10} t_{r2} = \frac{P_{LM}}{T_2} - 20 = \frac{28{,}500\text{ K}}{1273.15\text{ K}} - 20 = 22.3854 - 20 = 2.3854$$
> $$t_{r2} = 10^{2.3854} = 242.9\text{ h}$$
> $$\text{Reduction factor} = \frac{t_{r1}}{t_{r2}} = \frac{682.0\text{ h}}{242.9\text{ h}} = 2.81\times$$
>
> > [!success] Answer
> > $t_{r1} = 682\text{ h}$ at $975\ ^\circ\text{C}$ versus $t_{r2} = 243\text{ h}$ at $1000\ ^\circ\text{C}$; a $25\ ^\circ\text{C}$ overheat cuts creep-rupture life by a factor of **$2.81$** (nearly two-thirds of blade life lost).

### 4.3 High-temperature oxidation and hot corrosion

Recall from [[Engineering Materials and Corrosion]] that a protective oxide scale requires a **Pilling-Bedworth ratio** between $1$ and $2$ and low ionic diffusivity. Superalloys rely on two slow-growing scales *(Reed, pp. 217–234)*:

- **Chromia formers ($\text{Cr}_2\text{O}_3$, $\text{Cr} > 15\text{–}20\text{ wt.}\%$):** Protective up to $\sim 900\text{–}950\ ^\circ\text{C}$. Above $950\text{–}1000\ ^\circ\text{C}$ in high-velocity oxygen-rich gas, $\text{Cr}_2\text{O}_3$ oxidizes further into volatile gaseous $\text{CrO}_3$ and strips the scale away.
- **Alumina formers ($\alpha\text{-Al}_2\text{O}_3$, $\text{Al} \approx 5\text{–}6\text{ wt.}\%$):** Remain dense, adherent, and non-volatile above $1000\text{–}1150\ ^\circ\text{C}$. Single-crystal blade alloys and bond coats are engineered as alumina formers.

In marine or industrial gas turbines burning sulfur-bearing fuel in salt-laden air, molten sodium sulfate ($\text{Na}_2\text{SO}_4$, $T_m = 884\ ^\circ\text{C}$) deposits on blades and dissolves the protective oxide (**hot corrosion**):

- **Type I (High-Temperature Hot Corrosion, $800\text{–}950\ ^\circ\text{C}$):** Molten $\text{Na}_2\text{SO}_4$ fluxes the oxide scale, followed by internal sulfidation ($\text{CrS}, \text{Ni}_3\text{S}_2$ eutectic). Higher **Cr** content resists Type I attack.
- **Type II (Low-Temperature Hot Corrosion, $650\text{–}750\ ^\circ\text{C}$):** $\text{SO}_3$ gas reacts with $\text{Na}_2\text{SO}_4$ and base metal oxides to form low-melting $\text{Na}_2\text{SO}_4\text{-CoSO}_4$ or $\text{Na}_2\text{SO}_4\text{-NiSO}_4$ eutectics that drive deep pitting.

> [!tip] Quick fact
> - **Why every $15\text{–}25\ ^\circ\text{C}$ matters:** A $20\text{–}25\ ^\circ\text{C}$ increase in superalloy metal temperature roughly **halves to thirds** creep-rupture life.
> - **$\text{Cr}_2\text{O}_3$ vs. $\alpha\text{-Al}_2\text{O}_3$:** Chromia volatilizes as $\text{CrO}_3$ above $\sim 950\ ^\circ\text{C}$; alumina stays stable above $1100\ ^\circ\text{C}$.

---

## 5. Nanostructured coatings: nanoscale strengthening and deposition physics

When a cutting insert shears hardened steel at $300\text{ m/min}$ or a turbine blade faces $1400\ ^\circ\text{C}$ combustion gas, bulk metallurgy alone cannot supply both core toughness and extreme surface hardness or thermal insulation. **Nanostructured coatings** (thicknesses from $50\text{ nm}$ to $300\ \mu\text{m}$, with internal grain sizes or layer periods below $100\text{ nm}$) decouple surface chemistry and mechanics from the bulk substrate *(Ohring, pp. 711–740)*.

### 5.1 Hall-Petch breakdown and inverse Hall-Petch softening

In conventional polycrystals ([[Mechanical Properties, Dislocations and Strengthening]]), shrinking grain diameter $d$ raises yield strength $\sigma_y$ (and hardness $H \approx 3\sigma_y$) by piling up dislocations at grain boundaries according to the **Hall-Petch relation**:

$$\sigma_y = \sigma_0 + k_y d^{-1/2}, \qquad H = H_0 + k_H d^{-1/2}$$

where $\sigma_0$ ($H_0$) is the lattice friction stress (hardness) and $k_y$ ($k_H$) is the locking parameter.

However, a dislocation pile-up requires room inside a grain to operate a Frank-Read source. Once grain diameter drops below a **critical grain size** $d_c \approx 10\text{–}15\text{ nm}$, grains become too small to support dislocation pile-ups, and the volume fraction of disordered grain-boundary atoms exceeds $20\text{–}30\%$. Deformation shifts from intragranular dislocation glide to **grain-boundary sliding** and Coble-like diffusion, so hardness and strength **decrease** with further grain refinement (**inverse Hall-Petch effect**) *(Veprek et al., pp. 2–8)*.

### 5.2 Superhard nanocomposites and multilayer superlattices

How do modern tool coatings surpass the $40\text{ GPa}$ **superhard** threshold (approaching cubic boron nitride, $\sim 45\text{–}50\text{ GPa}$) if pure nanocrystalline films soften below $12\text{ nm}$? Two nanoscale architectures defeat the inverse Hall-Petch limit *(Veprek et al., pp. 8–20)*:

1. **Nanocomposite coatings (`nc-TiN / a-Si3N4`, `nc-TiAlN / a-Si3N4`):** Spinodal phase segregation during deposition embeds $3\text{–}8\text{ nm}$ equiaxed crystalline transition-metal nitride grains (`nc-TiN`) inside a **$1\text{–}2$ monolayer ($0.3\text{–}0.5\text{ nm}$) amorphous covalent tissue** (`a-Si3N4`). Because the grains are $< 10\text{ nm}$, no dislocations can nucleate inside them; because the thin $\text{Si}_3\text{N}_4$ tissue forms strong directional $\text{Si-N}$ bonds across grain interfaces, grain-boundary sliding is blocked. Hardness reaches **$40\text{–}50\text{ GPa}$** ($4000\text{–}5000\text{ HV}$) and remains stable up to $1000\text{–}1100\ ^\circ\text{C}$.
2. **Nanoscale multilayers / superlattices (`TiN/NbN`, `TiN/AlN`, `CrN/AlN`):** Alternating nanolayers with modulation period $\Lambda = 5\text{–}15\text{ nm}$ and differing shear moduli ($G_1 \ne G_2$). By the **Koehler modulus-mismatch mechanism**, a dislocation moving from the lower-modulus layer into the higher-modulus layer experiences a strong repulsive image force at every interface, raising hardness to $35\text{–}45\text{ GPa}$ while deflecting cracks along interfaces to improve toughness.

![[smasc-05-hall-petch-nanocomposite.webp|480]]
*Hardness versus $d^{-1/2}$ illustrating Hall-Petch strengthening, inverse Hall-Petch softening below $d_c \approx 12\text{ nm}$, and the Veprek nanocomposite breakout above $40\text{ GPa}$ (left), with the `nc-TiN / a-Si3N4` structure schematic (right) (adapted from Veprek et al., pp. 4–12).*

> [!example] Worked Example 5. Hall-Petch scaling and breakdown check in a nanocrystalline Ni coating
> An electrodeposited nickel protective coating has Hall-Petch parameters $\sigma_0 = 80\text{ MPa}$ and $k_y = 0.16\text{ MPa}\cdot\text{m}^{1/2}$, with a critical inverse Hall-Petch threshold $d_c \approx 12\text{ nm}$. Calculate the predicted yield strength for (a) a conventional coarse grain size $d_1 = 25\ \mu\text{m}$, (b) a nanocrystalline grain size $d_2 = 25\text{ nm}$, and (c) evaluate whether the Hall-Petch equation remains valid at $d_3 = 5\text{ nm}$.
>
> **Basis:** $\sigma_y = \sigma_0 + k_y d^{-1/2}$ valid only for $d > d_c$.
>
> **Step 1. Coarse-grained coating ($d_1 = 25 \times 10^{-6}\text{ m}$)**
> $$\sigma_{y1} = 80\text{ MPa} + \frac{0.16\text{ MPa}\cdot\text{m}^{1/2}}{\sqrt{25 \times 10^{-6}\text{ m}}} = 80 + \frac{0.16}{0.005} = 80 + 32.0 = 112.0\text{ MPa}$$
>
> **Step 2. Nanocrystalline coating ($d_2 = 25 \times 10^{-9}\text{ m}$)**
> $$\sigma_{y2} = 80\text{ MPa} + \frac{0.16\text{ MPa}\cdot\text{m}^{1/2}}{\sqrt{25 \times 10^{-9}\text{ m}}} = 80 + \frac{0.16}{1.5811 \times 10^{-4}} = 80 + 1011.9 = 1091.9\text{ MPa}$$
> $$\text{Strengthening ratio} = \frac{1091.9}{112.0} = 9.75\times$$
>
> **Step 3. Validity check at $d_3 = 5\text{ nm}$**
> Extrapolating blindly would give $\sigma_{y3} = 80 + 0.16 / \sqrt{5 \times 10^{-9}} = 2343\text{ MPa}$, which is **physically invalid** because $d_3 = 5\text{ nm} < d_c \approx 12\text{ nm}$. At $5\text{ nm}$, grain-boundary sliding dominates and actual strength falls below the peak value near $12\text{–}15\text{ nm}$.
>
> > [!success] Answer
> > (a) $\sigma_{y1} = 112\text{ MPa}$; (b) $\sigma_{y2} = 1092\text{ MPa}$ ($9.75\times$ increase); (c) invalid at $5\text{ nm}$ because $d_3 < d_c$ enters the inverse Hall-Petch softening regime.

### 5.3 Vapor deposition routes and tribological coatings

Choosing a coating process depends on substrate tempering temperature, part geometry (line-of-sight vs. internal holes), and target thickness *(Ohring, pp. 100–275)*:

| Process | Mechanism | Typical substrate $T$ | Conformality & stress | Primary uses |
|---|---|---|---|---|
| **PVD (Magnetron sputtering, Cathodic arc)** | Physical vaporization/ion bombardment in vacuum | $150\text{–}500\ ^\circ\text{C}$ (safe for tempered tool steels) | Line-of-sight; high compressive residual stress ($1\text{–}4\text{ GPa}$) | TiN, **TiAlN**, CrN, `nc-TiN/a-Si3N4`, **DLC** on drills, mills, gears, piston pins |
| **EB-PVD (Electron-Beam PVD)** | High-power electron beam evaporates ceramic ingot | $850\text{–}1050\ ^\circ\text{C}$ | Line-of-sight; feathery **columnar** grains | **7YSZ TBCs** on rotating jet-engine turbine blades |
| **Thermal CVD** | Gas-phase chemical reaction on hot surface | $800\text{–}1050\ ^\circ\text{C}$ (softens HSS unless re-hardened) | Excellent non-line-of-sight throwing power; tensile thermal stress on cooling | Thick $\text{TiC}/\text{TiCN}/\text{Al}_2\text{O}_3$ on cemented carbide turning inserts |
| **PECVD** | Plasma activates precursors at lower $T$ | $150\text{–}400\ ^\circ\text{C}$ | Good conformality | **DLC** (a-C:H), $\text{Si}_3\text{N}_4$, wear/barrier films |
| **ALD (Atomic Layer Deposition)** | Self-limiting sequential gas half-reactions | $100\text{–}350\ ^\circ\text{C}$ | Pin-hole-free atomic conformality ($\sim 0.1\text{ nm/cycle}$); slow | Conformal corrosion/diffusion barriers ($\text{Al}_2\text{O}_3, \text{TiO}_2$) in MEMS and optics |

Two tribological coatings dominate modern mechanical components:
- **TiAlN ($\text{Ti}_{1-x}\text{Al}_x\text{N}$):** Replaces classic gold-colored TiN ($H \approx 22\text{ GPa}$, oxidizes above $500\ ^\circ\text{C}$) in high-speed dry machining. Above $700\ ^\circ\text{C}$, aluminum diffuses outward to form a self-healing **$\text{Al}_2\text{O}_3$** surface layer while spinodal decomposition inside the film raises hardness above $30\text{–}35\text{ GPa}$.
- **Diamond-Like Carbon (DLC):** Amorphous carbon network mixing diamond-like **$sp^3$** bonds (hardness) and graphite-like **$sp^2$** bonds (solid lubrication). Dry sliding friction coefficients drop to **$\mu \approx 0.05\text{–}0.15$** on steel, cutting parasitic losses in automotive valvetrains, piston rings, and fuel injectors, though graphitization limits continuous use below $300\text{–}350\ ^\circ\text{C}$.

> [!tip] Quick fact
> - **PVD vs. Thermal CVD on HSS tools:** High-speed steel (HSS) tempers around $550\ ^\circ\text{C}$, so HSS drills and end mills use **PVD** ($< 500\ ^\circ\text{C}$). Thermal CVD ($900\text{–}1000\ ^\circ\text{C}$) is reserved for cemented carbide inserts ([[Polymers, Ceramics, Glasses, Refractories, and Composite Materials]]) that keep their hardness at high temperature.

---

## 6. Thermal barrier coatings (TBCs) and thin-film mechanics

Modern gas turbines burn fuel at turbine inlet temperatures ($1400\text{–}1600\ ^\circ\text{C}$) well above the incipient melting point of single-crystal Ni superalloys ($\sim 1320\text{–}1350\ ^\circ\text{C}$). Internal air-cooling channels remove heat from the blade core, while a **Thermal Barrier Coating (TBC)** creates a steep temperature drop of **$100\text{–}300\ ^\circ\text{C}$** across a ceramic layer only $150\text{–}300\ \mu\text{m}$ thick *(Padture et al., pp. 280–284)*.

### 6.1 Four-layer TBC architecture

A TBC is a four-layer engineered system in which each layer handles a distinct thermal, chemical, or mechanical role *(Padture et al., pp. 280–282)*:

1. **Superalloy substrate:** Internally cooled SX or DS Ni-base blade carrying structural centrifugal load.
2. **Metallic bond coat ($75\text{–}150\ \mu\text{m}$):** Either **MCrAlY** ($\text{M} = \text{Ni}$ and/or $\text{Co}$, $\text{Cr}$ for hot corrosion, $\text{Al}$ reservoir, $\text{Y}$ to anchor the oxide scale) or **platinum-modified aluminide** ($\text{(Ni,Pt)Al}$). It matches thermal expansion between metal and ceramic and supplies aluminum to grow the oxide barrier.
3. **Thermally Grown Oxide (TGO, $1\text{–}6\ \mu\text{m}$):** A dense, slow-growing **$\alpha\text{-Al}_2\text{O}_3$** layer that forms naturally in service between the bond coat and top coat because 7YSZ is oxygen-transparent at high temperature. TGO thickness grows roughly parabolically with time ($h_{\text{TGO}}^2 = k_p t$); once $h_{\text{TGO}}$ exceeds $\sim 6\text{–}8\ \mu\text{m}$, cooling mismatch stresses ($3\text{–}5\text{ GPa}$ compression in the TGO) drive delamination and **spallation**.
4. **Ceramic top coat ($150\text{–}300\ \mu\text{m}$):** **7–8 wt.% yttria-stabilized zirconia (7YSZ)** in the non-transformable tetragonal-prime (**$t'$**) phase. Pure $\text{ZrO}_2$ suffers a destructive $4\%$ volume jump at $1170\ ^\circ\text{C}$ (tetragonal $\leftrightarrow$ monoclinic); adding $7\text{–}8\text{ wt.}\%\ \text{Y}_2\text{O}_3$ suppresses that phase change, introduces oxygen vacancies that scatter phonons, and gives 7YSZ a high melting point ($\sim 2700\ ^\circ\text{C}$), high thermal expansion ($\alpha \approx 10\text{–}11 \times 10^{-6}\text{ K}^{-1}$, close to Ni superalloys at $14\text{–}16 \times 10^{-6}\text{ K}^{-1}$), and very low thermal conductivity ($k_{\text{dense}} \approx 2.3\text{ W/(m}\cdot\text{K)}$, reduced by engineered porosity to **$0.8\text{–}1.7\text{ W/(m}\cdot\text{K)}$**) *(Padture et al., pp. 281–283)*.

### 6.2 EB-PVD versus APS top coats and thermal drop

Two deposition routes produce opposite microstructures in 7YSZ *(Padture et al., pp. 281–283)*:

- **Air Plasma Spray (APS):** Molten 7YSZ droplets flatten into horizontal **splats** with inter-splat pores parallel to the surface. Horizontal pores block heat flow strongly ($k \approx 0.8\text{–}1.1\text{ W/(m}\cdot\text{K)}$), and APS is economical, so it is standard on **combustor liners and stationary vanes**. Its horizontal microcracks limit cyclic strain tolerance on rotating parts.
- **Electron-Beam PVD (EB-PVD):** Vapor condenses into vertical **feathery columns** separated by nanoscale inter-columnar gaps perpendicular to the surface. Those vertical gaps open and close like expansion joints during thermal cycling, giving superior **strain tolerance** for **rotating HPT blades**, at the cost of slightly higher thermal conductivity ($k \approx 1.4\text{–}1.7\text{ W/(m}\cdot\text{K)}$) and higher capital cost.

At surface temperatures above $1200\ ^\circ\text{C}$, ingested sand, dust, or volcanic ash melts into **CMAS** (calcium-magnesium-alumino-silicate) glass that infiltrates inter-columnar gaps, stiffens the top coat upon cooling, and accelerates spallation.

For 1D steady-state conduction across a TBC of thickness $t_{\text{TBC}}$ and effective conductivity $k_{\text{TBC}}$ under surface heat flux $q''$:

$$\Delta T_{\text{TBC}} = \frac{q'' \, t_{\text{TBC}}}{k_{\text{TBC}}}$$

![[smasc-06-tbc-architecture-thermal-profile.webp|480]]
*Four-layer Thermal Barrier Coating (TBC) cross-section showing the temperature drop from the hot gas stream across the 7YSZ top coat, TGO, and MCrAlY bond coat into the internally cooled single-crystal superalloy (adapted from Padture et al., pp. 280–282).*

> [!example] Worked Example 6. Steady-state thermal drop across a 7YSZ thermal barrier coating
> A rotating gas-turbine blade carries an EB-PVD 7YSZ top coat of thickness $t_{\text{TBC}} = 250\ \mu\text{m}$ with effective thermal conductivity $k_{\text{EB}} = 1.5\text{ W/(m}\cdot\text{K)}$. Under full-power operation, the heat flux into the blade is $q'' = 1.1\text{ MW/m}^2$ and the outer ceramic surface temperature is $T_{\text{surf}} = 1220\ ^\circ\text{C}$. Calculate (a) the temperature drop $\Delta T_{\text{TBC}}$ and bond-coat interface temperature $T_{\text{bc}}$, and (b) the interface temperature if an APS 7YSZ coating of the same thickness ($k_{\text{APS}} = 1.0\text{ W/(m}\cdot\text{K)}$) were used instead.
>
> **Basis:** 1D steady-state Fourier conduction across the ceramic top coat; radiation through pores lumped into effective $k$.
>
> **Step 1. EB-PVD temperature drop and bond-coat temperature**
> $$\Delta T_{\text{EB}} = \frac{q'' \, t_{\text{TBC}}}{k_{\text{EB}}} = \frac{(1.1 \times 10^6\text{ W/m}^2)(250 \times 10^{-6}\text{ m})}{1.5\text{ W/(m}\cdot\text{K)}} = 183.3\text{ K} = 183.3\ ^\circ\text{C}$$
> $$T_{\text{bc,EB}} = T_{\text{surf}} - \Delta T_{\text{EB}} = 1220\ ^\circ\text{C} - 183.3\ ^\circ\text{C} = 1036.7\ ^\circ\text{C}$$
>
> **Step 2. APS comparison at identical thickness and heat flux**
> $$\Delta T_{\text{APS}} = \frac{(1.1 \times 10^6\text{ W/m}^2)(250 \times 10^{-6}\text{ m})}{1.0\text{ W/(m}\cdot\text{K)}} = 275.0\ ^\circ\text{C}$$
> $$T_{\text{bc,APS}} = 1220\ ^\circ\text{C} - 275.0\ ^\circ\text{C} = 945.0\ ^\circ\text{C}$$
>
> > [!success] Answer
> > (a) EB-PVD provides $\Delta T = 183.3\ ^\circ\text{C}$ ($T_{\text{bc}} = 1036.7\ ^\circ\text{C}$); (b) APS provides $\Delta T = 275.0\ ^\circ\text{C}$ ($T_{\text{bc}} = 945.0\ ^\circ\text{C}$), showing why APS insulates better on static parts while EB-PVD is chosen on rotating blades for columnar strain tolerance.

### 6.3 Thin-film characterization: nanoindentation and Stoney's equation

Standard Rockwell or Brinell indenters punch straight through a $3\ \mu\text{m}$ PVD coating into the steel underneath. Measuring true coating properties requires **depth-sensing nanoindentation** (Oliver-Pharr method) and wafer-curvature stress measurement *(Ohring, pp. 715–738)*:

1. **Nanoindentation and the 10% depth rule:** A calibrated diamond Berkovich pyramid pushes into the coating while recording load $P$ versus penetration depth $h$. Hardness $H = P_{\max} / A_c$ and **reduced elastic modulus** $E_r$ come from the initial unloading slope $S = dP/dh$:
   $$\frac{1}{E_r} = \frac{1 - \nu_f^2}{E_f} + \frac{1 - \nu_i^2}{E_i}$$
   where subscripts $f$ and $i$ denote film and indenter (for diamond, $E_i = 1141\text{ GPa}$, $\nu_i = 0.07$). To avoid substrate compliance distorting the reading, **penetration depth must stay below $10\%$ of coating thickness**:
   $$h_{\max} \le 0.10 \, t_f$$
2. **Tribological performance ratios ($H/E$ and $H^3/E^2$):** High hardness alone does not guarantee wear life if the coating cracks easily. **$H/E$** measures elastic strain to failure, and **$H^3/E^2$** scales with resistance to plastic deformation under point contact. Tough nanocomposite coatings target high $H/E > 0.08\text{–}0.10$ rather than maximum modulus alone.
3. **Residual film stress (Stoney's equation):** Energetic ion bombardment during PVD and thermal expansion mismatch during cooling lock residual biaxial stress $\sigma_f$ into the coating, bending a thin substrate of thickness $t_s$ ($t_f \ll t_s$) into a spherical radius of curvature $R$ *(Ohring, p. 720)*:
   $$\sigma_f = \frac{E_s \, t_s^2}{6(1 - \nu_s) \, t_f} \left(\frac{1}{R} - \frac{1}{R_0}\right)$$
   where $M_s = \frac{E_s}{1 - \nu_s}$ is the substrate biaxial modulus and $R_0$ is the initial curvature ($1/R_0 = 0$ for an initially flat wafer). Notice that **only the substrate's elastic constants** ($E_s, \nu_s$) appear in Stoney's equation, not the film's modulus. A convex coated surface indicates **compressive** film stress ($\sigma_f < 0$, desirable in moderate levels to close surface cracks, but excessive compression triggers buckle delamination); a concave coated surface indicates **tensile** film stress ($\sigma_f > 0$, which promotes through-thickness mud-cracking).

> [!example] Worked Example 7. Residual stress (Stoney's equation) and nanoindentation design check
> A PVD TiAlN coating of thickness $t_f = 3.0\ \mu\text{m}$ is deposited onto an initially flat $(100)$ silicon calibration wafer ($t_s = 500\ \mu\text{m}$, biaxial modulus $M_s = E_s/(1 - \nu_s) = 180.5\text{ GPa}$). After deposition, laser profilometry measures a convex bow on the coated side with radius of curvature $R = 12.5\text{ m}$. Nanoindentation reports $H = 32\text{ GPa}$ and $E = 380\text{ GPa}$. Determine (a) the residual stress $\sigma_f$ and its sign, (b) the maximum allowed nanoindentation depth $h_{\max}$ under the $10\%$ rule, and (c) the $H/E$ and $H^3/E^2$ wear ratios.
>
> **Basis:** Thin-film regime ($t_f/t_s = 0.006 \ll 1$), initially flat wafer ($1/R_0 = 0$), convex coated face implies compressive stress ($\sigma_f < 0$).
>
> **Step 1. Residual film stress via Stoney's equation**
> $$|\sigma_f| = \frac{M_s \, t_s^2}{6 \, t_f \, R}$$
> $$|\sigma_f| = \frac{(180.5 \times 10^9\text{ Pa})(500 \times 10^{-6}\text{ m})^2}{6(3.0 \times 10^{-6}\text{ m})(12.5\text{ m})} = \frac{45{,}125\text{ N/m}}{2.25 \times 10^{-4}\text{ m}^2} = 200.56 \times 10^6\text{ Pa} = 200.6\text{ MPa}$$
> Because the coated side bows convexly, $\sigma_f = -200.6\text{ MPa}$ (compressive).
>
> **Step 2. Maximum nanoindentation depth**
> $$h_{\max} = 0.10 \, t_f = 0.10 (3000\text{ nm}) = 300\text{ nm}$$
>
> **Step 3. Wear-resistance ratios**
> $$\frac{H}{E} = \frac{32\text{ GPa}}{380\text{ GPa}} = 0.0842$$
> $$\frac{H^3}{E^2} = \frac{(32\text{ GPa})^3}{(380\text{ GPa})^2} = \frac{32{,}768}{144{,}400} = 0.227\text{ GPa}$$
>
> > [!success] Answer
> > (a) $\sigma_f = -200.6\text{ MPa}$ (compressive); (b) $h_{\max} = 300\text{ nm}$; (c) $H/E = 0.0842$ and $H^3/E^2 = 0.227\text{ GPa}$.

---

## 7. Engineering selection and integration across extreme environments

Real mechanical systems rarely rely on one advanced material class in isolation. A modern aero-engine high-pressure turbine pairs a **single-crystal Ni-base superalloy** blade (core creep strength) with an **MCrAlY bond coat** (oxidation barrier) and an **EB-PVD 7YSZ nanostructured columnar TBC** (thermal insulation), while variable-geometry exhaust chevrons or thermal valves in cooler sections use **shape-memory alloy** actuators to eliminate hydraulic lines.

| Application | Primary challenge | Selected material system | Governing mechanism |
|---|---|---|---|
| **Self-expanding vascular stent** | $6\text{–}8\%$ crimping strain, corrosion in saline blood | Superelastic **NiTi** ($A_f < 37\ ^\circ\text{C}$, ASTM F2063) | Stress-induced martensite ($A_f < T < M_d$) + passive $\text{TiO}_2$ film |
| **Compact thermal valve / aerospace latch** | High work density without motors | **NiTi** or **NiTiCu** wire actuator ($T_{\text{act}} > A_f$) | One-way SME detwinning recovery ($5\text{–}10\text{ MJ/m}^3$) |
| **Turbine disk / shaft ($\le 650\ ^\circ\text{C}$)** | High yield strength, fatigue, weldability | Wrought **Inconel 718** (Fe-Ni superalloy) | Coherent $\gamma''$ ($\text{Ni}_3\text{Nb}$) precipitates |
| **HPT rotating blade ($1000\text{–}1450\ ^\circ\text{C}$ gas)** | Centrifugal creep, thermal fatigue, oxidation | **SX Ni-base (CMSX-4)** + MCrAlY + **EB-PVD 7YSZ TBC** | $\sim 70\%\ \gamma'$ + zero grain boundaries + columnar thermal drop |
| **Stationary nozzle guide vane** | Hot corrosion ($\text{Na}_2\text{SO}_4$), thermal shock, weld repair | **Co-base superalloy (Haynes 188 / Mar-M 509)** + **APS 7YSZ** | Carbide strengthening + high-Cr sulfidation resistance |
| **High-speed dry milling insert** | Abrasive wear and $800\ ^\circ\text{C}$ cutting edge | Cemented carbide + PVD **TiAlN** or **`nc-TiN/a-Si3N4`** | Self-healing $\text{Al}_2\text{O}_3$ or $> 40\text{ GPa}$ blocked GB sliding |
| **Automotive valvetrain / piston pin** | Boundary lubrication friction & scuffing ($< 300\ ^\circ\text{C}$) | Hardened steel + PECVD/PVD **DLC** | Mixed $sp^3/sp^2$ carbon ($\mu \approx 0.05\text{–}0.15$) |

![[smasc-07-advanced-materials-selection.webp|480]]
*Operating envelopes of SMAs, Fe-Ni/Co/Ni superalloys, DLC coatings, PVD superhard nanocomposites, and 7YSZ thermal barrier coatings mapped by service temperature and typical surface hardness.*

---

## 8. Self-checks

> [!question]- 1. Why does steel martensite shatter or soften when reheated instead of showing the shape-memory effect like NiTi?
> > [!success]- Answer
> > Ferrous martensite involves a large volume expansion and irreversible plastic slip (high dislocation density) during quenching, and reheating allows carbon diffusion to precipitate carbides (tempering). NiTi undergoes a diffusionless, **thermoelastic** transformation between ordered B2 austenite and twinned B19' martensite with coherent, mobile twin boundaries and negligible dislocation generation, so heating reverses every atomic shift back to the parent B2 lattice.

> [!question]- 2. A superelastic NiTi medical clip has $A_f = 18\ ^\circ\text{C}$ and $M_d = 75\ ^\circ\text{C}$. What happens if a technician tests it (a) in an ice bath at $0\ ^\circ\text{C}$ and (b) in boiling water at $100\ ^\circ\text{C}$?
> > [!success]- Answer
> > (a) At $0\ ^\circ\text{C}$ ($< A_f$, approaching or below $M_f$), the clip is no longer superelastic; bending detwins martensite and leaves a permanent-looking bend until warmed above $18\ ^\circ\text{C}$. (b) At $100\ ^\circ\text{C}$ ($> M_d$), stress cannot induce martensite before the austenite slip stress is exceeded, so loading causes irreversible plastic yielding.

> [!question]- 3. Why does the yield strength of $\gamma'$-strengthened Ni-base superalloys stay nearly flat or even rise up to $\sim 750\ ^\circ\text{C}$, whereas steels and Ti alloys lose strength continuously?
> > [!success]- Answer
> > Ordered $\text{L1}_2$ $\gamma'$ ($\text{Ni}_3\text{Al}$) exhibits **Kear-Wilsdorf cross-slip locking**: rising temperature thermally activates screw segments of paired superdislocations to cross-slip from $\{111\}$ slip planes onto $\{001\}$ cube planes where antiphase-boundary energy is lower, pinning them until temperatures above $\sim 750\text{–}800\ ^\circ\text{C}$ activate cube slip.

> [!question]- 4. Why are boron, carbon, and zirconium intentionally added to equiaxed cast Ni superalloys but removed from single-crystal (SX) alloys like CMSX-4?
> > [!success]- Answer
> > In polycrystalline castings, B, C, and Zr segregate to grain boundaries to form pinning carbides/borides and improve grain-boundary cohesion. Single-crystal blades have no grain boundaries to strengthen, and those elements act as melting-point depressants; removing them raises the incipient melting temperature by $50\text{–}80\ ^\circ\text{C}$ and permits higher solution heat-treatment and service temperatures.

> [!question]- 5. Why does a single-phase nanocrystalline TiN coating soften below $d \approx 12\text{ nm}$, whereas an `nc-TiN / a-Si3N4` nanocomposite exceeds $40\text{ GPa}$ at $d \approx 5\text{ nm}$?
> > [!success]- Answer
> > Below $d_c \approx 10\text{–}15\text{ nm}$, single-phase grains are too small for dislocation pile-ups and deform by grain-boundary sliding (**inverse Hall-Petch**). In `nc-TiN / a-Si3N4`, a $0.3\text{–}0.5\text{ nm}$ covalent amorphous $\text{Si}_3\text{N}_4$ tissue bonds strongly across the nanocrystallite interfaces, blocking grain-boundary sliding while the tiny TiN grains prevent intragranular dislocation nucleation.

> [!question]- 6. Why is 7YSZ chosen for turbine TBCs instead of pure $\text{ZrO}_2$, and why is EB-PVD preferred over APS on rotating high-pressure turbine blades despite having slightly higher thermal conductivity?
> > [!success]- Answer
> > Pure $\text{ZrO}_2$ undergoes a destructive $4\%$ volume change at $1170\ ^\circ\text{C}$ (tetragonal $\leftrightarrow$ monoclinic); adding $7\text{–}8\text{ wt.}\%\ \text{Y}_2\text{O}_3$ stabilizes the non-transformable $t'$ phase and adds oxygen vacancies that lower thermal conductivity. EB-PVD produces vertical columnar gaps that accommodate thermal expansion cycling without spalling, whereas APS horizontal splats lack the strain tolerance required on rotating blades.

> [!question]- 7. A $2.0\ \mu\text{m}$ PVD CrN coating on steel is tested with a Berkovich nanoindenter to a depth of $600\text{ nm}$. Is the measured hardness valid for the coating alone?
> > [!success]- Answer
> > No. The $10\%$ depth rule requires $h_{\max} \le 0.10 \, t_f = 200\text{ nm}$. At $600\text{ nm}$ ($30\%$ of film thickness), the plastic zone extends deep into the softer steel substrate, so the measured composite hardness is artificially lower than the true CrN hardness.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: SMA transformation stress shift (Clausius-Clapeyron)
- **Spot it:** Superelastic NiTi wire/stent with $C_M = d\sigma/dT$ (in $\text{MPa/K}$ or $\text{MPa/}^\circ\text{C}$) and two temperatures $T_1, T_2$, or latent heat $\Delta H$ and $\varepsilon_{\text{tr}}$.
- **3-Minute Steps:**
  1. Confirm both $T_1$ and $T_2$ lie in the superelastic window ($A_f < T < M_d$).
  2. Compute $\sigma_2 = \sigma_1 + C_M(T_2 - T_1)$.
  3. If enthalpy is asked, use $|\Delta H_{\text{vol}}| = C_M T_0 \varepsilon_{\text{tr}}$ (with $T_0$ in **kelvin**) and divide by $\rho$ for $\text{J/kg}$.
- **Traps & conventions:** Never plug $T_0$ in ${}^\circ\text{C}$ into $C_M = -\Delta H / (T_0 \varepsilon_{\text{tr}})$; $\Delta T$ works in either K or ${}^\circ\text{C}$.
- **Sanity check:** For NiTi, $C_M$ is $5\text{–}8\text{ MPa/K}$ and $|\Delta H_{\text{mass}}|$ is $15\text{–}25\text{ kJ/kg}$.

### Pattern 2: SMA wire actuator force, stroke, and work density
- **Spot it:** Wire diameter $d$, length $L_0$, design strain $\varepsilon_{\text{rec}}$ (usually $3\text{–}5\%$), and recovery stress $\sigma_{\text{rec}}$.
- **3-Minute Steps:**
  1. $A = \pi d^2 / 4$ (keep $\text{mm}^2$ so $\text{MPa} \times \text{mm}^2 = \text{N}$).
  2. $F = \sigma_{\text{rec}} A$ and $\Delta L = \varepsilon_{\text{rec}} L_0$.
  3. $W = F \Delta L$ (convert $\Delta L$ to meters for joules); $u_w = \sigma_{\text{rec}} \varepsilon_{\text{rec}}$ ($\text{MJ/m}^3$).
- **Traps & conventions:** Converting $\varepsilon_{\text{rec}} = 4\%$ to $0.04$ before multiplying; mixing $\text{mm}$ and $\text{m}$ in $W = F \Delta L$.
- **Sanity check:** NiTi actuator work density sits near $5\text{–}10\text{ MJ/m}^3$.

### Pattern 3: Superalloy lattice misfit $\delta$
- **Spot it:** Given $a_\gamma$ and $a_{\gamma'}$ (in $\text{nm}$ or $\text{\AA}$) at elevated temperature.
- **3-Minute Steps:**
  1. Compute $\delta = \frac{2(a_{\gamma'} - a_\gamma)}{a_{\gamma'} + a_\gamma}$ and multiply by $100$ for percent.
  2. Check sign: $\delta < 0$ (typical for SX CMSX-4) gives N-type rafting normal to tensile creep load.
- **Traps & conventions:** Watch the order $(a_{\gamma'} - a_\gamma)$ in the numerator; reversing it flips the sign and rafting prediction.
- **Sanity check:** Commercial Ni superalloy misfits are small, $|\delta| < 1\%$ (typically $-0.1\%$ to $-0.5\%$).

### Pattern 4: Larson-Miller creep-rupture life trade-off
- **Spot it:** Constant stress with $P_{LM}$ (or two temperature-time pairs $T_1, t_{r1}$ and $T_2, t_{r2}$) and $C = 20$.
- **3-Minute Steps:**
  1. Convert all temperatures to **kelvin** ($+273.15$) or Rankine ($+459.67$) to match $P_{LM}$ units.
  2. Solve $\log_{10} t_r = (P_{LM} / T) - C$.
  3. Exponentiate $t_r = 10^{\log_{10} t_r}$ (base-10, not $e^x$).
- **Traps & conventions:** Using natural log $\ln$ instead of $\log_{10}$, or forgetting to convert ${}^\circ\text{C}$ to K.
- **Sanity check:** Raising metal temperature by $20\text{–}25\ ^\circ\text{C}$ cuts $t_r$ by roughly $2\text{–}3\times$.

### Pattern 5: 1D TBC thermal drop
- **Spot it:** 7YSZ thickness $t_{\text{TBC}}$ ($\mu\text{m}$), thermal conductivity $k$ ($\text{W/(m}\cdot\text{K)}$), heat flux $q''$ ($\text{MW/m}^2$).
- **3-Minute Steps:**
  1. Convert $t_{\text{TBC}}$ to meters ($\times 10^{-6}$) and $q''$ to $\text{W/m}^2$ ($\times 10^6$).
  2. Compute $\Delta T_{\text{TBC}} = q'' t_{\text{TBC}} / k$.
  3. Subtract from $T_{\text{surf}}$ to get bond-coat temperature $T_{\text{bc}}$.
- **Traps & conventions:** Using dense 7YSZ $k \approx 2.3$ when porous TBC $k$ ($0.8\text{–}1.7$) is specified.
- **Sanity check:** Typical turbine TBC $\Delta T$ lies between $100\ ^\circ\text{C}$ and $300\ ^\circ\text{C}$.

### Pattern 6: Stoney residual film stress and nanoindentation check
- **Spot it:** Wafer curvature radius $R$, substrate thickness $t_s$, film thickness $t_f$, substrate $E_s$ and $\nu_s$ (or biaxial modulus $M_s$).
- **3-Minute Steps:**
  1. Convert $t_s, t_f, R$ all to meters and $E_s$ to pascals.
  2. Compute $|\sigma_f| = \frac{E_s t_s^2}{6(1 - \nu_s) t_f R}$ (use substrate constants only).
  3. Assign sign: convex coated side $\rightarrow$ compressive ($-$); concave coated side $\rightarrow$ tensile ($+$).
  4. For nanoindentation, enforce $h_{\max} \le 0.10 \, t_f$.
- **Traps & conventions:** Plugging film modulus $E_f$ into Stoney's equation instead of substrate $E_s$; squaring $t_f$ instead of $t_s$.
- **Sanity check:** PVD hard-coating residual compressive stresses typically fall between $0.2\text{ GPa}$ and $4\text{ GPa}$.

---

## Appendix A. Formula sheet

| Relation | Formula | Symbols and SI units |
|---|---|---|
| **Homologous temperature** | $T_H = \dfrac{T}{T_m}$ | $T, T_m$ in $\text{K}$ (dimensionless) |
| **SMA thermal hysteresis** | $\Delta T_h = A_f - M_s$ | $A_f, M_s$ in ${}^\circ\text{C}$ or $\text{K}$ |
| **SMA Clausius-Clapeyron** | $\dfrac{d\sigma}{dT} = -\dfrac{\Delta H_{\text{vol}}}{T_0 \varepsilon_{\text{tr}}} = -\dfrac{\rho \Delta H_{\text{mass}}}{T_0 \varepsilon_{\text{tr}}} = C_M$ | $C_M$ ($\text{MPa/K}$), $T_0$ ($\text{K}$), $\Delta H_{\text{vol}}$ ($\text{MJ/m}^3$), $\varepsilon_{\text{tr}}$ (–) |
| **Linear stress shift** | $\sigma_2 = \sigma_1 + C_M(T_2 - T_1)$ | Valid for $A_f < T < M_d$ |
| **SMA actuator work & density** | $F = \sigma_{\text{rec}} A,\quad \Delta L = \varepsilon_{\text{rec}} L_0,\quad W = F\Delta L,\quad u_w = \sigma_{\text{rec}}\varepsilon_{\text{rec}}$ | $F$ ($\text{N}$), $\Delta L$ ($\text{m}$), $W$ ($\text{J}$), $u_w$ ($\text{MJ/m}^3$) |
| **Superalloy lattice misfit** | $\delta = \dfrac{2(a_{\gamma'} - a_\gamma)}{a_{\gamma'} + a_\gamma}$ | $a_{\gamma'}, a_\gamma$ ($\text{nm}$); $\delta$ dimensionless or $\%$ |
| **Larson-Miller parameter** | $P_{LM} = T(C + \log_{10} t_r)$ | $T$ ($\text{K}$), $t_r$ ($\text{h}$), $C \approx 20$ for Ni superalloys |
| **Hall-Petch (valid $d > d_c$)** | $\sigma_y = \sigma_0 + k_y d^{-1/2},\qquad H = H_0 + k_H d^{-1/2}$ | $\sigma_y$ ($\text{MPa}$), $d$ ($\text{m}$), $d_c \approx 10\text{–}15\text{ nm}$ |
| **TBC 1D thermal drop** | $\Delta T_{\text{TBC}} = \dfrac{q'' \, t_{\text{TBC}}}{k_{\text{TBC}}}$ | $q''$ ($\text{W/m}^2$), $t_{\text{TBC}}$ ($\text{m}$), $k_{\text{TBC}}$ ($\text{W/(m}\cdot\text{K)}$) |
| **TGO parabolic growth** | $h_{\text{TGO}}^2 = k_p t$ | $h_{\text{TGO}}$ ($\mu\text{m}$), $k_p$ ($\mu\text{m}^2\text{/h}$), $t$ ($\text{h}$) |
| **Nanoindentation reduced modulus** | $\dfrac{1}{E_r} = \dfrac{1 - \nu_f^2}{E_f} + \dfrac{1 - \nu_i^2}{E_i}$ | $E_r, E_f, E_i$ ($\text{GPa}$), $\nu$ (–) |
| **10% indentation depth rule** | $h_{\max} \le 0.10 \, t_f$ | $h_{\max}, t_f$ ($\text{nm}$ or $\mu\text{m}$) |
| **Stoney's residual film stress** | $\sigma_f = \dfrac{E_s \, t_s^2}{6(1 - \nu_s)\, t_f}\left(\dfrac{1}{R} - \dfrac{1}{R_0}\right)$ | $E_s$ ($\text{Pa}$), $t_s, t_f, R$ ($\text{m}$), $\sigma_f$ ($\text{Pa}$) |

---

## Appendix B. Board traps

1. **Confusing SME and superelasticity temperature windows:** Shape-memory recovery requires deformation below $M_f$ followed by heating above $A_f$; superelasticity operates isothermally between $A_f$ and $M_d$ with no heating step.
2. **Assuming superelasticity works at any temperature above $A_f$:** Above $M_d$, stress-induced martensite can no longer form before plastic slip occurs, so the alloy yields permanently.
3. **Treating SMA martensite like quenched steel martensite:** Steel martensite is diffusionless too, but its high dislocation density and carbon precipitation on reheating make it non-thermoelastic and irreversible.
4. **Using Celsius for $T_0$ in Clausius-Clapeyron or $T$ in Larson-Miller:** Both formulas require absolute temperature ($\text{K}$ or ${}^\circ\text{R}$); only $\Delta T = T_2 - T_1$ is unit-invariant between ${}^\circ\text{C}$ and $\text{K}$.
5. **Overestimating Inconel 718 service temperature:** Inconel 718 is a workhorse Fe-Ni superalloy, but its $\gamma''$ ($\text{Ni}_3\text{Nb}$) phase converts to brittle $\delta$-phase above $\sim 650\ ^\circ\text{C}$; it cannot replace $\gamma'$-strengthened SX Ni-base blades at $1000\ ^\circ\text{C}$.
6. **Assuming grain boundaries always strengthen a metal:** At room temperature, fine grains strengthen via Hall-Petch; at $T_H > 0.5$, transverse grain boundaries accelerate creep rupture, which is why turbine blades move from EQ $\rightarrow$ DS $\rightarrow$ SX.
7. **Adding B, C, and Zr to single-crystal superalloys:** Those elements strengthen grain boundaries in polycrystalline castings but lower the incipient melting point in SX blades where no grain boundaries exist.
8. **Assuming $\text{Cr}_2\text{O}_3$ protects above $1000\ ^\circ\text{C}$:** Chromia volatilizes as $\text{CrO}_3$ above $\sim 950\ ^\circ\text{C}$ in fast gas streams; high-temperature blades require $\alpha\text{-Al}_2\text{O}_3$ formers.
9. **Extrapolating Hall-Petch below $10\text{–}15\text{ nm}$:** Pure nanocrystalline films enter the inverse Hall-Petch softening regime below $d_c$ due to grain-boundary sliding unless a strong amorphous tissue phase (as in `nc-TiN / a-Si3N4`) blocks sliding.
10. **Using thermal CVD ($900\text{–}1000\ ^\circ\text{C}$) on tempered HSS cutting tools:** Thermal CVD over-tempers and softens high-speed steel; HSS tools require lower-temperature PVD ($< 500\ ^\circ\text{C}$).
11. **Substituting film modulus $E_f$ into Stoney's equation:** Stoney's thin-film stress formula depends strictly on the **substrate** elastic properties ($E_s, \nu_s$) and $t_s^2 / t_f$, with no dependence on $E_f$.
12. **Ignoring the 10% nanoindentation depth limit:** Indenting deeper than $0.10 \, t_f$ samples the substrate's elastic/plastic field and invalidates the reported coating hardness and modulus.

---

## Appendix C. Source index

- **Otsuka, K. and Wayman, C. M.** (1998), *Shape Memory Materials*, Cambridge University Press: pp. 1–48 (thermoelastic martensite, crystallography, Clausius-Clapeyron), pp. 51–66 (NiTi hysteresis and R-phase), pp. 117–148 (Cu- and Fe-based SMAs).
- **Lagoudas, D. C.** (2008), *Shape Memory Alloys: Modeling and Engineering Applications*, Springer: pp. 1–52 (SME vs. superelasticity, ASTM F2004/F2063/F2082 characterization, actuator work density).
- **Reed, R. C.** (2006), *The Superalloys: Fundamentals and Applications*, Cambridge University Press: pp. 1–32 (homologous temperature, Larson-Miller curves, SX generations), pp. 33–120 ($\gamma/\gamma'$ microstructure, lattice misfit $\delta$, Kear-Wilsdorf locking, rafting, TCP phases), pp. 121–150 (EQ/DS/SX investment casting), pp. 217–234 (oxidation and hot corrosion).
- **Donachie, M. J. and Donachie, S. J.** (2002), *Superalloys: A Technical Guide*, 2nd ed., ASM International: pp. 1–60 (Fe-Ni, Ni, and Co superalloy metallurgy, Inconel 718 $\gamma''/\delta$ limit, processing).
- **Padture, N. P., Gell, M., and Jordan, E. H.** (2002), "Thermal Barrier Coatings for Gas-Turbine Engine Applications," *Science* 296(5566), pp. 280–284 (four-layer TBC architecture, 7YSZ $t'$ phase, thermal conductivity $0.8\text{–}1.7\text{ W/(m}\cdot\text{K)}$, EB-PVD vs. APS, TGO spallation).
- **Ohring, M.** (2002), *Materials Science of Thin Films*, 2nd ed., Academic Press: pp. 100–275 (PVD, CVD, PECVD, ALD physics), pp. 711–768 (thin-film mechanics, Stoney's equation, Oliver-Pharr nanoindentation).
- **Veprek, S. et al.** (1995–2007), *Surface and Coatings Technology* / *J. Vac. Sci. Technol. A*, pp. 1–24 (inverse Hall-Petch limit, superhard `nc-TiN / a-Si3N4` nanocomposites $> 40\text{ GPa}$, thermal stability).
- **Callister, W. D. and Rethwisch, D. G.** (10th ed.), *Materials Science and Engineering: An Introduction*, ch. 8 (creep and Larson-Miller), ch. 11 (nonferrous alloys), ch. 16–17 (composites and corrosion).
- **Prerequisite packs:** [[Engineering Materials and Corrosion]], [[Polymers, Ceramics, Glasses, Refractories, and Composite Materials]], [[Phase Diagrams, Phase Transformations and Heat Treatment]], and [[Mechanical Properties, Dislocations and Strengthening]].
- **Generated figures in `Images/`:**
  - `smasc-01-temperature-capability-map.webp` (Section 1: service temperature capability across conventional alloys, superalloys, and TBC systems)
  - `smasc-02-sma-hysteresis-superelasticity.webp` (Section 2: NiTi thermal hysteresis loop and superelastic vs. SME stress-strain behavior)
  - `smasc-03-superalloy-microstructure-yield.webp` (Section 3: anomalous $\gamma'$ yield retention and coherent cuboidal $\gamma/\gamma'$ array)
  - `smasc-04-casting-creep-larson-miller.webp` (Section 4: EQ/DS/SX creep-rupture curves and Larson-Miller master curves)
  - `smasc-05-hall-petch-nanocomposite.webp` (Section 5: Hall-Petch breakdown vs. Veprek `nc-TiN / a-Si3N4` superhard breakout)
  - `smasc-06-tbc-architecture-thermal-profile.webp` (Section 6: four-layer TBC cross-section and 1D thermal gradient profile)
  - `smasc-07-advanced-materials-selection.webp` (Section 7: operating envelopes by temperature and surface hardness)
