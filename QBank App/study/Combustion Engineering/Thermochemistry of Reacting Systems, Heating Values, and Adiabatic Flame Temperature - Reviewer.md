---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Combustion & flue gas analysis"
drill: comb-thermochemistry-of-reacting-systems
board-subject: PIPE
tags:
  - combustion-engineering
  - pipe
  - reviewer
---

# Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature - Reviewer

> [!abstract] What this lesson asks for
> - Standard reference state, enthalpy of formation, and total molar enthalpy
> - Enthalpy of combustion, HHV vs. LHV, fuel phase, and bomb vs. flow calorimetry
> - Empirical heating-value formulas (Dulong, ASME, Bureau of Standards, hydrocarbon)
> - Steady-flow reacting energy balances, including incomplete combustion to $\text{CO}$
> - Closed-system constant-volume combustion balance and final pressure
> - Adiabatic flame temperature ($T_{\text{ad}}$) by table iteration across lean, rich, and preheated cases
> - Third-Law entropy generation, exergy destruction, and reversible work

Full treatment, derivations, and every worked step: [[Thermochemistry of Reacting Systems, Heating Values, and Adiabatic Flame Temperature]].

## 1. Terms

- **Standard reference state:** Baseline for reacting-system tables at $25\ ^\circ\text{C}$ ($298.15\ \text{K}$) and $1\ \text{atm}$ ($101.325\ \text{kPa}$). Stable elements ($\text{C(s)}$ graphite, $\text{H}_2\text{(g)}$, $\text{O}_2\text{(g)}$, $\text{N}_2\text{(g)}$) have $\bar{h}_f^\circ=0$.
- **Enthalpy of formation ($\bar{h}_f^\circ$):** Heat transferred when $1\ \text{kmol}$ forms from stable elements at $25\ ^\circ\text{C}$, $1\ \text{atm}$. Negative values indicate exothermic formation ($\text{CO}_2$: $-393{,}520\ \text{kJ/kmol}$); positive values indicate stored bond energy ($\text{C}_2\text{H}_2$: $+226{,}730\ \text{kJ/kmol}$).

![[thermochem-01-bond-energy-reference.webp|420]]
*$\text{CO}_2$ formation and total molar enthalpy decomposition. Çengel 8e, Figs. 15-17 and 15-20.*

- **Enthalpy of combustion ($\bar{h}_C$):** $H_{\text{prod}}-H_{\text{react}}$ for complete combustion of $1\ \text{kmol}$ or $1\ \text{kg}$ of fuel returning to the reactant state (negative for exothermic burning).
- **Higher vs. lower heating value (HHV, LHV):** Magnitude $|\bar{h}_C|$ with product $\text{H}_2\text{O}$ as **liquid** (HHV, $Q_h$) or **vapor** (LHV, $Q_L$). The gap is $m_w h_{fg,\text{H}_2\text{O}}$ ($44{,}010\ \text{kJ/kmol}$, or $2{,}442\ \text{kJ/kg}$ at $25\ ^\circ\text{C}$).
- **Fuel-phase gap:** Gaseous fuel releases more heat than liquid fuel by its vaporization enthalpy at $25\ ^\circ\text{C}$ (octane: $41{,}500\ \text{kJ/kmol}$, $363\ \text{kJ/kg}$).

![[thermochem-02-hhv-lhv-energy-diagram.webp|420]]
*Octane enthalpy levels showing fuel-phase and water-condensation gaps. Çengel 8e, Table A-26.*

- **Adiabatic flame temperature ($T_{\text{ad}}$):** Maximum product temperature for $Q=0$ and $W=0$. It depends on reactant state, completion, and air ratio, peaking at $100\%$ theoretical air ($\phi=1$).
- **Controls on $T_{\text{ad}}$:** Excess air dilutes products and lowers $T_{\text{ad}}$ (gas turbines run at $300\%$ to $400\%$ theoretical air). Incomplete combustion ($\text{CO}$), heat loss, and dissociation above $2{,}000\ \text{K}$ ($\text{CO}_2\rightleftharpoons\text{CO}+\frac{1}{2}\text{O}_2$) reduce real flame temperatures. Preheated air, oxygen enrichment, and constant-volume combustion raise $T_{\text{ad}}$.

![[thermochem-05-adiabatic-flame-temp-octane.webp|420]]
*Liquid-octane $T_{\text{ad}}$ vs. percent theoretical air at $298\ \text{K}$ and $500\ \text{K}$. Çengel 8e, Tables A-18 to A-26.*

- **Third Law and exergy destruction:** Pure crystalline solids have zero entropy at $0\ \text{K}$, giving absolute $\bar{s}^\circ(T,P_0)$. Unrestrained combustion destroys $25\%$ to $35\%$ of fuel chemical exergy in the flame.

![[thermochem-06-exergy-destruction-combustion.webp|420]]
*Exergy budget for adiabatic methane combustion ($50\%$ excess air). Çengel 8e, Example 15-10.*

## 2. Formulas

Constants: $R_u=8.31447\ \text{kJ/kmol}\cdot\text{K}$; $P_0=1\ \text{atm}=101.325\ \text{kPa}$; $T_0=298.15\ \text{K}$; $h_{fg,\text{H}_2\text{O}}(25\ ^\circ\text{C})=2{,}442\ \text{kJ/kg}$.

Key $\bar{h}_f^\circ$ ($\text{kJ/kmol}$, Table A-26): $\text{CO}_2$ $-393{,}520$; $\text{CO}$ $-110{,}530$; $\text{H}_2\text{O}(\ell)$ $-285{,}830$; $\text{H}_2\text{O(g)}$ $-241{,}820$; $\text{CH}_4\text{(g)}$ $-74{,}850$; $\text{C}_3\text{H}_8(\ell)$ $-118{,}910$; $\text{C}_8\text{H}_{18}(\ell)$ $-249{,}950$; $\text{C}_8\text{H}_{18}\text{(g)}$ $-208{,}450$.

**Properties and heating values**

$$\bar{h}_{\text{total},i}(T)=\bar{h}_{f,i}^\circ+\left(\bar{h}_i(T)-\bar{h}_i^\circ\right) \quad [\text{kJ/kmol}]$$ $$\bar{h}R=\bar{h}C=\sum N_p\bar{h}{f,p}^\circ-\sum N_r\bar{h}{f,r}^\circ \quad [\text{kJ/kmol fuel}]$$ $$\text{HHV}=\text{LHV}+m_w h_{fg,\text{H}_2\text{O}}, \qquad m_w=9H+M$$ $$\Delta H_R=\Delta U_R+\Delta n_{\text{gas}}R_u T \quad [\text{kJ/kmol}]$$

Petroleum oil rule without ultimate analysis: $H_2=26-15(\text{SG})$ (percent).

| Empirical correlation | Formula ($Q_h$ in $\text{kJ/kg}$ unless noted) |
| :---- | :---- |
| Dulong (coal) | $33{,}820C+144{,}212(H-O/8)+9{,}304S$ |
| ASME (oil) | $41{,}130+139.6(^\circ\text{API})$ |
| Bureau of Standards (oil) | $51{,}716-8{,}793.8(\text{SG})^2$ |
| Hydrocarbon rule | $13{,}500C+60{,}890H$ ($\text{Btu/lb}$) |

**First-Law balances (per kmol fuel)**

$$Q-W=\sum N_p(\bar{h}_f^\circ+\bar{h}-\bar{h}^\circ)_p-\sum N_r(\bar{h}_f^\circ+\bar{h}-\bar{h}^\circ)_r$$

Steady-flow combustor ($W=0$): $Q_{\text{out}}=H_{\text{react}}-H_{\text{prod}}$; $\dot{Q}_{\text{out}}=\dot{m}_{\text{fuel}}(Q_{\text{out}}/M_{\text{fuel}})$ $[\text{kW}]$. Complete-combustion shortcut: $Q-W=\bar{h}_C^\circ+\sum N_p(\bar{h}-\bar{h}^\circ)_p-\sum N_r(\bar{h}-\bar{h}^\circ)_r$.

Closed reacting system ($P\bar{v}=R_u T$ for ideal gases; drop for solids and liquids):

$$Q-W=\sum N_p(\bar{h}_f^\circ+\bar{h}-\bar{h}^\circ-P\bar{v})_p-\sum N_r(\bar{h}_f^\circ+\bar{h}-\bar{h}^\circ-P\bar{v})_r$$

Rigid vessel: $P_2=P_1(N_{p,\text{gas}}/N_{r,\text{gas}})(T_2/T_1)$ (absolute $T$).

![[thermochem-03-steady-flow-energy-balance.webp|420]]
*Steady-flow control volume for incomplete propane combustion. Çengel 8e, Fig. 15-22.*

![[thermochem-04-closed-vs-open-combustion.webp|420]]
*Open steady-flow enthalpy balance vs. closed rigid-vessel internal-energy balance. Çengel 8e, Figs. 15-21 and 15-23.*

**Adiabatic flame temperature and Second Law**

Steady-flow $T_{\text{ad}}$: $H_{\text{prod}}(T_{\text{ad}})=H_{\text{react}}$; isolate $\sum N_p\bar{h}_p(T_{\text{ad}})=\text{RHS}$ and linearly interpolate. Constant volume: $U_{\text{prod}}(T_{\text{ad},v})=U_{\text{react}}$.

$$\bar{s}_i(T,P_i)=\bar{s}i^\circ(T,P_0)-R_u\ln!\left(\frac{y_i P_m}{P_0}\right) \quad [\text{kJ/kmol}\cdot\text{K}]$$ $$S{\text{gen}}=S_{\text{prod}}-S_{\text{react}}-\sum\frac{Q_k}{T_k}\ge 0, \qquad X_{\text{destroyed}}=T_0 S_{\text{gen}}$$

Isothermal reversible work ($T_0=25\ ^\circ\text{C}$, pure at $1\ \text{atm}$): $W_{\text{rev}}=\sum N_r\bar{g}_{f,r}^\circ-\sum N_p\bar{g}_{f,p}^\circ$.

## 3. Worked answers

**1. Octane HHV, LHV, gas HHV, and $\text{HHV}_v$** (Çengel Ex. 15-5; $M=114.231\ \text{kg/kmol}$)

- $\text{C}_8\text{H}_{18}+12.5(\text{O}_2+3.76\text{N}_2)\to 8\text{CO}_2+9\text{H}_2\text{O}+47\text{N}_2$
- $\bar{h}_{C,\text{HHV}}=8(-393{,}520)+9(-285{,}830)+249{,}950=-5{,}470{,}680\ \text{kJ/kmol}$
- $\text{HHV}_{\text{liq}}=5{,}470{,}680/114.231=\boxed{47{,}891\ \text{kJ/kg}}$
- $\bar{h}_{C,\text{LHV}}=8(-393{,}520)+9(-241{,}820)+249{,}950=-5{,}074{,}590\ \text{kJ/kmol}$
- $\text{LHV}_{\text{liq}}=5{,}074{,}590/114.231=\boxed{44{,}424\ \text{kJ/kg}}$
- $\bar{h}_{C,\text{gas}}=8(-393{,}520)+9(-285{,}830)+208{,}450=-5{,}512{,}180\ \text{kJ/kmol}$
- $\text{HHV}_{\text{gas}}=5{,}512{,}180/114.231=\boxed{48{,}255\ \text{kJ/kg}}$
- $\Delta n_{\text{gas}}=8-12.5=-4.5\ \text{kmol}$
- $\bar{u}_C=-5{,}470{,}680-(-4.5)(8.31447)(298.15)=-5{,}459{,}525\ \text{kJ/kmol}$
- $\text{HHV}_v=5{,}459{,}525/114.231=\boxed{47{,}794\ \text{kJ/kg}}$

**2. Steady-flow $\text{C}_3\text{H}_8(\ell)$** (Çengel Ex. 15-6; $0.05\ \text{kg/min}$, $50\%$ excess air at $280\ \text{K}$, $10\%$ C to CO, exit $1500\ \text{K}$)

- $\text{C}_3\text{H}_8(\ell)+7.5(\text{O}_2+3.76\text{N}_2)\to 2.7\text{CO}_2+0.3\text{CO}+4\text{H}_2\text{O}+2.65\text{O}_2+28.2\text{N}_2$
- $\text{AF}=(7.5\times 4.76\times 29)/44=23.53\ \text{kg/kg}$[^1]; $\dot{m}_{\text{air}}=23.53(0.05)=\boxed{1.18\ \text{kg/min}}$
- $H_r=-118{,}910+7.5(8{,}150-8{,}682)+28.2(8{,}141-8{,}669)=-137{,}789.6\ \text{kJ/kmol}$
- $H_p=2.7(-331{,}806)+0.3(-71{,}682)+4(-193{,}725)+2.65(40{,}610)+28.2(38{,}404)=-501{,}671.5\ \text{kJ/kmol}$
- $Q_{\text{out}}=-137{,}789.6-(-501{,}671.5)=363{,}882\ \text{kJ/kmol}$ ($8{,}270\ \text{kJ/kg}$)
- $\dot{Q}_{\text{out}}=(0.05)(8{,}270)=413.5\ \text{kJ/min}=\boxed{6.89\ \text{kW}}$

**3. Rigid-tank $\text{CH}_4\text{(g)}$** (Çengel Ex. 15-7 SI; $1\ \text{kmol}\ \text{CH}_4+3\ \text{kmol}\ \text{O}_2$, $298.15\ \text{K}$, $1\ \text{atm}$, $T_2=1000\ \text{K}$)

- $\text{CH}_4+3\text{O}_2\to\text{CO}_2+2\text{H}_2\text{O(g)}+\text{O}_2$ ($N_r=N_p=4$)
- $P_2=1(4/4)(1000/298.15)=\boxed{3.35\ \text{atm}\ (339.8\ \text{kPa})}$
- $U_r=(-74{,}850-2{,}479.0)+3(-2{,}479.0)=-84{,}765.8\ \text{kJ/kmol}$
- $U_p=(-368{,}429.5)+2(-224{,}156.5)+(14{,}392.5)=-802{,}349.9\ \text{kJ/kmol}$
- $Q_{\text{out}}=-84{,}765.8-(-802{,}349.9)=\boxed{717{,}584\ \text{kJ/kmol}}$ ($44{,}729\ \text{kJ/kg}$)

**4. Adiabatic flame temperature, $\text{C}_8\text{H}_{18}(\ell)$** (Çengel Ex. 15-8; reactants at $298\ \text{K}$)

- (a) $100\%$ air: $\text{RHS}=5{,}646{,}081$; $S(2350)=5{,}526{,}654$, $S(2400)=5{,}660{,}828$
- $T_{\text{ad}}=2350+\frac{119{,}427}{134{,}174}(50)=\boxed{2394.5\ \text{K}}$
- (b) $400\%$ air: $\text{RHS}=7{,}193{,}985$; $S(960)=7{,}177{,}330$, $S(970)=7{,}259{,}363$
- $T_{\text{ad}}=960+\frac{16{,}655}{82{,}033}(10)=\boxed{962.0\ \text{K}}$
- (c) $90\%$ air ($5.5\text{CO}_2+2.5\text{CO}$): $\text{RHS}=4{,}896{,}124$; $S(2250)=4{,}808{,}369$, $S(2300)=4{,}930{,}441$
- $T_{\text{ad}}=2250+\frac{87{,}755}{122{,}072}(50)=\boxed{2285.9\ \text{K}}$[^2]

**5. Preheated air ($500\ \text{K}$), $\text{C}_8\text{H}_{18}(\ell)$, $100\%$ air**

- $\Delta H_{\text{air}}=12.5(14{,}770-8{,}682)+47(14{,}581-8{,}669)=353{,}964\ \text{kJ/kmol}$
- $\text{RHS}=6{,}000{,}045$; $S(2500)=5{,}930{,}239$, $S(2550)=6{,}065{,}287$
- $T_{\text{ad}}=2500+\frac{69{,}806}{135{,}048}(50)=\boxed{2525.8\ \text{K}}$ ($+131.3\ \text{K}$ gain)

**6. Second Law, adiabatic $\text{CH}_4\text{(g)}$, $50\%$ excess air** (Çengel Ex. 15-10; $T_0=298\ \text{K}$, $1\ \text{atm}$)

- $\text{CH}_4+3(\text{O}_2+3.76\text{N}_2)\to\text{CO}_2+2\text{H}_2\text{O(g)}+\text{O}_2+11.28\text{N}_2$; $T_{\text{ad}}=1789\ \text{K}$
- $S_r=186.16+3[205.04-R_u\ln(3/14.28)]+11.28[191.61-R_u\ln(11.28/14.28)]=3{,}023.68\ \text{kJ/K}$
- $S_p=[302.52-R_u\ln(1/15.28)]+2[258.96-R_u\ln(2/15.28)]+[264.47-R_u\ln(1/15.28)]+11.28[247.98-R_u\ln(11.28/15.28)]=3{,}989.74\ \text{kJ/K}$
- $S_{\text{gen}}=3{,}989.74-3{,}023.68=\boxed{966.1\ \text{kJ/kmol}\cdot\text{K}}$
- $X_{\text{destroyed}}=W_{\text{rev}}=298(966.07)=287{,}888\ \text{kJ/kmol}=\boxed{287.9\ \text{MJ/kmol}}$

## 4. Traps

1. **Wrong $\text{H}_2\text{O}$ phase:** Liquid $-285{,}830$ in a hot furnace adds $44{,}010\ \text{kJ/kmol}$ of phantom heat per mole of water. Always use vapor $-241{,}820$ above the dew point.
2. **Wrong fuel phase:** Gaseous octane ($-208{,}450$) instead of liquid ($-249{,}950$) overstates heat release by $41{,}500\ \text{kJ/kmol}$ ($363\ \text{kJ/kg}$).
3. **Omitting $-\bar{h}_{298}$:** Ideal-gas tables start at $0\ \text{K}$; dropping $-\bar{h}_{298}$ adds $8{,}669\ \text{kJ/kmol}$ per mole of $\text{N}_2$.
4. **Sign flip:** $\bar{h}_C=H_p-H_r<0$, whereas HHV, LHV, and $Q_{\text{out}}=H_r-H_p$ are positive.
5. **Using $\bar{h}_C^\circ$ with $\text{CO}$:** CO leaves $282{,}990\ \text{kJ/kmol}$ unburned ($71.9\%$ of carbon's heat); sum $\bar{h}_f^\circ$ directly.
6. **Dropping $-R_u T_1$ in a bomb at $25\ ^\circ\text{C}$:** At $298\ \text{K}$, $(\bar{h}-\bar{h}^\circ)_r=0$, but $P\bar{v}=2{,}479\ \text{kJ/kmol}$ remains for every gas. Drop $P\bar{v}$ for solids and liquids.
7. **Constant-$c_p$ $T_{\text{ad}}$:** Using $c_p\approx 1.1\ \text{kJ/kg}\cdot\text{K}$ overpredicts $T_{\text{ad}}$ by $400$ to $500\ \text{K}$.
8. **Omitting $-R_u\ln(y_i P_m/P_0)$:** Since $y_i<1$, dropping it underestimates entropy. Note separate ($y_{\text{fuel}}=1$) vs. premixed ($y_{\text{fuel}}<1$) inlets.
9. **HHV vs. LHV efficiency:** Philippine boiler board problems use **HHV** unless stated otherwise; gas turbines and IC engines commonly use **LHV**.

[^1]: Çengel 8e (p. 777) prints $25.53$ then uses $23.53$.

[^2]: Çengel 8e (p. 782) prints $2236\ \text{K}$; table interpolation gives $2285.9\ \text{K}$.
