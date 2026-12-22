---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Belts, chains & wire ropes"
drill: md2-flat-belts
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - belts
  - pulleys
---

# Flat Belt Drives and Pulleys - Reviewer

> [!abstract] What this lesson asks for
> - Flat belt speed classes, materials, densities, friction coefficients, standard sizes, and joint efficiencies.
> - Open, crossed, quarter-turn, idler, compound, cone, and fast-and-loose layouts with their geometric limits.
> - Velocity ratio with thickness, slip, and creep, plus open and crossed belt lengths and wrap angles.
> - Power capacity, belt width, centrifugal tension, maximum-power speed, and initial tension (elastic and Barth).
> - Pulley materials, crowning, and sizing of cast iron pulley rims, elliptical arms, and hubs.

Full treatment, derivations, and every worked step: [[Flat Belt Drives and Pulleys]].

## 1. Terms

- **Flat belt drive:** Flexible band over smooth-rimmed pulleys on shafts up to $8\text{ m}$ apart, driving by dry rim friction. Power depends on belt speed, tension, arc of contact on the smaller pulley, and service conditions.
- **Speed classes:** Light up to $10\text{ m/s}$ (farm and small machine tools); medium $10$ to $22\text{ m/s}$ (machine tools); heavy above $22\text{ m/s}$ (compressors, generators).
- **Belt materials:**
  - **Leather (oak- or chrome-tanned):** Steer-hide strips ($1.2$ to $1.5\text{ m}$), single- or double-ply (flesh-to-flesh). Place the smoother **hair side** against the pulley for higher grip. Ultimate strength $21$ to $35\text{ MPa}$ ($\text{FS}=8$ to $10$; $2.8\text{ MPa}$ normal life, $1.75\text{ MPa}$ for $\approx 15\text{ years}$).
  - **Cotton/fabric:** Stitched canvas duck treated with linseed oil for damp or outdoor service.
  - **Rubber:** Rubber-coated fabric plies; flexible for wet mills, destroyed by heat, oil, and grease.
  - **Balata:** Like rubber but $\approx 25\%$ stronger, acid-, water-, and oil-proof; softens above $40\ ^\circ\text{C}$.

![[15.5-01-leather-belt-layers.webp|420]]
*Fig. 18.2. Leather belts: (a) single layer, (b) double layer, hair side toward the pulley rim. (Khurmi Ch. 18, p. 679)*

| Material | $\rho$ ($\text{kg/m}^3$) | $\mu$ on CI/steel (Dry/Wet/Greasy) | Joint type | Efficiency (%) |
| :---- | :---- | :---- | :---- | :---- |
| Leather, oak | 1000 | 0.25 / 0.20 / 0.15 | Factory cemented endless | 90 to 100 |
| Leather, chrome | 1000 | 0.35 / 0.32 / 0.22 | Shop cemented | 80 to 90 |
| Rubber | 1140 | 0.30 / 0.18 / n/a | Machine wire laced | 75 to 85 |
| Balata | 1110 | 0.32 / 0.20 / n/a | Hand wire / raw-hide | 70 to 80 / 60 to 70 |
| Canvas / woven | 1220 (1170/1250) | n/a | Metal belt hooks | 35 to 40 |

- **Drive layouts:**
  - **Open:** Parallel shafts, same rotation; put **tight side on bottom** so upper slack sag increases wrap.
  - **Crossed (twist):** Parallel shafts, opposite rotation; wrap $>180^\circ$ on both pulleys, but runs rub, so keep center distance $\ge 20b$ and $v<15\text{ m/s}$.
  - **Quarter-turn:** Perpendicular shafts, one direction; pulley face width $\ge 1.4b$ (add guide pulley for reversal).
  - **Idler, compound, cone, fast-and-loose:** Idler rides slack side near small pulley to raise wrap; compound uses countershafts; stepped cone shifts speeds; fast-and-loose pairs a keyed fast pulley (slightly larger rim) with a bushed free loose pulley.
- **Slip vs. creep:** Slip is gross loss of friction grip (reduced by tension or wrap); creep is unavoidable elastic micro-motion as the belt stretches on the tight side and contracts on the slack side. Both lower driven speed.
- **Pulleys and crowning:** Cast iron pulleys use straight or curved elliptical arms (curved arms yield during cooling to prevent shrinkage cracks) and **crowning** of **$9\text{ mm}$ per $300\text{ mm}$** face width to self-center the belt. Steel pulleys are $40$ to $60\%$ lighter ($5\text{ mm}$ uniform rim) for high speed; wooden pulleys are $2/3$ the weight with higher grip; paper pulleys suit short-center motor shafts.

>
> [!tip] Quick fact Standard thicknesses: **5, 6.5, 8, 10, 12 mm**; standard widths run from **25 to 600 mm** (e.g., 100, 112, 125, 140, 160, 180, 200, 224, 250, 280 mm). Philippine board exams cap flat leather belts at **4,000 to 4,500 fpm** ($\approx 20$ to $23\text{ m/s}$).

## 2. Formulas

Units unless noted: $d,r,x,L,b,t$ in $\text{m}$ (or consistent $\text{mm}$ in ratios/stress); $N$ in $\text{r.p.m.}$; $v$ in $\text{m/s}$; $T_1,T_2,T_C,T,T_0$ in $\text{N}$; $\theta$ in $\text{rad}$; $P$ in $\text{W}$; $\sigma,\sigma_b,\tau$ in $\text{MPa}$ ($\text{N/mm}^2$).

### Velocity ratio, slip, creep, and Barth friction

$$v=\frac{\pi dN}{60} \qquad \frac{N_2}{N_1}=\frac{d_1+t}{d_2+t}\left(1-\frac{s}{100}\right) \qquad \frac{N_4}{N_1}=\frac{d_1d_3}{d_2d_4}\left(1-\frac{s_1}{100}\right)\left(1-\frac{s_2}{100}\right)$$

$$\frac{N_2}{N_1}=\frac{d_1}{d_2}\cdot\frac{E+\sqrt{\sigma_2}}{E+\sqrt{\sigma_1}} \qquad \mu=0.54-\frac{42.6}{152.6+v}\quad(v\text{ in m/min, Barth leather on CI})$$

- Total slip $s=s_1+s_2$ (%); drop $t$ if belt thickness is neglected.

### Belt length and angle of contact

![[15.5-06-open-belt-length.webp|420]]
*Fig. 18.13. Open belt geometry showing center distance $x$ and $\sin\alpha=(r_1-r_2)/x$. (Khurmi Ch. 18, p. 688)*

![[15.5-07-crossed-belt-length.webp|420]]
*Fig. 18.14. Crossed belt geometry showing $\sin\alpha=(r_1+r_2)/x$. (Khurmi Ch. 18, p. 690)*

- **Open:** $\sin\alpha=\dfrac{r_1-r_2}{x}=\dfrac{d_1-d_2}{2x}$, small-pulley arc $\theta=(180^\circ-2\alpha)\dfrac{\pi}{180^\circ}$ (Faires approx.: $\theta\approx 180^\circ-60\dfrac{D-d}{C}$ in deg).

$$L_{\text{open}}=\pi(r_1+r_2)+2x+\frac{(r_1-r_2)^2}{x}=\frac{\pi}{2}(d_1+d_2)+2x+\frac{(d_1-d_2)^2}{4x}$$

- **Crossed:** $\sin\alpha=\dfrac{r_1+r_2}{x}=\dfrac{d_1+d_2}{2x}$, both-pulley arc $\theta=(180^\circ+2\alpha)\dfrac{\pi}{180^\circ}$. Because $L_{\text{cross}}$ depends only on $(r_1+r_2)$ and $x$, one crossed belt fits every cone-pulley step when $r_1+r_2$ is constant.

$$L_{\text{cross}}=\pi(r_1+r_2)+2x+\frac{(r_1+r_2)^2}{x}=\frac{\pi}{2}(d_1+d_2)+2x+\frac{(d_1+d_2)^2}{4x}$$

### Power, tensions, centrifugal tension, and initial tension

![[15.5-08-tension-ratio.webp|420]]
*Fig. 18.16. Belt element equilibrium under $T$, $T+\delta T$, normal reaction $R_N$, and friction $\mu R_N$. (Khurmi Ch. 18, p. 693)*

$$P=(T_1-T_2)v \qquad \frac{T_1}{T_2}=e^{\mu\theta} \qquad T_C=mv^2\quad(m=bt\rho)$$

$$T=\sigma bt=T_1+T_C \qquad T_0=\frac{T_1+T_2+2T_C}{2} \qquad \sqrt{T_1}+\sqrt{T_2}=2\sqrt{T_0}\text{ (Barth, no }T_C\text{)}$$

- Include $T_C$ for $v>10\text{ m/s}$ ($T=T_1$ below $10\text{ m/s}$). If $\mu$ or $\theta$ differs between pulleys, the **smaller $\mu\theta$** governs.
- **Maximum power condition** ($dP/dv=0$):

$$T=3T_C \qquad T_1=\frac{2T}{3} \qquad v_{\max P}=\sqrt{\frac{T}{3m}}=\sqrt{\frac{\sigma}{3\rho}}$$

![[15.5-14-max-power-speed-curve.webp|420]]
*Tension split and power vs. speed ($T=1600\text{ N}$, $m=1.0\text{ kg/m}$): power peaks at $v=23.1\text{ m/s}$ where $T_C=T/3$ and $T_1=2T/3$.*

### Cast iron pulley design

![[15.5-16-pulley-crown-and-arm-section.webp|420]]
*Crowned rim with face allowance and elliptical arm cross-section ($a_1=2b_1$ in plane of rotation).*

- **Rim:** Hoop stress $\sigma_t=\rho v^2$ ($\rho=7200\text{ kg/m}^3$). Face width $B=1.25b$, or IS 2122: $b+13\text{ mm}$ ($b\le 125$), $+25$ ($125$ to $250$), $+38$ ($250$ to $375$), $+50$ (to $500\text{ mm}$). Rim thickness $t_r=\frac{D}{300}+2$ to $\frac{D}{200}+3\text{ mm}$ (single) or $\frac{D}{200}+6\text{ mm}$ (double).
- **Arms:** Web for $D<200\text{ mm}$; $n=4$ ($200$ to $600\text{ mm}$); $n=6$ ($600$ to $1500\text{ mm}$); two rows if $B>D$. Half the arms ($n/2$) take torque $T=60P/(2\pi N)$ as cantilevers ($a_1=2b_1$, taper $1/48$ to $1/32$):

$$M=\frac{2T}{n} \qquad Z=\frac{\pi}{32}b_1a_1^2=\frac{\pi}{8}b_1^3 \qquad \sigma_b=\frac{M}{Z}$$

- **Hub:** Outer diameter $d_1=1.5d+25\text{ mm}\le 2d$; length $L=\frac{\pi}{2}d$ with $\frac{2}{3}B\le L\le B$.

## 3. Worked answers

### 1. Compound drive with slip (Khurmi Ex. 18.1)

Given: $N_1=150\text{ r.p.m.}$, $d_1=750\text{ mm}$, $d_2=450\text{ mm}$, $d_3=900\text{ mm}$, $d_4=150\text{ mm}$, $s_1=s_2=2\%$.

- No slip: $N_4=150\text{ r.p.m.}\times\frac{750\text{ mm}}{450\text{ mm}}\times\frac{900\text{ mm}}{150\text{ mm}}=\boxed{1500\text{ r.p.m.}}$
- With slip: $N_4=1500\text{ r.p.m.}\times(1-0.02)^2=\boxed{1440.6\text{ r.p.m.}}$

### 2. Crossed belt length, contact, and power (Khurmi Ex. 18.2)

Given: $d_1=0.45\text{ m}$, $d_2=0.20\text{ m}$, $x=1.95\text{ m}$, $N_1=200\text{ r.p.m.}$, $T_1=1000\text{ N}$, $\mu=0.25$ ($v<10\text{ m/s}$).

- $L=\pi(0.225+0.100)\text{ m}+2(1.95\text{ m})+\frac{(0.325\text{ m})^2}{1.95\text{ m}}=\boxed{4.975\text{ m}}$
- $\sin\alpha=\frac{0.325\text{ m}}{1.95\text{ m}}=0.1667\implies\alpha=9.59^\circ\implies\theta=180^\circ+2(9.59^\circ)=\boxed{199.2^\circ}=3.477\text{ rad}$
- $T_2=\frac{1000\text{ N}}{e^{0.25\times 3.477}}=\frac{1000\text{ N}}{2.385}=419.3\text{ N}$; $v=\frac{\pi(0.45\text{ m})(200\text{ r.p.m.})}{60\text{ s/min}}=4.712\text{ m/s}$
- $P=(1000-419.3)\text{ N}(4.712\text{ m/s})=2736\text{ W}=\boxed{2.74\text{ kW}}$

### 3. Belt width with centrifugal tension (Khurmi Ex. 18.4)

Given: $d=1.5\text{ m}$, $N=300\text{ r.p.m.}$, $P=30\text{ kW}$, $\theta=\frac{11}{24}(360^\circ)=165^\circ=2.880\text{ rad}$, $\mu=0.3$, $t=9.5\text{ mm}$, $\rho=1100\text{ kg/m}^3$, $\sigma=2.5\text{ MPa}$.

- $v=\frac{\pi(1.5\text{ m})(300\text{ r.p.m.})}{60\text{ s/min}}=23.56\text{ m/s}$; $T_1-T_2=\frac{30,000\text{ W}}{23.56\text{ m/s}}=1273.2\text{ N}$
- $R=e^{0.3\times 2.880}=2.372\implies T_1=1273.2\text{ N}\times\frac{2.372}{2.372-1}=2200.9\text{ N}$
- $T_C=(b)(0.0095\text{ m})(1100\text{ kg/m}^3)(23.56\text{ m/s})^2=5801.5,b\text{ N}$; $T=(2.5\times 10^6\text{ N/m}^2)(b)(0.0095\text{ m})=23,750,b\text{ N}$
- $2200.9+5801.5,b=23,750,b\implies b=0.1226\text{ m}=122.6\text{ mm}\implies\boxed{b=125\text{ mm}}$

### 4. Power at speed and absolute max power (Khurmi Ex. 18.8)

Given: $b=100\text{ mm}$, $t=10\text{ mm}$, $v=1000\text{ m/min}=16.67\text{ m/s}$, $T_1-T_2=1.8T_2$ ($T_1=2.8T_2$), $\sigma=1.6\text{ MPa}$, $\rho=1000\text{ kg/m}^3$.

- $T=(1.6\text{ N/mm}^2)(100\text{ mm})(10\text{ mm})=1600\text{ N}$; $m=(0.10\text{ m})(0.010\text{ m})(1000\text{ kg/m}^3)=1.00\text{ kg/m}$
- $T_C=(1.00)(16.67)^2=277.8\text{ N}\implies T_1=1322.2\text{ N}$, $T_2=472.2\text{ N}$
- $P=(1322.2-472.2)\text{ N}(16.67\text{ m/s})=14,167\text{ W}=\boxed{14.17\text{ kW}}$
- $v_{\max P}=\sqrt{\frac{1600\text{ N}}{3(1.00\text{ kg/m})}}=\boxed{23.09\text{ m/s}}$; $T_1=\frac{2(1600)}{3}=1066.7\text{ N}$, $T_2=381.0\text{ N}$
- $P_{\max}=(1066.7-381.0)\text{ N}(23.09\text{ m/s})=15,836\text{ W}=\boxed{15.84\text{ kW}}$[^1]

### 5. Power from initial tension (Khurmi Ex. 18.9)

Given: open belt, $d_1=1.5\text{ m}$, $d_2=1.0\text{ m}$, $x=4.8\text{ m}$, $T_0=3000\text{ N}$, $N_2=400\text{ r.p.m.}$, $\mu=0.3$, $m=1.5\text{ kg/m}$.

- $v=\frac{\pi(1.0\text{ m})(400\text{ r.p.m.})}{60\text{ s/min}}=20.94\text{ m/s}$; $T_C=(1.5)(20.94)^2=658.0\text{ N}$
- $T_1+T_2=2(3000)-2(658.0)=4684.1\text{ N}$
- $\sin\alpha=\frac{0.75-0.50}{4.8}=0.0521\implies\alpha=2.99^\circ\implies\theta=174.0^\circ=3.037\text{ rad}$
- $R=e^{0.3\times 3.037}=2.487\implies T_2=\frac{4684.1\text{ N}}{3.487}=1343.2\text{ N}$, $T_1=3340.9\text{ N}$
- $P=(3340.9-1343.2)\text{ N}(20.94\text{ m/s})=41,840\text{ W}=\boxed{41.84\text{ kW}}$[^2]

### 6. Belt, shaft, and cast iron pulley sizing (Khurmi Ex. 19.3)

Given: $D=0.9\text{ m}$, $P=7.5\text{ kW}$, $N=200\text{ r.p.m.}$, safe pull $14.5\text{ N/mm}$, $T_1=2T_2$, $n=6$ arms ($a_1=2b_1$, $\sigma_b=15\text{ MPa}$), shaft $\tau=63\text{ MPa}$.

- $v=\frac{\pi(0.9\text{ m})(200\text{ r.p.m.})}{60\text{ s/min}}=9.425\text{ m/s}$ ($<10\text{ m/s}$); $T_1-T_2=\frac{7500\text{ W}}{9.425\text{ m/s}}=795.8\text{ N}\implies T_1=1591.6\text{ N}$
- $b=\frac{1591.6\text{ N}}{14.5\text{ N/mm}}=109.8\text{ mm}\implies\boxed{b=112\text{ mm}}$
- $T=\frac{60(7500\text{ W})}{2\pi(200\text{ r.p.m.})}=358.1\text{ N}\cdot\text{m}=358,100\text{ N}\cdot\text{mm}$; $d=\left(\frac{16\times 358,100}{\pi\times 63}\right)^{1/3}=30.7\text{ mm}\implies\boxed{d=35\text{ mm}}$
- Rim (IS 2122): $\boxed{B=112+13=125\text{ mm}}$; $\boxed{t_r=\frac{900}{300}+2=5\text{ mm}}$
- Arms ($n=6$): $M=\frac{2(358,100)}{6}=119,366\text{ N}\cdot\text{mm}$; $b_1=\left(\frac{8\times 119,366}{\pi\times 15}\right)^{1/3}=27.3\text{ mm}\implies\boxed{b_1=30\text{ mm},\ a_1=60\text{ mm}}$
- Hub: $d_1=1.5(35)+25=77.5\text{ mm}>2d=70\text{ mm}\implies\boxed{d_1=70\text{ mm}}$; $L=\frac{\pi}{2}(35)=55.0\text{ mm}<\frac{2}{3}(125)=83.3\text{ mm}\implies\boxed{L=85\text{ mm}}$

## 4. Traps

- **Degrees inside $e^{\mu\theta}$:** Always convert $\theta$ to radians before taking the exponential.
- **Statics subscript swap:** Statics writes $T_2=T_1e^{\mu\beta}$ ($T_2>T_1$); Machine Design writes $T_1/T_2=e^{\mu\theta}$ ($T_1>T_2$). Identify the tight side from the physics.
- **Barth friction speed unit:** Enter $v$ in **m/min**, not m/s, in $\mu=0.54-42.6/(152.6+v)$.
- **Radii vs. diameters in belt length:** Use $(r_1\mp r_2)^2/x$ with radii or $(d_1\mp d_2)^2/(4x)$ with diameters; dropping the $4$ is a common slip.
- **Compound drive slip:** Apply $(1-s/100)$ once per belt stage, giving $(1-s/100)^2$ for two stages.
- **Unequal pulleys ($\mu\theta$):** When $\mu$ or $\theta$ differs between pulleys, slip starts on the pulley with the smaller product $\mu\theta$.
- **Centrifugal tension role:** $T_C=mv^2$ cancels out of $(T_1+T_C)-(T_2+T_C)$, so it does not change $P=(T_1-T_2)v$ for fixed $T_1,T_2$, yet it reduces $T_1=T-T_C$ whenever $v>10\text{ m/s}$. At max power, $T_C=T/3$ and $T_1=2T/3$.
- **Initial tension vs. friction (Khurmi Ex. 18.11):** Raising $T_0$ by $10\%$ raises power by $10.0\%$, beating a $10\%$ rise in $\mu$ ($\approx 9.0$ to $9.1\%$). Subtract $2T_C$ from $2T_0$ only when $T_C$ is included.
- **Pulley arm units and hub caps:** Convert $T$ to $\text{N}\cdot\text{mm}$ before dividing by $\sigma_b$ in $\text{MPa}$, use $n/2$ arms ($M=2T/n$), and enforce $d_1\le 2d$ and $\frac{2}{3}B\le L\le B$.

[^1]: Khurmi rounds $v_{\max P}$ to $23.1\text{ m/s}$ and prints $P_{\max}=15.85\text{ kW}$.

[^2]: Khurmi rounds $v=21\text{ m/s}$ and $e^{\mu\theta}=2.49$, printing $42.1\text{ kW}$ (unrounded gives $41.84\text{ kW}$).
