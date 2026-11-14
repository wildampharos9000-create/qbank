# Thermodynamics 2

The first thermodynamics course built the laws; the second spends them on machines. Its subject is the **cycle** — a working fluid carried around a closed loop of processes so that heat becomes work continuously — and its content is the classical catalog: the air-standard gas cycles of Otto, Diesel, dual, and Brayton that model engines and gas turbines, and the vapor cycles of Rankine and its reheat and regenerative refinements that model steam plants.

The cycles carry their inventors' machines inside them. Otto's four-stroke engine of 1876 made the spark-ignition automobile possible; Diesel's 1897 compression-ignition engine was designed from the thermodynamics *first* — a cycle in search of hardware, the rare case of theory leading metal; Rankine organized the steam plant's accounting in the 1850s; and Brayton's cycle waited half a century for turbomachinery good enough to run it. Air-standard analysis — the deliberate idealization of air as the working fluid with constant specific heats — is what makes the whole family solvable in closed form, and the exam lives inside that idealization.

Cycle questions anchor both board subjects: the mathematics-and-basics subject asks the efficiency formulas and process arithmetic; Industrial and Power Plant Engineering asks the same cycles wearing engine and plant hardware. Compression ratio to efficiency, mean effective pressure, cycle work from enthalpy corners — each is one formula deep once the cycle is named correctly.

## Gas power cycles

> [!summary]
> Air-standard cycles reduce every engine to four ideal processes of air. Compression ratio rules efficiency in all of them; how the heat goes in — constant volume, constant pressure, or both — names the cycle.

### Air-standard analysis

The ground rules: the working fluid is air behaving ideally with constant $c_p$, $c_v$, and $k = 1.4$; combustion becomes external heat addition; exhaust becomes heat rejection; compressions and expansions are isentropic. The bookkeeping quantities:

- **compression ratio** $r = \dfrac{V_1}{V_2}$ (volumes, not pressures)
- net work = heat added − heat rejected; thermal efficiency $\eta = \dfrac{W_{net}}{Q_{in}}$
- **mean effective pressure** $mep = \dfrac{W_{net}}{V_1 - V_2}$ — the constant pressure that would do the cycle's work over the displacement; the size-independent figure of merit

### Otto cycle

The spark-ignition ideal: isentropic compression, **constant-volume heat addition** (the spark's instantaneous burn), isentropic expansion, constant-volume rejection. Its efficiency depends on compression ratio alone:

$$\eta_{Otto} = 1 - \frac{1}{r^{\,k-1}}$$

— 8:1 gives 56.5%, 10:1 gives 60.2% (ideal; real engines reach half that after losses). The formula explains a century of engine development in one line: raise $r$ and efficiency follows — until the fuel **knocks**, autoigniting ahead of the flame, which is what octane rating resists and why compression ratio is a fuel-quality negotiation.

> [!example] Otto efficiency and the knock ceiling
> Raising compression from 8 to 10:
> $$\eta_8 = 1 - 8^{-0.4} = 0.565 \qquad \eta_{10} = 1 - 10^{-0.4} = 0.602$$
>3.7 points of ideal efficiency — worth pursuing, and exactly what higher-octane fuel purchases. The exponent is $k-1$, and forgetting the "−1" is the standard slip.

### Diesel and dual cycles

The compression-ignition ideal replaces the spark's instant burn with **constant-pressure heat addition** — fuel injected and burning as the piston recedes — adding the **cutoff ratio** $r_c = \dfrac{V_3}{V_2}$ to the story:

$$\eta_{Diesel} = 1 - \frac{1}{r^{\,k-1}}\left[\frac{r_c^{\,k} - 1}{k\,(r_c - 1)}\right]$$

The bracket exceeds 1, so at *equal* compression ratio the Diesel cycle is less efficient than Otto — but diesels run compression ratios of 14-22 that spark engines cannot survive, and win on the ratio itself. The **dual (mixed) cycle** splits heat addition between constant volume and constant pressure, bracketing real engines from both sides; its efficiency interpolates between the two parents, and cutoff ratio 1 collapses it to Otto.

### Brayton and other cycles

The gas-turbine ideal — isentropic compression, constant-pressure heat addition, isentropic expansion — trades the piston's ratio for the compressor's:

$$\eta_{Brayton} = 1 - \frac{1}{r_p^{\,(k-1)/k}}$$

with pressure ratio $r_p$, plus the back-work burden — the compressor consumes 40-60% of turbine output, so component efficiencies bite the Brayton cycle harder than any other — and the regeneration, intercooling, and reheat remedies met in the power-plant setting. The catalog's corners complete the recall set: **Carnot** (the two-temperature ceiling no cycle beats), **Stirling** and **Ericsson** (regenerative cycles that reach Carnot efficiency in the limit — external combustion, niche hardware), and the **Atkinson/Miller** over-expanded cycles that modern hybrids revive because expansion longer than compression harvests exhaust energy the Otto cycle wastes.

> [!example] Mean effective pressure of a cycle
> An air-standard cycle produces 850 kJ/kg of net work between state-1 specific volume $0.84\ \text{m}^3/\text{kg}$ and a compression ratio of 8 ($v_2 = 0.105$).
> $$mep = \frac{w_{net}}{v_1 - v_2} = \frac{850}{0.84 - 0.105} = 1{,}156\ \text{kPa}$$
> Work over displacement — the number that lets a small high-mep engine outpull a large lazy one, and the bridge to the $p_m L A N$ arithmetic of the engine-plant chapter.

> [!warning] Ratio vocabulary
> Three ratios patrol the gas cycles and refuse to be interchanged: compression ratio $r$ (volumes, Otto/Diesel), pressure ratio $r_p$ (pressures, Brayton), cutoff ratio $r_c$ (volumes during Diesel heat addition). Each efficiency formula consumes exactly one of them; feeding a pressure ratio to the Otto formula is the distractor the choices are built around.

## Vapor power cycles

> [!summary]
> The Rankine cycle is Carnot made practical with a condensable fluid: pump a liquid, boil it, expand the vapor, condense it. Four enthalpies price the whole plant, and every refinement — superheat, reheat, regeneration — attacks a specific loss.

The ideal **Rankine cycle**: isentropic pump compression of liquid (1→2), constant-pressure boiling and superheating (2→3), isentropic turbine expansion (3→4), constant-pressure condensation (4→1). The ledger, per kilogram:

$$w_{turbine} = h_3 - h_4 \qquad w_{pump} = h_2 - h_1 = v_f\,(p_2 - p_1) \qquad q_{in} = h_3 - h_2$$

$$\eta = \frac{w_{turbine} - w_{pump}}{q_{in}}$$

The pump work is tiny — liquid is nearly incompressible, so $v_f \Delta p$ runs a few kJ/kg against the turbine's hundreds — which is precisely why the vapor cycle beat every gas cycle to industrial dominance: compressing liquid is cheap, compressing gas is not.

> [!example] A Rankine cycle from four enthalpies
> Steam enters the turbine at $h_3 = 3350\ \text{kJ/kg}$ and exhausts at $h_4 = 2250$; condensate leaves at $h_1 = 190$ with pump work 4 kJ/kg.
> $$w_{net} = (3350 - 2250) - 4 = 1096\ \text{kJ/kg} \qquad q_{in} = 3350 - 194 = 3156\ \text{kJ/kg}$$
> $$\eta = \frac{1096}{3156} = 34.7\%$$
> Steam-table corners in, efficiency out — the vapor-cycle template the board reuses with new numbers each year. Heat rate, steam rate, and plant efficiency all derive from the same four enthalpies.

The refinements, each with its motive: **superheat** raises the average heat-addition temperature and dries the turbine exhaust (moisture above ~10-12% erodes blades — the quality constraint that shapes the whole cycle); **higher boiler pressure** raises efficiency but wets the exhaust, which **reheat** cures by re-expanding through a second turbine after a boiler return trip; **regeneration** — feedwater heating by extraction steam — preheats the boiler feed and buys the several points already accounted in the power-plant chapter; **lower condenser pressure** stretches the expansion at the cold end, the vacuum's contribution. Cycle improvements are a bookkeeping game with one rule: raise the mean temperature of heat addition, lower the mean temperature of rejection — Carnot's inequality enforced by plumbing. Real cycles then pay their component tolls through isentropic efficiencies: the actual turbine delivers $\eta_t (h_3 - h_{4s})$ against the ideal drop, the actual pump charges $\dfrac{h_{2s} - h_1}{\eta_p}$, and the exam's "actual cycle" problems are the ideal ones with these two multipliers inserted at the machines.

> [!question] Why not run Carnot itself?
> Between the same temperatures Carnot beats Rankine on paper. But Carnot's isothermal heat addition inside the vapor dome means compressing a two-phase mixture — hardware that cavitates and erodes — and its efficiency advantage evaporates once real component losses enter. Rankine's constant-pressure processes match what boilers and condensers actually do; the cycle is a compromise *with* equipment, which is the course's quiet lesson.

## Further study

Books, in the order a reviewer would reach for them:

- **Cengel and Boles, *Thermodynamics: An Engineering Approach*** — the cycle chapters (9 and 10) are the exam's syllabus in textbook form.
- **Sta. Maria, *Thermodynamics*** — the local staple, cycles phrased as the board phrases them.
- **Faires and Simmang, *Thermodynamics*** — the classical treatment behind older items.
- **Capote and Mandawe, *Power Plant Engineering* reviewer** — cycle numericals with steam tables attached.

Video, for topics that resist reading:

- **The Efficient Engineer** — Otto, Diesel, Brayton, and Rankine animated with the p-V and T-s diagrams that matter.
- **driving 4 answers** — engine cycles connected to real hardware behavior.
- **Michel van Biezen** — worked cycle-efficiency problem playlists across the whole catalog.
- **NPTEL Applied Thermodynamics** — full derivations when a cycle needs rebuilding from its processes.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
