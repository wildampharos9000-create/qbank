---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Materials handling & industrial equipment"
drill: ipe-process-industries
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - process-industries
  - reviewer
---

# Major Process Industries and Industrial Plants - Reviewer

> [!abstract] What this lesson asks for
> - Identify key unit processes, temperatures, and equipment across cement, iron and steel, cane sugar, pulp and paper, agro-food, glass and ceramics, and petrochemical, ASU, and ammonia plants.
> - Solve cement raw-meal, calcination $\text{CO}_2$, kiln fuel, and finish-mill power balances.
> - Compute blast furnace ore burden, BOF oxygen volume ($\text{Nm}^3/\text{t}$), and regenerative furnace air-preheat fuel savings.
> - Apply solids conservation ($^\circ\text{Brix}$, black liquor solids, bone-dry weight) to evaporators, CHP boilers, and grain dryers.
> - Convert crude oil throughput from $\text{bbl/day}$ and ${}^\circ\text{API}$ to mass rate, and size cryogenic ASU air feed and compressor shaft power.

Full treatment, derivations, and all worked steps: [[Major Process Industries and Industrial Plants]].

## 1. Terms

- **Dry-process cement kiln:** Feeds dry raw meal ($<1\%$ moisture) through a 4- to 5-stage cyclone preheater and stationary precalciner ($800$ to $900\ ^\circ\text{C}$, $85$ to $95\%$ $\text{CaCO}_3$ decomposed) into a short rotary kiln ($50$ to $75\ \text{m}$, $2{,}900$ to $3{,}400\ \text{kJ/kg clinker}$ vs. wet slurry kilns at $5{,}000$ to $6{,}500\ \text{kJ/kg}$).
- **Clinkerization, grate cooling, and gypsum:** Kiln burning at $1{,}400$ to $1{,}450\ ^\circ\text{C}$ forms alite ($\text{C}_3\text{S}$, early strength) and belite ($\text{C}_2\text{S}$, late strength). Rapid air quenching on a grate cooler freezes $\text{C}_3\text{S}$ and preheats secondary and tertiary air. Finish grinding adds $3$ to $5\%$ gypsum ($\text{CaSO}_4\cdot2\text{H}_2\text{O}$) to prevent $\text{C}_3\text{A}$ flash set ($30$ to $45\ \text{kWh/t}$).

![[ipe-plants-01-cement-dry-process.png|420]]
*Dry-process cement plant with cyclone suspension preheater, precalciner, rotary kiln, grate cooler, and finish mill.*

- **Blast furnace (BF) and DRI:** Sintering and pelletizing agglomerate ore fines for gas permeability. A blast furnace reduces ore with coke and $1{,}100$ to $1{,}250\ ^\circ\text{C}$ hot blast to molten hot metal ($4.0$ to $4.5\%\ \text{C}$); coke gives heat, reducing $\text{CO}$, and bed support. Direct Reduced Iron (DRI) reduces solid pellets with $\text{H}_2/\text{CO}$ at $850$ to $950\ ^\circ\text{C}$ without melting.
- **BOF, EAF, casting, and non-ferrous smelting:** A BOF blows $99.5\%$ $\text{O}_2$ ($45$ to $55\ \text{Nm}^3/\text{t}$) into hot metal plus coolant scrap with zero external fuel; an EAF melts cold scrap or DRI with graphite arcs ($380$ to $450\ \text{kWh/t}$). Continuous casting pours slabs, blooms, or billets at $>96\%$ yield. Copper uses flotation, flash smelting (matte), Peirce-Smith conversion (blister Cu), and electrorefining; aluminum uses Bayer refining ($\text{Al}_2\text{O}_3$) and Hall-Héroult electrolysis in molten cryolite at $950$ to $970\ ^\circ\text{C}$ ($13{,}000$ to $14{,}500\ \text{kWh/t Al}$).

![[ipe-plants-02-iron-steel-bof-eaf.png|420]]
*Primary BF-BOF steelmaking and DRI-EAF recycling routes through continuous casting and rolling.*

- **Cane sugar milling, Brix, and bagasse CHP:** Tandem mills use countercurrent compound imbibition ($94$ to $96\%$ extraction; diffusion reaches $97$ to $98\%$). **Degrees Brix ($^\circ\text{Brix}$)** is mass percent dissolved solids. A 4-effect vacuum evaporator concentrates $14\ ^\circ\text{Brix}$ juice to $65\ ^\circ\text{Brix}$ syrup at steam economy $3.5$ to $4.0$. Refining uses affination, phosphatation or carbonatation, decolorization, and crystallization. Bagasse ($25$ to $30\%$ of cane, $50\%$ moisture, $\text{HHV}\approx 8{,}000$ to $10{,}000\ \text{kJ/kg}$) fires CHP boilers yielding $2.2$ to $2.5\ \text{kg steam/kg bagasse}$.

![[ipe-plants-03-cane-sugar-chp.png|420]]
*Cane sugar mill, multiple-effect evaporator, vacuum pans, refinery, and bagasse CHP steam loop.*

- **Kraft pulping, ADt, and recovery boiler:** Kraft cooks chips in white liquor ($\text{NaOH}+\text{Na}_2\text{S}$) at $165$ to $175\ ^\circ\text{C}$ ($45$ to $52\%$ OD yield, strongest fiber; sulfite $48$ to $55\%$; mechanical SGW/TMP $90$ to $95\%$). Trade pulp uses air-dry tons ($1\ \text{ADt}=0.90\ \text{ODt}$). A Fourdrinier or twin-wire machine drains stock to $20\%$ solids on the wire, presses to $45$ to $50\%$, and steam-dries to $5$ to $7\%$ moisture. Weak black liquor ($15\%$ solids) is evaporated to $70$ to $80\%$ solids and burned in a Tomlinson recovery boiler for HP steam and $\text{Na}_2\text{S}$ smelt; green liquor is causticized with $\text{Ca(OH)}_2$ back to white liquor and lime mud ($\text{CaCO}_3$) is calcined in a rotary lime kiln.

![[ipe-plants-04-kraft-pulp-recovery.png|420]]
*Kraft fiber line, Fourdrinier paper machine, and closed-loop black liquor chemical and steam recovery cycle.*

- **Agro-food, glass, and ceramics:** Paddy is dried ($24\%\to14\%$ MC), hulled in rubber-roll huskers, separated, and whitened. Oilseeds are screw-expelled ($6$ to $8\%$ oil in cake) or hexane-extracted ($<1\%$), then RBD refined (degum, neutralize, bleach, vacuum steam deodorize). HTST holds milk at $72\ ^\circ\text{C}$ ($15\ \text{s}$), UHT at $135$ to $145\ ^\circ\text{C}$ ($2$ to $5\ \text{s}$), and retorting sterilizes cans at $121.1\ ^\circ\text{C}$ ($F_0\ge 3\ \text{min}$); CIP washes lines above $1.5\ \text{m/s}$. Float glass melts at $1{,}500$ to $1{,}580\ ^\circ\text{C}$ with cyclic checker-brick regenerators ($1{,}050$ to $1{,}250\ ^\circ\text{C}$ air preheat), flattens on molten tin under $\text{N}_2/\text{H}_2$, and cools slowly in an annealing lehr ($530$ to $560\ ^\circ\text{C}$). Ceramics use slip casting, extrusion, or dry pressing and fire in three-zone continuous tunnel kilns.
- **Petrochemicals, cryogenic ASU, and Haber-Bosch:** Desalted crude distills in an ADU up to $360\ ^\circ\text{C}$; atmospheric residue distills in a VDU ($3$ to $6\ \text{kPa abs}$) to recover VGO without cracking above $390\ ^\circ\text{C}$. FCC cracks VGO over fluidized zeolite ($510$ to $540\ ^\circ\text{C}$); hydrotreating removes S/N with $\text{H}_2$; catalytic reforming yields aromatics and $\text{H}_2$. A Linde double-column ASU ($5.5\ \text{bar}$ HP / $1.3\ \text{bar}$ LP) separates $\text{N}_2$ ($-195.8\ ^\circ\text{C}$), $\text{Ar}$ ($-185.9\ ^\circ\text{C}$), and $\text{O}_2$ ($-183.0\ ^\circ\text{C}$) after molecular-sieve $\text{H}_2\text{O}/\text{CO}_2$ removal. Haber-Bosch makes $\text{NH}_3$ over Fe catalyst ($15$ to $25\ \text{MPa}$, $400$ to $500\ ^\circ\text{C}$); urea reacts $\text{NH}_3+\text{CO}_2$ at $14$ to $25\ \text{MPa}$, $180$ to $190\ ^\circ\text{C}$.

![[ipe-plants-07-petrochemical-asu-haber.png|420]]
*Petroleum refinery upgrading train, Linde double-column cryogenic ASU, and Haber-Bosch ammonia-urea complex.*

## 2. Formulas

**Cement kiln and grinding** ($\text{LOI}$ = decimal loss on ignition on dry raw meal; $x_g$ = gypsum fraction on cement): $$\frac{m_{\text{raw}}}{m_{\text{clinker}}}=\frac{1}{1-\text{LOI}}, \quad \dot m_{\text{fuel}}=\frac{\dot m_{\text{clinker}},\text{SEC}}{\text{LHV}}, \quad \dot m_{\text{cement}}=\frac{\dot m_{\text{clinker}}}{1-x_g}$$ Calcination $\text{CO}_2$: $m_{\text{CO}_2,\text{calc}}=\text{LOI}\cdot(m_{\text{raw}}/m_{\text{clinker}})$. Mill power: $P_{\text{mill}}=\dot m_{\text{cement}}(\text{kWh/t})/1{,}000\ \text{MW}$.

**Metallurgy and regenerative furnace** ($w_{\text{Fe}}$ = Fe mass fraction; $\eta_{\text{Fe}}$ = recovery; $m_{\text{fg}}=1+\text{AFR}$): $$w_{\text{Fe,pure}}=\frac{2(55.845)}{159.69}=0.6994, \quad \dot m_{\text{ore}}=\frac{\dot m_{\text{HM}},w_{\text{Fe,HM}}}{\eta_{\text{Fe}},w_{\text{Fe,ore}}}$$ $$q_{\text{avail}}=\text{LHV}-m_{\text{fg}}c_{p,\text{fg}}(T_{\text{exit}}-T_{\text{amb}})+\text{AFR},c_{p,\text{air}}(T_{\text{pre}}-T_{\text{amb}})$$ BOF oxygen at STP ($0\ ^\circ\text{C},101.325\ \text{kPa}$): $V_{\text{O}_2,\text{STP}}=22.414,n_{\text{O}_2,\text{total}}\ \text{Nm}^3/\text{t}$ ($0.5\ \text{kmol O}_2/\text{kmol C}$ to $\text{CO}$; $1.0$ to $\text{CO}_2$ or $\text{SiO}_2$); divide by purity for lance gas volume.

**Evaporators, CHP boilers, and dryers** ($x$ = solids fraction; $E$ = steam economy; $\text{BDW}$ = bone-dry weight; $R$ = dry-basis regain; $W$ in $\text{kg/kg da}$; $h$ in $\text{kJ/kg da}$): $$\dot m_{\text{in}}x_{\text{in}}=\dot m_{\text{out}}x_{\text{out}}, \quad \dot m_{\text{steam}}=\frac{\dot m_{\text{in}}-\dot m_{\text{out}}}{E}, \quad \dot m_s=\frac{\dot m_f,\text{HHV},\eta_b}{h_{\text{steam}}-h_f}$$ $$\text{BDW}=\dot m_{\text{in}}(1-\text{MC}_{\text{in}})=\dot m_{\text{out}}(1-\text{MC}_{\text{out}}), \quad R=\frac{m_w}{\text{BDW}}=\frac{\text{MC}_{\text{wb}}}{1-\text{MC}_{\text{wb}}}$$ $$\dot m_{\text{da}}=\frac{\dot m_{\text{evap}}}{W_3-W_2}, \quad \dot Q_{\text{heater}}=\dot m_{\text{da}}(h_2-h_1), \quad 1\ \text{ADt}=0.90\ \text{ODt}$$

**Crude API and cryogenic ASU** ($1\ \text{bbl}=0.158987\ \text{m}^3$; $\rho=1{,}000,SG_{15.6}\ \text{kg/m}^3$; $0.2314$ = $\text{O}_2$ mass fraction in dry air; $s$ = stages; $R=0.287\ \text{kJ/kg}\cdot\text{K}$; $T_1$ in $\text{K}$): $$SG_{15.6}=\frac{141.5}{131.5+{}^\circ\text{API}}, \quad \dot m_{\text{air}}=\frac{\dot m_{\text{O}_2,\text{pure}}}{0.2314,\eta_{\text{rec}}}$$ $$\dot W_{\text{ideal}}=\frac{s,n,\dot m_{\text{air}}RT_1}{n-1}\left[\left(\frac{P_2}{P_1}\right)^{\frac{n-1}{sn}}-1\right], \quad P_{\text{shaft}}=\frac{\dot W_{\text{ideal}}}{\eta_c}$$

## 3. Worked answers

**Problem 1 (Cement kiln).** Given: $3{,}000\ \text{t/day}$ clinker, $\text{LOI}=35.5\%$, $\text{SEC}=3{,}150\ \text{kJ/kg}$, coal $\text{LHV}=27{,}500\ \text{kJ/kg}$, $5.0\%$ gypsum on cement, finish mill $36\ \text{kWh/t}$. $$\dot m_{\text{clinker}}=\frac{3{,}000\ \text{t/day}}{24\ \text{h/day}}=125.00\ \text{t/h}$$ $$\dot m_{\text{raw}}=\frac{125.00\ \text{t/h}}{1-0.355}=\boxed{193.80\ \text{t/h}}$$ $$\dot m_{\text{coal}}=\frac{(125.00\ \text{t/h})(3{,}150\ \text{kJ/kg})}{27{,}500\ \text{kJ/kg}}=\boxed{14.318\ \text{t/h}}$$ $$\dot m_{\text{cement}}=\frac{125.00\ \text{t/h}}{1-0.050}=\boxed{131.58\ \text{t/h}}$$ $$P_{\text{mill}}=\frac{(131.58\ \text{t/h})(36\ \text{kWh/t})}{1{,}000\ \text{kW/MW}}=\boxed{4.737\ \text{MW}}$$

**Problem 2 (BF ore and BOF oxygen).** Given: $100\ \text{t/h}$ HM ($94.0\%\ \text{Fe}$, $4.20\%\ \text{C}$, $0.80\%\ \text{Si}$), ore $88.0\%\ \text{Fe}_2\text{O}3$, Fe recovery $98.0\%$. BOF uses $99.5\%$ $\text{O}2$ to drop C to $0.05\%$ ($90\%$ $\text{CO}$, $10\%$ $\text{CO}2$) and oxidize all Si. $$w{\text{Fe,ore}}=0.880\times\frac{2(55.845)}{159.69}=0.6155\ \text{kg Fe/kg ore}$$ $$\dot m{\text{ore}}=\frac{(100.0\ \text{t/h})(0.940)}{(0.980)(0.6155)}=\boxed{155.84\ \text{t/h}}$$ $$n{\text{C}}=\frac{(0.0420-0.0005)(1{,}000\ \text{kg})}{12.011\ \text{kg/kmol}}=3.4552\ \text{kmol C}$$ $$n_{\text{O}_2,\text{total}}=3.4552[0.90(0.5)+0.10(1.0)]+\frac{8.00\ \text{kg}}{28.085\ \text{kg/kmol}}=2.1852\ \text{kmol O}_2/\text{t HM}$$ $$V_{\text{gas}}=\frac{(2.1852\ \text{kmol/t})(22.414\ \text{Nm}^3/\text{kmol})}{0.995}=\boxed{49.22\ \text{Nm}^3/\text{t HM}}$$

**Problem 3 (Sugar evaporator and bagasse CHP).** Given: $6{,}000\ \text{t/day}$ cane, juice $102\%$ on cane ($14.0\to65.0\ ^\circ\text{Brix}$, $E=3.6$). Bagasse $28.0\%$ on cane ($\text{HHV}=9{,}200\ \text{kJ/kg}$), $\eta_b=72\%$, $h_{\text{steam}}=3{,}258.18\ \text{kJ/kg}$, $h_f=440.21\ \text{kJ/kg}$. $$\dot m_{\text{cane}}=\frac{6{,}000\ \text{t/day}}{24\ \text{h/day}}=250.00\ \text{t/h}, \quad \dot m_{\text{juice}}=1.02(250.00\ \text{t/h})=255.00\ \text{t/h}$$ $$\dot m_{\text{syrup}}=(255.00\ \text{t/h})\left(\frac{0.140}{0.650}\right)=54.92\ \text{t/h}, \quad \dot m_{\text{evap}}=255.00-54.92=200.08\ \text{t/h}$$ $$\dot m_{\text{exh}}=\frac{200.08\ \text{t/h}}{3.6}=\boxed{55.58\ \text{t/h}}$$ $$\dot m_{\text{HP}}=\frac{0.280(250.00\ \text{t/h})(9{,}200\ \text{kJ/kg})(0.72)}{3{,}258.18-440.21\ \text{kJ/kg}}=\boxed{164.54\ \text{t/h}}$$

**Problem 4 (Paddy tower dryer).** Given: $2{,}500\ \text{kg/h}$ wet paddy ($24.0\%\to14.0\%$ MC wet basis); air heated $h_1=62.5$ to $h_2=91.5\ \text{kJ/kg da}$ at $W_2=0.014$, exiting at $W_3=0.025\ \text{kg/kg da}$. $$\text{BDW}=(2{,}500\ \text{kg/h})(1-0.240)=1{,}900.00\ \text{kg/h}$$ $$\dot m_{\text{out}}=\frac{1{,}900.00\ \text{kg/h}}{1-0.140}=2{,}209.30\ \text{kg/h}, \quad \dot m_{\text{evap}}=2{,}500.00-2{,}209.30=\boxed{290.70\ \text{kg/h}}$$ $$\dot m_{\text{da}}=\frac{290.70\ \text{kg/h}}{(0.025-0.014\ \text{kg/kg da})(3{,}600\ \text{s/h})}=\boxed{7.341\ \text{kg da/s}}$$ $$\dot Q_{\text{heater}}=(7.341\ \text{kg/s})(91.5-62.5\ \text{kJ/kg})=\boxed{212.88\ \text{kW}}$$

**Problem 5 (Crude API and 3-stage ASU).** Given: (a) $50{,}000\ \text{bbl/day}$ at $34.0\ {}^\circ\text{API}$; (b) ASU $600\ \text{t/day}$ $\text{O}_2$ ($99.5\%$ purity, $95.0\%$ recovery), 3-stage MAC $101.325\to580\ \text{kPa}$, $25\ ^\circ\text{C}$, $n=1.40$, $\eta_c=82.0\%$. $$SG_{15.6}=\frac{141.5}{131.5+34.0}=0.8550$$ $$\dot m_{\text{crude}}=\frac{(50{,}000\ \text{bbl/day})(0.158987\ \text{m}^3/\text{bbl})(855.0\ \text{kg/m}^3)}{(1{,}000\ \text{kg/t})(24\ \text{h/day})}=\boxed{283.19\ \text{t/h}}$$ $$\dot m_{\text{air}}=\frac{(600\ \text{t/day})(0.995)}{(0.950)(0.2314)}\times\frac{1{,}000\ \text{kg/t}}{86{,}400\ \text{s/day}}=\boxed{31.43\ \text{kg/s}}$$ $$\dot W_{\text{ideal}}=\frac{3(1.40)(31.43\ \text{kg/s})(0.287\ \text{kJ/kg}\cdot\text{K})(298.15\ \text{K})}{0.40}\left[\left(\frac{580}{101.325}\right)^{\frac{0.40}{4.20}}-1\right]=5{,}104.9\ \text{kW}$$ $$P_{\text{shaft}}=\frac{5{,}104.9\ \text{kW}}{(0.820)(1{,}000\ \text{kW/MW})}=\boxed{6.23\ \text{MW}}$$

## 4. Traps

- **Wet-basis moisture subtraction:** Drying from $24\%$ to $14\%$ MC does not remove $10\%$ of wet feed because total mass drops; always conserve $\text{BDW}$.
- **Wet-basis MC vs. dry-basis regain:** Regain uses $\text{BDW}$ in the denominator ($50\%\ \text{MC}_{\text{wb}}=100\%$ regain); convert via $\text{MC}_{\text{wb}}=R/(1+R)$ first.
- **Brix subtraction:** Concentrating $14\ ^\circ\text{Brix}$ to $65\ ^\circ\text{Brix}$ does not remove $(65-14)\%$ of feed; conserve dissolved solids ($\dot m_{\text{in}}x_{\text{in}}=\dot m_{\text{out}}x_{\text{out}}$).
- **LOI and gypsum bases:** $\text{LOI}$ is on dry raw meal ($\dot m_{\text{raw}}=\dot m_{\text{clinker}}/(1-\text{LOI})$). Gypsum ($3$ to $5\%$) is normally on finished cement ($\dot m_{\text{cement}}=\dot m_{\text{clinker}}/(1-x_g)$) unless stated on clinker.
- **ADt vs. ODt and bagasse HHV:** Pulp wood yield is oven-dry ($1\ \text{ADt}=0.90\ \text{ODt}$), while black liquor solids are per $\text{ADt}$. As-fired bagasse ($50\%$ MC) has $\text{HHV}\approx 8$ to $10\ \text{MJ/kg}$, about half of bone-dry bagasse ($\sim18$ to $19\ \text{MJ/kg}$).
- **ASU $\text{O}_2$ fraction and Kelvin:** Dry air is $23.14\%$ $\text{O}_2$ by mass ($20.95\%$ by volume); use $0.2314$ with $\text{kg/s}$ or $\text{t/day}$ and put $T_1$ in $\text{K}$.
- **Vacuum vs. absolute pressure:** A vacuum pan or VDU at $680\ \text{mmHg}$ vacuum ($760\ \text{mmHg}$ atm) is at $80\ \text{mmHg abs}$ ($\approx10.7\ \text{kPa abs}$).
- **Ore Fe fraction and $\text{Nm}^3$ vs. $\text{Sm}^3$:** Pure $\text{Fe}_2\text{O}_3$ is $69.94\%\ \text{Fe}$ ($\text{Fe}_3\text{O}_4$ is $72.36\%$). Metallurgical $\text{Nm}^3$ uses $0\ ^\circ\text{C}$ ($22.414\ \text{m}^3/\text{kmol}$); petroleum $\text{Sm}^3$ uses $15$ or $15.6\ ^\circ\text{C}$ ($23.64$ to $23.69\ \text{m}^3/\text{kmol}$).
- **Pasteurization vs. retorting:** HTST ($72\ ^\circ\text{C},15\ \text{s}$) leaves spores viable (needs cold storage); shelf-stable canning requires steam retorting at $121.1\ ^\circ\text{C}$.
