---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Control Engineering
semester: 4th Year - 1st Semester
topic: "Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional)"
subtopic:
  - "Cascade control architecture & inner-outer loop design"
  - "Feedforward control, lead-lag compensation & ratio loops"
  - "Three-element drum-level control & shrink-and-swell dynamics"
  - "Cross-limiting boiler combustion control & RGA multivariable pairing"
  - "Model Predictive Control (MPC), DMC & constrained QP optimization"
concepts:
  - cascade control inner-outer loop disturbance attenuation and time-scale separation
  - anti-windup and bumpless external reset tracking in cascade loops
  - ideal feedforward law Gff = -Gd/Gp and physical realizability limits
  - dynamic lead-lag feedforward with dead-time matching and feedback trim
  - ratio control for wild-stream flow proportioning
  - drum-boiler shrink-and-swell non-minimum-phase RHP zero mechanism
  - single-element, two-element, and three-element boiler drum-level control
  - metered cross-limiting combustion control (air leads up, fuel leads down)
  - boiler-following, turbine-following, and coordinated boiler-turbine control
  - Relative Gain Array (RGA) interaction analysis for 2x2 multivariable plants
  - receding-horizon Model Predictive Control (MPC) with prediction horizon P and control horizon M
  - Dynamic Matrix Control (DMC) step-response matrix S and move-suppression weight lambda
  - discrete state-space MPC prediction and Quadratic Programming (QP) constraint handling
  - hard input magnitude and slew-rate limits versus softened output constraints
sources:
  - "Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp & Francis J. Doyle III, Process Dynamics and Control (4th ed., Wiley, 2016), Ch. 15, 16, 18, 20"
  - "Sam G. Dukelow, The Control of Boilers (2nd ed., ISA, 1991), Ch. 4, 8-13"
  - "Eduardo F. Camacho & Carlos Bordons, Model Predictive Control (2nd ed., Springer, 2004), Ch. 1, 2, 7"
  - "James B. Rawlings, David Q. Mayne & Moritz M. Diehl, Model Predictive Control: Theory, Computation, and Design (2nd ed., Nob Hill, 2017), Ch. 1, 2"
  - "Karl J. Astrom & Rodney D. Bell, Drum-boiler dynamics, Automatica 36(3), 2000, pp. 363-378"
  - "David Lindsley, Power-Plant Control and Instrumentation: The Control of Boilers and HRSG Systems (IEE/IET, 2000)"
status: unread
board-subject: PIPE
tags:
  - control-engineering
  - mpc
  - cascade-control
  - feedforward-control
  - boiler-control
  - three-element-drum-level
  - cross-limiting
  - rga
  - dmc
  - quadratic-programming
  - optional
  - reading-pack
needs:
  - "[[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]]"
---

# Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional)

> [!abstract] Overview
> - **Section 1 (Cascade control architecture and inner-outer loop design):** How nested inner-outer feedback loops isolate supply disturbances before they reach slow thermal processes, the time-scale separation rule ($\tau_1/\tau_2 \ge 3\text{ to }5$), inner-first tuning, and bumpless anti-windup tracking (Worked Example 1).
> - **Section 2 (Feedforward control, lead-lag compensation, and ratio control):** Deriving the ideal disturbance canceller $G_{ff}(s) = -G_d(s)/G_p(s)$, physical realizability constraints (properness, dead-time causality, and non-inversion of RHP zeros), dynamic lead-lag tuning paired with feedback trim, and industrial ratio control (Worked Example 2).
> - **Section 3 (Three-element drum-level control and shrink-and-swell dynamics):** Modeling water-tube boiler drum shrink and swell as an integrator plus a non-minimum-phase RHP zero, why single-element level feedback drives the feedwater valve in the wrong direction during a steam surge, and how three-element control combines mass-balance feedforward with a feedwater cascade loop (Worked Example 3).
> - **Section 4 (Cross-limiting combustion control and multivariable coordination):** High-select and low-select cross-limiting logic that forces air to lead fuel on load increases and fuel to lead air on load drops, boiler-turbine master coordination modes, and Relative Gain Array (RGA) loop pairing for coupled $2 \times 2$ plants (Worked Example 4).
> - **Section 5 (Model Predictive Control: receding horizon and unconstrained DMC):** Discrete step-response prediction over horizon $P$, control horizon $M$, building the dynamic matrix $S$, solving the unconstrained Dynamic Matrix Control (DMC) quadratic cost, and tuning move suppression $\lambda$ (Worked Example 5).
> - **Section 6 (Constrained state-space MPC and Quadratic Programming):** Formulating discrete state-space MPC as a convex Quadratic Program (QP), enforcing hard input magnitude and slew-rate limits, softening output limits with slack variables to prevent infeasibility, and placing MPC above regulatory PID loops in the plant automation hierarchy (Worked Example 6).
> - **Practice and reference tools:** Seven folded self-checks (Section 7), the Board-Exam Solving Guide (Under 3 Minutes), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index and figure specifications).

**Sources.** This optional advanced reading pack extends [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]] into industrial process and power-plant control using authoritative engineering references: Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp, and Francis J. Doyle III, *Process Dynamics and Control* (4th ed., Wiley, 2016, Ch. 15, 16, 18, 20), cited as *(Seborg et al. Ch. n)*; Sam G. Dukelow, *The Control of Boilers* (2nd ed., ISA, 1991), cited as *(Dukelow)*; Eduardo F. Camacho and Carlos Bordons, *Model Predictive Control* (2nd ed., Springer, 2004, Ch. 1, 2, 7), cited as *(Camacho & Bordons Ch. n)*; James B. Rawlings, David Q. Mayne, and Moritz M. Diehl, *Model Predictive Control: Theory, Computation, and Design* (2nd ed., Nob Hill, 2017, Ch. 1, 2), cited as *(Rawlings et al. Ch. n)*; Karl J. Åström and Rodney D. Bell, "Drum-boiler dynamics," *Automatica* 36(3), 2000, cited as *(Åström & Bell 2000)*; and David Lindsley, *Power-Plant Control and Instrumentation* (IEE/IET, 2000), cited as *(Lindsley)*.

**How to read this pack.** Sections 1 and 2 introduce the two workhorse upgrades to single-loop PID control: cascade loops and feedforward compensators. Sections 3 and 4 show how power-plant engineers combine those two blocks inside steam boilers to manage shrink-and-swell drum dynamics, safe air-fuel combustion transients, and coupled boiler-turbine units. Sections 5 and 6 then move from single-loop and $2 \times 2$ structures to Model Predictive Control (MPC), connecting the state-space and LQR machinery from [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]] to real-time constrained optimization.

**Assumed background.** Closed-loop bandwidth $\omega_{BW}$, sensitivity functions $S(s)$ and $T(s)$, non-minimum-phase right-half-plane (RHP) zeros, pure time delays $e^{-Ls}$ (written $e^{-\theta s}$ in process-control notation), state-space models $(A, B, C, D)$, Luenberger observers, and LQR quadratic cost weights $(Q, R)$ from [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]]; PID tuning and stability from [[Modeling, stability & PID controllers]]; steam-drum anatomy and superheaters from [[Steam Generators (Boilers)]].

## 1. Cascade control architecture and inner-outer loop design

Stand beside a utility boiler superheater spray attemperator. High-pressure steam leaves the primary superheater at $515\,^\circ\text{C}$, passes through a desuperheating spray nozzle fed by a feedwater branch line, and flows through long secondary superheater tube banks to the turbine header. If a feedwater pump upstream changes speed, the spray-water supply pressure jumps immediately. Under a single temperature loop, the controller sits idle while that extra cold water travels through the thick-walled secondary superheater tubes. Only 20 to 40 seconds later does the outlet thermocouple see the temperature dip, and by then a large slug of overcooled steam is already inside the bank.

Inserting a fast **inner (secondary) controller** right on the spray-water flow (or intermediate outlet temperature directly downstream of the spray nozzle) fixes the problem at the source. The slow **outer (primary) controller** no longer positions the spray valve directly; instead, its output is the remote setpoint $R_2(s)$ for the fast inner controller, which catches the supply-pressure upset in a fraction of a second *(Seborg et al. Ch. 16; Dukelow)*.

> [!info] Cascade control
> **Cascade control** is a nested two-loop feedback architecture in which the output of a slow primary (master) controller adjusts the setpoint of a fast secondary (slave) controller that manipulates the final control element.
>
> By closing a tight loop around the actuator and upstream supply dynamics, the inner loop rejects supply disturbances and linearizes valve nonlinearities before the disturbance propagates into the slow primary process.
>
> Tuning rule: Tune the inner loop first (typically P or PI, no derivative) with the outer loop in manual, then switch the inner loop to remote cascade mode and tune the outer loop.
>
> *(Seborg et al. Ch. 16)*

### 1.1 Block-diagram algebra and inner-loop disturbance attenuation

Consider a two-stage plant partitioned into a fast secondary stage $G_2(s) = K_2/(\tau_2 s + 1)$ and a slow primary stage $G_1(s) = K_1/(\tau_1 s + 1)$, with a supply disturbance $D_2(s)$ entering at the input to $G_2(s)$ (for example, upstream header pressure fluctuations or fuel-gas pressure drift).

With the inner controller $G_{c2}(s)$ closed around $G_2(s)$, the closed-loop transfer function of the inner loop from its setpoint $R_2(s)$ to the intermediate variable $Y_2(s)$ is:

$$G_{2,\text{cl}}(s) = \frac{Y_2(s)}{R_2(s)} = \frac{G_{c2}(s)G_2(s)}{1 + G_{c2}(s)G_2(s)}$$

For a proportional inner controller $G_{c2}(s) = K_{c2}$ acting on $G_2(s) = K_2/(\tau_2 s + 1)$, this simplifies to a first-order lag with a **shrunk effective time constant** $\tau_{2,\text{cl}}$:

$$G_{2,\text{cl}}(s) = \frac{K_{2,\text{cl}}}{\tau_{2,\text{cl}} s + 1}, \qquad K_{2,\text{cl}} = \frac{K_{c2}K_2}{1 + K_{c2}K_2}, \qquad \tau_{2,\text{cl}} = \frac{\tau_2}{1 + K_{c2}K_2}$$

Now trace how the supply disturbance $D_2(s)$ reaches the primary output $Y_1(s)$. In a single-loop system, $D_2(s)$ passes straight through $G_2(s)G_1(s)$ and waits for the slow outer controller $G_{c1}(s)$ to fight back:

$$\left.\frac{Y_1(s)}{D_2(s)}\right|_{\text{single}} = \frac{G_1(s)G_2(s)}{1 + G_{c1}(s)G_1(s)G_2(s)}$$

In a cascade system, the inner loop multiplies the disturbance path by the inner sensitivity function $S_2(s) = 1/[1 + G_{c2}(s)G_2(s)]$ before it ever enters $G_1(s)$:

$$\left.\frac{Y_1(s)}{D_2(s)}\right|_{\text{cascade}} = \frac{G_1(s)G_2(s)}{1 + G_{c2}(s)G_2(s) + G_{c1}(s)G_{c2}(s)G_1(s)G_2(s)}$$

Notice the extra term $G_{c2}(s)G_2(s)$ in the denominator. At low and moderate frequencies where $|G_{c2}(j\omega)G_2(j\omega)| \gg 1$, the inner loop slashes the magnitude of $D_2$ by the factor $1/(1 + K_{c2}K_2)$ immediately *(Seborg et al. Ch. 16)*.

> [!tip] Quick fact
> Cascade control improves rejection of **secondary (supply) disturbances $D_2$** entering inside the inner loop, and speeds up the effective dynamics seen by the outer controller ($\tau_{2,\text{cl}} = \tau_2/(1 + K_{c2}K_2)$). It provides **no direct benefit** against a disturbance $D_1$ that enters downstream of the inner sensor directly into the primary process $G_1(s)$ *(Seborg et al. Ch. 16)*.

### 1.2 Time-scale separation, inner-loop mode choice, and anti-windup

For cascade control to outperform a well-tuned single loop without the two loops fighting each other, three practical design rules govern commissioning *(Seborg et al. Ch. 16; Dukelow)*:

1. **Time-scale separation ($\tau_1/\tau_2 \ge 3\text{ to }5$):** The inner process must respond at least $3$ to $5$ times faster than the primary process (equivalently, the inner closed-loop bandwidth $\omega_{BW,2} = 1/\tau_{2,\text{cl}}$ must sit well above the outer crossover frequency). If $\tau_2 \approx \tau_1$, the inner loop cannot finish correcting $D_2$ before $Y_1$ moves, and phase lag from both loops stacks up near crossover and shrinks phase margin.
2. **Proportional-only (or fast PI) inner controller:** The inner loop does not need zero steady-state offset against $R_2(s)$, because the outer PI controller automatically biases $R_2(s)$ to eliminate any steady-state error in $Y_1(s)$. Using P-only or tightly tuned PI without derivative avoids amplifying flow-sensor noise on the inner valve.
3. **External reset feedback (cascade anti-windup):** If the inner loop hits a valve stop ($0\%$ or $100\%$) or an operator switches the inner loop to local manual mode, the outer PI controller sees persistent error and its integral term will wind up. Modern DCS blocks feed the actual secondary measurement $Y_2$ (or clamped valve status) back to the primary controller's **external reset / tracking input** so the primary controller freezes its integral action whenever the secondary loop saturates *(Seborg et al. Ch. 16)*.

![[ce-mpc-01-cascade-disturbance-rejection.webp|580]]
*(a) Cascade control block diagram enclosing supply disturbance $D_2(s)$ inside the fast secondary loop. (b) Computed primary outlet temperature response to a unit step supply disturbance $D_2$ in Worked Example 1, showing a 90% peak reduction compared with single-loop PI control at equal outer loop gain.*

> [!example] Worked Example 1. Cascade Versus Single-Loop Disturbance Rejection on a Superheater Spray Stage
> *(Adapted from Seborg et al. Ch. 16)*
>
> A boiler attemperator spray stage has fast secondary dynamics $G_2(s) = \dfrac{2.0}{2s + 1}$ (valve and mixing chamber, $\tau_2 = 2\text{ s}$) feeding a slow secondary superheater $G_1(s) = \dfrac{1.5}{20s + 1}$ ($\tau_1 = 20\text{ s}$). A supply-pressure step disturbance $D_2(s) = 1/s$ enters at the input to $G_2(s)$. Compare a single-loop PI controller ($K_{c,\text{sl}} = 1.0$, $\tau_I = 15\text{ s}$) against a cascade scheme using an inner proportional controller $K_{c2} = 4.0$ and an outer PI controller retuned to the same open-loop DC gain ($K_{c,\text{cas}} = 2.25$, $\tau_I = 15\text{ s}$).
>
> **Basis:** Linearized FOPDT transfer functions with zero dead time; identical outer open-loop DC gain $K_{\text{loop}} = 3.0$ for fair setpoint-tracking comparison.
>
> **Step 1. Verify time-scale separation.**
> $$\frac{\tau_1}{\tau_2} = \frac{20\text{ s}}{2\text{ s}} = 10.0 \ge 5$$
> The secondary stage is ten times faster than the primary superheater, so it is a strong candidate for cascade control.
>
> **Step 2. Compute inner closed-loop gain, time constant, and DC disturbance attenuation.**
> $$K_{2,\text{cl}} = \frac{K_{c2}K_2}{1 + K_{c2}K_2} = \frac{(4.0)(2.0)}{1 + (4.0)(2.0)} = \frac{8}{9} = 0.8889$$
> $$\tau_{2,\text{cl}} = \frac{\tau_2}{1 + K_{c2}K_2} = \frac{2.0\text{ s}}{1 + 8.0} = 0.2222\text{ s}$$
> $$\text{Inner DC attenuation factor} = \frac{1}{1 + K_{c2}K_2} = \frac{1}{9} = 0.1111 \quad (11.11\%\text{ of disturbance passes})$$
> The inner closed-loop bandwidth jumps to $\omega_{BW,2} = 1/\tau_{2,\text{cl}} = 4.50\text{ rad/s}$, which is $90\times$ the primary corner frequency $1/\tau_1 = 0.05\text{ rad/s}$.
>
> **Step 3. Verify equal outer open-loop DC gain.**
> $$K_{\text{loop, single}} = K_{c,\text{sl}} K_1 K_2 = (1.0)(1.5)(2.0) = 3.00$$
> $$K_{\text{loop, cascade}} = K_{c,\text{cas}} K_1 K_{2,\text{cl}} = (2.25)(1.5)(0.8889) = 3.00$$
>
> **Step 4. Compare step-disturbance peak deviation and Integral Absolute Error (IAE).**
> Evaluating $Y_1(s)/D_2(s)$ for a unit step $D_2(s) = 1/s$ over $0 \le t \le 80\text{ s}$:
> - Single-loop PI: peak deviation $= 0.623\,^\circ\text{C}$ at $t = 11.4\text{ s}$, $\text{IAE} = 14.95\,^\circ\text{C}\cdot\text{s}$.
> - Cascade PI + P: peak deviation $= 0.062\,^\circ\text{C}$ at $t = 10.0\text{ s}$, $\text{IAE} = 1.66\,^\circ\text{C}\cdot\text{s}$.
> $$\text{Peak reduction} = \frac{0.623 - 0.062}{0.623} \times 100\% = 90.0\%, \qquad \text{IAE reduction} = \frac{14.95 - 1.66}{14.95} \times 100\% = 88.9\%$$
>
> > [!success] Answer
> > The inner loop compresses the secondary lag from **$2.0\text{ s}$ to $0.222\text{ s}$** and attenuates the supply disturbance by a factor of **$9$** at DC. Primary outlet peak deviation drops from **$0.623\,^\circ\text{C}$ to $0.062\,^\circ\text{C}$** (**$90.0\%$ reduction**) and IAE falls by **$88.9\%$**.

## 2. Feedforward control, lead-lag compensation, and ratio control

Feedback control, even in cascade form, has one structural weakness: it cannot act until an error has already appeared at the sensor. Walk over to a shell-and-tube feedwater preheater where turbine extraction steam warms cold condensate entering from the hotwell. If the plant ramps load and cold-water flow jumps by $25\%$, a pure feedback temperature controller waits for the cold water to transit the tube bundle and chill the outlet thermowell before opening the steam valve.

If you install a flow meter on the incoming cold-water line, you know the disturbance is arriving *before* the outlet temperature budges. **Feedforward control** measures that upstream disturbance $D(s)$ and computes an immediate, preemptive adjustment to the manipulated variable $U(s)$ so the two effects cancel inside the heat exchanger *(Seborg et al. Ch. 15)*.

> [!info] Feedforward control
> **Feedforward control** measures a major upstream disturbance $D(s)$ before it upsets the controlled variable $Y(s)$ and adjusts the manipulated variable $U(s)$ through a predictive model $G_{ff}(s)$ to cancel the disturbance's impact.
>
> Because feedforward operates open-loop from $D(s)$ to $U(s)$, it cannot introduce closed-loop instability on its own, but it also cannot detect unmeasured disturbances or model mismatch and is therefore almost always paired with feedback trim.
>
> Ideal law: $G_{ff}(s) = -\dfrac{G_d(s)}{G_p(s)}$ (neglecting sensor and valve dynamics, or $-\dfrac{G_d(s)}{G_m(s)G_v(s)G_p(s)}$ when included).
>
> *(Seborg et al. Ch. 15; Dukelow)*

### 2.1 Ideal feedforward design and three physical realizability limits

In the feedforward-plus-feedback architecture (Figure 2a), the controlled output is the sum of the process path and the disturbance path:

$$Y(s) = G_p(s)\bigl[G_c(s)(R(s) - Y(s)) + G_{ff}(s)D(s)\bigr] + G_d(s)D(s)$$

Solving for $Y(s)$ isolates the closed-loop disturbance transfer function:

$$\frac{Y(s)}{D(s)} = \frac{G_d(s) + G_p(s)G_{ff}(s)}{1 + G_c(s)G_p(s)}$$

Two direct properties follow from this equation:
1. The **characteristic equation** $1 + G_c(s)G_p(s) = 0$ does not contain $G_{ff}(s)$. As long as $G_{ff}(s)$ itself is stable, adding feedforward **never destabilizes the feedback loop** *(Seborg et al. Ch. 15)*.
2. Setting the numerator to zero for perfect disturbance cancellation ($Y(s)/D(s) = 0$) gives the **ideal feedforward controller**:

$$G_{ff,\text{ideal}}(s) = -\frac{G_d(s)}{G_p(s)}$$

In practice, you cannot always build $G_{ff,\text{ideal}}(s)$ exactly. Three physical limits (linked directly to the poles, zeros, and delays in [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]] Section 3) determine whether $G_{ff,\text{ideal}}(s)$ is realizable *(Seborg et al. Ch. 15)*:

| Realizability condition | Mathematical test on $G_{ff}(s) = -G_d(s)/G_p(s)$ | Practical engineering fix if violated |
|---|---|---|
| **1. Properness (causality of derivatives)** | Pole excess of $G_d$ $\ge$ pole excess of $G_p$ ($\deg\text{den} \ge \deg\text{num}$) | Append a fast filter pole $(\alpha\tau_{\text{lead}} s + 1)^{-1}$ with $\alpha \approx 0.1$ to make $G_{ff}$ proper |
| **2. Dead-time causality** | Disturbance dead time $\theta_d \ge$ process dead time $\theta_p$ | Drop the non-causal advance $e^{+(\theta_p - \theta_d)s}$ (you cannot predict the future); compensate partly by slightly increasing the lead time constant |
| **3. Minimum-phase plant (no RHP zero inversion)** | $G_p(s)$ has no right-half-plane (RHP) zero $(1 - s/z)$ | Factor out the RHP zero instead of inverting it; inverting a RHP zero puts an unstable RHP pole inside $G_{ff}(s)$ |

### 2.2 FOPDT lead-lag feedforward and ratio control

When both the process and disturbance follow first-order-plus-dead-time (FOPDT) models,

$$G_p(s) = \frac{K_p e^{-\theta_p s}}{\tau_p s + 1}, \qquad G_d(s) = \frac{K_d e^{-\theta_d s}}{\tau_d s + 1}$$

the ideal feedforward controller becomes a **dynamic lead-lag unit** with a gain and optional dead-time delay:

$$G_{ff}(s) = K_{ff}\left(\frac{\tau_p s + 1}{\tau_d s + 1}\right) e^{-(\theta_d - \theta_p)s}, \qquad K_{ff} = -\frac{K_d}{K_p}$$

- **Static feedforward** keeps only the steady-state gain $K_{ff} = -K_d/K_p$ and sets $\tau_{\text{lead}} = \tau_{\text{lag}} = 0$. It drives steady-state offset to zero but leaves a transient blip whenever $\tau_p \ne \tau_d$ or $\theta_p \ne \theta_d$.
- **Dynamic lead-lag feedforward** matches both the steady-state gain and the transient shape. If $\tau_p > \tau_d$ (the manipulated steam valve is slower than the incoming cold-water upset), the lead-lag block delivers an initial **kick** of size $K_{ff}(\tau_p/\tau_d)$ that decays exponentially to $K_{ff}$ with time constant $\tau_d$ *(Seborg et al. Ch. 15)*.

A widely used special case of static feedforward is **ratio control**, where a controller holds a manipulated flow $F_m$ in a fixed proportion $R_{\text{ratio}} = F_m / F_w$ to an uncontrolled ("wild") stream $F_w$, such as combustion air to fuel flow or chemical dosing to boiler feedwater flow. In industrial DCS implementations, the measured wild flow $F_w$ is multiplied by the ratio setpoint $R_{\text{ratio}}$ to produce the remote setpoint $F_{m,\text{sp}} = R_{\text{ratio}} F_w$ for a closed flow loop on the manipulated stream. This "ratio station" layout keeps the flow loop's gain constant regardless of load, whereas dividing $F_m/F_w$ directly makes the loop gain vary inversely with $F_w$ *(Seborg et al. Ch. 15)*.

> [!tip] Quick fact
> In a **feedforward-plus-feedback** loop, feedforward carries the bulk of fast, measurable load changes (often removing $70\%$ to $90\%$ of the transient excursion), while feedback PI trim corrects unmeasured disturbances (such as fouling or ambient heat loss) and steady-state model errors *(Seborg et al. Ch. 15)*.

![[ce-mpc-02-feedforward-lead-lag.webp|580]]
*(a) Feedforward-plus-feedback block diagram showing measured disturbance $D(s)$ routed through $G_{ff}(s)$ to the summing junction ahead of $G_p(s)$. (b) Computed outlet temperature deviation for a $+1\text{ kg/s}$ cold-water step in Worked Example 2 across four strategies: feedback PI only, static feedforward + PI, dynamic lead-lag feedforward with 15% gain mismatch + PI, and exact dynamic feedforward + PI.*

> [!example] Worked Example 2. Realizable Lead-Lag Feedforward Design for a Feedwater Preheater
> *(Adapted from Seborg et al. Ch. 15)*
>
> A shell-and-tube feedwater preheater has a steam-valve-to-outlet-temperature transfer function $G_p(s) = \dfrac{2.0\,e^{-4s}}{18s + 1}\;\frac{^\circ\text{C}}{\text{kg/s}}$ and a cold-feedwater-flow disturbance transfer function $G_d(s) = \dfrac{-1.2\,e^{-6s}}{10s + 1}\;\frac{^\circ\text{C}}{\text{kg/s}}$.
> (a) Derive the ideal feedforward controller $G_{ff}(s)$ and check all three physical realizability conditions.
> (b) Compute the initial kick and steady-state steam-flow command from $G_{ff}(s)$ for a $+1.0\text{ kg/s}$ step in cold feedwater flow.
> (c) Explain what changes if the disturbance sensor is relocated downstream so $\theta_d$ drops from $6\text{ s}$ to $2\text{ s}$.
>
> **Basis:** Ideal FOPDT models with negligible sensor and valve lags; feedback trim is a PI controller ($K_c = 1.2$, $\tau_I = 18\text{ s}$).
>
> **Step 1. Compute $G_{ff}(s) = -G_d(s)/G_p(s)$.**
> $$K_{ff} = -\frac{K_d}{K_p} = -\frac{-1.2\text{ }^\circ\text{C/(kg/s)}}{2.0\text{ }^\circ\text{C/(kg/s)}} = +0.60\text{ (kg steam)/(kg water)}$$
> $$G_{ff}(s) = -\frac{-1.2\,e^{-6s}/(10s + 1)}{2.0\,e^{-4s}/(18s + 1)} = +0.60\left(\frac{18s + 1}{10s + 1}\right)e^{-(6 - 4)s} = +0.60\left(\frac{18s + 1}{10s + 1}\right)e^{-2s}$$
>
> **Step 2. Check all three realizability conditions.**
> - **Properness:** Numerator degree $1$ equals denominator degree $1$ (biproper, realizable).
> - **Dead-time causality:** $\theta_{ff} = \theta_d - \theta_p = 6\text{ s} - 4\text{ s} = +2\text{ s} \ge 0$ (a pure delay of $2\text{ s}$, causal and realizable).
> - **Minimum-phase:** $G_p(s)$ has no RHP zeros, so $G_{ff}(s)$ has only a stable LHP pole at $s = -0.10\text{ s}^{-1}$.
>
> **Step 3. Evaluate initial kick and steady-state feedforward output for $\Delta D = +1.0\text{ kg/s}$.**
> By the Initial Value Theorem (after the $2\text{ s}$ delay) and Final Value Theorem:
> $$\Delta u_{ff}(2^+\text{ s}) = \lim_{s \to \infty} s\left[0.60\left(\frac{18s + 1}{10s + 1}\right)\frac{1.0}{s}\right] = (0.60)\left(\frac{18\text{ s}}{10\text{ s}}\right)(1.0\text{ kg/s}) = +1.08\text{ kg/s}$$
> $$\Delta u_{ff}(\infty) = K_{ff}\,\Delta D = (0.60)(1.0\text{ kg/s}) = +0.60\text{ kg/s}$$
> Because the steam path is slower ($\tau_p = 18\text{ s}$) than the water disturbance ($\tau_d = 10\text{ s}$), the lead-lag block initially over-opens the steam valve to $+1.08\text{ kg/s}$ ($1.8\times$ steady state) and then decays exponentially to $+0.60\text{ kg/s}$.
>
> **Step 4. Compare simulated disturbance IAE (from Figure 2b).**
> - Feedback PI only: peak error $-0.550\,^\circ\text{C}$, $\text{IAE} = 9.00\,^\circ\text{C}\cdot\text{s}$.
> - Static feedforward ($0.60$ only) + PI: peak error $-0.182\,^\circ\text{C}$ (with $+0.126\,^\circ\text{C}$ early overshoot), $\text{IAE} = 3.60\,^\circ\text{C}\cdot\text{s}$.
> - Dynamic lead-lag feedforward (even with $15\%$ gain error) + PI: peak error $-0.083\,^\circ\text{C}$, $\text{IAE} = 1.35\,^\circ\text{C}\cdot\text{s}$ ($85\%$ IAE reduction vs. feedback alone).
>
> **Step 5. Relocated sensor case ($\theta_d = 2\text{ s} < \theta_p = 4\text{ s}$).**
> Now $\theta_d - \theta_p = -2\text{ s}$, which demands a non-causal $2\text{ s}$ future predictor $e^{+2s}$. You must drop the dead-time term (set $\theta_{ff} = 0$) and implement $G_{ff}(s) = 0.60\dfrac{18s + 1}{10s + 1}$ immediately, accepting a $2\text{ s}$ uncompensated arrival window that the PI feedback loop trims out.
>
> > [!success] Answer
> > **(a)** **$G_{ff}(s) = +0.60\,\dfrac{18s + 1}{10s + 1}\,e^{-2s}$** (all three realizability conditions satisfied).
> > **(b)** Initial kick at $t = 2^+\text{ s}$ is **$+1.08\text{ kg/s}$**, settling to **$+0.60\text{ kg/s}$** at steady state.
> > **(c)** If $\theta_d = 2\text{ s}$, drop the non-causal $e^{+2s}$ advance and set $\theta_{ff} = 0\text{ s}$.

## 3. Three-element drum-level control and shrink-and-swell dynamics

Inside a water-tube boiler steam drum operating at $4\text{ MPa}$ (see [[Steam Generators (Boilers)]]), liquid water fills the lower half of the cylindrical vessel while saturated steam occupies the upper half. Maintaining drum water level within roughly $\pm 50\text{ mm}$ of centerline is a plant-safety requirement: if the level rises too high, liquid droplets carry over into the superheater and erode turbine blades; if the level drops too low, riser tubes starve of water, overheat, and rupture.

Controlling that level is famously deceptive because the drum water is full of rising steam bubbles. Suppose the turbine governor valve suddenly opens to meet a grid load surge. Steam leaves the drum faster, so drum pressure dips slightly. Under lower pressure, the saturation temperature drops, water flashes into steam, and existing vapor bubbles inside the submerged riser tubes expand. That expanded vapor volume displaces liquid upward into the drum, causing the measured water level to **swell (rise)** even though the total mass of water inside the boiler is *falling*! Conversely, when steam demand drops suddenly, drum pressure rises, submerged steam bubbles collapse, and the apparent water level **shrinks (drops)** even though water inventory is climbing *(Dukelow; Åström & Bell 2000)*.

> [!info] Shrink and swell (inverse response in a boiler drum)
> **Swell** is the temporary rise in apparent boiler drum water level caused by vapor-bubble expansion when steam demand increases (or firing rate jumps) and drum pressure drops. **Shrink** is the opposite temporary level drop when steam demand decreases and bubbles collapse.
>
> Mathematically, shrink and swell is a **non-minimum-phase inverse response** caused by a **right-half-plane (RHP) zero** in the transfer function from steam flow $F_s$ to drum level $L$.
>
> *(Åström & Bell 2000; Dukelow)*

### 3.1 Mathematical model of drum shrink and swell

Linearizing the drum mass balance and submerged vapor-volume dynamics around a nominal operating point yields the classic two-term transfer function from steam flow deviation $\Delta F_s(s)$ to drum level deviation $\Delta L(s)$ *(Åström & Bell 2000; Seborg et al. Ch. 15)*:

$$G_{L,F_s}(s) = \frac{\Delta L(s)}{\Delta F_s(s)} = -\frac{K_1}{s} + \frac{K_2}{\tau_s s + 1}$$

Here $K_1 = \dfrac{1000}{\rho_w A_d}$ ($\text{mm/kg}$, where $\rho_w$ is saturated liquid density and $A_d$ is drum water-surface area) represents pure **integrating mass depletion** (every extra kg of steam leaving lowers the level permanently), while $+K_2/(\tau_s s + 1)$ captures the transient **bubble-volume swell** with vapor-residence time constant $\tau_s$.

Combine the two terms over a common denominator:

$$G_{L,F_s}(s) = \frac{-K_1(\tau_s s + 1) + K_2 s}{s(\tau_s s + 1)} = \frac{(K_2 - K_1\tau_s)s - K_1}{s(\tau_s s + 1)}$$

Look at the numerator zero:

$$z = \frac{K_1}{K_2 - K_1\tau_s}$$

Whenever **$K_2 > K_1\tau_s$**, the zero lies strictly in the **open right-half $s$-plane** ($z > 0$). Just as proved in [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]] Section 3.4, a RHP zero forces the step response to start moving in the **opposite direction** of its eventual trend. For a positive steam step $\Delta F_s$, the open-loop level trajectory is:

$$\Delta L_{\text{open}}(t) = \Delta F_s\Bigl[-K_1 t + K_2\bigl(1 - e^{-t/\tau_s}\bigr)\Bigr]$$

Setting $d(\Delta L_{\text{open}})/dt = 0$ locates the exact time of peak swell:

$$t_{\text{peak}} = \tau_s \ln\!\left(\frac{K_2}{K_1\tau_s}\right)$$

### 3.2 Progression from single-element to three-element drum-level control

Because of shrink and swell, industrial boilers match their drum-level control complexity to boiler capacity and load-swing severity *(Dukelow; Lindsley)*:

| Scheme | Measured elements | Architecture | Why and where used |
|---|---|---|---|
| **Single-element** | 1: Drum level ($L$) | Simple feedback PI ($LIC \to FCV$) | Small fire-tube or steady-load boilers only. On a sudden steam surge, swell fools the PI controller into *closing* the feedwater valve right when the boiler is losing mass; the result is a delayed low-water drop. |
| **Two-element** | 2: Drum level ($L$), Steam flow ($F_s$) | Level PI + Steam-flow feedforward ($F_s + LIC \to FCV$) | Medium industrial boilers with steady feedwater header pressure. Feedforward immediately opens the valve to match $\Delta F_s$, overriding the false swell signal, but cannot reject feedwater supply-pressure swings. |
| **Three-element** | 3: Drum level ($L$), Steam flow ($F_s$), Feedwater flow ($F_w$) | **Cascade + Feedforward**: Level PI trims the steam-flow feedforward to set the remote setpoint of a fast inner feedwater-flow loop ($FIC \to FCV$) | Standard for large water-tube and utility power boilers. Enforces exact mass balance ($F_w = F_s$) during rapid load swings while the inner $FIC$ cascade rejects feedwater pump and header pressure upsets. |

> [!tip] Quick fact
> In a **three-element drum-level controller**, the steam-flow signal must be **pressure- and temperature-compensated** (density-corrected) so that mass flow $\dot{m}_s$ in $\text{kg/s}$ matches feedwater mass flow $\dot{m}_w$ on a true $1:1$ mass basis. During low-load boiler startup (below roughly $15\%$ to $25\%$ capacity, where orifice differential-pressure flow meters lose accuracy), the DCS automatically switches back to **single-element** mode *(Dukelow; Lindsley)*.

![[ce-mpc-03-three-element-drum-level.webp|580]]
*(a) Three-element drum-level control schematic combining drum level (LT), density-compensated steam-flow feedforward ($\text{FT}_s$), and a fast feedwater-flow cascade loop ($\text{FT}_w$, FIC, FCV). (b) Computed drum-level deviation after a $+10\text{ kg/s}$ steam surge in Worked Example 3: single-element PI closes the valve during swell and drives a $-28.7\text{ mm}$ low-level drop, whereas three-element control protects water inventory and limits the low-level drop to $-8.8\text{ mm}$.*

> [!example] Worked Example 3. Shrink-and-Swell RHP Zero and Three-Element Mass-Balance Analysis
> *(Adapted from Åström & Bell 2000 and Dukelow)*
>
> A $50\text{ kg/s}$ water-tube boiler operates with saturated drum water density $\rho_w = 800\text{ kg/m}^3$ and drum water surface area $A_d = 6.25\text{ m}^2$. Its vapor-bubble swell dynamics have $K_2 = 5.0\text{ mm/(kg/s)}$ and $\tau_s = 12.0\text{ s}$. At $t = 10\text{ s}$, turbine steam demand steps upward by $\Delta F_s = +10.0\text{ kg/s}$.
> (a) Compute the mass-balance integrator gain $K_1$ and verify whether $G_{L,F_s}(s)$ has a RHP zero.
> (b) Find the open-loop peak swell height $\Delta L_{\text{peak}}$, the time $t_{\text{peak}}$ after the step at which it occurs, and the zero-crossing time $t_{\text{zero}}$ when apparent level finally drops back through zero.
> (c) Explain why three-element control prevents the $-28.7\text{ mm}$ low-level dip seen under single-element PI control in Figure 3b.
>
> **Basis:** Linearized drum-level model around nominal load; steam flow meter is density-compensated in $\text{kg/s}$.
>
> **Step 1. Compute $K_1$ and locate the zero of $G_{L,F_s}(s)$.**
> $$K_1 = \frac{1000\text{ mm/m}}{\rho_w A_d} = \frac{1000\text{ mm/m}}{(800\text{ kg/m}^3)(6.25\text{ m}^2)} = 0.200\text{ mm/kg}$$
> Check the RHP zero condition $K_2 - K_1\tau_s$:
> $$K_2 - K_1\tau_s = 5.0\text{ mm/(kg/s)} - (0.200\text{ mm/kg})(12.0\text{ s}) = 5.0 - 2.4 = +2.60\text{ mm/(kg/s)} > 0$$
> $$z = \frac{K_1}{K_2 - K_1\tau_s} = \frac{0.200}{2.60} = +0.0769\text{ rad/s} \quad (\text{strictly in open RHP})$$
>
> **Step 2. Compute open-loop peak swell and timing.**
> $$t_{\text{peak}} = \tau_s \ln\!\left(\frac{K_2}{K_1\tau_s}\right) = (12.0\text{ s})\ln\!\left(\frac{5.0}{2.4}\right) = (12.0)(0.7340) = 8.81\text{ s after the step}$$
> $$\Delta L_{\text{peak}} = \Delta F_s\Bigl[-K_1 t_{\text{peak}} + K_2\bigl(1 - e^{-t_{\text{peak}}/\tau_s}\bigr)\Bigr]$$
> $$\Delta L_{\text{peak}} = (10.0)\Bigl[-(0.200)(8.81) + (5.0)(1 - 0.4800)\Bigr] = (10.0)(-1.762 + 2.600) = +8.38\text{ mm}$$
>
> **Step 3. Find the open-loop zero-crossing time $t_{\text{zero}}$.**
> Solving $-0.200\,t_{\text{zero}} + 5.0(1 - e^{-t_{\text{zero}}/12.0}) = 0$ numerically yields $t_{\text{zero}} = 20.45\text{ s}$ after the step. For the first $20.5\text{ s}$ after a steam surge, the gauge reads *above* setpoint even though the boiler has already lost $(10\text{ kg/s})(20.45\text{ s}) = 204.5\text{ kg}$ of water!
>
> **Step 4. Interpret single-element vs. three-element closed-loop behavior (Figure 3b).**
> Under single-element PI control, the initial positive swell tricks the controller into cutting feedwater by $-1.74\text{ kg/s}$ right as steam demand rises by $+10\text{ kg/s}$. That starves the drum and drives a $-28.65\text{ mm}$ low-level trough. Under three-element control, the $1:1$ steam-flow feedforward immediately commands $F_{w,\text{sp}} \approx +10\text{ kg/s}$ through the fast inner $FIC$ loop; water inventory stays balanced and the low-level undershoot stops at $-8.76\text{ mm}$.
>
> > [!success] Answer
> > **(a)** **$K_1 = 0.200\text{ mm/kg}$**; RHP zero at **$z = +0.0769\text{ rad/s}$** confirms non-minimum-phase shrink and swell.
> > **(b)** Open-loop peak swell is **$+8.38\text{ mm}$** at **$t_{\text{peak}} = 8.81\text{ s}$** after the step; level crosses back through zero at **$t_{\text{zero}} = 20.45\text{ s}$**.
> > **(c)** Three-element feedforward matches feedwater mass flow to steam mass flow immediately and cuts the low-level drop from **$-28.7\text{ mm}$ to $-8.8\text{ mm}$**.

## 4. Cross-limiting combustion control and multivariable coordination

Now step from the steam drum down to the boiler furnace burners. A boiler master controller monitors main steam header pressure and issues a **Firing Rate Demand (FRD)** in percent of rated capacity ($0\%$ to $100\%$). In a simple parallel positioning system, that single demand moves the fuel valve and the forced-draft (FD) fan damper simultaneously.

Here is the physical hazard: fuel valves are small, fast, and responsive ($\tau_{\text{fuel}} \approx 2\text{ to }4\text{ s}$), whereas FD fan inlet vanes and heavy air ducts are large and sluggish ($\tau_{\text{air}} \approx 6\text{ to }15\text{ s}$). On a sudden load increase, fuel ramps up faster than air, creating a **fuel-rich furnace** filled with unburned combustibles and carbon monoxide. When that pocket later meets hot air, a furnace explosion can occur (an NFPA 85 safety violation). Conversely, on a sudden load drop, if air drops faster than fuel, the same fuel-rich hazard appears.

### 4.1 Metered cross-limiting (lead-lag) combustion control

Industrial water-tube boilers prevent fuel-rich transients using **metered cross-limiting combustion control** (Figure 4a), which places two signal selectors between the Boiler Master FRD and the inner air- and fuel-flow controllers *(Dukelow; Lindsley)*:

> [!info] Cross-limiting combustion control
> **Cross-limiting control** uses a **High-Select ($>$)** block on the air-flow setpoint and a **Low-Select ($<$)** block on the fuel-flow setpoint, with both flows scaled to the same percentage basis ($0\%$ to $100\%$ stoichiometric-plus-excess-air capacity):
>
> $$R_{\text{air}} = \max\!\bigl(\text{FRD},\; F_{\text{fuel, meas}}\bigr), \qquad R_{\text{fuel}} = \min\!\bigl(\text{FRD},\; F_{\text{air, meas}}\bigr)$$
>
> Operating rule: **Air leads fuel on a load increase; fuel leads air on a load decrease.**
>
> *(Dukelow; Lindsley)*

Trace both transients through the two selectors:
- **Load increase ($\text{FRD}$ rises above current flows):** The High-Select passes the higher $\text{FRD}$ straight to the air controller and opens the FD damper right away. Meanwhile, the Low-Select sees $\text{FRD} > F_{\text{air, meas}}$ and **clamps the fuel setpoint to the actual measured air flow**. Fuel cannot climb faster than the air flow physically arrives.
- **Load decrease ($\text{FRD}$ drops below current flows):** The Low-Select passes the lower $\text{FRD}$ straight to the fuel controller and cuts fuel immediately. Meanwhile, the High-Select sees $\text{FRD} < F_{\text{fuel, meas}}$ and **holds the air setpoint at the actual measured fuel flow** until fuel has safely dropped.

To avoid wasting stack heat from excessive excess air during steady operation, a slow **flue-gas $\text{O}_2$ trim controller** adjusts the air-flow scaling factor (typically within $\pm 5\%$ to $\pm 10\%$ authority limits) so excess $\text{O}_2$ tracks a load-dependent target curve (e.g., $2\%$ to $3\%$ $\text{O}_2$ at full load for natural gas/oil, $3\%$ to $4\%$ for pulverized coal) *(Dukelow)*.

### 4.2 Boiler-turbine coordination and Relative Gain Array (RGA) pairing

At the whole-unit level, a steam power plant has two coupled controlled variables (**main steam header pressure $y_1$** and **generator megawatt output $y_2$**) driven by two manipulated variables (**boiler firing rate $u_1$** and **turbine governor valve opening $u_2$**). Opening the turbine valve raises megawatts immediately by drawing stored steam energy from the boiler, but simultaneously *drops* header pressure. Three plant operating modes manage this coupling *(Lindsley)*:

- **Boiler-Following Mode:** The turbine governor controls MW directly (fast grid response); the boiler master follows by adjusting firing rate to restore steam pressure. Fast load pickup, but causes wide pressure swings.
- **Turbine-Following Mode:** The boiler master controls MW via firing rate; the turbine governor adjusts its throttle valve to hold steam pressure tight. Very stable boiler pressure, but slow megawatt response.
- **Coordinated Control Mode:** A unit load demand feeds forward to *both* the boiler master and turbine governor simultaneously while feedback loops trim pressure and MW errors together.

To quantify how strongly two loops interact and which input should pair with which output, process engineers compute Bristol's **Relative Gain Array (RGA)** $\Lambda$ from the steady-state process gain matrix $K$ (where $\Delta\mathbf{y} = K\,\Delta\mathbf{u}$) *(Seborg et al. Ch. 18)*:

$$\Lambda = K \odot (K^{-1})^T$$

where $\odot$ denotes element-by-element (Hadamard) multiplication. For any $2 \times 2$ process $K = \begin{bmatrix} K_{11} & K_{12} \\ K_{21} & K_{22} \end{bmatrix}$, all rows and columns of $\Lambda$ sum to $1$, so the entire array is determined by a single scalar $\lambda_{11}$:

$$\lambda_{11} = \frac{1}{1 - \dfrac{K_{12}K_{21}}{K_{11}K_{22}}}, \qquad \Lambda = \begin{bmatrix} \lambda_{11} & 1 - \lambda_{11} \\ 1 - \lambda_{11} & \lambda_{11} \end{bmatrix}$$

> [!tip] Quick fact
> **RGA pairing rules** *(Seborg et al. Ch. 18)*:
> - Pair inputs and outputs on elements where **$\lambda_{ij}$ is positive and closest to $1.0$**.
> - **Never pair on a negative $\lambda_{ij} < 0$**: closing the other loop reverses the steady-state sign of the plant gain and causes integral windup or closed-loop instability (loss of integrity).
> - When **$\lambda_{11} \approx 0.5$** (as in many boiler-turbine and superheat-reheat units), cross-coupling is severe regardless of pairing, so engineers add **decouplers** or move to **multivariable MPC**.

![[ce-mpc-04-cross-limiting-and-rga.webp|580]]
*(a) Metered cross-limiting combustion control showing High-Select ($>$) on air and Low-Select ($<$) on fuel. (b) Computed boiler load transient (ramp up $60\% \to 85\%$, ramp down $85\% \to 65\%$) in Worked Example 4: air stays strictly above fuel throughout both transients and eliminates the $+6.4\%$ fuel-rich excursion that occurs under unprotected parallel control.*

> [!example] Worked Example 4. Cross-Limiting Safety Verification and $2 \times 2$ Boiler-Turbine RGA Analysis
> *(Adapted from Dukelow and Seborg et al. Ch. 18)*
>
> **(a) Cross-limiting transient:** A boiler ramps firing rate demand from $60\%$ to $85\%$ over $15\text{ s}$, holds steady, and ramps down to $65\%$ over $15\text{ s}$. Its fuel loop has $\tau_{\text{fuel}} = 3.0\text{ s}$ and its air loop has $\tau_{\text{air}} = 8.0\text{ s}$. At $t = 20\text{ s}$ during the ramp-up, $\text{FRD} = 76.7\%$, $F_{\text{air, meas}} = 67.2\%$, and $F_{\text{fuel, meas}} = 64.4\%$. At $t = 72\text{ s}$ during the ramp-down, $\text{FRD} = 75.7\%$, $F_{\text{air, meas}} = 83.4\%$, and $F_{\text{fuel, meas}} = 79.2\%$. Find the active air and fuel setpoints at both instants.
> **(b) Multivariable RGA:** Around $75\%$ load, the steady-state gain matrix linking firing rate $u_1$ ($\%$) and turbine valve $u_2$ ($\%$) to steam pressure $y_1$ ($\text{bar}$) and generator output $y_2$ ($\text{MW}$) is:
> $$K = \begin{bmatrix} 0.40 & -0.35 \\ 0.80 & 0.50 \end{bmatrix}$$
> Compute the RGA $\Lambda$, interpret the loop interaction, and recommend a control pairing.
>
> **Basis:** Flows scaled to identical stoichiometric-plus-excess-air percentage; linearized steady-state gains.
>
> **Step 1. Evaluate cross-limiting selectors at $t = 20\text{ s}$ (ramp-up).**
> $$R_{\text{air}} = \max(\text{FRD},\; F_{\text{fuel, meas}}) = \max(76.7\%,\; 64.4\%) = 76.7\%$$
> $$R_{\text{fuel}} = \min(\text{FRD},\; F_{\text{air, meas}}) = \min(76.7\%,\; 67.2\%) = 67.2\%$$
> Air chases the full demand ($76.7\%$), while fuel is held back at measured air ($67.2\%$) to maintain an air-rich margin. (Without cross-limiting, fuel outruns air by $+6.44\%$.)
>
> **Step 2. Evaluate cross-limiting selectors at $t = 72\text{ s}$ (ramp-down).**
> $$R_{\text{air}} = \max(\text{FRD},\; F_{\text{fuel, meas}}) = \max(75.7\%,\; 79.2\%) = 79.2\%$$
> $$R_{\text{fuel}} = \min(\text{FRD},\; F_{\text{air, meas}}) = \min(75.7\%,\; 83.4\%) = 75.7\%$$
> Fuel drops immediately to the lower demand ($75.7\%$), while air waits at measured fuel ($79.2\%$).
>
> **Step 3. Compute the $2 \times 2$ RGA element $\lambda_{11}$.**
> $$\frac{K_{12}K_{21}}{K_{11}K_{22}} = \frac{(-0.35)(0.80)}{(0.40)(0.50)} = \frac{-0.28}{0.20} = -1.40$$
> $$\lambda_{11} = \frac{1}{1 - (-1.40)} = \frac{1}{2.40} = 0.4167$$
> $$\lambda_{12} = 1 - \lambda_{11} = 1 - 0.4167 = 0.5833$$
> $$\Lambda = \begin{bmatrix} 0.4167 & 0.5833 \\ 0.5833 & 0.4167 \end{bmatrix}$$
>
> **Step 4. Interpret the RGA.**
> Both diagonal ($0.417$) and off-diagonal ($0.583$) elements are positive and close to $0.50$. Neither pairing is unstable (no negative $\lambda_{ij}$), and the off-diagonal pairing ($u_2 \to y_1$ pressure, $u_1 \to y_2$ MW, i.e., Turbine-Following) has a slightly stronger steady-state relative gain ($0.583$ vs. $0.417$). However, because both values sit near $0.5$, single-loop controllers suffer heavy two-way interaction; coordinated feedforward decoupling or multivariable MPC is preferred.
>
> > [!success] Answer
> > **(a)** At $t = 20\text{ s}$: **$R_{\text{air}} = 76.7\%$**, **$R_{\text{fuel}} = 67.2\%$**. At $t = 72\text{ s}$: **$R_{\text{air}} = 79.2\%$**, **$R_{\text{fuel}} = 75.7\%$**.
> > **(b)** **$\Lambda = \begin{bmatrix} 0.417 & 0.583 \\ 0.583 & 0.417 \end{bmatrix}$**; both pairings are positive but strongly coupled ($\approx 0.5$), so coordinated control or MPC is preferred.

## 5. Model Predictive Control (MPC): receding horizon and unconstrained DMC

When a thermal plant or refinery unit has multiple interacting inputs and outputs ($\lambda_{ij} \approx 0.5$), long dead times, and tight operating constraints (valve saturation, superheater tube-metal temperature limits, boiler drum ramp-rate caps), patching together dozens of PID loops, lead-lag compensators, and override selectors becomes brittle and expensive to maintain.

**Model Predictive Control (MPC)** takes a different approach. Think of driving a heavy truck down a winding mountain road: you do not steer by staring solely at the painted line directly beneath your bumper (pure feedback error). Instead, you look ahead down the road over a **prediction horizon**, plan a smooth sequence of steering and throttle adjustments that respects your truck's braking and turning limits, execute **only the immediate next move**, and then look ahead again a moment later to replan from your updated position *(Camacho & Bordons Ch. 1; Seborg et al. Ch. 20)*.

> [!info] Model Predictive Control (MPC) and the receding-horizon principle
> **Model Predictive Control (MPC)** is a discrete-time optimal control strategy that solves a finite-horizon optimization problem online at every sampling instant $k$:
> 1. Measure or estimate the current plant state/output at sample $k$.
> 2. Use an explicit internal plant model to predict future outputs $\hat{y}(k+i\mid k)$ over a **prediction horizon $P$** ($i = 1, \dots, P$).
> 3. Optimize a sequence of **$M$ future control moves** $\Delta u(k), \Delta u(k+1), \dots, \Delta u(k+M-1)$ (**control horizon $M \le P$**) to minimize a quadratic tracking-plus-effort objective subject to physical constraints.
> 4. **Implement only the first move** $\Delta u(k)$, discard the remaining $M - 1$ planned moves, advance to $k + 1$, and repeat (**receding horizon**).
>
> *(Seborg et al. Ch. 20; Camacho & Bordons Ch. 1)*

### 5.1 Step-response models and Dynamic Matrix Control (DMC)

The earliest and most widely deployed industrial MPC algorithm is **Dynamic Matrix Control (DMC)**, developed at Shell Oil in the late 1970s *(Seborg et al. Ch. 20; Camacho & Bordons Ch. 2)*. Instead of deriving differential equations from scratch, plant engineers perform a simple step test on the open-loop plant and record the discrete **unit step-response coefficients** $s_1, s_2, \dots, s_N$ at sampling interval $\Delta t$ (truncated at model horizon $N$ once the step response settles to steady state $s_N \approx K_p$).

By superposition for a linear plant, the predicted output vector $\hat{\mathbf{y}} \in \mathbb{R}^P$ over the next $P$ samples splits cleanly into two parts:

$$\hat{\mathbf{y}} = \hat{\mathbf{y}}^0 + S\,\Delta\mathbf{u}$$

- **$\hat{\mathbf{y}}^0$ (free response, $P \times 1$):** where the plant output would drift over the next $P$ steps if we held the input constant ($\Delta\mathbf{u} = \mathbf{0}$), updated at every sample with the **feedback bias correction** $d(k) = y_m(k) - \hat{y}(k\mid k-1)$. Adding that measured-minus-predicted bias $d(k)$ to every future prediction gives MPC built-in **integral action** (zero steady-state offset against constant unmeasured disturbances and gain mismatch)!
- **$S\,\Delta\mathbf{u}$ (forced response):** the effect of our $M$ planned future input moves $\Delta\mathbf{u} = [\Delta u(k), \Delta u(k+1), \dots, \Delta u(k+M-1)]^T$, where the $P \times M$ lower-triangular **dynamic matrix $S$** is assembled directly from the step-response coefficients:

$$S = \begin{bmatrix} s_1 & 0 & \cdots & 0 \\ s_2 & s_1 & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ s_M & s_{M-1} & \cdots & s_1 \\ \vdots & \vdots & & \vdots \\ s_P & s_{P-1} & \cdots & s_{P-M+1} \end{bmatrix}$$

### 5.2 Quadratic cost function and unconstrained analytical law

Define the **free-response error vector** $\mathbf{e}^0 = \mathbf{r} - \hat{\mathbf{y}}^0$, where $\mathbf{r} \in \mathbb{R}^P$ is the future setpoint trajectory. DMC minimizes the quadratic objective (a finite-horizon discrete cousin of the LQR cost $J = \int (\mathbf{x}^T Q\mathbf{x} + \mathbf{u}^T R\mathbf{u})\,dt$ from [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]] Section 6.3):

$$J(\Delta\mathbf{u}) = (\mathbf{r} - \hat{\mathbf{y}})^T Q (\mathbf{r} - \hat{\mathbf{y}}) + \Delta\mathbf{u}^T R \Delta\mathbf{u} = (\mathbf{e}^0 - S\,\Delta\mathbf{u})^T Q (\mathbf{e}^0 - S\,\Delta\mathbf{u}) + \Delta\mathbf{u}^T R \Delta\mathbf{u}$$

Here $Q \succeq 0$ ($P \times P$) weights output tracking error and $R = \lambda I_M \succ 0$ ($M \times M$) is the **move-suppression matrix** penalizing rapid actuator changes. When no inequality constraints are active, setting the gradient $\nabla_{\Delta\mathbf{u}} J = \mathbf{0}$ gives a closed-form linear least-squares solution *(Seborg et al. Ch. 20; Camacho & Bordons Ch. 2)*:

$$\Delta\mathbf{u}^* = (S^T Q S + R)^{-1} S^T Q\,\mathbf{e}^0$$

Because the receding-horizon rule applies **only the first move $\Delta u(k)$**, unconstrained DMC reduces to a single constant row vector $\mathbf{k}_{\text{DMC}}^T$ (the first row of $(S^T Q S + R)^{-1} S^T Q$) dotted with the predicted error vector:

$$\Delta u(k) = \mathbf{k}_{\text{DMC}}^T\,\mathbf{e}^0$$

### 5.3 Tuning guidelines for $\Delta t$, $P$, $M$, $Q$, and $\lambda$

| Parameter | Physical role | Practical tuning rule *(Seborg et al. Ch. 20)* |
|---|---|---|
| **Sampling time $\Delta t$** | Discretization step | Choose $\Delta t \approx 0.05\,\tau$ to $0.2\,\tau$ (roughly $5$ to $20$ samples per dominant time constant, or $N = 30\text{ to }120$ samples to settling). |
| **Prediction horizon $P$** | Look-ahead window | Must exceed dead time plus open-loop rise/settling time ($P \ge \theta/\Delta t + \text{rise samples}$). Too short causes myopia and instability on inverse-response or delayed plants. |
| **Control horizon $M$** | Degrees of freedom in $\Delta\mathbf{u}$ | Typically $M = 2\text{ to }6$ ($M \ll P$). Larger $M$ gives sharper tracking but aggressive valve movement and higher sensitivity to model error. |
| **Move suppression $\lambda$** | Penalty on $\Delta u^2$ ($R = \lambda I$) | Primary online tuning knob. Increasing $\lambda$ makes the controller smoother, slower, and less sensitive to model mismatch; $\lambda = 0$ can cause severe actuator ringing ("deadbeat" oscillation). |

> [!tip] Quick fact
> Adding the constant output feedback bias $d(k) = y_m(k) - \hat{y}(k\mid k-1)$ to all $P$ future predictions is what gives DMC **offset-free steady-state tracking** against step disturbances, playing the exact same role as the integral term in a PID controller *(Seborg et al. Ch. 20)*.

![[ce-mpc-05-mpc-receding-horizon-dmc.webp|580]]
*(a) Receding-horizon MPC principle showing measured past output, predicted trajectory over horizon $P$, planned control moves over horizon $M$, and implementation of only the first move $u(k)$. (b) Closed-loop DMC step response for Worked Example 5 ($P = 3$, $M = 2$) showing how raising move suppression from $\lambda = 0.1$ to $\lambda = 2.0$ cuts peak actuator effort from $1.03$ to $0.61$ while keeping smooth, offset-free tracking.*

> [!example] Worked Example 5. Building the Dynamic Matrix $S$ and Computing Unconstrained DMC Moves
> *(Adapted from Seborg et al. Ch. 20)*
>
> A first-order thermal plant $G(s) = \dfrac{2.0}{4s + 1}$ is sampled at $\Delta t = 2.0\text{ s}$ with a zero-order hold. Design an unconstrained DMC controller with prediction horizon $P = 3$, control horizon $M = 2$, and output weight $Q = I_3$.
> (a) Compute the first three unit step-response coefficients $s_1, s_2, s_3$ and assemble the $3 \times 2$ dynamic matrix $S$.
> (b) Starting from rest ($y(0) = 0$, $u(-1) = 0$), compute the optimal control sequence $\Delta\mathbf{u}^*$ and the implemented first move $\Delta u(0)$ for a unit setpoint step $\mathbf{r} = [1, 1, 1]^T$ when $\lambda = 0.1$.
> (c) Repeat for $\lambda = 2.0$ and compare the first move and predicted output trajectory $\hat{\mathbf{y}}$.
>
> **Basis:** Exact zero-order-hold step response $s_i = K(1 - e^{-i\Delta t/\tau})$; zero initial state so $\hat{\mathbf{y}}^0 = \mathbf{0}$ and $\mathbf{e}^0 = [1, 1, 1]^T$.
>
> **Step 1. Compute step-response coefficients and assemble $S$.**
> With $K = 2.0$ and $\Delta t/\tau = 2.0\text{ s} / 4.0\text{ s} = 0.50$:
> $$s_1 = 2.0(1 - e^{-0.5}) = 2.0(1 - 0.6065) = 0.7869$$
> $$s_2 = 2.0(1 - e^{-1.0}) = 2.0(1 - 0.3679) = 1.2642$$
> $$s_3 = 2.0(1 - e^{-1.5}) = 2.0(1 - 0.2231) = 1.5537$$
> $$S = \begin{bmatrix} s_1 & 0 \\ s_2 & s_1 \\ s_3 & s_2 \end{bmatrix} = \begin{bmatrix} 0.7869 & 0 \\ 1.2642 & 0.7869 \\ 1.5537 & 1.2642 \end{bmatrix}$$
>
> **Step 2. Form $S^T S$ and $S^T \mathbf{e}^0$.**
> $$S^T S = \begin{bmatrix} 0.7869^2 + 1.2642^2 + 1.5537^2 & (1.2642)(0.7869) + (1.5537)(1.2642) \\ (1.2642)(0.7869) + (1.5537)(1.2642) & 0.7869^2 + 1.2642^2 \end{bmatrix} = \begin{bmatrix} 4.6317 & 2.9592 \\ 2.9592 & 2.2176 \end{bmatrix}$$
> $$S^T \mathbf{e}^0 = \begin{bmatrix} 0.7869 + 1.2642 + 1.5537 \\ 0 + 0.7869 + 1.2642 \end{bmatrix} = \begin{bmatrix} 3.6049 \\ 2.0512 \end{bmatrix}$$
>
> **Step 3. Solve for $\lambda = 0.1$ ($R = 0.1\,I_2$).**
> $$S^T S + 0.1\,I_2 = \begin{bmatrix} 4.7317 & 2.9592 \\ 2.9592 & 2.3176 \end{bmatrix}, \qquad \det = (4.7317)(2.3176) - (2.9592)^2 = 2.2093$$
> $$\Delta\mathbf{u}^* = \frac{1}{2.2093}\begin{bmatrix} 2.3176 & -2.9592 \\ -2.9592 & 4.7317 \end{bmatrix}\begin{bmatrix} 3.6049 \\ 2.0512 \end{bmatrix} = \begin{bmatrix} +1.0342 \\ -0.4355 \end{bmatrix}$$
> Implementing only the first move gives $\Delta u(0) = +1.0342$ (over $2\times$ the final steady-state input $u_{\text{ss}} = 1/K = 0.50$), predicting $\hat{\mathbf{y}} = S\Delta\mathbf{u}^* = [0.814,\; 0.965,\; 1.056]^T$.
>
> **Step 4. Solve for $\lambda = 2.0$ ($R = 2.0\,I_2$).**
> $$S^T S + 2.0\,I_2 = \begin{bmatrix} 6.6317 & 2.9592 \\ 2.9592 & 4.2176 \end{bmatrix}, \qquad \det = (6.6317)(4.2176) - (2.9592)^2 = 19.213$$
> $$\Delta\mathbf{u}^* = \frac{1}{19.213}\begin{bmatrix} 4.2176 & -2.9592 \\ -2.9592 & 6.6317 \end{bmatrix}\begin{bmatrix} 3.6049 \\ 2.0512 \end{bmatrix} = \begin{bmatrix} +0.4754 \\ +0.1528 \end{bmatrix}$$
> Raising $\lambda$ from $0.1$ to $2.0$ cuts the first actuator kick by more than half (from $1.034$ to $0.475$) and yields a smooth, non-overshooting predicted trajectory $\hat{\mathbf{y}} = [0.374,\; 0.721,\; 0.932]^T$.
>
> > [!success] Answer
> > **(a)** $s_1 = 0.7869$, $s_2 = 1.2642$, $s_3 = 1.5537$.
> > **(b)** At $\lambda = 0.1$: $\Delta\mathbf{u}^* = [1.034,\; -0.436]^T$; implement **$\Delta u(0) = +1.034$**.
> > **(c)** At $\lambda = 2.0$: $\Delta\mathbf{u}^* = [0.475,\; 0.153]^T$; implement **$\Delta u(0) = +0.475$** (smoother actuator action, no overshoot).

## 6. Constrained state-space MPC and Quadratic Programming

In a real steam plant or chemical process, the most profitable operating point almost always sits right against physical limits: maximum allowable superheater outlet temperature ($540\,^\circ\text{C}$ for ferritic alloy tubes), drum-metal thermal-stress ramp caps ($^\circ\text{C/min}$), valve travel bounds ($0\%$ to $100\%$), and actuator slew-rate limits. A conventional PID or unconstrained DMC controller computes an aggressive command (such as $\Delta u(0) = 1.034$ in Worked Example 5), slams into the valve stop, and simply gets clipped after the fact. **Constrained MPC** solves this cleanly by embedding every physical bound directly inside the online optimization problem *(Rawlings et al. Ch. 1–2; Camacho & Bordons Ch. 7)*.

### 6.1 Discrete state-space prediction and the convex QP

Modern industrial and aerospace MPC formulations prefer discrete **state-space models** over finite step-response tables because state-space handles unstable plants, integrating boiler drums, and multivariable MIMO dynamics compactly using the exact $(A, B, C)$ framework from [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]] Sections 5 and 6 *(Rawlings et al. Ch. 1)*:

$$\mathbf{x}(k+1) = A_d\,\mathbf{x}(k) + B_d\,\mathbf{u}(k), \qquad \mathbf{y}(k) = C_d\,\mathbf{x}(k)$$

When internal states are unmeasured, a discrete **Luenberger observer** or **Kalman filter** supplies $\hat{\mathbf{x}}(k)$ at each step. Rolling the state equation forward $P$ steps expresses future outputs as an affine function of the current state and future control moves:

$$\mathbf{Y} = \Phi\,\hat{\mathbf{x}}(k) + \Gamma\,\mathbf{U}$$

Substituting this prediction (or the DMC relation $\hat{\mathbf{y}} = \hat{\mathbf{y}}^0 + S\,\Delta\mathbf{u}$) into the quadratic cost produces a standard **Quadratic Program (QP)**:

$$\min_{\Delta\mathbf{u}} \;\frac{1}{2}\Delta\mathbf{u}^T H\,\Delta\mathbf{u} + \mathbf{f}^T\Delta\mathbf{u} \qquad \text{subject to} \qquad A_{\text{ineq}}\,\Delta\mathbf{u} \le \mathbf{b}_{\text{ineq}}$$

where the Hessian $H = 2(S^T Q S + R)$ is symmetric positive definite ($H \succ 0$) whenever $R \succ 0$, and $\mathbf{f} = -2 S^T Q\,\mathbf{e}^0$. Because $H \succ 0$ and the inequality constraints define a convex polygon (polytope), the QP is **strictly convex**: it has a **unique global minimum** that active-set or interior-point solvers find reliably in milliseconds *(Camacho & Bordons Ch. 7; Seborg et al. Ch. 20)*.

### 6.2 Hard input constraints versus softened output constraints

MPC enforces three distinct classes of operational constraints *(Seborg et al. Ch. 20; Camacho & Bordons Ch. 7)*:

1. **Input slew-rate (move) limits (hard):** $\Delta u_{\min} \le \Delta u(k+j) \le \Delta u_{\max}$ protects valve actuators, FD fan motors, and boiler pressure parts from rapid thermal shock.
2. **Input magnitude limits (hard):** $u_{\min} \le u(k-1) + \sum_{l=0}^{j} \Delta u(k+l) \le u_{\max}$ respects physical valve travel ($0\%$ to $100\%$) and pump capacity.
3. **Output / state limits (softened with slack variables):** $y_{\min} - \epsilon \le \hat{y}(k+i) \le y_{\max} + \epsilon$, with slack variable $\epsilon \ge 0$ penalized heavily via $+\rho\,\epsilon^2$ in the cost function.

Why soften output constraints instead of making them hard? Suppose an unexpected tube leak or ambient surge pushes measured steam temperature momentarily above $y_{\max}$. Under a **hard** output constraint, no feasible valve move within $[u_{\min}, u_{\max}]$ can bring $\hat{y}(k+1)$ back below $y_{\max}$ in one sample, so the QP solver returns **infeasible** and trips off! Adding a heavily penalized slack variable $\epsilon \ge 0$ guarantees the QP always finds a feasible solution that drives the output back inside $[y_{\min}, y_{\max}]$ as fast as actuator limits physically allow *(Rawlings et al. Ch. 2; Seborg et al. Ch. 20)*.

### 6.3 Closed-loop stability and the industrial control hierarchy

Unlike infinite-horizon LQR ([[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]] Section 6.3), finite-horizon MPC does not automatically guarantee closed-loop stability if $P$ is chosen too short. Modern state-space MPC guarantees recursive feasibility and nominal closed-loop stability by appending a **terminal cost** $\mathbf{x}(k+P)^T P_f\,\mathbf{x}(k+P)$ (where $P_f$ solves the discrete algebraic Riccati equation of infinite-horizon LQR) and a **terminal invariant set** constraint at the end of the horizon *(Rawlings et al. Ch. 2)*.

In real power plants and refineries, MPC rarely replaces PID directly at the valve level. Instead, plant automation runs in a **three-layer hierarchy** *(Seborg et al. Ch. 20)*:
- **Layer 1 (Regulatory control, 0.1 to 5 s):** Fast PID, cascade, three-element drum-level, and cross-limiting safety loops that reject local flow/pressure upsets and stay running even if supervisory software is taken offline.
- **Layer 2 (Supervisory MPC, 10 s to 5 min):** Multivariable constrained QP optimizer that coordinates coupled setpoints (steam temperature, pressure, $\text{O}_2$, load ramps) while honoring plant constraints.
- **Layer 3 (Real-Time Optimization, RTO, 1 to 8 hr):** Nonlinear steady-state economic optimizer that computes the lowest-cost operating targets and hands them down to MPC.

> [!tip] Quick fact
> **Hard vs. soft constraints in MPC:** Actuator magnitude ($u$) and slew-rate ($\Delta u$) limits are enforced as **hard constraints** (physical hardware stops), whereas controlled-output limits ($y$) are implemented as **soft constraints** with heavily penalized slack variables $\epsilon \ge 0$ so an unexpected disturbance does not make the online QP infeasible *(Seborg et al. Ch. 20; Rawlings et al. Ch. 2)*.

![[ce-mpc-06-constrained-mpc-qp.webp|580]]
*(a) Level contours of the 2-step QP objective $J(\Delta u(0), \Delta u(1))$ in Worked Example 6 with the feasible polytope (shaded green), showing the unconstrained minimum at $(1.03, -0.44)$ pulled onto the active vertex $(0.40, 0.30)$. (b) Closed-loop receding-horizon trajectories under $|\Delta u| \le 0.40$ and $0 \le u \le 0.70$, tracking $r = 1.0$ smoothly without violating either actuator limit.*

> [!example] Worked Example 6. Solving a Two-Step Constrained MPC Quadratic Program
> *(Adapted from Camacho & Bordons Ch. 7 and Seborg et al. Ch. 20)*
>
> Take the thermal plant and DMC matrices from Worked Example 5 ($G(s) = \dfrac{2.0}{4s + 1}$, $\Delta t = 2.0\text{ s}$, $P = 3$, $M = 2$, $Q = I_3$, $\lambda = 0.1$), where the unconstrained optimum for $\mathbf{r} = [1, 1, 1]^T$ from $u(-1) = 0$ was $\Delta\mathbf{u}^*_{\text{unc}} = [1.0342,\; -0.4355]^T$.
> Now impose two hard actuator limits:
> - Slew-rate limit: $-0.40 \le \Delta u(j) \le +0.40$ for $j = 0, 1$.
> - Magnitude limit: $0 \le u(j) \le 0.70$ for $j = 0, 1$.
>
> (a) Write the QP matrices $H$, $\mathbf{f}$, and linear inequality constraints in terms of $\Delta\mathbf{u} = [\Delta u(0),\; \Delta u(1)]^T$.
> (b) Solve the constrained QP using the active-set method and compare the optimal cost $J$ and predicted output $\hat{\mathbf{y}}$ against the unconstrained solution.
>
> **Basis:** Strictly convex QP with $H = 2(S^T S + \lambda I_2) \succ 0$; $u(0) = \Delta u(0)$ and $u(1) = \Delta u(0) + \Delta u(1)$ since $u(-1) = 0$.
>
> **Step 1. Assemble the QP Hessian $H$ and linear vector $\mathbf{f}$.**
> Using $S^T S + 0.1\,I_2$ and $S^T\mathbf{e}^0$ from Worked Example 5:
> $$H = 2(S^T S + 0.1\,I_2) = \begin{bmatrix} 9.4634 & 5.9184 \\ 5.9184 & 4.6352 \end{bmatrix}, \qquad \mathbf{f} = -2 S^T \mathbf{e}^0 = \begin{bmatrix} -7.2098 \\ -4.1024 \end{bmatrix}$$
> The inequality constraints on $\Delta\mathbf{u}$ are:
> $$0 \le \Delta u(0) \le 0.40, \qquad -0.40 \le \Delta u(1) \le 0.40, \qquad 0 \le \Delta u(0) + \Delta u(1) \le 0.70$$
>
> **Step 2. Test the first active constraint ($\Delta u(0) = 0.40$).**
> Since the unconstrained optimum $\Delta u(0) = 1.0342$ violates the upper slew-rate bound $+0.40$, pin $\Delta u(0) = 0.40$ and minimize $\frac{1}{2}\Delta\mathbf{u}^T H \Delta\mathbf{u} + \mathbf{f}^T\Delta\mathbf{u}$ with respect to $\Delta u(1)$:
> $$\frac{\partial J}{\partial \Delta u(1)} = H_{12}\Delta u(0) + H_{22}\Delta u(1) + f_2 = 0$$
> $$\Delta u(1)_{\text{free}} = -\frac{(5.9184)(0.40) + (-4.1024)}{4.6352} = -\frac{2.3674 - 4.1024}{4.6352} = +0.3743$$
>
> **Step 3. Check magnitude feasibility of $u(1) = \Delta u(0) + \Delta u(1)$.**
> $$u(1) = 0.40 + 0.3743 = 0.7743 > u_{\max} = 0.70 \quad (\text{violates upper magnitude cap!})$$
> Therefore, the upper magnitude cap $\Delta u(0) + \Delta u(1) = 0.70$ also becomes active, pinning the unique constrained optimum at the feasible vertex:
> $$\Delta u(0)^* = 0.40, \qquad \Delta u(1)^* = 0.70 - 0.40 = 0.30$$
>
> **Step 4. Evaluate predicted outputs and quadratic cost $J$.**
> $$\hat{\mathbf{y}}_{\text{con}} = S\begin{bmatrix} 0.40 \\ 0.30 \end{bmatrix} = \begin{bmatrix} (0.7869)(0.40) \\ (1.2642)(0.40) + (0.7869)(0.30) \\ (1.5537)(0.40) + (1.2642)(0.30) \end{bmatrix} = \begin{bmatrix} 0.3148 \\ 0.7418 \\ 1.0008 \end{bmatrix}$$
> $$J_{\text{con}} = (1 - 0.3148)^2 + (1 - 0.7418)^2 + (1 - 1.0008)^2 + 0.1(0.40^2 + 0.30^2) = 0.4695 + 0.0667 + 0.0000 + 0.0250 = 0.5612$$
> Compare against the unconstrained cost $J_{\text{unc}} = 0.1650$. Notice how the QP automatically raises $\Delta u(1)$ from $-0.436$ (unconstrained) to $+0.300$ (constrained) to compensate for the rate-limited first move, hitting $\hat{y}(3) = 1.001$ cleanly on target at step 3!
>
> > [!success] Answer
> > **(a)** **$H = \begin{bmatrix} 9.463 & 5.918 \\ 5.918 & 4.635 \end{bmatrix}$**, **$\mathbf{f} = \begin{bmatrix} -7.210 \\ -4.102 \end{bmatrix}$**, subject to $0 \le \Delta u(0) \le 0.40$, $|\Delta u(1)| \le 0.40$, and $0 \le \Delta u(0) + \Delta u(1) \le 0.70$.
> > **(b)** Both constraints are active at **$\Delta\mathbf{u}^*_{\text{QP}} = [0.40,\; 0.30]^T$** ($u = [0.40,\; 0.70]$), giving **$\hat{\mathbf{y}} = [0.315,\; 0.742,\; 1.001]^T$** and **$J_{\text{con}} = 0.561$** (vs. $J_{\text{unc}} = 0.165$).

## 7. Self-checks

> [!question]- 1. A jacketed batch reactor has a primary vessel temperature time constant $\tau_1 = 25\text{ min}$ and a cooling-jacket temperature time constant $\tau_2 = 3\text{ min}$. An inner proportional controller has loop gain $K_{c2}K_2 = 5$. What is the effective inner closed-loop time constant $\tau_{2,\text{cl}}$, and what fraction of a cooling-water inlet temperature upset passes through the inner loop at steady state?
> > [!success]- Answer
> > First check time-scale separation: $\tau_1/\tau_2 = 25/3 = 8.33 \ge 5$ (strong cascade candidate). Effective inner time constant is $\tau_{2,\text{cl}} = \dfrac{\tau_2}{1 + K_{c2}K_2} = \dfrac{3\text{ min}}{1 + 5} = \mathbf{0.50\text{ min}}$. Steady-state supply disturbance attenuation factor is $\dfrac{1}{1 + K_{c2}K_2} = \dfrac{1}{6} = \mathbf{16.7\%}$ (an $83.3\%$ reduction).

> [!question]- 2. A heat exchanger has process transfer function $G_p(s) = \dfrac{3.0(1 - 2s)e^{-5s}}{12s + 1}$ and disturbance transfer function $G_d(s) = \dfrac{1.5\,e^{-3s}}{8s + 1}$. Identify the **two** reasons why the ideal feedforward controller $G_{ff,\text{ideal}}(s) = -G_d(s)/G_p(s)$ cannot be implemented as written.
> > [!success]- Answer
> > (1) **Dead-time non-causality:** $\theta_d - \theta_p = 3\text{ s} - 5\text{ s} = -2\text{ s} < 0$, which requires a non-causal future predictor $e^{+2s}$. (2) **Unstable RHP zero inversion:** $G_p(s)$ contains a RHP zero at $s = +0.5\text{ rad/s}$; inverting $(1 - 2s)$ places an unstable pole at $s = +0.5\text{ rad/s}$ inside $G_{ff}(s)$; the feedforward output then blows up exponentially.

> [!question]- 3. Why does a single-element drum-level PI controller drive the feedwater valve in the **wrong direction** immediately after a sudden increase in boiler steam demand?
> > [!success]- Answer
> > The sudden steam draw drops drum pressure slightly, causing submerged steam bubbles in the risers and drum to expand (**swell**). The apparent drum level rises above setpoint even though total water mass is falling. A single-element level controller sees high level and *closes* the feedwater valve, compounding the mass deficit until the bubbles clear and level plunges dangerously low.

> [!question]- 4. During a rapid boiler load **decrease**, Firing Rate Demand drops from $80\%$ to $60\%$ while measured fuel flow is $76\%$ and measured air flow is $78\%$. Under metered cross-limiting control, what are the immediate setpoints sent to the fuel controller and the air controller?
> > [!success]- Answer
> > Fuel uses Low-Select: $R_{\text{fuel}} = \min(\text{FRD},\; F_{\text{air, meas}}) = \min(60\%,\; 78\%) = \mathbf{60\%}$ (fuel cuts back immediately). Air uses High-Select: $R_{\text{air}} = \max(\text{FRD},\; F_{\text{fuel, meas}}) = \max(60\%,\; 76\%) = \mathbf{76\%}$ (air waits for measured fuel to drop first, keeping the furnace air-rich).

> [!question]- 5. A $2 \times 2$ process has steady-state gain matrix $K = \begin{bmatrix} 2 & 3 \\ 4 & 2 \end{bmatrix}$. Compute $\lambda_{11}$ and state which input-output pairing is required for closed-loop integrity.
> > [!success]- Answer
> > $\dfrac{K_{12}K_{21}}{K_{11}K_{22}} = \dfrac{(3)(4)}{(2)(2)} = 3.0 \implies \lambda_{11} = \dfrac{1}{1 - 3.0} = \mathbf{-0.50}$, so $\Lambda = \begin{bmatrix} -0.50 & 1.50 \\ 1.50 & -0.50 \end{bmatrix}$. Because $\lambda_{11} < 0$, you must **avoid** the diagonal pairing and pair on the positive off-diagonal elements: **$u_2 \to y_1$** and **$u_1 \to y_2$**.

> [!question]- 6. In Dynamic Matrix Control (DMC), why does the controller compute $M$ future control moves $\Delta u(k), \dots, \Delta u(k+M-1)$ at every step if it only ever applies the first move $\Delta u(k)$?
> > [!success]- Answer
> > Optimizing $M$ moves over the look-ahead horizon $P$ lets the controller account for slow dynamics, dead times, and upcoming constraints (so it starts braking or ramping early rather than acting myopically). Applying only the first move and re-solving at $k + 1$ with fresh measurements converts an open-loop trajectory plan into **closed-loop feedback** that rejects newly arrived disturbances and model mismatch.

> [!question]- 7. Why do industrial MPC engineers enforce valve travel limits ($0\% \le u \le 100\%$) as **hard constraints** but enforce superheater outlet temperature limits ($T \le 540\,^\circ\text{C}$) as **soft constraints** with a slack variable $\epsilon \ge 0$?
> > [!success]- Answer
> > A valve physically cannot move past $0\%$ or $100\%$, so hard input constraints are always feasible as long as $u_{\min} \le u_{\max}$. By contrast, an unmeasured disturbance can push measured temperature above $540\,^\circ\text{C}$ where no feasible valve move can restore $T \le 540\,^\circ\text{C}$ within one sample; a hard output constraint would cause QP infeasibility and trip MPC off, whereas a heavily penalized slack variable keeps the QP solvable and drives $T$ back under $540\,^\circ\text{C}$ as fast as possible.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Cascade inner-loop speedup and supply disturbance attenuation
- **Spot it:** Two transfer functions in series ($G_1$ slow primary, $G_2$ fast secondary) with a disturbance entering inside the inner loop; asked for $\tau_{2,\text{cl}}$, bandwidth ratio, or disturbance attenuation.
- **3-Minute Steps:**
  1. Check time-scale ratio $\tau_1/\tau_2 \ge 3\text{ to }5$.
  2. Compute inner loop gain $L_{2,0} = K_{c2}K_2$.
  3. Inner closed-loop gain $K_{2,\text{cl}} = L_{2,0}/(1 + L_{2,0})$, shrunk lag $\tau_{2,\text{cl}} = \tau_2/(1 + L_{2,0})$, and DC disturbance attenuation factor $= 1/(1 + L_{2,0})$.
- **Traps & conventions:** Cascade attenuates disturbances inside $G_2$ only; do not apply $1/(1 + L_{2,0})$ to a load disturbance $D_1$ entering downstream of the inner sensor.
- **Sanity check:** $\tau_{2,\text{cl}}$ must always be strictly smaller than $\tau_2$, and $K_{2,\text{cl}}$ must sit between $0$ and $1$.

### Pattern 2: Ideal FOPDT feedforward design and realizability check
- **Spot it:** Given $G_p(s)$ and $G_d(s)$ (usually FOPDT with dead times $\theta_p, \theta_d$); asked for $G_{ff}(s)$, realizability, or initial step kick.
- **3-Minute Steps:**
  1. Write $G_{ff}(s) = -G_d(s)/G_p(s) = (-K_d/K_p)\,\dfrac{\tau_p s + 1}{\tau_d s + 1}\,e^{-(\theta_d - \theta_p)s}$.
  2. Check 3 tests: proper ($\deg\text{den} \ge \deg\text{num}$), causal dead time ($\theta_d \ge \theta_p$), and no RHP zero in $G_p(s)$.
  3. If $\theta_d < \theta_p$, drop $e^{+(\theta_p - \theta_d)s}$ (set $\theta_{ff} = 0$). Initial kick $= K_{ff}(\tau_p/\tau_d)\Delta D$.
- **Traps & conventions:** Do not drop the **minus sign** in $K_{ff} = -K_d/K_p$! If $K_d < 0$ and $K_p > 0$, then $K_{ff} > 0$ (open the heating valve when cold flow increases).
- **Sanity check:** Verify physical sign: a positive disturbance that cools the process must trigger a positive heating command.

### Pattern 3: Drum-boiler shrink-and-swell RHP zero and peak swell
- **Spot it:** Boiler drum transfer function $G_{L,F_s}(s) = -K_1/s + K_2/(\tau_s s + 1)$ or drum area $A_d$ and density $\rho_w$; asked for RHP zero, $t_{\text{peak}}$, or $\Delta L_{\text{peak}}$.
- **3-Minute Steps:**
  1. If needed, compute $K_1 = 1000/(\rho_w A_d)$ in $\text{mm/kg}$.
  2. Combine numerator: $(K_2 - K_1\tau_s)s - K_1 \implies$ RHP zero $z = K_1/(K_2 - K_1\tau_s)$ when $K_2 > K_1\tau_s$.
  3. Compute $t_{\text{peak}} = \tau_s \ln(K_2/(K_1\tau_s))$ and plug into $\Delta L_{\text{peak}} = \Delta F_s[-K_1 t_{\text{peak}} + K_2(1 - e^{-t_{\text{peak}}/\tau_s})]$.
- **Traps & conventions:** Never confuse $t_{\text{peak}}$ (where swell stops rising) with $t_{\text{zero}}$ (where level finally falls back to $0\text{ mm}$, always larger than $t_{\text{peak}}$).
- **Sanity check:** At $t_{\text{peak}}$, $e^{-t_{\text{peak}}/\tau_s}$ must equal $K_1\tau_s/K_2$, which makes $\Delta L_{\text{peak}} > 0$ for $\Delta F_s > 0$.

### Pattern 4: Cross-limiting selectors and $2 \times 2$ RGA pairing
- **Spot it:** Boiler load ramp with FRD, $F_{\text{air}}$, $F_{\text{fuel}}$ percentages, OR a $2 \times 2$ steady-state gain matrix $K$ asking for $\Lambda$ and loop pairing.
- **3-Minute Steps:**
  1. Cross-limiting: $R_{\text{air}} = \max(\text{FRD}, F_{\text{fuel}})$ and $R_{\text{fuel}} = \min(\text{FRD}, F_{\text{air}})$.
  2. RGA: compute $\lambda_{11} = 1/[1 - (K_{12}K_{21})/(K_{11}K_{22})]$, then fill $\lambda_{22} = \lambda_{11}$ and $\lambda_{12} = \lambda_{21} = 1 - \lambda_{11}$.
  3. Pair on positive $\lambda_{ij}$ closest to $1$; reject any negative $\lambda_{ij}$.
- **Traps & conventions:** Never swap High-Select and Low-Select (putting Low-Select on air starves the furnace on ramp-up!). In RGA, watch the signs of $K_{12}$ and $K_{21}$ carefully.
- **Sanity check:** Every row and every column of $\Lambda$ must sum to exactly $1.000$.

### Pattern 5: Dynamic Matrix Control (DMC) and active-set QP check
- **Spot it:** Discrete step-response values $s_1, s_2, \dots, s_P$, horizons $P, M$, weight $\lambda$, and error $\mathbf{e}^0$; asked for $S$, $\Delta\mathbf{u}^*$, or constrained first move.
- **3-Minute Steps:**
  1. Build lower-triangular $P \times M$ matrix $S$ with column 1 $= [s_1, \dots, s_P]^T$ and each next column shifted down one row (zeros above diagonal).
  2. Compute $\Delta\mathbf{u}^* = (S^T Q S + \lambda I_M)^{-1} S^T Q \mathbf{e}^0$; remember to **implement only $\Delta u(0)$**!
  3. If constrained and $\Delta u(0)$ violates a bound, pin it at the bound and re-solve the reduced quadratic for $\Delta u(1)$, checking $u_{\min} \le u(1) \le u_{\max}$.
- **Traps & conventions:** Do not confuse $\Delta u(k)$ (the incremental **move**) with $u(k) = u(k-1) + \Delta u(k)$ (the absolute **valve position**).
- **Sanity check:** Increasing $\lambda$ must always decrease $|\Delta u(0)|$; for $M = 1$, $\Delta u(0) = (\mathbf{s}^T \mathbf{e}^0)/(\mathbf{s}^T \mathbf{s} + \lambda)$.

## Appendix A. Formula sheet

### Cascade, feedforward, and boiler drum dynamics

| Quantity | Formula | Units / notes |
|---|---|---|
| Inner closed-loop lag (P inner loop) | $K_{2,\text{cl}} = \dfrac{K_{c2}K_2}{1 + K_{c2}K_2}$, $\quad \tau_{2,\text{cl}} = \dfrac{\tau_2}{1 + K_{c2}K_2}$ | Requires $\tau_1/\tau_2 \ge 3\text{ to }5$ |
| Inner DC disturbance attenuation | $\left.\dfrac{Y_2}{D_2}\right|_{s=0} = \dfrac{K_2}{1 + K_{c2}K_2}$ | Factor $1/(1 + K_{c2}K_2)$ reduction |
| Ideal feedforward controller | $G_{ff}(s) = -\dfrac{G_d(s)}{G_p(s)}$ | Does not alter $1 + G_c G_p = 0$ |
| FOPDT lead-lag feedforward | $G_{ff}(s) = -\dfrac{K_d}{K_p}\left(\dfrac{\tau_p s + 1}{\tau_d s + 1}\right)e^{-(\theta_d - \theta_p)s}$ | Causal iff $\theta_d \ge \theta_p$ |
| Drum shrink-and-swell transfer function | $G_{L,F_s}(s) = -\dfrac{K_1}{s} + \dfrac{K_2}{\tau_s s + 1} = \dfrac{(K_2 - K_1\tau_s)s - K_1}{s(\tau_s s + 1)}$ | RHP zero $z = \dfrac{K_1}{K_2 - K_1\tau_s}$ if $K_2 > K_1\tau_s$ |
| Drum mass-balance gain & peak swell time | $K_1 = \dfrac{1000}{\rho_w A_d}$, $\quad t_{\text{peak}} = \tau_s \ln\!\left(\dfrac{K_2}{K_1\tau_s}\right)$ | $K_1$ in $\text{mm/kg}$, $t_{\text{peak}}$ in $\text{s}$ |

### Cross-limiting, RGA, and Model Predictive Control

| Quantity | Formula | Units / notes |
|---|---|---|
| Cross-limiting combustion selectors | $R_{\text{air}} = \max(\text{FRD}, F_{\text{fuel}})$, $\quad R_{\text{fuel}} = \min(\text{FRD}, F_{\text{air}})$ | Air leads up; fuel leads down |
| Relative Gain Array (general and $2 \times 2$) | $\Lambda = K \odot (K^{-1})^T$, $\quad \lambda_{11} = \dfrac{1}{1 - \frac{K_{12}K_{21}}{K_{11}K_{22}}}$ | Row/column sums $= 1$; never pair $\lambda_{ij} < 0$ |
| DMC prediction with feedback bias | $\hat{\mathbf{y}} = \hat{\mathbf{y}}^0 + S\,\Delta\mathbf{u}$, $\quad d(k) = y_m(k) - \hat{y}(k\mid k-1)$ | Bias $d(k)$ gives integral action |
| Unconstrained DMC optimal moves | $\Delta\mathbf{u}^* = (S^T Q S + R)^{-1} S^T Q (\mathbf{r} - \hat{\mathbf{y}}^0)$ | Apply only first element $\Delta u(k)$ |
| Constrained MPC Quadratic Program | $\min_{\Delta\mathbf{u}}\;\frac{1}{2}\Delta\mathbf{u}^T H \Delta\mathbf{u} + \mathbf{f}^T\Delta\mathbf{u}$, $\quad H = 2(S^T Q S + R)$ | $\mathbf{f} = -2 S^T Q \mathbf{e}^0$; strictly convex if $R \succ 0$ |

## Appendix B. Board traps

1. **Assuming cascade control fixes disturbances entering the primary stage $G_1$.** The inner loop only rejects disturbances $D_2$ inside its own feedback path; disturbances entering downstream of the inner sensor still rely solely on the slow outer loop.
2. **Tuning the outer cascade loop before the inner loop.** Changing inner-loop gain alters the effective plant $G_{2,\text{cl}}(s)$ seen by the outer controller. Always tune the inner loop first with the outer loop in manual.
3. **Dropping the minus sign in $G_{ff}(s) = -G_d(s)/G_p(s)$.** Forgetting the negative sign makes feedforward *reinforce* the disturbance instead of cancelling it.
4. **Trying to implement a negative feedforward dead time $e^{+(\theta_p - \theta_d)s}$.** When $\theta_d < \theta_p$, the disturbance hits the process faster than the manipulated variable can react; you must set $\theta_{ff} = 0$ because a causal controller cannot predict future steps.
5. **Inverting a non-minimum-phase RHP zero inside $G_{ff}(s)$.** Putting $(1 - s/z)$ in the denominator of $G_{ff}(s)$ creates an unstable RHP pole that drives the actuator straight into saturation.
6. **Using feedforward alone without feedback trim.** Any unmeasured disturbance or $5\%$ gain mismatch leaves permanent steady-state offset unless a feedback PI loop trims the output.
7. **Using uncompensated differential-pressure steam flow in three-element drum control.** When drum pressure changes during a load swing, steam density changes; without pressure/temperature density compensation, the mass balance $F_w = F_s$ breaks down.
8. **Keeping three-element drum control active during low-load startup.** Below roughly $15\%$ to $25\%$ boiler load, orifice flow transmitters become noisy and inaccurate; switch to single-element level control during startup.
9. **Reversing High-Select and Low-Select in cross-limiting combustion control.** Putting Low-Select on air and High-Select on fuel forces fuel to lead air on ramp-up and creates an explosive fuel-rich furnace.
10. **Pairing a $2 \times 2$ plant on a negative RGA entry ($\lambda_{ij} < 0$).** Negative relative gain means closing the sibling loop reverses the steady-state process gain sign and destabilizes integral control.
11. **Confusing incremental move $\Delta u(k)$ with absolute input $u(k)$ in DMC.** The DMC vector $\Delta\mathbf{u}^*$ gives changes in actuator position; the actual valve command is $u(k) = u(k-1) + \Delta u(k)$.
12. **Making MPC output constraints hard instead of soft.** Unexpected disturbances can push measured outputs outside $[y_{\min}, y_{\max}]$ temporarily; hard output bounds trigger QP infeasibility, whereas heavily penalized slack variables keep MPC online.

## Appendix C. Source index and figure specifications

### Source index

| Source | Chapters / scope used | Sections in this pack |
|---|---|---|
| Dale E. Seborg, Thomas F. Edgar, Duncan A. Mellichamp & Francis J. Doyle III, *Process Dynamics and Control* (4th ed., Wiley, 2016) | Ch. 15 (Feedforward & Ratio Control, pp. 262-278), Ch. 16 (Cascade & Enhanced Single-Loop Control, pp. 279-299), Ch. 18 (Multiloop & RGA, pp. 326-349), Ch. 20 (Model Predictive Control & DMC, pp. 368-394) | Sections 1, 2, 4, 5, 6; Worked Examples 1, 2, 4, 5, 6 |
| Sam G. Dukelow, *The Control of Boilers* (2nd ed., ISA, 1991) | Ch. 4 (Basic Loops), Drum-Level 1/2/3-Element Control, Metered Cross-Limiting Combustion Control, Superheat Spray Cascade | Sections 1, 2, 3, 4; Worked Examples 3, 4 |
| Eduardo F. Camacho & Carlos Bordons, *Model Predictive Control* (2nd ed., Springer, 2004) | Ch. 1-2 (Receding-Horizon MPC & DMC), Ch. 7 (Constrained MPC & QP) | Sections 5, 6; Worked Examples 5, 6 |
| James B. Rawlings, David Q. Mayne & Moritz M. Diehl, *Model Predictive Control: Theory, Computation, and Design* (2nd ed., Nob Hill, 2017) | Ch. 1-2 (State-Space MPC, Terminal Cost Stability, Soft Constraints) | Section 6 |
| Karl J. Åström & Rodney D. Bell (2000), "Drum-boiler dynamics," *Automatica* 36(3), pp. 363-378 | Physical shrink-and-swell transfer function and RHP zero analysis | Section 3; Worked Example 3 |
| David Lindsley, *Power-Plant Control and Instrumentation* (IEE/IET, 2000) | Boiler-following, turbine-following, and coordinated unit control; 3-element startup switching | Sections 3, 4 |

### Figure inventory (`Images/`)

| Figure file | Section | Description and data basis |
|---|---|---|
| `ce-mpc-01-cascade-disturbance-rejection.webp` | Section 1 | (a) Cascade control block diagram enclosing supply disturbance $D_2(s)$. (b) Computed primary outlet temperature response to unit step $D_2$ for single-loop PI vs. cascade PI+P in Worked Example 1 (90% peak reduction). |
| `ce-mpc-02-feedforward-lead-lag.webp` | Section 2 | (a) Feedforward-plus-feedback block diagram. (b) Computed feedwater preheater outlet temperature deviation for a $+1\text{ kg/s}$ cold-water step across feedback-only, static FF+PI, dynamic FF (15% gain error)+PI, and exact dynamic FF+PI in Worked Example 2. |
| `ce-mpc-03-three-element-drum-level.webp` | Section 3 | (a) Three-element boiler drum-level control schematic (LT, $\text{FT}_s$, $\text{FT}_w$, LIC, FIC, FCV). (b) Computed drum-level deviation after a $+10\text{ kg/s}$ steam surge comparing single-element PI vs. three-element control in Worked Example 3. |
| `ce-mpc-04-cross-limiting-and-rga.webp` | Section 4 | (a) Metered cross-limiting combustion control diagram with High-Select ($>$) and Low-Select ($<$). (b) Computed boiler load ramp-up ($60\% \to 85\%$) and ramp-down ($85\% \to 65\%$) trajectories showing air leading up and fuel leading down in Worked Example 4. |
| `ce-mpc-05-mpc-receding-horizon-dmc.webp` | Section 5 | (a) Receding-horizon MPC schematic showing prediction horizon $P$, control horizon $M$, and first-move implementation. (b) Computed closed-loop DMC responses ($P=3, M=2$) for $\lambda = 0.1$ vs. $\lambda = 2.0$ in Worked Example 5. |
| `ce-mpc-06-constrained-mpc-qp.webp` | Section 6 | (a) 2-step QP cost contours $J(\Delta u(0), \Delta u(1))$ with feasible polytope and unconstrained vs. constrained vertex optimum in Worked Example 6. (b) Closed-loop receding-horizon trajectories under $|\Delta u| \le 0.40$ and $0 \le u \le 0.70$. |
