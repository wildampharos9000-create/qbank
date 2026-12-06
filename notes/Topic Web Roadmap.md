---
type: index
generated: topic_web
---

# Topic Web Roadmap

Every topic placed after the topics it needs. Built by `QBank App\tools\topic_web.py` from the `needs:` list in each reading pack and from `QBANK\TOPIC WEB.md` (topics with no pack yet). Do not edit by hand: change a pack's `needs:` and run the program again.

Level 0 needs nothing in the vault. A topic's level is one more than the highest level among the topics it needs, so anything on one level can be read once the levels above it are done. Board groups (MESL, PIPE, MDSP) are shown only for grouping.

Placed: 39 topics (30 with a pack, 9 planned). Packs not placed yet (no `needs:`): 122.

## Next to write

Planned topics whose needs all have packs:

- **ODE Fundamentals and Qualitative Analysis** (Differential Equations)

## Level 0

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Limits and Continuity]] | Calculus 1 | MESL | nothing | yes |
| [[Introduction, Systems, and Basic Concepts]] | Thermodynamics 1 | PIPE | nothing | yes |

## Level 1

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Differentiation Fundamentals and Techniques]] | Calculus 1 | MESL | [[Limits and Continuity]] | yes |
| [[Fluid Properties and Fundamentals]] | Fluid Mechanics | PIPE | [[Introduction, Systems, and Basic Concepts]] | yes |
| [[Temperature and the Zeroth Law]] | Thermodynamics 1 | PIPE | [[Introduction, Systems, and Basic Concepts]] | yes |

## Level 2

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Curve Sketching, Rates and Optimization]] | Calculus 1 | MESL | [[Differentiation Fundamentals and Techniques]] | yes |
| [[Differential Geometry of Plane Curves and Foundational Theorems]] | Calculus 1 | MESL | [[Differentiation Fundamentals and Techniques]] | yes |
| [[Differentials, Newton-Raphson and Indeterminate Forms]] | Calculus 1 | MESL | [[Differentiation Fundamentals and Techniques]] | yes |
| [[Partial Differentiation]] | Calculus 1 | MESL | [[Differentiation Fundamentals and Techniques]] | yes |
| [[Dimensional Analysis and Similitude]] | Fluid Mechanics | PIPE | [[Fluid Properties and Fundamentals]] | yes |
| [[Properties of Pure Compressible Substances]] | Thermodynamics 1 | PIPE | [[Temperature and the Zeroth Law]] | yes |

## Level 3

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Foundations of Integration]] | Calculus 2 | MESL | [[Differentiation Fundamentals and Techniques]], [[Differentials, Newton-Raphson and Indeterminate Forms]] | yes |
| [[Equations of State; Ideal and Real Gases]] | Thermodynamics 1 | PIPE | [[Properties of Pure Compressible Substances]] | yes |

## Level 4

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Parametric and Polar Calculus]] | Calculus 2 | MESL | [[Differentiation Fundamentals and Techniques]], [[Foundations of Integration]] | yes |
| [[Sequences and Infinite Series]] | Calculus 2 | MESL | [[Limits and Continuity]], [[Differentials, Newton-Raphson and Indeterminate Forms]], [[Foundations of Integration]] | yes |
| [[Techniques of Integration]] | Calculus 2 | MESL | [[Foundations of Integration]] | yes |
| ODE Fundamentals and Qualitative Analysis | Differential Equations | MESL | [[Differentiation Fundamentals and Techniques]], [[Foundations of Integration]] | planned |
| [[Fluid Statics]] | Fluid Mechanics | PIPE | [[Fluid Properties and Fundamentals]], [[Foundations of Integration]] | yes |
| [[Energy, Work, Heat, and the First Law for Closed Systems]] | Thermodynamics 1 | PIPE | [[Properties of Pure Compressible Substances]], [[Equations of State; Ideal and Real Gases]], [[Foundations of Integration]] | yes |

## Level 5

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Applications of Integration]] | Calculus 2 | MESL | [[Foundations of Integration]], [[Techniques of Integration]] | yes |
| First-Order ODEs | Differential Equations | MESL | ODE Fundamentals and Qualitative Analysis, [[Techniques of Integration]], [[Partial Differentiation]] | planned |
| Numerical Methods for ODEs | Differential Equations | MESL | ODE Fundamentals and Qualitative Analysis, [[Differentials, Newton-Raphson and Indeterminate Forms]] | planned |
| [[First Law for Open Systems (Control Volumes)]] | Thermodynamics 1 | PIPE | [[Energy, Work, Heat, and the First Law for Closed Systems]] | yes |

## Level 6

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Multiple Integrals]] | Calculus 2 | MESL | [[Partial Differentiation]], [[Applications of Integration]] | yes |
| Applications of First-Order ODEs | Differential Equations | MESL | First-Order ODEs | planned |
| Higher-Order Linear ODEs | Differential Equations | MESL | First-Order ODEs | planned |
| [[Fluid Kinematics, Bernoulli, Energy and Momentum]] | Fluid Mechanics | PIPE | [[Fluid Statics]], [[First Law for Open Systems (Control Volumes)]], [[Partial Differentiation]] | yes |
| [[The Second Law of Thermodynamics]] | Thermodynamics 1 | PIPE | [[First Law for Open Systems (Control Volumes)]] | yes |

## Level 7

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| Applications of Higher-Order ODEs | Differential Equations | MESL | Higher-Order Linear ODEs | planned |
| Laplace Transforms | Differential Equations | MESL | [[Techniques of Integration]], Higher-Order Linear ODEs | planned |
| Series Solutions and Special Functions | Differential Equations | MESL | [[Sequences and Infinite Series]], Higher-Order Linear ODEs | planned |
| Systems of ODEs | Differential Equations | MESL | Higher-Order Linear ODEs | planned |
| [[External Flow, Boundary Layers, Drag and Lift]] | Fluid Mechanics | PIPE | [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Dimensional Analysis and Similitude]] | yes |
| [[Pipe Flow, Losses and Networks]] | Fluid Mechanics | PIPE | [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Dimensional Analysis and Similitude]] | yes |
| [[Entropy]] | Thermodynamics 1 | PIPE | [[The Second Law of Thermodynamics]], [[Foundations of Integration]] | yes |

## Level 8

| Topic | Course | Group | Needs | Pack |
|---|---|---|---|---|
| [[Fluid Statics, Flow and Pipe Losses]] | Fluid Mechanics | PIPE | [[Fluid Statics]], [[Pipe Flow, Losses and Networks]] | yes |
| [[Open Channel Flow and Flow Measurement]] | Fluid Mechanics | PIPE | [[Fluid Kinematics, Bernoulli, Energy and Momentum]], [[Pipe Flow, Losses and Networks]] | yes |
| [[Conduction, Convection, Radiation and Heat Exchangers]] | Heat Transfer | PIPE | [[First Law for Open Systems (Control Volumes)]], [[Pipe Flow, Losses and Networks]], [[External Flow, Boundary Layers, Drag and Lift]], First-Order ODEs | yes |
| [[Thermodynamic Properties and Processes of Gases and Vapors]] | Thermodynamics 1 | PIPE | [[Equations of State; Ideal and Real Gases]], [[Energy, Work, Heat, and the First Law for Closed Systems]], [[Entropy]] | yes |

## Not placed yet

Packs with no `needs:` list yet, by course:

- **Air-conditioning and Ventilation Systems**: [[P4B.1 Psychrometrics and Air Conditioning Processes]]
- **Chemistry for Engineers**: [[M1C.1 Matter, Atomic Structure, Periodicity, and Chemical Bonding]], [[M1C.2 Chemical Equations, Stoichiometry, Gases, and Solutions]], [[M1C.3 Energy, Thermochemistry, and Chemical Thermodynamics]], [[M1C.4 Chemical Kinetics, Equilibrium, and Acid-Base Chemistry]], [[M1C.5 Electrochemistry and Corrosion]], [[M1C.6 Nuclear Chemistry and Radiochemistry]], [[M1C.7 Hydrocarbons, Engineering Materials, and Fuels]], [[M1C.8 Water and Environmental Chemistry]]
- **Combustion Engineering**: [[P3B.1 Fuels and Their Properties]], [[P3B.2 Combustion and Flue Gas Analysis]]
- **Engineering Economics**: [[M5B.1 Time Value of Money, Interest and Cash Flow Equivalence]], [[M5B.2 Evaluating Engineering Alternatives]], [[M5B.3 Depreciation, Depletion and Taxes]], [[M5B.4 Replacement, Breakeven and Risk]], [[M5B.5 Financial Accounting and Capital Financing]]
- **Engineering Management**: [[M6.1 Foundations of Engineering Management]], [[M6.2 Decision Making and Planning]], [[M6.3 Organizing, Staffing and Leading]], [[M6.4 Controlling and Project Management]], [[M6.5 Managing Engineering Operations and Innovation]]
- **Fluid Machineries**: [[P3C.1 Pumps]], [[P3C.2 Fans and Blowers]], [[P3C.3 Turbomachinery Fundamentals]], [[P3C.4 Positive Displacement Pumps]], [[P3C.5 Hydraulic Turbines]], [[P3C.6 Compressors]]
- **General Mathematics**: [[M1A.1 Algebra and Equations]], [[M1A.2 Sequences, Series, and Progressions]], [[M1A.3 Plane and Spherical Trigonometry]], [[M1A.4 Plane and Solid Geometry (Mensuration)]], [[M1A.5 Analytic Geometry]]
- **Industrial Plant Engineering**: [[P5B.1 Piping Systems]], [[P5B.2 Air Compressors]]
- **Machine Design 1**: [[D5A.1 Introduction to Machine Design]], [[D5A.2 Tolerances and Manufacturing Allowances]], [[D5A.3 Shaft Design]], [[D5A.4 Keys and Couplings]], [[D5A.5 Screws and Fasteners]], [[D5A.6 Power Screws]], [[D5A.7 Mechanical Springs]], [[D5A.8 Variable Stresses and Fatigue]], [[D5A.9 Cotter and Knuckle Joints]]
- **Machine Design 2**: [[D6.1 Pressure Vessels]], [[D6.2 Riveted Joints]], [[D6.3 Welded Joints]], [[D6.4 Levers]], [[D6.5 Flat Belt Drives and Pulleys]], [[D6.6 V-belt, Rope and Chain Drives]], [[D6.7 Flywheels]], [[D6.8 Clutches]], [[D6.9 Brakes]], [[D6.10 Sliding Contact Bearings]], [[D6.11 Rolling Contact Bearings]], [[D6.12 Spur Gears]], [[D6.13 Helical, Bevel and Worm Gears]], [[D6.14 Internal Combustion Engine Parts]]
- **Machine Elements**: [[D4A.1 Mechanisms, Linkages and Mobility]], [[D4A.2 Position, Velocity and Acceleration Analysis]], [[D4A.3 Cams and Followers]], [[D4A.4 Gears and Gear Trains]], [[D4A.5 Force Analysis, Balancing and Flywheels]]
- **Manufacturing and Industrial Processes**: [[D4B.1 Production Systems and Process Selection]], [[D4B.2 Metal Casting Processes]], [[D4B.3 Bulk Deformation and Metal Forming]], [[D4B.4 Sheet Metal Forming Processes]], [[D4B.5 Powder Metallurgy, Polymer, and Composite Processing]], [[D4B.6 Advanced Joining and Welding Processes]], [[D4B.7 Non-Traditional Machining and Additive Manufacturing]], [[D4B.8 Surface Engineering, Automation, and Quality Systems]]
- **Materials Science and Engineering**: [[D3D.1 Atomic Structure, Bonding and Crystallography]], [[D3D.2 Imperfections and Diffusion in Solids]], [[D3D.3 Mechanical Properties, Dislocations and Strengthening]], [[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]], [[D3D.5 Engineering Materials and Corrosion]]
- **Mechanics of Deformable Bodies**: [[D3B.1 Columns and Struts]], [[D3B.2 Stress, Strain and Mechanical Properties]], [[D3B.3 Axial Loading]], [[D3B.4 Torsion]], [[D3B.5 Bending]], [[D3B.6 Transverse Shear]], [[D3B.7 Combined Loadings and Thin-Walled Pressure Vessels]], [[D3B.8 Stress and Strain Transformation]], [[D3B.9 Deflection of Beams]]
- **Physics for Engineers**: [[M2B.1 Units, Dimensions, Conversions, and Measurement]], [[M2B.2 Vectors and Kinematics]], [[M2B.3 Newton's Laws of Motion and Particle Dynamics]], [[M2B.4 Work, Energy, Power, and Linear Momentum]], [[M2B.5 Rotational Motion, Static Equilibrium, Elasticity, and Gravitation]], [[M2B.6 Fluid Mechanics (Physics Level)]], [[M2B.7 Oscillations, Mechanical Waves, and Sound]], [[M2B.8 Heat, Kinetic Theory, and Thermodynamics (Physics Level)]]
- **Power Plant Design with Renewable Energy**: [[P4C.1 Introduction to Power Plants]], [[P4C.2 Steam Power Plant Layout, Circuits and Components]], [[P4C.3 Steam Generators (Boilers)]], [[P4C.4 Steam Prime Movers (Nozzles, Turbines and Engines)]], [[P4C.5 Condensers, Cooling Towers and Feedwater Pumps]], [[P4C.6 Draft Systems and Chimneys]], [[P4C.7 Variable Load Problems]], [[P4C.8 Diesel Power Plants]], [[P4C.9 Gas Turbine Power Plants]], [[P4C.10 Hydroelectric Power Plants]], [[P4C.11 Geothermal Power Plants]], [[P4C.12 Combined Cycle Power Plants]], [[P4C.13 Non-conventional and Nuclear Power Plants]], [[P4C.14 Power Plant Economics]], [[P4C.15 Machine Foundations]]
- **Refrigeration Systems**: [[P3D.1 Vapor Compression Refrigeration]], [[P3D.2 Multi-Stage, Cascade, and Absorption Refrigeration]]
- **Statics of Rigid Bodies**: [[M3B.1 Force Vectors and Particle Equilibrium]], [[M3B.2 Force System Resultants]], [[M3B.3 Equilibrium of Rigid Bodies]], [[M3B.4 Structural Analysis (Trusses, Frames, and Machines)]], [[M3B.5 Internal Forces, Beams, and Cables]], [[M3B.6 Dry Friction and Applications]], [[M3B.7 Centroids, Center of Gravity, and Moments of Inertia]], [[M3B.8 Principle of Virtual Work and Stability]]
- **Thermodynamics 2**: [[P2A.2 Gas Power Cycles]], [[P2A.3 Vapor and Combined Power Cycles]], [[P2A.4 Refrigeration and Heat Pump Cycles]], [[P2A.6 Introductory Compressible Flow]], [[P2A.7 Thermodynamic Property Relations]]

