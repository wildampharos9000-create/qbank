# REVIEWER-QUEUE.md: Exam Reviewer Distillation Queue

Inventory of all **375 reading packs** in `My Drive/ME REVIEW/READINGS/` against the **11 existing reviewers** in `QBank App/study/` (**364 pending**).

## Scheduling & Quota Rules (`_CONTEXT/gemini-quota-model.json`)
- **Reset window:** 5 hours (`wave_spacing_minutes: 315`, i.e. 5h 15m between waves).
- **Wave cap:** Stay under **80%** of the 5-hour quota per wave; check `https://gemini.google.com/usage` before and after each wave.
- **Task sizing:** **5 to 7 tasks per wave** (1 large 10k+ word pack per task, or 2 small <8k word packs batched per task).
- **Output pool:** `My Drive/ME REVIEW/GEMINI-OUT/reviewers/<course-slug>/` (`<Title> - Reviewer.md` + `handoff.md`).

## Summary by Course

| Tier | Group | Course | Total Packs | Done | Pending |
|---|---|---|---:|---:|---:|
| Tier 1 | MDSP | Machine Design 1 | 13 | 7 | 6 |
| Tier 1 | MDSP | Machine Design 2 | 19 | 0 | 19 |
| Tier 1 | PIPE | Power Plant Engineering | 20 | 4 | 16 |
| Tier 1 | PIPE | Industrial Plant Engineering | 12 | 0 | 12 |
| Tier 2 | PIPE | Air Conditioning and Ventilation | 7 | 0 | 7 |
| Tier 2 | PIPE | Combustion Engineering | 6 | 0 | 6 |
| Tier 2 | PIPE | Fluid Machineries | 9 | 0 | 9 |
| Tier 2 | PIPE | Fluid Mechanics | 11 | 0 | 11 |
| Tier 2 | PIPE | Heat Transfer | 8 | 0 | 8 |
| Tier 2 | PIPE | Instrumentation and Control | 6 | 0 | 6 |
| Tier 2 | PIPE | Refrigeration Systems | 9 | 0 | 9 |
| Tier 2 | PIPE | Renewable Energy and Energy Management | 9 | 0 | 9 |
| Tier 2 | PIPE | Thermodynamics 1 | 12 | 0 | 12 |
| Tier 2 | PIPE | Thermodynamics 2 | 9 | 0 | 9 |
| Tier 2 | MDSP | Computer-Aided Drafting | 6 | 0 | 6 |
| Tier 2 | MDSP | Engineering Drawing | 6 | 0 | 6 |
| Tier 2 | MDSP | Machine Elements | 8 | 0 | 8 |
| Tier 2 | MDSP | Machine Shop Theory | 9 | 0 | 9 |
| Tier 2 | MDSP | Manufacturing and Industrial Processes | 11 | 0 | 11 |
| Tier 2 | MDSP | Materials Science and Engineering | 9 | 0 | 9 |
| Tier 2 | MDSP | Mechanics of Deformable Bodies | 12 | 0 | 12 |
| Tier 2 | MDSP | Mechatronics Engineering | 8 | 0 | 8 |
| Tier 2 | MDSP | Vibration Engineering | 6 | 0 | 6 |
| Tier 2 | MDSP | Workshop Theory and Practice | 5 | 0 | 5 |
| Tier 3 | MESL | Advanced Mathematics for ME | 7 | 0 | 7 |
| Tier 3 | MESL | Basic Electrical Engineering | 5 | 0 | 5 |
| Tier 3 | MESL | Basic Electronics | 5 | 0 | 5 |
| Tier 3 | MESL | Basic Occupational Safety and Health | 5 | 0 | 5 |
| Tier 3 | MESL | Calculus 1 | 9 | 0 | 9 |
| Tier 3 | MESL | Calculus 2 | 9 | 0 | 9 |
| Tier 3 | MESL | Chemistry for Engineers | 11 | 0 | 11 |
| Tier 3 | MESL | Computer Fundamentals and Programming | 5 | 0 | 5 |
| Tier 3 | MESL | DC and AC Machinery | 6 | 0 | 6 |
| Tier 3 | MESL | Differential Equations | 12 | 0 | 12 |
| Tier 3 | MESL | Dynamics of Rigid Bodies | 8 | 0 | 8 |
| Tier 3 | MESL | Engineering Data Analysis | 6 | 0 | 6 |
| Tier 3 | MESL | Engineering Economics | 8 | 0 | 8 |
| Tier 3 | MESL | Engineering Management | 9 | 0 | 9 |
| Tier 3 | MESL | General Mathematics | 10 | 0 | 10 |
| Tier 3 | MESL | ME Laws, Ethics, Codes and Standards | 6 | 0 | 6 |
| Tier 3 | MESL | Physics for Engineers | 13 | 0 | 13 |
| Tier 3 | MESL | Statics of Rigid Bodies | 11 | 0 | 11 |

---

## Tier 1: Priority 4 Courses (Current Semester / Core)

### Machine Design 1 (7/13 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional) | 6,374 w | 4 | `md1-adhesive-shrink-snapfit` | PENDING |
| 2 | Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design | 10,160 w | 6 | `md1-combined-stress` | PENDING |
| 3 | Cotter and Knuckle Joints | 10,059 w | 11 | `md1-cotter-knuckle` | PENDING |
| 4 | Finite Element Stress Analysis (FEA) Verification, Mesh Convergence, and Singularity Pitfalls (optional) | 7,479 w | 6 | `md1-fea-verification` | PENDING |
| 5 | Fracture Mechanics, Crack Growth (Paris Law), and Damage-Tolerant Design (optional) | 5,346 w | 6 | `md1-fracture-mechanics` | PENDING |
| 6 | Introduction to Machine Design | 13,230 w | 39 | `md1-intro` | DONE (`Introduction to Machine Design - Reviewer.md`) |
| 7 | Keys and Couplings | 11,114 w | 29 | `md1-keys` | DONE (`Keys and Couplings - Reviewer.md`) |
| 8 | Mechanical Springs | 12,076 w | 24 | `md1-springs` | DONE (`Mechanical Springs - Reviewer.md`) |
| 9 | Power Screws | 10,353 w | 15 | `md1-power-screws` | DONE (`Power Screws - Reviewer.md`) |
| 10 | Screws and Fasteners | 13,805 w | 37 | `md1-fasteners` | DONE (`Screws and Fasteners - Reviewer.md`) |
| 11 | Shaft Design | 13,365 w | 42 | `md1-shafts` | DONE (`Shaft Design - Reviewer.md`) |
| 12 | Tolerances and Manufacturing Allowances | 10,242 w | 29 | `md1-tolerances` | DONE (`Tolerances and Manufacturing Allowances - Reviewer.md`) |
| 13 | Variable Stresses and Fatigue | 9,851 w | 11 | `md1-fatigue` | PENDING |

### Machine Design 2 (0/19 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | ASME Section VIII Pressure Vessel Nozzle Reinforcement and Saddle Support Design (optional) | 6,284 w | 6 | `md2-asme-nozzle-saddle` | PENDING |
| 2 | Brakes | 11,051 w | 15 | `md2-brakes` | PENDING |
| 3 | Clutches | 9,941 w | 12 | `md2-clutches` | PENDING |
| 4 | Flat Belt Drives and Pulleys | 10,848 w | 16 | `md2-flat-belts` | PENDING |
| 5 | Flywheels | 11,328 w | 17 | `md2-flywheels` | PENDING |
| 6 | Gearbox System Layout, Housing Stiffness, Thermal Rating, and Seal Selection (optional) | 5,516 w | 4 | `gearbox-system-layout` | PENDING |
| 7 | Helical, Bevel and Worm Gears | 13,279 w | 15 | `md2-helical-bevel-worm` | PENDING |
| 8 | Internal Combustion Engine Parts | 14,276 w | 12 | `md2-ic-engine-parts` | PENDING |
| 9 | Levers | 8,397 w | 10 | `md2-levers` | PENDING |
| 10 | Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes | 7,432 w | 7 | `md2-lubricants-regimes` | PENDING |
| 11 | Pressure Vessels | 12,280 w | 18 | `md2-pressure-vessels` | PENDING |
| 12 | Riveted Joints | 11,382 w | 17 | `md2-riveted-joints` | PENDING |
| 13 | Rolling Contact Bearings | 9,747 w | 14 | `md2-rolling-bearings` | PENDING |
| 14 | Sliding Contact Bearings | 11,832 w | 15 | `md2-sliding-bearings` | PENDING |
| 15 | Spur Gears | 13,423 w | 18 | `md2-spur-gears` | PENDING |
| 16 | Tribology, Elastohydrodynamic Lubrication (EHL), and Surface Wear Mechanisms (optional) | 7,193 w | 6 | `md2-tribology-ehl-wear` | PENDING |
| 17 | V-belt, Rope and Chain Drives | 11,054 w | 12 | `md2-vbelt-rope-chain` | PENDING |
| 18 | Welded Joints | 9,789 w | 19 | `md2-welded-joints` | PENDING |
| 19 | Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives | 10,925 w | 6 | `md2-wire-ropes-chains` | PENDING |

### Power Plant Engineering (4/20 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control | 9,726 w | 6 | `ppe-boiler-water-treatment` | PENDING |
| 2 | Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional) | 9,991 w | 6 | `ppe-ccus` | PENDING |
| 3 | Combined Cycle Power Plants | 12,543 w | 15 | `combined-cycle` | DONE (`Combined Cycle Power Plant - Reviewer.md`) |
| 4 | Condensers, Cooling Towers and Feedwater Pumps | 10,229 w | 20 | `ppe-condensers-cooling-towers-bfp` | PENDING |
| 5 | Diesel Power Plants | 18,570 w | 17 | `ppe-diesel-alco` | PENDING |
| 6 | Draft Systems and Chimneys | 13,115 w | 12 | `ppe-chimney-alco` | PENDING |
| 7 | Gas Turbine Power Plants | 17,298 w | 15 | `ppe-gas-turbine-alco` | DONE (`Gas Turbine Power Plants - Reviewer.md`) |
| 8 | Geothermal Power Plants | 13,467 w | 11 | `geothermal` | DONE (`Geothermal Power Plant - Reviewer.md`) |
| 9 | Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional) | 10,459 w | 6 | `ppe-grid-stability-droop-blackstart-dispatch` | PENDING |
| 10 | Hydroelectric Power Plants | 16,542 w | 15 | `ppe-hydro-alco` | DONE (`Hydroelectric Power Plants - Reviewer.md`) |
| 11 | Introduction to Power Plants | 11,847 w | 16 | `ppe-intro` | PENDING |
| 12 | Machine Foundations | 12,235 w | 8 | `ppe-foundations-alco` | PENDING |
| 13 | Non-conventional and Nuclear Power Plants | 15,054 w | 21 | `ppe-nonconventional-nuclear` | PENDING |
| 14 | Nuclear energy & advanced reactors | 11,711 w | 6 | none | PENDING |
| 15 | Power Plant Economics | 10,683 w | 9 | `ppe-power-plant-economics` | PENDING |
| 16 | Steam Generators (Boilers) | 19,123 w | 24 | `ppe-boilers-alco` | PENDING |
| 17 | Steam Power Plant Layout, Circuits and Components | 19,182 w | 35 | `ppe-steam-cycles-alco` | PENDING |
| 18 | Steam Prime Movers (Nozzles, Turbines and Engines) | 14,009 w | 20 | `ppe-steam-prime-movers-alco` | PENDING |
| 19 | Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional) | 9,751 w | 6 | `ppe-supercritical-steam-cycles` | PENDING |
| 20 | Variable Load Problems | 14,442 w | 11 | `ppe-variable-load-alco` | PENDING |

### Industrial Plant Engineering (0/12 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Air Compressors | 6,434 w | 10 | `ipe-air-compressors-alco` | PENDING |
| 2 | Compressed Air and Industrial Gas Systems | 8,260 w | 6 | `ipe-plant-air` | PENDING |
| 3 | Industrial Energy Management and Maintenance Engineering | 9,192 w | 5 | `ipe-energy-maintenance` | PENDING |
| 4 | Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return | 10,515 w | 6 | `ipe-steam-distribution` | PENDING |
| 5 | Industrial Water Supply, Fire Protection, and Wastewater | 10,624 w | 4 | `ipe-water-fire` | PENDING |
| 6 | Major Process Industries and Industrial Plants | 12,489 w | 7 | `ipe-process-industries` | PENDING |
| 7 | Material Handling Systems | 7,768 w | 4 | `ipe-material-handling` | PENDING |
| 8 | Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional) | 10,605 w | 5 | `ipe-pipe-stress-and-flexibility` | PENDING |
| 9 | Piping Systems | 10,063 w | 10 | `ipe-piping-systems` | PENDING |
| 10 | Plant Site Selection, Layout, and Building Utilities | 8,518 w | 5 | `ipe-plant-layout` | PENDING |
| 11 | Reliability-Centered Maintenance (RCM), Root Cause Failure Analysis, and Turnaround Planning (optional) | 10,788 w | 5 | `ipe-rcm-rcfa-turnaround` | PENDING |
| 12 | Unit Operations and Industrial Process Equipment | 10,996 w | 7 | `ipe-unit-operations` | PENDING |

## Tier 2: Remaining PIPE & MDSP Board Courses

### Air Conditioning and Ventilation (0/7 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation | 14,577 w | 7 | none | PENDING |
| 2 | Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional) | 11,816 w | 7 | none | PENDING |
| 3 | Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional) | 12,152 w | 7 | none | PENDING |
| 4 | HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics | 11,628 w | 7 | none | PENDING |
| 5 | Moist Air Thermodynamics and Reading the Psychrometric Chart | 7,861 w | 5 | none | PENDING |
| 6 | Psychrometrics and Air Conditioning Processes | 6,002 w | 5 | none | PENDING |
| 7 | Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation | 11,153 w | 7 | none | PENDING |

### Combustion Engineering (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Chemical Kinetics of Flame Propagation, Detonation, and Knocking (optional) | 11,088 w | 6 | none | PENDING |
| 2 | Combustion and Flue Gas Analysis | 15,334 w | 5 | none | PENDING |
| 3 | Fuels and Their Properties | 12,378 w | 4 | none | PENDING |
| 4 | Hydrogen, Ammonia, and Synthetic Low-Carbon Fuel Combustion (optional) | 9,103 w | 6 | none | PENDING |
| 5 | Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control | 9,626 w | 7 | none | PENDING |
| 6 | Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature | 10,190 w | 6 | none | PENDING |

### Fluid Machineries (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Compressor Surge, Choke Maps, and Anti-Surge Control Loops (optional) | 10,756 w | 5 | none | PENDING |
| 2 | Compressors | 13,057 w | 13 | none | PENDING |
| 3 | Fans and Blowers | 6,302 w | 10 | none | PENDING |
| 4 | Hydraulic Turbines | 13,356 w | 10 | none | PENDING |
| 5 | Positive Displacement Pumps | 9,668 w | 8 | none | PENDING |
| 6 | Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation | 8,434 w | 7 | none | PENDING |
| 7 | Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional) | 9,337 w | 5 | none | PENDING |
| 8 | Pumps | 8,709 w | 6 | none | PENDING |
| 9 | Turbomachinery Fundamentals | 14,897 w | 13 | none | PENDING |

### Fluid Mechanics (0/11 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Computational Fluid Dynamics (CFD) Discretization and Turbulence Modeling (optional) | 13,451 w | 7 | none | PENDING |
| 2 | Dimensional Analysis and Similitude | 8,802 w | 11 | none | PENDING |
| 3 | External Flow, Boundary Layers, Drag and Lift | 9,800 w | 10 | none | PENDING |
| 4 | Fluid Kinematics, Bernoulli, Energy and Momentum | 12,662 w | 15 | none | PENDING |
| 5 | Fluid Properties and Fundamentals | 11,271 w | 14 | none | PENDING |
| 6 | Fluid Statics | 11,646 w | 15 | none | PENDING |
| 7 | Fluid Statics, Flow and Pipe Losses | 5,477 w | 6 | none | PENDING |
| 8 | Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends) | 9,662 w | 6 | none | PENDING |
| 9 | Open Channel Flow and Flow Measurement | 14,817 w | 15 | none | PENDING |
| 10 | Pipe Flow, Losses and Networks | 11,827 w | 15 | none | PENDING |
| 11 | Water Hammer, Pressure Surge Transients, and Slurry-Two-Phase Pipe Flow (optional) | 12,993 w | 9 | none | PENDING |

### Heat Transfer (0/8 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) | 9,945 w | 5 | none | PENDING |
| 2 | Conduction, Convection, Radiation and Heat Exchangers | 6,419 w | 5 | none | PENDING |
| 3 | Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler) | 10,588 w | 7 | none | PENDING |
| 4 | Forced and Natural Convection Correlations | 11,729 w | 9 | none | PENDING |
| 5 | Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional) | 10,278 w | 5 | none | PENDING |
| 6 | Pinch Analysis and Heat Exchanger Network Synthesis (optional) | 11,233 w | 5 | none | PENDING |
| 7 | Steady-State Conduction and Thermal Resistance Networks | 8,309 w | 7 | none | PENDING |
| 8 | Thermal Radiation, Blackbody Laws, and View Factor Enclosures | 9,224 w | 5 | none | PENDING |

### Instrumentation and Control (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Control systems | 11,536 w | 6 | none | PENDING |
| 2 | Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional) | 13,166 w | 7 | none | PENDING |
| 3 | Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control | 12,379 w | 6 | none | PENDING |
| 4 | Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional) | 12,273 w | 6 | none | PENDING |
| 5 | Modeling, stability & PID controllers | 14,365 w | 8 | none | PENDING |
| 6 | Process Instrumentation, Sensors, Transmitters, and Final Control Valves | 11,066 w | 7 | none | PENDING |

### Refrigeration Systems (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Cold Storage, Ice Plants, and Refrigeration Load Estimation | 8,875 w | 5 | none | PENDING |
| 2 | Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional) | 9,145 w | 5 | none | PENDING |
| 3 | Expansion Devices, Refrigerant Controls, Valves, and System Servicing | 10,729 w | 6 | none | PENDING |
| 4 | Multi-Stage, Cascade, and Absorption Refrigeration | 3,986 w | 6 | none | PENDING |
| 5 | Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols | 11,349 w | 7 | none | PENDING |
| 6 | Refrigeration Compressors, Condensers, and Evaporators | 10,373 w | 5 | none | PENDING |
| 7 | Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating | 9,087 w | 8 | none | PENDING |
| 8 | Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional) | 9,575 w | 6 | none | PENDING |
| 9 | Vapor Compression Refrigeration | 5,304 w | 5 | none | PENDING |

### Renewable Energy and Energy Management (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Energy management & auditing | 11,255 w | 7 | none | PENDING |
| 2 | Energy resources & Philippine framework | 9,739 w | 5 | none | PENDING |
| 3 | Energy storage & grid integration | 10,984 w | 6 | none | PENDING |
| 4 | Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines | 11,014 w | 5 | none | PENDING |
| 5 | Green Hydrogen Electrolyzers, Ammonia Carriers, and Power-to-X Systems (optional) | 9,894 w | 6 | none | PENDING |
| 6 | Micro-hydro, geothermal, biomass & ocean energy | 14,627 w | 6 | none | PENDING |
| 7 | Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional) | 10,767 w | 6 | none | PENDING |
| 8 | Solar energy engineering | 11,093 w | 6 | none | PENDING |
| 9 | Wind energy engineering | 12,363 w | 6 | none | PENDING |

### Thermodynamics 1 (0/12 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Energy, Work, Heat, and the First Law for Closed Systems | 13,175 w | 23 | none | PENDING |
| 2 | Entropy | 14,705 w | 8 | none | PENDING |
| 3 | Equations of State; Ideal and Real Gases | 10,559 w | 5 | none | PENDING |
| 4 | Exergy, Availability, Irreversibility, and Second-Law Efficiency | 12,292 w | 7 | none | PENDING |
| 5 | First Law for Open Systems (Control Volumes) | 10,706 w | 7 | none | PENDING |
| 6 | Introduction, Systems, and Basic Concepts | 10,635 w | 17 | none | PENDING |
| 7 | Non-Equilibrium Thermodynamics and Finite-Time Heat Engine Limits (optional) | 7,742 w | 6 | none | PENDING |
| 8 | Properties of Pure Compressible Substances | 11,441 w | 9 | none | PENDING |
| 9 | Statistical Thermodynamics and Microscopic Origins of Entropy (optional) | 6,845 w | 5 | none | PENDING |
| 10 | Temperature and the Zeroth Law | 6,928 w | 5 | none | PENDING |
| 11 | The Second Law of Thermodynamics | 10,720 w | 7 | none | PENDING |
| 12 | Thermodynamic Properties and Processes of Gases and Vapors | 4,876 w | 5 | none | PENDING |

### Thermodynamics 2 (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles | 10,778 w | 5 | none | PENDING |
| 2 | Equations of State for Real Fluid Mixtures and Fugacity-Activity Models (optional) | 7,607 w | 5 | none | PENDING |
| 3 | Gas Power Cycles | 7,885 w | 12 | none | PENDING |
| 4 | Introductory Compressible Flow | 13,235 w | 16 | none | PENDING |
| 5 | Non-Reacting Gas Mixtures (Dalton and Amagat Laws) | 9,127 w | 6 | none | PENDING |
| 6 | Refrigeration and Heat Pump Cycles | 12,938 w | 16 | none | PENDING |
| 7 | Supersonic Aerothermodynamics, Oblique Shocks, and Fanno-Rayleigh Duct Flow (optional) | 6,988 w | 5 | none | PENDING |
| 8 | Thermodynamic Property Relations | 7,611 w | 8 | none | PENDING |
| 9 | Vapor and Combined Power Cycles | 20,620 w | 38 | none | PENDING |

### Computer-Aided Drafting (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | 2D CAD fundamentals | 10,605 w | 7 | none | PENDING |
| 2 | 3D parametric & assembly modeling | 10,669 w | 7 | none | PENDING |
| 3 | Generative Design, Topology Optimization, and Lattice Modeling (optional) | 7,738 w | 6 | none | PENDING |
| 4 | Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control | 10,447 w | 6 | none | PENDING |
| 5 | Reverse Engineering with 3D Laser Scanning and Point-Cloud Mesh Surfacing (optional) | 7,442 w | 6 | none | PENDING |
| 6 | Specialized CAD & GD&T | 11,625 w | 7 | none | PENDING |

### Engineering Drawing (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Descriptive Geometry, Intersections, and Sheet-Metal Developments | 12,839 w | 7 | none | PENDING |
| 2 | Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings | 11,498 w | 6 | none | PENDING |
| 3 | Engineering drawing & standards | 8,892 w | 7 | none | PENDING |
| 4 | Industrial Design Sketching, Exploded Technical Illustrations, and Patent Drawings (optional) | 6,354 w | 4 | none | PENDING |
| 5 | Piping Isometrics, P&ID Drafting Symbols, and Plant Layout Drawings (optional) | 8,206 w | 6 | none | PENDING |
| 6 | Projections, sections & working drawings | 12,821 w | 8 | none | PENDING |

### Machine Elements (0/8 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Cams and Followers | 10,140 w | 13 | none | PENDING |
| 2 | Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms | 12,020 w | 6 | none | PENDING |
| 3 | Force Analysis, Balancing and Flywheels | 9,726 w | 13 | none | PENDING |
| 4 | Gears and Gear Trains | 9,656 w | 17 | none | PENDING |
| 5 | Kinematic Synthesis of Four-Bar Linkages and Compliant Mechanisms (optional) | 6,099 w | 6 | none | PENDING |
| 6 | Mechanisms, Linkages and Mobility | 10,754 w | 17 | none | PENDING |
| 7 | Position, Velocity and Acceleration Analysis | 8,484 w | 15 | none | PENDING |
| 8 | Spatial Mechanisms, Universal Joints (Cardan Error), and Constant-Velocity Drives (optional) | 7,975 w | 6 | none | PENDING |

### Machine Shop Theory (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Coordinate Measuring Machines (CMM), Optical Comparators, and Laser Interferometry (optional) | 7,625 w | 5 | none | PENDING |
| 2 | Drilling, Boring, Reaming, Shaping, Planing, and Broaching | 11,070 w | 6 | none | PENDING |
| 3 | Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting | 11,038 w | 6 | none | PENDING |
| 4 | Machine tools & operations | 12,768 w | 8 | none | PENDING |
| 5 | Measuring tools & metrology | 11,817 w | 7 | none | PENDING |
| 6 | Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids | 11,437 w | 7 | none | PENDING |
| 7 | Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals | 12,839 w | 7 | none | PENDING |
| 8 | Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression (optional) | 8,421 w | 6 | none | PENDING |
| 9 | Tolerances, fits & standards | 11,676 w | 7 | none | PENDING |

### Manufacturing and Industrial Processes (0/11 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Advanced Joining and Welding Processes | 10,406 w | 6 | none | PENDING |
| 2 | Bulk Deformation and Metal Forming | 9,760 w | 8 | none | PENDING |
| 3 | Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional) | 6,983 w | 5 | none | PENDING |
| 4 | Metal Casting Processes | 10,203 w | 6 | none | PENDING |
| 5 | Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control | 10,996 w | 5 | none | PENDING |
| 6 | Non-Traditional Machining and Additive Manufacturing | 8,862 w | 6 | none | PENDING |
| 7 | Powder Metallurgy, Polymer, and Composite Processing | 11,245 w | 6 | none | PENDING |
| 8 | Production Systems and Process Selection | 9,540 w | 5 | none | PENDING |
| 9 | Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing (optional) | 7,504 w | 5 | none | PENDING |
| 10 | Sheet Metal Forming Processes | 10,503 w | 6 | none | PENDING |
| 11 | Surface Engineering, Automation, and Quality Systems | 9,729 w | 6 | none | PENDING |

### Materials Science and Engineering (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Atomic Structure, Bonding and Crystallography | 10,430 w | 16 | none | PENDING |
| 2 | Engineering Materials and Corrosion | 10,751 w | 20 | none | PENDING |
| 3 | Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels | 9,638 w | 7 | none | PENDING |
| 4 | Fractography, Metallographic Failure Analysis, and Creep-Rupture Life (optional) | 10,887 w | 7 | none | PENDING |
| 5 | Imperfections and Diffusion in Solids | 10,956 w | 14 | none | PENDING |
| 6 | Mechanical Properties, Dislocations and Strengthening | 9,322 w | 21 | none | PENDING |
| 7 | Phase Diagrams, Phase Transformations and Heat Treatment | 11,323 w | 16 | none | PENDING |
| 8 | Polymers, Ceramics, Glasses, Refractories, and Composite Materials | 9,101 w | 7 | none | PENDING |
| 9 | Shape-Memory Alloys, Superalloys, and Nanostructured Coatings (optional) | 9,941 w | 7 | none | PENDING |

### Mechanics of Deformable Bodies (0/12 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Axial Loading | 11,807 w | 11 | none | PENDING |
| 2 | Bending | 9,758 w | 17 | none | PENDING |
| 3 | Columns and Struts | 3,265 w | 5 | none | PENDING |
| 4 | Combined Loadings and Thin-Walled Pressure Vessels | 10,922 w | 14 | none | PENDING |
| 5 | Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional) | 11,820 w | 6 | none | PENDING |
| 6 | Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections (optional) | 10,526 w | 5 | none | PENDING |
| 7 | Deflection of Beams | 9,520 w | 16 | none | PENDING |
| 8 | Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories | 10,039 w | 7 | none | PENDING |
| 9 | Stress and Strain Transformation | 8,903 w | 12 | none | PENDING |
| 10 | Stress, Strain and Mechanical Properties | 12,034 w | 16 | none | PENDING |
| 11 | Torsion | 11,650 w | 15 | none | PENDING |
| 12 | Transverse Shear | 7,978 w | 10 | none | PENDING |

### Mechatronics Engineering (0/8 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Actuators, power electronics & drives | 14,498 w | 7 | none | PENDING |
| 2 | CAN Bus, Industrial Ethernet, and Real-Time Embedded RTOS Control (optional) | 11,975 w | 7 | none | PENDING |
| 3 | Digital logic, microcontrollers & PLCs | 12,459 w | 7 | none | PENDING |
| 4 | Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional) | 12,336 w | 6 | none | PENDING |
| 5 | Mechatronic architecture & interfacing | 11,965 w | 7 | none | PENDING |
| 6 | Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation | 12,742 w | 7 | none | PENDING |
| 7 | Robotics kinematics, dynamics & control | 12,813 w | 7 | none | PENDING |
| 8 | Sensors, encoders & signal conditioning | 12,426 w | 7 | none | PENDING |

### Vibration Engineering (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional) | 13,820 w | 7 | none | PENDING |
| 2 | Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed | 12,821 w | 7 | none | PENDING |
| 3 | Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics | 15,355 w | 7 | none | PENDING |
| 4 | Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional) | 12,077 w | 7 | none | PENDING |
| 5 | SDOF, MDOF, continuous & diagnostics | 13,614 w | 7 | none | PENDING |
| 6 | Vibrations | 12,355 w | 7 | none | PENDING |

### Workshop Theory and Practice (0/5 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting | 11,678 w | 6 | none | PENDING |
| 2 | Hand tools & bench work | 12,765 w | 6 | none | PENDING |
| 3 | Rigging Hardware, Slings, Hoist Signals, and Heavy Shop Handling (optional) | 11,030 w | 6 | none | PENDING |
| 4 | Tool Sharpening, Drill-Point Grinding, and Hand-Tool Restoration (optional) | 12,318 w | 6 | none | PENDING |
| 5 | Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking | 12,075 w | 6 | none | PENDING |

## Tier 3: MESL Courses

### Advanced Mathematics for ME (0/7 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Advanced math- matrices, vectors & complex numbers | 12,983 w | 6 | none | PENDING |
| 2 | Complex Numbers, Analytic Functions, and Residue Calculus | 11,885 w | 6 | none | PENDING |
| 3 | Fourier analysis, PDEs & numerical methods | 15,562 w | 7 | none | PENDING |
| 4 | Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature | 11,324 w | 6 | none | PENDING |
| 5 | Tensor Calculus for Continuum Mechanics (optional) | 14,574 w | 6 | none | PENDING |
| 6 | Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals | 11,053 w | 5 | none | PENDING |
| 7 | Wavelets, Fast Fourier Transform Algorithms, and Digital Signal Filtering (optional) | 10,906 w | 6 | none | PENDING |

### Basic Electrical Engineering (0/5 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits | 11,655 w | 5 | none | PENDING |
| 2 | Electrical Grounding, Arc-Flash Hazards, and Overcurrent Protection Basics (optional) | 9,925 w | 5 | none | PENDING |
| 3 | Electrical fundamentals & circuits | 11,811 w | 7 | none | PENDING |
| 4 | Harmonics, Power Quality, and Non-Linear Industrial Loads (optional) | 10,598 w | 5 | none | PENDING |
| 5 | Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor | 9,692 w | 5 | none | PENDING |

### Basic Electronics (0/5 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Electronics & instrumentation devices | 12,731 w | 8 | none | PENDING |
| 2 | Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates | 11,734 w | 7 | none | PENDING |
| 3 | Printed Circuit Board Layout, EMI Shielding, and Sensor Wiring Noise (optional) | 10,540 w | 6 | none | PENDING |
| 4 | Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) | 10,642 w | 7 | none | PENDING |
| 5 | Switched-Mode Power Supplies and Inverter Topologies (optional) | 12,589 w | 7 | none | PENDING |

### Basic Occupational Safety and Health (0/5 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Ergonomics, Human Factors Engineering, and Biomechanical Load Limits (optional) | 11,724 w | 6 | none | PENDING |
| 2 | Fire protection & industrial safety | 11,563 w | 6 | none | PENDING |
| 3 | OSH legislation, HIRAC & industrial hygiene | 13,405 w | 6 | none | PENDING |
| 4 | Process Safety Management (PSM), HAZOP, and Dust-Vapor Explosion Prevention (optional) | 11,848 w | 6 | none | PENDING |
| 5 | Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces | 11,190 w | 6 | none | PENDING |

### Calculus 1 (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Automatic Differentiation and Sensitivity Analysis in Engineering (optional) | 10,346 w | 5 | none | PENDING |
| 2 | Calculus of Variations and the Brachistochrone Problem (optional) | 10,024 w | 4 | none | PENDING |
| 3 | Curve Sketching, Rates and Optimization | 13,240 w | 7 | none | PENDING |
| 4 | Differential Geometry of Plane Curves and Foundational Theorems | 9,886 w | 5 | none | PENDING |
| 5 | Differentials, Newton-Raphson and Indeterminate Forms | 10,725 w | 5 | none | PENDING |
| 6 | Differentiation Fundamentals and Techniques | 9,502 w | 6 | none | PENDING |
| 7 | Limits and Continuity | 6,117 w | 6 | none | PENDING |
| 8 | Partial Differentiation | 11,501 w | 5 | none | PENDING |
| 9 | Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives | 8,618 w | 5 | none | PENDING |

### Calculus 2 (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Applications of Integration | 14,040 w | 6 | none | PENDING |
| 2 | Elliptic Integrals and Nonelementary Engineering Functions (optional) | 9,787 w | 5 | none | PENDING |
| 3 | Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus | 9,764 w | 5 | none | PENDING |
| 4 | Foundations of Integration | 10,378 w | 5 | none | PENDING |
| 5 | Fractional Calculus and Memory-Dependent Viscoelastic Models (optional) | 8,675 w | 5 | none | PENDING |
| 6 | Multiple Integrals | 10,576 w | 5 | none | PENDING |
| 7 | Parametric and Polar Calculus | 10,176 w | 5 | none | PENDING |
| 8 | Sequences and Infinite Series | 11,937 w | 5 | none | PENDING |
| 9 | Techniques of Integration | 11,713 w | 5 | none | PENDING |

### Chemistry for Engineers (0/11 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Battery Chemistry, Fuel Cells, and Solid-State Electrolytes (optional) | 9,213 w | 5 | none | PENDING |
| 2 | Chemical Equations, Stoichiometry, Gases, and Solutions | 9,005 w | 5 | none | PENDING |
| 3 | Chemical Kinetics, Equilibrium, and Acid-Base Chemistry | 8,871 w | 5 | none | PENDING |
| 4 | Electrochemistry and Corrosion | 9,731 w | 5 | none | PENDING |
| 5 | Energy, Thermochemistry, and Chemical Thermodynamics | 7,369 w | 5 | none | PENDING |
| 6 | Gas Laws, Non-Ideal Gas Chemistry, and Solution Concentrations (Molarity, Molality, Normality) | 7,756 w | 6 | none | PENDING |
| 7 | Hydrocarbons, Engineering Materials, and Fuels | 7,321 w | 4 | none | PENDING |
| 8 | Matter, Atomic Structure, Periodicity, and Chemical Bonding | 9,372 w | 5 | none | PENDING |
| 9 | Nuclear Chemistry and Radiochemistry | 8,638 w | 4 | none | PENDING |
| 10 | Polymer Chemistry, Lubricants, and Industrial Surfactants (optional) | 8,442 w | 3 | none | PENDING |
| 11 | Water and Environmental Chemistry | 8,889 w | 4 | none | PENDING |

### Computer Fundamentals and Programming (0/5 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Computer fundamentals | 11,180 w | 7 | `cfp-computer-fundamentals` | PENDING |
| 2 | Machine Learning and Surrogate Modeling for Mechanical Systems (optional) | 11,848 w | 6 | none | PENDING |
| 3 | Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting | 11,091 w | 6 | none | PENDING |
| 4 | Programming, data structures & engineering computing | 10,744 w | 7 | none | PENDING |
| 5 | Scientific Python, MATLAB, and Engineering Simulation Workflows (optional) | 10,227 w | 7 | none | PENDING |

### DC and AC Machinery (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | DC & AC machinery | 12,097 w | 7 | none | PENDING |
| 2 | Industrial Substation Switchgear, Protective Relays, and Emergency Generator Paralleling (optional) | 11,124 w | 6 | none | PENDING |
| 3 | Power transmission & distribution | 10,775 w | 6 | none | PENDING |
| 4 | Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency | 10,333 w | 6 | none | PENDING |
| 5 | Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection | 11,176 w | 6 | none | PENDING |
| 6 | Variable Frequency Drives (VFDs), Soft Starters, and Motor Harmonics (optional) | 10,942 w | 6 | none | PENDING |

### Differential Equations (0/12 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Applications of First-Order ODEs | 11,823 w | 6 | none | PENDING |
| 2 | Applications of Higher-Order ODEs | 11,696 w | 7 | none | PENDING |
| 3 | First-Order ODEs | 10,604 w | 6 | none | PENDING |
| 4 | Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories | 8,062 w | 5 | none | PENDING |
| 5 | Higher-Order Linear ODEs | 12,842 w | 6 | none | PENDING |
| 6 | Laplace Transforms | 12,472 w | 6 | none | PENDING |
| 7 | Nonlinear Dynamics, Phase Portraits, Bifurcations, and Chaos (optional) | 12,348 w | 7 | none | PENDING |
| 8 | Numerical Methods for ODEs | 11,580 w | 7 | none | PENDING |
| 9 | ODE Fundamentals and Qualitative Analysis | 11,168 w | 6 | none | PENDING |
| 10 | Perturbation Methods and Asymptotic Approximations in Mechanics (optional) | 13,305 w | 6 | none | PENDING |
| 11 | Series Solutions and Special Functions | 14,281 w | 6 | none | PENDING |
| 12 | Systems of ODEs | 14,327 w | 8 | none | PENDING |

### Dynamics of Rigid Bodies (0/8 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Gyroscopic Motion and 3D Euler Equations of Rigid Bodies (optional) | 12,034 w | 6 | none | PENDING |
| 2 | Kinematics of particles | 11,075 w | 6 | none | PENDING |
| 3 | Kinetics, work-energy & momentum | 12,874 w | 6 | none | PENDING |
| 4 | Lagrangian and Hamiltonian Analytical Mechanics (optional) | 11,851 w | 6 | none | PENDING |
| 5 | Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution) | 11,158 w | 6 | none | PENDING |
| 6 | Particle Kinetics - Work, Energy, Power, and Conservation | 8,458 w | 5 | none | PENDING |
| 7 | Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion | 11,389 w | 6 | none | PENDING |
| 8 | Rotation & rigid-body dynamics | 14,489 w | 6 | none | PENDING |

### Engineering Data Analysis (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Bayesian Inference, Markov Chains, and Monte Carlo Simulation (optional) | 9,860 w | 6 | none | PENDING |
| 2 | Combinatorics - Permutations, Combinations, and Counting Principles | 8,965 w | 5 | none | PENDING |
| 3 | Probability & statistics | 13,193 w | 8 | none | PENDING |
| 4 | Random Variables and Discrete-Continuous Probability Distributions | 10,564 w | 6 | none | PENDING |
| 5 | Statistical inference, regression & DOE | 13,523 w | 8 | none | PENDING |
| 6 | Weibull Reliability Modeling and Survival Analysis of Machine Parts (optional) | 12,406 w | 8 | none | PENDING |

### Engineering Economics (0/8 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Annuities, Perpetuities, Capitalized Cost, and Bond Valuation | 10,077 w | 6 | none | PENDING |
| 2 | Depreciation, Depletion and Taxes | 10,567 w | 16 | none | PENDING |
| 3 | Evaluating Engineering Alternatives | 10,485 w | 15 | none | PENDING |
| 4 | Financial Accounting and Capital Financing | 10,952 w | 15 | none | PENDING |
| 5 | Project Finance, Power Purchase Agreements (PPAs), and Infrastructure Valuation (optional) | 11,950 w | 8 | none | PENDING |
| 6 | Real Options Valuation and Monte Carlo Risk Analysis in Capital Budgeting (optional) | 11,681 w | 6 | none | PENDING |
| 7 | Replacement, Breakeven and Risk | 10,637 w | 15 | none | PENDING |
| 8 | Time Value of Money, Interest and Cash Flow Equivalence | 10,532 w | 18 | none | PENDING |

### Engineering Management (0/9 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Controlling and Project Management | 12,102 w | 18 | none | PENDING |
| 2 | Decision Making and Planning | 11,575 w | 16 | none | PENDING |
| 3 | Engineering Microeconomics - Supply, Demand, Market Structures, and Business Organizations | 11,576 w | 6 | none | PENDING |
| 4 | Foundations of Engineering Management | 12,295 w | 13 | none | PENDING |
| 5 | Lean Six Sigma, Theory of Constraints, and Kaizen Shop-Floor Systems (optional) | 11,281 w | 7 | none | PENDING |
| 6 | Managing Engineering Operations and Innovation | 9,885 w | 27 | none | PENDING |
| 7 | Organizing, Staffing and Leading | 12,685 w | 20 | none | PENDING |
| 8 | Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ) | 12,446 w | 7 | none | PENDING |
| 9 | Supply Chain Resilience, ERP Systems, and Engineering Maintenance Economics (optional) | 12,204 w | 7 | none | PENDING |

### General Mathematics (0/10 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Algebra and Equations | 13,342 w | 3 | none | PENDING |
| 2 | Algebraic Word Problems and Rate-Mixture-Clock Modeling | 13,156 w | 7 | none | PENDING |
| 3 | Analytic Geometry | 9,544 w | 3 | none | PENDING |
| 4 | Conic Sections and General Second-Degree Curves | 10,926 w | 5 | none | PENDING |
| 5 | Cryptography, Modular Number Theory, and Error-Correcting Codes (optional) | 7,395 w | 4 | none | PENDING |
| 6 | Logarithms, Exponents, Binomial Theorem, and Number Theory | 9,294 w | 5 | none | PENDING |
| 7 | Non-Euclidean Geometry and Projective Transformations (optional) | 8,166 w | 4 | none | PENDING |
| 8 | Plane and Solid Geometry (Mensuration) | 9,799 w | 3 | none | PENDING |
| 9 | Plane and Spherical Trigonometry | 9,664 w | 3 | none | PENDING |
| 10 | Sequences, Series, and Progressions | 7,070 w | 4 | none | PENDING |

### ME Laws, Ethics, Codes and Standards (0/6 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Engineering Contracts, Government Procurement (RA 9184), and Professional Liability | 11,015 w | 5 | none | PENDING |
| 2 | Forensic Engineering, Expert Witness Practice, and Failure Investigation Ethics (optional) | 11,156 w | 5 | none | PENDING |
| 3 | ME laws, codes & professional practice | 13,057 w | 8 | none | PENDING |
| 4 | Patent Law, Trade Secrets, and Engineering Intellectual Property Strategy (optional) | 12,608 w | 5 | none | PENDING |
| 5 | Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003) | 11,604 w | 6 | none | PENDING |
| 6 | RA 8495, contracts & international codes | 12,585 w | 6 | none | PENDING |

### Physics for Engineers (0/13 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Acoustics, Noise Propagation, and Architectural Sound Attenuation (optional) | 11,897 w | 5 | none | PENDING |
| 2 | Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics | 10,963 w | 6 | none | PENDING |
| 3 | Fluid Mechanics (Physics Level) | 10,944 w | 5 | none | PENDING |
| 4 | Geometric and Physical Optics, Wave Interference, and Modern Physics | 11,535 w | 5 | none | PENDING |
| 5 | Heat, Kinetic Theory, and Thermodynamics (Physics Level) | 11,320 w | 5 | none | PENDING |
| 6 | Laser Physics, Photonics, and Optical Metrology Principles (optional) | 8,857 w | 4 | none | PENDING |
| 7 | Magnetism, Electromagnetic Induction, and Maxwell's Equations | 11,197 w | 6 | none | PENDING |
| 8 | Newton's Laws of Motion and Particle Dynamics | 8,981 w | 5 | none | PENDING |
| 9 | Oscillations, Mechanical Waves, and Sound | 10,832 w | 5 | none | PENDING |
| 10 | Rotational Motion, Static Equilibrium, Elasticity, and Gravitation | 10,737 w | 5 | none | PENDING |
| 11 | Units, Dimensions, Conversions, and Measurement | 9,680 w | 5 | none | PENDING |
| 12 | Vectors and Kinematics | 10,415 w | 5 | none | PENDING |
| 13 | Work, Energy, Power, and Linear Momentum | 9,716 w | 5 | none | PENDING |

### Statics of Rigid Bodies (0/11 done)

| # | Reading Pack | Size | Figs | Drill ID | Status |
|---:|---|---:|---:|---|---|
| 1 | Catenary Suspension Cables, Arch Thrust Lines, and Tensegrity Structures (optional) | 10,691 w | 3 | none | PENDING |
| 2 | Centroids, Center of Gravity, and Moments of Inertia | 11,373 w | 5 | none | PENDING |
| 3 | Dry Friction and Applications | 10,939 w | 5 | none | PENDING |
| 4 | Equilibrium of Rigid Bodies | 9,606 w | 5 | none | PENDING |
| 5 | Force System Resultants | 10,381 w | 5 | none | PENDING |
| 6 | Force Vectors and Particle Equilibrium | 10,354 w | 5 | none | PENDING |
| 7 | Graphic Statics and Funicular Polygon Structural Design (optional) | 8,955 w | 5 | none | PENDING |
| 8 | Internal Forces, Beams, and Cables | 9,830 w | 5 | none | PENDING |
| 9 | Principle of Virtual Work and Stability | 8,915 w | 4 | none | PENDING |
| 10 | Shear and Bending Moment Diagrams for Determinate Beams | 10,209 w | 6 | none | PENDING |
| 11 | Structural Analysis (Trusses, Frames, and Machines) | 8,383 w | 5 | none | PENDING |
