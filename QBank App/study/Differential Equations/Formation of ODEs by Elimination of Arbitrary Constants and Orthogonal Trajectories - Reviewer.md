---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-formation-of-odes-by-elimination-of
board-subject: MESL
tags:
  - differential-equations
  - elimination-of-arbitrary-constants
  - orthogonal-trajectories
  - isogonal-trajectories
  - reviewer
---

# Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories - Reviewer

> [!abstract] What this lesson asks for
> - Count essential vs. redundant arbitrary constants (algebraic reduction, phase shift, or Wronskian) to find the lowest ODE order.
> - Eliminate constants by isolation, the eliminant determinant, or characteristic operators.
> - Convert geometric descriptions of lines, circles, parabolas, and conics into canonical equations and ODEs.
> - Find Cartesian orthogonal trajectories ($y' \to -1/y'$ or differential-form swap) and check self-orthogonality.
> - Find polar orthogonal ($dr/d\theta \to -r^2,d\theta/dr$) and isogonal (constant-angle $\alpha$) trajectories.

Full treatment, derivations, and worked steps: [[Formation of ODEs by Elimination of Arbitrary Constants and Orthogonal Trajectories]].

## 1. Terms

- **Essential arbitrary constants:** Constants that cannot be combined into fewer parameters. Their count $n$ equals the lowest ODE order and takes $n+1$ equations (original plus $n$ derivatives) to eliminate.
- **Redundant constants:** Constants appearing in one combined block, e.g., $C_1 e^{x+C_2}=Ke^x$ or $\ln(C_1 x)+C_2=\ln x+K$ (each has 1 essential constant).
- **Wronskian test:** In $y=\sum_{i=1}^n C_i f_i(x)$, all $n$ constants are essential when $W(f_1,\dots,f_n)\not\equiv 0$.
- **Eliminant determinant:** The $(n+1)\times(n+1)$ determinant of $y,y',\dots,y^{(n)}$ and $f_1,\dots,f_n$ with their derivatives; setting it to zero yields the linear ODE.
- **Orthogonal trajectories:** A curve family $G(x,y,K)=0$ crossing every curve of $F(x,y,C)=0$ at $90^\circ$ ($m_1 m_2=-1$), such as isotherms with adiabats, velocity equipotentials with streamlines, or electric field lines with equipotentials.
- **Self-orthogonal family:** A family whose ODE stays unchanged under $y'\to -1/y'$, e.g., confocal parabolas $y^2=4C(x+C)$.
- **Isogonal trajectories:** Curves cutting every member of a family at a constant angle $\alpha$ (orthogonal when $\alpha=90^\circ$).
- **Radius-tangent angle ($\psi$):** Angle counterclockwise from the outward radius vector $OP$ to the tangent line at $P(r,\theta)$.

![[de-form-01-constant-elimination.webp|420]]
*ODE order matches essential constants: $y=mx^2$ (order 1) vs. $y=C_1 x+C_2 e^x$ (order 2). Pack Sec. 1.1.*

## 2. Formulas

### Constant elimination and geometric counts

- Eliminant: $\det!\bigl[y^{(k)},,f_1^{(k)},,\dots,,f_n^{(k)}\bigr]_{k=0}^n=0$.
- Characteristic shortcuts:
  - $C_1 e^{r_1 x}+C_2 e^{r_2 x} \implies y''-(r_1+r_2)y'+r_1 r_2 y=0$
  - $(C_1+C_2 x)e^{rx} \implies y''-2ry'+r^2 y=0$
  - $C_1\cos\omega x+C_2\sin\omega x \implies y''+\omega^2 y=0$
  - $e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x) \implies y''-2\alpha y'+(\alpha^2+\beta^2)y=0$

| Family | Canonical form | Order |
| :---- | :---- | :---: |
| Lines through origin | $y=mx$ | 1 |
| Lines, slope = $y$-intercept | $y=m(x+1)$ | 1 |
| All plane lines | $y=mx+b$ | 2 ($y''=0$) |
| Circles, fixed $r_0$, center on $x$-axis | $(x-h)^2+y^2=r_0^2$ | 1 |
| Circles, center on $y$-axis (free $r$) | $x^2+(y-k)^2=r^2$ | 2 |
| All plane circles | $(x-h)^2+(y-k)^2=r^2$ | 3 |
| Parabolas, vertex $(0,0)$, focus on $x$-axis | $y^2=4px$ | 1 |
| Parabolas, directrix parallel to $x$-axis | $(x-h)^2=4p(y-k)$ | 3 ($y'''=0$) |
| Unrestricted plane parabolas | $(ax+by)^2+cx+dy+e=0$ | 4 |

![[de-form-02-geometric-families.webp|420]]
*Constrained families: $y=m(x+1)$ (1 parameter) vs. $x^2+(y-k)^2=r^2$ (2 parameters). Pack Sec. 2.1.*

### Cartesian orthogonal trajectories (eliminate $C$ first)

$$m_1 m_2=-1 \implies y'_{\text{orth}}=-\frac{1}{f(x,y)}, \qquad M,dx+N,dy=0 \longrightarrow N,dx-M,dy=0$$

- Power curves ($n\neq 0$): $y=Cx^n \longleftrightarrow x^2+ny^2=K$.
- Central conics (nonzero $a,b$): $ax^2+by^2=C \longleftrightarrow y^a=Kx^b$.

![[de-form-03-cartesian-orthogonal.webp|420]]
*Hyperbolas $x^2-y^2=C$ vs. $xy=K$, and self-orthogonal confocal parabolas $y^2=4C(x+C)$. Pack Sec. 3.3.*

### Polar orthogonal and isogonal trajectories

$$\tan\psi=r\frac{d\theta}{dr}, \qquad \left(\frac{dr}{d\theta}\right)_{\text{orth}}=-r^2\left(\frac{d\theta}{dr}\right)_1$$

- Separable polar shortcut for $r=Cg(\theta)$: $\dfrac{dr}{r}=-\dfrac{g(\theta)}{g'(\theta)},d\theta$.
- Cartesian isogonal ($k=\tan\alpha$, counterclockwise): $y'=\dfrac{f(x,y)+k}{1-k,f(x,y)}$ (use $-k$ for clockwise).
- Polar isogonal: $r\dfrac{d\theta}{dr}=\dfrac{\tan\psi_1+\tan\alpha}{1-\tan\psi_1\tan\alpha}$; radial rays ($\psi_1=0$) give $r=Ke^{\theta\cot\alpha}$.

![[de-form-04-polar-orthogonal.webp|420]]
*Polar differential triangle ($\tan\psi=r,d\theta/dr$) and orthogonal cardioids. Pack Sec. 4.1.*

![[de-form-05-isogonal-trajectories.webp|420]]
*Radial rays $y=Cx$ cut at $\alpha=45^\circ$ by logarithmic spirals $r=Ke^\theta$. Pack Sec. 5.2.*

## 3. Worked answers

Plane coordinates are dimensionless ($x,y,r$ in length units; $\theta,\alpha$ in radians or degrees) unless stated otherwise.

### 1. Eliminating constants

- **(a) $y=mx^2$:** isolate $m=y/x^2$; differentiate $(x^2 y'-2xy)/x^4=0 \implies$ $\boxed{2y-xy'=0}$.
- **(b) $y=C_1 x+C_2 e^x$:** $W=(x-1)e^x\not\equiv 0$ (order 2); $y'=C_1+C_2 e^x$, $y''=C_2 e^x \implies C_1=y'-y''$; substitute into $y=(y'-y'')x+y'' \implies$ $\boxed{(x-1)y''-xy'+y=0}$.
- **(c) $y=C_1\cos 3x+C_2\sin 3x$:** $y''=-9y \implies$ $\boxed{y''+9y=0}$.

### 2. Geometric families

- **(a) Lines, slope = $y$-intercept:** $y=m(x+1)$; substitute $m=y' \implies y=y'(x+1) \implies$ $\boxed{y,dx-(x+1),dy=0}$.
- **(b) Parabolas, vertex $(0,0)$, focus on $x$-axis:** $y^2/x=4p$; differentiate $(2xyy'-y^2)/x^2=0 \implies$ $\boxed{2x,dy-y,dx=0}$.
- **(c) Circles, center on $y$-axis:** $x^2+(y-k)^2=r^2$; first diff $x+(y-k)y'=0 \implies y-k=-x/y'$; second diff $y'=-(y'-xy'')/(y')^2 \implies$ $\boxed{xy''-(y')^3-y'=0}$.

### 3. Cartesian orthogonal trajectories

- **(a) $y=Cx^3$:** $y'=3y/x \iff 3y,dx-x,dy=0$; swap to $x,dx+3y,dy=0$; integrate $\implies$ $\boxed{x^2+3y^2=K}$.
- **(b) $ax^2+by^2=C$:** $ax,dx+by,dy=0$; swap to $by,dx-ax,dy=0$; integrate $\frac{1}{b}\ln|y|=\frac{1}{a}\ln|x|+C_1 \implies$ $\boxed{y^a=Kx^b}$ (for $x^2-y^2=C$: $\boxed{xy=K}$).
- **(c) $y^2=2x+C$:** $2yy'=2 \implies y'=1/y$; orth $y'=-y \implies dy/y=-dx$; integrate $\implies$ $\boxed{y=Ke^{-x}}$.

### 4. Polar orthogonal trajectories

- **(a) $r=2C\cos\theta$:** $dr/d\theta=-2C\sin\theta=-r\tan\theta$; replace $-r^2,d\theta/dr=-r\tan\theta \implies dr/r=\cot\theta,d\theta$; integrate $\implies$ $\boxed{r=2K\sin\theta}$.
- **(b) $r=C(1-\cos\theta)$:** $dr/d\theta=C\sin\theta=r\cot(\theta/2)$; replace $-r^2,d\theta/dr=r\cot(\theta/2) \implies dr/r=-\tan(\theta/2),d\theta$; integrate $\ln|r|=2\ln|\cos(\theta/2)|+C_1$, use $2\cos^2(\theta/2)=1+\cos\theta \implies$ $\boxed{r=K(1+\cos\theta)}$.

### 5. Isogonal trajectories

- **(a) $y=Cx$, counterclockwise $\alpha=45^\circ$:** $f=y/x$, $k=1 \implies dy/dx=(x+y)/(x-y)$; set $y=vx \implies \frac{1-v}{1+v^2},dv=\frac{dx}{x}$; integrate $\arctan v-\frac{1}{2}\ln(1+v^2)=\ln|x|+C_1$; polar form $\implies$ $\boxed{r=Ke^\theta}$.
- **(b) $y=C$, counterclockwise $\alpha=60^\circ$:** $f=0$, $k=\sqrt{3} \implies dy/dx=\sqrt{3} \implies$ $\boxed{y=\sqrt{3},x+K}$.

## 4. Traps

1. **Differentiating before combining redundant constants:** $y=C_1 e^{x+C_2}$ collapses to $Ke^x$ (order 1, not 2).
2. **Replacing $y'$ before eliminating $C$:** Leaving $C$ in the slope gives orthogonals to one curve, not the family.
3. **Dropping $r^2$ in polar orthogonals:** Use $-r^2,d\theta/dr$, never $-d\theta/dr$.
4. **Confusing parabola orders:** Vertex at $(0,0)$ with focus on $x$-axis is order 1; directrix parallel to an axis is order 3; unrestricted is order 4.
5. **Counting a fixed radius as free:** Circles of fixed radius $r_0$ on the $x$-axis give order 1: $y^2(1+(y')^2)=r_0^2$.
6. **Dropping a free circle parameter:** Center on $y$-axis with free radius has both $k$ and $r$ (order 2).
7. **Sign slip in the differential swap:** $M,dx+N,dy=0$ becomes $N,dx-M,dy=0$, never $N,dx+M,dy=0$.
8. **Miscounting trig phase shifts:** $y=C_1\sin(x+C_2)=A\sin x+B\cos x$ has 2 essential constants.
9. **Assuming orthogonal curves change shape:** Confocal parabolas $y^2=4C(x+C)$ and cardioids $r=C(1-\cos\theta)$ stay in the same shape class.
10. **Swapping $a$ and $b$ in $ax^2+by^2=C$:** Orthogonal family is $y^a=Kx^b$, not $y^b=Kx^a$.
11. **Wrong sign on $\tan\alpha$:** Counterclockwise uses $(f+\tan\alpha)/(1-f\tan\alpha)$; clockwise uses $(f-\tan\alpha)/(1+f\tan\alpha)$.
12. **Forgetting $n+1$ equations:** Eliminating $n$ essential constants requires $n+1$ equations, not $n$.
