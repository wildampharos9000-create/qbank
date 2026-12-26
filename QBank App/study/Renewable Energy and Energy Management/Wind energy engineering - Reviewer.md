---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Wind energy engineering"
drill: re-wind-energy-engineering
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - wind-energy-engineering
  - reviewer
---
# Wind energy engineering - Reviewer

> [!abstract] What this lesson asks for
> - Correct air density for altitude and temperature, and extrapolate hub-height speed via Power Law and Log Law.
> - Classify IEC 61400-1 wind classes, Philippine monsoons, wind roses, and turbulence intensity.
> - Compute Weibull and Rayleigh wind power density, Energy Pattern Factor ($K_e$), and annual operating hours.
> - Apply 1D actuator disk theory for axial induction ($a$), Betz limit ($C_{p,\max}=16/27$), thrust ($C_T$), and electrical output.
> - Solve BEM velocity triangles ($\lambda$, $\lambda_r$, $\phi$, $\beta$) and elemental lift, drag, torque, and power.
> - Compare HAWT vs. VAWT, power curve regions (I to IV), pitch vs. stall control, DFIG vs. PMSG, binned AEP, LCOE, and Jensen wake losses.

Full treatment, derivations, and expanded steps: [[Wind energy engineering]].

## 1. Terms

- **Atmospheric boundary layer (ABL):** Lowest 200 m of air slowed by surface friction; above 1 km, pressure-gradient and Coriolis forces balance into geostrophic wind.
- **Philippine monsoons:** **Amihan** (NE, Nov to Apr) drives peak output in Ilocos Norte (Bangui, Burgos, Caparispisan, Pagudpud), Pililla, and northern Visayas. **Habagat** (SW, Jun to Oct) drives Guimaras, Aklan, and Mindoro, plus typhoon gusts that set structural survival ratings.
- **ISO / IEC standard air:** $P_0=101.325\ \text{kPa}$, $T_0=15{}^\circ\text{C}$ ($288.15\ \text{K}$), $\rho_0=1.225\ \text{kg/m}^3$. High tropical humidity ($80\%$ to $90\%$ RH at $30{}^\circ\text{C}$) cuts $\rho$ another $1.0\%$ to $1.5\%$.
- **Wind rose and turbulence intensity ($I$):** A wind rose maps frequency and energy across 12 or 16 compass sectors. $I=\sigma_V/\bar{V}$ over 10 min measures fatigue ($0.06$ to $0.10$ offshore; $0.16$ to $0.20+$ hilly onshore).
- **IEC 61400-1 classes (2019):** Class I ($V_{\text{ref}}=50.0$, $V_{\text{ave}}=10.0\ \text{m/s}$), II ($42.5/8.5$), III ($37.5/7.5$), and **Class T** ($57.0\ \text{m/s}$, typhoon design). Turbulence subclasses: A+ ($0.18$), A ($0.16$), B ($0.14$), C ($0.12$).
- **Weibull and Rayleigh models:** Weibull uses shape $k$ ($1.2$ to $1.6$ gusty; $2.5$ to $3.5$ steady) and scale $c$ ($\text{m/s}$); $k=2$ gives the **Rayleigh distribution**. Convexity of $V^3$ makes $\overline{V^3}>\bar{V}^3$ by factor $K_e$.
- **Actuator disk and Betz limit:** Frictionless 1D disk giving $V_2=(V_1+V_3)/2$ and maximum aerodynamic $C_{p,\max}=16/27\approx 59.3\%$ at $a=1/3$ ($C_T=8/9$). **Glauert's limit** includes wake swirl, penalizing low-$\lambda$ rotors.
- **BEM and blade twist:** Strips $dr$ link airfoil lift/drag to annular momentum. As $\lambda_r=\omega r/V_1$ grows outward, inflow angle $\phi$ shrinks; blades twist to hold $\alpha=5^\circ$ to $8^\circ$ ($C_L/C_D=60$ to $120$).
- **Solidity ($\sigma$) and blade count:** Blade planform area over swept area. Multi-blade pumpers ($\sigma=0.5$ to $0.8$, $\lambda\approx 1$, $C_p=0.25$ to $0.30$) give high starting torque; Savonius drag rotors stay at $\lambda<1$, $C_p<0.20$; 3-blade HAWTs ($\sigma=0.03$ to $0.06$, $\lambda=6$ to $8$, $C_p=0.45$ to $0.50$) avoid 2-blade yaw imbalance and cap onshore tip speed at $70$ to $90\ \text{m/s}$ for noise ($P_{\text{noise}}\propto V_{\text{tip}}^5$) and erosion.
- **HAWT vs. VAWT:** HAWTs reach stronger aloft winds ($C_p=0.45$ to $0.50$, self-starting, $1$ to $15+\ \text{MW}$) but require yaw drives and nacelle crane access. VAWTs are omnidirectional with ground drivetrains but face higher shear, lower $C_p$ (Darrieus $0.35$ to $0.40$, non-self-starting; Savonius $0.12$ to $0.18$), and reversing cyclic fatigue.
- **Power curve and control:** Region I ($V<V_{\text{ci}}\approx 3$ to $4\ \text{m/s}$, $P=0$); Region II ($V_{\text{ci}}$ to $V_r\approx 11$ to $14\ \text{m/s}$, MPPT at $C_{p,\max}$, $P\propto V^3$); Region III ($V_r$ to $V_{\text{co}}\approx 25\ \text{m/s}$, constant $P_r$, $C_p\propto 1/V^3$); Region IV ($V>V_{\text{co}}$, feathered shutdown). **Active pitch-to-feather** lowers $\alpha$ to cut lift and thrust; **passive stall** fixes blades to separate flow at high wind (power droop, high thrust).
- **Drivetrains:** **Type 3 DFIG** pairs a 1:80 to 1:100 gearbox with a $25\%$ to $30\%$ partial-scale rotor converter ($2$ to $5\ \text{MW}$ onshore). **Type 4 direct-drive PMSG** omits the gearbox, coupling a multi-pole ring generator to a $100\%$ full-scale AC-DC-AC converter for offshore reliability.
- **Wakes and Philippine offshore siting:** Spacing is $5D$ to $8D$ downwind ($7D$ to $10D$ offshore) and $3D$ to $5D$ crosswind. Net AEP deducts $10\%$ to $18\%$ from Gross AEP (wake $5\%$ to $12\%$, availability $2\%$ to $4\%$, electrical $1.5\%$ to $3\%$, curtailment/fouling $1\%$ to $4\%$; RA 9513 grants WESM must-dispatch). Monopiles/jackets serve up to $50$ to $60\ \text{m}$ depth; deeper sites need floating platforms. DOE / World Bank (2022) estimates $178\ \text{GW}$ Philippine offshore potential ($18\ \text{GW}$ fixed, $160\ \text{GW}$ floating), all Class T.

## 2. Formulas

### Air density and vertical wind shear

$$\rho=\frac{P}{R_{\text{air}}T}, \qquad P(z_{\text{elev}})=101{,}325\left(1-\frac{0.0065\,z_{\text{elev}}}{288.15}\right)^{5.2558}$$

$$\frac{V(z)}{V(z_{\text{ref}})}=\left(\frac{z}{z_{\text{ref}}}\right)^\alpha \ (\text{Power Law}), \qquad \frac{V(z)}{V(z_{\text{ref}})}=\frac{\ln(z/z_0)}{\ln(z_{\text{ref}}/z_0)} \ (\text{Log Law})$$

- $R_{\text{air}}=287.05\ \text{J/(kg}\cdot\text{K)}$, $P$ ($\text{Pa}$), $T$ ($\text{K}$), $z,z_0$ ($\text{m}$). Open terrain default $\alpha=1/7\approx 0.143$; offshore $\alpha=0.10$, $z_0=0.0002\ \text{m}$; farmland $\alpha=0.14$ to $0.16$, $z_0=0.03$ to $0.05\ \text{m}$; forest $\alpha=0.25$ to $0.30$, $z_0=0.40$ to $1.00\ \text{m}$.
- Power density ratio: $(z/z_{\text{ref}})^{3\alpha}$. Turbulence intensity: $I=\sigma_V/\bar{V}$.

![[re-wind-01-wind-shear-profiles.webp|420]]
*Wind speed profile and cubic power density multiplier from 10 m to 140 m across offshore, grassland, and forest terrain (Masters 2e, Sec. 6.5).*

### Weibull and Rayleigh wind statistics

$$f(V)=\left(\frac{k}{c}\right)\left(\frac{V}{c}\right)^{k-1}\exp\!\left[-\left(\frac{V}{c}\right)^k\right], \qquad P(v\ge V)=1-F(V)=\exp\!\left[-\left(\frac{V}{c}\right)^k\right]$$

$$\bar{V}=c\,\Gamma\!\left(1+\frac{1}{k}\right), \qquad \frac{\bar{P}}{A}=\frac{1}{2}\rho c^3\Gamma\!\left(1+\frac{3}{k}\right), \qquad K_e=\frac{\overline{V^3}}{\bar{V}^3}=\frac{\Gamma(1+3/k)}{\left[\Gamma(1+1/k)\right]^3}$$

- Justus: $k\approx(\sigma_V/\bar{V})^{-1.086}$. Rayleigh ($k=2$): $c=\frac{2}{\sqrt{\pi}}\bar{V}\approx 1.1284\bar{V}$, $K_e=\frac{6}{\pi}\approx 1.910$, $(\bar{P}/A)_{\text{Ray}}=\frac{3}{\pi}\rho\bar{V}^3$.
- Annual hours in $[V_a,V_b]$: $h=8{,}760\left[e^{-(V_a/c)^k}-e^{-(V_b/c)^k}\right]$.

![[re-wind-02-weibull-rayleigh-pdf.webp|420]]
*Weibull PDF $f(V)$ and power spectrum $\frac{1}{2}\rho V^3 f(V)$ at $\bar{V}=8.0\ \text{m/s}$, showing peak flux above mean speed (Masters 2e, Sec. 6.7).*

### Actuator disk, Betz limit, and drivetrain

$$P_{\text{wind}}=\frac{1}{2}\rho A V_1^3, \qquad A=\frac{\pi D^2}{4}, \qquad P_{\text{elec}}=\frac{1}{2}\rho A V_1^3 C_p\eta_{\text{gb}}\eta_{\text{gen}}$$

$$a=\frac{V_1-V_2}{V_1}, \qquad V_2=V_1(1-a)=\frac{V_1+V_3}{2}, \qquad V_3=V_1(1-2a)$$

$$C_p=4a(1-a)^2, \qquad C_T=4a(1-a), \qquad T=\frac{1}{2}\rho A V_1^2 C_T$$

- Betz ($a=1/3$): $V_2=\frac{2}{3}V_1$, $V_3=\frac{1}{3}V_1$, $C_{p,\max}=16/27\approx 0.5926$, $C_T=8/9\approx 0.889$. Breaks down for $a>0.5$.

![[re-wind-03-actuator-disk-betz.webp|420]]
*1D actuator disk streamtube, pressure drop, and $C_p(a)$, $C_T(a)$ peaking at $a=1/3$ (Manwell 2e, Figs. 3.1 and 3.2).*

### Blade Element Momentum (BEM) and tip-speed ratio

$$\lambda=\frac{\omega R}{V_1}=\frac{\pi D N}{60\,V_1}, \qquad \lambda_r=\lambda\left(\frac{r}{R}\right), \qquad \omega=\frac{2\pi N}{60}$$

$$V_{\text{rel}}=\sqrt{[V_1(1-a)]^2+[\omega r(1+a')]^2}, \qquad \tan\phi=\frac{1-a}{\lambda_r(1+a')}, \qquad \alpha=\phi-\beta$$

$$L'=\frac{1}{2}\rho V_{\text{rel}}^2 c C_L, \qquad D'=\frac{1}{2}\rho V_{\text{rel}}^2 c C_D, \qquad F_T'=L'\sin\phi-D'\cos\phi, \qquad F_N'=L'\cos\phi+D'\sin\phi$$

- Elemental $B$-blade torque and power per unit span: $dQ/dr=BrF_T'$, $dP/dr=\omega(dQ/dr)$.

![[re-wind-04-bem-cp-lambda.webp|420]]
*BEM velocity and force triangle at radius $r$ alongside $C_p$-$\lambda$ rotor curves (Manwell 2e, Figs. 3.10 and 3.21).*

### Binned AEP, capacity factor, LCOE, and Jensen wake

$$\text{AEP}_{\text{gross}}=\sum_i P(V_i)h_i, \qquad \text{CF}=\frac{\text{AEP}}{8{,}760\,P_{\text{rated}}}, \qquad \text{EFLH}=8{,}760\,\text{CF}$$

$$\text{LCOE}=\frac{\text{CAPEX}\cdot\text{CRF}+\text{FOM}}{8{,}760\,\text{CF}}+\text{VOM}, \qquad \text{CRF}=\frac{i(1+i)^n}{(1+i)^n-1}$$

$$D_w(x)=D+2k_w x, \qquad \frac{V(x)}{V_0}=1-\frac{1-\sqrt{1-C_T}}{(1+2k_w x/D)^2}$$

- $k_w\approx 0.075$ onshore; $0.040$ to $0.050$ offshore. Katic multi-wake: $\delta_{\text{total}}=\sqrt{\sum\delta_j^2}$. Array efficiency: $\eta_{\text{array}}=E_{\text{farm}}/(N E_{\text{isolated}})$. Region II: $P_2/P_1=(1-\delta)^3$.

![[re-wind-05-power-curve-control.webp|420]]
*3.0 MW power curve across Regions I to IV comparing active pitch-to-feather with passive stall (Masters 2e, Sec. 6.8).*

![[re-wind-06-jensen-wake-layout.webp|420]]
*Jensen wake expansion and velocity/power recovery vs. $x/D$ at $C_T=0.80$ for onshore ($k_w=0.075$) vs. offshore ($k_w=0.040$) (Burton 2e, Sec. 2.7).*

## 3. Worked answers

### Example 1. Air density and wind shear
Given: $z_{\text{elev}}=600\ \text{m}$, $t=26{}^\circ\text{C}$, $V_1=5.8\ \text{m/s}$ at $z_1=10\ \text{m}$, $z_2=80\ \text{m}$, $\alpha=0.16$, $z_0=0.05\ \text{m}$.
- $P_{\text{site}}=101{,}325(1-0.0065\times 600/288.15)^{5.2558}=94{,}321.8\ \text{Pa}$
- $T_{\text{site}}=26+273.15=299.15\ \text{K}$
- $\rho_{\text{site}}=\frac{94{,}321.8\ \text{Pa}}{287.05\ \text{J/(kg}\cdot\text{K)}\times 299.15\ \text{K}}=\boxed{1.098\ \text{kg/m}^3}$ ($-10.33\%$ vs. $\rho_0$)
- $V_{2,\text{pow}}=(5.8\ \text{m/s})(80/10)^{0.16}=\boxed{8.09\ \text{m/s}}$
- $V_{2,\text{log}}=(5.8\ \text{m/s})\frac{\ln(80/0.05)}{\ln(10/0.05)}=\boxed{8.08\ \text{m/s}}$
- $\text{WPD}_{10}=\frac{1}{2}(1.0984\ \text{kg/m}^3)(5.8\ \text{m/s})^3=\boxed{107.2\ \text{W/m}^2}$
- $\text{WPD}_{80}=\frac{1}{2}(1.0984\ \text{kg/m}^3)(8.090\ \text{m/s})^3=\boxed{290.7\ \text{W/m}^2}$ ($2.71\times$)
- $\text{Error using }\rho_0=\frac{324.24-290.74}{290.74}=\boxed{+11.5\%}$

### Example 2. Weibull and Rayleigh power density and hours
Given: $\bar{V}=8.0\ \text{m/s}$, $\rho=1.18\ \text{kg/m}^3$, $V_{\text{ci}}=3.5$, $V_r=12.0$, $V_{\text{co}}=25.0\ \text{m/s}$; for $k=2.4$, $\Gamma(1+1/2.4)=0.88648$, $\Gamma(1+3/2.4)=1.13300$.
- $\text{WPD}_{\text{naive}}=\frac{1}{2}(1.18\ \text{kg/m}^3)(8.0\ \text{m/s})^3=\boxed{302.1\ \text{W/m}^2}$
- $c_{\text{Ray}}=\frac{2}{\sqrt{\pi}}(8.0\ \text{m/s})=\boxed{9.03\ \text{m/s}}$
- $K_{e,\text{Ray}}=6/\pi=\boxed{1.910}$
- $\text{WPD}_{\text{Ray}}=1.9099(302.08\ \text{W/m}^2)=\boxed{576.9\ \text{W/m}^2}$
- $h_{\text{op}}=8{,}760[e^{-(3.5/9.027)^2}-e^{-(25.0/9.027)^2}]=\boxed{7{,}533\ \text{h/yr}}$
- $c_w=8.0/0.88648=\boxed{9.02\ \text{m/s}}$
- $K_{e,w}=1.13300/0.88648^3=\boxed{1.626}$
- $\text{WPD}_w=\frac{1}{2}(1.18)(9.0244)^3(1.13300)=\boxed{491.3\ \text{W/m}^2}$
- $h_{V\ge 12}=8{,}760\exp[-(12.0/9.0244)^{2.4}]=\boxed{1{,}208\ \text{h/yr}}$

### Example 3. Actuator disk, Betz ceiling, and electrical output
Given: $D=90\ \text{m}$, $\rho=1.225\ \text{kg/m}^3$, $V_1=10.0\ \text{m/s}$; actual $C_p=0.46$, $a=0.25$, $\eta_{\text{gb}}=0.96$, $\eta_{\text{gen}}=0.95$.
- $A=\pi(90\ \text{m})^2/4=\boxed{6{,}362\ \text{m}^2}$
- $P_{\text{wind}}=\frac{1}{2}(1.225)(6{,}361.73)(10.0)^3=\boxed{3.897\ \text{MW}}$
- $V_2=\frac{2}{3}(10.0\ \text{m/s})=\boxed{6.67\ \text{m/s}}$
- $V_3=\frac{1}{3}(10.0\ \text{m/s})=\boxed{3.33\ \text{m/s}}$
- $P_{\text{Betz}}=\frac{16}{27}(3.8966\ \text{MW})=\boxed{2.309\ \text{MW}}$
- $T_{\text{Betz}}=\frac{1}{2}(1.225)(6{,}361.73)(10.0)^2(8/9)=\boxed{346.4\ \text{kN}}$
- $P_{\text{shaft}}=0.46(3.8966\ \text{MW})=\boxed{1.792\ \text{MW}}$
- $P_{\text{elec}}=1.7924(0.96)(0.95)=\boxed{1.635\ \text{MW}}$ ($\eta_{\text{overall}}=42.0\%$)
- $C_{T,\text{act}}=4(0.25)(0.75)=0.750$
- $T_{\text{act}}=\frac{1}{2}(1.225)(6{,}361.73)(10.0)^2(0.750)=\boxed{292.2\ \text{kN}}$

### Example 4. BEM velocity triangle and elemental forces
Given: $B=3$, $R=50\ \text{m}$, $r=35\ \text{m}$, $V_1=9.0\ \text{m/s}$, $\rho=1.225\ \text{kg/m}^3$, $N=13.5\ \text{rpm}$, $c=2.0\ \text{m}$, $a=0.30$, $a'=0.015$, $\alpha=6.0^\circ$, $C_L=1.15$, $C_D=0.018$.
- $\omega=2\pi(13.5)/60=\boxed{1.414\ \text{rad/s}}$
- $V_{\text{tip}}=(1.4137)(50\ \text{m})=\boxed{70.7\ \text{m/s}}$
- $\lambda=70.69/9.0=\boxed{7.85}$
- $\lambda_r=7.854(35/50)=\boxed{5.50}$
- $V_{\text{ax}}=9.0(1-0.30)=6.300\ \text{m/s}$
- $V_{\text{tan}}=(1.4137)(35)(1.015)=50.222\ \text{m/s}$
- $V_{\text{rel}}=\sqrt{6.300^2+50.222^2}=\boxed{50.6\ \text{m/s}}$
- $\phi=\arctan(6.300/50.222)=\boxed{7.15^\circ}$
- $\beta=7.15^\circ-6.00^\circ=\boxed{1.15^\circ}$
- $L'=\frac{1}{2}(1.225)(50.616)^2(2.0)(1.15)=\boxed{3{,}609\ \text{N/m}}$
- $D'=\frac{1}{2}(1.225)(50.616)^2(2.0)(0.018)=\boxed{56.5\ \text{N/m}}$
- $F_T'=3{,}609.2\sin 7.15^\circ-56.5\cos 7.15^\circ=\boxed{393.2\ \text{N/m}}$
- $F_N'=3{,}609.2\cos 7.15^\circ+56.5\sin 7.15^\circ=\boxed{3{,}588\ \text{N/m}}$
- $dQ/dr=3(35)(393.2)=\boxed{41.3\ \text{kN}\cdot\text{m/m}}$
- $dP/dr=(1.4137)(41.28)=\boxed{58.4\ \text{kW/m}}$

### Example 5. Binned AEP, capacity factor, and LCOE
Given: $P_r=3.0\ \text{MW}$; $(h_i,P_i)$: $(420,0)$, $(960,45)$, $(1620,260)$, $(1980,710)$, $(1650,1480)$, $(1120,2510)$, $(580,3000)$, $(390,3000)$, $(40,0)$ ($\text{h},\text{kW}$); $12\%$ loss; $\text{CAPEX}=\text{PHP }82{,}000/\text{kW}$, $\text{FOM}=\text{PHP }2{,}400/(\text{kW}\cdot\text{yr})$, $i=8\%$, $n=20\ \text{yr}$.
- $\text{AEP}_{\text{gross}}=\frac{960(45)+1620(260)+1980(710)+1650(1480)+1120(2510)+970(3000)}{1000}=\boxed{10{,}033\ \text{MWh/yr}}$
- $\text{CF}_{\text{gross}}=\frac{10{,}033.4}{(3.0)(8{,}760)}=\boxed{38.2\%}$
- $\text{EFLH}_{\text{gross}}=8{,}760(0.3818)=\boxed{3{,}344\ \text{h/yr}}$
- $\text{AEP}_{\text{net}}=10{,}033.4(0.88)=\boxed{8{,}829\ \text{MWh/yr}}$
- $\text{CF}_{\text{net}}=38.18\%(0.88)=\boxed{33.6\%}$
- $\text{EFLH}_{\text{net}}=8{,}760(0.3360)=\boxed{2{,}943\ \text{h/yr}}$
- $\text{CRF}=\frac{0.08(1.08)^{20}}{(1.08)^{20}-1}=0.10185\ \text{yr}^{-1}$
- $\text{LCOE}=\frac{82{,}000(0.10185)+2{,}400}{2{,}943.1}=\boxed{\text{PHP }3.65/\text{kWh}}$

### Example 6. Jensen wake deficit (onshore vs. offshore)
Given: $D=100\ \text{m}$, $x=600\ \text{m}$ ($6D$), $V_0=9.5\ \text{m/s}$, $C_T=0.80$, Region II ($P\propto V^3$).
- Onshore ($k_w=0.075$): $D_w=100+2(0.075)(600)=\boxed{190\ \text{m}}$
- $\delta_{\text{on}}=\frac{1-\sqrt{0.20}}{(1+0.90)^2}=0.1531$
- $V_{\text{on}}=9.5(1-0.1531)=\boxed{8.05\ \text{m/s}}$
- $P_2/P_1=(1-0.1531)^3=0.6074\implies\text{loss}=\boxed{39.3\%}$
- $\eta_{\text{array}}=(1+0.6074)/2=\boxed{80.4\%}$
- Offshore ($k_w=0.040$): $D_w=100+2(0.040)(600)=\boxed{148\ \text{m}}$
- $\delta_{\text{off}}=\frac{0.55279}{(1+0.48)^2}=0.2524$
- $V_{\text{off}}=9.5(1-0.2524)=\boxed{7.10\ \text{m/s}}$
- $P_2/P_1=(1-0.2524)^3=0.4179\implies\text{loss}=\boxed{58.2\%}$

## 4. Traps

1. **Cubing annual mean speed:** Using $\bar{V}$ in $\frac{1}{2}\rho A\bar{V}^3$ underestimates true power by $K_e$ ($1.91\times$ for Rayleigh sites).
2. **Ignoring density drop:** Sea-level $\rho_0=1.225\ \text{kg/m}^3$ on a warm 600 m Philippine ridge overstates power by $10\%$ to $12\%$.
3. **Unit slips ($V$, $T$):** Skipping $\div 3.6$ from $\text{km/h}$ inflates $V^3$ power by $46.7\times$; gas-law density requires Kelvin.
4. **Swapping $R$ and $D$:** $A=\pi R^2=\pi D^2/4$; mixing radius and diameter gives a $4\times$ error.
5. **Treating Betz ($59.3\%$) as overall efficiency:** Betz bounds rotor $C_p$ only; real electrical output deducts drag, tip, gearbox, and generator losses ($40\%$ to $45\%$).
6. **Assuming $V_3=0$ maximizes power:** Stopping the wake gives $a=0.5$ and $C_p=0.500$ (below $16/27=0.593$).
7. **Confusing thrust ($V^2$) and power ($V^3$):** Doubling wind speed gives $4\times$ thrust at constant $C_T$ but $8\times$ power.
8. **Swapping Weibull $F(V)$ and $1-F(V)$:** Exceedance $P(v\ge V)$ is $\exp[-(V/c)^k]$, not $1-\exp[-(V/c)^k]$.
9. **Assuming Savonius exceeds $\lambda=1$:** Drag blades moving faster than wind face opposing drag, capping $\lambda<1$ and $C_p<0.20$.
10. **Pitching to increase $\alpha$ in Region III:** Pitch-to-feather *decreases* $\alpha$ (edge-on) to shed lift and thrust.
11. **Confusing $V_r$ and $V_{\text{co}}$:** Nameplate power starts at $V_r$ ($11$ to $14\ \text{m/s}$); shutdown happens at $V_{\text{co}}$ ($\approx 25\ \text{m/s}$).
12. **Using onshore $k_w=0.075$ offshore:** Lower offshore turbulence ($k_w=0.04$ to $0.05$) slows wake recovery and increases downstream power loss $(1-\delta)^3$.
