---
type: reviewer
area: Mathematics
subject: General Mathematics
topic: "Trigonometry"
drill: gmath-plane-and-spherical-trigonometry
board-subject: MESL
tags:
  - general-mathematics
  - trigonometry
  - reviewer
---

# Plane and Spherical Trigonometry - Reviewer

> [!abstract] What this lesson asks for
> - Convert angles among degrees, radians, gradians, and artillery mils, and compute arc length and nautical miles.
> - Evaluate trig ratios by quadrant, apply identities, solve trig equations, and use inverse principal values and log laws.
> - Solve oblique plane triangles (Law of Sines with SSA check, Law of Cosines, Mollweide check) and two-station elevation problems.
> - Solve right spherical triangles via Napier's rules, oblique spherical triangles and spherical excess, and terrestrial great-circle distance and solar time.

Full treatment, derivations, and every worked step: [[Plane and Spherical Trigonometry]].

## 1. Terms

- **Angular units:** One revolution equals $360^\circ$ ($1^\circ=60'$, $1'=60''$), $2\pi\ \text{rad}$ (arc $s=r$), $400\ \text{grad}$, or $6400\ \text{mils}$ (artillery mils, $90^\circ=1600\ \text{mils}$).
- **Nautical mile ($\text{nmi}$):** Great-circle arc on Earth subtended by $1'$ ($1/60^\circ$) of central angle ($1\ \text{nmi}\approx 1.15\ \text{mi}=1852\ \text{m}$).
- **Angle types and pairs:** Acute ($<90^\circ$), obtuse ($90^\circ$ to $180^\circ$), reflex ($180^\circ$ to $360^\circ$), oblique (not a multiple of $90^\circ$).[^1] Complementary sum to $90^\circ$; supplementary sum to $180^\circ$; explementary sum to $360^\circ$.
- **Unit circle (ASTC):** Circle $x^2+y^2=1$ with terminal point $(\cos\theta,\sin\theta)$. Positive functions: Q I all; Q II $\sin,\csc$; Q III $\tan,\cot$; Q IV $\cos,\sec$.
- **Elevation and depression:** Vertical angles measured from the horizontal line of sight at eye level (above for elevation, below for depression).
- **Great circle and spherical triangle:** A great circle is a sphere's intersection with a plane through its center (shortest surface path). A spherical triangle is bounded by three great-circle arcs ($a,b,c<180^\circ$) with $180^\circ<A+B+C<540^\circ$ and $0^\circ<a+b+c<360^\circ$.
- **Spherical excess ($E$) and defect ($D$):** $E=A+B+C-180^\circ$ (sets surface area); $D=360^\circ-(a+b+c)$.
- **Special spherical triangles:** Quadrantal (at least one side $=90^\circ$); birectangular (two angles $=90^\circ$); trirectangular (all three angles and sides $=90^\circ$, $1/8$ of sphere).
- **Same species:** Two spherical parts in the same quadrant, both in $(0^\circ,90^\circ)$ or both in $(90^\circ,180^\circ)$.
- **Terrestrial coordinates:** Latitude $\phi$ ($0^\circ$ Equator, $+$ North, $-$ South), longitude $\lambda$ ($0^\circ$ Greenwich, E/W to $180^\circ$), colatitude $\psi=90^\circ-\phi$, and colure (celestial great circle through the poles).

![[3-01-unit-circle-quadrant-signs.png|420]]
*Unit circle ($r=1$) with coordinate signs, ASTC quadrant rules, and right-triangle cofunction reference. Capote & Mandawe pp. 46-47.*

## 2. Formulas

### Angular measure, identities, and logarithms

$$\frac{\theta^\circ}{360^\circ}=\frac{\theta_{\text{rad}}}{2\pi}=\frac{\theta_{\text{grad}}}{400}=\frac{\theta_{\text{mil}}}{6400}, \qquad s=r\theta_{\text{rad}}, \qquad A_{\text{sec}}=\frac{1}{2}r^2\theta_{\text{rad}}$$

- Constants: $1\ \text{rad}\approx 57.2958^\circ\approx 1018.59\ \text{mils}$, $1^\circ\approx 17.778\ \text{mils}$, $1\ \text{mil}=3.375'$.[^2]
- Pythagorean and symmetry: $\sin^2\theta+\cos^2\theta=1$, $1+\tan^2\theta=\sec^2\theta$, $1+\cot^2\theta=\csc^2\theta$; $\cos(-\theta)=\cos\theta$, $\sin(-\theta)=-\sin\theta$, $\tan(-\theta)=-\tan\theta$; cofunctions swap at $90^\circ-\theta$.

$$\sin(\alpha\pm\beta)=\sin\alpha\cos\beta\pm\cos\alpha\sin\beta, \qquad \cos(\alpha\pm\beta)=\cos\alpha\cos\beta\mp\sin\alpha\sin\beta, \qquad \tan(\alpha\pm\beta)=\frac{\tan\alpha\pm\tan\beta}{1\mp\tan\alpha\tan\beta}$$

- Double and half angle: $\sin 2\theta=2\sin\theta\cos\theta$; $\cos 2\theta=\cos^2\theta-\sin^2\theta=2\cos^2\theta-1=1-2\sin^2\theta$; $\tan 2\theta=\frac{2\tan\theta}{1-\tan^2\theta}$; $\sin\frac{\theta}{2}=\pm\sqrt{\frac{1-\cos\theta}{2}}$, $\cos\frac{\theta}{2}=\pm\sqrt{\frac{1+\cos\theta}{2}}$, $\tan\frac{\theta}{2}=\frac{\sin\theta}{1+\cos\theta}=\frac{1-\cos\theta}{\sin\theta}$.
- Triple angle and power reduction: $\sin 3\theta=3\sin\theta-4\sin^3\theta$, $\cos 3\theta=4\cos^3\theta-3\cos\theta$, $\tan 3\theta=\frac{3\tan\theta-\tan^3\theta}{1-3\tan^2\theta}$; $\sin^2\theta=\frac{1-\cos 2\theta}{2}$, $\cos^2\theta=\frac{1+\cos 2\theta}{2}$.
- Sum-to-product and product-to-sum: $\sin\alpha\pm\sin\beta=2\sin\frac{\alpha\pm\beta}{2}\cos\frac{\alpha\mp\beta}{2}$; $\cos\alpha+\cos\beta=2\cos\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$; $\cos\alpha-\cos\beta=-2\sin\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$; $\sin\alpha\cos\beta=\frac{1}{2}[\sin(\alpha+\beta)+\sin(\alpha-\beta)]$.
- Principal values and logs: $\sin^{-1}x,\tan^{-1}x\in[-\frac{\pi}{2},\frac{\pi}{2}]$ (open for $\tan^{-1}$); $\cos^{-1}x,\cot^{-1}x\in[0,\pi]$ (open for $\cot^{-1}$); $\sin^{-1}x+\cos^{-1}x=\frac{\pi}{2}$; $\log_b x=\frac{\ln x}{\ln b}$; $\log x=M\ln x$ with $M=\log_{10}e\approx 0.43429$ ($\ln 10\approx 2.30259$).

### Plane oblique triangles and surveying

$$\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}=2R, \qquad a^2=b^2+c^2-2bc\cos A$$

$$\frac{a-b}{a+b}=\frac{\tan\left(\frac{A-B}{2}\right)}{\tan\left(\frac{A+B}{2}\right)}, \qquad \frac{a-b}{c}=\frac{\sin\left(\frac{A-B}{2}\right)}{\cos\left(\frac{C}{2}\right)}, \qquad \frac{a+b}{c}=\frac{\cos\left(\frac{A-B}{2}\right)}{\sin\left(\frac{C}{2}\right)}$$

- Ambiguous SSA ($a,b,A$ with $A<90^\circ$, $h=b\sin A$): $a<h\to 0$ triangles; $a=h\to 1$ right; $h<a<b\to 2$ triangles ($B_1$ acute, $B_2=180^\circ-B_1$); $a\ge b\to 1$ triangle.
- Two-station height (same side, level ground, $\theta_1>\theta_2$, step $d$; use $+$ in denominator for opposite sides):

$$h=\frac{d}{\cot\theta_2-\cot\theta_1}=\frac{d\sin\theta_1\sin\theta_2}{\sin(\theta_1-\theta_2)}$$

![[3-02-ambiguous-ssa-triangle.png|420]]
*Ambiguous SSA triangle ($A<90^\circ$, $h=b\sin A<a<b$) showing both valid intersections $B_1$ and $B_2$. Capote & Mandawe p. 48.*

### Spherical triangles and terrestrial navigation

- Right spherical ($C=90^\circ$), Napier's circle $c^c,A^c,b,a,B^c$ ($X^c=90^\circ-X$):

$$\sin(\text{mid})=\tan(\text{adj}_1)\tan(\text{adj}_2)=\cos(\text{opp}_1)\cos(\text{opp}_2)$$

- Species rules ($C=90^\circ$): $a$ and $A$ share species ($b$ and $B$ likewise); from $\cos c=\cos a\cos b$, $a$ and $b$ share species if $c<90^\circ$ and have opposite species if $c>90^\circ$.

![[3-03-napier-circle-spherical-triangle.png|420]]
*Right spherical triangle ($C=90^\circ$) and Napier's five-sector circle ($c^c,A^c,b,a,B^c$). Capote & Mandawe p. 61.*

- Oblique spherical (sides $a,b,c$ and angles $A,B,C$ in degrees or radians):

$$\frac{\sin a}{\sin A}=\frac{\sin b}{\sin B}=\frac{\sin c}{\sin C}, \qquad \cos a=\cos b\cos c+\sin b\sin c\cos A, \qquad \cos A=-\cos B\cos C+\sin B\sin C\cos a$$

- Spherical excess and area ($s=\frac{a+b+c}{2}$, radius $R$):

$$E=A+B+C-180^\circ, \qquad \tan\frac{E}{4}=\sqrt{\tan\frac{s}{2}\tan\frac{s-a}{2}\tan\frac{s-b}{2}\tan\frac{s-c}{2}}, \qquad A_{\text{sph}}=\frac{\pi R^2 E^\circ}{180^\circ}=R^2 E_{\text{rad}}$$

- Terrestrial great-circle arc $d$ and solar time difference between $(\phi_1,\lambda_1)$ and $(\phi_2,\lambda_2)$:

$$\cos d=\sin\phi_1\sin\phi_2+\cos\phi_1\cos\phi_2\cos(\Delta\lambda), \qquad D_{\text{nmi}}=60,d^\circ, \qquad \Delta t=4,\Delta\lambda^\circ\ \text{min}$$

($1\ \text{nmi}=1.852\ \text{km}$; $15^\circ$ longitude $=1\ \text{h}$.)

## 3. Worked answers

**1. Angle conversions and nautical mile (Capote & Mandawe pp. 58-59).** Given: (a) triangle angles in ratio $3:5:7$; (b) $R=3960\ \text{mi}$, $\theta=1'$. (a) $3x+5x+7x=180^\circ\implies x=12^\circ\implies\theta=36^\circ,60^\circ,84^\circ$ $\theta_{\text{rad}}=(36^\circ,60^\circ,84^\circ)\frac{\pi\ \text{rad}}{180^\circ}=\boxed{\frac{\pi}{5},\ \frac{\pi}{3},\ \frac{7\pi}{15}\ \text{rad}}$ $\theta_{\text{mil}}=(36^\circ,60^\circ,84^\circ)\frac{6400\ \text{mils}}{360^\circ}=\boxed{640,\ 1066.67,\ 1493.33\ \text{mils}}$ (b) $\theta_{\text{rad}}=\left(\frac{1}{60}^\circ\right)\frac{\pi\ \text{rad}}{180^\circ}=2.90888\times 10^{-4}\ \text{rad}$ $s=R\theta_{\text{rad}}=(3960\ \text{mi})(2.90888\times 10^{-4}\ \text{rad})=\boxed{1.15\ \text{mi}}$

**2. Quadrant ratio and trig equation.** Given: (a) $\csc\theta=-8/5$ in Q IV, find $\tan 2\theta$; (b) $2\sin\theta-\cos\theta=1$ on $[0^\circ,360^\circ)$. (a) $\sin\theta=-\frac{5}{8}$, $\cos\theta=+\frac{\sqrt{39}}{8}$, $\tan\theta=-\frac{5}{\sqrt{39}}$ $\tan 2\theta=\frac{2(-5/\sqrt{39})}{1-25/39}=-\frac{5\sqrt{39}}{7}=\boxed{-4.46}$ (b) $(2\sin\theta-1)^2=1-\sin^2\theta\implies\sin\theta(5\sin\theta-4)=0$ Check candidates: $0^\circ$ gives $-1\neq 1$, $126.87^\circ$ gives $2.2\neq 1$; valid: $\boxed{\theta=53.13^\circ,\ 180^\circ}$

**3. Ambiguous SSA triangle.** Given: $a=150\ \text{m}$, $b=300\ \text{m}$, $A=26^\circ$. $h=(300\ \text{m})\sin 26^\circ=131.51\ \text{m}<a<b\implies 2\ \text{triangles}$ $\sin B=\frac{300\sin 26^\circ}{150}=0.87674\implies B_1=61.25^\circ$, $B_2=118.75^\circ$ $C_1=92.75^\circ\implies c_1=\frac{(150\ \text{m})\sin 92.75^\circ}{\sin 26^\circ}=\boxed{341.78\ \text{m}}$ $C_2=35.25^\circ\implies c_2=\frac{(150\ \text{m})\sin 35.25^\circ}{\sin 26^\circ}=\boxed{197.49\ \text{m}}$

**4. SAS plane triangle and two-station height.** Given: (a) $a=6\ \text{cm}$, $b=9\ \text{cm}$, $C=32^\circ$; (b) $\theta_1=37^\circ,11'$, $\theta_2=25^\circ,43'$, $d=21\ \text{m}$. (a) $c=\sqrt{6^2+9^2-2(6)(9)\cos 32^\circ}=\boxed{5.04\ \text{cm}}$ ($5.0409\ \text{cm}$) $\cos A=\frac{9^2+5.0409^2-6^2}{2(9)(5.0409)}=0.77599\implies\boxed{A=39.10^\circ}$, $\boxed{B=108.90^\circ}$ (b) $h=\frac{21\ \text{m}}{\cot 25.7167^\circ-\cot 37.1833^\circ}=\frac{21\ \text{m}}{2.07630-1.31825}=\boxed{27.70\ \text{m}}$

**5. Right spherical triangle.** Given: $a=46^\circ$, $c=75^\circ$, $C=90^\circ$. $\cos b=\frac{\cos 75^\circ}{\cos 46^\circ}=0.37258\implies\boxed{b=68.12^\circ}$ ($68^\circ,07',30''$) $\sin A=\frac{\sin 46^\circ}{\sin 75^\circ}=0.74472\implies\boxed{A=48.13^\circ}$ (Q I, same species as $a$) $\cos B=\frac{\tan 46^\circ}{\tan 75^\circ}=0.27747\implies\boxed{B=73.89^\circ}$

**6. Oblique spherical triangle (SAS) and excess.** Given: $a=106^\circ,25'$, $c=42^\circ,16'$, $B=114^\circ,53'$. $\cos b=\cos 106.4167^\circ\cos 42.2667^\circ+\sin 106.4167^\circ\sin 42.2667^\circ\cos 114.8833^\circ=-0.48061\implies\boxed{b=118^\circ,43',31''}$ $\cos A=\frac{\cos a-\cos b\cos c}{\sin b\sin c}=0.12384\implies\boxed{A=82^\circ,53',10''}$; $\cos C=0.71826\implies\boxed{C=44^\circ,05',19''}$ $E=A+B+C-180^\circ=\boxed{61^\circ,51',29''}$

**7. Terrestrial distance and time.** Given: Manila ($14^\circ,36'\ \text{N},121^\circ,05'\ \text{E}$), Tokyo ($35^\circ,39'\ \text{N},139^\circ,45'\ \text{E}$). $\Delta\lambda=139^\circ,45'-121^\circ,05'=18.6667^\circ\implies\Delta t=(18.6667^\circ)(4\ \text{min}/^\circ)=\boxed{1\ \text{h}\ 14.7\ \text{min}}$ $\cos d=\sin 14.60^\circ\sin 35.65^\circ+\cos 14.60^\circ\cos 35.65^\circ\cos 18.6667^\circ=0.89190\implies d=26.8867^\circ$ $D=(26.8867^\circ)(60\ \text{nmi}/^\circ)=\boxed{1613.2\ \text{nmi}}=\boxed{2987.7\ \text{km}}$

## 4. Traps

- **Degrees inside $s=r\theta$:** Convert degrees or arcminutes ($1'=1/60^\circ$) to radians before multiplying by radius $r$.
- **Artillery mil vs. milliradian:** Board problems use $6400\ \text{mils/rev}$ ($1600\ \text{mils}=90^\circ$), not $1/1000\ \text{rad}$. Keep the calculator in `DEG` or `RAD`, not `GRAD`.
- **Horizontal reference for elevation and depression:** Measure from the horizontal at eye level, never from a vertical wall or tilted ground.
- **Missing the second SSA triangle:** For $A<90^\circ$ and $b\sin A<a<b$, test both $B_1=\arcsin\left(\frac{b\sin A}{a}\right)$ and $B_2=180^\circ-B_1$.
- **Law of Sines on the largest angle:** Solve the angle opposite the longest side first with the Law of Cosines so $\cos\theta<0$ flags any obtuse angle.
- **Extraneous roots after squaring:** Squaring $a\sin\theta+b\cos\theta=c$ can introduce roots of the flipped-sign equation; verify every candidate in the original equation.
- **Inverse negative arguments and log modulus:** $\cos^{-1}(-x)=\pi-\cos^{-1}x$ (Q II), whereas $\sin^{-1}(-x)=-\sin^{-1}x$. In $\log x=M\ln x$, $M=\log_{10}e\approx 0.43429$, while $\ln 10=1/M\approx 2.30259$.
- **Spherical bounds and naming:** Angles sum strictly in $(180^\circ,540^\circ)$, never $180^\circ$. Quadrantal means a side $=90^\circ$; birectangular means two angles $=90^\circ$; trirectangular means three angles $=90^\circ$.
- **Signs in spherical and Earth formulas:** Keep the leading minus in $\cos A=-\cos B\cos C+\sin B\sin C\cos a$. Enter South latitudes as negative; subtract same-hemisphere longitudes (E/E, W/W) and add opposite-hemisphere longitudes (E/W).
- **Misprints in Capote & Mandawe:** L'Huilier's theorem uses $\tan(E/4)$, not $\tan(E/2)$;[^3] the second Mollweide numerator is $\cos\frac{A-B}{2}$, not $\cos\frac{A+B}{2}$;[^4] $\cos(A/2)$ uses $\sin(s-a)$, not $\sin(s-c)$.[^5]

[^1]: Older Philippine board glossaries sometimes restrict "oblique angle" to reflex angles ($\pi<\theta<2\pi$).

[^2]: Capote & Mandawe (p. 58) print $1\ \text{rad}=1018.60\ \text{mils}$ and $1^\circ=17.778\ \text{mils}$; exact values from $6400\ \text{mils/rev}$ are $1018.5916$ and $17.7778$.

[^3]: Capote & Mandawe (p. 67) print $\tan(E/2)$; testing a trirectangular triangle ($E=90^\circ$, $s=135^\circ$) confirms $\tan(E/4)$.

[^4]: Capote & Mandawe (p. 49) print $\cos\frac{\alpha+\beta}{2}$, which would force $\frac{a+b}{c}=1$.

[^5]: Capote & Mandawe print $\sin(s-c)$ inside $\cos(A/2)$ (p. 65) and $\cos(B/2)$ (p. 66), and a minus sign instead of $=$ in $\sin(C/2)$ (p. 66).
