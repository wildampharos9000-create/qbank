---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
drill: melem-cams-and-followers
board-subject: MD
tags:
  - machine-elements
  - reviewer
  - cams
  - followers
  - svaj
  - pressure-angle
---

# Cams and Followers - Reviewer

> [!abstract] What this lesson asks for
> - Cam and follower classification, pair type, closure, and nomenclature (trace point, pitch curve, base and prime circles, pitch point, pressure angle)
> - Displacement and SVAJ diagrams, the fundamental law of cam design, and choosing among the seven standard motion programs
> - Peak velocity, acceleration, and jerk calculations in SI and English units, plus maximum cam speed for an acceleration limit
> - Pressure angle, favourable follower offset, minimum prime-circle sizing, and involute cam rotation for a given rise
> - Profile generation, pitch-curve radius of curvature, undercutting check, flat-faced follower sizing, and roller contact width
> - Follower spring preload, contact-force margin, and jump speed

Full treatment, derivations, and all eleven worked examples: [[Cams and Followers]].

## 1. Terms

- **Cam and follower pair:** A higher pair (point or line contact) that converts continuous cam rotation or translation into reciprocating or oscillating follower motion. A cam, follower, and frame have one degree of freedom ($F=3(3-1)-2(2)-1=1$); adding a roller adds its idle spin ($F=2$). Unlike a linkage, a cam holds an exact dwell.
- **Closure:** A cam only pushes. **Force closure** uses a spring or gravity to keep contact; **form closure** (positive drive) uses a groove or conjugate cam pair to constrain both directions.
- **Trace point:** Reference point of the follower (knife edge, roller center, or spherical-face center) that traces the pitch curve.
- **Pitch curve:** Path of the trace point relative to the cam. For a knife-edge follower it equals the cam profile; for a roller follower the profile lies inward by $R_r$.
- **Prime circle ($R_p$) and base circle ($R_b$):** Prime circle is the smallest circle tangent to the pitch curve; base circle is the smallest circle tangent to the cam profile. For a roller follower $R_p=R_b+R_r$; for knife-edge and flat-faced followers the two circles coincide.
- **Lift ($h$):** Total follower displacement (stroke, throw) from lowest to highest position.
- **Pressure angle ($\phi$):** Angle between the follower stroke line and the normal to the pitch curve at the trace point. Limit is $30^\circ$ on the driven stroke for translating followers (35 to 45 degrees for oscillating followers depending on the text).
- **Pitch point and cam angle:** In Philippine board vocabulary (Khurmi and Gupta), the pitch point is where pressure angle is greatest. Cam angle is the rotation angle for a definite follower displacement; the angle of action is total rotation from rise start to return end.
- **Fundamental law of cam design:** Displacement, velocity, and acceleration must be continuous across the entire cycle, including dwell joints, so jerk stays finite everywhere.
- **Undercutting:** Material removal when roller radius exceeds minimum convex pitch-curve radius ($\rho_{p,\min}<R_r$), causing a cusp or self-intersecting profile.
- **Follower jump:** Separation of a spring-closed follower from the cam when inertia force exceeds spring force ($N<0$) during deceleration.

| Basis | Common types |
| :---- | :---- |
| Cam family | **Disk (radial, plate):** follower moves perpendicular to cam axis; **Cylindrical (barrel):** parallel to axis; **Translating (wedge):** sliding plate |
| Follower contact | **Knife-edge** (high wear), **roller** (rolling contact, standard), **flat-faced / mushroom** ($\phi=0$, compact), **spherical-faced** |
| Follower path | **Translating** (reciprocating) or **oscillating** (pivoted arm); **radial** (through cam center) or **offset** (distance $\varepsilon$) |

*Cam and follower classifications used in board definitions.*

![[8.3-03-cam-nomenclature.png|420]]
*Disk cam with roller follower: trace point, pitch curve, base and prime circles, lift, roller, instantaneous center $I$, and pressure angle $\phi$. Source: reading pack.*

## 2. Formulas

### Timing and peak motion values

Lift $h$, cam speed $N$ (rpm), $\omega=2\pi N/60$ (rad/s), segment angle $\beta$ (rad), normalized angle $x=\theta/\beta$, segment time $T=\beta/\omega=\beta^\circ/(6N)$ (s).

$$v=\omega\frac{ds}{d\theta},\qquad a=\omega^2\frac{d^2s}{d\theta^2},\qquad j=\omega^3\frac{d^3s}{d\theta^3}$$

$$v_{\max}=C_v\frac{h\omega}{\beta}=C_v\frac{h}{T},\qquad a_{\max}=C_a\frac{h\omega^2}{\beta^2}=C_a\frac{h}{T^2},\qquad j_{\max}=C_j\frac{h\omega^3}{\beta^3}$$

Return segments use $s_{\text{ret}}=h[1-f(x)]$ with the same magnitudes.

| Program | Rise $s/h$ | $C_v$ | $C_a$ | $C_j$ | Law (with dwells) |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Uniform velocity | $x$ | 1 | $\infty$ | $\infty$ | No |
| Parabolic | $2x^2$ ($x\le\tfrac12$); $1-2(1-x)^2$ ($x\ge\tfrac12$) | 2 | 4 | $\infty$ | No (3 jumps) |
| SHM | $(1-\cos\pi x)/2$ | $\pi/2=1.571$ | $\pi^2/2=4.935$ | $\pi^3/2$ inside, $\infty$ ends | No at dwells |
| Cycloidal | $x-\sin(2\pi x)/(2\pi)$ | 2 | $2\pi=6.283$ | $4\pi^2=39.48$ | Yes |
| Mod. trapezoid | piecewise sine and constant $a$ | 2 | 4.888 | 61.43 | Yes |
| 3-4-5 polynomial | $10x^3-15x^4+6x^5$ | 1.875 | $10/\sqrt{3}=5.774$ | 60.00 | Yes |
| 4-5-6-7 polynomial | $35x^4-84x^5+70x^6-20x^7$ | 2.1875 | 7.513 | 52.50 | Yes (0 end jerk) |

*Peak coefficients for standard rest-to-rest motion programs. For a rise-return cam with no dwell, double SHM matches end accelerations.*

![[8.3-06-svaj-program-comparison.png|420]]
*Normalized SVAJ curves comparing standard rest-to-rest programs (parabolic jerk omitted because it is impulsive). Source: reading pack.*

> [!tip] Quick fact Memorize **parabolic (2, 4)**, **SHM ($\pi/2$, $\pi^2/2$)**, and **cycloidal (2, $2\pi$)**. Acceleration ratio is $4:4.93:6.28$. Divide English acceleration in $\text{in/s}^2$ by $386.1$ to get $g$.

### Pressure angle, prime circle, and involute cam

Offset $\varepsilon$ (positive when stroke line lies on the same side of cam center $O$ as instantaneous center $I$ during rise):

$$\tan\phi=\frac{ds/d\theta-\varepsilon}{s+\sqrt{R_p^2-\varepsilon^2}}\qquad\text{Radial }(\varepsilon=0):\quad \tan\phi=\frac{ds/d\theta}{s+R_p}$$

$$R_{p,\min}=\max_{0\le x\le 1}\left[\frac{ds/d\theta}{\tan\phi_{\max}}-s\right]\qquad\text{Uniform: }R_p=\frac{h}{\beta\tan\phi_{\max}}\qquad\text{Involute: }s=R_b\theta$$

![[8.3-07-pressure-angle-geometry.png|420]]
*Pressure-angle geometry of an offset roller follower showing the common normal through instantaneous center $I$ at distance $ds/d\theta$. Source: reading pack.*

### Curvature, flat-faced follower, and roller contact

Pitch-curve radius of curvature with $r=R_p+s$, $r'=ds/d\theta$, $r''=d^2s/d\theta^2$ (convex $\rho_p>0$, concave $\rho_p<0$):

$$\rho_p=\frac{(r^2+r'^2)^{3/2}}{r^2+2r'^2-r,r''}\qquad \rho_c=\rho_p-R_r\qquad\text{No undercut: }\rho_{p,\min}>R_r$$

- **Flat-faced follower:** $\phi=0$; profile radius $\rho=R_b+s+s''>0$ (cannot follow concave profile); face half-width $\ge(ds/d\theta)_{\max}=C_vh/\beta$.
- **Roller-cam contact width:** $b=\frac{NP}{K_c}\left(\frac{1}{r_1}+\frac{1}{r_2}\right)$ with factor of safety $N$, normal load $P$ (lb), load-stress factor $K_c$ (psi), roller radius $r_1=d/2$ (in.), and cam profile radius $r_2=\rho_c$ (in.).

![[8.3-12-undercutting.png|420]]
*Same pitch curve ($R_p=30\text{ mm}$, $h=25\text{ mm}$, $60^\circ$ cycloidal rise) with $8\text{ mm}$ and $22\text{ mm}$ rollers; the larger roller forms a cusp. Source: reading pack.*

### Follower dynamics and jump

Effective follower mass $m$ (kg), spring rate $k$ (N/m), preload compression $\delta_0$ (m) at bottom of stroke:

$$N(\theta)=m,a(\theta)+k[\delta_0+s(\theta)]\ge 0\qquad \omega_n=\sqrt{\frac{k}{m}}$$

![[8.3-13-follower-jump.png|420]]
*Contact force during a cycloidal rise ($m=0.8\text{ kg}$, $k=4\text{ N/mm}$, $\delta_0=5\text{ mm}$, $h=15\text{ mm}$) showing separation at $400$ and $500\text{ rpm}$. Source: reading pack.*

## 3. Worked answers

**1. Cycloidal rise and return peaks (300 rpm, $h=30\text{ mm}$, rise $90^\circ$, return $120^\circ$).**

- $\omega=2\pi(300)/60=31.416\text{ rad/s}$; $\beta_{\text{rise}}=1.5708\text{ rad}$; $\beta_{\text{ret}}=2.0944\text{ rad}$
- Rise $v_{\max}=2(0.030)(31.416)/1.5708=\boxed{1.200\text{ m/s}}$
- Rise $a_{\max}=2\pi(0.030)(31.416)^2/(1.5708)^2=\boxed{75.4\text{ m/s}^2}$
- Rise $j_{\max}=4\pi^2(0.030)(31.416)^3/(1.5708)^3=\boxed{9.47\text{ km/s}^3}$
- Return $v_{\max}=2(0.030)(31.416)/2.0944=\boxed{0.900\text{ m/s}}$
- Return $a_{\max}=2\pi(0.030)(31.416)^2/(2.0944)^2=\boxed{42.4\text{ m/s}^2}$
- Return $j_{\max}=4\pi^2(0.030)(31.416)^3/(2.0944)^3=\boxed{4.00\text{ km/s}^3}$
- At $\theta=30^\circ$ on rise ($x=1/3$): $s=30(1/3-\sin120^\circ/(2\pi))=\boxed{5.87\text{ mm}}$, $v=0.600(1-\cos120^\circ)=\boxed{0.900\text{ m/s}}$, $a=75.398\sin120^\circ=\boxed{65.3\text{ m/s}^2}$

**2. Peak acceleration in English units (200 rpm, $h=2.5\text{ in.}$, $\beta=120^\circ$).**

- $\omega=2\pi(200)/60=20.944\text{ rad/s}$; $\beta=2.0944\text{ rad}$; $T=2.0944/20.944=0.1000\text{ s}$
- $h/T=2.5/0.1=25.00\text{ in/s}$; $h/T^2=2.5/(0.1)^2=250.0\text{ in/s}^2$
- Parabolic: $v_{\max}=2(25)=\boxed{50.0\text{ in/s}}$, $a_{\max}=4(250)=\boxed{1000\text{ in/s}^2}$
- SHM: $v_{\max}=(\pi/2)(25)=\boxed{39.3\text{ in/s}}$, $a_{\max}=(\pi^2/2)(250)=\boxed{1234\text{ in/s}^2}$
- Cycloidal: $v_{\max}=2(25)=\boxed{50.0\text{ in/s}}$, $a_{\max}=2\pi(250)=\boxed{1571\text{ in/s}^2}$ ($4.07g$)

**3. Maximum cam speed ($h=40\text{ mm}$, $\beta=100^\circ$, $a_{\max}=50\text{ m/s}^2$).**

- $\beta=1.7453\text{ rad}$; $\omega=\beta\sqrt{a_{\max}/(C_ah)}$
- Cycloidal ($C_a=2\pi$): $\omega=1.7453\sqrt{50/(2\pi\times0.040)}=24.62\text{ rad/s}\Rightarrow N=\boxed{235\text{ rpm}}$
- SHM ($C_a=\pi^2/2$): $\omega=1.7453\sqrt{50/(4.9348\times0.040)}=27.78\text{ rad/s}\Rightarrow N=\boxed{265\text{ rpm}}$

**4. Minimum prime circle ($h=30\text{ mm}$, $\beta=90^\circ$, $\phi_{\max}=30^\circ$).**

- $\beta\tan30^\circ=1.5708(0.57735)=0.90690$
- SHM ($x=0.4105$): $R_p/h=1.5092/0.90690-0.3613=1.3028\Rightarrow R_{p,\min}=\boxed{39.1\text{ mm}}$
- Cycloidal ($x=0.4544$): $R_p/h=1.9592/0.90690-0.4094=1.7509\Rightarrow R_{p,\min}=\boxed{52.5\text{ mm}}$

**5. Follower offset effect ($R_p=60\text{ mm}$, $h=30\text{ mm}$, $\beta=90^\circ$, cycloidal).**

- Radial ($\varepsilon=0$, $\theta=41.3^\circ$): $\phi_{\max}=\boxed{27.4^\circ}$
- Favourable ($\varepsilon=+10\text{ mm}$, $\theta=42.3^\circ$): $\phi_{\max}=\boxed{21.1^\circ}$
- Unfavourable ($\varepsilon=-10\text{ mm}$, $\theta=40.3^\circ$): $\phi_{\max}=\boxed{33.6^\circ}$

**6. Flat-faced follower sizing ($h=20\text{ mm}$, $\beta=90^\circ$, cycloidal).**

- Worst point at $x=0.7394$ ($66.5^\circ$): $(s+s'')_{\min}=17.96-50.82=-32.85\text{ mm}\Rightarrow R_{b,\min}>\boxed{32.9\text{ mm}}$
- At $R_b=60\text{ mm}$: $\rho_{\min}=60-32.85=\boxed{27.1\text{ mm}}$
- Minimum face half-width: $2(20)/1.5708=\boxed{25.5\text{ mm}}$

**7. Roller contact width ($d=0.75\text{ in.}$, $P=80\text{ lb}$, $\rho_c=2\text{ in.}$, $K_c=800\text{ psi}$, $N=1.25$).**

- $r_1=0.75/2=0.375\text{ in.}$; $1/r_1+1/r_2=1/0.375+1/2=3.1667\text{ in}^{-1}$
- $b=1.25(80)(3.1667)/800=\boxed{0.396\text{ in.}}$

**8. Spring preload and jump speed ($m=0.8\text{ kg}$, $k=4\text{ N/mm}$, $h=15\text{ mm}$, $\beta=60^\circ$, cycloidal).**

- At $300\text{ rpm}$ ($\omega=31.416\text{ rad/s}$), worst point is $\theta=43.4^\circ$ ($x=0.7238$): $ma=-66.94\text{ N}$, $s=13.21\text{ mm}$
- (a) Minimum preload for $N=0$: $-66.94+4000(\delta_0+0.01321)=0\Rightarrow \delta_0=\boxed{3.52\text{ mm}}$ ($14.1\text{ N}$ bottom force)
- (b) Margin at $\delta_0=5\text{ mm}$: $N_{\min}=\boxed{5.9\text{ N}}$ (spring forces $20.0\text{ N}$ to $80.0\text{ N}$)
- (c) Jump speed at $\delta_0=5\text{ mm}$: $N_{\min}=0$ at $\boxed{313\text{ rpm}}$

## 4. Traps

- **Degrees vs. radians:** Always convert $\beta$ to radians and $N$ to $\omega$ in rad/s before substituting. Use the rise angle $\beta$ of the segment asked, not $360^\circ$.
- **SHM at a dwell:** SHM has finite acceleration ($\pm\pi^2h\omega^2/2\beta^2$) at its ends, so joining it to a dwell creates infinite jerk. It is smooth only in a rise-return cam with no dwell.
- **Lowest $C_a$ is not best:** Parabolic motion gives $C_a=4$ but infinite jerk at start, midpoint, and end. Among programs that obey the fundamental law, modified trapezoid has the lowest $C_a$ ($4.888$) and cycloidal has the lowest $C_j$ ($39.48$).
- **Prime circle vs. base circle:** Roller follower $R_p=R_b+R_r$; flat-faced and knife-edge followers $R_p=R_b$.
- **Pitch point meaning:** In Philippine board reviewers (Khurmi and Gupta), the pitch point is the point of maximum pressure angle, not a gear-style pitch point.
- **Pressure-angle limit and offset sign:** Translating follower limit is $30^\circ$ on the driven stroke (return tolerates larger angles). A favourable offset lowers the rise pressure angle and raises the return one; reversing the sign breaks the limit.
- **Diameter vs. radius:** Use roller **radius** $r_1=d/2$ in the contact-width formula (using $d=0.75\text{ in.}$ gives $0.229\text{ in.}$, too narrow) and base **radius** $R_b=D/2$ in $s=R_b\theta$.
- **Flat-faced follower:** $\phi=0$ always, so pressure angle never limits it; convexity ($\rho=R_b+s+s''>0$) and face width do. It cannot follow a concave profile.
- **Spring preload location:** Check $N=ma+k(\delta_0+s)\ge0$ at the deceleration point including follower displacement $s$, not just at the bottom of the stroke. Add weight $mg$ for a vertical follower. Doubling speed quadruples inertia force.
