---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
semester: 2nd Year - 2nd Semester
topic: "Statics: force systems & equilibrium"
subtopic:
  - "Equilibrium & supports"
  - "Resultants & components"
concepts:
  - "Asymmetric and elastic catenary cables"
  - "Catenary of uniform strength and minimum potential energy"
  - "Hooke's inversion, arch thrust lines, and three-hinged arches"
  - "Heyman's Safe Theorem, middle-third rule, and collapse mechanisms"
  - "Tensegrity equilibrium, Calladine-Maxwell rule, and prestress stability"
board-subject: MESL
status: unread
sources:
  - "H. M. Irvine, Cable Structures (MIT Press, 1981), Ch. 1-2"
  - "R. C. Hibbeler, Engineering Mechanics: Statics (14th ed., Prentice Hall, 2016), Ch. 7 & Ch. 11"
  - "J. Heyman, The Stone Skeleton: Structural Engineering of Masonry Architecture (Cambridge University Press, 1995), Ch. 1-2"
  - "C. R. Calladine, 'Buckminster Fuller's Tensegrity Structures and Clerk Maxwell's Rules for the Construction of Stiff Frames,' Int. J. Solids Struct. 14 (1978), 161-172"
  - "S. Pellegrino & C. R. Calladine, 'Matrix Analysis of Statically and Kinematically Indeterminate Frameworks,' Int. J. Solids Struct. 22 (1986), 409-428"
  - "R. Connelly & A. Back, 'Mathematics and Tensegrity,' American Scientist 86(2) (1998), 142-151"
  - "R. Motro, Tensegrity: Structural Systems for the Future (Kogan Page Science, 2003), Ch. 2-5"
tags:
  - catenary-cable
  - elastic-catenary
  - arch-thrust-line
  - masonry-arch
  - tensegrity
  - prestress-stability
  - optional-enrichment
needs:
  - "[[Internal Forces, Beams, and Cables]]"
  - "[[Principle of Virtual Work and Stability]]"
---

# Catenary Suspension Cables, Arch Thrust Lines, and Tensegrity Structures (optional)

> [!abstract] Overview
> - **Advanced catenary cables (§1):** variational derivation of the catenary from minimum potential energy, asymmetric-support cables with interior or exterior lowest points, Irvine's elastic extensible catenary, and Davies Gilbert's catenary of uniform strength (Worked Examples 1-3).
> - **Hooke's inversion and arch thrust lines (§2):** inverting a hanging cable into a pure-compression arch, determinate three-hinged arch analysis, the middle-third kern rule, Heyman's Safe Theorem for masonry arches, and four-hinge collapse mechanisms by virtual work (Worked Examples 4-5).
> - **Tensegrity structures (§3):** physical anatomy of compression struts inside a continuous cable net, Calladine's extended Maxwell rule ($b - 3j + 6 = s - m$), Schek's force density method applied to the 2D X-module and 3D 3-strut tensegrity prism, and prestress stability via tangent geometric stiffness (Worked Examples 6-8).
> - **Self-checks, Solving Guide, and Appendices (§4, A-C):** 7 folded self-checks, a 3-Minute Solving Guide covering four structural workflows, a consolidated formula sheet (Appendix A), 12 engineering and exam traps (Appendix B), and an authoritative source and figure index (Appendix C).

**Sources.** H. M. Irvine, *Cable Structures* (MIT Press, 1981), Ch. 1-2, cited as *Irvine*; R. C. Hibbeler, *Engineering Mechanics: Statics* (14th ed., Prentice Hall, 2016), Ch. 7 and Ch. 11, cited as *Hibbeler*; J. Heyman, *The Stone Skeleton: Structural Engineering of Masonry Architecture* (Cambridge University Press, 1995), Ch. 1-2, cited as *Heyman*; C. R. Calladine, *Int. J. Solids Struct.* 14 (1978), 161-172, cited as *Calladine (1978)*; S. Pellegrino and C. R. Calladine, *Int. J. Solids Struct.* 22 (1986), 409-428, cited as *Pellegrino & Calladine (1986)*; R. Connelly and A. Back, *American Scientist* 86(2) (1998), 142-151, cited as *Connelly & Back (1998)*; and R. Motro, *Tensegrity: Structural Systems for the Future* (Kogan Page Science, 2003), Ch. 2-5, cited as *Motro*.

**How to read this pack.** This optional enrichment pack extends two core statics topics into form-active and prestressed structures. Section 1 builds directly on the basic level-support catenary equations in [[Internal Forces, Beams, and Cables]] to treat unequal-elevation supports, elastic cable stretch, and constant-stress tapered cables. Section 2 flips the hanging cable upside down to analyze masonry and steel arches through thrust lines and virtual-work collapse mechanisms. Section 3 combines axial-only member equilibrium with the stability criteria from [[Principle of Virtual Work and Stability]] to explain how pin-jointed tensegrity assemblies achieve stiffness from internal prestress.

**Assumed background.** Constant horizontal cable tension $F_H = H$, Capote's directrix coordinate $y = c + d$ with $c = H/w$, and basic symmetric catenary identities from [[Internal Forces, Beams, and Cables]]; virtual work $\delta U = 0$, conservative potential energy $V(q)$, and second-derivative stability tests ($d^2V/dq^2 > 0$) from [[Principle of Virtual Work and Stability]].

---

## 1. Advanced catenary cables

In [[Internal Forces, Beams, and Cables]] (§5), the catenary curve $y = c\cosh(x/c)$ was derived from force balance on a differential segment of an inextensible, uniform cable hanging between level supports. Real transmission spans, offshore mooring lines, and long suspension bridges rarely stay that simple: towers sit on sloped terrain at different elevations, steel cables stretch under tension, and very long spans must taper their cross section to avoid snapping under their own weight.

### 1.1 Minimum potential energy of a hanging cable

Before extending the force equations, connect the catenary directly to [[Principle of Virtual Work and Stability]] (§3). A flexible cable of fixed total length $S$ and uniform weight per unit arc length $w$ hangs between two fixed anchor points $A$ and $B$. Because the cable cannot store bending energy and does not stretch, its only potential energy is **gravitational potential energy**:

$$V_g = \int_{x_A}^{x_B} w y\,ds = \int_{x_A}^{x_B} w y \sqrt{1 + (y')^2}\,dx$$

Among all smooth curves of fixed arc length $\int_{x_A}^{x_B} \sqrt{1 + (y')^2}\,dx = S$, nature selects the shape that makes $V_g$ stationary ($\delta V_g = 0$) and a strict minimum *(Irvine pp. 4-15; Hibbeler pp. 596-604)*. Introducing a Lagrange multiplier $\lambda$ to enforce the fixed-length constraint turns the problem into minimizing the augmented functional:

$$J[y] = \int_{x_A}^{x_B} (w y + \lambda)\sqrt{1 + (y')^2}\,dx$$

Because the integrand $F(y, y')$ does not contain $x$ explicitly, the Beltrami identity $F - y'\,\frac{\partial F}{\partial y'} = \text{const}$ applies directly:

$$\frac{w y + \lambda}{\sqrt{1 + (y')^2}} = H \implies y + \frac{\lambda}{w} = \frac{H}{w}\cosh\left(\frac{x - x_0}{H/w}\right)$$

The integration constant $H$ is precisely the **constant horizontal tension component**, and the shift $-\lambda/w$ locates the horizontal directrix at distance $c = H/w$ below the lowest point $(x_0, y_0)$. Because every admissible perturbation raises the center of gravity of the hanging chain, the catenary is a **strictly stable equilibrium configuration** ($\delta^2 V_g > 0$).

> [!tip] Quick fact
> - A hanging inextensible cable settles into the exact curve that **minimizes the height of its center of gravity** for a given total arc length $S$.
> - Changing the load distribution from uniform along arc length ($w\,ds$) to uniform along horizontal projection ($w_0\,dx$) shifts the energy minimum from a hyperbolic cosine (catenary) to a parabola *(Irvine pp. 4-18)*.

### 1.2 Asymmetric-support catenaries: interior vs. exterior lowest point

When supports $A$ and $B$ sit at different elevations separated by horizontal span $L$ and vertical height difference $\Delta h = y_B - y_A > 0$, the cable still obeys Capote's directrix equations from [[Internal Forces, Beams, and Cables]] (§5.1):

$$y = c\cosh\left(\frac{x}{c}\right), \qquad s = c\sinh\left(\frac{x}{c}\right), \qquad T = wy, \qquad c = \frac{H}{w}$$

Place the coordinate origin $x = 0$ at the **lowest point $O$** of the mathematical catenary (where $dy/dx = 0$ and $y = c$). Denote the horizontal coordinates of the two supports by $x_A$ and $x_B$ with $x_B - x_A = L$. Two geometric cases occur *(Irvine pp. 4-14; Hibbeler pp. 388-391)*:

1. **Interior lowest point ($x_A < 0 < x_B$):** The cable dips below the lower support $A$ before rising to $B$. Writing $x_1 = -x_A > 0$ and $x_2 = x_B > 0$ gives $x_1 + x_2 = L$, total arc length $S = s_1 + s_2$, and height difference:
   $$\Delta h = y_B - y_A = c\left[\cosh\left(\frac{x_2}{c}\right) - \cosh\left(\frac{x_1}{c}\right)\right]$$
2. **Exterior (virtual) lowest point ($0 \le x_A < x_B$):** When the elevation difference $\Delta h$ is steep relative to the span and horizontal tension, the cable slopes upward monotonically from $A$ to $B$. The true lowest point $O$ lies off the physical cable on its mathematical extension to the left of $A$. In this case $x_B - x_A = L$, total arc length is $S = s_B - s_A$, and the minimum physical tension occurs at the lower support $A$ ($T_{\min} = w y_A > H$).

To test which case applies when $L$, $\Delta h$, and $c = H/w$ are known, evaluate the height rise of a half-catenary starting horizontally at $A$: $\Delta h_{\text{crit}} = c\bigl[\cosh(L/c) - 1\bigr]$. The lowest point is **interior** ($x_1 > 0$) when $\Delta h < \Delta h_{\text{crit}}$ and **exterior** ($x_A > 0$) when $\Delta h > \Delta h_{\text{crit}}$.

![[stat-e18-01-catenary-comparison.webp|480]]
*Left: asymmetric catenary cable from Worked Example 1 showing directrix $y = 0$, interior lowest point $O$, horizontal splits $x_1$ and $x_2$, and maximum support tension $T_B = wy_B$. Right: normalized profiles of the parabola, standard catenary, and catenary of uniform strength matched to equal vertex curvature.*

> [!example] Worked Example 1. Asymmetric catenary cable between unequal-elevation towers
> A uniform steel transmission cable weighing $w = 40\ \text{N/m}$ spans a horizontal distance $L = 120\ \text{m}$ between support $A$ and a higher support $B$ located $\Delta h = 15\ \text{m}$ above $A$. If the horizontal tension component is $H = 4800\ \text{N}$, determine whether the lowest point lies inside the span, the sags $d_A$ and $d_B$ below each support, the total cable length $S$, and the support tensions $T_A$ and $T_B$. *(Irvine pp. 4-14; Hibbeler pp. 388-391)*
>
> **Basis.** Inextensible uniform catenary with directrix coordinate $y = c\cosh(x/c)$ and $c = H/w$.
>
> **Step 1: Compute catenary parameter $c$ and check interior vs. exterior lowest point**
> $$c = \frac{H}{w} = \frac{4800\ \text{N}}{40\ \text{N/m}} = 120.0\ \text{m}$$
> $$\Delta h_{\text{crit}} = c\left[\cosh\left(\frac{L}{c}\right) - 1\right] = (120.0\ \text{m})\left[\cosh\left(\frac{120.0\ \text{m}}{120.0\ \text{m}}\right) - 1\right] = 120.0(1.5431 - 1) = 65.17\ \text{m}$$
> Since $\Delta h = 15\ \text{m} < 65.17\ \text{m}$, the lowest point $O$ lies **inside** the span ($x_1 + x_2 = 120.0\ \text{m}$).
>
> **Step 2: Solve for horizontal distances $x_1$ and $x_2$ from the lowest point**
> $$c\left[\cosh\left(\frac{120.0 - x_1}{120.0}\right) - \cosh\left(\frac{x_1}{120.0}\right)\right] = 15.0\ \text{m}$$
> Solving numerically (root finding / calculator `SOLVE`):
> $$x_1 = 45.64\ \text{m}, \qquad x_2 = 120.0\ \text{m} - 45.64\ \text{m} = 74.36\ \text{m}$$
>
> **Step 3: Compute directrix heights, sags, and total arc length**
> $$y_A = (120.0\ \text{m})\cosh\left(\frac{45.64}{120.0}\right) = 128.78\ \text{m} \implies d_A = y_A - c = 8.78\ \text{m}$$
> $$y_B = (120.0\ \text{m})\cosh\left(\frac{74.36}{120.0}\right) = 143.78\ \text{m} \implies d_B = y_B - c = 23.78\ \text{m}$$
> Check: $y_B - y_A = 143.78 - 128.78 = 15.00\ \text{m}$.
> $$s_1 = (120.0\ \text{m})\sinh\left(\frac{45.64}{120.0}\right) = 46.75\ \text{m}, \qquad s_2 = (120.0\ \text{m})\sinh\left(\frac{74.36}{120.0}\right) = 79.21\ \text{m}$$
> $$S = s_1 + s_2 = 46.75\ \text{m} + 79.21\ \text{m} = 125.96\ \text{m}$$
>
> **Step 4: Compute support tensions and slope angles**
> $$T_A = w y_A = (40\ \text{N/m})(128.78\ \text{m}) = 5151\ \text{N}, \qquad \theta_A = \tan^{-1}\left(\frac{46.75}{120.0}\right) = 21.29^\circ$$
> $$T_B = w y_B = (40\ \text{N/m})(143.78\ \text{m}) = 5751\ \text{N}, \qquad \theta_B = \tan^{-1}\left(\frac{79.21}{120.0}\right) = 33.43^\circ$$
> Vertical equilibrium check: $T_A\sin\theta_A + T_B\sin\theta_B = 1870 + 3168 = 5038\ \text{N} = (40\ \text{N/m})(125.96\ \text{m})$.
>
> > [!success] Answer
> > Lowest point lies inside the span at $x_1 = 45.64\ \text{m}$ from $A$; sags $d_A = 8.78\ \text{m}$ and $d_B = 23.78\ \text{m}$; total length $S = 125.96\ \text{m}$; tensions $T_A = 5.15\ \text{kN}$ and $T_B = 5.75\ \text{kN}$.

### 1.3 Elastic (extensible) catenary and Irvine's parameter

The inextensible catenary treats the cable as rigid along its arc ($EA \to \infty$). In a real steel wire rope or mooring chain with axial rigidity $EA$, tension stretches each unstretched differential element $ds_0$ to a deformed length $ds$ according to Hooke's law *(Irvine pp. 4-18)*:

$$ds = \left(1 + \frac{T}{EA}\right)ds_0$$

Because the weight of the material element is conserved ($w_0\,ds_0 = w\,ds$), it is far cleaner to parameterize the cable by its **unstretched Lagrangian arc length $s_0$** measured from the lowest point. Vertical equilibrium gives $V(s_0) = w_0 s_0$ and tension $T(s_0) = \sqrt{H^2 + (w_0 s_0)^2}$. Projecting $ds$ onto the horizontal and vertical axes yields $dx/ds_0 = (H/T)(1 + T/EA)$ and $dy/ds_0 = (V/T)(1 + T/EA)$. Integrating from $s_0 = 0$ to $s_0$ produces **Irvine's exact elastic catenary equations** *(Irvine pp. 4-18)*:

> [!info] Elastic (Extensible) Catenary Equations (Irvine)
> For a uniform Hookean cable of unstretched weight per unit length $w_0$ and axial rigidity $EA$, the horizontal coordinate $x$ and vertical rise $z$ above the lowest point at unstretched arc length $s_0$ are the exact sum of the inextensible catenary term plus an elastic-stretch term *(Irvine pp. 4-18)*.
>
> Formula:
> $$x(s_0) = \frac{H s_0}{EA} + \frac{H}{w_0}\sinh^{-1}\!\left(\frac{w_0 s_0}{H}\right), \qquad z(s_0) = \frac{w_0 s_0^2}{2EA} + \frac{H}{w_0}\left[\sqrt{1 + \left(\frac{w_0 s_0}{H}\right)^2} - 1\right]$$
>
> Units: $x, z, s_0$ in $\text{m}$; $H, EA$ in $\text{N}$; $w_0$ in $\text{N/m}$.

Notice how transparent the physics is: setting $EA \to \infty$ kills the first term in both expressions and recovers the standard inextensible catenary identically. For a symmetrical level span $L$ with unstretched length $L_0$, substituting $s_0 = L_0/2$ and $x = L/2$ gives a single equation for the reduced horizontal tension $H$.

To decide whether elastic stretch matters in a given cable, **Irvine's dimensionless cable parameter $\lambda^2$** compares geometric stiffness (gravity sag) to axial elastic stiffness *(Irvine pp. 50-56)*:

$$\lambda^2 = \left(\frac{w_0 L}{H}\right)^2 \frac{L}{(H/EA)\,L_e}, \qquad L_e \approx L\left[1 + 8\left(\frac{d}{L}\right)^2\right]$$

When $\lambda^2 \ll 1$ (very taut, flat cables such as guy wires or musical strings), elastic stretch dominates and the cable behaves like a taut string. When $\lambda^2 \gg 1$ (deep-sag heavy cables with $\lambda^2 > 100$), the cable behaves nearly inextensibly, with only a small fractional drop in $H$ and a small rise in sag $d$.

> [!example] Worked Example 2. Elastic stretch and sag increase of a steel catenary cable
> A steel cable of unstretched length $L_0 = 104.0\ \text{m}$, unstretched weight $w_0 = 50\ \text{N/m}$, and axial rigidity $EA = 2.0 \times 10^7\ \text{N}$ (cross-sectional area $A = 100\ \text{mm}^2$, $E = 200\ \text{GPa}$) is hung between level supports spaced $L = 100.0\ \text{m}$ apart. Compare the horizontal tension $H$, midspan sag $d$, and maximum tension $T_{\max}$ under (a) the inextensible catenary model and (b) Irvine's elastic catenary model, and compute the total elastic elongation $\Delta L$ and Irvine's parameter $\lambda^2$. *(Irvine pp. 14-20, 50-56)*
>
> **Basis.** Symmetric level supports with half-span $x = 50.0\ \text{m}$, unstretched half-length $s_0 = L_0/2 = 52.0\ \text{m}$, and vertical support reaction $V = w_0 s_0 = (50\ \text{N/m})(52.0\ \text{m}) = 2600\ \text{N}$.
>
> **Step 1: Inextensible catenary solution ($EA \to \infty$)**
> $$50.0\ \text{m} = c_{\text{inex}}\sinh^{-1}\left(\frac{52.0\ \text{m}}{c_{\text{inex}}}\right) \implies c_{\text{inex}} = 102.67\ \text{m}$$
> $$H_{\text{inex}} = w_0 c_{\text{inex}} = (50\ \text{N/m})(102.67\ \text{m}) = 5133.4\ \text{N}$$
> $$d_{\text{inex}} = (102.67\ \text{m})\left[\cosh\left(\frac{50.0}{102.67}\right) - 1\right] = 12.418\ \text{m}$$
> $$T_{\max,\text{inex}} = \sqrt{(5133.4\ \text{N})^2 + (2600\ \text{N})^2} = 5754.3\ \text{N}$$
>
> **Step 2: Elastic catenary solution via Irvine's equation**
> $$\frac{H_{\text{el}}(52.0\ \text{m})}{2.0 \times 10^7\ \text{N}} + \frac{H_{\text{el}}}{50\ \text{N/m}}\sinh^{-1}\left(\frac{2600\ \text{N}}{H_{\text{el}}}\right) = 50.0\ \text{m}$$
> Solving numerically yields $H_{\text{el}} = 5114.6\ \text{N}$ (a drop of $18.8\ \text{N}$, or $0.37\%$).
> $$d_{\text{el}} = \frac{(50\ \text{N/m})(52.0\ \text{m})^2}{2(2.0 \times 10^7\ \text{N})} + \frac{1}{50\ \text{N/m}}\left[\sqrt{(5114.6\ \text{N})^2 + (2600\ \text{N})^2} - 5114.6\ \text{N}\right]$$
> $$d_{\text{el}} = 0.00338\ \text{m} + 12.4583\ \text{m} = 12.462\ \text{m}$$
> $$T_{\max,\text{el}} = \sqrt{(5114.6\ \text{N})^2 + (2600\ \text{N})^2} = 5737.5\ \text{N}$$
>
> **Step 3: Total elastic elongation $\Delta L$ and Irvine's parameter $\lambda^2$**
> Integrating $\Delta L = 2\int_0^{L_0/2} \frac{T(s_0)}{EA}\,ds_0 = \frac{1}{w_0 EA}\left[V T_{\max,\text{el}} + H_{\text{el}}^2\sinh^{-1}\left(\frac{V}{H_{\text{el}}}\right)\right]$:
> $$\Delta L = \frac{(2600)(5737.5) + (5114.6)^2\sinh^{-1}(2600/5114.6)}{(50)(2.0 \times 10^7)} = 0.02770\ \text{m} = 27.7\ \text{mm}$$
> $$L_e = 100.0\left[1 + 8\left(\frac{12.462}{100.0}\right)^2\right] = 112.42\ \text{m}, \qquad \lambda^2 = \left(\frac{50 \times 100}{5114.6}\right)^2 \frac{100.0}{(5114.6 / 2.0\times 10^7)(112.42)} = 3324$$
>
> > [!success] Answer
> > Inextensible: $H = 5133\ \text{N}$, $d = 12.418\ \text{m}$, $T_{\max} = 5754\ \text{N}$. Elastic: $H = 5115\ \text{N}$, $d = 12.462\ \text{m}$ (sag rises by $44.1\ \text{mm}$), $T_{\max} = 5738\ \text{N}$, total stretch $\Delta L = 27.7\ \text{mm}$, and $\lambda^2 = 3324$ (inextensible regime).

Notice an important geometric amplification in Worked Example 2: a cable stretch of only $27.7\ \text{mm}$ increases the midspan sag by $44.1\ \text{mm}$, because the cable slope is shallow near midspan.

### 1.4 Catenary of uniform strength

In a uniform-cross-section catenary, tension increases from $H$ at the lowest point to $T_{\max} = w(c + d)$ at the supports, so the material near midspan is under-stressed while the supports carry peak stress. In 1826, Davies Gilbert asked what shape a hanging cable takes when its cross-sectional area $A(x)$ is tapered so that **axial tensile stress $\sigma_0 = T/A$ remains constant everywhere**.

Setting $w(s) = \rho g A(s) = \frac{\rho g}{\sigma_0} T(s) = \frac{T(s)}{a}$, where $a = \frac{\sigma_0}{\rho g}$ is the **characteristic self-supporting length** of the material, vertical equilibrium $d(H\tan\theta) = w\,ds$ becomes:

$$H\sec^2\theta\,d\theta = \frac{H\sec\theta}{a}\sec\theta\,dx \implies d\theta = \frac{dx}{a} \implies \theta = \frac{x}{a}$$

Because $\frac{dy}{dx} = \tan\theta = \tan(x/a)$, integrating from the lowest point $(0, 0)$ yields the **catenary of uniform strength**:

$$y(x) = -a\ln\left(\cos\frac{x}{a}\right), \qquad A(x) = A_0\sec\left(\frac{x}{a}\right), \qquad a = \frac{\sigma_0}{\rho g}$$

Unlike the standard catenary $y = c\cosh(x/c)$, which extends to arbitrary horizontal span, $\ln(\cos(x/a))$ blows up to $+\infty$ at $x = \pm \frac{\pi}{2}a$ (see Figure 1b). Therefore, **even with unlimited tapering, a uniform-strength cable has an absolute theoretical maximum span** of:

$$L_{\max} = \pi a = \frac{\pi \sigma_0}{\rho g}$$

> [!tip] Quick fact
> - For the catenary of uniform strength, the local inclination angle in radians equals the dimensionless horizontal coordinate directly: $\theta = x/a$.
> - Because $L_{\max} = \pi\sigma_0/(\rho g)$ depends strictly on **specific strength** $\sigma_0/\rho$, high-strength steel wire ($\sigma_0 \approx 600\ \text{MPa}$) has a hard theoretical span ceiling near $24.5\ \text{km}$ regardless of cross-sectional area.

> [!example] Worked Example 3. Theoretical span limit and taper ratio of a constant-stress bridge cable
> High-strength bridge wire has an allowable tensile stress $\sigma_0 = 600\ \text{MPa}$ and mass density $\rho = 7850\ \text{kg/m}^3$ ($g = 9.81\ \text{m/s}^2$). Determine (a) the characteristic length $a$ and absolute theoretical maximum span $L_{\max}$ for a catenary of uniform strength, and (b) the sag $d$, support slope angle $\theta$, and area taper ratio $A_{\max}/A_0$ for a practical span of $L = 4000\ \text{m}$. *(Gilbert 1826, pp. 202-218; Irvine pp. 10-12)*
>
> **Basis.** Constant axial stress $\sigma_0 = T(x)/A(x)$ along the cable; self-weight only.
>
> **Step 1: Compute specific weight $\gamma$, characteristic length $a$, and maximum span $L_{\max}$**
> $$\gamma = \rho g = (7850\ \text{kg/m}^3)(9.81\ \text{m/s}^2) = 77{,}008.5\ \text{N/m}^3$$
> $$a = \frac{\sigma_0}{\gamma} = \frac{600 \times 10^6\ \text{N/m}^2}{77{,}008.5\ \text{N/m}^3} = 7791.4\ \text{m} = 7.791\ \text{km}$$
> $$L_{\max} = \pi a = \pi(7791.4\ \text{m}) = 24{,}477\ \text{m} = 24.48\ \text{km}$$
>
> **Step 2: Evaluate sag, slope angle, and taper ratio at $L = 4000\ \text{m}$ ($x = L/2 = 2000\ \text{m}$)**
> $$\frac{x}{a} = \frac{2000\ \text{m}}{7791.4\ \text{m}} = 0.25669\ \text{rad} \implies \theta = 0.25669\ \text{rad} = 14.71^\circ$$
> $$d = -a\ln\left(\cos\frac{x}{a}\right) = -(7791.4\ \text{m})\ln(\cos 0.25669) = 259.6\ \text{m}$$
> $$\frac{A_{\max}}{A_0} = \sec\left(\frac{x}{a}\right) = \frac{1}{\cos(0.25669)} = 1.0339$$
>
> > [!success] Answer
> > $a = 7.79\ \text{km}$ and $L_{\max} = 24.48\ \text{km}$. At $L = 4000\ \text{m}$, sag $d = 259.6\ \text{m}$, support angle $\theta = 14.71^\circ$, and cross-sectional area increases by $3.39\%$ from midspan to each tower.

---

## 2. Hooke's inversion and arch thrust lines

### 2.1 Hooke's 1675 inversion law: tension flipped to compression

Walk under a stone masonry bridge or cathedral vault and look at the ring of wedge-shaped blocks called **voussoirs**. Those blocks are stacked dry or joined with weak lime mortar that cracks as soon as it is pulled in tension, yet stone bridges built by Roman engineers still carry traffic two millennia later. They stand because the curved geometry channels gravity loads purely as **axial compression** from stone to stone into heavy end piers called **abutments**.

In 1675, Robert Hooke published a Latin anagram in the *Philosophical Transactions of the Royal Society* whose decoded text states: *"Ut pendet continuum flexile, sic stabit contiguum rigidum inversum"* ("As hangs the flexible chain, so stands the inverted rigid arch") *(Heyman pp. 11-18)*.

The mechanics behind Hooke's law is a direct sign reversal of cable statics:

- In a hanging cable carrying vertical load $w(x)$, equilibrium fixes the internal force vector tangent to the curve, so bending moment $M = 0$ and shear $V = 0$ everywhere. The cable carries pure **tension** $T(x) = H\sec\theta$.
- Reflect that exact curve vertically across a horizontal mirror line ($y \mapsto -y$) while keeping gravity pointing downward. Reversing the sign of every internal force vector from tension ($+T$) to compression ($-N$) satisfies $\sum F_x = 0$, $\sum F_y = 0$, and $\sum M = 0$ identically at every cross section, with $M = 0$ and $V = 0$ *(Heyman pp. 11-18)*.

> [!info] Line of Thrust (Funicular Curve)
> The **line of thrust** (or pressure line) of an arch is the locus of points through which the resultant internal compressive force acts across each cross section. Under purely vertical loads, its horizontal thrust component $H$ is constant along the entire span, and its vertical ordinate $y_{\text{thrust}}(x)$ is proportional to the bending moment $M_{\text{beam}}(x)$ of a simply supported beam carrying the exact same vertical loads *(Heyman pp. 11-26)*.
>
> Formula: $y_{\text{thrust}}(x) = \dfrac{M_{\text{beam}}(x)}{H}, \qquad M_{\text{arch}}(x) = M_{\text{beam}}(x) - H y_{\text{arch}}(x) = H\bigl[y_{\text{thrust}}(x) - y_{\text{arch}}(x)\bigr]$
>
> Units: $y_{\text{thrust}}, y_{\text{arch}}$ in $\text{m}$; $H$ in $\text{N}$ or $\text{kN}$; $M$ in $\text{N}\cdot\text{m}$ or $\text{kN}\cdot\text{m}$.

One structural difference separates a cable from an arch, and it comes straight from [[Principle of Virtual Work and Stability]] (§4): a hanging chain sits at a **minimum** of gravitational potential energy ($\delta^2 V_g > 0$, **stable**), whereas an infinitely thin inverted chain sits at a **maximum** of potential energy ($\delta^2 V_g < 0$, **unstable**). Any small asymmetric live load would buckle a paper-thin inverted catenary immediately. A real masonry arch survives because it has **finite radial thickness $t$**: as long as the moving thrust line stays inside the physical stone ring, the arch remains stable *(Heyman pp. 11-26)*.

![[stat-e18-02-hooke-arch-thrust.webp|480]]
*Left: Hooke's inverted hanging chain fitting inside the middle-third kern ($e \le t/6$) of a finite-thickness semicircular masonry arch. Right: four-hinge collapse mechanism of a masonry arch under asymmetric point load $P$, showing alternating extrados/intrados hinges and instantaneous center $I_2$ of segment $BC$ (Worked Example 5).*

### 2.2 Three-hinged arches and determinate thrust calculation

A two-hinged arch (pinned at supports $A$ and $B$) has four reaction components ($A_x, A_y, B_x, B_y$) and only three global equilibrium equations. It is statically indeterminate to the first degree. Inserting a **third internal hinge at the crown $C$** forces $M_C = 0$, supplying the fourth equation needed to solve the horizontal thrust $H$ by pure statics *(Hibbeler pp. 381-391)*.

- **Vertical reactions $A_y$ and $B_y$:** identical to a simply supported beam of the same span $L$ when supports $A$ and $B$ are at the same elevation.
- **Horizontal thrust $H$:** isolate either half ($AC$ or $CB$) and sum moments about the crown hinge $C$: $M_C = M_{\text{beam}}(x_C) - H f = 0 \implies H = M_{\text{beam}}(x_C)/f$, where $f$ is the arch rise.
- **Internal forces at any cut $(x, y)$ with local slope angle $\phi = \tan^{-1}(dy/dx)$:**
  $$M(x) = M_{\text{beam}}(x) - H y(x), \qquad N(x) = H\cos\phi + V_{\text{beam}}(x)\sin\phi, \qquad V(x) = V_{\text{beam}}(x)\cos\phi - H\sin\phi$$
  Here $N(x) > 0$ denotes **compression**, and the **normal eccentricity** of the thrust line from the arch centerline is $e = M(x)/N(x)$.

> [!tip] Quick fact
> - Under a uniform horizontal load $w_0$ across the entire span, a **parabolic** three-hinged arch ($y = 4fx(L-x)/L^2$) has $H = \frac{w_0 L^2}{8f}$ and **zero bending moment ($M = 0$) and zero shear ($V = 0$) everywhere** along the span.
> - Adding an asymmetric point load $P$ shifts the thrust line upward under $P$ and downward on the unloaded half, creating bending moments equal to $H$ times the vertical gap between the thrust line and the arch centerline.

> [!example] Worked Example 4. Three-hinged parabolic arch under uniform and point loading
> A symmetrical three-hinged parabolic arch of span $L = 24\ \text{m}$ and crown rise $f = 6\ \text{m}$ has centerline equation $y(x) = \frac{4f}{L^2}x(L - x) = \frac{1}{24}x(24 - x)$. It carries a uniform downward load $w_0 = 15\ \text{kN/m}$ across the entire span plus a vertical point load $P = 60\ \text{kN}$ at quarter-span ($x = 6\ \text{m}$). Determine (a) the support reactions $A_y$, $B_y$, and horizontal thrust $H$, and (b) the bending moment $M$, normal thrust $N$, and thrust-line eccentricity $e$ just to the right of $x = 6\ \text{m}$. *(Hibbeler pp. 381-387; Heyman pp. 12-16)*
>
> **Basis.** Pin supports at $A(0,0)$ and $B(24,0)$; internal crown hinge at $C(12,6)$ with $M_C = 0$.
>
> **Step 1: Global equilibrium for vertical reactions $A_y$ and $B_y$**
> $$\sum M_B = 0: \quad A_y(24\ \text{m}) - (15\ \text{kN/m})(24\ \text{m})(12\ \text{m}) - (60\ \text{kN})(18\ \text{m}) = 0$$
> $$A_y = \frac{4320 + 1080}{24} = 225.0\ \text{kN}$$
> $$\sum F_y = 0: \quad B_y = (15\ \text{kN/m})(24\ \text{m}) + 60\ \text{kN} - 225.0\ \text{kN} = 195.0\ \text{kN}$$
>
> **Step 2: Isolate right half $CB$ (no point load) and sum moments about crown hinge $C$**
> $$\sum M_C = 0: \quad B_y(12\ \text{m}) - H(6\ \text{m}) - (15\ \text{kN/m})(12\ \text{m})(6\ \text{m}) = 0$$
> $$H = \frac{(195.0\ \text{kN})(12\ \text{m}) - 1080\ \text{kN}\cdot\text{m}}{6\ \text{m}} = \frac{2340 - 1080}{6} = 210.0\ \text{kN}$$
>
> **Step 3: Bending moment and thrust-line elevation at $x = 6\ \text{m}$**
> $$y_{\text{arch}}(6) = \frac{1}{24}(6\ \text{m})(24 - 6\ \text{m}) = 4.500\ \text{m}$$
> $$M_{\text{beam}}(6) = (225.0\ \text{kN})(6\ \text{m}) - (15\ \text{kN/m})(6\ \text{m})(3\ \text{m}) = 1350 - 270 = 1080.0\ \text{kN}\cdot\text{m}$$
> $$M_{\text{arch}}(6) = M_{\text{beam}}(6) - H y_{\text{arch}}(6) = 1080.0 - (210.0\ \text{kN})(4.500\ \text{m}) = +135.0\ \text{kN}\cdot\text{m}$$
> $$y_{\text{thrust}}(6) = \frac{M_{\text{beam}}(6)}{H} = \frac{1080.0\ \text{kN}\cdot\text{m}}{210.0\ \text{kN}} = 5.143\ \text{m} \quad (\text{sits } 0.643\ \text{m}\text{ above centerline})$$
>
> **Step 4: Normal thrust $N$ and perpendicular eccentricity $e$ just right of $x = 6\ \text{m}$**
> $$\tan\phi = \left.\frac{dy}{dx}\right|_{x=6} = \frac{1}{24}(24 - 2(6)) = 0.500 \implies \phi = 26.57^\circ$$
> $$V_{\text{beam}}(6^+) = A_y - w_0(6\ \text{m}) - P = 225.0 - 90.0 - 60.0 = 75.0\ \text{kN}$$
> $$N(6^+) = H\cos\phi + V_{\text{beam}}(6^+)\sin\phi = 210.0\cos 26.57^\circ + 75.0\sin 26.57^\circ = 187.83 + 33.54 = 221.4\ \text{kN}$$
> $$e = \frac{M_{\text{arch}}(6)}{N(6^+)} = \frac{135.0\ \text{kN}\cdot\text{m}}{221.4\ \text{kN}} = 0.610\ \text{m}$$
>
> > [!success] Answer
> > $A_y = 225.0\ \text{kN}$, $B_y = 195.0\ \text{kN}$, $H = 210.0\ \text{kN}$; at $x = 6^+$, $M = 135.0\ \text{kN}\cdot\text{m}$, $N = 221.4\ \text{kN}$ (compression), and thrust-line eccentricity $e = 0.610\ \text{m}$ above the arch centerline.

### 2.3 Middle-third rule and Heyman's Safe Theorem

For a rectangular masonry voussoir of radial thickness $t$ and width $b$ carrying compressive thrust $N$ at eccentricity $e$, the combined normal stress across the joint is $\sigma = \frac{N}{bt}\left(1 \pm \frac{6e}{t}\right)$. Tensile stress develops on the far edge as soon as $|e| > t/6$. Nineteenth-century engineers therefore required the thrust line to stay inside the **middle-third kern** ($|e| \le t/6$) so no mortar joint would ever crack open *(Heyman pp. 19-30)*.

In 1966 and 1995 (*The Stone Skeleton*), Jacques Heyman showed that the middle-third rule is conservative rather than necessary for stability. A stone joint that opens slightly on one face becomes a **hinge** at the compressed edge; the arch does not collapse until **four alternating hinges** (extrados-intrados-extrados-intrados) turn the arch into a single-degree-of-freedom kinematic mechanism *(Heyman pp. 11-26)*.

Heyman's plastic limit-analysis framework rests on **three idealized stone assumptions**:
1. **Zero tensile strength:** stone blocks cannot resist tension, so joints hinge freely when the thrust line reaches an edge ($|e| = t/2$).
2. **Infinite compressive strength:** typical masonry stresses are far below stone crushing strength, so hinges form cleanly at the boundary without crushing failure.
3. **No sliding:** friction between stone blocks is high enough that failure occurs by hinge rotation rather than shear slip.

> [!info] Heyman's Safe Theorem (Lower-Bound Theorem for Masonry Arches)
> Under Heyman's three assumptions, if **any single statically admissible line of thrust** can be drawn in equilibrium with the external loads such that it lies **wholly within the thickness of the masonry ring** ($|e| \le t/2$ everywhere), then the arch is **guaranteed to be safe** against collapse. The engineer does not need to know the actual (statically indeterminate) thrust line to prove stability *(Heyman pp. 11-26)*.

Because a hingeless masonry arch is statically indeterminate, its actual horizontal thrust $H$ varies between two physical limits as the abutments move slightly *(Heyman pp. 19-30)*:
- **Minimum thrust ($H_{\min}$):** occurs when abutments spread slightly apart, forming a three-hinge state (crown extrados, two haunch intradoses) with the thrust line rising as steeply as the masonry permits.
- **Maximum thrust ($H_{\max}$):** occurs when abutments press inward, forming the reverse three-hinge state (crown intrados, two haunch extradoses) with the flattest possible thrust line.

For a **uniform semicircular masonry arch** of centerline radius $R$ and radial thickness $t$ carrying only its own weight, there is a famous **minimum thickness ratio $(t/R)_{\min}$** below which no thrust line can fit inside the ring (Couplet 1730; Milankovitch 1907; Heyman 1969, 1995):
- Couplet's 1730 estimate (assuming haunch hinges at $45^\circ$ from the crown): $t/R \approx 0.101$.
- Heyman's 1969/1995 analytical value (haunch hinge at $\beta = 58.83^\circ$): $t/R = 0.1060$.
- Exact radial-cut limit (Milankovitch 1907; Makris & Alexakis 2013, haunch hinge at $\beta = 54.48^\circ$): **$(t/R)_{\min} = 0.1075$**.

The **geometrical factor of safety** of a masonry arch is defined as $F_s = t / t_{\min}$, where $t_{\min}$ is the thinnest arch of the same centerline shape that can just contain a thrust line *(Heyman pp. 19-30)*.

When an asymmetric live load $P$ pushes an arch to collapse, **four alternating hinges** ($A, B, C, D$) divide the arch into three rigid blocks ($AB, BC, CD$). Applying the **Principle of Virtual Work** from [[Principle of Virtual Work and Stability]] ($\delta U = 0$) immediately yields the collapse load $P_{\text{coll}}$ without computing any internal reactions: locate the instantaneous center $I_2$ of the middle block $BC$ as the intersection of lines $AB$ and $DC$, express all virtual vertical displacements in terms of one virtual rotation $\delta\theta_1$, and set $\sum F_y \delta y = 0$.

> [!example] Worked Example 5. Masonry arch geometrical safety factor and 4-hinge virtual-work collapse load
> **(a)** A semicircular stone arch has centerline radius $R = 5.0\ \text{m}$ and radial thickness $t = 0.80\ \text{m}$. Determine its middle-third kern limit $e_{\text{kern}}$, its theoretical minimum self-supporting thickness $t_{\min}$ (using the exact radial-cut ratio $0.1075$), and its geometrical factor of safety $F_s$.
> **(b)** Under a downward point load $P$ applied at hinge $B$, a masonry arch develops a 4-hinge collapse mechanism with hinge coordinates $A(0, 0)$ (extrados), $B(3.0, 4.0)\ \text{m}$ (intrados), $C(6.0, 4.8)\ \text{m}$ (extrados), and $D(10.0, 0)\ \text{m}$ (intrados). The three rigid segments carry weights $W_1 = 80\ \text{kN}$ at $x_{G1} = 1.4\ \text{m}$, $W_2 = 120\ \text{kN}$ at $x_{G2} = 5.0\ \text{m}$, and $W_3 = 100\ \text{kN}$ at $x_{G3} = 8.2\ \text{m}$. Find the collapse load $P$ using the Principle of Virtual Work. *(Heyman pp. 21-28; Hibbeler pp. 585-594)*
>
> **Basis.** Heyman's three masonry assumptions (zero tension, rigid blocks, no sliding); positive $\delta\theta_1$ is clockwise rotation of $AB$ about $A$.
>
> **Step 1: Part (a): Middle-third kern and geometrical factor of safety**
> $$e_{\text{kern}} = \frac{t}{6} = \frac{0.80\ \text{m}}{6} = 0.1333\ \text{m} = 133.3\ \text{mm}$$
> $$t_{\min} = 0.1075\,R = (0.1075)(5.0\ \text{m}) = 0.5375\ \text{m}$$
> $$F_s = \frac{t}{t_{\min}} = \frac{0.80\ \text{m}}{0.5375\ \text{m}} = 1.49$$
>
> **Step 2: Part (b): Locate instantaneous center $I_2$ of middle segment $BC$**
> Line $AB$ passes through $(0,0)$ and $(3.0, 4.0)$: $y = \frac{4}{3}x$.
> Line $DC$ passes through $(10.0, 0)$ and $(6.0, 4.8)$: slope $= \frac{4.8 - 0}{6.0 - 10.0} = -1.2$, so $y = -1.2(x - 10)$.
> Intersecting lines $AB$ and $DC$:
> $$\frac{4}{3}x_I = -1.2(x_I - 10) \implies \frac{38}{15}x_I = 12 \implies x_I = \frac{90}{19} = 4.7368\ \text{m}, \quad y_I = \frac{4}{3}(4.7368) = 6.3158\ \text{m}$$
>
> **Step 3: Relate virtual rotations $\delta\theta_2$ (CCW of $BC$) and $\delta\theta_3$ (CW of $CD$) to $\delta\theta_1$**
> For $AB$ rotating CW by $\delta\theta_1$ about $A(0,0)$, hinge $B$ moves by $\delta x_B = +4.0\,\delta\theta_1$ and $\delta y_B = -3.0\,\delta\theta_1$.
> Matching $\delta x_B = (y_I - y_B)\,\delta\theta_2$:
> $$\delta\theta_2 = \frac{4.0\,\delta\theta_1}{6.3158 - 4.0} = 1.7273\,\delta\theta_1 \quad \left(\text{check: }\delta y_B = (3.0 - 4.7368)(1.7273\,\delta\theta_1) = -3.000\,\delta\theta_1\right)$$
> Hinge $C$ then moves upward by $\delta y_C = (x_C - x_I)\,\delta\theta_2 = (6.0 - 4.7368)(1.7273\,\delta\theta_1) = +2.1818\,\delta\theta_1$.
> Matching $CD$ rotating CW about $D(10,0)$, where $\delta y_C = (10.0 - 6.0)\,\delta\theta_3 = 4.0\,\delta\theta_3$:
> $$\delta\theta_3 = \frac{2.1818\,\delta\theta_1}{4.0} = 0.5455\,\delta\theta_1$$
>
> **Step 4: Compute virtual vertical displacements (positive upward) and apply $\delta U = 0$**
> $$\delta y_{G1} = -(1.4\ \text{m})\,\delta\theta_1, \qquad \delta y_P = -(3.0\ \text{m})\,\delta\theta_1$$
> $$\delta y_{G2} = (5.0 - 4.7368)(1.7273\,\delta\theta_1) = +0.4545\,\delta\theta_1$$
> $$\delta y_{G3} = (10.0 - 8.2)(0.5455\,\delta\theta_1) = +0.9818\,\delta\theta_1$$
> Setting total virtual work of all downward gravity forces to zero ($\sum (-F_{\text{down}})\,\delta y = 0$):
> $$-P(-3.0\,\delta\theta_1) - (80\ \text{kN})(-1.4\,\delta\theta_1) - (120\ \text{kN})(+0.4545\,\delta\theta_1) - (100\ \text{kN})(+0.9818\,\delta\theta_1) = 0$$
> $$3.0\,P + 112.0 - 54.55 - 98.18 = 0 \implies 3.0\,P = 40.73\ \text{kN} \implies P = 13.58\ \text{kN}$$
>
> > [!success] Answer
> > (a) Middle-third kern $e_{\text{kern}} = 133.3\ \text{mm}$, $t_{\min} = 0.5375\ \text{m}$, geometrical safety factor $F_s = 1.49$. (b) Four-hinge collapse load $P = 13.6\ \text{kN}$.

---

## 3. Tensegrity structures

### 3.1 Physical anatomy of a tensegrity structure

Picture a tall tower built from thin aluminum tubes and stainless-steel aircraft cables in which **no two metal tubes touch each other**. Every rigid tube appears to float in midair, held solely by taut wires meeting at its pin-jointed ends. That architecture, invented in sculpture by Kenneth Snelson (1948) and named **tensegrity** ("tensional integrity") by R. Buckminster Fuller, is used in deployable space antennas, lightweight stadium roofs (such as the Kurilpa Bridge in Brisbane), and compliant robotic limbs *(Motro pp. 18-32; Connelly & Back 1998, pp. 142-145)*.

> [!info] Tensegrity Structure (Class 1)
> A **Class 1 tensegrity structure** is a self-equilibrated pin-jointed framework composed of a **continuous network of tensioned cables** and a **discontinuous set of rigid compression struts** (no two struts share a node). Because every member is pin-jointed at its ends and loaded only at the nodes, all members are pure two-force members carrying axial tension or axial compression with zero bending moment *(Motro pp. 18-32; Connelly & Back 1998, pp. 142-145)*.

The engineering payoff is immediate: long compression members are prone to Euler buckling, whereas tension cables cannot buckle and can be made from ultra-high-strength wire at a fraction of the mass. Tensegrity structures concentrate compression into short, isolated struts and route the long load paths through tension cables.

### 3.2 Maxwell's rule extended by Calladine: mechanisms and states of self-stress

In introductory truss statics, a pin-jointed framework with $j$ joints and $b$ bars satisfies **Maxwell's rule** for statical and kinematic determinacy: $b = 2j - 3$ in 2D and $b = 3j - 6$ in 3D. Tensegrity structures routinely violate the classical reading of Maxwell's count: they can stand stiffly with **fewer** bars than expected, or possess internal **mechanisms** even when $b = 3j - 6$.

In 1978, C. R. Calladine resolved this paradox by analyzing the **equilibrium matrix $\mathbf{A}$** ($3j \times b$ in 3D, or $2j \times b$ in 2D) that maps member forces $\mathbf{t}$ to external nodal loads $\mathbf{f}$ via $\mathbf{A}\mathbf{t} = \mathbf{f}$. By the rank-nullity theorem of linear algebra *(Calladine 1978, pp. 161-166; Pellegrino & Calladine 1986, pp. 409-415)*:

- **Number of independent states of self-stress ($s$):** the nullity of $\mathbf{A}$, i.e., nonzero internal force vectors $\mathbf{t} \ne \mathbf{0}$ satisfying $\mathbf{A}\mathbf{t} = \mathbf{0}$ with zero external load:
  $$s = b - r, \qquad r = \text{rank}(\mathbf{A})$$
- **Number of independent internal mechanisms ($m$):** the nullity of the kinematic compatibility matrix $\mathbf{A}^T$ (which maps nodal displacements $\mathbf{d}$ to bar elongations $\mathbf{e} = \mathbf{A}^T\mathbf{d}$) after subtracting rigid-body motions ($3$ in 2D, $6$ in 3D):
  $$m = 3j - 6 - r \quad (\text{3D}), \qquad m = 2j - 3 - r \quad (\text{2D})$$

Subtracting $m$ from $s$ eliminates the matrix rank $r$ and yields **Calladine's extended Maxwell rule** *(Calladine 1978, pp. 161-172)*:

> [!info] Calladine's Extended Maxwell Rule
> For any pin-jointed bar-and-cable framework with $j$ joints and $b$ members, the difference between the number of independent states of self-stress ($s$) and the number of independent internal mechanisms ($m$) equals the Maxwell count *(Calladine 1978, pp. 161-166; Pellegrino & Calladine 1986, pp. 409-415)*.
>
> Formula: $b - 3j + 6 = s - m \quad (\text{3D}), \qquad b - 2j + 3 = s - m \quad (\text{2D})$
>
> Units: dimensionless integer counts.

A classical determinate truss has $s = 0$ and $m = 0$. A **tensegrity structure** must have at least one state of self-stress ($s \ge 1$) so its cables can be pulled taut against its struts, and most 3D tensegrities (such as the 3-strut prism) have **$s \ge 1$ and $m \ge 1$ simultaneously**, meaning $b - 3j + 6 = 0$ hides both an internal prestress mode and an infinitesimal mechanism *(Calladine 1978, pp. 161-172)*.

![[stat-e18-03-tensegrity-mechanics.webp|480]]
*Left: 2D Snelson X-module ($j = 4, b = 6, s = 1, m = 0$) showing perimeter tension cables $T_c$, diagonal compression struts $C_s = \sqrt{2}\,T_c$, and corner equilibrium at $N_3$. Right: 3D regular 3-strut tensegrity prism ($j = 6, b = 12, s = 1, m = 1$) at its mandatory equilibrium twist angle $\alpha = 30^\circ$.*

> [!example] Worked Example 6. Equilibrium count and self-stress state of a 2D Snelson X-module
> A planar square X-module of side length $a = 1.0\ \text{m}$ consists of $j = 4$ pin joints connected by $4$ perimeter cables (length $a$) and $2$ non-touching diagonal struts (length $a\sqrt{2}$). (a) Apply Calladine's 2D rule to verify $s$ and $m$. (b) If each perimeter cable is pretensioned to $T_c = 100\ \text{N}$, determine the compressive force $C_s$ in each diagonal strut and the force densities $q_c$ and $q_s$. *(Calladine 1978, pp. 162-165; Motro pp. 45-58)*
>
> **Basis.** Pin-jointed 2D assembly with zero external loads ($\mathbf{A}\mathbf{t} = \mathbf{0}$); tension positive, compression negative.
>
> **Step 1: Calladine's 2D count**
> $$b - 2j + 3 = 6 - 2(4) + 3 = 1 = s - m$$
> Because the four vertices form a rigid square in 2D with no internal deformation modes without stretching a member, $\text{rank}(\mathbf{A}) = 5$, giving:
> $$s = b - r = 6 - 5 = 1, \qquad m = 2j - 3 - r = 8 - 3 - 5 = 0$$
> (The module has $1$ self-stress state and $0$ in-plane mechanisms.)
>
> **Step 2: Nodal equilibrium at corner $N_3(a, a)$**
> Two perpendicular cables pull along $-x$ and $-y$ with tension $T_c = 100\ \text{N}$, balanced by the diagonal strut pushing along $+45^\circ$ with compression $C_s$:
> $$\sum F_x = 0: \quad -T_c + C_s\cos 45^\circ = 0 \implies C_s = \frac{T_c}{\cos 45^\circ} = \sqrt{2}(100\ \text{N}) = 141.4\ \text{N}$$
> Checking $\sum F_y = 0$: $-100 + 141.4\sin 45^\circ = 0$.
>
> **Step 3: Force densities $q = t/L$**
> $$q_c = \frac{+T_c}{a} = \frac{+100\ \text{N}}{1.0\ \text{m}} = +100.0\ \text{N/m}$$
> $$q_s = \frac{-C_s}{a\sqrt{2}} = \frac{-100\sqrt{2}\ \text{N}}{(1.0\ \text{m})\sqrt{2}} = -100.0\ \text{N/m} = -q_c$$
>
> > [!success] Answer
> > $s = 1$, $m = 0$; strut compression $C_s = 141.4\ \text{N}$ ($t_s = -141.4\ \text{N}$); force densities $q_c = +100\ \text{N/m}$ and $q_s = -100\ \text{N/m}$.

### 3.3 Force density method and the 3-strut tensegrity prism

Solving 3D nodal equilibrium $\sum_j t_{ij}\frac{\mathbf{p}_i - \mathbf{p}_j}{L_{ij}} = \mathbf{0}$ directly is nonlinear because $L_{ij} = \|\mathbf{p}_i - \mathbf{p}_j\|$ depends on the unknown node positions. In 1974, H. J. Schek introduced the **force density** $q_k = t_k / L_k$ (force per unit length, positive for tension cables, negative for compression struts), turning equilibrium at every node $i$ into a **purely linear vector sum** *(Motro pp. 78-92; Connelly & Back 1998, pp. 145-149)*:

$$\sum_{j \in \mathcal{N}(i)} q_{ij}(\mathbf{p}_i - \mathbf{p}_j) = \mathbf{0} \iff \mathbf{\Omega}\mathbf{X} = \mathbf{0}$$

Here $\mathbf{\Omega}$ is the symmetric $j \times j$ **stress matrix** (or force-density matrix) with off-diagonal entries $\Omega_{ij} = -q_{ij}$ and diagonal entries $\Omega_{ii} = \sum_j q_{ij}$, and $\mathbf{X}$ is the $j \times 3$ matrix of nodal coordinates.

Apply this equation to the canonical 3D tensegrity: a **regular $n$-strut tensegrity prism** ($n \ge 3$) formed by two parallel regular $n$-gons of circumradius $R$ separated by height $h$, rotated relative to each other by a **twist angle $\alpha$** *(Motro pp. 48-60; Connelly & Back 1998, pp. 145-148)*. Each bottom node $B_k$ connects to two adjacent bottom horizontal cables ($q_h$), one vertical/side cable ($q_v$) running to $T_k$, and one compression strut ($q_s < 0$) running to $T_{k+1}$:

1. **Vertical ($z$) equilibrium at any bottom node $B_k$:** Horizontal cables lie in $z = 0$ and contribute zero vertical force, so the side cable and strut must cancel directly:
   $$q_v(0 - h) + q_s(0 - h) = 0 \implies q_s = -q_v$$
2. **Horizontal ($x, y$) tangential and radial equilibrium:** Projecting the forces onto the tangent and radial directions of the circumcircle fixes both the **equilibrium twist angle $\alpha$** and the exact **force-density ratio** *(Motro pp. 48-60)*:
   $$\alpha = \frac{\pi}{2} - \frac{\pi}{n}, \qquad \frac{q_v}{q_h} = 2\sin\left(\frac{\pi}{n}\right), \qquad \frac{q_s}{q_h} = -2\sin\left(\frac{\pi}{n}\right)$$

For the classic **3-strut tensegrity prism ($n = 3$)**, these two formulas give $\alpha = \frac{\pi}{2} - \frac{\pi}{3} = \frac{\pi}{6} = 30^\circ$ and $q_v / q_h = 2\sin 60^\circ = \sqrt{3}$, $q_s / q_h = -\sqrt{3}$, independent of radius $R$ and height $h$! At any twist angle other than $30^\circ$, no nonzero self-stress state exists and the prism collapses.

> [!tip] Quick fact
> - For any regular $n$-strut tensegrity prism, equilibrium forces the unique twist angle $\alpha = 90^\circ - \frac{180^\circ}{n}$ ($30^\circ$ for $n = 3$, $45^\circ$ for $n = 4$, $60^\circ$ for $n = 6$).
> - The force-density ratios depend strictly on $n$ ($q_v = -q_s = 2q_h\sin(\pi/n)$) and are completely independent of prism height $h$ or radius $R$.

> [!example] Worked Example 7. Complete equilibrium solution of a 3D 3-strut tensegrity prism
> A regular 3-strut tensegrity prism has circumradius $R = 0.50\ \text{m}$ and height $h = 1.00\ \text{m}$. (a) Check its Calladine count ($j, b, s, m$) and state its equilibrium twist angle $\alpha$. (b) If the horizontal triangle cables carry a prestress tension of $T_h = 200\ \text{N}$, compute all member lengths ($L_h, L_v, L_s$), force densities ($q_h, q_v, q_s$), vertical cable tension $T_v$, and strut compression $C_s$. *(Motro pp. 48-60; Connelly & Back 1998, pp. 145-148)*
>
> **Basis.** Regular $n = 3$ prism with $j = 6$ nodes and $b = 12$ members ($6$ horizontal cables, $3$ side cables, $3$ struts).
>
> **Step 1: Calladine's 3D count and twist angle**
> $$b - 3j + 6 = 12 - 3(6) + 6 = 0 = s - m$$
> At the unique equilibrium twist angle $\alpha = \frac{\pi}{2} - \frac{\pi}{3} = 30^\circ$, the equilibrium matrix drops rank by $1$ ($\text{rank}(\mathbf{A}) = 11$), yielding **$s = 1$** state of self-stress and **$m = 1$** internal twist-height mechanism.
>
> **Step 2: Member lengths from 3D geometry**
> - Horizontal equilateral-triangle cable ($120^\circ$ central angle):
>   $$L_h = 2R\sin\left(\frac{\pi}{3}\right) = \sqrt{3}(0.50\ \text{m}) = 0.8660\ \text{m}$$
> - Vertical/side cable ($B_k$ to $T_k$, horizontal angle separation $\alpha = 30^\circ$):
>   $$L_v = \sqrt{h^2 + \left(2R\sin\frac{30^\circ}{2}\right)^2} = \sqrt{(1.00\ \text{m})^2 + \left(2(0.50\ \text{m})\sin 15^\circ\right)^2} = \sqrt{1.00 + 0.06699} = 1.0330\ \text{m}$$
> - Compression strut ($B_k$ to $T_{k+1}$, horizontal angle separation $120^\circ + 30^\circ = 150^\circ$):
>   $$L_s = \sqrt{h^2 + \left(2R\sin\frac{150^\circ}{2}\right)^2} = \sqrt{(1.00\ \text{m})^2 + \left(2(0.50\ \text{m})\sin 75^\circ\right)^2} = \sqrt{1.00 + 0.93301} = 1.3903\ \text{m}$$
>
> **Step 3: Force densities and member forces**
> $$q_h = \frac{T_h}{L_h} = \frac{200\ \text{N}}{0.8660\ \text{m}} = 230.94\ \text{N/m}$$
> $$q_v = \sqrt{3}\,q_h = \sqrt{3}(230.94\ \text{N/m}) = 400.0\ \text{N/m}, \qquad q_s = -q_v = -400.0\ \text{N/m}$$
> $$T_v = q_v L_v = (400.0\ \text{N/m})(1.0330\ \text{m}) = 413.2\ \text{N}$$
> $$C_s = |q_s| L_s = (400.0\ \text{N/m})(1.3903\ \text{m}) = 556.1\ \text{N} \quad (t_s = -556.1\ \text{N})$$
>
> > [!success] Answer
> > $s = 1$, $m = 1$, $\alpha = 30^\circ$; lengths $L_h = 0.866\ \text{m}$, $L_v = 1.033\ \text{m}$, $L_s = 1.390\ \text{m}$; force densities $q_h = 230.9\ \text{N/m}$, $q_v = +400.0\ \text{N/m}$, $q_s = -400.0\ \text{N/m}$; forces $T_v = 413.2\ \text{N}$ (tension) and $C_s = 556.1\ \text{N}$ (compression).

### 3.4 Prestress stability and geometric stiffness via virtual work

Worked Example 7 left an obvious puzzle: the 3-strut tensegrity prism has an internal mechanism ($m = 1$), so an un-tensioned model with floppy string would twist and collapse under a fingertip. Why does tightening the cables make the prism feel rigid?

The answer is the multi-DOF generalization of the second-derivative stability test ($d^2V/dq^2 > 0$) from [[Principle of Virtual Work and Stability]] (§4.2). Expanding the total elastic potential energy $V(\mathbf{u})$ of a prestressed bar-cable network to second order around equilibrium ($\nabla V = \mathbf{A}\mathbf{t} = \mathbf{0}$) produces the **tangent stiffness matrix $\mathbf{K}_T$** *(Pellegrino & Calladine 1986, pp. 416-424; Connelly & Back 1998, pp. 146-150)*:

$$\delta^2 V = \frac{1}{2}\,\mathbf{u}^T \mathbf{K}_T \mathbf{u} = \frac{1}{2}\,\mathbf{u}^T \bigl(\mathbf{K}_E + \mathbf{K}_G\bigr)\mathbf{u}$$

- **Material (elastic) stiffness matrix $\mathbf{K}_E = \mathbf{A}\,\text{diag}(EA_k/L_k)\,\mathbf{A}^T$:** resists any displacement that stretches or compresses members to first order. Along an internal mechanism mode $\mathbf{m}$ (where $\mathbf{A}^T\mathbf{m} = \mathbf{0}$), first-order member elongation is zero, so **$\mathbf{m}^T \mathbf{K}_E \mathbf{m} = 0$**.
- **Geometric (prestress) stiffness matrix $\mathbf{K}_G = \mathbf{\Omega} \otimes \mathbf{I}_3$:** resists rotation of pre-tensioned members out of their equilibrium line. Along any displacement vector $\mathbf{u}$, its quadratic form is:
  $$\mathbf{u}^T \mathbf{K}_G \mathbf{u} = \sum_{k=1}^{b} q_k \|\Delta \mathbf{u}_k\|^2$$
  where $\Delta \mathbf{u}_k = \mathbf{u}_i - \mathbf{u}_j$ is the relative nodal displacement of member $k$.

> [!info] Prestress Stability and Superstability (Connelly)
> A tensegrity structure with internal mechanisms ($m \ge 1$) is **prestress stable** if its geometric stiffness is strictly positive along every nontrivial internal mechanism ($\mathbf{m}^T \mathbf{K}_G \mathbf{m} > 0$), which guarantees $\delta^2 V > 0$ even though $\mathbf{K}_E$ vanishes on $\mathbf{m}$. If the stress matrix $\mathbf{\Omega}$ itself is **positive semidefinite** ($\mathbf{\Omega} \succeq 0$) with nullity $d + 1$ ($4$ in 3D for translations and affine motions) and no nonzero affine flexes exist, the structure is **superstable**: it remains globally stable regardless of member material stiffness $EA$ or prestress scaling *(Connelly & Back 1998, pp. 146-151)*.

Notice the physical meaning of $\mathbf{m}^T \mathbf{K}_G \mathbf{m} > 0$: as the mechanism tries to move, the tension cables ($q_k > 0$) rotate into a configuration that generates restoring **product forces** faster than the compressed struts ($q_k < 0$) generate destabilizing forces. Doubling the prestress level doubles $\mathbf{K}_G$ and halves the deflection along the mechanism mode.

> [!example] Worked Example 8. Geometric stiffness and prestress stability check
> **(a)** Two collinear cables of length $L = 2.0\ \text{m}$ each and axial rigidity $EA = 1.0 \times 10^6\ \text{N}$ meet at a central node $B$ and are pretensioned to $T_0 = 500\ \text{N}$. Determine the transverse elastic stiffness $K_E$, transverse geometric stiffness $K_G$, and small transverse deflection $\delta_y$ at $B$ under a transverse load $F = 25\ \text{N}$.
> **(b)** For the 3-strut tensegrity prism of Worked Example 7 ($q_h = 230.94\ \text{N/m}$, $q_v = +400.0\ \text{N/m}$, $q_s = -400.0\ \text{N/m}$), verify prestress stability and superstability from the eigenvalues of its $6 \times 6$ stress matrix $\mathbf{\Omega}$ and reduced geometric stiffness $\mathbf{M}^T \mathbf{K}_G \mathbf{M}$. *(Pellegrino & Calladine 1986, pp. 416-424; Connelly & Back 1998, pp. 146-150)*
>
> **Basis.** Small-displacement stability via second variation of potential energy $\delta^2 V = \frac{1}{2}\mathbf{u}^T(\mathbf{K}_E + \mathbf{K}_G)\mathbf{u}$.
>
> **Step 1: Part (a): Transverse stiffness of a pre-tensioned two-cable assembly**
> A transverse displacement $\delta_y$ at $B$ is perpendicular to both horizontal cables, so it produces zero first-order elongation ($\mathbf{A}^T \mathbf{m} = 0$):
> $$K_E = 0\ \text{N/m}$$
> Each cable rotates through angle $\phi \approx \delta_y / L$, generating a vertical restoring component $T_0\sin\phi \approx (T_0/L)\,\delta_y = q_0\,\delta_y$. Summing both cables:
> $$K_G = 2 q_0 = \frac{2 T_0}{L} = \frac{2(500\ \text{N})}{2.0\ \text{m}} = 500.0\ \text{N/m}$$
> $$\delta_y = \frac{F}{K_E + K_G} = \frac{25\ \text{N}}{0 + 500.0\ \text{N/m}} = 0.050\ \text{m} = 50.0\ \text{mm}$$
> (Notice that $EA = 10^6\ \text{N}$ drops out completely for first-order transverse stiffness.)
>
> **Step 2: Part (b): Stress matrix $\mathbf{\Omega}$ and mechanism stiffness of the 3-strut prism**
> Assembling $\Omega_{ii} = \sum_j q_{ij} = 2q_h + q_v + q_s = 2(230.94) + 400.0 - 400.0 = 461.88\ \text{N/m}$ on every diagonal entry and $\Omega_{ij} = -q_{ij}$ off-diagonal, the $6$ eigenvalues of $\mathbf{\Omega}$ are:
> $$\lambda(\mathbf{\Omega}) = \{0,\; 0,\; 0,\; 0,\; 1385.64,\; 1385.64\}\ \text{N/m}$$
> Because $\mathbf{\Omega}$ has four zero eigenvalues (exact nullity $d + 1 = 4$ in 3D) and two strictly positive eigenvalues ($+1385.64\ \text{N/m}$), $\mathbf{\Omega} \succeq 0$ and the prism is **superstable**.
> Projecting $\mathbf{K}_G = \mathbf{\Omega} \otimes \mathbf{I}_3$ onto the $7$-dimensional nullspace of $\mathbf{A}^T$ ($6$ rigid-body modes plus $1$ internal mechanism $\mathbf{m}$) yields eigenvalues $\{0, 0, 0, 0, 0, 0, +1304.13\}\ \text{N/m}$. Because $\mathbf{m}^T \mathbf{K}_G \mathbf{m} = +1304.1\ \text{N/m} > 0$, the unique internal mechanism is strictly stiffened by prestress.
>
> > [!success] Answer
> > (a) $K_E = 0$, $K_G = 500\ \text{N/m}$, transverse deflection $\delta_y = 50.0\ \text{mm}$. (b) $\mathbf{\Omega}$ is positive semidefinite with nonzero eigenvalues $+1385.6\ \text{N/m}$ (superstable), and the internal mechanism has positive geometric stiffness $+1304.1\ \text{N/m}$ (prestress stable).

---

## 4. Self-checks

> [!question]- 1. How do you know without solving a transcendental equation whether an asymmetric catenary's lowest point lies inside the span or on its virtual extension?
> > [!success]- Answer
> > Compute $\Delta h_{\text{crit}} = c\bigl[\cosh(L/c) - 1\bigr]$ using $c = H/w$. If the given elevation difference $\Delta h < \Delta h_{\text{crit}}$, the lowest point lies inside the span ($x_1 + x_2 = L$). If $\Delta h > \Delta h_{\text{crit}}$, the cable slopes upward monotonically and the lowest point sits outside the physical span on the extension past the lower support.

> [!question]- 2. When a heavy hanging cable stretches elastically by $28\ \text{mm}$, why does its midspan sag typically increase by more than $28\ \text{mm}$?
> > [!success]- Answer
> > Because the cable is shallow near midspan, small changes in arc length convert into larger vertical deflections ($d \approx \sqrt{\frac{3L(S-L)}{8}}$, so $\delta d / \delta S \approx \frac{3L}{16d} > 1$ whenever $L/d > 5.33$). In Worked Example 2 ($L/d \approx 8$), a $27.7\ \text{mm}$ elastic stretch produces a $44.1\ \text{mm}$ sag increase.

> [!question]- 3. Why does a catenary of uniform strength have a finite maximum theoretical span $L_{\max} = \pi\sigma_0/(\rho g)$ even though you can make the cable arbitrarily thick at the towers?
> > [!success]- Answer
> > Thickening the cable near the supports adds both load capacity and extra self-weight in exact proportion to $\sigma_0/(\rho g)$. The required cross-sectional area grows as $A(x) = A_0\sec(x/a)$, which diverges to infinity as $x \to \frac{\pi}{2}a$. That asymptote keeps the total span strictly below $\pi a$.

> [!question]- 4. A hanging chain and an inverted arch have the exact same centerline geometry, yet the chain is stable while a thin arch collapses immediately. Explain this using potential energy.
> > [!success]- Answer
> > Both satisfy $\delta V_g = 0$, but inverting the curve flips the sign of the second variation. The hanging chain minimizes gravitational potential energy ($\delta^2 V_g > 0$, stable), whereas an infinitely thin inverted arch maximizes gravitational potential energy ($\delta^2 V_g < 0$, unstable). A real masonry arch stays stable only because its finite thickness $t$ accommodates shifts in the thrust line.

> [!question]- 5. Under Heyman's Safe Theorem, if an engineer draws a valid thrust line that touches the outer boundary ($|e| = t/2$) at two points, has the masonry arch collapsed?
> > [!success]- Answer
> > No. Two hinges (or even three hinges, as in a three-hinged arch) still leave a statically determinate, stable structure. Under Heyman's no-sliding assumptions, a masonry arch only forms a collapse mechanism when **four** alternating hinges (extrados-intrados-extrados-intrados) develop.

> [!question]- 6. A 3D pin-jointed structure has $j = 6$ joints and $b = 12$ members, so $b = 3j - 6$. Why is it wrong to conclude automatically that the structure is statically determinate and stiff?
> > [!success]- Answer
> > Calladine's extended Maxwell rule states $b - 3j + 6 = s - m$. Getting $0$ only tells you $s = m$, not $s = m = 0$. The 3-strut tensegrity prism has $j = 6, b = 12$ with $s = 1$ state of self-stress and $m = 1$ internal mechanism simultaneously.

> [!question]- 7. If you double the Young's modulus $E$ of the cables in a 3-strut tensegrity prism while keeping the prestress $T_h$ fixed, what happens to its first-order stiffness against the internal twist mechanism?
> > [!success]- Answer
> > It does not change at all. Along an internal mechanism $\mathbf{m}$, $\mathbf{A}^T\mathbf{m} = \mathbf{0}$, so elastic stiffness $\mathbf{m}^T\mathbf{K}_E\mathbf{m} = 0$. First-order resistance to the mechanism comes solely from geometric stiffness $\mathbf{m}^T\mathbf{K}_G\mathbf{m}$, which scales linearly with the prestress $T_h$ and stays independent of $EA$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Asymmetric or elastic catenary cable
- **Spot it:** Supports at different elevations ($\Delta h \ne 0$) with $w$ per unit length, or elastic rigidity $EA$ and unstretched length $L_0$ given.
- **3-Minute Steps:**
  1. Compute $c = H/w$ and check $\Delta h_{\text{crit}} = c[\cosh(L/c) - 1]$ to see whether the lowest point is interior ($\Delta h < \Delta h_{\text{crit}}$) or exterior.
  2. For asymmetric inextensible cables, solve $c[\cosh((L-x_1)/c) - \cosh(x_1/c)] = \Delta h$ for $x_1$, then compute $y_i = c\cosh(x_i/c)$, $T_i = wy_i$, and $S = s_1 \pm s_2$.
  3. For elastic cables, add the Hookean term $Hs_0/(EA)$ to the horizontal equation and $w_0 s_0^2/(2EA)$ to the sag equation.
- **Traps & conventions:** Never plug $L/2$ into an asymmetric catenary; always verify whether $S = s_1 + s_2$ (interior lowest point) or $S = s_B - s_A$ (exterior lowest point).
- **Sanity check:** $T_{\max}$ always occurs at the higher support, and $T_A\sin\theta_A + T_B\sin\theta_B$ must equal total weight $wS$ (with sign reversal if exterior).

### Pattern 2: Three-hinged arch thrust and eccentricity
- **Spot it:** Arch with two pin supports ($A, B$) and a crown hinge ($C$) under distributed and point loads.
- **3-Minute Steps:**
  1. Find vertical reactions $A_y, B_y$ from global $\sum M_B = 0$ and $\sum F_y = 0$ (same as a simple beam when supports are level).
  2. Cut at the crown hinge $C$, isolate the simpler half, and solve $H = M_{\text{beam}}(x_C)/f$.
  3. At any target section $x$, compute $M_{\text{arch}} = M_{\text{beam}} - H y(x)$, slope $\phi = \tan^{-1}(dy/dx)$, $N = H\cos\phi + V_{\text{beam}}\sin\phi$, and eccentricity $e = M_{\text{arch}}/N$.
- **Traps & conventions:** Keep $M_{\text{beam}}$ positive for sagging; a positive $M_{\text{arch}}$ means the thrust line lies above the arch centerline ($y_{\text{thrust}} = M_{\text{beam}}/H > y_{\text{arch}}$).
- **Sanity check:** Under uniform load alone on a parabolic arch, $M_{\text{arch}}$ must reduce to zero everywhere.

### Pattern 3: Masonry arch kern check and 4-hinge virtual work
- **Spot it:** Stone/masonry arch with radial thickness $t$, middle-third check, minimum thickness $t/R$, or 4-hinge collapse load $P$.
- **3-Minute Steps:**
  1. Compare $|e|$ against $t/6$ (no-tension middle-third kern) and $t/2$ (Heyman edge hinge); for semicircular arches under self-weight, check $F_s = t/(0.1075 R)$.
  2. For 4-hinge collapse, intersect lines $AB$ and $DC$ to locate instantaneous center $I_2$ of block $BC$.
  3. Express $\delta\theta_2$ and $\delta\theta_3$ in terms of $\delta\theta_1$, compute vertical displacements $\delta y_i$ of every load and segment centroid, and solve $\sum (-F_{\text{down}})\,\delta y_i = 0$ for $P$.
- **Traps & conventions:** Hinge locations alternate strictly (extrados-intrados-extrados-intrados). Watch the sign of $\delta y_{G2}$: points to the left of $x_I$ move opposite to points to the right of $x_I$.
- **Sanity check:** If $P \le 0$, the arch cannot support its own self-weight for that hinge geometry.

### Pattern 4: Calladine count and tensegrity force-density equilibrium
- **Spot it:** Pin-jointed cable-strut assembly with $j$ joints, $b$ members, twist angle $\alpha$, or prestress stiffness $K_G$.
- **3-Minute Steps:**
  1. Compute $s - m = b - 3j + 6$ (3D) or $b - 2j + 3$ (2D).
  2. For a regular $n$-strut prism, set $\alpha = \frac{\pi}{2} - \frac{\pi}{n}$, $q_h = T_h/L_h$, and $q_v = -q_s = 2q_h\sin(\pi/n)$.
  3. Multiply each force density $q_k$ by its geometric length $L_k$ to recover member forces $t_k = q_k L_k$.
- **Traps & conventions:** Keep $q_k > 0$ for tension cables and $q_k < 0$ for compression struts; never confuse force density $q$ ($\text{N/m}$) with member force $t$ ($\text{N}$).
- **Sanity check:** At every node, the vector sum $\sum q_{ij}(\mathbf{p}_i - \mathbf{p}_j)$ must equal $\mathbf{0}$, and in a prism vertical equilibrium always requires $q_s = -q_v$.

---

## Appendix A. Formula sheet

| Category | Formula | Symbols and Units |
|---|---|---|
| Asymmetric catenary criterion | $\Delta h_{\text{crit}} = c\bigl[\cosh(L/c) - 1\bigr], \quad c = H/w$ | $c, L, \Delta h$ ($\text{m}$); $H$ ($\text{N}$); $w$ ($\text{N/m}$) |
| Asymmetric height difference | $\Delta h = c\bigl[\cosh(x_2/c) - \cosh(x_1/c)\bigr]$ | $x_1 + x_2 = L$ (interior) or $x_B - x_A = L$ (exterior) |
| Elastic catenary (Irvine) | $x(s_0) = \dfrac{Hs_0}{EA} + \dfrac{H}{w_0}\sinh^{-1}\!\left(\dfrac{w_0 s_0}{H}\right)$ | $s_0$ unstretched arc ($\text{m}$); $EA$ ($\text{N}$) |
| Elastic catenary sag | $z(s_0) = \dfrac{w_0 s_0^2}{2EA} + \dfrac{H}{w_0}\!\left[\sqrt{1 + (w_0 s_0/H)^2} - 1\right]$ | $z$ rise above lowest point ($\text{m}$) |
| Irvine's cable parameter | $\lambda^2 = \left(\dfrac{w_0 L}{H}\right)^2 \dfrac{L}{(H/EA)L_e}, \quad L_e \approx L\bigl[1 + 8(d/L)^2\bigr]$ | $\lambda^2$ dimensionless |
| Catenary of uniform strength | $y = -a\ln\cos\!\left(\dfrac{x}{a}\right), \; A(x) = A_0\sec\!\left(\dfrac{x}{a}\right), \; L_{\max} = \pi a$ | $a = \sigma_0/(\rho g)$ ($\text{m}$); $\theta = x/a$ ($\text{rad}$) |
| Arch thrust line and moment | $y_{\text{thrust}}(x) = \dfrac{M_{\text{beam}}(x)}{H}, \quad M_{\text{arch}}(x) = M_{\text{beam}}(x) - H y_{\text{arch}}(x)$ | $M$ ($\text{kN}\cdot\text{m}$); $H$ ($\text{kN}$); $y$ ($\text{m}$) |
| Arch normal force and shear | $N = H\cos\phi + V_{\text{beam}}\sin\phi, \quad V = V_{\text{beam}}\cos\phi - H\sin\phi$ | $\phi = \tan^{-1}(dy/dx)$; $N > 0$ compression |
| Masonry kern and min thickness | $|e| = |M/N| \le t/6 \text{ (kern)}; \quad (t/R)_{\min} = 0.1075 \text{ (semicircular)}$ | $t$ thickness ($\text{m}$); $R$ radius ($\text{m}$); $F_s = t/t_{\min}$ |
| Calladine's extended Maxwell rule | $b - 3j + 6 = s - m \text{ (3D)}; \quad b - 2j + 3 = s - m \text{ (2D)}$ | $j$ joints, $b$ members, $s$ self-stress, $m$ mechanisms |
| Force density equilibrium | $q_k = t_k / L_k, \quad \sum_j q_{ij}(\mathbf{p}_i - \mathbf{p}_j) = \mathbf{0}, \quad \mathbf{\Omega}\mathbf{X} = \mathbf{0}$ | $q_k$ ($\text{N/m}$), positive tension, negative compression |
| Regular $n$-strut prism | $\alpha = \dfrac{\pi}{2} - \dfrac{\pi}{n}, \quad q_v = -q_s = 2q_h\sin\!\left(\dfrac{\pi}{n}\right)$ | $\alpha$ twist angle ($\text{rad}$); $n \ge 3$ |
| Tangent & geometric stiffness | $\mathbf{K}_T = \mathbf{K}_E + \mathbf{K}_G, \quad \mathbf{K}_G = \mathbf{\Omega} \otimes \mathbf{I}_3, \quad \mathbf{m}^T\mathbf{K}_G\mathbf{m} = \sum_k q_k\|\Delta\mathbf{m}_k\|^2 > 0$ | $\mathbf{K}_T, \mathbf{K}_E, \mathbf{K}_G$ ($\text{N/m}$) |

---

## Appendix B. Board traps

1. **Assuming the lowest point always lies inside an asymmetric span:** If $\Delta h > c[\cosh(L/c) - 1]$, the lowest point is outside the physical span and $S = s_B - s_A$, not $s_1 + s_2$.
2. **Using deformed weight $w$ instead of unstretched weight $w_0$ in Irvine's elastic catenary:** Irvine's closed-form equations integrate along unstretched arc length $s_0$ using $w_0$, because total material weight $w_0\,ds_0$ stays conserved during stretch.
3. **Equating elastic elongation $\Delta L$ with sag increase $\Delta d$:** Shallow cables amplify length changes vertically; a $28\ \text{mm}$ stretch can raise midspan sag by $44\ \text{mm}$ or more.
4. **Treating the catenary of uniform strength as unlimited in span:** Unlike $y = c\cosh(x/c)$, $y = -a\ln\cos(x/a)$ has vertical asymptotes at $x = \pm \pi a/2$. This geometry sets a strict theoretical ceiling $L_{\max} = \pi\sigma_0/(\rho g)$.
5. **Forgetting radians in $\theta = x/a$:** In the uniform-strength catenary, $x/a$ is in **radians**, so convert to degrees only at the end.
6. **Confusing the middle-third rule ($|e| \le t/6$) with collapse ($|e| = t/2$):** Leaving the middle third opens a hairline crack on the tension face, but collapse does not occur until the thrust line reaches the boundary at four alternating hinges.
7. **Assuming an inverted catenary is automatically stable:** An infinitely thin arch sits at a maximum of gravitational potential energy ($\delta^2 V_g < 0$). Finite thickness $t$ is what grants stability against live loads.
8. **Using vertical gap $y_{\text{thrust}} - y_{\text{arch}}$ directly as normal eccentricity $e$:** Normal eccentricity perpendicular to the arch cross section is $e = M_{\text{arch}}/N = (y_{\text{thrust}} - y_{\text{arch}})\frac{H}{N}$, which differs from the vertical gap whenever $\phi \ne 0$.
9. **Wrong sign on middle-block virtual displacement $\delta y_{G2}$:** In a 4-hinge mechanism, check whether $x_{G2}$ lies to the left or right of the instantaneous center $x_I$; crossing $x_I$ flips the vertical motion from downward to upward.
10. **Misreading $b - 3j + 6 = 0$ as "zero mechanisms":** Calladine's rule only fixes $s - m = 0$; a 3-strut tensegrity prism has $b = 3j - 6$ yet possesses both $s = 1$ and $m = 1$.
11. **Mixing up force density $q$ and member force $t$:** In a regular 3-strut prism, $q_s = -q_v$, but the strut force $C_s = |q_s|L_s$ is larger than the side cable tension $T_v = q_v L_v$ because the strut is longer ($L_s > L_v$).
12. **Expecting stiffer cables ($EA$) to stiffen a tensegrity mechanism:** First-order resistance along an internal mechanism $\mathbf{m}$ depends strictly on geometric stiffness $\mathbf{K}_G$ (proportional to prestress $T_0$), because $\mathbf{m}^T\mathbf{K}_E\mathbf{m} = 0$.

---

## Appendix C. Source index

### Authoritative references

| Reference | Chapters / Sections Used | Pack Sections |
|---|---|---|
| H. M. Irvine, *Cable Structures* (MIT Press, 1981) | Ch. 1 (Static Response of Single Cables: inextensible and elastic catenary), Ch. 2 (Linear Theory & parameter $\lambda^2$) | §1.1, §1.2, §1.3, Worked Examples 1-2 |
| D. Gilbert, *Phil. Trans. R. Soc.* (1826); H. Lamb, *Statics* | Catenary of uniform strength ($y = -a\ln\cos(x/a)$) | §1.4, Worked Example 3 |
| R. C. Hibbeler, *Engineering Mechanics: Statics* (14th ed., 2016) | Ch. 7 (§7.4 Cables, three-hinged arches), Ch. 11 (Virtual work & potential energy stability) | §1.1, §1.2, §2.2, §2.3, Worked Examples 1, 4, 5 |
| J. Heyman, *The Stone Skeleton* (Cambridge Univ. Press, 1995) | Ch. 1 (Hooke's inversion, masonry assumptions), Ch. 2 (Safe Theorem, middle-third rule, $H_{\min}/H_{\max}$, minimum thickness, 4-hinge collapse) | §2.1, §2.2, §2.3, Worked Examples 4-5 |
| N. Makris & H. Alexakis, *Arch. Appl. Mech.* (2013); M. Milankovitch (1907) | Exact radial-cut minimum thickness of semicircular masonry arch ($t/R = 0.1075$ at $\beta = 54.48^\circ$) | §2.3, Worked Example 5 |
| C. R. Calladine, *Int. J. Solids Struct.* 14 (1978), 161-172 | Extended Maxwell rule ($b - 3j + 6 = s - m$) and tensegrity self-stress/mechanisms | §3.2, Worked Examples 6-7 |
| S. Pellegrino & C. R. Calladine, *Int. J. Solids Struct.* 22 (1986), 409-428 | Matrix analysis of equilibrium matrix $\mathbf{A}$, compatibility $\mathbf{A}^T$, and prestress stabilization | §3.2, §3.4, Worked Example 8 |
| R. Connelly & A. Back, *American Scientist* 86(2) (1998), 142-151 | Stress matrix $\mathbf{\Omega}$, prestress stability, and superstability criteria | §3.1, §3.3, §3.4, Worked Examples 7-8 |
| R. Motro, *Tensegrity: Structural Systems for the Future* (2003) | Ch. 2-4 (Class 1 tensegrity anatomy, force density method, regular $n$-strut prism twist $\alpha = \pi/2 - \pi/n$) | §3.1, §3.3, Worked Examples 6-7 |

### Figure index

| Figure File | Embedded In | Description and Basis |
|---|---|---|
| `stat-e18-01-catenary-comparison.webp` | §1.2 | Two-panel plot: (a) asymmetric catenary geometry from Worked Example 1 ($c = 120\ \text{m}$, $x_1 = 45.6\ \text{m}$, $x_2 = 74.4\ \text{m}$); (b) normalized comparison of parabola, catenary, and catenary of uniform strength with asymptotes at $x/a = \pm \pi/2$. |
| `stat-e18-02-hooke-arch-thrust.webp` | §2.1 | Two-panel engineering diagram: (a) Hooke's inverted hanging chain fitting inside the middle-third kern ($e \le t/6$) of a semicircular masonry arch; (b) 4-hinge collapse mechanism of Worked Example 5 with instantaneous center $I_2$ and segment weights. |
| `stat-e18-03-tensegrity-mechanics.webp` | §3.2 | Two-panel structural schematic: (a) 2D Snelson X-module ($s = 1, m = 0$) with nodal force balance at $N_3$; (b) 3D regular 3-strut tensegrity prism ($s = 1, m = 1$) at twist angle $\alpha = 30^\circ$. |
