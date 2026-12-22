---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Steam distribution, piping & steam traps"
drill: ipe-steam-distribution
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - reviewer
  - steam-distribution
  - steam-traps
  - flash-steam
  - condensate-return
---

# Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return - Reviewer

> [!abstract] What this lesson asks for
> - Apply steam main layout rules and size pipes for velocity and Darcy-Weisbach pressure drop.
> - Solve PRV throttling superheat and spray desuperheater water rates.
> - Compute pipe warm-up condensate, steady radiation load, batch steam demand, trap safety factors, and coil stall.
> - Select steam trap families, installation hardware, failure modes, and diagnostics.
> - Size flash vessels, calculate flash fraction, two-phase return velocity, condensate fuel savings, and pump $\text{NPSH}_a$.

Full treatment, derivations and every worked step: [[Industrial Steam Distribution, Steam Traps, Flash Recovery, and Condensate Return]].

## 1. Terms

- **Water hammer:** Pressure surge from hydraulic shock (high-speed steam driving pooled condensate slugs into fittings) or thermal shock (steam bubbles collapsing in subcooled condensate).
- **Steam main layout rules:** Pitch horizontal mains downward $\ge 1:100$ with flow; pull branches as **top take-offs**; reduce horizontal lines with **eccentric reducers flat on bottom**; place **drip legs** every $30\text{--}50\ \text{m}$ and before risers, valves, or PRVs; isolate headers with **gate valves**; fit a **stop-check valve** at the boiler nozzle.
- **Header and moisture separator:** The header distributes boiler steam and slows flow so droplets fall out; a baffle or centrifugal separator ahead of PRVs or coils removes suspended mist.

![[steam-01-distribution-loop.webp|420]]
*Industrial steam distribution, trapping, flash recovery, and condensate return loop.*

- **PRV station:** Self-acting diaphragm or pilot-operated throttling valve holding downstream $P_2$ constant. Hardware: isolation gate valves, upstream separator with drip trap, **horizontal Y-strainer**, siphoned gauges, downstream eccentric expander (flat on bottom), downstream **safety relief valve** sized for full PRV fail-open flow, and a normally closed **globe-valve** bypass.
- **Desuperheater (attemperator):** Injects atomized clean water into superheated steam to cool it near saturation ($5\text{--}10\ ^\circ\text{C}$ above $T_{\text{sat}}$), increasing total steam mass flow.

![[steam-02-prv-station.webp|420]]
*PRV station layout and isenthalpic throttling on $T$-$s$ coordinates ($1.2 \to 0.30\ \text{MPa}$).*

- **Warm-up vs. running load:** Cold-startup pipe warm-up condensate is typically $5\text{--}10\times$ the steady radiation load.
- **Coil stall:** Occurs when a throttling control valve drops coil pressure $P_{\text{in}} \le P_{\text{back}}$ ($\Delta P_{\text{trap}} \le 0$). Fix with gravity drainage or a pumping trap.
- **Direct vs. indirect heating:** Indirect coils preserve clean condensate; direct sparging dilutes the product and loses condensate.

![[steam-06-condensate-loads-stall.webp|420]]
*Pipe warm-up surge versus running load (left) and coil stall pressure balance (right).*

- **Steam trap:** Automatic valve discharging condensate and air while holding live steam. **Nonreturn traps** discharge to lower pressure; **return traps** (pumping traps) use live steam to return condensate to a higher-pressure receiver or boiler.
- **Trap failures and diagnostics:** **Failed closed** waterlogs equipment; **failed open** wastes live steam and raises return back pressure. At an open test tee, flash steam drifts as lazy white mist at the mouth; live steam jets sharply with a clear gap at the nozzle.

| Trap Type | Family | Discharge | Air Venting | Water Hammer | Primary Use |
| :---- | :---- | :---- | :---- | :---- | :---- |
| **F&T** | Mechanical | Continuous, $T_{\text{sat}}$ | Excellent (integral) | Fair | Heat exchangers, coils |
| **Inverted Bucket** | Mechanical | Intermittent, $T_{\text{sat}}$ | Slow (bleed hole) | Excellent | General process, HP mains |
| **Balanced-Pressure** | Thermostatic | Intermittent, subcooled | Excellent | Poor | Radiators, air vents |
| **Bimetallic** | Thermostatic | Modulating, subcooled | Excellent | Excellent | Steam tracing, superheat |
| **Thermodynamic Disc** | Thermodynamic | Intermittent, $T_{\text{sat}}$ | Fair | Excellent | HP drip legs ($P_{\text{back}} \le 50\text{--}80\%,P_{\text{in}}$) |

![[steam-03-trap-families.webp|420]]
*Mechanical, thermostatic, and thermodynamic steam trap operating principles.*

- **Flash steam and flash vessel:** Vapor formed when saturated condensate throttles isenthalpically to $P_2 < P_1$. A vertical flash vessel limits upward steam velocity to $V_{\text{steam}} \le 3.0\ \text{m/s}$, drains liquid via a bottom F&T trap, and fits a back-pressure relief valve.

![[steam-04-flash-recovery.webp|420]]
*Vertical flash recovery vessel and IAPWS-IF97 flash fraction curves.*

- **Vented vs. pressurized return:** Vented receivers sit at $P_{\text{atm}}$ ($85\text{--}98\ ^\circ\text{C}$) and pump to the deaerator; pressurized systems stay above $P_{\text{atm}}$ to eliminate flash losses.
- **Steam-powered pumping trap:** Gravity-filled float pump using live steam to push boiling condensate ($98\text{--}100\ ^\circ\text{C}$) with zero cavitation and no electric power.

![[steam-05-condensate-return-npsh.webp|420]]
*Vented receiver flooded suction versus pumping trap (left) and vapor-head margin (right).*

## 2. Formulas

### Steam line sizing and pressure drop

Velocities: saturated mains $25\text{--}40\ \text{m/s}$ ($50$ max); superheated $50\text{--}77\ \text{m/s}$; atmospheric exhaust $40\text{--}60\ \text{m/s}$; vacuum exhaust $100\text{--}120\ \text{m/s}$. Keep header $\Delta P < 5\text{--}10\%$ of $P_1$.

$$\dot{V} = \dot{m},v = \frac{\pi}{4},D_i^2,V, \qquad D_i = \sqrt{\frac{4,\dot{m},v}{\pi,V}}, \qquad \Delta P = f,\frac{L_{\text{eq}}}{D_i},\frac{\rho,V^2}{2}$$

$\dot{m}$ ($\text{kg/s}$), $v$ ($\text{m}^3/\text{kg}$ at $P_{\text{abs}}$), $\rho=1/v$ ($\text{kg/m}^3$), $D_i=\text{OD}-2t$ ($\text{m}$), $f=0.014\text{--}0.020$, $L_{\text{eq}}$ ($\text{m}$), $\Delta P$ ($\text{Pa}$).

### PRV throttling and spray desuperheating

$$h_2 = h_1, \qquad {}^\circ\text{SH} = T_2 - T_{\text{sat}}(P_2), \qquad \dot{m}*w = \dot{m}1,\frac{h_1 - h{\text{out}}}{h*{\text{out}} - h_w}$$

$h$ ($\text{kJ/kg}$), $h_w \approx h_f(T_w)$, $\dot{m}_{\text{tot}} = \dot{m}_1 + \dot{m}_w$.

### Condensate loads, trap sizing, and stall

$$m_{\text{wu}} = \frac{m_{\text{pipe}},c_{p,\text{pipe}},(T_{\text{sat}} - T_{\text{init}})}{h_{fg}}, \qquad \dot{m}*{\text{wu}} = \frac{m*{\text{wu}}}{t_{\text{wu}}}, \qquad \dot{m}*{\text{run}} = \frac{3{,}600,\dot{Q}*{\text{loss}}}{h_{fg}}$$

$$\dot{m}*s = \frac{(1+\varepsilon),m_p,c_p,\Delta T}{t,h*{fg}}, \qquad \dot{m}*{\text{trap}} = \text{SF},\dot{m}*{\text{cond}}, \qquad \Delta P_{\text{trap}} = P_{\text{in}} - P_{\text{back}}$$

$m_{\text{pipe}}=wL$ ($\text{kg}$), $c_{p,\text{pipe}}=0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$ ($0.60$ if stated on board), $t_{\text{wu}},t$ ($\text{h}$), $\dot{Q}*{\text{loss}}$ ($\text{kW}$), $\text{SF}=2.0\text{--}3.0$. $P*{\text{back}}=P_{\text{header}}+\rho_w g h_{\text{lift}}+\Delta P_f$; stalls if $\Delta P_{\text{trap}}\le 0$.

### Flash steam and flash vessel sizing

$$x_f = \frac{h_{f1}-h_{f2}}{h_{fg2}}, \qquad \dot{m}_f = x_f,\dot{m}_c, \qquad \dot{Q}*f = \dot{m}f,h{fg2}, \qquad D_v = \sqrt{\frac{4,\dot{m}f,v{g2}}{\pi,V*{\text{steam}}}}$$

$h_{f1}$ at $P_1$ abs; $h_{f2},h_{fg2},v_{g2}$ at $P_2$ abs; $V_{\text{steam}}\le 3.0\ \text{m/s}$. Size two-phase return lines for flash velocity ($15\text{--}20\ \text{m/s}$ max).

### Condensate fuel savings and pump NPSH

Rule of thumb: every $6\ ^\circ\text{C}$ feedwater rise saves $\approx 1\%$ boiler fuel.

$$\dot{Q}*{\text{save}} = \dot{m}c(h{f,c}-h*{f,\text{makeup}}), \qquad \dot{m}*{\text{fuel,saved}} = \frac{\dot{Q}*{\text{save}}}{\eta_{\text{boiler}},\text{HHV}}$$

$$\text{NPSH}*a = \frac{P*{\text{surf}}-P_{\text{vap}}(T)}{\rho,g} + h_s - h_{f,\text{suction}} \ge \text{NPSH}_r$$

$\dot{m}*c$ ($\text{kg/s}$), $\eta*{\text{boiler}}$ (decimal), $\text{HHV}$ ($\text{kJ/kg}$), $P$ ($\text{Pa}$ abs), $\rho$ ($\text{kg/m}^3$ at $T_c$), $h_s$ ($\text{m}$).

## 3. Worked answers

**1. Steam header sizing** Given: $\dot{m}=4.5\ \text{kg/s}$ at $1.0\ \text{MPa}$ abs ($v_g=0.19435\ \text{m}^3/\text{kg}$, $\rho=5.1454\ \text{kg/m}^3$), $L_{\text{eq}}=180\ \text{m}$, $f=0.016$, $V=32\ \text{m/s}$; Sch 40 NPS 6 ($168.3$, $t=7.11\ \text{mm}$) vs. NPS 8 ($219.1$, $t=8.18\ \text{mm}$). $\dot{V}=(4.5\ \text{kg/s})(0.19435\ \text{m}^3/\text{kg})=0.8746\ \text{m}^3/\text{s}$ $D_{\text{req}}=\sqrt{4(0.8746)/(\pi\times 32)}=0.18654\ \text{m}=\boxed{186.5\ \text{mm}}$ $D_{i,6}=168.3-2(7.11)=154.08\ \text{mm}$ ($V=46.9\ \text{m/s}$, $\Delta P=105.8\ \text{kPa}$, reject) $D_{i,8}=219.1-2(8.18)=202.74\ \text{mm}\implies\boxed{\text{NPS 8 Sch 40}}$ $V_{\text{act}}=4(0.8746)/[\pi(0.20274)^2]=\boxed{27.1\ \text{m/s}}$ $\Delta P=(0.016)(180/0.20274)(5.1454)(27.09)^2/2=26{,}820\ \text{Pa}=\boxed{26.8\ \text{kPa}}$ ($2.68\%$ of $P_1$)

**2. PRV throttling and desuperheater** Given: $\dot{m}*1=2.5\ \text{kg/s}$ sat. steam at $1.2\ \text{MPa}$ abs ($h_1=2{,}783.77\ \text{kJ/kg}$) to $0.30\ \text{MPa}$ abs ($T*{\text{sat},2}=133.53\ ^\circ\text{C}$, $h(150)=2{,}761.18$, $h(200)=2{,}865.95\ \text{kJ/kg}$); cooled to $145\ ^\circ\text{C}$ ($h_{\text{out}}=2{,}750.33\ \text{kJ/kg}$) using $60\ ^\circ\text{C}$ water ($h_w=251.15\ \text{kJ/kg}$). $T_2=150+\dfrac{2{,}783.77-2{,}761.18}{2{,}865.95-2{,}761.18}(50)=\boxed{160.8\ ^\circ\text{C}}$ (exact: $160.6\ ^\circ\text{C}$) ${}^\circ\text{SH}=160.55-133.53=\boxed{27.0\ ^\circ\text{C}}$ $\dot{m}*w=(2.5\ \text{kg/s})\dfrac{2{,}783.77-2{,}750.33}{2{,}750.33-251.15}=\boxed{0.03345\ \text{kg/s}}=\boxed{120.4\ \text{kg/h}}$ $\dot{m}*{\text{tot}}=2.5+0.03345=\boxed{2.533\ \text{kg/s}}$

**3. Pipe warm-up and drip-trap sizing** Given: $120\ \text{m}$ main ($w=16.07\ \text{kg/m}$, $c_p=0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$), $28\to 158.83\ ^\circ\text{C}$ ($0.60\ \text{MPa}$ abs, $h_{fg}=2{,}085.64\ \text{kJ/kg}$) in $20\ \text{min}$; loss $110\ \text{W/m}$; return $0.15\ \text{MPa}$ abs; $\text{SF}=2.0$. $m_{\text{pipe}}=(120\ \text{m})(16.07\ \text{kg/m})=1{,}928.40\ \text{kg}$ $Q_{\text{wu}}=(1{,}928.40\ \text{kg})(0.49)(158.83-28)=123{,}623.4\ \text{kJ}$ $m_{\text{wu}}=123{,}623.4/2{,}085.64=\boxed{59.3\ \text{kg}}$; $\dot{m}*{\text{wu}}=59.27/(20/60\ \text{h})=\boxed{177.8\ \text{kg/h}}$ $\dot{m}*{\text{run}}=[(110\times 120/1{,}000)\times 3{,}600]/2{,}085.64=\boxed{22.8\ \text{kg/h}}$ $\dot{m}*{\text{trap}}=2.0(177.82\ \text{kg/h})=\boxed{356\ \text{kg/h}}$ at $\Delta P*{\text{trap}}=600-150=\boxed{450\ \text{kPa}}$

**4. Batch kettle and coil stall** Given: $2{,}400\ \text{kg}$ ($c_p=3.85\ \text{kJ/kg}\cdot{}^\circ\text{C}$), $25\to 95\ ^\circ\text{C}$ in $45\ \text{min}$, $8\%$ loss, $0.40\ \text{MPa}$ abs ($h_{fg}=2{,}133.33\ \text{kJ/kg}$), $\text{SF}=2.5$. Part load: $P_{\text{in}}=120\ \text{kPa}$ abs, $h_{\text{lift}}=3.5\ \text{m}$ into $101.325\ \text{kPa}$ abs ($\rho_w=960\ \text{kg/m}^3$). $Q_{\text{tot}}=1.08(2{,}400)(3.85)(70)=698{,}544\ \text{kJ}$ $\dot{m}*s=698{,}544/[(45/60)(2{,}133.33)]=\boxed{436.6\ \text{kg/h}}$; $\dot{m}*{\text{trap}}=2.5(436.59)=\boxed{1{,}092\ \text{kg/h}}$ $P_{\text{back}}=101.325+(960)(9.81)(3.5)/1{,}000=134.29\ \text{kPa}$ abs $\Delta P_{\text{trap}}=120.0-134.29=\boxed{-14.3\ \text{kPa}<0\implies\text{stalls}}$

**5. Flash steam and vessel diameter** Given: $\dot{m}*c=3{,}600\ \text{kg/h}$ ($1.0\ \text{kg/s}$) at $1.0\ \text{MPa}$ abs ($h*{f1}=762.68\ \text{kJ/kg}$) to $0.20\ \text{MPa}$ abs ($h_{f2}=504.68$, $h_{fg2}=2{,}201.56\ \text{kJ/kg}$, $v_{g2}=0.88574\ \text{m}^3/\text{kg}$); $V_{\text{steam}}\le 3.0\ \text{m/s}$. $x_f=(762.68-504.68)/2{,}201.56=0.11719=\boxed{11.72\%}$ $\dot{m}*f=(0.11719)(3{,}600)=\boxed{421.9\ \text{kg/h}}$; $\dot{m}*{\text{liq}}=\boxed{3{,}178.1\ \text{kg/h}}$ $\dot{Q}_f=(0.11719\ \text{kg/s})(2{,}201.56\ \text{kJ/kg})=\boxed{258.0\ \text{kW}}$ $D_v=\sqrt{4(0.11719)(0.88574)/(\pi\times 3.0)}=0.2099\ \text{m}=\boxed{210\ \text{mm}}$

**6. Condensate fuel savings and pump NPSH** Given: $\dot{m}*c=4{,}000\ \text{kg/h}$ ($1.1111\ \text{kg/s}$) at $96\ ^\circ\text{C}$ ($h*{f,c}=402.23\ \text{kJ/kg}$, $P_{\text{vap}}=87.77\ \text{kPa}$, $\rho=961.19\ \text{kg/m}^3$) vs. $26\ ^\circ\text{C}$ ($h_{f,\text{makeup}}=109.02\ \text{kJ/kg}$); $6{,}000\ \text{h/yr}$, $\eta_b=0.82$, $\text{HHV}=42{,}500\ \text{kJ/kg}$; vented tank ($101.325\ \text{kPa}$), $h_f=0.45\ \text{m}$, $\text{NPSH}*r=2.0\ \text{m}$. $\dot{Q}*{\text{save}}=(1.1111\ \text{kg/s})(402.23-109.02\ \text{kJ/kg})=\boxed{325.8\ \text{kW}}$ $\dot{m}*{\text{fuel}}=325.79/[(0.82)(42{,}500)]=0.009348\ \text{kg/s}=33.65\ \text{kg/h}$ $\text{Annual fuel saved}=(33.65\ \text{kg/h})(6{,}000\ \text{h/yr})/1{,}000=\boxed{201.9\ \text{metric tons/yr}}$ $h*{\text{margin}}=(101.325-87.77)\times 10^3/[(961.19)(9.81)]=1.4375\ \text{m}$ $h_{s,\min}=2.00+0.45-1.4375=\boxed{1.01\ \text{m}}$ ($\boxed{1.51\ \text{m}}$ with $0.50\ \text{m}$ margin)

## 4. Traps

1. **Gauge vs. absolute pressure:** Steam tables require $P_{\text{abs}}=P_{\text{gauge}}+101.325\ \text{kPa}$.
2. **Wrong $h_{fg}$ in flash fraction:** Always divide by downstream $h_{fg2}$ at $P_2$, never $h_{fg1}$.
3. **PRV outlet state:** Throttling dry saturated steam below $\approx 3.0\ \text{MPa}$ superheats it ($h_2=h_1>h_{g2}$).
4. **Pipe OD vs. inside diameter:** Continuity and Darcy-Weisbach use $D_i=\text{OD}-2t$, never OD.
5. **Boiler efficiency in fuel savings:** Divide $\dot{Q}*{\text{save}}$ by $\eta*{\text{boiler}}$ to get fuel input saved.
6. **Using $h_g$ instead of $h_{fg}$:** Condensing steam releases latent heat $h_{fg}$ only.
7. **Steel $c_p$ convention:** Modern handbooks use $0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$; use $0.60\ \text{kJ/kg}\cdot{}^\circ\text{C}$ if stated on a board stem.
8. **Concentric reducers:** They dam condensate; specify eccentric reducers flat on bottom.
9. **Vertical Y-strainers:** Install steam Y-strainers horizontally on their side so condensate cannot pool.
10. **Group trapping:** Tying multiple coils to one trap causes short-circuiting; use one trap per coil.
11. **Liquid-only return sizing:** Even $12\%$ flash steam by mass fills $>98\%$ of pipe volume; size for flash velocity.
12. **Disc trap back pressure:** Fails open when $P_{\text{back}}>50\text{--}80\%$ of $P_{\text{in}}$; use F&T or IB instead.
