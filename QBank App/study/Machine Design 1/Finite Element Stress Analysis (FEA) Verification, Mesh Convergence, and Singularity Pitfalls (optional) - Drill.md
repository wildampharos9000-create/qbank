---
type: drill-set
generated: drill_to_md
drill: md1-fea-verification
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 1
semester: 4th Year - 1st Semester
topic: "Machine Design 1"
companion: "[[Finite Element Stress Analysis (FEA) Verification, Mesh Convergence, and Singularity Pitfalls (optional)]]"
tags:
  - drill
---
# Finite Element Stress Analysis (FEA) Verification, Mesh Convergence, and Singularity Pitfalls (optional) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Finite Element Stress Analysis (FEA) Verification, Mesh Convergence, and Singularity Pitfalls (optional)]].

## Formulas from memory

> [!question]- fea-f1. Write the convergence ratio $R$ and the observed order of accuracy $p$ for a three-mesh convergence study with constant refinement ratio $r = h_2/h_1 = h_3/h_2$.
> $$R = \frac{\phi_1 - \phi_2}{\phi_2 - \phi_3}, \qquad p = \frac{\ln|\varepsilon_{32}/\varepsilon_{21}|}{\ln r}$$
> where $0 < R < 1$ indicates monotonic convergence and $R > 1$ indicates divergence.

> [!question]- fea-f2. Write the Richardson extrapolation formula $\phi_{\text{ext}}^{21}$ and the fine-mesh Grid Convergence Index $\text{GCI}_{\text{fine}}^{21}$.
> $$\phi_{\text{ext}}^{21} = \frac{r_{21}^p \phi_1 - \phi_2}{r_{21}^p - 1}, \qquad \text{GCI}_{\text{fine}}^{21} = \frac{F_s \, e_a^{21}}{r_{21}^p - 1} \times 100\%$$
> where $e_a^{21} = |\phi_1 - \phi_2|/|\phi_1|$ and $F_s = 1.25$ for three or more meshes ($F_s = 3.0$ for two meshes).

> [!question]- fea-f3. Write the artificial transverse stress $\sigma_y = \sigma_z$ developed at the center of a fully clamped flat face under axial stress $\sigma_x$ when Poisson contraction is blocked ($\varepsilon_y = \varepsilon_z = 0$).
> $$\sigma_y = \sigma_z = \frac{\nu}{1 - \nu}\sigma_x$$

> [!question]- fea-f4. Write the ASME VIII-2 Stress Classification Line (SCL) integrals for membrane stress $\sigma_m$, inside-surface bending stress $\sigma_{b,\text{in}}$, and nonlinear peak stress $F_{\text{in}}$ across wall thickness $t$.
> $$\sigma_m = \frac{1}{t}\int_0^t \sigma(x)\,dx, \qquad \sigma_{b,\text{in}} = \frac{6}{t^2}\int_0^t \sigma(x)\left(\frac{t}{2} - x\right)dx$$
> $$F_{\text{in}} = \sigma(0) - (\sigma_m + \sigma_{b,\text{in}})$$


## Problems with fresh numbers

### fea-p1

Before meshing a stepped steel shaft ($d = 36\text{ mm}$), an engineer runs a pre-FEA hand check at a shoulder fillet ($K_t = 1.90$, $K_{ts} = 1.25$) carrying bending moment $M = 350\text{ N}\cdot\text{m}$ and torque $T = 850\text{ N}\cdot\text{m}$.

> [!question]- Part 1. Find the nominal von Mises stress away from the fillet (MPa).
> **Hint**
>
> Compute $\sigma_{b,\text{nom}} = 32M/(\pi d^3)$ and $\tau_{t,\text{nom}} = 16T/(\pi d^3)$, then combine via $\sqrt{\sigma^2 + 3\tau^2}$.
>
> **Work**
>
> $\sigma_{b,\text{nom}} = 76.41\text{ MPa}$, $\tau_{t,\text{nom}} = 92.79\text{ MPa}$, so $\sigma'_{\text{nom}} = 177.95\text{ MPa}$.

> [!question]- Part 2. Find the expected linear-elastic FEA peak von Mises stress at the fillet root (MPa).
> **Hint**
>
> Scale $\sigma_{b,\text{nom}}$ by $K_t$ and $\tau_{t,\text{nom}}$ by $K_{ts}$, then combine.
>
> **Work**
>
> $\sigma_{\max} = 145.18\text{ MPa}$, $\tau_{\max} = 115.98\text{ MPa}$, so $\sigma'_{\text{local}} = 247.86\text{ MPa}$.

### fea-p2

A 3-mesh convergence study with constant refinement ratio $r = 1.5$ reports peak fillet stresses $\phi_3 = 170.0\text{ MPa}$ (coarse), $\phi_2 = 196.0\text{ MPa}$ (medium), and $\phi_1 = 207.7\text{ MPa}$ (fine).

> [!question]- Part 1. Find the observed order of accuracy $p$.
> **Hint**
>
> Compute $p = \ln(|\phi_2 - \phi_3| / |\phi_1 - \phi_2|) / \ln(r)$.
>
> **Work**
>
> $\varepsilon_{32} = 26.00\text{ MPa}$, $\varepsilon_{21} = 11.70\text{ MPa}$, so $p = 1.969$.

> [!question]- Part 2. Find the Richardson extrapolated peak stress $\phi_{\text{ext}}^{21}$ (MPa).
> **Hint**
>
> Use $\phi_{\text{ext}}^{21} = (r^p \phi_1 - \phi_2)/(r^p - 1)$.
>
> **Work**
>
> $r^p = 2.2222$, giving $\phi_{\text{ext}}^{21} = 217.27\text{ MPa}$.

> [!question]- Part 3. Find the fine-mesh Grid Convergence Index $\text{GCI}_{\text{fine}}^{21}$ (%).
> **Hint**
>
> Use $F_s = 1.25$ and $e_a^{21} = |\phi_1 - \phi_2|/\phi_1$.
>
> **Work**
>
> $e_a^{21} = 0.0563$, so $\text{GCI}_{\text{fine}}^{21} = 5.76\%$.

### fea-p3

A steel tension bar ($\nu = 0.33$) carrying axial stress $\sigma_x = 140\text{ MPa}$ has all translations fixed ($u_x = u_y = u_z = 0$) across its end face.

> [!question]- Part 1. Find the artificial transverse stress $\sigma_y = \sigma_z$ at the clamped center (MPa).
> **Hint**
>
> Set $\varepsilon_y = 0$ and $\sigma_y = \sigma_z$ in 3D Hooke's law.
>
> **Work**
>
> $\sigma_y = \frac{\nu}{1-\nu}\sigma_x = 68.96\text{ MPa}$.

> [!question]- Part 2. Find the resulting von Mises stress at the clamped center (MPa).
> **Hint**
>
> With $\sigma_y = \sigma_z$, $\sigma' = |\sigma_x - \sigma_y|$.
>
> **Work**
>
> $\sigma' = 140 - 68.96 = 71.04\text{ MPa}$.
