---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Actuators, power electronics & drives"
drill: mech-pneumatic-and-hydraulic-fluid-power
board-subject: MD
tags:
  - mechatronics-engineering
  - fluid-power
  - hydraulics
  - pneumatics
  - electro-pneumatics
  - reviewer
---

# Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation - Reviewer

> [!abstract] What this lesson asks for
> - Compute positive-displacement pump flow, torque, efficiencies, oil heat load, and reservoir volume.
> - Classify hydraulic pressure-control valves and compare meter-in, meter-out (with rod-side intensification), and bleed-off circuits.
> - Solve regenerative cylinder speed/force, synchronization, and nitrogen accumulator sizing (isothermal vs. adiabatic).
> - Size hydraulic suction/pressure lines, check laminar $Re$, and sum friction, minor, and valve $K_v$/$C_v$ drops.
> - Size air receivers, check ISO 6358 choked flow, compute solenoid flyback decay and PSU ratings, and partition cascade/PLC sequences.

Full treatment, derivations and every worked step: [[Pneumatic and Hydraulic Fluid Power Circuits and Electro-Pneumatic Actuation]].

## 1. Terms

- **Hydraulic power unit (HPU):** Vented baffled reservoir ($V_{\text{res}}=3\text{ to }5\times$ pump $\text{L/min}$), coarse suction strainer ($100\text{ to }150\ \mu\text{m}$), positive-displacement pump, safety relief valve, oil cooler, and fine return filter ($5\text{ to }25\ \mu\text{m}$); oil window $45\text{ to }60\ ^\circ\text{C}$.
- **Pressure override:** Pressure rise above cracking pressure at full flow ($15\text{ to }30\%$ direct-acting; $3\text{ to }5\%$ pilot-operated relief).
- **Flow-control circuits:** Meter-in throttles inlet oil (resistive loads only); meter-out throttles exit oil (holds overrunning loads, risks rod-side intensification); bleed-off bypasses excess flow to tank at load pressure (highest efficiency, no overrunning control).
- **Regenerative circuit:** Cap and rod ports tied to supply $P$ during extension; rod oil recirculates to cap, so force and speed depend on rod bar area $A_{\text{rod,bar}}$.
- **Gas-charged accumulator:** Steel vessel storing oil against dry nitrogen ($\text{N}_2$) precharged to $P_0=0.85\text{ to }0.90,P_{\min}$ (abs) for flow bursts, shock damping, or leakage makeup.
- **FRL unit:** Point-of-use air preparation in strict order: Filter ($5\text{ to }40\ \mu\text{m}$), relieving Regulator ($6\text{ bar}$ nominal), optional Lubricator (omitted on pre-lubricated cylinders).
- **Pneumatic logic & auxiliary valves:** Shuttle (OR gate); dual-pressure (AND gate, needs both inputs); quick-exhaust (QEV, vents cylinder locally for faster stroke); time-delay (needle restrictor + chamber + 3/2 pilot).
- **Monostable vs. bistable 5/2 solenoid valve:** Monostable (1 coil, spring return) returns home on power loss; bistable (2 coils, detented) shifts on a $>30\text{ ms}$ pulse and freezes on power loss.
- **Indirect relay latching & NC safety wiring:** Low-current reed switches ($<0.5\text{ A}$) drive relay $K_1$, whose contact switches solenoid $Y_1$ with a parallel $K_1$ seal-in; E-stops and safety limits wire normally closed (NC) so a wire break stops the machine.
- **Trapped signal & cascade method:** A held limit switch opposing a new pilot on a bistable valve stalls the spool; cascade splits the sequence into $n$ groups with no repeated cylinder letter per group, requiring $n-1$ pneumatic 5/2 reversing valves (or mutually exclusive PLC step bits).

| Pressure Valve | Normal | Pilot Source | Spring Drain | Job |
| :---- | :---- | :---- | :---- | :---- |
| Relief | Closed | Internal (inlet) | Internal | Limits max pressure |
| Unloading | Closed | External (remote) | Internal | Dumps hi-lo pump |
| Reducing | **Open** | Internal (outlet) | **External** | Lower branch pressure |
| Sequence | Closed | Internal (upstream) | **External** | Staged cylinder firing |
| Counterbalance | Closed | Internal + ext. assist | Internal | Holds vertical load ($1.3W/A_{\text{rod}}$) |

![[fp-01-hpu-pump-efficiencies.webp|420]]
*ISO 1219 HPU schematic and pump volumetric, mechanical, and overall efficiency curves. Based on Esposito Ch. 4 and 5.*

![[fp-02-pressure-flow-circuits.webp|420]]
*Sequence and counterbalance circuits with meter-out vs. bleed-off power split at 40 kN. Based on Esposito Ch. 8 and 9.*

## 2. Formulas

### Pump efficiencies and thermal balance

$$Q_{\text{th}}=V_d\frac{N}{60}=\frac{V_{d,\text{cc}}N}{1000}\text{ L/min},\qquad \eta_v=\frac{Q_{\text{act}}}{Q_{\text{th}}},\qquad T_{\text{th}}=\frac{PV_d}{2\pi},\qquad \eta_m=\frac{T_{\text{th}}}{T_{\text{act}}}$$

$$\eta_o=\eta_v\eta_m=\frac{P_{\text{hyd}}}{P_{\text{shaft}}},\qquad P_{\text{hyd}}=PQ_{\text{act}}=\frac{P_{\text{bar}}Q_{\text{L/min}}}{600}\text{ kW},\qquad \dot{Q}_{\text{heat}}=P_{\text{shaft}}-P_{\text{useful}}$$

$V_d$ displacement ($\text{m}^3\text{/rev}$ or $\text{cm}^3\text{/rev}$), $N$ speed ($\text{rpm}$), $\omega=2\pi N/60$ ($\text{rad/s}$).

### Cylinders, intensification, regeneration, and accumulators

$$A_{\text{cap}}=\frac{\pi}{4}D_p^2,\qquad A_{\text{rod,bar}}=\frac{\pi}{4}d_r^2,\qquad A_{\text{rod}}=A_{\text{cap}}-A_{\text{rod,bar}}$$

$$P_{\text{rod}}=\frac{P_{\text{relief}}A_{\text{cap}}-F_{\text{load}}}{A_{\text{rod}}},\qquad P_{\text{rod,max}}=P_{\text{relief}}\frac{A_{\text{cap}}}{A_{\text{rod}}}\quad(F_{\text{load}}=0)$$

$$v_{\text{ext,reg}}=\frac{Q_p}{A_{\text{rod,bar}}},\qquad F_{\text{ext,reg}}=PA_{\text{rod,bar}},\qquad v_{\text{ext,reg}}=v_{\text{ret}}\iff A_{\text{cap}}=2A_{\text{rod}}\iff D_p=\sqrt{2}d_r$$

$$V_{0,\text{iso}}=\frac{\Delta V}{(P_0/P_2)-(P_0/P_3)},\qquad V_{0,\text{ad}}=\frac{\Delta V}{(P_0/P_3)[(P_3/P_2)^{1/n}-1]}$$

All accumulator pressures ($P_0<P_2<P_3$) are absolute ($P_{\text{gauge}}+1.013\text{ bar}$); $n=1.0$ isothermal ($>3\text{ min}$), $n=1.4$ adiabatic $\text{N}_2$ ($<1\text{ min}$). $V_{0,\text{ad}}$ assumes slow isothermal charge ($P_0\to P_3$) and rapid adiabatic discharge ($P_3\to P_2$); if both are polytropic, $V_0=\Delta V/[(P_0/P_2)^{1/n}-(P_0/P_3)^{1/n}]$.

![[fp-03-regen-accumulator.webp|420]]
*Regenerative cylinder recirculation and nitrogen accumulator $P$-$V$ states (isothermal vs. adiabatic). Based on Esposito Ch. 9 and 10.*

### Hydraulic lines and valve $K_v$/$C_v$

$$D_{\min}=\sqrt{\frac{4Q}{\pi V_{\max}}},\qquad Re=\frac{VD}{\nu},\qquad f=\frac{64}{Re}\ (Re<2300)$$

$$\Delta P_f=f\frac{L}{D}\frac{\rho V^2}{2},\qquad \Delta P_{\text{minor}}=\left(\sum K\right)\frac{\rho V^2}{2},\qquad \Delta P_{\text{valve,bar}}=SG\left(\frac{Q_{\text{m}^3\text{/h}}}{K_v}\right)^2$$

Limits: suction $0.6\text{ to }1.2\text{ m/s}$, return $1.5\text{ to }3.0\text{ m/s}$, pressure $3.0\text{ to }6.0\text{ m/s}$. $K_v=0.865C_v$ ($C_v=1.156K_v$); sharp orifice $Q=C_d A_o\sqrt{2\Delta P/\rho}$.

### Pneumatics, solenoid flyback, and cycle time

$$V_r=\frac{t(Q_{\text{demand}}-Q_{\text{comp}})P_{\text{atm}}}{P_{\max}-P_{\min}},\qquad \left(\frac{P_{2,\text{abs}}}{P_{1,\text{abs}}}\right)_{\text{crit}}=\left(\frac{2}{k+1}\right)^{\frac{k}{k-1}}=0.5283\ (k=1.4)$$

$$Q_{\text{FAD}}=CP_{1,\text{abs}}\ (\text{choked: }P_{2,\text{abs}}/P_{1,\text{abs}}\le b),\qquad Q_{\text{FAD}}=CP_{1,\text{abs}}\sqrt{1-\left(\frac{P_{2,\text{abs}}/P_{1,\text{abs}}-b}{1-b}\right)^2}\ (\text{subsonic})$$

$$I_{\text{ss}}=\frac{V_{\text{DC}}}{R},\qquad P_{\text{coil}}=V_{\text{DC}}I_{\text{ss}},\qquad E_{\text{mag}}=\frac{1}{2}LI_{\text{ss}}^2,\qquad t_{\text{off}}=\frac{L}{R}\ln!\left(1+\frac{V_{\text{DC}}}{V_{\text{clamp}}}\right)$$

$$N_{\text{rev}}=n_{\text{groups}}-1,\qquad t_{\text{cyc}}=\sum\frac{L_i}{v_i}+\sum t_{\text{dwell}}+N_{\text{sw}}t_{\text{sw}},\qquad \dot{N}_{\text{parts/h}}=\frac{3600}{t_{\text{cyc}}}$$

$P_{\text{atm}}=1.013\text{ bar}$, $C$ in $\text{L/(s}\cdot\text{bar)}$, $V_{\text{clamp}}=V_f$ (diode) or $V_f+V_Z$ (diode+Zener).

![[fp-05-pneumatic-frl-logic.webp|420]]
*Pneumatic FRL train with OR/AND logic valves and ISO 6358 subsonic-to-choked flow curve. Based on Bolton Ch. 7, Parr Ch. 4, and ISO 6358.*

![[fp-07-sequence-cascade-plc.webp|420]]
*Displacement-step diagram for $A+ B+ B- A-$ with Group I/II cascade boundary, PLC SFC states, and cycle breakdown. Based on Bolton Ch. 7, Petruzella Ch. 11, and Festo Didactic.*

## 3. Worked answers

**1. Pump efficiencies & heat load.** Given: $V_d=45\text{ cm}^3\text{/rev}$, $N=1450\text{ rpm}$, $P=180\text{ bar}=18.0\text{ MPa}$, $Q_{\text{act}}=60.0\text{ L/min}=1.000\times10^{-3}\text{ m}^3\text{/s}$, $T_{\text{act}}=145\text{ N}\cdot\text{m}$, $P_{\text{useful}}=14.5\text{ kW}$. $Q_{\text{th}}=(45\times10^{-6}\text{ m}^3\text{/rev})(1450/60\text{ s}^{-1})=1.0875\times10^{-3}\text{ m}^3\text{/s}=65.25\text{ L/min}$ $\eta_v=60.0/65.25=\boxed{91.95\%}$ $T_{\text{th}}=(18.0\times10^6\text{ Pa})(45\times10^{-6}\text{ m}^3\text{/rev})/(2\pi)=128.92\text{ N}\cdot\text{m}$ $\eta_m=128.92/145=\boxed{88.91\%}$, $\eta_o=(0.9195)(0.8891)=\boxed{81.75\%}$ $P_{\text{hyd}}=(18.0\times10^6\text{ Pa})(1.000\times10^{-3}\text{ m}^3\text{/s})=\boxed{18.00\text{ kW}}$, $P_{\text{shaft}}=18.00/0.8175=\boxed{22.02\text{ kW}}$ $\dot{Q}_{\text{heat}}=22.02-14.50=\boxed{7.52\text{ kW}}$, $V_{\text{res}}=(3\text{ to }5)(60.0\text{ L/min})=\boxed{180\text{ to }300\text{ L}}$

**2. Meter-out intensification vs. bleed-off.** Given: $D_p=100\text{ mm}$, $d_r=60\text{ mm}$, $v=40\text{ mm/s}$, $F_{\text{load}}=40\text{ kN}$, $Q_{\text{pump}}=30.0\text{ L/min}=5.00\times10^{-4}\text{ m}^3\text{/s}$, $P_{\text{relief}}=12.0\text{ MPa}$. $A_{\text{cap}}=\frac{\pi}{4}(0.100\text{ m})^2=7.854\times10^{-3}\text{ m}^2$, $A_{\text{rod}}=\frac{\pi}{4}(0.100^2-0.060^2)\text{ m}^2=5.027\times10^{-3}\text{ m}^2$ $Q_{\text{cap}}=A_{\text{cap}}v=\boxed{18.85\text{ L/min}}$, $Q_{\text{rod}}=A_{\text{rod}}v=\boxed{12.06\text{ L/min}}$, $Q_{\text{excess}}=30.0-18.85=\boxed{11.15\text{ L/min}}$ $P_{\text{rod,loaded}}=[(12.0\times10^6\text{ Pa})(7.854\times10^{-3}\text{ m}^2)-40{,}000\text{ N}]/(5.027\times10^{-3}\text{ m}^2)=\boxed{10.79\text{ MPa}}$ $P_{\text{rod,max}}=(12.0\text{ MPa})(7.854/5.027)=\boxed{18.75\text{ MPa}}$ $P_{\text{useful}}=(40{,}000\text{ N})(0.040\text{ m/s})=1.60\text{ kW}$ Meter-out: $P_{\text{in}}=(12.0\times10^6\text{ Pa})(5.00\times10^{-4}\text{ m}^3\text{/s})=\boxed{6.00\text{ kW}}$, $\dot{Q}_{\text{heat}}=\boxed{4.40\text{ kW}}$, $\eta_{\text{MO}}=1.60/6.00=\boxed{26.7\%}$ Bleed-off: $P_{\text{cap}}=40{,}000/(7.854\times10^{-3})=5.093\text{ MPa}$, $P_{\text{in}}=\boxed{2.55\text{ kW}}$, $\dot{Q}_{\text{heat}}=\boxed{0.95\text{ kW}}$, $\eta_{\text{BO}}=1.60/2.55=\boxed{62.8\%}$

**3. Regenerative cylinder & accumulator.** Given: (A) $D_p=80\text{ mm}$, $d_r=56\text{ mm}$, $Q_p=24.0\text{ L/min}=4.00\times10^{-4}\text{ m}^3\text{/s}$, $P=10.0\text{ MPa}$; (B) $\Delta V=4.0\text{ L}$, $P_3=210$, $P_2=140$, $P_0=126\text{ bar abs}$. $A_{\text{cap}}=5.027\times10^{-3}\text{ m}^2$, $A_{\text{rod,bar}}=2.463\times10^{-3}\text{ m}^2$, $A_{\text{rod}}=2.564\times10^{-3}\text{ m}^2$ $v_{\text{ext,std}}=Q_p/A_{\text{cap}}=\boxed{79.6\text{ mm/s}}$, $F_{\text{ext,std}}=PA_{\text{cap}}=\boxed{50.27\text{ kN}}$ $v_{\text{ext,reg}}=Q_p/A_{\text{rod,bar}}=\boxed{162.4\text{ mm/s}}$, $F_{\text{ext,reg}}=PA_{\text{rod,bar}}=\boxed{24.63\text{ kN}}$, $Q_{\text{cap,reg}}=A_{\text{cap}}v_{\text{ext,reg}}=\boxed{48.98\text{ L/min}}$ $v_{\text{ret}}=Q_p/A_{\text{rod}}=\boxed{156.0\text{ mm/s}}$ $V_{0,\text{iso}}=4.0\text{ L}/[(126/140)-(126/210)]=\boxed{13.33\text{ L}}$ $V_{0,\text{ad}}=4.0\text{ L}/{(126/210)[(210/140)^{1/1.4}-1]}=\boxed{19.85\text{ L}}$ (specify $20\text{ L}$ shell)

**4. Line sizing, laminar drop & valve $K_v$.** Given: $Q=45.0\text{ L/min}=7.50\times10^{-4}\text{ m}^3\text{/s}=2.70\text{ m}^3\text{/h}$, $\rho=870\text{ kg/m}^3$, $SG=0.87$, $\nu=46\times10^{-6}\text{ m}^2\text{/s}$, $L=12.0\text{ m}$, $\sum K=5.6$, $K_v=3.0\text{ m}^3\text{/h}$, $V_{\max,\text{suc}}=1.0\text{ m/s}$, $V_{\max,\text{prs}}=4.5\text{ m/s}$, $D=16\text{ mm}$. $D_{\min,\text{suc}}=\sqrt{4(7.50\times10^{-4})/(\pi\cdot1.0)}=\boxed{30.9\text{ mm}}$, $D_{\min,\text{prs}}=\sqrt{4(7.50\times10^{-4})/(\pi\cdot4.5)}=\boxed{14.6\text{ mm}}$ $V=(7.50\times10^{-4}\text{ m}^3\text{/s})/[\frac{\pi}{4}(0.016\text{ m})^2]=\boxed{3.73\text{ m/s}}$ $Re=(3.730\text{ m/s})(0.016\text{ m})/(46\times10^{-6}\text{ m}^2\text{/s})=\boxed{1298}$ (laminar), $f=64/1297.5=0.04933$ $\Delta P_f=(0.04933)(12.0/0.016)\frac{1}{2}(870)(3.730)^2=223.9\text{ kPa}=\boxed{2.24\text{ bar}}$ $\Delta P_{\text{minor}}=5.6(6052\text{ Pa})=33.9\text{ kPa}=\boxed{0.34\text{ bar}}$, $\Delta P_{\text{valve}}=0.87(2.70/3.0)^2=\boxed{0.71\text{ bar}}$ $\Delta P_{\text{total}}=2.239+0.339+0.705=\boxed{3.28\text{ bar}}$, $P_{\text{loss}}=(328.3\text{ kPa})(7.50\times10^{-4}\text{ m}^3\text{/s})=\boxed{246.2\text{ W}}$

**5. Air receiver & ISO 6358 choked flow.** Given: $Q_{\text{comp}}=350\text{ L/min}$, $Q_{\text{demand}}=600\text{ L/min}$, $t=2.0\text{ min}$, $P_{\max}=8.0\text{ bar g}$, $P_{\min}=6.5\text{ bar g}$, $C=1.8\text{ L/(s}\cdot\text{bar)}$, $P_1=6.0\text{ bar g}$, $P_2=2.0\text{ bar g}$. $V_r=(2.0\text{ min})(600-350\text{ L/min})(1.013\text{ bar})/(8.0-6.5\text{ bar})=\boxed{337.7\text{ L}}$ $P_{1,\text{abs}}=7.013\text{ bar}$, $P_{2,\text{abs}}=3.013\text{ bar}$, $P_{2,\text{abs}}/P_{1,\text{abs}}=0.4296\le0.5283\implies\boxed{\text{Choked}}$ $Q_{\text{FAD}}=(1.8\text{ L/(s}\cdot\text{bar)})(7.013\text{ bar})=\boxed{12.62\text{ L/s}}=\boxed{757.4\text{ L/min}}$

**6. Solenoid coil & flyback decay.** Given: $V_{\text{DC}}=24.0\text{ V}$, $R=120\ \Omega$, $L=0.60\text{ H}$, 6 active coils, $25\%$ margin. $I_{\text{ss}}=24.0/120=\boxed{0.200\text{ A}}$, $P_{\text{coil}}=24.0(0.200)=\boxed{4.80\text{ W}}$, $E_{\text{mag}}=\frac{1}{2}(0.60)(0.200)^2=\boxed{12.00\text{ mJ}}$, $\tau=0.60/120=\boxed{5.00\text{ ms}}$ $t_{\text{off,diode}}=(5.00\text{ ms})\ln(1+24.0/0.7)=\boxed{17.82\text{ ms}}$ $t_{\text{off,Zener}}=(5.00\text{ ms})\ln(1+24.0/24.7)=\boxed{3.39\text{ ms}}$ $I_{\text{PSU}}=1.25(6)(0.200\text{ A})=\boxed{1.50\text{ A}}$, $P_{\text{PSU}}=1.25(6)(4.80\text{ W})=\boxed{36.0\text{ W}}$

**7. Cascade partition & throughput.** Given: $A+ B+ (\text{dwell }0.40\text{ s}) B- A-$, $L_A=120\text{ mm}$ ($v_{A+}=240$, $v_{A-}=300\text{ mm/s}$), $L_B=80\text{ mm}$ ($v_{B+}=160$, $v_{B-}=320\text{ mm/s}$), $N_{\text{sw}}=5$, $t_{\text{sw}}=0.05\text{ s}$. Split before $B$ repeats: $\text{Group I}={A+,B+}$, $\text{Group II}={B-,A-}$; $N_{\text{rev}}=2-1=\boxed{1\text{ reversing valve}}$ (clears $a_1/b_1$ conflict). $t_{\text{cyc}}=\frac{120}{240}+\frac{80}{160}+0.40+\frac{80}{320}+\frac{120}{300}+5(0.05)=0.50+0.50+0.40+0.25+0.40+0.25=\boxed{2.30\text{ s}}$ $\dot{N}=60/2.30=\boxed{26.09\text{ parts/min}}$, $\dot{N}=3600/2.30=\boxed{1565\text{ parts/h}}$

## 4. Traps

- **Pump generates flow, not pressure:** System resistance sets pressure; dead-heading without a relief valve bursts lines or stalls the motor.
- **Pump vs. motor efficiency ratios:** Pumps use $\eta_v=Q_{\text{act}}/Q_{\text{th}}$ and $\eta_m=T_{\text{th}}/T_{\text{act}}$; hydraulic motors invert both. Never divide $P_{\text{hyd}}$ by $\eta_m$ alone for shaft power.
- **Gauge pressure in gas laws and ISO 6358:** Add $1.013\text{ bar}$ before evaluating accumulator ratios, choked ratio $P_{2,\text{abs}}/P_{1,\text{abs}}\le0.5283$, or $Q_{\text{FAD}}=CP_{1,\text{abs}}$.
- **Meter-in on overrunning loads and rod intensification:** Use meter-out or counterbalance on lowering loads, and check no-load rod pressure $P_{\text{relief}}(A_{\text{cap}}/A_{\text{rod}})$ against seal limits.
- **Accumulator gas and process choice:** Charge only with dry nitrogen ($\text{N}_2$), never air or oxygen (explosion hazard). Adiabatic discharge needs a larger shell than isothermal.
- **Sequence and reducing valve drains:** Both have pressurized outlets and need external tank drains; pressure-reducing is the only normally open valve in the family.
- **Valve $K_v$/$C_v$ units and laminar oil flow:** $K_v$ uses $\text{m}^3\text{/h}$ and $\text{bar}$ ($C_v$ uses $\text{gpm}$ and $\text{psi}$, $C_v=1.156K_v$); plugging $\text{L/min}$ into $K_v$ creates a $3600\times$ error. Check $Re$ for viscous oil ($Re<2300\implies f=64/Re$, $\Delta P_f\propto D^{-4}$).
- **Regenerative area and valve port flow:** Regenerative speed and force use $A_{\text{rod,bar}}$, and the cap port must handle $Q_p+Q_{\text{rod}}$ (over $2Q_p$ near $D_p=\sqrt{2}d_r$).
- **Flyback lag and NC safety wiring:** A $0.7\text{ V}$ diode stretches release time roughly $5\times$ vs. diode+$24\text{ V}$ Zener. Wire E-stops and safety limits NC.
- **Repeated cylinder letters in a cascade group:** Putting $B+$ and $B-$ in one group leaves the prior limit switch live and stalls the bistable valve; always split before a letter repeats.
