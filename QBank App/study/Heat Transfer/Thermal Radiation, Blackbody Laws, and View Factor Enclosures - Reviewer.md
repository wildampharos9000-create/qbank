---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Convection, radiation & combined heat transfer"
drill: ht-thermal-radiation-blackbody-laws
board-subject: PIPE
tags:
  - heat-transfer
  - radiation
  - view-factors
  - pipe
  - reviewer
---

# Thermal Radiation, Blackbody Laws, and View Factor Enclosures - Reviewer

> [!abstract] What this lesson asks for
> - Compute blackbody emissive power, peak wavelength, spectral intensity, and band emission fractions using Stefan-Boltzmann, Planck, Wien, and $f_\lambda$.
> - Apply $\alpha + \rho + \tau = 1$ and separate solar absorptivity $\alpha_{\text{sol}}$ from infrared emissivity $\varepsilon_{\text{IR}}$.
> - Determine view factors $F_{ij}$ using self-viewing, summation, reciprocity, symmetry, and Hottel's crossed-strings method.
> - Solve black and diffuse-gray enclosures with Oppenheim networks, including reradiating adiabatic walls and two-surface special cases.
> - Evaluate radiation shields, combined convection-radiation heat loss on bare pipes, and thermocouple radiation error.

Full treatment and derivations: [[Thermal Radiation, Blackbody Laws, and View Factor Enclosures]].

## 1. Terms

- **Thermal radiation:** Electromagnetic wave emission from matter above $0\text{ K}$; requires no medium and spans $0.1\text{ to }100\ \mu\text{m}$ (UV $0.1\text{--}0.4$, visible $0.40\text{--}0.76$, IR $0.76\text{--}100\ \mu\text{m}$).
- **Prevost's theory:** Every body above $0\text{ K}$ radiates continuously; at equilibrium, emission equals absorption so net exchange is zero.
- **Blackbody:** Ideal diffuse absorber ($\alpha = 1$) and maximum emitter ($\varepsilon = 1$) at a given $T$ and $\lambda$. Approximated by an isothermal cavity with a small opening.
- **Emissivity ($\varepsilon$):** Ratio of actual to blackbody emissive power at the same temperature ($0 \le \varepsilon \le 1$).
- **Irradiation ($G$):** Total radiant flux incident on a surface ($\text{W/m}^2$).
- **$\alpha, \rho, \tau$:** Absorptivity, reflectivity, and transmissivity; opaque solids have $\tau = 0$.
- **Gray surface:** Surface with wavelength-independent properties ($\varepsilon_\lambda = \varepsilon$, $\alpha_\lambda = \alpha$).
- **Greenhouse effect:** Ordinary glass transmits short-wave solar radiation ($\lambda < 3\ \mu\text{m}$) but absorbs long-wave IR ($\lambda \approx 10\ \mu\text{m}$) emitted by indoor surfaces.
- **View factor ($F_{ij}$):** Fraction of diffuse radiation leaving surface $i$ that strikes $j$ directly. Flat/convex surfaces have $F_{ii} = 0$; concave surfaces have $F_{ii} > 0$.
- **Radiosity ($J_i$):** Total radiation flux leaving surface $i$ by emission plus reflection ($J_i = \varepsilon_i E_{bi} + (1-\varepsilon_i)G_i$).
- **Reradiating surface:** Adiabatic enclosure wall ($\dot{Q}_k = 0$) where $J_k = E_{bk}$ regardless of emissivity.
- **Radiation shield:** Thin low-emissivity sheet between surfaces adding two surface resistances and one space resistance in series.

![[rad-01-em-spectrum-blackbody.webp|420]]
*Figure 1: Spectral blackbody emissive power $E_{b\lambda}(\lambda,T)$ from $300\text{ K}$ to $5780\text{ K}$ with Wien peak locus.*

![[rad-02-surface-properties-greenhouse.webp|420]]
*Figure 2: (a) Energy balance $\alpha+\rho+\tau=1$. (b) Solar vs. IR bands and glass cutoff near $3\ \mu\text{m}$.*

## 2. Formulas

**Waves and Blackbody Laws** $$c = \lambda\nu = \frac{c_0}{n}, \qquad e = h\nu = \frac{hc}{\lambda}, \qquad E_b = \sigma T^4$$ $$E_{b\lambda} = \frac{C_1}{\lambda^5[\exp(C_2/\lambda T)-1]}, \qquad (\lambda T)_{\max} = 2897.8\ \mu\text{m}\cdot\text{K}, \qquad f_{\lambda_1\text{--}\lambda_2} = f_\lambda(\lambda_2 T) - f_\lambda(\lambda_1 T)$$ Constants: $c_0=2.998\times10^8\text{ m/s}$, $h=6.626\times10^{-34}\text{ J}\cdot\text{s}$, $\sigma=5.67\times10^{-8}\text{ W/m}^2\cdot\text{K}^4$ ($0.1714\times10^{-8}\text{ Btu/h}\cdot\text{ft}^2\cdot{}^\circ\text{R}^4$), $C_1=3.74177\times10^8\text{ W}\cdot\mu\text{m}^4/\text{m}^2$, $C_2=1.43878\times10^4\ \mu\text{m}\cdot\text{K}$. Older ALCO board keys sometimes use $\sigma=5.669\times10^{-8}$ and $+273$ ($\approx0.1\%$ shift).

**Properties and Kirchhoff's Law** $$\alpha+\rho+\tau=1 \quad(\text{opaque: }\alpha+\rho=1), \qquad \varepsilon_\lambda=\alpha_\lambda \text{ (always)}, \qquad \varepsilon=\alpha \text{ (gray)}$$

**View Factors and Hottel's Crossed-Strings (2-D)** $$A_i F_{ij} = A_j F_{ji}, \qquad \sum_{j=1}^N F_{ij} = 1, \qquad F_{1\to2} = \frac{\sum L_{\text{crossed}} - \sum L_{\text{uncrossed}}}{2L_1}$$

![[rad-03-view-factors-crossed-strings.webp|420]]
*Figure 3: (a) Concentric spheres view factors. (b) Hottel's crossed-strings for offset parallel plates.*

**Enclosure Exchange and Oppenheim Networks**

- Black enclosure: $\dot{Q}_{ij} = A_i F_{ij}\sigma(T_i^4 - T_j^4)$.
- Resistances ($\text{m}^{-2}$): $R_{si} = \dfrac{1-\varepsilon_i}{\varepsilon_i A_i}$, $R_{ij} = \dfrac{1}{A_i F_{ij}}$, $\dot{Q}_i = \dfrac{E_{bi}-J_i}{R_{si}}$, $\dot{Q}_{ij} = \dfrac{J_i-J_j}{R_{ij}}$.
- Two-surface diffuse-gray enclosure: $$\dot{Q}_{12} = \frac{\sigma(T_1^4 - T_2^4)}{\dfrac{1-\varepsilon_1}{\varepsilon_1 A_1} + \dfrac{1}{A_1 F_{12}} + \dfrac{1-\varepsilon_2}{\varepsilon_2 A_2}}$$
- Large parallel plates: $q''_{12} = \sigma(T_1^4-T_2^4)/\left(\frac{1}{\varepsilon_1}+\frac{1}{\varepsilon_2}-1\right)$.
- Small convex body in large room ($A_1/A_2\to0$): $\dot{Q}_{12} = \varepsilon_1 A_1\sigma(T_1^4-T_2^4)$.

![[rad-04-radiation-network-enclosures.webp|420]]
*Figure 4: (a) Two-surface gray network. (b) Triangular furnace with black, gray, and reradiating walls.*

**Radiation Shields and Combined Modes**

- One parallel shield: $q''_{12} = \sigma(T_1^4-T_2^4)/\left(\frac{1}{\varepsilon_1}+\frac{1}{\varepsilon_2}+\frac{1}{\varepsilon_{3,1}}+\frac{1}{\varepsilon_{3,2}}-2\right)$.
- $N$ equal-emissivity shields: $\dot{Q}_N/\dot{Q}_0 = 1/(N+1)$.
- Linearized radiation coefficient: $h_{\text{rad}}=\varepsilon\sigma(T_s^2+T_{\text{surr}}^2)(T_s+T_{\text{surr}})$; $h_{\text{comb}}=h_{\text{conv}}+h_{\text{rad}}$ when $T_{\text{surr}}=T_\infty$.
- Thermocouple error: $T_{\text{gas}} = T_{\text{tc}} + \dfrac{\varepsilon\sigma}{h}(T_{\text{tc}}^4 - T_{\text{wall}}^4)$.

![[rad-05-shields-combined-mode.webp|420]]
*Figure 5: (a) Remaining flux vs. shield count. (b) Bare $70\text{-mm}$ steam pipe loss per meter.*

> [!tip] Quick fact SI units: $T$ in $\text{K}$, $A$ in $\text{m}^2$, $\lambda$ in $\mu\text{m}$ for Planck/Wien, $E_b,G,J,q''$ in $\text{W/m}^2$, $\dot{Q}$ in $\text{W}$, $R_{si},R_{ij}$ in $\text{m}^{-2}$, $h_{\text{rad}}$ in $\text{W/m}^2\cdot\text{K}$.

## 3. Worked answers

**1. Blackbody emission and spectral power (Çengel Ex. 15-1)** Given: $D=0.20\text{ m}$, $T=800\text{ K}$, $\Delta t=300\text{ s}$, $\lambda=3\ \mu\text{m}$. $$E_b = (5.67\times10^{-8})(800)^4 = \boxed{23.22\text{ kW/m}^2}$$ $$Q = E_b(\pi D^2)\Delta t = (23{,}224.3)(0.12566\text{ m}^2)(300\text{ s}) = \boxed{875.5\text{ kJ}}$$ $$E_{b\lambda}(3\ \mu\text{m},800\text{ K}) = \frac{3.74177\times10^8}{3^5[\exp(1.43878\times10^4/2400)-1]} = \boxed{3845.9\text{ W/m}^2\cdot\mu\text{m}}$$

**2. Visible fraction and peak wavelength (Çengel Ex. 15-2)** Given: $T=2500\text{ K}$, visible band $0.40\text{--}0.76\ \mu\text{m}$. $$f_{\text{vis}} = f_\lambda(1900)-f_\lambda(1000) = 0.0521-0.0003 = \boxed{0.0518\ (5.18\%)}$$ $$\lambda_{\max} = \frac{2897.8\ \mu\text{m}\cdot\text{K}}{2500\text{ K}} = \boxed{1.159\ \mu\text{m}}$$

**3. Concentric spheres view factors (Çengel Ex. 15-4)** Given: $r_1=0.20\text{ m}$, $r_2=0.40\text{ m}$. $$F_{11}=\boxed{0}, \qquad F_{12}=1-0=\boxed{1}$$ $$F_{21}=(0.20/0.40)^2(1)=\boxed{0.25}, \qquad F_{22}=1-0.25=\boxed{0.75}$$

**4. Hottel's crossed-strings (Çengel Ex. 15-8)** Given: aligned parallel plates, $L_1=12\text{ cm}$, $b=5\text{ cm}$, gap $c=6\text{ cm}$. $$L_3=6.00\text{ cm},\quad L_4=\sqrt{7^2+6^2}=9.220\text{ cm},\quad L_5=\sqrt{5^2+6^2}=7.810\text{ cm},\quad L_6=\sqrt{12^2+6^2}=13.416\text{ cm}$$ $$F_{1\to2} = \frac{(7.810+13.416)-(6.00+9.220)}{2(12\text{ cm})} = \boxed{0.250}$$

**5. Three-surface furnace with reradiating wall (Çengel Ex. 15-12)** Given: equilateral triangle, $L=1\text{ m}$ ($A_1=A_2=A_3=1\text{ m}^2$, $F_{ij}=0.5$); $T_1=600\text{ K},\varepsilon_1=0.7$; $T_2=1000\text{ K},\varepsilon_2=1$; wall 3 adiabatic. $$R_{s1}=\frac{1-0.7}{0.7(1)}=0.4286\text{ m}^{-2}, \qquad R_{s2}=0, \qquad R_{12}=R_{13}=R_{23}=2.000\text{ m}^{-2}$$ $$R_{\text{tot}} = 0.4286 + \left(\frac{1}{2.0}+\frac{1}{4.0}\right)^{-1} = 1.7619\text{ m}^{-2}$$ $$\dot{Q}_{21} = \frac{56{,}700-7348.3}{1.7619} = \boxed{28.01\text{ kW/m}}$$ $$J_1 = 7348.3+(28{,}010)(0.4286) = 19{,}353\text{ W/m}^2, \qquad E_{b3}=\frac{19{,}353+56{,}700}{2}=38{,}026\text{ W/m}^2$$ $$T_3 = \left(\frac{38{,}026}{5.67\times10^{-8}}\right)^{1/4} = \boxed{905.0\text{ K}}$$

**6. Polished aluminum radiation shield (Holman Ex. 8-10)** Given: $T_1=800\text{ K},\varepsilon_1=0.3$; $T_2=400\text{ K},\varepsilon_2=0.8$; shield $\varepsilon_3=0.04$. $$R_{\text{no}}=\frac{1}{0.3}+\frac{1}{0.8}-1=3.5833, \qquad R_{\text{with}}=3.5833+\frac{2}{0.04}-1=52.5833$$ $$\text{Reduction} = 1-\frac{3.5833}{52.5833} = 1-0.0681 = \boxed{93.2\%}$$ $$T_3 = \left[\frac{25.25(800^4)+27.3333(400^4)}{52.5833}\right]^{1/4} = \boxed{676.9\text{ K}}$$

**7. Bare steam pipe combined loss (ME Board Oct. 1985)** Given: $D=0.070\text{ m}$, $T_s=473.15\text{ K}$, $T_\infty=T_{\text{surr}}=298.15\text{ K}$, $\varepsilon=0.80$, $h_{\text{conv}}=15\text{ W/m}^2\cdot\text{K}$. $$\dot{Q}_{\text{conv}}/L = (15)(0.21991\text{ m})(175\text{ K}) = \boxed{577.3\text{ W/m}}$$ $$\dot{Q}_{\text{rad}}/L = (0.80)(0.21991)(5.67\times10^{-8})(473.15^4-298.15^4) = \boxed{421.1\text{ W/m}}$$ $$\dot{Q}_{\text{tot}}/L = \boxed{998.4\text{ W/m}}\ (42.2\%\text{ rad}), \qquad h_{\text{rad}}=\frac{421.1}{(0.21991)(175)}=\boxed{10.94\text{ W/m}^2\cdot\text{K}}$$

**8. Thermocouple radiation error** Given: $\varepsilon=0.80$, $T_{\text{tc}}=600\text{ K}$, $T_{\text{wall}}=400\text{ K}$, $h=60\text{ W/m}^2\cdot\text{K}$. $$T_{\text{gas}} = 600 + \frac{(0.80)(5.67\times10^{-8})}{60}(600^4-400^4) = 600+78.6 = \boxed{678.6\text{ K}}$$

## 4. Traps

- **Celsius in $T^4$:** Using $200^4-25^4$ instead of $473.15^4-298.15^4$ underestimates flux by over an order of magnitude. Always convert to $\text{K}$ or ${}^\circ\text{R}$.
- **Writing $(T_1-T_2)^4$:** Stefan-Boltzmann always takes $(T_1^4-T_2^4)$, never the fourth power of the difference.
- **Using $\alpha=\varepsilon$ for sunlight:** Fails when source and surface temperatures differ sharply; keep $\alpha_{\text{sol}}$ separate from $\varepsilon_{\text{IR}}$.
- **Setting $F_{ij}=F_{ji}$ for unequal areas:** On concentric cylinders or spheres, $F_{12}=1$ while $F_{21}=A_1/A_2<1$. Use $A_i F_{ij}=A_j F_{ji}$.
- **Dropping $R_{si}$ on gray walls:** $J_i=E_{bi}$ holds only when $\varepsilon_i=1$ or $\dot{Q}_i=0$.
- **Carrying $\varepsilon_3$ on a reradiating wall:** Zero current crosses $R_{s3}$, so $\varepsilon_3$ cancels from $\dot{Q}_{12}$ and $T_3$.
- **Single-sided shield denominator:** A shield has two faces, so add $1/\varepsilon_{3,1}+1/\varepsilon_{3,2}$ and subtract $2$, not $1$.
