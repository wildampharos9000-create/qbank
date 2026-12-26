---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Basic Occupational Safety and Health
topic: "OSH legislation, HIRAC & industrial hygiene"
drill: bosh-osh-legislation-hirac-and
board-subject: MESL
tags:
  - basic-occupational-safety-and-health
  - reviewer
  - ra-11058
  - hirac
  - industrial-hygiene
  - loto
---
# OSH legislation, HIRAC & industrial hygiene - Reviewer

> [!abstract] What this lesson asks for
> - Match Philippine OSH laws (PD 442, OSHS Rules 1020-1960, RA 11058, DO 198-18), DOLE agencies, health issuances, worker rights, and DO 198-18 fines.
> - Determine Safety Officer tiers (SO1-SO4) and minimum staffing from risk class and worker count.
> - Apply Heinrich, Bird, and Reason causation models, Rule 1050 deadlines, Rule 1053.02 dangerous occurrences, and PD 626 ECP rules.
> - Compute $FR$, $SR$, $ADC$, and OSHA $TRIR$ with Rule 1055.01 scheduled time charges.
> - Score inherent and residual risk on a $5\times5$ HIRAC matrix and link controls to ISO 45001 PDCA.
> - Compute 8-hour chemical TWA, $\text{ppm}$-to-$\text{mg/m}^3$, additive index $E_m$, noise dose (OSHS vs. NIOSH), WBGT, and dilution airflow.
> - Verify 6-step LOTO, PRCS 4-gas testing order, fall clearance, ERT sub-teams, and Rule 1080 PPE.

Full treatment, derivations, and every worked step: [[OSH legislation, HIRAC & industrial hygiene]].

## 1. Terms

- **Statutory hierarchy:** PD 442 (Labor Code) authorizes DOLE to enforce the OSHS (Rules 1000-1990). RA 11058 and DO 198-18 (IRR, with Labor Advisory 04-19) add daily fines, risk-based Safety Officer staffing, and enforceable worker rights for private establishments and private contractors on public projects.
- **DOLE agencies:** BWC (policy/standards), OSHC (research, testing, training accreditation), ECC (compensation policy/appeals), Regional Offices (inspections, Work Stoppage Orders).
- **Mandatory health programs:** DO 53-03 (Drug-Free, $\ge10$ workers), DO 73-05 (TB), DO 102-10 (HIV/AIDS), DA 05-10 (Hepatitis B).
- **Key OSHS Rules:** 1020 registration, 1030 Safety Officers, 1040 Safety Committee (meets monthly), 1050 accident reporting, 1070 environment (1074 noise, 1075 lighting, 1076 ventilation, 1077 annual WEM), 1080 PPE, 1160 boilers, 1170 pressure vessels, 1200 machine guarding, 1940 fire protection ($\ge2$ exits/floor), 1960 health personnel.
- **Safety Officer (SO) tiers:** Must be organic employees (external SO3/SO4 consultants allowed up to 1 year while training). **SO1:** 8h orientation + 2h trainers. **SO2:** 40h BOSH/COSH. **SO3:** 40h + 48h advanced + 2 yr experience. **SO4:** 40h + 80h advanced + 320 aggregate h + 4 yr as SO3.
- **Worker rights (RA 11058):** Know hazards, refuse unsafe work under imminent danger, report accidents, and receive free PPE. All workers complete a free, paid 8h Workers' OSH Seminar.

![[bosh-osh-01-ra11058-so-matrix-penalties.webp|420]]
*DO 198-18 Sec. 14 SO staffing matrix and Sec. 29 daily fine schedule (PHP 100,000 cap).*

- **Causation models:** Heinrich's Domino Theory (1931): **1:29:300** (major : minor : no-injury). Bird's Loss Causation (1969): starts with lack of management control, **1:10:30:600** (serious : minor : property damage : near miss). Reason's Swiss Cheese: aligned latent (management) and active (frontline) holes defeat defense layers.

![[bosh-osh-02-accident-pyramids-swiss-cheese.webp|420]]
*Bird (1:10:30:600) vs. Heinrich (1:29:300) triangles and Reason's Swiss Cheese model.*

- **Rule 1050 deadlines & 1053.02 dangerous occurrences:** Notify DOLE in **24 h** for fatal/PTD; WAIR due **20th of next month**; AEDR due **Jan 20 next year** (even with zero accidents). Six dangerous occurrences (Form IP-6, no injury needed): boiler explosion, receiver explosion, bursting grinding wheel, crane/hoist collapse, structural fire/explosion, electrical short circuit/failure.
- **ECP (PD 626):** Tax-exempt SSS/GSIS benefits from day 1. Notify employer in **5 days**; claim in **3 years**. Disqualifiers: intoxication, notorious negligence, willful self-injury. TTD $\le120$ days; PHP 30,000 funeral benefit.
- **HIRAC & ISO 45001:2018:** Hazard is harm potential; risk combines likelihood ($L$) and severity ($S$). Six classes: safety, chemical, physical, biological, ergonomic, psychosocial. ISO 45001 (replacing OHSAS 18001) uses PDCA.

![[bosh-osh-03-hirac-risk-matrix-pdca.webp|420]]
*Five-by-five HIRAC matrix ($R=L\times S$) and ISO 45001 PDCA cycle.*

- **Industrial hygiene (AREC) & TLVs:** Anticipation, Recognition, Evaluation, Control; annual WEM (Rule 1077). **TLV-TWA:** 8h/40h average. **TLV-STEL:** 15 min (max 4x/day, 60 min apart). **TLV-C:** ceiling never exceeded. **IDLH:** immediate life threat (needs SCBA/supplied-air).
- **LOTO (29 CFR 1910.147):** (1) prepare/notify, (2) orderly shutdown, (3) isolate, (4) personal lock and tag, (5) release/restrain stored energy, (6) verify zero energy (try-test, live-dead-live).
- **PRCS (29 CFR 1910.146):** Test top, middle, bottom in order: (1) **$\text{O}_2$ (19.5%-23.5%)**, (2) **flammables ($<10\%$ LEL)**, (3) **toxics ($<$PEL/TLV)**. Roles: Entrant, Attendant (stays outside), Entry Supervisor.

![[bosh-osh-05-loto-prcs-workflow.webp|420]]
*Six-step LOTO workflow and PRCS gas stratification with 1-2-3 testing order.*

- **EPP & PPE (Rule 1080):** Fire Brigade required at **$\ge50$ workers** (RA 9514); drills **$\ge2$/year**. Eight ERT teams: Communication, Search & Rescue, Fire Brigade, Utility Control, Security, Salvage, Transport, Finance/Insurance. Hard hats: Class G (2,200 V), Class E (20,000 V), Class C (impact only).

![[bosh-osh-06-epp-ert-org.webp|420]]
*Four-phase emergency cycle and 8-sub-team ERT chart.*

## 2. Formulas

**Incident metrics (Rule 1050/1055.01; OSHA):**
$$FR=\frac{\text{Injuries}\times10^6}{H},\quad SR=\frac{\text{Days}\times10^6}{H},\quad ADC=\frac{SR}{FR},\quad TRIR=\frac{\text{Cases}\times200{,}000}{H}$$
Scheduled charges (days): Death/PTD $=6{,}000$, arm above elbow $=4{,}500$, hand $=3{,}000$, eye $=1{,}800$, thumb $=600$.

**HIRAC ($5\times5$ matrix):** $R=L\times S$ (1-4 Low, 5-9 Medium, 10-16 High, 20-25 Extreme).

**Chemical exposure ($25^\circ\text{C}$, $1\text{ atm}$, $V_m=24.45\text{ L/mol}$):**
$$\text{TWA}=\frac{\sum C_i t_i}{8\text{ h}},\qquad E_m=\sum\frac{C_i}{\text{TLV}_i}\le1.0,\qquad C_{\text{mg/m}^3}=\frac{C_{\text{ppm}}\times MW}{24.45}$$

**Noise (OSHS Rule 1074 vs. NIOSH):**
$$T_{\text{OSHS}}=\frac{8}{2^{(L-90)/5}},\qquad T_{\text{NIOSH}}=\frac{8}{2^{(L-85)/3}},\qquad D=100\sum\frac{C_i}{T_i}\le100\%$$
$\text{TWA}_{\text{dBA}}=90+16.61\log_{10}(D/100)$; $\text{Atten}_{\text{eff}}=(\text{NRR}-7)/2$; impact limit $=140\text{ dB}$.

![[bosh-osh-04-noise-tlv-wbgt-curves.webp|420]]
*Permissible noise duration curves (OSHS vs. NIOSH) and shift TLV boundaries.*

**WBGT, dilution ventilation, fall clearance:**
$$\text{WBGT}_{\text{in}}=0.7t_{\text{nwb}}+0.3t_g,\qquad \text{WBGT}_{\text{out}}=0.7t_{\text{nwb}}+0.2t_g+0.1t_{\text{db}}$$
$$Q=\frac{G\times10^6\times K}{C_{\text{TLV}}},\qquad H_{\text{clear,min}}=L_{\text{lanyard}}+L_{\text{decel}}+H_{\text{D-ring}}+SF$$
Units: $Q,G$ in $\text{m}^3/\text{h}$, $C_{\text{TLV}}$ in ppm, $K=1\text{-}10$, temps in $^\circ\text{C}$, lengths in m. Rule 1075.04 lighting: yards 20 lux, corridors/warehouses 50 lux, engine/boiler rooms 100 lux, offices 300 lux, fine work 500 lux, extra-fine 1,000 lux.

## 3. Worked answers

**1. DO 198-18 staffing & fines** (160 workers, High Risk; repeat missing SO, signage, LOTO/PTW):
- Staffing (100-199, High Risk): $\boxed{1\text{ SO2 and }1\text{ SO3}}$
- Repeat SO fine: $40{,}000(1+0.50)=\text{PHP }60{,}000\text{/day}$
- Raw sum: $60{,}000+30{,}000+40{,}000=\text{PHP }130{,}000\text{/day}$
- Capped fine (Sec. 29): $\boxed{\text{PHP }100{,}000.00\text{/day}}$

**2. $FR$, $SR$, $ADC$, $TRIR$:**
(a) $H=550{,}000\text{ h}$, 15 injuries, 250 lost days:
- $FR=(15\times10^6)/550{,}000=\boxed{27.27}$
- $SR=(250\times10^6)/550{,}000=\boxed{454.55}$
- $ADC=250/15=\boxed{16.67\text{ days/injury}}$
- $TRIR=(15\times200{,}000)/550{,}000=\boxed{5.45}$

(b) 400 workers $\times$ 2,000 h/yr; 3 temp injuries (18, 12, 30 d) + 1 hand loss (45 hospital d; scheduled $=3{,}000$ d):
- $H=800{,}000\text{ h}$; Days $=18+12+30+3{,}000=3{,}060\text{ d}$
- $FR=(4\times10^6)/800{,}000=\boxed{5.00}$
- $SR=(3{,}060\times10^6)/800{,}000=\boxed{3{,}825.00}$
- $ADC=3{,}060/4=\boxed{765.00\text{ days/injury}}$

**3. HIRAC** ($L=4\to1$, $S=5$):
- $R_{\text{init}}=4\times5=\boxed{20\text{ (Extreme)}}$
- $R_{\text{res}}=1\times5=\boxed{5\text{ (Medium/ALARP)}}$
- Reduction: $(20-5)/20\times100\%=\boxed{75.0\%}$

**4. Chemical TWA & $E_m$** (toluene $MW=92.14$, TLV=50 ppm: 60 ppm/3h, 40/3h, 15/2h; xylene TWA=35 ppm, TLV=100):
- $\text{TWA}_{\text{tol}}=(180+120+30)/8=\boxed{41.25\text{ ppm}}$
- $C_{\text{mg/m}^3}=(41.25\times92.14)/24.45=\boxed{155.45\text{ mg/m}^3}$
- $E_m=41.25/50+35/100=\boxed{1.175>1.0\text{ (Exceeds limit)}}$

**5. Noise, WBGT, ventilation:**
(a) 2.5 h at 95 dBA, 3.0 h at 90 dBA, 2.5 h at 82 dBA:
- $D_{\text{OSHS}}=100(2.5/4.00+3.0/8.00)=\boxed{100.0\%\text{ (TWA }90.0\text{ dBA)}}$
- $D_{\text{NIOSH}}=100(2.5/0.794+3.0/2.520+2.5/16.00)=\boxed{449.7\%}$

(b) $t_{\text{nwb}}=26.5^\circ\text{C}$, $t_g=38.0^\circ\text{C}$, $t_{\text{db}}=34.0^\circ\text{C}$:
- $\text{WBGT}_{\text{in}}=0.7(26.5)+0.3(38.0)=\boxed{29.95^\circ\text{C}}$
- $\text{WBGT}_{\text{out}}=0.7(26.5)+0.2(38.0)+0.1(34.0)=\boxed{29.55^\circ\text{C}}$

(c) MEK 0.50 L/h, $MW=72.11$, $\text{SG}=0.805$, TLV=200 ppm, $K=4$:
- $\dot{n}=(0.50\times0.805\times1{,}000)/72.11=5.582\text{ mol/h}$
- $G=5.582\times0.02445=0.1365\text{ m}^3\text{/h}$
- $Q=(0.1365\times10^6\times4)/200=\boxed{2{,}730\text{ m}^3\text{/h}\;(0.758\text{ m}^3\text{/s})}$

**6. Confined space & fall clearance:**
(a) $\text{O}_2=19.2\%$, 4% LEL, 2 ppm $\text{H}_2\text{S}$: $\boxed{\text{No-Go (O}_2<19.5\%\text{)}}$
(b) Available 5.00 m; $L_{\text{lanyard}}=1.80$, $L_{\text{decel}}=1.07$, $H_{\text{D-ring}}=1.50$, $SF=0.90\text{ m}$:
- $H_{\text{clear,min}}=1.80+1.07+1.50+0.90=\boxed{5.27\text{ m}>5.00\text{ m (Use SRL)}}$

## 4. Traps

1. **DOLE $10^6$ vs. OSHA $200{,}000$ base:** Always use $10^6$ for $FR$/$SR$ unless OSHA $TRIR$ is requested.
2. **Scheduled vs. actual days:** Scheduled charges replace actual days for permanent disability; never add both.
3. **AEDR with zero accidents:** Still due on or before Jan 20.
4. **Fine cap:** Concurrent DO 198-18 fines (including +50% repeats) cap at **PHP 100,000/day**.
5. **SO outsourcing:** SOs must be organic employees; external SO3/SO4 consultants cap at **1 year**.
6. **RA 11058 scope:** Private establishments and private contractors on public projects only; public offices follow CSC-DOH-DOLE rules.
7. **Additive TLVs & TWA denominator:** Check $E_m\le1.0$ for same-organ mixtures; always divide 8h TWA by **8 h**.
8. **Linear dBA averaging:** Never average dBA arithmetically; sum $C_i/T_i$.
9. **OSHS 5 dB vs. NIOSH 3 dB:** 95 dBA allows 4.0 h (OSHS) vs. 0.79 h (NIOSH).
10. **APR in low $\text{O}_2$/IDLH:** APRs supply no oxygen; use SCBA/supplied-air below 19.5% $\text{O}_2$.
11. **PRCS testing order:** Always **$\text{O}_2$**, then **% LEL**, then **toxics** (top, middle, bottom). Low $\text{O}_2$ causes false-low LEL readings.
12. **Rescuer fatalities:** Attendants never enter to rescue; use non-entry retrieval or SCBA rescue.
13. **E-stop or tag alone:** E-stops are control circuits, not isolators; tags do not block startup; skipping Step 6 try-test causes fatalities.
14. **ECP disqualifiers & body belts:** Intoxication, notorious negligence, and willful self-injury void PD 626 claims. Body belts are prohibited for fall arrest.
