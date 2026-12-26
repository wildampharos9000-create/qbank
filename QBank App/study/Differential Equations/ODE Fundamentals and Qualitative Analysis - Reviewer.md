---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-ode-fundamentals-and-qualitative
board-subject: MESL
tags:
  - differential-equations
  - ode-fundamentals
  - direction-fields
  - existence-and-uniqueness
  - autonomous-odes
  - phase-lines
  - reviewer
---

# ODE Fundamentals and Qualitative Analysis - Reviewer

> [!abstract] What this lesson asks for
> - Classify ODE vs. PDE, order, degree (clearing radicals, undefined degree), linearity, and homogeneity.
> - Distinguish explicit, implicit, general, particular, and singular solutions; verify solutions by substitution.
> - Eliminate essential arbitrary constants to form the lowest-order ODE of algebraic, transcendental, or geometric families.
> - Contrast IVPs and BVPs; find linear existence-uniqueness intervals and test Picard-Lindelöf conditions.
> - Read direction fields, isoclines, nullclines, and slope-field concavity.
> - Build autonomous phase lines, classify equilibria, find long-term limits, and locate bifurcations.

Full treatment, derivations, and worked steps: [[ODE Fundamentals and Qualitative Analysis]].

## 1. Terms

- **Differential equation:** Equation linking derivatives or differentials of an unknown dependent variable to independent variables.
- **ODE vs. PDE:** ODE differentiates with respect to one independent variable ($t$ or $x$); PDE uses partial derivatives for two or more.
- **Order:** Order of the highest derivative present.
- **Degree:** Positive integer exponent of the highest derivative once written as a polynomial in all derivatives (cleared of derivative radicals and fractional or negative powers). Undefined if any derivative sits inside $\sin$, $\cos$, $e^{(\cdot)}$, or $\ln$.
- **Linear vs. nonlinear:** Linear if $y$ and all $y^{(k)}$ appear to power $1$ with coefficients depending only on the independent variable and no products like $yy'$ or nonlinear terms like $\sin y$. Linear homogeneous means forcing $g(x)\equiv0$.
- **Explicit vs. implicit:** Explicit isolates $y=\phi(t)$; implicit gives $F(t,y)=C$.
- **General, particular, singular solutions:** General has $n$ independent (essential) arbitrary constants for order $n$. Particular fixes constants numerically. Singular (nonlinear only) cannot come from any finite constant choice (often an envelope).
- **Essential vs. redundant constants:** Redundant constants collapse (e.g., $C_1e^{x+C_2}=Ke^x$); essential count sets the lowest ODE order.
- **IVP vs. BVP:** IVP ($n\ge1$) puts all $n$ conditions at one point $t_0$. BVP ($n\ge2$) splits conditions across two or more points $a,b$ and may have $0$, $1$, or $\infty$ solutions.
- **Direction field (slope field):** Grid of segments of slope $m=f(t,y)$ tangent to integral curves.
- **Isocline and nullcline:** Level curve $f(t,y)=c$ of constant slope $c$; the nullcline is $c=0$.
- **Autonomous ODE and equilibrium:** $y'=f(y)$ with no explicit $t$. Roots $y^*$ of $f(y^*)=0$ are constant equilibria.
- **Stability:** **Sink** (asymptotically stable) pulls nearby curves in from both sides; **source** (unstable) pushes away on both sides; **semi-stable node** attracts from one side and repels on the other.
- **Bifurcation:** Change in the number or stability of equilibria of $y'=f(y,\mu)$ at critical $\mu=\mu_c$.

![[ode-01-classification-decision-tree.webp|420]]
*Figure 1.1. Classification flow from ODE/PDE through order, degree, and linearity (Kohler & Johnson Sec. 1.2, 2.1; Capote & Mandawe pp. 221-222).*

![[ode-02-solution-family-ivp.webp|420]]
*Figure 2.1. Family $y=Ce^{-3t}+2t+1$; $y(0)=3$ selects $C=2$ (Kohler & Johnson Fig. 1.2, p. 6).*

## 2. Formulas

### Classification and constant elimination

$$a_n(x)y^{(n)}+a_{n-1}(x)y^{(n-1)}+\dots+a_1(x)y'+a_0(x)y=g(x),\quad a_n(x)\not\equiv0$$

- Notation: $y^{(4)}$ is the fourth derivative; $y^4$ is the fourth power.
- $y=C_1e^{r_1x}+C_2e^{r_2x}\iff y''-(r_1+r_2)y'+r_1r_2y=0$.
- $y=C_1\cos\omega x+C_2\sin\omega x\iff y''+\omega^2y=0$ ($\omega>0$).
- $y=e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)\iff y''-2\alpha y'+(\alpha^2+\beta^2)y=0$.
- Clairaut envelope ($y=xy'+\psi(y')$): eliminate $C$ from $y=Cx+\psi(C)$ and $x+\psi'(C)=0$.
- Geometric families: plane lines ($y=mx+b$): $y''=0$; origin circles ($x^2+y^2=r^2$): $x,dx+y,dy=0$; fixed-$r$ circles centered on $x$-axis: $y^2(y')^2+y^2=r^2$; all plane circles: $(1+(y')^2)y'''-3y'(y'')^2=0$.

### Existence and uniqueness

- **Linear Theorem 2.1:** In standard form $y'+p(t)y=g(t)$, $y(t_0)=y_0$, continuity of $p,g$ on $(a,b)\ni t_0$ guarantees a unique solution on all of $(a,b)$.
- **Picard-Lindelöf Theorem 2.2:** For $y'=f(t,y)$, $y(t_0)=y_0$ on open rectangle $R\ni(t_0,y_0)$: continuous $f$ gives existence; continuous $f$ and $\partial f/\partial y$ give a unique local solution on $(c,d)\subseteq(a,b)$ (no crossing).

![[ode-03-picard-rectangle-and-blowup.webp|420]]
*Figure 3.1. (a) Picard-Lindelöf rectangle $R$ and interval $(c,d)$; (b) blow-up vs. non-unique branching (Kohler & Johnson Fig. 2.8, p. 49).*

### Slope fields, phase lines, and bifurcations

- Isocline: $f(t,y)=c$ (nullcline $c=0$). Concavity: $y''=f_t+f_yf(t,y)$.
- Autonomous shift (Theorem 2.3): $y_2(t)=y_1(t-t_0)$ solves $y(t_0)=y_0$ from $y_1(0)=y_0$. Concavity: $y''=f'(y)f(y)$.
- Stability at $f(y^*)=0$: $f'(y^*)<0$ sink; $f'(y^*)>0$ source; $f'(y^*)=0$ inconclusive (test signs directly).
- Bifurcation condition: $f(y_c,\mu_c)=0$ and $\partial f/\partial y(y_c,\mu_c)=0$.

| Type | Normal form | $\mu<0$ | $\mu>0$ |
| :---- | :---- | :---- | :---- |
| Saddle-node | $y'=\mu-y^2$ | None | $+\sqrt{\mu}$ sink, $-\sqrt{\mu}$ source |
| Transcritical | $y'=\mu y-y^2$ | $0$ sink, $\mu$ source | $0$ source, $\mu$ sink |
| Supercritical pitchfork | $y'=\mu y-y^3$ | $0$ sink | $0$ source, $\pm\sqrt{\mu}$ sinks |
| Subcritical pitchfork | $y'=\mu y+y^3$ | $0$ sink, $\pm\sqrt{-\mu}$ sources | $0$ source |

![[ode-04-direction-field-isoclines.webp|420]]
*Figure 4.1. Isoclines $y=t+c$ and slope field for $y'=y-t$ with separatrix $y=t+1$ (Kohler & Johnson Fig. 1.5, p. 10).*

![[ode-05-autonomous-phase-line.webp|420]]
*Figure 5.1. Rate function, phase line, and trajectories for $y'=y(y-2)^2(3-y)$.*

![[ode-06-bifurcation-diagrams.webp|420]]
*Figure 5.2. Saddle-node, transcritical, and supercritical pitchfork bifurcation diagrams.*

## 3. Worked answers

### 1. Classification (WE 1d, 1e)

Given: (d) $(1+(y')^2)^{3/2}=ky''$; (e) $y''+\sin(y')+y=0$. (d) $(1+(y')^2)^3=k^2(y'')^2$ $\boxed{\text{ODE, order }2,\text{ degree }2,\text{ nonlinear}}$ (e) $y'$ inside $\sin(\cdot)$: no polynomial in derivatives. $\boxed{\text{ODE, order }2,\text{ degree undefined, nonlinear}}$

### 2. Verification and IVP (WE 2a)

Given: $y=Ce^{-3t}+2t+1$, $y'+3y=6t+5$, $y(0)=3$. $y'=-3Ce^{-3t}+2$ $y'+3y=(-3Ce^{-3t}+2)+3(Ce^{-3t}+2t+1)=6t+5$ $y(0)=C+1=3\implies C=2$ $\boxed{y(t)=2e^{-3t}+2t+1}$

### 3. Elimination of constants (WE 3a, 3b)

Given: (a) circles centered on $x$-axis through $(0,0)$; (b) $y=C_1e^{2x}+C_2e^{-x}$. (a) $(x-a)^2+y^2=a^2\implies\dfrac{x^2+y^2}{x}=2a$ $\dfrac{x(2x+2yy')-(x^2+y^2)}{x^2}=0$ $\boxed{(x^2-y^2),dx+2xy,dy=0}$ (b) $(r-2)(r+1)=r^2-r-2=0$ $\boxed{y''-y'-2y=0}$

### 4. Linear interval and nonlinear blow-up (WE 4a, 4b)

Given: (a) $y'+\dfrac{1}{t(t+2)}y=\dfrac{1}{t-5}$, $y(3)=1$; (b) $y'=y^2$, $y(0)=2$, $y=\dfrac{2}{1-2t}$. (a) Poles: $t=-2,0,5$; $t_0=3\in(0,5)$. $\boxed{(0,5)}$ (b) $y'=\dfrac{4}{(1-2t)^2}=y^2$, $y(0)=2$; pole $t=1/2>0$. $\boxed{(-\infty,1/2)}$

### 5. Isocline and linear solution (WE 6)

Given: $y'=y-t$, $y=Ce^t+t+1$, point $(-1,1/2)$. $y-t=c\implies y=t+c$ (slope $1$); match $c=1\implies y=t+1$. $1/2=Ce^{-1}-1+1\implies C=e/2\approx1.3591$. $\boxed{y=t+1;\quad y_1(t)=\frac{1}{2}e^{t+1}+t+1\to+\infty}$

### 6. Phase-line analysis (WE 7)

Given: $y'=y(y-2)^2(3-y)$. Equilibria: $y^*=0,2,3$. Signs: $f(-1)=-36<0$, $f(1)=+2>0$, $f(2.5)=+0.3125>0$, $f(4)=-16<0$. $f'(0)=12>0$, $f'(2)=0$ (even mult.), $f'(3)=-3<0$. $\boxed{0\text{ source},;2\text{ semi-stable},;3\text{ sink}}$ $\boxed{\lim_{t\to\infty}y=-\infty\ (y_0=-0.5),;2\ (y_0=1),;3\ (y_0=2.5,4)}$

### 7. Logistic out-migration and bifurcation (WE 8)

Given: $P'=(1-P)P-h$, $P$ in $100{,}000$ individuals, $t$ in years. For $h=2/9$, $P(0)=2$: $9P^2-9P+2=(3P-1)(3P-2)=0\implies P^*=1/3,2/3$. $f'(P)=1-2P$: $f'(1/3)=+1/3>0$ (source), $f'(2/3)=-1/3<0$ (sink). $P'(0)=-20/9<0\implies P\to2/3$. Bifurcation: $f=0$, $1-2P_c=0\implies P_c=1/2$, $h_c=1/4$. $\boxed{\lim_{t\to\infty}P=2/3\ (66{,}667\text{ individuals});\quad h_c=1/4,;P_c=1/2}$

## 4. Traps

- **Largest exponent vs. degree:** In $(y')^4+y''=0$, order is $2$ and degree is $1$ (on $y''$), not $4$.
- **Derivative radicals:** Square $(y'')^{1/2}=1+y'$ to get $y''=(1+y')^2$ (degree $1$). Capote & Mandawe (p. 222) omits the polynomial prerequisite; standard theory calls degree undefined if any derivative is inside $\sin,\cos,e^{(\cdot)}$, or $\ln$.
- **Degree $1$ vs. linearity:** $y'+y^2=0$ has degree $1$ yet is nonlinear. Test clearing denominators (e.g., $y'/y+t^3=\sin t$) before rejecting linearity.
- **Redundant constants and fixed parameters:** Merge $C_1e^{x+C_2}=Ke^x$ before counting order. Keep fixed parameters (e.g., radius $r=5$) in the ODE.
- **Singular vs. general solution:** Capote & Mandawe (p. 221) says the general solution "includes" singular solutions while also calling them non-deducible from it. Standard theory places singular solutions (e.g., $y=x^2/4$ for $y=xy'-(y')^2$) outside the general family.
- **Normalizing before interval check:** Divide by $a_1(t)$ first to expose all poles of $p(t)$ and $g(t)$, then pick the open interval containing $t_0$.
- **Nonlinear blow-up:** Smooth $f$ and $f_y$ everywhere (e.g., $y'=y^2$) guarantee only local existence; blow-up occurs at $t=t_0+1/y_0$.
- **Isocline vs. solution:** $f(t,y)=c$ is a solution only if its geometric slope equals $c$ everywhere along it.
- **Two meanings of homogeneous:** Linear homogeneous means $g(x)=0$; degree-homogeneous means $M(tx,ty)=t^kM(x,y)$ and $N(tx,ty)=t^kN(x,y)$.
- **Zero derivative test:** $f'(y^*)=0$ does not always mean semi-stable; $y'=-y^3$ has $f'(0)=0$ yet $y^*=0$ is a sink.
