---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Materials Science and Engineering
topic: "Nonmetallic & engineering materials"
drill: mat-polymers-ceramics-glasses
board-subject: MD
tags:
  - materials-science-and-engineering
  - reviewer
  - polymers
  - ceramics
  - glasses
  - refractories
  - composites
  - mdsp
---
# Polymers, Ceramics, Glasses, Refractories, and Composite Materials - Reviewer

> [!abstract] What this lesson asks for
> - Contrast bonding and failure modes across metals, polymers, ceramics, glasses, and composites.
> - Compute polymer $\bar{M}_n$, $\bar{M}_w$, $\text{PDI}$, $\text{DP}$, density-based crystallinity, and Maxwell stress relaxation.
> - Classify polymers by synthesis, architecture, tacticity, thermal class, additives, and resin codes.
> - Compute ceramic flexural strength ($\sigma_{fs}$), porosity degradation, and glass thermal shock limit ($\Delta T_{\max}$).
> - Identify glass viscosity points, glass forming/strengthening, refractory slag matching, and industrial abrasives.
> - Apply composite rule of mixtures, load sharing, critical fiber length ($l_c$), and random-fiber modulus.

Full treatment, derivations, and complete worked steps: [[Polymers, Ceramics, Glasses, Refractories, and Composite Materials]].

## 1. Terms

- **Bonding vs. behavior**: Polymers have covalent backbones with weak secondary interchain bonds (low $E$, low $\rho$, thermal expansion $\sim 10\times$ metals). Ceramics and glasses have 3D ionic/covalent networks blocking slip (high $E$, brittle in tension, $5\times$ to $10\times$ stronger in compression). Composites pair stiff reinforcement with a tough matrix.
- **Polymerization**: Addition (chain-growth) opens double bonds with no byproduct (PE, PP, PVC, PS, PTFE). Condensation (step-growth) expels $\text{H}_2\text{O}$ or $\text{HCl}$ (Nylon 6,6, PET, polycarbonate, Bakelite).
- **Architecture & tacticity**: Linear chains pack tightly (HDPE, PVC, Nylon); branched chains lower density (LDPE); cross-linked chains recoil elastically (vulcanized rubber); network polymers form rigid 3D webs (epoxies, phenolics). Isotactic (same-side) and syndiotactic (alternating) chains crystallize; atactic (random) chains stay amorphous.
- **Thermal classes**: **Thermoplastics** soften reversibly on heating (secondary bonds only). **Thermosets** cure via irreversible covalent cross-links and char if overheated. **Elastomers** are lightly cross-linked amorphous polymers above $T_g$ with $>200\%$ elastic strain.
- **Names & additives**: Polyamide is Nylon; PTFE is Teflon; polychloroprene is Neoprene; rubber sap is latex; ABS blends acrylonitrile, butadiene, and styrene. **Plasticizers** lower $T_g$ and raise flexibility; **fillers** add stiffness or cut cost.
- **$T_g$, $T_m$, viscoelasticity**: $T_g$ occurs in amorphous zones (glassy to rubbery); $T_m$ occurs only in crystalline lamellae ($T_g \approx 0.5 T_m$ to $0.8 T_m$ in K). Polymers show time-dependent creep and stress relaxation.

![[pcgrc-02-polymer-architectures-tacticity.webp|420]]
*Polymer chain architectures and tacticity (isotactic, syndiotactic, atactic).*

> [!tip] Quick fact
> Resin codes: **1** PET (bottles), **2** HDPE (jugs), **3** PVC (pipes, wire insulation), **4** LDPE (bags, wraps), **5** PP (caps, battery cases), **6** PS (foam cups, rigid packaging).

- **Silicates & insulators**: Built from $\text{SiO}_4^{4-}$ tetrahedra: 3D frameworks (quartz, flint, feldspar), 2D sheets (clays, **mica**, highest dielectric strength among common solid insulators), and 1D fibers (asbestos). High-alumina ($\text{Al}_2\text{O}_3$) porcelain and steatite serve as high-voltage insulators.
- **Glasses & viscosity** ($\text{Pa}\cdot\text{s}$): Amorphous $\text{SiO}_2$ modified by soda ($\text{Na}_2\text{O}$, flux), lime ($\text{CaO}$, durability), or $\text{B}_2\text{O}_3$ (low-expansion borosilicate/Pyrex). Melting $10$; working $10^3$; softening $4 \times 10^6$; annealing $10^{12}$; strain $3 \times 10^{13}$.
- **Glass forming & safety**: Float process uses molten tin; **sagging** shapes shallow dishes over a mold. **Thermal tempering** puts the surface in residual compression (core in tension) and shatters into blunt cubes. **Laminated glass** bonds a PVB interlayer to retain shards.
- **Refractories & abrasives**: Match lining to slag: silica ($\text{SiO}_2$) is acid; magnesia ($\text{MgO}$) and dolomite are basic (BOS furnaces); fireclay ($25\%$ to $45\%$ $\text{Al}_2\text{O}_3$) is general-purpose; high-alumina, $\text{SiC}$, $\text{ZrO}_2$, and graphite are neutral/special. **Calcination** expels volatiles below fusion; **sintering** bonds compacted powders by diffusion. Abrasives are sized by **grit** (higher = finer; $10$ to $50\ \mu\text{m}$ in abrasive jet machining): $\text{Al}_2\text{O}_3$, $\text{SiC}$, $\text{cBN}$, diamond ($1\text{ carat} = 200\text{ mg}$), emery (corundum + magnetite), and novaculite (silica oilstone).
- **Composites**: Particle-reinforced (concrete; **cermets** like $\text{WC}$-Co cemented carbide to $1000^\circ\text{C}$; dispersion-strengthened), fiber-reinforced (E-glass, carbon/graphite, Kevlar, single-crystal **whiskers**), and structural (multi-angle **laminates**, **clad metals**, **sandwich panels**).

![[pcgrc-05-glass-viscosity-tempering.webp|420]]
*Glass viscosity-temperature reference points (left) and tempered residual stress profile (right).*

## 2. Formulas

**Polymers** ($M_i$ in $\text{g/mol}$, $x_i$ mole fraction, $w_i$ weight fraction, $m$ repeat-unit molar mass):
$$\bar{M}_n = \sum_i x_i M_i, \quad \bar{M}_w = \sum_i w_i M_i, \quad w_i = \frac{x_i M_i}{\bar{M}_n}, \quad \text{PDI} = \frac{\bar{M}_w}{\bar{M}_n} \ge 1, \quad \text{DP}_n = \frac{\bar{M}_n}{m}$$
Given $w_i$ directly, $\bar{M}_n = 1 / \sum (w_i / M_i)$.
$$\%\text{cryst}_{\text{wt}} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)} \times 100\%, \quad \%\text{cryst}_{\text{vol}} = \frac{\rho_s - \rho_a}{\rho_c - \rho_a} \times 100\%, \quad \frac{1}{\rho_s} = \frac{W_c}{\rho_c} + \frac{1 - W_c}{\rho_a}$$
$$E_r(t) = \frac{\sigma(t)}{\varepsilon_0}, \qquad \sigma(t) = \sigma_0 e^{-t/\tau_r}, \qquad \tau_r = \frac{\eta}{E}$$

![[pcgrc-03-polymer-modulus-stress-strain.webp|420]]
*Relaxation modulus vs. temperature showing $T_g$ and $T_m$ (left) and polymer stress-strain regimes (right).*

**Ceramics and glasses** ($F_f$ in $\text{N}$, $L, b, d, R$ in $\text{mm}$ $\to$ $\sigma_{fs}$ in $\text{MPa}$; $P$ decimal pore fraction; $n \approx 4$ to $7$):
$$\sigma_{fs} = \frac{3 F_f L}{2 b d^2} \ (\text{rect.}), \quad \sigma_{fs} = \frac{F_f L}{\pi R^3} \ (\text{circ.}), \quad E = E_0(1 - 1.9P + 0.9P^2), \quad \sigma_{fs} = \sigma_0 e^{-nP}$$
$$\Delta T_{\max} = \frac{\sigma_f(1 - \nu)}{E \alpha} \ (\text{biaxial}), \qquad \Delta T_{\max} = \frac{\sigma_f}{E \alpha} \ (\text{uniaxial}), \qquad \text{TSR} = \frac{\sigma_f k}{E \alpha}$$

![[pcgrc-04-ceramic-flexural-porosity.webp|420]]
*Three-point bending geometry (left) and modulus/strength drop with porosity $P$ (right).*

**Composites** ($V_f + V_m = 1$, $\sigma_m' = E_m \sigma_f^* / E_f$, $K = 1$ aligned, $0.375$ 2D random, $0.20$ 3D random):
$$E_{cl} = E_f V_f + E_m V_m, \qquad E_{ct} = \frac{E_f E_m}{V_f E_m + V_m E_f}, \qquad \rho_c = \rho_f V_f + \rho_m V_m$$
$$\frac{F_f}{F_m} = \frac{E_f V_f}{E_m V_m}, \qquad \frac{F_f}{F_c} = \frac{E_f V_f}{E_{cl}}, \qquad \sigma_{cl}^* = \sigma_f^* V_f + \sigma_m'(1 - V_f), \qquad l_c = \frac{\sigma_f^* d}{2\tau_c}$$
Short fibers: $\sigma_{cd}^* = \sigma_f^* V_f(1 - \frac{l_c}{2l}) + \sigma_m'(1 - V_f)$ ($l > l_c$); $\sigma_{cd}' = \frac{l\tau_c}{d}V_f + \sigma_m'(1 - V_f)$ ($l < l_c$); $E_c = K E_f V_f + E_m V_m$.

![[pcgrc-06-composite-rom-fiber-length.webp|420]]
*Longitudinal vs. transverse rule-of-mixtures bounds (left) and axial fiber stress vs. critical length $l_c$ (right).*

## 3. Worked answers

**1. Polymer MW, PDI, and DP.**
Given: PP ($\text{C}_3\text{H}_6$, $m = 42.081\text{ g/mol}$) with $(M_i, x_i)$: $(15{,}000, 0.06)$, $(30{,}000, 0.16)$, $(45{,}000, 0.28)$, $(60{,}000, 0.24)$, $(75{,}000, 0.18)$, $(90{,}000, 0.08)$.
$\bar{M}_n = \sum x_i M_i = \boxed{53{,}400\text{ g/mol}}$
$w_i = x_i M_i / \bar{M}_n \implies \bar{M}_w = \sum w_i M_i = \boxed{60{,}842.7\text{ g/mol}}$
$\text{PDI} = 60{,}842.7 / 53{,}400 = \boxed{1.1394}, \quad \text{DP}_n = 53{,}400 / 42.081 = \boxed{1{,}269}$

**2. PTFE crystallinity from density.**
Given: $\rho_c = 2.301$, $\rho_a = 2.000$, $\rho_s = 2.185\text{ g/cm}^3$; target $W_c = 0.800$.
$\%\text{cryst}_{\text{wt}} = \frac{2.301(2.185 - 2.000)}{2.185(2.301 - 2.000)} \times 100\% = \boxed{64.72\%}$
$\%\text{cryst}_{\text{vol}} = \frac{2.185 - 2.000}{2.301 - 2.000} \times 100\% = \boxed{61.46\%}$
$\frac{1}{\rho_s} = \frac{0.800}{2.301} + \frac{0.200}{2.000} = 0.447675\text{ cm}^3/\text{g} \implies \rho_s = \boxed{2.2338\text{ g/cm}^3}$

**3. Maxwell stress relaxation.**
Given: $\varepsilon_0 = 0.05$, $\sigma_0 = 6.0\text{ MPa}$, $\sigma(30\text{ d}) = 3.8\text{ MPa}$, $\sigma_{\min} = 2.0\text{ MPa}$.
$\tau_r = -\frac{30\text{ d}}{\ln(3.8 / 6.0)} = \boxed{65.68\text{ days}}$
$\sigma(90\text{ d}) = 6.0\,e^{-90/65.68} = \boxed{1.524\text{ MPa}}, \quad E_r(90\text{ d}) = \frac{1.524\text{ MPa}}{0.05} = \boxed{30.48\text{ MPa}}$
$t_{\min} = -65.68\text{ d} \cdot \ln(2.0 / 6.0) = \boxed{72.16\text{ days}}$

**4. Ceramic bending and porosity ($\text{Al}_2\text{O}_3$).**
Given: $b = 12\text{ mm}$, $d = 8\text{ mm}$, $L = 60\text{ mm}$, $F_f = 2{,}450\text{ N}$; $E_0 = 393\text{ GPa}$, $\sigma_0 = 400\text{ MPa}$, $n = 4.0$, $P = 0.08$.
$\sigma_{fs} = \frac{3(2{,}450\text{ N})(60\text{ mm})}{2(12\text{ mm})(8\text{ mm})^2} = \boxed{287.11\text{ MPa}}$
$E(0.08) = 393[1 - 1.9(0.08) + 0.9(0.08)^2] = \boxed{335.53\text{ GPa}}$
$\sigma_{fs}(0.08) = 400\,e^{-4.0(0.08)} = \boxed{290.46\text{ MPa}}$
For $\sigma_{fs} \ge 320\text{ MPa}$: $P_{\max} = -\frac{\ln(320/400)}{4.0} = \boxed{5.58\%}$

**5. Glass thermal shock ($\Delta T_{\max}$).**
Given: Soda-lime ($E = 69\text{ GPa}$, $\alpha = 9.0 \times 10^{-6}/^\circ\text{C}$, $\nu = 0.23$, $\sigma_f = 69\text{ MPa}$); Borosilicate ($64\text{ GPa}$, $3.3 \times 10^{-6}/^\circ\text{C}$, $0.20$, $69\text{ MPa}$).
Soda-lime: $\Delta T_{\max,\text{biax}} = \frac{69(1 - 0.23)}{(69 \times 10^3)(9.0 \times 10^{-6})} = \boxed{85.6^\circ\text{C}}, \quad \Delta T_{\max,\text{uni}} = \boxed{111.1^\circ\text{C}}$
Borosilicate: $\Delta T_{\max,\text{biax}} = \frac{69(1 - 0.20)}{(64 \times 10^3)(3.3 \times 10^{-6})} = \boxed{261.4^\circ\text{C}}, \quad \Delta T_{\max,\text{uni}} = \boxed{326.7^\circ\text{C}}$

**6. Carbon-epoxy ROM and short-fiber E-glass/Nylon 6,6.**
Given (C-Ep): $V_f = 0.60$, $E_f = 230\text{ GPa}$, $E_m = 3.5\text{ GPa}$, $\sigma_f^* = 3{,}500\text{ MPa}$, $\rho_f = 1.78$, $\rho_m = 1.20\text{ g/cm}^3$.
$E_{cl} = 230(0.60) + 3.5(0.40) = \boxed{139.40\text{ GPa}}, \quad E_{ct} = \frac{230(3.5)}{0.60(3.5) + 0.40(230)} = \boxed{8.55\text{ GPa}}$
$\rho_c = 1.78(0.60) + 1.20(0.40) = \boxed{1.548\text{ g/cm}^3}, \quad \frac{F_f}{F_c} = \frac{138.0}{139.40} = \boxed{99.00\%}$
$\sigma_m' = 3{,}500\left(\frac{3{,}500}{230{,}000}\right) = 53.26\text{ MPa} \implies \sigma_{cl}^* = 3{,}500(0.60) + 53.26(0.40) = \boxed{2{,}121.3\text{ MPa}}$
Given (E-glass/Nylon): $V_f = 0.35$, $E_f = 72.5\text{ GPa}$, $E_m = 2.8\text{ GPa}$, $\sigma_f^* = 3{,}400\text{ MPa}$, $\sigma_m' = 45\text{ MPa}$, $d = 0.012\text{ mm}$, $\tau_c = 25\text{ MPa}$.
$l_c = \frac{3{,}400(0.012)}{2(25)} = \boxed{0.816\text{ mm}}$
$l = 4.0\text{ mm} > l_c$: $\sigma_{cd}^* = 3{,}400(0.35)(1 - \frac{0.816}{8.0}) + 45(0.65) = \boxed{1{,}097.9\text{ MPa}}$
$l = 0.50\text{ mm} < l_c$: $\sigma_{cd}' = \frac{0.50(25)}{0.012}(0.35) + 45(0.65) = \boxed{393.8\text{ MPa}}$
$E_{2\text{D}} = 0.375(72.5)(0.35) + 2.8(0.65) = \boxed{11.34\text{ GPa}}, \quad E_{3\text{D}} = 0.20(72.5)(0.35) + 2.8(0.65) = \boxed{6.90\text{ GPa}}$

## 4. Traps

- **Swapping $\bar{M}_n$ and $\bar{M}_w$**: $\bar{M}_w \ge \bar{M}_n$ always ($\text{PDI} \ge 1$). Subtract expelled $\text{H}_2\text{O}$ when finding $m$ for condensation polymers.
- **Polyester class**: PET (bottles) is thermoplastic; unsaturated polyester resin (fiberglass) is thermosetting.
- **Viscoelasticity vs. elastoplasticity**: Plastics, rubber, and hot glass are viscoelastic; room-temperature metals are elastoplastic.
- **Weight vs. volume crystallinity**: Weight crystallinity carries $\rho_c / \rho_s$ and always exceeds volume crystallinity.
- **No $T_m$ in amorphous polymers**: Atactic PS and PMMA show only $T_g$, no $T_m$.
- **Rigidity vs. plasticizers**: Crystallinity raises modulus and density; plasticizers lower $T_g$ and raise flexibility.
- **Plastic thermal expansion**: Roughly $10\times$ metals with low thermal conductivity, causing clearance loss and machining melt.
- **Three-point bending geometry**: $d$ is height parallel to load; use radius $R = D/2$ in $\pi R^3$ ($D$ causes an $8\times$ error).
- **Thermal shock units & state**: Put $E$ and $\sigma_f$ in $\text{MPa}$, keep $10^{-6}$ on $\alpha$, and include $(1 - \nu)$ only for biaxial quenches.
- **Calcination vs. sintering**: Calcination drives off volatiles below fusion; sintering bonds powders by solid-state diffusion.
- **Tempered vs. laminated glass**: Tempering uses surface compression (breaks into blunt cubes); lamination uses a PVB interlayer to hold shards.
- **Air-entraining concrete**: Improves workability and freeze-thaw durability, but **decreases** compressive strength.
- **Composite $\sigma_m'$ and volume fractions**: Use matrix stress at fiber fracture $\sigma_m' = E_m \varepsilon_f^*$ (not $\sigma_m^*$), and use volume fractions $V_f, V_m$ (never weight fractions).
