---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: Conduction
drill: ht-extended-surfaces-fins-and
board-subject: PIPE
tags:
  - heat-transfer
  - conduction
  - fins
  - extended-surfaces
  - transient-conduction
  - biot-number
  - heisler-charts
  - pipe
  - reviewer
---
# Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler) - Reviewer

> [!abstract] What this lesson asks for
> - Compute fin parameter $m$, corrected length $L_c$, and heat loss $\dot{Q}_{\text{fin}}$ for standard tip conditions.
> - Evaluate fin efficiency $\eta_{\text{fin}}$, effectiveness $\varepsilon_{\text{fin}}$, overall efficiency $\eta_o$, and resistance $R_{t,o}$.
> - Check $\text{Bi}=hL_c/k$ ($L_c=V/A_s$) for lumped capacitance ($\text{Bi}\le 0.1$), then solve for $T(t)$, $t$, $\tau$, and $Q$.
> - Apply one-term equations or Heisler/Gröber charts (using $L$ or $r_0$) when $\text{Bi}>0.1$ and $\text{Fo}>0.2$.
> - Solve semi-infinite solids with $\text{erf}/\text{erfc}$ and combine 1-D shapes via product solutions.

Full treatment, derivations, tables, and all eight worked examples: [[Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler)]].

## 1. Terms

- **Extended surface (fin):** A thin plate, ring, or pin attached to a wall to add surface area $A_s$ and increase convection into a low-$h$ gas stream.
- **Excess temperature ($\theta$):** Local temperature above the ambient fluid, $\theta(x)=T(x)-T_\infty$, with base value $\theta_b=T_b-T_\infty$.
- **Fin parameter ($m$):** Decay rate constant $m=\sqrt{hp/(kA_c)}$ ($\text{m}^{-1}$). The product $mL$ measures how fast temperature drops along the fin.
- **Corrected fin length ($L_c$):** Extended length $L_c=L+A_c/p$ that folds tip convection into the adiabatic-tip formula.
- **Fin efficiency ($\eta_{\text{fin}}$):** Ratio of actual fin heat transfer to the ideal rate if the whole fin sat at $T_b$. Strictly between $0$ and $1$.
- **Fin effectiveness ($\varepsilon_{\text{fin}}$):** Ratio of fin heat transfer to bare base heat transfer. Below $1$, the fin insulates; practical designs target $\varepsilon_{\text{fin}}\ge 2$.
- **Overall surface efficiency ($\eta_o$):** Area-weighted efficiency of a finned array (fins plus bare gaps), giving $R_{t,o}=1/(\eta_o h A_{\text{total}})$.
- **Thermal diffusivity ($\alpha$):** $\alpha=k/(\rho c_p)$ ($\text{m}^2/\text{s}$), comparing conduction rate to volumetric heat storage.
- **Biot number ($\text{Bi}$):** Ratio of internal solid conduction resistance to external convection resistance, $\text{Bi}=hL_c/k_{\text{solid}}$. For $\text{Bi}\le 0.1$, internal variation stays under $5\%$ and lumped capacitance holds.
- **Thermal time constant ($\tau$):** $\tau=\rho V c_p/(hA_s)=R_{\text{conv}}C_{\text{th}}$ ($\text{s}$). At $t=\tau$, a lumped body completes $63.2\%$ of its temperature step ($95.0\%$ at $3\tau$; $99.0\%$ at $4.605\tau$).
- **Fourier number ($\text{Fo}$):** Dimensionless time, $\text{Fo}=\alpha t/L^2$ (plane wall) or $\alpha t/r_0^2$ (cylinder or sphere).
- **Semi-infinite solid:** A body thick enough that a disturbance at $x=0$ has not reached the far face ($\text{Fo}<0.05$), governed by $\eta=x/(2\sqrt{\alpha t})$ and $\text{erf}(\eta)$.

![[ext-trans-01-fin-control-volume.webp|420]]
*Figure 1. Straight-fin control volume and axial temperature decay ($mL=1.5$). Reading pack Section 1.*

## 2. Formulas

### Straight fins (constant $A_c$, $p$, $k$, $h$)

$$m=\sqrt{\frac{hp}{kA_c}}, \qquad M=\sqrt{hpkA_c}\,(T_b-T_\infty)=kA_cm\theta_b$$

- Plate fin ($w\gg t$): $m=\sqrt{2h/(kt)}$, $L_c=L+t/2$.
- Pin fin (diameter $D$): $m=\sqrt{4h/(kD)}$, $L_c=L+D/4$.
- Annular fin ($r_1,r_2,t$): $r_{2c}=r_2+t/2$, $L_c=(r_2-r_1)+t/2$, $A_p=L_ct$, $\xi=L_c^{3/2}\sqrt{h/(kA_p)}$.

| Tip condition ($x=L$) | Profile $\theta(x)/\theta_b$ | Heat rate $\dot{Q}_{\text{fin}}$ (W) |
| :--- | :--- | :--- |
| Long fin ($mL\ge 5$) | $e^{-mx}$ | $M$ |
| Adiabatic / corrected ($L_c$) | $\cosh[m(L_c-x)]/\cosh(mL_c)$ | $M\tanh(mL_c)$ |
| Exact convective | $\dfrac{\cosh[m(L-x)]+(h/mk)\sinh[m(L-x)]}{\cosh(mL)+(h/mk)\sinh(mL)}$ | $M\dfrac{\sinh(mL)+(h/mk)\cosh(mL)}{\cosh(mL)+(h/mk)\sinh(mL)}$ |
| Specified tip $\theta_L$ | $\dfrac{(\theta_L/\theta_b)\sinh(mx)+\sinh[m(L-x)]}{\sinh(mL)}$ | $M\dfrac{\cosh(mL)-\theta_L/\theta_b}{\sinh(mL)}$ |

### Fin performance and arrays

$$\eta_{\text{fin}}=\frac{\dot{Q}_{\text{fin}}}{hA_{\text{fin}}(T_b-T_\infty)}=\frac{\tanh(mL_c)}{mL_c}\text{ (uniform }A_c\text{)}$$

$$\varepsilon_{\text{fin}}=\frac{\dot{Q}_{\text{fin}}}{hA_b(T_b-T_\infty)}=\frac{A_{\text{fin}}}{A_b}\eta_{\text{fin}}, \qquad \varepsilon_{\text{fin,long}}=\sqrt{\frac{kp}{hA_c}}$$

$$\eta_o=1-\frac{A_{\text{fin,total}}}{A_{\text{total}}}(1-\eta_{\text{fin}}), \qquad R_{t,o}=\frac{1}{\eta_o h A_{\text{total}}}$$

Here $A$ is in $\text{m}^2$, $h$ in $\text{W/m}^2\cdot\text{K}$, and $R_{t,o}$ in $\text{K/W}$.

![[ext-trans-03-fin-efficiency-curves.webp|420]]
*Figure 2. Straight and circular annular fin efficiency curves. Reading pack Section 3.*

### Lumped-capacitance transient conduction ($\text{Bi}\le 0.1$)

$$\text{Bi}=\frac{hL_c}{k_{\text{solid}}}, \qquad L_c=\frac{V}{A_s}, \qquad b=\frac{h}{\rho c_p L_c}=\frac{1}{\tau}$$

- $L_c$: plane wall (thickness $2L$, both faces exposed) $=L$; cylinder $=r_0/2$; sphere $=r_0/3$; cube $=a/6$.
- Temperature and heat removed (keep $c_p$ in $\text{J/kg}\cdot\text{K}$ with $h$ in $\text{W/m}^2\cdot\text{K}$):

$$\frac{T(t)-T_\infty}{T_i-T_\infty}=e^{-bt}=e^{-t/\tau}, \qquad Q(t)=mc_p[T(t)-T_i]=Q_{\max}(1-e^{-bt})$$

![[ext-trans-04-biot-lumped-capacitance.webp|420]]
*Figure 3. Internal slab profiles by $\text{Bi}$ (left) and lumped decay marking $1\tau$, $3\tau$, $4.61\tau$ (right). Reading pack Section 4.*

### One-term approximation and Heisler charts ($\text{Fo}>0.2$)

Use **half-thickness $L$** (wall) or **outer radius $r_0$** (cylinder, sphere) in both $\text{Bi}$ and $\text{Fo}$. All $\lambda_1$ are in **radians**.

$$\text{Fo}=\frac{\alpha t}{L^2}\text{ or }\frac{\alpha t}{r_0^2}, \qquad \alpha=\frac{k}{\rho c_p}, \qquad \theta_0=\frac{T_0-T_\infty}{T_i-T_\infty}=A_1 e^{-\lambda_1^2\text{Fo}}$$

- Wall: $\theta(x,t)=\theta_0\cos(\lambda_1 x/L)$, $Q/Q_{\max}=1-\theta_0(\sin\lambda_1)/\lambda_1$.
- Cylinder: $\theta(r,t)=\theta_0 J_0(\lambda_1 r/r_0)$, $Q/Q_{\max}=1-2\theta_0 J_1(\lambda_1)/\lambda_1$.
- Sphere: $\theta(r,t)=\theta_0\dfrac{\sin(\lambda_1 r/r_0)}{\lambda_1 r/r_0}$, $Q/Q_{\max}=1-3\theta_0\dfrac{\sin\lambda_1-\lambda_1\cos\lambda_1}{\lambda_1^3}$.
- Heisler chart (a) uses **$1/\text{Bi}$**, not $\text{Bi}$.

![[ext-trans-05-heisler-midplane-chart.webp|420]]
*Figure 4. Heisler centerline chart for an infinite cylinder ($\theta_0$ vs. $\text{Fo}$ for constant $1/\text{Bi}$). Reading pack Section 5.*

### Semi-infinite solid (constant $T_s$) and 2-D product solutions

$$\frac{T(x,t)-T_s}{T_i-T_s}=\text{erf}\!\left(\frac{x}{2\sqrt{\alpha t}}\right), \qquad \frac{T(x,t)-T_i}{T_s-T_i}=\text{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right), \qquad q''_s(t)=\frac{k(T_s-T_i)}{\sqrt{\pi\alpha t}}$$

$$\theta_{\text{2D}}=\theta_1\theta_2, \qquad \left(\frac{Q}{Q_{\max}}\right)_{\text{2D}}=\left(\frac{Q}{Q_{\max}}\right)_1+\left(\frac{Q}{Q_{\max}}\right)_2\left[1-\left(\frac{Q}{Q_{\max}}\right)_1\right]$$

![[ext-trans-07-multidim-product-solution.webp|420]]
*Figure 5. Short-cylinder decomposition into a plane wall ($2L=H$) and infinite cylinder ($r_0=D/2$). Reading pack Section 6.*

## 3. Worked answers

### 1. Straight aluminum plate fin (per unit depth)
Given: $k=200\text{ W/m}\cdot{}^\circ\text{C}$, $t=3.0\text{ mm}$, $L=7.5\text{ cm}$, $w=1.0\text{ m}$, $T_b=300^\circ\text{C}$, $T_\infty=50^\circ\text{C}$, $h=10\text{ W/m}^2\cdot{}^\circ\text{C}$.
$$L_c=0.075\text{ m}+(0.0030\text{ m})/2=0.0765\text{ m}$$
$$m=\sqrt{\frac{2(10)}{(200)(0.0030)}}=5.7735\text{ m}^{-1}, \qquad mL_c=0.4417$$
$$M=(200)(3.0\times 10^{-3}\text{ m}^2)(5.7735)(250^\circ\text{C})=866.0\text{ W/m}$$
$$\dot{Q}_{\text{fin}}=866.0\tanh(0.4417)=\boxed{359.4\text{ W/m}}, \qquad \eta_{\text{fin}}=\frac{\tanh(0.4417)}{0.4417}=\boxed{94.0\%}$$

### 2. Spherical thermocouple response time (99% step)
Given: $D=1\text{ mm}$, $k=35\text{ W/m}\cdot{}^\circ\text{C}$, $\rho=8500\text{ kg/m}^3$, $c_p=320\text{ J/kg}\cdot{}^\circ\text{C}$, $h=210\text{ W/m}^2\cdot{}^\circ\text{C}$.
$$L_c=D/6=1.667\times 10^{-4}\text{ m}, \qquad \text{Bi}=\frac{(210)(1.667\times 10^{-4})}{35}=0.00100\le 0.1$$
$$b=\frac{210}{(8500)(320)(1.667\times 10^{-4})}=0.4632\text{ s}^{-1}, \qquad \tau=2.16\text{ s}$$
$$t=-\frac{\ln(0.01)}{0.4632\text{ s}^{-1}}=\boxed{9.94\text{ s}}$$

### 3. Long stainless-steel shaft (one-term cylinder)
Given: $D=20\text{ cm}$ ($r_0=0.10\text{ m}$), $k=14.9\text{ W/m}\cdot{}^\circ\text{C}$, $\rho=7900\text{ kg/m}^3$, $c_p=477\text{ J/kg}\cdot{}^\circ\text{C}$, $\alpha=3.95\times 10^{-6}\text{ m}^2/\text{s}$, $T_i=600^\circ\text{C}$, $T_\infty=200^\circ\text{C}$, $h=80\text{ W/m}^2\cdot{}^\circ\text{C}$, $t=2700\text{ s}$.
$$\text{Bi}_{\text{lump}}=\frac{(80)(0.05)}{14.9}=0.268>0.1\text{ (use one-term)}$$
$$\text{Bi}=\frac{(80)(0.10)}{14.9}=0.5369, \qquad \text{Fo}=\frac{(3.95\times 10^{-6})(2700)}{0.10^2}=1.0665>0.2$$
At $\text{Bi}=0.5369$: $\lambda_1=0.9706\text{ rad}$, $A_1=1.1218$, $J_0(\lambda_1)=0.7780$, $J_1(\lambda_1)=0.4304$.
$$\theta_0=1.1218\,e^{-(0.9706)^2(1.0665)}=0.4107 \implies T_0=200+0.4107(400)=\boxed{364.3^\circ\text{C}}$$
$$T_s=200+(0.4107)(0.7780)(400)=\boxed{327.8^\circ\text{C}}$$
$$Q_{\max}=(7900)\pi(0.10^2)(1.0)(0.477)(400)=47{,}354\text{ kJ/m}$$
$$Q=\left[1-2(0.4107)\frac{0.4304}{0.9706}\right](47{,}354\text{ kJ/m})=\boxed{30.1\text{ MJ/m}}$$

### 4. Soil burial depth (semi-infinite solid)
Given: $T_i=15^\circ\text{C}$, $T_s=-10^\circ\text{C}$, $T=0^\circ\text{C}$, $\alpha=0.15\times 10^{-6}\text{ m}^2/\text{s}$, $t=90\text{ days}=7.776\times 10^6\text{ s}$.
$$\text{erfc}(\eta)=\frac{0-15}{-10-15}=0.6000 \implies \eta=0.3708$$
$$x=2(0.3708)\sqrt{(0.15\times 10^{-6})(7.776\times 10^6)}=\boxed{0.801\text{ m}}$$

### 5. Short brass cylinder (2-D product)
Given: $D=10\text{ cm}$ ($r_0=0.05\text{ m}$), $H=12\text{ cm}$ ($L=0.06\text{ m}$), $k=110\text{ W/m}\cdot{}^\circ\text{C}$, $\rho=8530\text{ kg/m}^3$, $c_p=380\text{ J/kg}\cdot{}^\circ\text{C}$, $\alpha=33.9\times 10^{-6}\text{ m}^2/\text{s}$, $T_i=120^\circ\text{C}$, $T_\infty=25^\circ\text{C}$, $h=60\text{ W/m}^2\cdot{}^\circ\text{C}$, $t=900\text{ s}$.
- Wall ($\text{Bi}_w=0.03273$, $\text{Fo}_w=8.475$): $\theta_{w,0}=0.7642$, $(Q/Q_{\max})_w=0.2399$.
- Cylinder ($\text{Bi}_c=0.02727$, $\text{Fo}_c=12.204$): $\theta_{c,0}=0.5196$, $(Q/Q_{\max})_c=0.4839$.
$$T(0,0,t)=25+(0.7642)(0.5196)(95)=\boxed{62.7^\circ\text{C}}$$
$$Q_{\max}=(8530)\pi(0.05^2)(0.12)(0.380)(95)=290.2\text{ kJ}$$
$$Q=[0.2399+0.4839(1-0.2399)](290.2\text{ kJ})=\boxed{176.4\text{ kJ}}$$

## 4. Traps

1. **Wrong $c_p$ unit:** Keep $c_p$ in $\text{J/kg}\cdot\text{K}$ (not $\text{kJ/kg}\cdot\text{K}$) inside $b=h/(\rho c_p L_c)$ and $\alpha=k/(\rho c_p)$.
2. **Wrong characteristic length:** Lumped capacitance uses $L_c=V/A_s$ ($r_0/2$ cylinder, $r_0/3$ sphere). Heisler charts and Table 11-1 use $r_0$ and half-thickness $L$.
3. **$\text{Bi}$ vs. $1/\text{Bi}$ on Heisler charts:** Curves are labeled with the reciprocal $1/\text{Bi}=k/(hL)$.
4. **Degree mode for $\lambda_1$:** Eigenvalues $\lambda_1$ are always in radians.
5. **Full thickness $2L$ instead of $L$:** A symmetric $4\text{-cm}$ plate has $L=0.02\text{ m}$; using $0.04\text{ m}$ cuts $\text{Fo}$ by four and doubles $\text{Bi}$.
6. **Efficiency vs. effectiveness:** $\eta_{\text{fin}}$ divides by $hA_{\text{fin}}\theta_b$ ($\le 1$); $\varepsilon_{\text{fin}}$ divides by bare $hA_b\theta_b$ (target $\ge 2$).
7. **Pin-fin corrected length:** Circular pin fins use $L_c=L+D/4$, not $L+D/2$.
8. **Biot vs. Nusselt:** $\text{Bi}$ uses $k_{\text{solid}}$; $\text{Nu}$ uses $k_{\text{fluid}}$.
9. **99% response misread:** Reaching $99\%$ of the step leaves $1\%$ remaining, so $(T-T_\infty)/(T_i-T_\infty)=0.01$.
10. **2-D cooling errors:** Multiply only dimensionless $\theta_1\theta_2$ (never raw $T$), and combine heat via $Q_1+Q_2(1-Q_1)$, never $Q_1+Q_2$.
