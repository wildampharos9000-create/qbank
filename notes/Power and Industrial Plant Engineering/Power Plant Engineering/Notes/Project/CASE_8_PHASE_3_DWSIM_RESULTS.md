---
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

# Case 8 Dual-Pressure CCGT: Phase 3 (DWSIM) Results and Phase 4 Comparison

## 1. Model built
Two coupled DWSIM flowsheets, both solved with 0 errors.

| File | Package | Contents |
|---|---|---|
| Case8_Gas_Turbine_HRSG_PR.dwxmz | Peng-Robinson, Air | G1 to G5, COMP, CC, GT, six HRSG coolers |
| Case8_Steam_Bottoming_IF97.dwxmz | Steam Tables IAPWS-IF97, Water | W6 to W14, P1, P2, LPECON, DRUM, HPECON, HPEVAP, HPSH, LPEVAP, LPSH, HPT, LPT, MIX, COND |

Why two files: DWSIM applies only the first property package to every object, so steam (IF97) and air (PR) cannot share one flowsheet accurately. The HRSG is coupled by copying each steam-side duty into the matching gas-side cooler (`HeatRemoved`). The duties match to within 0.01 %. Duties scale linearly with flow, so pinch temperatures are preserved when the flows are scaled.

Scaling to 450 MW: k = 450 / 448.33 = 1.003723 applied to gas flow, steam flow and the six cooler duties.

## 2. Key inputs (as solved)
| Item | Value |
|---|---|
| Gas flow | 851.749 kg/s |
| HP steam / LP steam / total | 132.469 / 14.616 / 147.085 kg/s |
| Compressor outlet | 1823.85 kPa (18:1), eta 82 % |
| TIT | 1573.15 K (1300 C) |
| GT exit pressure | 101.325 kPa, eta 87 % |
| HP steam | 10 MPa, 773.15 K (500 C) |
| LP steam | 1 MPa, 523.15 K (250 C) |
| Condenser | 8 kPa, saturated liquid out |
| Turbine eta / pump eta / generator | 87 % / 82 % / 98 % |

## 3. Power balance (DWSIM)
| Item | kW |
|---|---|
| GT expander | 695,408.6 |
| Compressor | 398,297.5 |
| HP turbine | 68,163.4 |
| LP turbine | 95,727.3 |
| Pump P1 | 179.4 |
| Pump P2 | 1,638.9 |
| Net shaft | 459,183.5 |
| Net electrical (x 0.98) | 449,999.8 |
| Fuel heat (CC duty) | 815,546.8 |
| HRSG duties (HPSH / HPEVAP / LPSH / HPECON / LPEVAP / LPECON) | 86,049.7 / 174,541.2 / 2,427.8 / 83,827.7 / 29,443.4 / 86,436.6 |
| Condenser duty | 300,645.9 |

## 4. State point comparison
DWSIM PR air enthalpies use a different reference (h = 0 near 25 C), so gas enthalpies are compared as h - h1. Water/steam enthalpies are absolute (IF97 vs steam tables).

### Gas side
| State | Parameter | Manual | DWSIM | % Diff |
|---|---|---|---|---|
| 2 | T (K) | 747.33 | 748.76 | +0.19 |
| 2 | h - h1 (kJ/kg) | 466.22 | 467.62 | +0.30 |
| 3 | T (K) | 1573.15 | 1573.15 | 0.00 |
| 3 | h - h1 (kJ/kg) | 1426.47 | 1425.12 | -0.09 |
| 4 | T (K) | 878.43 | 877.34 | -0.12 |
| 4 | h - h1 (kJ/kg) | 610.63 | 608.67 | -0.32 |
| 4a | T (K) | 594.00 | 594.17 | +0.03 |
| 4a | h - h1 (kJ/kg) | 302.54 | 302.72 | +0.06 |
| 4b | T (K) | 462.88 | 463.05 | +0.04 |
| 4b | h - h1 (kJ/kg) | 166.78 | 166.89 | +0.07 |
| 5 (stack) | T (K) | 362.41 | 363.17 | +0.21 |
| 5 (stack) | h - h1 (kJ/kg) | 64.83 | 65.41 | +0.89 |

### Water / steam side
| State | Parameter | Manual | DWSIM | % Diff |
|---|---|---|---|---|
| 6 | h (kJ/kg) | 173.36 | 173.81 | +0.26 |
| 7 | h (kJ/kg) | 174.58 | 175.03 | +0.26 |
| 8 | h (kJ/kg) | 762.51 | 762.68 | +0.02 |
| 9 | h (kJ/kg) | 774.88 | 775.05 | +0.02 |
| 10 | h (kJ/kg) | 3375.10 | 3375.06 | 0.00 |
| 11 | h (kJ/kg) | 2943.10 | 2943.22 | 0.00 |
| 12 | h (kJ/kg) | 2860.68 | 2860.50 | -0.01 |
| 13 | h (kJ/kg) | 2868.63 | 2868.72 | 0.00 |
| 14 | h (kJ/kg) | 2216.48 | 2217.89 | +0.06 |
| 14 | x | 0.8504 | 0.8508 | +0.05 |

Note: T14 in DWSIM is 314.66 K (41.51 C, the saturation temperature at 8 kPa). The manual value 41.39 C is probably a small table interpolation offset.

## 5. Overall performance
| Parameter | Manual | DWSIM | % Diff |
|---|---|---|---|
| Net electrical output (MW) | 450.00 | 450.00 | 0.00 |
| Gas mass flow (kg/s) | 848.59 | 851.75 | +0.37 |
| HP steam (kg/s) | 132.89 | 132.47 | -0.32 |
| LP steam (kg/s) | 14.26 | 14.62 | +2.5 |
| Total steam (kg/s) | 147.15 | 147.08 | -0.04 |
| Compressor work (kJ/kg gas) | 466.22 | 467.62 | +0.30 |
| GT work (kJ/kg gas) | 815.84 | 816.45 | +0.07 |
| GT net work (kJ/kg gas) | 349.62 | 348.82 | -0.23 |
| Steam cycle net work (kJ/kg gas) | 191.49 | 190.28 | -0.63 |
| Total net work (kJ/kg gas) | 541.11 | 539.12 | -0.37 |
| Heat input (MW) | 814.86 | 815.55 | +0.08 |
| Thermal efficiency (%) | 56.35 | 56.30 | -0.09 |
| Plant efficiency (%) | 55.22 | 55.18 | -0.07 |
| Stack temperature (K) | 362.41 | 363.17 | +0.21 |

## 6. Reading the differences (tentative)
- Most gaps are below 0.4 %. They seem consistent with the manual model using ideal-gas Table A-17 air at 298 K, while DWSIM uses PR air at 298.15 K.
- The LP steam flow shows the largest gap (+2.5 %). LP steam is only about 10 % of the total, and its flow depends on the LP pinch (G4b), so a 0.17 K shift in G4b, or the small enthalpy differences above, probably moves it noticeably. The total steam flow still agrees within 0.04 %.
- Pinches in DWSIM: G4a = 594.17 K (target 594.15 K), G4b = 463.05 K (target 463.03 K).

## 7. Limitations
- Two flowsheets, coupled by hand-copied duties (see section 1). Changing one flowsheet requires re-copying the duties.
- Fuel is modelled as heat addition to air (Heater to 1573.15 K), as in the manual model.
