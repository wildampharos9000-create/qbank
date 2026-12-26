---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Forming, forging & other processes"
drill: mfg-powder-metallurgy-polymer-and
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - powder-metallurgy
  - polymers
  - composites
  - reviewer
---

# Powder Metallurgy, Polymer, and Composite Processing - Reviewer

> [!abstract] What this lesson asks for
> - Pair PM powder routes, compaction modes, sintering stages, and secondary ops with part needs.
> - Compute powder densities, Hausner ratio, compression ratio, fill depth, compaction force, and sintering shrinkage.
> - Distinguish thermoplastics, thermosets, polymer rheology, and shaping routes, and diagnose molding defects.
> - Calculate extruder operating point, clamping force, shot size, mold shrinkage, composite moduli, and winding angle.

Full treatment and derivations: [[Powder Metallurgy, Polymer, and Composite Processing]].

## 1. Terms

- **Powder metallurgy (PM):** Die pressing metal powders and sintering below $T_m$ ($0.7\text{ to }0.9,T_m$, K) by solid-state diffusion. Suits porous oilite bearings ($10\%\text{ to }30\%$ pores), refractory metals (W, Mo), carbides (WC-Co), and small mass-produced parts ($\sim 97\%$ utilization).
- **Powder production:** **Melt atomization** (water, gas, rotating electrode) makes $>80\%$ of commercial metal powders; water gives irregular particles (high green strength), gas gives spherical particles (high tap density/flow for HIP/MIM). **Reduction** gives sponge iron; **electrolysis** gives pure dendritic powder; **milling** crushes brittle metals.

![[d4b-5-pm-sequence-atomization.png|420]]
*PM sequence and melt atomization. Adapted from Groover, Ch. 16.*

- **Mesh ($M$) and flowability:** Sieve openings per inch; higher $M$ means finer powder ($100\text{ mesh} \approx 149\ \mu\text{m}$, $325\text{ mesh} \approx 44\ \mu\text{m}$). Hall flowmeter times $50\text{ g}$ through a $2.54\text{ mm}$ cone; free-flowing powder has $HR < 1.25$.
- **Compaction, CIP, HIP, sintering:** Blending mixes sizes of one metal; mixing adds alloys, lubricants ($0.5\%\text{ to }1.5\text{ wt}\%$ zinc stearate), and binders. Cold pressing ($140\text{ to }700\text{ MPa}$) forms a brittle **green compact**.[^1] Single-action pressing leaves lowest density at the bottom ($H_f/D \le 1.5\text{ to }2.0$); double-action puts the neutral zone at mid-height. **CIP** ($400\text{ to }1000\text{ MPa}$ fluid on elastomeric bag) eliminates wall friction; **HIP** ($100\text{ to }300\text{ MPa}$ argon, $1000\text{ to }2000\ ^\circ\text{C}$) hits $100\%$ density. Continuous sintering runs three stages in protective gas: **burnoff** ($300\text{ to }600\ ^\circ\text{C}$), **high-T hold** ($0.7\text{ to }0.9,T_m$, neck growth), and **controlled cooling**.

![[d4b-5-pm-compaction-sintering.png|420]]
*Compaction gradients, sintering neck growth, and furnace stages. Adapted from Groover, Ch. 16.*

- **PM secondary ops and MIM:** **Sizing** tightens tolerances ($\pm 0.025\text{ mm}$); **coining** stamps detail and densifies surfaces; **impregnation** fills pores with oil/resin; **infiltration** draws molten Cu into Fe pores; **steam treating** ($\sim 540\ ^\circ\text{C}$) forms $\text{Fe}_3\text{O}_4$. **MIM** injects $5\text{ to }20\ \mu\text{m}$ powder with $35\text{ to }45\text{ vol}\%$ binder, debinds, and sinters to $95\%\text{ to }99\%$ density ($15\%\text{ to }20\%$ linear shrinkage).
- **Thermoplastics vs. thermosets:** Thermoplastics (PE, PP, PVC, PS, ABS, PC, nylon, PTFE) remelt above $T_g$ or $T_m$. Thermosets (epoxies, phenolics, melamines, polyesters, silicones) cross-link irreversibly in a hot mold ($150\text{ to }190\ ^\circ\text{C}$) and char on reheating.[^2]
- **Rheology and extrusion:** Polymer melts shear-thin ($0 < n < 1$). Viscoelastic recovery causes **die swell** ($r_s = D_e/D_d > 1$); longer die land $L_d$ cuts swell, while high shear causes melt fracture. Single-screw extruders have **feed**, **compression**, and **metering** zones; blown film ($\text{BUR} = 1.5\text{ to }3.5$) gives biaxial orientation.

![[d4b-5-polymer-extrusion-rheology.png|420]]
*Extruder zones, die swell, and operating point. Adapted from Groover, Ch. 13.*

- **Injection, blow, thermoforming:** Injection molding cycles clamp, fill, pack/hold, cool and screw recovery ($60\%\text{ to }80\%$ of cycle), and eject. Blow molding inflates a parison (EBM) or preform (IBM); **ISBM** stretches PET biaxially. Thermoforming draws heated sheet onto one mold by vacuum ($\le 0.1\text{ MPa}$), air pressure ($0.3\text{ to }0.7\text{ MPa}$), or plug assist.

![[d4b-5-injection-blow-thermoform.png|420]]
*Injection molding, extrusion blow molding, and thermoforming. Adapted from Groover, Ch. 13.*

- **Thermoset molding, rotomolding, calendering, foaming:** **Compression** presses compound directly in a heated cavity (low scrap); **transfer** injects from a pot (protects inserts); **RIM** mixes polyol and isocyanate at $<1\text{ MPa}$. **Rotomolding** tumbles powder at $4\text{ to }20\text{ rpm}$ about two axes at zero pressure. **Calendering** rolls PVC through four heated rolls. **Foaming** forms closed-cell (insulation) or open-cell (cushions) structures.

![[d4b-5-thermoset-rotational-calender.png|420]]
*Compression, transfer, rotational molding, and calendering. Adapted from Groover, Ch. 13.*

- **Composite routes:** Open-mold **hand lay-up** ($V_f \approx 25\%\text{ to }40\%$) and **spray-up** ($20\%\text{ to }30\%$) use gel-coated single molds. Closed-mold: **SMC/BMC compression**, **RTM** (two rigid molds, positive pressure, $45\%\text{ to }55\%$), **VARTM** (one mold plus vacuum bag at $1\text{ atm}$, $55\%\text{ to }65\%$). **Filament winding** wraps hoop ($\approx 90^\circ$), helical ($20^\circ\text{ to }75^\circ$; $2:1$ vessel optimum $54.74^\circ$), or polar ($0^\circ\text{ to }15^\circ$). **Pultrusion** pulls fibers through a heated die ($60\%\text{ to }75\%$). **Autoclave** curing of B-stage prepreg pairs vacuum with $0.5\text{ to }0.8\text{ MPa}$ pressure to keep $V_v < 1\%$ ($1\%$ void cuts shear/compressive strength $5\%\text{ to }10\%$).

![[d4b-5-composite-processes.png|420]]
*VARTM, filament winding, pultrusion, and autoclave cure. Adapted from Groover, Ch. 15.*

## 2. Formulas

**Powder metallurgy:**

- Sieve ($M$ in $\text{in}^{-1}$, $t_w$ in $\text{in}$): $S = 1/M - t_w$; $\rho_a = m/V_a$, $\rho_{\text{tap}} = m/V_{\text{tap}}$, $HR = \rho_{\text{tap}}/\rho_a$, $CI = (1 - \rho_a/\rho_{\text{tap}})\times 100\%$
- Compaction ($p_c$ in $\text{MPa}$, green $A_p$ in $\text{mm}^2$, $F_c$ in $\text{N}$; $1\text{ short ton} = 8896.44\text{ N}$) and sintering ($s = 0.01\text{ to }0.04$ PM; $0.15\text{ to }0.20$ MIM): $$CR = \frac{H_0}{H_f} = \frac{\rho_g}{\rho_a}, \qquad F_c = p_c A_p, \qquad L_s = L_g(1 - s), \qquad V_s = V_g(1 - s)^3$$

**Polymers and extrusion:**

- Power law ($0 < n < 1$): $\tau = K\dot{\gamma}^n$, $\eta_a = K\dot{\gamma}^{n-1}$; die swell $r_s = D_e/D_d$
- Extruder (lengths in $\text{m}$, $N$ in $\text{rev/s}$, $\eta$ in $\text{Pa}\cdot\text{s}$): $$Q_d = \frac{1}{2}\pi^2 D^2 N H_c \sin\theta\cos\theta, \qquad K_s = \frac{\pi D H_c^3 \sin^2\theta}{12\eta L_m}, \qquad K_d = \frac{\pi d_d^4}{128\eta L_d}$$ $$p_{\text{op}} = \frac{Q_d}{K_s + K_d}, \qquad Q_{\text{op}} = K_d p_{\text{op}}$$
- Clamping ($p_{\text{cav}}$ in $\text{MPa}$, $A_{\text{proj}}$ in $\text{mm}^2$, $SF = 1.15\text{ to }1.25$; $1\text{ tonne} = 9806.65\text{ N}$) and shrinkage: $$F_{\text{clamp}} = SF \cdot p_{\text{cav}} A_{\text{proj}}, \qquad L_{\text{mold}} = \frac{L_{\text{part}}}{1 - S}$$

**Composites and winding:**

- Mass fractions ($W_f = m_f/(m_f + m_m)$), void-free density $\rho_{ct}$, volume fractions, moduli, and winding angle ($\alpha$ from axis, $D$ in $\text{mm}$, $N$ in $\text{rpm}$, $v_{\text{carr}}$ in $\text{mm/s}$): $$\frac{1}{\rho_{ct}} = \frac{W_f}{\rho_f} + \frac{W_m}{\rho_m}, \qquad V_f = W_f\frac{\rho_c}{\rho_f}, \qquad V_m = W_m\frac{\rho_c}{\rho_m}, \qquad V_v = 1 - V_f - V_m = \frac{\rho_{ct} - \rho_c}{\rho_{ct}}$$ $$E_L = E_f V_f + E_m V_m, \qquad \frac{1}{E_T} = \frac{V_f}{E_f} + \frac{V_m}{E_m}, \qquad \tan\alpha = \frac{\pi D N}{60,v_{\text{carr}}}$$

## 3. Worked answers

**1. Cu powder:** $m = 125.0\text{ g}$, $\rho_{\text{true}} = 8.96\text{ g/cm}^3$, $V_a = 42.5\text{ cm}^3$, $V_{\text{tap}} = 34.7\text{ cm}^3$.

- $\rho_a = 125.0/42.5 = \boxed{2.94\text{ g/cm}^3}$ ($\boxed{32.8\%}$); $\rho_{\text{tap}} = 125.0/34.7 = \boxed{3.60\text{ g/cm}^3}$
- $HR = 3.602/2.941 = \boxed{1.225}$; $CI = (1 - 2.941/3.602)\times 100\% = \boxed{18.4\%}$

**2. PM bushing:** Sintered $D_{o,s} = 40.0$, $D_{i,s} = 20.0$, $H_{f,s} = 25.0\text{ mm}$; $\rho_a = 2.85$, $\rho_g = 6.55\text{ g/cm}^3$, $p_c = 550\text{ MPa}$, $s = 0.020$.

- Green: $D_{o,g} = 40.0/0.980 = \boxed{40.82\text{ mm}}$, $D_{i,g} = \boxed{20.41\text{ mm}}$, $H_{f,g} = \boxed{25.51\text{ mm}}$
- $CR = 6.55/2.85 = 2.298$; $H_0 = 2.298(25.510\text{ mm}) = \boxed{58.6\text{ mm}}$
- $V_g = 25.034$, $V_s = 23.562\text{ cm}^3$; vol. shrinkage $= \boxed{5.88\%}$; $\rho_s = 6.55/0.980^3 = \boxed{6.96\text{ g/cm}^3}$
- $A_p = \frac{\pi}{4}(40.816^2 - 20.408^2) = 981.34\text{ mm}^2$; $F_c = 550(981.34) = \boxed{539.7\text{ kN}}$ ($\boxed{60.7\text{ short tons}}$)

**3. Extruder:** $D = 65$, $H_c = 4.2$, $L_m = 450$, $d_d = 6.0$, $L_d = 30\text{ mm}$; $N = 80\text{ rpm}$, $\theta = 17.7^\circ$, $\eta = 180\text{ Pa}\cdot\text{s}$, $\rho_m = 920\text{ kg/m}^3$.

- $N = 80/60 = 1.3333\text{ rev/s}$; $Q_d = \frac{1}{2}\pi^2(0.065)^2(1.3333)(0.0042)\sin 17.7^\circ\cos 17.7^\circ = \boxed{33.82\text{ cm}^3/\text{s}}$
- $K_s = 1.439\times 10^{-12}$, $K_d = 5.890\times 10^{-12}\text{ m}^3/(\text{s}\cdot\text{Pa})$
- $p_{\text{op}} = 3.382\times 10^{-5}/(7.329\times 10^{-12}) = \boxed{4.61\text{ MPa}}$; $Q_{\text{op}} = \boxed{27.18\text{ cm}^3/\text{s}}$; $\dot{m} = \boxed{90.0\text{ kg/h}}$

**4. Injection molding (4 cavities):** $80.0\times 45.0\times 3.0\text{ mm}$, $p_{\text{cav}} = 42\text{ MPa}$, runners $+15\%$ area / $+18\%$ vol., $SF = 1.25$, $S = 0.006$.

- $A_{\text{proj}} = 1.15\times 4(80.0\times 45.0) = 16,560\text{ mm}^2$; $F_{\text{clamp}} = 1.25(42)(16,560) = \boxed{869.4\text{ kN}}$ ($\boxed{88.7\text{ tonnes}}$)
- $V_{\text{shot}} = 1.18\times 4(80.0\times 45.0\times 3.0)\times 10^{-3} = \boxed{50.98\text{ cm}^3}$; $L_{\text{mold}} = 80.0/0.994 = \boxed{80.483\text{ mm}}$

**5. Compression molding:** $V_{\text{part}} = 95.0\text{ cm}^3$, $\rho = 1.38\text{ g/cm}^3$, $8\%$ flash, $A_p = 18,000\text{ mm}^2$, $p_m = 28\text{ MPa}$.

- $m_{\text{charge}} = 1.38(95.0)(1.08) = \boxed{141.6\text{ g}}$; $F_{\text{press}} = 28(18,000) = \boxed{504.0\text{ kN}}$

**6. Carbon-epoxy and winding:** $m_f = 620\text{ g}$ ($\rho_f = 1.78$, $E_f = 230\text{ GPa}$), $m_m = 380\text{ g}$ ($\rho_m = 1.20$, $E_m = 3.5\text{ GPa}$), $\rho_c = 1.48\text{ g/cm}^3$; $D = 300\text{ mm}$, $N = 45\text{ rpm}$, $\alpha = 54.7^\circ$.

- $1/\rho_{ct} = 0.620/1.78 + 0.380/1.20 = 0.6650 \implies \rho_{ct} = \boxed{1.504\text{ g/cm}^3}$
- $V_f = 0.620(1.48/1.78) = \boxed{51.55\%}$, $V_m = 0.380(1.48/1.20) = \boxed{46.87\%}$, $V_v = \boxed{1.58\%}$
- $E_L = 230(0.5155) + 3.5(0.4687) = \boxed{120.2\text{ GPa}}$; $E_T = (0.5155/230 + 0.4687/3.5)^{-1} = \boxed{7.35\text{ GPa}}$
- $v_{\text{circ}} = \pi(300)(45)/60 = 706.86\text{ mm/s}$; $v_{\text{carr}} = 706.86/\tan 54.7^\circ = \boxed{500.5\text{ mm/s}}$

## 4. Traps

- **Mesh number:** Higher $M$ means finer powder ($325\text{ mesh} \approx 44\ \mu\text{m}$ vs. $100\text{ mesh} \approx 149\ \mu\text{m}$).
- **Sintering:** Single-metal PM stays below $T_m$ ($0.7\text{ to }0.9,T_m$, K); melting ruins shape and porosity.
- **Density minimum:** Bottom in single-action pressing; mid-height in double-action pressing.
- **Impregnation vs. infiltration:** Oil/resin (impregnation) vs. molten Cu into Fe (infiltration).
- **Shrinkage and punch area:** Scale up via $L_g = L_s/(1 - s)$ before green area $A_p$; $L_s(1 + s)$ fails in MIM ($15\%\text{ to }20\%$).
- **Extruder speed:** Use $N$ in $\text{rev/s}$, not $\text{rpm}$ ($60\times$ error); $Q_{\text{op}} < Q_d$ always.
- **Die swell:** Extrudate $D_e > D_d$ ($r_s > 1$).
- **Clamping area and tonnes:** Use projected area (cavities plus runners/sprue), never 3D surface area. Metric tonne $= 9806.65\text{ N}$; short ton $= 8896.44\text{ N}$.
- **Injection defects:** Flash (low clamp), short shot (incomplete fill), sink marks (under-packed thick walls), weld lines (cool fronts), jetting (high gate speed), burn marks (trapped air).
- **Rotomolding:** Gravity-driven at $4\text{ to }20\text{ rpm}$ and zero pressure, not centrifugal force.
- **Weight vs. volume fraction:** Convert $W_f \to V_f = W_f(\rho_c/\rho_f)$ before Rule of Mixtures, and subtract $V_v$ from $V_m$.
- **Winding angle:** Measured from the longitudinal mandrel axis ($54.7^\circ$ for $2:1$ vessels; $90^\circ$ for hoop).

[^1]: *MDSP References* (p. 15) lists $3\text{ to }120\text{ tons/in}^2$; standard cold pressing runs $10\text{ to }50\text{ tons/in}^2$ ($140\text{ to }700\text{ MPa}$) because tool-steel dies yield above $\sim 700\text{ to }1000\text{ MPa}$ *(Groover, Ch. 16)*.

[^2]: *MDSP References* (p. 15) lists "$C_n H_{2n+2}$, $SG = 1.1\text{ to }1.6$." Engineering polymers contain heteroatoms and span $SG = 0.90$ (PP) to $2.20$ (PTFE) *(Groover, Ch. 13)*.
