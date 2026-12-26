---
type: drill-set
generated: drill_to_md
drill: ppe-nuclear-energy-and-advanced-reactors
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "Nuclear energy & advanced reactors"
companion: "[[Nuclear energy & advanced reactors - Reviewer]]"
tags:
  - drill
---
# Nuclear energy & advanced reactors - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Nuclear energy & advanced reactors - Reviewer]].

## Formulas from memory

> [!question]- NEAF1. Recoverable energy per $^{235}\text{U}$ fission ($E_f$) and total fission rate ($R_{f,\text{tot}}$) from core thermal power $P_{\text{th}}$
> $$E_f \approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J/fission}, \qquad R_{f,\text{tot}} = \frac{P_{\text{th}}}{E_f} \approx \left(3.121 \times 10^{10}\text{ \frac{fissions}{s\cdot W}}\right) P_{\text{th}}$$ with $P_{\text{th}} = P_e / \eta_{\text{th}}$ in watts.

> [!question]- NEAF2. Mass rate of $^{235}\text{U}$ fissioned and total $^{235}\text{U}$ consumed (including radiative capture ratio $\alpha$)
> $$\dot{m}_{235,\text{fiss}} = \frac{R_{f,\text{tot}}}{N_A} M_{235}, \qquad \dot{m}_{235,\text{cons}} = (1 + \alpha)\dot{m}_{235,\text{fiss}}$$ with $\alpha = \sigma_\gamma / \sigma_f \approx 0.169$, giving $1.05\text{ g/MWd}_{\text{th}}$ fissioned and $1.23\text{ g/MWd}_{\text{th}}$ consumed.

> [!question]- NEAF3. Macroscopic cross-section ($\Sigma$), mean free path ($\lambda$), volumetric reaction rate ($R$), and core thermal power from neutron flux ($\bar{\phi}$)
> $$\Sigma = N\sigma = \frac{\rho N_A}{M}\sigma, \qquad \lambda = \frac{1}{\Sigma}, \qquad R = \Sigma\phi, \qquad P_{\text{th}} = E_f \Sigma_f \bar{\phi} V$$ with $1\text{ b} = 10^{-24}\text{ cm}^2$, $\Sigma$ in $\text{cm}^{-1}$, $\bar{\phi}$ in $\text{n/(cm}^2\cdot\text{s)}$, and $V$ in $\text{cm}^3$.

> [!question]- NEAF4. Average logarithmic energy decrement per collision ($\xi$) and moderating ratio ($\text{MR}$)
> $$\xi = 1 + \frac{\alpha_c \ln \alpha_c}{1 - \alpha_c}, \qquad \alpha_c = \left(\frac{A - 1}{A + 1}\right)^2, \qquad \text{MR} = \frac{\xi \Sigma_s}{\Sigma_a}$$ (collisions from $2\text{ MeV}$ to $0.0253\text{ eV}$ is approximately $18.2 / \xi$).

> [!question]- NEAF5. Four-factor ($k_\infty$) and six-factor ($k_{\text{eff}}$) criticality formulas
> $$k_\infty = \eta \varepsilon p f, \qquad k_{\text{eff}} = k_\infty P_{\text{FNL}} P_{\text{TNL}} = \eta \varepsilon p f P_{\text{FNL}} P_{\text{TNL}}$$ where $k_{\text{eff}} = 1$ is critical.

> [!question]- NEAF6. Reactivity ($\rho$) in dimensionless form, pcm, and dollars (\$)
> $$\rho = \frac{k_{\text{eff}} - 1}{k_{\text{eff}}}, \qquad \rho_{\text{pcm}} = 10^5 \rho, \qquad \rho_{\$} = \frac{\rho}{\beta_{\text{eff}}}$$ with $\beta_{\text{eff}} \approx 0.0065$ for $^{235}\text{U}$ and $0.0021$ for $^{239}\text{Pu}$.

> [!question]- NEAF7. One-group delayed-neutron stable reactor period ($T$), power transient $P(t)$, and doubling time ($t_2$)
> $$T \approx \frac{\beta_{\text{eff}} - \rho}{\lambda_{\text{eff}} \rho} \quad (\rho \ll \beta_{\text{eff}}), \qquad P(t) = P_0 e^{t/T}, \qquad t_2 = T \ln 2 \approx 0.693 T$$ with $\lambda_{\text{eff}} \approx 0.08\text{ s}^{-1}$.

> [!question]- NEAF8. Linear heat generation rate ($q'$), cladding surface heat flux ($q''$), and Departure from Nucleate Boiling Ratio (DNBR)
> $$q' = q''' \pi R_f^2, \qquad q'' = \frac{q'}{2\pi R_o}, \qquad \text{DNBR} = \frac{q''_{\text{CHF}}}{q''_{\text{actual}}} \ge 1.30$$ with $q'$ in W/m and $q''$ in $\text{W/m}^2$.

> [!question]- NEAF9. Fuel-pin radial centerline temperature ($T_{\text{CL}}$) across pellet, helium gap, cladding, and coolant convection
> $$T_{\text{CL}} - T_\infty = q'\left[\frac{1}{4\pi k_f} + \frac{1}{2\pi R_f h_g} + \frac{\ln(R_o / R_i)}{2\pi k_c} + \frac{1}{2\pi R_o h_\infty}\right]$$ with $q'$ in W/m, radii in m, $k$ in $\text{W/(m}\cdot\text{K)}$, and $h$ in $\text{W/(m}^2\cdot\text{K)}$.

> [!question]- NEAF10. Uranium enrichment feed-to-product ratio ($F/P$), tails-to-product ratio ($T/P$), and fuel burnup ($B$)
> $$\frac{F}{P} = \frac{x_p - x_t}{x_f - x_t}, \qquad \frac{T}{P} = \frac{F}{P} - 1, \qquad B = \frac{P_{\text{th}} \Delta t_{\text{EFPD}}}{m_{\text{U,init}}}$$ with $x_f = 0.00711$ for natural uranium and $B$ in $\text{MWd/tU}$ or $\text{GWd/tU}$.

> [!question]- NEAF11. Way-Wigner post-SCRAM decay heat correlation and emergency boil-off makeup water flow rate
> $$\frac{P_d(t)}{P_0} = 0.066\left[t^{-0.2} - (t + t_0)^{-0.2}\right], \qquad \dot{m}_{\text{boil}} = \frac{P_d(t)}{h_{fg}}$$ with both shutdown time $t$ and prior run duration $t_0$ in **seconds**.

> [!question]- NEAF12. D-T fusion reaction with product energies, Lawson ignition triple product, and nuclear LCOE with Capital Recovery Factor (CRF)
> $${}^2_1\text{H} + {}^3_1\text{H} \to {}^4_2\text{He}\,(3.5\text{ MeV}) + {}^1_0\text{n}\,(14.1\text{ MeV})\;(Q = 17.6\text{ MeV}), \qquad n T \tau_E \ge 3 \times 10^{21}\text{ keV}\cdot\text{s/m}^3$$ $$\text{LCOE} = \frac{(\text{CRF}\cdot C_{\text{cap}} + C_{\text{O\&M,fix}})\times 1{,}000}{8{,}760\cdot \text{CF}} + C_{\text{O\&M,var}} + C_{\text{fuel}} + C_{\text{decom}}, \qquad \text{CRF} = \frac{i(1+i)^n}{(1+i)^n - 1}$$


## Problems with fresh numbers

### NEAP1

A pressurized water reactor delivers 1000 $\text{MW}_e$ at a net thermal efficiency of 31%. Its active core has a volume of 26 $\text{m}^3$ and a core-averaged macroscopic fission cross-section $\Sigma_f = 0.105\text{ cm}^{-1}$. Take $E_f = 200\text{ MeV/fission}$, thermal capture-to-fission ratio $\alpha = 0.169$, $N_A = 6.0221 \times 10^{23}\text{ atoms/mol}$, and $M_{235} = 235.04\text{ g/mol}$. The plant runs an 18-month (540-day) refueling cycle at a 88% capacity factor.

> [!question]- Part 1. Find the reactor thermal power $P_{\text{th}}$ (in $\text{MW}_{\text{th}}$) and total fission rate $R_{f,\text{tot}}$ (in $10^{19}\text{ fissions/s}$).
> **Hint**
>
> $P_{\text{th}} = P_e / \eta_{\text{th}}$ and $R_{f,\text{tot}} = P_{\text{th}}(\text{W}) / E_f$ with $E_f = 3.2044 \times 10^{-11}\text{ J}$.
>
> **Work**
>
> $P_{\text{th}} = 1000 / (0.31) = 3,225.8\text{ MW}_{\text{th}}$; $R_{f,\text{tot}} = (3,225.8 \times 10^6) / (3.2044 \times 10^{-11}) = 10.07 \times 10^{19}\text{ fissions/s}$.
>
> **Answer:** $P_th = 3,225.8$ MW_th; $R_f,tot = 10.07$ 10^19 fissions/s

> [!question]- Part 2. Find the daily total $^{235}\text{U}$ mass consumed (in kg/day) and the total $^{235}\text{U}$ consumed over the 540-day cycle (in kg).
> **Hint**
>
> $\dot{m}_{\text{fiss}} = (R_{f,\text{tot}} \times 86{,}400 / N_A) M_{235}$, then multiply by $(1 + \alpha) = 1.169$ and by $\text{EFPD} = 540 \times \text{CF}$.
>
> **Work**
>
> $\dot{m}_{\text{fiss}} = 3.39\text{ kg/day}$; $\dot{m}_{\text{cons}} = 1.169(3.39) = 3.97\text{ kg/day}$; $m_{\text{cycle}} = (3.97)(475.2) = 1,886\text{ kg}$.
>
> **Answer:** $m_dot_cons = 3.968$ kg/day; $m_cycle = 1,886$ kg

> [!question]- Part 3. Find the core-averaged thermal neutron flux $\bar{\phi}$ (in $10^{13}\text{ n/(cm}^2\cdot\text{s)}$).
> **Hint**
>
> Convert $V$ to $\text{cm}^3$ ($1\text{ m}^3 = 10^6\text{ cm}^3$) and use $\bar{\phi} = R_{f,\text{tot}} / (\Sigma_f V)$.
>
> **Work**
>
> $\bar{\phi} = (10.07 \times 10^{19}) / (0.105 \times 26 \times 10^6) = 3.69 \times 10^{13}\text{ n/(cm}^2\cdot\text{s)}$.
>
> **Answer:** $phi_bar = 3.687$ 10^13 n/(cm^2*s)

### NEAP2

A thermal $^{235}\text{U}$ reactor lattice has $\eta = 1.74$, $\varepsilon = 1.02$, $p = 0.86$, $f = 0.74$, $P_{\text{FNL}} = 0.96$, and $P_{\text{TNL}} = 0.99$. After control rods bring the reactor to exact criticality ($k_{\text{eff}} = 1.0000$), an operator withdraws a rod bank slightly to insert $+105\text{ pcm}$ of reactivity. Take $\beta_{\text{eff}} = 0.0065$ and $\lambda_{\text{eff}} = 0.08\text{ s}^{-1}$.

> [!question]- Part 1. Find $k_\infty$, $k_{\text{eff}}$, and the initial excess reactivity $\rho_{\text{init}}$ in pcm.
> **Hint**
>
> $k_\infty = \eta \varepsilon p f$, $k_{\text{eff}} = k_\infty P_{\text{FNL}} P_{\text{TNL}}$, and $\rho_{\text{pcm}} = 10^5 (k_{\text{eff}} - 1)/k_{\text{eff}}$.
>
> **Work**
>
> $k_\infty = (1.74)(1.02)(0.86)(0.74) = 1.1295$; $k_{\text{eff}} = (1.1295)(0.96)(0.99) = 1.0735$; $\rho_{\text{init}} = 10^5(1.0735 - 1)/1.0735 = 6,843\text{ pcm}$.
>
> **Answer:** $k_inf = 1.1295$; $k_eff = 1.0735$; $rho_init = 6,843$ pcm

> [!question]- Part 2. For the $+105\text{ pcm}$ insertion, find the reactivity in cents and the stable reactor period $T$ (in s).
> **Hint**
>
> $\rho_{\text{cents}} = 100 \rho / \beta_{\text{eff}}$ and $T = (\beta_{\text{eff}} - \rho)/(\lambda_{\text{eff}} \rho)$.
>
> **Work**
>
> $\rho = 105 \times 10^{-5}$; $\rho_{\text{cents}} = 100(\rho/0.0065) = 16.15\text{ cents}$; $T = (0.0065 - \rho)/(0.08\rho) = 64.9\text{ s}$.
>
> **Answer:** $rho_cents = 16.15$ cents; $T = 64.88$ s

> [!question]- Part 3. Find the power doubling time $t_2$ (in s) and the power ratio $P(45\text{ s})/P_0$.
> **Hint**
>
> $t_2 = T \ln 2$ and $P(t)/P_0 = e^{t/T}$.
>
> **Work**
>
> $t_2 = (64.9)\ln 2 = 45.0\text{ s}$; $P(45)/P_0 = e^{ 45/64.9 } = 2.001$.
>
> **Answer:** $t_2 = 44.97$ s; $P(t)/P_0 = 2.001$

### NEAP3

A PWR fuel rod operates at a linear heat generation rate $q' = 28.0\text{ kW/m}$. The $\text{UO}_2$ pellet has radius $R_f = 4.10\text{ mm}$ and thermal conductivity $k_f = 2.6\text{ W/(m}\cdot\text{K)}$. The helium gap has conductance $h_g = 5000\text{ W/(m}^2\cdot\text{K)}$. The Zircaloy-4 cladding has $R_i = 4.18\text{ mm}$, $R_o = 4.75\text{ mm}$, and $k_c = 16.0\text{ W/(m}\cdot\text{K)}$. Pressurized coolant at $T_\infty = 310{}^\circ\text{C}$ has $h_\infty = 40000\text{ W/(m}^2\cdot\text{K)}$ and a local Critical Heat Flux $q''_{\text{CHF}} = 2.30\text{ MW/m}^2$.

> [!question]- Part 1. Find the outer cladding surface temperature $T_{co}$ and the fuel centerline temperature $T_{\text{CL}}$ (both in ${}^\circ\text{C}$).
> **Hint**
>
> Add $\Delta T_{\text{conv}} = q'/(2\pi R_o h_\infty)$ to $T_\infty$ for $T_{co}$, then add $\Delta T_{\text{clad}}$, $\Delta T_{\text{gap}}$, and $\Delta T_{\text{fuel}} = q'/(4\pi k_f)$.
>
> **Work**
>
> $\Delta T_{\text{conv}} = 23.5{}^\circ\text{C} \Rightarrow T_{co} = 333.5{}^\circ\text{C}$; $\Delta T_{\text{clad}} = 35.6{}^\circ\text{C}$, $\Delta T_{\text{gap}} = 217.4{}^\circ\text{C}$, $\Delta T_{\text{fuel}} = 857.0{}^\circ\text{C} \Rightarrow T_{\text{CL}} = 1,443.4{}^\circ\text{C}$.
>
> **Answer:** $T_co = 333.5$ degC; $T_CL = 1,443.4$ degC

> [!question]- Part 2. Find the cladding surface heat flux $q''$ (in $\text{MW/m}^2$) and the Departure from Nucleate Boiling Ratio (DNBR).
> **Hint**
>
> $q'' = q' / (2\pi R_o)$ and $\text{DNBR} = q''_{\text{CHF}} / q''$.
>
> **Work**
>
> $q'' = 28,000 / (2\pi \times 0.00475) = 0.938\text{ MW/m}^2$; $\text{DNBR} = 2.30 / 0.938 = 2.45$.
>
> **Answer:** $q'' = 0.9382$ MW/m^2; $DNBR = 2.452$

### NEAP4

A PWR reload batch requires 28.0 metric tons of 3.50% enriched uranium ($x_p = 0.0350$). The enrichment cascade is fed with natural uranium ($x_f = 0.00711$) and discharges depleted uranium tails at an assay of 0.22% ($x_t = 0.0022$).

> [!question]- Part 1. Find the feed-to-product mass ratio $F/P$.
> **Hint**
>
> $F/P = (x_p - x_t) / (x_f - x_t)$.
>
> **Work**
>
> $F/P = (0.0350 - 0.0022) / (0.00711 - 0.0022) = 6.680$.
>
> **Answer:** $F/P = 6.680$

> [!question]- Part 2. Find the required natural uranium feed $F$ and depleted uranium tails $T$ (both in metric tons).
> **Hint**
>
> $F = (F/P) P$ and $T = F - P$.
>
> **Work**
>
> $F = (6.680)(28.0) = 187.0\text{ t}$; $T = 187.0 - 28.0 = 159.0\text{ t}$.
>
> **Answer:** $F = 187.0$ tU; $T = 159.0$ tU

### NEAP5

Compare two 250 $\text{MW}_e$ advanced nuclear modules operating at a 90% annual capacity factor (365 days/yr): an integral water-cooled SMR with net thermal efficiency $\eta_{\text{SMR}} = 32\%$ and a helium-cooled Gen IV VHTR with $\eta_{\text{VHTR}} = 48\%$. Both reject waste heat to once-through cooling water ($c_p = 4.187\text{ kJ/(kg}\cdot\text{K)}$, $\rho = 1{,}000\text{ kg/m}^3$) with a 8 ${}^\circ\text{C}$ temperature rise. Take $^{235}\text{U}$ consumption as $1.230\text{ g/MWd}_{\text{th}}$.

> [!question]- Part 1. Find the required core thermal ratings $P_{\text{th,SMR}}$ and $P_{\text{th,VHTR}}$ (in $\text{MW}_{\text{th}}$).
> **Hint**
>
> $P_{\text{th}} = P_e / \eta_{\text{th}}$.
>
> **Work**
>
> $P_{\text{th,SMR}} = 250 / 0.32 = 781.2\text{ MW}_{\text{th}}$; $P_{\text{th,VHTR}} = 250 / 0.48 = 520.8\text{ MW}_{\text{th}}$.
>
> **Answer:** $P_th,SMR = 781.2$ MW_th; $P_th,VHTR = 520.8$ MW_th

> [!question]- Part 2. Find the cooling-water flow rate for the VHTR (in $\text{m}^3/\text{s}$) and the percentage reduction in waste heat rejection compared with the SMR.
> **Hint**
>
> $Q_{\text{rej}} = P_{\text{th}} - P_e$ and $\dot{V}_{\text{cw}} = Q_{\text{rej}}(\text{kW}) / (4.187 \Delta T \times 1000)$.
>
> **Work**
>
> $Q_{\text{rej,SMR}} = 531.2\text{ MW}_{\text{th}}$, $Q_{\text{rej,VHTR}} = 270.8\text{ MW}_{\text{th}}$ (reduction $= 49.0\%$); $\dot{V}_{\text{cw,VHTR}} = 8.09\text{ m}^3/\text{s}$.
>
> **Answer:** $V_dot_cw,VHTR = 8.086$ m^3/s; $Q_rej drop = 49.02$ %

> [!question]- Part 3. Find the annual $^{235}\text{U}$ mass saved by choosing the VHTR over the SMR (in kg/yr).
> **Hint**
>
> $m_{235} = P_{\text{th}} \times 365 \times \text{CF} \times 0.001230\text{ kg/MWd}_{\text{th}}$; take the difference.
>
> **Work**
>
> $m_{\text{SMR}} = 315.7\text{ kg/yr}$, $m_{\text{VHTR}} = 210.4\text{ kg/yr}$; $\Delta m_{\text{saved}} = 105.2\text{ kg/yr}$.
>
> **Answer:** $Delta m_235 = 105.2$ kg/yr

### NEAP6

A 3800 $\text{MW}_{\text{th}}$ PWR scrams after 500 days of continuous full-power operation. Using the Way-Wigner correlation $P_d(t)/P_0 = 0.066[t^{-0.2} - (t + t_0)^{-0.2}]$, evaluate decay heat at $t = 8.0\text{ h}$ after shutdown. Take atmospheric latent heat of vaporization $h_{fg} = 2{,}257\text{ kJ/kg}$.

> [!question]- Part 1. Find the decay heat percentage $P_d/P_0$ (in %) and decay thermal power $P_d$ (in $\text{MW}_{\text{th}}$) at $t = 8.0\text{ h}$.
> **Hint**
>
> Convert BOTH $t$ and $t_0$ to seconds before plugging into the Way-Wigner formula.
>
> **Work**
>
> $t = 28,800\text{ s}$, $t_0 = 43,200,000\text{ s}$; $P_d/P_0 = 0.066[(28,800)^{-0.2} - (28,800 + 43,200,000)^{-0.2}] = 0.65\%$; $P_d = 24.72\text{ MW}_{\text{th}}$.
>
> **Answer:** $P_d/P_0 = 0.6505$ %; $P_d = 24.72$ MW_th

> [!question]- Part 2. Find the minimum emergency makeup water flow rate $\dot{m}_{\text{boil}}$ (in kg/s and t/h) to remove this decay heat by atmospheric boiling.
> **Hint**
>
> $\dot{m}_{\text{boil}} = P_d(\text{kW}) / h_{fg}$ and multiply kg/s by $3.6$ to get t/h.
>
> **Work**
>
> $\dot{m}_{\text{boil}} = (24.72 \times 1000) / 2257 = 10.95\text{ kg/s} = 39.4\text{ t/h}$.
>
> **Answer:** $m_dot_boil = 10.95$ kg/s; $m_dot_boil = 39.43$ t/h

### NEAP7

A Deuterium-Tritium (D-T) fusion blanket produces 2100 $\text{MW}_{\text{th}}$ purely from D-T reactions ($Q = 17.6\text{ MeV}$ per reaction). Take $1\text{ MeV} = 1.6022 \times 10^{-13}\text{ J}$, $N_A = 6.0221 \times 10^{23}\text{ mol}^{-1}$, $M_D = 2.0141\text{ g/mol}$, and $M_T = 3.0160\text{ g/mol}$.

> [!question]- Part 1. Find the required D-T fusion reaction rate $R_{\text{fus}}$ (in $10^{20}\text{ reactions/s}$).
> **Hint**
>
> $R_{\text{fus}} = P_{\text{fus}}(\text{W}) / Q(\text{J})$.
>
> **Work**
>
> $Q = 17.6 \times 1.6022 \times 10^{-13} = 2.820 \times 10^{-12}\text{ J}$; $R_{\text{fus}} = (2100 \times 10^6) / (2.820 \times 10^{-12}) = 7.45 \times 10^{20}\text{ s}^{-1}$.
>
> **Answer:** $R_fus = 7.447$ 10^20 s^-1

> [!question]- Part 2. Find the daily mass consumption of deuterium, tritium, and total D+T fuel (all in g/day).
> **Hint**
>
> $\dot{m} = (R_{\text{fus}} \times 86{,}400 / N_A) M$.
>
> **Work**
>
> $\dot{m}_D = 215.2\text{ g/day}$, $\dot{m}_T = 322.2\text{ g/day}$, $\dot{m}_{\text{D+T}} = 537.4\text{ g/day}$.
>
> **Answer:** $m_dot_D = 215.2$ g/day; $m_dot_T = 322.2$ g/day; $m_dot_D+T = 537.4$ g/day

### NEAP8

A proposed Generation III+ nuclear plant has an overnight capital cost of $\$5000/\text{kW}_e$ plus 20% in Interest During Construction (IDC). Take a real discount rate $i = 6\%$, amortization period $n = 40$ years, fixed O&M $C_{\text{O\&M,fix}} = \$120/(\text{kW}\cdot\text{yr})$, variable O&M $\$2.50/\text{MWh}$, nuclear fuel $\$7.50/\text{MWh}$, and decommissioning fund $\$1.50/\text{MWh}$.

> [!question]- Part 1. Find the total capitalized cost $C_{\text{cap}}$ (in $\text{USD/kW}_e$) and the Capital Recovery Factor (CRF).
> **Hint**
>
> $C_{\text{cap}} = C_{\text{overnight}}(1 + \text{IDC})$ and $\text{CRF} = \frac{i(1+i)^n}{(1+i)^n - 1}$.
>
> **Work**
>
> $C_{\text{cap}} = 5000(1 + 20/100) = 6,000\text{ USD/kW}_e$; $\text{CRF} = 0.06646$.
>
> **Answer:** $C_cap = 6,000$ USD/kW_e; $CRF = 0.06646$

> [!question]- Part 2. Find the LCOE at baseload operation ($\text{CF} = 88\%$) and at part-load operation ($\text{CF} = 60\%$) (both in USD/MWh).
> **Hint**
>
> $\text{LCOE} = \frac{(\text{CRF}\cdot C_{\text{cap}} + C_{\text{O\&M,fix}})\times 1000}{8760\cdot\text{CF}} + 11.50$.
>
> **Work**
>
> $\text{LCOE}_{\text{base}} = 78.80\text{ USD/MWh}$; $\text{LCOE}_{\text{part}} = 110.20\text{ USD/MWh}$ (a 39.9% increase).
>
> **Answer:** $LCOE_base = 78.80$ USD/MWh; $LCOE_part = 110.20$ USD/MWh


## Terms

> [!question]- NEAT1. Fissile nuclide vs. fertile nuclide (with $^{235}\text{U}$ and $^{238}\text{U}$)
> A **fissile** nuclide ($^{235}\text{U}$) fissions readily with low-energy thermal neutrons ($0.0253\text{ eV}$). A **fertile** nuclide ($^{238}\text{U}$) cannot sustain a thermal chain reaction (fast fission threshold $\sim 1\text{ MeV}$) but captures neutrons to breed fissile $^{239}\text{Pu}$.

> [!question]- NEAT2. Radiative capture ($\alpha = \sigma_\gamma / \sigma_f$) in $^{235}\text{U}$
> Non-fission neutron absorption in $^{235}\text{U}$ that forms $^{236}\text{U}$ and emits a gamma ray instead of splitting the nucleus. For thermal neutrons, $\alpha \approx 0.169$ ($\approx 14.5\%$ of absorptions), raising $^{235}\text{U}$ consumption from $1.05$ to $1.23\text{ g/MWd}_{\text{th}}$.

> [!question]- NEAT3. Microscopic cross-section ($\sigma$), macroscopic cross-section ($\Sigma$), and neutron flux ($\phi$)
> $\sigma$ is the effective target area per nucleus ($1\text{ b} = 10^{-24}\text{ cm}^2$); $\Sigma = N\sigma$ ($\text{cm}^{-1}$) is interaction probability per unit path length; $\phi = nv$ ($\text{n/(cm}^2\cdot\text{s)}$) is total neutron path length per unit volume per second.

> [!question]- NEAT4. Moderator and Moderating Ratio ($\text{MR}$)
> A light-nucleus material that slows $2\text{ MeV}$ prompt neutrons to thermal energy with minimal absorption, ranked by $\text{MR} = \xi \Sigma_s / \Sigma_a$ ($\text{H}_2\text{O} = 71$, $\text{Be} = 143$, graphite $= 192$, $\text{D}_2\text{O} = 5{,}670$).

> [!question]- NEAT5. Delayed neutrons and prompt criticality
> A small fraction $\beta$ of fission neutrons ($0.65\%$ for $^{235}\text{U}$, $0.21\%$ for $^{239}\text{Pu}$) emitted seconds after fission from precursor beta decay, slowing power transients to mechanical timescales. **Prompt criticality** occurs at $\rho \ge \beta_{\text{eff}}$ ($\ge \$1.00$), where prompt neutrons alone sustain a millisecond runaway.

> [!question]- NEAT6. Fuel temperature (Doppler) coefficient ($\alpha_F$) and void coefficient ($\alpha_V$)
> $\alpha_F < 0$ arises from Doppler broadening of $^{238}\text{U}$ resonance absorption peaks as fuel heats up, inserting instant negative reactivity. $\alpha_V$ is the reactivity response to steam voids: negative in LWRs (boiling removes water moderator), positive in graphite-moderated RBMKs.

> [!question]- NEAT7. Xenon-135 poisoning and the post-shutdown iodine pit
> $^{135}\text{Xe}$ ($\sigma_a \approx 2.6 \times 10^6\text{ b}$) forms mainly from $^{135}\text{I}$ decay ($t_{1/2} = 6.57\text{ h}$). After shutdown, neutron burnout stops while $^{135}\text{I}$ keeps decaying into $^{135}\text{Xe}$, peaking at $8$ to $11\text{ h}$ (up to $-3{,}000\text{ pcm}$) and delaying restart $24$ to $40\text{ h}$.

> [!question]- NEAT8. Critical Heat Flux (CHF), Departure from Nucleate Boiling (DNB), and dryout
> CHF is the surface heat flux where boiling transitions to an insulating vapor film, causing cladding temperatures to spike rapidly. This boiling crisis is called **DNB** in PWRs and **dryout** in BWRs; cores enforce $\text{DNBR} \ge 1.30$.

> [!question]- NEAT9. Integral Pressurized Water Reactor (iPWR) SMR and LB-LOCA
> An **iPWR SMR** ($\le 300\text{ MW}_e$) houses the core, helical steam generators, and pressurizer inside a single pressure vessel, removing large external primary coolant pipes and physically eliminating a **Large-Break Loss-of-Coolant Accident (LB-LOCA)**.

> [!question]- NEAT10. Defense-in-Depth and the three physical containment barriers
> The IAEA five-level safety philosophy backed by three physical barriers confining fission products: (1) $\text{UO}_2$ ceramic pellet and Zircaloy cladding, (2) reactor pressure vessel and primary coolant boundary, and (3) steel-lined reinforced concrete containment building.


## Theory check

> [!question]- NEAC1. Light water slows neutrons in ~18 collisions vs. ~35 for heavy water. Why can CANDU burn natural uranium ($0.711\%$ $^{235}\text{U}$) while a PWR cannot?
> Hydrogen in light water absorbs far more thermal neutrons than deuterium in heavy water ($\text{MR} = 71$ vs. $5{,}670$). With natural uranium in light water, hydrogen capture lowers thermal utilization $f$ enough to keep $k_\infty < 1$.

> [!question]- NEAC2. How does a $+150\text{ pcm}$ reactivity insertion compare in a $^{239}\text{Pu}$ core ($\beta_{\text{eff}} = 0.0021$) versus a $^{235}\text{U}$ core ($\beta_{\text{eff}} = 0.0065$)?
> In $^{235}\text{U}$, $+150\text{ pcm}$ is only $\$0.23$ (well below prompt criticality). In $^{239}\text{Pu}$, it is $0.00150/0.0021 = \$0.71$, much closer to prompt criticality with a far shorter reactor period.

> [!question]- NEAC3. Why does halving a $\text{UO}_2$ pellet's diameter at fixed linear heat rate $q'$ NOT lower $\Delta T_{\text{fuel}} = T_{\text{CL}} - T_{fo}$?
> Uniform cylindrical heat generation gives $\Delta T_{\text{fuel}} = q'/(4\pi k_f)$, which is independent of radius $R_f$. Designers use thinner pins to spread core power across more rods (lowering $q'$ per rod) and increase surface area.

> [!question]- NEAC4. Why does a Sodium-Cooled Fast Reactor (SFR) require an intermediate non-radioactive sodium loop?
> Primary sodium passing through the core becomes radioactive ($^{24}\text{Na}$). The intermediate loop isolates radioactive primary sodium from the steam generator so a tube leak and sodium-water reaction cannot release radioactive sodium.

> [!question]- NEAC5. If control rods stop fission within 2 seconds during a SCRAM, why did Fukushima Daiichi still suffer core meltdowns hours later?
> Stopping fission does not stop **decay heat** from accumulated fission products ($\sim 6$ to $7\%$ initially, $\sim 1\%$ at 1 hour). When the tsunami caused a Station Blackout (SBO), loss of cooling boiled the cores dry and triggered exothermic Zircaloy-steam oxidation ($\text{Zr} + 2\text{H}_2\text{O} \to \text{ZrO}_2 + 2\text{H}_2$).

> [!question]- NEAC6. Compare the physical root causes of Three Mile Island (1979) and Chernobyl (1986).
> Three Mile Island (PWR) was caused by a stuck-open relief valve (PORV) and ambiguous instrumentation that led operators to throttle ECCS, though containment held. Chernobyl (RBMK-1000) suffered a prompt-critical surge from a **positive void coefficient** and graphite-tipped control rods with no pressure containment.

> [!question]- NEAC7. Why does a D-T fusion power plant require a lithium blanket surrounding the plasma chamber?
> Tritium ($^3\text{H}$, $t_{1/2} = 12.3\text{ yr}$) does not occur naturally in commercial quantities. The $14.1\text{ MeV}$ fusion neutrons strike $^6\text{Li}$ in the blanket ($^6\text{Li} + n \to {}^4\text{He} + {}^3\text{H} + 4.8\text{ MeV}$) to both extract thermal energy and breed fresh tritium fuel.

> [!question]- NEAC8. Why is nuclear LCOE highly sensitive to capacity factor, and what are the Philippine PEP 2023-2050 nuclear targets under EO 164?
> Capital cost plus IDC and fixed O&M account for $\sim 85\%$ of nuclear LCOE (fuel is $<10\%$), so running at part load sharply raises cost per MWh. Under EO 164 (2022) and PEP 2023-2050, the Philippines targets $1{,}200\text{ MW}$ by 2032, $2{,}400\text{ MW}$ by 2035, and $4{,}800\text{ MW}$ by 2050, contingent on IAEA Milestones Phase 2 and an independent regulator (PhilATOM).
