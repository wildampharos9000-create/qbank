---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Pressure vessels & thick cylinders"
drill: md2-pressure-vessels
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - pressure-vessels
---

# Pressure Vessels - Reviewer

> [!abstract] What this lesson asks for
> - Classify thin vs. thick shells and open-end vs. closed-end vessels.
> - Size thin cylinders and spheres with joint efficiency, ASME Section VIII rules, and boiler minimum thickness.
> - Compute elastic diameter, length, and volume changes of thin pressurized shells.
> - Compute Lamé stress distributions and thick-wall thicknesses (Lamé, Tresca, von Mises, Birnie, Clavarino, Barlow).
> - Compute shrink-fit contact pressure and superposed hoop stresses in compound cylinders.
> - Size flat, unstayed, dished, and hemispherical heads, plus pipes and flanged joints.

Full derivations and all worked examples: [[Pressure Vessels]].

## 1. Terms

- **Pressure vessel**: A cylinder or tank storing pressurized fluid; high safety factors apply because rupture is explosive.
- **Thin vs. thick shell**: Thin shells ($t < d/10$, $p < \sigma_t/6$) have uniform hoop stress and negligible radial stress. Thick shells ($t > d/10$) have hoop stress peaking at the bore and significant radial compression.
- **Open-end vs. closed-end**: Open-end cylinders (hydraulic rams) transfer axial thrust through a piston, leaving hoop stress only. Closed-end vessels (boilers, receivers) have fixed heads that add longitudinal stress.
- **Hoop stress ($\sigma_{t1}$)**: Circumferential tension on a longitudinal section; equals twice longitudinal stress and governs thin cylinder walls.
- **Longitudinal stress ($\sigma_{t2}$)**: Axial tension on a transverse section of a closed-end cylinder.
- **Joint efficiency ($\eta_l, \eta_c$)**: Ratio of seam strength to solid-plate strength; $\eta_l$ governs hoop stress and $\eta_c$ governs axial stress.
- **Compound cylinder**: Concentric thick tubes shrunk together so the bore starts in hoop compression, raising pressure capacity.
- **Cylinder heads**: Flat plates work in bending and are thick; dished and hemispherical heads work in membrane tension and are thinner.
- **Pipe joints**: Socket/union (small low-pressure), nipple (reduces bore), lead-caulked spigot-and-socket (underground CI mains), expansion bends (thermal growth), flanged (medium/high pressure).

![[15.1-00-vessel-classification.webp|420]]
*Pressure vessel classes by $t/d$ ratio and end construction. Khurmi Ch. 7, pp. 224-225.*

> [!tip] Quick fact Cast-iron pipes are capped near $0.7\text{ MPa}$ due to water hammer; oil lines above $4\text{ MPa}$ and $440^\circ\text{C}$ use chrome-molybdenum steel.

## 2. Formulas

Units: $p,\sigma,\tau,E$ in $\text{MPa}$ ($\text{N/mm}^2$), lengths in $\text{mm}$ (or $\text{psi}$, $\text{in.}$).

### Thin cylinders and spheres

$$\sigma_{t1} = \frac{pd}{2t\eta_l}, \qquad \sigma_{t2} = \frac{pd}{4t\eta_c}, \qquad \sigma_{t,\text{sphere}} = \frac{pd}{4t\eta}$$

![[15.1-02-hoop-stress.webp|420]]
*Hoop stress equilibrium on a diametral plane: $pdl = 2tl\sigma_{t1}$. Khurmi Ch. 7, p. 226.*

- **ASME Section VIII, Div. 1** (when named): $t_{\text{cyl}} = \dfrac{pr_i}{SE - 0.6p} + C$, $t_{\text{sphere}} = \dfrac{pr_i}{2SE - 0.2p} + C$.
- **Boiler rules (Khurmi/Llovido)**: $\text{F.S.} \ge 5$; min steel $\sigma_u$: $385/665/308\text{ MPa}$ (tension/comp./shear). Min plate $t$: $6, 7.5, 9, 12\text{ mm}$ for $d \le 0.9, 1.35, 1.8, >1.8\text{ m}$. Default $\sigma_t$: $0.8\sigma_y$ (ductile), $0.125\sigma_u$ (brittle).
- **Thin-cylinder deformation** (closed ends, Poisson's ratio $\mu$): $$\delta d = \frac{pd^2}{2tE}\left(1 - \frac{\mu}{2}\right), \qquad \delta l = \frac{pdl}{2tE}\left(\frac{1}{2} - \mu\right), \qquad \frac{\delta V}{V} = \frac{pd}{4tE}(5 - 4\mu)$$
- **Thin sphere** ($d = (6V/\pi)^{1/3}$): $\delta d = \dfrac{pd^2}{4tE}(1 - \mu)$, $\delta V = \dfrac{\pi pd^4}{8tE}(1 - \mu)$.

### Thick cylindrical shells

- **General Lamé stresses at radius $x$** ($p_i$ at $r_i$, $p_o$ at $r_o$): $$\sigma_{t,r} = \frac{p_i r_i^2 - p_o r_o^2}{r_o^2 - r_i^2} \pm \frac{r_i^2 r_o^2(p_i - p_o)}{(r_o^2 - r_i^2)x^2}, \qquad \sigma_l = \frac{p_i r_i^2 - p_o r_o^2}{r_o^2 - r_i^2}\ \text{(closed)}$$
- **Internal pressure only ($p_o = 0$, $p = p_i$)**: $$\sigma_{t,r} = \frac{pr_i^2}{r_o^2 - r_i^2}\left(1 \pm \frac{r_o^2}{x^2}\right), \qquad \sigma_{t(\max)} = p\frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}\ \text{at } r_i, \qquad \sigma_{r(\max)} = -p$$

![[15.1-05-thick-cylinder-stresses.webp|420]]
*Thick-cylinder stresses: hoop tension peaks at $r_i$; radial stress runs from $-p$ at $r_i$ to $0$ at $r_o$. Khurmi Ch. 7, p. 234.*

| Equation | Application | Wall thickness $t = r_o - r_i$ |
| :---- | :---- | :---- |
| **Lamé (normal)** | Brittle (CI), Rankine | $t = r_i\left[\sqrt{\dfrac{\sigma_t + p}{\sigma_t - p}} - 1\right]$ |
| **Lamé (max shear)** | Ductile, Tresca ($\tau = \sigma_t/2$) | $t = r_i\left[\sqrt{\dfrac{\tau}{\tau - p}} - 1\right]$ |
| **Distortion energy** | Ductile closed-end, von Mises | $t = r_i\left[\sqrt{\dfrac{\sigma_t}{\sigma_t - \sqrt{3},p}} - 1\right]$ |
| **Birnie** | Ductile open-end (rams) | $t = r_i\left[\sqrt{\dfrac{\sigma_t + (1 - \mu)p}{\sigma_t - (1 + \mu)p}} - 1\right]$ |
| **Clavarino** | Ductile closed-end | $t = r_i\left[\sqrt{\dfrac{\sigma_t + (1 - 2\mu)p}{\sigma_t - (1 + \mu)p}} - 1\right]$ |
| **Barlow** | High-pressure oil/gas pipes | $t = \dfrac{pr_o}{\sigma_t}$ |

### Compound cylinders

Same material, radii $r_1, r_2, r_3$, **radial** interference $\delta_r = \delta_d/2$:

$$p = \frac{E\delta_r}{r_2}\left[\frac{(r_3^2 - r_2^2)(r_2^2 - r_1^2)}{2r_2^2(r_3^2 - r_1^2)}\right]$$

Shrink stresses: bore $-2pr_2^2/(r_2^2-r_1^2)$; inner $r_2$ $-p(r_2^2+r_1^2)/(r_2^2-r_1^2)$; outer $r_2$ $+p(r_3^2+r_2^2)/(r_3^2-r_2^2)$; outside $+2pr_2^2/(r_3^2-r_2^2)$. Superpose with fluid Lamé stresses.

![[15.1-07-compound-stress-distribution.webp|420]]
*Superposed shrink and fluid hoop stresses flatten peak bore tension. Khurmi Ch. 7, p. 242.*

### Heads, cover plates, and pipes

- **Flat plates**: Circular $t_1 = k_1 d\sqrt{p/\sigma_t}$ ($k_1$: CI $0.54$/$0.44$; MS $0.42$/$0.35$, free/fixed). Rectangular $t_1 = abk_2\sqrt{p/[\sigma_t(a^2 + b^2)]}$ ($k_2$: CI $0.75$/$0.62$; MS $0.60$/$0.49$).
- **Dished head** ($R \le d$, uses $\sigma_u$): $t_1 = 4.16pR/\sigma_u$ (solid) or $4.8pR/\sigma_u$ (manhole). **Hemispherical**: $t_1 = pd/(4\sigma_t)$.
- **Unstayed flat cover**: $t_1 = d\sqrt{kp/\sigma_t}$ ($k = 0.162$ bolted/integral; $0.25$ butt-welded; $0.30$ flanged lap; $0.50$ fillet-welded).

![[15.1-08-flat-and-dished-heads.webp|420]]
*Unstayed flat cover attachment geometries for factor $k$. Khurmi Ch. 7, p. 255.*

- **Pipes**: $D = 1.13\sqrt{Q/v}$; thin-pipe $t = pD/(2\sigma_t) + C$ ($C$: CI $9$, MS $3$, Zn/Pb $4$, Cu $5\text{ mm}$). Use Lamé if $D/t < 20$ or $\sigma_t/p < 6$.
- **Flanges**: Circular $F = \frac{\pi}{4}(D_p - d_1)^2 p = n\frac{\pi}{4}d_c^2\sigma_t$; $d = 0.75t + 10\text{ mm}$ ($\ge 16\text{ mm}$); $n = 0.0275D + 1.6$ (even); $t_f = 1.5t + 3\text{ mm}$; pitch $20\sqrt{d_1} \le \pi D_p/n \le 30\sqrt{d_1}\text{ mm}$. Hydraulic $F = \frac{\pi}{4}D_1^2 p$; $F_b = F/2$ (oval) or $F/4$ (square).

## 3. Worked answers

**1. Thin cylinder thickness (Khurmi Ex. 7.1)** Given: $d = 1200\text{ mm}$, $p = 1.75\text{ MPa}$, $\sigma_{t2} = 28\text{ MPa}$, $\sigma_{t1} = 42\text{ MPa}$. $$t_{\text{long}} = \frac{(1.75\text{ MPa})(1200\text{ mm})}{4(28\text{ MPa})} = 18.75\text{ mm}$$ $$t_{\text{hoop}} = \frac{(1.75\text{ MPa})(1200\text{ mm})}{2(42\text{ MPa})} = \boxed{25.0\text{ mm}}$$

**2. Thin sphere thickness (Khurmi Ex. 7.5)** Given: $d = 3000\text{ mm}$, $p = 1.5\text{ MPa}$, $\sigma_t = 90\text{ MPa}$, $\eta = 0.75$. $$t = \frac{(1.5\text{ MPa})(3000\text{ mm})}{4(90\text{ MPa})(0.75)} = \boxed{16.67\text{ mm}} \quad (\text{adopt } 18\text{ mm})$$

**3. Lamé stresses across a thick wall (Khurmi Ex. 7.7)** Given: $r_i = 100\text{ mm}$, $r_o = 150\text{ mm}$, $p = 5\text{ MPa}$, $p_o = 0$. $$A = \frac{(5\text{ MPa})(100\text{ mm})^2}{(150\text{ mm})^2 - (100\text{ mm})^2} = 4.00\text{ MPa}$$ $x = 100\text{ mm}$: $\sigma_t = 4.00(1 + 2.25) = \boxed{13.00\text{ MPa}}$, $\sigma_r = 4.00(1 - 2.25) = \boxed{-5.00\text{ MPa}}$ $x = 125\text{ mm}$: $\sigma_t = 4.00(1 + 1.44) = \boxed{9.76\text{ MPa}}$, $\sigma_r = 4.00(1 - 1.44) = \boxed{-1.76\text{ MPa}}$ $x = 150\text{ mm}$: $\sigma_t = 4.00(2) = \boxed{8.00\text{ MPa}}$, $\sigma_r = \boxed{0\text{ MPa}}$

**4. Ductile thick-cylinder theories (board-style)** Given: Closed steel, $r_i = 100\text{ mm}$, $p = 25\text{ MPa}$, $\sigma_t = 100\text{ MPa}$, $\mu = 0.3$. Clavarino: $t = 100\left[\sqrt{\dfrac{100 + 0.4(25)}{100 - 1.3(25)}} - 1\right] = \boxed{27.7\text{ mm}}$ von Mises: $t = 100\left[\sqrt{\dfrac{100}{100 - \sqrt{3}(25)}} - 1\right] = \boxed{32.8\text{ mm}}$ Tresca ($\tau = 50\text{ MPa}$): $t = 100\left[\sqrt{\dfrac{50}{50 - 25}} - 1\right] = \boxed{41.4\text{ mm}}$

**5. Compound shrink-fit cylinder (Khurmi Ex. 7.13)** Given: $r_1 = 40\text{ mm}$, $r_2 = 80\text{ mm}$, $r_3 = 120\text{ mm}$, $\delta_d = 0.08\text{ mm}$ ($\delta_r = 0.04\text{ mm}$), $E = 200,000\text{ MPa}$. $$p = \frac{(200,000\text{ MPa})(0.04\text{ mm})}{80\text{ mm}}\left[\frac{(120^2 - 80^2)(80^2 - 40^2)}{2(80^2)(120^2 - 40^2)}\right] = \boxed{23.44\text{ MPa}}$$ $$\sigma_{t(\text{in},r_2)} = -23.44\left(\frac{80^2 + 40^2}{80^2 - 40^2}\right) = \boxed{-39.1\text{ MPa}}, \quad \sigma_{t(\text{out},r_2)} = +23.44\left(\frac{120^2 + 80^2}{120^2 - 80^2}\right) = \boxed{+60.9\text{ MPa}}$$

**6. Steam pipe sizing (Khurmi Ex. 8.2)** Given: $Q = 2400\text{ m}^3/\text{h}$, $v = 30\text{ m/s}$, $p = 1.4\text{ MPa}$, $\sigma_t = 40\text{ MPa}$, steel ($C = 3\text{ mm}$). $$Q = \frac{2400\text{ m}^3/\text{h}}{3600\text{ s/h}} = 0.6667\text{ m}^3/\text{s}$$ $$D = 1.13\sqrt{\frac{0.6667\text{ m}^3/\text{s}}{30\text{ m/s}}} = 0.1685\text{ m} \implies \boxed{D = 170\text{ mm}}$$ $$t = \frac{(1.4\text{ MPa})(170\text{ mm})}{2(40\text{ MPa})} + 3\text{ mm} = 2.975 + 3 = \boxed{5.98\text{ mm}} \quad (\text{adopt } 6\text{ mm})$$

## 4. Traps

- **Seam efficiency pairing**: Efficiency goes in the denominator; $\eta_l$ pairs with hoop stress, $\eta_c$ with longitudinal stress.
- **Cylinder formula on a sphere**: Spheres use $pd/(4t\eta)$. Khurmi Ex. 7.3 prints $24\text{ mm}$ using the cylinder formula instead of $12\text{ mm}$.[^1]
- **In-plane vs. absolute shear**: Khurmi uses $(\sigma_{t1} - \sigma_{t2})/2 = pd/(8t)$; 3D Mohr's circle gives $\sigma_{t1}/2 = pd/(4t)$.
- **Radius vs. diameter in thick walls**: Thick-wall formulas take inner radius $r_i$ outside the bracket; plugging $d$ doubles $t$.
- **Pressure ceiling**: No real single-wall $t$ exists once $p \ge \sigma_t$ (Lamé), $p \ge \tau$ (Tresca), or $p \ge \sigma_t/\sqrt{3}$ (von Mises).
- **Ductile theory order**: Closed ends rank Tresca (thickest) > von Mises > Clavarino (thinnest); Birnie is open-end only.
- **Radial vs. diametral interference**: Contact pressure takes $\delta_r = \delta_d/2$; plugging $\delta_d$ doubles $p$ and all shrink stresses.
- **Summing mating stresses**: Inner-tube and outer-tube stresses at $r_2$ act in separate walls; never add them.[^2]
- **Dished head stress basis**: Empirical dished-head formulas ($4.16pR/\sigma_u$, $4.8pR/\sigma_u$) use ultimate strength $\sigma_u$, not $\sigma_t$.
- **Pipe units and $C$**: Match time units of $Q$ and $v$ before finding $D$; add Weisbach's $C$ after $pD/(2\sigma_t)$.
- **Cutoffs and codes**: Thin-wall limits vary ($t/d \le 0.10$ Khurmi/Llovido, $0.07$ Vallance, $0.05$ mechanics). Check boiler min $t$; use ASME VIII only when named.[^3]

[^1]: Khurmi Ch. 7, Example 7.3 (pp. 229-231) evaluates $t = pd/(2\sigma_t\eta) = 24\text{ mm}$ on a spherical tank; the sphere equation gives $12\text{ mm}$.

[^2]: Khurmi Ch. 7, Example 7.14 (pp. 251-252) sums the mating-surface stresses ($57.9 + 122.9 = 180.8\text{ MPa}$); keep inner and outer tube values separate.

[^3]: Llovido Sec. A, p. 3 prints $\sigma_{t(\max)} = p_i(r_o^2 - r_i^2)/(r_o^2 - r_i^2)$ for $p_o = 0$; the correct numerator is $r_o^2 + r_i^2$.
