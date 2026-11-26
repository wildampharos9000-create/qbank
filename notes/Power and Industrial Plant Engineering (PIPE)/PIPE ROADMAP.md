# Mechanical Engineering: Thermal-Fluid, Power & Plant Engineering Roadmap

A comprehensive, topic-by-topic collegiate curriculum guide covering all 13 core subjects in thermal-fluid sciences, energy conversion, HVAC-R, power and industrial plants, controls, occupational safety, and professional mechanical engineering practice—arranged in logical study order.

---

# Part I: Core Thermal-Fluid Sciences

## 1. Thermodynamics 1

### 1.1 Basic Concepts and Definitions

* **Thermodynamic Systems:** Open (control volume), closed (control mass), and isolated systems; system boundaries (fixed, movable, real, imaginary), surroundings
* **Properties and State:** Intensive vs. extensive vs. specific properties; state postulate, equilibrium (thermal, mechanical, phase, chemical), processes (quasi-equilibrium, isothermal, isobaric, isochoric, adiabatic, polytropic) and cycles
* **Temperature and Pressure:** Zeroth Law of Thermodynamics, temperature scales ($^\circ\text{C}$, $\text{K}$, $^\circ\text{F}$, $^\circ\text{R}$); absolute, gauge, and vacuum pressures, barometers and manometers
* **Energy Forms:** Macroscopic (kinetic, potential) vs. microscopic (internal energy $U$: sensible, latent, chemical, nuclear); heat ($Q$) and work ($W$) as path functions; boundary work ($W_b = \int P\,dV$), shaft, spring, and electrical work

### 1.2 Properties of Pure Substances

* **Phase-Change Processes:** Compressed/subcooled liquid, saturated liquid, saturated liquid-vapor mixture, saturated vapor, superheated vapor; saturation temperature and pressure, critical point, triple point
* **Property Diagrams:** $T$-$v$, $P$-$v$, $P$-$T$ (phase diagram), and $P$-$v$-$T$ surfaces
* **Property Tables:** Steam tables and refrigerant tables; vapor quality ($x = m_g / m_{\text{total}}$), moisture content, linear interpolation, compressed liquid approximations

### 1.3 Ideal and Real Gases

* **Ideal Gas Equation of State:** $Pv = RT$, $PV = mRT = N R_u T$, universal vs. specific gas constants, molar mass
* **Ideal Gas Properties:** Internal energy ($u$), enthalpy ($h = u + Pv$), constant-volume ($c_v$) and constant-pressure ($c_p$) specific heats, Mayer's relation ($c_p - c_v = R$), specific heat ratio ($k = c_p / c_v$)
* **Real Gas Behavior:** Compressibility factor ($Z = Pv/RT$), Principle of Corresponding States, generalized compressibility charts, reduced pressure and temperature ($P_R, T_R$); van der Waals, Beattie-Bridgeman, and Redlich-Kwong equations of state

### 1.4 First Law of Thermodynamics for Closed Systems

* **Energy Balance:** Conservation of energy ($\Delta E = Q - W$, $\Delta U + \Delta KE + \Delta PE = Q - W$)
* **Non-Flow Processes (Ideal Gases & Pure Substances):**
  * Constant-volume (isochoric) process
  * Constant-pressure (isobaric) process
  * Constant-temperature (isothermal) process
  * Reversible adiabatic (isentropic) process ($Pv^k = C$)
  * Polytropic process ($Pv^n = C$, polytropic specific heat $c_n$)

### 1.5 First Law of Thermodynamics for Open Systems (Control Volumes)

* **Conservation of Mass:** Continuity equation ($\dot{m} = \rho A V = A V / v$), steady-flow vs. unsteady-flow mass balance
* **Steady-Flow Energy Equation (SFEE):** $\dot{Q} - \dot{W} = \sum \dot{m}_e \left(h_e + \frac{V_e^2}{2} + g z_e\right) - \sum \dot{m}_i \left(h_i + \frac{V_i^2}{2} + g z_i\right)$; flow work ($Pv$)
* **Steady-Flow Engineering Devices:** Nozzles and diffusers, turbines, compressors and pumps, throttling valves (isenthalpic), mixing chambers, heat exchangers, pipe and duct flow
* **Unsteady-Flow (Transient) Processes:** Uniform-flow charging (filling) and discharging (emptying) of rigid tanks

### 1.6 Second Law of Thermodynamics, Entropy, and Exergy

* **Second Law Statements:** Thermal energy reservoirs, heat engines ($\eta_{\text{th}}$), refrigerators ($\text{COP}_R$) and heat pumps ($\text{COP}_{HP}$); Kelvin-Planck and Clausius statements; perpetual-motion machines (PMM1, PMM2)
* **Reversibility & Carnot Cycle:** Internal and external irreversibilities; Carnot cycle (power and reversed), Carnot principles, thermodynamic temperature scale
* **Entropy:** Clausius inequality ($\oint \frac{\delta Q}{T} \le 0$), definition of entropy ($dS = (\delta Q/T)_{\text{rev}}$), Increase of Entropy Principle ($S_{\text{gen}} \ge 0$), $T$-$s$ and $h$-$s$ (Mollier) diagrams
* **Entropy Change Calculations:** Pure substances, incompressible solids/liquids, ideal gases (constant and variable specific heats—relative pressure $P_r$ and relative volume $v_r$), $T\,ds$ Gibbs relations
* **Isentropic Processes & Efficiencies:** Reversible steady-flow work ($w_{\text{rev}} = -\int v\,dP$), multi-stage compression with intercooling; isentropic efficiencies of turbines, compressors, pumps, and nozzles
* **Exergy (Availability) Basics:** Dead state, reversible work, irreversibility ($I = T_0 S_{\text{gen}}$), Second-Law efficiency ($\eta_{II}$)

## 2. Thermodynamics 2

### 2.1 Gas Power Cycles

* **Air-Standard Assumptions:** Cold-air-standard analysis, Mean Effective Pressure (MEP), compression ratio ($r$), cutoff ratio ($r_c$), pressure ratio ($r_p$)
* **Reciprocating Engine Cycles:**
  * Otto Cycle (spark-ignition engines): $\eta_{\text{th}} = 1 - \frac{1}{r^{k-1}}$
  * Diesel Cycle (compression-ignition engines)
  * Dual (Limited-Pressure / Sabathé) Cycle
  * Stirling and Ericsson Cycles (ideal regeneration)
  * Atkinson and Miller Cycles
* **Gas Turbine Cycles:**
  * Ideal and actual Brayton Cycle (open and closed), back-work ratio (BWR), optimum pressure ratio
  * Brayton Cycle with regeneration (regenerator effectiveness)
  * Brayton Cycle with intercooling, reheating, and regeneration
* **Jet Propulsion Cycles:** Ideal and actual turbojet, afterburners, turbofan, turboprop, and ramjet cycles; thrust, propulsive power, and propulsive efficiency

### 2.2 Vapor and Combined Power Cycles

* **Rankine Cycle:** Ideal and actual simple Rankine cycle, effect of boiler pressure, condenser pressure, and superheating on thermal efficiency and turbine exit quality
* **Cycle Modifications:**
  * Reheat Rankine Cycle
  * Regenerative Rankine Cycle with Open Feedwater Heaters (OFWH / deaerators) and Closed Feedwater Heaters (CFWH—pumped forward vs. trapped backward)
* **Cogeneration and Combined Cycles:** Combined Heat and Power (CHP / cogeneration—utilization factor), Binary Vapor Cycles (mercury-steam), Combined Gas-Vapor (Brayton-Rankine) Power Cycles

### 2.3 Refrigeration and Heat Pump Cycles

* **Vapor-Compression Cycles:** Reversed Carnot cycle, ideal and actual vapor-compression refrigeration cycles (superheating, subcooling, pressure drops), cascade refrigeration, multi-stage compression with flash chamber
* **Alternative Cycles:** Gas (Reversed Brayton) refrigeration cycle (aircraft cabin cooling), Absorption Refrigeration Cycle ($\text{NH}_3\text{-H}_2\text{O}$ and $\text{LiBr-H}_2\text{O}$), Steam-Jet (Ejector) refrigeration

### 2.4 Non-Reacting Gas Mixtures and Psychrometrics

* **Gas Mixtures:** Mass and mole fractions, apparent molar mass, Dalton's Law of Additive Pressures, Amagat's Law of Additive Volumes, internal energy/enthalpy/specific heats/entropy of ideal gas mixtures
* **Psychrometrics:** Dry air and water vapor mixtures; dry-bulb ($T_{db}$), wet-bulb ($T_{wb}$), and dew-point ($T_{dp}$) temperatures; humidity ratio/specific humidity ($\omega$), relative humidity ($\phi$), specific enthalpy, specific volume
* **Psychrometric Chart & Processes:** Adiabatic saturation, sensible heating/cooling, heating with humidification, cooling with dehumidification, evaporative cooling, adiabatic mixing of airstreams, wet cooling towers

### 2.5 Introductory Compressible Flow

* **Stagnation Properties & Speed of Sound:** Stagnation enthalpy/temperature/pressure, acoustic velocity ($c = \sqrt{kRT}$), Mach number ($Ma$), subsonic/sonic/supersonic/hypersonic regimes
* **1D Isentropic Flow:** Area-velocity relation, converging nozzles, converging-diverging (de Laval) nozzles, choked (critical) flow conditions, nozzle efficiency
* **Shock Waves:** Normal shock waves (Rankine-Hugoniot relations, Fanno and Rayleigh line intersections), oblique shocks and Prandtl-Meyer expansion basics

### 2.6 Thermodynamic Property Relations

* **Mathematical Relations:** Partial derivatives, cyclic and reciprocity relations, Maxwell Relations
* **Derived Equations:** Clapeyron and Clausius-Clapeyron equations, general relations for $du, dh, ds, c_v, c_p$, Joule-Thomson coefficient ($\mu_{JT}$) and inversion curve

## 3. Fluid Mechanics

### 3.1 Fluid Properties and Fundamentals

* **Continuum & Properties:** Density ($\rho$), specific weight ($\gamma$), specific volume ($v$), specific gravity ($SG$), bulk modulus of elasticity ($E_v$), compressibility
* **Viscosity:** Newton's Law of Viscosity ($\tau = \mu \frac{du}{dy}$), dynamic ($\mu$) vs. kinematic ($\nu$) viscosity, Newtonian vs. non-Newtonian fluids (Bingham plastic, pseudoplastic, dilatant)
* **Surface & Vapor Effects:** Surface tension ($\sigma$), capillary rise/depression, vapor pressure ($P_v$), cavitation

### 3.2 Fluid Statics

* **Hydrostatic Pressure:** Pascal's Law, pressure-elevation relationship ($dP/dz = -\gamma$), absolute vs. gauge pressure, piezometers, U-tube, differential, and inclined manometers
* **Hydrostatic Forces on Surfaces:** Resultant force and center of pressure ($y_p = \bar{y} + \frac{\bar{I}}{A\bar{y}}$) on submerged horizontal, vertical, and inclined plane surfaces; horizontal and vertical force components on submerged curved surfaces
* **Buoyancy and Stability:** Archimedes' Principle, center of buoyancy, metacenter and metacentric height ($GM = BM - BG$), stability of submerged and floating bodies
* **Rigid-Body Motion of Fluids:** Fluids under constant linear acceleration (tilted free surface) and constant angular velocity (forced vortex paraboloid)

### 3.3 Fluid Kinematics and Control Volume Analysis

* **Flow Description:** Lagrangian vs. Eulerian descriptions, velocity and acceleration fields (local and convective acceleration), streamlines, pathlines, streaklines, steady/unsteady, uniform/non-uniform, laminar/turbulent, incompressible/compressible flows
* **Reynolds Transport Theorem (RTT):** Relating system derivatives to control volume fluxes
* **Conservation of Mass:** Integral and differential continuity equations
* **Bernoulli & Energy Equations:** Bernoulli's equation along a streamline (elevation, pressure, velocity heads), stagnation pressure; General Energy Equation with pump head ($h_p$), turbine head ($h_t$), and head loss ($h_L$); Hydraulic Grade Line (HGL) and Energy Grade Line (EGL)
* **Momentum Equations:** Linear momentum equation (forces on pipe bends, nozzles, reducers, stationary and moving vanes, jet propulsion); Angular momentum (moment-of-momentum) equation for rotating sprinklers and turbomachines

### 3.4 Dimensional Analysis and Similitude

* **Dimensional Homogeneity:** Primary dimensions ($M, L, T, \Theta$), Buckingham $\Pi$ Theorem, Method of Repeating Variables
* **Dimensionless Groups:** Reynolds ($Re$), Froude ($Fr$), Mach ($Ma$), Euler ($Eu$), Weber ($We$), Strouhal ($St$), Cavitation ($\sigma$) numbers
* **Model Testing:** Geometric, kinematic, and dynamic similarity; incomplete similarity in ship and hydraulic models

### 3.5 Internal Viscous Flow (Pipe Flow)

* **Flow Regimes:** Entrance region, fully developed laminar and turbulent flow, critical Reynolds number ($Re_c \approx 2300$)
* **Laminar Pipe Flow:** Hagen-Poiseuille equation, parabolic velocity profile, friction factor ($f = 64/Re$)
* **Turbulent Pipe Flow:** Darcy-Weisbach equation ($h_f = f \frac{L}{D} \frac{V^2}{2g}$), relative roughness ($\epsilon/D$), Moody Chart, Colebrook-White, Swamee-Jain, and Haaland equations; Hazen-Williams empirical formula; non-circular ducts (hydraulic diameter $D_h = 4A/P$)
* **Minor Losses & Pipe Networks:** Loss coefficients ($K_L$) and equivalent lengths ($L_e$) for entrances, exits, bends, contractions, expansions, valves; pipes in series, pipes in parallel, branching pipes (three-reservoir problem), Hardy Cross network iteration

### 3.6 Differential Fluid Analysis and External Flow

* **Differential Equations:** Navier-Stokes equations (physical meaning and simple exact solutions: Couette and Poiseuille flow), stream function ($\psi$), velocity potential ($\phi$), irrotational/potential flow basics
* **Boundary Layer Theory:** Prandtl boundary layer, Blasius laminar solution, turbulent boundary layer, displacement and momentum thickness, flow separation
* **Drag and Lift:** Friction drag vs. pressure (form) drag, drag coefficient ($C_D$), streamlining, flow past flat plates, cylinders, and spheres (drag crisis); lift coefficient ($C_L$), airfoils, stall, Magnus effect

### 3.7 Open Channel Flow and Flow Measurement

* **Open Channel Flow:** Uniform flow, Chezy and Manning equations ($Q = \frac{1}{n} A R_h^{2/3} S^{1/2}$), hydraulically optimal cross-sections; specific energy, critical depth, subcritical vs. supercritical flow, hydraulic jump
* **Flow Measurement:** Pitot and Pitot-static tubes, Venturi meters, orifice plates, flow nozzles, rotameters, sharp-crested weirs (rectangular, triangular/V-notch)

## 4. Heat Transfer

### 4.1 Fundamentals of Heat Transfer

* **Modes and Rate Equations:** Conduction (Fourier's Law), Convection (Newton's Law of Cooling), Radiation (Stefan-Boltzmann Law); combined modes and surface/volume energy balances
* **Heat Diffusion Equation:** Derivation in Cartesian, cylindrical, and spherical coordinates; initial and boundary conditions (Dirichlet, Neumann, Robin/convective)

### 4.2 One-Dimensional Steady-State Conduction

* **Thermal Resistance Networks:** Plane walls, composite walls (series and parallel), thermal contact resistance, radial conduction in hollow cylinders and spheres, overall heat transfer coefficient ($U$)
* **Insulation & Generation:** Critical radius of insulation ($r_{cr} = k/h$ for cylinders, $2k/h$ for spheres); conduction with uniform internal heat generation ($\dot{q}$) in plane walls, solid cylinders, and spheres
* **Extended Surfaces (Fins):** General fin equation, uniform cross-section fins (infinitely long, adiabatic tip, convective tip, prescribed tip temp), fin efficiency ($\eta_f$), fin effectiveness ($\varepsilon_f$), overall surface efficiency ($\eta_o$)

### 4.3 Two-Dimensional Steady-State and Transient Conduction

* **2D Steady Conduction:** Separation of variables basics, conduction shape factors ($S$), finite-difference numerical formulation (nodal energy balance, Gauss-Seidel/matrix solution)
* **Transient (Unsteady) Conduction:**
  * Lumped Capacitance Method (Biot number $Bi = hL_c/k < 0.1$, thermal time constant)
  * Spatial effects: One-term approximation and Heisler/Gröber charts (Fourier number $Fo = \alpha t / L^2$) for plane walls, cylinders, and spheres
  * Semi-infinite solid solutions (error function $\operatorname{erf}$) and multidimensional product solutions

### 4.4 Convection Fundamentals and External Forced Convection

* **Boundary Layers:** Velocity ($\delta$) and thermal ($\delta_t$) boundary layers, local ($h_x$) and average ($\bar{h}$) convection coefficients, dimensionless numbers ($Nu, Re, Pr, Pe, St$), Reynolds-Colburn analogy
* **External Flow Correlations:**
  * Flat plates (laminar, turbulent, mixed flow; constant wall temp vs. constant heat flux)
  * Cylinders and spheres in cross-flow (Hilpert, Churchill-Bernstein, Whitaker correlations)
  * Flow across tube banks (aligned vs. staggered arrangements, Zhukauskas correlation, pressure drop)

### 4.5 Internal Forced Convection

* **Hydrodynamic & Thermal Entry Regions:** Mean (bulk) temperature ($T_m$), energy balance for constant surface heat flux ($q''_s = \text{const}$) and constant surface temperature ($T_s = \text{const}$, log-mean temperature difference)
* **Correlations:** Fully developed laminar flow ($Nu = 4.36$ or $3.66$), developing laminar flow (Sieder-Tate), turbulent flow (Dittus-Boelter, Petukhov, Gnielinski), non-circular ducts and concentric annuli

### 4.6 Natural (Free) Convection, Boiling, and Condensation

* **Natural Convection:** Buoyancy-driven flow, Boussinesq approximation, Grashof number ($Gr$), Rayleigh number ($Ra = Gr \cdot Pr$); Churchill-Chu and empirical correlations for vertical/inclined/horizontal plates, cylinders, spheres, and enclosures; combined free and forced convection ($Gr/Re^2$)
* **Boiling:** Pool boiling curve (free convection, nucleate boiling—Rohsenow correlation, Critical Heat Flux—CHF, transition, film boiling—Leidenfrost point), flow boiling basics
* **Condensation:** Filmwise vs. dropwise condensation, Nusselt analysis for laminar film condensation on vertical plates and horizontal tube banks

### 4.7 Heat Exchangers

* **Classification & Design:** Double-pipe (parallel/counterflow), shell-and-tube (multi-pass, baffles), cross-flow (mixed/unmixed), plate-and-frame, compact heat exchangers; overall heat transfer coefficient ($U$) and fouling factors ($R''_f$)
* **Analysis Methods:**
  * Log-Mean Temperature Difference (LMTD) method and correction factor ($F$) charts
  * Effectiveness-NTU ($\varepsilon$-$\text{NTU}$) method ($C_{\min}, C_{\max}, C_r$, $\varepsilon$-$\text{NTU}$ relations for parallel, counterflow, shell-and-tube, cross-flow, phase-change)

### 4.8 Thermal Radiation

* **Radiation Fundamentals:** Electromagnetic spectrum, solid angle, radiation intensity ($I$), emissive power ($E$), irradiation ($G$), radiosity ($J$)
* **Blackbody & Surface Properties:** Planck's distribution, Wien's Displacement Law, Stefan-Boltzmann Law ($E_b = \sigma T^4$), band emission; emissivity ($\varepsilon$), absorptivity ($\alpha$), reflectivity ($\rho$), transmissivity ($\tau$), Kirchhoff's Law, gray and diffuse surfaces, greenhouse effect
* **Radiation Exchange:** View (configuration/shape) factors ($F_{ij}$—reciprocity, summation, symmetry, superposition rules, Hottel's crossed-string method); radiation exchange in black and gray-diffuse enclosures (electrical network analogy), reradiating surfaces, radiation shields, radiation effect on temperature measurement

---

# Part II: Applied Energy, Turbomachinery, Combustion & HVAC-R

## 5. Fluid Machineries

### 5.1 Turbomachinery Fundamentals

* **Classification:** Positive displacement vs. rotodynamic (turbomachines); energy-adding (pumps, fans, blowers, compressors) vs. energy-extracting (hydraulic, steam, gas, wind turbines); radial, axial, and mixed flow
* **Euler's Turbomachinery Equation:** Velocity triangles (inlet and outlet absolute $V$, relative $W$, and blade $U$ velocities), Euler head ($H_e = \frac{U_2 V_{u2} - U_1 V_{u1}}{g}$), degree of reaction

### 5.2 Centrifugal and Axial Pumps

* **Construction & Hydraulics:** Impeller types (open, semi-open, closed; backward, radial, forward vanes), volute and diffuser casings, wear rings, mechanical seals and stuffing boxes
* **Performance & Sizing:** Total Dynamic Head (TDH), water horsepower (WHP), brake horsepower (BHP), hydraulic/volumetric/mechanical/overall efficiencies, pump characteristic curves ($H$-$Q$, $\eta$-$Q$, $P$-$Q$)
* **Similarity & Selection:** Pump Affinity Laws (speed and impeller diameter scaling), Specific Speed ($N_s$), Suction Specific Speed ($N_{ss}$), Net Positive Suction Head ($\text{NPSH}_A$ vs. $\text{NPSH}_R$), cavitation prevention, priming
* **System Integration:** System head curve, operating (duty) point, pumps in series and parallel, throttling vs. VFD speed control

### 5.3 Positive Displacement Pumps

* **Reciprocating Pumps:** Piston, plunger, and diaphragm pumps; simplex/duplex/triplex, single- vs. double-acting; theoretical vs. actual discharge, percentage slip, volumetric efficiency, pulsation dampeners (air vessels), acceleration head
* **Rotary Pumps:** External/internal gear, lobe, sliding vane, progressive cavity, single/twin/triple screw, peristaltic pumps; pressure relief valves and viscous fluid applications

### 5.4 Hydraulic Turbines

* **Impulse Turbines:** Pelton wheel (nozzle, spear valve, buckets, jet ratio, number of jets), Turgo and cross-flow (Banki) turbines; velocity triangles, maximum hydraulic efficiency
* **Reaction Turbines:** Francis turbine (spiral casing, stay/guide vanes, runner), Kaplan and Propeller turbines (adjustable blades), bulb turbines; draft tubes (pressure recovery and cavitation limits)
* **Performance & Governing:** Unit speed, unit discharge, unit power; turbine specific speed ($N_s$), Thoma cavitation factor ($\sigma$), runaway speed, governors and surge control

### 5.5 Fans and Blowers

* **Types & Construction:** Centrifugal fans (airfoil, backward-curved, backward-inclined, radial, forward-curved/squirrel-cage), axial fans (propeller, tubeaxial, vaneaxial), inline/mixed-flow fans
* **Performance & Laws:** Static pressure ($SP$), velocity pressure ($VP$), total pressure ($TP$), air horsepower, static vs. total fan efficiency; Fan Laws (speed, diameter, gas density corrections), fan-system interaction, system effect factor, stall and noise

### 5.6 Compressors

* **Reciprocating Compressors:** Single-stage and multi-stage compression, clearance volume ($c$), volumetric efficiency ($\eta_v = 1 + c - c(P_2/P_1)^{1/n}$), optimum intermediate pressure ($P_i = \sqrt{P_1 P_2}$) with perfect intercooling, isothermal/polytropic/adiabatic efficiencies, free air delivered (FAD)
* **Rotary Compressors:** Rotary screw (oil-flooded and oil-free), sliding vane, liquid-ring, scroll, and Roots (lobe) blowers
* **Dynamic Compressors:** Centrifugal (radial) and axial-flow compressors, diffusers, slip factor, performance maps, surge line, stonewall (choking) limit, anti-surge control

## 6. Combustion Engineering

### 6.1 Fuels: Classification, Composition, and Properties

* **Solid Fuels:** Coal ranks (peat, lignite, sub-bituminous, bituminous, anthracite), biomass, municipal solid waste; proximate analysis (moisture, volatile matter, fixed carbon, ash), ultimate analysis ($\text{C, H, O, N, S, ash, H}_2\text{O}$), ash fusion temperature, grindability (HGI)
* **Liquid Fuels:** Petroleum refining fractions (gasoline, kerosene, diesel, Bunker C / heavy fuel oil), biofuels (biodiesel, bioethanol); API gravity, viscosity, flash/fire/pour/cloud points, carbon residue, octane and cetane ratings
* **Gaseous Fuels:** Natural gas, LPG (propane/butane), biogas, producer gas, syngas, hydrogen; Wobbe index
* **Heating Values:** Higher Heating Value (HHV) vs. Lower Heating Value (LHV), bomb and Junkers calorimetry, Dulong's formula, ASME/empirical heating value correlations

### 6.2 Stoichiometry and Combustion Thermochemistry

* **Stoichiometry:** Molar and gravimetric balancing of complete and incomplete combustion; theoretical (stoichiometric) air, percent excess air, percent theoretical air, Air-Fuel Ratio ($AF$), Fuel-Air Ratio ($FA$), Equivalence Ratio ($\phi$)
* **Flue Gas Analysis:** Dry vs. wet exhaust analysis, Orsat apparatus ($\text{CO}_2, \text{O}_2, \text{CO}, \text{N}_2$), Ostwald combustion charts, partial pressure and dew-point temperature of water vapor and sulfuric acid in flue gas
* **First Law for Reacting Systems:** Enthalpy of formation ($\bar{h}_f^\circ$), enthalpy of combustion ($\bar{h}_c^\circ$), heat transfer in steady-flow and constant-volume combustion, Adiabatic Flame Temperature (constant-pressure and constant-volume), chemical equilibrium and dissociation at high temperatures

### 6.3 Chemical Kinetics and Flame Theory

* **Combustion Kinetics:** Global vs. elementary reactions, Arrhenius rate law, chain reactions (initiation, branching, termination), autoignition, ignition delay, flammability limits (LFL/UFL)
* **Premixed Flames:** Laminar flame speed ($S_L$), Mallard-Le Chatelier thermal theory, quenching distance, minimum ignition energy, flashback and blowoff, turbulent premixed flames
* **Diffusion (Non-Premixed) Flames:** Laminar and turbulent jet flames, droplet evaporation and combustion ($d^2$-law), pulverized solid particle (char and devolatilization) combustion

### 6.4 Industrial Combustion Equipment and Engine Combustion

* **Furnace Burners & Boilers:** Atmospheric and forced-draft gas burners, oil atomizers (pressure-jet, steam/air-assisted, rotary cup), pulverized coal (PC) burners (wall-fired, tangential/corner-fired)
* **Solid-Fuel Firing Systems:** Mechanical stokers (chain/traveling grate, spreader, underfeed), Bubbling Fluidized Bed (BFB) and Circulating Fluidized Bed (CFB) combustors, rotary kilns and incinerators
* **Engine & Turbine Combustion:** SI engine flame propagation, knock/detonation; CI engine injection, ignition delay, premixed vs. mixing-controlled burn; gas turbine annular/can-annular combustors (primary, secondary, dilution zones), dry low-$\text{NO}_x$ (DLN) burners

### 6.5 Combustion Emissions and Pollution Control

* **Pollutant Formation:** Carbon monoxide ($\text{CO}$), unburned hydrocarbons (UHC), Nitrogen Oxides ($\text{NO}_x$: thermal Zeldovich, prompt Fenimore, fuel-bound), Sulfur Oxides ($\text{SO}_x$), Particulate Matter ($\text{PM}_{2.5}, \text{PM}_{10}$, soot/fly ash), dioxins/furans
* **Control Technologies:** Combustion modifications (low-$\text{NO}_x$ burners, staged air, Flue Gas Recirculation—FGR); post-combustion controls—cyclones, Electrostatic Precipitators (ESP), fabric filters (baghouses), wet/dry Flue Gas Desulfurization (FGD / scrubbers), Selective Catalytic/Non-Catalytic Reduction (SCR/SNCR), three-way catalytic converters

## 7. Refrigeration Systems

### 7.1 Refrigeration Principles and Vapor-Compression Cycles

* **Units & Metrics:** Ton of Refrigeration ($\text{TR} = 3.517\text{ kW} = 12{,}000\text{ BTU/hr}$), Refrigerating Effect ($RE$), Coefficient of Performance ($\text{COP}$), Energy Efficiency Ratio ($\text{EER}$), $\text{kW/TR}$
* **Standard & Actual Vapor-Compression:** Standard rating cycle ($-15^\circ\text{C}$ evap, $30^\circ\text{C}$ cond), $P$-$h$ (pressure-enthalpy) and $T$-$s$ diagrams; effects of evaporating/condensing temperature changes, liquid subcooling, suction superheating, liquid-suction heat exchangers, pressure drops, compressor clearance and volumetric efficiency

### 7.2 Multi-Pressure and Non-Vapor-Compression Systems

* **Multi-Pressure Systems:** Flash gas removal (flash tank), intercooling (flash intercooler vs. indirect), multi-evaporator systems (single compressor with back-pressure valves, compound compression with individual/booster compressors), Cascade Refrigeration Systems (low-temp / cryogenic applications)
* **Absorption Refrigeration:** Aqua-ammonia ($\text{NH}_3\text{-H}_2\text{O}$) and Water-Lithium Bromide ($\text{H}_2\text{O-LiBr}$) single- and double-effect cycles, crystallization limits, COP vs. vapor compression
* **Other Refrigeration Methods:** Steam-jet (ejector) refrigeration, air-cycle refrigeration, thermoelectric (Peltier) cooling, vortex tubes, cryogenics basics (Linde-Hampson liquefaction)

### 7.3 Refrigerants and Secondary Coolants

* **Classification & Designation:** ASHRAE Standard 34 numbering (CFCs, HCFCs, HFCs, HFOs, zeotropic 400-series, azeotropic 500-series, natural/inorganic 700-series: $\text{R-717}$ ammonia, $\text{R-744}$ $\text{CO}_2$, $\text{R-290}$ propane)
* **Properties & Environmental Impact:** Thermodynamic suitability, Ozone Depletion Potential (ODP), Global Warming Potential (GWP), TEWI, toxicity/flammability safety groups (A1–A3, B1–B3), Montreal Protocol & Kigali Amendment
* **Lubricants & Brines:** Mineral oil, alkylbenzene, POE, PAG miscibility; secondary refrigerants/brines ($\text{NaCl}$, $\text{CaCl}_2$, ethylene/propylene glycol) and freezing-point depression

### 7.4 Refrigeration System Components

* **Compressors:** Open, semi-hermetic, and hermetic; reciprocating, rotary rolling-piston, scroll, twin/single screw, and centrifugal chillers; capacity control (unloaders, slide valves, inlet guide vanes, VFD)
* **Condensers & Evaporators:** Air-cooled, water-cooled (shell-and-tube, shell-and-coil, brazed plate), and evaporative condensers; Direct Expansion (DX) vs. flooded evaporators, liquid overfeed/recirculation systems
* **Expansion Devices:** Thermostatic Expansion Valve (TXV—internal/external equalizer, superheat setting), Electronic Expansion Valve (EEV), capillary tubes, high-side and low-side float valves, automatic expansion valves
* **Auxiliaries & Safety Controls:** Liquid receivers, suction accumulators, oil separators, filter-driers, sight glasses, solenoid valves, crankcase heaters, high/low-pressure cutouts, oil differential pressure switches, pressure relief valves

### 7.5 Cold Storage Load Calculations, Piping, and Commissioning

* **Refrigeration Load Estimation:** Transmission load (walls, roof, floor—$U$-values, insulation thickness, vapor barriers), product load (sensible cooling, latent freezing, respiration heat), infiltration/air-change load, internal loads (people, lighting, evaporator fan motors, defrost heat), safety factor and equipment run-time (16–20 hrs/day)
* **Applications:** Ice plants (block, flake, tube ice), blast freezers, cold storage warehouses, refrigerated transport
* **Piping & Operations:** Suction, discharge, and liquid line sizing (pressure drop limits and minimum velocity for oil return, double-riser design); defrosting methods (off-cycle, electric, hot-gas, water); pressure testing, deep vacuum evacuation, charging, recovery/recycling

## 8. Air Conditioning and Ventilation

### 8.1 Applied Psychrometrics and Air-Conditioning Processes

* **Psychrometric Analysis:** Exact thermodynamic equations and psychrometric chart mastery for standard and high-altitude barometric pressures
* **Core Processes:** Sensible heating/cooling, cooling and dehumidification (coil bypass factor $BF$, contact factor $CF$, Apparatus Dew Point $ADP$), evaporative cooling, chemical/desiccant dehumidification, steam and water-spray humidification, adiabatic mixing
* **Sensible Heat Factors:** Room Sensible Heat Factor (RSHF), Grand Sensible Heat Factor (GSHF), Effective Sensible Heat Factor (ESHF), supply air state determination, reheat and bypass control

### 8.2 Thermal Comfort and Indoor Air Quality (IAQ)

* **Human Thermal Comfort:** ASHRAE Standard 55, thermal balance of the human body, operative temperature, metabolic rate ($\text{met}$), clothing insulation ($\text{clo}$), Fanger's PMV (Predicted Mean Vote) and PPD (Predicted Percentage of Dissatisfied), comfort zones
* **Indoor Air Quality:** ASHRAE Standard 62.1/62.2, outdoor air ventilation rate procedure (people + area rates), indoor pollutants ($\text{CO}_2$, VOCs, $\text{PM}_{2.5}$), air filtration (MERV ratings, HEPA, ULPA, activated carbon, UVGI)

### 8.3 Cooling and Heating Load Calculations

* **Heat Transfer in Buildings:** Overall heat transfer coefficient ($U$-value) of composite walls/roofs, fenestration (SHGC, Shading Coefficient $SC$), thermal mass and storage effect
* **Cooling Load Methodologies:** ASHRAE CLTD/SCL/CLF method, Radiant Time Series (RTS) method, Heat Balance (HB) method
* **Load Components:**
  * External loads: Solar radiation through glass, conduction through exterior walls/roofs/glazing, partition conduction
  * Internal loads: Occupants (sensible & latent), lighting (ballast & space factors), appliances/equipment
  * Air loads: Infiltration (crack and air-change methods) and outdoor ventilation air (sensible & latent)
  * System loads: Duct heat gain/leakage, supply/return fan heat, pump heat, diversity factors
* **Heating Loads:** Winter design conditions, transmission and infiltration losses, pickup loads

### 8.4 Air Distribution and Duct Design

* **Room Air Diffusion:** Diffusers, grilles, and registers; throw, drop, spread, terminal velocity, Coanda effect, Air Diffusion Performance Index (ADPI), acoustic design (Noise Criteria—NC)
* **Ductwork Hydraulics:** Friction loss charts (Darcy-Weisbach for air), circular equivalent of rectangular ducts ($D_e = 1.30 \frac{(ab)^{0.625}}{(a+b)^{0.25}}$), dynamic fitting losses ($C$-factors)
* **Duct Sizing Methods:** Equal Friction Method, Velocity Reduction Method, Static Regain Method; SMACNA duct construction gauges, dampers (volume, fire, smoke), turning vanes, flexible ducts

### 8.5 HVAC Systems and Hydronic Design

* **System Classifications:**
  * Unitary/DX: Window, split-type, packaged rooftop units (RTU), Variable Refrigerant Flow (VRF/VRV)
  * All-Air Systems: Constant Air Volume (CAV), Variable Air Volume (VAV with terminal boxes), dual-duct, multi-zone, Dedicated Outdoor Air Systems (DOAS)
  * All-Water & Air-Water Systems: Fan Coil Units (FCU—2-pipe vs. 4-pipe), Air Handling Units (AHU), chilled beams
* **Central Plant & Hydronics:** Air-cooled vs. water-cooled chillers, cooling towers (approach, range, make-up/blowdown/drift), chilled water piping (direct vs. reverse return, primary-only variable flow vs. primary-secondary), expansion tanks, air separators, balancing valves, Energy Recovery Ventilators (ERV/HRV)

### 8.6 Ventilation and Exhaust Systems

* **General Ventilation:** Dilution ventilation, Air Changes per Hour (ACH) standards for commercial, hospital (positive/negative pressure rooms), and parking garages
* **Industrial & Specialized Exhaust:** Local Exhaust Ventilation (LEV—canopy, slot, enclosing hoods, capture velocity, minimum transport velocity), commercial kitchen exhaust (makeup air, grease filters), stairwell pressurization and smoke control systems (NFPA 92)

---

# Part III: Power Plants, Industrial Plants, Controls, Safety & Professional Practice

## 9. Power Plant Engineering

### 9.1 Energy Resources and Power Plant Economics

* **Load Curves & Factors:** Chronological load curve, load duration curve, integrated load duration curve; Connected Load, Maximum Demand, Demand Factor, Diversity Factor, Load Factor, Plant Capacity Factor, Plant Use (Utilization) Factor, Reserve Factor
* **Economic Analysis:** Capital (fixed) costs vs. operating (variable/fuel) costs, annual depreciation, cost per $\text{kWh}$ generated, incremental heat rate, economic dispatch basics, electricity tariff structures (demand charge, energy charge, power factor penalty)

### 9.2 Steam (Thermal) Power Plants

* **Layout & Fuel/Ash Handling:** Site selection criteria, coal handling (conveyors, crushers, pulverizers), ash handling (bottom ash and fly ash systems)
* **Steam Generators (Boilers):** Fire-tube vs. water-tube boilers, natural vs. forced circulation, subcritical vs. supercritical/ultra-supercritical boilers; economizers, superheaters, reheaters, air preheaters, soot blowers, boiler mountings and accessories
* **Boiler Performance:** Equivalent evaporation, Factor of Evaporation, Boiler Horsepower (BoHP), boiler thermal efficiency (Direct Input-Output Method and Indirect ASME Heat-Loss Method), draft systems (natural chimney height, forced, induced, balanced draft)
* **Steam Turbines & Condensers:** Impulse (De Laval, Curtis, Rateau) and reaction (Parsons) turbines, compounding, governing (throttle, nozzle, bypass), steam rate and heat rate; surface and jet condensers, condenser vacuum efficiency, cooling water requirements, wet and dry cooling towers, feedwater heaters and deaerators

### 9.3 Diesel and Internal Combustion Power Plants

* **Engine Performance:** 2-stroke and 4-stroke CI/SI engines, indicator diagrams, Indicated Power ($IP$), Brake Power ($BP$), Friction Power ($FP$), IMEP, BMEP, mechanical/indicated thermal/brake thermal/volumetric efficiencies, Specific Fuel Consumption (SFC), engine heat balance
* **Plant Auxiliaries:** Fuel oil storage and day tanks, air intake and supercharging/turbocharging, exhaust and silencers, jacket-water cooling (radiator, heat exchanger, cooling tower), lubrication systems, compressed-air/electric starting, genset sizing (prime vs. standby ratings, derating for altitude and temperature)

### 9.4 Gas Turbine and Combined-Cycle Power Plants

* **Gas Turbine Plants:** Heavy-duty vs. aeroderivative gas turbines, inlet air filtration and evaporative/chiller inlet cooling, regenerators, intercoolers, reheat combustors
* **Combined-Cycle Power Plants (CCPP):** Single- and multi-pressure Heat Recovery Steam Generators (HRSG), pinch point and approach point temperature profiles, supplementary firing, IGCC (Integrated Gasification Combined Cycle), cogeneration/trigeneration

### 9.5 Hydroelectric Power Plants

* **Hydrology & Site Assessment:** Rainfall, runoff, hydrographs, flow duration curves, mass curves (Rippl diagram) for storage sizing
* **Plant Types & Civil Works:** Run-of-river, reservoir/storage, and pumped-storage plants; high/medium/low head classifications; dams, spillways, intakes, trash racks, penstocks (diameter optimization, thickness), water hammer and surge tanks
* **Mechanical & Electrical Equipment:** Pelton, Francis, and Kaplan turbine selection, powerhouse layout, net head, gross head, hydraulic/mechanical/generator efficiencies, $P = \eta \rho g Q H$

### 9.6 Geothermal, Nuclear, and Renewable Power Plants

* **Geothermal Power Plants:** Hydrothermal resources, dry steam plants, single-flash and double-flash steam plants, binary cycle (Organic Rankine Cycle—ORC) plants, reinjection wells, non-condensable gas (NCG) extraction
* **Nuclear Power Plants:** Fission physics, reactor components (fuel, moderator, coolant, control rods, reflector, biological shield); PWR, BWR, PHWR (CANDU), Gas-Cooled, Fast Breeder, and Small Modular Reactors (SMRs); radiation protection and waste management
* **Renewables & Storage:** Solar PV (irradiance, cell/module efficiency, inverters, performance ratio) and Concentrated Solar Power (CSP); Wind Power (power in wind $P = \frac{1}{2}\rho A V^3$, Betz limit $59.3\%$, HAWT vs. VAWT, tip-speed ratio); Biomass/Biogas power; Battery Energy Storage Systems (BESS) and grid integration

## 10. Industrial Plant Engineering

### 10.1 Plant Site Selection, Layout, and Building Utilities

* **Facility Planning:** Site selection factors (utilities, logistics, zoning, environmental), plant layout types (process, product, cellular, fixed-position), flowcharts, equipment clearances, maintenance access

### 10.2 Industrial Piping Systems

* **Codes & Materials:** ASME B31.1 (Power Piping) and B31.3 (Process Piping), ASTM pipe materials, Nominal Pipe Size (NPS) and Schedule numbers (Sch 40, 80, etc.), pipe color coding (ANSI/ASME A13.1)
* **Piping Design & Components:** Economic pipe sizing for liquids, gases, and steam; valves (gate, globe, ball, butterfly, plug, diaphragm, check, pressure-reducing, safety/relief); steam traps (mechanical, thermostatic, thermodynamic); strainers, expansion joints and thermal expansion loops, pipe hangers and supports, thermal insulation
* **Documentation:** Reading and creating Process Flow Diagrams (PFDs), Piping and Instrumentation Diagrams (P&IDs), and piping isometrics

### 10.3 Compressed Air and Industrial Gas Systems

* **Plant Air Design:** Estimating plant air demand (load factor, diversity, leak allowance), compressor selection, air receiver sizing, aftercoolers, moisture separators, compressed air dryers (refrigerated, desiccant, membrane), filtration (ISO 8573-1 air quality classes)
* **Distribution:** Ring-main vs. dead-end headers, condensate drip legs, pressure drop limits, ultrasonic leak detection and energy optimization

### 10.4 Industrial Water Supply, Fire Protection, and Wastewater

* **Water Systems:** Deep wells, booster pumping systems, overhead storage tanks, hydropneumatic pressure tanks, industrial water treatment (filtration, softening, RO, demineralization)
* **Fire Protection Engineering:** NFPA 13 (sprinklers), NFPA 14 (standpipes), NFPA 20 (fire pumps—jockey, electric, diesel fire pumps); wet-pipe, dry-pipe, pre-action, and deluge systems; hydraulic calculations, fire water reserve tank sizing
* **Effluent & Drainage:** Storm drainage, oil-water separators, industrial wastewater treatment basics

### 10.5 Material Handling Systems

* **Conveyors:** Belt conveyors (capacity, belt tension, drive power, idlers, take-ups), screw (auger) conveyors, chain/apron/roller conveyors, bucket elevators, pneumatic conveying (dilute vs. dense phase)
* **Hoisting & Lifting:** Overhead traveling cranes (EOT), jib cranes, monorails, chain/wire-rope hoists, freight elevators, forklifts, automated storage/retrieval systems (AS/RS)

### 10.6 Industrial Energy Management and Maintenance Engineering

* **Energy Management:** Level 1–3 energy audits, steam system optimization (condensate recovery, flash steam recovery, blowdown heat recovery), waste heat recovery (recuperators, regenerators, heat pipes, economizers), ISO 50001
* **Plant Maintenance:** Breakdown (reactive), Preventive (PM), Predictive (PdM—vibration, thermography, ultrasound, oil analysis), Reliability-Centered Maintenance (RCM), Total Productive Maintenance (TPM), Overall Equipment Effectiveness (OEE), Computerized Maintenance Management Systems (CMMS)

## 11. Instrumentation and Control

### 11.1 Measurement Fundamentals and Error Analysis

* **Instrument Characteristics:** Static characteristics (accuracy, precision, repeatability, reproducibility, resolution, threshold, sensitivity, linearity, hysteresis, deadband, range/span); dynamic characteristics (zero-, first-, and second-order instrument response, time constant, damping)
* **Error & Uncertainty:** Systematic vs. random errors, calibration and traceability, propagation of uncertainty (Kline-McClintock root-sum-square method)

### 11.2 Industrial Sensors and Transducers

* **Temperature:** Liquid-in-glass, bimetallic, filled-system thermometers; Thermocouples (Seebeck effect, types J, K, T, E, S, R; cold-junction compensation); RTDs (Pt100, 2/3/4-wire bridges); thermistors; infrared/optical pyrometers
* **Pressure:** Manometers, Bourdon tubes, diaphragms, bellows, capsule gauges; strain-gauge, capacitive, piezoelectric, and resonant-wire transmitters; vacuum gauges (Pirani, McLeod, ionization)
* **Flow:** Differential pressure (orifice, Venturi, flow nozzle, Pitot, Annubar), variable-area (rotameter), turbine, positive-displacement, electromagnetic, vortex-shedding, ultrasonic, thermal mass, and Coriolis mass flow meters
* **Level & Mechanical Quantities:** Sight glasses, floats, displacers, hydrostatic DP cells, capacitance, ultrasonic, radar, nuclear level; LVDTs, optical encoders, tachometers, load cells, strain-gauge torque meters

### 11.3 Signal Conditioning, Telemetry, and Industrial Automation

* **Signal Conditioning:** Wheatstone bridge circuits, instrumentation amplifiers, analog active/passive filters, linearization, ADC/DAC conversion, Nyquist sampling theorem
* **Transmission & Networks:** Pneumatic ($3\text{--}15\text{ psi}$), analog current ($4\text{--}20\text{ mA}$ DC), digital protocols (HART, Modbus, Profibus, Foundation Fieldbus, OPC-UA)
* **Automation Architecture:** Programmable Logic Controllers (PLCs—ladder logic, I/O modules), Distributed Control Systems (DCS), Supervisory Control and Data Acquisition (SCADA), Human-Machine Interfaces (HMI)

### 11.4 Control System Modeling

* **Control Concepts:** Open-loop vs. closed-loop (feedback) control, controlled variable, manipulated variable, setpoint, disturbance, error signal
* **Mathematical Modeling:** Laplace transforms, transfer functions $G(s) = Y(s)/U(s)$, poles and zeros; physical modeling of mechanical (translational/rotational), electrical, fluid/liquid-level, and thermal systems; linearization of nonlinear systems
* **System Representation:** Block diagram algebra and reduction, Signal Flow Graphs (Mason's Gain Formula), State-Space Representation ($\dot{\mathbf{x}} = A\mathbf{x} + B\mathbf{u}$, $\mathbf{y} = C\mathbf{x} + D\mathbf{u}$)

### 11.5 Time-Domain, Stability, and Frequency-Domain Analysis

* **Transient Response:** Standard test inputs (impulse, step, ramp, parabolic); first-order response; second-order response ($\omega_n$, $\zeta$, rise time $t_r$, peak time $t_p$, percent overshoot $\%OS$, settling time $t_s$)
* **Steady-State Error:** System Type (Type 0, 1, 2), static error constants ($K_p, K_v, K_a$)
* **Stability Analysis:** BIBO stability, pole locations in the $s$-plane, Routh-Hurwitz Stability Criterion (including special cases)
* **Root Locus Method:** Rules for sketching root locus (asymptotes, breakaway/break-in points, imaginary-axis crossings, angles of departure/arrival)
* **Frequency-Domain Analysis:** Sinusoidal steady-state response, Bode plots (magnitude in $\text{dB}$ and phase), Gain Margin (GM) and Phase Margin (PM), Polar plots, Nyquist Stability Criterion

### 11.6 Controllers and Final Control Elements

* **Control Actions:** On-Off (bang-bang) with deadband, Proportional (P—proportional band, offset), Integral (I—reset), Derivative (D—rate), PI, PD, and PID controllers; Ziegler-Nichols open-loop (process reaction curve) and closed-loop (ultimate gain) tuning
* **Advanced Control Strategies:** Cascade control, feedforward control, ratio control, split-range control, Smith predictor for dead time
* **Final Control Elements:** Control valves (globe, ball, butterfly), flow coefficient ($C_v$ sizing for liquids, gases, steam), flashing and cavitation, inherent flow characteristics (linear, equal-percentage, quick-opening), fail-open/fail-closed pneumatic diaphragm actuators, positioners, VFDs

## 12. Manufacturing and Industrial Processes with Plant Visits

### 12.1 Fundamentals of Industrial and Manufacturing Systems
*   **Industry Classification:** Discrete parts manufacturing vs. continuous and batch process industries; primary, secondary, and tertiary industrial sectors
*   **Production Systems:** Job shop, batch production, mass production, continuous flow processing, and flexible manufacturing systems (FMS)
*   **Facility Planning:** Plant location factors (raw materials, utilities, logistics, zoning), facility layout types (process, product, cellular, fixed-position), and material flow analysis
*   **Process Engineering Fundamentals:** Conservation of mass and energy across unit operations, steady-state material and energy balances, process yields, conversion, and plant capacity factors
*   **Technical Plant Documentation:** Reading and drafting Block Flow Diagrams (BFD), Process Flow Diagrams (PFD), Piping and Instrumentation Diagrams (P&ID), equipment schedules, and plant plot plans

### 12.2 Unit Operations and Industrial Process Equipment
*   **Size Reduction and Classification:**
    *   Crushers (jaw, gyratory, cone, roll, impact)
    *   Grinding and pulverizing mills (ball, rod, hammer, attrition, vertical roller mills)
    *   Screening and classification (vibrating screens, trommels, grizzlies, air classifiers, hydrocyclones)
*   **Mechanical and Phase Separation:**
    *   Solid-gas separation (settling chambers, cyclones, baghouse filters, electrostatic precipitators, wet scrubbers)
    *   Solid-liquid separation (thickeners, clarifiers, plate-and-frame filter presses, rotary vacuum drum filters, basket and decanter centrifuges)
    *   Liquid-liquid and vapor-liquid separation (coalescers, flash drums, demisters)
*   **Mixing, Agitation, and Blending:**
    *   Liquid agitation (propellers, flat-blade/pitched-blade turbines, paddles, anchors, tank baffling)
    *   Solid-solid blending (ribbon blenders, V-blenders, double-cone tumblers, pug mills)
    *   Inline and static mixers
*   **Thermal and Mass Transfer Equipment:**
    *   Industrial dryers (rotary, spray, fluidized bed, tray, belt, flash, freeze dryers)
    *   Evaporators and crystallizers (single-effect, multiple-effect, falling-film, vacuum pans)
    *   Mass transfer columns (distillation, absorption, stripping, extraction, packed vs. tray towers)
    *   High-temperature equipment (rotary kilns, shaft kilns, reverberatory/induction/arc furnaces, industrial ovens, heat exchangers)
*   **Bulk Material Handling Systems:**
    *   Conveyors (belt, screw/auger, apron, drag/chain, vibrating, pneumatic dilute/dense-phase)
    *   Elevating and lifting equipment (centrifugal and continuous bucket elevators, overhead bridge cranes, jib cranes, hoists)
    *   Storage and feeding (silos, bins, hoppers, rotary airlocks, belt/apron/vibratory feeders)

### 12.3. Primary and Discrete Manufacturing Processes
*   **Metal Casting and Foundry Processes:**
    *   Expendable mold casting (green sand, dry sand, furan/no-bake resin sand, shell molding, investment/lost-wax, lost-foam)
    *   Permanent mold casting (gravity die, high-pressure die, low-pressure die, centrifugal, continuous casting)
    *   Foundry operations (patternmaking, coremaking, molding, gating and risering design, cupola/induction/electric arc melting, fettling, casting defects and inspection)
*   **Bulk Deformation and Sheet Metal Forming:**
    *   Bulk forming (hot and cold rolling, open-die/closed-die/upset forging, direct and indirect extrusion, wire/bar/tube drawing)
    *   Sheet metal working (shearing, blanking, piercing, notching, bending, flanging, deep drawing, hydroforming, metal spinning)
*   **Machining and Material Removal:**
    *   Conventional machining (turning, facing, milling, drilling, reaming, boring, shaping, planing, broaching)
    *   Abrasive finishing (surface/cylindrical/centerless grinding, honing, lapping, polishing, superfinishing)
    *   Non-traditional machining (EDM, wire-EDM, ECM, laser beam, plasma arc, abrasive waterjet, ultrasonic machining)
*   **Joining, Welding, and Assembly:**
    *   Fusion welding (SMAW, GMAW/MIG, GTAW/TIG, FCAW, SAW, oxy-fuel, electron beam, laser welding)
    *   Solid-state welding (resistance spot/seam, friction stir, ultrasonic, explosion welding)
    *   Brazing, soldering, structural adhesive bonding, and mechanical fastening
*   **Polymers, Composites, and Powder Metallurgy:**
    *   Plastics processing (injection molding, profile/film extrusion, blow molding, rotational molding, thermoforming, compression and transfer molding)
    *   Composite fabrication (hand/spray layup, vacuum bagging, resin transfer molding, filament winding, pultrusion)
    *   Powder metallurgy (powder atomization, blending, die compaction, isostatic pressing, sintering, infiltration)
*   **Heat Treatment and Surface Engineering:**
    *   Bulk heat treatment (annealing, normalizing, quenching, tempering, austempering, martempering)
    *   Surface hardening (carburizing, nitriding, carbonitriding, flame and induction hardening)
    *   Surface protection (electroplating, electroless plating, anodizing, hot-dip galvanizing, thermal spraying, PVD/CVD, powder coating)

### 12.4. Major Process Industries and Industrial Plants
*   **Cement Manufacturing:** Quarrying and crushing, raw meal grinding and homogenization, dry vs. wet process, suspension preheater/precalciner towers, rotary kiln clinkerization, grate cooling, gypsum addition, finish grinding, and packing
*   **Iron, Steel, and Metallurgical Plants:** Iron ore sintering/pelletizing, blast furnace ironmaking, Direct Reduced Iron (DRI), Basic Oxygen Furnace (BOF) and Electric Arc Furnace (EAF) steelmaking, ladle metallurgy, continuous slab/billet casting, hot and cold rolling mills, non-ferrous smelting (copper, aluminum)
*   **Sugar Milling and Refining:** Cane handling and shredding, tandem milling vs. diffusion extraction, juice liming and clarification, multiple-effect evaporation, vacuum pan boiling and crystallization, centrifugation, raw sugar refining (affination, carbonatation/phosphatation, decolorization), bagasse-fired cogeneration
*   **Pulp and Paper Manufacturing:** Debarking and wood chipping, chemical pulping (Kraft and sulfite processes), mechanical pulping, pulp washing and bleaching, stock preparation, Fourdrinier and twin-wire paper machines (forming, pressing, drying, calendering), chemical recovery and black liquor boilers
*   **Food, Beverage, and Agro-Industrial Processing:**
    *   Grain and rice milling (cleaning, hulling, paddy separation, whitening, polishing, grading, dust collection)
    *   Flour milling and animal feed pelletizing
    *   Edible oil extraction (mechanical expelling, solvent extraction, refining, deodorizing)
    *   Beverage, dairy, and thermal food processing (pasteurization, UHT, sterilization/retorting, fermentation/brewing, CIP systems, canning/bottling lines, blast freezing and cold storage)
*   **Glass, Ceramics, and Refractories:** Raw material batching, regenerative/recuperative melting furnaces, float glass process, glass container blowing and pressing, annealing lehrs, ceramic body preparation, slip casting, extrusion, pressing, glazing, and tunnel kiln firing
*   **Petrochemical and Chemical Process Plants:** Crude oil desalting and atmospheric/vacuum fractional distillation, fluid catalytic cracking (FCC), hydrotreating, catalytic reforming, polymerization, industrial gas air separation units ($\text{O}_2$, $\text{N}_2$, Ar), ammonia and urea fertilizer synthesis

### 12.5. Plant Utilities, Auxiliary Systems, and Environmental Control
*   **Process Steam and Thermal Utilities:** Fire-tube and water-tube industrial boilers, boiler feedwater systems, steam headers, pressure-reducing and desuperheating stations (PRDS), steam traps, flash steam and condensate recovery, thermal oil (hot oil) heating loops
*   **Compressed Air and Industrial Gas Systems:** Reciprocating, rotary screw, and centrifugal compressors; intake filtration, aftercoolers, wet/dry air receivers, refrigerated and desiccant air dryers, ring-main distribution piping, leak auditing
*   **Water, Cooling, and Wastewater Systems:**
    *   Raw water treatment (clarification, sand/carbon filtration, ion-exchange softening, reverse osmosis, demineralization)
    *   Cooling systems (open/closed cooling towers, evaporative condensers, process chillers, makeup and blowdown control)
    *   Industrial wastewater and Effluent Treatment Plants (ETP): physical, chemical, and biological treatment stages
*   **Pollution Control and Plant Safety:** Flue gas scrubbing and desulfurization, particulate abatement, VOC control, industrial solid/hazardous waste management, noise attenuation, Process Safety Management (PSM), HAZOP fundamentals, Lockout/Tagout (LOTO), and plant fire protection systems

### 12.6. Industrial Automation, Quality Control, and Plant Maintenance
*   **Process Automation and Control:** Industrial sensors and final control elements, Programmable Logic Controllers (PLC), Distributed Control Systems (DCS), Supervisory Control and Data Acquisition (SCADA), CNC and industrial robotics, Automated Storage and Retrieval Systems (AS/RS), Industry 4.0 and IIoT integration
*   **Quality Assurance and Lean Manufacturing:** Statistical Process Control (SPC), process capability ($C_p$, $C_{pk}$), Non-Destructive Testing (NDT: VT, PT, MT, UT, RT), 5S, kaizen, value stream mapping, bottleneck analysis, Six Sigma fundamentals
*   **Plant Maintenance Management:** Corrective, preventive, and predictive maintenance (vibration analysis, infrared thermography, tribology/oil analysis, ultrasonic testing), Reliability-Centered Maintenance (RCM), Total Productive Maintenance (TPM), Overall Equipment Effectiveness (OEE), and turnaround/shutdown planning

### 12.7. Plant Visits, Field Audits, and Technical Documentation
*   **Manufacturing Plant Visits:** Field observation of discrete and continuous production lines, raw-to-finished material flow, process machinery operation, utility interfaces, quality control labs, and plant safety practices
*   **Power Plant Visits:** Field observation of thermal (coal, oil, natural gas, combined cycle), diesel, geothermal, hydroelectric, biomass, or renewable power plants; tracing fuel/working fluid circuits, boiler/reactor islands, turbine-generator halls, condensers, cooling systems, switchyards, and central control rooms
*   **Field Data Gathering and Technical Reporting:** Pre-visit safety briefings and PPE compliance, equipment nameplate and operating parameter logging, reconstructing actual PFDs and layout sketches from site walkthroughs, utility and energy efficiency observations, and preparing formal engineering plant visit reports

## 13. Basic Occupational Safety and Health (BOSH)

### 13.1 OSH Fundamentals, Legislation, and Accident Theory

* **OSH Framework:** Importance of OSH, Philippine OSH Law (RA 11058) and Implementing Rules (DOLE DO 198-18), Occupational Safety and Health Standards (OSHS), safety officer classifications (SO1–SO4), Health and Safety Committees, employee/employer rights and duties
* **Accident Causation:** Direct vs. indirect costs of accidents, unsafe acts vs. unsafe conditions, Heinrich's Domino Theory, Bird's Loss Causation Model, Reason's Swiss Cheese Model; safety metrics (Frequency Rate, Severity Rate, Incidence Rate, Safe Man-Hours)

### 13.2 Hazard Identification, Risk Assessment, and Control (HIRAC)

* **Risk Management:** Identifying safety, health, and environmental hazards; Job Safety Analysis (JSA / JHA), risk matrix (likelihood $\times$ severity)
* **Hierarchy of Controls:** Elimination, Substitution, Engineering Controls, Administrative Controls, and Personal Protective Equipment (PPE)

### 13.3 Industrial Hygiene and Occupational Health

* **Hazard Categories:**
  * Physical hazards: Noise (dBA limits, audiometry), vibration (HAVS/WBV), thermal stress (WBGT heat stress, cold stress), illumination (lux standards), ionizing and non-ionizing radiation
  * Chemical hazards: Routes of entry, Globally Harmonized System (GHS) labeling, Safety Data Sheets (SDS), Threshold Limit Values (TLV-TWA, STEL, Ceiling), Permissible Exposure Limits (PEL)
  * Biological hazards: Pathogens, sanitation, ventilation
  * Ergonomic & Psychosocial hazards: Manual lifting limits (NIOSH equation), repetitive strain / Musculoskeletal Disorders (MSDs), workstation design, workplace stress
* **Industrial Ventilation & Monitoring:** Work Environment Measurement (WEM), local exhaust vs. dilution ventilation, occupational health programs and medical surveillance

### 13.4 Workplace Safety Programs and High-Risk Operations

* **General Shop Safety:** 5S housekeeping, color coding and safety signage, hand and power tool safety
* **Machinery & Energy Control:** Machine guarding (point-of-operation, nip points, interlocks, light curtains), Lockout/Tagout (LOTO) for zero-energy state (electrical, mechanical, hydraulic, pneumatic, thermal)
* **Electrical Safety:** Shock, electrocution, arc flash, arc blast; grounding, GFCI, safe approach boundaries, NFPA 70E basics
* **Permit-to-Work (PTW) Systems:** Hot work permits (welding/cutting fire watch), Confined Space Entry (atmospheric testing for $\text{O}_2$, LEL, $\text{H}_2\text{S}$, $\text{CO}$; attendant, rescue plan), Working at Heights (fall arrest systems, harnesses, scaffolding, ladder safety), crane/rigging and forklift safety

### 13.5 Fire Safety, PPE, and Emergency Preparedness

* **Fire Safety:** Fire triangle and tetrahedron, stages of fire, classes of fire (A, B, C, D, K), portable fire extinguishers (PASS technique), fire detection/alarm/suppression systems, Fire Code of the Philippines (RA 9514) basics
* **PPE Management:** Selection, fit-testing, limitations, and maintenance of head, eye/face, hearing, respiratory (N95, half/full-face, SCBA), hand, foot, and fall protection
* **Emergency Response & Investigation:** Emergency Action Plans, evacuation drills, Incident Command System (ICS), basic first aid; accident investigation (root cause analysis), DOLE Work Accident/Illness Report (WAIR) and Annual Exposure Data Report (AEDR)

## 14. ME Laws, Ethics, Codes and Standards

### 14.1 Philippine Mechanical Engineering Act of 1998 (RA 8495)

* **Scope of Practice:** Definition and legal boundaries of mechanical engineering practice (consultation, design, installation, operation, maintenance, manufacturing, teaching, sales of mechanical equipment/plants)
* **Board of Mechanical Engineering (BME):** Composition, qualifications, powers, and duties under the Professional Regulation Commission (PRC Modernization Act—RA 8981)
* **Licensure & Categories:**
  * Professional Mechanical Engineer (PME): Qualifications, experience, technical report, oral exam, exclusive right to sign and seal mechanical plans
  * Registered Mechanical Engineer (RME): Qualifications, board exam scope, plant supervision capacity limits ($\text{kW}$ thresholds)
  * Certified Plant Mechanic (CPM): Qualifications, exam, plant operation limits
* **Practice Regulations:** Registration, professional seal, roster, foreign reciprocity, temporary special permits, corporate/partnership practice restrictions, suspension/revocation of licenses, penal provisions, Continuing Professional Development Act (RA 10912)

### 14.2 Code of Ethics for Mechanical Engineers

* **PSME Code of Ethics:** Fundamental canons and ethical principles
* **Professional Responsibilities:**
  * Relations with the State and the Public (paramountcy of public safety, health, and welfare; environmental stewardship)
  * Relations with Clients and Employers (faithful agent, confidentiality, avoiding conflicts of interest, truthful reporting)
  * Relations with Fellow Engineers (fair competition, credit for work, constructive criticism, refraining from undercutting/supplanting)
* **Applied Engineering Ethics:** Case studies on engineering disasters, whistleblowing, bribery/corruption, intellectual property, and signing/sealing only within one's area of competence

### 14.3 Engineering Contracts, Specifications, and Related Laws

* **Obligations and Contracts:** Essential elements of a valid contract (consent, object, cause), types of engineering contracts (lump-sum, unit-price, cost-plus, turnkey/EPC), general/special conditions, technical specifications, change orders, liquidated damages, force majeure, warranties, arbitration and dispute resolution
* **Procurement & Labor:** Government Procurement Reform Act (RA 9184) basics, bidding process, Labor Code of the Philippines (wages, hours, benefits, termination), professional liability and torts

### 14.4 Philippine Engineering Codes and Environmental Laws

* **Philippine Mechanical Engineering Code (PSME Code):** Mandatory local rules for boilers, pressure vessels, refrigeration, air conditioning, piping, elevators/escalators, internal combustion engines, and plant safety
* **National Building & Fire Codes:** National Building Code of the Philippines (PD 1096—mechanical permits, certificates of operation) and Revised Fire Code of the Philippines (RA 9514)
* **Environmental & Energy Laws:**
  * Philippine Clean Air Act (RA 8749—emission standards, Permit to Operate)
  * Philippine Clean Water Act (RA 9275—discharge permits)
  * Ecological Solid Waste Management Act (RA 9003) and Toxic Substances/Hazardous Waste Act (RA 6969)
  * Energy Efficiency and Conservation Act (RA 11285—Designated Establishments, Energy Managers/Auditors) and Renewable Energy Act (RA 9513)

### 14.5 International Mechanical Engineering Codes and Standards

* **Pressure Equipment & Piping:** ASME Boiler and Pressure Vessel Code (BPVC—Section I Power Boilers, Section IV Heating Boilers, Section VIII Pressure Vessels, Section IX Welding), ASME B31 Piping Codes (B31.1, B31.3, B31.5), API 650/653 (storage tanks)
* **HVAC-R & Fire Protection:** ASHRAE Standards (15 Safety for Refrigeration, 34 Refrigerants, 55 Thermal Comfort, 62.1 Ventilation, 90.1 Energy Efficiency), SMACNA duct standards, NFPA Codes (13, 14, 20, 30, 54, 70, 90A)
* **Materials, Quality & Management:** ASTM material standards, ISO 9001 (Quality), ISO 14001 (Environment), ISO 45001 (OSH), ISO 50001 (Energy Management), TEMA (heat exchangers), HI (Hydraulic Institute)