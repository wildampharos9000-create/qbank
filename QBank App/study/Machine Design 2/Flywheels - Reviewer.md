---
type: reviewer
area: Machine Design
subject: Machine Design 2
topic: "Flywheels & governors"
drill: md2-flywheels
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - flywheel
---

# Flywheels - Reviewer

> [!abstract] What this lesson asks for
> - Contrast a flywheel and a governor, and compute $C_S$ (or $C_f$) and steadiness $m$.
> - Find $\Delta E$ from turning-moment loop areas, engine power and $C_E$, or triangular power strokes.
> - Size rim mass, weight, mean diameter $D$, and section $b \times t$ (SI and US) from $\Delta E$, hoop stress $\sigma_t$, or rim speed limits.
> - Check hoop stress, Lanza combined rim stress, and split-rim bolts or shrink links.
> - Solve punching presses (force, energy, motor power, geared rim size) and size the shaft, hub, key, and elliptical arms.

Full treatment, derivations and every worked step: [[Flywheels]].

## 1. Terms

- **Flywheel:** Heavy rotating mass keyed to a shaft that stores energy when supply exceeds demand (speed rises) and releases it when demand exceeds supply (speed falls), limiting speed swing within one cycle.
- **Flywheel vs. governor:** A flywheel controls cyclic speed fluctuation within one cycle from torque variation; a governor controls mean speed over many cycles when external load changes by regulating fuel or steam supply.
- **Coefficient of fluctuation of speed ($C_S$ or $C_f$):** Ratio of maximum speed swing $(N_1-N_2)$ to mean speed $N$. Its reciprocal is the **coefficient of steadiness**, $m=1/C_S$.
- **Turning moment diagram:** Torque $T$ vs. crank angle $\theta$ over one cycle. Curve area equals cycle work; loops above and below **mean resisting torque** $T_{\text{mean}}$ give energy stored and released.
- **Maximum fluctuation of energy ($\Delta E$):** Largest minus smallest cumulative running energy in one cycle ($E_{\max}-E_{\min}$). Max speed occurs after a surplus loop; min speed after a deficit loop.
- **Coefficient of fluctuation of energy ($C_E$):** $\Delta E / W_{\text{cycle}}$. Typical values: single-cylinder double-acting steam 0.21; cross-compound steam 0.096; single-cylinder 4-stroke gas 1.93; 4-cylinder 4-stroke 0.066; 6-cylinder 4-stroke 0.031.
- **Construction by diameter:** Below 600 mm: solid **web**; 600 mm to 2.5 m: one-piece **arm** wheel (usually 6 straight elliptical arms); above 2.5 m: two-piece **split flywheel** to prevent casting shrinkage cracks.
- **Relative rim joint strength (solid = 1.00):** Flanged bolted between arms 0.25; flanged bolted on an arm 0.50; shrink links 0.60; cotter/anchor joint 0.70.

![[15.7-00-flywheel-assembly-and-speed-band.webp|420]]
*Arm-type flywheel parts (rim, elliptical arms, hub, sunk key) and speed band $N_1-N_2$ around mean speed $N$.*

| Service | Permissible $C_S$ |
| :---- | :---- |
| Crushers and hammers | 0.200 |
| Punching, shearing, and power presses | 0.10 to 0.15 (0.05 to 0.10 in MD Ref.) |
| Pumps and reciprocating compressors | 0.03 to 0.05 |
| Belt-driven engines and machine tools | 0.030 |
| Paper, textile looms, rolling mills | 0.025 |
| Gear transmission; spinning machinery | 0.020; 0.010 to 0.020[^1] |
| Electrical generators (AC/DC; direct DC) | 0.003; 0.002 |

> [!tip] Quick fact Rim mass scales as $1/C_S$. Presses tolerate large $C_S$ (0.10 to 0.20) to deliver impact work; generators need $C_S = 0.002$ to $0.003$ and heavier rims.

## 2. Formulas

### Speed fluctuation and cycle energy

$$C_S = \frac{N_1-N_2}{N} = \frac{2(N_1-N_2)}{N_1+N_2} = \frac{\omega_1-\omega_2}{\omega} = \frac{v_1-v_2}{v}, \qquad m = \frac{1}{C_S}$$

$$T_{\text{mean}} = \frac{P}{\omega} = \frac{60P}{2\pi N}, \qquad W_{\text{cycle}} = T_{\text{mean}}\theta = \frac{60P}{n}, \qquad C_E = \frac{\Delta E}{W_{\text{cycle}}}$$

$P$ in W, $N$ in rpm, $\omega=2\pi N/60$ rad/s; $\theta=2\pi$ rad ($n=N$) for steam/2-stroke, $\theta=4\pi$ rad ($n=N/2$) for 4-stroke. Extreme speeds: $N_{1,2}=N(1\pm C_S/2)$. Diagram scale: $1\text{ mm}^2=(\text{N}\cdot\text{m/mm})\times(\text{rad/mm})$. Triangular power stroke (base $\pi$ rad): $T_{\max}=2W_E/\pi$, $\Delta E=W_E[(T_{\max}-T_{\text{mean}})/T_{\max}]^2$.

![[15.7-04-multicylinder-areas.webp|420]]
*Multi-cylinder turning moment diagram with surplus loops $a_1, a_3, a_5$ and deficit loops $a_2, a_4, a_6$. Khurmi Ch. 22, Fig. 22.4.*

### Stored energy, rim mass, and stresses

$$\Delta E = \tfrac{1}{2}I(\omega_1^2-\omega_2^2) = I\omega^2 C_S = mk^2\omega^2 C_S = 2EC_S$$

$$m = \frac{\Delta E}{v^2 C_S} = \pi Dbt\rho \quad (\text{SI, kg}), \qquad W = \frac{g\Delta E}{v^2 C_S} \quad (\text{US, lb};; g=32.2\text{ ft/s}^2)$$

$$\sigma_t = \rho v^2 = \rho R^2\omega^2 \quad (\text{Pa}), \qquad \sigma = \tfrac{3}{4}\sigma_t+\tfrac{1}{4}\sigma_b = \rho v^2\left(0.75+\frac{4.935R}{n^2t}\right)$$

Thin rim uses $k\approx R$, $v=R\omega=\pi DN/60$, standard $b/t=2$ (belt pulley: $b$ is 20 to 40 mm wider than belt). Densities: cast iron $7260\text{ kg/m}^3$ (7200 or 7250 in problems); cast steel 7800 to $7860\text{ kg/m}^3$. If arms/hub take $p\%$ of inertia, the rim carries $(100-p)\%$ of $\Delta E$; board rule when total weight is asked without a share: $W_{\text{total}}=1.10W_{\text{rim}}$. Area $A$ cancels in $\sigma_t=\rho v^2$, so allowable $\sigma_t$ sets $v=\sqrt{\sigma_t/\rho}$ and $D=60v/(\pi N)$. Board rim speed caps: **cast iron 6000 ft/min (30.5 m/s)**; **cast steel 10,000 ft/min (50.8 m/s)** in Llovido/MD Ref. (12,000 ft/min in some reviewers).

![[15.7-07-flywheel-rim-section.webp|420]]
*Flywheel rim cross-section $b \times t$ at mean radius $R$, with hub and arms. Khurmi Ch. 22, Fig. 22.9.*

![[15.7-08-rim-between-arms.webp|420]]
*Rim span $l = \pi D/n$ between adjacent arms modeled as a fixed-ended beam under centrifugal load. Khurmi Ch. 22, Fig. 22.11.*

### Punching presses, arms, hub, and split joints

$$A_s = P_{\text{hole}}t_p, \quad F_s = A_s\tau_u, \quad E_{\text{hole}} = \tfrac{1}{2}F_st_p, \quad P = \frac{E_{\text{hole}}(\text{holes/min})}{60\eta}, \quad \Delta E = E_{\text{hole}}(1-f_{\text{cut}})$$

$P_{\text{hole}}=\pi d$ for round holes (full perimeter for non-circular), $\tau_u$ takes no factor of safety, $f_{\text{cut}}$ is cut fraction per rev. US tonnage rule ($d, t_p$ in in.): $F_{\text{tons}}\approx 80dt_p$ (steel), $65dt_p$ (brass).

![[15.7-11b-punching-press-energy-cycle.webp|420]]
*Triangular punching force-displacement model ($E_{\text{hole}}=\tfrac{1}{2}F_st_p$) and single-cycle press energy exchange.*

- **Arms (cantilever at hub radius $r$):** $\sigma_{t1}=\tfrac{3}{4}\rho v^2$; $M=\dfrac{T_{\max}(R-r)}{Rn}$; $\sigma_{b1}=M/Z$; belt pull adds $\sigma_{b2}=\dfrac{(T_1-T_2)(R-r)}{(n/2)Z}$. Elliptical section ($a_1=2b_1$): $Z=\dfrac{\pi}{32}b_1a_1^2\approx 0.05a_1^3$; taper 20 and 10 mm/m; FOS $\ge 8$ (15 for presses).
- **Shaft, hub, key, and split rim:** $T_{\max}=\dfrac{\pi}{16}\tau d_1^3$ ($2T_{\text{mean}}$ if unstated); hub $d=2d_1$, $l=b$; key $T_{\max}=Lw\tau(d_1/2)$. Split-rim bolts resist $F=\sigma_t A$; shrink links across both seams resist $2\sigma_t A$ with $w=(1.25\text{ to }1.35)h$.

![[15.7-09-arm-cantilever.webp|420]]
*Flywheel arm modeled as a cantilever fixed at hub radius $r$ and loaded at rim radius $R$ by $T/(Rn)$. Khurmi Ch. 22, Fig. 22.16.*

## 3. Worked answers

### 1. Loop areas, hoop stress diameter, and 92% rim share (Khurmi Ex. 22.5)

Given: $N=600$ rpm; scales $1\text{ mm}=250\text{ N}\cdot\text{m}$, $1\text{ mm}=3^\circ$; areas $+160,-172,+168,-191,+197,-162\text{ mm}^2$; speed $\pm 1\%$; $\sigma_t=6$ MPa; $\rho=7250\text{ kg/m}^3$; $b=2t$; rim share 92%.

- $1\text{ mm}^2=250(3\pi/180)=13.09\text{ N}\cdot\text{m}$; cumulative: $0,+160,-12,+156,-35,+162,0$; swing $=197\text{ mm}^2$
- $\Delta E=197(13.09)=2579\text{ N}\cdot\text{m}$, $\omega=62.83\text{ rad/s}$, $C_S=0.02$, $I=\dfrac{2579}{(62.83)^2(0.02)}=\boxed{32.66\text{ kg}\cdot\text{m}^2}$
- $v=\sqrt{6\times 10^6/7250}=28.77\text{ m/s}$, $D=\dfrac{60(28.77)}{\pi(600)}=\boxed{0.916\text{ m}}$ (use 915 mm)
- $m=\dfrac{0.92(2579)}{(28.77)^2(0.02)}=\boxed{143.3\text{ kg}}$; $143.3=2t^2(\pi\times 0.916)(7250)\Rightarrow t=\boxed{60\text{ mm}}$, $b=\boxed{120\text{ mm}}$

### 2. Steam engine with $C_E$ and 5% hub share (Khurmi Ex. 22.3)

Given: $P=150$ kW, $N=80$ rpm (double-acting steam, $n=N$), $C_E=0.1$, speed $\pm 2\%$, $D=2.0$ m, rim share 95%, $\rho=7200\text{ kg/m}^3$.

- $\omega=8.378\text{ rad/s}$, $C_S=0.04$, $W_{\text{cycle}}=60(150,000)/80=112,500\text{ N}\cdot\text{m}$
- $(\Delta E)_{\text{rim}}=0.95(0.1)(112,500)=10,687.5\text{ N}\cdot\text{m}$
- $m=\dfrac{10,687.5}{(1.0)^2(8.378)^2(0.04)}=\boxed{3807\text{ kg}}$[^2], $A=\dfrac{3807}{\pi(2.0)(7200)}=\boxed{0.0842\text{ m}^2}$

### 3. Geared punching press in SI units (Khurmi Ex. 22.9)

Given: 25 strokes/min, 25 mm hole in 18 mm plate, $\tau_u=300$ MPa, $f_{\text{cut}}=0.10$, $\eta=0.95$, gear ratio 9:1, $C_S=0.10$, $D=1.4$ m, $b=2t$, rim share 95%, $\rho=7250\text{ kg/m}^3$, allowable $\sigma_t=6$ MPa.

- $A_s=\pi(25)(18)=1413.7\text{ mm}^2$, $F_s=1413.7(300)=424,115\text{ N}$
- $E_{\text{hole}}=\tfrac{1}{2}(424,115)(0.018)=3817\text{ N}\cdot\text{m}$, $P=\dfrac{3817(25)}{60(0.95)}=\boxed{1.674\text{ kW}}$
- $(\Delta E)_{\text{rim}}=0.95(0.90)(3817)=3264\text{ N}\cdot\text{m}$, $N=9(25)=225\text{ rpm}$, $\omega=23.56\text{ rad/s}$
- $m=\dfrac{3264}{(0.7)^2(23.56)^2(0.10)}=\boxed{120.0\text{ kg}}$, $t=\boxed{44\text{ mm}}$, $b=\boxed{88\text{ mm}}$
- $v=\pi(1.4)(225)/60=16.49\text{ m/s}$, $\sigma_t=7250(16.49)^2=\boxed{1.97\text{ MPa}}<6\text{ MPa}$ (safe)

### 4. US customary punching press with square hole (Board Ex. 10)

Given: $N=240$ rpm, $v_{\text{fpm}}=5400$ ft/min, 1.0 in. square hole in 0.50 in. steel ($\tau_u=50,000$ psi), flywheel supplies 85% of $E_{\text{hole}}$, $C_S=0.10$, $W_{\text{total}}=1.10W_{\text{rim}}$.

- $A_s=4(1.0)(0.50)=2.0\text{ in.}^2$, $F_s=2.0(50,000)=\boxed{100,000\text{ lbf}}$ (50.0 tons)
- $E_{\text{hole}}=\tfrac{1}{2}(100,000)(0.50/12)=\boxed{2083\text{ ft}\cdot\text{lb}}$, $\Delta E=0.85(2083.3)=1770.8\text{ ft}\cdot\text{lb}$
- $v=5400/60=90.0\text{ ft/s}$, $D=\dfrac{5400}{\pi(240)}=\boxed{7.16\text{ ft}}$ (85.9 in.)
- $W_{\text{rim}}=\dfrac{32.2(1770.8)}{0.10(90.0)^2}=\boxed{70.4\text{ lb}}$, $W_{\text{total}}=1.10(70.40)=\boxed{77.4\text{ lb}}$

### 5. Complete four-stroke flywheel and hardware sizing (Khurmi Ex. 22.10)

Given: 4-stroke, $P=180$ kW, $N=240$ rpm, $\sigma_t=5.2$ MPa, $C_S=0.03$, $W_E=\tfrac{4}{3}W_{\text{cycle}}$, $T_{\text{shaft,max}}=2T_{\text{mean}}$, $\rho=7220\text{ kg/m}^3$, $b=2t$, $\tau=40$ MPa, 6 arms ($\sigma_b=15$ MPa, $b_1=0.5a_1$).[^3]

- $T_{\text{mean}}=60(180,000)/(2\pi\times 240)=7162\text{ N}\cdot\text{m}$, $W_{\text{cycle}}=7162(4\pi)=90,000\text{ N}\cdot\text{m}$
- $W_E=120,000\text{ N}\cdot\text{m}$, $T_{\max}=2(120,000)/\pi=76,394\text{ N}\cdot\text{m}$, $\Delta E=120,000[(76,394-7162)/76,394]^2=98,555\text{ N}\cdot\text{m}$
- $v=\sqrt{5.2\times 10^6/7220}=26.84\text{ m/s}$, $D=60(26.84)/(\pi\times 240)=\boxed{2.136\text{ m}}$ ($R=1.068$ m)
- $\omega=25.13\text{ rad/s}$, $m=98,555/[(1.068)^2(25.13)^2(0.03)]=\boxed{4561\text{ kg}}$; $t=\boxed{220\text{ mm}}$, $b=\boxed{440\text{ mm}}$
- $T_{\text{shaft,max}}=14,324\text{ N}\cdot\text{m}$, $d_1=[16(14,324\times 10^3)/(\pi\times 40)]^{1/3}=122.2\text{ mm}$ ($\boxed{125\text{ mm}}$)
- Hub: $d=\boxed{250\text{ mm}}$ ($r=0.125$ m), $l=\boxed{440\text{ mm}}$; key ($36\times 20$): $L=14,324\times 10^3/[36(40)(62.5)]=\boxed{160\text{ mm}}$
- Arms: $M=14,324(1.068-0.125)/(1.068\times 6)=2108\text{ N}\cdot\text{m}$, $a_1=[2108\times 10^3/(0.05\times 15)]^{1/3}=141.1\text{ mm}$ ($\boxed{140\times 70\text{ mm}}$)
- Lanza rim stress: $\sigma=7220(26.84)^2[0.75+4.935(1.068)/(36\times 0.22)]=\boxed{7.36\text{ MPa}}<15\text{ MPa}$ (safe)

### 6. Split flywheel bolts and shrink links (Khurmi Ex. 22.13)

Given: $D_o=1.80$ m, $D_i=1.35$ m, $b=300$ mm, $N=250$ rpm, 4 bolts ($\sigma=35$ MPa), 4 shrink links ($\sigma=40$ MPa, $w=1.25h$), $\rho=7200\text{ kg/m}^3$.

- $D=1.575$ m, $t=0.225$ m, $v=\pi(1.575)(250)/60=20.62\text{ m/s}$, $\sigma_t=7200(20.62)^2=3.06\text{ MPa}$
- $F=\sigma_t A=(3.06\times 10^6)(0.30\times 0.225)=206,574\text{ N}$
- Bolts: $4(\tfrac{\pi}{4}d_c^2)(35)=206,574\Rightarrow d_c=43.3\text{ mm}$ ($\boxed{\text{M56}}$)
- Shrink links: $4(1.25h^2)(40)=2(206,574)\Rightarrow h=45.5\text{ mm}$ ($\boxed{46\times 58\text{ mm}}$)

## 4. Traps

- **$\pm x\%$ of mean speed gives $C_S=2x\%$.** A $\pm 2\%$ band is $C_S=0.04$; "total fluctuation of 2%" is $C_S=0.02$.
- **Four-stroke cycles span $4\pi$ rad ($n=N/2$).** Using $2\pi$ halves $W_{\text{cycle}}$ and rim mass.
- **Do not swap $C_S$ and $C_E$.** $C_S$ is speed ratio; $C_E$ is energy ratio ($\Delta E=C_E W_{\text{cycle}}=I\omega^2 C_S$).
- **Convert diagram angle scale to radians.** Degrees inflate $\Delta E$ by $180/\pi\approx 57.3$. Cumulative areas must close to 0.
- **Apply rim inertia share before solving for $m$.** If arms and hub take 5%, size the rim for $0.95\Delta E$.
- **Punching energy carries $\tfrac{1}{2}$, and $\tau_u$ takes no FOS.** Force drops linearly from $F_s$ to zero ($E_{\text{hole}}=\tfrac{1}{2}F_st_p$).
- **Use the flywheel's own shaft speed in geared presses.** Multiply crankshaft rpm by the gear ratio before finding $\omega$ and $v$.
- **$\sigma_t=\rho v^2$ outputs pascals.** Multiply MPa by $10^6$ before taking $\sqrt{\sigma_t/\rho}$.
- **US rim weight requires $g=32.2\text{ ft/s}^2$.** Omitting $g$ in $W=g\Delta E/(v^2 C_S)$ gives slugs instead of pounds.
- **Arm lever length is $(R-r)$, not $R$.** Measure from hub outer radius $r=d/2=d_1$ to mean rim radius $R$.
- **Convention splits:** Cast steel rim limit is 10,000 ft/min (Llovido/MD Ref.) vs. 12,000 ft/min in some reviewers; bolted split-rim joint strength is 0.50 (on arm) or 0.25 (between arms) in Khurmi vs. 0.75 in some reviewers. Follow the figure stated in the problem.

[^1]: Khurmi Table 22.1 prints "0.10 to 0.020" for spinning machinery, a misprint for 0.010 to 0.020 (p. 778).

[^2]: Khurmi rounds $\omega$ to 8.4 rad/s (exact 8.378) and prints $m=3790$ kg; $A=0.084\text{ m}^2$ is unchanged (p. 786).

[^3]: Khurmi states $N=240$ rpm in the stem but uses 250 rpm for rim speed ($D=2.04$ m, $m=4995$ kg, $t=235$ mm) and misprints hub length as "0.47 mm" for 0.47 m (pp. 804-807).
