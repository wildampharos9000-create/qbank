---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
drill: melem-force-analysis-balancing-and
board-subject: MD
tags:
  - machine-elements
  - reviewer
  - dynamics-of-machinery
  - balancing
  - flywheel
---
# Force Analysis, Balancing and Flywheels - Reviewer

> [!abstract] What this lesson asks for
> - Static linkage forces (two- and three-force members, four-bar torque ratio, virtual work) and D'Alembert inertia loads
> - Slider-crank engine forces: gas force, reciprocating inertia, piston effort, rod thrust, wall side thrust, crank effort, and torque
> - Static (one-plane) and dynamic (two-plane) balancing of rotating masses, plus trial-weight field balancing
> - Primary and secondary reciprocating forces, partial balancing, multi-cylinder inline balance, firing orders, and 90-degree V-twin balance
> - Flywheel sizing from turning-moment areas, speed drop, clutching, rim dimensions, rim hoop stress, and punch presses

Full treatment, derivations, and all twelve worked examples: [[Force Analysis, Balancing and Flywheels]].

## 1. Terms

- **Two-force member:** Link loaded at two pins only; forces are equal, opposite, and collinear along the pin-to-pin line.
- **Three-force member:** Link loaded at three points; lines of action are concurrent (or parallel) and the force triangle closes.
- **D'Alembert's principle:** Replaces dynamics with static equilibrium using inertia force $\mathbf{F}_I=-m\mathbf{a}_G$ at mass center $G$ and inertia torque $T_I=-I_G\alpha$.
- **Piston effort ($F_p$):** Net force along the stroke delivered to the rod, equal to gas force minus reciprocating inertia force (positive toward the crank).
- **Crank effort ($F_t$) and torque ($T$):** Tangential crankpin force $F_t$ turns the crank ($T=F_t r$); radial component $F_r$ loads bearings without doing work.
- **Shaking force and moment:** Resultant inertia force and moment acting on the frame. Gas force is internal (cancels between piston and head).
- **Static vs. dynamic balance:** Static balance requires $\sum m\mathbf{r}=0$ (one plane); dynamic balance requires $\sum m\mathbf{r}=0$ and couple sum $\sum m\mathbf{r}x=0$ (two planes).
- **Primary and secondary forces:** Primary acts at crank speed ($\cos\theta$); secondary acts at twice crank speed ($\cos 2\theta$) with amplitude $1/n$ ($n=L/r$).
- **Firing order:** Cylinder firing sequence from the front. Even four-stroke spacing is $720^\circ/N_c$: 3-cyl `1-3-2` ($240^\circ$), 4-cyl `1-3-4-2` ($180^\circ$), 6-cyl `1-5-3-6-2-4` ($120^\circ$).
- **Flywheel vs. governor:** A flywheel smooths cyclic speed swings by storing and releasing kinetic energy; a governor adjusts energy supply to hold mean speed.
- **Maximum fluctuation of energy ($\Delta E$):** Difference $E_{\max}-E_{\min}$ of cumulative energies on the turning-moment diagram over one cycle.
- **Coefficient of fluctuation of speed ($C_s$):** Ratio $(\omega_{\max}-\omega_{\min})/\omega_{\text{mean}}$; its reciprocal $1/C_s$ is the coefficient of steadiness.

| Inline engine (cranks, deg) | Primary force | Primary couple | Secondary force | Secondary couple |
|---|---|---|---|---|
| Single cylinder | $m_Rr\omega^2$ | $0$ | $m_Rr\omega^2/n$ | $0$ |
| 2-cyl ($0,180$) | $0$ | $m_Rr\omega^2a$ | $2m_Rr\omega^2/n$ | $0$ (mid-plane) |
| 3-cyl ($0,240,120$) | $0$ | $\sqrt{3}\,m_Rr\omega^2a$ | $0$ | $\sqrt{3}\,m_Rr\omega^2a/n$ |
| 4-cyl ($0,180,180,0$) | $0$ | $0$ | $4m_Rr\omega^2/n$ | $0$ (mid-plane) |
| 6-cyl ($0,240,120,120,240,0$) | $0$ | $0$ | $0$ | $0$ |

*Inline unbalance for cylinder spacing $a$. A 90-degree V-twin on one crankpin has a rotating primary force $m_Rr\omega^2$ (balanced by one counterweight $m_R$) and secondary $\sqrt{2}\,m_Rr\omega^2/n$ along the bisector.*

## 2. Formulas

### Linkage statics and D'Alembert
- Four-bar torque ratio (arms $h_2,h_4$ from $O_2,O_4$ to coupler line): $T_4/T_2=h_4/h_2=\omega_2/\omega_4$.
- D'Alembert loads and single offset force (uniform bar: $I_G=ml^2/12$, $I_O=ml^2/3$):
$$\mathbf{F}_I=-m\mathbf{a}_G \qquad T_I=-I_G\alpha \qquad h=\frac{I_G\alpha}{m a_G}$$

### Slider-crank engine forces
Crank radius $r$ (half stroke, m), rod $L$ (m), $n=L/r$, crank angle $\theta$ from outer dead center (ODC), $\sin\phi=\sin\theta/n$, bore $D$ (m), pressure $p$ (Pa), reciprocating mass $m_R$ (kg), $\omega=2\pi N/60$ (rad/s). Two-mass rod split: $m_B=m_c l_A/L$ (reciprocating), $m_A=m_c l_B/L$ (rotating).

![[8.5-04-slider-crank-engine-forces.png|420]]
*Slider-crank forces at $\theta=40^\circ$, $n=4$: $F_p$, $F_q$, $N$, $F_t$, $F_r$. Source: Norton, engine dynamics.*

$$F_g=p\frac{\pi D^2}{4} \qquad F_I=m_Rr\omega^2\left(\cos\theta+\frac{\cos 2\theta}{n}\right) \qquad F_p=F_g-F_I$$

$$F_q=\frac{F_p}{\cos\phi} \qquad N=F_p\tan\phi \qquad F_t=F_q\sin(\theta+\phi) \qquad F_r=F_q\cos(\theta+\phi)$$

$$T=F_t r=F_p r\,\frac{\sin(\theta+\phi)}{\cos\phi}\approx F_p r\left(\sin\theta+\frac{\sin 2\theta}{2n}\right)$$

### Balancing of rotating and reciprocating masses
- **One plane:** $H=\sum m_ir_i\cos\theta_i$, $V=\sum m_ir_i\sin\theta_i$, $m_br_b=\sqrt{H^2+V^2}$ at $180^\circ$ from $\operatorname{atan2}(V,H)$; unbalanced force $F=(m_br_b)\omega^2$.
- **Field trial weight ($W_t$, readings $\mathbf{A}_0,\mathbf{A}_1$):** $\boldsymbol{\alpha}=(\mathbf{A}_1-\mathbf{A}_0)/W_t$, $\mathbf{W}_c=-\mathbf{A}_0/\boldsymbol{\alpha}$.
- **Two planes ($L,R$, axial distance $x_i$ from $L$):**

![[8.5-07-two-plane-balancing.png|420]]
*Two-plane balance: planes $L$ and $R$, couple polygon ($mr\,x$ about $L$), and force polygon. Source: Khurmi and Gupta.*

$$m_R\mathbf{r}_R=-\frac{\sum m_i\mathbf{r}_i x_i}{x_R-x_L} \qquad m_L\mathbf{r}_L=-\sum m_i\mathbf{r}_i-m_R\mathbf{r}_R$$

- **Partial balancing** (fraction $c$ of primary force, usually $1/2$ to $2/3$):

![[8.5-08-primary-secondary-and-partial-balance.png|420]]
*Reciprocating inertia forces for $n=4$ (left) and residual primary locus for fraction $c$ (right).*

$$F_{\parallel}=(1-c)m_Rr\omega^2\cos\theta \qquad F_{\perp}=c\,m_Rr\omega^2\sin\theta$$

### Flywheels, rim sizing, rim stress, and punch presses
Inertia $I$ ($mR^2$ thin rim, $\tfrac{1}{2}mR^2$ solid disc, $mk^2$ radius of gyration), mean diameter $D=2R$, width $b$, thickness $t$, cast iron $\rho\approx 7200\ \text{kg/m}^3$ ($\gamma\approx 0.26\ \text{lb/in.}^3$).

![[8.5-11-turning-moment-areas.png|420]]
*Turning-moment areas (top) and running flywheel energy showing $\Delta E=E_{\max}-E_{\min}$ (bottom). Source: Khurmi and Gupta.*

$$\Delta E=\frac{1}{2}I(\omega_1^2-\omega_2^2)=I\omega_{\text{mean}}^2 C_s \qquad C_s=\frac{\omega_{\max}-\omega_{\min}}{\omega_{\text{mean}}}=\frac{2(N_{\max}-N_{\min})}{N_{\max}+N_{\min}}$$

$$I=\frac{\Delta E}{C_s\omega_{\text{mean}}^2} \qquad T_{\text{mean}}=\frac{P}{\omega}=\frac{W_{\text{cycle}}}{\theta_{\text{cycle}}} \quad (\theta_{\text{cycle}}=2\pi\text{ two-stroke},\ 4\pi\text{ four-stroke})$$

![[8.5-13-flywheel-rim-and-speed-fluctuation.png|420]]
*Flywheel rim dimensions ($D$, $b$, $t$) and cyclic speed fluctuation between $\omega_{\max}$ and $\omega_{\min}$.*

- **Rim sizing:** $m_{\text{rim}}=fI/R^2=\rho bt\pi D$ ($f=1$ if hub/arms neglected). English: $W=Ig/R^2$ ($g=32.2\ \text{ft/s}^2$, $I$ in $\text{slug}\cdot\text{ft}^2$), $W_{\text{rim}}=\gamma\pi Dbt$ ($D,b,t$ in in.).
- **Rim hoop stress ($v=\pi DN/60$):** $\sigma=\rho v^2$ (SI, Pa) or $\gamma v^2/g$ (English, $v$ in in./s, $g=386.4\ \text{in./s}^2$); $v_{\max}=\sqrt{\sigma_{\text{all}}/\rho}$.
- **Clutching:** $\omega_f=(I_1\omega_1+I_2\omega_2)/(I_1+I_2)$; if wheel 2 starts at rest, $E_{\text{lost}}=\tfrac{1}{2}I_1\omega_1^2\,I_2/(I_1+I_2)$.
- **Punch press (hole $d$, plate $t$, ultimate shear $\tau_u$):** $F_{\max}=\tau_u\pi dt$, $E=\tfrac{1}{2}F_{\max}t$ (or $Ft$ if constant), $\Delta E=E-P_mt_c$.

## 3. Worked answers

### 1. Slider-crank engine forces
Given: $D=100\ \text{mm}$, $r=60\ \text{mm}$, $L=240\ \text{mm}$, $1500\ \text{rpm}$, $m_R=1.2\ \text{kg}$, $p=2.5\ \text{MPa}$ at $\theta=40^\circ$.
$n=4$; $\omega=2\pi(1500)/60=157.08\ \text{rad/s}$; $\phi=\arcsin(\sin 40^\circ/4)=9.247^\circ$
$F_g=(2.5\times 10^6\ \text{Pa})\frac{\pi}{4}(0.100\ \text{m})^2=19\,635\ \text{N}$
$F_I=(1.2)(0.060)(157.08)^2(\cos 40^\circ+\cos 80^\circ/4)=1438.0\ \text{N}$
$F_p=19\,635-1438.0=18\,197\ \text{N}$
$F_q=18\,197/\cos 9.247^\circ=\boxed{18.44\ \text{kN}}$; $N=18\,197\tan 9.247^\circ=\boxed{2.963\ \text{kN}}$
$F_t=18\,437\sin 49.247^\circ=\boxed{13.97\ \text{kN}}$; $F_r=18\,437\cos 49.247^\circ=\boxed{12.04\ \text{kN}}$
$T=(13\,966\ \text{N})(0.060\ \text{m})=\boxed{838\ \text{N}\cdot\text{m}}$

### 2. Single-plane balancing
Given: $4\ \text{kg}$ at $0.15\ \text{m},0^\circ$; $3\ \text{kg}$ at $0.20\ \text{m},70^\circ$; $2.5\ \text{kg}$ at $0.12\ \text{m},150^\circ$; $r_b=0.10\ \text{m}$; $600\ \text{rpm}$.
$H=0.600\cos 0^\circ+0.600\cos 70^\circ+0.300\cos 150^\circ=0.5454\ \text{kg}\cdot\text{m}$
$V=0.600\sin 0^\circ+0.600\sin 70^\circ+0.300\sin 150^\circ=0.7138\ \text{kg}\cdot\text{m}$
$mr_{\text{res}}=\sqrt{0.5454^2+0.7138^2}=0.8983\ \text{kg}\cdot\text{m}$ at $52.62^\circ$
$m_b=0.8983/0.10=\boxed{8.98\ \text{kg}}$ at $52.62^\circ+180^\circ=\boxed{232.6^\circ}$
$F_{\text{unb}}=0.8983[2\pi(600)/60]^2=\boxed{3.55\ \text{kN}}$

### 3. Two-plane dynamic balancing
Given: $A(8\ \text{kg},0.10\ \text{m},0^\circ,x=0.20)$, $B(6,0.12,60^\circ,0.40)$, $C(10,0.09,135^\circ,0.60)$, $D(5,0.15,270^\circ,0.75)$; $x_R=0.90\ \text{m}$, $r_c=0.08\ \text{m}$.
$\sum mrx=(-0.0778,\ 0.0688)\ \text{kg}\cdot\text{m}^2\Rightarrow m_R\mathbf{r}_R=-\sum mrx/0.90=(0.0865,-0.0764)\ \text{kg}\cdot\text{m}$
$m_R=\sqrt{0.0865^2+0.0764^2}/0.08=\boxed{1.44\ \text{kg}\text{ at }318.5^\circ}$
$\sum mr=(0.5236,\ 0.5099)\ \text{kg}\cdot\text{m}\Rightarrow m_L\mathbf{r}_L=-\sum mr-m_R\mathbf{r}_R=(-0.6101,-0.4335)\ \text{kg}\cdot\text{m}$
$m_L=\sqrt{0.6101^2+0.4335^2}/0.08=\boxed{9.36\ \text{kg}\text{ at }215.4^\circ}$

### 4. Speed drop and clutching
Given: (a) Rim $600\ \text{kg}$, $R=0.50\ \text{m}$, $240\to 228\ \text{rpm}$. (b) $300\ \text{kg},k=0.80\ \text{m}$ at $600\ \text{rpm}$ clutches $900\ \text{kg},k=0.40\ \text{m}$ at rest.
(a) $I=600(0.50)^2=150\ \text{kg}\cdot\text{m}^2$; $\omega_1=25.133$, $\omega_2=23.876\ \text{rad/s}$
$\Delta E=\tfrac{1}{2}(150)(25.133^2-23.876^2)=\boxed{4.62\ \text{kJ}}$; $C_s=(240-228)/234=\boxed{0.0513}$
(b) $I_1=192$, $I_2=144\ \text{kg}\cdot\text{m}^2$, $\omega_1=62.832\ \text{rad/s}$
$\omega_f=192(62.832)/336=35.904\ \text{rad/s}=\boxed{342.9\ \text{rpm}}$
$E_{\text{lost}}=\tfrac{1}{2}(192)(62.832)^2(144/336)=\boxed{162.4\ \text{kJ}}$

### 5. Turning-moment areas and rim section
Given: Areas $+120,-290,+350,-210,+420,-390\ \text{J}$; $300\ \text{rpm}$, $\pm 1\,\%$; $R=0.60\ \text{m}$, $b=2t$, $\rho=7200\ \text{kg/m}^3$.
Running totals: $120,-170,180,-30,390,0\ \text{J}\Rightarrow \Delta E=390-(-170)=\boxed{560\ \text{J}}$
$C_s=0.02$; $\omega=31.416\ \text{rad/s}$; $I=560/[0.02(31.416)^2]=\boxed{28.37\ \text{kg}\cdot\text{m}^2}$
$m=28.37/0.60^2=\boxed{78.8\ \text{kg}}$; $A=78.81/[7200\pi(1.20)]=2903\ \text{mm}^2=2t^2\Rightarrow\boxed{t=38.1\ \text{mm},\ b=76.2\ \text{mm}}$

### 6. Rim weight and thickness (Francis Nos. 34 and 35)
Given: $D=4\ \text{ft}$, $\Delta E=2250\ \text{ft}\cdot\text{lb}$, $b=8\ \text{in.}$, $300\ \text{rpm}$, $C_s=0.05$, arms/hub $=10\,\%$ of rim weight, $\gamma=0.26\ \text{lb/in.}^3$.
$\omega=31.416\ \text{rad/s}$; $I=2250/[0.05(31.416)^2]=45.59\ \text{slug}\cdot\text{ft}^2$
$W=45.59(32.2)/2^2=367.0\ \text{lb}\Rightarrow W_{\text{rim}}=367.0/1.10=\boxed{333.7\ \text{lb}}$ (key: $334\ \text{lb}$)
$t=333.7/[0.26\pi(48)(8)]=\boxed{1.064\ \text{in.}}$ (using $334\ \text{lb}$: $1.065\ \text{in.}$)[^hub-share]

### 7. Rim hoop stress and maximum speed
Given: $D=1.2\ \text{m}$, $\rho=7200\ \text{kg/m}^3$, $\sigma_{\text{all}}=6\ \text{MPa}$, $600\ \text{rpm}$.
$v=\pi(1.2)(600)/60=37.70\ \text{m/s}$; $\sigma=7200(37.70)^2=\boxed{10.23\ \text{MPa}}$ (over limit)
$v_{\max}=\sqrt{6\times 10^6/7200}=\boxed{28.87\ \text{m/s}}$; $N_{\max}=60(28.87)/(\pi\cdot 1.2)=\boxed{459.4\ \text{rpm}}$

### 8. Punch press flywheel (Faires Nos. 33 and 479)
Given: (a) $d=15/16\ \text{in.}$, $t=0.5\ \text{in.}$, $\tau_u=49\ \text{ksi}$, $250\ \text{rpm}$, $C_s=0.10$, $k=18\ \text{in.}$ (b) $W=1500\ \text{lb}$, $k=18\ \text{in.}$, $250\ \text{rpm}$, $25\ \text{hp}$ for $0.5\ \text{s}$.
(a) $F=49\pi(15/16)(0.5)=\boxed{72.16\ \text{kips}}$; $E=\tfrac{1}{2}(72.16)(0.5)=\boxed{18.04\ \text{in.}\cdot\text{kips}}$
$\omega=26.18\ \text{rad/s}$; $I=18\,040/[0.10(26.18)^2]=\boxed{263.2\ \text{in.}\cdot\text{lb}\cdot\text{s}^2}$; $W=263.2(386.4)/18^2=\boxed{313.9\ \text{lb}}$
(b) $I=1500(18)^2/386.4=1257.8\ \text{in.}\cdot\text{lb}\cdot\text{s}^2$; $\Delta E=25(6600)(0.5)=82\,500\ \text{in.}\cdot\text{lb}$
$C_s=82\,500/[1257.8(26.18)^2]=\boxed{0.0957}\Rightarrow N=250(1\pm 0.0478)=\boxed{262.0\text{ to }238.0\ \text{rpm}}$

## 4. Traps

1. **Static vs. dynamic balance:** Opposite masses in different planes give zero net force but leave an unbalanced rocking couple.
2. **Balancing direction and couple polygon:** Place the correction $180^\circ$ opposite the resultant; use $mrx$ (negative $x$ left of plane $L$) for couples.
3. **Rotating counterweights vs. reciprocating mass:** Balancing fraction $c$ removes $c$ along the stroke but adds $c\,m_Rr\omega^2\sin\theta$ across it and leaves secondary forces untouched.
4. **Crank angle and stroke:** From ODC, $F_I=m_Rr\omega^2(\cos\theta+\cos 2\theta/n)$; from IDC, it reverses to $-(\cos\theta-\cos 2\theta/n)$. Always use $r=\text{stroke}/2$.
5. **Gas force is internal:** It cancels between piston and cylinder head and never enters the shaking force.
6. **$\Delta E$ uses running totals:** Sum signed areas in order and take $E_{\max}-E_{\min}$, not the single largest loop or total cycle work.
7. **$C_s$ uses mean speed:** $\pm 2\,\%$ means $C_s=0.04$, and $C_s=2(N_1-N_2)/(N_1+N_2)$, not $(N_1-N_2)/N_1$.
8. **Hub and arms share:** Francis No. 34 uses $10\,\%$ of rim weight ($W_{\text{rim}}=W/1.10$); Khurmi and Gupta use a share of inertia ($m_{\text{rim}}=fI/R^2$).
9. **Mixed English units:** $W=Ig/R^2$ uses feet ($g=32.2\ \text{ft/s}^2$); $t=W_{\text{rim}}/(\gamma\pi Db)$ uses inches; $\sigma=\gamma v^2/g$ uses $v$ in in./s and $g=386.4\ \text{in./s}^2$.
10. **Press work, $C_s$, shaft speed, and clutching:** Work is $\tfrac{1}{2}F_{\max}t$ with $\tau_u$ unless force is constant. Press $C_s$ ranges from $0.05$ to $0.15$ across sources; follow the given value.[^cs-range] Use the flywheel's own shaft speed in $I=\Delta E/(C_s\omega^2)$; rim stress $\sigma=\rho v^2$ ignores cross-section; clutching conserves angular momentum, not energy.

[^hub-share]: Francis No. 34 matches its $334\ \text{lb}$ key only by taking $W=Ig/R^2$ as total weight and $W_{\text{rim}}=W/1.10=333.7\ \text{lb}$. No. 35 gives $1.065\ \text{in.}$ from rounded $334\ \text{lb}$ ($1.064\ \text{in.}$ unrounded).
[^cs-range]: Khurmi and Gupta list $C_s=0.10$ to $0.15$ for punching and shearing presses; Francis No. 34 uses $0.05$.
