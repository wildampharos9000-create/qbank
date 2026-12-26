---
type: drill-set
generated: drill_to_md
drill: chem-chemical-kinetics-equilibrium-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Chemistry for Engineers
semester: 1st Year - 1st Semester
topic: "Chemical Kinetics, Equilibrium, and Acid-Base Chemistry"
companion: "[[Chemical Kinetics, Equilibrium, and Acid-Base Chemistry - Reviewer]]"
tags:
  - drill
---
# Chemical Kinetics, Equilibrium, and Acid-Base Chemistry - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Chemical Kinetics, Equilibrium, and Acid-Base Chemistry - Reviewer]].

## Formulas from memory

> [!question]- CK1F1. Stoichiometric reaction rate $r$ for the general balanced reaction $aA + bB \to cC + dD$
> $$r = -\frac{1}{a}\frac{d[A]}{dt} = -\frac{1}{b}\frac{d[B]}{dt} = +\frac{1}{c}\frac{d[C]}{dt} = +\frac{1}{d}\frac{d[D]}{dt}$$ in $\text{M}\cdot\text{s}^{-1}$ (always positive).

> [!question]- CK1F2. Differential rate law and units of rate constant $k$ for overall reaction order $N = m + n$
> $$r = k[A]^m[B]^n, \qquad \text{Units of } k = \text{M}^{1-N}\cdot\text{s}^{-1}$$ where $m$ and $n$ are experimentally determined orders.

> [!question]- CK1F3. Zero-order integrated rate law, linear plot slope, and half-life $t_{1/2}$
> $$[A] = [A]_0 - kt, \qquad t_{1/2} = \frac{[A]_0}{2k}$$ Linear plot: $[A]$ vs. $t$ with slope $-k$; units of $k$: $\text{M}\cdot\text{s}^{-1}$.

> [!question]- CK1F4. First-order integrated rate law (logarithmic and exponential forms) and half-life $t_{1/2}$
> $$\ln\!\left(\frac{[A]_0}{[A]}\right) = kt \iff [A] = [A]_0 e^{-kt}, \qquad t_{1/2} = \frac{\ln 2}{k} \approx \frac{0.693}{k}$$ Linear plot: $\ln[A]$ vs. $t$ with slope $-k$; units of $k$: $\text{s}^{-1}$.

> [!question]- CK1F5. Second-order integrated rate law, linear plot slope, and half-life $t_{1/2}$
> $$\frac{1}{[A]} - \frac{1}{[A]_0} = kt, \qquad t_{1/2} = \frac{1}{k[A]_0}$$ Linear plot: $1/[A]$ vs. $t$ with slope $+k$; units of $k$: $\text{M}^{-1}\cdot\text{s}^{-1}$.

> [!question]- CK1F6. Arrhenius equation in exponential and linear forms
> $$k = A e^{-E_a/(RT)}, \qquad \ln k = \ln A - \frac{E_a}{R}\left(\frac{1}{T}\right)$$ with $E_a$ in $\text{J/mol}$, $R = 8.314\text{ J/(mol}\cdot\text{K)}$, and $T$ in $\text{K}$.

> [!question]- CK1F7. Two-point Arrhenius equation relating rate constants $k_1, k_2$ at absolute temperatures $T_1, T_2$
> $$\ln\!\left(\frac{k_2}{k_1}\right) = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right) = \frac{E_a}{R}\left(\frac{T_2 - T_1}{T_1 T_2}\right)$$ with $T_1, T_2$ in $\text{K}$ and $R = 8.314\text{ J/(mol}\cdot\text{K)}$.

> [!question]- CK1F8. Law of mass action ($K_c, K_p$) and the relation between $K_p$ and $K_c$
> $$K_c = \frac{[C]^c[D]^d}{[A]^a[B]^b}, \qquad K_p = K_c(RT)^{\Delta n_{\text{gas}}}$$ where $\Delta n_{\text{gas}} = \sum n_{\text{prod,gas}} - \sum n_{\text{react,gas}}$ and $R = 0.08206\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$ (omit pure solids and liquids).

> [!question]- CK1F9. Thermodynamic link between standard Gibbs free energy change $\Delta G^\circ$ and equilibrium constant $K$
> $$\Delta G^\circ = -RT\ln K$$ with $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $T$ in $\text{K}$, and $\Delta G^\circ$ in $\text{J/mol}$.

> [!question]- CK1F10. Water autoionization ($K_w$), $p$-scale definitions ($p\text{H}, p\text{OH}$), and conjugate acid-base pair relation at $25\ ^\circ\text{C}$
> $$K_w = [\text{H}^+][\text{OH}^-] = 1.0 \times 10^{-14}, \quad p\text{H} = -\log_{10}[\text{H}^+], \quad p\text{H} + p\text{OH} = 14.00$$ $$K_a K_b = K_w, \quad pK_a + pK_b = 14.00$$

> [!question]- CK1F11. Weak-acid dissociation shortcut, 5% ionization check, and exact quadratic equation
> $$[\text{H}^+] = x \approx \sqrt{K_a C_0} \quad \text{(valid if } \frac{x}{C_0} \times 100\% \le 5\% \text{)}$$ If $> 5\%$, solve the exact quadratic: $$x^2 + K_a x - K_a C_0 = 0$$

> [!question]- CK1F12. Henderson-Hasselbalch buffer equation and solubility product $K_{sp}$ expressions in terms of molar solubility $s$
> $$p\text{H} = pK_a + \log_{10}\!\left(\frac{[\text{A}^-]}{[\text{HA}]}\right) = pK_a + \log_{10}\!\left(\frac{n_{\text{A}^-}}{n_{\text{HA}}}\right)$$ $$K_{sp} = [M^{b+}]^a[X^{a-}]^b \implies s^2\ (1:1),\ 4s^3\ (1:2),\ 27s^4\ (1:3),\ 108s^5\ (2:3)$$


## Problems with fresh numbers

### CK1P1

Nitric oxide reacts with oxygen via $2\text{NO}(g) + \text{O}_2(g) \to 2\text{NO}_2(g)$ at $25\ ^\circ\text{C}$. Initial-rate experiments give: Run 1 ($[\text{NO}]_0 = 0.020\text{ M}$, $[\text{O}_2]_0 = 0.015\text{ M}$, $r_0 = 0.00600\text{ M}\cdot\text{s}^{-1}$); Run 2 ($[\text{NO}]_0 = 0.040\text{ M}$, $[\text{O}_2]_0 = 0.015\text{ M}$, $r_0 = 0.02400\text{ M}\cdot\text{s}^{-1}$); Run 3 ($[\text{NO}]_0 = 0.020\text{ M}$, $[\text{O}_2]_0 = 0.045\text{ M}$, $r_0 = 0.01800\text{ M}\cdot\text{s}^{-1}$).

> [!question]- Part 1. Determine the rate constant $k$ (in $\text{M}^{-2}\cdot\text{s}^{-1}$) after finding the reaction orders.
> **Hint**
>
> Doubling $[\text{NO}]$ quadruples $r$ ($m=2$) and tripling $[\text{O}_2]$ triples $r$ ($n=1$), so $k = r_1/([\text{NO}]_1^2[\text{O}_2]_1)$.
>
> **Work**
>
> $m = 2$, $n = 1$ (overall order $3$). $k = 0.00600 / (0.020^2 \times 0.015) = 1,000.0\text{ M}^{-2}\cdot\text{s}^{-1}$.
>
> **Answer:** $k = 1,000.0$ M^-2 s^-1

> [!question]- Part 2. Find the initial reaction rate $r$ and the rate of $\text{NO}_2$ formation $d[\text{NO}_2]/dt$ when $[\text{NO}] = 0.018\text{ M}$ and $[\text{O}_2] = 0.025\text{ M}$.
> **Hint**
>
> Use $r = k[\text{NO}]^2[\text{O}_2]$ and $d[\text{NO}_2]/dt = 2r$.
>
> **Work**
>
> $r = (1,000.0)(0.018)^2(0.025) = 0.0081\text{ M}\cdot\text{s}^{-1}$; $d[\text{NO}_2]/dt = 2(0.0081) = 0.0162\text{ M}\cdot\text{s}^{-1}$.
>
> **Answer:** $r = 0.008100$ M/s; $d[NO2]/dt = 0.01620$ M/s

### CK1P2

Dinitrogen pentoxide ($\text{N}_2\text{O}_5$) decomposes by first-order kinetics with rate constant $k = 4.40 \times 10^{-4}\text{ s}^{-1}$ from an initial concentration $[\text{N}_2\text{O}_5]_0 = 0.250\text{ M}$.

> [!question]- Part 1. Find the first-order half-life $t_{1/2}$ in seconds.
> **Hint**
>
> $t_{1/2} = \ln(2)/k$
>
> **Work**
>
> $t_{1/2} = \ln(2)/(4.40 \times 10^{-4}) = 1,575.3\text{ s}$.
>
> **Answer:** $t_1/2 = 1,575.3$ s

> [!question]- Part 2. Find $[\text{N}_2\text{O}_5]$ (in $\text{M}$) after $45.0\text{ min}$ and the time (in seconds) required for $90\%$ decomposition.
> **Hint**
>
> Convert minutes to seconds ($t = 60\,t_{\text{min}}$), then use $[A] = [A]_0 e^{-kt}$ and $t = \ln([A]_0/[A])/k$ with remaining fraction $(100 - \%)/100$.
>
> **Work**
>
> At $t = 2,700\text{ s}$, $[\text{N}_2\text{O}_5] = 0.250\exp(-4.40 \times 10^{-4} \times 2,700) = 0.0762\text{ M}$. For $90\%$ decomposed, $t = \ln(100/(100-90))/(4.40 \times 10^{-4}) = 5,233.1\text{ s}$.
>
> **Answer:** $[N2O5] = 0.07621$ M; $t_dec = 5,233.1$ s

### CK1P3

Nitrogen dioxide decomposes via $2\text{NO}_2(g) \to 2\text{NO}(g) + \text{O}_2(g)$ by second-order kinetics with $k = 0.420\text{ M}^{-1}\cdot\text{s}^{-1}$ and initial concentration $[\text{NO}_2]_0 = 0.0350\text{ M}$.

> [!question]- Part 1. Calculate the first half-life $t_{1/2,1}$ and the second half-life $t_{1/2,2}$ (from $[\text{NO}_2]_0/2$ to $[\text{NO}_2]_0/4$) in seconds.
> **Hint**
>
> For second order, $t_{1/2} = 1/(k[A]_0)$, so each successive half-life doubles.
>
> **Work**
>
> $t_{1/2,1} = 1/(0.420 \times 0.0350) = 68.03\text{ s}$; $t_{1/2,2} = 2\,t_{1/2,1} = 136.05\text{ s}$.
>
> **Answer:** $t_1/2,1 = 68.03$ s; $t_1/2,2 = 136.05$ s

> [!question]- Part 2. Find $[\text{NO}_2]$ (in $\text{M}$) remaining after $120\text{ s}$.
> **Hint**
>
> $1/[A] = 1/[A]_0 + kt$
>
> **Work**
>
> $1/[\text{NO}_2] = 1/0.0350 + (0.420)(120) \implies [\text{NO}_2] = 0.01266\text{ M}$.
>
> **Answer:** $[NO2] = 0.01266$ M

### CK1P4

A first-order reaction has rate constant $k_1 = 3.00 \times 10^{-3}\text{ s}^{-1}$ at $20\ ^\circ\text{C}$ and $k_2 = 3.40 \times 10^{-2}\text{ s}^{-1}$ at $60\ ^\circ\text{C}$. Use $R = 8.314\text{ J/(mol}\cdot\text{K)}$.

> [!question]- Part 1. Calculate the activation energy $E_a$ in $\text{kJ/mol}$.
> **Hint**
>
> Convert $T_1, T_2$ to Kelvin, then solve $E_a = R\ln(k_2/k_1)/(1/T_1 - 1/T_2)$ and divide by $1000$.
>
> **Work**
>
> $T_1 = 293.15\text{ K}$, $T_2 = 333.15\text{ K}$. $E_a = 8.314\ln(0.0340/0.00300)/(1/293.15 - 1/333.15) = 49,281\text{ J/mol} = 49.28\text{ kJ/mol}$.
>
> **Answer:** $E_a = 49.28$ kJ/mol

> [!question]- Part 2. Predict the rate constant $k_3$ (in $\text{s}^{-1}$) at $85\ ^\circ\text{C}$.
> **Hint**
>
> $k_3 = k_1\exp[(E_a/R)(1/T_1 - 1/T_3)]$ with $E_a$ in $\text{J/mol}$ and $T_3$ in $\text{K}$.
>
> **Work**
>
> $T_3 = 358.15\text{ K}$; $k_3 = (0.00300)\exp[(49,281/8.314)(1/293.15 - 1/358.15)] = 0.1177\text{ s}^{-1}$.
>
> **Answer:** $k_3 = 0.1177$ s^-1

### CK1P5

A $1.50\text{ L}$ rigid vessel is charged with $0.700\text{ mol}$ of $\text{N}_2\text{O}_4(g)$ at $90\ ^\circ\text{C}$, where $\text{N}_2\text{O}_4(g) \rightleftharpoons 2\text{NO}_2(g)$ has $K_c = 0.180$. Use $R = 0.08206\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$.

> [!question]- Part 1. Find the equilibrium molarities $[\text{N}_2\text{O}_4]_{\text{eq}}$ and $[\text{NO}_2]_{\text{eq}}$ (in $\text{M}$).
> **Hint**
>
> Compute $C_0 = n_0/V$, set $K_c = (2x)^2/(C_0 - x)$, and solve $4x^2 + K_c x - K_c C_0 = 0$.
>
> **Work**
>
> $C_0 = 0.700/1.50 = 0.4667\text{ M}$; $x = (-0.180 + \sqrt{0.180^2 + 16(0.180)(0.4667)})/8 = 0.12415\text{ M}$. Thus $[\text{N}_2\text{O}_4]_{\text{eq}} = 0.3425\text{ M}$ and $[\text{NO}_2]_{\text{eq}} = 0.2483\text{ M}$.
>
> **Answer:** $[N2O4]_eq = 0.3425$ M; $[NO2]_eq = 0.2483$ M

> [!question]- Part 2. Convert $K_c$ to $K_p$ (in $\text{atm}$) at $90\ ^\circ\text{C}$.
> **Hint**
>
> $K_p = K_c(RT)^{\Delta n_{\text{gas}}}$ with $\Delta n_{\text{gas}} = 2 - 1 = +1$.
>
> **Work**
>
> $T = 363.15\text{ K}$; $K_p = (0.180)(0.08206 \times 363.15)^1 = 5.36\text{ atm}$.
>
> **Answer:** $K_p = 5.364$ atm

### CK1P6

A dilute aqueous solution of a monoprotic weak acid $\text{HA}$ has initial concentration $C_0 = 0.0030\text{ M}$ and $K_a = 5.4 \times 10^{-5}$ at $25\ ^\circ\text{C}$.

> [!question]- Part 1. Because the $5\%$ ionization check fails, solve the exact quadratic for percent ionization ($\text{\%}$).
> **Hint**
>
> Solve $x^2 + K_a x - K_a C_0 = 0$ for $x = [\text{H}^+]$, then compute $(x/C_0) \times 100\%$.
>
> **Work**
>
> $x_{\text{approx}} = \sqrt{K_a C_0}$ gives $13.4\% > 5\%$. Exact root: $x = (-K_a + \sqrt{K_a^2 + 4K_a C_0})/2 = 0.000376\text{ M}$, so $\%\text{ ionization} = 12.55\%$.
>
> **Answer:** $% ionization = 12.55$ %

> [!question]- Part 2. Find the exact $p\text{H}$ and $p\text{OH}$ of the solution at $25\ ^\circ\text{C}$.
> **Hint**
>
> $p\text{H} = -\log_{10}[\text{H}^+]$ and $p\text{OH} = 14.00 - p\text{H}$.
>
> **Work**
>
> $p\text{H} = -\log_{10}(0.000376) = 3.42$; $p\text{OH} = 14.00 - 3.42 = 10.58$.
>
> **Answer:** $pH = 3.424$; $pOH = 10.58$

### CK1P7

A $1.00\text{ L}$ buffer contains $0.250\text{ mol}$ of weak acid $\text{HA}$ ($K_a = 6.3 \times 10^{-5}$) and $0.300\text{ mol}$ of its conjugate base salt $\text{NaA}$. Then $0.060\text{ mol}$ of strong acid $\text{HCl}$ is added with negligible volume change.

> [!question]- Part 1. Calculate the initial buffer $p\text{H}_0$ before $\text{HCl}$ is added.
> **Hint**
>
> $p\text{H}_0 = pK_a + \log_{10}(n_{\text{A}^-}/n_{\text{HA}})$ where $pK_a = -\log_{10} K_a$.
>
> **Work**
>
> $pK_a = -\log_{10}(6.3 \times 10^{-5}) = 4.2007$; $p\text{H}_0 = 4.2007 + \log_{10}(0.300/0.250) = 4.28$.
>
> **Answer:** $pH_0 = 4.280$

> [!question]- Part 2. Find the new buffer $p\text{H}_1$ and the signed change $\Delta p\text{H} = p\text{H}_1 - p\text{H}_0$ after adding $\text{HCl}$.
> **Hint**
>
> Neutralize $\text{H}^+ + \text{A}^- \to \text{HA}$ first ($n_{\text{HA,new}} = n_{\text{HA}} + n_{\text{HCl}}$, $n_{\text{A}^-\text{,new}} = n_{\text{A}^-} - n_{\text{HCl}}$), then reapply Henderson-Hasselbalch.
>
> **Work**
>
> $n_{\text{HA,new}} = 0.310\text{ mol}$, $n_{\text{A}^-\text{,new}} = 0.240\text{ mol}$; $p\text{H}_1 = 4.2007 + \log_{10}(0.240/0.310) = 4.09$; $\Delta p\text{H} = 4.090 - 4.280 = -0.19$.
>
> **Answer:** $pH_1 = 4.090$; $Delta pH = -0.1903$

### CK1P8

A sparingly soluble $1:2$ hydroxide salt $M(\text{OH})_2$ has $K_{sp} = 4.0 \times 10^{-6}$ at $25\ ^\circ\text{C}$.

> [!question]- Part 1. Find its molar solubility $s$ (in $\text{M}$) in pure water and the $p\text{H}$ of the saturated solution.
> **Hint**
>
> $K_{sp} = s(2s)^2 = 4s^3$, $[\text{OH}^-] = 2s$, and $p\text{H} = 14 + \log_{10}[\text{OH}^-]$.
>
> **Work**
>
> $s = (4.0 \times 10^{-6}/4)^{1/3} = 0.01000\text{ M}$; $[\text{OH}^-] = 2s \implies p\text{H} = 12.30$.
>
> **Answer:** $s = 0.01000$ M; $pH = 12.30$

> [!question]- Part 2. Find its suppressed molar solubility $s'$ (in $\text{mM}$, i.e., $10^{-3}\text{ M}$) in $0.150\text{ M}$ $\text{NaOH}$ using the common-ion approximation.
> **Hint**
>
> $K_{sp} \approx s'[\text{OH}^-]_{\text{added}}^2$, then multiply by $1000$ to express in $\text{mM}$.
>
> **Work**
>
> $s' = (4.0 \times 10^{-6})/(0.150)^2 = 0.000178\text{ M} = 0.178\text{ mM}$.
>
> **Answer:** $s' = 0.1778$ mM

> [!question]- Part 3. If $100.0\text{ mL}$ of $0.020\text{ M}$ $M\text{Cl}_2$ is mixed with $100.0\text{ mL}$ of $0.032\text{ M}$ $\text{NaOH}$, compute the diluted ion product $Q_{sp}$ in units of $10^{-6}$ (i.e., $Q_{sp} \times 10^6$).
> **Hint**
>
> Equal-volume mixing halves both initial concentrations before computing $Q_{sp} = [M^{2+}]_0[\text{OH}^-]_0^2$.
>
> **Work**
>
> $Q_{sp} = (0.020/2)(0.032/2)^2 = 2.56 \times 10^{-6}$.
>
> **Answer:** $Q_sp x 10^6 = 2.560$ x 10^-6


## Terms

> [!question]- CK1T1. Chemical kinetics (and how it differs from thermodynamics)
> The study of reaction speeds and molecular pathways. Thermodynamics ($\Delta G < 0$) tells whether a reaction is spontaneous, whereas kinetics tells how fast it actually proceeds.

> [!question]- CK1T2. Reaction rate ($r$) and initial rate
> Concentration change per unit time divided by each species' stoichiometric coefficient so every species yields the same positive value. The initial rate is the instantaneous rate measured at $t = 0$ before products accumulate.

> [!question]- CK1T3. Reaction order ($m, n$) and overall reaction order
> The experimentally determined exponent on each reactant concentration in $r = k[A]^m[B]^n$. The overall order is the sum $N = m + n$.

> [!question]- CK1T4. Half-life ($t_{1/2}$) across zero-, first-, and second-order reactions
> The time for $[A]$ to drop to $[A]_0/2$. It is constant only for first-order reactions; each successive half-life halves for zero order and doubles for second order.

> [!question]- CK1T5. Activation energy ($E_a$) and Collision Theory
> $E_a$ is the minimum kinetic energy colliding molecules need to cross the transition state. Collision Theory states that effective collisions require both energy $\ge E_a$ and proper spatial orientation.

> [!question]- CK1T6. Catalyst (homogeneous vs. heterogeneous)
> A substance that speeds up a reaction by providing an alternate pathway with lower $E_a$ without being consumed. Homogeneous catalysts share the reactants' phase; heterogeneous catalysts sit in a different phase (such as solid Pt/Pd/Rh monoliths in catalytic converters).

> [!question]- CK1T7. Dynamic equilibrium and reaction quotient ($Q$)
> Dynamic equilibrium occurs when $r_f = r_r > 0$ so macroscopic concentrations remain constant. $Q$ is the mass-action ratio evaluated at any instant: $Q < K$ shifts right, $Q = K$ is equilibrium, and $Q > K$ shifts left.

> [!question]- CK1T8. Le Chatelier's principle
> When an equilibrium system is stressed by a change in concentration, pressure/volume, or temperature, it shifts in the direction that partially counteracts the imposed stress.

> [!question]- CK1T9. Arrhenius, Brønsted-Lowry, and Lewis definitions of acids and bases
> Arrhenius: $\text{H}^+$ / $\text{OH}^-$ producers in water. Brønsted-Lowry: proton ($\text{H}^+$) donor / acceptor. Lewis: electron-pair acceptor / donor.

> [!question]- CK1T10. Conjugate acid-base pair and amphoteric hydroxide
> An acid donating $\text{H}^+$ leaves its conjugate base; a base accepting $\text{H}^+$ forms its conjugate acid. An amphoteric hydroxide (such as $\text{Al(OH)}_3$, $\text{Zn(OH)}_2$, or $\text{Cr(OH)}_3$) reacts as either an acid or a base.

> [!question]- CK1T11. Buffer solution, equivalence point, and endpoint
> A buffer is a weak acid plus conjugate base (or weak base plus conjugate acid) that resists $p\text{H}$ swings within $pK_a \pm 1$. Equivalence is the stoichiometric point ($n_{\text{acid}} = n_{\text{base}}$); endpoint is where the indicator changes color.

> [!question]- CK1T12. Common-ion effect and fractional (selective) precipitation
> The common-ion effect is the suppression of a salt's molar solubility $s$ when a shared ion is already present (with $K_{sp}$ unchanged). Fractional precipitation slowly adds a precipitating anion so the salt reaching its ion-concentration threshold precipitates first.


## Theory check

> [!question]- CK1C1. Can you take reaction orders $(m, n)$ directly from the balanced chemical equation's stoichiometric coefficients?
> No. Reaction orders must be determined experimentally (such as by the method of initial rates) unless the reaction is explicitly stated to be a single elementary step.

> [!question]- CK1C2. Which linear plot identifies a zero-order, first-order, or second-order reaction, and what is the sign of each slope?
> Zero order: $[A]$ vs. $t$ (slope $-k$). First order: $\ln[A]$ vs. $t$ (slope $-k$). Second order: $1/[A]$ vs. $t$ (positive slope $+k$).

> [!question]- CK1C3. Why does raising temperature accelerate reactions physically, and what two Philippine board MCQ conventions should you watch for on rate factors?
> Physically, higher $T$ exponentially increases the Boltzmann fraction of molecules with energy $\ge E_a$ ($e^{-E_a/(RT)}$). Board MCQ conventions: (1) pressure is keyed as the excluded rate factor in general chemistry MCQs, and (2) some MESL MCQs key 'molecules collide more frequently' when $E_a$ is absent.

> [!question]- CK1C4. Does adding a platinum catalyst to $2\text{SO}_2(g) + \text{O}_2(g) \rightleftharpoons 2\text{SO}_3(g)$ increase the equilibrium yield of $\text{SO}_3$?
> No. A catalyst lowers $E_a$ equally for both forward and reverse directions, reaching equilibrium faster without changing $\Delta H$, $\Delta G^\circ$, $K_p$, or equilibrium composition.

> [!question]- CK1C5. For $\text{CaCO}_3(s) \rightleftharpoons \text{CaO}(s) + \text{CO}_2(g)$, how do adding solid $\text{CaCO}_3$ and injecting inert $\text{He}(g)$ at constant $V$ vs. constant $P_{\text{total}}$ affect equilibrium?
> Adding solid $\text{CaCO}_3$ or injecting $\text{He}(g)$ at constant $V$ causes no shift (solids are omitted from $K_p = P_{\text{CO}_2}$ and $P_{\text{CO}_2}$ is unchanged). Injecting $\text{He}(g)$ at constant $P_{\text{total}}$ expands the volume, lowers $P_{\text{CO}_2}$, and shifts right toward more gas moles.

> [!question]- CK1C6. Which stress in Le Chatelier's principle is the ONLY one that changes the numerical value of $K$, and which factor is excluded in the standard board MCQ?
> Only temperature changes $K$ (raising $T$ increases $K$ for endothermic $\Delta H > 0$ and decreases $K$ for exothermic $\Delta H < 0$). In the board exclusion MCQ, specific volume is the excluded factor.

> [!question]- CK1C7. Why is the statement 'a conjugate base forms when a base accepts a proton' false?
> When a base accepts a proton ($\text{H}^+$), it forms its conjugate acid (for example, $\text{NH}_3 \to \text{NH}_4^+$). A conjugate base forms when an acid donates a proton (for example, $\text{H}_2\text{O} \to \text{OH}^-$).

> [!question]- CK1C8. How does the equivalence-point $p\text{H}$ compare for strong acid + strong base, weak acid + strong base, and weak base + strong acid, and what is $p\text{H}$ at the half-equivalence point?
> Equivalence $p\text{H} = 7.00$ for strong/strong, $> 7$ for weak acid + strong base (conjugate base hydrolysis), and $< 7$ for weak base + strong acid (conjugate acid hydrolysis). At half-equivalence ($V = V_{\text{eq}}/2$), $p\text{H} = pK_a$.

> [!question]- CK1C9. Can you compare $K_{sp}$ values directly to rank molar solubility of a $1:1$ salt vs. a $1:2$ salt, and what error occurs if you forget dilution in a $Q_{sp}$ mixing test?
> No; different stoichiometries have different powers of $s$ ($s = \sqrt{K_{sp}}$ vs. $(K_{sp}/4)^{1/3}$), so you must solve for $s$ directly. Omitting volume dilution inflates ion concentrations and causes false-positive precipitation predictions.
