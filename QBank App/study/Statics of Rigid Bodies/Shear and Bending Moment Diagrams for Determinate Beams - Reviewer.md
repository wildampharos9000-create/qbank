---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Statics: force systems & equilibrium"
drill: stat-shear-and-bending-moment-diagrams
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - reviewer
  - shear-and-moment
  - determinate-beams
---

# Shear and Bending Moment Diagrams for Determinate Beams - Reviewer

> [!abstract] What this lesson asks for
> - Check static determinacy ($r=3+c$) and classify determinate beams.
> - Apply differential, area, jump, and Macaulay relations for SFD and BMD.
> - Handle triangular and trapezoidal loads using concavity and spandrel areas.
> - Find $M_{\max}^+$, $M_{\max}^-$, inflection points, and optimal symmetric overhangs.
> - Solve Gerber beams by hinge separation and offset brackets by equivalent couples.
> - Decode an SFD backward and apply Barré's theorem to moving wheel loads.

Full treatment, derivations, and every worked step: [[Shear and Bending Moment Diagrams for Determinate Beams]].

## 1. Terms

- **Statically determinate beam**: Reactions are solved by planar equilibrium alone ($r=3+c$), with $r$ reaction components and $c$ internal equations of condition. If $r<3+c$, the beam is unstable; if $r>3+c$, it is indeterminate to degree $r-(3+c)$.
- **Simply supported beam**: Pin and roller ($r=3,c=0$); $M=0$ at both ends unless an external couple acts there.
- **Cantilever beam**: Fixed at one end, free at the other ($r=3,c=0$); $V=M=0$ at an unloaded tip.
- **Overhanging beam**: Pin-and-roller beam extending past one or both supports, creating negative moment over supports that cuts the interior peak.
- **Compound (Gerber) beam**: Segments joined by internal hinges ($r=3+c,c\ge 1$). Each hinge enforces $M=0$ and transfers shear between spans.
- **Positive shear and moment**: Positive $V$ pushes the left face up and right face down. Positive $M$ compresses top fibers and stretches bottom fibers (sagging).
- **Point of inflection (contraflexure)**: Section where $M(x)=0$ and curvature reverses between sagging and hogging.
- **Macaulay singularity function**: Bracket $\langle x-a\rangle^n$ equals $0$ for $x<a$ and $(x-a)^n$ for $x\ge a$ ($n\ge 0$), giving one continuous $V(x)$ and $M(x)$ across the beam.
- **Offset-bracket load**: Force $F$ at eccentricity $h$ from the centerline, replaced at the attachment by $F$ plus couple $M_0=Fh$.
- **Barré's theorem**: Maximum moment under moving wheel $P_i$ occurs when midspan bisects the gap between $P_i$ and resultant $R$ of all wheels on the span.

![[sfd-01-beam-types-determinacy-signs.webp|420]]
*Four determinate beam classes ($r=3+c$) and differential element sign convention.*

> [!tip] Quick fact Upward-positive ($dV/dx=+w$) enters a downward load as $-w_0$; downward-positive ($dV/dx=-w$) enters $+w_0$. Both give $dV/dx=-w_0$ and identical SFD and BMD. Convention here: downward $w_0>0$.

## 2. Formulas

$$\frac{dV}{dx}=-w_0(x),\qquad \frac{dM}{dx}=V(x),\qquad \frac{d^2M}{dx^2}=-w_0(x)$$

$$\Delta V=-\int_{x_1}^{x_2} w_0(x),dx,\qquad \Delta M=\int_{x_1}^{x_2} V(x),dx$$

- $w_0(x)$: downward load ($\text{N/m}$ or $\text{kN/m}$); downward load makes the BMD concave down everywhere.
- Point-force jump: $\Delta V=+F$ (up) or $-P$ (down); BMD slope changes by $\Delta V$.
- Couple jump: $\Delta V=0$; $\Delta M=+M_0$ (CW, up) or $-M_0$ (CCW, down).
- Macaulay rule: $\int\langle x-a\rangle^n,dx=\langle x-a\rangle^{n+1}/(n+1)$ for $n\ge 0$; $\langle x-a\rangle^{n+1}$ for $n<0$.
- Spandrel area ($y=kx^n$, vertex $dy/dx=0$ at one boundary): $A_{\text{spandrel}}=bh/(n+1)$, $A_{\text{complement}}=nbh/(n+1)$.

![[sfd-03-concavity-and-spandrel-areas.webp|420]]
*BMD slope-concavity combinations and parabolic spandrel ($bh/3$) and complement ($2bh/3$) areas.*

### Standard beam maxima (span $L$)

| Beam and loading | $V_{\max}$ | $M_{\max}$ | Location |
| :---- | :---- | :---- | :---- |
| Simple, center $P$ | $P/2$ | $PL/4$ | $L/2$ |
| Simple, eccentric $P$ ($a+b=L$) | $\max(Pa,Pb)/L$ | $Pab/L$ | $x=a$ |
| Simple, full UDL $w$ | $wL/2$ | $wL^2/8$ | $L/2$ |
| Simple, triangular ($0\to w_0$) | $w_0L/3$ | $0.06415,w_0L^2$ | $0.5774L$ |
| Cantilever, tip $P$ | $P$ | $-PL$ | Wall |
| Cantilever, full UDL $w$ | $wL$ | $-wL^2/2$ | Wall |
| Cantilever, triangular ($w_0\to 0$) | $w_0L/2$ | $-w_0L^2/6$ | Wall |
| Optimal double overhang ($a=0.2071L$) | $0.2929,wL$ | $\pm 0.02145,wL^2$ | Supports, mid |

> [!tip] Quick fact Equal overhangs at $a/L=(\sqrt{2}-1)/2\approx 0.2071$ cut $|M_{\max}|$ by $82.84\%$ relative to $wL^2/8$. On a uniformly loaded single-overhang span with $M(0)=0$, $x_{\text{inf}}=2x_0=2R_A/w$ when $2x_0<L_{AB}$.

### Moving wheel loads (simple span $L$)

- Barré's theorem: $x_{P_i}=(L+e)/2$, where $e$ is the distance from $R$ to $P_i$ ($R$ left of $P_i$).
- Two equal loads $P$, spacing $d<0.5858L$: $M_{\text{abs,max}}=\dfrac{P}{2L}\left(L-\dfrac{d}{2}\right)^2$; for $d>0.5858L$, use $PL/4$.
- Absolute maximum shear: heaviest wheel just inside a support; $V_{\text{abs,max}}=\max(R_A,R_B)$.

## 3. Worked answers

### 1. Simple span, UDL + point load

Given: $L=5\text{ m}$, $w=300\text{ N/m}$, $P=100\text{ N}$ at $2\text{ m}$. $R_B=[(1500\text{ N})(2.5\text{ m})+(100\text{ N})(2\text{ m})]/5\text{ m}=\boxed{790\text{ N}}$ $R_A=1500+100-790=\boxed{810\text{ N}}$ $V(2^-)=810-300(2)=+210\text{ N}$; $V(2^+)=210-100=+110\text{ N}$ $x_0=2+(110\text{ N})/(300\text{ N/m})=\boxed{2.3667\text{ m}}$ $M(2)=\frac{1}{2}(810+210)(2)=1020.00\text{ N}\cdot\text{m}$ $M_{\max}=1020.00+\frac{1}{2}(110)(0.3667)=\boxed{1040.17\text{ N}\cdot\text{m}}$

### 2. Macaulay functions with couple and partial UDL

Given: $L=8\text{ m}$, $P=20\text{ kN}$ at $2\text{ m}$, $M_0=30\text{ kN}\cdot\text{m}$ CW at $4\text{ m}$, $w=10\text{ kN/m}$ on $[4,8\text{ m}]$. $R_B=[(20)(2)+30+(40)(6)]/8=\boxed{38.75\text{ kN}}$ $R_A=20+40-38.75=\boxed{21.25\text{ kN}}$ $V(x)=21.25\langle x\rangle^0-20\langle x-2\rangle^0-10\langle x-4\rangle^1\text{ kN}$ $M(x)=21.25\langle x\rangle^1-20\langle x-2\rangle^1+30\langle x-4\rangle^0-5\langle x-4\rangle^2\text{ kN}\cdot\text{m}$ $1.25-10(x_0-4)=0\implies x_0=\boxed{4.125\text{ m}}$ $M(4^-)=45.00\text{ kN}\cdot\text{m}$; $M(4^+)=45.00+30=75.00\text{ kN}\cdot\text{m}$ $M_{\max}=M(4.125)=\boxed{75.08\text{ kN}\cdot\text{m}}$; check $M(8)=0\text{ kN}\cdot\text{m}$

![[sfd-02-macaulay-beam-sfd-bmd.webp|420]]
*Worked answer 2: point-load shear drop at $2\text{ m}$, CW couple jump of $+30\text{ kN}\cdot\text{m}$ at $4\text{ m}$, peak at $4.125\text{ m}$.*

### 3. Simple span, trapezoidal load

Given: $L=6\text{ m}$, $w_1=6\text{ kN/m}$ to $w_2=18\text{ kN/m}$. $W_1=36\text{ kN}$ at $3\text{ m}$; $W_2=36\text{ kN}$ at $4\text{ m}$ $R_B=[(36)(3)+(36)(4)]/6=\boxed{42\text{ kN}}$; $R_A=72-42=\boxed{30\text{ kN}}$ $V(x)=30-6x-x^2\text{ kN}$; $M(x)=30x-3x^2-x^3/3\text{ kN}\cdot\text{m}$ $x_0=(-6+\sqrt{156})/2=\boxed{3.2450\text{ m}}$ $M_{\max}=30(3.2450)-3(3.2450)^2-(3.2450)^3/3=\boxed{54.37\text{ kN}\cdot\text{m}}$

### 4. Single-overhang beam

Given: pin $A$ ($0$), roller $B$ ($8\text{ m}$), tip $C$ ($11\text{ m}$), $w=12\text{ kN/m}$, $P=18\text{ kN}$ at $C$. $R_B=[(132)(5.5)+(18)(11)]/8=\boxed{115.5\text{ kN}}$; $R_A=150-115.5=\boxed{34.5\text{ kN}}$ $x_0=34.5/12=2.875\text{ m}$ $M_{\max}^+=\frac{1}{2}(34.5\text{ kN})(2.875\text{ m})=\boxed{+49.59\text{ kN}\cdot\text{m}}$ $M_B=-18(3)-\frac{1}{2}(12)(3)^2=\boxed{-108.0\text{ kN}\cdot\text{m}}$ $x_{\text{inf}}=2(2.875\text{ m})=\boxed{5.75\text{ m}}$

![[sfd-04-overhang-and-optimal-supports.webp|420]]
*Single overhang (left) with inflection at $5.75\text{ m}$ and optimal double overhang (right) at $a=0.2071L$.*

### 5. Compound (Gerber) beam

Given: fixed $A$ ($0$), hinge $B$ ($4\text{ m}$), roller $C$ ($10\text{ m}$), $w=8\text{ kN/m}$, $P=24\text{ kN}$ at $7\text{ m}$. Span $BC$: $B_y=C_y=[8(6)+24]/2=\boxed{36\text{ kN}}$ Span $AB$: $A_y=8(4)+36=\boxed{68\text{ kN}}$ $M_A=32(2)+36(4)=208\text{ kN}\cdot\text{m}$ CCW $\implies M(0^+)=\boxed{-208\text{ kN}\cdot\text{m}}$ $V(4)=68-32=\boxed{+36\text{ kN}}$; $M(4)=-208+\frac{1}{2}(68+36)(4)=0\text{ kN}\cdot\text{m}$ $M(7)=0+\frac{1}{2}(36+12)(3)=\boxed{+72.0\text{ kN}\cdot\text{m}}$

![[sfd-05-compound-gerber-and-bracket.webp|420]]
*Gerber beam (left) with continuous shear through hinge $B$ and $M_B=0$; offset bracket (right) with couple jump.*

### 6. Moving wheel loads (Barré's theorem)

Given: $L=12\text{ m}$, $P_1=40\text{ kN}$ (left), $P_2=60\text{ kN}$ (right), $d=3\text{ m}$. $R=100\text{ kN}$; $e=40(3)/100=1.20\text{ m}$ left of $P_2$ $x_{P2}=6.0+0.60=6.60\text{ m}$; $x_R=5.40\text{ m}$; $x_{P1}=3.60\text{ m}$ $R_B=100(5.40)/12=45.0\text{ kN}$ $M_{P2}=(45.0\text{ kN})(12-6.60\text{ m})=\boxed{243.0\text{ kN}\cdot\text{m}}$ $V_{\text{abs,max}}$ ($P_2$ at $12^-$ m): $R_B=100(10.80)/12=\boxed{90.0\text{ kN}}$

![[sfd-06-inverse-sfd-and-moving-loads.webp|420]]
*Inverse SFD reconstruction (left) and Barré placement bisecting the gap between $R$ and $P_2$ (right).*

## 4. Traps

1. **Couple-jump sign:** Moving left to right, CW external couples jump the BMD up ($+M_0$); CCW couples jump it down ($-M_0$).
2. **Couples in reactions:** Couples vanish from $\sum F_y=0$, but still enter $\sum M=0$ and shift both reactions.
3. **Peak candidates:** Check zero shear, shear jumps through zero, and both sides of every couple jump ($M(a^-)$ and $M(a^+)$).
4. **Concavity:** Downward loads give $d^2M/dx^2<0$, so the BMD is concave down on both sides of its peak.
5. **Spandrel shortcut:** Never apply $\frac{2}{3}bh$ to a trapezoidal load ($w_1\ne 0$); split or integrate directly.
6. **Hinge condition:** An internal hinge sets $M=0$, not $V=0$.
7. **Hinge transfer:** Reverse $B_y$ when moving from the carried span to the carrying span.
8. **Offset bracket:** A horizontal force $F$ at offset $h$ creates axial force $N$ plus couple $Fh$ at the centerline.
9. **Partial UDL:** Close a UDL ending at $b<L$ with $-w_0\langle x-b\rangle^0$.
10. **Moving wheels:** Do not put $P_{\max}$ at midspan; bisect the gap between $R$ and $P_{\max}$, and verify all wheels remain on $[0,L]$.
11. **Closure check:** Confirm $M(L)=0$ at any unloaded pin, roller, or free end.
