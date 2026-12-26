---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Basic Occupational Safety and Health
topic: "Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces"
drill: bosh-workplace-safety-machine-guarding
board-subject: MESL
tags:
  - basic-occupational-safety-and-health
  - reviewer
  - bosh
  - mesl
---

# Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces - Reviewer

> [!abstract] What this lesson asks for
> - OSHS Rule 1060 and PSME Code dimensions for guardrails, workrooms, stairs, and clearances.
> - PFAS fall clearance, swing-fall drop, and 4:1 ladder sizing.
> - Machine hazard zones, guard types, grinder gaps, $W_{\max}$, and light-curtain safety distance $D_s$.
> - Electric shock currents, GFCI vs. breaker behavior, NFPA 70E boundaries, and overhead MAD.
> - LOTO 6+3 steps, group lockbox rules, capacitor discharge ($5RC$), and pneumatic energy.
> - Confined-space classification, 1-2-3 gas testing, vapor stratification, and purge time.
> - JSA, cross-referenced PTW, and OSHS / ANSI Z535 color codes.

Full treatment, derivations and every worked step: [[Workplace Safety, Machine Guarding, Lockout-Tagout (LOTO), and Confined Spaces]].

## 1. Terms

- **Standard guardrail (OSHS Rule 1060 / OSHA 1910.29):** Top rail $\ge 1,000\text{ mm}$ indoor SI ($42\text{ in.}\pm3\text{ in.}$ exposed edges), rated $890\text{ N}$ ($200\text{ lbf}$); midrail halfway, rated $667\text{ N}$ ($150\text{ lbf}$); toe board $\ge 100\text{ mm}$ high with $\le 6\text{ mm}$ gap.
- **Workroom baselines (PSME Code / OSHS):** Ceiling $\ge 3,000\text{ mm}$; volume $12\text{ m}^3/\text{person}$ ($424\text{ ft}^3/\text{person}$); roof setback $\ge 6\text{ ft}$ ($1.83\text{ m}$); boiler catwalk $\ge 455\text{ mm}$ wide; overhead pipe $\ge 2,290\text{ mm}$; stairs $30^\circ\text{-}50^\circ$, handrail $800\text{-}900\text{ mm}$.
- **PFAS (ABCD):** Anchorage ($22.2\text{ kN}$ / $5,000\text{ lbf}$ OSHA; $2,730\text{ kg}$ / $6,000\text{ lb}$ COSH hardware), Body wear (full-body harness only), Connecting device (energy absorber capping MAF at $8.0\text{ kN}$, free fall $\le 1.8\text{ m}$), Descent/rescue plan (within 15 min). Triggers: $1.2\text{ m}$ ($4\text{ ft}$) general industry, $1.8\text{ m}$ ($6\text{ ft}$) construction, $3.0\text{ m}$ ($10\text{ ft}$) scaffolds.
- **Machine hazard zones (OSHA 1910.212 / OSHS Rule 1200):** Point of operation, power transmission apparatus (belts, pulleys, gears, flywheels), and other moving parts. An **ingoing nip point** is where counter-rotating rolls mesh or a belt meets a pulley.
- **Guard classes:** Fixed (bolted, first choice), interlocked (fail-safe switch), adjustable (manual), self-adjusting (spring/gravity). **Devices:** Presence-sensing (only on mid-stroke-stopping machines), two-hand control ($\le 0.5\text{ s}$ sync), pullback/restraint, safety gates.
- **Grinder clearances (OSHA 1910.215):** Work rest $\le 3\text{ mm}$ ($1/8\text{ in.}$); tongue guard $\le 6\text{ mm}$ ($1/4\text{ in.}$). Ring-test vitrified wheels before mounting.
- **Shock thresholds (60 Hz AC):** Perception $1\text{-}5\text{ mA}$; Class A GFCI $4\text{-}6\text{ mA}$ ($\le 25\text{ ms}$); let-go $10\text{-}20\text{ mA}$; respiratory paralysis $20\text{-}50\text{ mA}$; ventricular fibrillation $50\text{-}200\text{ mA}$; burns $>200\text{ mA}$.
- **NFPA 70E boundaries ($\ge 50\text{ V}$):** Limited Approach (escort required), Restricted Approach (qualified, shock PPE), Arc-Flash Boundary ($1.2\text{ cal/cm}^2$ or $5.0\text{ J/cm}^2$). Overhead MAD: $3.05\text{ m}$ ($10\text{ ft}$) up to $50\text{ kV}$, plus $10\text{ mm/kV}$ above $50\text{ kV}$.
- **LOTO (OSHA 29 CFR 1910.147):** Isolates electrical, pneumatic, hydraulic, mechanical/gravitational, thermal, and chemical energy via mechanical devices (disconnects, valves, blinds). **6-step apply:** Prepare, Shutdown, Isolate, Lock/Tag, Release Stored Energy, Try-Test. **3-step restore:** Inspect/re-guard, clear/notify crew, remove own lock and re-energize.
- **Group LOTO and removal:** Master keys sit inside a **Group Lockbox** locked by every worker (one person, one lock, one key). Oncoming shift locks on before offgoing removes. Emergency lock cutting requires verifying absence, attempting contact, and notifying before return. Tagout ties resist $\ge 222\text{ N}$ ($50\text{ lbf}$). **DBB:** two closed block valves with an open bleed valve between them, plus a slip/spectacle blind.
- **Confined spaces (OSHA 29 CFR 1910.146):** NPCS (no hazards); PRCS (atmospheric, engulfment, configuration, or serious hazard); Alternate Entry (c)(5) (atmosphere only, controlled by continuous ventilation); Reclassification (c)(7) (no atmospheric hazard, physical hazards eliminated externally).
- **1-2-3 gas test (top, middle, bottom):** (1) $\text{O}_2$: $19.5\%\text{-}23.5\%$; (2) flammables: $<10\%$ LEL ($0\%$ Hot Work); (3) toxics below PEL/TLV ($\text{CO}$: PEL $50\text{ ppm}$, TLV $25\text{ ppm}$, IDLH $1,200\text{ ppm}$; $\text{H}_2\text{S}$: ceiling $20\text{ ppm}$, TLV $1\text{ ppm}$, IDLH $100\text{ ppm}$, olfactory fatigue $>100\text{ ppm}$).
- **Rescue hierarchy:** Self-rescue, non-entry rescue (harness, winch/tripod; mandatory $>1.5\text{ m}$ vertical), entry rescue (SCBA team, last resort).
- **JSA, PTW, and color codes:** 4-step JSA (select, break down, identify hazards, assign controls). Cross-referenced PTW stops SIMOPS (no fuel-line breaking within $11\text{ m}$ of Hot Work). OSHS/ANSI Z535: Red (danger/fire/E-stop), Orange (moving parts/guard interiors), Yellow (caution/aisles), Green (first aid/egress), Blue (mandatory PPE/notice).

![[bosh-safety-06-integrated-ptw-jsa-color-codes.webp|420]]
*Integrated turnaround workflow and OSHS Rule 1060 / ANSI Z535 safety color codes.*

## 2. Formulas

**Fall Protection and Ladder Geometry**

$$H_{\text{clear,min}}=L_{\text{lanyard}}+L_{\text{decel}}+H_{\text{D-ring}}+SF,\qquad \Delta y_{\text{swing}}=r-\sqrt{r^2-x^2}$$

$$d=\frac{H}{4},\qquad \theta=\arctan(4)\approx75.96^\circ,\qquad L_{\text{total,min}}=\sqrt{H^2+d^2}+0.9\text{ m}$$

Typical: $L_{\text{lanyard}}=1.80\text{ m}$, $L_{\text{decel}}=1.07\text{ m}$, $H_{\text{D-ring}}=1.50\text{ m}$, $SF=0.90\text{ m}$; $r$ lifeline length, $x$ horizontal offset, $H$ vertical height (m).

![[bosh-safety-01-fall-clearance-ladder-geometry.webp|420]]
*PFAS fall-clearance stack ($5.27\text{ m}$) and 4:1 ladder setup geometry.*

**Machine Guarding Clearances and Safety Distances**

$$W_{\max}=\frac{1}{4}\text{ in.}+\frac{D}{8}\quad(1.5\le D\le31.5\text{ in.}),\qquad D_s=K(T_s+T_c+T_r+T_{bm})+D_{pf}$$

$K=1.6\text{ m/s}$ (OSHA/ANSI) or $2.0\text{ m/s}$ (ISO 13855, $D_s\le500\text{ mm}$); times in s; $D_{pf,\text{ANSI}}=3.4(S-7\text{ mm})$; $C_{\text{ISO}}=8(S-14\text{ mm})$ ($S$ in mm). PSME Code guards transmission parts within $2,100\text{ mm}$ of floor; remote lubrication $\ge300\text{ mm}$ away.

![[bosh-safety-02-machine-guarding-nip-points-distances.webp|420]]
*Ingoing nip points, PSME/OSHA clearances, and OSHA 1910.217 barrier opening curve.*

**Electrical Shock and LOTO Stored Energy**

$$I=\frac{V}{R_{\text{body}}},\qquad V(t)=V_0e^{-t/\tau},\qquad \tau=RC,\qquad t_{\text{safe}}=-\tau\ln\left(\frac{V_{\text{safe}}}{V_0}\right),\qquad t_{5\tau}=5RC$$

$$E_{\text{elec}}=\frac{1}{2}CV_0^2,\qquad E_{\text{pneu}}=P_1V\ln\left(\frac{P_1}{P_{\text{atm}}}\right)-(P_1-P_{\text{atm}})V$$

$R_{\text{body}}$: dry $10\text{-}100\text{ k}\Omega$, wet $0.5\text{-}1\text{ k}\Omega$; $V_{\text{safe}}=50\text{ V}$; $R$ in $\Omega$, $C$ in F, $E_{\text{elec}}$ in J; $P_1,P_{\text{atm}}$ in kPa abs, $V$ in $\text{m}^3$, $E_{\text{pneu}}$ in kJ.

![[bosh-safety-03-electrical-shock-arc-boundaries.webp|420]]
*60 Hz AC shock current physiology scale and NFPA 70E boundaries.*

![[bosh-safety-04-loto-energy-isolation-group-lockbox.webp|420]]
*Group LOTO lockbox and Double-Block-and-Bleed (DBB) with slip blind.*

**Confined-Space Stratification and Purge Ventilation**

$$\text{SG}_{\text{vapor}}=\frac{M_{\text{gas}}}{28.97},\qquad C(t)=C_0e^{-Qt/V}=C_0e^{-N_{\text{AC}}},\qquad t=\frac{V}{Q}\ln\left(\frac{C_0}{C_{\text{target}}}\right)$$

$\text{SG}<1$ top, $\approx1$ mid, $>1$ bottom. $V$ in $\text{m}^3$, $Q$ in $\text{m}^3/\text{min}$, $t$ in min. Benchmarks: $1\text{ AC}=63.2\%$, $3\text{ AC}=95.0\%$, $5\text{ AC}=99.3\%$, $7\text{ AC}=99.9\%$ removed.

![[bosh-safety-05-confined-space-ventilation-purge.webp|420]]
*Well-mixed exponential purge curve and vapor-density stratification chart.*

## 3. Worked answers

**1. Fall clearance, swing fall, ladder.** $H=4.80\text{ m}$, anchor $5.80\text{ m}$, $r=3.00\text{ m}$, $x=1.80\text{ m}$.

- $H_{\text{clear,min}}=1.80+1.07+1.50+0.90=5.27\text{ m}$
- $\text{Margin}=5.80-5.27=+0.53\text{ m}\quad\boxed{\text{Adequate}}$
- $\Delta y_{\text{swing}}=3.00-\sqrt{3.00^2-1.80^2}=\boxed{0.600\text{ m}}$
- $d=4.80/4=\boxed{1.20\text{ m}}$, $\theta=\arctan(4)=\boxed{75.96^\circ}$
- $L_{\text{total,min}}=\sqrt{4.80^2+1.20^2}+0.90=\boxed{5.85\text{ m}}$ (use $6.0\text{ m}$ ladder)

**2. Light curtain and barrier slot.** $S=20\text{ mm}$, $T_s=180\text{ ms}$, $T_c=25\text{ ms}$, $T_r=15\text{ ms}$, $T_{bm}=10\text{ ms}$; $D=6.5\text{ in.}$, $W_{\text{actual}}=1.25\text{ in.}$

- $T_{\text{total}}=0.180+0.025+0.015+0.010=0.230\text{ s}$
- $D_{s,\text{ANSI}}=1.6(0.230)+3.4(20-7)/1000=\boxed{412.2\text{ mm}}$
- $D_{s,\text{ISO}}=2.0(0.230)+8(20-14)/1000=\boxed{508.0\text{ mm}}$
- $W_{\max}=0.25+6.5/8=1.0625\text{ in.}<1.25\text{ in.}\quad\boxed{\text{FAILS}}$

**3. Shock current at 230 V.** $R_{\text{dry}}=10\text{ k}\Omega$, $R_{\text{wet}}=1\text{ k}\Omega$, $15\text{ A}$ breaker.

- $I_{\text{dry}}=230/10,000=\boxed{23.0\text{ mA}}$ (exceeds let-go)
- $I_{\text{wet}}=230/1,000=\boxed{230\text{ mA}}$ (lethal; $1.53\%$ of $15\text{ A}$ breaker; GFCI trips $\le25\text{ ms}$)

**4. VFD capacitor and air receiver.** $C=4,700\ \mu\text{F}$, $V_0=650\text{ V}$, $R=10\text{ k}\Omega$; $V=0.50\text{ m}^3$, $P_g=800\text{ kPa}$, $P_{\text{atm}}=101.325\text{ kPa}$.

- $\tau=(10,000)(4,700\times10^{-6})=\boxed{47.0\text{ s}}$
- $E_{\text{elec}}=0.5(4,700\times10^{-6})(650)^2=\boxed{992.9\text{ J}}$
- $t_{\text{safe}}=-47.0\ln(50/650)=120.55\text{ s}=\boxed{2.01\text{ min}}$
- $t_{5\tau}=5(47.0)=235.0\text{ s}=\boxed{3.92\text{ min}}$ ($4.38\text{ V}$ left)
- $P_1=800+101.325=901.325\text{ kPa abs}$
- $E_{\text{pneu}}=901.325(0.50)\ln(901.325/101.325)-800(0.50)=\boxed{584.9\text{ kJ}}$

**5. Confined-space purge ($\text{H}_2\text{S}$).** $D=4.00\text{ m}$, $H=6.00\text{ m}$, $C_0=80.0\text{ ppm}$, $C_{\text{target}}=1.0\text{ ppm}$, $Q=15.0\text{ m}^3/\text{min}$, $M=34.08\text{ g/mol}$.

- $\text{SG}=34.08/28.97=\boxed{1.18}$ (sinks to bottom)
- $V=\frac{\pi}{4}(4.00)^2(6.00)=\boxed{75.40\text{ m}^3}$
- $t_{1\text{AC}}=75.40/15.0=5.027\text{ min}$
- $t_{\text{exact}}=5.027\ln(80.0/1.0)=\boxed{22.0\text{ min}}$ ($4.38\text{ AC}$)
- $t_{7\text{AC}}=7(5.027)=\boxed{35.2\text{ min}}$ ($C=0.073\text{ ppm}$)

## 4. Traps

1. **Fall triggers:** $4\text{ ft}$ ($1.2\text{ m}$) general industry, $6\text{ ft}$ ($1.8\text{ m}$) construction, $10\text{ ft}$ ($3.0\text{ m}$) scaffolds.
2. **PFAS anchor split:** OSHA uses $5,000\text{ lbf}$ ($22.2\text{ kN}$ / $2,270\text{ kg}$); Philippine COSH uses $6,000\text{ lb}$ ($2,730\text{ kg}$) for harness hardware.
3. **Waist belts:** Prohibited for fall arrest; positioning or restraint only.
4. **Full-revolution presses:** Cannot stop mid-stroke, so light curtains cannot guard the point of operation.
5. **Hand-speed constant $K$:** $1.6\text{ m/s}$ (OSHA/ANSI) vs. $2.0\text{ m/s}$ (ISO 13855, $\le500\text{ mm}$). Convert ms to s.
6. **Barrier opening units:** $W_{\max}=0.25+D/8$ takes **inches** only, then $\times25.4$ for mm.
7. **Grinder gaps:** Work rest $\le3\text{ mm}$ ($1/8\text{ in.}$); tongue guard $\le6\text{ mm}$ ($1/4\text{ in.}$).
8. **Breakers vs. GFCI:** A $15\text{ A}$ breaker never stops a $230\text{ mA}$ shock; only a Class A GFCI ($4\text{-}6\text{ mA}$) does.
9. **E-stops and shared keys:** Neither is valid LOTO. Lock mechanical isolating devices with personal locks (Group Lockbox for crews).
10. **Single valve isolation:** Invalid for confined spaces; use DBB plus a slip blind or spool removal.
11. **Hot Work in PRCS:** Limit drops to **$0\%$ LEL**; keep cylinders outside; never combine Attendant and Fire Watch roles.
12. **Ventilation and (c)(7):** Forced air controls hazards without eliminating them; use Alternate Entry (c)(5) instead.
