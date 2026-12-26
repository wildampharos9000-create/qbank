---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
drill: melem-epicyclic-planetary-gear-trains
board-subject: MD
tags:
  - machine-elements
  - reviewer
  - epicyclic-gears
  - differentials
  - geneva-drive
---

# Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms - Reviewer

> [!abstract] What this lesson asks for
> - Coaxial, assembly, and adjacency checks for simple planetary sets
> - Willis equation, tabular superposition, six operating modes, planet speed, and compound Fergusson trains
> - Torque equilibrium, holding torque, tooth load sharing, and rolling vs. circulating-power efficiency
> - Open bevel differentials, split-$\mu$ Torsen LSD torque, and planetary AWD center differentials
> - External and internal Geneva sizing, dwell fractions, peak velocity, and entry acceleration
> - Ratchet self-locking checks and cam indexer inertial torque comparisons

Full treatment, derivations, and all eleven worked examples: [[Epicyclic (Planetary) Gear Trains, Differentials, and Intermittent Mechanisms]].

## 1. Terms

- **Epicyclic (planetary) train:** Gear train whose planets spin on pins mounted to a rotating carrier $A$ ($F=2$ until one coaxial member among sun $S$, ring $R$, or carrier $A$ is fixed).
- **Arm-locked train value ($e$):** Fixed-axis speed ratio from first gear $F$ to last gear $L$ in the carrier frame.
- **Fergusson's paradox:** A one-tooth change in a compound epicyclic train near $e=1$ flips output direction while yielding high reduction.
- **Holding torque ($T_{\text{hold}}$):** Reaction torque from housing bolts or brakes on a stationary member ($\omega=0$, zero power).
- **Rolling vs. coupling power:** Rolling power $T_i(\omega_i-\omega_A)$ crosses teeth and loses power to friction; coupling power $T_i\omega_A$ rides straight through the carrier.
- **Open bevel differential:** Symmetric bevel epicyclic train ($e=-1$) giving mean cage speed and a 50/50 torque split.
- **Torque Bias Ratio (TBR):** Ratio of high-traction to low-traction wheel torque in a torque-sensing LSD ($2.5:1$ to $4:1$ typical).
- **Geneva drive:** Intermittent drive converting steady crank motion into index and dwell via tangential slot entry.
- **Ratchet and pawl:** Toothed wheel and pivoted pawl giving unidirectional stepping or one-way holding.
- **Escapement:** Oscillator-regulated mechanism releasing an escape wheel one tooth per cycle with small impulses.
- **Star wheel:** Intermittent drive pairing Geneva entry/exit slots with partial gear teeth for independent dwell.
- **Cam indexer:** 3D cam track driving preloaded followers with zero entry/exit acceleration and finite jerk.

| Mode | Fixed | Input | Output | $n_{\text{out}}/n_{\text{in}}$ | Action |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | $R$ | $S$ | $A$ | $N_S/(N_S+N_R)$ | Forward reduction ($<0.5$) |
| 2 | $S$ | $R$ | $A$ | $N_R/(N_S+N_R)$ | Forward reduction ($0.5$ to $1$) |
| 3 | $R$ | $A$ | $S$ | $(N_S+N_R)/N_S$ | Forward overdrive ($>2$) |
| 4 | $S$ | $A$ | $R$ | $(N_S+N_R)/N_R$ | Forward overdrive ($1$ to $2$) |
| 5 | $A$ | $S$ | $R$ | $-N_S/N_R$ | Reverse reduction |
| 6 | Any two | Any | Any | $+1$ | Direct drive |

*Six operating modes of a simple planetary set.*

## 2. Formulas

### Planetary geometry and kinematics

Tooth counts $N_S,N_P,N_R$, planets $k$, module $m$ (mm), speeds $n$ (rpm), $\omega=2\pi n/60$ (rad/s), external meshes $q$.

![[epicyclic-geometry-constraints.webp|420]]
*Figure 1. 4-planet layout ($24/18/60$) and adjacency triangle. Source: reading pack.*

$$N_R=N_S+2N_P \qquad \frac{N_S+N_R}{k}\in\mathbb{Z} \qquad (N_S+N_P)\sin!\left(\frac{\pi}{k}\right)>N_P+2$$

$$e=\frac{n_L-n_A}{n_F-n_A}=(-1)^q\frac{\prod N_{\text{drivers}}}{\prod N_{\text{driven}}} \qquad N_Sn_S+N_Rn_R=(N_S+N_R)n_A$$

- Planet speed: $(n_P-n_A)/(n_S-n_A)=-N_S/N_P$; meshing velocity $v_{\text{rel}}=r_S|\omega_S-\omega_A|$.
- Compound Fergusson ($A$ fixed, $q=2$): $e=+\frac{N_AN_C}{N_BN_D}$, $n_D=n_a(1-e)$.

![[epicyclic-modes-and-fergusson.webp|420]]
*Figure 2. Six mode ratios ($30/20/70$) and Fergusson axial section. Source: reading pack.*

### Torque, tooth load, and efficiency

External torques $T_S,T_A,T_R$ ($\text{N}\cdot\text{m}$), $r_S=mN_S/2$ (m), $\eta_0=\eta_{\text{pair}}^2$, load-sharing factor $K_\gamma=1.10$ to $1.25$ (AGMA 6123).

$$T_S+T_A+T_R=0 \qquad T_S:T_R:T_A=N_S:N_R:-(N_S+N_R)$$

$$W_{t,\text{design}}=K_\gamma\frac{T_S}{k,r_S} \qquad T_{R,\text{hold}}=T_{A,\text{load}}-T_S$$

- Simple Mode 1 ($R$ fixed, $S\to A$): $\eta=1-(1-\eta_0)\frac{N_R}{N_S+N_R}=\frac{N_S+N_R\eta_0}{N_S+N_R}$.
- Fergusson ($e_0>1$): $\frac{|P_{\text{roll},D}|}{P_{\text{out}}}=\frac{e_0}{e_0-1}=|VR|+1$, $\eta=\frac{\eta_0(e_0-1)}{e_0-\eta_0}$.

![[epicyclic-torque-and-efficiency.webp|420]]
*Figure 3. Torque balance ($\eta=97\%$) and efficiency curves. Source: reading pack.*

### Differentials

Track $T$ (m), turn radius $R$ (m), cage speed $n_c$ (rpm), cage torque $T_c$ ($\text{N}\cdot\text{m}$), low-traction limit $T_{\min}$.

$$n_c=\frac{n_L+n_R}{2} \qquad n_{\text{o/i}}=n_c!\left(1\pm\frac{T}{2R}\right) \qquad T_{\text{open}}=2T_{\min} \qquad T_{\text{LSD}}=(1+\text{TBR})T_{\min}$$

- Planetary AWD center diff ($A$ in, $S$ front, $R$ rear): $T_{\text{front}}/T_c=N_S/(N_S+N_R)$, $T_{\text{rear}}/T_c=N_R/(N_S+N_R)$.

![[differential-types-and-torque.webp|420]]
*Figure 4. AWD center diff ($36/72$) and split-$\mu$ traction plot. Source: reading pack.*

### Geneva drives, ratchets, and cam indexers

Slots $n\ge 3$, center distance $C$ (mm), $\omega_1$ (rad/s), index angle $\Delta\theta$ (rad), index time $t_{\text{idx}}$ (s), inertia $I$ ($\text{kg}\cdot\text{m}^2$), friction $\mu$.

$$\lambda=\frac{a}{C}=\sin!\left(\frac{\pi}{n}\right) \qquad a=C\lambda \qquad b=C\cos!\left(\frac{\pi}{n}\right)$$

- Fractions (top = motion): external $\frac{1}{2}\mp\frac{1}{n}$; internal $\frac{1}{2}\pm\frac{1}{n}$.
- Peak velocity ($\varphi=0$): ext. $\omega_1\frac{\lambda}{1-\lambda}$; int. $\omega_1\frac{\lambda}{1+\lambda}$.
- Entry acceleration (infinite jerk): $|\alpha_2/\omega_1^2|_{\text{entry}}=\tan(\pi/n)$ (equals $\alpha_{\max}$ for internal).
- External peak angle: $\cos\varphi_{\max}=\sqrt{\left(\frac{1+\lambda^2}{4\lambda}\right)^2+2}-\frac{1+\lambda^2}{4\lambda}$.

![[geneva-external-vs-internal.webp|420]]
*Figure 5. Velocity and acceleration for external ($n=4,6$) and internal ($n=4$) Geneva drives. Source: reading pack.*

- Ratchet (inward angle $\theta_{\text{in}}>0$): $\rho=\arctan\mu$, $T_{\text{hold}}=F_p\cos\theta_{\text{in}}\cdot R_r$.
- Cam indexer: $\alpha_{\max}=C_a\Delta\theta/t_{\text{idx}}^2$, $T_{\max}=I\alpha_{\max}$; $C_a=2\pi$ (cycloidal), $4.8881$ (mod-trap).

![[intermittent-mechanisms-comparison.webp|420]]
*Figure 6. Ratchet friction cone and Geneva vs. cam indexer acceleration. Source: reading pack.*

## 3. Worked answers

**1. Planetary geometry ($N_S=24,N_P=18,N_R=60$).**

- Coaxial: $24+2(18)=60=N_R$ (pass)
- $k=4$: $84/4=21\in\mathbb{Z}$; $42\sin 45^\circ=29.70>20$ $\Rightarrow$ $\boxed{k=4\text{ passes}}$
- $k=5$: $84/5=16.80\notin\mathbb{Z}$ $\Rightarrow$ $\boxed{k=5\text{ fails}}$
- $k=6$: $84/6=14\in\mathbb{Z}$; $42\sin 30^\circ=21.00>20$ $\Rightarrow$ $\boxed{k=6\text{ passes}}$

**2. Mode 1 planet speed and $v_{\text{rel}}$ ($30/20/70,m=3\text{ mm},n_S=1200\text{ rpm}$).**

- $n_A=(30/100)(1200)=360.0\text{ rpm}$
- $n_P=360-(30/20)(1200-360)=\boxed{-900.0\text{ rpm}}$
- $v_{\text{rel}}=0.045(2\pi\cdot 840/60)=\boxed{3.96\text{ m/s}}$ (vs. $v_{\text{abs}}=5.65\text{ m/s}$)

**3. Compound Fergusson ($N_A=100\text{ fixed},N_B=20,N_C=21,N_D=99,n_a=1000\text{ rpm}$).**

- Coaxial: $100+20=99+21=120$
- $e=+(100\times 21)/(20\times 99)=+35/33=1.06061$
- $n_D=1000(1-35/33)=\boxed{-60.61\text{ rpm}}$ ($VR=-16.50$)
- Planet ($x=-1000,y=1000$): $n_B=n_C=-5(-1000)+1000=\boxed{+6000.0\text{ rpm}}$

**4. Holding torque and tooth load ($24/18/60,k=4,m=3\text{ mm},15\text{ kW},1500\text{ rpm},\eta=0.97,K_\gamma=1.15$).**

- $\omega_S=2\pi(1500)/60=157.08\text{ rad/s}$; $T_S=15,000/157.08=95.49\text{ N}\cdot\text{m}$
- $VR=84/24=3.50$; $n_A=428.57\text{ rpm}$; $\omega_A=44.88\text{ rad/s}$
- $T_{A,\text{load}}=0.97(15,000)/44.88=\boxed{324.20\text{ N}\cdot\text{m}}$; $T_{R,\text{hold}}=324.20-95.49=\boxed{228.71\text{ N}\cdot\text{m}}$
- $W_{t,\text{avg}}=95.49/[4(0.036)]=663.15\text{ N}$; $W_{t,\text{design}}=1.15(663.15)=\boxed{762.6\text{ N}}$

**5. Efficiency ($\eta_{\text{pair}}=0.985,\eta_0=0.970225$).**

- Simple ($24/60$): $\eta=1-(1-0.970225)(60/84)=\boxed{97.87\%}$
- Fergusson ($e_0=35/33$): $\eta=0.970225(2/33)/(35/33-0.970225)=\boxed{65.06\%}$

**6. Bevel differential vs. 3:1 Torsen ($T_{L,\max}=120\text{ N}\cdot\text{m},T=1.56\text{ m},R=12\text{ m},n_c=615.38\text{ rpm}$).**

- $n_{\text{o/i}}=615.38(1\pm 1.56/24)=\boxed{655.4\text{ / }575.4\text{ rpm}}$
- Open: $2(120)=\boxed{240.0\text{ N}\cdot\text{m}}$; Torsen 3:1: $(1+3)(120)=\boxed{480.0\text{ N}\cdot\text{m}}$

**7. 4-slot Geneva ($C=120\text{ mm},N_1=90\text{ rpm},\omega_1=9.4248\text{ rad/s}$).**

- $\lambda=\sin 45^\circ=0.7071$; $a=b=\boxed{84.85\text{ mm}}$
- Ext.: $t_{\text{idx}}=0.167\text{ s}$, $t_{\text{dwl}}=0.500\text{ s}$, $\omega_{2,\max}=\boxed{22.75\text{ rad/s}}$, $\alpha_{\max}=5.407\omega_1^2=\boxed{480.3\text{ rad/s}^2}$
- Int.: $t_{\text{idx}}=0.500\text{ s}$, $t_{\text{dwl}}=0.167\text{ s}$, $\omega_{2,\max}=\boxed{3.90\text{ rad/s}}$, $\alpha_{\max}=\omega_1^2\tan 45^\circ=\boxed{88.8\text{ rad/s}^2}$

**8. Ratchet and cam indexer.**

- Ratchet ($24\text{T},R_r=80\text{ mm},\mu=0.15,F_p=1200\text{ N},\theta_{\text{in}}=12^\circ$): $\rho=8.53^\circ$; $T_{\text{hold}}=1200\cos 12^\circ(0.080)=\boxed{93.90\text{ N}\cdot\text{m}}$
- Indexer ($I=0.085\text{ kg}\cdot\text{m}^2,\Delta\theta=\pi/2\text{ rad},t_{\text{idx}}=0.25\text{ s},60\text{ cpm}$): Geneva $\boxed{18.14\text{ N}\cdot\text{m}}$; cycloidal $\boxed{13.42\text{ N}\cdot\text{m}}$; mod-trap $\boxed{10.44\text{ N}\cdot\text{m}}$

## 4. Traps

- **Sign of $e_0$:** One external mesh ($S$-$P$) and one internal mesh ($P$-$R$) give $q=1$, so $e_0=-N_S/N_R$. Dropping the minus sign corrupts $N_S+N_R$.
- **Internal mesh direction:** A planet inside a ring turns the same way as the ring; only external meshes reverse rotation.
- **Assembly without adjacency:** Integer $(N_S+N_R)/k$ does not guarantee planet tip clearance; always check $(N_S+N_P)\sin(\pi/k)>N_P+2$.
- **Relative planet speed:** Tooth stress and bearing life use $n_P-n_A$, not absolute speed $n_P$.
- **Holding torque sign:** Same-sense input/output (Mode 1) gives $|T_{\text{out}}|-|T_{\text{in}}|$; opposite-sense (Mode 5, reversing Fergusson) gives $|T_{\text{out}}|+|T_{\text{in}}|$.
- **Efficiency ($\eta\neq\eta_0$):** Simple reducers exceed $\eta_0$; Fergusson trains drop far below $\eta_0$ from circulating power. Note: use $\eta=(N_S+N_R\eta_0)/(N_S+N_R)$ for Mode 1 (the reading pack's first inline expression swaps $N_S$ and $N_R$ before correcting it two lines later).
- **Friction lowers holding torque:** With $\eta<1$, $T_{A,\text{load}}$ falls while $T_S$ stays fixed, so housing bolts carry less torque.
- **Open diff and Torsen on ice:** Open diffs send equal torque $T_{\min}$ to both wheels; pure Torsen needs nonzero $T_{\min}$ (light brake drag if one tire lifts).
- **Geneva sign swap:** External has dwell $>180^\circ$ and $\lambda/(1-\lambda)$; internal has dwell $<180^\circ$ and $\lambda/(1+\lambda)$.
- **Zero entry velocity vs. shock:** Geneva tangency makes $\omega_2=0$ at entry, but $\alpha_2$ jumps instantly to $\omega_1^2\tan(\pi/n)$.
- **Cam indexer inputs:** Use active index time $t_{\text{idx}}$ (not $T_{\text{cyc}}$) and $\Delta\theta$ in radians.
