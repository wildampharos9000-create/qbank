---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Boilers & steam generators"
drill: ppe-boilers-alco
board-subject: PIPE
tags:
  - power-plant-design-with-renewable-energy
  - boilers
  - steam-generators
  - reviewer
---

# Steam Generators (Boilers) - Reviewer

> [!abstract] What this lesson asks for
> - State PSME Code boiler definitions, pressure and size limits, and installation or inspection classes.
> - Distinguish boiler mountings from accessories, fire-tube from water-tube boilers, and named high-pressure circulation types.
> - Compute HRT heating surface, rated and developed boiler horsepower, percent rating, factor of evaporation, and equivalent evaporation.
> - Solve direct and net boiler efficiency (with reheater, blowdown, or auxiliaries), fuel consumption, and combustion air volume.
> - Apply the indirect (heat-loss) method and identify the eight boiler energy losses.

Full treatment, derivations, worked heat balance, and source index: [[Steam Generators (Boilers)]].

## 1. Terms

- **Boiler (steam generator):** Closed vessel heating water or generating steam/vapor for external use by applying heat.
- **PSME Code boiler classes:**
  - **Power boiler:** Generates steam/vapor above **1.055 kg/cm² gage** (15 psig, 103.5 kPa) by direct heat, whether for power or process.
  - **Low-pressure heating boiler:** Steam at or below **1.055 kg/cm² gage**, or water at or below **121 °C** (250 °F).
  - **Medium-pressure heating boiler:** Steam at or below **1.035 MPa gage** (10.55 kg/cm²) or water at or below **130 °C**.
  - **Miniature boiler:** Within all four limits: **405 mm** ID, **1065 mm** overall length, **1.85 m²** water heating surface, **7.03 kg/cm²** (100 psig) MAWP.
  - **Unfired pressure vessel:** Pressure from an external source or indirect heat (HRSGs, waste-heat boilers).
- **PSME installation and inspection classes:** **Reinstalled** = new setting/location, same owner; **second-hand** = new location and new owner; **condemned** = declared unsafe and stamped rejected. **External inspection** runs while operating; **internal inspection** requires shutdown with manholes and handholes open.

![[9.3-23-psme-code-boiler-classes.webp|420]]
*PSME Code pressure, temperature, and size thresholds for power, heating, miniature, and unfired pressure vessels. Based on Agulan L2.1, slides 10 to 14.*

- **Mountings vs. accessories:** **Mountings** serve safety and control (safety valve, gage glass, pressure gage, fusible plug, blow-off valve, main stop valve, feed check valve). **Accessories** raise efficiency (economizer, superheater, air preheater, feed pump, injector). A boiler cannot run safely without mountings, but can run less efficiently without accessories.
- **Key heat-recovery and furnace parts:** **Economizer** preheats feedwater with flue gas (feedwater heaters use steam); **superheater** heats steam above saturation; **reheater** reheats HP-turbine exhaust; **air preheater** warms combustion air with flue gas; **water walls** line the furnace to protect refractory and absorb radiant heat; **soot blower** clears tube deposits with steam or air jets; **breeching** connects the boiler to the chimney.

![[9.3-02-utility-boiler-layout.webp|420]]
*Pulverized-coal utility boiler layout: burners, furnace water walls, drum, superheaters, reheater, economizer, air preheater, ESP, ID fan, and stack. Agulan L2.1, slide 59.*

- **Fire-tube vs. water-tube:** **Fire-tube** passes hot gas inside tubes surrounded by water in a large shell (up to ~17.5 kg/cm² and ~25 t/h, slow steam raising, severe shell-rupture hazard, tolerant of impure water). **Water-tube** ("safety boiler") circulates water inside small tubes with hot gas outside (up to ~200 bar in drum units, supercritical in once-through units, quick response, strict feedwater purity).
- **Internally vs. externally fired:** Internally fired encloses the furnace in the shell (Cornish, Lancashire, locomotive, Scotch marine); externally fired places it outside (water-tube, HRT).

![[9.3-05-fire-tube-boiler.webp|420]]
*Fire-tube boiler: hot gases pass through the tubes surrounded by water. Agulan L2.1, slide 22.*

- **Named boilers:** **Cornish** (one flue tube, external side/bottom flues); **Lancashire** (two flue tubes, 0.7 to 2 MPa, 65 to 70 % efficiency); **Locomotive** (multi-tubular fire-tube, draft from exhaust steam blast pipe); **Scotch marine** (shell-and-tube, furnace tube plus two or three tube passes); **Stirling** (externally fired bent-tube water-tube, three upper drums and one lower mud drum).
- **Circulation and high-pressure types:** **Natural circulation** uses density difference between cooler unheated downcomers and lighter steam-water risers (viable to ~18 to 19 MPa). Above that, **forced circulation** or once-through pumping is used: **La Mont** (circulating pump from drum, CR 8 to 10); **Benson** (drumless once-through, supercritical); **Loeffler** (superheated steam pumped into drum evaporates feedwater so salts stay out of heated tubes); **Velox** (pressurized furnace, high gas velocity, gas-turbine-driven compressor); **Schmidt-Hartmann** (closed distilled-water primary circuit heats a secondary drum).

>
> [!tip] Quick fact Cornish has one flue tube; Lancashire has two. Water-tube boilers are called "safety boilers" because a burst tube releases little stored water compared with a ruptured fire-tube shell.

## 2. Formulas

**Constants:** $1,\text{Bo.hp}=35{,}322,\text{kJ/h}=15.65,\text{kg/h}$ from and at $100,^\circ\text{C}$; $h_{fg}(100,^\circ\text{C})=2257,\text{kJ/kg}$; $1,\text{kcal}=4.1868,\text{kJ}$; $1,\text{kgf/cm}^2=98.0665,\text{kPa}$; $1,\text{kW}=3600,\text{kJ/h}$; $R_a=0.287,\text{kJ/(kg}\cdot\text{K)}$.

**Heating surface and boiler horsepower** ($D,L,d_i,d_o$ in m; $n$ tubes; $HS$ in $\text{m}^2$; $\dot m_s$ in kg/h; $h_s,h_f$ in kJ/kg):

$$HS_{\text{HRT}}=\frac{1}{2}\pi DL+\pi d_i Ln+\frac{2}{3}\left(\frac{\pi D^2}{4}\right)-n\left(\frac{\pi d_o^2}{4}\right)$$

$$\text{Rated Bo.hp}=\frac{HS}{0.91}\ \text{(water-tube)}, \qquad \text{Rated Bo.hp}=\frac{HS}{1.1}\ \text{(fire-tube)}$$

$$\text{Developed Bo.hp}=\frac{\dot m_s(h_s-h_f)}{35{,}322}, \qquad \%\text{Rating}=\frac{\text{Developed Bo.hp}}{\text{Rated Bo.hp}}\times100$$

ASME evaporation units: $\dot Q_{\text{ASME}}=\dot m_s(h_s-h_f)$ (kJ/h).

**Evaporation and economy** ($\dot m_f$ in kg/h):

$$FE=\frac{h_s-h_f}{2257}, \qquad \dot m_e=\dot m_s\times FE, \qquad \text{ASE}=\frac{\dot m_s}{\dot m_f}, \qquad \text{ESE}=\text{ASE}\times FE, \qquad \eta_b=\frac{\text{ASE}\cdot FE\cdot 2257}{Q_h}$$

![[9.3-19-boiler-energy-boundary.webp|420]]
*Boiler control volume: fuel, feedwater, returning condensate, and auxiliary power enter; steam, blowdown, flue gas, and losses leave. Agulan L2.1, slide 60.*

**Direct efficiencies and circulation** ($Q_h$ = HHV in kJ/kg; $\dot m_{rs}$ = reheat; $\dot m_{bo}$ = blowdown; $E_{\text{acc}}$ = auxiliary power in kJ/h):

$$\eta_b=\frac{\dot m_s(h_s-h_f)+\dot m_{rs}(h_{ro}-h_{ri})+\dot m_{bo}(h_{bo}-h_f)}{\dot m_f Q_h}, \qquad \eta_{\text{net}}=\frac{\dot m_s(h_s-h_f)-E_{\text{acc}}}{\dot m_f Q_h}$$

$$\eta_{bf}=\frac{\dot m_s(h_s-h_f)}{\dot m_f Q_h-\dot m_{\text{ash}}Q_{\text{ash}}}, \qquad \eta_{\text{grate}}=1-\frac{m_c Q_c}{Q_h}, \qquad \Delta P=(\rho_{dc}-\rho_r)gH, \qquad \text{CR}=\frac{\dot m_{\text{circulated}}}{\dot m_{\text{steam}}}$$

**Fuel heating value and air** ($C,H,O,S$ = mass fractions; $e$ = excess air fraction):

$$Q_{h,\text{coal}}=33{,}820C+144{,}212\left(H-\frac{O}{8}\right)+9304S, \qquad Q_{h,\text{oil}}=41{,}130+139.6({}^\circ\text{API})\ \text{(kJ/kg)}$$

$$\text{A/F}_{\text{th}}=11.5C+34.5\left(H-\frac{O}{8}\right)+4.3S, \qquad \text{A/F}_{\text{act}}=(1+e)\text{A/F}_{\text{th}}, \qquad \dot V_a=\frac{\dot m_a R_a T}{P}$$

**Indirect (heat-loss) method** (Mallare kcal basis; $\text{GCV}$ in kcal/kg; $T_f,T_a$ in $^\circ\text{C}$):

$$\eta_b=100-\sum_{i=1}^{8}L_i, \qquad m_{dfg}=\frac{11,\text{CO}_2+8,\text{O}_2+7(\text{N}_2+\text{CO})}{3(\text{CO}_2+\text{CO})}\left(C_b+\frac{S}{2.67}\right)$$

- $L_1$ (dry flue gas): $\dfrac{m,c_p(T_f-T_a)}{\text{GCV}}\times100$ ($c_p=0.23,\text{kcal/(kg}\cdot{}^\circ\text{C)}$).
- $L_2$ ($\text{H}_2$ in fuel): $\dfrac{9H[584+c_p(T_f-T_a)]}{\text{GCV}}\times100$ ($c_p=0.45,\text{kcal/(kg}\cdot{}^\circ\text{C)}$).
- $L_3$ (fuel moisture $M$): $\dfrac{M[584+c_p(T_f-T_a)]}{\text{GCV}}\times100$; $L_4$ (air moisture $\omega$): $\dfrac{\text{AAS}\cdot\omega\cdot c_p(T_f-T_a)}{\text{GCV}}\times100$.
- $L_5$ (CO): $\dfrac{\%\text{CO}\cdot C}{\%\text{CO}+\%\text{CO}_2}\cdot\dfrac{5744}{\text{GCV}}\times100$; $L_6$: casing radiation/convection (0.4 to 1 % utility, 2 to 3 % industrial); $L_7,L_8$: unburned carbon in fly ash and bottom ash.

![[9.3-21-indirect-method-eight-losses.webp|420]]
*Eight losses of the indirect method: dry flue gas, hydrogen, fuel moisture, air moisture, CO, surface, fly ash, and bottom ash. Mallare Deck 2, slide 35.*

## 3. Worked answers

**1. HRT heating surface and rated Bo.hp** Given: $D=1.8,\text{m}$, $L=5.5,\text{m}$, $n=80$, $d_o=0.089,\text{m}$, $t=0.0032,\text{m}$.

- $d_i=0.089-2(0.0032)=0.0826,\text{m}$.
- $A_1=\pi(1.8)(5.5)=31.102,\text{m}^2$; $A_2=\pi(0.0826)(5.5)(80)=114.178,\text{m}^2$.
- $A_3=\pi(1.8)^2/4=2.5447,\text{m}^2$; $A_4=\pi(0.089)^2(80)/4=0.4977,\text{m}^2$.
- $HS=\tfrac{1}{2}(31.102)+114.178+\tfrac{2}{3}(2.5447)-0.4977=\boxed{130.93,\text{m}^2}$.
- $\text{Rated Bo.hp}=130.93/1.1=\boxed{119.0,\text{hp}}$.

**2. Rating and equivalent evaporation (Sample Problem 1)** Given: water-tube $HS=153.4,\text{m}^2$, $\dot m_s=6800,\text{kg/h}$, steam $1.75,\text{MPa},250,^\circ\text{C}$, feedwater $138,^\circ\text{C}$.

- $h_f(138,^\circ\text{C})=567.75+0.6(589.16-567.75)=580.60,\text{kJ/kg}$ (Table A-4).
- $h_s(1.75,\text{MPa},250,^\circ\text{C})=2919.9+0.75(2911.7-2919.9)=2913.75,\text{kJ/kg}$ (Table A-6).
- (a) $\text{Rated Bo.hp}=153.4/0.91=\boxed{168.57,\text{hp}}$.
- (b) $\text{Developed Bo.hp}=6800(2913.75-580.60)/35{,}322=15{,}865{,}420/35{,}322=\boxed{449.17,\text{hp}}$.
- (c) $\%\text{Rating}=(449.165/168.571)\times100=\boxed{266.45,\%}$.
- (d) $FE=2333.15/2257=1.03374$; $\dot m_e=6800(1.03374)=\boxed{7029.4,\text{kg/h}}$.

**3. Direct efficiency with reheater and blowdown** Given: $\dot m_s=100{,}000,\text{kg/h}$ ($h_s=3450$, $h_f=1000,\text{kJ/kg}$), $\dot m_{rs}=90{,}000,\text{kg/h}$ ($2980$ to $3540,\text{kJ/kg}$), $\dot m_{bo}=2000,\text{kg/h}$ ($h_{bo}=1600,\text{kJ/kg}$), $\dot m_f=12{,}000,\text{kg/h}$, $Q_h=30{,}000,\text{kJ/kg}$.

- $\dot Q_{\text{abs}}=100{,}000(3450-1000)+90{,}000(3540-2980)+2000(1600-1000)=296{,}600{,}000,\text{kJ/h}$.
- $\dot Q_{\text{sup}}=12{,}000(30{,}000)=360{,}000{,}000,\text{kJ/h}$.
- $\eta_b=296{,}600{,}000/360{,}000{,}000=\boxed{82.39,\%}$.

**4. Net boiler efficiency with auxiliaries (ALCO No. 7)** Given: $\dot Q_{\text{ASME}}=24{,}827{,}000,\text{kJ/h}$, auxiliaries $=1.5,\text{MW}$, fuel heat $=30{,}000{,}000,\text{kJ/h}$.[^1]

- $\dot Q_{\text{ASME}}=24{,}827{,}000/3600=6896.4,\text{kW}$; $\dot Q_{\text{fuel}}=30{,}000{,}000/3600=8333.3,\text{kW}$.
- $\eta_{\text{net}}=(6896.4-1500)/8333.3=\boxed{64.76,\%}$.

**5. Coal and air from ultimate analysis (ALCO Nos. 9 and 10, ME Board Apr. 1981)** Given: $C=0.705$, $H=0.045$, $O=0.060$, $S=0.030$; $\dot m_s=175{,}000,\text{kg/h}$, $\eta_b=70,\%$, $FE=1.10$, $30,\%$ excess air, air at $60,^\circ\text{F}$ ($15.6,^\circ\text{C}$) and $14.7,\text{psia}$ ($101.325,\text{kPa}$).[^2]

- $\text{A/F}_{\text{th}}=11.5(0.705)+34.5(0.045-0.060/8)+4.3(0.030)=9.530$; $\text{A/F}_{\text{act}}=9.530(1.30)=12.389,\text{kg/kg}$.
- $Q_h=33{,}820(0.705)+144{,}212(0.0375)+9304(0.030)=29{,}530,\text{kJ/kg}$.
- $\dot m_f=175{,}000(1.10\times2257)/[0.70(29{,}530)]=21{,}018,\text{kg/h}$.
- (a) $\dot m_a=21{,}018(12.389)=260{,}403,\text{kg/h}$; $\dot V_a=260{,}403(0.287)(288.6)/101.325=\boxed{212{,}867,\text{m}^3/\text{h}}$.
- (b) $m_{\text{coal,24h}}=21{,}018(24)/1000=\boxed{504.4,\text{metric tons}}$.

**6. API fuel-oil auxiliary boiler (PIPE Day 7)** Given: $25^\circ\text{API}$ oil at $1.2,\text{t/day}$, $\eta_b=70,\%$, steam $0.80,\text{MPa},x=0.98$ ($h_f=721$, $h_{fg}=2048,\text{kJ/kg}$), feedwater $43,^\circ\text{C}$.

- $h_s=721+0.98(2048)=2728.04,\text{kJ/kg}$; $h_{fw}=4.187(43)=180.04,\text{kJ/kg}$.
- $Q_h=41{,}130+139.6(25)=44{,}620,\text{kJ/kg}$; $\dot m_f=1.2(1000)/24=50.0,\text{kg/h}$.
- (a) $\dot m_s=0.70(50.0)(44{,}620)/(2728.04-180.04)=\boxed{612.9,\text{kg/h}}$.
- (b) $\text{Developed Bo.hp}=0.70(50.0)(44{,}620)/35{,}322=\boxed{44.21,\text{hp}}$.

## 4. Traps

1. **Rated vs. developed Bo.hp:** Rated comes from heating surface ($HS/0.91$ water-tube, $HS/1.1$ fire-tube); developed comes from steam heat divided by $35{,}322,\text{kJ/h}$. Percent rating above 100 % (often 150 to 300 %) is normal.
2. **Swapping 0.91 and 1.1:** Fire-tube boilers need more area per horsepower ($1.1,\text{m}^2/\text{hp}$) than water-tube ($0.91,\text{m}^2/\text{hp}$).
3. **HRT tube ID vs. OD:** Tube heating surface uses inside diameter $d_i$; rear-head hole subtraction uses outside diameter $d_o$.
4. **Wrong feedwater enthalpy:** Take $h_f$ at feedwater temperature, not saturated liquid at boiler pressure.
5. **Omitting reheat or blowdown:** Both belong in the numerator of $\eta_b$ when given; with blowdown, feedwater flow is $\dot m_s+\dot m_{bo}$.
6. **Unit mismatches:** Convert auxiliary MW to kJ/h ($1,\text{MW}=3{,}600{,}000,\text{kJ/h}$) or heat to kW before subtracting. Watch metric tons (1000 kg) vs. short tons (2000 lb), and $1,\text{kgf/cm}^2=98.07,\text{kPa}$.
7. **HHV vs. LHV:** Philippine board and ASME boiler efficiency always divide by higher heating value ($Q_h$).
8. **Moisture latent heat in indirect losses:** $L_2$ and $L_3$ use $584,\text{kcal/kg}$ ($\approx2445,\text{kJ/kg}$, ambient reference), not $2257,\text{kJ/kg}$ at $100,^\circ\text{C}$. Dry flue gas $L_1$ is the largest loss (5 to 15 %).
9. **Fractions vs. percent in Dulong and air formulas:** $11.5C+34.5(H-O/8)+4.3S$ and Dulong's $Q_h$ take mass fractions (0.705, not 70.5). ALCO uses the 23.2 % $\text{O}_2$ set (11.5, 34.5, 4.3); some texts use 23.0 % $\text{O}_2$ (11.6, 34.8, 4.35).
10. **Printed stem errors in ALCO:** No. 7 prints 30,000 kJ/h (30,000,000 intended), No. 13 prints 5 % efficiency (65 % used), and No. 9 omits the 30 % excess air used in its solution.

[^1]: ALCO Boilers No. 7 prints 30,000 kJ/h for fuel heat; the solution uses 30,000,000 kJ/h.

[^2]: ALCO Boilers No. 9 omits excess air in the stem; the printed solution applies 30 % excess air.
