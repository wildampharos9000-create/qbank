---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Micro-hydro, geothermal, biomass & ocean energy"
drill: re-micro-hydro-geothermal-biomass-and
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - reviewer
---
# Micro-hydro, geothermal, biomass & ocean energy - Reviewer

> [!abstract] What this lesson asks for
> - Micro-hydro classes, weir flow, FDC sizing, penstock head loss, power chain, and water hammer
> - Micro-hydro turbine selection, part-load efficiency, and ELC ballast sizing
> - Binary geothermal ORC pinch-point balance, silica-scaling floor, and Second-Law exergy efficiency
> - Biomass moisture-basis conversions, as-received HHV/LHV, combustion air, and biogas digester sizing
> - Gasification equivalence ratio, syngas LHV, cold gas efficiency, pyrolysis regimes, and RA 9367 biofuels
> - Tidal barrage vs. tidal stream power, irregular wave power flux, and OTEC net output

Full treatment, derivations and every worked step: [[Micro-hydro, geothermal, biomass & ocean energy]].

## 1. Terms

- **Micro-hydro and small hydro:** Pico-hydro is $<5\ \text{kW}$; micro-hydro is $5\text{ to }100\ \text{kW}$; mini-hydro is $100\text{ kW}\text{ to }1\ \text{MW}$; RA 9513 small hydro runs up to $10\ \text{MW}$.
- **Run-of-river civil works:** Diversion weir, trash rack, desilting basin (settles abrasive grit), headrace canal, forebay tank, and pressurized penstock.
- **Flow Duration Curve (FDC):** Discharge versus percent time exceeded; usable flow is $Q=Q_{\text{river}}-Q_{\text{env}}$.
- **Water hammer:** Pressure wave at elastic celerity $a$ during valve closure; rapid when $t_c\le t_{\text{crit}}=2L/a$, slow when $t_c>t_{\text{crit}}$.
- **Banki-Michell cross-flow:** Double-pass impulse drum ($h=5\text{ to }100\ \text{m}$, $N_{s,\text{metric}}=20\text{ to }160$, $e_t=75\text{ to }80\%$) with a $1/3+2/3$ divided nozzle for dry-season part-load efficiency.
- **Pump-as-Turbine (PAT):** Reverse centrifugal pump ($e_t=65\text{ to }75\%$); fixed geometry loses efficiency sharply below $70\%$ rated flow.
- **Electronic Load Controller (ELC):** Regulates off-grid micro-hydro frequency by diverting unused generator power to a resistive ballast bank.
- **Binary ORC:** Closed geothermal cycle for liquid brine below $180^\circ\text{C}$, using low-boiling organic fluids (isopentane, n-pentane, R245fa).
- **Dry vs. wet fluids:** Dry fluids ($dT/ds>0$, isopentane, R245fa) exit turbines superheated; wet fluids ($dT/ds<0$, water) expand into the two-phase dome without superheat.
- **Pinch point and silica floor:** Minimum brine-to-working-fluid gap $\Delta T_{\text{pp}}$ sits at vaporizer liquid entry; reinjection stays above $70\text{ to }90^\circ\text{C}$ to prevent silica scaling.
- **EGS and GSHP:** Enhanced Geothermal Systems hydraulically stimulate hot dry rock; Ground-Source Heat Pumps exchange shallow ground heat for space conditioning.
- **Philippine biomass fuels:** Wet-basis moisture is $M_{\text{ar}}=m_w/(m_w+m_d)$. Bagasse ($M_{\text{ar}}=45\text{ to }52\%$) needs hot air; rice husk ($16\text{ to }22\%$ ash, $>90\%\ \text{SiO}_2$) clinkers above $900^\circ\text{C}$.
- **Anaerobic digestion:** Oxygen-free breakdown of volatile solids ($VS$), typically mesophilic ($35\text{ to }40^\circ\text{C}$, $\text{C/N}=20{:}1\text{ to }30{:}1$), yielding $55\text{ to }65\%\ \text{CH}_4$ biogas ($\text{LHV}\approx 20\text{ to }23\ \text{MJ/Nm}^3$).
- **Thermochemical regimes ($\text{ER}$):** Torrefaction ($200\text{ to }300^\circ\text{C}$), slow pyrolysis ($350\text{ to }500^\circ\text{C}$, biochar), and fast pyrolysis ($450\text{ to }550^\circ\text{C}$, bio-oil) run at $\text{ER}=0$; gasification at $\text{ER}=0.20\text{ to }0.40$ ($700\text{ to }1{,}100^\circ\text{C}$); combustion at $\text{ER}=1.15\text{ to }1.50$.
- **Downdraft gasifier:** Co-current bed (drying, pyrolysis, $1{,}000^\circ\text{C}$ oxidation throat, reduction) that cracks tars for IC engines.
- **RA 9367 (Biofuels Act):** Mandates E10 bioethanol in gasoline and CME biodiesel in diesel (baseline B2, phased to B3 to B5).
- **Tidal, wave, and OTEC:** Barrages impound estuaries ($T_{\text{tide}}=12.42\ \text{h}$); tidal streams extract kinetic energy ($\rho_{\text{sw}}=1{,}025\ \text{kg/m}^3$). Deep-water waves ($d>\lambda/2$) transmit energy at $c_g=c/2$. OTEC needs $\Delta T\ge 20^\circ\text{C}$, giving $\eta_C\approx 7\%$ and $\eta_{\text{net}}=2.0\text{ to }2.5\%$ after $20\text{ to }30\%$ pumping losses.

![[re-mgbo-02-microhydro-turbine-elc.webp|420]]
*Part-load efficiency curves for five micro-hydro turbines (left) and 24-hour ELC ballast power balance at 47.1 kW (right).*

## 2. Formulas

### Micro-hydro, penstock hydraulics, and ELC
- Weirs & channel ($\text{m}^3/\text{s}$): $90^\circ$ V-notch $Q=1.38H^{2.5}$; Francis rectangular $Q=1.84(b-0.2H)H^{1.5}$; Manning $Q=\frac{1}{n}AR_h^{2/3}S^{1/2}$.
- Head loss and electrical power ($h_g,h_f,h$ in $\text{m}$; $Q$ in $\text{m}^3/\text{s}$):

$$h_f=\left(f_D\frac{L}{D}+\sum K\right)\frac{v^2}{2g},\quad h=h_g-h_f,\quad EP=9.81Qhe_te_g\ (\text{kW})$$

- Water hammer ($K_w$ water bulk modulus, $E_p$ pipe modulus, $e_w$ wall thickness):

$$a=\sqrt{\frac{K_w/\rho}{1+K_wD/(E_pe_w)}},\quad t_{\text{crit}}=\frac{2L}{a}$$

- Rapid ($t_c\le t_{\text{crit}}$): $\Delta p_J=\rho a\Delta v$. Slow ($t_c>t_{\text{crit}}$): $\Delta h_{\text{slow}}\approx 2L\Delta v/(gt_c)$. Max pressure: $p_{\max}=\rho gh_g+\Delta p_{\text{surge}}$.
- Specific speed & ELC: $N_{s,\text{metric}}=N_t\sqrt{BP}/h^{5/4}$ ($\text{rpm, kW, m}$); $P_{\text{dump}}=P_{\text{gen}}-P_{\text{consumer}}$; 3-phase $I_{\text{dump}}=P_{\text{dump}}/(\sqrt{3}V_{LL})$.

![[re-mgbo-01-microhydro-fdc-penstock.webp|420]]
*Flow Duration Curve sizing (left) and penstock friction head loss versus rapid-closure Joukowsky surge pressure (right).*

### Binary geothermal ORC and exergy
- Pinch point and vaporizer ($\dot{Q}$ in $\text{kW}$, $\dot{m}$ in $\text{kg/s}$, $h$ in $\text{kJ/kg}$):

$$T_{\text{geo,pp}}=T_{\text{evap}}+\Delta T_{\text{pp}},\quad \dot{Q}_{\text{vap}}=\dot{m}_{\text{geo}}c_{p,\text{geo}}(T_{\text{geo,in}}-T_{\text{geo,pp}})=\dot{m}_{\text{wf}}(h_1-h_{4f})$$

- Reinjection: $T_{\text{geo,out}}=T_{\text{geo,pp}}-\dot{m}_{\text{wf}}(h_{4f}-h_4)/(\dot{m}_{\text{geo}}c_{p,\text{geo}})$.
- Brine exergy and Second-Law efficiency ($T_{\text{in}},T_0$ in $\text{K}$):

$$e_{\text{geo}}\approx c_{p,\text{geo}}\left[(T_{\text{in}}-T_0)-T_0\ln\left(\frac{T_{\text{in}}}{T_0}\right)\right],\quad \eta_{\text{II}}=\frac{\dot{W}_{\text{net}}}{\dot{m}_{\text{geo}}e_{\text{geo}}}$$

![[re-mgbo-03-geothermal-orc-pinch.webp|420]]
*Binary ORC brine-to-isopentane $T$-$\dot{Q}$ pinch diagram (left) and wet- vs. dry-fluid $T$-$s$ expansion (right).*

### Bioenergy (biomass, biogas, gasification)
- Moisture basis & LHV ($h_{fg}=2.442\ \text{MJ/kg}$ at $25^\circ\text{C}$):

$$X_{\text{ar}}=X_d(1-M_{\text{ar}}),\quad \text{HHV}_{\text{ar}}=\text{HHV}_d(1-M_{\text{ar}}),\quad \text{LHV}_{\text{ar}}=\text{HHV}_{\text{ar}}-2.442(9H_{\text{ar}}+M_{\text{ar}})$$

- Channiwala-Parikh: $\text{HHV}_d=34.91C+117.83H+10.05S-10.34O-1.51N-2.11A$ ($\text{MJ/kg}$).
- Biogas: $\text{LHV}_{\text{bg}}=35.8y_{\text{CH}_4}$ ($\text{MJ/Nm}^3$); $V_{\text{total}}=(Q_{\text{slurry}}\cdot\text{HRT})/f_{\text{fill}}$.
- Gasifier ($\text{MJ/Nm}^3$):

$$\text{ER}=\frac{(A/F)_{\text{act}}}{(A/F)_s}=\frac{1}{\phi},\quad \text{LHV}_{\text{gas}}=12.63y_{\text{CO}}+10.78y_{\text{H}_2}+35.80y_{\text{CH}_4},\quad \eta_{\text{cg}}=\frac{\dot{V}_{\text{gas}}\text{LHV}_{\text{gas}}}{\dot{m}_{\text{bio}}\text{LHV}_{\text{bio}}}$$

![[re-mgbo-04-biomass-moisture-biogas.webp|420]]
*As-received HHV and LHV moisture penalty for Philippine fuels (left) and anaerobic digestion temperature regimes (right).*

![[re-mgbo-05-gasification-er-zones.webp|420]]
*Cold gas efficiency and bed temperature versus Equivalence Ratio (left) and downdraft gasifier zones (right).*

### Ocean energy (tidal, wave, OTEC)
- Tidal barrage ($T_{\text{tide}}=44{,}712\ \text{s}$): $P_{\text{avg}}=\eta\rho_{\text{sw}}gAR^2/(2T_{\text{tide}})$. Tidal stream: $P_{\text{elec}}=\frac{1}{2}\rho_{\text{sw}}AV^3C_p\eta_{\text{dt}}$ ($\text{W}$).
- Deep-water wave ($\rho_{\text{sw}}=1{,}025\ \text{kg/m}^3$):

$$\lambda=\frac{gT^2}{2\pi},\quad c_g=\frac{c}{2}=\frac{gT}{4\pi},\quad J=\frac{\rho_{\text{sw}}g^2}{64\pi}H_s^2T_e\approx 0.491H_s^2T_e\ (\text{kW/m})$$

- OTEC ($T_C,T_H$ in $\text{K}$): $\eta_C=1-T_C/T_H$; $\eta_{\text{net}}=(P_{\text{gross}}-P_{\text{parasitic}})/\dot{Q}_{\text{evap}}$.

![[re-mgbo-06-ocean-wave-otec.webp|420]]
*Irregular wave power flux $J$ versus significant wave height $H_s$ (left) and Philippine Sea OTEC thermocline (right).*

## 3. Worked answers

### 1. Micro-hydro net head, power chain, and water hammer
Given: $h_g=48.0\ \text{m}$, $Q_{80}=0.185\ \text{m}^3/\text{s}$, $Q_{\text{env}}=0.025\ \text{m}^3/\text{s}$, $L=140\ \text{m}$, $D=0.280\ \text{m}$, $e_w=0.006\ \text{m}$, $f_D=0.020$, $\sum K=2.4$, $e_t=0.78$, $e_g=0.88$, $\text{CF}=0.75$, $K_w=2.15\ \text{GPa}$, $E_p=205\ \text{GPa}$.
- $Q=0.185-0.025=0.160\ \text{m}^3/\text{s}$; $v=4(0.160)/[\pi(0.280)^2]=2.598\ \text{m/s}$
- $h_f=[0.020(140/0.280)+2.4](2.598^2)/(2\times 9.81)=4.267\ \text{m}$
- $h=48.0-4.267=\boxed{43.73\ \text{m}}$ ($e_p=91.11\%$)
- $EP=9.81(0.160)(43.733)(0.78)(0.88)=\boxed{47.12\ \text{kW}}$
- $E_{\text{annual}}=47.12(8{,}760)(0.75)/1{,}000=\boxed{309.56\ \text{MWh/yr}}$
- $a=\sqrt{(2.15\times 10^9/1{,}000)/[1+(2.15\times 10^9)(0.280)/(205\times 10^9\times 0.006)]}=1{,}201.5\ \text{m/s}$
- $t_{\text{crit}}=2(140)/1{,}201.5=0.233\ \text{s}$; $p_{\text{static}}=9.81(48.0)=470.9\ \text{kPa}$
- Rapid ($0.20\ \text{s}\le 0.233\ \text{s}$): $p_{\max}=470.9+1{,}000(1{,}201.5)(2.598)/1{,}000=\boxed{3.593\ \text{MPa}}$
- Slow ($4.0\ \text{s}>0.233\ \text{s}$): $\Delta h_{\text{slow}}=2(140)(2.598)/(9.81\times 4.0)=18.54\ \text{m}\implies p_{\max}=470.9+9.81(18.54)=\boxed{652.8\ \text{kPa}}$

### 2. Turbine specific speed, dry-season output, and ELC ballast
Given: $BP=53.54\ \text{kW}$, $EP=47.12\ \text{kW}$, $N_t=600\ \text{rpm}$, 6-pole 60 Hz 400 V 3-ph generator, $40\%$ dry flow ($e_t=0.75$, $e_g=0.85$), ballast $115\%\ EP$, night load $12.5\ \text{kW}$.
- $N_{\text{gen}}=120(60)/6=\boxed{1{,}200\ \text{rpm}}$
- $N_{s,\text{metric}}=600\sqrt{53.54}/43.733^{1.25}=\boxed{39.0\ \text{(m-kW)}}$ (cross-flow or Turgo)
- $h_{\text{dry}}=48.0-4.267(0.40)^2=47.32\ \text{m}$
- $EP_{\text{dry}}=9.81(0.064)(47.32)(0.75)(0.85)=\boxed{18.94\ \text{kW}}$
- $P_{\text{ballast}}=1.15(47.12)=\boxed{54.18\ \text{kW}}$; $P_{\text{dump}}=47.12-12.50=34.62\ \text{kW}$
- $I_{\text{dump}}=34{,}620/(\sqrt{3}\times 400)=\boxed{49.96\ \text{A}}$
- $R_{\text{ph,wye}}=400^2/54{,}180=\boxed{2.95\ \Omega/\text{phase}}$

### 3. Binary geothermal ORC pinch-point and exergy efficiency
Given: $\dot{m}_{\text{geo}}=85.0\ \text{kg/s}$, $T_{\text{geo,in}}=160.0^\circ\text{C}$, $c_{p,\text{geo}}=4.25\ \text{kJ/kg}\cdot\text{K}$, silica floor $80^\circ\text{C}$, $T_{\text{evap}}=110.0^\circ\text{C}$, $\Delta T_{\text{pp}}=8.0^\circ\text{C}$, isopentane $h_{4f}=195.0$, $h_1=472.0$, $h_{2s}=408.5$, $h_3=20.5$, $w_p=1.6\ \text{kJ/kg}$, $\eta_t=0.84$, $\eta_g=0.95$, $\dot{W}_{\text{aux}}=350\ \text{kW}$, $T_0=298.15\ \text{K}$.
- $T_{\text{geo,pp}}=110.0+8.0=118.0^\circ\text{C}$
- $\dot{Q}_{\text{vap}}=85.0(4.25)(160.0-118.0)=15{,}172.5\ \text{kW}$
- $\dot{m}_{\text{wf}}=15{,}172.5/(472.0-195.0)=\boxed{54.77\ \text{kg/s}}$
- $\dot{Q}_{\text{pre}}=54.77(195.0-22.1)=9{,}470.5\ \text{kW}$ ($h_4=22.1\ \text{kJ/kg}$)
- $T_{\text{geo,out}}=118.0-9{,}470.5/[85.0(4.25)]=\boxed{91.78^\circ\text{C}}$ ($>80^\circ\text{C}$, safe)
- $\dot{Q}_{\text{in}}=15{,}172.5+9{,}470.5=24{,}643.0\ \text{kW}$
- $\dot{W}_{\text{net}}=54.77(0.84)(472.0-408.5)(0.95)-54.77(1.6)-350.0=\boxed{2{,}337.9\ \text{kW}}$ ($\eta_{\text{net}}=\boxed{9.49\%}$)
- $e_{\text{geo}}=4.25[(433.15-298.15)-298.15\ln(433.15/298.15)]=100.49\ \text{kJ/kg}$
- $\eta_{\text{II}}=2{,}337.9/[85.0(100.49)]=\boxed{27.37\%}$

### 4. Bagasse moisture/air balance and swine-farm biogas sizing
Given (A): Dry bagasse $C=47.0\%$, $H=6.0\%$, $O=44.0\%$, $S=0.1\%$, $\text{HHV}_d=18.80\ \text{MJ/kg}$, $M_{\text{ar}}=48.0\%$, $35\%$ excess air. (B): $2{,}500$ hogs $\times 4.5\ \text{kg/day}$ ($TS=18\%$, $VS=80\%\ TS$), $1{:}1$ dilution ($\rho_s=1{,}020\ \text{kg/m}^3$), $\text{HRT}=25\ \text{d}$, $f_{\text{fill}}=0.80$, $Y_{\text{bg}}=0.42\ \text{Nm}^3/\text{kg }VS$ ($62\%\ \text{CH}_4$), $\eta_{eg}=34\%$.
- $\text{HHV}_{\text{ar}}=18.80(0.520)=\boxed{9.776\ \text{MJ/kg}}$
- $\text{LHV}_{\text{ar}}=9.776-2.442[9(0.0312)+0.480]=\boxed{7.918\ \text{MJ/kg}}$
- $W_{ta,\text{ar}}=11.5(0.2444)+34.5(0.0312-0.2288/8)+4.3(0.00052)=2.903\ \text{kg/kg}$
- $W_{aa,\text{ar}}=2.903(1.35)=\boxed{3.918\ \text{kg air/kg fuel}}$
- $VS=2{,}500(4.5)(0.18)(0.80)=1{,}620.0\ \text{kg/day}\implies\dot{V}_{\text{bg}}=1{,}620.0(0.42)=\boxed{680.4\ \text{Nm}^3/\text{day}}$
- $P_{\text{elec}}=[680.4(0.62\times 35{,}800)/86{,}400](0.34)=\boxed{59.43\ \text{kW}_e}$
- $V_{\text{total}}=[(22{,}500/1{,}020)(25)]/0.80=\boxed{689.3\ \text{m}^3}$

### 5. Downdraft gasifier efficiency and bioethanol yield
Given (A): $\dot{m}_{\text{bio}}=180\ \text{kg/h}$ ($\text{LHV}_{\text{bio}}=15.8\ \text{MJ/kg}$, $(A/F)_s=5.40$), $\dot{m}_{\text{air}}=272\ \text{kg/h}$, $\dot{V}_{\text{gas}}=415\ \text{Nm}^3/\text{h}$ ($20.0\%\ \text{CO}$, $16.0\%\ \text{H}_2$, $2.5\%\ \text{CH}_4$), $\eta_{eg}=28\%$. (B): $1{,}000\ \text{kg}$ glucose ($180.16\ \text{g/mol}$) at $90\%$ efficiency (ethanol $46.07\ \text{g/mol}$, $\rho=0.789\ \text{kg/L}$).
- $\text{ER}=(272/180)/5.40=\boxed{0.280}$
- $\text{LHV}_{\text{gas}}=0.200(12.63)+0.160(10.78)+0.025(35.80)=\boxed{5.146\ \text{MJ/Nm}^3}$
- $\eta_{\text{cg}}=[(415/3{,}600)(5{,}146)]/[(180/3{,}600)(15{,}800)]=593.2/790.0=\boxed{75.09\%}$
- $P_{\text{elec}}=593.2(0.28)=\boxed{166.1\ \text{kW}_e}$; $\text{SFC}=180/166.1=\boxed{1.08\ \text{kg/kWh}}$
- $m_{\text{EtOH}}=1{,}000[2(46.07)/180.16](0.90)=\boxed{460.3\ \text{kg}}$
- $V_{\text{EtOH}}=460.3/0.789=\boxed{583.4\ \text{L}}$

### 6. Tidal stream, irregular wave, and closed-cycle OTEC
Given (A): $D=16.0\ \text{m}$, $V=2.60\ \text{m/s}$, $C_p=0.42$, $\eta_{\text{dt}}=0.88$. (B): $H_s=2.50\ \text{m}$, $T_e=9.0\ \text{s}$, $B_{\text{cap}}=18.0\ \text{m}$, $\eta_{\text{wec}}=0.45$. (C): $P_{\text{gross}}=5.0\ \text{MW}_e$, $T_H=27.0^\circ\text{C}$, $T_C=5.0^\circ\text{C}$, $\Delta T_w=\Delta T_c=3.0\ \text{K}$, $c_{p,\text{sw}}=4.00\ \text{kJ/kg}\cdot\text{K}$, $\eta_{\text{gross}}=3.2\%$, parasitic $28\%$.
- $P_{\text{elec,tidal}}=\frac{1}{2}(1{,}025)(\pi\cdot 16.0^2/4)(2.60)^3(0.42)(0.88)/1{,}000=\boxed{669.4\ \text{kW}}$
- $V_{\text{wind,eq}}=2.60(1{,}025/1.225)^{1/3}=\boxed{24.50\ \text{m/s}}$
- $J=[1{,}025(9.81)^2/(64\pi)](2.50)^2(9.0)/1{,}000=\boxed{27.60\ \text{kW/m}}$
- $P_{\text{wec}}=27.60(18.0)(0.45)=\boxed{223.5\ \text{kW}}$
- $\eta_C=1-278.15/300.15=\boxed{7.33\%}$; $\dot{Q}_{\text{evap}}=5{,}000/0.032=156.25\ \text{MW}_{\text{th}}$
- $\dot{m}_{\text{cold}}=151{,}250/[4.00(3.0)]=\boxed{12{,}604\ \text{kg/s}}$ ($12.30\ \text{m}^3/\text{s}$)
- $P_{\text{net}}=5.0(1-0.28)=\boxed{3.60\ \text{MW}_e}$; $\eta_{\text{net}}=3.60/156.25=\boxed{2.30\%}$

## 4. Traps

1. **Forgetting $Q_{\text{env}}$ on an FDC:** Subtract $Q_{\text{env}}$ from $Q_{\text{river}}$ before sizing the penstock and water power.
2. **Omitting static pressure in water hammer:** Design max pressure is $p_{\text{static}}+\Delta p_{\text{surge}}$, not $\Delta p_{\text{surge}}$ alone.
3. **Confusing Darcy $f_D$ with Fanning/Morse $f_F$:** Darcy-Weisbach uses $f_D Lv^2/(2gD)$; Morse uses $2f_F Lv^2/(gD)$ with $f_F=f_D/4$.
4. **Picking a PAT for seasonal flow:** Fixed-geometry PATs drop sharply below $70\%$ rated flow; use Pelton or 2-cell cross-flow.
5. **Skipping the ORC pinch-point check:** Arbitrary $T_{\text{geo,out}}$ can push $T_{\text{geo,pp}}<T_{\text{evap}}$; solve the vaporizer pinch balance first.
6. **Using Celsius in exergy or Carnot:** Both $e_{\text{geo}}$ and $\eta_C=1-T_C/T_H$ require Kelvin.
7. **Ignoring the silica-scaling floor:** Cooling moderate-enthalpy brine below $70\text{ to }90^\circ\text{C}$ precipitates amorphous silica.
8. **Mixing wet-basis and dry-basis moisture:** Wet-basis $M_{\text{ar}}=m_w/(m_w+m_d)$ stays below $100\%$; dry-basis $m_w/m_d$ can exceed $100\%$.
9. **Dropping $9H_{\text{ar}}$ in biomass $\text{LHV}_{\text{ar}}$:** Always subtract $2.442(9H_{\text{ar}}+M_{\text{ar}})$, not $2.442M_{\text{ar}}$ alone.
10. **Inverting gasifier $\text{ER}$ and combustion $\phi$:** Gasification uses $\text{ER}=(A/F)_{\text{act}}/(A/F)_s\approx 0.25\text{ to }0.35$; combustion uses $\phi=1/\text{ER}$.
11. **Using phase speed $c$ in wave power:** Deep-water energy travels at $c_g=c/2$; using $c$ doubles wave power flux.
12. **Using $1/(32\pi)$ with irregular $H_s$:** Irregular seas ($H_s,T_e$) take $1/(64\pi)\approx 0.491\ \text{kW/(m}^3\cdot\text{s)}$, not $0.982$, with $\rho_{\text{sw}}=1{,}025\ \text{kg/m}^3$.
