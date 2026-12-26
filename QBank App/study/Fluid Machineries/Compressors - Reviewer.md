---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Fluid Machineries
topic: "Compressors"
drill: fmach-compressors
board-subject: PIPE
tags:
  - fluid-machineries
  - compressors
  - reviewer
---

# Compressors - Reviewer

> [!abstract] What this lesson asks for
> - Classify positive-displacement (reciprocating, rotary) and dynamic (centrifugal, axial) compressors by flow, pressure ratio, and operating curve.
> - Compute single-stage polytropic, isentropic, and isothermal work, discharge temperature, cooling heat, and efficiencies.
> - Calculate reciprocating displacement, clearance volumetric efficiency, intake capacity, free air delivered (FAD), piston speed, stroke position, and MEP.
> - Find optimum interstage pressures, minimum multistage work, staging savings, and intercooler heat rejection.
> - Evaluate centrifugal Euler work, Wiesner slip, axial reaction and stage count, corrected map flow, surge margin, and screw built-in volume ratio.
> - Distinguish rotating stall, surge, and choke (stonewall) on a compressor map and identify capacity and anti-surge controls.

Full treatment, derivations and every worked step: [[Compressors]].

## 1. Terms

- **Compressor:** Raises gas pressure enough that density change and heating matter. Positive-displacement units deliver nearly constant volume flow while pressure follows the system; dynamic units deliver nearly constant pressure while flow follows the system.
- **Reciprocating compressor:** Traps gas in a cylinder and compresses it with a piston through four strokes (compression, delivery, clearance re-expansion, suction). Discharge temperature and volumetric efficiency limit one stage to $r \approx 4$ to $6$.
- **Clearance ($c$) and volumetric efficiency ($\eta_v$):** $c=V_c/V_D$ is dead space over displacement. $\eta_v$ is intake volume per stroke over displacement; it falls as $r$ or $c$ rises.
- **Capacity vs. free air delivered (FAD):** Capacity ($\dot V_1'$) is actual volume drawn in at cylinder intake $(p_1,T_1)$; FAD ($\dot V_F$) restates that mass at ambient (or standard) air conditions.
- **Intercooling and aftercooling:** An intercooler cools gas at nearly constant pressure between stages back toward $T_1$, shrinking volume and cutting work. An aftercooler follows the final stage to condense moisture.
- **Centrifugal compressor:** Radial dynamic machine (inducer, impeller, diffuser, volute). About half the static pressure rise occurs in the impeller and half in the diffuser; stage ratio is 1.5 to 3.
- **Slip factor ($\sigma$):** Ratio of actual to ideal exit tangential velocity ($C_{\theta 2}/C_{\theta 2}'$). A passage eddy deflects exit flow backward, reducing work input without direct friction loss; more blades raise $\sigma$.
- **Axial compressor:** Alternating rotor (moving) and stator (fixed) diffuser cascades at nearly constant radius. Stage ratio is 1.1 to 1.4 to avoid boundary-layer stall, requiring 8 to 15 stages; standard design uses 50 percent degree of reaction ($R=0.5$) for symmetrical velocity triangles.
- **Rotating stall, surge, and choke:** Rotating stall is local separation traveling around the annulus. **Surge** is violent, cyclic, system-wide flow reversal left of the characteristic peak; the **surge line** is the low-flow stability limit. **Choke (stonewall)** is the sonic maximum-flow limit where the speed line turns vertical.
- **Rotary compressors:** Valveless positive-displacement units. Screw (oil-flooded or oil-free), sliding vane, liquid ring, and scroll have internal compression; **Roots (lobe) blowers** have no internal compression and rely on discharge back-flow.

| Family | Energy transfer | Range (Capote & Mandawe / textbook) |
| :---- | :---- | :---- |
| Reciprocating | Piston reduces trapped volume | To 10,000 $\text{ft}^3/\text{min}$; to 1,000 atm |
| Rotary | Rotating pockets carry or compress gas | To 50,000 $\text{ft}^3/\text{min}$ (dry, 5 to 20 psi); 75 psig (liquid seal) |
| Centrifugal | Impeller + diffuser | 500 to 100,000 $\text{ft}^3/\text{min}$; stage ratio 1.5 to 3 |
| Axial | Rotor + stator cascades | 2,000 to 100,000 $\text{ft}^3/\text{min}$; stage ratio 1.1 to 1.4 |

![[5.6-01-compression-paths-pv.png|420]]
*Idealized isothermal, polytropic, and isentropic compression paths ($r=6$). Compressors, Section 1.*

> [!tip] Quick fact Clearance does **not** change work per kilogram delivered because re-expanding clearance gas returns its compression work. Larger clearance only reduces mass drawn in per stroke, lowering total power for a fixed cylinder.

## 2. Formulas

Air constants unless stated: $R=0.287\ \text{kJ/(kg K)}$, $k=1.4$, $c_p=1.005\ \text{kJ/(kg K)}$ ($1.0$ in Capote), $c_{pw}=4.187\ \text{kJ/(kg K)}$, $1\ \text{hp}=0.746\ \text{kW}$. All pressures $p$ ($\text{kPa}$) and temperatures $T$ ($\text{K}$) in ratios are **absolute**; $r=p_2/p_1$.

**Compression work, temperature, heat, and efficiencies** $$W_{\text{poly}}=\frac{n}{n-1}p_1\dot V_1'\left[r^{\frac{n-1}{n}}-1\right], \qquad W_{\text{iso}}=p_1\dot V_1'\ln r$$

- Isentropic $W_s$ uses $n=k$. $p_1$ in $\text{kPa}$ and $\dot V_1'$ in $\text{m}^3/\text{s}$ give $\text{kW}$; $p_1\dot V_1'=\dot m R T_1$.
- Temperature and exponent: $T_2=T_1 r^{(n-1)/n}$, $\quad \dfrac{n-1}{n}=\dfrac{\ln(T_2/T_1)}{\ln r}$.
- Polytropic cooling heat: $q_{\text{out}}=c_v\dfrac{k-n}{n-1}(T_2-T_1)$.
- Efficiencies: $\eta_{\text{iso}}=W_{\text{iso}}/W_{\text{actual}}$, $\quad \eta_s=W_s/W_{\text{actual}}=(T_{2s}-T_1)/(T_2-T_1)$, $\quad e_c=W_{\text{fluid}}/W_{\text{brake}}$, $\quad e_m=W_{\text{ind}}/W_{\text{brake}}$.
- Polytropic efficiency: $\eta_p=\dfrac{(k-1)/k}{(n-1)/n}$, $\quad \eta_s=\dfrac{r^{(k-1)/k}-1}{r^{(k-1)/(k\eta_p)}-1}$.

**Reciprocating geometry, clearance, capacity, and MEP** $$V_D=\frac{\pi}{4}D^2 L N \quad (\times 2\ \text{double-acting;}\ \times\ \text{cylinders}), \qquad \eta_v=1+c-c,r^{1/n}$$

- Double-acting with rod $d$: return area $\frac{\pi}{4}(D^2-d^2)$. Mean piston speed: $v_p=2LN$.
- Capacity, FAD, limit: $\dot V_1'=\eta_v V_D$, $\quad \dot V_F=\dot V_1'\dfrac{p_1 T_F}{p_F T_1}$, $\quad r_{\max}=[(1+c)/c]^n$.
- Mean effective pressure: $p_m=W/\dot V_D$ ($\text{kW}$ over $\text{m}^3/\text{s}$ gives $\text{kPa}$).
- Piston travel before discharge opens: $L_1=L(1+c)$, $\quad L_2=L_1(p_1/p_2)^{1/n}$, $\quad s=L_1-L_2$.

![[5.6-02-indicator-diagram.png|420]]
*Single-stage reciprocating indicator diagram with clearance ($c=0.08$, $n=1.3$, $r=5$). Compressors, Section 3.*

**Multistage compression ($s$ stages, perfect intercooling to $T_1$)** $$p_x=\sqrt{p_1 p_2} \quad (s=2), \qquad r_s=\left(\frac{p_f}{p_1}\right)^{1/s}, \qquad W_{\min}=\frac{s,n}{n-1}p_1\dot V_1'\left[r_s^{\frac{n-1}{n}}-1\right]$$

- Three stages: $p_x=\sqrt[3]{p_1^2 p_f}$, $\quad p_y=\sqrt[3]{p_1 p_f^2}$. Imperfect intercooling ($T_b=\phi T_1$): $p_x=\sqrt{p_1 p_2},\phi^{1/(2a)}$, $a=(n-1)/n$.
- Intercooler heat per cooler: $Q=\dot m c_p(T_x-T_1)=\dot m_w c_{pw}\Delta T_w$.

![[5.6-04-two-stage-pv.png|420]]
*Two-stage compression with perfect intercooling showing work saved against one stage ($r=9$, $n=1.3$). Compressors, Section 4.*

**Dynamic stages, maps, and screw compressors** $$w=U_2 C_{\theta 2}-U_1 C_{\theta 1}, \qquad \frac{p_{03}}{p_{01}}=\left[1+\frac{\eta_s w}{c_p T_{01}}\right]^{\frac{k}{k-1}}$$

- Centrifugal (axial entry, $\beta_2'$ from radial, $Z$ blades): $\sigma=1-\dfrac{\sqrt{\cos\beta_2'}}{Z^{0.7}}$, $\quad C_{\theta 2}=\sigma U_2-C_{r2}\tan\beta_2'$, $\quad w=U_2 C_{\theta 2}/1000\ (\text{kJ/kg})$.
- Axial (constant $C_a$, $\beta$ from axial, work-done factor $\lambda$): $\Delta T_0=\dfrac{\lambda U C_a(\tan\beta_1-\tan\beta_2)}{c_p}$, $\quad R=\dfrac{C_a}{2U}(\tan\beta_1+\tan\beta_2)$, $\quad s=\lceil\ln r_{\text{total}}/\ln r_{\text{stage}}\rceil$.
- Map corrections ($\theta=T_{01}/288.15\ \text{K}$, $\delta=p_{01}/101.325\ \text{kPa}$): $\dot m_{\text{corr}}=\dot m\sqrt{\theta}/\delta$, $\quad N_{\text{corr}}=N/\sqrt{\theta}$, $\quad SM=(\dot m_{\text{op}}-\dot m_{\text{surge}})/\dot m_{\text{op}}$.
- Screw built-in pressure ratio: $r_i=V_i^{,k}$; matched when $p_d=r_i p_1$.

![[5.6-07-impeller-exit-triangle-slip.png|420]]
*Centrifugal impeller exit velocity triangle with and without slip (backward-curved blades). Compressors, Section 5.3.*

![[5.6-10-compressor-map.png|420]]
*Dynamic compressor performance map showing speed lines, surge line, choke limit, and efficiency island. Compressors, Section 7.1.*

## 3. Worked answers

**1. Free air delivered (Capote & Mandawe Prob. 11, Past ME Board)** Given: Single-acting, $D=0.355\ \text{m}$, $L=0.381\ \text{m}$, $N=150\ \text{rpm}$, $c=0.05$, $n=1.3$, intake $97.9\ \text{kPa}$ and $300.15\ \text{K}$, discharge $379\ \text{kPa}$; ambient $100\ \text{kPa}$, $293.15\ \text{K}$. $V_D=\frac{\pi}{4}(0.355\ \text{m})^2(0.381\ \text{m})(150/60\ \text{s}^{-1})=0.09428\ \text{m}^3/\text{s}$ $\eta_v=1+0.05-0.05(379/97.9)^{1/1.3}=0.9084$ $\dot V_1'=0.9084(0.09428\ \text{m}^3/\text{s})=0.08564\ \text{m}^3/\text{s}$ $\dot V_F=(0.08564\ \text{m}^3/\text{s})\dfrac{97.9\ \text{kPa}}{100\ \text{kPa}}\dfrac{293.15\ \text{K}}{300.15\ \text{K}}=\boxed{0.0819\ \text{m}^3/\text{s}}$

**2. Piston travel before discharge opens (Capote & Mandawe Prob. 7)** Given: $L=250\ \text{mm}$, $c=0.06$, $p_1=0.98\ \text{bar}$, $p_2=3.8\ \text{bar}$, $n=1.25$. $L_1=250\ \text{mm}(1+0.06)=265.0\ \text{mm}$ $L_2=265.0\ \text{mm}(0.98/3.8)^{1/1.25}=89.62\ \text{mm}$ $s=265.0-89.62=175.38\ \text{mm}\Rightarrow s/L=175.38/250=\boxed{70.15\%}$

**3. Shaft power and double-acting displacement per stroke (Capote & Mandawe Prob. 40)** Given: $\dot V_1'=0.047\ \text{m}^3/\text{s}$, $p_1=101.325\ \text{kPa}$, $r=6$, $c=0.05$, $k=1.4$, overall efficiency $0.656$, double-acting at $200\ \text{rpm}$.[^1] $W_s=\frac{1.4}{0.4}(101.325\ \text{kPa})(0.047\ \text{m}^3/\text{s})[6^{0.4/1.4}-1]=11.14\ \text{kW}$ $W_{\text{shaft}}=11.14\ \text{kW}/0.656=\boxed{17.0\ \text{kW}}$ $\eta_v=1+0.05-0.05(6)^{1/1.4}=0.8702\Rightarrow \dot V_D=0.047/0.8702=0.05401\ \text{m}^3/\text{s}$ $V_{\text{stroke}}=\dfrac{(0.05401\ \text{m}^3/\text{s})(60\ \text{s/min})}{(200\ \text{rev/min})(2\ \text{strokes/rev})}=0.00810\ \text{m}^3=\boxed{8.10\ \text{L}}$

**4. Two-stage minimum-work first-stage power (Capote & Mandawe Prob. 25)** Given: $\dot V_1=17/60\ \text{m}^3/\text{s}$, $p_1=1\ \text{bar}$, $T_1=306\ \text{K}$, $p_2=16\ \text{bar}$, $n=1.3$, complete intercooling.[^2] $p_x=\sqrt{(1\ \text{bar})(16\ \text{bar})}=4\ \text{bar}$ $T_x=306\ \text{K}(4/1)^{0.3/1.3}=421.36\ \text{K}$ $\dot m=\dfrac{(101.325\ \text{kPa})(17/60\ \text{m}^3/\text{s})}{(0.287\ \text{kJ/(kg K)})(306\ \text{K})}=0.3269\ \text{kg/s}$ $W_1=\frac{1.3}{0.3}(0.3269\ \text{kg/s})(0.287\ \text{kJ/(kg K)})(421.36-306)\ \text{K}=\boxed{46.9\ \text{kW}}$

**5. Exponent and power from discharge temperature (Capote & Mandawe Prob. 33)** Given: $\dot V_1=0.10\ \text{m}^3/\text{s}$, $p_1=100\ \text{kPa}$, $T_1=294.15\ \text{K}$, $p_2=689\ \text{kPa}$, $T_2=423.15\ \text{K}$.[^3] $\dfrac{n-1}{n}=\dfrac{\ln(423.15/294.15)}{\ln(689/100)}=0.1884\Rightarrow n=\boxed{1.232}$ $W=\dfrac{1}{0.1884}(100\ \text{kPa})(0.10\ \text{m}^3/\text{s})[6.89^{0.1884}-1]=\boxed{23.28\ \text{kW}}$

**6. Three-stage pressures, power, and intercooler heat** Given: $\dot V_1=0.20\ \text{m}^3/\text{s}$, $p_1=100\ \text{kPa}$, $T_1=300\ \text{K}$, $p_f=1000\ \text{kPa}$, $n=1.3$, $c_p=1.005\ \text{kJ/(kg K)}$, perfect intercooling. $\dot m=(100)(0.20)/[(0.287)(300)]=0.2323\ \text{kg/s}$ $r_s=10^{1/3}=2.1544\Rightarrow p_x=\boxed{215.4\ \text{kPa}},\quad p_y=\boxed{464.2\ \text{kPa}}$ $W_3=3\left(\frac{1.3}{0.3}\right)(100\ \text{kPa})(0.20\ \text{m}^3/\text{s})[2.1544^{0.3/1.3}-1]=\boxed{50.38\ \text{kW}}$ $T_x=300\ \text{K}(2.1544)^{0.3/1.3}=358.1\ \text{K}$ $Q_{\text{cool}}=2(0.2323\ \text{kg/s})(1.005\ \text{kJ/(kg K)})(358.1-300)\ \text{K}=\boxed{27.14\ \text{kW}}$

**7. Centrifugal impeller with slip and axial stage count** *Centrifugal:* $Z=20$, $\beta_2'=30^\circ$, $U_2=420\ \text{m/s}$, $C_{r2}=100\ \text{m/s}$, $T_{01}=300\ \text{K}$, $\eta_s=0.82$. $\sigma=1-\sqrt{\cos 30^\circ}/20^{0.7}=\boxed{0.886}$ $C_{\theta 2}=0.886(420)-100\tan 30^\circ=314.3\ \text{m/s}\Rightarrow w=420(314.3)/1000=\boxed{132.0\ \text{kJ/kg}}$ $p_{03}/p_{01}=\left[1+\frac{0.82(132.0)}{1.005(300)}\right]^{3.5}=\boxed{2.93}$ *Axial ($R=0.5$):* $U=250\ \text{m/s}$, $C_a=150\ \text{m/s}$, $\beta_1=50^\circ$, $\lambda=0.86$, $\eta_s=0.88$, $T_{01}=300\ \text{K}$, overall $r=8$. $\tan\beta_2=(250/150)-\tan 50^\circ=0.4749\Rightarrow \beta_2=25.4^\circ$ $\Delta T_0=\frac{0.86(250)(150)(1.1918-0.4749)}{1005}=\boxed{23.0\ \text{K}}$ $r_{\text{stage}}=\left[1+\frac{0.88(23.0)}{300}\right]^{3.5}=\boxed{1.257}\Rightarrow s=\dfrac{\ln 8}{\ln 1.257}=9.1\Rightarrow \boxed{10\ \text{stages}}$

## 4. Traps

- **Gauge vs. absolute pressure:** Convert gauge pressures to absolute before taking $r=p_2/p_1$ or $p_x=\sqrt{p_1 p_2}$, then convert back if gauge is asked.
- **Capacity vs. displacement in power:** Always use actual intake volume $\dot V_1'=\eta_v V_D$ in $W$, never $V_D$.
- **Suction volume vs. free air:** Capacity is at cylinder intake $(p_1,T_1)$; free air is at ambient $(p_F,T_F)$. Standard air varies ($15\ ^\circ\text{C}$, $20\ ^\circ\text{C}$, or $21.11\ ^\circ\text{C}$ in Capote Prob. 31); read the statement.
- **Factor $s$ and stage junction:** Multiply the whole multistage work bracket by $s$. In three-stage units, "between 2nd and 3rd stage" is $p_y=\sqrt[3]{p_1 p_f^2}$, not $p_x$.
- **Clearance and power:** Clearance does not change work per kilogram, but lowers delivered mass and total power for a fixed displacement.
- **Efficiency definitions:** Capote defines compressor efficiency as fluid over brake power, while board problems often define overall or adiabatic efficiency as isentropic (or isothermal) work over shaft or motor input. Check numerator and denominator.
- **Constants and stage rounding:** Capote uses $c_p=1.0\ \text{kJ/(kg K)}$ while Cengel uses $1.005$ (0.5 percent difference in intercooler heat). Always round dynamic stage counts **up**.
- **Blade angles and reaction:** Centrifugal blade angles are measured from radial or tangential depending on the text; axial angles from axial. Standard axial reaction is 50 percent (a 53 percent reviewer figure lacks a primary source).
- **Surge vs. stall vs. choke:** Surge is cyclic and system-wide (open the recycle/anti-surge valve, never close the discharge throttle); stall is local; choke is the high-flow sonic limit.

[^1]: Capote and Mandawe Prob. 40 (p. II-34) states "200 strokes per minute" for a double-acting cylinder but divides by $200\times 2$, reading 200 as rpm, and computes actual power as isentropic power over 65.6 percent overall efficiency.

[^2]: Capote and Mandawe Prob. 25 (pp. II-24 to II-25) substitutes $101.325\ \text{kPa}$ for $1\ \text{bar}$, giving $46.9\ \text{kW}$ (choice a); exact $1\ \text{bar}=100\ \text{kPa}$ gives $46.3\ \text{kW}$.

[^3]: Unrounded arithmetic gives $23.28\ \text{kW}$; Capote and Mandawe (p. II-29) prints $23.24\ \text{kW}$ from intermediate rounding.
