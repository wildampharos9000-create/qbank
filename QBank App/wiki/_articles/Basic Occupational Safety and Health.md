# Basic Occupational Safety and Health

Safety engineering starts from one uncomfortable working premise: accidents are not accidents. They have causes — unsafe acts and unsafe conditions — and causes can be found, ranked, and removed before the harm repeats. The course covers the frame for doing so: hazard identification and the hierarchy of controls, fire chemistry and protection, industrial hygiene's exposure limits, personal protective equipment, and the Philippine legal structure — the Occupational Safety and Health Standards and RA 11058 — that makes all of it legally enforceable rather than merely advisory.

The discipline's history is written in disasters: the Triangle Shirtwaist fire (1911) locked its exits and taught egress law; Heinrich's 1931 analysis of insurance claims produced the injury pyramid — hundreds of near-misses beneath every serious harm — and the modern insistence on investigating the near-miss before it graduates. Philippine practice codified through DOLE's OSH Standards and, since 2018, RA 11058's penalties, safety-officer requirements, and workers' right to refuse imminently dangerous work.

Board items are recognition and short recall: extinguisher classes against fire types, the hierarchy of controls in order, PPE assignments, permit-required confined spaces, TLV vocabulary, and the statutory duties of employers and safety officers — quick, bankable points inside Industrial and Power Plant Engineering's practice territory.

## Fire protection and industrial safety

> [!summary]
> Fire needs fuel, heat, oxygen, and a chain reaction; protection removes one leg. Industrial safety generalizes the same move — find the hazard, cut its path — through the hierarchy of controls and the law that mandates it.

### Fire protection

The **fire triangle** — fuel, heat, oxygen — extends to the tetrahedron with the combustion chain reaction, and every extinguishing method attacks a vertex: cooling (water), smothering (foam, CO₂), starvation (shut the valve), and chain-breaking (dry chemical, halon's successors). **Fire classes** and their weapons:

- **Class A** — ordinary solids (wood, paper): water, foam
- **Class B** — flammable liquids: foam, CO₂, dry chemical — never a water jet, which spreads the pool
- **Class C** — energized electrical: CO₂, dry chemical — nonconductive agents only, until the power is cut
- **Class D** — combustible metals (magnesium, titanium): special dry powders
- **Class K** — cooking oils: wet chemical saponifying the grease

The **ABC dry-chemical** unit covers the common trio, which is why it hangs on every column. Hardware and system vocabulary: extinguisher rating and the **PASS** operating drill (pull, aim, squeeze, sweep); sprinkler systems (wet-pipe standard, dry-pipe for freezing exposure, deluge for hazards); standpipes and fire hose cabinets; **fire point versus flash point** (sustained burning versus momentary flash — the flash point lower, and the storage classification's basis); autoignition temperature as the no-spark-needed threshold; and flammable-liquid storage rules — grounded and bonded drums against static, flame arresters on vents, quantities limited per cabinet. Egress law carries Triangle Shirtwaist's lesson: exits unlocked, marked, lit, and sufficient — two remote exits where occupancy demands, doors swinging in the direction of escape, and travel distances capped by the Fire Code.

> [!example] Matching agent to fire
> A motor-control panel arcs and ignites; the room also stores lubricating oil in drums. First agent: **CO₂ or dry chemical on the energized Class C fire — never water or foam** while the panel is live; de-energize, and the residual oil fire becomes Class B, where foam now serves. The classification is not pedantry — the wrong agent conducts the fault to the operator or spreads the pool.

### Industrial safety

Accident causation runs on two lists: **unsafe acts** (bypassing a guard, skipping lockout, wrong PPE — Heinrich's majority) and **unsafe conditions** (missing guards, bad wiring, poor housekeeping). Control follows the **hierarchy of controls**, effectiveness descending:

1. **Elimination** — remove the hazard entirely
2. **Substitution** — a safer material or process
3. **Engineering controls** — guards, ventilation, interlocks; the hazard contained at its source
4. **Administrative controls** — procedures, training, rotation, signage
5. **PPE** — the last line, protecting only the wearer only while worn

The exam asks the order and the classification of given measures — a machine guard is engineering, a warning sign administrative, goggles PPE. Machine safeguarding names its own family: fixed and interlocked guards, two-hand controls, presence-sensing devices, and **lockout-tagout (LOTO)** — energy isolated, locked, tagged, and *verified* dead before maintenance, stored energy (springs, capacitors, raised loads, trapped pressure) bled first, one personal lock per worker so nobody's safety rides on another's memory. **Permit-required confined spaces** (tanks, silos, pits — limited entry, not for occupancy) demand atmospheric testing (oxygen 19.5-23.5%, flammables under 10% LEL, toxics under their limits), ventilation, an attendant, and rescue arrangements — the multiple-fatality scenario the rules exist to prevent, since would-be rescuers die in the same air.

**Industrial hygiene** quantifies exposure: **TLV-TWA** (8-hour time-weighted average), **STEL** (15-minute short-term), and **ceiling** values for chemicals; noise at the 90 dBA/8-hour criterion (85 dBA action level) with a halving rate per exchange; heat-stress indices for the tropics; and ventilation — dilution or local-exhaust — as the engineering answer. **PPE assignments** read like a matching quiz because they are one: hard hats (Class E electrical-rated), safety spectacles versus goggles versus face shields (impact versus splash), earplugs and muffs by NRR, respirators from dust masks to SCBA (fit-tested, cartridge-matched), gloves by hazard (cut, chemical, insulating — rubber lineman's gloves with leather protectors), safety shoes with toe caps, and **full-body harness with shock-absorbing lanyard** at heights — the belt long banned. Housekeeping's 5S (sort, set in order, shine, standardize, sustain) and color-coded piping and signage (red fire, yellow caution, green safety) supply the remaining identifications.

The **legal frame** the board quotes: employers must furnish a workplace free of recognized hazards, register establishments, keep accident records, and employ **safety officers** graded by workforce size and risk; **RA 11058** adds administrative fines, work stoppage for imminent danger, and the worker's right of refusal without discrimination; the **safety committee** with worker representation, mandatory 8-hour worker OSH orientation, and DOLE reporting of accidents complete the compliance skeleton. Incident metrics close the loop: **frequency rate** (disabling injuries per million man-hours) and **severity rate** (days lost per million man-hours) — the two ratios by which programs are judged, and the last standard computation of the syllabus, and the pair of numbers a plant's safety record is quoted in.

> [!example] Frequency and severity rates
> A plant of 500 workers logs 2.4 million man-hours in a year, with 6 disabling injuries costing 180 days lost.
> $$FR = \frac{6 \times 10^6}{2.4 \times 10^6} = 2.5 \qquad SR = \frac{180 \times 10^6}{2.4 \times 10^6} = 75$$
> Low frequency with high severity means rare but grave events — the profile that redirects attention from slips and cuts to energy-control and height work, which is exactly the diagnostic use the two rates were built for.

> [!warning] The rescuer statistic
> More than half of confined-space fatalities are would-be rescuers. The instinct to follow a fallen coworker into a tank is the mechanism by which one casualty becomes three; the attendant's role is to summon equipped rescue, never to enter. The exam states the scenario plainly and rewards the uncomfortable answer.

### Accident investigation and the near-miss

Investigation exists to find causes, not culprits — blame ends reporting, and reporting is the program's raw material. The method walks backward from the injury: the **immediate causes** (the unsafe act or condition at the moment), the **underlying causes** (why the guard was off, why the shortcut paid), and the **root causes** in management systems (no standard, no training, no maintenance budget). Heinrich's pyramid gives the strategy its arithmetic: with hundreds of near-misses beneath each serious injury, the near-miss report is the cheapest data safety ever gets, and mature programs reward rather than punish it. Corrective actions then climb the hierarchy of controls — a retraining memo (administrative) is the weakest closure, a redesigned guard (engineering) a real one — and the exam asks precisely that ranking: which corrective action actually prevents recurrence rather than documenting intent. First-aid, medical-treatment, lost-time, and fatality classifications grade recordable severity, feeding the frequency and severity rates already computed — the paperwork loop that turns individual misfortune into institutional memory.

## Further study

Books, in the order a reviewer would reach for them:

- **DOLE, *Occupational Safety and Health Standards* (as amended)** — the primary source; the exam quotes its numbers.
- **RA 11058 and its IRR (DO 198-18)** — duties, penalties, safety-officer matrix.
- **NFPA fire-protection primers / Fire Code of the Philippines (RA 9514)** — classes, extinguishers, egress.
- **Goetsch, *Occupational Safety and Health for Technologists*** — the survey text behind the concepts.

Video, for topics that resist reading:

- **OSHA/NIOSH training channels** — LOTO, confined space, and machine-guarding modules.
- **The Engineering Mindset (fire systems)** — sprinklers and suppression hardware animated.
- **BOSH 40-hour course excerpts (DOLE-accredited providers)** — the Philippine material as taught.
- **USCSB investigation videos** — accident causation narrated case by case; simply the best safety teaching ever filmed.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
