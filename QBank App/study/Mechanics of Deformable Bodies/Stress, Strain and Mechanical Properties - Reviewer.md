---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Mechanics of Deformable Bodies
topic: "Simple stress & strain"
drill: def-stress-strain-and-mechanical
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - stress-strain
  - factor-of-safety
---

# Stress, Strain and Mechanical Properties - Reviewer

> [!abstract] What this lesson asks for
> - Size an axially loaded member from load and allowable stress, and find its elongation.
> - Check single shear, double shear, punching, and bearing in pins, rivets, and plates.
> - Compute normal and shear stress on an inclined plane of an axial bar.
> - Apply factor of safety on the yield (ductile) or ultimate (brittle) basis.
> - Read the stress-strain diagram, offset yield, ductility, resilience, and toughness.
> - Relate $E$, $G$, $K$, and $\nu$, and compute thermal stress and impact load stress.

Full treatment, derivations and every worked step: [[Stress, Strain and Mechanical Properties]].

## 1. Terms

- **Load types**: Dead (steady) stays constant; live (variable) changes continually; suddenly applied acts without initial velocity; impact strikes with initial velocity.
- **Normal stress ($\sigma$)**: Internal resisting force per unit area perpendicular to the force (tension pulls, compression pushes).
- **Shear stress ($\tau$)**: Internal resisting force per unit area parallel to the cut face. Lap joints use single shear ($n=1$); double-cover butt and clevis joints use double shear ($n=2$).
- **Bearing stress ($\sigma_b$) and pressure ($p_b$)**: Contact stress on projected area $dt$. Use $\sigma_b$ for stationary pins/rivets and $p_b$ for moving journals.
- **Factor of safety ($N$)**: Failure stress divided by allowable stress (yield for ductile; ultimate for brittle).
- **Normal ($\epsilon$) and shear strain ($\gamma$)**: $\epsilon=\delta/L$ (dimensionless); $\gamma=\delta_s/h$ (radians).
- **Proportional and elastic limits**: Hooke's law is linear to the proportional limit; the elastic limit is the maximum stress with zero permanent set on unloading.
- **Yield point and 0.2% offset**: Mild steel yields at a sharp drop and plateau. Aluminum and non-yielding alloys use a line parallel to $E$ offset by $\epsilon=0.002$.
- **UTS and rupture stress**: Peak load over original area $A_0$ is UTS (where necking begins). Fracture load over $A_0$ is rupture stress, below UTS.
- **Resilience ($u_r$) and toughness ($u_t$)**: Elastic energy per unit volume to yield ($u_r$) vs. total energy per unit volume to rupture ($u_t$).
- **Poisson's ratio ($\nu$)**: $-\epsilon_{\text{lat}}/\epsilon_{\text{long}}$ ($1/m$ in Khurmi); isotropic range $0\le\nu\le 0.5$.
- **Bulk modulus ($K$)**: Hydrostatic stress divided by volumetric strain.

![[3.1-09-stress-strain-mild-steel.png|420]]
*Stress-strain diagram of mild steel in tension (schematic, strain axis exaggerated at yield). Khurmi Fig. 4.12, p. 98.*

> [!tip] Quick fact $1\text{ MPa}=1\text{ N/mm}^2=1\text{ MN/m}^2$; $1\text{ GPa}=1\text{ kN/mm}^2$; $1\text{ kip}=1000\text{ lb}$; $1\text{ ksi}=1000\text{ psi}$. Steel: $E\approx200\text{ GPa}$, $G\approx77\text{ GPa}$, $K\approx167\text{ GPa}$, $\nu\approx0.30$.

## 2. Formulas

**Axial, shear, punching, and bearing** ($P$ load in N or lb; $A$ area in $\text{mm}^2$ or $\text{in}^2$; $n$ shear planes): $$\sigma=\frac{P}{A},\qquad \tau=\frac{V}{A},\qquad A_{\text{shear}}=n\frac{\pi d^2}{4}$$ Punching: $P=\pi dt\tau_u$ (or perimeter$\times t$). Smallest punchable hole: $d=4t\tau_u/\sigma_c$. Bearing: $\sigma_b=P/(dtn)$; journal: $p_b=P/(ld)$.

![[3.1-04-single-double-shear.png|420]]
*Single and double shear of a pin. Khurmi Figs. 4.6 and 4.7, redrawn, pp. 93-94.*

![[3.1-05-punching-bearing.png|420]]
*Left: punching shear area. Right: projected bearing area. Khurmi pp. 94 and 96, redrawn.*

**Inclined plane** ($\theta$ from bar axis to plane normal; $\tau_{\max}=\sigma_0/2$ at $45^\circ$): $$\sigma_\theta=\sigma_0\cos^2\theta,\qquad \tau_\theta=\frac{\sigma_0}{2}\sin 2\theta$$

![[3.1-07-inclined-plane-stress.png|420]]
*Normal and shear stress on an inclined plane of an axial bar. Shear peaks at 45 degrees.*

**Deformation, safety, ductility, and energy** ($l$ original gauge length, $L_f$ final length, $A_0$ original area, $a$ neck area, $V$ volume): $$\epsilon=\frac{\delta}{L},\qquad \sigma=E\epsilon,\qquad \delta=\frac{PL}{AE},\qquad \gamma=\frac{\delta_s}{h},\qquad \tau=G\gamma$$ $N=\sigma_{\text{fail}}/\sigma_{\text{all}}$; $\%\text{El}=\frac{L_f-l}{l}\times100$; $\%\text{RA}=\frac{A_0-a}{A_0}\times100$; offset line: $\sigma=E(\epsilon-0.002)$. $$u_r=\frac{\sigma_y^2}{2E},\qquad U=\frac{\sigma^2 V}{2E},\qquad u_{\text{shear}}=\frac{\tau^2}{2G}$$

![[3.1-11-resilience-toughness.png|420]]
*Modulus of resilience (elastic triangle) and modulus of toughness (full area to rupture).*

**Elastic constants and generalized Hooke's law** (Khurmi writes $C$ or $N$ for $G$): $$\nu=-\frac{\epsilon_{\text{lat}}}{\epsilon_{\text{long}}},\qquad \epsilon_v=\epsilon_x+\epsilon_y+\epsilon_z=\epsilon(1-2\nu)\text{ (uniaxial)}$$ $$G=\frac{E}{2(1+\nu)},\qquad K=\frac{E}{3(1-2\nu)},\qquad E=\frac{9KG}{3K+G},\qquad \nu=\frac{3K-2G}{2(3K+G)}$$ $$\epsilon_x=\frac{1}{E}\left[\sigma_x-\nu(\sigma_y+\sigma_z)\right]\quad\text{(cyclic in }x,y,z\text{)}$$

**Thermal and impact loading** ($\alpha$ per $^\circ\text{C}$; $h$ free-fall height; $\delta_{\text{st}}=WL/AE$; $U=\frac{1}{2}mv^2$): $$\delta_T=\alpha L\Delta T,\qquad \sigma_T=E\alpha\Delta T\text{ (restrained)}$$ $$\sigma_i=\frac{W}{A}\left(1+\sqrt{1+\frac{2hAE}{WL}}\right),\qquad \sigma_{\text{sudden}}=\frac{2W}{A}\ (h=0),\qquad \sigma=\sqrt{\frac{2EU}{V}}$$

![[3.1-16-impact-factor.png|420]]
*Left: weight dropped through $h$ onto a collar. Right: impact factor vs. $h/\delta_{\text{st}}$. Khurmi Fig. 4.20, p. 113, redrawn.*

## 3. Worked answers

**1. Axial sizing and elongation** (Khurmi Ex. 4.3). Two rods carry $3.5\text{ MN}$ total; $\sigma_{\text{all}}=85\text{ MPa}$, $E=210\text{ GPa}$, $L=2.5\text{ m}$.

- $P_1=3.5\times10^6\text{ N}/2=1.75\times10^6\text{ N}$
- $A=(1.75\times10^6\text{ N})/(85\text{ N/mm}^2)=20,588.2\text{ mm}^2$
- $d=\sqrt{4(20,588.2)/\pi}=161.91\text{ mm}$
- $\delta=(85\text{ N/mm}^2)(2500\text{ mm})/(210,000\text{ N/mm}^2)=1.012\text{ mm}$
- $\boxed{d=162\text{ mm},\ \delta=1.012\text{ mm}}$

**2. Punching force** (Khurmi Ex. 4.6). Blank $d=60\text{ mm}$, $t=5\text{ mm}$, $\tau_u=350\text{ N/mm}^2$.

- $A=\pi(60\text{ mm})(5\text{ mm})=942.48\text{ mm}^2$
- $P=(942.48\text{ mm}^2)(350\text{ N/mm}^2)=329,867\text{ N}$
- $\boxed{P=329.9\text{ kN}}$

**3. Single vs. double shear** (board-style). A $20\text{ mm}$ pin fails in double shear at $300\text{ kN}$. With $N=3$, size a single-shear pin for $30\text{ kN}$.

- $\tau_u=300,000\text{ N}/[2(\pi/4)(20\text{ mm})^2]=477.46\text{ MPa}$
- $\tau_{\text{all}}=477.46/3=159.15\text{ MPa}$
- $d=\sqrt{4(30,000\text{ N})/[\pi(159.15\text{ N/mm}^2)]}=15.49\text{ mm}$
- $\boxed{d=15.5\text{ mm}}$

**4. Inclined plane** (board-style). A $20\times20\text{ mm}$ bar carries $40\text{ kN}$. Find stresses at $30^\circ$ and $45^\circ$.

- $\sigma_0=40,000\text{ N}/400\text{ mm}^2=100.0\text{ MPa}$
- $30^\circ$: $\sigma=100\cos^2 30^\circ=75.0\text{ MPa}$; $\tau=50\sin 60^\circ=43.3\text{ MPa}$
- $45^\circ$: $\sigma=100\cos^2 45^\circ=50.0\text{ MPa}$; $\tau=50\sin 90^\circ=50.0\text{ MPa}$
- $\boxed{30^\circ:\ 75.0,\ 43.3\text{ MPa};\ 45^\circ:\ 50.0,\ 50.0\text{ MPa}}$

**5. Tensile test** (Khurmi Ex. 4.10). Rod $d=12\text{ mm}$, $l=60\text{ mm}$, $L_f=80\text{ mm}$, neck $d_f=7\text{ mm}$, yield $3.4\text{ kN}$, ultimate $6.1\text{ kN}$.

- $A_0=(\pi/4)(12)^2=113.10\text{ mm}^2$; $a=(\pi/4)(7)^2=38.48\text{ mm}^2$
- $\sigma_y=3400/113.10=30.06\text{ MPa}$; $\sigma_u=6100/113.10=53.94\text{ MPa}$
- $\%\text{RA}=[(113.10-38.48)/113.10]\times100=66.0\%$
- $\%\text{El}=[(80-60)/60]\times100=33.3\%$[^1]
- $\boxed{\sigma_y=30.1\text{ MPa},\ \sigma_u=53.9\text{ MPa},\ \text{RA}=66.0\%,\ \text{El}=33.3\%}$

**6. Resilience and elastic constants** (board-style). Steel: $E=200\text{ GPa}$, $\sigma_y=250\text{ MPa}$, $d=25\text{ mm}$, $L=1\text{ m}$. Also find $E,\nu$ if $K=160\text{ GPa}$, $G=80\text{ GPa}$.

- $u_r=(250)^2/[2(200,000)]=0.15625\text{ N}\cdot\text{mm/mm}^3=156.25\text{ kJ/m}^3$
- $U=u_r(\pi/4)(25)^2(1000)=76,699\text{ N}\cdot\text{mm}=76.70\text{ J}$
- $E=9(160)(80)/[3(160)+80]=205.71\text{ GPa}$; $\nu=(480-160)/1120=0.2857$
- $\boxed{u_r=156.3\text{ kJ/m}^3,\ U=76.7\text{ J};\ E=205.7\text{ GPa},\ \nu=0.286}$

**7. Restrained thermal stress** (board-style). Steel rod ($d=25\text{ mm}$, $E=200\text{ GPa}$, $\alpha=11.7\times10^{-6}/^\circ\text{C}$), $\Delta T=60^\circ\text{C}$.

- $\sigma_T=(200,000)(11.7\times10^{-6})(60)=140.4\text{ MPa}$ (compression)
- $R=(140.4\text{ N/mm}^2)(\pi/4)(25\text{ mm})^2=68,919\text{ N}$
- $\boxed{\sigma_T=140.4\text{ MPa (C)},\ R=68.9\text{ kN}}$

**8. Falling-weight impact** (Khurmi Ex. 4.18). Drop $h=10\text{ mm}$ onto bar ($L=3\text{ m}$, $A=600\text{ mm}^2$, $E=200\text{ GPa}$); $\delta=2\text{ mm}$.

- $\sigma=E\delta/L=(200,000)(2)/3000=133.33\text{ MPa}$
- $k=2hAE/L=2(10)(600)(200,000)/3000=800,000\text{ N}$
- $\sigma A=(133.33)(600)=80,000\text{ N}$
- $W=(\sigma A)^2/(k+2\sigma A)=(80,000)^2/[800,000+2(80,000)]=6666.7\text{ N}$
- $\boxed{\sigma=133.3\text{ MPa},\ W=6667\text{ N}}$

## 4. Traps

1. **Shear planes.** Lap joints are single shear; double-cover butt and clevis joints are double shear (diameter drops by $0.707$).
2. **Bearing vs. punching area.** Bearing uses $dt$; punching shear uses $\pi dt$.
3. **Unit factors.** Pair N with $\text{mm}^2$ for MPa, kN with $\text{mm}^2$ for GPa. Convert kips ($\times1000\text{ lb}$), ksi ($\times1000\text{ psi}$), and short tons ($2000\text{ lb}$).
4. **Safety basis.** Yield for ductile, ultimate for brittle; never apply $N$ twice.
5. **Hooke's law limit.** Strictly up to the proportional limit (Khurmi marks elastic limit on p. 118).
6. **Elongation denominator.** Divide by original gauge length $l$, never final length $L_f$.
7. **Engineering stress.** Always divide by original area $A_0$; rupture plots below UTS.
8. **Constants.** $\nu\le0.5$. Khurmi uses $C$ or $N$ for $G$ and $1/m$ for $\nu$.
9. **Plane stress vs. strain.** Plane stress still has nonzero $\epsilon_z$; plane strain still has nonzero $\sigma_z$.
10. **Sudden vs. impact.** Sudden load ($h=0$) doubles stress and quadruples energy. Use $W(h+\delta)$ for dropped loads unless $h$ already includes $\delta$.
11. **Thermal stress.** $\sigma_T=E\alpha\Delta T$ does not depend on bar length $L$.

[^1]: Khurmi Ex. 4.10 (p. 101) divides by final length: $(80-60)/80=25\%$. By definition (p. 99), divide by original gauge length: $(80-60)/60=33.3\%$.
