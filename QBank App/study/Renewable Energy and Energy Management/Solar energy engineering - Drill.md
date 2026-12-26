---
type: drill-set
generated: drill_to_md
drill: re-solar-energy-engineering
area: Power and Industrial Plant Engineering (PIPE)
subject: Renewable Energy and Energy Management
semester: 3rd Year - 2nd Semester
topic: "Solar energy engineering"
companion: "[[Solar energy engineering - Reviewer]]"
tags:
  - drill
---
# Solar energy engineering - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Solar energy engineering - Reviewer]].

## Formulas from memory

> [!question]- SOLF1. Extraterrestrial normal solar irradiance $G_{on}$ on day number $n$ of the year
> $$G_{on} = G_{sc}\left[1 + 0.033\cos\left(\frac{360\,n}{365}\right)\right]$$ with $G_{sc} = 1{,}367\ \text{W/m}^2$ (WMO standard) and the cosine argument in degrees ($n = 1$ to $365$).

> [!question]- SOLF2. Flat-atmosphere Air Mass ($\text{AM}$) and Global Horizontal Irradiance ($\text{GHI}$) identity
> $$\text{AM} = \frac{1}{\cos\theta_z} \quad (\theta_z \le 70^\circ), \qquad \text{GHI} = \text{DNI}\cos\theta_z + \text{DHI}$$ with $\theta_z$ the solar zenith angle and irradiances in $\text{W/m}^2$.

> [!question]- SOLF3. Cooper's solar declination $\delta$, hour angle $\omega$, and Local Solar Time ($\text{ST}$)
> $$\delta = 23.45^\circ\sin\left[\frac{360(284+n)}{365}\right], \qquad \omega = 15^\circ(\text{ST} - 12)$$ and $$\text{ST} = \text{Clock Time} + \frac{4(L_{\text{loc}} - L_{\text{st}}) + E}{60}$$ where morning $\omega < 0$, noon is $0^\circ$, and afternoon $\omega > 0$.

> [!question]- SOLF4. Solar altitude $\alpha_s$ (and zenith angle $\theta_z$), sunset hour angle $\omega_s$, and day length $N$
> $$\sin\alpha_s = \cos\theta_z = \sin\phi\sin\delta + \cos\phi\cos\delta\cos\omega$$ $$\cos\omega_s = -\tan\phi\tan\delta, \qquad N = \frac{2}{15}\omega_s$$ with $\omega_s$ in degrees and $N$ in hours.

> [!question]- SOLF5. Due-south incidence angle $\theta$, beam tilt factor $R_b$, and Liu-Jordan tilted-surface irradiance $G_T$
> $$\cos\theta = \sin(\phi - \beta)\sin\delta + \cos(\phi - \beta)\cos\delta\cos\omega, \qquad R_b = \frac{\cos\theta}{\cos\theta_z}$$ $$G_T = G_b R_b + G_d\left(\frac{1 + \cos\beta}{2}\right) + G\,\rho_g\left(\frac{1 - \cos\beta}{2}\right)$$ where $G = G_b + G_d = \text{GHI}$ and $\rho_g$ is ground albedo.

> [!question]- SOLF6. Photon energy $E$ and maximum absorbable wavelength $\lambda_{\max}$ for a semiconductor of band gap $E_g$
> $$E = \frac{hc}{\lambda}, \qquad \lambda_{\max} = \frac{hc}{E_g}$$ with $h = 6.626\times 10^{-34}\ \text{J}\cdot\text{s}$ and $c = 2.998\times 10^8\ \text{m/s}$. For crystalline silicon ($E_g = 1.12\ \text{eV}$), $\lambda_{\max} \approx 1{,}107\ \text{nm}$.

> [!question]- SOLF7. PV module Fill Factor ($\text{FF}$) and conversion efficiency ($\eta_{\text{PV}}$)
> $$\text{FF} = \frac{P_{mp}}{V_{oc}I_{sc}} = \frac{V_{mp}I_{mp}}{V_{oc}I_{sc}}, \qquad \eta_{\text{PV}} = \frac{P_{mp}}{G_T A_m} = \frac{V_{oc}I_{sc}\,\text{FF}}{G_T A_m}$$ with $A_m$ the module area in $\text{m}^2$ and $G_T$ in $\text{W/m}^2$.

> [!question]- SOLF8. NOCT operating cell temperature $T_c$ and temperature-derated PV DC power $P_{\text{op}}$
> $$T_c = T_a + \left(\frac{\text{NOCT} - 20}{800}\right)G_T, \qquad P_{\text{op}} = P_{mp,\text{STC}}\left(\frac{G_T}{1{,}000}\right)\left[1 + \gamma_P(T_c - 25)\right]$$ with $T_c, T_a, \text{NOCT}$ in $^\circ\text{C}$ and $\gamma_P$ negative in $/^\circ\text{C}$.

> [!question]- SOLF9. PV series string sizing limits: maximum modules $N_{s,\max}$ and minimum modules $N_{s,\min}$
> $$N_{s,\max} = \left\lfloor \frac{V_{\max,\text{inv}} }{V_{oc,\text{cold}} } \right\rfloor, \qquad N_{s,\min} = \left\lceil \frac{V_{\text{MPPT},\min}}{V_{mp,\text{hot}} } \right\rceil$$ where $V_{oc,\text{cold}} = V_{oc,\text{STC}}[1 + \beta_{V_{oc}}(T_{c,\min} - 25)]$ and $V_{mp,\text{hot}} = V_{mp,\text{STC}}[1 + \beta_{V_{mp}}(T_{c,\max} - 25)]$.

> [!question]- SOLF10. IEC 61724 Reference Yield ($Y_r$), Final Yield ($Y_f$), Performance Ratio ($\text{PR}$), and AC Capacity Factor ($\text{CF}_{\text{AC}}$)
> $$Y_r = \frac{H_{\text{POA}} }{G_{\text{STC}} }, \qquad Y_f = \frac{E_{\text{AC}} }{P_{\text{DC,rated}} }, \qquad \text{PR} = \frac{Y_f}{Y_r}$$ and $$\text{CF}_{\text{AC}} = \frac{E_{\text{AC}} }{P_{\text{AC,rated}} \times 8{,}760} = \text{CF}_{\text{DC}} \times (\text{DC/AC ratio})$$ with $G_{\text{STC}} = 1.0\ \text{kW/m}^2$.

> [!question]- SOLF11. Hottel-Whillier-Bliss (HWB) useful heat gain $Q_u$, collector thermal efficiency $\eta_c$, and stagnation temperature $T_{\text{stag}}$
> $$Q_u = A_c F_R\left[G_T(\tau\alpha) - U_L(T_{f,i} - T_a)\right] = \dot{m}c_p(T_{f,o} - T_{f,i})$$ $$\eta_c = F_R(\tau\alpha) - F_R U_L\left(\frac{T_{f,i} - T_a}{G_T}\right), \qquad T_{\text{stag}} = T_a + \frac{F_R(\tau\alpha)}{F_R U_L}G_T$$

> [!question]- SOLF12. CSP geometric concentration ratio $C$, receiver efficiency $\eta_{\text{rec}}$, and molten-salt TES mass $m_{\text{salt}}$
> $$C = \frac{A_a}{A_r}, \qquad \eta_{\text{rec}} = \eta_{\text{opt}} - \frac{U_L(T_r - T_a) + \varepsilon\sigma(T_r^4 - T_a^4)}{C\,G_{bn}}, \qquad m_{\text{salt}} = \frac{E_{\text{th,TES}} }{c_{p,\text{salt}}(T_{\text{hot}} - T_{\text{cold}})}$$ with $T_r, T_a$ in K and $\sigma = 5.67\times 10^{-8}\ \text{W/m}^2\cdot\text{K}^4$.


## Problems with fresh numbers

### SOLP1

On day number $n = 95$ of the year, a solar monitoring station in Central Luzon records a solar zenith angle $\theta_z = 30^\circ$, a pyrheliometer reading of $\text{DNI} = 880\ \text{W/m}^2$, and a shaded-pyranometer reading of $\text{DHI} = 140\ \text{W/m}^2$. Use the WMO solar constant $G_{sc} = 1{,}367\ \text{W/m}^2$.

> [!question]- Part 1. Find the extraterrestrial normal irradiance $G_{on}$ in $\text{W/m}^2$.
> **Hint**
>
> $G_{on} = G_{sc}[1 + 0.033\cos(360n/365)]$ with the cosine in degrees.
>
> **Work**
>
> $G_{on} = 1{,}367\left[1 + 0.033\cos\left(\frac{360 \times 95 }{365}\right)\right] = 1,364.1\ \text{W/m}^2$
>
> **Answer:** $G_on = 1,364.1$ W/m^2

> [!question]- Part 2. Find the flat-atmosphere Air Mass $\text{AM}$ and the Global Horizontal Irradiance $\text{GHI}$ in $\text{W/m}^2$.
> **Hint**
>
> $\text{AM} = 1/\cos\theta_z$ and $\text{GHI} = \text{DNI}\cos\theta_z + \text{DHI}$.
>
> **Work**
>
> $\text{AM} = \frac{1}{\cos(30^\circ)} = 1.15$, and $\text{GHI} = (880)\cos(30^\circ) + 140 = 902.1\ \text{W/m}^2$
>
> **Answer:** $AM = 1.155$; $GHI = 902.1$ W/m^2

### SOLP2

A fixed solar array in the Philippines at latitude $\phi = 15.5^\circ\text{N}$ faces due south ($\gamma = 0^\circ$) at tilt angle $\beta = 10^\circ$. On day number $n = 355$ at local solar time $\text{ST} = 13.5\ \text{h}$, horizontal measurements give beam irradiance $G_b = 460\ \text{W/m}^2$ and diffuse irradiance $G_d = 170\ \text{W/m}^2$, with ground albedo $\rho_g = 0.20$.

> [!question]- Part 1. Find the solar declination $\delta$ (in degrees), solar altitude angle $\alpha_s$ (in degrees), and day length $N$ (in hours).
> **Hint**
>
> Use Cooper's equation for $\delta$, $\omega = 15^\circ(\text{ST} - 12)$, $\sin\alpha_s = \sin\phi\sin\delta + \cos\phi\cos\delta\cos\omega$, and $N = (2/15)\arccos(-\tan\phi\tan\delta)$.
>
> **Work**
>
> $\delta = 23.45^\circ\sin[360(284+355)/365] = -23.45^\circ$; $\omega = 22.5^\circ$; $\alpha_s = \arcsin(0.7104) = 45.27^\circ$; $N = \frac{2}{15}(83.09^\circ) = 11.08\ \text{h}$
>
> **Answer:** $delta = -23.45$ deg; $alpha_s = 45.27$ deg; $N = 11.08$ h

> [!question]- Part 2. Find the beam tilt factor $R_b$ and the total Plane-of-Array irradiance $G_T$ (in $\text{W/m}^2$) using the Liu-Jordan isotropic sky model.
> **Hint**
>
> For due south, replace $\phi$ with $(\phi - \beta)$ to get $\cos\theta$, then $R_b = \cos\theta/\cos\theta_z$ and $G_T = G_b R_b + G_d(1+\cos\beta)/2 + G\rho_g(1-\cos\beta)/2$.
>
> **Work**
>
> $\cos\theta = 0.8055$, $R_b = 0.8055/0.7104 = 1.134$, $G = 630\ \text{W/m}^2$, so $G_T = (460)(1.134) + (170)\frac{1+\cos10^\circ}{2} + (630)(0.20)\frac{1-\cos10^\circ}{2} = 691.3\ \text{W/m}^2$
>
> **Answer:** $R_b = 1.134$; $G_T = 691.3$ W/m^2

### SOLP3

A monocrystalline silicon PV module has aperture area $A_m = 2.45\ \text{m}^2$, $\text{NOCT} = 42^\circ\text{C}$, power temperature coefficient $\gamma_P = -0.40\%/^\circ\text{C}$, and STC ratings $V_{oc} = 46.4\ \text{V}$, $I_{sc} = 13.90\ \text{A}$, $V_{mp} = 38.5\ \text{V}$, and $I_{mp} = 13.07\ \text{A}$. It operates on a Philippine rooftop at $G_T = 850\ \text{W/m}^2$ and ambient air temperature $T_a = 36^\circ\text{C}$.

> [!question]- Part 1. Compute the Fill Factor $\text{FF}$ (decimal) and STC conversion efficiency $\eta_{\text{STC}}$ (in \%).
> **Hint**
>
> $P_{mp} = V_{mp}I_{mp}$, $\text{FF} = P_{mp}/(V_{oc}I_{sc})$, and $\eta_{\text{STC}} = P_{mp}/(1000\,A_m) \times 100\%$.
>
> **Work**
>
> $P_{mp} = (38.5)(13.07) = 503.19\ \text{W}$; $\text{FF} = \frac{ 503.19 }{(46.4)(13.90)} = 0.780$; $\eta_{\text{STC}} = \frac{ 503.19 }{1{,}000(2.45)} \times 100\% = 20.54\%$
>
> **Answer:** $FF = 0.7802$; $eta_STC = 20.54$ %

> [!question]- Part 2. Compute the operating cell temperature $T_c$ (in $^\circ\text{C}$) and temperature-derated DC power output $P_{\text{op}}$ (in W).
> **Hint**
>
> $T_c = T_a + [(\text{NOCT} - 20)/800]G_T$ and $P_{\text{op}} = P_{mp}(G_T/1000)[1 + \gamma_P(T_c - 25)]$.
>
> **Work**
>
> $T_c = 36 + \frac{ 42 - 20}{800}(850) = 59.4^\circ\text{C}$; $P_{\text{op}} = (503.19)\left(\frac{ 850 }{1{,}000}\right)\left[1 - \frac{ 0.40 }{100}(59.4 - 25)\right] = 368.9\ \text{W}$
>
> **Answer:** $T_c = 59.38$ degC; $P_op = 368.9$ W

### SOLP4

A commercial rooftop grid-tied PV system under RA 9513 Net Metering has rated DC capacity $P_{\text{DC,rated}} = 80.50\ \text{kW}_p$ paired with a $P_{\text{AC,rated}} = 70\ \text{kW}_{\text{AC}}$ string inverter. Each module has $V_{oc,\text{STC}} = 45.5\ \text{V}$, $V_{mp,\text{STC}} = 37.3\ \text{V}$, $\beta_{V_{oc}} = -0.29\%/^\circ\text{C}$, and $\beta_{V_{mp}} = -0.34\%/^\circ\text{C}$. Site cell-temperature extremes are $T_{c,\min} = 18^\circ\text{C}$ and $T_{c,\max} = 70^\circ\text{C}$. Annual in-plane irradiation is $H_{\text{POA}} = 1850\ \text{kWh/m}^2\cdot\text{yr}$ at Performance Ratio $\text{PR} = 0.84$.

> [!question]- Part 1. Compute the cold open-circuit voltage $V_{oc,\text{cold}}$ and hot maximum-power voltage $V_{mp,\text{hot}}$ per module (in V) used for string sizing.
> **Hint**
>
> $V_{oc,\text{cold}} = V_{oc,\text{STC}}[1 + \beta_{V_{oc}}(T_{c,\min} - 25)]$ and $V_{mp,\text{hot}} = V_{mp,\text{STC}}[1 + \beta_{V_{mp}}(T_{c,\max} - 25)]$.
>
> **Work**
>
> $V_{oc,\text{cold}} = (45.5)[1 - (0.29/100)(18 - 25)] = 46.42\ \text{V}$; $V_{mp,\text{hot}} = (37.3)[1 - (0.34/100)(70 - 25)] = 31.59\ \text{V}$
>
> **Answer:** $V_oc,cold = 46.42$ V; $V_mp,hot = 31.59$ V

> [!question]- Part 2. Compute the annual AC energy yield $E_{\text{AC}}$ (in $\text{MWh/yr}$) and the AC capacity factor $\text{CF}_{\text{AC}}$ (in \%, using $8{,}760\ \text{h/yr}$).
> **Hint**
>
> $E_{\text{AC}} = P_{\text{DC,rated}} (H_{\text{POA}}/1.0) \text{PR}$ (in kWh/yr; divide by $1{,}000$ for MWh/yr) and $\text{CF}_{\text{AC}} = E_{\text{AC}}/(P_{\text{AC,rated}} \times 8{,}760) \times 100\%$.
>
> **Work**
>
> $E_{\text{AC}} = (80.50)(1850)(0.84)/1{,}000 = 125.10\ \text{MWh/yr}$; $\text{CF}_{\text{AC}} = \frac{ 125.10\times 1{,}000}{(70)(8{,}760)} \times 100\% = 20.40\%$
>
> **Answer:** $E_AC = 125.10$ MWh/yr; $CF_AC = 20.40$ %

### SOLP5

A selective flat-plate solar water heater with aperture area $A_c = 2.5\ \text{m}^2$ has certified Hottel-Whillier-Bliss test parameters $F_R(\tau\alpha) = 0.80$ and $F_R U_L = 5.2\ \text{W/m}^2\cdot\text{K}$. It operates under $G_T = 850\ \text{W/m}^2$ and ambient temperature $T_a = 34^\circ\text{C}$, with water ($c_p = 4{,}187\ \text{J/kg}\cdot\text{K}$) entering at $T_{f,i} = 60^\circ\text{C}$ and mass flow rate $\dot{m} = 0.08\ \text{kg/s}$.

> [!question]- Part 1. Find the collector thermal efficiency $\eta_c$ (in \%) and useful thermal power gain $Q_u$ (in kW).
> **Hint**
>
> $\eta_c = F_R(\tau\alpha) - F_R U_L (T_{f,i} - T_a)/G_T$ and $Q_u = \eta_c A_c G_T$.
>
> **Work**
>
> $x = \frac{ 60 - 34 }{ 850 } = 0.03059\ \text{m}^2\cdot\text{K/W}$; $\eta_c = [0.80 - (5.2)(0.03059)]\times 100\% = 64.1\%$; $Q_u = (64.1/100)(2.5)(850)/1{,}000 = 1.36\ \text{kW}$
>
> **Answer:** $eta_c = 64.09$ %; $Q_u = 1.362$ kW

> [!question]- Part 2. Find the exit water temperature $T_{f,o}$ (in $^\circ\text{C}$) and collector stagnation temperature $T_{\text{stag}}$ (in $^\circ\text{C}$).
> **Hint**
>
> $T_{f,o} = T_{f,i} + Q_u/(\dot{m}c_p)$ (with $Q_u$ in W) and $T_{\text{stag}} = T_a + [F_R(\tau\alpha)/(F_R U_L)]G_T$.
>
> **Work**
>
> $T_{f,o} = 60 + \frac{ 1.36\times 1{,}000}{(0.08)(4{,}187)} = 64.1^\circ\text{C}$; $T_{\text{stag}} = 34 + \frac{ 0.80 }{ 5.2 }(850) = 164.8^\circ\text{C}$
>
> **Answer:** $T_f,o = 64.07$ degC; $T_stag = 164.8$ degC

### SOLP6

A $40\ \text{MW}_e$ parabolic trough CSP plant operates at design DNI $G_{bn} = 950\ \text{W/m}^2$ and ambient temperature $T_a = 35^\circ\text{C}$. The solar field has concentration ratio $C = 55$, optical efficiency $\eta_{\text{opt}} = 0.76$, receiver temperature $T_r = 370^\circ\text{C}$, convective loss coefficient $U_L = 14\ \text{W/m}^2\cdot\text{K}$, and receiver emissivity $\varepsilon = 0.15$. The steam Rankine power block has net efficiency $\eta_{\text{pb}} = 40\%$. Use $\sigma = 5.67\times 10^{-8}\ \text{W/m}^2\cdot\text{K}^4$.

> [!question]- Part 1. Compute the receiver thermal efficiency $\eta_{\text{rec}}$ (in \%) and required solar-field aperture area $A_a$ (in hectares, $1\ \text{ha} = 10{,}000\ \text{m}^2$) for solar multiple $= 1.0$.
> **Hint**
>
> Convert $T_r$ and $T_a$ to kelvin for $\varepsilon\sigma(T_r^4 - T_a^4)$, divide total loss by $C\,G_{bn}$, then $A_a = (P_e/\eta_{\text{pb}})/(G_{bn}\eta_{\text{rec}})$.
>
> **Work**
>
> $q_{\text{loss}} = 6,068.5\ \text{W/m}^2$; $\eta_{\text{rec}} = [0.76 - 6,068.5/(55\times 950)]\times 100\% = 64.39\%$; $Q_{\text{th}} = 100.00\ \text{MW}_{\text{th}}$; $A_a = 16.35\ \text{ha}$
>
> **Answer:** $eta_rec = 64.39$ %; $A_a = 16.35$ ha

> [!question]- Part 2. Compute the molten nitrate salt mass $m_{\text{salt}}$ (in tonnes) needed for $7.5\ \text{h}$ of full-load thermal storage ($c_p = 1.50\ \text{kJ/kg}\cdot\text{K}$, $\Delta T = 95\ \text{K}$, TES round-trip efficiency $\eta_{\text{TES}} = 98\%$).
> **Hint**
>
> $E_{\text{th,TES}} = (Q_{\text{th}}\,t_{\text{TES}}/\eta_{\text{TES}})\times 3.6\ \text{GJ}$, then $m_{\text{salt}} = E_{\text{th,TES}}/(c_p\Delta T)$.
>
> **Work**
>
> $E_{\text{th,TES}} = \frac{(100.00)(7.5)}{0.98}\times 3.6 = 2,755.1\ \text{GJ}$; $m_{\text{salt}} = \frac{ 2,755.1\times 10^6\ \text{kJ}}{(1.50)(95)(1{,}000)} = 19,334\ \text{tonnes}$
>
> **Answer:** $m_salt = 19,334$ tonnes


## Terms

> [!question]- SOLT1. Solar constant ($G_{sc}$) and the difference between irradiance and irradiation (insolation)
> The solar constant ($G_{sc} = 1{,}367\ \text{W/m}^2$ WMO; $1{,}361\ \text{W/m}^2$ SORCE) is extraterrestrial irradiance perpendicular to the sun's rays at mean Earth-Sun distance. **Irradiance** ($\text{W/m}^2$) is instantaneous power flux, while **irradiation/insolation** ($\text{kWh/m}^2$ or $\text{MJ/m}^2$) is energy integrated over time.

> [!question]- SOLT2. Air Mass ($\text{AM}$) and Standard Test Conditions (STC) for rating commercial PV modules
> **Air Mass** is the ratio of the beam's atmospheric path length to the vertical zenith path ($\text{AM} = 1/\cos\theta_z$). **STC** defines commercial PV ratings at $G_{\text{STC}} = 1{,}000\ \text{W/m}^2$, $\text{AM1.5G}$ spectrum ($\theta_z = 48.2^\circ$), and cell temperature $T_c = 25^\circ\text{C}$.

> [!question]- SOLT3. Peak Sun Hours (PSH) and typical Philippine daily GHI range
> **Peak Sun Hours** converts daily solar irradiation into an equivalent number of hours at $1{,}000\ \text{W/m}^2$ ($1\ \text{kW/m}^2$), so $5.1\ \text{kWh/m}^2\cdot\text{day} = 5.1\ \text{PSH/day}$. Typical Philippine annual GHI is **$4.5$ to $5.5\ \text{kWh/m}^2\cdot\text{day}$**.

> [!question]- SOLT4. Pyranometer vs. pyrheliometer
> A **pyranometer** uses a $180^\circ$ hemispherical glass dome over a blackened thermopile to measure **Global Horizontal Irradiance (GHI)** (or DHI when fitted with a shadow ring). A **pyrheliometer** uses a narrow ($\sim 5^\circ$) tracking collimating tube to measure **Direct Normal Irradiance (DNI)** only.

> [!question]- SOLT5. Solar declination ($\delta$) and hour angle ($\omega$)
> **Solar declination** ($\delta$, $-23.45^\circ$ to $+23.45^\circ$) is the sun's angle at solar noon relative to the equatorial plane due to Earth's axial tilt. **Hour angle** ($\omega = 15^\circ(\text{ST} - 12)$) is the sun's east-west angular displacement from the local meridian (negative in the morning, $0^\circ$ at solar noon, positive in the afternoon).

> [!question]- SOLT6. Shockley-Queisser limit and thermalization loss
> The **Shockley-Queisser limit** ($\approx 33.7\%$ for single-junction silicon at $E_g = 1.12\ \text{eV}$) is the thermodynamic efficiency ceiling under unconcentrated sunlight. **Thermalization loss** occurs when photons with energy $E > E_g$ release their excess energy $(E - E_g)$ as heat in the crystal lattice.

> [!question]- SOLT7. Fill Factor ($\text{FF}$) and Nominal Operating Cell Temperature (NOCT)
> **Fill Factor** ($\text{FF} = V_{mp}I_{mp}/(V_{oc}I_{sc})$, typically $0.75$ to $0.82$ for c-Si) measures how square the PV I-V curve is. **NOCT** is the equilibrium open-circuit cell temperature under $800\ \text{W/m}^2$ irradiance, $20^\circ\text{C}$ ambient air, and $1\ \text{m/s}$ wind.

> [!question]- SOLT8. Anti-islanding protection (IEEE 1547) and RA 9513 Net Metering capacity cap
> **Anti-islanding protection** forces a grid-tied PV inverter to disconnect within $2\ \text{s}$ of a utility blackout so it cannot back-feed live lines and endanger lineworkers. **RA 9513 Net Metering** allows grid-tied renewable systems up to **$100\ \text{kW}$** to export surplus power for bill credits.

> [!question]- SOLT9. Collector heat removal factor ($F_R$) and stagnation temperature ($T_{\text{stag}}$)
> **Heat removal factor ($F_R$)** ($0.80$ to $0.92$) is the ratio of actual useful heat gain to the gain if the entire absorber plate stayed at the fluid inlet temperature $T_{f,i}$. **Stagnation temperature ($T_{\text{stag}}$)** is the peak temperature reached at zero useful flow ($\eta_c = 0$), where thermal losses equal absorbed solar flux.

> [!question]- SOLT10. Geometric concentration ratio ($C$) and two-tank molten-salt Thermal Energy Storage (TES)
> **Geometric concentration ratio** ($C = A_a/A_r$) is the ratio of mirror aperture area to receiver surface area, reducing high-temperature radiative loss per unit aperture by $1/C$. **Two-tank molten-salt TES** stores sensible heat in nitrate salt ($60\%\ \text{NaNO}_3 / 40\%\ \text{KNO}_3$, $c_p \approx 1.50\ \text{kJ/kg}\cdot\text{K}$) between a cold tank ($290^\circ\text{C}$) and hot tank ($385^\circ\text{C}$ or $565^\circ\text{C}$) for $6$ to $15\ \text{h}$ of dispatchable steam power.


## Theory check

> [!question]- SOLC1. Why does a pyrheliometer read near zero on a heavily overcast day while a pyranometer still reads $150$ to $250\ \text{W/m}^2$?
> A pyrheliometer has a narrow ($\sim 5^\circ$) collimating tube aimed at the solar disk, so it captures only unscattered beam radiation (DNI), which thick clouds block. A pyranometer has a $180^\circ$ hemispherical dome that still captures diffuse sky radiation (DHI) scattered through the clouds.

> [!question]- SOLC2. How should fixed-tilt PV arrays be oriented in the Philippines, and why do Mindanao installers keep $\beta \ge 10^\circ$ to $15^\circ$ even at $\phi \approx 7^\circ\text{N}$?
> Fixed arrays in the Philippines face **due south** ($\gamma = 0^\circ$) at $\beta \approx 0.8\phi$ to $\phi$ for maximum annual yield. Installers maintain a minimum tilt of **$10^\circ$ to $15^\circ$** even near the equator so tropical rain washes off dust and bird droppings (self-cleaning) and prevents water pooling at the frame.

> [!question]- SOLC3. How does rising cell temperature affect $I_{sc}$, $V_{oc}$, and peak power $P_{mp}$ of a crystalline silicon PV module?
> As cell temperature rises, $I_{sc}$ increases slightly ($+0.04\%$ to $+0.06\%/^\circ\text{C}$), but dark saturation current $I_0$ rises exponentially and pulls $V_{oc}$ down strongly ($-0.25\%$ to $-0.35\%/^\circ\text{C}$). Net peak power drops with a negative temperature coefficient $\gamma_P \approx -0.30\%$ to $-0.45\%/^\circ\text{C}$.

> [!question]- SOLC4. How do Perturb and Observe (P&O) and Incremental Conductance (IncCond) MPPT differ, and what happens to Fill Factor if corroded connectors raise series resistance $R_s$?
> P&O nudges voltage by $\Delta V$ and checks the sign of $\Delta P$, causing small steady-state oscillations around the peak, whereas IncCond enforces $dI/dV = -I/V$ for faster tracking under passing clouds with less oscillation. Higher $R_s$ increases internal $I^2 R_s$ voltage drop near the knee, lowering $V_{mp}$ and reducing Fill Factor.

> [!question]- SOLC5. Why is $N_{s,\max}$ calculated at the coldest site temperature (rounded down) while $N_{s,\min}$ is calculated at the hottest cell temperature (rounded up)?
> Because silicon has a negative voltage temperature coefficient, cold dawn air pushes $V_{oc}$ *above* STC; flooring $N_{s,\max}$ at $T_{c,\min}$ prevents overvoltage damage to the inverter. Hot midday cells pull $V_{mp}$ *below* STC; taking the ceiling for $N_{s,\min}$ at $T_{c,\max}$ keeps string voltage inside the inverter's minimum MPPT window.

> [!question]- SOLC6. Why do designers intentionally oversize a PV array to a DC/AC ratio of $1.10$ to $1.30$, and why does a standard grid-tied inverter still shut off during a utility blackout?
> Because real-world heat, soiling, and off-peak sun angles keep modules below STC most of the day, modest DC oversizing boosts morning and afternoon energy harvest with minimal midday clipping. During a blackout, IEEE 1547 anti-islanding shuts the inverter down within $2\ \text{s}$ to prevent back-feeding utility lines unless a hybrid battery/transfer-switch system is installed.

> [!question]- SOLC7. When does a selective flat-plate collector outperform an evacuated-tube collector, and when does the evacuated-tube collector win?
> At low operating temperatures ($T_{f,i} - T_a < 25^\circ\text{C}$, low reduced parameter $x$), a selective flat-plate collector often wins because its optical intercept $F_R(\tau\alpha)$ is slightly higher. At high temperatures ($T_{f,i} > 70^\circ\text{C}$) or cold ambient air, the evacuated-tube collector wins because its vacuum cuts the loss slope $F_R U_L$ to roughly one-third that of a flat plate.

> [!question]- SOLC8. Why does solar PV outperform utility CSP in the Philippines, and why does a Solar Power Tower need roughly one-third the molten-salt mass of a parabolic trough per $\text{MWh}_{\text{th}}$?
> CSP mirrors can focus only Direct Normal Irradiance (requiring $\text{DNI} \ge 2{,}000\ \text{kWh/m}^2\cdot\text{yr}$), whereas humid, partly cloudy Philippine skies have $35\%$ to $50\%$ diffuse light that PV can convert. A Solar Power Tower swings molten salt across $\Delta T = 565 - 290 = 275\ \text{K}$, nearly three times the $95\ \text{K}$ span of a parabolic trough ($385 - 290\ \text{K}$), cutting salt mass per $\text{MWh}_{\text{th}}$ by nearly $3\times$.
