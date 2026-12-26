---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: "ME Laws, Ethics, Codes and Standards"
topic: "ME laws, codes & professional practice"
drill: melaw-philippine-mechanical-code
board-subject: MESL
tags:
  - me-laws-ethics-codes-and-standards
  - reviewer
  - pmec
  - psme-code
  - ra-8749
  - ra-9275
  - ra-9003
  - ra-6969
---

# Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003) - Reviewer

> [!abstract] What this lesson asks for
> - State PMEC (PSME Code) authority under RA 8495 and PD 1096, permit scales, ceiling heights, rooftop setbacks, and stack guy-wire angles.
> - Apply the $2100\text{ mm}$ guarding envelope, point-of-operation clearances, sprocket types, crane signals, and elevator safety factors.
> - Classify power, heating, and miniature boilers (PMEC / DOLE Rule 1160) and compute hydrotest and accumulation pressures.
> - Normalize wet stack gas readings to $\text{mg/Ncm}$ and verify RA 8749 / DAO 2000-81 limits and fines.
> - Check RA 9275 / DAO 2016-08 and DAO 2021-19 water classes, thermal mixing, $\text{BOD}_5$ removal, and mass loads.
> - Separate RA 9003 solid waste from RA 6969 hazardous waste (Mixture and Derived-From rules) and compute waste diversion.

Full treatment: [[Philippine Mechanical Code Technical Rules and Environmental Statutes (RA 8749, RA 9275, RA 9003)]].

## 1. Terms

- **PMEC / PSME Code:** Technical standard adopted by the BME under RA 8495 Sec. 9(a) and referral code to PD 1096 (National Building Code).
- **Permit drawings:** Signed and sealed by a PME (piping $\ge 70\text{ kPa}$, boilers, elevators, machinery). Layout scale $\ge 1:100$ (legacy PSME 1993: $1:200$); sheet ratio $1:\sqrt{2}$ (ISO 216); heavy machinery in $\text{mm}$; equipment in heavy lines over suppressed walls. Annual **Certificate of Operation** follows inspection.
- **Building clearances:** Workroom/machine-room ceiling $\ge 3000\text{ mm}$. Rooftop equipment: $30\text{ in}$ service clearance, $6\text{ ft}$ edge setback, or $42\text{ in}$ guardrail if setback $< 6\text{ ft}$. Guyed steel stack guy-wire angle: typically $45^\circ$ from vertical ($45^\circ$ to $60^\circ$).
- **Guarding ($2100\text{ mm}$ envelope):** Exposed flywheels, projecting clutches/couplings, flat/V-belts, chains/sprockets, friction drives, and screw conveyors at $\le 2100\text{ mm}$ height require guards. Open bottom allowed if $\le 100\text{ mm}$ from floor. Remote lubricators must sit $\ge 300\text{ mm}$ from moving parts.
- **Point of operation vs. danger zone:** Point of operation acts on stock; danger zone is where people contact moving parts. Clearances: metal circular saw gap $> 10\text{ mm}$ needs a hood guard; wood rip saw $\le 12.70\text{ mm}$ ($\frac{1}{2}\text{ in}$); Class B alligator shear $\le 76\text{ mm}$ ($3\text{ in}$); plate shear cuts $> 5\text{ mm}$ thick; open holding furnace $< 750\text{ mm}$ high requires guards.
- **Machinery and handling:** Flywheel stores rotational inertia; tail rod extends the piston rod outside the cylinder. Sprockets: Type A (no hub), Type B (one hub), Type C (two hubs). V-belts seat in two full turns (optimum $\approx 23\text{ m/s}$). Hoist lifts vertically; crawler crane rides tracks; jib is a fixed horizontal arm. One-hand **Stop**: palm down, held rigidly. Two-hand **Hoist**: arms out, move upward and return. Elevator **bumper** ($\le 50\text{ fpm}$) vs. **buffer** ($> 50\text{ fpm}$).

![[pmc-env-01-workroom-guarding-clearances.webp|420]]
*Workroom ceiling ($3000\text{ mm}$), guarding ($2100\text{ mm}$), lubricator ($300\text{ mm}$), open bottom ($100\text{ mm}$), and rooftop clearances. Basis: PSME Code; IMC/UMC Sec. 303.*

- **Boilers (PMEC / DOLE Rule 1160):** **Power boiler**: steam $> 1.055\text{ kg/cm}^2\text{g}$ ($15\text{ psig}$ / $103.5\text{ kPa}\text{g}$). **Heating boiler**: steam $\le 1.055\text{ kg/cm}^2\text{g}$ or hot water $\le 11.2\text{ kg/cm}^2\text{g}$ and $\le 121^\circ\text{C}$. **Miniature boiler**: $\le 405\text{ mm}$ ID, $\le 1.85\text{ m}^2$ heating surface, $\le 140\text{ L}$, $\le 7.03\text{ kg/cm}^2\text{g}$ MAWP. Annual internal/external inspection required; RT detects internal weld flaws, UT measures wall thickness from one side.
- **HVAC and pipe colors:** Comfort: $20$ to $24^\circ\text{C}$, $0.0761$ to $0.127\text{ m/s}$, $50\%$ to $60\%$ RH. Colors: Yellow Ochre (gas, acetylene), Green (water), Silver Gray (steam), Light Blue (compressed air), Safety Red (firefighting), Light Orange (electrical).
- **RA 8749 (Clean Air, 1999) / DAO 2000-81:** Needs DENR-EMB **Permit to Operate (PTO)** (renew $\ge 30\text{ days}$ early). Sec. 20 bans toxic-fume incineration (excludes traditional burning and crematoria). Rule XXV bans stack dilution. $\text{Ncm}$ = dry gas at $25^\circ\text{C}$ ($298.15\text{ K}$), $101.325\text{ kPa}$. Sec. 45 PAB fine: PHP 10,000 to 100,000/day.
- **RA 9275 (Clean Water, 2004) / DAO 2016-08 & 2021-19:** Needs **Wastewater Discharge Permit (WDP)** (Sec. 14). Class AA/SA: **No Discharge Allowed (NDA)**. Class C: main industrial receiving class. DAO 2021-19 amended six parameters only: Ammonia, Boron, Copper, Fecal Coliform, Phosphate, Sulfate. Sec. 28 PAB fine: PHP 10,000 to 200,000/day (gross: PHP 500,000 to 3,000,000/day plus 6 to 10 yrs prison).
- **RA 9003 (Solid Waste, 2000), RA 6969, PD 1586:** RA 9003 requires 4-way segregation (Sec. 21), $\ge 25\%$ diversion (Sec. 20), Barangay MRFs (Sec. 32), open/controlled dump bans leaving Sanitary Landfills (Sec. 37), and ECC (Sec. 38); excludes hazardous/liquid waste (Sec. 3). RA 6969 (DAO 2013-22) covers used oil (I101), solvents, and refrigerants via HWG ID, PTT, Manifest, and TSD. **Mixture Rule**: trash mixed with hazardous waste becomes hazardous. **Derived-From Rule**: hazardous-waste treatment residue stays hazardous. PD 1586 requires ECC/CNC before construction; DAO 2014-02 requires a PCO filing quarterly SMRs.

![[pmc-env-06-plant-environmental-permitting.webp|420]]
*Integrated compliance chain: PD 1586, RA 8749, RA 9275, RA 9003, RA 6969, and quarterly SMR reporting. Basis: PD 1586; DAO 2014-02.*

## 2. Formulas

**Roller-chain (ANSI B29.1) and elevator rope FS**

$$F_m = \max(18\text{ lb},; 125p^2\text{ lb}), \qquad \text{UTS}_{\text{single}} = 12{,}500p^2\text{ lb}, \qquad \Delta L_{\max} = (0.99\text{ mm/m})L$$

$p$ in inches, $L$ in meters; floor $18\text{ lb} \approx 8.2\text{ kg}$. Passenger elevator wire-rope minimum $\text{FS}$: $7.6$ ($50\text{ fpm}$), $9.2$ ($300\text{ fpm}$), $10.7$ ($600\text{ fpm}$), $11.9$ ($1500\text{ fpm}$).

![[pmc-env-02-elevator-fs-chain-load.webp|420]]
*Elevator wire-rope minimum FS versus speed and ANSI B29.1 chain measuring load. Basis: PSME Code; ASME A17.1; ANSI B29.1.*

**Boilers (PMEC / DOLE Rule 1160)**

$$P_{\text{test,PMEC}} = 1.5\times\text{MAWP}, \qquad P_{\text{accum,max}} = 1.06\times\text{MAWP}$$

Modern ASME Sec. VIII Div. 1 unfired vessels only: $P_{\text{test}} = 1.3\times\text{MAWP}\times(S_t/S_d)$. Threshold: $1.055\text{ kg/cm}^2\text{g} = 103.46\text{ kPa}\text{g} \approx 15.0\text{ psig}$.

![[pmc-env-03-boiler-pressure-envelope.webp|420]]
*Power-boiler pressure envelope comparing $1.06\times$ accumulation, ASME VIII-1 ($1.3\times$), and PMEC ($1.5\times$) hydrotest levels. Basis: PSME Code; ASME BPVC.*

**RA 8749 stack gas normalization (DAO 2000-81)**

$$C_{\text{dry,N}} = C_{\text{wet,act}}\left(\frac{1}{1-B_{ws}}\right)\left(\frac{P_n}{P_s}\right)\left(\frac{T_s}{T_n}\right), \qquad C_{\text{ref}} = C_{\text{dry,N}}\left(\frac{20.9-\text{O}_{2,\text{ref}}}{20.9-\text{O}_{2,\text{meas}}}\right)$$

$T_n = 298.15\text{ K}$, $P_n = 101.325\text{ kPa}$, $B_{ws}$ = moisture vol. fraction, $\text{O}_{2,\text{ref}} = 7\%$. Limits ($\text{mg/Ncm}$), **new** (existing): PM $150$ ($200$), $\text{SO}_2$ $700$ ($1500$), $\text{NO}_x$ $1000$ ($1500$), CO $500$ ($500$).

![[pmc-env-04-ra8749-emission-limits.webp|420]]
*DAO 2000-81 NESSSAP emission limits for existing vs. new stationary fuel-burning sources. Basis: RA 8749; DAO 2000-81, Rule XXV.*

**RA 9275 thermal mixing, BOD removal, and RA 9003 diversion**

$$T_{\text{mix}} = \frac{Q_rT_r + Q_eT_e}{Q_r + Q_e}, \qquad \Delta T = T_{\text{mix}} - T_r \le 3.0^\circ\text{C}$$

$$\eta_{\text{BOD}} = \frac{\text{BOD}_{\text{in}}-\text{BOD}_{\text{out}}}{\text{BOD}_{\text{in}}}\times 100\%, \qquad \dot{m}_{\text{BOD}} = \frac{C_{\text{BOD}}Q_{\text{day}}}{1000}, \qquad \text{DR} = \frac{m_{\text{diverted}}}{m_{\text{SW,total}}}\times 100\% \ge 25\%$$

$C$ in $\text{mg/L}$, $Q_{\text{day}}$ in $\text{m}^3/\text{day}$, $\dot{m}$ in $\text{kg/day}$. **Class C** (Class B): $\text{BOD}_5$ $50$ ($30$), COD $100$ ($60$), TSS $100$ ($65$), O&G $5$ ($5\text{ mg/L}$), Fecal Coliform $400$ ($200\text{ MPN/100 mL}$), pH $6.0$ to $9.5$ ($6.0$ to $9.0$).

![[pmc-env-05-ra9275-effluent-compliance.webp|420]]
*DAO 2016-08 Class B/C/D limits and cooling-tower thermal-mixing curve against $\Delta T \le 3.0^\circ\text{C}$. Basis: RA 9275; DAO 2016-08.*

## 3. Worked answers

**1. Shop guarding and ANSI #80 chain ($p = 1.00\text{ in}$, $L = 2.50\text{ m}$)** Ceiling $3200\text{ mm} \ge 3000\text{ mm}$ (pass); V-belt $1850\text{ mm} \le 2100\text{ mm}$ (guarded); open bottom $80\text{ mm} \le 100\text{ mm}$ (pass). Lubricator: $250\text{ mm} < 300\text{ mm} \implies \boxed{\text{Violation (relocate }\ge 300\text{ mm)}}$. $F_m = 125(1.00^2) = \boxed{125.0\text{ lb }(56.70\text{ kg})}$; $\text{UTS} = 12{,}500(1.00^2) = \boxed{12{,}500\text{ lb }(55.60\text{ kN})}$. $\Delta L_{\max} = (0.99\text{ mm/m})(2.50\text{ m}) = \boxed{2.48\text{ mm}}$.

**2. Boiler class and hydrotest ($\text{MAWP} = 1.50\text{ MPa}\text{g}$)** $\text{MAWP} = 1500/98.0665 = 15.30\text{ kg/cm}^2\text{g} > 1.055 \implies \boxed{\text{Power boiler}}$. $P_{\text{test,PMEC}} = 1.5(1.50) = \boxed{2.25\text{ MPa}\text{g}}$ (ASME VIII-1 $1.3\times$: $1.95\text{ MPa}\text{g}$). $P_{\text{accum,max}} = 1.06(1.50) = \boxed{1.59\text{ MPa}\text{g}}$.

**3. Stack normalization (RA 8749, new oil boiler, $15\text{ days}$)** Given: $T_s = 453.15\text{ K}$, $P_s = 100.5\text{ kPa}$, $B_{ws} = 0.08$, $\text{O}_{2,\text{meas}} = 9\%$, $\text{O}_{2,\text{ref}} = 7\%$; PM $85$, $\text{SO}_2$ $390$, $\text{NO}x$ $280\text{ mg/acm}$. $K{\text{dry,N}} = \frac{1}{0.92}\cdot\frac{101.325}{100.5}\cdot\frac{453.15}{298.15} = 1.6656$; $K_{\text{O}_2} = \frac{20.9-7}{20.9-9} = 1.1681$. PM $= 85(1.6656)(1.1681) = \boxed{165.37\text{ mg/Ncm}}$ ($>150$, fail). $\text{SO}_2 = 390(1.6656)(1.1681) = \boxed{758.76\text{ mg/Ncm}}$ ($>700$, fail). $\text{NO}_x = 280(1.6656)(1.1681) = \boxed{544.75\text{ mg/Ncm}}$ ($\le 1000$, pass). 15-day fine $= (\text{PHP }10\text{k to }100\text{k})\times 15 = \boxed{\text{PHP }150{,}000\text{ to }1{,}500{,}000}$.

**4. Thermal mixing and STP BOD (RA 9275, Class C)** Given: $Q_r = 1.20\text{ m}^3/\text{s}$ at $28^\circ\text{C}$, $Q_e = 0.15\text{ m}^3/\text{s}$ at $46^\circ\text{C}$; STP $Q_{\text{day}} = 180\text{ m}^3/\text{day}$, $\text{BOD}_{\text{in}} = 420\text{ mg/L}$. $T_{\text{mix}} = \frac{1.20(28)+0.15(46)}{1.35} = 30.00^\circ\text{C}$; $\Delta T = \boxed{2.00^\circ\text{C}}$ ($\le 3.0^\circ\text{C}$, pass). $T_{e,\max} = 28 + 3.0(1.35/0.15) = \boxed{55.0^\circ\text{C}}$. $\eta_C = \frac{420-50}{420}\times 100\% = \boxed{88.10\%}$; $\eta_B = \frac{420-30}{420}\times 100\% = \boxed{92.86\%}$. $\dot{m}_{\text{BOD}} = 50(180)/1000 = \boxed{9.00\text{ kg/day}}$.

**5. Solid-waste diversion and Mixture Rule (RA 9003 / RA 6969)** Given: bio $1400\text{ kg/mo}$ ($85\%$ composted), recyclable $2200\text{ kg/mo}$ ($90\%$ recycled), residual $2800\text{ kg/mo}$, used oil $350\text{ kg/mo}$, oily rags $150\text{ kg/mo}$. Hazardous (Mixture Rule): $m_{\text{haz}} = 350 + 150 = \boxed{500\text{ kg/mo}}$. Solid waste: $m_{\text{SW}} = 1400+2200+2800 = 6400\text{ kg/mo}$; diverted $= 0.85(1400)+0.90(2200) = 3170\text{ kg/mo}$. $\text{DR} = (3170/6400)\times 100\% = \boxed{49.53\%}$ ($\ge 25\%$, pass).

## 4. Traps

- **Permit scale:** Modern PMEC/NBCP uses $\ge 1:100$; legacy PSME 1993 reviewers key $1:200$.
- **Indoor heights:** Ceiling is $3000\text{ mm}$; guarding height is $2100\text{ mm}$. Open guard bottom is $\le 100\text{ mm}$; remote lubricator is $\ge 300\text{ mm}$.
- **Hydrotest basis:** PMEC/DOLE/ASME Sec. I use $1.5\times\text{MAWP}$; modern ASME VIII-1 uses $1.3\times\text{MAWP}\times(S_t/S_d)$. Never multiply normal operating pressure.
- **Power-boiler pressure:** $1.055\text{ kg/cm}^2\text{g}$ ($15\text{ psig}$) is gage, not absolute.
- **Stack normalization:** Always convert temperatures to kelvin. Philippine $\text{Ncm}$ uses $25^\circ\text{C}$ ($298.15\text{ K}$), not $0^\circ\text{C}$. Stack dilution is illegal and cancelled by $\text{O}_2$ correction.
- **DAO 2021-19 scope:** Changed only Ammonia, Boron, Copper, Fecal Coliform, Phosphate, and Sulfate. $\text{BOD}_5$, COD, TSS, O&G, pH, and Temperature stay on DAO 2016-08.
- **Fines and NDA:** Daily PAB caps are PHP 100k/day (RA 8749) vs. PHP 200k/day (RA 9275; gross PHP 3M/day). Class AA/SA allow no discharge (NDA).
- **RA 9003 vs. RA 6969:** Hazardous waste (oily rags via Mixture Rule; treatment residue via Derived-From Rule) never enters RA 9003 diversion.
