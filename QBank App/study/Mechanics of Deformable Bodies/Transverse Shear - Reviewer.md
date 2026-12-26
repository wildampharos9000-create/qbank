---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Beams & bending"
drill: def-transverse-shear
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - transverse-shear
  - shear-flow
  - shear-center
---

# Transverse Shear - Reviewer

> [!abstract] What this lesson asks for
> - State shear stress distributions and maximum-to-average ratios for rectangular, circular, hollow, and I-sections.
> - Compute transverse shear stress at the neutral axis, at any depth, and across a web-flange junction using $\tau=VQ/(It)$.
> - Find shear flow $q=VQ/I$, nail or bolt spacing, glue stress, and fillet weld leg size in built-up beams.
> - Locate the shear center of symmetric sections, channels, angles, and tees to prevent twisting.
> - Determine allowable load when shear governs over bending in short or timber beams.

Full treatment, derivations, and worked steps: [[Transverse Shear]].

## 1. Terms

- **Transverse and longitudinal shear ($\tau$):** Shear stress acting on a vertical cross-section and on the perpendicular horizontal plane at the same point. Complementary shear makes both equal ($\tau_{xy}=\tau_{yx}$), which is why loose stacked planks slide when bent and timber beams split horizontally along the grain.
- **First moment of area ($Q$):** Product $Q=A'\bar{y}'$ of the area $A'$ beyond the horizontal cut and the distance $\bar{y}'$ from the whole section's neutral axis to the centroid of $A'$. Either side of the cut gives the same value.
- **Pure shear at the neutral axis:** At the neutral axis, $\sigma=0$ and $\tau$ is normally maximum, giving principal stresses $\pm\tau$ at $45^\circ$. At the top and bottom free faces, $Q=0$ and $\tau=0$.
- **Web and flange roles:** In an I-section or T-section, the web carries 90% to 98% of the vertical shear force while the flanges carry most of the bending moment. Across the web-flange junction, $\tau$ drops by the factor $b/B$ from web to flange.
- **Shear flow ($q$):** Longitudinal shear force per unit beam length across a joint or thin wall, $q=\tau t=VQ/I$ (N/mm, kN/m, or lb/in.).
- **Built-up member:** A beam joined from separate boards or plates by nails, bolts, rivets, glue, or welds. Fasteners resist $q$ of the attached part so the section acts as one unit without slip.
- **Thin-walled open section:** A section (channel, angle, tee, Z) with wall thickness small relative to its overall dimensions and no closed loop. Shear flow runs parallel to the wall, starting from zero at each free edge.
- **Shear center ($S$):** The point through which a transverse load must act so the beam bends without twisting. A load offset by distance $d$ from $S$ adds a torque $T=Vd$.

>
> [!tip] Quick fact
> 

> - $\tau_{\max}/\tau_{\text{avg}}$: rectangle $3/2$, solid circle $4/3$, thin tube $2$, I-beam web about $1.04$ to $1.1$ (over web area).
> - Inverted ratios ($\tau_{\text{avg}}/\tau_{\max}$): rectangle $2/3$, solid circle $3/4$.
> - Shear center: at the centroid for doubly symmetric sections; on any symmetry axis; at the leg junction for thin angles and tees; outside the web away from the flanges for a channel.

## 2. Formulas

SI units: $V$ (N), $Q$ ($\text{mm}^3$), $I$ ($\text{mm}^4$), $t,b,h,B,H,e,s$ (mm) give $\tau$ (MPa) and $q$ (N/mm). US units: lb and in. give $\tau$ (psi) and $q$ (lb/in.).

### General shear formula

![[3.5-01-shear-element-derivation.png|420]]
*Slice of length $dx$ cut at height $y$ showing normal force difference balanced by horizontal shear. Hibbeler, Ch. 7.*

$$\tau=\frac{VQ}{It},\qquad Q=A'\bar{y}',\qquad q=\tau t=\frac{VQ}{I}$$

$I$ is the moment of inertia of the **entire** section about its neutral axis; $t$ is the width **at the cut**.

### Standard sections

![[3.5-09-max-avg-ratios.png|420]]
*Maximum-to-average shear stress ratios by section: solid circle 1.33, rectangle 1.50, thin tube 2.00, I-beam web about 1.1.*

| Section | $\tau_{\max}$ (at NA) | $\tau_{\max}/\tau_{\text{avg}}$ | Stress at height $y$ |
| :---- | :---- | :---- | :---- |
| Rectangle ($b\times h$) | $\dfrac{3V}{2bh}$ | $3/2$ | $\dfrac{V}{2I}\left(\dfrac{h^2}{4}-y^2\right)$ |
| Solid circle ($d$) | $\dfrac{16V}{3\pi d^2}=\dfrac{4V}{3A}$ | $4/3$ | $\dfrac{16V}{3\pi d^4}(d^2-4y^2)$ |
| Thin-walled tube | $\dfrac{2V}{A}$ | $2$ | Peaks at neutral axis |
| Thick tube ($r_o,r_i$) | $\dfrac{4V}{3A}\cdot\dfrac{r_o^2+r_o r_i+r_i^2}{r_o^2+r_i^2}$ | $4/3$ to $2$ | Limits: $4/3$ ($r_i=0$), $2$ ($r_i\to r_o$) |

Rectangle checkpoints: $\tau=\tau_{\text{avg}}$ at $y=\pm h/(2\sqrt{3})=\pm 0.289h$; at $y=h/4$, $\tau=\frac{3}{4}\tau_{\max}$.

### I-sections and T-sections

![[3.5-04-i-section-shear-distribution.png|420]]
*Parabolic web shear stress and abrupt drop into the flange of an I-section.*

Symmetric I-section (overall depth $H$, flange width $B$, web depth $h$ between flanges, web thickness $b$):

$$\tau_{\max}=\frac{V}{Ib}\left[\frac{B}{8}(H^2-h^2)+\frac{bh^2}{8}\right]$$

$$\tau_{\text{flange, joint}}=\frac{V}{8I}(H^2-h^2),\qquad \tau_{\text{web, joint}}=\frac{B}{b},\tau_{\text{flange, joint}}$$

Web shortcut for I-beams: $\tau_{\max}\approx V/A_{\text{web}}$ (within 5% to 10%).

### Built-up members and fasteners

![[3.5-06-built-up-fasteners.png|420]]
*Built-up beam fasteners spaced at $s$ resisting longitudinal shear flow $q$ along the flange-web interface.*

$$s\le\frac{nF}{q}=\frac{nFI}{VQ}$$

- $F$: allowable shear per fastener (single shear $\tau_{\text{all}}A_s$; double shear $2\tau_{\text{all}}A_s$).
- $n$: fasteners per row at one station; round $s$ **down**.
- Glue joint of width $b_{\text{glue}}$: $\tau_{\text{glue}}=q/b_{\text{glue}}$.
- Two continuous fillet welds (leg $a$, throat $0.707a$): each weld carries $q/2=0.707,a,\tau_{\text{all}}$.

### Thin-walled channel and shear center

![[3.5-08-channel-shear-flow-and-center.png|420]]
*Linear flange shear flow, parabolic web shear flow, and shear center $S$ outside the web of a channel.*

Uniform-thickness channel (centerline flange width $b$, centerline web depth $h$, wall thickness $t$):

$$q_{\text{corner}}=\frac{Vbth}{2I},\qquad F_f=\frac{Vb^2th}{4I},\qquad e=\frac{b^2h^2t}{4I}=\frac{3b^2}{h+6b}$$

$e$ is measured from the **web centerline** outward away from the flanges and does not depend on $V$.

### Shear vs. bending (rectangular beam)

| Loading | $\sigma_{\max}/\tau_{\max}$ | Crossover $L/h$ |
| :---- | :---- | :---- |
| Simply supported, uniform load $w$ | $L/h$ | $\sigma_{\text{all}}/\tau_{\text{all}}$ |
| Simply supported, midspan point load $P$ | $2L/h$ | $\sigma_{\text{all}}/(2\tau_{\text{all}})$ |
| Cantilever, end point load $P$ | $4L/h$ | $\sigma_{\text{all}}/(4\tau_{\text{all}})$ |

## 3. Worked answers

### 1. Solid circular bar and thin tube

Given: (a) solid bar $d=80,\text{mm}$, $V=40,\text{kN}$; (b) thin tube $d_o=100,\text{mm}$, $d_i=90,\text{mm}$, $V=30,\text{kN}$. Find $\tau_{\max}$.

- (a) $\tau_{\max}=\dfrac{16V}{3\pi d^2}=\dfrac{16(40{,}000,\text{N})}{3\pi(80,\text{mm})^2}=\boxed{10.61,\text{MPa}}$
- (b) $I=\dfrac{\pi}{64}(100^4-90^4),\text{mm}^4=1.6881\times 10^6,\text{mm}^4$
- $Q=\dfrac{100^3-90^3}{12},\text{mm}^3=22{,}583,\text{mm}^3$, $t=100-90=10,\text{mm}$
- $\tau_{\max}=\dfrac{(30{,}000,\text{N})(22{,}583,\text{mm}^3)}{(1.6881\times 10^6,\text{mm}^4)(10,\text{mm})}=\boxed{40.13,\text{MPa}}$ (thin-wall $2V/A=40.21,\text{MPa}$)

### 2. I-section shear stress (Khurmi Example 5.27)

Given: $H=500,\text{mm}$, $B=200,\text{mm}$, flange thickness $25,\text{mm}$ ($h=450,\text{mm}$), web $b=15,\text{mm}$, $V=400,\text{kN}$. Find $\tau_{\max}$, $\tau_{\text{flange}}$, and $\tau_{\text{web}}$ at the joint.[^1]

- $I=\dfrac{200(500)^3-185(450)^3}{12},\text{mm}^4=678.49\times 10^6,\text{mm}^4$
- $Q_{\text{joint}}=\dfrac{200}{8}(500^2-450^2),\text{mm}^3=1.1875\times 10^6,\text{mm}^3$
- $Q_{\text{NA}}=1.1875\times 10^6+\dfrac{15(450)^2}{8}=1.5672\times 10^6,\text{mm}^3$
- $\tau_{\max}=\dfrac{(400{,}000,\text{N})(1.5672\times 10^6,\text{mm}^3)}{(678.49\times 10^6,\text{mm}^4)(15,\text{mm})}=\boxed{61.60,\text{MPa}}$
- $\tau_{\text{flange}}=\dfrac{(400{,}000,\text{N})(1.1875\times 10^6,\text{mm}^3)}{(678.49\times 10^6,\text{mm}^4)(200,\text{mm})}=\boxed{3.50,\text{MPa}}$
- $\tau_{\text{web}}=\dfrac{200}{15}(3.500,\text{MPa})=\boxed{46.67,\text{MPa}}$

### 3. T-section shear stress

Given: flange $200\times 30,\text{mm}$ atop web $30\times 170,\text{mm}$ ($H=200,\text{mm}$), $V=50,\text{kN}$. Find $\tau_{\text{NA}}$, $\tau_{\text{web}}$, and $\tau_{\text{flange}}$ at the joint.

- $\bar{y}=\dfrac{(6000,\text{mm}^2)(185,\text{mm})+(5100,\text{mm}^2)(85,\text{mm})}{11{,}100,\text{mm}^2}=139.05,\text{mm}$ from bottom
- $I=\dfrac{200(30)^3}{12}+6000(45.95)^2+\dfrac{30(170)^3}{12}+5100(54.05)^2=40.30\times 10^6,\text{mm}^4$
- $Q_{\text{NA}}=(30,\text{mm})(139.05,\text{mm})\left(\dfrac{139.05,\text{mm}}{2}\right)=290{,}040,\text{mm}^3$
- $\tau_{\text{NA}}=\dfrac{(50{,}000,\text{N})(290{,}040,\text{mm}^3)}{(40.30\times 10^6,\text{mm}^4)(30,\text{mm})}=\boxed{12.00,\text{MPa}}$
- $Q_{\text{joint}}=(6000,\text{mm}^2)(45.95,\text{mm})=275{,}676,\text{mm}^3$
- $\tau_{\text{web}}=\dfrac{(50{,}000,\text{N})(275{,}676,\text{mm}^3)}{(40.30\times 10^6,\text{mm}^4)(30,\text{mm})}=\boxed{11.40,\text{MPa}}$, $\tau_{\text{flange}}=\dfrac{30}{200}(11.40,\text{MPa})=\boxed{1.71,\text{MPa}}$

### 4. Built-up timber I-beam nail spacing and glue stress

Given: web $1.5\times 8,\text{in.}$, flanges $6\times 1.5,\text{in.}$ ($H=11,\text{in.}$), $V=1200,\text{lb}$, $F=150,\text{lb}$ per nail ($n=1$). Find $s$ and $\tau_{\text{glue}}$.

- $I=\dfrac{6(11)^3-4.5(8)^3}{12}=473.5,\text{in.}^4$
- $Q_f=(6,\text{in.})(1.5,\text{in.})(4.75,\text{in.})=42.75,\text{in.}^3$
- $q=\dfrac{VQ_f}{I}=\dfrac{(1200,\text{lb})(42.75,\text{in.}^3)}{473.5,\text{in.}^4}=108.34,\text{lb/in.}$
- $s=\dfrac{150,\text{lb}}{108.34,\text{lb/in.}}=1.38,\text{in.}\implies\boxed{s=1\tfrac{1}{4},\text{in.}}$ (rounded down)
- $\tau_{\text{glue}}=\dfrac{108.34,\text{lb/in.}}{6,\text{in.}}=\boxed{18.06,\text{psi}}$

### 5. Thin-walled channel shear flow and shear center

Given: $b=60,\text{mm}$, $h=120,\text{mm}$ (centerline), $t=4,\text{mm}$, $V=10,\text{kN}$. Find $q_{\text{corner}}$, $q_{\text{NA}}$, and $e$.

- $I=\dfrac{4(120)^3}{12}+2(60)(4)(60)^2=2.304\times 10^6,\text{mm}^4$
- $q_{\text{corner}}=\dfrac{(10{,}000,\text{N})(60,\text{mm})(4,\text{mm})(120,\text{mm})}{2(2.304\times 10^6,\text{mm}^4)}=\boxed{62.5,\text{N/mm}}$
- $Q_{\text{NA}}=60(4)(60)+4\dfrac{60^2}{2}=21{,}600,\text{mm}^3$, $q_{\text{NA}}=\dfrac{(10{,}000,\text{N})(21{,}600,\text{mm}^3)}{2.304\times 10^6,\text{mm}^4}=\boxed{93.75,\text{N/mm}}$
- $e=\dfrac{3(60,\text{mm})^2}{120,\text{mm}+6(60,\text{mm})}=\boxed{22.5,\text{mm}}$ outside web centerline

### 6. Timber beam: shear against bending

Given: $100\times 250,\text{mm}$ simply supported beam, $L=3,\text{m}$, uniform load $w$, $\sigma_{\text{all}}=10,\text{MPa}$, $\tau_{\text{all}}=0.8,\text{MPa}$. Find maximum $w$.

- Bending: $Z=\dfrac{100(250)^2}{6}=1.0417\times 10^6,\text{mm}^3$, $M_{\text{all}}=(10,\text{MPa})(1.0417\times 10^6,\text{mm}^3)=10.417\times 10^6,\text{N}\cdot\text{mm}$
- $w_{\text{bend}}=\dfrac{8(10.417\times 10^6,\text{N}\cdot\text{mm})}{(3000,\text{mm})^2}=9.26,\text{kN/m}$
- Shear: $V_{\text{all}}=\dfrac{2}{3}(0.8,\text{MPa})(25{,}000,\text{mm}^2)=13{,}333,\text{N}$
- $w_{\text{shear}}=\dfrac{2(13{,}333,\text{N})}{3000,\text{mm}}=\boxed{8.89,\text{kN/m}}$ (shear governs since $L/h=12<12.5$)

## 4. Traps

1. **Inverted ratios:** Check whether the question asks for $\tau_{\max}/\tau_{\text{avg}}$ (rectangle $3/2$, circle $4/3$) or $\tau_{\text{avg}}/\tau_{\max}$ (rectangle $2/3$, circle $3/4$).
2. **Circle vs. rectangle factor:** A solid circular shaft uses $4/3$, not $3/2$.
3. **Top and bottom fibres:** Transverse shear stress is zero at the outer faces and maximum at the neutral axis, opposite to bending stress.
4. **Wrong $I$ or $Q$:** $I$ is always for the **entire** section; $Q$ is only for the area **beyond the cut**, with $\bar{y}'$ measured from the whole section's neutral axis.
5. **Width jump at a junction:** Compute $\tau$ twice at a web-flange junction using $B$ and $b$ separately; do not average across the step.
6. **Flange-web joint $Q$:** For fasteners or welds joining a flange to a web, take $Q$ of the **flange alone**, not the entire half-section.
7. **Fastener spacing and shear planes:** Round $s$ **down**. A double-shear bolt carries $2F_{\text{single}}$, and each flange-web interface needs its own row of fasteners for its own $q$.
8. **Maximum $V$ location:** For a simply supported beam under symmetric load, maximum $V$ is at the supports where $M=0$, not at midspan.
9. **Short timber beams:** Timber is weak along the grain; check $\tau_{\max}=1.5V/A$ whenever $L/h<\sigma_{\text{all}}/\tau_{\text{all}}$.
10. **Channel shear center:** Loading through the centroid twists a channel. Distance $e=3b^2/(h+6b)$ is measured from the web centerline, not the back face of the web.
11. **Shear flow units:** $q$ is force per unit length (N/mm or lb/in.); divide by $t$ to obtain stress $\tau$.
12. **I-beam web shortcut:** Dividing $V$ by full area $A$ or $bH$ understates web shear; use the web area $bh$.

[^1]: Khurmi (pp. 174-175) states $I=645\times 10^6,\text{mm}^4$, giving the printed values $\tau_{\max}=64.8,\text{MPa}$, $\tau_{\text{flange}}=3.7,\text{MPa}$, and $\tau_{\text{web}}=49,\text{MPa}$. The section's exact $I=678.49\times 10^6,\text{mm}^4$ gives $61.60$, $3.50$, and $46.67,\text{MPa}$.
