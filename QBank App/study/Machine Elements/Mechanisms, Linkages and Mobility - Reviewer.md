---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
drill: melem-mechanisms-linkages-and-mobility
board-subject: MD
tags:
  - machine-elements
  - reviewer
  - mechanisms
  - mobility
  - grashof
  - quick-return
  - hookes-joint
---

# Mechanisms, Linkages and Mobility - Reviewer

> [!abstract] What this lesson asks for
> - Define link, band, mechanism, machine, structure, lower vs. higher pairs, closure, and instant center.
> - Count planar and spatial mobility (Gruebler, Kutzbach), noting paradoxes and idle freedoms.
> - Solve rolling-contact cylinders (external, internal, and multi-wheel chains).
> - Classify four-bar linkages by Grashof's law and identify slider-crank and double-slider inversions.
> - Compute quick-return ratios, Scotch yoke and Oldham speeds, steering angles, Geneva sizing, indexing, and Hooke's joint variation.

Full treatment, derivations, and all worked steps: [[Mechanisms, Linkages and Mobility]].

## 1. Terms

- **Kinematics vs. kinetics:** Kinematics treats motion without forces; kinetics includes forces; statics is zero motion.
- **Link and band:** A link is a rigid member joined into a kinematic chain (binary 2, ternary 3, quaternary 4 joints). A flexible inextensible tension-only connector (belt, rope, chain) is a **band**. Springs are force elements, not links.
- **Frame, crank, rocker, coupler:** The frame grounds the mechanism. A crank turns fully, a rocker oscillates, and a coupler floats between them.
- **Mechanism, machine, structure:** A mechanism compels relative motion (chain with one link fixed). A machine transforms, transmits, or uses energy, load, or motion. A structure carries loads with no relative motion ($M\le 0$).
- **Constraint:** Completely constrained (one path by geometry), incompletely constrained (depends on force direction), or successfully constrained (held by spring or gravity).
- **Kinematic pairs:** Lower pairs have surface contact (enclosing); higher pairs have point or line contact (cam, gear teeth, wheel on rail). Form closure holds by geometry; force closure holds by spring or weight.
- **Chain and inversion:** Closed chains connect every link to at least two others; open chains do not. Fixing a different link gives an inversion. Minimum closed $M=1$ lower-pair chain: 4 links, 4 turning pairs.
- **Instant center (centro):** Point common to two bodies in plane motion with equal velocity; one rotates about it relative to the other at that instant.
- **Paradox and idle freedom:** Paradoxes move despite $M\le 0$ due to redundant constraints (equal parallel cranks, Hooke's joint). Idle freedoms add to $M$ without changing output (cam roller spin).
- **Grashof and drag-link:** Board wording calls $s+l<p+q$ a Grashof mechanism (one link rotates fully); a drag-link (double-crank) fixes the shortest link so both side cranks rotate fully.
- **Straight-line mechanisms:** Exact: Peaucellier-Lipkin (8 links, revolutes only), Hart's inversor, Scott Russell (1 slider). Approximate: Watt (figure-eight), Chebyshev ($4:5:2:5$), Roberts, Hoeken.
- **Special mechanisms:** Toggle operates near dead center for high force and small travel. Davis steering (sliding pairs) is exact everywhere; Ackermann (four-bar) is exact straight ahead. A Geneva wheel gives intermittent indexing with tangential entry. A ratchet and pawl steps one tooth pitch and locks reverse motion. Hooke's joint connects intersecting shafts at angle $\beta$ with twice-per-revolution speed swing; a CV joint keeps drive points on the angle-bisecting plane for constant speed.

| Pair | Contact | Freedom $f$ | Examples |
| :---- | :---- | :---- | :---- |
| Revolute | surface | 1 | shaft in bearing, crank pin |
| Prismatic | surface | 1 | piston in cylinder |
| Screw | surface | 1 | lead screw and nut |
| Cylindrical | surface | 2 | sleeve turning and sliding |
| Spherical | surface | 3 | ball-and-socket joint |
| Planar | surface | 3 | block on flat table |
| Higher pair | point/line | 2 (planar) | cam, gear teeth |

![[8.1-02-lower-pairs.png|420]]
*Fig. 2. Reuleaux's six lower pairs with freedom $f$. Norton, Ch. 2.*

| Slider-crank fixed link | Inversion | Use |
| :---- | :---- | :---- |
| Frame (link 1) | slider-crank | engine, compressor |
| Crank (link 2) | Whitworth; rotary engine | slotter; rotary engine |
| Connecting rod (link 3) | slotted lever; oscillating cyl. | shaper; small engine |
| Slider (link 4) | pendulum pump | hand pump |

| Double-slider fixed | Inversion | Output |
| :---- | :---- | :---- |
| Both sliders | elliptical trammel | ellipse (midpoint: circle) |
| One turn, one slide | Scotch yoke | simple harmonic motion |
| Both turning pairs | Oldham coupling | parallel offset shafts, equal $\omega$ |

## 2. Formulas

### Mobility and instant centers

$N$ = links (frame included); $J_1$ = 1-DOF joints (R, P); $J_2$ = 2-DOF higher pairs (cam, gear, pin in slot); $J_k$ = spatial $k$-DOF joints.

$$M=3(N-1)-2J_1-J_2 \qquad M=6(N-1)-5J_1-4J_2-3J_3-2J_4-J_5$$

- For $M=1$, lower pairs only: $J=\tfrac{3}{2}N-2$, $N=\tfrac{2}{3}(J+2)$ ($N$ even). General: $N=(M+2J+3)/3$.
- Instant centers: $N(N-1)/2$ (four-bar: 6; six-bar: 15). A $k$-link pin counts as $k-1$ joints.

![[8.1-04-mobility-examples.png|420]]
*Fig. 4. Mobility examples; coupled wheels form the classic paradox. Norton, Ch. 2.*

### Rolling cylinders

Diameters $D_1,D_2$ (same unit), speeds $N_1,N_2$ (rpm), center distance $C$.

$$\frac{N_1}{N_2}=\frac{D_2}{D_1} \qquad C=\frac{D_1+D_2}{2}\ (\text{ext.}) \qquad C=\frac{D_2-D_1}{2}\ (\text{int.})$$

- Chain A-B-C in a row: $C_{AC}=r_A+2r_B+r_C$.

### Grashof's law (four-bar)

Sort lengths $s\le p\le q\le l$: $s+l\le p+q$.

- $s+l<p+q$: frame adjacent to $s$ (crank-rocker); frame = $s$ (double-crank/drag-link); frame opposite $s$ (double-rocker).
- $s+l=p+q$: change-point. $s+l>p+q$: triple-rocker.

![[8.1-06-grashof-inversions.png|420]]
*Fig. 6. Four inversions of one Grashof chain ($s+l=140<p+q=150$). Norton, Ch. 2.*

### Slider-crank and quick return

Crank $r$, pivot distance $d$, ram lever $R$, offset $e$, return crank angle $\alpha$, time ratio $Q>1$, cycle $60/N$ s.

$$Q=\frac{360^\circ-\alpha}{\alpha} \qquad \cos\frac{\alpha}{2}=\frac{r}{d}\ (\text{slotted lever}) \qquad \cos\frac{\alpha}{2}=\frac{d}{r}\ (\text{Whitworth})$$

- In-line stroke $=2r$; slotted-lever stroke $\approx 2Rr/d$. Typical shaper ratio: $3:2$ ($Q=1.5$, $\alpha=144^\circ$, $r/d=0.309$).
- Offset slider-crank: $\delta=\arcsin[e/(l-r)]-\arcsin[e/(l+r)]$, $Q=(180^\circ+\delta)/(180^\circ-\delta)$, $\text{stroke}=\sqrt{(l+r)^2-e^2}-\sqrt{(l-r)^2-e^2}$.

![[8.1-08-quick-return.png|420]]
*Fig. 8. Crank and slotted lever (left) and Whitworth (right). Khurmi TOM; Norton, Ch. 2.*

### Double slider, toggle, steering, and Peaucellier

- Scotch yoke: $v_{\max}=r\omega$, $a_{\max}=r\omega^2$. Oldham (offset $e$): $v_{\max}=\omega e$.
- Peaucellier-Lipkin ($a>b$): $OP\cdot OQ=a^2-b^2$. Toggle: $P=F/(2\tan\alpha)$, $\text{MA}=1/(2\tan\alpha)$.
- Steering (track pivots $b$, wheelbase $\ell$): $\cot\delta_o-\cot\delta_i=b/\ell$; $R=\ell/\tan\delta_i+b/2$.

### Geneva, indexing, and Hooke's joint

Geneva center distance $C$, slots $n\ge 3$, $\lambda=\sin(\pi/n)$; dividing head 40:1 ($N$ divisions); Hooke's shaft angle $\beta$, $\theta_1=0$ when driving yoke lies in shaft plane.

$$a=C\sin\frac{\pi}{n} \qquad b=C\cos\frac{\pi}{n} \qquad \frac{t_{\text{index}}}{t_{\text{cycle}}}=\frac{n-2}{2n} \qquad \left(\frac{\omega_2}{\omega_1}\right)_{\max}=\frac{\lambda}{1-\lambda} \qquad T=\frac{40}{N}$$

$$\frac{\omega_2}{\omega_1}=\frac{\cos\beta}{1-\cos^2\theta_1\sin^2\beta} \qquad \frac{\omega_{2,\max}}{\omega_1}=\frac{1}{\cos\beta} \qquad \frac{\omega_{2,\min}}{\omega_1}=\cos\beta$$

$$\frac{\omega_{2,\max}-\omega_{2,\min}}{\omega_1}=\sin\beta\tan\beta \qquad \tan\Delta\theta_{\max}=\frac{1-\cos\beta}{2\sqrt{\cos\beta}} \qquad T_2=T_1\frac{\omega_1}{\omega_2}$$

Double Hooke's cancels error when $\beta_1=\beta_2$ and intermediate yokes lie in one plane (Z or W).

![[8.1-14-geneva.png|420]]
*Fig. 14. Four-slot Geneva wheel and speed ratio curves. Norton, Ch. 2; Khurmi TOM.*

![[8.1-16-hooke-joint.png|420]]
*Fig. 16. Hooke's joint speed ratio and angular error. Khurmi TOM; Uicker, Ch. 1.*

## 3. Worked answers

**1. Rolling cylinders**

- (a) Same dir., $N_1/N_2=2.75$, $D_1=22\text{ cm}$: $D_2=60.5\text{ cm}$, $C=(60.5-22)/2=\boxed{19.25\text{ cm}}$.
- (b) Opposite dir., $N_1/N_2=3$, $D_1=10\text{ in}$: $D_2=30\text{ in}$, $C=(10+30)/2=\boxed{20\text{ in}}$.
- (c) Row A-B-C-D, speeds $5:3:1:4$, $C_{AC}=70\text{ in}$: $D\propto 12:20:60:15$, $C_{AC}=6+20+30=56\text{ units}$, unit $=1.25\text{ in}$, $D_D=15(1.25)=\boxed{18.75\text{ in}}$.

**2. Mobility**

- Four-bar ($N=4,J_1=4$): $M=3(3)-8=\boxed{1}$.
- Roller cam ($N=4,J_1=3,J_2=1$): $M=9-6-1=\boxed{2}$ (useful 1).
- Gear pair ($N=3,J_1=2,J_2=1$): $M=6-4-1=\boxed{1}$.
- Coupled wheels ($N=5,J_1=6$): $M=12-12=\boxed{0}$ (paradox).
- Peaucellier ($N=8,J_1=10$): $M=21-20=\boxed{1}$.

**3. Grashof** $(L_1,L_2,L_3,L_4\text{ cm})$

- (a) $(55,20,60,50)$: $80<105$, frame adj. to $s$ $\to$ $\boxed{\text{crank-rocker}}$.
- (b) $(40,80,100,70)$: $140<150$, frame = $s$ $\to$ $\boxed{\text{double-crank}}$.
- (c) $(100,70,40,80)$: $140<150$, frame opp. $s$ $\to$ $\boxed{\text{double-rocker}}$.
- (d) $(60,40,70,50)$: $110=110$ $\to$ $\boxed{\text{change-point}}$.

**4. Slotted lever** ($d=150\text{ mm},r=60\text{ mm},R=400\text{ mm},N=30\text{ rpm}$)

- $\alpha=2\arccos(60/150)=\boxed{132.84^\circ}$; $Q=(360-132.84)/132.84=\boxed{1.710}$.
- $T=60/30=2.00\text{ s}$; $t_{\text{cut}}=\boxed{1.262\text{ s}}$, $t_{\text{ret}}=\boxed{0.738\text{ s}}$; stroke $=2(400)(0.40)=\boxed{320\text{ mm}}$.

**5. Scotch yoke and Oldham** ($N=300\text{ rpm}\to\omega=31.416\text{ rad/s}$)

- Scotch yoke ($r=0.050\text{ m}$): $v_{\max}=\boxed{1.571\text{ m/s}}$; $a_{\max}=\boxed{49.35\text{ m/s}^2}$.
- Oldham ($e=0.040\text{ m}$): $v_{\max}=31.416(0.040)=\boxed{1.257\text{ m/s}}$.

**6. Steering** ($\ell=2.8\text{ m},b=1.4\text{ m},\delta_i=25^\circ$)

- $\cot\delta_o=2.1445+0.5=2.6445\to\delta_o=\boxed{20.71^\circ}$; $R=2.8/\tan 25^\circ+0.7=\boxed{6.705\text{ m}}$.

**7. Six-slot Geneva** ($C=100\text{ mm},n=6,N=60\text{ rpm},\omega_1=6.283\text{ rad/s}$)

- $\lambda=0.500$: $a=\boxed{50\text{ mm}}$, $b=\boxed{86.60\text{ mm}}$, $t_{\text{index}}=\boxed{0.333\text{ s}}$, $t_{\text{dwell}}=\boxed{0.667\text{ s}}$, $\omega_{2,\max}=\boxed{6.283\text{ rad/s}}$ ($n=4$: $\boxed{15.17\text{ rad/s}}$).

**8. Indexing (9 flats, 40:1)**

- $T=40/9=4\tfrac{4}{9}=4\tfrac{12}{27}\to\boxed{4\text{ turns, 12 holes on 27-hole circle}}$.

**9. Hooke's joint** ($\beta=15^\circ,N_1=1000\text{ rpm}$)

- $N_{2,\max}=1000/0.96593=\boxed{1035.3\text{ rpm}}$; $N_{2,\min}=1000(0.96593)=\boxed{965.9\text{ rpm}}$; diff $=\boxed{69.4\text{ rpm}}$.
- At $\theta_1=30^\circ$: $N_2=\boxed{1017.0\text{ rpm}}$; $\Delta\theta_{\max}=\boxed{0.993^\circ}$; $5\%$ limit $\beta=\boxed{12.76^\circ}$.

## 4. Traps

- **Frame omitted in Gruebler:** $N$ includes ground; leaving it out drops $M$ by 3.
- **Pins and higher pairs:** A $k$-link pin is $k-1$ joints. Gear meshes, cam contacts, and pins in slots are $J_2$, not $J_1$; roller spin is idle.
- **Coupled-wheel paradox:** Equal parallel cranks give $M=0$ yet move due to redundant constraints.
- **Rolling-wheel chains:** Never use $(D_A+D_C)/2$ for three or more wheels in a row; include every middle diameter. Speed ratio is inverse to diameter ratio.
- **Grashof limits:** Lengths test only; says nothing of transmission angle. Equality is change-point, not safe Grashof. Board "Grashof" = $s+l<p+q$; "drag-link" = double-crank.
- **Inversion numbering:** Texts permute numbers; name the fixed link (crank = Whitworth; rod = slotted lever).
- **Quick-return swap:** Slotted lever uses $\cos(\alpha/2)=r/d$; Whitworth uses $d/r$. Cutting stroke is longer ($Q>1$). $3:2$ is a typical shaper ratio, not a law.
- **Instant center wording:** Another body **does** rotate about it (Francis No. 52 false option says "does not").
- **Hooke's reference:** $\theta_1=0^\circ$ lies in the shaft plane (max speed). Shifting by $90^\circ$ swaps max and min. $\beta$ is the acute intersection angle, not the included angle.
