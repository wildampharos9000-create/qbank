---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Thermochemistry, electrochemistry & nuclear chemistry"
drill: chem-nuclear-chemistry-and-radiochemistry
board-subject: MESL
tags:
  - chemistry-for-engineers
  - nuclear-chemistry
  - radioactive-decay
  - binding-energy
  - nuclear-fission
  - reviewer
---

# Nuclear Chemistry and Radiochemistry - Reviewer

> [!abstract] What this lesson asks for
> - Contrast nuclear and chemical reactions, distinguish the 12 elementary fermions from composite nucleons, and predict decay modes from the $N/Z$ belt of stability.
> - Balance $\alpha$, $\beta^-$, $\beta^+$, electron capture, $\gamma$, and artificial transmutation equations.
> - Compute $\lambda$, $t_{1/2}$, remaining mass, activity ($\text{Bq}/\text{Ci}$), and $^{14}\text{C}$ or $\text{U-Pb}$ radiometric ages.
> - Calculate mass defect $\Delta m$ from neutral atomic masses, binding energy ($BE$, $BE/A$), and fission or fusion $Q$-values.
> - Explain nuclear cross sections, fission criticality ($k_{\text{eff}}$), reactor core roles, and D-T fusion.
> - Compute absorbed dose ($\text{Gy}/\text{rad}$) and equivalent dose ($\text{Sv}/\text{rem}$) using $w_R$.

Full treatment, derivations, and self-checks: [[Nuclear Chemistry and Radiochemistry]].

## 1. Terms

- **Nuclear vs. chemical reaction:** Chemical reactions rearrange valence electrons ($10^2\text{ to }10^3\text{ kJ/mol}$), conserve $Z$, and depend on temperature and catalysts. Nuclear reactions alter nucleons ($10^8\text{ to }10^{10}\text{ kJ/mol}$), change $Z$ (transmutation), depend on isotope ($A,Z$), and have decay rates unaffected by temperature, pressure, or chemical bonding.
- **Nuclide (${}^A_Z\text{X}$):** $Z$ is proton count, $N$ is neutron count, $A=Z+N$ is mass number.
- **Elementary fermions vs. nucleons:** The Standard Model has 12 elementary matter particles: 6 quarks and 6 leptons (electron, muon, tau, three neutrinos). Protons ($uud$) and neutrons ($udd$) are composite hadrons bound by the short-range strong nuclear force ($\sim 1\text{ to }3\text{ fm}$).
- **Belt of stability and magic numbers:** Light stable nuclides ($Z\le 20$) follow $N/Z\approx 1.0$; heavy nuclides rise to $N/Z=1.537$ at ${}^{208}_{82}\text{Pb}$. All nuclides with $Z>82$ are radioactive.[^1] Magic numbers ($2,8,20,28,50,82$; $N=126$) mark closed shells; doubly magic examples are ${}^4_2\text{He}$, ${}^{16}8\text{O}$, ${}^{40}{20}\text{Ca}$, and ${}^{208}_{82}\text{Pb}$.

| Mode | Particle | Transformation | Shift | Region |
| :---- | :---- | :---- | :---- | :---- |
| **Alpha ($\alpha$)** | ${}^4_2\text{He}$ emitted | ${}^A_Z\text{X}\to{}^{A-4}_{Z-2}\text{Y}+{}^4_2\text{He}$ | $\Delta Z=-2,\Delta N=-2$ | $Z>82$ |
| **Beta-minus ($\beta^-$)** | ${}^0_{-1}e+\bar{\nu}_e$ | $n\to p+e^-+\bar{\nu}_e$ | $\Delta Z=+1,\Delta N=-1$ | Above belt |
| **Beta-plus ($\beta^+$)** | ${}^0_{+1}e+\nu_e$ | $p\to n+e^++\nu_e$ | $\Delta Z=-1,\Delta N=+1$ | Below belt ($\Delta M>2m_e$) |
| **Electron capture** | Inner ${}^0_{-1}e$ captured | $p+e^-\to n+\nu_e$ | $\Delta Z=-1,\Delta N=+1$ | Below belt ($\Delta M<2m_e$) |
| **Gamma ($\gamma$)** | ${}^0_0\gamma$ photon | ${}^A_Z\text{X}^*\to{}^A_Z\text{X}+{}^0_0\gamma$ | $\Delta Z=0,\Delta N=0$ | Excited nucleus |

![[chem-6-01-band-of-stability.png|420]]
*Nuclear belt of stability ($N$ vs. $Z$) and preferred decay modes. Source pack, Sec. 1.2.*

- **Artificial transmutation:** Bombarding nuclei to make new elements, e.g., ${}^{14}_7\text{N}+{}^4_2\text{He}\to{}^{17}_8\text{O}+{}^1_1\text{p}$ and ${}^{10}_5\text{B}+{}^1_0\text{n}\to{}^7_3\text{Li}+{}^4_2\text{He}$.
- **Calutron vs. isotron:** Both sort isotopes by $m/q$. A calutron bends ions in a uniform magnetic field ($r=mv/(qB)$); an isotron sorts ions electrically with pulsed or alternating electric fields.
- **Decay constant ($\lambda$), activity ($A$), half-life ($t_{1/2}$):** First-order kinetics. $\lambda$ is decay probability per unit time; $A=\lambda N$ is disintegrations per second; $t_{1/2}$ is the constant time for $N$, $m$, or $A$ to halve.
- **Mass defect ($\Delta m$) and $BE/A$:** Mass difference between free nucleons and the bound nucleus. $BE/A$ peaks at ${}^{62}\text{Ni}$ ($8.795\text{ MeV}$) and ${}^{56}\text{Fe}$ ($8.790\text{ MeV}$); fusion of light nuclei and fission of heavy nuclei move products upward on the curve.
- **Nuclear cross section ($\sigma$):** Effective target area per nucleus in barns ($1\text{ b}=10^{-28}\text{ m}^2=10^{-24}\text{ cm}^2$). Neutron interactions are scattering ($\sigma_s$) and absorption ($\sigma_a$: capture and fission). Fusion is not a neutron interaction.
- **Critical mass and $k_{\text{eff}}$:** Minimum fissile mass/geometry where neutron production balances leakage and absorption. $k_{\text{eff}}<1$ subcritical, $k_{\text{eff}}=1$ critical (steady power), $k_{\text{eff}}>1$ supercritical.
- **Reactor core materials:** Fuel is $\text{UO}_2$ enriched to $3\text{ to }5\%\ {}^{235}\text{U}$ (natural uranium: $0.72\%\ {}^{235}\text{U}$, $99.27\%\ {}^{238}\text{U}$; fertile ${}^{238}\text{U}$ breeds ${}^{239}\text{Pu}$). Moderators ($\text{H}_2\text{O}$, $\text{D}_2\text{O}$, $\text{C}$, $\text{Be}$) slow $\sim 2\text{ MeV}$ neutrons to $\sim 0.025\text{ eV}$ thermal speeds.[^2] Control rods ($\text{B}$, $\text{Cd}$, $\text{Hf}$) absorb surplus neutrons. Coolants ($\text{H}_2\text{O}$, $\text{CO}_2/\text{He}$, liquid $\text{Na}$) remove heat inside steel thermal and concrete biological shields.
- **Nuclear fusion:** Joining light nuclei, mainly D-T (${}^2_1\text{H}+{}^3_1\text{H}\to{}^4_2\text{He}+{}^1_0\text{n}+17.59\text{ MeV}$), requiring plasma above $\sim 10^8\text{ K}$ to cross the Coulomb barrier.
- **Radiation units:** Activity uses $\text{Bq}$ ($1\text{ s}^{-1}$) and $\text{Ci}$. Absorbed dose ($D=E/m$) uses $\text{Gy}$ ($1\text{ J/kg}$) and $\text{rad}$. Equivalent dose ($H=Dw_R$) uses $\text{Sv}$ ($1\text{ J/kg}$) and $\text{rem}$.

>
> [!tip] Quick fact Weighting factors $w_R$: photons ($X,\gamma$) and $\beta^\pm$ have $w_R=1$; protons $2$; neutrons $5\text{ to }20$; $\alpha$ particles and fission fragments $20$.

![[chem-6-04-fission-chain-reaction.png|420]]
*Induced ${}^{235}\text{U}$ fission chain reaction, moderation, control-rod absorption, and $k_{\text{eff}}$ regimes. Source pack, Sec. 4.1.*

## 2. Formulas

Nuclear balancing: $$\sum A_{\text{reactants}}=\sum A_{\text{products}}, \qquad \sum Z_{\text{reactants}}=\sum Z_{\text{products}}$$

First-order decay ($\tau=1/\lambda\approx 1.4427,t_{1/2}$, $N_A=6.02214\times 10^{23}\text{ mol}^{-1}$, $1\text{ Ci}=3.7\times 10^{10}\text{ Bq}$): $$\lambda=\frac{\ln 2}{t_{1/2}}\approx\frac{0.69315}{t_{1/2}}, \qquad \frac{N(t)}{N_0}=\frac{m(t)}{m_0}=\frac{A(t)}{A_0}=e^{-\lambda t}=\left(\frac{1}{2}\right)^{t/t_{1/2}}, \qquad A=\lambda N=\lambda\frac{m}{M}N_A$$

![[chem-6-02-radioactive-decay-curve.png|420]]
*Exponential decay vs. daughter buildup (left) and linearized ${}^{14}\text{C}$ plot (right). Source pack, Sec. 2.1.*

Radiometric dating (${}^{14}\text{C}$: $t_{1/2}=5730\text{ yr}$, $A_0\approx 15.3\text{ dpm/g C}$; ${}^{238}\text{U}$ to ${}^{206}\text{Pb}$: $t_{1/2}=4.468\times 10^9\text{ yr}$, $N$ in moles/atoms): $$t=\frac{t_{1/2}}{\ln 2}\ln!\left(\frac{A_0}{A(t)}\right), \qquad t=\frac{t_{1/2}}{\ln 2}\ln!\left(1+\frac{N_{\text{daughter}}}{N_{\text{parent}}}\right)=\frac{t_{1/2}}{\ln 2}\ln!\left(1+\frac{m_{\text{Pb}}/M_{\text{Pb}}}{m_{\text{U}}/M_{\text{U}}}\right)$$

Mass defect, binding energy, and $Q$-value (neutral $M_{\text{atom}}$ with $m({}^1_1\text{H})=1.007825\text{ u}$, $m_n=1.008665\text{ u}$; bare $m_p=1.007276\text{ u}$ only with bare nuclear mass; $1\text{ u}=1.66054\times 10^{-27}\text{ kg}\equiv 931.494\text{ MeV}$; $1\text{ MeV}=1.60218\times 10^{-13}\text{ J}$): $$\Delta m=Z m({}^1_1\text{H})+N m_n-M_{\text{atom}}, \qquad BE=\Delta m,c^2=(\Delta m\text{ in u})(931.494\text{ MeV/u})$$ $$Q=\left(\sum M_{\text{reactants}}-\sum M_{\text{products}}\right)(931.494\text{ MeV/u}), \qquad E_{\text{g}}=\frac{N_A}{M_{\text{fuel}}}Q_{\text{J}}$$

![[chem-6-03-binding-energy-curve.png|420]]
*Binding energy per nucleon ($BE/A$) vs. $A$, peaking at ${}^{56}\text{Fe}$ ($8.79\text{ MeV}$) and ${}^{62}\text{Ni}$ ($8.795\text{ MeV}$). Source pack, Sec. 3.2.*

Cross sections, criticality, and radiation dose ($1\text{ Gy}=100\text{ rad}$, $1\text{ Sv}=100\text{ rem}$): $$\sigma_t=\sigma_a+\sigma_s, \qquad k_{\text{eff}}=\frac{N_{\text{fiss},i+1}}{N_{\text{fiss},i}}, \qquad D=\frac{E}{m}, \qquad H=\sum_R D_R,w_R$$

## 3. Worked answers

**1. Nuclear balancing.** (a) ${}^{238}_{92}\text{U}\to\text{X}+{}^4_2\text{He}$: $A=238-4=234$, $Z=92-2=90\implies\boxed{{}^{234}_{90}\text{Th}}$ (b) ${}^{234}_{90}\text{Th}\to\text{Y}+{}^0_{-1}e+\bar{\nu}_e$: $A=234$, $Z=90-(-1)=91\implies\boxed{{}^{234}_{91}\text{Pa}}$ (c) ${}^{18}_9\text{F}\to\text{Z}1+{}^0{+1}e+\nu_e$: $A=18,Z=8\implies\boxed{{}^{18}8\text{O}}$; ${}^7_4\text{Be}+{}^0{-1}e\to\text{Z}2+\nu_e$: $A=7,Z=3\implies\boxed{{}^7_3\text{Li}}$ (d) ${}^{27}{13}\text{Al}+{}^4_2\text{He}\to{}^{30}_{15}\text{P}+\text{W}$: $A=31-30=1$, $Z=15-15=0\implies\boxed{{}^1_0\text{n}}$

**2. ${}^{131}\text{I}$ decay** ($m_0=20.0\text{ mg}$, $t_{1/2}=8.02\text{ d}$, $M=130.91\text{ g/mol}$). (a) $\lambda=\ln 2/8.02\text{ d}=\boxed{0.08643\text{ day}^{-1}}$; $\lambda_s=\ln 2/(8.02\times 86{,}400\text{ s})=\boxed{1.000\times 10^{-6}\text{ s}^{-1}}$ (b) $m(24.06\text{ d})=20.0\text{ mg}\times(1/2)^3=\boxed{2.50\text{ mg}}$; $m(30.0\text{ d})=20.0,e^{-(0.086427)(30.0)}=\boxed{1.50\text{ mg}}$ (c) $N_0=\frac{20.0\times 10^{-3}\text{ g}}{130.91\text{ g/mol}}(6.02214\times 10^{23})=9.2007\times 10^{19}\text{ nuclei}$ $A_0=(1.0003\times 10^{-6}\text{ s}^{-1})(9.2007\times 10^{19})=\boxed{9.20\times 10^{13}\text{ Bq}}=\boxed{2{,}487\text{ Ci}}$ (d) $t=\ln(1/0.010)/0.086427\text{ d}^{-1}=\boxed{53.3\text{ days}}$

**3. Radiometric dating** ((a) ${}^{14}\text{C}$: $A=10.2, A_0=15.3\text{ dpm/g C}$; (b) zircon: $1.20\text{ mg}\ {}^{238}\text{U}$, $0.350\text{ mg}\ {}^{206}\text{Pb}$). (a) $\lambda_{14}=\ln 2/5730\text{ yr}=1.20968\times 10^{-4}\text{ yr}^{-1}$ $t=\ln(15.3/10.2)/(1.20968\times 10^{-4}\text{ yr}^{-1})=\boxed{3{,}352\text{ yr}}$ (b) $N_{\text{Pb}}/N_{\text{U}}=(0.350/205.97)/(1.20/238.05)=0.33709$ $\lambda_{238}=\ln 2/(4.468\times 10^9\text{ yr})=1.55136\times 10^{-10}\text{ yr}^{-1}$ $t=\ln(1+0.33709)/(1.55136\times 10^{-10}\text{ yr}^{-1})=\boxed{1.87\times 10^9\text{ yr}}$

**4. Mass defect and $BE/A$** ($M({}^4\text{He})=4.002603\text{ u}$, $M({}^{56}\text{Fe})=55.934938\text{ u}$). (a) $\Delta m_{\text{He}}=2(1.007825)+2(1.008665)-4.002603=\boxed{0.030377\text{ u}}$ ($5.044\times 10^{-29}\text{ kg}$) $BE_{\text{He}}=(0.030377)(931.494)=\boxed{28.30\text{ MeV}}$; $BE/A=28.296/4=\boxed{7.074\text{ MeV/nucleon}}$ (b) $\Delta m_{\text{Fe}}=26(1.007825)+30(1.008665)-55.934938=\boxed{0.52846\text{ u}}$ $BE_{\text{Fe}}=(0.528462)(931.494)=\boxed{492.3\text{ MeV}}$; $BE/A=492.259/56=\boxed{8.790\text{ MeV/nucleon}}$

**5. ${}^{235}\text{U}$ fission** (${}^{235}\text{U}+n\to{}^{141}\text{Ba}+{}^{92}\text{Kr}+3n$; $1{,}000\text{ MW}_{\text{th}}$; coal $30\text{ MJ/kg}$). (a) $\Delta m=(235.043930+1.008665)-(140.914412+91.926156+3.025995)=0.186032\text{ u}$ $Q=(0.186032)(931.494)=\boxed{173.3\text{ MeV}}=\boxed{2.776\times 10^{-11}\text{ J/fission}}$ (b) $E_{\text{g}}=\frac{6.02214\times 10^{23}}{235.0439\text{ g/mol}}(2.7764\times 10^{-11}\text{ J})=\boxed{71.13\text{ GJ/g}}=\boxed{71.13\text{ TJ/kg}}$ ($2.37\times 10^6\times$ coal) (c) $m_{\text{day}}=\frac{(1{,}000\times 10^6\text{ J/s})(86{,}400\text{ s/d})}{7.1135\times 10^{13}\text{ J/kg}}=\boxed{1.215\text{ kg/day}}$ ($\sim 1.05\text{ kg/day}$ at $200\text{ MeV}$ total)

**6. D-T fusion** ($M({}^2\text{H})=2.014102\text{ u}$, $M({}^3\text{H})=3.016049\text{ u}$). (a) $\Delta m=(2.014102+3.016049)-(4.002603+1.008665)=0.018883\text{ u}$ $Q=(0.018883)(931.494)=\boxed{17.59\text{ MeV}}=\boxed{2.818\times 10^{-12}\text{ J}}$ (b) $E_{\text{g,DT}}=\frac{6.02214\times 10^{23}}{5.030151\text{ g/mol}}(2.8181\times 10^{-12}\text{ J})=\boxed{337.4\text{ GJ/g}}$ ($\boxed{4.74\times}$ ${}^{235}\text{U}$ fission)

**7. Radiation dose** ($m=70.0\text{ kg}$, $E_\gamma=0.084\text{ J}$ with $w_R=1$, $D_\alpha=0.0050\text{ Gy}$ with $w_R=20$). (a) $D_\gamma=0.084\text{ J}/70.0\text{ kg}=\boxed{1.20\times 10^{-3}\text{ Gy}}=\boxed{0.120\text{ rad}}$ (b) $H_\gamma=(0.00120\text{ Gy})(1)=\boxed{1.20\text{ mSv}}$ ($0.120\text{ rem}$); $H_\alpha=(0.0050\text{ Gy})(20)=\boxed{100.0\text{ mSv}}$ ($10.0\text{ rem}$) (c) $H_{\text{total}}=1.20+100.0=\boxed{101.2\text{ mSv}}=\boxed{10.12\text{ rem}}$

## 4. Traps

- **Calling nucleons elementary:** Standard Model has 12 elementary fermions (6 quarks + 6 leptons); protons and neutrons are composite hadrons.
- **Sign error in $\beta^-$ and EC:** Emitting ${}^0_{-1}e$ raises $Z$ by $+1$. Electron capture puts ${}^0_{-1}e$ on the reactant side, lowering $Z$ by $-1$.
- **Assuming $T$ or $P$ changes decay rate:** $\lambda$ and $t_{1/2}$ are independent of temperature, pressure, and chemical bonding.
- **Wrong time units in $A=\lambda N$:** Convert $t_{1/2}$ to seconds for $\text{Bq}$ ($\text{s}^{-1}$) or $\text{Ci}$; separate fraction remaining ($N/N_0$) from fraction decayed ($1-N/N_0$).
- **Raw mass ratio in $\text{U-Pb}$ dating:** Convert $m_{\text{Pb}}$ and $m_{\text{U}}$ to moles first ($205.97<238.05$), and use $\ln(1+N_{\text{Pb}}/N_{\text{U}})$.
- **Mixing $m_p$ with neutral $M_{\text{atom}}$:** Pair neutral $M_{\text{atom}}$ with $m({}^1_1\text{H})=1.007825\text{ u}$ so $Zm_e$ cancels.
- **Zero mass defect for ${}^{12}\text{C}$:** $12.000000\text{ u}$ is the bound atomic mass; $\Delta m=6m({}^1_1\text{H})+6m_n-12=0.098940\text{ u}$ ($92.16\text{ MeV}$).
- **Listing fusion as a neutron interaction:** Neutron interactions are scattering, absorption/capture, and fission ($\sigma_t=\sigma_a+\sigma_s$); fusion merges two light charged nuclei.
- **Swapping calutron and isotron:** Calutrons use a magnetic field; isotrons use synchronized electric fields.
- **Confusing moderators and control rods:** Moderators ($\text{H}_2\text{O},\text{D}_2\text{O},\text{C}$) slow fast neutrons; control rods ($\text{B},\text{Cd},\text{Hf}$) absorb neutrons to hold $k_{\text{eff}}=1$.
- **Inverting the factor of 100 in dose units:** $1\text{ Gy}=100\text{ rad}$ and $1\text{ Sv}=100\text{ rem}$; numeric values in $\text{rad}$ or $\text{rem}$ are $100\times$ larger.

[^1]: ${}^{209}_{83}\text{Bi}$ undergoes $\alpha$ decay with $t_{1/2}\approx 1.9\times 10^{19}\text{ yr}$; lead ($Z=82$) is the heaviest truly stable element.

[^2]: Capote & Mandawe (Ch. 14, p. 573) list only carbon and beryllium as moderators; commercial reactors predominantly use light water ($\text{H}_2\text{O}$) or heavy water ($\text{D}_2\text{O}$) alongside graphite.
