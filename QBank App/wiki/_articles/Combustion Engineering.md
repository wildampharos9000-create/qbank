# Combustion Engineering

Combustion is chemistry hired to make heat: fuel and oxygen react, and the engineer's business is choosing the fuel, supplying exactly enough air, and reading the exhaust to see how well the burning went. The course covers the properties and classification of solid, liquid, and gaseous fuels; combustion stoichiometry; heating values; adiabatic flame temperature; flue-gas analysis with the Orsat apparatus; combustion in engines and furnaces; and the emissions that regulation now prices.

The subject built the industrial world and now audits it. Coal fired the first power stations; petroleum's fractions — from gasoline to bunker oil — powered transport; natural gas is the transition fuel of the present grid. The analytical kit is Victorian in the best sense: Dulong's formula estimated coal's heat from its ultimate analysis in the 1840s, and the Orsat apparatus read CO₂, O₂, and CO from flue gas by selective absorption long before electronic analyzers — and both still appear on the board by name.

Combustion questions concentrate in Industrial and Power Plant Engineering (35% of the licensure exam) with fuel-property items spilling into the machine-design subject's materials territory. The style: API-gravity conversions, heating-value estimates, air-fuel ratios from a fuel formula, and excess air from an Orsat reading — chemistry set problems with engineering units.

## Fuels and their properties

> [!summary]
> A fuel is rated by what it is made of (analysis), how dense it is (gravity scales), and how much heat it gives (heating value). Three scales and two formulas cover most questions.

### Fuel classification and types

By phase: **solid** (wood, peat, lignite, sub-bituminous, bituminous, anthracite — the coal rank ladder of rising carbon and falling volatiles), **liquid** (the crude-oil fractions: gasoline, kerosene, diesel, fuel oils No. 1-6, bunker C the heaviest), **gaseous** (natural gas — mostly methane; LPG — propane and butane; producer, coke-oven, and biogas). Two lab descriptions serve solids: **proximate analysis** (moisture, volatile matter, fixed carbon, ash) and **ultimate analysis** (C, H, O, N, S by element) — the second feeds the combustion arithmetic.

### Coal and solid fuels

Rank rises from lignite (~25 MJ/kg, high moisture) through bituminous (the steam-coal standard, ~30 MJ/kg) to anthracite (hard, smokeless, low volatiles). Grading vocabulary: ash-fusion temperature (clinkering), sulfur content (corrosion and SO₂), friability and caking (stoker suitability), and storage against spontaneous heating in the pile. Wood and bagasse — the local boiler fuels — carry heating value roughly halved by their moisture.

### Fuel oil tests and properties

The oil lab's checklist, each test a recall item: **flash point** (Pensky-Martens closed cup — safety), **fire point**, **pour point** (cold handling), **viscosity** (Saybolt seconds — atomization and pumping), **carbon residue** (Conradson — deposit tendency), sulfur, water and sediment (BS&W), and **cetane number** for diesel ignition quality.

### Gravity, density and API/Baumé

Two hydrometer scales encode specific gravity at 15.6°C (60°F):

$${}^\circ API = \frac{141.5}{SG} - 131.5 \qquad\qquad {}^\circ Be = \frac{140}{SG} - 130$$

Lighter oil floats higher numbers: 10°API is water-heavy crude, 30-40°API the working range. The scales invert easily ($SG = \dfrac{141.5}{API + 131.5}$), and density questions finish with $\rho = SG \times 1000\ \text{kg/m}^3$.

### Heating value

**Higher heating value (HHV)** counts the latent heat of the water formed by burning hydrogen; **lower heating value (LHV)** lets it escape as vapor:

$$LHV = HHV - 2442\,(9H + M)\ \ \text{kJ/kg (mass fractions)}$$

Estimates when the calorimeter is absent — **Dulong's formula** from ultimate analysis:

$$HHV = 33{,}820\,C + 144{,}212\left(H - \frac{O}{8}\right) + 9{,}304\,S\ \ \text{kJ/kg}$$

and for petroleum by gravity, the Bureau of Standards form $HHV = 41{,}130 + 139.6 \times {}^\circ API$ kJ/kg. Anchors worth memory: carbon ~33.8 MJ/kg, hydrogen ~144 MJ/kg, methane ~55.5 MJ/kg, typical diesel ~45 MJ/kg.

> [!example] API to heating value
> A fuel oil reads 28°API. Its specific gravity and estimated HHV:
> $$SG = \frac{141.5}{28 + 131.5} = 0.887 \qquad HHV = 41{,}130 + 139.6 \times 28 = 45{,}040\ \text{kJ/kg}$$
> One scale conversion, one linear estimate — a two-line board classic.

## Combustion and flue-gas analysis

> [!summary]
> Stoichiometry books the oxygen a fuel needs; excess air pays insurance on complete burning; the flue gas is the receipt, and the Orsat reads it.

### Combustion chemistry and air requirements

The elemental reactions and their oxygen bills:

$$C + O_2 \to CO_2 \qquad H_2 + \tfrac{1}{2}O_2 \to H_2O \qquad S + O_2 \to SO_2$$

Air is 23.2% oxygen by mass (21% by volume), so the **theoretical air** for a fuel of mass fractions C, H, O, S:

$$m_{air} = 11.5\,C + 34.5\left(H - \frac{O}{8}\right) + 4.3\,S \ \ \text{kg air/kg fuel}$$

— the O/8 term crediting the fuel's own oxygen. For hydrocarbons as a molecule, balance $C_xH_y + \left(x + \frac{y}{4}\right)O_2$ and multiply by $\dfrac{100}{21}$ for air by volume. Methane's answer — 17.2 kg air per kg fuel — is the calibration point to remember.

> [!example] Air-fuel ratio of octane
> For $C_8H_{18}$: oxygen needed $= 8 + \frac{18}{4} = 12.5$ mol per mol fuel.
> $$AF = \frac{12.5 \times \frac{100}{21} \times 28.97}{114} = \frac{12.5 \times 4.76 \times 28.97}{114} = 15.1\ \text{kg air/kg fuel}$$
> The gasoline-family answer near 15 is a permanent sanity anchor; diesel runs similar, methane higher.

### Excess air and losses

Real burners feed **excess air** beyond theoretical — 5-15% for gas, 10-30% for oil, 20-50% for coal — because perfect mixing is a fiction. The percentage:

$$\text{excess air} = \frac{m_{air,actual} - m_{air,theo}}{m_{air,theo}} \times 100\%$$

Too little air leaves CO and soot (unburned fuel loss); too much carries sensible heat up the stack (dry-gas loss). The optimum minimizes the sum — flue-gas O₂ around 2-4% in tuned practice. Stack-loss arithmetic prices each: dry-gas loss $= m_g c_p (T_{stack} - T_{air})$, moisture loss from the 9H water, and CO loss from incomplete combustion.

### Flue gas analysis

The **Orsat apparatus** absorbs, in strict order, **CO₂ (KOH), O₂ (pyrogallic acid), CO (cuprous chloride)** from a measured gas sample — order matters because the reagents are not perfectly selective — and reports **dry volumetric** percentages, water having condensed. From an Orsat reading, excess air follows from the oxygen (approximately $\dfrac{O_2}{21 - O_2} \times 100\%$ when CO is negligible), and the air-fuel ratio can be recovered by a carbon balance between fuel and flue gas. Maximum theoretical CO₂ (no excess air) is a fuel property — ~18-19% for coal, ~15% for oil, ~12% for methane — so a low reading diagnoses dilution at a glance.

> [!example] Excess air from an Orsat reading
> An Orsat analysis of coal flue gas reads 12.5% CO₂, 6.2% O₂, negligible CO. Estimate the excess air.
> $$\text{excess air} \approx \frac{O_2}{21 - O_2} \times 100\% = \frac{6.2}{21 - 6.2} \times 100\% = 41.9\%$$
> Coal practice targets 20-50%, so the burner is running rich in air but within custom; the same reading against a gas burner's 5-15% target would order the dampers closed. Reading the fuel's normal band into the answer is what separates a computation from a diagnosis.

> [!tip] The CO₂ shortcut
> Because maximum CO₂ is a fuel constant, the ratio of maximum to measured CO₂ approximates the dilution directly: $\dfrac{CO_{2,max}}{CO_{2,measured}} \approx \dfrac{\text{actual air}}{\text{theoretical air}}$. With coal's 18.5% maximum and 12.5% measured, the ratio 1.48 confirms the oxygen method's ~42% excess — two instruments cross-checking each other from one sample.

### Ignition and burning

The fire triangle formalized: ignition temperature (the self-sustaining threshold — ~600°C for methane in air), **flammability limits** (methane 5-15% by volume; outside the band no flame propagates), flame speed, and the burner engineering that manages them — atomization of oil into droplets, pulverization of coal to flour, swirl and staging for mixing. **Adiabatic flame temperature** — all reaction heat retained by the products — comes from an energy balance on the product stream and caps near 1,950-2,050°C for hydrocarbons in air; excess air and dissociation pull real flames well below it.

### Combustion products and pollution

The regulated products and their levers: **CO** (incomplete burning — air and mixing), **NOx** (thermal, formed above ~1,500°C — cured by low-NOx burners, staging, flue-gas recirculation), **SO₂** (fuel sulfur — cured by fuel choice or scrubbers), **particulates** (ash and soot — cyclones, baghouses, electrostatic precipitators), and CO₂ itself, the efficiency-priced product. The Philippine Clean Air Act (RA 8749) frames the local compliance questions — emission standards, monitoring, and the permitting the plant engineer signs.

## Further study

Books, in the order a reviewer would reach for them:

- **Morse, *Power Plant Engineering*** — the fuels-and-combustion chapters the board's items descend from, formulas in the exam's own units.
- **El-Wakil, *Powerplant Technology*** — modern combustion and emissions treatment.
- **Capote and Mandawe, *Power Plant Engineering* reviewer** — solved API, heating-value, and Orsat problems in local phrasing.
- **Borman and Ragland, *Combustion Engineering*** — the dedicated text when depth is wanted.

Video, for topics that resist reading:

- **The Efficient Engineer** — combustion and gas-path explainers inside the power-plant series.
- **driving 4 answers** — air-fuel ratio and engine-combustion behavior made intuitive.
- **Boiler and burner service channels (e.g. Power Engineering 101)** — flue-gas readings and burner tuning as practiced.
- **NPTEL Combustion lectures** — stoichiometry and flame-temperature derivations in full.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
