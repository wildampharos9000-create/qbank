---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Air-conditioning and Ventilation Systems"
topic: "Air conditioning systems & loads"
drill: acv-thermal-comfort-indoor-air-quality
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reviewer
  - thermal-comfort
  - indoor-air-quality
  - cooling-load
  - heating-load
---

# Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation - Reviewer

> [!abstract] What this lesson asks for
> - Convert `met`/`clo` units, evaluate PMV-PPD, and apply ASHRAE 55 and PSME Code comfort targets.
> - Size ASHRAE 62.1 outdoor air, solve $\text{CO}_2$ and TLV dilution balances, and apply PSME Code ventilation clearances.
> - Distinguish space heat gain, space cooling load, heat extraction rate, and cooling coil load (GTH).
> - Compute opaque envelope loads (sol-air, CLTD/ETD) and glazed fenestration solar plus conductive loads.
> - Quantify internal gains (occupants, fluorescent ballasts, motors), infiltration, OA loads, and fan/duct system gains.
> - Solve RSH, RLH, ERSH, ERLH, ESHF, GSHF, GTH (TR), and supply airflow from $t_{\text{ADP}}$ and BF.
> - Size winter steady-state heating loads (with slab-edge loss), degree-day fuel cost, and SEER energy.

Full treatment, derivations, and worked steps: [[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]].

## 1. Terms

- **Comfort air conditioning:** Simultaneous control of temperature, humidity, cleanliness, and air movement for human comfort. Six variables govern thermal balance: $t_{db}$, $t_{mrt}$, $\phi$, $V$ (environmental) and metabolic rate $M$, clothing insulation $I_{cl}$ (personal).
- **`met` and `clo`:** $1\text{ met}=58.2\text{ W/m}^2$ ($18.4\text{ Btu/(h}\cdot\text{ft}^2\text{)}$), about $105\text{ W}$ for $A_D=1.8\text{ m}^2$ (Arora uses $58.1\text{ W/m}^2$, $115\text{ W}$ seated). $1\text{ clo}=0.155\text{ m}^2\cdot\text{K/W}=0.880\ {}^\circ\text{F}\cdot\text{ft}^2\cdot\text{h/Btu}$ (shorts $0.35$, summer office $0.5$, indoor office $0.6$, suit $1.0$).
- **Effective Temperature ($\text{ET}$, $\text{ET}^*$):** $\text{ET}$ is still saturated air ($100\%\text{ RH}$) matching the actual warmth sensation; $\text{ET}^*$ uses a $50\%\text{ RH}$ enclosure matching skin heat loss. Raising air speed from $0.1$ to $0.3\text{ m/s}$ offsets $2$ to $3\ ^\circ\text{C}$ of $t_{db}$ rise.
- **PMV and PPD (ASHRAE 55):** Predicted Mean Vote spans $-3$ (cold) to $+3$ (hot). Acceptable zone: $-0.5\le\text{PMV}\le+0.5$ ($\text{PPD}\le10\%$; $5\%$ floor at $\text{PMV}=0$) and $W\le0.012\text{ kg/kg}$.

![[ac-load-01-comfort-zone-pmv.webp|420]]
*ASHRAE 55 summer comfort envelope, PSME comfort band, Manila outdoor point, and Fanger PMV-PPD curve (ASHRAE 55; PSME Code; Arora 3e Sec. 16.1.3).*

| Standard | Temperature | Relative Humidity | Air Movement |
| :---- | :---- | :---- | :---- |
| PSME Code | $20$ to $24\ ^\circ\text{C}$ ET ($20$ to $23.3\ ^\circ\text{C}$) | $50\%$ to $60\%$ ($55\%$ to $60\%$) | $4.6$ to $7.6\text{ m/min}$ ($4570$ to $7620\text{ mm/min}$; $15$ to $25\text{ fpm}$) |
| ASHRAE 55 ($0.5\text{ clo}$) | $23.0$ to $26.5\ ^\circ\text{C}$ at $50\%\text{ RH}$ | $30\%$ to $60\%$ ($W\le12\text{ g/kg}$) | $\le0.20\text{ m/s}$ ($12\text{ m/min}$) at rest |

- **Outdoor design & stratification:** Size to $0.4\%$, $1\%$, or $2\%$ exceedance (Manila summer: $35\ ^\circ\text{C}$ DB, $27\ ^\circ\text{C}$ WB, $W\approx19.4\text{ g/kg}$; latent load is $30\%$ to $50\%$ of total). Keep stratification $\le3\ ^\circ\text{C}$ ankle-to-head; supply warm air near the floor in heating mode.
- **IAQ & PSME clearances:** Acceptable IAQ (ASHRAE 62.1) has no harmful contaminants and $\ge80\%$ satisfaction; sensory index uses a 9-point odor scale. PSME minimums: natural ventilation $\ge4\%$ floor area (exterior wall) or $\ge8\%$ (interior adjoining room); exhaust discharge $\ge20\text{ ft}$ ($6.0\text{ m}$) from property lines/openings; window-AC corridor exhaust $\ge2.10\text{ m}$ high; gravity opening $\ge2\text{ ft}^2$.
- **Four load rates:** **Space heat gain** is instantaneous heat entering/released in the room. **Space cooling load** is heat removal needed from room air (convective gain plus delayed release of stored radiative gain; 1 to 3 h lag and peak damping). **Heat extraction rate** is actual equipment removal (equals cooling load only at constant $t_i$). **Cooling coil load (GTH)** adds OA, fan, duct, and pump gains. Latent gains have zero storage lag.

![[ac-load-03-heat-gain-vs-cooling-load.webp|420]]
*Space heat gain, convective/radiative split, space cooling load, and coil load with diurnal mass lag (ASHRAE Fundamentals; Arora 3e Sec. 18.3, 19.1).*

- **Sol-air ($t_e$), thermal bridge, fenestration:** $t_e$ is the equivalent outdoor air temperature matching combined solar, sky radiation, and convection. A thermal bridge is a high-conductivity envelope path (steel beam, column, mullion). Fenestration includes glass, framing, and shading.
- **System booking & winter rules:** Draw-through supply fans (after coil) add to **RSH** ($\approx5\%$); blow-through fans (before coil), return ducts, and CHW pumps add only to **GTH**. Supply duct gain/leakage adds to RSH (and RLH). Arora adds $5\%$ safety factor to RSH and RLH. Peak winter heating uses pre-dawn steady conduction $UA(t_i-t_o)$ with zero solar or internal gain credit.

## 2. Formulas

**Comfort and IAQ** $$\text{PPD}=100-95\exp(-0.03353,\text{PMV}^4-0.2179,\text{PMV}^2)$$ $$V_{bz}=R_p P_z+R_a A_z,\qquad V_{oz}=\frac{V_{bz}}{E_z},\qquad C_s=C_o+\frac{N\times10^6}{V_o}$$

- ASHRAE 62.1 office/conference: $R_p=5\text{ cfm/person}$ ($2.5\text{ L/(s}\cdot\text{person)}$), $R_a=0.06\text{ cfm/ft}^2$ ($0.30\text{ L/(s}\cdot\text{m}^2\text{)}$); classroom $7.5/0.06$; dining $7.5/0.18$; $E_z=1.0$ cool ceiling, $0.8$ warm ceiling. Arora single-rate: $0.20\text{ cmm/person}$ min, $0.28$ office, $0.4$ to $0.7$ smoking.
- $\text{CO}_2$ & dilution: $1\%=10{,}000\text{ ppm}$; $N_p\approx0.0052\text{ L/s}$ per seated adult; $Q_{\text{dil}}=K G_{\text{vap}}\times10^6/\text{TLV}$ ($K=3$ to $10$); mixture rule $\sum(C_i/\text{TLV}_i)\le1.0$. Machinery room (charge $G$): $Q=100\sqrt{G_{\text{lb}}}\text{ cfm}=0.07\sqrt{G_{\text{kg}}}\text{ m}^3/\text{s}$; $A_{\text{free}}=0.138\sqrt{G_{\text{kg}}}\text{ m}^2$.

**Envelope and fenestration** $$t_e=t_o+\frac{\alpha I_t}{h_o}-\frac{\varepsilon\Delta R}{h_o},\qquad Q_{\text{opaque}}=UA,\text{CLTD}_{\text{corr}}$$ $$\text{CLTD}_{\text{corr}}=\text{CLTD}_{\text{table}}+(25.5-t_i)+(t_{om}-29.4)\ [^\circ\text{C}],\qquad t_{om}=t_o-\frac{\text{DR}}{2}$$ $$Q_{\text{glass}}=A(\text{SHGF}\cdot\text{SC}\cdot\text{CLF})+UA(t_o-t_i)$$

- IP CLTD uses $(78-t_i)+(t_{om}-85)\ ^\circ\text{F}$. Sky term $\varepsilon\Delta R/h_o=0$ (walls) or $3.9\ ^\circ\text{C}$ (roofs); $h_o\approx23\text{ W/(m}^2\cdot\text{K)}$. Glass: $\tau+\rho+\alpha=1$; $N_i=h_i/(h_i+h_o)$; $\text{SHGC}\approx0.87,\text{SC}$.

![[ac-load-04-envelope-solar-fenestration.webp|420]]
*Opaque wall sol-air/CLTD conduction and glazed fenestration solar plus conductive energy balance (Arora 3e Figs. 17.13, 18.5).*

**Internal, infiltration, and air loads** $$Q_{\text{lights}}=W_{\text{lamp}}F_{ul}F_{sa}\text{CLF},\qquad \Delta Q_m=P_{\text{shaft}}\left(\frac{1}{\eta_1}-\frac{1}{\eta_2}\right)$$

- $F_{sa}=1.00$ (LED/incandescent) or $1.20$ (ASHRAE) to $1.25$ (Arora) for magnetic fluorescent ballasts. Motor+load inside: $Q_m=(P_{\text{shaft}}/\eta_m)F_{um}F_{lm}$; motor outside, load inside: $P_{\text{shaft}}F_{um}F_{lm}$; motor inside, load outside: $P_{\text{shaft}}[(1-\eta_m)/\eta_m]F_{um}F_{lm}$. Occupants ($24\ ^\circ\text{C}$, Arora Table 19.1): $115\text{ W}$ rest ($75\text{ S}/40\text{ L}$), $140\text{ W}$ office ($80\text{ S}/60\text{ L}$).

![[ac-load-07-draw-vs-blow-through.webp|420]]
*Draw-through vs. blow-through fan heat placement and three electric motor location cases (Arora 3e Sec. 19.2.3, 19.3.2).*

- Infiltration: $\dot{V}_{\text{inf}}=\text{ACH}\cdot V/3600\text{ m}^3/\text{s}$ ($\text{ACH}=60,Q_{\text{cfm}}/V_{\text{ft}^3}$); blower door $Q=C(\Delta P)^n$ ($n\approx0.65$); wind $\Delta p=0.00047,C_{\text{km/h}}^2\text{ cm H}_2\text{O}$. $$Q_s=1.21,\dot{V}_{\text{m}^3/\text{s}}\Delta t=0.0204,(\text{cmm})\Delta t\text{ kW}\quad(\text{IP: }1.08,\text{cfm},\Delta t\text{ Btu/h})$$ $$Q_L=3000,\dot{V}_{\text{m}^3/\text{s}}\Delta W=50,(\text{cmm})\Delta W\text{ kW}\quad(\text{IP: }4840,\text{cfm},\Delta W\text{ Btu/h})$$

**Applied load psychrometrics and coil sizing** $$\text{ERSH}=\text{RSH}+(\text{OASH})(\text{BF}),\quad \text{ERLH}=\text{RLH}+(\text{OALH})(\text{BF}),\quad \text{ESHF}=\frac{\text{ERSH}}{\text{ERSH}+\text{ERLH}}$$ $$\text{GTH}=\text{TSH}+\text{TLH}=\text{RSH}+\text{RLH}+\text{OASH}+\text{OALH}+Q_{\text{after-room}},\quad \text{GSHF}=\frac{\text{TSH}}{\text{GTH}}$$ $$\text{cmm}_d=\frac{\text{ERSH}_{\text{W}}}{20.4(t_i-t_{\text{ADP}})(1-\text{BF})}=\frac{\text{RSH}_{\text{W}}}{20.4(t_i-t_s)},\qquad \text{TR}=\frac{\text{GTH}_{\text{kW}}}{3.517}$$

![[ac-load-05-ershf-gshf-psychrometric.webp|420]]
*Psychrometric chart lines for RSHF (2 to i), ESHF (ADP to i), and GSHF (1 to 2 to ADP) with BF geometry (Arora 3e Fig. 19.2).*

**Winter heating and annual energy** $$Q_{\text{heat}}=\sum UA(t_i-t_o)+F_2 P(t_i-t_o)+\dot{m}_{\text{inf}}c_p(t_i-t_o)$$ $$E_{\text{fuel}}=\frac{Q_d}{\Delta t_d}\cdot\frac{24,\text{HDD},C_D}{\eta_f},\quad P_{\text{W}}=\frac{Q_{\text{Btu/h}}}{\text{SEER}},\quad \text{COP}=\frac{\text{EER}}{3.412},\quad \frac{\text{kW}}{\text{TR}}=\frac{12.0}{\text{EER}}$$

- $P$: exposed slab perimeter; $F_2$: slab-edge coefficient ($0.8$ to $1.4\text{ W/(m}\cdot\text{K)}$); $\text{HDD}$ base $18.3\ ^\circ\text{C}$ ($65\ ^\circ\text{F}$); $C_D=0.6$ to $0.8$.

## 3. Worked answers

**1. Comfort units, PSME air speed, and classroom AC**

- Given: $0.6\text{ clo}$, $1.2\text{ met}$, $A_D=1.8\text{ m}^2$, $V=0.10\text{ m/s}$; $40$ students ($115\text{ W}$), ten $40\text{ W}$ fluorescent tubes ($F_{sa}=1.25$), $Q_{\text{env}}=3.20\text{ kW}$, $5.0\text{ kW}$ units.
- $R_{cl}=(0.6)(0.155)=\boxed{0.0930\text{ m}^2\cdot\text{K/W}}$; $M=(1.2)(58.2)(1.8)=\boxed{125.7\text{ W}}$
- $V=(0.10\text{ m/s})(60\text{ s/min})=\boxed{6.0\text{ m/min}}$ (meets PSME $4.6$ to $7.6\text{ m/min}$)
- $Q_{\text{tot}}=40(0.115)+10(0.040)(1.25)+3.20=8.30\text{ kW}$; $N=8.30/5.0=1.66\implies\boxed{2\text{ units}}$

**2. ASHRAE 62.1 outdoor air, $\text{CO}_2$, and PSME openings**

- Given: $A_z=2000\text{ ft}^2$ ($185.81\text{ m}^2$), $P_z=100$, $E_z=1.0$, $R_p=5$, $R_a=0.06$, $N_p=0.0052\text{ L/s}$, $C_o=400\text{ ppm}$.
- $V_{bz}=5(100)+0.06(2000)=\boxed{620\text{ cfm}}=(620)(0.47195)=\boxed{292.6\text{ L/s}}$
- $C_s=400+(100\times0.0052\times10^6)/292.6=\boxed{2177\text{ ppm}}$ ($0.218\%$)
- $A_{\text{ext}}=0.04(185.81)=\boxed{7.43\text{ m}^2}$; $A_{\text{int}}=0.08(185.81)=\boxed{14.86\text{ m}^2}$

**3. Sol-air, CLTD wall conduction, and west glass**

- Given: $t_i=24.0\ ^\circ\text{C}$, $t_o=35.0\ ^\circ\text{C}$, $\text{DR}=9.0\ ^\circ\text{C}$; wall $48.0\text{ m}^2$, $\alpha=0.85$, $I_t=600\text{ W/m}^2$, $h_o=23$, $h_i=7$, $100\text{ mm}$ brick ($k=1.32$), $200\text{ mm}$ block ($k=1.73$), $12.5\text{ mm}$ plaster ($k=8.65$), $\text{CLTD}=14.0\ ^\circ\text{C}$; glass $16.0\text{ m}^2$, $U_g=3.2$, $\text{SC}=0.55$, $\text{SHGF}=680\text{ W/m}^2$, $\text{CLF}=0.82$.
- $t_e=35.0+(0.85)(600)/23=\boxed{57.17\ ^\circ\text{C}}$
- $R=1/23+0.10/1.32+0.20/1.73+0.0125/8.65+1/7=0.3791\implies U=2.638\text{ W/(m}^2\cdot\text{K)}$
- $t_{om}=35.0-9.0/2=30.50\ ^\circ\text{C}$; $\text{CLTD}_{\text{corr}}=14.0+(25.5-24.0)+(30.50-29.4)=16.60\ ^\circ\text{C}$
- $Q_{\text{wall}}=(2.638)(48.0)(16.60)=2102\text{ W}=\boxed{2.102\text{ kW}}$
- $Q_{\text{glass}}=16.0(680)(0.55)(0.82)+3.2(16.0)(35.0-24.0)=4907+563=\boxed{5.470\text{ kW}}$

**4. Internal gains, motor upgrade, and blower-door ACH**

- Given: $60$ workers ($80\text{ S}/60\text{ L}$ W), $6000\text{ W}$ fluorescent ($F_{sa}=1.25$); $75\text{ hp}$ motor $\eta_1=0.910\to\eta_2=0.954$; room $40\times50\times8\text{ ft}$, $C=110.2$, $n=0.65$, $\Delta P=5.6\text{ Pa}$.
- $Q_{\text{sens}}=60(0.080)+6.0(1.25)=\boxed{12.30\text{ kW}}$; $Q_{\text{lat}}=60(0.060)=\boxed{3.60\text{ kW}}$
- $\Delta Q_m=(75\times0.7457\text{ kW})(1/0.910-1/0.954)=\boxed{2.84\text{ kW}}$
- $Q_{\text{inf}}=110.2(5.6)^{0.65}=\boxed{337.7\text{ cfm}}$; $\text{ACH}=60(337.7)/16{,}000=\boxed{1.27\text{ h}^{-1}}$

**5. Full office cooling load (Arora 3e Ex. 19.1)**

- Given: $t_o=43\ ^\circ\text{C}$, $W_o=0.016$; $t_i=25\ ^\circ\text{C}$, $W_i=0.010$ ($\Delta t=18\ ^\circ\text{C}$, $\Delta W=0.006$); $\text{OA}=28.0\text{ cmm}$, $\text{BF}=0.15$, $t_{\text{ADP}}=12.0\ ^\circ\text{C}$; subtotals $\text{RSH}=92{,}517\text{ W}$[^1][^2] ($+5\%$ safety, $+6\%$ duct/fan), $\text{RLH}=11{,}440\text{ W}$ ($+5\%$ safety, $+0.5\%$ leakage).
- $\text{RSH}=(92{,}517)(1.05)(1.06)=\boxed{102{,}972\text{ W}}$; $\text{RLH}=(11{,}440)(1.05)(1.005)=\boxed{12{,}072\text{ W}}$
- $\text{OASH}=(28.0)(18)(20.4)=10{,}282\text{ W}$; $\text{OALH}=(28.0)(0.006)(50{,}000)=8{,}400\text{ W}$
- $\text{ERSH}=102{,}972+10{,}282(0.15)=\boxed{104{,}514\text{ W}}$; $\text{ERLH}=12{,}072+8{,}400(0.15)=\boxed{13{,}332\text{ W}}$
- $\text{ESHF}=104{,}514/(104{,}514+13{,}332)=\boxed{0.887}$
- $\text{GTH}=102{,}972+12{,}072+10{,}282+8{,}400=133{,}725\text{ W}=133.73\text{ kW}=\boxed{38.0\text{ TR}}$
- $\text{cmm}_d=104{,}514/[20.4(25.0-12.0)(0.85)]=\boxed{463.6\text{ cmm}}$ ($7.73\text{ m}^3/\text{s}$), $t_s=\boxed{14.11\ ^\circ\text{C}}$

**6. Winter heating, degree-days, and SEER**

- Given: (a) $\Delta t=21-(-5)=26\text{ K}$, walls $128\text{ m}^2$ ($U=0.45$), glass $32\text{ m}^2$ ($U=2.40$), roof $150\text{ m}^2$ ($U=0.30$), slab $P=50\text{ m}$ ($F_2=0.95$), $V=480\text{ m}^3$ at $0.60\text{ ACH}$; (b) $Q_d=200{,}000\text{ Btu/h}$, $\Delta t_d=70\ ^\circ\text{F}$, $\text{HDD}=4772$, $C_D=0.77$, $\eta_f=0.80$, oil $140{,}000\text{ Btu/gal}$ at $\text{USD }3.50/\text{gal}$; (c) $\text{SEER}=13$, $8000\text{ Btu/h}$, $8\text{ h/day}$, $140\text{ days/yr}$, $\text{USD }0.24/\text{kWh}$.
- $Q_{\text{env}}=[0.45(128)+2.40(32)+0.30(150)+0.95(50)](http://26)=5899.4\text{ W}$
- $Q_{\text{inf}}=(1.20)(1006)(0.60\times480/3600)(26)=2511.0\text{ W}\implies Q_{\text{heat}}=8410.4\text{ W}=\boxed{8.41\text{ kW}}$
- $E_{\text{fuel}}=(200{,}000/70)(24\times4772\times0.77/0.80)=3.1495\times10^8\text{ Btu}\implies 2250\text{ gal}\implies\boxed{\text{USD }7{,}874}$
- $P_{\text{elec}}=8000/13=0.6154\text{ kW}\implies E_{\text{ann}}=0.6154(8)(140)=\boxed{689.2\text{ kWh/yr}}$, $\boxed{\text{USD }0.15/\text{h}}$

## 4. Traps

- **Heat gain vs. cooling load vs. coil load:** Radiative sensible heat lags 1 to 3 h in thermal mass; convective and latent gains are immediate. GTH always exceeds space cooling load when OA, return-duct, or blow-through fan heat is present.
- **Supply airflow uses RSH/ERSH, never GTH:** Supply air absorbs room load only; OA cooled directly at the coil does not set room supply airflow.
- **Draw-through vs. blow-through fan:** Draw-through (downstream) adds to RSH; blow-through (upstream) adds only to GTH.
- **CLTD temperature correction:** Use outdoor mean daily temperature $t_{om}=t_o-\text{DR}/2$, not peak $t_o$, against $29.4\ ^\circ\text{C}$ ($85\ ^\circ\text{F}$).
- **ASHRAE 62.1 area term and ballast factor:** Include $R_a A_z$ with $R_p P_z$. Magnetic fluorescent ballasts add $20\%$ (ASHRAE) to $25\%$ (Arora) above lamp watts.
- **Motor upgrade savings:** Compute $P_{\text{shaft}}(1/\eta_1-1/\eta_2)$, never $P_{\text{shaft}}(\eta_2-\eta_1)$.
- **Unit slips:** In $Q_L=4840,\text{cfm},\Delta W$, $\Delta W$ is in $\text{lb/lb}$ (divide grains/lb by $7000$, or use $0.68,\text{cfm},\Delta W_{\text{gr}}$). PSME comfort velocity is $4.6$ to $7.6\text{ m/min}$ ($4570$ to $7620\text{ mm/min}$), not $\text{m/s}$.
- **Winter heating and Degree-Days:** Slab-on-grade loss uses exposed perimeter $P$ ($F_2 P\Delta t$), not floor area $A$. Take zero solar or occupant credit for peak winter sizing, and always include $24\text{ h/day}$ in $E_{\text{fuel}}$.

[^1]: Arora 3e Ex. 19.1 (p. 631) lists wall resistances summing to $0.3791\text{ m}^2\cdot\text{K/W}$ ($U=2.64$) but prints and carries $U=3.5\text{ W/(m}^2\cdot\text{K)}$ into Table 19.5; Example 5 retains $3.5$ to reconcile with the printed table.

[^2]: Arora 3e (p. 632) finds partition area $133\text{ m}^2$ but enters $136\text{ m}^2$ in Table 19.5 (Subtotal RSH $=92{,}690\text{ W}$, GTH $=133{,}635\text{ W}=38.0\text{ TR}$); exact $133\text{ m}^2$ gives $92{,}517\text{ W}$ and $133{,}725\text{ W}$ ($38.02\text{ TR}$).
