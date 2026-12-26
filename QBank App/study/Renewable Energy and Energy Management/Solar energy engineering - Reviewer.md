---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Solar energy engineering"
drill: re-solar-energy-engineering
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - solar-energy-engineering
  - reviewer
---
# Solar energy engineering - Reviewer

> [!abstract] What this lesson asks for
> - Compute extraterrestrial irradiance, Air Mass ($\text{AM}$), and $\text{GHI}$, and distinguish pyranometers from pyrheliometers.
> - Solve Earth-Sun angles, day length, and tilted-surface irradiance ($G_T$) via the Liu-Jordan model.
> - Compute PV Fill Factor ($\text{FF}$), STC efficiency, NOCT cell temperature ($T_c$), and derated DC power ($P_{\text{op}}$).
> - Size PV strings ($N_{s,\min}$, $N_{s,\max}$) using cold $V_{oc}$ and hot $V_{mp}$, and compute IEC 61724 yields, $\text{PR}$, and capacity factor.
> - Analyze flat-plate and evacuated-tube collectors with the Hottel-Whillier-Bliss (HWB) equation and stagnation temperature ($T_{\text{stag}}$).
> - Compute CSP receiver efficiency ($\eta_{\text{rec}}$), aperture area ($A_a$), and molten-salt TES mass ($m_{\text{salt}}$).

Full treatment, derivations, and expanded steps: [[Solar energy engineering]].

## 1. Terms

- **Solar constant ($G_{sc}$):** Extraterrestrial irradiance normal to the sun at mean Earth-Sun distance; $1{,}367\ \text{W/m}^2$ (WMO / *Duffie & Beckman*).[^solar-constant]
- **Irradiance vs. irradiation:** Irradiance ($G$, $\text{W/m}^2$) is instantaneous power per unit area; irradiation ($H$, $\text{kWh/m}^2$) is irradiance integrated over time.
- **Air Mass ($\text{AM}$) and STC:** Ratio of atmospheric beam path length to vertical zenith path. STC rates PV modules at $\text{AM1.5G}$ ($\theta_z=48.2^\circ$), $G_{\text{STC}}=1{,}000\ \text{W/m}^2$, and $T_c=25{}^\circ\text{C}$.
- **Peak Sun Hours ($\text{PSH}$):** Equivalent hours per day at $1\ \text{kW/m}^2$ matching daily irradiation; Philippine GHI averages $4.5$ to $5.5\ \text{kWh/m}^2\cdot\text{day}$.
- **Irradiance streams:** **DNI ($G_{bn}$)** is unscattered normal beam; **DHI ($G_d$)** is scattered horizontal sky light; **GHI ($G$)** is total horizontal flux; ground reflection scales with **albedo ($\rho_g \approx 0.20$)**.
- **Pyranometer vs. pyrheliometer:** A **pyranometer** ($180^\circ$ hemispherical glass dome) measures $\text{GHI}$ (or $\text{DHI}$ with a shadow ring); a **pyrheliometer** ($\sim 5^\circ$ tracking collimator tube) measures $\text{DNI}$ only.
- **Earth-Sun angles:** **Latitude ($\phi$)** is north ($+$) or south ($-$) of the equator; **declination ($\delta$)** varies from $-23.45^\circ$ (Dec 21) to $+23.45^\circ$ (Jun 21); **hour angle ($\omega$)** is $15^\circ/\text{h}$ from solar noon (morning negative); **altitude ($\alpha_s$)** and **zenith ($\theta_z = 90^\circ - \alpha_s$)** locate sun height.
- **PV $p$-$n$ junction and Shockley-Queisser limit:** Photons with $E \ge E_g$ ($1.12\ \text{eV}$, $\lambda_{\max} \approx 1{,}107\ \text{nm}$ for Si) generate electron-hole pairs ($0.6$ to $0.7\ \text{V/cell}$); excess energy becomes heat (thermalization). Single-junction Si ceiling is $33.7\%$.
- **Bypass diodes and MPPT:** Bypass diodes route current around shaded cells to prevent hot spots. **MPPT** holds operation at $(V_{mp}, I_{mp})$ via Perturb & Observe or Incremental Conductance ($dI/dV = -I/V$).
- **PV architectures and RA 9513:** **Grid-tied** systems export surplus power ($\le 100\ \text{kW}$ under RA 9513 Net Metering) and require *IEEE 1547* **anti-islanding** (shutdown within $2\ \text{s}$ of an outage). **Off-grid** systems use batteries ($2$ to $4$ days autonomy); **hybrid** systems combine both.

![[re-sol-04-pv-system-string-architecture.webp|420]]
*Grid-tied commercial PV layout with series-parallel strings, DC protection, MPPT inverter, and RA 9513 bi-directional net meter.*

- **FPC vs. ETC collectors:** Glazed flat-plate collectors (FPC, selective $\alpha \approx 0.92$ to $0.95$, $\varepsilon \approx 0.08$ to $0.15$) excel at low $\Delta T$ ($T_{f,i}-T_a < 25{}^\circ\text{C}$). Evacuated-tube collectors (ETC, vacuum $<10^{-3}\ \text{Pa}$) suppress convection and outperform FPCs above $70{}^\circ\text{C}$.
- **CSP architectures:** High-DNI ($\ge 2{,}000\ \text{kWh/m}^2\cdot\text{yr}$) concentrating mirror plants:

| CSP Type | Focus / Tracking | Typical $C$ | Temp. (${}^\circ\text{C}$) | Cycle / Fluid |
|---|---|---|---|---|
| **Parabolic Trough** | Line, 1-axis | $30$ to $80$ | $350$ to $400$ | Thermal oil / Rankine |
| **Linear Fresnel** | Line, 1-axis strips | $25$ to $60$ | $250$ to $390$ | Direct steam or oil / Rankine |
| **Solar Power Tower** | Point, 2-axis heliostats | $300$ to $1{,}500$ | $565$ | Molten salt / Rankine |
| **Dish-Stirling** | Point, 2-axis dish | $600$ to $2{,}000$ | $650$ to $800$ | $\text{H}_2/\text{He}$ Stirling (no central TES) |

## 2. Formulas

### Radiation and solar geometry

$$G_{on}=G_{sc}\left[1+0.033\cos\left(\frac{360\,n}{365}\right)\right], \qquad \text{AM}=\frac{1}{\cos\theta_z}\ (\theta_z\le 70^\circ), \qquad \text{GHI}=\text{DNI}\cos\theta_z+\text{DHI}$$

![[re-sol-01-air-mass-radiation-components.webp|420]]
*Air Mass path geometry ($\text{AM}=1.0$ vs. $\text{AM1.5}$) and beam, diffuse, and reflected components on a tilted plane.*

$$\delta=23.45^\circ\sin\left[\frac{360(284+n)}{365}\right], \qquad \omega=15^\circ(\text{ST}-12)$$

$$\sin\alpha_s=\cos\theta_z=\sin\phi\sin\delta+\cos\phi\cos\delta\cos\omega, \qquad \cos\omega_s=-\tan\phi\tan\delta, \qquad N=\frac{2}{15}\omega_s$$

For a due-south collector ($\gamma=0^\circ$) tilted at $\beta$ (Philippine fixed tilt: $\beta \approx 0.8\phi$ to $\phi$, minimum $10^\circ$ to $15^\circ$):

$$\cos\theta=\sin(\phi-\beta)\sin\delta+\cos(\phi-\beta)\cos\delta\cos\omega, \qquad R_b=\frac{\cos\theta}{\cos\theta_z}$$

$$G_T=G_b R_b+G_d\left(\frac{1+\cos\beta}{2}\right)+G\rho_g\left(\frac{1-\cos\beta}{2}\right)$$

where $n=1$ to $365$, $\text{ST}$ and $N$ are in $\text{h}$, $G_b=\text{DNI}\cos\theta_z$, $G_d=\text{DHI}$, and $G=\text{GHI}$ ($\text{W/m}^2$).

![[re-sol-02-solar-geometry-sun-path.webp|420]]
*Solar altitude paths for Cabanatuan City ($\phi=15.5^\circ\text{N}$) and seasonal beam tilt factor $R_b$ versus tilt angle $\beta$.*

### Photovoltaics, string sizing, and IEC 61724

$$\text{FF}=\frac{V_{mp}I_{mp}}{V_{oc}I_{sc}}, \qquad \eta_{\text{PV}}=\frac{P_{mp}}{G_T A_m}, \qquad T_c=T_a+\left(\frac{\text{NOCT}-20}{800}\right)G_T$$

$$P_{\text{op}}=P_{mp,\text{STC}}\left(\frac{G_T}{1{,}000}\right)\left[1+\gamma_P(T_c-25)\right]$$

![[re-sol-03-pv-iv-pv-curves.webp|420]]
*I-V and P-V curves of a $550\ \text{W}_p$ mono-Si module across irradiance levels (left) and cell temperatures (right).*

$$V_{oc,\text{cold}}=V_{oc,\text{STC}}[1+\beta_{V_{oc}}(T_{c,\min}-25)], \qquad N_{s,\max}=\left\lfloor\frac{V_{\max,\text{inv}}}{V_{oc,\text{cold}}}\right\rfloor$$

$$V_{mp,\text{hot}}=V_{mp,\text{STC}}[1+\beta_{V_{mp}}(T_{c,\max}-25)], \qquad N_{s,\min}=\left\lceil\frac{V_{\text{MPPT},\min}}{V_{mp,\text{hot}}}\right\rceil$$

$$Y_r=\frac{H_{\text{POA}}}{G_{\text{STC}}}, \qquad Y_f=\frac{E_{\text{AC}}}{P_{\text{DC,rated}}}, \qquad \text{PR}=\frac{Y_f}{Y_r}, \qquad \text{CF}_{\text{DC}}=\frac{Y_f}{8{,}760}, \qquad \text{CF}_{\text{AC}}=\frac{E_{\text{AC}}}{P_{\text{AC,rated}}\times 8{,}760}$$

where $A_m$ is module area ($\text{m}^2$), $\gamma_P$ is negative ($/{}^\circ\text{C}$), target $\text{DC/AC}=1.10$ to $1.30$, and Philippine $\text{PR}=0.75$ to $0.85$.

### Solar thermal (HWB) and CSP

$$Q_u=A_c F_R[G_T(\tau\alpha)-U_L(T_{f,i}-T_a)]=\dot{m}c_p(T_{f,o}-T_{f,i})$$

$$\eta_c=F_R(\tau\alpha)-F_R U_L\left(\frac{T_{f,i}-T_a}{G_T}\right), \qquad T_{\text{stag}}=T_a+\frac{F_R(\tau\alpha)}{F_R U_L}G_T$$

![[re-sol-05-hwb-collector-efficiency.webp|420]]
*Glazed flat-plate heat-loss paths (left) and HWB efficiency lines for flat-plate vs. evacuated-tube collectors (right).*

$$C=\frac{A_a}{A_r}, \qquad \eta_{\text{rec}}=\eta_{\text{opt}}-\frac{U_L(T_r-T_a)+\varepsilon\sigma(T_r^4-T_a^4)}{C G_{bn}}$$

$$A_a=\frac{P_e/\eta_{\text{pb}}}{G_{bn}\eta_{\text{rec}}}, \qquad m_{\text{salt}}=\frac{E_{\text{th,TES}}}{c_{p,\text{salt}}(T_{\text{hot}}-T_{\text{cold}})}$$

where $T_r,T_a$ are in **kelvin**, $\sigma=5.67\times 10^{-8}\ \text{W/m}^2\cdot\text{K}^4$, $U_L$ in $\text{W/m}^2\cdot\text{K}$, and nitrate salt $c_{p,\text{salt}}\approx 1.50\ \text{kJ/kg}\cdot\text{K}$.

![[re-sol-06-csp-efficiency-vs-temperature.webp|420]]
*CSP trade-off between receiver and power-block efficiency (left) and net solar-to-electric peaks for trough vs. tower (right).*

## 3. Worked answers

### 1. Extraterrestrial irradiance, Air Mass, and GHI
Given: $n=105$, $\theta_z=35.0^\circ$, $\text{DNI}=780\ \text{W/m}^2$, $\text{DHI}=145\ \text{W/m}^2$, $G_{sc}=1{,}367\ \text{W/m}^2$.
$G_{on}=1{,}367\left[1+0.033\cos\left(\frac{360\times 105}{365}\right)\right]=\boxed{1{,}356.4\ \text{W/m}^2}$
$\text{AM}=\frac{1}{\cos 35.0^\circ}=\boxed{1.22}$
$\text{GHI}=(780\ \text{W/m}^2)\cos 35.0^\circ+145\ \text{W/m}^2=\boxed{783.9\ \text{W/m}^2}$

### 2. Solar geometry and tilted irradiance
Given: $\phi=15.5^\circ\text{N}$, $\gamma=0^\circ$, $\beta=15.0^\circ$, $n=355$, $\text{ST}=10.0\ \text{h}$, $G_b=520\ \text{W/m}^2$, $G_d=130\ \text{W/m}^2$, $G=650\ \text{W/m}^2$, $\rho_g=0.20$.
$\delta=23.45^\circ\sin\left[\frac{360(284+355)}{365}\right]=\boxed{-23.45^\circ}, \quad \omega=15^\circ(10.0-12.0)=-30.0^\circ$
$\sin\alpha_s=\cos\theta_z=\sin 15.5^\circ\sin(-23.45^\circ)+\cos 15.5^\circ\cos(-23.45^\circ)\cos(-30.0^\circ)=0.65926$
$\alpha_s=\boxed{41.24^\circ}, \quad \theta_z=90^\circ-41.24^\circ=\boxed{48.76^\circ}$
$\omega_s=\arccos[-\tan 15.5^\circ\tan(-23.45^\circ)]=83.09^\circ \Rightarrow N=\frac{2}{15}(83.09^\circ)=\boxed{11.08\ \text{h}}$
$\cos\theta=\sin 0.5^\circ\sin(-23.45^\circ)+\cos 0.5^\circ\cos(-23.45^\circ)\cos(-30.0^\circ)=0.79100 \Rightarrow \theta=\boxed{37.72^\circ}$
$R_b=\frac{0.79100}{0.65926}=\boxed{1.200}$
$G_T=(520)(1.1998)+(130)\frac{1+\cos 15^\circ}{2}+(650)(0.20)\frac{1-\cos 15^\circ}{2}=623.9+127.8+2.2=\boxed{753.9\ \text{W/m}^2}$

### 3. PV Fill Factor, STC efficiency, and NOCT derating
Given: $A_m=2.278\times 1.134=2.5833\ \text{m}^2$, $V_{oc}=49.8\ \text{V}$, $I_{sc}=13.98\ \text{A}$, $V_{mp}=41.9\ \text{V}$, $I_{mp}=13.13\ \text{A}$, $\text{NOCT}=45.0{}^\circ\text{C}$, $\gamma_P=-0.35\%/{}^\circ\text{C}$, $G_T=900\ \text{W/m}^2$, $T_a=35.0{}^\circ\text{C}$.
$P_{mp,\text{STC}}=(41.9\ \text{V})(13.13\ \text{A})=\boxed{550.15\ \text{W}}, \quad \text{FF}=\frac{550.15}{(49.8)(13.98)}=\boxed{0.790}$
$\eta_{\text{STC}}=\frac{550.15\ \text{W}}{(1{,}000\ \text{W/m}^2)(2.5833\ \text{m}^2)}=\boxed{21.30\%}$
$T_c=35.0{}^\circ\text{C}+\left(\frac{45.0-20}{800}\right)(900\ \text{W/m}^2)=\boxed{63.13{}^\circ\text{C}}$
$P_{\text{op}}=(550.15\ \text{W})\left(\frac{900}{1{,}000}\right)[1+(-0.0035)(63.125-25)]=\boxed{429.1\ \text{W}}$
$\eta_{\text{op}}=\frac{429.1\ \text{W}}{(900\ \text{W/m}^2)(2.5833\ \text{m}^2)}=\boxed{18.45\%}$

### 4. PV string sizing and annual AC yield
Given: $60.0\ \text{kW}_{\text{AC}}$ inverter ($V_{\max,\text{inv}}=1{,}000\ \text{V}$, MPPT $200$ to $850\ \text{V}$), $550.15\ \text{W}_p$ module ($\beta_{V_{oc}}=-0.27\%/{}^\circ\text{C}$, $\beta_{V_{mp}}=-0.34\%/{}^\circ\text{C}$), $T_{c,\min}=15{}^\circ\text{C}$, $T_{c,\max}=70{}^\circ\text{C}$, $8\times 15$ array ($120$ modules), $H_{\text{POA}}=1{,}850\ \text{kWh/m}^2\cdot\text{yr}$, $\text{PR}=0.80$.
$V_{oc,\text{cold}}=49.8[1-0.0027(15-25)]=51.14\ \text{V} \Rightarrow N_{s,\max}=\lfloor 1{,}000/51.14\rfloor=\boxed{19\ \text{modules}}$
$V_{mp,\text{hot}}=41.9[1-0.0034(70-25)]=35.49\ \text{V} \Rightarrow N_{s,\min}=\lceil 200/35.49\rceil=\boxed{6\ \text{modules}}$
$P_{\text{DC,rated}}=\frac{120\times 550.15\ \text{W}}{1{,}000}=66.02\ \text{kW}_p \Rightarrow \text{DC/AC}=\frac{66.02}{60.0}=\boxed{1.10}$
$Y_f=(1{,}850\ \text{h/yr})(0.80)=1{,}480\ \text{kWh/kW}_p\cdot\text{yr} \Rightarrow E_{\text{AC}}=(66.02)(1{,}480)=\boxed{97.71\ \text{MWh/yr}}$
$\text{CF}_{\text{DC}}=\frac{1{,}480}{8{,}760}=\boxed{16.89\%}, \quad \text{CF}_{\text{AC}}=\frac{97{,}706}{60.0\times 8{,}760}=\boxed{18.59\%}$

### 5. Flat-plate vs. evacuated-tube collector (HWB)
Given: FPC $A_c=4.0\ \text{m}^2$, $F_R(\tau\alpha)=0.78$, $F_R U_L=4.5\ \text{W/m}^2\cdot\text{K}$, $G_T=850\ \text{W/m}^2$, $T_a=30.0{}^\circ\text{C}$, $T_{f,i}=50.0{}^\circ\text{C}$, $\dot{m}=0.060\ \text{kg/s}$, $c_p=4{,}187\ \text{J/kg}\cdot\text{K}$; compare at $85.0{}^\circ\text{C}$ vs. ETC ($0.72$, $1.6\ \text{W/m}^2\cdot\text{K}$).
$x=\frac{50.0-30.0}{850}=0.02353\ \text{m}^2\cdot\text{K/W} \Rightarrow \eta_c=0.78-(4.5)(0.02353)=\boxed{67.41\%}$
$Q_u=(0.6741)(4.0\ \text{m}^2)(850\ \text{W/m}^2)=\boxed{2.29\ \text{kW}}$
$T_{f,o}=50.0{}^\circ\text{C}+\frac{2{,}292\ \text{W}}{(0.060\ \text{kg/s})(4{,}187\ \text{J/kg}\cdot\text{K})}=\boxed{59.12{}^\circ\text{C}}$
$T_{\text{stag}}=30.0{}^\circ\text{C}+\frac{0.78}{4.5}(850\ \text{W/m}^2)=\boxed{177.3{}^\circ\text{C}}$
At $85.0{}^\circ\text{C}$ ($x=0.06471\ \text{m}^2\cdot\text{K/W}$): $\eta_{\text{FP}}=\boxed{48.88\%}$, $\eta_{\text{ET}}=\boxed{61.65\%}$

### 6. Parabolic trough CSP field and molten-salt TES
Given: $P_e=50.0\ \text{MW}_e$, $G_{bn}=850\ \text{W/m}^2$, $T_a=303.15\ \text{K}$, $C=65$, $\eta_{\text{opt}}=0.76$, $T_r=653.15\ \text{K}$, $U_L=12.0\ \text{W/m}^2\cdot\text{K}$, $\varepsilon=0.15$, $\eta_{\text{pb}}=0.380$; $8.0\ \text{h}$ TES ($c_p=1.50\ \text{kJ/kg}\cdot\text{K}$, $\Delta T=95\ \text{K}$, $\eta_{\text{TES}}=0.98$).
$q_{\text{loss}}=(12.0)(350.0)+(0.15)(5.67\times 10^{-8})(653.15^4-303.15^4)=4{,}200.0+1{,}476.0=5{,}676.0\ \text{W/m}^2$
$\eta_{\text{rec}}=0.76-\frac{5{,}676.0}{(65)(850)}=\boxed{65.73\%}, \quad \eta_{\text{overall}}=(0.6573)(0.380)=\boxed{24.98\%}$
$Q_{\text{th}}=\frac{50.0\ \text{MW}_e}{0.380}=131.58\ \text{MW}_{\text{th}} \Rightarrow A_a=\frac{131.58\times 10^6\ \text{W}}{(850\ \text{W/m}^2)(0.6573)}=\boxed{235{,}519\ \text{m}^2\ (23.55\ \text{ha})}$
$E_{\text{th,TES}}=\frac{(131.58\ \text{MW}_{\text{th}})(8.0\ \text{h})}{0.98}=1{,}074.1\ \text{MWh}_{\text{th}}=3{,}866.8\ \text{GJ}$
$m_{\text{salt}}=\frac{3{,}866.8\times 10^6\ \text{kJ}}{(1.50\ \text{kJ/kg}\cdot\text{K})(95\ \text{K})}=\boxed{27{,}136\ \text{tonnes}}$

## 4. Traps

1. **Irradiance vs. irradiation:** Irradiance ($\text{W/m}^2$) is power density; irradiation ($\text{kWh/m}^2$) is accumulated energy.
2. **Altitude vs. zenith in Air Mass:** Use $\text{AM}=1/\cos\theta_z=1/\sin\alpha_s$; keep degrees active and morning $\omega$ negative.
3. **Solar constant convention:** Modern texts use $1{,}367\ \text{W/m}^2$ (WMO) or $1{,}361\ \text{W/m}^2$ (SORCE); older Philippine reviewers (*Capote & Mandawe p. 565*) use $1{,}200\ \text{kcal/h}\cdot\text{m}^2=1{,}396\ \text{W/m}^2$.
4. **Pyranometer vs. pyrheliometer:** Pyranometers ($180^\circ$ dome) measure $\text{GHI}$; pyrheliometers ($\sim 5^\circ$ tube) measure $\text{DNI}$ only.
5. **PV temperature sign:** Hot cells drop $V_{oc}$ and net power ($-0.30\%$ to $-0.45\%/{}^\circ\text{C}$); convert $\gamma_P$ to decimal with its minus sign.
6. **NOCT vs. STC references:** NOCT uses $20{}^\circ\text{C}$ and $800\ \text{W/m}^2$; STC power derating uses $25{}^\circ\text{C}$ and $1{,}000\ \text{W/m}^2$.
7. **String sizing extremes and rounding:** Size $N_{s,\max}$ at coldest $T_{c,\min}$ and round **down** (floor); size $N_{s,\min}$ at hottest $T_{c,\max}$ and round **up** (ceiling).
8. **Anti-islanding:** Grid-tied inverters shut down during utility blackouts (*IEEE 1547*) without a hybrid battery and transfer switch.
9. **DC vs. AC capacity factor:** $\text{CF}_{\text{DC}}$ divides by $P_{\text{DC,rated}}$; $\text{CF}_{\text{AC}}$ divides by $P_{\text{AC,rated}}$.
10. **HWB energy units:** Match $Q_u$ in $\text{W}$ with $c_p=4{,}187\ \text{J/kg}\cdot\text{K}$, or $\text{kW}$ with $4.187\ \text{kJ/kg}\cdot\text{K}$.
11. **CSP DNI and concentration ratio:** Use $\text{DNI}$ ($G_{bn}$), never $\text{GHI}$, and divide receiver losses by $C G_{bn}$.
12. **Kelvin in radiation:** Convert $T_r$ and $T_a$ to kelvin ($+273.15$) before evaluating $T_r^4-T_a^4$.

[^solar-constant]: Satellite radiometry (SORCE/TIM) gives $1{,}361\ \text{W/m}^2$; WMO and *Duffie & Beckman* use $1{,}367\ \text{W/m}^2$; older Philippine board reviewers (*Capote & Mandawe p. 565*; *Agulan L9.0 PS p. 7*) cite $1{,}200\ \text{kcal/h}\cdot\text{m}^2=1{,}396\ \text{W/m}^2$.
