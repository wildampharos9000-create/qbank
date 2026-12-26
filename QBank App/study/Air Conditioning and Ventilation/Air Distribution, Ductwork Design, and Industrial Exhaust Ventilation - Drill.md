---
type: drill-set
generated: drill_to_md
drill: acv-air-distribution-ductwork-design
area: Power and Industrial Plant Engineering (PIPE)
subject: Air Conditioning and Ventilation
semester: 4th Year - 1st Semester
topic: "Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation"
companion: "[[Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation - Reviewer]]"
tags:
  - drill
---
# Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation - Reviewer]].

## Formulas from memory

> [!question]- AD1F1. Velocity pressure $p_V$ for general air density $\rho$ and standard air ($\rho = 1.2\text{ kg/m}^3$) in Pa, $\text{mm H}_2\text{O}$, and in. wg
> $$p_V = \frac{1}{2}\rho C^2 = 0.6 C^2\text{ Pa} = \left(\frac{C}{4.04}\right)^2\text{ mm H}_2\text{O} = \left(\frac{V_{\text{fpm}} }{4005}\right)^2\text{ in. wg}$$ with $C$ in m/s and $V_{\text{fpm}}$ in fpm.

> [!question]- AD1F2. Fan Total Pressure (FTP), Fan Static Pressure (FSP), and steady duct energy balance with a fan
> $$\text{FTP} = p_{T,\text{out}} - p_{T,\text{in}}, \qquad \text{FSP} = \text{FTP} - p_{V,\text{out}}$$ and along the duct: $$p_{S1} + p_{V1} + \text{FTP} = p_{S2} + p_{V2} + \Delta p_L$$

> [!question]- AD1F3. Straight circular duct friction drop (Darcy-Weisbach vs. Fanning) and equivalent length $L_{\text{eq}}$ of a fitting
> $$\Delta p_f = f\left(\frac{L}{D}\right)\frac{\rho C^2}{2} = 4 f_F\left(\frac{L}{D}\right)p_V, \qquad L_{\text{eq}} = \frac{K D}{f}$$ where Darcy $f = 4 f_F$ (Fanning) and $K$ is the fitting loss coefficient.

> [!question]- AD1F4. Fritzsche's empirical friction rate for standard air in commercial galvanized iron (GI) circular ducts
> $$\frac{\Delta p_f}{L} = 0.022243\,\frac{\dot{Q}_v^{1.852}}{D^{4.973}}\text{ Pa/m} = 0.002268\,\frac{\dot{Q}_v^{1.852}}{D^{4.973}}\text{ mm H}_2\text{O/m}$$ with $\dot{Q}_v$ in $\text{m}^3/\text{s}$ and $D$ in m.

> [!question]- AD1F5. Huebscher's rectangular equivalent diameter $D_e$ versus hydraulic diameter $D_h$
> $$D_e = 1.30\,\frac{(ab)^{0.625}}{(a+b)^{0.25}}, \qquad D_h = \frac{4A}{P} = \frac{2ab}{a+b}$$ where $D_e$ matches equal $\dot{Q}_v$ and $\Delta p_f/L$, while $D_h$ matches equal velocity $C$ only.

> [!question]- AD1F6. Static regain ($\text{SR}$) and total pressure loss ($\Delta p_L$) in an enlargement using regain factor $R$
> $$\text{SR} = p_{S2} - p_{S1} = R(p_{V1} - p_{V2}), \qquad \Delta p_L = (1 - R)(p_{V1} - p_{V2})$$

> [!question]- AD1F7. Borda-Carnot total pressure loss and exact static regain across a sudden enlargement
> $$\Delta p_L = \frac{1}{2}\rho (C_1 - C_2)^2 = \left(1 - \frac{A_1}{A_2}\right)^2 p_{V1}, \qquad \text{SR}_{\text{sudden}} = \rho C_1^2\left(\frac{A_1}{A_2}\right)\left(1 - \frac{A_1}{A_2}\right)$$

> [!question]- AD1F8. Grille centerline velocity decay $C_x$, throw $L$ (to $0.25\text{ m/s}$), and circular-jet entrainment ratio $R$
> $$C_x = \frac{K'\dot{Q}_v}{x\sqrt{A_c R_{fa} C_d}}, \qquad L = \frac{K'\dot{Q}_v}{0.25\sqrt{A_c R_{fa} C_d}}, \qquad R = \frac{\dot{Q}_x}{\dot{Q}_v} = \frac{2 C_0}{C_x}$$

> [!question]- AD1F9. Duct system resistance curve and equivalent resistance constant $K_{\text{eq}}$ for ducts in series and in parallel
> $$\Delta p_{\text{sys}} = K \dot{Q}_v^2, \qquad K_{\text{ser}} = K_1 + K_2, \qquad \frac{1}{\sqrt{K_{\text{par}} }} = \frac{1}{\sqrt{K_1}} + \frac{1}{\sqrt{K_2}}$$

> [!question]- AD1F10. ACGIH general dilution ventilation airflow for an evaporating liquid solvent at $25{}^\circ\text{C}$ and $1\text{ atm}$
> $$\dot{Q}_{\text{air}}\;(\text{m}^3/\text{h}) = \frac{24.45 \times 10^6 \cdot K_{\text{mix}} \cdot \text{SG} \cdot \dot{V}_{\text{liq}}\;(\text{L/h})}{\text{MW} \cdot \text{TLV}\;(\text{ppm})}$$

> [!question]- AD1F11. PSME Code machinery-room emergency refrigerant exhaust airflow $Q$ and free aperture area $F$
> $$Q = 100\,G_{\text{lb}}^{0.5}\text{ cfm}, \qquad F = \sqrt{G_{\text{lb}} }\text{ ft}^2 = 0.138\sqrt{G_{\text{kg}} }\text{ m}^2$$ where $G$ is the refrigerant charge mass.

> [!question]- AD1F12. DallaValle hood capture airflow (unflanged and flanged), hood static pressure $SP_h$, coefficient of entry $C_e$, and exhaust branch rebalance
> Unflanged: $\dot{Q} = V_x(10 x^2 + A)$; Flanged: $\dot{Q} = 0.75 V_x(10 x^2 + A)$. $$SP_h = VP_d(1 + F_h), \qquad C_e = \sqrt{\frac{VP_d}{SP_h}} = \frac{1}{\sqrt{1 + F_h}}, \qquad \dot{Q}_{\text{new}} = \dot{Q}_{\text{old}}\sqrt{\frac{SP_{\text{gov}} }{SP_{\text{calc}} }}$$


## Problems with fresh numbers

### AD1P1

Consider two straight circular galvanized-iron air ducts carrying air of density $\rho = 1.2040\text{ kg/m}^3$. Duct A has diameter $D_1 = 300\text{ mm}$, length $L_1 = 15\text{ m}$, Darcy friction factor $f_1 = 0.018$, and mean air velocity $C_1 = 9\text{ m/s}$. Duct B has diameter $D_2 = 450\text{ mm}$, length $L_2 = 25\text{ m}$, Darcy friction factor $f_2 = 0.018$, and an available pressure difference of $\Delta p_2 = 275\text{ Pa}$.

> [!question]- Part 1. Find the frictional pressure drop $\Delta p_1$ in Duct A (in Pa).
> **Hint**
>
> Use Darcy-Weisbach: $\Delta p_f = f (L/D)(\rho C^2 / 2)$ with $D$ in meters.
>
> **Work**
>
> $\Delta p_1 = (0.018)\left(\frac{ 15 }{ 0.300 }\right)\left(\frac{(1.2040)(9)^2}{2}\right) = 43.89\text{ Pa}$
>
> **Answer:** $dp1 = 43.89$ Pa

> [!question]- Part 2. Find the mean air velocity $C_2$ in Duct B (in m/s).
> **Hint**
>
> Invert Darcy-Weisbach: $C = \sqrt{2 D \Delta p_f / (f L \rho)}$.
>
> **Work**
>
> $C_2 = \sqrt{\frac{2(0.450)(275)}{(0.018)(25)(1.2040)}} = 21.37\text{ m/s}$
>
> **Answer:** $C2 = 21.37$ m/s

### AD1P2

(a) A circular duct of diameter $D = 500\text{ mm}$ is replaced by a rectangular duct of aspect ratio $AR = a/b = 2.5$ carrying the same airflow at the same friction rate. (b) Separately, an existing rectangular duct measures $2.00\text{ m} \times 0.30\text{ m}$.

> [!question]- Part 1. For part (a), find the shorter side $b$ and longer side $a$ of the replacement rectangular duct (in mm) using Huebscher's equation.
> **Hint**
>
> Substitute $a = AR\cdot b$ into $D_e = 1.30 (ab)^{0.625}/(a+b)^{0.25}$ to solve for $b$, then $a = AR\cdot b$.
>
> **Work**
>
> $D_e = 1.30 \frac{(2.5)^{0.625}}{(2.5 + 1)^{0.25}}\,b = 1.6852\,b \implies b = \frac{ 500 }{ 1.6852 } = 296.7\text{ mm}$, $a = (2.5)(296.7) = 741.8\text{ mm}$
>
> **Answer:** $b = 296.7$ mm; $a = 741.8$ mm

> [!question]- Part 2. For part (b), compute both the Huebscher equivalent diameter $D_e$ and hydraulic diameter $D_h$ (in m).
> **Hint**
>
> $D_e = 1.30(ab)^{0.625}/(a+b)^{0.25}$ and $D_h = 2ab/(a+b)$.
>
> **Work**
>
> $D_e = 1.30\frac{((2.00)(0.30))^{0.625}}{(2.00 + 0.30)^{0.25}} = 0.767\text{ m}$, $D_h = \frac{2(2.00)(0.30)}{ 2.00 + 0.30 } = 0.522\text{ m}$
>
> **Answer:** $De = 0.7671$ m; $Dh = 0.5217$ m

### AD1P3

(a) Standard air ($\rho = 1.2\text{ kg/m}^3$) decelerates from $C_1 = 20\text{ m/s}$ to $C_2 = 7\text{ m/s}$ inside an enlargement. Compare a gradual enlargement with $\Delta p_L = 0.45(p_{V1} - p_{V2})$ against an abrupt (Borda-Carnot) enlargement. (b) In a separate sudden enlargement from $D_1 = 0.25\text{ m}$ to $D_2 = 0.40\text{ m}$ carrying air at $\rho = 1.2041\text{ kg/m}^3$, static pressure rises by $p_{S2} - p_{S1} = 65\text{ Pa}$.

> [!question]- Part 1. For part (a), find the gradual-enlargement static regain $\text{SR}_{\text{grad}}$ and the abrupt-enlargement static regain $\text{SR}_{\text{abr}}$ (in Pa).
> **Hint**
>
> Compute $p_{V1} = 0.6 C_1^2$, $p_{V2} = 0.6 C_2^2$. Subtract $\Delta p_{L,\text{grad}} = K_{\text{grad}}(p_{V1}-p_{V2})$ and $\Delta p_{L,\text{abr}} = 0.5\rho(C_1 - C_2)^2$ from $(p_{V1} - p_{V2})$.
>
> **Work**
>
> $p_{V1} = 240.0\text{ Pa}$, $p_{V2} = 29.4\text{ Pa}$. $\text{SR}_{\text{grad}} = (240.0 - 29.4) - 94.77 = 115.83\text{ Pa}$; $\text{SR}_{\text{abr}} = (240.0 - 29.4) - 101.40 = 109.20\text{ Pa}$
>
> **Answer:** $SR_grad = 115.83$ Pa; $SR_abr = 109.20$ Pa

> [!question]- Part 2. For part (b), find the volumetric airflow rate $\dot{Q}_v$ (in $\text{m}^3/\text{s}$).
> **Hint**
>
> Use momentum static regain $p_{S2} - p_{S1} = \rho C_1^2 (A_1/A_2)(1 - A_1/A_2)$, solve for $C_1$, then $\dot{Q}_v = A_1 C_1$.
>
> **Work**
>
> $A_1/A_2 = (0.25/0.40)^2 = 0.3906$, $C_1 = \sqrt{\frac{ 65 }{1.2041(0.3906)(1-0.3906)}} = 15.06\text{ m/s}$, $\dot{Q}_v = \frac{\pi(0.25)^2}{4}(15.06) = 0.739\text{ m}^3/\text{s}$
>
> **Answer:** $Qv = 0.7392$ m^3/s

### AD1P4

A branch take-off leaves a constant-section $0.40\text{ m} \times 0.60\text{ m}$ main duct carrying $20{}^\circ\text{C}$ air ($\rho = 1.2041\text{ kg/m}^3$). Upstream flow is $\dot{Q}_u = 2.20\text{ m}^3/\text{s}$ at static pressure $p_{Su} = 340\text{ Pa}$ gauge, and the branch draws $\dot{Q}_b = 0.99\text{ m}^3/\text{s}$. Use the Stoecker-Jones straight-through loss correlation $\Delta p_{\text{loss}} = 0.4(1 - V_d/V_u)^2 p_{Vd}$.

> [!question]- Part 1. Find the downstream main-duct velocity $V_d$ (in m/s) and straight-through dynamic loss $\Delta p_{\text{loss}}$ (in Pa).
> **Hint**
>
> $\dot{Q}_d = \dot{Q}_u - \dot{Q}_b$, $V = \dot{Q}/A$, and $p_{Vd} = 0.5\rho V_d^2$.
>
> **Work**
>
> $A = 0.240\text{ m}^2$, $V_u = 9.17\text{ m/s}$, $V_d = \frac{ 1.21 }{ 0.240 } = 5.04\text{ m/s}$, $p_{Vd} = 15.30\text{ Pa}$, $\Delta p_{\text{loss}} = 0.4(1 - 5.04/9.17)^2(15.30) = 1.24\text{ Pa}$
>
> **Answer:** $Vd = 5.042$ m/s; $dp_loss = 1.240$ Pa

> [!question]- Part 2. Find the downstream main-duct static pressure $p_{Sd}$ (in Pa gauge).
> **Hint**
>
> Apply Bernoulli with loss: $p_{Sd} = p_{Su} + (p_{Vu} - p_{Vd}) - \Delta p_{\text{loss}}$.
>
> **Work**
>
> $p_{Sd} = 340 + (50.59 - 15.30) - 1.24 = 374.05\text{ Pa}$
>
> **Answer:** $pSd = 374.05$ Pa

### AD1P5

A centrifugal fan with a $0.90\text{ m} \times 0.75\text{ m}$ outlet moves $\dot{Q}_v = 9.5\text{ m}^3/\text{s}$ of standard air ($p_V = (C/4.04)^2\text{ mm H}_2\text{O}$). The circular inlet duct has $D_1 = 0.85\text{ m}$, $L_1 = 21\text{ m}$, Fanning factor $f_{F1} = 0.0045$, entry loss $0.5\,p_{V1}$, and filter/coil drop $\Delta p_{\text{app}} = 12\text{ mm H}_2\text{O}$. A discharge diffuser with loss $\frac{1}{3}(p_{V3} - p_{V4})$ feeds a circular outlet duct ($D_4 = 1.00\text{ m}$, $L_4 = 75\text{ m}$, Fanning factor $f_{F4} = 0.0040$) discharging freely to atmosphere.

> [!question]- Part 1. Find the Fan Total Pressure (FTP) and Fan Static Pressure (FSP) in $\text{mm H}_2\text{O}$.
> **Hint**
>
> Use Fanning friction $\Delta p_f = 4 f_F (L/D) p_V$, add all losses plus exit $p_{V4}$ for FTP, then $\text{FSP} = \text{FTP} - p_{V3}$.
>
> **Work**
>
> $p_{V1} = 17.17$, $p_{V3} = 12.14$, $p_{V4} = 8.96\text{ mm H}_2\text{O}$. $\sum\Delta p_L = 8.59 + 7.64 + 12 + 1.06 + 10.76 = 40.04\text{ mm H}_2\text{O}$. $\text{FTP} = 40.04 + 8.96 = 49.00\text{ mm H}_2\text{O}$, $\text{FSP} = 49.00 - 12.14 = 36.87\text{ mm H}_2\text{O}$
>
> **Answer:** $FTP = 49.00$ mm H2O; $FSP = 36.87$ mm H2O

> [!question]- Part 2. Find the static pressure at the fan inlet $p_{S2}$ (include the negative sign for vacuum) and at the fan outlet $p_{S3}$ in $\text{mm H}_2\text{O}$.
> **Hint**
>
> $p_{T2} = -(\Delta p_{\text{entry}} + \Delta p_{f1} + \Delta p_{\text{app}})$, $p_{S2} = p_{T2} - p_{V1}$; $p_{T3} = p_{T2} + \text{FTP}$, $p_{S3} = p_{T3} - p_{V3}$.
>
> **Work**
>
> $p_{T2} = -28.22\text{ mm H}_2\text{O}$, $p_{S2} = -28.22 - 17.17 = -45.40\text{ mm H}_2\text{O}$; $p_{S3} = 20.78 - 12.14 = 8.64\text{ mm H}_2\text{O}$
>
> **Answer:** $pS2 = -45.40$ mm H2O; $pS3 = 8.642$ mm H2O

### AD1P6

A high-sidewall supply grille has a core size of $0.40\text{ m} \times 0.60\text{ m}$, free-area ratio $R_{fa} = 0.80$, discharge coefficient $C_d = 0.80$, and throw constant $K' = 4.7$. It must achieve a throw of $L = 13\text{ m}$ at standard terminal velocity $C_x = 0.25\text{ m/s}$.

> [!question]- Part 1. Find the required grille core velocity $C_c$ (in m/s) and volumetric airflow $\dot{Q}_v$ (in $\text{m}^3/\text{s}$).
> **Hint**
>
> Find $A_0 = A_c R_{fa} C_d$, solve $C_x/C_0 = K'\sqrt{A_0}/L$ for $C_0$, then $C_c = C_0 R_{fa} C_d$ and $\dot{Q}_v = C_c A_c$.
>
> **Work**
>
> $A_c = 0.240\text{ m}^2$, $A_0 = 0.1536\text{ m}^2$, $C_0 = \frac{0.25(13)}{ 4.7\sqrt{ 0.1536 }} = 1.764\text{ m/s}$, $C_c = 1.764(0.80)(0.80) = 1.129\text{ m/s}$, $\dot{Q}_v = 1.129(0.240) = 0.2710\text{ m}^3/\text{s}$
>
> **Answer:** $Cc = 1.129$ m/s; $Qv = 0.2710$ m^3/s

> [!question]- Part 2. Find the circular-jet entrainment ratio $R$ at the end of the throw.
> **Hint**
>
> For a circular jet, $R = 2 C_0 / C_x$.
>
> **Work**
>
> $R = \frac{2(1.764)}{0.25} = 14.1$
>
> **Answer:** $R = 14.11$

### AD1P7

A duct system has a total pressure loss of $620\text{ Pa}$ at $\dot{Q}_{\text{des}} = 2.5\text{ m}^3/\text{s}$. It is connected to a fan running at $N_1 = 1000\text{ rpm}$ with total pressure curve $p_{T,\text{fan}} = 820 - 18\,\dot{Q}_v^2$ (in Pa, $\dot{Q}_v$ in $\text{m}^3/\text{s}$) and total efficiency $\eta = 78\%$.

> [!question]- Part 1. Find the baseline operating airflow $\dot{Q}_1$ (in $\text{m}^3/\text{s}$) and fan brake power $\text{BP}_1$ (in kW).
> **Hint**
>
> Compute $K = \Delta p_{\text{des}}/\dot{Q}_{\text{des}}^2$, equate $p_{T,\text{fan}} = K\dot{Q}_1^2$, then $\text{BP}_1 = \dot{Q}_1 p_{T1}/(1000\eta)$.
>
> **Work**
>
> $K = \frac{ 620 }{(2.5)^2} = 99.20\text{ Pa}/(\text{m}^3/\text{s})^2$, $\dot{Q}_1 = \sqrt{\frac{ 820 }{ 99.20 + 18 }} = 2.645\text{ m}^3/\text{s}$, $p_{T1} = 694.1\text{ Pa}$, $\text{BP}_1 = \frac{(2.645)(694.1)}{1000(78/100)} = 2.35\text{ kW}$
>
> **Answer:** $Q1 = 2.645$ m^3/s; $BP1 = 2.354$ kW

> [!question]- Part 2. Find the required fan speed $N_2$ (in rpm) and new brake power $\text{BP}_2$ (in kW) to raise airflow to $\dot{Q}_2 = 3.04\text{ m}^3/\text{s}$ along the same system curve.
> **Hint**
>
> Apply fan affinity laws: $N_2/N_1 = \dot{Q}_2/\dot{Q}_1$ and $\text{BP}_2/\text{BP}_1 = (N_2/N_1)^3$.
>
> **Work**
>
> $N_2 = 1000\left(\frac{ 3.04 }{ 2.645 }\right) = 1,149.3\text{ rpm}$, $\text{BP}_2 = 2.354\left(\frac{ 1,149.3 }{ 1000 }\right)^3 = 3.57\text{ kW}$
>
> **Answer:** $N2 = 1,149.3$ rpm; $BP2 = 3.573$ kW

### AD1P8

A grinding station needs capture velocity $V_x = 1.00\text{ m/s}$ at distance $x = 0.40\text{ m}$ in front of a capturing hood of face area $A = 0.12\text{ m}^2$. A flanged tapered hood ($F_h = 0.45$) is selected and connected to a branch duct carrying standard air ($\rho = 1.2\text{ kg/m}^3$) at $V_d = 23\text{ m/s}$. At the main junction, the governing branch static pressure is $SP_{\text{gov}} = 630\text{ Pa}$ while this branch calculates $SP_{\text{calc}} = 540\text{ Pa}$.

> [!question]- Part 1. Find the required flanged-hood exhaust airflow $\dot{Q}_{\text{flanged}}$ (in $\text{m}^3/\text{s}$).
> **Hint**
>
> DallaValle flanged equation: $\dot{Q}_{\text{flanged}} = 0.75 V_x(10 x^2 + A)$.
>
> **Work**
>
> $\dot{Q}_{\text{unflanged}} = 1.00[10(0.40)^2 + 0.12] = 1.720\text{ m}^3/\text{s}$; $\dot{Q}_{\text{flanged}} = 0.75(1.720) = 1.290\text{ m}^3/\text{s}$
>
> **Answer:** $Q_flanged = 1.290$ m^3/s

> [!question]- Part 2. Find the hood static pressure magnitude $SP_h$ (in Pa) and coefficient of entry $C_e$.
> **Hint**
>
> $VP_d = 0.6 V_d^2$, $SP_h = VP_d(1 + F_h)$, and $C_e = 1/\sqrt{1 + F_h}$.
>
> **Work**
>
> $VP_d = 0.6(23)^2 = 317.4\text{ Pa}$, $SP_h = 317.4(1 + 0.45) = 460.2\text{ Pa}$, $C_e = 1/\sqrt{1 + 0.45 } = 0.830$
>
> **Answer:** $SP_h = 460.2$ Pa; $C_e = 0.8305$

> [!question]- Part 3. Since the static-pressure mismatch lies between $5\%$ and $20\%$, find the rebalanced branch airflow $\dot{Q}_{\text{new}}$ (in $\text{m}^3/\text{s}$).
> **Hint**
>
> Scale flow by $\dot{Q}_{\text{new}} = \dot{Q}_{\text{flanged}}\sqrt{SP_{\text{gov}} / SP_{\text{calc}} }$.
>
> **Work**
>
> $\dot{Q}_{\text{new}} = 1.290\sqrt{\frac{ 630 }{ 540 }} = 1.393\text{ m}^3/\text{s}$
>
> **Answer:** $Q_new = 1.393$ m^3/s


## Terms

> [!question]- AD1T1. Static pressure ($p_S$), velocity pressure ($p_V$), and total pressure ($p_T$) in a duct
> $p_S$ acts perpendicular to duct walls (positive on discharge, negative on suction); $p_V = \frac{1}{2}\rho C^2$ acts in the flow direction and is always positive; $p_T = p_S + p_V$ is total mechanical energy per unit volume.

> [!question]- AD1T2. Pitot-static tube
> A dual-tap probe that reads total pressure ($p_T$) at the nose tap, static pressure ($p_S$) at the side taps, and velocity pressure ($p_V = p_T - p_S$) across the differential.

> [!question]- AD1T3. Huebscher's equivalent diameter ($D_e$) vs. hydraulic diameter ($D_h$)
> $D_e$ is the circular duct diameter giving the same $\Delta p_f/L$ at the same volumetric flow $\dot{Q}_v$; $D_h = 4A/P$ matches friction only at equal mean velocity $C$.

> [!question]- AD1T4. Static regain (SR) and static regain factor ($R$)
> Static regain is the static pressure rise ($p_{S2} - p_{S1}$) when an airstream decelerates in an enlargement or after a branch take-off; $R$ is the fraction of $(p_{V1} - p_{V2})$ recovered as static pressure.

> [!question]- AD1T5. Critical path (index run)
> The single continuous path from the fan to a terminal outlet having the highest total pressure loss, which governs the required Fan Total Pressure (FTP).

> [!question]- AD1T6. Duct pressure classifications (low, medium, high) and leakage allowance
> Low pressure: $C < 600\text{ mpm}$ ($10\text{ m/s}$) and $p_S \le 5\text{ cm H}_2\text{O}$; medium: up to $15\text{ cm H}_2\text{O}$; high: $C > 600\text{ mpm}$ or $15$ to $25\text{ cm H}_2\text{O}$. Typical supply duct leakage outside conditioned spaces is $5\%$ to $10\%$.

> [!question]- AD1T7. Occupied zone and Air Diffusion Performance Index (ADPI)
> The occupied zone spans from the floor to $1.8\text{ m}$ ($6\text{ ft}$) high, targeting $0.15\text{ m/s}$ ($9.1\text{ mpm}$) air speed. ADPI is the percentage of occupied-zone test points meeting $-1.7{}^\circ\text{C} \le \Delta t_{\text{eff}} \le +1.1{}^\circ\text{C}$ and $C \le 0.35\text{ m/s}$ (target $\ge 80\%$).

> [!question]- AD1T8. Throw (blow), drop, spread, and Coanda effect
> Throw is horizontal distance to $C_x = 0.25\text{ m/s}$ ($50\text{ fpm}$), sized near $75\%$ of room length; drop is cold-jet fall; spread is jet divergence angle; Coanda effect keeps jets discharged within $\approx 300\text{ mm}$ of a smooth ceiling attached.

> [!question]- AD1T9. Grille vs. register
> A grille is a louvered outlet covering with fixed or adjustable vanes for throw and spread; a register is a grille equipped with an integral damper for airflow volume control.

> [!question]- AD1T10. ASHRAE supply outlet Groups A through E
> Group A: ceiling/high-sidewall horizontal (best for cooling); Group B/C: floor vertical non-spreading/spreading (heating); Group D: low-sidewall horizontal (pools cold air); Group E: ceiling vertical downward (troffers, perforated panels).

> [!question]- AD1T11. HEPA filter, laminar-flow clean room, and System Effect Factor (SEF)
> HEPA removes $\ge 99.97\%$ of $0.3\ \mu\text{m}$ particles; laminar clean rooms push parallel streamlines at $\approx 0.45\text{ m/s}$ ($90\text{ fpm}$). SEF (AMCA 201) is the unmodeled pressure penalty caused by poor fan inlet/outlet duct connections (elbows or transitions too close to the fan).

> [!question]- AD1T12. Capture velocity ($V_x$), minimum transport velocity, and coefficient of entry ($C_e$)
> Capture velocity is the air speed at the farthest contaminant source needed to draw it into a hood; minimum transport velocity is the duct speed preventing dust settling ($18$ to $20\text{ m/s}$ for average dust); $C_e = \sqrt{VP_d/SP_h}$ measures hood entry streamlining ($0 < C_e \le 1$).


## Theory check

> [!question]- AD1C1. Why can static pressure rise in the direction of airflow inside a passive duct while total pressure cannot?
> Deceleration in a diverging transition or after a branch take-off converts velocity pressure into static pressure (static regain). Total pressure measures total mechanical energy per unit volume, which friction and eddies always dissipate irreversibly into heat unless a fan adds work.

> [!question]- AD1C2. What happens to the frictional pressure drop if a $4:1$ rectangular duct is replaced by a round duct of equal hydraulic diameter $D_h$ instead of Huebscher's $D_e$ at the same airflow?
> Because $D_h$ is much smaller than $D_e$ and friction scales roughly as $D^{-5}$, using $D_h$ produces roughly $3.6$ times higher frictional pressure drop per meter at the same airflow.

> [!question]- AD1C3. Why must you check the magnitude of a given duct friction factor before substituting into $\Delta p_f$?
> Darcy friction factor ($f \approx 0.015$ to $0.04$) uses $\Delta p_f = f(L/D)p_V$, whereas Fanning friction factor ($f_F \approx 0.003$ to $0.008$) uses $\Delta p_f = 4 f_F(L/D)p_V$. Confusing them shifts the pressure drop by a factor of 4.

> [!question]- AD1C4. Compare Equal Friction and Static Regain duct sizing for a long multi-branch commercial trunk in terms of sheet-metal cost and balancing dampers.
> Static Regain uses larger downstream ducts (higher sheet-metal first cost) so regain cancels losses and keeps branch static pressures uniform without dampers. Equal Friction uses less metal downstream but leaves high excess pressure in short upstream branches, requiring balancing dampers.

> [!question]- AD1C5. How do horizontal spread and throw change when a high-sidewall grille uses $45{}^\circ$ diverging vanes instead of straight vanes?
> Horizontal spread widens from about $19{}^\circ$ to about $60{}^\circ$, and throw drops by roughly $50\%$ because the wider jet entrains room air much faster.

> [!question]- AD1C6. If air density drops by $15\%$ in a fixed duct system driven by a constant-speed fan, how do volumetric airflow, static pressure, and brake power change?
> Volumetric airflow $\dot{Q}_v$ stays unchanged because both the fan curve and duct resistance curve scale linearly with $\rho$, keeping their intersection at the same $\dot{Q}_v$. Static pressure, mass flow rate, and brake power all drop by $15\%$.

> [!question]- AD1C7. How much straight duct should be placed on a fan discharge before the first elbow to prevent AMCA System Effect, and why?
> Provide at least $2.5$ to $3$ equivalent duct diameters of straight duct so the asymmetric discharge velocity profile can equalize before turning; an elbow mounted directly on the fan outlet degrades fan performance and cuts delivered airflow.

> [!question]- AD1C8. In DallaValle's capturing hood equation, what happens to capture velocity if a worker moves an unflanged hood twice as far from the source, and what does adding a flange do?
> Because $\dot{Q} = V_x(10 x^2 + A)$, doubling distance $x$ quadruples the $10 x^2$ term and drops capture velocity to roughly one-fourth at constant flow. Adding a flange blocks unproductive rear suction and cuts required exhaust airflow by $25\%$.

> [!question]- AD1C9. Why should an industrial dust collector (cyclone or baghouse) sit upstream of the exhauster fan rather than downstream?
> Upstream placement puts the fan on the clean-air side (preventing abrasive wear and buildup on impeller blades) and keeps all contaminated ducts under negative gauge pressure so any seam leak pulls room air inward instead of blowing toxic dust outward.

> [!question]- AD1C10. When are blast gates prohibited in industrial exhaust balancing, and why is dedicated make-up air mandatory?
> Blast gates are prohibited for explosive dusts, sticky mists, or heavy abrasives (use static-pressure duct resizing instead) because gates catch debris and erode. Dedicated make-up air is mandatory because unreplaced exhaust creates negative building pressure that starves hoods, slams doors, and causes boiler or heater backdrafting.
