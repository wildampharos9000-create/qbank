---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Energy management & auditing"
drill: re-energy-management-and-auditing
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - reviewer
---
# Energy management & auditing - Reviewer

> [!abstract] What this lesson asks for
> - Classify ASHRAE 211 audit levels, RA 11285 / DOE DC2023-12-0037 Designated Establishments, ISO 50001 PDCA metrics, and IPMVP options
> - Compute total energy ($\text{GJ}$, $\text{kWh}_{\text{eq}}$), EUI, SEC, SPP, NPV, and SIR
> - Solve facade OTTV, PSVARE lighting LPD, lighting-to-HVAC savings, and chiller COP, EER, $\text{kW/TR}$, and AHRI 550/590 IPLV
> - Evaluate IEC motor upgrades (IE1 to IE4) and centrifugal VFD savings versus throttling
> - Size power factor capacitor banks ($\text{kVAR}$), $\text{kVA}$ reduction, and feeder $I^2R$ line-loss savings
> - Solve choked compressed air leaks, intake cooling, flash steam recovery, and CHP EUF, PHR, and FESR

Full treatment, derivations and every worked step: [[Energy management & auditing]].

## 1. Terms

- **Energy audit (ASHRAE Std 211):** Systematic inspection and energy balance to identify Energy Conservation Measures (ECMs). Level 1 (Walk-through, $\pm 20\%$ to $30\%$): utility bills, EUI/SEC, low-cost fixes. Level 2 (Energy survey, $\pm 10\%$ to $15\%$): end-use breakdown, spot meters (power, flue-gas, IR, ultrasonic), SPP/LCC. Level 3 (Investment-Grade Audit, $\pm 5\%$): sub-metering, calibrated simulation, firm bids for ESCO contracts.
- **RA 11285 Designated Establishments (DEs):** Facilities above DOE annual site-energy thresholds ($E_{\text{elec}}+E_{\text{fuel, kWh-eq}}$). Statutory 2019 bands: Type 1 ($500{,}000$ to $4{,}000{,}000\ \text{kWh/yr}$, CECO), Type 2 ($>4{,}000{,}000$, CEM). Industrial 2024 bands (DOE DC2023-12-0037): Type 1 ($50{,}001$ to $1{,}000{,}000$, CECO), Type 2 ($1{,}000{,}001$ to $8{,}000{,}000$, CEM), Type 3 ($>8{,}000{,}000$, CEM + CECO). Duties: ISO 50001-based EnMS, AEUR/AEECR by April 15, CEA/ESCO audit every 3 years, DOE notice within 10 working days of CECO/CEM changes. GEMP targets $10\%$ government savings; PELP enforces appliance MEPS.
- **ISO 50001:2018 EnMS:** Plan-Do-Check-Act (PDCA) system tracking Significant Energy Uses (SEUs), Energy Baseline (EnB), Energy Performance Indicators (EnPIs), and CUSUM charts (flat slope matches baseline, upward slope signals drift, downward slope confirms savings).

![[reem-ema-01-audit-levels-iso50001.webp|420]]
*ASHRAE 211 and RA 11285 energy audit hierarchy alongside the ISO 50001:2018 PDCA cycle.*

- **Site vs. source energy and IPMVP:** Site energy is metered at the boundary ($1\ \text{kWh}_e=3.6\ \text{MJ}$); source energy includes grid losses ($\approx 2.5$ to $3.0\ \text{MJ}_{\text{fuel}}/\text{MJ}_e$). IPMVP options: A (key parameter measured, e.g., lighting), B (all parameters metered, e.g., VFD), C (whole-facility utility regression), D (calibrated simulation).
- **Building envelope and lighting (PGBC 2015 / PSVARE 2010):** OTTV and RTTV measure average envelope heat gain ($\text{W/m}^2$). PGBC mandates low-SHGC glass ($<0.40$) at higher WWR, minimum R-8 roof insulation ($1.41\ \text{m}^2\cdot\text{K/W}$), $\ge 10\%$ operable windows, and daylight sensors at $1/2$ zone depth. Max LPD ($\text{W/m}^2$): $10.8$ (office, residential, hotel), $12.9$ (school, hospital), $16.1$ (mall), $3.2/1.6$ (covered/open parking).
- **HVAC controls:** Raising chilled-water supply or lowering condenser-water temperature by $1\ ^\circ\text{C}$ saves about $2\%$ to $3\%$ chiller power. PGBC Sec. 10.5 requires VSD cooling tower fans and enthalpy wheels ($\ge 60\%$ effectiveness on $90\%$ exhaust).
- **Motors and VFDs:** IEC 60034-30-1 classes: IE1 ($90\%$ to $92\%$ at $75\ \text{kW}$), IE2 ($93\%$ to $94\%$), IE3 ($94.5\%$ to $95.5\%$), IE4 ($95.5\%$ to $96.5\%$). Efficiency peaks near $75\%$ load and drops sharply below $40\%$. VFDs cut pump/fan speed ($N_s=120f/p$) instead of throttling excess head.
- **Power factor and tariffs:** Shunt capacitors supply leading reactive power $Q_c$ to cancel lagging $\text{kVAR}$, shrinking apparent power $S$ and line current $I$. Utility bills combine energy ($\text{PHP/kWh}$), 15- or 30-min peak demand ($\text{PHP/kW}$ or $\text{PHP/kVA}$, often ratcheted), and PF penalties below $0.85$ lagging. Peak shaving lowers $P_{\text{peak}}$; TOU shifting moves loads off-peak.
- **Compressed air and steam:** Roughly $80\%$ of compressor input leaves as heat ($10\%$ to $12\%$ useful work). Cutting discharge pressure by $14\ \text{kPa}$ ($2\ \text{psi}$) or intake temperature by $3\ ^\circ\text{C}$ saves about $1\%$ power; VSD trim cuts unload losses ($25\%$ to $35\%$ full load). Failed-open steam traps waste live steam; a $20\ ^\circ\text{C}$ flue-gas drop (above $130$ to $150\ ^\circ\text{C}$ acid dew point) raises boiler efficiency by about $1\%$.
- **CHP and CCHP:** Cogeneration (CHP) produces electricity and useful heat from one fuel ($70\%$ to $85\%$ utilization); trigeneration (CCHP) adds an absorption chiller. Topping cycles make power first (gas/steam turbine, IC engine); bottoming cycles supply high-temperature process heat first (kilns, furnaces).

## 2. Formulas

### Auditing, baselines and economics

$$1\ \text{kWh}=3{,}600\ \text{kJ}=0.0036\ \text{GJ},\quad E_{\text{fuel}}(\text{kWh}_{\text{eq}})=\frac{m_{\text{fuel}}\,\text{HHV}}{3{,}600\ \text{kJ/kWh}},\quad \text{EUI}=\frac{E_{\text{annual}}}{A_{\text{floor}}},\quad \text{SEC}=\frac{E_{\text{annual}}}{M_{\text{production}}}$$

$$\text{CUSUM}_n=\sum_{k=1}^{n}(E_{\text{actual},k}-E_{\text{baseline},k}),\quad \text{SPP}=\frac{C_0}{S_{\text{annual}}},\quad \text{NPV}=S_{\text{annual}}\left[\frac{1-(1+i)^{-n}}{i}\right]-C_0,\quad \text{SIR}=\frac{\text{PV}(\text{Savings})}{C_0}$$

Where $C_0$ is CAPEX ($\text{PHP}$), $S_{\text{annual}}$ is annual savings ($\text{PHP/yr}$), $i$ is discount rate, $n$ is life ($\text{yr}$), and $\text{LCC}=C_0+\text{PV}(\text{Energy})+\text{PV}(\text{O\&M})-\text{PV}(\text{Salvage})$.

### Building envelope, lighting and HVAC

$$\text{OTTV}=(1-\text{WWR})U_w\text{TD}_{\text{eq}}+\text{WWR}\,U_f\Delta T+\text{WWR}(\text{SF})(\text{SC}),\quad \text{LPD}=\frac{\sum P_{\text{lum}}}{A_{\text{floor}}},\quad \Delta P_{\text{tot}}=\Delta P_{\text{light}}\left(1+\frac{f_c}{\text{COP}}\right)$$

$$\text{EER}=3.41214\,\text{COP},\quad \frac{\text{kW}}{\text{TR}}=\frac{3.51685}{\text{COP}}=\frac{12}{\text{EER}},\quad \text{IPLV}_{\text{COP}}=0.01A+0.42B+0.45C+0.12D$$

$$\text{IPLV}_{\text{kW/TR}}=\left(\frac{0.01}{A}+\frac{0.42}{B}+\frac{0.45}{C}+\frac{0.12}{D}\right)^{-1}$$

Where $\text{SC}=\text{SHGC}/0.87$, $f_c\approx 0.8$ to $1.0$, and $A,B,C,D$ are ratings at $100\%,75\%,50\%,25\%$ load.

![[reem-ema-03-building-envelope-hvac-balance.webp|420]]
*Facade OTTV heat-gain split (left) and inverse kW/TR versus COP chiller IPLV shift (right).*

### Motors, VFDs and power factor correction

$$\Delta P=L_f P_{\text{rated}}\left(\frac{1}{\eta_{\text{old}}}-\frac{1}{\eta_{\text{new}}}\right),\quad \frac{Q_2}{Q_1}=\frac{N_2}{N_1},\quad \frac{H_2}{H_1}=\left(\frac{N_2}{N_1}\right)^2,\quad P_{\text{in, VFD}}=\frac{P_{\text{design}}}{\eta_{\text{VFD}}}\left(\frac{Q}{Q_{\text{design}}}\right)^3$$

![[reem-ema-04-vfd-affinity-vs-throttling.webp|420]]
*Normalized electrical power versus flow for damper throttling, inlet guide vanes, VFD with 30% static head, and pure-friction VFD.*

$$S=\sqrt{P^2+Q^2}=\frac{P}{\text{PF}},\quad Q_c=P(\tan\theta_1-\tan\theta_2),\quad \frac{\Delta P_{\text{loss}}}{P_{\text{loss},1}}=1-\left(\frac{\text{PF}_1}{\text{PF}_2}\right)^2$$

Where $L_f$ is load factor, $P$ ($\text{kW}$), $Q,Q_c$ ($\text{kVAR}$), $S$ ($\text{kVA}$), and $\theta=\arccos(\text{PF})$.

![[reem-ema-05-power-triangle-pf-correction.webp|420]]
*Power triangle before and after 221.3 kVAR correction (left) and kVAR/kW sizing curves (right).*

### Compressed air, steam recovery and cogeneration

$$\dot{m}_{\text{leak}}=C_d A P_{\text{abs}}\sqrt{\frac{k}{RT}}\left(\frac{2}{k+1}\right)^{\frac{k+1}{2(k-1)}},\quad \frac{\Delta P}{P_1}=\frac{T_{1,\text{old}}-T_{1,\text{new}}}{T_{1,\text{old}}}\ (T\text{ in K})$$

![[reem-ema-06-compressed-air-loss-breakdown.webp|420]]
*Compressed air electrical energy split (left) and choked orifice leak power versus diameter (right).*

$$x_f=\frac{h_{f1}-h_{f2}}{h_{fg2}},\quad \dot{Q}_{\text{fuel, saved}}=\frac{\dot{m}_f(h_{g2}-h_{\text{mu}})}{\eta_{\text{boiler}}},\quad \text{EUF}=\eta_e+\eta_q,\quad \text{PHR}=\frac{\dot{W}_e}{\dot{Q}_u},\quad \text{FESR}=1-\frac{1}{\frac{\eta_e}{\eta_{e,\text{ref}}}+\frac{\eta_q}{\eta_{q,\text{ref}}}}$$

Where $P_{\text{abs}}$ in $\text{Pa}$ (choked if $P_{\text{abs}}/P_{\text{atm}}>1.893$, $k=1.4$, $R=287.05\ \text{J}/(\text{kg}\cdot\text{K})$), $h$ in $\text{kJ/kg}$, and $\dot{Q}_{f,\text{SHP}}=\dot{W}_e/\eta_{e,\text{ref}}+\dot{Q}_u/\eta_{q,\text{ref}}$.

![[reem-ema-07-chp-vs-shp-energy-balance.webp|420]]
*Primary fuel balance comparing Separate Heat and Power (16.47 MW) against Gas-Turbine CHP (12.50 MW, 24.1% FESR).*

## 3. Worked answers

### 1. Facility baseline, RA 11285 tier and ECM economics
**Given:** $A=6{,}000\ \text{m}^2$, $M=24{,}000\ \text{t/yr}$; $2{,}800{,}000\ \text{kWh}$ at PHP 9.50/kWh; $180{,}000\ \text{L}$ diesel ($\rho=0.85\ \text{kg/L}$, $\text{HHV}=45{,}500\ \text{kJ/kg}$) at PHP 58/L; ECM $C_0=\text{PHP }4{,}800{,}000$ cuts electricity $10\%$ and diesel $8\%$, $n=8\ \text{yr}$, $i=10\%$.
$$E_{\text{elec}}=(2{,}800{,}000\ \text{kWh})(0.0036\ \text{GJ/kWh})=10{,}080.00\ \text{GJ}$$
$$E_{\text{fuel}}=\frac{(180{,}000\ \text{L})(0.85\ \text{kg/L})(45{,}500\ \text{kJ/kg})}{10^6\ \text{kJ/GJ}}=6{,}961.50\ \text{GJ}=1{,}933{,}750\ \text{kWh}_{\text{eq}}$$
$$E_{\text{tot}}=10{,}080.00+6{,}961.50=\boxed{17{,}041.5\ \text{GJ/yr}}=\boxed{4{,}733{,}750\ \text{kWh}_{\text{eq}}/\text{yr}}\ (\boxed{\text{Type 2 DE, CEM}})$$
$$\text{EUI}=\frac{4{,}733{,}750}{6{,}000}=\boxed{789.0\ \text{kWh}_{\text{eq}}/(\text{m}^2\cdot\text{yr})},\quad \text{SEC}=\frac{17{,}041.5}{24{,}000}=\boxed{0.710\ \text{GJ/t}}$$
$$S_{\text{annual}}=0.10(2{,}800{,}000)(9.50)+0.08(180{,}000)(58.00)=\text{PHP }3{,}495{,}200/\text{yr}$$
$$\text{SPP}=\frac{4{,}800{,}000}{3{,}495{,}200}=\boxed{1.37\ \text{yr}},\quad \text{PV}=3{,}495{,}200\left[\frac{1-1.10^{-8}}{0.10}\right]=\text{PHP }18{,}646{,}634$$
$$\text{NPV}=18{,}646{,}634-4{,}800{,}000=\boxed{\text{PHP }13.85\ \text{M}},\quad \text{SIR}=\frac{18{,}646{,}634}{4{,}800{,}000}=\boxed{3.89}$$

### 2. Facade OTTV and LED retrofit with HVAC interaction
**Given:** (a) $A=600\ \text{m}^2$, $\text{WWR}=0.40$, $U_w=1.80$, $\text{TD}_{\text{eq}}=15.0\ \text{K}$, $U_f=3.20$, $\Delta T=5.0\ \text{K}$, $\text{SF}=190\ \text{W/m}^2$, $\text{SC}=0.45$. (b) $2{,}000\ \text{m}^2$ office, $3{,}000\ \text{h/yr}$, $400$ lamps ($72\to 32\ \text{W}$), $\text{COP}=3.50$, $f_c=1.0$, PHP 10.50/kWh.
$$\text{OTTV}=(0.60)(1.80)(15.0)+(0.40)(3.20)(5.0)+(0.40)(190)(0.45)=16.20+6.40+34.20=\boxed{56.80\ \text{W/m}^2}$$
$$\dot{Q}_{\text{env}}=(56.80\ \text{W/m}^2)(600\ \text{m}^2)(10^{-3}\ \text{kW/W})=\boxed{34.08\ \text{kW}}$$
$$\text{LPD}:\ 14.40\to\frac{400(32\ \text{W})}{2{,}000\ \text{m}^2}=\boxed{6.40\ \text{W/m}^2}\ (\le 10.8\ \text{compliant})$$
$$\Delta E_{\text{tot}}=400(0.040\ \text{kW})(3{,}000\ \text{h})\left(1+\frac{1.0}{3.50}\right)=\boxed{61{,}714\ \text{kWh/yr}},\quad S=\boxed{\text{PHP }648{,}000/\text{yr}}$$

### 3. Chiller plant upgrade using AHRI 550/590 IPLV
**Given:** $300\ \text{TR}\times 2{,}400\ \text{h}=720{,}000\ \text{TR}\cdot\text{h/yr}$; old $\text{kW/TR}=0.78,0.72,0.76,0.92$; new $=0.62,0.50,0.44,0.52$; $C_0=\text{PHP }5{,}500{,}000$; PHP 10/kWh.
$$\text{IPLV}_{\text{old}}=\left(\frac{0.01}{0.78}+\frac{0.42}{0.72}+\frac{0.45}{0.76}+\frac{0.12}{0.92}\right)^{-1}=\boxed{0.758\ \text{kW/TR}}\ (\text{COP}=4.64)$$
$$\text{IPLV}_{\text{new}}=\left(\frac{0.01}{0.62}+\frac{0.42}{0.50}+\frac{0.45}{0.44}+\frac{0.12}{0.52}\right)^{-1}=\boxed{0.474\ \text{kW/TR}}\ (\text{COP}=7.42)$$
$$\Delta E=(720{,}000\ \text{TR}\cdot\text{h})(0.75833-0.47402\ \text{kW/TR})=\boxed{204{,}702\ \text{kWh/yr}}$$
$$S=\boxed{\text{PHP }2{,}047{,}020/\text{yr}},\quad \text{SPP}=\frac{5{,}500{,}000}{2{,}047{,}020}=\boxed{2.69\ \text{yr}}$$

### 4. High-efficiency motor replacement (IE1 to IE3)
**Given:** $P_{\text{rated}}=75\ \text{kW}$, $L_f=0.80$, $6{,}000\ \text{h/yr}$, $\eta_{\text{old}}=0.905$, $\eta_{\text{new}}=0.950$, $C_0=\text{PHP }145{,}000$, PHP 9/kWh.
$$\Delta P=(0.80)(75\ \text{kW})\left(\frac{1}{0.905}-\frac{1}{0.950}\right)=\boxed{3.14\ \text{kW}}$$
$$\Delta E=(3.1404\ \text{kW})(6{,}000\ \text{h})=\boxed{18{,}843\ \text{kWh/yr}},\quad S=\boxed{\text{PHP }169{,}584/\text{yr}},\quad \text{SPP}=\boxed{0.86\ \text{yr}}$$

### 5. Centrifugal fan VFD retrofit versus outlet damper
**Given:** $50\ \text{kW}$ fan, $6{,}000\ \text{h/yr}$ ($1{,}200\ \text{h}$ at $100\%$, $3{,}000\ \text{h}$ at $75\%$, $1{,}800\ \text{h}$ at $50\%$ flow); damper fractions $1.00,0.88,0.74$; pure friction, $\eta_{\text{VFD}}=0.97$, $C_0=\text{PHP }420{,}000$, PHP 9.50/kWh.
$$E_{\text{damper}}=50\left[(1.00)(1{,}200)+(0.88)(3{,}000)+(0.74)(1{,}800)\right]=\boxed{258{,}600\ \text{kWh/yr}}$$
$$E_{\text{VFD}}=\frac{50}{0.97}\left[(1.00)^3(1{,}200)+(0.75)^3(3{,}000)+(0.50)^3(1{,}800)\right]=\boxed{138{,}692\ \text{kWh/yr}}$$
$$\Delta E=\boxed{119{,}908\ \text{kWh/yr}}\ (46.4\%),\quad S=\boxed{\text{PHP }1{,}139{,}126/\text{yr}},\quad \text{SPP}=\boxed{0.37\ \text{yr}}$$

### 6. Industrial power factor correction
**Given:** $P=400\ \text{kW}$, $\text{PF}_1=0.75\to\text{PF}_2=0.95$ lagging, demand PHP 450/(kVA$\cdot$mo), capacitor PHP 1,800/kVAR.
$$Q_c=400(0.88192-0.32868)=\boxed{221.3\ \text{kVAR}},\quad \Delta S=400\left(\frac{1}{0.75}-\frac{1}{0.95}\right)=\boxed{112.3\ \text{kVA}}$$
$$\%\Delta P_{\text{loss}}=\left[1-\left(\frac{0.75}{0.95}\right)^2\right]100\%=\boxed{37.7\%},\quad S=(112.28)(450)(12)=\boxed{\text{PHP }606{,}316/\text{yr}},\quad \text{SPP}=\boxed{0.66\ \text{yr}}$$

### 7. Compressed air choked leaks and intake cooling
**Given:** (a) $12$ leaks, $d=3.0\ \text{mm}$, $C_d=0.65$, $700\ \text{kPa}$ gauge ($P_{\text{atm}}=101.325\ \text{kPa}$, $25\ ^\circ\text{C}$), $6.2\ \text{kW}/(\text{m}^3/\text{min})$ FAD, $6{,}000\ \text{h/yr}$, PHP 9/kWh. (b) $110\ \text{kW}$, intake $40\to 28\ ^\circ\text{C}$.
$$\dot{m}_1=(0.65)\frac{\pi(0.003)^2}{4}(801{,}325\ \text{Pa})\sqrt{\frac{1.4}{(287.05)(298.15)}}\left(\frac{2}{2.4}\right)^3=0.008617\ \text{kg/s}$$
$$\dot{V}_{\text{FAD, tot}}=12\left(\frac{0.008617}{1.1839}\right)(60)=\boxed{5.24\ \text{m}^3/\text{min}},\quad P_{\text{leak}}=\boxed{32.5\ \text{kW}},\quad \text{Cost}=\boxed{\text{PHP }1{,}754{,}576/\text{yr}}$$
$$\%\text{ Saved}=\frac{313.15-301.15}{313.15}=\boxed{3.83\%},\quad \Delta P=\boxed{4.22\ \text{kW}},\quad S=\boxed{\text{PHP }227{,}623/\text{yr}}$$

### 8. Flash steam recovery from high-pressure condensate
**Given:** $\dot{m}_c=3{,}600\ \text{kg/h}$ ($1.0\ \text{kg/s}$) at $1.0\ \text{MPa}$ abs ($h_{f1}=762.51\ \text{kJ/kg}$) to $0.20\ \text{MPa}$ abs ($h_{f2}=504.71$, $h_{fg2}=2{,}201.6$, $h_{g2}=2{,}706.3\ \text{kJ/kg}$); $h_{\text{mu}}=104.83\ \text{kJ/kg}$, $\eta_{\text{boiler}}=0.82$, $5{,}000\ \text{h/yr}$, PHP 1,150/GJ.
$$x_f=\frac{762.51-504.71}{2{,}201.6}=\boxed{11.71\%},\quad \dot{m}_f=(0.11710)(3{,}600\ \text{kg/h})=\boxed{421.6\ \text{kg/h}}$$
$$\dot{Q}_{\text{fuel, saved}}=\frac{(0.11710\ \text{kg/s})(2{,}706.3-104.83\ \text{kJ/kg})}{0.82}=\boxed{371.5\ \text{kW}},\quad S=\boxed{\text{PHP }7{,}689{,}884/\text{yr}}$$

### 9. Gas-turbine CHP performance and FESR
**Given:** $\dot{Q}_f=12.50\ \text{MW}$, $\dot{W}_e=4.00\ \text{MW}$, $\dot{Q}_u=5.50\ \text{MW}$, $7{,}500\ \text{h/yr}$; $\eta_{e,\text{ref}}=0.40$, $\eta_{q,\text{ref}}=0.85$.
$$\eta_e=\boxed{32.0\%},\quad \eta_q=\boxed{44.0\%},\quad \text{EUF}=\boxed{76.0\%},\quad \text{PHR}=\frac{4.00}{5.50}=\boxed{0.727}$$
$$\dot{Q}_{f,\text{SHP}}=\frac{4.00}{0.40}+\frac{5.50}{0.85}=\boxed{16.47\ \text{MW}},\quad \text{FESR}=\frac{16.4706-12.50}{16.4706}=\boxed{24.1\%},\quad E_{\text{saved}}=\boxed{29{,}779\ \text{MWh}_{\text{th}}/\text{yr}}$$

## 4. Traps

- **Omitting fuel in RA 11285 classification:** Convert diesel, bunker oil, and LPG to $\text{kWh}_{\text{eq}}$ and add to electricity before assigning a DE tier. Check whether the stem cites 2019 statutory bands or 2024 DOE DC2023-12-0037 industrial bands.
- **Forgetting fuel density:** Convert fuel volume ($\text{L}$) to mass ($\text{kg}$) via $\rho$ before multiplying by $\text{HHV}$ ($\text{kJ/kg}$).
- **OTTV wall area weight:** Multiply opaque wall conduction by $(1-\text{WWR})$, not $\text{WWR}$, and divide $\text{W}$ by $1{,}000$ for $\text{kW}$.
- **Missing HVAC cooling interaction:** In cooled tropical buildings, every $1\ \text{kW}$ of lighting cut saves $1+f_c/\text{COP}$ kW total (heated climates incur a heating penalty).
- **Arithmetic mean for $\text{kW/TR}$ IPLV:** AHRI 550/590 weights ($0.01,0.42,0.45,0.12$) combine linearly for COP/EER, but harmonically for $\text{kW/TR}$.
- **Motor efficiency subtraction and missing $L_f$:** Use $L_f P_{\text{rated}}(1/\eta_{\text{old}}-1/\eta_{\text{new}})$, never $P_{\text{rated}}(\eta_{\text{new}}-\eta_{\text{old}})$.
- **Cubic VFD law under static head:** $P\propto Q^3$ holds only in pure-friction systems; high elevation or boiler pressure head cuts savings sharply.
- **Capacitors do not cut active power $P$:** Shunt capacitors cut $Q$, $S$, and $I$ (demand charges and $I^2R$ losses), leaving shaft load $P$ unchanged.
- **Celsius in intake air cooling:** Use kelvin in $(T_{1,\text{old}}-T_{1,\text{new}})/T_{1,\text{old}}$; Celsius inflates savings nearly tenfold.
- **Gauge pressure in steam tables and choked leaks:** Always add $P_{\text{atm}}=101.325\ \text{kPa}$ before looking up $h_f,h_{fg}$ or computing orifice flow.
- **Confusing EUF with FESR:** High EUF compares total output to CHP fuel; only $\text{FESR}>0$ proves primary fuel savings over separate grid power and a boiler.
- **Simple Payback ignoring asset life:** Use NPV, SIR, or LCC when comparing ECMs with different lifetimes.
