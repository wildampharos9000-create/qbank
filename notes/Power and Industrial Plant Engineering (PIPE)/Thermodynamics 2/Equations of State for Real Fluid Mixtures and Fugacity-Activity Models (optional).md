---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Gas power cycles"
subtopic:
  - "Gas Mixtures"
concepts:
  - Partial molar properties and Euler relation
  - Gibbs-Duhem equation and thermodynamic consistency
  - Chemical potential as the criterion of phase equilibrium
  - Cubic equations of state (vdW, RK, SRK, Peng-Robinson) and acentric factor
  - van der Waals one-fluid mixing rules and binary interaction parameters
  - Fugacity and fugacity coefficient of pure fluids and mixtures
  - Poynting correction factor and Lewis-Randall rule
  - Ideal solutions and activity coefficients
  - Activity-coefficient models (Margules, van Laar, Wilson, NRTL, UNIQUAC)
  - Vapor-liquid equilibrium via gamma-phi and phi-phi frameworks
  - Bubble-point, dew-point, azeotropes, and Rachford-Rice isothermal flash
sources:
  - "Smith, Van Ness, Abbott & Swihart, Introduction to Chemical Engineering Thermodynamics, 8th ed. (2018), Ch. 10-14 (Phase Equilibria & Solution Thermodynamics)"
  - "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (2001), Ch. 4-5, 8 (Cubic EOS & Activity Models)"
  - "Peng & Robinson (1976), Ind. Eng. Chem. Fundam. 15(1): 59-64 (Peng-Robinson EOS)"
  - "Prerequisite packs: [[Thermodynamic Property Relations]], [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]]"
status: unread
board-subject: PIPE
needs:
  - "[[Thermodynamic Property Relations]]"
  - "[[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]]"
tags:
  - real-fluid-mixtures
  - cubic-eos
  - peng-robinson
  - fugacity
  - activity-coefficient
  - phase-equilibrium
  - thermodynamics-2
  - optional
---

# Equations of State for Real Fluid Mixtures and Fugacity-Activity Models (optional)

> [!abstract] Overview
> - **Section 1:** partial molar properties, Euler's theorem, the Gibbs-Duhem equation, and chemical potential as the driving force for phase equilibrium.
> - **Section 2:** cubic equations of state (van der Waals, Redlich-Kwong, SRK, Peng-Robinson), the acentric factor $\omega$, and one-fluid mixing rules with binary interaction parameters $k_{ij}$.
> - **Section 3:** fugacity and fugacity coefficients ($\phi$-approach) from departure integrals, the Poynting correction for compressed liquids, the Lewis-Randall rule, and closed-form Peng-Robinson fugacity.
> - **Section 4:** ideal solutions, excess Gibbs energy $g^E$, activity coefficients ($\gamma$-approach), and binary $g^E$ models (Margules, van Laar, Wilson, NRTL, UNIQUAC).
> - **Section 5:** vapor-liquid equilibrium ($\gamma$-$\phi$ and $\phi$-$\phi$ frameworks), Modified Raoult's law and Rachford-Rice isothermal flash calculations.
> - **Section 6 and Appendices:** folded self-checks, 3-Minute Solving Guide, formula sheet (Appendix A), engineering traps (Appendix B), and reference plus figure manifest (Appendix C).

**Sources.** J. M. Smith, H. C. Van Ness, M. M. Abbott, and M. T. Swihart, *Introduction to Chemical Engineering Thermodynamics*, 8th ed. (2018), Chapters 10 to 14 (*SVNA*); B. E. Poling, J. M. Prausnitz, and J. P. O'Connell, *The Properties of Gases and Liquids*, 5th ed. (2001) (*Poling et al.*); D.-Y. Peng and D. B. Robinson, *Ind. Eng. Chem. Fundam.* 15(1), 59-64 (1976) (*Peng & Robinson*). Because this is an optional advanced topic outside the core Philippine ME board curriculum, all equations and worked examples are grounded in these authoritative chemical and mechanical engineering references.

**How to read this pack.** Sections 1 and 2 extend the compressibility-factor and van der Waals mixing rules of [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] into full partial-molar thermodynamics and industrial cubic equations of state. Section 3 translates the Gibbs-energy departure of [[Thermodynamic Property Relations]] into fugacity. Sections 4 and 5 build the activity-coefficient ($\gamma$) and phase-equilibrium ($\gamma$-$\phi$ and $\phi$-$\phi$) machinery used in refrigeration blends, CO$_2$ CO$_2$ capture and distillation.

**Assumed background.** Partial derivatives, Maxwell relations, Gibbs free energy $g = h - Ts$, and enthalpy/entropy departure functions ($Z_h, Z_s$) from [[Thermodynamic Property Relations]]; mole fractions $y_i$, Kay's rule, and basic van der Waals mixing rules from [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]].

---

## 1. Chemical potential and partial molar properties

Mixing two real liquids rarely preserves their separate volumes. Pouring $50\ \text{cm}^3$ of pure ethanol into $50\ \text{cm}^3$ of pure water at $25\ ^\circ\text{C}$ yields about $96.4\ \text{cm}^3$ of solution, not $100\ \text{cm}^3$, because hydrogen bonding packs ethanol and water molecules more tightly together than pure ethanol molecules pack with themselves. The same effect shifts enthalpy ($\Delta H_{\text{mix}} \neq 0$, which releases or absorbs heat on mixing) and Gibbs energy. Once molecules interact differently with neighbors of another species, a component inside a mixture no longer contributes its pure-component molar property $M_i$. It contributes its **partial molar property** $\bar{M}_i$ *(SVNA Ch. 10, pp. 362-366)*.

> [!info] Partial molar property
> A **partial molar property** $\bar{M}_i$ is the rate of change of the total extensive mixture property $nM$ with respect to the moles $n_i$ of species $i$, holding temperature $T$, pressure $P$, and the moles of all other species $n_{j \neq i}$ constant.
>
> $$\bar{M}_i \equiv \left(\frac{\partial (nM)}{\partial n_i}\right)_{T, P, n_{j \neq i}}$$
>
> Units: same as molar property $M$ (e.g., $\text{cm}^3/\text{mol}$ for $\bar{V}_i$, $\text{kJ/kmol}$ for $\bar{H}_i$ and $\bar{G}_i$).
>
> *(SVNA Ch. 10, pp. 362-366)*

At constant $T$ and $P$, the extensive property $nM$ is a homogeneous function of degree 1 in the mole numbers $(n_1, n_2, \dots, n_k)$: doubling every mole number doubles the total volume or enthalpy. By Euler's theorem on homogeneous functions, the mixture molar property $M$ equals the mole-fraction-weighted sum of the partial molar properties:

$$M = \sum_{i=1}^{k} x_i \bar{M}_i \qquad \text{and} \qquad nM = \sum_{i=1}^{k} n_i \bar{M}_i$$

Taking the total differential of $nM = \sum n_i \bar{M}_i$ and comparing it with the fundamental differential $d(nM) = n(\partial M/\partial T)_{P,x}\,dT + n(\partial M/\partial P)_{T,x}\,dP + \sum \bar{M}_i\,dn_i$ eliminates $\sum \bar{M}_i\,dn_i$ and gives the **Gibbs-Duhem equation**:

$$\left(\frac{\partial M}{\partial T}\right)_{P,x} dT + \left(\frac{\partial M}{\partial P}\right)_{T,x} dP - \sum_{i=1}^{k} x_i\,d\bar{M}_i = 0$$

At constant $T$ and $P$, the first two terms vanish:

$$\sum_{i=1}^{k} x_i\,d\bar{M}_i = 0 \qquad (\text{constant } T, P)$$

For a binary mixture, $x_1\,d\bar{M}_1 + x_2\,d\bar{M}_2 = 0$. Whenever $\bar{M}_1$ rises with composition, $\bar{M}_2$ must fall. Partial molar properties of components in a mixture are coupled, not independent, so any experimental correlation or thermodynamic model must satisfy this identity.

> [!tip] Quick fact
> - **Pure-component limit:** As $x_i \to 1$, $\bar{M}_i \to M_i$ (the pure-component molar property) and $d\bar{M}_i / dx_i \to 0$.
> - **Infinite dilution:** As $x_i \to 0$, $\bar{M}_i \to \bar{M}_i^\infty$, which is finite and generally differs from $M_i$.
> - **Binary tangent-intercept rule:** On a plot of molar property $M$ versus $x_1$, drawing the tangent line at any composition $x_1$ gives $\bar{M}_2$ at the $x_1 = 0$ intercept and $\bar{M}_1$ at the $x_1 = 1$ intercept.

In [[Thermodynamic Property Relations]] §2, the Gibbs free energy $G = H - TS$ had the differential $dG = V\,dP - S\,dT$ for a fixed-composition closed system. Allowing the mole numbers $n_i$ to vary adds one term per species, defining the **chemical potential** $\mu_i$:

$$d(nG) = (nV)\,dP - (nS)\,dT + \sum_{i=1}^{k} \mu_i\,dn_i \qquad \text{where} \qquad \mu_i \equiv \left(\frac{\partial (nG)}{\partial n_i}\right)_{T,P,n_{j\neq i}} = \bar{G}_i$$

Chemical potential is the **escaping tendency** of species $i$. Consider two phases $\alpha$ (liquid) and $\beta$ (vapor) in thermal equilibrium ($T^\alpha = T^\beta$) and mechanical equilibrium ($P^\alpha = P^\beta$). If $dn_i$ moles of species $i$ transfer from $\alpha$ to $\beta$ at constant $T$ and $P$, the total Gibbs energy change is $dG_{\text{total}} = (\mu_i^\beta - \mu_i^\alpha)\,dn_i$. Because spontaneous processes at constant $T$ and $P$ require $dG_{\text{total}} \le 0$, species $i$ migrates from the phase of **higher** chemical potential to the phase of **lower** chemical potential until the two potentials match:

$$\mu_i^\alpha = \mu_i^\beta \qquad \text{for every species } i = 1, \dots, k$$

Just as temperature differences drive heat transfer and pressure differences drive boundary work, chemical potential differences drive mass transfer across phase boundaries.

![[real-mixtures-01-partial-molar-volume.webp|480]]
*Fig. 1. Left: partial molar volumes of ethanol ($\bar{V}_1$) and water ($\bar{V}_2$) at $25\ ^\circ\text{C}$, and both sit below their pure-component molar volumes across intermediate compositions. Right: negative excess molar volume $V^E = V - V^{\text{id}}$ which quantifies volume contraction on mixing.*

> [!example] Worked Example 1. Partial molar volumes and volume contraction in ethanol-water
> At $25\ ^\circ\text{C}$ and $1\ \text{atm}$, pure ethanol (1) has $V_1 = 58.68\ \text{cm}^3/\text{mol}$ and pure water (2) has $V_2 = 18.07\ \text{cm}^3/\text{mol}$. The excess molar volume of the mixture is approximated by $V^E = x_1 x_2 \left[-4.20 + 0.65(x_1 - x_2)\right]\ \text{cm}^3/\text{mol}$. For $10\ \text{mol}$ of mixture at $x_1 = 0.40$ ($x_2 = 0.60$), find (a) the mixture molar volume $V$, (b) the partial molar volumes $\bar{V}_1$ and $\bar{V}_2$, and (c) the total volume contraction compared to an ideal mixture.
>
> **Basis:** $T = 25\ ^\circ\text{C}$, $P = 1\ \text{atm}$, $n = 10\ \text{mol}$, $x_1 = 0.40$, $x_2 = 0.60$.
>
> **Step 1. Mixture molar volume $V = x_1 V_1 + x_2 V_2 + V^E$:**
> $V^E = (0.40)(0.60)\left[-4.20 + 0.65(0.40 - 0.60)\right] = 0.24(-4.330) = -1.0392\ \text{cm}^3/\text{mol}$
> $V^{\text{id}} = (0.40)(58.68) + (0.60)(18.07) = 23.472 + 10.842 = 34.314\ \text{cm}^3/\text{mol}$
> $V = 34.314 - 1.0392 = 33.2748\ \text{cm}^3/\text{mol}$
>
> **Step 2. Derivative $dV^E / dx_1$ using $x_2 = 1 - x_1$:**
> $\dfrac{dV^E}{dx_1} = (1 - 2x_1)\left[-4.20 + 0.65(2x_1 - 1)\right] + x_1 x_2 (1.30)$
> $\left.\dfrac{dV^E}{dx_1}\right|_{x_1=0.40} = (0.20)(-4.330) + (0.24)(1.30) = -0.8660 + 0.3120 = -0.5540\ \text{cm}^3/\text{mol}$
>
> **Step 3. Partial molar volumes from $\bar{V}_1 = V_1 + V^E + x_2 (dV^E/dx_1)$ and $\bar{V}_2 = V_2 + V^E - x_1 (dV^E/dx_1)$:**
> $\bar{V}_1 = 58.68 - 1.0392 + (0.60)(-0.5540) = 57.3084\ \text{cm}^3/\text{mol}$
> $\bar{V}_2 = 18.07 - 1.0392 - (0.40)(-0.5540) = 17.2524\ \text{cm}^3/\text{mol}$
> Check Euler's relation: $(0.40)(57.3084) + (0.60)(17.2524) = 22.9234 + 10.3514 = 33.2748\ \text{cm}^3/\text{mol}$ (exact match).
>
> **Step 4. Total volume and contraction for $n = 10\ \text{mol}$:**
> $V_{\text{total}} = nV = (10\ \text{mol})(33.2748\ \text{cm}^3/\text{mol}) = 332.75\ \text{cm}^3$
> $V_{\text{total}}^{\text{id}} = (10\ \text{mol})(34.314\ \text{cm}^3/\text{mol}) = 343.14\ \text{cm}^3$
> $\Delta V_{\text{contraction}} = 343.14 - 332.75 = 10.39\ \text{cm}^3$
>
> > [!success] Answer
> > (a) $V = 33.27\ \text{cm}^3/\text{mol}$; (b) $\bar{V}_1 = 57.31\ \text{cm}^3/\text{mol}$ and $\bar{V}_2 = 17.25\ \text{cm}^3/\text{mol}$; (c) $V_{\text{total}} = 332.75\ \text{cm}^3$ ($10.39\ \text{cm}^3$ contraction below the ideal volume).

---

## 2. Cubic equations of state and mixing rules

In [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] §3, Kay's rule and Amagat + $Z$ estimated mixture $P$-$v$-$T$ behavior from generalized charts, while the van der Waals equation gave a two-parameter analytical model. The van der Waals equation treats the attraction parameter $a$ as a constant independent of temperature and predicts a universal critical compressibility factor $Z_c = 0.375$, whereas real hydrocarbons and industrial gases have $Z_c$ between $0.23$ and $0.31$. As a result, van der Waals misses vapor pressures and liquid densities by wide margins.

Modern process simulators and pipeline calculations replace van der Waals with **two-parameter cubic equations of state** that keep the polynomial degree at 3 in molar volume $\bar{v}$ (fast to solve analytically) while making $a(T)$ a function of reduced temperature $T_R = T/T_c$ and Pitzer's **acentric factor** $\omega$.

> [!info] Acentric factor ($\omega$)
> Pitzer's **acentric factor** measures how far a molecule's vapor-pressure curve deviates from that of spherical noble gases (argon, krypton, xenon), which have $\omega \approx 0$ and $\log_{10}(P_R^{\text{sat}}) \approx -1.0$ at $T_R = 0.7$.
>
> $$\omega \equiv -1.0 - \log_{10}\!\left(\left.P_R^{\text{sat}}\right|_{T_R = 0.7}\right)$$
>
> Nonspherical or polar molecules have steeper vapor-pressure curves and larger $\omega$ (e.g., $\text{CH}_4$: $0.0115$; $\text{CO}_2$: $0.2239$; $\text{H}_2\text{O}$: $0.344$).
>
> *(SVNA Ch. 3, p. 88; Poling et al. Ch. 2, p. 2.23)*

Every standard cubic EOS fits a single generalized form *(Poling et al. Ch. 4, pp. 4.19-4.24)*:

$$P = \frac{R_u T}{\bar{v} - b} - \frac{a(T)}{\bar{v}^2 + u b \bar{v} + w b^2}$$

with pure-component constants fixed at the critical point $(\partial P/\partial \bar{v})_{T_c} = 0$ and $(\partial^2 P/\partial \bar{v}^2)_{T_c} = 0$:

$$a(T) = a_c\,\alpha(T_R, \omega), \qquad a_c = \Omega_a \frac{R_u^2 T_c^2}{P_c}, \qquad b = \Omega_b \frac{R_u T_c}{P_c}$$

| Equation of State | Year | $u$ | $w$ | $\Omega_a$ | $\Omega_b$ | $\alpha(T_R, \omega)$ | $Z_c$ |
|---|---|---|---|---|---|---|---|
| **van der Waals (vdW)** | 1873 | $0$ | $0$ | $27/64 = 0.42188$ | $1/8 = 0.12500$ | $1$ | $0.3750$ |
| **Redlich-Kwong (RK)** | 1949 | $1$ | $0$ | $0.42748$ | $0.08664$ | $T_R^{-1/2}$ | $0.3333$ |
| **Soave-Redlich-Kwong (SRK)** | 1972 | $1$ | $0$ | $0.42748$ | $0.08664$ | $[1 + \kappa_{\text{SRK}}(1 - \sqrt{T_R})]^2$ | $0.3333$ |
| **Peng-Robinson (PR)** | 1976 | $2$ | $-1$ | $0.45724$ | $0.07780$ | $[1 + \kappa_{\text{PR}}(1 - \sqrt{T_R})]^2$ | $0.3074$ |

For SRK and Peng-Robinson, the slope parameter $\kappa$ is fitted to vapor pressures across acentric factors *(Peng & Robinson 1976, p. 60; SVNA Ch. 3, p. 95)*:

$$\kappa_{\text{SRK}} = 0.480 + 1.574\,\omega - 0.176\,\omega^2$$

$$\kappa_{\text{PR}} = 0.37464 + 1.54226\,\omega - 0.26992\,\omega^2$$

Because $Z_c = 0.3074$ lies closer to real hydrocarbon values ($0.26$ to $0.29$) than SRK's $0.3333$, Peng-Robinson gives noticeably better liquid-phase densities while matching SRK accuracy on vapor pressures.

To apply a cubic EOS to a mixture of mole fractions $y_i$ (or $x_i$), the **van der Waals one-fluid mixing rules** compute mixture parameters $a_m$ and $b_m$ from pure-component $a_i(T)$ and $b_i$ *(Poling et al. Ch. 4, pp. 4.19-4.24)*:

$$a_m = \sum_{i=1}^{k} \sum_{j=1}^{k} y_i y_j a_{ij}, \qquad a_{ij} = \sqrt{a_i a_j}\,(1 - k_{ij}), \qquad b_m = \sum_{i=1}^{k} y_i b_i$$

When $k_{ij} = 0$, the double sum reduces to $a_m = \left(\sum y_i a_i^{1/2}\right)^2$, which is the exact formula given in [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] §3. Real mixtures of unlike molecules, especially asymmetric pairs like $\text{CH}_4$–$\text{CO}_2$ or $\text{CO}_2$–heavy alkanes, attract each other **less** strongly than the geometric mean $\sqrt{a_i a_j}$ predicts, so a positive **binary interaction parameter** $k_{ij}$ (typically $0.02$ to $0.15$) is fitted to binary VLE data to correct $a_{ij}$.

Defining dimensionless EOS groups $A$ and $B$:

$$A = \frac{a_m P}{(R_u T)^2} \qquad \text{and} \qquad B = \frac{b_m P}{R_u T}$$

turns the Peng-Robinson equation into a dimensionless cubic in $Z = P\bar{v}/(R_u T)$:

$$Z^3 - (1 - B)Z^2 + (A - 3B^2 - 2B)Z - (AB - B^2 - B^3) = 0$$

> [!tip] Quick fact
> - **Root selection for $Z$:** Above the critical temperature or outside the two-phase dome, the cubic has **one** real root satisfying $Z > B$. Inside the two-phase region, it has **three** real roots: the **largest** root is the vapor compressibility $Z^V$, the **smallest** root ($> B$) is the liquid compressibility $Z^L$, and the **middle** root has $(\partial P/\partial \bar{v})_T > 0$ (mechanically unstable) and is always discarded.
> - **Physical bound:** Any physically valid root must satisfy $Z > B$ (equivalently $\bar{v} > b_m$); negative roots or roots with $Z < B$ correspond to non-physical negative volumes.

![[real-mixtures-02-pr-eos-roots.webp|480]]
*Fig. 2. Left: Peng-Robinson isotherms for pure $\text{CO}_2$ at $280\ \text{K}$ (subcritical, which yields three real roots at $4.16\ \text{MPa}$) and $300\ \text{K}$. Right: mixture compressibility factor $Z_m$ of $30\%\ \text{CH}_4 + 70\%\ \text{CO}_2$ at $300\ \text{K}$, with $k_{12} = 0.0919$ compared against $k_{12} = 0$.*

> [!example] Worked Example 2. High-pressure $\text{CH}_4$–$\text{CO}_2$ mixture via Peng-Robinson EOS
> A natural gas stream containing $30\ \text{mol}\%\ \text{CH}_4$ (1) and $70\ \text{mol}\%\ \text{CO}_2$ (2) flows at $T = 300\ \text{K}$ and $P = 10\ \text{MPa}$. Using the Peng-Robinson EOS with binary interaction parameter $k_{12} = 0.0919$, determine (a) $Z_m$ and molar volume $\bar{v}$, and (b) compare with Kay's rule and the ideal-gas volume.
>
> **Basis:** $R_u = 8.31446\ \text{J/(mol}\cdot\text{K)}$. Component data: $\text{CH}_4$ ($T_{c1} = 190.56\ \text{K}$, $P_{c1} = 4.599\ \text{MPa}$, $\omega_1 = 0.0115$); $\text{CO}_2$ ($T_{c2} = 304.13\ \text{K}$, $P_{c2} = 7.377\ \text{MPa}$, $\omega_2 = 0.2239$).
>
> **Step 1. Pure-component PR parameters at $T = 300\ \text{K}$:**
> For $\text{CH}_4$: $T_{R1} = 300 / 190.56 = 1.5743$, $\kappa_1 = 0.37464 + 1.54226(0.0115) - 0.26992(0.0115)^2 = 0.39234$
> $\alpha_1 = [1 + 0.39234(1 - \sqrt{1.5743})]^2 = 0.8100$
> $a_1 = 0.45724 \frac{(8.31446)^2(190.56)^2}{4.599 \times 10^6}(0.8100) = 0.20219\ \text{Pa}\cdot\text{m}^6/\text{mol}^2$
> $b_1 = 0.07780 \frac{(8.31446)(190.56)}{4.599 \times 10^6} = 26.803 \times 10^{-6}\ \text{m}^3/\text{mol}$
>
> For $\text{CO}_2$: $T_{R2} = 300 / 304.13 = 0.9864$, $\kappa_2 = 0.37464 + 1.54226(0.2239) - 0.26992(0.2239)^2 = 0.70642$
> $\alpha_2 = [1 + 0.70642(1 - \sqrt{0.9864})]^2 = 1.0097$
> $a_2 = 0.45724 \frac{(8.31446)^2(304.13)^2}{7.377 \times 10^6}(1.0097) = 0.40015\ \text{Pa}\cdot\text{m}^6/\text{mol}^2$
> $b_2 = 0.07780 \frac{(8.31446)(304.13)}{7.377 \times 10^6} = 26.668 \times 10^{-6}\ \text{m}^3/\text{mol}$
>
> **Step 2. Mixture parameters with $k_{12} = 0.0919$:**
> $a_{12} = \sqrt{(0.20219)(0.40015)}(1 - 0.0919) = 0.28444(0.9081) = 0.25830\ \text{Pa}\cdot\text{m}^6/\text{mol}^2$
> $a_m = (0.30)^2(0.20219) + 2(0.30)(0.70)(0.25830) + (0.70)^2(0.40015) = 0.32276\ \text{Pa}\cdot\text{m}^6/\text{mol}^2$
> $b_m = (0.30)(26.803) + (0.70)(26.668) = 26.709 \times 10^{-6}\ \text{m}^3/\text{mol}$
>
> **Step 3. Dimensionless $A$, $B$ and cubic root at $P = 10 \times 10^6\ \text{Pa}$:**
> $A = \frac{(0.32276)(10 \times 10^6)}{(8.31446 \times 300)^2} = 0.5188, \qquad B = \frac{(26.709 \times 10^{-6})(10 \times 10^6)}{8.31446 \times 300} = 0.1071$
> $Z^3 - (1 - 0.1071)Z^2 + (0.5188 - 3(0.1071)^2 - 2(0.1071))Z - (0.5188(0.1071) - 0.1071^2 - 0.1071^3) = 0$
> $Z^3 - 0.8929 Z^2 + 0.2702 Z - 0.04286 = 0 \implies Z_m = 0.5392$ (single real root $> B$)
> $\bar{v}_{\text{PR}} = \frac{Z_m R_u T}{P} = \frac{(0.5392)(8.31446)(300)}{10 \times 10^6} = 134.49\ \text{cm}^3/\text{mol} = 0.1345\ \text{m}^3/\text{kmol}$
>
> **Step 4. Comparison with $k_{12} = 0$, Kay's rule, and ideal gas:**
> Setting $k_{12} = 0$ gives $Z_m = 0.4932$ ($\bar{v} = 123.03\ \text{cm}^3/\text{mol}$, $8.5\%$ too dense).
> Kay's rule gives $T'_{\text{cr},m} = 270.06\ \text{K}$, $P'_{\text{cr},m} = 6.544\ \text{MPa}$, so $T_{R,m} = 1.111$, $P_{R,m} = 1.528$.
> Ideal gas predicts $\bar{v}_{\text{id}} = R_u T / P = 249.43\ \text{cm}^3/\text{mol}$ ($85\%$ too large).
>
> > [!success] Answer
> > (a) $Z_m = 0.5392$ and $\bar{v} = 134.5\ \text{cm}^3/\text{mol}$; (b) ideal gas overpredicts volume by $85\%$, while neglecting $k_{12}$ underpredicts it by $8.5\%$.

---

## 3. Fugacity and Fugacity Coefficient ($\phi$-Approach)

Chemical potential $\mu_i$ is exact, yet awkward in numerical work: for an ideal gas, $\mu_i = \mu_i^\circ(T) + R_u T \ln(P_i / P^\circ)$, which plunges toward $-\infty$ as $P \to 0$. In 1901, Gilbert N. Lewis replaced $\mu_i$ with **fugacity** $f_i$ (a corrected effective pressure in Pa or bar) by keeping the ideal-gas logarithmic form exact for *all* real fluids, gases and liquids *(SVNA Ch. 10, pp. 362-366)*:

> [!info] Fugacity ($f$) and fugacity coefficient ($\phi$)
> At constant temperature $T$, the **fugacity** $f$ of a pure fluid (or $\hat{f}_i$ of component $i$ in a mixture) is defined by:
>
> $$d\mu_i = R_u T\,d\ln \hat{f}_i \qquad (\text{constant } T) \qquad \text{with} \qquad \lim_{P \to 0} \frac{\hat{f}_i}{y_i P} = 1$$
>
> The dimensionless **fugacity coefficient** measures departure from ideal-gas behavior:
>
> $$\phi = \frac{f}{P} \quad (\text{pure fluid}), \qquad \hat{\phi}_i = \frac{\hat{f}_i}{y_i P} \quad (\text{component in mixture})$$
>
> For an ideal gas, $\phi = 1$ and $\hat{\phi}_i = 1$. Equal chemical potentials ($\mu_i^\alpha = \mu_i^\beta$) at the same $T$ are mathematically identical to **equal fugacities**: $\hat{f}_i^\alpha = \hat{f}_i^\beta$.
>
> *(SVNA Ch. 10, pp. 362-366)*

Why can $\phi$ be computed directly from a $P$-$v$-$T$ equation of state? Integrating $dg = \bar{v}\,dP$ at constant $T$ for a real gas minus an ideal gas ($\bar{v}^* = R_u T / P$) from $P \to 0$ to $P$ gives the **Gibbs-energy departure**, which links directly to the enthalpy and entropy departures $Z_h, Z_s$ of [[Thermodynamic Property Relations]] §6:

$$\ln \phi = \frac{g - g^*}{R_u T} = \int_0^P (Z - 1)\frac{dP}{P} = \frac{h - h^*}{R_u T} - \frac{s - s^*}{R_u} = Z_s - \frac{T_c}{T} Z_h$$

At moderate pressures where $Z(T, P)$ varies gently, the Lee-Kesler Pitzer correlation expands $\ln \phi = \ln \phi^{(0)} + \omega \ln \phi^{(1)}$ in reduced coordinates $(T_R, P_R)$.

For a **pressure-explicit cubic EOS** such as Peng-Robinson, $P$ is explicit in $\bar{v}$ rather than $\bar{v}$ in $P$, so the integral is rewritten in terms of $\bar{v}$ and $Z$:

$$\ln \phi = (Z - 1) - \ln(Z - B) - \frac{A}{2\sqrt{2}\,B} \ln\!\left[\frac{Z + (1 + \sqrt{2})B}{Z + (1 - \sqrt{2})B}\right]$$

For component $i$ in a mixture under the van der Waals one-fluid mixing rules, differentiating $n\ln\phi_m$ with respect to $n_i$ yields the **mixture fugacity coefficient** $\hat{\phi}_i$ *(Peng & Robinson 1976, p. 62; Poling et al. Ch. 4, p. 4.24)*:

$$\ln \hat{\phi}_i = \frac{b_i}{b_m}(Z_m - 1) - \ln(Z_m - B) - \frac{A}{2\sqrt{2}\,B}\left(\frac{2\sum_{j=1}^{k} y_j a_{ij}}{a_m} - \frac{b_i}{b_m}\right) \ln\!\left[\frac{Z_m + (1 + \sqrt{2})B}{Z_m + (1 - \sqrt{2})B}\right]$$

For the $\text{CH}_4\text{–CO}_2$ mixture at $300\ \text{K}$ and $10\ \text{MPa}$ in Worked Example 2, this formula evaluates to $\hat{\phi}_{\text{CH}_4} = 0.9740$ (nearly ideal because $T > T_{c,\text{CH}_4}$) and $\hat{\phi}_{\text{CO}_2} = 0.5397$ (strongly non-ideal because $T \approx T_{c,\text{CO}_2}$).

### Pure-liquid fugacity and the Poynting correction

Liquids have small molar volumes $\bar{v}^L$ and vary little with pressure. To find the fugacity $f_i^L(T, P)$ of a pure compressed liquid at $(T, P)$ starting from its saturation state $(T, P_i^{\text{sat}})$:
1. At saturation, liquid and vapor are in equilibrium, so $f_i^L(T, P_i^{\text{sat}}) = f_i^V(T, P_i^{\text{sat}}) = \phi_i^{\text{sat}} P_i^{\text{sat}}$.
2. Integrating $d\ln f_i^L = \frac{\bar{v}_i^L}{R_u T}\,dP$ isothermally from $P_i^{\text{sat}}$ to $P$ (treating $\bar{v}_i^L$ as constant) multiplies by the **Poynting correction factor**:

$$f_i^L(T, P) = \phi_i^{\text{sat}} P_i^{\text{sat}} \exp\!\left[\frac{\bar{v}_i^L (P - P_i^{\text{sat}})}{R_u T}\right]$$

At low-to-moderate pressures ($P < 1\ \text{MPa}$), the exponent is tiny and the Poynting factor is within $1\%$ of unity; at $10\text{–}50\ \text{MPa}$, it shifts liquid fugacity noticeably upward.

For gas mixtures at moderate pressures where full cubic EOS mixture equations are unnecessary, the **Lewis-Randall rule** approximates $\hat{f}_i$ as an ideal solution of real gases: $\hat{f}_i(T, P, \mathbf{y}) \approx y_i f_i^{\text{pure}}(T, P)$, or $\hat{\phi}_i \approx \phi_i^{\text{pure}}(T, P)$. It holds accurately when molecules are similar in size and polarity or at low-to-moderate pressures, and fails near the critical point or in strongly asymmetric mixtures.

![[real-mixtures-03-fugacity-poynting.webp|480]]
*Fig. 3. Left: pure $\text{CH}_4$ fugacity coefficient $\phi = f/P$ from the Peng-Robinson EOS across reduced pressures $P_R$ and temperatures $T_R$. Right: compressed-liquid fugacity of water at $100\ ^\circ\text{C}$ rising exponentially above $f^{\text{sat}}$ via the Poynting factor.*

> [!example] Worked Example 3. Fugacity of compressed liquid water via Poynting correction
> Estimate the fugacity $f^L$ and fugacity coefficient $\phi^L$ of liquid water at $T = 100\ ^\circ\text{C}$ ($373.15\ \text{K}$) and $P = 10\ \text{MPa}$. At $100\ ^\circ\text{C}$, steam tables give $P^{\text{sat}} = 101.42\ \text{kPa}$, $v_f = 0.0010435\ \text{m}^3/\text{kg}$, and $\phi^{\text{sat}} = 0.985$.
>
> **Basis:** $M_{\text{H}_2\text{O}} = 18.01528\ \text{g/mol}$, $R_u = 8.31446\ \text{J/(mol}\cdot\text{K)}$, incompressible liquid between $0.10142\ \text{MPa}$ and $10\ \text{MPa}$.
>
> **Step 1. Saturated liquid molar volume $\bar{v}^L$:**
> $\bar{v}^L = M v_f = (18.01528 \times 10^{-3}\ \text{kg/mol})(0.0010435\ \text{m}^3/\text{kg}) = 1.8799 \times 10^{-5}\ \text{m}^3/\text{mol}\ (18.80\ \text{cm}^3/\text{mol})$
>
> **Step 2. Poynting correction factor:**
> $\frac{\bar{v}^L (P - P^{\text{sat}})}{R_u T} = \frac{(1.8799 \times 10^{-5}\ \text{m}^3/\text{mol})(10 \times 10^6 - 101{,}420\ \text{Pa})}{(8.31446\ \text{J/(mol}\cdot\text{K)})(373.15\ \text{K})} = 0.05998$
> $\text{Poynting factor} = \exp(0.05998) = 1.0618$
>
> **Step 3. Compressed liquid fugacity and fugacity coefficient:**
> $f^L = \phi^{\text{sat}} P^{\text{sat}} \exp\!\left[\frac{\bar{v}^L (P - P^{\text{sat}})}{R_u T}\right] = (0.985)(101.42\ \text{kPa})(1.0618) = 106.07\ \text{kPa}$
> $\phi^L = \frac{f^L}{P} = \frac{106.07\ \text{kPa}}{10{,}000\ \text{kPa}} = 0.01061$
>
> > [!success] Answer
> > $f^L = 106.1\ \text{kPa}$ and $\phi^L = 0.01061$ (raising pressure nearly $100$-fold increases liquid water fugacity by only $6.2\%$ above $f^{\text{sat}} = 99.9\ \text{kPa}$).

---

## 4. Excess Gibbs energy and activity models ($\gamma$-approach)

Cubic equations of state with simple $k_{ij}$ mixing rules work well for nonpolar hydrocarbon and CO$_2$ mixtures, because their intermolecular forces are mostly dispersion forces. In **polar or hydrogen-bonding liquid mixtures** (ethanol-water, acetone-chloroform, refrigerant-lubricant blends), molecules orient locally and form short-range clusters. Modeling them with a single cubic EOS requires complex composition-dependent mixing rules. Instead, thermodynamics measures how far the liquid mixture departs from an **ideal solution**.

An **ideal solution** is a mixture whose components obey the Lewis-Randall rule across the entire composition range $0 \le x_i \le 1$:

$$\hat{f}_i^{\text{id}}(T, P, \mathbf{x}) = x_i f_i^{\text{pure}}(T, P)$$

For an ideal solution, mixing pure components at constant $T$ and $P$ produces zero volume change ($\Delta V_{\text{mix}}^{\text{id}} = 0$) and zero enthalpy change ($\Delta H_{\text{mix}}^{\text{id}} = 0$), while entropy and Gibbs energy change solely from configurational mixing:

$$\Delta S_{\text{mix}}^{\text{id}} = -R_u \sum_{i=1}^{k} x_i \ln x_i > 0, \qquad \Delta G_{\text{mix}}^{\text{id}} = R_u T \sum_{i=1}^{k} x_i \ln x_i < 0$$

Real liquid mixtures deviate from this ideal reference. We define an **excess property** $M^E \equiv M - M^{\text{id}}$ and the **activity coefficient** $\gamma_i$ *(SVNA Ch. 11, pp. 414-420)*:

> [!info] Activity coefficient ($\gamma_i$) and excess Gibbs energy ($g^E$)
> The **activity coefficient** $\gamma_i$ is the ratio of a component's actual mixture fugacity to its ideal-solution fugacity at the same $(T, P, \mathbf{x})$:
>
> $$\gamma_i \equiv \frac{\hat{f}_i}{x_i f_i^{\text{pure}}(T, P)} \qquad \text{so} \qquad \hat{f}_i = x_i \gamma_i f_i^{\text{pure}}(T, P)$$
>
> Taking $\mu_i - \mu_i^{\text{id}} = R_u T \ln \gamma_i$ and applying Euler's relation gives the **dimensionless excess Gibbs energy**:
>
> $$\frac{g^E}{R_u T} = \sum_{i=1}^{k} x_i \ln \gamma_i \qquad \text{with} \qquad \ln \gamma_i = \left[\frac{\partial (n g^E / R_u T)}{\partial n_i}\right]_{T, P, n_{j \neq i}}$$
>
> *(SVNA Ch. 11, pp. 414-420)*

Two physical signs govern all activity behavior:
- **Positive deviation ($\gamma_i > 1$, $g^E > 0$):** Unlike molecules repel or disrupt hydrogen bonds (e.g., ethanol-water, acetone-hexane). Each species has a **higher** escaping tendency than in an ideal solution, which raises vapor pressure and can create minimum-boiling azeotropes.
- **Negative deviation ($\gamma_i < 1$, $g^E < 0$):** Unlike molecules attract each other more strongly than like molecules (e.g., acetone-chloroform, which forms an intermolecular hydrogen bond). Escaping tendency drops, which lowers vapor pressure and can create maximum-boiling azeotropes.

Because $\gamma_i$ is a partial molar property of $g^E / (R_u T)$, every $g^E$ model automatically satisfies the **Gibbs-Duhem consistency equation** at constant $T$ and $P$:

$$\sum_{i=1}^{k} x_i\,d\ln\gamma_i = 0$$

### Standard Activity-Coefficient ($g^E$) Models

| Model | $g^E / (R_u T)$ (Binary) | Parameters | Key Strength & Limitation |
|---|---|---|---|
| **2-Suffix Margules** | $A x_1 x_2$ | $1$ ($A$) | Symmetric ($\ln\gamma_1 = A x_2^2$); only for nearly equal-sized molecules |
| **3-Suffix (2-Param) Margules** | $x_1 x_2 (A_{21} x_1 + A_{12} x_2)$ | $2$ ($A_{12}, A_{21}$) | Captures modest asymmetry; parameters equal $\ln\gamma_1^\infty, \ln\gamma_2^\infty$ |
| **van Laar** | $\dfrac{A_{12} A_{21} x_1 x_2}{A_{12} x_1 + A_{21} x_2}$ | $2$ ($A_{12}, A_{21}$) | Handles large size asymmetry; requires $A_{12}, A_{21}$ same sign |
| **Wilson** | $-x_1 \ln(x_1 + \Lambda_{12} x_2) - x_2 \ln(x_2 + \Lambda_{21} x_1)$ | $2$ ($\Lambda_{12}, \Lambda_{21}$) | Extends to multicomponent mixtures from binary fits alone; **cannot predict LLE splitting** |
| **NRTL** | $x_1 x_2 \left(\dfrac{\tau_{21} G_{21}}{x_1 + x_2 G_{21}} + \dfrac{\tau_{12} G_{12}}{x_2 + x_1 G_{12}}\right)$ | $3$ ($\tau_{12}, \tau_{21}, \alpha_{12}$) | Local composition with non-randomness $\alpha_{12}$; predicts **both VLE and LLE** |
| **UNIQUAC / UNIFAC** | Combinatorial (size/shape) + Residual (energy) | $2$ binary (or group) | Handles large molecules/polymers; UNIFAC predicts $\gamma_i$ with zero binary data |

For the **3-suffix (2-parameter) Margules** model, differentiating $n g^E / (R_u T)$ gives:

$$\ln \gamma_1 = x_2^2 \left[A_{12} + 2(A_{21} - A_{12})x_1\right], \qquad \ln \gamma_2 = x_1^2 \left[A_{21} + 2(A_{12} - A_{21})x_2\right]$$

Notice the infinite-dilution limits: as $x_1 \to 0$ ($x_2 \to 1$), $\ln \gamma_1^\infty = A_{12}$; as $x_2 \to 0$ ($x_1 \to 1$), $\ln \gamma_2^\infty = A_{21}$.

![[real-mixtures-04-activity-excess-gibbs.webp|480]]
*Fig. 4. Two-parameter Margules model for ethanol (1)-water (2) ($A_{12} = 1.7720$, $A_{21} = 0.9042$). Left: $\ln\gamma_1$, $\ln\gamma_2$, and $g^E/(R_u T)$, with infinite-dilution intercepts $A_{12}$ and $A_{21}$. Right: activity coefficients $\gamma_i > 1$ across all compositions.*

> [!example] Worked Example 4. Activity coefficients and excess Gibbs energy of ethanol-water
> Using the two-parameter Margules parameters for ethanol (1) and water (2) ($A_{12} = 1.7720$, $A_{21} = 0.9042$), compute $\gamma_1$, $\gamma_2$, and $g^E / (R_u T)$ at $x_1 = 0.25$ ($x_2 = 0.75$), plus the infinite-dilution activity coefficients $\gamma_1^\infty$ and $\gamma_2^\infty$.
>
> **Basis:** $x_1 = 0.25$, $x_2 = 0.75$, $A_{12} = 1.7720$, $A_{21} = 0.9042$ *(SVNA Ch. 14, Table 14.4)*.
>
> **Step 1. Activity coefficient of ethanol ($\gamma_1$):**
> $\ln \gamma_1 = (0.75)^2 \left[1.7720 + 2(0.9042 - 1.7720)(0.25)\right] = (0.5625)(1.7720 - 0.4339) = 0.7527$
> $\gamma_1 = \exp(0.7527) = 2.123$
>
> **Step 2. Activity coefficient of water ($\gamma_2$):**
> $\ln \gamma_2 = (0.25)^2 \left[0.9042 + 2(1.7720 - 0.9042)(0.75)\right] = (0.0625)(0.9042 + 1.3017) = 0.1379$
> $\gamma_2 = \exp(0.1379) = 1.148$
>
> **Step 3. Dimensionless excess Gibbs energy $g^E / (R_u T)$:**
> $\frac{g^E}{R_u T} = x_1 \ln \gamma_1 + x_2 \ln \gamma_2 = (0.25)(0.7527) + (0.75)(0.1379) = 0.1882 + 0.1034 = 0.2916$
> Check direct formula: $x_1 x_2 (A_{21} x_1 + A_{12} x_2) = (0.25)(0.75)[0.9042(0.25) + 1.7720(0.75)] = 0.2916$.
>
> **Step 4. Infinite-dilution limits:**
> $\gamma_1^\infty = \exp(A_{12}) = \exp(1.7720) = 5.883, \qquad \gamma_2^\infty = \exp(A_{21}) = \exp(0.9042) = 2.470$
>
> > [!success] Answer
> > At $x_1 = 0.25$: $\gamma_1 = 2.123$, $\gamma_2 = 1.148$, and $g^E / (R_u T) = 0.2916$. Infinite-dilution limits: $\gamma_1^\infty = 5.883$ and $\gamma_2^\infty = 2.470$.

---

## 5. Vapor-Liquid Equilibrium ($\gamma$-$\phi$ and $\phi$-$\phi$ Frameworks)

All phase-equilibrium calculations start from one identity: $\hat{f}_i^V = \hat{f}_i^L$ for every component $i$. Depending on pressure and molecular polarity, engineers substitute either the activity-coefficient model ($\gamma$) or the EOS fugacity-coefficient model ($\phi$) for the liquid phase.

### Route 1: The $\gamma$-$\phi$ (Gamma-Phi) Framework

At low-to-moderate pressures with polar or non-ideal liquids, represent the vapor with $\hat{f}_i^V = y_i \hat{\phi}_i^V P$ and the liquid with $\hat{f}_i^L = x_i \gamma_i f_i^{\text{pure}, L}$ using the Poynting expression from Section 3:

$$y_i \hat{\phi}_i^V P = x_i \gamma_i \phi_i^{\text{sat}} P_i^{\text{sat}} \exp\!\left[\frac{\bar{v}_i^L (P - P_i^{\text{sat}})}{R_u T}\right]$$

At pressures near atmospheric ($P \le 0.3\ \text{MPa}$), $\hat{\phi}_i^V \approx \phi_i^{\text{sat}} \approx 1$ and the Poynting factor is $\approx 1$, simplifying to **Modified Raoult's Law**:

$$y_i P = x_i \gamma_i P_i^{\text{sat}}(T)$$

If the liquid is also an ideal solution ($\gamma_i = 1$), it simplifies further to **Raoult's Law**, $y_i P = x_i P_i^{\text{sat}}(T)$, so $P_{\text{bub}} = \sum x_i P_i^{\text{sat}}$.

When a non-ideal binary mixture has large $\gamma_i > 1$ (or $\gamma_i < 1$), the $P$-$x$-$y$ curve can pass through a maximum (or minimum) where the vapor and liquid compositions become identical: $x_1 = y_1$ and $K_1 = K_2 = 1$. This state is an **azeotrope**. Because distillation separates components by exploiting $y_i \neq x_i$, simple fractional distillation cannot cross an azeotrope (for ethanol-water at $1\ \text{atm}$, distillation stops near $89.4\ \text{mol}\%$ ethanol).

### Route 2: The $\phi$-$\phi$ (Phi-Phi) Framework

At high pressures (natural gas pipelines, supercritical CO$_2$ extraction, petroleum reservoirs) or when one component is above its critical temperature ($T > T_{c,i}$, so $P_i^{\text{sat}}$ does not exist), the $\gamma$-$\phi$ method breaks down. Instead, compute **both** phases from the same cubic EOS (such as Peng-Robinson):

$$y_i \hat{\phi}_i^V(T, P, \mathbf{y}) = x_i \hat{\phi}_i^L(T, P, \mathbf{x}) \implies K_i \equiv \frac{y_i}{x_i} = \frac{\hat{\phi}_i^L}{\hat{\phi}_i^V}$$

Because $\hat{\phi}_i^V$ depends on $\mathbf{y}$ and $\hat{\phi}_i^L$ depends on $\mathbf{x}$, $\phi$-$\phi$ equilibrium requires iterative updating of $K_i$, $\mathbf{x}$, and $\mathbf{y}$ until $\hat{f}_i^V = \hat{f}_i^L$ converges.

### Bubble point, dew point and isothermal flash (Rachford-Rice)

Given overall feed composition $z_i$ and equilibrium $K$-values $K_i = y_i / x_i$:
- **Bubble-point criterion** ($\beta = V/F \to 0$, $x_i = z_i$): $\sum_{i=1}^{C} y_i = \sum_{i=1}^{C} K_i z_i = 1$.
- **Dew-point criterion** ($\beta = V/F \to 1$, $y_i = z_i$): $\sum_{i=1}^{C} x_i = \sum_{i=1}^{C} \frac{z_i}{K_i} = 1$.
- **Two-phase isothermal flash** ($0 < \beta < 1$): Combining a species mole balance $z_i = (1 - \beta) x_i + \beta y_i$ with $y_i = K_i x_i$ yields $x_i = z_i / [1 + \beta(K_i - 1)]$ and $y_i = K_i x_i$. Enforcing $\sum (y_i - x_i) = 0$ gives the **Rachford-Rice equation**, which is strictly monotonic in $\beta$ and converges reliably with Newton-Raphson or bisection:

$$F(\beta) = \sum_{i=1}^{C} \frac{z_i (K_i - 1)}{1 + \beta (K_i - 1)} = 0$$

> [!tip] Quick fact
> **Two-phase check before flashing:** Always check $\sum K_i z_i > 1$ (above bubble point) and $\sum (z_i / K_i) > 1$ (above dew point, i.e., not all vapor) before solving Rachford-Rice. If $\sum K_i z_i \le 1$, the feed is subcooled liquid ($\beta = 0$); if $\sum (z_i / K_i) \le 1$, the feed is superheated vapor ($\beta = 1$).

![[real-mixtures-05-vle-azeotrope-flash.webp|480]]
*Fig. 5. Left: ethanol (1)-water (2) $P$-$x$-$y$ diagram at $70\ ^\circ\text{C}$ from Modified Raoult's law (Margules) versus ideal Raoult's law, with the maximum-pressure azeotrope marked at $x_1 = 0.858$. Right: Rachford-Rice function $F(\beta)$ for Worked Example 5b crossing zero monotonically at $\beta = 0.8711$.*

> [!example] Worked Example 5. Modified Raoult's Law bubble point and Rachford-Rice flash
> **(a)** For the ethanol (1)-water (2) liquid mixture at $T = 70\ ^\circ\text{C}$ and $x_1 = 0.25$ from Worked Example 4 ($\gamma_1 = 2.1227$, $\gamma_2 = 1.1478$), find the bubble-point pressure $P$ and vapor composition $y_1$ using Modified Raoult's law. Antoine constants ($\ln P^{\text{sat}}\ [\text{kPa}] = A - B / (T + C),\ T\text{ in }^\circ\text{C}$): ethanol ($16.8958, 3795.17, 230.918$), water ($16.3872, 3885.70, 230.170$) *(SVNA Appendix B)*.
>
> **(b)** A three-component hydrocarbon feed with $z = (0.50, 0.30, 0.20)$ enters a flash drum where $K = (2.40, 0.95, 0.35)$. Find the vapor fraction $\beta = V/F$ and phase compositions $\mathbf{x}, \mathbf{y}$.
>
> **Basis:** (a) Modified Raoult's law ($y_i P = x_i \gamma_i P_i^{\text{sat}}$); (b) constant $K_i$ isothermal flash.
>
> **Part (a) Step 1. Pure-component saturation pressures at $70\ ^\circ\text{C}$:**
> $P_1^{\text{sat}} = \exp\!\left(16.8958 - \frac{3795.17}{70 + 230.918}\right) = \exp(4.2838) = 72.517\ \text{kPa}$
> $P_2^{\text{sat}} = \exp\!\left(16.3872 - \frac{3885.70}{70 + 230.170}\right) = \exp(3.4422) = 31.256\ \text{kPa}$
>
> **Part (a) Step 2. Bubble-point pressure and vapor mole fraction:**
> $P_{\text{bub}} = x_1 \gamma_1 P_1^{\text{sat}} + x_2 \gamma_2 P_2^{\text{sat}} = (0.25)(2.1227)(72.517) + (0.75)(1.1478)(31.256) = 38.483 + 26.907 = 65.39\ \text{kPa}$
> $y_1 = \frac{x_1 \gamma_1 P_1^{\text{sat}}}{P_{\text{bub}}} = \frac{38.483}{65.390} = 0.5885, \qquad y_2 = 1 - 0.5885 = 0.4115$
> (Ideal Raoult's law would predict $P = 41.57\ \text{kPa}$, an underestimate of $36.4\%$.)
>
> **Part (b) Step 1. Two-phase check:**
> $\sum K_i z_i = (2.40)(0.50) + (0.95)(0.30) + (0.35)(0.20) = 1.555 > 1$
> $\sum \frac{z_i}{K_i} = \frac{0.50}{2.40} + \frac{0.30}{0.95} + \frac{0.20}{0.35} = 0.2083 + 0.3158 + 0.5714 = 1.0955 > 1$ (two-phase).
>
> **Part (b) Step 2. Solve Rachford-Rice $F(\beta) = 0$:**
> At $\beta = 0.85$: $F(0.85) = \frac{0.50(1.40)}{1 + 0.85(1.40)} + \frac{0.30(-0.05)}{1 + 0.85(-0.05)} + \frac{0.20(-0.65)}{1 + 0.85(-0.65)} = 0.3196 - 0.0157 - 0.2905 = +0.0134$
> At $\beta = 0.88$: $F(0.88) = 0.3136 - 0.0157 - 0.3037 = -0.0058$
> Root by Newton-Raphson / Brent: $\beta = 0.8711$.
>
> **Part (b) Step 3. Liquid and vapor mole fractions:**
> $x_1 = \frac{0.50}{1 + 0.8711(1.40)} = 0.2253, \quad x_2 = \frac{0.30}{1 + 0.8711(-0.05)} = 0.3137, \quad x_3 = \frac{0.20}{1 + 0.8711(-0.65)} = 0.4611$ ($\sum x_i = 1.000$)
> $y_1 = 2.40(0.2253) = 0.5406, \quad y_2 = 0.95(0.3137) = 0.2980, \quad y_3 = 0.35(0.4611) = 0.1614$ ($\sum y_i = 1.000$)
>
> > [!success] Answer
> > (a) $P_{\text{bub}} = 65.39\ \text{kPa}$ and $y_1 = 0.5885$; (b) $\beta = 0.8711$, $\mathbf{x} = (0.2253, 0.3137, 0.4611)$, and $\mathbf{y} = (0.5406, 0.2980, 0.1614)$.

---

## 6. Self-checks

> [!question]- 1. Why does the Gibbs-Duhem equation forbid $\gamma_1$ and $\gamma_2$ from both increasing with $x_1$ at the same composition?
> > [!success]- Answer
> > At constant $T$ and $P$, Gibbs-Duhem requires $x_1\,d\ln\gamma_1 + x_2\,d\ln\gamma_2 = 0$, so $\frac{d\ln\gamma_2}{dx_1} = -\frac{x_1}{x_2}\frac{d\ln\gamma_1}{dx_1}$. Because $x_1/x_2 > 0$, the slopes must have opposite signs.

> [!question]- 2. In a subcritical Peng-Robinson calculation yielding three real $Z$ roots ($0.095$, $0.340$, $0.785$), how do you decide which phase is thermodynamically stable?
> > [!success]- Answer
> > Discard the middle root ($0.340$) immediately because $(\partial P/\partial \bar{v})_T > 0$ is mechanically unstable. Compute $\phi^L$ from $Z^L = 0.095$ and $\phi^V$ from $Z^V = 0.785$; the phase with the **lower fugacity** (lower $\phi$, since $P$ is the same) has the lower Gibbs energy and is the stable phase.

> [!question]- 3. When is Kay's rule from the gas-mixtures pack adequate, and when must you switch to a cubic EOS with $k_{ij}$?
> > [!success]- Answer
> > Kay's rule predicts gas-phase $Z_m$ within about $10\%$ for nonpolar or mildly dissimilar gases away from the two-phase dome. Switch to a cubic EOS with $k_{ij}$ for vapor-liquid phase splitting, compressed liquids, or polar/asymmetric pairs like $\text{CO}_2$-alkanes or sour gas.

> [!question]- 4. Why can the Wilson equation model strong positive or negative deviations in VLE yet never predict liquid-liquid phase splitting (LLE)?
> > [!success]- Answer
> > Mathematically, the Wilson expression for $\Delta G_{\text{mix}} / (R_u T) = \sum x_i \ln x_i - \sum x_i \ln(\sum_j x_j \Lambda_{ij})$ remains strictly convex with respect to composition for all parameter values, so it never develops the two-minima inflection required for two coexisting liquid phases.

> [!question]- 5. How does a positive deviation from Raoult's law ($\gamma_i > 1$) produce a minimum-boiling azeotrope on a $T$-$x$-$y$ diagram?
> > [!success]- Answer
> > Because $\gamma_i > 1$ raises $P_{\text{bub}} = \sum x_i \gamma_i P_i^{\text{sat}}$ above the ideal line, the $P$-$x$-$y$ diagram exhibits a pressure maximum at constant $T$. At constant $P$, a higher escaping tendency means the mixture boils at a lower temperature, so the mixture forms a minimum-boiling azeotrope where $x_i = y_i$.

> [!question]- 6. What happens if you apply the $\gamma$-$\phi$ method to a high-pressure methane-propane separator at $50\ ^\circ\text{C}$ and $5\ \text{MPa}$?
> > [!success]- Answer
> > Methane has $T_c = -82.6\ ^\circ\text{C} < 50\ ^\circ\text{C}$, so methane is supercritical and has no physical saturation pressure $P_1^{\text{sat}}$ at $50\ ^\circ\text{C}$. You must use the $\phi$-$\phi$ framework with a cubic EOS (or Henry's law for dilute dissolved gas).

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Cubic EOS Mixture Volume and $Z_m$
- **Spot it:** High-pressure gas or two-phase mixture given $T, P, \mathbf{y}, T_{c,i}, P_{c,i}, \omega_i$, and $k_{ij}$.
- **3-Minute Steps:**
  1. Compute $T_{R,i} = T/T_{c,i}$, $\kappa_i(\omega_i)$, $\alpha_i$, $a_i$, and $b_i$ for each component.
  2. Apply mixing rules: $a_{ij} = \sqrt{a_i a_j}(1 - k_{ij})$, $a_m = \sum_i \sum_j y_i y_j a_{ij}$, $b_m = \sum y_i b_i$.
  3. Compute $A = a_m P / (R_u T)^2$ and $B = b_m P / (R_u T)$, solve the cubic for $Z > B$ (largest root for vapor, smallest for liquid), and get $\bar{v} = Z R_u T / P$.
- **Traps & conventions:** Always convert $T$ to Kelvin and $P$ to Pa (with $R_u = 8.31446\ \text{J/mol}\cdot\text{K}$). Never forget the $2 y_1 y_2 a_{12}$ cross term in binary $a_m$.
- **Sanity check:** For $T_R \sim 1$ and $P_R \sim 1\text{–}2$, expect $Z \approx 0.3\text{–}0.7$; at low $P$, $Z \to 1 - A + B$.

### Pattern 2: Compressed Liquid Fugacity (Poynting)
- **Spot it:** Find liquid fugacity $f^L$ given $T$, high $P$, $P^{\text{sat}}(T)$, $v_f$, and $\phi^{\text{sat}}$.
- **3-Minute Steps:**
  1. Convert specific volume $v_f$ ($\text{m}^3/\text{kg}$) to molar volume $\bar{v}^L = M v_f$ ($\text{m}^3/\text{mol}$).
  2. Compute the dimensionless exponent $\theta = \bar{v}^L (P - P^{\text{sat}}) / (R_u T)$.
  3. Multiply: $f^L = \phi^{\text{sat}} P^{\text{sat}} e^\theta$, then $\phi^L = f^L / P$.
- **Traps & conventions:** Mixing up mass-based $v_f$ with molar $\bar{v}^L$ against $R_u$ creates a factor-of-$M$ error.
- **Sanity check:** For water at $10\ \text{MPa}$, the Poynting factor is close to $1.06$; liquid fugacity stays near $P^{\text{sat}}$, so $\phi^L \ll 1$.

### Pattern 3: Modified Raoult's Law Bubble Point / Dew Point
- **Spot it:** Low-to-moderate pressure polar binary mixture given $T$ (or $P$), liquid composition $x_1$, Antoine constants, and Margules/van Laar parameters.
- **3-Minute Steps:**
  1. Compute $P_i^{\text{sat}}(T)$ from the Antoine equation (check whether $\ln$ or $\log_{10}$ is used and check temperature units).
  2. Compute $\gamma_1, \gamma_2$ from the $g^E$ model at $x_1$.
  3. Bubble pressure: $P = x_1 \gamma_1 P_1^{\text{sat}} + x_2 \gamma_2 P_2^{\text{sat}}$, then $y_i = x_i \gamma_i P_i^{\text{sat}} / P$.
- **Traps & conventions:** Using $\log_{10}$ instead of $\ln$ on Antoine constants written for $\ln P^{\text{sat}}$, or forgetting that dew-point calculations require iterating $\gamma_i(\mathbf{x})$ because $\mathbf{x}$ is initially unknown.
- **Sanity check:** $P_{\text{bub}}$ must lie between $\min(\gamma_i P_i^{\text{sat}})$ and $\max(\gamma_i P_i^{\text{sat}})$, and $\sum y_i = 1$.

### Pattern 4: Rachford-Rice Isothermal Flash
- **Spot it:** Feed $\mathbf{z}$ and $K$-values $K_i$ given; find vapor fraction $\beta = V/F$ and phase compositions $\mathbf{x}, \mathbf{y}$.
- **3-Minute Steps:**
  1. Verify two-phase state: $\sum K_i z_i > 1$ and $\sum (z_i / K_i) > 1$.
  2. Evaluate $F(\beta) = \sum \frac{z_i(K_i - 1)}{1 + \beta(K_i - 1)}$ at two guesses in $(0, 1)$ and solve $F(\beta) = 0$.
  3. Compute $x_i = z_i / [1 + \beta(K_i - 1)]$ and $y_i = K_i x_i$.
- **Traps & conventions:** Solving Rachford-Rice when the feed is actually single-phase returns an unphysical $\beta < 0$ or $\beta > 1$.
- **Sanity check:** Both $\sum x_i = 1$ and $\sum y_i = 1$, and light components ($K_i > 1$) enrich in $y_i > z_i > x_i$.

---

## Appendix A. Formula sheet

### Partial molar properties and chemical potential

| Relation | Equation | Symbols and units |
|---|---|---|
| Partial molar property | $\bar{M}_i = \left(\dfrac{\partial (nM)}{\partial n_i}\right)_{T,P,n_{j\neq i}}$ | $M$: molar property; $n$: total moles |
| Euler summation | $M = \sum_{i=1}^{k} x_i \bar{M}_i$ | $x_i$: mole fraction |
| Gibbs-Duhem (const. $T, P$) | $\sum_{i=1}^{k} x_i\,d\bar{M}_i = 0$ | Consistency check on $\bar{M}_i$ or $\ln\gamma_i$ |
| Phase equilibrium criterion | $\mu_i^\alpha = \mu_i^\beta \iff \hat{f}_i^\alpha = \hat{f}_i^\beta$ | $\mu_i = \bar{G}_i$ (J/mol); $\hat{f}_i$: fugacity (Pa) |

### Peng-Robinson EOS and mixing rules

| Relation | Equation | Notes |
|---|---|---|
| PR pressure equation | $P = \dfrac{R_u T}{\bar{v} - b} - \dfrac{a(T)}{\bar{v}^2 + 2b\bar{v} - b^2}$ | $R_u = 8.31446\ \text{J/(mol}\cdot\text{K)}$ |
| Pure PR constants | $a_c = 0.45724\dfrac{R_u^2 T_c^2}{P_c},\quad b = 0.07780\dfrac{R_u T_c}{P_c}$ | $\alpha = [1 + \kappa(1 - \sqrt{T_R})]^2$ |
| PR slope parameter | $\kappa = 0.37464 + 1.54226\,\omega - 0.26992\,\omega^2$ | $\omega$: Pitzer acentric factor |
| vdW mixing rules | $a_m = \sum_i \sum_j y_i y_j \sqrt{a_i a_j}(1 - k_{ij}),\quad b_m = \sum_i y_i b_i$ | $k_{ij}$: binary interaction parameter |
| Cubic $Z$-polynomial | $Z^3 - (1-B)Z^2 + (A - 3B^2 - 2B)Z - (AB - B^2 - B^3) = 0$ | $A = \dfrac{a_m P}{(R_u T)^2},\quad B = \dfrac{b_m P}{R_u T}$ |

### Fugacity, activity and VLE

| Relation | Equation | Scope |
|---|---|---|
| Pure-liquid fugacity | $f_i^L(T,P) = \phi_i^{\text{sat}} P_i^{\text{sat}} \exp\!\left[\dfrac{\bar{v}_i^L(P - P_i^{\text{sat}})}{R_u T}\right]$ | Incompressible liquid ($\bar{v}_i^L$ const.) |
| Activity coefficient | $\hat{f}_i = x_i \gamma_i f_i^{\text{pure}}(T, P),\quad \dfrac{g^E}{R_u T} = \sum_i x_i \ln\gamma_i$ | $\gamma_i = 1$ for ideal solution |
| 2-param Margules | $\ln\gamma_1 = x_2^2[A_{12} + 2(A_{21}-A_{12})x_1]$ | Swap $1 \leftrightarrow 2$ for $\ln\gamma_2$ |
| Modified Raoult's law | $y_i P = x_i \gamma_i P_i^{\text{sat}}(T)$ | Low-to-moderate $P$ VLE |
| $\phi$-$\phi$ $K$-value | $K_i = \dfrac{y_i}{x_i} = \dfrac{\hat{\phi}_i^L(T, P, \mathbf{x})}{\hat{\phi}_i^V(T, P, \mathbf{y})}$ | High-pressure / supercritical VLE |
| Rachford-Rice flash | $\sum_{i=1}^{C} \dfrac{z_i(K_i - 1)}{1 + \beta(K_i - 1)} = 0$ | $0 < \beta = V/F < 1$ |

---

## Appendix B. Board traps

1. **Treating mixture volume or enthalpy as ideal-additive in liquids:** In real liquid blends like ethanol-water, $\bar{V}_i \neq V_i$ and $V^E \neq 0$; always check whether excess volume or enthalpy data apply.
2. **Evaluating cubic EOS equations with $T$ in $^\circ\text{C}$ or $P$ in kPa mismatched with $R_u$:** Every cubic EOS term ($T_R$, $A$, $B$) requires absolute Kelvin (or Rankine) and consistent pressure-volume units.
3. **Picking the middle root of a two-phase cubic EOS:** The middle root has $(\partial P/\partial \bar{v})_T > 0$ and is physically impossible; choose the smallest root $> B$ for liquid and largest root for vapor.
4. **Assuming $k_{ij} = 0$ for $\text{CO}_2$-hydrocarbon or polar-nonpolar pairs:** Setting $k_{12} = 0$ in $\text{CH}_4$-$\text{CO}_2$ at $10\ \text{MPa}$ underpredicts molar volume by nearly $9\%$ and distorts dew-point envelopes badly.
5. **Confusing the Lewis-Randall rule with Raoult's law:** Lewis-Randall ($\hat{f}_i = y_i f_i^{\text{pure}}$) applies to real-gas mixtures at moderate pressure; Raoult's law ($y_i P = x_i P_i^{\text{sat}}$) applies to ideal-liquid/ideal-gas VLE.
6. **Using mass specific volume $v_f$ ($\text{m}^3/\text{kg}$) with molar $R_u$ in the Poynting factor:** Always multiply $v_f$ by molar mass $M$ ($\text{kg/mol}$) to get $\bar{v}^L$ ($\text{m}^3/\text{mol}$) before dividing by $R_u T$.
7. **Using Wilson's equation to predict liquid-liquid phase splitting:** Wilson handles strongly non-ideal VLE well, but its $\Delta G_{\text{mix}}$ surface is always convex and cannot predict two liquid phases; use NRTL or UNIQUAC for LLE.
8. **Mixing up $\ln$ and $\log_{10}$ in Antoine equations:** Literature tables print Antoine constants either for $\ln P^{\text{sat}}$ or $\log_{10} P^{\text{sat}}$, and either in kPa, bar, or mmHg; verify the base and units before computing $P_i^{\text{sat}}$.
9. **Applying Modified Raoult's law above a component's critical temperature:** A supercritical gas has no saturation pressure $P_i^{\text{sat}}(T)$; use $\phi$-$\phi$ EOS modeling or Henry's law instead.
10. **Solving Rachford-Rice without running the bubble/dew bracket check:** If $\sum K_i z_i \le 1$ or $\sum (z_i / K_i) \le 1$, the mixture is single-phase and any root returned by an unbounded solver is meaningless.

---

## Appendix C. Source index

### Authoritative references

| Reference | Chapters / Sections used | Coverage in this pack |
|---|---|---|
| Smith, Van Ness, Abbott & Swihart, *Introduction to Chemical Engineering Thermodynamics*, 8th ed. (2018) | Ch. 3, 10, 11, 12, 13, 14 | Partial molar properties, Gibbs-Duhem, fugacity, $g^E$ models, VLE ($\gamma$-$\phi$, $\phi$-$\phi$), flash |
| Poling, Prausnitz & O'Connell, *The Properties of Gases and Liquids*, 5th ed. (2001) | Ch. 2, 4, 5, 8 | Acentric factor, generalized cubic EOS parameters, mixing rules, activity-model comparison |
| Peng & Robinson (1976), *Ind. Eng. Chem. Fundam.* 15(1): 59-64 | Full paper | PR constants ($\Omega_a, \Omega_b, \kappa$), mixture $\ln\hat{\phi}_i$ derivation |
| [[Thermodynamic Property Relations]] | §2, §6 | Gibbs free energy differential, departure functions $Z_h, Z_s$ |
| [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] | §3, §6 | Kay's rule, van der Waals mixing rules ($k_{ij} = 0$), departure bridge |

### Figure manifest

| File | Section | Data / Spec |
|---|---|---|
| `real-mixtures-01-partial-molar-volume.webp` | §1 | Ethanol-water partial molar volumes $\bar{V}_1, \bar{V}_2$ and negative $V^E$ at $25\ ^\circ\text{C}$ |
| `real-mixtures-02-pr-eos-roots.webp` | §2 | PR isotherms for $\text{CO}_2$ ($280\ \text{K}, 300\ \text{K}$) and $Z_m(P)$ of $30\%\ \text{CH}_4 + 70\%\ \text{CO}_2$ |
| `real-mixtures-03-fugacity-poynting.webp` | §3 | Pure $\text{CH}_4$ $\phi(P_R, T_R)$ from PR EOS and water Poynting curve at $100\ ^\circ\text{C}$ |
| `real-mixtures-04-activity-excess-gibbs.webp` | §4 | Ethanol-water 2-parameter Margules $\ln\gamma_i$, $g^E/(R_u T)$, and $\gamma_i$ |
| `real-mixtures-05-vle-azeotrope-flash.webp` | §5 | Ethanol-water $P$-$x$-$y$ at $70\ ^\circ\text{C}$ (azeotrope) and Rachford-Rice $F(\beta)$ root |
