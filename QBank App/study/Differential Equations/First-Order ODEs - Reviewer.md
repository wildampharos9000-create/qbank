---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Differential Equations
topic: "Differential equations"
drill: de-first-order-odes
board-subject: MESL
tags:
  - differential-equations
  - first-order-odes
  - reviewer
---

# First-Order ODEs - Reviewer

> [!abstract] What this lesson asks for
> - Switch between derivative form $y'=f(x,y)$ and differential form $M,dx+N,dy=0$, and pick the fastest method.
> - Solve separable ODEs and IVPs, recover lost roots $h(y)=0$, and state intervals of existence.
> - Test degree-$n$ homogeneity, apply $y=vx$ or $x=uy$, and reduce linear-coefficient ODEs.
> - Test exactness ($M_y=N_x$), build $H(x,y)=C$, and find integrating factors $\mu(x)$, $\mu(y)$, and $x^m y^n$.
> - Solve linear ODEs in $y$ or $x$ with $\mu=e^{\int P}$ and spot coefficient singularities.
> - Solve Bernoulli, Riccati (given $y_1$), Clairaut (general and singular), and Lagrange equations.

Full treatment, derivations and every worked step: [[First-Order ODEs]].

## 1. Terms

- **Normal form:** $y'=f(x,y)$, native to separable, linear, Bernoulli, and Riccati methods.
- **Differential form:** $M(x,y),dx+N(x,y),dy=0$ (so $y'=-M/N$), native to exact, homogeneous, and integrating-factor methods.
- **Separable ODE:** right-hand side factors into $g(x)h(y)$, allowing $x$- and $y$-terms on opposite sides.
- **Lost equilibrium solution:** a root $y^*$ of $h(y)=0$ (or $y\equiv 0$ in Bernoulli, $n>0$) dropped when dividing.
- **Homogeneous of degree $n$:** $F(tx,ty)=t^n F(x,y)$. The ODE $M,dx+N,dy=0$ is homogeneous when $M$ and $N$ share degree $n$.
- **Exact ODE:** $M,dx+N,dy=0$ equals the total differential $dH=H_x,dx+H_y,dy$ of a potential function $H(x,y)$.
- **Integrating factor ($\mu$):** nonzero multiplier making a non-exact ODE exact or turning a normalized linear ODE into $(\mu y)'$.
- **First-order linear ODE:** $y'+P(x)y=Q(x)$ (or $dx/dy+P(y)x=Q(y)$), with general solution $y=y_p+y_h$ where $y_h=C/\mu$.
- **Bernoulli equation:** $y'+P(x)y=Q(x)y^n$ ($n\neq 0,1$), linearized by $v=y^{1-n}$.
- **Riccati equation:** $y'=P(x)+Q(x)y+R(x)y^2$ ($R\not\equiv 0$), linearized by $y=y_1+1/v$ when $y_1(x)$ is known.
- **Clairaut equation:** $y=xp+f(p)$, $p=y'$; general solution is a line family $y=Cx+f(C)$ with a singular envelope.
- **Lagrange equation:** $y=x,g(p)+f(p)$ ($g(p)\not\equiv p$); differentiating in $x$ gives a linear ODE in $x(p)$.

![[fo-01-method-decision-tree.webp|420]]
*Five-step recognition hierarchy for selecting the fastest first-order ODE method. Compiled from Kohler & Johnson Ch. 2.*

## 2. Formulas

Check classes in order: separable, linear (in $y$ or $x$), exact, homogeneous of degree $n$, then special nonlinear or integrating-factor forms.

### Separable and homogeneous

- **Separable:** $\displaystyle\int\frac{dy}{h(y)}=\int g(x),dx+C$. For numerical IVPs, use $\displaystyle\int_{y_0}^{y_1}\frac{dy}{h(y)}=\int_{x_0}^{x_1}g(x),dx$.
- **Homogeneous (deg $n$):** set $y=vx$, $dy=v,dx+x,dv$ if $N$ is simpler; set $x=uy$, $dx=u,dy+y,du$ if $M$ is simpler. Divide out $x^n$ (or $y^n$) and separate.
- **Linear-combination:** $y'=F(ax+by+c)$ separates under $v=ax+by+c$, $v'=a+bF(v)$.
- **Linear-coefficient:** $(a_1 x+b_1 y+c_1),dx+(a_2 x+b_2 y+c_2),dy=0$, $\Delta=a_1 b_2-a_2 b_1$. If $\Delta\neq 0$, shift $x=X+h$, $y=Y+k$ to the intersection $(h,k)$ (homogeneous). If $\Delta=0$, set $v=a_1 x+b_1 y$ (separable).

![[fo-02-separable-blowup-and-implicit.webp|420]]
*Finite-time blow-up at $t=\pm 1$ for $y'=2ty^2$, $y(0)=1$, and implicit curve for $(2+\sin y)y'+t=0$, $y(2)=0$. Kohler & Johnson Sec. 2.6, pp. 55-59.*

![[fo-03-homogeneous-rays-and-shift.webp|420]]
*Constant-slope rays $y=vx$ for $(x^2+6y^2),dx-4xy,dy=0$, and coordinate shift placing $(h,k)=(1,2)$ at the origin.*

### Exact equations and integrating factors

- **Exactness test** ($M,dx+N,dy=0$): $\dfrac{\partial M}{\partial y}=\dfrac{\partial N}{\partial x}$. Then $H(x,y)=\displaystyle\int M,dx+g(y)=C$ with $H_y=N$.
- **Integrating factors:**
  - $\mu(x)=e^{\int p(x),dx}$ if $p(x)=\dfrac{M_y-N_x}{N}$ depends only on $x$.
  - $\mu(y)=e^{\int q(y),dy}$ if $q(y)=\dfrac{N_x-M_y}{M}$ depends only on $y$.
  - $\mu=x^m y^n$ for monomial equations: solve $(\mu M)_y=(\mu N)_x$ by matching exponents.

| Differential group | Exact form |
| :---- | :---- |
| $y,dx+x,dy$ | $d(xy)$ |
| $(x,dy-y,dx)/x^2$ | $d(y/x)$ |
| $(y,dx-x,dy)/y^2$ | $d(x/y)$ |
| $(x,dy-y,dx)/(xy)$ | $d(\ln|y/x|)$ |
| $(x,dy-y,dx)/(x^2+y^2)$ | $d(\arctan(y/x))$ |
| $(x,dx+y,dy)/(x^2+y^2)$ | $d(\frac{1}{2}\ln(x^2+y^2))$ |

![[fo-04-exact-potential-contours.webp|420]]
*Potential contours $H(t,y)=y^2+t\sin y=C$ with orthogonal gradients $\nabla H=(M,N)$. Kohler & Johnson Sec. 2.7, pp. 65-66.*

### Linear and special nonlinear equations

- **Linear in $y$:** $y'+P(x)y=Q(x)$, $\mu(x)=e^{\int P(x),dx}$, $y=\dfrac{1}{\mu}\left(\displaystyle\int\mu Q,dx+C\right)$.
- **Linear in $x$:** $\dfrac{dx}{dy}+P(y)x=Q(y)$, $\mu(y)=e^{\int P(y),dy}$, $x=\dfrac{1}{\mu}\left(\displaystyle\int\mu Q,dy+C\right)$.
- **Bernoulli:** $v=y^{1-n}$ gives $v'+(1-n)P(x)v=(1-n)Q(x)$.
- **Riccati:** $y=y_1+1/v$ gives $v'+[Q(x)+2R(x)y_1(x)]v=-R(x)$.
- **Clairaut:** general $y=Cx+f(C)$; singular envelope eliminates $p$ from $x+f'(p)=0$.
- **Lagrange:** $\dfrac{dx}{dp}+\dfrac{g'(p)}{g(p)-p}x=-\dfrac{f'(p)}{g(p)-p}$.

![[fo-05-linear-family-and-singularity.webp|420]]
*Singularity at $t=0$ for $ty'+2y=0$, and family $y(t)=2+Ce^{-t^2}$ of $y'+2ty=4t$. Kohler & Johnson Sec. 2.2, pp. 22-25.*

![[fo-06-clairaut-envelope-and-bernoulli.webp|420]]
*Clairaut line family $y=Cx-C^2$ enveloping $y=x^2/4$, and Bernoulli curves of $y'+(1/x)y=x^2 y^3$ with asymptotes $x=C/2$.*

## 3. Worked answers

**1. Separable blow-up:** $y'=2ty^2$, $y(0)=1$ (dimensionless).

- Lost root: $y\equiv 0$ (misses $(0,1)$).
- Separate and integrate: $y^{-2},dy=2t,dt \implies -1/y=t^2+C$.
- At $(0,1)$: $C=-1 \implies \boxed{y(t)=\dfrac{1}{1-t^2}}$ on $(-1,1)$.

**2. Separable board IVP:** $x(y-1),dx+(x+1),dy=0$, $y(1)=2$; find $y(2)$.

- Separate: $\left(1-\dfrac{1}{x+1}\right)dx+\dfrac{1}{y-1},dy=0$.
- Integrate: $x-\ln|x+1|+\ln|y-1|=C$.
- At $(1,2)$: $C=1-\ln 2$.
- At $x=2$: $\ln(y-1)=-1+\ln(3/2) \implies \boxed{y(2)=1+\dfrac{3}{2e}\approx 1.5518}$.

**3. Homogeneous (deg 2):** $(x^2+6y^2),dx-4xy,dy=0$.

- Set $y=vx$, divide by $x^2$: $(1+2v^2),dx-4vx,dv=0$.
- Integrate: $\ln|x|-\ln(1+2v^2)=\ln|C_1| \implies x/(1+2v^2)=C_1$.
- Back-substitute ($C=1/C_1$): $\boxed{2y^2+x^2=Cx^3}$.

**4. Exact grouping:** $(2x-y),dx-(x+4y),dy=0$.

- Test: $M_y=-1$, $N_x=-1$ (exact).
- Group: $d(x^2)-d(xy)-d(2y^2)=0 \implies \boxed{x^2-xy-2y^2=C}$.

**5. Integrating factor $\mu(x)$:** $(3xy+y^2),dx+(x^2+xy),dy=0$.

- Test: $M_y=3x+2y$, $N_x=2x+y$ (non-exact).
- $(M_y-N_x)/N=(x+y)/[x(x+y)]=1/x \implies \mu(x)=x$.
- Multiply: $(3x^2y+xy^2),dx+(x^3+x^2y),dy=0$ (exact).
- Integrate: $H=x^3y+\frac{1}{2}x^2y^2+g(y)$, $H_y=N \implies g'(y)=0$.
- Answer: $\boxed{x^3y+\dfrac{1}{2}x^2y^2=C}$.

**6. Linear in $y$:** $y'+2ty=4t$, $y(0)=5$.

- $\mu(t)=e^{t^2}$; $(e^{t^2}y)'=4te^{t^2} \implies y=2+Ce^{-t^2}$.
- At $t=0$: $C=3 \implies \boxed{y(t)=2+3e^{-t^2}}$.

**7. Linear in $x$:** $(x+2y^3)y'=y$ ($y>0$).

- Invert: $dx/dy-x/y=2y^2$; $\mu(y)=1/y$.
- Integrate: $(x/y)'=2y \implies x/y=y^2+C \implies \boxed{x=y^3+Cy}$.

**8. Bernoulli:** $y'+y/x=x^2y^3$ ($x>0$).

- $n=3$, $v=y^{-2}$: $v'-2v/x=-2x^2$.
- $\mu=x^{-2}$: $(x^{-2}v)'=-2 \implies v=Cx^2-2x^3$.
- Answer: $\boxed{y^{-2}=Cx^2-2x^3}$ (plus $y\equiv 0$).

**9. Riccati:** $y'=1+x^2-2xy+y^2$, $y_1=x$.

- Set $y=x+1/v$: $1-v'/v^2=1+1/v^2 \implies v'=-1 \implies v=C-x$.
- Answer: $\boxed{y(x)=x+\dfrac{1}{C-x}}$ (plus $y_1=x$).

**10. Clairaut:** $y=xy'-(y')^2$.

- Differentiate: $(x-2p),dp/dx=0$.
- General ($p=C$): $\boxed{y=Cx-C^2}$.
- Singular ($p=x/2$): $y=x(x/2)-(x/2)^2=\boxed{y=\dfrac{x^2}{4}}$.

## 4. Traps

- **Unnormalized $y'$.** In $xy'+2y=x^3$, divide by $x$ first: $P(x)=2/x$, $\mu=x^2$ (not $e^{2x}$).
- **Dropping $1/\mu$ on $C$.** Write $y=y_p+C/\mu$, never $y_p+C$.
- **Minus sign in $M,dx-N,dy=0$.** Absorb the minus sign into $N$ before testing $M_y=N_x$.
- **Double-counting cross terms.** Adding $\int M,dx$ and $\int N,dy$ counts mixed terms twice; use $H_y=N$ or integrate only $y$-only terms of $N$.
- **Swapped $\mu$ numerators.** $(M_y-N_x)/N$ gives $\mu(x)$; $(N_x-M_y)/M$ gives $\mu(y)$.
- **Two meanings of "homogeneous."** Linear homogeneous means zero forcing ($g=0$); scaling homogeneous means equal degree $n$ in $M$ and $N$.
- **Lost constant roots.** Dividing by $h(y)$ or $y^n$ drops roots like $y\equiv 0$; check them in the original ODE.
- **Nonlinear blow-up.** Smooth $f(t,y)$ does not prevent finite-time blow-up (e.g., $y'=2ty^2$, $y(0)=1$ blows up at $t=\pm 1$).
- **Missed linear-in-$x$ form.** When $y$ is nonlinear and $x$ is linear, invert to $dx/dy$.
- **Wrong Bernoulli exponent.** Use $v=y^{1-n}$, not $y^{n-1}$.
- **Missing Clairaut envelope.** Compute the singular solution from $x+f'(p)=0$ when asked.
- **AERC Day 19 p. 2 misprint.** For $dx/dt+4x=0$, $x(0)=12$, $x(2)=12e^{-8}=4.03\times 10^{-3}$ (Choice B prints $4.03\times 10^{-4}$).[^1]
- **MCQ test point.** Test choices at $(2,3)$, not $(0,0)$ or $(1,1)$, to avoid slope collisions.

[^1]: AERC Day 19, p. 2 prints "$4.03\times 10^{-4}$" for Choice B; $12e^{-8}=0.00402555\dots\approx 4.03\times 10^{-3}$.
