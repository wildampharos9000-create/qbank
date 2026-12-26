---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Nuclear energy & advanced reactors"
drill: ppe-nuclear-energy-and-advanced-reactors
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - nuclear-energy
  - advanced-reactors
  - reviewer
---

# Nuclear energy & advanced reactors - Reviewer

> [!abstract] What this lesson asks for
> - Compute reactor thermal power, fission rate, $^{235}\text{U}$ fissioned vs. consumed mass, and thermal neutron flux.
> - Solve four-factor and six-factor criticality ($k_\infty$, $k_{\text{eff}}$), reactivity ($\text{pcm}$, dollars), delayed-neutron period, doubling time, and $^{135}\text{Xe}$ poisoning.
> - Calculate PWR fuel-pin centerline temperature ($T_{\text{CL}}$), cladding heat flux, DNBR margin, enrichment feed/tails balance, and burnup.
> - Compare Gen I to III+, CANDU/PHWR, integral SMRs, and the six Gen IV reactor systems.
> - Evaluate Way-Wigner decay heat, emergency boil-off flow, D-T fusion fuel rates, nuclear LCOE, accident lessons, and Philippine nuclear targets.

Full treatment, derivations, and detailed examples: [[Nuclear energy & advanced reactors]].

## 1. Terms

- **Fissile vs. fertile:** $^{235}\text{U}$ is fissile (fissions with $0.0253,\text{eV}$ thermal neutrons); $^{238}\text{U}$ is fertile (fissions above $\sim 1,\text{MeV}$ and captures resonance neutrons to breed $^{239}\text{Pu}$).
- **Radiative capture ($\alpha$):** Non-fission absorption in $^{235}\text{U}$ forming $^{236}\text{U}$ ($\alpha=\sigma_\gamma/\sigma_f\approx 0.169$, $\approx 14.5\%$ of absorptions).
- **Cross-sections and flux:** Microscopic $\sigma$ is target area per nucleus ($1,\text{b}=10^{-24},\text{cm}^2$); macroscopic $\Sigma=N\sigma$ ($\text{cm}^{-1}$) is interaction probability per path length; mean free path $\lambda=1/\Sigma$; flux $\phi=nv$ ($\text{n/cm}^2\cdot\text{s}$, PWRs run at $2\times 10^{13}$ to $5\times 10^{13}$).
- **Moderator:** Light-nucleus material slowing $2,\text{MeV}$ neutrons to thermal energy with minimal absorption, ranked by moderating ratio $\text{MR}=\xi\Sigma_s/\Sigma_a$.

| Moderator | $\xi$ | Collisions | $\text{MR}$ | Application |
| :---- | :---- | :---- | :---- | :---- |
| $\text{H}_2\text{O}$ | $0.920$ | $\approx 18$ | $71$ | PWR, BWR, iPWR SMR (enriched U) |
| $\text{D}_2\text{O}$ | $0.509$ | $\approx 35$ | $5{,}670$ | CANDU/PHWR (natural U) |
| $\text{Be}$ | $0.209$ | $\approx 86$ | $143$ | Research reactors, reflectors |
| Graphite ($\text{C}$) | $0.158$ | $\approx 114$ | $192$ | AGR, HTGR/VHTR, RBMK |

- **Criticality and delayed neutrons:** Subcritical ($k_{\text{eff}}<1$), critical ($k_{\text{eff}}=1$), supercritical ($k_{\text{eff}}>1$). Delayed neutrons ($\beta_{\text{eff}}=0.0065$ for $^{235}\text{U}$; $0.0021$ for $^{239}\text{Pu}$; $\lambda_{\text{eff}}\approx 0.08,\text{s}^{-1}$) slow transients to mechanical timescales; $\rho\ge\beta_{\text{eff}}$ ($\ge \text{\$}1.00$) is prompt criticality.
- **Reactivity feedback and $^{135}\text{Xe}$ pit:** Negative Doppler ($\alpha_F<0$), moderator ($\alpha_M<0$), and void ($\alpha_V<0$ in LWRs) coefficients self-stabilize power; graphite-moderated RBMKs have $\alpha_V>0$. After shutdown, $^{135}\text{I}$ ($t_{1/2}=6.57,\text{h}$) decays into $^{135}\text{Xe}$ ($\sigma_a\approx 2.6\times 10^6,\text{b}$), peaking at $8\text{--}11,\text{h}$ (up to $-3{,}000,\text{pcm}$) and delaying restart $24\text{--}40,\text{h}$.
- **Core thermal limits:** $\text{UO}_2$ centerline below melting ($\sim 2{,}800{}^\circ\text{C}$ fresh, $\sim 2{,}600{}^\circ\text{C}$ irradiated); $\text{DNBR}\ge 1.30$ (DNB in PWR, dryout in BWR); LOCA peak cladding $\le 1{,}204{}^\circ\text{C}$.
- **Fuel cycle and waste:** Natural U ($0.711\%$) is enriched to LEU ($3\text{--}5\%$) or HALEU ($5\text{--}19.75\%$). Burnup reaches $45\text{--}55,\text{GWd/tU}$ (PWR) vs. $7\text{--}8,\text{GWd/tU}$ (CANDU). Back end is once-through (pool, dry cask, repository) or closed (PUREX to MOX). HLW is $<3\%$ of waste volume but $>95\%$ of radioactivity.
- **Reactor generations and SMRs:** Gen I (prototypes); Gen II (PWR, BWR, online-refueled CANDU); Gen III+ (AP1000, EPR, APR1400 with 60-year life and 72-hour passive cooling). Integral SMRs ($\le 300,\text{MW}_e$) house core, steam generators, and pressurizer in one vessel, eliminating Large-Break LOCA.

![[re-nuc-04-gen4-smr-comparison.webp|420]]
*Integral SMR cutaway (left) and outlet temperature vs. net thermal efficiency across reactor generations (right).*

| Gen IV | Coolant | Spectrum | Outlet (${}^\circ\text{C}$) | $\eta_{\text{th}}$ (%) | Defining feature |
| :---- | :---- | :---- | :---- | :---- | :---- |
| **VHTR** | Helium | Thermal | $750\text{--}950$ | $45\text{--}50$ | TRISO fuel ($1{,}600{}^\circ\text{C}$), process heat |
| **SFR** | Liquid Na | Fast | $510\text{--}550$ | $40\text{--}42$ | Breeds $^{239}\text{Pu}$; intermediate Na loop |
| **LFR** | Pb / Pb-Bi | Fast | $480\text{--}560$ | $40\text{--}43$ | Inert with water/air; boils at $1{,}749{}^\circ\text{C}$ |
| **MSR** | Molten salt | Thermal/Fast | $650\text{--}750$ | $44\text{--}46$ | Atmospheric pressure; passive freeze plug |
| **SCWR** | Supercrit. $\text{H}_2\text{O}$ | Thermal/Fast | $500\text{--}550$ | $43\text{--}45$ | Above $22.06,\text{MPa}$, $374{}^\circ\text{C}$; no DNB |
| **GFR** | Helium | Fast | $850$ | $45\text{--}48$ | Closed fast cycle with Brayton block |

- **Safety, accidents, and fusion:** Defense-in-Depth uses five levels and three barriers (fuel/cladding, pressure vessel, concrete containment). **TMI-2 (1979):** stuck PORV and throttled ECCS (containment held). **Chernobyl (1986):** positive void coefficient and no containment. **Fukushima (2011):** tsunami Station Blackout stopped decay-heat cooling, causing Zircaloy-steam $\text{H}_2$ explosions. **D-T fusion** ($10\text{--}15,\text{keV}$) uses a $^{6}\text{Li}$ blanket to capture $14.1,\text{MeV}$ neutrons and breed tritium ($t_{1/2}=12.3,\text{yr}$).
- **Economics and Philippine policy:** Capital plus IDC is $65\text{--}75\%$ of nuclear LCOE (fuel $<10\%$), requiring $85\text{--}93\%$ baseload CF. Local context: mothballed $621,\text{MW}_e$ BNPP, EO 164 (2022) and DOE NEP-IAC, IAEA 3-phase Milestones (19 issues; PhilATOM regulator), and PEP 2023-2050 targets ($1{,}200,\text{MW}$ by 2032, $2{,}400,\text{MW}$ by 2035, $4{,}800,\text{MW}$ by 2050).

## 2. Formulas

### Fission energetics, flux, and moderation

$$P_{\text{th}}=\frac{P_e}{\eta_{\text{th}}}=E_f\Sigma_f\bar{\phi}V,\qquad R_{f,\text{tot}}=\frac{P_{\text{th}}}{E_f}$$ $$\dot{m}_{235,\text{fiss}}=\frac{R_{f,\text{tot}}}{N_A}M_{235},\qquad \dot{m}_{235,\text{cons}}=(1+\alpha)\dot{m}_{235,\text{fiss}}$$ $$\Sigma=\frac{\rho N_A}{M}\sigma,\qquad \lambda=\frac{1}{\Sigma},\qquad \xi=1+\frac{\alpha_c\ln\alpha_c}{1-\alpha_c},\qquad \alpha_c=\left(\frac{A-1}{A+1}\right)^2$$ Board constants: $E_f=200,\text{MeV}=3.2044\times 10^{-11},\text{J}$ ($3.121\times 10^{10},\text{fissions/s}\cdot\text{W}$), $N_A=6.0221\times 10^{23},\text{mol}^{-1}$, $M_{235}=235.04,\text{g/mol}$, $\alpha=0.169$; **$1.05,\text{g/MWd}_{\text{th}}$ fissioned**, **$1.23,\text{g/MWd}_{\text{th}}$ consumed**. Units: $P_{\text{th}}$ ($\text{W}$), $\Sigma_f$ ($\text{cm}^{-1}$), $\bar{\phi}$ ($\text{n/cm}^2\cdot\text{s}$), $V$ ($\text{cm}^3$). Thermalizing collisions $\approx 18.2/\xi$.

![[re-nuc-01-fission-cross-section-moderation.webp|420]]
*Fission cross-sections of $^{235}\text{U}$ and $^{238}\text{U}$ (left) and moderator comparison (right).*

### Criticality and delayed-neutron kinetics

$$k_\infty=\eta\varepsilon pf,\qquad k_{\text{eff}}=k_\infty P_{\text{FNL}}P_{\text{TNL}}$$ $$\rho=\frac{k_{\text{eff}}-1}{k_{\text{eff}}},\qquad \rho_{\text{pcm}}=10^5\rho,\qquad \rho_{\text{\$}}=\frac{\rho}{\beta_{\text{eff}}}$$ $$T\approx\frac{\beta_{\text{eff}}-\rho}{\lambda_{\text{eff}}\rho}\quad(\rho\ll\beta_{\text{eff}}),\qquad P(t)=P_0e^{t/T},\qquad t_2=T\ln 2\approx 0.693T$$ Prompt-only period: $T_p=\ell_p/\rho$ ($\ell_p\approx 10^{-4},\text{s}$). Constants: $\beta_{\text{eff}}=0.0065$ ($^{235}\text{U}$) or $0.0021$ ($^{239}\text{Pu}$), $\lambda_{\text{eff}}\approx 0.08,\text{s}^{-1}$.

![[re-nuc-02-neutron-lifecycle-kinetics.webp|420]]
*Six-factor neutron life cycle (left) and $+50,\text{pcm}$ power excursion with vs. without delayed neutrons (right).*

### Fuel-pin conduction, DNBR, enrichment, and burnup

$$q'=q'''\pi R_f^2,\qquad q''=\frac{q'}{2\pi R_o},\qquad \text{DNBR}=\frac{q''_{\text{CHF}}}{q''_{\text{actual}}}\ge 1.30$$ $$T_{\text{CL}}-T_\infty=q'\left[\frac{1}{4\pi k_f}+\frac{1}{2\pi R_f h_g}+\frac{\ln(R_o/R_i)}{2\pi k_c}+\frac{1}{2\pi R_o h_\infty}\right]$$ $$\frac{F}{P}=\frac{x_p-x_t}{x_f-x_t},\qquad \frac{T}{P}=\frac{F}{P}-1,\qquad B=\frac{P_{\text{th}}\Delta t_{\text{EFPD}}}{m_{\text{U,init}}}$$ Units: $q'$ ($\text{W/m}$), $q''$ ($\text{W/m}^2$), $R_f,R_i,R_o$ ($\text{m}$), $k$ ($\text{W/m}\cdot\text{K}$), $h$ ($\text{W/m}^2\cdot\text{K}$), $T$ (${}^\circ\text{C}$), $x_f=0.00711$, $B$ ($\text{MWd/tU}$ or $\text{GWd/tU}$).

![[re-nuc-03-fuel-pin-thermal-profile.webp|420]]
*PWR fuel-pin radial temperature profile at $q'=38,\text{kW/m}$ (left) and boiling curve with CHF and DNBR margin (right).*

### Post-SCRAM decay heat and D-T fusion

$$\frac{P_d(t)}{P_0}=0.066\left[t^{-0.2}-(t+t_0)^{-0.2}\right],\qquad \dot{m}_{\text{boil}}=\frac{P_d}{h_{fg}}$$ $${}^2_1\text{H}+{}^3_1\text{H}\longrightarrow {}^4_2\text{He},(3.5,\text{MeV})+{}^1_0\text{n},(14.1,\text{MeV}),\qquad Q=17.6,\text{MeV}$$ Way-Wigner requires $t$ and $t_0$ in **seconds** ($10,\text{s}<t<10^7,\text{s}$).[^1] Lawson D-T ignition: $nT\tau_E\ge 3\times 10^{21},\text{keV}\cdot\text{s/m}^3$; plasma gain $Q_{\text{plasma}}=P_{\text{fus}}/P_{\text{aux}}$.

![[re-nuc-05-decay-heat-fusion.webp|420]]
*Way-Wigner decay heat curve for a $3{,}000,\text{MW}_{\text{th}}$ PWR (left) and D-T tokamak plant schematic (right).*

### Nuclear LCOE and capital recovery

$$\text{LCOE}=\frac{(\text{CRF}\cdot C_{\text{cap}}+C_{\text{O&M,fix}})\times 1{,}000}{8{,}760\cdot\text{CF}}+C_{\text{O&M,var}}+C_{\text{fuel}}+C_{\text{decom}},\qquad \text{CRF}=\frac{i(1+i)^n}{(1+i)^n-1}$$ Units: $C_{\text{cap}}=C_{\text{overnight}}(1+\text{IDC})$ ($\text{USD/kW}_e$), $C_{\text{O&M,fix}}$ ($\text{USD/kW}\cdot\text{yr}$), variable/fuel/decom and LCOE ($\text{USD/MWh}$).

![[re-nuc-06-nuclear-lcoe-sensitivity.webp|420]]
*Nuclear LCOE breakdown across discount rates (left) and capacity-factor sensitivity curves (right).*

## 3. Worked answers

### 1. Fission rate, $^{235}\text{U}$ consumption, and flux

**Given:** $P_e=1{,}000,\text{MW}_e$, $\eta_{\text{th}}=0.33$, $V=32,\text{m}^3$, $\Sigma_f=0.085,\text{cm}^{-1}$, $E_f=200,\text{MeV}$, $\alpha=0.169$, $540,\text{d}$ at $\text{CF}=0.90$. $$P_{\text{th}}=\frac{1{,}000,\text{MW}_e}{0.33}=\boxed{3{,}030.3,\text{MW}_{\text{th}}}$$ $$R_{f,\text{tot}}=\frac{3.0303\times 10^9,\text{J/s}}{(200,\text{MeV})(1.6022\times 10^{-13},\text{J/MeV})}=\boxed{9.46\times 10^{19},\text{fissions/s}}$$ $$\dot{m}_{235,\text{fiss}}=\frac{(9.4567\times 10^{19},\text{s}^{-1})(86{,}400,\text{s/d})}{6.0221\times 10^{23},\text{mol}^{-1}}(235.04,\text{g/mol})=\boxed{3.19,\text{kg/day}}$$ $$\dot{m}_{235,\text{cons}}=(1+0.169)(3.1889,\text{kg/day})=\boxed{3.73,\text{kg/day}}$$ $$m_{235,\text{cycle}}=(3.7279,\text{kg/day})(540\times 0.90,\text{d})=\boxed{1{,}812,\text{kg}}$$ $$\bar{\phi}=\frac{9.4567\times 10^{19},\text{s}^{-1}}{(0.085,\text{cm}^{-1})(32\times 10^6,\text{cm}^3)}=\boxed{3.48\times 10^{13},\text{n/cm}^2\cdot\text{s}}$$

### 2. Six-factor criticality and reactor period

**Given:** $\eta=1.65$, $\varepsilon=1.03$, $p=0.87$, $f=0.72$, $P_{\text{FNL}}=0.97$, $P_{\text{TNL}}=0.98$; $+50,\text{pcm}$ step, $\beta_{\text{eff}}=0.0065$, $\lambda_{\text{eff}}=0.08,\text{s}^{-1}$, $\ell_p=10^{-4},\text{s}$. $$k_\infty=(1.65)(1.03)(0.87)(0.72)=\boxed{1.0646},\qquad k_{\text{eff}}=(1.06457)(0.97)(0.98)=\boxed{1.0120}$$ $$\rho_{\text{init}}=\frac{1.01198-1}{1.01198}=\boxed{+1{,}184,\text{pcm}},\qquad \rho_{$}=\frac{50\times 10^{-5}}{0.0065}=\boxed{$0.0769,(7.69,\text{cents})}$$ $$T=\frac{0.0065-0.00050}{(0.08,\text{s}^{-1})(0.00050)}=\boxed{150.0,\text{s}},\qquad t_2=(150.0,\text{s})\ln 2=\boxed{104.0,\text{s}}$$ $$\frac{P(60,\text{s})}{P_0}=e^{60/150}=\boxed{1.49},\qquad T_p=\frac{10^{-4},\text{s}}{0.00050}=\boxed{0.200,\text{s}}$$

### 3. PWR fuel-pin conduction, DNBR, and enrichment

**Given:** (a) $q'=38{,}000,\text{W/m}$, $R_f=4.10,\text{mm}$, $R_i=4.18,\text{mm}$, $R_o=4.75,\text{mm}$, $k_f=2.8$, $k_c=16.0,\text{W/m}\cdot\text{K}$, $h_g=6{,}000$, $h_\infty=32{,}000,\text{W/m}^2\cdot\text{K}$, $T_\infty=310{}^\circ\text{C}$, $q''_{\text{CHF}}=2.40,\text{MW/m}^2$. (b) $P=25.0,\text{tU}$, $x_p=0.045$, $x_f=0.00711$, $x_t=0.0025$. $$\Delta T_{\text{conv}}=\frac{38{,}000,\text{W/m}}{2\pi(0.00475,\text{m})(32{,}000,\text{W/m}^2\cdot\text{K})}=39.79{}^\circ\text{C}\implies T_{co}=\boxed{349.8{}^\circ\text{C}}$$ $$\Delta T_{\text{clad}}=\frac{38{,}000\ln(4.75/4.18)}{2\pi(16.0)}=48.32{}^\circ\text{C},\qquad \Delta T_{\text{gap}}=\frac{38{,}000}{2\pi(0.00410)(6{,}000)}=245.85{}^\circ\text{C}$$ $$\Delta T_{\text{fuel}}=\frac{38{,}000}{4\pi(2.8)}=1{,}079.98{}^\circ\text{C}\implies T_{\text{CL}}=310.0+39.79+48.32+245.85+1{,}079.98=\boxed{1{,}724{}^\circ\text{C}}$$ $$q''=\frac{38{,}000,\text{W/m}}{2\pi(0.00475,\text{m})}=\boxed{1.273,\text{MW/m}^2},\qquad \text{DNBR}=\frac{2.40,\text{MW/m}^2}{1.273,\text{MW/m}^2}=\boxed{1.88}$$ $$\frac{F}{P}=\frac{0.045-0.0025}{0.00711-0.0025}=9.219\implies F=\boxed{230.5,\text{t}},\qquad T=230.5-25.0=\boxed{205.5,\text{t}}$$

### 4. Integral SMR vs. Gen IV VHTR

**Given:** $P_e=300,\text{MW}_e$, $\text{CF}=0.90$, $\eta_{\text{SMR}}=0.32$, $\eta_{\text{VHTR}}=0.46$, $\Delta T_{\text{cw}}=10,\text{K}$, $c_p=4.187,\text{kJ/kg}\cdot\text{K}$, $1.230,\text{g/MWd}_{\text{th}}$. $$P_{\text{th,SMR}}=\frac{300}{0.32}=\boxed{937.5,\text{MW}_{\text{th}}},\qquad P_{\text{th,VHTR}}=\frac{300}{0.46}=\boxed{652.2,\text{MW}_{\text{th}}}$$ $$Q_{\text{rej,SMR}}=\boxed{637.5,\text{MW}_{\text{th}}},\qquad Q_{\text{rej,VHTR}}=\boxed{352.2,\text{MW}_{\text{th}}}$$ $$\dot{m}_{\text{cw,SMR}}=\frac{637{,}500,\text{kW}}{(4.187)(10)}=\boxed{15.23,\text{m}^3/\text{s}},\qquad \dot{m}_{\text{cw,VHTR}}=\frac{352{,}170,\text{kW}}{(4.187)(10)}=\boxed{8.41,\text{m}^3/\text{s}}$$ $$m_{235,\text{SMR}}=(937.5)(328.5)(0.001230)=\boxed{378.8,\text{kg/yr}},\qquad m_{235,\text{VHTR}}=(652.17)(328.5)(0.001230)=\boxed{263.5,\text{kg/yr}}$$ $$\Delta m_{235,\text{saved}}=378.8-263.5=\boxed{115.3,\text{kg/yr},(30.4\%,\text{saved})}$$

### 5. Way-Wigner decay heat and D-T fusion fuel rate

**Given:** (a) $P_0=3{,}000,\text{MW}_{\text{th}}$, $t_0=3.1536\times 10^7,\text{s}$, $h_{fg}=2{,}257,\text{kJ/kg}$. (b) $P_{\text{fus}}=1{,}000,\text{MW}_{\text{th}}$, $Q=17.6,\text{MeV}$, $M_D=2.0141$, $M_T=3.0160,\text{g/mol}$. $$P_d(60,\text{s})=(3{,}000)(0.066)\left[60^{-0.2}-(60+3.1536\times 10^7)^{-0.2}\right]=\boxed{81.0,\text{MW}_{\text{th}}}$$ $$P_d(3{,}600,\text{s})=\boxed{32.2,\text{MW}_{\text{th}}},\qquad P_d(86{,}400,\text{s})=\boxed{14.1,\text{MW}_{\text{th}}}$$ $$\dot{m}_{\text{boil}}(1,\text{h})=\frac{32{,}230,\text{kW}}{2{,}257,\text{kJ/kg}}=\boxed{14.3,\text{kg/s},(51.4,\text{t/h})}$$ $$R_{\text{fus}}=\frac{1.0\times 10^9,\text{J/s}}{(17.6,\text{MeV})(1.6022\times 10^{-13},\text{J/MeV})}=\boxed{3.55\times 10^{20},\text{s}^{-1}}$$ $$\dot{m}_D=\frac{(3.5463\times 10^{20})(86{,}400)}{6.0221\times 10^{23}}(2.0141)=\boxed{102.5,\text{g/d}},\qquad \dot{m}_T=\frac{(3.5463\times 10^{20})(86{,}400)}{6.0221\times 10^{23}}(3.0160)=\boxed{153.5,\text{g/d}}$$

### 6. Nuclear LCOE and capacity-factor penalty

**Given:** $C_{\text{cap}}=\text{\$}6{,}710/\text{kW}_e$ ($22\%$ IDC included), $i=0.07$, $n=40,\text{yr}$, $C_{\text{O\&M,fix}}=\text{\$}120/\text{kW}\cdot\text{yr}$, $C_{\text{var+fuel+decom}}=\text{\$}11.50/\text{MWh}$. $$\text{CRF}=\frac{0.07(1.07)^{40}}{(1.07)^{40}-1}=0.07501$$ $$\text{LCOE}_{90\%}=\frac{(0.07501\times 6{,}710+120)(1{,}000)}{(8{,}760)(0.90)}+11.50=79.06+11.50=\boxed{\text{\$}90.56/\text{MWh}}$$ $$\text{LCOE}_{50\%}=\frac{(0.07501\times 6{,}710+120)(1{,}000)}{(8{,}760)(0.50)}+11.50=142.31+11.50=\boxed{\text{\$}153.81/\text{MWh}}$$

## 4. Traps

1. **Using $P_e$ instead of $P_{\text{th}}$:** Divide electric output by $\eta_{\text{th}}\approx 0.33$ before solving fission rate, flux, or fuel burnup.
2. **Fissioned vs. consumed $^{235}\text{U}$:** $1.05,\text{g/MWd}_{\text{th}}$ is fissioned; multiply by $(1+\alpha)=1.169$ for $1.23,\text{g/MWd}_{\text{th}}$ consumed.
3. **pcm vs. ppm:** $1,\text{pcm}=10^{-5}$ ($10,\text{ppm}$), not $10^{-6}$.
4. **Prompt criticality:** Occurs at $\rho=\beta_{\text{eff}}$ (\$1.00), not $\rho=1$.
5. **Wrong $\beta_{\text{eff}}$ for plutonium:** $^{239}\text{Pu}$ has $\beta_{\text{eff}}=0.0021$, under one-third of $^{235}\text{U}$ ($0.0065$).
6. **Putting $R_f$ in $\Delta T_{\text{fuel}}$:** Pellet drop is $q'/(4\pi k_f)$, independent of radius; use $R_f$ for gap and $R_o$ for convection and $q''$.
7. **Mixing $\text{cm}$ and $\text{m}$ in flux:** Convert core volume to $\text{cm}^3$ ($1,\text{m}^3=10^6,\text{cm}^3$) to match $\Sigma_f$ ($\text{cm}^{-1}$) and $\bar{\phi}$ ($\text{n/cm}^2\cdot\text{s}$).
8. **Wrong time units in Way-Wigner:** Enter both $t$ and $t_0$ in **seconds** for the $0.066$ prefactor.
9. **Assuming SCRAM ends cooling:** Decay heat stays $6\text{--}7\%$ immediately and $\sim 1\%$ at $1,\text{h}$, requiring continuous cooling.
10. **Confusing $^{238}\text{U}$ with $^{235}\text{U}$:** $^{238}\text{U}$ is fertile (fast threshold $\sim 1,\text{MeV}$), not thermally fissile.
11. **Omitting the SFR intermediate loop:** A non-radioactive secondary sodium loop isolates radioactive primary $^{24}\text{Na}$ from steam-generator water.
12. **Assuming cheap fuel protects LCOE at low CF:** Fixed charges exceed $80\%$ of LCOE, so cutting CF from $90\%$ to $50\%$ raises cost by $\sim 70\%$.

[^1]: Some texts print the Way-Wigner prefactor as $0.0622$ (within $6\%$ of $0.066$ in *Lamarsh & Baratta* and *Todreas & Kazimi*). Licensing calculations use ANSI/ANS-5.1.
