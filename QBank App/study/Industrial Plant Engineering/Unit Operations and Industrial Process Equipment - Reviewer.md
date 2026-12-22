---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Materials handling & industrial equipment"
drill: ipe-unit-operations
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - reviewer
  - unit-operations
  - industrial-dryers
  - size-reduction
---

# Unit Operations and Industrial Process Equipment - Reviewer

> [!abstract] What this lesson asks for
> - Identify crushers, mills, screens, collectors, filters, agitators, dryers, evaporators, columns, kilns, and feeders by mechanism and duty.
> - Compute Bond power, ball mill critical speed, cyclone $d_{50}$, Stokes settling velocity, impeller power, and evaporator steam economy.
> - Solve dryer moisture, humidity-ratio, fan-capacity, and steam-heater balances using bone-dry solid conservation and wet vs. dry basis conversions.

Full treatment, derivations, and every worked step: [[Unit Operations and Industrial Process Equipment]].

## 1. Terms

- **Crushers:** Blake jaw crushers compress primary rock via a top-pivoted swing jaw and cast-iron toggle plate (tramp-iron safety fuse). Gyratory crushers compress continuously around $360^\circ$ for high-tonnage primary rock; cone crushers handle secondary/tertiary stages. Roll crushers nip friable coal with low fines; impact/hammer crushers give high reduction ratios ($R_r = F_{80}/P_{80} \approx 10$ to $40$) on low-abrasion limestone.
- **Grinding mills:** Ball mills ($30\%$ to $45\%$ charge) grind by cataracting (impact) and cascading (attrition) at $65\%$ to $80\%$ of critical speed $N_c$; at $N \ge N_c$, balls centrifuge against the liner. Rod mills limit overgrinding; vertical roller mills (VRMs) dry and grind simultaneously at $25\%$ to $35\%$ lower power than ball mills.
- **Screening and classification:** Screening sorts coarse solids by aperture (grizzlies, vibrating screens by mesh = openings/inch, trommels). Classification sorts fines by settling or drag velocity (air classifiers, hydrocyclones with coarse underflow and fine overflow, wet dewaterers).

![[ipe-unitops-01-crushers-ball-mill.png|420]]
*Blake jaw crusher (A), cone crusher (B), and ball mill cascading/cataracting zones (C).*

- **Solid-gas collectors:** Settling chambers catch coarse dust ($> 40\ \mu\text{m}$); cyclones cut $5$ to $15\ \mu\text{m}$ ($\Delta P = 0.5$ to $2.0\text{ kPa}$); pulse-jet baghouses exceed $99\%$ submicron efficiency ($\Delta P = 1$ to $2.5\text{ kPa}$, $\le 260^\circ\text{C}$); ESPs use $-30$ to $-75\text{ kV}$ DC wires at low drop ($0.1$ to $0.5\text{ kPa}$, up to $400^\circ\text{C}$); wet venturi scrubbers capture sticky dust and acid gases ($\Delta P = 2$ to $15\text{ kPa}$).

![[ipe-unitops-02-gas-solid-collectors.png|420]]
*Solid-gas collectors: reverse-flow cyclone (A), pulse-jet baghouse (B), and plate-wire ESP (C).*

- **Solid-liquid and vapor-liquid separators:** Thickeners maximize underflow concentration; clarifiers maximize overflow clarity. Plate-and-frame presses filter batch slurries ($5$ to $15\text{ bar}$); rotary vacuum drum filters run continuously (formation, washing, dewatering, knife discharge); decanter centrifuges use a differential scroll. Flash drums and wire-mesh demisters remove mist from vapor.
- **Agitation and blending:** Four wall baffles ($J = T/12$ to $T/10$) stop vortices. Propellers ($N_P \approx 0.35$) and pitched-blade turbines ($N_P \approx 1.3$ to $1.5$) pump axially; Rushton turbines ($N_P \approx 5.0$) give high radial shear; anchors and helical ribbons scrape pastes ($> 10\text{ Pa}\cdot\text{s}$). Dry solids use ribbon blenders, V-shell/double-cone tumblers, pug mills, and static mixers.

![[ipe-unitops-04-mixing-impellers.png|420]]
*Baffled propeller (A), radial Rushton turbine (B), and ribbon and V-shell solid blenders (C).*

- **Industrial dryers:** Vaporize small liquid amounts from solids; continuous or batch[^1], direct or indirect heat. Types: rotary (tilted drum with flights; copra, sand, fertilizer), tower (palay, wheat), hearth (copra, coal), centrifugal (salt, sugar), tray (ipil-ipil leaves, pharmaceuticals), infrared (painted car bodies), spray (milk powder), fluidized-bed, flash, belt, and freeze dryers.
- **Moisture basis and paths:** Hygroscopic solids (copra, palay) equilibrate with air temperature and RH. Bone-dry weight ($B_{dw}$) stays constant. Regain $X_d$ is water per unit $B_{dw}$; moisture content $X_w$ is water per unit gross mass. Adiabatic drying holds $h_3 \approx h_2$; isothermal drying uses internal coils at constant dry-bulb temperature; non-adiabatic drying cools faster from wall losses.

![[ipe-unitops-05-dryer-mass-balance.png|420]]
*Continuous direct-heat dryer schematic (A) and isothermal, adiabatic, and non-adiabatic paths (B). Redrawn after Capote & Mandawe, p. VI-9.*

- **Evaporators, columns, and kilns:** Multiple-effect evaporators step down in vacuum so Effect 1 vapor heats Effect 2 (forward feed flows with vacuum; backward feed keeps thick liquor hot). Distillation columns use trays or packing (rectifying with reflux $R = L/D$, stripping with reboiler; limited by flooding and weeping). Rotary kilns ($2^\circ$ to $5^\circ$ tilt, $1450^\circ\text{C}$) sinter clinker; shaft kilns calcine lump lime; ovens run $< 500^\circ\text{C}$, furnaces $> 500^\circ\text{C}$.

![[ipe-unitops-06-distillation-evaporator.png|420]]
*Fractional distillation column (A) and double-effect forward-feed evaporator reusing vapor $V_1$ (B).*

- **Bulk storage and feeders:** Mass-flow silos discharge first-in, first-out; funnel-flow silos risk ratholing, arching, and segregation. Janssen's law caps bottom pressure via wall friction. Feeders: rotary airlocks (seal cyclone pressure), belt, apron (quarry rock), screw, and vibratory.

## 2. Formulas

**Comminution:** $E_K = K_K\ln(F/P)$ (Kick), $E_R = K_R(1/P - 1/F)$ (Rittinger). $$P_{\text{cr}} = 10,\dot{m},W_i!\left(\frac{1}{\sqrt{P}} - \frac{1}{\sqrt{F}}\right) = 0.3162,\dot{m},W_i!\left(\frac{1}{\sqrt{P_{\text{mm}}}} - \frac{1}{\sqrt{F_{\text{mm}}}}\right)$$ $$N_c = \frac{60}{2\pi}\sqrt{\frac{2g}{D - d}} \approx \frac{42.3}{\sqrt{D - d}}\ \text{rpm}, \qquad E_{\text{scr}} = \frac{D x_D}{F x_F}\cdot\frac{B(1 - x_B)}{F(1 - x_F)}$$ $\dot{m}$ ($\text{t/h}$), $W_i$ ($\text{kWh/t}$; $1\text{ kWh/short ton} = 1.1023\text{ kWh/t}$), $F, P$ ($\mu\text{m}$ with $10$; $\text{mm}$ with $0.3162$), $P_{\text{cr}}$ ($\text{kW}$), $D, d$ ($\text{m}$), $N_{\text{op}} = 0.65\text{ to }0.80,N_c$.

**Separation and agitation:** $$d_{50} = \sqrt{\frac{9\mu_g W}{2\pi N_e V_i(\rho_p - \rho_g)}}, \qquad v_t = \frac{g(\rho_p - \rho)d_p^2}{18\mu}\ (Re_p < 1)$$ $$RCF \approx 1.118 \times 10^{-3} r N_{\text{rpm}}^2, \qquad v_{\max} = K_{\text{SB}}\sqrt{\frac{\rho_L - \rho_V}{\rho_V}}$$ $$Re_i = \frac{\rho N D_a^2}{\mu}, \qquad P = N_P \rho N^3 D_a^5\ (Re_i > 10^4)$$ $\mu$ ($\text{Pa}\cdot\text{s}$), $W, d_{50}, d_p, r, D_a$ ($\text{m}$), $V_i, v_t, v_{\max}$ ($\text{m/s}$), $\rho$ ($\text{kg/m}^3$), $N$ in **rev/s** for agitation, $P$ ($\text{W}$), $K_{\text{SB}} = 0.06$ to $0.11\text{ m/s}$.

**Dryers and evaporators:** $$X_w = \frac{X_d}{1 + X_d}, \qquad X_d = \frac{X_w}{1 - X_w}, \qquad B_{dw} = m_{\text{gross}}(1 - X_w) = \frac{m_{\text{gross}}}{1 + X_d}$$ $$\dot{m}*w = \dot{m}4 - \dot{m}5 = B{dw}(X{d4} - X*{d5}) = \dot{m}*a(W_3 - W_2), \qquad \dot{Q}h = \dot{m}a(h_2 - h_1)$$ $$W = 0.622\frac{P_v}{P_t - P_v}, \qquad P_v = \text{RH}\cdot P{\text{sat}}, \qquad v = \frac{R_a T}{P_t - P_v}$$ $$F x_F = L x_L, \qquad V = F - L, \qquad S h{fg,\text{steam}} = V h*{fg,\text{vap}}, \qquad E = \frac{\sum V_i}{S}$$ $\dot{m}_a$ dry air ($\text{kg da/h}$ or $\text{kg da/s}$), $W$ ($\text{kg/kg da}$), $h$ ($\text{kJ/kg da}$), $P_t, P_v$ ($\text{kPa}$), $R_a = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $T$ ($\text{K}$), $v$ ($\text{m}^3\text{/kg da}$), $E \approx 0.9$ to $1.0$ (single-effect) or $0.8N$ to $0.9N$ ($N$-effect).

## 3. Worked answers

**1. Bond power and ball mill speed:** $\dot{m} = 25\text{ t/h}$, $W_i = 12.74\text{ kWh/t}$, $F = 75{,}000\ \mu\text{m}$, $P = 12{,}000\ \mu\text{m}$; $D = 2.4\text{ m}$, $d = 0.10\text{ m}$, $N_{\text{op}} = 0.75 N_c$. $$P_{\text{cr}} = 10(25)(12.74)!\left(\frac{1}{\sqrt{12{,}000}} - \frac{1}{\sqrt{75{,}000}}\right) = \boxed{17.45\text{ kW}}$$ $$N_c = \frac{60}{2\pi}\sqrt{\frac{2(9.81)}{2.4 - 0.10}} = \boxed{27.89\text{ rpm}}, \qquad N_{\text{op}} = 0.75(27.89) = \boxed{20.92\text{ rpm}}$$

**2. Cyclone $d_{50}$ and Stokes settling:** $W = 0.20\text{ m}$, $N_e = 5$, $V_i = 18\text{ m/s}$, $\mu_g = 2.38 \times 10^{-5}\text{ Pa}\cdot\text{s}$, $\rho_g = 0.835$, $\rho_p = 2400\text{ kg/m}^3$, $d_p = 25 \times 10^{-6}\text{ m}$. $$d_{50} = \sqrt{\frac{9(2.38 \times 10^{-5})(0.20)}{2\pi(5)(18)(2399.165)}} = \boxed{5.62\ \mu\text{m}}$$ $$v_t = \frac{9.81(2399.165)(25 \times 10^{-6})^2}{18(2.38 \times 10^{-5})} = \boxed{0.0343\text{ m/s}}, \qquad Re_p = \frac{0.835(0.0343)(25 \times 10^{-6})}{2.38 \times 10^{-5}} = \boxed{0.0301 < 1}$$

**3. Rushton turbine:** $\rho = 1000\text{ kg/m}^3$, $\mu = 0.001\text{ Pa}\cdot\text{s}$, $D_a = 0.60\text{ m}$, $N = 120\text{ rpm} = 2.0\text{ rev/s}$, $N_P = 5.0$. $$Re_i = \frac{1000(2.0)(0.60)^2}{0.001} = \boxed{7.20 \times 10^5}, \qquad P = 5.0(1000)(2.0)^3(0.60)^5 = \boxed{3.11\text{ kW}}$$

**4. Copra drying (Capote Prob. 34; ALCO AC-26):** $X_{w4} = 0.60$, $X_{w5} = 0.05$; basis $m_4 = 1\text{ lb}$. $$X_{d4} = \frac{0.60}{0.40} = \boxed{1.50}, \qquad X_{d5} = \frac{0.05}{0.95} = \boxed{0.0526}, \qquad m_5 = \frac{0.40}{0.95} = 0.4211\text{ lb}$$ $$m_{w,\text{feed}} = 1 - 0.4211 = \boxed{0.5789\text{ lb/lb feed}}, \qquad m_{w,\text{prod}} = \frac{0.5789}{0.4211} = \boxed{1.375\text{ lb/lb prod}}$$

**5. Isothermal dryer fan (Capote Prob. 27, ME Board Apr. 1983):** $t = 60^\circ\text{C}$ ($333.15\text{ K}$), $\dot{m}*4 = 1000\text{ kg/h}$, $X*{d4} = 3.0$, $X_{d5} = 0.10$, $W_1 = 0.016\text{ kg/kg da}$, $\text{RH}*2 = 100\%$, $P_t = 101.3\text{ kPa}$, $P*{\text{sat}} = 19.94\text{ kPa}$. $$B_{dw} = \frac{1000}{1 + 3.0} = 250\text{ kg/h}, \qquad \dot{m}*w = 250(3.0 - 0.10) = 725\text{ kg/h}$$ $$P*{v1} = \frac{0.016(101.3)}{0.622 + 0.016} = 2.540\text{ kPa}, \qquad v_1 = \frac{0.287(333.15)}{101.3 - 2.540} = 0.9681\text{ m}^3\text{/kg da}$$ $$W_2 = 0.622\frac{19.94}{101.3 - 19.94} = 0.15244\text{ kg/kg da}, \qquad \dot{m}_a = \frac{725}{0.15244 - 0.016} = 5313.6\text{ kg da/h}$$ $$\dot{V}_1 = \frac{(5313.6\text{ kg da/h})(0.9681\text{ m}^3\text{/kg da})}{60\text{ min/h}} = \boxed{85.74\text{ m}^3\text{/min}}$$[^2]

**6. Palay dryer (Capote Prob. 33; ALCO AC-29/30):** $\dot{m}*5 = 1000\text{ kg/h}$, $X*{w5} = 0.10$, $X_{w4} = 0.15$, $W_1 = 0.0111$, $W_3 = 0.0515\text{ kg/kg da}$, $h_1 = 60.5$, $h_2 = 74.0\text{ kJ/kg da}$, $v_2 = 0.915\text{ m}^3\text{/kg da}$. $$\dot{m}_4 = \frac{0.90(1000)}{0.85} = 1058.82\text{ kg/h}, \qquad \dot{m}_w = 58.82\text{ kg/h}, \qquad \dot{m}_a = \frac{58.824}{0.0404} = 1456.03\text{ kg da/h}$$ $$\dot{V}_2 = 1456.03(0.915) = \boxed{1332.3\text{ m}^3\text{/h}}, \qquad \dot{Q}_h = \frac{1456.03(74.0 - 60.5)}{3600} = \boxed{5.46\text{ kW}}$$[^3]

**7. Single-effect evaporator:** $F = 5000\text{ kg/h}$, $x_F = 0.10$, $x_L = 0.25$, $h_{fg,\text{vap}} = 2256.4$, $h_{fg,\text{steam}} = 2188.1\text{ kJ/kg}$. $$L = \frac{5000(0.10)}{0.25} = \boxed{2000\text{ kg/h}}, \qquad V = \boxed{3000\text{ kg/h}}, \qquad S = \frac{3000(2256.4)}{2188.1} = \boxed{3093.6\text{ kg/h}}, \qquad E = \boxed{0.970}$$

## 4. Traps

- **Wet vs. dry basis:** Distinguish moisture content ($X_w$, gross mass) from regain ($X_d$, bone-dry mass); some problems mix dry-basis inlet with wet-basis exit.
- **Subtracting wet percentages:** Never write $\dot{m}*w = \dot{m}4(X{w4} - X*{w5})$; conserve $B_{dw}$ first.
- **Feed vs. product denominator:** Water removed per dried product exceeds water removed per wet feed ($1.375$ vs. $0.58\text{ lb/lb}$).
- **Dry-air basis and specific volume:** Use dry-air rate $\dot{m}_a$, Kelvin $T = t + 273.15$, and $(P_t - P_v)$ at the fan state.
- **Chart vs. IAPWS-IF97:** Board keys use printed psychrometric charts ($1\%$ to $3\%$ off IAPWS); use $W = 0.622 P_v/(P_t - P_v)$ when $P_{\text{sat}}$ is given.
- **Bond units and ton basis:** Constant $10$ requires $\mu\text{m}$ ($0.3162$ for $\text{mm}$); multiply $W_i$ in $\text{kWh/short ton}$ by $1.1023$ for metric tons.
- **Ball mill $D - d$:** Subtract ball diameter $d$ from mill ID $D$ whenever $d$ is given.
- **Stokes $Re_p$ limit:** Verify $Re_p = \rho v_t d_p / \mu < 1$ after computing $v_t$.
- **Impeller speed in rev/s:** Plugging $\text{rpm}$ into $N^3$ inflates power by $216{,}000\times$.
- **Boiling-point rise (BPR):** Concentrated solutions boil above pure-water $T_{\text{sat}}(P)$, cutting available $\Delta T$ across each evaporator effect.

[^1]: Capote & Mandawe (p. VI-8) prints "Ratch dryer" for batch dryer.

[^2]: Capote & Mandawe Prob. 27 (pp. VI-30 to VI-31) misprints `0.16` for `0.016`, `275 kg/kg` for `275 kg/h`, and `82.75 m^3/min` for `85.75 m^3/min`.

[^3]: Capote & Mandawe Prob. 33 (p. VI-36) prints `58.28` (for $58.82$) before dividing unrounded $58.8235\text{ kg/h}$ to get $1332.25\text{ m}^3\text{/h}$.
