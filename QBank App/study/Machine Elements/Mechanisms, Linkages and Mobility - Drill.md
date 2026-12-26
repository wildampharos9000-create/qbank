---
type: drill-set
generated: drill_to_md
drill: melem-mechanisms-linkages-and-mobility
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Elements
semester: 3rd Year - 2nd Semester
topic: "Mechanisms, Linkages and Mobility"
companion: "[[Mechanisms, Linkages and Mobility - Reviewer]]"
tags:
  - drill
---
# Mechanisms, Linkages and Mobility - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Mechanisms, Linkages and Mobility - Reviewer]].

## Formulas from memory

> [!question]- MLM1F1. Gruebler's equation for the mobility $M$ of a planar mechanism
> $$M = 3(N - 1) - 2J_1 - J_2$$ where $N$ is the number of links (frame included), $J_1$ is the number of one-freedom (lower) joints, and $J_2$ is the number of two-freedom (higher) joints.

> [!question]- MLM1F2. Kutzbach's equation for the mobility $M$ of a spatial mechanism
> $$M = 6(N - 1) - 5J_1 - 4J_2 - 3J_3 - 2J_4 - J_5$$ where $N$ includes the frame and $J_k$ is the number of joints permitting $k$ degrees of freedom.

> [!question]- MLM1F3. Link-joint relation for a closed planar $M = 1$ mechanism with all lower pairs, and total instant centers for $N$ links
> $$J = \frac{3}{2}N - 2 \quad \text{or} \quad N = \frac{2}{3}(J + 2)$$ and the number of instant centers is $$N_{\text{ic}} = \frac{N(N - 1)}{2}$$

> [!question]- MLM1F4. Pure rolling contact speed ratio, external/internal center distances, and 3-cylinder chain span $C_{AC}$
> $$\frac{N_1}{N_2} = \frac{D_2}{D_1}, \qquad C_{\text{ext}} = \frac{D_1 + D_2}{2}, \qquad C_{\text{int}} = \frac{D_2 - D_1}{2}, \qquad C_{AC} = r_A + 2r_B + r_C$$

> [!question]- MLM1F5. Grashof's law condition for continuous relative rotation in a planar four-bar linkage
> $$s + l \le p + q$$ where $s$ is the shortest link, $l$ is the longest link, and $p, q$ are the two intermediate link lengths.

> [!question]- MLM1F6. Quick-return time ratio $Q$ and return-stroke crank angle $\alpha$ for crank-and-slotted-lever and Whitworth mechanisms
> $$Q = \frac{360^\circ - \alpha}{\alpha}, \qquad \cos\frac{\alpha}{2} = \frac{r}{d}\ (\text{slotted lever}), \qquad \cos\frac{\alpha}{2} = \frac{d}{r}\ (\text{Whitworth})$$ where $r$ is the crank radius and $d$ is the fixed center distance.

> [!question]- MLM1F7. Stroke and time ratio $Q$ of an offset slider-crank mechanism (crank $r$, rod $l$, offset $e$)
> $$\text{stroke} = \sqrt{(l + r)^2 - e^2} - \sqrt{(l - r)^2 - e^2}, \qquad Q = \frac{180^\circ + \delta}{180^\circ - \delta}$$ where $\delta = \arcsin\left(\frac{e}{l - r}\right) - \arcsin\left(\frac{e}{l + r}\right)$. For an in-line slider-crank ($e = 0$), $\text{stroke} = 2r$.

> [!question]- MLM1F8. Scotch yoke peak velocity and acceleration, and Oldham coupling peak disc sliding speed
> Scotch yoke: $v_{\max} = r\omega$ and $a_{\max} = r\omega^2$ (simple harmonic motion $x = r\cos\theta$). Oldham coupling: $v_{\max} = \omega e$, where $e$ is the parallel shaft offset.

> [!question]- MLM1F9. Toggle mechanism output force $P$ and mechanical advantage for knee load $F$ at link angle $\alpha$
> $$P = \frac{F}{2\tan\alpha}, \qquad \text{MA} = \frac{P}{F} = \frac{1}{2\tan\alpha}$$

> [!question]- MLM1F10. Fundamental condition for correct steering and rear-axle center turning radius $R$
> $$\cot\delta_o - \cot\delta_i = \frac{b}{\ell}, \qquad R = \frac{\ell}{\tan\delta_i} + \frac{b}{2}$$ where $\delta_i, \delta_o$ are inner and outer front-wheel steering angles, $b$ is pivot spacing, and $\ell$ is wheelbase.

> [!question]- MLM1F11. External Geneva wheel crank radius $a$, slot-bottom distance $b$, indexing time fraction, and max speed ratio (for $n$ slots, center distance $C$)
> With $\lambda = \sin(\pi/n)$: $$a = C\sin\frac{\pi}{n}, \quad b = C\cos\frac{\pi}{n}, \quad \frac{t_{\text{index}}}{t_{\text{cycle}}} = \frac{n - 2}{2n}, \quad \left(\frac{\omega_2}{\omega_1}\right)_{\max} = \frac{\lambda}{1 - \lambda}$$

> [!question]- MLM1F12. Hooke's joint instantaneous speed ratio, max/min driven speeds, and total speed fluctuation (shaft angle $\beta$)
> $$\frac{\omega_2}{\omega_1} = \frac{\cos\beta}{1 - \cos^2\theta_1\sin^2\beta}, \quad \omega_{2,\max} = \frac{\omega_1}{\cos\beta}, \quad \omega_{2,\min} = \omega_1\cos\beta, \quad \frac{\omega_{2,\max} - \omega_{2,\min}}{\omega_1} = \sin\beta\tan\beta$$


## Problems with fresh numbers

### MLM1P1

A closed planar mechanism uses only one-freedom lower pairs ($J_2 = 0$) and has $J_1 = 7$ joints. It is designed to operate as a constrained mechanism with mobility $M = 1$.

> [!question]- Part 1. Find the required number of links $N$ (including the frame).
> **Hint**
>
> Set $M = 1$ and $J_2 = 0$ in Gruebler's equation: $N = \frac{2}{3}(J_1 + 2)$.
>
> **Work**
>
> $N = \frac{2}{3}(7 + 2) = 6$ links
>
> **Answer:** $N = 6.000$ links

> [!question]- Part 2. Find the total number of instant centers for this mechanism.
> **Hint**
>
> $N_{\text{ic}} = N(N - 1)/2$.
>
> **Work**
>
> $N_{\text{ic}} = (6)(6 - 1)/2 = 15$
>
> **Answer:** $N_ic = 15.00$ centers

### MLM1P2

Two parallel shafts are connected by friction cylinders in pure rolling contact with a speed ratio $N_1/N_2 = 2.75$. The smaller (faster) cylinder has diameter $D_1 = 22$ cm.

> [!question]- Part 1. Find the center distance if the cylinders turn in the same direction (internal contact).
> **Hint**
>
> $D_2 = (N_1/N_2) D_1$ and $C_{\text{int}} = (D_2 - D_1)/2$.
>
> **Work**
>
> $D_2 = (2.75)(22) = 60.50\text{ cm}$; $C_{\text{int}} = (60.50 - 22)/2 = 19.25\text{ cm}$
>
> **Answer:** $C_int = 19.25$ cm

> [!question]- Part 2. Find the center distance if the same two cylinders roll in opposite directions (external contact).
> **Hint**
>
> $C_{\text{ext}} = (D_1 + D_2)/2$.
>
> **Work**
>
> $C_{\text{ext}} = (22 + 60.50)/2 = 41.25\text{ cm}$
>
> **Answer:** $C_ext = 41.25$ cm

### MLM1P3

Three friction cylinders A, B, and C roll in a straight row without slip at speed ratio $N_A : N_B : N_C = 5 : 3 : 1$. Cylinder A has diameter $D_A = 16$ cm.

> [!question]- Part 1. Find the diameter of the middle cylinder B.
> **Hint**
>
> Diameters are inversely proportional to speeds: $D_B = D_A (N_A / N_B)$.
>
> **Work**
>
> $D_B = 16 \times (5 / 3) = 26.67\text{ cm}$
>
> **Answer:** $D_B = 26.67$ cm

> [!question]- Part 2. Find the center-to-center distance from cylinder A to cylinder C.
> **Hint**
>
> Include the full diameter of the middle cylinder: $C_{AC} = D_A/2 + D_B + D_C/2$.
>
> **Work**
>
> $D_C = 16(5/1) = 80.00\text{ cm}$; $C_{AC} = 16/2 + 26.67 + 80.00/2 = 74.67\text{ cm}$
>
> **Answer:** $C_AC = 74.67$ cm

### MLM1P4

A shaper crank-and-slotted-lever quick-return mechanism has fixed center distance $d = 120$ mm, crank radius $r = 45$ mm, slotted-lever length to the ram pin $R = 400$ mm, and crank speed $N_c = 20$ rpm.

> [!question]- Part 1. Find the time ratio $Q$ (cutting time to return time).
> **Hint**
>
> $\alpha = 2\arccos(r/d)$ in degrees and $Q = (360^\circ - \alpha)/\alpha$.
>
> **Work**
>
> $\alpha = 2\arccos(45/120) = 135.95^\circ$; $Q = (360 - 135.95)/135.95 = 1.648$
>
> **Answer:** $Q = 1.648$

> [!question]- Part 2. Find the duration of one cutting stroke in seconds.
> **Hint**
>
> $t_{\text{cut}} = \frac{360^\circ - \alpha}{360^\circ} \cdot \frac{60}{N_c}$.
>
> **Work**
>
> $t_{\text{cut}} = \frac{360 - 135.95}{360} \cdot \frac{60}{ 20 } = 1.867\text{ s}$
>
> **Answer:** $t_cut = 1.867$ s

> [!question]- Part 3. Find the approximate ram stroke in mm.
> **Hint**
>
> $\text{stroke} = 2R\sin\beta = 2R(r/d)$.
>
> **Work**
>
> $\text{stroke} = 2(400)(45/120) = 300.0\text{ mm}$
>
> **Answer:** $S = 300.0$ mm

### MLM1P5

A shaft turning at 600 rpm drives both a Scotch yoke of crank radius $r = 55$ mm and an Oldham coupling connecting two parallel shafts offset by $e = 20$ mm.

> [!question]- Part 1. Find the peak velocity and peak acceleration of the Scotch yoke.
> **Hint**
>
> $\omega = 2\pi N/60$, $v_{\max} = r\omega$, and $a_{\max} = r\omega^2$ (convert $r$ to m).
>
> **Work**
>
> $\omega = 2\pi(600)/60 = 62.832\text{ rad/s}$; $v_{\max} = (55/1000)(62.832) = 3.456\text{ m/s}$; $a_{\max} = (55/1000)(62.832)^2 = 217.13\text{ m/s}^2$
>
> **Answer:** $v_max = 3.456$ m/s; $a_max = 217.13$ m/s^2

> [!question]- Part 2. Find the peak sliding speed of the Oldham coupling disc center.
> **Hint**
>
> $v_{\text{old}} = \omega e$ (convert $e$ to m).
>
> **Work**
>
> $v_{\text{old}} = (62.832)(20/1000) = 1.257\text{ m/s}$
>
> **Answer:** $v_old = 1.257$ m/s

### MLM1P6

A vehicle has a wheelbase $\ell = 3.2$ m and front-wheel steering pivot spacing $b = 1.2$ m. During a low-speed turn, the inner front wheel is steered to $\delta_i = 24^\circ$.

> [!question]- Part 1. Find the theoretically correct outer-wheel steering angle $\delta_o$ in degrees.
> **Hint**
>
> Use $\cot\delta_o = \cot\delta_i + b/\ell$, then $\delta_o = \arctan(1/\cot\delta_o)$.
>
> **Work**
>
> $\cot\delta_o = \cot24^\circ + 1.2/3.2 = 2.6210$; $\delta_o = \arctan(1/2.6210) = 20.88^\circ$
>
> **Answer:** $delta_o = 20.88$ deg

> [!question]- Part 2. Find the turning radius $R$ of the center of the rear axle in meters.
> **Hint**
>
> $R = \ell/\tan\delta_i + b/2$.
>
> **Work**
>
> $R = 3.2/\tan24^\circ + 1.2/2 = 7.787\text{ m}$
>
> **Answer:** $R = 7.787$ m

### MLM1P7

An external Geneva wheel has $n = 6$ slots, a center distance $C = 140$ mm, and a driving crank rotating at $N_1 = 60$ rpm.

> [!question]- Part 1. Find the crank pin radius $a$ and the slot-bottom distance $b$ in mm.
> **Hint**
>
> $a = C\sin(\pi/n)$ and $b = C\cos(\pi/n)$.
>
> **Work**
>
> $a = 140\sin(\pi/6) = 70.00\text{ mm}$; $b = 140\cos(\pi/6) = 121.24\text{ mm}$
>
> **Answer:** $a = 70.00$ mm; $b = 121.24$ mm

> [!question]- Part 2. Find the indexing time per cycle (in s) and the maximum angular speed of the Geneva wheel (in rad/s).
> **Hint**
>
> $t_{\text{idx}} = \frac{n - 2}{2n}\frac{60}{N_1}$ and $\omega_{2,\max} = \omega_1\frac{\lambda}{1 - \lambda}$ with $\lambda = \sin(\pi/n)$.
>
> **Work**
>
> $t_{\text{idx}} = \frac{6 - 2}{2(6)}\frac{60}{60} = 0.333\text{ s}$; $\omega_1 = 6.283\text{ rad/s}$, $\omega_{2,\max} = 6.283 \cdot \frac{ 0.5000 }{1 - 0.5000 } = 6.283\text{ rad/s}$
>
> **Answer:** $t_idx = 0.3333$ s; $omega_2max = 6.283$ rad/s

### MLM1P8

A single Hooke's (universal) joint connects two shafts at an angle $\beta = 24^\circ$, with the driving shaft running at $n_1 = 400$ rpm.

> [!question]- Part 1. Find the maximum driven-shaft speed $n_{2,\max}$ and the total speed fluctuation $\Delta n = n_{2,\max} - n_{2,\min}$ in rpm.
> **Hint**
>
> $n_{2,\max} = n_1/\cos\beta$ and $\Delta n = n_1\sin\beta\tan\beta$.
>
> **Work**
>
> $n_{2,\max} = 400/\cos24^\circ = 437.9\text{ rpm}$; $\Delta n = 400\sin24^\circ\tan24^\circ = 72.4\text{ rpm}$
>
> **Answer:** $n_2max = 437.9$ rpm; $Delta_n = 72.44$ rpm

> [!question]- Part 2. Find the instantaneous driven speed $n_2$ when the driving yoke is at $\theta_1 = 30^\circ$ from the plane of the two shafts.
> **Hint**
>
> $n_2 = n_1 \frac{\cos\beta}{1 - \cos^2\theta_1\sin^2\beta}$.
>
> **Work**
>
> $n_2 = 400 \cdot \frac{\cos24^\circ}{1 - \cos^230^\circ\sin^224^\circ} = 417.2\text{ rpm}$
>
> **Answer:** $n_2 = 417.2$ rpm


## Terms

> [!question]- MLM1T1. Link (and binary, ternary, quaternary links)
> A rigid body (or rigid intermediate connector that can push or pull) carrying one or more joints to connect with other members in a kinematic chain. Named by joint count: binary (2), ternary (3), quaternary (4).

> [!question]- MLM1T2. Mechanism vs. machine vs. structure
> A mechanism transforms motion through compelled relative motion ($M \ge 1$). A machine combines mechanisms to transform, transmit, or use energy, load, or motion. A structure carries loads with no relative motion ($M \le 0$).

> [!question]- MLM1T3. Lower pair vs. higher pair
> A lower pair has surface contact where one element encloses the other (revolute, prismatic, screw, cylindrical, spherical, planar). A higher pair has point or line contact (cam and follower, gear teeth, wheel on a rail).

> [!question]- MLM1T4. Form closure vs. force closure
> Form closure (self-closed pair) keeps joint elements together by geometry alone (shaft in a bearing). Force closure requires an external force, spring, or gravity to maintain contact (spring-loaded cam follower).

> [!question]- MLM1T5. Kinematic chain and kinematic inversion
> A kinematic chain is an assembly of links and joints; fixing one link turns it into a mechanism. A kinematic inversion is a different mechanism obtained by fixing a different link of the same kinematic chain.

> [!question]- MLM1T6. Mobility ($M$) and idle freedom
> Mobility is the number of independent inputs (degrees of freedom) needed to fix the position of every link. An idle freedom is an extra degree of freedom counted by the mobility equation that does not affect output motion (such as roller spin on a cam follower).

> [!question]- MLM1T7. Grashof mechanism and drag-link mechanism
> A Grashof mechanism ($s + l < p + q$) is a four-bar linkage in which at least one link can make a full rotation relative to the other three. A drag-link (double-crank) mechanism is the Grashof inversion with the shortest link fixed so both side cranks rotate fully.

> [!question]- MLM1T8. Instant center (centro / virtual center)
> A point common to two bodies in relative plane motion at which their velocities are equal, so one body instantaneously rotates about the other at that point.

> [!question]- MLM1T9. Quick-return mechanism and time ratio $Q$
> A mechanism (used in shapers and slotters) that drives a ram forward slowly during cutting and returns it quickly at constant input speed. The time ratio $Q$ is cutting-stroke time divided by return-stroke time ($Q > 1$).

> [!question]- MLM1T10. Toggle mechanism
> A linkage operated near its dead-center (collinear) position where a small input force produces a very large output force at the cost of a very small output travel (used in rock crushers and toggle clamps).

> [!question]- MLM1T11. Geneva wheel (Maltese cross) and locking arc
> An intermittent-motion mechanism whose slotted wheel turns $360^\circ/n$ per driving-crank revolution via tangential pin entry, then dwells while a circular locking arc on the crank disc holds it stationary.

> [!question]- MLM1T12. Constant-velocity (homokinetic) joint
> A shaft coupling (such as Rzeppa, tripod, or double Cardan) that transmits equal instantaneous angular velocity across an angle by keeping its drive points in the plane bisecting the angle between the two shafts.


## Theory check

> [!question]- MLM1C1. Why must the number of links $N$ be even for a closed planar $M = 1$ mechanism with all lower pairs, and what is the minimum closed chain?
> From $3(N - 1) - 2J_1 = 1$, $J_1 = \frac{3}{2}N - 2$; for $J_1$ to be an integer, $N$ must be even (4, 6, 8, ...). The minimum closed one-freedom chain with all lower pairs has 4 links and 4 turning pairs.

> [!question]- MLM1C2. How do you count (a) the frame, (b) a pin shared by $k$ links, and (c) a cam roller follower in Gruebler's equation?
> (a) Count the frame once in $N$ regardless of how many ground pivots it has. (b) A pin joining $k$ links counts as $k - 1$ revolute ($J_1$) joints. (c) A roller is a separate link whose spin adds 1 idle freedom, giving $M = 2$ as counted and useful mobility $M = 1$.

> [!question]- MLM1C3. Why do coupled locomotive drive wheels (three equal parallel cranks with one coupling rod) move freely even though Gruebler's equation gives $M = 0$?
> Equal crank lengths and equal axle spacing make the third crank a redundant constraint forming parallelograms, so the real mobility is $M = 1$. Because this relies on exact geometry, tiny length errors cause binding unless clearance or flexibility is provided.

> [!question]- MLM1C4. For a Grashof four-bar ($s + l < p + q$), how does the fixed link select the inversion, and what occurs when $s + l = p + q$?
> Fixing a link adjacent to $s$ gives a crank-rocker; fixing $s$ gives a double-crank (drag-link); fixing the link opposite $s$ gives a Grashof double-rocker. When $s + l = p + q$, it is a change-point mechanism where all four links can align collinearly and the output branch becomes undetermined without a flywheel or secondary phase link.

> [!question]- MLM1C5. Which link of the slider-crank chain is fixed to produce the Whitworth quick-return vs. the crank-and-slotted-lever quick-return, and which machine uses each?
> Fixing the crank ($d < r$) gives the Whitworth quick-return, widely used in slotting machines (slotters). Fixing the connecting rod ($r < d$) gives the crank-and-slotted-lever mechanism, used in shaping machines (shapers).

> [!question]- MLM1C6. In a shaper's crank-and-slotted-lever mechanism, how do you lengthen the ram stroke without changing the lever, and how does the time ratio $Q$ change?
> Increase the crank pin radius $r$, since ram stroke $2R(r/d)$ is proportional to $r$. Raising $r/d$ reduces the return crank angle $\alpha = 2\arccos(r/d)$, which increases the time ratio $Q = (360^\circ - \alpha)/\alpha$.

> [!question]- MLM1C7. Identify the three inversions of the double-slider chain by what the fixed link carries and what output each produces.
> Elliptical trammel (fixed link carries both sliding slots): a point on the bar traces an ellipse and the midpoint traces a circle. Scotch yoke (fixed link carries one turning and one sliding pair): converts rotation to pure simple harmonic motion. Oldham coupling (fixed link carries both turning pairs): connects parallel offset shafts at equal angular speed.

> [!question]- MLM1C8. Distinguish exact straight-line mechanisms from approximate four-bar straight-line mechanisms with examples of each.
> Exact mechanisms trace a mathematically straight line (Peaucellier-Lipkin 8-link inversor with revolute joints only, Hart's inversor, and Scott Russell with one slider). Approximate four-bars use a nearly straight segment of a coupler curve (Watt, Chebyshev, Roberts, and Hoeken).

> [!question]- MLM1C9. Why is the Ackermann steering gear preferred in vehicles over the Davis steering gear despite Davis being theoretically exact?
> Davis uses sliding pairs that wear rapidly and add weight, whereas Ackermann is a four-bar trapezoid using only turning pairs, making it simpler, lighter, and more durable while giving an acceptable low-speed approximation.

> [!question]- MLM1C10. What two conditions make a double Hooke's joint transmit constant angular velocity, and what happens if the intermediate-shaft yokes are set $90^\circ$ apart?
> The intermediate shaft must make equal angles with the input and output shafts ($\beta_1 = \beta_2$) and both yokes on the intermediate shaft must lie in the same plane. Setting the yokes $90^\circ$ apart causes the speed fluctuations of the two joints to add instead of cancel.
