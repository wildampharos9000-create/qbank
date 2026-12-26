---
type: drill-set
generated: drill_to_md
drill: comb-fuels-and-their-properties
area: Power and Industrial Plant Engineering (PIPE)
subject: Combustion Engineering
semester: 3rd Year - 2nd Semester
topic: "Fuels and Their Properties"
companion: "[[Fuels and Their Properties - Reviewer]]"
tags:
  - drill
---
# Fuels and Their Properties - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fuels and Their Properties - Reviewer]].

## Formulas from memory

> [!question]- FPF1. Proximate analysis mass balance and fixed carbon by difference
> $$M + VM + FC + A = 100\%, \qquad FC = 100 - (M + VM + A)$$ with all four components in percent by mass.

> [!question]- FPF2. Converting an as-received coal component or heating value to dry basis and dry ash-free (daf) basis
> $$x_{\text{dry}} = \frac{x_{\text{ar}}}{1 - M}, \qquad x_{\text{daf}} = \frac{x_{\text{ar}}}{1 - M - A}$$ with $M$ and $A$ as mass fractions on the as-received basis.

> [!question]- FPF3. Fuel ratio of coal
> $$\text{Fuel ratio} = \frac{FC}{VM}$$ dimensionless; it has the same value on as-received, dry, and daf bases and rises with coal rank.

> [!question]- FPF4. API gravity in terms of $SG_{15.6}$, and inverted for $SG_{15.6}$
> $$^{\circ}\text{API} = \frac{141.5}{SG_{15.6}} - 131.5, \qquad SG_{15.6} = \frac{141.5}{131.5 + {}^{\circ}\text{API}}$$ evaluated at the standard temperature of $15.6^{\circ}\text{C}$ ($60^{\circ}\text{F}$).

> [!question]- FPF5. Baumé gravity for liquids lighter than water in terms of $SG_{15.6}$, and inverted
> $$^{\circ}\text{B\'{e}} = \frac{140}{SG_{15.6}} - 130, \qquad SG_{15.6} = \frac{140}{130 + {}^{\circ}\text{B\'{e}}}$$ (for liquids heavier than water, $^{\circ}\text{B\'{e}} = 145 - 145/SG$).

> [!question]- FPF6. Temperature correction for liquid fuel specific gravity from $15.6^{\circ}\text{C}$ ($60^{\circ}\text{F}$) to temperature $t$
> $$SG_t = SG_{15.6}[1 - 0.00072(t - 15.6)]$$ for $t$ in $^{\circ}\text{C}$, or $SG_t = SG_{60}[1 - 0.0004(t - 60)]$ for $t$ in $^{\circ}\text{F}$.

> [!question]- FPF7. Specific gravity of a gaseous fuel relative to air
> $$SG_{\text{gas}} = \frac{\rho_{\text{gas}}}{\rho_{\text{air}}} = \frac{M_{\text{gas}}}{28.97}$$ dimensionless, at the same temperature and pressure.

> [!question]- FPF8. Lower heating value ($Q_L$) from higher heating value ($Q_h$), hydrogen fraction $H$, and moisture fraction $M$
> $$Q_L = Q_h - 2442(9H + M)$$ in kJ/kg, with $H$ and $M$ as mass fractions and $h_{fg} = 2442\text{ kJ/kg}$ at $25^{\circ}\text{C}$.

> [!question]- FPF9. Dulong's formula for the higher heating value of solid fuels from ultimate analysis
> $$Q_h = 33{,}820\,C + 144{,}212\left(H - \frac{O}{8}\right) + 9{,}304\,S$$ in kJ/kg, with $C, H, O, S$ as mass fractions.

> [!question]- FPF10. ASME and Bureau of Standards formulas for higher heating value of petroleum oils
> ASME: $$Q_h = 41{,}130 + 139.6({}^{\circ}\text{API})$$ Bureau of Standards: $$Q_h = 51{,}716 - 8{,}793.8(SG)^2$$ both in kJ/kg using $^{\circ}\text{API}$ and $SG$ at $15.6^{\circ}\text{C}$.

> [!question]- FPF11. Hydrogen percentage of petroleum fuel oil from $SG$, and the Diesel Index formula
> $$H = 26 - 15\,SG\ (\%), \qquad \text{DI} = \frac{({}^{\circ}\text{API})(\text{aniline point in }^{\circ}\text{F})}{100}$$

> [!question]- FPF12. Higher heating value from a bomb calorimeter and from a continuous gas calorimeter
> Bomb calorimeter: $$Q_h = \frac{(m_w + E)c_w\Delta T}{m_{\text{sample}}}$$ (kJ/kg). Gas calorimeter: $$Q_h = \frac{m_w c_w(t_2 - t_1)}{V_{\text{gas}}}$$ (kJ/m$^3$), where $E$ is the water equivalent of the bomb apparatus.


## Problems with fresh numbers

### FPP1

A bituminous coal has an as-received proximate analysis of moisture 17.0 %, volatile matter 32.0 %, fixed carbon 40.5 %, and ash 10.5 %. Its higher heating value as received is 29500 kJ/kg.

> [!question]- Part 1. Find the fixed carbon on the dry basis ($FC_{\text{dry}}$) and on the dry, ash-free basis ($FC_{\text{daf}}$), both in %.
> **Hint**
>
> $FC_{\text{dry}} = FC / (1 - M)$ and $FC_{\text{daf}} = FC / (1 - M - A)$ with $M, A$ as fractions.
>
> **Work**
>
> $1 - M = 1 - 0.170$, so $FC_{\text{dry}} = 40.5 / (1 - 0.170) = 48.80\%$. Also $1 - M - A = 1 - 0.170 - 0.105$, giving $FC_{\text{daf}} = 55.86\%$.
>
> **Answer:** $FC_dry = 48.80$ %; $FC_daf = 55.86$ %

> [!question]- Part 2. Find the fuel ratio ($FC/VM$) and the higher heating value on the dry, ash-free basis ($Q_{h,\text{daf}}$) in kJ/kg.
> **Hint**
>
> Fuel ratio $= FC / VM$; $Q_{h,\text{daf}} = Q_{h,\text{ar}} / (1 - M - A)$.
>
> **Work**
>
> $FC/VM = 40.5 / 32.0 = 1.27$; $Q_{h,\text{daf}} = 29500 / (1 - 0.170 - 0.105) = 40,690\text{ kJ/kg}$.
>
> **Answer:** $FC/VM = 1.266$; $Q_h,daf = 40,690$ kJ/kg

### FPP2

A diesel power plant burns a fuel oil of 27 °API. The fuel meter reads 1200 L/h at a fuel temperature of 36 °C. Use $CF = 1 - 0.00072(t - 15.6)$.

> [!question]- Part 1. Find the specific gravity at 15.6 °C ($SG_{15.6}$) and at 36 °C ($SG_t$).
> **Hint**
>
> $SG_{15.6} = 141.5 / (131.5 + {}^{\circ}\text{API})$ and $SG_t = SG_{15.6}\,CF$.
>
> **Work**
>
> $SG_{15.6} = 141.5 / (131.5 + 27) = 0.8927$; $CF = 1 - 0.00072(36 - 15.6) = 0.98531$; $SG_t = (0.8927)(0.98531) = 0.8796$.
>
> **Answer:** $SG_15.6 = 0.8927$; $SG_t = 0.8796$

> [!question]- Part 2. Find the mass flow rate of fuel in kg/h.
> **Hint**
>
> $\dot m_f = \rho_t \dot V = (SG_t \text{ kg/L})(\dot V \text{ L/h})$.
>
> **Work**
>
> $\dot m_f = (0.8796\text{ kg/L})(1200\text{ L/h}) = 1,055.6\text{ kg/h}$.
>
> **Answer:** $m_f = 1,055.6$ kg/h

### FPP3

A light fuel oil has a Baumé gravity of 21 °Bé at 15.6 °C.

> [!question]- Part 1. Find its specific gravity ($SG_{15.6}$) and its API gravity (°API).
> **Hint**
>
> $SG_{15.6} = 140 / (130 + {}^{\circ}\text{B\'{e}})$ and $^{\circ}\text{API} = 141.5 / SG_{15.6} - 131.5$.
>
> **Work**
>
> $SG_{15.6} = 140 / (130 + 21) = 0.9272$; $^{\circ}\text{API} = 141.5 / 0.9272 - 131.5 = 21.12$.
>
> **Answer:** $SG_15.6 = 0.9272$; $°API = 21.12$ °API

### FPP4

A 1.00 g sample of coal is burned in a bomb calorimeter. The bucket holds 2.6 kg of water and the water equivalent of the apparatus is 0.45 kg. The water temperature rises by 3.56 °C. Take $c_w = 4.187$ kJ/(kg·K) and neglect acid and fuse corrections.

> [!question]- Part 1. Find the higher heating value ($Q_h$) of the coal in kJ/kg.
> **Hint**
>
> $Q_h = (m_w + E)c_w\Delta T / m_{\text{sample}}$, with $m_{\text{sample}}$ in kg.
>
> **Work**
>
> $Q = (2.6 + 0.45)(4.187)(3.56) = 45.462\text{ kJ}$; $Q_h = 45.462 / 0.00100 = 45,462\text{ kJ/kg}$.
>
> **Answer:** $Q_h = 45,462$ kJ/kg

### FPP5

A coal has the as-fired ultimate analysis: C = 71.0 %, H = 3.7 %, O = 4.2 %, S = 0.6 %, and moisture M = 7.0 % (with the balance being nitrogen and ash).

> [!question]- Part 1. Estimate the higher heating value ($Q_h$) in kJ/kg using Dulong's formula.
> **Hint**
>
> $Q_h = 33{,}820C + 144{,}212(H - O/8) + 9{,}304S$ with mass fractions.
>
> **Work**
>
> $H - O/8 = 0.0370 - 0.0420/8 = 0.03175$; $Q_h = 33{,}820(0.7100) + 144{,}212(0.03175) + 9{,}304(0.0060) = 28,646.8\text{ kJ/kg}$.
>
> **Answer:** $Q_h = 28,646.8$ kJ/kg

> [!question]- Part 2. Find the lower heating value ($Q_L$) in kJ/kg from this Dulong HHV (take $h_{fg} = 2442$ kJ/kg).
> **Hint**
>
> $Q_L = Q_h - 2442(9H + M)$ with $H$ and $M$ as mass fractions.
>
> **Work**
>
> $m_w = 9(0.0370) + 0.0700 = 0.4030\text{ kg/kg}$; $Q_L = 28,646.8 - 2442(0.4030) = 27,662.6\text{ kJ/kg}$.
>
> **Answer:** $Q_L = 27,662.6$ kJ/kg

### FPP6

A 33 °API petroleum fuel oil is burned in a plant at a mass flow rate of 1300 kg/h.

> [!question]- Part 1. Find the higher heating value by the ASME formula ($Q_{h,\text{ASME}}$) and by the Bureau of Standards formula ($Q_{h,\text{BoS}}$), in kJ/kg.
> **Hint**
>
> ASME: $41{,}130 + 139.6({}^{\circ}\text{API})$; Bureau of Standards: $51{,}716 - 8{,}793.8\,SG_{15.6}^2$.
>
> **Work**
>
> $SG_{15.6} = 141.5/(131.5 + 33) = 0.86018$; $Q_{h,\text{ASME}} = 41{,}130 + 139.6(33) = 45,736.8\text{ kJ/kg}$; $Q_{h,\text{BoS}} = 51{,}716 - 8{,}793.8(0.86018)^2 = 45,209.3\text{ kJ/kg}$.
>
> **Answer:** $Q_h (ASME) = 45,736.8$ kJ/kg; $Q_h (BoS) = 45,209.3$ kJ/kg

> [!question]- Part 2. Estimate the hydrogen content ($H$ in %), the lower heating value ($Q_L$ in kJ/kg, using the ASME HHV), and the heat supplied ($Q_A$ in kW, on the ASME HHV).
> **Hint**
>
> $H = 26 - 15\,SG_{15.6}$ (%); $Q_L = Q_h - 2442(9H/100)$; $Q_A = \dot m_f Q_h / 3600$.
>
> **Work**
>
> $H = 26 - 15(0.86018) = 13.10\%$; $Q_L = 45,736.8 - 2442(9)(13.10/100) = 42,858.3\text{ kJ/kg}$; $Q_A = (1300)(45,736.8)/3600 = 16,516\text{ kW}$.
>
> **Answer:** $H = 13.10$ %; $Q_L = 42,858.3$ kJ/kg; $Q_A = 16,516$ kW

### FPP7

A natural gas has the volumetric analysis: 78 % $\text{CH}_4$ ($M = 16.043$, $Q_h = 55{,}530$ kJ/kg), 18 % $\text{C}_2\text{H}_6$ ($M = 30.070$, $Q_h = 51{,}900$ kJ/kg), and 4 % $\text{C}_3\text{H}_8$ ($M = 44.097$, $Q_h = 50{,}330$ kJ/kg). Evaluate properties at 25 °C and 1 atm ($R_u = 8.314$ kJ/(kmol·K), $M_{\text{air}} = 28.97$ kg/kmol).

> [!question]- Part 1. Find the molar mass of the mixture ($M_{\text{mix}}$ in kg/kmol) and its specific gravity relative to air ($SG_{\text{gas}}$).
> **Hint**
>
> $M_{\text{mix}} = \sum y_i M_i$ and $SG_{\text{gas}} = M_{\text{mix}} / 28.97$.
>
> **Work**
>
> $M_{\text{mix}} = (0.78)(16.043) + (0.18)(30.070) + (0.04)(44.097) = 19.690\text{ kg/kmol}$; $SG_{\text{gas}} = 19.690 / 28.97 = 0.680$.
>
> **Answer:** $M_mix = 19.690$ kg/kmol; $SG_gas = 0.6797$

> [!question]- Part 2. Find the higher heating value per kg ($Q_h$ in kJ/kg) and per $\text{m}^3$ at 25 °C and 1 atm ($Q_{h,v}$ in kJ/$\text{m}^3$).
> **Hint**
>
> $\bar Q_h = \sum y_i M_i Q_{h,i}$; $Q_h = \bar Q_h / M_{\text{mix}}$; $Q_{h,v} = \bar Q_h / \bar v$ with $\bar v = R_u T / P$.
>
> **Work**
>
> $\bar Q_h = 1,064,567\text{ kJ/kmol}$; $Q_h = 1,064,567 / 19.690 = 54,066\text{ kJ/kg}$; $\bar v = (8.314)(298.15)/101.325 = 24.464\text{ m}^3/\text{kmol}$, so $Q_{h,v} = 43,516\text{ kJ/m}^3$.
>
> **Answer:** $Q_h (mass) = 54,066$ kJ/kg; $Q_h (vol) = 43,516$ kJ/m^3


## Terms

> [!question]- FPT1. Fuel and combustion (definitions, and the three combustible elements)
> A fuel is any natural or artificial substance that releases heat energy upon combustion. Combustion is rapid oxidation of combustible materials with oxygen to produce a flame and heat; the three combustible elements are carbon, hydrogen, and sulfur.

> [!question]- FPT2. Primary (natural) fuels vs. secondary (manufactured) fuels
> Primary fuels occur in nature (wood, peat, lignite, coal, crude petroleum, natural gas). Secondary fuels are prepared or manufactured from them (coke, charcoal, briquettes, gasoline, diesel, fuel oils, LPG, producer gas, water gas, coal gas, biogas).

> [!question]- FPT3. Coalification and coal rank sequence
> Coalification is the geological alteration of plant matter by heat and pressure over millions of years. Increasing rank order: peat, lignite, sub-bituminous coal, bituminous coal, and anthracite.

> [!question]- FPT4. Proximate analysis vs. ultimate analysis of coal
> Proximate analysis reports mass percentages of moisture, volatile matter, fixed carbon (by difference), and ash, used for buying coal and judging burning behavior. Ultimate analysis reports C, H, O, N, S, ash, and moisture, used for combustion air, flue gas, and heating value calculations.

> [!question]- FPT5. Caking, coking, and Hardgrove grindability index (HGI)
> Caking is a coal's tendency to soften and fuse when heated; coking is forming hard, porous coke when heated without air. HGI measures ease of pulverizing coal (higher HGI means easier grinding and lower mill power).

> [!question]- FPT6. Ash fusion temperatures, weathering (slacking), and spontaneous combustion
> Ash fusion temperatures track when ash deforms and melts (low-fusing ash forms clinker and slag). Weathering is coal breaking up in air and moisture; spontaneous combustion is self-heating by slow oxidation in storage piles.

> [!question]- FPT7. Main petroleum hydrocarbon families and their general formulas
> Paraffins ($\text{C}_n\text{H}_{2n+2}$, saturated chain), olefins ($\text{C}_n\text{H}_{2n}$, unsaturated chain), diolefins ($\text{C}_n\text{H}_{2n-2}$, two double bonds), naphthenes ($\text{C}_n\text{H}_{2n}$, saturated ring), aromatics ($\text{C}_n\text{H}_{2n-6}$, benzene ring), and acetylenes ($\text{C}_n\text{H}_{2n-2}$, triple bond).

> [!question]- FPT8. ASTM D396 burner fuel oil grades (No. 1 through No. 6)
> No. 1 is a kerosene-type distillate; No. 2 is a diesel-like distillate; No. 4 is a light residual or blend; No. 5 is light/heavy residual; No. 6 (Bunker C) is heavy residual fuel oil requiring preheating for pumping and atomization.

> [!question]- FPT9. Flash point, fire point, pour point, and cloud point of fuel oil
> Flash point is the lowest temperature where vapor ignites momentarily; fire point is higher and sustains burning for at least 5 seconds. Pour point is the lowest temperature at which oil still flows; cloud point is where wax crystals first appear as a haze.

> [!question]- FPT10. Cetane number, octane number, and aniline point
> Cetane number rates diesel ignition quality (n-cetane = 100, alpha-methylnaphthalene = 0). Octane number rates gasoline anti-knock quality (isooctane = 100, n-heptane = 0). Aniline point is the lowest temperature at which equal volumes of aniline and oil are completely miscible.


## Theory check

> [!question]- FPC1. Why is sulfur kept as low as possible in power plant fuels even though it is a combustible element?
> Sulfur contributes very little heat (about 9,304 kJ/kg) and burns to $\text{SO}_2$, which is an air pollutant and causes low-temperature acid corrosion on economizers, air heaters, and stacks.

> [!question]- FPC2. How do fixed carbon, moisture, volatile matter, oxygen content, and heating value change as coal rank increases from peat to anthracite?
> Fixed carbon rises while moisture, volatile matter, and oxygen fall. Heating value rises from peat through bituminous and semi-anthracite; low-rank coals ignite easily with a long flame, while anthracite is hard to ignite and burns with a short smokeless flame.

> [!question]- FPC3. Why must you separate the metering/burning temperature from the $15.6^{\circ}\text{C}$ ($60^{\circ}\text{F}$) reference temperature in fuel oil problems?
> Oil expands when heated, so volume-to-mass conversion requires the density at the actual metering or burning temperature ($SG_t$), whereas API gravity and the ASME or Bureau of Standards heating-value formulas are always defined at $15.6^{\circ}\text{C}$.

> [!question]- FPC4. Why are cetane number and octane number opposite qualities, and how do straight-chain paraffins compare with aromatics?
> Diesel engines need rapid self-ignition after injection (high cetane, favored by straight-chain paraffins), while spark-ignition engines need resistance to premature self-ignition/knock (high octane, favored by branched paraffins and aromatics). A good diesel fuel is therefore a poor gasoline, and vice versa.

> [!question]- FPC5. Why do LPG storage rooms require floor-level ventilation while natural gas leaks disperse upward?
> Natural gas is mostly methane ($SG \approx 0.55$ to $0.64$), which is lighter than air and rises. LPG is propane and butane ($SG \approx 1.52$ to $2.01$), which is heavier than air and settles into pits, basements, and bilges where it can form an explosive mixture.

> [!question]- FPC6. Why is the gap between HHV and LHV about 10 % for methane but only about 3.5 % for a typical bituminous coal?
> The gap equals the latent heat of the water formed from hydrogen plus fuel moisture, $2442(9H + M)$. Methane is 25 % hydrogen by mass (forming 2.25 kg water per kg fuel), whereas bituminous coal has around 4 to 5 % hydrogen and low moisture.

> [!question]- FPC7. Why do steam boiler plants usually charge fuel heat input on the HHV basis while diesel engines and gas turbines often quote efficiency on the LHV basis?
> In steam boiler standards and board problems, fuel is charged at HHV and the uncondensed stack vapor latent heat is accounted for as a separate boiler loss. Engine and gas turbine makers quote LHV efficiency because exhaust water cannot be usefully condensed, which yields a higher numerical efficiency for the same plant.

> [!question]- FPC8. Why does Dulong's formula subtract $O/8$ from $H$, and why is it less reliable for lignite or wood?
> Dulong assumes fuel oxygen is already combined with hydrogen as water (8 kg O per 1 kg H), leaving only $H - O/8$ as available hydrogen. Because it also neglects chemical bond energies, the assumption becomes inaccurate for high-oxygen fuels like lignite and wood.
