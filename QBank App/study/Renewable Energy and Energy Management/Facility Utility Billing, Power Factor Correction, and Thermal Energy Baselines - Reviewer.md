---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Energy management & auditing"
drill: re-facility-utility-billing-power
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - utility-billing
  - power-factor-correction
  - thermal-baselines
  - reviewer
---
# Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines - Reviewer

> [!abstract] What this lesson asks for
> - Compute industrial electricity bills with 15-minute demand intervals, ratchet clauses, PF penalties, and TOU load shifting.
> - Separate displacement PF from true PF under harmonic distortion ($\text{THD}_I$).
> - Size three-phase Delta/Wye capacitor banks with voltage derating and feeder $I^2R$ loss savings.
> - Size overexcited synchronous motors for combined shaft drive and reactive compensation.
> - Derive the economical target PF ($\cos\phi_{2,\text{opt}}$), transformer $\text{kVA}$ release, and harmonic resonance / $7\%$ detuning.
> - Convert multi-fuel bills ($\text{GJ}$, $\text{TOE}$, $\text{kWh}_{\text{eq}}$), separate HHV/LHV and site/source energy, and compare delivered heat cost ($\text{PHP/GJ}$).
> - Fit an OLS thermal baseline, check ASHRAE Guideline 14 limits, avoid the raw SEC fallacy, and read a CUSUM chart.

Full treatment, derivations, and expanded steps: [[Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines]].

## 1. Terms

- **Unbundled electricity bill:** Splits monthly charges into energy ($\text{PHP/kWh}$: generation, system loss, distribution, universal charges, FiT-All), peak demand ($\text{PHP/kW}\cdot\text{mo}$ or $\text{PHP/kVA}\cdot\text{mo}$), PF adjustment (usually below $0.85$ lagging), and fixed metering charges.
- **15-minute demand interval ($t_d$):** Averaging window that ignores brief motor inrush while tracking transformer thermal loading. Modern meters use a rolling window updated every 1 to 5 minutes.
- **Demand ratchet clause:** Sets monthly billing demand to at least $70\%$ to $85\%$ of the highest peak demand recorded in the prior 11 months.
- **TOU and declining-block tariffs:** TOU prices daytime peak $\text{kWh}$ above night/weekend off-peak $\text{kWh}$ (enabling load shifting). Declining-block rates drop unit price at higher blocks; value energy savings at the marginal (tail-block) rate, not the average bill rate.

![[fub-01-utility-bill-demand-profile.webp|420]]
*Daily 15-minute load profile with TOU peak window and peak-shaving cap (left), and 12-month measured vs. 80% ratcheted billing demand (right).*

- **Displacement vs. True PF (DPF vs. TPF):** $\text{DPF}=\cos\phi$ applies to the $60\,\text{Hz}$ fundamental. Nonlinear loads (VFDs, rectifiers) add harmonic distortion power $D$, cutting $\text{TPF}=P/S_{\text{true}}$. Shunt capacitors cancel $Q$ (raising DPF) but cannot remove $D$.
- **APFC panel and capacitor placement:** Microprocessor CT relays switch polypropylene capacitor steps (bleed resistors discharge cans below $50\,\text{V}$ within 1 min). Placement: Individual (motor terminals, cuts branch losses, cap at $\le 90\%$ of motor no-load $\text{kVAR}$ to prevent self-excitation); Group (MCC bus); Central (main switchgear, lowest cost per $\text{kVAR}$, easiest detuning).
- **Overexcited synchronous motor / condenser:** Excited above unity PF, it draws active power $P_{\text{shaft}}/\eta_m$ while supplying leading $\text{kVAR}$ ($Q_m<0$); running unloaded makes it a synchronous condenser.

![[fub-02-pf-phasor-and-harmonics.webp|420]]
*Power triangle before and after 378.1 kVAR derated compensation with true PF relation (left), and Delta vs. Wye capacitor wiring (right).*

- **Parallel harmonic resonance ($h_r$) and $7\%$ detuning:** Shunt capacitors and transformer inductance $X_s$ can resonate near VFD harmonics ($5\text{th}, 7\text{th}, 11\text{th}, 13\text{th}$). A $7\%$ series reactor ($p=X_L/X_C=0.07$) tunes the branch to $h_t=3.78$ ($226.8\,\text{Hz}$ at $60\,\text{Hz}$), staying inductive for $h\ge 5$; terminal voltage rises by $1/(1-p)=1.075$ (use $525\,\text{V}$ cans on a $440$ to $460\,\text{V}$ bus).

![[fub-03-economical-pf-and-resonance.webp|420]]
*Economical PF net annual savings peaking at 0.963 (left), and bus parallel harmonic impedance showing undetuned 7th-harmonic resonance vs. 7% detuning (right).*

- **HHV vs. LHV:** HHV (ASME PTC 4 / Philippine DOE standard) includes water-vapor latent heat ($h_{fg}\approx 2{,}442\,\text{kJ/kg}$ at $25^\circ\text{C}$); LHV excludes it. Boiler $\eta_{\text{LHV}}$ is $6\%$ to $11\%$ higher than $\eta_{\text{HHV}}$.
- **Site vs. source energy:** Site energy is metered at the plant boundary ($1\,\text{kWh}=3.6\,\text{MJ}$); RA 11285 / DOE DC2023-12-0037 Designated Establishment thresholds (Type 1: $500{,}000$ to $4{,}000{,}000\,\text{kWh}_{\text{eq}}/\text{yr}$; Type 2: $\ge 4{,}000{,}000$) use site $\text{kWh}_{\text{eq}}$. Source energy divides site electricity by grid efficiency ($\eta_{\text{grid}}\approx 0.33$ to $0.40$).
- **Boiler efficiency and Sankey balance:** Direct method divides steam output by fuel input; indirect method sums flue-gas, moisture, blowdown, and radiation losses. A Sankey balance also tracks downstream pipe, trap, and condensate losses.

![[fub-04-thermal-sankey-and-cost.webp|420]]
*Facility thermal Sankey balance from 100% Bunker C HHV input to 69.5% useful process heat (left), and delivered useful heat cost across four technologies (right).*

- **OLS baseline and SEC fallacy:** Regression $E_{\text{pred}}=E_0+mP_{\text{prod}}$ separates fixed baseload $E_0$ from marginal intensity $m$. Raw $\text{SEC}=E_0/P_{\text{prod}}+m$ drops hyperbolically at higher output without real efficiency gains.
- **Degree-days and CUSUM:** $\text{CDD}$ and $\text{HDD}$ normalize weather against balance point $T_{\text{bal}}$ ($18.3^\circ\text{C}$ standard; $20$ to $22^\circ\text{C}$ tropical). CUSUM accumulates residuals $r_k=E_{\text{actual},k}-E_{\text{pred},k}$: flat matches baseline, downward confirms savings, upward signals faults, and a bend marks the month of change.

![[fub-05-baseline-regression-sec-cusum.webp|420]]
*12-month OLS baseline (top left), hyperbolic SEC curve (top right), and 6-month post-retrofit CUSUM chart showing economizer savings and Month-4 drift (bottom).*

## 2. Formulas

### Electrical billing and demand tariffs
- Demand and ratchet ($\text{kW}$ or $\text{kVA}$): $P_d=\Delta E_{\text{interval}}/t_d$, $\quad P_{\text{bill}}=\max(P_{\text{meas}},\,r_{\text{ratchet}}P_{\text{peak,11-mo}},\,P_{\text{contract,min}})$
- Monthly average PF, Load Factor, Demand Factor:
$$\text{PF}_{\text{avg}}=\frac{\text{kWh}}{\sqrt{\text{kWh}^2+\text{kVARh}^2}} \qquad \text{LF}=\frac{E_{\text{month}}}{P_{\text{peak}}t_{\text{month}}} \qquad \text{DF}=\frac{P_{\text{peak}}}{P_{\text{connected}}}$$

### Power factor correction, economical PF, and harmonics
- True PF with harmonics: $\text{TPF}=\dfrac{\cos\phi}{\sqrt{1+\text{THD}_I^2}}$, $\quad S_{\text{true}}=\sqrt{P^2+Q^2+D^2}$ ($\text{kVA}$)
- Capacitor sizing ($\text{kVAR}$) and derating:
$$Q_c=P(\tan\phi_1-\tan\phi_2) \qquad Q_{\text{actual}}=Q_{\text{rated}}\left(\frac{V_{\text{actual}}}{V_{\text{rated}}}\right)^2\left(\frac{f_{\text{actual}}}{f_{\text{rated}}}\right)$$
- Three-phase capacitance ($\text{F}$, $\omega=2\pi f$, line-to-line $V_L$): $C_\Delta=\dfrac{Q_c}{3\omega V_L^2}$, $\quad C_Y=\dfrac{Q_c}{\omega V_L^2}=3C_\Delta$
- Feeder $I^2R$ loss reduction: $\dfrac{\Delta P_{\text{loss}}}{P_{\text{loss},1}}=1-\left(\dfrac{\text{PF}_1}{\text{PF}_2}\right)^2$
- Economical target PF ($C$ in $\text{PHP/kVAR}\cdot\text{yr}$, $A$ in $\text{PHP/kVA}\cdot\text{yr}$):
$$\sin\phi_{2,\text{opt}}=\frac{C}{A} \qquad \cos\phi_{2,\text{opt}}=\sqrt{1-\left(\frac{C}{A}\right)^2}$$
- Transformer release: $\Delta S=P(1/\text{PF}_1-1/\text{PF}_2)$ ($\text{kVA}$); added load at constant $S_1$: $\Delta P=S_1(\text{PF}_2-\text{PF}_1)$ ($\text{kW}$)
- Harmonic resonance and detuning: $h_r=\sqrt{\dfrac{S_{\text{sc}}}{Q_c}}=\sqrt{\dfrac{S_{\text{tx}}}{Z_{\text{pu}}Q_c}}$, $\quad h_t=\dfrac{1}{\sqrt{p}}$

### Thermal accounting, baselines, and CUSUM
- Conversions: $1\,\text{kWh}=3{,}600\,\text{kJ}=0.0036\,\text{GJ}$; $\quad 1\,\text{TOE}=41.868\,\text{GJ}=11{,}630\,\text{kWh}_{\text{eq}}$
- Fuel and source energy ($\text{GJ}$): $E_{\text{fuel}}=\dfrac{V_{\text{fuel}}\rho_{\text{fuel}}\text{HHV}}{10^6}$, $\quad E_{\text{source}}=\dfrac{E_{\text{elec,site}}}{\eta_{\text{grid}}}+\sum E_{\text{fuel,site}}$
- Delivered useful heat cost ($\text{PHP/GJ}$): $c_{\text{useful}}=c_{\text{fuel,GJ}}/\eta_{\text{conv}}$ (heat pump: $c_{\text{elec,GJ}}/\text{COP}$)
- OLS baseline and SEC: $E_{\text{pred}}=E_0+mP_{\text{prod}}$, $\quad m=S_{PE}/S_{PP}$, $\quad E_0=\bar{E}-m\bar{P}$, $\quad \text{SEC}=E_0/P_{\text{prod}}+m$
- Degree-days (${}^\circ\text{C}\cdot\text{day}$): $\text{CDD}=\sum\max(0,T_{\text{avg},d}-T_{\text{bal}})$, $\quad \text{HDD}=\sum\max(0,T_{\text{bal}}-T_{\text{avg},d})$
- ASHRAE Guideline 14 monthly limits ($p=2$) and CUSUM:
$$\text{CV(RMSE)}=\frac{1}{\bar{E}}\sqrt{\frac{\text{SSE}}{n-p}}\times 100\%\le 15\% \qquad \text{NMBE}=\frac{\sum(E_k-\hat{E}_k)}{(n-p)\bar{E}}\times 100\%\in[-5\%,+5\%]$$
$$\text{CUSUM}_n=\sum_{k=1}^{n}(E_{\text{actual},k}-E_{\text{pred},k})$$

## 3. Worked answers

### Example 1. Ratcheted TOU bill, PF penalty, and load shifting
Given: $720\,\text{h/mo}$; $165{,}000\,\text{kWh}$ peak ($\text{PHP}\,9.40/\text{kWh}$); $255{,}000\,\text{kWh}$ off-peak ($\text{PHP}\,5.80/\text{kWh}$); $336{,}000\,\text{kVARh}$; $P_{\text{meas}}=860\,\text{kW}$; $P_{\text{11-mo}}=1{,}250\,\text{kW}$; $80\%$ ratchet; demand $\text{PHP}\,620/(\text{kW}\cdot\text{mo})$; PF floor $0.85$; fixed $\text{PHP}\,4{,}500/\text{mo}$; shift $45{,}000\,\text{kWh/mo}$, $C_0=\text{PHP}\,3{,}200{,}000$, $i=12\%$, $n=5\,\text{yr}$.
- $P_{\text{ratchet}}=0.80(1{,}250\,\text{kW})=1{,}000.0\,\text{kW}\implies P_{\text{bill,base}}=\max(860,1{,}000)=\boxed{1{,}000.0\,\text{kW}}$
- $E_{\text{tot}}=420{,}000\,\text{kWh}$; $\quad\text{PF}_{\text{avg}}=420{,}000/\sqrt{420{,}000^2+336{,}000^2}=\boxed{0.781\,\text{lagging}}$
- $P_{\text{avg}}=420{,}000/720=583.33\,\text{kW}\implies\text{LF}_{\text{meas}}=583.33/860=\boxed{67.8\%}$, $\quad\text{LF}_{\text{bill}}=583.33/1{,}000=\boxed{58.3\%}$
- $P_{\text{bill,adj}}=1{,}000(0.85/0.7809)=\boxed{1{,}088.5\,\text{kW}}$
- $\text{Bill}=1{,}088.53(620)+165{,}000(9.40)+255{,}000(5.80)+4{,}500=\boxed{\text{PHP}\,3{,}709{,}389}$ ($\text{PHP}\,8.83/\text{kWh}$)
- $S_{\text{yr}}=12(45{,}000)(9.40-5.80)=\text{PHP}\,1{,}944{,}000/\text{yr}\implies\text{SPP}=3{,}200{,}000/1{,}944{,}000=\boxed{1.65\,\text{yr}}$
- $n_{\text{DPB}}=-\ln(1-3{,}200{,}000\times 0.12/1{,}944{,}000)/\ln(1.12)=\boxed{1.94\,\text{yr}}$; $\quad\text{NPV}=1{,}944{,}000(3.60478)-3{,}200{,}000=\boxed{\text{PHP}\,3{,}807{,}685}$

### Example 2. Delta capacitor sizing and voltage derating
Given: $440\,\text{V}$, $60\,\text{Hz}$, $3\phi$, $P=600\,\text{kW}$ at $0.72$ lagging; target $0.95$; $480\,\text{V}$-rated bank ($450\,\text{kVAR}$ installed).
- $Q_{c,\text{req}}=600(\tan\arccos 0.72-\tan\arccos 0.95)=600(0.96385-0.32868)=\boxed{381.1\,\text{kVAR}}$
- $Q_{\text{np,req}}=381.10(480/440)^2=\boxed{453.5\,\text{kVAR}}$; $\quad Q_{\text{actual}}=450(440/480)^2=\boxed{378.1\,\text{kVAR}}$
- $Q_{2,\text{actual}}=600(0.96385)-378.12=200.19\,\text{kVAR}\implies\text{PF}_{2,\text{actual}}=\cos\arctan(200.19/600)=\boxed{0.949\,\text{lagging}}$
- $C_\Delta=378{,}125/[3(376.991)(440^2)]=\boxed{1{,}727\,\mu\text{F}}$; $\quad C_Y=3C_\Delta=\boxed{5{,}181\,\mu\text{F}}$
- $\Delta I=1{,}093.47-829.96=\boxed{263.5\,\text{A}}$; $\quad\%\Delta P_{\text{loss}}=[1-(0.72/0.9486)^2]\times 100\%=\boxed{42.4\%}$

### Example 3. Overexcited synchronous motor compensation
Given: Existing $500\,\text{kW}$ at $0.75$ lagging; added compressor $P_{\text{shaft}}=150\,\text{kW}$, $\eta_m=0.92$; target $\text{PF}_{\text{tot}}=0.92$ lagging.
- $P_{m,\text{in}}=150/0.92=\boxed{163.0\,\text{kW}}$; $\quad P_{\text{tot}}=500+163.04=\boxed{663.0\,\text{kW}}$
- $Q_m=663.04\tan(\arccos 0.92)-500\tan(\arccos 0.75)=282.46-440.96=\boxed{-158.5\,\text{kVAR}\,\text{(leading)}}$
- $S_m=\sqrt{163.04^2+(-158.50)^2}=\boxed{227.4\,\text{kVA}}$; $\quad\text{PF}_m=163.04/227.39=\boxed{0.717\,\text{leading}}$

### Example 4. Economical PF and harmonic resonance
Given: $1{,}500\,\text{kVA}$ transformer ($Z=5.5\%$); $P=800\,\text{kW}$ at $0.76$ lagging; demand $\text{PHP}\,400/(\text{kVA}\cdot\text{mo})$; bank $\text{PHP}\,6{,}200/\text{kVAR}$, $n=10\,\text{yr}$, $i=12\%$, O&M $\text{PHP}\,200/(\text{kVAR}\cdot\text{yr})$; $450\,\text{kVAR}$ on $60\,\text{Hz}$ bus.
- $A=400(12)=\boxed{\text{PHP}\,4{,}800/(\text{kVA}\cdot\text{yr})}$; $\quad C=6{,}200(0.17698)+200=\boxed{\text{PHP}\,1{,}297.30/(\text{kVAR}\cdot\text{yr})}$
- $\sin\phi_{2,\text{opt}}=1{,}297.30/4{,}800=0.27027\implies\cos\phi_{2,\text{opt}}=\sqrt{1-0.27027^2}=\boxed{0.963\,\text{lagging}}$
- $Q_{c,\text{opt}}=800(0.85519-0.28072)=\boxed{459.6\,\text{kVAR}}$; $\quad\Delta S_{\text{opt}}=800/0.76-800/0.9628=\boxed{221.7\,\text{kVA}}$
- $S_{\text{net,opt}}=4{,}800(221.71)-1{,}297.30(459.55)=\boxed{\text{PHP}\,468{,}018/\text{yr}}$ (vs. $\text{PHP}\,409{,}988/\text{yr}$ at $0.995$, losing $\text{PHP}\,58{,}030/\text{yr}$)
- $S_{\text{sc}}=1{,}500/0.055=27{,}272.73\,\text{kVA}\implies h_r=\sqrt{27{,}272.73/450}=\boxed{7.78}$ (near $7\text{th}$); $7\%$ reactor gives $h_t=1/\sqrt{0.07}=\boxed{3.78}$ ($226.8\,\text{Hz}$, safe below $5\text{th}$)

### Example 5. Multi-fuel accounting, HHV/LHV efficiency, and delivered heat cost
Given: $310{,}000\,\text{kWh/mo}$ at $\text{PHP}\,9.20/\text{kWh}$ ($\eta_{\text{grid}}=0.36$); Bunker C $42{,}000\,\text{L/mo}$ ($\rho=0.96\,\text{kg/L}$, $\text{HHV}=42{,}800$, $\text{LHV}=40{,}200\,\text{kJ/kg}$, $\text{PHP}\,44/\text{L}$); diesel $6{,}500\,\text{L/mo}$ ($\rho=0.85\,\text{kg/L}$, $\text{HHV}=45{,}500\,\text{kJ/kg}$, $\text{PHP}\,60/\text{L}$); steam $575\,\text{t/mo}$ ($h_g=2{,}769.1$, $h_f=334.97\,\text{kJ/kg}$).
- $E_{\text{site}}=1{,}116.00+1{,}725.70+251.39=\boxed{3{,}093.1\,\text{GJ/mo}}$ ($73.88\,\text{TOE/mo}$; $10.31\,\text{GWh}_{\text{eq}}/\text{yr}$, **Type 2 DE**)
- $E_{\text{source}}=1{,}116.00/0.36+1{,}725.70+251.39=\boxed{5{,}077.1\,\text{GJ/mo}}$
- $Q_{\text{steam}}=575{,}000(2{,}769.1-334.97)/10^6=1{,}399.62\,\text{GJ/mo}\implies\eta_{b,\text{HHV}}=\boxed{81.1\%}$, $\quad\eta_{b,\text{LHV}}=\boxed{86.4\%}$
- Useful heat cost ($\text{PHP/GJ}$): Heat Pump ($\text{COP}=3.5$) $\boxed{730}$; Bunker C $\boxed{1{,}320}$; Diesel ($\eta=0.84$) $\boxed{1{,}847}$; Electric res. ($\eta=0.98$) $\boxed{2{,}608}$

### Example 6. OLS thermal baseline, SEC fallacy, and CUSUM
Given: $n=12$, $\bar{P}=597.50\,\text{t/mo}$, $\bar{E}=1{,}904.17\,\text{GJ/mo}$, $S_{PP}=158{,}425\,\text{t}^2$, $S_{PE}=347{,}325\,\text{t}\cdot\text{GJ}$, $S_{EE}=771{,}791.7\,\text{GJ}^2$, $\text{SSE}=10{,}329.43\,\text{GJ}^2$.
- $m=347{,}325/158{,}425=2.1924\,\text{GJ/t}$; $\quad E_0=1{,}904.17-2.1924(597.50)=594.23\,\text{GJ/mo}\implies\boxed{E_{\text{pred}}=594.2+2.192P_{\text{prod}}}$
- $R^2=1-10{,}329.43/771{,}791.67=\boxed{0.987}$; $\quad\text{CV(RMSE)}=(\sqrt{10{,}329.43/10}/1{,}904.17)\times 100\%=\boxed{1.69\%}$ ($\le 15\%$ pass)
- $\text{SEC}(420\,\text{t})=\boxed{3.607\,\text{GJ/t}}$ vs. $\text{SEC}(790\,\text{t})=\boxed{2.945\,\text{GJ/t}}$ ($18.4\%$ drop purely from baseload dilution)
- Post-retrofit CUSUM: Months 1 to 3 ($-114.3, -114.6, -121.2\,\text{GJ}$) reach $\boxed{-350.1\,\text{GJ}}$ (savings $116.7\,\text{GJ/mo}$); Months 4 to 6 reverse ($+59.6, +79.2, +108.0\,\text{GJ}$) to $\boxed{-103.3\,\text{GJ}}$ (fault averaging $+82.3\,\text{GJ/mo}$).

## 4. Traps

- **Valuing $\text{kWh}$ savings at the average bill rate:** Multiplying saved $\text{kWh}$ by $\text{Total Bill}/\text{kWh}$ double-counts fixed demand charges. Use the marginal rate for the active TOU window or tail block.
- **Ignoring a binding demand ratchet:** Shaving a low-season peak saves zero demand charge if an earlier peak locked in a higher ratchet floor.
- **Mixing $\text{kW}$ and $\text{kVA}$ demand billing:** Under $\text{kVA}$ billing, any PF gain cuts demand charges. Under $\text{kW}$ billing with a $0.85$ penalty floor, raising PF above $0.85$ saves zero demand charge unless a PF bonus applies.
- **Linear instead of squared capacitor derating:** Output scales with $(V_{\text{actual}}/V_{\text{rated}})^2$; $480\,\text{V}$ cans on a $440\,\text{V}$ bus deliver $84.0\%$ of nameplate $\text{kVAR}$, not $91.7\%$.
- **Swapping Delta and Wye capacitance:** $C_Y=3C_\Delta$, not $C_\Delta/3$. Use line-to-line $V_L$ in $C_\Delta=Q_c/(3\omega V_L^2)$ and convert $\text{kVAR}$ to $\text{VAR}$.
- **Motor self-excitation:** Cap fixed motor-terminal capacitors at $\le 90\%$ of the motor's no-load magnetizing $\text{kVAR}$.
- **Expecting capacitors to fix harmonic TPF:** Capacitors cancel fundamental $Q$ only; $\text{THD}_I$ caps true PF at $1/\sqrt{1+\text{THD}_I^2}$.
- **Mixing time bases in $\sin\phi_{2,\text{opt}}=C/A$:** Annualize both $C$ ($\text{PHP/kVAR}\cdot\text{yr}$) and $A$ ($\text{PHP/kVA}\cdot\text{yr}$), and enter $\%Z$ in $h_r$ as per-unit ($0.055$, not $5.5$).
- **Adding synchronous motor shaft power directly to plant $\text{kW}$:** Divide by $\eta_m$ first ($P_{m,\text{in}}=P_{\text{shaft}}/\eta_m$), and label $\text{PF}_m$ as leading.
- **Comparing HHV and LHV efficiencies or omitting fuel density:** Convert LHV quotes to HHV before comparing, and multiply fuel liters by $\rho$ ($\text{kg/L}$) before multiplying by $\text{HHV}$ ($\text{kJ/kg}$).
- **Raw SEC fallacy and CUSUM sign:** Higher output lowers raw SEC without real efficiency gains; in $\text{CUSUM}=\sum(E_{\text{actual}}-E_{\text{pred}})$, negative slope means savings and positive slope means waste.
