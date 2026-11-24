---
type: reference
area: Power Plant Engineering
topic: Units and Conversions
subtopic:
  - SI and English units
  - Boiler horsepower
  - Latent heat constants
source: Companion to Steam Power Plant Components and Performance pack
status: reference
board-subject: PIPE
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
---

# Steam Power Plant: Units and Conversion Reference

This is a lookup reference, not a lesson — it collects every unit that appears in the *Steam Power Plant Components and Performance* reading pack, in both SI and English (US customary) form, plus the commonly paired units a board problem might substitute in. Where the reading pack commits to one specific constant (the 2257 kJ/kg latent heat, the 35,322 kJ/hr boiler horsepower, the 584 kcal/kg used in the loss formulas), that exact figure is restated here in the other unit systems so a problem posed in English units can be worked without hunting for a second source.

Values are given to four to five significant figures, more than a board problem ever needs, so that chained conversions don't accumulate rounding error. Round to whatever the problem's own data justifies.

---

## 1. Temperature

$$°F = 1.8(°C) + 32 \qquad °C = \frac{°F - 32}{1.8} \qquad K = °C + 273.15 \qquad °R = °F + 459.67$$

| Reference point | °C | °F | K | °R |
|---|---|---|---|---|
| Absolute zero | −273.15 | −459.67 | 0 | 0 |
| Ice point | 0 | 32 | 273.15 | 491.67 |
| Steam point (1 atm) | 100 | 212 | 373.15 | 671.67 |

**A temperature *difference* converts by scale factor only, with no offset:** $\Delta T(°F) = 1.8 \times \Delta T(°C)$, and $\Delta T(K) = \Delta T(°C)$. This is the fact that makes specific-heat conversions in Section 5 work cleanly — a specific heat is energy per unit mass *per degree*, and the offset in the point conversion formulas above never enters into it.

---

## 2. Pressure

| | kPa | MPa | bar | atm | kgf/cm² | psi | mmHg |
|---|---|---|---|---|---|---|---|
| **1 atm =** | 101.325 | 0.101325 | 1.01325 | 1 | 1.03323 | 14.6959 | 760 |
| **1 kgf/cm² =** | 98.0665 | 0.0980665 | 0.980665 | 0.967841 | 1 | 14.2233 | 735.56 |
| **1 bar =** | 100 | 0.1 | 1 | 0.986923 | 1.01972 | 14.5038 | 750.06 |
| **1 psi =** | 6.89476 | 0.00689476 | 0.0689476 | 0.068046 | 0.070307 | 1 | 51.715 |

**This pack's critical-pressure figure.** 22.1 MPa = 22,100 kPa = 218.1 atm = 225.4 kgf/cm² = 3205.3 psi.

**Gauge versus absolute, the board's favorite trap.** $p_{abs} = p_{gauge} + p_{atm}$, always in the same pressure unit. Example 4 in the reading pack quotes steam pressure as 43 kgf/cm² *gauge* — converting to absolute first means $43 + 1.033 = 44.03$ kgf/cm² abs $= 4318$ kPa abs, before any steam-table lookup.

---

## 3. Energy

| | kJ | kcal (thermochemical) | Btu (IT) | kWh | ft·lbf |
|---|---|---|---|---|---|
| **1 kJ =** | 1 | 0.239006 | 0.947817 | 0.000277778 | 737.562 |
| **1 kcal =** | 4.184 | 1 | 3.96566 | 0.00116222 | 3086.4 |
| **1 Btu =** | 1.05506 | 0.251996 | 1 | 0.000293071 | 778.169 |
| **1 kWh =** | 3600 | 860.421 | 3412.14 | 1 | 2,655,224 |

**A calorie is not always the same calorie.** The reading pack uses the *thermochemical* calorie, 1 kcal = 4.184 kJ, matching Example 3's own conversion step. Some references use the slightly larger *International Table* calorie, 1 kcal = 4.1868 kJ. The two agree to within 0.07 %, immaterial for a board answer, but pick one and hold it for the length of a single problem — do not average or switch mid-calculation.

---

## 4. Power

| | kW | hp (mechanical) | Btu/hr | kcal/hr |
|---|---|---|---|---|
| **1 kW =** | 1 | 1.34102 | 3412.14 | 859.845 |
| **1 hp =** | 0.745700 | 1 | 2544.43 | 641.187 |
| **1 Btu/hr =** | 0.000293071 | 0.000393015 | 1 | 0.251996 |

**Boiler horsepower is a different unit from mechanical horsepower, despite the shared name.** It is defined as the rate of evaporating 34.5 lb of water per hour "from and at 212 °F" — a boiler-rating convention, not a unit of mechanical work.

$$1\ \text{Boiler HP} = 35{,}322\ \text{kJ/hr} \approx 33{,}480\ \text{Btu/hr} \approx 9.81\ \text{kW} \approx 13.16\ \text{mechanical hp}$$

The 33,480 Btu/hr figure is sometimes quoted as 33,475 or 33,479 in other references, depending on which tabulated value of $h_{fg}$ at 212 °F the source used to fix the definition; the difference is below 0.02 % and never worth chasing further. Notice that 1 Boiler HP converts to roughly 13.16 *mechanical* horsepower — a boiler rated at "50 boiler horsepower" is not comparable to a 50 hp motor.

**The rated-boiler-horsepower sizing constants, in both unit systems.** The reading pack's Day 3 gives these as heating surface divided by a constant, in m²:

$$\text{Rated Bo.HP} = \frac{HS\ [\text{m}^2]}{0.91}\ (\text{water tube}) = \frac{HS\ [\text{ft}^2]}{9.795}\ (\text{water tube})$$
$$\text{Rated Bo.HP} = \frac{HS\ [\text{m}^2]}{1.1}\ (\text{fire tube}) = \frac{HS\ [\text{ft}^2]}{11.84}\ (\text{fire tube})$$

using $1\ \text{m}^2 = 10.7639\ \text{ft}^2$. Some English-unit boiler codes independently quote a rounded figure of 10 ft² per boiler horsepower for water-tube units rather than 9.795; if a problem is posed entirely in English units and states its own ft²-per-hp figure, use the problem's stated figure rather than this back-converted one.

---

## 5. Specific heat and specific energy (mass basis)

**Specific heat (energy per unit mass per degree).** The identity worth memorizing outright:

$$1\ \frac{\text{kcal}}{\text{kg}\cdot°\text{C}} = 1\ \frac{\text{Btu}}{\text{lb}\cdot°\text{F}} \approx 4.187\ \frac{\text{kJ}}{\text{kg}\cdot°\text{C}}$$

This holds because both the kcal and the Btu were originally *defined* as the energy to raise their respective unit mass of water by their respective one-degree increment — the specific heat of water was set to exactly 1 in both older unit systems by construction, which is why the conversion factor between kcal/kg·°C and Btu/lb·°F is exactly 1 rather than some awkward number.

| Quantity (this pack) | kJ/kg·°C | Btu/lb·°F | kcal/kg·°C |
|---|---|---|---|
| Specific heat of liquid water | 4.187 | 1.000 | 1.000 |
| $C_p$ of dry flue gas (used in $L_1$) | 0.9627 | 0.230 | 0.230 |
| $C_p$ of superheated steam (used in $L_2$–$L_4$) | 1.883 | 0.450 | 0.450 |

**Specific energy (energy per unit mass, no temperature attached — enthalpy, latent heat, heating value).** This is a plain mass-and-energy conversion, and it is *not* the same factor as the specific-heat identity above:

$$1\ \frac{\text{kJ}}{\text{kg}} = 0.42992\ \frac{\text{Btu}}{\text{lb}} = 0.23901\ \frac{\text{kcal}}{\text{kg}} \qquad 1\ \frac{\text{kcal}}{\text{kg}} = 4.184\ \frac{\text{kJ}}{\text{kg}} = 1.800\ \frac{\text{Btu}}{\text{lb}}$$

| Quantity (this pack) | kJ/kg | Btu/lb | kcal/kg |
|---|---|---|---|
| Latent heat of vaporization at 100 °C / 212 °F | 2257 | 970.3 | 539.4 |
| Latent heat used in the $L_2$/$L_3$ loss formulas | 2443.5 | 1051.2 | 584 |

The two latent-heat rows are the same physical property — water's heat of vaporization near 100 °C — quoted from two different reference conventions, restated in the reading pack's own error register. Use whichever row the formula you are in calls for; do not average them.

---

## 6. Mass and mass flow rate

| | kg | lb | metric ton (tonne) |
|---|---|---|---|
| **1 kg =** | 1 | 2.20462 | 0.001 |
| **1 lb =** | 0.453592 | 1 | 0.000453592 |
| **1 tonne =** | 1000 | 2204.62 | 1 |

$1\ \text{tonne} = 1.10231$ short tons (US, 2000 lb) $= 0.984207$ long tons (UK, 2240 lb). A mass flow rate converts by the same factor as the mass itself: $1\ \text{kg/hr} = 2.20462\ \text{lb/hr}$.

---

## 7. Length, area, and volume

| | m | ft | in |
|---|---|---|---|
| **1 m =** | 1 | 3.28084 | 39.3701 |
| **1 ft =** | 0.3048 | 1 | 12 |

| | m² | ft² |
|---|---|---|
| **1 m² =** | 1 | 10.7639 |
| **1 ft² =** | 0.092903 | 1 |

| | m³ | ft³ | US gal | L |
|---|---|---|---|---|
| **1 m³ =** | 1 | 35.3147 | 264.172 | 1000 |
| **1 ft³ =** | 0.0283168 | 1 | 7.48052 | 28.3168 |

$1\ \text{US gal} = 3.78541$ L; $1$ imperial gal $= 4.54609$ L $= 1.20095$ US gal.

**This pack's heating-surface figure.** $HS = 153.4\ \text{m}^2$ in Example 1 converts to $153.4 \times 10.7639 = 1651.2\ \text{ft}^2$.

---

## 8. Density and specific volume

| | kg/m³ | lb/ft³ |
|---|---|---|
| **1 kg/m³ =** | 1 | 0.062428 |
| **1 lb/ft³ =** | 16.0185 | 1 |

Specific volume is the reciprocal quantity and inverts the same factor: $1\ \text{m}^3/\text{kg} = 16.0185\ \text{ft}^3/\text{lb}$; $1\ \text{ft}^3/\text{lb} = 0.062428\ \text{m}^3/\text{kg}$.

---

## 9. Velocity

| | m/s | ft/s | mph | km/h |
|---|---|---|---|---|
| **1 m/s =** | 1 | 3.28084 | 2.23694 | 3.6 |
| **1 ft/s =** | 0.3048 | 1 | 0.681818 | 1.09728 |
| **1 mph =** | 0.44704 | 1.46667 | 1 | 1.60934 |

**Where this shows up in the pack.** The $L_6$ radiation-and-convection loss formula in Day 4 takes wind velocity $V_m$ in m/s directly; a problem quoting wind speed in mph needs the conversion above before it goes into that formula.

---

## 10. This pack's constants, side by side in both systems

| Quantity | SI | English |
|---|---|---|
| Latent heat of vaporization at 100 °C / 212 °F | 2257 kJ/kg | 970.3 Btu/lb |
| Latent heat used in $L_2$/$L_3$ loss formulas | 2443.5 kJ/kg (584 kcal/kg) | 1051.2 Btu/lb |
| 1 boiler horsepower | 35,322 kJ/hr = 9.81 kW | 33,480 Btu/hr |
| Rated Bo.HP, water tube | $HS\,[\text{m}^2]/0.91$ | $HS\,[\text{ft}^2]/9.795$ |
| Rated Bo.HP, fire tube | $HS\,[\text{m}^2]/1.1$ | $HS\,[\text{ft}^2]/11.84$ |
| Specific heat of liquid water | 4.187 kJ/kg·°C | 1.000 Btu/lb·°F |
| $C_p$ of dry flue gas | 0.9627 kJ/kg·°C | 0.230 Btu/lb·°F |
| $C_p$ of superheated steam (loss formulas) | 1.883 kJ/kg·°C | 0.450 Btu/lb·°F |
| Critical pressure of water | 22.1 MPa | 3205.3 psi |
| Air composition by mass | 77 % N₂, 23 % O₂ | (dimensionless, no conversion) |

---

## 11. Conversion traps worth remembering

**Boiler horsepower is not mechanical horsepower.** A boiler-hp figure converts to about 13.16 mechanical hp — never treat the two as numerically interchangeable just because both are called "horsepower."

**A specific-heat conversion and a specific-energy conversion use different factors, and it is easy to reach for the wrong one.** $1\ \text{kcal/kg·°C} = 1\ \text{Btu/lb·°F}$ — a clean identity, because both units were defined against the same "one degree, one unit mass of water" reference. Plain specific energy, with no degree attached, converts by a different factor entirely: $1\ \text{kcal/kg} = 1.8\ \text{Btu/lb}$. Mixing these two up — applying the 1.8 factor to a specific heat, or the 1-to-1 identity to a latent heat — is a quiet way to be off by 80 % on one term of a calculation. Neither conversion ever involves the $+32$ offset from the temperature-point formula in Section 1; that formula is for temperature points only, never for a temperature difference or a specific heat.

**Gauge and absolute pressure never share a table lookup.** Convert to absolute before entering a steam table, in whichever pressure unit the table uses.

**Two "latent heat of vaporization near 100 °C" figures circulate in this pack** — 2257 kJ/kg (used for $FE$ and equivalent evaporation in Day 3) and 584 kcal/kg = 2443.5 kJ/kg (used inside the $L_2$/$L_3$ loss formulas in Day 4). They are the same physical property under two different reference conventions; use the one the formula in front of you specifies.

**Two calorie definitions circulate in general reference material** — the thermochemical calorie (4.184 kJ) used throughout this pack, and the International Table calorie (4.1868 kJ) used in some other sources. The 0.07 % difference will not change a board answer, but stay with one inside a single problem.
