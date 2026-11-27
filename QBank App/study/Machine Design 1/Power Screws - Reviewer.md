---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Bolts, screws & power screws"
lesson: "Lesson 06 Power Screws"
drill: md1-power-screws
board-subject: MD
tags:
  - machine-design-1
  - reviewer
semester: 4th Year - 1st Semester
---
# Power Screws - Reviewer

> [!abstract] What this lesson asks for
> - Power screw threads
> - Pitch, lead and lead angle
> - Torque to raise and lower a load
> - Self-locking and overhauling
> - Collar friction
> - Power and efficiency

Full treatment, derivations and every worked step: [[D5A.6 Power Screws]].

## 1. Terms

- A **power screw**, also called a **translation screw**, converts **rotary motion into translatory (linear) motion** and transmits power in doing so.
- **Effective coefficient of friction:** $\mu' = \mu\sec\beta = \dfrac{\mu}{\cos\beta}$, and the effective friction angle is $\phi' = \arctan\mu'$.
- A screw is **self-locking** when the load cannot turn it backward by itself: an effort must be applied to lower the load.
- A screw is **overhauling** when the load drives it backward unless it is held.

## 2. Formulas

| Quantity | Formula |
|---|---|
| Mean diameter, square thread | $d_m = d - p/2$ |
| Lead | $L = n\,p$ |
| Lead angle | $\tan\alpha = L/(\pi d_m)$ |
| Friction angle | $\tan\phi = \mu$ |
| Effective friction | $\mu' = \mu\sec\beta$ |
| Effort to raise | $P = W\,\dfrac{\tan\alpha + \mu'}{1 - \mu'\tan\alpha} = W\tan(\alpha + \phi')$ |
| Effort to lower | $P = W\,\dfrac{\mu' - \tan\alpha}{1 + \mu'\tan\alpha} = W\tan(\phi' - \alpha)$ |
| Thread torque | $T = P\,d_m/2$ |
| Collar torque | $T_c = \mu_c W R_c$, $R_c = (D_o + D_i)/4$ |
| Total torque | $T_{total} = T_{thread} + T_{collar}$ |
| Self-locking | $\mu' \ge \tan\alpha$ |
| Nut speed | $V_L = L\,N/60$ |
| Screw speed | $N = V_L/L$ |
| Power | $P_{in} = T_{total}\,(2\pi N/60)$; $P_{out} = W V_L$ |
| Efficiency | $\eta = \dfrac{WL}{2\pi T_{total}} = \dfrac{T_0}{T_{total}}$, $T_0 = \dfrac{W d_m}{2}\tan\alpha$ |
| Efficiency, square thread, no collar | $\eta = \tan\alpha/\tan(\alpha + \phi)$ |

![[14.6-07-development-of-a-screw.png|420]]
*One turn unwrapped: base πd_m, rise L, lead angle α. Slide 7.*

![[14.6-08-forces-raising-load.png|420]]
*Raising the load: effort P, load W, normal reaction, friction down the plane. Slide 8.*

![[14.6-05-screw-jack-and-thrust-collar.png|420]]
*Screw jack with lever, and the thrust collar that adds the collar torque. Slide 5.*

| Thread | $\beta$ | $\sec\beta$ |
|---|---|---|
| Square | 0° | 1.000 |
| Acme | 14.5° | 1.033 |
| Metric trapezoidal | 15° | 1.035 |
| V | 30° | 1.155 |

![[14.6-10-flank-angle-normal-reaction.png|420]]
*Sloping flank: the normal reaction tilts by β, so μ becomes μ sec β. Slide 12.*

![[14.6-01-screw-efficiency-versus-lead-angle.png|420]]
*Efficiency of a square thread against lead angle, redrawn from the formula (slide 18 chart).*

## 3. Worked answers

- **Worked Example 1. Screw jack with hand wheel and thrust collar (Example 17.1):** $D_{wheel} = 1.121\ \text{m}$ (1121 mm)
- **Worked Example 2. Motor-driven horizontal screw (Example 17.2):** $P_{motor} = 1.11\ \text{kW}$
- **Worked Example 3. Broaching machine operating nut (Example 17.3):** $P_{input} = 0.277\ \text{kW}$; $\eta = 14.44\ \%$

## 4. Traps

1. **Use the mean diameter**, not the major diameter, for the lead angle and the torque. For a square thread $d_m = d - p/2$.
2. **Lead, not pitch, in $\tan\alpha$** for a multi-start thread.
3. **Raising adds: $\tan(\alpha + \phi)$. Lowering subtracts: $\tan(\phi - \alpha)$.**
4. **Collar torque is added in both directions.**
5. **Collar radius is $(D_o + D_i)/4$**, the mean radius, not the mean diameter.
6. **For Acme and V threads multiply $\mu$ by $\sec\beta$**, with $\beta$ half the included angle: 14.5° for Acme, not 29°.
7. **Self-locking when $\mu' \ge \tan\alpha$.** A negative lowering torque means overhauling.
8. **Efficiency includes collar friction** when there is a collar; $\tan\alpha/\tan(\alpha + \phi)$ is for the threads alone.
9. **Two hands on a wheel make a couple:** torque = one force × the diameter. One hand on a lever: force × length.
10. **Screw speed is linear speed divided by lead.**
11. **Power is torque in N·m times $\omega$ in rad/s.**
12. **A self-locking screw is less than 50 % efficient.**
13. **Ball screws are efficient and not self-locking.**
14. **Acme is 29°; metric trapezoidal is 30°.**
15. **The axial force can be horizontal.** $W$ is the force along the screw axis, whatever its direction.
