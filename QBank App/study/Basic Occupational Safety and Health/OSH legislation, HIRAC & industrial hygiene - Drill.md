---
type: drill-set
generated: drill_to_md
drill: bosh-osh-legislation-hirac-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Basic Occupational Safety and Health
semester: 4th Year - 2nd Semester
topic: "OSH legislation, HIRAC & industrial hygiene"
companion: "[[OSH legislation, HIRAC & industrial hygiene - Reviewer]]"
tags:
  - drill
---
# OSH legislation, HIRAC & industrial hygiene - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[OSH legislation, HIRAC & industrial hygiene - Reviewer]].

## Formulas from memory

> [!question]- OHF1. Disabling Injury Frequency Rate ($FR$) under Philippine OSHS Rule 1050
> $$FR = \frac{\text{Number of Disabling Injuries} \times 1,000,000}{\text{Total Employee-Hours of Exposure}}$$ Units: disabling injuries per $10^6$ man-hours.

> [!question]- OHF2. Disabling Injury Severity Rate ($SR$) under Philippine OSHS Rule 1050
> $$SR = \frac{\text{Total Days Charged} \times 1,000,000}{\text{Total Employee-Hours of Exposure}}$$ Units: days charged per $10^6$ man-hours (Rule 1055.01 scheduled charges replace actual days lost for death/PTD/PPD).

> [!question]- OHF3. Average Days Charged ($ADC$) per disabling injury
> $$ADC = \frac{SR}{FR} = \frac{\text{Total Days Charged}}{\text{Number of Disabling Injuries}}$$ Units: days per disabling injury.

> [!question]- OHF4. OSHA Total Recordable Incident Rate ($TRIR$) and its numerical relationship to $FR$
> $$TRIR = \frac{\text{Number of OSHA Recordable Cases} \times 200,000}{\text{Total Employee-Hours of Exposure}}$$ When case definitions match, $TRIR = FR / 5$ (200,000 h represents 100 full-time workers at 40 h/wk for 50 wk/yr).

> [!question]- OHF5. HIRAC risk score ($R$) and percentage risk-score reduction on a $5 \times 5$ matrix
> $$R = L \times S, \qquad \text{Reduction (\%)} = \frac{R_{\text{init}} - R_{\text{res}}}{R_{\text{init}}} \times 100\%$$ Action bands: 1 to 4 Low, 5 to 9 Medium (ALARP), 10 to 16 High, 20 to 25 Extreme.

> [!question]- OHF6. 8-hour chemical Time-Weighted Average ($\text{TWA}$) for multiple exposure intervals
> $$\text{TWA} = \frac{\sum_{i=1}^{n} C_i t_i}{8\text{ h}} = \frac{C_1 t_1 + C_2 t_2 + \dots + C_n t_n}{8}$$ Always divide by $8\text{ h}$ even if exposure lasted fewer than 8 hours.

> [!question]- OHF7. Additive Mixture Exposure Index ($E_m$) and compliance criterion
> $$E_m = \frac{C_1}{\text{TLV}_1} + \frac{C_2}{\text{TLV}_2} + \dots + \frac{C_n}{\text{TLV}_n} \le 1.0$$ If $E_m > 1.0$, combined exposure exceeds the permissible limit even when every individual chemical is below its own TLV.

> [!question]- OHF8. Gas and vapor unit conversion between $\text{ppm}$ and $\text{mg/m}^3$ at NTP ($25^\circ\text{C}$, $1\text{ atm}$)
> $$C_{\text{mg/m}^3} = \frac{C_{\text{ppm}} \times MW}{24.45} \qquad \Longleftrightarrow \qquad C_{\text{ppm}} = \frac{C_{\text{mg/m}^3} \times 24.45}{MW}$$ where $MW$ is molecular weight in $\text{g/mol}$ and $24.45\text{ L/mol}$ is the ideal-gas molar volume at $25^\circ\text{C}, 1\text{ atm}$.

> [!question]- OHF9. Permissible daily noise exposure duration $T$ under Philippine OSHS Rule 1074 vs. NIOSH/ACGIH
> $$T_{\text{OSHS}} = \frac{8}{2^{(L - 90)/5}} \qquad \text{vs.} \qquad T_{\text{NIOSH}} = \frac{8}{2^{(L - 85)/3}}$$ with $T$ in hours and sound level $L$ in $\text{dBA}$ (OSHS uses $90\text{ dBA}$ / $5\text{ dB}$ exchange; NIOSH uses $85\text{ dBA}$ / $3\text{ dB}$ exchange).

> [!question]- OHF10. Multi-zone daily noise dose ($D$), 8-hour noise $\text{TWA}_{\text{dBA}}$ (5 dB exchange), and OSHA NRR field derating
> $$D = 100 \sum_{i=1}^{n} \frac{C_i}{T_i} \le 100\%, \qquad \text{TWA}_{\text{dBA}} = 90 + 16.61 \log_{10}\!\left(\frac{D}{100}\right), \qquad \text{Attenuation}_{\text{eff}} = \frac{\text{NRR} - 7}{2}$$

> [!question]- OHF11. Indoor (no solar load) and outdoor (with solar load) Wet-Bulb Globe Temperature ($\text{WBGT}$) formulas
> $$\text{WBGT}_{\text{in}} = 0.7\,t_{\text{nwb}} + 0.3\,t_g, \qquad \text{WBGT}_{\text{out}} = 0.7\,t_{\text{nwb}} + 0.2\,t_g + 0.1\,t_{\text{db}}$$ with $t_{\text{nwb}}$, $t_g$, and $t_{\text{db}}$ in $^\circ\text{C}$.

> [!question]- OHF12. General dilution ventilation airflow ($Q$) and minimum fall-arrest clearance ($H_{\text{clear,min}}$)
> $$Q = \frac{G \times 10^6 \times K}{C_{\text{TLV}}} \quad (\text{m}^3/\text{h},\; K = 1\text{ to }10), \qquad H_{\text{clear,min}} = L_{\text{lanyard}} + L_{\text{decel}} + H_{\text{D-ring}} + SF \quad (\text{m})$$


## Problems with fresh numbers

### OHP1

During a DOLE inspection under DO 198-18 Section 29, a fabrication plant is cited for concurrent willful OSH non-compliances: (i) a first repeat violation with a base daily fine of PHP 30000, (ii) a second first-time violation carrying PHP 40000/day, and (iii) a third first-time violation carrying PHP 25000/day. The violations remain uncorrected for 6 days.

> [!question]- Part 1. Compute the raw (uncapped) sum of itemized daily fines in PHP/day.
> **Hint**
>
> Add $+50\%$ to the repeat violation's base fine, then sum all three daily fines.
>
> **Work**
>
> $\text{Fine}_{\text{rep}} = (30000)(1.5) = 45,000$, so $\text{Raw sum} = 45,000 + 40000 + 25000 = 110,000\text{ PHP/day}$.
>
> **Answer:** $Raw sum = 110,000$ PHP/day

> [!question]- Part 2. Compute the actual imposable daily fine after applying the DO 198-18 Section 29 daily ceiling, and the total penalty over 6 days.
> **Hint**
>
> DO 198-18 caps the aggregate daily fine at PHP 100,000/day.
>
> **Work**
>
> $\text{Daily fine} = \min(110,000, 100000) = 100,000\text{ PHP/day}$; $\text{Total} = (100,000)(6) = 600,000\text{ PHP}$.
>
> **Answer:** $Daily fine = 100,000$ PHP/day; $Total penalty = 600,000$ PHP

### OHP2

A manufacturing plant employs 375 workers, each working 1920 hours per year. During the year, the plant recorded 4 disabling injuries: three temporary total disabilities causing 22, 20, and 20 actual lost workdays, plus one permanent disability with 65 actual hospital days and a Rule 1055.01 scheduled time charge of 6000 days.

> [!question]- Part 1. Compute the Disabling Injury Frequency Rate ($FR$) and Severity Rate ($SR$) under Philippine OSHS Rule 1050.
> **Hint**
>
> Use $1,000,000$ employee-hours as the base; the Rule 1055.01 scheduled charge replaces actual hospital days.
>
> **Work**
>
> $H = (375)(1920) = 720,000\text{ h}$; $\text{Days} = 22 + 20 + 20 + 6000 = 6,062$; $FR = 4 \times 10^6 / 720,000 = 5.56$; $SR = 6,062 \times 10^6 / 720,000 = 8,419.44$.
>
> **Answer:** $FR = 5.556$ injuries/10^6 h; $SR = 8,419.44$ days/10^6 h

> [!question]- Part 2. Compute the Average Days Charged ($ADC$) and the equivalent 200,000-hour OSHA $TRIR$.
> **Hint**
>
> $ADC = SR / FR = \text{Total Days} / 4$ and $TRIR = (\text{Cases} \times 200,000) / H$.
>
> **Work**
>
> $ADC = 6,062 / 4 = 1,515.50\text{ days/injury}$; $TRIR = 4 \times 200,000 / 720,000 = 1.11$.
>
> **Answer:** $ADC = 1,515.50$ days/injury; $TRIR = 1.111$ cases/200k h

### OHP3

In a $5 \times 5$ HIRAC assessment of an overhead crane lifting operation, the inherent hazard is rated at Likelihood $L_{\text{init}} = 4$ and Severity $S_{\text{init}} = 5$. After installing an overload limiter, hook safety latch, and barricaded exclusion zone, the residual scores drop to $L_{\text{res}} = 2$ and $S_{\text{res}} = 5$.

> [!question]- Part 1. Compute the percentage risk-score reduction achieved by these controls.
> **Hint**
>
> Find $R_{\text{init}} = L_{\text{init}} S_{\text{init}}$ and $R_{\text{res}} = L_{\text{res}} S_{\text{res}}$, then compute $(R_{\text{init}} - R_{\text{res}})/R_{\text{init}} \times 100\%$.
>
> **Work**
>
> $R_{\text{init}} = (4)(5) = 20$, $R_{\text{res}} = (2)(5) = 10$, $\text{Reduction} = (20 - 10)/20 \times 100\% = 50.0\%$.
>
> **Answer:** $Reduction = 50.00$ %

### OHP4

A spray-booth operator is simultaneously exposed to toluene ($MW = 92.14\text{ g/mol}$, $\text{TLV-TWA} = 50\text{ ppm}$) and xylene ($\text{TLV-TWA} = 100\text{ ppm}$), both affecting the central nervous system. Over an 8-hour shift, toluene readings are 85 ppm for 3 h, 30 ppm for 2.5 h, and 15 ppm for 2.5 h, while the 8-hour TWA of xylene is 25 ppm.

> [!question]- Part 1. Compute the 8-hour TWA for toluene in ppm and convert it to $\text{mg/m}^3$ at $25^\circ\text{C}$ and $1\text{ atm}$.
> **Hint**
>
> $\text{TWA} = (\sum C_i t_i)/8$ and $C_{\text{mg/m}^3} = (C_{\text{ppm}} \times MW)/24.45$.
>
> **Work**
>
> $\text{TWA}_{\text{tol}} = [(85)(3) + (30)(2.5) + (15)(2.5)] / 8 = 45.94\text{ ppm}$; $C_{\text{mg/m}^3} = (45.94)(92.14)/24.45 = 173.12\text{ mg/m}^3$.
>
> **Answer:** $TWA_toluene = 45.94$ ppm; $C_mg/m3 = 173.12$ mg/m^3

> [!question]- Part 2. Compute the additive mixture exposure index $E_m$.
> **Hint**
>
> $E_m = C_{\text{tol}}/\text{TLV}_{\text{tol}} + C_{\text{xyl}}/\text{TLV}_{\text{xyl}}$ (compliant only if $E_m \le 1.0$).
>
> **Work**
>
> $E_m = 45.94/50 + 25/100 = 1.169$.
>
> **Answer:** $E_m = 1.169$

### OHP5

A compressor-house technician works 1.50 h at 100 dBA, 3.00 h at 95 dBA, and 3.50 h at 80 dBA during an 8-hour shift.

> [!question]- Part 1. Compute the daily noise dose $D_{\text{OSHS}}$ (%) and equivalent 8-hour noise $\text{TWA}_{\text{dBA}}$ under Philippine OSHS Rule 1074 ($90\text{ dBA}$ criterion, $5\text{ dB}$ exchange, $90\text{ dBA}$ threshold).
> **Hint**
>
> $T_{\text{OSHS}} = 8 / 2^{(L - 90)/5}$ (levels below $90\text{ dBA}$ contribute $0\%$); $\text{TWA}_{\text{dBA}} = 90 + 16.61\log_{10}(D/100)$.
>
> **Work**
>
> $T_1 = 2.000\text{ h}$, $T_2 = 4.000\text{ h}$; $D_{\text{OSHS}} = 100(1.50/2.000 + 3.00/4.000) = 150.0\%$; $\text{TWA} = 90 + 16.61\log_{10}(150.0/100) = 92.9\text{ dBA}$.
>
> **Answer:** $D_OSHS = 150.0$ %; $TWA_OSHS = 92.92$ dBA

> [!question]- Part 2. Compute the daily noise dose $D_{\text{NIOSH}}$ (%) under the NIOSH criterion ($85\text{ dBA}$, $3\text{ dB}$ exchange, including all three zones).
> **Hint**
>
> $T_{\text{NIOSH}} = 8 / 2^{(L - 85)/3}$ for all three zones.
>
> **Work**
>
> $T_1 = 0.250\text{ h}$, $T_2 = 0.794\text{ h}$, $T_3 = 25.40\text{ h}$; $D_{\text{NIOSH}} = 100(1.50/0.250 + 3.00/0.794 + 3.50/25.40) = 991.8\%$.
>
> **Answer:** $D_NIOSH = 991.8$ %

### OHP6

Thermal stress sensors in a boiler house read natural wet-bulb temperature $t_{\text{nwb}} = 25.0^\circ\text{C}$, black-globe temperature $t_g = 37.0^\circ\text{C}$, and dry-bulb air temperature $t_{\text{db}} = 30.5^\circ\text{C}$.

> [!question]- Part 1. Compute the indoor (no solar load) $\text{WBGT}_{\text{in}}$ and, for comparison if outdoors with solar load, $\text{WBGT}_{\text{out}}$ in $^\circ\text{C}$.
> **Hint**
>
> $\text{WBGT}_{\text{in}} = 0.7 t_{\text{nwb}} + 0.3 t_g$ and $\text{WBGT}_{\text{out}} = 0.7 t_{\text{nwb}} + 0.2 t_g + 0.1 t_{\text{db}}$.
>
> **Work**
>
> $\text{WBGT}_{\text{in}} = 0.7(25.0) + 0.3(37.0) = 28.60^\circ\text{C}$; $\text{WBGT}_{\text{out}} = 0.7(25.0) + 0.2(37.0) + 0.1(30.5) = 27.95^\circ\text{C}$.
>
> **Answer:** $WBGT_in = 28.60$ °C; $WBGT_out = 27.95$ °C

### OHP7

A parts-washing bench evaporates 0.35 L/h of liquid methyl ethyl ketone (MEK, $MW = 72.11\text{ g/mol}$, $\text{SG} = 0.805$, target $\text{TLV} = 150\text{ ppm}$) at $25^\circ\text{C}$ and $1\text{ atm}$. Use a mixing safety factor $K = 6$.

> [!question]- Part 1. Compute the pure vapor generation rate $G$ in $\text{m}^3/\text{h}$.
> **Hint**
>
> Find molar rate $\dot{n} = (V_{\text{liq}} \cdot \text{SG} \cdot 1000)/MW$, then $G = \dot{n}(0.02445\text{ m}^3/\text{mol})$.
>
> **Work**
>
> $\dot{n} = (0.35)(0.805)(1000)/72.11 = 3.907\text{ mol/h}$; $G = (3.907)(0.02445) = 0.0955\text{ m}^3/\text{h}$.
>
> **Answer:** $G = 0.09553$ m^3/h

> [!question]- Part 2. Compute the required general dilution ventilation rate $Q$ in $\text{m}^3/\text{h}$ and $\text{m}^3/\text{s}$.
> **Hint**
>
> $Q = (G \times 10^6 \times K)/C_{\text{TLV}}$, then divide by $3,600\text{ s/h}$.
>
> **Work**
>
> $Q = (0.0955)(10^6)(6)/150 = 3,821.3\text{ m}^3/\text{h} = 1.061\text{ m}^3/\text{s}$.
>
> **Answer:** $Q (m^3/h) = 3,821.3$ m^3/h; $Q (m^3/s) = 1.061$ m^3/s

### OHP8

A millwright services an elevated conveyor drive from a beam 4.50 m above a concrete floor using a full-body harness with a 1.80 m shock-absorbing lanyard, deceleration tear-out distance $L_{\text{decel}} = 1.07\text{ m}$, worker dorsal D-ring height $H_{\text{D-ring}} = 1.50\text{ m}$, and safety margin $SF = 0.60\text{ m}$.

> [!question]- Part 1. Compute the minimum required fall clearance $H_{\text{clear,min}}$ and the clearance margin ($H_{\text{avail}} - H_{\text{clear,min}}$, negative if insufficient) in meters.
> **Hint**
>
> $H_{\text{clear,min}} = L_{\text{lanyard}} + L_{\text{decel}} + H_{\text{D-ring}} + SF$; subtract from $H_{\text{avail}}$ for the margin.
>
> **Work**
>
> $H_{\text{clear,min}} = 1.80 + 1.07 + 1.50 + 0.60 = 4.97\text{ m}$; $\text{Margin} = 4.50 - 4.97 = -0.47\text{ m}$.
>
> **Answer:** $H_clear,min = 4.970$ m; $Margin = -0.4700$ m


## Terms

> [!question]- OHT1. Four-tier Philippine OSH statutory hierarchy
> PD 442 (Labor Code, 1974), OSHS (1979, amended 1989, Rules 1000 to 1990), RA 11058 (OSH Law, Aug 17, 2018), and DOLE DO 198-18 (IRR, effective Jan 24 to 25, 2019, with Labor Advisory 04-19).

> [!question]- OHT2. Four DOLE agencies administering Philippine OSH and their roles
> BWC (policy and standards), OSHC (research, testing, and training accreditation), ECC (compensation policy, appeals, and rehabilitation), and DOLE Regional Offices (inspections, compliance orders, and Work Stoppage Orders).

> [!question]- OHT3. Four mandatory workplace health programs under DOLE issuances
> DO 53-03 (Drug-Free Workplace, mandatory for 10 or more workers), DO 73-05 (Tuberculosis), DO 102-10 (HIV/AIDS), and DA 05-10 (Hepatitis B).

> [!question]- OHT4. High-frequency OSHS Rule numbers: 1020, 1030, 1040, 1050, 1070, 1080, 1160, 1170, 1200, 1940, and 1960
> 1020 Registration, 1030 Safety Officers, 1040 Safety Committee (meets monthly), 1050 Accident Reporting, 1070 Work Environment (1074 noise, 1075 lighting, 1076 ventilation, 1077 annual WEM), 1080 PPE, 1160 Boilers, 1170 Pressure Vessels, 1200 Machine Guarding, 1940 Fire Protection (at least 2 exits/floor), 1960 Health Personnel.

> [!question]- OHT5. Safety Officer qualification tiers (SO1 to SO4) under DO 198-18
> SO1: 8-h orientation + 2-h trainers' training. SO2: 40-h BOSH/COSH. SO3: 40-h BOSH/COSH + 48-h advanced + 2 yr experience. SO4: 40-h BOSH/COSH + 80-h advanced + 320 aggregate hours + 4 yr as SO3.

> [!question]- OHT6. Four statutory worker rights under RA 11058 (plus the Workers' OSH Seminar)
> Right to Know hazards, Right to Refuse Unsafe Work under imminent danger without reprisal, Right to Report Accidents, and Right to free PPE. Every worker must also complete a free, paid 8-hour Workers' OSH Seminar.

> [!question]- OHT7. Heinrich's Domino ratio, Frank Bird's Loss Causation ratio, and Reason's Swiss Cheese model
> Heinrich (1931): 1:29:300 (major : minor : no-injury). Bird (1969): starts with Lack of Management Control, ratio 1:10:30:600 (serious : minor : property damage : near miss). Reason (1990): aligned latent (management) and active (frontline) holes defeat defense barriers.

> [!question]- OHT8. Rule 1050 reporting deadlines and the six Rule 1053.02 dangerous occurrences
> Fatal/PTD: notify DOLE within 24 h (DOLE investigates in 48 h); WAIR (Form IP-6): 20th of next month; AEDR (Form IP-6b): Jan 20 of next year (even with zero accidents). Six dangerous occurrences (no injury needed): boiler explosion, receiver explosion, bursting grinding wheel, crane/hoist collapse, structural fire/explosion, electrical short circuit/failure.

> [!question]- OHT9. Employees' Compensation Program (PD 626) coverage, deadlines, disqualifiers, and key benefits
> Tax-exempt SSS/GSIS work-related benefits starting day 1 (32 Annex A diseases). Notify employer within 5 days; file claim within 3 years. Disqualifiers: intoxication, notorious negligence, willful self-injury. TTD up to 120 days; PHP 30,000 funeral benefit; PHP 1,000/mo PTD Carer's Allowance.

> [!question]- OHT10. Hazard vs. Risk, six workplace hazard classes, and ISO 45001:2018
> Hazard is inherent potential to cause harm; Risk combines Likelihood ($L$) and Severity ($S$). Six classes: safety, chemical, physical, biological, ergonomic, psychosocial. ISO 45001:2018 (replacing OHSAS 18001) runs an OHSMS on the Plan-Do-Check-Act (PDCA) cycle.

> [!question]- OHT11. Industrial hygiene AREC framework, WEM frequency, and chemical exposure limits (TLV-TWA, TLV-STEL, TLV-C, IDLH)
> AREC: Anticipation, Recognition, Evaluation, Control; annual WEM under Rule 1077. TLV-TWA: 8-h/40-h average; TLV-STEL: 15-min limit (max 4x/day, 60 min apart); TLV-C: ceiling never exceeded; IDLH: immediate life/escape threat requiring SCBA or supplied-air.

> [!question]- OHT12. Six-step LOTO sequence (29 CFR 1910.147) and PRCS 4-gas testing order and limits (29 CFR 1910.146)
> LOTO: (1) prepare/notify, (2) orderly shutdown, (3) isolate energy, (4) personal lock and tag, (5) release/restrain stored energy, (6) verify zero energy (try-test, live-dead-live). PRCS order (top, middle, bottom): (1) $\text{O}_2$ ($19.5\%$ to $23.5\%$), (2) flammables ($< 10\%$ LEL), (3) toxics ($<$ PEL/TLV, e.g. $\text{H}_2\text{S} < 10\text{ ppm}$).


## Theory check

> [!question]- OHC1. Can a company permanently outsource its Safety Officer role under DO 198-18, and does RA 11058 cover civil-service government offices?
> No to both. A Safety Officer must be an organic, regular employee (an accredited SO3/SO4 consultant is allowed only temporarily for up to 1 year while training an organic employee). RA 11058 covers all private establishments and private contractors on public projects; government offices follow separate CSC-DOH-DOLE rules.

> [!question]- OHC2. How are Rule 1055.01 scheduled time charges handled when a worker suffers a permanent disability with 45 actual hospital days, and how does DOLE's exposure base differ from OSHA's?
> The scheduled charge (e.g., 3,000 days for a hand, 6,000 days for death/PTD) completely replaces actual hospital days; never add them together. DOLE Rule 1050 uses a $1,000,000$ employee-hour base for $FR$ and $SR$, whereas OSHA $TRIR$ uses $200,000$ employee-hours.

> [!question]- OHC3. Must an establishment submit an AEDR if it had zero accidents all year, and how do Rule 1050 deadlines differ from PD 626 ECP deadlines?
> Yes, AEDR (Form IP-6b) is mandatory on or before January 20 of the following year even with zero accidents. Rule 1050 deadlines govern DOLE incident reporting (24 h fatal, 20th of next month WAIR, Jan 20 AEDR), whereas PD 626 ECP deadlines govern worker compensation claims (5-day employer notice, 3-year claim prescription).

> [!question]- OHC4. Why does installing a safety interlock on a hydraulic press reduce Likelihood ($L$) in a HIRAC matrix without changing Severity ($S$)?
> An interlock lowers the probability ($L$) of a hand entering the die zone during a stroke, but if the guard fails, the press crushing force and injury severity ($S$) remain unchanged. Lowering $S$ requires reducing or removing the hazard energy itself via elimination or substitution.

> [!question]- OHC5. Why can simultaneous exposure to two solvents below their individual TLVs still violate occupational exposure limits?
> When two or more chemicals act on the same target organ system (such as CNS depressants), their toxic effects are additive. If $E_m = \sum(C_i/\text{TLV}_i) > 1.0$, combined exposure exceeds the permissible limit.

> [!question]- OHC6. Why can you never average noise decibels arithmetically across a shift, and why does NIOSH permit much shorter exposure at 95 dBA than OSHS Rule 1074?
> Decibels are logarithmic, so shift exposure must be summed as fractional doses $C_i/T_i$. OSHS Rule 1074 uses a $90\text{ dBA}$ base with a $5\text{ dB}$ exchange rate (4.0 h at 95 dBA), while NIOSH uses a stricter $85\text{ dBA}$ base with an equal-energy $3\text{ dB}$ exchange rate (0.79 h at 95 dBA).

> [!question]- OHC7. When should engineers choose Local Exhaust Ventilation (LEV) over General Dilution Ventilation, and what are the five LEV components in airflow order?
> Use LEV for highly toxic, carcinogenic, or concentrated dusts and fumes to capture contaminants at the source before they reach the breathing zone (dilution is only for uniformly dispersed, low-toxicity vapors). Flow order: Hood, Ductwork, Air-Cleaning Device, Exhaust Fan, Discharge Stack.

> [!question]- OHC8. Why are emergency stop buttons and tags alone invalid substitutes for LOTO, and which LOTO steps are most commonly skipped in fatal servicing incidents?
> An E-stop only breaks a control circuit (not main energy isolation), and a tag is merely a warning without physical restraint. The most commonly skipped fatal steps are Step 5 (releasing/restraining stored energy) and Step 6 (verifying zero energy via try-test and live-dead-live testing).

> [!question]- OHC9. Why must oxygen ($\text{O}_2$) be tested first in a confined space, why must an APR never be used at $18.0\%\text{ O}_2$, and why must the attendant never enter to rescue?
> Catalytic-bead LEL sensors need adequate oxygen to burn vapors and read falsely low in oxygen-deficient air. An APR only filters contaminants and supplies zero oxygen (SCBA or supplied-air is mandatory below $19.5\%\text{ O}_2$ or IDLH). Over half of confined-space fatalities are unequipped would-be rescuers, so attendants must stay outside and use non-entry retrieval or call SCBA rescue.

> [!question]- OHC10. Compare ANSI Z89.1 hard hat classes (G, E, C), state the rule on body belts vs. harnesses, and state the RA 9514 Fire Brigade threshold and drill frequency
> Hard hats: Class G (General, 2,200 V), Class E (Electrical, 20,000 V), Class C (Conductive, impact only, no electrical protection). Body belts are prohibited for fall arrest (full-body harness required, with face shields worn only as secondary protection over goggles). Establishments with at least 50 workers must organize a Fire Brigade, and fire/evacuation drills must run at least twice a year.
