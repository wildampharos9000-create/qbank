---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: "Convection, radiation & combined heat transfer"
drill: ht-forced-and-natural-convection
board-subject: PIPE
tags:
  - heat-transfer
  - convection
  - pipe
  - reviewer
---

# Forced and Natural Convection Correlations - Reviewer

> [!abstract] What this lesson asks for
> - Identify convection mode (forced, natural, mixed), geometry, and property reference temperature ($T_f$, $T_b$, or $T_\infty$).
> - Compute $Re, Pr, Gr, Ra, Nu, Gz$ with the right $L_c$ and recover $h = Nu,k_f/L_c$.
> - Solve external forced flow over flat plates, cylinders, spheres, and tube banks.
> - Solve internal forced flow ($q''_s = \text{const}$ vs. $T_s = \text{const}$ LMTD/NTU, laminar $3.66/4.36$ and Hausen, turbulent Dittus-Boelter/Sieder-Tate/Gnielinski).
> - Solve natural convection on plates, cylinders, spheres, and enclosures, plus parallel radiation.

Full treatment, derivations, and every worked step: [[Forced and Natural Convection Correlations]].

## 1. Terms

- **Convection:** Heat transfer between a solid wall and a moving liquid or gas, combining molecular conduction across the stationary wall layer (no-slip condition) with bulk advection.
- **Convection coefficient ($h$):** Ratio $h = -k_f(\partial T/\partial y)_{y=0}/(T_s-T_\infty)$ in $\text{W/(m}^2\cdot\text{K)}$. Depends on flow regime, geometry, roughness, and fluid properties; higher viscosity lowers $Re$ and $Gr$, decreasing $h$.
- **Forced vs. natural convection:** Forced flow is driven by a pump, fan, or wind ($Re$ governs). Natural (free) convection is driven by gravity-induced buoyancy ($Gr$ and $Ra$ govern).
- **Nusselt number ($Nu = hL_c/k_f$):** Convective divided by conductive heat transfer across fluid layer $L_c$; $Nu=1$ is pure conduction. Uses fluid $k_f$, whereas Biot ($Bi=hL_c/k_s$) uses solid $k_s$.
- **Prandtl number ($Pr = \nu/\alpha = \mu c_p/k_f$):** Ratio of momentum to thermal diffusivity; laminar flat-plate scaling $\delta/\delta_t \approx Pr^{1/3}$ gives $\delta_t \gg \delta$ for liquid metals ($Pr \ll 1$), $\delta_t \approx \delta$ for gases ($Pr \approx 0.7\text{ to }1$), and $\delta_t \ll \delta$ for water or oils ($Pr \gg 1$).
- **Reference temperatures:** Film temperature $T_f=(T_s+T_\infty)/2$ for external forced and natural flow; bulk mean $T_b=(T_i+T_e)/2$ for internal pipes; freestream $T_\infty$ (with $\mu_s$ at $T_s$) for Whitaker's sphere formula.
- **Entry lengths ($L_h, L_t$):** Pipe inlet distance until velocity and thermal profiles become fully developed and $h_x$ reaches constant $h_{\text{fd}}$.
- **Boussinesq approximation:** Treats density as constant except in the buoyancy term $\rho_\infty-\rho = \rho\beta(T-T_\infty)$.
- **Richardson number ($\text{Ri} = Gr_L/Re_L^2$):** Classifies forced ($<0.1$), mixed ($0.1\text{ to }10$), and natural ($>10$) regimes.

![[conv-01-boundary-layers.webp|420]]
*Velocity vs. thermal boundary layer thickness for liquid metals ($Pr \ll 1$), gases ($Pr \approx 1$), and water or oils ($Pr \gg 1$).*

> [!tip] Quick fact Sanity-check $h$ ($\text{W/(m}^2\cdot\text{K)}$): free gases $2\text{ to }25$, free liquids $10\text{ to }1{,}000$, forced gases $25\text{ to }250$, forced liquids $50\text{ to }20{,}000$, phase change $2{,}500\text{ to }100{,}000$.

## 2. Formulas

**Dimensionless groups and analogies** ($L_c$ in $\text{m}$, $k_f$ in $\text{W/(m}\cdot\text{K)}$, $\nu$ in $\text{m}^2/\text{s}$, $T_f$ in $\text{K}$ for $\beta$)

$$Nu=\frac{hL_c}{k_f},\quad Re=\frac{VL_c}{\nu}=\frac{4\dot{m}}{\pi D\mu},\quad Pr=\frac{\mu c_p}{k_f},\quad Gr=\frac{g\beta|T_s-T_\infty|L_c^3}{\nu^2},\quad Ra=Gr\cdot Pr$$

- Ideal gas expansion: $\beta=1/T_f,(\text{K})$. Gas altitude viscosity: $\nu(P)=\nu_{1,\text{atm}}/P,(\text{atm})$.
- $St=Nu/(Re,Pr)$, $Pe=Re,Pr$, $Gz=(D/L)Re_D Pr$. Chilton-Colburn ($0.6<Pr<60$): $St\cdot Pr^{2/3}=C_f/2=f/8$.

**External forced convection** (properties at $T_f$, except Whitaker at $T_\infty$)

![[conv-02-flat-plate-regimes.webp|420]]
*Flat-plate boundary-layer transition at $Re_{cr}=5\times 10^5$ and local $h_x$ curve.*

- Flat plate ($T_s=\text{const}$): laminar ($Re_L\le 5\times 10^5$) $Nu_x=0.332Re_x^{1/2}Pr^{1/3}$, $Nu_L=0.664Re_L^{1/2}Pr^{1/3}$ ($h_{\text{avg}}=2h_L$); turbulent ($5\times 10^5\le Re_L\le 10^7$) $Nu_L=0.037Re_L^{4/5}Pr^{1/3}$; mixed ($5\times 10^5<Re_L\le 10^7$): $$Nu_L=\left(0.037Re_L^{4/5}-871\right)Pr^{1/3}$$
- Flat plate ($q''_s=\text{const}$): laminar $Nu_x=0.453Re_x^{1/2}Pr^{1/3}$; turbulent $Nu_x=0.0308Re_x^{4/5}Pr^{1/3}$.
- Cylinder, Churchill-Bernstein ($Re_D Pr>0.2$): $$Nu_D=0.3+\frac{0.62Re_D^{1/2}Pr^{1/3}}{\left[1+(0.4/Pr)^{2/3}\right]^{1/4}}\left[1+\left(\frac{Re_D}{282{,}000}\right)^{5/8}\right]^{4/5}$$
- Cylinder, Hilpert: $Nu_D=CRe_D^mPr^{1/3}$ ($Re_D$ $40\text{ to }4{,}000$: $0.683,0.466$; $4{,}000\text{ to }40{,}000$: $0.193,0.618$; $40{,}000\text{ to }400{,}000$: $0.027,0.805$).
- Sphere, Whitaker ($T_\infty$ properties, $\mu_s$ at $T_s$): $Nu_D=2+(0.4Re_D^{1/2}+0.06Re_D^{2/3})Pr^{0.4}(\mu_\infty/\mu_s)^{1/4}$.
- Tube banks: use $V_{\max}=[S_T/(S_T-D)]V$ (in-line), or max of $[S_T/(S_T-D)]V$ and $[S_T/(2(S_D-D))]V$ (staggered).

**Internal forced convection** (properties at $T_b$; ducts use $D_h=4A_c/p$)

![[conv-05-internal-bc-profiles.webp|420]]
*Axial $T_s(x)$ and $T_m(x)$ profiles for $q''_s=\text{const}$ vs. $T_s=\text{const}$.*

- Entry lengths: laminar ($Re_D\le 2300$, board $2000$) $L_h\approx 0.05Re_D D$, $L_t\approx 0.05Re_D Pr D$; turbulent ($Re_D\ge 10^4$) $L_h\approx L_t\approx 10D$.
- Energy balance: $\dot{Q}=\dot{m}c_p(T_e-T_i)$. Constant flux: $T_s(x)-T_m(x)=q''_s/h$.
- Isothermal wall ($\text{NTU}=hA_s/(\dot{m}c_p)$): $$T_e=T_s-(T_s-T_i)\exp(-\text{NTU}),\qquad \dot{Q}=hA_s\Delta T_{\ln},\qquad \Delta T_{\ln}=\frac{\Delta T_i-\Delta T_e}{\ln(\Delta T_i/\Delta T_e)}$$
- Fully developed laminar: circular tube $Nu_D=3.66$ ($T_s=\text{const}$), $4.36$ ($q''_s=\text{const}$); square $2.98/3.61$; parallel plates $7.54/8.24$.
- Developing laminar ($T_s=\text{const}$): Hausen $Nu_D=3.66+0.065Gz/(1+0.04Gz^{2/3})$; Sieder-Tate ($Gz>10$) $Nu_D=1.86Gz^{1/3}(\mu_b/\mu_s)^{0.14}$.
- Turbulent Dittus-Boelter ($Re_D\ge 10^4$, $0.7\le Pr\le 160$, $L/D\ge 10$): $$Nu_D=0.023Re_D^{0.8}Pr^n \qquad (n=0.4\text{ heating }T_s>T_b;; n=0.3\text{ cooling }T_s<T_b)$$
- Turbulent Sieder-Tate: $Nu_D=0.027Re_D^{0.8}Pr^{1/3}(\mu_b/\mu_s)^{0.14}$.
- Turbulent Gnielinski ($3{,}000\le Re_D\le 5\times 10^6$, $f=(0.790\ln Re_D-1.64)^{-2}$): $$Nu_D=\frac{(f/8)(Re_D-1000)Pr}{1+12.7(f/8)^{1/2}(Pr^{2/3}-1)}$$

**Natural, enclosure, and mixed convection** (properties at $T_f$)

![[conv-07-natural-convection-orientations.webp|420]]
*Buoyancy plumes and $L_c$ for vertical plates, horizontal hot-up and hot-down plates, and cylinders.*

| Geometry | $L_c$ | Correlation |
| :---- | :---- | :---- |
| Vertical plate (lam / turb) | $L$ | $0.59Ra_L^{1/4}$ ($10^4\text{ to }10^9$) / $0.10Ra_L^{1/3}$ ($10^9\text{ to }10^{13}$) |
| Vertical plate (Churchill-Chu) | $L$ | ${0.825+0.387Ra_L^{1/6}/[1+(0.492/Pr)^{9/16}]^{8/27}}^2$ |
| Horiz. hot up / cold down | $A_s/p$ | $0.54Ra_L^{1/4}$ ($10^4\text{ to }10^7$) / $0.15Ra_L^{1/3}$ ($10^7\text{ to }10^{11}$) |
| Horiz. hot down / cold up | $A_s/p$ | $0.27Ra_L^{1/4}$ ($10^5\text{ to }10^{11}$) |
| Horiz. cylinder ($Ra_D\le 10^{12}$) | $D$ | ${0.60+0.387Ra_D^{1/6}/[1+(0.559/Pr)^{9/16}]^{8/27}}^2$ |
| Sphere ($Ra_D\le 10^{11}$, $Pr\ge 0.7$) | $D$ | $2+0.589Ra_D^{1/4}/[1+(0.469/Pr)^{9/16}]^{4/9}$ |

- Inclined plate ($\theta\le 60{}^\circ$ from vertical): use $g\cos\theta$. Vertical cylinder acts as vertical plate if $D\ge 35L/Gr_L^{1/4}$.
- Holman air ($1\ \text{atm}$, $h$ in $\text{W/(m}^2\cdot\text{K)}$): vertical $1.42(\Delta T/L)^{1/4}$ or $1.31\Delta T^{1/3}$; horiz. cyl $1.32(\Delta T/D)^{1/4}$ or $1.24\Delta T^{1/3}$; hot-up $1.32(\Delta T/L)^{1/4}$ or $1.52\Delta T^{1/3}$; hot-down $0.59(\Delta T/L)^{1/4}$.
- Enclosures: $\dot{Q}=k,Nu,A(T_1-T_2)/L$; heated from above $Nu=1$; from below $Nu=1$ until $Ra_L>1708$; vertical cavity $Nu=0.22[Pr/(0.2+Pr)\cdot Ra_L]^{0.28}(H/L)^{-1/4}$.
- Mixed ($0.1\le Gr_L/Re_L^2\le 10$): $Nu_{\text{comb}}=(Nu_{\text{forced}}^n\pm Nu_{\text{natural}}^n)^{1/n}$ ($+$ assisting/crossflow, $-$ opposing; $n=3$ vertical).
- Parallel radiation: $\dot{Q}_{\text{total}}=\dot{Q}_{\text{conv}}+\varepsilon\sigma A_s(T_s^4-T_{\text{surr}}^4)$, $\sigma=5.67\times 10^{-8}\ \text{W/(m}^2\cdot\text{K}^4)$.

![[conv-08-mixed-convection-map.webp|420]]
*Richardson number ($Gr_L/Re_L^2$) regime map for forced, mixed, and natural convection.*

## 3. Worked answers

**1. Altitude flat plate (Çengel Ex. 12-2):** Air ($83.4\ \text{kPa}$, $20{}^\circ\text{C}$, $8\ \text{m/s}$) over a $1.5\ \text{m}\times 6\ \text{m}$ plate at $140{}^\circ\text{C}$. Find $\dot{Q}$ along (a) $6\ \text{m}$ and (b) $1.5\ \text{m}$.

- $T_f=80{}^\circ\text{C}$: $k=0.02953\ \text{W/(m}\cdot\text{K)}$, $Pr=0.7154$, $\nu_{1,\text{atm}}=2.097\times 10^{-5}\ \text{m}^2/\text{s}$.
- $P=83.4/101.325=0.8231\ \text{atm}\Rightarrow \nu=2.097\times 10^{-5}/0.8231=2.548\times 10^{-5}\ \text{m}^2/\text{s}$; $A_s=9.0\ \text{m}^2$.
- (a) $Re_L=(8)(6)/(2.548\times 10^{-5})=1.884\times 10^6$ (mixed); $Nu_L=[0.037(1.884\times 10^6)^{0.8}-871](http://0.7154)^{1/3}=2687$.
- $h_a=(2687)(0.02953)/6=13.22\ \text{W/(m}^2\cdot\text{K)}\Rightarrow \dot{Q}_a=(13.22)(9.0)(120)=\boxed{14.3\ \text{kW}}$.
- (b) $Re_L=(8)(1.5)/(2.548\times 10^{-5})=4.710\times 10^5$ (laminar); $Nu_L=0.664(4.710\times 10^5)^{0.5}(0.7154)^{1/3}=407.6$.
- $h_b=(407.6)(0.02953)/1.5=8.02\ \text{W/(m}^2\cdot\text{K)}\Rightarrow \dot{Q}_b=(8.02)(9.0)(120)=\boxed{8.67\ \text{kW}}$.

**2. Isothermal tube LMTD (Çengel Ex. 13-1):** Water ($\dot{m}=0.3\ \text{kg/s}$, $c_p=4{,}187\ \text{J/(kg}\cdot\text{K)}$) in a $D=0.025\ \text{m}$ tube heated from $15{}^\circ\text{C}$ to $115{}^\circ\text{C}$ at $T_s=120{}^\circ\text{C}$, $h=800\ \text{W/(m}^2\cdot\text{K)}$. Find $L$.

- $\dot{Q}=(0.3\ \text{kg/s})(4{,}187\ \text{J/(kg}\cdot\text{K)})(100\ \text{K})=125{,}610\ \text{W}$.
- $\Delta T_i=105{}^\circ\text{C}$, $\Delta T_e=5{}^\circ\text{C}\Rightarrow \Delta T_{\ln}=(105-5)/\ln(105/5)=32.85{}^\circ\text{C}$.
- $A_s=125{,}610/[(800)(32.85)]=4.780\ \text{m}^2\Rightarrow L=4.780/[\pi(0.025)]=\boxed{60.9\ \text{m}}$.

**3. Turbulent water, constant flux (Çengel Ex. 13-5):** Water at $10\ \text{L/min}$ in a $D=0.03\ \text{m}$, $L=5\ \text{m}$ tube heated from $15{}^\circ\text{C}$ to $65{}^\circ\text{C}$. Find $\dot{Q}$ and $T_{s,\text{exit}}$.

- $T_b=40{}^\circ\text{C}$: $\rho=992.1\ \text{kg/m}^3$, $c_p=4{,}179\ \text{J/(kg}\cdot\text{K)}$, $k=0.631\ \text{W/(m}\cdot\text{K)}$, $\nu=0.658\times 10^{-6}\ \text{m}^2/\text{s}$, $Pr=4.32$.
- $\dot{V}=1.667\times 10^{-4}\ \text{m}^3/\text{s}$, $\dot{m}=0.1653\ \text{kg/s}\Rightarrow \dot{Q}=(0.1653)(4{,}179)(50)=\boxed{34.6\ \text{kW}}$.
- $q''_s=34{,}550/[\pi(0.03)(5)]=73{,}320\ \text{W/m}^2$; $V_{\text{avg}}=\dot{V}/(\pi D^2/4)=0.2358\ \text{m/s}$.
- $Re_D=(0.2358)(0.03)/(0.658\times 10^{-6})=10{,}750$ (turbulent); $Nu_D=0.023(10{,}750)^{0.8}(4.32)^{0.4}=69.4$.
- $h=(69.4)(0.631)/0.03=1{,}459\ \text{W/(m}^2\cdot\text{K)}\Rightarrow T_{s,\text{exit}}=65+73{,}320/1{,}459=\boxed{115.3{}^\circ\text{C}}$.

**4. Developing laminar oil tube:** Oil ($\dot{m}=0.05\ \text{kg/s}$, $k=0.1444\ \text{W/(m}\cdot\text{K)}$, $\mu=0.2177\ \text{kg/(m}\cdot\text{s)}$, $Pr=2962$) in a $D=0.02\ \text{m}$, $L=4\ \text{m}$ isothermal tube. Compare $h_{\text{fd}}$ and Hausen $h_{\text{dev}}$.

- $Re_D=4(0.05)/[\pi(0.02)(0.2177)]=14.62$; $L_t=0.05(14.62)(2962)(0.02)=43.3\ \text{m}\gg 4\ \text{m}$.
- $h_{\text{fd}}=3.66(0.1444)/0.02=\boxed{26.4\ \text{W/(m}^2\cdot\text{K)}}$.
- $Gz=(0.02/4)(14.62)(2962)=216.5\Rightarrow Nu_D=3.66+0.065(216.5)/[1+0.04(216.5)^{2/3}]=9.42$.
- $h_{\text{dev}}=9.42(0.1444)/0.02=\boxed{68.0\ \text{W/(m}^2\cdot\text{K)}}$.

**5. Horizontal pipe natural convection and radiation (Çengel Ex. 14-1):** $L=6\ \text{m}$, $D=0.08\ \text{m}$ pipe at $70{}^\circ\text{C}$, $\varepsilon=0.80$, in $20{}^\circ\text{C}$ room air. Find $\dot{Q}_{\text{nat}}$, $\dot{Q}_{\text{rad}}$, and $\dot{Q}_{\text{total}}$.

- $T_f=45{}^\circ\text{C}=318.15\ \text{K}$, $\beta=3.143\times 10^{-3}\ \text{K}^{-1}$, $k=0.02699\ \text{W/(m}\cdot\text{K)}$, $\nu=1.749\times 10^{-5}\ \text{m}^2/\text{s}$, $Pr=0.7241$.
- $Ra_D=[(9.81)(3.143\times 10^{-3})(50)(0.08)^3/(1.749\times 10^{-5})^2](http://0.7241)=1.869\times 10^6$.
- Churchill-Chu: $Nu_D={0.60+0.387(1.869\times 10^6)^{1/6}/[1+(0.559/0.7241)^{9/16}]^{8/27}}^2=17.40$.
- $h=(17.40)(0.02699)/0.08=5.87\ \text{W/(m}^2\cdot\text{K)}$; $A_s=\pi(0.08)(6)=1.508\ \text{m}^2$.
- $\dot{Q}_{\text{nat}}=(5.87)(1.508)(50)=\boxed{443\ \text{W}}$ (Holman check: $h=1.32(50/0.08)^{1/4}=6.60\ \text{W/(m}^2\cdot\text{K)}$).
- $\dot{Q}_{\text{rad}}=(0.80)(5.67\times 10^{-8})(1.508)(343.15^4-293.15^4)=\boxed{443\ \text{W}}\Rightarrow \dot{Q}_{\text{total}}=\boxed{886\ \text{W}}$.

## 4. Traps

- **Celsius in $\beta=1/T_f$:** Always convert $T_f$ to Kelvin for ideal gases; using ${}^\circ\text{C}$ inflates $Ra$ roughly sevenfold near room temperature.
- **Swapping $k_f$ and $k_s$ in $Nu$:** $Nu=hL_c/k_f$ always uses fluid conductivity, never wall conductivity.
- **Dittus-Boelter exponent $n$:** $n=0.4$ when the tube fluid is heated ($T_s>T_b$); $n=0.3$ when cooled ($T_s<T_b$).
- **Arithmetic $\Delta T$ in isothermal tubes:** Always use $\Delta T_{\ln}$ when $\Delta T_i/\Delta T_e>1.5$; arithmetic mean overestimates $\dot{Q}$ heavily.
- **Dropping $-871$ on mixed flat plates:** For $5\times 10^5<Re_L<5\times 10^6$, pure turbulent $0.037Re_L^{0.8}Pr^{1/3}$ overestimates $h$ by 25% to 40%.
- **Wrong $L_c$ on horizontal plates or $h$ recovery:** Horizontal natural-convection plates use $L_c=A_s/p$ ($a/4$ for a square), and $h=Nu,k_f/L_c$ must reuse the exact $L_c$ from $Re$ or $Ra$.
- **Unadjusted gas $\nu$ at altitude:** Divide $\nu_{1,\text{atm}}$ by $P,(\text{atm})$ before computing $Re$ or $Gr$.
- **Film temperature in Whitaker's sphere formula:** Evaluate $k,\nu,Pr,\mu_\infty$ at freestream $T_\infty$, and only $\mu_s$ at $T_s$.
- **Ignoring radiation in still air:** Near room temperature, $h_{\text{rad}}\approx 4\text{ to }6\ \text{W/(m}^2\cdot\text{K)}$ rivals natural convection; add $\dot{Q}_{\text{rad}}$ whenever $\varepsilon$ is given.
- **Pipe vs. plate cutoffs and short oil tubes:** Pipes transition at $Re_D\approx 2300$ (board $2000$), plates at $5\times 10^5$. For laminar oil tubes, check $L<L_t=0.05Re_D Pr D$ before assuming $Nu=3.66$.
