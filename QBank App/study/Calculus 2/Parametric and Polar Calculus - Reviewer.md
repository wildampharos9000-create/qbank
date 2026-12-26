---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Calculus 2
topic: "Multiple integrals & parametric/polar calculus"
drill: calc2-parametric-and-polar-calculus
board-subject: MESL
tags:
  - calculus-2
  - reviewer
  - parametric-curves
  - polar-coordinates
  - arc-length
  - surface-area
---

# Parametric and Polar Calculus - Reviewer

> [!abstract] What this lesson asks for
> - Parametric derivatives ($dy/dx$, $d^2y/dx^2$), concavity, and horizontal, vertical, and cusp tangents.
> - Parametric integrals ($\int y,dx$, $\int x,dy$), arc length, and surface area of revolution.
> - Polar tangent slope $dy/dx$, radius-tangent angle $\psi$, and tangents at the pole.
> - Polar areas inside one curve (no double counting) and between two curves.
> - Polar arc length and surface area of revolution about $\theta = 0$ or $\theta = \pi/2$.

Full treatment, derivations, and every worked step: [[Parametric and Polar Calculus]].

## 1. Terms

- **Parametric curve:** Defined by $x = f(t)$, $y = g(t)$ on $[\alpha, \beta]$; records **orientation** as $t$ increases.
- **Dot notation:** $\dot{x} = dx/dt$, $\dot{y} = dy/dt$, $\ddot{x} = d^2x/dt^2$, $\ddot{y} = d^2y/dt^2$.
- **Horizontal / vertical tangent:** Horizontal if $\dot{y} = 0$, $\dot{x} \neq 0$; vertical if $\dot{x} = 0$, $\dot{y} \neq 0$.
- **Cusp (singular point):** $\dot{x} = \dot{y} = 0$; evaluate $\lim \dot{y}/\dot{x}$ by L'Hôpital's rule.
- **Radius-tangent angle ($\psi$):** Counterclockwise angle from radius ray to tangent, $\tan\psi = r/r'$, $\phi = \theta + \psi$.
- **Pole tangent:** Ray $\theta = \theta_0$ where $r(\theta_0) = 0$ and $r'(\theta_0) \neq 0$ (slope $\tan\theta_0$).
- **Minimum tracing period:** Shortest interval tracing a polar curve once without overlap ($\pi$ for circles through the pole and odd-$n$ roses; $2\pi$ for cardioids, limaçons, and even-$n$ roses).

| Curve | Equation | Single-trace | Area | Perimeter |
| :---- | :---- | :---- | :---- | :---- |
| Polar circle | $r = 2a\cos\theta, 2a\sin\theta$ | $\pi$ | $\pi a^2$ | $2\pi a$ |
| Cardioid | $r = a(1 \pm \cos\theta), a(1 \pm \sin\theta)$ | $[0, 2\pi]$ | $\frac{3}{2}\pi a^2$ | $8a$ |
| Rose ($n$ odd) | $r = a\cos n\theta, a\sin n\theta$ | $[0, \pi]$ | $\frac{1}{4}\pi a^2$ | varies |
| Rose ($n$ even) | $r = a\cos n\theta, a\sin n\theta$ | $[0, 2\pi]$ | $\frac{1}{2}\pi a^2$ | varies |
| Lemniscate | $r^2 = a^2\cos 2\theta, a^2\sin 2\theta$ | 2 loops | $a^2$ | varies |
| Cycloid | $x = a(t - \sin t)$, $y = a(1 - \cos t)$ | $[0, 2\pi]$ | $3\pi a^2$ | $8a$ |
| Astroid | $x = a\cos^3 t$, $y = a\sin^3 t$ | $[0, 2\pi]$ | $\frac{3}{8}\pi a^2$ | $6a$ |

## 2. Formulas

**Parametric derivatives** ($\dot{x} \neq 0$; concavity positive = upward): $$\frac{dy}{dx} = \frac{\dot{y}}{\dot{x}}, \qquad \frac{d^2y}{dx^2} = \frac{\frac{d}{dt}(dy/dx)}{\dot{x}} = \frac{\dot{x}\ddot{y} - \dot{y}\ddot{x}}{(\dot{x})^3}$$

![[c2-4-01.png|420]]
*One arch of the cycloid: horizontal tangent at $t=\pi$, slope $1$ at $t=\pi/2$, vertical cusps at $t=0, 2\pi$.*

**Parametric area, arc length, and surface area** ($A, S$ sq. units; $L$ linear units; single pass): $$A = \int_{\alpha}^{\beta} y(t)\dot{x}(t),dt, \qquad ds = \sqrt{\dot{x}^2 + \dot{y}^2},dt, \qquad L = \int_{\alpha}^{\beta} ds$$ $$S_x = \int_{\alpha}^{\beta} 2\pi y(t),ds ;(y \ge 0), \qquad S_y = \int_{\alpha}^{\beta} 2\pi x(t),ds ;(x \ge 0)$$

- Ellipse perimeter approximation (Capote & Mandawe p. 218): $P \approx 2\pi\sqrt{(a^2+b^2)/2}$; exact is $4aE(e)$.

![[c2-4-02.png|420]]
*Parametric area strip $dA=y(t)x'(t),dt$, arc-length triangle $ds$, and surface band $dS=2\pi y(t),ds$.*

**Polar tangents** ($x=r\cos\theta$, $y=r\sin\theta$, $r'=dr/d\theta$, radians): $$\frac{dy}{dx} = \frac{r'\sin\theta + r\cos\theta}{r'\cos\theta - r\sin\theta}, \qquad \tan\psi = \frac{r}{r'}$$

![[c2-4-03.png|420]]
*Cardioid $r=2(1+\cos\theta)$: horizontal tangents at $\pi/3, 5\pi/3$, vertical at $0, 2\pi/3, 4\pi/3$, cusp at pole.*

**Polar area** (sq. units; single non-overlapping trace): $$A = \frac{1}{2}\int_{\alpha}^{\beta} r^2,d\theta, \qquad A_{\text{between}} = \frac{1}{2}\int_{\alpha}^{\beta} \left(r_{\text{outer}}^2 - r_{\text{inner}}^2\right),d\theta$$

![[c2-4-04.png|420]]
*Four-petal rose $r=8\cos 2\theta$ half-petal sector, and area inside $r=3\cos\theta$ outside $r=1+\cos\theta$.*

**Polar arc length and surface area** ($L$ linear units; $S$ sq. units): $$ds = \sqrt{r^2 + (r')^2},d\theta, \qquad L = \int_{\alpha}^{\beta} ds$$ $$S_{\theta=0} = \int_{\alpha}^{\beta} 2\pi(r\sin\theta),ds ;(r\sin\theta \ge 0), \qquad S_{\theta=\pi/2} = \int_{\alpha}^{\beta} 2\pi(r\cos\theta),ds ;(r\cos\theta \ge 0)$$

![[c2-4-05.png|420]]
*Cardioid $r=4(1-\sin\theta)$ perimeter $8a=32$, and upper half of $r=a(1+\cos\theta)$ revolved about $\theta=0$.*

## 3. Worked answers

**1. Parametric derivatives at $t=2$** ($x=t^2+1$, $y=t^3-3t$) $\dot{x}=2t$, $\dot{y}=3t^2-3 \implies dy/dx=(3t^2-3)/(2t)=\boxed{9/4}$ $d^2y/dx^2=3(t^2+1)/(4t^3)=\boxed{15/32}$ (concave up)

**2. Cycloid tangents** ($x=a(t-\sin t)$, $y=a(1-\cos t)$, $[0,2\pi]$) $dy/dx=\sin t/(1-\cos t)$; horizontal at $t=\pi$: $\boxed{(\pi a,2a)}$, $d^2y/dx^2=-1/(4a)$ Cusps at $t=0,2\pi$: $\lim_{t\to 0^+}\cos t/\sin t=+\infty$, vertical at $\boxed{(0,0)}$, $\boxed{(2\pi a,0)}$

**3. Parametric integrals** ($x=t^3$, $y=7t^2$, $t\in[0,2]$) $\int_0^2 xy,dx=21\int_0^2 t^7,dt=\boxed{672}$ $\int_0^2 xy,dy=98\int_0^2 t^6,dt=\boxed{1792}$

**4. Cycloid area, length, surface area** ($[0,2\pi]$) $A=a^2\int_0^{2\pi}(1-\cos t)^2,dt=\boxed{3\pi a^2\text{ sq. units}}$ $L=\int_0^{2\pi}2a\sin(t/2),dt=\boxed{8a\text{ units}}$ $S_x=16\pi a^2\int_0^{\pi}\sin^3 u,du=\boxed{\frac{64}{3}\pi a^2\text{ sq. units}}$

**5. Parametric arc length** ($x=2(2t+3)^{3/2}$, $y=3(3+t)^2$, $t\in[-1,3]$) $ds=6\sqrt{(t+4)^2-4},dt$; $u=t+4\in[3,7]$ $L=54\sqrt{5}-12\ln\left(\frac{7+3\sqrt{5}}{3+\sqrt{5}}\right)\approx\boxed{109.2\text{ units}}$

**6. Quarter-circle surface area** ($x=10\cos t$, $y=10\sin t$, $[0,\pi/2]$) $ds=10,dt$; $S_x=\int_0^{\pi/2}2\pi(10\sin t)(10,dt)=\boxed{200\pi\approx 628.32\text{ sq. units}}$

**7. Cardioid tangents** ($r=2(1+\cos\theta)$) At $\theta=\pi/2$: $r=2$, $r'=-2 \implies dy/dx=\boxed{1}$, $\tan\psi=-1$ ($\boxed{45^\circ}$) Horizontal: $\boxed{(3,\pi/3)}$, $\boxed{(3,5\pi/3)}$; vertical: $\boxed{(4,0)}$, $\boxed{(1,2\pi/3)}$, $\boxed{(1,4\pi/3)}$ Pole cusp ($\theta=\pi$): $\lim dy/dx=\boxed{0}$ (horizontal line $y=0$)

**8. Single-curve polar areas** Rose $r=8\cos 2\theta$: $A=4\int_0^{\pi/4}64\cos^2 2\theta,d\theta=\boxed{32\pi\text{ sq. units}}$ Circle $r=2(\sin\theta+\cos\theta)$ (period $\pi$): $A=2\int_{-\pi/4}^{3\pi/4}(1+\sin 2\theta),d\theta=\boxed{2\pi\text{ sq. units}}$ Lemniscate $r^2=2a^2\cos 2\theta$: $A=2\int_0^{\pi/4}2a^2\cos 2\theta,d\theta=\boxed{2a^2\text{ sq. units}}$ Single loop $r^2=16\cos\theta$: $A=\int_0^{\pi/2}16\cos\theta,d\theta=\boxed{16\text{ sq. units}}$

**9. Area between polar curves** Inside $r=3\cos\theta$, outside $r=1+\cos\theta$: meet at $\theta=\pm\pi/3$ $A=\int_0^{\pi/3}(9\cos^2\theta-(1+\cos\theta)^2),d\theta=\boxed{\pi\text{ sq. units}}$ Common to $r=2\sin\theta$, $r=2\cos\theta$: meet at $\theta=\pi/4$ $A=\int_0^{\pi/4}4\sin^2\theta,d\theta=\boxed{\frac{\pi}{2}-1\approx 0.5708\text{ sq. units}}$

**10. Polar arc length and surface area** Cardioid $r=4(1-\sin\theta)$: $L=2\int_{-\pi/2}^{\pi/2}8\sin(\pi/4-\theta/2),d\theta=\boxed{32\text{ units}}$ Log spiral $r=e^{2\theta}$ on $[0,\pi/2]$: $L=\int_0^{\pi/2}\sqrt{5},e^{2\theta},d\theta=\boxed{\frac{\sqrt{5}}{2}(e^\pi-1)\approx 24.754\text{ units}}$ Cardioid $r=a(1+\cos\theta)$ about $\theta=0$ ($[0,\pi]$): $S=32\pi a^2\int_0^1 u^4,du=\boxed{\frac{32}{5}\pi a^2\text{ sq. units}}$ Circle $r=2a\cos\theta$ about $\theta=\pi/2$ ($[-\pi/2,\pi/2]$): $S=16\pi a^2(\pi/4)=\boxed{4\pi^2 a^2\text{ sq. units}}$

## 4. Traps

1. **Cardioid perimeter has no $\pi$.** For $r=4(1-\sin\theta)$, exact length is $8a=32$, not $8\pi$.[^1]
2. **Double counting over $[0,2\pi]$.** $r=2(\sin\theta+\cos\theta)$ and odd-$n$ roses trace once in length $\pi$; $[0,2\pi]$ doubles the area ($4\pi$ instead of $2\pi$).[^2]
3. **$r^2=2a^2\cos\theta$ vs. $r^2=2a^2\cos 2\theta$.** First is one loop ($[-\pi/2,\pi/2]$); second is two loops ($[-\pi/4,\pi/4]$ doubled). Check where $r^2\ge 0$.
4. **Never write $d^2y/dx^2=\ddot{y}/\ddot{x}$.** Differentiate $dy/dx$ with respect to $t$ and divide by $\dot{x}$ again.
5. **$r'$ is not polar slope.** Use the parametric slope formula unless $r(\theta_0)=0$.
6. **Pole intersections at different angles.** Check $r_1=0$ and $r_2=0$ separately from $r_1=r_2$.
7. **Absolute-value bars in arc length.** Dropping $|f(t)|$ in $\sqrt{f(t)^2}$ cancels signed pieces (astroid gives $0$ instead of $6a$).
8. **Revolving a full symmetric polar curve.** Integrate $r=a(1+\cos\theta)$ about $\theta=0$ on $[0,\pi]$ only, not $[0,2\pi]$.
9. **Fixed $0$ to $\pi/2$ polar area box.** Capote & Mandawe p. 209 applies only to a first-quadrant wedge.
10. **Ellipse perimeter formula.** $2\pi\sqrt{(a^2+b^2)/2}$ is an approximation; exact length is $4aE(e)$.
11. **Parameter vs. coordinate limits.** In board items $\int_0^2 xy,dx$ with $x(t),y(t)$, $[0,2]$ are $t$-limits.
12. **Calculator mode.** Keep calculator in RAD mode for all trig slopes and integrals.

[^1]: DAY 12 Lecture Polar Sample (1) and Take-Home #9 print only $\pi$-multiples; exact perimeter of $r=4(1-\sin\theta)$ is $32$.

[^2]: DAY 12 Lecture Polar Sample (3) lists $2\pi$; Take-Home #58 repeats it with double-counted $4\pi$.
