---
type: index
generated: topic_web
---

# PIPE Topic Web

Every topic placed after the topics it needs. Built by `QBank App\tools\topic_web.py` from the `needs:` list in each reading pack and from `QBANK\TOPIC WEB.md` (topics with no pack yet). Do not edit by hand: change a pack's `needs:` and run the program again.

Showing **PIPE** topics only (using their global prerequisite levels, including cross-group prerequisites). Full cross-subject map: [[Topic Web Roadmap]].

Placed: 118 topics (67 with a pack, 26 planned, 25 optional). Packs not placed yet (no `needs:`): 0.

## Next to write

Planned required topics whose needs all have packs:

- **Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature** (Combustion Engineering)
- **Steady-State Conduction and Thermal Resistance Networks** (Heat Transfer)
- **Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control** (Combustion Engineering)
- **Process Instrumentation, Sensors, Transmitters, and Final Control Valves** (Control Engineering)
- **Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends)** (Fluid Mechanics)
- **Exergy, Availability, Irreversibility, and Second-Law Efficiency** (Thermodynamics 1)
- **Non-Reacting Gas Mixtures (Dalton and Amagat Laws)** (Thermodynamics 2)
- **Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation** (Fluid Machineries)
- **Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating** (Refrigeration Systems)
- **Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles** (Thermodynamics 2)

## Level 0

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Introduction, Systems, and Basic Concepts]] | Thermodynamics 1 | nothing | yes |

## Level 1

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Fluid Properties and Fundamentals]] | Fluid Mechanics | [[Introduction, Systems, and Basic Concepts]] | yes |
| [[Temperature and the Zeroth Law]] | Thermodynamics 1 | [[Introduction, Systems, and Basic Concepts]] | yes |

## Level 2

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Dimensional Analysis and Similitude]] | Fluid Mechanics | [[Fluid Properties and Fundamentals]] | yes |
| [[Properties of Pure Compressible Substances]] | Thermodynamics 1 | [[Temperature and the Zeroth Law]] | yes |

## Level 3

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Equations of State; Ideal and Real Gases]] | Thermodynamics 1 | [[Properties of Pure Compressible Substances]] | yes |

## Level 4

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Fluid Statics]] | Fluid Mechanics | [[Fluid Properties and Fundamentals]], [[Foundations of Integration]] | yes |
| [[Energy, Work, Heat, and the First Law for Closed Systems]] | Thermodynamics 1 | [[Properties of Pure Compressible Substances]], [[Equations of State; Ideal and Real Gases]], [[Foundations of Integration]] | yes |

## Level 5

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Fuels and Their Properties]] | Combustion Engineering | [[Hydrocarbons, Engineering Materials, and Fuels]], [[Equations of State; Ideal and Real Gases]], [[Energy, Work, Heat, and the First Law for Closed Systems]] | yes |
| [[First Law for Open Systems (Control Volumes)]] | Thermodynamics 1 | [[Energy, Work, Heat, and the First Law for Closed Systems]] | yes |

## Level 6

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Combustion and Flue Gas Analysis]] | Combustion Engineering | [[Fuels and Their Properties]], [[Chemical Equations, Stoichiometry, Gases, and Solutions]], [[First Law for Open Systems (Control Volumes)]] | yes |
| Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature | Combustion Engineering | [[Fuels and Their Properties]], [[Energy, Thermochemistry, and Chemical Thermodynamics]], [[First Law for Open Systems (Control Volumes)]] | planned |
| [[Fluid Kinematics, Bernoulli, Energy and Momentum]] | Fluid Mechanics | [[Fluid Statics]], [[First Law for Open Systems (Control Volumes)]], [[Partial Differentiation]] | yes |
| Steady-State Conduction and Thermal Resistance Networks | Heat Transfer | [[Energy, Work, Heat, and the First Law for Closed Systems]], [[First-Order ODEs]] | planned |
| [[The Second Law of Thermodynamics]] | Thermodynamics 1 | [[First Law for Open Systems (Control Volumes)]] | yes |

## Level 7

| Topic | Course | Needs | Pack |
|---|---|---|---|
| Chemical Kinetics of Flame Propagation, Detonation, and Knocking (optional) | Combustion Engineering | Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature | optional |
| Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control | Combustion Engineering | [[Combustion and Flue Gas Analysis]] | planned |
| Process Instrumentation, Sensors, Transmitters, and Final Control Valves | Control Engineering | [[Electronics & instrumentation devices]], [[Fluid Kinematics, Bernoulli, Energy and Momentum]] | planned |
| [[Turbomachinery Fundamentals]] | Fluid Machineries | [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Dimensional Analysis and Similitude]] | yes |
| [[External Flow, Boundary Layers, Drag and Lift]] | Fluid Mechanics | [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Dimensional Analysis and Similitude]] | yes |
| Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends) | Fluid Mechanics | [[Fluid Kinematics, Bernoulli, Energy and Momentum]] | planned |
| [[Pipe Flow, Losses and Networks]] | Fluid Mechanics | [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Dimensional Analysis and Similitude]] | yes |
| Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler) | Heat Transfer | Steady-State Conduction and Thermal Resistance Networks, [[Higher-Order Linear ODEs]] | planned |
| Thermal Radiation, Blackbody Laws, and View Factor Enclosures | Heat Transfer | Steady-State Conduction and Thermal Resistance Networks | planned |
| [[Entropy]] | Thermodynamics 1 | [[The Second Law of Thermodynamics]], [[Foundations of Integration]] | yes |

## Level 8

| Topic | Course | Needs | Pack |
|---|---|---|---|
| Hydrogen, Ammonia, and Synthetic Low-Carbon Fuel Combustion (optional) | Combustion Engineering | Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control | optional |
| [[Control systems]] | Control Engineering | [[Laplace Transforms]], [[Electrical fundamentals & circuits]] | yes |
| [[Compressors]] | Fluid Machineries | [[Turbomachinery Fundamentals]], [[Equations of State; Ideal and Real Gases]], [[First Law for Open Systems (Control Volumes)]], [[Entropy]] | yes |
| [[Fans and Blowers]] | Fluid Machineries | [[Turbomachinery Fundamentals]], [[Pipe Flow, Losses and Networks]] | yes |
| [[Pumps]] | Fluid Machineries | [[Turbomachinery Fundamentals]], [[Pipe Flow, Losses and Networks]] | yes |
| Computational Fluid Dynamics (CFD) Discretization and Turbulence Modeling (optional) | Fluid Mechanics | [[External Flow, Boundary Layers, Drag and Lift]], [[Fourier analysis, PDEs & numerical methods]] | optional |
| [[Fluid Statics, Flow and Pipe Losses]] | Fluid Mechanics | [[Fluid Statics]], [[Pipe Flow, Losses and Networks]] | yes |
| [[Open Channel Flow and Flow Measurement]] | Fluid Mechanics | [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Pipe Flow, Losses and Networks]] | yes |
| Water Hammer, Pressure Surge Transients, and Slurry-Two-Phase Pipe Flow (optional) | Fluid Mechanics | [[Pipe Flow, Losses and Networks]] | optional |
| [[Conduction, Convection, Radiation and Heat Exchangers]] | Heat Transfer | [[First Law for Open Systems (Control Volumes)]], [[Pipe Flow, Losses and Networks]], [[External Flow, Boundary Layers, Drag and Lift]], [[First-Order ODEs]] | yes |
| Forced and Natural Convection Correlations | Heat Transfer | Steady-State Conduction and Thermal Resistance Networks, [[Pipe Flow, Losses and Networks]], [[External Flow, Boundary Layers, Drag and Lift]] | planned |
| [[Energy storage & grid integration]] | Renewable Energy and Energy Management | [[Power transmission & distribution]], [[Electrochemistry and Corrosion]] | yes |
| Exergy, Availability, Irreversibility, and Second-Law Efficiency | Thermodynamics 1 | [[Entropy]], [[First Law for Open Systems (Control Volumes)]] | planned |
| Statistical Thermodynamics and Microscopic Origins of Entropy (optional) | Thermodynamics 1 | [[Entropy]], [[Probability & statistics]] | optional |
| [[Thermodynamic Properties and Processes of Gases and Vapors]] | Thermodynamics 1 | [[Equations of State; Ideal and Real Gases]], [[Energy, Work, Heat, and the First Law for Closed Systems]], [[Entropy]] | yes |
| [[Gas Power Cycles]] | Thermodynamics 2 | [[Equations of State; Ideal and Real Gases]], [[First Law for Open Systems (Control Volumes)]], [[Entropy]] | yes |
| [[Introductory Compressible Flow]] | Thermodynamics 2 | [[First Law for Open Systems (Control Volumes)]], [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Entropy]] | yes |
| Non-Reacting Gas Mixtures (Dalton and Amagat Laws) | Thermodynamics 2 | [[Equations of State; Ideal and Real Gases]], [[Entropy]] | planned |
| [[Refrigeration and Heat Pump Cycles]] | Thermodynamics 2 | [[Properties of Pure Compressible Substances]], [[First Law for Open Systems (Control Volumes)]], [[The Second Law of Thermodynamics]], [[Entropy]] | yes |
| [[Thermodynamic Property Relations]] | Thermodynamics 2 | [[Entropy]], [[Partial Differentiation]] | yes |
| [[Vapor and Combined Power Cycles]] | Thermodynamics 2 | [[Properties of Pure Compressible Substances]], [[Entropy]] | yes |

## Level 9

| Topic | Course | Needs | Pack |
|---|---|---|---|
| Moist Air Thermodynamics and Reading the Psychrometric Chart | Air-conditioning and Ventilation Systems | Non-Reacting Gas Mixtures (Dalton and Amagat Laws), [[Properties of Pure Compressible Substances]] | planned |
| [[Psychrometrics and Air Conditioning Processes]] | Air-conditioning and Ventilation Systems | [[Equations of State; Ideal and Real Gases]], [[First Law for Open Systems (Control Volumes)]], [[Conduction, Convection, Radiation and Heat Exchangers]] | yes |
| [[Modeling, stability & PID controllers]] | Control Engineering | [[Control systems]], [[Systems of ODEs]] | yes |
| Compressor Surge, Choke Maps, and Anti-Surge Control Loops (optional) | Fluid Machineries | [[Compressors]], [[Control systems]] | optional |
| [[Hydraulic Turbines]] | Fluid Machineries | [[Turbomachinery Fundamentals]], [[Open Channel Flow and Flow Measurement]] | yes |
| [[Positive Displacement Pumps]] | Fluid Machineries | [[Pumps]] | yes |
| Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation | Fluid Machineries | [[Pumps]] | planned |
| Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) | Heat Transfer | Forced and Natural Convection Correlations, Thermal Radiation, Blackbody Laws, and View Factor Enclosures, [[Properties of Pure Compressible Substances]] | planned |
| [[Diesel Power Plants]] | Power Plant Design with Renewable Energy | [[Gas Power Cycles]], [[Combustion and Flue Gas Analysis]], [[Conduction, Convection, Radiation and Heat Exchangers]] | yes |
| [[Draft Systems and Chimneys]] | Power Plant Design with Renewable Energy | [[Combustion and Flue Gas Analysis]], [[Fans and Blowers]] | yes |
| [[Gas Turbine Power Plants]] | Power Plant Design with Renewable Energy | [[Gas Power Cycles]], [[Compressors]], [[Combustion and Flue Gas Analysis]] | yes |
| [[Introduction to Power Plants]] | Power Plant Design with Renewable Energy | [[Vapor and Combined Power Cycles]], [[Gas Power Cycles]] | yes |
| Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating | Refrigeration Systems | [[Properties of Pure Compressible Substances]], [[Thermodynamic Property Relations]], [[Refrigeration and Heat Pump Cycles]] | planned |
| [[Vapor Compression Refrigeration]] | Refrigeration Systems | [[Refrigeration and Heat Pump Cycles]], [[Conduction, Convection, Radiation and Heat Exchangers]] | yes |
| Green Hydrogen Electrolyzers, Ammonia Carriers, and Power-to-X Systems (optional) | Renewable Energy and Energy Management | [[Energy storage & grid integration]] | optional |
| Non-Equilibrium Thermodynamics and Finite-Time Heat Engine Limits (optional) | Thermodynamics 1 | Exergy, Availability, Irreversibility, and Second-Law Efficiency | optional |
| Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles | Thermodynamics 2 | [[Gas Power Cycles]], [[Vapor and Combined Power Cycles]], [[Introductory Compressible Flow]] | planned |
| Equations of State for Real Fluid Mixtures and Fugacity-Activity Models (optional) | Thermodynamics 2 | [[Thermodynamic Property Relations]], Non-Reacting Gas Mixtures (Dalton and Amagat Laws) | optional |
| Supersonic Aerothermodynamics, Oblique Shocks, and Fanno-Rayleigh Duct Flow (optional) | Thermodynamics 2 | [[Introductory Compressible Flow]] | optional |

## Level 10

| Topic | Course | Needs | Pack |
|---|---|---|---|
| Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation | Air-conditioning and Ventilation Systems | [[Psychrometrics and Air Conditioning Processes]], [[Conduction, Convection, Radiation and Heat Exchangers]] | planned |
| Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional) | Control Engineering | Process Instrumentation, Sensors, Transmitters, and Final Control Valves, [[Modeling, stability & PID controllers]] | optional |
| Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control | Control Engineering | [[Modeling, stability & PID controllers]] | planned |
| Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional) | Fluid Machineries | Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation, [[Fans and Blowers]] | optional |
| Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional) | Heat Transfer | Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) | optional |
| Pinch Analysis and Heat Exchanger Network Synthesis (optional) | Heat Transfer | Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) | optional |
| [[Hydroelectric Power Plants]] | Power Plant Design with Renewable Energy | [[Hydraulic Turbines]], [[Open Channel Flow and Flow Measurement]] | yes |
| [[Machine Foundations]] | Power Plant Design with Renewable Energy | [[Vibrations]], [[Centroids, Center of Gravity, and Moments of Inertia]] | yes |
| [[Variable Load Problems]] | Power Plant Design with Renewable Energy | [[Introduction to Power Plants]] | yes |
| Cold Storage, Ice Plants, and Refrigeration Load Estimation | Refrigeration Systems | [[Vapor Compression Refrigeration]], [[Conduction, Convection, Radiation and Heat Exchangers]] | planned |
| [[Multi-Stage, Cascade, and Absorption Refrigeration]] | Refrigeration Systems | [[Vapor Compression Refrigeration]] | yes |
| Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols | Refrigeration Systems | Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating, [[Hydrocarbons, Engineering Materials, and Fuels]] | planned |
| Refrigeration Compressors, Condensers, and Evaporators | Refrigeration Systems | [[Vapor Compression Refrigeration]], [[Compressors]] | planned |
| [[Energy resources & Philippine framework]] | Renewable Energy and Energy Management | [[Introduction to Power Plants]] | yes |
| Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines | Renewable Energy and Energy Management | [[Power transmission & distribution]], [[Evaluating Engineering Alternatives]], [[Introduction to Power Plants]] | planned |

## Level 11

| Topic | Course | Needs | Pack |
|---|---|---|---|
| Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation | Air-conditioning and Ventilation Systems | Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation, [[Fans and Blowers]], [[Pipe Flow, Losses and Networks]] | planned |
| HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics | Air-conditioning and Ventilation Systems | Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation, [[Vapor Compression Refrigeration]] | planned |
| Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional) | Control Engineering | Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control | optional |
| [[Power Plant Economics]] | Power Plant Design with Renewable Energy | [[Variable Load Problems]], [[Evaluating Engineering Alternatives]], [[Depreciation, Depletion and Taxes]] | yes |
| Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional) | Refrigeration Systems | [[Multi-Stage, Cascade, and Absorption Refrigeration]] | optional |
| Expansion Devices, Refrigerant Controls, Valves, and System Servicing | Refrigeration Systems | [[Vapor Compression Refrigeration]], Refrigeration Compressors, Condensers, and Evaporators | planned |
| Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional) | Refrigeration Systems | [[Multi-Stage, Cascade, and Absorption Refrigeration]], Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols | optional |
| [[Solar energy engineering]] | Renewable Energy and Energy Management | [[Energy resources & Philippine framework]], [[Conduction, Convection, Radiation and Heat Exchangers]] | yes |
| [[Wind energy engineering]] | Renewable Energy and Energy Management | [[Energy resources & Philippine framework]], [[External Flow, Boundary Layers, Drag and Lift]] | yes |

## Level 12

| Topic | Course | Needs | Pack |
|---|---|---|---|
| Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional) | Air-conditioning and Ventilation Systems | Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation | optional |
| Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional) | Air-conditioning and Ventilation Systems | HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics | optional |
| [[Material Handling Systems]] | Industrial Plant Engineering | [[Work, Energy, Power, and Linear Momentum]], [[Production Systems and Process Selection]] | yes |
| [[Plant Site Selection, Layout, and Building Utilities]] | Industrial Plant Engineering | [[Managing Engineering Operations and Innovation]], [[Production Systems and Process Selection]] | yes |
| Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional) | Power Plant Design with Renewable Energy | [[Power Plant Economics]], [[Power transmission & distribution]] | optional |
| [[Energy management & auditing]] | Renewable Energy and Energy Management | [[Power Plant Economics]], [[Vapor Compression Refrigeration]], [[Psychrometrics and Air Conditioning Processes]] | yes |

## Level 13

| Topic | Course | Needs | Pack |
|---|---|---|---|
| Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional) | Renewable Energy and Energy Management | [[Energy storage & grid integration]], [[Energy management & auditing]] | optional |

## Level 14

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Piping Systems]] | Industrial Plant Engineering | [[Pipe Flow, Losses and Networks]], [[Pressure Vessels]] | yes |

## Level 15

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Air Compressors]] | Industrial Plant Engineering | [[Compressors]], [[Piping Systems]] | yes |
| Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return | Industrial Plant Engineering | [[Piping Systems]], [[Properties of Pure Compressible Substances]] | planned |
| [[Industrial Water Supply, Fire Protection, and Wastewater]] | Industrial Plant Engineering | [[Piping Systems]], [[Pumps]], [[Water and Environmental Chemistry]] | yes |
| Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional) | Industrial Plant Engineering | [[Piping Systems]], [[Combined Loadings and Thin-Walled Pressure Vessels]] | optional |
| [[Steam Power Plant Layout, Circuits and Components]] | Power Plant Design with Renewable Energy | [[Introduction to Power Plants]], [[Piping Systems]] | yes |

## Level 16

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Compressed Air and Industrial Gas Systems]] | Industrial Plant Engineering | [[Air Compressors]], [[Piping Systems]] | yes |
| [[Industrial Energy Management and Maintenance Engineering]] | Industrial Plant Engineering | [[Piping Systems]], [[Steam Power Plant Layout, Circuits and Components]], [[Managing Engineering Operations and Innovation]] | yes |
| [[Unit Operations and Industrial Process Equipment]] | Industrial Plant Engineering | [[Fluid Properties and Fundamentals]], [[Pipe Flow, Losses and Networks]], [[Steam Power Plant Layout, Circuits and Components]] | yes |
| [[Combined Cycle Power Plants]] | Power Plant Design with Renewable Energy | [[Gas Turbine Power Plants]], [[Steam Power Plant Layout, Circuits and Components]] | yes |
| [[Non-conventional and Nuclear Power Plants]] | Power Plant Design with Renewable Energy | [[Nuclear Chemistry and Radiochemistry]], [[Steam Power Plant Layout, Circuits and Components]] | yes |
| [[Steam Generators (Boilers)]] | Power Plant Design with Renewable Energy | [[Steam Power Plant Layout, Circuits and Components]], [[Combustion and Flue Gas Analysis]], [[Conduction, Convection, Radiation and Heat Exchangers]] | yes |

## Level 17

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Major Process Industries and Industrial Plants]] | Industrial Plant Engineering | [[Unit Operations and Industrial Process Equipment]], [[Steam Power Plant Layout, Circuits and Components]] | yes |
| Reliability-Centered Maintenance (RCM), Root Cause Failure Analysis, and Turnaround Planning (optional) | Industrial Plant Engineering | [[Industrial Energy Management and Maintenance Engineering]] | optional |
| Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control | Power Plant Design with Renewable Energy | [[Water and Environmental Chemistry]], [[Steam Generators (Boilers)]] | planned |
| Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional) | Power Plant Design with Renewable Energy | [[Combined Cycle Power Plants]] | optional |
| [[Steam Prime Movers (Nozzles, Turbines and Engines)]] | Power Plant Design with Renewable Energy | [[Steam Generators (Boilers)]], [[Introductory Compressible Flow]] | yes |
| [[Nuclear energy & advanced reactors]] | Renewable Energy and Energy Management | [[Non-conventional and Nuclear Power Plants]] | yes |

## Level 18

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Condensers, Cooling Towers and Feedwater Pumps]] | Power Plant Design with Renewable Energy | [[Steam Prime Movers (Nozzles, Turbines and Engines)]], [[Psychrometrics and Air Conditioning Processes]], [[Pumps]] | yes |
| Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional) | Power Plant Design with Renewable Energy | [[Steam Generators (Boilers)]], [[Steam Prime Movers (Nozzles, Turbines and Engines)]] | optional |

## Level 19

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Geothermal Power Plants]] | Power Plant Design with Renewable Energy | [[Introduction to Power Plants]], [[Properties of Pure Compressible Substances]], [[Vapor and Combined Power Cycles]], [[Steam Prime Movers (Nozzles, Turbines and Engines)]], [[Condensers, Cooling Towers and Feedwater Pumps]] | yes |

## Level 20

| Topic | Course | Needs | Pack |
|---|---|---|---|
| [[Micro-hydro, geothermal, biomass & ocean energy]] | Renewable Energy and Energy Management | [[Hydroelectric Power Plants]], [[Geothermal Power Plants]], [[Combustion and Flue Gas Analysis]] | yes |

