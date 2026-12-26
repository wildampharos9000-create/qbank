---
type: drill-set
generated: drill_to_md
drill: chem-nuclear-chemistry-and-radiochemistry
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Chemistry for Engineers
semester: 1st Year - 1st Semester
topic: "Nuclear Chemistry and Radiochemistry"
companion: "[[Nuclear Chemistry and Radiochemistry - Reviewer]]"
tags:
  - drill
---
# Nuclear Chemistry and Radiochemistry - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Nuclear Chemistry and Radiochemistry - Reviewer]].

## Formulas from memory

> [!question]- NCRF1. Relation among mass number $A$, atomic number $Z$, and neutron number $N$ for a nuclide ${}^A_Z\text{X}$
> $$A = Z + N$$ where $Z$ is the proton count, $N$ is the neutron count, and $A$ is the total nucleon count.

> [!question]- NCRF2. Decay constant $\lambda$ from half-life $t_{1/2}$, and mean lifetime $\tau$
> $$\lambda = \frac{\ln 2}{t_{1/2}} \approx \frac{0.69315}{t_{1/2}}, \qquad \tau = \frac{1}{\lambda} = \frac{t_{1/2}}{\ln 2} \approx 1.4427\,t_{1/2}$$

> [!question]- NCRF3. First-order radioactive decay law in both exponential and half-life forms
> $$\frac{N(t)}{N_0} = \frac{m(t)}{m_0} = \frac{A(t)}{A_0} = e^{-\lambda t} = \left(\frac{1}{2}\right)^{t/t_{1/2}}$$

> [!question]- NCRF4. Radioactive activity $A$ from decay constant $\lambda$, sample mass $m$, and molar mass $M$, plus the curie-to-becquerel conversion
> $$A = \lambda N = \lambda \frac{m}{M} N_A$$ with $\lambda$ in $\text{s}^{-1}$ giving $A$ in $\text{Bq}$ ($1\text{ s}^{-1}$), and $1\text{ Ci} = 3.7 \times 10^{10}\text{ Bq}$.

> [!question]- NCRF5. Carbon-14 radiometric dating age $t$ from living specific activity $A_0$ and sample activity $A(t)$
> $$t = \frac{t_{1/2}}{\ln 2} \ln\left(\frac{A_0}{A(t)}\right)$$ with $t_{1/2} = 5730\text{ yr}$ and $A_0 \approx 15.3\text{ disintegrations/(min}\cdot\text{g C)}$.

> [!question]- NCRF6. Uranium-lead ($^{238}\text{U} \to {}^{206}\text{Pb}$) geological age $t$ from measured masses $m_{\text{U}}$ and $m_{\text{Pb}}$
> $$t = \frac{t_{1/2}}{\ln 2} \ln\left(1 + \frac{N_{\text{Pb}}}{N_{\text{U}}}\right) = \frac{t_{1/2}}{\ln 2} \ln\left(1 + \frac{m_{\text{Pb}}/M_{\text{Pb}}}{m_{\text{U}}/M_{\text{U}}}\right)$$ with $t_{1/2} = 4.468 \times 10^9\text{ yr}$.

> [!question]- NCRF7. Mass defect $\Delta m$ using tabulated neutral atomic masses (and exact masses of ${}^1_1\text{H}$ and ${}^1_0\text{n}$)
> $$\Delta m = Z\,m({}^1_1\text{H}) + N\,m_n - M_{\text{atom}}$$ with $m({}^1_1\text{H}) = 1.007825\text{ u}$ and $m_n = 1.008665\text{ u}$ so the $Z$ orbital electron masses cancel.

> [!question]- NCRF8. Nuclear binding energy $BE$, binding energy per nucleon $BE/A$, and the energy equivalent of $1\text{ u}$
> $$BE = \Delta m\,c^2, \qquad \frac{BE}{A} = \frac{\Delta m\,c^2}{A}$$ with $1\text{ u} = 1.66054 \times 10^{-27}\text{ kg} \equiv 931.494\text{ MeV}$.

> [!question]- NCRF9. Nuclear reaction $Q$-value from neutral atomic masses and the $\text{MeV}$-to-joule conversion
> $$Q = \left(\sum M_{\text{reactants}} - \sum M_{\text{products}}\right)(931.494\text{ MeV/u})$$ with $Q > 0$ exothermic and $1\text{ MeV} = 1.60218 \times 10^{-13}\text{ J}$.

> [!question]- NCRF10. Total nuclear cross section $\sigma_t$ in terms of absorption and scattering cross sections, plus the barn unit conversion
> $$\sigma_t = \sigma_a + \sigma_s, \qquad 1\text{ barn (b)} = 10^{-28}\text{ m}^2 = 10^{-24}\text{ cm}^2$$

> [!question]- NCRF11. Absorbed dose $D$, equivalent dose $H$, and the exact $\text{Gy}/\text{rad}$ and $\text{Sv}/\text{rem}$ conversions
> $$D = \frac{E}{m}\text{ (Gy = J/kg)}, \qquad H = \sum D_R\,w_R\text{ (Sv = J/kg)}$$ with $1\text{ Gy} = 100\text{ rad}$ and $1\text{ Sv} = 100\text{ rem}$.


## Problems with fresh numbers

### NCRP1

A heavy parent nuclide with mass number $A_0 = 235$ and atomic number $Z_0 = 94$ undergoes a decay chain consisting of $3$ alpha ($\alpha$) emissions and $3$ beta-minus ($\beta^-$) emissions.

> [!question]- Part 1. Find the mass number $A_d$, atomic number $Z_d$, and neutron number $N_d$ of the resulting daughter nuclide.
> **Hint**
>
> Each $\alpha$ removes $4$ from $A$ and $2$ from $Z$; each $\beta^-$ leaves $A$ unchanged and adds $1$ to $Z$; $N_d = A_d - Z_d$.
>
> **Work**
>
> $A_d = 235 - 4(3) = 223$, $Z_d = 94 - 2(3) + 3 = 91$, $N_d = 223 - 91 = 132$.
>
> **Answer:** $A_d = 223.0$; $Z_d = 91.00$; $N_d = 132.0$

### NCRP2

A medical radioisotope sample has an initial mass $m_0 = 7.5\text{ mg}$, half-life $t_{1/2} = 14.50\text{ days}$, and isotopic molar mass $M = 222.02\text{ g/mol}$. Use $N_A = 6.0221 \times 10^{23}\text{ mol}^{-1}$, $1\text{ day} = 86{,}400\text{ s}$, and $1\text{ Ci} = 3.7 \times 10^{10}\text{ Bq}$.

> [!question]- Part 1. Find the decay constant $\lambda$ in $\text{day}^{-1}$ and the remaining mass $m(t)$ in $\text{mg}$ after $t = 12.5\text{ days}$.
> **Hint**
>
> $\lambda = \ln 2 / t_{1/2}$ and $m(t) = m_0 e^{-\lambda t}$.
>
> **Work**
>
> $\lambda = \ln 2 / 14.50 = 0.04780\text{ day}^{-1}$; $m(12.5\text{ d}) = (7.5)e^{-(0.04780)(12.5)} = 4.126\text{ mg}$.
>
> **Answer:** $\lambda = 0.04780$ day^-1; $m(t) = 4.126$ mg

> [!question]- Part 2. Find the initial activity $A_0$ in $\text{Ci}$.
> **Hint**
>
> Convert $\lambda$ to $\text{s}^{-1}$, compute $N_0 = (m_0/M)N_A$, then $A_0 = \lambda_s N_0 / (3.7 \times 10^{10})$.
>
> **Work**
>
> $\lambda_s = 0.04780/86400$, $A_0 = \lambda_s (m_0 \times 10^{-3}/222.02)(6.0221 \times 10^{23})/(3.7 \times 10^{10}) = 304.2\text{ Ci}$.
>
> **Answer:** $A_0 = 304.2$ Ci

> [!question]- Part 3. Find the time required for the activity to drop to $1.0\%$ of $A_0$ in days.
> **Hint**
>
> $t = \ln(A_0/A)/\lambda = \ln(100/\%)/\lambda$.
>
> **Work**
>
> $t = \ln(100/1.0) / 0.04780 = 96.34\text{ days}$.
>
> **Answer:** $t = 96.34$ days

### NCRP3

Two radiometric samples are analyzed: (a) ancient charcoal gives a specific $^{14}\text{C}$ activity of $12.0\text{ disintegrations/(min}\cdot\text{g C)}$ compared to $A_0 = 15.3\text{ disintegrations/(min}\cdot\text{g C)}$ in living wood ($t_{1/2} = 5730\text{ yr}$); (b) a closed-system zircon crystal with zero initial lead contains $2.50\text{ mg}$ of $^{238}\text{U}$ ($238.05\text{ g/mol}$) and $0.70\text{ mg}$ of radiogenic $^{206}\text{Pb}$ ($205.97\text{ g/mol}$), with $t_{1/2} = 4.468\text{ Gyr}$.

> [!question]- Part 1. Find the age of the charcoal in years.
> **Hint**
>
> $t = (5730/\ln 2)\ln(A_0/A)$.
>
> **Work**
>
> $t = (5730/\ln 2)\ln(15.3/12.0) = 2,008\text{ yr}$.
>
> **Answer:** $t_C = 2,008$ yr

> [!question]- Part 2. Find the daughter-to-parent atom ratio $N_{\text{Pb}}/N_{\text{U}}$ and the age of the zircon crystal in $\text{Gyr}$.
> **Hint**
>
> Convert masses to moles first: $N_{\text{Pb}}/N_{\text{U}} = (m_{\text{Pb}}/205.97)/(m_{\text{U}}/238.05)$, then $t = (4.468/\ln 2)\ln(1 + N_{\text{Pb}}/N_{\text{U}})$.
>
> **Work**
>
> $N_{\text{Pb}}/N_{\text{U}} = (0.70/205.97)/(2.50/238.05) = 0.3236$; $t = (4.468/\ln 2)\ln(1 + 0.3236) = 1.807\text{ Gyr}$.
>
> **Answer:** $N_{Pb}/N_U = 0.3236$; $t_{U-Pb} = 1.807$ Gyr

### NCRP4

A neutral isotope has $Z = 20$ protons, $N = 20$ neutrons ($A = 40$), and a tabulated neutral atomic mass of $M_{\text{atom}} = 39.962648\text{ u}$. Use $m({}^1_1\text{H}) = 1.007825\text{ u}$, $m_n = 1.008665\text{ u}$, and $1\text{ u} = 931.494\text{ MeV}$.

> [!question]- Part 1. Calculate the mass defect $\Delta m$ in $\text{u}$, total binding energy $BE$ in $\text{MeV}$, and binding energy per nucleon $BE/A$ in $\text{MeV/nucleon}$.
> **Hint**
>
> Use neutral atomic bookkeeping: $\Delta m = Z m({}^1_1\text{H}) + N m_n - M_{\text{atom}}$, $BE = \Delta m \times 931.494$, and $BE/A = BE/A$.
>
> **Work**
>
> $\Delta m = 20(1.007825) + 20(1.008665) - 39.962648 = 0.367152\text{ u}$; $BE = (0.367152)(931.494) = 342.00\text{ MeV}$; $BE/A = 342.00/40 = 8.550\text{ MeV/nucleon}$.
>
> **Answer:** $\Delta m = 0.367152$ u; $BE = 342.00$ MeV; $BE/A = 8.550$ MeV/nucleon

### NCRP5

An induced $^{235}\text{U}$ fission channel ($M({}^{235}\text{U}) = 235.0439\text{ g/mol}$) has a net mass defect of $\Delta m = 0.192\text{ u}$ per fission event and powers a reactor core at $1250\text{ MW}_{\text{th}}$. Use $1\text{ u} = 931.494\text{ MeV}$, $1\text{ MeV} = 1.60218 \times 10^{-13}\text{ J}$, $N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$, and $1\text{ day} = 86{,}400\text{ s}$.

> [!question]- Part 1. Find the energy released per fission $Q$ in $\text{MeV}$ and the specific fission energy $E_g$ in $\text{GJ/g}$ (numerically equal to $\text{TJ/kg}$).
> **Hint**
>
> $Q = \Delta m(931.494)$ and $E_g = (N_A / 235.0439) \times Q_{\text{J}} / 10^9$.
>
> **Work**
>
> $Q = (0.192)(931.494) = 178.85\text{ MeV}$; $E_g = (6.02214 \times 10^{23}/235.0439)(178.85 \times 1.60218 \times 10^{-13})/10^9 = 73.42\text{ GJ/g}$.
>
> **Answer:** $Q = 178.85$ MeV; $E_g = 73.42$ GJ/g

> [!question]- Part 2. Find the mass of $^{235}\text{U}$ fissioned per day in $\text{kg/day}$.
> **Hint**
>
> $E_{\text{day}} = P_{\text{th}}(10^6)(86{,}400)\text{ J/day}$ and $m_{\text{day}} = E_{\text{day}}/(E_g \times 10^{12})$.
>
> **Work**
>
> $m_{\text{day}} = (1250 \times 10^6 \times 86400)/(73.42 \times 10^{12}) = 1.471\text{ kg/day}$.
>
> **Answer:** $m_{day} = 1.471$ kg/day

### NCRP6

A deuterium-tritium ($\text{D-T}$) fusion reactor (${}^2_1\text{H} + {}^3_1\text{H} \to {}^4_2\text{He} + {}^1_0\text{n}$) delivers a steady thermal power of $1050\text{ MW}_{\text{th}}$ for $10$ days. Use $M({}^2_1\text{H}) = 2.014102\text{ u}$, $M({}^3_1\text{H}) = 3.016049\text{ u}$, $M({}^4_2\text{He}) = 4.002603\text{ u}$, $m_n = 1.008665\text{ u}$, $1\text{ u} = 931.494\text{ MeV}$, $1\text{ MeV} = 1.60218 \times 10^{-13}\text{ J}$, and $N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$.

> [!question]- Part 1. Find the total thermal energy produced $E_{\text{tot}}$ in $\text{TJ}$ and the mass of stoichiometric $\text{D-T}$ fuel consumed in grams.
> **Hint**
>
> Compute $\Delta m = 0.018883\text{ u}$, $Q = 17.589\text{ MeV}$, and $E_{g,\text{DT}} = (N_A/5.030151)Q_{\text{J}} = 337.39\text{ GJ/g}$; then $m_{\text{DT}} = E_{\text{tot}}(\text{GJ})/E_{g,\text{DT}}$.
>
> **Work**
>
> $E_{\text{tot}} = (1050)(86400)(10)/10^6 = 907.20\text{ TJ}$; $E_{g,\text{DT}} = 337.39\text{ GJ/g}$; $m_{\text{DT}} = (907.20 \times 1000)/337.39 = 2,688.9\text{ g}$.
>
> **Answer:** $E_{tot} = 907.20$ TJ; $m_{DT} = 2,688.9$ g

> [!question]- Part 2. Find the equivalent mass of $^{235}\text{U}$ (at $71.135\text{ GJ/g}$) needed to produce the same thermal energy in grams.
> **Hint**
>
> $m_{\text{U}} = E_{\text{tot}}(\text{GJ}) / 71.135\text{ GJ/g}$ (about $4.74\times$ larger than $m_{\text{DT}}$).
>
> **Work**
>
> $m_{\text{U}} = (907.20 \times 1000)/71.135 = 12,753.2\text{ g}$.
>
> **Answer:** $m_U = 12,753.2$ g

### NCRP7

A $77.5\text{ kg}$ radiation technician receives a whole-body $\gamma$-ray energy deposition of $0.147\text{ J}$ ($w_R = 1$) alongside an accidental internal $\alpha$-particle absorbed dose of $3.0\text{ mGy}$ ($w_R = 20$).

> [!question]- Part 1. Find the $\gamma$-ray absorbed dose $D_\gamma$ in $\text{mGy}$ and in $\text{rad}$.
> **Hint**
>
> $D_\gamma = E_\gamma/m$ in $\text{Gy}$; multiply by $1000$ for $\text{mGy}$ and by $100$ for $\text{rad}$.
>
> **Work**
>
> $D_\gamma = 0.147/77.5 = 0.00190\text{ Gy} = 1.90\text{ mGy} = 0.190\text{ rad}$.
>
> **Answer:** $D_\gamma = 1.897$ mGy; $D_\gamma = 0.1897$ rad

> [!question]- Part 2. Find the total biological equivalent dose $H_{\text{total}}$ in $\text{mSv}$ and in $\text{rem}$.
> **Hint**
>
> $H_{\text{total}} = D_\gamma(1) + D_\alpha(20)$ in $\text{mSv}$, and $1\text{ rem} = 10\text{ mSv}$ ($1\text{ Sv} = 100\text{ rem}$).
>
> **Work**
>
> $H_{\text{total}} = 1.90 + (3.0)(20) = 61.90\text{ mSv} = 6.19\text{ rem}$.
>
> **Answer:** $H_{total} = 61.90$ mSv; $H_{total} = 6.190$ rem


## Terms

> [!question]- NCRT1. Nuclide (${}^A_Z\text{X}$)
> A specific nuclear species characterized by its atomic number $Z$ (proton count), neutron number $N$, and mass number $A = Z + N$.

> [!question]- NCRT2. Standard Model elementary fermions vs. composite nucleons
> Ordinary matter has 12 true elementary fermions (6 quarks and 6 leptons: electron, muon, tau, and three neutrinos). Protons ($uud$) and neutrons ($udd$) are composite hadrons bound by the strong nuclear force.

> [!question]- NCRT3. Belt (band) of stability
> The narrow region on a neutron-versus-proton ($N$ vs. $Z$) plot occupied by stable nuclides, rising from $N/Z \approx 1.0$ for $Z \le 20$ to $N/Z = 1.537$ at $^{208}_{82}\text{Pb}$, above which all nuclides ($Z > 82$) are radioactive.

> [!question]- NCRT4. Nuclear magic numbers and doubly magic nuclei
> Proton or neutron counts ($2, 8, 20, 28, 50, 82$, and $N = 126$) that fill closed nuclear shells and confer extra stability. Doubly magic nuclei (such as $^4_2\text{He}$, $^{16}_8\text{O}$, $^{40}_{20}\text{Ca}$, $^{208}_{82}\text{Pb}$) are magic in both $Z$ and $N$.

> [!question]- NCRT5. Atomic transmutation (spontaneous vs. artificial)
> Conversion of one element into another with a different $Z$. It happens spontaneously during $\alpha$ or $\beta$ decay, or artificially by bombarding target nuclei with neutrons, protons, or $\alpha$ particles.

> [!question]- NCRT6. Calutron vs. isotron
> Both are electromagnetic isotope separators sorting ions by $m/q$. A calutron bends ions in a uniform magnetic field ($r = mv/(qB)$), whereas an isotron sorts ions electrically using synchronized pulsed or alternating electric fields.

> [!question]- NCRT7. Mass defect ($\Delta m$) and binding energy per nucleon ($BE/A$)
> Mass defect is the mass lost when free nucleons bind into a nucleus; $BE/A$ is the total binding energy divided by $A$, which measures nuclear stability and peaks near $^{62}\text{Ni}$ ($8.795\text{ MeV}$) and $^{56}\text{Fe}$ ($8.790\text{ MeV}$).

> [!question]- NCRT8. Nuclear cross section ($\sigma$) and barn ($\text{b}$)
> The effective target area presented by a single nucleus to an incident particle for a specific interaction (scattering $\sigma_s$ or absorption $\sigma_a$), measured in barns where $1\text{ b} = 10^{-28}\text{ m}^2 = 10^{-24}\text{ cm}^2$.

> [!question]- NCRT9. Critical mass and effective multiplication factor ($k_{\text{eff}}$)
> Critical mass is the minimum fissile mass and geometry where neutron production balances leakage and non-fission absorption. $k_{\text{eff}}$ is the ratio of fission-inducing neutrons in consecutive generations ($<1$ subcritical, $=1$ critical, $>1$ supercritical).

> [!question]- NCRT10. Moderator vs. control rods in a thermal nuclear reactor
> A moderator ($\text{H}_2\text{O}$, $\text{D}_2\text{O}$, $\text{C}$, $\text{Be}$) slows fast ($\sim 2\text{ MeV}$) neutrons to thermal ($\sim 0.025\text{ eV}$) speeds via scattering with low absorption. Control rods ($\text{B}$, $\text{Cd}$, $\text{Hf}$) have huge $\sigma_a$ to absorb surplus neutrons and hold $k_{\text{eff}} = 1$.

> [!question]- NCRT11. Radiation weighting factor ($w_R$)
> A dimensionless biological damage multiplier converting absorbed dose $D$ ($\text{Gy}$) into equivalent dose $H$ ($\text{Sv}$): $w_R = 1$ for $\gamma$/$X$/$\beta$, $2$ for protons, $5\text{ to }20$ for neutrons, and $20$ for $\alpha$ particles and heavy ions.


## Theory check

> [!question]- NCRC1. How do nuclear reactions differ from chemical reactions in participants, elemental identity, isotope sensitivity, and energy scale?
> Chemical reactions rearrange valence electrons, conserve $Z$, are insensitive to isotope, and release $10^2\text{ to }10^3\text{ kJ/mol}$. Nuclear reactions alter nucleons, change $Z$ (transmutation), depend strongly on $(A, Z)$, and release $10^8\text{ to }10^{10}\text{ kJ/mol}$.

> [!question]- NCRC2. How do you predict the preferred decay mode for a nuclide located (a) above the belt of stability, (b) below the belt, and (c) at $Z > 82$?
> Above the belt ($N/Z$ too high): $\beta^-$ decay ($n \to p + e^- + \bar{\nu}_e$). Below the belt ($N/Z$ too low): $\beta^+$ emission or electron capture ($p \to n$). Heavy nuclides ($Z > 82$): $\alpha$ decay to reduce mass and charge quickly.

> [!question]- NCRC3. Both $\beta^+$ emission and electron capture produce the same daughter $(Z-1, A)$. When is electron capture the only allowed path?
> Positron ($\beta^+$) emission requires the parent-to-daughter atomic mass difference to exceed $2m_e c^2 = 1.022\text{ MeV}$; when the mass-energy gap is smaller than $1.022\text{ MeV}$, only electron capture is energetically possible.

> [!question]- NCRC4. Why does heating a radioactive sample to $800\ ^\circ\text{C}$ or changing its chemical compound have no effect on its half-life $t_{1/2}$?
> Nuclear energy barriers ($\sim\text{MeV}$) are millions of times larger than thermal molecular energies ($\sim 0.025\text{ eV}$) and chemical bond energies, so $\lambda$ and $t_{1/2}$ are unaffected by temperature, pressure, or chemical bonding.

> [!question]- NCRC5. Why does plugging the raw mass ratio $m_{\text{Pb}}/m_{\text{U}}$ into the $\text{U-Pb}$ dating equation underestimate the age of a rock?
> Each $^{238}\text{U}$ atom ($238.05\text{ u}$) decays into one lighter $^{206}\text{Pb}$ atom ($205.97\text{ u}$) by shedding $8\,\alpha$ particles ($32\text{ u}$). Because the decay law counts atoms (moles), raw mass ratio understates $N_{\text{Pb}}/N_{\text{U}}$ and gives too young an age.

> [!question]- NCRC6. Why must neutral atomic masses $M_{\text{atom}}$ be paired with $m({}^1_1\text{H})$ instead of bare proton mass $m_p$, and why is the mass defect of $^{12}\text{C}$ not zero?
> Using $m({}^1_1\text{H}) = m_p + m_e$ cancels the $Z$ orbital electron masses included inside $M_{\text{atom}}$. For $^{12}\text{C}$, $12.000000\text{ u}$ is the bound atom mass, which is $0.098940\text{ u}$ ($92.16\text{ MeV}$) lighter than $6\,m({}^1_1\text{H}) + 6\,m_n$.

> [!question]- NCRC7. Why do both fusion of light nuclei and fission of heavy nuclei release energy according to the $BE/A$ curve?
> $BE/A$ peaks at iron-group nuclides ($^{62}\text{Ni}$ at $8.795\text{ MeV}$ and $^{56}\text{Fe}$ at $8.790\text{ MeV}$). Combining light nuclei (fusion) or splitting heavy nuclei like $^{235}\text{U}$ (fission) moves products upward toward higher $BE/A$, converting the mass difference into released energy.

> [!question]- NCRC8. Which process is NOT a neutron-nucleus interaction among scattering, radiative capture, induced fission, and nuclear fusion, and why does fusion need $\sim 10^8\text{ K}$?
> Nuclear fusion is not a neutron interaction; it merges two positively charged light nuclei (such as $^2\text{H}$ and $^3\text{H}$). Temperatures above $\sim 10^8\text{ K}$ (plasma) are required so the nuclei have enough kinetic energy to overcome Coulomb repulsion and reach the $\sim 1\text{ fm}$ strong-force range.
