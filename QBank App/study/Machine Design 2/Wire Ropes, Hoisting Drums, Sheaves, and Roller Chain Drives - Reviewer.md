---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Belts, chains & wire ropes"
drill: md2-wire-ropes-chains
board-subject: MD
tags:
  - machine-design-2
  - reviewer
---

# Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives - Reviewer

> [!abstract] What this lesson asks for
> - Wire rope constructions, cores, regular vs. Lang lay, steel grades, and fastener efficiencies.
> - Hoist rope direct, bending, acceleration, and starting loads under Khurmi SI and Faires US rules.
> - Elastic stretch, groove bearing pressure, fatigue life ($p/\sigma_u$), drum sizing, fleet angle, and traction drives.
> - ANSI roller chain pitch, chord pitch diameter, chordal fluctuation, even link count, center distance, and sag.
> - ANSI link-plate fatigue ($H_1$) vs. roller-bushing impact ($H_2$), strand count, pin bearing pressure, and Lubrication Types I to IV.

Full treatment, derivations, and complete worked steps: [[Wire Ropes, Hoisting Drums, Sheaves, and Roller Chain Drives]].

## 1. Terms

- **Wire rope ($s\times w$):** Strands times wires per strand ($6\times 7$ haulage, $6\times 19$ standard hoist, $6\times 37$ and $8\times 19$ extra-flexible). Finer cold-drawn wires have higher ultimate strength (1200 to 2400 MPa; up to 340 ksi).
- **Core:** Fibre cores (hemp, jute, sisal) cushion strands and hold lubricant; IWRC resists heat and drum crushing, adding 7.5% strength and 10% weight.
- **Regular vs. Lang lay:** Regular (cross) lay twists wires opposite to strands so internal torques cancel and the rope resists spinning. Lang (parallel) lay twists both the same way for better abrasion resistance and flexibility, but spins unless guided.
- **Preformed rope:** Strands are pre-shaped into their helix before closing, lowering residual stress and preventing unlaying when cut.
- **End fasteners:** Zinc spelter socket 100%, spliced thimble or offset-thimble clips 90%, regular thimble with clips 85%, three-bolt clamps 75%. Splicing cuts strength by 25 to 30%.
- **Fleet angle ($\alpha$):** Angle between the rope line to the drum flange and a plane perpendicular to the drum axis; limit to $1.5^\circ$ (plain) or $2.0^\circ$ (grooved).
- **Bush roller chain:** Hardened pin (outer plates), bushing (inner plates), and free-turning roller; positive drive up to 20 m/s (4000 fpm) at up to 98% efficiency.
- **Silent chain:** Inverted-tooth plates that ride higher on teeth as pitch wears, self-compensating up to 40 m/s.
- **Chordal action:** Radial rise and fall of the incoming strand over a polygonal sprocket, pulsing speed once per tooth.

![[wr-ch-01-wire-rope-anatomy.webp|420]]
*Wire rope cross-sections and regular vs. Lang lay. Khurmi Ch. 20, Figs. 20.7-20.8.*

![[wr-ch-04-roller-chain-anatomy.webp|420]]
*Bush roller chain joint and sprocket chord geometry. Khurmi Ch. 21, Figs. 21.2, 21.7.*

| Rope | $d_w$ (SI / US) | Area $A$ / $A_m$ | Weight $w$ (SI N/m / US lb/ft) | Min. / pref. $D$ |
| :---- | :---- | :---- | :---- | :---- |
| $6\times 7$ | $0.106d$ / $0.111D_r$ | $0.38d^2$ / $0.38D_r^2$ | $0.0347d^2$ / $1.52D_r^2$ | $42d$ / $72d$ |
| $6\times 19$ | $0.063d$ / $0.067D_r$ | $0.38d^2$ / $0.40D_r^2$ | $0.0363d^2$ / $1.60D_r^2$ | $30d$ / $45d$ |
| $6\times 37$ | $0.045d$ / $0.048D_r$ | $0.38d^2$ / $0.40D_r^2$ | n/a / $1.55D_r^2$ | $18d$ / $27d$ |
| $8\times 19$ | $0.050d$ / n/a | $0.35d^2$ / n/a | n/a | $21d$ / $31d$ |

*$d$ in mm (Khurmi), $D_r$ in in (Faires). $6\times 19$ Faires $F_u$ (short tons): MPS $32D_r^2$ ($195\text{ ksi}$), PS $36D_r^2$ ($225\text{ ksi}$), IPS $42D_r^2$ ($260\text{ ksi}$), VHS $48D_r^2$ ($300\text{ ksi}$).*

## 2. Formulas

### Wire ropes, drums and traction sheaves

Axial, acceleration, no-slack starting, and Reuleaux bending loads ($W$ payload, $w$ rope weight):

$$W_a=\frac{W+w}{g}a \qquad F_t=(W+w)\left(1+\frac{a}{g}\right) \qquad W_{st}=2(W+w)$$

$$\sigma_b=\frac{E_{\text{eff}}d_w}{D} \qquad W_b=\sigma_b A$$

- **Khurmi (SI):** $E_r=84\text{ GPa}$, $W_{\text{work}}=W+w+W_b$, $W_{\text{acc}}=W_{\text{work}}+W_a$, $W_{\text{start}}=W_{st}+W_b$, $\text{FS}=W_u/W_{\text{eff}}$.
- **Faires (US):** $E=30\times 10^6\text{ psi}$ for bending, $N=(F_u-F_b)/F_t$.

Elastic stretch ($E_r=12\times 10^6\text{ psi}$ for $6\times 19$, $6\times 37$), groove pressure, and fatigue FS:

$$\delta=\frac{FL}{A_m E_r} \qquad U=\frac{1}{2}F\delta \qquad p=\frac{2F_t}{D_r D_s} \qquad N_f=\frac{D_r D_s(p/\sigma_u)\sigma_u}{2F_t}$$

> [!tip] Quick fact Groove pressure limits ($6\times 19$): cast iron $\le 500\text{ psi}$ ($3.45\text{ MPa}$), cast steel $\le 900\text{ psi}$ ($6.2\text{ MPa}$), manganese steel $\le 2500\text{ psi}$. For $6\times 19$, $p/\sigma_u\approx 0.0015$ gives $\approx 7\times 10^5$ bends.

![[wr-ch-02-hoist-loads-fatigue.webp|420]]
*Mine-hoist load cases and Reuleaux bending stress vs. $D/d$ ($E_r=84\text{ GPa}$). Reading pack Fig. 2.*

Grooved drum ($r_g\approx 0.525d$ to $0.55d$, $p_g>d$, $n_{\text{dead}}=2$ to $3$), fleet angle, reeving ($n_p$ parts), and traction drive ($\theta$ in rad):

$$n_{\text{tot}}=\left\lceil\frac{L_{\text{rope}}}{\pi D}\right\rceil+n_{\text{dead}} \qquad L_d=n_{\text{tot}}p_g \qquad \tan\alpha=\frac{L_d/2}{L_{\text{lead}}}$$

$$F_{\text{line}}=\frac{W}{n_p\eta_{\text{reev}}} \qquad L_{\text{rope}}=n_p H_{\text{lift}} \qquad \frac{F_1}{F_2}=e^{f\theta} \qquad F_2=W_{\text{cw}}\left(1-\frac{a}{g}\right)$$

![[wr-ch-03-drum-groove-fleet.webp|420]]
*Helical drum groove profile and fleet-angle plan view. Khurmi Ch. 20, Fig. 20.9.*

### Roller chain drives

ANSI pitch: drop last digit (0 standard, 1 light, 5 rollerless) and divide by 8 for $p$ in inches. Pitch diameter, outside diameter, speed, max pitch ($n$ in rpm), and chordal fluctuation:

$$D=\frac{p}{\sin(180^\circ/T)} \qquad D_o=D+0.8d_1 \qquad v_m=\frac{\pi D n}{12}\text{ fpm} \qquad p\le\left(\frac{900}{n}\right)^{2/3}$$

$$\frac{v_{\max}-v_{\min}}{v_{\max}}=1-\cos\left(\frac{180^\circ}{T}\right)$$

![[wr-ch-05-chordal-action-curve.webp|420]]
*Chordal rise/drop geometry and speed fluctuation vs. teeth $T$. Khurmi Ch. 21, Fig. 21.11.*

Link count ($C_p=C/p$, round up to even integer), exact center distance $x$, and fixed-center sag ($S=C+(K-K_{\text{calc}})p/2$):

$$K=2C_p+\frac{T_1+T_2}{2}+\left(\frac{T_2-T_1}{2\pi}\right)^2\frac{1}{C_p} \qquad h=0.433\sqrt{S^2-C^2}$$

$$x=\frac{p}{4}\left[K-\frac{T_1+T_2}{2}+\sqrt{\left(K-\frac{T_1+T_2}{2}\right)^2-8\left(\frac{T_2-T_1}{2\pi}\right)^2}\right]$$

ANSI single-strand ratings ($H_{\text{rated}}=\min(H_1,H_2)$; $K_r=29$ for No. 40 to 240, $17$ for 25/35, $3.4$ for 41) and pin bearing pressure:

$$H_1=0.004N_1^{1.08}n_1^{0.9}p^{3-0.07p} \qquad H_2=K_r\left(\frac{100N_1}{n_1}\right)^{1.5}p^{0.8}$$

$$F=\frac{33,000H_{\text{design}}}{v_m} \qquad p_b=\frac{F/N_{\text{strands}}}{C_p(E+2J)}$$

Khurmi SI total load and quick breaking check ($p$ in mm): $W=P/v+mv^2+kmgx$, $W_B\approx 106p^2\text{ N}$.

![[wr-ch-06-chain-rating-envelope.webp|420]]
*ANSI No. 60 ($N_1=21$) rating envelope and Lubrication Types I to IV. Reading pack Fig. 6.*

> [!tip] Quick fact Lubrication ceilings: **Type I** manual $\le 300\text{ fpm}$, **Type II** drip $\le 1300\text{ fpm}$, **Type III** bath/disc $\le 2300\text{ fpm}$, **Type IV** oil stream $>2300\text{ fpm}$. ANSI multi-strand factors: $1.0, 1.7, 2.5, 3.3, 4.6$ (1, 2, 3, 4, 6 strands).

## 3. Worked answers

**1. Mine hoist FS (Khurmi Ex. 20.11).** Given: $8\times 19$ ($n=152$), $d=38\text{ mm}$, $D=2000\text{ mm}$, $W=50\text{ kN}$, $L=900\text{ m}$, $w_{\text{unit}}=53\text{ N/m}$, $a=1.5\text{ m/s}^2$, $d_w=0.05d$, $\sigma_u=1880\text{ MPa}$, $E_r=84,000\text{ MPa}$. $d_w=0.05(38\text{ mm})=1.90\text{ mm}$ $A=\frac{\pi}{4}(1.90\text{ mm})^2(152)=430.96\text{ mm}^2$ $W_u=(1880\text{ N/mm}^2)(430.96\text{ mm}^2)=810,212\text{ N}$ $w=(53\text{ N/m})(900\text{ m})=47,700\text{ N}$ $W_b=[(84,000\text{ MPa})(1.90\text{ mm})/(2000\text{ mm})](430.96\text{ mm}^2)=34,391\text{ N}$ $W_a=(50,000+47,700\text{ N})(1.5/9.81)=14,939\text{ N}$ $W_{st}=2(97,700\text{ N})=195,400\text{ N}$ $W_{\text{work}}=132,091\text{ N}$, $W_{\text{acc}}=147,030\text{ N}$, $W_{\text{start}}=229,791\text{ N}$ $$\boxed{\text{FS}*{\text{work}}=6.13,\quad \text{FS}*{\text{acc}}=5.51,\quad \text{FS}_{\text{start}}=3.53}$$

**2. US hoist FS, fatigue and stretch (Faires Prob. 866).** Given: $6\times 19$ IPS, $D_r=1.75\text{ in}$, $D_s=96\text{ in}$, $W_h=20\text{ kips}$, $L=400\text{ ft}$, $0\to 1600\text{ fpm}$ in $6\text{ s}$, $N_f=1.35$, gradual load $14\text{ kips}$. $a=1600/(60\times 6)=4.444\text{ ft/s}^2$ $wL=1.60(1.75\text{ in})^2(400\text{ ft})=1960\text{ lb}=1.960\text{ kips}$ $F_t=(21.960\text{ kips})(1+4.444/32.2)=24.99\text{ kips}$ $F_u=42(1.75)^2(2\text{ kips/ton})=257.25\text{ kips}$ $F_b=[(30,000\text{ ksi})(0.067\times 1.75\text{ in})/(96\text{ in})](0.40\times 1.75^2\text{ in}^2)=44.88\text{ kips}$ $N=(257.25-44.88\text{ kips})/(24.99\text{ kips})=8.50$ $p=2(24,991\text{ lb})/(1.75\times 96\text{ in}^2)=297.5\text{ psi}$ $p/\sigma_u=2(1.35)(24.99\text{ kips})/(1.75\times 96\times 260)=0.001545$ $\delta=(14\text{ kips})(4800\text{ in})/(1.225\text{ in}^2\times 12,000\text{ ksi})=4.57\text{ in}$ $U=\frac{1}{2}(14\text{ kips})(4.57\text{ in})=32.0\text{ in}\cdot\text{kips}$ $$\boxed{N=8.50,\quad p=297.5\text{ psi};(\approx 7\times 10^5\text{ bends}),\quad \delta=4.57\text{ in},\quad U=32.0\text{ in}\cdot\text{kips}}$$

**3. Traction-sheave drive (Faires Prob. 871).** Given: $\theta=540^\circ=3\pi\text{ rad}$, $W_{\text{cw}}=3220\text{ lb}$, $a=4\text{ ft/s}^2$ upward, $6\times 19$ MPS ($\sigma_u=195\text{ ksi}$, $F_u=64,000D_r^2\text{ lb}$), $N=6$, $N_f=1.1$, $p/\sigma_u=0.0015$. $F_2=(3220\text{ lb})(1-4/32.2)=2820\text{ lb}$ $F_1(f=0.10)=(2820\text{ lb})e^{0.10(3\pi)}=7237\text{ lb}$ $F_1(\text{dry rubber }f=0.495)=(2820\text{ lb})e^{0.495(3\pi)}=299,466\text{ lb}$[^1] $D_r=\sqrt{6(7237\text{ lb})/64,000}=0.824\text{ in}\rightarrow 7/8\text{ in}$ $D_s=2(1.1)(7237\text{ lb})/(0.875\text{ in}\times 0.0015\times 195,000\text{ psi})=62.2\text{ in}$ $$\boxed{F_1=7237\text{ lb};(299,466\text{ lb rubber}),\quad D_r=7/8\text{ in},\quad D_s=62.2\text{ in}}$$

**4. ANSI No. 60 roller chain design and sag (Faires Prob. 861).** Given: $30\text{ hp}$, 100% overload ($H_{\text{design}}=60\text{ hp}$), $N_1=21$, $N_2=42$, $n_1=1000\text{ rpm}$, fixed $C=24.0\text{ in}$ ($C_p=32$), $p=0.75\text{ in}$, $K_r=29$, $A_b=0.1610\text{ in}^2$. $p_{\max}=(900/1000)^{2/3}=0.932\text{ in}>0.75\text{ in}$ (OK) $D_1=(0.75\text{ in})/\sin(180^\circ/21)=5.032\text{ in}$ $\Delta v/v_{\max}=1-\cos(180^\circ/21)=1.12\%$ $K_{\text{calc}}=2(32)+31.5+[21/(2\pi)]^2/32=95.849\rightarrow K=96\text{ links}$ ($72.0\text{ in}$) $S=24.00+(96-95.849)(0.75\text{ in})/2=24.057\text{ in}$ $h=0.433\sqrt{24.057^2-24.000^2}=0.714\text{ in}$ $H_1=0.004(21)^{1.08}(1000)^{0.9}(0.75)^{3-0.07(0.75)}=23.00\text{ hp/strand}$ $H_2=29(2100/1000)^{1.5}(0.75)^{0.8}=70.11\text{ hp/strand}\implies H_{\text{rated}}=23.00\text{ hp/strand}$ $N_{\text{strands}}=60/23.00=2.61\rightarrow 3\text{ strands}$ (Faires; 4 strands under ANSI $K_{\text{strand}}=2.5$) $v_m=\pi(5.032\text{ in})(1000\text{ rpm})/12=1317.4\text{ fpm}>1300\text{ fpm}\rightarrow\text{Type III bath/disc}$ $p_b=[(33,000\times 60/1317.4)/3\text{ lb}]/(0.1610\text{ in}^2)=3112\text{ psi}$[^2] $$\boxed{\text{Triplex No. 60},\quad K=96\text{ links},\quad h=0.714\text{ in},\quad \text{Type III},\quad p_b=3112\text{ psi}}$$

## 4. Traps

1. **Groove contact:** Wire ropes rest on the rounded groove bottom ($r_g\approx 0.525d$ to $0.55d$); pinching them on V-walls crushes outer wires.
2. **Wire diameter vs. strength:** Finer cold-drawn wires have higher ultimate strength, not lower.
3. **Khurmi vs. Faires bending FS:** Khurmi puts $W_b$ in the denominator ($E_r=84\text{ GPa}$); Faires subtracts $F_b$ in the numerator ($N=(F_u-F_b)/F_t$, $E=30\times 10^6\text{ psi}$ for bending, $E_r=12\times 10^6\text{ psi}$ for stretch).
4. **Short tons vs. kips:** Faires breaking loads ($32D_r^2$, $42D_r^2$) are in short tons (2000 lb); multiply by 2 for kips.
5. **Fleet angle:** Use half the drum length ($L_d/2$) from drum center to flange, not full $L_d$.
6. **Counterweight sign and wrap angle:** Upward car acceleration lowers counterweight tension to $F_2=W_{\text{cw}}(1-a/g)$. Convert $\theta$ ($540^\circ=3\pi\text{ rad}$) to radians before $e^{f\theta}$.
7. **Exact chord diameter and link parity:** Use $D=p/\sin(180^\circ/T)$, not $Tp/\pi$. Round $K$ up to an even integer and pick an odd pinion tooth count.
8. **Both chain curves:** Always compute both $H_1$ and $H_2$; roller-bushing impact ($H_2\propto n_1^{-1.5}$) governs at high rpm.

[^1]: Faires prints $249,466\text{ lb}$ (Ch. 17, Prob. 871, p. 808), a misprint for $2820e^{0.495(3\pi)}=299,466\text{ lb}$.

[^2]: Faires rounds $D_1=5.032\text{ in}$ to $5.0\text{ in}$ (Ch. 17, Prob. 861, pp. 790-791), giving $v_m=1309\text{ fpm}$ and $p_b=3131\text{ psi}$; both still require Type III lubrication.
