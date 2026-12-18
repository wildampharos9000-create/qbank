---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Statistical thermodynamics and microscopic origins of entropy"
subtopic:
  - "Microstates, macrostates & multiplicity"
  - "Boltzmann & Gibbs entropy"
  - "Boltzmann distribution & partition functions"
  - "Statistical mechanics of ideal gases & solids"
semester: 2nd Year - 1st Semester
board-subject: PIPE
status: unread
concepts:
  - macrostates, microstates, and thermodynamic multiplicity
  - Boltzmann entropy relation and Stirling's approximation
  - Gibbs entropy and information-theoretic interpretation
  - microscopic origin of the Third Law and residual entropy
  - statistical definitions of temperature and pressure
  - canonical ensemble, Boltzmann factor, and partition function
  - equipartition theorem and quantum freeze-out of heat capacities
  - Maxwell-Boltzmann molecular speed distribution
  - Sackur-Tetrode equation and Gibbs paradox resolution
  - Einstein solid model and Dulong-Petit limit
sources:
  - "Çengel and Boles, Thermodynamics: An Engineering Approach, 8th ed. (2015), Ch. 7 (§7-4, pp. 344–347)"
  - "Borgnakke and Sonntag, Fundamentals of Thermodynamics, 9th ed. (2017), Ch. 16 (Statistical Thermodynamics)"
  - "Schroeder, An Introduction to Thermal Physics (2000), Ch. 2–3, 6–7"
  - "McQuarrie, Statistical Mechanics (2000), Ch. 3–6"
  - "NIST / BIPM SI Brochure, 9th ed. (CODATA 2018/2022 exact SI constants)"
tags:
  - statistical-thermodynamics
  - microscopic-entropy
  - thermodynamics-1
  - optional-reading
needs:
  - "[[Entropy]]"
  - "[[Probability & statistics]]"
---

# Statistical Thermodynamics and Microscopic Origins of Entropy (optional)

> [!abstract] Overview
> - **Section 1 (Macrostates, microstates, and thermodynamic probability):** how discrete molecular arrangements create macroscopic states, binomial and multinomial multiplicity $W$, sharpness of the equilibrium peak for large $N$, and Worked Examples 1–2.
> - **Section 2 (Boltzmann and Gibbs entropy, Stirling's approximation, and the Second Law):** why additivity forces $S = k_B \ln W$, Stirling's approximation, microscopic derivation of ideal-gas expansion entropy, Gibbs entropy $S = -k_B \sum p_i \ln p_i$, residual entropy at $0\ \text{K}$, and Worked Example 3.
> - **Section 3 (Statistical temperature, pressure, and the canonical ensemble):** maximizing $W_{\text{tot}}$ at thermal and mechanical equilibrium, deriving the Boltzmann factor and partition function $Z$, thermodynamic potentials from $\ln Z$, and Worked Example 4.
> - **Section 4 (Equipartition, Maxwell-Boltzmann speeds, and heat capacities):** quadratic degrees of freedom, monatomic vs. diatomic specific heats, vibrational freeze-out, characteristic molecular speeds ($v_{\text{mp}}, \bar{v}, v_{\text{rms}}$), and Worked Example 5.
> - **Section 5 (The Sackur-Tetrode equation and the Einstein solid):** translational partition function, thermal de Broglie wavelength $\Lambda$, indistinguishability and the Gibbs paradox, absolute molar entropy of a monatomic ideal gas, the Einstein solid, and Worked Example 6.
> - **Section 6, Solving Guide, and Appendices:** six folded self-checks, a 3-minute solving guide, formula sheet, ten traps, and source mapping.

**Sources.** Yunus A. Çengel and Michael A. Boles, *Thermodynamics: An Engineering Approach*, 8th ed. (McGraw-Hill, 2015), §7-4 (pp. 344–347), cited as *(Çengel Ch. 7, p. n)*; Claus Borgnakke and Richard E. Sonntag, *Fundamentals of Thermodynamics*, 9th ed. (Wiley, 2017), Chapter 16, cited as *(Borgnakke & Sonntag Ch. 16)*; Daniel V. Schroeder, *An Introduction to Thermal Physics* (Addison-Wesley, 2000), Chapters 2, 3, 6, and 7, cited as *(Schroeder Ch. n)*; Donald A. McQuarrie, *Statistical Mechanics* (University Science Books, 2000), Chapters 3–6, cited as *(McQuarrie Ch. n)*; NIST / BIPM SI Brochure, 9th ed. (CODATA 2018/2022 exact SI constants), cited as *(NIST CODATA)*.

**How to read this pack.** Sections 1 and 2 connect the counting rules of [[Probability & statistics]] directly to the Boltzmann entropy formula introduced in [[Entropy]]. Section 3 derives temperature, pressure, and the canonical partition function from multiplicity maximization. Sections 4 and 5 apply statistical mechanics to real engineering quantities: molecular speeds, temperature-dependent gas specific heats, absolute gas entropy, and solid heat capacity.

**Assumed background.** Macroscopic Clausius entropy, the $T\,ds$ Gibbs relations, the Boltzmann relation $S = k \ln W$, and the Third Law in [[Entropy]]; combinations, permutations with repetition, discrete probability mass functions, expected value, and continuous probability density functions in [[Probability & statistics]]; ideal-gas properties and variable specific heats in [[Equations of State; Ideal and Real Gases]].

---

## 1. Macrostates and Thermodynamic Multiplicity

### 1.1 Why macroscopic thermodynamics needs counting

Classical thermodynamics measures bulk properties such as pressure $P$, volume $V$, temperature $T$, and entropy $S$ without asking what individual molecules are doing. Yet a mole of gas contains $N_A = 6.02214076 \times 10^{23}$ molecules colliding roughly $10^9$ times per second. If you open a valve between a gas-filled tank and an evacuated tank, the gas expands to fill both tanks uniformly. Nothing in Newton's laws forbids every molecule from reversing its velocity and crowding back into the first tank, so why does that never happen in practice?

The answer is combinatorics, not a hidden force pushing molecules apart. Uniform density corresponds to an overwhelmingly larger number of microscopic arrangements than any lopsided density. Statistical thermodynamics replaces tracking $10^{23}$ trajectories with counting how many microscopic configurations produce each macroscopic state.

> [!info] Microstate and macrostate
> A **microstate** is a complete microscopic specification of a system: the exact position and momentum (or quantum state) of every particle at a given instant.
>
> A **macrostate** is a macroscopic condition specified only by bulk thermodynamic variables such as total energy $U$, volume $V$, and particle number $N$. Many distinct microstates typically correspond to the same macrostate.
>
> *(Schroeder Ch. 2; Borgnakke & Sonntag Ch. 16)*

> [!info] Thermodynamic probability (multiplicity)
> **Multiplicity** $W$ (also written $\Omega$) is the total number of distinct microstates consistent with a specified macrostate.
>
> Unlike ordinary mathematical probability (which lies between $0$ and $1$), $W$ is a positive integer ($W \ge 1$) that can reach values such as $10^{10^{23}}$ for macroscopic systems.
>
> *(Çengel Ch. 7, p. 344; Borgnakke & Sonntag Ch. 16)*

> [!tip] Quick fact
> The **fundamental postulate of statistical mechanics** states that an isolated system in thermodynamic equilibrium is equally likely to be found in any of its accessible microstates (each has probability $p_i = 1/W$). *(Schroeder Ch. 2)*

### 1.2 Counting microstates with binomial and multinomial coefficients

To see how multiplicity governs equilibrium, consider $N$ distinguishable gas molecules in a rigid, insulated box divided conceptually into a left half and a right half of equal volume. For each molecule, there are two choices: left ($L$) or right ($R$). The total number of microstates across all possible splits is $2^N$.

A macrostate is specified by $N_L$, the number of molecules in the left half (with $N_R = N - N_L$ in the right half). From [[Probability & statistics]], the number of ways to choose which $N_L$ molecules sit on the left is the binomial coefficient:

$$W(N_L) = \binom{N}{N_L} = \frac{N!}{N_L!\,(N - N_L)!}$$

When particles are distributed across $r$ distinct energy levels $\varepsilon_1, \varepsilon_2, \dots, \varepsilon_r$ with occupation numbers $N_1, N_2, \dots, N_r$ satisfying $\sum N_i = N$, the binomial formula generalizes to the multinomial coefficient (permutations with repeated elements in [[Probability & statistics]]):

$$W(N_1, N_2, \dots, N_r) = \frac{N!}{N_1!\,N_2!\,\cdots\,N_r!} = \frac{N!}{\prod_{i=1}^{r} N_i!}$$

If energy level $\varepsilon_i$ has degeneracy $g_i$ (meaning $g_i$ distinct quantum states share the same energy $\varepsilon_i$), each of the $N_i$ particles assigned to level $i$ can independently occupy any of those $g_i$ states, multiplying the count by $g_i^{N_i}$ for distinguishable particles:

$$W = N! \prod_{i=1}^{r} \frac{g_i^{N_i}}{N_i!}$$

![[stat-01-microstates-multiplicity.webp|480]]
*Normalized multiplicity $W / W_{\max}$ for a two-chamber gas as particle count increases from $N = 10$ to $N = 1000$. As $N$ grows, the equilibrium peak at $N_L / N = 0.5$ narrows sharply while fluctuations away from $50\%$ become negligible.*

> [!tip] Quick fact
> For $N$ particles split between two equal halves, the relative width of the equilibrium peak scales as $1/\sqrt{N}$. For $N = 10^{22}$ molecules, any deviation larger than $10^{-11}$ from a $50\text{--}50$ split has essentially zero probability. *(Schroeder Ch. 2)*

> [!example] Worked Example 1. Two-chamber multiplicity and unmixing probability
> An insulated container is divided conceptually into equal left and right halves. Compute the multiplicity and probability of: (a) an even split ($N_L = 3$) vs. all molecules on the left ($N_L = 6$) when $N = 6$; and (b) an even split ($N_L = 50$) vs. a $60\text{--}40$ split ($N_L = 60$) when $N = 100$.
>
> **Basis.** Equal a priori probability for all $2^N$ microstates; exact binomial coefficients.
>
> **Step 1 (Case a: $N = 6$).**
> Total microstates: $W_{\text{tot}} = 2^6 = 64$
> Even split ($N_L = 3$): $W(6, 3) = \frac{6!}{3!\,3!} = \frac{720}{6 \times 6} = 20$
> Probability: $P(N_L = 3) = \frac{20}{64} = 0.3125$ ($31.25\%$)
> All on left ($N_L = 6$): $W(6, 6) = \frac{6!}{6!\,0!} = 1$
> Probability: $P(N_L = 6) = \frac{1}{64} = 0.015625$ ($1.56\%$)
>
> **Step 2 (Case b: $N = 100$).**
> Total microstates: $W_{\text{tot}} = 2^{100} \approx 1.2677 \times 10^{30}$
> Even split ($N_L = 50$): $W(100, 50) = \frac{100!}{50!\,50!} \approx 1.0089 \times 10^{29}$, which corresponds to $P(N_L = 50) = 0.0796$ ($7.96\%$)
> Lopsided split ($N_L = 60$): $W(100, 60) = \frac{100!}{60!\,40!} \approx 1.3746 \times 10^{28}$, which corresponds to $P(N_L = 60) = 0.0108$ ($1.08\%$)
> Ratio of multiplicities: $\frac{W(100, 60)}{W(100, 50)} = 0.1362$
>
> > [!success] Answer
> > For $N = 6$, the even split occurs $31.25\%$ of the time and full unmixing occurs $1.56\%$ of the time. For $N = 100$, a $60\text{--}40$ split is already $7.34$ times less likely than a $50\text{--}50$ split ($P = 1.08\%$ vs. $7.96\%$).

> [!example] Worked Example 2. Multinomial energy distribution in a 4-particle system
> Four distinguishable particles ($N = 4$) share $U = 4\varepsilon$ units of energy across non-degenerate levels $0, \varepsilon, 2\varepsilon, 3\varepsilon, 4\varepsilon$. List every allowed macrostate $(N_0, N_1, N_2, N_3, N_4)$, compute its multiplicity $W$, and identify the most probable macrostate.
>
> **Basis.** Constraints $\sum N_i = 4$ and $\sum i\,N_i = 4$; non-degenerate levels ($g_i = 1$).
>
> **Step 1 (Enumerate macrostates and compute $W = 4! / \prod N_i!$).**
> - Macrostate A $(2, 1, 0, 1, 0)$: $W_A = \frac{4!}{2!\,1!\,1!} = \frac{24}{2} = 12$
> - Macrostate B $(1, 2, 1, 0, 0)$: $W_B = \frac{4!}{1!\,2!\,1!} = \frac{24}{2} = 12$
> - Macrostate C $(2, 0, 2, 0, 0)$: $W_C = \frac{4!}{2!\,2!} = \frac{24}{4} = 6$
> - Macrostate D $(3, 0, 0, 0, 1)$: $W_D = \frac{4!}{3!\,1!} = \frac{24}{6} = 4$
> - Macrostate E $(0, 4, 0, 0, 0)$: $W_E = \frac{4!}{4!} = 1$
>
> **Step 2 (Total microstates check).**
> $W_{\text{tot}} = 12 + 12 + 6 + 4 + 1 = 35$, which matches the stars-and-bars formula $\binom{4 + 4 - 1}{4} = \binom{7}{4} = 35$.
>
> > [!success] Answer
> > Total microstates $W_{\text{tot}} = 35$. Macrostates $(2, 1, 0, 1, 0)$ and $(1, 2, 1, 0, 0)$ tie as the most probable macrostates, each with $W = 12$ ($34.3\%$ probability each).

---

## 2. Boltzmann and Gibbs Entropy

### 2.1 Why additivity forces the logarithm

In [[Entropy]], entropy $S$ was defined macroscopically by $dS = (\delta Q / T)_{\text{int rev}}$ and noted as an extensive property: if two independent systems $A$ and $B$ are combined, their total entropy is the sum $S_{AB} = S_A + S_B$.

Microscopically, however, every microstate of $A$ can pair with every microstate of $B$, so the combined multiplicity is the product:

$$W_{AB} = W_A \cdot W_B$$

The only continuous increasing function $S(W)$ that turns multiplication into addition ($S(W_A W_B) = S(W_A) + S(W_B)$) is the logarithm. Scaling by a constant $k_B$ to match macroscopic units of $\text{J/K}$ gives the **Boltzmann entropy relation** *(Çengel Ch. 7, p. 344; Schroeder Ch. 2)*:

$$S = k_B \ln W$$

> [!info] Boltzmann constant and Boltzmann entropy
> The **Boltzmann constant** $k_B$ (written simply as $k$ in [[Entropy]]) links microscopic energy to absolute temperature. Since the 2019 SI redefinition, $k_B$ is an exact defined constant:
>
> $$k_B = 1.380649 \times 10^{-23}\ \text{J/K} \qquad \text{(exact, NIST CODATA)}$$
>
> Multiplying by Avogadro's constant $N_A = 6.02214076 \times 10^{23}\ \text{mol}^{-1}$ yields the universal gas constant $R_u = N_A k_B = 8.314463\ \text{J/(mol}\cdot\text{K)}$.
>
> *(NIST CODATA; Çengel Ch. 7, p. 344)*

> [!note] Notation check: $k_B$ vs. $k$
> In [[Entropy]] (§3.1), Boltzmann's constant is written $k$ following Çengel's chapter notation. In engineering thermodynamics, $k = c_p / c_v$ also denotes the specific heat ratio. This pack writes $k_B$ for the Boltzmann constant and reserves $k$ for $c_p / c_v$ whenever both appear together.

### 2.2 Stirling's approximation and the Second Law

Evaluating $\ln W$ for $N \sim 10^{23}$ requires taking logarithms of factorials far beyond any calculator's range. **Stirling's approximation** converts $\ln(N!)$ into an elementary expression *(Schroeder Ch. 2; McQuarrie Ch. 1)*:

$$\ln(N!) \approx N \ln N - N + \frac{1}{2}\ln(2\pi N) \approx N \ln N - N \quad (N \gg 1)$$

For $N \ge 90$, the two-term form $N \ln N - N$ is accurate to better than $1\%$, and for $N \sim 10^{23}$ the omitted $\frac{1}{2}\ln(2\pi N)$ term is roughly $27$ compared to $5 \times 10^{24}$, an error below $10^{-21}$.

![[stat-02-stirling-and-entropy.webp|480]]
*Left: exact $\ln(N!)$ compared with the two-term Stirling approximation $N \ln N - N$. Right: relative percentage error drops below $1\%$ near $N = 90$ and vanishes for macroscopic particle counts.*

Because an isolated system evolves from low-multiplicity constraints toward the overwhelmingly dominant equilibrium macrostate, $\Delta W \ge 0$ on average, which immediately explains the **Increase of Entropy Principle** ($\Delta S_{\text{isolated}} \ge 0$) from [[Entropy]] as a statistical law rather than an absolute mechanical prohibition.

To verify that $S = k_B \ln W$ matches classical thermodynamics numerically, consider the free expansion of $N$ ideal-gas molecules from volume $V_1$ to $V_2$ at constant energy. Each molecule's available spatial cells increase by the factor $V_2 / V_1$, so the total spatial multiplicity multiplies by $(V_2 / V_1)^N$:

$$\Delta S = k_B \ln\left(\frac{W_2}{W_1}\right) = k_B \ln\left[\left(\frac{V_2}{V_1}\right)^N\right] = N k_B \ln\left(\frac{V_2}{V_1}\right) = n R_u \ln\left(\frac{V_2}{V_1}\right)$$

This matches the classical ideal-gas relation $\Delta s = R \ln(v_2 / v_1)$ at constant temperature from [[Entropy]] (§4.2) with zero adjustable parameters.

### 2.3 Gibbs entropy and residual entropy at $0\ \text{K}$

When microstates do not share equal probability (for example, a system exchanging heat with a thermal reservoir), Boltzmann's $k_B \ln W$ generalizes to the **Gibbs entropy formula** *(Çengel Ch. 7, p. 344; McQuarrie Ch. 3)*:

$$S = -k_B \sum_{i} p_i \ln p_i$$

where $p_i$ is the probability of microstate $i$ and $\sum_i p_i = 1$. If all $W$ accessible microstates are equally likely ($p_i = 1/W$), the sum reduces directly to $S = -k_B \sum_{i=1}^{W} \frac{1}{W}\ln\left(\frac{1}{W}\right) = k_B \ln W$. This same functional form $- \sum p_i \ln p_i$ measures missing microscopic information (Shannon entropy when scaled by $\ln 2$ into bits).

The Boltzmann relation also explains the **Third Law of Thermodynamics** and its exceptions noted in [[Entropy]] (§3.2). A pure, defect-free crystal at $T \to 0\ \text{K}$ settles into a single non-degenerate ground microstate ($W = 1$), so $S = k_B \ln 1 = 0$. By contrast, asymmetric molecules such as carbon monoxide ($\text{CO}$) can freeze into a crystal lattice in either of two nearly equal-energy orientations ($\text{CO}$ or $\text{OC}$). Each molecule retains $2$ frozen choices, giving $W = 2^{N_A}$ per mole and a measurable **residual molar entropy**:

$$\bar{s}_{\text{res}} = k_B \ln(2^{N_A}) = N_A k_B \ln 2 = R_u \ln 2 \approx 5.76\ \text{J/(mol}\cdot\text{K)}$$

> [!tip] Quick fact
> Residual entropy arises whenever a substance fails to reach a unique ground state ($W > 1$) as $T \to 0\ \text{K}$, such as glassy amorphous solids or orientationally disordered crystals ($\text{CO}$, $\text{H}_2\text{O}$ ice). *(Çengel Ch. 7, p. 345; Schroeder Ch. 3)*

> [!example] Worked Example 3. Free expansion entropy and residual entropy of $\text{CO}$
> (a) Compute the entropy change when $2.00\ \text{mol}$ of $\text{N}_2$ gas expands freely into a vacuum from $V_1 = 10.0\ \text{L}$ to $V_2 = 40.0\ \text{L}$ inside a rigid, insulated vessel. (b) Compute the theoretical residual molar entropy of a $\text{CO}$ crystal with $2$ equally likely molecular orientations per site.
>
> **Basis.** Ideal-gas microscopic volume scaling $\Delta S = n R_u \ln(V_2/V_1)$; $R_u = 8.314463\ \text{J/(mol}\cdot\text{K)}$.
>
> **Step 1 (Part a: Free expansion of $\text{N}_2$).**
> $\Delta S = n R_u \ln\left(\frac{V_2}{V_1}\right)$
> $\Delta S = (2.00\ \text{mol})\left(8.314463\ \frac{\text{J}}{\text{mol}\cdot\text{K}}\right)\ln\left(\frac{40.0\ \text{L}}{10.0\ \text{L}}\right)$
> $\Delta S = 16.6289 \times \ln(4) = 23.053\ \text{J/K}$
>
> **Step 2 (Part b: Residual entropy of $\text{CO}$).**
> $\bar{s}_{\text{res}} = R_u \ln 2$
> $\bar{s}_{\text{res}} = \left(8.314463\ \frac{\text{J}}{\text{mol}\cdot\text{K}}\right)(0.693147) = 5.763\ \text{J/(mol}\cdot\text{K)}$
>
> > [!success] Answer
> > (a) $\Delta S = 23.05\ \text{J/K}$; (b) $\bar{s}_{\text{res}} = 5.76\ \text{J/(mol}\cdot\text{K)}$.

---

## 3. Statistical Temperature and the Canonical Ensemble

### 3.1 Deriving temperature and pressure from multiplicity

Consider two subsystems $A$ and $B$ in thermal contact, able to exchange energy while their total energy $U_{\text{tot}} = U_A + U_B$ and individual volumes $V_A, V_B$ stay fixed. The combined multiplicity is $W_{\text{tot}}(U_A) = W_A(U_A)\,W_B(U_{\text{tot}} - U_A)$. At equilibrium, $W_{\text{tot}}$ (and therefore $S_{\text{tot}} = S_A + S_B$) reaches its maximum when its derivative with respect to $U_A$ vanishes:

$$\frac{\partial S_{\text{tot}}}{\partial U_A} = \frac{\partial S_A}{\partial U_A} + \frac{\partial S_B}{\partial U_B}\frac{dU_B}{dU_A} = \left(\frac{\partial S_A}{\partial U_A}\right)_{V,N} - \left(\frac{\partial S_B}{\partial U_B}\right)_{V,N} = 0$$

At thermal equilibrium, the temperatures $T_A$ and $T_B$ must be equal. Comparing with the First $T\,ds$ relation $dU = T\,dS - P\,dV$ from [[Entropy]] (§3.3) identifies the **statistical definition of temperature** and **pressure** *(Schroeder Ch. 3; Borgnakke & Sonntag Ch. 16)*:

$$\frac{1}{T} = \left(\frac{\partial S}{\partial U}\right)_{V,N} \qquad \text{and} \qquad \frac{P}{T} = \left(\frac{\partial S}{\partial V}\right)_{U,N}$$

> [!tip] Quick fact
> Temperature is not "average molecular kinetic energy" in general; fundamentally, $1/T = (\partial S/\partial U)_{V,N}$ measures how rapidly a system's entropy grows when energy is added. Heat flows from high $T$ (small $\partial S/\partial U$) to low $T$ (large $\partial S/\partial U$) because that transfer increases total entropy. *(Schroeder Ch. 3)*

### 3.2 The Boltzmann factor and canonical partition function

Most engineering systems are not isolated; they sit in contact with a large thermal reservoir at fixed temperature $T$ (the **canonical ensemble**). Let a small system occupy a specific microstate $i$ with energy $\varepsilon_i$, while the reservoir holds the remaining energy $U_R = U_{\text{tot}} - \varepsilon_i$. Because the system is locked into one microstate ($W_{\text{sys}} = 1$), the probability $p_i$ of that microstate is proportional to the reservoir's multiplicity $W_R(U_{\text{tot}} - \varepsilon_i) = \exp(S_R / k_B)$.

Expanding $S_R(U_{\text{tot}} - \varepsilon_i)$ to first order around $U_{\text{tot}}$ (valid since $\varepsilon_i \ll U_{\text{tot}}$) and using $\partial S_R / \partial U_R = 1/T$ gives:

$$S_R(U_{\text{tot}} - \varepsilon_i) \approx S_R(U_{\text{tot}}) - \frac{\varepsilon_i}{T} \qquad \implies \qquad p_i \propto e^{-\varepsilon_i / (k_B T)}$$

Normalizing across all microstates defines the **Boltzmann distribution** and the **partition function** $Z$ *(Schroeder Ch. 6; McQuarrie Ch. 3)*:

$$p_i = \frac{g_i\,e^{-\beta \varepsilon_i}}{Z}, \qquad Z = \sum_{\text{levels } i} g_i\,e^{-\beta \varepsilon_i}, \qquad \beta = \frac{1}{k_B T}$$

where $g_i$ is the degeneracy of energy level $\varepsilon_i$.

![[stat-03-boltzmann-distribution.webp|480]]
*Boltzmann occupation probabilities $p_i$ across uniformly spaced non-degenerate energy levels ($\Delta\varepsilon / k_B = 100\ \text{K}$) at three temperatures. Cold systems cluster in the ground state; heating flattens the distribution across higher levels.*

> [!info] Partition function $Z$
> The **canonical partition function** $Z = \sum_i e^{-\beta \varepsilon_i}$ (summed over microstates) is the normalizing denominator of the Boltzmann distribution and is the generating function for all equilibrium thermodynamic properties:
>
> $$U = -\frac{\partial \ln Z}{\partial \beta} = k_B T^2 \left(\frac{\partial \ln Z}{\partial T}\right)_{V,N}, \qquad F = U - TS = -k_B T \ln Z, \qquad S = k_B \ln Z + \frac{U}{T}$$
>
> *(Schroeder Ch. 6; McQuarrie Ch. 3)*

> [!example] Worked Example 4. Two-level system thermodynamics
> One mole of independent, distinguishable two-level subsystems has ground-state energy $\varepsilon_0 = 0$ and excited-state energy $\varepsilon_1$ with characteristic temperature $\Theta = \varepsilon_1 / k_B = 100\ \text{K}$ ($g_0 = g_1 = 1$). Compute the single-particle partition function $z_1$, occupation probabilities $p_0, p_1$, molar internal energy $\bar{u}$, molar entropy $\bar{s}$, and molar constant-volume heat capacity $\bar{c}_v$ at $T = 50\ \text{K}$ and $T = 200\ \text{K}$.
>
> **Basis.** Canonical two-level formulas: $z_1 = 1 + e^{-\Theta/T}$, $\bar{u} = R_u \Theta p_1$, $\bar{s} = R_u [\ln z_1 + (\Theta/T)p_1]$, $\bar{c}_v = R_u (\Theta/T)^2 e^{-\Theta/T} / z_1^2$; $R_u = 8.314463\ \text{J/(mol}\cdot\text{K)}$.
>
> **Step 1 (At $T = 50\ \text{K}$, $\Theta/T = 100/50 = 2.00$).**
> $z_1 = 1 + e^{-2.00} = 1 + 0.13534 = 1.13534$
> $p_0 = \frac{1}{1.13534} = 0.8808$, $p_1 = \frac{0.13534}{1.13534} = 0.1192$
> $\bar{u} = (8.314463)(100)(0.1192) = 99.11\ \text{J/mol}$
> $\bar{s} = 8.314463\,[\ln(1.13534) + 2.00(0.1192)] = 8.314463\,(0.12693 + 0.23841) = 3.038\ \text{J/(mol}\cdot\text{K)}$
> $\bar{c}_v = 8.314463 \times \frac{(2.00)^2(0.13534)}{(1.13534)^2} = 3.492\ \text{J/(mol}\cdot\text{K)}$
>
> **Step 2 (At $T = 200\ \text{K}$, $\Theta/T = 100/200 = 0.50$).**
> $z_1 = 1 + e^{-0.50} = 1 + 0.60653 = 1.60653$
> $p_0 = \frac{1}{1.60653} = 0.6225$, $p_1 = \frac{0.60653}{1.60653} = 0.3775$
> $\bar{u} = (8.314463)(100)(0.3775) = 313.90\ \text{J/mol}$
> $\bar{s} = 8.314463\,[\ln(1.60653) + 0.50(0.3775)] = 8.314463\,(0.47408 + 0.18877) = 5.511\ \text{J/(mol}\cdot\text{K)}$
> $\bar{c}_v = 8.314463 \times \frac{(0.50)^2(0.60653)}{(1.60653)^2} = 0.488\ \text{J/(mol}\cdot\text{K)}$
>
> > [!success] Answer
> > At $50\ \text{K}$: $z_1 = 1.135$, $p_1 = 0.1192$, $\bar{u} = 99.11\ \text{J/mol}$, $\bar{s} = 3.038\ \text{J/(mol}\cdot\text{K)}$, $\bar{c}_v = 3.492\ \text{J/(mol}\cdot\text{K)}$.
> > At $200\ \text{K}$: $z_1 = 1.607$, $p_1 = 0.3775$, $\bar{u} = 313.90\ \text{J/mol}$, $\bar{s} = 5.511\ \text{J/(mol}\cdot\text{K)}$, $\bar{c}_v = 0.488\ \text{J/(mol}\cdot\text{K)}$ (note that $\bar{c}_v$ drops at high $T$ once both levels approach $50\%$ occupation, a behavior called the Schottky anomaly).

---

## 4. Equipartition and Molecular Speeds

### 4.1 Equipartition theorem and quantum freeze-out

When an energy term is quadratic in a continuous coordinate or momentum (such as $\frac{1}{2}mv_x^2$, $\frac{1}{2}I\omega_x^2$, or $\frac{1}{2}\kappa x^2$) and the thermal energy $k_B T$ is much larger than the quantum spacing, integrating the Boltzmann factor yields the **equipartition theorem**: every active quadratic degree of freedom contributes $\frac{1}{2} k_B T$ to the average energy per molecule ($\frac{1}{2} R_u T$ per mole).

If a molecule has $f$ active quadratic degrees of freedom, its molar internal energy and constant-volume specific heat are *(Schroeder Ch. 1, Ch. 6; Borgnakke & Sonntag Ch. 16)*:

$$\bar{u} = \frac{f}{2} R_u T, \qquad \bar{c}_v = \frac{f}{2} R_u, \qquad \bar{c}_p = \bar{c}_v + R_u = \left(\frac{f}{2} + 1\right) R_u, \qquad k = \frac{\bar{c}_p}{\bar{c}_v} = 1 + \frac{2}{f}$$

This predicts the exact specific heat ratios used throughout engineering thermodynamics:
- **Monatomic gas ($\text{He}, \text{Ar}$):** $3$ translational modes ($f = 3$) give $\bar{c}_v = \frac{3}{2}R_u$ and $k = 5/3 \approx 1.667$.
- **Linear diatomic gas at room temperature ($\text{N}_2, \text{O}_2$, air):** $3$ translational + $2$ rotational modes ($f = 5$) give $\bar{c}_v = \frac{5}{2}R_u$ and $k = 7/5 = 1.400$.
- **High-temperature diatomic gas:** vibration adds $2$ quadratic modes (kinetic and potential), so $f$ approaches $7$ ($\bar{c}_v = \frac{7}{2}R_u$, $k = 9/7 \approx 1.286$) when $T \gg \Theta_{\text{vib}}$.

Why does vibration stay inactive at $300\ \text{K}$? Quantum harmonic oscillator energy levels are spaced by $\Delta\varepsilon = h\nu = k_B \Theta_{\text{vib}}$. For $\text{N}_2$, $\Theta_{\text{vib}} = 3374\ \text{K}$. At $300\ \text{K}$, $k_B T \ll k_B \Theta_{\text{vib}}$, so the Boltzmann factor $e^{-\Theta_{\text{vib}}/T} \approx 1.3 \times 10^{-5}$ freezes molecules into the vibrational ground state. Summing the quantum harmonic oscillator partition function $z_{\text{vib}} = (1 - e^{-\Theta_{\text{vib}}/T})^{-1}$ gives the exact **quantum vibrational heat capacity**:

$$\bar{c}_{v,\text{vib}} = R_u \left(\frac{\Theta_{\text{vib}}}{T}\right)^2 \frac{e^{\Theta_{\text{vib}}/T}}{\left(e^{\Theta_{\text{vib}}/T} - 1\right)^2}$$

This formula explains why Table A-17 and Table A-2 in [[Entropy]] and [[Equations of State; Ideal and Real Gases]] show $c_v$ and $c_p$ of air rising smoothly above $400\ \text{K}$ while $k$ falls below $1.40$.

### 4.2 Maxwell-Boltzmann molecular speed distribution

Applying the Boltzmann factor to the 3D translational kinetic energy $\frac{1}{2}m(v_x^2 + v_y^2 + v_z^2)$ and integrating over all directions in velocity space produces the continuous **Maxwell-Boltzmann speed PDF** *(Schroeder Ch. 6; Borgnakke & Sonntag Ch. 16)*:

$$f(v) = 4\pi \left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2 \exp\left(-\frac{mv^2}{2 k_B T}\right), \qquad v \ge 0$$

Using the continuous expectation rules from [[Probability & statistics]], this skewed distribution yields three distinct characteristic speeds:

$$v_{\text{mp}} = \sqrt{\frac{2 k_B T}{m}} = \sqrt{\frac{2 R_u T}{M}}, \qquad \bar{v} = \sqrt{\frac{8 k_B T}{\pi m}} = \sqrt{\frac{8 R_u T}{\pi M}}, \qquad v_{\text{rms}} = \sqrt{\frac{3 k_B T}{m}} = \sqrt{\frac{3 R_u T}{M}}$$

Because of the long high-speed tail, $v_{\text{mp}} < \bar{v} < v_{\text{rms}}$ in the fixed ratio $1 : 1.128 : 1.225$.

![[stat-04-maxwell-boltzmann-cv.webp|480]]
*Left: Maxwell-Boltzmann speed distribution for $\text{N}_2$ at $300\ \text{K}$ and $1000\ \text{K}$, showing the ordering $v_{\text{mp}} < \bar{v} < v_{\text{rms}}$ and broader high-speed tail at higher $T$. Right: molar $\bar{c}_v / R_u$ rising in plateaus as rotational and vibrational quantum modes unfreeze.*

> [!tip] Quick fact
> The RMS speed $v_{\text{rms}} = \sqrt{3 R_u T / M}$ is directly tied to ideal-gas pressure via $P = \frac{1}{3}\rho v_{\text{rms}}^2$, and is slightly higher than the speed of sound $c = \sqrt{k R_u T / M}$ because $k \le 5/3 < 3$. *(Schroeder Ch. 1, Ch. 6)*

> [!example] Worked Example 5. Molecular speeds and high-temperature specific heat of $\text{N}_2$
> For nitrogen gas ($\text{N}_2$, molar mass $M = 28.0134\ \text{g/mol}$, vibrational temperature $\Theta_{\text{vib}} = 3374\ \text{K}$): (a) compute $v_{\text{mp}}$, $\bar{v}$, and $v_{\text{rms}}$ at $T = 300\ \text{K}$; (b) compute $\bar{c}_{v,\text{vib}}$, total $\bar{c}_v$, and the specific heat ratio $k$ at $T = 1500\ \text{K}$ assuming fully active translation and rotation ($\bar{c}_{v,\text{tr+rot}} = \frac{5}{2}R_u$).
>
> **Basis.** $M = 0.0280134\ \text{kg/mol}$, $R_u = 8.314463\ \text{J/(mol}\cdot\text{K)}$; rigid-rotor + harmonic oscillator model.
>
> **Step 1 (Part a: Characteristic speeds at $300\ \text{K}$).**
> $\frac{R_u T}{M} = \frac{(8.314463)(300)}{0.0280134} = 8.9041 \times 10^4\ \text{m}^2/\text{s}^2$
> $v_{\text{mp}} = \sqrt{2(8.9041 \times 10^4)} = 422.00\ \text{m/s}$
> $\bar{v} = \sqrt{\frac{8}{\pi}(8.9041 \times 10^4)} = 476.17\ \text{m/s}$
> $v_{\text{rms}} = \sqrt{3(8.9041 \times 10^4)} = 516.84\ \text{m/s}$
>
> **Step 2 (Part b: Vibrational contribution at $1500\ \text{K}$).**
> $x_v = \frac{\Theta_{\text{vib}}}{T} = \frac{3374}{1500} = 2.2493$
> $e^{x_v} = e^{2.2493} = 9.4814$
> $\bar{c}_{v,\text{vib}} = 8.314463 \times \frac{(2.2493)^2 (9.4814)}{(9.4814 - 1)^2} = 8.314463 \times 0.6669 = 5.545\ \text{J/(mol}\cdot\text{K)}$
> $\bar{c}_v = \frac{5}{2}(8.314463) + 5.545 = 20.786 + 5.545 = 26.331\ \text{J/(mol}\cdot\text{K)}$
> $k = \frac{\bar{c}_v + R_u}{\bar{c}_v} = \frac{26.331 + 8.314}{26.331} = 1.3158$
>
> > [!success] Answer
> > (a) At $300\ \text{K}$: $v_{\text{mp}} = 422.0\ \text{m/s}$, $\bar{v} = 476.2\ \text{m/s}$, $v_{\text{rms}} = 516.8\ \text{m/s}$.
> > (b) At $1500\ \text{K}$: $\bar{c}_{v,\text{vib}} = 5.545\ \text{J/(mol}\cdot\text{K)}$, $\bar{c}_v = 26.33\ \text{J/(mol}\cdot\text{K)}$, $k = 1.316$.

---

## 5. The Sackur-Tetrode equation and the Einstein solid

### 5.1 Translational Partition Function and the Gibbs Paradox

For a single monatomic gas molecule of mass $m$ in a container of volume $V$, solving the particle-in-a-box quantum energy levels and summing over states gives the **translational partition function** *(Schroeder Ch. 6; McQuarrie Ch. 5)*:

$$q_{\text{trans}} = \frac{V}{\Lambda^3}, \qquad \Lambda = \frac{h}{\sqrt{2\pi m k_B T}}$$

Here $h = 6.62607015 \times 10^{-34}\ \text{J}\cdot\text{s}$ is Planck's constant and $\Lambda$ is the **thermal de Broglie wavelength**. The ratio $V / \Lambda^3$ counts how many quantum de Broglie cubes fit inside the container. Classical ideal-gas behavior holds whenever the gas is dilute enough that $V / N \gg \Lambda^3$ (typically $v / \Lambda^3 \sim 10^5 \text{ to } 10^7$ at ambient conditions).

If we wrote the $N$-particle partition function naively as $Z = q_{\text{trans}}^N$, the resulting entropy would fail to be extensive: removing a partition between two identical gases at the same $T$ and $P$ would falsely predict a positive entropy of mixing (the **Gibbs paradox**). Because identical gas molecules are quantum-mechanically indistinguishable, we must divide by $N!$ to avoid overcounting permutations of identical particles:

$$Z = \frac{q_{\text{trans}}^N}{N!}$$

With the $1/N!$ correction, mixing two identical gases yields $\Delta S_{\text{mix}} = 0$, whereas mixing two *distinct* ideal gases at constant $T$ and $P$ yields the classical **entropy of mixing**:

$$\Delta S_{\text{mix}} = -n R_u \sum_i x_i \ln x_i > 0$$

where $x_i = n_i / n$ is the mole fraction of component $i$.

### 5.2 The Sackur-Tetrode equation

Substituting $Z = (V / \Lambda^3)^N / N!$ into $S = k_B \ln Z + U/T$ with $U = \frac{3}{2} N k_B T$ and Stirling's approximation $\ln N! \approx N \ln N - N$ gives the **Sackur-Tetrode equation** for the absolute entropy of a monatomic ideal gas *(Schroeder Ch. 2, Ch. 6; McQuarrie Ch. 5)*:

$$S = N k_B \left[ \ln\left(\frac{V}{N \Lambda^3}\right) + \frac{5}{2} \right]$$

In molar form, using the ideal-gas relation $V_m / N_A = k_B T / P$:

$$\bar{s} = R_u \left[ \ln\left(\frac{k_B T}{P \Lambda^3}\right) + \frac{5}{2} \right]$$

This equation predicts absolute standard molar entropies of noble gases ($\text{He}, \text{Ne}, \text{Ar}, \text{Kr}$) directly from fundamental constants ($h, k_B, m$), which matches calorimetric Third-Law measurements without empirical entropy tables.

> [!tip] Quick fact
> The $\frac{5}{2}$ inside the Sackur-Tetrode equation is the sum of $\frac{3}{2}$ from translational kinetic energy ($U / (N k_B T)$) and $1$ from Stirling's approximation to $\ln(N!)$. *(Schroeder Ch. 2; McQuarrie Ch. 5)*

### 5.3 The Einstein solid and the Dulong-Petit limit

To model a crystalline solid, Einstein treated $N$ atoms on a lattice as $3N$ independent 3D quantum harmonic oscillators, all vibrating at a single characteristic frequency $\nu$ with Einstein temperature $\Theta_E = h\nu / k_B$. Summing the geometric series for one oscillator gives $z_{\text{osc}} = e^{-\Theta_E / (2T)} / (1 - e^{-\Theta_E / T})$, which yields the **Einstein molar heat capacity** *(Schroeder Ch. 3, Ch. 7)*:

$$\bar{c}_v = 3 R_u \left(\frac{\Theta_E}{T}\right)^2 \frac{e^{\Theta_E / T}}{\left(e^{\Theta_E / T} - 1\right)^2}$$

- **High-temperature limit ($T \gg \Theta_E$):** Expanding the exponentials gives $\bar{c}_v \to 3 R_u \approx 24.94\ \text{J/(mol}\cdot\text{K)}$, which recovers the empirical **Dulong-Petit law** for metals and simple crystals.
- **Low-temperature limit ($T \ll \Theta_E$):** $\bar{c}_v \to 3 R_u (\Theta_E/T)^2 e^{-\Theta_E/T} \to 0$, which explains why solid specific heats vanish as $T \to 0\ \text{K}$ (later refined by Debye's $T^3$ acoustic-phonon model).

![[stat-05-einstein-solid.webp|480]]
*Einstein solid normalized molar heat capacity $\bar{c}_v / (3 R_u)$ versus reduced temperature $T / \Theta_E$, showing exponential freeze-out near $0\ \text{K}$ and convergence to the Dulong-Petit limit at high $T$.*

> [!example] Worked Example 6. Standard molar entropy of Argon via Sackur-Tetrode
> Calculate the absolute molar entropy $\bar{s}^\circ$ of Argon gas ($\text{Ar}$, $M = 39.948\ \text{g/mol}$) at standard IUPAC conditions $T = 298.15\ \text{K}$ and $P = 1.000\ \text{bar} = 10^5\ \text{Pa}$. Compare with the NIST tabulated value of $154.84\ \text{J/(mol}\cdot\text{K)}$.
>
> **Basis.** Exact SI constants: $k_B = 1.380649 \times 10^{-23}\ \text{J/K}$, $h = 6.62607015 \times 10^{-34}\ \text{J}\cdot\text{s}$, $N_A = 6.02214076 \times 10^{23}\ \text{mol}^{-1}$, $R_u = 8.314463\ \text{J/(mol}\cdot\text{K)}$.
>
> **Step 1 (Atomic mass $m$).**
> $m = \frac{M}{N_A} = \frac{0.039948\ \text{kg/mol}}{6.02214076 \times 10^{23}\ \text{mol}^{-1}} = 6.633521 \times 10^{-26}\ \text{kg}$
>
> **Step 2 (Thermal de Broglie wavelength $\Lambda$).**
> $2\pi m k_B T = 2\pi (6.633521 \times 10^{-26}\ \text{kg})(1.380649 \times 10^{-23}\ \text{J/K})(298.15\ \text{K}) = 1.71565 \times 10^{-45}\ \text{kg}^2\cdot\text{m}^2/\text{s}^2$
> $\Lambda = \frac{6.62607015 \times 10^{-34}\ \text{J}\cdot\text{s}}{\sqrt{1.71565 \times 10^{-45}}} = \frac{6.62607015 \times 10^{-34}}{4.14204 \times 10^{-23}} = 1.599687 \times 10^{-11}\ \text{m}$
> $\Lambda^3 = 4.09360 \times 10^{-33}\ \text{m}^3$
>
> **Step 3 (Volume per atom $v = k_B T / P$ and Sackur-Tetrode evaluation).**
> $v = \frac{(1.380649 \times 10^{-23}\ \text{J/K})(298.15\ \text{K})}{10^5\ \text{Pa}} = 4.116405 \times 10^{-26}\ \text{m}^3$
> $\frac{v}{\Lambda^3} = \frac{4.116405 \times 10^{-26}}{4.09360 \times 10^{-33}} = 1.00557 \times 10^7$
> $\bar{s}^\circ = 8.314463\,[\ln(1.00557 \times 10^7) + 2.500] = 8.314463\,(16.1236 + 2.5000) = 154.846\ \text{J/(mol}\cdot\text{K)}$
>
> > [!success] Answer
> > $\bar{s}^\circ(\text{Ar}) = 154.85\ \text{J/(mol}\cdot\text{K)}$, which agrees with the NIST calorimetric value ($154.84\ \text{J/(mol}\cdot\text{K)}$) to within $0.01\ \text{J/(mol}\cdot\text{K)}$.

---

## 6. Self-checks

> [!question]- 1. Why does dividing by $N!$ in $Z = q^N / N!$ resolve the Gibbs paradox without changing $\Delta S$ for a single pure gas?
> > [!success]- Answer
> > For a fixed $N$ expanding from $V_1$ to $V_2$, the $-k_B \ln(N!)$ term is identical at both states and cancels in $\Delta S = S_2 - S_1$. When two identical gases at the same $T$ and $P$ mix, however, $N$ doubles while $V$ doubles, keeping $V/N$ constant inside $\ln(V / (N\Lambda^3))$ so $\Delta S_{\text{mix}} = 0$.

> [!question]- 2. Can a system have a negative absolute temperature on the Kelvin scale under $1/T = (\partial S/\partial U)_{V,N}$?
> > [!success]- Answer
> > Yes, in finite-level systems with an upper bound on energy (such as nuclear spin lattices). Once more than half the spins occupy the upper state (population inversion), adding energy reduces $W$ and $S$, so $(\partial S/\partial U) < 0$ and $T < 0$. Such states are hotter than $T = +\infty$, not colder than $0\ \text{K}$. Ordinary gases have unbounded kinetic energy, so $S(U)$ always increases and $T > 0$.

> [!question]- 3. Why is $S = k_B \ln W$ additive when two independent systems are placed side by side?
> > [!success]- Answer
> > Multiplicities multiply ($W_{AB} = W_A W_B$) because every microstate of $A$ pairs with every microstate of $B$. Taking the logarithm converts multiplication into addition: $S_{AB} = k_B \ln(W_A W_B) = k_B \ln W_A + k_B \ln W_B = S_A + S_B$.

> [!question]- 4. Why does diatomic air have $k \approx 1.40$ at $300\ \text{K}$ instead of $1.29$ or $1.67$?
> > [!success]- Answer
> > At $300\ \text{K}$, thermal energy $k_B T$ excites all $3$ translational modes and $2$ rotational modes ($f = 5$, so $k = 1 + 2/5 = 1.40$). Vibrational energy spacing ($\Theta_{\text{vib}} \approx 3374\ \text{K}$ for $\text{N}_2$) is too large for $300\ \text{K}$ collisions to excite, so vibration remains frozen out.

> [!question]- 5. How does the Gibbs entropy formula $S = -k_B \sum p_i \ln p_i$ behave if one microstate has $p_1 = 1$ and all others have $p_i = 0$?
> > [!success]- Answer
> > Using $\lim_{p \to 0^+} p \ln p = 0$ and $\ln 1 = 0$, $S = 0$. Complete certainty about the microstate corresponds to zero entropy (matching $W = 1$ at $T = 0\ \text{K}$).

> [!question]- 6. In the Sackur-Tetrode equation, what happens to $\bar{s}$ if atomic mass $m$ increases at fixed $T$ and $P$?
> > [!success]- Answer
> > A larger mass $m$ shrinks the thermal de Broglie wavelength $\Lambda \propto m^{-1/2}$, increasing $v/\Lambda^3 \propto m^{3/2}$ and raising molar entropy by $\Delta \bar{s} = \frac{3}{2} R_u \ln(m_2 / m_1)$ because heavier particles have more closely spaced translational quantum levels.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Microstate counting and Boltzmann entropy
- **Spot it:** Keywords "microstates", "multiplicity $W$", "ways to arrange", "residual entropy", or "two-chamber".
- **3-Minute Steps:**
  1. Identify if particles are distinguishable across chambers/levels: use $W = \binom{N}{N_L}$ or $W = N! / \prod N_i!$.
  2. For entropy, compute $S = k_B \ln W$ (per system) or $\bar{s} = R_u \ln(\text{choices per molecule})$ (per mole, e.g., $R_u \ln 2$ for two orientations).
  3. For large $N$, apply $\ln N! \approx N \ln N - N$ before subtracting.
- **Traps & conventions:** Never confuse $k_B = 1.380649 \times 10^{-23}\ \text{J/K}$ with $R_u = 8.314463\ \text{J/(mol}\cdot\text{K)}$; multiply by $N_A$ to switch from per-molecule to per-mole.
- **Sanity check:** Residual molar entropies are always small multiples of $R_u$ (typically $2\text{ to }15\ \text{J/(mol}\cdot\text{K)}$).

### Pattern 2: Partition function and equipartition heat capacities
- **Spot it:** Discrete energy levels $\varepsilon_i$ at temperature $T$, or ideal gas $c_v, c_p, k$ from molecular structure.
- **3-Minute Steps:**
  1. Compute $\Theta_i = \varepsilon_i / k_B$ (or use given $\varepsilon_i / (k_B T)$ directly).
  2. Sum $Z = \sum g_i e^{-\varepsilon_i / (k_B T)}$, then evaluate $p_i = g_i e^{-\varepsilon_i/(k_B T)} / Z$.
  3. For ideal-gas equipartition, count active quadratic modes $f$ ($3$ monatomic, $5$ linear diatomic at room $T$, $6$ nonlinear polyatomic at room $T$), then set $\bar{c}_v = (f/2)R_u$ and $k = 1 + 2/f$.
- **Traps & conventions:** Linear molecules have $2$ rotational modes (not $3$), because rotation around the bond axis has negligible moment of inertia.
- **Sanity check:** $0 \le p_i \le 1$, $\sum p_i = 1$, and $1 < k \le 5/3$.

### Pattern 3: Molecular speeds and Sackur-Tetrode absolute entropy
- **Spot it:** "Most probable speed", "RMS speed", "thermal de Broglie wavelength", or "Sackur-Tetrode".
- **3-Minute Steps:**
  1. Convert molar mass $M$ to $\text{kg/mol}$ (divide $\text{g/mol}$ by $1000$).
  2. Compute speeds directly from $R_u T / M$: factors inside the square root are $2$ ($v_{\text{mp}}$), $8/\pi$ ($\bar{v}$), and $3$ ($v_{\text{rms}}$).
  3. For Sackur-Tetrode, compute $m = M / N_A$, $\Lambda = h / \sqrt{2\pi m k_B T}$, $v = k_B T / P$, then $\bar{s} = R_u [\ln(v/\Lambda^3) + 2.5]$.
- **Traps & conventions:** Standard IUPAC pressure is $1\ \text{bar} = 10^5\ \text{Pa}$, whereas older texts use $1\ \text{atm} = 101{,}325\ \text{Pa}$ (a difference of $R_u \ln(1.01325) = 0.109\ \text{J/(mol}\cdot\text{K)}$).
- **Sanity check:** Ambient gas speeds are $300\text{ to }1800\ \text{m/s}$; standard molar entropies of gases at $298.15\ \text{K}$ lie between $120\text{ and }250\ \text{J/(mol}\cdot\text{K)}$.

---

## Appendix A. Formula sheet

| Quantity | Formula | Units / Notes |
|---|---|---|
| Boltzmann entropy | $S = k_B \ln W$ | $\text{J/K}$; $k_B = 1.380649 \times 10^{-23}\ \text{J/K}$ |
| Gibbs entropy | $S = -k_B \sum_i p_i \ln p_i$ | $\text{J/K}$; reduces to $k_B \ln W$ when $p_i = 1/W$ |
| Binomial multiplicity | $W = \frac{N!}{N_L!(N - N_L)!}$ | Dimensionless count |
| Multinomial multiplicity | $W = N! \prod_i \frac{g_i^{N_i}}{N_i!}$ | Dimensionless count |
| Stirling's approximation | $\ln(N!) \approx N \ln N - N$ | Valid for $N \gg 1$ |
| Statistical $T$ and $P$ | $\frac{1}{T} = \left(\frac{\partial S}{\partial U}\right)_{V,N}$, $\frac{P}{T} = \left(\frac{\partial S}{\partial V}\right)_{U,N}$ | $\text{K}^{-1}$, $\text{Pa/K}$ |
| Partition function | $Z = \sum_i g_i e^{-\varepsilon_i / (k_B T)}$ | Dimensionless ($\beta = 1/(k_B T)$) |
| Thermodynamic potentials | $U = -\frac{\partial \ln Z}{\partial \beta}$, $F = -k_B T \ln Z$ | $\text{J}$ |
| Equipartition | $\bar{c}_v = \frac{f}{2} R_u$, $k = 1 + \frac{2}{f}$ | $\text{J/(mol}\cdot\text{K)}$; $R_u = 8.314463\ \text{J/(mol}\cdot\text{K)}$ |
| Maxwell-Boltzmann speeds | $v_{\text{mp}} = \sqrt{\frac{2 R_u T}{M}}$, $\bar{v} = \sqrt{\frac{8 R_u T}{\pi M}}$, $v_{\text{rms}} = \sqrt{\frac{3 R_u T}{M}}$ | $\text{m/s}$; $M$ in $\text{kg/mol}$ |
| Thermal wavelength | $\Lambda = \frac{h}{\sqrt{2\pi m k_B T}}$ | $\text{m}$; $h = 6.62607015 \times 10^{-34}\ \text{J}\cdot\text{s}$ |
| Sackur-Tetrode equation | $\bar{s} = R_u \left[\ln\left(\frac{k_B T}{P \Lambda^3}\right) + \frac{5}{2}\right]$ | $\text{J/(mol}\cdot\text{K)}$ (monatomic ideal gas) |
| Einstein solid | $\bar{c}_v = 3 R_u \left(\frac{\Theta_E}{T}\right)^2 \frac{e^{\Theta_E/T}}{(e^{\Theta_E/T} - 1)^2}$ | $\text{J/(mol}\cdot\text{K)}$; limit $3 R_u$ as $T \to \infty$ |

---

## Appendix B. Board traps

1. **Confusing $k_B$ with specific heat ratio $k$:** Always check context; $k_B = 1.380649 \times 10^{-23}\ \text{J/K}$ carries energy/temperature units, while $k = c_p/c_v$ is dimensionless.
2. **Using grams per mole in speed formulas:** Writing $M = 28\ \text{g/mol}$ instead of $0.028\ \text{kg/mol}$ inside $\sqrt{3 R_u T / M}$ makes molecular speeds $\sqrt{1000} \approx 31.6$ times too small.
3. **Forgetting $1/N!$ in classical ideal-gas partition functions:** Omitting $N!$ violates extensivity and produces a false positive entropy when identical gases mix (Gibbs paradox).
4. **Assuming $v_{\text{mp}} = \bar{v} = v_{\text{rms}}$:** The Maxwell-Boltzmann distribution is right-skewed; $v_{\text{mp}} < \bar{v} < v_{\text{rms}}$ holds at every temperature.
5. **Counting 3 rotational modes for linear molecules:** Diatomic and linear molecules ($\text{N}_2, \text{O}_2, \text{CO}_2$) have only $2$ active rotational degrees of freedom, so $f = 5$ at room temperature rather than $6$.
6. **Applying Dulong-Petit at cryogenic temperatures:** $\bar{c}_v \approx 3 R_u$ fails below the Einstein/Debye temperature because quantum vibrational modes freeze out as $T \to 0\ \text{K}$.
7. **Mixing up $1\ \text{bar}$ and $1\ \text{atm}$ in Sackur-Tetrode:** Modern NIST/IUPAC standard molar entropies use $P^\circ = 1\ \text{bar} = 10^5\ \text{Pa}$, while older tables use $101{,}325\ \text{Pa}$ ($\Delta \bar{s} = 0.109\ \text{J/(mol}\cdot\text{K)}$).
8. **Treating residual entropy as a violation of the Third Law:** Glasses and $\text{CO}$ crystals have $S > 0$ at $0\ \text{K}$ because they are frozen out of internal equilibrium ($W > 1$), not because Planck's perfect-crystal law fails.
9. **Using Celsius instead of Kelvin in Boltzmann factors:** Both $e^{-\varepsilon_i/(k_B T)}$ and $\Lambda$ require absolute temperature $T$ in Kelvin.
10. **Applying the Sackur-Tetrode equation to polyatomic gases:** Sackur-Tetrode accounts only for translational degrees of freedom; diatomic and polyatomic gases require additional rotational, vibrational, and electronic partition terms.

---

## Appendix C. Source index

### References used

| Source | Scope in this pack | Sections |
|---|---|---|
| Çengel & Boles, *Thermodynamics: An Engineering Approach*, 8th ed., §7-4 (pp. 344–347) | Boltzmann relation, Gibbs entropy, Third Law, molecular disorder | Sections 1, 2 |
| Borgnakke & Sonntag, *Fundamentals of Thermodynamics*, 9th ed., Ch. 16 | Statistical definitions, canonical ensemble, ideal-gas partition functions | Sections 1, 3, 4, 5 |
| Schroeder, *An Introduction to Thermal Physics*, Ch. 2–3, 6–7 | Two-chamber counting, Stirling's approximation, statistical $T$ and $P$, equipartition, Sackur-Tetrode, Einstein solid | Sections 1, 2, 3, 4, 5 |
| McQuarrie, *Statistical Mechanics*, Ch. 3–6 | Canonical partition function, vibrational heat capacity, indistinguishability | Sections 3, 4, 5 |
| NIST / BIPM SI Brochure, 9th ed. (CODATA 2018/2022) | Exact $k_B$, $h$, $N_A$, $R_u$, and $\text{Ar}$ standard molar entropy | Sections 2, 5, Appendix A |

### Figures generated

| Filename | Description | Section |
|---|---|---|
| `stat-01-microstates-multiplicity.webp` | Normalized multiplicity $W/W_{\max}$ vs. $N_L/N$ for $N = 10, 100, 1000$ | Section 1.2 |
| `stat-02-stirling-and-entropy.webp` | Exact $\ln(N!)$ vs. Stirling $N\ln N - N$ and relative percentage error | Section 2.2 |
| `stat-03-boltzmann-distribution.webp` | Boltzmann occupation probabilities $p_i$ across discrete energy levels at $50, 150, 400\ \text{K}$ | Section 3.2 |
| `stat-04-maxwell-boltzmann-cv.webp` | Maxwell-Boltzmann speed distribution for $\text{N}_2$ ($300\ \text{K}, 1000\ \text{K}$) and diatomic $\bar{c}_v/R_u$ freeze-out curve | Section 4.2 |
| `stat-05-einstein-solid.webp` | Einstein solid normalized heat capacity $\bar{c}_v / (3R_u)$ vs. $T/\Theta_E$ | Section 5.3 |
