---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Statics of Rigid Bodies
topic: "Statics: force systems & equilibrium"
drill: stat-principle-of-virtual-work-and
board-subject: MESL
tags:
  - statics-of-rigid-bodies
  - reviewer
  - principle-of-virtual-work
  - potential-energy
  - stability
---

# Principle of Virtual Work and Stability - Reviewer

> [!abstract] What this lesson asks for
> - Compute virtual work of active forces and couple moments while dropping non-working support reactions and internal pin forces.
> - Solve single-degree-of-freedom (1-DOF) connected mechanisms for unknown forces, couple moments, or equilibrium angles using $\delta U = 0$.
> - Set up gravitational and elastic potential energy functions $V(q) = V_g(q) + V_e(q)$ and locate equilibrium via $dV/dq = 0$.
> - Classify equilibrium as stable, unstable, or neutral using the second-derivative and higher-order derivative tests.
> - Evaluate rolling stability of a flat-bottomed body on a curved cylinder or sphere.

Full treatment, derivations, and every worked step: [[Principle of Virtual Work and Stability]].

## 1. Terms

- **Work ($dU$):** A scalar equal to the component of a force along a differential displacement ($F\cos\theta,dr$), or a couple moment times a differential rotation ($M,d\theta$). Positive when force/moment and displacement share the same sense; negative when they oppose.
- **Virtual displacement ($\delta\mathbf{r}, \delta\theta$):** An imaginary, infinitesimal, geometrically admissible movement assumed while the body remains in static equilibrium, taking zero elapsed time.
- **Principle of Virtual Work ($\delta U = 0$):** A particle, rigid body, or connected system is in static equilibrium when the algebraic sum of virtual work from all external active and reactive forces and couples is zero for any compatible virtual displacement.
- **Non-working forces:** Forces that drop out of $\delta U = 0$, including fixed pin reactions ($\delta\mathbf{r} = \mathbf{0}$), normal reactions at frictionless rollers or collars ($\mathbf{F} \perp \delta\mathbf{r}$), and frictionless internal pin forces (equal, opposite, collinear pairs moving through the same displacement).
- **Degree of freedom (DOF):** The minimum number of independent generalized coordinates ($q_1, q_2, \dots$) needed to fix the position of every member in a mechanism. A 1-DOF system needs only one coordinate $q$.
- **Conservative force:** A force whose work between two positions depends only on the initial and final positions, not the path. Weight and linear elastic springs are conservative; dry friction is non-conservative.
- **Potential function ($V$):** The sum of gravitational potential energy ($V_g$) and elastic potential energy ($V_e$) relative to fixed datums.
- **Equilibrium stability:**
  - **Stable:** A small disturbance raises $V$ (local minimum); the system returns toward $q_{\text{eq}}$.
  - **Unstable:** A small disturbance lowers $V$ (local maximum); the system moves away from $q_{\text{eq}}$.
  - **Neutral:** $V$ stays constant across a neighborhood of $q_{\text{eq}}$; the system remains in equilibrium where placed.

![[stat-8-01.png|420]]
*Virtual work of a force and couple moment, and virtual rotation of a simply supported beam about fixed pin B. Hibbeler Figs. 11-1, 11-2, and 11-4.*

## 2. Formulas

### Virtual work and 1-DOF mechanisms

$$dU = \mathbf{F}\cdot d\mathbf{r} = F\cos\theta,dr, \qquad dU = M,d\theta$$

$$\delta U = \sum F_i,\delta s_i + \sum M_j,\delta\theta_j = 0$$

- Orient each position coordinate $s_i$ from a fixed origin, parallel to its force's line of action. Differentiate $s_i(q)$ to get $\delta s_i = (ds_i/dq),\delta q$.
- Linear spring force: $F_s = ks = k|l - l_0|$, where $k$ is stiffness ($\text{N/m}$ or $\text{lb/ft}$) and $s$ is deformation from unstretched length $l_0$.
- Units: $F, W$ in $\text{N}$ or $\text{lb}$; $s, \delta r$ in $\text{m}$ or $\text{ft}$; $M$ in $\text{N}\cdot\text{m}$ or $\text{lb}\cdot\text{ft}$; $d\theta, \delta\theta$ in $\text{rad}$; $dU, \delta U$ in $\text{J}$ or $\text{ft}\cdot\text{lb}$.
- Scissors / toggle / screw jack pattern: for $n_x$ horizontal half-spans and $n_y$ vertical tiers, $x = n_x L\cos\theta$ and $y = n_y L\sin\theta$ give $F_{\text{screw}} = (n_y/n_x)P\cot\theta$.

![[stat-8-02.png|420]]
*Position coordinates and virtual displacements for the two-member linkage (Ex. 11.1) and scissors linkage (Ex. 11.2). Hibbeler Figs. 11-6 and 11-7.*

### Potential energy and equilibrium

$$V_g = Wy = mgy, \qquad V_e = \frac{1}{2}ks^2, \qquad V(q) = V_g(q) + V_e(q)$$

$$U_{1\text{-}2} = V(q_1) - V(q_2), \qquad \frac{dV}{dq} = 0$$

- $V_g = Wy$ assumes $+y$ upward from a fixed horizontal datum ($V_g > 0$ above, $< 0$ below). If $+y$ is downward, write $V_g = -Wy$.
- $V_e = \frac{1}{2}ks^2 \ge 0$ for both tension ($s > 0$) and compression ($s < 0$).

![[stat-8-03.png|420]]
*Gravitational potential energy sign relative to a horizontal datum (a) and elastic potential energy parabola $V_e = \frac{1}{2}ks^2$ (b). Hibbeler Figs. 11-12 and 11-13.*

### Stability tests at $dV/dq = 0$

- **Stable:** $\dfrac{d^2V}{dq^2} > 0$ (local minimum).
- **Unstable:** $\dfrac{d^2V}{dq^2} < 0$ (local maximum).
- **Inconclusive ($\dfrac{d^2V}{dq^2} = 0$):** Find the first nonzero higher derivative $V^{(n)}(q_{\text{eq}})$:
  - $n$ even and $V^{(n)} > 0$: **stable**.
  - $n$ odd, or $n$ even and $V^{(n)} < 0$: **unstable**.
  - All derivatives zero ($V$ constant on a neighborhood): **neutral**.
- **Rolling stability on a cylinder of radius $R$:** For a flat-bottomed body with center of gravity height $h_{\text{CG}}$ above the contact point, $y(\theta) = (R + h_{\text{CG}})\cos\theta + R\theta\sin\theta$, giving $V''(0) = mg(R - h_{\text{CG}})$. Stable if $h_{\text{CG}} < R$.

![[stat-8-04.png|420]]
*Second-derivative stability classification and higher-order rules (a), and potential-energy curve $V(\theta)$ for the uniform link with spring (Ex. 11.5) (b). Hibbeler Figs. 11-16 and 11-17.*

> [!tip] Quick fact Method of virtual displacements (this lesson) applies an imaginary $\delta q$ to find equilibrium forces or angles. Mechanics of Materials uses the method of virtual forces to find structural deflections.

## 3. Worked answers

### 1. Two-member linkage equilibrium angle (Hibbeler Ex. 11.1)

Given: two uniform links $DC, CB$, $L = 1\text{ m}$, $m = 10\text{ kg}$ each, $F = 25\text{ N}$ rightward at pin $B$, $g = 9.81\text{ m/s}^2$. $$W = (10\text{ kg})(9.81\text{ m/s}^2) = 98.1\text{ N}$$ $$x_B = 2\cos\theta\text{ m} \implies \delta x_B = -2\sin\theta,\delta\theta\text{ m}$$ $$y_w = 0.5\sin\theta\text{ m} \implies \delta y_w = 0.5\cos\theta,\delta\theta\text{ m}$$ $$\delta U = 2W,\delta y_w + F,\delta x_B = (98.1\cos\theta - 50\sin\theta),\delta\theta = 0$$ $$\tan\theta = \frac{98.1\text{ N}}{50\text{ N}} = 1.9620 \implies \boxed{\theta = 63.0^\circ}$$

### 2. Scissors linkage with linear spring (Hibbeler Ex. 11.2)

Given: half-link $0.3\text{ m}$, $k = 5\text{ kN/m}$, unstretched at $\theta_0 = 30^\circ$; find horizontal $P$ at $\theta = 60^\circ$. $$s = (0.3\text{ m})(\sin 60^\circ - \sin 30^\circ) = 0.10981\text{ m}$$ $$F_s = (5000\text{ N/m})(0.10981\text{ m}) = 549.04\text{ N}$$ $$x_B = 0.3\sin\theta\text{ m},\quad x_D = 0.9\sin\theta\text{ m}$$ $$\delta U = -F_s(0.3\cos\theta,\delta\theta) + P(0.9\cos\theta,\delta\theta) = 0$$ $$P = \frac{F_s}{3} = \frac{549.04\text{ N}}{3} = \boxed{183\text{ N}}$$

### 3. Four-bar parallel linkage with couple (Hibbeler Ex. 11.3)

Given: box $m = 10\text{ kg}$ on tray supported by parallel links $AB = CD = 0.45\text{ m}$ at $\theta = 60^\circ$, $g = 9.81\text{ m/s}^2$; find CCW couple $M$ on $AB$. $$W = (10\text{ kg})(9.81\text{ m/s}^2) = 98.1\text{ N}$$ $$y_E = 0.45\sin\theta + b\text{ m} \implies \delta y_E = 0.45\cos\theta,\delta\theta\text{ m}$$ $$\delta U = M,\delta\theta - W,\delta y_E = [M - (98.1\text{ N})(0.45\text{ m})\cos 60^\circ],\delta\theta = 0$$ $$M = (44.145\text{ N}\cdot\text{m})(0.5) = \boxed{22.1\text{ N}\cdot\text{m CCW}}$$

### 4. Punch press slider-crank force (Hibbeler Prob. 11-5)

Given: crank $r = 0.200\text{ m}$, rod $L = 0.600\text{ m}$, CW torque $M = 75\text{ N}\cdot\text{m}$, $\theta = 60^\circ$; find leftward ram force $F$. $$x_A = r\cos\theta + \sqrt{L^2 - r^2\sin^2\theta}$$ $$\frac{dx_A}{d\theta} = -r\sin\theta - \frac{r^2\sin\theta\cos\theta}{\sqrt{L^2 - r^2\sin^2\theta}}$$ $$\sqrt{L^2 - r^2\sin^2\theta} = \sqrt{(0.600\text{ m})^2 - (0.200\text{ m})^2\sin^2 60^\circ} = 0.57446\text{ m}$$ $$\frac{dx_A}{d\theta} = -0.17321 - 0.03015 = -0.20336\text{ m/rad}$$ $$\delta U = -M,\delta\theta - F,\delta x_A = 0 \implies F = \frac{75\text{ N}\cdot\text{m}}{0.20336\text{ m}} = \boxed{369\text{ N}}$$

### 5. Scissors jack screw force (Hibbeler Prob. 11-2)

Given: two stacked X-tiers, link length $L$, angle $\theta = 30^\circ$, vertical load $P = 4.0\text{ kN}$. $$x_B = L\cos\theta \implies \delta x_B = -L\sin\theta,\delta\theta$$ $$y_C = 2L\sin\theta \implies \delta y_C = 2L\cos\theta,\delta\theta$$ $$\delta U = -F_{\text{screw}}(-L\sin\theta,\delta\theta) - P(2L\cos\theta,\delta\theta) = 0 \implies F_{\text{screw}} = 2P\cot\theta$$ $$F_{\text{screw}} = 2(4.0\text{ kN})\cot 30^\circ = \boxed{13.86\text{ kN}}$$

### 6. Uniform link with spring stability (Hibbeler Ex. 11.5)

Given: $l = 0.6\text{ m}$, $m = 10\text{ kg}$, $k = 200\text{ N/m}$, unstretched at $\theta = 0^\circ$ (vertical wall); find equilibrium angles on $[0^\circ, 90^\circ]$ and stability. $$W = (10\text{ kg})(9.81\text{ m/s}^2) = 98.1\text{ N}$$ $$V(\theta) = \frac{1}{2}kl^2(1 - \cos\theta)^2 + \frac{Wl}{2}\cos\theta$$ $$\frac{dV}{d\theta} = l\left[kl(1 - \cos\theta) - \frac{W}{2}\right]\sin\theta = 0 \implies \theta_1 = 0^\circ,\quad \cos\theta_2 = 1 - \frac{98.1}{2(200)(0.6)} = 0.59125$$ $$\theta_2 = \cos^{-1}(0.59125) = 53.75^\circ$$ $$\frac{d^2V}{d\theta^2} = kl^2(\cos\theta - \cos 2\theta) - \frac{Wl}{2}\cos\theta$$ $$\left.\frac{d^2V}{d\theta^2}\right|_{0^\circ} = -29.43\text{ J/rad}^2 < 0,\qquad \left.\frac{d^2V}{d\theta^2}\right|_{53.75^\circ} = +46.83\text{ J/rad}^2 > 0$$ $$\boxed{\theta_1 = 0^\circ\text{ (unstable)},\quad \theta_2 = 53.8^\circ\text{ (stable)}}$$

### 7. Polynomial potential function (Hibbeler Prob. 11-26)

Given: $V(x) = (20x^3 - 10x^2 - 25x - 10)\text{ ft}\cdot\text{lb}$ ($x$ in $\text{ft}$). $$\frac{dV}{dx} = 60x^2 - 20x - 25 = 0 \implies (6x - 5)(2x + 1) = 0 \implies x_1 = \frac{5}{6}\text{ ft},\quad x_2 = -\frac{1}{2}\text{ ft}$$ $$\frac{d^2V}{dx^2} = 120x - 20$$ $$V''(5/6) = +80.0\text{ lb/ft} > 0,\qquad V''(-1/2) = -80.0\text{ lb/ft} < 0$$ $$\boxed{x_1 = 0.833\text{ ft (stable)},\quad x_2 = -0.500\text{ ft (unstable)}}$$

## 4. Traps

- **Degrees instead of radians:** Always insert $\delta\theta$ and $\theta$ in radians when evaluating $M,\delta\theta$ or arc length $s = r\theta$. Using degrees inflates spring stretch by $180/\pi \approx 57.3$.
- **Work vs. moment units:** Both carry $\text{N}\cdot\text{m}$ or $\text{ft}\cdot\text{lb}$, yet moment is a vector and work is a scalar. Multiply a couple moment by $\delta\theta$ (rad) before adding it to force-times-displacement work.
- **Including non-working reactions:** Fixed pin forces and smooth roller/collar normals do zero virtual work under compatible displacements. Adding them introduces false unknowns.
- **Moving origin:** Measure every position coordinate $s_i$ from a fixed pin or fixed axis, parallel to its force's line of action.
- **Double negation:** If $\mathbf{F}$ points along $+x$, write $+F,\delta x$ and let calculus supply the negative sign when differentiating $\cos\theta$ ($\delta(L\cos\theta) = -L\sin\theta,\delta\theta$).
- **Non-zero unstretched spring angle:** Use $s = l(\theta) - l(\theta_0)$, not $l(\theta)$.
- **Negative elastic energy:** $V_e = \frac{1}{2}ks^2$ is always $\ge 0$, even in compression ($s < 0$).
- **Inverted gravity datum sign:** $V_g = Wy$ requires $+y$ upward. If your coordinate $y$ points downward, use $V_g = -Wy$.
- **Declaring $V'' = 0$ neutral:** Check higher derivatives first. A quartic well $V(x) = cx^4$ ($c > 0$) has $V''(0) = 0$ but is stable ($V^{(4)}(0) > 0$). Neutral requires $V$ to be constant over a neighborhood.
- **Ignoring dry friction:** Friction is non-conservative and cannot enter $V(q)$; include it explicitly in $\delta U = 0$ when surfaces are rough.
- **Double-counting a spring between two moving pins:** One spring connecting pins $D$ and $E$ stores one energy term $\frac{1}{2}k(x_E - x_D - l_0)^2$, not two.
- **Block height vs. CG height on a curved surface:** For a uniform block of height $h$ on a cylinder of radius $R$, $h_{\text{CG}} = h/2$, so stability ($h_{\text{CG}} < R$) gives $h < 2R$, not $h < R$.
