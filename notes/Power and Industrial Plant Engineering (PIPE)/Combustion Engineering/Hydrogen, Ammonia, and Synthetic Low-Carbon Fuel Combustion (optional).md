---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Combustion & flue gas analysis"
subtopic:
  - "Combustion chemistry & air requirements"
  - "Combustion products & pollution"
  - "Ignition & burning"
  - "Gaseous fuels"
concepts:
  - hydrogen-combustion
  - flashback-and-quenching-distance
  - wobbe-index-blending
  - micromix-burner
  - ammonia-combustion
  - fuel-nox-and-rql-staging
  - partial-ammonia-cracking
  - coal-ammonia-co-firing
  - power-to-x-efuels
  - methanol-and-dme-combustion
  - fischer-tropsch-saf-astm-d7566
  - flue-gas-dew-point-and-radiation-shift
  - hydrogen-embrittlement-asme-b31-12
  - nfpa-2-and-ammonia-safety
sources:
  - "Turns, An Introduction to Combustion: Concepts and Applications, 3rd ed. (Ch. 2, 8, 15)"
  - "Glassman, Yetter & Glumac, Combustion, 5th ed. (Ch. 4, 8)"
  - "Kobayashi et al., Science and technology of ammonia combustion, Proc. Combust. Inst. 37 (2019), pp. 109-133"
  - "Valera-Medina et al., Ammonia for power, Prog. Energy Combust. Sci. 69 (2018), pp. 63-102"
  - "ASME B31.12 (Hydrogen Piping and Pipelines) and NFPA 2 (Hydrogen Technologies Code)"
  - "ASTM D7566 (Standard Specification for Aviation Turbine Fuel Containing Synthesized Hydrocarbons)"
  - "Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control (Prerequisite Pack)"
status: unread
board-subject: PIPE
tags:
  - me-review
  - pipe
  - combustion-engineering
  - reading-pack
  - optional
needs:
  - "[[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]]"
---

# Hydrogen, Ammonia, and Synthetic Low-Carbon Fuel Combustion (optional)

> [!abstract] Overview
> Replacing natural gas, fuel oil, or coal with zero-carbon molecules ($\text{H}_2$ and $\text{NH}_3$) or carbon-neutral synthetic e-fuels ($\text{CH}_3\text{OH}$, $\text{DME}$, and Fischer-Tropsch drop-in liquids) alters flame speed, ignition energy, radiant heat transfer, flue-gas moisture, and pollutant kinetics inside industrial burners and utility boilers. This optional pack extends conventional burner and emission-control engineering from [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]] to low-carbon fuels, covering volumetric-versus-energy blending arithmetic, flashback and blowout margins, Rich-Quench-Lean ammonia staging, Power-to-X liquid fuels, materials codes, and plant integration.

**Sources.** Drawn from Turns (*An Introduction to Combustion*, 3rd ed., Chapters 2, 8, and 15), Glassman, Yetter, and Glumac (*Combustion*, 5th ed., Chapters 4 and 8), Kobayashi et al. (*Proceedings of the Combustion Institute*, Vol. 37, 2019, pp. 109 to 133), Valera-Medina et al. (*Progress in Energy and Combustion Science*, Vol. 69, 2018, pp. 63 to 102), ASME B31.12 (*Hydrogen Piping and Pipelines*), NFPA 2 (*Hydrogen Technologies Code*), ASTM D7566 (*Aviation Turbine Fuel Containing Synthesized Hydrocarbons*), and the prerequisite pack [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]].

**How to read this pack.** Read Section 1 to compare the governing combustion properties of low-carbon fuels against methane and diesel. Read Sections 2 and 3 for the opposite burner-design challenges of hydrogen (flashback and thermal $\text{NO}_x$) and ammonia (blowout and fuel $\text{NO}_x$). Section 4 covers synthetic liquid and liquefiable e-fuels, Section 5 covers furnace heat-transfer shifts, dew points, and piping safety codes, and Section 6 ties these fuels into power plants and heavy industry. Work through all six numbered examples with a calculator, check your reasoning in Section 7, and use the Board-Exam Solving Guide for rapid quantitative problem solving.

**Assumed background.** You should already be familiar with industrial burner stabilization, nozzle-mix versus premix burners, orifice flow, Wobbe Index, pulverized-coal firing, thermal versus fuel $\text{NO}_x$, and SCR/SNCR cleanup from [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]], as well as dry/wet flue-gas stoichiometry and heating values from [[Combustion and Flue Gas Analysis]]. Related plant context appears in [[Fuels and Their Properties]], [[Steam Generators (Boilers)]], and [[Major Process Industries and Industrial Plants]].

---

## 1. Why low-carbon fuels break conventional burner design

Pipe pure hydrogen into a premix natural-gas burner built for methane, and the flame snaps backward through the gas ports into the mixing manifold within milliseconds. Pipe pure ammonia into the same burner, and the flame lifts off the nozzle and blows out immediately. Conventional industrial burners and gas-turbine combustors are engineered around a narrow kinetic band shared by methane, propane, and vaporized petroleum distillates: laminar burning velocities near $0.38$ to $0.45\text{ m/s}$, moderate ignition energies near $0.25\text{ mJ}$, and adiabatic flame temperatures around $1{,}950$ to $2{,}000\ ^\circ\text{C}$. Zero-carbon fuels sit at opposite extremes of that band.

![[ce-lcf-01-fuel-property-envelope.webp|560]]
*Figure 1. (A) Laminar burning velocity $S_L$ versus equivalence ratio $\phi$ at $298\text{ K}$ and $1\text{ atm}$ for hydrogen, methanol, methane, and ammonia on a logarithmic scale (after Turns, 3rd ed.; Kobayashi et al., 2019). (B) Gravimetric versus volumetric lower heating value map comparing conventional hydrocarbons against compressed, cryogenic, and liquid low-carbon energy carriers.*

Four physical shifts govern every low-carbon fuel retrofit:

1. **Flame speed and stability limits (Figure 1A).** Hydrogen reaches a peak laminar burning velocity of $S_L \approx 2.91\text{ m/s}$ (nearly $8\times$ faster than methane), which creates severe **flashback** risk in premixed passages. Ammonia peaks at $S_L \approx 0.07\text{ m/s}$ (roughly one-fifth of methane), so flames suffer **lift-off and blowout** unless swirl, preheat, or a pilot fuel anchors ignition.
2. **Energy density and storage volume (Figure 1B).** Hydrogen carries the highest gravimetric energy of any chemical fuel ($\text{LHV} = 120.0\text{ MJ/kg}$), yet its low molecular mass ($2.016\text{ kg/kmol}$) yields a volumetric gas heating value only $30\%$ that of methane ($10.79$ vs. $35.80\text{ MJ/Nm}^3$ at $0\ ^\circ\text{C}$). Even cryogenic liquid hydrogen at $-253\ ^\circ\text{C}$ holds $8.50\text{ MJ/L}$, less than one-quarter the volumetric energy of diesel ($36.0\text{ MJ/L}$).
3. **Emission chemistry.** Removing carbon eliminates $\text{CO}_2$, $\text{CO}$, and soot at the stack, yet neither $\text{H}_2$ nor $\text{NH}_3$ is automatically low-$\text{NO}_x$. Hydrogen raises peak flame temperature by roughly $150\ ^\circ\text{C}$ above methane and accelerates **thermal $\text{NO}_x$**. Ammonia carries $82.2\%$ nitrogen by mass and generates severe **fuel $\text{NO}_x$** along with potential $\text{N}_2\text{O}$ and toxic unburned $\text{NH}_3$ slip.
4. **Radiative and condensing behavior.** Carbon-free flames contain no glowing soot particles and no $\text{CO}_2$ radiation bands, lowering furnace wall radiation while raising flue-gas water vapor concentration above $28\%$ to $32\%$ by volume.

| Property (at $298\text{ K}$, $1\text{ atm}$ unless noted) | Methane ($\text{CH}_4$) | Hydrogen ($\text{H}_2$) | Ammonia ($\text{NH}_3$) | Methanol ($\text{CH}_3\text{OH}$) | DME ($\text{CH}_3\text{OCH}_3$) | Diesel / FT-Diesel |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Molar mass $M$ ($\text{kg/kmol}$)** | $16.043$ | $2.016$ | $17.031$ | $32.042$ | $46.069$ | $\sim 170$ to $200$ |
| **Boiling point at $1\text{ atm}$ ($^\circ\text{C}$)** | $-161.5$ | $-252.9$ | $-33.4$ | $+64.7$ | $-24.8$ | $+180$ to $+360$ |
| **Gravimetric $\text{LHV}$ ($\text{MJ/kg}$)** | $50.02$ | $119.96$ | $18.60$ | $19.92$ | $28.80$ | $42.8$ / $44.0$ |
| **Gravimetric $\text{HHV}$ ($\text{MJ/kg}$)** | $55.50$ | $141.80$ | $22.50$ | $22.70$ | $31.70$ | $45.6$ |
| **Gas $\text{LHV}_v$ at $0\ ^\circ\text{C}$ ($\text{MJ/Nm}^3$)** | $35.80$ | $10.79$ | $14.13$ | (liquid) | (liq. $0.6\text{ MPa}$) | (liquid) |
| **Liquid $\text{LHV}_v$ ($\text{MJ/L}$)** | $21.1$ (LNG) | $8.50$ ($\text{LH}_2$) | $11.35$ ($1\text{ MPa}$) | $15.78$ | $19.21$ | $36.0$ |
| **Stoichiometric $(A/F)_t$ ($\text{kg/kg}$)** | $17.12$ | $34.06$ | $6.05$ | $6.43$ | $8.94$ | $\sim 14.5$ |
| **Adiabatic flame temp. $T_{\text{ad}}$ ($^\circ\text{C}$)** | $1{,}950$ | $2{,}110$ | $1{,}800$ | $1{,}870$ | $1{,}970$ | $\sim 2{,}000$ |
| **Max laminar flame speed $S_L$ ($\text{m/s}$)** | $0.38$ | $2.91$ | $0.07$ | $0.50$ | $0.43$ | $\sim 0.40$ (vapor) |
| **Flammability limits in air (% vol)** | $5.0$ to $15.0$ | $4.0$ to $75.0$ | $15.0$ to $28.0$ | $6.7$ to $36.0$ | $3.4$ to $18.6$ | $0.6$ to $7.5$ |
| **Min. ignition energy, MIE ($\text{mJ}$)** | $0.28$ | $0.017$ | $8.0$ | $0.14$ | $0.29$ | $\sim 0.25$ |
| **Auto-ignition temp. ($^\circ\text{C}$)** | $630$ | $520$ to $585$ | $650$ | $465$ | $235$ to $350$ | $210$ to $250$ |

*(Compiled from Turns, 3rd ed.; Glassman et al., 5th ed.; Kobayashi et al., 2019; NIST Chemistry WebBook.)*

> [!info] Equivalence Ratio ($\phi$) and Excess Air
> **Equivalence ratio** is the ratio of actual fuel-to-air ratio to stoichiometric fuel-to-air ratio:
> $$ \phi = \frac{(F/A)_{\text{act}}}{(F/A)_{\text{st}}} = \frac{(A/F)_{\text{st}}}{(A/F)_{\text{act}}} = \frac{1}{1 + \text{EA}} $$
> where $\text{EA}$ is fractional excess air. Fuel-lean combustion has $\phi < 1$ ($\text{EA} > 0$); stoichiometric combustion has $\phi = 1$; fuel-rich combustion has $\phi > 1$.
>
> *(Turns, 3rd ed., Ch. 2)*

> [!tip] Quick fact
> Memorize the three headline laminar flame speeds at ambient conditions: **$\text{H}_2 \approx 2.9\text{ m/s}$**, **$\text{CH}_4 \approx 0.38\text{ m/s}$**, and **$\text{NH}_3 \approx 0.07\text{ m/s}$**. Hydrogen burns roughly **$8\times$ faster** than methane, whereas ammonia burns roughly **$5.4\times$ slower** than methane and requires nearly **$470\times$ more ignition energy** than hydrogen ($8.0\text{ mJ}$ vs. $0.017\text{ mJ}$).

> [!example] Worked Example 1: Energy Share, $\text{CO}_2$ Reduction, and Wet Flue Gas for a $50\%$ Volume $\text{H}_2/\text{CH}_4$ Blend
> An industrial boiler converts from pure methane ($\text{CH}_4$, $M = 16.043\text{ kg/kmol}$, $\text{LHV} = 50{,}020\text{ kJ/kg}$) to a $50\%$ $\text{H}_2$ / $50\%$ $\text{CH}_4$ blend by volume ($\text{H}_2$: $M = 2.016\text{ kg/kmol}$, $\text{LHV} = 119{,}960\text{ kJ/kg}$). The burner maintains the same thermal input ($\text{LHV}$ basis) and operates at $10\%$ excess air ($\text{O}_2 + 3.76\text{N}_2$). Determine: (a) the hydrogen energy share and the true percentage reduction in stack $\text{CO}_2$ emissions per $\text{GJ}$ of heat input, (b) the blend stoichiometric mass air-fuel ratio $(A/F)_t$, and (c) the wet flue-gas water vapor mole fraction $y_{\text{H}_2\text{O}}$.
>
> **Basis.** $1\text{ kmol}$ of fuel gas blend ($0.50\text{ kmol }\text{H}_2 + 0.50\text{ kmol }\text{CH}_4$); ideal-gas molar volume equivalence; $M_{\text{air per O}_2} = 31.999 + 3.76(28.013) = 137.33\text{ kg/kmol O}_2$; $M_{\text{CO}_2} = 44.010\text{ kg/kmol}$.
>
> **Solution.**
> 1. Compute molar lower heating values and the blend molar LHV:
> $$ \overline{\text{LHV}}_{\text{H}_2} = (119{,}960\text{ kJ/kg})(2.016\text{ kg/kmol}) = 241{,}839\text{ kJ/kmol} $$
> $$ \overline{\text{LHV}}_{\text{CH}_4} = (50{,}020\text{ kJ/kg})(16.043\text{ kg/kmol}) = 802{,}471\text{ kJ/kmol} $$
> $$ \overline{\text{LHV}}_{\text{blend}} = 0.50(241{,}839) + 0.50(802{,}471) = 522{,}155\text{ kJ/kmol} $$
> 2. Compute the hydrogen energy share and stack $\text{CO}_2$ intensities:
> $$ e_{\text{H}_2} = \frac{0.50(241{,}839)}{522{,}155} = 0.2316 = 23.16\% $$
> $$ \text{CI}_{\text{CH}_4} = \frac{44.010\text{ kg CO}_2}{0.802471\text{ GJ}} = 54.84\text{ kg CO}_2\text{/GJ}_{\text{LHV}} $$
> $$ \text{CI}_{\text{blend}} = \frac{0.50(44.010\text{ kg CO}_2)}{0.522155\text{ GJ}} = 42.14\text{ kg CO}_2\text{/GJ}_{\text{LHV}} $$
> $$ \text{CO}_2\text{ reduction} = \left(1 - \frac{42.14}{54.84}\right)\times 100\% = 23.16\% $$
> Notice that because $\text{H}_2$ contributes zero carbon, the fractional $\text{CO}_2$ reduction at constant heat input equals the **hydrogen energy share**, never the volume share.
> 3. Compute stoichiometric oxygen and mass air-fuel ratio:
> $$ \text{O}_{2,\text{st}} = 0.50(0.5) + 0.50(2.0) = 1.25\text{ kmol O}_2\text{/kmol fuel} $$
> $$ M_{\text{blend}} = 0.50(2.016) + 0.50(16.043) = 9.0295\text{ kg/kmol} $$
> $$ (A/F)_t = \frac{1.25\text{ kmol O}_2 \times 137.33\text{ kg air/kmol O}_2}{9.0295\text{ kg fuel}} = 19.01\text{ kg air/kg fuel} $$
> 4. Balance wet combustion products at $10\%$ excess air ($\text{O}_{2,\text{sup}} = 1.10 \times 1.25 = 1.375\text{ kmol}$):
> $$ n_{\text{CO}_2} = 0.500\text{ kmol}, \quad n_{\text{H}_2\text{O}} = 0.50(1) + 0.50(2) = 1.500\text{ kmol} $$
> $$ n_{\text{O}_2,\text{ex}} = 0.10(1.25) = 0.125\text{ kmol}, \quad n_{\text{N}_2} = 1.375(3.76) = 5.170\text{ kmol} $$
> $$ n_{\text{tot,wet}} = 0.500 + 1.500 + 0.125 + 5.170 = 7.295\text{ kmol} $$
> $$ y_{\text{H}_2\text{O}} = \frac{1.500}{7.295} = 0.2056 = 20.56\% $$
>
> > [!success] Answer
> > (a) Hydrogen supplies $23.16\%$ of thermal energy and cuts stack $\text{CO}_2$ by **$23.16\%$** (from $54.84$ to $42.14\text{ kg CO}_2\text{/GJ}_{\text{LHV}}$); (b) $(A/F)_t = 19.01\text{ kg air/kg fuel}$; (c) wet flue-gas moisture $y_{\text{H}_2\text{O}} = 20.56\%$ by volume.

---

## 2. Hydrogen ($\text{H}_2$) combustion physics, flashback, and burner retrofits

Inside an industrial gas burner or gas-turbine fuel nozzle, hydrogen alters fluid dynamics and flame structure simultaneously. Because $\text{H}_2$ is the lightest molecule in nature, its mass diffusivity in air is roughly four times higher than its thermal diffusivity. That gives lean hydrogen-air mixtures a **Lewis number** $\text{Le} = \alpha / D < 1$ (roughly $0.3$ to $0.5$), causing the flame front to wrinkle into cellular cusps that burn locally faster and hotter than a flat laminar sheet. Coupled with its $2.91\text{ m/s}$ peak laminar flame speed and a tiny **quenching distance** ($d_q \approx 0.64\text{ mm}$ vs. $2.0\text{ mm}$ for methane), a hydrogen flame can propagate right through standard flame-arrestor meshes and burner ports that easily stop methane.

![[ce-lcf-02-h2-blend-wobbe-co2.webp|560]]
*Figure 2. (A) Nonlinear relationship between $\text{H}_2$ volume fraction in an $\text{H}_2/\text{CH}_4$ blend and true thermal energy share (which equals stack $\text{CO}_2$ reduction). (B) Wobbe Index (LHV basis at $0\ ^\circ\text{C}$) versus volumetric fuel flow multiplier at constant burner thermal input.*

### 2.1 Volumetric blending, Wobbe Index, and orifice hydraulics

Two traps catch engineers who evaluate hydrogen retrofits on existing natural-gas hardware (Figure 2):

1. **The volumetric-versus-energy decarbonization trap (Figure 2A).** Because $\overline{\text{LHV}}_{\text{H}_2} / \overline{\text{LHV}}_{\text{CH}_4} = 241.8 / 802.5 = 0.301$, blending hydrogen by volume yields far smaller $\text{CO}_2$ cuts than the headline percentage suggests: $30\%$ vol $\text{H}_2$ cuts $\text{CO}_2$ by only $11.4\%$, $50\%$ vol cuts $\text{CO}_2$ by $23.2\%$, and $80\%$ vol cuts $\text{CO}_2$ by $54.6\%$. Achieving deep decarbonization requires pushing past $80\%$ to $100\%$ $\text{H}_2$ by volume.
2. **The Wobbe Index illusion (Figure 2B).** From [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]] (Section 3), fuel interchangeability through a fixed orifice at fixed supply pressure depends on the **Wobbe Index**:
$$ W_I = \frac{\text{HV}_v}{\sqrt{\text{SG}}} $$
Because hydrogen's volumetric heating value drops by a factor of $3.32$ while its specific gravity drops by a factor of $7.96$ ($\text{SG}_{\text{H}_2} = 0.0696$ vs. $\text{SG}_{\text{CH}_4} = 0.5539$), the square root of $\text{SG}$ nearly cancels the drop in $\text{HV}_v$. As a result, pure hydrogen's LHV Wobbe Index ($40.90\text{ MJ/Nm}^3$) sits within $15\%$ of pure methane's ($48.11\text{ MJ/Nm}^3$) and dips to a minimum of $38.55\text{ MJ/Nm}^3$ near $86\%$ vol $\text{H}_2$. On paper, the fuels look almost interchangeable. In the actual burner pipe, however, constant thermal input at $100\%$ $\text{H}_2$ forces **$3.32\times$ the volumetric gas flow** through the fuel train, valves, and ports. Jet velocity more than triples, and flashback and thermo-acoustic margins shrink sharply.

> [!info] Flashback Mechanisms in Hydrogen Burners
> **Boundary-layer flashback** happens when the flame propagates upstream along the slow-moving fluid near the wall of a premixing tube where local gas velocity falls below the flame speed. **Core-flow flashback** occurs when turbulent flame speed exceeds the bulk axial velocity in the center of the duct, and **combustion-induced vortex breakdown (CIVB)** happens in swirl burners when heat release alters the central recirculation bubble and pulls the flame back into the nozzle throat.
>
> *(Turns, 3rd ed., Ch. 8; ASME gas-turbine combustion literature)*

> [!tip] Quick fact
> Pure hydrogen burns with a **nearly invisible pale-blue/ultraviolet flame** in daylight because it produces no incandescent carbon soot and no $\text{CH}^*$ chemiluminescence. Standard infrared (IR) or visible-light flame scanners used on oil and coal boilers can fail to see a pure $\text{H}_2$ flame; hydrogen burners require **ultraviolet (UV) flame scanners** tuned to the $\text{OH}^*$ emission band near $308\text{ nm}$.

### 2.2 Thermal $\text{NO}_x$ penalty and hydrogen burner hardware

Because hydrogen has a higher adiabatic flame temperature ($2{,}110\ ^\circ\text{C}$ vs. $1{,}950\ ^\circ\text{C}$ for methane) and faster radical formation ($\text{O}$, $\text{H}$, $\text{OH}$), firing hydrogen in a conventional diffusion burner increases **thermal $\text{NO}_x$** via the Zeldovich mechanism ([[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]], Section 6.1). Controlling both flashback and $\text{NO}_x$ drives three proven hardware strategies:

- **Non-premixed (nozzle-mix) and micromix burners:** Splitting fuel and air into dozens or hundreds of tiny cross-flow jets produces very short micro-flames (millisecond residence time). Because fuel and air do not premix upstream, flashback is eliminated, and short residence time at peak temperature suppresses thermal $\text{NO}_x$.
- **Flue-gas recirculation (FGR) and water/steam dilution:** Injecting $15\%$ to $25\%$ cooled flue gas or steam into the combustion zone lowers peak flame temperature below the $1{,}500\ ^\circ\text{C}$ thermal-$\text{NO}_x$ threshold, though excessive dilution raises fan power or water consumption.
- **High-velocity dry low-$\text{NO}_x$ (DLN) axial staging:** Modern $\text{H}_2$-capable gas turbines maintain high axial nozzle velocities to outrun boundary-layer flashback up to $30\%$ to $50\%$ vol $\text{H}_2$ in premix mode, transitioning to micromix or diffusion-with-dilution designs for $100\%$ $\text{H}_2$.

> [!example] Worked Example 2: Hydrogen-Methane Retrofit Sizing for a $5.0\text{ MW}$ Industrial Gas Burner
> A nozzle-mix industrial boiler burner rated at $\dot{Q}_{\text{in}} = 5.0\text{ MW}$ ($\text{LHV}$ basis) is originally sized for pure methane ($\text{CH}_4$) at manifold temperature $25\ ^\circ\text{C}$, manifold gauge pressure $15\text{ kPa}$ above an atmospheric furnace ($P_{\text{up}} = 116.325\text{ kPa}$ abs, $\Delta P = 15\text{ kPa}$), and orifice discharge coefficient $C_d = 0.78$. The plant plans to retrofit the burner first to $30\%$ vol $\text{H}_2$ and later to $100\%$ $\text{H}_2$ at the same $5.0\text{ MW}$ thermal input. Using the subsonic orifice relation $\dot{m}_g = C_d A_{\text{orif}} \sqrt{2 \rho_{\text{up}} \Delta P}$, calculate for $0\%$, $30\%$, and $100\%$ $\text{H}_2$: (a) normal volumetric flow rate ($\text{Nm}^3\text{/h}$ at $0\ ^\circ\text{C}$), (b) LHV Wobbe Index, (c) required orifice area $A_{\text{req}}$ to hold $\Delta P = 15\text{ kPa}$, and (d) required supply $\Delta P$ and orifice jet velocity if the existing $\text{CH}_4$ orifice is left unchanged.
>
> **Basis.** $V_m(0\ ^\circ\text{C}) = 22.414\text{ Nm}^3\text{/kmol}$; $R_u = 8.3145\text{ kJ/(kmol}\cdot\text{K)}$; $M_{\text{air}} = 28.965\text{ kg/kmol}$; $\text{LHV}_{\text{CH}_4} = 50{,}020\text{ kJ/kg}$, $\text{LHV}_{\text{H}_2} = 119{,}960\text{ kJ/kg}$.
>
> **Solution.**
> 1. **Baseline $0\%$ $\text{H}_2$ (pure $\text{CH}_4$, $M = 16.043$, $\text{SG} = 0.5539$):**
> $$ \dot{m}_{g,0} = \frac{5{,}000\text{ kW}}{50{,}020\text{ kJ/kg}} = 0.09996\text{ kg/s} $$
> $$ \dot{V}_{N,0} = \left(\frac{0.09996}{16.043}\right)(22.414)(3{,}600) = 502.8\text{ Nm}^3\text{/h} $$
> $$ W_{I,0} = \frac{802.47 / 22.414}{\sqrt{0.5539}} = \frac{35.80}{0.7442} = 48.11\text{ MJ/Nm}^3 $$
> $$ \rho_{\text{up},0} = \frac{116.325}{(8.3145/16.043)(298.15)} = 0.7528\text{ kg/m}^3 $$
> $$ A_{\text{req},0} = \frac{0.09996}{0.78 \sqrt{2(0.7528)(15{,}000)}} = 8.528 \times 10^{-4}\text{ m}^2 = 852.8\text{ mm}^2 $$
> $$ v_{\text{jet},0} = \frac{\dot{m}_{g,0}/\rho_{\text{up},0}}{A_{\text{req},0}} = \frac{0.1328}{8.528 \times 10^{-4}} = 155.7\text{ m/s} $$
> 2. **$30\%$ vol $\text{H}_2$ ($M = 0.30(2.016) + 0.70(16.043) = 11.835$, $\text{SG} = 0.4086$):**
> $$ \overline{\text{LHV}}_{30} = 0.30(241{,}839) + 0.70(802{,}471) = 634{,}281\text{ kJ/kmol}, \quad \text{LHV}_{30} = \frac{634{,}281}{11.835} = 53{,}594\text{ kJ/kg} $$
> $$ \dot{m}_{g,30} = \frac{5{,}000}{53{,}594} = 0.09329\text{ kg/s}, \quad \dot{V}_{N,30} = \left(\frac{0.09329}{11.835}\right)(22.414)(3{,}600) = 636.1\text{ Nm}^3\text{/h} $$
> $$ W_{I,30} = \frac{634.28 / 22.414}{\sqrt{0.4086}} = 44.27\text{ MJ/Nm}^3, \quad \rho_{\text{up},30} = 0.5554\text{ kg/m}^3 $$
> $$ A_{\text{req},30} = \frac{0.09329}{0.78\sqrt{2(0.5554)(15{,}000)}} = 926.6\text{ mm}^2 $$
> On the existing $852.8\text{ mm}^2$ orifice: $\Delta P_{\text{exist}} = 15.0 (926.6 / 852.8)^2 = 17.71\text{ kPa}$, and $v_{\text{exist}} = (0.09329/0.5554)/(8.528\times 10^{-4}) = 197.0\text{ m/s}$.
> 3. **$100\%$ $\text{H}_2$ ($M = 2.016$, $\text{SG} = 0.0696$):**
> $$ \dot{m}_{g,100} = \frac{5{,}000}{119{,}960} = 0.04168\text{ kg/s}, \quad \dot{V}_{N,100} = \left(\frac{0.04168}{2.016}\right)(22.414)(3{,}600) = 1{,}668.3\text{ Nm}^3\text{/h} $$
> $$ W_{I,100} = \frac{10.79}{\sqrt{0.0696}} = 40.90\text{ MJ/Nm}^3, \quad \rho_{\text{up},100} = 0.09461\text{ kg/m}^3 $$
> $$ A_{\text{req},100} = \frac{0.04168}{0.78\sqrt{2(0.09461)(15{,}000)}} = 1{,}003.1\text{ mm}^2 $$
> On the existing $852.8\text{ mm}^2$ orifice: $\Delta P_{\text{exist}} = 15.0 (1{,}003.1 / 852.8)^2 = 20.75\text{ kPa}$, and $v_{\text{exist}} = (0.04168/0.09461)/(8.528\times 10^{-4}) = 516.7\text{ m/s}$ (still subsonic because the speed of sound in $\text{H}_2$ at $25\ ^\circ\text{C}$ is $c = \sqrt{1.41 \times 4{,}124 \times 298.15} \approx 1{,}317\text{ m/s}$, so $\text{Ma} = 0.39$).
>
> > [!success] Answer
> > At $0\%$ $\text{H}_2$: $\dot{V}_N = 502.8\text{ Nm}^3\text{/h}$, $W_I = 48.11\text{ MJ/Nm}^3$, $A_{\text{req}} = 852.8\text{ mm}^2$, $v = 155.7\text{ m/s}$. At $30\%$ $\text{H}_2$: $\dot{V}_N = 636.1\text{ Nm}^3\text{/h}$, $W_I = 44.27\text{ MJ/Nm}^3$, $A_{\text{req}} = 926.6\text{ mm}^2$ ($\Delta P = 17.71\text{ kPa}$, $v = 197.0\text{ m/s}$ on existing ports). At $100\%$ $\text{H}_2$: $\dot{V}_N = 1{,}668.3\text{ Nm}^3\text{/h}$ ($3.32\times$ volume), $W_I = 40.90\text{ MJ/Nm}^3$, $A_{\text{req}} = 1{,}003.1\text{ mm}^2$ ($\Delta P = 20.75\text{ kPa}$, $v = 516.7\text{ m/s}$ on existing ports).

---

## 3. Ammonia ($\text{NH}_3$) combustion, fuel-$\text{NO}_x$ kinetics, and co-firing

Walk past a utility ammonia storage sphere and it resembles a standard LPG bullet tank. Unlike hydrogen, which requires $70\text{ MPa}$ compression or $-253\ ^\circ\text{C}$ cryogenics, anhydrous ammonia liquefies at just **$0.86$ to $1.0\text{ MPa}$ at $20$ to $25\ ^\circ\text{C}$** (or $-33.4\ ^\circ\text{C}$ at atmospheric pressure) and carries $17.8\%$ hydrogen by mass. Liquid $\text{NH}_3$ therefore stores roughly $1.34\times$ more volumetric energy than liquid $\text{H}_2$ ($11.35$ vs. $8.50\text{ MJ/L}$). That storage advantage makes ammonia a leading long-distance zero-carbon energy carrier for shipping and thermal power plants. Inside the combustor, however, ammonia resists ignition and generates heavy fuel $\text{NO}_x$.

Complete stoichiometric oxidation of ammonia produces only nitrogen and steam:

$$ 4\text{NH}_3 + 3\text{O}_2 \longrightarrow 2\text{N}_2 + 6\text{H}_2\text{O} \qquad (\text{LHV} = 18.60\text{ MJ/kg}) $$

In air ($\text{O}_2 + 3.76\text{N}_2$), $1\text{ kmol }\text{NH}_3$ requires $0.75\text{ kmol O}_2$ and yields $0.5 + 0.75(3.76) = 3.32\text{ kmol N}_2$ plus $1.50\text{ kmol H}_2\text{O}$. The stoichiometric air-fuel ratio is therefore low at $(A/F)_t = 6.05\text{ kg air/kg NH}_3$.

![[ce-lcf-03-ammonia-rql-nox.webp|560]]
*Figure 3. (A) Representative dry exhaust concentrations of fuel $\text{NO}_x$, unburned $\text{NH}_3$ slip, and $\text{N}_2\text{O}$ versus primary-zone equivalence ratio $\phi$ for ammonia-air combustion (after Kobayashi et al., 2019). (B) Rich-Quench-Lean (RQL) two-stage ammonia combustor coupled with an upstream partial catalytic cracker.*

### 3.1 Fuel-$\text{NO}_x$, $\text{N}_2\text{O}$, and unburned $\text{NH}_3$ kinetics

Unlike hydrocarbon flames where $\text{NO}_x$ comes largely from atmospheric $\text{N}_2$ at high temperature, ammonia's flame temperature is relatively cool ($1{,}800\ ^\circ\text{C}$), so thermal $\text{NO}_x$ is minor. Instead, **fuel $\text{NO}_x$** dominates (Kobayashi et al., 2019). As $\text{NH}_3$ strips hydrogen atoms into $\text{NH}_2$, $\text{NH}$, and $\text{N}$ radicals, two competing reaction paths decide the exhaust chemistry:

- **Lean conditions ($\phi < 1.0$, abundant $\text{O}$ and $\text{OH}$):** $\text{NH}_i$ radicals oxidize through nitroxyl ($\text{HNO}$) into $\text{NO}$, pushing single-stage lean $\text{NH}_3$ flames to **$2{,}000$ to $4{,}000\text{ ppm}$ $\text{NO}_x$** (Figure 3A). If the mixture becomes too lean and cold ($\phi < 0.75$), incomplete oxidation forms **nitrous oxide ($\text{N}_2\text{O}$)**, a greenhouse gas with a 100-year Global Warming Potential of **$273\times \text{CO}_2$** (IPCC AR6) that can erase the climate benefit of carbon-free fuel.
- **Rich conditions ($\phi \approx 1.1$ to $1.2$, oxygen-starved):** Excess $\text{NH}_2$ radicals attack $\text{NO}$ directly via $\text{NH}_2 + \text{NO} \to \text{N}_2 + \text{H}_2\text{O}$ (the same chemistry that powers SNCR in [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]], Section 6.1). Fuel $\text{NO}_x$ plummets by more than an order of magnitude, while unreacted $\text{NH}_3$ and $\text{H}_2$ begin to rise.

> [!tip] Quick fact
> Single-stage lean ammonia combustion fails on emissions because fuel $\text{NO}_x$ peaks near $\phi \approx 0.85$ to $0.90$ (often exceeding $3{,}000\text{ ppm}$) and very lean flames emit $\text{N}_2\text{O}$ ($\text{GWP}_{100} \approx 273$). Practical ammonia combustors therefore use **Rich-Quench-Lean (RQL)** two-stage combustion with a primary zone held at **$\phi \approx 1.1$ to $1.2$** followed by rapid secondary-air burnout and downstream SCR.

### 3.2 Three engineering paths to stabilize ammonia flames

1. **Rich-Quench-Lean (RQL) two-stage combustion (Figure 3B).** The primary swirl zone burns slightly fuel-rich ($\phi \approx 1.1$ to $1.2$) so $\text{NH}_2$ radicals destroy $\text{NO}$ in situ. High-velocity quench air then dilutes the hot gas rapidly past the stoichiometric peak into a lean burnout zone ($\phi_{\text{overall}} \approx 0.6$ to $0.8$) that oxidizes residual $\text{H}_2$ and $\text{NH}_3$ slip at lower temperature. A downstream SCR bed polishes remaining $\text{NO}_x$ and $\text{NH}_3$ slip to single-digit ppm levels.
2. **Partial catalytic cracking of $\text{NH}_3$ into $\text{NH}_3/\text{H}_2/\text{N}_2$.** Passing the ammonia feed through an exhaust-heated ruthenium- or nickel-catalyst cracker decomposes $20\%$ to $30\%$ of the ammonia via the endothermic reaction:
$$ 2\text{NH}_3 \longrightarrow \text{N}_2 + 3\text{H}_2 \qquad (\Delta H^\circ = +92.22\text{ kJ/mol N}_2 = +46.11\text{ kJ/mol NH}_3) $$
Cracking $25\%$ of the feed turns pure ammonia into a **$60\%$ $\text{NH}_3$ / $30\%$ $\text{H}_2$ / $10\%$ $\text{N}_2$** molar blend whose laminar flame speed rises from $0.07\text{ m/s}$ to roughly **$0.35$ to $0.40\text{ m/s}$**. That matches methane without a separate hydrogen storage tank.
3. **Co-firing ammonia in pulverized-coal boilers.** Injecting ammonia at **$20\%$ thermal input** through a dedicated central lance inside modified pulverized-coal wall burners (extending Section 4.2 of [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]]) uses the hot coal flame to anchor $\text{NH}_3$ ignition while overfire air (OFA) keeps total $\text{NO}_x$ near baseline coal levels. Commercial utility demonstrations (such as JERA's Hekinan $1{,}000\text{ MW}$ unit in Japan) have verified $20\%$ thermal co-firing with negligible $\text{NH}_3$ slip and $\text{N}_2\text{O}$.

> [!example] Worked Example 3: $20\%$ Thermal-Basis Ammonia Co-Firing in a $300\text{ MW}_e$ Pulverized-Coal Boiler
> A $300\text{ MW}_e$ coal-fired power unit operates at a net plant thermal efficiency of $38\%$ ($\text{LHV}$ basis) burning bituminous coal with $\text{LHV}_{\text{coal}} = 25{,}000\text{ kJ/kg}$ and $65\%$ carbon by mass. The plant retrofits its burners to co-fire anhydrous ammonia ($\text{LHV}_{\text{NH}_3} = 18{,}600\text{ kJ/kg}$, $M = 17.031\text{ kg/kmol}$) at **$20\%$ of total thermal input** while maintaining the same $300\text{ MW}_e$ output and net efficiency. Compute: (a) baseline $100\%$-coal firing rate and $\text{CO}_2$ emission rate, (b) co-fired coal rate, ammonia feed rate, and ammonia mass fraction in total fuel, (c) $\text{CO}_2$ avoided per hour and per year (assuming $7{,}000\text{ h/yr}$), and (d) water vapor mass flow generated by ammonia combustion.
>
> **Basis.** $M_{\text{C}} = 12.011$, $M_{\text{CO}_2} = 44.010$, $M_{\text{H}_2\text{O}} = 18.015\text{ kg/kmol}$.
>
> **Solution.**
> 1. Total furnace thermal input and $100\%$-coal baseline:
> $$ \dot{Q}_f = \frac{P_e}{\eta_{\text{net}}} = \frac{300{,}000\text{ kW}}{0.38} = 789{,}474\text{ kW} = 789.47\text{ MW}_{\text{th}} $$
> $$ \dot{m}_{\text{coal,base}} = \frac{789{,}474}{25{,}000} = 31.579\text{ kg/s} = 113.68\text{ t/h} $$
> $$ \dot{m}_{\text{CO}_2,\text{base}} = 31.579 (0.65) \left(\frac{44.010}{12.011}\right) = 75.211\text{ kg/s} = 270.76\text{ t/h} $$
> 2. Co-firing fuel mass rates ($80\%$ coal thermal, $20\%$ $\text{NH}_3$ thermal):
> $$ \dot{m}_{\text{coal,co}} = \frac{0.80(789{,}474)}{25{,}000} = 25.263\text{ kg/s} = 90.95\text{ t/h} $$
> $$ \dot{m}_{\text{NH}_3} = \frac{0.20(789{,}474)}{18{,}600} = 8.489\text{ kg/s} = 30.56\text{ t/h} $$
> $$ w_{\text{NH}_3} = \frac{8.489}{8.489 + 25.263} = 0.2515 = 25.15\%\text{ by mass} $$
> Note that $20\%$ *thermal* co-firing requires $25.15\%$ ammonia *by mass* because $\text{NH}_3$ has a lower heating value than coal.
> 3. Stack $\text{CO}_2$ avoided:
> $$ \dot{m}_{\text{CO}_2,\text{avoided}} = 0.20 (270.76\text{ t/h}) = 54.15\text{ t/h} $$
> $$ \text{Annual CO}_2\text{ avoided} = (54.15\text{ t/h})(7{,}000\text{ h/yr}) = 379{,}065\text{ t/yr} \approx 379.1\text{ kt/yr} $$
> 4. Water formed from ammonia ($1\text{ kmol NH}_3 \to 1.5\text{ kmol H}_2\text{O}$):
> $$ \dot{m}_{\text{H}_2\text{O,NH}_3} = 8.489 \left(\frac{1.5 \times 18.015}{17.031}\right) = 13.469\text{ kg/s} = 48.49\text{ t/h} $$
>
> > [!success] Answer
> > (a) Baseline coal = $113.68\text{ t/h}$, $\text{CO}_2 = 270.76\text{ t/h}$; (b) co-fired coal = $90.95\text{ t/h}$, $\text{NH}_3 = 30.56\text{ t/h}$ ($25.15\%$ of fuel mass); (c) $\text{CO}_2$ avoided = $54.15\text{ t/h}$ ($379.1\text{ kt/yr}$); (d) ammonia combustion adds $48.49\text{ t/h}$ of water vapor to the flue gas.

> [!example] Worked Example 4: Partial Catalytic Cracking of Ammonia ($25\%$ Cracking Fraction)
> An ammonia gas-turbine fuel preparation skid cracks a fraction $\alpha = 0.25$ of the incoming gaseous $\text{NH}_3$ feed via $\text{NH}_3 \to 0.5\text{N}_2 + 1.5\text{H}_2$ ($\Delta H^\circ_{\text{crack}} = +46{,}110\text{ kJ/kmol NH}_3\text{ cracked}$) using turbine exhaust waste heat. Compute: (a) the dry molar composition ($\%$ by volume) of the cracked fuel gas, (b) the endothermic cracker heat duty per $\text{kmol}$ and per $\text{kg}$ of $\text{NH}_3$ fed, expressed also as a percentage of feed $\text{LHV}$, and (c) the mass-basis $\text{LHV}$ of the cracked gas mixture.
>
> **Basis.** $1.000\text{ kmol}$ gaseous $\text{NH}_3$ entering ($M = 17.031\text{ kg/kmol}$, $\overline{\text{LHV}}_{\text{NH}_3} = 316{,}777\text{ kJ/kmol}$); $\overline{\text{LHV}}_{\text{H}_2} = 241{,}839\text{ kJ/kmol}$.
>
> **Solution.**
> 1. Molar species balance leaving the cracker for $\alpha = 0.25$:
> $$ n_{\text{NH}_3} = 1 - \alpha = 0.750\text{ kmol}, \quad n_{\text{H}_2} = 1.5\alpha = 0.375\text{ kmol}, \quad n_{\text{N}_2} = 0.5\alpha = 0.125\text{ kmol} $$
> $$ n_{\text{tot}} = 0.750 + 0.375 + 0.125 = 1 + \alpha = 1.250\text{ kmol} $$
> $$ y_{\text{NH}_3} = \frac{0.750}{1.250} = 60.0\%, \quad y_{\text{H}_2} = \frac{0.375}{1.250} = 30.0\%, \quad y_{\text{N}_2} = \frac{0.125}{1.250} = 10.0\% $$
> 2. Endothermic cracker heat duty:
> $$ Q_{\text{crack}} = \alpha \cdot \Delta H^\circ_{\text{crack}} = 0.25 (46{,}110) = 11{,}527.5\text{ kJ/kmol NH}_3\text{ fed} $$
> $$ q_{\text{crack}} = \frac{11{,}527.5}{17.031} = 676.9\text{ kJ/kg NH}_3 $$
> $$ \frac{Q_{\text{crack}}}{\overline{\text{LHV}}_{\text{NH}_3}} = \frac{11{,}527.5}{316{,}777} = 0.0364 = 3.64\%\text{ of feed LHV} $$
> 3. Mass-basis LHV of the cracked gas (total mass stays constant at $17.031\text{ kg}$):
> $$ \overline{\text{LHV}}_{\text{out}} = 0.750(316{,}777) + 0.375(241{,}839) = 237{,}583 + 90{,}690 = 328{,}273\text{ kJ per kmol NH}_3\text{ fed} $$
> $$ \text{LHV}_{\text{cracked}} = \frac{328{,}273\text{ kJ}}{17.031\text{ kg}} = 19{,}275\text{ kJ/kg} = 19.28\text{ MJ/kg} $$
> Notice that $\overline{\text{LHV}}_{\text{out}} - \overline{\text{LHV}}_{\text{NH}_3} = 11{,}496\text{ kJ/kmol}$, matching the $11{,}528\text{ kJ/kmol}$ endothermic heat input (chemical recuperation of exhaust waste heat boosts fuel heating value by $3.6\%$).
>
> > [!success] Answer
> > (a) Cracked gas composition: **$60.0\%$ $\text{NH}_3$, $30.0\%$ $\text{H}_2$, $10.0\%$ $\text{N}_2$** by volume; (b) cracker heat duty = $11{,}528\text{ kJ/kmol}$ ($676.9\text{ kJ/kg}$, or **$3.64\%$ of feed LHV**); (c) cracked mixture $\text{LHV} = 19.28\text{ MJ/kg}$.

---

## 4. Synthetic low-carbon fuels (e-fuels): methanol, DME, and Fischer-Tropsch liquids

Cryogenic hydrogen and toxic ammonia impose major tank-volume and safety penalties on aircraft, long-haul ships, and existing industrial liquid-fuel facilities. **Power-to-X (PtX)** solves the storage problem by chemically combining green electrolytic $\text{H}_2$ with captured $\text{CO}_2$ (from Direct Air Capture or biogenic exhaust streams) to synthesize liquid or easily liquefied **e-fuels**. Burning an e-fuel still emits $\text{CO}_2$ at the stack, yet that carbon was drawn from the atmosphere or biogenic cycle during synthesis, creating a closed carbon loop at the cost of extra conversion losses along the production chain.

![[ce-lcf-04-ptx-synthetic-pathways.webp|560]]
*Figure 4. Power-to-X (PtX) low-carbon fuel synthesis pathways from renewable electricity, water electrolysis, air separation, and captured $\text{CO}_2$, with typical well-to-tank (WTT) energy efficiency ranges.*

Figure 4 illustrates the fundamental **well-to-tank (WTT) efficiency ladder**: every extra chemical synthesis step costs energy. Direct green $\text{H}_2$ retains $55\%$ to $68\%$ of input renewable electricity; green ammonia retains $48\%$ to $58\%$; e-methanol and e-DME retain $45\%$ to $55\%$; and Fischer-Tropsch e-diesel or e-SAF retains $38\%$ to $48\%$. Engineers accept those upstream conversion losses only where liquid energy density or drop-in compatibility is mandatory (aviation, maritime shipping, remote backup generators).

### 4.1 Methanol ($\text{CH}_3\text{OH}$) and Dimethyl Ether (DME, $\text{CH}_3\text{OCH}_3$)

- **Methanol ($\text{CH}_3\text{OH}$):** Synthesized via $\text{CO}_2 + 3\text{H}_2 \to \text{CH}_3\text{OH} + \text{H}_2\text{O}$, methanol is a clear liquid at ambient temperature and pressure (boiling point $64.7\ ^\circ\text{C}$, density $792\text{ kg/m}^3$). Because methanol contains **no carbon-carbon ($\text{C-C}$) bonds**, its flame produces virtually zero soot or particulate matter. Its high latent heat of vaporization ($h_{fg} \approx 1{,}100\text{ kJ/kg}$, roughly $3.5\times$ gasoline) cools the intake charge or spray zone, suppressing thermal $\text{NO}_x$ and giving a high octane rating ($\text{RON} \approx 109$) for spark-ignition engines. Its main drawback is a lower heating value of $19.92\text{ MJ/kg}$ ($15.78\text{ MJ/L}$), which requires about $2.3\times$ the tank volume of diesel, plus corrosion protection for aluminum and incompatible elastomers.
- **Dimethyl Ether ($\text{CH}_3\text{OCH}_3$, DME):** Produced by catalytic dehydration of methanol ($2\text{CH}_3\text{OH} \to \text{CH}_3\text{OCH}_3 + \text{H}_2\text{O}$), DME is a vapor at atmospheric pressure (boiling point $-24.8\ ^\circ\text{C}$) that liquefies at **$0.5$ to $0.6\text{ MPa}$** at room temperature, so it fits standard LPG-style pressure tanks. Like methanol, DME has **no $\text{C-C}$ bonds** and burns virtually soot-free. Unlike methanol, DME auto-ignites readily with a **cetane number of $55$ to $60$** (matching or beating conventional diesel), making it a clean compression-ignition and gas-turbine fuel once low-lubricity fuel pumps and PTFE/FFKM seals are fitted.

### 4.2 Fischer-Tropsch (FT) e-diesel and Sustainable Aviation Fuel (SAF)

The **Fischer-Tropsch (FT)** route converts $\text{CO}_2$ to $\text{CO}$ via the reverse water-gas shift (RWGS) reaction ($\text{CO}_2 + \text{H}_2 \to \text{CO} + \text{H}_2\text{O}$), then polymerizes synthesis gas ($\text{CO} + 2\text{H}_2$) over cobalt or iron catalysts into straight-chain and branched paraffinic hydrocarbons ($-(\text{CH}_2)_n-$) that hydrocrack into e-diesel and synthetic jet fuel (**FT-SPK**).

- **Combustion benefits:** FT e-diesel has zero sulfur, almost zero aromatics, and a very high **cetane number ($> 70$)**, which cuts ignition delay, smoke, and particulate emissions compared with petroleum diesel.
- **The ASTM D7566 $50\%$ blend ceiling for aviation (SAF):** Under **ASTM D7566**, commercial synthetic aviation fuels such as **FT-SPK (Annex A1)** and **HEFA-SPK (Annex A2)** are approved as drop-in fuels only up to **$50\%$ by volume** blended with conventional petroleum Jet A/A-1 (which meets ASTM D1655). The limiting hardware reason is **elastomer seal swell**: conventional jet fuel contains $8\%$ to $25\%$ aromatic hydrocarbons that keep nitrile and fluorosilicone O-rings swollen and leak-tight in aircraft fuel systems. Because pure paraffinic FT-SPK contains virtually zero aromatics, neat $100\%$ FT-SPK can cause aged fuel seals to shrink and leak unless synthetic aromatics are blended in (as in **FT-SPK/A**, Annex A4) or seals are redesigned.

> [!tip] Quick fact
> Two oxygenate rules to remember: **Methanol** ($\text{RON} \approx 109$) is a high-octane spark-ignition/boiler liquid, whereas **DME** ($\text{CN} = 55$ to $60$) is a high-cetane compression-ignition fuel stored under LPG-like pressure ($0.5$ to $0.6\text{ MPa}$). Both lack $\text{C-C}$ bonds and therefore burn **virtually soot-free**.

> [!example] Worked Example 5: Storage Mass and Tank Volume Comparison for a $10\text{ MW}_{\text{th}}$ Continuous Heater
> A remote industrial plant operates a $10.0\text{ MW}_{\text{th}}$ ($\text{LHV}$ basis) fired heater and requires $24\text{ hours}$ of on-site fuel autonomy. Compare the required fuel mass (tonnes), net liquid fuel volume ($\text{m}^3$), and tank-volume ratio relative to conventional diesel for five fuels: (1) Diesel ($\text{LHV} = 42.8\text{ MJ/kg}$, $\rho = 840\text{ kg/m}^3$), (2) e-Methanol ($19.92\text{ MJ/kg}$, $792\text{ kg/m}^3$), (3) Liquid DME at $0.6\text{ MPa}$ ($28.8\text{ MJ/kg}$, $667\text{ kg/m}^3$), (4) Liquid $\text{NH}_3$ at $1.0\text{ MPa}$ ($18.6\text{ MJ/kg}$, $610\text{ kg/m}^3$), and (5) Liquid $\text{H}_2$ at $-253\ ^\circ\text{C}$ ($120.0\text{ MJ/kg}$, $70.8\text{ kg/m}^3$).
>
> **Basis.** Net liquid volume only (excluding ullage, pressure-vessel wall thickness, and cryogenic insulation).
>
> **Solution.**
> 1. Total 24-hour thermal energy required:
> $$ E_{\text{tot}} = (10.0\text{ MJ/s})(24 \times 3{,}600\text{ s}) = 864{,}000\text{ MJ} = 864.0\text{ GJ} $$
> 2. Compute $m = E_{\text{tot}} / \text{LHV}$, $V = m / \rho$, and volume ratio $V / V_{\text{diesel}}$ for each fuel:
> - **Diesel:** $m = 864{,}000 / 42.8 = 20{,}187\text{ kg} = 20.19\text{ t}$; $V = 20{,}187 / 840 = 24.03\text{ m}^3$ ($1.00\times$).
> - **e-Methanol:** $m = 864{,}000 / 19.92 = 43{,}373\text{ kg} = 43.37\text{ t}$; $V = 43{,}373 / 792 = 54.76\text{ m}^3$ ($2.28\times$).
> - **Liquid DME:** $m = 864{,}000 / 28.8 = 30{,}000\text{ kg} = 30.00\text{ t}$; $V = 30{,}000 / 667 = 44.98\text{ m}^3$ ($1.87\times$).
> - **Liquid $\text{NH}_3$:** $m = 864{,}000 / 18.6 = 46{,}452\text{ kg} = 46.45\text{ t}$; $V = 46{,}452 / 610 = 76.15\text{ m}^3$ ($3.17\times$).
> - **Liquid $\text{H}_2$:** $m = 864{,}000 / 120.0 = 7{,}200\text{ kg} = 7.20\text{ t}$; $V = 7{,}200 / 70.8 = 101.69\text{ m}^3$ ($4.23\times$).
>
> > [!success] Answer
> > Required net liquid storage for $864\text{ GJ}$: Diesel = $20.19\text{ t}$ / $24.0\text{ m}^3$ ($1.00\times$); DME = $30.00\text{ t}$ / $45.0\text{ m}^3$ ($1.87\times$); e-Methanol = $43.37\text{ t}$ / $54.8\text{ m}^3$ ($2.28\times$); Liquid $\text{NH}_3$ = $46.45\text{ t}$ / $76.2\text{ m}^3$ ($3.17\times$); Liquid $\text{H}_2$ = $7.20\text{ t}$ / $101.7\text{ m}^3$ ($4.23\times$, despite being the lightest fuel by mass).

---

## 5. Furnace heat transfer, materials compatibility, and safety codes

Switching an existing steam boiler from natural gas or fuel oil to hydrogen or ammonia changes heat transfer throughout the entire boiler pass, not just at the burner front. In a coal or heavy-oil furnace, incandescent soot particles and triatomic $\text{CO}_2$ and $\text{H}_2\text{O}$ gases radiate heavily to the waterwall tubes. In a pure $\text{H}_2$ or $\text{NH}_3$ flame, **soot and $\text{CO}_2$ vanish**. Only $\text{H}_2\text{O}$ bands radiate, reducing furnace radiant emissivity and leaving a higher flue-gas temperature entering the convective superheater and economizer banks (Figure 5B). Without attemperator (desuperheater) margin or tube-metallurgy checks, superheater tubes can overheat even at the same total firing rate.

![[ce-lcf-05-flue-gas-dewpoint-radiation.webp|560]]
*Figure 5. (A) Wet flue-gas $\text{H}_2\text{O}$ mole fraction and water dew-point temperature versus $\text{H}_2$ volume fraction in an $\text{H}_2/\text{CH}_4$ blend at $10\%$ excess air and $101.325\text{ kPa}$, with pure $\text{NH}_3$ marked for comparison. (B) Illustrative shift from radiant furnace heat absorption to convective-bank heat absorption as carbon and soot disappear from the flame.*

### 5.1 Flue-gas moisture and water dew-point rise

Burning hydrogen or ammonia packs far more steam into the exhaust than hydrocarbon fuels (Figure 5A). At $10\%$ excess air and atmospheric pressure ($101.325\text{ kPa}$):
- Pure $\text{CH}_4$ produces **$17.4\%$ vol $\text{H}_2\text{O}$** ($T_{\text{dew}} = 57.5\ ^\circ\text{C}$).
- Pure $\text{NH}_3$ produces **$29.0\%$ vol $\text{H}_2\text{O}$** ($T_{\text{dew}} = 68.7\ ^\circ\text{C}$).
- Pure $\text{H}_2$ produces **$32.1\%$ vol $\text{H}_2\text{O}$** ($T_{\text{dew}} = 71.0\ ^\circ\text{C}$).

That $11$ to $14\ ^\circ\text{C}$ dew-point jump carries two direct plant consequences. First, non-condensing carbon-steel economizers and ductwork must stay comfortably above $71\ ^\circ\text{C}$ (plus safety margin) to prevent liquid water condensation and corrosion. Second, because hydrogen's $\text{HHV}/\text{LHV}$ ratio is $141.8 / 120.0 = 1.182$ (meaning **$18.2\%$ of $\text{LHV}$** sits in steam latent heat vs. $11.0\%$ for methane), pairing a hydrogen boiler with a stainless-steel **condensing economizer** recovers a large latent-heat bonus whenever low-temperature return water ($< 55\ ^\circ\text{C}$) is available.

### 5.2 Hydrogen embrittlement, ammonia corrosion, and governing safety codes

Low-carbon fuels introduce materials and safety hazards that standard natural-gas piping specs do not address:

- **Hydrogen embrittlement (ASME B31.12 and NFPA 2):** Atomic hydrogen diffuses into the crystal lattice of high-strength carbon steels and hard weld heat-affected zones, lowering fracture toughness and accelerating fatigue crack growth under cyclic pressure. **ASME B31.12** (*Hydrogen Piping and Pipelines*) restricts carbon-steel strength grades, applies a **material performance factor ($M_f \le 1.0$)** at elevated pressures, and favors **austenitic stainless steel (316L)** for high-pressure hydrogen piping and manifolds. **NFPA 2** (*Hydrogen Technologies Code*) governs setback distances, high-point roof ventilation (because $\text{H}_2$ is $14.4\times$ lighter than air and pools rapidly at ceilings), hazardous-area electrical classification (NEC Class I, Division 1, Group B), and double-block-and-bleed shutoff valves.
- **Ammonia toxicity and copper prohibition:** Anhydrous ammonia is corrosive and acutely toxic (**NIOSH REL / ACGIH TLV = $25\text{ ppm}$**, **OSHA PEL = $50\text{ ppm}$**, **IDLH = $300\text{ ppm}$**). Ammonia piping, valves, and pressure gauges must be **carbon steel or stainless steel** and must **never contain copper, brass, bronze, or zinc/galvanized fittings**, because moist ammonia attacks copper alloys rapidly through stress-corrosion cracking and copper-amine complex formation. Burner management systems (**NFPA 85**) on ammonia boilers add gas-leak detectors, water-curtain deluge or vent scrubbers, and dedicated inert ($\text{N}_2$) purge manifolds before maintenance.

> [!tip] Quick fact
> Two material-code rules tested in plant design: (1) **Never use copper, brass, or bronze** in ammonia service (use steel or stainless steel only), and (2) high-pressure hydrogen piping follows **ASME B31.12** (with 316L austenitic stainless steel preferred against embrittlement) and **NFPA 2** for ventilation and electrical classification.

> [!example] Worked Example 6: Flue-Gas Water Dew Point and Latent-Heat Fraction for $\text{CH}_4$ vs. $\text{H}_2$
> Compare a boiler burning pure methane ($\text{CH}_4$) against the same boiler burning pure hydrogen ($\text{H}_2$), both operating with $10\%$ excess dry air ($\text{O}_2 + 3.76\text{N}_2$) at stack pressure $P = 101.325\text{ kPa}$. Compute for each fuel: (a) wet flue-gas water vapor mole fraction $y_{\text{H}_2\text{O}}$ and partial pressure $p_{\text{H}_2\text{O}}$, (b) flue-gas water dew-point temperature $T_{\text{dew}}$ using the Antoine saturation relation $\log_{10}(P_{\text{mmHg}}) = 8.07131 - 1{,}730.63 / (233.426 + T\ (^\circ\text{C}))$, and (c) the percentage of fuel $\text{HHV}$ locked in water-vapor latent heat.
>
> **Basis.** $1\text{ kmol}$ fuel; $101.325\text{ kPa} = 760\text{ mmHg}$; $\text{CH}_4$: $\text{HHV} = 55{,}500$, $\text{LHV} = 50{,}020\text{ kJ/kg}$; $\text{H}_2$: $\text{HHV} = 141{,}800$, $\text{LHV} = 119{,}960\text{ kJ/kg}$.
>
> **Solution.**
> 1. **Pure Methane ($\text{CH}_4 + 2.2\text{O}_2 + 8.272\text{N}_2 \to \text{CO}_2 + 2\text{H}_2\text{O} + 0.2\text{O}_2 + 8.272\text{N}_2$):**
> $$ n_{\text{tot}} = 1 + 2 + 0.2 + 8.272 = 11.472\text{ kmol}, \quad y_{\text{H}_2\text{O}} = \frac{2.00}{11.472} = 0.1743 = 17.43\% $$
> $$ p_{\text{H}_2\text{O}} = 0.1743 (101.325\text{ kPa}) = 17.66\text{ kPa} = 132.5\text{ mmHg} $$
> $$ T_{\text{dew}} = \frac{1{,}730.63}{8.07131 - \log_{10}(132.5)} - 233.426 = \frac{1{,}730.63}{5.9491} - 233.426 = 57.48\ ^\circ\text{C} $$
> $$ f_{\text{lat,CH}_4} = \frac{55{,}500 - 50{,}020}{55{,}500} = 9.87\%\text{ of HHV} $$
> 2. **Pure Hydrogen ($\text{H}_2 + 0.55\text{O}_2 + 2.068\text{N}_2 \to \text{H}_2\text{O} + 0.05\text{O}_2 + 2.068\text{N}_2$):**
> $$ n_{\text{tot}} = 1 + 0.05 + 2.068 = 3.118\text{ kmol}, \quad y_{\text{H}_2\text{O}} = \frac{1.00}{3.118} = 0.3207 = 32.07\% $$
> $$ p_{\text{H}_2\text{O}} = 0.3207 (101.325\text{ kPa}) = 32.50\text{ kPa} = 243.7\text{ mmHg} $$
> $$ T_{\text{dew}} = \frac{1{,}730.63}{8.07131 - \log_{10}(243.7)} - 233.426 = \frac{1{,}730.63}{5.6844} - 233.426 = 71.03\ ^\circ\text{C} $$
> $$ f_{\text{lat,H}_2} = \frac{141{,}800 - 119{,}960}{141{,}800} = 15.40\%\text{ of HHV} $$
>
> > [!success] Answer
> > Methane: $y_{\text{H}_2\text{O}} = 17.43\%$, $p_{\text{H}_2\text{O}} = 17.66\text{ kPa}$, $T_{\text{dew}} = 57.5\ ^\circ\text{C}$, latent fraction $= 9.87\%$ of $\text{HHV}$. Hydrogen: $y_{\text{H}_2\text{O}} = 32.07\%$, $p_{\text{H}_2\text{O}} = 32.50\text{ kPa}$, $T_{\text{dew}} = 71.0\ ^\circ\text{C}$ ($+13.5\ ^\circ\text{C}$ higher), latent fraction $= 15.40\%$ of $\text{HHV}$.

---

## 6. Power-plant and industrial decarbonization integration

Commercial plant deployment requires matching burner architecture to the end use (Figure 6) while accounting for full upstream carbon intensity alongside stack emissions.

![[ce-lcf-06-combustor-architectures.webp|560]]
*Figure 6. Comparison of three low-carbon combustion architectures: (A) $\text{H}_2$ micromix multi-jet burner preventing flashback and minimizing thermal $\text{NO}_x$ residence time, (B) $\text{NH}_3/\text{H}_2$ two-stage swirl RQL combustor, and (C) pulverized-coal wall burner retrofitted with a central $\text{NH}_3$ co-firing lance.*

1. **Gas turbines and combined-cycle power plants (CCGT).** Utility gas turbines are moving in two stages: first certifying existing dry low-$\text{NO}_x$ (DLN) combustors for $30\%$ to $50\%$ vol $\text{H}_2$ blends, then deploying **micromix** (Figure 6A) or axial-staged combustors for $100\%$ $\text{H}_2$. Because pure $\text{H}_2$ raises exhaust $\text{H}_2\text{O}$ content, the higher specific heat of steam slightly increases turbine specific work at fixed turbine inlet temperature, though hot-section blade cooling margins must be verified against higher convective heat-transfer coefficients. Ammonia gas turbines rely on **RQL swirl combustors** (Figure 6B) with upstream partial cracking and oversized SCR beds in the heat recovery steam generator (HRSG).
2. **Existing coal-fired power stations.** Retrofitting central ammonia lances into pulverized-coal wall burners (Figure 6C) allows existing boilers to cut $\text{CO}_2$ by $20\%$ while keeping the steam turbine, condenser, and grid connection intact. Higher ammonia shares ($50\%$+) require re-optimizing furnace radiant/convective heat-transfer surfaces and verifying SCR catalyst capacity under higher moisture.
3. **Heavy process industries.** High-temperature furnaces in steel reheating, Direct Reduced Iron (DRI) shaft furnaces, float-glass tanks, and cement precalciners ([[Major Process Industries and Industrial Plants]]) cannot easily electrify with heat pumps. Hydrogen works directly as a chemical reductant in green-steel DRI ($\text{Fe}_2\text{O}_3 + 3\text{H}_2 \to 2\text{Fe} + 3\text{H}_2\text{O}$) and as a clean fuel in glass and reheating furnaces, though glassmakers must adjust burner geometry to compensate for lower flame luminosity.
4. **Lifecycle carbon accounting (beyond the stack).** Zero $\text{CO}_2$ at the stack does not guarantee a low-carbon fuel. **Gray hydrogen** (from unabated steam methane reforming, SMR) emits roughly $9$ to $11\text{ kg CO}_2\text{/kg H}_2$ upstream; **blue hydrogen** (SMR or autothermal reforming with $>90\%$ carbon capture and storage) drops intensity sharply but depends on methane-leak control; **green hydrogen** (electrolysis powered by wind, solar, hydro, or geothermal electricity) approaches near-zero lifecycle carbon. International standards such as **ISO 19870-1** quantify production-stage greenhouse gas intensity in $\text{kg CO}_2\text{e/kg H}_2$ rather than relying on informal color labels.

> [!tip] Quick fact
> Always distinguish **stack (tailpipe) emissions** from **well-to-wake (lifecycle) emissions**. Burning gray $\text{H}_2$ or gray $\text{NH}_3$ produces zero stack $\text{CO}_2$ yet can emit *more* total $\text{CO}_2$ than burning natural gas directly because of upstream reforming losses.

---

## Self-Checks

> [!question]- Check 1. A gas-turbine vendor advertises a "50% hydrogen-ready" turbine (by volume with natural gas). Does running at that 50% blend cut the power plant's stack $\text{CO}_2$ emissions in half?
> > [!success]- Answer
> > No. Because hydrogen's volumetric lower heating value ($10.79\text{ MJ/Nm}^3$) is only $30\%$ of methane's ($35.80\text{ MJ/Nm}^3$), a $50\%$ volume blend supplies only **$23.2\%$** of the fuel's thermal energy and therefore cuts stack $\text{CO}_2$ by only **$23.2\%$** at constant heat input.

> [!question]- Check 2. Pure hydrogen's Wobbe Index ($40.9\text{ MJ/Nm}^3$) is only $15\%$ lower than methane's ($48.1\text{ MJ/Nm}^3$). Why can you still not simply pipe $100\%$ $\text{H}_2$ into an existing premix methane burner?
> > [!success]- Answer
> > Wobbe Index only measures thermal input through a fixed orifice at fixed pressure; it says nothing about flame kinetics. Hydrogen's laminar burning velocity ($2.91\text{ m/s}$) is nearly $8\times$ higher than methane's ($0.38\text{ m/s}$), its quenching distance ($0.64\text{ mm}$) is one-third as large, and delivering the same heat requires $3.32\times$ the volumetric gas flow, triggering immediate flashback in premix hardware and severe thermal $\text{NO}_x$ if unmitigated.

> [!question]- Check 3. Why does a single-stage lean ammonia combustor ($\phi = 0.85$) produce thousands of ppm of $\text{NO}_x$ even though ammonia's adiabatic flame temperature ($1{,}800\ ^\circ\text{C}$) is lower than methane's ($1{,}950\ ^\circ\text{C}$)?
> > [!success]- Answer
> > Because the $\text{NO}_x$ is **fuel $\text{NO}_x$**, not thermal $\text{NO}_x$. Every $\text{NH}_3$ molecule contains chemically bound nitrogen ($82.2\%$ by mass). Under oxygen-rich (lean) conditions, $\text{NH}_2$ and $\text{NH}$ radicals oxidize readily via $\text{HNO}$ into $\text{NO}$. Running the primary zone slightly fuel-rich ($\phi \approx 1.1$ to $1.2$) in an RQL combustor forces $\text{NH}_2$ radicals to reduce $\text{NO}$ back to $\text{N}_2$.

> [!question]- Check 4. What happens to the composition and flame speed of anhydrous ammonia when $25\%$ of the feed is catalytically cracked upstream of the burner?
> > [!success]- Answer
> > Cracking $25\%$ of $1\text{ kmol }\text{NH}_3$ yields $0.75\text{ kmol }\text{NH}_3$, $0.375\text{ kmol }\text{H}_2$, and $0.125\text{ kmol }\text{N}_2$ ($1.25\text{ kmol}$ total), which is **$60\%$ $\text{NH}_3$, $30\%$ $\text{H}_2$, $10\%$ $\text{N}_2$** by volume. That $30\%$ $\text{H}_2$ content boosts the laminar flame speed from $0.07\text{ m/s}$ to roughly $0.35$ to $0.40\text{ m/s}$ (matching methane) for an endothermic heat duty of only $3.64\%$ of feed $\text{LHV}$.

> [!question]- Check 5. Why do methanol ($\text{CH}_3\text{OH}$) and dimethyl ether ($\text{CH}_3\text{OCH}_3$) burn virtually soot-free, and why is DME suited to diesel engines while methanol suits spark-ignition engines?
> > [!success]- Answer
> > Neither molecule contains a carbon-carbon ($\text{C-C}$) bond, so pyrolysis cannot easily build polycyclic aromatic soot precursors. DME has a high **cetane number ($55$ to $60$)** and auto-ignites rapidly under compression, whereas methanol has a high **octane number ($\text{RON} \approx 109$)** and high latent heat of vaporization, so it resists auto-ignition in spark-ignition engines.

> [!question]- Check 6. Why does ASTM D7566 cap neat Fischer-Tropsch synthetic aviation fuel (FT-SPK) at a $50\%$ blend with conventional Jet A-1?
> > [!success]- Answer
> > Pure FT-SPK is almost entirely paraffinic with virtually zero aromatic hydrocarbons. Existing aircraft fuel systems rely on at least $\sim 8\%$ aromatics in conventional jet fuel to keep elastomer O-ring seals swollen and leak-tight, as well as to maintain minimum fuel density.

> [!question]- Check 7. When a water-tube boiler switches from natural gas to pure hydrogen at constant thermal input, what happens to (a) the flue-gas water dew point and (b) the split between furnace radiant heat absorption and convective superheater absorption?
> > [!success]- Answer
> > (a) Wet flue-gas moisture jumps from $17.4\%$ to $32.1\%$ (at $10\%$ excess air), which raises the water dew point from **$57.5\ ^\circ\text{C}$ to $71.0\ ^\circ\text{C}$**. (b) Because soot and $\text{CO}_2$ radiation disappear, radiant heat transfer to the furnace waterwalls drops while convective heat transfer to the superheater and economizer banks increases, potentially raising superheated steam temperature if attemperation is insufficient.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: $\text{H}_2/\text{CH}_4$ Volume Blend to Energy Share and $\text{CO}_2$ Reduction
- **Spot it:** Given a hydrogen volume fraction $y_{\text{H}_2}$ blended with methane (or natural gas) at constant thermal output; find $\text{H}_2$ energy share or percentage $\text{CO}_2$ reduction.
- **3-Minute Steps:**
  1. Use molar LHVs: $\overline{\text{LHV}}_{\text{H}_2} = 241.8\text{ MJ/kmol}$ and $\overline{\text{LHV}}_{\text{CH}_4} = 802.5\text{ MJ/kmol}$ (ratio $\approx 0.3014$).
  2. Compute blend molar LHV: $\overline{\text{LHV}}_{\text{mix}} = y_{\text{H}_2}(241.8) + (1 - y_{\text{H}_2})(802.5)$.
  3. Compute $\text{CO}_2$ reduction $= e_{\text{H}_2} = y_{\text{H}_2}(241.8) / \overline{\text{LHV}}_{\text{mix}}$.
- **Traps & conventions:** Never equate volume percentage to $\text{CO}_2$ reduction; $50\%$ vol gives $23.2\%$ reduction, not $50\%$.
- **Sanity check:** $e_{\text{H}_2}$ is always strictly smaller than $y_{\text{H}_2}$ for $0 < y_{\text{H}_2} < 1$.

### Pattern 2: Gas Burner Orifice Retrofit (Wobbe Index and Jet Velocity)
- **Spot it:** Fixed thermal input $\dot{Q}_{\text{in}}$, fuel switch from $\text{CH}_4$ to $\text{H}_2$ or blend, given $C_d$, $P_{\text{up}}$, $\Delta P$, and $T$.
- **3-Minute Steps:**
  1. Find blend $M_{\text{mix}}$, $\text{SG} = M_{\text{mix}} / 28.965$, and $\text{LHV}_{\text{mass}} = \overline{\text{LHV}}_{\text{mix}} / M_{\text{mix}}$.
  2. Compute $\dot{m}_g = \dot{Q}_{\text{in}} / \text{LHV}_{\text{mass}}$ and $\rho_{\text{up}} = P_{\text{up}} M_{\text{mix}} / (R_u T)$.
  3. Solve $A_{\text{req}} = \dot{m}_g / (C_d \sqrt{2 \rho_{\text{up}} \Delta P})$; if keeping existing area $A_0$, scale $\Delta P_{\text{new}} = \Delta P_0 (A_{\text{req}}/A_0)^2$.
- **Traps & conventions:** Convert $\Delta P$ to Pascals ($\text{Pa}$) inside $\sqrt{2\rho \Delta P}$ and use absolute pressure $P_{\text{up}}$ for $\rho_{\text{up}}$.
- **Sanity check:** Pure $\text{H}_2$ at constant heat input requires $3.32\times$ the volumetric flow of pure $\text{CH}_4$ but only $\sim 42\%$ of the mass flow.

### Pattern 3: Ammonia Thermal Co-Firing Mass and $\text{CO}_2$ Balance
- **Spot it:** Power plant MW output, net efficiency $\eta_{\text{net}}$, coal $\text{LHV}$ and carbon fraction, and $\text{NH}_3$ thermal co-firing percentage $f_{\text{th}}$.
- **3-Minute Steps:**
  1. Compute total heat input $\dot{Q}_f = P_e / \eta_{\text{net}}$.
  2. Split heat input: $\dot{m}_{\text{NH}_3} = f_{\text{th}}\dot{Q}_f / \text{LHV}_{\text{NH}_3}$ and $\dot{m}_{\text{coal}} = (1 - f_{\text{th}})\dot{Q}_f / \text{LHV}_{\text{coal}}$.
  3. Compute $\text{CO}_2$ avoided $= f_{\text{th}} \cdot \dot{m}_{\text{coal,base}} \cdot w_{\text{C}} \cdot (44.01 / 12.011)$.
- **Traps & conventions:** Do not confuse **thermal co-firing fraction** ($20\%$) with **mass fraction** ($25.2\%$ for bituminous coal).
- **Sanity check:** Because $\text{LHV}_{\text{NH}_3} = 18.6\text{ MJ/kg} < \text{LHV}_{\text{coal}}$, ammonia mass share always exceeds its thermal share.

### Pattern 4: Partial Ammonia Cracking Composition and Heat Duty
- **Spot it:** Cracking fraction $\alpha$ of gaseous $\text{NH}_3$ via $\text{NH}_3 \to 0.5\text{N}_2 + 1.5\text{H}_2$.
- **3-Minute Steps:**
  1. Per $1\text{ kmol}$ feed: $n_{\text{NH}_3} = 1 - \alpha$, $n_{\text{H}_2} = 1.5\alpha$, $n_{\text{N}_2} = 0.5\alpha$, $n_{\text{tot}} = 1 + \alpha$.
  2. Divide each species by $(1 + \alpha)$ for dry mole/volume fractions.
  3. Multiply $\alpha \times 46{,}110\text{ kJ/kmol}$ for endothermic heat duty; divide by $316{,}777\text{ kJ/kmol}$ for fraction of feed $\text{LHV}$.
- **Traps & conventions:** Total moles *increase* from $1$ to $1 + \alpha$, while total mass stays constant at $17.031\text{ kg}$.
- **Sanity check:** At $\alpha = 0.25$, the mole fractions are clean round numbers: $60\%$ $\text{NH}_3$, $30\%$ $\text{H}_2$, $10\%$ $\text{N}_2$.

### Pattern 5: Flue-Gas Water Dew Point
- **Spot it:** Fuel formula ($\text{H}_2$, $\text{NH}_3$, or blend), excess air $\text{EA}$, and stack pressure $P$.
- **3-Minute Steps:**
  1. Balance the wet combustion equation per $1\text{ kmol}$ fuel including excess $\text{O}_2$ and $\text{N}_2 = 3.76(1+\text{EA})\text{O}_{2,\text{st}}$ (plus $0.5\text{N}_2$ from fuel for $\text{NH}_3$).
  2. Compute $y_{\text{H}_2\text{O}} = n_{\text{H}_2\text{O}} / n_{\text{tot,wet}}$ and $p_{\text{H}_2\text{O}} = y_{\text{H}_2\text{O}} P$.
  3. Look up $T_{\text{sat}}(p_{\text{H}_2\text{O}})$ in steam tables or invert Antoine's equation.
- **Traps & conventions:** Always use **wet** total moles (including $\text{H}_2\text{O}$) in the denominator for $y_{\text{H}_2\text{O}}$.
- **Sanity check:** At $10\%$ excess air and $1\text{ atm}$, $T_{\text{dew}}$ rises from $57.5\ ^\circ\text{C}$ ($\text{CH}_4$) to $68.7\ ^\circ\text{C}$ ($\text{NH}_3$) and $71.0\ ^\circ\text{C}$ ($\text{H}_2$).

---

## Appendix A. Formula sheet

| Quantity | Formula | Typical Units |
| :--- | :--- | :--- |
| Equivalence ratio | $\phi = \dfrac{(A/F)_{\text{st}}}{(A/F)_{\text{act}}} = \dfrac{1}{1 + \text{EA}}$ | dimensionless |
| $\text{H}_2/\text{CH}_4$ energy share ($\text{CO}_2$ cut) | $e_{\text{H}_2} = \dfrac{y_{\text{H}_2}\overline{\text{LHV}}_{\text{H}_2}}{y_{\text{H}_2}\overline{\text{LHV}}_{\text{H}_2} + (1 - y_{\text{H}_2})\overline{\text{LHV}}_{\text{CH}_4}}$ | dimensionless (%) |
| Wobbe Index | $W_I = \dfrac{\text{HV}_v}{\sqrt{\text{SG}}}$, $\quad \text{SG} = \dfrac{M_{\text{mix}}}{28.965}$ | $\text{MJ/Nm}^3$ |
| Subsonic gas orifice flow | $\dot{m}_g = C_d A_{\text{orif}} \sqrt{2 \rho_{\text{up}} \Delta P}$ | $\text{kg/s}$ |
| Orifice pressure scaling (fixed $A_0$) | $\Delta P_{\text{new}} = \Delta P_0 \left(\dfrac{A_{\text{req}}}{A_0}\right)^2$ | $\text{kPa}$ |
| Partial $\text{NH}_3$ cracking mole fractions | $y_{\text{NH}_3} = \dfrac{1-\alpha}{1+\alpha}, \quad y_{\text{H}_2} = \dfrac{1.5\alpha}{1+\alpha}, \quad y_{\text{N}_2} = \dfrac{0.5\alpha}{1+\alpha}$ | dimensionless |
| $\text{NH}_3$ cracker heat duty | $Q_{\text{crack}} = \alpha (46{,}110\text{ kJ/kmol NH}_3)$ | $\text{kJ/kmol NH}_3$ |
| Co-fired ammonia mass flow | $\dot{m}_{\text{NH}_3} = \dfrac{f_{\text{th}} P_e}{\eta_{\text{net}} \text{LHV}_{\text{NH}_3}}$ | $\text{kg/s}$ |
| Flue-gas water partial pressure | $p_{\text{H}_2\text{O}} = y_{\text{H}_2\text{O}} P_{\text{stack}} = \left(\dfrac{n_{\text{H}_2\text{O}}}{n_{\text{tot,wet}}}\right) P_{\text{stack}}$ | $\text{kPa}$ |
| Water dew point (Antoine, $P$ in $\text{mmHg}$) | $T_{\text{dew}} = \dfrac{1{,}730.63}{8.07131 - \log_{10}(P_{\text{mmHg}})} - 233.426$ | $^\circ\text{C}$ |
| Fuel storage volume | $V_{\text{fuel}} = \dfrac{\dot{Q}_{\text{in}} \cdot t}{\rho_{\text{fuel}} \cdot \text{LHV}}$ | $\text{m}^3$ |

---

## Appendix B. Board traps

1. **Volumetric vs. energy $\text{H}_2$ blend:** A $50\%$ vol $\text{H}_2$ blend in natural gas cuts stack $\text{CO}_2$ by **$23.2\%$**, not $50\%$.
2. **Wobbe Index false security:** Pure $\text{H}_2$ has a Wobbe Index within $15\%$ of $\text{CH}_4$, yet requires $3.32\times$ the volumetric flow and burns $7.7\times$ faster, which triggers flashback in premix burners.
3. **Hydrogen flame detection:** Pure $\text{H}_2$ flames are nearly invisible in daylight; standard IR/visible flame scanners miss them and must be replaced with **UV flame scanners**.
4. **Zero-carbon does not mean zero-$\text{NO}_x$:** Hydrogen increases **thermal $\text{NO}_x$** (higher $T_{\text{ad}} = 2{,}110\ ^\circ\text{C}$), while ammonia produces severe **fuel $\text{NO}_x$** (bound nitrogen).
5. **Ammonia lean vs. rich staging:** Single-stage lean $\text{NH}_3$ combustion maximizes $\text{NO}_x$ and risks $\text{N}_2\text{O}$ ($\text{GWP}_{100} \approx 273$); RQL staging holds the primary zone **fuel-rich ($\phi \approx 1.1$ to $1.2$)** first.
6. **Ammonia thermal vs. mass co-firing share:** Because $\text{LHV}_{\text{NH}_3} = 18.6\text{ MJ/kg}$ is lower than coal ($25\text{ MJ/kg}$), $20\%$ thermal co-firing corresponds to roughly **$25\%$ ammonia by mass**.
7. **MIE unit trap ($\text{mJ}$ vs. $\text{MJ}$):** Minimum ignition energies are measured in **millijoules ($\text{mJ}$)** ($\text{H}_2 = 0.017\text{ mJ}$, $\text{CH}_4 = 0.28\text{ mJ}$, $\text{NH}_3 = 8.0\text{ mJ}$), never megajoules.
8. **Copper prohibition in ammonia service:** Never specify copper, brass, bronze, or zinc in $\text{NH}_3$ piping, valves, or instruments; specify carbon steel or stainless steel.
9. **Hydrogen embrittlement code:** High-pressure industrial hydrogen piping follows **ASME B31.12** (austenitic 316L preferred over high-strength carbon steel) and **NFPA 2** for safety and ventilation.
10. **Methanol vs. DME engine match:** Methanol has high octane ($\text{RON} \approx 109$, spark ignition), whereas DME has high cetane ($\text{CN} = 55$ to $60$, compression ignition).
11. **ASTM D7566 $50\%$ SAF blend cap:** Neat FT-SPK and HEFA-SPK lack aromatics needed to swell elastomer fuel seals, so commercial blends are capped at $50\%$ vol with Jet A-1.
12. **Radiant-to-convective boiler shift:** Switching from coal or oil to $\text{H}_2$ or $\text{NH}_3$ removes soot and $\text{CO}_2$ radiation, shifting heat load downstream onto convective superheaters while raising water dew point above $70\ ^\circ\text{C}$.

---

## Appendix C. Source index

### References used

| Source | Coverage in this pack |
| :--- | :--- |
| Turns, *An Introduction to Combustion*, 3rd ed. (Ch. 2, 8, 15) | Equivalence ratio, laminar flame speed, quenching distance, flashback, thermal $\text{NO}_x$ kinetics |
| Glassman, Yetter & Glumac, *Combustion*, 5th ed. (Ch. 4, 8) | Flammability limits, minimum ignition energy, Lewis number effects, soot-free oxygenate combustion |
| Kobayashi et al., *Proc. Combust. Inst.* 37 (2019), pp. 109 to 133 | Ammonia combustion properties, fuel-$\text{NO}_x$/$\text{N}_2\text{O}$/$\text{NH}_3$-slip trade-offs, RQL staging, partial cracking |
| Valera-Medina et al., *Prog. Energy Combust. Sci.* 69 (2018), pp. 63 to 102 | Ammonia storage, gas-turbine combustors, coal-ammonia co-firing, safety limits |
| ASME B31.12 & NFPA 2 | Hydrogen embrittlement, material performance factors, 316L piping, UV flame detection, ventilation |
| ASTM D7566 (Annexes A1, A2, A4) | Synthetic aviation fuel pathways (FT-SPK, HEFA-SPK, FT-SPK/A) and $50\%$ aromatic seal-swell blend ceiling |
| [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]] | Prerequisite burner stabilization, orifice flow, Wobbe Index, PC wall burners, SCR/SNCR, NFPA 85 BMS |

### Figures

| Figure | File | Concept shown |
| :--- | :--- | :--- |
| Figure 1 | `ce-lcf-01-fuel-property-envelope.webp` | Laminar burning velocity vs. $\phi$ ($\text{H}_2$, $\text{CH}_3\text{OH}$, $\text{CH}_4$, $\text{NH}_3$) and gravimetric vs. volumetric LHV map |
| Figure 2 | `ce-lcf-02-h2-blend-wobbe-co2.webp` | $\text{H}_2/\text{CH}_4$ volume fraction vs. true $\text{CO}_2$ reduction, Wobbe Index dip, and $3.32\times$ flow surge |
| Figure 3 | `ce-lcf-03-ammonia-rql-nox.webp` | $\text{NH}_3$ emission trade-off ($\text{NO}_x$, $\text{NH}_3$ slip, $\text{N}_2\text{O}$) vs. $\phi$ and RQL combustor + partial cracker schematic |
| Figure 4 | `ce-lcf-04-ptx-synthetic-pathways.webp` | Power-to-X (PtX) fuel synthesis pathways and well-to-tank efficiency ladder |
| Figure 5 | `ce-lcf-05-flue-gas-dewpoint-radiation.webp` | Flue-gas $\text{H}_2\text{O}$ fraction and water dew point vs. $\text{H}_2$ blend; radiant-to-convective boiler heat-transfer shift |
| Figure 6 | `ce-lcf-06-combustor-architectures.webp` | Low-carbon burner architectures: $\text{H}_2$ micromix, $\text{NH}_3$ RQL swirl, and coal-$\text{NH}_3$ co-firing wall burner |

[^1]: **Standard gas reference temperature.** Throughout this pack, normal cubic meters ($\text{Nm}^3$[^1]) and gas Wobbe Index values use the ISO/DIN standard of $0\ ^\circ\text{C}$ ($273.15\text{ K}$) and $101.325\text{ kPa}$ ($V_m = 22.414\text{ Nm}^3\text{/kmol}$). Philippine DENR-EMB emission regulations under RA 8749 define $\text{Ncm}$ at $25\ ^\circ\text{C}$ ($298.15\text{ K}$, $V_m = 24.465\text{ m}^3\text{/kmol}$), as noted in [[Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control]]. Always match the reference temperature stated in the problem.
