---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Machine Elements
topic: "Mechanisms & kinematics of machinery"
drill: melem-gears-and-gear-trains
board-subject: MD
tags:
  - machine-elements
  - reviewer
  - gears
  - gear-trains
---

# Gears and Gear Trains - Reviewer

> [!abstract] What this lesson asks for
> - State the fundamental law of gearing, conjugate action, and why the involute profile satisfies both.
> - Calculate spur gear dimensions, pitches, center distance, and backlash from module or diametral pitch.
> - Compute contact ratio and operating pressure angle after a center-distance shift.
> - Check interference and find minimum pinion teeth or maximum mating gear teeth.
> - Solve helical, bevel, and worm gear geometry, velocity ratios, efficiency, and self-locking limits.
> - Solve simple, compound, reverted, and epicyclic trains plus automotive differential speeds.

Full treatment, derivations and every worked step: [[Gears and Gear Trains]].

## 1. Terms

- **Pitch circle:** imaginary circle matching the contact surface of a rolling friction wheel without slip.
- **Pitch point ($P$):** tangency of the pitch circles where the common normal crosses the line of centers; instantaneous center of relative motion.
- **Fundamental law of gearing:** for a constant velocity ratio, the common normal at every contact point must pass through a fixed pitch point on the line of centers.
- **Conjugate action:** tooth engagement yielding a constant velocity ratio without speed fluctuation.
- **Involute profile:** curve traced by a taut string unwrapped from a base circle; its normal is tangent to the base circle, keeping a fixed line of action.
- **Pressure angle ($\phi$):** angle between the line of action and common pitch-circle tangent. Standards: $14.5^\circ$ (composite), $20^\circ$ (current), $25^\circ$ (heavy loads).
- **Module ($m$) / diametral pitch ($P_d$):** tooth size; $m=d/N$ (mm/tooth, SI) and $P_d=N/d$ (teeth/in, English).
- **Circular pitch ($p$) / base pitch ($p_b$):** arc tooth spacing on the pitch circle ($p$) vs. spacing along the line of action ($p_b$). Equal $p_b$ is the meshing condition.
- **Addendum ($a$), dedendum ($b$), clearance ($c$):** radial distance from pitch circle to tip ($a$) or root ($b$); $c=b-a$. Whole depth $=a+b$; working depth $=2a$.
- **Tooth thickness ($t$) / backlash ($B$):** pitch-circle tooth arc ($p/2$ at zero backlash) and excess space width for lubrication and thermal growth.
- **Path / arc of contact:** path $\overline{AB}=\overline{AP}+\overline{PB}$ along the line of action (approach + recess); arc $=\overline{AB}/\cos\phi$ on the pitch circle.
- **Contact ratio ($m_c$):** average tooth pairs in contact; $m_c>1$ required, $\ge1.4$ in Philippine reviewers.
- **Interference / undercutting:** tip contact below the mating base circle (non-involute flank); generating cutters remove that root material and weaken the tooth.
- **Formative teeth ($N'$):** equivalent virtual spur teeth for helical and bevel gears (Tredgold's approximation).
- **Hunting tooth:** coprime tooth counts so every tooth meets every mating tooth, equalizing wear.
- **Train value ($e$):** $\omega_{\text{out}}/\omega_{\text{in}}$ including sign. An idler keeps $|e|$ unchanged.
- **Train types:** simple (one gear/shaft), compound (two+ gears on one intermediate shaft), reverted (coaxial input/output), epicyclic/planetary (orbiting planets on an arm).
- **Differential:** bevel epicyclic train where carrier speed is the mean of both axle speeds.

| Shaft axes | Gear families |
| :---- | :---- |
| Parallel | Spur, helical, herringbone, rack, internal |
| Intersecting | Straight, spiral, Zerol bevel (miter if equal at $90^\circ$) |
| Skew | Worm, crossed helical, hypoid |

![[8.4-04-tooth-nomenclature.png|420]]
*Mating racks ($m=10$ mm, $20^\circ$ full depth) showing addendum, dedendum, clearance, circular pitch, and backlash. Norton, Ch. 9; Khurmi and Gupta, Ch. 12.*

## 2. Formulas

Subscript 1 is the pinion (smaller); 2 is the gear.

### Spur geometry and involute

$$m=\frac{d}{N},\quad P_d=\frac{N}{d},\quad p=\pi m=\frac{\pi}{P_d},\quad m=\frac{25.4}{P_d}\text{ mm}$$ $$\frac{\omega_1}{\omega_2}=\frac{n_1}{n_2}=\frac{N_2}{N_1}=\frac{r_2}{r_1}=\frac{r_{b2}}{r_{b1}}$$

- Base circle & pitch: $r_b=r\cos\phi$, $p_b=p\cos\phi=\pi m\cos\phi$.
- Involute: $r=r_b/\cos\phi$, $\operatorname{inv}\phi=\tan\phi-\phi$ (radians).
- Center distance: $C=(d_1+d_2)/2$ (external), $(d_g-d_p)/2$ (internal); $N_1+N_2=2C/m=2CP_d$.
- Diameters: $d_a=d+2a$, $d_f=d-2b$, $B\approx2\Delta C\tan\phi$.
- Full depth $20^\circ$: $a=m$, $b=1.25m$, $c=0.25m$. Composite $14.5^\circ$: $a=1/P_d$, $b=1.157/P_d$. Stub $20^\circ$: $a=0.8/P_d$, $b=1.0/P_d$.

### Contact ratio and center-distance shift

$$\overline{AB}=\sqrt{r_{a1}^2-r_{b1}^2}+\sqrt{r_{a2}^2-r_{b2}^2}-C\sin\phi,\quad m_c=\frac{\overline{AB}}{\pi m\cos\phi}$$

- Approach/recess: $\overline{AP}=\sqrt{r_{a2}^2-r_{b2}^2}-r_{b2}\tan\phi$, $\overline{PB}=\sqrt{r_{a1}^2-r_{b1}^2}-r_{b1}\tan\phi$.
- Shifted center distance $C'$: $\cos\phi'=(r_{b1}+r_{b2})/C'=C\cos\phi/C'$.

![[8.4-05-line-of-action.png|420]]
*Line of action and contact path $AB$ for an 18T/30T, $m=5$ mm pair. Norton, Ch. 9; Khurmi and Gupta, Ch. 12.*

### Interference and minimum teeth ($k=a/m$)

- No interference: $r_{a2}^2\le r_{b2}^2+C^2\sin^2\phi$.
- Rack limit: $N_{\min}=2k/\sin^2\phi$ ($18$ at $20^\circ$ full depth, $32$ at $14.5^\circ$, $14$ at $20^\circ$ stub, $12$ at $25^\circ$).
- Ratio $m_G=N_g/N_p$: $N_{p,\min}=\frac{2k}{(1+2m_G)\sin^2\phi}\left[m_G+\sqrt{m_G^2+(1+2m_G)\sin^2\phi}\right]$.
- Largest gear: $N_{g,\max}=(N_p^2\sin^2\phi-4k^2)/(4k-2N_p\sin^2\phi)$.

### Helical, bevel, and worm gears

- **Helical** ($\psi$ helix angle): $p_n=p_t\cos\psi$, $P_t=P_n\cos\psi$, $m_t=m_n/\cos\psi$, $\tan\phi_t=\tan\phi_n/\cos\psi$, $d=N/(P_n\cos\psi)$, $p_x=p_t/\tan\psi$, $m_F=F/p_x$, $N'=N/\cos^3\psi$. Crossed: $\Sigma=\psi_1+\psi_2$.

![[8.4-09-helical-geometry.png|420]]
*Transverse ($p_t$), normal ($p_n$), and axial ($p_x$) pitches, and crossed helical gears. Norton, Ch. 9; Khurmi and Gupta, Ch. 12.*

- **Bevel** ($\Sigma=\gamma+\Gamma$): $\tan\gamma=\sin\Sigma/(N_2/N_1+\cos\Sigma)$ (at $90^\circ$: $\tan\gamma=N_1/N_2$); $A_0=d/(2\sin\gamma)$, $\delta_a=\arctan(a/A_0)$, $\delta_f=\arctan(b/A_0)$, $\gamma_o=\gamma+\delta_a$, $\gamma_R=\gamma-\delta_f$, $N'=N/\cos\gamma$.

![[8.4-10-bevel-pitch-cones.png|420]]
*Pitch cones of a $90^\circ$ bevel pair ($N_p=16$, $N_g=40$, $P_d=5$). Norton, Ch. 9; Khurmi and Gupta, Ch. 12.*

- **Worm** ($N_t$ threads, $N_g$ teeth, $p_x$ axial pitch): $L=N_tp_x$, $\tan\lambda=L/(\pi d_w)$, $d_g=N_gp_x/\pi$, $C=(d_w+d_g)/2$, ratio $=N_g/N_t$. $$e=\frac{\tan\lambda(\cos\phi_n-f\tan\lambda)}{\cos\phi_n\tan\lambda+f},\quad\text{self-locking if }\tan\lambda\le\frac{f}{\cos\phi_n}$$

![[8.4-11-worm-geometry.png|420]]
*Worm axial section and lead triangle defining $\lambda$. Norton, Ch. 9; Khurmi and Gupta, Ch. 13.*

### Gear trains and differential

- Train value: $e=n_{\text{out}}/n_{\text{in}}=(-1)^k\prod N_{\text{driver}}/\prod N_{\text{driven}}$ ($k$ external meshes).
- Reverted: $m_{12}(N_1+N_2)=m_{34}(N_3+N_4)$.
- Planetary coaxial/assembly: $N_R=N_S+2N_P$; $(N_S+N_R)/k$ integer.
- Willis: $(n_L-n_a)/(n_F-n_a)=e_{\text{arm locked}}$. Ring fixed: $n_A/n_S=N_S/(N_S+N_R)$; sun fixed: $n_A/n_R=N_R/(N_S+N_R)$.
- Differential: $n_L+n_R=2n_c$; turn $n_o/n_i=(R+T/2)/(R-T/2)$.

![[8.4-15-epicyclic-train.png|420]]
*Simple epicyclic train (30T/20T/70T) with tabular solution for ring fixed. Norton, Ch. 9; Khurmi and Gupta, Ch. 13.*

## 3. Worked answers

**1. Spur geometry and contact ratio** ($m=5$ mm, $N_1=18$, $N_2=30$, $20^\circ$ full depth) $d_1=90\text{ mm}$, $d_2=150\text{ mm}$, $C=120\text{ mm}$, $p=15.708\text{ mm}$, $p_b=14.761\text{ mm}$. $r_{b1}=42.286\text{ mm}$, $r_{b2}=70.477\text{ mm}$, $r_{a1}=50\text{ mm}$, $r_{a2}=80\text{ mm}$. $\overline{AB}=\sqrt{50^2-42.286^2}+\sqrt{80^2-70.477^2}-120\sin20^\circ=23.494\text{ mm}$. $m_c=23.494/14.761=1.592$ (arc $=25.00\text{ mm}$). $\boxed{C=120\text{ mm},\ m_c=1.59}$

**2. Shifted center distance** (Francis No. 36: $d_{b1}=200$, $d_{b2}=520$ mm, $20^\circ$, $+5$ mm) $r_{b1}+r_{b2}=100+260=360\text{ mm}$; $C=360/\cos20^\circ=383.10\text{ mm}$; $C'=388.10\text{ mm}$. $\phi'=\arccos(360/388.10)=21.94^\circ$ (nearest option $21.78^\circ$; printed key $23.97^\circ$ wrong). $\boxed{\phi'=21.94^\circ}$

**3. Interference limits** ($20^\circ$ full depth, $k=1$, $\sin^220^\circ=0.116978$) Rack: $N_{\min}=2/0.116978=17.10\rightarrow18$. $m_G=3$: $N_{p,\min}=\frac{2}{7(0.116978)}[3+\sqrt{9+7(0.116978)}]=14.98\rightarrow15$. $N_p=13$: $N_{g,\max}=(169\times0.116978-4)/(4-26\times0.116978)=16.45\rightarrow16$. $\boxed{N_{\min,\text{rack}}=18,\ N_{p,\min}=15,\ N_{g,\max}=16}$

**4. Parallel helical** (Francis Nos. 38-39: 19/57T, $\psi=20^\circ$, $\phi_n=14.5^\circ$, $P_n=10$, 50 hp, 1750 rpm) $P_t=10\cos20^\circ=9.3969\text{ teeth/in}$; $d_1=2.0219\text{ in}$, $d_2=6.0658\text{ in}$, $C=4.0439\text{ in}$. $v=\pi(2.0219)(1750)/12=926.35\text{ fpm}$; $W_t=33000(50)/926.35=1781.2\text{ lb}$. $\tan\phi_t=\tan14.5^\circ/\cos20^\circ=0.27522$; $W_r=1781.2(0.27522)=490.2\text{ lb}$. $\boxed{C=4.04\text{ in},\ W_r=490.2\text{ lb}}$

**5. Bevel pitch angles** (Francis No. 44 and $60^\circ$ pair) $14/42$ at $90^\circ$: $\gamma=\arctan(14/42)=18.43^\circ$ (key $14.5^\circ$ wrong). $20/50$ at $60^\circ$: $\gamma=\arctan[\sin60^\circ/(2.5+\cos60^\circ)]=16.10^\circ$; $\Gamma=43.90^\circ$. $\boxed{90^\circ:\ 18.43^\circ;\ 60^\circ:\ 16.10^\circ,\ 43.90^\circ}$

**6. Worm drive** (Francis Nos. 40-43: $N_t=1$, $N_g=48$, $p_x=25$ mm, $\phi_n=14.5^\circ$, $d_w=100$ mm, $f=0.085$, 2.25 kW, 650 rpm) $d_g=48(25)/\pi=381.97\text{ mm}$; $C=240.99\text{ mm}$; $\lambda=\arctan(25/100\pi)=4.55^\circ$. $v_w=\pi(0.1)(650)/60=3.4034\text{ m/s}$; $W_{wt}=2250/3.4034=661.1\text{ N}$ ($\approx662\text{ N}$). $W_{gt}=661.1\frac{\cos14.5^\circ\cos4.55^\circ-0.085\sin4.55^\circ}{\cos14.5^\circ\sin4.55^\circ+0.085\cos4.55^\circ}=3922.3\text{ N}$ ($3927.6\text{ N}$ from 662). $e=0.4721$ (self-locking limit $5.02^\circ>4.55^\circ$). $\boxed{C=241\text{ mm},\ W_{gt}=3922\text{ N},\ e=47.2\%}$

**7. Compound & reverted trains** Compound (20/60, 24/72, 1200 rpm): $e=+(20\times24)/(60\times72)=1/9$; $n_{\text{out}}=133.33\text{ rpm}$. Reverted (stage 12: $m=4$, 20/60; stage 34: $m=5$, 1:3): $C=160\text{ mm}$; $N_3+N_4=64\Rightarrow N_3=16, N_4=48$. $\boxed{n_{\text{out}}=133.3\text{ rpm};\ N_3=16,\ N_4=48}$

**8. Epicyclic planetary** (sun 30T, planet 20T, ring 70T fixed, sun 1000 rpm) $n_a=1000(30/100)=300\text{ rpm}$. $n_P=300+(1000-300)(-30/20)=-750\text{ rpm}$. $\boxed{n_a=300\text{ rpm},\ n_P=-750\text{ rpm}}$

**9. Differential** (final drive $41:11$, prop 3000 rpm, $T=1.5$ m, $R=10$ m) $n_c=3000/(41/11)=804.88\text{ rpm}$; $n_o=804.88(1.075)=865.24\text{ rpm}$; $n_i=804.88(0.925)=744.51\text{ rpm}$. One wheel stopped: $n_{\text{free}}=2(804.88)=1609.76\text{ rpm}$. $\boxed{n_c=804.9,\ n_o=865.2,\ n_i=744.5,\ n_{\text{free}}=1609.8\text{ rpm}}$

## 4. Traps

1. **Module vs. $P_d$:** $m=25.4/P_d$. Bare "pitch of 3" in English units means $P_d=3$, so $p=\pi/3$ in.
2. **Base diameters to radii:** halve base diameters before summing in $\cos\phi'=(r_{b1}+r_{b2})/C'$.
3. **Equal base pitch:** mating gears must share $p_b=p\cos\phi$, not just module or circular pitch.
4. **Contact ratio denominator:** divide $\overline{AB}$ by base pitch $p_b$, never $p$. Board minimum is 1.4.
5. **Interference rounding:** round up ($17.10\rightarrow18$ at $20^\circ$, $31.9\rightarrow32$ at $14.5^\circ$). Stub teeth drop $20^\circ$ to 14.
6. **Center-distance shift:** stated $\phi$ holds only at standard $C$. Larger $C'$ raises $\phi'$ and backlash, lowers $m_c$, and leaves velocity ratio unchanged.
7. **Helical planes:** cutter data are normal ($P_n,\phi_n$); diameters use transverse ($P_t=P_n\cos\psi$). Parallel pairs use opposite hands; crossed pairs use same hand.
8. **Bevel pinion angle:** use $N_1/N_2$ at $90^\circ$; use the sine-cosine formula if $\Sigma\ne90^\circ$.
9. **Worm ratio & pitch wording:** ratio is $N_g/N_t$, never $d_g/d_w$. Distinguish axial pitch $p_x$ from lead $L=N_tp_x$.
10. **Printed Francis keys:** No. 36 ($23.97^\circ$), No. 39 ($486.66$ lb), and No. 44 ($14.5^\circ$) are wrong; recomputed values are $21.94^\circ$, $490.2$ lb, and $18.43^\circ$.
11. **Epicyclic fixed gear & planet:** zero the fixed gear's total row, not its arm-locked row; add arm speed for absolute planet speed.
12. **Internal mesh & ice trap:** internal meshes keep sign; idlers cancel in $e$. One wheel stopped gives $2n_c$ on the other.
