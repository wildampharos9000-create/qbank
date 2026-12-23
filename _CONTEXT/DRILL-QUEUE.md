# DRILL-QUEUE.md: Interactive Lesson Drill Build Queue

Inventory of all **375 reading packs** in `My Drive/ME REVIEW/READINGS/` against **68 active `.drill.json` files** in `QBank App/study/` (**64 pack-matched DONE**, **235 REQUIRED pending**, **76 OPTIONAL pending**).

Note: some courses (like Power Plant Engineering) also hold extra ALCO/formula-set drill files beyond 1:1 pack matches, so active `.drill.json` count exceeds matched packs.

Ordered with **REQUIRED packs first (highest Topic Web level down to Level 0)**, followed by **OPTIONAL packs (highest level down to Level 0)**.

## Scheduling & Quota Rules (`_CONTEXT/gemini-quota-model.json`)
- **Reset window:** 5 hours (`wave_spacing_minutes: 315`, i.e., 5h 15m between waves).
- **Wave size:** up to **10 tasks per fresh 5-hour session reset** (stay under **80%** of 5h quota; check `https://gemini.google.com/usage` before and after every wave).
- **Output pool:** `My Drive/ME REVIEW/GEMINI-OUT/drills/<course-slug>/<drill-id>.drill.json` (+ `handoff.md`).
- **Skill:** `drill-builder` (`_CONTEXT/gemini-setup/skills/zips/drill-builder.zip`).

## Summary by Course

| Max Level | Group | Course | Total Packs | Matched Done | Pending Required | Pending Optional |
|---:|---|---|---:|---:|---:|---:|
| L20 | PIPE | Renewable Energy and Energy Management | 9 | 0 | 7 | 2 |
| L19 | PIPE | Power Plant Engineering | 20 | 19 | 1 | 0 |
| L17 | PIPE | Industrial Plant Engineering | 12 | 12 | 0 | 0 |
| L17 | MDSP | Machine Design 2 | 19 | 19 | 0 | 0 |
| L16 | MDSP | Machine Design 1 | 13 | 13 | 0 | 0 |
| L13 | MDSP | Manufacturing and Industrial Processes | 11 | 0 | 9 | 2 |
| L13 | MDSP | Mechanics of Deformable Bodies | 12 | 0 | 10 | 2 |
| L12 | PIPE | Air Conditioning and Ventilation | 7 | 0 | 5 | 2 |
| L12 | MDSP | Vibration Engineering | 6 | 0 | 4 | 2 |
| L11 | PIPE | Instrumentation and Control | 6 | 0 | 4 | 2 |
| L11 | MDSP | Machine Shop Theory | 9 | 0 | 7 | 2 |
| L11 | MDSP | Materials Science and Engineering | 9 | 0 | 7 | 2 |
| L11 | PIPE | Refrigeration Systems | 9 | 0 | 7 | 2 |
| L10 | PIPE | Fluid Machineries | 9 | 0 | 7 | 2 |
| L10 | PIPE | Heat Transfer | 8 | 0 | 6 | 2 |
| L10 | MDSP | Mechatronics Engineering | 8 | 0 | 6 | 2 |
| L9 | MESL | Dynamics of Rigid Bodies | 8 | 0 | 6 | 2 |
| L9 | MDSP | Machine Elements | 8 | 0 | 6 | 2 |
| L9 | PIPE | Thermodynamics 1 | 12 | 0 | 10 | 2 |
| L9 | PIPE | Thermodynamics 2 | 9 | 0 | 7 | 2 |
| L8 | MESL | Advanced Mathematics for ME | 7 | 0 | 5 | 2 |
| L8 | PIPE | Combustion Engineering | 6 | 0 | 4 | 2 |
| L8 | MDSP | Computer-Aided Drafting | 6 | 0 | 4 | 2 |
| L8 | MESL | DC and AC Machinery | 6 | 0 | 4 | 2 |
| L8 | MESL | Differential Equations | 12 | 0 | 10 | 2 |
| L8 | PIPE | Fluid Mechanics | 11 | 0 | 9 | 2 |
| L7 | MESL | Engineering Management | 9 | 0 | 7 | 2 |
| L7 | MESL | Statics of Rigid Bodies | 11 | 0 | 9 | 2 |
| L6 | MESL | Basic Occupational Safety and Health | 5 | 0 | 3 | 2 |
| L6 | MESL | Calculus 2 | 9 | 0 | 7 | 2 |
| L6 | MDSP | Engineering Drawing | 6 | 0 | 4 | 2 |
| L6 | MESL | Engineering Economics | 8 | 0 | 6 | 2 |
| L6 | MESL | Physics for Engineers | 13 | 0 | 11 | 2 |
| L6 | MDSP | Workshop Theory and Practice | 5 | 0 | 3 | 2 |
| L5 | MESL | Basic Electrical Engineering | 5 | 0 | 3 | 2 |
| L5 | MESL | Basic Electronics | 5 | 0 | 3 | 2 |
| L5 | MESL | Chemistry for Engineers | 11 | 0 | 9 | 2 |
| L5 | MESL | Computer Fundamentals and Programming | 5 | 1 | 2 | 2 |
| L5 | MESL | Engineering Data Analysis | 6 | 0 | 4 | 2 |
| L3 | MESL | Calculus 1 | 9 | 0 | 7 | 2 |
| L3 | MESL | General Mathematics | 10 | 0 | 8 | 2 |
| L3 | MESL | ME Laws, Ethics, Codes and Standards | 6 | 0 | 4 | 2 |

## Full Queue (Required First, Then Optional)

| # | Priority | Level | Group | Course | Reading Pack | Drill ID | Course Slug | Status |
|---:|---|---:|---|---|---|---|---|---|
| 1 | REQUIRED | L20 | PIPE | Renewable Energy and Energy Management | Micro-hydro, geothermal, biomass & ocean energy | `re-micro-hydro-geothermal-biomass-and` | `renewable-energy-and-energy-management` | PENDING |
| 2 | REQUIRED | L19 | PIPE | Power Plant Engineering | Geothermal Power Plants | `geothermal` | `power-plant-engineering` | DONE |
| 3 | REQUIRED | L18 | PIPE | Power Plant Engineering | Condensers, Cooling Towers and Feedwater Pumps | `ppe-condensers-cooling-towers-bfp` | `power-plant-engineering` | DONE |
| 4 | REQUIRED | L17 | PIPE | Industrial Plant Engineering | Major Process Industries and Industrial Plants | `ipe-process-industries` | `industrial-plant-engineering` | DONE |
| 5 | REQUIRED | L17 | PIPE | Power Plant Engineering | Boiler Water Treatment, Deaeration, Blowdown, and Steam Purity Control | `ppe-boiler-water-treatment` | `power-plant-engineering` | DONE |
| 6 | REQUIRED | L17 | PIPE | Power Plant Engineering | Nuclear energy & advanced reactors | `ppe-nuclear-energy-and-advanced-reactors` | `power-plant-engineering` | PENDING |
| 7 | REQUIRED | L17 | PIPE | Power Plant Engineering | Steam Prime Movers (Nozzles, Turbines and Engines) | `ppe-steam-prime-movers-alco` | `power-plant-engineering` | DONE |
| 8 | REQUIRED | L16 | PIPE | Industrial Plant Engineering | Compressed Air and Industrial Gas Systems | `ipe-plant-air` | `industrial-plant-engineering` | DONE |
| 9 | REQUIRED | L16 | PIPE | Industrial Plant Engineering | Industrial Energy Management and Maintenance Engineering | `ipe-energy-maintenance` | `industrial-plant-engineering` | DONE |
| 10 | REQUIRED | L16 | PIPE | Industrial Plant Engineering | Unit Operations and Industrial Process Equipment | `ipe-unit-operations` | `industrial-plant-engineering` | DONE |
| 11 | REQUIRED | L16 | MDSP | Machine Design 2 | Brakes | `md2-brakes` | `machine-design-2` | DONE |
| 12 | REQUIRED | L16 | MDSP | Machine Design 2 | Helical, Bevel and Worm Gears | `md2-helical-bevel-worm` | `machine-design-2` | DONE |
| 13 | REQUIRED | L16 | MDSP | Machine Design 2 | Internal Combustion Engine Parts | `md2-ic-engine-parts` | `machine-design-2` | DONE |
| 14 | REQUIRED | L16 | MDSP | Machine Design 2 | Levers | `md2-levers` | `machine-design-2` | DONE |
| 15 | REQUIRED | L16 | MDSP | Machine Design 2 | V-belt, Rope and Chain Drives | `md2-vbelt-rope-chain` | `machine-design-2` | DONE |
| 16 | REQUIRED | L16 | MDSP | Machine Design 2 | Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives | `md2-wire-ropes-chains` | `machine-design-2` | DONE |
| 17 | REQUIRED | L16 | PIPE | Power Plant Engineering | Combined Cycle Power Plants | `combined-cycle` | `power-plant-engineering` | DONE |
| 18 | REQUIRED | L16 | PIPE | Power Plant Engineering | Non-conventional and Nuclear Power Plants | `ppe-nonconventional-nuclear` | `power-plant-engineering` | DONE |
| 19 | REQUIRED | L16 | PIPE | Power Plant Engineering | Steam Generators (Boilers) | `ppe-boilers-alco` | `power-plant-engineering` | DONE |
| 20 | REQUIRED | L15 | PIPE | Industrial Plant Engineering | Air Compressors | `ipe-air-compressors-alco` | `industrial-plant-engineering` | DONE |
| 21 | REQUIRED | L15 | PIPE | Industrial Plant Engineering | Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return | `ipe-steam-distribution` | `industrial-plant-engineering` | DONE |
| 22 | REQUIRED | L15 | PIPE | Industrial Plant Engineering | Industrial Water Supply, Fire Protection, and Wastewater | `ipe-water-fire` | `industrial-plant-engineering` | DONE |
| 23 | REQUIRED | L15 | MDSP | Machine Design 1 | Keys and Couplings | `md1-keys` | `machine-design-1` | DONE |
| 24 | REQUIRED | L15 | MDSP | Machine Design 2 | Clutches | `md2-clutches` | `machine-design-2` | DONE |
| 25 | REQUIRED | L15 | MDSP | Machine Design 2 | Flat Belt Drives and Pulleys | `md2-flat-belts` | `machine-design-2` | DONE |
| 26 | REQUIRED | L15 | MDSP | Machine Design 2 | Rolling Contact Bearings | `md2-rolling-bearings` | `machine-design-2` | DONE |
| 27 | REQUIRED | L15 | MDSP | Machine Design 2 | Sliding Contact Bearings | `md2-sliding-bearings` | `machine-design-2` | DONE |
| 28 | REQUIRED | L15 | MDSP | Machine Design 2 | Spur Gears | `md2-spur-gears` | `machine-design-2` | DONE |
| 29 | REQUIRED | L15 | PIPE | Power Plant Engineering | Steam Power Plant Layout, Circuits and Components | `ppe-steam-cycles-alco` | `power-plant-engineering` | DONE |
| 30 | REQUIRED | L14 | PIPE | Industrial Plant Engineering | Piping Systems | `ipe-piping-systems` | `industrial-plant-engineering` | DONE |
| 31 | REQUIRED | L14 | MDSP | Machine Design 1 | Cotter and Knuckle Joints | `md1-cotter-knuckle` | `machine-design-1` | DONE |
| 32 | REQUIRED | L14 | MDSP | Machine Design 1 | Mechanical Springs | `md1-springs` | `machine-design-1` | DONE |
| 33 | REQUIRED | L14 | MDSP | Machine Design 1 | Power Screws | `md1-power-screws` | `machine-design-1` | DONE |
| 34 | REQUIRED | L14 | MDSP | Machine Design 1 | Shaft Design | `md1-shafts` | `machine-design-1` | DONE |
| 35 | REQUIRED | L14 | MDSP | Machine Design 2 | Riveted Joints | `md2-riveted-joints` | `machine-design-2` | DONE |
| 36 | REQUIRED | L13 | MDSP | Machine Design 1 | Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design | `md1-combined-stress` | `machine-design-1` | DONE |
| 37 | REQUIRED | L13 | MDSP | Machine Design 1 | Screws and Fasteners | `md1-fasteners` | `machine-design-1` | DONE |
| 38 | REQUIRED | L13 | MDSP | Machine Design 1 | Variable Stresses and Fatigue | `md1-fatigue` | `machine-design-1` | DONE |
| 39 | REQUIRED | L13 | MDSP | Machine Design 2 | Flywheels | `md2-flywheels` | `machine-design-2` | DONE |
| 40 | REQUIRED | L13 | MDSP | Machine Design 2 | Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes | `md2-lubricants-regimes` | `machine-design-2` | DONE |
| 41 | REQUIRED | L13 | MDSP | Machine Design 2 | Pressure Vessels | `md2-pressure-vessels` | `machine-design-2` | DONE |
| 42 | REQUIRED | L12 | PIPE | Industrial Plant Engineering | Material Handling Systems | `ipe-material-handling` | `industrial-plant-engineering` | DONE |
| 43 | REQUIRED | L12 | PIPE | Industrial Plant Engineering | Plant Site Selection, Layout, and Building Utilities | `ipe-plant-layout` | `industrial-plant-engineering` | DONE |
| 44 | REQUIRED | L12 | MDSP | Machine Design 1 | Introduction to Machine Design | `md1-intro` | `machine-design-1` | DONE |
| 45 | REQUIRED | L12 | MDSP | Machine Design 1 | Tolerances and Manufacturing Allowances | `md1-tolerances` | `machine-design-1` | DONE |
| 46 | REQUIRED | L12 | MDSP | Manufacturing and Industrial Processes | Non-Traditional Machining and Additive Manufacturing | `mfg-non-traditional-machining-and` | `manufacturing-and-industrial-processes` | PENDING |
| 47 | REQUIRED | L12 | MDSP | Manufacturing and Industrial Processes | Surface Engineering, Automation, and Quality Systems | `mfg-surface-engineering-automation-and` | `manufacturing-and-industrial-processes` | PENDING |
| 48 | REQUIRED | L12 | MDSP | Mechanics of Deformable Bodies | Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories | `def-strain-energy-castigliano-s-theorem` | `mechanics-of-deformable-bodies` | PENDING |
| 49 | REQUIRED | L12 | PIPE | Renewable Energy and Energy Management | Energy management & auditing | `re-energy-management-and-auditing` | `renewable-energy-and-energy-management` | PENDING |
| 50 | REQUIRED | L11 | PIPE | Air Conditioning and Ventilation | Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation | `acv-air-distribution-ductwork-design` | `air-conditioning-and-ventilation` | PENDING |
| 51 | REQUIRED | L11 | PIPE | Air Conditioning and Ventilation | HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics | `acv-hvac-system-configurations-unitary` | `air-conditioning-and-ventilation` | PENDING |
| 52 | REQUIRED | L11 | MDSP | Machine Design 2 | Welded Joints | `md2-welded-joints` | `machine-design-2` | DONE |
| 53 | REQUIRED | L11 | MDSP | Manufacturing and Industrial Processes | Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control | `mfg-non-destructive-testing-ndt-weld` | `manufacturing-and-industrial-processes` | PENDING |
| 54 | REQUIRED | L11 | MDSP | Manufacturing and Industrial Processes | Powder Metallurgy, Polymer, and Composite Processing | `mfg-powder-metallurgy-polymer-and` | `manufacturing-and-industrial-processes` | PENDING |
| 55 | REQUIRED | L11 | MDSP | Manufacturing and Industrial Processes | Production Systems and Process Selection | `mfg-production-systems-and-process` | `manufacturing-and-industrial-processes` | PENDING |
| 56 | REQUIRED | L11 | MDSP | Mechanics of Deformable Bodies | Stress and Strain Transformation | `def-stress-and-strain-transformation` | `mechanics-of-deformable-bodies` | PENDING |
| 57 | REQUIRED | L11 | PIPE | Power Plant Engineering | Power Plant Economics | `ppe-power-plant-economics` | `power-plant-engineering` | DONE |
| 58 | REQUIRED | L11 | PIPE | Refrigeration Systems | Expansion Devices, Refrigerant Controls, Valves, and System Servicing | `ref-expansion-devices-refrigerant` | `refrigeration-systems` | PENDING |
| 59 | REQUIRED | L11 | PIPE | Renewable Energy and Energy Management | Solar energy engineering | `re-solar-energy-engineering` | `renewable-energy-and-energy-management` | PENDING |
| 60 | REQUIRED | L11 | PIPE | Renewable Energy and Energy Management | Wind energy engineering | `re-wind-energy-engineering` | `renewable-energy-and-energy-management` | PENDING |
| 61 | REQUIRED | L11 | MDSP | Vibration Engineering | Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics | `vib-multi-dof-modal-analysis-tuned` | `vibration-engineering` | PENDING |
| 62 | REQUIRED | L10 | PIPE | Air Conditioning and Ventilation | Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation | `acv-thermal-comfort-indoor-air-quality` | `air-conditioning-and-ventilation` | PENDING |
| 63 | REQUIRED | L10 | PIPE | Instrumentation and Control | Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control | `ctrl-frequency-domain-analysis-bode` | `instrumentation-and-control` | PENDING |
| 64 | REQUIRED | L10 | MDSP | Machine Shop Theory | Drilling, Boring, Reaming, Shaping, Planing, and Broaching | `mshop-drilling-boring-reaming-shaping` | `machine-shop-theory` | PENDING |
| 65 | REQUIRED | L10 | MDSP | Machine Shop Theory | Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting | `mshop-lathe-construction-turning` | `machine-shop-theory` | PENDING |
| 66 | REQUIRED | L10 | MDSP | Machine Shop Theory | Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals | `mshop-milling-operations-dividing-head` | `machine-shop-theory` | PENDING |
| 67 | REQUIRED | L10 | MDSP | Manufacturing and Industrial Processes | Advanced Joining and Welding Processes | `mfg-advanced-joining-and-welding` | `manufacturing-and-industrial-processes` | PENDING |
| 68 | REQUIRED | L10 | MDSP | Manufacturing and Industrial Processes | Metal Casting Processes | `mfg-metal-casting-processes` | `manufacturing-and-industrial-processes` | PENDING |
| 69 | REQUIRED | L10 | MDSP | Manufacturing and Industrial Processes | Sheet Metal Forming Processes | `mfg-sheet-metal-forming-processes` | `manufacturing-and-industrial-processes` | PENDING |
| 70 | REQUIRED | L10 | MDSP | Materials Science and Engineering | Engineering Materials and Corrosion | `mat-engineering-materials-and-corrosion` | `materials-science-and-engineering` | PENDING |
| 71 | REQUIRED | L10 | MDSP | Materials Science and Engineering | Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels | `mat-ferrous-and-non-ferrous-alloys-aisi` | `materials-science-and-engineering` | PENDING |
| 72 | REQUIRED | L10 | MDSP | Mechanics of Deformable Bodies | Columns and Struts | `def-columns-and-struts` | `mechanics-of-deformable-bodies` | PENDING |
| 73 | REQUIRED | L10 | MDSP | Mechanics of Deformable Bodies | Combined Loadings and Thin-Walled Pressure Vessels | `def-combined-loadings-and-thin-walled` | `mechanics-of-deformable-bodies` | PENDING |
| 74 | REQUIRED | L10 | PIPE | Power Plant Engineering | Hydroelectric Power Plants | `ppe-hydroelectric` | `power-plant-engineering` | DONE |
| 75 | REQUIRED | L10 | PIPE | Power Plant Engineering | Machine Foundations | `ppe-foundations-alco` | `power-plant-engineering` | DONE |
| 76 | REQUIRED | L10 | PIPE | Power Plant Engineering | Variable Load Problems | `ppe-variable-load-alco` | `power-plant-engineering` | DONE |
| 77 | REQUIRED | L10 | PIPE | Refrigeration Systems | Cold Storage, Ice Plants, and Refrigeration Load Estimation | `ref-cold-storage-ice-plants-and` | `refrigeration-systems` | PENDING |
| 78 | REQUIRED | L10 | PIPE | Refrigeration Systems | Multi-Stage, Cascade, and Absorption Refrigeration | `ref-multi-stage-cascade-and-absorption` | `refrigeration-systems` | PENDING |
| 79 | REQUIRED | L10 | PIPE | Refrigeration Systems | Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols | `ref-refrigerants-ashrae-numbering` | `refrigeration-systems` | PENDING |
| 80 | REQUIRED | L10 | PIPE | Refrigeration Systems | Refrigeration Compressors, Condensers, and Evaporators | `ref-refrigeration-compressors` | `refrigeration-systems` | PENDING |
| 81 | REQUIRED | L10 | PIPE | Renewable Energy and Energy Management | Energy resources & Philippine framework | `re-energy-resources-and-philippine` | `renewable-energy-and-energy-management` | PENDING |
| 82 | REQUIRED | L10 | PIPE | Renewable Energy and Energy Management | Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines | `re-facility-utility-billing-power` | `renewable-energy-and-energy-management` | PENDING |
| 83 | REQUIRED | L10 | MDSP | Vibration Engineering | Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed | `vib-forced-sdof-vibration` | `vibration-engineering` | PENDING |
| 84 | REQUIRED | L10 | MDSP | Vibration Engineering | SDOF, MDOF, continuous & diagnostics | `vib-sdof-mdof-continuous-and-diagnostics` | `vibration-engineering` | PENDING |
| 85 | REQUIRED | L9 | PIPE | Air Conditioning and Ventilation | Moist Air Thermodynamics and Reading the Psychrometric Chart | `acv-moist-air-thermodynamics-and` | `air-conditioning-and-ventilation` | PENDING |
| 86 | REQUIRED | L9 | PIPE | Air Conditioning and Ventilation | Psychrometrics and Air Conditioning Processes | `acv-psychrometrics-and-air-conditioning` | `air-conditioning-and-ventilation` | PENDING |
| 87 | REQUIRED | L9 | PIPE | Fluid Machineries | Hydraulic Turbines | `fmach-hydraulic-turbines` | `fluid-machineries` | PENDING |
| 88 | REQUIRED | L9 | PIPE | Fluid Machineries | Positive Displacement Pumps | `fmach-positive-displacement-pumps` | `fluid-machineries` | PENDING |
| 89 | REQUIRED | L9 | PIPE | Fluid Machineries | Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation | `fmach-pump-cavitation-npsh-system-head` | `fluid-machineries` | PENDING |
| 90 | REQUIRED | L9 | PIPE | Heat Transfer | Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) | `ht-boiling-condensation-and-heat` | `heat-transfer` | PENDING |
| 91 | REQUIRED | L9 | PIPE | Instrumentation and Control | Modeling, stability & PID controllers | `ctrl-modeling-stability-and-pid` | `instrumentation-and-control` | PENDING |
| 92 | REQUIRED | L9 | MDSP | Machine Elements | Force Analysis, Balancing and Flywheels | `melem-force-analysis-balancing-and` | `machine-elements` | PENDING |
| 93 | REQUIRED | L9 | MDSP | Machine Shop Theory | Machine tools & operations | `mshop-machine-tools-and-operations` | `machine-shop-theory` | PENDING |
| 94 | REQUIRED | L9 | MDSP | Machine Shop Theory | Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids | `mshop-metal-cutting-mechanics-tool` | `machine-shop-theory` | PENDING |
| 95 | REQUIRED | L9 | MDSP | Manufacturing and Industrial Processes | Bulk Deformation and Metal Forming | `mfg-bulk-deformation-and-metal-forming` | `manufacturing-and-industrial-processes` | PENDING |
| 96 | REQUIRED | L9 | MDSP | Materials Science and Engineering | Phase Diagrams, Phase Transformations and Heat Treatment | `mat-phase-diagrams-phase` | `materials-science-and-engineering` | PENDING |
| 97 | REQUIRED | L9 | MDSP | Materials Science and Engineering | Polymers, Ceramics, Glasses, Refractories, and Composite Materials | `mat-polymers-ceramics-glasses` | `materials-science-and-engineering` | PENDING |
| 98 | REQUIRED | L9 | MDSP | Mechanics of Deformable Bodies | Deflection of Beams | `def-deflection-of-beams` | `mechanics-of-deformable-bodies` | PENDING |
| 99 | REQUIRED | L9 | MDSP | Mechanics of Deformable Bodies | Transverse Shear | `def-transverse-shear` | `mechanics-of-deformable-bodies` | PENDING |
| 100 | REQUIRED | L9 | MDSP | Mechatronics Engineering | Robotics kinematics, dynamics & control | `mech-robotics-kinematics-dynamics-and` | `mechatronics-engineering` | PENDING |
| 101 | REQUIRED | L9 | PIPE | Power Plant Engineering | Diesel Power Plants | `ppe-diesel-alco` | `power-plant-engineering` | DONE |
| 102 | REQUIRED | L9 | PIPE | Power Plant Engineering | Draft Systems and Chimneys | `ppe-chimney-alco` | `power-plant-engineering` | DONE |
| 103 | REQUIRED | L9 | PIPE | Power Plant Engineering | Gas Turbine Power Plants | `ppe-gas-turbine` | `power-plant-engineering` | DONE |
| 104 | REQUIRED | L9 | PIPE | Power Plant Engineering | Introduction to Power Plants | `ppe-intro` | `power-plant-engineering` | DONE |
| 105 | REQUIRED | L9 | PIPE | Refrigeration Systems | Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating | `ref-thermodynamic-bridge-to` | `refrigeration-systems` | PENDING |
| 106 | REQUIRED | L9 | PIPE | Refrigeration Systems | Vapor Compression Refrigeration | `ref-vapor-compression-refrigeration` | `refrigeration-systems` | PENDING |
| 107 | REQUIRED | L9 | PIPE | Thermodynamics 2 | Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles | `thermo2-cogeneration-binary-vapor-stirling` | `thermodynamics-2` | PENDING |
| 108 | REQUIRED | L9 | MDSP | Vibration Engineering | Vibrations | `vib-vibrations` | `vibration-engineering` | PENDING |
| 109 | REQUIRED | L8 | MESL | Dynamics of Rigid Bodies | Rotation & rigid-body dynamics | `dyn-rotation-and-rigid-body-dynamics` | `dynamics-of-rigid-bodies` | PENDING |
| 110 | REQUIRED | L8 | PIPE | Fluid Machineries | Compressors | `fmach-compressors` | `fluid-machineries` | PENDING |
| 111 | REQUIRED | L8 | PIPE | Fluid Machineries | Fans and Blowers | `fmach-fans-and-blowers` | `fluid-machineries` | PENDING |
| 112 | REQUIRED | L8 | PIPE | Fluid Machineries | Pumps | `fmach-pumps` | `fluid-machineries` | PENDING |
| 113 | REQUIRED | L8 | PIPE | Fluid Mechanics | Fluid Statics, Flow and Pipe Losses | `fmech-fluid-statics-flow-and-pipe-losses` | `fluid-mechanics` | PENDING |
| 114 | REQUIRED | L8 | PIPE | Fluid Mechanics | Open Channel Flow and Flow Measurement | `fmech-open-channel-flow-and-flow` | `fluid-mechanics` | PENDING |
| 115 | REQUIRED | L8 | PIPE | Heat Transfer | Conduction, Convection, Radiation and Heat Exchangers | `ht-conduction-convection-radiation-and` | `heat-transfer` | PENDING |
| 116 | REQUIRED | L8 | PIPE | Heat Transfer | Forced and Natural Convection Correlations | `ht-forced-and-natural-convection` | `heat-transfer` | PENDING |
| 117 | REQUIRED | L8 | PIPE | Instrumentation and Control | Control systems | `ctrl-control-systems` | `instrumentation-and-control` | PENDING |
| 118 | REQUIRED | L8 | MDSP | Materials Science and Engineering | Mechanical Properties, Dislocations and Strengthening | `mat-mechanical-properties-dislocations` | `materials-science-and-engineering` | PENDING |
| 119 | REQUIRED | L8 | MDSP | Mechanics of Deformable Bodies | Axial Loading | `def-axial-loading` | `mechanics-of-deformable-bodies` | PENDING |
| 120 | REQUIRED | L8 | MDSP | Mechanics of Deformable Bodies | Bending | `def-bending` | `mechanics-of-deformable-bodies` | PENDING |
| 121 | REQUIRED | L8 | MDSP | Mechanics of Deformable Bodies | Torsion | `def-torsion` | `mechanics-of-deformable-bodies` | PENDING |
| 122 | REQUIRED | L8 | MDSP | Mechatronics Engineering | Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation | `mech-pneumatic-and-hydraulic-fluid-power` | `mechatronics-engineering` | PENDING |
| 123 | REQUIRED | L8 | PIPE | Renewable Energy and Energy Management | Energy storage & grid integration | `re-energy-storage-and-grid-integration` | `renewable-energy-and-energy-management` | PENDING |
| 124 | REQUIRED | L8 | PIPE | Thermodynamics 1 | Exergy, Availability, Irreversibility, and Second-Law Efficiency | `thermo1-exergy-availability-irreversibility` | `thermodynamics-1` | PENDING |
| 125 | REQUIRED | L8 | PIPE | Thermodynamics 1 | Thermodynamic Properties and Processes of Gases and Vapors | `thermo1-thermodynamic-properties-and` | `thermodynamics-1` | PENDING |
| 126 | REQUIRED | L8 | PIPE | Thermodynamics 2 | Gas Power Cycles | `thermo2-gas-power-cycles` | `thermodynamics-2` | PENDING |
| 127 | REQUIRED | L8 | PIPE | Thermodynamics 2 | Introductory Compressible Flow | `thermo2-introductory-compressible-flow` | `thermodynamics-2` | PENDING |
| 128 | REQUIRED | L8 | PIPE | Thermodynamics 2 | Non-Reacting Gas Mixtures (Dalton and Amagat Laws) | `thermo2-non-reacting-gas-mixtures-dalton` | `thermodynamics-2` | PENDING |
| 129 | REQUIRED | L8 | PIPE | Thermodynamics 2 | Refrigeration and Heat Pump Cycles | `thermo2-refrigeration-and-heat-pump-cycles` | `thermodynamics-2` | PENDING |
| 130 | REQUIRED | L8 | PIPE | Thermodynamics 2 | Thermodynamic Property Relations | `thermo2-thermodynamic-property-relations` | `thermodynamics-2` | PENDING |
| 131 | REQUIRED | L8 | PIPE | Thermodynamics 2 | Vapor and Combined Power Cycles | `thermo2-vapor-and-combined-power-cycles` | `thermodynamics-2` | PENDING |
| 132 | REQUIRED | L7 | MESL | Advanced Mathematics for ME | Fourier analysis, PDEs & numerical methods | `amath-fourier-analysis-pdes-and-numerical` | `advanced-mathematics-for-me` | PENDING |
| 133 | REQUIRED | L7 | MESL | Advanced Mathematics for ME | Vector Calculus - Gradient, Divergence, Curl, and Line-Surface Integrals | `amath-vector-calculus-gradient-divergence` | `advanced-mathematics-for-me` | PENDING |
| 134 | REQUIRED | L7 | PIPE | Combustion Engineering | Industrial Burners, Solid-Liquid-Gas Firing Systems, and Flue-Gas Emission Control | `comb-industrial-burners-solid-liquid-gas` | `combustion-engineering` | PENDING |
| 135 | REQUIRED | L7 | MDSP | Computer-Aided Drafting | Specialized CAD & GD&T | `cad-specialized-cad-and-gdandt` | `computer-aided-drafting` | PENDING |
| 136 | REQUIRED | L7 | MESL | DC and AC Machinery | Power transmission & distribution | `dcm-power-transmission-and-distribution` | `dc-and-ac-machinery` | PENDING |
| 137 | REQUIRED | L7 | MESL | DC and AC Machinery | Three-Phase Induction and Synchronous Machines, Motor Starting, and Selection | `dcm-three-phase-induction-and` | `dc-and-ac-machinery` | PENDING |
| 138 | REQUIRED | L7 | MESL | Differential Equations | Applications of Higher-Order ODEs | `de-applications-of-higher-order-odes` | `differential-equations` | PENDING |
| 139 | REQUIRED | L7 | MESL | Differential Equations | Laplace Transforms | `de-laplace-transforms` | `differential-equations` | PENDING |
| 140 | REQUIRED | L7 | MESL | Differential Equations | Series Solutions and Special Functions | `de-series-solutions-and-special` | `differential-equations` | PENDING |
| 141 | REQUIRED | L7 | MESL | Differential Equations | Systems of ODEs | `de-systems-of-odes` | `differential-equations` | PENDING |
| 142 | REQUIRED | L7 | PIPE | Fluid Machineries | Turbomachinery Fundamentals | `fmach-turbomachinery-fundamentals` | `fluid-machineries` | PENDING |
| 143 | REQUIRED | L7 | PIPE | Fluid Mechanics | External Flow, Boundary Layers, Drag and Lift | `fmech-external-flow-boundary-layers-drag` | `fluid-mechanics` | PENDING |
| 144 | REQUIRED | L7 | PIPE | Fluid Mechanics | Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends) | `fmech-linear-and-angular-momentum-in` | `fluid-mechanics` | PENDING |
| 145 | REQUIRED | L7 | PIPE | Fluid Mechanics | Pipe Flow, Losses and Networks | `fmech-pipe-flow-losses-and-networks` | `fluid-mechanics` | PENDING |
| 146 | REQUIRED | L7 | PIPE | Heat Transfer | Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler) | `ht-extended-surfaces-fins-and` | `heat-transfer` | PENDING |
| 147 | REQUIRED | L7 | PIPE | Heat Transfer | Thermal Radiation, Blackbody Laws, and View Factor Enclosures | `ht-thermal-radiation-blackbody-laws` | `heat-transfer` | PENDING |
| 148 | REQUIRED | L7 | PIPE | Instrumentation and Control | Process Instrumentation, Sensors, Transmitters, and Final Control Valves | `ctrl-process-instrumentation-sensors` | `instrumentation-and-control` | PENDING |
| 149 | REQUIRED | L7 | MDSP | Machine Elements | Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms | `melem-epicyclic-planetary-gear-trains` | `machine-elements` | PENDING |
| 150 | REQUIRED | L7 | MDSP | Mechanics of Deformable Bodies | Stress, Strain and Mechanical Properties | `def-stress-strain-and-mechanical` | `mechanics-of-deformable-bodies` | PENDING |
| 151 | REQUIRED | L7 | MDSP | Mechatronics Engineering | Actuators, power electronics & drives | `mech-actuators-power-electronics-and` | `mechatronics-engineering` | PENDING |
| 152 | REQUIRED | L7 | MESL | Statics of Rigid Bodies | Centroids, Center of Gravity, and Moments of Inertia | `stat-centroids-center-of-gravity-and` | `statics-of-rigid-bodies` | PENDING |
| 153 | REQUIRED | L7 | MESL | Statics of Rigid Bodies | Shear and Bending Moment Diagrams for Determinate Beams | `stat-shear-and-bending-moment-diagrams` | `statics-of-rigid-bodies` | PENDING |
| 154 | REQUIRED | L7 | PIPE | Thermodynamics 1 | Entropy | `thermo1-entropy` | `thermodynamics-1` | PENDING |
| 155 | REQUIRED | L6 | MESL | Calculus 2 | Engineering Applications of Integration - Work, Fluid Force, Moments, and Pappus-Guldinus | `calc2-engineering-applications-of` | `calculus-2` | PENDING |
| 156 | REQUIRED | L6 | MESL | Calculus 2 | Multiple Integrals | `calc2-multiple-integrals` | `calculus-2` | PENDING |
| 157 | REQUIRED | L6 | PIPE | Combustion Engineering | Combustion and Flue Gas Analysis | `comb-combustion-and-flue-gas-analysis` | `combustion-engineering` | PENDING |
| 158 | REQUIRED | L6 | PIPE | Combustion Engineering | Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature | `comb-thermochemistry-of-reacting-systems` | `combustion-engineering` | PENDING |
| 159 | REQUIRED | L6 | MDSP | Computer-Aided Drafting | Production Drawing Generation, Bill of Materials (BOM), and PDM Revision Control | `cad-production-drawing-generation-bill` | `computer-aided-drafting` | PENDING |
| 160 | REQUIRED | L6 | MESL | DC and AC Machinery | DC & AC machinery | `dcm-dc-and-ac-machinery` | `dc-and-ac-machinery` | PENDING |
| 161 | REQUIRED | L6 | MESL | Differential Equations | Applications of First-Order ODEs | `de-applications-of-first-order-odes` | `differential-equations` | PENDING |
| 162 | REQUIRED | L6 | MESL | Differential Equations | Higher-Order Linear ODEs | `de-higher-order-linear-odes` | `differential-equations` | PENDING |
| 163 | REQUIRED | L6 | MESL | Dynamics of Rigid Bodies | Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution) | `dyn-linear-and-angular-impulse-momentum` | `dynamics-of-rigid-bodies` | PENDING |
| 164 | REQUIRED | L6 | MESL | Dynamics of Rigid Bodies | Planar Kinematics of Rigid Bodies - Instantaneous Centers and Relative Motion | `dyn-planar-kinematics-of-rigid-bodies` | `dynamics-of-rigid-bodies` | PENDING |
| 165 | REQUIRED | L6 | MESL | Engineering Management | Managing Engineering Operations and Innovation | `emgmt-managing-engineering-operations-and` | `engineering-management` | PENDING |
| 166 | REQUIRED | L6 | MESL | Engineering Management | Project Scheduling (CPM and PERT), Operations, and Inventory Control (EOQ) | `emgmt-project-scheduling-cpm-and-pert` | `engineering-management` | PENDING |
| 167 | REQUIRED | L6 | PIPE | Fluid Mechanics | Fluid Kinematics, Bernoulli, Energy and Momentum | `fmech-fluid-kinematics-bernoulli-energy` | `fluid-mechanics` | PENDING |
| 168 | REQUIRED | L6 | PIPE | Heat Transfer | Steady-State Conduction and Thermal Resistance Networks | `ht-steady-state-conduction-and-thermal` | `heat-transfer` | PENDING |
| 169 | REQUIRED | L6 | MDSP | Machine Elements | Cams and Followers | `melem-cams-and-followers` | `machine-elements` | PENDING |
| 170 | REQUIRED | L6 | MDSP | Machine Elements | Gears and Gear Trains | `melem-gears-and-gear-trains` | `machine-elements` | PENDING |
| 171 | REQUIRED | L6 | MDSP | Machine Shop Theory | Tolerances, fits & standards | `mshop-tolerances-fits-and-standards` | `machine-shop-theory` | PENDING |
| 172 | REQUIRED | L6 | MESL | Physics for Engineers | Fluid Mechanics (Physics Level) | `phys-fluid-mechanics-physics-level` | `physics-for-engineers` | PENDING |
| 173 | REQUIRED | L6 | MESL | Physics for Engineers | Magnetism, Electromagnetic Induction, and Maxwell's Equations | `phys-magnetism-electromagnetic-induction` | `physics-for-engineers` | PENDING |
| 174 | REQUIRED | L6 | MESL | Statics of Rigid Bodies | Dry Friction and Applications | `stat-dry-friction-and-applications` | `statics-of-rigid-bodies` | PENDING |
| 175 | REQUIRED | L6 | MESL | Statics of Rigid Bodies | Internal Forces, Beams, and Cables | `stat-internal-forces-beams-and-cables` | `statics-of-rigid-bodies` | PENDING |
| 176 | REQUIRED | L6 | MESL | Statics of Rigid Bodies | Principle of Virtual Work and Stability | `stat-principle-of-virtual-work-and` | `statics-of-rigid-bodies` | PENDING |
| 177 | REQUIRED | L6 | MESL | Statics of Rigid Bodies | Structural Analysis (Trusses, Frames, and Machines) | `stat-structural-analysis-trusses-frames` | `statics-of-rigid-bodies` | PENDING |
| 178 | REQUIRED | L6 | PIPE | Thermodynamics 1 | The Second Law of Thermodynamics | `thermo1-the-second-law-of-thermodynamics` | `thermodynamics-1` | PENDING |
| 179 | REQUIRED | L5 | MESL | Advanced Mathematics for ME | Complex Numbers, Analytic Functions, and Residue Calculus | `amath-complex-numbers-analytic-functions` | `advanced-mathematics-for-me` | PENDING |
| 180 | REQUIRED | L5 | MESL | Advanced Mathematics for ME | Numerical Methods for Roots, Linear Systems, Interpolation, and Quadrature | `amath-numerical-methods-for-roots-linear` | `advanced-mathematics-for-me` | PENDING |
| 181 | REQUIRED | L5 | MESL | Basic Occupational Safety and Health | Fire protection & industrial safety | `bosh-fire-protection-and-industrial` | `basic-occupational-safety-and-health` | PENDING |
| 182 | REQUIRED | L5 | MESL | Basic Occupational Safety and Health | Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces | `bosh-workplace-safety-machine-guarding` | `basic-occupational-safety-and-health` | PENDING |
| 183 | REQUIRED | L5 | MESL | Calculus 2 | Applications of Integration | `calc2-applications-of-integration` | `calculus-2` | PENDING |
| 184 | REQUIRED | L5 | PIPE | Combustion Engineering | Fuels and Their Properties | `comb-fuels-and-their-properties` | `combustion-engineering` | PENDING |
| 185 | REQUIRED | L5 | MDSP | Computer-Aided Drafting | 3D parametric & assembly modeling | `cad-3d-parametric-and-assembly-modeling` | `computer-aided-drafting` | PENDING |
| 186 | REQUIRED | L5 | MESL | DC and AC Machinery | Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency | `dcm-single-phase-and-three-phase` | `dc-and-ac-machinery` | PENDING |
| 187 | REQUIRED | L5 | MESL | Differential Equations | First-Order ODEs | `de-first-order-odes` | `differential-equations` | PENDING |
| 188 | REQUIRED | L5 | MESL | Differential Equations | Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories | `de-formation-of-odes-by-elimination-of` | `differential-equations` | PENDING |
| 189 | REQUIRED | L5 | MESL | Differential Equations | Numerical Methods for ODEs | `de-numerical-methods-for-odes` | `differential-equations` | PENDING |
| 190 | REQUIRED | L5 | MESL | Dynamics of Rigid Bodies | Kinetics, work-energy & momentum | `dyn-kinetics-work-energy-and-momentum` | `dynamics-of-rigid-bodies` | PENDING |
| 191 | REQUIRED | L5 | MESL | Dynamics of Rigid Bodies | Particle Kinetics - Work, Energy, Power, and Conservation | `dyn-particle-kinetics-work-energy-power` | `dynamics-of-rigid-bodies` | PENDING |
| 192 | REQUIRED | L5 | MDSP | Engineering Drawing | Descriptive Geometry, Intersections, and Sheet-Metal Developments | `edraw-descriptive-geometry-intersections` | `engineering-drawing` | PENDING |
| 193 | REQUIRED | L5 | MDSP | Engineering Drawing | Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings | `edraw-dimensioning-conventions-welding` | `engineering-drawing` | PENDING |
| 194 | REQUIRED | L5 | MESL | Engineering Economics | Financial Accounting and Capital Financing | `econ-financial-accounting-and-capital` | `engineering-economics` | PENDING |
| 195 | REQUIRED | L5 | MESL | Engineering Economics | Replacement, Breakeven and Risk | `econ-replacement-breakeven-and-risk` | `engineering-economics` | PENDING |
| 196 | REQUIRED | L5 | MESL | Engineering Management | Controlling and Project Management | `emgmt-controlling-and-project-management` | `engineering-management` | PENDING |
| 197 | REQUIRED | L5 | MDSP | Machine Elements | Position, Velocity and Acceleration Analysis | `melem-position-velocity-and-acceleration` | `machine-elements` | PENDING |
| 198 | REQUIRED | L5 | MDSP | Machine Shop Theory | Measuring tools & metrology | `mshop-measuring-tools-and-metrology` | `machine-shop-theory` | PENDING |
| 199 | REQUIRED | L5 | MDSP | Mechatronics Engineering | Digital logic, microcontrollers & PLCs | `mech-digital-logic-microcontrollers-and` | `mechatronics-engineering` | PENDING |
| 200 | REQUIRED | L5 | MDSP | Mechatronics Engineering | Sensors, encoders & signal conditioning | `mech-sensors-encoders-and-signal` | `mechatronics-engineering` | PENDING |
| 201 | REQUIRED | L5 | MESL | Physics for Engineers | Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics | `phys-electrostatics-electric-fields` | `physics-for-engineers` | PENDING |
| 202 | REQUIRED | L5 | MESL | Physics for Engineers | Geometric and Physical Optics, Wave Interference, and Modern Physics | `phys-geometric-and-physical-optics-wave` | `physics-for-engineers` | PENDING |
| 203 | REQUIRED | L5 | MESL | Physics for Engineers | Heat, Kinetic Theory, and Thermodynamics (Physics Level) | `phys-heat-kinetic-theory-and` | `physics-for-engineers` | PENDING |
| 204 | REQUIRED | L5 | MESL | Physics for Engineers | Rotational Motion, Static Equilibrium, Elasticity, and Gravitation | `phys-rotational-motion-static` | `physics-for-engineers` | PENDING |
| 205 | REQUIRED | L5 | MESL | Statics of Rigid Bodies | Equilibrium of Rigid Bodies | `stat-equilibrium-of-rigid-bodies` | `statics-of-rigid-bodies` | PENDING |
| 206 | REQUIRED | L5 | PIPE | Thermodynamics 1 | First Law for Open Systems (Control Volumes) | `thermo1-first-law-for-open-systems-control` | `thermodynamics-1` | PENDING |
| 207 | REQUIRED | L5 | MDSP | Workshop Theory and Practice | Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting | `wshop-bench-layout-marking-out-hand` | `workshop-theory-and-practice` | PENDING |
| 208 | REQUIRED | L5 | MDSP | Workshop Theory and Practice | Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking | `wshop-workshop-joining-sheet-metal` | `workshop-theory-and-practice` | PENDING |
| 209 | REQUIRED | L4 | MESL | Basic Electrical Engineering | Single-Phase and Balanced Three-Phase AC Circuits, Phasors, and Power Factor | `bee-single-phase-and-balanced-three` | `basic-electrical-engineering` | PENDING |
| 210 | REQUIRED | L4 | MESL | Basic Electronics | Operational Amplifiers, Thyristors (SCR and TRIAC), and Digital Logic Gates | `belec-operational-amplifiers-thyristors` | `basic-electronics` | PENDING |
| 211 | REQUIRED | L4 | MESL | Calculus 2 | Parametric and Polar Calculus | `calc2-parametric-and-polar-calculus` | `calculus-2` | PENDING |
| 212 | REQUIRED | L4 | MESL | Calculus 2 | Sequences and Infinite Series | `calc2-sequences-and-infinite-series` | `calculus-2` | PENDING |
| 213 | REQUIRED | L4 | MESL | Calculus 2 | Techniques of Integration | `calc2-techniques-of-integration` | `calculus-2` | PENDING |
| 214 | REQUIRED | L4 | MESL | Chemistry for Engineers | Electrochemistry and Corrosion | `chem-electrochemistry-and-corrosion` | `chemistry-for-engineers` | PENDING |
| 215 | REQUIRED | L4 | MESL | Chemistry for Engineers | Water and Environmental Chemistry | `chem-water-and-environmental-chemistry` | `chemistry-for-engineers` | PENDING |
| 216 | REQUIRED | L4 | MDSP | Computer-Aided Drafting | 2D CAD fundamentals | `cad-2d-cad-fundamentals` | `computer-aided-drafting` | PENDING |
| 217 | REQUIRED | L4 | MESL | Differential Equations | ODE Fundamentals and Qualitative Analysis | `de-ode-fundamentals-and-qualitative` | `differential-equations` | PENDING |
| 218 | REQUIRED | L4 | MESL | Dynamics of Rigid Bodies | Kinematics of particles | `dyn-kinematics-of-particles` | `dynamics-of-rigid-bodies` | PENDING |
| 219 | REQUIRED | L4 | MESL | Engineering Data Analysis | Random Variables and Discrete-Continuous Probability Distributions | `eda-random-variables-and-discrete` | `engineering-data-analysis` | PENDING |
| 220 | REQUIRED | L4 | MESL | Engineering Data Analysis | Statistical inference, regression & DOE | `eda-statistical-inference-regression` | `engineering-data-analysis` | PENDING |
| 221 | REQUIRED | L4 | MDSP | Engineering Drawing | Projections, sections & working drawings | `edraw-projections-sections-and-working` | `engineering-drawing` | PENDING |
| 222 | REQUIRED | L4 | MESL | Engineering Economics | Depreciation, Depletion and Taxes | `econ-depreciation-depletion-and-taxes` | `engineering-economics` | PENDING |
| 223 | REQUIRED | L4 | MESL | Engineering Management | Decision Making and Planning | `emgmt-decision-making-and-planning` | `engineering-management` | PENDING |
| 224 | REQUIRED | L4 | PIPE | Fluid Mechanics | Fluid Statics | `fmech-fluid-statics` | `fluid-mechanics` | PENDING |
| 225 | REQUIRED | L4 | MDSP | Materials Science and Engineering | Imperfections and Diffusion in Solids | `mat-imperfections-and-diffusion-in` | `materials-science-and-engineering` | PENDING |
| 226 | REQUIRED | L4 | MDSP | Mechatronics Engineering | Mechatronic architecture & interfacing | `mech-mechatronic-architecture-and` | `mechatronics-engineering` | PENDING |
| 227 | REQUIRED | L4 | MESL | Physics for Engineers | Oscillations, Mechanical Waves, and Sound | `phys-oscillations-mechanical-waves-and` | `physics-for-engineers` | PENDING |
| 228 | REQUIRED | L4 | MESL | Physics for Engineers | Work, Energy, Power, and Linear Momentum | `phys-work-energy-power-and-linear` | `physics-for-engineers` | PENDING |
| 229 | REQUIRED | L4 | MESL | Statics of Rigid Bodies | Force System Resultants | `stat-force-system-resultants` | `statics-of-rigid-bodies` | PENDING |
| 230 | REQUIRED | L4 | PIPE | Thermodynamics 1 | Energy, Work, Heat, and the First Law for Closed Systems | `thermo1-energy-work-heat-and-the-first-law` | `thermodynamics-1` | PENDING |
| 231 | REQUIRED | L4 | MDSP | Workshop Theory and Practice | Hand tools & bench work | `wshop-hand-tools-and-bench-work` | `workshop-theory-and-practice` | PENDING |
| 232 | REQUIRED | L3 | MESL | Basic Electrical Engineering | DC Network Theorems, Kirchhoff's Laws, Capacitors, Inductors, and Magnetic Circuits | `bee-dc-network-theorems-kirchhoff-s` | `basic-electrical-engineering` | PENDING |
| 233 | REQUIRED | L3 | MESL | Basic Electronics | Electronics & instrumentation devices | `belec-electronics-and-instrumentation` | `basic-electronics` | PENDING |
| 234 | REQUIRED | L3 | MESL | Basic Electronics | Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) | `belec-semiconductor-diodes-rectifiers` | `basic-electronics` | PENDING |
| 235 | REQUIRED | L3 | MESL | Calculus 2 | Foundations of Integration | `calc2-foundations-of-integration` | `calculus-2` | PENDING |
| 236 | REQUIRED | L3 | MESL | Chemistry for Engineers | Chemical Kinetics, Equilibrium, and Acid-Base Chemistry | `chem-chemical-kinetics-equilibrium-and` | `chemistry-for-engineers` | PENDING |
| 237 | REQUIRED | L3 | MDSP | Engineering Drawing | Engineering drawing & standards | `edraw-engineering-drawing-and-standards` | `engineering-drawing` | PENDING |
| 238 | REQUIRED | L3 | MESL | Engineering Economics | Annuities, Perpetuities, Capitalized Cost, and Bond Valuation | `econ-annuities-perpetuities-capitalized` | `engineering-economics` | PENDING |
| 239 | REQUIRED | L3 | MESL | Engineering Economics | Evaluating Engineering Alternatives | `econ-evaluating-engineering-alternatives` | `engineering-economics` | PENDING |
| 240 | REQUIRED | L3 | MESL | Engineering Management | Engineering Microeconomics - Supply, Demand, Market Structures, and Business Organizations | `emgmt-engineering-microeconomics-supply` | `engineering-management` | PENDING |
| 241 | REQUIRED | L3 | MESL | General Mathematics | Conic Sections and General Second-Degree Curves | `gmath-conic-sections-and-general-second` | `general-mathematics` | PENDING |
| 242 | REQUIRED | L3 | MDSP | Machine Elements | Mechanisms, Linkages and Mobility | `melem-mechanisms-linkages-and-mobility` | `machine-elements` | PENDING |
| 243 | REQUIRED | L3 | MDSP | Materials Science and Engineering | Atomic Structure, Bonding and Crystallography | `mat-atomic-structure-bonding-and` | `materials-science-and-engineering` | PENDING |
| 244 | REQUIRED | L3 | MESL | Physics for Engineers | Newton's Laws of Motion and Particle Dynamics | `phys-newton-s-laws-of-motion-and` | `physics-for-engineers` | PENDING |
| 245 | REQUIRED | L3 | MESL | Statics of Rigid Bodies | Force Vectors and Particle Equilibrium | `stat-force-vectors-and-particle` | `statics-of-rigid-bodies` | PENDING |
| 246 | REQUIRED | L3 | PIPE | Thermodynamics 1 | Equations of State; Ideal and Real Gases | `thermo1-equations-of-state-ideal-and-real` | `thermodynamics-1` | PENDING |
| 247 | REQUIRED | L2 | MESL | Advanced Mathematics for ME | Advanced math- matrices, vectors & complex numbers | `amath-advanced-math-matrices-vectors-and` | `advanced-mathematics-for-me` | PENDING |
| 248 | REQUIRED | L2 | MESL | Basic Electrical Engineering | Electrical fundamentals & circuits | `bee-electrical-fundamentals-and-circuits` | `basic-electrical-engineering` | PENDING |
| 249 | REQUIRED | L2 | MESL | Basic Occupational Safety and Health | OSH legislation, HIRAC & industrial hygiene | `bosh-osh-legislation-hirac-and` | `basic-occupational-safety-and-health` | PENDING |
| 250 | REQUIRED | L2 | MESL | Calculus 1 | Curve Sketching, Rates and Optimization | `calc1-curve-sketching-rates-and` | `calculus-1` | PENDING |
| 251 | REQUIRED | L2 | MESL | Calculus 1 | Differential Geometry of Plane Curves and Foundational Theorems | `calc1-differential-geometry-of-plane` | `calculus-1` | PENDING |
| 252 | REQUIRED | L2 | MESL | Calculus 1 | Differentials, Newton-Raphson and Indeterminate Forms | `calc1-differentials-newton-raphson-and` | `calculus-1` | PENDING |
| 253 | REQUIRED | L2 | MESL | Calculus 1 | Partial Differentiation | `calc1-partial-differentiation` | `calculus-1` | PENDING |
| 254 | REQUIRED | L2 | MESL | Calculus 1 | Transcendental Functions - Trigonometric, Exponential, Logarithmic, and Hyperbolic Derivatives | `calc1-transcendental-functions` | `calculus-1` | PENDING |
| 255 | REQUIRED | L2 | MESL | Chemistry for Engineers | Energy, Thermochemistry, and Chemical Thermodynamics | `chem-energy-thermochemistry-and-chemical` | `chemistry-for-engineers` | PENDING |
| 256 | REQUIRED | L2 | MESL | Chemistry for Engineers | Gas Laws, Non-Ideal Gas Chemistry, and Solution Concentrations (Molarity, Molality, Normality) | `chem-gas-laws-non-ideal-gas-chemistry` | `chemistry-for-engineers` | PENDING |
| 257 | REQUIRED | L2 | MESL | Engineering Data Analysis | Combinatorics - Permutations, Combinations, and Counting Principles | `eda-combinatorics-permutations` | `engineering-data-analysis` | PENDING |
| 258 | REQUIRED | L2 | MESL | Engineering Data Analysis | Probability & statistics | `eda-probability-and-statistics` | `engineering-data-analysis` | PENDING |
| 259 | REQUIRED | L2 | MESL | Engineering Economics | Time Value of Money, Interest and Cash Flow Equivalence | `econ-time-value-of-money-interest-and` | `engineering-economics` | PENDING |
| 260 | REQUIRED | L2 | PIPE | Fluid Mechanics | Dimensional Analysis and Similitude | `fmech-dimensional-analysis-and-similitude` | `fluid-mechanics` | PENDING |
| 261 | REQUIRED | L2 | MESL | General Mathematics | Analytic Geometry | `gmath-analytic-geometry` | `general-mathematics` | PENDING |
| 262 | REQUIRED | L2 | MESL | General Mathematics | Plane and Solid Geometry (Mensuration) | `gmath-plane-and-solid-geometry-mensuration` | `general-mathematics` | PENDING |
| 263 | REQUIRED | L2 | MESL | ME Laws, Ethics, Codes and Standards | Engineering Contracts, Government Procurement (RA 9184), and Professional Liability | `melaw-engineering-contracts-government` | `me-laws-ethics-codes-and-standards` | PENDING |
| 264 | REQUIRED | L2 | MESL | ME Laws, Ethics, Codes and Standards | Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003) | `melaw-philippine-mechanical-code` | `me-laws-ethics-codes-and-standards` | PENDING |
| 265 | REQUIRED | L2 | MESL | Physics for Engineers | Vectors and Kinematics | `phys-vectors-and-kinematics` | `physics-for-engineers` | PENDING |
| 266 | REQUIRED | L2 | PIPE | Thermodynamics 1 | Properties of Pure Compressible Substances | `thermo1-properties-of-pure-compressible` | `thermodynamics-1` | PENDING |
| 267 | REQUIRED | L1 | MESL | Calculus 1 | Differentiation Fundamentals and Techniques | `calc1-differentiation-fundamentals-and` | `calculus-1` | PENDING |
| 268 | REQUIRED | L1 | MESL | Chemistry for Engineers | Chemical Equations, Stoichiometry, Gases, and Solutions | `chem-chemical-equations-stoichiometry` | `chemistry-for-engineers` | PENDING |
| 269 | REQUIRED | L1 | MESL | Chemistry for Engineers | Hydrocarbons, Engineering Materials, and Fuels | `chem-hydrocarbons-engineering-materials` | `chemistry-for-engineers` | PENDING |
| 270 | REQUIRED | L1 | MESL | Chemistry for Engineers | Nuclear Chemistry and Radiochemistry | `chem-nuclear-chemistry-and-radiochemistry` | `chemistry-for-engineers` | PENDING |
| 271 | REQUIRED | L1 | MESL | Computer Fundamentals and Programming | Number Systems, Binary Arithmetic, Boolean Algebra, and Flowcharting | `cfp-number-systems-binary-arithmetic` | `computer-fundamentals-and-programming` | PENDING |
| 272 | REQUIRED | L1 | MESL | Computer Fundamentals and Programming | Programming, data structures & engineering computing | `cfp-programming-data-structures-and` | `computer-fundamentals-and-programming` | PENDING |
| 273 | REQUIRED | L1 | MESL | Engineering Management | Organizing, Staffing and Leading | `emgmt-organizing-staffing-and-leading` | `engineering-management` | PENDING |
| 274 | REQUIRED | L1 | PIPE | Fluid Mechanics | Fluid Properties and Fundamentals | `fmech-fluid-properties-and-fundamentals` | `fluid-mechanics` | PENDING |
| 275 | REQUIRED | L1 | MESL | General Mathematics | Algebraic Word Problems and Rate-Mixture-Clock Modeling | `gmath-algebraic-word-problems-and-rate` | `general-mathematics` | PENDING |
| 276 | REQUIRED | L1 | MESL | General Mathematics | Logarithms, Exponents, Binomial Theorem, and Number Theory | `gmath-logarithms-exponents-binomial` | `general-mathematics` | PENDING |
| 277 | REQUIRED | L1 | MESL | General Mathematics | Plane and Spherical Trigonometry | `gmath-plane-and-spherical-trigonometry` | `general-mathematics` | PENDING |
| 278 | REQUIRED | L1 | MESL | General Mathematics | Sequences, Series, and Progressions | `gmath-sequences-series-and-progressions` | `general-mathematics` | PENDING |
| 279 | REQUIRED | L1 | MESL | ME Laws, Ethics, Codes and Standards | RA 8495, contracts & international codes | `melaw-ra-8495-contracts-and-international` | `me-laws-ethics-codes-and-standards` | PENDING |
| 280 | REQUIRED | L1 | MESL | Physics for Engineers | Units, Dimensions, Conversions, and Measurement | `phys-units-dimensions-conversions-and` | `physics-for-engineers` | PENDING |
| 281 | REQUIRED | L1 | PIPE | Thermodynamics 1 | Temperature and the Zeroth Law | `thermo1-temperature-and-the-zeroth-law` | `thermodynamics-1` | PENDING |
| 282 | REQUIRED | L0 | MESL | Calculus 1 | Limits and Continuity | `calc1-limits-and-continuity` | `calculus-1` | PENDING |
| 283 | REQUIRED | L0 | MESL | Chemistry for Engineers | Matter, Atomic Structure, Periodicity, and Chemical Bonding | `chem-matter-atomic-structure-periodicity` | `chemistry-for-engineers` | PENDING |
| 284 | REQUIRED | L0 | MESL | Computer Fundamentals and Programming | Computer fundamentals | `cfp-computer-fundamentals` | `computer-fundamentals-and-programming` | DONE |
| 285 | REQUIRED | L0 | MESL | Engineering Management | Foundations of Engineering Management | `emgmt-foundations-of-engineering` | `engineering-management` | PENDING |
| 286 | REQUIRED | L0 | MESL | General Mathematics | Algebra and Equations | `gmath-algebra-and-equations` | `general-mathematics` | PENDING |
| 287 | REQUIRED | L0 | MESL | ME Laws, Ethics, Codes and Standards | ME laws, codes & professional practice | `melaw-me-laws-codes-and-professional` | `me-laws-ethics-codes-and-standards` | PENDING |
| 288 | REQUIRED | L0 | PIPE | Thermodynamics 1 | Introduction, Systems, and Basic Concepts | `thermo1-introduction-systems-and-basic` | `thermodynamics-1` | PENDING |
| 289 | OPTIONAL | L18 | PIPE | Power Plant Engineering | Supercritical Steam Cycles, Ultra-Supercritical Metallurgy, and Sliding-Pressure Operation (optional) | `ppe-supercritical-steam-cycles` | `power-plant-engineering` | DONE |
| 290 | OPTIONAL | L17 | PIPE | Industrial Plant Engineering | Reliability-Centered Maintenance (RCM), Root Cause Failure Analysis, and Turnaround Planning (optional) | `ipe-rcm-rcfa-turnaround` | `industrial-plant-engineering` | DONE |
| 291 | OPTIONAL | L17 | MDSP | Machine Design 2 | Gearbox System Layout, Housing Stiffness, Thermal Rating, and Seal Selection (optional) | `gearbox-system-layout` | `machine-design-2` | DONE |
| 292 | OPTIONAL | L17 | PIPE | Power Plant Engineering | Carbon Capture, Utilization, and Storage (CCUS) in Thermal Power Plants (optional) | `ppe-ccus` | `power-plant-engineering` | DONE |
| 293 | OPTIONAL | L16 | MDSP | Machine Design 1 | Adhesive Bonding, Interference Shrink Fits, and Snap-Fit Joint Design (optional) | `md1-adhesive-shrink-snapfit` | `machine-design-1` | DONE |
| 294 | OPTIONAL | L16 | MDSP | Machine Design 2 | Tribology, Elastohydrodynamic Lubrication (EHL), and Surface Wear Mechanisms (optional) | `md2-tribology-ehl-wear` | `machine-design-2` | DONE |
| 295 | OPTIONAL | L15 | PIPE | Industrial Plant Engineering | Pipe Stress Analysis, Thermal Expansion Loops, and ASME B31.1-B31.3 Flexibility (optional) | `ipe-pipe-stress-and-flexibility` | `industrial-plant-engineering` | DONE |
| 296 | OPTIONAL | L15 | MDSP | Machine Design 1 | Finite Element Stress Analysis (FEA) Verification, Mesh Convergence, and Singularity Pitfalls (optional) | `md1-fea-verification` | `machine-design-1` | DONE |
| 297 | OPTIONAL | L14 | MDSP | Machine Design 1 | Fracture Mechanics, Crack Growth (Paris Law), and Damage-Tolerant Design (optional) | `md1-fracture-mechanics` | `machine-design-1` | DONE |
| 298 | OPTIONAL | L14 | MDSP | Machine Design 2 | ASME Section VIII Pressure Vessel Nozzle Reinforcement and Saddle Support Design (optional) | `md2-asme-nozzle-saddle` | `machine-design-2` | DONE |
| 299 | OPTIONAL | L13 | MDSP | Manufacturing and Industrial Processes | Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional) | `mfg-design-for-manufacturability-and` | `manufacturing-and-industrial-processes` | PENDING |
| 300 | OPTIONAL | L13 | MDSP | Manufacturing and Industrial Processes | Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing (optional) | `mfg-semiconductor-wafer` | `manufacturing-and-industrial-processes` | PENDING |
| 301 | OPTIONAL | L13 | MDSP | Mechanics of Deformable Bodies | Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional) | `def-contact-mechanics-hertzian-stress` | `mechanics-of-deformable-bodies` | PENDING |
| 302 | OPTIONAL | L13 | PIPE | Renewable Energy and Energy Management | Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional) | `re-microgrid-dispatch-optimization-net` | `renewable-energy-and-energy-management` | PENDING |
| 303 | OPTIONAL | L12 | PIPE | Air Conditioning and Ventilation | Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional) | `acv-cleanroom-hvac-hospital-isolation` | `air-conditioning-and-ventilation` | PENDING |
| 304 | OPTIONAL | L12 | PIPE | Air Conditioning and Ventilation | Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional) | `acv-desiccant-dehumidification-chilled` | `air-conditioning-and-ventilation` | PENDING |
| 305 | OPTIONAL | L12 | PIPE | Power Plant Engineering | Grid Stability, Governor Droop, Black-Start Procedures, and Dispatch Economics (optional) | `ppe-grid-stability-droop-blackstart-dispatch` | `power-plant-engineering` | DONE |
| 306 | OPTIONAL | L12 | MDSP | Vibration Engineering | Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional) | `vib-experimental-modal-testing` | `vibration-engineering` | PENDING |
| 307 | OPTIONAL | L12 | MDSP | Vibration Engineering | Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional) | `vib-rotordynamics-campbell-diagrams-and` | `vibration-engineering` | PENDING |
| 308 | OPTIONAL | L11 | PIPE | Instrumentation and Control | Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional) | `ctrl-model-predictive-control-mpc` | `instrumentation-and-control` | PENDING |
| 309 | OPTIONAL | L11 | MDSP | Machine Shop Theory | Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression (optional) | `mshop-multi-axis-cam-toolpaths-high-speed` | `machine-shop-theory` | PENDING |
| 310 | OPTIONAL | L11 | MDSP | Materials Science and Engineering | Fractography, Metallographic Failure Analysis, and Creep-Rupture Life (optional) | `mat-fractography-metallographic-failure` | `materials-science-and-engineering` | PENDING |
| 311 | OPTIONAL | L11 | MDSP | Materials Science and Engineering | Shape-Memory Alloys, Superalloys, and Nanostructured Coatings (optional) | `mat-shape-memory-alloys-superalloys-and` | `materials-science-and-engineering` | PENDING |
| 312 | OPTIONAL | L11 | PIPE | Refrigeration Systems | Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional) | `ref-cryogenics-claude-linde-gas` | `refrigeration-systems` | PENDING |
| 313 | OPTIONAL | L11 | PIPE | Refrigeration Systems | Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional) | `ref-transcritical-co2-r-744-and` | `refrigeration-systems` | PENDING |
| 314 | OPTIONAL | L10 | PIPE | Fluid Machineries | Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional) | `fmach-pump-and-fan-acceptance-testing-hi` | `fluid-machineries` | PENDING |
| 315 | OPTIONAL | L10 | PIPE | Heat Transfer | Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional) | `ht-heat-pipes-vapor-chambers-and` | `heat-transfer` | PENDING |
| 316 | OPTIONAL | L10 | PIPE | Heat Transfer | Pinch Analysis and Heat Exchanger Network Synthesis (optional) | `ht-pinch-analysis-and-heat-exchanger` | `heat-transfer` | PENDING |
| 317 | OPTIONAL | L10 | PIPE | Instrumentation and Control | Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional) | `ctrl-distributed-control-systems-dcs` | `instrumentation-and-control` | PENDING |
| 318 | OPTIONAL | L10 | MDSP | Mechanics of Deformable Bodies | Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections (optional) | `def-curved-beams-unsymmetric-bending` | `mechanics-of-deformable-bodies` | PENDING |
| 319 | OPTIONAL | L10 | MDSP | Mechatronics Engineering | Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional) | `mech-machine-vision-edge-ai-inspection` | `mechatronics-engineering` | PENDING |
| 320 | OPTIONAL | L9 | MESL | Dynamics of Rigid Bodies | Gyroscopic Motion and 3D Euler Equations of Rigid Bodies (optional) | `dyn-gyroscopic-motion-and-3d-euler` | `dynamics-of-rigid-bodies` | PENDING |
| 321 | OPTIONAL | L9 | MESL | Dynamics of Rigid Bodies | Lagrangian and Hamiltonian Analytical Mechanics (optional) | `dyn-lagrangian-and-hamiltonian` | `dynamics-of-rigid-bodies` | PENDING |
| 322 | OPTIONAL | L9 | PIPE | Fluid Machineries | Compressor Surge, Choke Maps, and Anti-Surge Control Loops (optional) | `fmach-compressor-surge-choke-maps-and` | `fluid-machineries` | PENDING |
| 323 | OPTIONAL | L9 | PIPE | Renewable Energy and Energy Management | Green Hydrogen Electrolyzers, Ammonia Carriers, and Power-to-X Systems (optional) | `re-green-hydrogen-electrolyzers` | `renewable-energy-and-energy-management` | PENDING |
| 324 | OPTIONAL | L9 | PIPE | Thermodynamics 1 | Non-Equilibrium Thermodynamics and Finite-Time Heat Engine Limits (optional) | `thermo1-non-equilibrium-thermodynamics-and` | `thermodynamics-1` | PENDING |
| 325 | OPTIONAL | L9 | PIPE | Thermodynamics 2 | Equations of State for Real Fluid Mixtures and Fugacity-Activity Models (optional) | `thermo2-equations-of-state-for-real-fluid` | `thermodynamics-2` | PENDING |
| 326 | OPTIONAL | L9 | PIPE | Thermodynamics 2 | Supersonic Aerothermodynamics, Oblique Shocks, and Fanno-Rayleigh Duct Flow (optional) | `thermo2-supersonic-aerothermodynamics` | `thermodynamics-2` | PENDING |
| 327 | OPTIONAL | L8 | MESL | Advanced Mathematics for ME | Tensor Calculus for Continuum Mechanics (optional) | `amath-tensor-calculus-for-continuum` | `advanced-mathematics-for-me` | PENDING |
| 328 | OPTIONAL | L8 | MESL | Advanced Mathematics for ME | Wavelets, Fast Fourier Transform Algorithms, and Digital Signal Filtering (optional) | `amath-wavelets-fast-fourier-transform` | `advanced-mathematics-for-me` | PENDING |
| 329 | OPTIONAL | L8 | PIPE | Combustion Engineering | Hydrogen, Ammonia, and Synthetic Low-Carbon Fuel Combustion (optional) | `comb-hydrogen-ammonia-and-synthetic-low` | `combustion-engineering` | PENDING |
| 330 | OPTIONAL | L8 | MDSP | Computer-Aided Drafting | Generative Design, Topology Optimization, and Lattice Modeling (optional) | `cad-generative-design-topology` | `computer-aided-drafting` | PENDING |
| 331 | OPTIONAL | L8 | MDSP | Computer-Aided Drafting | Reverse Engineering with 3D Laser Scanning and Point-Cloud Mesh Surfacing (optional) | `cad-reverse-engineering-with-3d-laser` | `computer-aided-drafting` | PENDING |
| 332 | OPTIONAL | L8 | MESL | DC and AC Machinery | Industrial Substation Switchgear, Protective Relays, and Emergency Generator Paralleling (optional) | `dcm-industrial-substation-switchgear` | `dc-and-ac-machinery` | PENDING |
| 333 | OPTIONAL | L8 | MESL | DC and AC Machinery | Variable Frequency Drives (VFDs), Soft Starters, and Motor Harmonics (optional) | `dcm-variable-frequency-drives-vfds-soft` | `dc-and-ac-machinery` | PENDING |
| 334 | OPTIONAL | L8 | MESL | Differential Equations | Nonlinear Dynamics, Phase Portraits, Bifurcations, and Chaos (optional) | `de-nonlinear-dynamics-phase-portraits` | `differential-equations` | PENDING |
| 335 | OPTIONAL | L8 | MESL | Differential Equations | Perturbation Methods and Asymptotic Approximations in Mechanics (optional) | `de-perturbation-methods-and-asymptotic` | `differential-equations` | PENDING |
| 336 | OPTIONAL | L8 | PIPE | Fluid Mechanics | Computational Fluid Dynamics (CFD) Discretization and Turbulence Modeling (optional) | `fmech-computational-fluid-dynamics-cfd` | `fluid-mechanics` | PENDING |
| 337 | OPTIONAL | L8 | PIPE | Fluid Mechanics | Water Hammer, Pressure Surge Transients, and Slurry-Two-Phase Pipe Flow (optional) | `fmech-water-hammer-pressure-surge` | `fluid-mechanics` | PENDING |
| 338 | OPTIONAL | L8 | MDSP | Machine Elements | Spatial Mechanisms, Universal Joints (Cardan Error), and Constant-Velocity Drives (optional) | `melem-spatial-mechanisms-universal-joints` | `machine-elements` | PENDING |
| 339 | OPTIONAL | L8 | PIPE | Thermodynamics 1 | Statistical Thermodynamics and Microscopic Origins of Entropy (optional) | `thermo1-statistical-thermodynamics-and` | `thermodynamics-1` | PENDING |
| 340 | OPTIONAL | L7 | PIPE | Combustion Engineering | Chemical Kinetics of Flame Propagation, Detonation, and Knocking (optional) | `comb-chemical-kinetics-of-flame` | `combustion-engineering` | PENDING |
| 341 | OPTIONAL | L7 | MESL | Engineering Management | Lean Six Sigma, Theory of Constraints, and Kaizen Shop-Floor Systems (optional) | `emgmt-lean-six-sigma-theory-of` | `engineering-management` | PENDING |
| 342 | OPTIONAL | L7 | MESL | Engineering Management | Supply Chain Resilience, ERP Systems, and Engineering Maintenance Economics (optional) | `emgmt-supply-chain-resilience-erp-systems` | `engineering-management` | PENDING |
| 343 | OPTIONAL | L7 | MDSP | Machine Shop Theory | Coordinate Measuring Machines (CMM), Optical Comparators, and Laser Interferometry (optional) | `mshop-coordinate-measuring-machines-cmm` | `machine-shop-theory` | PENDING |
| 344 | OPTIONAL | L7 | MESL | Statics of Rigid Bodies | Catenary Suspension Cables, Arch Thrust Lines, and Tensegrity Structures (optional) | `stat-catenary-suspension-cables-arch` | `statics-of-rigid-bodies` | PENDING |
| 345 | OPTIONAL | L7 | MESL | Statics of Rigid Bodies | Graphic Statics and Funicular Polygon Structural Design (optional) | `stat-graphic-statics-and-funicular` | `statics-of-rigid-bodies` | PENDING |
| 346 | OPTIONAL | L6 | MESL | Basic Occupational Safety and Health | Ergonomics, Human Factors Engineering, and Biomechanical Load Limits (optional) | `bosh-ergonomics-human-factors` | `basic-occupational-safety-and-health` | PENDING |
| 347 | OPTIONAL | L6 | MESL | Basic Occupational Safety and Health | Process Safety Management (PSM), HAZOP, and Dust-Vapor Explosion Prevention (optional) | `bosh-process-safety-management-psm-hazop` | `basic-occupational-safety-and-health` | PENDING |
| 348 | OPTIONAL | L6 | MDSP | Engineering Drawing | Piping Isometrics, P&ID Drafting Symbols, and Plant Layout Drawings (optional) | `edraw-piping-isometrics-pandid-drafting` | `engineering-drawing` | PENDING |
| 349 | OPTIONAL | L6 | MESL | Engineering Economics | Project Finance, Power Purchase Agreements (PPAs), and Infrastructure Valuation (optional) | `econ-project-finance-power-purchase` | `engineering-economics` | PENDING |
| 350 | OPTIONAL | L6 | MESL | Engineering Economics | Real Options Valuation and Monte Carlo Risk Analysis in Capital Budgeting (optional) | `econ-real-options-valuation-and-monte` | `engineering-economics` | PENDING |
| 351 | OPTIONAL | L6 | MDSP | Machine Elements | Kinematic Synthesis of Four-Bar Linkages and Compliant Mechanisms (optional) | `melem-kinematic-synthesis-of-four-bar` | `machine-elements` | PENDING |
| 352 | OPTIONAL | L6 | MDSP | Mechatronics Engineering | CAN Bus, Industrial Ethernet, and Real-Time Embedded RTOS Control (optional) | `mech-can-bus-industrial-ethernet-and` | `mechatronics-engineering` | PENDING |
| 353 | OPTIONAL | L6 | MESL | Physics for Engineers | Laser Physics, Photonics, and Optical Metrology Principles (optional) | `phys-laser-physics-photonics-and-optical` | `physics-for-engineers` | PENDING |
| 354 | OPTIONAL | L6 | MDSP | Workshop Theory and Practice | Tool Sharpening, Drill-Point Grinding, and Hand-Tool Restoration (optional) | `wshop-tool-sharpening-drill-point` | `workshop-theory-and-practice` | PENDING |
| 355 | OPTIONAL | L5 | MESL | Basic Electrical Engineering | Electrical Grounding, Arc-Flash Hazards, and Overcurrent Protection Basics (optional) | `bee-electrical-grounding-arc-flash` | `basic-electrical-engineering` | PENDING |
| 356 | OPTIONAL | L5 | MESL | Basic Electrical Engineering | Harmonics, Power Quality, and Non-Linear Industrial Loads (optional) | `bee-harmonics-power-quality-and-non` | `basic-electrical-engineering` | PENDING |
| 357 | OPTIONAL | L5 | MESL | Basic Electronics | Switched-Mode Power Supplies and Inverter Topologies (optional) | `belec-switched-mode-power-supplies-and` | `basic-electronics` | PENDING |
| 358 | OPTIONAL | L5 | MESL | Calculus 2 | Elliptic Integrals and Nonelementary Engineering Functions (optional) | `calc2-elliptic-integrals-and` | `calculus-2` | PENDING |
| 359 | OPTIONAL | L5 | MESL | Calculus 2 | Fractional Calculus and Memory-Dependent Viscoelastic Models (optional) | `calc2-fractional-calculus-and-memory` | `calculus-2` | PENDING |
| 360 | OPTIONAL | L5 | MESL | Chemistry for Engineers | Battery Chemistry, Fuel Cells, and Solid-State Electrolytes (optional) | `chem-battery-chemistry-fuel-cells-and` | `chemistry-for-engineers` | PENDING |
| 361 | OPTIONAL | L5 | MESL | Computer Fundamentals and Programming | Machine Learning and Surrogate Modeling for Mechanical Systems (optional) | `cfp-machine-learning-and-surrogate` | `computer-fundamentals-and-programming` | PENDING |
| 362 | OPTIONAL | L5 | MESL | Engineering Data Analysis | Bayesian Inference, Markov Chains, and Monte Carlo Simulation (optional) | `eda-bayesian-inference-markov-chains` | `engineering-data-analysis` | PENDING |
| 363 | OPTIONAL | L5 | MESL | Engineering Data Analysis | Weibull Reliability Modeling and Survival Analysis of Machine Parts (optional) | `eda-weibull-reliability-modeling-and` | `engineering-data-analysis` | PENDING |
| 364 | OPTIONAL | L5 | MDSP | Engineering Drawing | Industrial Design Sketching, Exploded Technical Illustrations, and Patent Drawings (optional) | `edraw-industrial-design-sketching` | `engineering-drawing` | PENDING |
| 365 | OPTIONAL | L5 | MESL | Physics for Engineers | Acoustics, Noise Propagation, and Architectural Sound Attenuation (optional) | `phys-acoustics-noise-propagation-and` | `physics-for-engineers` | PENDING |
| 366 | OPTIONAL | L5 | MDSP | Workshop Theory and Practice | Rigging Hardware, Slings, Hoist Signals, and Heavy Shop Handling (optional) | `wshop-rigging-hardware-slings-hoist` | `workshop-theory-and-practice` | PENDING |
| 367 | OPTIONAL | L4 | MESL | Basic Electronics | Printed Circuit Board Layout, EMI Shielding, and Sensor Wiring Noise (optional) | `belec-printed-circuit-board-layout-emi` | `basic-electronics` | PENDING |
| 368 | OPTIONAL | L3 | MESL | Calculus 1 | Automatic Differentiation and Sensitivity Analysis in Engineering (optional) | `calc1-automatic-differentiation-and` | `calculus-1` | PENDING |
| 369 | OPTIONAL | L3 | MESL | Calculus 1 | Calculus of Variations and the Brachistochrone Problem (optional) | `calc1-calculus-of-variations-and-the` | `calculus-1` | PENDING |
| 370 | OPTIONAL | L3 | MESL | General Mathematics | Non-Euclidean Geometry and Projective Transformations (optional) | `gmath-non-euclidean-geometry-and` | `general-mathematics` | PENDING |
| 371 | OPTIONAL | L3 | MESL | ME Laws, Ethics, Codes and Standards | Forensic Engineering, Expert Witness Practice, and Failure Investigation Ethics (optional) | `melaw-forensic-engineering-expert-witness` | `me-laws-ethics-codes-and-standards` | PENDING |
| 372 | OPTIONAL | L3 | MESL | ME Laws, Ethics, Codes and Standards | Patent Law, Trade Secrets, and Engineering Intellectual Property Strategy (optional) | `melaw-patent-law-trade-secrets-and` | `me-laws-ethics-codes-and-standards` | PENDING |
| 373 | OPTIONAL | L2 | MESL | Chemistry for Engineers | Polymer Chemistry, Lubricants, and Industrial Surfactants (optional) | `chem-polymer-chemistry-lubricants-and` | `chemistry-for-engineers` | PENDING |
| 374 | OPTIONAL | L2 | MESL | Computer Fundamentals and Programming | Scientific Python, MATLAB, and Engineering Simulation Workflows (optional) | `cfp-scientific-python-matlab-and` | `computer-fundamentals-and-programming` | PENDING |
| 375 | OPTIONAL | L2 | MESL | General Mathematics | Cryptography, Modular Number Theory, and Error-Correcting Codes (optional) | `gmath-cryptography-modular-number-theory` | `general-mathematics` | PENDING |
