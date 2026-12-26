---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Combustion Engineering
topic: "Fuels & their properties"
drill: comb-fuels-and-their-properties
board-subject: PIPE
tags:
  - combustion-engineering
  - fuels-and-their-properties
  - reviewer
---

# Fuels and Their Properties - Reviewer

> [!abstract] What this lesson asks for
> - Classify fuels by physical state and origin, and compare solid, liquid, and gaseous fuels for plant use.
> - Order coal ranks from peat to anthracite and convert proximate and ultimate analyses between bases.
> - Identify hydrocarbon families, ASTM fuel oil grades, and standard tests (flash, fire, pour, cloud, viscosity, cetane, octane, diesel index).
> - Convert between $SG$, °API, and °Bé, and apply the temperature correction for metered volumes.
> - Compute HHV and LHV from calorimetry, Dulong, ASME, Bureau of Standards, hydrocarbon formulas, and gas mixtures.

Full treatment, derivations, and every worked step: [[Fuels and Their Properties]].

## 1. Terms

- **Fuel**: Any substance that releases heat energy upon combustion. Only carbon, hydrogen, and sulfur produce useful heat; sulfur is kept low because it forms corrosive SO₂.
- **Combustion**: Rapid oxidation of combustible elements with oxygen, fast enough to produce a flame and large heat release.
- **Primary vs. secondary fuels**: Primary fuels occur in nature (wood, coal, crude petroleum, natural gas); secondary fuels are prepared from them (coke, charcoal, gasoline, diesel, LPG, producer gas, water gas, biogas).
- **Coalification and rank**: Geological alteration of plant matter that lowers moisture, oxygen, and volatile matter while raising fixed carbon. Increasing rank: peat, lignite, sub-bituminous, bituminous, anthracite.
- **Proximate analysis**: Mass percentages of moisture ($M$), volatile matter ($VM$), fixed carbon ($FC$, by difference), and ash ($A$). Used to buy coal and judge burning behavior.
- **Ultimate analysis**: Mass percentages of C, H, O, N, S, ash, and moisture. Used to compute combustion air, flue gas, and heating value.
- **Reporting bases**: As received (total moisture), air-dried (inherent moisture), dry (no moisture), dry ash-free or daf ($VM$ and $FC$ only), and dry mineral-matter-free or dmmf (ASTM D388 rank classification).
- **Coal properties**: Caking (softens and fuses on heating), coking (forms porous coke without air), grindability (Hardgrove index HGI; higher is easier to grind), ash fusion (clinker/slag tendency), weathering (breaks up in air), and spontaneous combustion (self-heating in storage).

![[9.2-09-coal-storage-yard.webp|420]]
*Coal storage yard with reclaiming equipment. Open piles are compacted and rotated to limit weathering and spontaneous heating. Reading pack §3.1.*

- **Hydrocarbon families**: Paraffins ($\text{C}_n\text{H}_{2n+2}$, saturated chain), olefins ($\text{C}_n\text{H}_{2n}$, unsaturated chain; gum formers), diolefins ($\text{C}_n\text{H}_{2n-2}$), naphthenes ($\text{C}_n\text{H}_{2n}$, saturated ring), aromatics ($\text{C}_n\text{H}_{2n-6}$, benzene ring; high octane, smoky flame), and acetylenes ($\text{C}_n\text{H}_{2n-2}$, triple bond).
- **Fuel oil grades (ASTM D396)**: No. 1 (kerosene-type distillate), No. 2 (diesel-like distillate), No. 4 (light residual blend), No. 5 (residual), and No. 6 (Bunker C, heavy residual requiring preheat).

![[5.1-01-crude-oil-fractional-distillation.png|420]]
*Fractional distillation column separating crude oil by boiling range into refinery gas, gasoline, kerosene, diesel, heavy gas oil, and residual stock. Reading pack §4.1.*

- **Flash and fire points**: Flash point is the lowest temperature where vapor ignites momentarily; fire point is higher and sustains burning for at least 5 seconds.
- **Pour and cloud points**: Pour point is the lowest temperature where oil still flows; cloud point is where wax crystals first appear.
- **Viscosity**: Resistance to flow (centistokes, SUS for light oils, SFS for heavy oils). Governs pumping power and atomization.
- **Cetane and octane numbers**: Cetane rates diesel ignition quality (n-cetane = 100, alpha-methylnaphthalene = 0); octane rates gasoline knock resistance (isooctane = 100, n-heptane = 0). The two run opposite.
- **Aniline point and diesel index**: Aniline point is the lowest temperature where equal volumes of aniline and oil mix; diesel index estimates ignition quality without an engine test.
- **Gaseous fuels**: Natural gas (mostly CH₄, lighter than air), LPG (propane/butane, heavier than air, collects low), producer gas (4 to 6 MJ/m³), water gas (10 to 12 MJ/m³), coal gas (18 to 22 MJ/m³), blast furnace gas (3 to 4 MJ/m³), and biogas (20 to 25 MJ/m³).
- **HHV and LHV**: Higher heating value ($Q_h$) assumes combustion water condenses to liquid; lower heating value ($Q_L$) assumes it leaves as vapor.

## 2. Formulas

**Solid fuels and basis conversion** ($M, A$ as mass fractions, as received):

$$M+VM+FC+A=100,\%, \qquad C+H+O+N+S+A+M=100,\%$$

$$x_{\text{dry}}=\frac{x_{\text{ar}}}{1-M}, \qquad x_{\text{daf}}=\frac{x_{\text{ar}}}{1-M-A}, \qquad \text{Fuel ratio}=\frac{FC}{VM}$$

**Gravity and temperature correction** (reference 15.6 °C / 60 °F; $\rho_{\text{water}}=1000\ \text{kg/m}^3$, $M_{\text{air}}=28.97\ \text{kg/kmol}$):

$$SG_{\text{fluid}}=\frac{\rho_{\text{fluid}}}{\rho_{\text{water}}}, \qquad SG_{\text{gas}}=\frac{M_{\text{gas}}}{28.97}$$

$$^\circ\text{API}=\frac{141.5}{SG_{15.6}}-131.5, \qquad ^\circ\text{Bé}=\frac{140}{SG_{15.6}}-130 \quad (\text{lighter than water})$$

$$SG_t=SG_{15.6}[1-0.00072(t-15.6)] \quad (t\text{ in }^\circ\text{C})$$

In °F, $CF=1-0.0004(t-60)$. ALCO uses $0.0007$ per °C. Diesel index: $\text{DI}=(^\circ\text{API})(\text{aniline point in }^\circ\text{F})/100$.

**Calorimetry** ($E$ = water equivalent, kg; $c_w=4.187\ \text{kJ/kg}\cdot\text{K}$; $h_{fg}=2442\ \text{kJ/kg}$ at 25 °C):

$$Q_h=\frac{(m_w+E)c_w\Delta T}{m_{\text{sample}}} \quad (\text{bomb, kJ/kg})$$

$$Q_h=\frac{m_w c_w(t_2-t_1)}{V_{\text{gas}}}, \qquad Q_L=Q_h-\frac{m_{\text{cond}}h_{fg}}{V_{\text{gas}}} \quad (\text{gas, kJ/m}^3)$$

![[5.1-03-bomb-calorimeter.png|420]]
*Oxygen bomb calorimeter. Constant-volume combustion condenses the water formed, so the test measures HHV. Reading pack §6.2.*

**Heating values** (board-fixed constants; $C, H, O, S, M$ as mass fractions):

$$Q_L=Q_h-2442(9H+M) \quad (\text{kJ/kg})$$

$$Q_h=33{,}820C+144{,}212\left(H-\frac{O}{8}\right)+9{,}304S \quad (\text{Dulong, kJ/kg})$$

$$Q_h=41{,}130+139.6(^\circ\text{API}) \quad (\text{ASME, kJ/kg})$$

$$Q_h=51{,}716-8{,}793.8(SG_{15.6})^2 \quad (\text{Bureau of Standards, kJ/kg})$$

Fuel oil hydrogen: $H=26-15SG_{15.6}$ (%), so $Q_L=Q_h-9(H/100)(2442)$ kJ/kg. Pure hydrocarbon $\text{C}_n\text{H}_m$: $Q_h=13{,}500C+60{,}890H$ (Btu/lb), $C=12n/(12n+m)$, $H=m/(12n+m)$.

![[5.1-02-heating-value-vs-api-gravity.png|420]]
*ASME and Bureau of Standards HHV correlations and LHV vs. API gravity and $SG$ at 15.6 °C. The two HHV curves cross near 23 °API. Reading pack §6.4.*

**Gas mixtures** ($\bar{v}=R_uT/P$; $R_u=8.314\ \text{kJ/kmol}\cdot\text{K}$; $24.46\ \text{m}^3/\text{kmol}$ at 25 °C, 1 atm):

$$\bar{Q}_{\text{mix}}=\sum y_i M_i Q_i, \qquad Q_{\text{mix}}=\frac{\bar{Q}_{\text{mix}}}{M_{\text{mix}}}\ \text{kJ/kg}, \qquad Q_{\text{mix}}=\frac{\bar{Q}_{\text{mix}}}{\bar{v}}\ \text{kJ/m}^3$$

**Conversions**: $1\ \text{Btu/lb}=2.326\ \text{kJ/kg}=0.5556\ \text{kcal/kg}$; $1\ \text{kcal/kg}=4.1868\ \text{kJ/kg}$; $1\ \text{Btu/ft}^3=37.26\ \text{kJ/m}^3$; $1\ \text{US gal}=3.785\ \text{L}$; $1\ \text{lb}=0.4536\ \text{kg}$.

## 3. Worked answers

**1. Coal basis conversion (WE1)** Given: ar $M=8.0\%$, $VM=32.5\%$, $FC=48.3\%$, $A=11.2\%$, $Q_{h,\text{ar}}=26{,}000\ \text{kJ/kg}$. Dry ($1-M=0.920$): $VM=35.33\%$, $FC=52.50\%$, $A=12.17\%$. Daf ($1-M-A=0.808$): $VM=40.22\%$, $FC=59.78\%$. Fuel ratio: $48.3/32.5=\boxed{1.49}$. $Q_{h,\text{dry}}=26{,}000/0.920=\boxed{28{,}261\ \text{kJ/kg}}$; $Q_{h,\text{daf}}=26{,}000/0.808=\boxed{32{,}178\ \text{kJ/kg}}$.

**2. Fuel oil density and mass flow (WE2)** Given: 28 °API, $\dot{V}=1500\ \text{L/h}$ at 32 °C. $SG_{15.6}=141.5/(131.5+28)=\boxed{0.8871}$. $CF=1-0.00072(32-15.6)=0.98819$. $SG_{32}=(0.8871)(0.98819)=\boxed{0.8767}$; $\rho_{32}=876.7\ \text{kg/m}^3$. $\dot{m}_f=(876.7)(1.500)=\boxed{1315.0\ \text{kg/h}}$.

**3. Bomb calorimeter (WE4)** Given: $m_{\text{sample}}=1.05\ \text{g}$, $m_w=2.0\ \text{kg}$, $E=0.45\ \text{kg}$, $\Delta T=3.12\ ^\circ\text{C}$. $Q=(2.0+0.45)(4.187)(3.12)=32.005\ \text{kJ}$. $Q_h=32.005/0.00105=\boxed{30{,}481\ \text{kJ/kg}}$.

**4. Dulong HHV and LHV (WE5)** Given: C 76.4%, H 4.5%, O 2.6%, N 1.3%, S 1.4%, A 10.1%, M 3.7%; measured $Q_h=31{,}199\ \text{kJ/kg}$. $H-O/8=0.045-0.026/8=0.04175$. $Q_h=33{,}820(0.764)+144{,}212(0.04175)+9{,}304(0.014)=\boxed{31{,}990\ \text{kJ/kg}}$ (+2.53%). $m_w=9(0.045)+0.037=0.442\ \text{kg/kg}$. $Q_L\text{ (measured)}=31{,}199-2442(0.442)=\boxed{30{,}120\ \text{kJ/kg}}$.

**5. Fuel oil HHV, LHV, and heat input (WE6)** Given: 28 °API ($SG_{15.6}=0.88715$), $\dot{m}_f=1315.0\ \text{kg/h}$. ASME: $Q_h=41{,}130+139.6(28)=\boxed{45{,}039\ \text{kJ/kg}}$. Bureau of Standards: $Q_h=51{,}716-8{,}793.8(0.88715)^2=\boxed{44{,}795\ \text{kJ/kg}}$. $H=26-15(0.88715)=12.693\%$; $m_w=9(0.12693)=1.1424\ \text{kg/kg}$. $Q_L=45{,}038.8-2442(1.1424)=\boxed{42{,}249\ \text{kJ/kg}}$. $Q_A=(1315.0)(45{,}038.8)/3600=\boxed{16{,}452\ \text{kW}}$.

**6. Natural gas mixture (WE8)** Given: 85% CH₄ ($M=16.043$, $Q_h=55{,}530$, $Q_L=50{,}050$), 12% C₂H₆ ($30.070$, $51{,}900$, $47{,}520$), 3% C₃H₈ ($44.097$, $50{,}330$, $46{,}340$) at 25 °C, 1 atm. $M_{\text{mix}}=0.85(16.043)+0.12(30.070)+0.03(44.097)=18.568\ \text{kg/kmol}$. $\bar{Q}_h=1{,}011{,}096\ \text{kJ/kmol}$; $\bar{Q}_L=915{,}284\ \text{kJ/kmol}$. Per kg: $Q_h=1{,}011{,}096/18.568=\boxed{54{,}454\ \text{kJ/kg}}$; $Q_L=915{,}284/18.568=\boxed{49{,}294\ \text{kJ/kg}}$. $\bar{v}=(8.314)(298.15)/101.325=24.464\ \text{m}^3/\text{kmol}$. Per m³: $Q_h=\boxed{41{,}330\ \text{kJ/m}^3}$; $Q_L=\boxed{37{,}413\ \text{kJ/m}^3}$. $SG=18.568/28.97=\boxed{0.641}$.

## 4. Traps

1. **Temperature matching**: Use $SG_{15.6}$ in ASME, Bureau of Standards, and °API formulas. Use $SG_t$ only to convert volume at temperature $t$ into mass. Charge purchase price at purchase temperature, heat input at burning temperature, and tank size at tank temperature.
2. **Higher °API means lighter oil**: Lighter oil has more hydrogen and higher heating value per kg; heavier oil has more heat per litre.
3. **ASME vs. Bureau of Standards sign**: ASME takes °API with `+`; Bureau of Standards takes $(SG_{15.6})^2$ with `-`. *(Agulan L4.0 PS, p. 4 prints `+`; the correct sign is `-`, as in Capote & Mandawe, p. 256.)*
4. **Dulong input units**: $C, H, O, S$ are mass **fractions**, not percentages. Available hydrogen is $H-O/8$.
5. **HHV vs. LHV**: Boiler and board problems charge heat supplied at HHV unless LHV is stated. LHV subtracts $2442(9H+M)$ kJ/kg. Use $H=26-15SG$ for fuel oils only, never solid fuels.[^1]
6. **Basis conversion**: Changing moisture changes every percentage, including ash; only the fuel ratio ($FC/VM$) stays invariant.
7. **Printed unit slip**: $1\ \text{Btu/lb}=2.326\ \text{kJ/kg}$, not 2.236.[^2]
8. **Bomb calorimeter water equivalent**: Omitting $E$ understates $Q_h$ by nearly 20%.
9. **Gas heating value reference state**: Values in kJ/m³ require $T$ and $P$ ($\bar{v}=22.41$ at 0 °C, $23.64$ at 15 °C, $24.46\ \text{m}^3/\text{kmol}$ at 25 °C).
10. **ALCO rounding**: ALCO uses $0.0007$ per °C (vs. $0.00072$) and rounds $SG$ early to 2 or 3 decimals; pick the closest choice.

[^1]: Capote & Mandawe (p. 256) place $H_2=26-15SG$ under "Lower Heating Value of Solid Fuels"; it applies to petroleum fuel oils, not coal.

[^2]: Capote & Mandawe (p. 256) print $1\ \text{Btu/lb}=2.236\ \text{kJ/kg}$.
