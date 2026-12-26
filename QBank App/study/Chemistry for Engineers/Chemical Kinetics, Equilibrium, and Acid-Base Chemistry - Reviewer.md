---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Chemistry"
drill: chem-chemical-kinetics-equilibrium-and
board-subject: MESL
tags:
  - chemistry-for-engineers
  - chemical-kinetics
  - chemical-equilibrium
  - acids-and-bases
  - buffers
  - reviewer
---

# Chemical Kinetics, Equilibrium, and Acid-Base Chemistry - Reviewer

> [!abstract] What this lesson asks for
> - Find reaction orders, rate laws, and units of $k$ from initial rates.
> - Solve zero-, first-, and second-order integrated rate laws and half-lives.
> - Compute activation energy $E_a$, $A$, and rate constants with the Arrhenius equation.
> - Use ICE tables, $K_c$ vs. $K_p$, $Q$, and Le Chatelier shifts.
> - Compute weak-acid $p\text{H}$ ($5\%$ check), buffer $p\text{H}$, and titration points.
> - Solve $K_{sp}$ solubility, common-ion effect, and $Q_{sp}$ precipitation tests.

Full treatment: [[Chemical Kinetics, Equilibrium, and Acid-Base Chemistry]].

## 1. Terms

- **Chemical kinetics:** Studies reaction speeds and pathways. Spontaneity ($\Delta G<0$) does not imply speed.
- **Reaction rate ($r$):** Concentration change per unit time, divided by stoichiometric coefficient so every species gives the same positive value. Initial rate is taken at $t=0$.
- **Rate law and order:** $r=k[A]^m[B]^n$; $m$ and $n$ are measured experimentally, not taken from balanced coefficients unless the step is elementary. Overall order is $m+n$.
- **Half-life ($t_{1/2}$):** Time for $[A]$ to drop to $[A]_0/2$. Constant only for first order; halves each cycle for zero order; doubles each cycle for second order.
- **Activation energy ($E_a$):** Minimum collision energy needed to cross the transition state.
- **Catalyst:** Lowers $E_a$ equally for forward and reverse steps without being consumed. Reaches equilibrium faster without changing $\Delta H$, $\Delta G$, or $K$.
- **Dynamic equilibrium:** State where $r_f=r_r>0$ and concentrations remain constant.
- **Reaction quotient ($Q$):** Mass-action ratio at any instant. $Q<K$ shifts right; $Q=K$ is equilibrium ($\Delta G=0$); $Q>K$ shifts left.
- **Le Chatelier's principle:** Equilibrium shifts to partly counteract imposed changes in concentration, pressure, volume, or temperature. Only temperature changes $K$.
- **Acid-base theories:** Arrhenius: $\text{H}^+/\text{OH}^-$ producers in water. Brønsted-Lowry: $\text{H}^+$ donor/acceptor. Lewis: electron-pair acceptor/donor.
- **Conjugate pair and amphoteric hydroxide:** An acid donating $\text{H}^+$ leaves a conjugate base; a base accepting $\text{H}^+$ forms a conjugate acid. Amphoteric hydroxides ($\text{Al(OH)}_3$, $\text{Zn(OH)}_2$, $\text{Cr(OH)}_3$) react with both strong acids and bases.
- **Buffer:** Weak acid plus conjugate base (or weak base plus conjugate acid) in comparable moles. Effective within $p\text{H}=pK_a\pm 1$.
- **Equivalence vs. endpoint:** Equivalence has $n_{\text{acid}}=n_{\text{base}}$ ($p\text{H}=7$ strong/strong; $>7$ weak acid/strong base; $<7$ weak base/strong acid). Endpoint is indicator color change. At $V=V_{\text{eq}}/2$, $p\text{H}=pK_a$.
- **Common-ion effect:** Adding a shared ion suppresses molar solubility $s$ without changing $K_{sp}$. Slow anion addition precipitates whichever salt reaches its threshold first.

![[chem-4-01-integrated-rate-laws.png|420]]
*Decay curves (top) and linear diagnostic plots (bottom) for zero-, first-, and second-order reactions.*

![[chem-4-02-arrhenius-energy-profile.png|420]]
*Catalyst lowering $E_a$ without changing $\Delta H$ (left) and higher temperature raising collisions above $E_a$ (right).*

## 2. Formulas

**Reaction rate and differential law** ($N=m+n$; $r$ in $\text{M}\cdot\text{s}^{-1}$): $$r=-\frac{1}{a}\frac{d[A]}{dt}=+\frac{1}{c}\frac{d[C]}{dt}, \quad r=k[A]^m[B]^n, \quad [k]=\text{M}^{1-N}\cdot\text{s}^{-1}$$

| Order | Integrated Law | Linear Plot (Slope) | $t_{1/2}$ | Units of $k$ |
| :---- | :---- | :---- | :---- | :---- |
| Zero | $[A]=[A]_0-kt$ | $[A]$ vs. $t$ ($-k$) | $[A]_0/(2k)$ | $\text{M}\cdot\text{s}^{-1}$ |
| First | $\ln([A]_0/[A])=kt$ | $\ln[A]$ vs. $t$ ($-k$) | $\ln 2/k$ | $\text{s}^{-1}$ |
| Second | $1/[A]-1/[A]_0=kt$ | $1/[A]$ vs. $t$ ($+k$) | $1/(k[A]_0)$ | $\text{M}^{-1}\cdot\text{s}^{-1}$ |

**Arrhenius** ($E_a$ in $\text{J/mol}$, $R=8.314\text{ J/(mol}\cdot\text{K)}$, $T$ in $\text{K}$): $$k=Ae^{-E_a/(RT)}, \qquad \ln!\left(\frac{k_2}{k_1}\right)=\frac{E_a}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$$

**Equilibrium** (omit pure solids/liquids; $R=0.08206\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$ for $K_p$): $$K_c=\frac{[C]^c[D]^d}{[A]^a[B]^b}, \quad K_p=K_c(RT)^{\Delta n_{\text{gas}}}, \quad \Delta G^\circ=-RT\ln K$$ Manipulations: reverse $\to 1/K$; multiply by $n\to K^n$; add reactions $\to K_1K_2$.

![[chem-4-03-equilibrium-q-vs-k.png|420]]
*Approach to dynamic equilibrium ($r_f=r_r$) and shift direction from $Q$ vs. $K$.*

**Acids, bases, and buffers** ($25\ ^\circ\text{C}$, $K_w=1.0\times 10^{-14}$): $$K_w=[\text{H}^+][\text{OH}^-]=K_aK_b, \quad p\text{H}+p\text{OH}=pK_a+pK_b=14.00$$ $$p\text{H}=-\log_{10}[\text{H}^+], \quad [\text{H}^+]\approx\sqrt{K_aC_0}\quad (\text{valid if } x/C_0\le 0.05)$$ If $x/C_0>0.05$, solve $x^2+K_ax-K_aC_0=0$. Buffers (in moles, after strong acid/base neutralization): $$p\text{H}=pK_a+\log_{10}!\left(\frac{n_{\text{A}^-}}{n_{\text{HA}}}\right)$$

![[chem-4-04-ph-titration-buffer.png|420]]
*Titration curves for $25.0\text{ mL}$ of $0.100\text{ M}$ $\text{HCl}$ and $\text{CH}_3\text{COOH}$ with $0.100\text{ M}$ $\text{NaOH}$.*

**Solubility product** ($s$ in $\text{mol/L}$): $$K_{sp}=[M^{b+}]^a[X^{a-}]^b$$ Forms: $1:1\to s^2$; $1:2/2:1\to 4s^3$; $1:3\to 27s^4$; $2:3\to 108s^5$. Precipitates if $Q_{sp}>K_{sp}$ (after dilution).

![[chem-4-05-ksp-precipitation.png|420]]
*$Q_{sp}$ vs. $K_{sp}$ regimes (left) and common-ion suppression of $\text{Ca(OH)}_2$ in $\text{NaOH}$ (right).*

## 3. Worked answers

**1. Initial rates ($2\text{NO}+\text{O}_2\to 2\text{NO}_2$, $25\ ^\circ\text{C}$).** Run 1: $(0.010,0.010,0.00710)$; Run 2: $(0.020,0.010,0.02840)$; Run 3: $(0.010,0.030,0.02130\text{ M}\cdot\text{s}^{-1})$. $0.02840/0.00710=4.00=2^m\implies m=2$; $0.02130/0.00710=3.00=3^n\implies n=1$ $k=0.00710/[(0.010)^2(0.010)]=\boxed{7.10\times 10^3\text{ M}^{-2}\cdot\text{s}^{-1}}$ At $(0.025,0.020\text{ M})$: $r=(7.10\times 10^3)(0.025)^2(0.020)=\boxed{0.0888\text{ M}\cdot\text{s}^{-1}}$ $d[\text{NO}_2]/dt=2(0.08875)=\boxed{0.178\text{ M}\cdot\text{s}^{-1}}$

**2. Integrated kinetics.** (A) 1st-order $\text{N}_2\text{O}_5$: $k=4.80\times 10^{-4}\text{ s}^{-1}$, $[A]_0=0.400\text{ M}$. $t_{1/2}=\ln 2/(4.80\times 10^{-4}\text{ s}^{-1})=\boxed{1444\text{ s}\ (24.1\text{ min})}$ At $30.0\text{ min}=1800\text{ s}$: $[A]=0.400e^{-(4.80\times 10^{-4})(1800)}=\boxed{0.169\text{ M}}$ $75\%$ decomposed: $t=\ln(4)/(4.80\times 10^{-4}\text{ s}^{-1})=\boxed{2888\text{ s}\ (48.1\text{ min})}$ (B) 2nd-order $\text{NO}_2$: $k=0.540\text{ M}^{-1}\cdot\text{s}^{-1}$, $[A]0=0.0200\text{ M}$. $t{1/2,1}=1/[(0.540)(0.0200)]=\boxed{92.6\text{ s}}$ $1/[A]=1/0.0200+(0.540)(120)=114.8\text{ M}^{-1}\implies [A]=\boxed{0.00871\text{ M}}$ $t_{1/2,2}=1/[(0.540)(0.0100)]=\boxed{185.2\text{ s}}$

**3. Two-point Arrhenius.** $k_1=2.50\times 10^{-3}\text{ s}^{-1}$ ($298.15\text{ K}$), $k_2=3.20\times 10^{-2}\text{ s}^{-1}$ ($328.15\text{ K}$), $T_3=348.15\text{ K}$. $\ln(3.20\times 10^{-2}/2.50\times 10^{-3})=(E_a/8.314)(1/298.15-1/328.15)$ $E_a=(2.54945\times 8.314)/(3.0663\times 10^{-4})=69{,}126\text{ J/mol}=\boxed{69.1\text{ kJ/mol}}$ $A=(2.50\times 10^{-3})\exp[69{,}126/(8.314\times 298.15)]=\boxed{3.23\times 10^9\text{ s}^{-1}}$ $k_3=(2.50\times 10^{-3})\exp[(69{,}126/8.314)(1/298.15-1/348.15)]=\boxed{0.137\text{ s}^{-1}}$

**4. ICE table and $K_p$ ($\text{N}_2\text{O}_4\rightleftharpoons 2\text{NO}_2$, $373.15\text{ K}$).** $0.500\text{ mol}$ in $2.00\text{ L}$ ($[\text{N}_2\text{O}_4]_0=0.250\text{ M}$), $K_c=0.212$. $0.212=(2x)^2/(0.250-x)\implies 4x^2+0.212x-0.0530=0\implies x=0.09162\text{ M}$ $[\text{N}_2\text{O}_4]_{\text{eq}}=\boxed{0.158\text{ M}}$, $[\text{NO}_2]_{\text{eq}}=\boxed{0.183\text{ M}}$ $K_p=(0.212)(0.08206\times 373.15)^1=\boxed{6.49\text{ atm}}$

**5. Haber-Bosch $K_c$ and $Q_c$ ($\text{N}_2+3\text{H}_2\rightleftharpoons 2\text{NH}_3$).** Eq.: $[\text{N}_2]=0.50$, $[\text{H}_2]=1.00$, $[\text{NH}_3]=0.80\text{ M}$; spike $[\text{N}_2]\to 1.00\text{ M}$. $K_c=(0.80)^2/[(0.50)(1.00)^3]=\boxed{1.28\text{ M}^{-2}}$ $Q_c=(0.80)^2/[(1.00)(1.00)^3]=\boxed{0.640\text{ M}^{-2}<K_c\ (\text{right})}$

**6. Weak acid $p\text{H}$ ($\text{CH}_3\text{COOH}$, $K_a=1.8\times 10^{-5}$).** (a) $C_0=0.150\text{ M}$: $x\approx\sqrt{(1.8\times 10^{-5})(0.150)}=1.643\times 10^{-3}\text{ M}$ ($1.10\%\le 5\%$) $p\text{H}=\boxed{2.78}$, $p\text{OH}=\boxed{11.22}$ (b) $C_0=0.0010\text{ M}$: $x_{\text{approx}}=1.342\times 10^{-4}\text{ M}$ ($13.4\%>5\%$, quadratic) $x^2+(1.8\times 10^{-5})x-1.8\times 10^{-8}=0\implies x=1.255\times 10^{-4}\text{ M}$ ($12.5\%$) $p\text{H}=\boxed{3.90}$, $p\text{OH}=\boxed{10.10}$

**7. Buffer $p\text{H}$ ($1.00\text{ L}$, $0.250\text{ mol}$ $\text{HA}$, $0.300\text{ mol}$ $\text{A}^-$, $pK_a=4.7447$).** $p\text{H}_0=4.7447+\log_{10}(0.300/0.250)=\boxed{4.82}$ Add $0.050\text{ mol}$ $\text{HCl}$: $n_{\text{HA}}=0.300\text{ mol}$, $n_{\text{A}^-}=0.250\text{ mol}$ $p\text{H}_1=4.7447+\log_{10}(0.250/0.300)=\boxed{4.67}$ ($\Delta p\text{H}=-0.16$; water drops to $1.30$, $\Delta p\text{H}=-5.70$).

**8. $K_{sp}$ ($\text{Ca(OH)}_2$, $K_{sp}=5.5\times 10^{-6}$).** (a) Pure water: $s=(5.5\times 10^{-6}/4)^{1/3}=\boxed{1.11\times 10^{-2}\text{ M}}$ $[\text{OH}^-]=2s=0.02224\text{ M}\implies p\text{OH}=1.65\implies p\text{H}=\boxed{12.35}$ (b) In $0.100\text{ M}$ $\text{NaOH}$: $s'=(5.5\times 10^{-6})/(0.100)^2=\boxed{5.50\times 10^{-4}\text{ M}}$ ($2s'/0.100=1.1\%$) (c) Mix $100\text{ mL}$ $0.020\text{ M}$ $\text{CaCl}_2$ + $100\text{ mL}$ $0.040\text{ M}$ $\text{NaOH}$ ($V=200\text{ mL}$): $Q_{sp}=(0.0100)(0.0200)^2=\boxed{4.00\times 10^{-6}<K_{sp}\ (\text{no precipitate})}$

## 4. Traps

- **Rate orders:** Take $m,n$ from initial-rate data or an elementary step, not balanced coefficients.
- **Species rate vs. reaction rate:** For $2A\to B$, $r=-\frac{1}{2}d[A]/dt=+d[B]/dt$.
- **Second-order half-life:** Only first-order $t_{1/2}$ is constant; second-order $t_{1/2}$ doubles each cycle.
- **Arrhenius units/signs:** Use Kelvin, $E_a$ in $\text{J/mol}$ with $R=8.314$, and $(1/T_1-1/T_2)$ with $\ln(k_2/k_1)$.
- **Board MCQ (pressure):** *"All affect reaction rate EXCEPT..."* keys **pressure** (gas rates rise only indirectly via $P/(RT)$).
- **Board MCQ (temperature):** Rigorous kinetics credits collisions with $E\ge E_a$; some MESL MCQs key *"collide more frequently"* when $E_a$ is absent.
- **Catalyst and equilibrium:** Speeds approach only; never shifts equilibrium or changes $K$.
- **Solids/liquids in $K$:** Omit from $K_c$, $K_p$, $Q$, and $\Delta n_{\text{gas}}$.
- **Inert gas:** Constant $V$ gives no shift; constant $P$ shifts toward more gas moles.
- **Conjugate pairs:** Acid donating $\text{H}^+$ makes a conjugate base; base accepting $\text{H}^+$ makes a conjugate acid.
- **Missing the $5\%$ check:** Weak acids with $C_0/K_a<400$ need the quadratic. Never use Henderson-Hasselbalch on a pure weak acid.
- **Omitting dilution in $Q_{sp}$:** Scale ions by $V_i/(V_1+V_2)$ before checking $Q_{sp}$ vs. $K_{sp}$. Keep coefficients in $4s^3,27s^4,108s^5$.
