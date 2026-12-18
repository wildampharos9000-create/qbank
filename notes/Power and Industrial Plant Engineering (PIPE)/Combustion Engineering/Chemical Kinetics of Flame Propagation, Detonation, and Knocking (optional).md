---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Combustion & flue gas analysis"
subtopic:
  - "Ignition & burning"
  - "Combustion chemistry & air requirements"
concepts:
  - Global vs. elementary chemical kinetics and law of mass action
  - Arrhenius rate law, activation energy, and thermal runaway
  - Chain initiation, propagation, branching, and termination (H2-O2 explosion peninsula)
  - Laminar premixed flame structure (preheat and reaction zones), flame speed, and flame thickness
  - Mallard-Le Chatelier thermal theory and Metghalchi-Keck temperature-pressure scaling
  - Wall quenching, Peclet number, flammability limits, Le Chatelier mixing rule, and flashback vs. blowoff
  - Turbulent flame speed, Damkohler and Karlovitz numbers, and the Borghi-Peters regime diagram
  - Rankine-Hugoniot analysis, Rayleigh line, deflagration vs. detonation, Chapman-Jouguet state, and ZND structure
  - Spark-ignition end-gas autoignition, Livengood-Wu knock integral, Douaud-Eyzat correlation, and octane vs. cetane ratings
sources:
  - "Turns, An Introduction to Combustion: Concepts and Applications, 3rd ed. (2012), Ch. 4, 5, 8, 12, and 16"
  - "Glassman, Yetter & Glumac, Combustion, 5th ed. (2014), Ch. 2, 3, 4, and 5"
  - "Heywood, Internal Combustion Engine Fundamentals, 2nd ed. (2018), Ch. 9 and 10"
  - "Law, Combustion Physics (2006), Ch. 7 and 14"
status: unread
board-subject: PIPE
tags:
  - Combustion-and-flue-gas-analysis
  - Chemical-kinetics
  - Flame-propagation
  - Detonation
  - Engine-knock
  - Optional-reading
needs:
  - "[[Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature]]"
---

# Chemical Kinetics of Flame Propagation, Detonation, and Knocking (optional)

> [!abstract] Overview
> - **Section 1** explains why thermodynamically favorable fuel-air mixtures do not burn at room temperature, develops the Arrhenius rate law and chain-branching kinetics, and maps the $\text{H}_2$-$\text{O}_2$ explosion peninsula.
> - **Section 2** examines 1D laminar premixed flame anatomy, derives the thermal scaling of laminar flame speed ($S_L$) and flame thickness ($\delta_L$), and applies Bunsen cone geometry and Metghalchi-Keck pressure-temperature scaling.
> - **Section 3** covers wall quenching via the critical Peclet number ($\text{Pe}_q$), flammability limits and Le Chatelier's mixing rule, minimum ignition energy, and burner stability against flashback and blowoff.
> - **Section 4** extends flame propagation into turbulent engine and combustor flows using Damköhler's flamelet scaling, the Damköhler ($\text{Da}$) and Karlovitz ($\text{Ka}$) numbers, and the Borghi-Peters regime diagram.
> - **Section 5** derives the Rankine-Hugoniot curve and Rayleigh line to separate subsonic deflagrations from supersonic Chapman-Jouguet (CJ) detonations and details the ZND shock-induction-reaction structure.
> - **Section 6** connects chemical kinetics to engine hardware: spark-ignition (SI) end-gas knock, the Livengood-Wu integral, the Douaud-Eyzat ignition delay correlation, and the kinetic opposition between octane and cetane ratings.
> - **Worked examples** verify Arrhenius methane oxidation rates, Bunsen cone and engine $S_L$ scaling, quenching and flashback limits, turbulent regime classification, CJ detonation wave properties, and SI knock onset for RON 91 vs. RON 95 fuel.

**Sources.** Turns, *An Introduction to Combustion: Concepts and Applications*, 3rd ed. (2012), Ch. 4, 5, 8, 12, and 16 (*Turns 3e*); Glassman, Yetter, and Glumac, *Combustion*, 5th ed. (2014), Ch. 2 to 5 (*Glassman 5e*); Heywood, *Internal Combustion Engine Fundamentals*, 2nd ed. (2018), Ch. 9 and 10 (*Heywood 2e*); and Law, *Combustion Physics* (2006), Ch. 7 and 14 (*Law 2006*).

**How to read this pack.** Sections 1 through 3 build the molecular and laminar-flame physics that govern burning rate, quenching, and burner stability. Sections 4 through 6 apply those kinetics to turbulent engines, supersonic detonations, and knock prediction. Work through each worked example in order, then use the Board-Exam Solving Guide and Appendix A to consolidate the governing equations.

**Assumed background.** Standard enthalpies of formation ($\bar{h}_f^\circ$), heating values (HHV and LHV), and adiabatic flame temperature ($T_{\text{ad}}$) from [[Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature]]; stoichiometric air-fuel balancing and equivalence ratio ($\phi$) from [[Combustion and Flue Gas Analysis]]; fuel classes from [[Fuels and Their Properties]]; and Gibbs free energy spontaneity from [[Energy, Thermochemistry, and Chemical Thermodynamics]].

## 1. Chemical Kinetics, Arrhenius Law, and Chain-Branching Mechanisms

Open the valve on a kitchen LPG cylinder for two seconds into a cool room and nothing happens. Even though [[Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature]] shows that hydrocarbon oxidation releases roughly $45{,}000\text{–}50{,}000\ \text{kJ/kg}$ with a strongly negative Gibbs free energy change ($\Delta G^\circ \ll 0$), the mixed fuel and air sit indefinitely without igniting. Thermodynamics predicts only the final equilibrium state and energy release; it says nothing about **how fast** the molecules cross the energy barrier that separates reactants from products. **Chemical kinetics** supplies the time scale of combustion. *(Turns 3e, Ch. 4, pp. 113–115)*

To break stable $\text{C}-\text{H}$ and $\text{O}=\text{O}$ bonds, colliding reactant molecules must carry kinetic energy exceeding a threshold called the **activation energy** ($E_a$). At $298\ \text{K}$, almost no molecules in a Boltzmann speed distribution clear that barrier, so the reaction rate is effectively zero. Raising the gas temperature via a spark plug or hot pilot flame shifts the high-energy tail of the distribution exponentially upward, triggering rapid heat release that heats the gas further in a self-accelerating feedback loop known as **thermal runaway**. *(Glassman 5e, Ch. 2, pp. 41–44)*

### 1.1 Global vs. Elementary Reactions and the Arrhenius Rate Law

In [[Combustion and Flue Gas Analysis]], methane combustion is written as one overall stoichiometric balance, $\text{CH}_4 + 2\text{O}_2 \rightarrow \text{CO}_2 + 2\text{H}_2\text{O}$. In reality, one $\text{CH}_4$ molecule and two $\text{O}_2$ molecules never collide simultaneously and snap into $\text{CO}_2$ and $\text{H}_2\text{O}$. Real oxidation proceeds through hundreds of **elementary reactions** involving short-lived, highly reactive fragments called **free radicals** ($\text{H}$, $\text{O}$, $\text{OH}$, $\text{HO}_2$, $\text{CH}_3$). Engineers use **global reactions** with curve-fitted exponents when full elementary mechanisms (such as GRI-Mech 3.0 with 53 species and 325 reactions for methane) are too heavy for hand or CFD calculation. *(Turns 3e, Ch. 4, pp. 115–119)*

> [!info] Law of mass action and Arrhenius rate constant
> For a general elementary reaction $aA + bB \xrightarrow{k_f} cC + dD$, the forward reaction rate is proportional to the product of reactant molar concentrations raised to their stoichiometric molecularities ($a$ and $b$). For a **global** reaction, the exponents $n$ and $m$ are empirical reaction orders that can be fractional or even negative.
>
> The temperature dependence of the rate constant $k(T)$ follows the **modified Arrhenius law**:
>
> Formula: $\dot{\omega}_F = -k(T)[A]^n[B]^m$, where $k(T) = A T^b \exp\!\left(-\frac{E_a}{R_u T}\right)$
>
> Units: $\dot{\omega}_F$ in $\text{kmol/m}^3\cdot\text{s}$ (or $\text{mol/cm}^3\cdot\text{s}$); $E_a$ in $\text{kJ/kmol}$ (or $\text{cal/mol}$); $R_u = 8.31447\ \text{kJ/kmol}\cdot\text{K}$; units of $A$ depend on overall reaction order $n + m$ (for $n + m = 1$, $k$ has units of $\text{s}^{-1}$).
>
> *(Turns 3e, Ch. 4, pp. 117–121; Glassman 5e, Ch. 2, pp. 42–45)*

> [!tip] Quick fact
> For an **elementary** reaction, the reaction orders equal the stoichiometric coefficients ($n = a$, $m = b$). For a **global** reaction (such as Westbrook-Dryer single-step methane oxidation, $n_{\text{CH}_4} = -0.3$ and $m_{\text{O}_2} = 1.3$), the exponents are curve fits to flame-speed data and never equal the stoichiometric coefficients. *(Turns 3e, Ch. 5, pp. 156–158)*

### 1.2 Chain Reactions and the $\text{H}_2$-$\text{O}_2$ Explosion Peninsula

Combustion proceeds rapidly not only because temperature rises, but also because the radical pool multiplies exponentially through **chain-branching** steps. Every elementary step in a radical mechanism falls into one of four classes *(Glassman 5e, Ch. 2, pp. 50–53)*:

| Step class | Radical count change | Representative $\text{H}_2$-$\text{O}_2$ elementary reaction | Physical role |
|---|---|---|---|
| **Chain initiation** | $0 \rightarrow 2$ | $\text{H}_2 + \text{O}_2 \rightarrow \text{HO}_2 + \text{H}$ | Creates the first radicals from stable reactants (high $E_a$) |
| **Chain propagation** | $1 \rightarrow 1$ | $\text{OH} + \text{H}_2 \rightarrow \text{H}_2\text{O} + \text{H}$ | Converts fuel to products while conserving radical count |
| **Chain branching** | $1 \rightarrow 2$ | $\text{H} + \text{O}_2 \rightarrow \text{OH} + \text{O}$ | Multiplies the radical pool exponentially; drives flame speed |
| **Chain termination** | $1 \rightarrow 0$ or $2 \rightarrow 0$ | $\text{H} + \text{O}_2 + \text{M} \rightarrow \text{HO}_2 + \text{M}$ | Removes active radicals via three-body collisions or wall adsorption |

The single most important branching reaction in all hydrogen and hydrocarbon combustion is $\text{H} + \text{O}_2 \rightarrow \text{OH} + \text{O}$ ($E_a \approx 70\ \text{kJ/mol}$). Its direct competitor is the pressure-dependent three-body termination step $\text{H} + \text{O}_2 + \text{M} \rightarrow \text{HO}_2 + \text{M}$ (nearly zero activation energy), where $\text{M}$ is any third-body molecule that carries away excess bond energy so the new $\text{HO}_2$ molecule does not immediately break apart. *(Turns 3e, Ch. 5, pp. 150–153)*

This competition creates the famous **$\text{H}_2$-$\text{O}_2$ explosion peninsula** on a $P$-$T$ diagram. At a fixed temperature near $800\ \text{K}$, raising pressure from near vacuum crosses three distinct boundaries *(Glassman 5e, Ch. 3, pp. 87–95)*:

1. **First explosion limit (low pressure, $< 0.01\ \text{atm}$):** Mean free paths are long, so radicals diffuse to the vessel walls and terminate before colliding with $\text{O}_2$. Raising pressure slows wall diffusion until branching wins and the mixture explodes.
2. **Second explosion limit (intermediate pressure, $\sim 0.05\text{–}0.5\ \text{atm}$):** Higher pressure increases the concentration of third bodies $[\text{M}]$, so the three-body rate $k_{\text{term}}[\text{H}][\text{O}_2][\text{M}]$ grows as $P^3$ while the two-body branching rate grows only as $P^2$. Surprisingly, **compressing the mixture further quenches the explosion** into slow reaction.
3. **Third explosion limit (high pressure, $> 1\ \text{atm}$):** At high pressures, $\text{HO}_2$ can no longer reach the wall to terminate; instead it reacts with $\text{H}_2$ to form $\text{H}_2\text{O}_2$, which decomposes into two $\text{OH}$ radicals ($\text{H}_2\text{O}_2 + \text{M} \rightarrow 2\text{OH} + \text{M}$). That step restores branching alongside thermal runaway.

![[kinetics-01-arrhenius-explosion-limits.webp|620]]
*A. Exponential Arrhenius sensitivity of $k(T)/k(1500\ \text{K})$ for three activation energies, with the $3{,}356\times$ jump for methane between $1000\ \text{K}$ and $1500\ \text{K}$. B. $\text{H}_2$-$\text{O}_2$ $P$-$T$ explosion peninsula showing the first, second, and third explosion limits. Based on Turns 3e, Ch. 4–5 and Glassman 5e, Fig. 3.1.*

> [!tip] Quick fact
> The **crossover temperature** where $\text{H} + \text{O}_2 \rightarrow \text{OH} + \text{O}$ overtakes $\text{H} + \text{O}_2 + \text{M} \rightarrow \text{HO}_2 + \text{M}$ sits near $950\ \text{K}$ at $1\ \text{atm}$ and rises with pressure (to roughly $1300\ \text{K}$ at $20\ \text{atm}$). Below this crossover temperature, hydrocarbon oxidation slows unless low-temperature peroxy-radical paths take over (Section 6). *(Law 2006, Ch. 3, pp. 90–93)*

> [!example] Worked Example 1. Arrhenius Temperature Sensitivity and Global Methane Oxidation Rate
> Westbrook and Dryer (1981) correlated single-step global methane oxidation ($\text{CH}_4 + 2\text{O}_2 \rightarrow \text{CO}_2 + 2\text{H}_2\text{O}$) with $A = 1.3 \times 10^8\ \text{s}^{-1}$, $b = 0$, $E_a = 48.4\ \text{kcal/mol}$, $n = -0.3$, and $m = 1.3$. For a stoichiometric $\text{CH}_4$-air mixture at $1\ \text{atm}$ ($101.325\ \text{kPa}$), determine: (a) the ratio of the rate constant at $1500\ \text{K}$ to that at $1000\ \text{K}$, (b) the molar consumption rate $\dot{\omega}_{\text{CH}_4}$ at $1500\ \text{K}$, and (c) the characteristic chemical time $\tau_{\text{chem}} = [\text{CH}_4]/\dot{\omega}_{\text{CH}_4}$ at $1500\ \text{K}$. *(Turns 3e, Ch. 5, pp. 157–158, board-format calculation)*
>
> **Basis.** Ideal gas mixture, $R_u = 8.31447\ \text{kJ/kmol}\cdot\text{K}$, $1\ \text{cal} = 4.184\ \text{J}$, stoichiometric air composition $\text{O}_2 + 3.76\,\text{N}_2$.
>
> **Step 1. Convert activation energy to SI units**
> $$E_a = (48.4\ \text{kcal/mol})(4.184\ \text{kJ/kcal})(1000\ \text{mol/kmol}) = 202{,}506\ \text{kJ/kmol}$$
>
> **Step 2. Evaluate $k(1000\ \text{K})$, $k(1500\ \text{K})$, and their ratio**
> $$k(1000\ \text{K}) = (1.3 \times 10^8\ \text{s}^{-1}) \exp\!\left(-\frac{202{,}506}{(8.31447)(1000)}\right) = 3.438 \times 10^{-3}\ \text{s}^{-1}$$
> $$k(1500\ \text{K}) = (1.3 \times 10^8\ \text{s}^{-1}) \exp\!\left(-\frac{202{,}506}{(8.31447)(1500)}\right) = 11.54\ \text{s}^{-1}$$
> $$\frac{k(1500\ \text{K})}{k(1000\ \text{K})} = \frac{11.54}{3.438 \times 10^{-3}} = 3{,}356$$
>
> **Step 3. Find reactant molar concentrations at $1500\ \text{K}$ and $101.325\ \text{kPa}$**
> Stoichiometric reaction: $\text{CH}_4 + 2(\text{O}_2 + 3.76\,\text{N}_2) \rightarrow \text{CO}_2 + 2\text{H}_2\text{O} + 7.52\,\text{N}_2$, so $N_{\text{react}} = 1 + 2 + 7.52 = 10.52\ \text{kmol}$.
> $$C_{\text{tot}} = \frac{P}{R_u T} = \frac{101.325\ \text{kPa}}{(8.31447\ \text{kJ/kmol}\cdot\text{K})(1500\ \text{K})} = 8.124 \times 10^{-3}\ \text{kmol/m}^3$$
> $$[\text{CH}_4] = \left(\frac{1}{10.52}\right)(8.124 \times 10^{-3}) = 7.723 \times 10^{-4}\ \text{kmol/m}^3$$
> $$[\text{O}_2] = \left(\frac{2}{10.52}\right)(8.124 \times 10^{-3}) = 1.545 \times 10^{-3}\ \text{kmol/m}^3$$
>
> **Step 4. Compute consumption rate and characteristic chemical time**
> Because overall order $n + m = -0.3 + 1.3 = 1.0$, the concentration unit cancels cleanly and $A$ applies directly in $\text{kmol/m}^3$:
> $$\dot{\omega}_{\text{CH}_4} = (11.54\ \text{s}^{-1})(7.723 \times 10^{-4})^{-0.3}(1.545 \times 10^{-3})^{1.3} = 0.0219\ \text{kmol/m}^3\cdot\text{s}$$
> $$\tau_{\text{chem}} = \frac{[\text{CH}_4]}{\dot{\omega}_{\text{CH}_4}} = \frac{7.723 \times 10^{-4}\ \text{kmol/m}^3}{0.0219\ \text{kmol/m}^3\cdot\text{s}} = 0.0352\ \text{s} = 35.2\ \text{ms}$$
>
> > [!success] Answer
> > (a) $k(1500\ \text{K})/k(1000\ \text{K}) = 3{,}356$; (b) $\dot{\omega}_{\text{CH}_4} = 0.0219\ \text{kmol/m}^3\cdot\text{s}$; (c) $\tau_{\text{chem}} = 35.2\ \text{ms}$.

## 2. Laminar Premixed Flames: Structure, Flame Speed, and Thermal Theory

Look at the sharp blue inner cone sitting on top of a laboratory Bunsen burner or an industrial premixed gas burner. Inside the metal tube, fuel and air have already mixed at the molecular level before reaching the port. The thin glowing blue sheet (often less than $1\ \text{mm}$ thick) is a **self-sustaining combustion wave** propagating downward into the fresh gas at the exact speed the gas flows upward, which holds the cone stationary in space. Without that balance between flame propagation and incoming flow velocity, the flame either dives inside the pipe (flashback) or lifts off and extinguishes (blowoff). *(Turns 3e, Ch. 8, pp. 255–258)*

### 2.1 Anatomy of a 1D Laminar Premixed Flame

In a coordinate frame moving with a flat, steady 1D laminar flame, fresh reactants enter from the left at temperature $T_u$ and velocity $S_L$, and hot burned products exit to the right at temperature $T_b \approx T_{\text{ad}}$ (from [[Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature]]) and velocity $u_b = (\rho_u / \rho_b) S_L$. Because density drops by a factor of $5$ to $8$ across the flame as gas heats from $300\ \text{K}$ to $\sim 2200\ \text{K}$, the burned gas accelerates by a factor of $5$ to $8$ while static pressure stays nearly constant (dropping by only a few pascals). *(Turns 3e, Ch. 8, pp. 259–263)*

The flame sheet itself divides into two distinct zones:
- **Preheat zone:** Thermal conduction from the hot reaction zone behind heats the cold incoming reactants from $T_u$ up to an ignition temperature $T_i$. Because $T$ is still low, the Arrhenius reaction rate is negligible here; heat conduction balances convective enthalpy transport.
- **Reaction zone:** Once the gas crosses $T_i$, chain-branching kinetics turn on sharply. Fuel is consumed rapidly over a thin layer (often $\sim 1/10$ of the total flame thickness $\delta_L$), radicals peak and recombine, and the chemical heat release drives the temperature up to $T_b$.

> [!info] Laminar flame speed ($S_L$) and flame thickness ($\delta_L$)
> **Laminar flame speed** ($S_L$, also called laminar burning velocity) is the speed at which a flat, unstretched, adiabatic combustion wave propagates normal to itself into a quiescent, unburned premixed gas. It is a **physicochemical property** of the fuel-oxidizer mixture, depending only on fuel type, equivalence ratio $\phi$, unburned temperature $T_u$, and pressure $P$.
>
> **Thermal flame thickness** ($\delta_L$) is the spatial width across which temperature rises from $T_u$ to $T_b$, defined experimentally from the maximum temperature gradient:
>
> Formula: $\delta_L = \frac{T_b - T_u}{(dT/dx)_{\max}} \approx \frac{2\alpha}{S_L}$
>
> Units: $S_L$ in $\text{m/s}$ or $\text{cm/s}$; $\delta_L$ in $\text{mm}$ (typically $0.1\text{–}1.0\ \text{mm}$ at $1\ \text{atm}$); $\alpha = k/(\rho c_p)$ in $\text{m}^2/\text{s}$.
>
> *(Turns 3e, Ch. 8, pp. 258–266; Glassman 5e, Ch. 4, pp. 151–156)*

### 2.2 Mallard-Le Chatelier Thermal Theory and Scaling Laws

A simple 1D energy balance across the preheat zone explains why $S_L$ scales the way it does. In Mallard and Le Chatelier's (1883) thermal model, the heat conducted forward from the reaction zone into the preheat zone must equal the sensible enthalpy rate needed to raise the incoming mass flux $\dot{m}'' = \rho_u S_L$ from $T_u$ to $T_i$ *(Turns 3e, Ch. 8, pp. 263–268; Glassman 5e, Ch. 4, pp. 156–159)*:

$$\rho_u S_L c_p (T_i - T_u) = k \frac{T_b - T_i}{\delta_r}$$

Inside the reaction zone of thickness $\delta_r$, the incoming fuel mass flux must be consumed by the average reaction rate $\bar{\dot{\omega}}_F''$ (in $\text{kg/m}^3\cdot\text{s}$), so $\rho_u S_L = \bar{\dot{\omega}}_F'' \delta_r / Y_{F,u}$, or $\delta_r \propto \rho_u S_L / \bar{\dot{\omega}}$. Substituting $\delta_r$ into the preheat balance and solving for $S_L$ gives the foundational thermal scaling law of premixed flames:

$$S_L \propto \sqrt{\alpha \, \frac{\bar{\dot{\omega}}}{\rho_u}} \qquad \text{and} \qquad \delta_L \propto \frac{\alpha}{S_L} \propto \sqrt{\frac{\alpha \rho_u}{\bar{\dot{\omega}}}}$$

where $\alpha = k / (\rho_u c_p)$ is the thermal diffusivity. This single square-root relation predicts all three engineering dependencies of $S_L$:

1. **Equivalence ratio ($\phi$):** Both $T_{\text{ad}}$ and $\bar{\dot{\omega}}$ peak near $\phi \approx 1.05\text{–}1.10$ (slightly rich, where dissociation suppresses $T_{\text{ad}}$ less than excess fuel boosts radical concentration and thermal diffusivity). Thus $S_L$ forms a bell-shaped curve peaking slightly rich of stoichiometric.
2. **Unburned temperature ($T_u$):** Raising $T_u$ increases $T_b$, which boosts $\bar{\dot{\omega}}$ exponentially via Arrhenius kinetics and increases $\alpha$. Therefore $S_L$ increases strongly with $T_u$.
3. **Pressure ($P$):** Thermal diffusivity scales as $\alpha \propto P^{-1}$, while $\bar{\dot{\omega}}/\rho_u \propto P^{n-1}$ for overall reaction order $n$. Hence $S_L \propto P^{(n/2) - 1}$. Because most hydrocarbon-air flames have effective $n \approx 1.5\text{–}1.8$, **raising pressure slightly lowers $S_L$** (negative exponent $\beta_P \approx -0.15$ to $-0.4$), while thinning the flame sharply ($\delta_L \propto P^{-n/2}$).[^pressure-sl]

In engine and gas-turbine calculations, engineers apply the **Metghalchi-Keck power-law correlation** relative to a reference state ($T_{\text{ref}} = 298\ \text{K}$, $P_{\text{ref}} = 1\ \text{atm}$) *(Heywood 2e, Ch. 9, pp. 402–404; Turns 3e, Ch. 8, pp. 274–278)*:

$$S_L(T_u, P) = S_{L,\text{ref}} \left(\frac{T_u}{T_{\text{ref}}}\right)^{\alpha_T} \left(\frac{P}{P_{\text{ref}}}\right)^{\beta_P}$$

Typical stoichiometric reference values for common fuels in air at $298\ \text{K}$ and $1\ \text{atm}$ are summarized below *(Turns 3e, Table 8.2 & 8.3, pp. 275–295; Glassman 5e, Ch. 4, pp. 166–185)*:

| Fuel | Formula | Stoich. $S_L$ ($\text{cm/s}$) | $T_{\text{ad}}$ ($\text{K}$) | LFL (% vol) | UFL (% vol) | Quenching distance $d_q$ ($\text{mm}$) |
|---|---|---:|---:|---:|---:|---:|
| Methane | $\text{CH}_4$ | $38\text{–}40$ | $2226$ | $5.0$ | $15.0$ | $2.0\text{–}2.5$ |
| Propane | $\text{C}_3\text{H}_8$ | $43\text{–}44$ | $2267$ | $2.1$ | $9.5$ | $1.8\text{–}2.0$ |
| Iso-octane | $\text{C}_8\text{H}_{18}$ | $40\text{–}41$ | $2276$ | $1.1$ | $6.0$ | $1.9\text{–}2.1$ |
| Acetylene | $\text{C}_2\text{H}_2$ | $140\text{–}155$ | $2540$ | $2.5$ | $81.0$ | $0.6\text{–}0.8$ |
| Hydrogen | $\text{H}_2$ | $210\text{–}290$ | $2380$ | $4.0$ | $75.0$ | $0.6$ |

*Representative stoichiometric premixed flame properties in air at $298\ \text{K}$ and $1\ \text{atm}$. Data compiled from Turns 3e, Ch. 8 and Glassman 5e, Ch. 4.*

![[kinetics-02-laminar-flame-structure.webp|620]]
*A. Spatial profiles of normalized temperature, fuel and product mass fractions, and chemical reaction rate across a 1D laminar premixed flame. B. Laminar flame speed $S_L$ versus equivalence ratio $\phi$ for methane, propane, and iso-octane in air at $298\ \text{K}$ and $1\ \text{atm}$. Based on Turns 3e, Figs. 8.3 and 8.11.*

> [!tip] Quick fact
> Most alkane hydrocarbons ($\text{CH}_4$, $\text{C}_3\text{H}_8$, gasoline/iso-octane) have nearly identical stoichiometric laminar flame speeds of **$38\text{–}44\ \text{cm/s}$** at ambient conditions. Hydrogen ($210\text{–}290\ \text{cm/s}$) burns five to seven times faster because $\text{H}_2$ has huge mass/thermal diffusivity and fast chain branching, which makes hydrogen burners far more prone to flashback. *(Turns 3e, Ch. 8, pp. 274–276)*

> [!example] Worked Example 2. Bunsen Burner Cone Angle and Engine Laminar Flame Speed Scaling
> A stoichiometric propane-air mixture ($\phi = 1.0$, $S_{L,\text{ref}} = 0.43\ \text{m/s}$ at $298\ \text{K}$ and $1\ \text{atm}$) flows through a circular Bunsen burner tube of inner diameter $D = 10\ \text{mm}$ at a volumetric flow rate of $\dot{V} = 2.5\ \text{L/min}$.
> (a) Assuming a uniform exit velocity profile, calculate the average exit speed $U_{\text{avg}}$, the half-cone angle $\alpha$, the full apex angle $2\alpha$, and the cone height $H$.
> (b) If the same stoichiometric propane-air mixture is compressed inside a spark-ignition engine cylinder to $T_u = 650\ \text{K}$ and $P = 15\ \text{atm}$, estimate $S_L$ using the Metghalchi-Keck exponents $\alpha_T = 2.13$ and $\beta_P = -0.17$. *(Turns 3e, Ch. 8, pp. 256–278; Heywood 2e, Ch. 9, pp. 402–404)*
>
> **Basis.** Steady, unstretched conical flame where the normal component of incoming flow velocity equals $S_L$ ($S_L = U_{\text{avg}} \sin \alpha$); Metghalchi-Keck power law with $T_{\text{ref}} = 298\ \text{K}$, $P_{\text{ref}} = 1\ \text{atm}$.
>
> **Step 1. Tube cross-sectional area and average gas velocity**
> $$A = \frac{\pi D^2}{4} = \frac{\pi (0.010\ \text{m})^2}{4} = 7.854 \times 10^{-5}\ \text{m}^2$$
> $$\dot{V} = \frac{2.5 \times 10^{-3}\ \text{m}^3}{60\ \text{s}} = 4.167 \times 10^{-5}\ \text{m}^3/\text{s}$$
> $$U_{\text{avg}} = \frac{\dot{V}}{A} = \frac{4.167 \times 10^{-5}\ \text{m}^3/\text{s}}{7.854 \times 10^{-5}\ \text{m}^2} = 0.5305\ \text{m/s}$$
>
> **Step 2. Cone half-angle $\alpha$ and cone height $H$**
> $$\sin \alpha = \frac{S_{L,\text{ref}}}{U_{\text{avg}}} = \frac{0.43\ \text{m/s}}{0.5305\ \text{m/s}} = 0.8105$$
> $$\alpha = \arcsin(0.8105) = 54.15^\circ \implies 2\alpha = 108.3^\circ$$
> $$H = \frac{D/2}{\tan \alpha} = \frac{5.0\ \text{mm}}{\tan(54.15^\circ)} = 3.61\ \text{mm}$$
>
> **Step 3. Scale $S_L$ to engine compression conditions ($650\ \text{K}$, $15\ \text{atm}$)**
> $$S_L(650\ \text{K}, 15\ \text{atm}) = (0.43\ \text{m/s})\left(\frac{650\ \text{K}}{298\ \text{K}}\right)^{2.13}\left(\frac{15\ \text{atm}}{1\ \text{atm}}\right)^{-0.17}$$
> $$S_L = (0.43)(5.265)(0.6310) = 1.43\ \text{m/s} \ (143\ \text{cm/s})$$
>
> > [!success] Answer
> > (a) $U_{\text{avg}} = 0.531\ \text{m/s}$, $\alpha = 54.2^\circ$ ($2\alpha = 108.3^\circ$), $H = 3.61\ \text{mm}$; (b) $S_L = 1.43\ \text{m/s}$ (the strong temperature rise more than offsets the modest negative pressure exponent).

## 3. Quenching, Flammability Limits, Ignition, and Flame Stabilization

Inside a petrol storage tank vent pipe sits a stack of crimped stainless-steel ribbons forming narrow passages roughly $0.5\ \text{mm}$ wide: a **flame arrestor**. If lightning ignites vapor outside the vent, the flame rushes down the pipe, hits the fine metal passages, and dies instantly before reaching the tank. The exact same physics happens inside every automotive engine cylinder: the flame cannot squeeze into the narrow $0.3\text{–}0.5\ \text{mm}$ ring-land crevice between the piston crown and cylinder liner, leaving a pocket of unburned fuel that escapes into the exhaust as unburned hydrocarbon (HC) emissions. *(Turns 3e, Ch. 8, pp. 287–291; Heywood 2e, Ch. 11, pp. 605–608)*

### 3.1 Wall Quenching and the Critical Peclet Number

A flame survives only while chemical heat release in its reaction zone exceeds heat lost to the surroundings. When a flame enters a narrow slot or tube of spacing $d$, the cold walls absorb heat by conduction and destroy active radicals on contact. Shrinking $d$ increases the surface-area-to-volume ratio ($A_w / V \propto 1/d$) until heat loss rate overtakes chemical heat generation rate and the flame extinguishes. *(Turns 3e, Ch. 8, pp. 287–292)*

> [!info] Quenching distance ($d_q$) and critical Peclet number ($\text{Pe}_q$)
> The **quenching distance** ($d_q$) is the maximum spacing between two parallel cold plates (or tube diameter) through which a premixed flame cannot propagate. Balancing heat generation in the flame against conduction to the walls yields a nearly universal dimensionless criterion called the **critical Peclet number**:
>
> Formula: $\text{Pe}_q = \frac{S_L \, d_q}{\alpha_u} \approx 40\text{–}60$ (typically $\sim 40$ for parallel plates, $\sim 60$ for circular tubes)
>
> Units: $d_q$ in $\text{m}$ (or $\text{mm}$); $S_L$ in $\text{m/s}$; $\alpha_u$ in $\text{m}^2/\text{s}$; $\text{Pe}_q$ dimensionless.
>
> *(Turns 3e, Ch. 8, pp. 289–292; Glassman 5e, Ch. 4, pp. 193–196)*

Because $\alpha_u \propto P^{-1}$ and $S_L$ varies only weakly with pressure, $d_q = \text{Pe}_q \alpha_u / S_L$ scales roughly as **$d_q \propto P^{-1}$**. Raising pressure from $1\ \text{atm}$ to $10\ \text{atm}$ shrinks the quenching distance by nearly a factor of ten, which is why high-pressure flame arrestors require much finer mesh openings than atmospheric vents. *(Glassman 5e, Ch. 4, pp. 195–196)*

### 3.2 Flammability Limits and Le Chatelier's Mixing Rule

Even in an infinitely wide space far from any wall, a premixed fuel-air cloud will not sustain a flame if the mixture is too lean or too rich. Near the **lower flammability limit (LFL)** or **upper flammability limit (UFL)**, the diluted flame temperature drops so low (typically below $\sim 1400\text{–}1500\ \text{K}$ for hydrocarbons) that radiative heat loss from $\text{CO}_2$ and $\text{H}_2\text{O}$ plus stretch extinguish the wave. *(Turns 3e, Ch. 8, pp. 293–295)*

When a fuel stream blends multiple combustible gases (such as natural gas mixed with hydrogen or biogas), engineers estimate the mixture's lower flammability limit using **Le Chatelier's mixing rule** *(Glassman 5e, Ch. 4, pp. 188–190)*:

$$\text{LFL}_{\text{mix}} = \frac{1}{\displaystyle\sum_{i} \frac{x_i}{\text{LFL}_i}}$$

where $x_i$ is the mole (volume) fraction of combustible species $i$ on a fuel-only basis ($\sum x_i = 1$) and $\text{LFL}_i$ is its individual lower flammability limit in air (in % by volume).

### 3.3 Minimum Ignition Energy, Flashback, and Blowoff

To start a self-propagating flame from a spark plug, the spark must heat a spherical kernel of gas of radius $r \approx d_q / 2$ to the adiabatic flame temperature $T_{\text{ad}}$. If the kernel is smaller than this critical radius, outward heat conduction cools the core faster than chemistry heats it and the kernel dies. The required energy scales as the cube of the quenching distance: $\text{MIE} \propto \rho_u c_p (T_{\text{ad}} - T_u) d_q^3$. For stoichiometric hydrocarbons at $1\ \text{atm}$, $\text{MIE} \approx 0.2\text{–}0.3\ \text{mJ}$; for hydrogen, $\text{MIE} \approx 0.02\ \text{mJ}$ (a tiny static discharge from a person's finger can ignite a hydrogen leak). *(Turns 3e, Ch. 8, pp. 295–299)*

On a premixed burner tube, the flame anchors near the tube rim where the gas velocity inside the boundary layer matches $S_L$. Lewis and von Elbe showed that both **flashback** (flame propagating upstream into the tube) and **blowoff** (flame detaching and blowing out) are governed by the **boundary velocity gradient** at the tube wall *(Turns 3e, Ch. 8, pp. 300–304; Glassman 5e, Ch. 4, pp. 197–202)*:

$$g = \left.\frac{du}{dr}\right|_{\text{wall}} = \frac{4 U_{\text{avg}}}{R} = \frac{8 U_{\text{avg}}}{D} \qquad \text{(for laminar Poiseuille pipe flow)}$$

If $g$ falls below the critical flashback gradient $g_F \approx S_L / d_p$ (where $d_p$ is the wall penetration distance), the flame speed near the wall exceeds the local gas speed and the flame flashes back into the burner. If $g$ exceeds the blowoff gradient $g_B$, the gas flows faster than $S_L$ everywhere near the rim and the flame lifts off.

![[kinetics-03-stability-quenching.webp|620]]
*A. Premixed methane-air burner stability map showing flashback, stable flame, and blowoff regions in terms of equivalence ratio $\phi$ and boundary velocity gradient $g$. B. Quenching distance $d_q$ and minimum ignition energy (MIE) versus $\phi$ for propane-air at $298\ \text{K}$ and $1\ \text{atm}$. Based on Turns 3e, Figs. 8.21, 8.25, and 8.28.*

> [!tip] Quick fact
> For laminar flow in a circular burner tube of diameter $D$, the wall velocity gradient is $g = 8 U_{\text{avg}} / D = 32 \dot{V} / (\pi D^3)$. Doubling the burner diameter at fixed $U_{\text{avg}}$ halves $g$ and pushes the burner toward **flashback**; halving the diameter doubles $g$ and pushes it toward **blowoff**. *(Turns 3e, Ch. 8, pp. 301–303)*

> [!example] Worked Example 3. Quenching Distance, Blended Fuel LFL, and Flashback Velocity
> (a) Estimate the parallel-plate quenching distance $d_q$ for stoichiometric methane-air at $298\ \text{K}$ and $1\ \text{atm}$ given $S_L = 0.40\ \text{m/s}$, $\alpha_u = 2.2 \times 10^{-5}\ \text{m}^2/\text{s}$, and $\text{Pe}_q = 40$.
> (b) A fuel gas blend consists of $80\%$ $\text{CH}_4$ ($\text{LFL} = 5.0\%$) and $20\%$ $\text{H}_2$ ($\text{LFL} = 4.0\%$) by volume. Find the mixture's lower flammability limit $\text{LFL}_{\text{mix}}$.
> (c) Stoichiometric methane-air flows in laminar Poiseuille flow through a $12\ \text{mm}$ ID burner tube whose critical flashback gradient is $g_F = 400\ \text{s}^{-1}$. Find the minimum average gas velocity $U_{\min}$ and minimum volumetric flow rate $\dot{V}_{\min}$ to prevent flashback. *(Turns 3e, Ch. 8, pp. 289–303; Glassman 5e, Ch. 4, pp. 189–201)*
>
> **Basis.** Parallel-plate Peclet criterion $\text{Pe}_q = 40$; Le Chatelier's mixing rule on a fuel-only basis; fully developed laminar tube flow ($g = 8 U_{\text{avg}}/D$).
>
> **Step 1. Quenching distance $d_q$**
> $$d_q = \frac{\text{Pe}_q \, \alpha_u}{S_L} = \frac{(40)(2.2 \times 10^{-5}\ \text{m}^2/\text{s})}{0.40\ \text{m/s}} = 2.20 \times 10^{-3}\ \text{m} = 2.20\ \text{mm}$$
>
> **Step 2. Lower flammability limit of the $80\%\ \text{CH}_4 / 20\%\ \text{H}_2$ blend**
> $$\text{LFL}_{\text{mix}} = \frac{1}{\frac{x_{\text{CH}_4}}{\text{LFL}_{\text{CH}_4}} + \frac{x_{\text{H}_2}}{\text{LFL}_{\text{H}_2}}} = \frac{1}{\frac{0.80}{5.0} + \frac{0.20}{4.0}} = \frac{1}{0.160 + 0.050} = \frac{1}{0.210} = 4.76\%\ \text{by volume}$$
>
> **Step 3. Minimum velocity and flow rate to prevent flashback**
> $$U_{\min} = \frac{g_F D}{8} = \frac{(400\ \text{s}^{-1})(0.012\ \text{m})}{8} = 0.600\ \text{m/s}$$
> $$\dot{V}_{\min} = U_{\min} \frac{\pi D^2}{4} = (0.600\ \text{m/s})\frac{\pi (0.012\ \text{m})^2}{4} = 6.786 \times 10^{-5}\ \text{m}^3/\text{s} = 4.07\ \text{L/min}$$
>
> > [!success] Answer
> > (a) $d_q = 2.20\ \text{mm}$; (b) $\text{LFL}_{\text{mix}} = 4.76\%\ \text{vol}$; (c) $U_{\min} = 0.600\ \text{m/s}$ ($\dot{V}_{\min} = 4.07\ \text{L/min}$).

## 4. Turbulent Flame Propagation and Regime Diagrams

Consider a four-stroke gasoline engine spinning at $3000\ \text{RPM}$ ($50\ \text{rev/s}$) with an $88\ \text{mm}$ bore. Combustion must cross the cylinder in roughly $40^\circ$ of crank rotation, which lasts only $2.2\ \text{ms}$. To travel $44\ \text{mm}$ from a central spark plug to the wall in $2.2\ \text{ms}$, the flame must move at roughly $20\ \text{m/s}$. Yet Worked Example 2 showed that compressed laminar flame speed is only $S_L \approx 1.4\ \text{m/s}$. If engine flames stayed laminar, no car engine could run above a slow idle. Practical engines and gas turbines rely on **turbulence** (swirl, tumble, and squish eddies) to wrinkle and stretch the flame sheet, multiplying its surface area and raising the **turbulent burning velocity** ($S_T$) by an order of magnitude. *(Heywood 2e, Ch. 9, pp. 405–410; Turns 3e, Ch. 12, pp. 443–447)*

### 4.1 Damköhler's Wrinkled-Flamelet Model and Dimensionless Numbers

Turbulence in a combustor is characterized by its root-mean-square velocity fluctuation $u'$ and two length scales: the **integral length scale** $\ell_0$ (size of the largest energy-containing eddies, typically $10\text{–}20\%$ of clearance height or burner diameter) and the **Kolmogorov length scale** $\eta = \ell_0 \, \text{Re}_T^{-3/4}$ (size of the smallest viscous eddies). Comparing these turbulent scales against the laminar flame scales ($S_L$ and $\delta_L$) defines three governing dimensionless numbers *(Turns 3e, Ch. 12, pp. 449–456; Law 2006, Ch. 12, pp. 500–506)*:

> [!info] Turbulent Reynolds ($\text{Re}_T$), Damköhler ($\text{Da}$), and Karlovitz ($\text{Ka}$) numbers
> Under the standard Borghi-Peters simplification ($\nu = \alpha = S_L \delta_L$, i.e., unit Prandtl and Schmidt numbers), the three turbulent combustion numbers connect directly to the velocity ratio $u'/S_L$ and length ratio $\ell_0/\delta_L$:
>
> - **Turbulent Reynolds number:** $\text{Re}_T = \frac{u' \ell_0}{\nu} = \left(\frac{u'}{S_L}\right)\left(\frac{\ell_0}{\delta_L}\right)$ (inertial vs. viscous forces)
> - **Damköhler number:** $\text{Da} = \frac{\tau_{\text{flow}}}{\tau_{\text{chem}}} = \frac{\ell_0 / u'}{\delta_L / S_L} = \left(\frac{\ell_0}{\delta_L}\right)\left(\frac{S_L}{u'}\right)$ (large-eddy turnover time vs. chemical time)
> - **Karlovitz number:** $\text{Ka} = \frac{\tau_{\text{chem}}}{\tau_\eta} = \left(\frac{\delta_L}{\eta}\right)^2 = \left(\frac{u'}{S_L}\right)^{3/2}\left(\frac{\ell_0}{\delta_L}\right)^{-1/2}$ (chemical time vs. smallest Kolmogorov eddy time)
>
> *(Turns 3e, Ch. 12, pp. 452–455; Law 2006, Ch. 12, pp. 502–505)*

When the flame stays thin compared to the smallest eddies ($\delta_L < \eta$, so $\text{Ka} < 1$), turbulence cannot enter the inner reaction zone; it only wrinkles the flame surface. Under **Damköhler's first hypothesis** (large-scale turbulence), the turbulent burning rate scales directly with the wrinkled flame surface area $A_T / A_L$, which gives the classic linear estimate *(Turns 3e, Ch. 12, pp. 458–461)*:

$$\frac{S_T}{S_L} = \frac{A_T}{A_L} \approx 1 + C \frac{u'}{S_L} \qquad (C \approx 1\text{–}2)$$

Because $u'$ inside an IC engine scales nearly linearly with mean piston speed $\bar{S}_p = 2 S N / 60$ (typically $u' \approx 0.5\,\bar{S}_p$), doubling engine RPM automatically doubles $u'$ and roughly doubles $S_T$, keeping combustion duration in crank-angle degrees nearly constant across the engine's speed range. *(Heywood 2e, Ch. 8 & 9, pp. 345, 412–415)*

### 4.2 The Borghi-Peters Regime Diagram

Plotting $u'/S_L$ against $\ell_0/\delta_L$ on log-log axes maps every premixed combustor into five physical regimes *(Turns 3e, Ch. 12, pp. 453–456)*:

1. **Laminar flames ($\text{Re}_T < 1$):** Viscous damping suppresses eddies; flame propagates smoothly at $S_L$.
2. **Wrinkled flamelets ($\text{Re}_T > 1$, $u'/S_L < 1$):** Weak turbulence gently ripples the flame without forming detached pockets.
3. **Corrugated flamelets ($u'/S_L > 1$, $\text{Ka} < 1$):** Eddies strongly fold the flame and pinch off unburned pockets, while the local sheet still burns as a laminar flamelet. Most **spark-ignition engines** operate here.
4. **Thin reaction zones ($1 < \text{Ka} < 100$):** Small Kolmogorov eddies penetrate and thicken the preheat zone, enhancing scalar mixing, while the ultra-thin inner reaction zone ($\delta_r \approx 0.1\,\delta_L$) stays intact. **Lean premixed gas turbines** often operate here.
5. **Broken / distributed reaction zones ($\text{Ka} > 100$):** Intense small-scale eddies rip into the reaction zone itself. They cool radicals and risk local extinction or blowoff.

![[kinetics-04-borghi-peters-regimes.webp|560]]
*Borghi-Peters premixed turbulent combustion regime diagram on log-log axes ($u'/S_L$ vs. $\ell_0/\delta_L$), showing the $\text{Re}_T = 1$, $u'/S_L = 1$, Klimov-Williams ($\text{Ka} = 1$), $\text{Ka} = 100$, and $\text{Da} = 1$ boundaries along with the SI engine operating point from Worked Example 4. Based on Turns 3e, Fig. 12.6 and Peters (2000).*

> [!tip] Quick fact
> The **Klimov-Williams criterion** ($\text{Ka} = 1$) marks the exact line where the Kolmogorov microscale equals the laminar flame thickness ($\eta = \delta_L$). Below $\text{Ka} = 1$, flamelet structure survives intact; above $\text{Ka} = 1$, turbulent eddies begin penetrating the preheat zone. *(Turns 3e, Ch. 12, pp. 454–455)*

> [!example] Worked Example 4. SI Engine Turbulent Flame Speed and Borghi-Peters Regime
> A four-stroke SI engine with stroke $S = 88\ \text{mm}$ runs at $N = 3000\ \text{RPM}$. At ignition near TDC ($650\ \text{K}$, $15\ \text{atm}$), the mixture has laminar flame speed $S_L = 1.40\ \text{m/s}$, kinematic viscosity $\nu = \alpha = 5.6 \times 10^{-6}\ \text{m}^2/\text{s}$, and integral eddy scale $\ell_0 = 4.0\ \text{mm}$. Taking $u' = 0.5\,\bar{S}_p$ and $\delta_L = \nu / S_L$, determine: (a) $\bar{S}_p$ and $u'$, (b) $\text{Re}_T$, $\text{Da}$, $\eta$, and $\text{Ka}$, (c) the combustion regime on the Borghi-Peters diagram, and (d) the Damköhler turbulent flame speed $S_T$ (with $C = 1$). *(Heywood 2e, Ch. 9, pp. 405–415; Turns 3e, Ch. 12, pp. 452–460)*
>
> **Basis.** Unit Prandtl/Schmidt scaling ($\delta_L = \nu/S_L$); Damköhler wrinkled-flamelet relation $S_T = S_L + u'$.
>
> **Step 1. Mean piston speed, turbulence intensity, and flame thickness**
> $$\bar{S}_p = \frac{2 S N}{60} = \frac{2(0.088\ \text{m})(3000\ \text{min}^{-1})}{60\ \text{s/min}} = 8.80\ \text{m/s}$$
> $$u' = 0.5\,\bar{S}_p = (0.5)(8.80\ \text{m/s}) = 4.40\ \text{m/s}$$
> $$\delta_L = \frac{\nu}{S_L} = \frac{5.6 \times 10^{-6}\ \text{m}^2/\text{s}}{1.40\ \text{m/s}} = 4.00 \times 10^{-6}\ \text{m} = 4.00\ \mu\text{m}$$
>
> **Step 2. Dimensionless ratios, $\text{Re}_T$, and $\text{Da}$**
> $$\frac{u'}{S_L} = \frac{4.40}{1.40} = 3.143 \qquad \text{and} \qquad \frac{\ell_0}{\delta_L} = \frac{4.0 \times 10^{-3}\ \text{m}}{4.00 \times 10^{-6}\ \text{m}} = 1{,}000$$
> $$\text{Re}_T = \frac{u' \ell_0}{\nu} = \frac{(4.40\ \text{m/s})(4.0 \times 10^{-3}\ \text{m})}{5.6 \times 10^{-6}\ \text{m}^2/\text{s}} = 3{,}143$$
> $$\text{Da} = \frac{\ell_0 / \delta_L}{u' / S_L} = \frac{1{,}000}{3.143} = 318$$
>
> **Step 3. Kolmogorov length scale $\eta$ and Karlovitz number $\text{Ka}$**
> $$\eta = \ell_0 \, \text{Re}_T^{-3/4} = (4.0 \times 10^{-3}\ \text{m})(3{,}143)^{-0.75} = 9.53 \times 10^{-6}\ \text{m} = 9.53\ \mu\text{m}$$
> $$\text{Ka} = \left(\frac{\delta_L}{\eta}\right)^2 = \left(\frac{4.00\ \mu\text{m}}{9.53\ \mu\text{m}}\right)^2 = 0.176 \approx 0.18$$
>
> **Step 4. Regime classification and turbulent flame speed**
> Since $\text{Re}_T = 3{,}143 > 1$, $u'/S_L = 3.14 > 1$, and $\text{Ka} = 0.18 < 1$, the engine operates in the **Corrugated Flamelets** regime ($\delta_L < \eta$).
> $$S_T \approx S_L + u' = 1.40 + 4.40 = 5.80\ \text{m/s}$$
>
> > [!success] Answer
> > (a) $\bar{S}_p = 8.80\ \text{m/s}$, $u' = 4.40\ \text{m/s}$; (b) $\text{Re}_T = 3{,}143$, $\text{Da} = 318$, $\eta = 9.53\ \mu\text{m}$, $\text{Ka} = 0.18$; (c) **Corrugated Flamelets** regime; (d) $S_T \approx 5.80\ \text{m/s}$.[^st-apparent]

## 5. Deflagration, Detonation, and Rankine-Hugoniot Analysis

When natural gas leaks inside a long industrial pipe or mine shaft and ignites at one end, the flame starts as a gentle subsonic laminar flame moving at $0.4\ \text{m/s}$. As expanding burned gases push the unburned mixture ahead of the flame past valves, flanges, and pipe bends, turbulence intensifies, the flame accelerates to hundreds of meters per second, and pressure waves coalesce into a steep leading shock wave. Once that shock becomes strong enough to compress and autoignite the gas immediately behind it, the combustion wave switches modes from a subsonic **deflagration** into a supersonic **detonation** traveling at $1{,}700\text{–}2{,}000\ \text{m/s}$ with overpressures of $15\text{–}20\ \text{atm}$ that can rupture schedule-40 steel pipe. *(Turns 3e, Ch. 16, pp. 623–626; Glassman 5e, Ch. 5, pp. 255–260)*

### 5.1 One-Dimensional Conservation, Rayleigh Line, and Rankine-Hugoniot Curve

Treat any steady 1D combustion wave (deflagration or detonation) as a thin discontinuity separating unburned state 1 (moving into the wave at $u_1$) from burned state 2 (exiting at $u_2$). Applying steady-flow conservation of mass, momentum, and energy across the wave (with $v = 1/\rho$ and heat release $q$ per unit mass of mixture) yields *(Turns 3e, Ch. 16, pp. 627–633)*:

$$\text{Mass: } \rho_1 u_1 = \rho_2 u_2 = \dot{m}'' \qquad \text{Momentum: } P_1 + \rho_1 u_1^2 = P_2 + \rho_2 u_2^2$$

$$\text{Energy: } h_1 + \frac{u_1^2}{2} + q = h_2 + \frac{u_2^2}{2}$$

Combining mass and momentum eliminates $u_1$ and $u_2$ to give the **Rayleigh line**, a straight line passing through $(v_1, P_1)$ on the $P$-$v$ plane with negative slope equal to $-\dot{m}''^2$:

$$\frac{P_2 - P_1}{v_2 - v_1} = -\dot{m}''^2 = -\rho_1^2 u_1^2$$

Substituting $u_1^2 = v_1^2 (P_2 - P_1)/(v_1 - v_2)$ and $u_2^2 = v_2^2 (P_2 - P_1)/(v_1 - v_2)$ into the energy equation eliminates velocity completely and yields the **Rankine-Hugoniot equation** for an ideal gas with constant specific heat ratio $\gamma$:

$$\frac{\gamma}{\gamma - 1}(P_2 v_2 - P_1 v_1) - \frac{1}{2}(P_2 - P_1)(v_1 + v_2) = q$$

Because $(P_2 - P_1)/(v_2 - v_1) = -\dot{m}''^2$ must be strictly **negative** (mass flux squared is positive), no steady wave can end in the quadrant where both $P_2 > P_1$ and $v_2 > v_1$ (the forbidden region). Every valid solution lies on one of two separate branches of the Hugoniot curve *(Glassman 5e, Ch. 5, pp. 262–268)*:

| Feature | Deflagration (Lower branch) | Detonation (Upper branch) |
|---|---|---|
| Wave propagation mechanism | Molecular heat conduction and radical diffusion | Supersonic leading shock wave + shock-induced autoignition |
| Incoming Mach number $M_1 = u_1/c_1$ | Subsonic ($0.001 < M_1 < 1$, typically $0.001\text{–}0.03$) | Supersonic ($M_1 \approx 4\text{–}8$, $D_{\text{CJ}} \approx 1{,}600\text{–}2{,}000\ \text{m/s}$ in air) |
| Pressure ratio $P_2 / P_1$ | Slight drop ($0.98\text{–}1.0$) | Massive jump ($15\text{–}20\times$ at CJ; $30\text{–}40\times$ at von Neumann spike) |
| Density ratio $\rho_2 / \rho_1$ | Decreases sharply ($0.12\text{–}0.25$) | Increases ($1.6\text{–}2.0$) |
| Temperature ratio $T_2 / T_1$ | $6\text{–}8$ ($T_2 \approx T_{\text{ad},p}$) | $8\text{–}12$ (exceeds constant-pressure $T_{\text{ad}}$ due to shock heating) |

### 5.2 Chapman-Jouguet (CJ) State and ZND Structure

On the upper (detonation) branch, a Rayleigh line drawn from $(v_1, P_1)$ with the minimum physically possible slope touches the Hugoniot curve at a single **tangent point** called the **upper Chapman-Jouguet (CJ) state**. At the CJ tangency point, the Rayleigh line is also tangent to an isentrope, which proves that the burned gas exits the detonation wave at exactly the local speed of sound (**$M_2 = 1$**). Unsupported detonations in open tubes always lock onto this unique CJ velocity $D_{\text{CJ}}$: if a wave momentarily ran faster (strong detonation, $M_2 < 1$), rarefaction waves from behind would catch up and slow it down to $M_2 = 1$. *(Turns 3e, Ch. 16, pp. 634–640; Law 2006, Ch. 14, pp. 645–653)*

> [!info] Chapman-Jouguet (CJ) detonation relations (ideal gas, constant $\gamma$)
> Defining the dimensionless heat-release parameter $K = \frac{(\gamma^2 - 1)\,q}{2 c_1^2}$ (where $c_1 = \sqrt{\gamma R T_1}$), the exact constant-$\gamma$ CJ Mach number, detonation speed, pressure ratio, and density ratio are:
>
> $$M_{\text{CJ}} = \sqrt{1 + K} + \sqrt{K} \qquad \text{and} \qquad D_{\text{CJ}} = M_{\text{CJ}} \, c_1 \approx \sqrt{2(\gamma^2 - 1)\,q} \quad (\text{strong detonation, } K \gg 1)$$
>
> $$\frac{P_{\text{CJ}}}{P_1} = \frac{1 + \gamma M_{\text{CJ}}^2}{1 + \gamma} \qquad \text{and} \qquad \frac{\rho_{\text{CJ}}}{\rho_1} = \frac{(1 + \gamma) M_{\text{CJ}}^2}{1 + \gamma M_{\text{CJ}}^2}$$
>
> *(Turns 3e, Ch. 16, pp. 636–639; Glassman 5e, Ch. 5, pp. 270–274)*

The **Zeldovich-von Neumann-Döring (ZND) model** resolves the internal anatomy of a detonation wave. Instead of jumping directly from state 1 to the CJ state, the gas first crosses an adiabatic, chemically frozen **leading normal shock** along the shock adiabat ($q = 0$), jumping instantaneously to a peak pressure called the **von Neumann spike** ($P_{\text{vN}} \approx 2 P_{\text{CJ}}$). Immediately behind the shock sits a brief **induction zone** where radicals build up at high $T_{\text{vN}}$, followed by an exothermic **reaction zone** where heat release expands the gas down the Rayleigh line to the sonic CJ plane ($M_2 = 1$). *(Turns 3e, Ch. 16, pp. 641–645)*

![[kinetics-05-hugoniot-znd-detonation.webp|620]]
*A. Rankine-Hugoniot diagram showing the shock adiabat ($q = 0$), heat-release detonation and deflagration branches, and the upper CJ Rayleigh line passing through the von Neumann spike and tangent at the CJ state ($M_2 = 1$). B. ZND internal structure across the leading shock, induction zone, reaction zone, and CJ plane. Based on Turns 3e, Figs. 16.4 and 16.9.*

> [!tip] Quick fact
> For stoichiometric hydrocarbon-air mixtures at $1\ \text{atm}$ and $298\ \text{K}$, $D_{\text{CJ}} \approx 1{,}800\ \text{m/s}$ ($M_{\text{CJ}} \approx 5.2\text{–}5.5$) and $P_{\text{CJ}} \approx 17\text{–}19\ \text{atm}$, while stoichiometric $\text{H}_2$-air reaches $D_{\text{CJ}} \approx 1{,}970\ \text{m/s}$ and $P_{\text{CJ}} \approx 15.6\ \text{atm}$. Because the detonation wave travels supersonically, **burst discs and explosion vents cannot relieve a detonation**; pressure arrives before any relief signal can propagate. *(Glassman 5e, Table 5.1, p. 276)*

> [!example] Worked Example 5. Chapman-Jouguet Detonation Wave in Stoichiometric Propane-Air
> A long pipeline filled with stoichiometric propane-air at $T_1 = 298\ \text{K}$ and $P_1 = 101.325\ \text{kPa}$ undergoes deflagration-to-detonation transition (DDT). Modeling the mixture as an ideal gas with constant effective properties $\gamma = 1.25$, $R = 0.285\ \text{kJ/kg}\cdot\text{K}$, and effective chemical heat release $q = 2{,}500\ \text{kJ/kg}$ (accounting for high-temperature dissociation), calculate: (a) the unburned sound speed $c_1$, CJ Mach number $M_{\text{CJ}}$, and detonation speed $D_{\text{CJ}}$ (compare with the strong-detonation approximation), (b) the CJ pressure $P_{\text{CJ}}$, density ratio $\rho_{\text{CJ}}/\rho_1$, and temperature $T_{\text{CJ}}$, and (c) the peak von Neumann spike pressure $P_{\text{vN}}$ across the leading frozen shock. *(Turns 3e, Ch. 16, pp. 636–644, board-format calculation)*
>
> **Basis.** Steady 1D ideal-gas CJ detonation with constant $\gamma = 1.25$, $q = 2.50 \times 10^6\ \text{J/kg}$, $R = 285\ \text{J/kg}\cdot\text{K}$; normal-shock relation $P_{\text{vN}}/P_1 = 1 + [2\gamma/(\gamma + 1)](M_{\text{CJ}}^2 - 1)$.
>
> **Step 1. Sound speed $c_1$, parameter $K$, $M_{\text{CJ}}$, and $D_{\text{CJ}}$**
> $$c_1 = \sqrt{\gamma R T_1} = \sqrt{(1.25)(285\ \text{J/kg}\cdot\text{K})(298\ \text{K})} = 325.8\ \text{m/s}$$
> $$K = \frac{(\gamma^2 - 1)\,q}{2 c_1^2} = \frac{(1.25^2 - 1)(2.50 \times 10^6\ \text{J/kg})}{2(325.83\ \text{m/s})^2} = \frac{1.40625 \times 10^6}{2.1233 \times 10^5} = 6.623$$
> $$M_{\text{CJ}} = \sqrt{1 + 6.623} + \sqrt{6.623} = 2.761 + 2.574 = 5.335$$
> $$D_{\text{CJ}} = M_{\text{CJ}}\,c_1 = (5.335)(325.83\ \text{m/s}) = 1{,}738\ \text{m/s}$$
> Strong-detonation shortcut: $D_{\text{CJ,approx}} = \sqrt{2(1.25^2 - 1)(2.50 \times 10^6)} = 1{,}677\ \text{m/s}$ ($3.5\%$ below exact).
>
> **Step 2. CJ pressure, density ratio, and temperature**
> $$\frac{P_{\text{CJ}}}{P_1} = \frac{1 + \gamma M_{\text{CJ}}^2}{1 + \gamma} = \frac{1 + (1.25)(5.335)^2}{1 + 1.25} = \frac{36.578}{2.25} = 16.26$$
> $$P_{\text{CJ}} = (16.26)(101.325\ \text{kPa}) = 1{,}647\ \text{kPa} = 1.65\ \text{MPa}$$
> $$\frac{\rho_{\text{CJ}}}{\rho_1} = \frac{(1 + \gamma)M_{\text{CJ}}^2}{1 + \gamma M_{\text{CJ}}^2} = \frac{(2.25)(28.462)}{36.578} = 1.751$$
> $$T_{\text{CJ}} = T_1 \frac{P_{\text{CJ}}/P_1}{\rho_{\text{CJ}}/\rho_1} = (298\ \text{K})\frac{16.257}{1.751} = 2{,}767\ \text{K}$$
>
> **Step 3. Peak von Neumann spike pressure**
> $$\frac{P_{\text{vN}}}{P_1} = 1 + \frac{2\gamma}{\gamma + 1}\left(M_{\text{CJ}}^2 - 1\right) = 1 + \frac{2.50}{2.25}\left(5.335^2 - 1\right) = 31.51$$
> $$P_{\text{vN}} = (31.51)(101.325\ \text{kPa}) = 3{,}193\ \text{kPa} = 3.19\ \text{MPa} \quad \left(\frac{P_{\text{vN}}}{P_{\text{CJ}}} = 1.94\right)$$
>
> > [!success] Answer
> > (a) $c_1 = 326\ \text{m/s}$, $M_{\text{CJ}} = 5.34$, $D_{\text{CJ}} = 1{,}738\ \text{m/s}$; (b) $P_{\text{CJ}} = 1.65\ \text{MPa}$ ($16.3\ P_1$), $\rho_{\text{CJ}}/\rho_1 = 1.75$, $T_{\text{CJ}} = 2{,}767\ \text{K}$; (c) $P_{\text{vN}} = 3.19\ \text{MPa}$ ($31.5\ P_1$, nearly double $P_{\text{CJ}}$).

## 6. Engine Knock, Autoignition Kinetics, and Octane/Cetane Ratings

Drive a gasoline car up a steep grade in too high a gear and you may hear a sharp, metallic rattling ("pinging") from the engine block. That sound is **spark-ignition (SI) knock**. Inside the cylinder, the spark plug ignites the mixture near the center and a turbulent flame sweeps outward across the combustion chamber. As the burned gas behind the flame expands, it acts like a secondary piston, compressing the unburned **end-gas** trapped against the far cylinder wall to high pressure ($40\text{–}60\ \text{bar}$) and temperature ($850\text{–}1000\ \text{K}$). If that end-gas finishes its chemical induction delay and **autoignites** before the normal flame arrives, its entire chemical energy releases almost instantaneously and launches acoustic pressure waves ($5\text{–}15\ \text{kHz}$) back and forth across the bore. Those waves scrub away the insulating thermal boundary layer on the aluminum piston crown, which leads to rapid overheating, ring-land fracture, and crown erosion. *(Heywood 2e, Ch. 9, pp. 475–485)*

### 6.1 End-Gas Autoignition, NTC Chemistry, and the Livengood-Wu Integral

SI engine knock is a **race between two clocks**: the turbulent flame arrival time $t_{\text{flame}}$ and the end-gas chemical ignition delay $\tau(P, T_u)$. Knock occurs if $\tau$ expires before the flame consumes the end-gas. At intermediate end-gas temperatures ($650\text{–}900\ \text{K}$), long-chain alkanes (like n-heptane) undergo low-temperature peroxy-radical branching ($\text{R} + \text{O}_2 \rightleftharpoons \text{RO}_2 \rightarrow \text{QOOH} \xrightarrow{+\text{O}_2} \text{OH}$) that produces a two-stage "cool flame" followed by hot ignition. Between roughly $750\ \text{K}$ and $850\ \text{K}$, the $\text{R} + \text{O}_2 \rightleftharpoons \text{RO}_2$ equilibrium shifts backward, temporarily *slowing* the reaction as temperature rises, a kinetic behavior called the **negative temperature coefficient (NTC)** region. Compact, highly branched molecules (like iso-octane, 2,2,4-trimethylpentane) resist the internal hydrogen-transfer isomerization ($\text{RO}_2 \rightarrow \text{QOOH}$). That resistance stretches their ignition delay $\tau$ and prevents knock. *(Law 2006, Ch. 3, pp. 96–101; Heywood 2e, Ch. 9, pp. 488–493)*

> [!info] Livengood-Wu knock integral and Douaud-Eyzat correlation
> Because cylinder pressure $P(t)$ and end-gas temperature $T_u(t)$ vary continuously during compression and flame propagation, **Livengood and Wu (1955)** modeled knock onset by integrating the fraction of ignition delay consumed over time. Knock occurs at $t = t_{\text{knock}}$ when the integral reaches unity:
>
> $$I(t) = \int_{0}^{t_{\text{knock}}} \frac{dt}{\tau\big(P(t), T_u(t)\big)} = 1$$
>
> For commercial gasolines and primary reference fuels in SI engines, **Douaud and Eyzat (1978)** correlated the instantaneous ignition delay $\tau$ (in milliseconds) as a function of fuel octane number ($\text{ON}$), absolute pressure $P$ (in $\text{atm}$), and unburned end-gas temperature $T_u$ (in $\text{K}$):
>
> $$\tau = 17.68 \left(\frac{\text{ON}}{100}\right)^{3.402} P^{-1.7} \exp\!\left(\frac{3{,}800}{T_u}\right) \qquad [\text{ms}]$$
>
> *(Heywood 2e, Ch. 9, pp. 493–497)*

### 6.2 Octane Rating vs. Cetane Rating: Exact Kinetic Opposites

Spark-ignition (SI) and compression-ignition (CI / diesel) engines place **opposite kinetic demands** on their fuels *(Heywood 2e, Ch. 9–10, pp. 498–504, 575–584; [[Fuels and Their Properties]])*:

- **SI engines want a LONG ignition delay** (high resistance to autoignition) so the spark-initiated flame finishes sweeping the chamber before end-gas autoignites. Fuel anti-knock quality is measured by the **Octane Number (ON)** on a standardized single-cylinder CFR engine against blends of **iso-octane** ($\text{C}_8\text{H}_{18}$, $\text{ON} = 100$) and **n-heptane** ($\text{C}_7\text{H}_{16}$, $\text{ON} = 0$). The **Research Octane Number (RON)** tests milder intake conditions ($600\ \text{RPM}$, $52\ ^\circ\text{C}$ intake air), whereas the **Motor Octane Number (MON)** tests harsher high-speed/hot conditions ($900\ \text{RPM}$, $149\ ^\circ\text{C}$ mixture). Pump labels in the Philippines and Europe display **RON** (e.g., 91, 95, 97), while North American pumps display the **Anti-Knock Index**: $\text{AKI} = (\text{RON} + \text{MON})/2$. The difference $S = \text{RON} - \text{MON}$ is the fuel's **octane sensitivity** (typically $8\text{–}10$ for refinery gasolines).
- **CI (diesel) engines want a SHORT ignition delay** (easy autoignition). Diesel fuel injects directly into hot compressed air near TDC. If the ignition delay $\tau_{\text{id}}$ is too long, a large mass of vaporized fuel accumulates and premixes before ignition; when it finally lights, all that premixed fuel burns at once, creating a steep $dP/d\theta$ pressure spike heard as **diesel knock** (loudest at cold idle or light load, the exact opposite of SI knock which is worst at hot full load and low RPM). Diesel ignition quality is measured by the **Cetane Number (CN)** against **n-cetane** ($\text{C}_{16}\text{H}_{34}$, $\text{CN} = 100$) and **heptamethylnonane** ($\text{CN} = 15$; historically $\alpha$-methylnaphthalene $= 0$).

| Parameter | Spark-Ignition (SI) Knock | Compression-Ignition (CI / Diesel) Knock |
|---|---|---|
| Physical cause | End-gas autoignites *too early* (before flame arrives) | Injected fuel autoignites *too late* (too much premixed fuel accumulates) |
| Desired ignition delay $\tau$ | **Long** (high autoignition resistance) | **Short** (rapid autoignition) |
| Fuel rating scale | **Octane Number** (iso-octane $= 100$, n-heptane $= 0$) | **Cetane Number** (n-cetane $= 100$, HMN $= 15$) |
| Worst operating condition | High load, low RPM, hot intake, high compression ratio | Cold engine, light load, low compression ratio, low intake pressure |
| Mitigation | Higher ON fuel, retard spark, lower CR, intercooling, cooled EGR, compact fast-burn chamber | Higher CN fuel, higher CR, pilot injection, higher intake air temperature |

![[kinetics-06-si-knock-ntc-delay.webp|620]]
*A. Cylinder pressure versus crank angle comparing smooth normal SI combustion against knocking combustion with $5\text{–}15\ \text{kHz}$ end-gas acoustic oscillations. B. Douaud-Eyzat autoignition delay $\tau$ versus end-gas temperature $T_u$ at $P = 45\ \text{atm}$ for octane numbers 87, 91, 95, and 100. Based on Heywood 2e, Ch. 9, Figs. 9.61 and 9.72.*

> [!tip] Quick fact
> Raising compression ratio ($r_c$) improves Otto-cycle thermal efficiency ($\eta_{\text{th}} = 1 - r_c^{1-\gamma}$), but it raises end-gas $P$ and $T_u$ sharply and collapses $\tau \propto P^{-1.7}\exp(3800/T_u)$. That kinetic wall is why naturally aspirated gasoline engines top out near $r_c = 10\text{–}12$, whereas diesel engines (which compress pure air with no premixed end-gas) run at $r_c = 15\text{–}22$. *(Heywood 2e, Ch. 9, pp. 483–487)*

> [!example] Worked Example 6. Douaud-Eyzat Ignition Delay and Livengood-Wu Knock Evaluation
> A high-compression SI engine under heavy load compresses its unburned end-gas through two representative stages before the flame front finishes sweeping the chamber:
> - Stage 1 (late compression): $\Delta t_1 = 1.00\ \text{ms}$ at average $P_1 = 25\ \text{atm}$ and $T_{u,1} = 820\ \text{K}$.
> - Stage 2 (peak pressure): $\Delta t_2 = 1.20\ \text{ms}$ at average $P_2 = 45\ \text{atm}$ and $T_{u,2} = 920\ \text{K}$.
>
> Using the Douaud-Eyzat correlation and a two-step discretization of the Livengood-Wu integral, evaluate whether knock occurs when running on (a) regular $\text{ON} = 91$ fuel and (b) premium $\text{ON} = 95$ fuel. *(Heywood 2e, Ch. 9, pp. 493–497, board-format calculation)*
>
> **Basis.** Douaud-Eyzat correlation $\tau = 17.68(\text{ON}/100)^{3.402} P^{-1.7}\exp(3800/T_u)$ in $\text{ms}$; discretized Livengood-Wu integral $I = \Delta t_1 / \tau_1 + \Delta t_2 / \tau_2$, with knock onset at $I \ge 1.0$.
>
> **Step 1. Evaluate Stage 1 and Stage 2 ignition delays for $\text{ON} = 91$**
> $$\left(\frac{91}{100}\right)^{3.402} = (0.91)^{3.402} = 0.7254$$
> $$\tau_{1,91} = (17.68)(0.7254)(25)^{-1.7}\exp\!\left(\frac{3{,}800}{820}\right) = (12.825)(4.197 \times 10^{-3})(102.94) = 5.549\ \text{ms}$$
> $$\tau_{2,91} = (17.68)(0.7254)(45)^{-1.7}\exp\!\left(\frac{3{,}800}{920}\right) = (12.825)(1.545 \times 10^{-3})(62.20) = 1.235\ \text{ms}$$
>
> **Step 2. Livengood-Wu integral for $\text{ON} = 91$**
> $$I_{91} = \frac{1.00\ \text{ms}}{5.549\ \text{ms}} + \frac{1.20\ \text{ms}}{1.235\ \text{ms}} = 0.180 + 0.972 = 1.152 > 1.0 \quad (\text{Knock occurs})$$
>
> **Step 3. Scale delays to $\text{ON} = 95$ and recompute $I_{95}$**
> Because $P$ and $T_u$ are identical, $\tau$ scales purely by the octane factor $(95/91)^{3.402} = 1.1578$:
> $$\tau_{1,95} = (5.549\ \text{ms})(1.1578) = 6.424\ \text{ms}$$
> $$\tau_{2,95} = (1.235\ \text{ms})(1.1578) = 1.429\ \text{ms}$$
> $$I_{95} = \frac{1.00\ \text{ms}}{6.424\ \text{ms}} + \frac{1.20\ \text{ms}}{1.429\ \text{ms}} = 0.156 + 0.840 = 0.995 < 1.0 \quad (\text{No knock; right at threshold})$$
>
> > [!success] Answer
> > (a) For $\text{ON} = 91$, $I_{91} = 1.15 > 1.0$, so **end-gas knock occurs** before the flame finishes; (b) switching to $\text{ON} = 95$ increases ignition delay by $15.8\%$ and drops the integral to $I_{95} = 0.995 < 1.0$, **preventing knock** (though operating right at the knock threshold, where slight spark retard or $\text{ON} = 97$ provides safety margin).

## 7. Self-checks

> [!question]- 1. Why does raising the pressure of a stoichiometric $\text{H}_2$-$\text{O}_2$ mixture at $800\ \text{K}$ from $0.05\ \text{atm}$ to $0.5\ \text{atm}$ stop an explosion instead of making it more violent?
> > [!success]- Answer
> > Crossing the **second explosion limit** increases the third-body concentration $[\text{M}]$, so the three-body termination step $\text{H} + \text{O}_2 + \text{M} \rightarrow \text{HO}_2 + \text{M}$ (rate $\propto P^3$) overtakes the two-body chain-branching step $\text{H} + \text{O}_2 \rightarrow \text{OH} + \text{O}$ (rate $\propto P^2$) and quenches the radical pool into slow reaction.

> [!question]- 2. In a hydrocarbon-air flame, why does the laminar flame speed $S_L$ peak slightly rich ($\phi \approx 1.05\text{–}1.10$) rather than at exact stoichiometry ($\phi = 1.0$), and why does increasing pressure slightly reduce $S_L$?
> > [!success]- Answer
> > Slightly rich mixtures maximize peak flame temperature (because dissociation losses of $\text{CO}_2$ and $\text{H}_2\text{O}$ are slightly lower than at $\phi = 1.0$) while boosting thermal diffusivity and active radical concentrations. Raising pressure reduces $S_L$ because $S_L \propto P^{(n/2)-1}$ and typical hydrocarbon global reaction orders sit near $n \approx 1.5\text{–}1.8 < 2$, so the pressure exponent is negative ($\beta_P \approx -0.15$ to $-0.4$).

> [!question]- 3. A flame arrestor with $2.0\ \text{mm}$ passages stops a methane-air flame at $1\ \text{atm}$. Will the same arrestor stop a methane-air flame at $5\ \text{atm}$ or a hydrogen-air flame at $1\ \text{atm}$?
> > [!success]- Answer
> > **Neither.** At $5\ \text{atm}$, quenching distance scales roughly as $d_q \propto P^{-1}$ and shrinks from $\sim 2.2\ \text{mm}$ down to $\sim 0.44\ \text{mm}$, so the flame passes straight through the $2.0\ \text{mm}$ gaps. For hydrogen-air at $1\ \text{atm}$, $d_q \approx 0.6\ \text{mm}$ because $S_L$ is over five times faster, so a $2.0\ \text{mm}$ gap fails immediately.

> [!question]- 4. Why does doubling the RPM of a spark-ignition engine not require doubling the spark advance in crank-angle degrees?
> > [!success]- Answer
> > Inside the cylinder, turbulence intensity scales nearly linearly with mean piston speed ($u' \propto \bar{S}_p \propto N$). Because $S_T \approx S_L + C u'$, doubling RPM roughly doubles the turbulent flame speed $S_T$, cutting the physical burn time in half and keeping the burn duration in crank-angle degrees nearly constant.

> [!question]- 5. On the Rankine-Hugoniot diagram, why can no steady combustion wave produce both $P_2 > P_1$ and $v_2 > v_1$?
> > [!success]- Answer
> > The Rayleigh line requires $(P_2 - P_1)/(v_2 - v_1) = -\dot{m}''^2 < 0$. Having both $P_2 > P_1$ and $v_2 > v_1$ would require a positive slope, which implies an imaginary mass flux $\dot{m}''$ (violating conservation of mass and momentum).

> [!question]- 6. Why is the pressure inside a detonation wave briefly nearly twice as high as the final Chapman-Jouguet pressure $P_{\text{CJ}}$?
> > [!success]- Answer
> > In the ZND structure, the leading frozen normal shock compresses the unreacted gas instantaneously up the shock adiabat ($q = 0$) to the **von Neumann spike** ($P_{\text{vN}} \approx 2 P_{\text{CJ}}$). Subsequent exothermic heat release in the reaction zone expands the gas down the Rayleigh line, lowering the pressure from $P_{\text{vN}}$ to $P_{\text{CJ}}$ at the sonic plane ($M_2 = 1$).

> [!question]- 7. Why does a high-octane fuel (such as RON 98 gasoline) cause severe knocking if accidentally put into a compression-ignition diesel engine?
> > [!success]- Answer
> > High-octane fuel has a very **long** autoignition delay (low cetane number). In a diesel cylinder, that long delay lets most of the injected fuel vaporize and premix with air before ignition; when autoignition finally triggers, the accumulated premixed charge burns almost instantaneously and creates a violent $dP/d\theta$ pressure spike (diesel knock).

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Arrhenius Rate Ratio and Activation Energy
- **Spot it:** Given $E_a$ (in $\text{kJ/mol}$ or $\text{kcal/mol}$) and two temperatures $T_1, T_2$, asked for $k_2/k_1$ or molar reaction rate $\dot{\omega}$.
- **3-Minute Steps:**
  1. Convert $E_a$ and $R_u$ to matching energy-per-mole units ($R_u = 8.31447\ \text{J/mol}\cdot\text{K} = 1.987\ \text{cal/mol}\cdot\text{K}$).
  2. Use absolute temperatures ($\text{K}$): $\ln(k_2/k_1) = (E_a/R_u)(1/T_1 - 1/T_2)$ (when $b = 0$).
  3. For concentration rates, compute $C_{\text{tot}} = P/(R_u T)$ and $[X_i] = y_i C_{\text{tot}}$, then evaluate $k(T)[A]^n[B]^m$.
- **Traps and conventions:** Never mix $\text{kcal/mol}$ with $R_u = 8.314\ \text{J/mol}\cdot\text{K}$ ($1\ \text{cal} = 4.184\ \text{J}$). Check whether $n + m = 1$; if $n + m \neq 1$, convert $A$ carefully between $\text{mol/cm}^3$ and $\text{kmol/m}^3$ ($1\ \text{kmol/m}^3 = 10^{-3}\ \text{mol/cm}^3$).
- **Sanity check:** For $E_a \approx 150\text{–}200\ \text{kJ/mol}$, raising $T$ from $1000\ \text{K}$ to $1500\ \text{K}$ raises $k$ by $10^3$ to $10^4$ times.

### Pattern 2: Laminar Flame Speed ($S_L$) from Bunsen Cone or $T$-$P$ Scaling
- **Spot it:** Given burner diameter $D$, flow rate $\dot{V}$, and cone angle $\alpha$ (or engine $T_u, P$ with $\alpha_T, \beta_P$).
- **3-Minute Steps:**
  1. For a Bunsen cone: $U_{\text{avg}} = 4\dot{V}/(\pi D^2)$, then $S_L = U_{\text{avg}} \sin\alpha$ (with $\alpha$ = **half**-cone angle) and $H = (D/2)/\tan\alpha$.
  2. For elevated $T_u, P$: $S_L = S_{L,\text{ref}}(T_u/T_{\text{ref}})^{\alpha_T}(P/P_{\text{ref}})^{\beta_P}$ using absolute $\text{K}$ and absolute pressure.
- **Traps and conventions:** Using the full apex angle $2\alpha$ instead of the half-angle $\alpha$ in $\sin\alpha$ is a common slip. Remember $\beta_P$ is usually **negative** for hydrocarbons.
- **Sanity check:** Ambient stoichiometric alkane $S_L \approx 0.38\text{–}0.44\ \text{m/s}$; compressed SI engine $S_L \approx 1.0\text{–}1.8\ \text{m/s}$.

### Pattern 3: Quenching Distance, Blended LFL, and Flashback Limit
- **Spot it:** Keywords "flame arrestor", "quenching distance", "Peclet number", "gas mixture LFL", or "flashback velocity gradient".
- **3-Minute Steps:**
  1. Quenching: $d_q = \text{Pe}_q \alpha_u / S_L$ ($\text{Pe}_q \approx 40$ parallel plates, $\approx 60$ tubes).
  2. Fuel blend LFL: $\text{LFL}_{\text{mix}} = 1 / \sum (x_i / \text{LFL}_i)$ with $\sum x_i = 1$ (fuel-only mole fractions).
  3. Laminar tube flashback: $g = 8 U_{\text{avg}} / D$; set $g = g_F$ to find $U_{\min} = g_F D / 8$.
- **Traps and conventions:** In Le Chatelier's rule, $x_i$ is strictly the mole fraction of fuel $i$ inside the **fuel-only mixture** (so $\sum x_i = 1$), rather than its diluted fraction in the fuel-air cloud.
- **Sanity check:** $\text{LFL}_{\text{mix}}$ must lie strictly between the lowest and highest individual $\text{LFL}_i$.

### Pattern 4: Chapman-Jouguet Detonation Properties
- **Spot it:** Given unburned $(T_1, P_1)$, $\gamma$, $R$, and heat release $q$ (per kg of **mixture**, not per kg of fuel), asked for $D_{\text{CJ}}$, $M_{\text{CJ}}$, $P_{\text{CJ}}$, or $P_{\text{vN}}$.
- **3-Minute Steps:**
  1. Compute $c_1 = \sqrt{\gamma R T_1}$ (use $R$ in $\text{J/kg}\cdot\text{K}$) and $K = (\gamma^2 - 1)q / (2 c_1^2)$ (use $q$ in $\text{J/kg}$).
  2. Compute $M_{\text{CJ}} = \sqrt{1+K} + \sqrt{K}$ and $D_{\text{CJ}} = M_{\text{CJ}} c_1$ (fast estimate: $\sqrt{2(\gamma^2-1)q}$).
  3. Compute $P_{\text{CJ}}/P_1 = (1 + \gamma M_{\text{CJ}}^2)/(1 + \gamma)$ and $P_{\text{vN}}/P_1 = 1 + [2\gamma/(\gamma+1)](M_{\text{CJ}}^2 - 1)$.
- **Traps and conventions:** Never plug the fuel's $\text{LHV}$ ($\sim 46{,}000\ \text{kJ/kg fuel}$) directly into $q$ without dividing by $(1 + \text{AF})$ to get $\text{kJ/kg mixture}$ ($\sim 2{,}500\text{–}2{,}900\ \text{kJ/kg}$).
- **Sanity check:** Hydrocarbon-air $D_{\text{CJ}} \approx 1{,}700\text{–}1{,}900\ \text{m/s}$, $P_{\text{CJ}}/P_1 \approx 15\text{–}20$, and $P_{\text{vN}}/P_{\text{CJ}} \approx 1.9\text{–}2.0$.

### Pattern 5: SI Engine Knock Delay (Douaud-Eyzat & Livengood-Wu)
- **Spot it:** Given octane number $\text{ON}$, end-gas $P$ (in $\text{atm}$ or convert from $\text{bar}/\text{kPa}$), and $T_u$ ($\text{K}$), asked for $\tau$ or whether knock occurs.
- **3-Minute Steps:**
  1. Convert $P$ to **atmospheres** ($1\ \text{atm} = 101.325\ \text{kPa} = 1.01325\ \text{bar}$) and $T_u$ to **kelvin**.
  2. Compute $\tau = 17.68 (\text{ON}/100)^{3.402} P^{-1.7} \exp(3800/T_u)$ in **milliseconds**.
  3. Sum $I = \sum \Delta t_k / \tau_k$ (matching $\text{ms}$); if $I \ge 1$, knock occurs before flame arrival.
- **Traps and conventions:** Douaud-Eyzat returns $\tau$ in **ms** (not seconds) and strictly requires $P$ in **atm** and $T_u$ in **K**.
- **Sanity check:** At $40\text{–}50\ \text{atm}$ and $900\ \text{K}$, gasoline $\tau$ sits near $1\text{–}2\ \text{ms}$, right on the order of an engine's combustion window.

## Appendix A. Formula sheet

### Chemical Kinetics and Arrhenius Law
- Modified Arrhenius rate constant: $k(T) = A T^b \exp\!\left(-E_a / (R_u T)\right)$
- Rate constant ratio ($b = 0$): $\ln\!\left(\frac{k_2}{k_1}\right) = \frac{E_a}{R_u}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)$
- Global fuel consumption rate: $\dot{\omega}_F = -k(T)[F]^n[O_2]^m$ [$\text{kmol/m}^3\cdot\text{s}$]; $C_{\text{tot}} = P/(R_u T)$

### Laminar Flames, Quenching, and Burner Stability
- Bunsen cone flame speed: $S_L = U_{\text{avg}} \sin \alpha$, $\quad H = (D/2)/\tan\alpha$
- Thermal theory scaling: $S_L \propto \sqrt{\alpha \, \bar{\dot{\omega}} / \rho_u}$, $\quad \delta_L \approx 2\alpha / S_L$
- Metghalchi-Keck scaling: $S_L(T_u, P) = S_{L,\text{ref}}(T_u/T_{\text{ref}})^{\alpha_T}(P/P_{\text{ref}})^{\beta_P}$
- Wall quenching Peclet criterion: $\text{Pe}_q = S_L d_q / \alpha_u \approx 40\text{–}60$
- Le Chatelier's mixing rule: $\text{LFL}_{\text{mix}} = 1 / \sum (x_i / \text{LFL}_i)$
- Laminar tube boundary velocity gradient: $g = 8 U_{\text{avg}} / D = 32 \dot{V} / (\pi D^3)$ [$\text{s}^{-1}$]

### Turbulent Premixed Combustion
- Turbulent Reynolds number: $\text{Re}_T = u' \ell_0 / \nu = (u'/S_L)(\ell_0/\delta_L)$
- Damköhler number: $\text{Da} = (\ell_0/u')/(\delta_L/S_L) = (\ell_0/\delta_L)/(u'/S_L)$
- Karlovitz number and Kolmogorov scale: $\eta = \ell_0 \, \text{Re}_T^{-3/4}$, $\quad \text{Ka} = (\delta_L/\eta)^2 = (u'/S_L)^{3/2}(\ell_0/\delta_L)^{-1/2}$
- Damköhler wrinkled-flamelet speed: $S_T / S_L \approx 1 + C(u'/S_L)$
- Engine mean piston speed: $\bar{S}_p = 2 S N / 60$ [$\text{m/s}$] ($u' \approx 0.5\,\bar{S}_p$)

### Detonation (Rankine-Hugoniot, CJ, and ZND)
- Rayleigh line: $(P_2 - P_1)/(v_2 - v_1) = -\dot{m}''^2 = -\rho_1^2 u_1^2$
- Rankine-Hugoniot relation: $\frac{\gamma}{\gamma-1}(P_2 v_2 - P_1 v_1) - \frac{1}{2}(P_2 - P_1)(v_1 + v_2) = q$
- CJ detonation speed: $K = (\gamma^2 - 1)q/(2 c_1^2)$, $\quad M_{\text{CJ}} = \sqrt{1+K} + \sqrt{K}$, $\quad D_{\text{CJ}} = M_{\text{CJ}} c_1 \approx \sqrt{2(\gamma^2-1)q}$
- CJ state ratios: $P_{\text{CJ}}/P_1 = (1 + \gamma M_{\text{CJ}}^2)/(1 + \gamma)$, $\quad \rho_{\text{CJ}}/\rho_1 = (1 + \gamma)M_{\text{CJ}}^2 / (1 + \gamma M_{\text{CJ}}^2)$
- von Neumann spike (frozen normal shock): $P_{\text{vN}}/P_1 = 1 + [2\gamma/(\gamma + 1)](M_{\text{CJ}}^2 - 1)$

### Engine Knock and Fuel Ratings
- Livengood-Wu knock integral: $I = \int_0^{t_{\text{knock}}} dt / \tau(P, T_u) = 1$
- Douaud-Eyzat ignition delay: $\tau = 17.68 (\text{ON}/100)^{3.402} P^{-1.7} \exp(3800/T_u)$ [$\text{ms}$, $P$ in $\text{atm}$, $T_u$ in $\text{K}$]
- Anti-Knock Index and sensitivity: $\text{AKI} = (\text{RON} + \text{MON})/2$, $\quad S = \text{RON} - \text{MON}$

## Appendix B. Board traps

1. **Confusing thermodynamic spontaneity ($\Delta G < 0$) with reaction speed:** A huge negative $\Delta G^\circ$ does not mean a mixture burns at $298\ \text{K}$; high activation energy $E_a$ freezes the kinetics until temperature rises.
2. **Using stoichiometric coefficients as global reaction orders:** Only *elementary* reactions obey $n = a, m = b$; global correlations (like Westbrook-Dryer) use empirical exponents that can be fractional or negative.
3. **Mixing calories and joules in $E_a / (R_u T)$:** Combustion literature often quotes $E_a$ in $\text{kcal/mol}$; convert using $1\ \text{kcal} = 4.184\ \text{kJ}$ before dividing by $R_u = 8.31447\ \text{kJ/kmol}\cdot\text{K}$.
4. **Assuming higher pressure always speeds up a laminar flame:** For most hydrocarbons, the pressure exponent $\beta_P$ is **negative** ($-0.15$ to $-0.4$), so higher pressure slightly lowers $S_L$ while thinning $\delta_L$ and shrinking $d_q$.
5. **Using the full Bunsen cone angle $2\alpha$ in $S_L = U\sin\alpha$:** $\alpha$ is the **half-angle** between the cone surface and the burner centerline.
6. **Designing a high-pressure flame arrestor from $1\ \text{atm}$ quenching data:** Because $d_q \propto P^{-1}$, an arrestor rated for $1\ \text{atm}$ fails completely at elevated line pressure.
7. **Confusing fuel-only mole fraction with mixture mole fraction in Le Chatelier's rule:** The fractions $x_i$ in $\text{LFL}_{\text{mix}} = 1/\sum(x_i/\text{LFL}_i)$ must sum to $1$ across the combustible gases only.
8. **Plugging fuel LHV directly into $D_{\text{CJ}} = \sqrt{2(\gamma^2-1)q}$:** The detonation heat release $q$ is defined per unit mass of the **entire fuel-air mixture** ($\text{LHV}/(1 + \text{AF})$) instead of per kilogram of pure fuel.
9. **Assuming pressure rises across a deflagration:** Across a subsonic deflagration wave, static pressure actually **drops** slightly ($P_2 < P_1$) as density falls and gas accelerates; only detonations compress the gas ($P_2 \gg P_1$).
10. **Using bar or kPa in the Douaud-Eyzat knock formula:** The constant $17.68$ strictly requires $P$ in **atmospheres**, $T_u$ in **kelvin**, and outputs $\tau$ in **milliseconds**.
11. **Equating SI knock with CI (diesel) knock:** SI knock comes from too *short* an end-gas ignition delay (cured by higher octane); diesel knock comes from too *long* an ignition delay (cured by higher cetane).
12. **Thinking higher-octane fuel carries more heating value (LHV):** RON 95 and RON 91 gasolines have virtually identical heating values ($\sim 44\ \text{MJ/kg}$); higher octane only extends autoignition delay so higher-compression or turbocharged engines can run without knock or spark retard.

## Appendix C. Source index

### Turns, *An Introduction to Combustion: Concepts and Applications*, 3rd ed. (2012)

| Pages / Chapters | Topic | Where used in this pack |
|---|---|---|
| Ch. 4 (pp. 113–145) | Global vs. elementary kinetics, Arrhenius law, reaction order | Section 1.1, Worked Example 1 |
| Ch. 5 (pp. 149–162) | $\text{H}_2$-$\text{O}_2$ chain branching, Westbrook-Dryer global methane rates | Section 1.2, Worked Example 1 |
| Ch. 8 (pp. 255–305) | Laminar premixed flame structure, $S_L$, $\delta_L$, quenching, LFL/UFL, MIE, flashback/blowoff | Sections 2 and 3, Worked Examples 2 and 3 |
| Ch. 12 (pp. 443–465) | Turbulent premixed flames, $\text{Re}_T$, $\text{Da}$, $\text{Ka}$, Borghi-Peters diagram | Section 4, Worked Example 4 |
| Ch. 16 (pp. 623–650) | Rankine-Hugoniot analysis, Rayleigh line, CJ detonations, ZND structure | Section 5, Worked Example 5 |

### Glassman, Yetter & Glumac, *Combustion*, 5th ed. (2014)

| Pages / Chapters | Topic | Where used in this pack |
|---|---|---|
| Ch. 2–3 (pp. 41–96) | Activation energy, chain mechanisms, $\text{H}_2$-$\text{O}_2$ explosion peninsula | Section 1 |
| Ch. 4 (pp. 151–205) | Mallard-Le Chatelier thermal theory, Le Chatelier LFL mixing rule, burner stability | Sections 2 and 3 |
| Ch. 5 (pp. 255–285) | Deflagration vs. detonation, CJ tangency, detonation data table | Section 5 |

### Heywood, *Internal Combustion Engine Fundamentals*, 2nd ed. (2018)

| Pages / Chapters | Topic | Where used in this pack |
|---|---|---|
| Ch. 8–9 (pp. 345, 402–415) | Metghalchi-Keck $S_L$ scaling, engine turbulence $u' \approx 0.5\,\bar{S}_p$, flamelet combustion | Sections 2 and 4, Worked Examples 2 and 4 |
| Ch. 9 (pp. 475–505) | SI knock physics, Livengood-Wu integral, Douaud-Eyzat correlation, RON/MON/AKI | Section 6, Worked Example 6 |
| Ch. 10–11 (pp. 575–608) | CI diesel ignition delay, cetane rating, crevice quenching and HC emissions | Sections 3 and 6 |

### Law, *Combustion Physics* (2006)

| Pages / Chapters | Topic | Where used in this pack |
|---|---|---|
| Ch. 3 (pp. 90–101) | $\text{H}+\text{O}_2$ crossover temperature, low-temperature peroxy and NTC kinetics | Sections 1.2 and 6.1 |
| Ch. 7 & 14 (pp. 260–310, 645–660) | Premixed flame scaling, detonation wave stability and CJ sonic plane | Sections 2 and 5 |

### Figure index

| File (`.webp` in `Images/`) | Section | Basis / Source |
|---|---|---|
| `kinetics-01-arrhenius-explosion-limits.webp` | Section 1 | Computed Arrhenius curves ($E_a = 120, 160, 202.5\ \text{kJ/mol}$) and $\text{H}_2$-$\text{O}_2$ peninsula (Glassman 5e, Fig. 3.1) |
| `kinetics-02-laminar-flame-structure.webp` | Section 2 | 1D premixed flame profiles and $S_L(\phi)$ curves for $\text{CH}_4$, $\text{C}_3\text{H}_8$, $\text{C}_8\text{H}_{18}$ (Turns 3e, Figs. 8.3 and 8.11) |
| `kinetics-03-stability-quenching.webp` | Section 3 | $\text{CH}_4$-air flashback/blowoff stability map and $\text{C}_3\text{H}_8$-air $d_q$ & MIE curves (Turns 3e, Figs. 8.21, 8.25, 8.28) |
| `kinetics-04-borghi-peters-regimes.webp` | Section 4 | Computed Borghi-Peters regime boundaries with Worked Example 4 SI engine point (Turns 3e, Fig. 12.6) |
| `kinetics-05-hugoniot-znd-detonation.webp` | Section 5 | Computed Rankine-Hugoniot curves, upper CJ Rayleigh line, and ZND wave structure (Turns 3e, Figs. 16.4 and 16.9) |
| `kinetics-06-si-knock-ntc-delay.webp` | Section 6 | SI normal vs. knocking pressure trace and computed Douaud-Eyzat $\tau(T_u, \text{ON})$ curves at $45\ \text{atm}$ (Heywood 2e, Ch. 9) |

[^pressure-sl]: Hydrogen-air and carbon monoxide flames at lean-to-stoichiometric ratios can exhibit effective overall orders closer to $n \approx 2$ over certain pressure windows, making their pressure sensitivity weaker or slightly positive before three-body $\text{H} + \text{O}_2 + \text{M}$ termination takes over at higher pressures. *(Law 2006, Ch. 7, pp. 282–286)*
[^st-apparent]: In a closed engine cylinder, the *apparent* flame speed observed by a stationary camera ($S_{\text{apparent}} \approx 15\text{–}25\ \text{m/s}$) is roughly $3$ to $4$ times larger than the turbulent burning velocity $S_T$ relative to the unburned gas, because thermal expansion of the burned gas behind the spherical flame front pushes the unburned gas outward ahead of the flame. *(Heywood 2e, Ch. 9, pp. 408–410)*
