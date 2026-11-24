---
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

# Case 4 Intercooled, Reheated, Regenerative Brayton: Phase 3 (DWSIM) Results and Phase 4 Comparison

## 1. Model built
One DWSIM flowsheet (`Case4_Intercooled_Reheat_Regen_Brayton_PR.dwxmz`), Peng-Robinson, Air only. Solved with 0 errors.

Layout: S1 > LPC > S2 > IC > S3 > HPC > S4 > REGC > S5 > CC > S6 > HPT > S7 > RH > S8 > LPT > S9 > REGH > S10.

| Unit | Setting |
|---|---|
| LPC | outlet 405.3 kPa, eta 82 % |
| IC | outlet 308.15 K |
| HPC | outlet 1621.2 kPa, eta 82 % |
| REGC (cold side) | outlet 990.91 K (chosen so that epsilon = 80.0 %) |
| CC | outlet 1473.15 K |
| HPT | outlet 400 kPa, eta 87 % |
| RH | outlet 1473.15 K |
| LPT | outlet 101.325 kPa, eta 87 % |
| REGH (hot side) | heat removed set equal to the REGC duty |

Regenerator: it is modelled as a Heater (cold side) and a Cooler (hot side) with equal duty, not as one heat exchanger, because the loop S5 > ... > S9 makes a single exchanger hard to converge in DWSIM. The cold outlet temperature was tuned (992.01 K from the manual gave epsilon = 80.19 %, 990.91 K gives 80.005 %). Because of this, T5 differs slightly from the manual by design.

Sizing: mass flow 295.93 kg/s gives net mechanical 150.00 MW (149,999.8 kW).

Source check: the handwritten pages (pages 3 to 14 of GROUP_4_PPE_1.pdf) match the state point table used here (h1 = 298.15, h2 = 475.48, T2 = 473.16 K, etc.).

## 2. Power and duty balance (DWSIM, 295.93 kg/s)
| Item | kW |
|---|---|
| LPC | 52,533.3 |
| HPC | 54,302.8 |
| HPT | 129,531.3 |
| LPT | 127,304.6 |
| Net mechanical | 149,999.8 |
| Net electrical (x 0.98) | 146,999.8 |
| Combustor | 167,810.6 |
| Reheater | 129,275.9 |
| Heat input total | 297,086.5 |
| Regenerator duty | 161,057.6 |
| Intercooler | 49,802.8 |
| Exhaust loss (S10 to S1) | 97,284 |

Energy balance: 150,000 + 97,284 + 49,803 = 297,087 kW, which matches Q_in.

## 3. State point comparison
DWSIM PR enthalpies use a different reference, so enthalpies are compared as h - h1 (manual h1 = 298.15 kJ/kg, DWSIM h1 = -0.289 kJ/kg).

| State | Parameter | Manual | DWSIM | % Diff |
|---|---|---|---|---|
| 2 | T (K) | 473.16 | 473.71 | +0.12 |
| 2 | h - h1 (kJ/kg) | 177.33 | 177.52 | +0.11 |
| 3 | T (K) | 308.00 | 308.15 | +0.05 |
| 3 | h - h1 (kJ/kg) | 10.08 | 9.23 | -8.4 |
| 4 | T (K) | 488.71 | 489.48 | +0.16 |
| 4 | h - h1 (kJ/kg) | 193.27 | 192.73 | -0.28 |
| 5 | T (K) | 992.01 | 990.91 | -0.11 |
| 5 | h - h1 (kJ/kg) | 738.78 | 736.97 | -0.24 |
| 6 | T (K) | 1473.00 | 1473.15 | +0.01 |
| 6 | h - h1 (kJ/kg) | 1305.18 | 1304.03 | -0.09 |
| 7 | T (K) | 1104.65 | 1104.13 | -0.05 |
| 7 | h - h1 (kJ/kg) | 868.31 | 866.32 | -0.23 |
| 8 | T (K) | 1473.00 | 1473.15 | +0.01 |
| 8 | h - h1 (kJ/kg) | 1305.18 | 1303.17 | -0.15 |
| 9 | T (K) | 1110.55 | 1110.02 | -0.05 |
| 9 | h - h1 (kJ/kg) | 875.16 | 872.98 | -0.25 |
| 10 | T (K) | 619.74 | 618.91 | -0.13 |
| 10 | h - h1 (kJ/kg) | 329.65 | 328.74 | -0.28 |

The -8.4 % at state 3 is a small number (about 10 kJ/kg) being compared, so a 0.85 kJ/kg offset looks large in percent. It is probably the difference between table air (T1 = 298 K, h1 = 298.15) and PR air at 298.15 K.

## 4. Overall performance
| Parameter | Manual | DWSIM | % Diff |
|---|---|---|---|
| Mass flow (kg/s) | 296.21 | 295.93 | -0.09 |
| Compressor work (kJ/kg) | 360.49 | 361.02 | +0.15 |
| Turbine work (kJ/kg) | 866.89 | 867.89 | +0.12 |
| Net work (kJ/kg) | 506.40 | 506.88 | +0.09 |
| Back work ratio (%) | 41.58 | 41.60 | +0.05 |
| Combustor heat (kJ/kg) | 566.40 | 567.06 | +0.12 |
| Reheat heat (kJ/kg) | 436.87 | 436.85 | 0.00 |
| Total heat input (kJ/kg) | 1003.27 | 1003.91 | +0.06 |
| Regenerator duty (kJ/kg) | 545.51 | 544.24 | -0.23 |
| Regenerator effectiveness (%) | 80.00 | 80.005 | +0.01 |
| Intercooler (kJ/kg) | 167.25 | 168.29 | +0.62 |
| Exhaust loss (kJ/kg) | 329.65 | 328.74 | -0.28 |
| Heat input (MW) | 297.18 | 297.09 | -0.03 |
| Net mechanical (MW) | 150.00 | 150.00 | 0.00 |
| Net electrical (MW) | 147.00 | 147.00 | 0.00 |
| Thermal efficiency (%) | 50.48 | 50.49 | +0.02 |
| Plant efficiency (%) | 49.46 | 49.48 | +0.04 |

## 5. Reading the differences (tentative)
- Everything agrees within about 0.3 %, apart from the intercooler duty (+0.6 %) and the small-value state 3 enthalpy.
- The gaps seem consistent with PR air at 298.15 K versus the ideal-gas air table at 298 K. This was not tested separately.
- The reheat pressure is 400 kPa as in the manual, while the LPC exit is 405.3 kPa (4:1), so the manual and DWSIM share that small mismatch.

## 6. Limitations
- Regenerator is a Heater/Cooler pair with matched duty (see section 1).
- Fuel is modelled as heat addition to air, as in the manual model.
