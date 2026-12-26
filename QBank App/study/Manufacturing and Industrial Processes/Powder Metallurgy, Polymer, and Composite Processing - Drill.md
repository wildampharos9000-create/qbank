---
type: drill-set
generated: drill_to_md
drill: mfg-powder-metallurgy-polymer-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Powder Metallurgy, Polymer, and Composite Processing"
companion: "[[Powder Metallurgy, Polymer, and Composite Processing - Reviewer]]"
tags:
  - drill
---
# Powder Metallurgy, Polymer, and Composite Processing - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Powder Metallurgy, Polymer, and Composite Processing - Reviewer]].

## Formulas from memory

> [!question]- PM1F1. Clear sieve opening $S$ in terms of mesh number $M$ and wire diameter $t_w$
> $$S = \frac{1}{M} - t_w$$ with $M$ in $\text{in}^{-1}$ and $S, t_w$ in inches. Higher mesh number means finer particles.

> [!question]- PM1F2. Hausner ratio ($HR$) and Carr compressibility index ($CI$) from apparent density $\rho_a$ and tap density $\rho_{\text{tap}}$
> $$HR = \frac{\rho_{\text{tap}}}{\rho_a}, \qquad CI = \left(1 - \frac{\rho_a}{\rho_{\text{tap}}}\right)\times 100\%$$ Free-flowing powders have $HR < 1.25$.

> [!question]- PM1F3. PM die compaction compression ratio ($CR$) and compaction force ($F_c$)
> $$CR = \frac{H_0}{H_f} = \frac{\rho_g}{\rho_a}, \qquad F_c = p_c A_p$$ where $H_0$ is loose fill depth, $H_f$ is green height, $p_c$ is compaction pressure (MPa), and $A_p$ is green projected punch area ($\text{mm}^2$).

> [!question]- PM1F4. Isotropic PM sintering linear and volumetric shrinkage relations ($L_s, V_s$) for linear shrinkage $s$
> $$L_s = L_g(1 - s), \qquad V_s = V_g(1 - s)^3 \approx V_g(1 - 3s)$$ Conventional PM has $s = 1\%$ to $4\%$; MIM has $s = 15\%$ to $20\%$.

> [!question]- PM1F5. Power-law shear stress ($\tau$) and apparent viscosity ($\eta_a$) for a shear-thinning polymer melt
> $$\tau = K \dot{\gamma}^n, \qquad \eta_a = K \dot{\gamma}^{n - 1} \qquad (0 < n < 1)$$ where $K$ is the consistency index ($\text{Pa}\cdot\text{s}^n$) and $\dot{\gamma}$ is shear rate ($\text{s}^{-1}$).

> [!question]- PM1F6. Single-screw extruder drag flow ($Q_d$) in the metering zone
> $$Q_d = \frac{1}{2}\pi^2 D^2 N H_c \sin\theta \cos\theta$$ with $D, H_c$ in m, $N$ in rev/s, and $\theta$ as the flight helix angle.

> [!question]- PM1F7. Extruder screw back-flow conductance ($K_s$) and circular capillary die conductance ($K_d$)
> $$K_s = \frac{\pi D H_c^3 \sin^2\theta}{12 \eta L_m}, \qquad K_d = \frac{\pi d_d^4}{128 \eta L_d}$$ both in $\text{m}^3/(\text{s}\cdot\text{Pa})$ with lengths in m and viscosity $\eta$ in $\text{Pa}\cdot\text{s}$.

> [!question]- PM1F8. Single-screw extruder operating head pressure ($p_{\text{op}}$) and net volumetric throughput ($Q_{\text{op}}$)
> $$p_{\text{op}} = \frac{Q_d}{K_s + K_d}, \qquad Q_{\text{op}} = K_d p_{\text{op}} = \frac{Q_d K_d}{K_s + K_d}$$

> [!question]- PM1F9. Injection molding clamping force ($F_{\text{clamp}}$) and mold cavity dimension ($L_{\text{mold}}$) for shrinkage $S$
> $$F_{\text{clamp}} = SF \cdot p_{\text{cav}} A_{\text{proj}}, \qquad L_{\text{mold}} = \frac{L_{\text{part}}}{1 - S}$$ where $A_{\text{proj}}$ is total projected area of cavities plus runners and sprue.

> [!question]- PM1F10. Theoretical void-free composite density ($\rho_{ct}$) from fiber and matrix weight fractions ($W_f, W_m$)
> $$\frac{1}{\rho_{ct}} = \frac{W_f}{\rho_f} + \frac{W_m}{\rho_m}$$ with $W_f + W_m = 1$ and densities in $\text{g/cm}^3$.

> [!question]- PM1F11. Composite fiber volume fraction ($V_f$), void fraction ($V_v$), and longitudinal/transverse Rule of Mixtures ($E_L, E_T$)
> $$V_f = W_f \frac{\rho_c}{\rho_f}, \qquad V_v = 1 - (V_f + V_m) = \frac{\rho_{ct} - \rho_c}{\rho_{ct}}, \qquad E_L = E_f V_f + E_m V_m, \qquad \frac{1}{E_T} = \frac{V_f}{E_f} + \frac{V_m}{E_m}$$

> [!question]- PM1F12. Filament winding helical angle ($\alpha$, from mandrel axis) in terms of mandrel diameter $D$, rpm $N$, and carriage speed $v_{\text{carr}}$
> $$\tan\alpha = \frac{v_{\text{circ}}}{v_{\text{carr}}} = \frac{\pi D N}{60 \, v_{\text{carr}}}$$ Optimum $2:1$ pressure-vessel angle is $\alpha = \arctan(\sqrt{2}) = 54.74^\circ$.


## Problems with fresh numbers

### PM1P1

A 160 g sample of atomized metal powder ($\rho_{\text{true}} = 8.96\text{ g/cm}^3$) fills a graduated cylinder to 58.5 $\text{cm}^3$ when poured loosely. After standardized tapping, the powder bed settles to 51.5 $\text{cm}^3$.

> [!question]- Part 1. Find the apparent density $\rho_a$ (in $\text{g/cm}^3$) and the percent of theoretical density.
> **Hint**
>
> $\rho_a = m/V_a$ and $\text{Rel. }\rho_a = (\rho_a/\rho_{\text{true}})\times 100\%$.
>
> **Work**
>
> $\rho_a = 160/58.5 = 2.735\text{ g/cm}^3$; $\text{Rel. }\rho_a = (2.735/8.96)\times 100\% = 30.53\%$.
>
> **Answer:** $rho_a = 2.735$ g/cm^3; $Rel. density = 30.53$ %

> [!question]- Part 2. Find the tap density $\rho_{\text{tap}}$ (in $\text{g/cm}^3$), Hausner ratio $HR$, and Carr compressibility index $CI$ (in %).
> **Hint**
>
> $\rho_{\text{tap}} = m/V_{\text{tap}}$, $HR = \rho_{\text{tap}}/\rho_a$, and $CI = (1 - \rho_a/\rho_{\text{tap}})\times 100\%$.
>
> **Work**
>
> $\rho_{\text{tap}} = 160/51.5 = 3.107\text{ g/cm}^3$; $HR = 3.107/2.735 = 1.136$; $CI = (1 - 2.735/3.107)\times 100\% = 12.0\%$.
>
> **Answer:** $rho_tap = 3.107$ g/cm^3; $HR = 1.136$; $CI = 11.97$ %

### PM1P2

A sintered iron bushing has finished dimensions $D_{o,s} = 52\text{ mm}$, $D_{i,s} = 16\text{ mm}$, and height $H_{f,s} = 24\text{ mm}$. Iron powder with apparent density $\rho_a = 3.00\text{ g/cm}^3$ is compacted at $p_c = 470\text{ MPa}$ to green density $\rho_g = 6.80\text{ g/cm}^3$. Isotropic linear sintering shrinkage is $s = 2.5\%$ (neglect lubricant weight loss).

> [!question]- Part 1. Find the required loose powder fill depth $H_0$ in mm.
> **Hint**
>
> Scale $H_{f,g} = H_{f,s}/(1 - s)$, then $CR = \rho_g/\rho_a$ and $H_0 = CR \cdot H_{f,g}$.
>
> **Work**
>
> $H_{f,g} = 24/(1 - 0.025) = 24.62\text{ mm}$; $CR = 6.80/3.00 = 2.267$; $H_0 = (2.267)(24.62) = 55.79\text{ mm}$.
>
> **Answer:** $H_0 = 55.79$ mm

> [!question]- Part 2. Find the final sintered density $\rho_s$ in $\text{g/cm}^3$ and required press compaction force $F_c$ in kN.
> **Hint**
>
> $\rho_s = \rho_g/(1 - s)^3$; $A_p = (\pi/4)(D_{o,g}^2 - D_{i,g}^2)$ using green diameters, and $F_c = p_c A_p / 1000$ in kN.
>
> **Work**
>
> $\rho_s = 6.80/(1 - 0.025)^3 = 7.34\text{ g/cm}^3$; $D_{o,g} = 53.33\text{ mm}$, $D_{i,g} = 16.41\text{ mm}$, $A_p = 2,022.5\text{ mm}^2$; $F_c = (470)(2,022.5)/1000 = 950.6\text{ kN}$.
>
> **Answer:** $rho_s = 7.337$ g/cm^3; $F_c = 950.6$ kN

### PM1P3

A single-screw extruder of barrel diameter $D = 65\text{ mm}$ runs at $N = 60\text{ rpm}$. Its metering zone has channel depth $H_c = 3.6\text{ mm}$, helix angle $\theta = 17.7^\circ$, and length $L_m = 510\text{ mm}$. It pumps polymer melt ($\eta = 220\text{ Pa}\cdot\text{s}$, $\rho_m = 920\text{ kg/m}^3$) through a circular die of diameter $d_d = 6.0\text{ mm}$ and land length $L_d = 27\text{ mm}$.

> [!question]- Part 1. Find the drag flow $Q_d$ in $\text{cm}^3/\text{s}$.
> **Hint**
>
> Convert $N$ to rev/s ($N/60$) and lengths to m: $Q_d = \frac{1}{2}\pi^2 D^2 N H_c \sin\theta\cos\theta$.
>
> **Work**
>
> $N = 60/60 = 1.0000\text{ rev/s}$; $Q_d = 0.5\pi^2(0.065)^2(1.0000)(0.0036)\sin(17.7^\circ)\cos(17.7^\circ) = 21.74\text{ cm}^3/\text{s}$.
>
> **Answer:** $Q_d = 21.74$ cm^3/s

> [!question]- Part 2. Find the operating head pressure $p_{\text{op}}$ (in MPa), volumetric throughput $Q_{\text{op}}$ (in $\text{cm}^3/\text{s}$), and mass flow rate $\dot{m}$ (in kg/h).
> **Hint**
>
> $K_s = \frac{\pi D H_c^3 \sin^2\theta}{12\eta L_m}$, $K_d = \frac{\pi d_d^4}{128\eta L_d}$, $p_{\text{op}} = Q_d/(K_s+K_d)$, $Q_{\text{op}} = K_d p_{\text{op}}$.
>
> **Work**
>
> $p_{\text{op}} = Q_d/(K_s + K_d) = 3.62\text{ MPa}$; $Q_{\text{op}} = K_d p_{\text{op}} = 19.37\text{ cm}^3/\text{s}$; $\dot{m} = Q_{\text{op}}\rho_m(3600) = 64.2\text{ kg/h}$.
>
> **Answer:** $p_op = 3.618$ MPa; $Q_op = 19.37$ cm^3/s; $mdot = 64.17$ kg/h

### PM1P4

A 8-cavity two-plate injection mold produces rectangular polymer brackets, each $105\text{ mm} \times 35\text{ mm} \times 3.0\text{ mm}$ thick. Average cavity pressure is $p_{\text{cav}} = 54\text{ MPa}$. Runners and sprue add 20% to the parts' projected area and 12% to their solid volume. Use clamping safety factor $SF = 1.20$ and linear mold shrinkage $S = 1.0\%$.

> [!question]- Part 1. Find the required clamping force in kN and in metric tonnes ($1\text{ tonne} = 9806.65\text{ N}$).
> **Hint**
>
> $A_{\text{proj}} = n_{\text{cav}} L W (1 + f_{\text{runner}})$ and $F_{\text{clamp}} = SF \cdot p_{\text{cav}} A_{\text{proj}}$.
>
> **Work**
>
> $A_{\text{proj}} = (8)(105)(35)(1 + 20/100) = 35,280\text{ mm}^2$; $F_{\text{clamp}} = (1.20)(54)(35,280)/1000 = 2,286.1\text{ kN} = 233.1\text{ metric tonnes}$.
>
> **Answer:** $F_clamp = 2,286.1$ kN; $Tonnage = 233.1$ tonnes

> [!question]- Part 2. Find the total shot volume $V_{\text{shot}}$ (in $\text{cm}^3$) and the mold cavity length $L_{\text{mold}}$ along the $105\text{ mm}$ side (in mm).
> **Hint**
>
> $V_{\text{shot}} = n_{\text{cav}} V_{\text{part}}(1 + f_{\text{vol}})$ and $L_{\text{mold}} = L/(1 - S)$.
>
> **Work**
>
> $V_{\text{parts}} = 88.20\text{ cm}^3$, $V_{\text{shot}} = 88.20(1 + 12/100) = 98.78\text{ cm}^3$; $L_{\text{mold}} = 105/(1 - 0.0100) = 106.061\text{ mm}$.
>
> **Answer:** $V_shot = 98.78$ cm^3; $L_mold = 106.061$ mm

### PM1P5

A thermoset phenolic housing has a finished solid volume $V_{\text{part}} = 150\text{ cm}^3$ and cured density $\rho = 1.40\text{ g/cm}^3$. It is compression molded in a semi-positive flash mold requiring a 7% flash allowance by mass, with a total projected cavity-plus-land area $A_p = 24000\text{ mm}^2$ and molding pressure $p_m = 28\text{ MPa}$.

> [!question]- Part 1. Find the required preform charge mass $m_{\text{charge}}$ (in g) and press clamping force $F_{\text{press}}$ (in kN).
> **Hint**
>
> $m_{\text{charge}} = \rho V_{\text{part}}(1 + f_{\text{flash}})$ and $F_{\text{press}} = p_m A_p / 1000$ in kN.
>
> **Work**
>
> $m_{\text{part}} = (1.40)(150) = 210.00\text{ g}$; $m_{\text{charge}} = 210.00(1 + 7/100) = 224.7\text{ g}$; $F_{\text{press}} = (28)(24000)/1000 = 672.0\text{ kN}$.
>
> **Answer:** $m_charge = 224.7$ g; $F_press = 672.0$ kN

### PM1P6

A continuous-fiber polymer-matrix composite is made from $m_f = 680\text{ g}$ of fiber ($\rho_f = 1.80\text{ g/cm}^3$, $E_f = 230\text{ GPa}$) and $m_m = 420\text{ g}$ of resin ($\rho_m = 1.25\text{ g/cm}^3$, $E_m = 3.5\text{ GPa}$). Archimedes testing measures the cured composite density as $\rho_c = 1.529\text{ g/cm}^3$.

> [!question]- Part 1. Find the theoretical void-free density $\rho_{ct}$ (in $\text{g/cm}^3$), fiber volume fraction $V_f$ (in %), and void content $V_v$ (in %).
> **Hint**
>
> $1/\rho_{ct} = W_f/\rho_f + W_m/\rho_m$, $V_f = W_f(\rho_c/\rho_f)$, and $V_v = 1 - V_f - V_m$.
>
> **Work**
>
> $W_f = 0.618$, $W_m = 0.382$; $\rho_{ct} = 1/(0.618/1.80 + 0.382/1.25) = 1.541\text{ g/cm}^3$; $V_f = 0.618(1.529/1.80) = 52.51\%$; $V_v = (1 - 0.5251 - 0.4670)\times 100\% = 0.78\%$.
>
> **Answer:** $rho_ct = 1.541$ g/cm^3; $V_f = 52.51$ %; $V_v = 0.7849$ %

> [!question]- Part 2. Find the longitudinal elastic modulus $E_L$ and transverse modulus $E_T$ (both in GPa) using the Rule of Mixtures.
> **Hint**
>
> $E_L = E_f V_f + E_m V_m$ and $1/E_T = V_f/E_f + V_m/E_m$.
>
> **Work**
>
> $E_L = (230)(0.5251) + (3.5)(0.4670) = 122.4\text{ GPa}$; $E_T = 1/(0.5251/230 + 0.4670/3.5) = 7.37\text{ GPa}$.
>
> **Answer:** $E_L = 122.4$ GPa; $E_T = 7.368$ GPa

### PM1P7

Carbon tow is filament wound onto a cylindrical pressure-vessel mandrel of diameter $D = 320\text{ mm}$ rotating at $N = 55\text{ rpm}$ at a helical winding angle $\alpha = 65.0^\circ$ measured from the longitudinal mandrel axis.

> [!question]- Part 1. Find the mandrel circumferential surface speed $v_{\text{circ}}$ and the required carriage traverse speed $v_{\text{carr}}$ (both in mm/s).
> **Hint**
>
> $v_{\text{circ}} = \pi D N / 60$ and $\tan\alpha = v_{\text{circ}} / v_{\text{carr}}$.
>
> **Work**
>
> $v_{\text{circ}} = \pi(320)(55)/60 = 921.53\text{ mm/s}$; $v_{\text{carr}} = 921.53/\tan(65.0^\circ) = 429.7\text{ mm/s}$.
>
> **Answer:** $v_circ = 921.53$ mm/s; $v_carr = 429.7$ mm/s


## Terms

> [!question]- PM1T1. Melt atomization (water vs. gas atomization)
> Shattering a molten metal stream into fine droplets with high-pressure jets (over $80\%$ of commercial metal powders). Water atomization yields irregular, angular particles with high green strength; gas atomization yields smooth spherical particles with high tap density and flowability.

> [!question]- PM1T2. Green compact and green strength
> A pressed, unsintered powder metallurgy part held together only by mechanical interlocking and cold welding of asperities. Green strength is its handling strength before sintering.

> [!question]- PM1T3. Solid-state sintering
> Heating a green compact to $0.7$ to $0.9\,T_m$ (in Kelvin) in a protective atmosphere without melting the bulk metal, so solid-state diffusion grows necks between particles and reduces total surface free energy.

> [!question]- PM1T4. Impregnation vs. infiltration (PM secondary operations)
> Impregnation forces a non-metallic fluid (oil, grease, or polymer resin) into interconnected pores (for self-lubricating bearings or sealing). Infiltration draws a lower-melting molten metal (such as copper into an iron skeleton) into pores by capillary action to eliminate porosity.

> [!question]- PM1T5. Metal Injection Molding (MIM)
> Compounding very fine spherical metal powder ($5$ to $20\ \mu\text{m}$) with $35$ to $45\text{ vol}\%$ polymer/wax binder, injection molding an oversized shape, debinding, and sintering to $95\%$ to $99\%$ density with $15\%$ to $20\%$ linear shrinkage.

> [!question]- PM1T6. Die swell (Barus effect)
> Expansion of an extruded polymer stream ($D_e/D_d > 1$) upon exiting the die, caused by viscoelastic elastic recovery of polymer chains stretched inside the die capillary.

> [!question]- PM1T7. Parison vs. preform (blow molding)
> A parison is a molten hollow tube extruded directly into a split mold in extrusion blow molding (EBM). A preform is an injection-molded test-tube-like blank with finished neck threads reheated and blown in injection or stretch blow molding (IBM/ISBM).

> [!question]- PM1T8. Reaction Injection Molding (RIM)
> Metering two low-viscosity liquid reactants (typically polyol and isocyanate to form polyurethane) through a high-pressure impingement mixing head into a low-pressure mold ($<1\text{ MPa}$) where they polymerize and cross-link in situ.

> [!question]- PM1T9. Vacuum-Assisted Resin Transfer Molding (VARTM)
> A closed-mold composite infusion process using one rigid lower tool and a flexible upper vacuum bag so atmospheric pressure ($1\text{ atm}$) draws low-viscosity resin through a dry fiber preform, achieving $V_f \approx 55\%$ to $65\%$ on huge parts like wind turbine blades.

> [!question]- PM1T10. Pultrusion and B-stage prepreg
> Pultrusion pulls continuous resin-wetted fibers under tension through a heated steel curing die to form constant cross-sections ($V_f \approx 60\%$ to $75\%$). A prepreg is fiber fabric or tape pre-impregnated with partially cured, tacky B-stage epoxy resin stored frozen until lay-up.


## Theory check

> [!question]- PM1C1. How does sieve mesh number relate to particle size, and what does $-100/+325$ mesh mean?
> Higher mesh number means finer particles ($100\text{ mesh} \approx 149\ \mu\text{m}$ vs. $325\text{ mesh} \approx 44\ \mu\text{m}$). The notation $-100/+325$ mesh means particles fine enough to pass through a $100$-mesh sieve but retained on a $325$-mesh sieve.

> [!question]- PM1C2. Where is the lowest green density located in single-action vs. double-action die compaction, and why?
> Die-wall friction causes axial pressure to drop away from a moving punch. Single-action pressing has lowest density at the bottom corner (limiting $H_f/D \le 1.5$ to $2.0$); double-action pressing compresses from both ends and shifts the minimum-density neutral zone to mid-height ($z = H_f/2$).

> [!question]- PM1C3. Compare Cold Isostatic Pressing (CIP) and Hot Isostatic Pressing (HIP).
> CIP seals powder in a flexible elastomeric mold under room-temperature hydraulic pressure ($400$ to $1000\text{ MPa}$) to eliminate die-wall friction and form uniform green preforms prior to sintering. HIP applies high inert-gas pressure ($100$ to $300\text{ MPa}$) and high temperature simultaneously to reach $100\%$ theoretical density.

> [!question]- PM1C4. Name the three stages of a continuous sintering furnace and the risk of rushing Stage 1.
> The three stages are (1) Burnoff/purge ($300$ to $600\ ^\circ\text{C}$) to volatilize lubricants and binders, (2) High-temperature hold ($0.7$ to $0.9\,T_m$) in a controlled atmosphere for diffusion bonding, and (3) Controlled cooling under protective gas. Heating too fast in Stage 1 traps vaporizing lubricant and causes blistering or cracking.

> [!question]- PM1C5. Contrast the thermal behavior of thermoplastics and thermosets, and name two ways to reduce polymer die swell.
> Thermoplastics have linear or branched chains that soften above $T_g$ or $T_m$ and can be remelted repeatedly, whereas thermosets form irreversible covalent cross-links and char on reheating. Die swell is reduced by lengthening the die land $L_d$ (allowing elastic relaxation) or lowering shear rate / raising melt temperature.

> [!question]- PM1C6. Diagnose flash, short shot, and sink marks in injection molding with one primary fix for each.
> Flash is a parting-line fin caused by cavity force exceeding clamping force (raise clamp tonnage or lower pressure). Short shot is an incomplete fill (raise shot size, melt temp, or injection pressure). Sink marks are depressions over thick sections from under-packing after gate freeze-off (raise hold pressure/time or keep walls uniform).

> [!question]- PM1C7. How does rotational molding form hollow plastic tanks without centrifugal force, and why is transfer molding preferred over compression molding for metal inserts?
> Rotational molding turns a heated mold slowly ($4$ to $20\text{ rpm}$) about two perpendicular axes so gravity tumbles powder onto the hot wall with zero internal pressure. Transfer molding closes the mold before injecting melted thermoset from a transfer pot, preventing delicate metal pins or inserts from being swept out of position.

> [!question]- PM1C8. Why does prepreg autoclave curing combine vacuum inside the bag with external gas pressure ($0.5$ to $0.8\text{ MPa}$), and what happens to composite strength when voids increase?
> Vacuum alone supplies at most $1\text{ atm}$ and cannot stop trapped moisture or volatiles from expanding into bubbles at cure temperature; external autoclave pressure compresses bubbles to keep $V_v < 1\%$. Every $1\%$ rise in void content cuts interlaminar shear and compressive strength by roughly $5\%$ to $10\%$.
