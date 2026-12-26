---
type: drill-set
generated: drill_to_md
drill: melaw-philippine-mechanical-code
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: ME Laws, Ethics, Codes and Standards
semester: 4th Year - 2nd Semester
topic: "Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003)"
companion: "[[Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003) - Reviewer]]"
tags:
  - drill
---
# Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003) - Reviewer]].

## Formulas from memory

> [!question]- PMC1F1. ANSI B29.1 / PMEC standard measuring load $F_m$ for single-strand roller chain (with pitch $p$ in inches)
> $$F_m = \max(18\text{ lb},\; 125\,p^2\text{ lb})$$ with a minimum floor of $18\text{ lb}$ ($\approx 8.2\text{ kg}$) and $p$ in inches.

> [!question]- PMC1F2. ANSI B29.1 / PMEC minimum ultimate tensile strength ($\text{UTS}_{\text{single}}$) of standard single-strand roller chain
> $$\text{UTS}_{\text{single}} = 12{,}500\,p^2\text{ lb}$$ where $p$ is the roller-chain pitch in inches.

> [!question]- PMC1F3. Maximum allowable overlength $\Delta L_{\max}$ for a new roller chain of nominal length $L$ (in meters) under PMEC
> $$\Delta L_{\max} = (0.99\text{ mm/m})\,L$$ (equivalent to $\frac{1}{84}\text{ in/ft}$, or about $0.1\%$).

> [!question]- PMC1F4. Guyed steel stack anchor radius $r$ and straight-line guy-wire length $L$ for attachment height $h$ and angle $\theta$ from vertical
> $$r = h\tan\theta, \qquad L = \frac{h}{\cos\theta}$$ with the PMEC typical guy-wire angle $\theta = 45^\circ$ (range $45^\circ$ to $60^\circ$).

> [!question]- PMC1F5. PMEC / DOLE Rule 1160 hydrostatic test pressure and maximum safety-valve accumulation pressure for a power boiler
> $$P_{\text{test, PMEC}} = 1.5 \times \text{MAWP}, \qquad P_{\text{accum, max}} = 1.06 \times \text{MAWP}$$ (6% max rise above MAWP at full fire). Modern ASME Section VIII Div. 1 unfired vessels use $1.3 \times \text{MAWP} \times (S_{\text{test}}/S_{\text{design}})$.

> [!question]- PMC1F6. DAO 2000-81 conversion from wet actual stack concentration $C_{\text{wet,act}}$ (mg/acm) to dry normal concentration $C_{\text{dry,N}}$ (mg/Ncm)
> $$C_{\text{dry,N}} = C_{\text{wet,act}}\left(\frac{1}{1 - B_{ws}}\right)\left(\frac{P_n}{P_s}\right)\left(\frac{T_s}{T_n}\right)$$ with $T_n = 298.15\text{ K}$ ($25^\circ\text{C}$), $P_n = 101.325\text{ kPa}$, $T_s$ in K, $P_s$ in kPa abs, and $B_{ws}$ as water-vapor volume fraction.

> [!question]- PMC1F7. Reference oxygen correction formula $C_{\text{ref}}$ for dry-normal flue gas concentration (to defeat excess-air dilution)
> $$C_{\text{ref}} = C_{\text{dry,N}}\left(\frac{20.9 - \text{O}_{2,\text{ref}}}{20.9 - \text{O}_{2,\text{meas}}}\right)$$ with $\text{O}_2$ percentages on a dry volume basis (typically $\text{O}_{2,\text{ref}} = 7\%$ for solid/liquid fuels).

> [!question]- PMC1F8. Thermal plume mixed river temperature $T_{\text{mix}}$ and maximum allowable discharge temperature $T_{e,\max}$ under DAO 2016-08
> $$T_{\text{mix}} = \frac{Q_r T_r + Q_e T_e}{Q_r + Q_e}, \qquad T_{e,\max} = T_r + \Delta T_{\max}\left(\frac{Q_r + Q_e}{Q_e}\right)$$ with DAO 2016-08 ceiling $\Delta T = T_{\text{mix}} - T_r \le 3.0^\circ\text{C}$.

> [!question]- PMC1F9. STP $\text{BOD}_5$ removal efficiency $\eta_{\text{BOD}}$ and daily pollutant mass load $\dot{m}_{\text{BOD}}$ (in kg/day)
> $$\eta_{\text{BOD}} = \frac{\text{BOD}_{\text{in}} - \text{BOD}_{\text{out}}}{\text{BOD}_{\text{in}}} \times 100\%, \qquad \dot{m}_{\text{BOD}} = \frac{C_{\text{BOD}}\,Q_{\text{day}}}{1000}$$ where $C_{\text{BOD}}$ is in mg/L ($= \text{g/m}^3$) and $Q_{\text{day}}$ is in $\text{m}^3/\text{day}$.

> [!question]- PMC1F10. RA 9003 solid-waste diversion rate ($\text{DR}$) formula and statutory minimum target
> $$\text{DR} = \frac{m_{\text{composted}} + m_{\text{recycled}} + m_{\text{reused}}}{m_{\text{SW,total}}} \times 100\% \ge 25\%$$ (RA 9003 Sec. 20), excluding all RA 6969 hazardous wastes from both numerator and denominator.


## Problems with fresh numbers

### PMC1P1

A newly delivered 3.00 m length of standard single-strand ANSI roller chain with pitch $p = 1.500$ in is inspected on the bench under PMEC / ANSI B29.1 rules.

> [!question]- Part 1. Find the standard measuring load $F_m$ in lb and in kg.
> **Hint**
>
> $F_m = \max(18,\; 125 p^2)\text{ lb}$, then multiply by $0.453592\text{ kg/lb}$.
>
> **Work**
>
> $F_m = \max(18,\; 125(1.500)^2) = 281.25\text{ lb}$; $F_{m,\text{kg}} = (281.25)(0.453592) = 127.57\text{ kg}$.
>
> **Answer:** $Fm (lb) = 281.25$ lb; $Fm (kg) = 127.57$ kg

> [!question]- Part 2. Find the minimum ultimate tensile strength ($\text{UTS}$) in lb and the maximum allowable overlength $\Delta L_{\max}$ in mm.
> **Hint**
>
> $\text{UTS} = 12{,}500 p^2\text{ lb}$ and $\Delta L_{\max} = 0.99 L\text{ mm}$.
>
> **Work**
>
> $\text{UTS} = 12{,}500(1.500)^2 = 28,125.0\text{ lb}$; $\Delta L_{\max} = (0.99)(3.00) = 2.970\text{ mm}$.
>
> **Answer:** $UTS = 28,125.0$ lb; $dL_max = 2.970$ mm

### PMC1P2

A newly fabricated fire-tube steam boiler has a stamped Maximum Allowable Working Pressure ($\text{MAWP}$) of 2.70 MPag (well above the $1.055\text{ kg/cm}^2\text{g}$ power-boiler threshold).

> [!question]- Part 1. Convert the MAWP to $\text{kg/cm}^2\text{g}$ (using $1\text{ kg/cm}^2 = 98.0665\text{ kPa}$).
> **Hint**
>
> $\text{MAWP}_{\text{kg/cm}^2} = (\text{MAWP} \times 1000)/98.0665$.
>
> **Work**
>
> $\text{MAWP}_{\text{kg/cm}^2} = 2,700 / 98.0665 = 27.53\text{ kg/cm}^2\text{g}$.
>
> **Answer:** $MAWP = 27.53$ kg/cm^2g

> [!question]- Part 2. Find the governing PMEC / DOLE Rule 1160 hydrostatic test pressure and the modern ASME Section VIII Div. 1 comparison test pressure (at ambient stress ratio $1.0$), both in MPag.
> **Hint**
>
> PMEC / DOLE Rule 1160 uses $1.5 \times \text{MAWP}$; modern ASME VIII-1 uses $1.3 \times \text{MAWP}$.
>
> **Work**
>
> $P_{\text{test, PMEC}} = 1.5(2.70) = 4.05\text{ MPag}$; $P_{\text{test, ASME VIII-1}} = 1.3(2.70) = 3.51\text{ MPag}$.
>
> **Answer:** $P_test (PMEC) = 4.050$ MPag; $P_test (ASME VIII-1) = 3.510$ MPag

> [!question]- Part 3. Find the maximum permitted boiler pressure during full-fire safety-valve accumulation ($6\%$ limit) in MPag.
> **Hint**
>
> $P_{\text{accum, max}} = 1.06 \times \text{MAWP}$.
>
> **Work**
>
> $P_{\text{accum, max}} = 1.06(2.70) = 2.862\text{ MPag}$.
>
> **Answer:** $P_accum,max = 2.862$ MPag

### PMC1P3

Stack sampling on a new oil-fired industrial boiler measures particulate matter $C_{\text{wet,act}} = 100$ mg/acm at $t_s = 140^\circ\text{C}$, $P_s = 99.0$ kPa abs, moisture $B_{ws} = 10.0\%$ by volume, and dry flue oxygen $\text{O}_{2,\text{meas}} = 9.0\%$. Assume an exceedance persists for 29 days.

> [!question]- Part 1. Convert the measured particulate concentration to dry normal conditions ($25^\circ\text{C}$, $101.325\text{ kPa}$) in mg/Ncm.
> **Hint**
>
> $C_{\text{dry,N}} = C_{\text{wet,act}} [1/(1-B_{ws})](101.325/P_s)[(t_s+273.15)/298.15]$.
>
> **Work**
>
> $T_s = 413.15\text{ K}$, $K_{\text{dry,N}} = 1.5758$, so $C_{\text{dry,N}} = (100)(1.5758) = 157.6\text{ mg/Ncm}$.
>
> **Answer:** $C_dry,N = 157.6$ mg/Ncm

> [!question]- Part 2. Correct $C_{\text{dry,N}}$ to a $7.0\%\text{ O}_2$ reference basis in mg/Ncm.
> **Hint**
>
> $C_{\text{ref}} = C_{\text{dry,N}}(20.9 - 7.0)/(20.9 - \text{O}_{2,\text{meas}})$.
>
> **Work**
>
> $K_{\text{O}_2} = 13.9 / (20.9 - 9.0) = 1.1681$, so $C_{\text{ref}} = (157.6)(1.1681) = 184.1\text{ mg/Ncm}$.
>
> **Answer:** $C_ref (7% O2) = 184.1$ mg/Ncm

> [!question]- Part 3. Compute the minimum and maximum statutory PAB administrative fines (in PHP) for 29 days of violation under RA 8749 Section 45.
> **Hint**
>
> RA 8749 Sec. 45 imposes PHP 10,000 to PHP 100,000 per day of violation.
>
> **Work**
>
> $\text{Fine}_{\min} = 10{,}000(29) = 290,000\text{ PHP}$; $\text{Fine}_{\max} = 100{,}000(29) = 2,900,000\text{ PHP}$.
>
> **Answer:** $Min Fine = 290,000$ PHP; $Max Fine = 2,900,000$ PHP

### PMC1P4

A manufacturing plant discharges cooling-tower blowdown at $Q_e = 0.18\text{ m}^3/\text{s}$ and $T_e = 42.0^\circ\text{C}$ into a Class C river flowing at $Q_r = 2.10\text{ m}^3/\text{s}$ and $T_r = 29.5^\circ\text{C}$. Assume complete mixing and constant $\rho$ and $c_p$.

> [!question]- Part 1. Find the mixed downstream river temperature $T_{\text{mix}}$ and the temperature rise $\Delta T$ in $^\circ\text{C}$.
> **Hint**
>
> $T_{\text{mix}} = (Q_r T_r + Q_e T_e)/(Q_r + Q_e)$ and $\Delta T = T_{\text{mix}} - T_r$.
>
> **Work**
>
> $T_{\text{mix}} = [(2.10)(29.5) + (0.18)(42.0)] / (2.10 + 0.18) = 30.49^\circ\text{C}$; $\Delta T = 30.49 - 29.5 = 0.99^\circ\text{C}$.
>
> **Answer:** $T_mix = 30.49$ deg C; $dT = 0.9868$ deg C

> [!question]- Part 2. Find the maximum allowable blowdown temperature $T_{e,\max}$ (in $^\circ\text{C}$) that just meets the DAO 2016-08 thermal rise ceiling ($\Delta T_{\max} = 3.0^\circ\text{C}$).
> **Hint**
>
> $T_{e,\max} = T_r + 3.0(Q_r + Q_e)/Q_e$.
>
> **Work**
>
> $T_{e,\max} = 29.5 + 3.0(2.10 + 0.18)/(0.18) = 67.5^\circ\text{C}$.
>
> **Answer:** $T_e,max = 67.50$ deg C

### PMC1P5

A plant Sewage Treatment Plant (STP) receives $Q_{\text{day}} = 120\text{ m}^3/\text{day}$ of raw wastewater with influent $\text{BOD}_{\text{in}} = 510$ mg/L.

> [!question]- Part 1. Compute the minimum $\text{BOD}_5$ removal efficiency (in %) required to meet DAO 2016-08 Class C ($50\text{ mg/L}$) and Class B ($30\text{ mg/L}$) effluent limits.
> **Hint**
>
> $\eta = (\text{BOD}_{\text{in}} - \text{BOD}_{\text{out}})/\text{BOD}_{\text{in}} \times 100\%$.
>
> **Work**
>
> $\eta_{\text{Class C}} = (510 - 50)/510 \times 100 = 90.20\%$; $\eta_{\text{Class B}} = (510 - 30)/510 \times 100 = 94.12\%$.
>
> **Answer:** $eta (Class C) = 90.20$ %; $eta (Class B) = 94.12$ %

> [!question]- Part 2. Find the daily $\text{BOD}_5$ mass load discharged (in kg/day) when operating exactly at the Class C ceiling ($50\text{ mg/L}$).
> **Hint**
>
> $\dot{m}_{\text{BOD}} = C_{\text{BOD}} Q_{\text{day}} / 1000$ since $1\text{ mg/L} = 1\text{ g/m}^3$.
>
> **Work**
>
> $\dot{m}_{\text{BOD}} = (50)(120)/1000 = 6.00\text{ kg/day}$.
>
> **Answer:** $m_dot_BOD = 6.000$ kg/day

### PMC1P6

A mechanical fabrication plant logs monthly waste streams: biodegradable waste $1700$ kg/mo (90% composted), recyclables $1800$ kg/mo (70% recycled), non-recyclable residuals $2400$ kg/mo, used lube oil (I101) $300$ kg/mo, and cotton shop rags soaked with used lube oil $250$ kg/mo.

> [!question]- Part 1. Applying the RA 6969 Mixture Rule, find the total monthly hazardous waste mass in kg/mo.
> **Hint**
>
> Rags soaked with listed used oil become hazardous waste in their entirety.
>
> **Work**
>
> $m_{\text{haz}} = 300 + 250 = 550\text{ kg/mo}$.
>
> **Answer:** $m_haz = 550.0$ kg/mo

> [!question]- Part 2. Compute the total RA 9003 solid waste mass (kg/mo) and the solid-waste diversion rate (%).
> **Hint**
>
> Exclude RA 6969 hazardous waste from $m_{\text{SW,total}}$; $\text{DR} = m_{\text{diverted}} / m_{\text{SW,total}} \times 100\%$.
>
> **Work**
>
> $m_{\text{SW,total}} = 1700 + 1800 + 2400 = 5,900\text{ kg/mo}$; $m_{\text{div}} = 2,790.0\text{ kg/mo}$; $\text{DR} = (2,790.0/5,900)\times 100 = 47.29\%$.
>
> **Answer:** $m_SW,total = 5,900$ kg/mo; $Diversion Rate = 47.29$ %

### PMC1P7

A guyed steel boiler stack has its guy wires attached at height $h = 18$ m above the ground, set at an angle $\theta = 45^\circ$ from the vertical stack (within the PMEC $45^\circ$ to $60^\circ$ range).

> [!question]- Part 1. Find the horizontal distance $r$ from the stack base to each concrete anchor block and the straight-line length $L$ of each guy wire (in meters).
> **Hint**
>
> $r = h\tan\theta$ and $L = h / \cos\theta$.
>
> **Work**
>
> $r = (18)\tan(45^\circ) = 18.00\text{ m}$; $L = (18)/\cos(45^\circ) = 25.46\text{ m}$.
>
> **Answer:** $Anchor radius r = 18.00$ m; $Wire length L = 25.46$ m


## Terms

> [!question]- PMC1T1. Referral code (PD 1096)
> A specialized technical code (such as the PMEC / PSME Code) formally referenced by the National Building Code of the Philippines so compliance is legally required for Building Permits and Certificates of Occupancy.

> [!question]- PMC1T2. Point of operation vs. Danger zone (PMEC)
> Point of operation is where mechanical work (cutting, punching, shearing, forming) is performed on the stock; danger zone is the broader area near it where personnel or non-workpiece materials can contact moving parts.

> [!question]- PMC1T3. Tail rod (PMEC machine definition)
> The extension of a piston rod passing through a stuffing box into the outside area of an engine, compressor, or pump cylinder.

> [!question]- PMC1T4. Sprocket Types A, B, and C (PMEC / ANSI)
> Type A has no hub (flat plate); Type B has one hub (on one side); Type C has two hubs (one on each side).

> [!question]- PMC1T5. Elevator bumper vs. buffer (PMEC)
> Both stop a descending car or counterweight past its lowest travel limit: a bumper is a solid rubber or spring stop for low-speed elevators ($\le 50\text{ fpm}$), while a buffer (oil or spring) absorbs and dissipates kinetic energy smoothly on higher-speed cars ($> 50\text{ fpm}$).

> [!question]- PMC1T6. Power boiler vs. Low-pressure heating boiler (PMEC / DOLE Rule 1160)
> A power boiler generates steam or vapor above $1.055\text{ kg/cm}^2\text{g}$ ($15\text{ psig}$ / $103.5\text{ kPag}$); a heating boiler operates at steam $\le 1.055\text{ kg/cm}^2\text{g}$ or hot water $\le 11.2\text{ kg/cm}^2\text{g}$ and $\le 121^\circ\text{C}$.

> [!question]- PMC1T7. Normal cubic meter (Ncm) under DAO 2000-81
> One cubic meter of dry flue gas referenced to standard Philippine environmental conditions: $T_n = 25^\circ\text{C}$ ($298.15\text{ K}$) and $P_n = 101.325\text{ kPa}$ ($1\text{ atm}$).

> [!question]- PMC1T8. Strong wastewater under DAO 2016-08 Table 10
> Industrial wastewater with raw influent $\text{BOD}_5 \ge 3000\text{ mg/L}$ discharging to Class C, D, SC, or SD waters, which receives tiered $\text{BOD}_5$ effluent ceilings while non-BOD parameters remain under Table 9.

> [!question]- PMC1T9. Mixture rule vs. Derived-From rule (RA 6969)
> Mixture rule: ordinary solid waste mixed with a listed hazardous waste becomes hazardous waste in its entirety. Derived-From rule: any residue from treating, storing, or disposing of a listed hazardous waste (such as ash or sludge) remains hazardous waste unless formally delisted.

> [!question]- PMC1T10. Vitrification vs. Bioventing
> Vitrification melts hazardous incinerator ash at high temperature into an inert glass-like matrix to lock heavy metals against leaching; bioventing is an in-situ remediation method that forces or draws air through undisturbed subsurface soil to oxygenate native microbes.


## Theory check

> [!question]- PMC1C1. State the four key PMEC indoor workshop and machine-guarding dimensions (in mm) and the three rooftop equipment clearances.
> Indoor: ceiling height $\ge 3000\text{ mm}$, mandatory guarding height $\le 2100\text{ mm}$, remote lubricator standoff $\ge 300\text{ mm}$, open guard bottom exemption $\le 100\text{ mm}$. Rooftop: $30\text{ in}$ service clearance, $6\text{ ft}$ drop-edge setback, or $42\text{ in}$ guardrail if setback $< 6\text{ ft}$.

> [!question]- PMC1C2. What are the PMEC permit drawing rules for floor layout scale, sheet aspect ratio, heavy machinery units, and line weights?
> Floor layout scale not less than $1:100$ (legacy PSME 1993 items test $1:200$), ISO 216 width-to-length ratio $1:\sqrt{2}$, heavy machinery dimensioned exclusively in mm, and equipment drawn in heavy lines over light/suppressed building walls.

> [!question]- PMC1C3. What minimum wire-rope factor of safety does PMEC require for a $1500\text{ fpm}$ passenger elevator, and what are the standard crane hand signals for Stop (one-hand) and Hoist (two-hand)?
> Minimum wire-rope FS at $1500\text{ fpm}$ is $11.9$. One-hand Stop: arm extended horizontally, palm down, held rigidly. Two-hand Hoist: both arms held horizontally at sides, fully extended, moved upward and returned.

> [!question]- PMC1C4. Why does diluting stack gas with ambient air fail both legally and mathematically under RA 8749 / DAO 2000-81?
> DAO 2000-81 Rule XXV prohibits diluting or concealing emissions without reducing total pollutant mass, and correcting dry-normal concentration to a reference $\text{O}_2$ level via $(20.9 - \text{O}_{2,\text{ref}})/(20.9 - \text{O}_{2,\text{meas}})$ mathematically cancels the dilution.

> [!question]- PMC1C5. State the DAO 2000-81 NESSSAP limits (mg/Ncm) for a new oil/coal boiler (PM, $\text{SO}_2$, $\text{NO}_x$, CO) and what RA 8749 Section 20 prohibits and exempts.
> New boiler limits: $\text{PM} \le 150$, $\text{SO}_2 \le 700$, $\text{NO}_x \le 1000$, $\text{CO} \le 500\text{ mg/Ncm}$. Section 20 bans incineration of municipal, bio-medical, and hazardous wastes emitting poisonous/toxic fumes, while exempting traditional small-scale community/agricultural burning and crematoria.

> [!question]- PMC1C6. Which six effluent parameters were amended by DAO 2021-19, and what are the DAO 2016-08 Class C limits for $\text{BOD}_5$, COD, TSS, Oil & Grease, pH, and temperature rise?
> DAO 2021-19 amended Ammonia ($\text{NH}_3\text{-N}$), Boron, Copper, Fecal Coliform ($400\text{ MPN/100 mL}$ for Class C), Phosphate, and Sulfate. Class C under DAO 2016-08: $\text{BOD}_5 \le 50$, $\text{COD} \le 100$, $\text{TSS} \le 100$, O&G $\le 5\text{ mg/L}$, pH $6.0$ to $9.5$, and $\Delta T \le 3^\circ\text{C}$.

> [!question]- PMC1C7. Compare the daily PAB administrative fines under RA 8749 Section 45 and RA 9275 Section 28, and state the discharge rule for Class AA / SA waters.
> RA 8749 Sec. 45 imposes PHP 10,000 to 100,000/day; RA 9275 Sec. 28 imposes PHP 10,000 to 200,000/day (and PHP 500,000 to 3,000,000/day plus 6 to 10 years imprisonment for gross violations). Class AA freshwater and Class SA marine waters allow No Discharge Allowed (NDA).

> [!question]- PMC1C8. List the four mandatory RA 9003 waste streams (Sec. 21), the open-dump phase-out timeline (Sec. 37), and how PD 1586, RA 6969, and DAO 2014-02 fit into plant permitting.
> RA 9003 Sec. 21 requires segregation into compostable, recyclable, non-recyclable (residual), and special waste; Sec. 37 banned open dumps (3 years to convert to controlled dumps, 5 years to close all controlled dumps in favor of Sanitary Landfills). PD 1586 requires pre-construction ECC/CNC; RA 6969 requires HWG ID/PTT/Manifest for hazardous waste; DAO 2014-02 requires an accredited PCO filing quarterly SMRs.
