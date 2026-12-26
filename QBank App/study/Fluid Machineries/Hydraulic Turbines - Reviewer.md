---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Machineries
topic: "Hydraulic turbines"
drill: fmach-hydraulic-turbines
board-subject: PIPE
tags:
  - fluid-machineries
  - hydraulic-turbines
  - reviewer
---

# Hydraulic Turbines - Reviewer

> [!abstract] What this lesson asks for
> - Net head and efficiency chains from reservoir to generator output (impulse vs. reaction).
> - Impulse vs. reaction classification, runner types, reaction turbine parts, and head-based selection.
> - Euler turbine equation, velocity triangles, and degree of reaction.
> - Pelton sizing, speed factor, bucket efficiency, and jet count; Francis and Kaplan runner flow areas.
> - Specific speed (English vs. metric), poles, unit count, head scaling, draft tube, Thoma cavitation, runaway speed, and water hammer.

Full treatment, derivations and every worked step: [[Hydraulic Turbines]].

## 1. Terms

- **Net head ($h$):** Gross head minus headrace and penstock losses. Reaction turbines measure $z$ down to tailwater; impulse turbines stop at the nozzle.
- **Efficiencies:** Hydraulic $e_h=h_u/h$ (head used by runner); volumetric $e_v=(Q-Q_L)/Q$ (flow through runner); mechanical $e_m=BP/\text{blade power}$; overall $e_o=e_he_me_v$.
- **Impulse turbine:** All head converts to jet kinetic energy in a nozzle; jet strikes buckets at atmospheric pressure in a partly filled casing (Pelton, Turgo, Banki/cross-flow).
- **Reaction turbine:** Runner passages stay full under pressure as pressure drops across guide vanes and runner; requires a draft tube (Francis, propeller, Kaplan, bulb).
- **Degree of reaction ($R$):** Static-pressure-drop fraction of runner work ($R=0$ impulse; $0<R<1$ reaction).
- **Spiral casing (volute) and stay vanes:** Scroll with shrinking cross-section keeping velocity uniform; fixed stay vanes carry load and straighten flow.
- **Wicket gates (guide vanes):** Movable governor-driven vanes setting discharge and entry angle $\alpha_1$; they regulate Francis turbine speed.
- **Draft tube and setting ($H_s$):** Expanding diffuser linking a reaction runner exit to tailwater. It lets the runner sit height $H_s$ above tailwater without head loss and recovers exit velocity head.
- **Cavitation:** Vapour-bubble formation and collapse where absolute pressure falls to $p_v$, pitting blades near the runner exit and draft-tube top.
- **Runaway speed:** No-load speed at full gate opening if load drops and the governor fails.
- **Water hammer:** Pressure wave at speed $a$ from abrupt penstock closure, mitigated by a surge tank, relief valve, or Pelton jet deflector.

| Feature | Impulse (Pelton) | Reaction (Francis, Propeller, Kaplan) |
| :---- | :---- | :---- |
| Pressure drop | Nozzle only | Guide vanes and runner |
| Runner / flow | Partly filled; tangential jet | Full, pressurized; mixed (Francis) or axial (Kaplan) |
| Draft tube | None | Required |
| Head band | High ($>396\ \text{m}$) | Medium ($34$ to $244\ \text{m}$, Francis); low ($<21\ \text{m}$, Kaplan) |
| Regulation | Spear valve and deflector | Wicket gates (plus hub servomotor blades on Kaplan) |

![[5.4-05-francis-section-and-guide-vanes.png|420]]
*Francis turbine meridional section and plan view of wicket gates and runner. Hydraulic Turbines, Section 2.2.*

> [!tip] Quick fact Propeller turbines have fixed axial blades and lose efficiency off design. Kaplan turbines are double regulated (wicket gates linked by cam to hub-servomotor blades) to hold high efficiency across loads.

## 2. Formulas

**Heads, power, and generator speed** ($g=9.81\ \text{m/s}^2$, $\gamma=9.81\ \text{kN/m}^3$)

- Reaction net head (to tailwater): $h=\dfrac{p}{\gamma}+\dfrac{V^2}{2g}+z$; impulse net head (at nozzle): $h=\dfrac{p}{\gamma}+\dfrac{V^2}{2g}$. $$P_w=\gamma Qh, \qquad BP=e_oP_w=e_he_me_v\gamma Qh, \qquad N=\frac{120f}{P}\ (\text{even } P)$$

**Euler head and velocity triangles**

- Blade speed $u=\pi DN/60$; $\vec{V}=\vec{u}+\vec{V}_r$; whirl $V_u=u+V_f\cot\beta$ ($\beta$ from direction of $u$). $$H_e=\frac{u_1V_{u1}-u_2V_{u2}}{g}, \qquad e_h=\frac{H_e}{h}, \qquad R=1-\frac{V_1^2-V_2^2}{2gH_e}$$
- Best outlet has zero whirl ($V_{u2}=0$), giving $H_e=u_1V_{u1}/g$.

![[5.4-02-euler-velocity-triangles.png|420]]
*Inlet and outlet velocity triangles of a reaction runner with zero outlet whirl. Hydraulic Turbines, Section 3.1.*

**Pelton wheel** ($C_v=0.97$ to $0.99$, $\phi=0.43$ to $0.47$, deflection $\theta=180^\circ-\beta$, $k=V_{r2}/V_{r1}$)

- Jet velocity $V_1=C_v\sqrt{2gH}$; speed factor $\phi=u/\sqrt{2gH}$; $D=60u/(\pi N)$; $m=D/d$; $Z=15+m/2$; $n$ jets: $Q=n(\pi/4)d^2V_1$. $$F=\rho Q(V_1-u)(1+k\cos\beta), \qquad P=Fu, \qquad \eta_b=2\frac{u}{V_1}\left(1-\frac{u}{V_1}\right)(1+k\cos\beta)$$
- Peak bucket efficiency at $u/V_1=0.5$: $\eta_{b,\max}=(1+k\cos\beta)/2$.

![[5.4-03-pelton-jet-and-bucket.png|420]]
*Pelton runner, jet, and relative flow through one bucket ($\theta=180^\circ-\beta$). Hydraulic Turbines, Section 4.1.*

**Reaction runners**

- Francis: $Q=\pi D_1B_1V_{f1}=2\pi r_1B_1V_{f1}$, $\tan\alpha_1=V_{f1}/V_{u1}$.
- Kaplan ($x=D_b/D_o\approx 0.3$ to $0.5$): $Q=\dfrac{\pi}{4}(D_o^2-D_b^2)V_f=\dfrac{\pi}{4}D_o^2(1-x^2)V_f$.

**Specific speed, unit quantities, and scaling** (one runner) $$N_{s,\text{eng}}=\frac{N\sqrt{\text{hp}}}{h_{\text{ft}}^{5/4}}, \qquad N_{s,\text{met}}=\frac{N\sqrt{P_{\text{kW}}}}{h_{\text{m}}^{5/4}}=3.81,N_{s,\text{eng}}, \qquad \Omega_s=\frac{\omega\sqrt{P/\rho}}{(gh)^{5/4}}$$

- Bands (metric / English): Pelton $5$ to $70$ ($1.3$ to $18$); Francis $60$ to $400$ ($16$ to $105$); Kaplan $300$ to $1100$ ($79$ to $288$).
- Fixed runner: $N_u=N/\sqrt{H}$, $Q_u=Q/\sqrt{H}$, $P_u=P/H^{3/2}$. Similar runners: $ND/\sqrt{H}$, $Q/(D^2\sqrt{H})$, $P/(D^2H^{3/2})$ constant; Moody: $1-\eta_p=(1-\eta_m)(D_m/D_p)^{0.2}$.

![[5.4-08-specific-speed-bands.png|420]]
*Specific-speed bands by runner type in metric form (rpm, kW, m). Hydraulic Turbines, Section 7.1.*

**Draft tube, cavitation, runaway, and water hammer** $$\eta_d=\frac{(V_2^2-V_3^2)/(2g)-h_f}{V_2^2/(2g)}, \qquad \frac{p_2}{\gamma}=H_a-H_s-\frac{V_2^2-V_3^2}{2g}+h_f, \qquad \sigma=\frac{H_a-H_v-H_s}{H}>\sigma_c$$

- Setting limit: $H_{s,\max}=H_a-H_v-\sigma_cH$. Runaway ratios: Pelton $1.8$ to $1.9$ (ideal $2.0$), Francis $1.8$ to $2.2$, Kaplan $2.5$ to $3.0$.
- Water hammer ($t_c<2L/a$): $\Delta p=\rho a\Delta V$, $\Delta H=a\Delta V/g$.
- Conversions: $1\ \text{hp}=0.746\ \text{kW}=550\ \text{ft}\cdot\text{lb/s}$; $1\ \text{m}=3.281\ \text{ft}$; $\gamma_{\text{water}}=62.4\ \text{lb/ft}^3$.

![[5.4-07-draft-tube-setting-and-pressure.png|420]]
*Draft-tube setting $H_s$ above tailwater and absolute pressure head profile. Hydraulic Turbines, Section 8.1.*

## 3. Worked answers

**1. Efficiency chain (ALCO No. 13).** $e_m=0.95$, $e_v=0.97$, $e_o=0.80$, $h=40\ \text{m}$; find total head. $e_h=0.80/(0.95\times 0.97)=0.8681$ $h_{\text{total}}=e_hh=(0.8681)(40\ \text{m})=\boxed{34.73\ \text{m}}$[^1]

**2. Pelton wheel size (ALCO No. 30, Oct 1995).** $N=300\ \text{rpm}$, $H=150\ \text{m}$, $d/D=1/12$, $\phi=0.45$; find $D$, $d$, $Z$. $u=0.45\sqrt{2(9.81\ \text{m/s}^2)(150\ \text{m})}=24.41\ \text{m/s}$ $D=60(24.41\ \text{m/s})/(\pi\times 300\ \text{rpm})=\boxed{1.55\ \text{m}}$, $d=D/12=\boxed{129.5\ \text{mm}}$, $Z=15+12/2=\boxed{21}$

**3. Speed factor (ALCO No. 32, Apr 1998).** $p=275\ \text{kPa}$, $V=0.35\ \text{m/s}$, $D=550\ \text{mm}$, $N=520\ \text{rpm}$; find $\phi$. $h=275/9.81+0.35^2/(2\times 9.81)=28.039\ \text{m}$, $u=\pi(0.550\ \text{m})(520\ \text{rpm})/60=14.97\ \text{m/s}$ $\phi=14.97/\sqrt{2(9.81)(28.039)}=\boxed{0.638}$

**4. Pelton jet count.** $P=25{,}000\ \text{kW}$, $H=290\ \text{m}$, $d=200\ \text{mm}$; find jets. $V_1=\sqrt{2(9.81)(290)}=75.43\ \text{m/s}$, $Q_j=(\pi/4)(0.200\ \text{m})^2(75.43\ \text{m/s})=2.370\ \text{m}^3/\text{s}$ $P_j=(9.81\ \text{kN/m}^3)(2.370\ \text{m}^3/\text{s})(290\ \text{m})=6742\ \text{kW}$ $n=25{,}000/6742=3.71\Rightarrow\boxed{4\ \text{jets}}$ (with $C_v=0.98$, $\eta=0.88$: $P_j=5814\ \text{kW}\Rightarrow 5$ jets).

**5. Francis inlet triangle.** $N=600\ \text{rpm}$, $Q=4\ \text{m}^3/\text{s}$, $r_1=0.60\ \text{m}$, $B_1=0.10\ \text{m}$, $\beta_1=110^\circ$, $V_{u2}=0$; find $\alpha_1$, $H_e$, $P$. $u_1=2\pi(600)(0.60)/60=37.70\ \text{m/s}$, $V_{f1}=4/(2\pi\times 0.60\times 0.10)=10.61\ \text{m/s}$ $V_{u1}=37.70+10.61\cot 110^\circ=33.84\ \text{m/s}$, $\alpha_1=\tan^{-1}(10.61/33.84)=\boxed{17.4^\circ}$ $H_e=(37.70)(33.84)/9.81=\boxed{130.0\ \text{m}}$, $P=(9.81)(4)(130.0)=\boxed{5103\ \text{kW}}$

**6. Specific speed, units, and poles.**

- **ALCO No. 7:** $BP=1800\ \text{kW}$, $N=450\ \text{rpm}$, $h=30\ \text{m}$. $\text{hp}=1800/0.746=2412.9$, $h=30(3.281)=98.43\ \text{ft}$. $N_s=450\sqrt{2412.9}/98.43^{1.25}=\boxed{71.3}$ ($271.9$ metric, fast Francis).
- **Units:** $H=1000\ \text{ft}$, $Q=1500\ \text{ft}^3/\text{s}$, $e=0.88$, $N=180\ \text{rpm}$, $N_s=5.0$. $\text{hp}_{\text{tot}}=(62.4)(1500)(1000)(0.88)/550=149{,}760\ \text{hp}$; $\text{hp}_1=(5.0\times 1000^{1.25}/180)^2=24{,}400\ \text{hp}$; $n=149{,}760/24{,}400=6.14\Rightarrow\boxed{7\ \text{units}}$.
- **Poles:** $H=2500\ \text{ft}$, $Q=60\ \text{ft}^3/\text{s}$, $e=0.85$, $N_s=4.0$, $f=60\ \text{Hz}$. $\text{hp}=14{,}465\ \text{hp}$; $N=4.0(2500)^{1.25}/\sqrt{14{,}465}=587.9\ \text{rpm}$; $P=7200/587.9=12.25\Rightarrow\boxed{12\ \text{poles}}$.

**7. Head change.** At $50\ \text{m}$: $300\ \text{rpm}$, $10\ \text{m}^3/\text{s}$, $3500\ \text{kW}$; at $40\ \text{m}$: $N_2=300\sqrt{40/50}=\boxed{268.3\ \text{rpm}}$, $Q_2=10\sqrt{0.8}=\boxed{8.944\ \text{m}^3/\text{s}}$, $P_2=3500(0.8)^{1.5}=\boxed{2504\ \text{kW}}$

**8. Draft tube and Thoma factor.** $H=45\ \text{m}$, $H_s=4.0\ \text{m}$, $V_2=7.0\ \text{m/s}$, $V_3=1.2\ \text{m/s}$, $h_f=0.30\ \text{m}$, $H_a=10.347\ \text{m}$, $H_v=0.239\ \text{m}$, $\sigma_c=0.10$. $(V_2^2-V_3^2)/(2g)=(49-1.44)/19.62=2.424\ \text{m}$ $p_2/\gamma=10.347-4.0-2.424+0.30=\boxed{4.22\ \text{m (abs)}}$, $\eta_d=(2.424-0.30)/(49/19.62)=\boxed{85.0\%}$ $\sigma=(10.347-0.239-4.0)/45=\boxed{0.136}>0.10$, $H_{s,\max}=10.347-0.239-0.10(45)=\boxed{5.61\ \text{m}}$

**9. Runaway limit (ALCO No. 27, Oct 1989) and water hammer.** $20\ \text{MW}$ ($e_g=0.96$), $H_g=150\ \text{m}$ ($4\%$ loss), runaway $\le 750\ \text{rpm}$, chart $N_s=29$; penstock $a=1000\ \text{m/s}$, $\Delta V=3.0\ \text{m/s}$, $\rho=998.2\ \text{kg/m}^3$. $h=144\ \text{m}=472.5\ \text{ft}$, $\text{hp}=20{,}000/(0.96\times 0.746)=27{,}927\ \text{hp}$ $N=29(472.5)^{1.25}/\sqrt{27{,}927}=382\ \text{rpm}\Rightarrow\boxed{400\ \text{rpm}}$ ($18$ poles; ratio $750/400=1.875$)[^2] $\Delta p=(998.2)(1000)(3.0)=\boxed{2.99\ \text{MPa}}$, $\Delta H=(1000)(3.0)/9.81=\boxed{305.8\ \text{m}}$

## 4. Traps

- **Pelton vs. reaction head:** Pelton head stops at the nozzle ("$30\ \text{m}$ below head gate" means $h_g=30\ \text{m}$, no tailwater term); reaction gauge head adds $z$ down to tailwater.
- **English vs. metric $N_s$:** ALCO uses English (rpm, hp, ft); Agulan bands use metric (factor $3.81$). $N_s=71$ is Francis in English ($272$ metric), not Pelton.
- **One runner per $N_s$:** Divide total plant power by the unit count first; round unit counts **up** so no runner exceeds the $N_s$ limit.
- **Even generator poles:** Round $P=120f/N$ to the nearest **even** integer (12.25 to 12; 9.93 to 10), then set $N=7200/P$.
- **Effective vs. total head:** ALCO No. 13 multiplies $40\ \text{m}$ by $e_h$ ($34.72\ \text{m}$); IBONG PIPE divides by $e_h$. Check the stem wording against the choices.
- **rpm vs. rev/s:** Omitting the $60$ in $D=60\phi\sqrt{2gH}/(\pi N)$ when $N$ is in rpm inflates $D$ sixty-fold.
- **Speed ratio convention:** $\phi=u/\sqrt{2gH}$ equals $u/V_1$ only when $C_v=1$; use $C_v=1$ unless given.
- **Head-scaling powers:** Speed and flow scale with $H^{1/2}$; power scales with $H^{3/2}$.
- **Blade-angle sign:** $\beta$ from direction of $u$ (obtuse for backward blades) uses $V_u=u+V_f\cot\beta$; acute angle from the backward tangent flips the sign to minus.
- **Pelton jet count and runaway limit:** Board jet counts omit efficiency (real wheels may add one jet). A runaway ceiling implies rated speed near half that limit for Pelton and Francis.

[^1]: ALCO Hydro-electric Plant No. 13 (p. 205) uses $e_h=0.868$ to print $34.72\ \text{m}$; treating $40\ \text{m}$ as utilized head gives $40/0.8681=46.07\ \text{m}$.

[^2]: ALCO Hydro-electric Plant No. 27 (p. 213) reads $N_s=29$ from an unprinted MRII chart at $472.5\ \text{ft}$.
