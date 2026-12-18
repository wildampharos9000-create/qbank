---
type: reading-pack
area: "Power and Industrial Plant Engineering"
subject: "Air-conditioning and Ventilation Systems"
topic: "Ventilation & air distribution"
subtopic:
  - "Ventilation requirements"
  - "Ducts & outlets"
concepts:
  - "ISO 14644-1:2015 cleanroom classification, particle concentration equation, occupancy states (as-built, at-rest, operational), FED-STD-209E and EU GMP Annex 1 equivalents"
  - "HEPA and ULPA filtration physics, straining, inertial impaction, interception, Brownian diffusion, Most Penetrating Particle Size (MPPS)"
  - "IEST-RP-CC001 vs. EN 1822 / ISO 29463 filter classes (E10-E12, H13-H14, U15-U17), integral vs. local penetration, multi-stage filtration trains, clean-to-dirty fan power penalty"
  - "unidirectional (laminar) vs. non-unidirectional (turbulent dilution) airflow, air change effectiveness (ACE), steady-state particle mass balance, ISO 14644-3 100:1 recovery time, CDC 99% and 99.9% purge times"
  - "room pressurization physics, ASHRAE orifice crack-leakage equation, door-opening pressure drop, cascade vs. bubble vs. sink airlocks"
  - "ASHRAE Standard 170 hospital isolation rooms (AIIR negative pressure, PE positive pressure, combination AII/PE with mandatory anteroom), operating room unidirectional diffuser arrays, Philippine DOH alignment"
  - "decoupled cleanroom HVAC architecture (MAU + FFU + dry sensible cooling coils), high-ACH fan heat load, volumetric airflow tracking with Venturi valves vs. direct pressure control"
  - "cleanroom and isolation commissioning (IQ/OQ/PQ), PAO/DEHS aerosol photometer scan testing, airflow visualization smoke studies, ISO 14644-2 requalification intervals"
sources:
  - "ISO 14644-1:2015, ISO 14644-2:2015, ISO 14644-3:2019, and ISO 14644-4:2022 (Cleanrooms and associated controlled environments)"
  - "ANSI/ASHRAE/ASHE Standard 170-2021, Ventilation of Health Care Facilities"
  - "EN 1822-1:2019 / ISO 29463 (High efficiency air filters: EPA, HEPA, and ULPA) and IEST-RP-CC001"
  - "ASHRAE, HVAC Design Manual for Hospitals and Clinics, 2nd ed., and ASHRAE Handbook - HVAC Applications (Clean Spaces, Health Care Facilities)"
  - "CDC, Guidelines for Environmental Infection Control in Health-Care Facilities (Appendix B: Air)"
  - "EU GMP Annex 1 (2022), Manufacture of Sterile Medicinal Products, and USP <797>"
  - "Philippine Department of Health (DOH) Hospital Infection Control and Ventilation Guidelines; Philippine Mechanical Engineering (PSME) Code"
status: unread
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reading-pack
  - cleanroom-hvac
  - hospital-isolation
  - hepa-filtration
  - optional-topic
  - PIPE
semester: "4th Year - 1st Semester"
needs:
  - "[[Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation]]"
---

# Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional)

> [!abstract] Overview
> - **Section 1 (Cleanroom classification and ISO 14644-1):** Establishes the ISO 14644-1:2015 particle concentration formula, the ISO 1 through ISO 9 limit table with FED-STD-209E and EU GMP Annex 1 cross-walks, the three occupancy states, and sampling volume rules.
> - **Section 2 (HEPA and ULPA filtration physics):** Explains how borosilicate fiber mats capture sub-micron aerosols through diffusion, interception, and inertial impaction, why the Most Penetrating Particle Size (MPPS) sits near $0.12$ to $0.3\ \mu\text{m}$, how US IEST/DOE and European EN 1822 ratings compare, and how filter loading increases fan power.
> - **Section 3 (Airflow patterns, ACH, and contamination decay):** Contrasts unidirectional laminar downflow against non-unidirectional dilution flow, derives the well-mixed particle mass balance, and computes ISO 14644-3 100:1 recovery times and CDC 99% / 99.9% purge times.
> - **Section 4 (Room pressurization physics and airlocks):** Applies the orifice crack-leakage equation to size supply-exhaust airflow offsets across leaky room envelopes, analyzes door-opening pressure loss, and compares Cascade, Bubble, and Sink airlock layouts.
> - **Section 5 (Hospital isolation and ASHRAE Standard 170):** Details design criteria for Airborne Infection Isolation Rooms (AIIR), Protective Environment (PE) rooms, Combination AII/PE suites, and Operating Rooms (OR) along with Philippine DOH alignment.
> - **Section 6 (System architecture, psychrometrics, and controls):** Explains why high-ACH cleanrooms decouple Make-Up Air Units (MAUs) from ceiling Fan Filter Units (FFUs) and dry sensible coils, quantifies fan heat at 120 ACH, and compares Venturi airflow tracking against direct pressure control.
> - **Section 7 (Commissioning and qualification):** Walks through IQ/OQ/PQ acceptance tests including PAO/DEHS filter leak scanning, smoke studies, pressure testing, and ISO 14644-2 requalification intervals.
> - **Section 8, Solving Guide, and Appendices A to C:** Eight folded self-checks, a 3-minute board-exam solving guide, a grouped formula sheet, twelve engineering traps, and a complete source and figure index.

**Sources.** ISO 14644-1:2015, ISO 14644-2:2015, ISO 14644-3:2019, and ISO 14644-4:2022 *(ISO 14644)*; ANSI/ASHRAE/ASHE Standard 170-2021 *(ASHRAE 170)*; EN 1822-1:2019 / ISO 29463 *(EN 1822)* and IEST-RP-CC001 *(IEST)*; ASHRAE *HVAC Design Manual for Hospitals and Clinics*, 2nd ed. and *Handbook - HVAC Applications* *(ASHRAE)*; CDC *Guidelines for Environmental Infection Control in Health-Care Facilities*, Appendix B *(CDC)*; EU GMP Annex 1 (2022) and USP `<797>` *(GMP/USP)*; Philippine DOH Hospital Ventilation Guidelines and PSME Code *(DOH/PSME)*.

**How to read this pack.** Sections 1 through 4 build the particle, filtration, dilution, and pressure-leakage physics common to all contamination-controlled spaces. Section 5 applies those mechanics to clinical healthcare rooms under ASHRAE Standard 170. Section 6 connects high-air-change layouts back to psychrometrics and fan energy. Section 7 summarizes field verification and qualification rules. Every numerical example is computed from first principles with standard air $\rho = 1.2\text{ kg/m}^3$ unless noted otherwise.

**Assumed background.** This optional deep-dive builds directly on static/velocity/total pressures, fan total pressure ($\text{FTP}$), fan brake power ($\text{BP}$), and the brief cleanroom introduction in [[Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation]]. Psychrometric enthalpy and sensible/latent cooling balances follow [[Psychrometrics and Air Conditioning Processes]] and [[Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation]].

---

## 1. Cleanroom classification and ISO 14644-1 particle physics

Walk into a semiconductor wafer fabrication bay or a sterile pharmaceutical vial-filling suite and the room looks nothing like an office. Walls are flush-mounted non-shedding aluminum or stainless panels with coved floor joints, the ceiling grid holds banks of pleated high-efficiency filters or motorized fan-filter units, return grilles sit near the floor or beneath perforated raised tiles, and personnel enter through interlocked double-door airlocks after gowning in full-body coveralls. Ordinary comfort air conditioning fails in these spaces because room air in a typical city office holds $10^7$ to $10^8$ particles $\ge 0.5\ \mu\text{m}$ per cubic meter, enough dust to short-circuit a nanometer transistor gate or seed a lethal bacterial colony inside an injectable drug vial.

A **cleanroom** controls airborne particle concentration within defined statutory limits while simultaneously holding tight temperature, relative humidity, and room differential pressure *(ISO 14644-1:2015)*. Instead of specifying hardware directly, ISO 14644-1 classifies a room strictly by the maximum permitted number of airborne particles per cubic meter of air at specified threshold diameters ($0.1\ \mu\text{m}$ to $5.0\ \mu\text{m}$).

> [!tip] Quick fact
> - **ISO 14644-1:2015 scaling rule:** Each lower ISO class number is **10 times cleaner** than the next higher class (ISO 5 allows at most $3{,}520$ particles $\ge 0.5\ \mu\text{m}/\text{m}^3$; ISO 6 allows $35{,}200$; ISO 7 allows $352{,}000$; ISO 8 allows $3{,}520{,}000$).
> - **Legacy FED-STD-209E conversion:** Subtract 3 from the ISO class to get the power of 10 in particles $\ge 0.5\ \mu\text{m}$ per cubic foot (ISO 5 $\approx$ Class 100; ISO 7 $\approx$ Class 10,000; ISO 8 $\approx$ Class 100,000).
> - **Three occupancy states:** Always state whether a class rating applies **as-built** (empty shell), **at-rest** (equipment running, no staff), or **operational** (full staff and production).
> - **Primary contamination source:** Human operators are the largest particle generator inside most cleanrooms and shed $10^5$ to $10^7$ skin flakes and fibers ($\ge 0.5\ \mu\text{m}$) per minute depending on garment coverage and activity.

### 1.1 The ISO 14644-1:2015 concentration equation and class table

Airborne particle size distributions in filtered spaces follow a power-law decay with particle diameter $D$. ISO 14644-1:2015 formalizes the maximum permitted concentration $C_n$ (in particles per cubic meter of air) of particles equal to or larger than threshold diameter $D$ (in micrometers, $\mu\text{m}$) for ISO Class $N$ ($1 \le N \le 9$):

$$C_n = 10^N \left(\frac{0.1}{D}\right)^{2.08}$$

*(ISO 14644-1:2015, Sec. 4.2, p. 4)*

Calculated values are rounded to the nearest whole number using at most three significant figures. Because light-scattering discrete-particle counters suffer from statistical under-counting at extremely low concentrations and coincidence errors at very high concentrations, the 2015 revision omits certain size thresholds from the official classification table (for example, $\ge 5.0\ \mu\text{m}$ is omitted for ISO 5, and $0.1$ to $0.3\ \mu\text{m}$ are omitted for ISO 7 through ISO 9).

> [!info] Cleanroom Occupancy States (ISO 14644-1:2015)
> **As-built:** Facility construction is complete with all HVAC and utility services connected and operating, but no production equipment, furniture, materials, or personnel are present.
>
> **At-rest:** Installation is complete and production equipment is installed and operating as agreed between customer and supplier, with no personnel present.
>
> **Operational:** Facility is functioning in its specified production mode with the agreed number of gowned personnel performing normal tasks.
>
> *(ISO 14644-1:2015, Sec. 3.3, p. 3)*

| ISO Class | $\ge 0.1\ \mu\text{m}$ ($\text{p/m}^3$) | $\ge 0.2\ \mu\text{m}$ ($\text{p/m}^3$) | $\ge 0.3\ \mu\text{m}$ ($\text{p/m}^3$) | $\ge 0.5\ \mu\text{m}$ ($\text{p/m}^3$) | $\ge 1.0\ \mu\text{m}$ ($\text{p/m}^3$) | $\ge 5.0\ \mu\text{m}$ ($\text{p/m}^3$) | FED-STD-209E (per $\text{ft}^3$) | EU GMP Annex 1 (At-Rest) |
|---|---|---|---|---|---|---|---|---|
| **ISO 1** | $10$ | $2$ | -- | -- | -- | -- | -- | -- |
| **ISO 2** | $100$ | $24$ | $10$ | $4$ | -- | -- | -- | -- |
| **ISO 3** | $1{,}000$ | $237$ | $102$ | $35$ | $8$ | -- | Class 1 | -- |
| **ISO 4** | $10{,}000$ | $2{,}370$ | $1{,}020$ | $352$ | $83$ | -- | Class 10 | -- |
| **ISO 5** | $100{,}000$ | $23{,}700$ | $10{,}200$ | $3{,}520$ | $832$ | -- | Class 100 | Grade A / Grade B |
| **ISO 6** | $1{,}000{,}000$ | $237{,}000$ | $102{,}000$ | $35{,}200$ | $8{,}320$ | $293$ | Class 1,000 | -- |
| **ISO 7** | -- | -- | -- | $352{,}000$ | $83{,}200$ | $2{,}930$ | Class 10,000 | Grade C |
| **ISO 8** | -- | -- | -- | $3{,}520{,}000$ | $832{,}000$ | $29{,}300$ | Class 100,000 | Grade D |
| **ISO 9** | -- | -- | -- | $35{,}200{,}000$ | $8{,}320{,}000$ | $293{,}000$ | Room air | Unclassified |

*(Source: ISO 14644-1:2015, Table 1; EU GMP Annex 1, 2022; FED-STD-209E withdrawn 2001)*

Notice why ISO 5 matches FED-STD-209E Class 100 so closely: $1\text{ m}^3 = 35.315\text{ ft}^3$, so $100\text{ particles/ft}^3 \times 35.315\text{ ft}^3/\text{m}^3 = 3{,}532\text{ particles/m}^3$, which matches the ISO 5 limit of $3{,}520\text{ particles/m}^3$ at $\ge 0.5\ \mu\text{m}$ within $0.3\%$. In sterile pharmaceutical manufacturing, **EU GMP Annex 1** adds microbiological limits (colony-forming units, CFU) and retains a $\ge 5.0\ \mu\text{m}$ limit of $20\text{ particles/m}^3$ for Grade A zones and $29\text{ particles/m}^3$ at rest for Grade B zones because viable bacteria often ride on larger skin flakes.

![[acv-ch-01-iso-class-limits.webp|480]]
*Log-log plot of ISO 14644-1:2015 maximum permitted airborne particle concentrations versus particle diameter for ISO Classes 1 through 9, with solid lines showing officially tabulated size ranges and reference cross-walks to FED-STD-209E and EU GMP Grades.*

### 1.2 Sampling locations and minimum sample volume

When certifying a cleanroom under ISO 14644-1:2015, engineers no longer use the older $N_L = \sqrt{A}$ square-root rule from 1999 (which under-sampled medium-sized rooms). Instead, Table A.1 of ISO 14644-1:2015 prescribes the minimum number of sampling locations directly from floor area $A$ (for example, $A \le 2\text{ m}^2 \to 1$ location; $10\text{ m}^2 \to 5$; $24\text{ m}^2 \to 7$; $36\text{ m}^2 \to 9$; $52\text{ m}^2 \to 11$; $100\text{ m}^2 \to 16$; $1{,}000\text{ m}^2 \to 27$). Every single location's mean concentration must fall below the class limit; averaging across the whole room to hide one dirty corner is not permitted.

At each location, the particle counter must draw enough air that at least **20 particles** would be counted if the air sat right at the class limit $C_{n,m}$ for the largest considered particle size:

$$V_s = \frac{20}{C_{n,m}} \times 1{,}000\text{ L}$$

*(ISO 14644-1:2015, Annex A, Sec. A.4.4, p. 11)*

Additionally, ISO 14644-1 enforces two hard floors per single sample: a minimum sample volume of **$2\text{ L}$** and a minimum sampling time of **$1\text{ minute}$**. The largest air volume among those three criteria sets the test duration.

> [!example] Worked Example 1. ISO 5 Cleanroom Limit, Minimum Sample Volume, and Verification
> A pharmaceutical aseptic filling room measures $6.0\text{ m} \times 4.0\text{ m}$ with a $3.0\text{ m}$ ceiling height and must be classified to **ISO Class 5** at particle size $D = 0.5\ \mu\text{m}$. The test team uses a calibrated laser particle counter rated at $28.3\text{ L/min}$ ($1.0\text{ cfm}$). Determine: (a) the exact maximum permitted concentration $C_n$ from the ISO equation; (b) the minimum number of sampling locations from ISO 14644-1:2015 Table A.1; (c) the governing sample volume and sampling duration per location; and (d) the maximum raw particle count allowed in one governing sample before a location fails.
>
> **Basis:** ISO 14644-1:2015 Section 4.2 and Annex A (Table A.1 and Section A.4.4).
>
> **Step 1. ISO 5 maximum concentration at $D = 0.5\ \mu\text{m}$**
> $$C_n = 10^5 \left(\frac{0.1}{0.5}\right)^{2.08} = 100{,}000 \times (0.2)^{2.08} = 100{,}000 \times 0.035168 = 3{,}516.8\text{ particles/m}^3$$
> Rounding to three significant figures per ISO 14644-1:2015 gives $C_{n,m} = 3{,}520\text{ particles/m}^3$.
>
> **Step 2. Floor area and minimum sampling locations**
> $$A = (6.0\text{ m})(4.0\text{ m}) = 24.0\text{ m}^2$$
> From ISO 14644-1:2015 Table A.1, an area of $24\text{ m}^2$ requires a minimum of **7 sampling locations** (whereas the retired 1999 $\sqrt{A}$ rule would have given only $\lceil\sqrt{24}\rceil = 5$).
>
> **Step 3. Minimum single-sample volume and sampling time**
> $$V_s = \frac{20}{C_{n,m}} \times 1{,}000\text{ L} = \frac{20}{3{,}520\text{ m}^{-3}} \times 1{,}000\text{ L/m}^3 = 5.68\text{ L}$$
> Check both ISO floors: $5.68\text{ L} > 2\text{ L}$ (volume floor satisfied). At a counter flow rate of $28.3\text{ L/min}$, drawing $5.68\text{ L}$ takes:
> $$t = \frac{5.68\text{ L}}{28.3\text{ L/min}} \times 60\text{ s/min} = 12.0\text{ s}$$
> Because $12.0\text{ s} < 60\text{ s}$, the **1-minute minimum duration floor governs**, so each sample draws $V_{\text{gov}} = 28.3\text{ L}$ ($0.0283\text{ m}^3$).
>
> **Step 4. Maximum permitted raw particle count per $28.3\text{ L}$ sample**
> $$N_{\max} = C_{n,m} V_{\text{gov}} = (3{,}520\text{ particles/m}^3)(0.0283\text{ m}^3) = 99.6\text{ particles} \implies \mathbf{99\text{ particles}}$$
>
> > [!success] Answer
> > **(a)** $C_n = 3{,}520\text{ particles/m}^3$; **(b)** 7 sampling locations; **(c)** $1.0\text{ min}$ duration drawing $28.3\text{ L}$ per sample; **(d)** at most 99 particles ($\ge 0.5\ \mu\text{m}$) per location.

---

## 2. HEPA and ULPA filtration physics and standards

Hold a High-Efficiency Particulate Air (HEPA) filter up to the light and you see a dense, white, accordion-pleated sheet of borosilicate glass microfibers (fiber diameters $0.5$ to $2.0\ \mu\text{m}$) potted with polyurethane adhesive into an anodized aluminum or stainless-steel frame. Along the frame perimeter sits either a closed-cell neoprene gasket compressed by clamping bolts or a knife-edge channel dipping into a silicone gel trough to stop unfiltered air from sneaking around the edges. The media is deeply pleated so that a $610\text{ mm} \times 610\text{ mm}$ ceiling module packs $10$ to $25\text{ m}^2$ of actual filter paper inside its face area. That massive surface area slows the air passing through the fiber mat down to $1.5$ to $2.5\text{ cm/s}$ (even when face velocity is $0.45\text{ m/s}$), keeping pressure drop manageable and giving tiny particles enough residence time inside the mat to stick to fibers.

A common misconception is that a HEPA filter works like a kitchen strainer where holes are smaller than $0.3\ \mu\text{m}$. In reality, the open gaps between HEPA fibers are $5$ to $50\ \mu\text{m}$ wide, roughly $20$ to $150$ times larger than a $0.3\ \mu\text{m}$ particle. If HEPA filters relied on sieving, sub-micron smoke, viruses, and cleanroom aerosols would sail straight through.

> [!tip] Quick fact
> - **HEPA definition (US DOE / IEST-RP-CC001):** Minimum **99.97%** capture efficiency at $0.3\ \mu\text{m}$ (maximum penetration $P = 0.03\%$).
> - **ULPA definition (IEST-RP-CC001):** Minimum **99.999%** capture efficiency at $0.12\ \mu\text{m}$ (maximum penetration $P = 0.001\%$).
> - **European EN 1822 / ISO 29463 classes at MPPS:** **H13** $\ge 99.95\%$ ($P \le 0.05\%$); **H14** $\ge 99.995\%$ ($P \le 0.005\%$); **U15** $\ge 99.9995\%$; **U16** $\ge 99.99995\%$; **U17** $\ge 99.999995\%$.
> - **Why viruses are captured:** Free respiratory viruses ($\sim 0.08$ to $0.12\ \mu\text{m}$) are **easier** for HEPA media to catch than $0.2$ to $0.3\ \mu\text{m}$ particles because Brownian diffusion rises sharply as diameter drops below the MPPS (and viruses also travel inside larger respiratory droplets).
> - **Typical HEPA pressure drop:** Clean $\Delta p \approx 125$ to $250\text{ Pa}$ ($0.5$ to $1.0\text{ in. wg}$); recommended final change-out $\Delta p \approx 500$ to $625\text{ Pa}$ ($2.0$ to $2.5\text{ in. wg}$).

### 2.1 Four mechanical capture mechanisms and the Most Penetrating Particle Size (MPPS)

Once an aerosol particle touches a borosilicate fiber, intermolecular **van der Waals adhesion forces** hold it permanently. The engineering problem is making the particle deviate from its streamline and touch a fiber. Four mechanical mechanisms act in parallel across the fiber mat *(ASHRAE Handbook - HVAC Systems and Equipment; EN 1822)*:

1. **Straining (sieving, $D > 1\ \mu\text{m}$):** Coarse dust larger than the pore opening between neighboring fibers is physically blocked.
2. **Inertial impaction ($D > 0.4\ \mu\text{m}$):** Air streamlines bend sharply around each cylindrical fiber. Heavy particles have too much momentum to follow the curving streamline, drift off-course, and slam into the front of the fiber. Impaction efficiency rises rapidly with both particle diameter and air velocity.
3. **Interception ($D \approx 0.2$ to $0.5\ \mu\text{m}$):** Medium-sized particles follow the streamline closely, but if the streamline passes within one particle radius ($D/2$) of the fiber surface, the edge of the particle grazes the fiber and sticks.
4. **Brownian diffusion ($D < 0.1\ \mu\text{m}$):** Ultra-fine particles are so light that random collisions with surrounding nitrogen and oxygen gas molecules knock them into an erratic zigzag path (Brownian motion). The smaller the particle and the slower the air through the mat, the wider its random walk and the higher the probability that it hits a fiber.

> [!info] Most Penetrating Particle Size (MPPS) and Penetration ($P$)
> **Most Penetrating Particle Size (MPPS)** is the particle diameter at which the combined capture efficiency of a filter medium reaches its minimum (and penetration reaches its peak). Particles larger than the MPPS are caught efficiently by impaction and interception; particles smaller than the MPPS are caught efficiently by Brownian diffusion. For standard pleated fiberglass HEPA media at rated media velocity, MPPS lies between **$0.12\ \mu\text{m}$ and $0.25\ \mu\text{m}$** (historically approximated as $0.3\ \mu\text{m}$ in US DOE/IEST testing).
>
> **Penetration ($P$)** is the fraction of upstream particles that pass through a filter:
> $$P = \frac{C_{\text{down}}}{C_{\text{up}}} = 1 - \eta$$
> For $k$ filters installed in series, total penetration is the product of individual penetrations:
> $$P_{\text{total}} = \prod_{i=1}^{k} P_i = \prod_{i=1}^{k} (1 - \eta_i), \qquad \eta_{\text{total}} = 1 - P_{\text{total}}$$
>
> *(EN 1822-1:2019; ASHRAE)*

![[acv-ch-02-hepa-mpps-curve.webp|480]]
*Panel (a): Single-layer capture efficiency showing how rising interception/impaction and falling Brownian diffusion create the MPPS minimum. Panel (b): Overall filter penetration curves for EN 1822 H13 and H14 HEPA filters versus the US DOE 0.03% at 0.3 um threshold.*

### 2.2 Filter classification standards: IEST-RP-CC001 vs. EN 1822 / ISO 29463

Because penetration at MPPS is the worst-case performance of a filter, modern European and international standards (**EN 1822** and **ISO 29463**) test every HEPA and ULPA filter at its actual measured MPPS rather than a fixed $0.3\ \mu\text{m}$ size. Furthermore, EN 1822 distinguishes between **integral efficiency** (average across the whole filter face) and **local penetration** (checked by scanning every square centimeter for pinholes or frame-glue leaks, allowed up to $5\times$ the integral penetration limit).

| Filter Group | EN 1822 Class | ISO 29463 Equivalent | Min. Integral Efficiency at MPPS | Max. Integral Penetration ($P$) | Max. Local Penetration ($5P$) | Closest US IEST-RP-CC001 Type | Typical Application |
|---|---|---|---|---|---|---|---|
| **EPA** | E10 | ISO 15 E | $85\%$ | $15\%$ | Not scan-tested | -- | Commercial high-grade pre-filtration |
| **EPA** | E11 | ISO 20 E | $95\%$ | $5\%$ | Not scan-tested | -- | Hospital general wards, AHU secondary |
| **EPA** | E12 | ISO 25 E | $99.5\%$ | $0.5\%$ | Not scan-tested | -- | Cleanroom AHU intermediate stage |
| **HEPA** | **H13** | ISO 35 H | $99.95\%$ | $0.05\%$ | $0.25\%$ | Type A / C ($99.97\%$ @ $0.3\ \mu\text{m}$) | Hospital PE/OR, ISO 6 to ISO 8 cleanrooms |
| **HEPA** | **H14** | ISO 45 H | $99.995\%$ | $0.005\%$ | $0.025\%$ | Type D / J ($99.99\%$ @ $0.3\ \mu\text{m}$) | ISO 5 aseptic pharma (GMP Grade A/B) |
| **ULPA** | **U15** | ISO 55 U | $99.9995\%$ | $0.0005\%$ | $0.0025\%$ | Type F ($99.999\%$ @ $0.12\ \mu\text{m}$) | ISO 3 to ISO 4 semiconductor lithography |
| **ULPA** | **U16** | ISO 65 U | $99.99995\%$ | $0.00005\%$ | $0.00025\%$ | Type G ($99.9999\%$ @ $0.12\ \mu\text{m}$) | ISO 2 wafer processing |
| **ULPA** | **U17** | ISO 75 U | $99.999995\%$ | $0.000005\%$ | $0.000025\%$ | -- | ISO 1 ultra-clean mini-environments |

*(Source: EN 1822-1:2019; ISO 29463-1; IEST-RP-CC001)*

### 2.3 Multi-stage filtration trains and fan energy penalty

Never feed raw outdoor air straight into a HEPA filter: coarse road dust and pollen would plug the expensive fiberglass mat in weeks. Cleanroom and hospital AHUs always use a **three-stage filtration train**:
1. **Stage 1 (Pre-filter, MERV 8 / G4):** Captures coarse dust, lint, and insects ($> 3$ to $10\ \mu\text{m}$); cheap, replaced every $1$ to $3$ months.
2. **Stage 2 (Secondary / Bag filter, MERV 13 to 15 / F7 to F9):** Captures fine dust ($0.5$ to $3\ \mu\text{m}$), extending downstream HEPA life to $3$ to $7$ years; replaced every $6$ to $12$ months.
3. **Stage 3 (Terminal HEPA, H13/H14):** Placed right at the room ceiling diffuser (not only in the distant AHU) so any dust dislodged inside downstream supply ducts is still caught before entering the cleanroom or Protective Environment room.

From [[Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation]], the electrical input power consumed by a fan to push volumetric flow $\dot{Q}_v$ across a filter pressure drop $\Delta p_f$ is:

$$\dot{W}_{\text{elec}} = \frac{\dot{Q}_v\,\Delta p_f}{\eta_{\text{fan}}\,\eta_{\text{motor}}}$$

As dust loads a HEPA filter from clean ($\approx 220\text{ Pa}$) to change-out ($\approx 550\text{ Pa}$), fan speed must ramp up via VFD to hold constant airflow, more than doubling the electrical power spent just to push air through the filter bank.

> [!example] Worked Example 2. Multi-Stage Filter Penetration and Annual HEPA Fan Energy Cost
> An air-handling train draws $12.0\text{ m}^3/\text{s}$ of outdoor air carrying $C_{\text{up}} = 1.0 \times 10^7\text{ particles/m}^3$ ($\ge 0.5\ \mu\text{m}$) through three stages in series: a MERV 8 pre-filter ($\eta_1 = 20\%$ at $0.5\ \mu\text{m}$), a MERV 14 secondary bag filter ($\eta_2 = 85\%$ at $0.5\ \mu\text{m}$), and an H13 terminal HEPA filter ($\eta_3 = 99.95\%$ at MPPS). The H13 filter bank runs continuously ($8{,}760\text{ h/yr}$) with a clean pressure drop of $220\text{ Pa}$ and a final change-out drop of $550\text{ Pa}$. Fan total efficiency is $\eta_{\text{fan}} = 72\%$ and motor-drive efficiency is $\eta_{\text{motor}} = 92\%$. Find: (a) the overall filtration efficiency and downstream particle concentration; and (b) the clean, dirty, and average fan electrical power consumed by the HEPA stage alone, plus the annual electricity cost at $\text{PHP } 11.50/\text{kWh}$.
>
> **Basis:** Series penetration model; linear average pressure drop across filter service life; constant airflow held by VFD.
>
> **Step 1. Series penetration and downstream particle count**
> $$P_1 = 1 - 0.20 = 0.80, \qquad P_2 = 1 - 0.85 = 0.15, \qquad P_3 = 1 - 0.9995 = 0.0005$$
> $$P_{\text{total}} = (0.80)(0.15)(0.0005) = 6.00 \times 10^{-5}$$
> $$\eta_{\text{total}} = 1 - 6.00 \times 10^{-5} = 0.999940 = 99.994\%$$
> $$C_{\text{down}} = C_{\text{up}}\,P_{\text{total}} = (1.0 \times 10^7\text{ particles/m}^3)(6.00 \times 10^{-5}) = 600\text{ particles/m}^3$$
>
> **Step 2. Combined fan-motor efficiency and HEPA electrical power**
> $$\eta_{\text{comb}} = \eta_{\text{fan}}\,\eta_{\text{motor}} = (0.72)(0.92) = 0.6624$$
> $$\dot{W}_{\text{clean}} = \frac{(12.0\text{ m}^3/\text{s})(220\text{ Pa})}{0.6624 \times 1{,}000\text{ W/kW}} = 3.99\text{ kW}$$
> $$\dot{W}_{\text{dirty}} = \frac{(12.0\text{ m}^3/\text{s})(550\text{ Pa})}{0.6624 \times 1{,}000\text{ W/kW}} = 9.96\text{ kW}$$
>
> **Step 3. Average annual HEPA fan energy and cost**
> $$\dot{W}_{\text{avg}} = \frac{3.99 + 9.96}{2} = 6.97\text{ kW}$$
> $$E_{\text{yr}} = (6.974\text{ kW})(8{,}760\text{ h/yr}) = 61{,}098\text{ kWh/yr}$$
> $$\text{Annual Cost} = (61{,}098\text{ kWh/yr})(\text{PHP } 11.50/\text{kWh}) = \text{PHP } 702{,}625/\text{yr}$$
>
> **Sanity check:** Selecting a low-pressure-drop mini-pleat HEPA filter that cuts average $\Delta p$ by $80\text{ Pa}$ saves over $\text{PHP } 145{,}000/\text{yr}$ in fan electricity alone, often paying back the higher filter purchase price inside one year.
>
> > [!success] Answer
> > **(a)** $\eta_{\text{total}} = 99.994\%$, $C_{\text{down}} = 600\text{ particles/m}^3$; **(b)** $\dot{W}_{\text{clean}} = 3.99\text{ kW}$, $\dot{W}_{\text{dirty}} = 9.96\text{ kW}$, $\dot{W}_{\text{avg}} = 6.97\text{ kW}$, $E_{\text{yr}} = 61{,}098\text{ kWh/yr}$ ($\text{PHP } 702{,}625/\text{yr}$).

---

## 3. Cleanroom airflow patterns and contamination decay

Filtering the supply air to 99.995% cleanliness does not guarantee a clean room if shed skin flakes and tool aerosols linger in stagnant eddies around the workbench. Once clean air leaves the ceiling HEPA diffuser, its job is either to **sweep** particles straight down and out before they drift sideways, or to **dilute** room air continuously until steady-state concentration stays below the ISO limit.

ISO 14644-4 divides cleanroom airflow into three physical regimes:
- **Unidirectional (laminar) airflow (ISO 1 to ISO 5):** Ceiling HEPA or ULPA filters cover $80\%$ to $100\%$ of the ceiling (or one entire wall in horizontal crossflow) and push air in parallel streamlines at **$0.36$ to $0.54\text{ m/s}$** ($70$ to $106\text{ fpm}$, nominal $0.45\text{ m/s}$) straight down to a perforated raised floor. Because air acts like a moving piston, particles shed by an operator are swept downward within seconds rather than mixing across the room. Notice that ISO 5 and cleaner zones are sized by **face velocity**, not by ACH.
- **Non-unidirectional (turbulent / dilution) airflow (ISO 6 to ISO 9):** Ceiling terminal HEPA diffusers cover $5\%$ to $40\%$ of the ceiling and discharge mixing jets that dilute room contaminants before exiting through **low-wall return grilles** located $150$ to $300\text{ mm}$ above the floor on opposite perimeter walls. Low returns pull heavy particles downward instead of lifting them back past the breathing and work zone.
- **Mixed (hybrid) airflow:** Places a local ISO 5 unidirectional hood or restricted-access barrier system (RABS) directly over the critical open process (such as vial filling or wafer loading) inside an ISO 7 non-unidirectional background room, cutting fan energy by $60\%$ to $80\%$ compared to making the entire room ISO 5.

> [!tip] Quick fact
> - **Unidirectional velocity standard (EU GMP Annex 1 / ISO 14644-4):** $0.45\text{ m/s} \pm 20\%$ ($0.36$ to $0.54\text{ m/s}$, or $70$ to $106\text{ fpm}$) at working height.
> - **Typical non-unidirectional ACH ranges:** ISO 8 = $10$ to $25\text{ ACH}$ (USP `<797>` min $20\text{ ACH}$); ISO 7 = $30$ to $60\text{ ACH}$ (USP `<797>` min $30\text{ ACH}$); ISO 6 = $90$ to $180\text{ ACH}$.
> - **ISO 14644-3 100:1 recovery time (ideal mixing):** $t_{100} = \dfrac{4.605}{\text{ACH}} \times 60 = \dfrac{276.3}{\text{ACH}}\text{ min}$ (at $20\text{ ACH}$, $t_{100} = 13.8\text{ min}$; EU GMP Annex 1 recommends $15$ to $20\text{ min}$ clean-up).
> - **CDC airborne purge constants:** Multiply $\dfrac{60}{\text{ACH}}$ by **$4.605$** for **99% removal** ($100:1$) and by **$6.908$** for **99.9% removal** ($1{,}000:1$).

### 3.1 Well-mixed particle mass balance and contamination decay

Consider a non-unidirectional room of volume $V$ ($\text{m}^3$) receiving HEPA-filtered supply airflow $\dot{Q}_v$ ($\text{m}^3/\text{s}$) with negligible upstream particle count ($C_{\text{sup}} \approx 0$). Inside the room, operators and equipment generate particles at total rate $G$ (particles/s). Accounting for imperfect room mixing through the **Air Change Effectiveness** ($\varepsilon$, also called ventilation effectiveness; $\varepsilon = 1.0$ for ideal complete mixing, $0.7$ to $0.9$ in real turbulent rooms with short-circuiting), conservation of particles gives a first-order linear ODE:

$$V \frac{dC}{dt} = G - \varepsilon\,\dot{Q}_v\,C(t)$$

Setting $\frac{dC}{dt} = 0$ yields the **steady-state operational particle concentration**:

$$C_{\text{ss}} = \frac{G}{\varepsilon\,\dot{Q}_v}$$

Notice the scaling consequence: cutting personnel shedding $G$ in half (by upgrading to better cleanroom coveralls) cuts $C_{\text{ss}}$ in half at **zero extra fan power**, whereas doubling $\dot{Q}_v$ raises fan power by $2^3 = 8\times$!

When a contamination event ends ($G = 0$, initial concentration $C_0$), integrating the homogeneous ODE gives exponential decay:

$$C(t) = C_0 \exp\!\left(-\frac{\varepsilon\,\dot{Q}_v}{V}\,t\right) = C_0 \exp\!\left(-\varepsilon\,\text{ACH}\,\frac{t_{\text{min}}}{60}\right)$$

where $\text{ACH} = \dfrac{3{,}600\,\dot{Q}_v}{V}$ (with $\dot{Q}_v$ in $\text{m}^3/\text{s}$ and $V$ in $\text{m}^3$, or $\text{ACH} = \dfrac{60\,Q_{\text{cfm}}}{V_{\text{ft}^3}}$). Solving for the time $t_{\text{min}}$ (in minutes) required to reach fractional removal efficiency $E = 1 - C/C_0$:

$$t_{\text{min}} = \frac{-\ln(1 - E)}{\varepsilon\,\text{ACH}} \times 60$$

*(ISO 14644-3:2019, Annex B; CDC Guidelines, Appendix B, Table B.1, p. 119)*

- For **99% removal** ($C/C_0 = 0.01$, ISO 14644-3 **100:1 recovery time**): $-\ln(0.01) = \ln(100) = 4.6052 \implies t_{100} = \dfrac{276.3}{\varepsilon\,\text{ACH}}\text{ min}$.
- For **99.9% removal** ($C/C_0 = 0.001$, CDC **1,000:1 purge**): $-\ln(0.001) = \ln(1{,}000) = 6.9078 \implies t_{1000} = \dfrac{414.5}{\varepsilon\,\text{ACH}}\text{ min}$.

| Cleanroom / Hospital ACH | 99% Removal Time ($t_{100}$, $\varepsilon=1$) | 99.9% Removal Time ($t_{1000}$, $\varepsilon=1$) | Typical Application |
|---:|---:|---:|---|
| $2$ | $138.2\text{ min}$ | $207.2\text{ min}$ | General ward / low-ventilation room |
| $4$ | $69.1\text{ min}$ | $103.6\text{ min}$ | Standard exam room (ASHRAE 170) |
| $6$ | $46.1\text{ min}$ | $69.1\text{ min}$ | Existing AIIR / critical care ICU |
| $12$ | $23.0\text{ min}$ | $34.5\text{ min}$ | New AIIR / PE isolation room (ASHRAE 170) |
| $20$ | $13.8\text{ min}$ | $20.7\text{ min}$ | Operating Room (ASHRAE 170) / ISO 8 (USP `<797>`) |
| $30$ | $9.2\text{ min}$ | $13.8\text{ min}$ | ISO 7 minimum (USP `<797>`) |
| $60$ | $4.6\text{ min}$ | $6.9\text{ min}$ | High-activity ISO 7 cleanroom |

*(Computed from $t_{\text{min}} = -\ln(1-E)\cdot 60/\text{ACH}$; matches CDC Table B.1 to the nearest minute)*

![[acv-ch-03-airflow-decay-curves.webp|480]]
*Panel (a): Physical flow comparison between ISO 1-5 unidirectional downflow and ISO 6-8 non-unidirectional dilution flow with low-wall returns. Panel (b): Semilog airborne particle decay curves for 6 to 60 ACH showing 99% (100:1) and 99.9% (1000:1) purge thresholds.*

> [!example] Worked Example 3. ISO 7 Cleanroom Particle Balance, Required ACH, and 100:1 Recovery Time
> An ISO Class 7 medical-device assembly cleanroom measures $10.0\text{ m} \times 8.0\text{ m} \times 3.0\text{ m}$ ($V = 240\text{ m}^3$). During full operation, 8 gowned operators each generate $2.5 \times 10^6\text{ particles/min}$ ($\ge 0.5\ \mu\text{m}$) and assembly equipment generates $4.0 \times 10^6\text{ particles/min}$. Supply air passes through H13 terminal HEPA filters ($C_{\text{sup}} \approx 0$) and room air change effectiveness is $\varepsilon = 0.85$. To maintain a safety factor of $2.0$ below the ISO 7 limit ($352{,}000\text{ particles/m}^3$), find: (a) the minimum required supply airflow $\dot{Q}_{\text{req}}$ and minimum $\text{ACH}$; (b) the actual operational concentration $C_{\text{ss}}$ if the system is sized to a round design rate of $45\text{ ACH}$; and (c) the realistic 100:1 ISO 14644-3 recovery time at $45\text{ ACH}$ with $\varepsilon = 0.85$.
>
> **Basis:** Well-mixed single-zone mass balance with $C_{\text{sup}} = 0$ and $\varepsilon = 0.85$.
>
> **Step 1. Total particle generation rate $G$ and target concentration $C_{\text{target}}$**
> $$G = \frac{8(2.5 \times 10^6) + 4.0 \times 10^6}{60\text{ s/min}} = \frac{2.40 \times 10^7\text{ particles/min}}{60\text{ s/min}} = 4.00 \times 10^5\text{ particles/s}$$
> $$C_{\text{target}} = \frac{352{,}000\text{ particles/m}^3}{2.0} = 176{,}000\text{ particles/m}^3$$
>
> **Step 2. Minimum supply airflow and ACH**
> $$\dot{Q}_{\text{req}} = \frac{G}{\varepsilon\,C_{\text{target}}} = \frac{4.00 \times 10^5\text{ particles/s}}{(0.85)(176{,}000\text{ particles/m}^3)} = 2.674\text{ m}^3/\text{s}\; (9{,}626\text{ m}^3/\text{h})$$
> $$\text{ACH}_{\text{req}} = \frac{9{,}626\text{ m}^3/\text{h}}{240\text{ m}^3} = 40.1\text{ ACH}$$
>
> **Step 3. Design operational concentration at $45\text{ ACH}$**
> $$\dot{Q}_{\text{des}} = \frac{(45\text{ h}^{-1})(240\text{ m}^3)}{3{,}600\text{ s/h}} = 3.00\text{ m}^3/\text{s}$$
> $$C_{\text{ss}} = \frac{4.00 \times 10^5\text{ particles/s}}{(0.85)(3.00\text{ m}^3/\text{s})} = 156{,}863\text{ particles/m}^3 < 176{,}000\text{ particles/m}^3$$
>
> **Step 4. ISO 14644-3 100:1 recovery time**
> $$t_{100} = \frac{\ln(100)}{\varepsilon\,\text{ACH}_{\text{des}}} \times 60 = \frac{4.6052}{(0.85)(45)} \times 60 = 7.22\text{ min}$$
> (Under ideal mixing $\varepsilon = 1.0$, $t_{100}$ would be $6.14\text{ min}$; imperfect mixing adds $18\%$ to recovery time.)
>
> > [!success] Answer
> > **(a)** $\dot{Q}_{\text{req}} = 2.67\text{ m}^3/\text{s}$ ($40.1\text{ ACH}$); **(b)** $C_{\text{ss}} = 156{,}863\text{ particles/m}^3$ at $45\text{ ACH}$; **(c)** $t_{100} = 7.22\text{ min}$ (well within the $15$ to $20\text{ min}$ GMP clean-up guideline).

---

## 4. Room pressurization physics and airlock cascades

Every cleanroom or hospital isolation ward has leakage paths around door undercuts, frame clearances, light-fixture joints, electrical conduits, and ceiling seams. A room holds a steady **positive pressure** ($p_{\text{room}} > p_{\text{corridor}}$) only when supply airflow exceeds total return plus exhaust airflow ($\dot{Q}_s > \dot{Q}_e$), forcing the excess air $\Delta \dot{Q} = \dot{Q}_s - \dot{Q}_e$ outward through every envelope crack. Conversely, a **negative pressure** room exhausts more air than it supplies ($\dot{Q}_e > \dot{Q}_s$), pulling $\Delta \dot{Q} = \dot{Q}_e - \dot{Q}_s$ inward from the corridor so airborne pathogens or toxic fumes cannot escape.

> [!tip] Quick fact
> - **Pressurization law:** Room static differential pressure $\Delta p$ depends strictly on the **airflow offset** $\Delta \dot{Q} = |\dot{Q}_s - \dot{Q}_e|$ and the **envelope leakage area** $A_L$, **not** on the room's total ACH.
> - **Typical pressure targets:** Hospital isolation rooms (ASHRAE 170) require $|\Delta p| \ge 2.5\text{ Pa}$ ($0.01\text{ in. wg}$); cleanroom class boundaries (ISO 14644-4 / EU GMP) typically hold **$10$ to $15\text{ Pa}$** ($0.04$ to $0.06\text{ in. wg}$).
> - **Square-law penalty of leaky walls:** Doubling the leakage area $A_L$ at a fixed airflow offset $\Delta \dot{Q}$ cuts the room differential pressure to **one-fourth** ($\Delta p \propto 1/A_L^2$).
> - **Door-opening limit:** Opening a standard $0.9\text{ m} \times 2.1\text{ m}$ door ($1.89\text{ m}^2$) drops room $\Delta p$ to near zero; containment across open doors requires interlocked **airlocks**.

### 4.1 Orifice crack-leakage equation

Air squeezing through a thin door undercut or perimeter crack accelerates like flow through a sharp-edged orifice. Applying Bernoulli's equation with a **discharge coefficient** $C_D$ ($C_D \approx 0.60$ to $0.65$ for sharp-edged architectural cracks; ASHRAE Handbook also tabulates an **Effective Leakage Area** $\text{ELA} = C_D A_L$ where $C_D$ is folded into the area):

$$\Delta \dot{Q} = C_D\,A_L \sqrt{\frac{2\,\Delta p}{\rho}}$$

*(ASHRAE HVAC Design Manual for Hospitals and Clinics, 2nd ed., Ch. 8, pp. 152-154)*

Rearranging for differential pressure $\Delta p$ (in Pa) or leakage area $A_L$ (in $\text{m}^2$) at standard air $\rho = 1.2\text{ kg/m}^3$:

$$\Delta p = \frac{\rho}{2}\left(\frac{\Delta \dot{Q}}{C_D\,A_L}\right)^2, \qquad \Delta \dot{Q}\;(\text{m}^3/\text{s}) = 1.291\,C_D\,A_L\sqrt{\Delta p\;\text{(Pa)}}$$

In USCS units ($\Delta Q$ in cfm, $A_L$ in $\text{ft}^2$, $\Delta p$ in $\text{in. wg}$, standard air $\rho = 0.075\text{ lb/ft}^3$):

$$\Delta Q\;(\text{cfm}) = 4{,}005\,C_D\,A_L\,(\text{ft}^2)\sqrt{\Delta p\;(\text{in. wg})}$$

Using $C_D = 0.65$, the USCS working shortcut becomes $\Delta Q \approx 2{,}603\,A_L\sqrt{\Delta p}$, and the SI shortcut becomes $\Delta \dot{Q} \approx 0.839\,A_L\sqrt{\Delta p}$ ($\text{m}^3/\text{s}$).

> [!note] Convention flag: $C_D = 0.65$ vs. Effective Leakage Area ($C_D = 1.0$)
> Some ASHRAE infiltration tables quote **Effective Leakage Area (ELA)** already referenced to $C_D = 1.0$ (meaning $\text{ELA} = 0.65\,A_{\text{actual}}$). Always check whether a problem gives **physical geometric crack area** $A_L$ (multiply by $C_D \approx 0.65$) or **effective leakage area** $\text{ELA}$ (set $C_D = 1.0$).

### 4.2 Door-opening transients and airlock architectures

When someone swings open a $0.90\text{ m} \times 2.10\text{ m}$ door, the opening area jumps from $\sim 0.02\text{ m}^2$ (closed crack) to $1.89\text{ m}^2$ (nearly a $100\times$ increase). Because $\Delta p \propto 1/A^2$, room pressure drops instantaneously by a factor of $10{,}000$, and the walking wake of the person plus any $1$ to $2{}^\circ\text{C}$ temperature difference across the doorway can drag contaminated air backward into the clean zone. Holding a $0.25\text{ m/s}$ ($50\text{ fpm}$) protective velocity across an open single door would demand $(1.89\text{ m}^2)(0.25\text{ m/s}) = 473\text{ L/s}$ ($1{,}000\text{ cfm}$) of extra offset air per door.

To avoid wasting huge offset airflows, critical cleanrooms and isolation suites use **airlocks** (small vestibules with electrically interlocked doors so only one door opens at a time). Three distinct airlock pressure architectures serve different contamination goals *(ISO 14644-4; EU GMP Annex 1)*:

| Airlock Type | Pressure Profile (Cleanroom $\to$ Airlock $\to$ Corridor) | Airflow Direction | Primary Engineering Purpose |
|---|---|---|---|
| **Cascade Airlock** | $+30\text{ Pa} \to +15\text{ Pa} \to 0\text{ Pa}$ | Cleanroom $\to$ Airlock $\to$ Corridor | Standard semiconductor and non-hazardous sterile cleanrooms; prevents dirty corridor air from entering |
| **Bubble Airlock** | $+15\text{ Pa} \to +30\text{ Pa} \to 0\text{ Pa}$ | Airlock $\to$ Both Cleanroom and Corridor | Dual barrier (clean HEPA air in the airlock blocks corridor dust from entering AND blocks room aerosols from exiting); used in potent pharma and Combo AII/PE suites |
| **Sink Airlock** | $+15\text{ Pa} \to -15\text{ Pa} \to 0\text{ Pa}$ | Both Cleanroom and Corridor $\to$ Airlock (100% exhaust) | High-potency / cytotoxic / biosafety containment; traps hazardous dust inside the airlock and exhausts it through bag-in/bag-out HEPA filters |

![[acv-ch-04-pressurization-leakage.webp|480]]
*Panel (a): Required supply-exhaust airflow offset versus differential pressure for tight, moderate, and leaky room envelopes ($C_D = 0.65$, $\rho = 1.2\text{ kg/m}^3$). Panel (b): Pressure steps and directional airflow arrows for Cascade, Bubble, and Sink airlocks.*

> [!example] Worked Example 4. Cleanroom Crack Leakage Area, Offset Airflow, and Gasket Failure
> An ISO 7 cleanroom is held at $\Delta p = +15.0\text{ Pa}$ relative to adjacent spaces. Its closed envelope contains: (1) one personnel door ($0.90\text{ m}$ wide $\times 2.10\text{ m}$ high) with a $6\text{ mm}$ undercut and $3\text{ mm}$ perimeter gap along both sides and top; (2) one double equipment door ($1.80\text{ m}$ total width $\times 2.10\text{ m}$ high) with a $6\text{ mm}$ undercut, $3\text{ mm}$ perimeter gap, and $3\text{ mm}$ center meeting-stile gap; and (3) estimated wall/ceiling penetration leakage of $0.010\text{ m}^2$. Using $C_D = 0.65$ and $\rho = 1.2\text{ kg/m}^3$, determine: (a) total geometric leakage area $A_L$; (b) required supply-minus-return airflow offset $\Delta \dot{Q}$ in $\text{L/s}$ and $\text{cfm}$; and (c) the resulting room pressure if worn door seals double $A_L$ while $\Delta \dot{Q}$ stays fixed.
>
> **Basis:** Sharp-edged orifice crack-leakage model at standard air density $\rho = 1.2\text{ kg/m}^3$.
>
> **Step 1. Geometric leakage area $A_L$**
> $$A_{\text{door 1}} = (0.90\text{ m})(0.006\text{ m}) + (2 \times 2.10 + 0.90\text{ m})(0.003\text{ m}) = 0.00540 + 0.01530 = 0.02070\text{ m}^2$$
> $$A_{\text{door 2}} = (1.80\text{ m})(0.006\text{ m}) + (2 \times 2.10 + 1.80 + 2.10\text{ m})(0.003\text{ m}) = 0.01080 + 0.02430 = 0.03510\text{ m}^2$$
> $$A_L = 0.02070 + 0.03510 + 0.01000 = 0.06580\text{ m}^2\; (658\text{ cm}^2)$$
>
> **Step 2. Required airflow offset $\Delta \dot{Q}$ at $+15.0\text{ Pa}$**
> $$\Delta \dot{Q} = C_D\,A_L \sqrt{\frac{2\,\Delta p}{\rho}} = (0.65)(0.06580\text{ m}^2)\sqrt{\frac{2(15.0\text{ Pa})}{1.2\text{ kg/m}^3}}$$
> $$\Delta \dot{Q} = (0.04277\text{ m}^2)(5.00\text{ m/s}) = 0.2139\text{ m}^3/\text{s} = 213.9\text{ L/s}$$
> $$\Delta Q_{\text{cfm}} = (0.2139\text{ m}^3/\text{s})(2{,}118.88\text{ cfm}/(\text{m}^3/\text{s})) = 453\text{ cfm}$$
>
> **Step 3. Pressure drop when $A_L$ doubles to $2 A_L = 0.1316\text{ m}^2$ at fixed $\Delta \dot{Q}$**
> $$\Delta p_{\text{new}} = \frac{\rho}{2}\left(\frac{\Delta \dot{Q}}{C_D\,(2 A_L)}\right)^2 = \frac{15.0\text{ Pa}}{2^2} = 3.75\text{ Pa}$$
>
> > [!success] Answer
> > **(a)** $A_L = 0.0658\text{ m}^2$; **(b)** $\Delta \dot{Q} = 214\text{ L/s}$ ($453\text{ cfm}$); **(c)** $\Delta p$ drops from $+15.0\text{ Pa}$ to $+3.75\text{ Pa}$, which falls below the $10\text{ Pa}$ cleanroom alarm threshold.

---

## 5. Hospital isolation pressurization and ASHRAE Standard 170

In a hospital ward, HVAC is a life-safety infection control barrier. Reversing the sign of a $2.5\text{ Pa}$ differential pressure is not a minor commissioning snag: a positively pressurized tuberculosis room blows infectious droplet nuclei straight into the nursing corridor, while a negatively pressurized bone-marrow transplant room sucks airborne *Aspergillus* mold spores from ceiling plenums onto a patient with zero immune defense.

**ANSI/ASHRAE/ASHE Standard 170-2021** (*Ventilation of Health Care Facilities*) governs hospital air-change rates, filtration stages, temperature/humidity bands, and pressure relationships worldwide, and the **Philippine Department of Health (DOH)** hospital infection-control guidelines adopt its core isolation criteria ($|\Delta p| \ge 2.5\text{ Pa}$, $\ge 12\text{ ACH}$ for negative-pressure isolation rooms, direct outdoor exhaust).

> [!tip] Quick fact
> - **ASHRAE 170 pressure floor:** Minimum $|\Delta p| = \mathbf{2.5\text{ Pa}}$ ($\mathbf{0.01\text{ in. wg}}$) across the boundary of every AIIR, PE room, and Operating Room.
> - **ASHRAE 170 ACH measurement rule:** Minimum total ACH is computed from **supply airflow** for positive-pressure rooms (PE, OR) and from **exhaust airflow** for negative-pressure rooms required to exhaust 100% to outdoors (AIIR). Never add supply and exhaust together!
> - **No polarity-switching controls:** ASHRAE 170 explicitly **prohibits** HVAC controls that flip an isolation room back and forth between positive and negative pressure (human error during mode switching has caused fatal outbreaks).
> - **Operating Room humidity update (ASHRAE 170-2021):** Design relative humidity is **$20\%$ to $60\%\text{ RH}$** (lowered from $30\%$ in earlier editions) at **$20$ to $24{}^\circ\text{C}$** ($68$ to $75{}^\circ\text{F}$).

### 5.1 ASHRAE Standard 170-2021 Table 7-1 design matrix

| Hospital Space | Pressure vs. Adjacent | Min. Outdoor ACH | Min. Total ACH | All Air Exhausted Directly Outdoors? | Recirculation via Room Units? | Temp (${}^\circ\text{C}$) | RH (%) | Terminal / Final Filtration |
|---|---|---:|---:|---|---|---|---|---|
| **AIIR (Airborne Infection Isolation)** | **Negative** ($\le -2.5\text{ Pa}$) | $2$ | $12$ (new) / $6$ (existing) | **Yes (100%)** | No (unless HEPA retrofit) | $21\text{--}24$ | $\le 60$ | MERV 8 + MERV 14 supply; HEPA on exhaust if discharge is near intakes |
| **PE (Protective Environment)** | **Positive** ($\ge +2.5\text{ Pa}$) | $2$ | $12$ | No | No | $21\text{--}24$ | $\le 60$ | MERV 8 + MERV 14 + **Terminal HEPA** ($\ge 99.97\%$ @ $0.3\ \mu\text{m}$) |
| **Combo AII / PE Room** | **Positive to corridor, negative to bubble anteroom** (or neg-anteroom) | $2$ | $12$ | **Yes (100%)** | No | $21\text{--}24$ | $\le 60$ | **Terminal HEPA** supply + HEPA exhaust (if needed) + **2 pressure monitors** |
| **AII / PE Anteroom** | Depends on suite type | -- | $10$ | Yes (for AII) | No | -- | -- | Matches parent suite |
| **Operating Room (Class 2 & 3)** | **Positive** ($\ge +2.5\text{ Pa}$) | $4$ | $20$ | No | No | $20\text{--}24$ | $20\text{--}60$ | MERV 8 + MERV 14/16 (HEPA recommended for orthopedic / transplant) |
| **Patient Toilet (in AIIR)** | **Negative** to AIIR | -- | $10$ | **Yes (100%)** | No | -- | -- | Direct exhaust |

*(Source: ANSI/ASHRAE/ASHE Standard 170-2021, Table 7-1, pp. 19-24; Sec. 6.4 and 7.2)*

### 5.2 Architectural and airflow details that make isolation work

- **AIIR (Negative pressure) exhaust placement:** Supply air enters from ceiling diffusers near the room entrance (clean side, where nurses stand), sweeps across the room, and exits through a **low-wall exhaust grille mounted directly behind or beside the head of the patient's bed** ($150$ to $300\text{ mm}$ above the floor). Placing the exhaust near the patient's head captures infectious aerosols before they mix across the staff zone. Exhaust ductwork is kept under negative pressure inside the building by placing the exhaust fan on the roof, discharging vertically at $\ge 3\text{ m}$ ($10\text{ ft}$) above the roof deck and well clear of outdoor air intakes (compare with the PSME Code $6.1\text{ m}$ / $20\text{ ft}$ exhaust clearance from [[Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation]]). ASHRAE 170 Section 6.5.2 also restricts rotary energy recovery wheels on AIIR exhaust to prevent cross-leakage of pathogens back into supply air.
- **PE (Positive pressure) room:** Terminal HEPA filters sit in the ceiling directly over the patient bed and direct clean air downward and outward toward the door and toilet. Walls must extend full-height from floor slab to structural deck above the ceiling, with every conduit and medical-gas outlet caulked airtight.
- **Combination AII/PE room (immunocompromised patient carrying an airborne infection):** Uses a **mandatory anteroom** in either a **bubble configuration** (anteroom at $+5.0\text{ Pa}$, room at $+2.5\text{ Pa}$, corridor at $0\text{ Pa}$ so HEPA-filtered anteroom air flows both into the room and out to the corridor) or a **sink configuration** (anteroom negative to both room and corridor). ASHRAE 170 mandates **two permanently installed continuous differential pressure monitors** (room-to-anteroom and anteroom-to-corridor).
- **Operating Room (OR) laminar array:** Primary supply diffusers form a unified non-aspirating downward array directly above the surgical table covering at least the table footprint plus $305\text{ mm}$ ($12\text{ in.}$) on each side, delivering **$127$ to $178\text{ L/s}\cdot\text{m}^2$** ($25$ to $35\text{ cfm/ft}^2$, equivalent to $0.13$ to $0.18\text{ m/s}$ average array velocity). At least **two low-wall return grilles** sit on opposite walls to pull the sterile plume smoothly outward without swirling back onto the surgical wound.

![[acv-ch-05-hospital-isolation-layouts.webp|480]]
*Architectural pressure and airflow schematics under ASHRAE Standard 170-2021: (a) AIIR negative-pressure suite, (b) PE positive-pressure suite, (c) Combination AII/PE with bubble anteroom, and (d) Operating Room unidirectional diffuser array with opposite low-wall returns.*

> [!example] Worked Example 5. ASHRAE 170 Sizing and CDC Purge Time for a Hospital AIIR Suite
> A new hospital Airborne Infection Isolation Room (AIIR) measures $4.5\text{ m} \times 4.0\text{ m} \times 2.8\text{ m}$ ($V_{\text{room}} = 50.4\text{ m}^3$) with an attached private toilet measuring $2.0\text{ m} \times 1.8\text{ m} \times 2.8\text{ m}$ ($V_{\text{toilet}} = 10.08\text{ m}^3$). The closed patient-room boundary to the anteroom/corridor has a geometric leakage area $A_L = 0.055\text{ m}^2$ ($C_D = 0.65$, $\rho = 1.2\text{ kg/m}^3$). Design the suite airflows per ASHRAE Standard 170-2021 by finding: (a) minimum required patient-room exhaust ($12\text{ ACH}$), minimum outdoor air ($2\text{ ACH}$), and minimum toilet exhaust ($10\text{ ACH}$); (b) minimum infiltration offset needed to hold $-2.5\text{ Pa}$; (c) actual room differential pressure and room ACH if you select $\dot{Q}_{e,\text{room}} = 180\text{ L/s}$, $\dot{Q}_{e,\text{toilet}} = 30\text{ L/s}$, and $\dot{Q}_{s,\text{room}} = 110\text{ L/s}$; and (d) the CDC 99% and 99.9% airborne purge wait times between patients.
>
> **Basis:** ASHRAE Standard 170-2021 Table 7-1 (exhaust governs ACH for AIIR); CDC Appendix B perfect-mixing decay ($\varepsilon = 1.0$).
>
> **Step 1. Minimum ASHRAE 170 airflows**
> $$\dot{Q}_{e,\text{room,min}} = \frac{(12\text{ h}^{-1})(50.4\text{ m}^3)}{3{,}600\text{ s/h}} \times 1{,}000\text{ L/m}^3 = 168.0\text{ L/s}$$
> $$\dot{Q}_{\text{OA,min}} = \frac{(2\text{ h}^{-1})(50.4\text{ m}^3)}{3{,}600\text{ s/h}} \times 1{,}000\text{ L/m}^3 = 28.0\text{ L/s}$$
> $$\dot{Q}_{e,\text{toilet,min}} = \frac{(10\text{ h}^{-1})(10.08\text{ m}^3)}{3{,}600\text{ s/h}} \times 1{,}000\text{ L/m}^3 = 28.0\text{ L/s}$$
>
> **Step 2. Minimum inward infiltration offset for $-2.5\text{ Pa}$**
> $$\Delta \dot{Q}_{2.5} = C_D\,A_L\sqrt{\frac{2\,\Delta p}{\rho}} = (0.65)(0.055\text{ m}^2)\sqrt{\frac{2(2.5\text{ Pa})}{1.2\text{ kg/m}^3}} = 0.0730\text{ m}^3/\text{s} = 73.0\text{ L/s}$$
>
> **Step 3. Check selected suite balance ($\dot{Q}_{e,\text{total}} = 180 + 30 = 210\text{ L/s}$, $\dot{Q}_{s,\text{room}} = 110\text{ L/s}$)**
> Net inward leakage from anteroom into the AIIR suite across the patient-room envelope:
> $$\Delta \dot{Q}_{\text{suite}} = \dot{Q}_{e,\text{total}} - \dot{Q}_{s,\text{room}} = 210 - 110 = 100.0\text{ L/s}\; (0.100\text{ m}^3/\text{s})$$
> (Of this, $30\text{ L/s}$ continues under the toilet door to keep the toilet negative to the patient room, and $180\text{ L/s}$ leaves via the patient-room exhaust.)
> $$\Delta p_{\text{actual}} = \frac{1.2\text{ kg/m}^3}{2}\left(\frac{0.100\text{ m}^3/\text{s}}{(0.65)(0.055\text{ m}^2)}\right)^2 = 4.69\text{ Pa}\; (\text{held at }-4.69\text{ Pa} \le -2.5\text{ Pa})$$
> $$\text{ACH}_{\text{room}} = \frac{(180\text{ L/s})(3.6)}{50.4\text{ m}^3} = 12.86\text{ ACH} \ge 12\text{ ACH}$$
>
> **Step 4. CDC airborne removal wait times at $12.86\text{ ACH}$**
> $$t_{99} = \frac{276.3}{12.86} = 21.5\text{ min}, \qquad t_{99.9} = \frac{414.5}{12.86} = 32.2\text{ min}$$
>
> > [!success] Answer
> > **(a)** Min room exhaust $= 168\text{ L/s}$, min OA $= 28.0\text{ L/s}$, min toilet exhaust $= 28.0\text{ L/s}$; **(b)** $\Delta \dot{Q}_{\min} = 73.0\text{ L/s}$; **(c)** $\Delta p = -4.69\text{ Pa}$ and $12.86\text{ ACH}$ (both pass ASHRAE 170 with safety margin); **(d)** $21.5\text{ min}$ for 99% removal and $32.2\text{ min}$ for 99.9% removal.

---

## 6. Decoupled cleanroom HVAC architecture and controls

Suppose you tried to condition a $360\text{ m}^3$ ISO 6 cleanroom running at $120\text{ ACH}$ ($12.0\text{ m}^3/\text{s}$) using one conventional comfort AHU. Pushing $12\text{ m}^3/\text{s}$ through $40\text{ m}$ of sheet-metal trunk duct, a deep wet dehumidifying coil, and terminal HEPA filters would create over $1{,}200\text{ Pa}$ of fan static pressure, waste enormous shaft power, and require ducts too large to fit above the ceiling.

Modern cleanrooms solve this problem through **decoupled HVAC architecture** *(ASHRAE Handbook - HVAC Applications, Clean Spaces)*:
1. **Make-Up Air Unit (MAU):** Handles **only** the outdoor air needed to replace process exhaust plus pressurization leakage (typically $10\%$ to $20\%$ of total recirculation flow). Because outdoor air in tropical climates like the Philippines carries almost all the latent moisture load ($W_{\text{oa}} \approx 0.019\text{ kg/kg}$), the MAU contains the deep wet cooling/dehumidifying coil (or desiccant wheel) that sets the room's **dew point**, plus pre-filters, secondary filters, and reheat.
2. **Ceiling Fan Filter Units (FFUs) and Dry Sensible Cooling Coils:** Modular motorized HEPA units mounted directly across the ceiling grid pull air from a pressurized overhead plenum and push it straight down into the room at low static pressure ($250$ to $400\text{ Pa}$ total across the short local loop). Return air flows up vertical wall shafts through **dry sensible cooling coils** (chilled water supplied at $12$ to $14{}^\circ\text{C}$, safely **above** the room dew point of $\sim 8.5{}^\circ\text{C}$) that strip out process equipment heat, lighting heat, and fan heat without condensing water or growing mold in the return shafts.

> [!tip] Quick fact
> - **Motor-in-airstream fan heat:** Because ceiling FFU motors sit directly inside the recirculated airstream, **100% of their electrical input power** ($\dot{W}_{\text{elec}} = \dot{Q}_v\,\Delta p / \eta_{\text{comb}}$) enters the cleanroom as a sensible cooling load.
> - **Fan temperature rise:** $\Delta T_{\text{fan}} = \dfrac{\dot{W}_{\text{elec}}}{\rho\,\dot{Q}_v\,c_p} = \dfrac{\Delta p}{\rho\,c_p\,\eta_{\text{comb}}}$ (at $\Delta p = 350\text{ Pa}$ and $\eta_{\text{comb}} = 0.55$, $\Delta T_{\text{fan}} \approx 0.53{}^\circ\text{C}$ on every single pass!).
> - **Dry coil rule:** Return-shaft sensible coils run with chilled water **above room dew point** ($12$ to $14{}^\circ\text{C}$ supply) so zero condensation forms inside the cleanroom plenum.
> - **Best pressurization control:** **Volumetric airflow tracking** via fast-acting pressure-independent **Venturi air valves** (response $< 1\text{ s}$) paired with a slow differential-pressure trim loop prevents wild damper hunting when doors open.

### 6.1 Pressurization control strategies

Keeping $\Delta p$ stable when process fume hoods cycle or doors open requires choosing the right control loop:
1. **Direct Differential Pressure Control:** A room pressure transducer modulates the supply or exhaust damper directly to hold $\Delta p_{\text{set}}$. Weakness: when a door opens, $\Delta p$ drops to $0\text{ Pa}$, causing the controller to slam the damper wide open; when the door closes, a violent pressure spike slams the door or trips alarms unless a door-contact switch freezes the loop.
2. **Volumetric Airflow Tracking (Offset Control):** Pressure-independent **Venturi air valves** (spring-loaded cones inside calibrated throats that mechanically maintain constant flow even if upstream duct static pressure shifts) measure exact supply and exhaust flows and hold $\dot{Q}_s - \dot{Q}_e = \Delta \dot{Q}_{\text{set}}$ continuously. Opening a door does not confuse the valves, and pressure recovers smoothly within $1$ to $2$ seconds after the door latches.
3. **Cascade Control (Best Practice):** Uses volumetric airflow tracking as the fast inner loop, while a slow outer $\Delta p$ sensor trims $\Delta \dot{Q}_{\text{set}}$ over minutes to compensate for gradual filter loading or seasonal envelope changes.

![[acv-ch-06-cleanroom-hvac-architecture.webp|480]]
*Decoupled cleanroom HVAC architecture separating outdoor-air latent dehumidification and pressurization (MAU) from high-ACH recirculation and sensible heat removal (ceiling FFUs and dry sensible cooling coils).*

> [!example] Worked Example 6. Cleanroom FFU Fan Heat, Dry Coil Duty, and MAU Latent Load
> An ISO 6 microelectronics cleanroom ($12.0\text{ m} \times 10.0\text{ m} \times 3.0\text{ m}$, $V = 360\text{ m}^3$) operates at $120\text{ ACH}$ using ceiling FFUs with a total pressure rise of $\Delta p_{\text{FFU}} = 350\text{ Pa}$ and combined fan-motor efficiency $\eta_{\text{comb}} = 55\%$ (motors sit inside the airstream). Internal process tools, lights, and staff add $28.0\text{ kW}$ of sensible heat. The room is held at $21{}^\circ\text{C}$ and $45\%\text{ RH}$. A separate MAU brings in $1.50\text{ m}^3/\text{s}$ of Manila outdoor air ($35{}^\circ\text{C}$ DB, $27{}^\circ\text{C}$ WB, $h_{\text{oa}} = 84.5\text{ kJ/kg}$) to cover $1.20\text{ m}^3/\text{s}$ of tool exhaust plus $0.30\text{ m}^3/\text{s}$ of pressurization exfiltration. The MAU cools and dehumidifies that outdoor air to $h_{\text{out}} = 24.0\text{ kJ/kg}$ before discharging it into the supply plenum. Using standard air $\rho = 1.2\text{ kg/m}^3$ and $c_p = 1.006\text{ kJ/(kg}\cdot\text{K)}$, find: (a) recirculation airflow and FFU fan heat load ($\text{kW}$ and $\Delta T_{\text{fan}}$); (b) total dry sensible cooling coil duty ($\text{kW}$ and $\text{TR}$) and temperature drop across the dry coils; and (c) MAU cooling coil capacity ($\text{kW}$ and $\text{TR}$).
>
> **Basis:** Decoupled MAU + FFU loop; standard air $\rho = 1.2\text{ kg/m}^3$; $1\text{ TR} = 3.517\text{ kW}$; 100% of motor electrical power enters the airstream.
>
> **Step 1. Recirculation airflow and FFU fan heat**
> $$\dot{Q}_{\text{rec}} = \frac{(120\text{ h}^{-1})(360\text{ m}^3)}{3{,}600\text{ s/h}} = 12.00\text{ m}^3/\text{s}$$
> $$\dot{W}_{\text{FFU}} = \frac{\dot{Q}_{\text{rec}}\,\Delta p_{\text{FFU}}}{\eta_{\text{comb}}} = \frac{(12.00\text{ m}^3/\text{s})(350\text{ Pa})}{0.55 \times 1{,}000\text{ W/kW}} = 7.64\text{ kW}$$
> $$\Delta T_{\text{fan}} = \frac{\dot{W}_{\text{FFU}}}{\rho\,\dot{Q}_{\text{rec}}\,c_p} = \frac{7.636\text{ kW}}{(1.2\text{ kg/m}^3)(12.00\text{ m}^3/\text{s})(1.006\text{ kJ/(kg}\cdot\text{K)})} = 0.53{}^\circ\text{C}$$
>
> **Step 2. Dry sensible cooling coil load and air temperature drop**
> $$\dot{Q}_{\text{dry}} = \dot{Q}_{\text{int,sens}} + \dot{W}_{\text{FFU}} = 28.00 + 7.64 = 35.64\text{ kW} = \frac{35.64}{3.517} = 10.13\text{ TR}$$
> $$\Delta T_{\text{coil}} = \frac{35.64\text{ kW}}{(1.2)(12.00)(1.006)} = 2.46{}^\circ\text{C}$$
>
> **Step 3. MAU cooling and dehumidification load**
> $$\dot{m}_{\text{oa}} = \rho\,\dot{Q}_{\text{MAU}} = (1.2\text{ kg/m}^3)(1.50\text{ m}^3/\text{s}) = 1.80\text{ kg/s}$$
> $$\dot{Q}_{\text{MAU}} = \dot{m}_{\text{oa}}(h_{\text{oa}} - h_{\text{out}}) = (1.80\text{ kg/s})(84.5 - 24.0\text{ kJ/kg}) = 108.9\text{ kW} = \frac{108.9}{3.517} = 30.96\text{ TR}$$
>
> **Sanity check:** Even though outdoor air is only $12.5\%$ of total circulated air ($1.5 / 12.0$), the MAU consumes $75\%$ of the facility's total refrigeration tonnage ($30.96\text{ TR}$ out of $41.09\text{ TR}$) because tropical Philippine latent dehumidification dominates the enthalpy drop. Meanwhile, FFU fan heat adds $27\%$ on top of the room's internal sensible load.
>
> > [!success] Answer
> > **(a)** $\dot{Q}_{\text{rec}} = 12.0\text{ m}^3/\text{s}$, $\dot{W}_{\text{FFU}} = 7.64\text{ kW}$ ($\Delta T_{\text{fan}} = 0.53{}^\circ\text{C}$); **(b)** $\dot{Q}_{\text{dry}} = 35.6\text{ kW}$ ($10.1\text{ TR}$), $\Delta T_{\text{coil}} = 2.46{}^\circ\text{C}$; **(c)** $\dot{Q}_{\text{MAU}} = 108.9\text{ kW}$ ($31.0\text{ TR}$).

---

## 7. Commissioning and qualification (ISO 14644-3 and ASHRAE 170)

A cleanroom or hospital isolation room cannot enter service on design drawings alone. Before handover, commissioning engineers execute three formal phases: **Installation Qualification (IQ)** (verifying duct tightness, filter frame sealing, fan rotation, and calibrated gauges as-built), **Operational Qualification (OQ)** (proving airflows, pressures, filter integrity, smoke patterns, and recovery times at-rest), and **Performance Qualification (PQ)** (confirming particle counts and alarm stability during live operation).

> [!tip] Quick fact
> - **PAO / DEHS in-situ filter leak limit (ISO 14644-3):** Local aerosol penetration must not exceed **$0.01\%$** of upstream challenge concentration ($10$ to $100\ \mu\text{g/L}$); scan probe held **$2$ to $3\text{ cm}$** from filter face at scan speed **$\le 5\text{ cm/s}$**.
> - **Maximum repairable pinhole area:** Silicone-patched leaks must not exceed **$0.5\%$** of total filter face area (and no single patch larger than $3\text{ cm}$ in any dimension); beyond that, replace the filter.
> - **ISO 14644-2 requalification intervals:** Particle count classification every **6 months** for $\le \text{ISO 5}$ (and EU GMP Grade A/B, USP `<797>`) and every **12 months** for $\ge \text{ISO 6}$; airflow and $\Delta p$ every **12 months**; installed filter leak and recovery tests every **24 months** (or every 6 to 12 months in sterile pharma).

### 7.1 The five mandatory commissioning tests

1. **Airflow volume and velocity uniformity test:** Non-unidirectional rooms are measured at every supply diffuser and exhaust grille with a calibrated flow hood (balometer) to confirm ACH. Unidirectional zones are traversed on a grid with a thermal anemometer $150$ to $300\text{ mm}$ below the filter face; individual readings must stay within $\pm 20\%$ of the $0.45\text{ m/s}$ target.
2. **Installed HEPA/ULPA filter leak test (PAO / DEHS scan):** Factory tests never catch shipping dents or pinched ceiling gaskets. Technicians inject a polyalphaolefin (**PAO**, replacing carcinogenic DOP) or di-ethyl-hexyl sebacate (**DEHS**) oil mist upstream of the filter bank, measure the upstream $100\%$ reference concentration with an aerosol photometer, and scan the entire downstream filter face, adhesive perimeter, and ceiling grid frame. Any spike $> 0.01\%$ indicates a pinhole or gasket bypass leak.
3. **Differential pressure test:** With all doors closed and HVAC running at design flow, calibrated digital micromanometers verify every pressure step across the cascade ($\ge 2.5\text{ Pa}$ in hospitals; $10$ to $15\text{ Pa}$ across cleanroom grades) and confirm that visual/audible alarms trigger on pressure loss.
4. **Airflow visualization (smoke study):** Neutrally buoyant glycol-water mist (matching room temperature so it neither rises nor sinks artificially) is released across unidirectional workbenches, surgical tables, and partially opened isolation doors. Video recordings verify parallel downflow without dead zones, turbulence wakes over sterile products, or backflow out of an AIIR doorway.
5. **Particle classification and 100:1 recovery test:** After all physical tests pass, calibrated optical particle counters verify ISO 14644-1 limits at every Table A.1 location, and a controlled aerosol seed verifies $t_{100}$ recovery time in non-unidirectional rooms.

![[acv-ch-07-commissioning-decision-tree.webp|480]]
*Five-step commissioning and qualification sequence (IQ, OQ, PQ) linking field acceptance criteria under ISO 14644-3 and ASHRAE Standard 170.*

---

## 8. Self-checks

> [!question]- 1. Why does a HEPA filter capture $0.05\ \mu\text{m}$ nanoparticles MORE efficiently than $0.2\ \mu\text{m}$ particles, even though $0.05\ \mu\text{m}$ particles are four times smaller?
> > [!success]- Answer
> > HEPA filters do not work by sieving. Below the Most Penetrating Particle Size ($\sim 0.12$ to $0.25\ \mu\text{m}$), tiny particles have so little mass that random collisions with air molecules drive strong **Brownian diffusion**, causing them to zigzag sideways across streamlines and hit borosilicate fibers with higher efficiency than heavier $0.2\ \mu\text{m}$ particles.

> [!question]- 2. Compute the ISO 14644-1:2015 maximum permitted concentration of particles $\ge 0.5\ \mu\text{m}$ for an ISO Class 6 cleanroom and its legacy FED-STD-209E equivalent.
> > [!success]- Answer
> > $C_n = 10^6 (0.1/0.5)^{2.08} = 10^6 \times 0.035168 = 35{,}168 \to \mathbf{35{,}200\text{ particles/m}^3}$. Converting to per $\text{ft}^3$: $35{,}200 / 35.315 \approx 997 \to \mathbf{\text{Class 1,000}}$ (also confirmed by the $N - 3 = 6 - 3 = 3 \implies 10^3$ rule).

> [!question]- 3. An AIIR patient room has a volume of $60\text{ m}^3$, supplies $140\text{ L/s}$, and exhausts $220\text{ L/s}$ directly outdoors. What is its ASHRAE Standard 170 ACH, and does it meet the new-construction minimum?
> > [!success]- Answer
> > For a negative-pressure room with 100% outdoor exhaust, **exhaust airflow governs** (never add supply and exhaust): $\text{ACH} = \dfrac{220 \times 3.6}{60} = \mathbf{13.2\text{ ACH}} \ge 12\text{ ACH}$, so it passes. (Using supply alone would falsely give $8.4\text{ ACH}$.)

> [!question]- 4. A hospital isolation room holds $-3.6\text{ Pa}$ at an exhaust-minus-supply offset of $90\text{ L/s}$. If a contractor leaves an unsealed cable tray opening that increases the room's total leakage area $A_L$ by $50\%$ (to $1.5 A_L$) while the offset stays at $90\text{ L/s}$, does the room still pass ASHRAE 170?
> > [!success]- Answer
> > Since $\Delta p \propto 1/A_L^2$, the new pressure is $\Delta p_{\text{new}} = \dfrac{-3.6\text{ Pa}}{(1.5)^2} = \dfrac{-3.6}{2.25} = \mathbf{-1.60\text{ Pa}}$. Its magnitude ($1.60\text{ Pa}$) falls below the $2.5\text{ Pa}$ ASHRAE 170 minimum, so it **fails**.

> [!question]- 5. Two filters are installed in series: a secondary filter with $\eta_1 = 90\%$ and a terminal H13 HEPA filter with $\eta_2 = 99.95\%$. What is the combined penetration and combined efficiency?
> > [!success]- Answer
> > $P_1 = 0.10$, $P_2 = 0.0005 \implies P_{\text{total}} = (0.10)(0.0005) = 5.0 \times 10^{-5}$ ($0.005\%$). Combined efficiency $\eta_{\text{total}} = 1 - 5.0 \times 10^{-5} = \mathbf{99.995\%}$.

> [!question]- 6. An Operating Room operates at $20\text{ ACH}$. Assuming well-mixed air ($\varepsilon = 1.0$), how many minutes are required after an aerosol-generating procedure to achieve 99% removal and 99.9% removal?
> > [!success]- Answer
> > $t_{99} = \dfrac{276.3}{20} = \mathbf{13.8\text{ min}}$ ($\approx 14\text{ min}$); $t_{99.9} = \dfrac{414.5}{20} = \mathbf{20.7\text{ min}}$ ($\approx 21\text{ min}$).

> [!question]- 7. Why does a pharmaceutical suite handling potent cytotoxic powder use a **Sink Airlock** or **Bubble Airlock** instead of a standard **Cascade Airlock**?
> > [!success]- Answer
> > A Cascade Airlock pushes air from the production room straight through the airlock out to the corridor, which would carry hazardous drug powder into public hallways. A **Sink Airlock** ($+15 \to -15 \to 0\text{ Pa}$) pulls air inward from both sides and exhausts it through bag-in/bag-out HEPA filters, while a **Bubble Airlock** ($+15 \to +30 \to 0\text{ Pa}$) creates a high-pressure HEPA curtain blocking cross-migration in either direction.

> [!question]- 8. Why are chilled-water coils in a cleanroom's recirculation shafts operated "dry" (chilled water at $12$ to $14{}^\circ\text{C}$) while all dehumidification is delegated to the Make-Up Air Unit (MAU)?
> > [!success]- Answer
> > Running dry coils above the room's dew point eliminates condensate pans and wet fin surfaces inside the high-ACH recirculation shafts, preventing microbial growth, corrosion, and water carryover onto HEPA filters, while letting the smaller MAU handle the high latent load of outdoor air centrally.

---

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: ISO 14644-1 Particle Limit and Sample Volume
- **Spot it:** Given ISO Class $N$ (1 to 9), particle size $D$ ($\mu\text{m}$), or room area $A$; asked for max particles/$\text{m}^3$, FED-STD-209E class, or minimum sample volume $V_s$.
- **3-Minute Steps:**
  1. Compute $C_n = 10^N (0.1 / D)^{2.08}$ and round to 3 significant figures.
  2. For FED-STD-209E at $0.5\ \mu\text{m}$: Class $= 10^{N-3}$ (particles/$\text{ft}^3$).
  3. Compute $V_s = (20 / C_n) \times 1{,}000\text{ L}$; enforce both $V_s \ge 2\text{ L}$ and $t \ge 1\text{ min}$ at the counter's flow rate.
- **Traps & conventions:** Do not confuse $\text{particles/m}^3$ (ISO) with $\text{particles/ft}^3$ (FED-STD-209E; ratio is $35.315$). Every single sampling point must pass individually (no room-wide averaging).
- **Sanity check:** ISO 5 at $0.5\ \mu\text{m}$ is always $3{,}520\text{ particles/m}^3$; every $+1$ step in $N$ multiplies $C_n$ by exactly $10$.

### Pattern 2: Series Filtration Penetration and Fan Power Penalty
- **Spot it:** Multiple filters in series ($\eta_1, \eta_2, \eta_3$), upstream concentration $C_{\text{up}}$, or clean/dirty filter pressure drops ($\Delta p$) with airflow $\dot{Q}_v$.
- **3-Minute Steps:**
  1. Convert every efficiency to penetration: $P_i = 1 - \eta_i$.
  2. Multiply penetrations: $P_{\text{tot}} = \prod P_i$, then $\eta_{\text{tot}} = 1 - P_{\text{tot}}$ and $C_{\text{down}} = C_{\text{up}} P_{\text{tot}}$.
  3. Compute fan electrical power $\dot{W}_{\text{elec}} = \dot{Q}_v \Delta p / (\eta_{\text{fan}} \eta_{\text{motor}})$ (divide by $1{,}000$ for kW when $\dot{Q}_v$ is in $\text{m}^3/\text{s}$ and $\Delta p$ is in Pa).
- **Traps & conventions:** Never add or average filter efficiencies in series. For motor-in-airstream FFUs, 100% of $\dot{W}_{\text{elec}}$ becomes room sensible heat.
- **Sanity check:** $P_{\text{tot}}$ must always be strictly smaller than the smallest single-stage penetration $P_i$.

### Pattern 3: Contamination Steady-State Balance and Purge / Recovery Time
- **Spot it:** Given room volume $V$, ACH or $\dot{Q}_v$, particle generation rate $G$, or asked for 99% (100:1) / 99.9% (1,000:1) removal time.
- **3-Minute Steps:**
  1. Convert $\dot{Q}_v$ and $V$ to $\text{ACH} = 3{,}600\,\dot{Q}_v / V$ (or $60\,Q_{\text{cfm}} / V_{\text{ft}^3}$).
  2. Steady state: $C_{\text{ss}} = G / (\varepsilon\,\dot{Q}_v)$ (watch $\text{particles/min}$ vs. $\text{particles/s}$).
  3. Purge time in minutes: $t_{99} = 276.3 / (\varepsilon\,\text{ACH})$ and $t_{99.9} = 414.5 / (\varepsilon\,\text{ACH})$.
- **Traps & conventions:** One air change removes $1 - e^{-1} = 63.2\%$ of particles, **not** $100\%$. If ventilation effectiveness $\varepsilon < 1$ is given, divide by $\varepsilon$ (longer purge time).
- **Sanity check:** At $12\text{ ACH}$ ($\varepsilon = 1$), 99% removal is $23\text{ min}$ and 99.9% is $35\text{ min}$; at $20\text{ ACH}$, 99% is $14\text{ min}$.

### Pattern 4: Room Pressurization Offset and Crack Leakage
- **Spot it:** Given door gaps / leakage area $A_L$, target $\Delta p$ (Pa or in. wg), or asked how $\Delta p$ changes when $A_L$ or $\Delta \dot{Q}$ changes.
- **3-Minute Steps:**
  1. Sum all crack areas ($A_L = \sum \text{length} \times \text{gap width} + A_{\text{penetrations}}$).
  2. Apply $\Delta \dot{Q} = C_D A_L \sqrt{2 \Delta p / \rho}$ (with $C_D = 0.65$, $\rho = 1.2\text{ kg/m}^3$, $\Delta \dot{Q} = 0.839\,A_L\sqrt{\Delta p}$).
  3. For scaling checks at fixed $\Delta \dot{Q}$: $\Delta p_2 / \Delta p_1 = (A_{L1}/A_{L2})^2$.
- **Traps & conventions:** Check whether the given area is geometric $A_L$ (use $C_D = 0.65$) or Effective Leakage Area ELA (use $C_D = 1.0$). Remember $1\text{ in. wg} = 249.1\text{ Pa}$, so $0.01\text{ in. wg} = 2.5\text{ Pa}$.
- **Sanity check:** A typical patient room ($A_L \approx 0.05$ to $0.09\text{ m}^2$) needs roughly $70$ to $120\text{ L/s}$ ($150$ to $250\text{ cfm}$) of offset to hold $2.5\text{ Pa}$.

### Pattern 5: Hospital Isolation Suite Sizing (ASHRAE Standard 170)
- **Spot it:** AIIR, PE room, Combo AII/PE, or Operating Room airflow, ACH, pressure sign, or exhaust rules.
- **3-Minute Steps:**
  1. Identify pressure sign: AIIR = Negative ($\le -2.5\text{ Pa}$, 100% exhaust); PE = Positive ($\ge +2.5\text{ Pa}$, terminal HEPA); OR = Positive ($\ge +2.5\text{ Pa}$, $\ge 20\text{ ACH}$, $\ge 4\text{ OA ACH}$).
  2. Compute minimum total airflow from $V \times \text{ACH} / 3{,}600$ (exhaust governs AIIR; supply governs PE/OR).
  3. Verify $|\dot{Q}_s - \dot{Q}_e|$ produces $|\Delta p| \ge 2.5\text{ Pa}$ across the room envelope.
- **Traps & conventions:** Never add supply and exhaust to calculate ACH. Never specify switchable positive/negative controls for an isolation room.
- **Sanity check:** An average $50\text{ m}^3$ AIIR needs at least $167\text{ L/s}$ exhaust ($12\text{ ACH}$) and at least $28\text{ L/s}$ outdoor air ($2\text{ ACH}$).

---

## Appendix A. Formula sheet

### Cleanroom classification and sampling (ISO 14644-1:2015)

| Quantity | Formula | Symbols and Units |
|---|---|---|
| Max permitted particle concentration | $C_n = 10^N \left(\dfrac{0.1}{D}\right)^{2.08}$ | $C_n$ ($\text{particles/m}^3$), $N$ (ISO class 1–9), $D$ ($\mu\text{m}$) |
| Minimum single-sample volume | $V_s = \dfrac{20}{C_{n,m}} \times 1{,}000$ | $V_s$ ($\text{L}$, min $2\text{ L}$ and min $1\text{ min}$), $C_{n,m}$ ($\text{particles/m}^3$) |
| FED-STD-209E conversion ($0.5\ \mu\text{m}$) | $\text{Class} \approx 10^{N-3} \approx \dfrac{C_n}{35.315}$ | Class in $\text{particles/ft}^3$ |

### HEPA and ULPA filtration and fan power

| Quantity | Formula | Symbols and Units |
|---|---|---|
| Filter penetration | $P = 1 - \eta = \dfrac{C_{\text{down}}}{C_{\text{up}}}$ | $P$, $\eta$ (dimensionless fractions) |
| Series filtration train | $P_{\text{total}} = \displaystyle\prod_{i=1}^{k} (1 - \eta_i), \quad \eta_{\text{total}} = 1 - P_{\text{total}}$ | $k$ filter stages in series |
| Fan electrical power (and FFU fan heat) | $\dot{W}_{\text{elec}} = \dfrac{\dot{Q}_v\,\Delta p}{\eta_{\text{fan}}\,\eta_{\text{motor}}}$ | $\dot{W}_{\text{elec}}$ ($\text{W}$), $\dot{Q}_v$ ($\text{m}^3/\text{s}$), $\Delta p$ ($\text{Pa}$) |
| Air temperature rise across fan | $\Delta T_{\text{fan}} = \dfrac{\dot{W}_{\text{elec}}}{\rho\,\dot{Q}_v\,c_p} = \dfrac{\Delta p}{\rho\,c_p\,\eta_{\text{comb}}}$ | $\rho = 1.2\text{ kg/m}^3$, $c_p = 1.006\text{ kJ/(kg}\cdot\text{K)}$ |

### Airflow rates and purge times

| Quantity | Formula | Symbols and Units |
|---|---|---|
| Air changes per hour (ACH) | $\text{ACH} = \dfrac{3{,}600\,\dot{Q}_v}{V} = \dfrac{60\,Q_{\text{cfm}}}{V_{\text{ft}^3}}$ | $\dot{Q}_v$ ($\text{m}^3/\text{s}$), $V$ ($\text{m}^3$), $\text{ACH}$ ($\text{h}^{-1}$) |
| Steady-state room concentration ($C_{\text{sup}}=0$) | $C_{\text{ss}} = \dfrac{G}{\varepsilon\,\dot{Q}_v}$ | $G$ ($\text{particles/s}$), $\varepsilon$ (air change effectiveness) |
| Transient particle decay ($G=0$) | $C(t) = C_0 \exp\!\left(-\varepsilon\,\text{ACH}\,\dfrac{t_{\text{min}}}{60}\right)$ | $t_{\text{min}}$ ($\text{min}$) |
| Purge time for removal efficiency $E$ | $t_{\text{min}} = \dfrac{-\ln(1 - E)}{\varepsilon\,\text{ACH}} \times 60$ | $E = 0.99 \to 276.3/(\varepsilon\,\text{ACH})$; $E = 0.999 \to 414.5/(\varepsilon\,\text{ACH})$ |

### Room pressurization and crack leakage

| Quantity | Formula | Symbols and Units |
|---|---|---|
| Orifice crack leakage (SI) | $\Delta \dot{Q} = C_D\,A_L\sqrt{\dfrac{2\,\Delta p}{\rho}}$ | $\Delta \dot{Q}$ ($\text{m}^3/\text{s}$), $A_L$ ($\text{m}^2$), $\Delta p$ ($\text{Pa}$), $C_D \approx 0.65$ |
| Orifice crack leakage (USCS, standard air) | $\Delta Q = 4{,}005\,C_D\,A_L\sqrt{\Delta p}$ | $\Delta Q$ ($\text{cfm}$), $A_L$ ($\text{ft}^2$), $\Delta p$ ($\text{in. wg}$) |
| Pressure scaling at constant offset | $\dfrac{\Delta p_2}{\Delta p_1} = \left(\dfrac{A_{L1}}{A_{L2}}\right)^2$ | Inverse-square sensitivity to envelope tightness |

---

## Appendix B. Board traps

1. **Treating HEPA as a sieve at $0.3\ \mu\text{m}$:** HEPA fiber gaps are $5$ to $50\ \mu\text{m}$. Particles smaller than $0.1\ \mu\text{m}$ (including viruses) are caught **more** efficiently than $0.2\text{--}0.3\ \mu\text{m}$ particles because of Brownian diffusion.
2. **Adding filter efficiencies in series:** A 90% filter followed by a 99.95% filter does not average to 95%; multiply **penetrations** ($0.10 \times 0.0005 = 0.00005 \implies 99.995\%$).
3. **Confusing ISO $\text{particles/m}^3$ with FED-STD-209E $\text{particles/ft}^3$:** Always divide ISO counts by $35.315$ (or subtract 3 from the ISO class exponent) when converting to legacy Class 100 / 10,000 / 100,000.
4. **Assuming 1 ACH replaces 100% of room air:** Under complete mixing, 1 air change removes only $1 - e^{-1} = 63.2\%$ of airborne contaminants; 99% removal requires $4.605$ air changes.
5. **Adding supply and exhaust airflows to compute hospital ACH:** ASHRAE Standard 170 uses **supply** airflow for positive rooms (PE, OR) and **exhaust** airflow for negative 100%-exhaust rooms (AIIR). Never sum them.
6. **Specifying switchable positive/negative isolation rooms:** ASHRAE 170 explicitly bans polarity-switching controls; dual-purpose rooms must use a Combination AII/PE design with a mandatory anteroom and two pressure monitors.
7. **Sizing ISO 5 unidirectional zones by ACH instead of velocity:** ISO 5 and cleaner unidirectional rooms are governed by downward air velocity ($0.36$ to $0.54\text{ m/s}$), not a target ACH.
8. **Mixing up physical crack area $A_L$ and Effective Leakage Area (ELA):** Use $C_D \approx 0.65$ with physical door-gap geometry, but $C_D = 1.0$ when a table already provides ELA.
9. **Forgetting the $1/A_L^2$ pressure sensitivity:** Doubling envelope leakage area at fixed airflow offset cuts differential pressure to **one-fourth**, not one-half.
10. **Ignoring fan heat in high-ACH cleanrooms:** At 120 ACH, ceiling FFU motors sit inside the airstream and dump 100% of their electrical power as sensible cooling load.
11. **Using a rotary enthalpy wheel on AIIR exhaust:** ASHRAE 170 Section 6.5.2 restricts rotary energy recovery wheels on AIIR exhaust to prevent infectious cross-leakage back into supply air.
12. **Averaging particle counts across cleanroom sampling points:** Under ISO 14644-1:2015, **every individual sampling location** must meet the class limit; one failing location fails the entire room.

---

## Appendix C. Source and figure index

### Authoritative references

| Reference | Sections Covered in This Pack | Key Standards / Data Used |
|---|---|---|
| **ISO 14644-1:2015 & ISO 14644-2:2015** | Sections 1, 7 | Particle concentration formula ($2.08$ exponent), Table 1 limits, occupancy states, Table A.1 locations, $V_s$ formula, 6/12-month requalification |
| **ISO 14644-3:2019 & ISO 14644-4:2022** | Sections 3, 4, 7 | Unidirectional velocity ($0.36\text{--}0.54\text{ m/s}$), 100:1 recovery time, airlock types, PAO/DEHS $0.01\%$ scan test |
| **EN 1822-1:2019 / ISO 29463 & IEST-RP-CC001** | Section 2 | MPPS physics, E10–E12 / H13–H14 / U15–U17 integral & local penetration limits, US $0.3\ \mu\text{m}$ vs. MPPS split |
| **ANSI/ASHRAE/ASHE Standard 170-2021** | Sections 5, 7 | Table 7-1 (AIIR, PE, Combo AII/PE, OR), $\ge 2.5\text{ Pa}$ pressure floor, OR $20\text{--}60\%\text{ RH}$ & laminar array ($127\text{--}178\text{ L/s}\cdot\text{m}^2$) |
| **ASHRAE HVAC Design Manual for Hospitals and Clinics (2nd ed.) & Handbook - HVAC Applications** | Sections 4, 5, 6 | Orifice crack-leakage equation, decoupled MAU + FFU + dry coil architecture, Venturi volumetric airflow tracking |
| **CDC Guidelines for Environmental Infection Control (Appendix B)** | Sections 3, 5 | Table B.1 airborne contaminant removal times (99% and 99.9% exponential decay) |
| **EU GMP Annex 1 (2022) & USP `<797>`** | Sections 1, 3, 4 | Grades A–D cross-walk, $15\text{--}20\text{ min}$ clean-up, ISO 7 ($30\text{ ACH}$) and ISO 8 ($20\text{ ACH}$) compounding minimums |
| **Philippine DOH Hospital Ventilation Guidelines & PSME Code** | Section 5 | Local alignment with $-2.5\text{ Pa}$ / $12\text{ ACH}$ isolation rooms and direct outdoor exhaust clearances |

### Figure inventory (`Images/`)

| Figure | File | Section | Data Basis |
|---|---|---|---|
| 1 | `acv-ch-01-iso-class-limits.webp` | Section 1 | Computed directly from ISO 14644-1:2015 $C_n = 10^N (0.1/D)^{2.08}$ across ISO 1–9 |
| 2 | `acv-ch-02-hepa-mpps-curve.webp` | Section 2 | Single-layer diffusion/interception/impaction superposition and EN 1822 H13/H14 MPPS penetration curves |
| 3 | `acv-ch-03-airflow-decay-curves.webp` | Section 3 | Unidirectional vs. non-unidirectional schematics + exponential decay $C/C_0 = e^{-\text{ACH}\cdot t/60}$ |
| 4 | `acv-ch-04-pressurization-leakage.webp` | Section 4 | ASHRAE crack-leakage curves ($C_D = 0.65$, $\rho = 1.2\text{ kg/m}^3$) + Cascade/Bubble/Sink airlock pressure steps |
| 5 | `acv-ch-05-hospital-isolation-layouts.webp` | Section 5 | ASHRAE Standard 170-2021 layouts for AIIR, PE, Combo AII/PE (bubble anteroom), and Operating Room |
| 6 | `acv-ch-06-cleanroom-hvac-architecture.webp` | Section 6 | Decoupled MAU + ceiling FFU + dry sensible coil + Venturi exhaust tracking schematic |
| 7 | `acv-ch-07-commissioning-decision-tree.webp` | Section 7 | ISO 14644-3 & ASHRAE 170 IQ/OQ/PQ five-stage verification sequence |
