---
type: drill-set
generated: drill_to_md
drill: re-wind-energy-engineering
area: Power and Industrial Plant Engineering (PIPE)
subject: Renewable Energy and Energy Management
semester: 3rd Year - 2nd Semester
topic: "Wind energy engineering"
companion: "[[Wind energy engineering - Reviewer]]"
tags:
  - drill
---
# Wind energy engineering - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Wind energy engineering - Reviewer]].

## Formulas from memory

> [!question]- WEF1. Available wind kinetic power $P_{\text{wind}}$ and rotor swept area $A$ in terms of rotor diameter $D$
> $$P_{\text{wind}} = \frac{1}{2}\rho A V^3, \qquad A = \frac{\pi D^2}{4}$$ with $\rho$ in $\text{kg/m}^3$, $A$ in $\text{m}^2$, $D$ in $\text{m}$, $V$ in $\text{m/s}$, and $P_{\text{wind}}$ in $\text{W}$.

> [!question]- WEF2. Site dry-air density $\rho$ and ISA barometric pressure $P(z_{\text{elev}})$ at elevation $z_{\text{elev}}$
> $$\rho = \frac{P}{R_{\text{air}} T}, \qquad P(z_{\text{elev}}) = 101{,}325\left(1 - \frac{0.0065\,z_{\text{elev}}}{288.15}\right)^{5.2558}$$ with $R_{\text{air}} = 287.05\ \text{J/(kg}\cdot\text{K)}$, $P$ in $\text{Pa}$, $T$ in $\text{K}$, and $z_{\text{elev}}$ in $\text{m}$.

> [!question]- WEF3. Hellmann Power Law wind shear profile and the resulting wind power density ratio between $z_{\text{ref}}$ and $z$
> $$\frac{V(z)}{V(z_{\text{ref}})} = \left(\frac{z}{z_{\text{ref}}}\right)^{\alpha}, \qquad \frac{\text{WPD}(z)}{\text{WPD}(z_{\text{ref}})} = \left(\frac{z}{z_{\text{ref}}}\right)^{3\alpha}$$ where $\alpha$ is the dimensionless shear exponent (default $1/7 \approx 0.143$ for open flat terrain).

> [!question]- WEF4. Logarithmic Law vertical wind shear profile using aerodynamic surface roughness length $z_0$
> $$\frac{V(z)}{V(z_{\text{ref}})} = \frac{\ln(z / z_0)}{\ln(z_{\text{ref}} / z_0)}$$ with $z$, $z_{\text{ref}}$, and $z_0$ in $\text{m}$ (neutral atmospheric stability).

> [!question]- WEF5. Turbulence intensity $I$ and the Justus empirical approximation for Weibull shape parameter $k$
> $$I = \frac{\sigma_V}{\bar{V}}, \qquad k \approx \left(\frac{\sigma_V}{\bar{V}}\right)^{-1.086}$$ where $\sigma_V$ is the 10-minute standard deviation and $\bar{V}$ is the 10-minute mean wind speed.

> [!question]- WEF6. Weibull exceedance probability $P(v \ge V)$ and annual operating hours between $V_{\text{ci}}$ and $V_{\text{co}}$
> $$P(v \ge V) = \exp\!\left[-\left(\frac{V}{c}\right)^k\right], \qquad h_{\text{op}} = 8{,}760\left(\exp\!\left[-\left(\frac{V_{\text{ci}}}{c}\right)^k\right] - \exp\!\left[-\left(\frac{V_{\text{co}}}{c}\right)^k\right]\right)$$ with $V, c$ in $\text{m/s}$ and $k$ dimensionless.

> [!question]- WEF7. Rayleigh ($k = 2$) scale parameter $c$, Energy Pattern Factor $K_e$, and mean wind power density
> $$c = \frac{2}{\sqrt{\pi}}\bar{V} \approx 1.1284\,\bar{V}, \qquad K_e = \frac{6}{\pi} \approx 1.910, \qquad \left(\frac{\bar{P}}{A}\right)_{\text{Rayleigh}} = \frac{3}{\pi}\rho\bar{V}^3$$ with $\bar{P}/A$ in $\text{W/m}^2$.

> [!question]- WEF8. 1D actuator disk velocities ($V_2$, $V_3$), power coefficient $C_p$, and thrust coefficient $C_T$ in terms of axial induction factor $a$
> $$V_2 = V_1(1 - a) = \frac{V_1 + V_3}{2}, \quad V_3 = V_1(1 - 2a), \quad C_p = 4a(1 - a)^2, \quad C_T = 4a(1 - a)$$ valid for $0 \le a \le 0.5$.

> [!question]- WEF9. Betz limit values ($a_{\text{opt}}, C_{p,\max}, C_T$), axial thrust $T$, and net electrical output $P_{\text{elec}}$
> $$a_{\text{opt}} = \frac{1}{3}, \quad C_{p,\max} = \frac{16}{27} \approx 0.5926, \quad C_T = \frac{8}{9} \approx 0.889$$ $$T = \frac{1}{2}\rho A V_1^2 C_T, \qquad P_{\text{elec}} = \frac{1}{2}\rho A V_1^3 C_p \eta_{\text{gb}} \eta_{\text{gen}}$$

> [!question]- WEF10. Tip-speed ratio $\lambda$ and local speed ratio $\lambda_r$ at radius $r$
> $$\lambda = \frac{\omega R}{V_1} = \frac{\pi D N}{60\,V_1}, \qquad \lambda_r = \frac{\omega r}{V_1} = \lambda\left(\frac{r}{R}\right)$$ with $\omega$ in $\text{rad/s}$, $N$ in $\text{rpm}$, $R, D, r$ in $\text{m}$, and $V_1$ in $\text{m/s}$.

> [!question]- WEF11. BEM inflow angle $\phi$, angle of attack $\alpha$, and elemental torque-producing force per unit span $F_T'$
> $$\tan\phi = \frac{V_1(1 - a)}{\omega r(1 + a')} = \frac{1 - a}{\lambda_r(1 + a')}, \qquad \alpha = \phi - \beta, \qquad F_T' = L'\sin\phi - D'\cos\phi$$ where $\beta$ is local pitch-plus-twist angle and $L', D'$ are lift and drag per unit span ($\text{N/m}$).

> [!question]- WEF12. Jensen (Park) wake diameter $D_w(x)$, downstream speed ratio $V(x)/V_0$, and Region II power ratio $P_2/P_1$
> $$D_w(x) = D + 2 k_w x, \qquad \frac{V(x)}{V_0} = 1 - \frac{1 - \sqrt{1 - C_T}}{(1 + 2 k_w x / D)^2}, \qquad \frac{P_2}{P_1} = \left(\frac{V(x)}{V_0}\right)^3$$ with $k_w \approx 0.075$ onshore and $0.04\text{--}0.05$ offshore.


## Problems with fresh numbers

### WEP1

A highland wind site sits at elevation 800 m with mean ambient temperature 20 ${}^\circ\text{C}$. A 10 m anemometer records mean wind speed 5.6 m/s over terrain with shear exponent $\alpha = 0.16$ and roughness length $z_0 = 0.05$ m. Target hub height is 100 m. Use ISA troposphere pressure ($P_0 = 101{,}325$ Pa, $T_0 = 288.15$ K, $L = 0.0065$ K/m, exponent $5.2558$) and $R_{\text{air}} = 287.05$ J/(kg·K).

> [!question]- Part 1. Find the site dry-air density $\rho_{\text{site}}$ in $\text{kg/m}^3$.
> **Hint**
>
> Compute $P(z_{\text{elev}})$ in Pa, convert $T$ to K, then apply $\rho = P/(R_{\text{air}} T)$.
>
> **Work**
>
> $P = 101{,}325(1 - 0.0065 \times 800/288.15)^{5.2558} = 92,076.5\ \text{Pa}$, $T = 293.15\ \text{K}$, $\rho_{\text{site}} = 92,076.5/(287.05 \times 293.15) = 1.0942\ \text{kg/m}^3$.
>
> **Answer:** $rho_site = 1.094$ kg/m^3

> [!question]- Part 2. Estimate hub-height wind speed at 100 m using the Hellmann Power Law and the Logarithmic Law (in m/s).
> **Hint**
>
> Power Law: $V_2 = V_1(z_2/10)^\alpha$. Log Law: $V_2 = V_1\ln(z_2/z_0)/\ln(10/z_0)$.
>
> **Work**
>
> $V_{2,\text{pow}} = 5.6(100/10)^{ 0.16 } = 8.094\ \text{m/s}$; $V_{2,\text{log}} = 5.6\ln(100/0.05)/\ln(10/0.05) = 8.034\ \text{m/s}$.
>
> **Answer:** $V2 (Power Law) = 8.094$ m/s; $V2 (Log Law) = 8.034$ m/s

> [!question]- Part 3. Compute the hub-height wind power density (using the Power Law speed and $\rho_{\text{site}}$) in $\text{W/m}^2$, and the percentage overestimation if standard sea-level $\rho_0 = 1.225\ \text{kg/m}^3$ were used instead.
> **Hint**
>
> $\text{WPD} = \frac{1}{2}\rho_{\text{site}} V_{2,\text{pow}}^3$; overestimation $= (\rho_0 - \rho_{\text{site}})/\rho_{\text{site}} \times 100\%$.
>
> **Work**
>
> $\text{WPD} = 0.5(1.0942)(8.094)^3 = 290.16\ \text{W/m}^2$; overestimation $= (324.84 - 290.16)/290.16 \times 100\% = 11.95\%$.
>
> **Answer:** $WPD_hub = 290.2$ W/m^2; $Overestimation = 11.95$ %

### WEP2

A coastal wind site has hub-height annual mean wind speed $\bar{V} = 8.6$ m/s and air density $\rho = 1.22$ $\text{kg/m}^3$. Assume a Rayleigh wind speed distribution ($k = 2$) and a turbine with cut-in speed $V_{\text{ci}} = 3.0$ m/s and cut-out speed $V_{\text{co}} = 28.0$ m/s ($8{,}760$ h/yr).

> [!question]- Part 1. Find the Rayleigh scale parameter $c$ (in m/s) and the true mean wind power density (in $\text{W/m}^2$).
> **Hint**
>
> $c = (2/\sqrt{\pi})\bar{V}$ and $\text{WPD}_{\text{Ray}} = (6/\pi)(\frac{1}{2}\rho\bar{V}^3) = (3/\pi)\rho\bar{V}^3$.
>
> **Work**
>
> $c = (2/\sqrt{\pi})(8.6) = 9.704\ \text{m/s}$; $\text{WPD}_{\text{Ray}} = (6/\pi)(0.5)(1.22)(8.6)^3 = 741.01\ \text{W/m}^2$.
>
> **Answer:** $c = 9.704$ m/s; $WPD_Ray = 741.0$ W/m^2

> [!question]- Part 2. Calculate the expected annual operating hours between $V_{\text{ci}}$ and $V_{\text{co}}$.
> **Hint**
>
> $h_{\text{op}} = 8{,}760\left(\exp[-(V_{\text{ci}}/c)^2] - \exp[-(V_{\text{co}}/c)^2]\right)$.
>
> **Work**
>
> $P(V_{\text{ci}} \le V \le V_{\text{co}}) = 0.9086$, so $h_{\text{op}} = 8{,}760(0.9086) = 7,959\ \text{h/yr}$.
>
> **Answer:** $Operating hours = 7,959$ h/yr

### WEP3

A horizontal-axis wind turbine with rotor diameter $D = 115$ m operates in air of density $\rho = 1.120$ $\text{kg/m}^3$ at upstream wind speed $V_1 = 11.5$ m/s. Under actual conditions, it runs at $C_p = 0.44$, axial induction factor $a = 0.29$, gearbox efficiency $\eta_{\text{gb}} = 0.94$, and generator-converter efficiency $\eta_{\text{gen}} = 0.95$.

> [!question]- Part 1. Find the available wind power $P_{\text{wind}}$ and the ideal Betz power ceiling $P_{\text{Betz}}$ in kW.
> **Hint**
>
> $A = \pi D^2/4$, $P_{\text{wind}} = \frac{1}{2}\rho A V_1^3 / 1000$, and $P_{\text{Betz}} = (16/27) P_{\text{wind}}$.
>
> **Work**
>
> $A = 10,386.89\ \text{m}^2$, $P_{\text{wind}} = 0.5(1.120)(10,386.89)(11.5)^3/1000 = 8,846.4\ \text{kW}$, $P_{\text{Betz}} = (16/27)(8,846.4) = 5,242.3\ \text{kW}$.
>
> **Answer:** $P_wind = 8,846.4$ kW; $P_Betz = 5,242.3$ kW

> [!question]- Part 2. Calculate the actual electrical output $P_{\text{elec}}$ (in kW) and the actual axial thrust force $T_{\text{act}}$ on the tower (in kN).
> **Hint**
>
> $P_{\text{elec}} = P_{\text{wind}} C_p \eta_{\text{gb}} \eta_{\text{gen}}$; $C_T = 4a(1-a)$ and $T = \frac{1}{2}\rho A V_1^2 C_T / 1000$.
>
> **Work**
>
> $P_{\text{elec}} = (8,846.4)(0.44)(0.94)(0.95) = 3,475.9\ \text{kW}$; $C_T = 4(0.29)(1-0.29) = 0.824$, $T_{\text{act}} = 0.5(1.120)(10,386.89)(11.5)^2(0.824)/1000 = 633.6\ \text{kN}$.
>
> **Answer:** $P_elec = 3,475.9$ kW; $T_act = 633.6$ kN

### WEP4

A 3-blade HAWT ($D = 90$ m) runs in sea-level air ($\rho = 1.225$ $\text{kg/m}^3$) at $V_1 = 9.0$ m/s and $N = 12.0$ rpm. At blade station $r = 29.2$ m, chord $c = 1.6$ m, $a = 0.30$, $a' = 0.015$, design angle of attack $\alpha = 5.5^\circ$, $C_L = 1.20$, and $C_D = 0.020$.

> [!question]- Part 1. Find the tip-speed ratio $\lambda$ and the local inflow angle $\phi$ (in degrees).
> **Hint**
>
> $\omega = 2\pi N/60$, $\lambda = \omega R/V_1$, and $\phi = \arctan[V_1(1-a)/(\omega r(1+a'))]$.
>
> **Work**
>
> $\omega = 1.2566\ \text{rad/s}$, $\lambda = (1.2566)(45.0)/9.0 = 6.283$; $V_{\text{ax}} = 6.300\ \text{m/s}$, $V_{\text{tan}} = 37.308\ \text{m/s}$, $\phi = \arctan(6.300/37.308) = 9.58^\circ$.
>
> **Answer:** $lambda = 6.283$; $phi = 9.585$ deg

> [!question]- Part 2. Find the required local pitch-plus-twist angle $\beta$ in degrees.
> **Hint**
>
> $\beta = \phi - \alpha$.
>
> **Work**
>
> $\beta = 9.58^\circ - 5.5^\circ = 4.08^\circ$.
>
> **Answer:** $beta = 4.085$ deg

> [!question]- Part 3. Calculate the tangential force per unit span $F_T'$ (in N/m) and the total 3-blade mechanical power per unit span $dP/dr$ (in kW/m).
> **Hint**
>
> $L' = \frac{1}{2}\rho V_{\text{rel}}^2 c C_L$, $D' = \frac{1}{2}\rho V_{\text{rel}}^2 c C_D$, $F_T' = L'\sin\phi - D'\cos\phi$, and $dP/dr = 3\omega r F_T'/1000$.
>
> **Work**
>
> $V_{\text{rel}} = 37.836\ \text{m/s}$, $L' = 1,683.5\ \text{N/m}$, $D' = 28.1\ \text{N/m}$, $F_T' = 252.7\ \text{N/m}$, $dP/dr = 3(1.2566)(29.2)(252.7)/1000 = 27.86\ \text{kW/m}$.
>
> **Answer:** $F_T' = 252.7$ N/m; $dP/dr = 27.86$ kW/m

### WEP5

A 2.0 MW wind turbine operates over a standard 8,760 h year with four simplified wind bins: 1500 h at 0 MW (below cut-in or above cut-out), 2300 h at 0.30 MW, 2900 h at 1.10 MW, and 2060 h at rated 2.0 MW. Combined site losses (wake, availability, electrical) are 11%. Project economics: CAPEX = PHP 82000/kW, FOM = PHP 2800/(kW·yr), VOM = 0, real discount rate 6%, life 25 yr.

> [!question]- Part 1. Find Gross AEP and Net AEP in MWh/yr.
> **Hint**
>
> $\text{AEP}_{\text{gross}} = \sum P_i h_i$; $\text{AEP}_{\text{net}} = \text{AEP}_{\text{gross}}(1 - \text{loss})$.
>
> **Work**
>
> $\text{AEP}_{\text{gross}} = (0.30)(2300) + (1.10)(2900) + (2.0)(2060) = 8,000.0\ \text{MWh/yr}$; $\text{AEP}_{\text{net}} = 8,000.0(1 - 11/100) = 7,120.0\ \text{MWh/yr}$.
>
> **Answer:** $AEP_gross = 8,000.0$ MWh/yr; $AEP_net = 7,120.0$ MWh/yr

> [!question]- Part 2. Find the Net Capacity Factor (in %) and Net Equivalent Full-Load Hours (in h/yr).
> **Hint**
>
> $\text{CF}_{\text{net}} = \text{AEP}_{\text{net}}/(8{,}760 P_{\text{rated}})$ and $\text{EFLH}_{\text{net}} = 8{,}760\,\text{CF}_{\text{net}}$.
>
> **Work**
>
> $\text{CF}_{\text{net}} = 7,120.0/(2.0 \times 8{,}760) \times 100\% = 40.64\%$; $\text{EFLH}_{\text{net}} = 3,560\ \text{h/yr}$.
>
> **Answer:** $CF_net = 40.64$ %; $EFLH_net = 3,560$ h/yr

> [!question]- Part 3. Calculate the project LCOE in PHP/kWh.
> **Hint**
>
> $\text{CRF} = i(1+i)^n/[(1+i)^n - 1]$ and $\text{LCOE} = (\text{CAPEX}\cdot\text{CRF} + \text{FOM})/\text{EFLH}_{\text{net}}$.
>
> **Work**
>
> $\text{CRF} = 0.07823\ \text{yr}^{-1}$; $\text{LCOE} = (82000 \times 0.07823 + 2800)/3,560.0 = \text{PHP } 2.59/\text{kWh}$.
>
> **Answer:** $LCOE = 2.588$ PHP/kWh

### WEP6

Two identical utility HAWTs ($D = 140$ m) are aligned directly with a prevailing wind of $V_0 = 10.5$ m/s, spaced $x = 980$ m ($7D$) apart. Both operate in Region II ($P \propto V^3$) with upwind thrust coefficient $C_T = 0.74$ and wake decay constant $k_w = 0.045$.

> [!question]- Part 1. Using the Jensen (Park) linear wake model, find the wake diameter $D_w$ (in m) and downstream wind speed $V(x)$ (in m/s) at the second turbine.
> **Hint**
>
> $D_w = D + 2 k_w x$, $\delta = (1 - \sqrt{1 - C_T})/(1 + 2 k_w x/D)^2$, and $V(x) = V_0(1 - \delta)$.
>
> **Work**
>
> $D_w = 140 + 2(0.045)(980) = 228.2\ \text{m}$; $\delta = (1 - \sqrt{1 - 0.74})/(1 + 2 \times 0.045 \times 7)^2 = 0.1845$, so $V(x) = 10.5(1 - 0.1845) = 8.56\ \text{m/s}$.
>
> **Answer:** $D_w = 228.2$ m; $V(x) = 8.563$ m/s

> [!question]- Part 2. Find the percentage power loss on the second turbine and the two-turbine array efficiency $\eta_{\text{array}}$ (both in %).
> **Hint**
>
> $P_2/P_1 = (1 - \delta)^3$, loss $= (1 - P_2/P_1) \times 100\%$, and $\eta_{\text{array}} = (1 + P_2/P_1)/2 \times 100\%$.
>
> **Work**
>
> $P_2/P_1 = (1 - 0.1845)^3 = 0.5424$, so power loss $= 45.76\%$ and $\eta_{\text{array}} = (1 + 0.5424)/2 \times 100\% = 77.12\%$.
>
> **Answer:** $Power loss = 45.76$ %; $eta_array = 77.12$ %

### WEP7

A 5.0 MW pitch-regulated HAWT ($D = 110$ m, $\eta_{\text{gb}} = 0.97$, $\eta_{\text{gen}} = 0.94$) operates in Region III at sea-level air ($\rho = 1.225$ $\text{kg/m}^3$) when wind speed reaches $V = 19.5$ m/s. Onshore noise rules cap blade tip speed at $V_{\text{tip,max}} = 90$ m/s.

> [!question]- Part 1. Find the available wind power $P_{\text{wind}}$ (in MW) and the rotor power coefficient $C_p$ the pitch controller must hold to cap electrical output at 5.0 MW.
> **Hint**
>
> $P_{\text{wind}} = \frac{1}{2}\rho A V^3 / 10^6$ (MW) and $C_p = P_{\text{rated}}/(P_{\text{wind}}\eta_{\text{gb}}\eta_{\text{gen}})$.
>
> **Work**
>
> $P_{\text{wind}} = 0.5(1.225)(\pi \times 110^2/4)(19.5)^3/10^6 = 43.16\ \text{MW}$; $C_p = 5.0/(43.16 \times 0.97 \times 0.94) = 0.127$.
>
> **Answer:** $P_wind = 43.16$ MW; $Required C_p = 0.1271$

> [!question]- Part 2. Find the maximum allowable rotor speed $N_{\max}$ in rpm under the tip-speed ceiling.
> **Hint**
>
> $V_{\text{tip}} = \omega R = \pi D N / 60$, so $N_{\max} = 60 V_{\text{tip,max}} / (\pi D)$.
>
> **Work**
>
> $N_{\max} = 60(90)/(\pi \times 110) = 15.63\ \text{rpm}$.
>
> **Answer:** $N_max = 15.63$ rpm


## Terms

> [!question]- WET1. Atmospheric boundary layer (ABL) and geostrophic wind
> The ABL is the lowest layer of the atmosphere (roughly 1 km thick) where surface friction slows wind and generates turbulence. Above the ABL, pressure-gradient and Coriolis forces balance to produce frictionless geostrophic wind parallel to isobars.

> [!question]- WET2. Amihan and Habagat monsoon regimes in the Philippines
> Amihan (northeast monsoon, November to April) delivers cool, steady winds that drive peak generation in Ilocos Norte and Rizal. Habagat (southwest monsoon, June to October) brings warm, moist winds to western sites and typhoon gusts that govern structural survival.

> [!question]- WET3. Aerodynamic surface roughness length ($z_0$)
> The theoretical height above ground (in meters) where mean wind speed extrapolates to zero in the Logarithmic Law profile. It ranges from $0.0002\ \text{m}$ over calm open sea to $1.5\text{--}3.0\ \text{m}$ in dense urban centers.

> [!question]- WET4. Wind rose
> A polar histogram showing the frequency of wind occurrence (and optionally the share of wind energy) across 12 or 16 compass sectors, used to orient turbine rows perpendicular to the prevailing wind.

> [!question]- WET5. IEC 61400-1 Class T wind turbine rating
> The tropical cyclone (typhoon) design class in IEC 61400-1 (4th ed., 2019), rated for a 50-year 10-minute reference wind speed $V_{\text{ref}} = 57.0\ \text{m/s}$, required for typhoon-prone sites such as the Philippines.

> [!question]- WET6. Energy Pattern Factor ($K_e$)
> The dimensionless ratio $\overline{V^3}/\bar{V}^3$ comparing true mean wind power density to the power density calculated from the cube of the mean speed. For a Rayleigh site ($k = 2$), $K_e = 6/\pi \approx 1.910$.

> [!question]- WET7. Axial induction factor ($a$)
> The fractional reduction in axial wind speed between the undisturbed free stream ($V_1$) and the rotor plane ($V_2$): $a = (V_1 - V_2)/V_1$. Optimal Betz extraction occurs at $a = 1/3$.

> [!question]- WET8. Glauert's limit
> The aerodynamic power-coefficient ceiling that accounts for rotational swirl lost in the rotor wake. It lies below the $16/27$ Betz limit, penalizing slow high-torque rotors heavily while approaching $57\%$ to $58\%$ at high tip-speed ratios ($\lambda = 6$ to $8$).

> [!question]- WET9. Rotor solidity ($\sigma$)
> The ratio of total blade planform area to rotor swept area ($\sigma = B A_{\text{blade}}/(\pi R^2)$). High-solidity rotors (multi-blade water pumpers) have high starting torque and low $\lambda$; low-solidity 3-blade HAWTs ($\sigma \approx 0.03\text{--}0.06$) run fast at high $C_p$.

> [!question]- WET10. Active pitch-to-feather control versus passive stall control
> Active pitch-to-feather rotates blades about their axis in Region III to decrease angle of attack $\alpha$, cutting both power and thrust. Passive stall bolts blades rigidly so high wind speeds force flow separation and stall, causing power droop and higher gust thrust.


## Theory check

> [!question]- WEC1. Why does substituting the annual mean wind speed $\bar{V}$ into $\frac{1}{2}\rho A V^3$ severely underestimate true wind power density?
> Because $V^3$ is strictly convex, high-speed hours contribute disproportionately more energy than calm hours remove (Jensen's inequality: $\overline{V^3} > \bar{V}^3$). For a Rayleigh distribution ($k = 2$), true mean wind power is $6/\pi \approx 1.91$ times the naive cubic estimate.

> [!question]- WEC2. Why can no wind turbine extract 100% of wind kinetic energy, and what happens in 1D momentum theory at $a = 0.5$?
> Stopping the air completely ($V_3 = 0$) would choke mass flow through the rotor by continuity. At $a = 0.5$, $V_3 = 0$ and $C_p = 4(0.5)(0.5)^2 = 0.500$, which is lower than the Betz optimum ($16/27 \approx 0.593$ at $a = 1/3$); beyond $a = 0.5$ simple momentum theory breaks down into a reversed turbulent wake.

> [!question]- WEC3. Why are modern utility wind turbine blades twisted from root to tip?
> Because tangential speed $\omega r$ increases linearly with radius, the local speed ratio $\lambda_r = \omega r/V_1$ grows outward and the inflow angle $\phi$ becomes much shallower near the tip. Twisting the blade (high $\beta$ at the root, flat at the tip) keeps the angle of attack $\alpha = \phi - \beta$ near its optimal $C_L/C_D$ across the entire span.

> [!question]- WEC4. Why can drag-driven rotors (such as a Savonius VAWT) never exceed a tip-speed ratio of $\lambda = 1$?
> A drag-driven blade is pushed forward only while moving slower than the wind; once blade speed reaches $V_1$ ($\lambda = 1$), relative wind speed drops to zero and moving faster produces drag opposing rotation. As a result, drag machines stay below $\lambda < 1$ and $C_p < 0.20$.

> [!question]- WEC5. Why do almost all utility-scale HAWTs use three blades instead of two or four?
> Moving from two to three blades adds $2\%$ to $3\%$ peak $C_p$ (lower tip loss) and eliminates the cyclic gyroscopic yaw imbalance of a two-bladed rotor. Adding a fourth blade gains less than $1\%$ extra $C_p$ while adding blade mass, cost, and hub complexity.

> [!question]- WEC6. How do Type 3 geared DFIG and Type 4 direct-drive PMSG drivetrains differ?
> A Type 3 DFIG uses a step-up gearbox ($1{:}80$ to $1{:}100$) with a partial-scale ($25\%$ to $30\%$) rotor converter, lowering converter cost for 2 to 5 MW onshore units. A Type 4 direct-drive PMSG eliminates the gearbox using a large multi-pole ring generator and a $100\%$ full-scale converter, improving reliability and fault ride-through for offshore service.

> [!question]- WEC7. Why do turbine wakes persist farther downstream in offshore wind farms than in onshore wind farms?
> Smooth ocean surfaces have very low aerodynamic roughness ($z_0 \approx 0.0002\ \text{m}$) and low ambient turbulence intensity, so less energetic free-stream air mixes into the wake. Consequently, the offshore wake decay constant ($k_w \approx 0.04\text{--}0.05$) is smaller than onshore ($k_w \approx 0.075$), requiring wider $7D$ to $10D$ downwind spacing.

> [!question]- WEC8. What water depth separates fixed-bottom and floating offshore wind foundations, and why does this matter in the Philippines?
> Fixed-bottom monopiles or jackets are economical up to roughly 50 to 60 m water depth, whereas deeper coastal shelves require floating platforms (semi-submersible, spar, or tension-leg). Of the Philippines' estimated 178 GW technical offshore potential, roughly 160 GW lies in deep water requiring floating foundations (versus 18 GW fixed-bottom), all needing IEC Class T typhoon design.
