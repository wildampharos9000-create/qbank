---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Vapor power cycles"
drill: thermo2-cogeneration-binary-vapor-stirling
board-subject: PIPE
tags:
  - thermodynamics-2
  - cogeneration
  - binary-vapor-cycle
  - stirling-cycle
  - ericsson-cycle
  - jet-propulsion
  - reviewer
---

# Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles - Reviewer

> [!abstract] What this lesson asks for
> - Extraction-condensing and back-pressure cogeneration: mass splits, $\dot{W}_{\text{net}}$, $\dot{Q}_p$, $\varepsilon_u$, PHR, and turbine/pump irreversibilities.
> - Binary vapor (mercury-steam) cycles: mass ratio $m$, Case A vs. Case B efficiency, and organic Rankine cycles (ORC).
> - Stirling and Ericsson cycles: Carnot efficiency, specific work, MEP, and imperfect regeneration ($\varepsilon_R<1$).
> - Ideal and actual turbojet cycles: $w_T=w_C$, thrust $F$, $\dot{W}_P$, $\eta_P$, $\eta_{\text{prop}}$, $\eta_{\text{th,jet}}$, TSFC, and afterburners.

Full treatment, derivations, and complete worked steps: [[Cogeneration, Binary Vapor, Stirling-Ericsson, and Jet Propulsion Cycles]].

## 1. Terms

- **Cogeneration (CHP):** Produces electrical power and process heat from one fuel input. Topping plants generate power first and send exhaust steam to heating; bottoming plants recover waste heat from a high-temperature process to make power.
- **Back-pressure vs. extraction-condensing:** Back-pressure exhausts all steam to the heater ($\varepsilon_u=100\%$ adiabatic, fixed power-to-heat ratio). Extraction-condensing adds a condenser and throttling bypass valve so $\dot{W}_{\text{net}}$ and $\dot{Q}_p$ vary independently.
- **Utilization factor ($\varepsilon_u$) and PHR:** First-Law metric $(\dot{W}_{\text{net}}+\dot{Q}p)/\dot{Q}{\text{in}}$ weighting work and heat equally. $\text{PHR}=\dot{W}_{\text{net}}/\dot{Q}_p$; $\text{HPR}=1/\text{PHR}$.
- **Binary vapor cycle:** Two coupled Rankine cycles. Mercury boils at high temperature and moderate pressure; its condenser boils water.
- **Organic Rankine cycle (ORC):** Low-temperature binary cycle using organic fluids (isobutane, isopentane, R-245fa) with positive-slope saturated vapor lines that stay dry during expansion.
- **Stirling and Ericsson cycles:** Externally heated, reversible gas cycles with two isotherms ($T_H,T_L$) and internal regeneration at constant volume (Stirling) or constant pressure (Ericsson). Ideal regeneration ($\varepsilon_R=1$) reaches Carnot efficiency; helium and hydrogen beat air via high $R$ and small $c_p/R$.
- **Turbojet variants:** A turbojet sets $\dot{W}_T=\dot{W}_C$. **Afterburner:** reheats turbine exhaust for thrust at higher fuel burn. **Turbofan:** high bypass ratio, best transonic efficiency. **Turboprop:** gearbox propeller, best below $M_1\approx 0.6$. **Ramjet:** no compressor or turbine, zero static thrust.
- **$\eta_{\text{prop}}$ vs. $\eta_P$:** Froude $\eta_{\text{prop}}$ tracks aerodynamic conversion of jet kinetic energy to thrust power; overall $\eta_P=\dot{W}_P/\dot{Q}_{\text{in}}=\eta_{\text{th,jet}}\eta_{\text{prop}}$.

![[cogo-01-extraction-cogeneration.webp|420]]
*Extraction-condensing cogeneration plant and T-s diagram. Based on Cengel & Boles 8e, Sec. 10-7.*

> [!tip] Quick fact Water has $T_{\text{crit}}=373.95^\circ\text{C}$, needing extreme boiler pressures. Mercury boils at $515^\circ\text{C}$ under $1.0\text{ MPa}$, but its vapor pressure at $40^\circ\text{C}$ is below $0.001\text{ kPa}$.

## 2. Formulas

Units: $P$ in kPa, $T$ in K, $h,q,w$ in kJ/kg, $v$ in $\text{m}^3/\text{kg}$, $\dot{m}$ in kg/s, $\dot{W},\dot{Q}$ in kW. Air: $c_p=1.005\text{ kJ/(kg}\cdot\text{K)}$, $c_v=0.718\text{ kJ/(kg}\cdot\text{K)}$, $R=0.287\text{ kJ/(kg}\cdot\text{K)}$, $k=1.4$.

### Cogeneration

$$\varepsilon_u=\frac{\dot{W}_{\text{net}}+\dot{Q}p}{\dot{Q}{\text{in}}}=1-\frac{\dot{Q}_{\text{out}}}{\dot{Q}_{\text{in}}}\text{ (adiabatic)}, \qquad \text{PHR}=\frac{\dot{W}_{\text{net}}}{\dot{Q}_p}$$

- Splits: $\dot{m}_1=\dot{m}_2+\dot{m}_4$, $\dot{m}_4=\dot{m}_5+\dot{m}_6$, $\dot{m}_7=\dot{m}_3+\dot{m}_5$, with throttling $h_3=h_1$.
- Balances: $\dot{W}_T=\dot{m}_4(h_4-h_5)+\dot{m}_6(h_5-h_6)$, $\dot{Q}_p=\dot{m}_3h_3+\dot{m}_5h_5-\dot{m}_7h_7$, $h_{10}=(\dot{m}_7h_7+\dot{m}_9h_9)/\dot{m}_1$, $\dot{W}_P=\dot{m}_6v_8(P_p-P_{\text{cond}})+\dot{m}_1v_{10}(P_1-P_p)$.

### Binary vapor cycles

![[cogo-02-binary-vapor-cycle.webp|420]]
*Mercury-steam binary vapor T-s diagram scaled per kg steam. Adapted from Agulan L8.0, slides 43-44.*

Let $m=\dot{m}_{\text{top}}/\dot{m}_{\text{bot}}$ ($\text{kg}_{\text{top}}/\text{kg}_{\text{bot}}$).

- **Case A (furnace economizer/superheater; topping supplies $h_{fg}$ only):** $$m=\frac{h_{fg,\text{bot}}}{h_b-h_c}, \qquad q_{\text{in}}=m(h_a-h_d)+(h_{f,\text{bot}}-h_4)+(h_1-h_{g,\text{bot}})$$
- **Case B (topping supplies all bottoming heat):** $m=(h_1-h_4)/(h_b-h_c)$, $\eta_{\text{bin}}=\eta_1+\eta_2-\eta_1\eta_2$.
- **Both cases:** $w_{\text{net}}=m(h_a-h_b)+(h_1-h_2)-mw_{P,\text{top}}-w_{P,\text{bot}}$, $\eta_{\text{bin}}=w_{\text{net}}/q_{\text{in}}$.

### Stirling and Ericsson cycles

![[cogo-03-stirling-ericsson-pv-ts.webp|420]]
*Ideal Stirling (top) and Ericsson (bottom) P-v and T-s diagrams for air ($T_L=300\text{ K}$, $T_H=1000\text{ K}$, ratio 5). Cengel & Boles 8e, Sec. 9-7.*

$$w_{\text{net}}=R(T_H-T_L)\ln r, \qquad \eta_{\text{ideal}}=1-\frac{T_L}{T_H}, \qquad \eta_\varepsilon=\frac{R(T_H-T_L)\ln r}{RT_H\ln r+(1-\varepsilon_R)c(T_H-T_L)}$$

Use $(r,c)=(r_v,c_v)$ for Stirling ($r_v=v_1/v_2$, $\text{MEP}=w_{\text{net}}/(v_1-v_2)$, $P_2/P_1=r_v$, $P_3/P_2=P_4/P_1=T_H/T_L$) and $(r,c)=(r_p,c_p)$ for Ericsson ($r_p=P_H/P_L$).

### Jet propulsion cycles (cold-air-standard)

![[cogo-04-turbojet-cycle.webp|420]]
*Turbojet station layout (1 to 6) and ideal T-s diagram ($\Delta T_T=\Delta T_C$). Cengel & Boles 8e, Sec. 9-11.*

- **Diffuser:** $T_{2a}=T_1+V_1^2/(2000c_p)$, $P_{2a}=P_1[1+\eta_D(T_{2a}-T_1)/T_1]^{k/(k-1)}$.
- **Compressor:** $P_3=r_pP_2$, $T_{3s}=T_2r_p^{(k-1)/k}$, $T_{3a}=T_2+(T_{3s}-T_2)/\eta_C$.
- **Turbine ($w_T=w_C$):** $T_{5a}=T_4-(T_{3a}-T_2)$, $T_{5s}=T_4-(T_4-T_{5a})/\eta_T$, $P_5=P_4(T_{5s}/T_4)^{k/(k-1)}$.
- **Nozzle ($P_6=P_1$):** $T_{6s}=T_{5a}(P_1/P_5)^{(k-1)/k}$, $V_6=\sqrt{2000\eta_Nc_p(T_{5a}-T_{6s})}$ (m/s).

$$F=\dot{m}_a(V_6-V_1)\text{ (N)}, \quad \dot{W}P=FV_1\text{ (W)}, \quad \eta_P=\frac{\dot{W}P}{\dot{Q}{\text{in}}}=\eta{\text{th,jet}}\eta_{\text{prop}}$$

- $\eta_{\text{prop}}=2V_1/(V_6+V_1)$, $\eta_{\text{th,jet}}=(V_6^2-V_1^2)/(2000q_{\text{in}})$, $\text{TSFC}=\dot{m}_f/F$ (kg/(N$\cdot$s)).

![[cogo-05-jet-propulsion-variants.webp|420]]
*Froude propulsive efficiency vs. Mach number across engine architectures. Cengel & Boles 8e, Sec. 9-11.*

## 3. Worked answers

**1. Extraction-condensing cogeneration** ($7\text{ MPa},500^\circ\text{C}$, $15\text{ kg/s}$; $10\%$ throttled, $70\%$ extracted at $500\text{ kPa}$, $20\%$ to $5\text{ kPa}$; IAPWS-IF97):

- $\dot{m}_3=1.5$, $\dot{m}_5=10.5$, $\dot{m}_6=3.0$, $\dot{m}_4=13.5$, $\dot{m}_7=12.0\text{ kg/s}$
- $h_1=h_3=h_4=3411.25\text{ kJ/kg}$, $s_1=6.7997\text{ kJ/(kg}\cdot\text{K)}$
- $500\text{ kPa}$: $x_5=0.9958$, $h_5=2739.19$, $h_7=640.19\text{ kJ/kg}$; $5\text{ kPa}$: $x_6=0.7986$, $h_6=2072.88$, $h_8=137.77\text{ kJ/kg}$
- $w_{P,\text{I}}=0.497$, $h_9=138.27$, $h_{10}=539.81$, $w_{P,\text{II}}=6.942$, $h_{11}=546.75\text{ kJ/kg}$
- $\dot{W}_T=11071.8\text{ kW}$, $\dot{W}_P=105.6\text{ kW}$, $\dot{W}_{\text{net}}=10966.2\text{ kW}=10.97\text{ MW}$
- $\dot{Q}_p=1.5(3411.25)+10.5(2739.19)-12.0(640.19)=26196.0\text{ kW}=26.20\text{ MW}$
- $\dot{Q}_{\text{in}}=15.0(3411.25-546.75)=42967.5\text{ kW}=42.97\text{ MW}$
- $\varepsilon_u=(10966.2+26196.0)/42967.5=86.49\%$, $\text{PHR}=10966.2/26196.0=0.419$
- $\boxed{\dot{W}_{\text{net}}=10.97\text{ MW},\ \dot{Q}_p=26.20\text{ MW},\ \varepsilon_u=86.5\%,\ \text{PHR}=0.419}$

**2. Mercury-steam binary vapor, Case A** (Hg: $1.0\text{ MPa}$ sat. to $0.02\text{ MPa}$, $\eta_T=85\%$; steam: $4.0\text{ MPa},450^\circ\text{C}$ to $10\text{ kPa}$, $\eta_T=85\%$):

- Hg: $x_{bs}=0.8016$, $h_{bs}=274.59$, $h_b=287.86$, $h_c=38.35$, $h_d=38.43\text{ kJ/kg}$
- Steam: $h_{fg}=1713.47$, $h_2=2367.75$, $h_4=195.84\text{ kJ/kg}$
- $m=1713.47/(287.86-38.35)=6.867\text{ kg Hg/kg steam}$
- $q_{\text{in}}=6.867(363.0-38.43)+(1087.43-195.84)+(3330.99-2800.90)=3650.7\text{ kJ/kg}$
- $w_{\text{net}}=6.867(363.0-287.86)+(3330.99-2367.75)-[6.867(0.0755)+4.03]=1474.7\text{ kJ/kg}$
- $\eta_{\text{bin}}=1474.7/3650.7=40.40\%$ (vs. $30.60\%$ standalone)
- $\boxed{m=6.87\text{ kg Hg/kg steam},\ w_{\text{net}}=1474.7\text{ kJ/kg},\ \eta_{\text{bin}}=40.4\%}$

**3. Stirling cycle, air** ($T_L=300\text{ K}$, $T_H=1000\text{ K}$, $r_v=5$, $P_1=100\text{ kPa}$):

- $v_1=0.8610$, $v_2=0.1722\text{ m}^3/\text{kg}$; $P_2=500.0$, $P_3=1666.7$, $P_4=333.3\text{ kPa}$
- $w_{\text{net}}=0.287(700)\ln 5=323.34\text{ kJ/kg}$, $\text{MEP}=323.34/0.6888=469.4\text{ kPa}$
- $q_{\text{in,ideal}}=0.287(1000)\ln 5=461.91\text{ kJ/kg}$, $q_{\text{regen}}=0.718(700)=502.60\text{ kJ/kg}$
- $\eta_{1}=70.00\%$, $\eta_{0.80}=323.34/562.43=57.49\%$, $\eta_0=323.34/964.51=33.52\%$
- $\boxed{w_{\text{net}}=323.3\text{ kJ/kg},\ \text{MEP}=469.4\text{ kPa},\ \eta=70.0\%\ (1),\ 57.5\%\ (0.80),\ 33.5\%\ (0)}$

**4. Ideal turbojet** ($V_1=260\text{ m/s}$, $P_1=32\text{ kPa}$, $T_1=233\text{ K}$, $r_p=10$, $T_4=1380\text{ K}$, $50\text{ kg/s}$):

- $T_2=233+260^2/2010=266.63\text{ K}$, $P_2=51.30\text{ kPa}$, $P_3=512.98\text{ kPa}$, $T_3=514.79\text{ K}$
- $q_{\text{in}}=1.005(1380-514.79)=869.54\text{ kJ/kg}$, $T_5=1380-(514.79-266.63)=1131.85\text{ K}$, $P_5=256.32\text{ kPa}$
- $T_6=624.61\text{ K}$, $V_6=\sqrt{2010(1131.85-624.61)}=1009.73\text{ m/s}$
- $F=50(1009.73-260)=37.49\text{ kN}$, $\dot{W}_P=9.75\text{ MW}$, $\eta_P=22.42\%$, $\eta_{\text{prop}}=40.95\%$, $\eta_{\text{th,jet}}=54.74\%$
- $\boxed{V_6=1009.7\text{ m/s},\ F=37.49\text{ kN},\ \dot{W}_P=9.75\text{ MW},\ \eta_P=22.4\%}$

**5. Actual turbojet + afterburner** (same inputs; $\eta_D=0.90$, $\eta_C=0.85$, $\eta_T=0.88$, $\eta_N=0.92$, $\text{LHV}=43000\text{ kJ/kg}$, $T_{5\text{ab}}=1700\text{ K}$):

- $T_{2a}=266.63\text{ K}$, $P_{2a}=49.07\text{ kPa}$, $P_{3a}=490.68\text{ kPa}$, $T_{3a}=558.58\text{ K}$, $q_{\text{in,dry}}=825.5\text{ kJ/kg}$
- $T_{5a}=1088.05\text{ K}$, $T_{5s}=1048.24\text{ K}$, $P_{5a}=187.43\text{ kPa}$
- Dry: $V_6=893.21\text{ m/s}$, $F=31.66\text{ kN}$, $\text{TSFC}=30.32\text{ mg/(N}\cdot\text{s)}$, $\eta_P=19.94\%$
- Wet: $q_{\text{in}}=1440.5\text{ kJ/kg}$, $V_6=1116.48\text{ m/s}$, $F=42.82\text{ kN}$ ($+35.3\%$), $\text{TSFC}=39.11\text{ mg/(N}\cdot\text{s)}$, $\eta_P=15.46\%$
- $\boxed{\text{Dry: }31.66\text{ kN},\ 30.3\text{ mg/(N}\cdot\text{s)};\ \text{Wet: }42.82\text{ kN},\ 39.1\text{ mg/(N}\cdot\text{s)}}$

## 4. Traps

- **Treating $\varepsilon_u$ as thermal efficiency.** Adiabatic back-pressure plants give $\varepsilon_u=100\%$ even when $\eta_{\text{th}}$ is $17\%$ to $20\%$; turbine friction turns lost shaft work into exhaust enthalpy.
- **Omitting bypass steam from $\dot{Q}_p$.** Throttled boiler steam enters the heater at $h_3=h_1$ and belongs in both $\dot{Q}_p$ and $\dot{m}_7$.
- **Using $\eta_1+\eta_2-\eta_1\eta_2$ for Case A binary plants.** That identity holds only for Case B; compute $w_{\text{net}}/q_{\text{in}}$ when furnace heat enters the economizer or superheater.
- **Inverting the binary mass ratio.** Because mercury has a small $h_{fg}$, $m=\dot{m}_{\text{Hg}}/\dot{m}_{\text{steam}}$ is typically $6$ to $11$, never below $1$.
- **Swapping $c_v$ and $c_p$ in regeneration.** Stirling uses $c_v$; Ericsson uses $c_p$.
- **Using Celsius in $1-T_L/T_H$.** Always convert to kelvin ($+273.15$).
- **Missing the factor of 1000 in turbojets.** Use $V_1^2/(2000c_p)$ and $\sqrt{2000\eta_Nc_p\Delta T}$ for $c_p$ in kJ/(kg$\cdot$K).
- **Setting $P_5=P_1$ in a turbojet.** The turbine expands only to satisfy $w_T=w_C$; remaining pressure drives the nozzle.
- **Using $T_{5a}$ in the isentropic turbine ratio.** Back-calculate $T_{5s}$ first to find $P_{5a}$.
- **Confusing $\eta_P$ with $\eta_{\text{prop}}$.** Overall $\eta_P$ is typically $15\%$ to $30\%$; Froude $\eta_{\text{prop}}$ is $40\%$ to $80\%$.
- **Lowering $T_{2a}$ for diffuser loss.** Adiabatic diffusers keep $T_{2a}=T_{2s}$; loss lowers $P_{2a}$ via $T_{2s,\text{eff}}$.
- **Expecting afterburners to save fuel.** Reheating at low pressure $P_5$ boosts thrust $35\%$ to $50\%$, but raises TSFC and drops $\eta_P$.
