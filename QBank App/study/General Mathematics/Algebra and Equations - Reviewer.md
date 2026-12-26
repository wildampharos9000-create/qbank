---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: General Mathematics
topic: "Algebra & equations"
drill: gmath-algebra-and-equations
board-subject: MESL
tags:
  - general-mathematics
  - algebra-and-equations
  - reviewer
---

# Algebra and Equations - Reviewer

> [!abstract] What this lesson asks for
> - Real-number axioms, prime/composite numbers, GCF/LCM, significant figures, and percentage error.
> - Laws of exponents, radicals, logarithms (characteristic, mantissa, domain checks), and infinite power towers.
> - Special products, Remainder and Factor Theorems, synthetic division, and binomial expansion (specific term, sum of coefficients, sum of exponents).
> - Quadratic discriminant and Vieta's relations, Cardan's cubic method, linear/homogeneous systems, and partial fractions.
> - Three-set Venn diagrams, inequality sign flips, proportion laws, and direct/inverse/joint variation.
> - Board word problems: age, work/man-hours, mixtures, clock hands, harmonic-mean speed, pricing/discount, digits, and Diophantine systems.

Full treatment, derivations, and every worked step: [[Algebra and Equations]].

## 1. Terms

- **Axiom / Theorem / Lemma / Corollary:** An axiom (postulate) is accepted without proof; a theorem is proved from axioms; a lemma supports a larger proof; a corollary follows directly from a theorem.
- **Identity vs. conditional equation:** An identity holds for all domain values (e.g., $(x+y)^2=x^2+2xy+y^2$); a conditional equation holds only at specific roots.
- **Number sets:** Complex $\mathbb{C}$ ($a+bi$) splits into non-real ($b\ne 0$) and real $\mathbb{R}$ ($b=0$). Reals split into irrationals (non-terminating, non-repeating) and rationals $\mathbb{Q}$ ($p/q$), containing integers $\mathbb{Z}$ and natural numbers $\mathbb{N}={1,2,3,\dots}$.
- **Prime, composite, square-free:** A prime is an integer $>1$ divisible only by $1$ and itself; $2$ is the only even prime, and $1$ is neither prime nor composite.[^1] A square-free integer has no perfect-square divisor $>1$.
- **GCF and LCM:** GCF takes shared primes to their smallest exponent; LCM takes all present primes to their largest exponent.
- **Significant figures:** Nonzero digits, interior zeros, and decimal trailing zeros count; leading zeros do not; whole-number trailing zeros without a decimal point are ambiguous.
- **Characteristic and mantissa:** For $\log_{10}(M\times 10^c)=c+\log_{10}M$ ($1\le M<10$), integer $c$ is the characteristic and $\log_{10}M\in[0,1)$ is the mantissa.
- **Discriminant ($\Delta=B^2-4AC$):** $\Delta>0$ gives two distinct real roots, $\Delta=0$ one repeated real root, and $\Delta<0$ two complex conjugate roots.
- **Homogeneous system:** Nonlinear system where every variable term has the same total degree; substitute $y=vx$.
- **Set operations:** Union $A\cup B$, intersection $A\cap B$, difference $A-B$, and complement $A^c=U-A$.
- **Proportion ($a:b=c:d$):** Equality of two ratios, with extremes $a,d$ and means $b,c$.
- **Diophantine equation:** Underdetermined system restricted to nonnegative or positive integer solutions.

![[1-01-quadratic-discriminant.png|420]]
*Three discriminant regimes for $y=Ax^2+Bx+C$ ($A>0$) with axis of symmetry $x=-B/(2A)$. Capote & Mandawe, p. 21.*

![[1-02-venn-three-sets.png|420]]
*Three-set Venn diagram filled from the center intersection outward ($U=130$). Capote & Mandawe, p. 20.*

## 2. Formulas

### Number theory, errors, exponents, and logarithms

$$\text{GCF}(a,b)\cdot\text{LCM}(a,b)=ab,\qquad \varepsilon_a=|x_{\text{true}}-x_{\text{approx}}|,\qquad \%\text{Error}=\frac{\varepsilon_a}{|x_{\text{true}}|}\times 100\%$$ where $a,b\in\mathbb{Z}^+$ and $x_{\text{true}},x_{\text{approx}}$ share consistent units.

- **Exponents & radicals:** $x^m x^n=x^{m+n}$, $(x^m)^n=x^{mn}$, $x^{m/n}=\sqrt[n]{x^m}$, $x^{-m}=1/x^m$, $\sqrt[n]{x^n}=x$ ($n$ odd) or $|x|$ ($n$ even).[^2]
- **Logarithms ($b>0,b\ne 1,x,y>0$):** $\log_b(xy)=\log_b x+\log_b y$, $\log_b(x/y)=\log_b x-\log_b y$, $\log_b(x^k)=k\log_b x$, $\log_b x=\frac{\ln x}{\ln b}$. In $\mathbb{C}$, $\ln(-N)=\ln N+i\pi$.
- **Infinite power tower (board rule):** $x^{x^{x^{\dots}}}=k\implies x^k=k\implies x=k^{1/k}$.

### Polynomials, binomial theorem, and equations

- **Special products:** $x^2-y^2=(x-y)(x+y)$; $x^3\pm y^3=(x\pm y)(x^2\mp xy+y^2)$; $x^4+4y^4=(x^2+2xy+2y^2)(x^2-2xy+2y^2)$.
- **Remainder & Factor Theorems:** Dividing $f(x)$ by $(ax-b)$ leaves $R=f(b/a)$; $(x-r)$ is a factor iff $f(r)=0$.
- **Binomial expansion of $(A+B)^n$ ($n\in\mathbb{Z}^+$, $n+1$ terms):** $$T_r=\binom{n}{r-1}A^{n-r+1}B^{r-1},\qquad \text{Sum coeff}=P(1),\qquad \text{Sum exp}=\frac{n(n+1)}{2}(a+b)$$ where $1\le r\le n+1$, middle term is $r=\frac{n}{2}+1$ ($n$ even), and $(c_1 x^a+c_2 y^b)^n$ sets $a,b$.
- **Quadratic ($Ax^2+Bx+C=0,A\ne 0$):** $$x=\frac{-B\pm\sqrt{B^2-4AC}}{2A},\qquad x_1+x_2=-\frac{B}{A},\qquad x_1 x_2=\frac{C}{A}$$
- **Monic cubic ($x^3+ax^2+bx+c=0$, Cardan's Method):** $$Q=\frac{3b-a^2}{9},\qquad R=\frac{9ab-27c-2a^3}{54},\qquad D=Q^3+R^2$$ For $D>0$: $S=\sqrt[3]{R+\sqrt{D}}$, $T=\sqrt[3]{R-\sqrt{D}}$, $x_1=S+T-\frac{a}{3}$, $x_{2,3}=-\frac{1}{2}(S+T)-\frac{a}{3}\pm i\frac{\sqrt{3}}{2}(S-T)$.[^3] For $D<0$: $\cos\theta=\frac{-R}{\sqrt{-Q^3}}$, $x_k=2\sqrt{-Q}\cos\left(\frac{\theta}{3}+(k-1)120^\circ\right)-\frac{a}{3}$ ($k=1,2,3$).
- **Partial fractions ($\deg P<\deg Q$; divide first if $\deg P\ge\deg Q$):** Repeated linear $(x-r)^k\to\sum_{j=1}^k\frac{A_j}{(x-r)^j}$; irreducible quadratic $(ax^2+bx+c)^k\to\sum_{j=1}^k\frac{B_j x+C_j}{(ax^2+bx+c)^j}$.

### Sets, proportions, variation, and word-problem models

- **Three-set Inclusion-Exclusion:** $n(A\cup B\cup C)=\sum n(A)-\sum n(A\cap B)+n(A\cap B\cap C)$.
- **Proportions ($\frac{a}{b}=\frac{c}{d}$):** $ad=bc$; inversion $\frac{b}{a}=\frac{d}{c}$; alternation $\frac{a}{c}=\frac{b}{d}$; composition and division $\frac{a+b}{a-b}=\frac{c+d}{c-d}$.
- **Variation ($k\ne 0$):** Direct $y=kx$; inverse $y=k/x$; joint $z=kxy$.
- **Work, mixture, motion, clock, and pricing:** $$\sum\frac{1}{t_i}=\frac{1}{T},\qquad \sum c_i Q_i=c_{\text{mix}}\sum Q_i,\qquad v_{\text{avg}}=\frac{2v_1 v_2}{v_1+v_2}$$ $$\left|x-\left(5H+\frac{x}{12}\right)\right|=\frac{\Delta\theta^\circ}{6^\circ},\qquad \text{Capital}+\text{Profit}=\text{Selling Price}-\text{Discount}$$ where $t_i,T$ share time units, $c_i$ is decimal concentration, $Q_i$ is volume or mass, $v_{\text{avg}}$ applies to equal-distance halves, and $x$ is minutes after $H$:00 ($1\text{ space}=6^\circ$; relative speed $\frac{11}{12}\text{ space/min}=5.5^\circ/\text{min}$).

![[1-03-clock-angle-geometry.png|420]]
*Clock-hand travel $x$ (minute hand) and $x/12$ (hour hand) for opposite hands after 7:00 and $60^\circ$ separation after 3:00. Capote & Mandawe, pp. 37-38.*

## 3. Worked answers

**1. GCF and LCM of $108$ and $60$**

- $108=2^2\cdot 3^3$, $60=2^2\cdot 3^1\cdot 5^1$
- $\text{GCF}=2^2\cdot 3^1=\boxed{12}$, $\text{LCM}=2^2\cdot 3^3\cdot 5^1=\boxed{540}$

**2. Logarithmic and radical domain filtering**

- (a) $\log_2 x+\log_2(x-2)=3$ ($x>2$): $x(x-2)=8\implies (x-4)(x+2)=0$; reject $x=-2\implies \boxed{x=4}$
- (b) $\sqrt{20-x}=x$ ($x\ge 0$): $20-x=x^2\implies (x-4)(x+5)=0$; reject $x=-5\implies \boxed{x=4}$

**3. Factor and Remainder Theorems**

- (a) $(x+4)$ divides $f(x)=x^3+2x^2-7x+k$: $f(-4)=-64+32+28+k=0\implies \boxed{k=4}$
- (b) $g(x)=x^4+ax^3+5x^2+bx+6$ with $g(2)=16,g(-1)=10$: $4a+b=-13$ and $a+b=2$
- Subtract: $3a=-15\implies \boxed{a=-5,\ b=7}$

**4. Binomial expansion**

- (a) $x^6$ term in $(x^2+x^{-1})^{12}$: $24-3k=6\implies k=6\implies T_7=\binom{12}{6}x^6=\boxed{924x^6}$
- (b) Sum of coefficients in $(x+2)^6$: set $x=1\implies (1+2)^6=\boxed{729}$
- (c) Sum of exponents in $(5x^2-x^{-1/2})^8$: $S=\frac{8(9)}{2}\left(2-\frac{1}{2}\right)=36\cdot\frac{3}{2}=\boxed{54}$

**5. Cardan's cubic ($x^3+3x-4=0$) and partial fractions**

- (a) $a=0,b=3,c=-4\implies Q=1,R=2,D=5>0$; $S=\sqrt[3]{2+\sqrt{5}}=1.618034$, $T=\sqrt[3]{2-\sqrt{5}}=-0.618034$
- $x_1=S+T=1$; factor $(x-1)(x^2+x+4)=0\implies \boxed{x_1=1,\ x_{2,3}=\frac{-1\pm i\sqrt{15}}{2}}$
- (b) $\frac{4x^3+16x^2-5x+3}{(x-1)^2(x+2)^2}=\frac{A}{x-1}+\frac{B}{(x-1)^2}+\frac{C}{x+2}+\frac{D}{(x+2)^2}$
- Cover-up: $x=1\implies 18=9B\implies B=2$; $x=-2\implies 45=9D\implies D=5$
- Match $x^3$ ($A+C=4$) and $x=0$ ($-2A+C=-5$): $A=3,C=1\implies \boxed{\frac{3}{x-1}+\frac{2}{(x-1)^2}+\frac{1}{x+2}+\frac{5}{(x+2)^2}}$

**6. Three-set Venn ($U=130$) and variation ($z=kx/y^2$)**

- (a) $n(A\cap C\cap T)=30$; overlaps only: $AC=20,AT=10,TC=15$; singles: $A=80-60=20,C=70-65=5$
- $T\text{ only}=130-(20+20+5+10+30+15)=\boxed{30\text{ students}}$
- (b) $x_2=1.20x_1,y_2=0.80y_1$: $\frac{z_2}{z_1}=\frac{1.20}{0.80^2}=1.875\implies \%\text{Change}=(1.875-1)\times 100\%=\boxed{+87.5\%}$

**7. Pairwise work, man-hours, and salt mixture**

- (a) $A+B=42\text{ d},B+C=31\text{ d},C+A=20\text{ d}$: $\frac{1}{T}=\frac{1}{2}\left(\frac{1}{42}+\frac{1}{31}+\frac{1}{20}\right)=\frac{1381}{26040}\ \text{job/d}\implies T=\boxed{18.86\text{ days}}$
- (b) Excavate $15\text{ m}^3$ in $8\text{ men}\times 7\text{ h}$; backfill $10\text{ m}^3$ in $3\text{ men}\times 4\text{ h}$; $10\text{ men}$ on $20\text{ m}^3$:
- Effort $=20\text{ m}^3\left(\frac{56}{15}+\frac{12}{10}\right)=\frac{296}{3}\ \text{man}\cdot\text{h}\implies t=\frac{296/3}{10}=\boxed{9.87\text{ h}}$
- (c) Mix $10\text{ L}$ ($25\%$), $15\text{ L}$ ($35\%$), $30\text{ L}$ ($10\%$): $V_{\text{mix}}=55\text{ L}$
- $0.25(10\text{ L})+0.35(15\text{ L})+0.10(30\text{ L})=55\text{ L}\cdot c_{\text{mix}}\implies c_{\text{mix}}=\frac{10.75}{55}=0.195455\implies \boxed{19.55\%}$[^4]

**8. Clock hands, harmonic mean, pricing, and Diophantine**

- (a) Opposite ($30\text{ spaces}$) after 7:00: $(35+\frac{x}{12})-x=30\implies \frac{11}{12}x=5\implies x=\frac{60}{11}=\boxed{5.45\text{ min}}$
- (b) $60^\circ$ ($10\text{ spaces}$) 2nd time after 3:00: $x-(15+\frac{x}{12})=10\implies \frac{11}{12}x=25\implies x=\frac{300}{11}=27.27\text{ min}\implies \boxed{3:27.27}$
- (c) Equal halves at $40\text{ mph}$ and $60\text{ mph}$: $v_{\text{avg}}=\frac{2(40\text{ mph})(60\text{ mph})}{40\text{ mph}+60\text{ mph}}=\boxed{48\text{ mph}}$
- (d) Cost $\text{PHP }200$, $30\%$ profit on cost, $20\%$ discount on marked price $x$: $1.30(200)=0.80x\implies x=\boxed{\text{PHP }325}$
- (e) $x+y+z=100$, $50x+30y+z=\text{PHP }1000$: $49x+29y=900\implies x=\frac{900-29y}{49}$; unique $y=4\implies \boxed{16\text{ radios},\ 4\text{ clocks},\ 80\text{ flashlights}}$

## 4. Traps

1. **Treating $1$ as prime:** $1$ is neither prime nor composite; $2$ is the smallest and only even prime.
2. **Even-root sign slip:** Over $\mathbb{R}$, $\sqrt[n]{x^n}=|x|$ when $n$ is even; writing $x$ drops the sign for negative $x$.
3. **Keeping extraneous roots:** Test every root in the original radical ($\sqrt{\cdot}\ge 0$) or logarithm (arguments $>0$) equation.
4. **Infinite vs. finite power towers:** Board problems solve infinite $x^{x^{x^{\dots}}}=k$ by $x=k^{1/k}$ (though true real convergence requires $L\le e$); finite $x^{(x^x)}=k$ requires numerical iteration.
5. **Logarithm of a negative number:** Undefined in $\mathbb{R}$ and complex in $\mathbb{C}$ ($\ln(-N)=\ln N+i\pi$), never zero or negative.
6. **Binomial index and sums:** Use $r-1$ (not $r$) in $T_r=\binom{n}{r-1}A^{n-r+1}B^{r-1}$. Use $S=\frac{n(n+1)}{2}(a+b)$ when exponents differ from $1$. Setting $x=1$ includes $P(0)$; subtract $P(0)$ only if constants are excluded.
7. **Cardan's cube-root index:** $S$ and $T$ are cube roots $\sqrt[3]{R\pm\sqrt{D}}$, not square roots.
8. **Partial fractions:** Divide first if $\deg P\ge\deg Q$; irreducible quadratics $(ax^2+bx+c)$ require a linear numerator $Bx+C$, not $B$.
9. **Inequality sign flips:** Multiplying or dividing by a negative reverses the inequality; variable factors require positive/negative case splitting.
10. **Venn, clock, harmonic mean, and pricing:** Fill $n(A\cap B\cap C)$ first and subtract outward. Clock relative speed is $\frac{11}{12}\text{ space/min}$ (divide by $11$, not $12$). Equal distances use harmonic mean $\frac{2v_1v_2}{v_1+v_2}$. Profit is on cost and discount on marked selling price unless stated otherwise.

[^1]: Capote & Mandawe (p. 2) lists `1, 3, 5, ..., 2n+1` under "Prime odd"; $1$ is neither prime nor composite, and $2n+1$ includes odd composites.

[^2]: Capote & Mandawe (p. 3) prints $\sqrt[n]{x^n}=x$ without the even-$n$ absolute-value condition.

[^3]: Capote & Mandawe (p. 22) omits the cube-root index in $S$ and $T$, printing square roots instead of $\sqrt[3]{R\pm\sqrt{D}}$.

[^4]: Capote & Mandawe (p. 36) mixes decimal concentrations on the left with a percentage variable on the right; solving for decimal $c_{\text{mix}}=0.195455$ and multiplying by $100\%$ keeps units consistent.
