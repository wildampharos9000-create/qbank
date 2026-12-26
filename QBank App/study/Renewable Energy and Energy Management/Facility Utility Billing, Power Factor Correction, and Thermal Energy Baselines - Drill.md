---
type: drill-set
generated: drill_to_md
drill: re-facility-utility-billing-power
area: Power and Industrial Plant Engineering (PIPE)
subject: Renewable Energy and Energy Management
semester: 3rd Year - 2nd Semester
topic: "Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines"
companion: "[[Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines - Reviewer]]"
tags:
  - drill
---
# Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Facility Utility Billing, Power Factor Correction, and Thermal Energy Baselines - Reviewer]].

## Formulas from memory

> [!question]- FUBF1. Ratcheted monthly billing demand formula with measured peak, 11-month historical peak, and contract minimum
> $$P_{\text{bill}} = \max\left(P_{\text{meas}},\; r_{\text{ratchet}}\,P_{\text{peak, 11-mo}},\; P_{\text{contract, min}}\right)$$ in $\text{kW}$ (or $\text{kVA}$), where $r_{\text{ratchet}}$ is typically $0.70$ to $0.85$.

> [!question]- FUBF2. Monthly average power factor computed from cumulative utility meter registers
> $$\text{PF}_{\text{avg}} = \frac{\text{kWh}}{\sqrt{\text{kWh}^2 + \text{kVARh}^2}} = \cos\left[\arctan\left(\frac{\text{kVARh}}{\text{kWh}}\right)\right]$$ (dimensionless).

> [!question]- FUBF3. Load Factor (LF) and Demand Factor (DF) definitions
> $$\text{LF} = \frac{P_{\text{avg}}}{P_{\text{peak}}} = \frac{E_{\text{period}}}{P_{\text{peak}} \cdot t_{\text{period}}}, \qquad \text{DF} = \frac{P_{\text{peak}}}{P_{\text{connected}}}$$ (both dimensionless).

> [!question]- FUBF4. True (Total) Power Factor under harmonic current distortion and three-component apparent power
> $$\text{TPF} = \frac{P}{S_{\text{true}}} = \frac{\cos\phi}{\sqrt{1 + \text{THD}_I^2}}, \qquad S_{\text{true}} = \sqrt{P^2 + Q^2 + D^2}$$ where $\cos\phi$ is displacement PF and $D$ is distortion power.

> [!question]- FUBF5. Required reactive power $Q_c$ to raise a load $P$ from $\cos\phi_1$ to $\cos\phi_2$, plus voltage and frequency derating of a capacitor bank
> $$Q_c = P(\tan\phi_1 - \tan\phi_2), \qquad Q_{\text{actual}} = Q_{\text{rated}}\left(\frac{V_{\text{actual}}}{V_{\text{rated}}}\right)^2\left(\frac{f_{\text{actual}}}{f_{\text{rated}}}\right)$$ in $\text{kVAR}$.

> [!question]- FUBF6. Three-phase capacitance per phase in Delta ($C_\Delta$) versus Wye ($C_Y$) connections
> $$C_\Delta = \frac{Q_c}{3\omega V_L^2} = \frac{Q_c}{6\pi f V_L^2}, \qquad C_Y = \frac{Q_c}{\omega V_L^2} = 3\,C_\Delta$$ in farads ($\text{F}$), with $Q_c$ in $\text{VAR}$ and $V_L$ as line-to-line voltage in $\text{V}$.

> [!question]- FUBF7. Fractional reduction in feeder $I^2R$ losses when power factor improves from $\text{PF}_1$ to $\text{PF}_2$ at constant active power
> $$\frac{\Delta P_{\text{loss}}}{P_{\text{loss},1}} = 1 - \left(\frac{\text{PF}_1}{\text{PF}_2}\right)^2$$ (multiply by $100\%$ for percent loss reduction).

> [!question]- FUBF8. Most economical target power factor under an annual kVA demand tariff $A$ and annualized capacitor EUAC $C$
> $$\sin\phi_{2,\text{opt}} = \frac{C}{A}, \qquad \cos\phi_{2,\text{opt}} = \sqrt{1 - \left(\frac{C}{A}\right)^2}$$ valid when $\cos\phi_1 < \cos\phi_{2,\text{opt}}$ and $C < A$ (both $C$ and $A$ per year).

> [!question]- FUBF9. Parallel harmonic resonance order $h_r$ on a transformer bus and series detuning reactor tuning order $h_t$
> $$h_r = \sqrt{\frac{S_{\text{sc}}}{Q_c}} = \sqrt{\frac{S_{\text{tx}}}{Z_{\text{pu}}\,Q_c}}, \qquad h_t = \frac{1}{\sqrt{p}}$$ where $p = X_L/X_C$ is the detuning factor ($h_t = 3.78$ at $p = 7\%$).

> [!question]- FUBF10. Multi-fuel energy conversions ($\text{kWh}$, $\text{GJ}$, $\text{TOE}$), source energy, and delivered useful thermal cost
> $$1\text{ kWh} = 0.0036\text{ GJ}, \quad 1\text{ TOE} = 41.868\text{ GJ} = 11{,}630\text{ kWh}_{\text{eq}}$$ $$E_{\text{source}} = \frac{E_{\text{elec, site}}}{\eta_{\text{grid}}} + \sum E_{\text{fuel, site}}, \qquad c_{\text{useful}} = \frac{c_{\text{fuel, GJ}}}{\eta_{\text{conv}}}$$ (or $c_{\text{elec, GJ}}/\text{COP}$ for a heat pump).

> [!question]- FUBF11. Ordinary Least Squares (OLS) linear thermal baseline equation and the Specific Energy Consumption (SEC) hyperbola
> $$E_{\text{pred}} = E_0 + m\,P_{\text{prod}}, \quad m = \frac{S_{PE}}{S_{PP}}, \quad E_0 = \bar{E} - m\bar{P}$$ $$\text{SEC} = \frac{E}{P_{\text{prod}}} = \frac{E_0}{P_{\text{prod}}} + m$$ in $\text{GJ/tonne}$.

> [!question]- FUBF12. ASHRAE Guideline 14 monthly $\text{CV(RMSE)}$, $\text{NMBE}$, and post-retrofit CUSUM equations
> $$\text{CV(RMSE)} = \frac{1}{\bar{E}}\sqrt{\frac{\text{SSE}}{n - p}} \times 100\% \le 15\%, \qquad \text{NMBE} = \frac{\sum (E_k - \hat{E}_k)}{(n - p)\bar{E}} \times 100\% \in [\pm 5\%]$$ $$\text{CUSUM}_n = \sum_{k=1}^{n} (E_{\text{actual},k} - E_{\text{pred},k})$$.


## Problems with fresh numbers

### FUBP1

A manufacturing plant operates on a 30-day ($720\text{-hour}$) billing cycle under an industrial TOU tariff: peak energy PHP 8.60/kWh, off-peak energy PHP 4.80/kWh, demand charge PHP 620/(kW$\cdot$mo) with a 0.80 (fraction) 11-month demand ratchet, a PF penalty multiplying billing demand by $0.85/\text{PF}_{\text{avg}}$ whenever $\text{PF}_{\text{avg}} < 0.85$, and a fixed charge of PHP 4,500/mo. This month the meter logs 165000 kWh peak, 285000 kWh off-peak, 385000 kVARh reactive energy, and a 920 kW measured 15-min peak. The highest peak in the previous 11 months was 1450 kW. Management also evaluates shifting 60000 kWh/mo from peak to off-peak hours without changing the ratchet.

> [!question]- Part 1. Find the monthly average power factor $\text{PF}_{\text{avg}}$ and the PF-adjusted billing demand $P_{\text{bill, adj}}$ in kW.
> **Hint**
>
> $\text{PF}_{\text{avg}} = E_{\text{tot}}/\sqrt{E_{\text{tot}}^2 + Q^2}$; compare $P_{\text{meas}}$ against $r_{\text{ratchet}} P_{\text{11-mo}}$ first.
>
> **Work**
>
> $E_{\text{tot}} = 165000 + 285000 = 450000\text{ kWh}$; $\text{PF}_{\text{avg}} = 450000/\sqrt{450000^2 + 385000^2} = 0.7599$. Ratchet floor $= (0.80)(1450) = 1,160.00\text{ kW} > 920\text{ kW}$, so $P_{\text{bill, adj}} = 1,160.00(0.85/0.7599) = 1,297.62\text{ kW}$.
>
> **Answer:** $PF_avg = 0.7599$; $P_bill,adj = 1,297.62$ kW

> [!question]- Part 2. Find the total monthly electricity bill in PHP and the average unit cost in PHP/kWh.
> **Hint**
>
> Sum Demand Charge + Peak Energy Charge + Off-Peak Energy Charge + PHP 4,500 fixed charge.
>
> **Work**
>
> $\text{Demand} = (1,297.62)(620) = 804,524.83\text{ PHP}$; $\text{Energy} = 2,787,000.00\text{ PHP}$; $\text{Total} = 3,596,024.83\text{ PHP}$; $\text{Avg Cost} = 3,596,024.83/450000 = 7.99\text{ PHP/kWh}$.
>
> **Answer:** $Total Bill = 3,596,024.83$ PHP; $Avg Cost = 7.991$ PHP/kWh

> [!question]- Part 3. Find the annual TOU load-shifting savings $S_{\text{yr}}$ in PHP/yr.
> **Hint**
>
> Value shifted kWh at the marginal spread $(r_{\text{peak}} - r_{\text{off}})$ times 12 months.
>
> **Work**
>
> $S_{\text{yr}} = 12(60000)(8.60 - 4.80) = 2,736,000.00\text{ PHP/yr}$.
>
> **Answer:** $S_yr = 2,736,000.00$ PHP/yr

### FUBP2

A 440 V, 50 Hz three-phase industrial plant draws 775 kW at 0.78 lagging power factor. Management specifies 525 V, 50 Hz heavy-duty capacitor modules to raise the plant power factor to 0.95 lagging.

> [!question]- Part 1. Find the required reactive compensation $Q_{c,\text{req}}$ at 440 V and the required 525 V nameplate rating $Q_{\text{nameplate}}$ in kVAR.
> **Hint**
>
> $Q_{c,\text{req}} = P(\tan\phi_1 - \tan\phi_2)$; scale nameplate rating by $(V_{\text{rated}}/V_{\text{bus}})^2$.
>
> **Work**
>
> $Q_{c,\text{req}} = (775)(\tan(\arccos 0.78) - \tan(\arccos 0.95)) = 367.04\text{ kVAR}$; $Q_{\text{nameplate}} = (367.04)(525/440)^2 = 522.55\text{ kVAR}$.
>
> **Answer:** $Q_c,req = 367.04$ kVAR; $Q_nameplate = 522.55$ kVAR

> [!question]- Part 2. Find the required capacitance per phase $C_\Delta$ in $\mu\text{F}$ for a Delta-connected bank delivering $Q_{c,\text{req}}$ at 440 V.
> **Hint**
>
> $C_\Delta = Q_c / (3\omega V_L^2)$ with $Q_c$ in VAR and $\omega = 2\pi f$.
>
> **Work**
>
> $\omega = 2\pi(50) = 314.16\text{ rad/s}$; $C_\Delta = (367.04 \times 10^3)/[3(314.16)(440)^2] = 2,011.6\,\mu\text{F}$.
>
> **Answer:** $C_Delta = 2,011.6$ uF

> [!question]- Part 3. Find the percentage reduction in feeder $I^2R$ losses.
> **Hint**
>
> $\%\text{ Loss Reduction} = [1 - (\text{PF}_1/\text{PF}_2)^2] \times 100\%$.
>
> **Work**
>
> $\%\Delta P_{\text{loss}} = [1 - (0.78/0.95)^2] \times 100\% = 32.59\%$.
>
> **Answer:** $Loss Reduction = 32.59$ %

### FUBP3

An existing industrial facility carries 800 kW at 0.74 lagging power factor. Management adds a new reciprocating compressor requiring 200 kW of shaft power, driven by an overexcited synchronous motor with 0.93 efficiency (decimal). The combined plant power factor must reach 0.92 lagging. Take lagging reactive power as positive ($+Q$) and leading as negative ($-Q$).

> [!question]- Part 1. Find the synchronous motor electrical input power $P_{m,\text{in}}$ and total plant active power $P_{\text{tot}}$ in kW.
> **Hint**
>
> $P_{m,\text{in}} = P_{\text{shaft}}/\eta_m$, then add to existing $P_1$.
>
> **Work**
>
> $P_{m,\text{in}} = 200/0.93 = 215.05\text{ kW}$; $P_{\text{tot}} = 800 + 215.05 = 1,015.05\text{ kW}$.
>
> **Answer:** $P_m,in = 215.05$ kW; $P_tot = 1,015.05$ kW

> [!question]- Part 2. Find the signed reactive power $Q_m$ of the synchronous motor in kVAR (negative for leading).
> **Hint**
>
> $Q_m = Q_{\text{tot}} - Q_1 = P_{\text{tot}}\tan\phi_{\text{tot}} - P_1\tan\phi_1$.
>
> **Work**
>
> $Q_1 = 727.14\text{ kVAR}$; $Q_{\text{tot}} = 432.41\text{ kVAR}$; $Q_m = 432.41 - 727.14 = -294.73\text{ kVAR}$.
>
> **Answer:** $Q_m = -294.73$ kVAR

> [!question]- Part 3. Find the required synchronous motor rating $S_m$ in kVA and its leading operating power factor $\text{PF}_m$.
> **Hint**
>
> $S_m = \sqrt{P_{m,\text{in}}^2 + Q_m^2}$ and $\text{PF}_m = P_{m,\text{in}}/S_m$.
>
> **Work**
>
> $S_m = \sqrt{(215.05)^2 + (-294.73)^2} = 364.85\text{ kVA}$; $\text{PF}_m = 215.05/364.85 = 0.5894\text{ leading}$.
>
> **Answer:** $S_m = 364.85$ kVA; $PF_m = 0.5894$

### FUBP4

A factory has a peak active load of 1000 kW at 0.72 lagging power factor and pays a maximum apparent demand tariff of PHP 400/(kVA$\cdot$mo). A detuned APFC capacitor bank costs PHP 7000/kVAR installed, lasts 10 years with zero salvage value at a 12% MARR, and requires PHP 260/(kVAR$\cdot$yr) in annual O&M.

> [!question]- Part 1. Find the annual demand tariff $A$ in PHP/(kVA$\cdot$yr) and the annualized capacitor cost $C$ (EUAC) in PHP/(kVAR$\cdot$yr).
> **Hint**
>
> $A = 12 r_{\text{kVA, mo}}$ and $C = C_{\text{cap}}(A/P, i, n) + C_{\text{O\&M}}$.
>
> **Work**
>
> $A = 12(400) = 4,800.00\text{ PHP/(kVA}\cdot\text{yr)}$; $(A/P, 12\%, 10) = 0.17698$; $C = (7000)(0.17698) + 260 = 1,498.89\text{ PHP/(kVAR}\cdot\text{yr)}$.
>
> **Answer:** $A = 4,800.00$ PHP/(kVA-yr); $C = 1,498.89$ PHP/(kVAR-yr)

> [!question]- Part 2. Find the most economical target power factor $\cos\phi_{2,\text{opt}}$ and the optimal capacitor bank size $Q_{c,\text{opt}}$ in kVAR.
> **Hint**
>
> $\cos\phi_{2,\text{opt}} = \sqrt{1 - (C/A)^2}$ and $Q_{c,\text{opt}} = P(\tan\phi_1 - \tan\phi_{2,\text{opt}})$.
>
> **Work**
>
> $\sin\phi_{2,\text{opt}} = 1,498.89/4,800.00 = 0.31227 \implies \cos\phi_{2,\text{opt}} = 0.9500$; $Q_{c,\text{opt}} = 635.15\text{ kVAR}$.
>
> **Answer:** $PF_opt = 0.9500$; $Q_c,opt = 635.15$ kVAR

> [!question]- Part 3. Find the transformer apparent capacity released $\Delta S_{\text{opt}}$ in kVA and the net annual savings $S_{\text{net}}$ in PHP/yr.
> **Hint**
>
> $\Delta S = P(1/\text{PF}_1 - 1/\text{PF}_{\text{opt}})$ and $S_{\text{net}} = A\Delta S - C Q_{c,\text{opt}}$.
>
> **Work**
>
> $\Delta S_{\text{opt}} = 336.25\text{ kVA}$; $S_{\text{net}} = (4,800.00)(336.25) - (1,498.89)(635.15) = 661,987.53\text{ PHP/yr}$.
>
> **Answer:** $dS_opt = 336.25$ kVA; $S_net = 661,987.53$ PHP/yr

### FUBP5

A 60 Hz plant is fed by a 1500 kVA step-down transformer with impedance $Z = 6.25\%$ serving VFD loads alongside a 400 kVAR capacitor bank. On the main VFD bus, the displacement power factor is 0.96 lagging and current total harmonic distortion is $\text{THD}_I = 45\%$. To eliminate harmonic amplification, engineers evaluate series detuning reactors with detuning factor $p = 7.00\%$.

> [!question]- Part 1. Find the transformer short-circuit capacity $S_{\text{sc}}$ in kVA and the undetuned parallel harmonic resonance order $h_r$.
> **Hint**
>
> $S_{\text{sc}} = S_{\text{tx}}/Z_{\text{pu}}$ (use decimal $Z_{\text{pu}}$) and $h_r = \sqrt{S_{\text{sc}}/Q_c}$.
>
> **Work**
>
> $S_{\text{sc}} = 1500/0.0625 = 24,000.00\text{ kVA}$; $h_r = \sqrt{24,000.00/400} = 7.75$.
>
> **Answer:** $S_sc = 24,000.00$ kVA; $h_r = 7.746$

> [!question]- Part 2. Find the series detuning order $h_t$ for the 7.00% detuning reactor.
> **Hint**
>
> $h_t = 1/\sqrt{p}$ with $p$ in decimal.
>
> **Work**
>
> $h_t = 1/\sqrt{7.00/100} = 3.78$.
>
> **Answer:** $h_t = 3.780$

> [!question]- Part 3. Find the True Power Factor (TPF) on the VFD bus.
> **Hint**
>
> $\text{TPF} = \text{DPF}/\sqrt{1 + \text{THD}_I^2}$.
>
> **Work**
>
> $\text{TPF} = 0.96/\sqrt{1 + (0.45)^2} = 0.8754$.
>
> **Answer:** $TPF = 0.8754$

### FUBP6

A food-processing plant logs monthly consumption of 410000 kWh electricity at PHP 8.80/kWh, 40000 L of Bunker C HFO ($\rho = 0.96\text{ kg/L}$, $\text{HHV} = 42{,}800\text{ kJ/kg}$, $\text{LHV} = 40{,}200\text{ kJ/kg}$) at PHP 52.00/L, and 7000 L of diesel ($\rho = 0.85\text{ kg/L}$, $\text{HHV} = 45{,}500\text{ kJ/kg}$). The Bunker C boiler produces 580 tonnes/mo of saturated steam ($h_g = 2{,}769.1\text{ kJ/kg}$) from feedwater ($h_f = 334.97\text{ kJ/kg}$). Assume grid efficiency $\eta_{\text{grid}} = 0.40$ and compare delivered heat cost against an industrial heat pump with $\text{COP} = 3.8$.

> [!question]- Part 1. Find the total monthly site energy $E_{\text{site}}$ and monthly source energy $E_{\text{source}}$ in GJ/mo.
> **Hint**
>
> Convert kWh with $0.0036\text{ GJ/kWh}$ and liquid fuels with $V\rho\cdot\text{HHV}/10^6$; divide only site electricity by $\eta_{\text{grid}}$ for source energy.
>
> **Work**
>
> $E_{\text{elec}} = 1,476.00\text{ GJ}$, $E_{\text{HFO}} = 1,643.52\text{ GJ}$, $E_{\text{diesel}} = 270.73\text{ GJ}$; $E_{\text{site}} = 3,390.24\text{ GJ/mo}$; $E_{\text{source}} = 1,476.00/0.40 + 1,643.52 + 270.73 = 5,604.25\text{ GJ/mo}$.
>
> **Answer:** $E_site = 3,390.24$ GJ/mo; $E_source = 5,604.25$ GJ/mo

> [!question]- Part 2. Find the Bunker C boiler efficiency on an HHV basis ($\eta_{b,\text{HHV}}$) and on an LHV basis ($\eta_{b,\text{LHV}}$) in %.
> **Hint**
>
> $Q_{\text{steam}} = m_s(h_g - h_f)/10^6$; divide by $E_{\text{HFO, HHV}}$ and $E_{\text{HFO, LHV}}$ respectively.
>
> **Work**
>
> $Q_{\text{steam}} = 1,411.80\text{ GJ/mo}$; $\eta_{b,\text{HHV}} = (1,411.80/1,643.52)\times 100\% = 85.90\%$; $\eta_{b,\text{LHV}} = (1,411.80/1,543.68)\times 100\% = 91.46\%$.
>
> **Answer:** $eta_HHV = 85.90$ %; $eta_LHV = 91.46$ %

> [!question]- Part 3. Find the delivered useful thermal cost in PHP/GJ for the Bunker C boiler and for the industrial heat pump.
> **Hint**
>
> $c_{\text{HFO, useful}} = c_{\text{HFO, GJ}}/\eta_{b,\text{HHV}}$ and $c_{\text{HP, useful}} = (c_{\text{elec}}/0.0036)/\text{COP}$.
>
> **Work**
>
> $c_{\text{HFO, GJ}} = 1,265.58\text{ PHP/GJ} \implies c_{\text{HFO, useful}} = 1,473.30\text{ PHP/GJ}$; $c_{\text{HP, useful}} = (8.80/0.0036)/3.8 = 643.27\text{ PHP/GJ}$.
>
> **Answer:** $c_HFO,useful = 1,473.30$ PHP/GJ; $c_HP,useful = 643.27$ PHP/GJ

### FUBP7

A chemical plant analyzes $n = 12$ baseline months of production $P_{\text{prod}}$ (tonnes/mo) and boiler fuel $E$ (GJ/mo), obtaining $\bar{P} = 540\text{ t/mo}$, $\bar{E} = 1750\text{ GJ/mo}$, $S_{PP} = 200000\text{ t}^2$, $S_{PE} = 500,000\text{ t}\cdot\text{GJ}$, and $\text{SSE} = 12000\text{ GJ}^2$. In a post-retrofit month, the plant produces 530 tonnes and consumes 2000 GJ.

> [!question]- Part 1. Find the OLS marginal energy intensity $m$ in GJ/tonne and the fixed baseload intercept $E_0$ in GJ/mo.
> **Hint**
>
> $m = S_{PE}/S_{PP}$ and $E_0 = \bar{E} - m\bar{P}$.
>
> **Work**
>
> $m = 500,000/200000 = 2.5000\text{ GJ/t}$; $E_0 = 1750 - (2.5000)(540) = 400.00\text{ GJ/mo}$.
>
> **Answer:** $m = 2.5000$ GJ/tonne; $E_0 = 400.00$ GJ/mo

> [!question]- Part 2. Find the monthly $\text{CV(RMSE)}$ in % (with $p = 2$ parameters) and the baseline raw $\text{SEC}$ at a low output of 430 tonnes in GJ/tonne.
> **Hint**
>
> $\text{CV(RMSE)} = (1/\bar{E})\sqrt{\text{SSE}/(n-2)}\times 100\%$ and $\text{SEC} = E_0/P_{\text{low}} + m$.
>
> **Work**
>
> $\text{RMSE} = \sqrt{12000/10} = 34.64\text{ GJ/mo} \implies \text{CV(RMSE)} = 1.98\%$; $\text{SEC}(430\text{ t}) = 400.00/430 + 2.5000 = 3.430\text{ GJ/t}$.
>
> **Answer:** $CV(RMSE) = 1.979$ %; $SEC_low = 3.430$ GJ/tonne

> [!question]- Part 3. Find the post-retrofit monthly energy residual $r_k = E_{\text{actual}} - E_{\text{pred}}$ in GJ (negative indicates savings).
> **Hint**
>
> Evaluate $E_{\text{pred}} = E_0 + m P_{\text{post}}$, then subtract from $E_{\text{actual}}$.
>
> **Work**
>
> $E_{\text{pred}} = 400.00 + (2.5000)(530) = 1,725.0\text{ GJ}$; $r_k = 2000 - 1,725.0 = 275.0\text{ GJ}$.
>
> **Answer:** $r_k = 275.0$ GJ


## Terms

> [!question]- FUBT1. Sliding-window (rolling) demand interval
> A digital revenue-meter averaging method that updates peak demand every 1 or 5 minutes over the preceding 15-minute window, preventing a load surge from hiding across clock boundaries.

> [!question]- FUBT2. Demand ratchet clause
> A tariff provision setting a minimum monthly billing demand floor equal to a fixed percentage (typically $70\%$ to $85\%$) of the highest measured peak demand in the preceding 11 months.

> [!question]- FUBT3. Peak shaving vs. load shifting
> Peak shaving trims the facility's 15-minute maximum demand to cut monthly demand charges; load shifting moves deferrable kWh consumption from expensive TOU peak hours into cheaper off-peak hours.

> [!question]- FUBT4. Displacement Power Factor (DPF) vs. True Power Factor (TPF)
> DPF is $\cos\phi$ between fundamental 60 Hz voltage and current; TPF is $P/S_{\text{true}} = \text{DPF}/\sqrt{1 + \text{THD}_I^2}$, accounting for harmonic distortion power $D$.

> [!question]- FUBT5. Overexcited synchronous motor and synchronous condenser
> An overexcited synchronous motor runs above unity-PF field excitation to drive a mechanical shaft while supplying leading kVAR; a synchronous condenser runs unloaded solely to supply leading reactive power.

> [!question]- FUBT6. Detuning reactor (7% detuned APFC bank)
> An inductor wired in series with each capacitor step ($p = X_L/X_C = 0.07$) that tunes the branch to $h_t = 3.78$ ($226.8\text{ Hz}$ at $60\text{ Hz}$), keeping it inductive at the 5th and all higher harmonics to prevent parallel resonance.

> [!question]- FUBT7. Motor self-excitation
> A destructive overvoltage condition occurring when a fixed capacitor larger than $90\%$ of an induction motor's no-load magnetizing kVAR stays connected across the motor terminals after the breaker opens while the rotor coasts down.

> [!question]- FUBT8. Site energy vs. source (primary) energy
> Site energy is energy metered directly at the facility boundary ($1\text{ kWh} = 3.6\text{ MJ}$); source energy traces electricity back through grid losses and power-plant thermal efficiency ($E_{\text{elec, site}}/\eta_{\text{grid}}$).

> [!question]- FUBT9. Direct (input-output) vs. indirect (heat-loss) boiler efficiency
> The direct method computes $\eta_b = \dot{m}_s(h_s - h_{fw})/(\dot{m}_f \cdot \text{HHV})$ from flowmeters; the indirect method measures flue temperature, $\text{O}_2/\text{CO}_2$, and blowdown to compute $\eta_b = 100\% - \sum L_i$.

> [!question]- FUBT10. CUSUM (Cumulative Sum of Differences) chart
> A Monitoring and Targeting plot of the running sum $\sum(E_{\text{actual},k} - E_{\text{pred},k})$ whose slope equals the monthly rate of energy waste (upward) or savings (downward) and whose bends pinpoint faults or ECM start dates.


## Theory check

> [!question]- FUBC1. Why does multiplying saved kWh by the average electricity bill rate (Total Bill / kWh) overstate energy conservation savings?
> The average bill rate bundles fixed customer and demand charges into every kWh. Saving off-peak or tail-block kWh without lowering peak demand saves only the marginal energy rate, not the demand charge.

> [!question]- FUBC2. Why do low-voltage industrial capacitor banks use Delta wiring instead of Wye wiring?
> Each Delta leg sees full line-to-line voltage $V_L$ instead of $V_L/\sqrt{3}$. Because $Q \propto C V^2$, Delta delivers the same three-phase kVAR using one-third the capacitance per phase ($C_\Delta = C_Y / 3$), cutting dielectric area and cost.

> [!question]- FUBC3. Why can shunt capacitors not raise True Power Factor to unity on a bus with heavy VFD harmonic distortion?
> Shunt capacitors cancel only fundamental reactive power $Q$ (improving DPF toward $1.0$), but cannot remove harmonic distortion power $D$. True PF stays capped at $1/\sqrt{1 + \text{THD}_I^2}$ until harmonic filters or active front-end drives are added.

> [!question]- FUBC4. Why is the most economical target power factor $\cos\phi_{2,\text{opt}} = \sqrt{1 - (C/A)^2}$ independent of the starting power factor $\cos\phi_1$?
> Because $\cos\phi_1$ enters the net annual savings equation $S_{\text{net}}(\phi_2) = AP(\sec\phi_1 - \sec\phi_2) - CP(\tan\phi_1 - \tan\phi_2)$ only as an additive constant, so its derivative with respect to $\phi_2$ is zero.

> [!question]- FUBC5. Why do 7% detuned APFC banks on a 440 V or 460 V bus require 525 V-rated capacitor cans?
> The series detuning reactor boosts fundamental voltage across the capacitor terminals by $1/(1 - p) = 1/0.93 = 1.075$ ($+7.5\%$), so higher-voltage cans are required to withstand continuous overvoltage safely.

> [!question]- FUBC6. Why is a boiler's efficiency always higher on an LHV basis than on an HHV basis, and which basis governs Philippine DOE and ASME PTC 4 testing?
> Because $\text{LHV} < \text{HHV}$ (LHV excludes the latent heat of water vapor in flue gas), dividing the same steam heat output by a smaller denominator yields a $6\%$ to $11\%$ higher percentage. Philippine DOE audits and ASME PTC 4 standardize on HHV.

> [!question]- FUBC7. Why is judging plant energy performance by raw monthly Specific Energy Consumption (SEC = E / P_prod) a fallacy?
> Because $\text{SEC} = E_0/P_{\text{prod}} + m$, higher production dilutes the fixed baseload $E_0$ hyperbolically and lowers raw SEC even with zero efficiency gain. Performance must be judged against regression-predicted baseline energy at the same output.

> [!question]- FUBC8. Under ASHRAE Guideline 14 for monthly regression baselines, what are the CV(RMSE) and NMBE limits, and what does an upward bend on a post-retrofit CUSUM chart signal?
> ASHRAE Guideline 14 requires $\text{CV(RMSE)} \le 15\%$ and $\text{NMBE}$ within $\pm 5\%$ (with $R^2 \ge 0.75$ in practice). An upward bend on a CUSUM chart ($r_k > 0$) pinpoints the exact month actual energy rose above baseline due to a fault such as leaking steam traps or tube fouling.
