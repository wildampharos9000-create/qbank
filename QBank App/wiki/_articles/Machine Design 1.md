# Machine Design 1

Machine design is engineering's synthesis step: given a function, choose the shapes, sizes, and materials that carry the loads for the required life — without carrying the budget away. The course applies design methodology to the fundamental machine components: the design process and its standards, static and fatigue failure theories, stress concentration, and the design of shafts, keys, couplings, threaded fasteners, power screws, welded joints, and springs, closing with an introduction to reliability-based design.

The discipline codified slowly out of failure. Nineteenth-century boiler explosions and railway-axle fractures — Wöhler's systematic axle experiments in the 1860s founded fatigue theory — taught that components fail at stresses far below what static testing promised. The modern method answers with margins made explicit: a design stress set safely below the material's strength, corrected for the realities of cyclic loading, notches, and surface finish.

The board's Machine Design, Materials and Shop Practices subject (30% of the Mechanical Engineer Licensure Examination) draws its computational core from here. The style is formula application under time: shaft diameter from torque, bolt stress from load, spring deflection from geometry — with the classical code equations (Vallance, Faires, and the old PSME code values) appearing verbatim.

## Design stress, factor of safety and fatigue

> [!summary]
> A design divides material strength by a factor of safety to set the working stress; fatigue then discounts that strength for repeated loading, notches, and finish. Every machine component is judged in this vocabulary.

### Factor of safety and design stress

$$N = \frac{\text{strength}}{\text{working stress}} \qquad \sigma_d = \frac{\sigma_y}{N}\ \ (\text{ductile, static}) \quad\text{or}\quad \frac{\sigma_u}{N}\ \ (\text{brittle})$$

The factor absorbs what analysis cannot enumerate: load uncertainty, material scatter, consequence of failure. Typical assignments: 1.5-2 on yield for steady well-known loads, 3-4 on ultimate for ordinary service, 8 or more for shock. Ductile parts are judged against yield (they warn by deforming); brittle parts against ultimate (they do not warn).

### Stress analysis and failure theories

Combined loading resolves through **Mohr's circle** into principal stresses and the maximum shear:

$$\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} \qquad \tau_{max} = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}$$

The failure theories then translate a multiaxial state into one comparison with the tensile test:

- **maximum normal stress** (Rankine) — brittle materials
- **maximum shear stress** (Guest/Tresca): fail when $\tau_{max} = \dfrac{\sigma_y}{2}$ — conservative, the shaft-code basis
- **distortion energy** (von Mises): fail when $\sigma' = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2} = \sigma_y$ — the best ductile predictor

### Stress concentration

Holes, fillets, keyways, and threads raise local stress by the factor $K_t$ ($\sigma_{max} = K_t\,\sigma_{nom}$ — 3 at a small hole in a wide plate, 2-3 at sharp shoulders). Ductile static parts shrug it off by local yielding; **fatigue does not forgive it** — the fatigue factor $K_f = 1 + q(K_t - 1)$ enters through notch sensitivity $q$, and generous fillets remain the cheapest fatigue insurance ever invented.

### Fatigue and endurance

Cyclic stress kills at levels static loading survives. The S-N curve gives steel an **endurance limit** $\sigma_e' \approx 0.5\,\sigma_u$ (specimen), knocked down in service by surface, size, and load factors. A fluctuating stress splits into mean and alternating components, $\sigma_m = \dfrac{\sigma_{max} + \sigma_{min}}{2}$, $\sigma_a = \dfrac{\sigma_{max} - \sigma_{min}}{2}$, and the design line most used is **Goodman**:

$$\frac{\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u} = \frac{1}{N}$$

with Gerber's parabola as the less conservative curve and Soderberg (yield-based) as the more. Fully reversed loading ($\sigma_m = 0$) — every rotating shaft in bending — is the standard case.

## Shafts and keys

> [!summary]
> The shaft converts the power-torque-speed triangle into a diameter; the key sized to the shaft's quarter transmits the torque; both live or die by fatigue at their shoulders and keyways.

### Shaft power and torque

$$P = \frac{2\pi T N}{60} \quad\Rightarrow\quad T = \frac{60\,P}{2\pi N}$$

with $P$ in watts, $T$ in N·m, $N$ in rpm — the single most used relation in the subject.

### Shaft stress and deflection

Pure torsion of a solid round shaft:

$$\tau = \frac{16\,T}{\pi d^3} \qquad \theta = \frac{TL}{JG},\ \ J = \frac{\pi d^4}{32}$$

Combined bending and torsion — the real shaft's condition — under the maximum-shear (code) basis:

$$d^3 = \frac{16}{\pi\,\tau_d}\sqrt{(K_b M)^2 + (K_t T)^2}$$

with shock factors $K_b, K_t$ from service. Classical practice adds stiffness limits: transmission shafting held to about **1° of twist per 20 diameters** of length, and lineshaft deflection under 0.8 mm/m of span — often the governing criterion, not strength.

> [!example] Sizing a shaft from power
> A shaft transmits 30 kW at 600 rpm; the design shear stress is 40 MPa. Torque first:
> $$T = \frac{60 \times 30{,}000}{2\pi \times 600} = 477\ \text{N}\cdot \text{m}$$
> Then the diameter from pure torsion:
> $$d^3 = \frac{16\,T}{\pi\,\tau_d} = \frac{16 \times 477}{\pi \times 40 \times 10^6} = 6.08 \times 10^{-5}\ \text{m}^3 \quad\Rightarrow\quad d = 39.3\ \text{mm} \to 40\ \text{mm}$$
> Round up to the next stock size — a shaft is never rounded down.

### Keys and splines

The **square key** of width $\dfrac{d}{4}$ is the default: in shear across its section $\tau = \dfrac{2T}{d\,w\,L}$, in crushing on its half-height flank $\sigma_c = \dfrac{4T}{d\,h\,L}$ — equate each to its design stress and the required length falls out; a key of the same material as the shaft comes out near $L \approx 1.2\,d$. The family: flat keys (shallower), **Woodruff** (self-aligning half-moon), **gib-head** (extractable taper), feather keys (sliding), and **splines** — multiple integral keys — where torque must pass while the hub slides. The key is deliberately the fuse: cheaper to shear a key than twist off a shaft.

### Shafting practice

Vocabulary the exam keeps alive: **transmission (line) shafting** with its power distributed by belts along the span, **countershafts** and jackshafts, stock diameters in sixteenth-inch and millimeter steps, and the old empirical PSME code formulas for lineshaft power — recognizable by their $\dfrac{d^3 N}{k}$ shape with $k$ a service constant.

## Couplings

> [!summary]
> Couplings join shafts permanently: rigid where alignment is exact, flexible where it is honest to admit it is not.

**Rigid couplings** — sleeve (muff), split-muff, and **flange couplings** — demand near-perfect alignment. The flange coupling is the design exercise: torque passes from shaft to hub through the key, hub to hub through the **bolt circle**, and each bolt sees the shear force $F = \dfrac{2T}{D_{bc}\,n}$; bolt shear area and flange bearing are then checked like any joint. **Flexible couplings** — jaw with elastomer spider, gear, grid, chain, disc, and the **Oldham** for parallel offset, the **universal (Hooke) joint** for angular misalignment (used in pairs to cancel its speed fluctuation) — forgive the misalignment that rigid ones would convert into bearing loads and fatigue.

## Bolts, screws and power screws

> [!summary]
> The threaded fastener is a clamp: preload holds the joint, and the thread geometry decides both its strength and whether a screw can hold a load without unwinding.

### Thread forms and standards

The **ISO metric** thread is designated M10 × 1.5 (diameter × pitch); the unified inch series runs UNC/UNF. Vocabulary: major, minor, and **pitch diameters**, lead vs pitch — $\text{lead} = n \times \text{pitch}$ for $n$ starts — and the **stress area** between minor and pitch diameters that strength computations use. Power transmission uses the **square**, **Acme** (29°), and buttress forms rather than the 60° fastening profile.

### Fastener types and hardware

Bolts (nut-tightened), **cap screws** (threaded into the work), studs, set screws (hold by point pressure), machine screws, and the washer-and-locking menagerie: lock washers, castellated nuts with cotter pins, jam nuts, nylon-insert nuts, thread adhesives. Property classes mark strength on the head — metric 8.8, 10.9, 12.9, where the first number is $\sigma_u/100$ MPa and the pair multiplied gives approximate yield.

### Bolted joints and preload

Tightening stretches the bolt to a **preload** $F_i$ — the joint's real workload. A properly preloaded joint keeps members in compression, so external load mostly relieves member squeeze rather than stressing the bolt (the stiffness-ratio result), and fatigue life multiplies. Working numbers: preload commonly $0.6$-$0.9$ of proof load, and the torque-preload estimate

$$T = K\,F_i\,d, \qquad K \approx 0.2\ \text{(dry steel)}$$

— the wrench formula behind every torque chart. Bolt stress checks use the stress area: $\sigma = \dfrac{F}{A_s}$.

### Power screws and jacks

The power screw trades a long turn for a short strong lift — jacks, presses, lead screws. With mean diameter $d_m$, lead $L$, and lead angle $\lambda$ ($\tan\lambda = \dfrac{L}{\pi d_m}$), the raising and lowering torques for a square thread:

$$T_{up} = \frac{F d_m}{2}\left(\frac{L + \pi f d_m}{\pi d_m - f L}\right) \qquad
T_{down} = \frac{F d_m}{2}\left(\frac{\pi f d_m - L}{\pi d_m + f L}\right)$$

**Self-locking** — the jack holds its load unpowered — requires $f > \tan\lambda$; the price is efficiency below 50%:

$$\eta = \frac{\tan\lambda\,(1 - f\tan\lambda)}{\tan\lambda + f}\ \xrightarrow{\ \text{collar added}\ }\ \text{lower still}$$

> [!example] Will the jack hold?
> A square-thread screw, mean diameter 30 mm, lead 6 mm, friction coefficient 0.15.
> $$\tan\lambda = \frac{6}{\pi \times 30} = 0.0637 \quad (\lambda = 3.6^\circ)$$
> Since $f = 0.15 > 0.0637$, the screw is **self-locking** — the load stays put when the handle is released. Had the thread been triple-start ($L = 18$ mm, $\tan\lambda = 0.191$), it would overhaul and spin down under load.

## Springs

> [!summary]
> A spring is elasticity given a job: store energy, hold a force, absorb a shock. The helical compression spring's two working equations — stress and deflection — plus the index and the end conditions design nearly every exam spring.

### Helical spring design

For wire diameter $d$, mean coil diameter $D_m$, spring index $C = \dfrac{D_m}{d}$ (kept 6-12), active coils $n$:

$$\tau = K_w\,\frac{8 F C}{\pi d^2}, \qquad K_w = \frac{4C - 1}{4C - 4} + \frac{0.615}{C}\ \ (\text{Wahl factor})$$

$$\delta = \frac{8 F C^3 n}{G d}, \qquad k = \frac{F}{\delta} = \frac{G d}{8 C^3 n}$$

The Wahl factor pays for coil curvature and direct shear; $G \approx 80$ GPa for spring steel. Springs in **parallel add rates**; in **series add compliances** ($\frac{1}{k} = \sum \frac{1}{k_i}$). End treatment (plain, squared, ground) sets the active-coil count and the **solid height**; good practice keeps working stress at solid below the material's permissible so the spring survives being crushed flat.

### Spring types and applications

Helical **compression** (valve springs — watch surge and natural frequency), **extension** (initial tension, hook stresses govern), **torsion** (bending stress, not shear), **leaf springs** (the semi-elliptic vehicle stack — a cantilever beam in disguise, $\sigma = \dfrac{6FL}{n b t^2}$ per the classical formula), Belleville washers (high force, short travel, stackable), spiral and constant-force springs. Material staples: music wire for small sizes, oil-tempered and chrome-vanadium for duty, stainless where rust would ruin the rate.

## Further study

Books, in the order a reviewer would reach for them:

- **Faires, *Design of Machine Elements*** — the board's classical source; its notation and code values appear in exam stems verbatim.
- **Shigley (Budynas and Nisbett), *Mechanical Engineering Design*** — the modern standard for failure theories, fatigue, and joints.
- **Vallance and Doughtie, *Design of Machine Members*** — the older classic behind many recycled board items.
- **Capote and Mandawe, *Machine Design* reviewer** — solved board problems in local phrasing, keyed to Faires.

Video, for topics that resist reading:

- **The Efficient Engineer** — stress, fatigue, and bolted-joint explainers with exact-right depth.
- **Shigley-based lecture series (e.g. Dr. Amr Shaaban, NPTEL machine design)** — full worked component designs.
- **Engineering Explained / branch education** — fasteners and springs visualized at component level.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
