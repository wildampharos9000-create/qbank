---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Heat exchangers"
drill: ht-boiling-condensation-and-heat
board-subject: PIPE
tags:
  - heat-transfer
  - boiling
  - condensation
  - heat-exchangers
  - lmtd
  - effectiveness-ntu
  - pipe
  - reviewer
---

# Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU) - Reviewer

> [!abstract] What this lesson asks for
> - Identify pool boiling regimes, critical heat flux (burnout), and the Leidenfrost point on Nukiyama's curve.
> - Calculate water pool/flow boiling coefficients, pressure-scaled boiling rates, and Zuber critical heat flux.
> - Compute Nusselt laminar film condensation coefficients, heat rates, condensation rates, and $Re_f$ on vertical plates and $N$-tier horizontal tube banks.
> - Evaluate $U_i$ and $U_o$ across five-resistance cylindrical walls with fouling.
> - Size heat exchangers by LMTD (parallel flow, counterflow, condensers, boilers, $F$ factor) and rate unknown outlets by $\varepsilon$-NTU.

Full treatment, derivations, and every worked step: [[Boiling, Condensation, and Heat Exchanger Sizing (LMTD and Effectiveness-NTU)]].

## 1. Terms

- **Excess temperature ($\Delta T_e$):** Wall superheat above saturation, $\Delta T_e=T_s-T_{\text{sat}}$, governing boiling heat flux.
- **Pool vs. flow boiling:** Pool boiling heats a quiescent liquid via buoyancy and bubble agitation; flow boiling pumps liquid through a heated tube or channel.
- **Subcooled vs. saturated boiling:** Subcooled (local) boiling has $T_{\text{bulk}}<T_{\text{sat}}$ so bubbles collapse near the wall; saturated (bulk) boiling has $T_{\text{bulk}}=T_{\text{sat}}$ so bubbles reach the free surface.
- **Nukiyama's pool boiling regimes (water at $1,\text{atm}$):**
  1. *Free convection* ($\Delta T_e\lesssim 5^\circ\text{C}$): no wall bubbles; superheated liquid rises and evaporates at the surface.
  2. *Nucleate boiling* ($5^\circ\text{C}\lesssim\Delta T_e\lesssim 30^\circ\text{C}$): bubbles form at cavities and merge into vapor columns up to **Critical Heat Flux (CHF, Point C)**, $q''_{\max}\approx 1.1\text{ to }1.3,\text{MW/m}^2$. Industrial boilers operate here.
  3. *Transition boiling* ($30^\circ\text{C}\lesssim\Delta T_e\lesssim 120^\circ\text{C}$): unstable vapor patches insulate the wall so $q''_s$ falls as $\Delta T_e$ rises; seen only under temperature-controlled heating.
  4. *Film boiling* ($\Delta T_e\gtrsim 120^\circ\text{C}$): starts at the **Leidenfrost point (Point D)** ($q''_{\min}\approx 19,\text{kW/m}^2$); a continuous vapor blanket covers the wall and radiation dominates at high $T_s$.

![[ht-boil-01-boiling-curve.webp|420]]
*Nukiyama pool boiling curve for water at $1,\text{atm}$: four regimes, ONB, CHF (Point C), Leidenfrost point (Point D), and burnout jump.*

> [!tip] Quick fact In a heat-flux-controlled heater (electric wire or fuel rod), exceeding CHF forces a horizontal jump to film boiling at $\Delta T_e>1000^\circ\text{C}$, melting the heater.
> 

- **Flow boiling dryout:** Tube regimes progress from bubbly to slug, annular, and mist flow. Heat transfer peaks in annular flow and drops sharply at wall-film dryout (flow-boiling CHF).
- **Filmwise vs. dropwise condensation:** Filmwise condensation forms a continuous draining film on clean metal whose resistance grows downward; designs use filmwise correlations conservatively. Dropwise condensation on non-wetting surfaces gives $5$ to $10$ times higher $h$, but coatings degrade.
- **Noncondensable gases:** Even $1\%$ air by mass in steam cuts condensation $h$ by over $50\%$ by blanketing the film and lowering steam partial pressure; condensers run air ejectors to vent it.

![[ht-boil-02-film-condensation.webp|420]]
*Nusselt laminar film condensation on a vertical plate ($\delta\propto x^{1/4}$) and an $N$-tier horizontal tube bank ($h_N=h_1 N^{-1/4}$).*

- **Heat exchanger types:** *Double-pipe* (concentric tubes, $A_s\lesssim 20,\text{m}^2$, pure parallel or counterflow); *shell-and-tube* (tube bundle with baffles that support tubes and force cross-flow to raise $h_o$ at higher pressure drop, e.g., 1-2 or 2-4); *cross-flow* (perpendicular streams; finned passages are unmixed, bare-tube flow is mixed); *plate-and-frame* and *compact* ($\beta=A_s/V\ge 700,\text{m}^2/\text{m}^3$).
- **Fouling factor ($R''_f$):** Thermal resistance per unit area ($\text{m}^2\cdot{}^\circ\text{C/W}$) from scale or soot. Route the dirtier fluid inside the tubes for mechanical cleaning.
- **Heat capacity rate ($C$):** $C=\dot m c_p$ ($\text{W/}^\circ\text{C}$). The $C_{\min}$ stream undergoes the larger $\Delta T$; a boiling or condensing stream has $C\to\infty$.

![[ht-boil-03-hx-types-and-resistance.webp|420]]
*1-shell, 2-tube baffled shell-and-tube exchanger and its five-resistance cylindrical thermal circuit.*

## 2. Formulas

### Boiling

- **Rohsenow nucleate boiling** (properties at $T_{\text{sat}}$; $n=1.0$ water, $1.7$ others; $\sigma$ in $\text{N/m}$): $$q''_{\text{nucleate}}=\mu_f h_{fg}\left[\frac{g(\rho_f-\rho_g)}{\sigma}\right]^{1/2}\left[\frac{c_{pf}(T_s-T_{\text{sat}})}{C_{sf}h_{fg}Pr_f^n}\right]^3$$
- **Simplified water pool boiling ($1,\text{atm}$, $h$ in $\text{W/m}^2\cdot{}^\circ\text{C}$, $\Delta T_e$ in $^\circ\text{C}$):**
  - Horizontal: $h=1042(\Delta T_e)^{1/3}$ ($q''<16,\text{kW/m}^2$); $h=5.56(\Delta T_e)^3$ ($16<q''<240,\text{kW/m}^2$).
  - Vertical: $h=537(\Delta T_e)^{1/7}$ ($q''<3,\text{kW/m}^2$); $h=7.96(\Delta T_e)^3$ ($3<q''<63,\text{kW/m}^2$).
- **Pressure scaling ($p_1=0.101325,\text{MPa}$):** $h_p=h_1(p/p_1)^{0.4}$.
- **Zuber CHF** (large horizontal plate, $C_{cr}=0.131$): $q''_{\max}=0.131,h_{fg}[\sigma g\rho_g^2(\rho_f-\rho_g)]^{1/4}$.
- **Water flow boiling in smooth tubes** ($0.5$ to $14,\text{MPa}$, $p$ in $\text{MPa}$): $h=2.54(\Delta T_e)^3 e^{p/1.551}$.

### Condensation

Evaluate $\rho_f,\mu_f,k_f$ at $T_f=(T_{\text{sat}}+T_s)/2$ and $h_{fg}$ at $T_{\text{sat}}$ (subcooling: $h'_{fg}=h_{fg}+0.68,c_{pf}(T_{\text{sat}}-T_s)$; if $\rho_f\gg\rho_g$, $\rho_f(\rho_f-\rho_g)\approx\rho_f^2$).

- **Vertical plate/cylinder ($Re_f<1800$; McAdams wavy uses $1.13$):** $$\bar h_{\text{vert}}=0.943\left[\frac{\rho_f(\rho_f-\rho_g)g h_{fg}k_f^3}{\mu_f L(T_{\text{sat}}-T_s)}\right]^{1/4}$$
- **Horizontal cylinder ($D$) and $N$-tier bank** (Holman uses $0.725$; Çengel uses $0.729$): $$\bar h_{\text{horiz},N}=0.729\left[\frac{\rho_f(\rho_f-\rho_g)g h_{fg}k_f^3}{\mu_f(ND)(T_{\text{sat}}-T_s)}\right]^{1/4}=\frac{\bar h_{\text{horiz},1}}{N^{1/4}}$$
- **Orientation ratio:** $\bar h_{\text{horiz},1}/\bar h_{\text{vert}}=0.773(L/D)^{1/4}$.
- **Film Reynolds number** ($P=W$ plate, $\pi D$ vertical tube, $2L$ horizontal tube; $\dot m=\dot Q/h_{fg}$): $Re_f=4\dot m/(\mu_f P)$. Smooth laminar $Re_f<30$; wavy laminar $30<Re_f<1800$; turbulent $Re_f>1800$: $\bar h_{\text{turb}}=0.0077[g\rho_f(\rho_f-\rho_g)k_f^3/\mu_f^2]^{1/3}Re_f^{0.4}$.

### Overall coefficient $U$ and LMTD

- **Five-resistance cylindrical wall** ($A_i=\pi D_i L$, $A_o=\pi D_o L$, $U_i A_i=U_o A_o=1/R_{\text{total}}$): $$R_{\text{total}}=\frac{1}{U_i A_i}=\frac{1}{U_o A_o}=\frac{1}{h_i A_i}+\frac{R''_{f,i}}{A_i}+\frac{\ln(D_o/D_i)}{2\pi k L}+\frac{R''_{f,o}}{A_o}+\frac{1}{h_o A_o}$$ Thin, high-$k$ wall: $1/U\approx 1/h_i+R''_{f,i}+R''_{f,o}+1/h_o$.
- **Energy balances:** $\dot Q=C_h(T_{h,i}-T_{h,o})=C_c(T_{c,o}-T_{c,i})$, or $\dot Q=\dot m h_{fg}$.
- **LMTD rate equation** ($F=1$ for pure counterflow, condensers, boilers; keep $F\ge 0.75$): $$\dot Q=UA_s F\Delta T_{lm,\text{cf}},\qquad \Delta T_{lm}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$$ Parallel: $\Delta T_1=T_{h,i}-T_{c,i}$, $\Delta T_2=T_{h,o}-T_{c,o}$. Counterflow: $\Delta T_1=T_{h,i}-T_{c,o}$, $\Delta T_2=T_{h,o}-T_{c,i}$ (if $\Delta T_1=\Delta T_2$, $\Delta T_{lm}=\Delta T_1$). Chart parameters ($T$ shell, $t$ tube): $P=(t_2-t_1)/(T_1-t_1)$, $R=(T_1-T_2)/(t_2-t_1)$.

![[ht-boil-04-lmtd-profiles.webp|420]]
*Axial temperature profiles: parallel flow, counterflow (with temperature cross), condenser ($C_h\to\infty$), and boiler ($C_c\to\infty$).*

### Effectiveness-NTU ($\varepsilon$-NTU)

$$\dot Q_{\max}=C_{\min}(T_{h,i}-T_{c,i}),\quad \varepsilon=\frac{\dot Q}{\dot Q_{\max}},\quad \text{NTU}=\frac{UA_s}{C_{\min}},\quad c=\frac{C_{\min}}{C_{\max}}$$

- **Condenser/boiler ($c=0$, all layouts):** $\varepsilon=1-e^{-\text{NTU}}$, $\text{NTU}=-\ln(1-\varepsilon)$.
- **Parallel flow:** $\varepsilon=\dfrac{1-e^{-\text{NTU}(1+c)}}{1+c}$ ($c=1\implies\varepsilon\le 0.50$).
- **Counterflow:** $\varepsilon=\dfrac{1-e^{-\text{NTU}(1-c)}}{1-c,e^{-\text{NTU}(1-c)}}$; $c=1\implies\varepsilon=\dfrac{\text{NTU}}{1+\text{NTU}}$; $\text{NTU}=\dfrac{1}{c-1}\ln!\left(\dfrac{\varepsilon-1}{\varepsilon c-1}\right)$.
- **1-shell, $2n$-tube-pass:** $\varepsilon=2\left[1+c+\sqrt{1+c^2},\dfrac{1+e^{-\text{NTU}\sqrt{1+c^2}}}{1-e^{-\text{NTU}\sqrt{1+c^2}}}\right]^{-1}$ ($c=1\implies\varepsilon_{\max}=0.586$).
- **Outlets:** $\dot Q=\varepsilon\dot Q_{\max}$, $T_{h,o}=T_{h,i}-\dot Q/C_h$, $T_{c,o}=T_{c,i}+\dot Q/C_c$.

![[ht-boil-05-effectiveness-ntu.webp|420]]
*Effectiveness $\varepsilon$ vs. $\text{NTU}$ across configurations, showing diminishing returns past $\text{NTU}\approx 3$.*

## 3. Worked answers

**1. Pool boiling of water at $1,\text{atm}$ and $0.17,\text{MPa}$** Given: horizontal pan, $T_{\text{sat}}=100^\circ\text{C}$ ($p_1=0.101325,\text{MPa}$), $T_s=108^\circ\text{C}$, $p_2=0.17,\text{MPa}$.

- $\Delta T_e=108-100=8^\circ\text{C}$
- $h_1=5.56(8)^3=\boxed{2847,\text{W/m}^2\cdot{}^\circ\text{C}}$, $q''_1=(2846.7)(8)=\boxed{22.8,\text{kW/m}^2}$ (in $16\text{ to }240,\text{kW/m}^2$)
- $h_p=2846.7(0.17/0.101325)^{0.4}=\boxed{3501,\text{W/m}^2\cdot{}^\circ\text{C}}$, $q''_2=(3501.4)(8)=\boxed{28.0,\text{kW/m}^2}$ ($+23.0\%$)

**2. Steam condensation on a $10\times 10$ horizontal tube bank** Given: $100$ tubes ($N=10$ tiers), $D=0.0127,\text{m}$, $T_{\text{sat}}=100^\circ\text{C}$, $T_s=98^\circ\text{C}$, $h_{fg}=2255,\text{kJ/kg}$; at $T_f=99^\circ\text{C}$, $\rho_f=960,\text{kg/m}^3$, $\mu_f=2.82\times 10^{-4},\text{kg/(m}\cdot\text{s)}$, $k_f=0.68,\text{W/(m}\cdot{}^\circ\text{C)}$.

- $\bar h_1=0.729\left[\dfrac{(960)^2(9.81)(2.255\times 10^6)(0.68)^3}{(2.82\times 10^{-4})(0.0127)(2)}\right]^{1/4}=22{,}422,\text{W/m}^2\cdot{}^\circ\text{C}$
- $\bar h_{10}=22{,}422/10^{1/4}=\boxed{12{,}609,\text{W/m}^2\cdot{}^\circ\text{C}}$ [^1]
- $A_s/L=100\pi(0.0127,\text{m})=3.990,\text{m}^2/\text{m}$
- $\dot Q/L=(12{,}609)(3.990)(2)=\boxed{100.6,\text{kW/m}}$
- $\dot m/L=(100{,}610,\text{J/(s}\cdot\text{m)})/(2.255\times 10^6,\text{J/kg})=\boxed{160.6,\text{kg/(h}\cdot\text{m)}}$

**3. Overall $U_i$ and $U_o$ with fouling (per meter of tube)** Given: $D_i=0.015,\text{m}$, $D_o=0.019,\text{m}$, $k=15.1,\text{W/(m}\cdot{}^\circ\text{C)}$, $h_i=800$, $h_o=1200,\text{W/m}^2\cdot{}^\circ\text{C}$, $R''_{f,i}=0.0004$, $R''_{f,o}=0.0001,\text{m}^2\cdot{}^\circ\text{C/W}$, $L=1,\text{m}$.

- $A_i=\pi(0.015)=0.04712,\text{m}^2$, $A_o=\pi(0.019)=0.05969,\text{m}^2$
- $R_i=1/(800\times 0.04712)=0.02653$, $R_{f,i}=0.0004/0.04712=0.00849,^\circ\text{C/W}$
- $R_w=\ln(1.9/1.5)/[2\pi(15.1)]=0.00249,^\circ\text{C/W}$
- $R_{f,o}=0.0001/0.05969=0.00168$, $R_o=1/(1200\times 0.05969)=0.01396,^\circ\text{C/W}$
- $R_{\text{total}}=0.02653+0.00849+0.00249+0.00168+0.01396=\boxed{0.0531,^\circ\text{C/W}}$
- $U_i=1/[(0.05314)(0.04712)]=\boxed{399,\text{W/m}^2\cdot{}^\circ\text{C}}$, $U_o=1/[(0.05314)(0.05969)]=\boxed{315,\text{W/m}^2\cdot{}^\circ\text{C}}$

**4. Counterflow double-pipe geothermal water heater sizing (LMTD)** Given: cold water $1.2,\text{kg/s}$, $c_{pc}=4.18,\text{kJ/(kg}\cdot{}^\circ\text{C)}$, $20^\circ\text{C}\to 80^\circ\text{C}$; hot water $2.0,\text{kg/s}$, $c_{ph}=4.31,\text{kJ/(kg}\cdot{}^\circ\text{C)}$, $T_{h,i}=160^\circ\text{C}$; $D=0.015,\text{m}$, $U=640,\text{W/m}^2\cdot{}^\circ\text{C}$.

- $\dot Q=(1.2)(4.18)(80-20)=300.96,\text{kW}$
- $T_{h,o}=160-300.96/[(2.0)(4.31)]=125.09^\circ\text{C}$
- $\Delta T_1=160-80=80.00^\circ\text{C}$, $\Delta T_2=125.09-20=105.09^\circ\text{C}$
- $\Delta T_{lm}=(80.00-105.09)/\ln(80.00/105.09)=91.97^\circ\text{C}$
- $A_s=(300{,}960,\text{W})/[(640,\text{W/m}^2\cdot{}^\circ\text{C})(91.97^\circ\text{C})]=\boxed{5.11,\text{m}^2}$, $L=5.113/[\pi(0.015)]=\boxed{108.5,\text{m}}$

**5. Rating a 1-shell, 8-tube-pass oil cooler ($\varepsilon$-NTU)** Given: oil $0.3,\text{kg/s}$, $c_{ph}=2.13,\text{kJ/(kg}\cdot{}^\circ\text{C)}$, $T_{h,i}=150^\circ\text{C}$; water $0.2,\text{kg/s}$, $c_{pc}=4.18,\text{kJ/(kg}\cdot{}^\circ\text{C)}$, $T_{c,i}=20^\circ\text{C}$; $8$ passes, $D=0.014,\text{m}$, $L_{\text{pass}}=5,\text{m}$, $U=310,\text{W/m}^2\cdot{}^\circ\text{C}$.

- $C_h=(0.3)(2130)=639.0,\text{W/}^\circ\text{C}$, $C_c=(0.2)(4180)=836.0,\text{W/}^\circ\text{C}$
- $C_{\min}=639.0,\text{W/}^\circ\text{C}$, $c=639.0/836.0=0.7644$, $\dot Q_{\max}=(0.6390)(150-20)=83.07,\text{kW}$
- $A_s=8\pi(0.014)(5)=1.7593,\text{m}^2$, $\text{NTU}=(310)(1.7593)/639.0=0.8535$
- $\sqrt{1+c^2}=1.2587$, $E=e^{-(0.8535)(1.2587)}=0.3415$
- $\varepsilon=2/[1+0.7644+1.2587(1+0.3415)/(1-0.3415)]=0.4620$
- $\dot Q=(0.4620)(83.07,\text{kW})=\boxed{38.4,\text{kW}}$
- $T_{c,o}=20+38.38/0.8360=\boxed{65.9^\circ\text{C}}$, $T_{h,o}=150-38.38/0.6390=\boxed{89.9^\circ\text{C}}$

## 4. Traps

- **Swapping parallel and counterflow $\Delta T_1,\Delta T_2$ pairs:** Pairing $(T_{h,i}-T_{c,i})$ in counterflow lowers $\Delta T_{lm}$ and oversizes the unit; sketch both flow arrows first.
- **Using $\log_{10}$ instead of $\ln$ in LMTD:** Natural log is mandatory; $\log_{10}$ inflates $\Delta T_{lm}$ by $2.303$.
- **Missing the $1000$ factor in $\text{NTU}$:** Convert $C_{\min}$ from $\text{kW/}^\circ\text{C}$ to $\text{W/}^\circ\text{C}$ before forming $\text{NTU}=UA_s/C_{\min}$ with $U$ in $\text{W/m}^2\cdot{}^\circ\text{C}$.
- **Using $C_{\max}$ instead of $C_{\min}$:** Both $\dot Q_{\max}$ and $\text{NTU}$ always use $C_{\min}$.
- **Applying $F<1$ to condensers or boilers:** When one fluid changes phase isothermally, $F=1$ for every geometry.
- **Mixing area subscripts ($U_i A_o$):** Always match $\dot Q=U_i A_i\Delta T_{lm}=U_o A_o\Delta T_{lm}$.
- **Dividing by $0$ in balanced counterflow:** When $C_h=C_c$, $\Delta T_1=\Delta T_2$, so $\Delta T_{lm}=\Delta T_1$.
- **Using total tubes $n_{\text{total}}$ instead of vertical tiers $N$:** A $10\times 10$ bank ($100$ tubes) has $N=10$ vertical tiers.
- **Evaluating condensate properties at $T_{\text{sat}}$:** Evaluate $\rho_f,\mu_f,k_f$ at $T_f=(T_{\text{sat}}+T_s)/2$ and $h_{fg}$ at $T_{\text{sat}}$.
- **Assuming parallel flow can cross temperatures:** $T_{c,o}>T_{h,o}$ requires counterflow (or multipass with valid $F$).
- **Fins on the liquid or condensing side:** The lowest $h$ controls $U$; put fins on the gas (low-$h$) side.
- **Using AMTD when $\Delta T_1/\Delta T_2>1.5$:** $\Delta T_{am}$ always exceeds $\Delta T_{lm}$; default to LMTD unless AMTD is specified.

[^1]: Using Holman's $0.725$ constant instead of $0.729$ gives $\bar h_{10}=12{,}540,\text{W/m}^2\cdot{}^\circ\text{C}$, $\dot Q/L=100.1,\text{kW/m}$, and $\dot m/L=159.7,\text{kg/(h}\cdot\text{m)}$.
