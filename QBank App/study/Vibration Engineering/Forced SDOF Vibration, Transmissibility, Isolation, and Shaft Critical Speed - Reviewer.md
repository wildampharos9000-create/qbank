---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
topic: "SDOF, MDOF, continuous & diagnostics"
drill: vib-forced-sdof-vibration
board-subject: MD
tags:
  - vibration-engineering
  - reviewer
---
# Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed - Reviewer

> [!abstract] What this lesson asks for
> - Solve forced SDOF response ($X,V,A,\phi$), peak ratios ($r_p,r_v,r_a$), beating period, and resonant startup cycles ($N_{90}$).
> - Find $Q$ and $\zeta$ from half-power bandwidth, test Coulomb breakaway ($F_0>\frac{4}{\pi}\mu N$), and evaluate hysteretic damping.
> - Compute rotating unbalance response, peak speed $N_p$, ISO 21940-11 limit $U_{\text{per}}$, and two-plane dynamic balance masses.
> - Find base-excitation motion $X$, rattle-space stroke $2Z$, transmitted force $F_T$, resonant road speed, and select seismic pickups.
> - Size undamped and damped isolators ($r,f_n,k_{\text{total}},k_{\text{mount}},\delta_{\text{st}}$), inertia blocks, and flexible-floor ratios.
> - Calculate shaft critical speed across supports, series bearing compliance, axial thrust, and Rayleigh/Dunkerley bounds.

Full treatment, derivations and every worked step: [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed]].

## 1. Terms

- **Magnification factor $M(r)$:** Ratio of dynamic amplitude $X$ to static deflection $\delta_{\text{st}}=F_0/k$. For $\zeta<0.707$, displacement peaks below $\omega_n$ ($r_p<1$), velocity peaks at $\omega_n$ ($r_v=1$), and acceleration peaks above $\omega_n$ ($r_a>1$).
- **Beating:** Slow envelope modulation during undamped startup when $\omega\approx\omega_n$, with beat frequency $\omega_b=|\omega_n-\omega|$.
- **Complex FRFs:** Frequency-domain output-to-input ratios: receptance $H(\omega)=X/F_0$, mobility $Y=j\omega H$, accelerance $A=-\omega^2 H$.
- **Half-power bandwidth ($\Delta f=f_2-f_1$):** Span where amplitude drops to $0.707\,X_{\max}$ (half resonant power); gives $\zeta$ for light damping ($\zeta\le0.1$).
- **Coulomb (dry-friction) damping:** Constant friction $F_d=\mu N$ with rectangular hysteresis loss ($4\mu NX$). Resonance is unbounded whenever $F_0>\frac{4}{\pi}\mu N$.
- **Structural (hysteretic) damping:** Internal loss ($\pi\eta kX^2$) independent of $\omega$, set by loss factor $\eta=h/k$.
- **ISO 21940-11 balance grade $G$:** Permissible $e_{\text{per}}\omega$ ($\text{mm/s}$). **G16**: drive shafts, crushers; **G6.3**: pumps, fans, general motors; **G2.5**: turbines, turbocompressors; **G1.0**: grinding spindles.
- **Static vs. dynamic balance:** Thin disks need force balance ($\sum m_i\mathbf{r}_i=\mathbf{0}$); long rotors need two-plane force and moment balance ($\sum m_i\mathbf{r}_i z_i=\mathbf{0}$) to cancel rocking couples.
- **Transmissibility $T_r$:** Force ratio $F_T/F_0$, equal by reciprocity to motion ratio $X/Y$. Isolation ($T_r<1$) starts only above $r=\sqrt{2}\approx1.414$.
- **Rattle space ($2Z$):** Peak-to-peak relative travel between mass and base. As $r\to\infty$, $X\to0$ while $Z\to Y$.
- **Seismic instruments:** **Vibrometer** (low $f_n$, $r\ge3$, $\zeta\approx0.1\text{ to }0.2$, measures $Y$); **velocity pickup** (low $f_n$, $r\ge2.5$, $\zeta\approx0.5\text{ to }0.7$); **accelerometer** (high $f_n$, $r\le0.3$, $\zeta\approx0.65\text{ to }0.707$ for flat band and linear phase).
- **Isolators and inertia blocks:** Elastomer pads ($\delta_{\text{st}}=1\text{ to }4\,\text{mm}$, $>1800\,\text{rpm}$), rubber-in-shear ($3\text{ to }12\,\text{mm}$, $900\text{ to }1800\,\text{rpm}$), coil springs ($15\text{ to }100\,\text{mm}$, $300\text{ to }1200\,\text{rpm}$, add acoustical pad), air springs ($50\text{ to }200\,\text{mm}$, $1\text{ to }5\,\text{Hz}$). Concrete inertia blocks ($1.5\text{ to }3\times$ machine mass) lower amplitude and CG height, not required $\delta_{\text{st}}$.
- **Jeffcott rotor whirling:** Synchronous bending when shaft speed equals lateral $N_c$. Keep stiff shafts at $N_{\text{op}}\le0.75\,N_c$ and flexible shafts at $N_{\text{op}}\ge1.25\,N_c$ (self-centering, $r_s\to e$).
- **Rayleigh and Dunkerley bounds:** For multi-rotor shafts, $N_{1,\text{Dunkerley}}\le N_{1,\text{exact}}\le N_{1,\text{Rayleigh}}$.

## 2. Formulas

### Forced harmonic response, startup, and FRF

$$M(r)=\frac{1}{\sqrt{(1-r^2)^2+(2\zeta r)^2}},\quad \tan\phi=\frac{2\zeta r}{1-r^2},\quad X=\frac{F_0}{k}M(r)$$

- $V=\omega X$, $A=\omega^2 X$, $r=\omega/\omega_n$, $\omega_n=\sqrt{k/m}$, $\zeta=c/(2\sqrt{km})$. Add $180^\circ$ to $\phi$ when $r>1$.
- Peaks ($\zeta<0.707$): $r_p=\sqrt{1-2\zeta^2}$, $r_v=1$, $r_a=1/\sqrt{1-2\zeta^2}$.
- Beating: $\omega_b=|\omega_n-\omega|$, $\tau_b=2\pi/\omega_b$. Undamped resonance: $x(t)=\frac{F_0}{2m\omega_n}t\sin(\omega_n t)$ ($\pi\delta_{\text{st}}$ per cycle).
- Damped startup: $X_{\text{env}}(t)\approx\frac{\delta_{\text{st}}}{2\zeta}(1-e^{-\zeta\omega_n t})$, $N_{90}\approx0.366/\zeta$.
- FRFs: $H(\omega)=[(k-m\omega^2)+jc\omega]^{-1}$, $Y=j\omega H$, $A=-\omega^2 H$.

![[fsdof-01-forced-phasor-beating-frf.webp|420]]
*Phasor balance at $r=1$, undamped beating vs. damped buildup, and $X,V,A$ peak shifts ($\zeta=0.25$). Rao 2019, Sec. 2.1.2.*

### Energy balance and non-viscous damping

$$\Delta W_{\text{in}}=\pi F_0 X\sin\phi=\pi c\omega X^2,\quad Q=\frac{1}{2\zeta}\approx\frac{f_n}{f_2-f_1}\implies\zeta\approx\frac{f_2-f_1}{2f_n}$$

$$X_{\text{Coulomb}}=\frac{F_0/k}{|1-r^2|}\sqrt{1-\left(\frac{4\mu N}{\pi F_0}\right)^2},\quad F_{\text{crit}}=\frac{4}{\pi}\mu N,\quad c_{\text{eq}}=\frac{4\mu N}{\pi\omega X}$$

- Structural damping: $X=(F_0/k)/\sqrt{(1-r^2)^2+\eta^2}$, $\tan\phi=\eta/(1-r^2)$, $c_{\text{eq}}=\eta k/\omega$ ($\zeta_{\text{eq}}=\eta/2$ at $r=1$).

![[fsdof-02-hysteresis-and-nonviscous-damping.webp|420]]
*Viscous, Coulomb, and structural hysteresis loops, and unbounded Coulomb resonance for $F_0>\frac{4}{\pi}\mu N$. Rao MV, Sec. 3.8 to 3.10.*

### Rotating unbalance, transmissibility, and isolation

$$\frac{MX}{m_0 e}=\frac{r^2}{\sqrt{(1-r^2)^2+(2\zeta r)^2}},\quad r_p=\frac{1}{\sqrt{1-2\zeta^2}}>1,\quad U_{\text{per}}=\frac{m_{\text{rotor}}G}{\omega}$$

- ISO 21940-11: $e_{\text{per}}=G/\omega$ ($\text{mm}$, with $G$ in $\text{mm/s}$, $\omega$ in $\text{rad/s}$). Two-plane balance: $\sum m_i\mathbf{r}_i=\mathbf{0}$, $\sum m_i\mathbf{r}_i z_i=\mathbf{0}$.

![[fsdof-03-rotating-unbalance-and-two-plane-balancing.webp|420]]
*Rotating unbalance response peaking above $r=1$ and two-plane dynamic balancing geometry. Rao MV, Sec. 3.5 and 9.2.*

$$T_r=\frac{F_T}{F_0}=\frac{X}{Y}=\sqrt{\frac{1+(2\zeta r)^2}{(1-r^2)^2+(2\zeta r)^2}},\quad \frac{Z}{Y}=\frac{r^2}{\sqrt{(1-r^2)^2+(2\zeta r)^2}},\quad F_T=m\omega^2 X$$

- Isolation efficiency: $\eta_{\text{iso}}=(1-T_r)\times100\%$. Road excitation: $f=v/\lambda$ ($v$ in $\text{m/s}=(\text{km/h})/3.6$); stroke $=2Z$.

![[fsdof-04-transmissibility-and-rattle-space.webp|420]]
*Transmissibility $T_r=X/Y$ vs. relative travel $Z/Y$, and accelerometer flat band at $\zeta\approx0.707$. Rao MV, Sec. 3.6 and 10.5.*

- Undamped sizing ($\zeta=0$): $r=\sqrt{1+1/T_r}$, $\delta_{\text{st}}=(g/\omega^2)(1+1/T_r)$.
- Damped sizing ($\zeta>0$): $T_r^2 u^2+[T_r^2(4\zeta^2-2)-4\zeta^2]u+(T_r^2-1)=0$ ($u>2$, $r=\sqrt{u}$), $\omega_n=\omega/r$, $k_{\text{total}}=M_{\text{total}}\omega_n^2$.
- Floor rule: $\delta_{\text{mount}}\ge(3\text{ to }5)\delta_{\text{floor}}$. Coil surge: $f_{\text{surge}}=\frac{d}{2\pi D^2 N_a}\sqrt{G/(2\rho)}\ge(10\text{ to }15)f_{\text{op}}$.

![[fsdof-05-isolator-design-chart-and-inertia-block.webp|420]]
*Undamped isolator sizing chart ($\delta_{\text{st}}$ vs. $N$) and inertia block over a floor slab. Rao MV, Sec. 9.10.*

### Shaft critical speed and multi-rotor bounds

$$N_c=\frac{30}{\pi}\sqrt{\frac{k_{\text{eff}}}{m}}=\frac{945.8}{\sqrt{\delta_{\text{st}}\,(\text{mm})}},\quad \frac{r_s}{e}=\frac{r^2}{\sqrt{(1-r^2)^2+(2\zeta r)^2}},\quad N_{c,\text{axial}}=N_c\sqrt{1\mp\frac{P}{P_{\text{cr}}}}$$

- $I=\pi d^4/64$ (solid), $\pi(d_o^4-d_i^4)/64$ (hollow); $P_{\text{cr}}=\pi^2 EI/L^2$ (minus for compression, plus for tension).
- Shaft stiffness $k_{\text{shaft}}$: SS centered $48EI/L^3$ ($1.00\times N_c$); SS off-center $3EIL/(a^2 b^2)$; fixed-fixed $192EI/L^3$ ($2.00\times N_c$); cantilever $3EI/L^3$ ($0.25\times N_c$); overhang $3EI/[a^2(L+a)]$.
- Series bearings (two at $k_b$): $1/k_{\text{eff}}=1/k_{\text{shaft}}+1/(2k_b)$.
- SS influence coeff. ($x_i\le x_j$, $b_j=L-x_j$): $\alpha_{ij}=\frac{b_j x_i(L^2-b_j^2-x_i^2)}{6EIL}$.

$$\omega_{1,\text{Rayleigh}}=\sqrt{\frac{g\sum W_i y_i}{\sum W_i y_i^2}},\quad \frac{1}{N_{1,\text{Dunkerley}}^2}=\frac{1}{N_{00}^2}+\sum\frac{1}{N_{ii}^2},\quad \omega_{00}=\pi^2\sqrt{\frac{EI}{\rho A L^4}}$$

![[fsdof-06-shaft-whirling-and-boundary-conditions.webp|420]]
*Jeffcott whirl radius $r_s/e$ with $0.75\text{ to }1.25\,N_c$ separation band and support multipliers. Rao MV, Sec. 9.6.*

## 3. Worked answers

**Example 1 (Forced SDOF response and startup).** $m=25\,\text{kg}$, $k=10{,}000\,\text{N/m}$, $c=150\,\text{N}\cdot\text{s/m}$, $F_0=300\,\text{N}$, $f=3.80\,\text{Hz}$.
- $\omega_n=\sqrt{10{,}000/25}=20.00\,\text{rad/s}$ ($f_n=3.183\,\text{Hz}$); $\zeta=150/(2\sqrt{10{,}000\times25})=\boxed{0.150}$.
- $\omega=2\pi(3.80)=23.88\,\text{rad/s}$; $r=23.88/20.00=\boxed{1.194}$; $\delta_{\text{st}}=300/10{,}000=30.0\,\text{mm}$.
- $M=[(1-1.1938^2)^2+(0.3581)^2]^{-1/2}=1.799\implies X=\boxed{54.0\,\text{mm}}$, $V=\omega X=\boxed{1.29\,\text{m/s}}$, $A=\omega^2 X=\boxed{30.8\,\text{m/s}^2}$.
- Quadrant II ($r>1$): $\phi=180^\circ+\tan^{-1}(0.3581/{-0.4252})=\boxed{139.9^\circ}$.
- Peaks: $r_p=\sqrt{1-2(0.150)^2}=0.9772\implies f_p=\boxed{3.11\,\text{Hz}}$, $f_v=\boxed{3.18\,\text{Hz}}$, $f_a=\boxed{3.26\,\text{Hz}}$.
- Startup ($90\%$ at resonance): $N_{90}=-\ln(0.10)/[2\pi(0.150)]=\boxed{2.44\,\text{cycles}}$.

**Example 2 (Bandwidth and Coulomb breakaway).** (a) $f_n=24.0\,\text{Hz}$, $f_1=22.8\,\text{Hz}$, $f_2=25.2\,\text{Hz}$; (b) $m=50\,\text{kg}$, $\mu=0.15$, $k=20{,}000\,\text{N/m}$, $F_0=120\,\text{N}$, $r=0.80$.
- (a) $Q=24.0/(25.2-22.8)=\boxed{10.0}$; $\zeta=1/(2Q)=\boxed{0.050}$.
- (b) $F_d=(0.15)(50)(9.80665)=73.55\,\text{N}$; $F_{\text{crit}}=(4/\pi)(73.55)=\boxed{93.65\,\text{N}}$ ($F_0>F_{\text{crit}}$, unbounded at $r=1$).
- $X=[(120/20{,}000)/|1-0.80^2|]\sqrt{1-(93.65/120)^2}=\boxed{10.42\,\text{mm}}$.
- $\omega=0.80\sqrt{20{,}000/50}=16.00\,\text{rad/s}$; $c_{\text{eq}}=4(73.55)/[\pi(16.00)(0.01042)]=\boxed{562\,\text{N}\cdot\text{s/m}}$.

**Example 3 (Rotating unbalance, ISO G6.3, two-plane balance).** (a) $M=80\,\text{kg}$, $k=32{,}000\,\text{N/m}$, $\zeta=0.12$, $m_{\text{rotor}}=40\,\text{kg}$, $N=1800\,\text{rpm}$, $m_0=0.15\,\text{kg}$, $e=120\,\text{mm}$; (b) $m_1=2.0\,\text{kg}$ ($0.15\,\text{m},0^\circ,z_1=0.20\,\text{m}$), $m_2=1.5\,\text{kg}$ ($0.20\,\text{m},90^\circ,z_2=0.60\,\text{m}$), planes at $z_A=0,z_B=0.80\,\text{m}$, $r_c=0.25\,\text{m}$.
- (a) $\omega_n=20.00\,\text{rad/s}$ ($191.0\,\text{rpm}$); $\omega=188.5\,\text{rad/s}$; $r=9.425$; $X=(0.225\,\text{mm})(1.0110)=\boxed{0.227\,\text{mm}}$.
- $N_p=190.99/\sqrt{1-2(0.12)^2}=\boxed{193.8\,\text{rpm}}$; $F_0=639.6\,\text{N}$, $T_r=0.02815\implies F_T=\boxed{18.0\,\text{N}}$.
- ISO G6.3: $e_{\text{per}}=6.3/188.5=33.42\,\mu\text{m}$; $U_{\text{per}}=(40\,\text{kg})(33.42\,\mu\text{m})=\boxed{1337\,\text{g}\cdot\text{mm}}$.
- (b) Moments about A: $(m_B)_x=-0.300\,\text{kg}$, $(m_B)_y=-0.900\,\text{kg}\implies\boxed{m_B=0.949\,\text{kg}\text{ at }251.6^\circ}$.
- Force sum: $(m_A)_x=-0.900\,\text{kg}$, $(m_A)_y=-0.300\,\text{kg}\implies\boxed{m_A=0.949\,\text{kg}\text{ at }198.4^\circ}$.

**Example 4 (Road base excitation).** $m=1200\,\text{kg}$, $k=96{,}000\,\text{N/m}$, $\zeta=0.25$, $v=54.0\,\text{km/h}$, $Y=20.0\,\text{mm}$, $\lambda=6.0\,\text{m}$.
- $v=54.0/3.6=15.0\,\text{m/s}$; $f=15.0/6.0=\boxed{2.50\,\text{Hz}}$ ($\omega=15.71\,\text{rad/s}$); $\omega_n=8.944\,\text{rad/s}$ ($1.424\,\text{Hz}$); $r=\boxed{1.756}$.
- $T_r=0.5884\implies X=\boxed{11.8\,\text{mm}}$; $Z=(1.7562^2/2.2617)(20.0)=27.27\,\text{mm}\implies 2Z=\boxed{54.5\,\text{mm}}$.
- $F_T=(1200)(15.708)^2(0.01177)=\boxed{3.48\,\text{kN}}$; $v_{\text{res}}=(1.4235)(6.0)(3.6)=\boxed{30.7\,\text{km/h}}$.

**Example 5 (Damped isolator sizing and floor check).** $M_{\text{total}}=600+900=1500\,\text{kg}$, $N=1450\,\text{rpm}$, $6$ mounts, $\zeta=0.08$, $\eta_{\text{iso}}=88\%$ ($T_r=0.12$), $\delta_{\text{floor}}=2.0\,\text{mm}$.
- $f=24.17\,\text{Hz}$ ($\omega=151.8\,\text{rad/s}$); $r_{\text{undamped}}=\sqrt{1+1/0.12}=\boxed{3.06}$.
- Quadratic: $0.01440u^2-0.05403u-0.9856=0\implies u=10.359\implies r_{\text{damped}}=\boxed{3.22}$.
- $f_n=24.167/3.2186=\boxed{7.51\,\text{Hz}}$; $k_{\text{total}}=(1500)(47.177)^2=\boxed{3339\,\text{kN/m}}$ ($\boxed{556.4\,\text{kN/m}}$ per mount).
- $\delta_{\text{st}}=(1500)(9.80665)/(3.3385\times10^6)=\boxed{4.41\,\text{mm}}$; $\delta_{\text{st}}/\delta_{\text{floor}}=2.20<3$ (inadequate; use coil springs $\ge10\,\text{mm}$).

**Example 6 (Single-rotor shaft critical speed).** Steel shaft $d=50\,\text{mm}$, $L=0.80\,\text{m}$, $E=200\,\text{GPa}$, centered $m=30\,\text{kg}$, $k_b=15\,\text{MN/m}$ each, axial compression $P=40\,\text{kN}$.
- $I=\pi(0.050)^4/64=3.068\times10^{-7}\,\text{m}^4$; $k_{\text{ss}}=48EI/L^3=5.752\,\text{MN/m}$.
- (a) $N_{c,\text{ss}}=(30/\pi)\sqrt{5.7524\times10^6/30}=\boxed{4182\,\text{rpm}}$; (b) fixed-fixed $N_{c,\text{ff}}=2N_{c,\text{ss}}=\boxed{8363\,\text{rpm}}$.
- (c) Series bearings: $k_{\text{eff}}=(5.7524^{-1}+30.0^{-1})^{-1}=4.827\,\text{MN/m}\implies N_{c,\text{brg}}=\boxed{3830\,\text{rpm}}$.
- (d) $P_{\text{cr}}=\pi^2 EI/L^2=946.2\,\text{kN}\implies N_{c,\text{axial}}=4181.5\sqrt{1-40/946.2}=\boxed{4092\,\text{rpm}}$.

**Example 7 (Multi-rotor shaft bounds).** SS steel shaft $d=40\,\text{mm}$, $L=1.00\,\text{m}$, $E=200\,\text{GPa}$, $\rho=7850\,\text{kg/m}^3$, $m_1=15\,\text{kg}$ at $0.30\,\text{m}$, $m_2=25\,\text{kg}$ at $0.70\,\text{m}$.
- $EI=25{,}133\,\text{N}\cdot\text{m}^2$; $\alpha_{11}=\alpha_{22}=\boxed{5.849\times10^{-7}\,\text{m/N}}$; $\alpha_{12}=\boxed{4.894\times10^{-7}\,\text{m/N}}$.
- $W_1=147.10\,\text{N}$, $W_2=245.17\,\text{N}$; $y_1=0.2060\,\text{mm}$, $y_2=0.2154\,\text{mm}$.
- Rayleigh: $\omega_1=\sqrt{9.80665\sum W_i y_i/\sum W_i y_i^2}=215.1\,\text{rad/s}\implies N_{1,\text{Rayleigh}}=\boxed{2054\,\text{rpm}}$.
- Dunkerley (disks): $N_{11}=3224\,\text{rpm}$, $N_{22}=2497\,\text{rpm}\implies N_{1,\text{Dunkerley}}=(3223.9^{-2}+2497.3^{-2})^{-1/2}=\boxed{1974\,\text{rpm}}$.
- Shaft mass ($\rho A=9.865\,\text{kg/m}$): $N_{00}=4757\,\text{rpm}\implies N_{1,\text{full}}=\boxed{1824\,\text{rpm}}$.

## 4. Traps

- **Quadrant-II phase:** When $r>1$, $1-r^2<0$ makes $\tan^{-1}[2\zeta r/(1-r^2)]$ negative; add $180^\circ$ so $\phi\in(90^\circ,180^\circ)$.
- **Peak shift direction:** Constant-force displacement peaks below $r=1$; rotating unbalance peaks above $r=1$ ($r_p=1/\sqrt{1-2\zeta^2}$).
- **Coulomb threshold:** Dry friction caps resonance only when $F_0<\frac{4}{\pi}\mu N\approx1.273\mu N$, not $\mu N$.
- **Static vs. dynamic balance:** Equal opposite unbalances at different axial stations satisfy $\sum m_i\mathbf{r}_i=\mathbf{0}$ but still produce a rocking couple without $\sum m_i\mathbf{r}_i z_i=\mathbf{0}$.
- **Road speed and stroke:** Divide $\text{km/h}$ by $3.6$ before $f=v/\lambda$. Peak-to-peak stroke is $2Z$, not $Z$, and $Z\to Y$ at high $r$ even when $X\ll Y$.
- **Isolation vs. transmissibility:** Always set $T_r=1-\eta_{\text{iso}}$. Do not use $r=\sqrt{1+1/T_r}$ when $\zeta>0$; damping raises the required $r$.
- **Inertia blocks and floors:** An inertia block does not reduce $\delta_{\text{st}}=(g/\omega^2)r^2$; mount stiffness must scale with total mass. Check $\delta_{\text{mount}}\ge3\delta_{\text{floor}}$.
- **Bending vs. polar inertia:** Use $I=\pi d^4/64$, not $J=\pi d^4/32$ (which inflates $N_c$ by $\sqrt{2}$).
- **Bearings and axial thrust:** Bearing compliance acts in series ($1/k_{\text{eff}}=1/k_{\text{shaft}}+1/(2k_b)$) and lowers $N_c$. Compression lowers $N_c$ ($\sqrt{1-P/P_{\text{cr}}}$); tension raises it ($\sqrt{1+P/P_{\text{cr}}}$).
- **Rayleigh vs. Dunkerley:** Dunkerley is the lower bound (safe for stiff-shaft sizing); Rayleigh is the upper bound.
