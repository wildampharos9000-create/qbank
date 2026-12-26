---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Renewable Energy and Energy Management"
topic: "Energy storage & grid integration"
drill: re-energy-storage-and-grid-integration
board-subject: PIPE
tags:
  - renewable-energy-and-energy-management
  - energy-storage
  - grid-integration
  - reviewer
---
# Energy storage & grid integration - Reviewer

> [!abstract] What this lesson asks for
> - Classify storage by domain, discharge duration, and power-to-energy decoupling.
> - Compute usable capacity, round-trip efficiency, and Levelized Cost of Storage (LCOS).
> - Size a battery bank ($N_s \times N_p$) and apply Peukert's law to lead-acid discharge.
> - Compute Pumped Hydro Storage (PHS) net heads, energy, power, and round-trip efficiency.
> - Compute flywheel usable kinetic energy and chilled-water Thermal Energy Storage (TES) tank volume.
> - Compute green hydrogen electrolyzer SEC, mass, and Power-to-Power efficiency on a consistent heating-value basis.
> - Compute grid inertia ($H$), initial $\text{RoCoF}$, governor droop shift, radial feeder voltage rise, and Volt-VAR reactive absorption under IEEE 1547 and Philippine codes.

Full treatment, derivations, and every worked step: [[Energy storage & grid integration]].

## 1. Terms

- **Rated power ($P_{\text{rated}}$) and discharge duration ($h$):** Rated power (kW or MW) sets charge/discharge speed; duration ($h = E_{\text{nom}}/P_{\text{rated}}$) sets how long rated power lasts.
- **Power-to-energy decoupling:** Sealed batteries (Li-ion, lead-acid) scale power and energy together. Pumped Hydro (PHS), Vanadium Redox Flow Batteries (VRFB), Thermal Energy Storage (TES), and green hydrogen scale energy (reservoir or tank) independently of power (turbine, stack, or electrolyzer).
- **Round-trip efficiency ($\eta_{\text{RTE}}$):** Net AC energy returned divided by total AC energy drawn over one cycle, including conversion and auxiliary losses.
- **Self-discharge:** Idle energy loss: Li-ion 1 to 3%/month, lead-acid 3 to 10%/month, PHS evaporation under 1%/month, flywheels 3 to 20%/hour.
- **BESS, BMS, and PCS:** Containerized cell modules wired in series and parallel into racks, supervised by a Battery Management System (cell balancing, temperature, thermal-runaway protection) and tied to AC through a bidirectional Power Conversion System inverter.
- **SoC, DoD, and C-rate:** State of Charge is remaining charge fraction; $\text{DoD}=1-\text{SoC}$. C-rate ($I/C_{\text{nom}}$) normalizes current to nominal Ah ($1\text{C}$ discharges in 1 h; $0.25\text{C}$ in 4 h).
- **Battery chemistries:** **LFP** (3.2 V, 80 to 90% DoD, 4,000 to 8,000 cycles, 85 to 90% RTE) dominates stationary storage for high thermal stability ($\sim270\ ^\circ\text{C}$ onset). **NMC** (3.6 to 3.7 V) suits vehicles. **Lead-acid** (2.0 V, 50% DoD) has heavy Peukert loss. **VRFB** (1.25 to 1.4 V, 100% DoD, 15,000 to 20,000 cycles, 65 to 75% RTE) uses external liquid electrolyte tanks.
- **Pumped Hydro Storage (PHS):** Two reservoirs separated by gross head $H_{\text{gross}}$ linked to a reversible Francis pump-turbine. Kalayaan PHS in Laguna ($4\times184=736\text{ MW}$, $\sim286\text{ m}$ head) is Luzon's primary bulk peaking and black-start unit.
- **Flywheel (FES) and CAES:** Flywheels store kinetic energy in vacuum-housed carbon-fiber rotors on magnetic bearings (15 s to 15 min). Diabatic CAES (42 to 54% RTE) burns fuel to reheat air; Adiabatic CAES (60 to 70% RTE) stores compression heat.
- **Thermal Energy Storage (TES):** Sensible heat (stratified chilled-water tanks at $\Delta T=6\text{ to }9\ ^\circ\text{C}$; molten salt for CSP) or latent heat (ice-on-coil, cutting tank volume 75 to 85% at lower chiller COP), at 70 to 95% thermal efficiency.
- **Electrolyzers:** Alkaline (KOH, 60 to 80 $^\circ\text{C}$, steady load), PEM (polymer membrane, 50 to 80 $^\circ\text{C}$, fast seconds-scale ramp for solar/wind), and Solid Oxide (YSZ, 700 to 850 $^\circ\text{C}$, lowest electrical SEC with waste steam).
- **Net load and duck curve:** Total demand minus solar and wind ($P_{\text{net}}=P_{\text{gross}}-P_{\text{PV}}-P_{\text{wind}}$). High midday PV causes midday curtailment risk and a steep 16:00 to 19:00 evening ramp.
- **Inertia ($H$), RoCoF, and nadir:** $H$ is stored synchronous kinetic energy per MVA base (s). Inverter-Based Resources (IBRs) have $H=0$, steepening initial RoCoF and pulling the frequency nadir toward Philippine UFLS (starting near 59.2 Hz).
- **Frequency control and NGCP reserves:** Inertial/BESS FFR (0 to 2 s, $<200\text{ ms}$), primary governor droop (2 to 30 s, 4 to 5%), secondary AGC (30 s to 15 min, restores 60.00 Hz), tertiary dispatch (15 min+). PGC normal band is **59.7 to 60.3 Hz**. NGCP procures Regulating, Contingency (covers largest single unit, e.g., 600 MW in Luzon), Dispatchable, Reactive Power, and Black Start reserves.
- **GFL vs. GFM inverters:** Grid-Following inverters lock onto grid voltage via a PLL and trip if the grid fails. Grid-Forming inverters establish their own voltage and frequency reference (virtual synchronous machine) for synthetic inertia and microgrid black-start.
- **Interconnection and microgrids:** **PDC 2017** requires $\pm5\%$ steady-state voltage (0.95 to 1.05 pu). **IEEE 1547-2018** mandates LVRT/HVRT ride-through and anti-islanding within 2.0 s. **IEEE 519-2014** limits current TDD to $<5\%$ at the PCC. **RA 9513** covers Net Metering up to 100 kW. A microgrid isolates at its PCC switch during utility faults and runs islanded on a GFM BESS or genset.

![[re-es-01-storage-power-duration-map.webp|420]]
*Grid storage technologies by rated power and discharge duration with iso-energy lines. Reading pack Section 1.*

## 2. Formulas

### Storage metrics and LCOS
$$E_{\text{usable}}=E_{\text{nom}}\cdot\text{DoD},\qquad h=\frac{E_{\text{nom}}}{P_{\text{rated}}},\qquad \eta_{\text{RTE}}=\frac{E_{\text{out}}}{E_{\text{in}}}$$
$$\text{CRF}=\frac{r(1+r)^n}{(1+r)^n-1},\qquad \text{LCOS}=\frac{C_{\text{capex}}\cdot\text{CRF}+C_{\text{O\&M}}+c_{\text{charge}}(E_{\text{out,yr}}/\eta_{\text{RTE}})}{E_{\text{out,yr}}}$$
Symbols: $E$ (kWh or MWh), $P_{\text{rated}}$ (kW or MW), $r$ (discount rate), $n$ (yr), $c_{\text{charge}}$ (currency/kWh).

### Battery Energy Storage Systems (BESS)
$$\text{C-rate}=\frac{I}{C_{\text{nom}}},\qquad \eta_E=\eta_C\eta_V=\left(\frac{Q_{\text{dis}}}{Q_{\text{ch}}}\right)\left(\frac{\bar{V}_{\text{dis}}}{\bar{V}_{\text{ch}}}\right)$$
$$t_{\text{actual}}=t_{\text{ref}}\left(\frac{I_{\text{ref}}}{I}\right)^k,\qquad C_{\text{eff}}=I\cdot t_{\text{actual}}=C_{\text{ref}}\left(\frac{I_{\text{ref}}}{I}\right)^{k-1}$$
$$E_{\text{req}}=\frac{E_{\text{load,day}}\,N_{\text{aut}}}{\text{DoD}_{\max}\,\eta_{\text{inv}}\,\eta_{\text{derate}}},\qquad C_{\text{Ah,req}}=\frac{1{,}000\,E_{\text{req}}}{V_{\text{bus}}},\qquad N_s=\frac{V_{\text{bus}}}{V_{\text{cell}}},\qquad N_p=\left\lceil\frac{C_{\text{Ah,req}}}{C_{\text{cell}}}\right\rceil$$
Constants: $t_{\text{ref}}=20\text{ h}$ ($I_{\text{ref}}=C_{20}/20$); Peukert $k=1.15\text{ to }1.30$ (lead-acid), $1.02\text{ to }1.05$ (Li-ion).

![[re-es-02-bess-architecture-and-discharge.webp|420]]
*Containerized BESS architecture and Peukert derating curves for LFP versus lead-acid. Reading pack Section 2.*

### Mechanical, thermal, and hydrogen storage
$$H_{\text{net},g}=H_{\text{gross}}-h_{f,g},\qquad H_{\text{net},p}=H_{\text{gross}}+h_{f,p},\qquad \eta_{\text{PHS}}=\eta_t\eta_p\left(\frac{H_{\text{net},g}}{H_{\text{net},p}}\right)$$
$$E_{\text{gen}}=\rho g V H_{\text{net},g}\,\eta_t,\qquad E_{\text{pump}}=\frac{\rho g V H_{\text{net},p}}{\eta_p}$$
$$E_{\text{usable}}=\frac{1}{2}I(\omega_{\max}^2-\omega_{\min}^2)=E_{\max}\left[1-\left(\frac{\omega_{\min}}{\omega_{\max}}\right)^2\right],\qquad \frac{E_{\max}}{m}=K\left(\frac{\sigma_{\max}}{\rho}\right)$$
$$Q_{\text{sens}}=m c_p \Delta T\,\eta_{\text{FOM}},\qquad Q_{\text{lat}}=m h_{sf}$$
$$\text{SEC}=\frac{\text{LHV}_{\text{H}_2}}{\eta_{\text{elec,LHV}}},\qquad m_{\text{H}_2}=\frac{E_{\text{in}}}{\text{SEC}},\qquad \eta_{\text{P2P}}=\eta_{\text{elec,LHV}}\,\eta_{\text{comp}}\,\eta_{\text{FC,LHV}}$$
Constants: $\rho_w=1{,}000\text{ kg/m}^3$, $g=9.81\text{ m/s}^2$, $1\text{ MWh}=3.6\times10^9\text{ J}$, $1\text{ TR}=3.517\text{ kW}$, $c_{p,w}=4.186\text{ kJ/kg}\cdot\text{K}$, $h_{sf,\text{ice}}=333.5\text{ kJ/kg}$, hollow cylinder $I=\frac{1}{2}m(r_o^2+r_i^2)$, thin rim $K=0.5$, $\text{LHV}_{\text{H}_2}=33.33\text{ kWh/kg}$ (120.0 MJ/kg), $\text{HHV}_{\text{H}_2}=39.39\text{ kWh/kg}$ (141.8 MJ/kg), $E^\circ_{\text{rev}}=1.229\text{ V}$, $E^\circ_{\text{tn}}=1.481\text{ V}$.

![[re-es-03-phs-and-mechanical-storage.webp|420]]
*Pumped Hydro head balance during generating and pumping modes and flywheel usable energy fraction. Reading pack Section 3.*

![[re-es-04-hydrogen-energy-chain.webp|420]]
*Green hydrogen Power-to-Power cascade compared with AC-to-AC round-trip efficiencies across storage classes. Reading pack Section 4.*

### Grid stability and distribution integration
$$H=\frac{E_{\text{kin}}}{S_{\text{base}}},\qquad H_{\text{eff}}=H_{\text{sync}}\left(\frac{S_{\text{sync}}}{S_{\text{base}}}\right),\qquad \text{RoCoF}=\frac{df}{dt}=\frac{f_0\,\Delta P}{2 H_{\text{sys}} S_{\text{base}}}$$
$$\Delta f=-R\cdot f_0\cdot\frac{\Delta P}{P_{\text{rated}}},\qquad \frac{\Delta V}{V_{\text{nom}}}\approx\frac{P_{\text{net}}R+Q_{\text{net}}X}{V_{\text{nom}}^2}$$
Units: $H$ (s), $f_0=60\text{ Hz}$ (PH), $R_{\text{droop}}=0.04\text{ to }0.05$, $P_{\text{net}}$ (MW), $Q_{\text{net}}$ (MVAR, negative when absorbing), $R,X$ ($\Omega/\text{phase}$), $V_{\text{nom}}$ (kV line-to-line).

![[re-es-05-duck-curve-and-frequency-response.webp|420]]
*Solar duck curve with BESS shifting and 60 Hz post-contingency frequency response with and without BESS FFR. Reading pack Section 5.*

![[re-es-06-feeder-voltage-rise-and-microgrid.webp|420]]
*Radial 13.8 kV feeder voltage profile with Volt-VAR mitigation and microgrid PCC architecture. Reading pack Section 6.*

## 3. Worked answers

### 3.1 Utility BESS throughput and LCOS
**Given:** 20 MW/80 MWh BESS, Capex USD 280/kWh, O&M USD 10/kW$\cdot$yr, $\text{DoD}=85\%$, $\eta_{\text{RTE}}=86\%$, 300 cycles/yr, $n=15\text{ yr}$, $r=8\%$, $c_{\text{charge}}=\text{USD }0.05/\text{kWh}$.
$$E_{\text{usable}}=(80\text{ MWh})(0.85)=68.00\text{ MWh/cycle}$$
$$E_{\text{out,yr}}=(68.00\text{ MWh/cycle})(1{,}000\text{ kWh/MWh})(300\text{ cycles/yr})=\boxed{20.40\text{ GWh/yr}}$$
$$E_{\text{in,yr}}=\frac{20{,}400{,}000\text{ kWh/yr}}{0.86}=\boxed{23.72\text{ GWh/yr}}$$
$$\text{CRF}=\frac{0.08(1.08)^{15}}{(1.08)^{15}-1}=0.116830\text{ yr}^{-1}$$
$$C_{\text{capex,yr}}=(80{,}000\text{ kWh})(\text{USD }280/\text{kWh})(0.116830\text{ yr}^{-1})=\text{USD }2{,}616{,}982/\text{yr}$$
$$C_{\text{O\&M}}=(20{,}000\text{ kW})(\text{USD }10/\text{kW}\cdot\text{yr})=\text{USD }200{,}000/\text{yr}$$
$$C_{\text{charge,yr}}=(23{,}720{,}930\text{ kWh/yr})(\text{USD }0.05/\text{kWh})=\text{USD }1{,}186{,}047/\text{yr}$$
$$\text{LCOS}=\frac{\text{USD }(2{,}616{,}982+200{,}000+1{,}186{,}047)/\text{yr}}{20{,}400{,}000\text{ kWh/yr}}=\boxed{\text{USD }0.1962/\text{kWh}\;(\text{USD }196.23/\text{MWh})}$$

### 3.2 LFP bank sizing and lead-acid Peukert check
**Given:** (a) 18.0 kWh/day, $N_{\text{aut}}=2.0\text{ days}$, $V_{\text{bus}}=51.2\text{ V}$, 3.2 V/200 Ah LFP, $\text{DoD}=80\%$, $\eta_{\text{inv}}=94\%$, $\eta_{\text{derate}}=95\%$. (b) 200 Ah ($C_{20}$) lead-acid, $k=1.20$, $I=50.0\text{ A}$.
$$E_{\text{req}}=\frac{(18.0\text{ kWh/day})(2.0\text{ days})}{(0.80)(0.94)(0.95)}=50.392\text{ kWh}$$
$$C_{\text{Ah,req}}=\frac{(50.392\text{ kWh})(1{,}000\text{ Wh/kWh})}{51.2\text{ V}}=984.22\text{ Ah}$$
$$N_s=\frac{51.2\text{ V}}{3.2\text{ V/cell}}=16,\qquad N_p=\left\lceil\frac{984.22\text{ Ah}}{200\text{ Ah}}\right\rceil=5\implies\boxed{16\text{S}5\text{P}\;(80\text{ cells},\;51.20\text{ kWh})}$$
$$I_{\text{ref}}=\frac{200\text{ Ah}}{20\text{ h}}=10.0\text{ A},\qquad t_{\text{actual}}=(20\text{ h})\left(\frac{10.0\text{ A}}{50.0\text{ A}}\right)^{1.20}=\boxed{2.90\text{ h}}$$
$$C_{\text{eff}}=(50.0\text{ A})(2.899\text{ h})=\boxed{145.0\text{ Ah}\;(72.5\%\text{ of }C_{20})}$$

### 3.3 Pumped Hydro Storage (PHS)
**Given:** $H_{\text{gross}}=280\text{ m}$, $V=2.40\times10^6\text{ m}^3$, $h_{f,g}=6.0\text{ m}$ (6.0 h, $\eta_t=90\%$), $h_{f,p}=7.5\text{ m}$ (7.0 h, $\eta_p=88\%$).
$$H_{\text{net},g}=280.0-6.0=274.0\text{ m},\qquad H_{\text{net},p}=280.0+7.5=287.5\text{ m}$$
$$E_{\text{gen}}=\frac{(1{,}000\text{ kg/m}^3)(9.81\text{ m/s}^2)(2.40\times10^6\text{ m}^3)(274.0\text{ m})(0.90)}{3.6\times10^9\text{ J/MWh}}=\boxed{1{,}612.8\text{ MWh}}$$
$$P_{\text{gen}}=\frac{1{,}612.76\text{ MWh}}{6.0\text{ h}}=\boxed{268.8\text{ MW}}$$
$$E_{\text{pump}}=\frac{(1{,}000\text{ kg/m}^3)(9.81\text{ m/s}^2)(2.40\times10^6\text{ m}^3)(287.5\text{ m})}{(3.6\times10^9\text{ J/MWh})(0.88)}=\boxed{2{,}136.7\text{ MWh}}$$
$$P_{\text{pump}}=\frac{2{,}136.65\text{ MWh}}{7.0\text{ h}}=\boxed{305.2\text{ MW}}$$
$$\eta_{\text{PHS}}=\frac{1{,}612.76\text{ MWh}}{2{,}136.65\text{ MWh}}=(0.90)(0.88)\left(\frac{274.0}{287.5}\right)=\boxed{75.48\%}$$

### 3.4 Flywheel and chilled-water TES
**Given:** (a) Hollow rotor $m=120\text{ kg}$, $r_o=0.35\text{ m}$, $r_i=0.25\text{ m}$, 24,000 to 12,000 rpm. (b) $1{,}200\text{ TR}\cdot\text{h}$, $\Delta T=7.0\ ^\circ\text{C}$, $\eta_{\text{FOM}}=90\%$.
$$I=\frac{1}{2}(120\text{ kg})\left[(0.35\text{ m})^2+(0.25\text{ m})^2\right]=\boxed{11.10\text{ kg}\cdot\text{m}^2}$$
$$\omega_{\max}=\frac{2\pi(24{,}000\text{ rpm})}{60\text{ s/min}}=2{,}513.27\text{ rad/s},\qquad v_{\text{tip}}=(2{,}513.27\text{ rad/s})(0.35\text{ m})=\boxed{879.6\text{ m/s}}$$
$$E_{\max}=\frac{1}{2}(11.100\text{ kg}\cdot\text{m}^2)(2{,}513.27\text{ rad/s})^2=\boxed{35.06\text{ MJ}\;(9.74\text{ kWh})}$$
$$E_{\text{usable}}=(35.057\text{ MJ})\left[1-\left(\frac{12{,}000}{24{,}000}\right)^2\right]=\boxed{26.29\text{ MJ}\;(7.30\text{ kWh})}$$
$$Q_{\text{shift}}=(1{,}200\text{ TR}\cdot\text{h})(3.517\text{ kW/TR})(3{,}600\text{ s/h})=15{,}193{,}440\text{ kJ}$$
$$V_w=\frac{15{,}193{,}440\text{ kJ}}{(4.186\text{ kJ/kg}\cdot\text{K})(7.0\text{ K})(0.90)(1{,}000\text{ kg/m}^3)}=\boxed{576.1\text{ m}^3}$$

### 3.5 Green hydrogen Power-to-Power chain
**Given:** 10.0 MW PEM electrolyzer, 8.0 h, $\eta_{\text{elec,LHV}}=65.0\%$, $\eta_{\text{comp}}=90.0\%$, $\eta_{\text{FC,LHV}}=55.0\%$.
$$\text{SEC}=\frac{33.33\text{ kWh/kg}}{0.650}=\boxed{51.28\text{ kWh/kg H}_2},\qquad \eta_{\text{elec,HHV}}=\frac{39.39}{51.28}=\boxed{76.82\%}$$
$$m_{\text{H}_2}=\frac{(10{,}000\text{ kW})(8.0\text{ h})}{51.28\text{ kWh/kg}}=\boxed{1{,}560\text{ kg H}_2}$$
$$E_{\text{out}}=(1{,}560.2\text{ kg})(33.33\text{ kWh/kg})(0.900)(0.550)=\boxed{25.74\text{ MWh}}$$
$$\eta_{\text{P2P}}=(0.650)(0.900)(0.550)=\boxed{32.18\%}$$

### 3.6 Grid inertia, RoCoF, and BESS FFR
**Given:** $f_0=60.0\text{ Hz}$, $S_{\text{base}}=12{,}000\text{ MVA}$, $H_{\text{sys}}=4.2\text{ s}$, $\Delta P=-600\text{ MW}$; (b) 40% IBR ($S_{\text{sync}}=7{,}200\text{ MVA}$); (c) $+200\text{ MW}$ BESS FFR.
$$E_{\text{kin}}=(4.2\text{ s})(12{,}000\text{ MVA})=\boxed{50{,}400\text{ MJ}}$$
$$\text{RoCoF}_a=\frac{(60.0\text{ Hz})(-600\text{ MW})}{2(50{,}400\text{ MW}\cdot\text{s})}=\boxed{-0.357\text{ Hz/s}},\qquad t_{\text{UFLS},a}=\frac{59.2-60.0}{-0.3571}=\boxed{2.24\text{ s}}$$
$$H_{\text{eff}}=(4.2\text{ s})\left(\frac{7{,}200}{12{,}000}\right)=\boxed{2.52\text{ s}}$$
$$\text{RoCoF}_b=\frac{(60.0\text{ Hz})(-600\text{ MW})}{2(2.52\text{ s})(12{,}000\text{ MVA})}=\boxed{-0.595\text{ Hz/s}},\qquad t_{\text{UFLS},b}=\frac{-0.8}{-0.5952}=\boxed{1.34\text{ s}}$$
$$\Delta P_{\text{net}}=-600+200=\boxed{-400\text{ MW}},\qquad \text{RoCoF}_c=\frac{(60.0\text{ Hz})(-400\text{ MW})}{2(2.52\text{ s})(12{,}000\text{ MVA})}=\boxed{-0.397\text{ Hz/s}}$$

### 3.7 Radial 13.8 kV feeder voltage rise and Volt-VAR
**Given:** 3.5 MW PV, 0.5 MW load ($P_{\text{net}}=3.0\text{ MW}$), $V_{\text{nom}}=13.8\text{ kV}$, $R=3.6\ \Omega$, $X=2.7\ \Omega$; target $\le+4.0\%$.
$$\frac{\Delta V}{V_{\text{nom}}}=\frac{(3.0\text{ MW})(3.6\ \Omega)}{(13.8\text{ kV})^2}=\boxed{+5.67\%},\qquad V_{\text{PCC}}=(13.8\text{ kV})(1.05671)=\boxed{14.58\text{ kV}\;(\text{exceeds }14.49\text{ kV})}$$
$$Q_{\text{absorb}}=\frac{(3.0)(3.6)-(0.040)(13.8)^2}{2.7}=\boxed{1.18\text{ MVAR}}$$
$$S_{\text{inv}}=\sqrt{3.5^2+1.179^2}=\boxed{3.69\text{ MVA}},\qquad \text{PF}=\frac{3.5}{3.693}=\boxed{0.948\text{ absorbing}}$$

## 4. Traps

1. **Nameplate vs. usable capacity in LCOS:** Multiply $E_{\text{nom}}$ by DoD before computing annual discharged energy; skipping DoD understates LCOS.
2. **Applying $\eta_{\text{RTE}}$ backward:** Charging energy is always larger than delivered energy: $E_{\text{in}}=E_{\text{out}}/\eta_{\text{RTE}}$.
3. **Skipping Peukert's law on lead-acid:** High discharge current cuts lead-acid runtime sharply (200 Ah $C_{20}$ at 50 A lasts 2.90 h, not 4.00 h). Always round $N_p$ up.
4. **Wrong sign on PHS friction head:** Friction opposes flow both ways, so $H_{\text{net},g}=H_{\text{gross}}-h_{f,g}$ and $H_{\text{net},p}=H_{\text{gross}}+h_{f,p}$.
5. **Multiplying by $\eta_p$ for PHS pump input:** Divide hydraulic energy by $\eta_p$: $E_{\text{pump}}=\rho g V H_{\text{net},p}/\eta_p$.
6. **Linear speed scaling or rpm on flywheels:** Kinetic energy scales with $\omega^2$ (2:1 speed drop yields 75%, not 50%); convert rpm using $\omega=2\pi N/60$.
7. **Missing TR-to-kW conversion in TES:** Use $1\text{ TR}=3.517\text{ kW}$ before multiplying by 3,600 s/h.
8. **Mixing HHV and LHV in hydrogen RTE:** Multiplying HHV electrolyzer efficiency by LHV fuel-cell efficiency inflates RTE by $1.182\times$.
9. **Using 50 Hz in Philippine grid problems:** PGC uses **60 Hz** (normal band 59.7 to 60.3 Hz), not 50 Hz.
10. **Dropping the factor of 2 in RoCoF:** Use $\text{RoCoF}=f_0\Delta P/(2 H S_{\text{base}})$.
11. **Assuming GFL inverters black-start:** Only **Grid-Forming (GFM)** inverters or synchronous units can set voltage and frequency in an islanded microgrid.
12. **Volt-VAR sign and voltage basis:** To lower midday feeder voltage, the inverter must **absorb** reactive power ($Q_{\text{net}}<0$). Use three-phase MW/MVAR with line-to-line kV and per-phase $\Omega$ directly; $\sqrt{3}$ cancels.
